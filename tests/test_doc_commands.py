# ---
# title: test-doc-commands
# description: 실행 가능한 문서 검증기(lint.doc_commands) 및 AUTO:CLI_COMMANDS_REFERENCE 자동 동기화·변이 차단 테스트
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] README·런북·기준 문서의 운영 CLI 명령 예시가 플래그 변경으로 썩는 것을 방지하기 위해
#   실제 argparse 파서 기반 lint.doc_commands 검증기와 AUTO 명령표 생성기의 동작 및 변이 탐지력을 검증한다.
# [동작] 입력: 실제 저장소 문서 및 고의 오타 플래그 주입 임시 문서 → 처리: validate_doc_commands·render_cli_commands_reference 검증 →
#   출력: unittest PASS/FAIL.
# [확인] python3 -m unittest tests.test_doc_commands -v (Python 3.9/3.14 양쪽) 및 CI fast-gate 통과로 확인.
# [한계] 저장소 CLI 파싱 계약 검증에 집중하며, 외부 OS 명령 실행 결과는 다루지 않는다.
"""Unit, mutation, and live repository contract tests for lint.doc_commands and AUTO:CLI_COMMANDS_REFERENCE."""

from __future__ import annotations

import pathlib
import tempfile
import unittest

from garden.cli import build_parser as build_garden_parser
from garden.doc_commands import (
    render_cli_commands_reference,
    validate_doc_commands,
)

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent


class TestDocCommandsContract(unittest.TestCase):
    """Verify every documented repository CLI command parses cleanly and typos fail deterministically."""

    def test_live_repository_documented_commands_all_parse_cleanly(self) -> None:
        report = validate_doc_commands(REPO_ROOT)
        self.assertGreaterEqual(report.files_checked, 4)
        self.assertGreaterEqual(report.commands_checked, 20)
        self.assertEqual(
            report.violations,
            (),
            msg="\n".join(v.format_line() for v in report.violations),
        )

    def test_mutation_typo_flag_and_unknown_subcommand_are_caught(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            (root / "runbooks").mkdir()
            (root / "runbooks" / "ci-operations.md").write_text(
                "# Runbook\n\n"
                "```sh\n"
                "garden check --strict-upstream --json\n"
                "garden gate-audit --nonexistent-typo-flag\n"
                "garden bogus-subcmd --json\n"
                "curl -fsSL https://example.org/ignored-external-cmd\n"
                "```\n",
                encoding="utf-8",
            )
            report = validate_doc_commands(root, parsers={"garden": build_garden_parser()})
            self.assertEqual(report.commands_checked, 3)
            self.assertEqual(len(report.violations), 2)
            joined = "\n".join(v.format_line() for v in report.violations)
            self.assertIn("--nonexistent-typo-flag", joined)
            self.assertIn("bogus-subcmd", joined)

    def test_red_team_blockquote_fence_quotes_metrics_semantic_and_help_bypass(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            (root / "ref").mkdir()
            (root / "ref" / "ops.md").write_text(
                "# Ops\n\n"
                "> ```sh\n"
                "> garden gate-audit --days 0\n"
                "> garden check --help --bogus-after-help\n"
                "> garden check --as-of \"unterminated\n"
                "> garden-metrics --bad-metrics-flag\n"
                "> python3 scripts/garden-reconcile.py --bogus-reconcile\n"
                "> ```\n"
                "\n"
                "```sh\n"
                "garden check --strict-upstream\n"
                "garden-metrics --short-days 7 --long-days 30\n"
                "python3 scripts/garden-reconcile.py --dry-run --json\n"
                "```\n",
                encoding="utf-8",
            )
            report = validate_doc_commands(root)
            self.assertEqual(report.commands_checked, 8)
            self.assertEqual(len(report.violations), 5, msg="\n".join(v.format_line() for v in report.violations))
            joined = "\n".join(v.format_line() for v in report.violations)
            self.assertIn("--days", joined)
            self.assertIn("--bogus-after-help", joined)
            self.assertIn("no closing quotation", joined.lower())
            self.assertIn("--bad-metrics-flag", joined)
            self.assertIn("--bogus-reconcile", joined)

    def test_render_cli_commands_reference_lists_all_garden_subcommands(self) -> None:
        table = render_cli_commands_reference(build_garden_parser())
        for subcmd in ("sync", "check", "report", "metrics", "verify", "diff", "new", "stack", "build-site", "gate-audit"):
            self.assertIn(f"`garden {subcmd}`", table)


if __name__ == "__main__":
    unittest.main()
