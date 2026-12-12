# ---
# title: garden-check-links
# description: 관리 문서·린트 대상 수집, 마크다운 링크 파서, 로컬 절대경로·상대 링크 무결성 검사
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] 문서 링크 파싱·로컬 `/Users/` 절대경로 차단·상대 경로 탈출(`.bak` 포함) 검증을
#   독립 모듈로 분리해 복잡도를 낮추고 경계 파서의 단위·속성 테스트를 명확히 유지한다.
# [동작] 입력: garden_dir·린트 대상 파일 목록 → 처리: CommonMark 펜스·인라인 코드 제외 후
#   로컬 절대경로와 상대 링크 대상 경로 해석·경계 검사 → 출력: CheckResult.
# [확인] tests/test_garden.py·test_properties.py·ruff C901<=10/E501<=99 통과로 확인.
# [한계] 외부 HTTP/HTTPS 도달성 검사는 비결정성을 막기 위해 수행하지 않고 로컬 경로만 검사한다.
"""Managed file discovery, Markdown link extraction, and local/relative link integrity checks."""

from __future__ import annotations

import pathlib
import re
from collections.abc import Iterator, Sequence
from urllib.parse import unquote

from garden.catalog import DATED_NOTE_RE
from garden.check.models import (
    LINT_DATED_NOTES_SINCE,
    LIVE_LINT_FILES,
    LIVE_MANAGED_FILES,
    CheckResult,
)
from garden.markers import iter_lines_with_fence_state

LOCAL_ABS_PATH_RE = re.compile(
    r"(?:file:///Users/[^\s)>\"'`]+|/Users/[A-Za-z0-9._-]+(?:/[^\s)>\"'`]*)?)",
    re.IGNORECASE,
)
INLINE_CODE_RE = re.compile(r"(`+)(?:(?!\1).)*?\1")
_LINT_SUBDIRS: tuple[str, ...] = ("todo", "runbooks", "ref", "catalog/tech-stack")


def resolve_managed_files(garden_dir: pathlib.Path) -> tuple[str, ...]:
    """Return core managed docs plus todo/README.md and runbooks/ci-operations.md if present."""
    files = list(LIVE_MANAGED_FILES)
    if (garden_dir / "todo").is_dir():
        files.append("todo/README.md")
    runbook = garden_dir / "runbooks" / "ci-operations.md"
    if (
        runbook.is_file()
        and "<!-- AUTO:BEGIN " in runbook.read_text(encoding="utf-8", errors="ignore")
    ):
        files.append("runbooks/ci-operations.md")
    return tuple(files)


def _strip_inline_code(line: str) -> str:
    """Remove inline backtick spans so prose examples do not trigger link/path false positives."""
    return INLINE_CODE_RE.sub("", line)


def _collect_subdir_md_files(
    garden_dir: pathlib.Path,
    sub: str,
    seen: set[str],
) -> list[str]:
    sub_dir = garden_dir / sub
    if not sub_dir.is_dir():
        return []
    found: list[str] = []
    for p in sorted(sub_dir.iterdir(), key=lambda x: x.name):
        if p.is_file() and p.suffix.lower() == ".md" and ".bak" not in p.name.lower():
            rel = f"{sub}/{p.name}"
            if rel not in seen:
                found.append(rel)
                seen.add(rel)
    return found


def _collect_lint_files(
    garden_dir: pathlib.Path,
    base_files: Sequence[str] = LIVE_LINT_FILES,
) -> tuple[str, ...]:
    """Combine live core docs with all dated notes from LINT_DATED_NOTES_SINCE onward."""
    files = list(base_files)
    seen = set(files)
    for p in sorted(garden_dir.iterdir(), key=lambda x: x.name):
        if not p.is_file() or p.name.lower().endswith(".bak"):
            continue
        m = DATED_NOTE_RE.match(p.name)
        if m and m.group(1) >= LINT_DATED_NOTES_SINCE and p.name not in seen:
            files.append(p.name)
            seen.add(p.name)
    for sub in _LINT_SUBDIRS:
        files.extend(_collect_subdir_md_files(garden_dir, sub, seen))
    return tuple(files)


def _extract_angle_link(line: str, start: int) -> tuple[str | None, int]:
    end_angle = line.find(">", start + 1)
    if end_angle == -1:
        return None, start
    close_paren = line.find(")", end_angle + 1)
    next_idx = (close_paren + 1) if close_paren != -1 else (end_angle + 1)
    return line[start + 1 : end_angle].strip(), next_idx


def _scan_balanced_paren_end(line: str, start: int) -> int:
    depth = 0
    j = start
    n = len(line)
    while j < n:
        ch = line[j]
        if ch == "\\" and j + 1 < n:
            j += 2
            continue
        if ch == "(":
            depth += 1
        elif ch == ")":
            if depth == 0:
                return j
            depth -= 1
        j += 1
    return n


def _iter_markdown_link_targets(line: str) -> Iterator[str]:
    """Extract Markdown link destinations, handling <...>, balanced parens, and nested badges."""
    n = len(line)
    idx = 0
    while idx < n:
        pos = line.find("](", idx)
        if pos == -1 or pos + 2 >= n:
            break
        start = pos + 2
        if line[start] == "<":
            target, next_idx = _extract_angle_link(line, start)
            if target is not None:
                yield target
                idx = next_idx
                continue
        end_j = _scan_balanced_paren_end(line, start)
        if end_j < n and line[end_j] == ")":
            raw_inner = line[start:end_j].strip()
            if raw_inner:
                yield raw_inner.split()[0]
            idx = end_j + 1
        else:
            idx = start


def _check_local_absolute_paths(
    garden_dir: pathlib.Path,
    lint_files: Sequence[str],
) -> CheckResult:
    hits: list[str] = []
    for rel in lint_files:
        path = garden_dir / rel
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for lineno, line, _, in_fence in iter_lines_with_fence_state(text):
            if in_fence:
                continue
            cleaned = _strip_inline_code(line)
            for match in LOCAL_ABS_PATH_RE.finditer(cleaned):
                hits.append(f"{rel}:{lineno}: {match.group(0)}")

    if hits:
        return CheckResult(
            check_id="lint.local_absolute_paths",
            status="FAIL",
            summary=f"{len(hits)} hardcoded /Users/... path(s) in live docs",
            details=tuple(hits[:20]),
        )
    return CheckResult(
        check_id="lint.local_absolute_paths",
        status="PASS",
        summary=f"0 hardcoded /Users/... paths across {len(lint_files)} live docs",
    )


def _validate_single_link_target(
    rel: str,
    lineno: int,
    path: pathlib.Path,
    garden_root: pathlib.Path,
    raw_target: str,
) -> tuple[bool, str | None]:
    if not raw_target or raw_target.startswith(("#", "http://", "https://", "mailto:")):
        return False, None
    if raw_target.lower().startswith("file://"):
        return False, f"{rel}:{lineno}: forbidden file:// link `{raw_target}`"
    target_path_part = raw_target.split("#", 1)[0].split("?", 1)[0]
    if not target_path_part:
        return False, None
    decoded = unquote(target_path_part)
    if ".bak" in decoded.lower():
        return True, f"{rel}:{lineno}: link to quarantined .bak file `{target_path_part}`"
    if pathlib.PurePosixPath(decoded).is_absolute():
        return True, f"{rel}:{lineno}: absolute OS path link `{target_path_part}`"
    resolved = (path.parent / decoded).resolve()
    try:
        resolved.relative_to(garden_root)
    except ValueError:
        return True, f"{rel}:{lineno}: link escapes repo root `{target_path_part}`"
    if not resolved.exists():
        return True, f"{rel}:{lineno}: broken link `{target_path_part}`"
    return True, None


def _check_relative_links(
    garden_dir: pathlib.Path,
    lint_files: Sequence[str],
) -> CheckResult:
    broken: list[str] = []
    checked = 0
    garden_root = garden_dir.resolve()

    for rel in lint_files:
        path = garden_dir / rel
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for lineno, line, _, in_fence in iter_lines_with_fence_state(text):
            if in_fence:
                continue
            for raw_target in _iter_markdown_link_targets(_strip_inline_code(line)):
                counted, err = _validate_single_link_target(
                    rel, lineno, path, garden_root, raw_target
                )
                if counted:
                    checked += 1
                if err is not None:
                    broken.append(err)

    if broken:
        return CheckResult(
            check_id="lint.relative_links",
            status="FAIL",
            summary=f"{len(broken)} broken relative link(s) out of {checked} checked",
            details=tuple(broken[:20]),
        )
    return CheckResult(
        check_id="lint.relative_links",
        status="PASS",
        summary=f"{checked} relative links verified across {len(lint_files)} live docs",
    )
