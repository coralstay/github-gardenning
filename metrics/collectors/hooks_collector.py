# ---
# title: hooks-collector
# description: 기둥 B 수집기 — ~/.claude/hooks-logs/ 기반 도구 실패율(E_tool), 계획 위반률(V_plan), 초안 승격률(P_draft), 물리 차단률(B_hook) 집계
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-11'
# updated_date: '2026-12-11'
# ---
# [왜] git log만으로는 커밋 전에 에이전트가 겪은 도구 실패·계획 누락·훅 물리 차단 마찰을 볼 수 없다.
# [동작] 입력: hooks-logs 디렉터리 경로 및 선택적 기준 시각(as_of) → 처리: as_of 이하의 nerf-receipts.jsonl · pipeline/*.json · 보조 JSONL · 선택적 hook-blocks.jsonl을 읽기 전용 집계하고 동점자 정렬 키를 고정 → 출력: HookMetrics 불변 모델.
# [확인] tests/test_metrics.py 및 tests/test_regression.py 합성 JSONL·시점 컷오프·동점 정렬 테스트로 확인.
# [한계] claude-code-agile-hooks DRAFT-15가 구현되기 전에는 hook-blocks.jsonl이 없어 B_hook이 None(측정 불가)로 반환된다.
"""Pillar B collector: Claude Code hook telemetry and friction rates."""

from __future__ import annotations

import collections
import datetime
import json
import pathlib
from collections.abc import Iterator

from metrics.models import HookMetrics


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


def _parse_record_ts(raw_ts: object) -> datetime.datetime | None:
    """Parse an ISO-8601 timestamp field from a hook JSONL record into aware datetime."""
    if not isinstance(raw_ts, str) or not raw_ts.strip():
        return None
    normalized = raw_ts.strip()
    if normalized.endswith("Z"):
        normalized = normalized[:-1] + "+00:00"
    try:
        parsed = datetime.datetime.fromisoformat(normalized)
    except ValueError:
        return None
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=datetime.timezone.utc)
    return parsed


def _is_after_cutoff(rec: dict[str, object], as_of_utc: datetime.datetime | None) -> bool:
    """Return True if record has a parseable timestamp strictly after as_of_utc."""
    if as_of_utc is None:
        return False
    rec_ts = _parse_record_ts(rec.get("timestamp") or rec.get("ts"))
    if rec_ts is None:
        return False
    return rec_ts.astimezone(datetime.timezone.utc) > as_of_utc


def _count_jsonl(path: pathlib.Path, as_of_utc: datetime.datetime | None = None) -> int:
    """Count valid JSON object lines in a JSONL file up to optional as_of_utc."""
    return sum(1 for rec in _iter_jsonl(path) if not _is_after_cutoff(rec, as_of_utc))


def collect_hooks_pillar(
    hooks_logs_dir: pathlib.Path,
    as_of: datetime.datetime | None = None,
) -> HookMetrics:
    """Collect Pillar B metrics from ~/.claude/hooks-logs without reading raw prompts or secrets."""
    if not hooks_logs_dir.is_dir():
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

    as_of_utc = (
        (as_of.replace(tzinfo=datetime.timezone.utc) if as_of.tzinfo is None else as_of).astimezone(
            datetime.timezone.utc
        )
        if as_of is not None
        else None
    )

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
        ts = rec.get("timestamp") or rec.get("ts")
        if ts:
            dates.append(str(ts)[:10])

        if event == "PostToolUse":
            post_tool_use += 1
        elif event == "PostToolUseFailure":
            post_tool_failure += 1
            fail_tools[tool] += 1
        elif event == "Stop":
            stop_events += 1
        elif rec.get("failed"):
            post_tool_failure += 1
            fail_tools[tool] += 1

    tool_attempts = post_tool_use + post_tool_failure
    tool_failure_rate = round(100.0 * post_tool_failure / tool_attempts, 2) if tool_attempts > 0 else None

    pipeline_sessions = 0
    edited_sessions = 0
    plan_mode_sessions = 0
    plan_approved_sessions = 0
    edited_before_plan_sessions = 0
    drafts_created = 0
    drafts_promoted = 0

    pipe_dir = hooks_logs_dir / "pipeline"
    if pipe_dir.is_dir():
        for pfile in sorted(pipe_dir.glob("*.json")):
            try:
                data = json.loads(pfile.read_text(encoding="utf-8", errors="ignore"))
            except (json.JSONDecodeError, OSError):
                continue
            if not isinstance(data, dict):
                continue
            pipeline_sessions += 1
            if data.get("plan_mode_seen"):
                plan_mode_sessions += 1
            if int(data.get("plan_approved_count") or 0) > 0:
                plan_approved_sessions += 1
            if int(data.get("project_edit_count") or 0) > 0:
                edited_sessions += 1
            if data.get("edited_before_plan"):
                edited_before_plan_sessions += 1
            drafts_created += int(data.get("draft_create_count") or 0)
            drafts_promoted += int(data.get("draft_promote_count") or 0)

    unplanned_edit_rate = (
        round(100.0 * edited_before_plan_sessions / edited_sessions, 1) if edited_sessions > 0 else None
    )
    draft_promotion_rate = round(100.0 * drafts_promoted / drafts_created, 1) if drafts_created > 0 else None

    # Auto-detect hook-blocks.jsonl once agile-hooks DRAFT-15 lands
    blocks_path = hooks_logs_dir / "hook-blocks.jsonl"
    if blocks_path.is_file():
        hook_block_events: int | None = _count_jsonl(blocks_path, as_of_utc)
        denom = tool_attempts + stop_events + hook_block_events
        hook_block_rate: float | None = round(100.0 * hook_block_events / denom, 2) if denom > 0 else 0.0
        status = "live"
    else:
        hook_block_events = None
        hook_block_rate = None
        status = "partial" if (tool_attempts > 0 or pipeline_sessions > 0) else "unavailable"

    # Deterministic tie-breaking: count desc, then tool name asc
    top_failed = tuple(sorted(fail_tools.items(), key=lambda kv: (-kv[1], kv[0]))[:5])

    return HookMetrics(
        status=status,
        date_start=min(dates) if dates else None,
        date_end=max(dates) if dates else None,
        post_tool_use=post_tool_use,
        post_tool_failure=post_tool_failure,
        stop_events=stop_events,
        tool_failure_rate_pct=tool_failure_rate,
        top_failed_tools=top_failed,
        pipeline_sessions=pipeline_sessions,
        edited_sessions=edited_sessions,
        plan_mode_sessions=plan_mode_sessions,
        plan_approved_sessions=plan_approved_sessions,
        edited_before_plan_sessions=edited_before_plan_sessions,
        unplanned_edit_rate_pct=unplanned_edit_rate,
        drafts_created=drafts_created,
        drafts_promoted=drafts_promoted,
        draft_promotion_rate_pct=draft_promotion_rate,
        hook_block_events=hook_block_events,
        hook_block_rate_pct=hook_block_rate,
        dead_rules_records=_count_jsonl(hooks_logs_dir / "dead-rules-audit.jsonl", as_of_utc),
        context_hogs_records=_count_jsonl(hooks_logs_dir / "context-hogs.jsonl", as_of_utc),
        config_watch_records=_count_jsonl(hooks_logs_dir / "config-watch.jsonl", as_of_utc),
        dead_end_records=_count_jsonl(hooks_logs_dir / "dead-end-registry.jsonl", as_of_utc),
    )
