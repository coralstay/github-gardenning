# ---
# title: test-reconcile
# description: scripts/garden-reconcile.py(G2-c) 엣지 트리거 상태 전이·쿨다운 중복 억제·launchd plist·CLI 계약 테스트
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] G2-c 로컬 리컨실러가 알림 피로(성공 알림·반복 실패 알림)를 0건으로 억제하고
#   비-동기화 결함에는 자동 PR을 열지 않음을 결정론적으로 검증해야 한다.
# [동작] 입력: 모의 check 페이로드·상태 JSON·서브프로세스 CLI 호출 → 처리: 지문·전이·plist·dry-run 검증 →
#   출력: unittest PASS/FAIL.
# [확인] python3 -m unittest tests.test_reconcile -v 및 Python 3.9 양쪽 실행 통과로 확인.
# [한계] 실제 원격 git push 및 GitHub PR 생성 호출은 네트워크/인증 의존을 막기 위해 단위 테스트에서 제외한다.
"""Unit and black-box CLI tests for scripts/garden-reconcile.py (G2-c)."""

from __future__ import annotations

import datetime
import importlib.util
import json
import os
import pathlib
import subprocess
import sys
import tempfile
import unittest
from types import ModuleType
from xml.etree import ElementTree

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
RECONCILE_SCRIPT = REPO_ROOT / "scripts" / "garden-reconcile.py"


def _load_reconcile_module() -> ModuleType:
    spec = importlib.util.spec_from_file_location("garden_reconcile_mod", str(RECONCILE_SCRIPT))
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    sys.modules["garden_reconcile_mod"] = mod
    spec.loader.exec_module(mod)
    return mod


RECONCILE = _load_reconcile_module()


class TestGardenReconcile(unittest.TestCase):
    """Verify edge-triggered transition, cooldown dedup, launchd XML, and CLI contract."""

    def test_failure_fingerprint_order_independence_and_syncable_detection(self) -> None:
        p1 = {
            "results": [
                {"check_id": "badges.drift", "status": "FAIL", "summary": "b", "details": ["x"]},
                {"check_id": "markers.drift", "status": "FAIL", "summary": "m", "details": ["y"]},
                {"check_id": "lint.relative_links", "status": "PASS", "summary": "ok", "details": []},
            ]
        }
        p2 = {"results": list(reversed(p1["results"]))}
        f1, fp1, sync1 = RECONCILE.compute_failure_fingerprint(p1)
        f2, fp2, sync2 = RECONCILE.compute_failure_fingerprint(p2)
        self.assertEqual(f1, f2)
        self.assertEqual(fp1, fp2)
        self.assertTrue(sync1)
        self.assertTrue(sync2)

        non_sync = {
            "results": [
                {"check_id": "markers.drift", "status": "FAIL", "summary": "m", "details": []},
                {"check_id": "lint.markdown_schema", "status": "FAIL", "summary": "s", "details": []},
            ]
        }
        _, _, sync3 = RECONCILE.compute_failure_fingerprint(non_sync)
        self.assertFalse(sync3)

    def test_edge_triggered_silence_on_green_and_cooldown_dedup(self) -> None:
        t0 = datetime.datetime(2026, 12, 12, 0, 0, tzinfo=datetime.timezone.utc)
        # 1) CLEAN -> CLEAN: completely silent
        d0 = RECONCILE.evaluate_transition(None, (), "", False, t0, cooldown_hours=24.0)
        self.assertEqual(d0.status, "CLEAN")
        self.assertFalse(d0.notify)
        self.assertFalse(d0.suppressed)

        # 2) CLEAN -> DEGRADED: notifies once on transition
        d1 = RECONCILE.evaluate_transition({"status": "CLEAN"}, ("markers.drift",), "fp1", True, t0, 24.0)
        self.assertEqual(d1.status, "DEGRADED")
        self.assertTrue(d1.notify)
        self.assertFalse(d1.suppressed)

        # 3) DEGRADED -> STILL_DEGRADED (same fingerprint, 6h later < 24h): suppressed!
        prev_deg = {"status": "DEGRADED", "fingerprint": "fp1", "last_notified_at": t0.isoformat()}
        d2 = RECONCILE.evaluate_transition(
            prev_deg, ("markers.drift",), "fp1", True, t0 + datetime.timedelta(hours=6), 24.0
        )
        self.assertEqual(d2.status, "STILL_DEGRADED")
        self.assertFalse(d2.notify)
        self.assertTrue(d2.suppressed)

        # 4) DEGRADED -> STILL_DEGRADED (different fingerprint, 1h later): alerts immediately!
        d3 = RECONCILE.evaluate_transition(
            prev_deg, ("markers.drift",), "fp2", True, t0 + datetime.timedelta(hours=1), 24.0
        )
        self.assertEqual(d3.status, "DEGRADED")
        self.assertTrue(d3.notify)
        self.assertFalse(d3.suppressed)

        # 5) DEGRADED -> STILL_DEGRADED (same fingerprint, 25h later >= 24h): cooldown elapsed -> remind once
        d4 = RECONCILE.evaluate_transition(
            prev_deg, ("markers.drift",), "fp1", True, t0 + datetime.timedelta(hours=25), 24.0
        )
        self.assertEqual(d4.status, "STILL_DEGRADED")
        self.assertTrue(d4.notify)
        self.assertFalse(d4.suppressed)

        # 6) DEGRADED -> RECOVERED: silent recovery
        d5 = RECONCILE.evaluate_transition(prev_deg, (), "", False, t0 + datetime.timedelta(hours=2), 24.0)
        self.assertEqual(d5.status, "RECOVERED")
        self.assertFalse(d5.notify)

    def test_launchd_plist_is_valid_xml_and_cli_dry_run_works(self) -> None:
        xml_text = RECONCILE.render_launchd_plist(REPO_ROOT, interval_seconds=21600, open_pr=True, with_gate_audit=True)
        root = ElementTree.fromstring(xml_text)
        self.assertEqual(root.tag, "plist")
        self.assertIn("--open-pr", xml_text)
        self.assertIn("--with-gate-audit", xml_text)

        env = dict(os.environ)
        env["NO_COLOR"] = "1"
        res_plist = subprocess.run(
            [sys.executable, str(RECONCILE_SCRIPT), "--print-launchd-plist"],
            stdin=subprocess.DEVNULL,
            text=True,
            capture_output=True,
            check=False,
            env=env,
        )
        self.assertEqual(res_plist.returncode, 0, msg=res_plist.stderr)
        ElementTree.fromstring(res_plist.stdout)

        with tempfile.TemporaryDirectory() as tmp:
            state_file = pathlib.Path(tmp) / "state.json"
            res_dry = subprocess.run(
                [
                    sys.executable,
                    str(RECONCILE_SCRIPT),
                    "--from-snapshot",
                    str(REPO_ROOT / "snapshots" / "baseline.json"),
                    "--state-file",
                    str(state_file),
                    "--dry-run",
                    "--open-pr",
                    "--json",
                ],
                stdin=subprocess.DEVNULL,
                text=True,
                capture_output=True,
                check=False,
                env=env,
            )
            self.assertIn(res_dry.returncode, (0, 1), msg=res_dry.stderr)
            data = json.loads(res_dry.stdout)
            self.assertEqual(data["tool"], "garden-reconcile")
            self.assertFalse(state_file.exists())

            # Usage validation returns exit 2
            for bad_args in (
                ["--cooldown-hours", "-5"],
                ["--branch", "main"],
                ["--branch", "master"],
                ["--branch", "--all"],
                ["--branch", "../evil"],
            ):
                res_bad = subprocess.run(
                    [sys.executable, str(RECONCILE_SCRIPT), *bad_args],
                    stdin=subprocess.DEVNULL,
                    text=True,
                    capture_output=True,
                    check=False,
                    env=env,
                )
                self.assertEqual(res_bad.returncode, 2, msg=f"expected exit 2 for {bad_args}, got {res_bad.returncode}")

    def test_launchd_plist_xml_escapes_special_chars_and_avoids_world_writable_tmp_logs(self) -> None:
        weird_root = pathlib.Path("/opt/garden & <test>")
        xml_text = RECONCILE.render_launchd_plist(weird_root, interval_seconds=21600, open_pr=False, with_gate_audit=False)
        parsed = ElementTree.fromstring(xml_text)
        self.assertEqual(parsed.tag, "plist")
        self.assertIn("&amp;", xml_text)
        self.assertIn("&lt;test&gt;", xml_text)
        self.assertIn(".cache/github-gardenning/reconcile.out.log", xml_text)


if __name__ == "__main__":
    unittest.main()
