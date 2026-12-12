# ---
# title: garden-cli-parser-core
# description: garden CLI 핵심 6개 서브커맨드 및 루트 argparse 파서 조립기
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] 10개 서브커맨드 파서 정의를 핵심 관측·동기화(parser_core)와 보조 도구(parser_tools)로
#   분할해 파일 길이·함수 길이 한도를 지키면서 doc_commands 계약을 그대로 보존한다.
# [동작] 입력: prog 이름 → 처리: 공통 옵션과 핵심 6종 + parser_tools 4종 서브파서 조립 →
#   출력: argparse.ArgumentParser.
# [확인] tests/test_cli_contract.py·test_doc_commands.py 통과로 확인.
# [한계] 파서 정의 전용 모듈이며 실행 로직이나 서브프로세스·네트워크 호출을 포함하지 않는다.
"""Core argparse subcommand registrations and root parser builder for garden CLI."""

from __future__ import annotations

import argparse
import pathlib
from typing import Any

from garden import __version__

TOOL_NAME = "garden"
_DEFAULT_GIT_TIMEOUT = 30.0
_DEFAULT_VERIFY_TIMEOUT = 120.0


def resolve_default_garden_dir() -> pathlib.Path:
    """Resolve repo root from checkout, or cwd when installed into site-packages."""
    pkg_parent = pathlib.Path(__file__).resolve().parent.parent.parent
    if (pkg_parent / "README.md").is_file() and (pkg_parent / "pyproject.toml").is_file():
        return pkg_parent
    return pathlib.Path.cwd()


def _add_common_path_args(parser: argparse.ArgumentParser) -> None:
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
        help=(
            "Path to ~/central-docs directory or MANIFEST.json "
            "(default: <workspace>/../central-docs)"
        ),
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


def _add_common_window_args(
    parser: argparse.ArgumentParser,
    default_timeout: float,
) -> None:
    parser.add_argument(
        "--as-of",
        type=str,
        default=None,
        help=(
            "Fixed ISO-8601 timestamp "
            "(default: deterministic max non-sync upstream event timestamp)"
        ),
    )
    parser.add_argument(
        "--short-days", type=int, default=7, help="Short window in days (default: 7)"
    )
    parser.add_argument(
        "--long-days", type=int, default=30, help="Long window in days (default: 30)"
    )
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


def add_common_args(
    parser: argparse.ArgumentParser,
    default_timeout: float = _DEFAULT_GIT_TIMEOUT,
) -> None:
    """Attach shared garden workspace, snapshot, window, and timeout flags to a subparser."""
    _add_common_path_args(parser)
    _add_common_window_args(parser, default_timeout)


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
    add_common_args(p)
    p.add_argument(
        "--dry-run",
        action="store_true",
        help="Report files that would change without writing",
    )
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
        description=(
            "Run deterministic read-only drift, link, /Users path, mirror, "
            "and MANIFEST integrity checks."
        ),
        epilog=(
            f"Examples:\n  {prog} check --strict-upstream\n"
            f"  {prog} check --strict-upstream --json\n"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    add_common_args(p)
    p.add_argument(
        "--format", choices=("text", "json"), default="text", help="Check output format"
    )
    p.add_argument(
        "--json", action="store_true", help="Shorthand for --format json (pure JSON on stdout)"
    )
    p.add_argument(
        "--strict-upstream",
        action="store_true",
        help=(
            "Treat upstream central-docs warnings or .opensource leakage "
            "as FAIL instead of WARN"
        ),
    )


def _register_report_parser(sub: Any, prog: str) -> None:
    p = sub.add_parser(
        "report",
        help="Print unified bound report (metrics + central-docs + catalog)",
        description=(
            "Render a combined read-only report across 3-pillar metrics, "
            "central-docs, and workspace catalog."
        ),
        epilog=f"Examples:\n  {prog} report --format markdown\n  {prog} report --json\n",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    add_common_args(p)
    p.add_argument(
        "--format", choices=("markdown", "json"), default="markdown", help="Report format"
    )
    p.add_argument(
        "--json", action="store_true", help="Shorthand for --format json (pure JSON on stdout)"
    )


def _register_metrics_parser(sub: Any, prog: str) -> None:
    p = sub.add_parser(
        "metrics",
        help="Compute 3x3 matrix and 3-pillar + central-docs metrics standalone",
        description=(
            "Compute Pillar A/B/C + MANIFEST.json metrics standalone "
            "(equivalent to python3 -m metrics)."
        ),
        epilog=(
            f"Examples:\n  {prog} metrics --format markdown\n"
            f"  {prog} metrics --json --as-of 2026-12-11T15:30:00+09:00\n"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    add_common_args(p)
    p.add_argument(
        "--format", choices=("markdown", "json"), default="markdown", help="Metrics output format"
    )
    p.add_argument(
        "--json", action="store_true", help="Shorthand for --format json (pure JSON on stdout)"
    )
    p.add_argument(
        "--no-siblings", action="store_true", help="Exclude ~/central-docs and ~/github-gardenning"
    )
    p.add_argument(
        "--no-central-docs", action="store_true", help="Skip reading ~/central-docs/MANIFEST.json"
    )


def _register_verify_parser(sub: Any, prog: str) -> None:
    p = sub.add_parser(
        "verify",
        help="Run 5-stage idempotent sync, cross-TZ check, unittest, and linter gate",
        description=(
            "Run end-to-end idempotent verification: sync pass-1, pass-2 (0 diff), "
            "local vs UTC check, tests, and linters."
        ),
        epilog=(
            f"Examples:\n  {prog} verify --with-linters\n"
            f"  {prog} verify --check-only --with-linters --json\n"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    add_common_args(p, default_timeout=_DEFAULT_VERIFY_TIMEOUT)
    p.add_argument("--dry-run", action="store_true", help="Preview sync without mutating files")
    p.add_argument(
        "--check-only",
        action="store_true",
        help="Skip sync; run strict check + tests + linters only",
    )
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
    p.add_argument(
        "--json", action="store_true", help="Emit canonical JSON stage report on stdout"
    )


def _register_diff_parser(sub: Any, prog: str) -> None:
    p = sub.add_parser(
        "diff",
        help="Compare a baseline snapshot against current metrics or a target snapshot",
        description=(
            "Compute deterministic metric deltas, 3x3 cell moves, quality transitions, "
            "and regressions between two snapshots."
        ),
        epilog=(
            f"Examples:\n  {prog} diff\n"
            f"  {prog} diff --base snapshots/baseline.json --json --fail-on-regression\n"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    add_common_args(p)
    p.add_argument(
        "--base",
        type=pathlib.Path,
        default=None,
        help=(
            "Baseline GardenBundle/WorkspaceSnapshot JSON "
            "(default: <garden-dir>/snapshots/baseline.json)"
        ),
    )
    p.add_argument(
        "--target",
        type=pathlib.Path,
        default=None,
        help="Optional target snapshot JSON (default: compute current snapshot live)",
    )
    p.add_argument(
        "--format", choices=("markdown", "json"), default="markdown", help="Diff output format"
    )
    p.add_argument(
        "--json", action="store_true", help="Shorthand for --format json (pure JSON on stdout)"
    )
    p.add_argument(
        "--fail-on-regression",
        action="store_true",
        help="Return exit code 1 if any regression is detected",
    )


def _build_root_epilog(prog: str) -> str:
    return (
        "Examples:\n"
        f'  {prog} new decision my-adr --title "Title"  Scaffold schema-compliant Markdown doc\n'
        f"  {prog} sync --dry-run                    "
        "Preview profile mirror, badges & AUTO updates\n"
        f"  {prog} sync --json                       "
        "Idempotently sync docs/badges and emit JSON\n"
        f"  {prog} check --strict-upstream --json    "
        "Run read-only drift/schema/link/path/badge gate\n"
        f"  {prog} diff --json                       "
        "Compare baseline snapshot vs current metrics\n"
        f"  {prog} build-site --from-snapshot snapshots/baseline.json --out _site\n"
        f"  {prog} stack --sync                      "
        "Collect ~/githubs + garden runtimes/libs & update SBOM/catalog\n"
        f"  {prog} gate-audit --online               "
        "Measure G1-G12 posture & E1-E8 escape/MTTR/CodeQL telemetry\n"
        f"  {prog} verify --with-linters             "
        "Run 5-stage sync, idempotency, TZ, tests & lints\n"
        f"  {prog} metrics --json                    "
        "Emit 3x3 matrix + 3-pillar + MANIFEST JSON\n"
        f"  {prog} report --format markdown          "
        "Print unified workspace observation report\n"
        "\nExit codes: 0=pass, 1=check/runtime failure, 2=usage error, 130=interrupted\n"
    )


def build_parser(prog: str = TOOL_NAME) -> argparse.ArgumentParser:
    """Build POSIX/GNU & Agent-Ergonomic subcommand CLI parser (AE-08)."""
    from garden.cli.parser_tools import (
        register_build_site_parser,
        register_gate_audit_parser,
        register_new_parser,
        register_stack_parser,
    )

    parser = argparse.ArgumentParser(
        prog=prog,
        description=(
            "Deterministic sync, integrity gate, snapshot diff, metrics, "
            "and verification CLI for github-gardenning."
        ),
        epilog=_build_root_epilog(prog),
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
        register_new_parser,
        register_stack_parser,
        register_build_site_parser,
        register_gate_audit_parser,
    ):
        register(sub, prog)
    return parser
