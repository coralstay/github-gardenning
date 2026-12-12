# ---
# title: metrics-cli
# description: 3×3 매트릭스·3대 지표·MANIFEST 입력을 계산·출력하는 Python 3.9+ CLI
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-11'
# updated_date: '2026-12-12'
# ---
# [왜] git log·Claude 훅·eBPF 스냅샷·MANIFEST.json을 단일 명령으로 시점 고정
#   재현 집계한다.
# [동작] 입력: CLI 인자(--workspace·--hooks-dir·--ebpf-snapshot·--as-of·--json) →
#   처리: 수집기 4종과 3×3 분류기 실행 후 렌더러 호출 → 출력: 표준출력(exit 0/1/2).
# [확인] tests/test_metrics.py·test_regression.py CLI·시점 고정·타임존 불변으로 확인.
# [한계] 읽기 전용 조회 도구이며 원격 fetch나 문서 자동 덮어쓰기는 수행하지 않는다.
"""Command-line interface for componentized workspace metrics."""

from __future__ import annotations

import argparse
import datetime
import json
import math
import pathlib
import re
import sys
from collections.abc import Sequence

from metrics import __version__
from metrics.collectors.central_docs_collector import collect_central_docs_pillar
from metrics.collectors.ebpf_collector import collect_ebpf_pillar
from metrics.collectors.git_collector import (
    DEFAULT_GIT_TIMEOUT,
    collect_git_pillar,
    discover_repos,
)
from metrics.collectors.hooks_collector import collect_hooks_pillar
from metrics.matrix import classify_workspace, verify_monotonicity
from metrics.models import CentralDocsMetrics, WorkspaceSnapshot
from metrics.renderer import render_json, render_markdown

SCHEMA_VERSION = "1.0.0"
_TZ_COMPACT_RE = re.compile(r"([+-]\d{2})(\d{2})$")


def parse_as_of(value: str | None) -> datetime.datetime | None:
    """Parse an optional ISO-8601 timestamp into a timezone-aware datetime (UTC if naive)."""
    if not value:
        return None
    normalized = value.strip()
    if normalized.endswith(("Z", "z")):
        normalized = normalized[:-1] + "+00:00"
    elif _TZ_COMPACT_RE.search(normalized):
        normalized = _TZ_COMPACT_RE.sub(r"\1:\2", normalized)
    parsed = datetime.datetime.fromisoformat(normalized)
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=datetime.timezone.utc)
    return parsed


def build_snapshot(
    workspace_dir: pathlib.Path,
    sibling_dirs: Sequence[tuple[str, pathlib.Path]],
    hooks_logs_dir: pathlib.Path,
    ebpf_snapshot: pathlib.Path | None = None,
    as_of: datetime.datetime | None = None,
    short_days: int = 7,
    long_days: int = 30,
    central_docs_dir: pathlib.Path | None = None,
    timeout: float = DEFAULT_GIT_TIMEOUT,
) -> WorkspaceSnapshot:
    """Orchestrate all collectors and the 3x3 matrix classifier into one immutable snapshot."""
    if not verify_monotonicity():
        raise RuntimeError("3x3 matrix monotonicity invariant violated")

    now = as_of or datetime.datetime.now(datetime.timezone.utc)
    specs = discover_repos(workspace_dir=workspace_dir, sibling_dirs=sibling_dirs)
    repo_metrics, co_change_pairs = collect_git_pillar(
        specs,
        as_of=now,
        short_days=short_days,
        long_days=long_days,
        timeout=timeout,
    )
    assignments = classify_workspace(repo_metrics)
    hook_metrics = collect_hooks_pillar(hooks_logs_dir, as_of=as_of)
    ebpf_metrics = collect_ebpf_pillar(ebpf_snapshot)
    central_docs: CentralDocsMetrics | None = (
        collect_central_docs_pillar(central_docs_dir) if central_docs_dir is not None else None
    )

    return WorkspaceSnapshot(
        schema_version=SCHEMA_VERSION,
        generated_at=now.strftime("%Y-%m-%d %H:%M %z"),
        short_window_days=short_days,
        long_window_days=long_days,
        repo_metrics=repo_metrics,
        assignments=assignments,
        co_change_pairs=co_change_pairs,
        hook_metrics=hook_metrics,
        ebpf_metrics=ebpf_metrics,
        central_docs=central_docs,
    )


def _add_source_arguments(parser: argparse.ArgumentParser) -> None:
    parser.add_argument(
        "--workspace",
        type=pathlib.Path,
        default=pathlib.Path.home() / "githubs",
        help="Path to ~/githubs workspace root (default: ~/githubs)",
    )
    parser.add_argument(
        "--hooks-dir",
        type=pathlib.Path,
        default=pathlib.Path.home() / ".claude" / "hooks-logs",
        help="Path to Claude hooks-logs directory (default: ~/.claude/hooks-logs)",
    )
    parser.add_argument(
        "--ebpf-snapshot",
        type=pathlib.Path,
        default=None,
        help="Optional path to krayctl JSON summary snapshot (omit if not connected)",
    )
    parser.add_argument(
        "--central-docs",
        type=pathlib.Path,
        default=None,
        help="Path to ~/central-docs dir or MANIFEST.json (default: <workspace>/../central-docs)",
    )
    parser.add_argument(
        "--no-central-docs",
        action="store_true",
        help="Skip reading ~/central-docs/MANIFEST.json",
    )
    parser.add_argument(
        "--no-siblings",
        action="store_true",
        help="Do not include sibling repos (~/central-docs, ~/github-gardenning)",
    )


def _add_output_arguments(parser: argparse.ArgumentParser) -> None:
    parser.add_argument(
        "--format",
        choices=("markdown", "json"),
        default="markdown",
        help="Output format (default: markdown)",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Shorthand for --format json (pure JSON on stdout)",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=DEFAULT_GIT_TIMEOUT,
        help=f"Per-command git timeout in seconds (default: {DEFAULT_GIT_TIMEOUT:g})",
    )
    parser.add_argument(
        "--short-days",
        type=int,
        default=7,
        help="Short frequency window in days (default: 7)",
    )
    parser.add_argument(
        "--long-days",
        type=int,
        default=30,
        help="Long quality/coupling window in days (default: 30)",
    )
    parser.add_argument(
        "--as-of",
        type=str,
        default=None,
        help="Fixed ISO-8601 timestamp for reproducible snapshots",
    )


def build_parser() -> argparse.ArgumentParser:
    """Construct POSIX/GNU-compliant CLI argument parser."""
    epilog = (
        "Examples:\n"
        "  python3 -m metrics --format markdown\n"
        "  python3 -m metrics --json --as-of 2026-12-11T15:30:00+09:00\n"
    )
    parser = argparse.ArgumentParser(
        prog="python3 -m metrics",
        description="Compute 3x3 operating matrix and 3-pillar agentic engineering metrics.",
        epilog=epilog,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    _add_source_arguments(parser)
    _add_output_arguments(parser)
    return parser


def _validate_args(args: argparse.Namespace) -> tuple[datetime.datetime | None, str | None]:
    if args.short_days <= 0 or args.long_days <= 0:
        return None, "--short-days and --long-days must be positive integers"
    if args.short_days > args.long_days:
        return None, "--short-days cannot exceed --long-days"
    if not math.isfinite(args.timeout) or args.timeout <= 0:
        return None, "--timeout must be a finite positive number"
    try:
        return parse_as_of(args.as_of), None
    except ValueError as exc:
        return None, f"invalid --as-of timestamp: {exc}"


def _resolve_workspace_paths(
    args: argparse.Namespace,
) -> tuple[list[tuple[str, pathlib.Path]], pathlib.Path | None]:
    home = args.workspace.resolve().parent
    siblings: list[tuple[str, pathlib.Path]] = []
    if not args.no_siblings:
        siblings = [
            ("central-docs", home / "central-docs"),
            ("github-gardenning", home / "github-gardenning"),
        ]
    central_docs_dir: pathlib.Path | None = None
    if not args.no_central_docs:
        central_docs_dir = (
            args.central_docs if args.central_docs is not None else (home / "central-docs")
        )
    return siblings, central_docs_dir


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point returning POSIX exit codes (0=ok, 1=runtime error, 2=usage error)."""
    args = build_parser().parse_args(argv)
    as_of, err = _validate_args(args)
    if err is not None:
        print(f"error: {err}", file=sys.stderr)
        return 2
    siblings, central_docs_dir = _resolve_workspace_paths(args)
    try:
        snapshot = build_snapshot(
            workspace_dir=args.workspace,
            sibling_dirs=siblings,
            hooks_logs_dir=args.hooks_dir,
            ebpf_snapshot=args.ebpf_snapshot,
            as_of=as_of,
            short_days=args.short_days,
            long_days=args.long_days,
            central_docs_dir=central_docs_dir,
            timeout=args.timeout,
        )
    except (
        OSError,
        TimeoutError,
        ValueError,
        TypeError,
        RuntimeError,
        KeyError,
        json.JSONDecodeError,
    ) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    use_json = args.json or args.format == "json"
    output = render_json(snapshot) if use_json else render_markdown(snapshot)
    sys.stdout.write(output)
    return 0
