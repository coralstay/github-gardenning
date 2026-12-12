# ---
# title: garden-markdown-frontmatter
# description: 10종 마크다운 문서 스키마 상수·데이터 모델·문서 분류기·순수 YAML 프론트매터 파서
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] 10종 마크다운 스키마의 타입 정의·분류 규칙·경량 YAML 파서를 I/O 없는 순수 모듈로
#   격리해 린터·스캐폴더·외부 어댑터가 단일 원본(SSOT)을 안전하게 공유하도록 한다.
# [동작] 입력: 상대 경로·마크다운 텍스트·슬러그·날짜 문자열 → 처리: 10종 문서 분류,
#   단순 YAML 프론트매터 파싱, 슬러그·ISO 날짜 정규화 → 출력: 분류·메타데이터·오류 목록.
# [확인] tests/test_markdown_schema.py·test_properties.py·ruff C901<=10/E501<=99 통과로 확인.
# [한계] 표준 라이브러리 경량 파서이므로 중첩 매핑·멀티라인 블록 스칼라는 지원하지 않는다.
"""Pure Markdown taxonomy constants, schema models, classifier, and YAML frontmatter parser."""

from __future__ import annotations

import datetime
import re
from dataclasses import dataclass

STRICT_SCHEMA_SINCE = "2026-12-12"

CREATABLE_DOC_TYPES: tuple[str, ...] = (
    "decision",
    "note",
    "prompt",
    "retrospective",
    "runbook",
    "todo",
    "reference",
    "tech-stack",
)

ALL_DOC_TYPES: tuple[str, ...] = (
    *CREATABLE_DOC_TYPES,
    "living",
    "snapshot",
)

TODO_PRIORITIES: frozenset[str] = frozenset({"high", "medium", "low"})
TECH_STACK_RADAR_RINGS: frozenset[str] = frozenset({"adopt", "trial", "assess", "hold"})
TECH_STACK_CATEGORIES: frozenset[str] = frozenset(
    {"runtime", "language", "framework", "library", "cli", "infra", "container", "ci-tool"}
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
        (
            "배경/목적 (Context/Overview)",
            re.compile(r"배경|목적|개요|context|overview|why", re.IGNORECASE),
        ),
        (
            "근거/조사 (Evidence/Findings)",
            re.compile(r"근거|조사|관측|실측|evidence|findings", re.IGNORECASE),
        ),
        (
            "분석/결론 (Analysis/Conclusion)",
            re.compile(r"분석|결론|요약|시사점|analysis|conclusion|summary", re.IGNORECASE),
        ),
    ),
    "prompt": (
        ("목적/역할 (Purpose/Role)", re.compile(r"목적|역할|role|purpose", re.IGNORECASE)),
        ("입력 (Input)", re.compile(r"입력|변수|input", re.IGNORECASE)),
        (
            "제약/금지 (Constraints/Rules)",
            re.compile(r"제약|금지|규칙|constraints|rules", re.IGNORECASE),
        ),
        ("출력 (Output)", re.compile(r"출력|형식|output", re.IGNORECASE)),
        ("검증 예시 (Examples/Verify)", re.compile(r"예시|검증|examples|verify", re.IGNORECASE)),
    ),
    "retrospective": (
        (
            "타임라인/사실 (Timeline/Facts)",
            re.compile(r"타임라인|사실|경과|timeline|facts", re.IGNORECASE),
        ),
        ("잘된 점 (Keep)", re.compile(r"잘된\s*점|유지|keep", re.IGNORECASE)),
        ("문제/근본원인 (Problem/RCA)", re.compile(r"문제|원인|rca|problem", re.IGNORECASE)),
        (
            "재발 방지 액션 (Try/Action)",
            re.compile(r"재발\s*방지|액션|개선|게이트|try|action", re.IGNORECASE),
        ),
    ),
    "runbook": (
        ("사전 조건 (Prerequisites)", re.compile(r"사전\s*조건|prerequisites", re.IGNORECASE)),
        (
            "실행 절차 (Procedure/Steps)",
            re.compile(r"실행\s*절차|절차|단계|procedure|steps", re.IGNORECASE),
        ),
        (
            "성공 판정 (Verify/Success)",
            re.compile(r"성공\s*판정|확인|검증|verify|success", re.IGNORECASE),
        ),
        (
            "복구/롤백/장애 대응 (Recovery/Triage)",
            re.compile(
                r"복구|롤백|장애\s*대응|실패\s*대응|rollback|recovery|triage",
                re.IGNORECASE,
            ),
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
        (
            "핵심 기능 및 특징 (Features)",
            re.compile(r"핵심\s*기능|특징|features", re.IGNORECASE),
        ),
        ("선택 이유 및 대안 (Why)", re.compile(r"선택\s*이유|대안|why", re.IGNORECASE)),
        (
            "트레이드오프 및 한계 (Trade-offs & Limits)",
            re.compile(r"트레이드오프|한계|trade-?off|limit", re.IGNORECASE),
        ),
        (
            "업데이트·버전 정책 (Update Policy)",
            re.compile(r"업데이트|버전\s*정책|update", re.IGNORECASE),
        ),
    ),
}

DATED_ROOT_RE = re.compile(r"^(\d{4}-\d{2}-\d{2})-([a-z0-9][a-z0-9-]*)\.md$")
TODO_CARD_RE = re.compile(r"^todo/(\d{3})-([a-z0-9][a-z0-9-]*)\.md$")
RUNBOOK_RE = re.compile(r"^runbooks/([a-z0-9][a-z0-9-]*)\.md$")
REFERENCE_RE = re.compile(r"^ref/([A-Za-z0-9][A-Za-z0-9._-]*)\.md$")
TECH_STACK_RE = re.compile(r"^catalog/tech-stack/([a-z0-9][a-z0-9-]*)\.md$")

_ISO_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
_SLUG_CLEAN_RE = re.compile(r"[^a-z0-9-]+")
_SNAPSHOT_EXACT_PATHS: frozenset[str] = frozenset(
    {"GITHUB_PROFILE_README.md", "WORKSPACE_TREE_MAP.md"}
)
_PATH_TYPE_PATTERNS: tuple[tuple[re.Pattern[str], str], ...] = (
    (TODO_CARD_RE, "todo"),
    (RUNBOOK_RE, "runbook"),
    (TECH_STACK_RE, "tech-stack"),
    (REFERENCE_RE, "reference"),
)
_DATED_SUFFIX_TYPES: tuple[tuple[str, str], ...] = (
    ("decision", "decision"),
    ("retrospective", "retrospective"),
    ("prompt", "prompt"),
)


@dataclass(frozen=True)
class SchemaViolation:
    """Single deterministic Markdown schema or hygiene violation."""

    path: str
    line: int
    rule: str
    message: str

    def format_line(self) -> str:
        """Render concise `path:line [rule] message` diagnostic string."""
        return f"{self.path}:{self.line} [{self.rule}] {self.message}"


@dataclass(frozen=True)
class MarkdownSchemaReport:
    """Aggregated result of validating repository Markdown documents."""

    checked_files: tuple[str, ...]
    skipped_legacy: tuple[str, ...]
    violations: tuple[SchemaViolation, ...]


def normalize_slug(raw: str) -> str:
    """Normalize a user-supplied document slug to lowercase kebab-case."""
    cleaned = _SLUG_CLEAN_RE.sub("-", raw.strip().lower()).strip("-")
    cleaned = re.sub(r"-{2,}", "-", cleaned)
    if not cleaned:
        raise ValueError(f"slug cannot be empty after normalization: {raw!r}")
    return cleaned


def validate_iso_date(raw: str) -> bool:
    """Return True if raw is a valid calendar YYYY-MM-DD date string."""
    if not _ISO_DATE_RE.match(raw):
        return False
    try:
        datetime.date.fromisoformat(raw)
        return True
    except ValueError:
        return False


def _strip_quotes(raw: str) -> str:
    s = raw.strip()
    if len(s) >= 2 and s[0] == s[-1] and s[0] in ("'", '"'):
        return s[1:-1]
    return s


def _find_frontmatter_end(lines: list[str]) -> int | None:
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            return idx
    return None


def _append_list_item(
    meta: dict[str, str | list[str]],
    key: str,
    stripped: str,
) -> None:
    item = _strip_quotes(stripped[1:].strip())
    existing = meta[key]
    if isinstance(existing, list):
        existing.append(item)
    else:
        meta[key] = [existing, item] if existing else [item]


def _parse_kv_value(val: str) -> str | list[str]:
    if val.startswith("[") and val.endswith("]"):
        inner = val[1:-1].strip()
        if not inner:
            return []
        return [_strip_quotes(part) for part in inner.split(",") if part.strip()]
    return _strip_quotes(val)


def _apply_frontmatter_line(
    lineno: int,
    raw_line: str,
    meta: dict[str, str | list[str]],
    current_list_key: str | None,
    errors: list[str],
) -> str | None:
    stripped = raw_line.strip()
    if not stripped or stripped.startswith("#"):
        return current_list_key
    if raw_line.startswith(("  - ", "- ")) and current_list_key is not None:
        _append_list_item(meta, current_list_key, stripped)
        return current_list_key
    if ":" not in raw_line:
        errors.append(f"line {lineno}: invalid YAML line (missing `:`): {stripped!r}")
        return None
    key, raw_val = raw_line.split(":", 1)
    key = key.strip()
    val = raw_val.strip()
    if not key:
        errors.append(f"line {lineno}: empty YAML key")
        return None
    if key in meta:
        errors.append(f"line {lineno}: duplicate YAML key `{key}`")
        return current_list_key
    if val == "":
        meta[key] = []
        return key
    meta[key] = _parse_kv_value(val)
    return None


def parse_frontmatter(text: str) -> tuple[dict[str, str | list[str]] | None, int, list[str]]:
    """Parse flat YAML frontmatter (scalars and string lists) starting on line 1.

    Returns `(metadata_or_none, body_start_line_1based, error_messages)`.
    """
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, 1, []
    end_idx = _find_frontmatter_end(lines)
    if end_idx is None:
        return None, 1, ["unclosed YAML frontmatter (missing closing `---`)"]

    meta: dict[str, str | list[str]] = {}
    errors: list[str] = []
    current_list_key: str | None = None
    for lineno, raw_line in enumerate(lines[1:end_idx], start=2):
        current_list_key = _apply_frontmatter_line(
            lineno, raw_line, meta, current_list_key, errors
        )
    return meta, end_idx + 2, errors


def _classify_dated_slug(slug: str) -> str:
    for suffix, dtype in _DATED_SUFFIX_TYPES:
        if slug.endswith(f"-{suffix}") or slug == suffix:
            return dtype
    return "note"


def classify_document(
    rel_path: str,
    *,
    strict_since: str = STRICT_SCHEMA_SINCE,
) -> str:
    """Classify a repository-relative Markdown path into one of the 10 document types."""
    norm = rel_path.replace("\\", "/").lstrip("./")
    if norm in LIVING_DOC_PATHS:
        return "living"
    if norm in _SNAPSHOT_EXACT_PATHS or norm.startswith(("maps/", "prompt-methods/")):
        return "snapshot"
    for pattern, dtype in _PATH_TYPE_PATTERNS:
        if pattern.match(norm):
            return dtype
    m_dated = DATED_ROOT_RE.match(norm)
    if m_dated and m_dated.group(1) >= strict_since:
        return _classify_dated_slug(m_dated.group(2))
    return "snapshot"
