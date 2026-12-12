#!/usr/bin/env python3
# ---
# title: garden-reconcile
# description: G2-c 로컬 반-GitOps 리컨실러 얇은 진입점(garden.reconcile FCIS 위임)
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] 기존 `scripts/garden-reconcile.py` 실행·import 호환을 유지하면서 순수 코어와
#   명령형 셸 구현을 `garden.reconcile` FCIS 서브패키지로 분리한다.
# [동작] 입력: CLI 옵션(--dry-run·--open-pr·--json·--print-launchd-plist) →
#   처리: 저장소 루트를 sys.path에 등록 후 garden.reconcile 심볼 재공개·main() 호출 →
#   출력: 텍스트/JSON 상태 요약(exit 0/1/2/130).
# [확인] tests/test_reconcile.py·test_cli_contract.py 및 cli-audit --strict로 확인.
# [한계] launchd plist는 자동 설치하지 않으며 main 브랜치 직접 커밋·푸시는 금지한다.
"""Thin executable entrypoint delegating G2-c reconciliation to `garden.reconcile`."""

from __future__ import annotations

import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from garden.reconcile import (  # noqa: E402
    DEFAULT_BRANCH,
    DEFAULT_COOLDOWN_HOURS,
    DEFAULT_STATE_FILE,
    SYNCABLE_CHECK_IDS,
    TOOL_NAME,
    ReconcileDecision,
    build_parser,
    compute_failure_fingerprint,
    evaluate_transition,
    load_state,
    main,
    render_launchd_plist,
    save_state,
    validate_branch_name,
)

__all__ = [
    "DEFAULT_BRANCH",
    "DEFAULT_COOLDOWN_HOURS",
    "DEFAULT_STATE_FILE",
    "REPO_ROOT",
    "SYNCABLE_CHECK_IDS",
    "TOOL_NAME",
    "ReconcileDecision",
    "build_parser",
    "compute_failure_fingerprint",
    "evaluate_transition",
    "load_state",
    "main",
    "render_launchd_plist",
    "save_state",
    "validate_branch_name",
]

if __name__ == "__main__":
    raise SystemExit(main())
