# ---
# title: stack-parsers
# description: 10대 생태계(.tool-versions·tools.tsv·Python·JS·Gradle·C/C++·Docker·Terraform·Actions) OCP 정적 파서 플러그인
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] ~/githubs 28개 저장소와 github-gardenning 자체에서 사용하는 모든 런타임·라이브러리·인프라·CI 도구를
#   외부 파서 의존성 없이 Python 3.9+ 표준 라이브러리만으로 100% 결정론적 추출한다(OCP 플러그인 구조).
# [동작] 입력: RawManifestFile → 처리: ManifestParser 프로토콜 구현체 10종이 파일별 PURL 사실 추출 →
#   출력: tuple[DependencyFact, ...].
# [확인] tests/test_stack.py 10종 파서 단위 테스트 및 Python 3.9/3.14 양쪽 실실행 통과로 확인.
# [한계] 동적 Gradle 변수 보간이나 런타임 동적 임포트, 전이 의존성 전체 트리는 정적 선언 범위 밖이다.
"""Stateless OCP manifest parser plugins implementing the ManifestParser Protocol."""

from __future__ import annotations

import json
import pathlib
import re
import shlex
from collections.abc import Sequence
from typing import ClassVar

from stack.domain import DependencyFact, RawManifestFile
from stack.ports import ManifestParser

_GH_URL_RE = re.compile(r"https?://github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+?)(?:\.git)?/?$")
_PEP508_RE = re.compile(r"^\s*([A-Za-z0-9][A-Za-z0-9._-]*)(?:\[[^\]]+\])?\s*([<>=!~][^;#,\"']*)?")
_GRADLE_COORD_RE = re.compile(
    r"""(?:implementation|api|runtimeOnly|compileOnly|testImplementation|testRuntimeOnly|annotationProcessor|kapt)\s*\(\s*["']([A-Za-z0-9_.-]+):([A-Za-z0-9_.-]+)(?::([^"'$]+))?["']\s*\)"""
)
_GRADLE_PLUGIN_RE = re.compile(r"""id\s*\(\s*["']([A-Za-z0-9_.-]+)["']\s*\)(?:\s*version\s*["']([^"']+)["'])?""")
_CMAKE_FIND_RE = re.compile(r"find_package\s*\(\s*([A-Za-z0-9_+-]+)(?:\s+([0-9][0-9.]*))?", re.IGNORECASE)
_CMAKE_FETCH_RE = re.compile(r"FetchContent_Declare\s*\(\s*([A-Za-z0-9_+-]+)", re.IGNORECASE)
_DOCKER_FROM_RE = re.compile(r"^\s*FROM\s+(?:--platform=\S+\s+)?([^\s]+)(?:\s+AS\s+([^\s]+))?", re.IGNORECASE)
_COMPOSE_IMAGE_RE = re.compile(r"^\s*image:\s*[\"']?([^\"'\s#]+)[\"']?")
_TF_REQ_VER_RE = re.compile(r'required_version\s*=\s*"([^"]+)"')
_TF_PROVIDER_BLOCK_RE = re.compile(
    r'([A-Za-z0-9_-]+)\s*=\s*\{[^}]*?source\s*=\s*"([^"]+)"[^}]*?(?:version\s*=\s*"([^"]+)")?[^}]*\}',
    re.DOTALL,
)
_GHA_USES_RE = re.compile(
    r"""(?:^|\{|,)\s*-?\s*["']?uses["']?\s*:\s*["']?([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)(?:/[^\s@,"'}]+)?@([^\s#,"'}]+)["']?(?:\s*#\s*(\S+))?"""
)
_GHA_PIP_INSTALL_RE = re.compile(
    r"\b(?:pip3?(?:\.\d+)?(?:\s+-[^\s]+)*\s+install|uv\s+pip\s+install|uv\s+tool\s+(?:install|run)|uvx|pipx\s+(?:install|run))\b[^\n]*"
)
_GHA_SHELL_STOP = frozenset({"&&", "||", ";", "|"})
_GHA_OPT_WITH_ARG = frozenset({"-r", "-c", "-t", "-e", "-i", "-f", "--requirement", "--constraint", "--target", "--index-url", "--extra-index-url", "--python", "--from"})
_MAKE_LIB_RE = re.compile(r"(?:^|\s)-l(bpf|elf|z|pthread|ssl|crypto|curl|sqlite3)\b")


def _norm_pypi(name: str) -> str:
    return re.sub(r"[-_.]+", "-", name.strip().lower())


def _bracket_balance(text: str) -> int:
    """Count unquoted square-bracket nesting delta so extras like `httpx[http2]` do not close arrays."""
    depth = 0
    in_quote = ""
    escaped = False
    for ch in text:
        if escaped:
            escaped = False
            continue
        if ch == "\\" and in_quote:
            escaped = True
            continue
        if in_quote:
            if ch == in_quote:
                in_quote = ""
            continue
        if ch in ('"', "'"):
            in_quote = ch
        elif ch == "[":
            depth += 1
        elif ch == "]":
            depth -= 1
    return depth


def _filename(rel_path: str) -> str:
    return pathlib.PurePosixPath(rel_path).name


def _github_purl_from_url(url: str, fallback_name: str, version: str) -> tuple[str, str | None]:
    m = _GH_URL_RE.match(url.strip())
    if m:
        owner, repo = m.group(1).lower(), m.group(2).lower()
        clean_url = f"https://github.com/{m.group(1)}/{m.group(2)}"
        return f"pkg:github/{owner}/{repo}@{version}", clean_url
    clean = url.strip() if url.strip().startswith(("http://", "https://")) else None
    return f"pkg:oss/{fallback_name.lower()}@{version}", clean


class ToolVersionsParser:
    """Parse `.tool-versions` for asdf runtimes and `# @oss` pinned open-source tools."""

    @property
    def parser_id(self) -> str:
        """Return parser identifier."""
        return "tool-versions"

    def can_parse(self, file_rel_path: str) -> bool:
        """Match `.tool-versions` at any repository path."""
        return _filename(file_rel_path) == ".tool-versions"

    def parse(self, manifest: RawManifestFile) -> tuple[DependencyFact, ...]:
        """Extract asdf runtime pins and `# @oss` entries with upstream GitHub URLs."""
        facts: list[DependencyFact] = []
        for raw_line in manifest.content.splitlines():
            line = raw_line.strip()
            if not line:
                continue
            if line.startswith("# @oss "):
                parts = line[len("# @oss ") :].split()
                if len(parts) >= 3:
                    domain, name, ref = parts[0], parts[1], parts[2]
                    url = parts[3] if len(parts) >= 4 else ""
                    purl, clean_url = _github_purl_from_url(url, name, ref)
                    cat = "infra" if domain == "infra" else ("ci-tool" if domain in ("sh", "python") else "cli")
                    facts.append(
                        DependencyFact(
                            purl=purl,
                            name=name,
                            ecosystem="github" if purl.startswith("pkg:github/") else "oss",
                            category=cat,
                            version_spec=ref,
                            repo_name=manifest.repo_name,
                            source_file=manifest.file_rel_path,
                            source_url=clean_url,
                        )
                    )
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
            parts = line.split("\t")
            if len(parts) < 3:
                continue
            cmd, provider, pkg = parts[0].strip(), parts[1].strip(), parts[2].strip()
            if provider == "brew":
                facts.append(
                    DependencyFact(
                        purl=f"pkg:brew/{pkg.lower()}",
                        name=pkg,
                        ecosystem="brew",
                        category="cli",
                        version_spec="managed",
                        repo_name=manifest.repo_name,
                        source_file=manifest.file_rel_path,
                    )
                )
            elif provider == "cask":
                facts.append(
                    DependencyFact(
                        purl=f"pkg:cask/{pkg.lower()}",
                        name=pkg,
                        ecosystem="cask",
                        category="cli",
                        version_spec="managed",
                        repo_name=manifest.repo_name,
                        source_file=manifest.file_rel_path,
                    )
                )
            elif provider == "uv-tool":
                norm = _norm_pypi(pkg)
                facts.append(
                    DependencyFact(
                        purl=f"pkg:pypi/{norm}",
                        name=cmd,
                        ecosystem="pypi",
                        category="cli",
                        version_spec="managed",
                        repo_name=manifest.repo_name,
                        source_file=manifest.file_rel_path,
                    )
                )
        return tuple(facts)


class PyprojectParser:
    """Parse `pyproject.toml` identically on Python 3.9..3.14 using pure stdlib."""

    _KNOWN_TOOLS: ClassVar[dict[str, str]] = {
        "ruff": "ci-tool",
        "mypy": "ci-tool",
        "pytest": "ci-tool",
        "vulture": "ci-tool",
        "setuptools": "library",
    }

    @property
    def parser_id(self) -> str:
        """Return parser identifier."""
        return "pyproject-toml"

    def can_parse(self, file_rel_path: str) -> bool:
        """Match `pyproject.toml`."""
        return _filename(file_rel_path) == "pyproject.toml"

    def parse(self, manifest: RawManifestFile) -> tuple[DependencyFact, ...]:
        """Extract Python version floor, PEP 621 dependencies, build requires, and configured dev tools."""
        facts: list[DependencyFact] = []
        section = ""
        in_array_key = ""
        array_depth = 0
        array_buf: list[str] = []
        seen_tools: set[str] = set()

        def _flush_dep_items(items: Sequence[str], cat: str) -> None:
            for item in items:
                m = _PEP508_RE.match(item)
                if not m:
                    continue
                norm = _norm_pypi(m.group(1))
                spec = (m.group(2) or "").strip() or "unspecified"
                facts.append(
                    DependencyFact(
                        purl=f"pkg:pypi/{norm}@{spec}" if spec != "unspecified" else f"pkg:pypi/{norm}",
                        name=norm,
                        ecosystem="pypi",
                        category=cat,
                        version_spec=spec,
                        repo_name=manifest.repo_name,
                        source_file=manifest.file_rel_path,
                    )
                )

        for raw_line in manifest.content.splitlines():
            stripped = raw_line.split("#", 1)[0].strip()
            if not stripped:
                continue
            if stripped.startswith("[") and stripped.endswith("]"):
                section = stripped.strip("[]").strip()
                in_array_key = ""
                array_buf = []
                if section.startswith("tool."):
                    tool_name = section.split(".", 2)[1].strip().lower()
                    if tool_name in self._KNOWN_TOOLS and tool_name not in seen_tools:
                        seen_tools.add(tool_name)
                        facts.append(
                            DependencyFact(
                                purl=f"pkg:pypi/{tool_name}",
                                name=tool_name,
                                ecosystem="pypi",
                                category=self._KNOWN_TOOLS[tool_name],
                                version_spec="configured",
                                repo_name=manifest.repo_name,
                                source_file=manifest.file_rel_path,
                            )
                        )
                continue

            if in_array_key:
                array_buf.append(stripped)
                array_depth += _bracket_balance(stripped)
                if array_depth <= 0:
                    joined = " ".join(array_buf)
                    quoted = re.findall(r"""["']([^"']+)["']""", joined)
                    cat = "library" if in_array_key == "dependencies" else "ci-tool"
                    _flush_dep_items(quoted, cat)
                    in_array_key = ""
                    array_depth = 0
                    array_buf = []
                continue

            if section == "project" and stripped.startswith("requires-python"):
                m_py = re.search(r"""["']([^"']+)["']""", stripped)
                if m_py:
                    spec = m_py.group(1).strip()
                    facts.append(
                        DependencyFact(
                            purl=f"pkg:asdf/python@{spec}",
                            name="python",
                            ecosystem="asdf",
                            category="runtime",
                            version_spec=spec,
                            repo_name=manifest.repo_name,
                            source_file=manifest.file_rel_path,
                        )
                    )
                continue

            if section in ("project", "build-system") and "=" in stripped:
                key_part, _, val_part = stripped.partition("=")
                key = key_part.strip()
                val = val_part.strip()
                if key in ("dependencies", "requires") and val.startswith("["):
                    bal = _bracket_balance(val)
                    if bal <= 0:
                        quoted = re.findall(r"""["']([^"']+)["']""", val)
                        cat = "library" if key == "dependencies" else "ci-tool"
                        _flush_dep_items(quoted, cat)
                    else:
                        in_array_key = key
                        array_depth = bal
                        array_buf = [val]
        return tuple(facts)


class RequirementsParser:
    """Parse pip `requirements*.txt` files."""

    @property
    def parser_id(self) -> str:
        """Return parser identifier."""
        return "requirements-txt"

    def can_parse(self, file_rel_path: str) -> bool:
        """Match `requirements.txt` and `requirements-*.txt`."""
        fn = _filename(file_rel_path)
        return fn == "requirements.txt" or (fn.startswith("requirements-") and fn.endswith(".txt"))

    def parse(self, manifest: RawManifestFile) -> tuple[DependencyFact, ...]:
        """Extract PyPI package declarations from requirements text."""
        facts: list[DependencyFact] = []
        for raw_line in manifest.content.splitlines():
            line = raw_line.split("#", 1)[0].strip()
            if not line or line.startswith(("-", "http://", "https://", "git+")):
                continue
            m = _PEP508_RE.match(line)
            if not m:
                continue
            norm = _norm_pypi(m.group(1))
            spec = (m.group(2) or "").strip() or "unspecified"
            facts.append(
                DependencyFact(
                    purl=f"pkg:pypi/{norm}@{spec}" if spec != "unspecified" else f"pkg:pypi/{norm}",
                    name=norm,
                    ecosystem="pypi",
                    category="library",
                    version_spec=spec,
                    repo_name=manifest.repo_name,
                    source_file=manifest.file_rel_path,
                )
            )
        return tuple(facts)


class PackageJsonParser:
    """Parse Node.js `package.json` dependencies, devDependencies, and engines."""

    @property
    def parser_id(self) -> str:
        """Return parser identifier."""
        return "package-json"

    def can_parse(self, file_rel_path: str) -> bool:
        """Match `package.json`."""
        return _filename(file_rel_path) == "package.json"

    def parse(self, manifest: RawManifestFile) -> tuple[DependencyFact, ...]:
        """Extract npm runtime engines and dependencies."""
        try:
            data = json.loads(manifest.content)
        except json.JSONDecodeError:
            return ()
        if not isinstance(data, dict):
            return ()
        facts: list[DependencyFact] = []
        engines = data.get("engines")
        if isinstance(engines, dict):
            for rt, ver in sorted(engines.items()):
                if isinstance(ver, str):
                    facts.append(
                        DependencyFact(
                            purl=f"pkg:asdf/{rt.lower()}@{ver}",
                            name=rt.lower(),
                            ecosystem="asdf",
                            category="runtime",
                            version_spec=ver,
                            repo_name=manifest.repo_name,
                            source_file=manifest.file_rel_path,
                        )
                    )
        for section, cat in (("dependencies", "framework"), ("devDependencies", "ci-tool")):
            deps = data.get(section)
            if not isinstance(deps, dict):
                continue
            for pkg, ver in sorted(deps.items()):
                if not isinstance(ver, str):
                    continue
                eff_cat = (
                    "framework"
                    if (section == "dependencies" and pkg in ("react", "react-dom", "next", "tailwindcss"))
                    else ("library" if section == "dependencies" else cat)
                )
                facts.append(
                    DependencyFact(
                        purl=f"pkg:npm/{pkg}@{ver}",
                        name=pkg,
                        ecosystem="npm",
                        category=eff_cat,
                        version_spec=ver,
                        repo_name=manifest.repo_name,
                        source_file=manifest.file_rel_path,
                    )
                )
        return tuple(facts)


class GradleKtsParser:
    """Parse `build.gradle.kts` and `build.gradle` plugins and Maven coordinates."""

    @property
    def parser_id(self) -> str:
        """Return parser identifier."""
        return "gradle-kts"

    def can_parse(self, file_rel_path: str) -> bool:
        """Match `build.gradle.kts` or `build.gradle`."""
        return _filename(file_rel_path) in ("build.gradle.kts", "build.gradle")

    def parse(self, manifest: RawManifestFile) -> tuple[DependencyFact, ...]:
        """Extract Gradle plugins and declared Maven group:artifact coordinates."""
        facts: list[DependencyFact] = []
        seen: set[str] = set()
        for m in _GRADLE_PLUGIN_RE.finditer(manifest.content):
            pid, ver = m.group(1), (m.group(2) or "managed").strip()
            if pid in ("java", "application", "jacoco", "checkstyle"):
                continue
            key = f"plugin:{pid}:{ver}"
            if key in seen:
                continue
            seen.add(key)
            cat = "framework" if "springframework" in pid or "kotlin" in pid else "ci-tool"
            facts.append(
                DependencyFact(
                    purl=f"pkg:maven/{pid}/{pid}@{ver}" if ver != "managed" else f"pkg:maven/{pid}/{pid}",
                    name=pid,
                    ecosystem="maven",
                    category=cat,
                    version_spec=ver,
                    repo_name=manifest.repo_name,
                    source_file=manifest.file_rel_path,
                )
            )
        for m in _GRADLE_COORD_RE.finditer(manifest.content):
            group, artifact, ver_raw = m.group(1), m.group(2), m.group(3)
            ver = ver_raw.strip() if ver_raw else "bom-managed"
            key = f"{group}:{artifact}:{ver}"
            if key in seen:
                continue
            seen.add(key)
            cat = "framework" if group.startswith("org.springframework") else "library"
            purl = f"pkg:maven/{group}/{artifact}@{ver}" if ver != "bom-managed" else f"pkg:maven/{group}/{artifact}"
            facts.append(
                DependencyFact(
                    purl=purl,
                    name=f"{group}:{artifact}",
                    ecosystem="maven",
                    category=cat,
                    version_spec=ver,
                    repo_name=manifest.repo_name,
                    source_file=manifest.file_rel_path,
                )
            )
        return tuple(facts)


class CMakeMakefileParser:
    """Parse `CMakeLists.txt` and `Makefile` for native C/C++/eBPF library dependencies."""

    @property
    def parser_id(self) -> str:
        """Return parser identifier."""
        return "cmake-makefile"

    def can_parse(self, file_rel_path: str) -> bool:
        """Match `CMakeLists.txt` or `Makefile`."""
        return _filename(file_rel_path) in ("CMakeLists.txt", "Makefile")

    def parse(self, manifest: RawManifestFile) -> tuple[DependencyFact, ...]:
        """Extract CMake find_package/FetchContent and Makefile `-l<lib>` flags."""
        facts: list[DependencyFact] = []
        seen: set[str] = set()
        fn = _filename(manifest.file_rel_path)
        if fn == "CMakeLists.txt":
            for m in _CMAKE_FIND_RE.finditer(manifest.content):
                pkg, ver = m.group(1), (m.group(2) or "system").strip()
                low = pkg.lower()
                if low in seen:
                    continue
                seen.add(low)
                facts.append(
                    DependencyFact(
                        purl=f"pkg:cpp/{low}@{ver}" if ver != "system" else f"pkg:cpp/{low}",
                        name=pkg,
                        ecosystem="cpp",
                        category="library",
                        version_spec=ver,
                        repo_name=manifest.repo_name,
                        source_file=manifest.file_rel_path,
                    )
                )
            for m in _CMAKE_FETCH_RE.finditer(manifest.content):
                pkg = m.group(1)
                low = pkg.lower()
                if low in seen:
                    continue
                seen.add(low)
                facts.append(
                    DependencyFact(
                        purl=f"pkg:cpp/{low}",
                        name=pkg,
                        ecosystem="cpp",
                        category="library",
                        version_spec="fetchcontent",
                        repo_name=manifest.repo_name,
                        source_file=manifest.file_rel_path,
                    )
                )
        else:
            for m in _MAKE_LIB_RE.finditer(manifest.content):
                lib = f"lib{m.group(1).lower()}"
                if lib in seen:
                    continue
                seen.add(lib)
                facts.append(
                    DependencyFact(
                        purl=f"pkg:cpp/{lib}",
                        name=lib,
                        ecosystem="cpp",
                        category="library",
                        version_spec="system",
                        repo_name=manifest.repo_name,
                        source_file=manifest.file_rel_path,
                    )
                )
        return tuple(facts)


class ContainerParser:
    """Parse `Dockerfile` and `docker-compose.yml` / `compose.yaml` OCI container images."""

    @property
    def parser_id(self) -> str:
        """Return parser identifier."""
        return "container"

    def can_parse(self, file_rel_path: str) -> bool:
        """Match Dockerfile and Compose files."""
        return _filename(file_rel_path) in ("Dockerfile", "docker-compose.yml", "docker-compose.yaml", "compose.yml", "compose.yaml")

    def parse(self, manifest: RawManifestFile) -> tuple[DependencyFact, ...]:
        """Extract base images and service images into `pkg:oci/<image>@<tag>` facts."""
        facts: list[DependencyFact] = []
        seen: set[str] = set()
        fn = _filename(manifest.file_rel_path)
        stage_aliases: set[str] = set()

        if fn == "Dockerfile":
            for raw_line in manifest.content.splitlines():
                m = _DOCKER_FROM_RE.match(raw_line)
                if not m:
                    continue
                img_ref = m.group(1).strip()
                alias = m.group(2)
                if alias:
                    stage_aliases.add(alias.strip().lower())
                if img_ref.lower() == "scratch" or img_ref.lower() in stage_aliases or "$" in img_ref:
                    continue
                name, _, tag = img_ref.partition(":")
                tag = tag or "latest"
                key = f"{name}:{tag}"
                if key in seen:
                    continue
                seen.add(key)
                facts.append(
                    DependencyFact(
                        purl=f"pkg:oci/{name.lower()}@{tag}",
                        name=name,
                        ecosystem="oci",
                        category="container",
                        version_spec=tag,
                        repo_name=manifest.repo_name,
                        source_file=manifest.file_rel_path,
                    )
                )
        else:
            for raw_line in manifest.content.splitlines():
                m = _COMPOSE_IMAGE_RE.match(raw_line)
                if not m:
                    continue
                img_ref = m.group(1).strip()
                if "$" in img_ref:
                    continue
                name, _, tag = img_ref.partition(":")
                tag = tag or "latest"
                key = f"{name}:{tag}"
                if key in seen:
                    continue
                seen.add(key)
                facts.append(
                    DependencyFact(
                        purl=f"pkg:oci/{name.lower()}@{tag}",
                        name=name,
                        ecosystem="oci",
                        category="container",
                        version_spec=tag,
                        repo_name=manifest.repo_name,
                        source_file=manifest.file_rel_path,
                    )
                )
        return tuple(facts)


class TerraformParser:
    """Parse Terraform `versions.tf` and `providers.tf` runtime and provider constraints."""

    @property
    def parser_id(self) -> str:
        """Return parser identifier."""
        return "terraform"

    def can_parse(self, file_rel_path: str) -> bool:
        """Match `versions.tf` or `providers.tf`."""
        return _filename(file_rel_path) in ("versions.tf", "providers.tf")

    def parse(self, manifest: RawManifestFile) -> tuple[DependencyFact, ...]:
        """Extract Terraform required_version and required_providers sources."""
        facts: list[DependencyFact] = []
        m_tf = _TF_REQ_VER_RE.search(manifest.content)
        if m_tf:
            ver = m_tf.group(1).strip()
            facts.append(
                DependencyFact(
                    purl=f"pkg:terraform/hashicorp/terraform@{ver}",
                    name="terraform",
                    ecosystem="terraform",
                    category="infra",
                    version_spec=ver,
                    repo_name=manifest.repo_name,
                    source_file=manifest.file_rel_path,
                )
            )
        for m in _TF_PROVIDER_BLOCK_RE.finditer(manifest.content):
            source = m.group(2).strip().lower()
            ver = (m.group(3) or "unspecified").strip()
            facts.append(
                DependencyFact(
                    purl=f"pkg:terraform/{source}@{ver}" if ver != "unspecified" else f"pkg:terraform/{source}",
                    name=source,
                    ecosystem="terraform",
                    category="infra",
                    version_spec=ver,
                    repo_name=manifest.repo_name,
                    source_file=manifest.file_rel_path,
                )
            )
        return tuple(facts)


class GitHubWorkflowParser:
    """Parse `.github/workflows/*.yml` for pinned Actions and CI Python tool installs."""

    @property
    def parser_id(self) -> str:
        """Return parser identifier."""
        return "github-workflows"

    def can_parse(self, file_rel_path: str) -> bool:
        """Match `.github/workflows/*.yml` and `.yaml`."""
        norm = file_rel_path.replace("\\", "/")
        return norm.startswith(".github/workflows/") and norm.endswith((".yml", ".yaml"))

    def parse(self, manifest: RawManifestFile) -> tuple[DependencyFact, ...]:
        """Extract GitHub Actions `uses:` references and pip/uv/uvx/pipx CI tool installs."""
        facts: list[DependencyFact] = []
        seen: set[str] = set()
        # Join backslash-continued shell lines so multi-line pip install \ blocks are never truncated
        joined_content = re.sub(r"\\\r?\n[ \t]*", " ", manifest.content)
        for raw_line in joined_content.splitlines():
            if raw_line.lstrip().startswith("#"):
                continue
            for m in _GHA_USES_RE.finditer(raw_line):
                owner, repo, ref, tag_comment = m.group(1), m.group(2), m.group(3), m.group(4)
                ver = f"{tag_comment} ({ref[:7]})" if (tag_comment and len(ref) == 40) else ref
                key = f"gha:{owner.lower()}/{repo.lower()}:{ver}"
                if key not in seen:
                    seen.add(key)
                    facts.append(
                        DependencyFact(
                            purl=f"pkg:github/{owner.lower()}/{repo.lower()}@{ver}",
                            name=f"{owner}/{repo}",
                            ecosystem="github",
                            category="ci-tool",
                            version_spec=ver,
                            repo_name=manifest.repo_name,
                            source_file=manifest.file_rel_path,
                            source_url=f"https://github.com/{owner}/{repo}",
                        )
                    )
            for m_pip in _GHA_PIP_INSTALL_RE.finditer(raw_line):
                snippet = m_pip.group(0)
                try:
                    lexer = shlex.shlex(snippet, posix=True, punctuation_chars=";&|")
                    lexer.whitespace_split = True
                    lexer.commenters = "#"
                    tokens = list(lexer)
                except ValueError:
                    tokens = snippet.split()
                self._consume_pip_tokens(tokens, manifest, facts, seen)
        return tuple(facts)

    def _consume_pip_tokens(
        self,
        tokens: Sequence[str],
        manifest: RawManifestFile,
        facts: list[DependencyFact],
        seen: set[str],
    ) -> None:
        # Advance past tool prefix (pip/pip3/uv pip/uv tool/uvx/pipx + install/run)
        idx = 0
        while idx < len(tokens) and tokens[idx] in ("pip", "pip3", "uv", "uvx", "pipx", "tool", "install", "run"):
            idx += 1
        skip_next = False
        for tok in tokens[idx:]:
            if tok in _GHA_SHELL_STOP:
                break
            if skip_next:
                skip_next = False
                continue
            if tok in _GHA_OPT_WITH_ARG:
                skip_next = True
                continue
            if tok.startswith(("-", ".")) or "/" in tok or tok.endswith((".whl", ".tar.gz")):
                continue
            m_spec = _PEP508_RE.match(tok)
            if not m_spec:
                continue
            norm = _norm_pypi(m_spec.group(1))
            ver = (m_spec.group(2) or "ci-latest").strip().lstrip("=") or "ci-latest"
            if not norm or norm in seen:
                continue
            seen.add(norm)
            facts.append(
                DependencyFact(
                    purl=f"pkg:pypi/{norm}@{ver}" if ver != "ci-latest" else f"pkg:pypi/{norm}",
                    name=norm,
                    ecosystem="pypi",
                    category="ci-tool",
                    version_spec=ver,
                    repo_name=manifest.repo_name,
                    source_file=manifest.file_rel_path,
                )
            )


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


def build_default_registry() -> ParserRegistry:
    """Create the default 10-ecosystem parser registry."""
    return ParserRegistry(
        (
            ToolVersionsParser(),
            ToolsTsvParser(),
            PyprojectParser(),
            RequirementsParser(),
            PackageJsonParser(),
            GradleKtsParser(),
            CMakeMakefileParser(),
            ContainerParser(),
            TerraformParser(),
            GitHubWorkflowParser(),
        )
    )
