# ---
# title: test-gate-audit
# description: garden gate-audit 순수 코어(G1-G12 태세·E1-E8 누출/MTTR/Flaky)·CLI 통합·CodeQL 4건(ReDoS·URL 스푸핑) 폐쇄 루프 회귀 테스트
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] gate-audit의 Q_fix·폐쇄 루프 수정률·DORA MTTR·Flaky·판정 로직이 결정론적으로 정확함을 보장하고,
#   CodeQL이 검출한 ReDoS(garden/markers.py)와 URL 서브스트링 우회(stack/core.py·adapters.py)의 재발을 영구 차단한다.
# [동작] 입력: 합성 커밋/워크플로 이력·실제 저장소·악성 ReDoS/스푸핑 입력 → 처리: 순수 코어·CLI·회귀 검증 → 출력: unittest PASS/FAIL.
# [확인] python3 -m unittest tests.test_gate_audit -v (Python 3.9/3.14 양쪽) 및 CI fast-gate 통과로 확인.
# [한계] 원격 gh API 및 라이브 Pages HTTP 호출은 단위 테스트에서 결정론을 위해 순수 함수 입력으로 대체한다.
"""Unit, integration, and CodeQL closed-loop regression tests for garden gate-audit."""

from __future__ import annotations

import io
import json
import pathlib
import tempfile
import time
import unittest
from contextlib import redirect_stderr, redirect_stdout

from garden.cli import main as garden_main
from garden.gate_audit import run_gate_audit
from garden.gate_audit_core import (
    CommitEvent,
    GateAuditReport,
    GateCheck,
    RemoteTelemetry,
    ToolProbeResult,
    WorkflowRunRecord,
    compute_escape_metrics,
    compute_remote_run_metrics,
    evaluate_gate_verdict,
    render_gate_audit_json,
    render_gate_audit_markdown,
)
from garden.markers import find_marker_ids
from stack.adapters import _is_github_url
from stack.core import _is_github_http_url

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent


class TestGateAuditCore(unittest.TestCase):
    """Verify pure functional-core math for E1-E8 escape telemetry, DORA MTTR, and verdict rules."""

    def test_escape_metrics_closed_loop_ratio_and_sync_noise_exclusion(self) -> None:
        commits = (
            CommitEvent("aaaa111", "2026-12-12T01:00:00Z", "feat(ci): add gates", "G", ("garden/cli.py", "tests/test_a.py")),
            CommitEvent("bbbb222", "2026-12-12T02:00:00Z", "docs(sync): refresh baseline", "G", ("README.md",)),
            CommitEvent("cccc333", "2026-12-12T03:00:00Z", "Merge pull request #1 from x", "G", ("README.md",)),
            CommitEvent("dddd444", "2026-12-12T04:00:00Z", "fix(ci): pin 3.9 runner", "G", (".github/workflows/ci.yml",)),
            CommitEvent("eeee555", "2026-12-12T05:00:00Z", "fix(cli): hotfix crash", "N", ("garden/cli.py",)),
            CommitEvent("ffff666", "2026-12-12T06:00:00Z", "refactor(core): tidy", "G", ("garden/diff.py",)),
            CommitEvent("gggg777", "2026-12-12T07:00:00Z", "feat(stack): parser", "G", ("stack/parsers.py",)),
            CommitEvent("hhhh888", "2026-12-12T08:00:00Z", "feat(pages): site", "G", ("garden/pages.py",)),
        )
        esc = compute_escape_metrics(commits, window_days=30)
        self.assertEqual(esc.total_commits, 8)
        self.assertEqual(esc.work_commits, 6)  # excludes docs(sync) and Merge
        self.assertEqual(esc.fix_commits, 2)
        self.assertEqual(esc.q_fix_pct, round(200.0 / 6.0, 2))
        self.assertEqual(esc.quality_status, "rework_alert")  # 33.33% > 25%
        self.assertEqual(esc.closed_loop_fixes, 1)  # dddd444 touched .github/
        self.assertEqual(esc.closed_loop_fix_rate_pct, 50.0)
        self.assertEqual(len(esc.open_loop_fixes), 1)
        self.assertIn("eeee555", esc.open_loop_fixes[0])
        self.assertEqual(len(esc.gate_change_commits), 1)
        self.assertEqual(esc.unsigned_commits, 1)

    def test_remote_run_metrics_computes_dora_mttr_and_flaky_reruns(self) -> None:
        runs = (
            WorkflowRunRecord(1, "CI", "completed", "failure", 1, "2026-12-12T00:00:00Z", "2026-12-12T00:01:00Z", "s1"),
            WorkflowRunRecord(2, "CI", "completed", "failure", 1, "2026-12-12T00:10:00Z", "2026-12-12T00:11:00Z", "s2"),
            WorkflowRunRecord(3, "CI", "completed", "success", 2, "2026-12-12T00:30:00Z", "2026-12-12T00:31:00Z", "s3"),
            WorkflowRunRecord(4, "Pages", "completed", "failure", 1, "2026-12-12T01:00:00Z", "2026-12-12T01:00:00Z", "s4"),
            WorkflowRunRecord(5, "Pages", "completed", "success", 1, "2026-12-12T01:10:00Z", "2026-12-12T01:10:00Z", "s5"),
            WorkflowRunRecord(6, "CI", "in_progress", "", 1, "2026-12-12T02:00:00Z", "2026-12-12T02:01:00Z", "s6"),
        )
        analyzed, breaches, pass_rate, flaky, mttr, ci_ok = compute_remote_run_metrics(runs)
        self.assertEqual(analyzed, 5)
        self.assertEqual(breaches, 3)
        self.assertEqual(pass_rate, 40.0)
        self.assertEqual(flaky, 1)
        self.assertEqual(ci_ok, 1)
        # CI recovered in 30 min (00:01 -> 00:31), Pages in 10 min (01:00 -> 01:10) => avg 20.0 min
        self.assertEqual(mttr, 20.0)

    def test_verdict_and_renderers_cover_healthy_watch_and_breach(self) -> None:
        ok_check = GateCheck("G1", "AST", ("SRC-05",), "PASS", "ok", "clean")
        clean_esc = compute_escape_metrics(
            (CommitEvent("a1", "2026-12-12T00:00:00Z", "feat: x", "G", ("garden/cli.py",)),),
            window_days=30,
        )
        offline_rem = RemoteTelemetry("offline", 0, 0, None, 0, None, None, None, None, 0, None, None, "offline")
        verdict_ok, findings_ok = evaluate_gate_verdict((ok_check,), clean_esc, offline_rem, ())
        self.assertEqual(verdict_ok, "HEALTHY")
        self.assertEqual(findings_ok, ())

        bad_rem = RemoteTelemetry("live", 5, 1, 80.0, 1, 15.0, 2, 1, 3, 4, 503, True, "live")
        bad_probe = ToolProbeResult("zizmor", "FAIL", 1, "finding")
        verdict_bad, findings_bad = evaluate_gate_verdict((ok_check,), clean_esc, bad_rem, (bad_probe,))
        self.assertEqual(verdict_bad, "BREACH")
        self.assertGreaterEqual(len(findings_bad), 4)

        rep = GateAuditReport(
            schema_version="1.0.0",
            generated_at="2026-12-12 08:00 +0900",
            repo_name="github-gardenning",
            posture_passed=1,
            posture_total=1,
            posture_score_pct=100.0,
            verdict=verdict_bad,
            checks=(ok_check,),
            escape=clean_esc,
            remote=bad_rem,
            tool_probes=(bad_probe,),
            findings=findings_bad,
        )
        md = render_gate_audit_markdown(rep)
        self.assertIn("garden gate-audit", md)
        self.assertIn("Orchestrated Tool Probes", md)
        parsed = json.loads(render_gate_audit_json(rep))
        self.assertEqual(parsed["verdict"], "BREACH")

    def test_online_remote_telemetry_fails_closed_on_outage_or_missing_probes(self) -> None:
        ok_check = (GateCheck("G1", "AST", ("SRC-05",), "PASS", "ok", "clean"),)
        clean_esc = compute_escape_metrics(
            (CommitEvent("a1", "2026-12-12T00:00:00Z", "feat: x", "G", ("tests/test_a.py",)),),
            window_days=30,
        )
        for label, rem in (
            ("unavailable", RemoteTelemetry("unavailable", 0, 0, None, 0, None, None, None, None, 0, None, None, "err")),
            ("zero_runs", RemoteTelemetry("live", 0, 0, None, 0, None, 0, 0, 0, 0, 200, False, "empty")),
            ("null_codeql", RemoteTelemetry("live", 3, 0, 100.0, 0, None, None, None, None, 3, 200, False, "403")),
            ("null_pages", RemoteTelemetry("live", 3, 0, 100.0, 0, None, 0, 0, 0, 3, None, None, "timeout")),
        ):
            verdict, findings = evaluate_gate_verdict(ok_check, clean_esc, rem, ())
            self.assertEqual(verdict, "BREACH", f"fail-open detected for {label}: findings={findings}")
            self.assertGreaterEqual(len(findings), 1)

    def test_bad_signatures_and_timed_out_runs_are_counted_as_breaches(self) -> None:
        commits = (
            CommitEvent("bad1", "2026-12-12T01:00:00Z", "feat: bad sig", "B", ("garden/cli.py",)),
            CommitEvent("exp1", "2026-12-12T02:00:00Z", "feat: expired", "X", ("garden/cli.py",)),
            CommitEvent("ok1", "2026-12-12T03:00:00Z", "feat: ok", "G", ("garden/cli.py",)),
        )
        esc = compute_escape_metrics(commits)
        self.assertEqual(esc.unsigned_commits, 2)

        runs = (
            WorkflowRunRecord(1, "CI", "completed", "timed_out", 1, "2026-12-12T00:00:00Z", "2026-12-12T00:00:00Z", "s1"),
            WorkflowRunRecord(2, "CI", "completed", "startup_failure", 1, "2026-12-12T00:05:00Z", "2026-12-12T00:05:00Z", "s2"),
            WorkflowRunRecord(3, "CI", "completed", "success", 1, "2026-12-12T00:20:00Z", "2026-12-12T00:20:00Z", "s3"),
        )
        analyzed, breaches, pass_rate, _, mttr, ci_ok = compute_remote_run_metrics(runs)
        self.assertEqual(analyzed, 3)
        self.assertEqual(breaches, 2)
        self.assertEqual(ci_ok, 1)
        self.assertEqual(mttr, 20.0)
        self.assertEqual(pass_rate, round(100.0 / 3.0, 2))


class TestCodeQLClosedLoopRegressions(unittest.TestCase):
    """Closed-loop regression tests for the 4 high-severity CodeQL findings fixed on 2026-12-12."""

    def test_redos_blockquote_prefix_runs_in_linear_time(self) -> None:
        # Adversarial input that triggered py/redos on old `(?:\s*>\s*)*` regex
        adversarial = (" >" * 6000) + " plain text without fence\n<!-- AUTO:BEGIN OK -->\nbody\n<!-- AUTO:END OK -->\n"
        t0 = time.monotonic()
        ids = find_marker_ids(adversarial)
        elapsed = time.monotonic() - t0
        self.assertEqual(ids, ("OK",))
        self.assertLess(elapsed, 1.0, f"ReDoS regression: marker scan took {elapsed:.2f}s")

    def test_github_url_check_rejects_spoofed_substrings(self) -> None:
        spoofed = (
            "https://evil.example/github.com/astral-sh/ruff",
            "https://github.com.evil.example/astral-sh/ruff",
            "javascript:github.com/astral-sh/ruff",
            "file:///github.com/astral-sh/ruff",
        )
        for bad in spoofed:
            self.assertFalse(_is_github_url(bad), f"adapters._is_github_url accepted spoofed URL: {bad}")
            self.assertFalse(_is_github_http_url(bad), f"core._is_github_http_url accepted spoofed URL: {bad}")

        valid = (
            "https://github.com/astral-sh/ruff",
            "https://www.github.com/python/mypy",
            "http://github.com/rhysd/actionlint",
        )
        for good in valid:
            self.assertTrue(_is_github_url(good), f"adapters._is_github_url rejected valid URL: {good}")
            self.assertTrue(_is_github_http_url(good), f"core._is_github_http_url rejected valid URL: {good}")


class TestGateAuditLiveIntegration(unittest.TestCase):
    """Verify garden gate-audit CLI and 12/12 posture against the live github-gardenning repo."""

    def test_live_repo_passes_all_twelve_posture_gates_and_cli_contract(self) -> None:
        out = io.StringIO()
        with redirect_stdout(out):
            rc = garden_main(
                [
                    "gate-audit",
                    "--garden-dir",
                    str(REPO_ROOT),
                    "--from-snapshot",
                    str(REPO_ROOT / "snapshots" / "baseline.json"),
                    "--fail-on-posture-breach",
                    "--json",
                ]
            )
        self.assertEqual(rc, 0, msg=out.getvalue())
        data = json.loads(out.getvalue())
        self.assertEqual(data["posture_passed"], 12)
        self.assertEqual(data["posture_total"], 12)
        self.assertEqual(data["posture_score_pct"], 100.0)
        self.assertEqual(data["escape"]["unsigned_commits"], 0)
        self.assertEqual(len(data["checks"]), 12)
        tv = data["test_value"]
        self.assertIsNotNone(tv)
        self.assertEqual(tv["status"], "HEALTHY")
        self.assertGreaterEqual(tv["value"], 0.8)
        self.assertEqual(tv["brittle_tests"], 0)

        # Markdown output works cleanly
        out_md = io.StringIO()
        with redirect_stdout(out_md):
            rc_md = garden_main(["gate-audit", "--garden-dir", str(REPO_ROOT), "--format", "markdown"])
        self.assertEqual(rc_md, 0)
        self.assertIn("12/12", out_md.getvalue())

        # Coverage JSON floor enforcement: < 80% fails G6
        with tempfile.TemporaryDirectory() as tmp:
            cov_low = pathlib.Path(tmp) / "cov.json"
            cov_low.write_text(json.dumps({"totals": {"percent_covered": 62.5}}), encoding="utf-8")
            rep_low = run_gate_audit(
                garden_dir=REPO_ROOT,
                workspace_dir=REPO_ROOT.parent,
                coverage_json=cov_low,
            )
            g6 = next(c for c in rep_low.checks if c.gate_id == "G6")
            self.assertEqual(g6.status, "FAIL")
            self.assertIn("62.5%", g6.metric)

            # Missing coverage JSON MUST fail closed
            rep_miss = run_gate_audit(
                garden_dir=REPO_ROOT,
                workspace_dir=REPO_ROOT.parent,
                coverage_json=pathlib.Path(tmp) / "does-not-exist.json",
            )
            g6_miss = next(c for c in rep_miss.checks if c.gate_id == "G6")
            self.assertEqual(g6_miss.status, "FAIL")
            self.assertEqual(g6_miss.metric, "missing_coverage_json")

        # Invalid --days returns POSIX usage error exit 2
        err = io.StringIO()
        with redirect_stderr(err):
            rc_bad = garden_main(["gate-audit", "--days", "0"])
        self.assertEqual(rc_bad, 2)
        self.assertIn("--days", err.getvalue())

    def test_ssh_signature_detection_works_without_allowed_signers_and_catches_unsigned(self) -> None:
        import os
        import subprocess
        from unittest import mock

        from garden.gate_audit import _collect_git_commits

        # 1) Signed commits in live repo must NOT be misclassified as unsigned when HOME/gitconfig lacks allowedSignersFile
        clean_env = {k: v for k, v in os.environ.items() if k not in ("HOME", "GIT_CONFIG_GLOBAL")}
        clean_env["GIT_CONFIG_NOSYSTEM"] = "1"
        with mock.patch.dict(os.environ, clean_env, clear=True):
            events, _ = _collect_git_commits(REPO_ROOT, window_days=30, as_of=None, timeout=15.0)
        self.assertGreater(len(events), 0)
        self.assertEqual(sum(1 for e in events if e.sig_status == "N"), 0)

        # 2) Truly unsigned commit MUST be detected as sig_status == "N"
        with tempfile.TemporaryDirectory() as tmp:
            tpath = pathlib.Path(tmp)
            subprocess.run(["git", "init", "-q", str(tpath)], check=True)
            (tpath / "f.txt").write_text("x\n", encoding="utf-8")
            subprocess.run(["git", "-C", str(tpath), "add", "f.txt"], check=True)
            subprocess.run(
                [
                    "git",
                    "-C",
                    str(tpath),
                    "-c",
                    "user.name=t",
                    "-c",
                    "user.email=t@e",
                    "-c",
                    "commit.gpgsign=false",
                    "-c",
                    "core.hooksPath=/dev/null",
                    "commit",
                    "-q",
                    "-m",
                    "feat: unsigned",
                ],
                check=True,
            )
            u_events, _ = _collect_git_commits(tpath, window_days=30, as_of=None, timeout=15.0)
        self.assertEqual(len(u_events), 1)
        self.assertEqual(u_events[0].sig_status, "N")

    def test_adversarial_twenty_eight_fault_canary_self_test_kills_all_and_supports_markdown_out(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            md_out = pathlib.Path(tmp) / "selftest.md"
            out = io.StringIO()
            with redirect_stdout(out):
                rc = garden_main(["gate-audit", "--self-test", "--json", "--markdown-out", str(md_out)])
            self.assertEqual(rc, 0, msg=out.getvalue())
            data = json.loads(out.getvalue())
            self.assertEqual(data["verdict"], "PASS")
            self.assertEqual(data["total"], 28)
            self.assertEqual(data["killed"], 28)
            self.assertTrue(md_out.is_file())
            self.assertIn("28/28", md_out.read_text(encoding="utf-8"))

            live_md = pathlib.Path(tmp) / "live.md"
            out_live = io.StringIO()
            with redirect_stdout(out_live):
                rc_live = garden_main(
                    [
                        "gate-audit",
                        "--garden-dir",
                        str(REPO_ROOT),
                        "--from-snapshot",
                        str(REPO_ROOT / "snapshots" / "baseline.json"),
                        "--json",
                        "--markdown-out",
                        str(live_md),
                    ]
                )
            self.assertEqual(rc_live, 0, msg=out_live.getvalue())
            self.assertTrue(live_md.is_file())
            live_md_txt = live_md.read_text(encoding="utf-8")
            self.assertIn("12/12", live_md_txt)
            self.assertIn("Khorikov Test Value Scorecard", live_md_txt)


if __name__ == "__main__":
    unittest.main()
