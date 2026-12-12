# ---
# title: garden-cli-cmd-core
# description: garden CLI 핵심 6개 서브커맨드(sync·check·report·metrics·verify·diff) 실행 핸들러
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] 기존 단일 cli.py에서 핵심 동기화·검증·관측·diff 명령 핸들러를 분리해
#   파일 길이·함수 길이·복잡도 한도를 준수하고 지연 import로 시작 지연을 막는다.
# [동작] 입력: 파싱된 argparse.Namespace → 처리: 서브커맨드별 도메인 모듈 지연 import 및
#   실행 → 출력: 표준출력 마크다운/JSON 및 POSIX 종료 코드(0/1/2).
# [확인] tests/test_garden.py·test_cli_contract.py·test_regression.py 통과로 확인.
# [한계] ~/githubs·~/central-docs·~/.claude/hooks-logs는 읽기 전용으로만 접근한다.
"""Core subcommand handlers (sync, check, report, metrics, verify, diff) for garden CLI."""

from __future__ import annotations

import argparse
import json
import pathlib
import sys
from collections.abc import Sequence
from typing import TYPE_CHECKING

from garden.cli.io import (
    BUNDLE_SCHEMA_VERSION,
    TOOL_NAME,
    GardenBundle,
    format_actionable_error,
    load_bundle_from_args,
    normalize_central_docs_paths,
    should_use_color,
    sync_managed_badges,
    sync_managed_files,
    sync_profile_mirror,
    write_bundle_snapshot,
)
from garden.cli.parser_core import build_parser

if TYPE_CHECKING:
    from garden.catalog import GardenCatalog
    from metrics.models import WorkspaceSnapshot


def build_managed_blocks(
    catalog: GardenCatalog,
    snapshot: WorkspaceSnapshot,
    *,
    cli_commands_md: str | None = None,
) -> dict[str, str]:
    """Compute all deterministic AUTO block payloads (lazy-delegating to garden.markers)."""
    from garden.markers import build_managed_blocks as _build_managed_blocks

    return _build_managed_blocks(catalog, snapshot, cli_commands_md=cli_commands_md)


def cmd_verify(args: argparse.Namespace) -> int:
    """Execute `garden verify` multi-stage idempotency, TZ, test, and linter pipeline."""
    from garden.verifier import VerifyOptions, render_verify_json, run_verify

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


def cmd_metrics(args: argparse.Namespace) -> int:
    """Execute `garden metrics` standalone 3-pillar + central-docs measurement."""
    from garden.catalog import resolve_deterministic_as_of
    from metrics.cli import build_snapshot, parse_as_of
    from metrics.renderer import render_json as render_metrics_json
    from metrics.renderer import render_markdown as render_metrics_markdown

    eff_central_input, eff_central_repo = normalize_central_docs_paths(
        workspace_dir=args.workspace,
        central_docs_dir=args.central_docs,
        local_only=args.local_only or args.no_central_docs,
    )
    siblings: list[tuple[str, pathlib.Path]] = []
    if not args.no_siblings:
        if eff_central_repo is not None and not args.local_only:
            siblings.append(("central-docs", eff_central_repo))
        siblings.append(("github-gardenning", args.garden_dir))
    eff_ws = pathlib.Path("/nonexistent-local-only") if args.local_only else args.workspace
    eff_hooks = pathlib.Path("/nonexistent-local-only") if args.local_only else args.hooks_dir
    as_of = (
        parse_as_of(args.as_of)
        if args.as_of
        else resolve_deterministic_as_of(
            workspace_dir=eff_ws,
            sibling_dirs=siblings,
            central_docs_dir=eff_central_input,
            timeout=args.timeout,
        )
    )
    snapshot = build_snapshot(
        workspace_dir=eff_ws,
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
    out = render_metrics_json(snapshot) if use_json else render_metrics_markdown(snapshot)
    sys.stdout.write(out)
    return 0


def cmd_diff(args: argparse.Namespace) -> int:
    """Execute `garden diff` comparing a baseline snapshot against target or live metrics."""
    from garden.diff import (
        compute_snapshot_diff,
        load_snapshot_from_json,
        render_diff_json,
        render_diff_markdown,
    )

    base_path = (
        args.base if args.base is not None else (args.garden_dir / "snapshots" / "baseline.json")
    )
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
                        "or omit `--target` to compare live metrics."
                    ),
                )
            )
            return 1
        target_snap = load_snapshot_from_json(args.target)
    else:
        target_snap = load_bundle_from_args(args).snapshot

    diff_res = compute_snapshot_diff(base_snap, target_snap)
    use_json = args.json or args.format == "json"
    sys.stdout.write(render_diff_json(diff_res) if use_json else render_diff_markdown(diff_res))
    return 1 if (args.fail_on_regression and diff_res.regressions) else 0


def _emit_sync_json(
    mode: str,
    bundle: GardenBundle,
    mirror_changed: bool,
    badges_changed: tuple[str, ...],
    changed: Sequence[tuple[str, tuple[str, ...]]],
) -> int:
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


def _emit_sync_text(
    mode: str,
    bundle: GardenBundle,
    mirror_changed: bool,
    badges_changed: tuple[str, ...],
    changed: Sequence[tuple[str, tuple[str, ...]]],
) -> int:
    if not mirror_changed and not badges_changed and not changed:
        sys.stdout.write(
            f"garden sync ({mode}): 0 files changed "
            f"(up-to-date, as_of={bundle.snapshot.generated_at})\n"
        )
        return 0
    if mirror_changed:
        sys.stdout.write(f"garden sync ({mode}): GITHUB_PROFILE_README.md [PROFILE_MIRROR]\n")
    for rel in badges_changed:
        sys.stdout.write(f"garden sync ({mode}): {rel} [SVG_BADGE]\n")
    for rel, ids in changed:
        sys.stdout.write(f"garden sync ({mode}): {rel} [{', '.join(ids)}]\n")
    return 0


def _write_sync_snapshots(
    args: argparse.Namespace,
    bundle: GardenBundle,
    any_changed: bool,
) -> None:
    targets: list[pathlib.Path] = []
    if args.write_snapshot is not None:
        targets.append(args.write_snapshot)
    if args.update_baseline and not args.dry_run:
        targets.append(args.garden_dir / "snapshots" / "baseline.json")
    if not targets:
        return
    needs_refresh = not args.dry_run and args.from_snapshot is None and any_changed
    post_bundle = load_bundle_from_args(args, force_live=True) if needs_refresh else bundle
    for snap_path in targets:
        write_bundle_snapshot(post_bundle, snap_path)


def _check_sync_workspace_ready(args: argparse.Namespace, bundle: GardenBundle) -> bool:
    if (
        not args.local_only
        and args.from_snapshot is None
        and bundle.catalog.workspace_status != "live"
    ):
        sys.stderr.write(
            format_actionable_error(
                f"workspace SSOT not accessible at {args.workspace}",
                target=str(
                    args.workspace / "dev-tools" / "dev-toolchain" / "workspace" / "repos.tsv"
                ),
                fix=(
                    "Verify --workspace points to ~/githubs, "
                    "or pass --local-only / --from-snapshot for offline sync."
                ),
            )
        )
        return False
    return True


def cmd_sync(
    args: argparse.Namespace,
    bundle: GardenBundle,
    blocks: dict[str, str],
) -> int:
    """Execute `garden sync` idempotently for profile mirror, badges, and AUTO blocks."""
    from garden.badges import build_managed_badges
    from garden.doc_commands import render_cli_commands_reference

    if not _check_sync_workspace_ready(args, bundle):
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
    badges_info = sync_managed_badges(args.garden_dir, badge_payloads, dry_run=args.dry_run)
    badges_changed = tuple(rel for rel, _ in badges_info)

    if not args.dry_run and any(newly_created for _, newly_created in badges_info):
        bundle = load_bundle_from_args(args)
        blocks = build_managed_blocks(
            bundle.catalog,
            bundle.snapshot,
            cli_commands_md=render_cli_commands_reference(build_parser()),
        )

    changed = sync_managed_files(args.garden_dir, blocks, dry_run=args.dry_run)
    _write_sync_snapshots(args, bundle, bool(changed or mirror_changed or badges_changed))
    mode = "dry-run" if args.dry_run else "synced"
    if args.json:
        return _emit_sync_json(mode, bundle, mirror_changed, badges_changed, changed)
    return _emit_sync_text(mode, bundle, mirror_changed, badges_changed, changed)


def cmd_check(
    args: argparse.Namespace,
    bundle: GardenBundle,
    blocks: dict[str, str],
) -> int:
    """Execute `garden check` read-only drift, schema, link, path, and mirror gate."""
    from garden.checker import render_check_json, render_check_text, run_checks

    ws_for_mirror = (
        None if (args.local_only or args.from_snapshot is not None) else args.workspace
    )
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


def cmd_report(args: argparse.Namespace, bundle: GardenBundle) -> int:
    """Execute `garden report` unified Markdown or JSON observation output."""
    from garden.markers import render_unified_report

    use_json = args.json or args.format == "json"
    if use_json:
        text = json.dumps(bundle.to_dict(), ensure_ascii=False, indent=2, sort_keys=True) + "\n"
        sys.stdout.write(text)
    else:
        sys.stdout.write(render_unified_report(bundle.catalog, bundle.snapshot))
    return 0


def cmd_bundle_dispatch(args: argparse.Namespace) -> int:
    """Load GardenBundle + managed blocks once and dispatch sync/check/report/build-site."""
    from garden.cli.cmd_tools import cmd_build_site
    from garden.doc_commands import render_cli_commands_reference

    bundle = load_bundle_from_args(args)
    blocks = build_managed_blocks(
        bundle.catalog,
        bundle.snapshot,
        cli_commands_md=render_cli_commands_reference(build_parser()),
    )
    if args.command == "sync":
        return cmd_sync(args, bundle, blocks)
    if args.write_snapshot is not None:
        write_bundle_snapshot(bundle, args.write_snapshot)
    if args.command == "check":
        return cmd_check(args, bundle, blocks)
    if args.command == "report":
        return cmd_report(args, bundle)
    if args.command == "build-site":
        return cmd_build_site(args, bundle)
    return 2
