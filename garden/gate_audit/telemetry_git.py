# ---
# title: garden-gate-audit-telemetry-git
# description: gate-audit 로컬 subprocess 실행·Git 커밋/병렬 서명 검증·스냅샷 로더
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] E1-E4 커밋 누출·서명 무결성 수집과 스냅샷 기둥 B/C 로드를 원격 API 프로브와
#   분리하고, allowedSignersFile 읽기 확인·병렬 배치 검증으로 타임아웃 오탐을 방지한다.
# [동작] 입력: 저장소 경로·윈도 일수·기준 시각·스냅샷 경로 → 처리: ① 고속 git log
#   메타 수집 ② ThreadPoolExecutor 병렬 배치 %G? 서명 검증 ③ baseline.json 로드 →
#   출력: (CommitEvent 목록, 기준 시각) 및 기둥 B/C 요약 튜플.
# [확인] tests/test_gate_audit.py 서명 검증(allowedSignersFile 부재·미서명 커밋) 통과.
# [한계] 원격 GitHub Actions·Code Scanning·Pages 프로브는 telemetry_remote.py가 담당한다.
"""Local subprocess runner, parallel git signature telemetry, and snapshot pillar loader."""

from __future__ import annotations

import concurrent.futures
import datetime
import json
import os
import pathlib
import subprocess
from collections.abc import Sequence

from garden.diff import load_snapshot_from_json
from garden.gate_audit.models import CommitEvent

_SIG_BATCH_SIZE = 8
_SIG_MAX_WORKERS = 8


def run_cmd(cmd: Sequence[str], cwd: pathlib.Path, timeout: float = 30.0) -> tuple[int, str, str]:
    """Run an argv-only command with NO_COLOR=1 and deterministic timeout handling."""
    env = dict(os.environ)
    env["NO_COLOR"] = "1"
    try:
        proc = subprocess.run(
            cmd,
            cwd=str(cwd),
            stdin=subprocess.DEVNULL,
            text=True,
            capture_output=True,
            timeout=timeout,
            check=False,
            env=env,
        )
        return proc.returncode, proc.stdout, proc.stderr
    except subprocess.TimeoutExpired:
        return 124, "", f"timed out after {timeout:g}s"
    except OSError as exc:
        return 127, "", str(exc)


def _is_readable_file(raw_path: str) -> bool:
    if not raw_path:
        return False
    try:
        cand = pathlib.Path(raw_path).expanduser()
        return cand.is_file() and os.access(cand, os.R_OK)
    except OSError:
        return False


def _resolve_git_sig_prefix(garden_dir: pathlib.Path, timeout: float) -> list[str]:
    """Build git argv prefix, falling back to os.devnull if allowedSignersFile is unreadable."""
    git_prefix: list[str] = ["git", "-c", "core.quotePath=false"]
    rc_cfg, out_cfg, _ = run_cmd(
        ["git", "config", "--get", "gpg.ssh.allowedSignersFile"],
        cwd=garden_dir,
        timeout=timeout,
    )
    cfg_raw = out_cfg.strip() if rc_cfg == 0 else ""
    if not _is_readable_file(cfg_raw):
        git_prefix.extend(["-c", f"gpg.ssh.allowedSignersFile={os.devnull}"])
    return git_prefix


def _resolve_window_bounds(
    garden_dir: pathlib.Path,
    *,
    window_days: int,
    as_of: datetime.datetime | None,
    timeout: float,
) -> tuple[list[str], str]:
    if as_of is not None:
        cutoff = as_of - datetime.timedelta(days=window_days)
        bounds = ["--since", cutoff.isoformat(), "--until", as_of.isoformat()]
        return (bounds, as_of.strftime("%Y-%m-%d %H:%M %z"))
    rc_head, out_head, _ = run_cmd(
        ["git", "log", "-1", "--format=%cI"],
        cwd=garden_dir,
        timeout=timeout,
    )
    head_iso = out_head.strip() if rc_head == 0 else ""
    if not head_iso:
        return ([], "unknown")
    dt_head = datetime.datetime.fromisoformat(head_iso.replace("Z", "+00:00"))
    cutoff = dt_head - datetime.timedelta(days=window_days)
    bounds = ["--since", cutoff.isoformat(), "--until", dt_head.isoformat()]
    return (bounds, dt_head.strftime("%Y-%m-%d %H:%M %z"))


def _flush_commit_record(
    records: list[tuple[str, str, str, tuple[str, ...]]],
    seen_shas: dict[str, int],
    cur_header: tuple[str, str, str] | None,
    cur_files: list[str],
) -> None:
    if cur_header is None:
        return
    sha = cur_header[0]
    if sha in seen_shas:
        idx = seen_shas[sha]
        prev_sha, prev_ts, prev_sub, prev_files = records[idx]
        merged = tuple(dict.fromkeys((*prev_files, *cur_files)))
        records[idx] = (prev_sha, prev_ts, prev_sub, merged)
    else:
        seen_shas[sha] = len(records)
        deduped = tuple(dict.fromkeys(cur_files))
        records.append((cur_header[0], cur_header[1], cur_header[2], deduped))


def _parse_commit_metadata(raw_log: str) -> list[tuple[str, str, str, tuple[str, ...]]]:
    records: list[tuple[str, str, str, tuple[str, ...]]] = []
    seen_shas: dict[str, int] = {}
    cur_header: tuple[str, str, str] | None = None
    cur_files: list[str] = []

    for raw in raw_log.splitlines():
        if raw.startswith("COMMIT\x1f"):
            _flush_commit_record(records, seen_shas, cur_header, cur_files)
            parts = raw.split("\x1f", 3)
            cur_header = (parts[1], parts[2], parts[3]) if len(parts) == 4 else None
            cur_files = []
        elif raw.strip() and cur_header is not None:
            cur_files.append(raw.strip())
    _flush_commit_record(records, seen_shas, cur_header, cur_files)
    return records


def _verify_signature_batch(
    garden_dir: pathlib.Path,
    git_prefix: list[str],
    batch: list[str],
    timeout: float,
) -> dict[str, str]:
    cmd = [*git_prefix, "log", "--no-walk", "--format=%H%x1f%G?", *batch]
    rc, out, _ = run_cmd(cmd, cwd=garden_dir, timeout=timeout)
    if rc != 0:
        return {sha: "E" for sha in batch}
    parsed: dict[str, str] = {}
    for line in out.splitlines():
        if "\x1f" in line:
            sha, status = line.split("\x1f", 1)
            parsed[sha.strip()] = status.strip() or "E"
    return {sha: parsed.get(sha, "E") for sha in batch}


def _verify_commit_signatures(
    garden_dir: pathlib.Path,
    shas: Sequence[str],
    *,
    timeout: float,
) -> dict[str, str]:
    if not shas:
        return {}
    git_prefix = _resolve_git_sig_prefix(garden_dir, timeout)
    batches = [
        list(shas[i : i + _SIG_BATCH_SIZE]) for i in range(0, len(shas), _SIG_BATCH_SIZE)
    ]
    if len(batches) == 1:
        return _verify_signature_batch(garden_dir, git_prefix, batches[0], timeout)
    results: dict[str, str] = {}
    workers = min(_SIG_MAX_WORKERS, len(batches))
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
        futures = [
            pool.submit(_verify_signature_batch, garden_dir, git_prefix, batch, timeout)
            for batch in batches
        ]
        for fut in futures:
            results.update(fut.result())
    return results


def collect_git_commits(
    garden_dir: pathlib.Path,
    *,
    window_days: int,
    as_of: datetime.datetime | None,
    timeout: float,
) -> tuple[list[CommitEvent], str]:
    """Collect commit metadata and fail-closed cryptographic signature status for the window."""
    bounds, anchor_str = _resolve_window_bounds(
        garden_dir,
        window_days=window_days,
        as_of=as_of,
        timeout=timeout,
    )
    cmd = [
        "git",
        "-c",
        "core.quotePath=false",
        "log",
        "-m",
        "--date=iso-strict",
        "--format=COMMIT%x1f%H%x1f%cI%x1f%s",
        "--name-only",
        *bounds,
    ]
    rc, out, _ = run_cmd(cmd, cwd=garden_dir, timeout=timeout)
    if rc != 0:
        if (garden_dir / ".git").exists():
            return ([CommitEvent("0000000", "", "git-log-failed", "E", ())], anchor_str)
        return ([], anchor_str)

    meta_records = _parse_commit_metadata(out)
    sig_map = _verify_commit_signatures(
        garden_dir,
        [rec[0] for rec in meta_records],
        timeout=timeout,
    )
    events = [
        CommitEvent(
            sha=sha,
            timestamp_iso=ts,
            subject=sub,
            sig_status=sig_map.get(sha, "E"),
            changed_files=files,
        )
        for sha, ts, sub, files in meta_records
    ]
    return (events, anchor_str)


def read_baseline_pillars(
    snapshot_path: pathlib.Path | None,
) -> tuple[float | None, float | None, tuple[str, ...], str]:
    """Read Pillar B/C summary fields from baseline snapshot JSON safely."""
    if snapshot_path is None or not snapshot_path.is_file():
        return (None, None, (), "unavailable")
    try:
        snap = load_snapshot_from_json(snapshot_path)
    except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError):
        return (None, None, (), "unavailable")
    warn_cells = tuple(f"{a.repo_name}({a.cell_id})" for a in snap.assignments if a.is_warning)
    return (
        snap.hook_metrics.tool_failure_rate_pct,
        snap.hook_metrics.unplanned_edit_rate_pct,
        warn_cells,
        snap.ebpf_metrics.status,
    )


__all__ = [
    "collect_git_commits",
    "read_baseline_pillars",
    "run_cmd",
]
