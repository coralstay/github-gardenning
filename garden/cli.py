# ---
# title: garden-cli
# description: github-gardenning 결정론적 POSIX/Agent-Ergonomic CLI (sync·check·report·metrics·verify·diff)
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-11'
# updated_date: '2026-12-12'
# ---
# [왜] 미러·배지·AUTO 갱신·린트·3대 지표·diff·5단계 검증을 단일 CLI로 통합해 결정론적으로 호출한다.
# [동작] 입력: sync|check|report|metrics|verify|diff 및 공통 플래그 → 처리: os.replace 원자 교체·게이트 →
#   출력: 사람용 표 또는 --json 순수 JSON(exit 0/1/2/130).
# [확인] tests/test_garden.py·test_regression.py·test_cli_contract.py·test_properties.py·cli-audit 통과.
# [한계] ~/githubs·~/central-docs·~/.claude/hooks-logs는 읽기 전용으로만 접근하며, git commit·push는 수행하지 않는다.
"""POSIX/GNU & Agent-Ergonomic CLI for github-gardenning (sync, check, report, metrics, verify)."""

from __future__ import annotations

import argparse
import json
import math
import os
import pathlib
import sys
import tempfile
from collections.abc import Sequence
from dataclasses import dataclass
from typing import Any

from garden import __version__
from garden.badges import build_managed_badges
from garden.catalog import (
    DEFAULT_GIT_TIMEOUT,
    GardenCatalog,
    collect_garden_catalog,
    resolve_deterministic_as_of,
)
from garden.checker import (
    render_check_json,
    render_check_text,
    resolve_managed_files,
    run_checks,
)
from garden.diff import (
    compute_snapshot_diff,
    load_snapshot_from_json,
    render_diff_json,
    render_diff_markdown,
)
from garden.doc_commands import render_cli_commands_reference
from garden.gate_audit import run_gate_audit
from garden.gate_audit_core import render_gate_audit_json, render_gate_audit_markdown
from garden.gate_audit_selftest import (
    render_self_test_json,
    render_self_test_markdown,
    run_gate_audit_self_test,
)
from garden.markdown_schema import (
    CREATABLE_DOC_TYPES,
    TECH_STACK_CATEGORIES,
    TECH_STACK_RADAR_RINGS,
    TODO_PRIORITIES,
    scaffold_markdown_document,
    validate_markdown_document,
)
from garden.markers import (
    MarkerError,
    build_managed_blocks,
    patch_markers,
    render_unified_report,
)
from garden.pages import build_static_site
from garden.verifier import (
    DEFAULT_VERIFY_TIMEOUT,
    VerifyOptions,
    render_verify_json,
    run_verify,
)
from metrics.cli import build_snapshot, parse_as_of
from metrics.models import WorkspaceSnapshot
from metrics.renderer import render_json as render_metrics_json
from metrics.renderer import render_markdown as render_metrics_markdown
from stack.adapters import (
    GitWorkspaceScanner,
    MarkdownRationaleRepository,
    OfflineCacheEnricher,
    OnlineRegistryEnricher,
    load_enrichment_cache,
    save_enrichment_cache,
)
from stack.core import group_facts_by_canonical_id, join_stack_report, parse_manifests
from stack.parsers import build_default_registry
from stack.renderer import CycloneDxRenderer, JsonStackRenderer, MarkdownCatalogRenderer

BUNDLE_SCHEMA_VERSION = "1.0.0"
TOOL_NAME = "garden"


@dataclass(frozen=True)
class GardenBundle:
    """Self-contained deterministic snapshot bundle for offline replay."""

    schema_version: str
    snapshot: WorkspaceSnapshot
    catalog: GardenCatalog

    def to_dict(self) -> dict[str, Any]:
        """Serialize GardenBundle to a plain JSON-compatible dictionary."""
        return {
            "schema_version": self.schema_version,
            "tool": TOOL_NAME,
            "snapshot": self.snapshot.to_dict(),
            "catalog": self.catalog.to_dict(),
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GardenBundle:
        """Reconstruct immutable GardenBundle from serialized JSON dictionary."""
        if not isinstance(data, dict):
            raise TypeError("GardenBundle JSON root must be an object")
        return cls(
            schema_version=str(data["schema_version"]),
            snapshot=WorkspaceSnapshot.from_dict(data["snapshot"]),
            catalog=GardenCatalog.from_dict(data["catalog"]),
        )


def should_use_color(json_mode: bool = False) -> bool:
    """Return True iff ANSI colors are safe and permitted (strictly respecting NO_COLOR and --json)."""
    if json_mode:
        return False
    if os.environ.get("NO_COLOR"):
        return False
    if os.environ.get("FORCE_COLOR"):
        return True
    return sys.stdout.isatty()


def format_actionable_error(
    reason: str,
    target: str | None = None,
    fix: str | None = None,
) -> str:
    """Format an Agent-Ergonomic 3-part error message (AE-04) for stderr."""
    lines = [f"error: {reason}"]
    if target:
        lines.append(f"  target: {target}")
    if fix:
        lines.append(f"  fix: {fix}")
    return "\n".join(lines) + "\n"


def atomic_write_bytes(path: pathlib.Path, payload: bytes) -> None:
    """Atomically write bytes via sibling temp file + os.replace() (AE-07)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path: pathlib.Path | None = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="wb",
            dir=str(path.parent),
            prefix=f".{path.name}.",
            suffix=".tmp",
            delete=False,
        ) as fh:
            tmp_path = pathlib.Path(fh.name)
            fh.write(payload)
            fh.flush()
        os.replace(str(tmp_path), str(path))
        tmp_path = None
    finally:
        if tmp_path is not None:
            try:
                tmp_path.unlink()
            except OSError:
                pass


def atomic_write_text(path: pathlib.Path, text: str) -> None:
    """Atomically write UTF-8 text without altering embedded line endings."""
    atomic_write_bytes(path, text.encode("utf-8"))


def _normalize_central_docs_paths(
    workspace_dir: pathlib.Path,
    central_docs_dir: pathlib.Path | None,
    local_only: bool,
) -> tuple[pathlib.Path | None, pathlib.Path | None]:
    """Return (manifest_input_path, central_docs_repo_dir) handling both directory and MANIFEST.json inputs."""
    if local_only:
        return None, None
    raw = (
        central_docs_dir
        if central_docs_dir is not None
        else (workspace_dir.resolve().parent / "central-docs")
    )
    repo_dir = raw.parent if raw.name == "MANIFEST.json" else raw
    return raw, repo_dir


def load_or_build_bundle(
    garden_dir: pathlib.Path,
    workspace_dir: pathlib.Path,
    hooks_logs_dir: pathlib.Path,
    central_docs_dir: pathlib.Path | None = None,
    ebpf_snapshot: pathlib.Path | None = None,
    as_of_raw: str | None = None,
    short_days: int = 7,
    long_days: int = 30,
    from_snapshot: pathlib.Path | None = None,
    local_only: bool = False,
    timeout: float = DEFAULT_GIT_TIMEOUT,
) -> GardenBundle:
    """Load an immutable GardenBundle from JSON snapshot or collect it live (read-only)."""
    if from_snapshot is not None:
        raw = json.loads(from_snapshot.read_text(encoding="utf-8"))
        return GardenBundle.from_dict(raw)

    eff_central_input, eff_central_repo_dir = _normalize_central_docs_paths(
        workspace_dir=workspace_dir,
        central_docs_dir=central_docs_dir,
        local_only=local_only,
    )

    siblings: list[tuple[str, pathlib.Path]] = (
        [("github-gardenning", garden_dir)]
        if local_only
        else [
            *(
                [("central-docs", eff_central_repo_dir)]
                if eff_central_repo_dir is not None
                else []
            ),
            ("github-gardenning", garden_dir),
        ]
    )

    eff_workspace = pathlib.Path("/nonexistent-local-only") if local_only else workspace_dir
    eff_hooks = pathlib.Path("/nonexistent-local-only") if local_only else hooks_logs_dir

    as_of = (
        parse_as_of(as_of_raw)
        if as_of_raw
        else resolve_deterministic_as_of(
            workspace_dir=eff_workspace,
            sibling_dirs=siblings,
            central_docs_dir=eff_central_input,
            timeout=timeout,
        )
    )

    snapshot = build_snapshot(
        workspace_dir=eff_workspace,
        sibling_dirs=siblings,
        hooks_logs_dir=eff_hooks,
        ebpf_snapshot=ebpf_snapshot,
        as_of=as_of,
        short_days=short_days,
        long_days=long_days,
        central_docs_dir=eff_central_input,
        timeout=timeout,
    )
    catalog = collect_garden_catalog(
        garden_dir=garden_dir,
        workspace_dir=eff_workspace,
        sibling_dirs=siblings,
        as_of=as_of,
        timeout=timeout,
    )
    return GardenBundle(schema_version=BUNDLE_SCHEMA_VERSION, snapshot=snapshot, catalog=catalog)


def write_bundle_snapshot(bundle: GardenBundle, path: pathlib.Path) -> None:
    """Atomically persist canonical key-sorted JSON snapshot for offline replay."""
    atomic_write_text(
        path,
        json.dumps(bundle.to_dict(), ensure_ascii=False, indent=2, sort_keys=True) + "\n",
    )


def sync_profile_mirror(
    garden_dir: pathlib.Path,
    workspace_dir: pathlib.Path | None,
    dry_run: bool = False,
) -> bool:
    """Idempotently mirror ~/githubs/.github-profile/README.md into GITHUB_PROFILE_README.md (atomic write)."""
    if workspace_dir is None:
        return False
    upstream = workspace_dir / ".github-profile" / "README.md"
    local_mirror = garden_dir / "GITHUB_PROFILE_README.md"
    try:
        if not upstream.is_file():
            return False
    except OSError:
        return False
    upstream_bytes = upstream.read_bytes()
    if local_mirror.is_file() and local_mirror.read_bytes() == upstream_bytes:
        return False
    if not dry_run:
        atomic_write_bytes(local_mirror, upstream_bytes)
    return True


def sync_managed_badges(
    garden_dir: pathlib.Path,
    badges: dict[str, str],
    dry_run: bool = False,
) -> tuple[tuple[str, bool], ...]:
    """Atomically write managed SVG badges; return tuple of (rel_path, was_newly_created) for changes."""
    changed: list[tuple[str, bool]] = []
    for rel, svg in sorted(badges.items()):
        path = garden_dir / rel
        existed = path.is_file()
        if existed and path.read_text(encoding="utf-8", errors="ignore") == svg:
            continue
        if not dry_run:
            atomic_write_text(path, svg)
        changed.append((rel, not existed))
    return tuple(changed)


def sync_managed_files(
    garden_dir: pathlib.Path,
    blocks: dict[str, str],
    dry_run: bool = False,
    managed_files: Sequence[str] | None = None,
) -> tuple[tuple[str, tuple[str, ...]], ...]:
    """Atomically patch all managed files idempotently and return list of (rel_path, patched_ids) that changed."""
    targets = tuple(managed_files) if managed_files is not None else resolve_managed_files(garden_dir)
    changed: list[tuple[str, tuple[str, ...]]] = []
    for rel in targets:
        path = garden_dir / rel
        if not path.is_file():
            continue
        current = path.read_text(encoding="utf-8")
        updated, patched_ids = patch_markers(current, blocks)
        if updated != current:
            if not dry_run:
                atomic_write_text(path, updated)
            changed.append((rel, patched_ids))
    return tuple(changed)


def _resolve_default_garden_dir() -> pathlib.Path:
    """Resolve repo root when running from checkout, or cwd when installed into site-packages."""
    pkg_parent = pathlib.Path(__file__).resolve().parent.parent
    if (pkg_parent / "README.md").is_file() and (pkg_parent / "pyproject.toml").is_file():
        return pkg_parent
    return pathlib.Path.cwd()


def _add_common_args(parser: argparse.ArgumentParser, default_timeout: float = DEFAULT_GIT_TIMEOUT) -> None:
    default_garden = _resolve_default_garden_dir()
    parser.add_argument(
        "--garden-dir",
        type=pathlib.Path,
        default=default_garden,
        help="Path to github-gardenning directory (default: repo root)",
    )
    parser.add_argument(
        "--workspace",
        type=pathlib.Path,
        default=pathlib.Path.home() / "githubs",
        help="Path to ~/githubs workspace root (default: ~/githubs)",
    )
    parser.add_argument(
        "--central-docs",
        type=pathlib.Path,
        default=None,
        help="Path to ~/central-docs directory or MANIFEST.json (default: <workspace>/../central-docs)",
    )
    parser.add_argument(
        "--hooks-dir",
        type=pathlib.Path,
        default=pathlib.Path.home() / ".claude" / "hooks-logs",
        help="Path to ~/.claude/hooks-logs directory",
    )
    parser.add_argument(
        "--ebpf-snapshot",
        type=pathlib.Path,
        default=None,
        help="Optional path to krayctl JSON summary snapshot",
    )
    parser.add_argument(
        "--as-of",
        type=str,
        default=None,
        help="Fixed ISO-8601 timestamp (default: deterministic max non-sync upstream event timestamp)",
    )
    parser.add_argument("--short-days", type=int, default=7, help="Short window in days (default: 7)")
    parser.add_argument("--long-days", type=int, default=30, help="Long window in days (default: 30)")
    parser.add_argument(
        "--from-snapshot",
        type=pathlib.Path,
        default=None,
        help="Replay deterministically from a previously saved GardenBundle JSON file",
    )
    parser.add_argument(
        "--write-snapshot",
        type=pathlib.Path,
        default=None,
        help="Persist canonical GardenBundle JSON snapshot to this path",
    )
    parser.add_argument(
        "--local-only",
        action="store_true",
        help="Do not read ~/githubs, ~/central-docs, or ~/.claude/hooks-logs",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=default_timeout,
        help=f"Per-subprocess timeout in seconds (default: {default_timeout:g})",
    )


def build_parser(prog: str = TOOL_NAME) -> argparse.ArgumentParser:
    """Build POSIX/GNU & Agent-Ergonomic subcommand CLI parser (AE-08)."""
    root_epilog = (
        "Examples:\n"
        f"  {prog} new decision my-adr --title \"Title\"  Scaffold schema-compliant Markdown doc\n"
        f"  {prog} sync --dry-run                    Preview profile mirror, badges & AUTO updates\n"
        f"  {prog} sync --json                       Idempotently sync docs/badges and emit JSON\n"
        f"  {prog} check --strict-upstream --json    Run read-only drift/schema/link/path/badge gate\n"
        f"  {prog} diff --json                       Compare baseline snapshot vs current metrics\n"
        f"  {prog} build-site --from-snapshot snapshots/baseline.json --out _site\n"
        f"  {prog} stack --sync                      Collect ~/githubs + garden runtimes/libs & update SBOM/catalog\n"
        f"  {prog} gate-audit --online               Measure G1-G12 posture & E1-E8 escape/MTTR/CodeQL telemetry\n"
        f"  {prog} verify --with-linters             Run 5-stage sync, idempotency, TZ, tests & lints\n"
        f"  {prog} metrics --json                    Emit 3x3 matrix + 3-pillar + MANIFEST JSON\n"
        f"  {prog} report --format markdown          Print unified workspace observation report\n"
        "\nExit codes: 0=pass, 1=check/runtime failure, 2=usage error, 130=interrupted\n"
    )
    parser = argparse.ArgumentParser(
        prog=prog,
        description=(
            "Deterministic sync, integrity gate, snapshot diff, metrics, and verification CLI for github-gardenning."
        ),
        epilog=root_epilog,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    p_sync = sub.add_parser(
        "sync",
        help="Idempotently update profile mirror, SVG badges, and AUTO marker blocks",
        description=(
            "Idempotently mirror GITHUB_PROFILE_README.md, render managed SVG badges, "
            "and patch AUTO blocks atomically."
        ),
        epilog=f"Examples:\n  {prog} sync --dry-run\n  {prog} sync --json --update-baseline\n",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    _add_common_args(p_sync)
    p_sync.add_argument("--dry-run", action="store_true", help="Report files that would change without writing")
    p_sync.add_argument(
        "--no-profile-mirror",
        action="store_true",
        help="Skip mirroring ~/githubs/.github-profile/README.md into GITHUB_PROFILE_README.md",
    )
    p_sync.add_argument(
        "--no-badges",
        action="store_true",
        help="Skip rendering managed SVG badges (badges/repos.svg, badges/archive.svg)",
    )
    p_sync.add_argument(
        "--update-baseline",
        action="store_true",
        help="Also persist post-sync GardenBundle JSON to <garden-dir>/snapshots/baseline.json",
    )
    p_sync.add_argument("--json", action="store_true", help="Emit canonical JSON summary on stdout")

    p_check = sub.add_parser(
        "check",
        help="Run read-only drift, link, path, and mirror checks (exit 0/1)",
        description="Run deterministic read-only drift, link, /Users path, mirror, and MANIFEST integrity checks.",
        epilog=f"Examples:\n  {prog} check --strict-upstream\n  {prog} check --strict-upstream --json\n",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    _add_common_args(p_check)
    p_check.add_argument("--format", choices=("text", "json"), default="text", help="Check output format")
    p_check.add_argument("--json", action="store_true", help="Shorthand for --format json (pure JSON on stdout)")
    p_check.add_argument(
        "--strict-upstream",
        action="store_true",
        help="Treat upstream central-docs warnings or .opensource leakage as FAIL instead of WARN",
    )

    p_report = sub.add_parser(
        "report",
        help="Print unified bound report (metrics + central-docs + catalog)",
        description="Render a combined read-only report across 3-pillar metrics, central-docs, and workspace catalog.",
        epilog=f"Examples:\n  {prog} report --format markdown\n  {prog} report --json\n",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    _add_common_args(p_report)
    p_report.add_argument("--format", choices=("markdown", "json"), default="markdown", help="Report format")
    p_report.add_argument("--json", action="store_true", help="Shorthand for --format json (pure JSON on stdout)")

    p_metrics = sub.add_parser(
        "metrics",
        help="Compute 3x3 matrix and 3-pillar + central-docs metrics standalone",
        description="Compute Pillar A/B/C + MANIFEST.json metrics standalone (equivalent to python3 -m metrics).",
        epilog=(
            f"Examples:\n  {prog} metrics --format markdown\n"
            f"  {prog} metrics --json --as-of 2026-12-11T15:30:00+09:00\n"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    _add_common_args(p_metrics)
    p_metrics.add_argument("--format", choices=("markdown", "json"), default="markdown", help="Metrics output format")
    p_metrics.add_argument("--json", action="store_true", help="Shorthand for --format json (pure JSON on stdout)")
    p_metrics.add_argument("--no-siblings", action="store_true", help="Exclude ~/central-docs and ~/github-gardenning")
    p_metrics.add_argument("--no-central-docs", action="store_true", help="Skip reading ~/central-docs/MANIFEST.json")

    p_verify = sub.add_parser(
        "verify",
        help="Run 5-stage idempotent sync, cross-TZ check, unittest, and linter gate",
        description=(
            "Run end-to-end idempotent verification: sync pass-1, pass-2 (0 diff), "
            "local vs UTC check, tests, and linters."
        ),
        epilog=f"Examples:\n  {prog} verify --with-linters\n  {prog} verify --check-only --with-linters --json\n",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    _add_common_args(p_verify, default_timeout=DEFAULT_VERIFY_TIMEOUT)
    p_verify.add_argument("--dry-run", action="store_true", help="Preview sync without mutating files")
    p_verify.add_argument(
        "--check-only",
        action="store_true",
        help="Skip sync; run strict check + tests + linters only",
    )
    p_verify.add_argument(
        "--no-strict-upstream",
        action="store_true",
        help="Downgrade upstream warnings from FAIL to WARN",
    )
    p_verify.add_argument("--skip-tests", action="store_true", help="Skip unittest discovery")
    p_verify.add_argument(
        "--with-linters",
        action="store_true",
        help="Also run ~/githubs/bin/ruff, source-header lint --strict, and cli-audit --strict",
    )
    p_verify.add_argument("--json", action="store_true", help="Emit canonical JSON stage report on stdout")

    p_diff = sub.add_parser(
        "diff",
        help="Compare a baseline snapshot against current metrics or a target snapshot",
        description=(
            "Compute deterministic metric deltas, 3x3 cell moves, quality transitions, "
            "and regressions between two snapshots."
        ),
        epilog=f"Examples:\n  {prog} diff\n  {prog} diff --base snapshots/baseline.json --json --fail-on-regression\n",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    _add_common_args(p_diff)
    p_diff.add_argument(
        "--base",
        type=pathlib.Path,
        default=None,
        help="Baseline GardenBundle/WorkspaceSnapshot JSON (default: <garden-dir>/snapshots/baseline.json)",
    )
    p_diff.add_argument(
        "--target",
        type=pathlib.Path,
        default=None,
        help="Optional target snapshot JSON (default: compute current snapshot live)",
    )
    p_diff.add_argument("--format", choices=("markdown", "json"), default="markdown", help="Diff output format")
    p_diff.add_argument("--json", action="store_true", help="Shorthand for --format json (pure JSON on stdout)")
    p_diff.add_argument(
        "--fail-on-regression",
        action="store_true",
        help="Return exit code 1 if any regression is detected",
    )

    p_new = sub.add_parser(
        "new",
        help="Scaffold a schema-compliant Markdown doc (decision/note/prompt/retrospective/runbook/todo/reference)",
        description=(
            "Create a new Markdown file with required YAML frontmatter and mandatory H2 sections "
            "enforced by `garden check` and CI."
        ),
        epilog=(
            "Examples:\n"
            f"  {prog} new decision ci-strategy --title \"CI 전략 결정\"\n"
            f"  {prog} new runbook ci-ops --owner antigravity --dry-run\n"
            f"  {prog} new todo add-pages --priority high --target-repo github-gardenning --json\n"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    p_new.add_argument("doc_type", choices=CREATABLE_DOC_TYPES, help="Governed Markdown document type")
    p_new.add_argument("slug", type=str, help="Short kebab-case slug (normalized automatically)")
    p_new.add_argument(
        "--garden-dir",
        type=pathlib.Path,
        default=_resolve_default_garden_dir(),
        help="Path to github-gardenning directory (default: repo root)",
    )
    p_new.add_argument("--title", type=str, default=None, help="Document title (default: title-cased slug)")
    p_new.add_argument(
        "--target-repo",
        dest="target_repos",
        action="append",
        default=None,
        help="Target repository name (repeatable; default: github-gardenning)",
    )
    p_new.add_argument("--owner", type=str, default="antigravity", help="Owner for todo/runbook (default: antigravity)")
    p_new.add_argument(
        "--priority",
        choices=sorted(TODO_PRIORITIES),
        default="medium",
        help="Priority for todo cards (default: medium)",
    )
    p_new.add_argument("--date", type=str, default=None, help="Creation date YYYY-MM-DD (default: today)")
    p_new.add_argument(
        "--purl",
        dest="purls",
        action="append",
        default=None,
        help="Package URL for tech-stack card (repeatable; e.g. pkg:pypi/ruff)",
    )
    p_new.add_argument(
        "--category",
        choices=sorted(TECH_STACK_CATEGORIES),
        default="library",
        help="Component category for tech-stack card (default: library)",
    )
    p_new.add_argument(
        "--radar-ring",
        choices=sorted(TECH_STACK_RADAR_RINGS),
        default="adopt",
        help="Tech Radar ring for tech-stack card (default: adopt)",
    )
    p_new.add_argument(
        "--docs-url",
        type=str,
        default="https://example.org/docs",
        help="Official documentation URL for tech-stack card",
    )
    p_new.add_argument(
        "--github-url",
        type=str,
        default="",
        help="Optional official GitHub repository URL for tech-stack card",
    )
    p_new.add_argument("--dry-run", action="store_true", help="Preview generated path and content without writing")
    p_new.add_argument("--json", action="store_true", help="Emit canonical JSON summary on stdout")

    p_stack = sub.add_parser(
        "stack",
        help="Collect runtimes & libraries across ~/githubs + github-gardenning (SBOM · Catalog · --enrich)",
        description=(
            "Hexagonal Protocol-OOP collector scanning committed manifests via git ls-files, "
            "joining L2 catalog/tech-stack/*.md rationale cards and L3 enrichment cache."
        ),
        epilog=(
            "Examples:\n"
            f"  {prog} stack --format markdown\n"
            f"  {prog} stack --sync                          Patch TECH_STACK_CATALOG.md and snapshots/deps-sbom.json\n"
            f"  {prog} stack --enrich --sync                 Query deps.dev/PyPI cache, then update catalog & SBOM\n"
            f"  {prog} stack --local-only --format cyclonedx Emit CycloneDX 1.6 SBOM for github-gardenning alone\n"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    _add_common_args(p_stack)
    p_stack.add_argument(
        "--format",
        choices=("markdown", "json", "cyclonedx"),
        default="markdown",
        help="Stack output format (default: markdown)",
    )
    p_stack.add_argument("--json", action="store_true", help="Shorthand for --format json")
    p_stack.add_argument(
        "--enrich",
        action="store_true",
        help="Opt-in online metadata enrichment via Google deps.dev & PyPI APIs",
    )
    p_stack.add_argument(
        "--sync",
        action="store_true",
        help="Atomically patch TECH_STACK_CATALOG.md AUTO block and write snapshots/deps-sbom.json",
    )
    p_stack.add_argument(
        "--write-sbom",
        type=pathlib.Path,
        default=None,
        help="Write CycloneDX 1.6 SBOM JSON to explicit path",
    )
    p_stack.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview --sync/--enrich without writing files",
    )
    p_stack.add_argument(
        "--check-uncurated",
        action="store_true",
        help="Return exit code 1 if any detected component lacks a catalog/tech-stack/*.md card",
    )

    p_site = sub.add_parser(
        "build-site",
        help="Build deterministic static GitHub Pages site from snapshot, badges, and trace dashboard",
        description=(
            "Render standalone HTML5 dashboard (`index.html`), SVG badges, `.nojekyll`, and `trace_dashboard.html` "
            "for GitHub Pages deployment (G2-a)."
        ),
        epilog=(
            "Examples:\n"
            f"  {prog} build-site --from-snapshot snapshots/baseline.json --out _site\n"
            f"  {prog} build-site --from-snapshot snapshots/baseline.json --dry-run --json\n"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    _add_common_args(p_site)
    p_site.add_argument(
        "--out",
        type=pathlib.Path,
        default=pathlib.Path("_site"),
        help="Output directory for generated static site (default: _site)",
    )
    p_site.add_argument("--dry-run", action="store_true", help="List planned output files without writing")
    p_site.add_argument("--json", action="store_true", help="Emit canonical JSON summary on stdout")

    p_gate = sub.add_parser(
        "gate-audit",
        help="Measure G1-G12 CI/CD defense posture and E1-E8 gate escape telemetry",
        description=(
            "Quantitatively score CI/CD defense gates (G1-G12) and breach/escape signals "
            "(Q_fix, closed-loop fix %, unsigned commits, optional gh MTTR/Flaky/CodeQL & local tools)."
        ),
        epilog=(
            "Examples:\n"
            f"  {prog} gate-audit --from-snapshot snapshots/baseline.json --fail-on-posture-breach\n"
            f"  {prog} gate-audit --online --with-tools --format markdown\n"
            f"  {prog} gate-audit --json\n"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    _add_common_args(p_gate)
    p_gate.add_argument("--days", type=int, default=30, help="Git history escape lookback window in days (default: 30)")
    p_gate.add_argument(
        "--coverage-json",
        type=pathlib.Path,
        default=None,
        help="Optional coverage.py JSON report path to verify measured >= 80%% coverage",
    )
    p_gate.add_argument(
        "--online",
        action="store_true",
        help="Opt-in remote telemetry via gh CLI (MTTR, Flaky, CodeQL, Scorecard) and live Pages HTTPS probe",
    )
    p_gate.add_argument(
        "--with-tools",
        action="store_true",
        help="Also execute available local static/security tools (ruff, mypy, vulture, zizmor, actionlint, gitleaks)",
    )
    p_gate.add_argument(
        "--format",
        choices=("markdown", "json"),
        default="markdown",
        help="Output format (default: markdown)",
    )
    p_gate.add_argument("--json", action="store_true", help="Shorthand for --format json")
    p_gate.add_argument(
        "--fail-on-posture-breach",
        action="store_true",
        help="Return exit code 1 if any G1-G12 defense posture gate or orchestrated tool probe fails",
    )
    p_gate.add_argument(
        "--fail-on-escape",
        action="store_true",
        help="Return exit code 1 if overall verdict is BREACH (including Q_fix>25%%, flaky, high CodeQL, unsigned)",
    )
    p_gate.add_argument(
        "--self-test",
        action="store_true",
        help="Run adversarial watch-the-watchmen canary self-test proving gate-audit detects every breach",
    )
    p_gate.add_argument(
        "--markdown-out",
        type=pathlib.Path,
        default=None,
        help="Optional path to also write rendered Markdown scorecard in the same single invocation",
    )

    return parser


def _validate_args(args: argparse.Namespace) -> str | None:
    if args.command == "new":
        return None
    if args.short_days <= 0 or args.long_days <= 0:
        return format_actionable_error(
            "--short-days and --long-days must be positive integers",
            fix="Pass positive integers such as `--short-days 7 --long-days 30`.",
        )
    if args.short_days > args.long_days:
        return format_actionable_error(
            f"--short-days ({args.short_days}) cannot exceed --long-days ({args.long_days})",
            fix="Set --short-days <= --long-days (e.g. `--short-days 7 --long-days 30`).",
        )
    if not math.isfinite(args.timeout) or args.timeout <= 0:
        return format_actionable_error(
            f"--timeout must be a finite positive number (got {args.timeout!r})",
            fix="Pass a positive timeout in seconds such as `--timeout 30`.",
        )
    if args.as_of:
        try:
            parse_as_of(args.as_of)
        except ValueError as exc:
            return format_actionable_error(
                f"invalid --as-of timestamp: {exc}",
                target=args.as_of,
                fix="Use ISO-8601 with timezone, e.g. `--as-of 2026-12-11T15:30:00+09:00`.",
            )
    if args.command == "gate-audit" and args.days <= 0:
        return format_actionable_error(
            f"--days must be a positive integer (got {args.days!r})",
            fix="Pass a positive day window such as `--days 30`.",
        )
    return None


def _cmd_gate_audit(args: argparse.Namespace) -> int:
    use_json = args.json or args.format == "json"
    if args.self_test:
        st_report = run_gate_audit_self_test()
        md_text = render_self_test_markdown(st_report)
        if args.markdown_out is not None:
            atomic_write_text(args.markdown_out, md_text)
        sys.stdout.write(render_self_test_json(st_report) if use_json else md_text)
        return 0 if st_report.verdict == "PASS" else 1

    as_of = parse_as_of(args.as_of) if args.as_of else None
    report = run_gate_audit(
        garden_dir=args.garden_dir,
        workspace_dir=args.workspace,
        from_snapshot=args.from_snapshot,
        coverage_json=args.coverage_json,
        window_days=args.days,
        as_of=as_of,
        online=args.online,
        with_tools=args.with_tools,
        timeout=args.timeout,
    )
    md_text = render_gate_audit_markdown(report)
    if args.markdown_out is not None:
        atomic_write_text(args.markdown_out, md_text)
    sys.stdout.write(render_gate_audit_json(report) if use_json else md_text)
    if args.fail_on_escape and report.verdict == "BREACH":
        return 1
    if args.fail_on_posture_breach:
        posture_failed = any(c.status == "FAIL" for c in report.checks)
        tools_failed = any(p.status == "FAIL" for p in report.tool_probes)
        if posture_failed or tools_failed:
            return 1
    return 0


def _cmd_new(args: argparse.Namespace) -> int:
    repos = tuple(args.target_repos) if args.target_repos else ("github-gardenning",)
    rel_path, content = scaffold_markdown_document(
        args.doc_type,
        args.slug,
        title=args.title,
        target_repos=repos,
        owner=args.owner,
        priority=args.priority,
        created_date=args.date,
        garden_dir=args.garden_dir,
        purls=tuple(args.purls) if args.purls else (),
        category=args.category,
        radar_ring=args.radar_ring,
        docs_url=args.docs_url,
        github_url=args.github_url,
    )
    violations = validate_markdown_document(rel_path, content, strict_since="0000-01-01")
    if violations:
        sys.stderr.write(
            format_actionable_error(
                f"scaffolded template failed self-validation: {violations[0].format_line()}",
                target=rel_path,
                fix="Report template bug in garden/markdown_schema.py.",
            )
        )
        return 1
    out_path = args.garden_dir / rel_path
    if out_path.exists():
        sys.stderr.write(
            format_actionable_error(
                f"target document already exists: {rel_path}",
                target=str(out_path),
                fix="Choose a distinct slug or edit the existing file directly.",
            )
        )
        return 1
    if not args.dry_run:
        atomic_write_text(out_path, content)
    mode = "dry-run" if args.dry_run else "created"
    if args.json:
        new_payload = {
            "schema_version": BUNDLE_SCHEMA_VERSION,
            "tool": TOOL_NAME,
            "command": "new",
            "verdict": "PASS",
            "mode": mode,
            "doc_type": args.doc_type,
            "path": rel_path,
            "bytes": len(content.encode("utf-8")),
        }
        sys.stdout.write(json.dumps(new_payload, ensure_ascii=False, indent=2, sort_keys=True) + "\n")
    else:
        sys.stdout.write(f"garden new ({mode}): {rel_path} [doc_type={args.doc_type}]\n")
    return 0


def _cmd_stack(args: argparse.Namespace) -> int:
    registry = build_default_registry()
    ws_dir = None if args.local_only else args.workspace
    scanner = GitWorkspaceScanner(args.garden_dir, ws_dir, registry, timeout=args.timeout)
    repos_scanned, manifests = scanner.scan()
    facts = parse_manifests(manifests, registry)
    rationales = MarkdownRationaleRepository(args.garden_dir).load_all()

    cache_path = args.garden_dir / "snapshots" / "deps-enrichment.json"
    existing_cache = load_enrichment_cache(cache_path)
    grouped_facts = group_facts_by_canonical_id(facts)
    enricher: OfflineCacheEnricher | OnlineRegistryEnricher = (
        OnlineRegistryEnricher() if args.enrich else OfflineCacheEnricher()
    )
    enrichments = enricher.enrich(grouped_facts, existing_cache)
    if args.enrich and not args.dry_run and enrichments != existing_cache:
        save_enrichment_cache(cache_path, enrichments)

    eff_as_of = parse_as_of(args.as_of) if args.as_of else None
    if eff_as_of is None:
        eff_as_of = resolve_deterministic_as_of(
            workspace_dir=pathlib.Path("/nonexistent-local-only") if args.local_only else args.workspace,
            sibling_dirs=[("github-gardenning", args.garden_dir)],
            central_docs_dir=None,
            timeout=args.timeout,
        )
    gen_at = eff_as_of.strftime("%Y-%m-%d %H:%M %z")
    stack_report = join_stack_report(
        repos_scanned=repos_scanned,
        manifests_parsed=len(manifests),
        facts=facts,
        rationales=rationales,
        enrichments=enrichments,
        generated_at=gen_at,
    )

    md_renderer = MarkdownCatalogRenderer()
    sbom_renderer = CycloneDxRenderer()
    json_renderer = JsonStackRenderer()

    if args.sync and not args.dry_run:
        catalog_doc = args.garden_dir / "TECH_STACK_CATALOG.md"
        if catalog_doc.is_file():
            cur_text = catalog_doc.read_text(encoding="utf-8")
            updated_doc, _ = patch_markers(
                cur_text,
                {"TECH_STACK_INDEX": md_renderer.render(stack_report)},
            )
            if updated_doc != cur_text:
                atomic_write_text(catalog_doc, updated_doc)
        sbom_out = args.write_sbom or (args.garden_dir / "snapshots" / "deps-sbom.json")
        atomic_write_text(sbom_out, sbom_renderer.render(stack_report))
    elif args.write_sbom is not None and not args.dry_run:
        atomic_write_text(args.write_sbom, sbom_renderer.render(stack_report))

    out_fmt = "json" if args.json else args.format
    if out_fmt == "json":
        sys.stdout.write(json_renderer.render(stack_report))
    elif out_fmt == "cyclonedx":
        sys.stdout.write(sbom_renderer.render(stack_report))
    else:
        sys.stdout.write(md_renderer.render(stack_report) + "\n")

    return 1 if (args.check_uncurated and stack_report.uncurated_count > 0) else 0


def _cmd_verify(args: argparse.Namespace) -> int:
    opts = VerifyOptions(
        garden_dir=args.garden_dir,
        workspace_dir=args.workspace,
        central_docs_dir=args.central_docs,
        hooks_logs_dir=args.hooks_dir,
        as_of=args.as_of,
        from_snapshot=args.from_snapshot,
        write_snapshot=args.write_snapshot,
        local_only=args.local_only,
        dry_run=args.dry_run,
        check_only=args.check_only,
        strict_upstream=not args.no_strict_upstream,
        skip_tests=args.skip_tests,
        with_linters=args.with_linters,
        timeout=args.timeout,
        short_days=args.short_days,
        long_days=args.long_days,
    )
    vreport = run_verify(opts, stream_text=not args.json)
    if args.json:
        sys.stdout.write(render_verify_json(vreport))
    return vreport.exit_code


def _cmd_metrics(args: argparse.Namespace) -> int:
    eff_central_input, eff_central_repo_dir = _normalize_central_docs_paths(
        workspace_dir=args.workspace,
        central_docs_dir=args.central_docs,
        local_only=args.local_only or args.no_central_docs,
    )
    siblings: list[tuple[str, pathlib.Path]] = []
    if not args.no_siblings:
        if eff_central_repo_dir is not None and not args.local_only:
            siblings.append(("central-docs", eff_central_repo_dir))
        siblings.append(("github-gardenning", args.garden_dir))
    eff_workspace = pathlib.Path("/nonexistent-local-only") if args.local_only else args.workspace
    eff_hooks = pathlib.Path("/nonexistent-local-only") if args.local_only else args.hooks_dir
    as_of = (
        parse_as_of(args.as_of)
        if args.as_of
        else resolve_deterministic_as_of(
            workspace_dir=eff_workspace,
            sibling_dirs=siblings,
            central_docs_dir=eff_central_input,
            timeout=args.timeout,
        )
    )
    snapshot = build_snapshot(
        workspace_dir=eff_workspace,
        sibling_dirs=siblings,
        hooks_logs_dir=eff_hooks,
        ebpf_snapshot=args.ebpf_snapshot,
        as_of=as_of,
        short_days=args.short_days,
        long_days=args.long_days,
        central_docs_dir=eff_central_input,
        timeout=args.timeout,
    )
    use_json = args.json or args.format == "json"
    sys.stdout.write(render_metrics_json(snapshot) if use_json else render_metrics_markdown(snapshot))
    return 0


def _cmd_diff(args: argparse.Namespace) -> int:
    base_path = args.base if args.base is not None else (args.garden_dir / "snapshots" / "baseline.json")
    if not base_path.is_file():
        sys.stderr.write(
            format_actionable_error(
                f"baseline snapshot not found: {base_path}",
                target=str(base_path),
                fix=(
                    "Run `garden sync --update-baseline` to generate snapshots/baseline.json, "
                    "or pass `--base <path>`."
                ),
            )
        )
        return 1
    base_snap = load_snapshot_from_json(base_path)
    if args.target is not None:
        if not args.target.is_file():
            sys.stderr.write(
                format_actionable_error(
                    f"target snapshot not found: {args.target}",
                    target=str(args.target),
                    fix=(
                        "Pass an existing JSON snapshot to `--target` "
                        "or omit `--target` to compare against live metrics."
                    ),
                )
            )
            return 1
        target_snap = load_snapshot_from_json(args.target)
    else:
        target_bundle = load_or_build_bundle(
            garden_dir=args.garden_dir,
            workspace_dir=args.workspace,
            hooks_logs_dir=args.hooks_dir,
            central_docs_dir=args.central_docs,
            ebpf_snapshot=args.ebpf_snapshot,
            as_of_raw=args.as_of,
            short_days=args.short_days,
            long_days=args.long_days,
            from_snapshot=args.from_snapshot,
            local_only=args.local_only,
            timeout=args.timeout,
        )
        target_snap = target_bundle.snapshot

    diff_res = compute_snapshot_diff(base_snap, target_snap)
    use_json = args.json or args.format == "json"
    sys.stdout.write(render_diff_json(diff_res) if use_json else render_diff_markdown(diff_res))
    return 1 if (args.fail_on_regression and diff_res.regressions) else 0


def _emit_sync_output(
    args: argparse.Namespace,
    bundle: GardenBundle,
    mirror_changed: bool,
    badges_changed: tuple[str, ...],
    changed: Sequence[tuple[str, tuple[str, ...]]],
) -> int:
    mode = "dry-run" if args.dry_run else "synced"
    if args.json:
        changed_entries: list[dict[str, object]] = []
        if mirror_changed:
            changed_entries.append({"path": "GITHUB_PROFILE_README.md", "blocks": ["PROFILE_MIRROR"]})
        for rel in badges_changed:
            changed_entries.append({"path": rel, "blocks": ["SVG_BADGE"]})
        for rel, ids in changed:
            changed_entries.append({"path": rel, "blocks": list(ids)})
        payload = {
            "schema_version": BUNDLE_SCHEMA_VERSION,
            "tool": TOOL_NAME,
            "command": "sync",
            "verdict": "PASS",
            "mode": mode,
            "as_of": bundle.snapshot.generated_at,
            "changed_count": len(changed_entries),
            "profile_mirror_changed": mirror_changed,
            "badges_changed": list(badges_changed),
            "changed_files": changed_entries,
        }
        sys.stdout.write(json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + "\n")
        return 0

    if not mirror_changed and not badges_changed and not changed:
        sys.stdout.write(f"garden sync ({mode}): 0 files changed (up-to-date, as_of={bundle.snapshot.generated_at})\n")
    else:
        if mirror_changed:
            sys.stdout.write(f"garden sync ({mode}): GITHUB_PROFILE_README.md [PROFILE_MIRROR]\n")
        for rel in badges_changed:
            sys.stdout.write(f"garden sync ({mode}): {rel} [SVG_BADGE]\n")
        for rel, ids in changed:
            sys.stdout.write(f"garden sync ({mode}): {rel} [{', '.join(ids)}]\n")
    return 0


def _cmd_sync(args: argparse.Namespace, bundle: GardenBundle, blocks: dict[str, str]) -> int:
    if not args.local_only and args.from_snapshot is None and bundle.catalog.workspace_status != "live":
        sys.stderr.write(
            format_actionable_error(
                f"workspace SSOT not accessible at {args.workspace}",
                target=str(args.workspace / "dev-tools" / "dev-toolchain" / "workspace" / "repos.tsv"),
                fix=(
                    "Verify --workspace points to ~/githubs, "
                    "or pass --local-only / --from-snapshot for offline sync."
                ),
            )
        )
        return 1
    ws_for_mirror = (
        None
        if (args.local_only or args.from_snapshot is not None or args.no_profile_mirror)
        else args.workspace
    )
    mirror_changed = sync_profile_mirror(args.garden_dir, ws_for_mirror, dry_run=args.dry_run)

    badge_payloads = (
        {}
        if (args.no_badges or args.local_only)
        else build_managed_badges(bundle.catalog, bundle.snapshot)
    )
    badges_changed_info = sync_managed_badges(args.garden_dir, badge_payloads, dry_run=args.dry_run)
    badges_changed = tuple(rel for rel, _ in badges_changed_info)

    if not args.dry_run and any(newly_created for _, newly_created in badges_changed_info):
        bundle = load_or_build_bundle(
            garden_dir=args.garden_dir,
            workspace_dir=args.workspace,
            hooks_logs_dir=args.hooks_dir,
            central_docs_dir=args.central_docs,
            ebpf_snapshot=args.ebpf_snapshot,
            as_of_raw=args.as_of,
            short_days=args.short_days,
            long_days=args.long_days,
            from_snapshot=args.from_snapshot,
            local_only=args.local_only,
            timeout=args.timeout,
        )
        blocks = build_managed_blocks(
        bundle.catalog,
        bundle.snapshot,
        cli_commands_md=render_cli_commands_reference(build_parser()),
    )

    changed = sync_managed_files(args.garden_dir, blocks, dry_run=args.dry_run)

    snapshot_targets: list[pathlib.Path] = []
    if args.write_snapshot is not None:
        snapshot_targets.append(args.write_snapshot)
    if args.update_baseline and not args.dry_run:
        snapshot_targets.append(args.garden_dir / "snapshots" / "baseline.json")

    if snapshot_targets:
        post_bundle = (
            bundle
            if (
                args.dry_run
                or args.from_snapshot is not None
                or (not changed and not mirror_changed and not badges_changed)
            )
            else load_or_build_bundle(
                garden_dir=args.garden_dir,
                workspace_dir=args.workspace,
                hooks_logs_dir=args.hooks_dir,
                central_docs_dir=args.central_docs,
                ebpf_snapshot=args.ebpf_snapshot,
                as_of_raw=args.as_of,
                short_days=args.short_days,
                long_days=args.long_days,
                from_snapshot=None,
                local_only=args.local_only,
                timeout=args.timeout,
            )
        )
        for snap_path in snapshot_targets:
            write_bundle_snapshot(post_bundle, snap_path)

    return _emit_sync_output(args, bundle, mirror_changed, badges_changed, changed)


def _cmd_bundle_dispatch(args: argparse.Namespace) -> int:
    bundle = load_or_build_bundle(
        garden_dir=args.garden_dir,
        workspace_dir=args.workspace,
        hooks_logs_dir=args.hooks_dir,
        central_docs_dir=args.central_docs,
        ebpf_snapshot=args.ebpf_snapshot,
        as_of_raw=args.as_of,
        short_days=args.short_days,
        long_days=args.long_days,
        from_snapshot=args.from_snapshot,
        local_only=args.local_only,
        timeout=args.timeout,
    )
    blocks = build_managed_blocks(
        bundle.catalog,
        bundle.snapshot,
        cli_commands_md=render_cli_commands_reference(build_parser()),
    )

    if args.command == "sync":
        return _cmd_sync(args, bundle, blocks)

    if args.write_snapshot is not None:
        write_bundle_snapshot(bundle, args.write_snapshot)

    if args.command == "check":
        ws_for_mirror = None if (args.local_only or args.from_snapshot is not None) else args.workspace
        report = run_checks(
            garden_dir=args.garden_dir,
            catalog=bundle.catalog,
            snapshot=bundle.snapshot,
            blocks=blocks,
            workspace_dir=ws_for_mirror,
            strict_upstream=args.strict_upstream,
        )
        use_json = args.json or args.format == "json"
        out = (
            render_check_json(report)
            if use_json
            else render_check_text(report, color=should_use_color(json_mode=False))
        )
        sys.stdout.write(out)
        return report.exit_code

    if args.command == "report":
        use_json = args.json or args.format == "json"
        if use_json:
            sys.stdout.write(json.dumps(bundle.to_dict(), ensure_ascii=False, indent=2, sort_keys=True) + "\n")
        else:
            sys.stdout.write(render_unified_report(bundle.catalog, bundle.snapshot))
        return 0

    if args.command == "build-site":
        files = build_static_site(
            garden_dir=args.garden_dir,
            catalog=bundle.catalog,
            snapshot=bundle.snapshot,
            out_dir=args.out,
            dry_run=args.dry_run,
        )
        mode = "dry-run" if args.dry_run else "built"
        if args.json:
            site_payload = {
                "schema_version": BUNDLE_SCHEMA_VERSION,
                "tool": TOOL_NAME,
                "command": "build-site",
                "verdict": "PASS",
                "mode": mode,
                "out_dir": str(args.out),
                "files": list(files),
            }
            sys.stdout.write(json.dumps(site_payload, ensure_ascii=False, indent=2, sort_keys=True) + "\n")
        else:
            sys.stdout.write(f"garden build-site ({mode}): {len(files)} file(s) -> {args.out}\n")
        return 0

    return 2


def main(argv: Sequence[str] | None = None, prog: str = TOOL_NAME) -> int:
    """CLI entry point returning POSIX exit codes (0=ok, 1=check/runtime fail, 2=usage error, 130=SIGINT)."""
    parser = build_parser(prog=prog)
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        code = exc.code
        return code if isinstance(code, int) else (0 if code is None else 1)

    validation_err = _validate_args(args)
    if validation_err is not None:
        sys.stderr.write(validation_err)
        return 2

    direct_handlers = {
        "new": _cmd_new,
        "stack": _cmd_stack,
        "gate-audit": _cmd_gate_audit,
        "verify": _cmd_verify,
        "metrics": _cmd_metrics,
        "diff": _cmd_diff,
    }
    try:
        handler = direct_handlers.get(args.command)
        if handler is not None:
            return handler(args)
        return _cmd_bundle_dispatch(args)
    except KeyboardInterrupt:
        sys.stderr.write("error: interrupted by user (SIGINT)\n")
        return 130
    except (MarkerError, OSError, TimeoutError, ValueError, TypeError, KeyError, json.JSONDecodeError) as exc:
        sys.stderr.write(
            format_actionable_error(
                str(exc),
                fix="Check input paths/JSON integrity or run with `--help` for valid options.",
            )
        )
        return 1
