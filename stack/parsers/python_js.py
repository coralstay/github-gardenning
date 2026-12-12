# ---
# title: stack-parsers-python-js
# description: Python(pyproject.toml·requirements*.txt) 및 Node.js(package.json) 정적 파서
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] Python 3.9+ 환경에서 외부 TOML 라이브러리 없이 pyproject.toml·requirements.txt·
#   package.json의 런타임과 의존성을 결정론적으로 추출한다.
# [동작] 입력: RawManifestFile → 처리: 순수 정규식·JSON 파싱으로 PEP 508·npm 좌표 추출 →
#   출력: tuple[DependencyFact, ...].
# [확인] tests/test_stack.py Python/JS 파서 및 PEP 508 extras 회귀 테스트로 확인.
# [한계] 동적 임포트, 조건부 마커 평가, lockfile 전이 의존성 트리는 정적 선언 범위 밖이다.
"""Python (`pyproject.toml`, `requirements*.txt`) and Node.js (`package.json`) parsers."""

from __future__ import annotations

import json
import re
from collections.abc import Sequence
from typing import ClassVar

from stack.domain import DependencyFact, RawManifestFile
from stack.parsers.common import PEP508_RE, bracket_balance, filename, make_pypi_fact

_QUOTED_RE = re.compile(r"""["']([^"']+)["']""")
_FRAMEWORK_NPM_PKGS: frozenset[str] = frozenset({"react", "react-dom", "next", "tailwindcss"})


def _extract_pep508_facts(
    items: Sequence[str],
    category: str,
    manifest: RawManifestFile,
) -> list[DependencyFact]:
    out: list[DependencyFact] = []
    for item in items:
        m = PEP508_RE.match(item)
        if m:
            out.append(make_pypi_fact(m.group(1), m.group(2) or "", category, manifest))
    return out


def _flush_toml_array(
    array_buf: Sequence[str],
    key: str,
    manifest: RawManifestFile,
) -> list[DependencyFact]:
    quoted = _QUOTED_RE.findall(" ".join(array_buf))
    cat = "library" if key == "dependencies" else "ci-tool"
    return _extract_pep508_facts(quoted, cat, manifest)


def _parse_requires_python(stripped: str, manifest: RawManifestFile) -> DependencyFact | None:
    m_py = _QUOTED_RE.search(stripped)
    if not m_py:
        return None
    spec = m_py.group(1).strip()
    return DependencyFact(
        purl=f"pkg:asdf/python@{spec}",
        name="python",
        ecosystem="asdf",
        category="runtime",
        version_spec=spec,
        repo_name=manifest.repo_name,
        source_file=manifest.file_rel_path,
    )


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
        return filename(file_rel_path) == "pyproject.toml"

    def _tool_fact(
        self,
        section: str,
        seen_tools: set[str],
        manifest: RawManifestFile,
    ) -> DependencyFact | None:
        if not section.startswith("tool."):
            return None
        tool_name = section.split(".", 2)[1].strip().lower()
        if tool_name not in self._KNOWN_TOOLS or tool_name in seen_tools:
            return None
        seen_tools.add(tool_name)
        return DependencyFact(
            purl=f"pkg:pypi/{tool_name}",
            name=tool_name,
            ecosystem="pypi",
            category=self._KNOWN_TOOLS[tool_name],
            version_spec="configured",
            repo_name=manifest.repo_name,
            source_file=manifest.file_rel_path,
        )

    def _handle_assignment(
        self,
        section: str,
        stripped: str,
        manifest: RawManifestFile,
        facts: list[DependencyFact],
    ) -> tuple[str, int, list[str]]:
        if section == "project" and stripped.startswith("requires-python"):
            py_fact = _parse_requires_python(stripped, manifest)
            if py_fact is not None:
                facts.append(py_fact)
            return "", 0, []
        if section not in ("project", "build-system") or "=" not in stripped:
            return "", 0, []
        key_part, _, val_part = stripped.partition("=")
        key, val = key_part.strip(), val_part.strip()
        if key not in ("dependencies", "requires") or not val.startswith("["):
            return "", 0, []
        bal = bracket_balance(val)
        if bal <= 0:
            facts.extend(_flush_toml_array([val], key, manifest))
            return "", 0, []
        return key, bal, [val]

    def parse(self, manifest: RawManifestFile) -> tuple[DependencyFact, ...]:
        """Extract Python floor, PEP 621 dependencies, build requires, and dev tools."""
        facts: list[DependencyFact] = []
        section = ""
        array_key = ""
        array_depth = 0
        array_buf: list[str] = []
        seen_tools: set[str] = set()

        for raw_line in manifest.content.splitlines():
            stripped = raw_line.split("#", 1)[0].strip()
            if not stripped:
                continue
            if stripped.startswith("[") and stripped.endswith("]"):
                section = stripped.strip("[]").strip()
                array_key, array_depth, array_buf = "", 0, []
                tool_fact = self._tool_fact(section, seen_tools, manifest)
                if tool_fact is not None:
                    facts.append(tool_fact)
            elif array_key:
                array_buf.append(stripped)
                array_depth += bracket_balance(stripped)
                if array_depth <= 0:
                    facts.extend(_flush_toml_array(array_buf, array_key, manifest))
                    array_key, array_depth, array_buf = "", 0, []
            else:
                array_key, array_depth, array_buf = self._handle_assignment(
                    section, stripped, manifest, facts
                )
        return tuple(facts)


class RequirementsParser:
    """Parse pip `requirements*.txt` files."""

    @property
    def parser_id(self) -> str:
        """Return parser identifier."""
        return "requirements-txt"

    def can_parse(self, file_rel_path: str) -> bool:
        """Match `requirements.txt` and `requirements-*.txt`."""
        fn = filename(file_rel_path)
        return fn == "requirements.txt" or (fn.startswith("requirements-") and fn.endswith(".txt"))

    def parse(self, manifest: RawManifestFile) -> tuple[DependencyFact, ...]:
        """Extract PyPI package declarations from requirements text."""
        facts: list[DependencyFact] = []
        for raw_line in manifest.content.splitlines():
            line = raw_line.split("#", 1)[0].strip()
            if not line or line.startswith(("-", "http://", "https://", "git+")):
                continue
            m = PEP508_RE.match(line)
            if m:
                facts.append(make_pypi_fact(m.group(1), m.group(2) or "", "library", manifest))
        return tuple(facts)


def _parse_npm_engines(engines: object, manifest: RawManifestFile) -> list[DependencyFact]:
    if not isinstance(engines, dict):
        return []
    out: list[DependencyFact] = []
    for rt, ver in sorted(engines.items()):
        if isinstance(ver, str):
            out.append(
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
    return out


def _parse_npm_deps(
    deps: object,
    section: str,
    default_cat: str,
    manifest: RawManifestFile,
) -> list[DependencyFact]:
    if not isinstance(deps, dict):
        return []
    out: list[DependencyFact] = []
    for pkg, ver in sorted(deps.items()):
        if not isinstance(ver, str):
            continue
        if section == "dependencies":
            eff_cat = "framework" if pkg in _FRAMEWORK_NPM_PKGS else "library"
        else:
            eff_cat = default_cat
        out.append(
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
    return out


class PackageJsonParser:
    """Parse Node.js `package.json` dependencies, devDependencies, and engines."""

    @property
    def parser_id(self) -> str:
        """Return parser identifier."""
        return "package-json"

    def can_parse(self, file_rel_path: str) -> bool:
        """Match `package.json`."""
        return filename(file_rel_path) == "package.json"

    def parse(self, manifest: RawManifestFile) -> tuple[DependencyFact, ...]:
        """Extract npm runtime engines and dependencies."""
        try:
            data = json.loads(manifest.content)
        except json.JSONDecodeError:
            return ()
        if not isinstance(data, dict):
            return ()
        facts = _parse_npm_engines(data.get("engines"), manifest)
        for section, cat in (("dependencies", "framework"), ("devDependencies", "ci-tool")):
            facts.extend(_parse_npm_deps(data.get(section), section, cat, manifest))
        return tuple(facts)
