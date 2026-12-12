# ---
# title: garden-check-integrity
# description: 마커 드리프트·프로필 미러·SVG 배지(XXE 가드)·3×3 단조성·MANIFEST·문서 게이트 실행기
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] 저장소 전체 무결성 게이트(9개 검사)의 실행과 XXE 차단 SVG 배지 검증을 링크 린터·모델과
#   분리해 파일 크기·복잡도 한도를 지키면서 결정론적 종료 코드 0/1을 보장한다.
# [동작] 입력: garden_dir·GardenCatalog·WorkspaceSnapshot·AUTO 블록 → 처리: 9개 읽기 전용
#   무결성 검사(단조성·마커·스키마·명령·경로·링크·미러·SVG 배지·MANIFEST) 실행 → 출력: CheckReport.
# [확인] tests/test_garden.py·test_regression.py·ruff C901<=10/E501<=99 통과로 확인.
# [한계] 읽기 전용 로컬 파일·스냅샷만 검증하며 외부 네트워크 요청이나 디스크 수정은 하지 않는다.
"""Deterministic read-only integrity checks and gate orchestrator for github-gardenning."""

from __future__ import annotations

import difflib
import hashlib
import pathlib
from collections.abc import Mapping, Sequence
from xml.etree import ElementTree

from garden.badges import build_managed_badges
from garden.catalog import GardenCatalog
from garden.check.links import (
    _check_local_absolute_paths,
    _check_relative_links,
    _collect_lint_files,
    resolve_managed_files,
)
from garden.check.models import CheckReport, CheckResult
from garden.doc_commands import validate_doc_commands
from garden.markdown import validate_repository_markdown
from garden.markers import MarkerError, find_marker_ids, patch_markers
from garden.pages import validate_svg_safe
from metrics.matrix import verify_monotonicity
from metrics.models import WorkspaceSnapshot


def _check_monotonicity() -> CheckResult:
    ok = verify_monotonicity()
    summary = (
        "3x3 9-cell Cox/Taggart monotonicity invariant OK"
        if ok
        else "monotonicity violated"
    )
    return CheckResult(
        check_id="metrics.monotonicity",
        status="PASS" if ok else "FAIL",
        summary=summary,
    )


def _count_diff_changes(rel: str, current: str, expected: str) -> int:
    diff_lines = difflib.unified_diff(
        current.splitlines(),
        expected.splitlines(),
        fromfile=f"{rel} (disk)",
        tofile=f"{rel} (expected)",
        lineterm="",
    )
    return sum(
        1
        for ln in diff_lines
        if ln.startswith(("+", "-")) and not ln.startswith(("+++", "---"))
    )


def _check_single_managed_file(
    garden_dir: pathlib.Path,
    rel: str,
    blocks: Mapping[str, str],
) -> tuple[int, str | None]:
    path = garden_dir / rel
    if not path.is_file():
        return 0, f"{rel}: missing managed file"
    current = path.read_text(encoding="utf-8")
    try:
        ids = find_marker_ids(current)
        unknown = [bid for bid in ids if bid not in blocks]
        if unknown:
            return 0, f"{rel}: unknown AUTO marker ID(s): {', '.join(unknown)}"
        expected, patched = patch_markers(current, blocks)
    except MarkerError as exc:
        return 0, f"{rel}: malformed marker ({exc})"
    if not ids:
        return len(patched), f"{rel}: no AUTO:BEGIN/END markers declared"
    if current == expected:
        return len(patched), None
    changed = _count_diff_changes(rel, current, expected)
    patched_csv = ", ".join(patched)
    if changed == 0:
        return len(patched), f"{rel}: trailing newline or line-ending drift across {patched_csv}"
    return len(patched), f"{rel}: marker drift ({changed} +/- lines differ across {patched_csv})"


def _check_markers_drift(
    garden_dir: pathlib.Path,
    blocks: Mapping[str, str],
    managed_files: Sequence[str] | None = None,
) -> CheckResult:
    target_files = (
        tuple(managed_files) if managed_files is not None else resolve_managed_files(garden_dir)
    )
    drifts: list[str] = []
    checked_blocks = 0
    for rel in target_files:
        n_patched, err = _check_single_managed_file(garden_dir, rel, blocks)
        checked_blocks += n_patched
        if err is not None:
            drifts.append(err)

    if drifts:
        return CheckResult(
            check_id="markers.drift",
            status="FAIL",
            summary=f"{len(drifts)} managed file(s) out of sync (run `python3 -m garden sync`)",
            details=tuple(drifts),
        )
    summary = (
        f"{len(target_files)} managed files / {checked_blocks} AUTO blocks match byte-for-byte"
    )
    return CheckResult(check_id="markers.drift", status="PASS", summary=summary)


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
    h_local, h_up = _sha256(local_profile), _sha256(upstream_profile)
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
        issues.append(
            f".opensource leakage={cd.opensource_leak_files:,} files out of {cd.total_files:,}"
        )
    issues.extend(f"audit_warning: {w}" for w in cd.audit_warnings)
    if issues:
        status = "FAIL" if strict_upstream else "WARN"
        summary = (
            f"MANIFEST.json loaded ({cd.clean_files:,} clean / "
            f"{cd.extracted_prompt_count:,} prompts) with {len(issues)} upstream issue(s)"
        )
        return CheckResult(
            check_id="upstream.central_docs_health",
            status=status,
            summary=summary,
            details=tuple(issues),
        )
    summary = (
        f"MANIFEST.json clean ({cd.total_files:,} files, "
        f"{cd.extracted_prompt_count:,} prompts, 0 warnings)"
    )
    return CheckResult(check_id="upstream.central_docs_health", status="PASS", summary=summary)


def _validate_managed_badge_svg(garden_dir: pathlib.Path, rel: str, want: str) -> str | None:
    path = garden_dir / rel
    if not path.is_file():
        return f"{rel}: missing generated SVG badge"
    actual = path.read_text(encoding="utf-8", errors="ignore")
    upper_xml = actual.upper()
    if "<!DOCTYPE" in upper_xml or "<!ENTITY" in upper_xml:
        return f"{rel}: unsafe XML DOCTYPE/ENTITY declaration rejected"
    try:
        ElementTree.fromstring(actual)
    except ElementTree.ParseError as exc:
        return f"{rel}: invalid XML ({exc})"
    if actual != want:
        return f"{rel}: SVG out of sync with live metrics (run `garden sync`)"
    return None


def _validate_unmanaged_badges(
    garden_dir: pathlib.Path,
    expected: Mapping[str, str],
) -> list[str]:
    issues: list[str] = []
    badges_dir = garden_dir / "badges"
    if not badges_dir.is_dir():
        return issues
    for svg in sorted(badges_dir.iterdir(), key=lambda x: x.name):
        if svg.suffix.lower() != ".svg" or ".bak" in svg.name.lower():
            continue
        rel_svg = f"badges/{svg.name}"
        if svg.is_symlink():
            issues.append(f"{rel_svg}: symlink SVG badge rejected")
            continue
        if rel_svg not in expected:
            try:
                validate_svg_safe(svg)
            except ValueError as exc:
                issues.append(f"{rel_svg}: {exc}")
    return issues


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
        err = _validate_managed_badge_svg(garden_dir, rel, want)
        if err is not None:
            drifted.append(err)
    drifted.extend(_validate_unmanaged_badges(garden_dir, expected))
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
        summary = (
            f"{len(report.violations)} Markdown schema violation(s) "
            f"across {len(report.checked_files)} docs"
        )
        return CheckResult(
            check_id="lint.markdown_schema",
            status="FAIL",
            summary=summary,
            details=tuple(v.format_line() for v in report.violations[:20]),
        )
    summary = (
        f"{len(report.checked_files)} governed Markdown docs pass 10-type schema "
        f"(preserved {len(report.skipped_legacy)} legacy snapshots)"
    )
    return CheckResult(check_id="lint.markdown_schema", status="PASS", summary=summary)


def _check_doc_commands(garden_dir: pathlib.Path) -> CheckResult:
    report = validate_doc_commands(garden_dir)
    if report.violations:
        summary = (
            f"{len(report.violations)} invalid documented CLI command(s) "
            f"across {report.files_checked} docs"
        )
        return CheckResult(
            check_id="lint.doc_commands",
            status="FAIL",
            summary=summary,
            details=tuple(v.format_line() for v in report.violations[:20]),
        )
    summary = (
        f"{report.commands_checked} documented CLI command(s) verified against live parsers "
        f"({report.files_checked} docs)"
    )
    return CheckResult(check_id="lint.doc_commands", status="PASS", summary=summary)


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
