# ---
# title: stack-adapters
# description: 헥사고날 I/O 어댑터 — git ls-files 스캐너·catalog/tech-stack/*.md 레포지토리·오프라인 캐시/deps.dev 보강기
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] 파일시스템·git 서브프로세스·외부 HTTP(deps.dev/PyPI) 같은 모든 비결정/부작용 I/O를
#   순수 함수형 코어 바깥 어댑터에 격리해야 오프라인 결정론과 빠른 단위 테스트가 유지된다.
# [동작] 입력: ~/githubs·github-gardenning 경로·catalog/tech-stack/*.md·선택적 --enrich → 처리:
#   커밋된 선언 파일 읽기, 마크다운 카드 파싱, 캐시 또는 deps.dev/PyPI API 메타데이터 보강 → 출력: 불변 모델.
# [확인] tests/test_stack.py 격리 git 픽스처·캐시 라운드트립·모의 HTTP 테스트로 확인.
# [한계] --enrich 온라인 조회는 네트워크 실패 시 기존 캐시로 안전하게 폴백하며, GitHub API 토큰 없는 환경에서는
#   deps.dev 및 PyPI 공개 API만 사용한다.
"""Imperative-shell I/O adapters implementing the hexagonal ports in stack.ports."""

from __future__ import annotations

import datetime
import http.client
import json
import pathlib
import re
import ssl
import subprocess
import urllib.parse
from collections.abc import Mapping

from garden.markdown_schema import parse_frontmatter
from stack.domain import (
    CuratedRationale,
    DependencyFact,
    EnrichmentRecord,
    RawManifestFile,
)
from stack.parsers import ParserRegistry

_H2_RE = re.compile(r"^##\s+(.+?)\s*$")
_DEFAULT_GIT_TIMEOUT = 30.0
_DEFAULT_HTTP_TIMEOUT = 5.0
_DEPS_DEV_SYSTEMS: dict[str, str] = {
    "pypi": "PYPI",
    "npm": "NPM",
    "maven": "MAVEN",
}


def _safe_is_file(path: pathlib.Path) -> bool:
    try:
        return path.is_file()
    except OSError:
        return False


def _safe_is_dir(path: pathlib.Path) -> bool:
    try:
        return path.is_dir()
    except OSError:
        return False


def _safe_exists(path: pathlib.Path) -> bool:
    try:
        return path.exists()
    except OSError:
        return False


class GitWorkspaceScanner:
    """Read-only git ls-files manifest scanner over repos.tsv and github-gardenning."""

    def __init__(
        self,
        garden_dir: pathlib.Path,
        workspace_dir: pathlib.Path | None,
        registry: ParserRegistry,
        *,
        timeout: float = _DEFAULT_GIT_TIMEOUT,
    ) -> None:
        """Configure scanner with garden root, optional ~/githubs root, and parser registry."""
        self._garden_dir = garden_dir
        self._workspace_dir = workspace_dir
        self._registry = registry
        self._timeout = timeout

    def _discover_repos(self) -> list[tuple[str, str, pathlib.Path]]:
        repos: list[tuple[str, str, pathlib.Path]] = []
        seen: set[pathlib.Path] = set()

        if self._workspace_dir is not None:
            tsv = self._workspace_dir / "dev-tools" / "dev-toolchain" / "workspace" / "repos.tsv"
            if _safe_is_file(tsv):
                for raw_line in tsv.read_text(encoding="utf-8", errors="ignore").splitlines():
                    line = raw_line.strip()
                    if not line or line.startswith("#"):
                        continue
                    rel = line.split("\t", 1)[0].strip()
                    repo_path = self._workspace_dir / rel
                    if not _safe_is_dir(repo_path):
                        continue
                    resolved = repo_path.resolve()
                    if resolved in seen:
                        continue
                    seen.add(resolved)
                    name = "coralstay" if rel == ".github-profile" else pathlib.PurePosixPath(rel).name
                    repos.append((name, rel, repo_path))

        garden_resolved = self._garden_dir.resolve()
        if _safe_is_dir(self._garden_dir) and garden_resolved not in seen:
            seen.add(garden_resolved)
            repos.append(("github-gardenning", "github-gardenning", self._garden_dir))

        repos.sort(key=lambda item: (item[0], item[1]))
        return repos

    def _list_repo_files(self, repo_path: pathlib.Path) -> list[str]:
        if _safe_exists(repo_path / ".git"):
            try:
                proc = subprocess.run(
                    ["git", "-C", str(repo_path), "ls-files"],
                    stdin=subprocess.DEVNULL,
                    text=True,
                    capture_output=True,
                    timeout=self._timeout,
                    check=False,
                )
                if proc.returncode == 0:
                    return [ln.strip() for ln in proc.stdout.splitlines() if ln.strip()]
            except (OSError, subprocess.TimeoutExpired):
                pass
        # Fallback for non-git fixture directories
        out: list[str] = []
        for p in sorted(repo_path.rglob("*")):
            if ".git" in p.parts or ".opensource" in p.parts:
                continue
            if _safe_is_file(p):
                out.append(p.relative_to(repo_path).as_posix())
        return out

    def scan(self) -> tuple[tuple[str, ...], tuple[RawManifestFile, ...]]:
        """Scan all SSOT repositories and return matching committed manifest files."""
        repos = self._discover_repos()
        repo_names: list[str] = []
        manifests: list[RawManifestFile] = []

        for repo_name, repo_rel, repo_path in repos:
            repo_names.append(repo_name)
            for rel_file in sorted(self._list_repo_files(repo_path)):
                norm = rel_file.replace("\\", "/")
                if ".bak" in norm.lower() or norm.startswith(".opensource/") or "/.opensource/" in norm:
                    continue
                if not self._registry.can_handle_any(norm):
                    continue
                full_path = repo_path / norm
                if not _safe_is_file(full_path):
                    continue
                try:
                    content = full_path.read_text(encoding="utf-8", errors="ignore")
                except OSError:
                    continue
                manifests.append(
                    RawManifestFile(
                        repo_name=repo_name,
                        repo_rel_path=repo_rel,
                        file_rel_path=norm,
                        content=content,
                    )
                )
        return tuple(sorted(repo_names)), tuple(manifests)


def _extract_section_summaries(text: str, body_start_line: int) -> dict[str, str]:
    """Extract concise first bullet/sentence per H2 section from a tech-stack Markdown card."""
    lines = text.splitlines()[body_start_line - 1 :]
    sections: dict[str, list[str]] = {}
    current = ""
    in_fence = False
    for raw in lines:
        s = raw.strip()
        if s.startswith(("```", "~~~")):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m_h2 = _H2_RE.match(s)
        if m_h2:
            current = m_h2.group(1).strip()
            sections[current] = []
            continue
        if current and s and not s.startswith(("#", "|", "---")):
            clean = s.lstrip("-* ").strip()
            if clean:
                sections[current].append(clean)

    def _pick(pattern: str) -> str:
        rx = re.compile(pattern, re.IGNORECASE)
        for heading, bullets in sections.items():
            if rx.search(heading) and bullets:
                return bullets[0][:160]
        return ""

    return {
        "features": _pick(r"핵심\s*기능|특징|features"),
        "why": _pick(r"선택\s*이유|대안|why"),
        "tradeoffs": _pick(r"트레이드오프|한계|trade-?off|limit"),
        "update": _pick(r"업데이트|버전\s*정책|update"),
    }


class MarkdownRationaleRepository:
    """Load L2 curated rationale cards from `catalog/tech-stack/*.md`."""

    def __init__(self, garden_dir: pathlib.Path) -> None:
        """Initialize repository anchored at `<garden_dir>/catalog/tech-stack`."""
        self._cards_dir = garden_dir / "catalog" / "tech-stack"

    def load_all(self) -> tuple[CuratedRationale, ...]:
        """Parse all valid `tech-stack` Markdown cards deterministically."""
        if not _safe_is_dir(self._cards_dir):
            return ()
        items: list[CuratedRationale] = []
        for path in sorted(self._cards_dir.iterdir(), key=lambda p: p.name):
            if not _safe_is_file(path) or path.suffix.lower() != ".md":
                continue
            if path.name.lower() == "readme.md" or path.name.lower().endswith(".bak"):
                continue
            text = path.read_text(encoding="utf-8", errors="ignore")
            meta, body_start, errs = parse_frontmatter(text)
            if meta is None or errs or meta.get("doc_type") != "tech-stack":
                continue
            raw_purls = meta.get("purls") or meta.get("purl")
            if isinstance(raw_purls, list):
                purls = tuple(p.strip() for p in raw_purls if p.strip())
            elif isinstance(raw_purls, str) and raw_purls.strip():
                purls = (raw_purls.strip(),)
            else:
                purls = ()
            if not purls:
                continue
            summaries = _extract_section_summaries(text, body_start)
            items.append(
                CuratedRationale(
                    rel_path=f"catalog/tech-stack/{path.name}",
                    purls=purls,
                    name=str(meta.get("name") or meta.get("title") or path.stem),
                    category=str(meta.get("category") or "library"),
                    radar_ring=str(meta.get("radar_ring") or "adopt"),
                    status=str(meta.get("status") or "active"),
                    docs_url=str(meta.get("docs_url") or ""),
                    github_url=str(meta.get("github_url") or ""),
                    summary_features=summaries["features"],
                    summary_why=summaries["why"],
                    summary_tradeoffs=summaries["tradeoffs"],
                    update_policy=summaries["update"],
                    updated_date=str(meta.get("updated_date") or ""),
                )
            )
        return tuple(items)


def load_enrichment_cache(cache_path: pathlib.Path) -> dict[str, EnrichmentRecord]:
    """Load cached L3 enrichment records from JSON if present."""
    if not _safe_is_file(cache_path):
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


def save_enrichment_cache(cache_path: pathlib.Path, records: Mapping[str, EnrichmentRecord]) -> None:
    """Atomically persist L3 enrichment cache JSON."""
    from garden.cli import atomic_write_text

    payload = {
        "schema_version": "1.0.0",
        "records": {cid: records[cid].to_dict() for cid in sorted(records)},
    }
    atomic_write_text(cache_path, json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + "\n")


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
    if versions:
        last = versions[-1]
        if isinstance(last, dict) and isinstance(last.get("versionKey"), dict):
            val = last["versionKey"].get("version")
            if val:
                return str(val)
    return None


def _is_github_url(url: str) -> bool:
    parsed = urllib.parse.urlsplit(url)
    return parsed.scheme in ("http", "https") and parsed.hostname in ("github.com", "www.github.com")


def _extract_version_links(ver_data: dict[str, object]) -> tuple[str | None, str | None, str | None]:
    docs_url: str | None = None
    github_url: str | None = None
    license_id: str | None = None
    lics = ver_data.get("licenses")
    if isinstance(lics, list) and lics:
        license_id = str(lics[0])
    links = ver_data.get("links")
    if isinstance(links, list):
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
        ver_data = _fetch_json(
            f"https://api.deps.dev/v3/systems/{system}/packages/{encoded}/versions/{ver_enc}",
            timeout,
        )
        if ver_data:
            docs_url, github_url, license_id = _extract_version_links(ver_data)

    now_iso = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    canonical = f"pkg:{ecosystem}/{pkg_name.lower()}" if ecosystem != "maven" else f"pkg:maven/{pkg_name.replace(':', '/')}"
    return EnrichmentRecord(
        canonical_id=canonical,
        latest_version=latest_ver,
        docs_url=docs_url,
        github_url=github_url,
        license_id=license_id,
        source="deps.dev",
        fetched_at=now_iso,
    )


def _pypi_fallback_lookup(pkg_name: str, timeout: float) -> EnrichmentRecord | None:
    data = _fetch_json(f"https://pypi.org/pypi/{urllib.parse.quote(pkg_name, safe='')}/json", timeout)
    if not data:
        return None
    info = data.get("info")
    if not isinstance(info, dict):
        return None
    latest = str(info["version"]) if info.get("version") else None
    docs_url: str | None = None
    github_url: str | None = None
    urls = info.get("project_urls")
    if isinstance(urls, dict):
        for k, v in urls.items():
            if not isinstance(v, str) or not v.startswith(("http://", "https://")):
                continue
            kl = k.lower()
            if _is_github_url(v) and github_url is None:
                github_url = v.rstrip("/")
            if any(tok in kl for tok in ("doc", "home")) and docs_url is None:
                docs_url = v
    if docs_url is None and isinstance(info.get("home_page"), str) and info["home_page"].startswith("http"):
        docs_url = str(info["home_page"])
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


class OnlineRegistryEnricher:
    """Opt-in (`--enrich`) L3 enricher querying Google deps.dev and PyPI public JSON APIs."""

    def __init__(self, timeout: float = _DEFAULT_HTTP_TIMEOUT, max_queries: int = 120) -> None:
        """Configure per-request timeout and upper bound on network queries per invocation."""
        self._timeout = timeout
        self._max_queries = max_queries

    def enrich(
        self,
        canonical_facts: Mapping[str, tuple[DependencyFact, ...]],
        existing_cache: Mapping[str, EnrichmentRecord],
    ) -> dict[str, EnrichmentRecord]:
        """Enrich pypi/npm/maven entries via deps.dev (with PyPI fallback) and merge into cache."""
        merged: dict[str, EnrichmentRecord] = dict(existing_cache)
        queries = 0

        # Prioritize uncached entries first, with pypi/npm ahead of long maven lists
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
            pkg_name = facts[0].name
            rec = _deps_dev_lookup(eco, pkg_name, self._timeout)
            queries += 1
            if eco == "pypi" and (rec is None or (rec.docs_url is None and rec.github_url is None)):
                fb = _pypi_fallback_lookup(pkg_name, self._timeout)
                if fb is not None:
                    if rec is None:
                        rec = fb
                    else:
                        rec = EnrichmentRecord(
                            canonical_id=cid,
                            latest_version=rec.latest_version or fb.latest_version,
                            docs_url=rec.docs_url or fb.docs_url,
                            github_url=rec.github_url or fb.github_url,
                            license_id=rec.license_id or fb.license_id,
                            source="deps.dev+pypi",
                            fetched_at=rec.fetched_at,
                        )
            if rec is not None:
                merged[cid] = EnrichmentRecord(
                    canonical_id=cid,
                    latest_version=rec.latest_version,
                    docs_url=rec.docs_url,
                    github_url=rec.github_url,
                    license_id=rec.license_id,
                    source=rec.source,
                    fetched_at=rec.fetched_at,
                )
        return merged
