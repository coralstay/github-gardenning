# ---
# title: garden-cli-cmd-tools
# description: garden CLI 보조 4개 서브커맨드(new·stack·build-site·gate-audit) 실행 핸들러
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] 문서 스캐폴딩(new)·기술 스택 수집(stack)·Pages 빌드(build-site)·게이트 감사(gate-audit)
#   핸들러를 핵심 명령과 분리해 모듈 응집도와 지연 import 경계를 유지한다.
# [동작] 입력: argparse.Namespace → 처리: 대상 도메인 패키지를 지연 import 후 실행 및
#   원자적 파일 출력 → 출력: 표준출력 텍스트/JSON 및 POSIX 종료 코드(0/1).
# [확인] tests/test_garden.py·test_stack.py·test_markdown_schema.py·test_gate_audit.py로 확인.
# [한계] gate-audit 원격 조회(--online)와 stack 보강(--enrich)은
#   명시적 옵트인 시에만 수행한다.
"""Tool subcommand handlers (new, stack, build-site, gate-audit) for garden CLI."""

from __future__ import annotations

import argparse
import json
import pathlib
import sys
from typing import TYPE_CHECKING, Any

from garden.cli.io import (
    BUNDLE_SCHEMA_VERSION,
    TOOL_NAME,
    GardenBundle,
    atomic_write_text,
    format_actionable_error,
)

if TYPE_CHECKING:
    from stack.domain import StackReport


def _emit_new_output(args: argparse.Namespace, rel_path: str, content: str) -> int:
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
        sys.stdout.write(
            json.dumps(new_payload, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
        )
    else:
        sys.stdout.write(f"garden new ({mode}): {rel_path} [doc_type={args.doc_type}]\n")
    return 0


def cmd_new(args: argparse.Namespace) -> int:
    """Execute `garden new` to scaffold and self-validate a governed Markdown document."""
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
    return _emit_new_output(args, rel_path, content)


def _sync_stack_artifacts(
    args: argparse.Namespace,
    md_text: str,
    sbom_text: str,
) -> None:
    from garden.markers import patch_markers

    if args.sync and not args.dry_run:
        catalog_doc = args.garden_dir / "TECH_STACK_CATALOG.md"
        if catalog_doc.is_file():
            cur_text = catalog_doc.read_text(encoding="utf-8")
            updated_doc, _ = patch_markers(cur_text, {"TECH_STACK_INDEX": md_text})
            if updated_doc != cur_text:
                atomic_write_text(catalog_doc, updated_doc)
        sbom_out = args.write_sbom or (args.garden_dir / "snapshots" / "deps-sbom.json")
        atomic_write_text(sbom_out, sbom_text)
    elif args.write_sbom is not None and not args.dry_run:
        atomic_write_text(args.write_sbom, sbom_text)


def _build_stack_report(args: argparse.Namespace) -> StackReport:
    from garden.catalog import resolve_deterministic_as_of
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

    registry = build_default_registry()
    ws_dir = None if args.local_only else args.workspace
    scanner = GitWorkspaceScanner(args.garden_dir, ws_dir, registry, timeout=args.timeout)
    repos_scanned, manifests = scanner.scan()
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
        ws_as_of = (
            pathlib.Path("/nonexistent-local-only") if args.local_only else args.workspace
        )
        eff_as_of = resolve_deterministic_as_of(
            workspace_dir=ws_as_of,
            sibling_dirs=[("github-gardenning", args.garden_dir)],
            central_docs_dir=None,
            timeout=args.timeout,
        )
    return join_stack_report(
        repos_scanned=repos_scanned,
        manifests_parsed=len(manifests),
        facts=facts,
        rationales=rationales,
        enrichments=enrichments,
        generated_at=eff_as_of.strftime("%Y-%m-%d %H:%M %z"),
    )


def cmd_stack(args: argparse.Namespace) -> int:
    """Execute `garden stack` to scan manifests, join rationales, and render catalog/SBOM."""
    from stack.renderer import CycloneDxRenderer, JsonStackRenderer, MarkdownCatalogRenderer

    stack_report = _build_stack_report(args)
    md_text = MarkdownCatalogRenderer().render(stack_report)
    sbom_text = CycloneDxRenderer().render(stack_report)
    _sync_stack_artifacts(args, md_text, sbom_text)

    out_fmt = "json" if args.json else args.format
    if out_fmt == "json":
        sys.stdout.write(JsonStackRenderer().render(stack_report))
    elif out_fmt == "cyclonedx":
        sys.stdout.write(sbom_text)
    else:
        sys.stdout.write(md_text + "\n")
    return 1 if (args.check_uncurated and stack_report.uncurated_count > 0) else 0


def cmd_build_site(args: argparse.Namespace, bundle: GardenBundle) -> int:
    """Execute `garden build-site` to emit deterministic GitHub Pages artifacts."""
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
        sys.stdout.write(
            json.dumps(site_payload, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
        )
    else:
        sys.stdout.write(f"garden build-site ({mode}): {len(files)} file(s) -> {args.out}\n")
    return 0


def _cmd_gate_audit_self_test(args: argparse.Namespace, use_json: bool) -> int:
    from garden.gate_audit import (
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


def _gate_audit_exit_code(args: argparse.Namespace, report: Any) -> int:
    if args.fail_on_escape and report.verdict == "BREACH":
        return 1
    if args.fail_on_posture_breach:
        posture_failed = any(c.status == "FAIL" for c in report.checks)
        tools_failed = any(p.status == "FAIL" for p in report.tool_probes)
        if posture_failed or tools_failed:
            return 1
    return 0


def cmd_gate_audit(args: argparse.Namespace) -> int:
    """Execute `garden gate-audit` (G1-G12 posture and E1-E8 escape telemetry)."""
    use_json = args.json or args.format == "json"
    if args.self_test:
        return _cmd_gate_audit_self_test(args, use_json)

    from garden.gate_audit import (
        render_gate_audit_json,
        render_gate_audit_markdown,
        run_gate_audit,
    )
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
    return _gate_audit_exit_code(args, report)
