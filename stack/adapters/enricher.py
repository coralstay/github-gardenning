# ---
# title: stack-adapters-enricher
# description: L3 외부 메타데이터 캐시 입출력·오프라인 보강기·deps.dev/PyPI 온라인 보강 어댑터
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] 외부 HTTPS 조회(deps.dev/PyPI)와 캐시 영속화를 별도 어댑터로 격리해 기본 오프라인
#   실행이 네트워크 없이 100% 결정론적으로 동작하도록 보장한다.
# [동작] 입력: 정규화 패키지 ID 매핑·기존 캐시 → 처리: 오프라인 패스스루 또는 opt-in
#   deps.dev/PyPI JSON API 조회 및 원자적 캐시 저장 → 출력: dict[str, EnrichmentRecord].
# [확인] tests/test_stack.py 캐시 라운드트립 및 오프라인 보강기 테스트로 확인.
# [한계] 네트워크 오류 시 기존 캐시로 안전하게 폴백하며 토큰 없는 공개 API만 조회한다.
"""L3 enrichment cache persistence, offline passthrough, and opt-in deps.dev/PyPI enricher."""

from __future__ import annotations

import datetime
import http.client
import json
import pathlib
import ssl
import urllib.parse
from collections.abc import Mapping

from stack.adapters.workspace import safe_is_file
from stack.domain import DependencyFact, EnrichmentRecord

_DEFAULT_HTTP_TIMEOUT = 5.0
_DEPS_DEV_SYSTEMS: dict[str, str] = {
    "pypi": "PYPI",
    "npm": "NPM",
    "maven": "MAVEN",
}


def load_enrichment_cache(cache_path: pathlib.Path) -> dict[str, EnrichmentRecord]:
    """Load cached L3 enrichment records from JSON if present."""
    if not safe_is_file(cache_path):
        return {}
    try:
        raw = json.loads(cache_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}
    if not isinstance(raw, dict):
        return {}
    records_raw = raw.get("records", {})
    if not isinstance(records_raw, dict):
        return {}
    out: dict[str, EnrichmentRecord] = {}
    for cid, rec in records_raw.items():
        if isinstance(rec, dict):
            try:
                out[str(cid)] = EnrichmentRecord.from_dict(rec)
            except (KeyError, TypeError, ValueError):
                continue
    return out


def save_enrichment_cache(
    cache_path: pathlib.Path,
    records: Mapping[str, EnrichmentRecord],
) -> None:
    """Atomically persist L3 enrichment cache JSON."""
    from garden.cli import atomic_write_text

    payload = {
        "schema_version": "1.0.0",
        "records": {cid: records[cid].to_dict() for cid in sorted(records)},
    }
    text = json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    atomic_write_text(cache_path, text)


class OfflineCacheEnricher:
    """Zero-network enricher returning existing L3 cache unchanged."""

    def enrich(
        self,
        canonical_facts: Mapping[str, tuple[DependencyFact, ...]],
        existing_cache: Mapping[str, EnrichmentRecord],
    ) -> dict[str, EnrichmentRecord]:
        """Return existing cached records without making network calls."""
        _ = canonical_facts
        return dict(existing_cache)


def _fetch_json(url: str, timeout: float) -> dict[str, object] | None:
    parsed = urllib.parse.urlsplit(url)
    if parsed.scheme != "https" or not parsed.hostname:
        return None
    target_path = parsed.path or "/"
    if parsed.query:
        target_path = f"{target_path}?{parsed.query}"
    conn: http.client.HTTPSConnection | None = None
    try:
        conn = http.client.HTTPSConnection(
            parsed.hostname,
            port=parsed.port or 443,
            timeout=timeout,
            context=ssl.create_default_context(),
        )
        conn.request("GET", target_path, headers={"User-Agent": "coralstay-garden-stack/0.1"})
        resp = conn.getresponse()
        if resp.status < 200 or resp.status >= 300:
            return None
        data = json.loads(resp.read().decode("utf-8", errors="ignore"))
        return data if isinstance(data, dict) else None
    except (OSError, http.client.HTTPException, ssl.SSLError, json.JSONDecodeError, ValueError):
        return None
    finally:
        if conn is not None:
            conn.close()


def _extract_default_version(versions: object) -> str | None:
    if not isinstance(versions, list):
        return None
    for item in versions:
        if isinstance(item, dict) and item.get("isDefault"):
            vk = item.get("versionKey")
            if isinstance(vk, dict) and vk.get("version"):
                return str(vk["version"])
    if versions and isinstance(versions[-1], dict):
        vk_last = versions[-1].get("versionKey")
        if isinstance(vk_last, dict) and vk_last.get("version"):
            return str(vk_last["version"])
    return None


def _is_github_url(url: str) -> bool:
    parsed = urllib.parse.urlsplit(url)
    return parsed.scheme in ("http", "https") and parsed.hostname in (
        "github.com",
        "www.github.com",
    )


def _extract_version_links(
    ver_data: dict[str, object],
) -> tuple[str | None, str | None, str | None]:
    docs_url: str | None = None
    github_url: str | None = None
    lics = ver_data.get("licenses")
    license_id = str(lics[0]) if (isinstance(lics, list) and lics) else None
    links = ver_data.get("links")
    if not isinstance(links, list):
        return docs_url, github_url, license_id
    for lnk in links:
        if not isinstance(lnk, dict):
            continue
        label = str(lnk.get("label", "")).upper()
        url = str(lnk.get("url", "")).strip()
        if not url.startswith(("http://", "https://")):
            continue
        if _is_github_url(url) and github_url is None:
            github_url = url.rstrip("/")
        elif label in ("DOCUMENTATION", "HOMEPAGE") and docs_url is None:
            docs_url = url
    return docs_url, github_url, license_id


def _deps_dev_lookup(ecosystem: str, pkg_name: str, timeout: float) -> EnrichmentRecord | None:
    system = _DEPS_DEV_SYSTEMS.get(ecosystem)
    if not system:
        return None
    encoded = urllib.parse.quote(pkg_name, safe="")
    pkg_data = _fetch_json(f"https://api.deps.dev/v3/systems/{system}/packages/{encoded}", timeout)
    if not pkg_data:
        return None
    latest_ver = _extract_default_version(pkg_data.get("versions"))
    docs_url: str | None = None
    github_url: str | None = None
    license_id: str | None = None
    if latest_ver:
        ver_enc = urllib.parse.quote(latest_ver, safe="")
        ver_url = f"https://api.deps.dev/v3/systems/{system}/packages/{encoded}/versions/{ver_enc}"
        ver_data = _fetch_json(ver_url, timeout)
        if ver_data:
            docs_url, github_url, license_id = _extract_version_links(ver_data)
    now_iso = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    canonical = (
        f"pkg:{ecosystem}/{pkg_name.lower()}"
        if ecosystem != "maven"
        else f"pkg:maven/{pkg_name.replace(':', '/')}"
    )
    return EnrichmentRecord(
        canonical_id=canonical,
        latest_version=latest_ver,
        docs_url=docs_url,
        github_url=github_url,
        license_id=license_id,
        source="deps.dev",
        fetched_at=now_iso,
    )


def _extract_pypi_urls(info: dict[str, object]) -> tuple[str | None, str | None]:
    docs_url: str | None = None
    github_url: str | None = None
    urls = info.get("project_urls")
    if isinstance(urls, dict):
        for k, v in urls.items():
            if not isinstance(v, str) or not v.startswith(("http://", "https://")):
                continue
            if _is_github_url(v) and github_url is None:
                github_url = v.rstrip("/")
            if any(tok in k.lower() for tok in ("doc", "home")) and docs_url is None:
                docs_url = v
    home = info.get("home_page")
    if docs_url is None and isinstance(home, str) and home.startswith("http"):
        docs_url = home
    return docs_url, github_url


def _pypi_fallback_lookup(pkg_name: str, timeout: float) -> EnrichmentRecord | None:
    quoted = urllib.parse.quote(pkg_name, safe="")
    data = _fetch_json(f"https://pypi.org/pypi/{quoted}/json", timeout)
    if not data:
        return None
    info = data.get("info")
    if not isinstance(info, dict):
        return None
    latest = str(info["version"]) if info.get("version") else None
    docs_url, github_url = _extract_pypi_urls(info)
    lic = str(info.get("license_expression") or info.get("license") or "").strip()[:40] or None
    now_iso = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    return EnrichmentRecord(
        canonical_id=f"pkg:pypi/{pkg_name.lower()}",
        latest_version=latest,
        docs_url=docs_url,
        github_url=github_url,
        license_id=lic,
        source="pypi",
        fetched_at=now_iso,
    )


def _merge_enrichment(
    cid: str,
    rec: EnrichmentRecord | None,
    fb: EnrichmentRecord | None,
) -> EnrichmentRecord | None:
    if fb is None:
        return rec
    if rec is None:
        return fb
    return EnrichmentRecord(
        canonical_id=cid,
        latest_version=rec.latest_version or fb.latest_version,
        docs_url=rec.docs_url or fb.docs_url,
        github_url=rec.github_url or fb.github_url,
        license_id=rec.license_id or fb.license_id,
        source="deps.dev+pypi",
        fetched_at=rec.fetched_at,
    )


class OnlineRegistryEnricher:
    """Opt-in (`--enrich`) L3 enricher querying Google deps.dev and PyPI public JSON APIs."""

    def __init__(self, timeout: float = _DEFAULT_HTTP_TIMEOUT, max_queries: int = 120) -> None:
        """Configure per-request timeout and upper bound on network queries per invocation."""
        self._timeout = timeout
        self._max_queries = max_queries

    def _lookup_one(self, cid: str, eco: str, pkg_name: str) -> EnrichmentRecord | None:
        rec = _deps_dev_lookup(eco, pkg_name, self._timeout)
        if eco == "pypi" and (rec is None or (rec.docs_url is None and rec.github_url is None)):
            rec = _merge_enrichment(cid, rec, _pypi_fallback_lookup(pkg_name, self._timeout))
        if rec is None:
            return None
        return EnrichmentRecord(
            canonical_id=cid,
            latest_version=rec.latest_version,
            docs_url=rec.docs_url,
            github_url=rec.github_url,
            license_id=rec.license_id,
            source=rec.source,
            fetched_at=rec.fetched_at,
        )

    def enrich(
        self,
        canonical_facts: Mapping[str, tuple[DependencyFact, ...]],
        existing_cache: Mapping[str, EnrichmentRecord],
    ) -> dict[str, EnrichmentRecord]:
        """Enrich pypi/npm/maven entries via deps.dev (with PyPI fallback) and merge into cache."""
        merged: dict[str, EnrichmentRecord] = dict(existing_cache)
        queries = 0
        eco_prio = {"pypi": 0, "npm": 1, "maven": 2}
        ordered_items = sorted(
            canonical_facts.items(),
            key=lambda kv: (
                1 if kv[0] in existing_cache else 0,
                eco_prio.get(kv[1][0].ecosystem, 9),
                kv[0],
            ),
        )
        for cid, facts in ordered_items:
            if cid in existing_cache:
                continue
            if queries >= self._max_queries:
                break
            eco = facts[0].ecosystem
            if eco not in _DEPS_DEV_SYSTEMS:
                continue
            queries += 1
            rec = self._lookup_one(cid, eco, facts[0].name)
            if rec is not None:
                merged[cid] = rec
        return merged
