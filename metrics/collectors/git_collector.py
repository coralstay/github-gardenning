# ---
# title: git-collector
# description: 기둥 A 수집기 — git log 기반 실질 변경 빈도(W_d), 절차 비중(O_proc), 질 지표(Q_fix), 동시 변경 결합도(K_30·J_30) 실측
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-11'
# updated_date: '2026-12-11'
# ---
# [왜] 전체 커밋 수만 세면 Backlog.md 절차 메타 커밋(71~94%)과 자동 문서 동기화 커밋(docs(sync):)이 변경 빈도와 결함 비율을 왜곡하고 커밋 직후 자기 참조 드리프트를 만든다.
# [동작] 입력: RepoSpec 목록·기준 시각(as_of)·단기/장기 일수 → 처리: 읽기 전용 git log(--until=as_of) 실행 후 docs(sync): 커밋을 제외하고 절차 커밋(P_d)·실질 작업(W_d)·수정 커밋(F_d)을 분리해 W_d·O_proc·Q_fix·K_d·J_d 계산 → 출력: RepoMetric·CoChangePair 튜플.
# [확인] tests/test_metrics.py 및 tests/test_regression.py 임시 git 저장소·시점 고정·커밋 후 불변성 회귀 테스트로 검증.
# [한계] Q_fix는 커밋 메시지 접두어(fix:/revert:) 규약 준수도에 의존하는 로컬 프록시이며 프로덕션 장애율과 다르다.
"""Pillar A collector: effective commit frequency, process overhead, rework quality, and co-change."""

from __future__ import annotations

import datetime
import pathlib
import re
import subprocess
from collections.abc import Iterable, Sequence

from metrics.models import CoChangePair, RepoMetric, RepoSpec

PROCESS_COMMIT_RE = re.compile(
    r"^(?:chore\(backlog\)|Plan-Approved:|Merge pull request|Merge branch|"
    r"chore:\s*(?:TASK-|AO-|DRAFT-|work-order))",
    re.IGNORECASE,
)

SYNC_COMMIT_RE = re.compile(r"^docs\(sync\):", re.IGNORECASE)

FIX_REVERT_RE = re.compile(
    r'^(?:fix|revert|hotfix|bugfix)(?:\([^)]*\))?!?:|^Revert\s+"',
    re.IGNORECASE,
)

DEFAULT_SCOPES: dict[str, str] = {
    # Global cross-cutting (전역 횡단)
    "dev-toolchain": "global",
    "bin": "global",
    "upkeep": "global",
    "coralstay": "global",
    "engineering-standards": "global",
    "requirements-engineering": "global",
    "engineering-baselines": "global",
    "source-header": "global",
    "central-docs-collector": "global",
    "central-docs": "global",
    "github-gardenning": "global",
    # Pipeline / interface cross-cutting (구간 횡단)
    "freeride": "pipeline",
    "doctree": "pipeline",
    "coralstay-software-factory": "pipeline",
    "agent-orchestrator": "pipeline",
    "claude-code-agile-hooks": "pipeline",
    "coding-agent-git-commit-tool": "pipeline",
    "ebpf-wire-to-code-tracer": "pipeline",
}


def is_process_commit(subject: str) -> bool:
    """Return True if commit subject is a backlog/merge workflow meta commit."""
    return bool(PROCESS_COMMIT_RE.search(subject.strip()))


def is_sync_commit(subject: str) -> bool:
    """Return True if commit subject is an automated garden doc-sync publication commit."""
    return bool(SYNC_COMMIT_RE.search(subject.strip()))


def is_fix_or_revert_commit(subject: str) -> bool:
    """Return True if commit subject matches conventional fix/revert prefixes."""
    return bool(FIX_REVERT_RE.search(subject.strip()))


def resolve_scope(repo_name: str, overrides: dict[str, str] | None = None) -> str:
    """Map a repository name to its 3x3 blast-radius scope ('global' | 'pipeline' | 'vertical')."""
    if overrides and repo_name in overrides:
        return overrides[repo_name]
    return DEFAULT_SCOPES.get(repo_name, "vertical")


def discover_repos(
    workspace_dir: pathlib.Path,
    sibling_dirs: Sequence[tuple[str, pathlib.Path]] = (),
    scope_overrides: dict[str, str] | None = None,
) -> list[RepoSpec]:
    """Load deduplicated repository list from dev-toolchain/workspace/repos.tsv plus sibling repos."""
    specs: list[RepoSpec] = []
    seen_names: set[str] = set()
    seen_paths: set[pathlib.Path] = set()

    def _append(name: str, repo_path: pathlib.Path) -> None:
        resolved = repo_path.resolve()
        if name in seen_names or resolved in seen_paths:
            return
        seen_names.add(name)
        seen_paths.add(resolved)
        specs.append(RepoSpec(name=name, path=str(repo_path), scope=resolve_scope(name, scope_overrides)))

    tsv_path = workspace_dir / "dev-tools" / "dev-toolchain" / "workspace" / "repos.tsv"
    try:
        tsv_exists = tsv_path.is_file()
    except OSError:
        tsv_exists = False
    if tsv_exists:
        for raw_line in tsv_path.read_text(encoding="utf-8").splitlines():
            line = raw_line.strip()
            if not line or line.startswith("#"):
                continue
            rel = line.split("\t")[0].strip()
            repo_path = workspace_dir / rel
            name = "coralstay" if rel == ".github-profile" else repo_path.name
            _append(name, repo_path)
    for name, path in sibling_dirs:
        try:
            is_d = path.is_dir()
        except OSError:
            is_d = False
        if is_d:
            _append(name, path)
    return specs


DEFAULT_GIT_TIMEOUT = 30.0


def _git_lines(
    repo_path: pathlib.Path,
    args: Sequence[str],
    timeout: float = DEFAULT_GIT_TIMEOUT,
) -> list[str]:
    """Run read-only git command with timeout and return stdout lines."""
    try:
        proc = subprocess.run(
            ["git", "-C", str(repo_path), *args],
            stdin=subprocess.DEVNULL,
            text=True,
            capture_output=True,
            timeout=timeout,
            check=False,
        )
    except subprocess.TimeoutExpired as exc:
        raise TimeoutError(f"git command timed out after {timeout:g}s in {repo_path}") from exc
    if proc.returncode != 0:
        return []
    return [line for line in proc.stdout.splitlines() if line.strip()]


def collect_repo_metric(
    spec: RepoSpec,
    as_of: datetime.datetime,
    short_days: int = 7,
    long_days: int = 30,
    timeout: float = DEFAULT_GIT_TIMEOUT,
) -> RepoMetric:
    """Compute Pillar A metrics for a single git repository deterministically up to as_of."""
    repo_path = pathlib.Path(spec.path)
    try:
        has_git = (repo_path / ".git").exists()
    except OSError:
        has_git = False
    if not has_git:
        return RepoMetric(
            name=spec.name,
            scope=spec.scope,
            commits_short=0,
            work_short=0,
            commits_long=0,
            work_long=0,
            process_long=0,
            fix_long=0,
            total_commits=0,
            last_commit_date="N/A",
            process_overhead_pct=0.0,
            quality_fix_pct=0.0,
            active_dates_long=(),
        )

    since_short = (as_of - datetime.timedelta(days=short_days)).isoformat()
    since_long = (as_of - datetime.timedelta(days=long_days)).isoformat()
    until_iso = as_of.isoformat()

    # Point-in-time total count & last date, excluding automated docs(sync): commits
    all_rows = _git_lines(
        repo_path,
        ["log", f"--until={until_iso}", "--format=%cd\t%s", "--date=short"],
        timeout=timeout,
    )
    non_sync_all = [row for row in all_rows if not is_sync_commit(row.partition("\t")[2])]
    total_commits = len(non_sync_all)
    last_date = non_sync_all[0].partition("\t")[0] if non_sync_all else "N/A"

    raw_short_subjects = _git_lines(
        repo_path,
        ["log", f"--since={since_short}", f"--until={until_iso}", "--format=%s"],
        timeout=timeout,
    )
    short_subjects = [s for s in raw_short_subjects if not is_sync_commit(s)]

    raw_long_rows = _git_lines(
        repo_path,
        ["log", f"--since={since_long}", f"--until={until_iso}", "--format=%cd\t%s", "--date=short"],
        timeout=timeout,
    )
    long_rows = [row for row in raw_long_rows if not is_sync_commit(row.partition("\t")[2])]

    commits_short = len(short_subjects)
    work_short = sum(1 for s in short_subjects if not is_process_commit(s))

    commits_long = len(long_rows)
    process_long = 0
    work_long = 0
    fix_long = 0
    active_dates: set[str] = set()

    for row in long_rows:
        date_part, _, subject = row.partition("\t")
        if date_part:
            active_dates.add(date_part)
        if is_process_commit(subject):
            process_long += 1
        else:
            work_long += 1
            if is_fix_or_revert_commit(subject):
                fix_long += 1

    process_overhead_pct = round(100.0 * process_long / commits_long, 1) if commits_long > 0 else 0.0
    quality_fix_pct = round(100.0 * fix_long / work_long, 1) if work_long > 0 else 0.0

    return RepoMetric(
        name=spec.name,
        scope=spec.scope,
        commits_short=commits_short,
        work_short=work_short,
        commits_long=commits_long,
        work_long=work_long,
        process_long=process_long,
        fix_long=fix_long,
        total_commits=total_commits,
        last_commit_date=last_date,
        process_overhead_pct=process_overhead_pct,
        quality_fix_pct=quality_fix_pct,
        active_dates_long=tuple(sorted(active_dates)),
    )


def compute_co_change_pairs(
    repo_metrics: Sequence[RepoMetric],
    min_days: int = 2,
    top_n: int = 10,
) -> tuple[CoChangePair, ...]:
    """Compute same-day temporal coupling K_d and Jaccard index J_d across repositories."""
    date_map: dict[str, set[str]] = {m.name: set(m.active_dates_long) for m in repo_metrics if m.active_dates_long}
    names = sorted(date_map.keys())
    pairs: list[CoChangePair] = []

    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            a, b = names[i], names[j]
            inter = len(date_map[a] & date_map[b])
            if inter < min_days:
                continue
            union = len(date_map[a] | date_map[b])
            jaccard = round(100.0 * inter / union, 1) if union > 0 else 0.0
            pairs.append(
                CoChangePair(
                    repo_a=a,
                    repo_b=b,
                    co_change_days=inter,
                    union_days=union,
                    jaccard_pct=jaccard,
                )
            )

    pairs.sort(key=lambda p: (-p.co_change_days, -p.jaccard_pct, p.repo_a, p.repo_b))
    return tuple(pairs[:top_n])


def collect_git_pillar(
    specs: Iterable[RepoSpec],
    as_of: datetime.datetime,
    short_days: int = 7,
    long_days: int = 30,
    min_co_change_days: int = 2,
    top_pairs: int = 10,
    timeout: float = DEFAULT_GIT_TIMEOUT,
) -> tuple[tuple[RepoMetric, ...], tuple[CoChangePair, ...]]:
    """Collect Pillar A metrics and co-change pairs across all repository specs."""
    metrics = [
        collect_repo_metric(spec, as_of=as_of, short_days=short_days, long_days=long_days, timeout=timeout)
        for spec in specs
    ]
    metrics.sort(key=lambda m: (-m.work_short, -m.commits_short, -m.work_long, m.name))
    pairs = compute_co_change_pairs(metrics, min_days=min_co_change_days, top_n=top_pairs)
    return tuple(metrics), pairs
