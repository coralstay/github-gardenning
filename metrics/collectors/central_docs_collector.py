# ---
# title: central-docs-collector-adapter
# description: ~/central-docs/MANIFEST.json을 읽기 전용 입력으로 바인딩해 수집 문서·프롬프트·L0~L4 계층·궤적·정화·감사 경고를 집계하는 어댑터
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-11'
# updated_date: '2026-12-11'
# ---
# [왜] central-docs-collector가 이미 전수 수집·정화해 둔 MANIFEST.json을 재스캔 없이 입력으로 묶어야 중복 구현과 수집 불일치를 막을 수 있다.
# [동작] 입력: ~/central-docs 디렉터리 또는 MANIFEST.json 경로 → 처리: 읽기 전용 JSON 파싱 후 *.opensource 혼입 건수를 분리 집계하고 카테고리·계층·출처·경고를 정규화 → 출력: CentralDocsMetrics 불변 모델.
# [확인] tests/test_metrics.py 합성 MANIFEST.json 픽스처(정상·경고·부재 3경우) 테스트로 확인.
# [한계] central-docs-collector를 대신 실행하지 않으며, 직전 수집이 생성한 MANIFEST.json 스냅샷 시점의 사실만 읽는다.
"""Read-only adapter binding ~/central-docs/MANIFEST.json as a canonical provenance input."""

from __future__ import annotations

import collections
import json
import pathlib
from typing import Dict, List, Optional, Tuple

from metrics.models import CentralDocsMetrics


def _is_opensource_leak(item: Dict[str, object]) -> bool:
    """Return True if a collected item originated from a symlinked .opensource mirror."""
    project = str(item.get("project") or "")
    rel_path = str(item.get("display_rel_path") or "")
    return (
        project == ".opensource"
        or project.endswith("/.opensource")
        or "/.opensource/" in rel_path
        or rel_path.startswith(".opensource/")
    )


def _sorted_counts(mapping: Dict[str, int]) -> Tuple[Tuple[str, int], ...]:
    """Return deterministic (key, count) pairs sorted by count descending then key ascending."""
    return tuple(sorted(((str(k), int(v)) for k, v in mapping.items()), key=lambda kv: (-kv[1], kv[0])))


def _sorted_key_counts(mapping: Dict[str, int]) -> Tuple[Tuple[str, int], ...]:
    """Return deterministic (key, count) pairs sorted by key ascending (e.g. L0..L4)."""
    return tuple(sorted(((str(k), int(v)) for k, v in mapping.items()), key=lambda kv: kv[0]))


def _unavailable() -> CentralDocsMetrics:
    """Return honest unavailable fallback when MANIFEST.json is missing or unreadable."""
    return CentralDocsMetrics(
        status="unavailable",
        generated_at=None,
        total_files=0,
        clean_files=0,
        opensource_leak_files=0,
        md_files=0,
        non_md_files=0,
        decision_digest_count=0,
        extracted_prompt_count=0,
        preserved_prompt_count=0,
        trajectory_session_count=0,
        trajectory_event_count=0,
        git_commit_count=0,
        redaction_total=0,
        counts_by_category=(),
        clean_counts_by_category=(),
        counts_by_hierarchy=(),
        counts_by_origin_scope=(),
        audit_warnings=(),
    )


def collect_central_docs_pillar(central_docs_path: Optional[pathlib.Path]) -> CentralDocsMetrics:
    """Read ~/central-docs/MANIFEST.json and normalize provenance & audit metrics."""
    if central_docs_path is None:
        return _unavailable()

    manifest_path = (
        central_docs_path / "MANIFEST.json" if central_docs_path.is_dir() else central_docs_path
    )
    if not manifest_path.is_file():
        return _unavailable()

    try:
        raw = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return _unavailable()

    if not isinstance(raw, dict):
        return _unavailable()

    items_raw = raw.get("items")
    items: List[Dict[str, object]] = (
        [it for it in items_raw if isinstance(it, dict)] if isinstance(items_raw, list) else []
    )

    clean_cats: collections.Counter[str] = collections.Counter()
    origin_scopes: collections.Counter[str] = collections.Counter()
    md_files = 0
    non_md_files = 0
    opensource_leak_files = 0

    for item in items:
        ext = str(item.get("extension") or "").lower()
        if ext == ".md":
            md_files += 1
        else:
            non_md_files += 1

        scope = str(item.get("origin_scope") or "unknown")
        origin_scopes[scope] += 1

        if _is_opensource_leak(item):
            opensource_leak_files += 1
        else:
            cat = str(item.get("category") or "unknown")
            clean_cats[cat] += 1

    total_files = int(raw.get("total_count") if raw.get("total_count") is not None else len(items))
    clean_files = max(0, len(items) - opensource_leak_files) if items else total_files

    raw_cats_obj = raw.get("counts_by_category")
    raw_cats = raw_cats_obj if isinstance(raw_cats_obj, dict) else {}
    raw_hier_obj = raw.get("counts_by_hierarchy")
    raw_hier = raw_hier_obj if isinstance(raw_hier_obj, dict) else {}

    redaction_obj = raw.get("redaction_stats")
    redaction_total = (
        sum(int(v) for v in redaction_obj.values() if isinstance(v, (int, float)))
        if isinstance(redaction_obj, dict)
        else 0
    )

    warnings_raw = raw.get("audit_warnings")
    audit_warnings = (
        tuple(str(w) for w in warnings_raw) if isinstance(warnings_raw, list) else ()
    )

    status = "warn" if (audit_warnings or opensource_leak_files > 0) else "live"

    return CentralDocsMetrics(
        status=status,
        generated_at=str(raw["generated_at"]) if raw.get("generated_at") else None,
        total_files=total_files,
        clean_files=clean_files,
        opensource_leak_files=opensource_leak_files,
        md_files=md_files,
        non_md_files=non_md_files,
        decision_digest_count=int(raw.get("decision_digest_count") or 0),
        extracted_prompt_count=int(raw.get("extracted_prompt_count") or 0),
        preserved_prompt_count=int(raw.get("preserved_prompt_count") or 0),
        trajectory_session_count=int(raw.get("trajectory_session_count") or 0),
        trajectory_event_count=int(raw.get("trajectory_event_count") or 0),
        git_commit_count=int(raw.get("git_commit_count") or 0),
        redaction_total=redaction_total,
        counts_by_category=_sorted_counts(raw_cats),
        clean_counts_by_category=_sorted_counts(dict(clean_cats)),
        counts_by_hierarchy=_sorted_key_counts(raw_hier),
        counts_by_origin_scope=_sorted_counts(dict(origin_scopes)),
        audit_warnings=audit_warnings,
    )
