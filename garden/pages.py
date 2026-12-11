# ---
# title: garden-pages
# description: snapshots/baseline.json·배지·trace_dashboard.html을 GitHub Pages 정적 사이트로 빌드하는 생성기(G2-a)
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] GitHub Pages 정적 CD(G2-a)를 커밋 생성 없이(SSH 서명 정책 무충돌) 오프라인 스냅샷만으로
#   결정론적 빌드해 3×3 매트릭스·3대 관측 지표·배지·트레이스 대시보드를 공개 발행한다.
# [동작] 입력: garden_dir·GardenCatalog·WorkspaceSnapshot·출력 디렉터리 → 처리: HTML 이스케이프 기반
#   index.html 생성 + badges/*.svg·trace_dashboard.html·.nojekyll 복사 → 출력: 생성 파일 목록.
# [확인] tests/test_garden.py 정적 사이트 빌드·HTML 이스케이프·/Users/ 미노출 테스트 및 pages.yml로 확인.
# [한계] 외부 CDN·JavaScript 프레임워크를 쓰지 않는 순수 정적 HTML이며, 실시간 서버 API는 제공하지 않는다.
"""Deterministic static GitHub Pages site builder for github-gardenning (G2-a)."""

from __future__ import annotations

import html
import pathlib
import shutil

from garden.catalog import GardenCatalog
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


def _esc(val: object) -> str:
    return html.escape(str(val), quote=True)


def _fmt_pct(val: float | None, decimals: int = 2) -> str:
    if val is None:
        return "N/A"
    return f"{val:.{decimals}f}%"


def render_pages_index_html(
    catalog: GardenCatalog,
    snapshot: WorkspaceSnapshot,
    *,
    has_trace_dashboard: bool = False,
) -> str:
    """Render deterministic standalone HTML5 dashboard for GitHub Pages."""
    by_cell: dict[str, list[MatrixAssignment]] = {cid: [] for cid in _CELL_TITLES}
    for assign in snapshot.assignments:
        by_cell.setdefault(assign.cell_id, []).append(assign)

    tot_long = sum(m.commits_long for m in snapshot.repo_metrics)
    tot_work = sum(m.work_long for m in snapshot.repo_metrics)
    tot_fix = sum(m.fix_long for m in snapshot.repo_metrics)
    qfix_pct = (100.0 * tot_fix / tot_work) if tot_work > 0 else 0.0
    warns = sum(1 for a in snapshot.assignments if a.is_warning)

    h = snapshot.hook_metrics
    e = snapshot.ebpf_metrics
    c = snapshot.central_docs

    badge_imgs = "".join(
        f'<img src="{_esc(rel)}" alt="{_esc(rel)}" height="20">'
        for rel in catalog.badge_files
    )

    matrix_rows_html: list[str] = []
    for scope_label, cell_ids in _MATRIX_ROWS:
        tds: list[str] = [f"<th>{_esc(scope_label)}</th>"]
        for cid in cell_ids:
            items = sorted(by_cell.get(cid, []), key=lambda a: a.repo_name)
            is_warn = cid in ("③", "⑥")
            cls = "cell warn" if (is_warn and items) else "cell"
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
        matrix_rows_html.append("<tr>" + "".join(tds) + "</tr>")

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

    trace_cta = (
        '<a class="btn" href="./trace_dashboard.html">eBPF 7-Layer Trace Dashboard &rarr;</a>'
        if has_trace_dashboard
        else ""
    )

    cd_summary = (
        f"{c.clean_files:,} docs · {c.extracted_prompt_count:,} prompts · {c.trajectory_session_count:,} sessions"
        if (c is not None and c.status == "live")
        else "unavailable"
    )

    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>coralstay · github-gardenning Observatory</title>
  <style>
    :root {{ color-scheme: light dark; --bg: #0d1117; --card: #161b22; --fg: #e6edf3; --muted: #8b949e;
      --border: #30363d; --accent: #58a6ff; --warn: #d29922; --alert: #f85149; }}
    @media (prefers-color-scheme: light) {{
      :root {{ --bg: #ffffff; --card: #f6f8fa; --fg: #1f2328; --muted: #656d76;
        --border: #d0d7de; --accent: #0969da; --warn: #9a6700; --alert: #cf222e; }}
    }}
    * {{ box-sizing: border-box; }}
    body {{ margin: 0; font: 14px/1.6 -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      background: var(--bg); color: var(--fg); }}
    main {{ max-width: 1120px; margin: 0 auto; padding: 28px 20px 60px; }}
    header {{ display: flex; flex-wrap: wrap; justify-content: space-between; align-items: flex-start;
      gap: 16px; border-bottom: 1px solid var(--border); padding-bottom: 16px; margin-bottom: 24px; }}
    h1 {{ margin: 0 0 6px; font-size: 24px; }}
    h2 {{ margin: 28px 0 12px; font-size: 18px; }}
    .meta {{ color: var(--muted); font-size: 13px; }}
    .badges {{ display: flex; flex-wrap: wrap; gap: 8px; margin-top: 10px; }}
    .btn {{ display: inline-block; padding: 8px 14px; border-radius: 6px; border: 1px solid var(--border);
      background: var(--card); color: var(--accent); text-decoration: none; font-weight: 600; }}
    .grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(230px, 1fr)); gap: 12px; }}
    .card {{ background: var(--card); border: 1px solid var(--border); border-radius: 8px; padding: 14px 16px; }}
    .card h3 {{ margin: 0 0 6px; font-size: 13px; color: var(--muted); text-transform: uppercase; }}
    .card .val {{ font-size: 20px; font-weight: 700; margin-bottom: 4px; }}
    table {{ width: 100%; border-collapse: collapse; background: var(--card); border: 1px solid var(--border); }}
    th, td {{ border: 1px solid var(--border); padding: 10px; vertical-align: top; text-align: left; }}
    th {{ font-size: 13px; color: var(--muted); }}
    .cell.warn {{ border-color: var(--warn); }}
    .cell-head {{ display: flex; justify-content: space-between; gap: 8px; margin-bottom: 8px; font-size: 13px; }}
    .count {{ color: var(--muted); }}
    .chips {{ display: flex; flex-wrap: wrap; gap: 5px; }}
    .chip {{ font-size: 12px; padding: 2px 7px; border-radius: 999px; border: 1px solid var(--border); }}
    .chip.alert {{ border-color: var(--alert); color: var(--alert); font-weight: 600; }}
    .muted {{ color: var(--muted); }}
    footer {{ margin-top: 40px; padding-top: 14px; border-top: 1px solid var(--border);
      color: var(--muted); font-size: 12px; }}
  </style>
</head>
<body>
  <main>
    <header>
      <div>
        <h1>coralstay · github-gardenning Observatory</h1>
        <div class="meta">Deterministic Snapshot: <code>{_esc(snapshot.generated_at)}</code> ·
          Repos: <strong>{catalog.repos_total}</strong> · CLI: <strong>{catalog.bin_symlink_count}</strong></div>
        <div class="badges">{badge_imgs}</div>
      </div>
      <div>{trace_cta}</div>
    </header>

    <section class="grid">
      <div class="card">
        <h3>Pillar A · git log ({snapshot.long_window_days}d)</h3>
        <div class="val">{tot_work:,} work / {tot_long:,} total</div>
        <div class="meta">Global Q_fix={qfix_pct:.1f}% · 3×3 warnings={warns}</div>
      </div>
      <div class="card">
        <h3>Pillar B · Claude Hooks ({_esc(h.status)})</h3>
        <div class="val">E_tool={_fmt_pct(h.tool_failure_rate_pct)}</div>
        <div class="meta">V_plan={_fmt_pct(h.unplanned_edit_rate_pct)} · P_draft={_fmt_pct(h.draft_promotion_rate_pct)} · B_hook={_fmt_pct(h.hook_block_rate_pct)}</div>
      </div>
      <div class="card">
        <h3>Pillar C · eBPF Runtime ({_esc(e.status)})</h3>
        <div class="val">traced={e.traced_requests:,}</div>
        <div class="meta">R_net={_fmt_pct(e.net_drop_retransmit_rate_pct, 3)} · R_tail={_fmt_pct(e.tail_latency_exceed_rate_pct, 3)}</div>
      </div>
      <div class="card">
        <h3>Central Archive (MANIFEST)</h3>
        <div class="val">{_esc(c.status if c else "unavailable")}</div>
        <div class="meta">{_esc(cd_summary)}</div>
      </div>
    </section>

    <h2>3×3 Operating Matrix (Scope × Work Frequency W{snapshot.short_window_days})</h2>
    <table>
      <thead>
        <tr>
          <th>Scope \\ Frequency</th>
          <th>Slow (0–2 / {snapshot.short_window_days}d)</th>
          <th>Medium (3–10 / {snapshot.short_window_days}d)</th>
          <th>Fast (11+ / {snapshot.short_window_days}d)</th>
        </tr>
      </thead>
      <tbody>
        {"".join(matrix_rows_html)}
      </tbody>
    </table>

    <h2>Gardening Todo Queue</h2>
    <table>
      <thead><tr><th>ID</th><th>Status</th><th>Priority</th><th>Title</th></tr></thead>
      <tbody>{todo_rows}</tbody>
    </table>

    <h2>Operational Runbooks</h2>
    <table>
      <thead><tr><th>Path</th><th>Status</th><th>Owner</th><th>Title</th></tr></thead>
      <tbody>{runbook_rows}</tbody>
    </table>

    <footer>
      Built deterministically by <code>garden build-site</code> from <code>snapshots/baseline.json</code> (zero external CDN, zero local host paths).
    </footer>
  </main>
</body>
</html>
"""


def build_static_site(
    garden_dir: pathlib.Path,
    catalog: GardenCatalog,
    snapshot: WorkspaceSnapshot,
    out_dir: pathlib.Path,
    *,
    dry_run: bool = False,
) -> tuple[str, ...]:
    """Build static GitHub Pages artifacts into out_dir and return relative output paths."""
    trace_src = garden_dir / "trace_dashboard.html"
    has_trace = trace_src.is_file()
    planned: list[str] = ["index.html", ".nojekyll"]

    badges_dir = garden_dir / "badges"
    badge_sources: list[pathlib.Path] = []
    if badges_dir.is_dir():
        for p in sorted(badges_dir.iterdir(), key=lambda x: x.name):
            if p.is_file() and p.suffix.lower() == ".svg" and not p.name.lower().endswith(".bak"):
                badge_sources.append(p)
                planned.append(f"badges/{p.name}")

    if has_trace:
        planned.append("trace_dashboard.html")

    if dry_run:
        return tuple(planned)

    out_dir.mkdir(parents=True, exist_ok=True)
    html_text = render_pages_index_html(catalog, snapshot, has_trace_dashboard=has_trace)
    (out_dir / "index.html").write_text(html_text, encoding="utf-8")
    (out_dir / ".nojekyll").write_text("", encoding="utf-8")

    if badge_sources:
        out_badges = out_dir / "badges"
        out_badges.mkdir(parents=True, exist_ok=True)
        for src in badge_sources:
            shutil.copy2(src, out_badges / src.name)

    if has_trace:
        shutil.copy2(trace_src, out_dir / "trace_dashboard.html")

    return tuple(planned)
