# ---
# title: metrics-models
# description: 3대 관측 기둥(git log · Claude 훅 · eBPF)과 3×3 매트릭스 판정 결과를 표현하는 불변 데이터 모델
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-11'
# updated_date: '2026-12-11'
# ---
# [왜] 수집기·매트릭스 판정기·렌더러가 비정형 dict로 결합되면 필드 누락이나 타입 드리프트가 조용히 퍼진다.
# [동작] 입력: 각 수집기·분류기 산출 값 → 처리: frozen dataclass 불변 계약으로 캡슐화 및 직렬화(to_dict) 제공 → 출력: 타입이 고정된 스냅샷 모델.
# [확인] tests/test_metrics.py 직렬화·불변성 테스트로 확인.
# [한계] 스키마 버전 관리는 단순 문자열(schema_version)로 두며 외부 JSON Schema 검증기는 의존하지 않는다.
"""Immutable data contracts shared across collectors, matrix classifier, and renderers."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Dict, List, Optional, Tuple


@dataclass(frozen=True)
class RepoSpec:
    """Repository location and blast-radius scope definition."""

    name: str
    path: str
    scope: str  # "global" | "pipeline" | "vertical"


@dataclass(frozen=True)
class RepoMetric:
    """Pillar A (git log) per-repository effective frequency, overhead, and quality metrics."""

    name: str
    scope: str
    commits_short: int
    work_short: int
    commits_long: int
    work_long: int
    process_long: int
    fix_long: int
    total_commits: int
    last_commit_date: str
    process_overhead_pct: float
    quality_fix_pct: float
    active_dates_long: Tuple[str, ...]


@dataclass(frozen=True)
class CoChangePair:
    """Temporal/logical co-change coupling between two repositories."""

    repo_a: str
    repo_b: str
    co_change_days: int
    union_days: int
    jaccard_pct: float


@dataclass(frozen=True)
class MatrixAssignment:
    """3x3 matrix cell assignment and quality diagnosis for one repository."""

    repo_name: str
    scope: str
    frequency_band: str  # "slow" | "medium" | "fast"
    cell_id: str  # "1".."9" (①..⑨)
    cell_label: str
    is_warning: bool
    quality_status: str  # "healthy" | "watch" | "rework_alert" | "low_sample"


@dataclass(frozen=True)
class HookMetrics:
    """Pillar B (~/.claude/hooks-logs) agentic hook execution and friction metrics."""

    status: str  # "live" | "partial" | "unavailable"
    date_start: Optional[str]
    date_end: Optional[str]
    post_tool_use: int
    post_tool_failure: int
    stop_events: int
    tool_failure_rate_pct: Optional[float]
    top_failed_tools: Tuple[Tuple[str, int], ...]
    pipeline_sessions: int
    edited_sessions: int
    plan_mode_sessions: int
    plan_approved_sessions: int
    edited_before_plan_sessions: int
    unplanned_edit_rate_pct: Optional[float]
    drafts_created: int
    drafts_promoted: int
    draft_promotion_rate_pct: Optional[float]
    hook_block_events: Optional[int]
    hook_block_rate_pct: Optional[float]
    dead_rules_records: int
    context_hogs_records: int
    config_watch_records: int
    dead_end_records: int


@dataclass(frozen=True)
class EbpfMetrics:
    """Pillar C (ebpf-wire-to-code-tracer <-> target service) runtime fault metrics."""

    status: str  # "live" | "not_connected"
    target_service: str
    traced_requests: int
    net_drop_retransmit_rate_pct: Optional[float]
    tail_latency_exceed_rate_pct: Optional[float]
    verdict_fault_rate_pct: Optional[float]
    note: str


@dataclass(frozen=True)
class WorkspaceSnapshot:
    """Complete aggregated telemetry snapshot across all three pillars and 3x3 matrix."""

    schema_version: str
    generated_at: str
    short_window_days: int
    long_window_days: int
    repo_metrics: Tuple[RepoMetric, ...]
    assignments: Tuple[MatrixAssignment, ...]
    co_change_pairs: Tuple[CoChangePair, ...]
    hook_metrics: HookMetrics
    ebpf_metrics: EbpfMetrics

    def to_dict(self) -> Dict[str, object]:
        """Serialize snapshot to plain JSON-compatible dictionary."""
        return asdict(self)
