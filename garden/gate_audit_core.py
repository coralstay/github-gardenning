# ---
# title: garden-gate-audit-core
# description: CI/CD 방어 태세(G1-G12) 및 게이트 누출·돌파(E1-E8) 정량 계측을 위한 순수 함수형 코어 및 불변 도메인 모델
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] CI 게이트 정상 작동 여부(Posture)와 녹색 CI를 통과해 빠져나간 결함(Silent Escape)을
#   I/O 없는 순수 함수형 코어로 계산해야 결정론·프로퍼티 테스트·오프라인 재현성이 보장된다.
# [동작] 입력: GateCheck 목록·CommitEvent 목록·WorkflowRunRecord 목록·ToolProbeResult 목록 → 처리:
#   Q_fix 재작업률·폐쇄 루프 수정률(Closed-Loop Fix %)·DORA MTTR·Flaky 재실행·종합 판정 계산 →
#   출력: 불변 GateAuditReport 및 Markdown/JSON 렌더링 문자열.
# [확인] tests/test_gate_audit.py 단위/회귀 테스트 및 tests/test_fitness_and_mutation.py 순수 코어 AST 검증으로 확인.
# [한계] 실제 git/gh/HTTPS 조회와 파일 시스템 검사는 셸 어댑터(garden/gate_audit.py)에 위임한다.
"""Pure functional core and immutable value objects for CI/CD gate posture and escape telemetry."""

from __future__ import annotations

import datetime
import json
import re
from collections.abc import Sequence
from dataclasses import asdict, dataclass
from typing import Any

GATE_AUDIT_SCHEMA_VERSION = "1.0.0"

_FIX_SUBJECT_RE = re.compile(r"^(?:fix|hotfix|bugfix|revert)(?:\([^)]*\))?!?:\s*", re.IGNORECASE)
_REVERT_PREFIX_RE = re.compile(r'^Revert\s+"', re.IGNORECASE)
_SYNC_NOISE_RE = re.compile(r"^(?:docs|chore)\((?:sync|garden-sync)\):\s*", re.IGNORECASE)
_MERGE_NOISE_RE = re.compile(r"^Merge\s+(?:pull request|branch)\b", re.IGNORECASE)


@dataclass(frozen=True)
class GateCheck:
    """Single verifiable CI/CD defense posture gate (G1..G12)."""

    gate_id: str
    name: str
    sources: tuple[str, ...]
    status: str  # "PASS" | "WARN" | "FAIL"
    metric: str
    detail: str


@dataclass(frozen=True)
class CommitEvent:
    """Immutable git commit observation used to compute Silent Escape metrics (E1..E4)."""

    sha: str
    timestamp_iso: str
    subject: str
    sig_status: str  # git %G? ("G", "N", "U", "B", ...)
    changed_files: tuple[str, ...]


@dataclass(frozen=True)
class EscapeSummary:
    """Quantified Silent Escape and bypass signals computed from git history and baseline pillars."""

    window_days: int
    total_commits: int
    work_commits: int
    fix_commits: int
    q_fix_pct: float | None
    quality_status: str  # "low_sample" | "healthy" | "watch" | "rework_alert"
    closed_loop_fixes: int
    closed_loop_fix_rate_pct: float | None
    open_loop_fixes: tuple[str, ...]
    gate_change_commits: tuple[str, ...]
    unsigned_commits: int
    pillar_b_tool_fail_pct: float | None
    pillar_b_unplanned_pct: float | None
    warning_cells: tuple[str, ...]
    ebpf_status: str


@dataclass(frozen=True)
class WorkflowRunRecord:
    """Immutable GitHub Actions workflow run record for DORA MTTR and Flaky analysis (E5..E6)."""

    run_id: int
    workflow_name: str
    status: str
    conclusion: str
    attempt: int
    created_at: str
    updated_at: str
    head_sha: str


@dataclass(frozen=True)
class RemoteTelemetry:
    """Opt-in live GitHub Actions, Code Scanning, SLSA, and Pages smoke telemetry (E5..E8)."""

    status: str  # "offline" | "live" | "unavailable"
    runs_analyzed: int
    loud_breaches: int
    pass_rate_pct: float | None
    flaky_reruns: int
    mttr_minutes: float | None
    open_codeql_alerts: int | None
    open_codeql_high_alerts: int | None
    open_scorecard_alerts: int | None
    slsa_runs_passed: int
    pages_http_status: int | None
    pages_has_users_leak: bool | None
    detail: str


@dataclass(frozen=True)
class ToolProbeResult:
    """Execution outcome of an orchestrated local static/security tool (--with-tools)."""

    tool: str
    status: str  # "PASS" | "FAIL" | "SKIP"
    exit_code: int
    detail: str


@dataclass(frozen=True)
class TestValueScorecard:
    """Khorikov Ch.4 §4.4.1 multiplicative test value proxy: V_test = P_reg * R_ref * F_fast * M_maint."""

    protection_against_regressions: float
    resistance_to_refactoring: float
    fast_feedback: float
    maintainability: float
    value: float
    status: str  # "HEALTHY" | "WATCH" | "BREACH"
    active_tests: int
    real_asserts: int
    mutation_tests: int
    brittle_tests: int
    avg_test_lines: float
    measured_coverage_pct: float | None
    proxy_note: str


@dataclass(frozen=True)
class GateAuditReport:
    """Aggregated deterministic CI/CD gate posture and escape telemetry report."""

    schema_version: str
    generated_at: str
    repo_name: str
    posture_passed: int
    posture_total: int
    posture_score_pct: float
    verdict: str  # "HEALTHY" | "WATCH" | "BREACH"
    checks: tuple[GateCheck, ...]
    escape: EscapeSummary
    remote: RemoteTelemetry
    tool_probes: tuple[ToolProbeResult, ...]
    findings: tuple[str, ...]
    test_value: TestValueScorecard | None = None

    def to_dict(self) -> dict[str, Any]:
        """Serialize GateAuditReport into a canonical JSON-compatible dictionary."""
        return asdict(self)


def is_sync_or_merge_noise(subject: str) -> bool:
    """Return True for automated sync or merge commits excluded from effective work count."""
    text = subject.strip()
    return bool(_SYNC_NOISE_RE.match(text) or _MERGE_NOISE_RE.match(text))


def is_fix_commit(subject: str) -> bool:
    """Return True if commit subject represents a post-merge fix or revert (escape indicator)."""
    text = subject.strip()
    if is_sync_or_merge_noise(text):
        return False
    return bool(_FIX_SUBJECT_RE.match(text) or _REVERT_PREFIX_RE.match(text))


def _norm_rel(path_str: str) -> str:
    norm = path_str.replace("\\", "/")
    while norm.startswith("./"):
        norm = norm[2:]
    return norm


_BAD_SIG_STATUSES = frozenset({"", "N", "B", "E", "X", "Y", "R"})
_FAILURE_CONCLUSIONS = frozenset({"failure", "timed_out", "startup_failure", "action_required"})
_GATE_WATCH_FILES = frozenset(
    {
        "pyproject.toml",
        ".tool-versions",
        "tests/test_fitness_and_mutation.py",
        "garden/gate_audit.py",
        "garden/gate_audit_core.py",
        "garden/gate_audit_selftest.py",
        "garden/checker.py",
        "garden/markdown_schema.py",
        "garden/doc_commands.py",
    }
)


def closes_escape_loop(changed_files: Sequence[str]) -> bool:
    """Return True iff a fix commit also updated real test files, workflows, or pyproject.toml rules."""
    for rel in changed_files:
        norm = _norm_rel(rel)
        if norm.startswith("tests/test_") and norm.endswith(".py"):
            return True
        if norm.startswith(".github/workflows/") and norm.endswith((".yml", ".yaml")):
            return True
        if norm == "pyproject.toml":
            return True
    return False


def touches_gate_config(changed_files: Sequence[str]) -> bool:
    """Return True iff a commit modified CI/CD workflows, security policies, or gate enforcement code."""
    for rel in changed_files:
        norm = _norm_rel(rel)
        if norm.startswith((".github/", "catalog/tech-stack/")) or norm in _GATE_WATCH_FILES:
            return True
    return False


def compute_escape_metrics(
    commits: Sequence[CommitEvent],
    *,
    window_days: int = 30,
    min_sample: int = 5,
    pillar_b_tool_fail_pct: float | None = None,
    pillar_b_unplanned_pct: float | None = None,
    warning_cells: Sequence[str] = (),
    ebpf_status: str = "not_connected",
) -> EscapeSummary:
    """Compute E1..E4 and Pillar B/C escape telemetry purely from commit events and baseline values."""
    work_commits = 0
    fix_commits = 0
    closed_loop_fixes = 0
    open_loop: list[str] = []
    gate_changes: list[str] = []
    unsigned_commits = 0

    for ev in commits:
        if ev.sig_status in _BAD_SIG_STATUSES:
            unsigned_commits += 1
        if touches_gate_config(ev.changed_files):
            gate_changes.append(f"{ev.sha[:7]} {ev.subject}")
        if is_sync_or_merge_noise(ev.subject):
            continue
        work_commits += 1
        if is_fix_commit(ev.subject):
            fix_commits += 1
            if closes_escape_loop(ev.changed_files):
                closed_loop_fixes += 1
            else:
                open_loop.append(f"{ev.sha[:7]} {ev.subject}")

    if work_commits > 0:
        q_fix_pct: float | None = round(100.0 * fix_commits / work_commits, 2)
    else:
        q_fix_pct = None

    if work_commits < min_sample:
        quality_status = "low_sample"
    elif 100 * fix_commits <= 15 * work_commits:
        quality_status = "healthy"
    elif 100 * fix_commits <= 25 * work_commits:
        quality_status = "watch"
    else:
        quality_status = "rework_alert"

    closed_rate = round(100.0 * closed_loop_fixes / fix_commits, 2) if fix_commits > 0 else None

    return EscapeSummary(
        window_days=window_days,
        total_commits=len(commits),
        work_commits=work_commits,
        fix_commits=fix_commits,
        q_fix_pct=q_fix_pct,
        quality_status=quality_status,
        closed_loop_fixes=closed_loop_fixes,
        closed_loop_fix_rate_pct=closed_rate,
        open_loop_fixes=tuple(open_loop),
        gate_change_commits=tuple(gate_changes),
        unsigned_commits=unsigned_commits,
        pillar_b_tool_fail_pct=pillar_b_tool_fail_pct,
        pillar_b_unplanned_pct=pillar_b_unplanned_pct,
        warning_cells=tuple(warning_cells),
        ebpf_status=ebpf_status,
    )


def _parse_iso_utc(raw: str) -> datetime.datetime | None:
    text = raw.strip()
    if not text:
        return None
    if text.endswith("Z"):
        text = text[:-1] + "+00:00"
    try:
        dt = datetime.datetime.fromisoformat(text)
    except ValueError:
        return None
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=datetime.timezone.utc)
    return dt.astimezone(datetime.timezone.utc)


def compute_remote_run_metrics(
    runs: Sequence[WorkflowRunRecord],
) -> tuple[int, int, float | None, int, float | None, int]:
    """Compute (runs_analyzed, loud_breaches, pass_rate_pct, flaky_reruns, mttr_minutes, slsa_ci_successes)."""
    completed = [r for r in runs if r.status == "completed" and (r.conclusion == "success" or r.conclusion in _FAILURE_CONCLUSIONS)]
    if not completed:
        return (0, 0, None, 0, None, 0)

    loud_breaches = sum(1 for r in completed if r.conclusion in _FAILURE_CONCLUSIONS)
    successes = sum(1 for r in completed if r.conclusion == "success")
    pass_rate = round(100.0 * successes / len(completed), 2)
    flaky_reruns = sum(1 for r in completed if r.attempt > 1)
    ci_successes = sum(1 for r in completed if r.workflow_name == "CI" and r.conclusion == "success")

    # Group per workflow chronologically to compute DORA MTTR (failure -> next success)
    by_wf: dict[str, list[tuple[datetime.datetime, WorkflowRunRecord]]] = {}
    for r in completed:
        dt = _parse_iso_utc(r.updated_at) or _parse_iso_utc(r.created_at)
        if dt is None:
            continue
        by_wf.setdefault(r.workflow_name, []).append((dt, r))

    recovery_minutes: list[float] = []
    for items in by_wf.values():
        items.sort(key=lambda pair: (pair[0], pair[1].run_id))
        first_fail_ts: datetime.datetime | None = None
        for dt, rec in items:
            if rec.conclusion in _FAILURE_CONCLUSIONS:
                if first_fail_ts is None:
                    first_fail_ts = dt
            elif rec.conclusion == "success" and first_fail_ts is not None:
                delta_min = max(0.0, (dt - first_fail_ts).total_seconds() / 60.0)
                recovery_minutes.append(delta_min)
                first_fail_ts = None

    mttr = round(sum(recovery_minutes) / len(recovery_minutes), 2) if recovery_minutes else None
    return (len(completed), loud_breaches, pass_rate, flaky_reruns, mttr, ci_successes)


def _evaluate_remote_findings(remote: RemoteTelemetry) -> list[str]:
    """Return fail-closed breach findings for live or unavailable remote telemetry."""
    if remote.status == "unavailable":
        return [f"[BREACH] E5-E8 remote online telemetry unavailable (fail-closed): {remote.detail}"]
    if remote.status != "live":
        return []
    findings: list[str] = []
    if remote.runs_analyzed == 0:
        findings.append("[BREACH] E5 zero completed workflow runs returned in live telemetry")
    if remote.flaky_reruns > 0:
        findings.append(f"[BREACH] E6 flaky workflow reruns detected: {remote.flaky_reruns}")
    if remote.open_codeql_high_alerts is None:
        findings.append("[BREACH] E7 Code Scanning API unavailable (fail-closed)")
    elif remote.open_codeql_high_alerts > 0:
        findings.append(f"[BREACH] E7 open high/critical CodeQL alerts: {remote.open_codeql_high_alerts}")
    if remote.pages_http_status is None:
        findings.append("[BREACH] E8 live GitHub Pages probe unreachable (fail-closed)")
    elif remote.pages_http_status != 200:
        findings.append(f"[BREACH] E8 live GitHub Pages HTTP {remote.pages_http_status} != 200")
    if remote.pages_has_users_leak is True:
        findings.append("[BREACH] E8 live GitHub Pages HTML leaked /Users/ path")
    return findings


def compute_khorikov_test_value(
    *,
    active_tests: int,
    real_asserts: int,
    skipped_tests: int,
    mutation_tests: int,
    brittle_tests: int,
    avg_test_lines: float,
    coverage_pct: float | None,
    coverage_floor_active: bool,
    fast_deep_split_active: bool,
    fast_gate_timeout_min: int | None,
    flaky_reruns: int,
    noqa_count: int,
    type_ignore_count: int,
    zero_deps: bool,
) -> TestValueScorecard:
    """Compute Khorikov Ch.4 §4.4.1 multiplicative test value proxy across the 4 pillars in [0, 1]."""
    if active_tests <= 0 or real_asserts <= 0 or mutation_tests <= 0:
        p_reg = 0.0
    else:
        assert_factor = min(1.0, active_tests / 75.0) * min(1.0, real_asserts / 500.0)
        mut_factor = min(1.0, mutation_tests / 4.0)
        cov_factor = (
            min(1.0, max(0.0, coverage_pct / 80.0))
            if coverage_pct is not None
            else (1.0 if coverage_floor_active else 0.0)
        )
        p_reg = round(assert_factor * mut_factor * cov_factor, 4)

    if active_tests <= 0 or brittle_tests >= active_tests:
        r_ref = 0.0
    else:
        non_brittle = max(0.0, 1.0 - (brittle_tests / active_tests))
        flaky_factor = max(0.0, 1.0 - min(1.0, flaky_reruns * 0.25))
        r_ref = round(non_brittle * flaky_factor, 4)

    if fast_gate_timeout_min is None or fast_gate_timeout_min <= 0:
        f_fast = 0.0
    elif fast_deep_split_active and fast_gate_timeout_min <= 5:
        f_fast = 1.0
    elif fast_gate_timeout_min <= 15:
        f_fast = round(max(0.25, 1.0 - (fast_gate_timeout_min - 5) / 15.0), 4)
    else:
        f_fast = 0.1

    if active_tests <= 0:
        m_maint = 0.0
    else:
        len_factor = 1.0 if avg_test_lines <= 50.0 else max(0.0, 1.0 - (avg_test_lines - 50.0) / 100.0)
        supp_penalty = min(
            1.0,
            (skipped_tests * 0.25) + (type_ignore_count * 0.5) + (max(0, noqa_count - 6) * 0.1),
        )
        dep_factor = 1.0 if zero_deps else 0.85
        m_maint = round(max(0.0, len_factor * (1.0 - supp_penalty) * dep_factor), 4)

    value = round(p_reg * r_ref * f_fast * m_maint, 4)
    if value == 0.0:
        status = "BREACH"
    elif value < 0.5 or min(p_reg, r_ref, f_fast, m_maint) < 0.7:
        status = "WATCH"
    else:
        status = "HEALTHY"

    return TestValueScorecard(
        protection_against_regressions=p_reg,
        resistance_to_refactoring=r_ref,
        fast_feedback=f_fast,
        maintainability=m_maint,
        value=value,
        status=status,
        active_tests=active_tests,
        real_asserts=real_asserts,
        mutation_tests=mutation_tests,
        brittle_tests=brittle_tests,
        avg_test_lines=round(avg_test_lines, 1),
        measured_coverage_pct=coverage_pct,
        proxy_note="Deterministic proxy for Khorikov Ch.4 §4.4.1 (domain significance & semantic refactoring resistance require human review)",
    )


def evaluate_gate_verdict(
    checks: Sequence[GateCheck],
    escape: EscapeSummary,
    remote: RemoteTelemetry,
    tool_probes: Sequence[ToolProbeResult],
    test_value: TestValueScorecard | None = None,
) -> tuple[str, tuple[str, ...]]:
    """Derive deterministic overall verdict (HEALTHY | WATCH | BREACH) and prioritized findings."""
    findings: list[str] = []
    breach = False
    watch = False

    for chk in checks:
        if chk.status == "FAIL":
            breach = True
            findings.append(f"[BREACH] {chk.gate_id} ({chk.name}): {chk.detail}")
        elif chk.status == "WARN":
            watch = True
            findings.append(f"[WATCH] {chk.gate_id} ({chk.name}): {chk.detail}")

    for probe in tool_probes:
        if probe.status == "FAIL":
            breach = True
            findings.append(f"[BREACH] tool.{probe.tool}: {probe.detail}")

    if escape.unsigned_commits > 0:
        breach = True
        findings.append(f"[BREACH] E4 unsigned commits detected in window: {escape.unsigned_commits}")
    if escape.quality_status == "rework_alert":
        breach = True
        findings.append(f"[BREACH] E1 Q_fix rework_alert ({escape.q_fix_pct}% > 25%)")
    elif escape.quality_status == "watch":
        watch = True
        findings.append(f"[WATCH] E1 Q_fix watch ({escape.q_fix_pct}% in 15..25%)")

    if escape.fix_commits > 0 and escape.closed_loop_fix_rate_pct is not None and escape.closed_loop_fix_rate_pct < 70.0:
        watch = True
        findings.append(
            f"[WATCH] E2 closed-loop fix rate {escape.closed_loop_fix_rate_pct}% "
            f"({escape.closed_loop_fixes}/{escape.fix_commits} fix commits added tests/rules)"
        )

    remote_findings = _evaluate_remote_findings(remote)
    if remote_findings:
        breach = True
        findings.extend(remote_findings)

    if test_value is not None:
        if test_value.status == "BREACH":
            breach = True
            findings.append(
                f"[BREACH] Khorikov Test Value V_test={test_value.value:.4f} (zero-pillar collapse: "
                f"P_reg={test_value.protection_against_regressions}, R_ref={test_value.resistance_to_refactoring}, "
                f"F_fast={test_value.fast_feedback}, M_maint={test_value.maintainability})"
            )
        elif test_value.status == "WATCH":
            watch = True
            findings.append(
                f"[WATCH] Khorikov Test Value V_test={test_value.value:.4f} "
                f"(P_reg={test_value.protection_against_regressions}, R_ref={test_value.resistance_to_refactoring}, "
                f"F_fast={test_value.fast_feedback}, M_maint={test_value.maintainability})"
            )

    if breach:
        return ("BREACH", tuple(findings))
    if watch:
        return ("WATCH", tuple(findings))
    return ("HEALTHY", tuple(findings))


def _fmt_opt(val: float | None, suffix: str = "") -> str:
    return "N/A" if val is None else f"{val:g}{suffix}"


def render_gate_audit_markdown(report: GateAuditReport) -> str:
    """Render GateAuditReport as concise, scannable Markdown scorecard for terminals and Step Summaries."""
    lines: list[str] = [
        f"# `garden gate-audit` Scorecard (`{report.verdict}`)",
        "",
        f"- **Repository**: `{report.repo_name}` · **Generated**: `{report.generated_at}`",
        f"- **Posture (`G1`~`G12`)**: **`{report.posture_passed}/{report.posture_total}`** (`{report.posture_score_pct:.1f}%`) · **Remote Telemetry**: `{report.remote.status}`",
        "",
        "## 1. Defense Posture (`G1`~`G12`)",
        "",
        "| Gate | Name | Status | Metric | Sources | Detail |",
        "| :---: | :--- | :---: | :--- | :--- | :--- |",
    ]
    for c in report.checks:
        srcs = ", ".join(c.sources)
        lines.append(f"| `{c.gate_id}` | {c.name} | `{c.status}` | `{c.metric}` | `{srcs}` | {c.detail} |")

    e = report.escape
    lines.extend(
        [
            "",
            f"## 2. Gate Breach & Silent Escape Telemetry (`E1`~`E8`, {e.window_days}d window)",
            "",
            "| Signal | Metric | Status / Note |",
            "| :--- | :--- | :--- |",
            f"| **`E1` Post-Green Rework (`Q_fix`)** | `{_fmt_opt(e.q_fix_pct, '%')}` (`{e.fix_commits}/{e.work_commits}` work commits) | `{e.quality_status}` |",
            f"| **`E2` Closed-Loop Fix Ratio** | `{_fmt_opt(e.closed_loop_fix_rate_pct, '%')}` (`{e.closed_loop_fixes}/{e.fix_commits}` paired w/ `tests/` or `.github/`) | Open-loop fixes: `{len(e.open_loop_fixes)}` |",
            f"| **`E3` Gate Config Touches** | `{len(e.gate_change_commits)}` commit(s) modified `.github/workflows/` or `pyproject.toml` | Audit diffs via `git log -p .github/` |",
            f"| **`E4` Unsigned Commits** | `{e.unsigned_commits}` / `{e.total_commits}` commits | Target: `0` |",
        ]
    )
    r = report.remote
    if r.status == "live":
        lines.extend(
            [
                f"| **`E5` Remote Loud Breaches & MTTR** | `{r.loud_breaches}/{r.runs_analyzed}` failed (pass `{_fmt_opt(r.pass_rate_pct, '%')}`), MTTR `{_fmt_opt(r.mttr_minutes, ' min')}` | Source: `gh run list` |",
                f"| **`E6` Flaky Re-runs (`attempt > 1`)** | `{r.flaky_reruns}` | Target: `0` |",
                f"| **`E7` Code Scanning & SLSA** | CodeQL open `{r.open_codeql_alerts}` (high: `{r.open_codeql_high_alerts}`), Scorecard `{r.open_scorecard_alerts}`, CI green `{r.slsa_runs_passed}` | Source: `gh api` |",
                f"| **`E8` Pillars B/C & Live Pages** | `E_tool={_fmt_opt(e.pillar_b_tool_fail_pct, '%')}`, `V_plan={_fmt_opt(e.pillar_b_unplanned_pct, '%')}`, `eBPF={e.ebpf_status}`, Pages HTTP `{r.pages_http_status}` | `/Users/` leak: `{r.pages_has_users_leak}` |",
            ]
        )
    else:
        lines.append(
            f"| **`E5`~`E8` Remote & Pillars B/C** | `remote={r.status}` · `E_tool={_fmt_opt(e.pillar_b_tool_fail_pct, '%')}` · `V_plan={_fmt_opt(e.pillar_b_unplanned_pct, '%')}` · `eBPF={e.ebpf_status}` | Pass `--online` for live `gh`/Pages telemetry |"
        )

    if e.open_loop_fixes:
        lines.extend(["", "### Open-Loop Fixes (No `tests/` or `.github/` Update)", ""])
        for item in e.open_loop_fixes[:10]:
            lines.append(f"- `{item}`")

    if report.tool_probes:
        lines.extend(["", "## 3. Orchestrated Tool Probes (`--with-tools`)", "", "| Tool | Status | Exit | Detail |", "| :--- | :---: | :---: | :--- |"])
        for p in report.tool_probes:
            lines.append(f"| `{p.tool}` | `{p.status}` | `{p.exit_code}` | {p.detail} |")

    tv = report.test_value
    if tv is not None:
        lines.extend(
            [
                "",
                f"## 4. Khorikov Test Value Scorecard (`V_test = P_reg × R_ref × F_fast × M_maint = {tv.value:.4f}` · `{tv.status}`)",
                "",
                "| Pillar (`SRC-06` Ch.4 §4.4.1) | Score (`0..1`) | Deterministic Proxy Basis |",
                "| :--- | :---: | :--- |",
                f"| **Protection against regressions (`P_reg`)** | `{tv.protection_against_regressions:.4f}` | `tests={tv.active_tests}`, `asserts={tv.real_asserts}`, `mut={tv.mutation_tests}`, `cov={_fmt_opt(tv.measured_coverage_pct, '%')}` |",
                f"| **Resistance to refactoring (`R_ref`)** | `{tv.resistance_to_refactoring:.4f}` | `brittle_mock_tests={tv.brittle_tests}/{tv.active_tests}` (0 private/mock interaction coupling) |",
                f"| **Fast feedback (`F_fast`)** | `{tv.fast_feedback:.4f}` | `fast-gate` / `deep-gate` split & `timeout-minutes <= 5` |",
                f"| **Maintainability (`M_maint`)** | `{tv.maintainability:.4f}` | `avg_test_lines={tv.avg_test_lines}`, suppression & zero-deps hygiene |",
                f"| **Product (`V_test`)** | **`{tv.value:.4f}`** | **`{tv.status}`** — {tv.proxy_note} |",
            ]
        )

    if report.findings:
        lines.extend(["", "## 5. Prioritized Findings", ""])
        for f in report.findings:
            lines.append(f"- {f}")

    return "\n".join(lines) + "\n"


def render_gate_audit_json(report: GateAuditReport) -> str:
    """Render GateAuditReport as canonical sorted JSON."""
    return json.dumps(report.to_dict(), ensure_ascii=False, indent=2, sort_keys=True) + "\n"
