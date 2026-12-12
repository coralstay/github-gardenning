# ---
# title: garden-markdown-lint-core
# description: 10종 마크다운 문서 프론트매터·필수 H2 섹션 스키마 검증 순수 코어
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] 마크다운 문서 1건의 스키마·필수 프론트매터·필수 H2 섹션 검증 로직을 I/O 없는 순수
#   함수로 분리해 단위·속성·변이 테스트에서 결정론적으로 재사용한다.
# [동작] 입력: 상대 경로·마크다운 텍스트·컷오프 일자 → 처리: 문서 분류, 프론트매터 공통·유형별
#   필드 검증, 위생·필수 H2 섹션 검증 → 출력: SchemaViolation 목록.
# [확인] tests/test_markdown_schema.py·test_properties.py·ruff C901<=10/E501<=99 통과로 확인.
# [한계] 단일 문자열 입력만 검증하며 디스크 순회는 garden/markdown/repo_check.py가 담당한다.
"""Pure functional schema validator for single 10-type Markdown documents."""

from __future__ import annotations

from garden.markdown.frontmatter import (
    DATED_ROOT_RE,
    REQUIRED_H2_PATTERNS,
    STATUS_ENUMS,
    STRICT_SCHEMA_SINCE,
    TECH_STACK_CATEGORIES,
    TECH_STACK_RADAR_RINGS,
    TODO_CARD_RE,
    TODO_PRIORITIES,
    SchemaViolation,
    classify_document,
    parse_frontmatter,
    validate_iso_date,
)
from garden.markdown.lint_hygiene import validate_hygiene

_SCALAR_FRONTMATTER_KEYS: tuple[str, ...] = (
    "doc_type",
    "title",
    "status",
    "created_date",
    "updated_date",
    "owner",
    "id",
    "priority",
    "target_repo",
    "name",
    "category",
    "radar_ring",
    "docs_url",
    "github_url",
)
_DATED_DOC_TYPES: frozenset[str] = frozenset({"decision", "note", "prompt", "retrospective"})


def _meta_non_empty(meta: dict[str, str | list[str]], key: str) -> bool:
    val = meta.get(key)
    if isinstance(val, list):
        return any(bool(item.strip()) for item in val)
    if isinstance(val, str):
        return bool(val.strip())
    return False


def _validate_frontmatter_dates(
    norm: str,
    meta: dict[str, str | list[str]],
) -> tuple[list[SchemaViolation], str | list[str] | None, bool]:
    violations: list[SchemaViolation] = []
    created = meta.get("created_date")
    updated = meta.get("updated_date")
    created_ok = isinstance(created, str) and validate_iso_date(created)
    updated_ok = isinstance(updated, str) and validate_iso_date(updated)
    if _meta_non_empty(meta, "created_date") and not created_ok:
        msg = f"invalid `created_date`: {created!r} (use YYYY-MM-DD)"
        violations.append(SchemaViolation(norm, 1, "fm.date", msg))
    if _meta_non_empty(meta, "updated_date") and not updated_ok:
        msg = f"invalid `updated_date`: {updated!r} (use YYYY-MM-DD)"
        violations.append(SchemaViolation(norm, 1, "fm.date", msg))
    if (
        created_ok
        and updated_ok
        and isinstance(created, str)
        and isinstance(updated, str)
        and updated < created
    ):
        msg = f"`updated_date` ({updated}) cannot precede `created_date` ({created})"
        violations.append(SchemaViolation(norm, 1, "fm.date_order", msg))
    return violations, created, created_ok


def _validate_common_frontmatter(
    norm: str,
    doc_type: str,
    meta: dict[str, str | list[str]],
) -> tuple[list[SchemaViolation], str | list[str] | None, bool]:
    violations: list[SchemaViolation] = []
    declared_type = meta.get("doc_type")
    if declared_type != doc_type:
        msg = f"expected `doc_type: {doc_type}`, found {declared_type!r}"
        violations.append(SchemaViolation(norm, 1, "fm.doc_type", msg))

    for sk in _SCALAR_FRONTMATTER_KEYS:
        if sk in meta and isinstance(meta[sk], list):
            msg = f"frontmatter key `{sk}` must be a scalar string, not a list"
            violations.append(SchemaViolation(norm, 1, "fm.type", msg))

    for req_key in ("title", "status", "created_date", "updated_date"):
        if not _meta_non_empty(meta, req_key):
            msg = f"missing required frontmatter key `{req_key}`"
            violations.append(SchemaViolation(norm, 1, "fm.required", msg))

    status_val = meta.get("status")
    allowed_statuses = STATUS_ENUMS.get(doc_type, frozenset())
    if isinstance(status_val, str) and status_val and status_val not in allowed_statuses:
        allowed_str = ", ".join(sorted(allowed_statuses))
        msg = f"invalid status `{status_val}` (allowed: {allowed_str})"
        violations.append(SchemaViolation(norm, 1, "fm.status", msg))

    date_v, created, created_ok = _validate_frontmatter_dates(norm, meta)
    violations.extend(date_v)
    return violations, created, created_ok


def _validate_tech_stack_frontmatter(
    norm: str,
    meta: dict[str, str | list[str]],
) -> list[SchemaViolation]:
    violations: list[SchemaViolation] = []
    if not (_meta_non_empty(meta, "purls") or _meta_non_empty(meta, "purl")):
        msg = "missing required frontmatter key `purls` (or `purl`)"
        violations.append(SchemaViolation(norm, 1, "fm.required", msg))
    for req_key in ("name", "category", "radar_ring", "docs_url"):
        if not _meta_non_empty(meta, req_key):
            msg = f"missing required frontmatter key `{req_key}`"
            violations.append(SchemaViolation(norm, 1, "fm.required", msg))
    ring = meta.get("radar_ring")
    if isinstance(ring, str) and ring and ring not in TECH_STACK_RADAR_RINGS:
        msg = f"invalid radar_ring `{ring}` (allowed: adopt, trial, assess, hold)"
        violations.append(SchemaViolation(norm, 1, "fm.radar_ring", msg))
    cat = meta.get("category")
    if isinstance(cat, str) and cat and cat not in TECH_STACK_CATEGORIES:
        allowed_cats = ", ".join(sorted(TECH_STACK_CATEGORIES))
        msg = f"invalid category `{cat}` (allowed: {allowed_cats})"
        violations.append(SchemaViolation(norm, 1, "fm.category", msg))
    for url_key in ("docs_url", "github_url"):
        uval = meta.get(url_key)
        if isinstance(uval, str) and uval and not uval.startswith(("http://", "https://")):
            msg = f"`{url_key}` must start with https:// (got {uval!r})"
            violations.append(SchemaViolation(norm, 1, "fm.url", msg))
    return violations


def _validate_dated_frontmatter(
    norm: str,
    meta: dict[str, str | list[str]],
    *,
    created: str | list[str] | None,
    created_ok: bool,
) -> list[SchemaViolation]:
    violations: list[SchemaViolation] = []
    if not _meta_non_empty(meta, "target_repos"):
        msg = "missing required frontmatter key `target_repos`"
        violations.append(SchemaViolation(norm, 1, "fm.required", msg))
    m_dated = DATED_ROOT_RE.match(norm)
    if m_dated and created_ok and isinstance(created, str) and m_dated.group(1) != created:
        msg = f"filename date `{m_dated.group(1)}` does not match `created_date` (`{created}`)"
        violations.append(SchemaViolation(norm, 1, "fm.filename_date", msg))
    return violations


def _validate_todo_frontmatter(
    norm: str,
    meta: dict[str, str | list[str]],
) -> list[SchemaViolation]:
    violations: list[SchemaViolation] = []
    for req_key in ("id", "priority", "owner", "target_repo"):
        if not _meta_non_empty(meta, req_key):
            msg = f"missing required frontmatter key `{req_key}`"
            violations.append(SchemaViolation(norm, 1, "fm.required", msg))
    m_todo = TODO_CARD_RE.match(norm)
    if m_todo:
        expected_id = f"TODO-{m_todo.group(1)}"
        if meta.get("id") != expected_id:
            msg = f"expected `id: {expected_id}`, found {meta.get('id')!r}"
            violations.append(SchemaViolation(norm, 1, "fm.todo_id", msg))
    prio = meta.get("priority")
    if isinstance(prio, str) and prio and prio not in TODO_PRIORITIES:
        msg = f"invalid priority `{prio}` (allowed: high, medium, low)"
        violations.append(SchemaViolation(norm, 1, "fm.priority", msg))
    return violations


def _validate_type_frontmatter(
    norm: str,
    doc_type: str,
    meta: dict[str, str | list[str]],
    *,
    created: str | list[str] | None,
    created_ok: bool,
) -> list[SchemaViolation]:
    if doc_type in _DATED_DOC_TYPES:
        return _validate_dated_frontmatter(norm, meta, created=created, created_ok=created_ok)
    if doc_type == "runbook":
        if not _meta_non_empty(meta, "owner"):
            msg = "missing required frontmatter key `owner`"
            return [SchemaViolation(norm, 1, "fm.required", msg)]
        return []
    if doc_type == "tech-stack":
        return _validate_tech_stack_frontmatter(norm, meta)
    if doc_type == "todo":
        return _validate_todo_frontmatter(norm, meta)
    return []


def _validate_required_sections(
    norm: str,
    doc_type: str,
    body_start_line: int,
    h2_headings: list[str],
    has_table: bool,
) -> list[SchemaViolation]:
    violations: list[SchemaViolation] = []
    for label, pattern in REQUIRED_H2_PATTERNS.get(doc_type, ()):
        if not any(pattern.search(h) for h in h2_headings):
            msg = f"`{doc_type}` document is missing required H2 section matching {label}"
            violations.append(SchemaViolation(norm, body_start_line, "md.required_section", msg))
    if doc_type == "reference":
        if not h2_headings:
            msg = "`reference` requires at least 1 H2"
            violations.append(SchemaViolation(norm, body_start_line, "md.required_section", msg))
        if not has_table:
            msg = "`reference` document must contain at least one Markdown reference table"
            violations.append(SchemaViolation(norm, body_start_line, "md.reference_table", msg))
    return violations


def validate_markdown_document(
    rel_path: str,
    text: str,
    *,
    strict_since: str = STRICT_SCHEMA_SINCE,
) -> list[SchemaViolation]:
    """Validate one Markdown file against its 10-type schema and common hygiene rules."""
    norm = rel_path.replace("\\", "/").lstrip("./")
    doc_type = classify_document(norm, strict_since=strict_since)

    meta, body_start_line, fm_errors = parse_frontmatter(text)
    if (
        norm.startswith("prompt-methods/")
        and meta is not None
        and meta.get("doc_type") == "prompt"
    ):
        doc_type = "prompt"
    if doc_type == "snapshot":
        return []

    violations = [SchemaViolation(norm, 1, "fm.syntax", err) for err in fm_errors]
    if doc_type == "living":
        hygiene_v, _, _ = validate_hygiene(norm, text, body_start_line)
        violations.extend(hygiene_v)
        return violations

    if meta is None:
        msg = (
            f"`{doc_type}` document requires YAML frontmatter "
            f"(generate with `garden new {doc_type} <slug>`)"
        )
        violations.append(SchemaViolation(norm, 1, "fm.missing", msg))
        hygiene_v, _, _ = validate_hygiene(norm, text, 1)
        violations.extend(hygiene_v)
        return violations

    common_v, created, created_ok = _validate_common_frontmatter(norm, doc_type, meta)
    violations.extend(common_v)
    violations.extend(
        _validate_type_frontmatter(norm, doc_type, meta, created=created, created_ok=created_ok)
    )
    hygiene_v, h2_headings, has_table = validate_hygiene(norm, text, body_start_line)
    violations.extend(hygiene_v)
    violations.extend(
        _validate_required_sections(norm, doc_type, body_start_line, h2_headings, has_table)
    )
    return violations
