# ---
# title: garden-cli-io
# description: garden CLI의 GardenBundle 직렬화·원자적 쓰기·미러·배지·AUTO 마커 동기화 I/O 계층
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] 번들 조립·원자적 파일 쓰기·동기화 I/O 책임을 파서·명령 디스패치와 독립적으로 분리하고
#   지연 import로 --help/--version 시작 지연을 최소화한다.
# [동작] 입력: CLI 인자·경로·스냅샷·AUTO 블록 맵 → 처리: os.replace 원자 쓰기·
#   GardenBundle 수집/로드·미러/배지/관리 문서 멱등 패치 → 출력: GardenBundle 또는 변경 튜플.
# [확인] tests/test_garden.py·test_cli_contract.py·test_regression.py 통과로 확인.
# [한계] ~/githubs·~/central-docs·~/.claude/hooks-logs는 읽기 전용으로만 접근한다.
"""Bundle lifecycle, atomic file I/O, and idempotent sync primitives for garden CLI."""

from __future__ import annotations

import argparse
import datetime
import json
import os
import pathlib
import sys
import tempfile
from collections.abc import Sequence
from dataclasses import dataclass
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from garden.catalog import GardenCatalog
    from metrics.models import WorkspaceSnapshot

BUNDLE_SCHEMA_VERSION = "1.0.0"
TOOL_NAME = "garden"
_DEFAULT_GIT_TIMEOUT = 30.0


@dataclass(frozen=True)
class GardenBundle:
    """Self-contained deterministic snapshot bundle for offline replay."""

    schema_version: str
    snapshot: WorkspaceSnapshot
    catalog: GardenCatalog

    def to_dict(self) -> dict[str, Any]:
        """Serialize GardenBundle to a plain JSON-compatible dictionary."""
        return {
            "schema_version": self.schema_version,
            "tool": TOOL_NAME,
            "snapshot": self.snapshot.to_dict(),
            "catalog": self.catalog.to_dict(),
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GardenBundle:
        """Reconstruct immutable GardenBundle from serialized JSON dictionary."""
        if not isinstance(data, dict):
            raise TypeError("GardenBundle JSON root must be an object")
        from garden.catalog import GardenCatalog
        from metrics.models import WorkspaceSnapshot

        return cls(
            schema_version=str(data["schema_version"]),
            snapshot=WorkspaceSnapshot.from_dict(data["snapshot"]),
            catalog=GardenCatalog.from_dict(data["catalog"]),
        )


def should_use_color(json_mode: bool = False) -> bool:
    """Return True iff ANSI colors are safe and permitted (honoring NO_COLOR and --json)."""
    if json_mode:
        return False
    if os.environ.get("NO_COLOR"):
        return False
    if os.environ.get("FORCE_COLOR"):
        return True
    return sys.stdout.isatty()


def format_actionable_error(
    reason: str,
    target: str | None = None,
    fix: str | None = None,
) -> str:
    """Format an Agent-Ergonomic 3-part error message (AE-04) for stderr."""
    lines = [f"error: {reason}"]
    if target:
        lines.append(f"  target: {target}")
    if fix:
        lines.append(f"  fix: {fix}")
    return "\n".join(lines) + "\n"


def atomic_write_bytes(path: pathlib.Path, payload: bytes) -> None:
    """Atomically write bytes via sibling temp file + os.replace() (AE-07)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path: pathlib.Path | None = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="wb",
            dir=str(path.parent),
            prefix=f".{path.name}.",
            suffix=".tmp",
            delete=False,
        ) as fh:
            tmp_path = pathlib.Path(fh.name)
            fh.write(payload)
            fh.flush()
        os.replace(str(tmp_path), str(path))
        tmp_path = None
    finally:
        if tmp_path is not None:
            try:
                tmp_path.unlink()
            except OSError:
                pass


def atomic_write_text(path: pathlib.Path, text: str) -> None:
    """Atomically write UTF-8 text without altering embedded line endings."""
    atomic_write_bytes(path, text.encode("utf-8"))


def normalize_central_docs_paths(
    workspace_dir: pathlib.Path,
    central_docs_dir: pathlib.Path | None,
    local_only: bool,
) -> tuple[pathlib.Path | None, pathlib.Path | None]:
    """Return (manifest_input_path, central_docs_repo_dir) for dir or MANIFEST.json inputs."""
    if local_only:
        return None, None
    raw = (
        central_docs_dir
        if central_docs_dir is not None
        else (workspace_dir.resolve().parent / "central-docs")
    )
    repo_dir = raw.parent if raw.name == "MANIFEST.json" else raw
    return raw, repo_dir


def _resolve_bundle_siblings(
    garden_dir: pathlib.Path,
    central_repo_dir: pathlib.Path | None,
    local_only: bool,
) -> list[tuple[str, pathlib.Path]]:
    if local_only or central_repo_dir is None:
        return [("github-gardenning", garden_dir)]
    return [("central-docs", central_repo_dir), ("github-gardenning", garden_dir)]


def _resolve_bundle_as_of(
    as_of_raw: str | None,
    eff_ws: pathlib.Path,
    siblings: list[tuple[str, pathlib.Path]],
    eff_central_input: pathlib.Path | None,
    timeout: float,
) -> datetime.datetime:
    from garden.catalog import resolve_deterministic_as_of
    from metrics.cli import parse_as_of

    if as_of_raw:
        parsed = parse_as_of(as_of_raw)
        if parsed is not None:
            return parsed
    return resolve_deterministic_as_of(
        workspace_dir=eff_ws,
        sibling_dirs=siblings,
        central_docs_dir=eff_central_input,
        timeout=timeout,
    )


def load_or_build_bundle(
    garden_dir: pathlib.Path,
    workspace_dir: pathlib.Path,
    hooks_logs_dir: pathlib.Path,
    central_docs_dir: pathlib.Path | None = None,
    ebpf_snapshot: pathlib.Path | None = None,
    as_of_raw: str | None = None,
    short_days: int = 7,
    long_days: int = 30,
    from_snapshot: pathlib.Path | None = None,
    local_only: bool = False,
    timeout: float = _DEFAULT_GIT_TIMEOUT,
) -> GardenBundle:
    """Load an immutable GardenBundle from JSON snapshot or collect it live (read-only)."""
    if from_snapshot is not None:
        raw = json.loads(from_snapshot.read_text(encoding="utf-8"))
        return GardenBundle.from_dict(raw)

    from garden.catalog import collect_garden_catalog
    from metrics.cli import build_snapshot

    eff_central_input, eff_central_repo = normalize_central_docs_paths(
        workspace_dir=workspace_dir,
        central_docs_dir=central_docs_dir,
        local_only=local_only,
    )
    siblings = _resolve_bundle_siblings(garden_dir, eff_central_repo, local_only)
    eff_ws = pathlib.Path("/nonexistent-local-only") if local_only else workspace_dir
    eff_hooks = pathlib.Path("/nonexistent-local-only") if local_only else hooks_logs_dir
    as_of = _resolve_bundle_as_of(as_of_raw, eff_ws, siblings, eff_central_input, timeout)
    snapshot = build_snapshot(
        workspace_dir=eff_ws,
        sibling_dirs=siblings,
        hooks_logs_dir=eff_hooks,
        ebpf_snapshot=ebpf_snapshot,
        as_of=as_of,
        short_days=short_days,
        long_days=long_days,
        central_docs_dir=eff_central_input,
        timeout=timeout,
    )
    catalog = collect_garden_catalog(
        garden_dir=garden_dir,
        workspace_dir=eff_ws,
        sibling_dirs=siblings,
        as_of=as_of,
        timeout=timeout,
    )
    return GardenBundle(schema_version=BUNDLE_SCHEMA_VERSION, snapshot=snapshot, catalog=catalog)


def load_bundle_from_args(
    args: argparse.Namespace,
    *,
    force_live: bool = False,
) -> GardenBundle:
    """Build or load a GardenBundle directly from parsed CLI common arguments."""
    return load_or_build_bundle(
        garden_dir=args.garden_dir,
        workspace_dir=args.workspace,
        hooks_logs_dir=args.hooks_dir,
        central_docs_dir=args.central_docs,
        ebpf_snapshot=args.ebpf_snapshot,
        as_of_raw=args.as_of,
        short_days=args.short_days,
        long_days=args.long_days,
        from_snapshot=None if force_live else args.from_snapshot,
        local_only=args.local_only,
        timeout=args.timeout,
    )


def write_bundle_snapshot(bundle: GardenBundle, path: pathlib.Path) -> None:
    """Atomically persist canonical key-sorted JSON snapshot for offline replay."""
    atomic_write_text(
        path,
        json.dumps(bundle.to_dict(), ensure_ascii=False, indent=2, sort_keys=True) + "\n",
    )


def sync_profile_mirror(
    garden_dir: pathlib.Path,
    workspace_dir: pathlib.Path | None,
    dry_run: bool = False,
) -> bool:
    """Idempotently mirror ~/githubs/.github-profile/README.md into GITHUB_PROFILE_README.md."""
    if workspace_dir is None:
        return False
    upstream = workspace_dir / ".github-profile" / "README.md"
    local_mirror = garden_dir / "GITHUB_PROFILE_README.md"
    try:
        if not upstream.is_file():
            return False
    except OSError:
        return False
    upstream_bytes = upstream.read_bytes()
    if local_mirror.is_file() and local_mirror.read_bytes() == upstream_bytes:
        return False
    if not dry_run:
        atomic_write_bytes(local_mirror, upstream_bytes)
    return True


def sync_managed_badges(
    garden_dir: pathlib.Path,
    badges: dict[str, str],
    dry_run: bool = False,
) -> tuple[tuple[str, bool], ...]:
    """Atomically write managed SVG badges and return (rel_path, was_newly_created) tuples."""
    changed: list[tuple[str, bool]] = []
    for rel, svg in sorted(badges.items()):
        path = garden_dir / rel
        existed = path.is_file()
        if existed and path.read_text(encoding="utf-8", errors="ignore") == svg:
            continue
        if not dry_run:
            atomic_write_text(path, svg)
        changed.append((rel, not existed))
    return tuple(changed)


def sync_managed_files(
    garden_dir: pathlib.Path,
    blocks: dict[str, str],
    dry_run: bool = False,
    managed_files: Sequence[str] | None = None,
) -> tuple[tuple[str, tuple[str, ...]], ...]:
    """Atomically patch managed files idempotently and return changed (rel_path, ids) tuples."""
    from garden.checker import resolve_managed_files
    from garden.markers import patch_markers

    targets = (
        tuple(managed_files) if managed_files is not None else resolve_managed_files(garden_dir)
    )
    changed: list[tuple[str, tuple[str, ...]]] = []
    for rel in targets:
        path = garden_dir / rel
        if not path.is_file():
            continue
        current = path.read_text(encoding="utf-8")
        updated, patched_ids = patch_markers(current, blocks)
        if updated != current:
            if not dry_run:
                atomic_write_text(path, updated)
            changed.append((rel, patched_ids))
    return tuple(changed)
