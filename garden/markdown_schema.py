# ---
# title: garden-markdown-schema
# description: 9종 마크다운 문서 분류·YAML 프론트매터·필수 섹션·문법 위생 검증기 및 표준 템플릿 생성기(garden new)
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] 에이전트·세션마다 제각각인 마크다운 형식으로 문서 드리프트가 쌓이는 문제를 로컬 생성(garden new)과
#   로컬·CI 동일 스키마 검증기(lint.markdown_schema)로 원천 차단한다(Docs-as-Code · GM-06).
# [동작] 입력: 마크다운 경로·본문 또는 garden new 인자 → 처리: 9종 문서 분류(L1 2026-12-12 컷오프로 과거
#   6편 보존), YAML 프론트매터·필수 H2 섹션·H1 단일성·헤딩 계층·펜스 언어·표 열 수 검사 및 템플릿 생성 →
#   출력: MarkdownSchemaReport 또는 (rel_path, content).
# [확인] tests/test_markdown_schema.py·test_properties.py 생성↔검증 라운드트립 불변식 및 CI 게이트로 확인.
# [한계] 표준 라이브러리 전용 경량 YAML 파서이므로 중첩 객체·멀티라인 블록 스칼라는 지원하지 않는다.
"""Deterministic 9-type Markdown taxonomy, schema validator, and document scaffolder."""

from __future__ import annotations

import datetime
import pathlib
import re
import unicodedata
from dataclasses import dataclass

from garden.markers import _FENCE_OPEN_RE, iter_lines_with_fence_state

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

TODO_PRIORITIES: frozenset[str] = frozenset({"high", "medium", "low"})
TECH_STACK_RADAR_RINGS: frozenset[str] = frozenset({"adopt", "trial", "assess", "hold"})
TECH_STACK_CATEGORIES: frozenset[str] = frozenset(
    {"runtime", "language", "framework", "library", "cli", "infra", "container", "ci-tool"}
)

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
        ("복구/롤백/장애 대응 (Recovery/Triage)", re.compile(r"복구|롤백|장애\s*대응|실패\s*대응|rollback|recovery|triage", re.IGNORECASE)),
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
_ISO_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
_HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
_INLINE_CODE_RE = re.compile(r"(`+)(?:(?!\1).)*?\1")
_TABLE_SEP_CELL_RE = re.compile(r"^:?-{1,}:?$")
_SLUG_CLEAN_RE = re.compile(r"[^a-z0-9-]+")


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


def _validate_iso_date(raw: str) -> bool:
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
            continue
        if ":" not in raw_line:
            errors.append(f"line {lineno}: invalid YAML frontmatter entry `{stripped}`")
            current_list_key = None
            continue
        key_raw, _, val_raw = raw_line.partition(":")
        key = key_raw.strip()
        val = val_raw.strip()
        if not key or " " in key:
            errors.append(f"line {lineno}: invalid YAML key `{key_raw}`")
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
            items = [_strip_quotes(part) for part in inner.split(",") if part.strip()] if inner else []
            meta[key] = items
        else:
            meta[key] = _strip_quotes(val)

    return meta, end_idx + 2, errors


def classify_document(
    rel_path: str,
    *,
    strict_since: str = STRICT_SCHEMA_SINCE,
) -> str:
    """Classify a repository-relative Markdown path into one of the 9 document types."""
    norm = rel_path.replace("\\", "/").lstrip("./")
    if norm in LIVING_DOC_PATHS:
        return "living"
    if norm == "GITHUB_PROFILE_README.md" or norm == "WORKSPACE_TREE_MAP.md":
        return "snapshot"
    if norm.startswith("maps/"):
        return "snapshot"
    if norm.startswith("prompt-methods/"):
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
        if slug.endswith("-decision") or slug == "decision":
            return "decision"
        if slug.endswith("-retrospective") or slug == "retrospective":
            return "retrospective"
        if slug.endswith("-prompt") or slug == "prompt":
            return "prompt"
        return "note"
    return "snapshot"


def _split_table_cells(line: str) -> list[str]:
    """Split a Markdown pipe-table row per GFM §4.10 (unescaped `|` splits even inside backticks/math)."""
    cleaned = line.strip()
    if cleaned.startswith("|"):
        cleaned = cleaned[1:]
    if cleaned.endswith("|") and not cleaned.endswith("\\|"):
        cleaned = cleaned[:-1]
    cells: list[str] = []
    buf: list[str] = []
    i = 0
    while i < len(cleaned):
        ch = cleaned[i]
        if ch == "\\" and i + 1 < len(cleaned):
            buf.append(cleaned[i : i + 2])
            i += 2
            continue
        if ch == "|":
            cells.append("".join(buf).strip())
            buf = []
        else:
            buf.append(ch)
        i += 1
    cells.append("".join(buf).strip())
    return cells


def _is_table_separator(cells: list[str]) -> bool:
    return bool(cells) and all(_TABLE_SEP_CELL_RE.match(c.replace(" ", "")) for c in cells)


def _has_unclosed_fence(text: str) -> bool:
    """Return True if a fenced code block remains open past the final line of text."""
    sentinel_in_fence = False
    for _, _, _, in_fence in iter_lines_with_fence_state(text + "\n__EOF__\n"):
        sentinel_in_fence = in_fence
    return sentinel_in_fence


def _validate_pipe_tables(
    rel_path: str,
    lines_outside: list[tuple[int, str]],
) -> tuple[list[SchemaViolation], bool]:
    """Validate Markdown pipe-table column consistency and return (violations, has_table)."""
    violations: list[SchemaViolation] = []
    has_table = False
    idx = 0
    n = len(lines_outside)
    while idx + 1 < n:
        ln_hdr, txt_hdr = lines_outside[idx]
        ln_sep, txt_sep = lines_outside[idx + 1]
        s_hdr = txt_hdr.strip()
        s_sep = txt_sep.strip()
        if s_hdr.startswith("|") and s_sep.startswith("|") and ln_sep == ln_hdr + 1:
            hdr_cells = _split_table_cells(s_hdr)
            sep_cells = _split_table_cells(s_sep)
            if _is_table_separator(sep_cells):
                has_table = True
                expected_cols = len(hdr_cells)
                if len(sep_cells) != expected_cols:
                    violations.append(
                        SchemaViolation(
                            rel_path,
                            ln_sep,
                            "md.table_cols",
                            f"table separator has {len(sep_cells)} columns, header has {expected_cols}",
                        )
                    )
                j = idx + 2
                prev_ln = ln_sep
                while j < n:
                    ln_row, txt_row = lines_outside[j]
                    if ln_row != prev_ln + 1 or not txt_row.strip().startswith("|"):
                        break
                    row_cells = _split_table_cells(txt_row.strip())
                    if len(row_cells) != expected_cols:
                        violations.append(
                            SchemaViolation(
                                rel_path,
                                ln_row,
                                "md.table_cols",
                                f"table row has {len(row_cells)} columns, expected {expected_cols}",
                            )
                        )
                    prev_ln = ln_row
                    j += 1
                idx = j
                continue
        idx += 1
    return violations, has_table


_ITALIC_SINGLE_DOLLAR_RE = re.compile(r"(?<!\*)\*[^*\n]*\$(?!`)[^$\n]+\$[^*\n]*\*(?!\*)")
_SINGLE_DOLLAR_MATH_RE = re.compile(r"(?<!\\)\$(?!`)([^$\n]+?)(?<!\\)\$")
_BACKTICK_DOLLAR_RE = re.compile(r"\$`[^`\n]+`\$")
_ASCII_PUNCT_SET = frozenset(r"""!"#$%&'()*+,-./:;<=>?@[\]^_`{|}~""")


def _is_cm_punct(ch: str) -> bool:
    if not ch:
        return False
    if ch in _ASCII_PUNCT_SET:
        return True
    cat = unicodedata.category(ch)
    return cat.startswith(("P", "S"))


def _mask_inline_atoms(line: str) -> list[bool]:
    """Return a per-character mask marking inline `$`...`$` math and `` `...` `` code spans."""
    n = len(line)
    in_atom = [False] * n
    i = 0
    while i < n:
        if line[i] == "$" and i + 1 < n and line[i + 1] == "`":
            end = line.find("`$", i + 2)
            if end != -1:
                for k in range(i, end + 2):
                    in_atom[k] = True
                i = end + 2
                continue
        if line[i] == "`":
            j = i
            while j < n and line[j] == "`":
                j += 1
            ticks = line[i:j]
            end = line.find(ticks, j)
            if end != -1:
                for k in range(i, end + len(ticks)):
                    in_atom[k] = True
                i = end + len(ticks)
                continue
        i += 1
    return in_atom


def _find_bold_delimiters(line: str) -> list[int]:
    """Locate `**` delimiter positions outside inline code/math spans (ignoring `***+`)."""
    in_atom = _mask_inline_atoms(line)
    stars: list[int] = []
    idx = 0
    n = len(line)
    while idx < n - 1:
        if not in_atom[idx] and line[idx] == "*" and line[idx + 1] == "*":
            run_end = idx
            while run_end < n and not in_atom[run_end] and line[run_end] == "*":
                run_end += 1
            if run_end - idx == 2 and (idx == 0 or line[idx - 1] != "\\"):
                stars.append(idx)
            idx = run_end
        else:
            idx += 1
    return stars


def _pair_fails_commonmark_flanking(line: str, open_p: int, close_p: int) -> bool:
    """Return True if a `**...**` pair violates CommonMark §6.2 flanking rules (e.g. `**foo(bar)**은`)."""
    inner = line[open_p + 2 : close_p]
    if not inner or inner[0].isspace() or inner[-1].isspace():
        return False
    before_ch = line[open_p - 1] if open_p > 0 else ""
    after_ch = line[close_p + 2] if close_p + 2 < len(line) else ""
    open_ok = (not _is_cm_punct(inner[0])) or (not before_ch) or before_ch.isspace() or _is_cm_punct(before_ch)
    close_ok = (not _is_cm_punct(inner[-1])) or (not after_ch) or after_ch.isspace() or _is_cm_punct(after_ch)
    return not (open_ok and close_ok)


def _validate_cjk_bold(
    rel_path: str,
    lines_outside: list[tuple[int, str]],
) -> list[SchemaViolation]:
    """Detect CommonMark §6.2 punctuation-flanking bold spans (`**...)**조사`) that leak raw `**` on GitHub."""
    violations: list[SchemaViolation] = []
    for lineno, line in lines_outside:
        if "**" not in line:
            continue
        stars = _find_bold_delimiters(line)
        si = 0
        while si + 1 < len(stars):
            open_p, close_p = stars[si], stars[si + 1]
            inner = line[open_p + 2 : close_p]
            if not inner or inner[0].isspace() or inner[-1].isspace():
                si += 1
                continue
            if _pair_fails_commonmark_flanking(line, open_p, close_p):
                violations.append(
                    SchemaViolation(
                        rel_path,
                        lineno,
                        "md.cjk_bold",
                        "punctuation-flanking `**...**` adjacent to non-space text leaks literal `**` on GitHub; use `<strong>...</strong>` or move quotes outside",
                    )
                )
                break
            si += 2
    return violations


def _validate_github_math(
    rel_path: str,
    lines_outside: list[tuple[int, str]],
) -> list[SchemaViolation]:
    r"""Detect GitHub GFM MathJax render-breakers (single-line $$, \$ in math, italic $, fragile single-$)."""
    violations: list[SchemaViolation] = []
    for lineno, line in lines_outside:
        if "$" not in line:
            continue
        # Strip valid $`...`$ spans and inline code spans before inspecting fragile raw $ / $$
        masked = _BACKTICK_DOLLAR_RE.sub("", line)
        masked = _INLINE_CODE_RE.sub("", masked)
        if "$" not in masked:
            continue
        if "$$" in masked and masked.strip() != "$$":
            violations.append(
                SchemaViolation(
                    rel_path,
                    lineno,
                    "md.math_gfm",
                    "single-line `$$...$$` breaks GitHub GFM backslash/display rendering; use fenced ```math block",
                )
            )
            continue
        if _ITALIC_SINGLE_DOLLAR_RE.search(masked):
            violations.append(
                SchemaViolation(
                    rel_path,
                    lineno,
                    "md.math_gfm",
                    "single-dollar `$...$` inside `*...*` italic fails on GitHub; use `$`...`$` syntax",
                )
            )
            continue
        for m in _SINGLE_DOLLAR_MATH_RE.finditer(masked):
            body = m.group(1)
            if any(tok in body for tok in (r"\%", r"\_", r"\{", r"\}", r"\|", r"\$", r"\texttt")) or body.count("_") >= 2:
                violations.append(
                    SchemaViolation(
                        rel_path,
                        lineno,
                        "md.math_gfm",
                        "fragile single-dollar `$...$` with escaped/multi-underscore LaTeX fails on GitHub; use `$`...`$`",
                    )
                )
                break
    return violations


def _validate_hygiene(
    rel_path: str,
    text: str,
    body_start_line: int,
) -> tuple[list[SchemaViolation], list[str], bool]:
    """Validate common Markdown hygiene rules and return (violations, h2_headings, has_table)."""
    violations: list[SchemaViolation] = []
    h1_lines: list[int] = []
    h2_headings: list[str] = []

    if "\r\n" in text:
        violations.append(SchemaViolation(rel_path, 1, "md.eol", "CRLF line endings forbidden; use LF (`\\n`)"))
    if text and not text.endswith("\n"):
        line_cnt = len(text.splitlines())
        violations.append(SchemaViolation(rel_path, line_cnt, "md.eof", "file must end with a trailing newline"))

    prev_in_fence = False
    prev_heading_level = 0
    lines_outside: list[tuple[int, str]] = []

    for lineno, line, _, in_fence in iter_lines_with_fence_state(text):
        if lineno < body_start_line:
            continue
        if in_fence and not prev_in_fence:
            m_open = _FENCE_OPEN_RE.match(line)
            if m_open and not m_open.group(2).strip():
                violations.append(
                    SchemaViolation(
                        rel_path,
                        lineno,
                        "md.fence_lang",
                        "fenced code block must declare a language info string (e.g. ```sh, ```text, ```python)",
                    )
                )
            elif m_open and m_open.group(2).strip().lower() == "math" and line.startswith((" ", "\t")):
                violations.append(
                    SchemaViolation(
                        rel_path,
                        lineno,
                        "md.math_gfm",
                        "indented ```math block inside a list degrades to raw <pre lang='math'> on GitHub; place at column 0",
                    )
                )
        prev_in_fence = in_fence
        if in_fence:
            continue

        lines_outside.append((lineno, line))
        m_h = _HEADING_RE.match(line)
        if m_h:
            level = len(m_h.group(1))
            title = m_h.group(2).strip()
            if level == 1:
                h1_lines.append(lineno)
            elif level == 2:
                h2_headings.append(title)
            if prev_heading_level > 0 and level > prev_heading_level + 1:
                violations.append(
                    SchemaViolation(
                        rel_path,
                        lineno,
                        "md.heading_jump",
                        f"heading level skipped from H{prev_heading_level} to H{level} (`{title}`)",
                    )
                )
            prev_heading_level = level

    if _has_unclosed_fence(text):
        violations.append(
            SchemaViolation(rel_path, len(text.splitlines()), "md.fence_unclosed", "unclosed fenced code block at EOF")
        )

    if len(h1_lines) != 1:
        violations.append(
            SchemaViolation(
                rel_path,
                h1_lines[1] if len(h1_lines) > 1 else body_start_line,
                "md.h1_count",
                f"expected exactly 1 H1 heading, found {len(h1_lines)}",
            )
        )

    table_violations, has_table = _validate_pipe_tables(rel_path, lines_outside)
    violations.extend(table_violations)
    violations.extend(_validate_github_math(rel_path, lines_outside))
    violations.extend(_validate_cjk_bold(rel_path, lines_outside))
    return violations, h2_headings, has_table


def _validate_github_rendering_only(rel_path: str, text: str) -> list[SchemaViolation]:
    """Validate GitHub GFM rendering safety (math, table pipes, CJK bold) on snapshot/legacy docs."""
    violations: list[SchemaViolation] = []
    lines_outside: list[tuple[int, str]] = []
    prev_in_fence = False
    for lineno, line, _, in_fence in iter_lines_with_fence_state(text):
        if in_fence and not prev_in_fence:
            m_open = _FENCE_OPEN_RE.match(line)
            if m_open and m_open.group(2).strip().lower() == "math" and line.startswith((" ", "\t")):
                violations.append(
                    SchemaViolation(
                        rel_path,
                        lineno,
                        "md.math_gfm",
                        "indented ```math block inside a list degrades to raw <pre lang='math'> on GitHub; place at column 0",
                    )
                )
        prev_in_fence = in_fence
        if not in_fence:
            lines_outside.append((lineno, line))
    table_violations, _ = _validate_pipe_tables(rel_path, lines_outside)
    violations.extend(table_violations)
    violations.extend(_validate_github_math(rel_path, lines_outside))
    violations.extend(_validate_cjk_bold(rel_path, lines_outside))
    return violations


def _meta_non_empty(meta: dict[str, str | list[str]], key: str) -> bool:
    val = meta.get(key)
    if isinstance(val, list):
        return any(bool(item.strip()) for item in val)
    if isinstance(val, str):
        return bool(val.strip())
    return False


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
            violations.append(
                SchemaViolation(norm, 1, "fm.required", f"missing required frontmatter key `{req_key}`")
            )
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

    # Allow prompt-methods/*.md to opt into strict prompt schema via frontmatter doc_type: prompt
    meta, body_start_line, fm_errors = parse_frontmatter(text)
    if norm.startswith("prompt-methods/") and meta is not None and meta.get("doc_type") == "prompt":
        doc_type = "prompt"

    if doc_type == "snapshot":
        return []

    violations: list[SchemaViolation] = [SchemaViolation(norm, 1, "fm.syntax", err) for err in fm_errors]

    if doc_type == "living":
        hygiene_v, _, _ = _validate_hygiene(norm, text, body_start_line)
        violations.extend(hygiene_v)
        return violations

    # All 8 strict structured document types require valid YAML frontmatter
    if meta is None:
        violations.append(
            SchemaViolation(
                norm,
                1,
                "fm.missing",
                f"`{doc_type}` document requires YAML frontmatter (generate with `garden new {doc_type} <slug>`)",
            )
        )
        hygiene_v, _, _ = _validate_hygiene(norm, text, 1)
        violations.extend(hygiene_v)
        return violations

    # 1) doc_type field match
    declared_type = meta.get("doc_type")
    if declared_type != doc_type:
        violations.append(
            SchemaViolation(norm, 1, "fm.doc_type", f"expected `doc_type: {doc_type}`, found {declared_type!r}")
        )

    # 1b) Reject YAML list values for scalar frontmatter keys (type-confusion defense)
    scalar_keys = (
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
    for sk in scalar_keys:
        if sk in meta and isinstance(meta[sk], list):
            violations.append(
                SchemaViolation(norm, 1, "fm.type", f"frontmatter key `{sk}` must be a scalar string, not a list")
            )

    # 2) Common required frontmatter keys + status enum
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

    # 3) ISO date format + chronological order
    created = meta.get("created_date")
    updated = meta.get("updated_date")
    created_ok = isinstance(created, str) and _validate_iso_date(created)
    updated_ok = isinstance(updated, str) and _validate_iso_date(updated)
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

    # 4) Type-specific frontmatter & filename consistency
    violations.extend(_validate_type_frontmatter(norm, doc_type, meta, created=created, created_ok=created_ok))

    # 5) Hygiene + required H2 sections
    hygiene_v, h2_headings, has_table = _validate_hygiene(norm, text, body_start_line)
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

    candidates: list[str] = []
    # Root markdown files
    for p in sorted(garden_dir.iterdir(), key=lambda x: x.name):
        if p.is_file() and p.suffix.lower() == ".md" and not p.name.lower().endswith(".bak"):
            candidates.append(p.name)

    # Governed subdirectories (maps/ is snapshot-exempt from frontmatter but still rendering-checked)
    for sub in ("todo", "runbooks", "ref", "prompt-methods", "catalog/tech-stack", "maps"):
        sdir = garden_dir / sub
        if not sdir.is_dir():
            continue
        for p in sorted(sdir.iterdir(), key=lambda x: x.name):
            if p.is_file() and p.suffix.lower() == ".md" and not p.name.lower().endswith(".bak"):
                candidates.append(f"{sub}/{p.name}")

    for rel in candidates:
        path = garden_dir / rel
        text = path.read_text(encoding="utf-8", errors="ignore")
        dtype = classify_document(rel, strict_since=strict_since)
        if dtype == "snapshot":
            meta, _, _ = parse_frontmatter(text)
            if not (rel.startswith("prompt-methods/") and meta is not None and meta.get("doc_type") == "prompt"):
                skipped_legacy.append(rel)
                violations.extend(_validate_github_rendering_only(rel, text))
                continue
        checked.append(rel)
        violations.extend(validate_markdown_document(rel, text, strict_since=strict_since))

    return MarkdownSchemaReport(
        checked_files=tuple(checked),
        skipped_legacy=tuple(skipped_legacy),
        violations=tuple(violations),
    )


def next_todo_number(garden_dir: pathlib.Path) -> int:
    """Compute next sequential 1-based todo card number from existing todo/NNN-*.md files."""
    todo_dir = garden_dir / "todo"
    max_num = 0
    if todo_dir.is_dir():
        for p in todo_dir.iterdir():
            if not p.is_file() or p.name.lower().endswith(".bak"):
                continue
            m = _TODO_CARD_RE.match(f"todo/{p.name}")
            if m:
                max_num = max(max_num, int(m.group(1)))
    return max_num + 1


def scaffold_markdown_document(
    doc_type: str,
    slug: str,
    *,
    title: str | None = None,
    target_repos: tuple[str, ...] = ("github-gardenning",),
    owner: str = "antigravity",
    priority: str = "medium",
    created_date: str | None = None,
    garden_dir: pathlib.Path | None = None,
    purls: tuple[str, ...] = (),
    category: str = "library",
    radar_ring: str = "adopt",
    docs_url: str = "https://example.org/docs",
    github_url: str = "",
) -> tuple[str, str]:
    """Generate a schema-compliant `(rel_path, content)` pair for `garden new <type> <slug>`."""
    if doc_type not in CREATABLE_DOC_TYPES:
        allowed = ", ".join(CREATABLE_DOC_TYPES)
        raise ValueError(f"unsupported doc_type `{doc_type}` (allowed: {allowed})")

    norm_slug = normalize_slug(slug)
    date_str = created_date or datetime.date.today().isoformat()
    if not _validate_iso_date(date_str):
        raise ValueError(f"invalid date `{date_str}` (expected YYYY-MM-DD)")
    if priority not in TODO_PRIORITIES:
        raise ValueError(f"invalid priority `{priority}` (allowed: high, medium, low)")

    eff_title = (title or norm_slug.replace("-", " ").title()).strip()
    repos = tuple(r.strip() for r in target_repos if r.strip()) or ("github-gardenning",)
    repos_yaml = "[" + ", ".join(repos) + "]"

    if doc_type == "decision":
        stem = norm_slug if norm_slug.endswith("-decision") else f"{norm_slug}-decision"
        rel_path = f"{date_str}-{stem}.md"
        content = (
            "---\n"
            "doc_type: decision\n"
            f"title: {eff_title}\n"
            "status: proposed\n"
            f"created_date: '{date_str}'\n"
            f"updated_date: '{date_str}'\n"
            f"target_repos: {repos_yaml}\n"
            "---\n\n"
            f"# {eff_title}\n\n"
            f"- **작성일**: `{date_str}` · **상태**: `proposed` · **대상**: `{', '.join(repos)}`\n\n"
            "## 1. 왜 필요한가 (Why · 문제와 배경)\n\n"
            "- 해결하려는 실제 문제와 기존 방식의 한계를 기록합니다.\n\n"
            "## 2. 어떻게 동작하는가 (How · 원리와 입출력)\n\n"
            "- 입력(`In`) -> 처리(`Process`) -> 출력(`Out`) 구조와 후보 비교를 기록합니다.\n\n"
            "## 3. 무엇으로 확인하는가 (Verify · 판정 기준)\n\n"
            "- 통과 판정 명령과 정량 지표를 기록합니다.\n\n"
            "## 4. 어디까지이고 대가·한계는 무엇인가 (Limit & Trade-off)\n\n"
            "- 의도적 비목표(Non-Goal)와 감수하는 복잡도·한계를 기록합니다.\n"
        )
        return rel_path, content

    if doc_type == "note":
        for reserved in ("-decision", "-retrospective", "-prompt"):
            if norm_slug.endswith(reserved):
                raise ValueError(f"`note` slug cannot end with `{reserved}`; use the dedicated doc_type instead")
        rel_path = f"{date_str}-{norm_slug}.md"
        content = (
            "---\n"
            "doc_type: note\n"
            f"title: {eff_title}\n"
            "status: draft\n"
            f"created_date: '{date_str}'\n"
            f"updated_date: '{date_str}'\n"
            f"target_repos: {repos_yaml}\n"
            "---\n\n"
            f"# {eff_title}\n\n"
            f"- **작성일**: `{date_str}` · **대상**: `{', '.join(repos)}`\n\n"
            "## 1. 배경 및 목적 (Context)\n\n"
            "- 탐구 주제와 질문을 기록합니다.\n\n"
            "## 2. 조사 근거 및 관측 (Evidence)\n\n"
            "- 참조 파일·CLI 출력·문헌 근거를 기록합니다.\n\n"
            "## 3. 분석 및 결론 (Analysis & Conclusion)\n\n"
            "- 핵심 통찰과 후속 과제를 정리합니다.\n"
        )
        return rel_path, content

    if doc_type == "prompt":
        stem = norm_slug if norm_slug.endswith("-prompt") else f"{norm_slug}-prompt"
        rel_path = f"{date_str}-{stem}.md"
        content = (
            "---\n"
            "doc_type: prompt\n"
            f"title: {eff_title}\n"
            "status: draft\n"
            f"created_date: '{date_str}'\n"
            f"updated_date: '{date_str}'\n"
            f"target_repos: {repos_yaml}\n"
            "---\n\n"
            f"# {eff_title}\n\n"
            "## 1. 목적 및 역할 (Role & Purpose)\n\n"
            "- 이 프롬프트가 수행하는 역할과 달성 목표를 명시합니다.\n\n"
            "## 2. 입력 변수 (Input)\n\n"
            "- 호출 시 주입하는 컨텍스트와 파라미터를 명시합니다.\n\n"
            "## 3. 제약 및 금지 규칙 (Constraints)\n\n"
            "- 절대 위반해서는 안 되는 경계·금지 사항을 명시합니다.\n\n"
            "## 4. 기대 출력 형식 (Output)\n\n"
            "- 반환 형식(JSON/Markdown/diff)과 필수 필드를 명시합니다.\n\n"
            "## 5. 검증 예시 (Examples & Verify)\n\n"
            "```text\n"
            "입력 예시 -> 기대 출력 요약\n"
            "```\n"
        )
        return rel_path, content

    if doc_type == "retrospective":
        stem = norm_slug if norm_slug.endswith("-retrospective") else f"{norm_slug}-retrospective"
        rel_path = f"{date_str}-{stem}.md"
        content = (
            "---\n"
            "doc_type: retrospective\n"
            f"title: {eff_title}\n"
            "status: draft\n"
            f"created_date: '{date_str}'\n"
            f"updated_date: '{date_str}'\n"
            f"target_repos: {repos_yaml}\n"
            "---\n\n"
            f"# {eff_title}\n\n"
            "## 1. 사실 타임라인 (Timeline & Facts)\n\n"
            "- 커밋·실측·장애 발생 경과를 사실 위주로 기록합니다.\n\n"
            "## 2. 잘된 점 (Keep)\n\n"
            "- 유지·확장할 효과적인 관행을 기록합니다.\n\n"
            "## 3. 문제 및 근본 원인 (Problem & RCA)\n\n"
            "- 증상(Failure)과 근본 결함(Fault)을 분리해 기록합니다.\n\n"
            "## 4. 재발 방지 액션 및 게이트 (Try & Action)\n\n"
            "- 말로 남기는 규칙 대신 결정론적 검사·테스트로 고정할 조치를 기록합니다.\n"
        )
        return rel_path, content

    if doc_type == "runbook":
        rel_path = f"runbooks/{norm_slug}.md"
        content = (
            "---\n"
            "doc_type: runbook\n"
            f"title: {eff_title}\n"
            "status: active\n"
            f"created_date: '{date_str}'\n"
            f"updated_date: '{date_str}'\n"
            f"owner: {owner}\n"
            "---\n\n"
            f"# {eff_title}\n\n"
            "## 1. 사전 조건 (Prerequisites)\n\n"
            "- 실행 전 필요한 도구·권한·상태 확인 명령을 명시합니다.\n\n"
            "## 2. 단계별 실행 절차 (Procedure)\n\n"
            "```sh\n"
            "garden verify --check-only --with-linters\n"
            "```\n\n"
            "## 3. 성공 판정 기준 (Verify)\n\n"
            "- 기대 종료 코드(`exit 0`)와 검증 출력을 명시합니다.\n\n"
            "## 4. 장애 대응 및 롤백 (Triage & Rollback)\n\n"
            "- 실패 유형별 즉시 복구 절차와 롤백 명령을 명시합니다.\n"
        )
        return rel_path, content

    if doc_type == "todo":
        seq = next_todo_number(garden_dir) if garden_dir is not None else 1
        todo_id = f"TODO-{seq:03d}"
        rel_path = f"todo/{seq:03d}-{norm_slug}.md"
        primary_repo = repos[0]
        content = (
            "---\n"
            "doc_type: todo\n"
            f"id: {todo_id}\n"
            f"title: {eff_title}\n"
            "status: open\n"
            f"priority: {priority}\n"
            f"owner: {owner}\n"
            f"target_repo: {primary_repo}\n"
            f"created_date: '{date_str}'\n"
            f"updated_date: '{date_str}'\n"
            "---\n\n"
            f"# {todo_id}. {eff_title}\n\n"
            f"- **상태**: `open` · **우선순위**: `{priority}` · **담당**: `{owner}` · **대상**: `{primary_repo}`\n\n"
            "## 1. 왜 필요한가 (`Why`)\n\n"
            "- 이 후속 과제가 해결하려는 문제와 배경을 기록합니다.\n\n"
            "## 2. 어떻게 동작하는가 (`How`)\n\n"
            "- 구현 방법과 입출력 계약을 기록합니다.\n\n"
            "## 3. 무엇으로 확인하는가 (`Verify`)\n\n"
            "- 완료 판정 테스트와 검증 명령을 기록합니다.\n\n"
            "## 4. 경계 및 한계 (`Limit`)\n\n"
            "- 의도적 비목표와 감수하는 한계를 기록합니다.\n"
        )
        return rel_path, content

    if doc_type == "tech-stack":
        if category not in TECH_STACK_CATEGORIES:
            allowed_cats = ", ".join(sorted(TECH_STACK_CATEGORIES))
            raise ValueError(f"invalid category `{category}` (allowed: {allowed_cats})")
        if radar_ring not in TECH_STACK_RADAR_RINGS:
            raise ValueError(f"invalid radar_ring `{radar_ring}` (allowed: adopt, trial, assess, hold)")
        eff_purls = purls or (f"pkg:pypi/{norm_slug}",)
        purls_yaml = "[" + ", ".join(eff_purls) + "]"
        rel_path = f"catalog/tech-stack/{norm_slug}.md"
        gh_line = f"github_url: {github_url}\n" if github_url else ""
        links_md = f"[공식 문서]({docs_url})" + (f" · [GitHub 원본]({github_url})" if github_url else "")
        content = (
            "---\n"
            "doc_type: tech-stack\n"
            f"purls: {purls_yaml}\n"
            f"name: {eff_title}\n"
            f"title: {eff_title}\n"
            f"category: {category}\n"
            f"radar_ring: {radar_ring}\n"
            "status: active\n"
            f"docs_url: {docs_url}\n"
            f"{gh_line}"
            f"created_date: '{date_str}'\n"
            f"updated_date: '{date_str}'\n"
            "---\n\n"
            f"# {eff_title}\n\n"
            f"- **카테고리**: `{category}` · **레이더**: `{radar_ring}` · **공식 링크**: {links_md}\n\n"
            "## 1. 핵심 기능 및 특징 (Features)\n\n"
            "- 이 런타임/라이브러리가 제공하는 핵심 기능과 기술적 특징을 요약합니다.\n\n"
            "## 2. 선택 이유 및 대안 비교 (Why)\n\n"
            "- 어떤 대안과 비교했고 왜 이 도구를 채택했는지 기록합니다.\n\n"
            "## 3. 트레이드오프 및 한계 (Trade-offs & Limits)\n\n"
            "- 도입으로 감수하는 제약·복잡도·한계를 명시합니다.\n\n"
            "## 4. 업데이트 · 버전 정책 (Update Policy)\n\n"
            "- 버전 고정 위치(`.tool-versions` / `pyproject.toml` / `Dependabot`)와 갱신 주기를 기록합니다.\n"
        )
        return rel_path, content

    # doc_type == "reference"
    ref_file = norm_slug.upper().replace("-", "_") + ".md"
    rel_path = f"ref/{ref_file}"
    content = (
        "---\n"
        "doc_type: reference\n"
        f"title: {eff_title}\n"
        "status: active\n"
        f"created_date: '{date_str}'\n"
        f"updated_date: '{date_str}'\n"
        "---\n\n"
        f"# {eff_title}\n\n"
        "## 1. 원문 격리 원칙 및 적용 기준\n\n"
        "- 유료 원서·PDF 원문은 `.gitignore`로 격리하고, 이 기준서에 검증된 식별자와 적용 규칙만 기록합니다.\n\n"
        "## 2. 검증된 출처 색인\n\n"
        "| ID | 출처 · 제목 | 식별자 (`ISBN` / `DOI` / `arXiv` / `PEP`) | 적용 규칙 |\n"
        "| :---: | :--- | :--- | :--- |\n"
        "| `REF-01` | 출처 제목 | 식별자 기입 | 적용 규칙 요약 |\n"
    )
    return rel_path, content
