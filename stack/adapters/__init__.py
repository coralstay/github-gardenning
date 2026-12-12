# ---
# title: stack-adapters
# description: 헥사고날 I/O 어댑터 패키지(스캐너·큐레이션 저장소·오프라인/온라인 보강기)
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] 로컬 git/파일 어댑터와 외부 HTTP 보강 어댑터를 서브모듈로 분리하면서도
#   기존 `from stack.adapters import ...` 호출부와 100% 하위 호환을 유지한다.
# [동작] 입력: 없음(패키지 배럴) → 처리: workspace·enricher 공개 심볼 재노출 →
#   출력: stack.adapters 공개 네임스페이스.
# [확인] tests/test_stack.py 어댑터·캐시 라운드트립·CLI 통합 테스트로 확인.
# [한계] 실제 부작용 I/O는 workspace·enricher 서브모듈 내부에만 국한된다.
"""Imperative-shell I/O adapters subpackage implementing stack.ports."""

from __future__ import annotations

from stack.adapters.enricher import (
    OfflineCacheEnricher,
    OnlineRegistryEnricher,
    _is_github_url,
    load_enrichment_cache,
    save_enrichment_cache,
)
from stack.adapters.workspace import GitWorkspaceScanner, MarkdownRationaleRepository

__all__ = [
    "GitWorkspaceScanner",
    "MarkdownRationaleRepository",
    "OfflineCacheEnricher",
    "OnlineRegistryEnricher",
    "_is_github_url",
    "load_enrichment_cache",
    "save_enrichment_cache",
]
