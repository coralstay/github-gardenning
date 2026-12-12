# ---
# title: garden-gate-audit
# description: CI/CD 게이트(G1-G12)·누출(E1-E8)·코리코프·자가검증 서브패키지 파사드
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] G1-G12 방어 태세(checks_*)·E1-E8 누출 및 원격 텔레메트리(telemetry_*)·28종
#   카나리아 자가검증(selftest_*)을 단일 공개 진입점(garden.gate_audit)으로 통합한다.
# [동작] 입력: 저장소 경로·스냅샷·옵션(--online, --with-tools, --days, --coverage-json) →
#   처리: ① G1-G12 정적·AST 검사 ② 병렬 배치 git 서명·누출 계측 ③ 선택적 gh/Pages/도구 프로브 →
#   출력: 불변 GateAuditReport 및 하위 호환 렌더링·자가검증 API.
# [확인] tests/test_gate_audit.py·28종 카나리아 --self-test·CI fast-gate로 확인.
# [한계] 기본 오프라인 모드는 원격 GitHub 실행 이력을 생략하며 --online 시에만 조회한다.
"""Imperative-shell orchestrator and public facade for CI/CD gate-audit (G1-G12, E1-E8)."""

from __future__ import annotations

import datetime
import pathlib

from garden.gate_audit.checks_code import (
    check_g1_ast_fitness as _check_g1_ast_fitness,
)
from garden.gate_audit.checks_code import (
    check_g4_ruff_s_and_c901 as _check_g4_ruff_s_and_c901,
)
from garden.gate_audit.checks_khorikov import (
    check_g5_guardrail_and_mutation as _check_g5_guardrail_and_mutation,
)
from garden.gate_audit.checks_khorikov import evaluate_khorikov_test_value
from garden.gate_audit.checks_repo import (
    check_g2_self_stack as _check_g2_self_stack,
)
from garden.gate_audit.checks_repo import (
    check_g3_workflow_supply_chain as _check_g3_workflow_supply_chain,
)
from garden.gate_audit.checks_repo import (
    check_g6_coverage_floor as _check_g6_coverage_floor,
)
from garden.gate_audit.checks_repo import (
    check_g7_to_g12 as _check_g7_to_g12,
)
from garden.gate_audit.models import (
    GATE_AUDIT_SCHEMA_VERSION,
    EscapeSummary,
    GateAuditReport,
    GateCheck,
    RemoteTelemetry,
    TestValueScorecard,
    ToolProbeResult,
)
from garden.gate_audit.render import (
    render_gate_audit_json,
    render_gate_audit_markdown,
    render_self_test_json,
    render_self_test_markdown,
)
from garden.gate_audit.scoring import (
    compute_escape_metrics,
    evaluate_gate_verdict,
)
from garden.gate_audit.selftest_escape import run_gate_audit_self_test
from garden.gate_audit.telemetry_git import (
    collect_git_commits as _collect_git_commits,
)
from garden.gate_audit.telemetry_git import read_baseline_pillars
from garden.gate_audit.telemetry_remote import (
    DEFAULT_PAGES_URL,
    collect_remote_telemetry,
    run_tool_probes,
)
from garden.gate_audit.telemetry_remote import (
    parse_code_scanning_alerts as _parse_code_scanning_alerts,
)


def _run_posture_checks(
    garden_dir: pathlib.Path,
    coverage_json: pathlib.Path | None,
    timeout: float,
) -> tuple[GateCheck, ...]:
    return (
        _check_g1_ast_fitness(garden_dir),
        _check_g2_self_stack(garden_dir, timeout=timeout),
        _check_g3_workflow_supply_chain(garden_dir),
        _check_g4_ruff_s_and_c901(garden_dir),
        _check_g5_guardrail_and_mutation(garden_dir),
        _check_g6_coverage_floor(garden_dir, coverage_json),
        *_check_g7_to_g12(garden_dir),
    )


def _offline_remote() -> RemoteTelemetry:
    return RemoteTelemetry(
        "offline",
        0,
        0,
        None,
        0,
        None,
        None,
        None,
        None,
        0,
        None,
        None,
        "offline mode (pass --online)",
    )


def _assemble_report(
    *,
    anchor_str: str,
    repo_name: str,
    checks: tuple[GateCheck, ...],
    escape: EscapeSummary,
    remote: RemoteTelemetry,
    probes: tuple[ToolProbeResult, ...],
    test_value: TestValueScorecard,
) -> GateAuditReport:
    passed = sum(1 for chk in checks if chk.status == "PASS")
    total = len(checks)
    score_pct = round(100.0 * passed / total, 1) if total else 0.0
    verdict, findings = evaluate_gate_verdict(
        checks, escape, remote, probes, test_value=test_value
    )
    return GateAuditReport(
        schema_version=GATE_AUDIT_SCHEMA_VERSION,
        generated_at=anchor_str,
        repo_name=repo_name,
        posture_passed=passed,
        posture_total=total,
        posture_score_pct=score_pct,
        verdict=verdict,
        checks=checks,
        escape=escape,
        remote=remote,
        tool_probes=probes,
        findings=findings,
        test_value=test_value,
    )


def run_gate_audit(
    *,
    garden_dir: pathlib.Path, workspace_dir: pathlib.Path,
    from_snapshot: pathlib.Path | None = None, coverage_json: pathlib.Path | None = None,
    window_days: int = 30, as_of: datetime.datetime | None = None,
    online: bool = False, with_tools: bool = False,
    pages_url: str = DEFAULT_PAGES_URL, timeout: float = 30.0,
) -> GateAuditReport:
    """Run full G1-G12 posture + E1-E8 escape audit and return immutable GateAuditReport."""
    checks = _run_posture_checks(garden_dir, coverage_json, timeout)
    commits, anchor_str = _collect_git_commits(
        garden_dir, window_days=window_days, as_of=as_of, timeout=timeout
    )
    default_snap = garden_dir / "snapshots" / "baseline.json"
    snap_path = from_snapshot if from_snapshot is not None else default_snap
    t_fail, unplan, warn_cells, ebpf_st = read_baseline_pillars(snap_path)
    escape = compute_escape_metrics(
        commits, window_days=window_days, pillar_b_tool_fail_pct=t_fail,
        pillar_b_unplanned_pct=unplan, warning_cells=warn_cells, ebpf_status=ebpf_st,
    )
    remote = (
        collect_remote_telemetry(garden_dir, pages_url=pages_url, timeout=timeout)
        if online
        else _offline_remote()
    )
    probes = run_tool_probes(garden_dir, workspace_dir, timeout=timeout) if with_tools else ()
    test_value = evaluate_khorikov_test_value(garden_dir, coverage_json, remote)
    return _assemble_report(
        anchor_str=anchor_str, repo_name=garden_dir.resolve().name,
        checks=checks, escape=escape, remote=remote, probes=probes, test_value=test_value,
    )


__all__ = [
    "_check_g1_ast_fitness",
    "_check_g2_self_stack",
    "_check_g3_workflow_supply_chain",
    "_check_g4_ruff_s_and_c901",
    "_check_g5_guardrail_and_mutation",
    "_check_g6_coverage_floor",
    "_check_g7_to_g12",
    "_collect_git_commits",
    "_parse_code_scanning_alerts",
    "render_gate_audit_json",
    "render_gate_audit_markdown",
    "render_self_test_json",
    "render_self_test_markdown",
    "run_gate_audit",
    "run_gate_audit_self_test",
]
