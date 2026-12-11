# ---
# title: garden-package
# description: github-gardenning 결정론적 문서 동기화(sync)·무결성 게이트(check)·통합 리포트(report) 패키지
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-11'
# updated_date: '2026-12-11'
# ---
# [왜] metrics 출력과 ~/central-docs/MANIFEST.json·workspace SSOT를 입력으로 묶어 수동 복붙 없이 문서를 멱등 갱신·검증한다.
# [동작] 입력: metrics 스냅샷·MANIFEST.json·repos.tsv·로컬 문서 → 처리: 마커 구간 패치 및 린트/드리프트 검사 → 출력: 갱신된 문서 또는 exit 0/1 리포트.
# [확인] tests/test_garden.py 단위·멱등성 테스트 및 실환경 check 실행으로 확인.
# [한계] Python 3.9+ 표준 라이브러리만 사용하며 ~/githubs와 ~/central-docs는 항상 읽기 전용으로만 접근한다.
"""Deterministic sync, integrity check, and unified reporting package for github-gardenning."""

from __future__ import annotations

__version__ = "0.1.0"
