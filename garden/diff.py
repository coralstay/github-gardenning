# ---
# title: garden-diff
# description: 두 WorkspaceSnapshot/GardenBundle 간의 3×3 셀 이동·질 판정 변화·기둥 A/B/C·central-docs 증감을 결정론적으로 비교하는 스냅샷 diff 엔진
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] 단일 시점 스냅샷만으로는 3×3 셀 이동·재작업률(Q_fix)·도구 실패율(E_tool)·오픈소스 혼입 증가 같은 추세 악화/개선을 기계적으로 포착할 수 없다.
# [동작] 입력: 기준(base)과 대상(target) WorkspaceSnapshot(또는 GardenBundle JSON) → 처리: 전역 합계·저장소별 셀/질 변화·기둥 B/C·central-docs 증감 및 회귀/개선 항목 산출 → 출력: SnapshotDiff(Markdown 표 또는 --json 순수 JSON, 선택적 --fail-on-regression exit 1).
# [확인] tests/test_garden.py·tests/test_cli_contract.py·tests/test_properties.py 항등성(diff(A,A)==0)·반대칭성(diff(A,B)==-diff(B,A)) 테스트로 확인.
# [한계] 두 스냅샷의 창 길이(short_window_days/long_window_days)가 다르면 수치 증감 해석에 주의가 필요하며(경고 필드로 명시), 시계열 통계 회귀(회귀선 추정)는 범위 밖이다.
"""Deterministic snapshot-to-snapshot metric diff engine (`garden diff`)."""

from __future__ import annotations

import json
import pathlib
from dataclasses import asdict, dataclass
from typing import Any

from metrics.models import WorkspaceSnapshot

QUALITY_SEVERITY: dict[str, int] = {
    "low_sample": -1,
    "healthy": 0,
    "watch": 1,
    "rework_alert": 2,
}


@dataclass(frozen=True)
class CellMove:
    """3x3 operating matrix cell transition for one repository."""

    repo_name: str
    old_cell: str
    new_cell: str
    old_warning: bool
    new_warning: bool


@dataclass(frozen=True)
class QualityMove:
    """Quality status transition for one repository."""

    repo_name: str
    old_status: str
    new_status: str
    old_q_fix_pct: float
    new_q_fix_pct: float


@dataclass(frozen=True)
class SnapshotDiff:
    """Structured deterministic delta between base and target workspace snapshots."""

    base_generated_at: str
    target_generated_at: str
    window_mismatch: bool
    has_changes: bool
    repo_count_delta: int
    commits_long_delta: int
    work_long_delta: int
    fix_long_delta: int
    global_o_proc_delta_pct: float
    global_q_fix_delta_pct: float
    warning_cells_delta: int
    rework_alerts_delta: int
    repos_added: tuple[str, ...]
    repos_removed: tuple[str, ...]
    cell_moves: tuple[CellMove, ...]
    quality_moves: tuple[QualityMove, ...]
    e_tool_delta_pct: float | None
    v_plan_delta_pct: float | None
    p_draft_delta_pct: float | None
    b_hook_delta_pct: float | None
    r_net_delta_pct: float | None
    r_tail_delta_pct: float | None
    r_verdict_delta_pct: float | None
    clean_files_delta: int | None
    opensource_leak_delta: int | None
    extracted_prompts_delta: int | None
    trajectory_sessions_delta: int | None
    regressions: tuple[str, ...]
    improvements: tuple[str, ...]

    def to_dict(self) -> dict[str, object]:
        """Serialize SnapshotDiff with Agent-Ergonomic summary and verdict."""
        base = asdict(self)
        verdict = "REGRESSION" if self.regressions else ("CHANGED" if self.has_changes else "UNCHANGED")
        return {
            "schema_version": "1.0.0",
            "tool": "garden",
            "command": "diff",
            "verdict": verdict,
            "summary": {
                "has_changes": self.has_changes,
                "regressions": len(self.regressions),
                "improvements": len(self.improvements),
                "cell_moves": len(self.cell_moves),
                "quality_moves": len(self.quality_moves),
            },
            **base,
        }


def load_snapshot_from_json(path: pathlib.Path) -> WorkspaceSnapshot:
    """Load a WorkspaceSnapshot from either a GardenBundle JSON or standalone WorkspaceSnapshot JSON."""
    raw = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(raw, dict):
        raise TypeError(f"Snapshot JSON root must be an object: {path}")
    if "snapshot" in raw and isinstance(raw["snapshot"], dict):
        return WorkspaceSnapshot.from_dict(raw["snapshot"])
    return WorkspaceSnapshot.from_dict(raw)


def _opt_delta(old: float | None, new: float | None, decimals: int) -> float | None:
    if old is None or new is None:
        return None
    val = round(new - old, decimals)
    return 0.0 if val == 0.0 else val


def _zero_norm(val: float) -> float:
    return 0.0 if val == 0.0 else val


def _global_rates(snap: WorkspaceSnapshot) -> tuple[int, int, int, int, float, float]:
    tot_c = sum(m.commits_long for m in snap.repo_metrics)
    tot_w = sum(m.work_long for m in snap.repo_metrics)
    tot_p = sum(m.process_long for m in snap.repo_metrics)
    tot_f = sum(m.fix_long for m in snap.repo_metrics)
    o_proc = round(100.0 * tot_p / tot_c, 1) if tot_c > 0 else 0.0
    q_fix = round(100.0 * tot_f / tot_w, 1) if tot_w > 0 else 0.0
    return tot_c, tot_w, tot_p, tot_f, o_proc, q_fix


def _diff_repo_assignments(
    base: WorkspaceSnapshot,
    target: WorkspaceSnapshot,
) -> tuple[list[CellMove], list[QualityMove], list[str], list[str]]:
    b_repos = {m.name: m for m in base.repo_metrics}
    t_repos = {m.name: m for m in target.repo_metrics}
    b_assign = {a.repo_name: a for a in base.assignments}
    t_assign = {a.repo_name: a for a in target.assignments}
    cell_moves: list[CellMove] = []
    quality_moves: list[QualityMove] = []
    regressions: list[str] = []
    improvements: list[str] = []

    for name in sorted(set(b_assign) & set(t_assign)):
        ba, ta = b_assign[name], t_assign[name]
        if ba.cell_id != ta.cell_id:
            cell_moves.append(
                CellMove(
                    repo_name=name,
                    old_cell=ba.cell_id,
                    new_cell=ta.cell_id,
                    old_warning=ba.is_warning,
                    new_warning=ta.is_warning,
                )
            )
            if not ba.is_warning and ta.is_warning:
                regressions.append(f"{name}: entered warning cell ({ba.cell_id} -> {ta.cell_id})")
            elif ba.is_warning and not ta.is_warning:
                improvements.append(f"{name}: exited warning cell ({ba.cell_id} -> {ta.cell_id})")

        if ba.quality_status != ta.quality_status:
            bm, tm = b_repos.get(name), t_repos.get(name)
            quality_moves.append(
                QualityMove(
                    repo_name=name,
                    old_status=ba.quality_status,
                    new_status=ta.quality_status,
                    old_q_fix_pct=bm.quality_fix_pct if bm else 0.0,
                    new_q_fix_pct=tm.quality_fix_pct if tm else 0.0,
                )
            )
            old_sev = QUALITY_SEVERITY.get(ba.quality_status, -1)
            new_sev = QUALITY_SEVERITY.get(ta.quality_status, -1)
            if old_sev >= 0 and new_sev >= 0:
                if new_sev > old_sev:
                    regressions.append(f"{name}: quality degraded ({ba.quality_status} -> {ta.quality_status})")
                elif new_sev < old_sev:
                    improvements.append(f"{name}: quality improved ({ba.quality_status} -> {ta.quality_status})")
    return cell_moves, quality_moves, regressions, improvements


def _diff_central_docs(
    base: WorkspaceSnapshot,
    target: WorkspaceSnapshot,
) -> tuple[int | None, int | None, int | None, int | None, list[str], list[str]]:
    bc, tc = base.central_docs, target.central_docs
    if bc is None or tc is None or bc.status not in ("live", "warn") or tc.status not in ("live", "warn"):
        return None, None, None, None, [], []
    clean_delta = tc.clean_files - bc.clean_files
    oss_delta = tc.opensource_leak_files - bc.opensource_leak_files
    prompts_delta = tc.extracted_prompt_count - bc.extracted_prompt_count
    traj_delta = tc.trajectory_session_count - bc.trajectory_session_count
    regressions = [f"central-docs: .opensource leakage increased by +{oss_delta}"] if oss_delta > 0 else []
    improvements = [f"central-docs: .opensource leakage decreased by {oss_delta}"] if oss_delta < 0 else []
    return clean_delta, oss_delta, prompts_delta, traj_delta, regressions, improvements


def compute_snapshot_diff(base: WorkspaceSnapshot, target: WorkspaceSnapshot) -> SnapshotDiff:
    """Compute exact, antisymmetric metric diff between base and target snapshots."""
    b_c, b_w, _, b_f, b_op, b_qf = _global_rates(base)
    t_c, t_w, _, t_f, t_op, t_qf = _global_rates(target)
    b_warns = sum(1 for a in base.assignments if a.is_warning)
    t_warns = sum(1 for a in target.assignments if a.is_warning)
    b_rework = sum(1 for a in base.assignments if a.quality_status == "rework_alert")
    t_rework = sum(1 for a in target.assignments if a.quality_status == "rework_alert")

    b_names = {m.name for m in base.repo_metrics}
    t_names = {m.name for m in target.repo_metrics}
    repos_added = tuple(sorted(t_names - b_names))
    repos_removed = tuple(sorted(b_names - t_names))

    cell_moves, quality_moves, regressions, improvements = _diff_repo_assignments(base, target)
    clean_delta, oss_delta, prompts_delta, traj_delta, cd_reg, cd_imp = _diff_central_docs(base, target)
    regressions.extend(cd_reg)
    improvements.extend(cd_imp)

    bh, th = base.hook_metrics, target.hook_metrics
    be, te = base.ebpf_metrics, target.ebpf_metrics
    repo_count_delta = len(target.repo_metrics) - len(base.repo_metrics)
    commits_long_delta = t_c - b_c
    work_long_delta = t_w - b_w
    fix_long_delta = t_f - b_f
    o_proc_delta = _zero_norm(round(t_op - b_op, 1))
    q_fix_delta = _zero_norm(round(t_qf - b_qf, 1))
    warning_cells_delta = t_warns - b_warns
    rework_alerts_delta = t_rework - b_rework

    e_tool_delta = _opt_delta(bh.tool_failure_rate_pct, th.tool_failure_rate_pct, 2)
    v_plan_delta = _opt_delta(bh.unplanned_edit_rate_pct, th.unplanned_edit_rate_pct, 2)
    p_draft_delta = _opt_delta(bh.draft_promotion_rate_pct, th.draft_promotion_rate_pct, 2)
    b_hook_delta = _opt_delta(bh.hook_block_rate_pct, th.hook_block_rate_pct, 2)
    r_net_delta = _opt_delta(be.net_drop_retransmit_rate_pct, te.net_drop_retransmit_rate_pct, 3)
    r_tail_delta = _opt_delta(be.tail_latency_exceed_rate_pct, te.tail_latency_exceed_rate_pct, 3)
    r_verdict_delta = _opt_delta(be.verdict_fault_rate_pct, te.verdict_fault_rate_pct, 3)

    has_changes = any(
        (
            repo_count_delta != 0,
            commits_long_delta != 0,
            work_long_delta != 0,
            fix_long_delta != 0,
            o_proc_delta != 0.0,
            q_fix_delta != 0.0,
            warning_cells_delta != 0,
            rework_alerts_delta != 0,
            bool(repos_added),
            bool(repos_removed),
            bool(cell_moves),
            bool(quality_moves),
            any(d not in (None, 0.0) for d in (e_tool_delta, v_plan_delta, p_draft_delta, b_hook_delta)),
            any(d not in (None, 0.0) for d in (r_net_delta, r_tail_delta, r_verdict_delta)),
            any(d not in (None, 0) for d in (clean_delta, oss_delta, prompts_delta, traj_delta)),
        )
    )

    return SnapshotDiff(
        base_generated_at=base.generated_at,
        target_generated_at=target.generated_at,
        window_mismatch=(
            base.short_window_days != target.short_window_days
            or base.long_window_days != target.long_window_days
        ),
        has_changes=has_changes,
        repo_count_delta=repo_count_delta,
        commits_long_delta=commits_long_delta,
        work_long_delta=work_long_delta,
        fix_long_delta=fix_long_delta,
        global_o_proc_delta_pct=o_proc_delta,
        global_q_fix_delta_pct=q_fix_delta,
        warning_cells_delta=warning_cells_delta,
        rework_alerts_delta=rework_alerts_delta,
        repos_added=repos_added,
        repos_removed=repos_removed,
        cell_moves=tuple(cell_moves),
        quality_moves=tuple(quality_moves),
        e_tool_delta_pct=e_tool_delta,
        v_plan_delta_pct=v_plan_delta,
        p_draft_delta_pct=p_draft_delta,
        b_hook_delta_pct=b_hook_delta,
        r_net_delta_pct=r_net_delta,
        r_tail_delta_pct=r_tail_delta,
        r_verdict_delta_pct=r_verdict_delta,
        clean_files_delta=clean_delta,
        opensource_leak_delta=oss_delta,
        extracted_prompts_delta=prompts_delta,
        trajectory_sessions_delta=traj_delta,
        regressions=tuple(regressions),
        improvements=tuple(improvements),
    )


def _signed_int(val: int | None) -> str:
    if val is None:
        return "N/A"
    return f"+{val:,}" if val > 0 else f"{val:,}"


def _signed_pct(val: float | None, decimals: int) -> str:
    if val is None:
        return "N/A"
    sign = "+" if val > 0 else ""
    return f"{sign}{val:.{decimals}f}%p"


def render_diff_markdown(diff: SnapshotDiff) -> str:
    """Render SnapshotDiff as concise human- and agent-readable Markdown summary."""
    lines: list[str] = [
        f"# `garden diff` ({diff.base_generated_at} → {diff.target_generated_at})",
        "",
    ]
    if diff.window_mismatch:
        lines.append("> ⚠️ 기준 스냅샷과 대상 스냅샷의 관측 기간(`short_days`/`long_days`)이 다릅니다.")
        lines.append("")

    if not diff.has_changes:
        lines.append("변화 없음 (`0` metric delta, `0` cell/quality moves).")
        return "\n".join(lines) + "\n"

    lines.append("## 전역 지표 변화")
    lines.append("")
    lines.append("| 항목 | 변화량 |")
    lines.append("| :--- | :---: |")
    lines.append(f"| 저장소 수 | `{_signed_int(diff.repo_count_delta)}` |")
    lines.append(f"| 30d 총 커밋 / 실질 작업 / 수정·되돌림 | `{_signed_int(diff.commits_long_delta)}` / `{_signed_int(diff.work_long_delta)}` / `{_signed_int(diff.fix_long_delta)}` |")
    lines.append(f"| 전역 절차 비중 (`O_proc`) / 재작업률 (`Q_fix`) | `{_signed_pct(diff.global_o_proc_delta_pct, 1)}` / `{_signed_pct(diff.global_q_fix_delta_pct, 1)}` |")
    lines.append(f"| `3×3` 경보 셀 / 재작업 주의 저장소 | `{_signed_int(diff.warning_cells_delta)}` / `{_signed_int(diff.rework_alerts_delta)}` |")
    lines.append(
        f"| 기둥 B (`E_tool` · `V_plan` · `P_draft` · `B_hook`) | "
        f"`{_signed_pct(diff.e_tool_delta_pct, 2)}` · `{_signed_pct(diff.v_plan_delta_pct, 2)}` · "
        f"`{_signed_pct(diff.p_draft_delta_pct, 2)}` · `{_signed_pct(diff.b_hook_delta_pct, 2)}` |"
    )
    lines.append(
        f"| 중앙 아카이브 (비-혼입 파일 · `.opensource` · 프롬프트 · L4 세션) | "
        f"`{_signed_int(diff.clean_files_delta)}` · `{_signed_int(diff.opensource_leak_delta)}` · "
        f"`{_signed_int(diff.extracted_prompts_delta)}` · `{_signed_int(diff.trajectory_sessions_delta)}` |"
    )

    if diff.cell_moves:
        lines.append("")
        lines.append("## `3×3` 셀 이동")
        lines.append("")
        for cm in diff.cell_moves:
            lines.append(f"- `{cm.repo_name}`: `{cm.old_cell}` → `{cm.new_cell}`")

    if diff.quality_moves:
        lines.append("")
        lines.append("## 질 판정 변화")
        lines.append("")
        for qm in diff.quality_moves:
            lines.append(
                f"- `{qm.repo_name}`: `{qm.old_status}` (`{qm.old_q_fix_pct:.1f}%`) → "
                f"`{qm.new_status}` (`{qm.new_q_fix_pct:.1f}%`)"
            )

    if diff.regressions:
        lines.append("")
        lines.append("## 회귀 경보 (`regressions`)")
        lines.append("")
        for r in diff.regressions:
            lines.append(f"- [REGRESSION] {r}")

    if diff.improvements:
        lines.append("")
        lines.append("## 개선 항목 (`improvements`)")
        lines.append("")
        for imp in diff.improvements:
            lines.append(f"- [IMPROVED] {imp}")

    return "\n".join(lines) + "\n"


def render_diff_json(diff: SnapshotDiff) -> str:
    """Render SnapshotDiff as canonical key-sorted JSON."""
    payload: dict[str, Any] = diff.to_dict()
    return json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
