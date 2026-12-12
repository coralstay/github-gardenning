# ---
# title: garden-gate-audit-selftest-escape
# description: gate-audit 누출·원격·Khorikov 12종 카나리아 및 28종 통합 자가검증 오케스트레이터
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] E1-E8 누출·fail-closed 원격 텔레메트리·코리코프 0-기둥 붕괴 규칙의 탐지력을
#   12종 합성 카나리아로 검증하고, 16종 태세 카나리아와 합쳐 28/28 Kill을 보증한다.
# [동작] 입력: 합성 CommitEvent·WorkflowRunRecord·CodeQL JSON·TestValueScorecard →
#   처리: E1-E8 + RT-E4/RT-FO + KH-ZERO/KH-TRIV(12종) + 태세(16종) 실행 →
#   출력: SelfTestReport(28/28 Kill, verdict PASS/FAIL).
# [확인] `garden gate-audit --self-test --json` 및 tests/test_gate_audit.py 통과로 확인.
# [한계] 사전 정의된 28종 결함 패턴을 증명하며 미지의 외부 API 변경은 일일 cron으로 보완한다.
"""Adversarial 12-fault escape/Khorikov canaries and 28-fault Watch-the-Watchmen orchestrator."""

from __future__ import annotations

import json

from garden.gate_audit.models import (
    SELF_TEST_SCHEMA_VERSION,
    CanaryCaseResult,
    CommitEvent,
    EscapeSummary,
    GateCheck,
    RemoteTelemetry,
    SelfTestReport,
    TestValueScorecard,
    WorkflowRunRecord,
)
from garden.gate_audit.scoring import (
    compute_escape_metrics,
    compute_khorikov_test_value,
    compute_remote_run_metrics,
    evaluate_gate_verdict,
)
from garden.gate_audit.selftest_posture import run_posture_canaries
from garden.gate_audit.telemetry_remote import parse_code_scanning_alerts


def _base_fixtures() -> tuple[tuple[GateCheck, ...], RemoteTelemetry, EscapeSummary, str]:
    ok_check = (GateCheck("G1", "AST", ("SRC-05",), "PASS", "ok", "ok"),)
    offline = RemoteTelemetry(
        "offline", 0, 0, None, 0, None, None, None, None, 0, None, None, "offline"
    )
    clean_ev = CommitEvent("z1", "2026-12-12T00:00:00Z", "feat: ok", "G", ("tests/test_a.py",))
    clean_esc = compute_escape_metrics((clean_ev,))
    healthy_live = RemoteTelemetry("live", 2, 0, 100.0, 0, None, 0, 0, 0, 2, 200, False, "live")
    base_live_v, _ = evaluate_gate_verdict(ok_check, clean_esc, healthy_live, ())
    return (ok_check, offline, clean_esc, base_live_v)


def _canaries_e1_to_e3(
    ok_check: tuple[GateCheck, ...],
    offline: RemoteTelemetry,
) -> list[CanaryCaseResult]:
    c_e1 = tuple(
        CommitEvent(
            f"a{i}", f"2026-12-12T0{i}:00:00Z",
            "fix: bug" if i < 2 else "feat: ok", "G", ("tests/test_a.py",),
        )
        for i in range(6)
    )
    esc1 = compute_escape_metrics(c_e1)
    v1, _ = evaluate_gate_verdict(ok_check, esc1, offline, ())
    c_e2 = (
        CommitEvent(
            "b1", "2026-12-12T01:00:00Z", "fix: symptom only", "G",
            ("garden/cli.py", "tests/README.md"),
        ),
        CommitEvent("b2", "2026-12-12T02:00:00Z", "feat: ok", "G", ("garden/cli.py",)),
    )
    esc2 = compute_escape_metrics(c_e2)
    v2, _ = evaluate_gate_verdict(ok_check, esc2, offline, ())
    c_e3 = (
        CommitEvent(
            "c1", "2026-12-12T01:00:00Z", "chore: tweak ci", "G", (".github/workflows/ci.yml",)
        ),
    )
    esc3 = compute_escape_metrics(c_e3)
    return [
        CanaryCaseResult(
            "E1", "Inject Q_fix=33.3% (>25% alert)",
            v1 == "BREACH" and esc1.quality_status == "rework_alert",
            f"{esc1.quality_status} / {v1}",
        ),
        CanaryCaseResult(
            "E2", "Inject open-loop fix (no tests/test_*.py or workflow edit)",
            esc2.closed_loop_fix_rate_pct == 0.0 and v2 == "WATCH",
            f"closed={esc2.closed_loop_fix_rate_pct}% / {v2}",
        ),
        CanaryCaseResult(
            "E3", "Inject .github/workflows/ci.yml edit",
            len(esc3.gate_change_commits) == 1, f"gate_changes={len(esc3.gate_change_commits)}",
        ),
    ]


def _canaries_e4_and_rt(
    ok_check: tuple[GateCheck, ...],
    offline: RemoteTelemetry,
) -> list[CanaryCaseResult]:
    c_e4 = (CommitEvent("d1", "2026-12-12T01:00:00Z", "feat: unsigned", "N", ("garden/cli.py",)),)
    esc4 = compute_escape_metrics(c_e4)
    v4, _ = evaluate_gate_verdict(ok_check, esc4, offline, ())

    c_rt = (
        CommitEvent("d2", "2026-12-12T01:00:00Z", "feat: forged sig", "B", ("garden/cli.py",)),
    )
    esc_rt = compute_escape_metrics(c_rt)
    v_rt, _ = evaluate_gate_verdict(ok_check, esc_rt, offline, ())

    return [
        CanaryCaseResult(
            "E4",
            "Inject unsigned commit (sig=N)",
            esc4.unsigned_commits == 1 and v4 == "BREACH",
            f"unsigned={esc4.unsigned_commits} / {v4}",
        ),
        CanaryCaseResult(
            "RT-E4",
            "Inject bad/tampered commit signature (sig=B)",
            esc_rt.unsigned_commits == 1 and v_rt == "BREACH",
            f"bad_sig={esc_rt.unsigned_commits} / {v_rt}",
        ),
    ]


def _canaries_e5_e6(
    ok_check: tuple[GateCheck, ...],
    clean_esc: EscapeSummary,
    base_live_v: str,
) -> list[CanaryCaseResult]:
    runs5 = (
        WorkflowRunRecord(
            1, "CI", "completed", "timed_out", 1,
            "2026-12-12T00:00:00Z", "2026-12-12T00:00:00Z", "s1",
        ),
        WorkflowRunRecord(
            2, "CI", "completed", "success", 1,
            "2026-12-12T00:15:00Z", "2026-12-12T00:15:00Z", "s2",
        ),
    )
    _, breaches5, _, _, mttr5, _ = compute_remote_run_metrics(runs5)

    runs6 = (
        WorkflowRunRecord(
            10, "CI", "completed", "success", 2,
            "2026-12-12T00:00:00Z", "2026-12-12T00:02:00Z", "s10",
        ),
        WorkflowRunRecord(
            11, "CI", "completed", "success", 1,
            "2026-12-12T00:10:00Z", "2026-12-12T00:11:00Z", "s11",
        ),
    )
    a6, b6, pr6, fl6, mt6, ok6 = compute_remote_run_metrics(runs6)
    rem6 = RemoteTelemetry("live", a6, b6, pr6, fl6, mt6, 0, 0, 0, ok6, 200, False, "live")
    v6, _ = evaluate_gate_verdict(ok_check, clean_esc, rem6, ())

    return [
        CanaryCaseResult(
            "E5",
            "Inject CI timed_out + 15m recovery",
            breaches5 == 1 and mttr5 == 15.0,
            f"breaches={breaches5}, mttr={mttr5}m",
        ),
        CanaryCaseResult(
            "E6",
            "Inject flaky rerun (attempt=2) via run aggregator",
            base_live_v == "HEALTHY" and fl6 == 1 and v6 == "BREACH",
            f"{base_live_v} -> {v6} (flaky={fl6})",
        ),
    ]


def _canaries_e7_e8(
    ok_check: tuple[GateCheck, ...],
    clean_esc: EscapeSummary,
    base_live_v: str,
) -> list[CanaryCaseResult]:
    raw_alerts = json.dumps(
        [
            [
                {
                    "tool": {"name": "CodeQL"},
                    "rule": {"security_severity_level": "high", "severity": "error"},
                }
            ],
            [{"tool": {"name": "Scorecard"}, "rule": {"severity": "warning"}}],
        ]
    )
    cq_open, cq_high, sc_open = parse_code_scanning_alerts(raw_alerts)
    rem7 = RemoteTelemetry(
        "live", 2, 0, 100.0, 0, None, cq_open, cq_high, sc_open, 2, 200, False, "live"
    )
    v7, _ = evaluate_gate_verdict(ok_check, clean_esc, rem7, ())

    rem8 = RemoteTelemetry("live", 2, 0, 100.0, 0, None, 0, 0, 0, 2, 503, True, "live")
    v8, f8 = evaluate_gate_verdict(ok_check, clean_esc, rem8, ())

    return [
        CanaryCaseResult(
            "E7",
            "Inject paginated CodeQL high alert via SARIF parser",
            base_live_v == "HEALTHY" and cq_high == 1 and sc_open == 1 and v7 == "BREACH",
            f"{base_live_v} -> {v7} (codeql_high={cq_high})",
        ),
        CanaryCaseResult(
            "E8",
            "Inject Pages HTTP 503 + /Users/ leak",
            base_live_v == "HEALTHY" and v8 == "BREACH" and len(f8) >= 2,
            f"{base_live_v} -> {v8} (findings={len(f8)})",
        ),
    ]


def _canary_rt_fail_closed(
    ok_check: tuple[GateCheck, ...],
    clean_esc: EscapeSummary,
    base_live_v: str,
) -> CanaryCaseResult:
    rem_unavail = RemoteTelemetry(
        "unavailable", 0, 0, None, 0, None, None, None, None, 0, None, None, "API outage"
    )
    rem_null_pages = RemoteTelemetry(
        "live", 2, 0, 100.0, 0, None, 0, 0, 0, 2, None, None, "TLS timeout"
    )
    rem_null_sec = RemoteTelemetry(
        "live", 2, 0, 100.0, 0, None, None, None, None, 2, 200, False, "403 forbidden"
    )
    v_u, _ = evaluate_gate_verdict(ok_check, clean_esc, rem_unavail, ())
    v_p, _ = evaluate_gate_verdict(ok_check, clean_esc, rem_null_pages, ())
    v_s, _ = evaluate_gate_verdict(ok_check, clean_esc, rem_null_sec, ())
    killed = base_live_v == "HEALTHY" and v_u == "BREACH" and v_p == "BREACH" and v_s == "BREACH"
    return CanaryCaseResult(
        "RT-FO",
        "Verify --online fails closed on unavailable API / None Pages / None CodeQL",
        killed,
        f"unavail={v_u}, null_pages={v_p}, null_codeql={v_s}",
    )


def _khorikov_sample(
    *,
    brittle_tests: int = 0,
    mutation_tests: int = 4,
    avg_test_lines: float = 35.0,
    coverage_pct: float = 85.0,
    noqa_count: int = 2,
) -> TestValueScorecard:
    return compute_khorikov_test_value(
        active_tests=90,
        real_asserts=650,
        skipped_tests=0,
        mutation_tests=mutation_tests,
        brittle_tests=brittle_tests,
        avg_test_lines=avg_test_lines,
        coverage_pct=coverage_pct,
        coverage_floor_active=True,
        fast_deep_split_active=True,
        fast_gate_timeout_min=5,
        flaky_reruns=0,
        noqa_count=noqa_count,
        type_ignore_count=0,
        zero_deps=True,
    )


def _canaries_khorikov(
    ok_check: tuple[GateCheck, ...],
    clean_esc: EscapeSummary,
    offline: RemoteTelemetry,
) -> list[CanaryCaseResult]:
    tv_ok = _khorikov_sample()
    tv_brittle = _khorikov_sample(brittle_tests=90)
    tv_triv = _khorikov_sample(
        mutation_tests=0, avg_test_lines=10.0, coverage_pct=95.0, noqa_count=0
    )
    v_ok, _ = evaluate_gate_verdict(ok_check, clean_esc, offline, (), test_value=tv_ok)
    v_brittle, _ = evaluate_gate_verdict(ok_check, clean_esc, offline, (), test_value=tv_brittle)
    v_triv, _ = evaluate_gate_verdict(ok_check, clean_esc, offline, (), test_value=tv_triv)
    return [
        CanaryCaseResult(
            "KH-ZERO",
            "Inject 100% brittle mock-coupled tests (R_ref=0 -> V_test=0)",
            v_ok == "HEALTHY" and tv_brittle.value == 0.0 and v_brittle == "BREACH",
            f"{v_ok}({tv_ok.value}) -> {v_brittle}({tv_brittle.value})",
        ),
        CanaryCaseResult(
            "KH-TRIV",
            "Inject trivial tests with 0 mutation protection (P_reg=0 -> V_test=0)",
            v_ok == "HEALTHY" and tv_triv.value == 0.0 and v_triv == "BREACH",
            f"{v_ok}({tv_ok.value}) -> {v_triv}({tv_triv.value})",
        ),
    ]


def run_escape_canaries() -> list[CanaryCaseResult]:
    """Execute all 12 escape, Red-Team fail-closed, and Khorikov fault-injection canaries."""
    ok_check, offline, clean_esc, base_live_v = _base_fixtures()
    return [
        *_canaries_e1_to_e3(ok_check, offline),
        *_canaries_e4_and_rt(ok_check, offline),
        *_canaries_e5_e6(ok_check, clean_esc, base_live_v),
        *_canaries_e7_e8(ok_check, clean_esc, base_live_v),
        _canary_rt_fail_closed(ok_check, clean_esc, base_live_v),
        *_canaries_khorikov(ok_check, clean_esc, offline),
    ]


def run_gate_audit_self_test() -> SelfTestReport:
    """Execute all 28 adversarial watch-the-watchmen canaries and verify 100% kill rate."""
    all_cases = tuple(run_posture_canaries() + run_escape_canaries())
    killed = sum(1 for case in all_cases if case.killed)
    total = len(all_cases)
    return SelfTestReport(
        schema_version=SELF_TEST_SCHEMA_VERSION,
        verdict="PASS" if killed == total else "FAIL",
        killed=killed,
        total=total,
        cases=all_cases,
    )


__all__ = [
    "run_escape_canaries",
    "run_gate_audit_self_test",
]
