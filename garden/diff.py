# ---
# title: garden-diff
# description: 두 WorkspaceSnapshot/GardenBundle 간의 3×3 셀 이동·질·기둥·아카이브 비교 엔진
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] 단일 시점 스냅샷만으로는 3×3 셀 이동·재작업률(Q_fix)·도구 실패율(E_tool)·오픈소스 혼입
#   증가 같은 추세 악화/개선을 기계적으로 포착할 수 없다.
# [동작] 입력: 기준(base)·대상(target) WorkspaceSnapshot(또는 GardenBundle JSON) →
#   처리: 전역 합계·저장소별 셀/질 변화·기둥 B/C·central-docs 증감 및 회귀/개선 산출 →
#   출력: SnapshotDiff(Markdown 표 또는 --json 순수 JSON).
# [확인] tests/test_garden.py·test_cli_contract.py·test_properties.py 항등성·반대칭성 확인.
# [한계] 창 길이가 다르면 window_mismatch 경고로 알리며 시계열 회귀 추정은 범위 밖이다.
"""Deterministic snapshot-to-snapshot metric diff engine (`garden diff`)."""

from __future__ import annotations

import json
import pathlib
from dataclasses import asdict, dataclass
from typing import Any

from metrics.models import MatrixAssignment, RepoMetric, WorkspaceSnapshot

QUALITY_SEVERITY: dict[str, int] = {"low_sample": -1, "healthy": 0, "watch": 1, "rework_alert": 2}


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
        verdict = (
            "REGRESSION" if self.regressions else ("CHANGED" if self.has_changes else "UNCHANGED")
        )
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
            **asdict(self),
        }


def load_snapshot_from_json(path: pathlib.Path) -> WorkspaceSnapshot:
    """Load WorkspaceSnapshot from a GardenBundle JSON or standalone WorkspaceSnapshot JSON."""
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


def _global_rates(snap: WorkspaceSnapshot) -> tuple[int, int, int, int, float, float]:
    tot_c = sum(m.commits_long for m in snap.repo_metrics)
    tot_w = sum(m.work_long for m in snap.repo_metrics)
    tot_p = sum(m.process_long for m in snap.repo_metrics)
    tot_f = sum(m.fix_long for m in snap.repo_metrics)
    o_proc = round(100.0 * tot_p / tot_c, 1) if tot_c > 0 else 0.0
    q_fix = round(100.0 * tot_f / tot_w, 1) if tot_w > 0 else 0.0
    return tot_c, tot_w, tot_p, tot_f, o_proc, q_fix


def _record_cell_transition(
    name: str,
    ba: MatrixAssignment,
    ta: MatrixAssignment,
    cell_moves: list[CellMove],
    regressions: list[str],
    improvements: list[str],
) -> None:
    if ba.cell_id == ta.cell_id:
        return
    cell_moves.append(CellMove(name, ba.cell_id, ta.cell_id, ba.is_warning, ta.is_warning))
    if not ba.is_warning and ta.is_warning:
        regressions.append(f"{name}: entered warning cell ({ba.cell_id} -> {ta.cell_id})")
    elif ba.is_warning and not ta.is_warning:
        improvements.append(f"{name}: exited warning cell ({ba.cell_id} -> {ta.cell_id})")


def _record_quality_transition(
    name: str,
    ba: MatrixAssignment,
    ta: MatrixAssignment,
    bm: RepoMetric | None,
    tm: RepoMetric | None,
    quality_moves: list[QualityMove],
    regressions: list[str],
    improvements: list[str],
) -> None:
    if ba.quality_status == ta.quality_status:
        return
    old_qf = bm.quality_fix_pct if bm else 0.0
    new_qf = tm.quality_fix_pct if tm else 0.0
    quality_moves.append(QualityMove(name, ba.quality_status, ta.quality_status, old_qf, new_qf))
    old_sev = QUALITY_SEVERITY.get(ba.quality_status, -1)
    new_sev = QUALITY_SEVERITY.get(ta.quality_status, -1)
    if old_sev < 0 or new_sev < 0:
        return
    pair = f"{ba.quality_status} -> {ta.quality_status}"
    if new_sev > old_sev:
        regressions.append(f"{name}: quality degraded ({pair})")
    elif new_sev < old_sev:
        improvements.append(f"{name}: quality improved ({pair})")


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
        _record_cell_transition(name, ba, ta, cell_moves, regressions, improvements)
        _record_quality_transition(
            name, ba, ta, b_repos.get(name), t_repos.get(name),
            quality_moves, regressions, improvements,
        )
    return cell_moves, quality_moves, regressions, improvements


def _diff_central_docs(
    base: WorkspaceSnapshot,
    target: WorkspaceSnapshot,
) -> tuple[int | None, int | None, int | None, int | None, list[str], list[str]]:
    bc, tc = base.central_docs, target.central_docs
    live_states = ("live", "warn")
    if bc is None or tc is None or bc.status not in live_states or tc.status not in live_states:
        return None, None, None, None, [], []
    clean_d = tc.clean_files - bc.clean_files
    oss_d = tc.opensource_leak_files - bc.opensource_leak_files
    prompts_d = tc.extracted_prompt_count - bc.extracted_prompt_count
    traj_d = tc.trajectory_session_count - bc.trajectory_session_count
    reg = [f"central-docs: .opensource leakage increased by +{oss_d}"] if oss_d > 0 else []
    imp = [f"central-docs: .opensource leakage decreased by {oss_d}"] if oss_d < 0 else []
    return clean_d, oss_d, prompts_d, traj_d, reg, imp


def _compute_pillar_a_deltas(
    base: WorkspaceSnapshot,
    target: WorkspaceSnapshot,
) -> tuple[int, int, int, int, float, float, int, int]:
    b_c, b_w, _, b_f, b_op, b_qf = _global_rates(base)
    t_c, t_w, _, t_f, t_op, t_qf = _global_rates(target)
    op_d = round(t_op - b_op, 1)
    qf_d = round(t_qf - b_qf, 1)
    return (
        len(target.repo_metrics) - len(base.repo_metrics),
        t_c - b_c,
        t_w - b_w,
        t_f - b_f,
        0.0 if op_d == 0.0 else op_d,
        0.0 if qf_d == 0.0 else qf_d,
        sum(1 for a in target.assignments if a.is_warning)
        - sum(1 for a in base.assignments if a.is_warning),
        sum(1 for a in target.assignments if a.quality_status == "rework_alert")
        - sum(1 for a in base.assignments if a.quality_status == "rework_alert"),
    )


def _compute_pillar_bc_deltas(
    base: WorkspaceSnapshot,
    target: WorkspaceSnapshot,
) -> tuple[
    float | None, float | None, float | None, float | None,
    float | None, float | None, float | None,
]:
    bh, th = base.hook_metrics, target.hook_metrics
    be, te = base.ebpf_metrics, target.ebpf_metrics
    return (
        _opt_delta(bh.tool_failure_rate_pct, th.tool_failure_rate_pct, 2),
        _opt_delta(bh.unplanned_edit_rate_pct, th.unplanned_edit_rate_pct, 2),
        _opt_delta(bh.draft_promotion_rate_pct, th.draft_promotion_rate_pct, 2),
        _opt_delta(bh.hook_block_rate_pct, th.hook_block_rate_pct, 2),
        _opt_delta(be.net_drop_retransmit_rate_pct, te.net_drop_retransmit_rate_pct, 3),
        _opt_delta(be.tail_latency_exceed_rate_pct, te.tail_latency_exceed_rate_pct, 3),
        _opt_delta(be.verdict_fault_rate_pct, te.verdict_fault_rate_pct, 3),
    )


def compute_snapshot_diff(base: WorkspaceSnapshot, target: WorkspaceSnapshot) -> SnapshotDiff:
    """Compute exact, antisymmetric metric diff between base and target snapshots."""
    b_names = {m.name for m in base.repo_metrics}
    t_names = {m.name for m in target.repo_metrics}
    added, removed = tuple(sorted(t_names - b_names)), tuple(sorted(b_names - t_names))
    cell_moves, quality_moves, regs, imps = _diff_repo_assignments(base, target)
    clean_d, oss_d, prompts_d, traj_d, cd_reg, cd_imp = _diff_central_docs(base, target)
    regs.extend(cd_reg)
    imps.extend(cd_imp)
    pa = _compute_pillar_a_deltas(base, target)
    bc = _compute_pillar_bc_deltas(base, target)
    has_changes = (
        any(v != 0 for v in pa)
        or bool(added or removed or cell_moves or quality_moves)
        or any(d not in (None, 0.0) for d in bc)
        or any(d not in (None, 0) for d in (clean_d, oss_d, prompts_d, traj_d))
    )
    mismatch = (
        base.short_window_days != target.short_window_days
        or base.long_window_days != target.long_window_days
    )
    return SnapshotDiff(
        base.generated_at, target.generated_at, mismatch, has_changes,
        pa[0], pa[1], pa[2], pa[3], pa[4], pa[5], pa[6], pa[7],
        added, removed, tuple(cell_moves), tuple(quality_moves),
        bc[0], bc[1], bc[2], bc[3], bc[4], bc[5], bc[6],
        clean_d, oss_d, prompts_d, traj_d, tuple(regs), tuple(imps),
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


def _render_global_diff_rows(diff: SnapshotDiff) -> list[str]:
    return [
        "## 전역 지표 변화", "", "| 항목 | 변화량 |", "| :--- | :---: |",
        f"| 저장소 수 | `{_signed_int(diff.repo_count_delta)}` |",
        (
            "| 30d 총 커밋 / 실질 작업 / 수정·되돌림 | "
            f"`{_signed_int(diff.commits_long_delta)}` / "
            f"`{_signed_int(diff.work_long_delta)}` / `{_signed_int(diff.fix_long_delta)}` |"
        ),
        (
            "| 전역 절차 비중 (`O_proc`) / 재작업률 (`Q_fix`) | "
            f"`{_signed_pct(diff.global_o_proc_delta_pct, 1)}` / "
            f"`{_signed_pct(diff.global_q_fix_delta_pct, 1)}` |"
        ),
        (
            "| `3×3` 경보 셀 / 재작업 주의 저장소 | "
            f"`{_signed_int(diff.warning_cells_delta)}` / "
            f"`{_signed_int(diff.rework_alerts_delta)}` |"
        ),
        (
            "| 기둥 B (`E_tool` · `V_plan` · `P_draft` · `B_hook`) | "
            f"`{_signed_pct(diff.e_tool_delta_pct, 2)}` · "
            f"`{_signed_pct(diff.v_plan_delta_pct, 2)}` · "
            f"`{_signed_pct(diff.p_draft_delta_pct, 2)}` · "
            f"`{_signed_pct(diff.b_hook_delta_pct, 2)}` |"
        ),
        (
            "| 중앙 아카이브 (비-혼입 파일 · `.opensource` · 프롬프트 · L4 세션) | "
            f"`{_signed_int(diff.clean_files_delta)}` · "
            f"`{_signed_int(diff.opensource_leak_delta)}` · "
            f"`{_signed_int(diff.extracted_prompts_delta)}` · "
            f"`{_signed_int(diff.trajectory_sessions_delta)}` |"
        ),
    ]


def _append_bullet_section(lines: list[str], heading: str, bullets: list[str]) -> None:
    if bullets:
        lines.extend(["", heading, "", *bullets])


def render_diff_markdown(diff: SnapshotDiff) -> str:
    """Render SnapshotDiff as concise human- and agent-readable Markdown summary."""
    lines = [f"# `garden diff` ({diff.base_generated_at} → {diff.target_generated_at})", ""]
    if diff.window_mismatch:
        lines.extend([
            "> ⚠️ 기준 스냅샷과 대상 스냅샷의 관측 기간(`short_days`/`long_days`)이 다릅니다.",
            "",
        ])
    if not diff.has_changes:
        lines.append("변화 없음 (`0` metric delta, `0` cell/quality moves).")
        return "\n".join(lines) + "\n"

    lines.extend(_render_global_diff_rows(diff))
    _append_bullet_section(
        lines, "## `3×3` 셀 이동",
        [f"- `{cm.repo_name}`: `{cm.old_cell}` → `{cm.new_cell}`" for cm in diff.cell_moves],
    )
    _append_bullet_section(
        lines, "## 질 판정 변화",
        [
            f"- `{qm.repo_name}`: `{qm.old_status}` (`{qm.old_q_fix_pct:.1f}%`) → "
            f"`{qm.new_status}` (`{qm.new_q_fix_pct:.1f}%`)"
            for qm in diff.quality_moves
        ],
    )
    _append_bullet_section(
        lines, "## 회귀 경보 (`regressions`)",
        [f"- [REGRESSION] {r}" for r in diff.regressions],
    )
    _append_bullet_section(
        lines, "## 개선 항목 (`improvements`)",
        [f"- [IMPROVED] {imp}" for imp in diff.improvements],
    )
    return "\n".join(lines) + "\n"


def render_diff_json(diff: SnapshotDiff) -> str:
    """Render SnapshotDiff as canonical key-sorted JSON."""
    payload: dict[str, Any] = diff.to_dict()
    return json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
