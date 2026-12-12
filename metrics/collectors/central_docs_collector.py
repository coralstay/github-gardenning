# ---
# title: central-docs-collector-adapter
# description: ~/central-docs/MANIFEST.json 읽기 전용 바인딩·집계 어댑터
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-11'
# updated_date: '2026-12-12'
# ---
# [왜] MANIFEST.json을 재스캔 없이 입력으로 묶되, 파일 부재(unavailable)와 손상(corrupt)을
#   엄격히 구분해야 게이트 우회를 막을 수 있다.
# [동작] 입력: ~/central-docs 디렉터리 또는 MANIFEST.json 경로 → 처리: JSON·타입 검증 후
#   .opensource 혼입을 분리 집계하고 카테고리·계층·출처·경고 정규화 → 출력: CentralDocsMetrics.
# [확인] tests/test_metrics.py·test_regression.py 정상·경고·부재·손상 픽스처로 확인.
# [한계] central-docs-collector를 대신 실행하지 않고 직전 수집된 MANIFEST.json만 읽는다.
"""Read-only adapter binding ~/central-docs/MANIFEST.json as a canonical provenance input."""

from __future__ import annotations

import collections
import json
import pathlib

from metrics.models import CentralDocsMetrics


def _is_opensource_leak(item: dict[str, object]) -> bool:
    """Return True if a collected item originated from a symlinked .opensource mirror."""
    project = str(item.get("project") or "")
    rel_path = str(item.get("display_rel_path") or "")
    return (
        project == ".opensource"
        or project.endswith("/.opensource")
        or "/.opensource/" in project
        or "/.opensource/" in rel_path
        or rel_path.startswith(".opensource/")
    )


def _strict_int(value: object, field: str) -> int:
    """Convert a required count field to int, rejecting booleans and non-numeric strings."""
    if value is None:
        return 0
    if isinstance(value, bool) or not isinstance(value, (int, float, str)):
        raise TypeError(f"invalid integer for `{field}`: {value!r}")
    if isinstance(value, str):
        return int(value.strip())
    return int(value)


def _sorted_counts(mapping: dict[str, object], field: str) -> tuple[tuple[str, int], ...]:
    """Return deterministic (key, count) pairs sorted by count descending then key ascending."""
    parsed = [(str(k), _strict_int(v, f"{field}.{k}")) for k, v in mapping.items()]
    return tuple(sorted(parsed, key=lambda kv: (-kv[1], kv[0])))


def _sorted_key_counts(mapping: dict[str, object], field: str) -> tuple[tuple[str, int], ...]:
    """Return deterministic (key, count) pairs sorted by key ascending (e.g. L0..L4)."""
    parsed = [(str(k), _strict_int(v, f"{field}.{k}")) for k, v in mapping.items()]
    return tuple(sorted(parsed, key=lambda kv: kv[0]))


def _empty(status: str, warnings: tuple[str, ...] = ()) -> CentralDocsMetrics:
    """Return honest unavailable or corrupt fallback model."""
    return CentralDocsMetrics(
        status=status,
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
        audit_warnings=warnings,
    )


def _resolve_manifest_path(central_docs_path: pathlib.Path | None) -> pathlib.Path | None:
    if central_docs_path is None:
        return None
    try:
        manifest_path = (
            central_docs_path / "MANIFEST.json"
            if central_docs_path.is_dir()
            else central_docs_path
        )
        return manifest_path if manifest_path.is_file() else None
    except OSError:
        return None


def _summarize_items(
    items: list[dict[str, object]],
) -> tuple[int, int, int, collections.Counter[str], collections.Counter[str]]:
    clean_cats: collections.Counter[str] = collections.Counter()
    origin_scopes: collections.Counter[str] = collections.Counter()
    md_files = 0
    non_md_files = 0
    opensource_leak_files = 0
    for item in items:
        ext = str(item.get("extension") or "").lower()
        origin_scopes[str(item.get("origin_scope") or "unknown")] += 1
        if _is_opensource_leak(item):
            opensource_leak_files += 1
        else:
            if ext == ".md":
                md_files += 1
            else:
                non_md_files += 1
            clean_cats[str(item.get("category") or "unknown")] += 1
    return md_files, non_md_files, opensource_leak_files, clean_cats, origin_scopes


def _sum_redactions(raw: dict[str, object]) -> int:
    redaction_obj = raw.get("redaction_stats")
    if not isinstance(redaction_obj, dict):
        return 0
    return sum(
        int(v)
        for v in redaction_obj.values()
        if isinstance(v, (int, float)) and not isinstance(v, bool)
    )


def _extract_items(raw: dict[str, object]) -> list[dict[str, object]]:
    items_raw = raw.get("items")
    if items_raw is not None and not isinstance(items_raw, list):
        raise TypeError("`items` must be a list")
    if not isinstance(items_raw, list):
        return []
    return [it for it in items_raw if isinstance(it, dict)]


def _get_int(raw: dict[str, object], key: str) -> int:
    return _strict_int(raw.get(key), key)


def _build_central_docs_metrics(raw: dict[str, object]) -> CentralDocsMetrics:
    items = _extract_items(raw)
    md_files, non_md_files, leak_files, clean_cats, origin_scopes = _summarize_items(items)
    total_files = (
        _strict_int(raw["total_count"], "total_count")
        if raw.get("total_count") is not None
        else len(items)
    )
    clean_files = max(0, len(items) - leak_files) if items else total_files
    raw_cats = raw.get("counts_by_category")
    raw_hier = raw.get("counts_by_hierarchy")
    warnings_raw = raw.get("audit_warnings")
    audit_warnings = tuple(str(w) for w in warnings_raw) if isinstance(warnings_raw, list) else ()
    status = "warn" if (audit_warnings or leak_files > 0) else "live"
    return CentralDocsMetrics(
        status=status,
        generated_at=str(raw["generated_at"]) if raw.get("generated_at") else None,
        total_files=total_files,
        clean_files=clean_files,
        opensource_leak_files=leak_files,
        md_files=md_files,
        non_md_files=non_md_files,
        decision_digest_count=_get_int(raw, "decision_digest_count"),
        extracted_prompt_count=_get_int(raw, "extracted_prompt_count"),
        preserved_prompt_count=_get_int(raw, "preserved_prompt_count"),
        trajectory_session_count=_get_int(raw, "trajectory_session_count"),
        trajectory_event_count=_get_int(raw, "trajectory_event_count"),
        git_commit_count=_get_int(raw, "git_commit_count"),
        redaction_total=_sum_redactions(raw),
        counts_by_category=_sorted_counts(
            raw_cats if isinstance(raw_cats, dict) else {}, "counts_by_category"
        ),
        clean_counts_by_category=_sorted_counts(dict(clean_cats), "clean_counts_by_category"),
        counts_by_hierarchy=_sorted_key_counts(
            raw_hier if isinstance(raw_hier, dict) else {}, "counts_by_hierarchy"
        ),
        counts_by_origin_scope=_sorted_counts(dict(origin_scopes), "counts_by_origin_scope"),
        audit_warnings=audit_warnings,
    )


def collect_central_docs_pillar(central_docs_path: pathlib.Path | None) -> CentralDocsMetrics:
    """Read ~/central-docs/MANIFEST.json and normalize provenance & audit metrics."""
    manifest_path = _resolve_manifest_path(central_docs_path)
    if manifest_path is None:
        return _empty("unavailable")
    try:
        raw = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return _empty("corrupt", (f"MANIFEST.json parse error: {exc}",))
    if not isinstance(raw, dict):
        return _empty("corrupt", ("MANIFEST.json root must be a JSON object",))
    try:
        return _build_central_docs_metrics(raw)
    except (ValueError, TypeError) as exc:
        return _empty("corrupt", (f"MANIFEST.json schema error: {exc}",))
