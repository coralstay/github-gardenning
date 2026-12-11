# ---
# title: metrics-renderer
# description: WorkspaceSnapshot을 Markdown 스냅샷 표와 기계 가독 JSON으로 변환하는 순수 출력 컴포넌트
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-11'
# updated_date: '2026-12-11'
# ---
# [왜] 수집·분류 로직과 문자열 포매팅을 분리해야 JSON 파이프라인과 마크다운 Record 갱신을 동시에 지원할 수 있다.
# [동작] 입력: WorkspaceSnapshot 불변 객체 → 처리: Markdown 표(기둥 A·B·C + 3×3 판정) 또는 정렬 JSON 문자열 생성 → 출력: UTF-8 문자열.
# [확인] tests/test_metrics.py Markdown·JSON 라운드트립 단위 테스트로 확인.
# [한계] 기존 PROJECT_LIMITS_AND_IDEAS.md 문서를 직접 덮어쓰지 않고 표준출력으로 스냅샷만 생성한다.
"""Pure formatters converting WorkspaceSnapshot to Markdown tables or JSON."""

from __future__ import annotations

import json
from typing import Dict, List, Optional

from metrics.models import MatrixAssignment, WorkspaceSnapshot


def _fmt_pct(value: Optional[float]) -> str:
    """Format optional percentage value or return honest unmeasured marker."""
    return f"{value:.2f}%" if value is not None else "측정 불가"


def render_json(snapshot: WorkspaceSnapshot) -> str:
    """Render snapshot as canonical, key-sorted UTF-8 JSON."""
    return json.dumps(snapshot.to_dict(), ensure_ascii=False, indent=2, sort_keys=True) + "\n"


def render_markdown(snapshot: WorkspaceSnapshot) -> str:
    """Render snapshot as GitHub-Flavored Markdown tables across all three pillars."""
    assign_by_repo: Dict[str, MatrixAssignment] = {a.repo_name: a for a in snapshot.assignments}
    lines: List[str] = []

    tot_long = sum(m.commits_long for m in snapshot.repo_metrics)
    tot_work = sum(m.work_long for m in snapshot.repo_metrics)
    tot_proc = sum(m.process_long for m in snapshot.repo_metrics)
    tot_fix = sum(m.fix_long for m in snapshot.repo_metrics)
    global_proc_pct = (100.0 * tot_proc / tot_long) if tot_long > 0 else 0.0
    global_qfix_pct = (100.0 * tot_fix / tot_work) if tot_work > 0 else 0.0

    lines.append(f"## 3대 에이전틱 관측 실측 스냅샷 (`{snapshot.generated_at}`)")
    lines.append("")
    lines.append(
        f"> 저장소 `{len(snapshot.repo_metrics)}개` · 최근 `{snapshot.long_window_days}일` 총 커밋 `{tot_long}건` "
        f"(절차 메타 `{tot_proc}건` `{global_proc_pct:.1f}%` + 실질 작업 `{tot_work}건`, "
        f"`fix:`/`revert` `{tot_fix}건` · 전역 `Q_fix={global_qfix_pct:.1f}%`)"
    )
    lines.append("")

    # Pillar A table
    lines.append("### 기둥 A — `git log` 실질 변경 빈도 · 절차 비중 · 질 지표 (`3×3`)")
    lines.append("")
    lines.append(
        f"| 저장소 | {snapshot.short_window_days}d | `W{snapshot.short_window_days}` | "
        f"{snapshot.long_window_days}d | `W{snapshot.long_window_days}` | `O_proc%` | "
        f"`Fix` | `Q_fix%` | `3×3` 셀 | 질 판정 |"
    )
    lines.append("| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |")
    for m in snapshot.repo_metrics:
        a = assign_by_repo[m.name]
        warn_mark = " ⚠️" if a.is_warning else ""
        lines.append(
            f"| `{m.name}` | {m.commits_short} | **{m.work_short}** | {m.commits_long} | "
            f"{m.work_long} | `{m.process_overhead_pct:.1f}%` | {m.fix_long} | "
            f"`{m.quality_fix_pct:.1f}%` | `{a.cell_id}`{warn_mark} | `{a.quality_status}` |"
        )
    lines.append("")

    # Co-change pairs
    lines.append("### 횡단 동시 변경 결합 상위 쌍 (`K_30` · `J_30`)")
    lines.append("")
    if snapshot.co_change_pairs:
        lines.append("| 동시 변경 (`K_30`) | 결합률 (`J_30`) | 저장소 쌍 |")
        lines.append("| :---: | :---: | :--- |")
        for pair in snapshot.co_change_pairs:
            lines.append(
                f"| `{pair.co_change_days}일` | `{pair.jaccard_pct:.1f}%` | `{pair.repo_a}` ↔ `{pair.repo_b}` |"
            )
    else:
        lines.append("*(동시 변경 임계치 충족 쌍 없음)*")
    lines.append("")

    # Pillar B
    h = snapshot.hook_metrics
    lines.append(f"### 기둥 B — Claude 훅 통계 (`status: {h.status}`)")
    lines.append("")
    lines.append("| 지표 | 실측값 | 세부 수치 |")
    lines.append("| :--- | :---: | :--- |")
    lines.append(
        f"| 도구 실패율 (`E_tool`) | **{_fmt_pct(h.tool_failure_rate_pct)}** | "
        f"`PostToolUseFailure={h.post_tool_failure}` / `{h.post_tool_use + h.post_tool_failure}` |"
    )
    lines.append(
        f"| 계획 선행 위반률 (`V_plan`) | **{_fmt_pct(h.unplanned_edit_rate_pct)}** | "
        f"`{h.edited_before_plan_sessions} / {h.edited_sessions}` 편집 세션 (총 `{h.pipeline_sessions}`세션) |"
    )
    lines.append(
        f"| 초안 승격률 (`P_draft`) | **{_fmt_pct(h.draft_promotion_rate_pct)}** | "
        f"`{h.drafts_promoted} / {h.drafts_created}` |"
    )
    block_detail = (
        f"`hook-blocks.jsonl` `{h.hook_block_events}건`"
        if h.hook_block_events is not None
        else "`hook-blocks.jsonl` 미생성 (`agile-hooks DRAFT-15` 대기)"
    )
    lines.append(f"| 훅 물리 차단률 (`B_hook`) | **{_fmt_pct(h.hook_block_rate_pct)}** | {block_detail} |")
    lines.append("")

    # Pillar C
    e = snapshot.ebpf_metrics
    lines.append(f"### 기둥 C — 실서비스 `eBPF` 런타임 장애 빈도 (`status: {e.status}`)")
    lines.append("")
    lines.append("| 지표 | 실측값 | 비고 |")
    lines.append("| :--- | :---: | :--- |")
    lines.append(f"| 커널 드롭·재전송률 (`R_net`) | **{_fmt_pct(e.net_drop_retransmit_rate_pct)}** | {e.note} |")
    lines.append(
        f"| 커널 큐 지연 초과율 (`R_tail`) | **{_fmt_pct(e.tail_latency_exceed_rate_pct)}** | 대상: `{e.target_service}` |"
    )
    lines.append(
        f"| 병목·장애 판정 빈도 (`R_verdict`) | **{_fmt_pct(e.verdict_fault_rate_pct)}** | `traced_requests={e.traced_requests}` |"
    )

    if snapshot.central_docs is not None:
        c = snapshot.central_docs
        lines.append("")
        lines.append(f"### 연결 입력 — `~/central-docs/MANIFEST.json` (`status: {c.status}`)")
        lines.append("")
        if c.status == "unavailable":
            lines.append("*(MANIFEST.json 미탐지 — 오프라인/격리 환경 또는 미수집 상태)*")
        else:
            lines.append("| 항목 | 실측값 | 비고 |")
            lines.append("| :--- | :---: | :--- |")
            lines.append(
                f"| 수집 파일 (전체 / 순수 워크스페이스) | **`{c.total_files:,}`** / `{c.clean_files:,}` | "
                f"`.md={c.md_files:,}` · 비-MD=`{c.non_md_files:,}` · `.opensource` 혼입=`{c.opensource_leak_files:,}` |"
            )
            lines.append(
                f"| 영구 보존 프롬프트 (Append-only) | **`{c.extracted_prompt_count:,}건`** | "
                f"이전 아카이브 승계 `{c.preserved_prompt_count:,}건` |"
            )
            lines.append(
                f"| L4 실행 궤적 · Git 커밋 | **`{c.trajectory_session_count:,}세션`** / `{c.git_commit_count:,}커밋` | "
                f"총 `{c.trajectory_event_count:,}` 스텝 |"
            )
            lines.append(
                f"| 핵심 결정·메모리 · 민감정보 정화 | **`{c.decision_digest_count:,}건`** / `{c.redaction_total:,}치환` | "
                f"스냅샷 시각 `{c.generated_at or 'N/A'}` |"
            )
            if c.counts_by_hierarchy:
                hier_str = " · ".join(f"`{k}`={v:,}" for k, v in c.counts_by_hierarchy)
                lines.append(f"| 5계층 분포 (`L0`~`L4`) | `{len(c.counts_by_hierarchy)}계층` | {hier_str} |")
            if c.audit_warnings:
                warn_str = "; ".join(c.audit_warnings)
                lines.append(f"| 커버리지 감사 경고 | ⚠️ `{len(c.audit_warnings)}건` | {warn_str} |")
    return "\n".join(lines) + "\n"
