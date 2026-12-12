# ---
# title: garden-gate-audit-telemetry-remote
# description: gate-audit 원격 GitHub API·Pages HTTPS 프로브 및 로컬 보안도구 실행기
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] --online 원격 GitHub Actions·Code Scanning·Pages HTTPS 조회와 --with-tools
#   로컬 정적/보안 도구 오케스트레이션을 로컬 Git 텔레메트리와 분리해 변경 축을 나눈다.
# [동작] 입력: 저장소 경로·Pages URL·타임아웃 → 처리: ① gh run list / code-scanning API
#   파싱 ② TLS 검증 기반 HTTPS Pages 스모크 ③ 가용 로컬 도구 순차 실행 →
#   출력: RemoteTelemetry 또는 ToolProbeResult 튜플.
# [확인] tests/test_gate_audit.py·E7/RT-FO 카나리아 자가검증 통과로 확인.
# [한계] 오프라인 모드에서는 원격 호출을 수행하지 않으며 --online 지정 시에만 호출한다.
"""GitHub Actions/Code Scanning API probes, live Pages HTTPS check, and local tool runner."""

from __future__ import annotations

import http.client
import json
import pathlib
import re
import shutil
import ssl
import urllib.parse

from garden.gate_audit.models import RemoteTelemetry, ToolProbeResult, WorkflowRunRecord
from garden.gate_audit.scoring import compute_remote_run_metrics
from garden.gate_audit.telemetry_git import run_cmd

_GH_SLUG_RE = re.compile(r"github\.com[:/]([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+?)(?:\.git)?$")
_USERS_PATH_RE = re.compile(r"/Users/[A-Za-z0-9._-]+", re.IGNORECASE)
_MONITORED_WORKFLOWS = frozenset({"CI", "Pages", "Security", "Gate Audit"})
DEFAULT_PAGES_URL = "https://coralstay.github.io/github-gardenning/"
_RUN_JSON_FIELDS = (
    "databaseId,workflowName,conclusion,status,createdAt,updatedAt,headSha,attempt"
)


def detect_github_slug(garden_dir: pathlib.Path, timeout: float) -> str | None:
    """Extract `owner/repo` slug from git origin remote URL."""
    rc, out, _ = run_cmd(["git", "remote", "get-url", "origin"], cwd=garden_dir, timeout=timeout)
    if rc != 0:
        return None
    match = _GH_SLUG_RE.search(out.strip())
    return match.group(1) if match else None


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
        headers = {
            "User-Agent": "coralstay-garden-gate-audit/0.1",
            "Cache-Control": "no-cache",
        }
        conn.request("GET", path, headers=headers)
        resp = conn.getresponse()
        body = resp.read().decode("utf-8", errors="ignore")
        return (resp.status, bool(_USERS_PATH_RE.search(body)))
    except (OSError, http.client.HTTPException, ssl.SSLError):
        return (None, None)
    finally:
        if conn is not None:
            conn.close()


def _flatten_alert_pages(parsed: list[object]) -> list[object]:
    flat: list[object] = []
    for item in parsed:
        if isinstance(item, list):
            flat.extend(item)
        else:
            flat.append(item)
    return flat


def parse_code_scanning_alerts(raw_json: str) -> tuple[int | None, int | None, int | None]:
    """Parse paginated GitHub code-scanning alerts into (codeql_open, high, scorecard_open)."""
    try:
        parsed = json.loads(raw_json)
    except json.JSONDecodeError:
        return (None, None, None)
    if not isinstance(parsed, list):
        return (None, None, None)

    codeql_open = 0
    codeql_high = 0
    scorecard_open = 0
    for alert in _flatten_alert_pages(parsed):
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


def _unavailable_remote(detail: str) -> RemoteTelemetry:
    return RemoteTelemetry(
        "unavailable", 0, 0, None, 0, None, None, None, None, 0, None, None, detail
    )


def _fetch_code_scanning_counts(
    garden_dir: pathlib.Path,
    slug: str,
    timeout: float,
) -> tuple[int | None, int | None, int | None]:
    endpoint = f"repos/{slug}/code-scanning/alerts?state=open&per_page=100"
    rc_a, out_a, _ = run_cmd(
        ["gh", "api", "--paginate", "--slurp", endpoint],
        cwd=garden_dir,
        timeout=timeout,
    )
    if rc_a != 0:
        return (None, None, None)
    return parse_code_scanning_alerts(out_a)


def collect_remote_telemetry(
    garden_dir: pathlib.Path,
    *,
    pages_url: str,
    timeout: float,
) -> RemoteTelemetry:
    """Query GitHub Actions runs, CodeQL/Scorecard alerts, and live Pages via gh CLI."""
    if shutil.which("gh") is None:
        return _unavailable_remote("gh CLI not found")

    slug = detect_github_slug(garden_dir, timeout) or "coralstay/github-gardenning"
    rc_r, out_r, err_r = run_cmd(
        ["gh", "run", "list", "--repo", slug, "--limit", "30", "--json", _RUN_JSON_FIELDS],
        cwd=garden_dir,
        timeout=timeout,
    )
    if rc_r != 0:
        return _unavailable_remote(err_r.strip()[:160] or "gh run list failed")

    try:
        runs = _parse_workflow_runs(out_r)
    except (json.JSONDecodeError, ValueError, TypeError) as exc:
        return _unavailable_remote(f"gh run JSON error: {exc}")

    analyzed, breaches, pass_rate, flaky, mttr, ci_ok = compute_remote_run_metrics(runs)
    cq_open, cq_high, sc_open = _fetch_code_scanning_counts(garden_dir, slug, timeout)
    pages_http, pages_leak = probe_https_pages(pages_url, timeout=min(timeout, 10.0))
    return RemoteTelemetry(
        status="live",
        runs_analyzed=analyzed,
        loud_breaches=breaches,
        pass_rate_pct=pass_rate,
        flaky_reruns=flaky,
        mttr_minutes=mttr,
        open_codeql_alerts=cq_open,
        open_codeql_high_alerts=cq_high,
        open_scorecard_alerts=sc_open,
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


def _cmd_with_fallback(
    exe: str | None,
    uvx_exe: str | None,
    tool_name: str,
    args: list[str],
) -> list[str] | None:
    if exe:
        return [exe, *args]
    if uvx_exe:
        return [uvx_exe, tool_name, *args]
    return None


def _cmd_if_present(exe: str | None, args: list[str]) -> list[str] | None:
    return [exe, *args] if exe else None


def _build_tool_probe_specs(
    garden_dir: pathlib.Path,
    workspace_dir: pathlib.Path,
) -> list[tuple[str, list[str] | None]]:
    bin_dir = workspace_dir / "bin"
    candidates = ("garden-cli.py", "metrics", "garden", "stack", "scripts", "tests")
    py_targets = [p for p in candidates if (garden_dir / p).exists()]
    wf_dir = garden_dir / ".github" / "workflows"
    wf_rel = ".github/workflows"
    wf_files: list[str] = []
    if wf_dir.is_dir():
        wf_paths = list(wf_dir.glob("*.yml")) + list(wf_dir.glob("*.yaml"))
        wf_files = sorted(f"{wf_rel}/{p.name}" for p in wf_paths)

    uvx_exe = shutil.which("uvx")
    actionlint_exe = _resolve_tool(bin_dir, "actionlint") if wf_files else None
    return [
        ("ruff", _cmd_if_present(_resolve_tool(bin_dir, "ruff"), ["check", *py_targets])),
        ("mypy", _cmd_with_fallback(_resolve_tool(bin_dir, "mypy"), uvx_exe, "mypy", py_targets)),
        (
            "vulture",
            _cmd_if_present(
                _resolve_tool(bin_dir, "vulture"),
                ["--min-confidence", "80", *py_targets],
            ),
        ),
        (
            "zizmor",
            _cmd_with_fallback(
                _resolve_tool(bin_dir, "zizmor"),
                uvx_exe,
                "zizmor",
                ["--persona", "pedantic", wf_rel],
            ),
        ),
        ("actionlint", _cmd_if_present(actionlint_exe, wf_files)),
        (
            "gitleaks",
            _cmd_if_present(_resolve_tool(bin_dir, "gitleaks"), ["dir", ".", "--no-banner"]),
        ),
        (
            "source-header",
            _cmd_if_present(
                _resolve_tool(bin_dir, "source-header"),
                ["lint", "--strict", *py_targets],
            ),
        ),
    ]


def run_tool_probes(
    garden_dir: pathlib.Path,
    workspace_dir: pathlib.Path,
    timeout: float,
) -> tuple[ToolProbeResult, ...]:
    """Execute available local static and security tools (--with-tools)."""
    results: list[ToolProbeResult] = []
    for label, cmd in _build_tool_probe_specs(garden_dir, workspace_dir):
        if cmd is None:
            results.append(ToolProbeResult(label, "SKIP", 0, "tool not installed"))
            continue
        rc, out, err = run_cmd(cmd, cwd=garden_dir, timeout=timeout)
        combined = (err or out).strip()
        fallback = "0 issues" if rc == 0 else "failed"
        summary = combined.splitlines()[-1][:140] if combined else fallback
        results.append(ToolProbeResult(label, "PASS" if rc == 0 else "FAIL", rc, summary))
    return tuple(results)


__all__ = [
    "DEFAULT_PAGES_URL",
    "collect_remote_telemetry",
    "detect_github_slug",
    "parse_code_scanning_alerts",
    "probe_https_pages",
    "run_tool_probes",
]
