# ---
# title: stack-core
# description: 순수 함수형 코어 — PURL 정규화·사실 집계·L1/L2/L3 조인·드리프트 탐지
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] I/O를 제거한 순수 함수형 코어에서 수집 사실(L1)·선택 이유(L2)·외부 메타(L3)를
#   조인해야 입력 순서와 무관한 100% 결정론적 카탈로그·드리프트 판정이 보장된다.
# [동작] 입력: RawManifestFile·CuratedRationale·EnrichmentRecord·시각 →
#   처리: PURL 정규화(버전 제거) → 다중 저장소 버전/출처 병합 → L2/L3 조인 →
#   출력: StackReport.
# [확인] tests/test_stack.py 순열 불변성·조인 무손실성·드리프트 판정 테스트로 확인.
# [한계] 버전 드리프트 판정은 명시 버전 문자열 비교 기준이며 SemVer 해법기는 미포함.
"""Pure functional core for PURL normalization, manifest parsing, and L1/L2/L3 catalog join."""

from __future__ import annotations

import collections
from collections.abc import Mapping, Sequence

from stack.domain import (
    STACK_CATEGORIES,
    STACK_SCHEMA_VERSION,
    CuratedRationale,
    DependencyFact,
    EnrichmentRecord,
    RawManifestFile,
    StackEntry,
    StackReport,
)
from stack.parsers import ParserRegistry

_CATEGORY_ORDER: dict[str, int] = {cat: idx for idx, cat in enumerate(STACK_CATEGORIES)}
_GENERIC_VERSION_TOKENS: frozenset[str] = frozenset(
    {
        "",
        "unspecified",
        "managed",
        "configured",
        "system",
        "bom-managed",
        "ci-latest",
        "fetchcontent",
    }
)
_GITHUB_HTTP_PREFIXES: tuple[str, ...] = (
    "https://github.com/",
    "http://github.com/",
    "https://www.github.com/",
    "http://www.github.com/",
)


def canonical_package_id(purl: str) -> str:
    """Strip `@version` suffix from a PURL to produce a version-independent canonical key."""
    base = purl.strip()
    if "@" not in base:
        return base.lower()
    # Handle scoped npm packages like `pkg:npm/@types/node@22.0.0`: version `@` is after `/`
    _, _, rest = base.partition("/")
    if rest and "@" in rest:
        last_at = base.rfind("@")
        if last_at > base.rfind("/"):
            return base[:last_at].lower()
        return base.lower()
    return base.split("@", 1)[0].lower()


def _is_github_http_url(url: str) -> bool:
    return url.strip().lower().startswith(_GITHUB_HTTP_PREFIXES)


def _derive_github_url(canonical_id: str) -> str | None:
    if canonical_id.startswith("pkg:github/"):
        parts = canonical_id[len("pkg:github/") :].split("/")
        if len(parts) >= 2:
            return f"https://github.com/{parts[0]}/{parts[1]}"
    return None


def parse_manifests(
    manifests: Sequence[RawManifestFile],
    registry: ParserRegistry,
) -> tuple[DependencyFact, ...]:
    """Purely parse all raw manifests in deterministic sorted order."""
    ordered = sorted(manifests, key=lambda m: (m.repo_name, m.file_rel_path))
    facts: list[DependencyFact] = []
    for manifest in ordered:
        facts.extend(registry.parse_manifest(manifest))
    return tuple(facts)


def group_facts_by_canonical_id(
    facts: Sequence[DependencyFact],
) -> dict[str, tuple[DependencyFact, ...]]:
    """Group DependencyFact items by version-independent canonical package ID."""
    grouped: dict[str, list[DependencyFact]] = collections.defaultdict(list)
    for fact in facts:
        grouped[canonical_package_id(fact.purl)].append(fact)
    return {
        cid: tuple(
            sorted(items, key=lambda f: (f.repo_name, f.source_file, f.version_spec, f.purl))
        )
        for cid, items in sorted(grouped.items())
    }


def _choose_category(facts: Sequence[DependencyFact], rationale: CuratedRationale | None) -> str:
    if rationale is not None and rationale.category in _CATEGORY_ORDER:
        return rationale.category
    return min(
        (f.category for f in facts),
        key=lambda c: (_CATEGORY_ORDER.get(c, 99), c),
    )


def _has_version_drift(versions: Sequence[str]) -> bool:
    concrete = {v for v in versions if v.lower() not in _GENERIC_VERSION_TOKENS}
    return len(concrete) > 1


def _first_non_empty(*values: str | None) -> str | None:
    for val in values:
        if val:
            return val
    return None


def _resolve_entry_urls(
    cid: str,
    pkg_facts: Sequence[DependencyFact],
    rationale: CuratedRationale | None,
    enrich: EnrichmentRecord | None,
    *,
    multi_purl_card: bool,
) -> tuple[str | None, str | None]:
    fact_url = next((f.source_url for f in pkg_facts if f.source_url), None)
    rat_docs = rationale.docs_url if rationale is not None else None
    enr_docs = enrich.docs_url if enrich is not None else None
    docs_url = _first_non_empty(rat_docs, enr_docs)

    derived_gh = _derive_github_url(cid)
    if multi_purl_card and derived_gh:
        return docs_url, derived_gh
    rat_gh = rationale.github_url if rationale is not None else None
    enr_gh = enrich.github_url if enrich is not None else None
    fact_gh = fact_url if (fact_url and _is_github_http_url(fact_url)) else None
    github_url = _first_non_empty(rat_gh, enr_gh, fact_gh, derived_gh)
    return docs_url, github_url


def _build_stack_entry(
    cid: str,
    pkg_facts: Sequence[DependencyFact],
    rationale: CuratedRationale | None,
    enrich: EnrichmentRecord | None,
) -> StackEntry:
    versions = tuple(sorted({f.version_spec for f in pkg_facts if f.version_spec}))
    repos = tuple(sorted({f.repo_name for f in pkg_facts}))
    sources = tuple(sorted({f"{f.repo_name}:{f.source_file}" for f in pkg_facts}))
    multi_purl_card = rationale is not None and len(rationale.purls) > 1
    if multi_purl_card or rationale is None:
        name = pkg_facts[0].name
    else:
        name = rationale.name
    docs_url, github_url = _resolve_entry_urls(
        cid, pkg_facts, rationale, enrich, multi_purl_card=multi_purl_card
    )
    return StackEntry(
        canonical_id=cid,
        name=name,
        ecosystem=pkg_facts[0].ecosystem,
        category=_choose_category(pkg_facts, rationale),
        versions=versions,
        repos=repos,
        source_files=sources,
        version_drift=_has_version_drift(versions),
        curated=rationale is not None,
        radar_ring=rationale.radar_ring if rationale is not None else None,
        rationale_path=rationale.rel_path if rationale is not None else None,
        summary_features=rationale.summary_features if rationale is not None else "",
        summary_why=rationale.summary_why if rationale is not None else "",
        summary_tradeoffs=rationale.summary_tradeoffs if rationale is not None else "",
        update_policy=rationale.update_policy if rationale is not None else "",
        docs_url=docs_url,
        github_url=github_url,
        latest_version=enrich.latest_version if enrich is not None else None,
        license_id=enrich.license_id if enrich is not None else None,
    )


def join_stack_report(
    repos_scanned: Sequence[str],
    manifests_parsed: int,
    facts: Sequence[DependencyFact],
    rationales: Sequence[CuratedRationale],
    enrichments: Mapping[str, EnrichmentRecord],
    generated_at: str,
) -> StackReport:
    """Pure deterministic join of L1 facts, L2 Markdown rationales, and L3 enrichment cache."""
    grouped = group_facts_by_canonical_id(facts)
    rationale_by_cid: dict[str, CuratedRationale] = {}
    for rat in sorted(rationales, key=lambda r: r.rel_path):
        for raw_purl in rat.purls:
            rationale_by_cid.setdefault(canonical_package_id(raw_purl), rat)

    entries = [
        _build_stack_entry(cid, pkg_facts, rationale_by_cid.get(cid), enrichments.get(cid))
        for cid, pkg_facts in grouped.items()
    ]
    entries.sort(
        key=lambda e: (
            _CATEGORY_ORDER.get(e.category, 99),
            0 if e.curated else 1,
            -len(e.repos),
            e.name.lower(),
            e.canonical_id,
        )
    )
    uncurated_ids = sorted(e.canonical_id for e in entries if not e.curated)
    curated_cnt = len(entries) - len(uncurated_ids)
    drift_cnt = sum(1 for e in entries if e.version_drift)

    return StackReport(
        schema_version=STACK_SCHEMA_VERSION,
        generated_at=generated_at,
        repos_scanned=tuple(sorted(set(repos_scanned))),
        manifests_parsed=manifests_parsed,
        total_entries=len(entries),
        curated_count=curated_cnt,
        uncurated_count=len(uncurated_ids),
        drift_count=drift_cnt,
        entries=tuple(entries),
        uncurated_ids=tuple(uncurated_ids),
    )
