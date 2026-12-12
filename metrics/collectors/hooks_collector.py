# ---
# title: hooks-collector
# description: 기둥 B 수집기 — ~/.claude/hooks-logs/ 기반 E_tool·V_plan·P_draft·B_hook 집계
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-11'
# updated_date: '2026-12-12'
# ---
# [왜] git log만으로는 커밋 전에 에이전트가 겪은 도구 실패·계획 누락·훅 물리 차단
#   마찰을 볼 수 없다.
# [동작] 입력: hooks-logs 경로 및 선택적 as_of → 처리: as_of 이하의 nerf-receipts·
#   pipeline·보조 JSONL·hook-blocks를 읽기 전용 집계 → 출력: HookMetrics 불변 모델.
# [확인] tests/test_metrics.py·test_regression.py 합성 JSONL·as_of 컷오프로 확인.
# [한계] agile-hooks DRAFT-15 전에는 hook-blocks.jsonl 부재로 B_hook이 None으로 남는다.
"""Pillar B collector: Claude Code hook telemetry and friction rates."""

from __future__ import annotations

import collections
import datetime
import json
import pathlib
import re
from collections.abc import Iterator, Sequence

from metrics.models import HookMetrics

_TZ_COMPACT_RE = re.compile(r"([+-]\d{2})(\d{2})$")
_PIPELINE_IMMUTABLE_TS_KEYS = (
    "created_at",
    "started_at",
    "first_project_edit_at",
    "plan_mode_seen_at",
    "plan_approved_at",
    "warned_at",
    "timestamp",
    "ts",
)
_PIPELINE_MUTABLE_TS_KEYS = (
    "updated_at",
    "ended_at",
    "last_event_at",
)


def _iter_jsonl(path: pathlib.Path) -> Iterator[dict[str, object]]:
    """Yield valid JSON dict records from a JSONL file (skipping malformed lines)."""
    if not path.is_file():
        return
    with path.open("r", encoding="utf-8", errors="ignore") as handle:
        for raw_line in handle:
            line = raw_line.strip()
            if not line:
                continue
            try:
                parsed = json.loads(line)
            except json.JSONDecodeError:
                continue
            if isinstance(parsed, dict):
                yield parsed


def _parse_iso_ts(raw_ts: str) -> datetime.datetime | None:
    normalized = raw_ts.strip()
    if not normalized:
        return None
    if normalized.endswith(("Z", "z")):
        normalized = normalized[:-1] + "+00:00"
    elif _TZ_COMPACT_RE.search(normalized):
        normalized = _TZ_COMPACT_RE.sub(r"\1:\2", normalized)
    try:
        parsed = datetime.datetime.fromisoformat(normalized)
    except ValueError:
        return None
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=datetime.timezone.utc)
    return parsed.astimezone(datetime.timezone.utc)


def _parse_record_ts(raw_ts: object) -> datetime.datetime | None:
    """Parse ISO-8601 string or numeric Unix epoch (sec/ms) into a timezone-aware UTC datetime."""
    if isinstance(raw_ts, bool):
        return None
    if isinstance(raw_ts, (int, float)):
        val = float(raw_ts)
        if val > 1e12:
            val /= 1000.0
        try:
            return datetime.datetime.fromtimestamp(val, tz=datetime.timezone.utc)
        except (OverflowError, OSError, ValueError):
            return None
    if isinstance(raw_ts, str):
        return _parse_iso_ts(raw_ts)
    return None


def _is_after_cutoff(rec: dict[str, object], as_of_utc: datetime.datetime | None) -> bool:
    """Return True if record timestamp is strictly after as_of_utc (fail-closed on bad ts)."""
    if as_of_utc is None:
        return False
    raw_ts = rec.get("timestamp") if "timestamp" in rec else rec.get("ts")
    if raw_ts is None or raw_ts == "":
        return False
    rec_ts = _parse_record_ts(raw_ts)
    return True if rec_ts is None else rec_ts > as_of_utc


def _collect_ts_values(
    data: dict[str, object],
    keys: Sequence[str],
) -> tuple[bool, list[datetime.datetime]]:
    saw_field = False
    parsed_list: list[datetime.datetime] = []
    for key in keys:
        if key in data and data[key] not in (None, ""):
            saw_field = True
            parsed = _parse_record_ts(data[key])
            if parsed is not None:
                parsed_list.append(parsed)
    return saw_field, parsed_list


def _pipeline_is_after_cutoff(
    data: dict[str, object],
    path: pathlib.Path,
    as_of_utc: datetime.datetime | None,
) -> bool:
    """Return True if a pipeline session JSON started after as_of_utc (fail-closed)."""
    if as_of_utc is None:
        return False
    saw_imm, imm_ts = _collect_ts_values(data, _PIPELINE_IMMUTABLE_TS_KEYS)
    if imm_ts:
        return min(imm_ts) > as_of_utc
    saw_mut, mut_ts = _collect_ts_values(data, _PIPELINE_MUTABLE_TS_KEYS)
    if mut_ts:
        return mut_ts[0] > as_of_utc
    if saw_imm or saw_mut:
        return True
    try:
        mtime_dt = datetime.datetime.fromtimestamp(path.stat().st_mtime, tz=datetime.timezone.utc)
        return mtime_dt > as_of_utc
    except OSError:
        return False


def _safe_int(value: object) -> int:
    """Safely coerce a JSON field to int (returning 0 on malformed values)."""
    if isinstance(value, bool) or value is None:
        return 0
    if isinstance(value, int):
        return value
    if isinstance(value, float):
        return int(value)
    if isinstance(value, str):
        try:
            return int(value.strip())
        except ValueError:
            return 0
    return 0


def _count_jsonl(path: pathlib.Path, as_of_utc: datetime.datetime | None = None) -> int:
    """Count valid JSON object lines in a JSONL file up to optional as_of_utc."""
    return sum(1 for rec in _iter_jsonl(path) if not _is_after_cutoff(rec, as_of_utc))


def _safe_is_dir(path: pathlib.Path) -> bool:
    try:
        return path.is_dir()
    except OSError:
        return False


def _safe_is_file(path: pathlib.Path) -> bool:
    try:
        return path.is_file()
    except OSError:
        return False


def _collect_receipts(
    hooks_logs_dir: pathlib.Path,
    as_of_utc: datetime.datetime | None,
) -> tuple[int, int, int, collections.Counter[str], list[str]]:
    post_tool_use = 0
    post_tool_failure = 0
    stop_events = 0
    fail_tools: collections.Counter[str] = collections.Counter()
    dates: list[str] = []
    for rec in _iter_jsonl(hooks_logs_dir / "nerf-receipts.jsonl"):
        if _is_after_cutoff(rec, as_of_utc):
            continue
        event = str(rec.get("event") or rec.get("hook_event_name") or "unknown")
        tool = str(rec.get("tool_name") or rec.get("tool") or "unknown")
        raw_ts = rec.get("timestamp") if "timestamp" in rec else rec.get("ts")
        parsed_ts = _parse_record_ts(raw_ts)
        if parsed_ts is not None:
            dates.append(parsed_ts.strftime("%Y-%m-%d"))
        if event == "PostToolUse":
            post_tool_use += 1
        elif event == "PostToolUseFailure" or (event != "Stop" and rec.get("failed")):
            post_tool_failure += 1
            fail_tools[tool] += 1
        elif event == "Stop":
            stop_events += 1
    return post_tool_use, post_tool_failure, stop_events, fail_tools, dates


def _read_session_dict(pfile: pathlib.Path) -> dict[str, object] | None:
    try:
        data = json.loads(pfile.read_text(encoding="utf-8", errors="ignore"))
    except (json.JSONDecodeError, OSError):
        return None
    return data if isinstance(data, dict) else None


def _collect_pipeline_sessions(
    hooks_logs_dir: pathlib.Path,
    as_of_utc: datetime.datetime | None,
) -> tuple[int, int, int, int, int, int, int]:
    pipe_dir = hooks_logs_dir / "pipeline"
    if not _safe_is_dir(pipe_dir):
        return (0, 0, 0, 0, 0, 0, 0)
    sessions = edited = plan_mode = plan_ok = unplanned = d_created = d_promoted = 0
    for pfile in sorted(pipe_dir.glob("*.json")):
        data = _read_session_dict(pfile)
        if data is None or _pipeline_is_after_cutoff(data, pfile, as_of_utc):
            continue
        sessions += 1
        plan_mode += 1 if data.get("plan_mode_seen") else 0
        plan_ok += 1 if _safe_int(data.get("plan_approved_count")) > 0 else 0
        if _safe_int(data.get("project_edit_count")) > 0:
            edited += 1
            if data.get("edited_before_plan"):
                unplanned += 1
        d_created += max(0, _safe_int(data.get("draft_create_count")))
        d_promoted += max(0, _safe_int(data.get("draft_promote_count")))
    return (sessions, edited, plan_mode, plan_ok, unplanned, d_created, d_promoted)


def _collect_hook_blocks(
    hooks_logs_dir: pathlib.Path,
    as_of_utc: datetime.datetime | None,
    *,
    tool_attempts: int,
    stop_events: int,
    pipeline_sessions: int,
) -> tuple[int | None, float | None, str]:
    blocks_path = hooks_logs_dir / "hook-blocks.jsonl"
    if not _safe_is_file(blocks_path):
        has_any = tool_attempts > 0 or stop_events > 0 or pipeline_sessions > 0
        return None, None, ("partial" if has_any else "unavailable")
    total_blocks = 0
    non_stop_blocks = 0
    for rec in _iter_jsonl(blocks_path):
        if _is_after_cutoff(rec, as_of_utc):
            continue
        total_blocks += 1
        ev = str(rec.get("event") or rec.get("hook_event_name") or "")
        if ev != "Stop":
            non_stop_blocks += 1
    stop_extra = 0 if stop_events > 0 else (total_blocks - non_stop_blocks)
    denom = tool_attempts + stop_events + non_stop_blocks + stop_extra
    if denom > 0:
        return total_blocks, round(100.0 * total_blocks / denom, 2), "live"
    return None, None, ("partial" if pipeline_sessions > 0 else "unavailable")


def _unavailable_hooks() -> HookMetrics:
    return HookMetrics(
        status="unavailable",
        date_start=None,
        date_end=None,
        post_tool_use=0,
        post_tool_failure=0,
        stop_events=0,
        tool_failure_rate_pct=None,
        top_failed_tools=(),
        pipeline_sessions=0,
        edited_sessions=0,
        plan_mode_sessions=0,
        plan_approved_sessions=0,
        edited_before_plan_sessions=0,
        unplanned_edit_rate_pct=None,
        drafts_created=0,
        drafts_promoted=0,
        draft_promotion_rate_pct=None,
        hook_block_events=None,
        hook_block_rate_pct=None,
        dead_rules_records=0,
        context_hogs_records=0,
        config_watch_records=0,
        dead_end_records=0,
    )


def _to_utc(as_of: datetime.datetime | None) -> datetime.datetime | None:
    if as_of is None:
        return None
    aware = as_of.replace(tzinfo=datetime.timezone.utc) if as_of.tzinfo is None else as_of
    return aware.astimezone(datetime.timezone.utc)


def _pct(num: int, denom: int) -> float | None:
    return round(100.0 * num / denom, 2) if denom > 0 else None


def collect_hooks_pillar(
    hooks_logs_dir: pathlib.Path,
    as_of: datetime.datetime | None = None,
) -> HookMetrics:
    """Collect Pillar B metrics from ~/.claude/hooks-logs without reading raw prompts/secrets."""
    if not _safe_is_dir(hooks_logs_dir):
        return _unavailable_hooks()

    as_of_utc = _to_utc(as_of)
    ptu, ptf, stops, fail_tools, dates = _collect_receipts(hooks_logs_dir, as_of_utc)
    attempts = ptu + ptf
    sessions, edited, p_mode, p_ok, unplanned, d_cre, d_pro = _collect_pipeline_sessions(
        hooks_logs_dir, as_of_utc
    )
    b_events, b_rate, status = _collect_hook_blocks(
        hooks_logs_dir,
        as_of_utc,
        tool_attempts=attempts,
        stop_events=stops,
        pipeline_sessions=sessions,
    )
    top_failed = tuple(sorted(fail_tools.items(), key=lambda kv: (-kv[1], kv[0]))[:5])
    return HookMetrics(
        status=status,
        date_start=min(dates) if dates else None,
        date_end=max(dates) if dates else None,
        post_tool_use=ptu,
        post_tool_failure=ptf,
        stop_events=stops,
        tool_failure_rate_pct=_pct(ptf, attempts),
        top_failed_tools=top_failed,
        pipeline_sessions=sessions,
        edited_sessions=edited,
        plan_mode_sessions=p_mode,
        plan_approved_sessions=p_ok,
        edited_before_plan_sessions=unplanned,
        unplanned_edit_rate_pct=_pct(unplanned, edited),
        drafts_created=d_cre,
        drafts_promoted=d_pro,
        draft_promotion_rate_pct=_pct(d_pro, d_cre),
        hook_block_events=b_events,
        hook_block_rate_pct=b_rate,
        dead_rules_records=_count_jsonl(hooks_logs_dir / "dead-rules-audit.jsonl", as_of_utc),
        context_hogs_records=_count_jsonl(hooks_logs_dir / "context-hogs.jsonl", as_of_utc),
        config_watch_records=_count_jsonl(hooks_logs_dir / "config-watch.jsonl", as_of_utc),
        dead_end_records=_count_jsonl(hooks_logs_dir / "dead-end-registry.jsonl", as_of_utc),
    )
