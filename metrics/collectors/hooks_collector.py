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
# [동작] 입력: hooks-logs 디렉터리 경로 → 처리: nerf-receipts.jsonl · pipeline/*.json · 보조 JSONL · 선택적 hook-blocks.jsonl을 읽기 전용 집계 → 출력: HookMetrics 불변 모델.
# [확인] tests/test_metrics.py 합성 JSONL 픽스처(hook-blocks 부재/존재 두 경우) 테스트로 확인.
# [한계] claude-code-agile-hooks DRAFT-15가 구현되기 전에는 hook-blocks.jsonl이 없어 B_hook이 None(측정 불가)로 반환된다.
"""Pillar B collector: Claude Code hook telemetry and friction rates."""

from __future__ import annotations

import collections
import json
import pathlib
from typing import Dict, Iterator, List, Optional, Tuple

from metrics.models import HookMetrics


def _iter_jsonl(path: pathlib.Path) -> Iterator[Dict[str, object]]:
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


def _count_jsonl(path: pathlib.Path) -> int:
    """Count valid JSON object lines in a JSONL file."""
    return sum(1 for _ in _iter_jsonl(path))


def collect_hooks_pillar(hooks_logs_dir: pathlib.Path) -> HookMetrics:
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

    post_tool_use = 0
    post_tool_failure = 0
    stop_events = 0
    fail_tools: collections.Counter[str] = collections.Counter()
    dates: List[str] = []

    for rec in _iter_jsonl(hooks_logs_dir / "nerf-receipts.jsonl"):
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
        hook_block_events: Optional[int] = _count_jsonl(blocks_path)
        denom = tool_attempts + stop_events + hook_block_events
        hook_block_rate: Optional[float] = round(100.0 * hook_block_events / denom, 2) if denom > 0 else 0.0
        status = "live"
    else:
        hook_block_events = None
        hook_block_rate = None
        status = "partial" if (tool_attempts > 0 or pipeline_sessions > 0) else "unavailable"

    return HookMetrics(
        status=status,
        date_start=min(dates) if dates else None,
        date_end=max(dates) if dates else None,
        post_tool_use=post_tool_use,
        post_tool_failure=post_tool_failure,
        stop_events=stop_events,
        tool_failure_rate_pct=tool_failure_rate,
        top_failed_tools=tuple(fail_tools.most_common(5)),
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
        dead_rules_records=_count_jsonl(hooks_logs_dir / "dead-rules-audit.jsonl"),
        context_hogs_records=_count_jsonl(hooks_logs_dir / "context-hogs.jsonl"),
        config_watch_records=_count_jsonl(hooks_logs_dir / "config-watch.jsonl"),
        dead_end_records=_count_jsonl(hooks_logs_dir / "dead-end-registry.jsonl"),
    )
