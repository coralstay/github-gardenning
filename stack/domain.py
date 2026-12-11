# ---
# title: stack-domain
# description: 런타임·라이브러리 인벤토리(Facts)·큐레이션(Rationale)·외부 보강(Enrichment)·CycloneDX 1.6 불변 도메인 모델
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] L1(기계 수집 사실)·L2(인간/에이전트 선택 이유·트레이드오프)·L3(공식문서·GitHub·최신버전 캐시)를
#   불변 값 객체로 분리해야 덮어쓰기 충돌과 비결정 상태 변이를 원천 차단할 수 있다.
# [동작] 입력: 파서·레포지토리·보강기 산출 값 → 처리: frozen dataclass 캡슐화 및 JSON/CycloneDX 1.6 직렬화 →
#   출력: 결정론적 불변 도메인 모델.
# [확인] tests/test_stack.py 직렬화 라운드트립 및 CycloneDX 스키마 검증 테스트로 확인.
# [한계] CycloneDX 출력은 직계 선언 컴포넌트(components)와 메타데이터 중심이며 VEX/취약점 피드는 별도 스캐너(trivy)에 위임한다.
"""Immutable domain value objects for the hexagonal tech-stack catalog and CycloneDX SBOM."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any

STACK_SCHEMA_VERSION = "1.0.0"

STACK_CATEGORIES: tuple[str, ...] = (
    "runtime",
    "language",
    "framework",
    "library",
    "cli",
    "infra",
    "container",
    "ci-tool",
)

RADAR_RINGS: tuple[str, ...] = ("adopt", "trial", "assess", "hold")


@dataclass(frozen=True)
class RawManifestFile:
    """One committed manifest or config file read from a repository via git ls-files."""

    repo_name: str
    repo_rel_path: str
    file_rel_path: str
    content: str


@dataclass(frozen=True)
class DependencyFact:
    """Single deterministic dependency or runtime observation extracted from a manifest."""

    purl: str
    name: str
    ecosystem: str
    category: str
    version_spec: str
    repo_name: str
    source_file: str
    direct: bool = True
    source_url: str | None = None


@dataclass(frozen=True)
class CuratedRationale:
    """Human/agent-curated decision record parsed from catalog/tech-stack/*.md (L2)."""

    rel_path: str
    purls: tuple[str, ...]
    name: str
    category: str
    radar_ring: str  # "adopt" | "trial" | "assess" | "hold"
    status: str  # "active" | "deprecated" | "retired"
    docs_url: str
    github_url: str
    summary_features: str
    summary_why: str
    summary_tradeoffs: str
    update_policy: str
    updated_date: str


@dataclass(frozen=True)
class EnrichmentRecord:
    """Cached upstream ecosystem metadata fetched via explicit --enrich (L3)."""

    canonical_id: str
    latest_version: str | None
    docs_url: str | None
    github_url: str | None
    license_id: str | None
    source: str
    fetched_at: str

    def to_dict(self) -> dict[str, Any]:
        """Serialize enrichment record to JSON dictionary."""
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> EnrichmentRecord:
        """Reconstruct immutable EnrichmentRecord from cached JSON dictionary."""
        return cls(
            canonical_id=str(data["canonical_id"]),
            latest_version=None if data.get("latest_version") is None else str(data["latest_version"]),
            docs_url=None if data.get("docs_url") is None else str(data["docs_url"]),
            github_url=None if data.get("github_url") is None else str(data["github_url"]),
            license_id=None if data.get("license_id") is None else str(data["license_id"]),
            source=str(data.get("source", "cache")),
            fetched_at=str(data.get("fetched_at", "")),
        )


@dataclass(frozen=True)
class StackEntry:
    """Joined view combining L1 facts, L2 curated rationale, and L3 enrichment for one package."""

    canonical_id: str
    name: str
    ecosystem: str
    category: str
    versions: tuple[str, ...]
    repos: tuple[str, ...]
    source_files: tuple[str, ...]
    version_drift: bool
    curated: bool
    radar_ring: str | None
    rationale_path: str | None
    summary_features: str
    summary_why: str
    summary_tradeoffs: str
    update_policy: str
    docs_url: str | None
    github_url: str | None
    latest_version: str | None
    license_id: str | None

    def to_dict(self) -> dict[str, Any]:
        """Serialize StackEntry to plain dictionary."""
        return asdict(self)


@dataclass(frozen=True)
class StackReport:
    """Complete deterministic workspace + github-gardenning tech stack report."""

    schema_version: str
    generated_at: str
    repos_scanned: tuple[str, ...]
    manifests_parsed: int
    total_entries: int
    curated_count: int
    uncurated_count: int
    drift_count: int
    entries: tuple[StackEntry, ...]
    uncurated_ids: tuple[str, ...]

    def to_dict(self) -> dict[str, Any]:
        """Serialize StackReport to canonical JSON dictionary."""
        return {
            "schema_version": self.schema_version,
            "tool": "garden",
            "command": "stack",
            "generated_at": self.generated_at,
            "summary": {
                "repos_scanned": len(self.repos_scanned),
                "manifests_parsed": self.manifests_parsed,
                "total_entries": self.total_entries,
                "curated": self.curated_count,
                "uncurated": self.uncurated_count,
                "version_drift": self.drift_count,
            },
            "repos_scanned": list(self.repos_scanned),
            "uncurated_ids": list(self.uncurated_ids),
            "entries": [e.to_dict() for e in self.entries],
        }

    def to_cyclonedx_dict(self) -> dict[str, Any]:
        """Serialize report into a CycloneDX 1.6 JSON SBOM structure."""
        components: list[dict[str, Any]] = []
        for entry in self.entries:
            ext_refs: list[dict[str, str]] = []
            if entry.docs_url:
                ext_refs.append({"type": "documentation", "url": entry.docs_url})
            if entry.github_url:
                ext_refs.append({"type": "vcs", "url": entry.github_url})
            comp_type = (
                "application"
                if entry.category in ("runtime", "cli", "ci-tool")
                else ("container" if entry.category == "container" else "library")
            )
            ver = entry.versions[0] if len(entry.versions) == 1 else ", ".join(entry.versions)
            purl = f"{entry.canonical_id}@{entry.versions[0]}" if len(entry.versions) == 1 and entry.versions[0] else entry.canonical_id
            comp: dict[str, Any] = {
                "type": comp_type,
                "name": entry.name,
                "version": ver or "unspecified",
                "purl": purl,
                "properties": [
                    {"name": "coralstay:ecosystem", "value": entry.ecosystem},
                    {"name": "coralstay:category", "value": entry.category},
                    {"name": "coralstay:repos", "value": ",".join(entry.repos)},
                    {"name": "coralstay:curated", "value": "true" if entry.curated else "false"},
                ],
            }
            if entry.radar_ring:
                comp["properties"].append({"name": "coralstay:radar_ring", "value": entry.radar_ring})
            if entry.license_id:
                comp["licenses"] = [{"license": {"id": entry.license_id}}]
            if ext_refs:
                comp["externalReferences"] = ext_refs
            components.append(comp)

        return {
            "bomFormat": "CycloneDX",
            "specVersion": "1.6",
            "version": 1,
            "metadata": {
                "timestamp": self.generated_at,
                "tools": [{"vendor": "coralstay", "name": "garden-stack", "version": self.schema_version}],
                "component": {
                    "type": "application",
                    "name": "coralstay-workspace",
                    "version": self.schema_version,
                },
            },
            "components": components,
        }
