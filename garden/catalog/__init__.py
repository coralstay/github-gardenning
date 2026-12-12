# ---
# title: garden-catalog
# description: workspace SSOT·핸드오프 커밋 상태·로컬 github-gardenning 자산 카탈로그 공개 파사드
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-11'
# updated_date: '2026-12-12'
# ---
# [왜] 기존 단일 catalog.py를 순수 모델(models)·git 조회(git_meta)·로컬 스캐너(scanner)로
#   분리하면서 기존 `from garden.catalog import ...` 하위 호환을 100% 유지한다.
# [동작] 입력: 패키지 import 요청 → 처리: models·git_meta·scanner의 공개 심볼 재수출 →
#   출력: GardenCatalog 모델 및 collect_garden_catalog·resolve_deterministic_as_of API.
# [확인] tests/test_garden.py·test_properties.py·test_regression.py 통과로 확인.
# [한계] 파사드 전용 모듈이며 자체 비즈니스 로직이나 직접 I/O를 수행하지 않는다.
"""Public facade for the garden.catalog domain subpackage."""

from __future__ import annotations

from garden.catalog.git_meta import resolve_deterministic_as_of
from garden.catalog.models import (
    DATED_NOTE_RE,
    DEFAULT_GIT_TIMEOUT,
    SNAPSHOT_DATE_RE,
    GardenCatalog,
    HandoffRepoState,
    MapFileInfo,
    NoteFileInfo,
    RepoOwnership,
    RunbookInfo,
    TodoItemInfo,
    _draft_sort_key,
)
from garden.catalog.scanner import _has_bak_segment, collect_garden_catalog

__all__ = [
    "DATED_NOTE_RE",
    "DEFAULT_GIT_TIMEOUT",
    "SNAPSHOT_DATE_RE",
    "GardenCatalog",
    "HandoffRepoState",
    "MapFileInfo",
    "NoteFileInfo",
    "RepoOwnership",
    "RunbookInfo",
    "TodoItemInfo",
    "_draft_sort_key",
    "_has_bak_segment",
    "collect_garden_catalog",
    "resolve_deterministic_as_of",
]
