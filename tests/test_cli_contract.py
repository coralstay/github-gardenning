# ---
# title: test-cli-contract
# description: garden-cli.py 및 scripts/garden-sync.py의 POSIX·GNU·NO_COLOR·sysexits·Agent-Ergonomic(CLI-01..05, AE-01..08) 블랙박스 계약 테스트
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-11'
# updated_date: '2026-12-12'
# ---
# [왜] 단일 실행 CLI가 --help·--version·NO_COLOR·오류 종료 코드·--json 순수 출력·원자적 쓰기·심볼릭 링크 호출·타임아웃 계약을 영구적으로 지키는지 블랙박스 수준에서 검증해야 한다.
# [동작] 입력: 격리 임시 git 워크스페이스 픽스처 및 심볼릭 링크/환경변수 조합 → 처리: garden-cli.py·scripts/garden-sync.py 서브프로세스 실행 및 atomic_write 단위 검증 → 출력: unittest PASS/FAIL.
# [확인] python3 -m unittest discover -s tests -v 및 /usr/bin/python3(3.9.6) 양쪽 실행 통과로 확인.
# [한계] 실제 호스트 ~/githubs 쓰기 작업은 수행하지 않으며, ~/githubs/bin/cli-audit 라이브 검사는 바이너리 접근 가능 시에만 추가 실행한다.
"""Black-box POSIX, GNU, NO_COLOR, and Agent-Ergonomic CLI contract tests for garden."""

from __future__ import annotations

import hashlib
import json
import os
import pathlib
import re
import subprocess
import tempfile
import unittest
from unittest import mock

from garden.cli import atomic_write_bytes, atomic_write_text, should_use_color
from tests.test_regression import _build_full_fixture

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
GARDEN_CLI = REPO_ROOT / "garden-cli.py"
SYNC_SCRIPT = REPO_ROOT / "scripts" / "garden-sync.py"
RECONCILE_SCRIPT = REPO_ROOT / "scripts" / "garden-reconcile.py"
ANSI_RE = re.compile(r"\x1b\[[0-9:;<=>?]*[ -/]*[@-~]")
TRACEBACK_MARKER = "Traceback (most recent call last):"


def _run_cli(
    executable: pathlib.Path | str,
    args: list[str],
    *,
    env_override: dict[str, str | None] | None = None,
    cwd: pathlib.Path | None = None,
) -> subprocess.CompletedProcess[str]:
    env = dict(os.environ)
    env.pop("PYTHONPATH", None)
    if env_override:
        for key, val in env_override.items():
            if val is None:
                env.pop(key, None)
            else:
                env[key] = val
    return subprocess.run(
        [str(executable), *args],
        cwd=str(cwd or REPO_ROOT),
        stdin=subprocess.DEVNULL,
        text=True,
        capture_output=True,
        check=False,
        env=env,
    )


def _snapshot_tree_hashes(root: pathlib.Path) -> dict[str, str]:
    result: dict[str, str] = {}
    for path in sorted(root.rglob("*")):
        if ".git" in path.parts or not path.is_file() or path.is_symlink():
            continue
        result[path.relative_to(root).as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
    return result


class TestGardenCliContract(unittest.TestCase):
    """Strict black-box tests verifying CLI-01..05 and AE-01..08 contracts."""

    def test_cli01_cli02_cli05_executable_help_version_and_symlink_invocation(self) -> None:
        for exe in (GARDEN_CLI, SYNC_SCRIPT, RECONCILE_SCRIPT):
            self.assertTrue(exe.is_file(), f"missing executable: {exe}")
            self.assertTrue(os.access(exe, os.X_OK), f"not executable (+x): {exe}")

            res_help = _run_cli(exe, ["--help"], env_override={"NO_COLOR": "1"})
            self.assertEqual(res_help.returncode, 0, msg=res_help.stderr)
            self.assertTrue(res_help.stdout.strip())
            self.assertEqual(res_help.stderr, "")
            self.assertIn("Examples:", res_help.stdout)
            self.assertNotIn(TRACEBACK_MARKER, res_help.stdout + res_help.stderr)
            self.assertFalse(ANSI_RE.search(res_help.stdout + res_help.stderr))

            res_ver = _run_cli(exe, ["--version"], env_override={"NO_COLOR": "1"})
            self.assertEqual(res_ver.returncode, 0, msg=res_ver.stderr)
            self.assertTrue(res_ver.stdout.strip())
            self.assertNotIn(TRACEBACK_MARKER, res_ver.stdout + res_ver.stderr)

        # Every subcommand of garden-cli.py must provide self-describing --help with Examples
        for subcmd in ("sync", "check", "report", "metrics", "verify", "diff", "new", "build-site", "stack"):
            res = _run_cli(GARDEN_CLI, [subcmd, "--help"], env_override={"NO_COLOR": "1"})
            self.assertEqual(res.returncode, 0, msg=f"{subcmd} --help failed: {res.stderr}")
            self.assertIn("Examples:", res.stdout, msg=f"{subcmd} --help missing Examples")
            self.assertFalse(ANSI_RE.search(res.stdout + res.stderr))

        # Invoking via symlink from /tmp with empty PYTHONPATH must work seamlessly
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = pathlib.Path(tmp)
            link = tmp_path / "garden"
            link.symlink_to(GARDEN_CLI)
            res_link = _run_cli(link, ["--version"], cwd=tmp_path, env_override={"PYTHONPATH": None})
            self.assertEqual(res_link.returncode, 0, msg=res_link.stderr)
            self.assertIn("garden ", res_link.stdout)

    def test_cli04_ae04_invalid_flags_timeouts_and_actionable_errors_without_traceback(self) -> None:
        invalid_cases = [
            (GARDEN_CLI, ["--__cli_audit_invalid_flag__"], 2),
            (SYNC_SCRIPT, ["--__cli_audit_invalid_flag__"], 2),
            (GARDEN_CLI, ["check", "--timeout", "0"], 2),
            (GARDEN_CLI, ["check", "--timeout", "-1.5"], 2),
            (GARDEN_CLI, ["check", "--timeout", "nan"], 2),
            (GARDEN_CLI, ["check", "--timeout", "inf"], 2),
            (GARDEN_CLI, ["metrics", "--short-days", "40", "--long-days", "30"], 2),
            (GARDEN_CLI, ["sync", "--as-of", "bad-timestamp"], 2),
            (SYNC_SCRIPT, ["--timeout", "0"], 2),
            (SYNC_SCRIPT, ["--timeout", "nan"], 2),
            (RECONCILE_SCRIPT, ["--__cli_audit_invalid_flag__"], 2),
            (RECONCILE_SCRIPT, ["--timeout", "0"], 2),
            (RECONCILE_SCRIPT, ["--cooldown-hours", "-1"], 2),
        ]
        for exe, args, expected_rc in invalid_cases:
            with self.subTest(exe=exe.name, args=args):
                res = _run_cli(exe, args, env_override={"NO_COLOR": "1"})
                self.assertEqual(res.returncode, expected_rc, msg=res.stdout + res.stderr)
                self.assertNotIn(TRACEBACK_MARKER, res.stdout + res.stderr)
                self.assertTrue(res.stderr.strip())
                self.assertFalse(ANSI_RE.search(res.stdout + res.stderr))

        # Actionable 3-part error format (error: + fix:) on validation & runtime failure
        res_bad_ts = _run_cli(GARDEN_CLI, ["check", "--as-of", "not-iso"], env_override={"NO_COLOR": "1"})
        self.assertEqual(res_bad_ts.returncode, 2)
        self.assertIn("error:", res_bad_ts.stderr)
        self.assertIn("fix:", res_bad_ts.stderr)

        with tempfile.TemporaryDirectory() as tmp:
            bad_snap = pathlib.Path(tmp) / "bad.json"
            bad_snap.write_text("[]", encoding="utf-8")
            res_bad_snap = _run_cli(
                GARDEN_CLI,
                ["check", "--from-snapshot", str(bad_snap)],
                env_override={"NO_COLOR": "1"},
            )
            self.assertEqual(res_bad_snap.returncode, 1)
            self.assertNotIn(TRACEBACK_MARKER, res_bad_snap.stderr)
            self.assertIn("error:", res_bad_snap.stderr)
            self.assertIn("fix:", res_bad_snap.stderr)

    def test_ae01_ae03_cli03_json_dry_run_and_all_five_subcommands(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            ws, cd, hooks, garden = _build_full_fixture(root)
            (ws / ".github-profile" / "README.md").write_text("# Updated Profile v3\n", encoding="utf-8")

            common = [
                "--garden-dir",
                str(garden),
                "--workspace",
                str(ws),
                "--central-docs",
                str(cd),
                "--hooks-dir",
                str(hooks),
            ]
            # Even with FORCE_COLOR=1, --json output MUST contain zero ANSI escapes
            force_color_env: dict[str, str | None] = {"FORCE_COLOR": "1", "NO_COLOR": None}

            # 1) sync --dry-run --json MUST NOT mutate a single byte on disk (AE-03)
            before_hashes = _snapshot_tree_hashes(garden)
            res_dry = _run_cli(GARDEN_CLI, ["sync", *common, "--dry-run", "--json"], env_override=force_color_env)
            self.assertEqual(res_dry.returncode, 0, msg=res_dry.stderr)
            self.assertFalse(ANSI_RE.search(res_dry.stdout + res_dry.stderr))
            dry_json = json.loads(res_dry.stdout)
            self.assertEqual(dry_json["tool"], "garden")
            self.assertEqual(dry_json["command"], "sync")
            self.assertEqual(dry_json["mode"], "dry-run")
            self.assertGreaterEqual(dry_json["changed_count"], 4)
            self.assertTrue(dry_json["profile_mirror_changed"])
            self.assertEqual(before_hashes, _snapshot_tree_hashes(garden))

            # 2) Real sync --json (pass 1) then idempotent pass 2 (changed_count == 0)
            res_s1 = _run_cli(GARDEN_CLI, ["sync", *common, "--json"], env_override=force_color_env)
            self.assertEqual(res_s1.returncode, 0, msg=res_s1.stderr)
            s1_json = json.loads(res_s1.stdout)
            self.assertEqual(s1_json["verdict"], "PASS")
            self.assertEqual(s1_json["mode"], "synced")
            self.assertGreaterEqual(s1_json["changed_count"], 4)

            res_s2 = _run_cli(GARDEN_CLI, ["sync", *common, "--json"], env_override=force_color_env)
            self.assertEqual(res_s2.returncode, 0, msg=res_s2.stderr)
            s2_json = json.loads(res_s2.stdout)
            self.assertEqual(s2_json["changed_count"], 0)
            self.assertFalse(s2_json["profile_mirror_changed"])

            # 3) check --strict-upstream --json
            res_chk = _run_cli(
                GARDEN_CLI,
                ["check", *common, "--strict-upstream", "--json"],
                env_override=force_color_env,
            )
            self.assertEqual(res_chk.returncode, 0, msg=res_chk.stdout + res_chk.stderr)
            self.assertFalse(ANSI_RE.search(res_chk.stdout + res_chk.stderr))
            chk_json = json.loads(res_chk.stdout)
            self.assertEqual(chk_json["tool"], "garden")
            self.assertEqual(chk_json["command"], "check")
            self.assertEqual(chk_json["verdict"], "PASS")
            self.assertEqual(chk_json["summary"]["passed"], 8)
            self.assertEqual(chk_json["summary"]["failed"], 0)

            # 3b) diff --base --target --json
            snap_file = root / "snap.json"
            res_snap = _run_cli(
                GARDEN_CLI,
                ["sync", *common, "--write-snapshot", str(snap_file), "--json"],
                env_override=force_color_env,
            )
            self.assertEqual(res_snap.returncode, 0, msg=res_snap.stderr)
            res_diff = _run_cli(
                GARDEN_CLI,
                ["diff", "--base", str(snap_file), "--target", str(snap_file), "--json", "--fail-on-regression"],
                env_override=force_color_env,
            )
            self.assertEqual(res_diff.returncode, 0, msg=res_diff.stderr)
            self.assertFalse(ANSI_RE.search(res_diff.stdout + res_diff.stderr))
            diff_json = json.loads(res_diff.stdout)
            self.assertEqual(diff_json["tool"], "garden")
            self.assertEqual(diff_json["command"], "diff")
            self.assertEqual(diff_json["verdict"], "UNCHANGED")

            # 4) report --json
            res_rep = _run_cli(GARDEN_CLI, ["report", *common, "--json"], env_override=force_color_env)
            self.assertEqual(res_rep.returncode, 0, msg=res_rep.stderr)
            rep_json = json.loads(res_rep.stdout)
            self.assertEqual(rep_json["tool"], "garden")
            self.assertIn("snapshot", rep_json)
            self.assertIn("catalog", rep_json)

            # 5) metrics --json
            res_met = _run_cli(GARDEN_CLI, ["metrics", *common, "--json"], env_override=force_color_env)
            self.assertEqual(res_met.returncode, 0, msg=res_met.stderr)
            met_json = json.loads(res_met.stdout)
            self.assertEqual(met_json["schema_version"], "1.0.0")
            self.assertIn("repo_metrics", met_json)
            self.assertIn("central_docs", met_json)

            # 6) verify --skip-tests --json (both via garden-cli.py and scripts/garden-sync.py)
            for exe, prefix in ((GARDEN_CLI, ["verify"]), (SYNC_SCRIPT, [])):
                res_ver = _run_cli(
                    exe,
                    [*prefix, *common, "--skip-tests", "--json"],
                    env_override=force_color_env,
                )
                self.assertEqual(res_ver.returncode, 0, msg=res_ver.stdout + res_ver.stderr)
                self.assertFalse(ANSI_RE.search(res_ver.stdout + res_ver.stderr))
                ver_json = json.loads(res_ver.stdout)
                self.assertEqual(ver_json["tool"], "garden")
                self.assertEqual(ver_json["command"], "verify")
                self.assertEqual(ver_json["verdict"], "PASS")
                self.assertEqual(ver_json["summary"]["failed"], 0)

    def test_ae07_atomic_write_preserves_target_on_failure_and_leaves_no_tmp_files(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            target = root / "README.md"
            atomic_write_text(target, "original\r\ncontent")
            self.assertEqual(target.read_bytes(), b"original\r\ncontent")
            self.assertEqual(list(root.iterdir()), [target])

            # Simulated failure during os.replace MUST preserve target and clean up temp file
            with (
                mock.patch("garden.cli.os.replace", side_effect=OSError("disk full")),
                self.assertRaises(OSError),
            ):
                atomic_write_bytes(target, b"corrupted partial write")

            self.assertEqual(target.read_bytes(), b"original\r\ncontent")
            self.assertEqual(list(root.iterdir()), [target])

    def test_should_use_color_respects_no_color_and_json_mode(self) -> None:
        with mock.patch.dict(os.environ, {"NO_COLOR": "1", "FORCE_COLOR": "1"}):
            self.assertFalse(should_use_color(json_mode=False))
            self.assertFalse(should_use_color(json_mode=True))
        with mock.patch.dict(os.environ, {"FORCE_COLOR": "1"}, clear=False):
            env_without_no_color = dict(os.environ)
            env_without_no_color.pop("NO_COLOR", None)
            env_without_no_color["FORCE_COLOR"] = "1"
            with mock.patch.dict(os.environ, env_without_no_color, clear=True):
                self.assertTrue(should_use_color(json_mode=False))
                self.assertFalse(should_use_color(json_mode=True))

    def test_live_cli_audit_strict_if_available(self) -> None:
        cli_audit = pathlib.Path.home() / "githubs" / "bin" / "cli-audit"
        try:
            available = cli_audit.is_file() and os.access(cli_audit, os.X_OK)
        except OSError:
            available = False
        if not available:
            self.skipTest("~/githubs/bin/cli-audit not accessible in isolated sandbox")

        res = _run_cli(
            cli_audit,
            ["--strict", "--json", str(GARDEN_CLI), str(SYNC_SCRIPT), str(RECONCILE_SCRIPT)],
            env_override={"NO_COLOR": "1"},
        )
        self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
        data = json.loads(res.stdout)
        self.assertEqual(data["verdict"], "PASS")
        self.assertEqual(data["summary"]["fail"], 0)
        self.assertEqual(data["summary"]["warn"], 0)


if __name__ == "__main__":
    unittest.main()
