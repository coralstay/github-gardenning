# ---
# title: garden-markers
# description: CommonMark 코드펜스 인식 HTML 마커(AUTO:BEGIN/END) 멱등 문서 패처 및 공개 파사드
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-11'
# updated_date: '2026-12-12'
# ---
# [왜] 수기 서술(ADR·해석·트레이드오프)과 코드 블록 예시·개행 형식을 훼손하지 않으면서
#   사실 기반 AUTO 블록만 100% 결정론적으로 치환해야 한다.
# [동작] 입력: 마크다운 원문 + 블록 맵 → 처리: CommonMark 코드펜스를 건너뛰며
#   마커 무결성 검사 후 AUTO 블록만 치환(마커 외부 바이트·개행 보존) → 출력: 갱신된 마크다운.
# [확인] tests/test_garden.py·test_regression.py·test_properties.py·
#   test_fitness_and_mutation.py로 확인.
# [한계] 마커 바깥 수기 본문에 직접 하드코딩된 숫자는 자동 교정하지 않으며 I/O는 수행하지 않는다.
"""CommonMark-aware marker-bounded patcher and compatibility re-exports for block renderers."""

from __future__ import annotations

import re
from collections.abc import Iterator, Mapping

from garden.markers_render import (
    LIVING_DOC_ROLES,
    _esc_cell,
    build_managed_blocks,
    render_handoff_live_status,
    render_metrics_snapshot_block,
    render_readme_garden_inventory,
    render_readme_live_snapshot,
    render_readme_maps_table,
    render_todo_index,
    render_unified_report,
)

BEGIN_RE = re.compile(r"^\s*<!--\s*AUTO:BEGIN\s+([A-Z0-9_:-]+)\s*-->\s*$")
END_RE = re.compile(r"^\s*<!--\s*AUTO:END\s+([A-Z0-9_:-]+)\s*-->\s*$")
_FENCE_OPEN_RE = re.compile(r"^[ \t>]*(`{3,}|~{3,})(.*)$")

__all__ = [
    "BEGIN_RE",
    "END_RE",
    "LIVING_DOC_ROLES",
    "_FENCE_OPEN_RE",
    "MarkerError",
    "_esc_cell",
    "build_managed_blocks",
    "find_marker_ids",
    "iter_lines_with_fence_state",
    "patch_markers",
    "render_handoff_live_status",
    "render_metrics_snapshot_block",
    "render_readme_garden_inventory",
    "render_readme_live_snapshot",
    "render_readme_maps_table",
    "render_todo_index",
    "render_unified_report",
]


class MarkerError(ValueError):
    """Raised when AUTO:BEGIN / AUTO:END markers are malformed, nested, or duplicated."""


def _split_eol(raw_line: str) -> tuple[str, str]:
    if raw_line.endswith("\r\n"):
        return raw_line[:-2], "\r\n"
    if raw_line.endswith("\n"):
        return raw_line[:-1], "\n"
    if raw_line.endswith("\r"):
        return raw_line[:-1], "\r"
    return raw_line, ""


def _parse_fence_open(body: str) -> tuple[str, int] | None:
    match = _FENCE_OPEN_RE.match(body)
    if not match:
        return None
    marker, info = match.group(1), match.group(2)
    # CommonMark: backtick fence info string cannot contain backticks
    if marker[0] == "`" and "`" in info:
        return None
    return marker[0], len(marker)


def _is_fence_close(body: str, fence_char: str, fence_len: int) -> bool:
    match = _FENCE_OPEN_RE.match(body)
    if not match:
        return False
    marker, rest = match.group(1), match.group(2)
    return marker[0] == fence_char and len(marker) >= fence_len and not rest.strip()


def iter_lines_with_fence_state(text: str) -> Iterator[tuple[int, str, str, bool]]:
    """Yield (lineno, line_no_eol, eol, in_fence) honoring CommonMark fences."""
    in_fence = False
    fence_char = ""
    fence_len = 0

    for lineno, raw_line in enumerate(text.splitlines(keepends=True), start=1):
        body, eol = _split_eol(raw_line)
        if not in_fence:
            opened = _parse_fence_open(body)
            if opened is not None:
                in_fence = True
                fence_char, fence_len = opened
                yield lineno, body, eol, True
            else:
                yield lineno, body, eol, False
            continue

        if _is_fence_close(body, fence_char, fence_len):
            in_fence = False
            fence_char = ""
            fence_len = 0
        yield lineno, body, eol, True


def _validate_marker_begin(
    lineno: int,
    block_id: str,
    active_id: str,
    seen: set[str],
) -> str:
    if active_id:
        raise MarkerError(
            f"line {lineno}: nested AUTO:BEGIN {block_id} inside open {active_id}"
        )
    if block_id in seen:
        raise MarkerError(f"line {lineno}: duplicate AUTO:BEGIN {block_id}")
    seen.add(block_id)
    return block_id


def _validate_marker_end(lineno: int, block_id: str, active_id: str) -> str:
    if not active_id:
        raise MarkerError(f"line {lineno}: unexpected AUTO:END {block_id} without AUTO:BEGIN")
    if block_id != active_id:
        raise MarkerError(
            f"line {lineno}: mismatched AUTO:END {block_id} (expected {active_id})"
        )
    return ""


def find_marker_ids(text: str) -> tuple[str, ...]:
    """Validate marker structure outside fenced code blocks and return ordered block IDs."""
    found: list[str] = []
    seen: set[str] = set()
    active_id = ""

    for lineno, line, _, in_fence in iter_lines_with_fence_state(text):
        if in_fence:
            continue
        m_begin = BEGIN_RE.match(line)
        if m_begin:
            active_id = _validate_marker_begin(lineno, m_begin.group(1), active_id, seen)
            found.append(active_id)
            continue
        m_end = END_RE.match(line)
        if m_end:
            active_id = _validate_marker_end(lineno, m_end.group(1), active_id)

    if active_id:
        raise MarkerError(f"unclosed AUTO:BEGIN {active_id} at end of file")
    return tuple(found)


def _append_patched_block(out: list[str], body_text: str, line_eol: str) -> None:
    body = body_text.rstrip("\r\n")
    if body:
        for bline in body.splitlines():
            out.append(bline + line_eol)


def patch_markers(text: str, blocks: Mapping[str, str]) -> tuple[str, tuple[str, ...]]:
    """Replace contents inside matching AUTO markers while preserving outer bytes and EOLs."""
    find_marker_ids(text)
    if not text:
        return text, ()

    out: list[str] = []
    patched: list[str] = []
    skipping = False
    default_eol = "\r\n" if "\r\n" in text else "\n"

    for _, line, eol, in_fence in iter_lines_with_fence_state(text):
        if not in_fence:
            m_begin = BEGIN_RE.match(line)
            if m_begin:
                block_id = m_begin.group(1)
                line_eol = eol or default_eol
                out.append(line + line_eol)
                skipping = block_id in blocks
                if skipping:
                    _append_patched_block(out, blocks[block_id], line_eol)
                    patched.append(block_id)
                continue
            if END_RE.match(line):
                skipping = False
                out.append(line + eol)
                continue

        if not skipping:
            out.append(line + eol)

    return "".join(out), tuple(patched)
