# ---
# title: garden-check-package
# description: 결정론적 무결성 게이트(모델·링크 린터·드리프트/SVG/MANIFEST 검사) 도메인 서브패키지
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] 600줄 단일 검사기를 모델(순수)·링크 린터·무결성 오케스트레이터로 분할한
#   `garden.check` 도메인 서브패키지의 공개 API 진입점을 제공한다.
# [동작] 입력: 패키지 import → 처리: models·links·integrity 공개 심볼 재노출 →
#   출력: CheckReport·CheckResult·run_checks·렌더러 및 관리 파일 해석 API.
# [확인] tests/test_garden.py·test_regression.py·ruff 통과로 확인.
# [한계] 재노출 전용 진입점이며 검사 로직은 하위 모듈에 위치한다.
"""Domain subpackage for deterministic read-only repository integrity and drift checks."""

from __future__ import annotations

from garden.check.integrity import run_checks
from garden.check.links import resolve_managed_files
from garden.check.models import (
    LINT_DATED_NOTES_SINCE,
    LIVE_LINT_FILES,
    LIVE_MANAGED_FILES,
    CheckReport,
    CheckResult,
    render_check_json,
    render_check_text,
)

__all__ = [
    "LINT_DATED_NOTES_SINCE",
    "LIVE_LINT_FILES",
    "LIVE_MANAGED_FILES",
    "CheckReport",
    "CheckResult",
    "render_check_json",
    "render_check_text",
    "resolve_managed_files",
    "run_checks",
]
