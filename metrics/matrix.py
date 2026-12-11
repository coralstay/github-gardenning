# ---
# title: metrics-matrix-3x3
# description: 파급 범위(3) × 실질 변경 빈도 W_7(3) 기반 3×3 셀 배정(①~⑨), 단조성 검증 및 질 지표(Q_fix) 판정기
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-11'
# updated_date: '2026-12-11'
# ---
# [왜] Cox(2008)·Krisper(2021)·Taggart & Wilke(2025)에 따라 3×3 매트릭스는 서열 곱셈이 아니라 비율 척도 임계치와 단조성 불변식으로 판정해야 한다.
# [동작] 입력: RepoMetric 목록 → 처리: W_7 임계치(0~2 Slow · 3~10 Medium · 11+ Fast)와 파급 범위로 ①~⑨ 배정, Q_fix(15%/25%) 질 판정, 단조성 자체 검증 → 출력: MatrixAssignment 튜플.
# [확인] tests/test_metrics.py 9개 셀 전수 매핑·단조성 검증·질 경계값 테스트로 확인.
# [한계] 신규 스캐폴딩이나 아카이브 일괄 발행 예외 여부는 판정기 내부에서 자동 면제하지 않고 사람 해석에 남긴다.
"""3x3 operating matrix classifier (blast radius x effective frequency W_7) and quality assessor."""

from __future__ import annotations

from collections.abc import Sequence

from metrics.models import MatrixAssignment, RepoMetric

SCOPE_ORDER = ("vertical", "pipeline", "global")
FREQ_ORDER = ("slow", "medium", "fast")

# (scope, freq_band) -> (cell_id, korean_label, severity_rank 0=L / 1=M / 2=H, is_warning)
CELL_TABLE: dict[tuple[str, str], tuple[str, str, int, bool]] = {
    ("global", "slow"): ("①", "헌법 · 토대 (정상 · 안정)", 0, False),
    ("global", "medium"): ("②", "전역 진화 (계획적 개편)", 1, False),
    ("global", "fast"): ("③", "전역 위험 경보 (토대 불안정)", 2, True),
    ("pipeline", "slow"): ("④", "확정 계약 (안정 인터페이스)", 0, False),
    ("pipeline", "medium"): ("⑤", "설계 분기점 대기실 (핵심 실험)", 1, False),
    ("pipeline", "fast"): ("⑥", "결합 마찰 경보 (경계 누수)", 2, True),
    ("vertical", "slow"): ("⑦", "성숙 · 보관 (안정)", 0, False),
    ("vertical", "medium"): ("⑧", "저장소 마일스톤 (기능·실험 단위)", 1, False),
    ("vertical", "fast"): ("⑨", "일상 애자일 실행 (정상 작업)", 1, False),
}


def classify_frequency(work_short: int, slow_max: int = 2, medium_max: int = 10) -> str:
    """Classify 7-day effective work commits W_7 into 'slow', 'medium', or 'fast'."""
    if work_short <= slow_max:
        return "slow"
    if work_short <= medium_max:
        return "medium"
    return "fast"


def assess_quality(work_long: int, quality_fix_pct: float, min_sample: int = 5) -> str:
    """Classify 30-day rework quality Q_fix into healthy / watch / rework_alert / low_sample."""
    if work_long < min_sample:
        return "low_sample"
    if quality_fix_pct <= 15.0:
        return "healthy"
    if quality_fix_pct <= 25.0:
        return "watch"
    return "rework_alert"


def verify_monotonicity() -> bool:
    """Verify Cox/Taggart monotonicity: increasing scope or frequency never decreases severity rank."""
    for s_idx, scope in enumerate(SCOPE_ORDER):
        for f_idx, freq in enumerate(FREQ_ORDER):
            rank = CELL_TABLE[(scope, freq)][2]
            if s_idx + 1 < len(SCOPE_ORDER):
                higher_scope_rank = CELL_TABLE[(SCOPE_ORDER[s_idx + 1], freq)][2]
                if higher_scope_rank < rank:
                    return False
            if f_idx + 1 < len(FREQ_ORDER):
                higher_freq_rank = CELL_TABLE[(scope, FREQ_ORDER[f_idx + 1])][2]
                if higher_freq_rank < rank:
                    return False
    return True


def assign_repo_cell(
    metric: RepoMetric,
    slow_max: int = 2,
    medium_max: int = 10,
) -> MatrixAssignment:
    """Assign one repository metric to its 3x3 cell and exact unrounded rework quality status."""
    scope = metric.scope if metric.scope in SCOPE_ORDER else "vertical"
    freq = classify_frequency(metric.work_short, slow_max=slow_max, medium_max=medium_max)
    cell_id, label, _, is_warning = CELL_TABLE[(scope, freq)]
    exact_qfix = (100.0 * metric.fix_long / metric.work_long) if metric.work_long > 0 else metric.quality_fix_pct
    q_status = assess_quality(metric.work_long, exact_qfix)
    return MatrixAssignment(
        repo_name=metric.name,
        scope=scope,
        frequency_band=freq,
        cell_id=cell_id,
        cell_label=label,
        is_warning=is_warning,
        quality_status=q_status,
    )


def classify_workspace(
    repo_metrics: Sequence[RepoMetric],
    slow_max: int = 2,
    medium_max: int = 10,
) -> tuple[MatrixAssignment, ...]:
    """Assign 3x3 cells across all repositories."""
    return tuple(assign_repo_cell(m, slow_max=slow_max, medium_max=medium_max) for m in repo_metrics)
