# ---
# title: garden-markdown-schema
# description: 10종 마크다운 문서 분류·YAML 프론트매터·필수 섹션 검증기 및 스캐폴더 통합 파사드
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] 에이전트·세션마다 제각각인 마크다운 형식으로 문서 드리프트가 쌓이는 문제를 로컬 생성(garden new)과
#   로컬·CI 동일 스키마 검증기(lint.markdown_schema)로 원천 차단한다(Docs-as-Code · GM-06).
# [동작] 입력: 마크다운 경로·본문 또는 garden new 인자 → 처리: 10종 문서 분류(L1 2026-12-12 컷오프로 과거
#   6편 보존), YAML 프론트매터·필수 H2 섹션 검증(린터는 markdown_lint, 생성은 markdown_scaffold 위임) →
#   출력: MarkdownSchemaReport 또는 (rel_path, content).
# [확인] tests/test_markdown_schema.py·test_properties.py 생성↔검증 라운드트립 불변식 및 CI 게이트로 확인.
# [한계] 표준 라이브러리 전용 경량 YAML 파서이므로 중첩 객체·멀티라인 블록 스칼라는 지원하지 않는다.
"""Deterministic 10-type Markdown taxonomy, frontmatter schema validator, and scaffolder facade."""

from __future__ import annotations

import pathlib
import re
from dataclasses import dataclass

from garden.markdown_lint import (
    SchemaViolation,
    validate_github_rendering_only,
    validate_hygiene,
)
from garden.markdown_scaffold import (
    CREATABLE_DOC_TYPES,
    TECH_STACK_CATEGORIES,
    TECH_STACK_RADAR_RINGS,
    TODO_PRIORITIES,
    next_todo_number,
    normalize_slug,
    scaffold_markdown_document,
    validate_iso_date,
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
    "validate_markdown_document",
    "validate_repository_markdown",
]

STRICT_SCHEMA_SINCE = "2026-12-12"

ALL_DOC_TYPES: tuple[str, ...] = (
    *CREATABLE_DOC_TYPES,
    "living",
    "snapshot",
)

LIVING_DOC_PATHS: frozenset[str] = frozenset(
    {
        "README.md",
        "METRICS_DESIGN.md",
        "PROJECT_LIMITS_AND_IDEAS.md",
        "CLAUDE_HANDOFF.md",
        "TECH_STACK_CATALOG.md",
        "todo/README.md",
    }
)

STATUS_ENUMS: dict[str, frozenset[str]] = {
    "decision": frozenset({"proposed", "accepted", "superseded", "deprecated"}),
    "note": frozenset({"draft", "active", "archived"}),
    "prompt": frozenset({"draft", "active", "archived"}),
    "retrospective": frozenset({"draft", "active", "archived"}),
    "runbook": frozenset({"draft", "active", "deprecated"}),
    "todo": frozenset({"open", "in_progress", "done", "dropped"}),
    "reference": frozenset({"draft", "active", "archived"}),
    "tech-stack": frozenset({"active", "deprecated", "retired"}),
}

REQUIRED_H2_PATTERNS: dict[str, tuple[tuple[str, re.Pattern[str]], ...]] = {
    "decision": (
        ("Why (왜 필요한가)", re.compile(r"왜|why", re.IGNORECASE)),
        ("How (어떻게 동작하는가)", re.compile(r"어떻게|how", re.IGNORECASE)),
        ("Verify (무엇으로 확인하는가)", re.compile(r"확인|verify", re.IGNORECASE)),
        ("Limit (경계 및 한계)", re.compile(r"한계|경계|limit", re.IGNORECASE)),
    ),
    "note": (
        ("배경/목적 (Context/Overview)", re.compile(r"배경|목적|개요|context|overview|why", re.IGNORECASE)),
        ("근거/조사 (Evidence/Findings)", re.compile(r"근거|조사|관측|실측|evidence|findings", re.IGNORECASE)),
        ("분석/결론 (Analysis/Conclusion)", re.compile(r"분석|결론|요약|시사점|analysis|conclusion|summary", re.IGNORECASE)),
    ),
    "prompt": (
        ("목적/역할 (Purpose/Role)", re.compile(r"목적|역할|role|purpose", re.IGNORECASE)),
        ("입력 (Input)", re.compile(r"입력|변수|input", re.IGNORECASE)),
        ("제약/금지 (Constraints/Rules)", re.compile(r"제약|금지|규칙|constraints|rules", re.IGNORECASE)),
        ("출력 (Output)", re.compile(r"출력|형식|output", re.IGNORECASE)),
        ("검증 예시 (Examples/Verify)", re.compile(r"예시|검증|examples|verify", re.IGNORECASE)),
    ),
    "retrospective": (
        ("타임라인/사실 (Timeline/Facts)", re.compile(r"타임라인|사실|경과|timeline|facts", re.IGNORECASE)),
        ("잘된 점 (Keep)", re.compile(r"잘된\s*점|유지|keep", re.IGNORECASE)),
        ("문제/근본원인 (Problem/RCA)", re.compile(r"문제|원인|rca|problem", re.IGNORECASE)),
        ("재발 방지 액션 (Try/Action)", re.compile(r"재발\s*방지|액션|개선|게이트|try|action", re.IGNORECASE)),
    ),
    "runbook": (
        ("사전 조건 (Prerequisites)", re.compile(r"사전\s*조건|prerequisites", re.IGNORECASE)),
        ("실행 절차 (Procedure/Steps)", re.compile(r"실행\s*절차|절차|단계|procedure|steps", re.IGNORECASE)),
        ("성공 판정 (Verify/Success)", re.compile(r"성공\s*판정|확인|검증|verify|success", re.IGNORECASE)),
        (
            "복구/롤백/장애 대응 (Recovery/Triage)",
            re.compile(r"복구|롤백|장애\s*대응|실패\s*대응|rollback|recovery|triage", re.IGNORECASE),
        ),
    ),
    "todo": (
        ("Why (왜 필요한가)", re.compile(r"왜|why", re.IGNORECASE)),
        ("How (어떻게 동작하는가)", re.compile(r"어떻게|how", re.IGNORECASE)),
        ("Verify (무엇으로 확인하는가)", re.compile(r"확인|verify", re.IGNORECASE)),
        ("Limit (경계 및 한계)", re.compile(r"한계|경계|limit", re.IGNORECASE)),
    ),
    "reference": (),
    "tech-stack": (
        ("핵심 기능 및 특징 (Features)", re.compile(r"핵심\s*기능|특징|features", re.IGNORECASE)),
        ("선택 이유 및 대안 (Why)", re.compile(r"선택\s*이유|대안|why", re.IGNORECASE)),
        ("트레이드오프 및 한계 (Trade-offs & Limits)", re.compile(r"트레이드오프|한계|trade-?off|limit", re.IGNORECASE)),
        ("업데이트·버전 정책 (Update Policy)", re.compile(r"업데이트|버전\s*정책|update", re.IGNORECASE)),
    ),
}

_DATED_ROOT_RE = re.compile(r"^(\d{4}-\d{2}-\d{2})-([a-z0-9][a-z0-9-]*)\.md$")
_TODO_CARD_RE = re.compile(r"^todo/(\d{3})-([a-z0-9][a-z0-9-]*)\.md$")
_RUNBOOK_RE = re.compile(r"^runbooks/([a-z0-9][a-z0-9-]*)\.md$")
_REFERENCE_RE = re.compile(r"^ref/([A-Za-z0-9][A-Za-z0-9._-]*)\.md$")
_TECH_STACK_RE = re.compile(r"^catalog/tech-stack/([a-z0-9][a-z0-9-]*)\.md$")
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


@dataclass(frozen=True)
class MarkdownSchemaReport:
    """Aggregated result of validating repository Markdown documents."""

    checked_files: tuple[str, ...]
    skipped_legacy: tuple[str, ...]
    violations: tuple[SchemaViolation, ...]


def _strip_quotes(raw: str) -> str:
    s = raw.strip()
    if len(s) >= 2 and s[0] == s[-1] and s[0] in ("'", '"'):
        return s[1:-1]
    return s


def parse_frontmatter(text: str) -> tuple[dict[str, str | list[str]] | None, int, list[str]]:
    """Parse flat YAML frontmatter (scalars and string lists) starting on line 1.

    Returns `(metadata_or_none, body_start_line_1based, error_messages)`.
    """
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, 1, []

    end_idx: int | None = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        return None, 1, ["unclosed YAML frontmatter (missing closing `---`)"]

    meta: dict[str, str | list[str]] = {}
    errors: list[str] = []
    current_list_key: str | None = None

    for lineno, raw_line in enumerate(lines[1:end_idx], start=2):
        stripped = raw_line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if raw_line.startswith(("  - ", "- ")) and current_list_key is not None:
            item = _strip_quotes(stripped[1:].strip())
            existing = meta[current_list_key]
            if isinstance(existing, list):
                existing.append(item)
            else:
                meta[current_list_key] = [existing, item] if existing else [item]
            continue
        if ":" not in raw_line:
            errors.append(f"line {lineno}: invalid YAML line (missing `:`): {stripped!r}")
            current_list_key = None
            continue
        key, raw_val = raw_line.split(":", 1)
        key = key.strip()
        val = raw_val.strip()
        if not key:
            errors.append(f"line {lineno}: empty YAML key")
            current_list_key = None
            continue
        if key in meta:
            errors.append(f"line {lineno}: duplicate YAML key `{key}`")
            continue
        if val == "":
            meta[key] = []
            current_list_key = key
            continue
        current_list_key = None
        if val.startswith("[") and val.endswith("]"):
            inner = val[1:-1].strip()
            meta[key] = [_strip_quotes(part) for part in inner.split(",") if part.strip()] if inner else []
        else:
            meta[key] = _strip_quotes(val)

    return meta, end_idx + 2, errors


def classify_document(
    rel_path: str,
    *,
    strict_since: str = STRICT_SCHEMA_SINCE,
) -> str:
    """Classify a repository-relative Markdown path into one of the 10 document types."""
    norm = rel_path.replace("\\", "/").lstrip("./")
    if norm in LIVING_DOC_PATHS:
        return "living"
    if norm in ("GITHUB_PROFILE_README.md", "WORKSPACE_TREE_MAP.md"):
        return "snapshot"
    if norm.startswith(("maps/", "prompt-methods/")):
        return "snapshot"
    if _TODO_CARD_RE.match(norm):
        return "todo"
    if _RUNBOOK_RE.match(norm):
        return "runbook"
    if _TECH_STACK_RE.match(norm):
        return "tech-stack"
    if _REFERENCE_RE.match(norm):
        return "reference"
    m_dated = _DATED_ROOT_RE.match(norm)
    if m_dated:
        date_str, slug = m_dated.group(1), m_dated.group(2)
        if date_str < strict_since:
            return "snapshot"
        for suffix, dtype in (
            ("decision", "decision"),
            ("retrospective", "retrospective"),
            ("prompt", "prompt"),
        ):
            if slug.endswith(f"-{suffix}") or slug == suffix:
                return dtype
        return "note"
    return "snapshot"


def _meta_non_empty(meta: dict[str, str | list[str]], key: str) -> bool:
    val = meta.get(key)
    if isinstance(val, list):
        return any(bool(item.strip()) for item in val)
    if isinstance(val, str):
        return bool(val.strip())
    return False


def _validate_common_frontmatter(
    norm: str,
    doc_type: str,
    meta: dict[str, str | list[str]],
) -> tuple[list[SchemaViolation], str | list[str] | None, bool]:
    violations: list[SchemaViolation] = []
    declared_type = meta.get("doc_type")
    if declared_type != doc_type:
        violations.append(
            SchemaViolation(norm, 1, "fm.doc_type", f"expected `doc_type: {doc_type}`, found {declared_type!r}")
        )

    for sk in _SCALAR_FRONTMATTER_KEYS:
        if sk in meta and isinstance(meta[sk], list):
            violations.append(
                SchemaViolation(norm, 1, "fm.type", f"frontmatter key `{sk}` must be a scalar string, not a list")
            )

    for req_key in ("title", "status", "created_date", "updated_date"):
        if not _meta_non_empty(meta, req_key):
            violations.append(SchemaViolation(norm, 1, "fm.required", f"missing required frontmatter key `{req_key}`"))

    status_val = meta.get("status")
    allowed_statuses = STATUS_ENUMS.get(doc_type, frozenset())
    if isinstance(status_val, str) and status_val and status_val not in allowed_statuses:
        allowed_str = ", ".join(sorted(allowed_statuses))
        violations.append(
            SchemaViolation(norm, 1, "fm.status", f"invalid status `{status_val}` (allowed: {allowed_str})")
        )

    created = meta.get("created_date")
    updated = meta.get("updated_date")
    created_ok = isinstance(created, str) and validate_iso_date(created)
    updated_ok = isinstance(updated, str) and validate_iso_date(updated)
    if _meta_non_empty(meta, "created_date") and not created_ok:
        violations.append(SchemaViolation(norm, 1, "fm.date", f"invalid `created_date`: {created!r} (use YYYY-MM-DD)"))
    if _meta_non_empty(meta, "updated_date") and not updated_ok:
        violations.append(SchemaViolation(norm, 1, "fm.date", f"invalid `updated_date`: {updated!r} (use YYYY-MM-DD)"))
    if created_ok and updated_ok and isinstance(created, str) and isinstance(updated, str) and updated < created:
        violations.append(
            SchemaViolation(
                norm,
                1,
                "fm.date_order",
                f"`updated_date` ({updated}) cannot precede `created_date` ({created})",
            )
        )
    return violations, created, created_ok


def _validate_tech_stack_frontmatter(
    norm: str,
    meta: dict[str, str | list[str]],
) -> list[SchemaViolation]:
    violations: list[SchemaViolation] = []
    if not (_meta_non_empty(meta, "purls") or _meta_non_empty(meta, "purl")):
        violations.append(
            SchemaViolation(norm, 1, "fm.required", "missing required frontmatter key `purls` (or `purl`)")
        )
    for req_key in ("name", "category", "radar_ring", "docs_url"):
        if not _meta_non_empty(meta, req_key):
            violations.append(SchemaViolation(norm, 1, "fm.required", f"missing required frontmatter key `{req_key}`"))
    ring = meta.get("radar_ring")
    if isinstance(ring, str) and ring and ring not in TECH_STACK_RADAR_RINGS:
        violations.append(
            SchemaViolation(norm, 1, "fm.radar_ring", f"invalid radar_ring `{ring}` (allowed: adopt, trial, assess, hold)")
        )
    cat = meta.get("category")
    if isinstance(cat, str) and cat and cat not in TECH_STACK_CATEGORIES:
        allowed_cats = ", ".join(sorted(TECH_STACK_CATEGORIES))
        violations.append(
            SchemaViolation(norm, 1, "fm.category", f"invalid category `{cat}` (allowed: {allowed_cats})")
        )
    for url_key in ("docs_url", "github_url"):
        uval = meta.get(url_key)
        if isinstance(uval, str) and uval and not uval.startswith(("http://", "https://")):
            violations.append(
                SchemaViolation(norm, 1, "fm.url", f"`{url_key}` must start with https:// (got {uval!r})")
            )
    return violations


def _validate_type_frontmatter(
    norm: str,
    doc_type: str,
    meta: dict[str, str | list[str]],
    *,
    created: str | list[str] | None,
    created_ok: bool,
) -> list[SchemaViolation]:
    violations: list[SchemaViolation] = []
    if doc_type in ("decision", "note", "prompt", "retrospective"):
        if not _meta_non_empty(meta, "target_repos"):
            violations.append(
                SchemaViolation(norm, 1, "fm.required", "missing required frontmatter key `target_repos`")
            )
        m_dated = _DATED_ROOT_RE.match(norm)
        if m_dated and created_ok and isinstance(created, str) and m_dated.group(1) != created:
            violations.append(
                SchemaViolation(
                    norm,
                    1,
                    "fm.filename_date",
                    f"filename date `{m_dated.group(1)}` does not match `created_date` (`{created}`)",
                )
            )
    elif doc_type == "runbook":
        if not _meta_non_empty(meta, "owner"):
            violations.append(SchemaViolation(norm, 1, "fm.required", "missing required frontmatter key `owner`"))
    elif doc_type == "tech-stack":
        violations.extend(_validate_tech_stack_frontmatter(norm, meta))
    elif doc_type == "todo":
        for req_key in ("id", "priority", "owner", "target_repo"):
            if not _meta_non_empty(meta, req_key):
                violations.append(
                    SchemaViolation(norm, 1, "fm.required", f"missing required frontmatter key `{req_key}`")
                )
        m_todo = _TODO_CARD_RE.match(norm)
        if m_todo:
            expected_id = f"TODO-{m_todo.group(1)}"
            if meta.get("id") != expected_id:
                violations.append(
                    SchemaViolation(norm, 1, "fm.todo_id", f"expected `id: {expected_id}`, found {meta.get('id')!r}")
                )
        prio = meta.get("priority")
        if isinstance(prio, str) and prio and prio not in TODO_PRIORITIES:
            violations.append(
                SchemaViolation(norm, 1, "fm.priority", f"invalid priority `{prio}` (allowed: high, medium, low)")
            )
    return violations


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
            violations.append(
                SchemaViolation(
                    norm,
                    body_start_line,
                    "md.required_section",
                    f"`{doc_type}` document is missing required H2 section matching {label}",
                )
            )
    if doc_type == "reference":
        if not h2_headings:
            violations.append(
                SchemaViolation(norm, body_start_line, "md.required_section", "`reference` requires at least 1 H2")
            )
        if not has_table:
            violations.append(
                SchemaViolation(
                    norm,
                    body_start_line,
                    "md.reference_table",
                    "`reference` document must contain at least one Markdown reference table",
                )
            )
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
    if norm.startswith("prompt-methods/") and meta is not None and meta.get("doc_type") == "prompt":
        doc_type = "prompt"

    if doc_type == "snapshot":
        return []

    violations: list[SchemaViolation] = [SchemaViolation(norm, 1, "fm.syntax", err) for err in fm_errors]

    if doc_type == "living":
        hygiene_v, _, _ = validate_hygiene(norm, text, body_start_line)
        violations.extend(hygiene_v)
        return violations

    if meta is None:
        violations.append(
            SchemaViolation(
                norm,
                1,
                "fm.missing",
                f"`{doc_type}` document requires YAML frontmatter (generate with `garden new {doc_type} <slug>`)",
            )
        )
        hygiene_v, _, _ = validate_hygiene(norm, text, 1)
        violations.extend(hygiene_v)
        return violations

    common_v, created, created_ok = _validate_common_frontmatter(norm, doc_type, meta)
    violations.extend(common_v)
    violations.extend(_validate_type_frontmatter(norm, doc_type, meta, created=created, created_ok=created_ok))

    hygiene_v, h2_headings, has_table = validate_hygiene(norm, text, body_start_line)
    violations.extend(hygiene_v)
    violations.extend(_validate_required_sections(norm, doc_type, body_start_line, h2_headings, has_table))
    return violations


def validate_repository_markdown(
    garden_dir: pathlib.Path,
    *,
    strict_since: str = STRICT_SCHEMA_SINCE,
) -> MarkdownSchemaReport:
    """Validate all governed Markdown files inside garden_dir (skipping *.bak and legacy snapshots)."""
    checked: list[str] = []
    skipped_legacy: list[str] = []
    violations: list[SchemaViolation] = []

    candidates: list[str] = [
        p.name
        for p in sorted(garden_dir.iterdir(), key=lambda x: x.name)
        if p.is_file() and p.suffix.lower() == ".md" and not p.name.lower().endswith(".bak")
    ]
    for sub in ("todo", "runbooks", "ref", "prompt-methods", "catalog/tech-stack", "maps"):
        sdir = garden_dir / sub
        if not sdir.is_dir():
            continue
        for p in sorted(sdir.iterdir(), key=lambda x: x.name):
            if p.is_file() and p.suffix.lower() == ".md" and not p.name.lower().endswith(".bak"):
                candidates.append(f"{sub}/{p.name}")

    for rel in candidates:
        text = (garden_dir / rel).read_text(encoding="utf-8", errors="ignore")
        dtype = classify_document(rel, strict_since=strict_since)
        if dtype == "snapshot":
            meta, _, _ = parse_frontmatter(text)
            if not (rel.startswith("prompt-methods/") and meta is not None and meta.get("doc_type") == "prompt"):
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
