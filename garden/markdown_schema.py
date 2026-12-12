# ---
# title: garden-markdown-schema
# description: 10종 마크다운 문서 스키마·린터·스캐폴더 하위 호환 파사드(garden.markdown 위임)
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] 기존 호출자(cli·stack·tests)의 `garden.markdown_schema` import 경로를 깨뜨리지 않고
#   실제 구현을 FCIS 기반 `garden.markdown` 도메인 서브패키지로 위임한다.
# [동작] 입력: 기존 공개 심볼 import → 처리: `garden.markdown` 공개 API를 그대로 재노출 →
#   출력: 100% 하위 호환 스키마·검증·스캐폴더 심볼.
# [확인] tests/test_markdown_schema.py·test_properties.py·ruff 통과로 확인.
# [한계] 얇은 호환 파사드이며 신규 코드는 `garden.markdown` 서브패키지를 직접 참조한다.
"""Backward-compatibility facade re-exporting `garden.markdown` public API."""

from __future__ import annotations

from garden.markdown import (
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
    next_todo_number,
    normalize_slug,
    parse_frontmatter,
    scaffold_markdown_document,
    validate_github_rendering_only,
    validate_hygiene,
    validate_iso_date,
    validate_markdown_document,
    validate_repository_markdown,
)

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
    "validate_github_rendering_only",
    "validate_hygiene",
    "validate_iso_date",
    "validate_markdown_document",
    "validate_repository_markdown",
]
