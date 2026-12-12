# ---
# title: garden-catalog
# description: workspace SSOT·핸드오프 커밋 상태·로컬 github-gardenning 자산 카탈로그 수집기
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-11'
# updated_date: '2026-12-12'
# ---
# [왜] 저장소·CLI 수·핸드오프·로컬 인덱스를 수기 작성하면 드리프트가 나며 미커밋 의존 시 check가 흔들린다.
# [동작] 입력: garden·~/githubs·선택적 as_of → 처리: repos.tsv·tools.tsv·bin/·커밋 기준 drafts·todo·로컬
#   자산 수집(*.bak 제외) 및 비-sync 최신 커밋 기준 시각 산출 → 출력: GardenCatalog 불변 모델.
# [확인] tests/test_garden.py·test_regression.py 임시 워크스페이스·31연속 sync·TZ 불변 테스트로 확인.
# [한계] ~/githubs 접근 불가 환경에서는 workspace_status='unavailable'로 두고 로컬 자산만 수집한다.
"""Read-only collector for workspace SSOT tables, handoff repo states, and local garden assets."""

from __future__ import annotations

import collections
import datetime
import json
import pathlib
import re
import subprocess
from collections.abc import Sequence
from dataclasses import asdict, dataclass
from typing import Any

from metrics.collectors.git_collector import is_sync_commit

DATED_NOTE_RE = re.compile(r"^(\d{4}-\d{2}-\d{2})-(.+)\.md$")
SNAPSHOT_DATE_RE = re.compile(r"작성(?:일|/갱신일)?\*\*:\s*`(\d{4}-\d{2}-\d{2})`")


@dataclass(frozen=True)
class RepoOwnership:
    """One repository row parsed from dev-toolchain/workspace/repos.tsv."""

    rel_path: str
    name: str
    remote_url: str
    owner: str


@dataclass(frozen=True)
class HandoffRepoState:
    """Read-only git and draft state for a non-antigravity owned repository."""

    name: str
    rel_path: str
    owner: str
    branch: str
    dirty_files: int
    draft_count: int
    drafts: tuple[str, ...]


@dataclass(frozen=True)
class MapFileInfo:
    """Metadata for one domain map under maps/."""

    rel_path: str
    title: str
    snapshot_date: str
    line_count: int


@dataclass(frozen=True)
class NoteFileInfo:
    """Metadata for one root dated markdown note."""

    rel_path: str
    date: str
    title: str
    line_count: int


@dataclass(frozen=True)
class TodoItemInfo:
    """Metadata for one lightweight gardening todo card under todo/*.md."""

    rel_path: str
    item_id: str
    title: str
    status: str
    priority: str
    owner: str
    target_repo: str


@dataclass(frozen=True)
class RunbookInfo:
    """Metadata for one operational runbook under runbooks/*.md."""

    rel_path: str
    title: str
    status: str
    owner: str


@dataclass(frozen=True)
class GardenCatalog:
    """Complete deterministic catalog of workspace metadata and local github-gardenning assets."""

    workspace_status: str  # "live" | "unavailable"
    repos_total: int
    workspace_repos: tuple[RepoOwnership, ...]
    owner_counts: tuple[tuple[str, int], ...]
    bin_symlink_count: int
    tools_repo_count: int
    tools_external_count: int
    handoff_states: tuple[HandoffRepoState, ...]
    maps: tuple[MapFileInfo, ...]
    dated_notes: tuple[NoteFileInfo, ...]
    root_living_docs: tuple[tuple[str, int], ...]
    badge_files: tuple[str, ...]
    code_packages: tuple[tuple[str, int], ...]
    has_ref_index: bool
    has_prompt_methods: bool
    has_trace_dashboard: bool
    todo_items: tuple[TodoItemInfo, ...] = ()
    runbooks: tuple[RunbookInfo, ...] = ()

    def to_dict(self) -> dict[str, Any]:
        """Serialize catalog to plain JSON-compatible dictionary."""
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GardenCatalog:
        """Reconstruct immutable GardenCatalog from JSON dictionary."""
        if not isinstance(data, dict):
            raise TypeError("GardenCatalog JSON must be an object")
        return cls(
            workspace_status=str(data["workspace_status"]),
            repos_total=int(data["repos_total"]),
            workspace_repos=tuple(
                RepoOwnership(
                    rel_path=str(r["rel_path"]),
                    name=str(r["name"]),
                    remote_url=str(r["remote_url"]),
                    owner=str(r["owner"]),
                )
                for r in data.get("workspace_repos", ())
            ),
            owner_counts=tuple((str(k), int(v)) for k, v in data.get("owner_counts", ())),
            bin_symlink_count=int(data["bin_symlink_count"]),
            tools_repo_count=int(data["tools_repo_count"]),
            tools_external_count=int(data["tools_external_count"]),
            handoff_states=tuple(
                HandoffRepoState(
                    name=str(h["name"]),
                    rel_path=str(h["rel_path"]),
                    owner=str(h["owner"]),
                    branch=str(h["branch"]),
                    dirty_files=int(h["dirty_files"]),
                    draft_count=int(h["draft_count"]),
                    drafts=tuple(str(d) for d in h.get("drafts", ())),
                )
                for h in data.get("handoff_states", ())
            ),
            maps=tuple(
                MapFileInfo(
                    rel_path=str(m["rel_path"]),
                    title=str(m["title"]),
                    snapshot_date=str(m["snapshot_date"]),
                    line_count=int(m["line_count"]),
                )
                for m in data.get("maps", ())
            ),
            dated_notes=tuple(
                NoteFileInfo(
                    rel_path=str(n["rel_path"]),
                    date=str(n["date"]),
                    title=str(n["title"]),
                    line_count=int(n["line_count"]),
                )
                for n in data.get("dated_notes", ())
            ),
            root_living_docs=tuple((str(k), int(v)) for k, v in data.get("root_living_docs", ())),
            badge_files=tuple(str(b) for b in data.get("badge_files", ())),
            code_packages=tuple((str(k), int(v)) for k, v in data.get("code_packages", ())),
            has_ref_index=bool(data["has_ref_index"]),
            has_prompt_methods=bool(data["has_prompt_methods"]),
            has_trace_dashboard=bool(data["has_trace_dashboard"]),
            todo_items=tuple(
                TodoItemInfo(
                    rel_path=str(t["rel_path"]),
                    item_id=str(t["item_id"]),
                    title=str(t["title"]),
                    status=str(t["status"]),
                    priority=str(t["priority"]),
                    owner=str(t["owner"]),
                    target_repo=str(t.get("target_repo", "")),
                )
                for t in data.get("todo_items", ())
            ),
            runbooks=tuple(
                RunbookInfo(
                    rel_path=str(rb["rel_path"]),
                    title=str(rb["title"]),
                    status=str(rb["status"]),
                    owner=str(rb["owner"]),
                )
                for rb in data.get("runbooks", ())
            ),
        )


def _has_bak_segment(path: pathlib.Path) -> bool:
    """Return True if any path component ends with .bak (case-insensitive)."""
    return any(part.lower().endswith(".bak") for part in path.parts)


DEFAULT_GIT_TIMEOUT = 30.0


def _git_stdout(
    repo_path: pathlib.Path,
    args: Sequence[str],
    timeout: float = DEFAULT_GIT_TIMEOUT,
) -> str | None:
    """Run read-only git command with timeout and return stdout text or None on failure."""
    try:
        proc = subprocess.run(
            ["git", "-C", str(repo_path), *args],
            stdin=subprocess.DEVNULL,
            text=True,
            capture_output=True,
            timeout=timeout,
            check=False,
        )
    except subprocess.TimeoutExpired as exc:
        raise TimeoutError(f"git command timed out after {timeout:g}s in {repo_path}") from exc
    if proc.returncode != 0:
        return None
    return proc.stdout


def _parse_todo_card(path: pathlib.Path) -> TodoItemInfo:
    """Parse lightweight YAML frontmatter + heading from a todo/*.md card."""
    text = path.read_text(encoding="utf-8", errors="ignore")
    lines = text.splitlines()
    meta: dict[str, str] = {}
    if lines and lines[0].strip() == "---":
        for line in lines[1:40]:
            if line.strip() == "---":
                break
            if ":" in line:
                k, _, v = line.partition(":")
                meta[k.strip().lower()] = v.strip().strip("'\"")
    heading = ""
    for line in lines:
        s = line.strip()
        if s.startswith("# "):
            heading = s[2:].strip()
            break
    item_id = meta.get("id") or path.stem.split("-", 1)[0].upper()
    title = meta.get("title") or heading or path.stem
    status = meta.get("status") or "open"
    priority = meta.get("priority") or "medium"
    owner = meta.get("owner") or "antigravity"
    target_repo = meta.get("target_repo") or ""
    return TodoItemInfo(
        rel_path=f"todo/{path.name}",
        item_id=item_id,
        title=title,
        status=status,
        priority=priority,
        owner=owner,
        target_repo=target_repo,
    )


def _parse_runbook(path: pathlib.Path) -> RunbookInfo:
    """Parse lightweight YAML frontmatter + heading from a runbooks/*.md document."""
    text = path.read_text(encoding="utf-8", errors="ignore")
    lines = text.splitlines()
    meta: dict[str, str] = {}
    if lines and lines[0].strip() == "---":
        for line in lines[1:40]:
            if line.strip() == "---":
                break
            if ":" in line:
                k, _, v = line.partition(":")
                meta[k.strip().lower()] = v.strip().strip("'\"")
    heading = ""
    for line in lines:
        s = line.strip()
        if s.startswith("# "):
            heading = s[2:].strip()
            break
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


def _safe_exists(path: pathlib.Path) -> bool:
    try:
        return path.exists()
    except OSError:
        return False


def _parse_repos_tsv(workspace_dir: pathlib.Path) -> tuple[RepoOwnership, ...]:
    """Parse dev-toolchain/workspace/repos.tsv deterministically."""
    tsv_path = workspace_dir / "dev-tools" / "dev-toolchain" / "workspace" / "repos.tsv"
    if not _safe_is_file(tsv_path):
        return ()
    rows: list[RepoOwnership] = []
    for raw_line in tsv_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split("\t")
        rel = parts[0].strip()
        remote = parts[1].strip() if len(parts) > 1 else ""
        owner = parts[2].strip() if len(parts) > 2 else "unknown"
        name = "coralstay" if rel == ".github-profile" else pathlib.PurePosixPath(rel).name
        rows.append(RepoOwnership(rel_path=rel, name=name, remote_url=remote, owner=owner))
    rows.sort(key=lambda r: r.rel_path)
    return tuple(rows)


def _parse_tools_tsv(workspace_dir: pathlib.Path) -> tuple[int, int]:
    """Count repository-owned CLI entries vs external tool entries in tools.tsv."""
    tsv_path = workspace_dir / "dev-tools" / "dev-toolchain" / "workspace" / "tools.tsv"
    if not _safe_is_file(tsv_path):
        return 0, 0
    repo_cnt = 0
    ext_cnt = 0
    for raw_line in tsv_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split("\t")
        if len(parts) < 2:
            continue
        provider = parts[1].strip()
        if provider == "prereq":
            continue
        if provider == "repo":
            repo_cnt += 1
        else:
            ext_cnt += 1
    return repo_cnt, ext_cnt


def _draft_sort_key(label: str) -> tuple[tuple[int, int | str], ...]:
    """General alphanumeric natural sort key (DRAFT-1, DRAFT-2, DRAFT-10, AO-DRAFT-2, DRAFT-1A)."""
    tokens = re.split(r"(\d+)", label)
    return tuple((0, int(tok)) if tok.isdigit() else (1, tok) for tok in tokens if tok)


def _list_committed_drafts(
    repo_path: pathlib.Path,
    as_of: datetime.datetime | None,
    timeout: float = DEFAULT_GIT_TIMEOUT,
) -> list[str]:
    """List backlog/drafts/*.md deterministically from committed git tree at <= as_of (or HEAD)."""
    if (repo_path / ".git").exists():
        rev = "HEAD"
        if as_of is not None:
            rev_out = _git_stdout(
                repo_path,
                ["rev-list", "-n", "1", f"--before={as_of.isoformat()}", "HEAD"],
                timeout=timeout,
            )
            if rev_out is not None and rev_out.strip():
                rev = rev_out.strip()
            else:
                return []
        tree_out = _git_stdout(repo_path, ["ls-tree", "--name-only", rev, "backlog/drafts/"], timeout=timeout)
        if tree_out is not None:
            drafts: list[str] = []
            for entry in tree_out.splitlines():
                p = pathlib.PurePosixPath(entry.strip())
                if not entry.strip() or p.suffix.lower() != ".md" or p.name.lower().endswith(".bak"):
                    continue
                if p.name.lower() == "readme.md":
                    continue
                drafts.append(p.stem.split(" - ", 1)[0].strip().upper())
            drafts.sort(key=_draft_sort_key)
            return drafts

    # Fallback for non-git fixture directories without commits
    drafts_dir = repo_path / "backlog" / "drafts"
    drafts = []
    if drafts_dir.is_dir():
        for fp in drafts_dir.iterdir():
            if fp.is_file() and fp.suffix.lower() == ".md" and not _has_bak_segment(fp):
                if fp.name.lower() == "readme.md":
                    continue
                drafts.append(fp.stem.split(" - ", 1)[0].strip().upper())
        drafts.sort(key=_draft_sort_key)
    return drafts


def _collect_handoff_states(
    workspace_dir: pathlib.Path,
    repos: Sequence[RepoOwnership],
    as_of: datetime.datetime | None = None,
    timeout: float = DEFAULT_GIT_TIMEOUT,
) -> tuple[HandoffRepoState, ...]:
    """Collect read-only branch, live dirty count, and committed drafts for non-antigravity repos."""
    states: list[HandoffRepoState] = []
    for repo in repos:
        if repo.owner == "antigravity":
            continue
        repo_path = workspace_dir / repo.rel_path
        if not repo_path.is_dir():
            continue
        branch_out = _git_stdout(repo_path, ["rev-parse", "--abbrev-ref", "HEAD"], timeout=timeout)
        branch = branch_out.strip() if branch_out else "N/A"
        status_out = _git_stdout(repo_path, ["status", "--porcelain"], timeout=timeout)
        dirty = len([ln for ln in status_out.splitlines() if ln.strip()]) if status_out else 0
        drafts = _list_committed_drafts(repo_path, as_of=as_of, timeout=timeout)

        states.append(
            HandoffRepoState(
                name=repo.name,
                rel_path=repo.rel_path,
                owner=repo.owner,
                branch=branch,
                dirty_files=dirty,
                draft_count=len(drafts),
                drafts=tuple(drafts),
            )
        )
    states.sort(key=lambda s: (s.owner, s.rel_path))
    return tuple(states)


def resolve_deterministic_as_of(
    workspace_dir: pathlib.Path,
    sibling_dirs: Sequence[tuple[str, pathlib.Path]],
    central_docs_dir: pathlib.Path | None,
    timeout: float = DEFAULT_GIT_TIMEOUT,
) -> datetime.datetime:
    """Derive a timezone-independent event timestamp from non-sync git commits and MANIFEST.json.

    Scans git log without an arbitrary commit-count cap so >30 consecutive `docs(sync):` commits
    still resolve to the latest non-sync commit rather than falling back to wall-clock time.
    """
    candidates: list[datetime.datetime] = []

    repos = _parse_repos_tsv(workspace_dir)
    repo_paths: list[pathlib.Path] = [workspace_dir / r.rel_path for r in repos]
    repo_paths.extend(path for _, path in sibling_dirs if _safe_is_dir(path))

    for rp in repo_paths:
        if not _safe_exists(rp / ".git"):
            continue
        out = _git_stdout(rp, ["log", "--format=%cI\t%s"], timeout=timeout)
        if not out:
            continue
        for row in out.splitlines():
            iso_part, _, subject = row.partition("\t")
            if not iso_part.strip() or is_sync_commit(subject):
                continue
            iso = iso_part.strip()
            if iso.endswith(("Z", "z")):
                iso = iso[:-1] + "+00:00"
            try:
                parsed = datetime.datetime.fromisoformat(iso)
                if parsed.tzinfo is None:
                    parsed = parsed.replace(tzinfo=datetime.timezone.utc)
                candidates.append(parsed)
                break
            except ValueError:
                continue

    if central_docs_dir is not None:
        manifest_path = (
            central_docs_dir / "MANIFEST.json" if _safe_is_dir(central_docs_dir) else central_docs_dir
        )
        if _safe_is_file(manifest_path):
            try:
                raw = json.loads(manifest_path.read_text(encoding="utf-8"))
                gen = raw.get("generated_at") if isinstance(raw, dict) else None
                if isinstance(gen, str) and gen.strip():
                    iso = gen.strip()
                    if iso.endswith(("Z", "z")):
                        iso = iso[:-1] + "+00:00"
                    parsed = datetime.datetime.fromisoformat(iso)
                    if parsed.tzinfo is None:
                        parsed = parsed.replace(tzinfo=datetime.timezone.utc)
                    candidates.append(parsed)
            except (OSError, json.JSONDecodeError, ValueError):
                pass

    if candidates:
        return max(candidates, key=lambda dt: (dt.astimezone(datetime.timezone.utc), dt.isoformat()))
    return datetime.datetime.now(datetime.timezone.utc)


_ROOT_LIVING_NAMES: tuple[str, ...] = (
    "README.md",
    "METRICS_DESIGN.md",
    "PROJECT_LIMITS_AND_IDEAS.md",
    "GITHUB_PROFILE_README.md",
    "CLAUDE_HANDOFF.md",
    "TECH_STACK_CATALOG.md",
    "WORKSPACE_TREE_MAP.md",
)


def _scan_map_files(garden_dir: pathlib.Path) -> tuple[MapFileInfo, ...]:
    maps_dir = garden_dir / "maps"
    if not maps_dir.is_dir():
        return ()
    items: list[MapFileInfo] = []
    for p in sorted(maps_dir.iterdir(), key=lambda x: x.name):
        if p.is_file() and p.suffix.lower() == ".md" and not _has_bak_segment(p):
            title, snap_date, lcnt = _extract_heading_and_date(p)
            items.append(MapFileInfo(rel_path=f"maps/{p.name}", title=title, snapshot_date=snap_date, line_count=lcnt))
    return tuple(items)


def _scan_dated_notes(garden_dir: pathlib.Path) -> tuple[NoteFileInfo, ...]:
    items: list[NoteFileInfo] = []
    for p in sorted(garden_dir.iterdir(), key=lambda x: x.name):
        if not p.is_file() or _has_bak_segment(p):
            continue
        match = DATED_NOTE_RE.match(p.name)
        if match:
            title, _, lcnt = _extract_heading_and_date(p)
            items.append(NoteFileInfo(rel_path=p.name, date=match.group(1), title=title, line_count=lcnt))
    return tuple(items)


def _scan_root_living_docs(garden_dir: pathlib.Path) -> tuple[tuple[str, int], ...]:
    docs: list[tuple[str, int]] = []
    for name in _ROOT_LIVING_NAMES:
        fp = garden_dir / name
        if fp.is_file():
            docs.append((name, len(fp.read_text(encoding="utf-8", errors="ignore").splitlines())))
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
            py_cnt = sum(1 for f in pdir.rglob("*.py") if "__pycache__" not in f.parts and not _has_bak_segment(f))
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
        if p.is_file() and p.suffix.lower() == ".md" and p.name.lower() != "readme.md" and not _has_bak_segment(p)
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


def collect_garden_catalog(
    garden_dir: pathlib.Path,
    workspace_dir: pathlib.Path,
    sibling_dirs: Sequence[tuple[str, pathlib.Path]] = (),
    as_of: datetime.datetime | None = None,
    timeout: float = DEFAULT_GIT_TIMEOUT,
) -> GardenCatalog:
    """Collect workspace SSOT metadata and local github-gardenning catalog (skipping all *.bak)."""
    workspace_repos = _parse_repos_tsv(workspace_dir)
    workspace_live = bool(workspace_repos)

    owner_counter: collections.Counter[str] = collections.Counter(r.owner for r in workspace_repos)
    owner_counts = tuple(sorted(owner_counter.items(), key=lambda kv: (-kv[1], kv[0])))

    seen_repo_paths = {(workspace_dir / r.rel_path).resolve() for r in workspace_repos}
    sibling_existing = sum(1 for _, p in sibling_dirs if _safe_is_dir(p) and p.resolve() not in seen_repo_paths)
    repos_total = (len(workspace_repos) + sibling_existing) if workspace_live else 0

    bin_dir = workspace_dir / "bin"
    bin_symlink_count = (
        sum(1 for p in bin_dir.iterdir() if p.is_symlink() and not p.name.lower().endswith(".bak"))
        if _safe_is_dir(bin_dir)
        else 0
    )
    tools_repo_count, tools_external_count = _parse_tools_tsv(workspace_dir)
    handoff_states = (
        _collect_handoff_states(workspace_dir, workspace_repos, as_of=as_of, timeout=timeout)
        if workspace_live
        else ()
    )

    return GardenCatalog(
        workspace_status="live" if workspace_live else "unavailable",
        repos_total=repos_total,
        workspace_repos=workspace_repos,
        owner_counts=owner_counts,
        bin_symlink_count=bin_symlink_count,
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
