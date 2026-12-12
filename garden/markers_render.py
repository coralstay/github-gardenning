# ---
# title: garden-markers-render
# description: GardenCatalog·WorkspaceSnapshot 기반 결정론적 AUTO 마크다운 블록 순수 렌더러
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] 마커 파서·패처(markers.py)와 마크다운 블록 렌더러를 분리해
#   파일 길이·함수 길이·복잡도를 억제하면서 100% 순수 함수형 코어를 유지한다.
# [동작] 입력: GardenCatalog·WorkspaceSnapshot → 처리: 표 셀 이스케이프와
#   AUTO 블록(스냅샷·맵·인벤토리·지표·핸드오프·할 일·리포트) 렌더링 → 출력: 마크다운.
# [확인] tests/test_garden.py·test_regression.py·test_properties.py·
#   test_fitness_and_mutation.py로 확인.
# [한계] 파일 I/O를 전혀 수행하지 않으며, 마커 치환과 원자적 저장은 상위 계층이 맡는다.
"""Pure deterministic Markdown block renderers for AUTO markers and unified reports."""

from __future__ import annotations

from garden.catalog.models import GardenCatalog
from metrics.models import WorkspaceSnapshot
from metrics.renderer import render_markdown as render_metrics_markdown

LIVING_DOC_ROLES: dict[str, str] = {
    "README.md": "저장소 대문과 전체 안내",
    "METRICS_DESIGN.md": (
        "지표 설계 메모 (1장) — 더 나은 SW를 위한 `3×3 + C`(상수 `C` 탐색), "
        "코리코프, DORA 취미 실험"
    ),
    "PROJECT_LIMITS_AND_IDEAS.md": (
        "30개 저장소 통합 Record (SSOT) — `3×3` 매트릭스, 실측 데이터, 할 일과 한계"
    ),
    "GITHUB_PROFILE_README.md": "`github.com/coralstay` 프로필 대문 미러 원고",
    "CLAUDE_HANDOFF.md": "`claude` · `claude-other` 담당 저장소 인계 현황표",
    "TECH_STACK_CATALOG.md": (
        "29개 저장소의 런타임·라이브러리 기술 스택 Record (`PURL` · CycloneDX · 선택 이유)"
    ),
    "WORKSPACE_TREE_MAP.md": "워크스페이스 전체 지도 통합본 (`maps/00~06` 시점 고정 합본)",
}


def _esc_cell(text: object) -> str:
    """Escape pipes and newlines so dynamic labels cannot break Markdown tables."""
    s = str(text)
    return s.replace("\r\n", " ").replace("\n", " ").replace("\r", " ").replace("|", "\\|").strip()


def _fmt_pct(value: object, decimals: int = 2) -> str:
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return f"{value:.{decimals}f}%"
    return "측정 불가"


def _render_workspace_ssot_row(catalog: GardenCatalog) -> str:
    if catalog.workspace_status != "live":
        return (
            "| **워크스페이스 SSOT (`repos.tsv` · `bin/`)** | `unavailable` | "
            "오프라인/격리 환경 — `~/githubs` 미접근 상태 |"
        )
    owners_str = " · ".join(f"`{_esc_cell(k)}` {v}" for k, v in catalog.owner_counts)
    siblings_cnt = catalog.repos_total - len(catalog.workspace_repos)
    return (
        f"| **워크스페이스 SSOT (`repos.tsv` · `bin/`)** | `live` | "
        f"총 **`{catalog.repos_total}개` 저장소** (`~/githubs` {len(catalog.workspace_repos)} "
        f"+ 형제 {siblings_cnt}; 담당: {owners_str}) · "
        f"`~/githubs/bin/` **`{catalog.bin_symlink_count}종`** "
        f"(자체 `{catalog.tools_repo_count}` · 외부 `{catalog.tools_external_count}`) |"
    )


def _render_pillar_a_row(snapshot: WorkspaceSnapshot) -> str:
    tot_long = sum(m.commits_long for m in snapshot.repo_metrics)
    tot_work = sum(m.work_long for m in snapshot.repo_metrics)
    tot_proc = sum(m.process_long for m in snapshot.repo_metrics)
    tot_fix = sum(m.fix_long for m in snapshot.repo_metrics)
    proc_pct = (100.0 * tot_proc / tot_long) if tot_long > 0 else 0.0
    qfix_pct = (100.0 * tot_fix / tot_work) if tot_work > 0 else 0.0
    warns = sum(1 for a in snapshot.assignments if a.is_warning)
    rework_alerts = sum(1 for a in snapshot.assignments if a.quality_status == "rework_alert")
    pillar_a_status = "live" if snapshot.repo_metrics else "unavailable"
    return (
        f"| **기둥 A · `git log` (`metrics`)** | `{pillar_a_status}` | "
        f"`{len(snapshot.repo_metrics)}개` 저장소 · `{snapshot.long_window_days}d` "
        f"`{tot_long:,}건` (실질 `{tot_work:,}` · 절차 `{proc_pct:.1f}%` · "
        f"전역 `Q_fix={qfix_pct:.1f}%`) · `3×3` 경보 `{warns}건` · "
        f"재작업 주의 `{rework_alerts}건` |"
    )


def _render_pillar_bc_rows(snapshot: WorkspaceSnapshot) -> tuple[str, str]:
    h = snapshot.hook_metrics
    row_b = (
        f"| **기둥 B · Claude 훅 (`~/.claude/hooks-logs`)** | `{_esc_cell(h.status)}` | "
        f"도구 실패율 `E_tool={_fmt_pct(h.tool_failure_rate_pct, 2)}` · "
        f"계획 위반 `V_plan={_fmt_pct(h.unplanned_edit_rate_pct, 2)}` · "
        f"초안 승격 `P_draft={_fmt_pct(h.draft_promotion_rate_pct, 2)}` · "
        f"물리 차단 `B_hook={_fmt_pct(h.hook_block_rate_pct, 2)}` |"
    )
    e = snapshot.ebpf_metrics
    row_c = (
        f"| **기둥 C · eBPF 런타임 (`krayctl`)** | `{_esc_cell(e.status)}` | "
        f"`R_net={_fmt_pct(e.net_drop_retransmit_rate_pct, 3)}` · "
        f"`R_tail={_fmt_pct(e.tail_latency_exceed_rate_pct, 3)}` · "
        f"`R_verdict={_fmt_pct(e.verdict_fault_rate_pct, 3)}` (`traced={e.traced_requests:,}`) |"
    )
    return row_b, row_c


def _render_central_docs_row(snapshot: WorkspaceSnapshot) -> str:
    c = snapshot.central_docs
    if c is None or c.status == "unavailable":
        return (
            "| **중앙 아카이브 (`~/central-docs/MANIFEST.json`)** | `unavailable` | "
            "`MANIFEST.json` 미접근 — 오프라인/격리 환경 |"
        )
    if c.status == "corrupt":
        warn_str = _esc_cell("; ".join(c.audit_warnings))
        return (
            "| **중앙 아카이브 (`~/central-docs/MANIFEST.json`)** | `corrupt` | "
            f"⚠️ MANIFEST.json 손상 감지 ({warn_str}) |"
        )
    leak_note = (
        f" *(주의: `.opensource` 혼입 `{c.opensource_leak_files:,}건`, "
        f"감사 경고 `{len(c.audit_warnings)}건`)*"
        if (c.opensource_leak_files > 0 or c.audit_warnings)
        else ""
    )
    return (
        f"| **중앙 아카이브 (`~/central-docs/MANIFEST.json`)** | `{_esc_cell(c.status)}` | "
        f"수집 `{c.total_files:,}건` (비-혼입 `{c.clean_files:,}` · `.md {c.md_files:,}`) · "
        f"프롬프트 **`{c.extracted_prompt_count:,}건`** · "
        f"L4 궤적 `{c.trajectory_session_count:,}세션` · "
        f"민감정보 정화 `{c.redaction_total:,}건`{leak_note} |"
    )


def render_readme_live_snapshot(catalog: GardenCatalog, snapshot: WorkspaceSnapshot) -> str:
    """Render AUTO:README_LIVE_SNAPSHOT combining metrics, central-docs, and workspace SSOT."""
    row_b, row_c = _render_pillar_bc_rows(snapshot)
    lines = [
        (
            f"> **자동 집계 스냅샷 (`{_esc_cell(snapshot.generated_at)}`)** — "
            "`python3 -m garden sync` · 검증 `python3 -m garden check --strict-upstream`"
        ),
        "",
        "| 관측 입력원 | 상태 | 핵심 실측 요약 |",
        "| :--- | :---: | :--- |",
        _render_workspace_ssot_row(catalog),
        _render_pillar_a_row(snapshot),
        row_b,
        row_c,
        _render_central_docs_row(snapshot),
    ]
    return "\n".join(lines)


def render_readme_maps_table(catalog: GardenCatalog) -> str:
    """Render AUTO:README_MAPS_TABLE block with exact disk line counts of maps/00..06."""
    total_map_lines = sum(m.line_count for m in catalog.maps)
    tree_lines = dict(catalog.root_living_docs).get("WORKSPACE_TREE_MAP.md", 0)
    lines = [
        (
            "> **시점 고정 스냅샷 아카이브** — 아래 분할 지도 7편"
            f"(합계 `{total_map_lines:,}줄`)과 "
            f"통합본 [`WORKSPACE_TREE_MAP.md`](./WORKSPACE_TREE_MAP.md)(`{tree_lines:,}줄`)은 "
            "실측 기준일 당시의 구조를 보존한 기록입니다. 최신 수치와 현황은 상단 자동 스냅샷과 "
            "[`PROJECT_LIMITS_AND_IDEAS.md`](./PROJECT_LIMITS_AND_IDEAS.md)에 있습니다."
        ),
        "",
        "| 번호 | 분할 맵 파일 | 스냅샷 기준일 | 제목 | 줄 수 |",
        "| :-: | :--- | :---: | :--- | --: |",
    ]
    for idx, m in enumerate(catalog.maps):
        lines.append(
            f"| **{idx:02d}** | [`{_esc_cell(m.rel_path)}`](./{m.rel_path}) | "
            f"`{_esc_cell(m.snapshot_date)}` | {_esc_cell(m.title)} | {m.line_count:,} |"
        )
    return "\n".join(lines)


def _render_optional_asset_rows(catalog: GardenCatalog) -> list[str]:
    rows: list[str] = []
    if catalog.todo_items:
        open_cnt = sum(1 for t in catalog.todo_items if t.status.lower() != "done")
        rows.append(
            f"| 가드닝 할 일 큐 | [`todo/README.md`](./todo/README.md) | "
            f"총 `{len(catalog.todo_items)}건` (`open {open_cnt}건` · "
            "`requirements-engineering`/`Backlog.md` 분리 운영) |"
        )
    if catalog.runbooks:
        rb_links = " · ".join(
            f"[`{rb.rel_path.split('/')[-1]}`](./{rb.rel_path})" for rb in catalog.runbooks
        )
        rows.append(
            f"| 운영 런북 | [`runbooks/`](./runbooks/) | "
            f"총 `{len(catalog.runbooks)}건` ({rb_links}) |"
        )
    if catalog.has_ref_index:
        rows.append(
            "| 학술 근거 색인 | [`ref/README.md`](./ref/README.md) | "
            "`3×3 + C` · DORA · 에이전트 스케일링 · SE 프로세스 근거 문헌 색인 "
            "*(PDF는 `.gitignore` 격리)* |"
        )
    if catalog.has_prompt_methods:
        rows.append(
            "| 프롬프트 인과 분석 | [`prompt-methods/README.md`](./prompt-methods/README.md) | "
            "6대 공학 기준군 프롬프트·코드 결정 매핑(`00`~`09`, `2026-11-30` 스냅샷) |"
        )
    if catalog.badge_files:
        badge_links = " · ".join(
            f"[`{b.split('/')[-1]}`](./{b})" for b in catalog.badge_files
        )
        rows.append(
            f"| 프로필 배지 | [`badges/`](./badges/) | "
            f"SVG `{len(catalog.badge_files)}종` ({badge_links}) |"
        )
    if catalog.has_trace_dashboard:
        rows.append(
            "| 시각화 산출물 | [`trace_dashboard.html`](./trace_dashboard.html) | "
            "`eBPF-WireToCode-Tracer` 7-Layer 인터랙티브 대시보드 |"
        )
    return rows


def render_readme_garden_inventory(catalog: GardenCatalog) -> str:
    """Render AUTO:README_GARDEN_INVENTORY listing living docs, code packages, and notes."""
    lines = [
        "### 상시 갱신 Record · Python 패키지 · 보조 자산",
        "",
        "| 구분 | 경로 | 역할 / 현황 |",
        "| :--- | :--- | :--- |",
    ]
    for name, _ in catalog.root_living_docs:
        role = LIVING_DOC_ROLES.get(name, "문서")
        lines.append(f"| 상시 Record | [`{name}`](./{name}) | {role} |")
    for pkg, py_cnt in catalog.code_packages:
        lines.append(
            f"| Python 패키지 | [`{pkg}`](./{pkg}) | Python 표준 라이브러리 모듈 `{py_cnt}개` |"
        )
    lines.extend(_render_optional_asset_rows(catalog))
    lines.extend(
        [
            "",
            "### 날짜별 아키텍처 사유 · 회고 · ADR 노트 *(시점 고정 기록)*",
            "",
            "| 작성일 | 파일 | 제목 | 줄 수 |",
            "| :---: | :--- | :--- | --: |",
        ]
    )
    for note in catalog.dated_notes:
        lines.append(
            f"| `{_esc_cell(note.date)}` | [`{_esc_cell(note.rel_path)}`](./{note.rel_path}) | "
            f"{_esc_cell(note.title)} | {note.line_count:,} |"
        )
    return "\n".join(lines)


def render_metrics_snapshot_block(snapshot: WorkspaceSnapshot) -> str:
    """Render AUTO:METRICS_SNAPSHOT block for PROJECT_LIMITS_AND_IDEAS.md §0.4."""
    return render_metrics_markdown(snapshot, base_heading="####").rstrip("\n")


def _format_draft_list(drafts: tuple[str, ...], max_items: int = 8) -> str:
    """Format draft IDs prioritizing newest drafts so active handoffs stay visible."""
    if not drafts:
        return "없음"
    if len(drafts) <= max_items:
        shown = ", ".join(f"`{_esc_cell(d)}`" for d in drafts)
        return f"`{len(drafts)}건` ({shown})"
    tail = drafts[-max_items:]
    omitted = len(drafts) - max_items
    shown = ", ".join(f"`{_esc_cell(d)}`" for d in tail)
    return f"`{len(drafts)}건` (초기 {omitted}건 외 최신: {shown})"


def render_handoff_live_status(
    catalog: GardenCatalog,
    snapshot: WorkspaceSnapshot,
    include_dirty: bool = False,
) -> str:
    """Render deterministic AUTO:HANDOFF_LIVE_STATUS block (committed state)."""
    mode_note = (
        "커밋 기준 브랜치·`backlog/drafts/`와 실시간 미커밋 파일 수를 표시합니다."
        if include_dirty
        else (
            "커밋 기준 `backlog/drafts/`와 브랜치를 자동 수집합니다 "
            "*(타 세션 미커밋 변경은 `garden report`에서만 진단 표시)*."
        )
    )
    lines = [
        f"> **자동 수집 상태 (`{_esc_cell(snapshot.generated_at)}`)** — {mode_note}",
        "",
    ]
    if catalog.workspace_status != "live":
        lines.append("*(오프라인/격리 환경 — `~/githubs` 미접근으로 상태 생략)*")
        return "\n".join(lines)
    if not catalog.handoff_states:
        lines.append("*(비-`antigravity` 담당 저장소 없음)*")
        return "\n".join(lines)

    if include_dirty:
        lines.append("| 담당 | 저장소 | 현재 브랜치 | 미커밋 변경 | 커밋된 `backlog/drafts/` |")
        lines.append("| :---: | :--- | :--- | :---: | :--- |")
        for st in catalog.handoff_states:
            dirty_str = "clean" if st.dirty_files == 0 else f"**`{st.dirty_files}건`**"
            lines.append(
                f"| `{_esc_cell(st.owner)}` | `{_esc_cell(st.rel_path)}` | "
                f"`{_esc_cell(st.branch)}` | {dirty_str} | {_format_draft_list(st.drafts)} |"
            )
    else:
        lines.append("| 담당 | 저장소 | 현재 브랜치 | 커밋된 `backlog/drafts/` |")
        lines.append("| :---: | :--- | :--- | :--- |")
        for st in catalog.handoff_states:
            lines.append(
                f"| `{_esc_cell(st.owner)}` | `{_esc_cell(st.rel_path)}` | "
                f"`{_esc_cell(st.branch)}` | {_format_draft_list(st.drafts)} |"
            )
    return "\n".join(lines)


def render_todo_index(catalog: GardenCatalog) -> str:
    """Render deterministic AUTO:TODO_INDEX summary table for todo/README.md."""
    if not catalog.todo_items:
        return "*(등록된 할 일 카드 없음)*"
    open_cnt = sum(1 for t in catalog.todo_items if t.status.lower() != "done")
    done_cnt = len(catalog.todo_items) - open_cnt
    lines = [
        (
            f"> 총 **`{len(catalog.todo_items)}건`** "
            f"(진행 대기 `open {open_cnt}건` · 완료 `{done_cnt}건`)"
        ),
        "",
        "| ID | 상태 | 우선순위 | 담당 | 대상 저장소 | 제목 |",
        "| :---: | :---: | :---: | :---: | :--- | :--- |",
    ]
    for item in catalog.todo_items:
        filename = item.rel_path.split("/", 1)[-1]
        repo_cell = f"`{_esc_cell(item.target_repo)}`" if item.target_repo else "—"
        lines.append(
            f"| [`{_esc_cell(item.item_id)}`](./{filename}) | `{_esc_cell(item.status)}` | "
            f"`{_esc_cell(item.priority)}` | `{_esc_cell(item.owner)}` | {repo_cell} | "
            f"{_esc_cell(item.title)} |"
        )
    return "\n".join(lines)


def build_managed_blocks(
    catalog: GardenCatalog,
    snapshot: WorkspaceSnapshot,
    *,
    cli_commands_md: str | None = None,
) -> dict[str, str]:
    """Compute all deterministic AUTO block payloads keyed by block ID."""
    blocks = {
        "README_LIVE_SNAPSHOT": render_readme_live_snapshot(catalog, snapshot),
        "README_MAPS_TABLE": render_readme_maps_table(catalog),
        "README_GARDEN_INVENTORY": render_readme_garden_inventory(catalog),
        "METRICS_SNAPSHOT": render_metrics_snapshot_block(snapshot),
        "HANDOFF_LIVE_STATUS": render_handoff_live_status(catalog, snapshot, include_dirty=False),
        "TODO_INDEX": render_todo_index(catalog),
    }
    if cli_commands_md is not None:
        blocks["CLI_COMMANDS_REFERENCE"] = cli_commands_md
    return blocks


def render_unified_report(catalog: GardenCatalog, snapshot: WorkspaceSnapshot) -> str:
    """Render a standalone combined Markdown report across metrics and catalog."""
    sections = [
        "# `github-gardenning` 통합 결정론적 관측 리포트",
        "",
        render_readme_live_snapshot(catalog, snapshot),
        "",
        "---",
        "",
        render_metrics_markdown(snapshot, base_heading="##").rstrip("\n"),
        "",
        "---",
        "",
        "## 비-`antigravity` 담당 저장소 현황 (`CLAUDE_HANDOFF` · 실시간 미커밋 포함)",
        "",
        render_handoff_live_status(catalog, snapshot, include_dirty=True),
    ]
    return "\n".join(sections) + "\n"
