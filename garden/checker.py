# ---
# title: garden-checker
# description: 마커 드리프트·로컬 절대경로 금지·상대 링크 실재·프로필 미러 SHA-256·3×3 단조성·central-docs 건강도를 판정하는 읽기 전용 게이트
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-11'
# updated_date: '2026-12-11'
# ---
# [왜] 문서 드리프트·깨진 링크·머신 전용 절대경로(/Users/...) 재유입을 사람 눈이 아니라 종료 코드 0/1의 결정론적 게이트로 차단한다.
# [동작] 입력: garden 디렉터리·GardenCatalog·WorkspaceSnapshot·옵션 → 처리: 6개 무결성 검사를 읽기 전용 수행 → 출력: CheckReport(텍스트 또는 JSON) 및 exit 0/1.
# [확인] tests/test_garden.py 각 PASS/WARN/FAIL 분기 단위 테스트로 확인.
# [한계] 외부 HTTP/HTTPS URL 도달성 검사는 네트워크 의존을 배제하기 위해 수행하지 않으며 로컬 경로와 해시 일치만 검증한다.
"""Deterministic read-only integrity and drift gate for github-gardenning."""

from __future__ import annotations

import difflib
import hashlib
import json
import pathlib
import re
from dataclasses import asdict, dataclass
from typing import Dict, List, Mapping, Optional, Sequence, Tuple
from urllib.parse import unquote

from garden.catalog import GardenCatalog
from garden.markers import MarkerError, find_marker_ids, patch_markers
from metrics.matrix import verify_monotonicity
from metrics.models import WorkspaceSnapshot

LOCAL_ABS_PATH_RE = re.compile(r"(?:file:///Users/[^\s)>\"'`]+|/Users/[A-Za-z0-9._-]+/)")
MD_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
FENCE_RE = re.compile(r"^\s*(?:```|~~~)")

LIVE_MANAGED_FILES: Tuple[str, ...] = (
    "README.md",
    "PROJECT_LIMITS_AND_IDEAS.md",
    "CLAUDE_HANDOFF.md",
)

LIVE_LINT_FILES: Tuple[str, ...] = (
    "README.md",
    "PROJECT_LIMITS_AND_IDEAS.md",
    "GITHUB_PROFILE_README.md",
    "CLAUDE_HANDOFF.md",
    "ref/README.md",
)


@dataclass(frozen=True)
class CheckResult:
    """Result of one deterministic check rule."""

    check_id: str
    status: str  # "PASS" | "WARN" | "FAIL" | "SKIP"
    summary: str
    details: Tuple[str, ...] = ()


@dataclass(frozen=True)
class CheckReport:
    """Aggregated gate report across all deterministic checks."""

    generated_at: str
    results: Tuple[CheckResult, ...]
    exit_code: int

    def to_dict(self) -> Dict[str, object]:
        return asdict(self)


def _strip_fenced_code_lines(text: str) -> List[Tuple[int, str]]:
    """Return (1-based lineno, line) pairs outside fenced code blocks."""
    out: List[Tuple[int, str]] = []
    in_fence = False
    for lineno, line in enumerate(text.splitlines(), start=1):
        if FENCE_RE.match(line):
            in_fence = not in_fence
            continue
        if not in_fence:
            out.append((lineno, line))
    return out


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
    managed_files: Sequence[str] = LIVE_MANAGED_FILES,
) -> CheckResult:
    drifts: List[str] = []
    checked_blocks = 0

    for rel in managed_files:
        path = garden_dir / rel
        if not path.is_file():
            drifts.append(f"{rel}: missing managed file")
            continue
        current = path.read_text(encoding="utf-8")
        try:
            ids = find_marker_ids(current)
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
            changed = sum(1 for ln in diff_lines if ln.startswith(("+", "-")) and not ln.startswith(("+++", "---")))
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
        summary=f"{len(managed_files)} managed files / {checked_blocks} AUTO blocks match byte-for-byte",
    )


def _check_local_absolute_paths(
    garden_dir: pathlib.Path,
    lint_files: Sequence[str] = LIVE_LINT_FILES,
) -> CheckResult:
    hits: List[str] = []
    for rel in lint_files:
        path = garden_dir / rel
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for lineno, line in _strip_fenced_code_lines(text):
            for match in LOCAL_ABS_PATH_RE.finditer(line):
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
    lint_files: Sequence[str] = LIVE_LINT_FILES,
) -> CheckResult:
    broken: List[str] = []
    checked = 0

    for rel in lint_files:
        path = garden_dir / rel
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for lineno, line in _strip_fenced_code_lines(text):
            for match in MD_LINK_RE.finditer(line):
                raw_target = match.group(1).strip()
                if not raw_target or raw_target.startswith(("#", "http://", "https://", "mailto:", "file://")):
                    continue
                # Strip optional markdown title `"..."` and fragment `#...`
                target_no_title = raw_target.split()[0].strip("<>")
                target_path_part = target_no_title.split("#", 1)[0]
                if not target_path_part:
                    continue
                decoded = unquote(target_path_part)
                resolved = (path.parent / decoded).resolve()
                checked += 1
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
    workspace_dir: Optional[pathlib.Path],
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
    if not upstream_profile.is_file():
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
    issues: List[str] = []
    if cd.opensource_leak_files > 0:
        issues.append(f".opensource leakage={cd.opensource_leak_files:,} files out of {cd.total_files:,}")
    for w in cd.audit_warnings:
        issues.append(f"audit_warning: {w}")

    if issues:
        status = "FAIL" if strict_upstream else "WARN"
        return CheckResult(
            check_id="upstream.central_docs_health",
            status=status,
            summary=f"MANIFEST.json loaded ({cd.clean_files:,} clean / {cd.extracted_prompt_count:,} prompts) with {len(issues)} upstream issue(s)",
            details=tuple(issues),
        )
    return CheckResult(
        check_id="upstream.central_docs_health",
        status="PASS",
        summary=f"MANIFEST.json clean ({cd.total_files:,} files, {cd.extracted_prompt_count:,} prompts, 0 warnings)",
    )


def run_checks(
    garden_dir: pathlib.Path,
    catalog: GardenCatalog,
    snapshot: WorkspaceSnapshot,
    blocks: Mapping[str, str],
    workspace_dir: Optional[pathlib.Path] = None,
    strict_upstream: bool = False,
) -> CheckReport:
    """Execute all deterministic integrity checks without modifying any files."""
    _ = catalog  # reserved for future catalog invariants
    results = (
        _check_monotonicity(),
        _check_markers_drift(garden_dir, blocks),
        _check_local_absolute_paths(garden_dir),
        _check_relative_links(garden_dir),
        _check_profile_mirror(garden_dir, workspace_dir),
        _check_central_docs_health(snapshot, strict_upstream=strict_upstream),
    )
    has_fail = any(r.status == "FAIL" for r in results)
    return CheckReport(
        generated_at=snapshot.generated_at,
        results=results,
        exit_code=1 if has_fail else 0,
    )


def render_check_text(report: CheckReport) -> str:
    """Render CheckReport as concise CLI gate table."""
    lines: List[str] = [f"garden check ({report.generated_at})"]
    for r in report.results:
        lines.append(f"[{r.status:4s}] {r.check_id:30s} {r.summary}")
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
