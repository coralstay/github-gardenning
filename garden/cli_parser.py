# ---
# title: garden-cli-parser
# description: garden CLI 10개 서브커맨드의 POSIX/GNU/Agent-Ergonomic argparse 파서 조립기
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] 372줄 단일 build_parser 함수를 서브커맨드별 독립 등록 함수로 분해해 옵션 추가·검증과
#   lint.doc_commands 파서 계약 유지를 명확하게 분리한다.
# [동작] 입력: prog 이름 → 처리: 공통 옵션(_add_common_args)과 10개 서브커맨드 파서 조립 →
#   출력: argparse.ArgumentParser.
# [확인] tests/test_cli_contract.py·test_doc_commands.py·cli-audit --strict 통과로 확인.
# [한계] 파서 정의 전용 모듈이며 실행 로직이나 외부 서브프로세스 호출을 포함하지 않는다.
"""Modular argparse CLI builder for all 10 garden subcommands."""

from __future__ import annotations

import argparse
import pathlib
from typing import Any

from garden import __version__

TOOL_NAME = "garden"
_DEFAULT_GIT_TIMEOUT = 30.0
_DEFAULT_VERIFY_TIMEOUT = 120.0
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


def resolve_default_garden_dir() -> pathlib.Path:
    """Resolve repo root when running from checkout, or cwd when installed into site-packages."""
    pkg_parent = pathlib.Path(__file__).resolve().parent.parent
    if (pkg_parent / "README.md").is_file() and (pkg_parent / "pyproject.toml").is_file():
        return pkg_parent
    return pathlib.Path.cwd()


def _add_common_args(parser: argparse.ArgumentParser, default_timeout: float = _DEFAULT_GIT_TIMEOUT) -> None:
    default_garden = resolve_default_garden_dir()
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


def _register_sync_parser(sub: Any, prog: str) -> None:
    p = sub.add_parser(
        "sync",
        help="Idempotently update profile mirror, SVG badges, and AUTO marker blocks",
        description=(
            "Idempotently mirror GITHUB_PROFILE_README.md, render managed SVG badges, "
            "and patch AUTO blocks atomically."
        ),
        epilog=f"Examples:\n  {prog} sync --dry-run\n  {prog} sync --json --update-baseline\n",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    _add_common_args(p)
    p.add_argument("--dry-run", action="store_true", help="Report files that would change without writing")
    p.add_argument(
        "--no-profile-mirror",
        action="store_true",
        help="Skip mirroring ~/githubs/.github-profile/README.md into GITHUB_PROFILE_README.md",
    )
    p.add_argument(
        "--no-badges",
        action="store_true",
        help="Skip rendering managed SVG badges (badges/repos.svg, badges/archive.svg)",
    )
    p.add_argument(
        "--update-baseline",
        action="store_true",
        help="Also persist post-sync GardenBundle JSON to <garden-dir>/snapshots/baseline.json",
    )
    p.add_argument("--json", action="store_true", help="Emit canonical JSON summary on stdout")


def _register_check_parser(sub: Any, prog: str) -> None:
    p = sub.add_parser(
        "check",
        help="Run read-only drift, link, path, and mirror checks (exit 0/1)",
        description="Run deterministic read-only drift, link, /Users path, mirror, and MANIFEST integrity checks.",
        epilog=f"Examples:\n  {prog} check --strict-upstream\n  {prog} check --strict-upstream --json\n",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    _add_common_args(p)
    p.add_argument("--format", choices=("text", "json"), default="text", help="Check output format")
    p.add_argument("--json", action="store_true", help="Shorthand for --format json (pure JSON on stdout)")
    p.add_argument(
        "--strict-upstream",
        action="store_true",
        help="Treat upstream central-docs warnings or .opensource leakage as FAIL instead of WARN",
    )


def _register_report_parser(sub: Any, prog: str) -> None:
    p = sub.add_parser(
        "report",
        help="Print unified bound report (metrics + central-docs + catalog)",
        description="Render a combined read-only report across 3-pillar metrics, central-docs, and workspace catalog.",
        epilog=f"Examples:\n  {prog} report --format markdown\n  {prog} report --json\n",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    _add_common_args(p)
    p.add_argument("--format", choices=("markdown", "json"), default="markdown", help="Report format")
    p.add_argument("--json", action="store_true", help="Shorthand for --format json (pure JSON on stdout)")


def _register_metrics_parser(sub: Any, prog: str) -> None:
    p = sub.add_parser(
        "metrics",
        help="Compute 3x3 matrix and 3-pillar + central-docs metrics standalone",
        description="Compute Pillar A/B/C + MANIFEST.json metrics standalone (equivalent to python3 -m metrics).",
        epilog=(
            f"Examples:\n  {prog} metrics --format markdown\n"
            f"  {prog} metrics --json --as-of 2026-12-11T15:30:00+09:00\n"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    _add_common_args(p)
    p.add_argument("--format", choices=("markdown", "json"), default="markdown", help="Metrics output format")
    p.add_argument("--json", action="store_true", help="Shorthand for --format json (pure JSON on stdout)")
    p.add_argument("--no-siblings", action="store_true", help="Exclude ~/central-docs and ~/github-gardenning")
    p.add_argument("--no-central-docs", action="store_true", help="Skip reading ~/central-docs/MANIFEST.json")


def _register_verify_parser(sub: Any, prog: str) -> None:
    p = sub.add_parser(
        "verify",
        help="Run 5-stage idempotent sync, cross-TZ check, unittest, and linter gate",
        description=(
            "Run end-to-end idempotent verification: sync pass-1, pass-2 (0 diff), "
            "local vs UTC check, tests, and linters."
        ),
        epilog=f"Examples:\n  {prog} verify --with-linters\n  {prog} verify --check-only --with-linters --json\n",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    _add_common_args(p, default_timeout=_DEFAULT_VERIFY_TIMEOUT)
    p.add_argument("--dry-run", action="store_true", help="Preview sync without mutating files")
    p.add_argument("--check-only", action="store_true", help="Skip sync; run strict check + tests + linters only")
    p.add_argument(
        "--no-strict-upstream",
        action="store_true",
        help="Downgrade upstream warnings from FAIL to WARN",
    )
    p.add_argument("--skip-tests", action="store_true", help="Skip unittest discovery")
    p.add_argument(
        "--with-linters",
        action="store_true",
        help="Also run ~/githubs/bin/ruff, source-header lint --strict, and cli-audit --strict",
    )
    p.add_argument("--json", action="store_true", help="Emit canonical JSON stage report on stdout")


def _register_diff_parser(sub: Any, prog: str) -> None:
    p = sub.add_parser(
        "diff",
        help="Compare a baseline snapshot against current metrics or a target snapshot",
        description=(
            "Compute deterministic metric deltas, 3x3 cell moves, quality transitions, "
            "and regressions between two snapshots."
        ),
        epilog=f"Examples:\n  {prog} diff\n  {prog} diff --base snapshots/baseline.json --json --fail-on-regression\n",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    _add_common_args(p)
    p.add_argument(
        "--base",
        type=pathlib.Path,
        default=None,
        help="Baseline GardenBundle/WorkspaceSnapshot JSON (default: <garden-dir>/snapshots/baseline.json)",
    )
    p.add_argument(
        "--target",
        type=pathlib.Path,
        default=None,
        help="Optional target snapshot JSON (default: compute current snapshot live)",
    )
    p.add_argument("--format", choices=("markdown", "json"), default="markdown", help="Diff output format")
    p.add_argument("--json", action="store_true", help="Shorthand for --format json (pure JSON on stdout)")
    p.add_argument(
        "--fail-on-regression",
        action="store_true",
        help="Return exit code 1 if any regression is detected",
    )


def _register_new_parser(sub: Any, prog: str) -> None:
    p = sub.add_parser(
        "new",
        help="Scaffold a 10-type Markdown doc (decision/note/prompt/retrospective/runbook/todo/reference/tech-stack)",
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
    p.add_argument("doc_type", choices=_CREATABLE_DOC_TYPES, help="Governed Markdown document type")
    p.add_argument("slug", type=str, help="Short kebab-case slug (normalized automatically)")
    p.add_argument(
        "--garden-dir",
        type=pathlib.Path,
        default=resolve_default_garden_dir(),
        help="Path to github-gardenning directory (default: repo root)",
    )
    p.add_argument("--title", type=str, default=None, help="Document title (default: title-cased slug)")
    p.add_argument(
        "--target-repo",
        dest="target_repos",
        action="append",
        default=None,
        help="Target repository name (repeatable; default: github-gardenning)",
    )
    p.add_argument("--owner", type=str, default="antigravity", help="Owner for todo/runbook (default: antigravity)")
    p.add_argument(
        "--priority",
        choices=_TODO_PRIORITIES,
        default="medium",
        help="Priority for todo cards (default: medium)",
    )
    p.add_argument("--date", type=str, default=None, help="Creation date YYYY-MM-DD (default: today)")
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
    p.add_argument("--dry-run", action="store_true", help="Preview generated path and content without writing")
    p.add_argument("--json", action="store_true", help="Emit canonical JSON summary on stdout")


def _register_stack_parser(sub: Any, prog: str) -> None:
    p = sub.add_parser(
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
    _add_common_args(p)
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
        help="Atomically patch TECH_STACK_CATALOG.md AUTO block and write snapshots/deps-sbom.json",
    )
    p.add_argument(
        "--write-sbom",
        type=pathlib.Path,
        default=None,
        help="Write CycloneDX 1.6 SBOM JSON to explicit path",
    )
    p.add_argument("--dry-run", action="store_true", help="Preview --sync/--enrich without writing files")
    p.add_argument(
        "--check-uncurated",
        action="store_true",
        help="Return exit code 1 if any detected component lacks a catalog/tech-stack/*.md card",
    )


def _register_build_site_parser(sub: Any, prog: str) -> None:
    p = sub.add_parser(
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
    _add_common_args(p)
    p.add_argument(
        "--out",
        type=pathlib.Path,
        default=pathlib.Path("_site"),
        help="Output directory for generated static site (default: _site)",
    )
    p.add_argument("--dry-run", action="store_true", help="List planned output files without writing")
    p.add_argument("--json", action="store_true", help="Emit canonical JSON summary on stdout")


def _register_gate_audit_parser(sub: Any, prog: str) -> None:
    p = sub.add_parser(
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
    _add_common_args(p)
    p.add_argument("--days", type=int, default=30, help="Git history escape lookback window in days (default: 30)")
    p.add_argument(
        "--coverage-json",
        type=pathlib.Path,
        default=None,
        help="Optional coverage.py JSON report path to verify measured >= 80%% coverage",
    )
    p.add_argument(
        "--online",
        action="store_true",
        help="Opt-in remote telemetry via gh CLI (MTTR, Flaky, CodeQL, Scorecard) and live Pages HTTPS probe",
    )
    p.add_argument(
        "--with-tools",
        action="store_true",
        help="Also execute available local static/security tools (ruff, mypy, vulture, zizmor, actionlint, gitleaks)",
    )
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
        help="Return exit code 1 if any G1-G12 defense posture gate or orchestrated tool probe fails",
    )
    p.add_argument(
        "--fail-on-escape",
        action="store_true",
        help="Return exit code 1 if overall verdict is BREACH (including Q_fix>25%%, flaky, high CodeQL, unsigned)",
    )
    p.add_argument(
        "--self-test",
        action="store_true",
        help="Run adversarial watch-the-watchmen canary self-test proving gate-audit detects every breach",
    )
    p.add_argument(
        "--markdown-out",
        type=pathlib.Path,
        default=None,
        help="Optional path to also write rendered Markdown scorecard in the same single invocation",
    )


def build_parser(prog: str = TOOL_NAME) -> argparse.ArgumentParser:
    """Build POSIX/GNU & Agent-Ergonomic subcommand CLI parser (AE-08)."""
    root_epilog = (
        "Examples:\n"
        f'  {prog} new decision my-adr --title "Title"  Scaffold schema-compliant Markdown doc\n'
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
    for register in (
        _register_sync_parser,
        _register_check_parser,
        _register_report_parser,
        _register_metrics_parser,
        _register_verify_parser,
        _register_diff_parser,
        _register_new_parser,
        _register_stack_parser,
        _register_build_site_parser,
        _register_gate_audit_parser,
    ):
        register(sub, prog)
    return parser
