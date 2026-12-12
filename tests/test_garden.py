# ---
# title: test-garden
# description: garden 패키지(catalog·markers·checker·cli) 결정론적 동기화·멱등성·게이트 검증 단위 테스트
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-11'
# updated_date: '2026-12-12'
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
    cfg = [
        "-c",
        "user.name=tester",
        "-c",
        "user.email=tester@example.com",
        "-c",
        "commit.gpgsign=false",
        "-c",
        "core.hooksPath=/dev/null",
    ]
    for idx, (iso, msg) in enumerate(commits):
        fp = repo_dir / f"f{idx}.txt"
        fp.write_text(f"v{idx}\n", encoding="utf-8")
        subprocess.run(["git", "-C", str(repo_dir), "add", fp.name], check=True)
        env = dict(os.environ)
        env["GIT_AUTHOR_DATE"] = iso
        env["GIT_COMMITTER_DATE"] = iso
        subprocess.run(["git", "-C", str(repo_dir), *cfg, "commit", "-q", "-m", msg], check=True, env=env)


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
    subprocess.run(["git", "-C", str(ws / ".github-profile"), "add", "README.md"], check=True)
    env_p = dict(os.environ)
    env_p["GIT_AUTHOR_DATE"] = "2026-12-10T10:05:00Z"
    env_p["GIT_COMMITTER_DATE"] = "2026-12-10T10:05:00Z"
    git_cfg = [
        "-c",
        "user.name=tester",
        "-c",
        "user.email=tester@example.com",
        "-c",
        "commit.gpgsign=false",
        "-c",
        "core.hooksPath=/dev/null",
    ]
    subprocess.run(
        ["git", "-C", str(ws / ".github-profile"), *git_cfg, "commit", "-q", "-m", "docs: add profile"],
        check=True,
        env=env_p,
    )

    _init_git(ws / "coralstay-software-factory", [("2026-12-10T11:00:00Z", "feat: draft")])
    drafts = ws / "coralstay-software-factory" / "backlog" / "drafts"
    drafts.mkdir(parents=True)
    (drafts / "draft-1 - sample-draft.md").write_text("# Draft 1\n", encoding="utf-8")
    (drafts / "draft-99 - ignored.md.bak").write_text("MUST NOT BE READ\n", encoding="utf-8")
    subprocess.run(["git", "-C", str(ws / "coralstay-software-factory"), "add", "-A"], check=True)
    env_f = dict(os.environ)
    env_f["GIT_AUTHOR_DATE"] = "2026-12-10T11:05:00Z"
    env_f["GIT_COMMITTER_DATE"] = "2026-12-10T11:05:00Z"
    subprocess.run(
        ["git", "-C", str(ws / "coralstay-software-factory"), *git_cfg, "commit", "-q", "-m", "docs: add draft 1"],
        check=True,
        env=env_f,
    )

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
    (garden / "ref" / "README.md").write_text(
        "---\n"
        "doc_type: reference\n"
        "title: demo-ref\n"
        "status: active\n"
        "created_date: '2026-12-10'\n"
        "updated_date: '2026-12-10'\n"
        "---\n\n"
        "# Ref\n\n"
        "## 1. Sources\n\n"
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
        "<!-- AUTO:BEGIN README_LIVE_SNAPSHOT -->\nstale\n<!-- AUTO:END README_LIVE_SNAPSHOT -->\n\n"
        "## Maps\n\n"
        "<!-- AUTO:BEGIN README_MAPS_TABLE -->\nstale\n<!-- AUTO:END README_MAPS_TABLE -->\n\n"
        "## Inventory\n\n"
        "<!-- AUTO:BEGIN README_GARDEN_INVENTORY -->\nstale\n<!-- AUTO:END README_GARDEN_INVENTORY -->\n",
        encoding="utf-8",
    )
    (garden / "PROJECT_LIMITS_AND_IDEAS.md").write_text(
        "# Limits\n\n"
        "## Overview\n\n"
        "수기 해석 문장은 그대로 유지되어야 한다.\n\n"
        "### Live Metrics\n\n"
        "<!-- AUTO:BEGIN METRICS_SNAPSHOT -->\nstale\n<!-- AUTO:END METRICS_SNAPSHOT -->\n",
        encoding="utf-8",
    )
    (garden / "CLAUDE_HANDOFF.md").write_text(
        "# Handoff\n\n"
        "## Status\n\n"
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

    def test_ignores_fenced_markers_and_preserves_trailing_newline_and_crlf(self) -> None:
        src = (
            "```markdown\n"
            "<!-- AUTO:BEGIN FAKE_IN_FENCE -->\n"
            "example\n"
            "<!-- AUTO:END FAKE_IN_FENCE -->\n"
            "```\n"
            "> ~~~md\n"
            "> <!-- AUTO:BEGIN FAKE_IN_QUOTE -->\n"
            "> ~~~\n"
            "<!-- AUTO:BEGIN REAL -->\nold\n<!-- AUTO:END REAL -->"
        )
        self.assertEqual(find_marker_ids(src), ("REAL",))
        updated, patched = patch_markers(src, {"REAL": "fresh"})
        self.assertEqual(patched, ("REAL",))
        self.assertFalse(updated.endswith("\n"))
        self.assertIn("<!-- AUTO:BEGIN FAKE_IN_FENCE -->", updated)
        self.assertIn("<!-- AUTO:BEGIN REAL -->\nfresh\n<!-- AUTO:END REAL -->", updated)

        # CRLF preserved
        crlf_src = "Top\r\n<!-- AUTO:BEGIN A -->\r\nold\r\n<!-- AUTO:END A -->\r\nEnd\r\n"
        crlf_out, _ = patch_markers(crlf_src, {"A": "line1\nline2"})
        self.assertEqual(crlf_out, "Top\r\n<!-- AUTO:BEGIN A -->\r\nline1\r\nline2\r\n<!-- AUTO:END A -->\r\nEnd\r\n")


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

            # JSON snapshot written during sync must also equal post-sync live JSON (no stale line counts!)
            json_live, json_snap = io.StringIO(), io.StringIO()
            with redirect_stdout(json_live):
                self.assertEqual(main(["report", *common, "--format", "json"]), 0)
            with redirect_stdout(json_snap):
                self.assertEqual(main(["report", "--garden-dir", str(garden), "--from-snapshot", str(snap_file), "--format", "json"]), 0)
            self.assertEqual(json_live.getvalue(), json_snap.getvalue())

            # Embedded metrics in PROJECT_LIMITS_AND_IDEAS.md use H4/H5 headings, and HANDOFF omits volatile dirty_files
            limits_text = (garden / "PROJECT_LIMITS_AND_IDEAS.md").read_text(encoding="utf-8")
            self.assertIn("#### 3대 에이전틱 관측 실측 스냅샷", limits_text)
            self.assertIn("\n##### 기둥 A", limits_text)
            handoff_text = (garden / "CLAUDE_HANDOFF.md").read_text(encoding="utf-8")
            self.assertNotIn("로컬 변경:", handoff_text)

            chk_snap = io.StringIO()
            with redirect_stdout(chk_snap):
                self.assertEqual(main(["check", "--garden-dir", str(garden), "--from-snapshot", str(snap_file)]), 0)

    def test_sync_mirrors_profile_readme_and_respects_no_profile_mirror(self) -> None:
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
            # Upstream profile README updates to new content
            new_profile = "# Coralstay Updated Profile\n- `bin/` 51 tools\n"
            (ws / ".github-profile" / "README.md").write_text(new_profile, encoding="utf-8")

            # With --no-profile-mirror, GITHUB_PROFILE_README.md stays stale
            with redirect_stdout(io.StringIO()):
                self.assertEqual(main(["sync", *common, "--no-profile-mirror"]), 0)
            self.assertEqual((garden / "GITHUB_PROFILE_README.md").read_text(encoding="utf-8"), "# Profile\n")

            # Default sync automatically mirrors upstream README into GITHUB_PROFILE_README.md
            out_sync = io.StringIO()
            with redirect_stdout(out_sync):
                self.assertEqual(main(["sync", *common]), 0)
            self.assertIn("GITHUB_PROFILE_README.md", out_sync.getvalue())
            self.assertEqual((garden / "GITHUB_PROFILE_README.md").read_text(encoding="utf-8"), new_profile)
            with redirect_stdout(io.StringIO()):
                self.assertEqual(main(["check", *common, "--strict-upstream"]), 0)

    def test_unknown_marker_corrupt_manifest_manifest_file_path_and_bad_args(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            ws, cd, hooks, garden = _create_fixture(root)
            # Passing MANIFEST.json file path directly (instead of dir) must still work
            common_file = [
                "--garden-dir",
                str(garden),
                "--workspace",
                str(ws),
                "--central-docs",
                str(cd / "MANIFEST.json"),
                "--hooks-dir",
                str(hooks),
            ]
            with redirect_stdout(io.StringIO()):
                self.assertEqual(main(["sync", *common_file]), 0)
            with redirect_stdout(io.StringIO()):
                self.assertEqual(main(["check", *common_file, "--strict-upstream"]), 0)

            # Unknown AUTO:BEGIN marker causes check FAIL
            (garden / "README.md").write_text(
                (garden / "README.md").read_text(encoding="utf-8")
                + "\n<!-- AUTO:BEGIN UNKNOWN_TYPO_ID -->\nfoo\n<!-- AUTO:END UNKNOWN_TYPO_ID -->\n",
                encoding="utf-8",
            )
            out_unk = io.StringIO()
            with redirect_stdout(out_unk):
                self.assertEqual(main(["check", *common_file]), 1)
            self.assertIn("[FAIL] markers.drift", out_unk.getvalue())
            self.assertIn("UNKNOWN_TYPO_ID", out_unk.getvalue())

            # Corrupt MANIFEST.json fails check EVEN WITHOUT --strict-upstream
            (cd / "MANIFEST.json").write_text("{corrupt-json", encoding="utf-8")
            out_corrupt = io.StringIO()
            with redirect_stdout(out_corrupt):
                self.assertEqual(main(["check", *common_file]), 1)
            self.assertIn("[FAIL] upstream.central_docs_health", out_corrupt.getvalue())

            # Non-dict --from-snapshot exits 1 cleanly
            bad_snap = root / "bad_snap.json"
            bad_snap.write_text("[]", encoding="utf-8")
            err_snap = io.StringIO()
            with redirect_stderr(err_snap):
                self.assertEqual(main(["check", "--garden-dir", str(garden), "--from-snapshot", str(bad_snap)]), 1)
            self.assertIn("error:", err_snap.getvalue())

            # Missing workspace without --local-only fails fast without mutating managed docs
            before_readme = (garden / "README.md").read_text(encoding="utf-8")
            err_ws = io.StringIO()
            with redirect_stderr(err_ws):
                self.assertEqual(
                    main(["sync", "--garden-dir", str(garden), "--workspace", str(root / "no-such-ws")]),
                    1,
                )
            self.assertIn("workspace SSOT not accessible", err_ws.getvalue())
            self.assertEqual((garden / "README.md").read_text(encoding="utf-8"), before_readme)

            # --short-days > --long-days returns 2
            with redirect_stderr(io.StringIO()):
                self.assertEqual(main(["check", "--short-days", "40", "--long-days", "30"]), 2)

    def test_checker_handles_fences_inline_code_complex_links_and_dynamic_dated_notes(self) -> None:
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
            (garden / "has space.md").write_text("# Space Doc\n", encoding="utf-8")
            with redirect_stdout(io.StringIO()):
                self.assertEqual(main(["sync", *common]), 0)

            # Valid markdown constructs that MUST NOT false-positive:
            # inline code, blockquoted fence, nested 4-backtick fence, <space link>, ?query#frag, valid nested badge
            (garden / "ref" / "README.md").write_text(
                "---\n"
                "doc_type: reference\n"
                "title: demo-ref\n"
                "status: active\n"
                "created_date: '2026-12-10'\n"
                "updated_date: '2026-12-10'\n"
                "---\n\n"
                "# Ref\n\n"
                "## 1. Examples\n\n"
                "| ID | Note |\n"
                "| :---: | :--- |\n"
                "| R1 | Demo |\n\n"
                "Inline code `/Users/alice/secret` and `[broken](./no-such.md)` are ignored.\n\n"
                "> ```sh\n"
                "> echo /Users/alice/in-quoted-fence\n"
                "> ```\n\n"
                "````markdown\n"
                "```sh\n"
                "/Users/alice/in-nested-fence\n"
                "```\n"
                "````\n\n"
                "[spaced](<../has space.md>)\n"
                "[query](../README.md?plain=1#top)\n"
                "[![badge](../badges/repos.svg)](../README.md)\n",
                encoding="utf-8",
            )
            out_ok = io.StringIO()
            with redirect_stdout(out_ok):
                self.assertEqual(main(["check", *common, "--strict-upstream"]), 0, msg=out_ok.getvalue())

            # Violations in a newly added dated note (>= 2026-12-01) and ref/README.md:
            # bare /Users/alice, repo-escaping link, broken nested badge link, broken angle-bracket link
            (garden / "2026-12-15-new-decision.md").write_text(
                "# New Decision\n"
                "Bare path: /Users/alice\n"
                "[escape](../../../etc/hosts)\n"
                "[![badge](badges/repos.svg)](./missing-target.md)\n"
                "[missing spaced](<missing space.md>)\n",
                encoding="utf-8",
            )
            out_bad = io.StringIO()
            with redirect_stdout(out_bad):
                self.assertEqual(main(["check", *common]), 1)
            txt = out_bad.getvalue()
            self.assertIn("[FAIL] lint.markdown_schema", txt)
            self.assertIn("[FAIL] lint.local_absolute_paths", txt)
            self.assertIn("2026-12-15-new-decision.md", txt)
            self.assertIn("[FAIL] lint.relative_links", txt)
            self.assertIn("../../../etc/hosts", txt)
            self.assertIn("./missing-target.md", txt)
            self.assertIn("missing space.md", txt)

    def test_handoff_shows_newest_drafts_beyond_eight(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            ws, cd, hooks, garden = _create_fixture(root)
            drafts = ws / "coralstay-software-factory" / "backlog" / "drafts"
            for num in range(2, 13):
                (drafts / f"draft-{num} - item-{num}.md").write_text(f"# Draft {num}\n", encoding="utf-8")
            subprocess.run(["git", "-C", str(ws / "coralstay-software-factory"), "add", "-A"], check=True)
            env_f = dict(os.environ)
            env_f["GIT_AUTHOR_DATE"] = "2026-12-10T11:10:00Z"
            env_f["GIT_COMMITTER_DATE"] = "2026-12-10T11:10:00Z"
            subprocess.run(
                [
                    "git",
                    "-C",
                    str(ws / "coralstay-software-factory"),
                    "-c",
                    "user.name=tester",
                    "-c",
                    "user.email=tester@example.com",
                    "-c",
                    "commit.gpgsign=false",
                    "-c",
                    "core.hooksPath=/dev/null",
                    "commit",
                    "-q",
                    "-m",
                    "docs: add 12 drafts",
                ],
                check=True,
                env=env_f,
            )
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
            handoff = (garden / "CLAUDE_HANDOFF.md").read_text(encoding="utf-8")
            self.assertIn("DRAFT-12", handoff)
            self.assertIn("DRAFT-9", handoff)
            self.assertIn("초기 4건 외 최신", handoff)

    def test_badges_generation_drift_detection_and_no_badges_opt_out(self) -> None:
        from xml.etree import ElementTree

        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            ws, cd, hooks, garden = _create_fixture(root)
            (garden / "badges" / "runtime.svg").write_text("<svg>custom-static</svg>\n", encoding="utf-8")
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
            # --no-badges leaves repos.svg untouched and skips archive.svg creation
            with redirect_stdout(io.StringIO()):
                self.assertEqual(main(["sync", *common, "--no-badges"]), 0)
            self.assertEqual((garden / "badges" / "repos.svg").read_text(encoding="utf-8"), "<svg/>\n")
            self.assertFalse((garden / "badges" / "archive.svg").exists())

            # Default sync generates both managed SVG badges in 1 pass and leaves static runtime.svg intact
            out_s1 = io.StringIO()
            with redirect_stdout(out_s1):
                self.assertEqual(main(["sync", *common]), 0)
            self.assertIn("badges/repos.svg", out_s1.getvalue())
            self.assertIn("badges/archive.svg", out_s1.getvalue())
            self.assertEqual((garden / "badges" / "runtime.svg").read_text(encoding="utf-8"), "<svg>custom-static</svg>\n")

            # Valid XML and 2nd pass changes 0 files
            for rel in ("badges/repos.svg", "badges/archive.svg"):
                svg_text = (garden / rel).read_text(encoding="utf-8")
                ElementTree.fromstring(svg_text)
            out_s2 = io.StringIO()
            with redirect_stdout(out_s2):
                self.assertEqual(main(["sync", *common]), 0)
            self.assertIn("0 files changed", out_s2.getvalue())

            # Corrupting or drifting a managed badge causes check FAIL
            (garden / "badges" / "repos.svg").write_text("<svg>stale</svg>\n", encoding="utf-8")
            (garden / "badges" / "archive.svg").write_text("<not-valid-xml", encoding="utf-8")
            out_chk = io.StringIO()
            with redirect_stdout(out_chk):
                self.assertEqual(main(["check", *common]), 1)
            self.assertIn("[FAIL] badges.drift", out_chk.getvalue())
            self.assertIn("badges/repos.svg", out_chk.getvalue())
            self.assertIn("badges/archive.svg", out_chk.getvalue())

    def test_todo_index_sync_and_card_linting(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            ws, cd, hooks, garden = _create_fixture(root)
            todo_dir = garden / "todo"
            todo_dir.mkdir()
            (todo_dir / "README.md").write_text(
                "# Todo\n\n<!-- AUTO:BEGIN TODO_INDEX -->\nstale\n<!-- AUTO:END TODO_INDEX -->\n",
                encoding="utf-8",
            )
            (todo_dir / "001-sample.md").write_text(
                "---\n"
                "doc_type: todo\n"
                "id: TODO-001\n"
                "title: 샘플 과제\n"
                "status: open\n"
                "priority: high\n"
                "owner: antigravity\n"
                "target_repo: demo\n"
                "created_date: '2026-12-12'\n"
                "updated_date: '2026-12-12'\n"
                "---\n\n"
                "# 샘플\n\n"
                "[back](../README.md)\n\n"
                "## 1. Why\n\nwhy\n\n"
                "## 2. How\n\nhow\n\n"
                "## 3. Verify\n\nverify\n\n"
                "## 4. Limit\n\nlimit\n",
                encoding="utf-8",
            )
            (todo_dir / "999-ignored.md.bak").write_text("MUST NOT BE READ\n", encoding="utf-8")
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
            todo_idx = (todo_dir / "README.md").read_text(encoding="utf-8")
            self.assertIn("TODO-001", todo_idx)
            self.assertIn("샘플 과제", todo_idx)
            self.assertNotIn("999-ignored", todo_idx)
            self.assertIn("todo/README.md", (garden / "README.md").read_text(encoding="utf-8"))
            with redirect_stdout(io.StringIO()):
                self.assertEqual(main(["check", *common, "--strict-upstream"]), 0)

            # Broken link or /Users/ path in todo card MUST fail check
            (todo_dir / "001-sample.md").write_text(
                "---\nid: TODO-001\ntitle: 샘플 과제\nstatus: open\npriority: high\nowner: antigravity\n---\n"
                "# 샘플\nBad /Users/alice/secret and [broken](./nope.md)\n",
                encoding="utf-8",
            )
            out_bad = io.StringIO()
            with redirect_stdout(out_bad):
                self.assertEqual(main(["check", *common]), 1)
            self.assertIn("[FAIL] lint.local_absolute_paths", out_bad.getvalue())
            self.assertIn("[FAIL] lint.relative_links", out_bad.getvalue())
            self.assertIn("todo/001-sample.md", out_bad.getvalue())

    def test_diff_command_baseline_regression_and_missing_base(self) -> None:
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
            # Missing baseline returns exit 1 with actionable error
            err_miss = io.StringIO()
            with redirect_stderr(err_miss):
                self.assertEqual(main(["diff", *common]), 1)
            self.assertIn("baseline snapshot not found", err_miss.getvalue())
            self.assertIn("fix:", err_miss.getvalue())

            # Create baseline via sync --update-baseline
            with redirect_stdout(io.StringIO()):
                self.assertEqual(main(["sync", *common, "--update-baseline"]), 0)
            baseline = garden / "snapshots" / "baseline.json"
            self.assertTrue(baseline.is_file())

            # Diff against identical baseline -> UNCHANGED, exit 0
            out_same = io.StringIO()
            with redirect_stdout(out_same):
                self.assertEqual(main(["diff", *common, "--json", "--fail-on-regression"]), 0)
            same_data = json.loads(out_same.getvalue())
            self.assertEqual(same_data["verdict"], "UNCHANGED")
            self.assertFalse(same_data["has_changes"])

            # Mutate a target snapshot with a quality regression + opensource leak -> REGRESSION
            degraded = json.loads(baseline.read_text(encoding="utf-8"))
            degraded["snapshot"]["assignments"][0]["quality_status"] = "healthy"
            base_copy = root / "base_healthy.json"
            base_copy.write_text(json.dumps(degraded), encoding="utf-8")

            degraded2 = json.loads(base_copy.read_text(encoding="utf-8"))
            degraded2["snapshot"]["assignments"][0]["quality_status"] = "rework_alert"
            degraded2["snapshot"]["assignments"][0]["cell_id"] = "③"
            degraded2["snapshot"]["assignments"][0]["is_warning"] = True
            degraded2["snapshot"]["central_docs"]["opensource_leak_files"] = 5
            target_bad = root / "target_regressed.json"
            target_bad.write_text(json.dumps(degraded2), encoding="utf-8")

            out_reg = io.StringIO()
            with redirect_stdout(out_reg):
                rc_reg = main(
                    ["diff", "--base", str(base_copy), "--target", str(target_bad), "--json", "--fail-on-regression"]
                )
            self.assertEqual(rc_reg, 1)
            reg_data = json.loads(out_reg.getvalue())
            self.assertEqual(reg_data["verdict"], "REGRESSION")
            self.assertGreaterEqual(reg_data["summary"]["regressions"], 2)
            self.assertEqual(reg_data["opensource_leak_delta"], 5)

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

    def test_build_site_static_pages_html_and_escaping(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            ws, cd, hooks, garden = _create_fixture(root)
            (garden / "trace_dashboard.html").write_text("<html><body>trace</body></html>\n", encoding="utf-8")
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
                self.assertEqual(main(["sync", *common, "--update-baseline"]), 0)

            out_dir = root / "site"
            out_dry = io.StringIO()
            with redirect_stdout(out_dry):
                rc_dry = main(
                    [
                        "build-site",
                        "--garden-dir",
                        str(garden),
                        "--from-snapshot",
                        str(garden / "snapshots" / "baseline.json"),
                        "--out",
                        str(out_dir),
                        "--dry-run",
                        "--json",
                    ]
                )
            self.assertEqual(rc_dry, 0)
            self.assertFalse(out_dir.exists())

            out_real = io.StringIO()
            with redirect_stdout(out_real):
                rc_real = main(
                    [
                        "build-site",
                        "--garden-dir",
                        str(garden),
                        "--from-snapshot",
                        str(garden / "snapshots" / "baseline.json"),
                        "--out",
                        str(out_dir),
                        "--json",
                    ]
                )
            self.assertEqual(rc_real, 0)
            payload = json.loads(out_real.getvalue())
            self.assertEqual(payload["verdict"], "PASS")
            self.assertIn("index.html", payload["files"])
            self.assertIn("trace_dashboard.html", payload["files"])
            self.assertTrue((out_dir / ".nojekyll").is_file())
            self.assertTrue((out_dir / "badges" / "repos.svg").is_file())
            html_body = (out_dir / "index.html").read_text(encoding="utf-8")
            self.assertIn("<!DOCTYPE html>", html_body)
            self.assertIn("Content-Security-Policy", html_body)
            self.assertIn("garden-snapshot-at", html_body)
            self.assertIn("trace_dashboard.html", html_body)
            self.assertNotIn("/Users/", html_body)

            # Red-Team: SVG XSS (<script> / onload=) in unmanaged badge MUST fail both check and build-site
            (garden / "badges" / "runtime.svg").write_text(
                '<svg xmlns="http://www.w3.org/2000/svg" onload="alert(1)"><script>alert(1)</script></svg>\n',
                encoding="utf-8",
            )
            out_xss_chk = io.StringIO()
            with redirect_stdout(out_xss_chk):
                rc_xss_chk = main(["check", *common])
            self.assertEqual(rc_xss_chk, 1)
            self.assertIn("[FAIL] badges.drift", out_xss_chk.getvalue())
            with self.assertRaises(ValueError):
                from garden.cli import load_or_build_bundle
                from garden.pages import build_static_site

                b = load_or_build_bundle(
                    garden_dir=garden,
                    workspace_dir=ws,
                    hooks_logs_dir=hooks,
                    central_docs_dir=cd,
                    ebpf_snapshot=None,
                    as_of_raw=None,
                    short_days=7,
                    long_days=30,
                    from_snapshot=garden / "snapshots" / "baseline.json",
                    local_only=False,
                    timeout=30.0,
                )
                build_static_site(garden, b.catalog, b.snapshot, root / "site_xss", dry_run=False)

            # Red-Team: symlinked trace_dashboard.html outside garden root MUST be rejected by build_static_site
            (garden / "badges" / "runtime.svg").unlink()
            secret_file = root / "outside_secret.txt"
            secret_file.write_text("SECRET\n", encoding="utf-8")
            (garden / "trace_dashboard.html").unlink()
            (garden / "trace_dashboard.html").symlink_to(secret_file)
            with self.assertRaises(ValueError):
                build_static_site(garden, b.catalog, b.snapshot, root / "site_sym", dry_run=False)

    def test_red_team_markdown_unclosed_fence_yaml_list_confusion_and_bak_link(self) -> None:
        from garden.markdown_schema import validate_markdown_document

        bad_fm = (
            "---\n"
            "doc_type: todo\n"
            "id: TODO-999\n"
            "title: Type confusion\n"
            "status: [open, bogus]\n"
            "priority: high\n"
            "owner: antigravity\n"
            "target_repo: demo\n"
            "created_date: '2026-12-12'\n"
            "updated_date: '2026-12-12'\n"
            "---\n\n# Title\n\n## 1. Why\n\n```sh\necho unclosed\n"
        )
        violations = validate_markdown_document("todo/999-bad.md", bad_fm, strict_since="2026-12-12")
        rules = {v.rule for v in violations}
        self.assertIn("fm.type", rules)
        self.assertIn("md.fence_unclosed", rules)

    def test_ci_pages_dependabot_governance_meta_contract(self) -> None:
        import re

        repo_root = pathlib.Path(__file__).resolve().parent.parent
        ci_path = repo_root / ".github" / "workflows" / "ci.yml"
        pages_path = repo_root / ".github" / "workflows" / "pages.yml"
        sec_path = repo_root / ".github" / "workflows" / "security.yml"
        ga_path = repo_root / ".github" / "workflows" / "gate-audit.yml"
        dep_path = repo_root / ".github" / "dependabot.yml"
        sec_policy = repo_root / ".github" / "SECURITY.md"
        codeowners = repo_root / ".github" / "CODEOWNERS"
        pr_tpl = repo_root / ".github" / "PULL_REQUEST_TEMPLATE.md"
        gate_ref = repo_root / "ref" / "CI_CD_GATE_REFERENCE.md"
        decision_doc = repo_root / "2026-12-12-ci-cd-and-markdown-governance-decision.md"
        runbook_doc = repo_root / "runbooks" / "ci-operations.md"

        for p in (ci_path, pages_path, sec_path, ga_path, dep_path, sec_policy, codeowners, pr_tpl, gate_ref, decision_doc, runbook_doc):
            self.assertTrue(p.is_file(), f"missing required governance file: {p}")

        ci_text = ci_path.read_text(encoding="utf-8")
        pages_text = pages_path.read_text(encoding="utf-8")
        sec_text = sec_path.read_text(encoding="utf-8")
        ga_text = ga_path.read_text(encoding="utf-8")
        dep_text = dep_path.read_text(encoding="utf-8")

        # Every `uses:` across all workflows MUST be pinned to a 40-char commit SHA (supporting owner/repo[/sub]@sha)
        uses_re = re.compile(r"^\s*-?\s*uses:\s*([^\s#]+)", re.M)
        sha_pin_re = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)*@[0-9a-f]{40}$")
        for label, txt in (("ci.yml", ci_text), ("pages.yml", pages_text), ("security.yml", sec_text), ("gate-audit.yml", ga_text)):
            refs = uses_re.findall(txt)
            self.assertGreaterEqual(len(refs), 3, f"{label} expected pinned actions")
            for ref in refs:
                self.assertRegex(ref, sha_pin_re, f"{label}: action not pinned to 40-char SHA: {ref}")

        # CI 8-axis + G1-G12 tightened blueprint invariants
        for token in (
            'python-version-file: ".tool-versions"',
            'python-version: "3.9"',
            "workflow_dispatch:",
            "paths:",
            '".github/**"',
            '"*.md"',
            "permissions:\n  contents: read",
            "persist-credentials: false",
            "concurrency:",
            "cancel-in-progress: ${{ github.ref != 'refs/heads/main' }}",
            "static-and-security:",
            "fast-gate:",
            "deep-gate:",
            "package-smoke:",
            "slsa-attest:",
            "ruff==",
            "mypy==",
            "ruff check",
            "mypy ",
            "vulture ",
            "zizmor --persona pedantic",
            "run: actionlint",
            "gitleaks/gitleaks-action@e0c47f4f8be36e29cdc102c57e68cb5cbf0e8d1e",
            "compileall",
            "--check-uncurated",
            "tests.test_fitness_and_mutation",
            "tests.test_doc_commands",
            "gate-audit --self-test",
            "coverage run",
            "--fail-under=80",
            "assert_calls",
            "python3 -m build",
            "--no-deps",
            "attest-build-provenance",
            "GITHUB_STEP_SUMMARY",
            "upload-artifact",
            "TZ=UTC",
            "diff -u",
        ):
            self.assertIn(token, ci_text, f"ci.yml missing required governance token: {token}")
        self.assertNotIn('"3.13"', ci_text)

        # Pages CD least-privilege + post-deploy freshness/CSP/4-badge/trace smoke test (G8)
        for token in (
            "permissions:\n  contents: read",
            "persist-credentials: false",
            "pages: write",
            "id-token: write",
            "build-site",
            "smoke-test:",
            "permissions: {}",
            "Content-Security-Policy",
            "garden-snapshot-at",
            "trace_dashboard.html",
        ):
            self.assertIn(token, pages_text, f"pages.yml missing required token: {token}")

        # Continuous Security posture workflow (G9: Scorecard + CodeQL + weekly schedule + PR scan)
        for token in (
            "schedule:",
            "pull_request:",
            "if: github.event_name != 'pull_request'",
            "ossf/scorecard-action@",
            "github/codeql-action/init@",
            "github/codeql-action/analyze@",
            "persist-credentials: false",
        ):
            self.assertIn(token, sec_text, f"security.yml missing required token: {token}")

        # Daily Scheduled Gate Audit workflow (watch-the-watchmen 26-fault self-test + single-invocation --online)
        for token in (
            "schedule:",
            "workflow_dispatch:",
            "gate-audit --self-test",
            "gate-audit --online",
            "--fail-on-escape",
            "--markdown-out",
            "persist-credentials: false",
        ):
            self.assertIn(token, ga_text, f"gate-audit.yml missing required token: {token}")

        # Dependabot monitors github-actions weekly with supply-chain cooldown
        self.assertIn('package-ecosystem: "github-actions"', dep_text)
        self.assertIn("cooldown:", dep_text)


if __name__ == "__main__":
    unittest.main()
