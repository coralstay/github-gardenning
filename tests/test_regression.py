# ---
# title: test-regression
# description: metrics·garden 결정론 불변식(커밋 후 고정점·크로스 타임존 바이트 동일·과거 시점 재현·동점 정렬·읽기 전용 보장·source-header 계약) 회귀 테스트 스위트
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-11'
# updated_date: '2026-12-12'
# ---
# [왜] 단위 테스트만으로는 타임존 차이·docs(sync): 커밋 직후 자기 참조 드리프트·미래 로그 유입 같은 실제 비결정 회귀를 잡지 못한다.
# [동작] 입력: 격리 임시 git 워크스페이스·hooks JSONL·MANIFEST.json·서브프로세스 TZ 환경변수 → 처리: 6대 결정론 불변식 회귀 검증 → 출력: unittest PASS/FAIL.
# [확인] python3 -m unittest discover -s tests -v 전수 통과로 확인.
# [한계] 실제 원격 네트워크 push나 호스트 ~/githubs 실데이터는 건드리지 않고 격리된 임시 환경에서만 회귀를 검증한다.
"""End-to-end determinism and behavioral regression tests for metrics and garden."""

from __future__ import annotations

import datetime
import hashlib
import io
import json
import os
import pathlib
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout

from garden.catalog import collect_garden_catalog
from garden.cli import main as garden_main
from metrics.cli import main as metrics_main
from metrics.collectors.hooks_collector import collect_hooks_pillar

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent


def _git(repo_dir: pathlib.Path, args: list[str], env_extra: dict[str, str] | None = None) -> str:
    env = dict(os.environ)
    if env_extra:
        env.update(env_extra)
    cfg = (
        [
            "-c",
            "user.name=tester",
            "-c",
            "user.email=tester@example.com",
            "-c",
            "commit.gpgsign=false",
            "-c",
            "core.hooksPath=/dev/null",
        ]
        if args and args[0] == "commit"
        else []
    )
    proc = subprocess.run(
        ["git", "-C", str(repo_dir), *cfg, *args],
        text=True,
        capture_output=True,
        check=True,
        env=env,
    )
    return proc.stdout


def _init_repo(repo_dir: pathlib.Path, commits: list[tuple[str, str]]) -> None:
    repo_dir.mkdir(parents=True, exist_ok=True)
    _git(repo_dir, ["init", "-q"])
    for idx, (iso, msg) in enumerate(commits):
        fp = repo_dir / f"src_{idx}.txt"
        fp.write_text(f"payload-{idx}\n", encoding="utf-8")
        _git(repo_dir, ["add", fp.name])
        _git(repo_dir, ["commit", "-q", "-m", msg], {"GIT_AUTHOR_DATE": iso, "GIT_COMMITTER_DATE": iso})


def _hash_tree(root: pathlib.Path) -> dict[str, str]:
    digests: dict[str, str] = {}
    for p in sorted(root.rglob("*")):
        if ".git" in p.parts or not p.is_file() or p.is_symlink():
            continue
        rel = p.relative_to(root).as_posix()
        digests[rel] = hashlib.sha256(p.read_bytes()).hexdigest()
    return digests


def _build_full_fixture(
    root: pathlib.Path,
) -> tuple[pathlib.Path, pathlib.Path, pathlib.Path, pathlib.Path]:
    ws = root / "githubs"
    cd = root / "central-docs"
    hooks = root / "hooks-logs"
    garden = root / "github-gardenning"

    # Workspace repos.tsv + tools.tsv + bin/
    tsv_dir = ws / "dev-tools" / "dev-toolchain" / "workspace"
    tsv_dir.mkdir(parents=True)
    (tsv_dir / "repos.tsv").write_text(
        ".github-profile\tgit@example:coralstay.git\tantigravity\n"
        "coralstay-software-factory\tgit@example:factory.git\tclaude\n",
        encoding="utf-8",
    )
    (tsv_dir / "tools.tsv").write_text(
        "central-docs\trepo\tdev-tools/central-docs-collector\n"
        "rg\tbrew\tripgrep\n",
        encoding="utf-8",
    )

    _init_repo(ws / ".github-profile", [("2026-12-09T10:00:00+09:00", "docs: profile")])
    (ws / ".github-profile" / "README.md").write_text("# Profile\n", encoding="utf-8")
    _git(ws / ".github-profile", ["add", "README.md"])
    _git(
        ws / ".github-profile",
        ["commit", "-q", "-m", "docs: add profile readme"],
        {"GIT_AUTHOR_DATE": "2026-12-09T10:05:00+09:00", "GIT_COMMITTER_DATE": "2026-12-09T10:05:00+09:00"},
    )

    _init_repo(
        ws / "coralstay-software-factory",
        [
            ("2026-12-08T10:00:00+09:00", "feat: core"),
            ("2026-12-10T10:00:00+09:00", "fix: edge"),
        ],
    )
    drafts = ws / "coralstay-software-factory" / "backlog" / "drafts"
    drafts.mkdir(parents=True)
    for num in (10, 2, 1, 9):
        (drafts / f"draft-{num} - item-{num}.md").write_text(f"# Draft {num}\n", encoding="utf-8")
    _git(ws / "coralstay-software-factory", ["add", "-A"])
    _git(
        ws / "coralstay-software-factory",
        ["commit", "-q", "-m", "docs: commit fixture drafts"],
        {"GIT_AUTHOR_DATE": "2026-12-10T10:05:00+09:00", "GIT_COMMITTER_DATE": "2026-12-10T10:05:00+09:00"},
    )

    bin_dir = ws / "bin"
    bin_dir.mkdir()
    tool_file = ws / "dummy_bin"
    tool_file.write_text("#!/bin/sh\n", encoding="utf-8")
    (bin_dir / "central-docs").symlink_to(tool_file)

    # Central-docs MANIFEST.json
    cd.mkdir()
    (cd / "MANIFEST.json").write_text(
        json.dumps(
            {
                "generated_at": "2026-12-10T11:30:00+09:00",
                "total_count": 2,
                "decision_digest_count": 1,
                "extracted_prompt_count": 50,
                "preserved_prompt_count": 2,
                "trajectory_session_count": 1,
                "trajectory_event_count": 10,
                "git_commit_count": 5,
                "redaction_stats": {"LOCAL_HOST_USER": 3},
                "counts_by_category": {"design": 1, "decision": 1},
                "counts_by_hierarchy": {"L1-repo-context": 1, "L3-intent-prompts": 1},
                "audit_warnings": [],
                "items": [
                    {"category": "design", "project": "coralstay", "origin_scope": "workspace", "extension": ".md"},
                    {"category": "decision", "project": "factory", "origin_scope": "workspace", "extension": ".md"},
                ],
            }
        ),
        encoding="utf-8",
    )

    # Hooks logs
    hooks.mkdir()
    (hooks / "nerf-receipts.jsonl").write_text(
        "\n".join(
            [
                json.dumps({"event": "PostToolUse", "tool_name": "Bash", "timestamp": "2026-12-09T09:00:00+09:00"}),
                json.dumps(
                    {"event": "PostToolUseFailure", "tool_name": "Bash", "timestamp": "2026-12-10T09:00:00+09:00"}
                ),
            ]
        )
        + "\n",
        encoding="utf-8",
    )

    # Garden git repository
    _init_repo(garden, [("2026-12-10T10:30:00+09:00", "feat(garden): initial repo")])
    (garden / "maps").mkdir()
    (garden / "maps" / "00-demo.md").write_text("# 00. Demo\n\n- **작성일**: `2026-11-22`\n", encoding="utf-8")
    (garden / "ref").mkdir()
    (garden / "ref" / "README.md").write_text(
        "---\n"
        "doc_type: reference\n"
        "title: demo-ref\n"
        "status: active\n"
        "created_date: '2026-12-10'\n"
        "updated_date: '2026-12-10'\n"
        "---\n\n"
        "# Ref\n\n"
        "## 1. Index\n\n"
        "| ID | Source |\n"
        "| :---: | :--- |\n"
        "| R1 | Demo |\n",
        encoding="utf-8",
    )
    (garden / "badges").mkdir()
    (garden / "badges" / "repos.svg").write_text("<svg/>\n", encoding="utf-8")
    (garden / "WORKSPACE_TREE_MAP.md").write_text("# Atlas\n", encoding="utf-8")
    (garden / "GITHUB_PROFILE_README.md").write_text("# Profile\n", encoding="utf-8")
    (garden / "README.md").write_text(
        "# Garden\n\n"
        "## Snapshot\n\n"
        "<!-- AUTO:BEGIN README_LIVE_SNAPSHOT -->\n<!-- AUTO:END README_LIVE_SNAPSHOT -->\n\n"
        "## Maps\n\n"
        "<!-- AUTO:BEGIN README_MAPS_TABLE -->\n<!-- AUTO:END README_MAPS_TABLE -->\n\n"
        "## Inventory\n\n"
        "<!-- AUTO:BEGIN README_GARDEN_INVENTORY -->\n<!-- AUTO:END README_GARDEN_INVENTORY -->\n",
        encoding="utf-8",
    )
    (garden / "PROJECT_LIMITS_AND_IDEAS.md").write_text(
        "# Limits\n\n## Section\n\n### Metrics\n\n"
        "<!-- AUTO:BEGIN METRICS_SNAPSHOT -->\n<!-- AUTO:END METRICS_SNAPSHOT -->\n",
        encoding="utf-8",
    )
    (garden / "CLAUDE_HANDOFF.md").write_text(
        "# Handoff\n\n## Status\n\n"
        "<!-- AUTO:BEGIN HANDOFF_LIVE_STATUS -->\n<!-- AUTO:END HANDOFF_LIVE_STATUS -->\n",
        encoding="utf-8",
    )
    _git(garden, ["add", "-A"])
    _git(
        garden,
        ["commit", "-q", "-m", "docs: wire markers"],
        {"GIT_AUTHOR_DATE": "2026-12-10T10:35:00+09:00", "GIT_COMMITTER_DATE": "2026-12-10T10:35:00+09:00"},
    )
    return ws, cd, hooks, garden


class TestDeterminismRegressions(unittest.TestCase):
    """Regression suite guaranteeing consistent behavior across time, commits, and timezones."""

    def test_fixed_point_post_commit_sync_then_commit_then_check_passes(self) -> None:
        """Committing docs(sync): must NOT cause marker drift; real commits MUST trigger drift."""
        with tempfile.TemporaryDirectory() as tmp:
            ws, cd, hooks, garden = _build_full_fixture(pathlib.Path(tmp))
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

            with redirect_stdout(io.StringIO()):
                self.assertEqual(garden_main(["sync", *common]), 0)

            # Commit synced docs & generated badges with docs(sync): even at a later timestamp
            _git(garden, ["add", "README.md", "PROJECT_LIMITS_AND_IDEAS.md", "CLAUDE_HANDOFF.md", "badges/"])
            _git(
                garden,
                ["commit", "-q", "-m", "docs(sync): publish deterministic snapshot"],
                {"GIT_AUTHOR_DATE": "2026-12-10T12:00:00+09:00", "GIT_COMMITTER_DATE": "2026-12-10T12:00:00+09:00"},
            )

            # Fixed-point invariant: check MUST still pass with exit 0 right after docs(sync): commit!
            out_post = io.StringIO()
            with redirect_stdout(out_post):
                rc_post = garden_main(["check", *common, "--strict-upstream"])
            self.assertEqual(rc_post, 0, msg=out_post.getvalue())
            self.assertIn("9 passed, 0 warned, 0 failed", out_post.getvalue())

            # Uncommitted WIP files or uncommitted drafts in a sibling repo MUST NOT break garden check!
            factory = ws / "coralstay-software-factory"
            (factory / "uncommitted_wip.txt").write_text("wip\n", encoding="utf-8")
            (factory / "backlog" / "drafts" / "draft-99 - uncommitted.md").write_text("# WIP\n", encoding="utf-8")
            out_dirty = io.StringIO()
            with redirect_stdout(out_dirty):
                self.assertEqual(garden_main(["check", *common, "--strict-upstream"]), 0, msg=out_dirty.getvalue())
            (factory / "uncommitted_wip.txt").unlink()
            (factory / "backlog" / "drafts" / "draft-99 - uncommitted.md").unlink()

            # Now make a REAL non-sync commit -> check MUST detect drift immediately (exit 1)
            (garden / "new_feature.txt").write_text("real work\n", encoding="utf-8")
            _git(garden, ["add", "new_feature.txt"])
            _git(
                garden,
                ["commit", "-q", "-m", "feat: real code change"],
                {"GIT_AUTHOR_DATE": "2026-12-10T13:00:00+09:00", "GIT_COMMITTER_DATE": "2026-12-10T13:00:00+09:00"},
            )
            out_drift = io.StringIO()
            with redirect_stdout(out_drift):
                rc_drift = garden_main(["check", *common, "--strict-upstream"])
            self.assertEqual(rc_drift, 1)
            self.assertIn("[FAIL] markers.drift", out_drift.getvalue())

            # Re-sync + commit docs(sync): -> check MUST pass again (exit 0)
            with redirect_stdout(io.StringIO()):
                self.assertEqual(garden_main(["sync", *common]), 0)
            _git(garden, ["add", "README.md", "PROJECT_LIMITS_AND_IDEAS.md", "CLAUDE_HANDOFF.md", "badges/"])
            _git(
                garden,
                ["commit", "-q", "-m", "docs(sync): refresh after real feature"],
                {"GIT_AUTHOR_DATE": "2026-12-10T13:05:00+09:00", "GIT_COMMITTER_DATE": "2026-12-10T13:05:00+09:00"},
            )
            out_post2 = io.StringIO()
            with redirect_stdout(out_post2):
                self.assertEqual(garden_main(["check", *common, "--strict-upstream"]), 0, msg=out_post2.getvalue())

    def test_thirty_one_consecutive_sync_commits_preserve_fixed_point(self) -> None:
        """Over 30 consecutive docs(sync): commits must never fall back to wall-clock time."""
        with tempfile.TemporaryDirectory() as tmp:
            ws, cd, hooks, garden = _build_full_fixture(pathlib.Path(tmp))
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
            with redirect_stdout(io.StringIO()):
                self.assertEqual(garden_main(["sync", *common]), 0)
            _git(garden, ["add", "README.md", "PROJECT_LIMITS_AND_IDEAS.md", "CLAUDE_HANDOFF.md", "badges/"])
            _git(
                garden,
                ["commit", "-q", "-m", "docs(sync): initial sync"],
                {"GIT_AUTHOR_DATE": "2026-12-10T12:00:00+09:00", "GIT_COMMITTER_DATE": "2026-12-10T12:00:00+09:00"},
            )
            # Add 31 consecutive empty docs(sync): commits at future dates
            for i in range(1, 32):
                iso = f"2026-12-11T00:{i:02d}:00+09:00"
                _git(
                    garden,
                    ["commit", "-q", "--allow-empty", "-m", f"docs(sync): repeat #{i}"],
                    {"GIT_AUTHOR_DATE": iso, "GIT_COMMITTER_DATE": iso},
                )
            out_chk = io.StringIO()
            with redirect_stdout(out_chk):
                rc = garden_main(["check", *common, "--strict-upstream"])
            self.assertEqual(rc, 0, msg=out_chk.getvalue())

    def test_cross_timezone_byte_exact_determinism(self) -> None:
        """Running under TZ=UTC, TZ=Asia/Seoul, and TZ=America/Los_Angeles must yield identical bytes."""
        with tempfile.TemporaryDirectory() as tmp:
            ws, cd, hooks, garden = _build_full_fixture(pathlib.Path(tmp))
            cmd_report_json = [
                sys.executable,
                "-m",
                "garden",
                "report",
                "--garden-dir",
                str(garden),
                "--workspace",
                str(ws),
                "--central-docs",
                str(cd),
                "--hooks-dir",
                str(hooks),
                "--format",
                "json",
            ]
            cmd_report_md = [*cmd_report_json[:-1], "markdown"]

            json_outputs: list[str] = []
            md_outputs: list[str] = []
            for tz in ("UTC", "Asia/Seoul", "America/Los_Angeles"):
                env = dict(os.environ)
                env["TZ"] = tz
                env["PYTHONPATH"] = str(REPO_ROOT)
                res_j = subprocess.run(cmd_report_json, text=True, capture_output=True, check=True, env=env)
                res_m = subprocess.run(cmd_report_md, text=True, capture_output=True, check=True, env=env)
                json_outputs.append(res_j.stdout)
                md_outputs.append(res_m.stdout)

            self.assertEqual(json_outputs[0], json_outputs[1])
            self.assertEqual(json_outputs[0], json_outputs[2])
            self.assertEqual(md_outputs[0], md_outputs[1])
            self.assertEqual(md_outputs[0], md_outputs[2])

    def test_point_in_time_replay_ignores_future_commits_and_future_hook_logs(self) -> None:
        """Adding future git commits and future hook JSONL events must not alter an --as-of snapshot."""
        with tempfile.TemporaryDirectory() as tmp:
            ws, cd, hooks, _ = _build_full_fixture(pathlib.Path(tmp))
            argv = [
                "--workspace",
                str(ws),
                "--hooks-dir",
                str(hooks),
                "--central-docs",
                str(cd),
                "--no-siblings",
                "--as-of",
                "2026-12-10T12:00:00+09:00",
                "--format",
                "json",
            ]
            before_buf = io.StringIO()
            with redirect_stdout(before_buf):
                self.assertEqual(metrics_main(argv), 0)

            # Inject future git commit AND future hook receipt + future hook-blocks event
            factory = ws / "coralstay-software-factory"
            (factory / "future.txt").write_text("future\n", encoding="utf-8")
            _git(factory, ["add", "future.txt"])
            _git(
                factory,
                ["commit", "-q", "-m", "fix: future commit after cutoff"],
                {"GIT_AUTHOR_DATE": "2026-12-12T10:00:00+09:00", "GIT_COMMITTER_DATE": "2026-12-12T10:00:00+09:00"},
            )
            with (hooks / "nerf-receipts.jsonl").open("a", encoding="utf-8") as fh:
                fh.write(
                    json.dumps(
                        {"event": "PostToolUseFailure", "tool_name": "Edit", "timestamp": "2026-12-12T10:00:00+09:00"}
                    )
                    + "\n"
                )
            pdir = hooks / "pipeline"
            pdir.mkdir(exist_ok=True)
            (pdir / "future_sess.json").write_text(
                json.dumps(
                    {
                        "updated_at": "2026-12-12T10:00:00+09:00",
                        "project_edit_count": 5,
                        "edited_before_plan": True,
                        "draft_create_count": 10,
                        "draft_promote_count": 1,
                    }
                ),
                encoding="utf-8",
            )

            after_buf = io.StringIO()
            with redirect_stdout(after_buf):
                self.assertEqual(metrics_main(argv), 0)

            self.assertEqual(before_buf.getvalue(), after_buf.getvalue())

    def test_deterministic_tie_breaking_and_natural_draft_order(self) -> None:
        """Tie-breaking in top_failed_tools and draft ordering must be independent of input order."""
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            h1, h2 = root / "h1", root / "h2"
            h1.mkdir()
            h2.mkdir()
            recs = [
                {"event": "PostToolUseFailure", "tool_name": "Read", "timestamp": "2026-12-01T00:00:00Z"},
                {"event": "PostToolUseFailure", "tool_name": "Edit", "timestamp": "2026-12-01T00:01:00Z"},
                {"event": "PostToolUseFailure", "tool_name": "Bash", "timestamp": "2026-12-01T00:02:00Z"},
            ]
            (h1 / "nerf-receipts.jsonl").write_text("\n".join(json.dumps(r) for r in recs) + "\n", encoding="utf-8")
            (h2 / "nerf-receipts.jsonl").write_text(
                "\n".join(json.dumps(r) for r in reversed(recs)) + "\n", encoding="utf-8"
            )
            as_of = datetime.datetime(2026, 12, 10, 0, 0, tzinfo=datetime.timezone.utc)
            m1 = collect_hooks_pillar(h1, as_of=as_of)
            m2 = collect_hooks_pillar(h2, as_of=as_of)
            self.assertEqual(m1.top_failed_tools, (("Bash", 1), ("Edit", 1), ("Read", 1)))
            self.assertEqual(m1.top_failed_tools, m2.top_failed_tools)

            ws, _, _, garden = _build_full_fixture(root / "fx")
            cat = collect_garden_catalog(garden, ws)
            self.assertEqual(cat.handoff_states[0].drafts, ("DRAFT-1", "DRAFT-2", "DRAFT-9", "DRAFT-10"))

    def test_strict_read_only_on_upstream_workspace_and_central_docs(self) -> None:
        """sync, check, and report must never mutate a single byte in ~/githubs or ~/central-docs."""
        with tempfile.TemporaryDirectory() as tmp:
            ws, cd, hooks, garden = _build_full_fixture(pathlib.Path(tmp))
            ws_before = _hash_tree(ws)
            cd_before = _hash_tree(cd)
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
            for subcmd in ("sync", "check", "report"):
                with redirect_stdout(io.StringIO()):
                    self.assertEqual(garden_main([subcmd, *common]), 0)
            self.assertEqual(ws_before, _hash_tree(ws))
            self.assertEqual(cd_before, _hash_tree(cd))

    def test_unified_garden_sync_script_idempotency_and_cross_tz_gate(self) -> None:
        """scripts/garden-sync.py must mirror profile, prove 2-pass idempotency, and pass TZ-invariant check."""
        with tempfile.TemporaryDirectory() as tmp:
            ws, cd, hooks, garden = _build_full_fixture(pathlib.Path(tmp))
            # Drift upstream profile README to prove script mirrors it automatically
            (ws / ".github-profile" / "README.md").write_text("# Profile Updated v2\n", encoding="utf-8")
            script = REPO_ROOT / "scripts" / "garden-sync.py"
            base_cmd = [
                sys.executable,
                str(script),
                "--garden-dir",
                str(garden),
                "--workspace",
                str(ws),
                "--central-docs",
                str(cd),
                "--hooks-dir",
                str(hooks),
                "--skip-tests",
            ]
            res = subprocess.run(base_cmd, text=True, capture_output=True, check=False)
            self.assertEqual(res.returncode, 0, msg=res.stdout + "\n" + res.stderr)
            self.assertIn("[2/5 idempotency pass-2] exit=0", res.stdout)
            self.assertIn("0 files changed", res.stdout)
            self.assertIn("TZ-invariance verified", res.stdout)
            self.assertIn("ALL STAGES PASSED (exit 0)", res.stdout)
            self.assertEqual((garden / "GITHUB_PROFILE_README.md").read_text(encoding="utf-8"), "# Profile Updated v2\n")

            res_chk = subprocess.run([*base_cmd, "--check-only"], text=True, capture_output=True, check=False)
            self.assertEqual(res_chk.returncode, 0, msg=res_chk.stdout + "\n" + res_chk.stderr)

    def test_source_header_4_sections_present_on_all_python_files(self) -> None:
        """Every Python file under root, metrics/, garden/, scripts/, and tests/ must declare YAML header and 4 sections."""
        py_files: list[pathlib.Path] = sorted(
            fp for fp in REPO_ROOT.glob("*.py") if fp.is_file()
        )
        for folder in ("metrics", "garden", "stack", "scripts", "tests"):
            for fp in sorted((REPO_ROOT / folder).rglob("*.py")):
                if "__pycache__" not in fp.parts:
                    py_files.append(fp)
        self.assertGreaterEqual(len(py_files), 20)
        for fp in py_files:
            head = "\n".join(fp.read_text(encoding="utf-8").splitlines()[:30])
            for marker in ("# ---", "# [왜]", "# [동작]", "# [확인]", "# [한계]"):
                self.assertIn(marker, head, msg=f"{fp.relative_to(REPO_ROOT)} missing `{marker}`")

    def test_pyproject_toml_pep621_metadata_and_pep_reference_present(self) -> None:
        """PEP 517/518/621 pyproject.toml and ref/PEP_REFERENCE.md must exist with consistent version."""
        from garden import __version__ as garden_ver
        from metrics import __version__ as metrics_ver

        pyproject = (REPO_ROOT / "pyproject.toml").read_text(encoding="utf-8")
        self.assertIn("[build-system]", pyproject)
        self.assertIn("[project]", pyproject)
        self.assertIn(f'version = "{garden_ver}"', pyproject)
        self.assertEqual(garden_ver, metrics_ver)
        self.assertIn('requires-python = ">=3.9"', pyproject)
        self.assertIn('garden = "garden.cli:main"', pyproject)
        self.assertTrue((REPO_ROOT / "ref" / "PEP_REFERENCE.md").is_file())

    def test_baseline_snapshot_contains_no_local_user_paths(self) -> None:
        """Committed snapshots/baseline.json (if present) must be valid GardenBundle JSON without /Users/ paths."""
        from garden.cli import GardenBundle

        baseline = REPO_ROOT / "snapshots" / "baseline.json"
        if not baseline.is_file():
            return
        raw_text = baseline.read_text(encoding="utf-8")
        self.assertNotIn("/Users/", raw_text)
        bundle = GardenBundle.from_dict(json.loads(raw_text))
        self.assertEqual(bundle.schema_version, "1.0.0")


if __name__ == "__main__":
    unittest.main()
