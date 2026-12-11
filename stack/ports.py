# ---
# title: stack-ports
# description: 헥사고날(Ports & Adapters) 구조적 서브타이핑(typing.Protocol) 인터페이스 정의
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] 상속 계층 없이 파서·스캐너·큐레이션 저장소·외부 보강기·렌더러의 계약을 구조적 타입(Protocol)으로
#   고정해 개방-폐쇄 원칙(OCP)과 I/O 경계 분리를 강제한다(Fluent Python · 클린 아키텍처).
# [동작] 입력: 없음(타입 계약 모듈) → 처리: 5대 포트 Protocol 정의 → 출력: mypy 정적 계약 검증 인터페이스.
# [확인] mypy 및 tests/test_stack.py Fake/Mock 어댑터 주입 테스트로 확인.
# [한계] runtime_checkable 대신 정적 타입 계약(mypy)을 기본으로 하며 동적 리플렉션은 사용하지 않는다.
"""Hexagonal boundary ports defined via Python structural subtyping (typing.Protocol)."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Protocol

from stack.domain import (
    CuratedRationale,
    DependencyFact,
    EnrichmentRecord,
    RawManifestFile,
    StackReport,
)


class ManifestParser(Protocol):
    """Port for stateless ecosystem-specific manifest parsers (OCP plugin contract)."""

    @property
    def parser_id(self) -> str:
        """Stable unique identifier for this parser."""
        ...

    def can_parse(self, file_rel_path: str) -> bool:
        """Return True iff this parser handles the given repository-relative file path."""
        ...

    def parse(self, manifest: RawManifestFile) -> tuple[DependencyFact, ...]:
        """Purely parse raw manifest contents into deterministic DependencyFact tuples."""
        ...


class WorkspaceScanner(Protocol):
    """Inbound port for reading committed manifest files across workspace repositories."""

    def scan(self) -> tuple[tuple[str, ...], tuple[RawManifestFile, ...]]:
        """Return `(sorted_repo_names, sorted_raw_manifests)` without mutating disk."""
        ...


class RationaleRepository(Protocol):
    """Inbound port for loading human/agent-curated L2 Markdown decision cards."""

    def load_all(self) -> tuple[CuratedRationale, ...]:
        """Load all curated rationale cards deterministically."""
        ...


class MetadataEnricher(Protocol):
    """Outbound port for resolving L3 upstream metadata (docs_url, github_url, latest version)."""

    def enrich(
        self,
        canonical_facts: Mapping[str, tuple[DependencyFact, ...]],
        existing_cache: Mapping[str, EnrichmentRecord],
    ) -> dict[str, EnrichmentRecord]:
        """Return enriched metadata mapping keyed by canonical package ID."""
        ...


class StackRenderer(Protocol):
    """Outbound port for rendering a StackReport into Markdown, JSON, or CycloneDX."""

    def render(self, report: StackReport) -> str:
        """Render StackReport deterministically to a UTF-8 string."""
        ...


def collect_parsers_matching(
    parsers: Sequence[ManifestParser],
    file_rel_path: str,
) -> tuple[ManifestParser, ...]:
    """Return all registered parsers capable of handling file_rel_path."""
    return tuple(p for p in parsers if p.can_parse(file_rel_path))
