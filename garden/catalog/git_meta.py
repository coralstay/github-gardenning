# ---
# title: garden-catalog-git-meta
# description: 읽기 전용 git 조회·핸드오프 커밋 초안 목록·결정론적 비-sync 기준 시각(as_of) 산출기
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] git 서브프로세스 조회와 결정론적 타임스탬프 산출 로직을 데이터 모델·로컬 파일 스캐너와
#   분리해 복잡도와 부수효과 경계를 명확히 한다.
# [동작] 입력: 워크스페이스·형제 저장소·선택적 central-docs 경로 → 처리: 읽기 전용 git log/ls-tree/
#   status 및 MANIFEST.json 시각 수집 → 출력: HandoffRepoState 튜플 및 기준 datetime.
# [확인] tests/test_garden.py·test_regression.py(31연속 sync·TZ 불변 테스트)로 확인.
# [한계] 읽기 전용 git 명령만 실행하며 접근 불가·타임아웃 시
#   예외 전파 또는 빈 목록으로 처리한다.
"""Read-only git metadata collector and deterministic timestamp resolver for garden catalog."""

from __future__ import annotations

import datetime
import json
import pathlib
import subprocess
from collections.abc import Sequence

from garden.catalog.models import (
    DEFAULT_GIT_TIMEOUT,
    HandoffRepoState,
    RepoOwnership,
    _draft_sort_key,
    parse_draft_label,
    parse_repos_tsv_text,
)
from metrics.collectors.git_collector import is_sync_commit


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


def _list_git_tree_drafts(
    repo_path: pathlib.Path,
    as_of: datetime.datetime | None,
    timeout: float,
) -> list[str] | None:
    rev = "HEAD"
    if as_of is not None:
        rev_out = _git_stdout(
            repo_path,
            ["rev-list", "-n", "1", f"--before={as_of.isoformat()}", "HEAD"],
            timeout=timeout,
        )
        if rev_out is None or not rev_out.strip():
            return []
        rev = rev_out.strip()
    tree_out = _git_stdout(
        repo_path,
        ["ls-tree", "--name-only", rev, "backlog/drafts/"],
        timeout=timeout,
    )
    if tree_out is None:
        return None
    drafts = [label for ln in tree_out.splitlines() if (label := parse_draft_label(ln))]
    drafts.sort(key=_draft_sort_key)
    return drafts


def _list_fs_drafts(repo_path: pathlib.Path) -> list[str]:
    drafts_dir = repo_path / "backlog" / "drafts"
    if not drafts_dir.is_dir():
        return []
    drafts: list[str] = []
    for fp in drafts_dir.iterdir():
        if not fp.is_file() or any(part.lower().endswith(".bak") for part in fp.parts):
            continue
        label = parse_draft_label(fp.name)
        if label:
            drafts.append(label)
    drafts.sort(key=_draft_sort_key)
    return drafts


def list_committed_drafts(
    repo_path: pathlib.Path,
    as_of: datetime.datetime | None,
    timeout: float = DEFAULT_GIT_TIMEOUT,
) -> list[str]:
    """List backlog/drafts/*.md deterministically from committed git tree at <= as_of."""
    if (repo_path / ".git").exists():
        git_drafts = _list_git_tree_drafts(repo_path, as_of=as_of, timeout=timeout)
        if git_drafts is not None:
            return git_drafts
    return _list_fs_drafts(repo_path)


def collect_handoff_states(
    workspace_dir: pathlib.Path,
    repos: Sequence[RepoOwnership],
    as_of: datetime.datetime | None = None,
    timeout: float = DEFAULT_GIT_TIMEOUT,
) -> tuple[HandoffRepoState, ...]:
    """Collect read-only branch, dirty count, and committed drafts for non-antigravity repos."""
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
        drafts = list_committed_drafts(repo_path, as_of=as_of, timeout=timeout)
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


def _parse_iso_utc(raw: str) -> datetime.datetime | None:
    iso = raw.strip()
    if not iso:
        return None
    if iso.endswith(("Z", "z")):
        iso = iso[:-1] + "+00:00"
    try:
        parsed = datetime.datetime.fromisoformat(iso)
    except ValueError:
        return None
    if parsed.tzinfo is None:
        return parsed.replace(tzinfo=datetime.timezone.utc)
    return parsed


def _latest_non_sync_commit_dt(
    repo_path: pathlib.Path,
    timeout: float,
) -> datetime.datetime | None:
    if not _safe_exists(repo_path / ".git"):
        return None
    out = _git_stdout(repo_path, ["log", "--format=%cI\t%s"], timeout=timeout)
    if not out:
        return None
    for row in out.splitlines():
        iso_part, _, subject = row.partition("\t")
        if not iso_part.strip() or is_sync_commit(subject):
            continue
        parsed = _parse_iso_utc(iso_part)
        if parsed is not None:
            return parsed
    return None


def _manifest_generated_at(central_docs_dir: pathlib.Path | None) -> datetime.datetime | None:
    if central_docs_dir is None:
        return None
    manifest_path = (
        central_docs_dir / "MANIFEST.json"
        if _safe_is_dir(central_docs_dir)
        else central_docs_dir
    )
    if not _safe_is_file(manifest_path):
        return None
    try:
        raw = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError, ValueError):
        return None
    gen = raw.get("generated_at") if isinstance(raw, dict) else None
    return _parse_iso_utc(gen) if isinstance(gen, str) else None


def resolve_deterministic_as_of(
    workspace_dir: pathlib.Path,
    sibling_dirs: Sequence[tuple[str, pathlib.Path]],
    central_docs_dir: pathlib.Path | None,
    timeout: float = DEFAULT_GIT_TIMEOUT,
) -> datetime.datetime:
    """Derive a timezone-independent timestamp from non-sync git commits and MANIFEST.json."""
    tsv_path = workspace_dir / "dev-tools" / "dev-toolchain" / "workspace" / "repos.tsv"
    repos = (
        parse_repos_tsv_text(tsv_path.read_text(encoding="utf-8"))
        if _safe_is_file(tsv_path)
        else ()
    )
    repo_paths: list[pathlib.Path] = [workspace_dir / r.rel_path for r in repos]
    repo_paths.extend(path for _, path in sibling_dirs if _safe_is_dir(path))

    candidates: list[datetime.datetime] = []
    for rp in repo_paths:
        dt = _latest_non_sync_commit_dt(rp, timeout=timeout)
        if dt is not None:
            candidates.append(dt)

    manifest_dt = _manifest_generated_at(central_docs_dir)
    if manifest_dt is not None:
        candidates.append(manifest_dt)

    if candidates:
        return max(
            candidates,
            key=lambda dt: (dt.astimezone(datetime.timezone.utc), dt.isoformat()),
        )
    return datetime.datetime.now(datetime.timezone.utc)
