# ---
# title: garden-check-models
# description: 결정론적 무결성 게이트 결과 모델(CheckResult·CheckReport)·대상 상수·순수 렌더러
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] 게이트 결과 데이터 모델·상태 집계·텍스트/JSON 렌더러를 파일 I/O 없는 순수 모듈로
#   분리해 FCIS 경계를 명확히 하고 테스트와 출력 포맷 일관성을 유지한다.
# [동작] 입력: CheckResult 시퀀스·CheckReport·색상 플래그 → 처리: 상태 카운트 집계,
#   Agent-Ergonomic JSON 엔벨로프 직렬화 및 CLI 테이블 렌더링 → 출력: dict/str.
# [확인] tests/test_garden.py·test_regression.py·ruff C901<=10/E501<=99 통과로 확인.
# [한계] I/O 없는 순수 모델·렌더러이며 실제 디스크 검사는 links.py·integrity.py가 담당한다.
"""Pure functional data models, constants, and text/JSON renderers for garden checks."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass

LIVE_MANAGED_FILES: tuple[str, ...] = (
    "README.md",
    "PROJECT_LIMITS_AND_IDEAS.md",
    "CLAUDE_HANDOFF.md",
)

LIVE_LINT_FILES: tuple[str, ...] = (
    "README.md",
    "METRICS_DESIGN.md",
    "PROJECT_LIMITS_AND_IDEAS.md",
    "GITHUB_PROFILE_README.md",
    "CLAUDE_HANDOFF.md",
    "TECH_STACK_CATALOG.md",
    "ref/README.md",
    "ref/PEP_REFERENCE.md",
    "ref/CI_CD_GATE_REFERENCE.md",
    "ref/AGENT_SE_PROCESS_REFERENCE.md",
)

LINT_DATED_NOTES_SINCE = "2026-12-01"


@dataclass(frozen=True)
class CheckResult:
    """Result of one deterministic check rule."""

    check_id: str
    status: str  # "PASS" | "WARN" | "FAIL" | "SKIP"
    summary: str
    details: tuple[str, ...] = ()


def _count_statuses(results: tuple[CheckResult, ...]) -> dict[str, int]:
    return {
        "passed": sum(1 for r in results if r.status == "PASS"),
        "warned": sum(1 for r in results if r.status == "WARN"),
        "failed": sum(1 for r in results if r.status == "FAIL"),
        "skipped": sum(1 for r in results if r.status == "SKIP"),
    }


@dataclass(frozen=True)
class CheckReport:
    """Aggregated gate report across all deterministic checks."""

    generated_at: str
    results: tuple[CheckResult, ...]
    exit_code: int

    def to_dict(self) -> dict[str, object]:
        """Serialize CheckReport with Agent-Ergonomic summary envelope."""
        base = asdict(self)
        return {
            "schema_version": "1.0.0",
            "tool": "garden",
            "command": "check",
            "verdict": "PASS" if self.exit_code == 0 else "FAIL",
            "summary": _count_statuses(self.results),
            **base,
        }


def _colorize(text: str, ansi_code: str, enabled: bool) -> str:
    if not enabled:
        return text
    return f"\x1b[{ansi_code}m{text}\x1b[0m"


def render_check_text(report: CheckReport, color: bool = False) -> str:
    """Render CheckReport as concise CLI gate table (respecting NO_COLOR / non-TTY)."""
    status_colors = {"PASS": "32", "WARN": "33", "FAIL": "31", "SKIP": "36"}
    lines: list[str] = [f"garden check ({report.generated_at})"]
    for r in report.results:
        badge = _colorize(f"[{r.status:4s}]", status_colors.get(r.status, "0"), color)
        lines.append(f"{badge} {r.check_id:30s} {r.summary}")
        for d in r.details:
            lines.append(f"       - {d}")
    counts = _count_statuses(report.results)
    summary = (
        f"Summary: {counts['passed']} passed, {counts['warned']} warned, "
        f"{counts['failed']} failed, {counts['skipped']} skipped (exit {report.exit_code})"
    )
    lines.append(summary)
    return "\n".join(lines) + "\n"


def render_check_json(report: CheckReport) -> str:
    """Render CheckReport as canonical key-sorted JSON."""
    return json.dumps(report.to_dict(), ensure_ascii=False, indent=2, sort_keys=True) + "\n"
