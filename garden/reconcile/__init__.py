# ---
# title: garden-reconcile-package
# description: G2-c 로컬 반-GitOps 리컨실러 FCIS 서브패키지(순수 코어 + 명령형 셸)
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] 리컨실러의 순수 상태 전이·지문·plist 생성(core)과 git/gh/파일 셸(shell)·CLI를
#   FCIS 서브패키지로 분리해 scripts/garden-reconcile.py를 얇은 진입점으로 유지한다.
# [동작] 입력: 없음(패키지 배럴) → 처리: core·shell·cli 공개 심볼 재노출 →
#   출력: garden.reconcile 네임스페이스.
# [확인] tests/test_reconcile.py 단위·CLI 테스트 및 AST 순수성 검증으로 확인.
# [한계] 실행 시점 부작용은 shell·cli 모듈에 격리되며 core는 완전 순수 함수로 유지한다.
"""G2-c semi-GitOps reconciler FCIS subpackage (pure core + imperative shell + CLI)."""

from __future__ import annotations

from garden.reconcile.cli import build_parser, main
from garden.reconcile.core import (
    DEFAULT_BRANCH,
    DEFAULT_COOLDOWN_HOURS,
    SYNCABLE_CHECK_IDS,
    TOOL_NAME,
    ReconcileDecision,
    compute_failure_fingerprint,
    decision_exit_code,
    evaluate_transition,
    merge_gate_audit_failures,
    render_launchd_plist_xml,
    validate_branch_name,
    with_pr_outcome,
)
from garden.reconcile.shell import (
    DEFAULT_STATE_FILE,
    REPO_ROOT,
    load_state,
    render_launchd_plist,
    save_state,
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
    "decision_exit_code",
    "evaluate_transition",
    "load_state",
    "main",
    "merge_gate_audit_failures",
    "render_launchd_plist",
    "render_launchd_plist_xml",
    "save_state",
    "validate_branch_name",
    "with_pr_outcome",
]
