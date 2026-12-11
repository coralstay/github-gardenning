# ---
# title: garden-cli
# description: github-gardenning 결정론적 동기화(sync)·무결성 게이트(check)·통합 리포트(report) CLI 진입점
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-11'
# updated_date: '2026-12-11'
# ---
# [왜] metrics 스냅샷·~/central-docs/MANIFEST.json·workspace SSOT를 단일 명령(sync|check|report)으로 묶어야 수작업 없이 재현·검증할 수 있다.
# [동작] 입력: 서브커맨드(sync|check|report) 및 경로/--as-of/--from-snapshot/--write-snapshot → 처리: 불변 번들 생성·마커 패치·게이트 판정 → 출력: 갱신 파일 또는 표준출력(종료 코드 0/1/2).
# [확인] tests/test_garden.py CLI·스냅샷 라운드트립·멱등성 테스트로 확인.
# [한계] ~/githubs 및 ~/central-docs는 절대 수정하지 않으며 쓰기는 garden 디렉터리 내부 마커 파일과 명시적 --write-snapshot 경로로 제한된다.
"""Command-line interface for deterministic github-gardenning sync, check, and reporting."""

from __future__ import annotations

import argparse
import json
import pathlib
import sys
from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Sequence, Tuple

from garden import __version__
from garden.catalog import (
    GardenCatalog,
    collect_garden_catalog,
    resolve_deterministic_as_of,
)
from garden.checker import (
    LIVE_MANAGED_FILES,
    render_check_json,
    render_check_text,
    run_checks,
)
from garden.markers import (
    MarkerError,
    build_managed_blocks,
    patch_markers,
    render_unified_report,
)
from metrics.cli import build_snapshot, parse_as_of
from metrics.models import WorkspaceSnapshot

BUNDLE_SCHEMA_VERSION = "1.0.0"


@dataclass(frozen=True)
class GardenBundle:
    """Serializable canonical bundle binding WorkspaceSnapshot and GardenCatalog together."""

    schema_version: str
    snapshot: WorkspaceSnapshot
    catalog: GardenCatalog

    def to_dict(self) -> Dict[str, Any]:
        return {
            "schema_version": self.schema_version,
            "snapshot": self.snapshot.to_dict(),
            "catalog": self.catalog.to_dict(),
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "GardenBundle":
        return cls(
            schema_version=str(data["schema_version"]),
            snapshot=WorkspaceSnapshot.from_dict(data["snapshot"]),
            catalog=GardenCatalog.from_dict(data["catalog"]),
        )


def load_or_build_bundle(
    garden_dir: pathlib.Path,
    workspace_dir: pathlib.Path,
    hooks_logs_dir: pathlib.Path,
    central_docs_dir: Optional[pathlib.Path],
    ebpf_snapshot: Optional[pathlib.Path] = None,
    as_of_raw: Optional[str] = None,
    short_days: int = 7,
    long_days: int = 30,
    from_snapshot: Optional[pathlib.Path] = None,
    local_only: bool = False,
) -> GardenBundle:
    """Load an immutable GardenBundle from JSON snapshot or build it live read-only."""
    if from_snapshot is not None:
        raw = json.loads(from_snapshot.read_text(encoding="utf-8"))
        return GardenBundle.from_dict(raw)

    home = workspace_dir.parent
    siblings: List[Tuple[str, pathlib.Path]] = (
        [("github-gardenning", garden_dir)]
        if local_only
        else [
            ("central-docs", central_docs_dir if central_docs_dir is not None else home / "central-docs"),
            ("github-gardenning", garden_dir),
        ]
    )

    eff_workspace = pathlib.Path("/nonexistent-local-only") if local_only else workspace_dir
    eff_hooks = pathlib.Path("/nonexistent-local-only") if local_only else hooks_logs_dir
    eff_central = None if local_only else (
        central_docs_dir if central_docs_dir is not None else (home / "central-docs")
    )

    as_of = parse_as_of(as_of_raw) if as_of_raw else resolve_deterministic_as_of(
        workspace_dir=eff_workspace,
        sibling_dirs=siblings,
        central_docs_dir=eff_central,
    )

    snapshot = build_snapshot(
        workspace_dir=eff_workspace,
        sibling_dirs=siblings,
        hooks_logs_dir=eff_hooks,
        ebpf_snapshot=ebpf_snapshot,
        as_of=as_of,
        short_days=short_days,
        long_days=long_days,
        central_docs_dir=eff_central,
    )
    catalog = collect_garden_catalog(
        garden_dir=garden_dir,
        workspace_dir=eff_workspace,
        sibling_dirs=siblings,
    )
    return GardenBundle(schema_version=BUNDLE_SCHEMA_VERSION, snapshot=snapshot, catalog=catalog)


def write_bundle_snapshot(bundle: GardenBundle, path: pathlib.Path) -> None:
    """Persist canonical key-sorted JSON snapshot for offline replay."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(bundle.to_dict(), ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )


def sync_managed_files(
    garden_dir: pathlib.Path,
    blocks: Dict[str, str],
    dry_run: bool = False,
    managed_files: Sequence[str] = LIVE_MANAGED_FILES,
) -> Tuple[Tuple[str, Tuple[str, ...]], ...]:
    """Patch all managed files idempotently and return list of (rel_path, patched_ids) that changed."""
    changed: List[Tuple[str, Tuple[str, ...]]] = []
    for rel in managed_files:
        path = garden_dir / rel
        if not path.is_file():
            continue
        current = path.read_text(encoding="utf-8")
        updated, patched_ids = patch_markers(current, blocks)
        if updated != current:
            if not dry_run:
                path.write_text(updated, encoding="utf-8")
            changed.append((rel, patched_ids))
    return tuple(changed)


def _add_common_args(parser: argparse.ArgumentParser) -> None:
    default_garden = pathlib.Path(__file__).resolve().parent.parent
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
        help="Fixed ISO-8601 timestamp (default: deterministic max upstream event timestamp)",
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


def build_parser() -> argparse.ArgumentParser:
    """Build POSIX/GNU-compliant subcommand CLI parser."""
    parser = argparse.ArgumentParser(
        prog="python3 -m garden",
        description="Deterministic sync, integrity check, and unified reporting for github-gardenning.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    p_sync = sub.add_parser("sync", help="Idempotently update AUTO marker blocks in managed docs")
    _add_common_args(p_sync)
    p_sync.add_argument("--dry-run", action="store_true", help="Report files that would change without writing")

    p_check = sub.add_parser("check", help="Run read-only drift, link, path, and mirror checks (exit 0/1)")
    _add_common_args(p_check)
    p_check.add_argument("--format", choices=("text", "json"), default="text", help="Check output format")
    p_check.add_argument(
        "--strict-upstream",
        action="store_true",
        help="Treat upstream central-docs warnings or .opensource leakage as FAIL instead of WARN",
    )

    p_report = sub.add_parser("report", help="Print unified bound report (metrics + central-docs + catalog)")
    _add_common_args(p_report)
    p_report.add_argument("--format", choices=("markdown", "json"), default="markdown", help="Report format")

    return parser


def main(argv: Optional[Sequence[str]] = None) -> int:
    """CLI entry point returning POSIX exit codes (0=ok, 1=check/runtime fail, 2=usage error)."""
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.short_days <= 0 or args.long_days <= 0:
        print("error: --short-days and --long-days must be positive integers", file=sys.stderr)
        return 2

    try:
        if args.as_of:
            parse_as_of(args.as_of)
    except ValueError as exc:
        print(f"error: invalid --as-of timestamp: {exc}", file=sys.stderr)
        return 2

    try:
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
        )
        if args.write_snapshot is not None:
            write_bundle_snapshot(bundle, args.write_snapshot)

        blocks = build_managed_blocks(bundle.catalog, bundle.snapshot)

        if args.command == "sync":
            changed = sync_managed_files(args.garden_dir, blocks, dry_run=args.dry_run)
            mode = "dry-run" if args.dry_run else "synced"
            if not changed:
                sys.stdout.write(f"garden sync ({mode}): 0 files changed (up-to-date, as_of={bundle.snapshot.generated_at})\n")
            else:
                for rel, ids in changed:
                    sys.stdout.write(f"garden sync ({mode}): {rel} [{', '.join(ids)}]\n")
            return 0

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
            out = render_check_json(report) if args.format == "json" else render_check_text(report)
            sys.stdout.write(out)
            return report.exit_code

        if args.command == "report":
            if args.format == "json":
                sys.stdout.write(
                    json.dumps(bundle.to_dict(), ensure_ascii=False, indent=2, sort_keys=True) + "\n"
                )
            else:
                sys.stdout.write(render_unified_report(bundle.catalog, bundle.snapshot))
            return 0

    except (MarkerError, OSError, ValueError, KeyError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    return 2
