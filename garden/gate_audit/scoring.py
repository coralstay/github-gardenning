# ---
# title: garden-gate-audit-scoring
# description: gate-audit 누출(E1-E8)·DORA MTTR·코리코프 4기둥·종합 판정 순수 계산 엔진
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] CI 게이트 누출률(Q_fix)·폐쇄 루프 수정률·DORA MTTR·코리코프 테스트 가치·종합 판정을
#   I/O 없는 순수 함수로 분리해 결정론·순서 불변성·프로퍼티 테스트를 보장한다.
# [동작] 입력: CommitEvent·WorkflowRunRecord·GateCheck·RemoteTelemetry·ToolProbeResult →
#   처리: 신호 분류·지표 산출·fail-closed 판정 규칙 적용 →
#   출력: EscapeSummary·MTTR 튜플·TestValueScorecard·(verdict, findings).
# [확인] tests/test_gate_audit.py·tests/test_properties.py·28종 카나리아 자가검증으로 확인.
# [한계] 입력 데이터 수집은 telemetry_*·checks_* 셸 모듈에 위임하며 I/O를 수행하지 않는다.
"""Pure functional scoring engine for escape telemetry, DORA MTTR, Khorikov value, and verdicts."""

from __future__ import annotations

import datetime
import re
from collections.abc import Sequence

from garden.gate_audit.models import (
    CommitEvent,
    EscapeSummary,
    GateCheck,
    RemoteTelemetry,
    TestValueScorecard,
    ToolProbeResult,
    WorkflowRunRecord,
)

_FIX_SUBJECT_RE = re.compile(r"^(?:fix|hotfix|bugfix|revert)(?:\([^)]*\))?!?:\s*", re.IGNORECASE)
_REVERT_PREFIX_RE = re.compile(r'^Revert\s+"', re.IGNORECASE)
_SYNC_NOISE_RE = re.compile(r"^(?:docs|chore)\((?:sync|garden-sync)\):\s*", re.IGNORECASE)
_MERGE_NOISE_RE = re.compile(r"^Merge\s+(?:pull request|branch)\b", re.IGNORECASE)

_BAD_SIG_STATUSES = frozenset({"", "N", "B", "E", "X", "Y", "R"})
_FAILURE_CONCLUSIONS = frozenset({"failure", "timed_out", "startup_failure", "action_required"})
_GATE_WATCH_PREFIXES = (
    ".github/", "catalog/tech-stack/", "garden/gate_audit/", "garden/check/", "garden/markdown/",
)
_GATE_WATCH_FILES = frozenset({
    "pyproject.toml", ".tool-versions", "tests/test_fitness_and_mutation.py",
    "garden/gate_audit.py", "garden/gate_audit_core.py", "garden/gate_audit_selftest.py",
    "garden/checker.py", "garden/markdown_schema.py", "garden/doc_commands.py",
})
_KHORIKOV_PROXY_NOTE = (
    "Deterministic proxy for Khorikov Ch.4 §4.4.1 "
    "(domain significance & semantic refactoring resistance require human review)"
)


def is_sync_or_merge_noise(subject: str) -> bool:
    """Return True for automated sync or merge commits excluded from effective work count."""
    text = subject.strip()
    return bool(_SYNC_NOISE_RE.match(text) or _MERGE_NOISE_RE.match(text))


def is_fix_commit(subject: str) -> bool:
    """Return True if commit subject represents a post-merge fix or revert."""
    text = subject.strip()
    if is_sync_or_merge_noise(text):
        return False
    return bool(_FIX_SUBJECT_RE.match(text) or _REVERT_PREFIX_RE.match(text))


is_fix_or_revert = is_fix_commit


def _norm_rel(path_str: str) -> str:
    norm = path_str.replace("\\", "/")
    while norm.startswith("./"):
        norm = norm[2:]
    return norm


def closes_escape_loop(changed_files: Sequence[str]) -> bool:
    """Return True iff a fix commit updated real tests, workflows, or pyproject.toml rules."""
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
    """Return True iff a commit modified CI/CD workflows, security policies, or gate code."""
    for rel in changed_files:
        norm = _norm_rel(rel)
        if norm.startswith(_GATE_WATCH_PREFIXES) or norm in _GATE_WATCH_FILES:
            return True
    return False


def _scan_commit_signals(
    commits: Sequence[CommitEvent],
) -> tuple[int, int, int, tuple[str, ...], tuple[str, ...], int]:
    work = fixes = closed = unsigned = 0
    open_loop: list[str] = []
    gate_changes: list[str] = []
    for ev in commits:
        if ev.sig_status in _BAD_SIG_STATUSES:
            unsigned += 1
        if touches_gate_config(ev.changed_files):
            gate_changes.append(f"{ev.sha[:7]} {ev.subject}")
        if is_sync_or_merge_noise(ev.subject):
            continue
        work += 1
        if is_fix_commit(ev.subject):
            fixes += 1
            if closes_escape_loop(ev.changed_files):
                closed += 1
            else:
                open_loop.append(f"{ev.sha[:7]} {ev.subject}")
    return (work, fixes, closed, tuple(open_loop), tuple(gate_changes), unsigned)


def _classify_quality_status(work: int, fixes: int, min_sample: int) -> str:
    if work < min_sample:
        return "low_sample"
    if 100 * fixes <= 15 * work:
        return "healthy"
    return "watch" if 100 * fixes <= 25 * work else "rework_alert"


def compute_escape_metrics(
    commits: Sequence[CommitEvent], *, window_days: int = 30, min_sample: int = 5,
    pillar_b_tool_fail_pct: float | None = None, pillar_b_unplanned_pct: float | None = None,
    warning_cells: Sequence[str] = (), ebpf_status: str = "not_connected",
) -> EscapeSummary:
    """Compute E1..E4 and Pillar B/C escape telemetry purely from commits and baseline values."""
    work, fixes, closed, open_loop, gate_changes, unsigned = _scan_commit_signals(commits)
    q_fix_pct = round(100.0 * fixes / work, 2) if work > 0 else None
    quality_status = _classify_quality_status(work, fixes, min_sample)
    closed_rate = round(100.0 * closed / fixes, 2) if fixes > 0 else None
    return EscapeSummary(
        window_days=window_days, total_commits=len(commits), work_commits=work,
        fix_commits=fixes, q_fix_pct=q_fix_pct, quality_status=quality_status,
        closed_loop_fixes=closed, closed_loop_fix_rate_pct=closed_rate,
        open_loop_fixes=open_loop, gate_change_commits=gate_changes,
        unsigned_commits=unsigned, pillar_b_tool_fail_pct=pillar_b_tool_fail_pct,
        pillar_b_unplanned_pct=pillar_b_unplanned_pct, warning_cells=tuple(warning_cells),
        ebpf_status=ebpf_status,
    )


def _parse_iso_utc(raw: str) -> datetime.datetime | None:
    text = raw.strip()
    if not text:
        return None
    try:
        dt = datetime.datetime.fromisoformat(text[:-1] + "+00:00" if text.endswith("Z") else text)
    except ValueError:
        return None
    return (dt if dt.tzinfo else dt.replace(tzinfo=datetime.timezone.utc)).astimezone(
        datetime.timezone.utc
    )


def _workflow_recovery_minutes(
    items: list[tuple[datetime.datetime, WorkflowRunRecord]],
) -> list[float]:
    items.sort(key=lambda pair: (pair[0], pair[1].run_id))
    recoveries: list[float] = []
    first_fail_ts: datetime.datetime | None = None
    for dt, rec in items:
        if rec.conclusion in _FAILURE_CONCLUSIONS:
            if first_fail_ts is None:
                first_fail_ts = dt
        elif rec.conclusion == "success" and first_fail_ts is not None:
            recoveries.append(max(0.0, (dt - first_fail_ts).total_seconds() / 60.0))
            first_fail_ts = None
    return recoveries


def _compute_workflow_mttr(completed: Sequence[WorkflowRunRecord]) -> float | None:
    by_wf: dict[str, list[tuple[datetime.datetime, WorkflowRunRecord]]] = {}
    for rec in completed:
        dt = _parse_iso_utc(rec.updated_at) or _parse_iso_utc(rec.created_at)
        if dt is not None:
            by_wf.setdefault(rec.workflow_name, []).append((dt, rec))
    recoveries: list[float] = []
    for items in by_wf.values():
        recoveries.extend(_workflow_recovery_minutes(items))
    return round(sum(recoveries) / len(recoveries), 2) if recoveries else None


def compute_remote_run_metrics(
    runs: Sequence[WorkflowRunRecord],
) -> tuple[int, int, float | None, int, float | None, int]:
    """Compute (analyzed, breaches, pass_rate_pct, flaky_reruns, mttr_min, ci_successes)."""
    completed = [
        r for r in runs
        if r.status == "completed"
        and (r.conclusion == "success" or r.conclusion in _FAILURE_CONCLUSIONS)
    ]
    if not completed:
        return (0, 0, None, 0, None, 0)
    loud_breaches = sum(1 for r in completed if r.conclusion in _FAILURE_CONCLUSIONS)
    successes = sum(1 for r in completed if r.conclusion == "success")
    pass_rate = round(100.0 * successes / len(completed), 2)
    flaky_reruns = sum(1 for r in completed if r.attempt > 1)
    ci_ok = sum(1 for r in completed if r.workflow_name == "CI" and r.conclusion == "success")
    mttr = _compute_workflow_mttr(completed)
    return (len(completed), loud_breaches, pass_rate, flaky_reruns, mttr, ci_ok)


def _score_protection_pillar(
    active: int, asserts: int, mut: int, cov: float | None, cov_floor: bool,
) -> float:
    if active <= 0 or asserts <= 0 or mut <= 0:
        return 0.0
    assert_f = min(1.0, active / 75.0) * min(1.0, asserts / 500.0)
    cov_f = min(1.0, max(0.0, cov / 80.0)) if cov is not None else (1.0 if cov_floor else 0.0)
    return round(assert_f * min(1.0, mut / 4.0) * cov_f, 4)


def _score_refactoring_pillar(active: int, brittle: int, flaky_reruns: int) -> float:
    if active <= 0 or brittle >= active:
        return 0.0
    non_brittle = max(0.0, 1.0 - (brittle / active))
    flaky_factor = max(0.0, 1.0 - min(1.0, flaky_reruns * 0.25))
    return round(non_brittle * flaky_factor, 4)


def _score_feedback_pillar(split_active: bool, timeout_min: int | None) -> float:
    if timeout_min is None or timeout_min <= 0:
        return 0.0
    if split_active and timeout_min <= 5:
        return 1.0
    if timeout_min <= 15:
        return round(max(0.25, 1.0 - (timeout_min - 5) / 15.0), 4)
    return 0.1


def _score_maintainability_pillar(
    active: int, avg_lines: float, skipped: int, noqa: int, type_ignore: int, zero_deps: bool,
) -> float:
    if active <= 0:
        return 0.0
    len_f = 1.0 if avg_lines <= 50.0 else max(0.0, 1.0 - (avg_lines - 50.0) / 100.0)
    penalty = min(1.0, (skipped * 0.25) + (type_ignore * 0.5) + (max(0, noqa - 6) * 0.1))
    return round(max(0.0, len_f * (1.0 - penalty) * (1.0 if zero_deps else 0.85)), 4)


def compute_khorikov_test_value(
    *,
    active_tests: int, real_asserts: int, skipped_tests: int,
    mutation_tests: int, brittle_tests: int, avg_test_lines: float,
    coverage_pct: float | None, coverage_floor_active: bool,
    fast_deep_split_active: bool, fast_gate_timeout_min: int | None,
    flaky_reruns: int, noqa_count: int, type_ignore_count: int, zero_deps: bool,
) -> TestValueScorecard:
    """Compute Khorikov Ch.4 §4.4.1 multiplicative test value proxy across 4 pillars in [0, 1]."""
    p_reg = _score_protection_pillar(
        active_tests, real_asserts, mutation_tests, coverage_pct, coverage_floor_active
    )
    r_ref = _score_refactoring_pillar(active_tests, brittle_tests, flaky_reruns)
    f_fast = _score_feedback_pillar(fast_deep_split_active, fast_gate_timeout_min)
    m_maint = _score_maintainability_pillar(
        active_tests, avg_test_lines, skipped_tests, noqa_count, type_ignore_count, zero_deps
    )
    value = round(p_reg * r_ref * f_fast * m_maint, 4)
    low_pillar = min(p_reg, r_ref, f_fast, m_maint) < 0.7
    status = "BREACH" if value == 0.0 else ("WATCH" if value < 0.5 or low_pillar else "HEALTHY")
    return TestValueScorecard(
        protection_against_regressions=p_reg, resistance_to_refactoring=r_ref,
        fast_feedback=f_fast, maintainability=m_maint, value=value, status=status,
        active_tests=active_tests, real_asserts=real_asserts, mutation_tests=mutation_tests,
        brittle_tests=brittle_tests, avg_test_lines=round(avg_test_lines, 1),
        measured_coverage_pct=coverage_pct, proxy_note=_KHORIKOV_PROXY_NOTE,
    )


def _evaluate_remote_sec_and_pages(remote: RemoteTelemetry) -> list[str]:
    out: list[str] = []
    if remote.open_codeql_high_alerts is None:
        out.append("[BREACH] E7 Code Scanning API unavailable (fail-closed)")
    elif remote.open_codeql_high_alerts > 0:
        hi = remote.open_codeql_high_alerts
        out.append(f"[BREACH] E7 open high/critical CodeQL alerts: {hi}")
    if remote.pages_http_status is None:
        out.append("[BREACH] E8 live GitHub Pages probe unreachable (fail-closed)")
    elif remote.pages_http_status != 200:
        out.append(f"[BREACH] E8 live GitHub Pages HTTP {remote.pages_http_status} != 200")
    if remote.pages_has_users_leak is True:
        out.append("[BREACH] E8 live GitHub Pages HTML leaked /Users/ path")
    return out


def _evaluate_remote_findings(remote: RemoteTelemetry) -> list[str]:
    """Return fail-closed breach findings for live or unavailable remote telemetry."""
    if remote.status == "unavailable":
        msg = f"[BREACH] E5-E8 remote online telemetry unavailable (fail-closed): {remote.detail}"
        return [msg]
    if remote.status != "live":
        return []
    out: list[str] = []
    if remote.runs_analyzed == 0:
        out.append("[BREACH] E5 zero completed workflow runs returned in live telemetry")
    if remote.flaky_reruns > 0:
        out.append(f"[BREACH] E6 flaky workflow reruns detected: {remote.flaky_reruns}")
    return out + _evaluate_remote_sec_and_pages(remote)


def _evaluate_check_and_probe_findings(
    checks: Sequence[GateCheck], tool_probes: Sequence[ToolProbeResult],
) -> tuple[bool, bool, list[str]]:
    breach = watch = False
    out: list[str] = []
    for chk in checks:
        if chk.status == "FAIL":
            breach = True
            out.append(f"[BREACH] {chk.gate_id} ({chk.name}): {chk.detail}")
        elif chk.status == "WARN":
            watch = True
            out.append(f"[WATCH] {chk.gate_id} ({chk.name}): {chk.detail}")
    for probe in tool_probes:
        if probe.status == "FAIL":
            breach = True
            out.append(f"[BREACH] tool.{probe.tool}: {probe.detail}")
    return (breach, watch, out)


def _evaluate_escape_findings(e: EscapeSummary) -> tuple[bool, bool, list[str]]:
    breach = watch = False
    out: list[str] = []
    if e.unsigned_commits > 0:
        breach = True
        out.append(f"[BREACH] E4 unsigned commits detected in window: {e.unsigned_commits}")
    if e.quality_status == "rework_alert":
        breach = True
        out.append(f"[BREACH] E1 Q_fix rework_alert ({e.q_fix_pct}% > 25%)")
    elif e.quality_status == "watch":
        watch = True
        out.append(f"[WATCH] E1 Q_fix watch ({e.q_fix_pct}% in 15..25%)")
    closed_pct = e.closed_loop_fix_rate_pct
    if e.fix_commits > 0 and closed_pct is not None and closed_pct < 70.0:
        watch = True
        out.append(
            f"[WATCH] E2 closed-loop fix rate {closed_pct}% "
            f"({e.closed_loop_fixes}/{e.fix_commits} fix commits added tests/rules)"
        )
    return (breach, watch, out)


def _evaluate_test_value_finding(tv: TestValueScorecard | None) -> tuple[bool, bool, list[str]]:
    if tv is None:
        return (False, False, [])
    pillars = (
        f"P_reg={tv.protection_against_regressions}, R_ref={tv.resistance_to_refactoring}, "
        f"F_fast={tv.fast_feedback}, M_maint={tv.maintainability}"
    )
    if tv.status == "BREACH":
        msg = (
            f"[BREACH] Khorikov Test Value V_test={tv.value:.4f} "
            f"(zero-pillar collapse: {pillars})"
        )
        return (True, False, [msg])
    if tv.status == "WATCH":
        return (False, True, [f"[WATCH] Khorikov Test Value V_test={tv.value:.4f} ({pillars})"])
    return (False, False, [])


def evaluate_gate_verdict(
    checks: Sequence[GateCheck], escape: EscapeSummary, remote: RemoteTelemetry,
    tool_probes: Sequence[ToolProbeResult], test_value: TestValueScorecard | None = None,
) -> tuple[str, tuple[str, ...]]:
    """Derive deterministic overall verdict (HEALTHY | WATCH | BREACH) and findings."""
    b_chk, w_chk, f_chk = _evaluate_check_and_probe_findings(checks, tool_probes)
    b_esc, w_esc, f_esc = _evaluate_escape_findings(escape)
    f_rem = _evaluate_remote_findings(remote)
    b_tv, w_tv, f_tv = _evaluate_test_value_finding(test_value)
    findings = tuple(f_chk + f_esc + f_rem + f_tv)
    if b_chk or b_esc or bool(f_rem) or b_tv:
        return ("BREACH", findings)
    if w_chk or w_esc or w_tv:
        return ("WATCH", findings)
    return ("HEALTHY", findings)


__all__ = [
    "closes_escape_loop", "compute_escape_metrics", "compute_khorikov_test_value",
    "compute_remote_run_metrics", "evaluate_gate_verdict", "is_fix_commit",
    "is_fix_or_revert", "is_sync_or_merge_noise", "touches_gate_config",
]
