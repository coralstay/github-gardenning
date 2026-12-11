# ---
# title: stack-package
# description: 워크스페이스 및 github-gardenning 런타임·라이브러리 결정론적 수집·조인·SBOM·카탈로그 패키지
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] ~/githubs와 github-gardenning에서 사용하는 모든 런타임·라이브러리·CLI·CI 도구를
#   프로토콜 OOP + 헥사고날 + 불변 함수형 코어 구조로 결정론적 수집·관리한다.
# [동작] 입력: git ls-files 선언 파일 + catalog/tech-stack/*.md + 선택적 deps.dev 캐시 → 처리:
#   불변 도메인 모델 정규화(PURL) 및 순수 조인 → 출력: CycloneDX 1.6 SBOM · TECH_STACK_CATALOG.md · JSON.
# [확인] tests/test_stack.py 단위·계약·프로퍼티 테스트 및 mypy/ruff/garden verify 통과로 확인.
# [한계] 오프라인 기본 실행은 커밋된 선언 파일만 정적 분석하며, 동적 임포트나 전이 트리는 다루지 않는다.
"""Hexagonal, Protocol-OOP, immutable functional-core tech stack & SBOM catalog package."""

from __future__ import annotations

__version__ = "0.1.0"
