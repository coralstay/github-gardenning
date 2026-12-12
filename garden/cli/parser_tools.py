# ---
# title: garden-cli-parser-tools
# description: garden CLI 보조 4개 서브커맨드(new·stack·build-site·gate-audit) argparse 파서 등록기
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] 문서 스캐폴딩(new)·기술 스택(stack)·정적 사이트(build-site)·게이트 감사(gate-audit)
#   파서 정의를 parser_core에서 분리해 각 모듈·함수 크기 한도를 엄수한다.
# [동작] 입력: argparse subparsers와 prog 이름 → 처리: 4개 서브커맨드 플래그·도움말·예시 등록 →
#   출력: 등록 완료된 subparsers.
# [확인] tests/test_cli_contract.py·test_doc_commands.py 통과로 확인.
# [한계] 파서 정의 전용 모듈이며 실행 로직이나 서브프로세스·네트워크 호출을 포함하지 않는다.
"""Tool subcommand argparse registrations (new, stack, build-site, gate-audit)."""

from __future__ import annotations

import argparse
import pathlib
from typing import Any

from garden.cli.parser_core import add_common_args, resolve_default_garden_dir

_CREATABLE_DOC_TYPES: tuple[str, ...] = (
    "decision",
    "note",
    "prompt",
    "retrospective",
    "runbook",
    "todo",
    "reference",
    "tech-stack",
)
_TODO_PRIORITIES: tuple[str, ...] = ("high", "low", "medium")
_TECH_STACK_CATEGORIES: tuple[str, ...] = (
    "ci-tool",
    "cli",
    "container",
    "framework",
    "infra",
    "language",
    "library",
    "runtime",
)
_TECH_STACK_RADAR_RINGS: tuple[str, ...] = ("adopt", "assess", "hold", "trial")


def _add_new_base_args(p: argparse.ArgumentParser) -> None:
    p.add_argument(
        "doc_type", choices=_CREATABLE_DOC_TYPES, help="Governed Markdown document type"
    )
    p.add_argument("slug", type=str, help="Short kebab-case slug (normalized automatically)")
    p.add_argument(
        "--garden-dir",
        type=pathlib.Path,
        default=resolve_default_garden_dir(),
        help="Path to github-gardenning directory (default: repo root)",
    )
    p.add_argument(
        "--title", type=str, default=None, help="Document title (default: title-cased slug)"
    )
    p.add_argument(
        "--target-repo",
        dest="target_repos",
        action="append",
        default=None,
        help="Target repository name (repeatable; default: github-gardenning)",
    )
    p.add_argument(
        "--owner",
        type=str,
        default="antigravity",
        help="Owner for todo/runbook (default: antigravity)",
    )
    p.add_argument(
        "--priority",
        choices=_TODO_PRIORITIES,
        default="medium",
        help="Priority for todo cards (default: medium)",
    )
    p.add_argument(
        "--date", type=str, default=None, help="Creation date YYYY-MM-DD (default: today)"
    )


def _add_new_tech_stack_args(p: argparse.ArgumentParser) -> None:
    p.add_argument(
        "--purl",
        dest="purls",
        action="append",
        default=None,
        help="Package URL for tech-stack card (repeatable; e.g. pkg:pypi/ruff)",
    )
    p.add_argument(
        "--category",
        choices=_TECH_STACK_CATEGORIES,
        default="library",
        help="Component category for tech-stack card (default: library)",
    )
    p.add_argument(
        "--radar-ring",
        choices=_TECH_STACK_RADAR_RINGS,
        default="adopt",
        help="Tech Radar ring for tech-stack card (default: adopt)",
    )
    p.add_argument(
        "--docs-url",
        type=str,
        default="https://example.org/docs",
        help="Official documentation URL for tech-stack card",
    )
    p.add_argument(
        "--github-url",
        type=str,
        default="",
        help="Optional official GitHub repository URL for tech-stack card",
    )
    p.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview generated path and content without writing",
    )
    p.add_argument("--json", action="store_true", help="Emit canonical JSON summary on stdout")


def register_new_parser(sub: Any, prog: str) -> None:
    """Register the `garden new` document scaffolding subcommand."""
    p = sub.add_parser(
        "new",
        help=(
            "Scaffold a 10-type Markdown doc "
            "(decision/note/prompt/retrospective/runbook/todo/reference/tech-stack)"
        ),
        description=(
            "Create a new Markdown file with required YAML frontmatter and mandatory H2 sections "
            "enforced by `garden check` and CI."
        ),
        epilog=(
            "Examples:\n"
            f'  {prog} new decision ci-strategy --title "CI 전략 결정"\n'
            f"  {prog} new runbook ci-ops --owner antigravity --dry-run\n"
            f"  {prog} new todo add-pages --priority high --target-repo github-gardenning --json\n"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    _add_new_base_args(p)
    _add_new_tech_stack_args(p)


def _add_stack_flags(p: argparse.ArgumentParser) -> None:
    p.add_argument(
        "--format",
        choices=("markdown", "json", "cyclonedx"),
        default="markdown",
        help="Stack output format (default: markdown)",
    )
    p.add_argument("--json", action="store_true", help="Shorthand for --format json")
    p.add_argument(
        "--enrich",
        action="store_true",
        help="Opt-in online metadata enrichment via Google deps.dev & PyPI APIs",
    )
    p.add_argument(
        "--sync",
        action="store_true",
        help=(
            "Atomically patch TECH_STACK_CATALOG.md AUTO block "
            "and write snapshots/deps-sbom.json"
        ),
    )
    p.add_argument(
        "--write-sbom",
        type=pathlib.Path,
        default=None,
        help="Write CycloneDX 1.6 SBOM JSON to explicit path",
    )
    p.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview --sync/--enrich without writing files",
    )
    p.add_argument(
        "--check-uncurated",
        action="store_true",
        help="Return exit code 1 if any detected component lacks a catalog/tech-stack/*.md card",
    )


def register_stack_parser(sub: Any, prog: str) -> None:
    """Register the `garden stack` SBOM & tech-stack catalog subcommand."""
    p = sub.add_parser(
        "stack",
        help=(
            "Collect runtimes & libraries across ~/githubs + github-gardenning "
            "(SBOM · Catalog · --enrich)"
        ),
        description=(
            "Hexagonal Protocol-OOP collector scanning committed manifests via git ls-files, "
            "joining L2 catalog/tech-stack/*.md rationale cards and L3 enrichment cache."
        ),
        epilog=(
            "Examples:\n"
            f"  {prog} stack --format markdown\n"
            f"  {prog} stack --sync                          "
            "Patch TECH_STACK_CATALOG.md and snapshots/deps-sbom.json\n"
            f"  {prog} stack --enrich --sync                 "
            "Query deps.dev/PyPI cache, then update catalog & SBOM\n"
            f"  {prog} stack --local-only --format cyclonedx "
            "Emit CycloneDX 1.6 SBOM for github-gardenning alone\n"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    add_common_args(p)
    _add_stack_flags(p)


def register_build_site_parser(sub: Any, prog: str) -> None:
    """Register the `garden build-site` static GitHub Pages builder subcommand."""
    p = sub.add_parser(
        "build-site",
        help=(
            "Build deterministic static GitHub Pages site from snapshot, "
            "badges, and trace dashboard"
        ),
        description=(
            "Render standalone HTML5 dashboard (`index.html`), SVG badges, `.nojekyll`, "
            "and `trace_dashboard.html` for GitHub Pages deployment (G2-a)."
        ),
        epilog=(
            "Examples:\n"
            f"  {prog} build-site --from-snapshot snapshots/baseline.json --out _site\n"
            f"  {prog} build-site --from-snapshot snapshots/baseline.json --dry-run --json\n"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    add_common_args(p)
    p.add_argument(
        "--out",
        type=pathlib.Path,
        default=pathlib.Path("_site"),
        help="Output directory for generated static site (default: _site)",
    )
    p.add_argument(
        "--dry-run",
        action="store_true",
        help="List planned output files without writing",
    )
    p.add_argument("--json", action="store_true", help="Emit canonical JSON summary on stdout")


def _add_gate_audit_input_flags(p: argparse.ArgumentParser) -> None:
    p.add_argument(
        "--days",
        type=int,
        default=30,
        help="Git history escape lookback window in days (default: 30)",
    )
    p.add_argument(
        "--coverage-json",
        type=pathlib.Path,
        default=None,
        help="Optional coverage.py JSON report path to verify measured >= 80%% coverage",
    )
    p.add_argument(
        "--online",
        action="store_true",
        help=(
            "Opt-in remote telemetry via gh CLI (MTTR, Flaky, CodeQL, Scorecard) "
            "and live Pages HTTPS probe"
        ),
    )
    p.add_argument(
        "--with-tools",
        action="store_true",
        help=(
            "Also execute available local static/security tools "
            "(ruff, mypy, vulture, zizmor, actionlint, gitleaks)"
        ),
    )


def _add_gate_audit_output_flags(p: argparse.ArgumentParser) -> None:
    p.add_argument(
        "--format",
        choices=("markdown", "json"),
        default="markdown",
        help="Output format (default: markdown)",
    )
    p.add_argument("--json", action="store_true", help="Shorthand for --format json")
    p.add_argument(
        "--fail-on-posture-breach",
        action="store_true",
        help=(
            "Return exit code 1 if any G1-G12 defense posture gate "
            "or orchestrated tool probe fails"
        ),
    )
    p.add_argument(
        "--fail-on-escape",
        action="store_true",
        help=(
            "Return exit code 1 if overall verdict is BREACH "
            "(including Q_fix>25%%, flaky, high CodeQL, unsigned)"
        ),
    )
    p.add_argument(
        "--self-test",
        action="store_true",
        help=(
            "Run adversarial watch-the-watchmen canary self-test "
            "proving gate-audit detects every breach"
        ),
    )
    p.add_argument(
        "--markdown-out",
        type=pathlib.Path,
        default=None,
        help=(
            "Optional path to also write rendered Markdown scorecard "
            "in the same single invocation"
        ),
    )


def register_gate_audit_parser(sub: Any, prog: str) -> None:
    """Register the `garden gate-audit` CI/CD posture & escape telemetry subcommand."""
    p = sub.add_parser(
        "gate-audit",
        help="Measure G1-G12 CI/CD defense posture and E1-E8 gate escape telemetry",
        description=(
            "Quantitatively score CI/CD defense gates (G1-G12) and breach/escape signals "
            "(Q_fix, closed-loop fix %, unsigned commits, optional gh MTTR/Flaky/CodeQL "
            "& local tools)."
        ),
        epilog=(
            "Examples:\n"
            f"  {prog} gate-audit --from-snapshot snapshots/baseline.json "
            "--fail-on-posture-breach\n"
            f"  {prog} gate-audit --online --with-tools --format markdown\n"
            f"  {prog} gate-audit --json\n"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    add_common_args(p)
    _add_gate_audit_input_flags(p)
    _add_gate_audit_output_flags(p)
