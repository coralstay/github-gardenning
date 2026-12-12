# ---
# title: garden-catalog-scanner
# description: 워크스페이스 SSOT(repos.tsv·tools.tsv·bin/) 및 로컬 garden 자산 스캐너
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] 로컬 마크다운·배지·코드 패키지·TSV 파일 시스템 스캔 책임을 git 조회 및 순수 모델에서
#   분리하고 모든 *.bak 격리 파일 열람을 원천 차단한다.
# [동작] 입력: garden_dir·workspace_dir·sibling_dirs·as_of → 처리: repos.tsv·tools.tsv·bin/ 및
#   maps/·날짜 노트·todo/·runbooks/·badges/ 스캔 후 git_meta 결합 → 출력: GardenCatalog.
# [확인] tests/test_garden.py·test_properties.py·test_regression.py로 확인.
# [한계] ~/githubs 접근 불가 시 workspace_status='unavailable'로 폴백해 로컬 자산만 수집한다.
"""Filesystem asset scanner and orchestrator for collecting GardenCatalog snapshots."""

from __future__ import annotations

import collections
import datetime
import pathlib
from collections.abc import Sequence

from garden.catalog.git_meta import collect_handoff_states
from garden.catalog.models import (
    _ROOT_LIVING_NAMES,
    DATED_NOTE_RE,
    DEFAULT_GIT_TIMEOUT,
    SNAPSHOT_DATE_RE,
    GardenCatalog,
    MapFileInfo,
    NoteFileInfo,
    RepoOwnership,
    RunbookInfo,
    TodoItemInfo,
    parse_frontmatter_and_heading,
    parse_repos_tsv_text,
    parse_tools_tsv_text,
)


def _has_bak_segment(path: pathlib.Path) -> bool:
    """Return True if any path component ends with .bak (case-insensitive)."""
    return any(part.lower().endswith(".bak") for part in path.parts)


def _safe_is_file(path: pathlib.Path) -> bool:
    try:
        return path.is_file()
    except OSError:
        return False


def _safe_is_dir(path: pathlib.Path) -> bool:
    try:
        return path.is_dir()
    except OSError:
        return False


def _parse_todo_card(path: pathlib.Path) -> TodoItemInfo:
    """Parse lightweight YAML frontmatter + heading from a todo/*.md card."""
    text = path.read_text(encoding="utf-8", errors="ignore")
    meta, heading = parse_frontmatter_and_heading(text)
    return TodoItemInfo(
        rel_path=f"todo/{path.name}",
        item_id=meta.get("id") or path.stem.split("-", 1)[0].upper(),
        title=meta.get("title") or heading or path.stem,
        status=meta.get("status") or "open",
        priority=meta.get("priority") or "medium",
        owner=meta.get("owner") or "antigravity",
        target_repo=meta.get("target_repo") or "",
    )


def _parse_runbook(path: pathlib.Path) -> RunbookInfo:
    """Parse lightweight YAML frontmatter + heading from a runbooks/*.md document."""
    text = path.read_text(encoding="utf-8", errors="ignore")
    meta, heading = parse_frontmatter_and_heading(text)
    return RunbookInfo(
        rel_path=f"runbooks/{path.name}",
        title=meta.get("title") or heading or path.stem,
        status=meta.get("status") or "active",
        owner=meta.get("owner") or "antigravity",
    )


def _extract_heading_and_date(path: pathlib.Path) -> tuple[str, str, int]:
    """Read markdown first heading, snapshot date metadata, and line count."""
    text = path.read_text(encoding="utf-8", errors="ignore")
    lines = text.splitlines()
    title = path.stem
    snap_date = "N/A"
    for line in lines[:20]:
        stripped = line.strip()
        if stripped.startswith("# ") and title == path.stem:
            title = stripped[2:].strip()
        match = SNAPSHOT_DATE_RE.search(stripped)
        if match and snap_date == "N/A":
            snap_date = match.group(1)
    return title, snap_date, len(lines)


def _parse_repos_tsv(workspace_dir: pathlib.Path) -> tuple[RepoOwnership, ...]:
    tsv_path = workspace_dir / "dev-tools" / "dev-toolchain" / "workspace" / "repos.tsv"
    if not _safe_is_file(tsv_path):
        return ()
    return parse_repos_tsv_text(tsv_path.read_text(encoding="utf-8"))


def _parse_tools_tsv(workspace_dir: pathlib.Path) -> tuple[int, int]:
    tsv_path = workspace_dir / "dev-tools" / "dev-toolchain" / "workspace" / "tools.tsv"
    if not _safe_is_file(tsv_path):
        return 0, 0
    return parse_tools_tsv_text(tsv_path.read_text(encoding="utf-8"))


def _scan_map_files(garden_dir: pathlib.Path) -> tuple[MapFileInfo, ...]:
    maps_dir = garden_dir / "maps"
    if not maps_dir.is_dir():
        return ()
    items: list[MapFileInfo] = []
    for p in sorted(maps_dir.iterdir(), key=lambda x: x.name):
        if p.is_file() and p.suffix.lower() == ".md" and not _has_bak_segment(p):
            title, snap_date, lcnt = _extract_heading_and_date(p)
            items.append(
                MapFileInfo(
                    rel_path=f"maps/{p.name}",
                    title=title,
                    snapshot_date=snap_date,
                    line_count=lcnt,
                )
            )
    return tuple(items)


def _scan_dated_notes(garden_dir: pathlib.Path) -> tuple[NoteFileInfo, ...]:
    items: list[NoteFileInfo] = []
    for p in sorted(garden_dir.iterdir(), key=lambda x: x.name):
        if not p.is_file() or _has_bak_segment(p):
            continue
        match = DATED_NOTE_RE.match(p.name)
        if match:
            title, _, lcnt = _extract_heading_and_date(p)
            items.append(
                NoteFileInfo(rel_path=p.name, date=match.group(1), title=title, line_count=lcnt)
            )
    return tuple(items)


def _scan_root_living_docs(garden_dir: pathlib.Path) -> tuple[tuple[str, int], ...]:
    docs: list[tuple[str, int]] = []
    for name in _ROOT_LIVING_NAMES:
        fp = garden_dir / name
        if fp.is_file():
            line_cnt = len(fp.read_text(encoding="utf-8", errors="ignore").splitlines())
            docs.append((name, line_cnt))
    return tuple(docs)


def _scan_badge_files(garden_dir: pathlib.Path) -> tuple[str, ...]:
    badges_dir = garden_dir / "badges"
    if not badges_dir.is_dir():
        return ()
    return tuple(
        f"badges/{p.name}"
        for p in sorted(badges_dir.iterdir(), key=lambda x: x.name)
        if p.is_file() and p.suffix.lower() == ".svg" and not _has_bak_segment(p)
    )


def _scan_code_packages(garden_dir: pathlib.Path) -> tuple[tuple[str, int], ...]:
    pkg_counts: list[tuple[str, int]] = []
    for pkg_name in ("metrics", "garden", "stack", "scripts", "tests"):
        pdir = garden_dir / pkg_name
        if pdir.is_dir():
            py_cnt = sum(
                1
                for f in pdir.rglob("*.py")
                if "__pycache__" not in f.parts and not _has_bak_segment(f)
            )
            if py_cnt > 0:
                pkg_counts.append((f"{pkg_name}/", py_cnt))
    return tuple(pkg_counts)


def _scan_todo_items(garden_dir: pathlib.Path) -> tuple[TodoItemInfo, ...]:
    todo_dir = garden_dir / "todo"
    if not _safe_is_dir(todo_dir):
        return ()
    return tuple(
        _parse_todo_card(p)
        for p in sorted(todo_dir.iterdir(), key=lambda x: x.name)
        if (
            p.is_file()
            and p.suffix.lower() == ".md"
            and p.name.lower() != "readme.md"
            and not _has_bak_segment(p)
        )
    )


def _scan_runbooks(garden_dir: pathlib.Path) -> tuple[RunbookInfo, ...]:
    runbooks_dir = garden_dir / "runbooks"
    if not _safe_is_dir(runbooks_dir):
        return ()
    return tuple(
        _parse_runbook(p)
        for p in sorted(runbooks_dir.iterdir(), key=lambda x: x.name)
        if p.is_file() and p.suffix.lower() == ".md" and not _has_bak_segment(p)
    )


def _count_bin_symlinks(workspace_dir: pathlib.Path) -> int:
    bin_dir = workspace_dir / "bin"
    if not _safe_is_dir(bin_dir):
        return 0
    return sum(
        1 for p in bin_dir.iterdir() if p.is_symlink() and not p.name.lower().endswith(".bak")
    )


def _count_total_repos(
    workspace_dir: pathlib.Path,
    workspace_repos: tuple[RepoOwnership, ...],
    sibling_dirs: Sequence[tuple[str, pathlib.Path]],
) -> int:
    if not workspace_repos:
        return 0
    seen_paths = {(workspace_dir / r.rel_path).resolve() for r in workspace_repos}
    sibling_cnt = sum(
        1 for _, p in sibling_dirs if _safe_is_dir(p) and p.resolve() not in seen_paths
    )
    return len(workspace_repos) + sibling_cnt


def collect_garden_catalog(
    garden_dir: pathlib.Path,
    workspace_dir: pathlib.Path,
    sibling_dirs: Sequence[tuple[str, pathlib.Path]] = (),
    as_of: datetime.datetime | None = None,
    timeout: float = DEFAULT_GIT_TIMEOUT,
) -> GardenCatalog:
    """Collect workspace SSOT metadata and local github-gardenning catalog."""
    workspace_repos = _parse_repos_tsv(workspace_dir)
    workspace_live = bool(workspace_repos)
    owner_counter: collections.Counter[str] = collections.Counter(r.owner for r in workspace_repos)
    owner_counts = tuple(sorted(owner_counter.items(), key=lambda kv: (-kv[1], kv[0])))
    tools_repo_count, tools_external_count = _parse_tools_tsv(workspace_dir)
    handoff_states = (
        collect_handoff_states(workspace_dir, workspace_repos, as_of=as_of, timeout=timeout)
        if workspace_live
        else ()
    )
    return GardenCatalog(
        workspace_status="live" if workspace_live else "unavailable",
        repos_total=_count_total_repos(workspace_dir, workspace_repos, sibling_dirs),
        workspace_repos=workspace_repos,
        owner_counts=owner_counts,
        bin_symlink_count=_count_bin_symlinks(workspace_dir),
        tools_repo_count=tools_repo_count,
        tools_external_count=tools_external_count,
        handoff_states=handoff_states,
        maps=_scan_map_files(garden_dir),
        dated_notes=_scan_dated_notes(garden_dir),
        root_living_docs=_scan_root_living_docs(garden_dir),
        badge_files=_scan_badge_files(garden_dir),
        code_packages=_scan_code_packages(garden_dir),
        has_ref_index=(garden_dir / "ref" / "README.md").is_file(),
        has_prompt_methods=(garden_dir / "prompt-methods" / "README.md").is_file(),
        has_trace_dashboard=(garden_dir / "trace_dashboard.html").is_file(),
        todo_items=_scan_todo_items(garden_dir),
        runbooks=_scan_runbooks(garden_dir),
    )
