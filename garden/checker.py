# ---
# title: garden-checker
# description: 결정론적 무결성·드리프트 게이트 하위 호환 파사드(garden.check 위임)
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-11'
# updated_date: '2026-12-12'
# ---
# [왜] 기존 호출자(cli·cli_io·tests)의 `garden.checker` import 경로를 100% 보존하면서
#   실제 구현을 FCIS 기반 `garden.check` 도메인 서브패키지로 위임한다.
# [동작] 입력: 기존 공개·테스트 심볼 import → 처리: `garden.check` 하위 모듈 심볼 재노출 →
#   출력: 100% 하위 호환 게이트·링크 린터·렌더러 심볼.
# [확인] tests/test_garden.py·test_properties.py·ruff 통과로 확인.
# [한계] 얇은 호환 파사드이며 신규 코드는 `garden.check` 서브패키지를 직접 참조한다.
"""Backward-compatibility facade re-exporting `garden.check` public and test-used API."""

from __future__ import annotations

from garden.check.integrity import run_checks
from garden.check.links import (
    _check_local_absolute_paths,
    _check_relative_links,
    _collect_lint_files,
    _iter_markdown_link_targets,
    _strip_inline_code,
    resolve_managed_files,
)
from garden.check.models import (
    LIVE_LINT_FILES,
    LIVE_MANAGED_FILES,
    CheckReport,
    CheckResult,
    render_check_json,
    render_check_text,
)

__all__ = [
    "LIVE_LINT_FILES",
    "LIVE_MANAGED_FILES",
    "CheckReport",
    "CheckResult",
    "_check_local_absolute_paths",
    "_check_relative_links",
    "_collect_lint_files",
    "_iter_markdown_link_targets",
    "_strip_inline_code",
    "render_check_json",
    "render_check_text",
    "resolve_managed_files",
    "run_checks",
]
