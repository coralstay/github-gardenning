# ---
# title: test-markdown-schema
# description: 10종 마크다운 문서 분류·YAML 프론트매터·필수 섹션·문법 위생 검증 및 garden new 생성기 테스트
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] 10종 마크다운 스키마(decision·note·prompt·retrospective·runbook·todo·reference·tech-stack·living·snapshot)가
#   로컬 생성(garden new)과 로컬·CI 동일 검증기(lint.markdown_schema)에서 누락 없이 강제됨을 보장한다.
# [동작] 입력: 8종 템플릿 생성 결과·의도적 위반 문서·실제 저장소 루트 → 처리: 분류·검증·CLI 서브프로세스 검증 →
#   출력: unittest PASS/FAIL.
# [확인] python3 -m unittest tests.test_markdown_schema -v 및 Python 3.9 양쪽 실행 통과로 확인.
# [한계] 외부 네트워크 링크나 원문 PDF 파일 내용은 검사하지 않는다.
"""Unit and CLI tests for the 10-type Markdown taxonomy, schema validator, and garden new."""

from __future__ import annotations

import io
import json
import pathlib
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout

from garden.cli import main
from garden.markdown_schema import (
    CREATABLE_DOC_TYPES,
    STRICT_SCHEMA_SINCE,
    classify_document,
    parse_frontmatter,
    scaffold_markdown_document,
    validate_markdown_document,
    validate_repository_markdown,
)

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent


class TestMarkdownSchemaAndScaffolder(unittest.TestCase):
    """Verify 10-type Markdown classification, validation rules, and garden new CLI."""

    def test_classify_all_ten_types_and_legacy_cutoff(self) -> None:
        self.assertEqual(classify_document("README.md"), "living")
        self.assertEqual(classify_document("METRICS_DESIGN.md"), "living")
        self.assertEqual(classify_document("PROJECT_LIMITS_AND_IDEAS.md"), "living")
        self.assertEqual(classify_document("CLAUDE_HANDOFF.md"), "living")
        self.assertEqual(classify_document("todo/README.md"), "living")
        self.assertEqual(classify_document("GITHUB_PROFILE_README.md"), "snapshot")
        self.assertEqual(classify_document("WORKSPACE_TREE_MAP.md"), "snapshot")
        self.assertEqual(classify_document("maps/00-workspace-and-infra.md"), "snapshot")
        self.assertEqual(classify_document("prompt-methods/00-preface.md"), "snapshot")
        # Legacy cutoff (L1): dates before 2026-12-12 remain preserved snapshots
        self.assertEqual(classify_document("2026-12-10-ebpf-tracer-track-c-decision-and-sla-roadmap.md"), "snapshot")
        self.assertEqual(classify_document("2026-10-30-boundary-hooks.md"), "snapshot")
        # Dates >= 2026-12-12 classify strictly into dedicated types
        self.assertEqual(classify_document("2026-12-12-ci-strategy-decision.md"), "decision")
        self.assertEqual(classify_document("2026-12-12-weekly-retrospective.md"), "retrospective")
        self.assertEqual(classify_document("2026-12-12-review-prompt.md"), "prompt")
        self.assertEqual(classify_document("2026-12-12-architecture-note.md"), "note")
        self.assertEqual(classify_document("runbooks/ci-operations.md"), "runbook")
        self.assertEqual(classify_document("todo/001-ebpf-pillar-c-snapshot.md"), "todo")
        self.assertEqual(classify_document("ref/PEP_REFERENCE.md"), "reference")
        self.assertEqual(classify_document("catalog/tech-stack/ruff.md"), "tech-stack")
        self.assertEqual(classify_document("TECH_STACK_CATALOG.md"), "living")

    def test_scaffold_all_seven_creatable_types_pass_strict_validation(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            garden = pathlib.Path(tmp)
            for doc_type in CREATABLE_DOC_TYPES:
                with self.subTest(doc_type=doc_type):
                    rel_path, content = scaffold_markdown_document(
                        doc_type,
                        f"sample-{doc_type}",
                        title=f"Sample {doc_type} Title",
                        target_repos=("github-gardenning", "dev-toolchain"),
                        owner="antigravity",
                        priority="high",
                        created_date="2026-12-12",
                        garden_dir=garden,
                    )
                    violations = validate_markdown_document(rel_path, content, strict_since=STRICT_SCHEMA_SINCE)
                    self.assertEqual(violations, [], msg=f"{doc_type} scaffold failed: {violations}")
                    self.assertFalse(rel_path.startswith("/"))
                    self.assertNotIn("/Users/", content)

    def test_validator_catches_frontmatter_section_and_hygiene_violations(self) -> None:
        # Missing frontmatter
        v_miss = validate_markdown_document("2026-12-12-bad-decision.md", "# Title\n\n## Why\n")
        self.assertTrue(any(v.rule == "fm.missing" for v in v_miss))

        # Invalid doc_type, invalid status, reversed dates, filename date mismatch, missing required H2s
        bad_decision = (
            "---\n"
            "doc_type: note\n"
            "title: Bad\n"
            "status: bogus\n"
            "created_date: '2026-12-15'\n"
            "updated_date: '2026-12-12'\n"
            "---\n\n"
            "# H1 One\n\n"
            "# H1 Two\n\n"
            "## Only Why\n\n"
            "#### Jumped Heading\n\n"
            "```\n"
            "bare fence without language\n"
            "```\n\n"
            "| A | B |\n"
            "| --- | --- |\n"
            "| 1 | 2 | 3 |\n"
        )
        violations = validate_markdown_document("2026-12-12-bad-decision.md", bad_decision)
        rules = {v.rule for v in violations}
        for expected_rule in (
            "fm.doc_type",
            "fm.status",
            "fm.date_order",
            "fm.required",
            "fm.filename_date",
            "md.h1_count",
            "md.heading_jump",
            "md.fence_lang",
            "md.table_cols",
            "md.required_section",
        ):
            self.assertIn(expected_rule, rules, msg=f"missing {expected_rule} in {rules}")

        # CRLF and missing trailing newline
        v_eol = validate_markdown_document("README.md", "# Title\r\n\r\n## Sub\r\nText")
        eol_rules = {v.rule for v in v_eol}
        self.assertIn("md.eol", eol_rules)
        self.assertIn("md.eof", eol_rules)

        # Todo ID mismatch & invalid priority
        bad_todo = (
            "---\n"
            "doc_type: todo\n"
            "id: TODO-999\n"
            "title: Wrong\n"
            "status: open\n"
            "priority: urgent\n"
            "owner: antigravity\n"
            "target_repo: demo\n"
            "created_date: '2026-12-12'\n"
            "updated_date: '2026-12-12'\n"
            "---\n\n"
            "# Todo\n\n## Why\n## How\n## Verify\n## Limit\n"
        )
        todo_rules = {v.rule for v in validate_markdown_document("todo/001-wrong.md", bad_todo)}
        self.assertIn("fm.todo_id", todo_rules)
        self.assertIn("fm.priority", todo_rules)

    def test_github_math_gfm_rule_catches_broken_latex_and_allows_safe_syntax(self) -> None:
        safe_doc = (
            "# Math Safe\n\n"
            "Inline safe $`Q_{\\text{fix}} \\le 15\\%`$ and *(italic $`P_{30}`$ safe)*.\n\n"
            "```math\n"
            "V_{\\text{test}} = P_{\\text{reg}} \\times R_{\\text{ref}} \\times F_{\\text{fast}} \\times M_{\\text{maint}}\n"
            "```\n"
        )
        self.assertEqual(validate_markdown_document("README.md", safe_doc), [])

        for label, bad_line in (
            ("single_line_dd", "$$O_{\\text{proc}} = \\frac{|P|}{|C|} \\times 100\\%$$"),
            ("italic_single_dollar", "*(메타 커밋 $P_{30}$ 제거)*"),
            ("escaped_pct_in_single_dollar", "기준 $Q_{\\text{fix}} \\le 15\\%$ 정상"),
            ("multi_underscore_single_dollar", "지표 ($R_{\\text{net}}, R_{\\text{tail}}$)"),
            ("indented_fenced_math_in_list", "1. Formula:\n\n   ```math\n   x = 1\n   ```"),
        ):
            doc = f"# Bad Math\n\n{bad_line}\n"
            rules = {v.rule for v in validate_markdown_document("README.md", doc)}
            self.assertIn("md.math_gfm", rules, msg=f"failed to catch {label}: {bad_line}")

    def test_gfm_table_pipe_and_cjk_bold_rules_catch_real_github_render_breakers(self) -> None:
        safe_doc = (
            "# Render Safe\n\n"
            "| A | B |\n"
            "| --- | --- |\n"
            "| `Edit\\|Write` | $`0 \\le k < \\lvert F \\rvert`$ |\n\n"
            "<strong>읽기 전용(Read-Only)</strong>으로, <strong>`req_id`</strong>로, "
            "“**인용구**”입니다, **일반 볼드**입니다.\n"
        )
        self.assertEqual(validate_markdown_document("README.md", safe_doc), [])

        bad_pipe_code = "# T\n\n| A | B |\n| --- | --- |\n| `Edit|Write` | ok |\n"
        self.assertIn("md.table_cols", {v.rule for v in validate_markdown_document("README.md", bad_pipe_code)})

        bad_pipe_math = "# T\n\n| A | B |\n| --- | --- |\n| $`0 \\le k < |F|`$ | ok |\n"
        self.assertIn("md.table_cols", {v.rule for v in validate_markdown_document("README.md", bad_pipe_math)})

        for label, bad_bold in (
            ("paren_hangul", "저장소를 **읽기 전용(Read-Only)**으로 탐구"),
            ("code_hangul", "단일 64비트 **`req_id`**로 추적"),
            ("quote_hangul", '**"핵심 이유"**입니다.'),
            ("curly_quote_hangul", "**“핵심 이유”**를 설명"),
        ):
            doc = f"# B\n\n{bad_bold}\n"
            rules = {v.rule for v in validate_markdown_document("README.md", doc)}
            self.assertIn("md.cjk_bold", rules, msg=f"failed to catch {label}: {bad_bold}")

    def test_parse_frontmatter_handles_block_lists_and_rejects_unclosed(self) -> None:
        text = "---\ndoc_type: note\ntarget_repos:\n  - repo-a\n  - repo-b\n---\n# Hi\n"
        meta, body_line, errs = parse_frontmatter(text)
        self.assertEqual(errs, [])
        self.assertIsNotNone(meta)
        assert meta is not None
        self.assertEqual(meta["target_repos"], ["repo-a", "repo-b"])
        self.assertEqual(body_line, 7)

        meta2, _, errs2 = parse_frontmatter("---\ntitle: broken\n# No close\n")
        self.assertIsNone(meta2)
        self.assertTrue(errs2)

    def test_garden_new_cli_creates_files_auto_increments_todo_and_refuses_overwrite(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            garden = pathlib.Path(tmp)
            # Dry-run creates nothing on disk
            out_dry = io.StringIO()
            with redirect_stdout(out_dry):
                rc_dry = main(
                    [
                        "new",
                        "runbook",
                        "ops-check",
                        "--garden-dir",
                        str(garden),
                        "--date",
                        "2026-12-12",
                        "--dry-run",
                        "--json",
                    ]
                )
            self.assertEqual(rc_dry, 0)
            dry_data = json.loads(out_dry.getvalue())
            self.assertEqual(dry_data["mode"], "dry-run")
            self.assertEqual(dry_data["path"], "runbooks/ops-check.md")
            self.assertFalse((garden / "runbooks" / "ops-check.md").exists())

            # Real create writes schema-valid file
            out_ok = io.StringIO()
            with redirect_stdout(out_ok):
                rc_ok = main(
                    [
                        "new",
                        "runbook",
                        "ops-check",
                        "--garden-dir",
                        str(garden),
                        "--date",
                        "2026-12-12",
                        "--json",
                    ]
                )
            self.assertEqual(rc_ok, 0)
            created = garden / "runbooks" / "ops-check.md"
            self.assertTrue(created.is_file())
            self.assertEqual(validate_markdown_document("runbooks/ops-check.md", created.read_text(encoding="utf-8")), [])

            # Re-running same slug fails closed (exit 1) without overwriting
            err_dup = io.StringIO()
            with redirect_stderr(err_dup):
                rc_dup = main(
                    ["new", "runbook", "ops-check", "--garden-dir", str(garden), "--date", "2026-12-12"]
                )
            self.assertEqual(rc_dup, 1)
            self.assertIn("already exists", err_dup.getvalue())

            # Auto-increment todo sequence: 001 then 002
            for seq in (1, 2):
                out_t = io.StringIO()
                with redirect_stdout(out_t):
                    rc_t = main(
                        [
                            "new",
                            "todo",
                            f"task-{seq}",
                            "--garden-dir",
                            str(garden),
                            "--date",
                            "2026-12-12",
                            "--json",
                        ]
                    )
                self.assertEqual(rc_t, 0)
                tdata = json.loads(out_t.getvalue())
                self.assertEqual(tdata["path"], f"todo/{seq:03d}-task-{seq}.md")

    def test_live_repository_markdown_passes_ten_type_schema(self) -> None:
        report = validate_repository_markdown(REPO_ROOT)
        self.assertGreaterEqual(len(report.checked_files), 9)
        self.assertGreaterEqual(len(report.skipped_legacy), 6)
        self.assertEqual(
            report.violations,
            (),
            msg="\n".join(v.format_line() for v in report.violations),
        )

    def test_live_docs_unify_record_terminology_without_legacy_wonjang(self) -> None:
        """Guard against re-introducing the retired Korean term '원장' instead of 'Record' in live docs."""
        live_paths: list[pathlib.Path] = [
            REPO_ROOT / name
            for name in (
                "README.md",
                "METRICS_DESIGN.md",
                "PROJECT_LIMITS_AND_IDEAS.md",
                "GITHUB_PROFILE_README.md",
                "CLAUDE_HANDOFF.md",
                "TECH_STACK_CATALOG.md",
            )
            if (REPO_ROOT / name).is_file()
        ]
        for sub in ("todo", "ref", "runbooks", "catalog/tech-stack"):
            sdir = REPO_ROOT / sub
            if sdir.is_dir():
                live_paths.extend(
                    p for p in sorted(sdir.glob("*.md")) if not p.name.lower().endswith(".bak")
                )
        offenders: list[str] = []
        for path in live_paths:
            for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
                if "원장" in line:
                    offenders.append(f"{path.relative_to(REPO_ROOT)}:{lineno}: {line.strip()}")
        self.assertEqual(offenders, [], msg="Use standard term 'Record' instead of '원장':\n" + "\n".join(offenders))


if __name__ == "__main__":
    unittest.main()
