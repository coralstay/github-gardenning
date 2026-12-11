#!/usr/bin/env python3
# ---
# title: garden-sync-script
# description: github-gardenning 프로필 미러·AUTO 마커 멱등 동기화·이중 실행 검증·크로스 타임존 check·테스트·린트를 한 번에 실행하는 통합 Python 스크립트
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-11'
# updated_date: '2026-12-11'
# ---
# [왜] 동기화(sync)·멱등성 재확인·크로스 타임존 게이트(check)·회귀 테스트·린트를 매번 여러 명령으로 수동 실행하면 단계가 누락되거나 비결정 드리프트가 숨는다.
# [동작] 입력: CLI 옵션(--check-only · --dry-run · --with-linters · --as-of · --local-only) → 처리: ① sync 1차 ② sync 2차(0 변경 검증) ③ check(로컬 TZ vs TZ=UTC 바이트 동일 검증) ④ unittest ⑤ 선택적 ruff·source-header lint 실행 → 출력: 단계별 PASS/FAIL 요약 및 POSIX 종료 코드(0/1/2).
# [확인] tests/test_regression.py 스크립트 서브프로세스 멱등성·종료 코드 회귀 테스트 및 실환경 --with-linters 실행으로 검증.
# [한계] ~/githubs 및 ~/central-docs는 읽기 전용으로만 조회하며, git commit·push는 자동으로 수행하지 않고 사람이 검토 후 docs(sync): 커밋으로 확정한다.
"""Idempotent one-command sync, check, cross-TZ verification, and regression test runner."""

from __future__ import annotations

import argparse
import os
import pathlib
import subprocess
import sys
from collections.abc import Sequence

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent


def _run(
    cmd: Sequence[str],
    env_extra: dict[str, str] | None = None,
    cwd: pathlib.Path = REPO_ROOT,
) -> subprocess.CompletedProcess[str]:
    env = dict(os.environ)
    env["PYTHONPATH"] = str(REPO_ROOT)
    if env_extra:
        env.update(env_extra)
    return subprocess.run(cmd, cwd=str(cwd), text=True, capture_output=True, check=False, env=env)


def _common_garden_flags(args: argparse.Namespace) -> list[str]:
    flags = [
        "--garden-dir",
        str(args.garden_dir),
        "--workspace",
        str(args.workspace),
        "--hooks-dir",
        str(args.hooks_dir),
    ]
    if args.central_docs is not None:
        flags.extend(["--central-docs", str(args.central_docs)])
    if args.as_of:
        flags.extend(["--as-of", args.as_of])
    if args.local_only:
        flags.append("--local-only")
    if args.from_snapshot is not None:
        flags.extend(["--from-snapshot", str(args.from_snapshot)])
    return flags


def build_parser() -> argparse.ArgumentParser:
    """Build POSIX/GNU CLI parser for the unified idempotent sync & verification script."""
    parser = argparse.ArgumentParser(
        prog="scripts/garden-sync.py",
        description="Idempotent sync, cross-TZ strict check, unit/regression tests, and lint gate.",
    )
    parser.add_argument("--garden-dir", type=pathlib.Path, default=REPO_ROOT, help="github-gardenning root")
    parser.add_argument("--workspace", type=pathlib.Path, default=pathlib.Path.home() / "githubs", help="~/githubs root")
    parser.add_argument("--central-docs", type=pathlib.Path, default=None, help="~/central-docs dir or MANIFEST.json")
    parser.add_argument(
        "--hooks-dir",
        type=pathlib.Path,
        default=pathlib.Path.home() / ".claude" / "hooks-logs",
        help="~/.claude/hooks-logs dir",
    )
    parser.add_argument("--as-of", type=str, default=None, help="Optional fixed ISO-8601 timestamp")
    parser.add_argument("--from-snapshot", type=pathlib.Path, default=None, help="Replay from saved GardenBundle JSON")
    parser.add_argument("--write-snapshot", type=pathlib.Path, default=None, help="Save post-sync GardenBundle JSON")
    parser.add_argument("--local-only", action="store_true", help="Run without reading ~/githubs or ~/central-docs")
    parser.add_argument("--dry-run", action="store_true", help="Preview sync without mutating files")
    parser.add_argument("--check-only", action="store_true", help="Skip sync; run strict check + tests + linters only")
    parser.add_argument("--no-strict-upstream", action="store_true", help="Downgrade upstream warnings from FAIL to WARN")
    parser.add_argument("--skip-tests", action="store_true", help="Skip unittest discovery")
    parser.add_argument("--with-linters", action="store_true", help="Also run ~/githubs/bin/ruff and source-header lint")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Run all deterministic sync & verification stages; return 0 only if every stage passes."""
    args = build_parser().parse_args(argv)
    common = _common_garden_flags(args)
    py = sys.executable

    # Stage 1 & 2: Sync + Idempotency Proof
    if not args.check_only:
        sync_cmd = [py, "-m", "garden", "sync", *common]
        if args.dry_run:
            sync_cmd.append("--dry-run")
        if args.write_snapshot is not None:
            sync_cmd.extend(["--write-snapshot", str(args.write_snapshot)])

        res1 = _run(sync_cmd)
        sys.stdout.write(f"[1/5 sync pass-1] exit={res1.returncode}\n{res1.stdout}")
        if res1.returncode != 0:
            sys.stderr.write(res1.stderr)
            return res1.returncode

        if not args.dry_run:
            sync_cmd2 = [py, "-m", "garden", "sync", *common]
            res2 = _run(sync_cmd2)
            sys.stdout.write(f"[2/5 idempotency pass-2] exit={res2.returncode}\n{res2.stdout}")
            if res2.returncode != 0:
                sys.stderr.write(res2.stderr)
                return res2.returncode
            if "0 files changed" not in res2.stdout:
                print("error: idempotency violated — 2nd sync still modified files!", file=sys.stderr)
                return 1
        else:
            sys.stdout.write("[2/5 idempotency pass-2] skipped (--dry-run)\n")
    else:
        sys.stdout.write("[1-2/5 sync] skipped (--check-only)\n")

    # Stage 3: Strict check under local TZ AND TZ=UTC (must be byte-identical)
    if not args.dry_run:
        check_cmd = [py, "-m", "garden", "check", *common]
        if not args.no_strict_upstream:
            check_cmd.append("--strict-upstream")

        chk_local = _run(check_cmd)
        chk_utc = _run(check_cmd, env_extra={"TZ": "UTC"})
        sys.stdout.write(
            f"[3/5 check (local vs TZ=UTC)] local_exit={chk_local.returncode} utc_exit={chk_utc.returncode}\n"
            f"{chk_local.stdout}"
        )
        if chk_local.stdout != chk_utc.stdout:
            sys.stderr.write("--- TZ=UTC stdout differed (mid-run upstream commit or TZ drift) ---\n")
            sys.stderr.write(chk_utc.stdout)
        if chk_local.returncode != 0 or chk_utc.returncode != 0:
            if chk_local.stderr:
                sys.stderr.write(chk_local.stderr)
            if chk_utc.stderr:
                sys.stderr.write(chk_utc.stderr)
            return 1
        if chk_local.stdout != chk_utc.stdout:
            print("error: TZ-invariance violated — local check output differs from TZ=UTC!", file=sys.stderr)
            return 1
        sys.stdout.write("     TZ-invariance verified: local stdout == TZ=UTC stdout (byte-exact)\n")
    else:
        sys.stdout.write("[3/5 check] skipped (--dry-run)\n")

    # Stage 4: Full unit + integration + regression tests
    if not args.skip_tests:
        test_res = _run([py, "-m", "unittest", "discover", "-s", str(REPO_ROOT / "tests"), "-v"])
        summary_line = test_res.stderr.strip().splitlines()[-1] if test_res.stderr.strip() else ""
        sys.stdout.write(f"[4/5 unittest] exit={test_res.returncode} ({summary_line})\n")
        if test_res.returncode != 0:
            sys.stderr.write(test_res.stdout)
            sys.stderr.write(test_res.stderr)
            return 1
    else:
        sys.stdout.write("[4/5 unittest] skipped (--skip-tests)\n")

    # Stage 5: Optional static linters (ruff + source-header)
    if args.with_linters:
        targets = [
            str(REPO_ROOT / name)
            for name in ("metrics", "garden", "scripts", "tests")
            if (REPO_ROOT / name).is_dir()
        ]
        bin_dir = args.workspace / "bin"
        ruff_bin = bin_dir / "ruff"
        sh_bin = bin_dir / "source-header"
        for label, exe, extra in (
            ("ruff", ruff_bin, ["check"]),
            ("source-header", sh_bin, ["lint"]),
        ):
            if not exe.exists():
                print(f"error: linter not found at {exe}", file=sys.stderr)
                return 1
            lres = _run([str(exe), *extra, *targets])
            sys.stdout.write(f"[5/5 lint:{label}] exit={lres.returncode}\n")
            if lres.returncode != 0:
                sys.stderr.write(lres.stdout)
                sys.stderr.write(lres.stderr)
                return 1
    else:
        sys.stdout.write("[5/5 linters] skipped (pass --with-linters to run ruff & source-header)\n")

    sys.stdout.write("ALL STAGES PASSED (exit 0)\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
