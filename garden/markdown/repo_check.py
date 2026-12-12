# ---
# title: garden-markdown-repo-check
# description: 저장소 전체 마크다운 파일 수집 및 10종 스키마·스냅샷 GFM 안전성 일괄 검증 셸
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] 디스크 파일 열거·읽기(Imperative Shell)를 순수 스키마 검증 코어(lint_core·lint_hygiene)와
#   분리해 FCIS 경계와 결정론적 테스트 가능성을 보장한다.
# [동작] 입력: garden_dir 경로·strict_since 컷오프 → 처리: *.bak 제외 마크다운 목록 수집 후
#   스냅샷은 GFM 렌더링만, 관리 문서는 전체 스키마 검증 → 출력: MarkdownSchemaReport.
# [확인] tests/test_markdown_schema.py·garden check·ruff C901<=10/E501<=99 통과로 확인.
# [한계] 읽기 전용 로컬 파일 검증만 수행하며 서브프로세스·외부 네트워크는 호출하지 않는다.
"""Imperative shell scanning repository Markdown files through pure schema validators."""

from __future__ import annotations

import pathlib

from garden.markdown.frontmatter import (
    STRICT_SCHEMA_SINCE,
    MarkdownSchemaReport,
    SchemaViolation,
    classify_document,
    parse_frontmatter,
)
from garden.markdown.lint_core import validate_markdown_document
from garden.markdown.lint_hygiene import validate_github_rendering_only

_REPO_MD_SUBDIRS: tuple[str, ...] = (
    "todo",
    "runbooks",
    "ref",
    "prompt-methods",
    "catalog/tech-stack",
    "maps",
)


def _is_governed_md_file(path: pathlib.Path) -> bool:
    return (
        path.is_file()
        and path.suffix.lower() == ".md"
        and not path.name.lower().endswith(".bak")
    )


def _collect_repository_markdown_files(garden_dir: pathlib.Path) -> list[str]:
    candidates: list[str] = [
        p.name
        for p in sorted(garden_dir.iterdir(), key=lambda x: x.name)
        if _is_governed_md_file(p)
    ]
    for sub in _REPO_MD_SUBDIRS:
        sdir = garden_dir / sub
        if not sdir.is_dir():
            continue
        for p in sorted(sdir.iterdir(), key=lambda x: x.name):
            if _is_governed_md_file(p):
                candidates.append(f"{sub}/{p.name}")
    return candidates


def _is_prompt_method_override(rel: str, text: str) -> bool:
    if not rel.startswith("prompt-methods/"):
        return False
    meta, _, _ = parse_frontmatter(text)
    return meta is not None and meta.get("doc_type") == "prompt"


def validate_repository_markdown(
    garden_dir: pathlib.Path,
    *,
    strict_since: str = STRICT_SCHEMA_SINCE,
) -> MarkdownSchemaReport:
    """Validate all governed Markdown files in garden_dir (skipping *.bak and legacy snapshots)."""
    checked: list[str] = []
    skipped_legacy: list[str] = []
    violations: list[SchemaViolation] = []

    for rel in _collect_repository_markdown_files(garden_dir):
        text = (garden_dir / rel).read_text(encoding="utf-8", errors="ignore")
        dtype = classify_document(rel, strict_since=strict_since)
        if dtype == "snapshot" and not _is_prompt_method_override(rel, text):
            skipped_legacy.append(rel)
            violations.extend(validate_github_rendering_only(rel, text))
            continue
        checked.append(rel)
        violations.extend(validate_markdown_document(rel, text, strict_since=strict_since))

    return MarkdownSchemaReport(
        checked_files=tuple(checked),
        skipped_legacy=tuple(skipped_legacy),
        violations=tuple(violations),
    )
