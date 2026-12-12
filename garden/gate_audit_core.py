# ---
# title: garden-gate-audit-core
# description: gate_audit 순수 코어 하위 호환 파사드(models·scoring·render 재노출)
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] 기존 테스트(test_gate_audit·test_properties)와 호출부가 import하는
#   garden.gate_audit_core 경로를 깨지 않으면서 순수 코어 책임을 서브패키지로 분리한다.
# [동작] 입력: 외부 import 요청 → 처리: garden.gate_audit.{models,scoring,render} 심볼을
#   I/O 없이 그대로 재노출 → 출력: 동일 API 계약 유지.
# [확인] tests/test_gate_audit.py·tests/test_properties.py·AST 순수 코어 검사로 확인.
# [한계] 신규 코드는 garden.gate_audit.{models,scoring,render} 직접 import를 권장한다.
"""Pure backward-compatible facade re-exporting gate_audit models, scoring, and renderers."""

from __future__ import annotations

from garden.gate_audit.models import (
    GATE_AUDIT_SCHEMA_VERSION,
    SELF_TEST_SCHEMA_VERSION,
    CanaryCaseResult,
    CommitEvent,
    EscapeSummary,
    GateAuditReport,
    GateCheck,
    KhorikovTestValue,
    RemoteTelemetry,
    SelfTestReport,
    TestValueScorecard,
    ToolProbeResult,
    WorkflowRunRecord,
)
from garden.gate_audit.render import (
    render_gate_audit_json,
    render_gate_audit_markdown,
    render_self_test_json,
    render_self_test_markdown,
)
from garden.gate_audit.scoring import (
    closes_escape_loop,
    compute_escape_metrics,
    compute_khorikov_test_value,
    compute_remote_run_metrics,
    evaluate_gate_verdict,
    is_fix_commit,
    is_fix_or_revert,
    is_sync_or_merge_noise,
    touches_gate_config,
)

__all__ = [
    "GATE_AUDIT_SCHEMA_VERSION",
    "SELF_TEST_SCHEMA_VERSION",
    "CanaryCaseResult",
    "CommitEvent",
    "EscapeSummary",
    "GateAuditReport",
    "GateCheck",
    "KhorikovTestValue",
    "RemoteTelemetry",
    "SelfTestReport",
    "TestValueScorecard",
    "ToolProbeResult",
    "WorkflowRunRecord",
    "closes_escape_loop",
    "compute_escape_metrics",
    "compute_khorikov_test_value",
    "compute_remote_run_metrics",
    "evaluate_gate_verdict",
    "is_fix_commit",
    "is_fix_or_revert",
    "is_sync_or_merge_noise",
    "render_gate_audit_json",
    "render_gate_audit_markdown",
    "render_self_test_json",
    "render_self_test_markdown",
    "touches_gate_config",
]
