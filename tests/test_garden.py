# ---
# title: test-garden
# description: garden 패키지(catalog·markers·checker·cli) 결정론적 동기화·멱등성·게이트 검증 단위 테스트
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-11'
# updated_date: '2026-12-11'
# ---
# [왜] 마커 패치 멱등성·로컬 경로 린트·링크 검증·미러 SHA-256·스냅샷 재생이 회귀 없이 동작함을 격리 픽스처로 보장한다.
# [동작] 입력: 임시 githubs·central-docs·garden 디렉터리 픽스처 → 처리: sync 2회 멱등성·check PASS/FAIL·스냅샷 라운드트립 검증 → 출력: unittest PASS/FAIL.
# [확인] python3 -m unittest discover -s tests -v 전수 통과로 확인.
# [한계] 실제 로컬 ~/githubs 통합 검증은 별도 실환경 sync/check 실행으로 확인한다.
"""Deterministic unit and integration tests for the garden sync/check/report package."""

from __future__ import annotations

import io
import json
import os
import pathlib
import subprocess
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout

from garden.catalog import collect_garden_catalog
from garden.cli import main
from garden.markers import MarkerError, find_marker_ids, patch_markers


def _init_git(repo_dir: pathlib.Path, commits: list[tuple[str, str]]) -> None:
    repo_dir.mkdir(parents=True, exist_ok=True)
    subprocess.run(["git", "-C", str(repo_dir), "init", "-q"], check=True)
    subprocess.run(["git", "-C", str(repo_dir), "config", "user.name", "tester"], check=True)
    subprocess.run(["git", "-C", str(repo_dir), "config", "user.email", "tester@example.com"], check=True)
    subprocess.run(["git", "-C", str(repo_dir), "config", "commit.gpgsign", "false"], check=True)
    for idx, (iso, msg) in enumerate(commits):
        fp = repo_dir / f"f{idx}.txt"
        fp.write_text(f"v{idx}\n", encoding="utf-8")
        subprocess.run(["git", "-C", str(repo_dir), "add", fp.name], check=True)
        env = dict(os.environ)
        env["GIT_AUTHOR_DATE"] = iso
        env["GIT_COMMITTER_DATE"] = iso
        subprocess.run(["git", "-C", str(repo_dir), "commit", "-q", "-m", msg], check=True, env=env)


def _create_fixture(root: pathlib.Path) -> tuple[pathlib.Path, pathlib.Path, pathlib.Path, pathlib.Path]:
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
        "rg\tbrew\tripgrep\n"
        "git\tprereq\txcode-clt\n",
        encoding="utf-8",
    )
    _init_git(ws / ".github-profile", [("2026-12-10T10:00:00Z", "docs: profile")])
    (ws / ".github-profile" / "README.md").write_text("# Profile\n", encoding="utf-8")

    _init_git(ws / "coralstay-software-factory", [("2026-12-10T11:00:00Z", "feat: draft")])
    drafts = ws / "coralstay-software-factory" / "backlog" / "drafts"
    drafts.mkdir(parents=True)
    (drafts / "draft-1 - sample-draft.md").write_text("# Draft 1\n", encoding="utf-8")
    (drafts / "draft-99 - ignored.md.bak").write_text("MUST NOT BE READ\n", encoding="utf-8")

    bin_dir = ws / "bin"
    bin_dir.mkdir()
    target = ws / "dummy_tool"
    target.write_text("#!/bin/sh\n", encoding="utf-8")
    (bin_dir / "central-docs").symlink_to(target)

    # Central-docs MANIFEST.json
    cd.mkdir()
    (cd / "MANIFEST.json").write_text(
        json.dumps(
            {
                "generated_at": "2026-12-10T12:00:00+00:00",
                "total_count": 2,
                "decision_digest_count": 1,
                "extracted_prompt_count": 123,
                "preserved_prompt_count": 4,
                "trajectory_session_count": 2,
                "trajectory_event_count": 50,
                "git_commit_count": 10,
                "redaction_stats": {"LOCAL_HOST_USER": 5},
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

    # Garden repo
    garden.mkdir()
    (garden / "maps").mkdir()
    (garden / "maps" / "00-demo.md").write_text(
        "# 00. 데모 맵\n\n- **작성일**: `2026-11-22`\n",
        encoding="utf-8",
    )
    (garden / "maps" / "99-ignored.md.bak").write_text("BAK\n", encoding="utf-8")
    (garden / "2026-12-10-demo-note.md").write_text("# 데모 노트\n", encoding="utf-8")
    (garden / "ref").mkdir()
    (garden / "ref" / "README.md").write_text("# Ref\n", encoding="utf-8")
    (garden / "badges").mkdir()
    (garden / "badges" / "repos.svg").write_text("<svg/>\n", encoding="utf-8")
    (garden / "WORKSPACE_TREE_MAP.md").write_text("# Atlas\n", encoding="utf-8")
    (garden / "GITHUB_PROFILE_README.md").write_text("# Profile\n", encoding="utf-8")

    (garden / "README.md").write_text(
        "# Garden\n\n"
        "<!-- AUTO:BEGIN README_LIVE_SNAPSHOT -->\nstale\n<!-- AUTO:END README_LIVE_SNAPSHOT -->\n\n"
        "<!-- AUTO:BEGIN README_MAPS_TABLE -->\nstale\n<!-- AUTO:END README_MAPS_TABLE -->\n\n"
        "<!-- AUTO:BEGIN README_GARDEN_INVENTORY -->\nstale\n<!-- AUTO:END README_GARDEN_INVENTORY -->\n",
        encoding="utf-8",
    )
    (garden / "PROJECT_LIMITS_AND_IDEAS.md").write_text(
        "# Limits\n\n"
        "수기 해석 문장은 그대로 유지되어야 한다.\n\n"
        "<!-- AUTO:BEGIN METRICS_SNAPSHOT -->\nstale\n<!-- AUTO:END METRICS_SNAPSHOT -->\n",
        encoding="utf-8",
    )
    (garden / "CLAUDE_HANDOFF.md").write_text(
        "# Handoff\n\n"
        "<!-- AUTO:BEGIN HANDOFF_LIVE_STATUS -->\nstale\n<!-- AUTO:END HANDOFF_LIVE_STATUS -->\n",
        encoding="utf-8",
    )
    return ws, cd, hooks, garden


class TestMarkerEngine(unittest.TestCase):
    """Pure marker parser & patcher contract tests."""

    def test_patch_preserves_outer_prose_and_validates_errors(self) -> None:
        src = "Header prose\n<!-- AUTO:BEGIN A -->\nold\n<!-- AUTO:END A -->\nFooter prose\n"
        self.assertEqual(find_marker_ids(src), ("A",))
        updated, patched = patch_markers(src, {"A": "new line 1\nnew line 2"})
        self.assertEqual(patched, ("A",))
        self.assertIn("Header prose\n<!-- AUTO:BEGIN A -->\nnew line 1\nnew line 2\n<!-- AUTO:END A -->\nFooter prose\n", updated)

        # Idempotent second run
        updated2, _ = patch_markers(updated, {"A": "new line 1\nnew line 2"})
        self.assertEqual(updated2, updated)

        # Malformed marker detection
        with self.assertRaises(MarkerError):
            find_marker_ids("<!-- AUTO:BEGIN A -->\n<!-- AUTO:BEGIN B -->\n<!-- AUTO:END B -->\n<!-- AUTO:END A -->\n")
        with self.assertRaises(MarkerError):
            find_marker_ids("<!-- AUTO:BEGIN A -->\n<!-- AUTO:END B -->\n")
        with self.assertRaises(MarkerError):
            find_marker_ids("<!-- AUTO:BEGIN A -->\n")
        with self.assertRaises(MarkerError):
            find_marker_ids("<!-- AUTO:BEGIN A -->\n<!-- AUTO:END A -->\n<!-- AUTO:BEGIN A -->\n<!-- AUTO:END A -->\n")


class TestGardenPipeline(unittest.TestCase):
    """End-to-end deterministic sync, check, snapshot replay, and lint gate tests."""

    def test_sync_idempotency_check_pass_and_snapshot_replay(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            ws, cd, hooks, garden = _create_fixture(root)
            snap_file = root / "bundle.json"

            # Verify .bak files are excluded by catalog
            cat = collect_garden_catalog(garden, ws)
            self.assertEqual(len(cat.maps), 1)
            self.assertEqual(cat.handoff_states[0].drafts, ("DRAFT-1",))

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

            # Before sync, check must FAIL due to stale markers
            out_pre = io.StringIO()
            with redirect_stdout(out_pre):
                rc_pre = main(["check", *common])
            self.assertEqual(rc_pre, 1)
            self.assertIn("[FAIL] markers.drift", out_pre.getvalue())

            # First sync updates all 3 managed docs and writes canonical snapshot
            out_s1 = io.StringIO()
            with redirect_stdout(out_s1):
                rc_s1 = main(["sync", *common, "--write-snapshot", str(snap_file)])
            self.assertEqual(rc_s1, 0)
            self.assertIn("README.md", out_s1.getvalue())
            self.assertIn("PROJECT_LIMITS_AND_IDEAS.md", out_s1.getvalue())
            self.assertIn("CLAUDE_HANDOFF.md", out_s1.getvalue())
            self.assertIn("수기 해석 문장은 그대로 유지되어야 한다.", (garden / "PROJECT_LIMITS_AND_IDEAS.md").read_text(encoding="utf-8"))

            # Second sync MUST change 0 files (true idempotency without --as-of!)
            out_s2 = io.StringIO()
            with redirect_stdout(out_s2):
                rc_s2 = main(["sync", *common])
            self.assertEqual(rc_s2, 0)
            self.assertIn("0 files changed", out_s2.getvalue())

            # Live check MUST pass (exit 0)
            out_chk = io.StringIO()
            with redirect_stdout(out_chk):
                rc_chk = main(["check", *common, "--format", "json"])
            self.assertEqual(rc_chk, 0)
            chk_data = json.loads(out_chk.getvalue())
            self.assertEqual(chk_data["exit_code"], 0)

            # Offline replay from saved snapshot produces identical report & passes check
            rep_live, rep_snap = io.StringIO(), io.StringIO()
            with redirect_stdout(rep_live):
                self.assertEqual(main(["report", *common, "--format", "markdown"]), 0)
            with redirect_stdout(rep_snap):
                self.assertEqual(main(["report", "--garden-dir", str(garden), "--from-snapshot", str(snap_file), "--format", "markdown"]), 0)
            self.assertEqual(rep_live.getvalue(), rep_snap.getvalue())

            chk_snap = io.StringIO()
            with redirect_stdout(chk_snap):
                self.assertEqual(main(["check", "--garden-dir", str(garden), "--from-snapshot", str(snap_file)]), 0)

    def test_check_catches_abs_path_broken_link_mirror_drift_and_strict_upstream(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            ws, cd, hooks, garden = _create_fixture(root)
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
                self.assertEqual(main(["sync", *common]), 0)

            # Inject violations: local abs path, broken relative link, profile mirror mismatch, upstream warning
            (garden / "ref" / "README.md").write_text(
                "# Ref\n[bad](file:///Users/alice/secret.md)\n[missing](./does-not-exist.md)\n",
                encoding="utf-8",
            )
            (garden / "GITHUB_PROFILE_README.md").write_text("# Drifted Profile\n", encoding="utf-8")
            manifest = json.loads((cd / "MANIFEST.json").read_text(encoding="utf-8"))
            manifest["audit_warnings"] = ["unclassified 1"]
            (cd / "MANIFEST.json").write_text(json.dumps(manifest), encoding="utf-8")

            out = io.StringIO()
            with redirect_stdout(out):
                rc = main(["check", *common, "--strict-upstream"])
            self.assertEqual(rc, 1)
            text = out.getvalue()
            self.assertIn("[FAIL] lint.local_absolute_paths", text)
            self.assertIn("[FAIL] lint.relative_links", text)
            self.assertIn("[FAIL] mirror.profile_readme", text)
            self.assertIn("[FAIL] upstream.central_docs_health", text)

            # Invalid CLI args return 2
            with redirect_stderr(io.StringIO()):
                self.assertEqual(main(["check", "--short-days", "0"]), 2)


if __name__ == "__main__":
    unittest.main()
