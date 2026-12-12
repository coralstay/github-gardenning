# ---
# title: garden-gate-audit-telemetry
# description: gate-audit의 Git 커밋/서명(E1-E4)·원격 GitHub API/Pages(E5-E8)·로컬 보안도구 프로브 어댑터
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] 1,084줄 gate_audit.py에서 외부 프로세스·Git 서명 검증·HTTPS/gh 원격 텔레메트리 수집을 분리하고,
#   읽기 불가 allowedSignersFile 폴백과 병렬 배치 %G? 검증으로 대량 커밋 타임아웃 오탐을 해소한다.
# [동작] 입력: 저장소 경로·윈도 일수·스냅샷·타임아웃 → 처리: ① 고속 git log 메타 수집 + 병렬 배치 %G? 검증
#   ② baseline.json 기둥 B/C 로드 ③ 선택적 gh API·Pages HTTPS fail-closed 프로브 ④ 로컬 보안도구 실행 →
#   출력: CommitEvent 목록·RemoteTelemetry·ToolProbeResult 튜플.
# [확인] tests/test_gate_audit.py(라이브 12/12·서명 검증·28종 카나리아) 통과로 확인.
# [한계] 오프라인 모드에서는 gh API와 Pages HTTPS 프로브를 호출하지 않으며 --online 시에만 원격 조회한다.
"""Git signature telemetry, GitHub remote API/Pages probes, and local security tool runner for gate-audit."""

from __future__ import annotations

import concurrent.futures
import datetime
import http.client
import json
import os
import pathlib
import re
import shutil
import ssl
import subprocess
import urllib.parse
from collections.abc import Sequence

from garden.diff import load_snapshot_from_json
from garden.gate_audit_core import (
    CommitEvent,
    RemoteTelemetry,
    ToolProbeResult,
    WorkflowRunRecord,
    compute_remote_run_metrics,
)

_GH_SLUG_RE = re.compile(r"github\.com[:/]([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+?)(?:\.git)?$")
_USERS_PATH_RE = re.compile(r"/Users/[A-Za-z0-9._-]+", re.IGNORECASE)
_MONITORED_WORKFLOWS = frozenset({"CI", "Pages", "Security", "Gate Audit"})
DEFAULT_PAGES_URL = "https://coralstay.github.io/github-gardenning/"
_SIG_BATCH_SIZE = 8
_SIG_MAX_WORKERS = 8


def run_cmd(cmd: Sequence[str], cwd: pathlib.Path, timeout: float = 30.0) -> tuple[int, str, str]:
    """Run an argv-only command with NO_COLOR=1 and deterministic timeout handling."""
    env = dict(os.environ)
    env["NO_COLOR"] = "1"
    try:
        proc = subprocess.run(
            cmd,
            cwd=str(cwd),
            stdin=subprocess.DEVNULL,
            text=True,
            capture_output=True,
            timeout=timeout,
            check=False,
            env=env,
        )
        return proc.returncode, proc.stdout, proc.stderr
    except subprocess.TimeoutExpired:
        return 124, "", f"timed out after {timeout:g}s"
    except OSError as exc:
        return 127, "", str(exc)


def _resolve_git_sig_prefix(garden_dir: pathlib.Path, timeout: float) -> list[str]:
    """Build git argv prefix, falling back to /dev/null when allowedSignersFile is unset or unreadable."""
    git_prefix: list[str] = ["git", "-c", "core.quotePath=false"]
    rc_cfg, out_cfg, _ = run_cmd(
        ["git", "config", "--get", "gpg.ssh.allowedSignersFile"],
        cwd=garden_dir,
        timeout=timeout,
    )
    cfg_raw = out_cfg.strip() if rc_cfg == 0 else ""
    readable = False
    if cfg_raw:
        try:
            cand = pathlib.Path(cfg_raw).expanduser()
            readable = cand.is_file() and os.access(cand, os.R_OK)
        except OSError:
            readable = False
    if not readable:
        git_prefix.extend(["-c", f"gpg.ssh.allowedSignersFile={os.devnull}"])
    return git_prefix


def _resolve_window_bounds(
    garden_dir: pathlib.Path,
    *,
    window_days: int,
    as_of: datetime.datetime | None,
    timeout: float,
) -> tuple[list[str], str]:
    if as_of is not None:
        cutoff = as_of - datetime.timedelta(days=window_days)
        return (["--since", cutoff.isoformat(), "--until", as_of.isoformat()], as_of.strftime("%Y-%m-%d %H:%M %z"))
    rc_head, out_head, _ = run_cmd(["git", "log", "-1", "--format=%cI"], cwd=garden_dir, timeout=timeout)
    head_iso = out_head.strip() if rc_head == 0 else ""
    if not head_iso:
        return ([], "unknown")
    dt_head = datetime.datetime.fromisoformat(head_iso.replace("Z", "+00:00"))
    cutoff = dt_head - datetime.timedelta(days=window_days)
    return (["--since", cutoff.isoformat(), "--until", dt_head.isoformat()], dt_head.strftime("%Y-%m-%d %H:%M %z"))


def _parse_commit_metadata(raw_log: str) -> list[tuple[str, str, str, tuple[str, ...]]]:
    records: list[tuple[str, str, str, tuple[str, ...]]] = []
    seen_shas: dict[str, int] = {}
    cur_header: tuple[str, str, str] | None = None
    cur_files: list[str] = []

    def _flush() -> None:
        if cur_header is None:
            return
        sha = cur_header[0]
        if sha in seen_shas:
            prev_sha, prev_ts, prev_sub, prev_files = records[seen_shas[sha]]
            merged = tuple(dict.fromkeys((*prev_files, *cur_files)))
            records[seen_shas[sha]] = (prev_sha, prev_ts, prev_sub, merged)
        else:
            seen_shas[sha] = len(records)
            records.append((cur_header[0], cur_header[1], cur_header[2], tuple(dict.fromkeys(cur_files))))

    for raw in raw_log.splitlines():
        if raw.startswith("COMMIT\x1f"):
            _flush()
            parts = raw.split("\x1f", 3)
            cur_header = (parts[1], parts[2], parts[3]) if len(parts) == 4 else None
            cur_files = []
        elif raw.strip() and cur_header is not None:
            cur_files.append(raw.strip())
    _flush()
    return records


def _verify_signature_batch(
    garden_dir: pathlib.Path,
    git_prefix: list[str],
    batch: list[str],
    timeout: float,
) -> dict[str, str]:
    cmd = [*git_prefix, "log", "--no-walk", "--format=%H%x1f%G?", *batch]
    rc, out, _ = run_cmd(cmd, cwd=garden_dir, timeout=timeout)
    if rc != 0:
        return {sha: "E" for sha in batch}
    parsed: dict[str, str] = {}
    for line in out.splitlines():
        if "\x1f" in line:
            sha, status = line.split("\x1f", 1)
            parsed[sha.strip()] = status.strip() or "E"
    return {sha: parsed.get(sha, "E") for sha in batch}


def _verify_commit_signatures(
    garden_dir: pathlib.Path,
    shas: Sequence[str],
    *,
    timeout: float,
) -> dict[str, str]:
    if not shas:
        return {}
    git_prefix = _resolve_git_sig_prefix(garden_dir, timeout)
    batches = [list(shas[i : i + _SIG_BATCH_SIZE]) for i in range(0, len(shas), _SIG_BATCH_SIZE)]
    if len(batches) == 1:
        return _verify_signature_batch(garden_dir, git_prefix, batches[0], timeout)
    results: dict[str, str] = {}
    workers = min(_SIG_MAX_WORKERS, len(batches))
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
        futures = [pool.submit(_verify_signature_batch, garden_dir, git_prefix, b, timeout) for b in batches]
        for fut in futures:
            results.update(fut.result())
    return results


def collect_git_commits(
    garden_dir: pathlib.Path,
    *,
    window_days: int,
    as_of: datetime.datetime | None,
    timeout: float,
) -> tuple[list[CommitEvent], str]:
    """Collect commit metadata and fail-closed cryptographic signature status for the lookback window."""
    bounds, anchor_str = _resolve_window_bounds(garden_dir, window_days=window_days, as_of=as_of, timeout=timeout)
    cmd = [
        "git",
        "-c",
        "core.quotePath=false",
        "log",
        "-m",
        "--date=iso-strict",
        "--format=COMMIT%x1f%H%x1f%cI%x1f%s",
        "--name-only",
        *bounds,
    ]
    rc, out, _ = run_cmd(cmd, cwd=garden_dir, timeout=timeout)
    if rc != 0:
        if (garden_dir / ".git").exists():
            return ([CommitEvent("0000000", "", "git-log-failed", "E", ())], anchor_str)
        return ([], anchor_str)

    meta_records = _parse_commit_metadata(out)
    sig_map = _verify_commit_signatures(garden_dir, [r[0] for r in meta_records], timeout=timeout)
    events = [
        CommitEvent(sha=sha, timestamp_iso=ts, subject=sub, sig_status=sig_map.get(sha, "E"), changed_files=files)
        for sha, ts, sub, files in meta_records
    ]
    return (events, anchor_str)


def read_baseline_pillars(
    snapshot_path: pathlib.Path | None,
) -> tuple[float | None, float | None, tuple[str, ...], str]:
    """Read Pillar B/C summary fields from baseline snapshot JSON safely."""
    if snapshot_path is None or not snapshot_path.is_file():
        return (None, None, (), "unavailable")
    try:
        snap = load_snapshot_from_json(snapshot_path)
    except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError):
        return (None, None, (), "unavailable")
    warn_cells = tuple(f"{a.repo_name}({a.cell_id})" for a in snap.assignments if a.is_warning)
    return (
        snap.hook_metrics.tool_failure_rate_pct,
        snap.hook_metrics.unplanned_edit_rate_pct,
        warn_cells,
        snap.ebpf_metrics.status,
    )


def detect_github_slug(garden_dir: pathlib.Path, timeout: float) -> str | None:
    """Extract `owner/repo` slug from git origin remote URL."""
    rc, out, _ = run_cmd(["git", "remote", "get-url", "origin"], cwd=garden_dir, timeout=timeout)
    if rc != 0:
        return None
    m = _GH_SLUG_RE.search(out.strip())
    return m.group(1) if m else None


def probe_https_pages(url: str, timeout: float) -> tuple[int | None, bool | None]:
    """Probe live GitHub Pages HTTPS endpoint for status code and `/Users/` leak."""
    parsed = urllib.parse.urlsplit(url)
    if parsed.scheme != "https" or not parsed.hostname:
        return (None, None)
    path = parsed.path or "/"
    conn: http.client.HTTPSConnection | None = None
    try:
        conn = http.client.HTTPSConnection(
            parsed.hostname,
            port=parsed.port or 443,
            timeout=timeout,
            context=ssl.create_default_context(),
        )
        headers = {"User-Agent": "coralstay-garden-gate-audit/0.1", "Cache-Control": "no-cache"}
        conn.request("GET", path, headers=headers)
        resp = conn.getresponse()
        body = resp.read().decode("utf-8", errors="ignore")
        return (resp.status, bool(_USERS_PATH_RE.search(body)))
    except (OSError, http.client.HTTPException, ssl.SSLError):
        return (None, None)
    finally:
        if conn is not None:
            conn.close()


def parse_code_scanning_alerts(raw_json: str) -> tuple[int | None, int | None, int | None]:
    """Parse paginated GitHub code-scanning alerts JSON into (codeql_open, codeql_high, scorecard_open)."""
    try:
        parsed = json.loads(raw_json)
    except json.JSONDecodeError:
        return (None, None, None)
    if not isinstance(parsed, list):
        return (None, None, None)

    flat: list[object] = []
    for item in parsed:
        if isinstance(item, list):
            flat.extend(item)
        else:
            flat.append(item)

    codeql_open = 0
    codeql_high = 0
    scorecard_open = 0
    for alert in flat:
        if not isinstance(alert, dict):
            continue
        tool_name = str((alert.get("tool") or {}).get("name", ""))
        rule = alert.get("rule") or {}
        sev = str(rule.get("security_severity_level") or rule.get("severity") or "").lower()
        if tool_name == "CodeQL":
            codeql_open += 1
            if sev in ("critical", "high"):
                codeql_high += 1
        elif tool_name == "Scorecard":
            scorecard_open += 1
    return (codeql_open, codeql_high, scorecard_open)


def _parse_workflow_runs(raw_json: str) -> list[WorkflowRunRecord]:
    raw_runs = json.loads(raw_json)
    if not isinstance(raw_runs, list):
        raise TypeError("gh run list returned non-list JSON")
    runs: list[WorkflowRunRecord] = []
    for item in raw_runs:
        if not isinstance(item, dict):
            continue
        wf_name = str(item.get("workflowName", ""))
        if wf_name not in _MONITORED_WORKFLOWS:
            continue
        runs.append(
            WorkflowRunRecord(
                run_id=int(item.get("databaseId", 0)),
                workflow_name=wf_name,
                status=str(item.get("status", "")),
                conclusion=str(item.get("conclusion", "")),
                attempt=int(item.get("attempt", 1) or 1),
                created_at=str(item.get("createdAt", "")),
                updated_at=str(item.get("updatedAt", "")),
                head_sha=str(item.get("headSha", "")),
            )
        )
    return runs


def collect_remote_telemetry(garden_dir: pathlib.Path, *, pages_url: str, timeout: float) -> RemoteTelemetry:
    """Query GitHub Actions runs, CodeQL/Scorecard alerts, and live Pages HTTPS endpoint via gh CLI."""
    if shutil.which("gh") is None:
        return RemoteTelemetry("unavailable", 0, 0, None, 0, None, None, None, None, 0, None, None, "gh CLI not found")

    slug = detect_github_slug(garden_dir, timeout) or "coralstay/github-gardenning"
    rc_r, out_r, err_r = run_cmd(
        [
            "gh",
            "run",
            "list",
            "--repo",
            slug,
            "--limit",
            "30",
            "--json",
            "databaseId,workflowName,conclusion,status,createdAt,updatedAt,headSha,attempt",
        ],
        cwd=garden_dir,
        timeout=timeout,
    )
    if rc_r != 0:
        msg = err_r.strip()[:160] or "gh run list failed"
        return RemoteTelemetry("unavailable", 0, 0, None, 0, None, None, None, None, 0, None, None, msg)

    try:
        runs = _parse_workflow_runs(out_r)
    except (json.JSONDecodeError, ValueError, TypeError) as exc:
        err_msg = f"gh run JSON error: {exc}"
        return RemoteTelemetry("unavailable", 0, 0, None, 0, None, None, None, None, 0, None, None, err_msg)

    analyzed, breaches, pass_rate, flaky, mttr, ci_ok = compute_remote_run_metrics(runs)
    codeql_open: int | None = None
    codeql_high: int | None = None
    scorecard_open: int | None = None
    rc_a, out_a, _ = run_cmd(
        ["gh", "api", "--paginate", "--slurp", f"repos/{slug}/code-scanning/alerts?state=open&per_page=100"],
        cwd=garden_dir,
        timeout=timeout,
    )
    if rc_a == 0:
        codeql_open, codeql_high, scorecard_open = parse_code_scanning_alerts(out_a)

    pages_http, pages_leak = probe_https_pages(pages_url, timeout=min(timeout, 10.0))
    return RemoteTelemetry(
        status="live",
        runs_analyzed=analyzed,
        loud_breaches=breaches,
        pass_rate_pct=pass_rate,
        flaky_reruns=flaky,
        mttr_minutes=mttr,
        open_codeql_alerts=codeql_open,
        open_codeql_high_alerts=codeql_high,
        open_scorecard_alerts=scorecard_open,
        slsa_runs_passed=ci_ok,
        pages_http_status=pages_http,
        pages_has_users_leak=pages_leak,
        detail=f"Queried {slug} (CI/Pages/Security/Gate Audit) & {pages_url}",
    )


def _resolve_tool(bin_dir: pathlib.Path, name: str) -> str | None:
    cand = bin_dir / name
    if cand.is_file():
        return str(cand)
    return shutil.which(name)


def run_tool_probes(
    garden_dir: pathlib.Path,
    workspace_dir: pathlib.Path,
    timeout: float,
) -> tuple[ToolProbeResult, ...]:
    """Execute available local static and security tools (ruff, mypy, vulture, zizmor, actionlint, gitleaks)."""
    bin_dir = workspace_dir / "bin"
    py_targets = [
        p
        for p in ("garden-cli.py", "metrics", "garden", "stack", "scripts", "tests")
        if (garden_dir / p).exists()
    ]
    wf_dir = garden_dir / ".github" / "workflows"
    wf_rel = ".github/workflows"
    wf_files = (
        sorted(f"{wf_rel}/{p.name}" for p in list(wf_dir.glob("*.yml")) + list(wf_dir.glob("*.yaml")))
        if wf_dir.is_dir()
        else []
    )
    uvx_exe = shutil.which("uvx")
    mypy_exe = _resolve_tool(bin_dir, "mypy")
    zizmor_exe = _resolve_tool(bin_dir, "zizmor")
    ruff_exe = _resolve_tool(bin_dir, "ruff")
    vulture_exe = _resolve_tool(bin_dir, "vulture")
    actionlint_exe = _resolve_tool(bin_dir, "actionlint")
    gitleaks_exe = _resolve_tool(bin_dir, "gitleaks")
    sh_exe = _resolve_tool(bin_dir, "source-header")

    specs: list[tuple[str, list[str] | None]] = [
        ("ruff", [ruff_exe, "check", *py_targets] if ruff_exe else None),
        ("mypy", [mypy_exe, *py_targets] if mypy_exe else ([uvx_exe, "mypy", *py_targets] if uvx_exe else None)),
        ("vulture", [vulture_exe, "--min-confidence", "80", *py_targets] if vulture_exe else None),
        (
            "zizmor",
            [zizmor_exe, "--persona", "pedantic", wf_rel]
            if zizmor_exe
            else ([uvx_exe, "zizmor", "--persona", "pedantic", wf_rel] if uvx_exe else None),
        ),
        ("actionlint", [actionlint_exe, *wf_files] if (wf_files and actionlint_exe) else None),
        ("gitleaks", [gitleaks_exe, "dir", ".", "--no-banner"] if gitleaks_exe else None),
        ("source-header", [sh_exe, "lint", "--strict", *py_targets] if sh_exe else None),
    ]

    results: list[ToolProbeResult] = []
    for label, cmd in specs:
        if cmd is None:
            results.append(ToolProbeResult(label, "SKIP", 0, "tool not installed"))
            continue
        rc, out, err = run_cmd(cmd, cwd=garden_dir, timeout=timeout)
        combined = (err or out).strip()
        summary = combined.splitlines()[-1][:140] if combined else ("0 issues" if rc == 0 else "failed")
        results.append(ToolProbeResult(label, "PASS" if rc == 0 else "FAIL", rc, summary))
    return tuple(results)
