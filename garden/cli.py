# ---
# title: garden-cli
# description: github-gardenning 결정론적 POSIX/Agent-Ergonomic CLI 명령 핸들러 및 공개 파사드
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-11'
# updated_date: '2026-12-12'
# ---
# [왜] 미러·배지·AUTO 갱신·린트·3대 지표·diff·5단계 검증·게이트 감사를 단일 CLI 진입점으로 통합하되,
#   파서(cli_parser)·번들 I/O(cli_io) 분리와 서브커맨드 지연 import로 CLI 시작 지연(--help/--version)을 최소화한다.
# [동작] 입력: 10종 서브커맨드 및 공통 플래그 → 처리: 인자 검증 후 서브커맨드별 핸들러 실행 →
#   출력: 사람용 표 또는 --json 순수 JSON(exit 0/1/2/130).
# [확인] tests/test_garden.py·test_regression.py·test_cli_contract.py·test_properties.py·cli-audit --strict 통과.
# [한계] ~/githubs·~/central-docs·~/.claude/hooks-logs는 읽기 전용으로만 접근하며, git commit·push는 수행하지 않는다.
"""POSIX/GNU & Agent-Ergonomic CLI dispatcher and facade for github-gardenning."""

from __future__ import annotations

import argparse
import json
import math
import pathlib
import sys
from collections.abc import Sequence
from typing import TYPE_CHECKING

from garden.cli_io import (
    BUNDLE_SCHEMA_VERSION,
    TOOL_NAME,
    GardenBundle,
    atomic_write_bytes,
    atomic_write_text,
    format_actionable_error,
    load_bundle_from_args,
    load_or_build_bundle,
    normalize_central_docs_paths,
    should_use_color,
    sync_managed_badges,
    sync_managed_files,
    sync_profile_mirror,
    write_bundle_snapshot,
)
from garden.cli_parser import build_parser

if TYPE_CHECKING:
    from garden.catalog import GardenCatalog
    from metrics.models import WorkspaceSnapshot

__all__ = [
    "BUNDLE_SCHEMA_VERSION",
    "TOOL_NAME",
    "GardenBundle",
    "atomic_write_bytes",
    "atomic_write_text",
    "build_managed_blocks",
    "build_parser",
    "format_actionable_error",
    "load_or_build_bundle",
    "main",
    "should_use_color",
    "sync_managed_badges",
    "sync_managed_files",
    "sync_profile_mirror",
    "write_bundle_snapshot",
]


def build_managed_blocks(
    catalog: GardenCatalog,
    snapshot: WorkspaceSnapshot,
    *,
    cli_commands_md: str | None = None,
) -> dict[str, str]:
    """Compute all deterministic AUTO block payloads (lazy-delegating to garden.markers)."""
    from garden.markers import build_managed_blocks as _build_managed_blocks

    return _build_managed_blocks(catalog, snapshot, cli_commands_md=cli_commands_md)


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
        from metrics.cli import parse_as_of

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
        from garden.gate_audit_selftest import (
            render_self_test_json,
            render_self_test_markdown,
            run_gate_audit_self_test,
        )

        st_report = run_gate_audit_self_test()
        md_text = render_self_test_markdown(st_report)
        if args.markdown_out is not None:
            atomic_write_text(args.markdown_out, md_text)
        sys.stdout.write(render_self_test_json(st_report) if use_json else md_text)
        return 0 if st_report.verdict == "PASS" else 1

    from garden.gate_audit import run_gate_audit
    from garden.gate_audit_core import render_gate_audit_json, render_gate_audit_markdown
    from metrics.cli import parse_as_of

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
    from garden.markdown_schema import scaffold_markdown_document, validate_markdown_document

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
                fix="Report template bug in garden/markdown_scaffold.py.",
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
    from garden.catalog import resolve_deterministic_as_of
    from garden.markers import patch_markers
    from metrics.cli import parse_as_of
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

    registry = build_default_registry()
    ws_dir = None if args.local_only else args.workspace
    repos_scanned, manifests = GitWorkspaceScanner(args.garden_dir, ws_dir, registry, timeout=args.timeout).scan()
    facts = parse_manifests(manifests, registry)
    rationales = MarkdownRationaleRepository(args.garden_dir).load_all()

    cache_path = args.garden_dir / "snapshots" / "deps-enrichment.json"
    existing_cache = load_enrichment_cache(cache_path)
    enricher: OfflineCacheEnricher | OnlineRegistryEnricher = (
        OnlineRegistryEnricher() if args.enrich else OfflineCacheEnricher()
    )
    enrichments = enricher.enrich(group_facts_by_canonical_id(facts), existing_cache)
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
    stack_report = join_stack_report(
        repos_scanned=repos_scanned,
        manifests_parsed=len(manifests),
        facts=facts,
        rationales=rationales,
        enrichments=enrichments,
        generated_at=eff_as_of.strftime("%Y-%m-%d %H:%M %z"),
    )

    md_renderer = MarkdownCatalogRenderer()
    sbom_renderer = CycloneDxRenderer()
    json_renderer = JsonStackRenderer()

    if args.sync and not args.dry_run:
        catalog_doc = args.garden_dir / "TECH_STACK_CATALOG.md"
        if catalog_doc.is_file():
            cur_text = catalog_doc.read_text(encoding="utf-8")
            updated_doc, _ = patch_markers(cur_text, {"TECH_STACK_INDEX": md_renderer.render(stack_report)})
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


def _cmd_metrics(args: argparse.Namespace) -> int:
    from garden.catalog import resolve_deterministic_as_of
    from metrics.cli import build_snapshot, parse_as_of
    from metrics.renderer import render_json as render_metrics_json
    from metrics.renderer import render_markdown as render_metrics_markdown

    eff_central_input, eff_central_repo_dir = normalize_central_docs_paths(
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
    from garden.diff import (
        compute_snapshot_diff,
        load_snapshot_from_json,
        render_diff_json,
        render_diff_markdown,
    )

    base_path = args.base if args.base is not None else (args.garden_dir / "snapshots" / "baseline.json")
    if not base_path.is_file():
        sys.stderr.write(
            format_actionable_error(
                f"baseline snapshot not found: {base_path}",
                target=str(base_path),
                fix="Run `garden sync --update-baseline` to generate snapshots/baseline.json, or pass `--base <path>`.",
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
                    fix="Pass an existing JSON snapshot to `--target` or omit `--target` to compare live metrics.",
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
    from garden.badges import build_managed_badges
    from garden.doc_commands import render_cli_commands_reference

    if not args.local_only and args.from_snapshot is None and bundle.catalog.workspace_status != "live":
        sys.stderr.write(
            format_actionable_error(
                f"workspace SSOT not accessible at {args.workspace}",
                target=str(args.workspace / "dev-tools" / "dev-toolchain" / "workspace" / "repos.tsv"),
                fix="Verify --workspace points to ~/githubs, or pass --local-only / --from-snapshot for offline sync.",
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
        bundle = load_bundle_from_args(args)
        blocks = build_managed_blocks(
            bundle.catalog,
            bundle.snapshot,
            cli_commands_md=render_cli_commands_reference(build_parser()),
        )

    changed = sync_managed_files(args.garden_dir, blocks, dry_run=args.dry_run)
    snapshot_targets = [
        *([] if args.write_snapshot is None else [args.write_snapshot]),
        *([] if not (args.update_baseline and not args.dry_run) else [args.garden_dir / "snapshots" / "baseline.json"]),
    ]
    if snapshot_targets:
        needs_refresh = (
            not args.dry_run
            and args.from_snapshot is None
            and bool(changed or mirror_changed or badges_changed)
        )
        post_bundle = load_bundle_from_args(args, force_live=True) if needs_refresh else bundle
        for snap_path in snapshot_targets:
            write_bundle_snapshot(post_bundle, snap_path)

    return _emit_sync_output(args, bundle, mirror_changed, badges_changed, changed)


def _cmd_check(args: argparse.Namespace, bundle: GardenBundle, blocks: dict[str, str]) -> int:
    from garden.checker import render_check_json, render_check_text, run_checks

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


def _cmd_report(args: argparse.Namespace, bundle: GardenBundle) -> int:
    from garden.markers import render_unified_report

    use_json = args.json or args.format == "json"
    if use_json:
        sys.stdout.write(json.dumps(bundle.to_dict(), ensure_ascii=False, indent=2, sort_keys=True) + "\n")
    else:
        sys.stdout.write(render_unified_report(bundle.catalog, bundle.snapshot))
    return 0


def _cmd_build_site(args: argparse.Namespace, bundle: GardenBundle) -> int:
    from garden.pages import build_static_site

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


def _cmd_bundle_dispatch(args: argparse.Namespace) -> int:
    from garden.doc_commands import render_cli_commands_reference

    bundle = load_bundle_from_args(args)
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
        return _cmd_check(args, bundle, blocks)
    if args.command == "report":
        return _cmd_report(args, bundle)
    if args.command == "build-site":
        return _cmd_build_site(args, bundle)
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
        return handler(args) if handler is not None else _cmd_bundle_dispatch(args)
    except KeyboardInterrupt:
        sys.stderr.write("error: interrupted by user (SIGINT)\n")
        return 130
    except (OSError, TimeoutError, ValueError, TypeError, KeyError, json.JSONDecodeError) as exc:
        sys.stderr.write(
            format_actionable_error(
                str(exc),
                fix="Check input paths/JSON integrity or run with `--help` for valid options.",
            )
        )
        return 1
