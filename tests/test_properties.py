# ---
# title: test-properties
# description: metrics·garden·CLI의 12대 수학적 불변식(마커 멱등성·3×3 단조성·자연정렬·동시변경 대칭성·훅 컷오프 단조성·중앙아카이브 회계·린터 무크래시·라운드트립·E2E 크로스TZ)을 검증하는 프로퍼티 기반 테스트
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-11'
# updated_date: '2026-12-11'
# ---
# [왜] 고정된 소수 예시 테스트만으로는 임의 유니코드·CRLF·중첩 펜스·경계 비율·순열·시간 컷오프 조합에서 숨어 있는 비결정성이나 모노토니시티 깨짐을 잡기 어렵다.
# [동작] 입력: Hypothesis 전략(설치 시 @given, database=None) 또는 순수 stdlib 시드 고정 생성기(미설치 시 150~200회) → 처리: 12대 핵심 프로퍼티 불변식 및 무작위 워크스페이스 E2E CLI 검증 → 출력: unittest PASS/FAIL.
# [확인] python3 -m unittest discover -s tests -v 및 /usr/bin/python3(3.9.6) 전수 통과로 확인.
# [한계] E2E 서브프로세스 프로퍼티는 실행 시간 균형을 위해 무작위 시드 4개 워크스페이스 픽스처를 샘플링하며, 순수 알고리즘 불변식은 대규모 입력 공간을 탐색한다.
"""Property-based invariant test suite (Hypothesis + pure-stdlib dual-compatible)."""

from __future__ import annotations

import datetime
import hashlib
import json
import os
import pathlib
import random
import subprocess
import sys
import tempfile
import unittest

try:
    from hypothesis import HealthCheck, given, settings
    from hypothesis import strategies as st

    HAS_HYPOTHESIS = True
except ImportError:  # pragma: no cover - pure stdlib fallback
    HAS_HYPOTHESIS = False

from garden.badges import estimate_badge_segment_width, render_badge_svg
from garden.catalog import (
    GardenCatalog,
    HandoffRepoState,
    MapFileInfo,
    NoteFileInfo,
    RepoOwnership,
    _draft_sort_key,
    _has_bak_segment,
)
from garden.checker import _check_local_absolute_paths, _check_relative_links
from garden.cli import GardenBundle
from garden.diff import compute_snapshot_diff
from garden.markers import (
    _esc_cell as garden_esc_cell,
)
from garden.markers import (
    find_marker_ids,
    patch_markers,
)
from metrics.collectors.central_docs_collector import collect_central_docs_pillar
from metrics.collectors.git_collector import compute_co_change_pairs
from metrics.collectors.hooks_collector import collect_hooks_pillar
from metrics.matrix import assign_repo_cell, classify_frequency
from metrics.models import (
    CentralDocsMetrics,
    CoChangePair,
    EbpfMetrics,
    HookMetrics,
    RepoMetric,
    WorkspaceSnapshot,
)
from metrics.renderer import _esc_cell as metrics_esc_cell

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
GARDEN_CLI = REPO_ROOT / "garden-cli.py"
STDLIB_TRIALS = 200
FREQ_RANK = {"slow": 0, "medium": 1, "fast": 2}
QUAL_RANK = {"low_sample": -1, "healthy": 0, "watch": 1, "rework_alert": 2}
SCOPES = ("global", "pipeline", "vertical")
CELL_COL = {"①": 0, "②": 1, "③": 2, "④": 0, "⑤": 1, "⑥": 2, "⑦": 0, "⑧": 1, "⑨": 2}

_TRICKY_SNIPPETS = (
    "",
    "plain prose",
    "한글 문장 · 숫자 123",
    "pipe | cell | value",
    "inline `/Users/alice/secret` and `[x](./missing.md)`",
    "emoji 🚀🔥 and brackets [a](#section) ((nested))",
    "backslash \\ and quotes \"'<>",
    "control \x07 \t tabs",
    "<!-- normal comment -->",
    "   indented line",
)


def _rand_text(rng: random.Random, max_lines: int = 4) -> str:
    n = rng.randint(0, max_lines)
    lines: list[str] = []
    for _ in range(n):
        if rng.random() < 0.7:
            lines.append(rng.choice(_TRICKY_SNIPPETS))
        else:
            chars = [
                rng.choice("abcXYZ0123456789 _-|`[]()<>한글가나다")
                for _ in range(rng.randint(1, 24))
            ]
            lines.append("".join(chars))
    return "\n".join(lines)


def _make_metric(name: str, scope: str, w_short: int, w_long: int, fix_long: int, dates: tuple[str, ...]) -> RepoMetric:
    qfix = round(100.0 * fix_long / w_long, 1) if w_long > 0 else 0.0
    return RepoMetric(
        name=name,
        scope=scope,
        commits_short=w_short,
        work_short=w_short,
        commits_long=w_long,
        work_long=w_long,
        process_long=0,
        fix_long=fix_long,
        total_commits=max(w_short, w_long),
        last_commit_date=dates[-1] if dates else "N/A",
        process_overhead_pct=0.0,
        quality_fix_pct=qfix,
        active_dates_long=dates,
    )


def _check_marker_invariants(
    prefix: str,
    middle: str,
    suffix: str,
    old_a: str,
    old_b: str,
    new_a: str,
    new_b: str,
    use_crlf: bool,
    trailing_nl: bool,
    fence_style: str,
) -> None:
    eol = "\r\n" if use_crlf else "\n"
    def _norm(s: str) -> str:
        clean = (
            s.replace("AUTO:BEGIN", "NOTE")
            .replace("AUTO:END", "NOTE")
            .replace("```", "'''")
            .replace("~~~", "---")
        )
        return eol.join(clean.splitlines())

    safe_prefix = _norm(prefix)
    safe_middle = _norm(middle)
    safe_suffix = _norm(suffix)
    safe_old_a = _norm(old_a)
    safe_old_b = _norm(old_b)

    # Build a decoy fenced block containing even malformed AUTO:BEGIN markers
    if fence_style == "backtick":
        decoy = f"````markdown{eol}<!-- AUTO:BEGIN DECOY_UNCLOSED -->{eol}```sh{eol}<!-- AUTO:BEGIN DECOY2 -->{eol}```{eol}````"
    elif fence_style == "tilde":
        decoy = f"~~~md{eol}<!-- AUTO:BEGIN DECOY_TILDE -->{eol}<!-- AUTO:END DECOY_TILDE -->{eol}~~~"
    else:
        decoy = f"> ```md{eol}> <!-- AUTO:BEGIN DECOY_QUOTE -->{eol}> ```"

    parts = [
        safe_prefix,
        decoy,
        f"<!-- AUTO:BEGIN BLOCK_A -->{eol}{safe_old_a}{eol}<!-- AUTO:END BLOCK_A -->",
        safe_middle,
        f"<!-- AUTO:BEGIN BLOCK_B -->{eol}{safe_old_b}{eol}<!-- AUTO:END BLOCK_B -->",
        safe_suffix,
    ]
    doc = eol.join(parts) + (eol if trailing_nl else "")
    payloads = {"BLOCK_A": new_a, "BLOCK_B": new_b}

    # 1) Fence invisibility: decoy markers NEVER appear
    ids = find_marker_ids(doc)
    assert ids == ("BLOCK_A", "BLOCK_B"), f"unexpected ids: {ids}"

    # 2) Patch pass 1 & pass 2 strict idempotency: f(f(x)) == f(x)
    once, patched1 = patch_markers(doc, payloads)
    twice, patched2 = patch_markers(once, payloads)
    assert patched1 == ("BLOCK_A", "BLOCK_B")
    assert patched2 == ("BLOCK_A", "BLOCK_B")
    assert twice == once, "marker patching failed idempotency"

    # 3) Trailing newline & EOL invariant
    assert once.endswith("\n") == doc.endswith("\n"), "trailing newline invariant broken"
    if use_crlf:
        assert "\r\n" in once
        assert once.replace("\r\n", "").find("\n") == -1, "mixed LF injected into CRLF file"

    # 4) Outer prose and decoy fence preserved verbatim
    assert once.startswith(safe_prefix + eol + decoy + eol + "<!-- AUTO:BEGIN BLOCK_A -->")
    expected_tail = f"<!-- AUTO:END BLOCK_B -->{eol}{safe_suffix}" + (eol if trailing_nl else "")
    assert once.endswith(expected_tail)


def _check_matrix_invariants(scope: str, w1: int, w2: int, work: int, f1: int, f2: int) -> None:
    lo_w, hi_w = (w1, w2) if w1 <= w2 else (w2, w1)
    assert FREQ_RANK[classify_frequency(lo_w)] <= FREQ_RANK[classify_frequency(hi_w)]

    m_lo = _make_metric("r", scope, lo_w, 10, 0, ("2026-12-10",))
    m_hi = _make_metric("r", scope, hi_w, 10, 0, ("2026-12-10",))
    a_lo = assign_repo_cell(m_lo)
    a_hi = assign_repo_cell(m_hi)
    assert a_lo.cell_id in CELL_COL
    assert a_hi.cell_id in CELL_COL
    assert CELL_COL[a_lo.cell_id] <= CELL_COL[a_hi.cell_id]
    assert a_lo.is_warning == (a_lo.cell_id in ("③", "⑥"))
    assert a_hi.is_warning == (a_hi.cell_id in ("③", "⑥"))

    # Quality monotonicity & exact unrounded boundary check
    fix_lo = min(f1, f2, work)
    fix_hi = min(max(f1, f2), work)
    aq_lo = assign_repo_cell(_make_metric("q", scope, 1, work, fix_lo, ("2026-12-10",)))
    aq_hi = assign_repo_cell(_make_metric("q", scope, 1, work, fix_hi, ("2026-12-10",)))
    assert QUAL_RANK[aq_lo.quality_status] <= QUAL_RANK[aq_hi.quality_status]
    if work < 5:
        assert aq_lo.quality_status == "low_sample"
        assert aq_hi.quality_status == "low_sample"
    else:
        for fx, status in ((fix_lo, aq_lo.quality_status), (fix_hi, aq_hi.quality_status)):
            if 100 * fx <= 15 * work:
                assert status == "healthy"
            elif 100 * fx <= 25 * work:
                assert status == "watch"
            else:
                assert status == "rework_alert"


class PropertyInvariantTests(unittest.TestCase):
    """12 core property-based invariants (Hypothesis when available, else seeded stdlib trials)."""

    def test_01_marker_patch_idempotency_and_prose_eol_preservation(self) -> None:
        if HAS_HYPOTHESIS:
            @settings(max_examples=80, database=None, suppress_health_check=[HealthCheck.too_slow])
            @given(
                prefix=st.text(max_size=60),
                middle=st.text(max_size=60),
                suffix=st.text(max_size=60),
                old_a=st.text(max_size=40),
                old_b=st.text(max_size=40),
                new_a=st.text(max_size=60),
                new_b=st.text(max_size=60),
                use_crlf=st.booleans(),
                trailing_nl=st.booleans(),
                fence_style=st.sampled_from(["backtick", "tilde", "quote"]),
            )
            def _run(
                prefix: str,
                middle: str,
                suffix: str,
                old_a: str,
                old_b: str,
                new_a: str,
                new_b: str,
                use_crlf: bool,
                trailing_nl: bool,
                fence_style: str,
            ) -> None:
                _check_marker_invariants(prefix, middle, suffix, old_a, old_b, new_a, new_b, use_crlf, trailing_nl, fence_style)

            _run()
        else:
            rng = random.Random(2026121101)
            for _ in range(STDLIB_TRIALS):
                _check_marker_invariants(
                    _rand_text(rng, 3),
                    _rand_text(rng, 3),
                    _rand_text(rng, 3),
                    _rand_text(rng, 2),
                    _rand_text(rng, 2),
                    _rand_text(rng, 3),
                    _rand_text(rng, 3),
                    rng.choice([False, True]),
                    rng.choice([False, True]),
                    rng.choice(["backtick", "tilde", "quote"]),
                )

    def test_02_matrix_frequency_and_quality_monotonicity(self) -> None:
        if HAS_HYPOTHESIS:
            @settings(max_examples=200, database=None)
            @given(
                scope=st.sampled_from(SCOPES),
                w1=st.integers(min_value=0, max_value=200),
                w2=st.integers(min_value=0, max_value=200),
                work=st.integers(min_value=0, max_value=600),
                f1=st.integers(min_value=0, max_value=600),
                f2=st.integers(min_value=0, max_value=600),
            )
            def _run(scope: str, w1: int, w2: int, work: int, f1: int, f2: int) -> None:
                _check_matrix_invariants(scope, w1, w2, work, f1, f2)

            _run()
        else:
            rng = random.Random(2026121102)
            # Include exact boundary points (17/113, 126/503, 15/100, 25/100, work=4/5)
            for scope in SCOPES:
                for work, fx in ((4, 4), (5, 0), (5, 1), (100, 15), (113, 17), (100, 25), (503, 126)):
                    _check_matrix_invariants(scope, 2, 11, work, fx, fx)
            for _ in range(STDLIB_TRIALS):
                _check_matrix_invariants(
                    rng.choice(SCOPES),
                    rng.randint(0, 100),
                    rng.randint(0, 100),
                    rng.randint(0, 600),
                    rng.randint(0, 600),
                    rng.randint(0, 600),
                )

    def test_03_draft_natural_sort_permutation_invariance_and_numeric_order(self) -> None:
        rng = random.Random(2026121103)
        for _ in range(STDLIB_TRIALS):
            nums = [rng.randint(0, 500) for _ in range(rng.randint(2, 18))]
            labels = [
                f"{rng.choice(['DRAFT', 'AO-DRAFT', 'TASK'])}-{n}{rng.choice(['', 'A', 'B'])}"
                for n in nums
            ]
            baseline = sorted(labels, key=_draft_sort_key)
            shuffled = list(labels)
            rng.shuffle(shuffled)
            self.assertEqual(sorted(shuffled, key=_draft_sort_key), baseline)

            # Pure numeric ordering for same prefix
            a, b = rng.randint(0, 10000), rng.randint(0, 10000)
            if a < b:
                self.assertLess(_draft_sort_key(f"DRAFT-{a}"), _draft_sort_key(f"DRAFT-{b}"))

    def test_04_co_change_symmetry_boundedness_and_order_invariance(self) -> None:
        rng = random.Random(2026121104)
        all_dates = [f"2026-12-{day:02d}" for day in range(1, 21)]
        for _ in range(STDLIB_TRIALS):
            n_repos = rng.randint(2, 8)
            metrics = []
            for idx in range(n_repos):
                dates = tuple(sorted(rng.sample(all_dates, k=rng.randint(0, 10))))
                metrics.append(_make_metric(f"repo-{idx}", rng.choice(SCOPES), 1, len(dates), 0, dates))
            min_d = rng.randint(1, 4)
            base_pairs = compute_co_change_pairs(metrics, min_days=min_d, top_n=20)
            shuffled = list(metrics)
            rng.shuffle(shuffled)
            shuf_pairs = compute_co_change_pairs(shuffled, min_days=min_d, top_n=20)
            self.assertEqual(base_pairs, shuf_pairs)
            for pair in base_pairs:
                self.assertLess(pair.repo_a, pair.repo_b)
                self.assertGreaterEqual(pair.co_change_days, min_d)
                self.assertLessEqual(pair.co_change_days, pair.union_days)
                self.assertGreaterEqual(pair.jaccard_pct, 0.0)
                self.assertLessEqual(pair.jaccard_pct, 100.0)

    def test_05_hooks_permutation_invariance_and_as_of_cutoff_monotonicity(self) -> None:
        rng = random.Random(2026121105)
        tools = ("Bash", "Read", "Edit", "Write", "Grep")
        with tempfile.TemporaryDirectory() as tmp:
            base = pathlib.Path(tmp)
            for trial in range(40):
                d1 = base / f"h_{trial}_a"
                d2 = base / f"h_{trial}_b"
                d1.mkdir()
                d2.mkdir()
                receipts = []
                blocks = []
                for _ in range(rng.randint(1, 20)):
                    day = rng.randint(1, 15)
                    ts = f"2026-12-{day:02d}T{rng.randint(0, 23):02d}:00:00Z"
                    ev = rng.choice(["PostToolUse", "PostToolUseFailure", "Stop"])
                    receipts.append({"event": ev, "tool_name": rng.choice(tools), "timestamp": ts})
                for _ in range(rng.randint(0, 8)):
                    day = rng.randint(1, 15)
                    ts = f"2026-12-{day:02d}T{rng.randint(0, 23):02d}:00:00Z"
                    blocks.append({"event": rng.choice(["PreToolUse", "Stop"]), "hook_name": "g", "timestamp": ts})

                (d1 / "nerf-receipts.jsonl").write_text(
                    "\n".join(json.dumps(r) for r in receipts) + "\n", encoding="utf-8"
                )
                (d1 / "hook-blocks.jsonl").write_text(
                    "\n".join(json.dumps(b) for b in blocks) + "\n", encoding="utf-8"
                )
                shuf_r = list(receipts)
                shuf_b = list(blocks)
                rng.shuffle(shuf_r)
                rng.shuffle(shuf_b)
                (d2 / "nerf-receipts.jsonl").write_text(
                    "\n".join(json.dumps(r) for r in shuf_r) + "\n", encoding="utf-8"
                )
                (d2 / "hook-blocks.jsonl").write_text(
                    "\n".join(json.dumps(b) for b in shuf_b) + "\n", encoding="utf-8"
                )

                day_lo = rng.randint(1, 15)
                day_hi = rng.randint(day_lo, 15)
                t_lo = datetime.datetime(2026, 12, day_lo, 23, 59, tzinfo=datetime.timezone.utc)
                t_hi = datetime.datetime(2026, 12, day_hi, 23, 59, tzinfo=datetime.timezone.utc)

                m1_hi = collect_hooks_pillar(d1, as_of=t_hi)
                m2_hi = collect_hooks_pillar(d2, as_of=t_hi)
                self.assertEqual(m1_hi, m2_hi)

                m1_lo = collect_hooks_pillar(d1, as_of=t_lo)
                self.assertLessEqual(m1_lo.post_tool_use, m1_hi.post_tool_use)
                self.assertLessEqual(m1_lo.post_tool_failure, m1_hi.post_tool_failure)
                self.assertLessEqual(m1_lo.stop_events, m1_hi.stop_events)
                if m1_lo.hook_block_events is not None and m1_hi.hook_block_events is not None:
                    self.assertLessEqual(m1_lo.hook_block_events, m1_hi.hook_block_events)
                for rate in (
                    m1_hi.tool_failure_rate_pct,
                    m1_hi.unplanned_edit_rate_pct,
                    m1_hi.draft_promotion_rate_pct,
                    m1_hi.hook_block_rate_pct,
                ):
                    if rate is not None:
                        self.assertGreaterEqual(rate, 0.0)
                        self.assertLessEqual(rate, 100.0)

    def test_06_central_docs_accounting_and_bool_immunity(self) -> None:
        rng = random.Random(2026121106)
        with tempfile.TemporaryDirectory() as tmp:
            cd = pathlib.Path(tmp)
            for _ in range(120):
                items = []
                for _ in range(rng.randint(0, 20)):
                    is_oss = rng.random() < 0.25
                    proj = (
                        rng.choice(["freeride/.opensource", "a/.opensource/sub", ".opensource"])
                        if is_oss
                        else rng.choice(["demo", "dev-tools/foo", "global-claude"])
                    )
                    items.append(
                        {
                            "category": rng.choice(["design", "decision", "ops-sec"]),
                            "project": proj,
                            "origin_scope": rng.choice(["workspace", "global-claude"]),
                            "extension": rng.choice([".md", ".json", ".yaml", ".py"]),
                        }
                    )
                real_r = rng.randint(0, 50)
                warns = ["unclassified"] if rng.random() < 0.3 else []
                (cd / "MANIFEST.json").write_text(
                    json.dumps(
                        {
                            "total_count": len(items),
                            "redaction_stats": {"BOOL_TRUE": True, "BOOL_FALSE": False, "REAL": real_r},
                            "audit_warnings": warns,
                            "items": items,
                        }
                    ),
                    encoding="utf-8",
                )
                m = collect_central_docs_pillar(cd)
                self.assertEqual(m.md_files + m.non_md_files, m.clean_files)
                self.assertEqual(m.clean_files + m.opensource_leak_files, len(items))
                self.assertEqual(m.redaction_total, real_r)
                expected_status = "warn" if (warns or m.opensource_leak_files > 0) else "live"
                self.assertEqual(m.status, expected_status)

    def test_07_checker_fuzz_no_crash_and_fence_inline_immunity(self) -> None:
        rng = random.Random(2026121107)
        with tempfile.TemporaryDirectory() as tmp:
            gdir = pathlib.Path(tmp)
            (gdir / "ok.md").write_text("# OK\n", encoding="utf-8")
            for _ in range(STDLIB_TRIALS):
                safe_body = "\n".join(
                    [
                        "# Fuzz Doc",
                        _rand_text(rng, 4).replace("/Users/", "/var/"),
                        "Inline `/Users/alice/secret` and `[broken](./missing.md)`",
                        "```sh",
                        "echo /Users/alice/in-fence",
                        "[broken](./missing-in-fence.md)",
                        "```",
                        "> ~~~md",
                        "> /Users/bob/in-quoted-tilde",
                        "> [broken](./missing-in-quote.md)",
                        "> ~~~",
                        "[valid](./ok.md)",
                    ]
                )
                (gdir / "README.md").write_text(safe_body, encoding="utf-8")
                r_path = _check_local_absolute_paths(gdir, ("README.md",))
                r_link = _check_relative_links(gdir, ("README.md",))
                self.assertEqual(r_path.status, "PASS", msg=str(r_path))
                self.assertEqual(r_link.status, "PASS", msg=str(r_link))

    def test_08_checker_severity_monotonicity(self) -> None:
        rng = random.Random(2026121108)
        with tempfile.TemporaryDirectory() as tmp:
            gdir = pathlib.Path(tmp)
            (gdir / "ok.md").write_text("# OK\n", encoding="utf-8")
            for _ in range(80):
                base = "# Doc\n" + "[good](./ok.md)\n" + _rand_text(rng, 2).replace("/Users/", "/example/")
                bad_user = f"user{rng.randint(1, 99)}"
                with_abs = base + f"\nSee /Users/{bad_user}\n"
                with_broken = base + f"\n[bad](./missing_{rng.randint(1, 999)}.md)\n"

                (gdir / "README.md").write_text(with_abs, encoding="utf-8")
                self.assertEqual(_check_local_absolute_paths(gdir, ("README.md",)).status, "FAIL")

                (gdir / "README.md").write_text(with_broken, encoding="utf-8")
                self.assertEqual(_check_relative_links(gdir, ("README.md",)).status, "FAIL")

    def test_09_bak_quarantine_case_insensitive_invariants(self) -> None:
        rng = random.Random(2026121109)
        for _ in range(STDLIB_TRIALS):
            suffix = rng.choice([".bak", ".BAK", ".Bak", ".bAk"])
            stem = f"doc_{rng.randint(1, 999)}"
            self.assertTrue(_has_bak_segment(pathlib.Path(f"a/b/{stem}{suffix}")))
            self.assertTrue(_has_bak_segment(pathlib.Path(f"dir{suffix}/nested/{stem}.md")))
            self.assertFalse(_has_bak_segment(pathlib.Path(f"a/backup/{stem}_bak.md")))

    def test_10_table_cell_escaping_never_breaks_markdown_columns(self) -> None:
        rng = random.Random(2026121110)
        for _ in range(STDLIB_TRIALS):
            raw = _rand_text(rng, 4) + "\r\n|extra|pipe|"
            for esc_fn in (metrics_esc_cell, garden_esc_cell):
                out = esc_fn(raw)
                self.assertNotIn("\n", out)
                self.assertNotIn("\r", out)
                # Every pipe must be preceded by a backslash
                for idx, ch in enumerate(out):
                    if ch == "|":
                        self.assertGreater(idx, 0)
                        self.assertEqual(out[idx - 1], "\\")

    def test_11_bundle_json_roundtrip_invariance(self) -> None:
        rng = random.Random(2026121111)
        for _ in range(80):
            scope = rng.choice(SCOPES)
            w_s = rng.randint(0, 30)
            w_l = rng.randint(w_s, 60)
            fx = rng.randint(0, w_l)
            rm = _make_metric("demo-repo", scope, w_s, w_l, fx, ("2026-12-09", "2026-12-10"))
            assign = assign_repo_cell(rm)
            snap = WorkspaceSnapshot(
                schema_version="1.0.0",
                generated_at="2026-12-11 12:00 +0900",
                short_window_days=7,
                long_window_days=30,
                repo_metrics=(rm,),
                assignments=(assign,),
                co_change_pairs=(CoChangePair("a", "b", 2, 3, 66.7),),
                hook_metrics=HookMetrics(
                    status="partial",
                    date_start="2026-12-01",
                    date_end="2026-12-10",
                    post_tool_use=10,
                    post_tool_failure=1,
                    stop_events=2,
                    tool_failure_rate_pct=9.09,
                    top_failed_tools=(("Bash", 1),),
                    pipeline_sessions=3,
                    edited_sessions=2,
                    plan_mode_sessions=2,
                    plan_approved_sessions=1,
                    edited_before_plan_sessions=1,
                    unplanned_edit_rate_pct=50.0,
                    drafts_created=5,
                    drafts_promoted=3,
                    draft_promotion_rate_pct=60.0,
                    hook_block_events=None,
                    hook_block_rate_pct=None,
                    dead_rules_records=0,
                    context_hogs_records=0,
                    config_watch_records=0,
                    dead_end_records=0,
                ),
                ebpf_metrics=EbpfMetrics("not_connected", "svc", 0, None, None, None, "not connected"),
                central_docs=CentralDocsMetrics(
                    status="live",
                    generated_at="2026-12-11T12:00:00+09:00",
                    total_files=2,
                    clean_files=2,
                    opensource_leak_files=0,
                    md_files=1,
                    non_md_files=1,
                    decision_digest_count=1,
                    extracted_prompt_count=10,
                    preserved_prompt_count=2,
                    trajectory_session_count=1,
                    trajectory_event_count=5,
                    git_commit_count=3,
                    redaction_total=4,
                    counts_by_category=(("design", 2),),
                    clean_counts_by_category=(("design", 2),),
                    counts_by_hierarchy=(("L1-repo-context", 2),),
                    counts_by_origin_scope=(("workspace", 2),),
                    audit_warnings=(),
                ),
            )
            cat = GardenCatalog(
                workspace_status="live",
                repos_total=2,
                workspace_repos=(RepoOwnership("demo-repo", "demo-repo", "git@x:y.git", "antigravity"),),
                owner_counts=(("antigravity", 1),),
                bin_symlink_count=1,
                tools_repo_count=1,
                tools_external_count=0,
                handoff_states=(HandoffRepoState("f", "f", "claude", "main", 0, 1, ("DRAFT-1",)),),
                maps=(MapFileInfo("maps/00.md", "Map", "2026-12-01", 10),),
                dated_notes=(NoteFileInfo("2026-12-10-a.md", "2026-12-10", "Note", 5),),
                root_living_docs=(("README.md", 20),),
                badge_files=("badges/r.svg",),
                code_packages=(("garden/", 6),),
                has_ref_index=True,
                has_prompt_methods=False,
                has_trace_dashboard=False,
            )
            bundle = GardenBundle(schema_version="1.0.0", snapshot=snap, catalog=cat)
            raw = json.dumps(bundle.to_dict(), sort_keys=True)
            reconstructed = GardenBundle.from_dict(json.loads(raw))
            self.assertEqual(reconstructed.to_dict(), bundle.to_dict())

    def test_12_e2e_randomized_cli_idempotency_and_cross_tz_invariance(self) -> None:
        from tests.test_regression import _build_full_fixture, _git

        rng = random.Random(2026121112)
        for trial in range(3):
            with tempfile.TemporaryDirectory() as tmp:
                root = pathlib.Path(tmp)
                ws, cd, hooks, garden = _build_full_fixture(root)
                # Mutate drafts, profile, and maps randomly per trial
                n_extra = rng.randint(1, 10)
                drafts = ws / "coralstay-software-factory" / "backlog" / "drafts"
                for k in range(20, 20 + n_extra):
                    (drafts / f"draft-{k} - prop-{trial}-{k}.md").write_text(f"# D{k}\n", encoding="utf-8")
                _git(ws / "coralstay-software-factory", ["add", "-A"])
                _git(
                    ws / "coralstay-software-factory",
                    ["commit", "-q", "-m", f"docs: prop drafts {trial}"],
                    {"GIT_AUTHOR_DATE": "2026-12-10T11:00:00+09:00", "GIT_COMMITTER_DATE": "2026-12-10T11:00:00+09:00"},
                )
                (ws / ".github-profile" / "README.md").write_text(f"# Profile trial {trial}\n", encoding="utf-8")

                common = [
                    "--garden-dir",
                    str(garden),
                    "--workspace",
                    str(ws),
                    "--central-docs",
                    str(cd),
                    "--hooks-dir",
                    str(hooks),
                ]
                env_base = dict(os.environ)
                env_base["NO_COLOR"] = "1"

                r1 = subprocess.run(
                    [sys.executable, str(GARDEN_CLI), "sync", *common, "--json"],
                    stdin=subprocess.DEVNULL,
                    text=True,
                    capture_output=True,
                    check=False,
                    env=env_base,
                )
                self.assertEqual(r1.returncode, 0, msg=r1.stderr)
                self.assertGreaterEqual(json.loads(r1.stdout)["changed_count"], 1)

                tree_after_1 = {
                    p.relative_to(garden).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
                    for p in sorted(garden.rglob("*"))
                    if ".git" not in p.parts and p.is_file()
                }

                r2 = subprocess.run(
                    [sys.executable, str(GARDEN_CLI), "sync", *common, "--json"],
                    stdin=subprocess.DEVNULL,
                    text=True,
                    capture_output=True,
                    check=False,
                    env=env_base,
                )
                self.assertEqual(r2.returncode, 0, msg=r2.stderr)
                self.assertEqual(json.loads(r2.stdout)["changed_count"], 0)
                tree_after_2 = {
                    p.relative_to(garden).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
                    for p in sorted(garden.rglob("*"))
                    if ".git" not in p.parts and p.is_file()
                }
                self.assertEqual(tree_after_1, tree_after_2)

                # Byte-identical JSON check across UTC vs Asia/Seoul
                out_tz = []
                for tz in ("UTC", "Asia/Seoul"):
                    env_tz = dict(env_base)
                    env_tz["TZ"] = tz
                    rc_chk = subprocess.run(
                        [sys.executable, str(GARDEN_CLI), "check", *common, "--strict-upstream", "--json"],
                        stdin=subprocess.DEVNULL,
                        text=True,
                        capture_output=True,
                        check=False,
                        env=env_tz,
                    )
                    self.assertEqual(rc_chk.returncode, 0, msg=rc_chk.stdout + rc_chk.stderr)
                    self.assertEqual(json.loads(rc_chk.stdout)["verdict"], "PASS")
                    out_tz.append(rc_chk.stdout)
                self.assertEqual(out_tz[0], out_tz[1])

    def test_13_svg_badge_xml_validity_escaping_and_width_monotonicity(self) -> None:
        from xml.etree import ElementTree

        rng = random.Random(2026121213)
        xml_tricky = ("저장소", "추적 기록", "A & B <C> \"D\" 'E'", "5,217 Prompts · 1,933 Docs", "🚀", "", "W" * 20)
        for _ in range(STDLIB_TRIALS):
            label = rng.choice(xml_tricky) + _rand_text(rng, 1).replace("\n", " ")
            value = rng.choice(xml_tricky) + _rand_text(rng, 1).replace("\n", " ")
            extra = rng.choice(["a", "가", "123", "MW"])
            color = rng.choice(["#0969da", "#6e56cf", "invalid-color", "#zzzzzz", "<script>"])

            w_base = estimate_badge_segment_width(value)
            w_ext = estimate_badge_segment_width(value + extra)
            self.assertLessEqual(w_base, w_ext)

            svg1 = render_badge_svg(label, value, color=color)
            svg2 = render_badge_svg(label, value, color=color)
            self.assertEqual(svg1, svg2)
            root_el = ElementTree.fromstring(svg1)
            self.assertTrue(root_el.tag.endswith("svg"))
            self.assertEqual(int(root_el.attrib["width"]), estimate_badge_segment_width(label) + w_base)

    def test_14_snapshot_diff_identity_and_antisymmetry(self) -> None:
        rng = random.Random(2026121214)

        def _rand_snap(tag: str) -> WorkspaceSnapshot:
            n = rng.randint(1, 5)
            repo_names = sorted(rng.sample(["alpha", "beta", "gamma", "delta", "epsilon", "zeta"], k=n))
            rms = []
            assigns = []
            for rname in repo_names:
                scope = rng.choice(SCOPES)
                ws = rng.randint(0, 20)
                wl = rng.randint(max(ws, 0), 40)
                fx = rng.randint(0, wl)
                rm = _make_metric(rname, scope, ws, wl, fx, ("2026-12-10",))
                rms.append(rm)
                assigns.append(assign_repo_cell(rm))
            hm = HookMetrics(
                status="partial",
                date_start="2026-12-01",
                date_end="2026-12-10",
                post_tool_use=100,
                post_tool_failure=rng.randint(0, 20),
                stop_events=10,
                tool_failure_rate_pct=round(rng.uniform(0.0, 20.0), 2),
                top_failed_tools=(("Bash", 1),),
                pipeline_sessions=10,
                edited_sessions=10,
                plan_mode_sessions=5,
                plan_approved_sessions=5,
                edited_before_plan_sessions=3,
                unplanned_edit_rate_pct=round(rng.uniform(0.0, 100.0), 2),
                drafts_created=10,
                drafts_promoted=7,
                draft_promotion_rate_pct=round(rng.uniform(0.0, 100.0), 2),
                hook_block_events=None,
                hook_block_rate_pct=None,
                dead_rules_records=0,
                context_hogs_records=0,
                config_watch_records=0,
                dead_end_records=0,
            )
            cd = CentralDocsMetrics(
                status="live",
                generated_at="2026-12-12T00:00:00+09:00",
                total_files=100,
                clean_files=rng.randint(50, 200),
                opensource_leak_files=rng.randint(0, 5),
                md_files=50,
                non_md_files=0,
                decision_digest_count=1,
                extracted_prompt_count=rng.randint(100, 6000),
                preserved_prompt_count=10,
                trajectory_session_count=rng.randint(1, 100),
                trajectory_event_count=100,
                git_commit_count=100,
                redaction_total=10,
                counts_by_category=(),
                clean_counts_by_category=(),
                counts_by_hierarchy=(),
                counts_by_origin_scope=(),
                audit_warnings=(),
            )
            return WorkspaceSnapshot(
                schema_version="1.0.0",
                generated_at=f"2026-12-12 00:0{tag} +0900",
                short_window_days=7,
                long_window_days=30,
                repo_metrics=tuple(rms),
                assignments=tuple(assigns),
                co_change_pairs=(),
                hook_metrics=hm,
                ebpf_metrics=EbpfMetrics("not_connected", "svc", 0, None, None, None, "none"),
                central_docs=cd,
            )

        for _ in range(120):
            a = _rand_snap("1")
            b = _rand_snap("2")

            # Identity: diff(A, A) == 0 everywhere
            d_aa = compute_snapshot_diff(a, a)
            self.assertFalse(d_aa.has_changes)
            self.assertEqual(d_aa.commits_long_delta, 0)
            self.assertEqual(d_aa.global_q_fix_delta_pct, 0.0)
            self.assertEqual(d_aa.cell_moves, ())
            self.assertEqual(d_aa.quality_moves, ())
            self.assertEqual(d_aa.regressions, ())
            self.assertEqual(d_aa.improvements, ())

            # Antisymmetry: diff(A, B) == -diff(B, A)
            d_ab = compute_snapshot_diff(a, b)
            d_ba = compute_snapshot_diff(b, a)
            self.assertEqual(d_ab.has_changes, d_ba.has_changes)
            self.assertEqual(d_ab.repo_count_delta, -d_ba.repo_count_delta)
            self.assertEqual(d_ab.commits_long_delta, -d_ba.commits_long_delta)
            self.assertEqual(d_ab.work_long_delta, -d_ba.work_long_delta)
            self.assertEqual(d_ab.fix_long_delta, -d_ba.fix_long_delta)
            self.assertAlmostEqual(d_ab.global_o_proc_delta_pct, -d_ba.global_o_proc_delta_pct, places=5)
            self.assertAlmostEqual(d_ab.global_q_fix_delta_pct, -d_ba.global_q_fix_delta_pct, places=5)
            self.assertEqual(d_ab.warning_cells_delta, -d_ba.warning_cells_delta)
            self.assertEqual(d_ab.rework_alerts_delta, -d_ba.rework_alerts_delta)
            self.assertEqual(d_ab.repos_added, d_ba.repos_removed)
            self.assertEqual(d_ab.repos_removed, d_ba.repos_added)
            self.assertEqual(len(d_ab.cell_moves), len(d_ba.cell_moves))
            self.assertEqual(len(d_ab.quality_moves), len(d_ba.quality_moves))
            self.assertEqual(len(d_ab.regressions), len(d_ba.improvements))
            self.assertEqual(len(d_ab.improvements), len(d_ba.regressions))
            self.assertEqual(d_ab.clean_files_delta, -(d_ba.clean_files_delta or 0))
            self.assertEqual(d_ab.opensource_leak_delta, -(d_ba.opensource_leak_delta or 0))
            self.assertEqual(d_ab.extracted_prompts_delta, -(d_ba.extracted_prompts_delta or 0))

    def test_15_markdown_scaffold_validate_roundtrip_and_slug_invariants(self) -> None:
        from garden.markdown_schema import (
            CREATABLE_DOC_TYPES,
            scaffold_markdown_document,
            validate_markdown_document,
        )

        rng = random.Random(2026121215)
        alphabet = "abcdefghijklmnopqrstuvwxyz0123456789 _-!@"
        for _ in range(140):
            dtype = rng.choice(CREATABLE_DOC_TYPES)
            raw_slug = "a" + "".join(rng.choice(alphabet) for _ in range(rng.randint(3, 18)))
            title = f"Title {rng.randint(1, 9999)}"
            day = rng.randint(12, 28)
            date_str = f"2026-12-{day:02d}"
            prio = rng.choice(("high", "medium", "low"))
            rel, content = scaffold_markdown_document(
                dtype,
                raw_slug,
                title=title,
                target_repos=("github-gardenning",),
                owner="antigravity",
                priority=prio,
                created_date=date_str,
            )
            violations = validate_markdown_document(rel, content, strict_since="2026-12-12")
            self.assertEqual(violations, [], msg=f"dtype={dtype} rel={rel} violations={violations}")
            self.assertNotIn("\r\n", content)
            self.assertTrue(content.endswith("\n"))
            self.assertNotIn("/Users/", content)

    def test_16_reconcile_edge_trigger_silence_and_cooldown_invariants(self) -> None:
        from tests.test_reconcile import RECONCILE

        rng = random.Random(2026121216)
        base = datetime.datetime(2026, 12, 12, 0, 0, tzinfo=datetime.timezone.utc)
        for _ in range(120):
            cooldown = rng.choice((6.0, 12.0, 24.0))
            elapsed = rng.uniform(0.0, 36.0)
            prev_status = rng.choice(("CLEAN", "RECOVERED", "DEGRADED", "STILL_DEGRADED"))
            prev_fp = rng.choice(("", "aaa111", "bbb222"))
            cur_fp = rng.choice(("", "aaa111", "bbb222"))
            prev_state = {
                "status": prev_status,
                "fingerprint": prev_fp,
                "last_notified_at": base.isoformat(),
            }
            now = base + datetime.timedelta(hours=elapsed)
            if not cur_fp:
                dec = RECONCILE.evaluate_transition(prev_state, (), "", False, now, cooldown)
                # Invariant 1: Silence on green (CLEAN or RECOVERED never notifies)
                self.assertFalse(dec.notify)
                self.assertIn(dec.status, ("CLEAN", "RECOVERED"))
            else:
                dec = RECONCILE.evaluate_transition(prev_state, ("markers.drift",), cur_fp, True, now, cooldown)
                # Invariant 2: Same persistent failure inside cooldown is ALWAYS suppressed
                if prev_status in ("DEGRADED", "STILL_DEGRADED") and prev_fp == cur_fp and elapsed < cooldown:
                    self.assertFalse(dec.notify)
                    self.assertTrue(dec.suppressed)
                # Invariant 3: Fresh failure or changed fingerprint ALWAYS notifies once
                if prev_status not in ("DEGRADED", "STILL_DEGRADED") or prev_fp != cur_fp:
                    self.assertTrue(dec.notify)
                    self.assertFalse(dec.suppressed)

    def test_17_stack_join_permutation_invariance_and_drift_monotonicity(self) -> None:
        from stack.core import join_stack_report
        from stack.domain import CuratedRationale, DependencyFact

        rng = random.Random(2026121217)
        for _ in range(100):
            n_facts = rng.randint(1, 20)
            facts: list[DependencyFact] = []
            for _i in range(n_facts):
                pkg = rng.choice(("ruff", "mypy", "next", "flyway", "postgres"))
                eco = {"ruff": "pypi", "mypy": "pypi", "next": "npm", "flyway": "maven", "postgres": "oci"}[pkg]
                cat = {"ruff": "ci-tool", "mypy": "ci-tool", "next": "framework", "flyway": "library", "postgres": "container"}[pkg]
                ver = rng.choice(("1.0.0", "2.0.0", "managed"))
                repo = rng.choice(("github-gardenning", "dev-toolchain", "web-app"))
                facts.append(DependencyFact(f"pkg:{eco}/{pkg}@{ver}", pkg, eco, cat, ver, repo, "manifest"))

            shuffled = list(facts)
            rng.shuffle(shuffled)
            rat = (
                CuratedRationale(
                    "catalog/tech-stack/ruff.md",
                    ("pkg:pypi/ruff",),
                    "Ruff",
                    "ci-tool",
                    "adopt",
                    "active",
                    "https://docs.astral.sh/ruff/",
                    "https://github.com/astral-sh/ruff",
                    "f",
                    "w",
                    "t",
                    "u",
                    "2026-12-12",
                ),
            )
            r1 = join_stack_report(("github-gardenning", "dev-toolchain", "web-app"), 3, facts, rat, {}, "2026-12-12 00:00 +0900")
            r2 = join_stack_report(("web-app", "github-gardenning", "dev-toolchain"), 3, shuffled, rat, {}, "2026-12-12 00:00 +0900")
            # Permutation invariance: exact identical JSON dict regardless of input order
            self.assertEqual(r1.to_dict(), r2.to_dict())
            self.assertEqual(r1.to_cyclonedx_dict(), r2.to_cyclonedx_dict())
            self.assertEqual(r1.curated_count + r1.uncurated_count, r1.total_entries)

    def test_18_gate_audit_escape_and_mttr_order_invariance_and_bounds(self) -> None:
        from garden.gate_audit_core import (
            CommitEvent,
            WorkflowRunRecord,
            compute_escape_metrics,
            compute_remote_run_metrics,
        )

        rng = random.Random(2026121218)
        subjects = (
            "feat(ci): add check",
            "fix(cli): fix bug",
            "revert: undo broken patch",
            "docs(sync): refresh baseline",
            "Merge pull request #9 from main",
            "refactor(core): simplify",
        )
        file_pools = (
            ("garden/cli.py",),
            ("garden/cli.py", "tests/test_cli_contract.py"),
            (".github/workflows/ci.yml",),
            ("README.md",),
        )
        for _ in range(100):
            n = rng.randint(1, 20)
            events = [
                CommitEvent(
                    sha=f"{i:07x}",
                    timestamp_iso=f"2026-12-12T{i % 24:02d}:00:00Z",
                    subject=rng.choice(subjects),
                    sig_status=rng.choice(("G", "G", "G", "N")),
                    changed_files=rng.choice(file_pools),
                )
                for i in range(n)
            ]
            shuffled = list(events)
            rng.shuffle(shuffled)
            e1 = compute_escape_metrics(events)
            e2 = compute_escape_metrics(shuffled)
            self.assertEqual(e1.work_commits, e2.work_commits)
            self.assertEqual(e1.fix_commits, e2.fix_commits)
            self.assertEqual(e1.q_fix_pct, e2.q_fix_pct)
            self.assertEqual(e1.closed_loop_fixes, e2.closed_loop_fixes)
            self.assertEqual(e1.closed_loop_fix_rate_pct, e2.closed_loop_fix_rate_pct)
            self.assertEqual(e1.unsigned_commits, e2.unsigned_commits)
            self.assertLessEqual(e1.fix_commits, e1.work_commits)
            self.assertLessEqual(e1.closed_loop_fixes, e1.fix_commits)
            if e1.q_fix_pct is not None:
                self.assertGreaterEqual(e1.q_fix_pct, 0.0)
                self.assertLessEqual(e1.q_fix_pct, 100.0)

            runs = [
                WorkflowRunRecord(
                    run_id=k + 1,
                    workflow_name=rng.choice(("CI", "Pages")),
                    status="completed",
                    conclusion=rng.choice(("success", "failure")),
                    attempt=rng.choice((1, 1, 2)),
                    created_at=f"2026-12-12T00:{k:02d}:00Z",
                    updated_at=f"2026-12-12T00:{k:02d}:30Z",
                    head_sha=f"sha{k}",
                )
                for k in range(rng.randint(1, 12))
            ]
            runs_shuf = list(runs)
            rng.shuffle(runs_shuf)
            m1 = compute_remote_run_metrics(runs)
            m2 = compute_remote_run_metrics(runs_shuf)
            self.assertEqual(m1, m2)
            if m1[4] is not None:
                self.assertGreaterEqual(m1[4], 0.0)


if __name__ == "__main__":
    unittest.main()
