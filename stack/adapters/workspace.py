# ---
# title: stack-adapters-workspace
# description: git ls-files 매니페스트 스캐너 및 catalog/tech-stack/*.md 큐레이션 레포지토리
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] 파일시스템·git 서브프로세스 I/O를 순수 코어 바깥 어댑터로 격리해 오프라인 결정론과
#   빠른 단위 테스트를 유지한다.
# [동작] 입력: ~/githubs·github-gardenning 경로 및 catalog/tech-stack/*.md → 처리:
#   커밋된 선언 파일 읽기 및 마크다운 카드 파싱 → 출력: RawManifestFile·CuratedRationale.
# [확인] tests/test_stack.py 격리 픽스처 스캔 및 카드 파싱 테스트로 확인.
# [한계] `.bak` 및 `.opensource` 경로는 격리 규칙에 따라 의도적으로 스캔에서 제외한다.
"""Workspace git ls-files scanner and Markdown curated rationale repository adapters."""

from __future__ import annotations

import pathlib
import re
import subprocess

from garden.markdown_schema import parse_frontmatter
from stack.domain import CuratedRationale, RawManifestFile
from stack.parsers import ParserRegistry

_H2_RE = re.compile(r"^##\s+(.+?)\s*$")
_DEFAULT_GIT_TIMEOUT = 30.0


def safe_is_file(path: pathlib.Path) -> bool:
    """Return True if path is an existing regular file without raising OSError."""
    try:
        return path.is_file()
    except OSError:
        return False


def safe_is_dir(path: pathlib.Path) -> bool:
    """Return True if path is an existing directory without raising OSError."""
    try:
        return path.is_dir()
    except OSError:
        return False


def safe_exists(path: pathlib.Path) -> bool:
    """Return True if path exists without raising OSError."""
    try:
        return path.exists()
    except OSError:
        return False


def _read_repos_from_tsv(
    workspace_dir: pathlib.Path,
    seen: set[pathlib.Path],
) -> list[tuple[str, str, pathlib.Path]]:
    tsv = workspace_dir / "dev-tools" / "dev-toolchain" / "workspace" / "repos.tsv"
    if not safe_is_file(tsv):
        return []
    repos: list[tuple[str, str, pathlib.Path]] = []
    for raw_line in tsv.read_text(encoding="utf-8", errors="ignore").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        rel = line.split("\t", 1)[0].strip()
        repo_path = workspace_dir / rel
        if not safe_is_dir(repo_path):
            continue
        resolved = repo_path.resolve()
        if resolved in seen:
            continue
        seen.add(resolved)
        name = "coralstay" if rel == ".github-profile" else pathlib.PurePosixPath(rel).name
        repos.append((name, rel, repo_path))
    return repos


def _walk_repo_files(repo_path: pathlib.Path) -> list[str]:
    out: list[str] = []
    for p in sorted(repo_path.rglob("*")):
        if ".git" in p.parts or ".opensource" in p.parts:
            continue
        if safe_is_file(p):
            out.append(p.relative_to(repo_path).as_posix())
    return out


class GitWorkspaceScanner:
    """Read-only git ls-files manifest scanner over repos.tsv and github-gardenning."""

    def __init__(
        self,
        garden_dir: pathlib.Path,
        workspace_dir: pathlib.Path | None,
        registry: ParserRegistry,
        *,
        timeout: float = _DEFAULT_GIT_TIMEOUT,
    ) -> None:
        """Configure scanner with garden root, optional ~/githubs root, and parser registry."""
        self._garden_dir = garden_dir
        self._workspace_dir = workspace_dir
        self._registry = registry
        self._timeout = timeout

    def _discover_repos(self) -> list[tuple[str, str, pathlib.Path]]:
        seen: set[pathlib.Path] = set()
        repos = (
            _read_repos_from_tsv(self._workspace_dir, seen)
            if self._workspace_dir is not None
            else []
        )
        garden_resolved = self._garden_dir.resolve()
        if safe_is_dir(self._garden_dir) and garden_resolved not in seen:
            seen.add(garden_resolved)
            repos.append(("github-gardenning", "github-gardenning", self._garden_dir))
        repos.sort(key=lambda item: (item[0], item[1]))
        return repos

    def _list_repo_files(self, repo_path: pathlib.Path) -> list[str]:
        if safe_exists(repo_path / ".git"):
            try:
                proc = subprocess.run(
                    ["git", "-C", str(repo_path), "ls-files"],
                    stdin=subprocess.DEVNULL,
                    text=True,
                    capture_output=True,
                    timeout=self._timeout,
                    check=False,
                )
                if proc.returncode == 0:
                    return [ln.strip() for ln in proc.stdout.splitlines() if ln.strip()]
            except (OSError, subprocess.TimeoutExpired):
                pass
        return _walk_repo_files(repo_path)

    def _scan_single_repo(
        self,
        repo_name: str,
        repo_rel: str,
        repo_path: pathlib.Path,
    ) -> list[RawManifestFile]:
        out: list[RawManifestFile] = []
        for rel_file in sorted(self._list_repo_files(repo_path)):
            norm = rel_file.replace("\\", "/")
            if (
                ".bak" in norm.lower()
                or norm.startswith(".opensource/")
                or "/.opensource/" in norm
            ):
                continue
            if not self._registry.can_handle_any(norm):
                continue
            full_path = repo_path / norm
            if not safe_is_file(full_path):
                continue
            try:
                content = full_path.read_text(encoding="utf-8", errors="ignore")
            except OSError:
                continue
            out.append(
                RawManifestFile(
                    repo_name=repo_name,
                    repo_rel_path=repo_rel,
                    file_rel_path=norm,
                    content=content,
                )
            )
        return out

    def scan(self) -> tuple[tuple[str, ...], tuple[RawManifestFile, ...]]:
        """Scan all SSOT repositories and return matching committed manifest files."""
        repos = self._discover_repos()
        repo_names: list[str] = []
        manifests: list[RawManifestFile] = []
        for repo_name, repo_rel, repo_path in repos:
            repo_names.append(repo_name)
            manifests.extend(self._scan_single_repo(repo_name, repo_rel, repo_path))
        return tuple(sorted(repo_names)), tuple(manifests)


def _collect_h2_bullets(lines: list[str]) -> dict[str, list[str]]:
    sections: dict[str, list[str]] = {}
    current = ""
    in_fence = False
    for raw in lines:
        s = raw.strip()
        if s.startswith(("```", "~~~")):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m_h2 = _H2_RE.match(s)
        if m_h2:
            current = m_h2.group(1).strip()
            sections[current] = []
        elif current and s and not s.startswith(("#", "|", "---")):
            clean = s.lstrip("-* ").strip()
            if clean:
                sections[current].append(clean)
    return sections


def _pick_section_bullet(sections: dict[str, list[str]], pattern: str) -> str:
    rx = re.compile(pattern, re.IGNORECASE)
    for heading, bullets in sections.items():
        if rx.search(heading) and bullets:
            return bullets[0][:160]
    return ""


def _extract_section_summaries(text: str, body_start_line: int) -> dict[str, str]:
    """Extract concise first bullet/sentence per H2 section from a tech-stack Markdown card."""
    sections = _collect_h2_bullets(text.splitlines()[body_start_line - 1 :])
    return {
        "features": _pick_section_bullet(sections, r"핵심\s*기능|특징|features"),
        "why": _pick_section_bullet(sections, r"선택\s*이유|대안|why"),
        "tradeoffs": _pick_section_bullet(sections, r"트레이드오프|한계|trade-?off|limit"),
        "update": _pick_section_bullet(sections, r"업데이트|버전\s*정책|update"),
    }


def _extract_purls(raw_purls: object) -> tuple[str, ...]:
    if isinstance(raw_purls, list):
        return tuple(str(p).strip() for p in raw_purls if str(p).strip())
    if isinstance(raw_purls, str) and raw_purls.strip():
        return (raw_purls.strip(),)
    return ()


def _parse_rationale_card(path: pathlib.Path) -> CuratedRationale | None:
    text = path.read_text(encoding="utf-8", errors="ignore")
    meta, body_start, errs = parse_frontmatter(text)
    if meta is None or errs or meta.get("doc_type") != "tech-stack":
        return None
    purls = _extract_purls(meta.get("purls") or meta.get("purl"))
    if not purls:
        return None
    summaries = _extract_section_summaries(text, body_start)
    return CuratedRationale(
        rel_path=f"catalog/tech-stack/{path.name}",
        purls=purls,
        name=str(meta.get("name") or meta.get("title") or path.stem),
        category=str(meta.get("category") or "library"),
        radar_ring=str(meta.get("radar_ring") or "adopt"),
        status=str(meta.get("status") or "active"),
        docs_url=str(meta.get("docs_url") or ""),
        github_url=str(meta.get("github_url") or ""),
        summary_features=summaries["features"],
        summary_why=summaries["why"],
        summary_tradeoffs=summaries["tradeoffs"],
        update_policy=summaries["update"],
        updated_date=str(meta.get("updated_date") or ""),
    )


class MarkdownRationaleRepository:
    """Load L2 curated rationale cards from `catalog/tech-stack/*.md`."""

    def __init__(self, garden_dir: pathlib.Path) -> None:
        """Initialize repository anchored at `<garden_dir>/catalog/tech-stack`."""
        self._cards_dir = garden_dir / "catalog" / "tech-stack"

    def load_all(self) -> tuple[CuratedRationale, ...]:
        """Parse all valid `tech-stack` Markdown cards deterministically."""
        if not safe_is_dir(self._cards_dir):
            return ()
        items: list[CuratedRationale] = []
        for path in sorted(self._cards_dir.iterdir(), key=lambda p: p.name):
            if not safe_is_file(path) or path.suffix.lower() != ".md":
                continue
            low_name = path.name.lower()
            if low_name == "readme.md" or low_name.endswith(".bak"):
                continue
            card = _parse_rationale_card(path)
            if card is not None:
                items.append(card)
        return tuple(items)
