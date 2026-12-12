#!/usr/bin/env python3
# ---
# title: garden-sync-script
# description: github-gardenning 5단계 멱등 동기화·검증·테스트 호환 래퍼(garden verify 위임)
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-11'
# updated_date: '2026-12-12'
# ---
# [왜] 기존 `scripts/garden-sync.py` 하위 호환을 유지하면서 내부 로직을 `garden.verifier`로
#   통합한다.
# [동작] 입력: CLI 옵션(--check-only·--dry-run·--with-linters·--json·--timeout) →
#   처리: garden.verifier.run_verify() 위임 실행 → 출력: 요약 또는 JSON(exit 0/1/2/130).
# [확인] `cli-audit scripts/garden-sync.py --strict`, tests/test_cli_contract.py로 확인.
# [한계] ~/githubs 및 ~/central-docs는 읽기 전용 조회이며 git commit·push는 미수행.
"""Backwards-compatible executable wrapper delegating to `garden.verifier` (`garden verify`)."""

from __future__ import annotations

import argparse
import math
import pathlib
import sys
from collections.abc import Sequence

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from garden import __version__  # noqa: E402
from garden.cli import format_actionable_error  # noqa: E402
from garden.verifier import (  # noqa: E402
    DEFAULT_VERIFY_TIMEOUT,
    VerifyOptions,
    render_verify_json,
    run_verify,
)


def _add_sync_arguments(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument(
        "--garden-dir", type=pathlib.Path, default=REPO_ROOT, help="github-gardenning root"
    )
    parser.add_argument(
        "--workspace",
        type=pathlib.Path,
        default=pathlib.Path.home() / "githubs",
        help="~/githubs root",
    )
    parser.add_argument(
        "--central-docs", type=pathlib.Path, default=None, help="~/central-docs or MANIFEST.json"
    )
    parser.add_argument(
        "--hooks-dir",
        type=pathlib.Path,
        default=pathlib.Path.home() / ".claude" / "hooks-logs",
        help="~/.claude/hooks-logs dir",
    )
    parser.add_argument("--as-of", type=str, default=None, help="Optional fixed ISO-8601 time")
    parser.add_argument(
        "--from-snapshot", type=pathlib.Path, default=None, help="Replay saved GardenBundle JSON"
    )
    parser.add_argument(
        "--write-snapshot", type=pathlib.Path, default=None, help="Save post-sync GardenBundle"
    )
    parser.add_argument("--local-only", action="store_true", help="Skip ~/githubs & central-docs")
    parser.add_argument("--dry-run", action="store_true", help="Preview sync without file writes")
    parser.add_argument(
        "--check-only", action="store_true", help="Skip sync; run check + tests + linters only"
    )
    parser.add_argument(
        "--no-strict-upstream",
        action="store_true",
        help="Downgrade upstream warnings from FAIL to WARN",
    )
    parser.add_argument("--skip-tests", action="store_true", help="Skip unittest discovery")
    parser.add_argument(
        "--with-linters",
        action="store_true",
        help="Also run ruff, source-header lint --strict, and cli-audit --strict",
    )
    parser.add_argument("--json", action="store_true", help="Emit canonical JSON stage report")
    parser.add_argument(
        "--timeout",
        type=float,
        default=DEFAULT_VERIFY_TIMEOUT,
        help=f"Per-stage timeout in seconds (default: {DEFAULT_VERIFY_TIMEOUT:g})",
    )


def build_parser() -> argparse.ArgumentParser:
    """Build POSIX/GNU & Agent-Ergonomic CLI parser for scripts/garden-sync.py."""
    epilog = (
        "Examples:\n"
        "  scripts/garden-sync.py --with-linters\n"
        "  scripts/garden-sync.py --check-only --json\n"
        "\nEquivalent unified CLI: `garden verify`\n"
    )
    parser = argparse.ArgumentParser(
        prog="scripts/garden-sync.py",
        description="Idempotent sync, cross-TZ strict check, tests, and lint gate.",
        epilog=epilog,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    _add_sync_arguments(parser)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Delegate to garden.verifier.run_verify and return POSIX exit code."""
    parser = build_parser()
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        code = exc.code
        return code if isinstance(code, int) else (0 if code is None else 1)

    if not math.isfinite(args.timeout) or args.timeout <= 0:
        sys.stderr.write(
            format_actionable_error(
                f"--timeout must be a finite positive number (got {args.timeout!r})",
                fix="Pass a positive timeout in seconds such as `--timeout 180`.",
            )
        )
        return 2

    try:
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
        )
        report = run_verify(opts, stream_text=not args.json)
        if args.json:
            sys.stdout.write(render_verify_json(report))
        return report.exit_code
    except KeyboardInterrupt:
        sys.stderr.write("error: interrupted by user (SIGINT)\n")
        return 130


if __name__ == "__main__":
    raise SystemExit(main())
