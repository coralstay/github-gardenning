# ---
# title: garden-reconcile-cli
# description: G2-c 로컬 리컨실러 POSIX/Agent-Ergonomic CLI 파서 및 실행 오케스트레이터
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] 리컨실러의 CLI 인자 파싱·검증·출력 포매팅을 worktree/PR 셸과 분리해 각 모듈을
#   200줄 이하의 단일 책임 단위로 유지한다.
# [동작] 입력: CLI argv → 처리: 인자 검증 후 shell 체크·core 전이·PR 액션을 조합하고
#   텍스트/JSON 출력 및 상태 저장 → 출력: POSIX 종료 코드(0/1/2/130).
# [확인] tests/test_reconcile.py·test_cli_contract.py 및 cli-audit --strict로 확인.
# [한계] 실제 git/gh/파일 부작용은 garden.reconcile.shell에 위임한다.
"""CLI parser and orchestration entrypoint for the G2-c local reconciler."""

from __future__ import annotations

import argparse
import datetime
import json
import math
import pathlib
import subprocess
import sys
from collections.abc import Sequence

from garden import __version__
from garden.cli import format_actionable_error
from garden.reconcile.core import (
    DEFAULT_BRANCH,
    DEFAULT_COOLDOWN_HOURS,
    TOOL_NAME,
    ReconcileDecision,
    decision_exit_code,
    evaluate_transition,
    merge_gate_audit_failures,
    validate_branch_name,
    with_pr_outcome,
)
from garden.reconcile.shell import (
    DEFAULT_STATE_FILE,
    REPO_ROOT,
    load_state,
    open_or_update_quiet_pr,
    render_launchd_plist,
    run_garden_check,
    run_local_gate_audit_checks,
    save_state,
)


def _add_reconcile_args(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument(
        "--garden-dir", type=pathlib.Path, default=REPO_ROOT, help="Path to github-gardenning"
    )
    parser.add_argument(
        "--workspace", type=pathlib.Path, default=pathlib.Path.home() / "githubs", help="~/githubs"
    )
    parser.add_argument(
        "--from-snapshot", type=pathlib.Path, default=None, help="Optional offline snapshot JSON"
    )
    parser.add_argument(
        "--local-only", action="store_true", help="Skip ~/githubs and ~/central-docs"
    )
    parser.add_argument(
        "--state-file", type=pathlib.Path, default=DEFAULT_STATE_FILE, help="State JSON path"
    )
    parser.add_argument(
        "--cooldown-hours", type=float, default=DEFAULT_COOLDOWN_HOURS, help="Dedup cooldown hours"
    )
    parser.add_argument(
        "--branch", type=str, default=DEFAULT_BRANCH, help=f"PR branch (default: {DEFAULT_BRANCH})"
    )
    parser.add_argument(
        "--open-pr", action="store_true", help="Open/update single quiet sync PR on syncable drift"
    )
    parser.add_argument(
        "--with-gate-audit", action="store_true", help="Also run garden gate-audit during check"
    )
    parser.add_argument(
        "--dry-run", action="store_true", help="Do not mutate state file, git worktrees, or PRs"
    )
    parser.add_argument(
        "--timeout", type=float, default=60.0, help="Subprocess timeout in seconds (default: 60)"
    )
    parser.add_argument("--json", action="store_true", help="Emit canonical JSON verdict")
    parser.add_argument(
        "--print-launchd-plist", action="store_true", help="Print macOS LaunchAgent plist and exit"
    )


def build_parser() -> argparse.ArgumentParser:
    """Build POSIX/Agent-Ergonomic CLI parser for garden-reconcile."""
    parser = argparse.ArgumentParser(
        prog=TOOL_NAME,
        description=(
            "G2-c local semi-GitOps reconciler: edge-triggered drift detection with "
            "silence-on-green and optional quiet single-PR sync via isolated git worktree."
        ),
        epilog=(
            "Examples:\n"
            f"  {TOOL_NAME} --dry-run --json            Preview transition without writes\n"
            f"  {TOOL_NAME} --open-pr                   Open/update quiet chore/garden-sync PR\n"
            f"  {TOOL_NAME} --print-launchd-plist       Print macOS LaunchAgent plist template\n"
            "\nExit codes: 0=clean/suppressed/pr-updated, 1=failure, 2=usage, 130=SIGINT\n"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    _add_reconcile_args(parser)
    return parser


def _validate_cli_args(args: argparse.Namespace) -> str | None:
    if not math.isfinite(args.timeout) or args.timeout <= 0:
        return format_actionable_error("--timeout must be positive", fix="Pass `--timeout 60`.")
    if not math.isfinite(args.cooldown_hours) or args.cooldown_hours < 0:
        return format_actionable_error(
            "--cooldown-hours must be >= 0", fix="Pass `--cooldown-hours 24`."
        )
    branch_err = validate_branch_name(args.branch)
    if branch_err is not None:
        return format_actionable_error(
            branch_err, fix="Use a non-default branch like `chore/garden-sync`."
        )
    return None


def _resolve_pr_action(
    args: argparse.Namespace,
    decision: ReconcileDecision,
    failed_checks: tuple[str, ...],
    syncable_only: bool,
) -> tuple[str, str]:
    if not (args.open_pr and failed_checks):
        return decision.pr_action, decision.detail
    if decision.suppressed:
        return "suppressed_cooldown", decision.detail
    if not syncable_only:
        joined = ", ".join(failed_checks)
        return (
            "skipped_non_syncable",
            f"{decision.detail}; auto-PR skipped because non-syncable checks failed ({joined})",
        )
    if args.dry_run:
        return "dry_run_pr", f"{decision.detail}; would open/update PR on branch `{args.branch}`"
    pr_action, pr_detail = open_or_update_quiet_pr(
        args.garden_dir,
        args.branch,
        args.timeout,
        workspace_dir=args.workspace,
        local_only=args.local_only,
        from_snapshot=args.from_snapshot,
    )
    return pr_action, f"{decision.detail}; {pr_detail}"


def _execute_reconcile(args: argparse.Namespace) -> int:
    check_out = run_garden_check(
        args.garden_dir, args.workspace, args.from_snapshot, args.local_only, args.timeout
    )
    if isinstance(check_out, str):
        sys.stderr.write(check_out)
        return 1
    failed_checks, fingerprint, syncable_only = check_out
    if args.with_gate_audit:
        ga_failures, ga_fp_parts = run_local_gate_audit_checks(
            args.garden_dir, args.workspace, args.from_snapshot, args.timeout
        )
        if ga_failures:
            failed_checks, fingerprint, syncable_only = merge_gate_audit_failures(
                failed_checks, fingerprint, ga_failures, ga_fp_parts
            )

    now_utc = datetime.datetime.now(datetime.timezone.utc)
    prev_state = load_state(args.state_file)
    decision = evaluate_transition(
        prev_state=prev_state,
        failed_checks=failed_checks,
        fingerprint=fingerprint,
        syncable_only=syncable_only,
        now_utc=now_utc,
        cooldown_hours=args.cooldown_hours,
    )
    pr_action, detail = _resolve_pr_action(args, decision, failed_checks, syncable_only)
    final_decision = with_pr_outcome(decision, pr_action, detail)

    if not args.dry_run:
        save_state(args.state_file, final_decision, now_utc, prev_state)
    if args.json:
        text = json.dumps(final_decision.to_dict(), ensure_ascii=False, indent=2, sort_keys=True)
        sys.stdout.write(text + "\n")
    else:
        sys.stdout.write(
            f"{TOOL_NAME} [{final_decision.status}] notify={final_decision.notify} "
            f"pr={final_decision.pr_action}: {final_decision.detail}\n"
        )
    return decision_exit_code(final_decision)


def main(argv: Sequence[str] | None = None) -> int:
    """Run G2-c quiet semi-GitOps reconciliation."""
    parser = build_parser()
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        code = exc.code
        return code if isinstance(code, int) else (0 if code is None else 1)

    arg_err = _validate_cli_args(args)
    if arg_err is not None:
        sys.stderr.write(arg_err)
        return 2

    if args.print_launchd_plist:
        sys.stdout.write(
            render_launchd_plist(
                repo_root=args.garden_dir.resolve(),
                open_pr=args.open_pr,
                with_gate_audit=args.with_gate_audit,
            )
        )
        return 0

    try:
        return _execute_reconcile(args)
    except KeyboardInterrupt:
        sys.stderr.write("error: interrupted by user (SIGINT)\n")
        return 130
    except (OSError, ValueError, json.JSONDecodeError, subprocess.TimeoutExpired) as exc:
        err = format_actionable_error(str(exc), fix="Verify git/gh/workspace state and retry.")
        sys.stderr.write(err)
        return 1
