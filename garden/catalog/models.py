# ---
# title: garden-catalog-models
# description: garden 카탈로그 불변 데이터 모델과 순수 텍스트 파싱·정렬 유틸리티(무-I/O 코어)
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] 카탈로그 도메인 모델과 순수 파싱 함수를 파일·git I/O에서 분리해
#   FCIS 순수 코어 격리와 직렬화 결정론을 보장한다.
# [동작] 입력: JSON 딕셔너리·TSV/마크다운 원문·초안 라벨 → 처리: 불변 데이터클래스 역직렬화,
#   TSV·프론트매터 파싱 및 자연 정렬 키 산출 → 출력: GardenCatalog 및 도메인 모델.
# [확인] tests/test_garden.py·test_properties.py·test_fitness_and_mutation.py로 확인.
# [한계] OS·파일시스템·서브프로세스 접근을 전혀 포함하지 않으며 I/O는 scanner·git_meta가 맡는다.
"""Pure immutable data models and text parsers for the garden catalog domain."""

from __future__ import annotations

import re
from collections.abc import Mapping
from dataclasses import asdict, dataclass
from typing import Any

DATED_NOTE_RE = re.compile(r"^(\d{4}-\d{2}-\d{2})-(.+)\.md$")
SNAPSHOT_DATE_RE = re.compile(r"작성(?:일|/갱신일)?\*\*:\s*`(\d{4}-\d{2}-\d{2})`")
DEFAULT_GIT_TIMEOUT = 30.0
_ROOT_LIVING_NAMES: tuple[str, ...] = (
    "README.md",
    "METRICS_DESIGN.md",
    "PROJECT_LIMITS_AND_IDEAS.md",
    "GITHUB_PROFILE_README.md",
    "CLAUDE_HANDOFF.md",
    "TECH_STACK_CATALOG.md",
    "WORKSPACE_TREE_MAP.md",
)


@dataclass(frozen=True)
class RepoOwnership:
    """One repository row parsed from dev-toolchain/workspace/repos.tsv."""

    rel_path: str
    name: str
    remote_url: str
    owner: str

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> RepoOwnership:
        """Reconstruct RepoOwnership from a serialized dictionary."""
        return cls(
            rel_path=str(data["rel_path"]),
            name=str(data["name"]),
            remote_url=str(data["remote_url"]),
            owner=str(data["owner"]),
        )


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

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> HandoffRepoState:
        """Reconstruct HandoffRepoState from a serialized dictionary."""
        return cls(
            name=str(data["name"]),
            rel_path=str(data["rel_path"]),
            owner=str(data["owner"]),
            branch=str(data["branch"]),
            dirty_files=int(data["dirty_files"]),
            draft_count=int(data["draft_count"]),
            drafts=tuple(str(d) for d in data.get("drafts", ())),
        )


@dataclass(frozen=True)
class MapFileInfo:
    """Metadata for one domain map under maps/."""

    rel_path: str
    title: str
    snapshot_date: str
    line_count: int

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> MapFileInfo:
        """Reconstruct MapFileInfo from a serialized dictionary."""
        return cls(
            rel_path=str(data["rel_path"]),
            title=str(data["title"]),
            snapshot_date=str(data["snapshot_date"]),
            line_count=int(data["line_count"]),
        )


@dataclass(frozen=True)
class NoteFileInfo:
    """Metadata for one root dated markdown note."""

    rel_path: str
    date: str
    title: str
    line_count: int

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> NoteFileInfo:
        """Reconstruct NoteFileInfo from a serialized dictionary."""
        return cls(
            rel_path=str(data["rel_path"]),
            date=str(data["date"]),
            title=str(data["title"]),
            line_count=int(data["line_count"]),
        )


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

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> TodoItemInfo:
        """Reconstruct TodoItemInfo from a serialized dictionary."""
        return cls(
            rel_path=str(data["rel_path"]),
            item_id=str(data["item_id"]),
            title=str(data["title"]),
            status=str(data["status"]),
            priority=str(data["priority"]),
            owner=str(data["owner"]),
            target_repo=str(data.get("target_repo", "")),
        )


@dataclass(frozen=True)
class RunbookInfo:
    """Metadata for one operational runbook under runbooks/*.md."""

    rel_path: str
    title: str
    status: str
    owner: str

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> RunbookInfo:
        """Reconstruct RunbookInfo from a serialized dictionary."""
        return cls(
            rel_path=str(data["rel_path"]),
            title=str(data["title"]),
            status=str(data["status"]),
            owner=str(data["owner"]),
        )


@dataclass(frozen=True)
class GardenCatalog:
    """Complete deterministic catalog of workspace metadata and local garden assets."""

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
                RepoOwnership.from_dict(r) for r in data.get("workspace_repos", ())
            ),
            owner_counts=tuple((str(k), int(v)) for k, v in data.get("owner_counts", ())),
            bin_symlink_count=int(data["bin_symlink_count"]),
            tools_repo_count=int(data["tools_repo_count"]),
            tools_external_count=int(data["tools_external_count"]),
            handoff_states=tuple(
                HandoffRepoState.from_dict(h) for h in data.get("handoff_states", ())
            ),
            maps=tuple(MapFileInfo.from_dict(m) for m in data.get("maps", ())),
            dated_notes=tuple(NoteFileInfo.from_dict(n) for n in data.get("dated_notes", ())),
            root_living_docs=tuple(
                (str(k), int(v)) for k, v in data.get("root_living_docs", ())
            ),
            badge_files=tuple(str(b) for b in data.get("badge_files", ())),
            code_packages=tuple((str(k), int(v)) for k, v in data.get("code_packages", ())),
            has_ref_index=bool(data["has_ref_index"]),
            has_prompt_methods=bool(data["has_prompt_methods"]),
            has_trace_dashboard=bool(data["has_trace_dashboard"]),
            todo_items=tuple(TodoItemInfo.from_dict(t) for t in data.get("todo_items", ())),
            runbooks=tuple(RunbookInfo.from_dict(rb) for rb in data.get("runbooks", ())),
        )


def _draft_sort_key(label: str) -> tuple[tuple[int, int | str], ...]:
    """Build alphanumeric natural sort key (DRAFT-1, DRAFT-2, DRAFT-10, AO-DRAFT-2)."""
    tokens = re.split(r"(\d+)", label)
    return tuple((0, int(tok)) if tok.isdigit() else (1, tok) for tok in tokens if tok)


def parse_draft_label(entry: str) -> str | None:
    """Extract normalized uppercase draft label from a markdown path entry, or None."""
    cleaned = entry.strip()
    if not cleaned:
        return None
    name = cleaned.rsplit("/", 1)[-1]
    low = name.lower()
    if len(name) <= 3 or not low.endswith(".md") or low.endswith(".bak") or low == "readme.md":
        return None
    return name[:-3].split(" - ", 1)[0].strip().upper()


def parse_frontmatter_and_heading(text: str) -> tuple[dict[str, str], str]:
    """Parse lightweight YAML frontmatter key/value pairs and first H1 heading."""
    lines = text.splitlines()
    meta: dict[str, str] = {}
    if lines and lines[0].strip() == "---":
        for line in lines[1:40]:
            if line.strip() == "---":
                break
            if ":" in line:
                key, _, val = line.partition(":")
                meta[key.strip().lower()] = val.strip().strip("'\"")
    heading = ""
    for line in lines:
        stripped = line.strip()
        if stripped.startswith("# "):
            heading = stripped[2:].strip()
            break
    return meta, heading


def parse_repos_tsv_text(text: str) -> tuple[RepoOwnership, ...]:
    """Parse dev-toolchain/workspace/repos.tsv contents deterministically."""
    rows: list[RepoOwnership] = []
    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split("\t")
        rel = parts[0].strip()
        remote = parts[1].strip() if len(parts) > 1 else ""
        owner = parts[2].strip() if len(parts) > 2 else "unknown"
        name = "coralstay" if rel == ".github-profile" else rel.rstrip("/").rsplit("/", 1)[-1]
        rows.append(RepoOwnership(rel_path=rel, name=name, remote_url=remote, owner=owner))
    rows.sort(key=lambda r: r.rel_path)
    return tuple(rows)


def parse_tools_tsv_text(text: str) -> tuple[int, int]:
    """Count repository-owned CLI entries vs external tool entries in tools.tsv text."""
    repo_cnt = 0
    ext_cnt = 0
    for raw_line in text.splitlines():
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
