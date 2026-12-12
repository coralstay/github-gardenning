# ---
# title: garden-markdown-lint-hygiene
# description: 마크다운 표·펜스·헤딩·GitHub GFM 수식·CJK 볼드 렌더링 안전성 순수 린터
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] 10종 마크다운 스키마 검증기에서 순수 문자열 기반 GFM 렌더링·위생 린터를 분리해
#   파일 크기와 결합도를 낮추고 I/O 없는 순수 코어 경계를 명확히 유지한다.
# [동작] 입력: 상대 경로·마크다운 본문·본문 시작 줄 번호 → 처리: LF/EOF·펜스 언어·헤딩 계층·
#   H1 단일성·GFM 파이프 표 열 수·GitHub MathJax·CommonMark CJK 볼드 검사 → 출력: 위반 목록.
# [확인] tests/test_markdown_schema.py·ruff C901<=10/E501<=99 통과로 확인.
# [한계] 정규식·라인 상태기계 기반 정적 린터이며 실제 GitHub HTML 렌더링 전체를 대체하지 않는다.
"""Pure functional Markdown hygiene and GitHub GFM rendering safety linters."""

from __future__ import annotations

import re
import unicodedata

from garden.markdown.frontmatter import SchemaViolation
from garden.markers import _FENCE_OPEN_RE, iter_lines_with_fence_state

_HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
_INLINE_CODE_RE = re.compile(r"(`+)(?:(?!\1).)*?\1")
_TABLE_SEP_CELL_RE = re.compile(r"^:?-{1,}:?$")
_ITALIC_SINGLE_DOLLAR_RE = re.compile(r"(?<!\*)\*[^*\n]*\$(?!`)[^$\n]+\$[^*\n]*\*(?!\*)")
_SINGLE_DOLLAR_MATH_RE = re.compile(r"(?<!\\)\$(?!`)([^$\n]+?)(?<!\\)\$")
_BACKTICK_DOLLAR_RE = re.compile(r"\$`[^`\n]+`\$")
_ASCII_PUNCT_SET = frozenset(r"""!"#$%&'()*+,-./:;<=>?@[\]^_`{|}~""")


def _split_table_cells(line: str) -> list[str]:
    """Split a pipe-table row per GFM §4.10 (unescaped `|` splits inside code/math too)."""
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
    sentinel_in_fence = False
    for _, _, _, in_fence in iter_lines_with_fence_state(text + "\n__EOF__\n"):
        sentinel_in_fence = in_fence
    return sentinel_in_fence


def _validate_single_table(
    rel_path: str,
    lines_outside: list[tuple[int, str]],
    start_idx: int,
    expected_cols: int,
) -> tuple[list[SchemaViolation], int]:
    violations: list[SchemaViolation] = []
    ln_sep, txt_sep = lines_outside[start_idx + 1]
    sep_cells = _split_table_cells(txt_sep.strip())
    if len(sep_cells) != expected_cols:
        msg = f"table separator has {len(sep_cells)} columns, header has {expected_cols}"
        violations.append(SchemaViolation(rel_path, ln_sep, "md.table_cols", msg))
    j = start_idx + 2
    prev_ln = ln_sep
    while j < len(lines_outside):
        ln_row, txt_row = lines_outside[j]
        if ln_row != prev_ln + 1 or not txt_row.strip().startswith("|"):
            break
        row_cells = _split_table_cells(txt_row.strip())
        if len(row_cells) != expected_cols:
            msg = f"table row has {len(row_cells)} columns, expected {expected_cols}"
            violations.append(SchemaViolation(rel_path, ln_row, "md.table_cols", msg))
        prev_ln = ln_row
        j += 1
    return violations, j


def validate_pipe_tables(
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
        s_hdr, s_sep = txt_hdr.strip(), txt_sep.strip()
        if s_hdr.startswith("|") and s_sep.startswith("|") and ln_sep == ln_hdr + 1:
            sep_cells = _split_table_cells(s_sep)
            if _is_table_separator(sep_cells):
                has_table = True
                hdr_cols = len(_split_table_cells(s_hdr))
                tbl_v, idx = _validate_single_table(rel_path, lines_outside, idx, hdr_cols)
                violations.extend(tbl_v)
                continue
        idx += 1
    return violations, has_table


def _is_cm_punct(ch: str) -> bool:
    if not ch:
        return False
    if ch in _ASCII_PUNCT_SET:
        return True
    return unicodedata.category(ch).startswith(("P", "S"))


def _match_inline_atom_end(line: str, idx: int) -> int:
    n = len(line)
    if line[idx] == "$" and idx + 1 < n and line[idx + 1] == "`":
        end = line.find("`$", idx + 2)
        return (end + 2) if end != -1 else -1
    if line[idx] == "`":
        j = idx
        while j < n and line[j] == "`":
            j += 1
        ticks = line[idx:j]
        end = line.find(ticks, j)
        return (end + len(ticks)) if end != -1 else -1
    return -1


def _mask_inline_atoms(line: str) -> list[bool]:
    n = len(line)
    in_atom = [False] * n
    i = 0
    while i < n:
        atom_end = _match_inline_atom_end(line, i)
        if atom_end != -1:
            for k in range(i, atom_end):
                in_atom[k] = True
            i = atom_end
            continue
        i += 1
    return in_atom


def _find_bold_delimiters(line: str) -> list[int]:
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
    inner = line[open_p + 2 : close_p]
    if not inner or inner[0].isspace() or inner[-1].isspace():
        return False
    before_ch = line[open_p - 1] if open_p > 0 else ""
    after_ch = line[close_p + 2] if close_p + 2 < len(line) else ""
    open_ok = (
        not _is_cm_punct(inner[0])
        or not before_ch
        or before_ch.isspace()
        or _is_cm_punct(before_ch)
    )
    close_ok = (
        not _is_cm_punct(inner[-1])
        or not after_ch
        or after_ch.isspace()
        or _is_cm_punct(after_ch)
    )
    return not (open_ok and close_ok)


def validate_cjk_bold(
    rel_path: str,
    lines_outside: list[tuple[int, str]],
) -> list[SchemaViolation]:
    """Detect CommonMark §6.2 punctuation-flanking bold spans that leak raw `**` on GitHub."""
    violations: list[SchemaViolation] = []
    cjk_msg = (
        "punctuation-flanking `**...**` adjacent to non-space text leaks literal `**` on GitHub; "
        "use `<strong>...</strong>` or move quotes outside"
    )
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
                violations.append(SchemaViolation(rel_path, lineno, "md.cjk_bold", cjk_msg))
                break
            si += 2
    return violations


def _check_math_line(rel_path: str, lineno: int, line: str) -> SchemaViolation | None:
    if "$" not in line:
        return None
    masked = _INLINE_CODE_RE.sub("", _BACKTICK_DOLLAR_RE.sub("", line))
    if "$" not in masked:
        return None
    if "$$" in masked and masked.strip() != "$$":
        msg = "single-line `$$...$$` breaks GitHub MathJax rendering; use fenced ```math block"
        return SchemaViolation(rel_path, lineno, "md.math_gfm", msg)
    if _ITALIC_SINGLE_DOLLAR_RE.search(masked):
        msg = "italic `*...$...$...*` breaks GitHub MathJax; use $`...`$ syntax inside emphasis"
        return SchemaViolation(rel_path, lineno, "md.math_gfm", msg)
    for match in _SINGLE_DOLLAR_MATH_RE.finditer(masked):
        expr = match.group(1)
        if "\\" in expr or "_" in expr or "^" in expr or "{" in expr:
            msg = f"fragile single-dollar math `${expr}$` breaks on GitHub; use $`{expr}`$"
            return SchemaViolation(rel_path, lineno, "md.math_gfm", msg)
    return None


def validate_github_math(
    rel_path: str,
    lines_outside: list[tuple[int, str]],
) -> list[SchemaViolation]:
    r"""Detect GitHub GFM MathJax render-breakers (single-line $$, italic $, fragile single-$)."""
    violations: list[SchemaViolation] = []
    for lineno, line in lines_outside:
        violation = _check_math_line(rel_path, lineno, line)
        if violation is not None:
            violations.append(violation)
    return violations


def _check_fence_opening(
    rel_path: str,
    lineno: int,
    line: str,
    *,
    require_lang: bool,
) -> SchemaViolation | None:
    m_open = _FENCE_OPEN_RE.match(line)
    if not m_open:
        return None
    info = m_open.group(2).strip()
    if require_lang and not info:
        msg = "fenced code block must declare a language info string (e.g. ```sh, ```text)"
        return SchemaViolation(rel_path, lineno, "md.fence_lang", msg)
    if info.lower() == "math" and line.startswith((" ", "\t")):
        msg = (
            "indented ```math block inside a list degrades to raw <pre lang='math'> on GitHub; "
            "place at column 0"
        )
        return SchemaViolation(rel_path, lineno, "md.math_gfm", msg)
    return None


def _record_heading(
    rel_path: str,
    lineno: int,
    line: str,
    h1_lines: list[int],
    h2_headings: list[str],
    prev_level: int,
) -> tuple[int, SchemaViolation | None]:
    m_h = _HEADING_RE.match(line)
    if not m_h:
        return prev_level, None
    level = len(m_h.group(1))
    title = m_h.group(2).strip()
    if level == 1:
        h1_lines.append(lineno)
    elif level == 2:
        h2_headings.append(title)
    violation: SchemaViolation | None = None
    if prev_level > 0 and level > prev_level + 1:
        msg = f"heading level skipped from H{prev_level} to H{level} (`{title}`)"
        violation = SchemaViolation(rel_path, lineno, "md.heading_jump", msg)
    return level, violation


def _scan_body_lines(
    rel_path: str,
    text: str,
    body_start_line: int,
) -> tuple[list[SchemaViolation], list[int], list[str], list[tuple[int, str]]]:
    violations: list[SchemaViolation] = []
    h1_lines: list[int] = []
    h2_headings: list[str] = []
    lines_outside: list[tuple[int, str]] = []
    prev_in_fence = False
    prev_level = 0
    for lineno, line, _, in_fence in iter_lines_with_fence_state(text):
        if lineno < body_start_line:
            continue
        if in_fence and not prev_in_fence:
            fv = _check_fence_opening(rel_path, lineno, line, require_lang=True)
            if fv is not None:
                violations.append(fv)
        prev_in_fence = in_fence
        if in_fence:
            continue
        lines_outside.append((lineno, line))
        prev_level, hv = _record_heading(
            rel_path, lineno, line, h1_lines, h2_headings, prev_level
        )
        if hv is not None:
            violations.append(hv)
    return violations, h1_lines, h2_headings, lines_outside


def validate_hygiene(
    rel_path: str,
    text: str,
    body_start_line: int,
) -> tuple[list[SchemaViolation], list[str], bool]:
    """Validate common Markdown hygiene rules and return (violations, h2_headings, has_table)."""
    violations: list[SchemaViolation] = []
    if "\r\n" in text:
        msg = "CRLF line endings forbidden; use LF (`\\n`)"
        violations.append(SchemaViolation(rel_path, 1, "md.eol", msg))
    if text and not text.endswith("\n"):
        eof_line = len(text.splitlines())
        violations.append(
            SchemaViolation(rel_path, eof_line, "md.eof", "file must end with a trailing newline")
        )

    scan_v, h1_lines, h2_headings, lines_outside = _scan_body_lines(
        rel_path, text, body_start_line
    )
    violations.extend(scan_v)
    if _has_unclosed_fence(text):
        eof_line = len(text.splitlines())
        violations.append(
            SchemaViolation(rel_path, eof_line, "md.fence_unclosed", "unclosed code fence at EOF")
        )
    if len(h1_lines) != 1:
        h1_ln = h1_lines[1] if len(h1_lines) > 1 else body_start_line
        msg = f"expected exactly 1 H1 heading, found {len(h1_lines)}"
        violations.append(SchemaViolation(rel_path, h1_ln, "md.h1_count", msg))

    table_violations, has_table = validate_pipe_tables(rel_path, lines_outside)
    violations.extend(table_violations)
    violations.extend(validate_github_math(rel_path, lines_outside))
    violations.extend(validate_cjk_bold(rel_path, lines_outside))
    return violations, h2_headings, has_table


def validate_github_rendering_only(rel_path: str, text: str) -> list[SchemaViolation]:
    """Validate GitHub GFM rendering safety (math, pipes, CJK bold) on snapshot/legacy docs."""
    violations: list[SchemaViolation] = []
    lines_outside: list[tuple[int, str]] = []
    prev_in_fence = False
    for lineno, line, _, in_fence in iter_lines_with_fence_state(text):
        if in_fence and not prev_in_fence:
            fv = _check_fence_opening(rel_path, lineno, line, require_lang=False)
            if fv is not None:
                violations.append(fv)
        prev_in_fence = in_fence
        if not in_fence:
            lines_outside.append((lineno, line))
    table_violations, _ = validate_pipe_tables(rel_path, lines_outside)
    violations.extend(table_violations)
    violations.extend(validate_github_math(rel_path, lines_outside))
    violations.extend(validate_cjk_bold(rel_path, lines_outside))
    return violations
