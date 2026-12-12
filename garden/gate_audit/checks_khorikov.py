# ---
# title: garden-gate-audit-checks-khorikov
# description: gate-audit TestCase AST(G5)·커버리지 JSON 파서 및 코리코프 4기둥 추출기
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] TestCase AST 순회(G5 보상해킹·변이 차단)와 코리코프 Ch.4 4대 기둥(P_reg·R_ref·
#   F_fast·M_maint) 테스트 가치 신호 추출을 단일 모듈로 응집해 중복 AST 순회를 제거한다.
# [동작] 입력: 저장소 경로·coverage.json 경로·RemoteTelemetry → 처리: TestCase AST
#   검사·단언/취약 목 결합 계측·CI fast-gate 타임아웃 추출 → 출력: GateCheck(G5)·Scorecard.
# [확인] tests/test_gate_audit.py·28종 카나리아(G5/RT-G5/KH-ZERO/KH-TRIV) 통과로 확인.
# [한계] 정적·AST 프록시 계측이며 도메인 유의성과 의미적 리팩터링 내성은 사람 리뷰가 필요하다.
"""TestCase AST guardrail (G5), coverage reader, and Khorikov 4-pillar test-value extractor."""

from __future__ import annotations

import ast
import json
import math
import pathlib
import re
from collections.abc import Iterator

from garden.gate_audit.checks_code import (
    count_comment_suppressions,
    get_toml_section,
    iter_prod_py,
    parse_pyproject_sections,
    read_text,
    strip_yaml_comments,
)
from garden.gate_audit.models import GateCheck, RemoteTelemetry, TestValueScorecard
from garden.gate_audit.scoring import compute_khorikov_test_value

_MOCK_INTERACTION_ATTRS = frozenset(
    {
        "assert_called",
        "assert_called_once",
        "assert_called_with",
        "assert_called_once_with",
        "assert_any_call",
        "assert_has_calls",
        "call_count",
    }
)


def _is_skip_decorator(dec: ast.expr) -> bool:
    if isinstance(dec, ast.Call):
        return _is_skip_decorator(dec.func)
    name = (
        dec.attr
        if isinstance(dec, ast.Attribute)
        else (dec.id if isinstance(dec, ast.Name) else "")
    )
    return name in ("skip", "skipIf", "skipUnless")


def _is_trivial_constant_assert(call: ast.Call) -> bool:
    if not isinstance(call.func, ast.Attribute):
        return False
    attr = call.func.attr
    arg0 = call.args[0] if call.args else None
    if isinstance(arg0, ast.Constant):
        if attr == "assertTrue" and bool(arg0.value):
            return True
        if attr == "assertFalse" and not bool(arg0.value):
            return True
        if attr == "assertEqual" and len(call.args) >= 2:
            arg1 = call.args[1]
            return isinstance(arg1, ast.Constant) and arg0.value == arg1.value
    return False


def _is_testcase_class(node: ast.ClassDef) -> bool:
    for base in node.bases:
        if isinstance(base, ast.Attribute) and base.attr == "TestCase":
            return True
        if isinstance(base, ast.Name) and base.id == "TestCase":
            return True
    return False


def _iter_file_testcase_methods(
    py_path: pathlib.Path,
) -> Iterator[tuple[ast.ClassDef, ast.FunctionDef | ast.AsyncFunctionDef, bool]]:
    try:
        tree = ast.parse(read_text(py_path), filename=str(py_path))
    except SyntaxError:
        return
    for node in tree.body:
        if not isinstance(node, ast.ClassDef) or not _is_testcase_class(node):
            continue
        cls_skipped = any(_is_skip_decorator(d) for d in node.decorator_list)
        for item in node.body:
            if not isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            if not item.name.startswith("test_"):
                continue
            item_skipped = cls_skipped or any(_is_skip_decorator(d) for d in item.decorator_list)
            yield node, item, item_skipped


def iter_testcase_methods(
    tests_dir: pathlib.Path,
) -> Iterator[tuple[ast.ClassDef, ast.FunctionDef | ast.AsyncFunctionDef, bool]]:
    """Yield `(cls_node, method_node, is_skipped)` for every `test_*` in TestCase classes."""
    if not tests_dir.is_dir():
        return
    for path in sorted(tests_dir.glob("test_*.py")):
        yield from _iter_file_testcase_methods(path)


def _count_real_asserts(item: ast.FunctionDef | ast.AsyncFunctionDef) -> int:
    count = 0
    for sub in ast.walk(item):
        if not isinstance(sub, ast.Call):
            continue
        is_self_assert = (
            isinstance(sub.func, ast.Attribute)
            and sub.func.attr.startswith("assert")
            and isinstance(sub.func.value, ast.Name)
            and sub.func.value.id == "self"
        )
        if is_self_assert and not _is_trivial_constant_assert(sub):
            count += 1
    return count


def count_ast_tests_and_asserts(tests_dir: pathlib.Path) -> tuple[int, int, int, int]:
    """Return `(active_tests, real_asserts, skipped_tests, mutation_tests)` via AST scan."""
    active_tests = 0
    real_asserts = 0
    skipped_tests = 0
    mutation_tests = 0
    for cls_node, item, is_skipped in iter_testcase_methods(tests_dir):
        if is_skipped:
            skipped_tests += 1
            continue
        active_tests += 1
        if cls_node.name == "CoreInvariantMutationSelfCheckTests":
            mutation_tests += 1
        real_asserts += _count_real_asserts(item)
    return (active_tests, real_asserts, skipped_tests, mutation_tests)


def check_g5_guardrail_and_mutation(garden_dir: pathlib.Path) -> GateCheck:
    """Check G5: Test/assert AST floors, zero @skip, and mutation self-checks."""
    tests, asserts, skipped, mut = count_ast_tests_and_asserts(garden_dir / "tests")
    density = round(asserts / tests, 1) if tests > 0 else 0.0
    ok = tests >= 75 and asserts >= 500 and skipped == 0 and mut >= 4
    detail = (
        "AST floors (>=75 TestCase tests, >=500 real asserts, 0 @skip, >=4 mutation checks) active"
        if ok
        else "Test/assertion floor breached, @unittest.skip found, or mutation self-check missing"
    )
    return GateCheck(
        gate_id="G5",
        name="Anti-Reward-Hacking & Mutation Check",
        sources=("SRC-13", "SRC-14", "SRC-16"),
        status="PASS" if ok else "FAIL",
        metric=f"tests={tests}, asserts={asserts} ({density}/test), mut={mut}, skip={skipped}",
        detail=detail,
    )


def _call_name(fn: ast.expr) -> str:
    if isinstance(fn, ast.Attribute):
        return fn.attr
    if isinstance(fn, ast.Name):
        return fn.id
    return ""


def _str_const(expr: ast.expr) -> str | None:
    if isinstance(expr, ast.Constant) and isinstance(expr.value, str):
        return expr.value
    return None


def _is_private_patch_call(call: ast.Call) -> bool:
    fname = _call_name(call.func)
    if fname == "patch" and call.args:
        target = _str_const(call.args[0])
        return target is not None and "._" in target
    if fname == "object" and len(call.args) >= 2:
        attr_name = _str_const(call.args[1])
        return attr_name is not None and attr_name.startswith("_")
    return False


def _test_method_is_brittle(item: ast.FunctionDef | ast.AsyncFunctionDef) -> bool:
    """Return True if a test couples to private internals or mock call assertions."""
    for sub in ast.walk(item):
        if isinstance(sub, ast.Attribute) and sub.attr in _MOCK_INTERACTION_ATTRS:
            return True
        if isinstance(sub, ast.Call) and _is_private_patch_call(sub):
            return True
    return False


def _measure_test_suite_khorikov_signals(tests_dir: pathlib.Path) -> tuple[int, float]:
    """Return `(brittle_tests, avg_test_lines)` across tests/test_*.py."""
    brittle_tests = 0
    lengths: list[int] = []
    for _, item, _ in iter_testcase_methods(tests_dir):
        end_ln = getattr(item, "end_lineno", item.lineno) or item.lineno
        lengths.append(max(1, end_ln - item.lineno + 1))
        if _test_method_is_brittle(item):
            brittle_tests += 1
    avg_lines = (sum(lengths) / len(lengths)) if lengths else 0.0
    return (brittle_tests, avg_lines)


def _measure_fast_gate_feedback(garden_dir: pathlib.Path) -> tuple[bool, int | None]:
    """Return `(fast_deep_split_active, fast_gate_timeout_min)` from ci.yml."""
    ci_active = strip_yaml_comments(read_text(garden_dir / ".github" / "workflows" / "ci.yml"))
    has_split = "fast-gate:" in ci_active and "deep-gate:" in ci_active
    m_job = re.search(r"(?ms)^  fast-gate:\n(.*?)(?:^  [a-zA-Z0-9_-]+:|\Z)", ci_active)
    if m_job:
        m_to = re.search(r"timeout-minutes:\s*(\d+)", m_job.group(1))
        if m_to:
            return (has_split, int(m_to.group(1)))
    m_any = re.search(r"timeout-minutes:\s*(\d+)", ci_active)
    return (has_split, int(m_any.group(1)) if m_any else None)


def read_coverage_pct(coverage_json: pathlib.Path | None) -> tuple[float | None, str | None]:
    """Return `(measured_pct, error_code_or_none)` from optional coverage.py JSON."""
    if coverage_json is None:
        return (None, None)
    if not coverage_json.is_file():
        return (None, "missing_coverage_json")
    try:
        data = json.loads(coverage_json.read_text(encoding="utf-8"))
        totals = data.get("totals", {}) if isinstance(data, dict) else {}
        raw_pct = totals.get("percent_covered") if isinstance(totals, dict) else None
        if not isinstance(raw_pct, (int, float)) or isinstance(raw_pct, bool):
            return (None, "invalid_coverage_json")
        val = float(raw_pct)
        if not math.isfinite(val):
            return (None, "invalid_coverage_json")
        return (round(val, 1), None)
    except (OSError, json.JSONDecodeError, AttributeError):
        return (None, "corrupt_coverage_json")


def evaluate_khorikov_test_value(
    garden_dir: pathlib.Path,
    coverage_json: pathlib.Path | None,
    remote: RemoteTelemetry,
) -> TestValueScorecard:
    """Collect AST/CI inputs and compute Khorikov Ch.4 §4.4.1 TestValueScorecard."""
    active, asserts, skipped, mut = count_ast_tests_and_asserts(garden_dir / "tests")
    brittle, avg_lines = _measure_test_suite_khorikov_signals(garden_dir / "tests")
    all_py = iter_prod_py(garden_dir) + sorted((garden_dir / "tests").rglob("*.py"))
    noqa_count, type_ignore_count = count_comment_suppressions(all_py)
    parsed_toml = parse_pyproject_sections(read_text(garden_dir / "pyproject.toml"))
    deps = get_toml_section(parsed_toml, "project").get("dependencies")
    zero_deps = isinstance(deps, list) and len(deps) == 0
    ci_active = strip_yaml_comments(read_text(garden_dir / ".github" / "workflows" / "ci.yml"))
    cov_floor = (
        "coverage run --source=garden,metrics,stack" in ci_active
        and "--fail-under=80" in ci_active
    )
    measured_cov, cov_err = read_coverage_pct(coverage_json)
    if cov_err in ("invalid_coverage_json", "corrupt_coverage_json"):
        measured_cov = 0.0
    fast_split, fast_timeout = _measure_fast_gate_feedback(garden_dir)
    return compute_khorikov_test_value(
        active_tests=active,
        real_asserts=asserts,
        skipped_tests=skipped,
        mutation_tests=mut,
        brittle_tests=brittle,
        avg_test_lines=avg_lines,
        coverage_pct=measured_cov,
        coverage_floor_active=cov_floor,
        fast_deep_split_active=fast_split,
        fast_gate_timeout_min=fast_timeout,
        flaky_reruns=remote.flaky_reruns if remote.status == "live" else 0,
        noqa_count=noqa_count,
        type_ignore_count=type_ignore_count,
        zero_deps=zero_deps,
    )


__all__ = [
    "check_g5_guardrail_and_mutation",
    "count_ast_tests_and_asserts",
    "evaluate_khorikov_test_value",
    "iter_testcase_methods",
    "read_coverage_pct",
]
