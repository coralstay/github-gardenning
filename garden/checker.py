# ---
# title: garden-checker
# description: 마커 드리프트·로컬 절대경로·상대 링크·프로필 미러·SVG 배지·3×3 단조성·MANIFEST 게이트
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-11'
# updated_date: '2026-12-12'
# ---
# [왜] 문서 드리프트·오타 마커·깨진 링크·외부 탈출·/Users/ 절대경로·손상 MANIFEST를
#   종료 코드 0/1의 결정론적 게이트로 차단한다.
# [동작] 입력: garden 디렉터리·GardenCatalog·WorkspaceSnapshot·옵션 → 처리: CommonMark 펜스·인라인 백틱을
#   구분하며 7개 무결성 검사를 읽기 전용 수행 → 출력: CheckReport(텍스트/JSON) 및 exit 0/1.
# [확인] tests/test_garden.py 및 tests/test_regression.py 각 PASS/WARN/FAIL 분기·경계 파서 테스트로 확인.
# [한계] 외부 HTTP/HTTPS 도달성 검사는 비결정성을 막기 위해 수행하지 않으며 로컬 경로와 해시만 검증한다.
"""Deterministic read-only integrity and drift gate for github-gardenning."""

from __future__ import annotations

import difflib
import hashlib
import json
import pathlib
import re
from collections.abc import Iterator, Mapping, Sequence
from dataclasses import asdict, dataclass
from urllib.parse import unquote
from xml.etree import ElementTree

from garden.badges import build_managed_badges
from garden.catalog import DATED_NOTE_RE, GardenCatalog
from garden.doc_commands import validate_doc_commands
from garden.markdown_schema import validate_repository_markdown
from garden.markers import (
    MarkerError,
    find_marker_ids,
    iter_lines_with_fence_state,
    patch_markers,
)
from garden.pages import validate_svg_safe
from metrics.matrix import verify_monotonicity
from metrics.models import WorkspaceSnapshot

LOCAL_ABS_PATH_RE = re.compile(
    r"(?:file:///Users/[^\s)>\"'`]+|/Users/[A-Za-z0-9._-]+(?:/[^\s)>\"'`]*)?)",
    re.IGNORECASE,
)
INLINE_CODE_RE = re.compile(r"(`+)(?:(?!\1).)*?\1")

LIVE_MANAGED_FILES: tuple[str, ...] = (
    "README.md",
    "PROJECT_LIMITS_AND_IDEAS.md",
    "CLAUDE_HANDOFF.md",
)


def resolve_managed_files(garden_dir: pathlib.Path) -> tuple[str, ...]:
    """Return mandatory core managed docs plus todo/README.md and runbooks/ci-operations.md when present."""
    files = list(LIVE_MANAGED_FILES)
    if (garden_dir / "todo").is_dir():
        files.append("todo/README.md")
    runbook = garden_dir / "runbooks" / "ci-operations.md"
    if runbook.is_file() and "<!-- AUTO:BEGIN " in runbook.read_text(encoding="utf-8", errors="ignore"):
        files.append("runbooks/ci-operations.md")
    return tuple(files)

LIVE_LINT_FILES: tuple[str, ...] = (
    "README.md",
    "METRICS_DESIGN.md",
    "PROJECT_LIMITS_AND_IDEAS.md",
    "GITHUB_PROFILE_README.md",
    "CLAUDE_HANDOFF.md",
    "TECH_STACK_CATALOG.md",
    "ref/README.md",
    "ref/PEP_REFERENCE.md",
    "ref/CI_CD_GATE_REFERENCE.md",
    "ref/AGENT_SE_PROCESS_REFERENCE.md",
)

LINT_DATED_NOTES_SINCE = "2026-12-01"


@dataclass(frozen=True)
class CheckResult:
    """Result of one deterministic check rule."""

    check_id: str
    status: str  # "PASS" | "WARN" | "FAIL" | "SKIP"
    summary: str
    details: tuple[str, ...] = ()


@dataclass(frozen=True)
class CheckReport:
    """Aggregated gate report across all deterministic checks."""

    generated_at: str
    results: tuple[CheckResult, ...]
    exit_code: int

    def to_dict(self) -> dict[str, object]:
        """Serialize CheckReport with Agent-Ergonomic summary envelope."""
        base = asdict(self)
        passed = sum(1 for r in self.results if r.status == "PASS")
        warned = sum(1 for r in self.results if r.status == "WARN")
        failed = sum(1 for r in self.results if r.status == "FAIL")
        skipped = sum(1 for r in self.results if r.status == "SKIP")
        return {
            "schema_version": "1.0.0",
            "tool": "garden",
            "command": "check",
            "verdict": "PASS" if self.exit_code == 0 else "FAIL",
            "summary": {
                "passed": passed,
                "warned": warned,
                "failed": failed,
                "skipped": skipped,
            },
            **base,
        }


def _strip_inline_code(line: str) -> str:
    """Remove inline backtick spans so prose examples do not trigger link/path false positives."""
    return INLINE_CODE_RE.sub("", line)


def _collect_lint_files(garden_dir: pathlib.Path, base_files: Sequence[str] = LIVE_LINT_FILES) -> tuple[str, ...]:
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
    for sub in ("todo", "runbooks", "ref", "catalog/tech-stack"):
        sub_dir = garden_dir / sub
        if sub_dir.is_dir():
            for p in sorted(sub_dir.iterdir(), key=lambda x: x.name):
                if p.is_file() and p.suffix.lower() == ".md" and ".bak" not in p.name.lower():
                    rel = f"{sub}/{p.name}"
                    if rel not in seen:
                        files.append(rel)
                        seen.add(rel)
    return tuple(files)


def _iter_markdown_link_targets(line: str) -> Iterator[str]:
    """Extract Markdown link destinations, handling <...>, balanced parens, and nested badge links."""
    n = len(line)
    idx = 0
    while idx < n:
        pos = line.find("](", idx)
        if pos == -1:
            break
        start = pos + 2
        if start >= n:
            break
        # Case 1: CommonMark angle-bracket destination `<path with spaces.md>`
        if line[start] == "<":
            end_angle = line.find(">", start + 1)
            if end_angle != -1:
                yield line[start + 1 : end_angle].strip()
                close_paren = line.find(")", end_angle + 1)
                idx = (close_paren + 1) if close_paren != -1 else (end_angle + 1)
                continue
        # Case 2: Balanced parentheses destination until closing `)` or title whitespace
        depth = 0
        j = start
        while j < n:
            ch = line[j]
            if ch == "\\" and j + 1 < n:
                j += 2
                continue
            if ch == "(":
                depth += 1
            elif ch == ")":
                if depth == 0:
                    break
                depth -= 1
            j += 1
        if j < n and line[j] == ")":
            raw_inner = line[start:j].strip()
            if raw_inner:
                dest = raw_inner.split()[0]
                yield dest
            idx = j + 1
        else:
            idx = start


def _check_monotonicity() -> CheckResult:
    ok = verify_monotonicity()
    return CheckResult(
        check_id="metrics.monotonicity",
        status="PASS" if ok else "FAIL",
        summary="3x3 9-cell Cox/Taggart monotonicity invariant OK" if ok else "monotonicity violated",
    )


def _check_markers_drift(
    garden_dir: pathlib.Path,
    blocks: Mapping[str, str],
    managed_files: Sequence[str] | None = None,
) -> CheckResult:
    target_files = tuple(managed_files) if managed_files is not None else resolve_managed_files(garden_dir)
    drifts: list[str] = []
    checked_blocks = 0

    for rel in target_files:
        path = garden_dir / rel
        if not path.is_file():
            drifts.append(f"{rel}: missing managed file")
            continue
        current = path.read_text(encoding="utf-8")
        try:
            ids = find_marker_ids(current)
            unknown = [bid for bid in ids if bid not in blocks]
            if unknown:
                drifts.append(f"{rel}: unknown AUTO marker ID(s): {', '.join(unknown)}")
                continue
            expected, patched = patch_markers(current, blocks)
        except MarkerError as exc:
            drifts.append(f"{rel}: malformed marker ({exc})")
            continue
        checked_blocks += len(patched)
        if not ids:
            drifts.append(f"{rel}: no AUTO:BEGIN/END markers declared")
            continue
        if current != expected:
            diff_lines = list(
                difflib.unified_diff(
                    current.splitlines(),
                    expected.splitlines(),
                    fromfile=f"{rel} (disk)",
                    tofile=f"{rel} (expected)",
                    lineterm="",
                )
            )
            changed = sum(
                1 for ln in diff_lines if ln.startswith(("+", "-")) and not ln.startswith(("+++", "---"))
            )
            if changed == 0:
                drifts.append(f"{rel}: trailing newline or line-ending drift across {', '.join(patched)}")
            else:
                drifts.append(f"{rel}: marker drift ({changed} +/- lines differ across {', '.join(patched)})")

    if drifts:
        return CheckResult(
            check_id="markers.drift",
            status="FAIL",
            summary=f"{len(drifts)} managed file(s) out of sync (run `python3 -m garden sync`)",
            details=tuple(drifts),
        )
    return CheckResult(
        check_id="markers.drift",
        status="PASS",
        summary=f"{len(target_files)} managed files / {checked_blocks} AUTO blocks match byte-for-byte",
    )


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
            cleaned = _strip_inline_code(line)
            for raw_target in _iter_markdown_link_targets(cleaned):
                if not raw_target or raw_target.startswith(("#", "http://", "https://", "mailto:")):
                    continue
                if raw_target.lower().startswith("file://"):
                    broken.append(f"{rel}:{lineno}: forbidden file:// link `{raw_target}`")
                    continue
                target_no_frag = raw_target.split("#", 1)[0]
                target_path_part = target_no_frag.split("?", 1)[0]
                if not target_path_part:
                    continue
                decoded = unquote(target_path_part)
                checked += 1
                if ".bak" in decoded.lower():
                    broken.append(f"{rel}:{lineno}: link to quarantined .bak file `{target_path_part}`")
                    continue
                if pathlib.PurePosixPath(decoded).is_absolute():
                    broken.append(f"{rel}:{lineno}: absolute OS path link `{target_path_part}`")
                    continue
                resolved = (path.parent / decoded).resolve()
                try:
                    resolved.relative_to(garden_root)
                except ValueError:
                    broken.append(f"{rel}:{lineno}: link escapes repo root `{target_path_part}`")
                    continue
                if not resolved.exists():
                    broken.append(f"{rel}:{lineno}: broken link `{target_path_part}`")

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


def _sha256(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _check_profile_mirror(
    garden_dir: pathlib.Path,
    workspace_dir: pathlib.Path | None,
) -> CheckResult:
    local_profile = garden_dir / "GITHUB_PROFILE_README.md"
    if not local_profile.is_file():
        return CheckResult(
            check_id="mirror.profile_readme",
            status="FAIL",
            summary="GITHUB_PROFILE_README.md missing in garden repo",
        )
    if workspace_dir is None:
        return CheckResult(
            check_id="mirror.profile_readme",
            status="SKIP",
            summary="skipped (--local-only / offline mode)",
        )
    upstream_profile = workspace_dir / ".github-profile" / "README.md"
    try:
        upstream_ok = upstream_profile.is_file()
    except OSError:
        upstream_ok = False
    if not upstream_ok:
        return CheckResult(
            check_id="mirror.profile_readme",
            status="SKIP",
            summary="upstream ~/githubs/.github-profile/README.md not accessible",
        )
    h_local = _sha256(local_profile)
    h_up = _sha256(upstream_profile)
    if h_local == h_up:
        return CheckResult(
            check_id="mirror.profile_readme",
            status="PASS",
            summary=f"SHA-256 match ({h_local[:16]})",
        )
    return CheckResult(
        check_id="mirror.profile_readme",
        status="FAIL",
        summary=f"SHA-256 mismatch: garden={h_local[:16]} vs .github-profile={h_up[:16]}",
    )


def _check_central_docs_health(
    snapshot: WorkspaceSnapshot,
    strict_upstream: bool = False,
) -> CheckResult:
    cd = snapshot.central_docs
    if cd is None or cd.status == "unavailable":
        return CheckResult(
            check_id="upstream.central_docs_health",
            status="SKIP",
            summary="MANIFEST.json unavailable (offline/isolated mode)",
        )
    if cd.status == "corrupt":
        return CheckResult(
            check_id="upstream.central_docs_health",
            status="FAIL",
            summary="MANIFEST.json is corrupted or malformed",
            details=cd.audit_warnings,
        )
    issues: list[str] = []
    if cd.opensource_leak_files > 0:
        issues.append(f".opensource leakage={cd.opensource_leak_files:,} files out of {cd.total_files:,}")
    for w in cd.audit_warnings:
        issues.append(f"audit_warning: {w}")

    if issues:
        status = "FAIL" if strict_upstream else "WARN"
        return CheckResult(
            check_id="upstream.central_docs_health",
            status=status,
            summary=(
                f"MANIFEST.json loaded ({cd.clean_files:,} clean / {cd.extracted_prompt_count:,} prompts) "
                f"with {len(issues)} upstream issue(s)"
            ),
            details=tuple(issues),
        )
    return CheckResult(
        check_id="upstream.central_docs_health",
        status="PASS",
        summary=f"MANIFEST.json clean ({cd.total_files:,} files, {cd.extracted_prompt_count:,} prompts, 0 warnings)",
    )


def _check_badges_drift(
    garden_dir: pathlib.Path,
    catalog: GardenCatalog,
    snapshot: WorkspaceSnapshot,
) -> CheckResult:
    expected = build_managed_badges(catalog, snapshot)
    if not expected:
        return CheckResult(
            check_id="badges.drift",
            status="SKIP",
            summary="skipped (offline/unavailable upstream inputs)",
        )
    drifted: list[str] = []
    for rel, want in sorted(expected.items()):
        path = garden_dir / rel
        if not path.is_file():
            drifted.append(f"{rel}: missing generated SVG badge")
            continue
        actual = path.read_text(encoding="utf-8", errors="ignore")
        upper_xml = actual.upper()
        if "<!DOCTYPE" in upper_xml or "<!ENTITY" in upper_xml:
            drifted.append(f"{rel}: unsafe XML DOCTYPE/ENTITY declaration rejected")
            continue
        try:
            ElementTree.fromstring(actual)
        except ElementTree.ParseError as exc:
            drifted.append(f"{rel}: invalid XML ({exc})")
            continue
        if actual != want:
            drifted.append(f"{rel}: SVG out of sync with live metrics (run `garden sync`)")

    # Also security-validate ALL unmanaged badges/*.svg (no symlinks, XXE, <script>, on*=, or /Users/)
    badges_dir = garden_dir / "badges"
    if badges_dir.is_dir():
        for svg in sorted(badges_dir.iterdir(), key=lambda x: x.name):
            if svg.suffix.lower() != ".svg" or ".bak" in svg.name.lower():
                continue
            rel_svg = f"badges/{svg.name}"
            if svg.is_symlink():
                drifted.append(f"{rel_svg}: symlink SVG badge rejected")
                continue
            if rel_svg not in expected:
                try:
                    validate_svg_safe(svg)
                except ValueError as exc:
                    drifted.append(f"{rel_svg}: {exc}")
    if drifted:
        return CheckResult(
            check_id="badges.drift",
            status="FAIL",
            summary=f"{len(drifted)} managed SVG badge(s) out of sync",
            details=tuple(drifted),
        )
    return CheckResult(
        check_id="badges.drift",
        status="PASS",
        summary=f"{len(expected)} managed SVG badge(s) match byte-for-byte",
    )


def _check_markdown_schema(garden_dir: pathlib.Path) -> CheckResult:
    report = validate_repository_markdown(garden_dir)
    if report.violations:
        return CheckResult(
            check_id="lint.markdown_schema",
            status="FAIL",
            summary=f"{len(report.violations)} Markdown schema violation(s) across {len(report.checked_files)} docs",
            details=tuple(v.format_line() for v in report.violations[:20]),
        )
    return CheckResult(
        check_id="lint.markdown_schema",
        status="PASS",
        summary=(
            f"{len(report.checked_files)} governed Markdown docs pass 10-type schema "
            f"(preserved {len(report.skipped_legacy)} legacy snapshots)"
        ),
    )


def _check_doc_commands(garden_dir: pathlib.Path) -> CheckResult:
    report = validate_doc_commands(garden_dir)
    if report.violations:
        return CheckResult(
            check_id="lint.doc_commands",
            status="FAIL",
            summary=f"{len(report.violations)} invalid documented CLI command(s) across {report.files_checked} docs",
            details=tuple(v.format_line() for v in report.violations[:20]),
        )
    return CheckResult(
        check_id="lint.doc_commands",
        status="PASS",
        summary=(
            f"{report.commands_checked} documented CLI command(s) verified against live parsers "
            f"({report.files_checked} docs)"
        ),
    )


def run_checks(
    garden_dir: pathlib.Path,
    catalog: GardenCatalog,
    snapshot: WorkspaceSnapshot,
    blocks: Mapping[str, str],
    workspace_dir: pathlib.Path | None = None,
    strict_upstream: bool = False,
) -> CheckReport:
    """Execute all deterministic integrity checks without modifying any files."""
    lint_files = _collect_lint_files(garden_dir)
    results = (
        _check_monotonicity(),
        _check_markers_drift(garden_dir, blocks),
        _check_markdown_schema(garden_dir),
        _check_doc_commands(garden_dir),
        _check_local_absolute_paths(garden_dir, lint_files),
        _check_relative_links(garden_dir, lint_files),
        _check_profile_mirror(garden_dir, workspace_dir),
        _check_badges_drift(garden_dir, catalog, snapshot),
        _check_central_docs_health(snapshot, strict_upstream=strict_upstream),
    )
    has_fail = any(r.status == "FAIL" for r in results)
    return CheckReport(
        generated_at=snapshot.generated_at,
        results=results,
        exit_code=1 if has_fail else 0,
    )


def _colorize(text: str, ansi_code: str, enabled: bool) -> str:
    if not enabled:
        return text
    return f"\x1b[{ansi_code}m{text}\x1b[0m"


def render_check_text(report: CheckReport, color: bool = False) -> str:
    """Render CheckReport as concise CLI gate table (respecting NO_COLOR / non-TTY)."""
    status_colors = {"PASS": "32", "WARN": "33", "FAIL": "31", "SKIP": "36"}
    lines: list[str] = [f"garden check ({report.generated_at})"]
    for r in report.results:
        badge = _colorize(f"[{r.status:4s}]", status_colors.get(r.status, "0"), color)
        lines.append(f"{badge} {r.check_id:30s} {r.summary}")
        for d in r.details:
            lines.append(f"       - {d}")
    passed = sum(1 for r in report.results if r.status == "PASS")
    warned = sum(1 for r in report.results if r.status == "WARN")
    failed = sum(1 for r in report.results if r.status == "FAIL")
    skipped = sum(1 for r in report.results if r.status == "SKIP")
    lines.append(
        f"Summary: {passed} passed, {warned} warned, {failed} failed, {skipped} skipped (exit {report.exit_code})"
    )
    return "\n".join(lines) + "\n"


def render_check_json(report: CheckReport) -> str:
    """Render CheckReport as canonical key-sorted JSON."""
    return json.dumps(report.to_dict(), ensure_ascii=False, indent=2, sort_keys=True) + "\n"
