# ---
# title: garden-markdown-package
# description: 10종 마크다운 스키마·프론트매터·GFM 린터·스캐폴더·저장소 검증 도메인 서브패키지
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] 마크다운 스키마·위생 린터·스캐폴더·디스크 검증을 FCIS 경계로 분할한 도메인
#   서브패키지의 단일 공개 진입점을 제공한다.
# [동작] 입력: 패키지 import → 처리: frontmatter·lint_core·lint_hygiene·scaffold·repo_check
#   공개 API 재노출 → 출력: 통일된 10종 마크다운 검증/생성 API.
# [확인] tests/test_markdown_schema.py·test_properties.py·ruff 통과로 확인.
# [한계] 재노출 전용 진입점이며 비즈니스 로직이나 서브프로세스/네트워크 호출은 두지 않는다.
"""Domain subpackage for 10-type Markdown schema parsing, linting, and scaffolding."""

from __future__ import annotations

from garden.markdown.frontmatter import (
    ALL_DOC_TYPES,
    CREATABLE_DOC_TYPES,
    LIVING_DOC_PATHS,
    REQUIRED_H2_PATTERNS,
    STATUS_ENUMS,
    STRICT_SCHEMA_SINCE,
    TECH_STACK_CATEGORIES,
    TECH_STACK_RADAR_RINGS,
    TODO_PRIORITIES,
    MarkdownSchemaReport,
    SchemaViolation,
    classify_document,
    normalize_slug,
    parse_frontmatter,
    validate_iso_date,
)
from garden.markdown.lint_core import validate_markdown_document
from garden.markdown.lint_hygiene import (
    validate_cjk_bold,
    validate_github_math,
    validate_github_rendering_only,
    validate_hygiene,
    validate_pipe_tables,
)
from garden.markdown.repo_check import validate_repository_markdown
from garden.markdown.scaffold import next_todo_number, scaffold_markdown_document

__all__ = [
    "ALL_DOC_TYPES",
    "CREATABLE_DOC_TYPES",
    "LIVING_DOC_PATHS",
    "REQUIRED_H2_PATTERNS",
    "STATUS_ENUMS",
    "STRICT_SCHEMA_SINCE",
    "TECH_STACK_CATEGORIES",
    "TECH_STACK_RADAR_RINGS",
    "TODO_PRIORITIES",
    "MarkdownSchemaReport",
    "SchemaViolation",
    "classify_document",
    "next_todo_number",
    "normalize_slug",
    "parse_frontmatter",
    "scaffold_markdown_document",
    "validate_cjk_bold",
    "validate_github_math",
    "validate_github_rendering_only",
    "validate_hygiene",
    "validate_iso_date",
    "validate_markdown_document",
    "validate_pipe_tables",
    "validate_repository_markdown",
]
