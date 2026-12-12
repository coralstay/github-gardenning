# ---
# title: garden-pages
# description: snapshots/baseline.json·배지·trace_dashboard.html 정적 GitHub Pages 생성기(G2-a)
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] GitHub Pages 정적 CD(G2-a)를 커밋 생성 없이 오프라인 스냅샷만으로 결정론적 빌드해
#   3×3 매트릭스·3대 지표·배지·트레이스 대시보드를 안전(CSP·심볼릭 링크·XSS 차단)하게 발행한다.
# [동작] 입력: garden_dir·GardenCatalog·WorkspaceSnapshot·출력 디렉터리 → 처리: 엄격 CSP 기반
#   index.html 원자 생성 + XSS/XXE·심볼릭 링크 검증된 badges/*.svg·trace_dashboard.html 복사 →
#   출력: 생성 파일 목록.
# [확인] tests/test_garden.py 정적 사이트 빌드·심볼릭 링크/XSS 차단·/Users/ 미노출 테스트로 확인.
# [한계] 외부 CDN·JS 프레임워크 없는 순수 정적 HTML이며 실시간 API는 제공하지 않는다.
"""Deterministic static GitHub Pages site builder for github-gardenning (G2-a)."""

from __future__ import annotations

import html
import os
import pathlib
import re
import shutil
import tempfile
from xml.etree import ElementTree

from garden.catalog.models import GardenCatalog
from metrics.models import MatrixAssignment, WorkspaceSnapshot

_MATRIX_ROWS: tuple[tuple[str, tuple[str, str, str]], ...] = (
    ("전역 횡단", ("①", "②", "③")),
    ("구간 횡단", ("④", "⑤", "⑥")),
    ("단일 종단", ("⑦", "⑧", "⑨")),
)

_CELL_TITLES: dict[str, str] = {
    "①": "헌법 · 토대",
    "②": "전역 진화",
    "③": "전역 위험 경보",
    "④": "확정 계약",
    "⑤": "분기점 대기실",
    "⑥": "결합 마찰 경보",
    "⑦": "성숙 · 보관",
    "⑧": "저장소 마일스톤",
    "⑨": "일상 애자일 실행",
}

_SAFE_BADGE_REL_RE = re.compile(r"^badges/[A-Za-z0-9._-]+\.svg$")
_UNSAFE_SVG_RE = re.compile(
    r"(?:<!DOCTYPE|<!ENTITY|<\s*script\b|\bon[a-z]+\s*=|javascript\s*:|/Users/[A-Za-z0-9._-]+)",
    re.IGNORECASE,
)

_PAGES_CSS = """    :root { color-scheme: light dark; --bg: #0d1117; --card: #161b22;
      --fg: #e6edf3; --muted: #8b949e; --border: #30363d; --accent: #58a6ff;
      --warn: #d29922; --alert: #f85149; }
    @media (prefers-color-scheme: light) {
      :root { --bg: #ffffff; --card: #f6f8fa; --fg: #1f2328; --muted: #656d76;
        --border: #d0d7de; --accent: #0969da; --warn: #9a6700; --alert: #cf222e; }
    }
    * { box-sizing: border-box; }
    body { margin: 0; font: 14px/1.6 -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      background: var(--bg); color: var(--fg); }
    main { max-width: 1120px; margin: 0 auto; padding: 28px 20px 60px; }
    header { display: flex; flex-wrap: wrap; justify-content: space-between;
      align-items: flex-start; gap: 16px; border-bottom: 1px solid var(--border);
      padding-bottom: 16px; margin-bottom: 24px; }
    h1 { margin: 0 0 6px; font-size: 24px; }
    h2 { margin: 28px 0 12px; font-size: 18px; }
    .meta { color: var(--muted); font-size: 13px; }
    .badges { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 10px; }
    .btn { display: inline-block; padding: 8px 14px; border-radius: 6px;
      border: 1px solid var(--border); background: var(--card); color: var(--accent);
      text-decoration: none; font-weight: 600; }
    .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(230px, 1fr));
      gap: 12px; }
    .card { background: var(--card); border: 1px solid var(--border); border-radius: 8px;
      padding: 14px 16px; }
    .card h3 { margin: 0 0 6px; font-size: 13px; color: var(--muted);
      text-transform: uppercase; }
    .card .val { font-size: 20px; font-weight: 700; margin-bottom: 4px; }
    table { width: 100%; border-collapse: collapse; background: var(--card);
      border: 1px solid var(--border); }
    th, td { border: 1px solid var(--border); padding: 10px; vertical-align: top;
      text-align: left; }
    th { font-size: 13px; color: var(--muted); }
    .cell.warn { border-color: var(--warn); }
    .cell-head { display: flex; justify-content: space-between; gap: 8px; margin-bottom: 8px;
      font-size: 13px; }
    .count { color: var(--muted); }
    .chips { display: flex; flex-wrap: wrap; gap: 5px; }
    .chip { font-size: 12px; padding: 2px 7px; border-radius: 999px;
      border: 1px solid var(--border); }
    .chip.alert { border-color: var(--alert); color: var(--alert); font-weight: 600; }
    .muted { color: var(--muted); }
    footer { margin-top: 40px; padding-top: 14px; border-top: 1px solid var(--border);
      color: var(--muted); font-size: 12px; }"""

_CSP_HEADER = "default-src 'none'; style-src 'unsafe-inline'; img-src 'self'"


def _esc(val: object) -> str:
    return html.escape(str(val), quote=True)


def _fmt_pct(val: float | None, decimals: int = 2) -> str:
    if val is None:
        return "N/A"
    return f"{val:.{decimals}f}%"


def _ensure_safe_local_file(path: pathlib.Path, root: pathlib.Path) -> None:
    """Reject symlinks and paths escaping garden_dir before copying into public Pages _site/."""
    if path.is_symlink():
        raise ValueError(f"refusing to copy symlink into public Pages site: {path.name}")
    resolved_root = root.resolve()
    resolved_path = path.resolve()
    try:
        resolved_path.relative_to(resolved_root)
    except ValueError as exc:
        raise ValueError(f"refusing to copy path outside garden_dir: {path}") from exc


def validate_svg_safe(svg_path: pathlib.Path) -> None:
    """Reject SVG badges with XXE DOCTYPE/ENTITY, <script>, on*=, javascript:, or /Users/."""
    text = svg_path.read_text(encoding="utf-8", errors="ignore")
    if _UNSAFE_SVG_RE.search(text):
        raise ValueError(f"unsafe SVG content rejected for Pages publication: {svg_path.name}")
    try:
        ElementTree.fromstring(text)
    except ElementTree.ParseError as exc:
        raise ValueError(f"invalid XML in SVG badge {svg_path.name}: {exc}") from exc


def _atomic_write_utf8(path: pathlib.Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(prefix=".pages-", suffix=".tmp", dir=str(path.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(content)
        os.replace(tmp_name, path)
    except BaseException:
        if os.path.exists(tmp_name):
            os.unlink(tmp_name)
        raise


def _render_matrix_rows_html(assignments: tuple[MatrixAssignment, ...]) -> str:
    by_cell: dict[str, list[MatrixAssignment]] = {cid: [] for cid in _CELL_TITLES}
    for assign in assignments:
        by_cell.setdefault(assign.cell_id, []).append(assign)

    rows: list[str] = []
    for scope_label, cell_ids in _MATRIX_ROWS:
        tds: list[str] = [f"<th>{_esc(scope_label)}</th>"]
        for cid in cell_ids:
            items = sorted(by_cell.get(cid, []), key=lambda a: a.repo_name)
            cls = "cell warn" if (cid in ("③", "⑥") and items) else "cell"
            chips = "".join(
                f'<span class="chip {"alert" if a.quality_status == "rework_alert" else ""}">'
                f"{_esc(a.repo_name)}</span>"
                for a in items
            ) or '<span class="muted">—</span>'
            tds.append(
                f'<td class="{cls}">'
                f'<div class="cell-head"><strong>{_esc(cid)} {_esc(_CELL_TITLES[cid])}</strong>'
                f'<span class="count">{len(items)}</span></div>'
                f'<div class="chips">{chips}</div></td>'
            )
        rows.append("<tr>" + "".join(tds) + "</tr>")
    return "".join(rows)


def _render_catalog_tables_html(catalog: GardenCatalog) -> tuple[str, str]:
    todo_rows = "".join(
        f"<tr><td><code>{_esc(t.item_id)}</code></td><td><code>{_esc(t.status)}</code></td>"
        f"<td><code>{_esc(t.priority)}</code></td><td>{_esc(t.title)}</td></tr>"
        for t in catalog.todo_items
    ) or '<tr><td colspan="4" class="muted">등록된 항목 없음</td></tr>'
    runbook_rows = "".join(
        f"<tr><td><code>{_esc(rb.rel_path)}</code></td><td><code>{_esc(rb.status)}</code></td>"
        f"<td><code>{_esc(rb.owner)}</code></td><td>{_esc(rb.title)}</td></tr>"
        for rb in catalog.runbooks
    ) or '<tr><td colspan="4" class="muted">등록된 런북 없음</td></tr>'
    return todo_rows, runbook_rows


def _render_pillar_cards_html(snapshot: WorkspaceSnapshot) -> str:
    tot_long = sum(m.commits_long for m in snapshot.repo_metrics)
    tot_work = sum(m.work_long for m in snapshot.repo_metrics)
    tot_fix = sum(m.fix_long for m in snapshot.repo_metrics)
    qfix_pct = (100.0 * tot_fix / tot_work) if tot_work > 0 else 0.0
    warns = sum(1 for a in snapshot.assignments if a.is_warning)
    h, e, c = snapshot.hook_metrics, snapshot.ebpf_metrics, snapshot.central_docs
    cd_summary = (
        f"{c.clean_files:,} docs · {c.extracted_prompt_count:,} prompts · "
        f"{c.trajectory_session_count:,} sessions"
        if (c is not None and c.status in ("live", "warn"))
        else "unavailable"
    )
    v_plan = _fmt_pct(h.unplanned_edit_rate_pct)
    p_draft = _fmt_pct(h.draft_promotion_rate_pct)
    b_hook = _fmt_pct(h.hook_block_rate_pct)
    r_net = _fmt_pct(e.net_drop_retransmit_rate_pct, 3)
    r_tail = _fmt_pct(e.tail_latency_exceed_rate_pct, 3)
    return (
        '    <section class="grid">\n'
        '      <div class="card">\n'
        f"        <h3>Pillar A · git log ({int(snapshot.long_window_days)}d)</h3>\n"
        f'        <div class="val">{tot_work:,} work / {tot_long:,} total</div>\n'
        f'        <div class="meta">Global Q_fix={qfix_pct:.1f}% · '
        f"3×3 warnings={warns}</div>\n"
        "      </div>\n"
        '      <div class="card">\n'
        f"        <h3>Pillar B · Claude Hooks ({_esc(h.status)})</h3>\n"
        f'        <div class="val">E_tool={_fmt_pct(h.tool_failure_rate_pct)}</div>\n'
        f'        <div class="meta">V_plan={v_plan} · P_draft={p_draft} · '
        f"B_hook={b_hook}</div>\n"
        "      </div>\n"
        '      <div class="card">\n'
        f"        <h3>Pillar C · eBPF Runtime ({_esc(e.status)})</h3>\n"
        f'        <div class="val">traced={int(e.traced_requests):,}</div>\n'
        f'        <div class="meta">R_net={r_net} · R_tail={r_tail}</div>\n'
        "      </div>\n"
        '      <div class="card">\n'
        "        <h3>Central Archive (MANIFEST)</h3>\n"
        f'        <div class="val">{_esc(c.status if c else "unavailable")}</div>\n'
        f'        <div class="meta">{_esc(cd_summary)}</div>\n'
        "      </div>\n"
        "    </section>"
    )


def _render_body_sections_html(
    catalog: GardenCatalog,
    snapshot: WorkspaceSnapshot,
) -> str:
    matrix_html = _render_matrix_rows_html(snapshot.assignments)
    todo_rows, runbook_rows = _render_catalog_tables_html(catalog)
    sw = int(snapshot.short_window_days)
    return (
        f"    <h2>3×3 Operating Matrix (Scope × Work Frequency W{sw})</h2>\n"
        "    <table>\n"
        "      <thead>\n"
        "        <tr>\n"
        "          <th>Scope \\ Frequency</th>\n"
        f"          <th>Slow (0–2 / {sw}d)</th>\n"
        f"          <th>Medium (3–10 / {sw}d)</th>\n"
        f"          <th>Fast (11+ / {sw}d)</th>\n"
        "        </tr>\n"
        "      </thead>\n"
        f"      <tbody>\n        {matrix_html}\n      </tbody>\n"
        "    </table>\n\n"
        "    <h2>Gardening Todo Queue</h2>\n"
        "    <table>\n"
        "      <thead><tr><th>ID</th><th>Status</th><th>Priority</th>"
        "<th>Title</th></tr></thead>\n"
        f"      <tbody>{todo_rows}</tbody>\n"
        "    </table>\n\n"
        "    <h2>Operational Runbooks</h2>\n"
        "    <table>\n"
        "      <thead><tr><th>Path</th><th>Status</th><th>Owner</th>"
        "<th>Title</th></tr></thead>\n"
        f"      <tbody>{runbook_rows}</tbody>\n"
        "    </table>"
    )


def _render_header_html(
    catalog: GardenCatalog,
    snap_at: str,
    has_trace_dashboard: bool,
) -> str:
    safe_badges = [rel for rel in catalog.badge_files if _SAFE_BADGE_REL_RE.match(rel)]
    badge_imgs = "".join(
        f'<img src="{_esc(rel)}" alt="{_esc(rel)}" height="20">' for rel in safe_badges
    )
    trace_cta = (
        '<a class="btn" href="./trace_dashboard.html">'
        "eBPF 7-Layer Trace Dashboard &rarr;</a>"
        if has_trace_dashboard
        else ""
    )
    return (
        "    <header>\n"
        "      <div>\n"
        "        <h1>coralstay · github-gardenning Observatory</h1>\n"
        f'        <div class="meta">Deterministic Snapshot: <code>{snap_at}</code> ·\n'
        f"          Repos: <strong>{int(catalog.repos_total)}</strong> · "
        f"CLI: <strong>{int(catalog.bin_symlink_count)}</strong></div>\n"
        f'        <div class="badges">{badge_imgs}</div>\n'
        "      </div>\n"
        f"      <div>{trace_cta}</div>\n"
        "    </header>"
    )


def render_pages_index_html(
    catalog: GardenCatalog,
    snapshot: WorkspaceSnapshot,
    *,
    has_trace_dashboard: bool = False,
) -> str:
    """Render deterministic standalone HTML5 dashboard for GitHub Pages with strict CSP."""
    snap_at = _esc(snapshot.generated_at)
    header_html = _render_header_html(catalog, snap_at, has_trace_dashboard)
    cards_html = _render_pillar_cards_html(snapshot)
    sections_html = _render_body_sections_html(catalog, snapshot)
    return (
        "<!DOCTYPE html>\n"
        '<html lang="ko">\n'
        "<head>\n"
        '  <meta charset="utf-8">\n'
        '  <meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f'  <meta http-equiv="Content-Security-Policy" content="{_CSP_HEADER}">\n'
        f'  <meta name="garden-snapshot-at" content="{snap_at}">\n'
        "  <title>coralstay · github-gardenning Observatory</title>\n"
        f"  <style>\n{_PAGES_CSS}\n  </style>\n"
        "</head>\n"
        "<body>\n"
        "  <main>\n"
        f"{header_html}\n\n"
        f"{cards_html}\n\n"
        f"{sections_html}\n\n"
        "    <footer>\n"
        "      Built deterministically by <code>garden build-site</code> from "
        "<code>snapshots/baseline.json</code> (zero external CDN, zero local host paths).\n"
        "    </footer>\n"
        "  </main>\n"
        "</body>\n"
        "</html>\n"
    )


def _collect_safe_badge_sources(garden_dir: pathlib.Path) -> list[pathlib.Path]:
    badges_dir = garden_dir / "badges"
    if not badges_dir.is_dir():
        return []
    sources: list[pathlib.Path] = []
    for p in sorted(badges_dir.iterdir(), key=lambda x: x.name):
        low = p.name.lower()
        if ".bak" in low or p.suffix.lower() != ".svg":
            continue
        if p.is_file() or p.is_symlink():
            _ensure_safe_local_file(p, garden_dir)
            validate_svg_safe(p)
            sources.append(p)
    return sources


def build_static_site(
    garden_dir: pathlib.Path,
    catalog: GardenCatalog,
    snapshot: WorkspaceSnapshot,
    out_dir: pathlib.Path,
    *,
    dry_run: bool = False,
) -> tuple[str, ...]:
    """Build static GitHub Pages artifacts into out_dir (rejecting symlinks & unsafe SVGs)."""
    trace_src = garden_dir / "trace_dashboard.html"
    has_trace = trace_src.is_file() or trace_src.is_symlink()
    if has_trace:
        _ensure_safe_local_file(trace_src, garden_dir)
    badge_sources = _collect_safe_badge_sources(garden_dir)
    planned = ["index.html", ".nojekyll", *(f"badges/{p.name}" for p in badge_sources)]
    if has_trace:
        planned.append("trace_dashboard.html")
    if dry_run:
        return tuple(planned)

    out_dir.mkdir(parents=True, exist_ok=True)
    html_text = render_pages_index_html(catalog, snapshot, has_trace_dashboard=has_trace)
    _atomic_write_utf8(out_dir / "index.html", html_text)
    _atomic_write_utf8(out_dir / ".nojekyll", "")
    if badge_sources:
        out_badges = out_dir / "badges"
        out_badges.mkdir(parents=True, exist_ok=True)
        for src in badge_sources:
            shutil.copy2(src, out_badges / src.name, follow_symlinks=False)
    if has_trace:
        shutil.copy2(trace_src, out_dir / "trace_dashboard.html", follow_symlinks=False)
    return tuple(planned)
