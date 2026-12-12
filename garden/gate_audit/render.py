# ---
# title: garden-gate-audit-render
# description: gate-audit 및 --self-test 리포트 순수 Markdown·JSON 렌더러
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] GateAuditReport와 SelfTestReport의 터미널·Step Summary용 Markdown 및
#   표준 JSON 출력을 I/O 없는 순수 함수로 분리해 결정론과 가독성을 확보한다.
# [동작] 입력: GateAuditReport 또는 SelfTestReport → 처리: 섹션별 표·요약 조립 또는
#   정렬된 JSON 직렬화 → 출력: 완성된 Markdown/JSON 문자열.
# [확인] tests/test_gate_audit.py 렌더러 검증 및 gate-audit --json/--format markdown으로 확인.
# [한계] 파일 저장이나 stdout 출력은 수행하지 않으며 상위 CLI 셸에 위임한다.
"""Pure Markdown and canonical JSON renderers for GateAuditReport and SelfTestReport."""

from __future__ import annotations

import json

from garden.gate_audit.models import (
    EscapeSummary,
    GateAuditReport,
    RemoteTelemetry,
    SelfTestReport,
    TestValueScorecard,
    ToolProbeResult,
)


def _fmt_opt(val: float | None, suffix: str = "") -> str:
    return "N/A" if val is None else f"{val:g}{suffix}"


def _render_posture_section(report: GateAuditReport) -> list[str]:
    posture_summary = (
        f"- **Posture (`G1`~`G12`)**: "
        f"**`{report.posture_passed}/{report.posture_total}`** "
        f"(`{report.posture_score_pct:.1f}%`) · "
        f"**Remote Telemetry**: `{report.remote.status}`"
    )
    lines: list[str] = [
        f"# `garden gate-audit` Scorecard (`{report.verdict}`)",
        "",
        f"- **Repository**: `{report.repo_name}` · **Generated**: `{report.generated_at}`",
        posture_summary,
        "",
        "## 1. Defense Posture (`G1`~`G12`)",
        "",
        "| Gate | Name | Status | Metric | Sources | Detail |",
        "| :---: | :--- | :---: | :--- | :--- | :--- |",
    ]
    for chk in report.checks:
        srcs = ", ".join(chk.sources)
        lines.append(
            f"| `{chk.gate_id}` | {chk.name} | `{chk.status}` | "
            f"`{chk.metric}` | `{srcs}` | {chk.detail} |"
        )
    return lines


def _render_remote_rows(e: EscapeSummary, r: RemoteTelemetry) -> list[str]:
    if r.status == "live":
        return [
            (
                f"| **`E5` Remote Loud Breaches & MTTR** | "
                f"`{r.loud_breaches}/{r.runs_analyzed}` failed "
                f"(pass `{_fmt_opt(r.pass_rate_pct, '%')}`), "
                f"MTTR `{_fmt_opt(r.mttr_minutes, ' min')}` | Source: `gh run list` |"
            ),
            f"| **`E6` Flaky Re-runs (`attempt > 1`)** | `{r.flaky_reruns}` | Target: `0` |",
            (
                f"| **`E7` Code Scanning & SLSA** | "
                f"CodeQL open `{r.open_codeql_alerts}` "
                f"(high: `{r.open_codeql_high_alerts}`), "
                f"Scorecard `{r.open_scorecard_alerts}`, "
                f"CI green `{r.slsa_runs_passed}` | Source: `gh api` |"
            ),
            (
                f"| **`E8` Pillars B/C & Live Pages** | "
                f"`E_tool={_fmt_opt(e.pillar_b_tool_fail_pct, '%')}`, "
                f"`V_plan={_fmt_opt(e.pillar_b_unplanned_pct, '%')}`, "
                f"`eBPF={e.ebpf_status}`, Pages HTTP `{r.pages_http_status}` | "
                f"`/Users/` leak: `{r.pages_has_users_leak}` |"
            ),
        ]
    return [
        (
            f"| **`E5`~`E8` Remote & Pillars B/C** | "
            f"`remote={r.status}` · "
            f"`E_tool={_fmt_opt(e.pillar_b_tool_fail_pct, '%')}` · "
            f"`V_plan={_fmt_opt(e.pillar_b_unplanned_pct, '%')}` · "
            f"`eBPF={e.ebpf_status}` | "
            "Pass `--online` for live `gh`/Pages telemetry |"
        )
    ]


def _render_escape_section(e: EscapeSummary, r: RemoteTelemetry) -> list[str]:
    lines: list[str] = [
        "",
        f"## 2. Gate Breach & Silent Escape Telemetry (`E1`~`E8`, {e.window_days}d window)",
        "",
        "| Signal | Metric | Status / Note |",
        "| :--- | :--- | :--- |",
        (
            f"| **`E1` Post-Green Rework (`Q_fix`)** | "
            f"`{_fmt_opt(e.q_fix_pct, '%')}` "
            f"(`{e.fix_commits}/{e.work_commits}` work commits) | "
            f"`{e.quality_status}` |"
        ),
        (
            f"| **`E2` Closed-Loop Fix Ratio** | "
            f"`{_fmt_opt(e.closed_loop_fix_rate_pct, '%')}` "
            f"(`{e.closed_loop_fixes}/{e.fix_commits}` paired w/ `tests/` or `.github/`) | "
            f"Open-loop fixes: `{len(e.open_loop_fixes)}` |"
        ),
        (
            f"| **`E3` Gate Config Touches** | "
            f"`{len(e.gate_change_commits)}` commit(s) modified "
            "`.github/workflows/` or `pyproject.toml` | "
            "Audit diffs via `git log -p .github/` |"
        ),
        (
            f"| **`E4` Unsigned Commits** | "
            f"`{e.unsigned_commits}` / `{e.total_commits}` commits | Target: `0` |"
        ),
    ]
    lines.extend(_render_remote_rows(e, r))
    if e.open_loop_fixes:
        lines.extend(["", "### Open-Loop Fixes (No `tests/` or `.github/` Update)", ""])
        for item in e.open_loop_fixes[:10]:
            lines.append(f"- `{item}`")
    return lines


def _render_probes_section(probes: tuple[ToolProbeResult, ...]) -> list[str]:
    if not probes:
        return []
    lines = [
        "",
        "## 3. Orchestrated Tool Probes (`--with-tools`)",
        "",
        "| Tool | Status | Exit | Detail |",
        "| :--- | :---: | :---: | :--- |",
    ]
    for probe in probes:
        lines.append(
            f"| `{probe.tool}` | `{probe.status}` | `{probe.exit_code}` | {probe.detail} |"
        )
    return lines


def _render_test_value_section(tv: TestValueScorecard | None) -> list[str]:
    if tv is None:
        return []
    heading = (
        "## 4. Khorikov Test Value Scorecard "
        f"(`V_test = P_reg × R_ref × F_fast × M_maint = {tv.value:.4f}` · `{tv.status}`)"
    )
    return [
        "",
        heading,
        "",
        "| Pillar (`SRC-06` Ch.4 §4.4.1) | Score (`0..1`) | Deterministic Proxy Basis |",
        "| :--- | :---: | :--- |",
        (
            f"| **Protection against regressions (`P_reg`)** | "
            f"`{tv.protection_against_regressions:.4f}` | "
            f"`tests={tv.active_tests}`, `asserts={tv.real_asserts}`, "
            f"`mut={tv.mutation_tests}`, "
            f"`cov={_fmt_opt(tv.measured_coverage_pct, '%')}` |"
        ),
        (
            f"| **Resistance to refactoring (`R_ref`)** | "
            f"`{tv.resistance_to_refactoring:.4f}` | "
            f"`brittle_mock_tests={tv.brittle_tests}/{tv.active_tests}` "
            "(0 private/mock interaction coupling) |"
        ),
        (
            f"| **Fast feedback (`F_fast`)** | `{tv.fast_feedback:.4f}` | "
            "`fast-gate` / `deep-gate` split & `timeout-minutes <= 5` |"
        ),
        (
            f"| **Maintainability (`M_maint`)** | `{tv.maintainability:.4f}` | "
            f"`avg_test_lines={tv.avg_test_lines}`, suppression & zero-deps hygiene |"
        ),
        f"| **Product (`V_test`)** | **`{tv.value:.4f}`** | **`{tv.status}`** — {tv.proxy_note} |",
    ]


def _render_findings_section(findings: tuple[str, ...]) -> list[str]:
    if not findings:
        return []
    return ["", "## 5. Prioritized Findings", "", *(f"- {item}" for item in findings)]


def render_gate_audit_markdown(report: GateAuditReport) -> str:
    """Render GateAuditReport as a scannable Markdown scorecard for terminals and CI."""
    lines: list[str] = []
    lines.extend(_render_posture_section(report))
    lines.extend(_render_escape_section(report.escape, report.remote))
    lines.extend(_render_probes_section(report.tool_probes))
    lines.extend(_render_test_value_section(report.test_value))
    lines.extend(_render_findings_section(report.findings))
    return "\n".join(lines) + "\n"


def render_gate_audit_json(report: GateAuditReport) -> str:
    """Render GateAuditReport as canonical sorted JSON."""
    return json.dumps(report.to_dict(), ensure_ascii=False, indent=2, sort_keys=True) + "\n"


def render_self_test_markdown(report: SelfTestReport) -> str:
    """Render 28-fault canary self-test report as concise Markdown."""
    heading = (
        f"# `garden gate-audit --self-test` "
        f"(`{report.verdict}` · `{report.killed}/{report.total}` Killed)"
    )
    lines = [
        heading,
        "",
        "| Target | Injected Fault | Killed | Observed |",
        "| :---: | :--- | :---: | :--- |",
    ]
    for case in report.cases:
        verdict_tag = "KILL" if case.killed else "SURVIVED"
        lines.append(
            f"| `{case.target_id}` | {case.fault_injected} | "
            f"`{verdict_tag}` | `{case.observed}` |"
        )
    return "\n".join(lines) + "\n"


def render_self_test_json(report: SelfTestReport) -> str:
    """Render SelfTestReport as canonical sorted JSON."""
    return json.dumps(report.to_dict(), ensure_ascii=False, indent=2, sort_keys=True) + "\n"


__all__ = [
    "render_gate_audit_json",
    "render_gate_audit_markdown",
    "render_self_test_json",
    "render_self_test_markdown",
]
