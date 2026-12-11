# ---
# title: test-metrics
# description: github-gardenning/metrics 컴포넌트(git·hooks·ebpf 수집기, 3×3 매트릭스, 렌더러, CLI) 결정론적 단위 테스트
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-11'
# updated_date: '2026-12-11'
# ---
# [왜] 3×3 셀 판정과 11개 지표 계산식이 수식과 어긋나지 않도록 외부 환경에 의존하지 않는 결정론적 회귀 테스트가 필요하다.
# [동작] 입력: 임시 git 저장소·합성 hooks JSONL·합성 eBPF JSON 픽스처 → 처리: 각 컴포넌트 단위 검증 및 CLI 종료 코드 확인 → 출력: unittest PASS/FAIL.
# [확인] python3 -m unittest discover -s tests -v 전수 통과로 확인.
# [한계] 실제 로컬 30개 저장소 통합 실행은 별도 실환경 실행 검증으로 수행하며 이 스위트는 격리 픽스처만 다룬다.
"""Deterministic unit tests for the componentized workspace metrics package."""

from __future__ import annotations

import datetime
import io
import json
import os
import pathlib
import subprocess
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout

from metrics.cli import main
from metrics.collectors.central_docs_collector import collect_central_docs_pillar
from metrics.collectors.ebpf_collector import collect_ebpf_pillar
from metrics.collectors.git_collector import (
    collect_git_pillar,
    is_fix_or_revert_commit,
    is_process_commit,
)
from metrics.collectors.hooks_collector import collect_hooks_pillar
from metrics.matrix import (
    assess_quality,
    assign_repo_cell,
    classify_frequency,
    verify_monotonicity,
)
from metrics.models import RepoMetric, RepoSpec, WorkspaceSnapshot
from metrics.renderer import render_json


def _init_temp_git_repo(repo_dir: pathlib.Path, commits: list[tuple[str, str]]) -> None:
    """Create a minimal git repo with deterministic unsigned commits at fixed ISO dates."""
    repo_dir.mkdir(parents=True, exist_ok=True)
    subprocess.run(["git", "-C", str(repo_dir), "init", "-q"], check=True)
    subprocess.run(["git", "-C", str(repo_dir), "config", "user.name", "tester"], check=True)
    subprocess.run(["git", "-C", str(repo_dir), "config", "user.email", "tester@example.com"], check=True)
    subprocess.run(["git", "-C", str(repo_dir), "config", "commit.gpgsign", "false"], check=True)

    for idx, (iso_date, subject) in enumerate(commits):
        f = repo_dir / f"file_{idx}.txt"
        f.write_text(f"v{idx}\n", encoding="utf-8")
        subprocess.run(["git", "-C", str(repo_dir), "add", f.name], check=True)
        env = dict(os.environ)
        env["GIT_AUTHOR_DATE"] = iso_date
        env["GIT_COMMITTER_DATE"] = iso_date
        subprocess.run(["git", "-C", str(repo_dir), "commit", "-q", "-m", subject], check=True, env=env)


class TestGitCollector(unittest.TestCase):
    """Pillar A unit tests: W_d, O_proc, Q_fix, K_30, J_30."""

    def test_subject_classifiers(self) -> None:
        self.assertTrue(is_process_commit("chore(backlog): TASK-10 Done"))
        self.assertTrue(is_process_commit("Plan-Approved: TASK-10"))
        self.assertTrue(is_process_commit("Merge pull request #5 from coralstay/task/TASK-10"))
        self.assertTrue(is_process_commit("chore: work-order 재생성"))
        self.assertFalse(is_process_commit("feat: add metrics package"))
        self.assertFalse(is_process_commit("fix(cli): handle empty repo"))

        self.assertTrue(is_fix_or_revert_commit("fix: broken anchor"))
        self.assertTrue(is_fix_or_revert_commit("fix(hooks): prevent false positive"))
        self.assertTrue(is_fix_or_revert_commit('Revert "feat: experimental toggle"'))
        self.assertFalse(is_fix_or_revert_commit("docs: update README"))

    def test_effective_metrics_and_co_change(self) -> None:
        as_of = datetime.datetime(2026, 12, 11, 12, 0, tzinfo=datetime.timezone.utc)
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            _init_temp_git_repo(
                root / "repo_a",
                [
                    ("2026-12-01T10:00:00Z", "feat: initial feature"),
                    ("2026-12-01T11:00:00Z", "chore(backlog): TASK-1 In Progress"),
                    ("2026-12-08T10:00:00Z", "fix: patch edge case"),
                    ("2026-12-08T11:00:00Z", "Plan-Approved: TASK-2"),
                    ("2026-12-10T10:00:00Z", "feat: add parser"),
                    ("2026-12-10T11:00:00Z", "chore(backlog): TASK-2 Done"),
                ],
            )
            _init_temp_git_repo(
                root / "repo_b",
                [
                    ("2026-12-01T12:00:00Z", "docs: sync spec"),
                    ("2026-12-10T12:00:00Z", "fix(sync): resolve mismatch"),
                ],
            )
            specs = [
                RepoSpec(name="repo_a", path=str(root / "repo_a"), scope="vertical"),
                RepoSpec(name="repo_b", path=str(root / "repo_b"), scope="pipeline"),
            ]
            metrics, pairs = collect_git_pillar(specs, as_of=as_of, short_days=7, long_days=30, min_co_change_days=2)
            by_name = {m.name: m for m in metrics}

            a = by_name["repo_a"]
            self.assertEqual(a.commits_long, 6)
            self.assertEqual(a.process_long, 3)
            self.assertEqual(a.work_long, 3)
            self.assertEqual(a.fix_long, 1)
            self.assertEqual(a.commits_short, 4)
            self.assertEqual(a.work_short, 2)
            self.assertAlmostEqual(a.process_overhead_pct, 50.0)
            self.assertAlmostEqual(a.quality_fix_pct, 33.3)

            self.assertEqual(len(pairs), 1)
            self.assertEqual(pairs[0].co_change_days, 2)
            self.assertEqual(pairs[0].union_days, 3)
            self.assertAlmostEqual(pairs[0].jaccard_pct, 66.7)


class TestHooksAndEbpfCollectors(unittest.TestCase):
    """Pillar B and Pillar C unit tests."""

    def test_hooks_partial_and_live_with_blocks(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            hdir = pathlib.Path(tmp)
            (hdir / "nerf-receipts.jsonl").write_text(
                "\n".join(
                    [
                        json.dumps({"event": "PostToolUse", "tool_name": "Bash", "timestamp": "2026-12-01T00:00:00Z"}),
                        json.dumps({"event": "PostToolUse", "tool_name": "Edit", "timestamp": "2026-12-02T00:00:00Z"}),
                        json.dumps({"event": "PostToolUse", "tool_name": "Read", "timestamp": "2026-12-03T00:00:00Z"}),
                        json.dumps(
                            {"event": "PostToolUseFailure", "tool_name": "Bash", "timestamp": "2026-12-04T00:00:00Z"}
                        ),
                        json.dumps({"event": "Stop", "timestamp": "2026-12-05T00:00:00Z"}),
                        "not-json-line",
                    ]
                )
                + "\n",
                encoding="utf-8",
            )
            pdir = hdir / "pipeline"
            pdir.mkdir()
            (pdir / "s1.json").write_text(
                json.dumps(
                    {
                        "plan_mode_seen": True,
                        "plan_approved_count": 1,
                        "project_edit_count": 5,
                        "edited_before_plan": False,
                        "draft_create_count": 4,
                        "draft_promote_count": 3,
                    }
                ),
                encoding="utf-8",
            )
            (pdir / "s2.json").write_text(
                json.dumps(
                    {
                        "plan_mode_seen": False,
                        "plan_approved_count": 0,
                        "project_edit_count": 2,
                        "edited_before_plan": True,
                        "draft_create_count": 1,
                        "draft_promote_count": 0,
                    }
                ),
                encoding="utf-8",
            )

            partial = collect_hooks_pillar(hdir)
            self.assertEqual(partial.status, "partial")
            self.assertAlmostEqual(partial.tool_failure_rate_pct or 0.0, 25.0)
            self.assertAlmostEqual(partial.unplanned_edit_rate_pct or 0.0, 50.0)
            self.assertAlmostEqual(partial.draft_promotion_rate_pct or 0.0, 60.0)
            self.assertIsNone(partial.hook_block_events)
            self.assertIsNone(partial.hook_block_rate_pct)

            # Once hook-blocks.jsonl exists, status becomes live and B_hook is calculated
            (hdir / "hook-blocks.jsonl").write_text(
                json.dumps({"hook_name": "require_active_task", "event": "PreToolUse"}) + "\n",
                encoding="utf-8",
            )
            live = collect_hooks_pillar(hdir)
            self.assertEqual(live.status, "live")
            self.assertEqual(live.hook_block_events, 1)
            # 1 / (4 tool attempts + 1 stop + 1 block) = 16.67%
            self.assertAlmostEqual(live.hook_block_rate_pct or 0.0, 16.67)

    def test_ebpf_not_connected_and_snapshot(self) -> None:
        unconn = collect_ebpf_pillar(None)
        self.assertEqual(unconn.status, "not_connected")
        self.assertIsNone(unconn.net_drop_retransmit_rate_pct)
        self.assertIsNone(unconn.tail_latency_exceed_rate_pct)
        self.assertIsNone(unconn.verdict_fault_rate_pct)

        with tempfile.TemporaryDirectory() as tmp:
            snap = pathlib.Path(tmp) / "kray_summary.json"
            snap.write_text(
                json.dumps(
                    {
                        "target_service": "react-next-spring-postgresql-terraform-aws",
                        "traced_requests": 1000,
                        "kfree_skb_drops": 2,
                        "tcp_retransmits": 3,
                        "tail_latency_exceeded": 15,
                        "verdict_faults": 4,
                    }
                ),
                encoding="utf-8",
            )
            live = collect_ebpf_pillar(snap)
            self.assertEqual(live.status, "live")
            self.assertAlmostEqual(live.net_drop_retransmit_rate_pct or 0.0, 0.5)
            self.assertAlmostEqual(live.tail_latency_exceed_rate_pct or 0.0, 1.5)
            self.assertAlmostEqual(live.verdict_fault_rate_pct or 0.0, 0.4)


class TestMatrixRendererAndCli(unittest.TestCase):
    """3x3 matrix monotonicity, cell mapping, quality thresholds, renderer, and CLI."""

    def test_monotonicity_and_all_9_cells(self) -> None:
        self.assertTrue(verify_monotonicity())
        self.assertEqual(classify_frequency(0), "slow")
        self.assertEqual(classify_frequency(2), "slow")
        self.assertEqual(classify_frequency(3), "medium")
        self.assertEqual(classify_frequency(10), "medium")
        self.assertEqual(classify_frequency(11), "fast")

        expected_cells = [
            ("global", 1, "①", False),
            ("global", 5, "②", False),
            ("global", 15, "③", True),
            ("pipeline", 0, "④", False),
            ("pipeline", 6, "⑤", False),
            ("pipeline", 12, "⑥", True),
            ("vertical", 2, "⑦", False),
            ("vertical", 8, "⑧", False),
            ("vertical", 20, "⑨", False),
        ]
        for scope, w7, cell_id, is_warn in expected_cells:
            metric = RepoMetric(
                name="demo",
                scope=scope,
                commits_short=w7,
                work_short=w7,
                commits_long=10,
                work_long=10,
                process_long=0,
                fix_long=1,
                total_commits=10,
                last_commit_date="2026-12-10",
                process_overhead_pct=0.0,
                quality_fix_pct=10.0,
                active_dates_long=("2026-12-10",),
            )
            assigned = assign_repo_cell(metric)
            self.assertEqual(assigned.cell_id, cell_id)
            self.assertEqual(assigned.is_warning, is_warn)

        self.assertEqual(assess_quality(4, 50.0), "low_sample")
        self.assertEqual(assess_quality(10, 15.0), "healthy")
        self.assertEqual(assess_quality(10, 20.0), "watch")
        self.assertEqual(assess_quality(21, 33.3), "rework_alert")

    def test_cli_markdown_json_and_usage_error(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            ws = root / "githubs"
            tsv = ws / "dev-tools" / "dev-toolchain" / "workspace" / "repos.tsv"
            tsv.parent.mkdir(parents=True)
            tsv.write_text("demo-repo\tgit@example:demo.git\tantigravity\n", encoding="utf-8")
            _init_temp_git_repo(ws / "demo-repo", [("2026-12-10T10:00:00Z", "feat: demo")])

            out_buf = io.StringIO()
            with redirect_stdout(out_buf):
                rc = main(["--workspace", str(ws), "--hooks-dir", str(root / "missing-hooks"), "--no-siblings", "--format", "json"])
            self.assertEqual(rc, 0)
            parsed = json.loads(out_buf.getvalue())
            self.assertEqual(parsed["schema_version"], "1.0.0")
            self.assertEqual(parsed["ebpf_metrics"]["status"], "not_connected")
            self.assertEqual(len(parsed["repo_metrics"]), 1)

            md_buf = io.StringIO()
            with redirect_stdout(md_buf):
                rc_md = main(["--workspace", str(ws), "--hooks-dir", str(root / "missing-hooks"), "--no-siblings", "--format", "markdown"])
            self.assertEqual(rc_md, 0)
            self.assertIn("기둥 A", md_buf.getvalue())
            self.assertIn("기둥 C", md_buf.getvalue())

            err_buf = io.StringIO()
            with redirect_stderr(err_buf):
                rc_bad = main(["--short-days", "0"])
            self.assertEqual(rc_bad, 2)

            err_asof = io.StringIO()
            with redirect_stderr(err_asof):
                rc_bad_asof = main(["--as-of", "not-a-date"])
            self.assertEqual(rc_bad_asof, 2)

    def test_central_docs_adapter_as_of_and_roundtrip(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            ws = root / "githubs"
            tsv = ws / "dev-tools" / "dev-toolchain" / "workspace" / "repos.tsv"
            tsv.parent.mkdir(parents=True)
            tsv.write_text("demo-repo\tgit@example:demo.git\tantigravity\n", encoding="utf-8")
            _init_temp_git_repo(
                ws / "demo-repo",
                [
                    ("2026-12-09T10:00:00Z", "feat: before cutoff"),
                    ("2026-12-12T10:00:00Z", "feat: after cutoff"),
                ],
            )
            cd = root / "central-docs"
            cd.mkdir()
            (cd / "MANIFEST.json").write_text(
                json.dumps(
                    {
                        "generated_at": "2026-12-10T16:30:00+09:00",
                        "total_count": 3,
                        "decision_digest_count": 10,
                        "extracted_prompt_count": 500,
                        "preserved_prompt_count": 12,
                        "trajectory_session_count": 5,
                        "trajectory_event_count": 1200,
                        "git_commit_count": 42,
                        "redaction_stats": {"LOCAL_HOST_USER": 9, "PII_EMAIL": 1},
                        "counts_by_category": {"design": 2, "decision": 1},
                        "counts_by_hierarchy": {"L1-repo-context": 2, "L3-intent-prompts": 1},
                        "audit_warnings": ["미분류 문서 파일 2건 발견"],
                        "items": [
                            {"category": "decision", "project": "demo-repo", "origin_scope": "workspace", "extension": ".md"},
                            {"category": "design", "project": "freeride/.opensource", "origin_scope": "workspace", "extension": ".md"},
                            {"category": "design", "project": "global-claude", "origin_scope": "global-claude", "extension": ".json"},
                        ],
                    }
                ),
                encoding="utf-8",
            )

            cd_metrics = collect_central_docs_pillar(cd)
            self.assertEqual(cd_metrics.status, "warn")
            self.assertEqual(cd_metrics.total_files, 3)
            self.assertEqual(cd_metrics.clean_files, 2)
            self.assertEqual(cd_metrics.opensource_leak_files, 1)
            self.assertEqual(cd_metrics.md_files, 2)
            self.assertEqual(cd_metrics.non_md_files, 1)
            self.assertEqual(cd_metrics.redaction_total, 10)
            self.assertEqual(collect_central_docs_pillar(root / "missing").status, "unavailable")

            # Byte-identical deterministic JSON with fixed --as-of excluding post-cutoff commit
            argv = [
                "--workspace",
                str(ws),
                "--hooks-dir",
                str(root / "missing-hooks"),
                "--central-docs",
                str(cd),
                "--no-siblings",
                "--as-of",
                "2026-12-10T12:00:00Z",
                "--format",
                "json",
            ]
            out1, out2 = io.StringIO(), io.StringIO()
            with redirect_stdout(out1):
                self.assertEqual(main(argv), 0)
            with redirect_stdout(out2):
                self.assertEqual(main(argv), 0)
            self.assertEqual(out1.getvalue(), out2.getvalue())

            parsed = json.loads(out1.getvalue())
            self.assertEqual(parsed["repo_metrics"][0]["work_short"], 1)
            self.assertEqual(parsed["central_docs"]["extracted_prompt_count"], 500)
            reconstructed = WorkspaceSnapshot.from_dict(parsed)
            self.assertEqual(render_json(reconstructed), out1.getvalue())


if __name__ == "__main__":
    unittest.main()
