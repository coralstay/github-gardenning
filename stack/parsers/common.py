# ---
# title: stack-parsers-common
# description: 스택 파서 공용 정규식·보조 함수·.tool-versions/tools.tsv 파서·OCP 레지스트리
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] 10대 생태계 파서들이 공유하는 PEP 508·PURL·브래킷 균형 유틸과 OCP 레지스트리를
#   단일 순수 공용 모듈로 분리해 중복과 파일 비대화를 막는다.
# [동작] 입력: RawManifestFile 또는 매니페스트 텍스트 → 처리: 순수 문자열·정규식 파싱 및
#   등록된 ManifestParser 플러그인 디스패치 → 출력: tuple[DependencyFact, ...].
# [확인] tests/test_stack.py 단위·계약 테스트 및 ruff/AST 순수성 검증으로 확인.
# [한계] 파일시스템·서브프로세스·네트워크 접근 없이 순수 문자열 선언만 정적 분석한다.
"""Shared pure helpers, toolchain parsers, and OCP ParserRegistry for stack.parsers."""

from __future__ import annotations

import re
from collections.abc import Sequence

from stack.domain import DependencyFact, RawManifestFile
from stack.ports import ManifestParser

GH_URL_RE = re.compile(
    r"https?://github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+?)(?:\.git)?/?$"
)
PEP508_RE = re.compile(
    r"^\s*([A-Za-z0-9][A-Za-z0-9._-]*)(?:\[[^\]]+\])?\s*([<>=!~][^;#,\"']*)?"
)

_TSV_PROVIDER_SPEC: dict[str, tuple[str, str]] = {
    "brew": ("brew", "pkg:brew/"),
    "cask": ("cask", "pkg:cask/"),
}


def norm_pypi(name: str) -> str:
    """Normalize a PyPI package name per PEP 503."""
    return re.sub(r"[-_.]+", "-", name.strip().lower())


def bracket_balance(text: str) -> int:
    """Count unquoted square-bracket delta so extras like `httpx[http2]` stay open."""
    depth = 0
    in_quote = ""
    escaped = False
    for ch in text:
        if escaped:
            escaped = False
        elif in_quote:
            escaped = ch == "\\"
            if ch == in_quote:
                in_quote = ""
        elif ch in ('"', "'"):
            in_quote = ch
        elif ch in ("[", "]"):
            depth += 1 if ch == "[" else -1
    return depth


def filename(rel_path: str) -> str:
    """Return final POSIX basename of a repository-relative path."""
    norm = rel_path.replace("\\", "/").rstrip("/")
    return norm.rsplit("/", 1)[-1]


def github_purl_from_url(url: str, fallback_name: str, version: str) -> tuple[str, str | None]:
    """Derive a `pkg:github/...` or `pkg:oss/...` PURL and clean source URL."""
    m = GH_URL_RE.match(url.strip())
    if m:
        owner, repo = m.group(1).lower(), m.group(2).lower()
        clean_url = f"https://github.com/{m.group(1)}/{m.group(2)}"
        return f"pkg:github/{owner}/{repo}@{version}", clean_url
    clean = url.strip() if url.strip().startswith(("http://", "https://")) else None
    return f"pkg:oss/{fallback_name.lower()}@{version}", clean


def make_pypi_fact(
    raw_name: str,
    spec: str,
    category: str,
    manifest: RawManifestFile,
) -> DependencyFact:
    """Build a canonical PyPI DependencyFact from package name and version spec."""
    norm = norm_pypi(raw_name)
    eff_spec = spec.strip() or "unspecified"
    purl = f"pkg:pypi/{norm}@{eff_spec}" if eff_spec != "unspecified" else f"pkg:pypi/{norm}"
    return DependencyFact(
        purl=purl,
        name=norm,
        ecosystem="pypi",
        category=category,
        version_spec=eff_spec,
        repo_name=manifest.repo_name,
        source_file=manifest.file_rel_path,
    )


def _parse_oss_line(line: str, manifest: RawManifestFile) -> DependencyFact | None:
    parts = line[len("# @oss ") :].split()
    if len(parts) < 3:
        return None
    domain, name, ref = parts[0], parts[1], parts[2]
    url = parts[3] if len(parts) >= 4 else ""
    purl, clean_url = github_purl_from_url(url, name, ref)
    cat = "infra" if domain == "infra" else ("ci-tool" if domain in ("sh", "python") else "cli")
    return DependencyFact(
        purl=purl,
        name=name,
        ecosystem="github" if purl.startswith("pkg:github/") else "oss",
        category=cat,
        version_spec=ref,
        repo_name=manifest.repo_name,
        source_file=manifest.file_rel_path,
        source_url=clean_url,
    )


class ToolVersionsParser:
    """Parse `.tool-versions` for asdf runtimes and `# @oss` pinned open-source tools."""

    @property
    def parser_id(self) -> str:
        """Return parser identifier."""
        return "tool-versions"

    def can_parse(self, file_rel_path: str) -> bool:
        """Match `.tool-versions` at any repository path."""
        return filename(file_rel_path) == ".tool-versions"

    def parse(self, manifest: RawManifestFile) -> tuple[DependencyFact, ...]:
        """Extract asdf runtime pins and `# @oss` entries with upstream GitHub URLs."""
        facts: list[DependencyFact] = []
        for raw_line in manifest.content.splitlines():
            line = raw_line.strip()
            if not line:
                continue
            if line.startswith("# @oss "):
                fact = _parse_oss_line(line, manifest)
                if fact is not None:
                    facts.append(fact)
                continue
            if line.startswith("#"):
                continue
            tokens = line.split()
            if len(tokens) >= 2:
                tool, version = tokens[0].lower(), tokens[1]
                facts.append(
                    DependencyFact(
                        purl=f"pkg:asdf/{tool}@{version}",
                        name=tool,
                        ecosystem="asdf",
                        category="runtime",
                        version_spec=version,
                        repo_name=manifest.repo_name,
                        source_file=manifest.file_rel_path,
                    )
                )
        return tuple(facts)


def _parse_tools_tsv_line(line: str, manifest: RawManifestFile) -> DependencyFact | None:
    parts = line.split("\t")
    if len(parts) < 3:
        return None
    cmd, provider, pkg = parts[0].strip(), parts[1].strip(), parts[2].strip()
    if provider in _TSV_PROVIDER_SPEC:
        eco, prefix = _TSV_PROVIDER_SPEC[provider]
        return DependencyFact(
            purl=f"{prefix}{pkg.lower()}",
            name=pkg,
            ecosystem=eco,
            category="cli",
            version_spec="managed",
            repo_name=manifest.repo_name,
            source_file=manifest.file_rel_path,
        )
    if provider == "uv-tool":
        return DependencyFact(
            purl=f"pkg:pypi/{norm_pypi(pkg)}",
            name=cmd,
            ecosystem="pypi",
            category="cli",
            version_spec="managed",
            repo_name=manifest.repo_name,
            source_file=manifest.file_rel_path,
        )
    return None


class ToolsTsvParser:
    """Parse `dev-toolchain/workspace/tools.tsv` for brew, cask, and uv-tool CLIs."""

    @property
    def parser_id(self) -> str:
        """Return parser identifier."""
        return "tools-tsv"

    def can_parse(self, file_rel_path: str) -> bool:
        """Match `workspace/tools.tsv`."""
        return file_rel_path.replace("\\", "/").endswith("workspace/tools.tsv")

    def parse(self, manifest: RawManifestFile) -> tuple[DependencyFact, ...]:
        """Extract Homebrew, Cask, and uv-tool entries (skipping repo/prereq/system)."""
        facts: list[DependencyFact] = []
        for raw_line in manifest.content.splitlines():
            line = raw_line.strip()
            if not line or line.startswith("#"):
                continue
            fact = _parse_tools_tsv_line(line, manifest)
            if fact is not None:
                facts.append(fact)
        return tuple(facts)


class ParserRegistry:
    """Immutable OCP registry of ManifestParser plugins."""

    def __init__(self, parsers: Sequence[ManifestParser]) -> None:
        """Initialize registry with ordered ManifestParser plugins."""
        self._parsers: tuple[ManifestParser, ...] = tuple(parsers)

    @property
    def parsers(self) -> tuple[ManifestParser, ...]:
        """Return registered parsers."""
        return self._parsers

    def can_handle_any(self, file_rel_path: str) -> bool:
        """Return True iff at least one registered parser handles file_rel_path."""
        return any(p.can_parse(file_rel_path) for p in self._parsers)

    def parse_manifest(self, manifest: RawManifestFile) -> tuple[DependencyFact, ...]:
        """Dispatch manifest to all matching parsers and collect extracted facts."""
        out: list[DependencyFact] = []
        for parser in self._parsers:
            if parser.can_parse(manifest.file_rel_path):
                out.extend(parser.parse(manifest))
        return tuple(out)
