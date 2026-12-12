# ---
# title: stack-parsers-jvm-native
# description: Gradle(build.gradle*) 및 C/C++/eBPF(CMakeLists.txt·Makefile) 정적 파서
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] JVM Gradle 빌드 파일과 네이티브 C/C++/eBPF 빌드 선언에서 Maven·C++ 의존성을
#   외부 파서 없이 결정론적으로 추출한다.
# [동작] 입력: RawManifestFile → 처리: Gradle 플러그인/좌표 및 CMake/Makefile 정규식 매칭 →
#   출력: tuple[DependencyFact, ...].
# [확인] tests/test_stack.py Gradle/CMake/Makefile 단위 테스트로 확인.
# [한계] 동적 Gradle 변수 보간이나 조건부 CMake 분기 계산은 정적 선언 범위 밖이다.
"""Gradle (`build.gradle*`) and C/C++/eBPF (`CMakeLists.txt`, `Makefile`) manifest parsers."""

from __future__ import annotations

import re

from stack.domain import DependencyFact, RawManifestFile
from stack.parsers.common import filename

_GRADLE_COORD_RE = re.compile(
    r"(?:implementation|api|runtimeOnly|compileOnly|testImplementation|"
    r"testRuntimeOnly|annotationProcessor|kapt)\s*\(\s*"
    r"""["']([A-Za-z0-9_.-]+):([A-Za-z0-9_.-]+)(?::([^"'$]+))?["']\s*\)"""
)
_GRADLE_PLUGIN_RE = re.compile(
    r"""id\s*\(\s*["']([A-Za-z0-9_.-]+)["']\s*\)(?:\s*version\s*["']([^"']+)["'])?"""
)
_CMAKE_FIND_RE = re.compile(
    r"find_package\s*\(\s*([A-Za-z0-9_+-]+)(?:\s+([0-9][0-9.]*))?",
    re.IGNORECASE,
)
_CMAKE_FETCH_RE = re.compile(
    r"FetchContent_Declare\s*\(\s*([A-Za-z0-9_+-]+)",
    re.IGNORECASE,
)
_MAKE_LIB_RE = re.compile(r"(?:^|\s)-l(bpf|elf|z|pthread|ssl|crypto|curl|sqlite3)\b")
_BUILTIN_GRADLE_PLUGINS: frozenset[str] = frozenset(
    {"java", "application", "jacoco", "checkstyle"}
)


def _parse_gradle_plugins(
    manifest: RawManifestFile,
    seen: set[str],
) -> list[DependencyFact]:
    out: list[DependencyFact] = []
    for m in _GRADLE_PLUGIN_RE.finditer(manifest.content):
        pid, ver = m.group(1), (m.group(2) or "managed").strip()
        if pid in _BUILTIN_GRADLE_PLUGINS:
            continue
        key = f"plugin:{pid}:{ver}"
        if key in seen:
            continue
        seen.add(key)
        cat = "framework" if ("springframework" in pid or "kotlin" in pid) else "ci-tool"
        purl = f"pkg:maven/{pid}/{pid}@{ver}" if ver != "managed" else f"pkg:maven/{pid}/{pid}"
        out.append(
            DependencyFact(
                purl=purl,
                name=pid,
                ecosystem="maven",
                category=cat,
                version_spec=ver,
                repo_name=manifest.repo_name,
                source_file=manifest.file_rel_path,
            )
        )
    return out


def _parse_gradle_coords(
    manifest: RawManifestFile,
    seen: set[str],
) -> list[DependencyFact]:
    out: list[DependencyFact] = []
    for m in _GRADLE_COORD_RE.finditer(manifest.content):
        group, artifact, ver_raw = m.group(1), m.group(2), m.group(3)
        ver = ver_raw.strip() if ver_raw else "bom-managed"
        key = f"{group}:{artifact}:{ver}"
        if key in seen:
            continue
        seen.add(key)
        cat = "framework" if group.startswith("org.springframework") else "library"
        purl = (
            f"pkg:maven/{group}/{artifact}@{ver}"
            if ver != "bom-managed"
            else f"pkg:maven/{group}/{artifact}"
        )
        out.append(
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
    return out


class GradleKtsParser:
    """Parse `build.gradle.kts` and `build.gradle` plugins and Maven coordinates."""

    @property
    def parser_id(self) -> str:
        """Return parser identifier."""
        return "gradle-kts"

    def can_parse(self, file_rel_path: str) -> bool:
        """Match `build.gradle.kts` or `build.gradle`."""
        return filename(file_rel_path) in ("build.gradle.kts", "build.gradle")

    def parse(self, manifest: RawManifestFile) -> tuple[DependencyFact, ...]:
        """Extract Gradle plugins and declared Maven group:artifact coordinates."""
        seen: set[str] = set()
        facts = _parse_gradle_plugins(manifest, seen)
        facts.extend(_parse_gradle_coords(manifest, seen))
        return tuple(facts)


def _parse_cmake_find(manifest: RawManifestFile, seen: set[str]) -> list[DependencyFact]:
    out: list[DependencyFact] = []
    for m in _CMAKE_FIND_RE.finditer(manifest.content):
        pkg, ver = m.group(1), (m.group(2) or "system").strip()
        low = pkg.lower()
        if low in seen:
            continue
        seen.add(low)
        purl = f"pkg:cpp/{low}@{ver}" if ver != "system" else f"pkg:cpp/{low}"
        out.append(
            DependencyFact(
                purl=purl,
                name=pkg,
                ecosystem="cpp",
                category="library",
                version_spec=ver,
                repo_name=manifest.repo_name,
                source_file=manifest.file_rel_path,
            )
        )
    return out


def _parse_cmake_fetch(manifest: RawManifestFile, seen: set[str]) -> list[DependencyFact]:
    out: list[DependencyFact] = []
    for m in _CMAKE_FETCH_RE.finditer(manifest.content):
        pkg = m.group(1)
        low = pkg.lower()
        if low in seen:
            continue
        seen.add(low)
        out.append(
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
    return out


def _parse_makefile(manifest: RawManifestFile, seen: set[str]) -> list[DependencyFact]:
    out: list[DependencyFact] = []
    for m in _MAKE_LIB_RE.finditer(manifest.content):
        lib = f"lib{m.group(1).lower()}"
        if lib in seen:
            continue
        seen.add(lib)
        out.append(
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
    return out


class CMakeMakefileParser:
    """Parse `CMakeLists.txt` and `Makefile` for native C/C++/eBPF library dependencies."""

    @property
    def parser_id(self) -> str:
        """Return parser identifier."""
        return "cmake-makefile"

    def can_parse(self, file_rel_path: str) -> bool:
        """Match `CMakeLists.txt` or `Makefile`."""
        return filename(file_rel_path) in ("CMakeLists.txt", "Makefile")

    def parse(self, manifest: RawManifestFile) -> tuple[DependencyFact, ...]:
        """Extract CMake find_package/FetchContent and Makefile `-l<lib>` flags."""
        seen: set[str] = set()
        if filename(manifest.file_rel_path) == "CMakeLists.txt":
            facts = _parse_cmake_find(manifest, seen)
            facts.extend(_parse_cmake_fetch(manifest, seen))
            return tuple(facts)
        return tuple(_parse_makefile(manifest, seen))
