# ---
# title: garden-reconcile-core
# description: G2-c 로컬 리컨실러 순수 함수형 코어(지문·엣지 전이·브랜치 검증·plist XML)
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] 알림 피로 억제(Silence on Green + Cooldown), 실패 지문 계산, 브랜치 보호 규칙,
#   launchd plist 생성을 I/O 없는 순수 함수로 분리해 결정론적 검증을 보장한다.
# [동작] 입력: check JSON 페이로드·이전 상태·시각·쿨다운 → 처리: 실패 지문 계산 및
#   상태 전이(CLEAN/RECOVERED/DEGRADED/STILL_DEGRADED) 판정 → 출력: ReconcileDecision.
# [확인] tests/test_reconcile.py 상태 전이·쿨다운·plist XML·순수 코어 AST 검증으로 확인.
# [한계] 실제 git worktree·gh PR·서브프로세스·파일 영속화는 garden.reconcile.shell에 위임.
"""Pure functional core for G2-c edge-triggered reconciliation and LaunchAgent XML rendering."""

from __future__ import annotations

import datetime
import hashlib
import re
from collections.abc import Sequence
from dataclasses import asdict, dataclass
from typing import Any
from xml.sax.saxutils import escape as xml_escape

TOOL_NAME = "garden-reconcile"
DEFAULT_BRANCH = "chore/garden-sync"
DEFAULT_COOLDOWN_HOURS = 24.0
SYNCABLE_CHECK_IDS: frozenset[str] = frozenset(
    {"markers.drift", "badges.drift", "mirror.profile_readme"}
)

_SAFE_BRANCH_RE = re.compile(r"^[a-z0-9._-]+(?:/[a-z0-9._-]+)*$")
_FORBIDDEN_BRANCHES: frozenset[str] = frozenset({"main", "master", "head"})


@dataclass(frozen=True)
class ReconcileDecision:
    """Edge-triggered notification and reconciliation verdict."""

    status: str  # "CLEAN" | "RECOVERED" | "DEGRADED" | "STILL_DEGRADED"
    failed_checks: tuple[str, ...]
    fingerprint: str
    syncable_only: bool
    notify: bool
    suppressed: bool
    pr_action: str  # "none" | "dry_run_pr" | "opened" | "updated" | "skipped_non_syncable" | ...
    detail: str

    def to_dict(self) -> dict[str, Any]:
        """Serialize ReconcileDecision to canonical JSON dictionary."""
        return {
            "schema_version": "1.0.0",
            "tool": TOOL_NAME,
            **asdict(self),
        }


def compute_failure_fingerprint(
    check_payload: dict[str, Any],
) -> tuple[tuple[str, ...], str, bool]:
    """Extract sorted failed check IDs, stable SHA-256 fingerprint, and syncable-only flag."""
    results = check_payload.get("results", [])
    failed_ids: list[str] = []
    finger_parts: list[str] = []
    if isinstance(results, list):
        for item in results:
            if not isinstance(item, dict) or item.get("status") != "FAIL":
                continue
            cid = str(item.get("check_id", "unknown"))
            failed_ids.append(cid)
            summary = str(item.get("summary", ""))
            details = item.get("details", [])
            det_str = "|".join(str(d) for d in details) if isinstance(details, list) else ""
            finger_parts.append(f"{cid}:{summary}:{det_str}")
    failed_ids.sort()
    finger_parts.sort()
    digest = (
        hashlib.sha256("\n".join(finger_parts).encode("utf-8")).hexdigest()[:16]
        if finger_parts
        else ""
    )
    syncable_only = bool(failed_ids) and all(cid in SYNCABLE_CHECK_IDS for cid in failed_ids)
    return tuple(failed_ids), digest, syncable_only


def merge_gate_audit_failures(
    failed_checks: tuple[str, ...],
    fingerprint: str,
    ga_failures: Sequence[str],
    ga_fp_parts: Sequence[str],
) -> tuple[tuple[str, ...], str, bool]:
    """Merge gate-audit failure IDs and fingerprint parts into the check verdict."""
    merged = tuple(sorted(set(failed_checks) | set(ga_failures)))
    fp_basis = f"{fingerprint}|{'|'.join(ga_fp_parts)}"
    digest = hashlib.sha256(fp_basis.encode("utf-8")).hexdigest()[:16]
    return merged, digest, False


def _is_within_cooldown(
    prev_notified_raw: object,
    now_utc: datetime.datetime,
    cooldown_hours: float,
) -> bool:
    if not isinstance(prev_notified_raw, str) or not prev_notified_raw:
        return False
    try:
        iso = (
            prev_notified_raw[:-1] + "+00:00"
            if prev_notified_raw.endswith("Z")
            else prev_notified_raw
        )
        prev_dt = datetime.datetime.fromisoformat(iso)
        if prev_dt.tzinfo is None:
            prev_dt = prev_dt.replace(tzinfo=datetime.timezone.utc)
        elapsed_h = (now_utc - prev_dt.astimezone(datetime.timezone.utc)).total_seconds() / 3600.0
        return elapsed_h < cooldown_hours
    except ValueError:
        return False


def _clean_decision(prev_status: str) -> ReconcileDecision:
    if prev_status in ("DEGRADED", "STILL_DEGRADED"):
        return ReconcileDecision(
            status="RECOVERED",
            failed_checks=(),
            fingerprint="",
            syncable_only=False,
            notify=False,
            suppressed=False,
            pr_action="none",
            detail="all checks green again (recovered silently)",
        )
    return ReconcileDecision(
        status="CLEAN",
        failed_checks=(),
        fingerprint="",
        syncable_only=False,
        notify=False,
        suppressed=False,
        pr_action="none",
        detail="all checks green (silent)",
    )


def evaluate_transition(
    prev_state: dict[str, Any] | None,
    failed_checks: tuple[str, ...],
    fingerprint: str,
    syncable_only: bool,
    now_utc: datetime.datetime,
    cooldown_hours: float = DEFAULT_COOLDOWN_HOURS,
) -> ReconcileDecision:
    """Apply edge-triggered anti-alert-fatigue transition rules (Silence on Green + Cooldown)."""
    prev_status = str((prev_state or {}).get("status", "CLEAN"))
    prev_fp = str((prev_state or {}).get("fingerprint", ""))
    prev_notified_raw = (prev_state or {}).get("last_notified_at")

    if not failed_checks:
        return _clean_decision(prev_status)

    if prev_status not in ("DEGRADED", "STILL_DEGRADED") or prev_fp != fingerprint:
        return ReconcileDecision(
            status="DEGRADED",
            failed_checks=failed_checks,
            fingerprint=fingerprint,
            syncable_only=syncable_only,
            notify=True,
            suppressed=False,
            pr_action="none",
            detail=f"state transition to FAIL ({', '.join(failed_checks)})",
        )

    if _is_within_cooldown(prev_notified_raw, now_utc, cooldown_hours):
        return ReconcileDecision(
            status="STILL_DEGRADED",
            failed_checks=failed_checks,
            fingerprint=fingerprint,
            syncable_only=syncable_only,
            notify=False,
            suppressed=True,
            pr_action="none",
            detail=f"same failure ({fingerprint}) suppressed within {cooldown_hours:g}h cooldown",
        )

    return ReconcileDecision(
        status="STILL_DEGRADED",
        failed_checks=failed_checks,
        fingerprint=fingerprint,
        syncable_only=syncable_only,
        notify=True,
        suppressed=False,
        pr_action="none",
        detail=f"cooldown elapsed; reminder for persistent failure ({', '.join(failed_checks)})",
    )


def validate_branch_name(branch: str) -> str | None:
    """Reject option injection, path traversal, and direct pushes to protected default branches."""
    raw = branch.strip()
    if not raw or raw.startswith("-") or ".." in raw or "//" in raw or raw.endswith("."):
        return f"invalid branch name: {branch!r}"
    low = raw.lower()
    if low in _FORBIDDEN_BRANCHES or low.startswith("refs/"):
        return f"refusing protected or ref-qualified branch: {branch!r}"
    if not _SAFE_BRANCH_RE.match(raw):
        return f"branch contains disallowed characters: {branch!r}"
    return None


def render_launchd_plist_xml(
    repo_root: str,
    log_dir: str,
    *,
    interval_seconds: int = 21600,
    open_pr: bool = False,
    with_gate_audit: bool = False,
) -> str:
    """Render XML-escaped macOS LaunchAgent plist template for periodic quiet reconciliation."""
    script = f"{repo_root.rstrip('/')}/scripts/garden-reconcile.py"
    args = ["/usr/bin/python3", script]
    if open_pr:
        args.append("--open-pr")
    if with_gate_audit:
        args.append("--with-gate-audit")
    arg_xml = "\n".join(f"    <string>{xml_escape(a)}</string>" for a in args)
    esc_log_dir = xml_escape(log_dir)
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" '
        '"http://www.apple.com/DTDs/PropertyList-1.0.dtd">\n'
        '<plist version="1.0">\n'
        "<dict>\n"
        "  <key>Label</key>\n"
        "  <string>com.coralstay.github-gardenning.reconcile</string>\n"
        "  <key>ProgramArguments</key>\n"
        "  <array>\n"
        f"{arg_xml}\n"
        "  </array>\n"
        "  <key>StartInterval</key>\n"
        f"  <integer>{int(interval_seconds)}</integer>\n"
        "  <key>RunAtLoad</key>\n"
        "  <false/>\n"
        "  <key>StandardOutPath</key>\n"
        f"  <string>{esc_log_dir}/reconcile.out.log</string>\n"
        "  <key>StandardErrorPath</key>\n"
        f"  <string>{esc_log_dir}/reconcile.err.log</string>\n"
        "</dict>\n"
        "</plist>\n"
    )


def with_pr_outcome(
    decision: ReconcileDecision,
    pr_action: str,
    detail: str,
) -> ReconcileDecision:
    """Return a copy of decision updated with the executed PR action and detail."""
    return ReconcileDecision(
        status=decision.status,
        failed_checks=decision.failed_checks,
        fingerprint=decision.fingerprint,
        syncable_only=decision.syncable_only,
        notify=decision.notify,
        suppressed=decision.suppressed,
        pr_action=pr_action,
        detail=detail,
    )


def decision_exit_code(decision: ReconcileDecision) -> int:
    """Map final ReconcileDecision to POSIX exit code (0=clean/handled, 1=actionable)."""
    if decision.pr_action == "failed":
        return 1
    handled = ("opened", "updated", "dry_run_pr")
    if decision.failed_checks and decision.notify and decision.pr_action not in handled:
        return 1
    return 0
