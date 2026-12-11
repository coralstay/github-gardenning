# ---
# title: metrics-models
# description: 3대 관측 기둥·MANIFEST 입력·3×3 매트릭스 판정 결과를 표현하는 불변 데이터 모델
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-11'
# updated_date: '2026-12-12'
# ---
# [왜] 수집기·매트릭스 판정기·렌더러가 비정형 dict로 결합되면 필드 누락이나 타입 드리프트가 퍼진다.
# [동작] 입력: 수집기·분류기 산출 값 → 처리: frozen dataclass 불변 계약 캡슐화 및
#   to_dict/from_dict 직렬화 제공 → 출력: 타입이 고정된 스냅샷 모델.
# [확인] tests/test_metrics.py 및 tests/test_regression.py 직렬화·불변성 라운드트립 테스트로 확인.
# [한계] 스키마 버전 관리는 단순 문자열(schema_version)로 두며 외부 JSON Schema 검증기는 의존하지 않는다.
"""Immutable data contracts shared across collectors, matrix classifier, and renderers."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any


@dataclass(frozen=True)
class CentralDocsMetrics:
    """Provenance archive input bound from ~/central-docs/MANIFEST.json."""

    status: str  # "live" | "warn" | "unavailable"
    generated_at: str | None
    total_files: int
    clean_files: int
    opensource_leak_files: int
    md_files: int
    non_md_files: int
    decision_digest_count: int
    extracted_prompt_count: int
    preserved_prompt_count: int
    trajectory_session_count: int
    trajectory_event_count: int
    git_commit_count: int
    redaction_total: int
    counts_by_category: tuple[tuple[str, int], ...]
    clean_counts_by_category: tuple[tuple[str, int], ...]
    counts_by_hierarchy: tuple[tuple[str, int], ...]
    counts_by_origin_scope: tuple[tuple[str, int], ...]
    audit_warnings: tuple[str, ...]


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
    active_dates_long: tuple[str, ...]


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
    cell_id: str  # "①".."⑨"
    cell_label: str
    is_warning: bool
    quality_status: str  # "healthy" | "watch" | "rework_alert" | "low_sample"


@dataclass(frozen=True)
class HookMetrics:
    """Pillar B (~/.claude/hooks-logs) agentic hook execution and friction metrics."""

    status: str  # "live" | "partial" | "unavailable"
    date_start: str | None
    date_end: str | None
    post_tool_use: int
    post_tool_failure: int
    stop_events: int
    tool_failure_rate_pct: float | None
    top_failed_tools: tuple[tuple[str, int], ...]
    pipeline_sessions: int
    edited_sessions: int
    plan_mode_sessions: int
    plan_approved_sessions: int
    edited_before_plan_sessions: int
    unplanned_edit_rate_pct: float | None
    drafts_created: int
    drafts_promoted: int
    draft_promotion_rate_pct: float | None
    hook_block_events: int | None
    hook_block_rate_pct: float | None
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
    net_drop_retransmit_rate_pct: float | None
    tail_latency_exceed_rate_pct: float | None
    verdict_fault_rate_pct: float | None
    note: str


@dataclass(frozen=True)
class WorkspaceSnapshot:
    """Complete aggregated telemetry snapshot across all pillars, 3x3 matrix, and central-docs."""

    schema_version: str
    generated_at: str
    short_window_days: int
    long_window_days: int
    repo_metrics: tuple[RepoMetric, ...]
    assignments: tuple[MatrixAssignment, ...]
    co_change_pairs: tuple[CoChangePair, ...]
    hook_metrics: HookMetrics
    ebpf_metrics: EbpfMetrics
    central_docs: CentralDocsMetrics | None = None

    def to_dict(self) -> dict[str, Any]:
        """Serialize snapshot to plain JSON-compatible dictionary."""
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> WorkspaceSnapshot:
        """Reconstruct immutable WorkspaceSnapshot from serialized JSON dictionary."""
        if not isinstance(data, dict):
            raise TypeError("WorkspaceSnapshot JSON root must be an object")

        def _opt_float(val: object) -> float | None:
            if val is None or isinstance(val, bool):
                return None
            if isinstance(val, (int, float, str)):
                return float(val)
            raise TypeError(f"expected numeric value, got {type(val).__name__}")

        def _opt_int(val: object) -> int | None:
            if val is None or isinstance(val, bool):
                return None
            if isinstance(val, (int, str)):
                return int(val)
            raise TypeError(f"expected integer value, got {type(val).__name__}")
        repo_metrics = tuple(
            RepoMetric(
                name=str(m["name"]),
                scope=str(m["scope"]),
                commits_short=int(m["commits_short"]),
                work_short=int(m["work_short"]),
                commits_long=int(m["commits_long"]),
                work_long=int(m["work_long"]),
                process_long=int(m["process_long"]),
                fix_long=int(m["fix_long"]),
                total_commits=int(m["total_commits"]),
                last_commit_date=str(m["last_commit_date"]),
                process_overhead_pct=float(m["process_overhead_pct"]),
                quality_fix_pct=float(m["quality_fix_pct"]),
                active_dates_long=tuple(str(d) for d in m.get("active_dates_long", ())),
            )
            for m in data.get("repo_metrics", ())
        )
        assignments = tuple(
            MatrixAssignment(
                repo_name=str(a["repo_name"]),
                scope=str(a["scope"]),
                frequency_band=str(a["frequency_band"]),
                cell_id=str(a["cell_id"]),
                cell_label=str(a["cell_label"]),
                is_warning=bool(a["is_warning"]),
                quality_status=str(a["quality_status"]),
            )
            for a in data.get("assignments", ())
        )
        co_change_pairs = tuple(
            CoChangePair(
                repo_a=str(p["repo_a"]),
                repo_b=str(p["repo_b"]),
                co_change_days=int(p["co_change_days"]),
                union_days=int(p["union_days"]),
                jaccard_pct=float(p["jaccard_pct"]),
            )
            for p in data.get("co_change_pairs", ())
        )
        hm = data["hook_metrics"]
        hook_metrics = HookMetrics(
            status=str(hm["status"]),
            date_start=hm.get("date_start"),
            date_end=hm.get("date_end"),
            post_tool_use=int(hm["post_tool_use"]),
            post_tool_failure=int(hm["post_tool_failure"]),
            stop_events=int(hm["stop_events"]),
            tool_failure_rate_pct=_opt_float(hm.get("tool_failure_rate_pct")),
            top_failed_tools=tuple((str(k), int(v)) for k, v in hm.get("top_failed_tools", ())),
            pipeline_sessions=int(hm["pipeline_sessions"]),
            edited_sessions=int(hm["edited_sessions"]),
            plan_mode_sessions=int(hm["plan_mode_sessions"]),
            plan_approved_sessions=int(hm["plan_approved_sessions"]),
            edited_before_plan_sessions=int(hm["edited_before_plan_sessions"]),
            unplanned_edit_rate_pct=_opt_float(hm.get("unplanned_edit_rate_pct")),
            drafts_created=int(hm["drafts_created"]),
            drafts_promoted=int(hm["drafts_promoted"]),
            draft_promotion_rate_pct=_opt_float(hm.get("draft_promotion_rate_pct")),
            hook_block_events=_opt_int(hm.get("hook_block_events")),
            hook_block_rate_pct=_opt_float(hm.get("hook_block_rate_pct")),
            dead_rules_records=int(hm["dead_rules_records"]),
            context_hogs_records=int(hm["context_hogs_records"]),
            config_watch_records=int(hm["config_watch_records"]),
            dead_end_records=int(hm["dead_end_records"]),
        )
        em = data["ebpf_metrics"]
        ebpf_metrics = EbpfMetrics(
            status=str(em["status"]),
            target_service=str(em["target_service"]),
            traced_requests=int(em["traced_requests"]),
            net_drop_retransmit_rate_pct=_opt_float(em.get("net_drop_retransmit_rate_pct")),
            tail_latency_exceed_rate_pct=_opt_float(em.get("tail_latency_exceed_rate_pct")),
            verdict_fault_rate_pct=_opt_float(em.get("verdict_fault_rate_pct")),
            note="" if em.get("note") is None else str(em["note"]),
        )
        cd_raw = data.get("central_docs")
        central_docs: CentralDocsMetrics | None = None
        if isinstance(cd_raw, dict):
            central_docs = CentralDocsMetrics(
                status=str(cd_raw["status"]),
                generated_at=cd_raw.get("generated_at"),
                total_files=int(cd_raw["total_files"]),
                clean_files=int(cd_raw["clean_files"]),
                opensource_leak_files=int(cd_raw["opensource_leak_files"]),
                md_files=int(cd_raw["md_files"]),
                non_md_files=int(cd_raw["non_md_files"]),
                decision_digest_count=int(cd_raw["decision_digest_count"]),
                extracted_prompt_count=int(cd_raw["extracted_prompt_count"]),
                preserved_prompt_count=int(cd_raw["preserved_prompt_count"]),
                trajectory_session_count=int(cd_raw["trajectory_session_count"]),
                trajectory_event_count=int(cd_raw["trajectory_event_count"]),
                git_commit_count=int(cd_raw["git_commit_count"]),
                redaction_total=int(cd_raw["redaction_total"]),
                counts_by_category=tuple((str(k), int(v)) for k, v in cd_raw.get("counts_by_category", ())),
                clean_counts_by_category=tuple(
                    (str(k), int(v)) for k, v in cd_raw.get("clean_counts_by_category", ())
                ),
                counts_by_hierarchy=tuple((str(k), int(v)) for k, v in cd_raw.get("counts_by_hierarchy", ())),
                counts_by_origin_scope=tuple((str(k), int(v)) for k, v in cd_raw.get("counts_by_origin_scope", ())),
                audit_warnings=tuple(str(w) for w in cd_raw.get("audit_warnings", ())),
            )
        return cls(
            schema_version=str(data["schema_version"]),
            generated_at=str(data["generated_at"]),
            short_window_days=int(data["short_window_days"]),
            long_window_days=int(data["long_window_days"]),
            repo_metrics=repo_metrics,
            assignments=assignments,
            co_change_pairs=co_change_pairs,
            hook_metrics=hook_metrics,
            ebpf_metrics=ebpf_metrics,
            central_docs=central_docs,
        )
