# ---
# title: garden-verifier
# description: 프로필 미러·배지·AUTO 2회 멱등 동기화·TZ 검증·테스트·린트 통합 검증 엔진
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-11'
# updated_date: '2026-12-12'
# ---
# [왜] 동기화·멱등성·크로스 타임존 게이트·테스트·린트·CLI 감사를 개별 실행하면 누락·회귀가 숨는다.
# [동작] 입력: VerifyOptions → 처리: ① sync 1차 ② sync 2차(0변경) ③ 로컬/UTC check ④ unittest →
#   ⑤ ruff·source-header --strict·cli-audit --strict·actionlint → 출력: VerifyReport(exit 0/1).
# [확인] tests/test_regression.py·test_cli_contract.py 및 `garden verify --with-linters`로 확인.
# [한계] ~/githubs 및 ~/central-docs는 읽기 전용으로만 조회하며 git commit·push는 실행하지 않는다.
"""Multi-stage idempotent sync, cross-TZ invariance, test, and linter verification engine."""

from __future__ import annotations

import json
import os
import pathlib
import subprocess
import sys
from collections.abc import Sequence
from dataclasses import asdict, dataclass

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
DEFAULT_VERIFY_TIMEOUT = 300.0


@dataclass(frozen=True)
class VerifyStage:
    """Outcome of a single verification stage."""

    stage: str
    status: str  # "PASS" | "FAIL" | "SKIP"
    exit_code: int
    detail: str
    stdout: str = ""
    stderr: str = ""


@dataclass(frozen=True)
class VerifyReport:
    """Aggregated outcome across all verification stages."""

    verdict: str  # "PASS" | "FAIL"
    exit_code: int
    stages: tuple[VerifyStage, ...]

    def to_dict(self) -> dict[str, object]:
        """Serialize VerifyReport with stage summary counts and verdict."""
        return {
            "schema_version": "1.0.0",
            "tool": "garden",
            "command": "verify",
            "verdict": self.verdict,
            "exit_code": self.exit_code,
            "summary": {
                "passed": sum(1 for s in self.stages if s.status == "PASS"),
                "failed": sum(1 for s in self.stages if s.status == "FAIL"),
                "skipped": sum(1 for s in self.stages if s.status == "SKIP"),
            },
            "stages": [format_verify_stage_summary(s) for s in self.stages],
        }


@dataclass(frozen=True)
class VerifyOptions:
    """Configuration for running the multi-stage verification pipeline."""

    garden_dir: pathlib.Path = REPO_ROOT
    workspace_dir: pathlib.Path = pathlib.Path.home() / "githubs"
    central_docs_dir: pathlib.Path | None = None
    hooks_logs_dir: pathlib.Path = pathlib.Path.home() / ".claude" / "hooks-logs"
    as_of: str | None = None
    from_snapshot: pathlib.Path | None = None
    write_snapshot: pathlib.Path | None = None
    local_only: bool = False
    dry_run: bool = False
    check_only: bool = False
    strict_upstream: bool = True
    skip_tests: bool = False
    with_linters: bool = False
    timeout: float = DEFAULT_VERIFY_TIMEOUT
    short_days: int = 7
    long_days: int = 30


def _run_subprocess(
    cmd: Sequence[str],
    timeout: float,
    env_extra: dict[str, str] | None = None,
    cwd: pathlib.Path = REPO_ROOT,
) -> tuple[int, str, str]:
    """Run a child command non-interactively with explicit timeout and clean NO_COLOR env."""
    env = dict(os.environ)
    env["PYTHONPATH"] = str(REPO_ROOT)
    env["NO_COLOR"] = "1"
    for var in ("FORCE_COLOR", "CLICOLOR_FORCE", "PYTHON_COLORS", "PY_COLORS"):
        env.pop(var, None)
    if env_extra:
        env.update(env_extra)
    try:
        proc = subprocess.run(
            cmd,
            cwd=str(cwd),
            stdin=subprocess.DEVNULL,
            text=True,
            capture_output=True,
            timeout=timeout,
            check=False,
            env=env,
        )
        return proc.returncode, proc.stdout, proc.stderr
    except subprocess.TimeoutExpired:
        return 124, "", f"timed out after {timeout:g}s: {' '.join(cmd)}\n"
    except OSError as exc:
        return 1, "", f"failed to execute {cmd[0]}: {exc}\n"


def _common_flags(opts: VerifyOptions) -> list[str]:
    flags = [
        "--garden-dir", str(opts.garden_dir),
        "--workspace", str(opts.workspace_dir),
        "--hooks-dir", str(opts.hooks_logs_dir),
        "--short-days", str(opts.short_days),
        "--long-days", str(opts.long_days),
    ]
    if opts.central_docs_dir is not None:
        flags.extend(["--central-docs", str(opts.central_docs_dir)])
    if opts.as_of:
        flags.extend(["--as-of", opts.as_of])
    if opts.local_only:
        flags.append("--local-only")
    if opts.from_snapshot is not None:
        flags.extend(["--from-snapshot", str(opts.from_snapshot)])
    return flags


def _emit_out(stream_text: bool, text: str) -> None:
    if stream_text:
        sys.stdout.write(text)


def _emit_err(stream_text: bool, text: str) -> None:
    if stream_text and text:
        sys.stderr.write(text)


def _run_sync_pass2(
    py: str,
    common: list[str],
    opts: VerifyOptions,
    stages: list[VerifyStage],
    stream_text: bool,
) -> VerifyReport | None:
    if opts.dry_run:
        _emit_out(stream_text, "[2/5 idempotency pass-2] skipped (--dry-run)\n")
        stages.append(VerifyStage("sync.idempotency", "SKIP", 0, "skipped (--dry-run)"))
        return None
    rc2, out2, err2 = _run_subprocess([py, "-m", "garden", "sync", *common], timeout=opts.timeout)
    _emit_out(stream_text, f"[2/5 idempotency pass-2] exit={rc2}\n{out2}")
    if rc2 != 0:
        _emit_err(stream_text, err2)
        detail = err2.strip() or out2.strip()
        stages.append(VerifyStage("sync.idempotency", "FAIL", rc2, detail, out2, err2))
        return VerifyReport("FAIL", 1, tuple(stages))
    if "0 files changed" not in out2:
        msg = "idempotency violated — 2nd sync still modified files"
        _emit_err(stream_text, f"error: {msg}\n")
        stages.append(VerifyStage("sync.idempotency", "FAIL", 1, msg, out2, err2))
        return VerifyReport("FAIL", 1, tuple(stages))
    stages.append(
        VerifyStage("sync.idempotency", "PASS", 0, "0 files changed on 2nd pass", out2, err2)
    )
    return None


def _stage_sync(
    py: str,
    common: list[str],
    opts: VerifyOptions,
    stages: list[VerifyStage],
    stream_text: bool,
) -> VerifyReport | None:
    if opts.check_only:
        _emit_out(stream_text, "[1-2/5 sync] skipped (--check-only)\n")
        stages.append(VerifyStage("sync.pass1", "SKIP", 0, "skipped (--check-only)"))
        stages.append(VerifyStage("sync.idempotency", "SKIP", 0, "skipped (--check-only)"))
        return None

    sync_cmd = [py, "-m", "garden", "sync", *common]
    if opts.dry_run:
        sync_cmd.append("--dry-run")
    if opts.write_snapshot is not None:
        sync_cmd.extend(["--write-snapshot", str(opts.write_snapshot)])

    rc1, out1, err1 = _run_subprocess(sync_cmd, timeout=opts.timeout)
    _emit_out(stream_text, f"[1/5 sync pass-1] exit={rc1}\n{out1}")
    if rc1 != 0:
        _emit_err(stream_text, err1)
        detail = err1.strip() or out1.strip()
        stages.append(VerifyStage("sync.pass1", "FAIL", rc1, detail, out1, err1))
        return VerifyReport("FAIL", rc1 if rc1 in (1, 2) else 1, tuple(stages))
    pass1_summary = out1.strip().splitlines()[-1] if out1.strip() else "ok"
    stages.append(VerifyStage("sync.pass1", "PASS", 0, pass1_summary, out1, err1))
    return _run_sync_pass2(py, common, opts, stages, stream_text)


def _stage_cross_tz(
    py: str,
    common: list[str],
    opts: VerifyOptions,
    stages: list[VerifyStage],
    stream_text: bool,
) -> VerifyReport | None:
    if opts.dry_run:
        _emit_out(stream_text, "[3/5 check] skipped (--dry-run)\n")
        stages.append(VerifyStage("check.cross_tz", "SKIP", 0, "skipped (--dry-run)"))
        return None

    check_cmd = [py, "-m", "garden", "check", *common]
    if opts.strict_upstream:
        check_cmd.append("--strict-upstream")

    rc_loc, out_loc, err_loc = _run_subprocess(check_cmd, timeout=opts.timeout)
    rc_utc, out_utc, err_utc = _run_subprocess(
        check_cmd, timeout=opts.timeout, env_extra={"TZ": "UTC"}
    )
    _emit_out(
        stream_text,
        f"[3/5 check (local vs TZ=UTC)] local_exit={rc_loc} utc_exit={rc_utc}\n{out_loc}",
    )
    if out_loc != out_utc:
        _emit_err(
            stream_text,
            "--- TZ=UTC stdout differed (mid-run upstream commit or TZ drift) ---\n",
        )
        _emit_err(stream_text, out_utc)
    if rc_loc != 0 or rc_utc != 0:
        _emit_err(stream_text, err_loc)
        _emit_err(stream_text, err_utc)
        raw_msg = (err_loc or err_utc or out_loc or out_utc).strip()
        detail = raw_msg.splitlines()[-1] if raw_msg else "check failed"
        err_out = err_loc or err_utc
        stages.append(VerifyStage("check.cross_tz", "FAIL", 1, detail, out_loc, err_out))
        return VerifyReport("FAIL", 1, tuple(stages))
    if out_loc != out_utc:
        msg = "TZ-invariance violated — local check output differs from TZ=UTC"
        _emit_err(stream_text, f"error: {msg}\n")
        stages.append(VerifyStage("check.cross_tz", "FAIL", 1, msg, out_loc, out_utc))
        return VerifyReport("FAIL", 1, tuple(stages))
    _emit_out(
        stream_text,
        "     TZ-invariance verified: local stdout == TZ=UTC stdout (byte-exact)\n",
    )
    detail_ok = "local stdout == TZ=UTC stdout (byte-exact)"
    stages.append(VerifyStage("check.cross_tz", "PASS", 0, detail_ok, out_loc, ""))
    return None


def _stage_unittest(
    py: str,
    opts: VerifyOptions,
    stages: list[VerifyStage],
    stream_text: bool,
) -> VerifyReport | None:
    if opts.skip_tests:
        _emit_out(stream_text, "[4/5 unittest] skipped (--skip-tests)\n")
        stages.append(VerifyStage("tests.unittest", "SKIP", 0, "skipped (--skip-tests)"))
        return None
    rc_t, out_t, err_t = _run_subprocess(
        [py, "-m", "unittest", "discover", "-s", str(REPO_ROOT / "tests"), "-v"],
        timeout=opts.timeout,
    )
    summary_line = err_t.strip().splitlines()[-1] if err_t.strip() else ""
    _emit_out(stream_text, f"[4/5 unittest] exit={rc_t} ({summary_line})\n")
    if rc_t != 0:
        _emit_err(stream_text, out_t)
        _emit_err(stream_text, err_t)
        detail = summary_line or "unittest failed"
        stages.append(VerifyStage("tests.unittest", "FAIL", rc_t, detail, out_t, err_t))
        return VerifyReport("FAIL", 1, tuple(stages))
    stages.append(VerifyStage("tests.unittest", "PASS", 0, summary_line or "OK", out_t, err_t))
    return None


def _build_linter_specs(opts: VerifyOptions) -> list[tuple[str, pathlib.Path, list[str], bool]]:
    targets: list[str] = []
    root_cli = REPO_ROOT / "garden-cli.py"
    if root_cli.is_file():
        targets.append(str(root_cli))
    for name in ("metrics", "garden", "stack", "scripts", "tests"):
        if (REPO_ROOT / name).is_dir():
            targets.append(str(REPO_ROOT / name))

    bin_dir = opts.workspace_dir / "bin"
    specs: list[tuple[str, pathlib.Path, list[str], bool]] = [
        ("ruff", bin_dir / "ruff", ["check", *targets], True),
        ("source-header", bin_dir / "source-header", ["lint", "--strict", *targets], True),
    ]
    cli_candidates = (
        REPO_ROOT / "garden-cli.py",
        REPO_ROOT / "scripts" / "garden-sync.py",
        REPO_ROOT / "scripts" / "garden-reconcile.py",
    )
    cli_targets = [str(p) for p in cli_candidates if p.is_file()]
    if cli_targets:
        specs.append(("cli-audit", bin_dir / "cli-audit", ["--strict", *cli_targets], False))
    specs.append(("vulture", bin_dir / "vulture", ["--min-confidence", "80", *targets], False))
    specs.append(("gitleaks", bin_dir / "gitleaks", ["dir", str(REPO_ROOT), "--no-banner"], False))
    workflows_dir = REPO_ROOT / ".github" / "workflows"
    workflow_files = (
        sorted(str(p) for p in workflows_dir.glob("*.yml"))
        + sorted(str(p) for p in workflows_dir.glob("*.yaml"))
        if workflows_dir.is_dir()
        else []
    )
    if workflow_files:
        specs.append(("actionlint", bin_dir / "actionlint", workflow_files, False))
        specs.append(("zizmor", bin_dir / "zizmor", [str(workflows_dir)], False))
    return specs


def _stage_linters(
    opts: VerifyOptions,
    stages: list[VerifyStage],
    stream_text: bool,
) -> VerifyReport | None:
    if not opts.with_linters:
        _emit_out(
            stream_text,
            "[5/5 linters] skipped (pass --with-linters to run ruff, source-header, cli-audit)\n",
        )
        stages.append(VerifyStage("lint.all", "SKIP", 0, "skipped (pass --with-linters)"))
        return None
    for label, exe, extra_args, required in _build_linter_specs(opts):
        if not exe.exists():
            if required:
                msg = f"linter not found at {exe}"
                _emit_err(stream_text, f"error: {msg}\n")
                stages.append(VerifyStage(f"lint.{label}", "FAIL", 1, msg))
                return VerifyReport("FAIL", 1, tuple(stages))
            _emit_out(stream_text, f"[5/5 lint:{label}] skipped ({exe} not found)\n")
            stages.append(VerifyStage(f"lint.{label}", "SKIP", 0, f"{exe} not found"))
            continue
        rc_l, out_l, err_l = _run_subprocess([str(exe), *extra_args], timeout=opts.timeout)
        _emit_out(stream_text, f"[5/5 lint:{label}] exit={rc_l}\n")
        if rc_l != 0:
            _emit_err(stream_text, out_l)
            _emit_err(stream_text, err_l)
            detail = (err_l or out_l).strip()[:240]
            stages.append(VerifyStage(f"lint.{label}", "FAIL", rc_l, detail, out_l, err_l))
            return VerifyReport("FAIL", 1, tuple(stages))
        stages.append(VerifyStage(f"lint.{label}", "PASS", 0, "0 errors", out_l, err_l))
    return None


def run_verify(opts: VerifyOptions, stream_text: bool = True) -> VerifyReport:
    """Execute the 5-stage deterministic verification pipeline and return structured results."""
    common = _common_flags(opts)
    py = sys.executable
    stages: list[VerifyStage] = []

    for failed in (
        _stage_sync(py, common, opts, stages, stream_text),
        _stage_cross_tz(py, common, opts, stages, stream_text),
        _stage_unittest(py, opts, stages, stream_text),
        _stage_linters(opts, stages, stream_text),
    ):
        if failed is not None:
            return failed

    _emit_out(stream_text, "ALL STAGES PASSED (exit 0)\n")
    return VerifyReport("PASS", 0, tuple(stages))


def render_verify_json(report: VerifyReport) -> str:
    """Render VerifyReport as canonical key-sorted JSON."""
    return json.dumps(report.to_dict(), ensure_ascii=False, indent=2, sort_keys=True) + "\n"


def format_verify_stage_summary(stage: VerifyStage) -> dict[str, object]:
    """Serialize a single VerifyStage without bulky raw logs."""
    data = asdict(stage)
    data.pop("stdout", None)
    data.pop("stderr", None)
    return data
