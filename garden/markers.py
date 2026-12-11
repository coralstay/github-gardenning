# ---
# title: garden-markers
# description: HTML 주석 마커(AUTO:BEGIN/END) 기반 멱등 문서 패처 및 결정론적 마크다운 블록 렌더러
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-11'
# updated_date: '2026-12-11'
# ---
# [왜] 수기 서술(ADR·해석·트레이드오프)을 훼손하지 않으면서 사실 기반 표·인덱스·지표만 100% 결정론적으로 치환해야 한다.
# [동작] 입력: 마크다운 원본 + GardenCatalog + WorkspaceSnapshot → 처리: 마커 문법 무결성 검사 후 AUTO 블록만 치환(마커 외부 바이트 보존) → 출력: 갱신된 마크다운 문자열.
# [확인] tests/test_garden.py 멱등성(2회 실행 diff 0)·비정상 마커 차단·렌더러 테스트로 확인.
# [한계] 마커 바깥 수기 본문에 직접 하드코딩된 숫자는 자동 교정하지 않으므로 수기 문단은 마커 표나 SSOT를 참조해야 한다.
"""Pure marker-bounded patcher and deterministic Markdown block renderers."""

from __future__ import annotations

import re
from typing import Dict, List, Mapping, Set, Tuple

from garden.catalog import GardenCatalog
from metrics.models import WorkspaceSnapshot
from metrics.renderer import render_markdown as render_metrics_markdown

BEGIN_RE = re.compile(r"^\s*<!--\s*AUTO:BEGIN\s+([A-Z0-9_:-]+)\s*-->\s*$")
END_RE = re.compile(r"^\s*<!--\s*AUTO:END\s+([A-Z0-9_:-]+)\s*-->\s*$")

LIVING_DOC_ROLES: Dict[str, str] = {
    "README.md": "운영 헌장 · 통합 인덱스 · 자동 동기화 게이트 안내",
    "PROJECT_LIMITS_AND_IDEAS.md": "30개 저장소 통합 할 일 · 아키텍처 분기점 · 3×3 매트릭스 · 실측 Record (SSOT)",
    "GITHUB_PROFILE_README.md": "`github.com/coralstay` 프로필 대문 미러 원고",
    "CLAUDE_HANDOFF.md": "`owner: claude` / `claude-other` 저장소 인계서 및 실시간 상태 표",
    "WORKSPACE_TREE_MAP.md": "`maps/00~06` 단일 통합 지도 (시점 고정 스냅샷 합본)",
}


class MarkerError(ValueError):
    """Raised when AUTO:BEGIN / AUTO:END markers are malformed, nested, or duplicated."""


def find_marker_ids(text: str) -> Tuple[str, ...]:
    """Validate marker structure in a markdown document and return ordered marker block IDs."""
    found: List[str] = []
    seen: Set[str] = set()
    active_id: str = ""

    for lineno, line in enumerate(text.splitlines(), start=1):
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


def patch_markers(text: str, blocks: Mapping[str, str]) -> Tuple[str, Tuple[str, ...]]:
    """Replace contents inside matching AUTO:BEGIN/END markers while preserving everything outside."""
    find_marker_ids(text)
    trailing_newline = text.endswith("\n")
    lines = text.splitlines()

    out: List[str] = []
    patched: List[str] = []
    skipping = False

    for line in lines:
        m_begin = BEGIN_RE.match(line)
        m_end = END_RE.match(line)

        if m_begin:
            block_id = m_begin.group(1)
            out.append(line)
            if block_id in blocks:
                body = blocks[block_id].rstrip("\n")
                if body:
                    out.extend(body.splitlines())
                patched.append(block_id)
                skipping = True
            else:
                skipping = False
            continue

        if m_end:
            skipping = False
            out.append(line)
            continue

        if not skipping:
            out.append(line)

    result = "\n".join(out)
    if trailing_newline or result:
        result += "\n"
    return result, tuple(patched)


def _fmt_pct(value: object) -> str:
    if isinstance(value, (int, float)):
        return f"{value:.2f}%"
    return "측정 불가"


def render_readme_live_snapshot(catalog: GardenCatalog, snapshot: WorkspaceSnapshot) -> str:
    """Render AUTO:README_LIVE_SNAPSHOT block combining metrics + central-docs + workspace SSOT."""
    lines: List[str] = []
    lines.append(
        f"> **자동 집계 스냅샷 (`{snapshot.generated_at}`)** — "
        "`python3 -m garden sync` · 검증 `python3 -m garden check`"
    )
    lines.append("")
    lines.append("| 관측 입력원 | 상태 | 핵심 실측 요약 |")
    lines.append("| :--- | :---: | :--- |")

    # Workspace SSOT (repos.tsv & bin/)
    if catalog.workspace_status == "live":
        owners_str = " · ".join(f"`{k}` {v}" for k, v in catalog.owner_counts)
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

    # Pillar A (git log)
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

    # Pillar B (hooks)
    h = snapshot.hook_metrics
    lines.append(
        f"| **기둥 B · Claude 훅 (`~/.claude/hooks-logs`)** | `{h.status}` | "
        f"도구 실패율 `E_tool={_fmt_pct(h.tool_failure_rate_pct)}` · "
        f"계획 위반 `V_plan={_fmt_pct(h.unplanned_edit_rate_pct)}` · "
        f"초안 승격 `P_draft={_fmt_pct(h.draft_promotion_rate_pct)}` · "
        f"물리 차단 `B_hook={_fmt_pct(h.hook_block_rate_pct)}` |"
    )

    # Pillar C (eBPF)
    e = snapshot.ebpf_metrics
    lines.append(
        f"| **기둥 C · eBPF 런타임 (`krayctl`)** | `{e.status}` | "
        f"`R_net={_fmt_pct(e.net_drop_retransmit_rate_pct)}` · "
        f"`R_tail={_fmt_pct(e.tail_latency_exceed_rate_pct)}` · "
        f"`R_verdict={_fmt_pct(e.verdict_fault_rate_pct)}` (`traced={e.traced_requests:,}`) |"
    )

    # Central-docs MANIFEST.json
    c = snapshot.central_docs
    if c is None or c.status == "unavailable":
        lines.append(
            "| **중앙 아카이브 (`~/central-docs/MANIFEST.json`)** | `unavailable` | "
            "`MANIFEST.json` 미접근 — 오프라인/격리 환경 |"
        )
    else:
        leak_note = (
            f" *(주의: `.opensource` 혼입 `{c.opensource_leak_files:,}건`, 감사 경고 `{len(c.audit_warnings)}건`)*"
            if (c.opensource_leak_files > 0 or c.audit_warnings)
            else ""
        )
        lines.append(
            f"| **중앙 아카이브 (`~/central-docs/MANIFEST.json`)** | `{c.status}` | "
            f"수집 `{c.total_files:,}건` (순수 `{c.clean_files:,}` · `.md {c.md_files:,}`) · "
            f"프롬프트 **`{c.extracted_prompt_count:,}건`** · L4 궤적 `{c.trajectory_session_count:,}세션` · "
            f"민감정보 정화 `{c.redaction_total:,}건`{leak_note} |"
        )

    return "\n".join(lines)


def render_readme_maps_table(catalog: GardenCatalog) -> str:
    """Render AUTO:README_MAPS_TABLE block with exact disk line counts of maps/00..06."""
    lines: List[str] = []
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
            f"| **{idx:02d}** | [`{m.rel_path}`](./{m.rel_path}) | `{m.snapshot_date}` | {m.title} | {m.line_count:,} |"
        )
    return "\n".join(lines)


def render_readme_garden_inventory(catalog: GardenCatalog) -> str:
    """Render AUTO:README_GARDEN_INVENTORY listing all living docs, code packages, and dated notes."""
    lines: List[str] = []
    lines.append("### 상시 갱신 정본 · 프로그래머블 패키지 · 보조 자산")
    lines.append("")
    lines.append("| 구분 | 경로 | 역할 / 현황 |")
    lines.append("| :--- | :--- | :--- |")
    for name, _ in catalog.root_living_docs:
        role = LIVING_DOC_ROLES.get(name, "문서")
        lines.append(f"| 상시 정본 | [`{name}`](./{name}) | {role} |")
    for pkg, py_cnt in catalog.code_packages:
        lines.append(f"| Python 패키지 | [`{pkg}`](./{pkg}) | Python 표준 라이브러리 모듈 `{py_cnt}개` |")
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
            f"| `{note.date}` | [`{note.rel_path}`](./{note.rel_path}) | {note.title} | {note.line_count:,} |"
        )
    return "\n".join(lines)


def render_metrics_snapshot_block(snapshot: WorkspaceSnapshot) -> str:
    """Render AUTO:METRICS_SNAPSHOT block for PROJECT_LIMITS_AND_IDEAS.md §0.4."""
    return render_metrics_markdown(snapshot).rstrip("\n")


def render_handoff_live_status(catalog: GardenCatalog, snapshot: WorkspaceSnapshot) -> str:
    """Render AUTO:HANDOFF_LIVE_STATUS block for CLAUDE_HANDOFF.md."""
    lines: List[str] = []
    lines.append(
        f"> **실시간 읽기 전용 상태 (`{snapshot.generated_at}`)** — "
        "`repos.tsv`에서 `owner != antigravity` 저장소의 브랜치·워킹트리·`backlog/drafts/`를 자동 수집합니다."
    )
    lines.append("")
    if catalog.workspace_status != "live":
        lines.append("*(오프라인/격리 환경 — `~/githubs` 미접근으로 실시간 상태 생략)*")
        return "\n".join(lines)

    if not catalog.handoff_states:
        lines.append("*(비-`antigravity` 담당 저장소 없음)*")
        return "\n".join(lines)

    lines.append("| 담당 | 저장소 | 현재 브랜치 | 미커밋 변경 | 대기 `backlog/drafts/` |")
    lines.append("| :---: | :--- | :--- | :---: | :--- |")
    for st in catalog.handoff_states:
        dirty_str = "clean" if st.dirty_files == 0 else f"**`{st.dirty_files}건`**"
        if st.draft_count == 0:
            draft_str = "없음"
        else:
            preview = ", ".join(f"`{d}`" for d in st.drafts[:6])
            more = f" 외 {st.draft_count - 6}건" if st.draft_count > 6 else ""
            draft_str = f"`{st.draft_count}건` ({preview}{more})"
        lines.append(f"| `{st.owner}` | `{st.rel_path}` | `{st.branch}` | {dirty_str} | {draft_str} |")
    return "\n".join(lines)


def build_managed_blocks(catalog: GardenCatalog, snapshot: WorkspaceSnapshot) -> Dict[str, str]:
    """Compute all deterministic AUTO block payloads keyed by block ID."""
    return {
        "README_LIVE_SNAPSHOT": render_readme_live_snapshot(catalog, snapshot),
        "README_MAPS_TABLE": render_readme_maps_table(catalog),
        "README_GARDEN_INVENTORY": render_readme_garden_inventory(catalog),
        "METRICS_SNAPSHOT": render_metrics_snapshot_block(snapshot),
        "HANDOFF_LIVE_STATUS": render_handoff_live_status(catalog, snapshot),
    }


def render_unified_report(catalog: GardenCatalog, snapshot: WorkspaceSnapshot) -> str:
    """Render a standalone combined Markdown report across metrics, central-docs, and workspace catalog."""
    sections = [
        "# `github-gardenning` 통합 결정론적 관측 리포트",
        "",
        render_readme_live_snapshot(catalog, snapshot),
        "",
        "---",
        "",
        render_metrics_snapshot_block(snapshot),
        "",
        "---",
        "",
        "## 비-`antigravity` 담당 저장소 실시간 상태 (`CLAUDE_HANDOFF`)",
        "",
        render_handoff_live_status(catalog, snapshot),
    ]
    return "\n".join(sections) + "\n"
