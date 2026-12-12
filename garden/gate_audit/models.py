# ---
# title: garden-gate-audit-models
# description: gate-audit 순수 불변 도메인 모델(G1-G12·E1-E8·Khorikov·SelfTest)
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] gate-audit의 방어 태세·누출 텔레메트리·코리코프 테스트 가치·카나리아 자가검증
#   결과를 I/O 없는 불변 값 객체로 분리해 결정론과 순수 코어 경계를 보장한다.
# [동작] 입력: 정적 검사·커밋·워크플로·카나리아 필드 값 → 처리: frozen dataclass 보관 및
#   표준 딕셔너리 직렬화 → 출력: 불변 리포트·요약 모델 객체.
# [확인] tests/test_gate_audit.py·tests/test_properties.py·AST 순수성 검사로 확인.
# [한계] 값 보관·직렬화만 수행하며 지표 계산은 scoring.py, 렌더링은 render.py에 위임한다.
"""Pure immutable domain models for CI/CD gate posture, escape telemetry, and self-tests."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any

GATE_AUDIT_SCHEMA_VERSION = "1.0.0"
SELF_TEST_SCHEMA_VERSION = "1.1.0"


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
    """Quantified Silent Escape and bypass signals from git history and baseline pillars."""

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
    """Khorikov Ch.4 §4.4.1 multiplicative test value proxy across four pillars in [0, 1]."""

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


KhorikovTestValue = TestValueScorecard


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


@dataclass(frozen=True)
class CanaryCaseResult:
    """Outcome of one adversarial fault-injection canary against a gate or escape signal."""

    target_id: str
    fault_injected: str
    killed: bool
    observed: str


@dataclass(frozen=True)
class SelfTestReport:
    """Aggregated outcome of all 28 adversarial watch-the-watchmen canary checks."""

    schema_version: str
    verdict: str  # "PASS" | "FAIL"
    killed: int
    total: int
    cases: tuple[CanaryCaseResult, ...]

    def to_dict(self) -> dict[str, Any]:
        """Serialize SelfTestReport to canonical JSON-compatible dictionary."""
        return asdict(self)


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
]
