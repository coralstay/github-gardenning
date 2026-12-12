# ---
# title: metrics-renderer
# description: WorkspaceSnapshot을 Markdown 스냅샷 표와 JSON으로 변환하는 순수 컴포넌트
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-11'
# updated_date: '2026-12-12'
# ---
# [왜] 수집·분류 로직과 문자열 포매팅을 분리해야 JSON 파이프라인과 마크다운 갱신을
#   동시에 지원하면서 헤딩 계층·소수점 정밀도·표 이스케이프를 일관 유지할 수 있다.
# [동작] 입력: WorkspaceSnapshot 불변 객체 및 base_heading → 처리: 이스케이프 적용
#   Markdown 표(기둥 A·B·C + MANIFEST.json) 또는 키 정렬 JSON 생성 → 출력: UTF-8 문자열.
# [확인] tests/test_metrics.py·test_regression.py 정밀도·이스케이프·라운드트립으로 확인.
# [한계] 문서를 직접 덮어쓰지 않고 순수 문자열만 반환하며 실제 파일 패치는 garden이 담당.
"""Pure formatters converting WorkspaceSnapshot to Markdown tables or JSON."""

from __future__ import annotations

import json

from metrics.models import MatrixAssignment, WorkspaceSnapshot

AGILE_HOOKS_DRAFTS_URL = (
    "https://github.com/coralstay/claude-code-agile-hooks/tree/main/backlog/drafts"
)
EBPF_DRAFTS_URL = (
    "https://github.com/coralstay/ebpf-wire-to-code-tracer/tree/main/backlog/drafts"
)


def _fmt_pct(value: float | None, decimals: int = 2) -> str:
    """Format optional percentage value to fixed decimals or return honest unmeasured marker."""
    return f"{value:.{decimals}f}%" if value is not None else "측정 불가"


def _esc_cell(text: object) -> str:
    """Escape pipe and newline characters so untrusted strings never break GFM tables."""
    return (
        str(text)
        .replace("\r\n", " ")
        .replace("\n", " ")
        .replace("\r", " ")
        .replace("|", "\\|")
        .strip()
    )


def render_json(snapshot: WorkspaceSnapshot) -> str:
    """Render snapshot as canonical, key-sorted UTF-8 JSON."""
    return json.dumps(snapshot.to_dict(), ensure_ascii=False, indent=2, sort_keys=True) + "\n"


def _render_pillar_a_section(
    snapshot: WorkspaceSnapshot,
    assign_by_repo: dict[str, MatrixAssignment],
    h_sub: str,
) -> list[str]:
    sw, lw = snapshot.short_window_days, snapshot.long_window_days
    lines = [
        f"{h_sub} 기둥 A — `git log` 실질 변경 빈도 · 절차 비중 · 질 지표 (`3×3`)",
        "",
        f"| 저장소 | {sw}d | `W{sw}` | {lw}d | `W{lw}` | "
        "`O_proc%` | `Fix` | `Q_fix%` | `3×3` 셀 | 질 판정 |",
        "| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |",
    ]
    for m in snapshot.repo_metrics:
        a = assign_by_repo.get(m.name)
        cell_str = f"`{a.cell_id}`{' ⚠️' if a.is_warning else ''}" if a else "`?`"
        q_str = f"`{a.quality_status}`" if a else "`unknown`"
        lines.append(
            f"| `{_esc_cell(m.name)}` | {m.commits_short} | **{m.work_short}** | "
            f"{m.commits_long} | {m.work_long} | `{m.process_overhead_pct:.1f}%` | "
            f"{m.fix_long} | `{m.quality_fix_pct:.1f}%` | {cell_str} | {q_str} |"
        )
    lines.append("")
    return lines


def _render_co_change_section(snapshot: WorkspaceSnapshot, h_sub: str) -> list[str]:
    lw = snapshot.long_window_days
    lines = [f"{h_sub} 횡단 동시 변경 결합 상위 쌍 (`K_{lw}` · `J_{lw}`)", ""]
    if snapshot.co_change_pairs:
        lines.append(f"| 동시 변경 (`K_{lw}`) | 결합률 (`J_{lw}`) | 저장소 쌍 |")
        lines.append("| :---: | :---: | :--- |")
        for pair in snapshot.co_change_pairs:
            lines.append(
                f"| `{pair.co_change_days}일` | `{pair.jaccard_pct:.1f}%` | "
                f"`{_esc_cell(pair.repo_a)}` ↔ `{_esc_cell(pair.repo_b)}` |"
            )
    else:
        lines.append("*(동시 변경 임계치 충족 쌍 없음)*")
    lines.append("")
    return lines


def _render_pillar_b_section(snapshot: WorkspaceSnapshot, h_sub: str) -> list[str]:
    h = snapshot.hook_metrics
    top_tools_str = (
        " · 상위 실패: "
        + ", ".join(f"`{_esc_cell(k)}` {v}" for k, v in h.top_failed_tools[:3])
        if h.top_failed_tools
        else ""
    )
    attempts = h.post_tool_use + h.post_tool_failure
    if h.hook_block_events is not None and h.hook_block_rate_pct is not None:
        block_detail = (
            f"`hook-blocks.jsonl` `{h.hook_block_events}`건 "
            f"(도구 `{attempts}` · Stop `{h.stop_events}`)"
        )
    else:
        block_detail = (
            f"`hook-blocks.jsonl` 미생성 ([`agile-hooks DRAFT-15`]({AGILE_HOOKS_DRAFTS_URL}) 대기)"
        )
    return [
        f"{h_sub} 기둥 B — Claude 훅 통계 (`status: {_esc_cell(h.status)}`)",
        "",
        "| 지표 | 실측값 | 세부 수치 |",
        "| :--- | :---: | :--- |",
        f"| 도구 실패율 (`E_tool`) | **{_fmt_pct(h.tool_failure_rate_pct, 2)}** | "
        f"`PostToolUseFailure={h.post_tool_failure}` / `{attempts}`{top_tools_str} |",
        f"| 계획 선행 위반률 (`V_plan`) | **{_fmt_pct(h.unplanned_edit_rate_pct, 2)}** | "
        f"`{h.edited_before_plan_sessions} / {h.edited_sessions}` "
        f"편집 세션 (총 `{h.pipeline_sessions}`세션) |",
        f"| 초안 승격률 (`P_draft`) | **{_fmt_pct(h.draft_promotion_rate_pct, 2)}** | "
        f"`{h.drafts_promoted} / {h.drafts_created}` |",
        f"| 훅 물리 차단률 (`B_hook`) | **{_fmt_pct(h.hook_block_rate_pct, 2)}** | "
        f"{block_detail} |",
        "",
    ]


def _render_pillar_c_section(snapshot: WorkspaceSnapshot, h_sub: str) -> list[str]:
    e = snapshot.ebpf_metrics
    ebpf_note = (
        "26 `ebpf-wire-to-code-tracer` ↔ 24 실운영 타겟 미연결 "
        f"([`ebpf DRAFT-4`]({EBPF_DRAFTS_URL}) 연동 예정)"
        if e.status == "not_connected" and "DRAFT-4" in e.note
        else _esc_cell(e.note)
    )
    return [
        f"{h_sub} 기둥 C — 실서비스 `eBPF` 런타임 장애 빈도 (`status: {_esc_cell(e.status)}`)",
        "",
        "| 지표 | 실측값 | 비고 |",
        "| :--- | :---: | :--- |",
        f"| 커널 드롭·재전송률 (`R_net`) | "
        f"**{_fmt_pct(e.net_drop_retransmit_rate_pct, 3)}** | {ebpf_note} |",
        f"| 커널 큐 지연 초과율 (`R_tail`) | "
        f"**{_fmt_pct(e.tail_latency_exceed_rate_pct, 3)}** | "
        f"대상: `{_esc_cell(e.target_service)}` |",
        f"| 병목·장애 판정 빈도 (`R_verdict`) | "
        f"**{_fmt_pct(e.verdict_fault_rate_pct, 3)}** | "
        f"`traced_requests={e.traced_requests}` |",
    ]


def _render_central_docs_section(snapshot: WorkspaceSnapshot, h_sub: str) -> list[str]:
    c = snapshot.central_docs
    if c is None:
        return []
    title = f"{h_sub} 연결 입력 — `~/central-docs/MANIFEST.json` (`status: {_esc_cell(c.status)}`)"
    lines = ["", title, ""]
    if c.status == "unavailable":
        lines.append("*(MANIFEST.json 미탐지 — 오프라인/격리 환경 또는 미수집 상태)*")
        return lines
    if c.status == "corrupt":
        msg = _esc_cell("; ".join(c.audit_warnings))
        lines.append(f"*(⚠️ MANIFEST.json 손상 감지: {msg})*")
        return lines

    ws_cnt = dict(c.counts_by_origin_scope).get("workspace", 0)
    lines.extend(
        [
            "| 항목 | 실측값 | 비고 |",
            "| :--- | :---: | :--- |",
            f"| 수집 파일 (전체 / 비-혼입) | **`{c.total_files:,}`** / `{c.clean_files:,}` | "
            f"비-혼입 `.md={c.md_files:,}` · 비-MD=`{c.non_md_files:,}` · "
            f"`workspace={ws_cnt:,}` · `.opensource` 혼입=`{c.opensource_leak_files:,}` |",
            f"| 영구 보존 프롬프트 (Append-only) | **`{c.extracted_prompt_count:,}건`** | "
            f"이전 아카이브 승계 `{c.preserved_prompt_count:,}건` |",
            f"| L4 실행 궤적 · Git 커밋 | **`{c.trajectory_session_count:,}세션`** / "
            f"`{c.git_commit_count:,}커밋` | 총 `{c.trajectory_event_count:,}` 스텝 |",
            f"| 핵심 결정·메모리 · 민감정보 정화 | **`{c.decision_digest_count:,}건`** / "
            f"`{c.redaction_total:,}치환` | 스냅샷 시각 `{_esc_cell(c.generated_at or 'N/A')}` |",
        ]
    )
    if c.counts_by_hierarchy:
        hier = " · ".join(f"`{_esc_cell(k)}`={v:,}" for k, v in c.counts_by_hierarchy)
        lines.append(f"| 5계층 분포 (`L0`~`L4`) | `{len(c.counts_by_hierarchy)}계층` | {hier} |")
    if c.audit_warnings:
        warns = _esc_cell("; ".join(c.audit_warnings))
        lines.append(f"| 커버리지 감사 경고 | ⚠️ `{len(c.audit_warnings)}건` | {warns} |")
    return lines


def render_markdown(snapshot: WorkspaceSnapshot, base_heading: str = "##") -> str:
    """Render snapshot as GitHub-Flavored Markdown tables across all pillars and central-docs."""
    h_main = base_heading
    h_sub = f"{base_heading}#"
    assign_by_repo: dict[str, MatrixAssignment] = {a.repo_name: a for a in snapshot.assignments}

    tot_long = sum(m.commits_long for m in snapshot.repo_metrics)
    tot_work = sum(m.work_long for m in snapshot.repo_metrics)
    tot_proc = sum(m.process_long for m in snapshot.repo_metrics)
    tot_fix = sum(m.fix_long for m in snapshot.repo_metrics)
    global_proc_pct = (100.0 * tot_proc / tot_long) if tot_long > 0 else 0.0
    global_qfix_pct = (100.0 * tot_fix / tot_work) if tot_work > 0 else 0.0

    lines: list[str] = [
        f"{h_main} 3대 에이전틱 관측 실측 스냅샷 (`{_esc_cell(snapshot.generated_at)}`)",
        "",
        f"> 저장소 `{len(snapshot.repo_metrics)}개` · 최근 `{snapshot.long_window_days}일` "
        f"총 커밋 `{tot_long}건` "
        f"(절차 메타 `{tot_proc}건` `{global_proc_pct:.1f}%` + 실질 작업 `{tot_work}건`, "
        f"`fix:`/`revert` `{tot_fix}건` · 전역 `Q_fix={global_qfix_pct:.1f}%`)",
        "",
    ]
    lines.extend(_render_pillar_a_section(snapshot, assign_by_repo, h_sub))
    lines.extend(_render_co_change_section(snapshot, h_sub))
    lines.extend(_render_pillar_b_section(snapshot, h_sub))
    lines.extend(_render_pillar_c_section(snapshot, h_sub))
    lines.extend(_render_central_docs_section(snapshot, h_sub))
    return "\n".join(lines) + "\n"
