# ---
# title: garden-reconcile-shell
# description: G2-c 리컨실러 명령형 셸(worktree·PR·로컬 check/gate-audit·상태 파일)
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] 서브프로세스(git/gh/garden-cli)·임시 worktree·상태 파일 입출력을 순수 코어와
#   격리된 명령형 셸에 모아 부작용 경계를 명확히 한다.
# [동작] 입력: 경로·브랜치·타임아웃 옵션 → 처리: 로컬 check·gate-audit 실행,
#   격리 worktree PR 생성/갱신, 상태 파일 원자적 저장 → 출력: 결과 튜플 및 상태 JSON.
# [확인] tests/test_reconcile.py·test_cli_contract.py 블랙박스 CLI 테스트로 확인.
# [한계] launchd plist는 자동 설치하지 않으며 main 브랜치 직접 커밋·푸시는 금지한다.
"""Imperative shell for G2-c local reconciliation (worktree sync, PR, checks, state)."""

from __future__ import annotations

import datetime
import json
import os
import pathlib
import subprocess
import sys
import tempfile
from collections.abc import Sequence
from typing import Any

from garden.cli import atomic_write_text, format_actionable_error
from garden.reconcile.core import (
    ReconcileDecision,
    compute_failure_fingerprint,
    render_launchd_plist_xml,
    validate_branch_name,
)

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
DEFAULT_STATE_FILE = (
    pathlib.Path.home() / ".cache" / "github-gardenning" / "reconcile-state.json"
)


def render_launchd_plist(
    repo_root: pathlib.Path = REPO_ROOT,
    interval_seconds: int = 21600,
    open_pr: bool = False,
    with_gate_audit: bool = False,
) -> str:
    """Render XML-escaped macOS LaunchAgent plist template anchored to user cache dir."""
    log_dir = str(pathlib.Path.home() / ".cache" / "github-gardenning")
    return render_launchd_plist_xml(
        str(repo_root),
        log_dir=log_dir,
        interval_seconds=interval_seconds,
        open_pr=open_pr,
        with_gate_audit=with_gate_audit,
    )


def load_state(state_file: pathlib.Path) -> dict[str, Any] | None:
    """Load persisted edge-trigger state JSON if present and valid."""
    if not state_file.is_file():
        return None
    try:
        data = json.loads(state_file.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else None
    except (OSError, json.JSONDecodeError):
        return None


def save_state(
    state_file: pathlib.Path,
    decision: ReconcileDecision,
    now_utc: datetime.datetime,
    prev_state: dict[str, Any] | None,
) -> None:
    """Persist updated edge-trigger state atomically."""
    last_notified = (
        now_utc.isoformat() if decision.notify else (prev_state or {}).get("last_notified_at")
    )
    payload = {
        "schema_version": "1.0.0",
        "status": decision.status,
        "fingerprint": decision.fingerprint,
        "failed_checks": list(decision.failed_checks),
        "updated_at": now_utc.isoformat(),
        "last_notified_at": last_notified,
    }
    text = json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    atomic_write_text(state_file, text)


def run_cmd(
    cmd: Sequence[str],
    cwd: pathlib.Path,
    timeout: float,
) -> subprocess.CompletedProcess[str]:
    """Execute argv-only subprocess with NO_COLOR=1 and stdin closed."""
    env = dict(os.environ)
    env["NO_COLOR"] = "1"
    return subprocess.run(
        list(cmd),
        cwd=str(cwd),
        stdin=subprocess.DEVNULL,
        text=True,
        capture_output=True,
        timeout=timeout,
        check=False,
        env=env,
    )


def _sync_and_commit_worktree(
    wt_dir: pathlib.Path,
    branch: str,
    timeout: float,
    *,
    workspace_dir: pathlib.Path | None,
    local_only: bool,
    from_snapshot: pathlib.Path | None,
) -> tuple[str, str] | None:
    sync_cmd = [
        sys.executable,
        str(wt_dir / "garden-cli.py"),
        "sync",
        "--garden-dir",
        str(wt_dir),
        "--update-baseline",
    ]
    if workspace_dir is not None:
        sync_cmd.extend(["--workspace", str(workspace_dir)])
    if local_only:
        sync_cmd.append("--local-only")
    if from_snapshot is not None:
        sync_cmd.extend(["--from-snapshot", str(from_snapshot)])
    sync_res = run_cmd(sync_cmd, wt_dir, timeout)
    if sync_res.returncode != 0:
        return "failed", f"garden sync failed in worktree: {sync_res.stderr.strip()}"

    status_res = run_cmd(["git", "status", "--porcelain"], wt_dir, timeout)
    if status_res.returncode != 0:
        return "failed", f"git status failed: {status_res.stderr.strip()}"
    if not status_res.stdout.strip():
        return "none", "worktree sync produced 0 changes"

    run_cmd(["git", "add", "-A"], wt_dir, timeout)
    commit_msg = "docs(sync): automated garden-reconcile snapshot and marker sync"
    commit_res = run_cmd(["git", "commit", "-S", "-m", commit_msg], wt_dir, timeout)
    if commit_res.returncode != 0:
        return "failed", f"signed commit failed: {commit_res.stderr.strip()}"

    refspec = f"refs/heads/{branch}:refs/heads/{branch}"
    push_cmd = ["git", "push", "--force-with-lease", "-u", "origin", "--", refspec]
    push_res = run_cmd(push_cmd, wt_dir, timeout)
    if push_res.returncode != 0:
        return "failed", f"git push {branch} failed: {push_res.stderr.strip()}"
    return None


def _upsert_github_pr(
    wt_dir: pathlib.Path,
    branch: str,
    timeout: float,
) -> tuple[str, str]:
    list_cmd = ["gh", "pr", "list", "--head", branch, "--state", "open", "--json", "number,url"]
    list_res = run_cmd(list_cmd, wt_dir, timeout)
    if list_res.returncode != 0:
        return "failed", f"gh pr list failed: {list_res.stderr.strip()}"
    existing = json.loads(list_res.stdout or "[]")
    body = (
        "Automated quiet single-PR sync produced by `scripts/garden-reconcile.py` (`G2-c`).\n\n"
        f"- Branch: `{branch}` (never pushes directly to `main`)\n"
        "- Verification: run `garden verify --check-only --with-linters` before merging.\n"
    )
    if existing:
        pr_num = str(existing[0]["number"])
        edit_res = run_cmd(["gh", "pr", "edit", pr_num, "--body", body], wt_dir, timeout)
        if edit_res.returncode != 0:
            return "failed", f"gh pr edit #{pr_num} failed: {edit_res.stderr.strip()}"
        return "updated", f"updated existing quiet PR #{pr_num} ({existing[0].get('url', '')})"

    create_cmd = [
        "gh",
        "pr",
        "create",
        "--base",
        "main",
        "--head",
        branch,
        "--title",
        "docs(sync): quiet workspace snapshot & marker sync",
        "--body",
        body,
    ]
    create_res = run_cmd(create_cmd, wt_dir, timeout)
    if create_res.returncode != 0:
        return "failed", f"gh pr create failed: {create_res.stderr.strip()}"
    return "opened", f"opened quiet PR: {create_res.stdout.strip()}"


def open_or_update_quiet_pr(
    garden_dir: pathlib.Path,
    branch: str,
    timeout: float,
    *,
    workspace_dir: pathlib.Path | None = None,
    local_only: bool = False,
    from_snapshot: pathlib.Path | None = None,
) -> tuple[str, str]:
    """Run sync in an isolated git worktree, commit signed, and open/update one single PR."""
    branch_err = validate_branch_name(branch)
    if branch_err is not None:
        return "failed", branch_err

    with tempfile.TemporaryDirectory(prefix="garden-reconcile-") as tmp:
        wt_dir = pathlib.Path(tmp) / "wt"
        add_cmd = ["git", "worktree", "add", "-B", branch, "--", str(wt_dir), "HEAD"]
        add_res = run_cmd(add_cmd, garden_dir, timeout)
        if add_res.returncode != 0:
            return "failed", f"git worktree add failed: {add_res.stderr.strip()}"
        try:
            early = _sync_and_commit_worktree(
                wt_dir,
                branch,
                timeout,
                workspace_dir=workspace_dir,
                local_only=local_only,
                from_snapshot=from_snapshot,
            )
            if early is not None:
                return early
            return _upsert_github_pr(wt_dir, branch, timeout)
        finally:
            try:
                cleanup_t = min(timeout, 30.0)
                rm_cmd = ["git", "worktree", "remove", "--force", str(wt_dir)]
                run_cmd(rm_cmd, garden_dir, cleanup_t)
                run_cmd(["git", "worktree", "prune"], garden_dir, cleanup_t)
            except OSError:
                pass


def _parse_gate_audit_json(
    stdout: str,
    returncode: int,
) -> tuple[list[str], list[str]]:
    failed_ids: list[str] = []
    fp_parts: list[str] = []
    try:
        ga_data = json.loads(stdout or "{}")
    except json.JSONDecodeError:
        return ["gate_audit.corrupt_json"], [f"gate_audit.corrupt_json:exit={returncode}"]
    for chk in ga_data.get("checks", []):
        if isinstance(chk, dict) and chk.get("status") == "FAIL":
            gid = f"gate_audit.{chk.get('gate_id', 'unknown')}"
            failed_ids.append(gid)
            fp_parts.append(f"{gid}:{chk.get('metric', '')}")
    for probe in ga_data.get("tool_probes", []):
        if isinstance(probe, dict) and probe.get("status") == "FAIL":
            tid = f"gate_audit.tool.{probe.get('tool', 'unknown')}"
            failed_ids.append(tid)
            fp_parts.append(f"{tid}:{probe.get('detail', '')}")
    for finding in ga_data.get("findings", []):
        if isinstance(finding, str) and finding.startswith("[BREACH]"):
            fp_parts.append(finding)
    if not failed_ids:
        failed_ids.append("gate_audit.breach")
        fp_parts.append(f"gate_audit.breach:exit={returncode}")
    return failed_ids, fp_parts


def run_local_gate_audit_checks(
    garden_dir: pathlib.Path,
    workspace_dir: pathlib.Path,
    from_snapshot: pathlib.Path | None,
    timeout: float,
) -> tuple[tuple[str, ...], tuple[str, ...]]:
    """Run --self-test and --with-tools --fail-on-escape and return failures + fp parts."""
    failed_ids: list[str] = []
    fp_parts: list[str] = []
    cli_path = str(REPO_ROOT / "garden-cli.py")
    st_proc = run_cmd(
        [sys.executable, cli_path, "gate-audit", "--self-test", "--json"], REPO_ROOT, timeout
    )
    if st_proc.returncode != 0:
        failed_ids.append("gate_audit.self_test")
        fp_parts.append(f"gate_audit.self_test:exit={st_proc.returncode}")

    ga_cmd = [
        sys.executable,
        cli_path,
        "gate-audit",
        "--garden-dir",
        str(garden_dir),
        "--workspace",
        str(workspace_dir),
        "--with-tools",
        "--fail-on-posture-breach",
        "--fail-on-escape",
        "--json",
    ]
    if from_snapshot is not None:
        ga_cmd.extend(["--from-snapshot", str(from_snapshot)])
    ga_proc = run_cmd(ga_cmd, REPO_ROOT, timeout)
    if ga_proc.returncode != 0:
        g_ids, g_fps = _parse_gate_audit_json(ga_proc.stdout, ga_proc.returncode)
        failed_ids.extend(g_ids)
        fp_parts.extend(g_fps)
    return (tuple(sorted(set(failed_ids))), tuple(sorted(set(fp_parts))))


def run_garden_check(
    garden_dir: pathlib.Path,
    workspace_dir: pathlib.Path,
    from_snapshot: pathlib.Path | None,
    local_only: bool,
    timeout: float,
) -> tuple[tuple[str, ...], str, bool] | str:
    """Execute `garden check --strict-upstream --json` and compute failure fingerprint."""
    check_cmd = [
        sys.executable,
        str(REPO_ROOT / "garden-cli.py"),
        "check",
        "--garden-dir",
        str(garden_dir),
        "--workspace",
        str(workspace_dir),
        "--strict-upstream",
        "--json",
    ]
    if from_snapshot is not None:
        check_cmd.extend(["--from-snapshot", str(from_snapshot)])
    if local_only:
        check_cmd.append("--local-only")

    proc = run_cmd(check_cmd, REPO_ROOT, timeout)
    if not proc.stdout.strip():
        return format_actionable_error(
            f"garden check produced no JSON output (exit={proc.returncode}): "
            f"{proc.stderr.strip()}",
            fix="Run `garden check --strict-upstream` directly to inspect the error.",
        )
    payload = json.loads(proc.stdout)
    if not isinstance(payload, dict) or not isinstance(payload.get("results"), list):
        return format_actionable_error(
            "garden check emitted malformed JSON without `results` list"
        )
    failed_checks, fingerprint, syncable_only = compute_failure_fingerprint(payload)
    if proc.returncode not in (0, 1) or (proc.returncode != 0 and not failed_checks):
        return format_actionable_error(
            f"garden check failed unexpectedly (exit={proc.returncode})"
        )
    return failed_checks, fingerprint, syncable_only
