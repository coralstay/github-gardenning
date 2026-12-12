#!/usr/bin/env python3
# ---
# title: garden-reconcile
# description: G2-c 로컬 반-GitOps 리컨실러 — 무소음 엣지 트리거 드리프트 감지 및 중복 없는 단일 sync PR 관리
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] 로컬 ~/githubs 실데이터와 github-gardenning 간 드리프트를 주기적으로 감지하되, 알림 피로(Alert Fatigue)와
#   중복 PR·main 무단 커밋(SSH 서명 충돌)을 막기 위해 엣지 트리거 + 단일 PR 반-GitOps 도구를 분리한다.
# [동작] 입력: CLI 옵션(--dry-run·--open-pr·--json·--state-file·--cooldown-hours·--print-launchd-plist) →
#   처리: ① garden check --strict-upstream --json 읽기 전용 실행 ② 이전 상태와 비교해 상태 전이 판정(중복 억제)
#   ③ --open-pr 시 격리 git worktree에서 단일 브랜치(chore/garden-sync)로 서명 커밋·PR 1건 생성/갱신 →
#   출력: 텍스트/JSON 상태 요약(exit 0/1/2/130).
# [확인] tests/test_reconcile.py 상태 전이·중복 억제·worktree 안전성·cli-audit --strict 통과로 확인.
# [한계] launchd plist는 자동 설치하지 않으며 --print-launchd-plist 출력 후 runbooks/ci-operations.md 절차로
#   사용자가 직접 활성화한다; main 브랜치에는 절대 직접 커밋·푸시하지 않는다.
"""Local G2-c semi-GitOps reconciler with edge-triggered dedup and quiet single-PR sync."""

from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import math
import os
import pathlib
import re
import subprocess
import sys
import tempfile
from collections.abc import Sequence
from dataclasses import asdict, dataclass
from typing import Any
from xml.sax.saxutils import escape as xml_escape

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from garden import __version__  # noqa: E402
from garden.cli import atomic_write_text, format_actionable_error  # noqa: E402

TOOL_NAME = "garden-reconcile"
DEFAULT_BRANCH = "chore/garden-sync"
DEFAULT_STATE_FILE = pathlib.Path.home() / ".cache" / "github-gardenning" / "reconcile-state.json"
DEFAULT_COOLDOWN_HOURS = 24.0
SYNCABLE_CHECK_IDS: frozenset[str] = frozenset(
    {"markers.drift", "badges.drift", "mirror.profile_readme"}
)


@dataclass(frozen=True)
class ReconcileDecision:
    """Edge-triggered notification and reconciliation verdict."""

    status: str  # "CLEAN" | "RECOVERED" | "DEGRADED" | "STILL_DEGRADED"
    failed_checks: tuple[str, ...]
    fingerprint: str
    syncable_only: bool
    notify: bool
    suppressed: bool
    pr_action: str  # "none" | "dry_run_pr" | "opened" | "updated" | "skipped_non_syncable" | "failed"
    detail: str

    def to_dict(self) -> dict[str, Any]:
        """Serialize ReconcileDecision to canonical JSON dictionary."""
        return {
            "schema_version": "1.0.0",
            "tool": TOOL_NAME,
            **asdict(self),
        }


def compute_failure_fingerprint(check_payload: dict[str, Any]) -> tuple[tuple[str, ...], str, bool]:
    """Extract sorted failed check IDs, stable SHA-256 fingerprint, and syncable-only flag."""
    results = check_payload.get("results", [])
    failed_ids: list[str] = []
    finger_parts: list[str] = []
    if isinstance(results, list):
        for item in results:
            if not isinstance(item, dict) or item.get("status") != "FAIL":
                continue
            cid = str(item.get("check_id", "unknown"))
            failed_ids.append(cid)
            summary = str(item.get("summary", ""))
            details = item.get("details", [])
            det_str = "|".join(str(d) for d in details) if isinstance(details, list) else ""
            finger_parts.append(f"{cid}:{summary}:{det_str}")
    failed_ids.sort()
    finger_parts.sort()
    digest = hashlib.sha256("\n".join(finger_parts).encode("utf-8")).hexdigest()[:16] if finger_parts else ""
    syncable_only = bool(failed_ids) and all(cid in SYNCABLE_CHECK_IDS for cid in failed_ids)
    return tuple(failed_ids), digest, syncable_only


def evaluate_transition(
    prev_state: dict[str, Any] | None,
    failed_checks: tuple[str, ...],
    fingerprint: str,
    syncable_only: bool,
    now_utc: datetime.datetime,
    cooldown_hours: float = DEFAULT_COOLDOWN_HOURS,
) -> ReconcileDecision:
    """Apply edge-triggered anti-alert-fatigue transition rules (Silence on Green + Cooldown)."""
    prev_status = str((prev_state or {}).get("status", "CLEAN"))
    prev_fp = str((prev_state or {}).get("fingerprint", ""))
    prev_notified_raw = (prev_state or {}).get("last_notified_at")

    if not failed_checks:
        if prev_status in ("DEGRADED", "STILL_DEGRADED"):
            return ReconcileDecision(
                status="RECOVERED",
                failed_checks=(),
                fingerprint="",
                syncable_only=False,
                notify=False,
                suppressed=False,
                pr_action="none",
                detail="all checks green again (recovered silently)",
            )
        return ReconcileDecision(
            status="CLEAN",
            failed_checks=(),
            fingerprint="",
            syncable_only=False,
            notify=False,
            suppressed=False,
            pr_action="none",
            detail="all checks green (silent)",
        )

    # Failure / drift present
    if prev_status not in ("DEGRADED", "STILL_DEGRADED") or prev_fp != fingerprint:
        return ReconcileDecision(
            status="DEGRADED",
            failed_checks=failed_checks,
            fingerprint=fingerprint,
            syncable_only=syncable_only,
            notify=True,
            suppressed=False,
            pr_action="none",
            detail=f"state transition to FAIL ({', '.join(failed_checks)})",
        )

    # Same failure fingerprint persists: suppress until cooldown elapses
    within_cooldown = False
    if isinstance(prev_notified_raw, str) and prev_notified_raw:
        try:
            iso = prev_notified_raw[:-1] + "+00:00" if prev_notified_raw.endswith("Z") else prev_notified_raw
            prev_dt = datetime.datetime.fromisoformat(iso)
            if prev_dt.tzinfo is None:
                prev_dt = prev_dt.replace(tzinfo=datetime.timezone.utc)
            elapsed_h = (now_utc - prev_dt.astimezone(datetime.timezone.utc)).total_seconds() / 3600.0
            within_cooldown = elapsed_h < cooldown_hours
        except ValueError:
            within_cooldown = False

    if within_cooldown:
        return ReconcileDecision(
            status="STILL_DEGRADED",
            failed_checks=failed_checks,
            fingerprint=fingerprint,
            syncable_only=syncable_only,
            notify=False,
            suppressed=True,
            pr_action="none",
            detail=f"same failure ({fingerprint}) suppressed within {cooldown_hours:g}h cooldown",
        )

    return ReconcileDecision(
        status="STILL_DEGRADED",
        failed_checks=failed_checks,
        fingerprint=fingerprint,
        syncable_only=syncable_only,
        notify=True,
        suppressed=False,
        pr_action="none",
        detail=f"cooldown elapsed; reminder for persistent failure ({', '.join(failed_checks)})",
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
        now_utc.isoformat()
        if decision.notify
        else (prev_state or {}).get("last_notified_at")
    )
    payload = {
        "schema_version": "1.0.0",
        "status": decision.status,
        "fingerprint": decision.fingerprint,
        "failed_checks": list(decision.failed_checks),
        "updated_at": now_utc.isoformat(),
        "last_notified_at": last_notified,
    }
    atomic_write_text(state_file, json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + "\n")


_SAFE_BRANCH_RE = re.compile(r"^[a-z0-9._-]+(?:/[a-z0-9._-]+)*$")
_FORBIDDEN_BRANCHES = frozenset({"main", "master", "head"})


def validate_branch_name(branch: str) -> str | None:
    """Reject option injection, path traversal, and direct pushes to protected default branches."""
    raw = branch.strip()
    if not raw or raw.startswith("-") or ".." in raw or "//" in raw or raw.endswith("."):
        return f"invalid branch name: {branch!r}"
    low = raw.lower()
    if low in _FORBIDDEN_BRANCHES or low.startswith("refs/"):
        return f"refusing protected or ref-qualified branch: {branch!r}"
    if not _SAFE_BRANCH_RE.match(raw):
        return f"branch contains disallowed characters: {branch!r}"
    return None


def render_launchd_plist(
    repo_root: pathlib.Path = REPO_ROOT,
    interval_seconds: int = 21600,
    open_pr: bool = False,
    with_gate_audit: bool = False,
) -> str:
    """Render XML-escaped macOS LaunchAgent plist template for periodic quiet reconciliation."""
    script = str(repo_root / "scripts" / "garden-reconcile.py")
    args = ["/usr/bin/python3", script]
    if open_pr:
        args.append("--open-pr")
    if with_gate_audit:
        args.append("--with-gate-audit")
    arg_xml = "\n".join(f"    <string>{xml_escape(a)}</string>" for a in args)
    log_dir = xml_escape(str(pathlib.Path.home() / ".cache" / "github-gardenning"))
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" '
        '"http://www.apple.com/DTDs/PropertyList-1.0.dtd">\n'
        '<plist version="1.0">\n'
        "<dict>\n"
        "  <key>Label</key>\n"
        "  <string>com.coralstay.github-gardenning.reconcile</string>\n"
        "  <key>ProgramArguments</key>\n"
        "  <array>\n"
        f"{arg_xml}\n"
        "  </array>\n"
        "  <key>StartInterval</key>\n"
        f"  <integer>{int(interval_seconds)}</integer>\n"
        "  <key>RunAtLoad</key>\n"
        "  <false/>\n"
        "  <key>StandardOutPath</key>\n"
        f"  <string>{log_dir}/reconcile.out.log</string>\n"
        "  <key>StandardErrorPath</key>\n"
        f"  <string>{log_dir}/reconcile.err.log</string>\n"
        "</dict>\n"
        "</plist>\n"
    )


def _run_cmd(cmd: Sequence[str], cwd: pathlib.Path, timeout: float) -> subprocess.CompletedProcess[str]:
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


def _open_or_update_quiet_pr(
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
        add_res = _run_cmd(["git", "worktree", "add", "-B", branch, "--", str(wt_dir), "HEAD"], garden_dir, timeout)
        if add_res.returncode != 0:
            return "failed", f"git worktree add failed: {add_res.stderr.strip()}"
        try:
            sync_cmd = [sys.executable, str(wt_dir / "garden-cli.py"), "sync", "--garden-dir", str(wt_dir), "--update-baseline"]
            if workspace_dir is not None:
                sync_cmd.extend(["--workspace", str(workspace_dir)])
            if local_only:
                sync_cmd.append("--local-only")
            if from_snapshot is not None:
                sync_cmd.extend(["--from-snapshot", str(from_snapshot)])
            sync_res = _run_cmd(sync_cmd, wt_dir, timeout)
            if sync_res.returncode != 0:
                return "failed", f"garden sync failed in worktree: {sync_res.stderr.strip()}"

            status_res = _run_cmd(["git", "status", "--porcelain"], wt_dir, timeout)
            if status_res.returncode != 0:
                return "failed", f"git status failed: {status_res.stderr.strip()}"
            if not status_res.stdout.strip():
                return "none", "worktree sync produced 0 changes"

            _run_cmd(["git", "add", "-A"], wt_dir, timeout)
            commit_res = _run_cmd(
                ["git", "commit", "-S", "-m", "docs(sync): automated garden-reconcile snapshot and marker sync"],
                wt_dir,
                timeout,
            )
            if commit_res.returncode != 0:
                return "failed", f"signed commit failed: {commit_res.stderr.strip()}"

            push_res = _run_cmd(
                ["git", "push", "--force-with-lease", "-u", "origin", "--", f"refs/heads/{branch}:refs/heads/{branch}"],
                wt_dir,
                timeout,
            )
            if push_res.returncode != 0:
                return "failed", f"git push {branch} failed: {push_res.stderr.strip()}"

            list_res = _run_cmd(
                ["gh", "pr", "list", "--head", branch, "--state", "open", "--json", "number,url"],
                wt_dir,
                timeout,
            )
            if list_res.returncode != 0:
                return "failed", f"gh pr list failed: {list_res.stderr.strip()}"
            existing = json.loads(list_res.stdout or "[]")
            body = (
                "Automated quiet single-PR sync produced by `scripts/garden-reconcile.py` (`G2-c`).\n\n"
                "- Branch: `" + branch + "` (never pushes directly to `main`)\n"
                "- Verification: run `garden verify --check-only --with-linters` before merging.\n"
            )
            if existing:
                pr_num = str(existing[0]["number"])
                edit_res = _run_cmd(["gh", "pr", "edit", pr_num, "--body", body], wt_dir, timeout)
                if edit_res.returncode != 0:
                    return "failed", f"gh pr edit #{pr_num} failed: {edit_res.stderr.strip()}"
                return "updated", f"updated existing quiet PR #{pr_num} ({existing[0].get('url', '')})"

            create_res = _run_cmd(
                [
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
                ],
                wt_dir,
                timeout,
            )
            if create_res.returncode != 0:
                return "failed", f"gh pr create failed: {create_res.stderr.strip()}"
            return "opened", f"opened quiet PR: {create_res.stdout.strip()}"
        finally:
            try:
                _run_cmd(["git", "worktree", "remove", "--force", str(wt_dir)], garden_dir, min(timeout, 30.0))
                _run_cmd(["git", "worktree", "prune"], garden_dir, min(timeout, 30.0))
            except OSError:
                pass


def _run_local_gate_audit_checks(
    garden_dir: pathlib.Path,
    workspace_dir: pathlib.Path,
    from_snapshot: pathlib.Path | None,
    timeout: float,
) -> tuple[tuple[str, ...], tuple[str, ...]]:
    """Run --self-test and --with-tools --fail-on-escape and return (failed_ids, granular_fingerprint_parts)."""
    failed_ids: list[str] = []
    fp_parts: list[str] = []
    st_proc = _run_cmd(
        [sys.executable, str(REPO_ROOT / "garden-cli.py"), "gate-audit", "--self-test", "--json"],
        REPO_ROOT,
        timeout,
    )
    if st_proc.returncode != 0:
        failed_ids.append("gate_audit.self_test")
        fp_parts.append(f"gate_audit.self_test:exit={st_proc.returncode}")

    ga_cmd = [
        sys.executable,
        str(REPO_ROOT / "garden-cli.py"),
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
    ga_proc = _run_cmd(ga_cmd, REPO_ROOT, timeout)
    if ga_proc.returncode != 0:
        try:
            ga_data = json.loads(ga_proc.stdout or "{}")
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
                fp_parts.append(f"gate_audit.breach:exit={ga_proc.returncode}")
        except json.JSONDecodeError:
            failed_ids.append("gate_audit.corrupt_json")
            fp_parts.append(f"gate_audit.corrupt_json:exit={ga_proc.returncode}")
    return (tuple(sorted(set(failed_ids))), tuple(sorted(set(fp_parts))))


def build_parser() -> argparse.ArgumentParser:
    """Build POSIX/Agent-Ergonomic CLI parser for garden-reconcile."""
    parser = argparse.ArgumentParser(
        prog=TOOL_NAME,
        description=(
            "G2-c local semi-GitOps reconciler: edge-triggered drift detection with silence-on-green "
            "and optional quiet single-PR sync via isolated git worktree."
        ),
        epilog=(
            "Examples:\n"
            f"  {TOOL_NAME} --dry-run --json            Check drift and preview transition without writes\n"
            f"  {TOOL_NAME} --open-pr                   Open or update one quiet chore/garden-sync PR on drift\n"
            f"  {TOOL_NAME} --print-launchd-plist       Print macOS LaunchAgent plist template (manual install)\n"
            "\nExit codes: 0=clean/suppressed/pr-updated, 1=actionable failure/error, 2=usage error, 130=SIGINT\n"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument("--garden-dir", type=pathlib.Path, default=REPO_ROOT, help="Path to github-gardenning repo")
    parser.add_argument("--workspace", type=pathlib.Path, default=pathlib.Path.home() / "githubs", help="Path to ~/githubs")
    parser.add_argument("--from-snapshot", type=pathlib.Path, default=None, help="Optional offline snapshot JSON")
    parser.add_argument("--local-only", action="store_true", help="Skip ~/githubs and ~/central-docs")
    parser.add_argument("--state-file", type=pathlib.Path, default=DEFAULT_STATE_FILE, help="Edge-trigger state JSON path")
    parser.add_argument("--cooldown-hours", type=float, default=DEFAULT_COOLDOWN_HOURS, help="Dedup cooldown in hours")
    parser.add_argument("--branch", type=str, default=DEFAULT_BRANCH, help=f"Quiet PR branch (default: {DEFAULT_BRANCH})")
    parser.add_argument("--open-pr", action="store_true", help="Open or update single quiet sync PR when syncable drift exists")
    parser.add_argument(
        "--with-gate-audit",
        action="store_true",
        help="Also run garden gate-audit (--self-test + --with-tools --fail-on-posture-breach) during reconciliation",
    )
    parser.add_argument("--dry-run", action="store_true", help="Do not mutate state file, git worktrees, or PRs")
    parser.add_argument("--timeout", type=float, default=60.0, help="Subprocess timeout in seconds (default: 60)")
    parser.add_argument("--json", action="store_true", help="Emit canonical JSON verdict on stdout")
    parser.add_argument("--print-launchd-plist", action="store_true", help="Print macOS LaunchAgent plist template and exit")
    return parser


def _validate_cli_args(args: argparse.Namespace) -> str | None:
    if not math.isfinite(args.timeout) or args.timeout <= 0:
        return format_actionable_error("--timeout must be positive", fix="Pass `--timeout 60`.")
    if not math.isfinite(args.cooldown_hours) or args.cooldown_hours < 0:
        return format_actionable_error("--cooldown-hours must be >= 0", fix="Pass `--cooldown-hours 24`.")
    branch_err = validate_branch_name(args.branch)
    if branch_err is not None:
        return format_actionable_error(branch_err, fix="Use a non-default branch like `chore/garden-sync`.")
    return None


def _resolve_pr_action(
    args: argparse.Namespace,
    decision: ReconcileDecision,
    failed_checks: tuple[str, ...],
    syncable_only: bool,
) -> tuple[str, str]:
    pr_action = decision.pr_action
    detail = decision.detail
    if not (args.open_pr and failed_checks):
        return pr_action, detail
    if decision.suppressed:
        return "suppressed_cooldown", detail
    if not syncable_only:
        return (
            "skipped_non_syncable",
            f"{detail}; auto-PR skipped because non-syncable checks failed ({', '.join(failed_checks)})",
        )
    if args.dry_run:
        return "dry_run_pr", f"{detail}; would open/update quiet PR on branch `{args.branch}`"
    pr_action, pr_detail = _open_or_update_quiet_pr(
        args.garden_dir,
        args.branch,
        args.timeout,
        workspace_dir=args.workspace,
        local_only=args.local_only,
        from_snapshot=args.from_snapshot,
    )
    return pr_action, f"{detail}; {pr_detail}"


def main(argv: Sequence[str] | None = None) -> int:
    """Run G2-c quiet semi-GitOps reconciliation."""
    parser = build_parser()
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        code = exc.code
        return code if isinstance(code, int) else (0 if code is None else 1)

    arg_err = _validate_cli_args(args)
    if arg_err is not None:
        sys.stderr.write(arg_err)
        return 2

    if args.print_launchd_plist:
        sys.stdout.write(
            render_launchd_plist(
                repo_root=args.garden_dir.resolve(),
                open_pr=args.open_pr,
                with_gate_audit=args.with_gate_audit,
            )
        )
        return 0

    try:
        check_cmd = [
            sys.executable,
            str(REPO_ROOT / "garden-cli.py"),
            "check",
            "--garden-dir",
            str(args.garden_dir),
            "--workspace",
            str(args.workspace),
            "--strict-upstream",
            "--json",
        ]
        if args.from_snapshot is not None:
            check_cmd.extend(["--from-snapshot", str(args.from_snapshot)])
        if args.local_only:
            check_cmd.append("--local-only")

        proc = _run_cmd(check_cmd, REPO_ROOT, args.timeout)
        if not proc.stdout.strip():
            sys.stderr.write(
                format_actionable_error(
                    f"garden check produced no JSON output (exit={proc.returncode}): {proc.stderr.strip()}",
                    fix="Run `garden check --strict-upstream` directly to inspect the error.",
                )
            )
            return 1

        payload = json.loads(proc.stdout)
        if not isinstance(payload, dict) or not isinstance(payload.get("results"), list):
            sys.stderr.write(format_actionable_error("garden check emitted malformed JSON without `results` list"))
            return 1
        failed_checks, fingerprint, syncable_only = compute_failure_fingerprint(payload)
        if proc.returncode not in (0, 1) or (proc.returncode != 0 and not failed_checks):
            sys.stderr.write(format_actionable_error(f"garden check failed unexpectedly (exit={proc.returncode})"))
            return 1
        if args.with_gate_audit:
            ga_failures, ga_fp_parts = _run_local_gate_audit_checks(args.garden_dir, args.workspace, args.from_snapshot, args.timeout)
            if ga_failures:
                merged = sorted(set(failed_checks) | set(ga_failures))
                failed_checks = tuple(merged)
                fp_basis = f"{fingerprint}|{'|'.join(ga_fp_parts)}"
                fingerprint = hashlib.sha256(fp_basis.encode("utf-8")).hexdigest()[:16]
                syncable_only = False
        now_utc = datetime.datetime.now(datetime.timezone.utc)
        prev_state = load_state(args.state_file)
        decision = evaluate_transition(
            prev_state=prev_state,
            failed_checks=failed_checks,
            fingerprint=fingerprint,
            syncable_only=syncable_only,
            now_utc=now_utc,
            cooldown_hours=args.cooldown_hours,
        )
        pr_action, detail = _resolve_pr_action(args, decision, failed_checks, syncable_only)

        final_decision = ReconcileDecision(
            status=decision.status,
            failed_checks=decision.failed_checks,
            fingerprint=decision.fingerprint,
            syncable_only=decision.syncable_only,
            notify=decision.notify,
            suppressed=decision.suppressed,
            pr_action=pr_action,
            detail=detail,
        )

        if not args.dry_run:
            save_state(args.state_file, final_decision, now_utc, prev_state)

        if args.json:
            sys.stdout.write(json.dumps(final_decision.to_dict(), ensure_ascii=False, indent=2, sort_keys=True) + "\n")
        else:
            sys.stdout.write(
                f"{TOOL_NAME} [{final_decision.status}] notify={final_decision.notify} "
                f"pr={final_decision.pr_action}: {final_decision.detail}\n"
            )

        if final_decision.pr_action == "failed":
            return 1
        if final_decision.failed_checks and final_decision.notify and final_decision.pr_action not in ("opened", "updated", "dry_run_pr"):
            return 1
        return 0

    except KeyboardInterrupt:
        sys.stderr.write("error: interrupted by user (SIGINT)\n")
        return 130
    except (OSError, ValueError, json.JSONDecodeError, subprocess.TimeoutExpired) as exc:
        sys.stderr.write(format_actionable_error(str(exc), fix="Verify git/gh/workspace state and retry."))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
