# ---
# title: garden-cli
# description: github-gardenning 결정론적 POSIX/Agent-Ergonomic CLI 공개 파사드 및 디스패처
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-11'
# updated_date: '2026-12-12'
# ---
# [왜] 미러·배지·AUTO 갱신·린트·3대 지표·diff·5단계 검증·게이트 감사를 단일 CLI 진입점으로
#   통합하되, 서브커맨드 지연 import로 --help/--version 시작 지연을 최소화한다.
# [동작] 입력: 10종 서브커맨드 및 공통 플래그 → 처리: 인자 검증 후 해당 핸들러를 지연 import해
#   실행 → 출력: 사람용 표 또는 --json 순수 JSON(exit 0/1/2/130).
# [확인] tests/test_garden.py·test_cli_contract.py·test_doc_commands.py 통과로 확인.
# [한계] ~/githubs·~/central-docs·~/.claude/hooks-logs는 읽기 전용으로만 접근한다.
"""POSIX/GNU & Agent-Ergonomic CLI dispatcher and compatibility facade for github-gardenning."""

from __future__ import annotations

import argparse
import json
import math
import sys
from collections.abc import Callable, Sequence
from typing import TYPE_CHECKING

from garden.cli.io import (
    BUNDLE_SCHEMA_VERSION,
    TOOL_NAME,
    GardenBundle,
    atomic_write_bytes,
    atomic_write_text,
    format_actionable_error,
    load_or_build_bundle,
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

__all__ = [
    "BUNDLE_SCHEMA_VERSION",
    "TOOL_NAME",
    "GardenBundle",
    "_validate_args",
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


def _validate_numeric_args(args: argparse.Namespace) -> str | None:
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
    if args.command == "gate-audit" and args.days <= 0:
        return format_actionable_error(
            f"--days must be a positive integer (got {args.days!r})",
            fix="Pass a positive day window such as `--days 30`.",
        )
    return None


def _validate_as_of_arg(as_of_raw: str) -> str | None:
    from metrics.cli import parse_as_of

    try:
        parse_as_of(as_of_raw)
    except ValueError as exc:
        return format_actionable_error(
            f"invalid --as-of timestamp: {exc}",
            target=as_of_raw,
            fix="Use ISO-8601 with timezone, e.g. `--as-of 2026-12-11T15:30:00+09:00`.",
        )
    return None


def _validate_args(args: argparse.Namespace) -> str | None:
    """Validate cross-field numeric and ISO-8601 CLI arguments."""
    if args.command == "new":
        return None
    err = _validate_numeric_args(args)
    if err is not None:
        return err
    if args.as_of:
        return _validate_as_of_arg(args.as_of)
    return None


def _dispatch_command(args: argparse.Namespace) -> int:
    from garden.cli.cmd_core import (
        cmd_bundle_dispatch,
        cmd_diff,
        cmd_metrics,
        cmd_verify,
    )
    from garden.cli.cmd_tools import cmd_gate_audit, cmd_new, cmd_stack

    direct_handlers: dict[str, Callable[[argparse.Namespace], int]] = {
        "new": cmd_new,
        "stack": cmd_stack,
        "gate-audit": cmd_gate_audit,
        "verify": cmd_verify,
        "metrics": cmd_metrics,
        "diff": cmd_diff,
    }
    handler = direct_handlers.get(args.command)
    return handler(args) if handler is not None else cmd_bundle_dispatch(args)


def main(argv: Sequence[str] | None = None, prog: str = TOOL_NAME) -> int:
    """Run CLI and return POSIX exit codes (0=ok, 1=fail, 2=usage, 130=SIGINT)."""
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

    try:
        return _dispatch_command(args)
    except KeyboardInterrupt:
        sys.stderr.write("error: interrupted by user (SIGINT)\n")
        return 130
    except (
        OSError,
        TimeoutError,
        ValueError,
        TypeError,
        KeyError,
        json.JSONDecodeError,
    ) as exc:
        sys.stderr.write(
            format_actionable_error(
                str(exc),
                fix="Check input paths/JSON integrity or run with `--help` for valid options.",
            )
        )
        return 1
