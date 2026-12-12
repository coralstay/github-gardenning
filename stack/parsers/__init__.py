# ---
# title: stack-parsers
# description: 10대 생태계 OCP 정적 파서 플러그인 및 기본 레지스트리 공개 패키지
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] 10종 생태계 파서를 도메인별 서브모듈로 분리하면서도 기존 `from stack.parsers import ...`
#   호출부와 100% 하위 호환을 유지한다.
# [동작] 입력: 없음(패키지 배럴) → 처리: 10종 파서·ParserRegistry·build_default_registry 재공개 →
#   출력: stack.parsers 공개 네임스페이스.
# [확인] tests/test_stack.py 10종 파서 단위 테스트 및 ruff/AST 순수성 검증으로 확인.
# [한계] 실행 시점 동적 의존성이나 전이 트리는 다루지 않으며 정적 선언 파일만 해석한다.
"""Stateless OCP manifest parser subpackage implementing the ManifestParser Protocol."""

from __future__ import annotations

from stack.parsers.common import ParserRegistry, ToolsTsvParser, ToolVersionsParser
from stack.parsers.infra import ContainerParser, GitHubWorkflowParser, TerraformParser
from stack.parsers.jvm_native import CMakeMakefileParser, GradleKtsParser
from stack.parsers.python_js import PackageJsonParser, PyprojectParser, RequirementsParser

__all__ = [
    "CMakeMakefileParser",
    "ContainerParser",
    "GitHubWorkflowParser",
    "GradleKtsParser",
    "PackageJsonParser",
    "ParserRegistry",
    "PyprojectParser",
    "RequirementsParser",
    "TerraformParser",
    "ToolVersionsParser",
    "ToolsTsvParser",
    "build_default_registry",
]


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
