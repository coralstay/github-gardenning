# ---
# title: garden-markers
# description: CommonMark 코드펜스 인식 HTML 마커(AUTO:BEGIN/END) 멱등 문서 패처 및 결정론적 마크다운 블록 렌더러
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-11'
# updated_date: '2026-12-12'
# ---
# [왜] 수기 서술(ADR·해석·트레이드오프)과 코드 블록 예시·개행 형식을 훼손하지 않으면서 사실 기반 표·인덱스·지표만 100% 결정론적으로 치환해야 한다.
# [동작] 입력: 마크다운 원본 + GardenCatalog + WorkspaceSnapshot → 처리: CommonMark 코드펜스를 건너뛰며 마커 무결성 검사 후 AUTO 블록만 치환(마커 외부 바이트·개행 보존) → 출력: 갱신된 마크다운 문자열.
# [확인] tests/test_garden.py 및 tests/test_regression.py 펜스 내 가짜 마커·개행 보존·멱등성·테이블 이스케이프 테스트로 확인.
# [한계] 마커 바깥 수기 본문에 직접 하드코딩된 숫자는 자동 교정하지 않으므로 수기 문단은 마커 표나 SSOT를 참조해야 한다.
"""CommonMark-aware marker-bounded patcher and deterministic Markdown block renderers."""

from __future__ import annotations

import re
from collections.abc import Iterator, Mapping

from garden.catalog import GardenCatalog
from metrics.models import WorkspaceSnapshot
from metrics.renderer import render_markdown as render_metrics_markdown

BEGIN_RE = re.compile(r"^\s*<!--\s*AUTO:BEGIN\s+([A-Z0-9_:-]+)\s*-->\s*$")
END_RE = re.compile(r"^\s*<!--\s*AUTO:END\s+([A-Z0-9_:-]+)\s*-->\s*$")
_FENCE_OPEN_RE = re.compile(r"^[ \t>]*(`{3,}|~{3,})(.*)$")

LIVING_DOC_ROLES: dict[str, str] = {
    "README.md": "운영 헌장 · 통합 인덱스 · 지표 설계 실험실 안내 · 자동 동기화 게이트",
    "METRICS_DESIGN.md": "지표 설계 실험실 1장 설계서 — `3×3 + α`(코드 성숙도 등) · 코리코프 · DORA · SPACE 실험 및 미결 분기점",
    "PROJECT_LIMITS_AND_IDEAS.md": "30개 저장소 통합 할 일 · 아키텍처 분기점 · 3×3 매트릭스 · 실측 Record (SSOT)",
    "GITHUB_PROFILE_README.md": "`github.com/coralstay` 프로필 대문 미러 원고",
    "CLAUDE_HANDOFF.md": "`owner: claude` / `claude-other` 저장소 인계서 및 커밋 기준 상태 표",
    "TECH_STACK_CATALOG.md": "워크스페이스 · `github-gardenning` 런타임·라이브러리 통합 카탈로그 (`PURL` · CycloneDX · 선택 이유)",
    "WORKSPACE_TREE_MAP.md": "`maps/00~06` 단일 통합 지도 (시점 고정 스냅샷 합본)",
}


class MarkerError(ValueError):
    """Raised when AUTO:BEGIN / AUTO:END markers are malformed, nested, or duplicated."""


def _esc_cell(text: object) -> str:
    """Escape pipes and newlines so dynamic labels cannot break Markdown tables."""
    return str(text).replace("\r\n", " ").replace("\n", " ").replace("\r", " ").replace("|", "\\|").strip()


def iter_lines_with_fence_state(text: str) -> Iterator[tuple[int, str, str, bool]]:
    """Yield (lineno, line_no_eol, eol, in_fence) honoring CommonMark fences and blockquote prefixes."""
    in_fence = False
    fence_char = ""
    fence_len = 0

    for lineno, raw_line in enumerate(text.splitlines(keepends=True), start=1):
        if raw_line.endswith("\r\n"):
            body, eol = raw_line[:-2], "\r\n"
        elif raw_line.endswith("\n"):
            body, eol = raw_line[:-1], "\n"
        elif raw_line.endswith("\r"):
            body, eol = raw_line[:-1], "\r"
        else:
            body, eol = raw_line, ""

        m = _FENCE_OPEN_RE.match(body)
        if not in_fence:
            if m:
                marker, info = m.group(1), m.group(2)
                # CommonMark: backtick fence info string cannot contain backticks
                if not (marker[0] == "`" and "`" in info):
                    in_fence = True
                    fence_char = marker[0]
                    fence_len = len(marker)
                    yield lineno, body, eol, True
                    continue
            yield lineno, body, eol, False
        else:
            if m:
                marker, rest = m.group(1), m.group(2)
                if marker[0] == fence_char and len(marker) >= fence_len and not rest.strip():
                    in_fence = False
                    fence_char = ""
                    fence_len = 0
                    yield lineno, body, eol, True
                    continue
            yield lineno, body, eol, True


def find_marker_ids(text: str) -> tuple[str, ...]:
    """Validate marker structure outside fenced code blocks and return ordered marker block IDs."""
    found: list[str] = []
    seen: set[str] = set()
    active_id = ""

    for lineno, line, _, in_fence in iter_lines_with_fence_state(text):
        if in_fence:
            continue
        m_begin = BEGIN_RE.match(line)
        m_end = END_RE.match(line)
        if m_begin:
            block_id = m_begin.group(1)
            if active_id:
                raise MarkerError(
                    f"line {lineno}: nested AUTO:BEGIN {block_id} inside open {active_id}"
                )
            if block_id in seen:
                raise MarkerError(f"line {lineno}: duplicate AUTO:BEGIN {block_id}")
            active_id = block_id
            seen.add(block_id)
            found.append(block_id)
        elif m_end:
            block_id = m_end.group(1)
            if not active_id:
                raise MarkerError(f"line {lineno}: unexpected AUTO:END {block_id} without AUTO:BEGIN")
            if block_id != active_id:
                raise MarkerError(
                    f"line {lineno}: mismatched AUTO:END {block_id} (expected {active_id})"
                )
            active_id = ""

    if active_id:
        raise MarkerError(f"unclosed AUTO:BEGIN {active_id} at end of file")
    return tuple(found)


def patch_markers(text: str, blocks: Mapping[str, str]) -> tuple[str, tuple[str, ...]]:
    """Replace contents inside matching AUTO:BEGIN/END markers while preserving outer bytes & EOLs."""
    find_marker_ids(text)
    if not text:
        return text, ()

    out: list[str] = []
    patched: list[str] = []
    skipping = False
    default_eol = "\r\n" if "\r\n" in text else "\n"

    for _, line, eol, in_fence in iter_lines_with_fence_state(text):
        if not in_fence:
            m_begin = BEGIN_RE.match(line)
            m_end = END_RE.match(line)

            if m_begin:
                block_id = m_begin.group(1)
                line_eol = eol or default_eol
                out.append(line + line_eol)
                if block_id in blocks:
                    body = blocks[block_id].rstrip("\r\n")
                    if body:
                        for bline in body.splitlines():
                            out.append(bline + line_eol)
                    patched.append(block_id)
                    skipping = True
                else:
                    skipping = False
                continue

            if m_end:
                skipping = False
                out.append(line + eol)
                continue

        if not skipping:
            out.append(line + eol)

    return "".join(out), tuple(patched)


def _fmt_pct(value: object, decimals: int = 2) -> str:
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return f"{value:.{decimals}f}%"
    return "측정 불가"


def render_readme_live_snapshot(catalog: GardenCatalog, snapshot: WorkspaceSnapshot) -> str:
    """Render AUTO:README_LIVE_SNAPSHOT block combining metrics + central-docs + workspace SSOT."""
    lines: list[str] = []
    lines.append(
        f"> **자동 집계 스냅샷 (`{_esc_cell(snapshot.generated_at)}`)** — "
        "`python3 -m garden sync` · 검증 `python3 -m garden check --strict-upstream`"
    )
    lines.append("")
    lines.append("| 관측 입력원 | 상태 | 핵심 실측 요약 |")
    lines.append("| :--- | :---: | :--- |")

    if catalog.workspace_status == "live":
        owners_str = " · ".join(f"`{_esc_cell(k)}` {v}" for k, v in catalog.owner_counts)
        lines.append(
            f"| **워크스페이스 SSOT (`repos.tsv` · `bin/`)** | `live` | "
            f"총 **`{catalog.repos_total}개` 저장소** (`~/githubs` {len(catalog.workspace_repos)} + 형제 "
            f"{catalog.repos_total - len(catalog.workspace_repos)}; 담당: {owners_str}) · "
            f"`~/githubs/bin/` **`{catalog.bin_symlink_count}종`** (자체 `{catalog.tools_repo_count}` · 외부 `{catalog.tools_external_count}`) |"
        )
    else:
        lines.append(
            "| **워크스페이스 SSOT (`repos.tsv` · `bin/`)** | `unavailable` | "
            "오프라인/격리 환경 — `~/githubs` 미접근 상태 |"
        )

    tot_long = sum(m.commits_long for m in snapshot.repo_metrics)
    tot_work = sum(m.work_long for m in snapshot.repo_metrics)
    tot_proc = sum(m.process_long for m in snapshot.repo_metrics)
    tot_fix = sum(m.fix_long for m in snapshot.repo_metrics)
    proc_pct = (100.0 * tot_proc / tot_long) if tot_long > 0 else 0.0
    qfix_pct = (100.0 * tot_fix / tot_work) if tot_work > 0 else 0.0
    warns = sum(1 for a in snapshot.assignments if a.is_warning)
    rework_alerts = sum(1 for a in snapshot.assignments if a.quality_status == "rework_alert")
    pillar_a_status = "live" if snapshot.repo_metrics else "unavailable"
    lines.append(
        f"| **기둥 A · `git log` (`metrics`)** | `{pillar_a_status}` | "
        f"`{len(snapshot.repo_metrics)}개` 저장소 · `{snapshot.long_window_days}d` `{tot_long:,}건` "
        f"(실질 `{tot_work:,}` · 절차 `{proc_pct:.1f}%` · 전역 `Q_fix={qfix_pct:.1f}%`) · "
        f"`3×3` 경보 `{warns}건` · 재작업 주의 `{rework_alerts}건` |"
    )

    h = snapshot.hook_metrics
    lines.append(
        f"| **기둥 B · Claude 훅 (`~/.claude/hooks-logs`)** | `{_esc_cell(h.status)}` | "
        f"도구 실패율 `E_tool={_fmt_pct(h.tool_failure_rate_pct, 2)}` · "
        f"계획 위반 `V_plan={_fmt_pct(h.unplanned_edit_rate_pct, 2)}` · "
        f"초안 승격 `P_draft={_fmt_pct(h.draft_promotion_rate_pct, 2)}` · "
        f"물리 차단 `B_hook={_fmt_pct(h.hook_block_rate_pct, 2)}` |"
    )

    e = snapshot.ebpf_metrics
    lines.append(
        f"| **기둥 C · eBPF 런타임 (`krayctl`)** | `{_esc_cell(e.status)}` | "
        f"`R_net={_fmt_pct(e.net_drop_retransmit_rate_pct, 3)}` · "
        f"`R_tail={_fmt_pct(e.tail_latency_exceed_rate_pct, 3)}` · "
        f"`R_verdict={_fmt_pct(e.verdict_fault_rate_pct, 3)}` (`traced={e.traced_requests:,}`) |"
    )

    c = snapshot.central_docs
    if c is None or c.status == "unavailable":
        lines.append(
            "| **중앙 아카이브 (`~/central-docs/MANIFEST.json`)** | `unavailable` | "
            "`MANIFEST.json` 미접근 — 오프라인/격리 환경 |"
        )
    elif c.status == "corrupt":
        lines.append(
            "| **중앙 아카이브 (`~/central-docs/MANIFEST.json`)** | `corrupt` | "
            f"⚠️ MANIFEST.json 손상 감지 ({_esc_cell('; '.join(c.audit_warnings))}) |"
        )
    else:
        leak_note = (
            f" *(주의: `.opensource` 혼입 `{c.opensource_leak_files:,}건`, 감사 경고 `{len(c.audit_warnings)}건`)*"
            if (c.opensource_leak_files > 0 or c.audit_warnings)
            else ""
        )
        lines.append(
            f"| **중앙 아카이브 (`~/central-docs/MANIFEST.json`)** | `{_esc_cell(c.status)}` | "
            f"수집 `{c.total_files:,}건` (비-혼입 `{c.clean_files:,}` · `.md {c.md_files:,}`) · "
            f"프롬프트 **`{c.extracted_prompt_count:,}건`** · L4 궤적 `{c.trajectory_session_count:,}세션` · "
            f"민감정보 정화 `{c.redaction_total:,}건`{leak_note} |"
        )

    return "\n".join(lines)


def render_readme_maps_table(catalog: GardenCatalog) -> str:
    """Render AUTO:README_MAPS_TABLE block with exact disk line counts of maps/00..06."""
    lines: list[str] = []
    total_map_lines = sum(m.line_count for m in catalog.maps)
    tree_lines = dict(catalog.root_living_docs).get("WORKSPACE_TREE_MAP.md", 0)
    lines.append(
        f"> **시점 고정 스냅샷 아카이브** — 아래 7개 분할 맵(합계 `{total_map_lines:,}줄`)과 "
        f"통합본 [`WORKSPACE_TREE_MAP.md`](./WORKSPACE_TREE_MAP.md)(`{tree_lines:,}줄`)은 "
        "실측 기준일 스냅샷으로 보존되며, 현재 실시간 수치·지표는 상단 자동 스냅샷과 "
        "[`PROJECT_LIMITS_AND_IDEAS.md`](./PROJECT_LIMITS_AND_IDEAS.md)를 정본으로 삼습니다."
    )
    lines.append("")
    lines.append("| 번호 | 분할 맵 파일 | 스냅샷 기준일 | 제목 | 줄 수 |")
    lines.append("| :-: | :--- | :---: | :--- | --: |")
    for idx, m in enumerate(catalog.maps):
        lines.append(
            f"| **{idx:02d}** | [`{_esc_cell(m.rel_path)}`](./{m.rel_path}) | "
            f"`{_esc_cell(m.snapshot_date)}` | {_esc_cell(m.title)} | {m.line_count:,} |"
        )
    return "\n".join(lines)


def render_readme_garden_inventory(catalog: GardenCatalog) -> str:
    """Render AUTO:README_GARDEN_INVENTORY listing all living docs, code packages, and dated notes."""
    lines: list[str] = []
    lines.append("### 상시 갱신 정본 · 프로그래머블 패키지 · 보조 자산")
    lines.append("")
    lines.append("| 구분 | 경로 | 역할 / 현황 |")
    lines.append("| :--- | :--- | :--- |")
    for name, _ in catalog.root_living_docs:
        role = LIVING_DOC_ROLES.get(name, "문서")
        lines.append(f"| 상시 정본 | [`{name}`](./{name}) | {role} |")
    for pkg, py_cnt in catalog.code_packages:
        lines.append(f"| Python 패키지 | [`{pkg}`](./{pkg}) | Python 표준 라이브러리 모듈 `{py_cnt}개` |")
    if catalog.todo_items:
        open_cnt = sum(1 for t in catalog.todo_items if t.status.lower() != "done")
        lines.append(
            f"| 가드닝 할 일 큐 | [`todo/README.md`](./todo/README.md) | "
            f"총 `{len(catalog.todo_items)}건` (`open {open_cnt}건` · `requirements-engineering`/`Backlog.md` 분리 운영) |"
        )
    if catalog.runbooks:
        rb_links = " · ".join(f"[`{rb.rel_path.split('/')[-1]}`](./{rb.rel_path})" for rb in catalog.runbooks)
        lines.append(f"| 운영 런북 | [`runbooks/`](./runbooks/) | 총 `{len(catalog.runbooks)}건` ({rb_links}) |")
    if catalog.has_ref_index:
        lines.append(
            "| 학술 근거 색인 | [`ref/README.md`](./ref/README.md) | "
            "`3×3` 매트릭스 · DORA · 에이전트 하네스 근거 문헌 색인 *(PDF는 `.gitignore` 격리)* |"
        )
    if catalog.has_prompt_methods:
        lines.append(
            "| 프롬프트 인과 분석 | [`prompt-methods/README.md`](./prompt-methods/README.md) | "
            "6대 공학 기준군 프롬프트·코드 결정 매핑(`00`~`09`, `2026-11-30` 스냅샷) |"
        )
    if catalog.badge_files:
        badge_links = " · ".join(f"[`{b.split('/')[-1]}`](./{b})" for b in catalog.badge_files)
        lines.append(f"| 프로필 배지 | [`badges/`](./badges/) | SVG `{len(catalog.badge_files)}종` ({badge_links}) |")
    if catalog.has_trace_dashboard:
        lines.append(
            "| 시각화 산출물 | [`trace_dashboard.html`](./trace_dashboard.html) | "
            "`eBPF-WireToCode-Tracer` 7-Layer 인터랙티브 대시보드 |"
        )

    lines.append("")
    lines.append("### 날짜별 아키텍처 사유 · 회고 · ADR 노트 *(시점 고정 기록)*")
    lines.append("")
    lines.append("| 작성일 | 파일 | 제목 | 줄 수 |")
    lines.append("| :---: | :--- | :--- | --: |")
    for note in catalog.dated_notes:
        lines.append(
            f"| `{_esc_cell(note.date)}` | [`{_esc_cell(note.rel_path)}`](./{note.rel_path}) | "
            f"{_esc_cell(note.title)} | {note.line_count:,} |"
        )
    return "\n".join(lines)


def render_metrics_snapshot_block(snapshot: WorkspaceSnapshot) -> str:
    """Render AUTO:METRICS_SNAPSHOT block for PROJECT_LIMITS_AND_IDEAS.md §0.4 (H4/H5 under H3)."""
    return render_metrics_markdown(snapshot, base_heading="####").rstrip("\n")


def _format_draft_list(drafts: tuple[str, ...], max_items: int = 8) -> str:
    """Format draft IDs prioritizing newest drafts so active handoffs (e.g. DRAFT-9/15) stay visible."""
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
    """Render deterministic AUTO:HANDOFF_LIVE_STATUS block (committed state; dirty shown in report only)."""
    lines: list[str] = []
    mode_note = (
        "커밋 기준 브랜치·`backlog/drafts/`와 실시간 미커밋 파일 수를 표시합니다."
        if include_dirty
        else "커밋 기준 `backlog/drafts/`와 브랜치를 자동 수집합니다 *(타 세션 미커밋 변경은 `garden report`에서만 진단 표시)*."
    )
    lines.append(f"> **자동 수집 상태 (`{_esc_cell(snapshot.generated_at)}`)** — {mode_note}")
    lines.append("")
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
    lines = [
        f"> 총 **`{len(catalog.todo_items)}건`** (진행 대기 `open {open_cnt}건` · 완료 `{len(catalog.todo_items) - open_cnt}건`)",
        "",
        "| ID | 상태 | 우선순위 | 담당 | 대상 저장소 | 제목 |",
        "| :---: | :---: | :---: | :---: | :--- | :--- |",
    ]
    for item in catalog.todo_items:
        filename = item.rel_path.split("/", 1)[-1]
        repo_cell = f"`{_esc_cell(item.target_repo)}`" if item.target_repo else "—"
        lines.append(
            f"| [`{_esc_cell(item.item_id)}`](./{filename}) | `{_esc_cell(item.status)}` | "
            f"`{_esc_cell(item.priority)}` | `{_esc_cell(item.owner)}` | {repo_cell} | {_esc_cell(item.title)} |"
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
    """Render a standalone combined Markdown report across metrics, central-docs, and workspace catalog."""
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
