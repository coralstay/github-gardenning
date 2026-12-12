# ---
# title: garden-gate-audit-checks
# description: CI/CD 방어 태세(G1-G12) 정적·AST 검사기 및 코리코프 4기둥 테스트 가치 신호 수집기
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] 1,084줄 gate_audit.py에서 로컬 정적·AST 방어 게이트(G1-G12)와 코리코프 테스트 가치 추출 로직을 분리하고
#   중복된 TestCase AST 순회와 102줄 G7-G12 단일 함수를 개별 게이트 함수로 분해한다.
# [동작] 입력: 저장소 경로·coverage.json 경로·RemoteTelemetry → 처리: TOML/YAML/AST 기반 G1-G12 판정 및
#   TestCase AST 기반 코리코프 4기둥(P_reg·R_ref·F_fast·M_maint) 산출 → 출력: GateCheck 튜플 및 TestValueScorecard.
# [확인] tests/test_gate_audit.py·gate-audit --self-test(28/28 KILL) 통과로 확인.
# [한계] 정적·AST 프록시 계측이며 도메인 유의성과 의미적 리팩터링 내성은 사람 리뷰가 필요하다.
"""Static posture gate checks (G1-G12) and Khorikov test-value AST extractors for gate-audit."""

from __future__ import annotations

import ast
import io
import json
import math
import pathlib
import re
import sys
import tokenize
from collections.abc import Iterator, Sequence

from garden.gate_audit_core import (
    GateCheck,
    RemoteTelemetry,
    TestValueScorecard,
    compute_khorikov_test_value,
)
from garden.gate_audit_telemetry import run_cmd
from stack.adapters import GitWorkspaceScanner, MarkdownRationaleRepository
from stack.core import join_stack_report, parse_manifests
from stack.parsers import build_default_registry

_USES_RE = re.compile(r"""(?:^|\{|,)\s*-?\s*["']?uses["']?\s*:\s*["']?([^\s#,"'}]+)["']?""", re.M)
_SHA_PIN_RE = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)*@[0-9a-f]{40}$")
_NOQA_COMMENT_RE = re.compile(r"#\s*(?:(?:ruff|flake8)\s*:\s*)?(?:noqa\b|disable\[)", re.IGNORECASE)
_TYPE_IGNORE_COMMENT_RE = re.compile(
    r"#\s*(?:type:\s*ignore\b|mypy:\s*(?:ignore-errors|disable-error-code|disallow-untyped-defs\s*=\s*false|allow-))",
    re.IGNORECASE,
)
_FORBIDDEN_BUILTINS = frozenset({"eval", "exec", "compile", "__import__"})
_FORBIDDEN_ATTR_CALLS = frozenset(
    {
        ("os", "system"),
        ("os", "popen"),
        ("posix", "system"),
        ("pty", "spawn"),
        ("pickle", "load"),
        ("pickle", "loads"),
        ("marshal", "load"),
        ("marshal", "loads"),
        ("builtins", "eval"),
        ("builtins", "exec"),
        ("builtins", "compile"),
        ("builtins", "__import__"),
    }
)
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


def _read_text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore") if path.is_file() else ""


def _strip_yaml_comments(text: str) -> str:
    """Strip full-line YAML comments while preserving active keys and inline values."""
    return "\n".join("" if line.lstrip().startswith("#") else line for line in text.splitlines())


def _parse_toml_scalar(val: str) -> object:
    if val.startswith("[") and val.endswith("]"):
        items = re.findall(r'"([^"]+)"|\'([^\']+)\'', val)
        return [a or b for a, b in items]
    if val.startswith("{") and val.endswith("}"):
        return {"_inline_table": val}
    if val in ("true", "false"):
        return val == "true"
    if val.isdigit():
        return int(val)
    if (val.startswith('"') and val.endswith('"')) or (val.startswith("'") and val.endswith("'")):
        return val[1:-1]
    return val


def parse_pyproject_sections(text: str) -> dict[str, dict[str, object]]:
    """Parse pyproject.toml structurally using tomllib (3.11+) or a strict comment-stripping fallback (3.9-3.10)."""
    if sys.version_info >= (3, 11):
        import tomllib

        try:
            loaded = tomllib.loads(text)
            return loaded if isinstance(loaded, dict) else {}
        except ValueError:
            return {}

    result: dict[str, dict[str, object]] = {}
    section = ""
    lines = text.splitlines()
    idx = 0
    while idx < len(lines):
        raw = lines[idx].split("#", 1)[0].strip()
        idx += 1
        if not raw:
            continue
        if raw.startswith("[") and raw.endswith("]"):
            section = raw.strip("[]").strip()
            result.setdefault(section, {})
            continue
        if "=" not in raw or not section:
            continue
        key, val = raw.split("=", 1)
        key = key.strip().strip('"')
        val = val.strip()
        while val.startswith("[") and val.count("[") > val.count("]") and idx < len(lines):
            val += " " + lines[idx].split("#", 1)[0].strip()
            idx += 1
        result[section][key] = _parse_toml_scalar(val)
    return result


def get_toml_section(parsed: dict[str, dict[str, object]], dotted: str) -> dict[str, object]:
    """Fetch a dotted TOML table regardless of whether tomllib (nested) or fallback (flat) parsed it."""
    if dotted in parsed and isinstance(parsed[dotted], dict):
        return parsed[dotted]
    cur: object = parsed
    for part in dotted.split("."):
        if isinstance(cur, dict) and part in cur:
            cur = cur[part]
        else:
            return {}
    return cur if isinstance(cur, dict) else {}


def _iter_prod_py(garden_dir: pathlib.Path) -> list[pathlib.Path]:
    files: list[pathlib.Path] = []
    root_cli = garden_dir / "garden-cli.py"
    if root_cli.is_file():
        files.append(root_cli)
    for sub in ("garden", "metrics", "stack", "scripts"):
        sdir = garden_dir / sub
        if sdir.is_dir():
            files.extend(sorted(sdir.rglob("*.py")))
    return files


def _collect_import_aliases(tree: ast.AST) -> tuple[dict[str, str], dict[str, tuple[str, str]]]:
    mod_aliases: dict[str, str] = {}
    sym_aliases: dict[str, tuple[str, str]] = {}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                mod_aliases[alias.asname or alias.name.split(".")[0]] = alias.name
        elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            for alias in node.names:
                sym_aliases[alias.asname or alias.name] = (node.module, alias.name)
    return mod_aliases, sym_aliases


def _count_call_violations(
    node: ast.Call,
    mod_aliases: dict[str, str],
    sym_aliases: dict[str, tuple[str, str]],
) -> int:
    violations = 0
    if isinstance(node.func, ast.Name):
        if sym_aliases.get(node.func.id) in _FORBIDDEN_ATTR_CALLS:
            violations += 1
    elif isinstance(node.func, ast.Attribute) and isinstance(node.func.value, ast.Name):
        base_mod = mod_aliases.get(node.func.value.id, node.func.value.id)
        if (base_mod, node.func.attr) in _FORBIDDEN_ATTR_CALLS:
            violations += 1
        if base_mod == "subprocess":
            for kw in node.keywords:
                if kw.arg is None:
                    violations += 1
                elif kw.arg == "shell" and not (isinstance(kw.value, ast.Constant) and kw.value.value is False):
                    violations += 1
    for kw in node.keywords:
        if kw.arg == "shell" and not (isinstance(kw.value, ast.Constant) and kw.value.value is False):
            violations += 1
    return violations


def scan_dangerous_ast(py_path: pathlib.Path) -> int:
    """Count forbidden dynamic calls, unsafe subprocess shell/kwargs, and aliased os.system/pickle calls."""
    try:
        tree = ast.parse(_read_text(py_path), filename=str(py_path))
    except SyntaxError:
        return 1
    mod_aliases, sym_aliases = _collect_import_aliases(tree)
    violations = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Name) and node.id in _FORBIDDEN_BUILTINS and isinstance(node.ctx, ast.Load):
            violations += 1
        elif isinstance(node, ast.Call):
            violations += _count_call_violations(node, mod_aliases, sym_aliases)
    return violations


def check_g1_ast_fitness(garden_dir: pathlib.Path) -> GateCheck:
    """Check G1: AST fitness tests, zero runtime dependencies, and zero dangerous calls."""
    fitness_file = garden_dir / "tests" / "test_fitness_and_mutation.py"
    parsed_toml = parse_pyproject_sections(_read_text(garden_dir / "pyproject.toml"))
    deps = get_toml_section(parsed_toml, "project").get("dependencies")
    opt_deps = get_toml_section(parsed_toml, "project.optional-dependencies")
    zero_deps = isinstance(deps, list) and len(deps) == 0 and len(opt_deps) == 0
    violations = sum(scan_dangerous_ast(py_path) for py_path in _iter_prod_py(garden_dir))
    has_fitness = fitness_file.is_file() and fitness_file.stat().st_size >= 500
    ok = has_fitness and zero_deps and violations == 0
    return GateCheck(
        gate_id="G1",
        name="AST Architecture Fitness",
        sources=("SRC-05", "SRC-23"),
        status="PASS" if ok else "FAIL",
        metric=f"zero_deps={zero_deps}, dangerous_calls={violations}",
        detail="Pure core isolation, dependencies=[], and zero eval/exec/shell!=False"
        if ok
        else "Missing fitness test, non-empty dependencies, or forbidden call found",
    )


def check_g2_self_stack(garden_dir: pathlib.Path, timeout: float) -> GateCheck:
    """Check G2: 100% L2 curation across local stack entries."""
    try:
        registry = build_default_registry()
        repos, manifests = GitWorkspaceScanner(garden_dir, None, registry, timeout=timeout).scan()
        facts = parse_manifests(manifests, registry)
        rationales = MarkdownRationaleRepository(garden_dir).load_all()
        rep = join_stack_report(
            repos_scanned=repos,
            manifests_parsed=len(manifests),
            facts=facts,
            rationales=rationales,
            enrichments={},
            generated_at="audit",
        )
        ok = rep.total_entries > 0 and rep.uncurated_count == 0
        pct = (100.0 * rep.curated_count / rep.total_entries) if rep.total_entries else 0.0
        detail = (
            "All local stack entries have L2 curated cards"
            if ok
            else f"Uncurated: {', '.join(rep.uncurated_ids[:5])}"
        )
        return GateCheck(
            gate_id="G2",
            name="Self-Stack 100% Curation",
            sources=("SRC-10", "SRC-20"),
            status="PASS" if ok else "FAIL",
            metric=f"{rep.curated_count}/{rep.total_entries} ({pct:.0f}%)",
            detail=detail,
        )
    except (OSError, ValueError) as exc:
        return GateCheck("G2", "Self-Stack 100% Curation", ("SRC-10", "SRC-20"), "FAIL", "error", str(exc))


def _count_checkout_hardening(active_yaml: str) -> tuple[int, int]:
    total = 0
    hardened = 0
    lines = active_yaml.splitlines()
    for idx, line in enumerate(lines):
        if "actions/checkout@" not in line.lower():
            continue
        total += 1
        step_lines: list[str] = []
        for nxt in lines[idx + 1 : idx + 8]:
            if re.match(r"^\s*-\s+(?:name|uses|run)\s*:", nxt):
                break
            step_lines.append(nxt.split("#", 1)[0])
        if re.search(r"\bpersist-credentials\s*:\s*false\b", "\n".join(step_lines), re.IGNORECASE):
            hardened += 1
    return total, hardened


def check_g3_workflow_supply_chain(garden_dir: pathlib.Path) -> GateCheck:
    """Check G3: 100% 40-char SHA action pinning, persist-credentials:false, and zizmor/actionlint."""
    wf_dir = garden_dir / ".github" / "workflows"
    wf_files = (
        sorted(list(wf_dir.glob("*.yml")) + list(wf_dir.glob("*.yaml")), key=lambda p: p.name)
        if wf_dir.is_dir()
        else []
    )
    total_uses = 0
    pinned_uses = 0
    checkout_total = 0
    checkout_hardened = 0
    ci_active = _strip_yaml_comments(_read_text(wf_dir / "ci.yml"))
    for wf in wf_files:
        active = _strip_yaml_comments(_read_text(wf))
        for ref in _USES_RE.findall(active):
            total_uses += 1
            if _SHA_PIN_RE.match(ref):
                pinned_uses += 1
        ct, ch = _count_checkout_hardening(active)
        checkout_total += ct
        checkout_hardened += ch
    has_tools = bool(re.search(r"\bzizmor\b", ci_active)) and bool(re.search(r"\bactionlint\b", ci_active))
    ok = total_uses > 0 and pinned_uses == total_uses and checkout_hardened == checkout_total and has_tools
    return GateCheck(
        gate_id="G3",
        name="Workflow Supply-Chain Hardening",
        sources=("SRC-17", "SRC-19", "SRC-27"),
        status="PASS" if ok else "FAIL",
        metric=f"sha={pinned_uses}/{total_uses}, persist_false={checkout_hardened}/{checkout_total}",
        detail="100% 40-char SHA pins (*.yml/*.yaml), persist-credentials:false, zizmor & actionlint active"
        if ok
        else "Unpinned action SHA, missing persist-credentials:false, or missing zizmor/actionlint",
    )


def _count_comment_suppressions(py_paths: Sequence[pathlib.Path]) -> tuple[int, int]:
    noqa = 0
    type_ignore = 0
    for p in py_paths:
        txt = _read_text(p)
        try:
            for tok in tokenize.generate_tokens(io.StringIO(txt).readline):
                if tok.type != tokenize.COMMENT:
                    continue
                if _NOQA_COMMENT_RE.search(tok.string):
                    noqa += 1
                if _TYPE_IGNORE_COMMENT_RE.search(tok.string):
                    type_ignore += 1
        except (tokenize.TokenError, IndentationError):
            noqa += len(_NOQA_COMMENT_RE.findall(txt))
            type_ignore += len(_TYPE_IGNORE_COMMENT_RE.findall(txt))
    return noqa, type_ignore


def _count_tracked_bak_files(garden_dir: pathlib.Path) -> tuple[int, bool]:
    if not (garden_dir / ".git").exists():
        return (0, True)
    rc, out, _ = run_cmd(["git", "ls-files", "-z"], cwd=garden_dir)
    if rc != 0:
        return (1, False)
    count = sum(1 for item in out.split("\x00") if item and (item.lower().endswith(".bak") or ".bak." in item.lower()))
    return (count, True)


def check_g4_ruff_s_and_c901(garden_dir: pathlib.Path) -> GateCheck:
    """Check G4: Bandit (S), McCabe (C901 <= 20), strict mypy, zero type-ignore, and zero tracked .bak."""
    parsed = parse_pyproject_sections(_read_text(garden_dir / "pyproject.toml"))
    ruff_lint = get_toml_section(parsed, "tool.ruff.lint")
    ruff_mccabe = get_toml_section(parsed, "tool.ruff.lint.mccabe")
    mypy_cfg = get_toml_section(parsed, "tool.mypy")

    raw_select = ruff_lint.get("select")
    raw_ignore = ruff_lint.get("ignore")
    select_list = raw_select if isinstance(raw_select, list) else []
    ignore_list = raw_ignore if isinstance(raw_ignore, list) else []
    has_s = "S" in select_list and not ({"S", "S602", "S101"} & set(ignore_list))
    has_c901 = "C901" in select_list and "C901" not in ignore_list
    raw_cc = ruff_mccabe.get("max-complexity")
    max_cc = int(raw_cc) if isinstance(raw_cc, int) and not isinstance(raw_cc, bool) else 999
    mypy_strict = mypy_cfg.get("disallow_untyped_defs") is True and mypy_cfg.get("ignore_errors") is not True

    all_py = _iter_prod_py(garden_dir) + sorted((garden_dir / "tests").rglob("*.py"))
    noqa, type_ignore = _count_comment_suppressions(all_py)
    bak_count, git_ok = _count_tracked_bak_files(garden_dir)
    ok = (
        has_s
        and has_c901
        and max_cc <= 20
        and mypy_strict
        and noqa <= 6
        and type_ignore == 0
        and bak_count == 0
        and git_ok
    )
    return GateCheck(
        gate_id="G4",
        name="Bandit (S) & McCabe (C901) Static Gate",
        sources=("SRC-01", "SRC-03", "SRC-18"),
        status="PASS" if ok else "FAIL",
        metric=f"C901<={max_cc}, noqa={noqa}, type_ignore={type_ignore}, bak={bak_count}",
        detail="Structural TOML S+C901<=20+mypy strict with zero type-ignore/ruff:noqa and zero .bak"
        if ok
        else "Security/complexity/mypy config weakened or suppression/.bak ceiling breached",
    )


def _is_skip_decorator(dec: ast.expr) -> bool:
    if isinstance(dec, ast.Call):
        return _is_skip_decorator(dec.func)
    name = dec.attr if isinstance(dec, ast.Attribute) else (dec.id if isinstance(dec, ast.Name) else "")
    return name in ("skip", "skipIf", "skipUnless")


def _is_trivial_constant_assert(call: ast.Call) -> bool:
    if not isinstance(call.func, ast.Attribute):
        return False
    attr = call.func.attr
    if attr == "assertTrue" and call.args and isinstance(call.args[0], ast.Constant) and bool(call.args[0].value):
        return True
    if attr == "assertFalse" and call.args and isinstance(call.args[0], ast.Constant) and not bool(call.args[0].value):
        return True
    return (
        attr == "assertEqual"
        and len(call.args) >= 2
        and isinstance(call.args[0], ast.Constant)
        and isinstance(call.args[1], ast.Constant)
        and call.args[0].value == call.args[1].value
    )


def _iter_testcase_methods(
    tests_dir: pathlib.Path,
) -> Iterator[tuple[ast.ClassDef, ast.FunctionDef | ast.AsyncFunctionDef, bool]]:
    """Yield `(cls_node, method_node, is_skipped)` for every `test_*` method in `unittest.TestCase` classes."""
    if not tests_dir.is_dir():
        return
    for p in sorted(tests_dir.glob("test_*.py")):
        try:
            tree = ast.parse(_read_text(p), filename=str(p))
        except SyntaxError:
            continue
        for node in tree.body:
            if not isinstance(node, ast.ClassDef):
                continue
            is_testcase = any(
                (isinstance(b, ast.Attribute) and b.attr == "TestCase")
                or (isinstance(b, ast.Name) and b.id == "TestCase")
                for b in node.bases
            )
            if not is_testcase:
                continue
            cls_skipped = any(_is_skip_decorator(d) for d in node.decorator_list)
            for item in node.body:
                if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef)) and item.name.startswith("test_"):
                    item_skipped = cls_skipped or any(_is_skip_decorator(d) for d in item.decorator_list)
                    yield node, item, item_skipped


def _count_real_asserts(item: ast.FunctionDef | ast.AsyncFunctionDef) -> int:
    count = 0
    for sub in ast.walk(item):
        if (
            isinstance(sub, ast.Call)
            and isinstance(sub.func, ast.Attribute)
            and sub.func.attr.startswith("assert")
            and isinstance(sub.func.value, ast.Name)
            and sub.func.value.id == "self"
            and not _is_trivial_constant_assert(sub)
        ):
            count += 1
    return count


def _count_ast_tests_and_asserts(tests_dir: pathlib.Path) -> tuple[int, int, int, int]:
    """Return (active_tests, real_asserts, skipped_tests, mutation_tests) via shared TestCase AST iterator."""
    active_tests = 0
    real_asserts = 0
    skipped_tests = 0
    mutation_tests = 0
    for cls_node, item, is_skipped in _iter_testcase_methods(tests_dir):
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
    test_funcs, assert_calls, skipped_tests, mut_tests = _count_ast_tests_and_asserts(garden_dir / "tests")
    density = round(assert_calls / test_funcs, 1) if test_funcs > 0 else 0.0
    ok = test_funcs >= 75 and assert_calls >= 500 and skipped_tests == 0 and mut_tests >= 4
    return GateCheck(
        gate_id="G5",
        name="Anti-Reward-Hacking & Mutation Check",
        sources=("SRC-13", "SRC-14", "SRC-16"),
        status="PASS" if ok else "FAIL",
        metric=f"tests={test_funcs}, asserts={assert_calls} ({density}/test), mut={mut_tests}, skip={skipped_tests}",
        detail="AST floors (>=75 TestCase tests, >=500 real asserts, 0 @skip, >=4 mutation checks) active"
        if ok
        else "Test/assertion floor breached, @unittest.skip found, or mutation self-check missing",
    )


def _test_method_is_brittle(item: ast.FunctionDef | ast.AsyncFunctionDef) -> bool:
    """Return True if a test couples to private internals or mock call-interaction assertions (Khorikov Ch.5)."""
    for sub in ast.walk(item):
        if isinstance(sub, ast.Attribute) and sub.attr in _MOCK_INTERACTION_ATTRS:
            return True
        if not isinstance(sub, ast.Call):
            continue
        fn = sub.func
        fname = fn.attr if isinstance(fn, ast.Attribute) else (fn.id if isinstance(fn, ast.Name) else "")
        if fname == "patch" and sub.args:
            arg0 = sub.args[0]
            if isinstance(arg0, ast.Constant) and isinstance(arg0.value, str) and "._" in arg0.value:
                return True
        if fname == "object" and len(sub.args) >= 2:
            arg1 = sub.args[1]
            if isinstance(arg1, ast.Constant) and isinstance(arg1.value, str) and arg1.value.startswith("_"):
                return True
    return False


def _measure_test_suite_khorikov_signals(tests_dir: pathlib.Path) -> tuple[int, float]:
    """Return (brittle_tests, avg_test_lines) across tests/test_*.py for Khorikov R_ref and M_maint."""
    brittle_tests = 0
    lengths: list[int] = []
    for _, item, _ in _iter_testcase_methods(tests_dir):
        end_ln = getattr(item, "end_lineno", item.lineno) or item.lineno
        lengths.append(max(1, end_ln - item.lineno + 1))
        if _test_method_is_brittle(item):
            brittle_tests += 1
    avg_lines = (sum(lengths) / len(lengths)) if lengths else 0.0
    return (brittle_tests, avg_lines)


def _measure_fast_gate_feedback(garden_dir: pathlib.Path) -> tuple[bool, int | None]:
    """Return (fast_deep_split_active, fast_gate_timeout_min) from .github/workflows/ci.yml."""
    ci_active = _strip_yaml_comments(_read_text(garden_dir / ".github" / "workflows" / "ci.yml"))
    has_split = "fast-gate:" in ci_active and "deep-gate:" in ci_active
    m_job = re.search(r"(?ms)^  fast-gate:\n(.*?)(?:^  [a-zA-Z0-9_-]+:|\Z)", ci_active)
    if m_job:
        m_to = re.search(r"timeout-minutes:\s*(\d+)", m_job.group(1))
        if m_to:
            return (has_split, int(m_to.group(1)))
    m_any = re.search(r"timeout-minutes:\s*(\d+)", ci_active)
    return (has_split, int(m_any.group(1)) if m_any else None)


def _read_coverage_pct(coverage_json: pathlib.Path | None) -> tuple[float | None, str | None]:
    """Return `(measured_pct, error_code_or_none)` from optional coverage.py JSON."""
    if coverage_json is None:
        return (None, None)
    if not coverage_json.is_file():
        return (None, "missing_coverage_json")
    try:
        data = json.loads(coverage_json.read_text(encoding="utf-8"))
        raw_pct = data.get("totals", {}).get("percent_covered") if isinstance(data, dict) else None
        if not isinstance(raw_pct, (int, float)) or isinstance(raw_pct, bool) or not math.isfinite(float(raw_pct)):
            return (None, "invalid_coverage_json")
        return (round(float(raw_pct), 1), None)
    except (OSError, json.JSONDecodeError, AttributeError):
        return (None, "corrupt_coverage_json")


def evaluate_khorikov_test_value(
    garden_dir: pathlib.Path,
    coverage_json: pathlib.Path | None,
    remote: RemoteTelemetry,
) -> TestValueScorecard:
    """Collect deterministic AST/CI inputs and compute Khorikov Ch.4 §4.4.1 multiplicative TestValueScorecard."""
    active_tests, real_asserts, skipped_tests, mut_tests = _count_ast_tests_and_asserts(garden_dir / "tests")
    brittle_tests, avg_test_lines = _measure_test_suite_khorikov_signals(garden_dir / "tests")
    all_py = _iter_prod_py(garden_dir) + sorted((garden_dir / "tests").rglob("*.py"))
    noqa_count, type_ignore_count = _count_comment_suppressions(all_py)
    parsed_toml = parse_pyproject_sections(_read_text(garden_dir / "pyproject.toml"))
    deps = get_toml_section(parsed_toml, "project").get("dependencies")
    zero_deps = isinstance(deps, list) and len(deps) == 0
    ci_active = _strip_yaml_comments(_read_text(garden_dir / ".github" / "workflows" / "ci.yml"))
    cov_floor_active = "coverage run --source=garden,metrics,stack" in ci_active and "--fail-under=80" in ci_active
    measured_cov, cov_err = _read_coverage_pct(coverage_json)
    if cov_err in ("invalid_coverage_json", "corrupt_coverage_json"):
        measured_cov = 0.0
    fast_split, fast_timeout = _measure_fast_gate_feedback(garden_dir)
    return compute_khorikov_test_value(
        active_tests=active_tests,
        real_asserts=real_asserts,
        skipped_tests=skipped_tests,
        mutation_tests=mut_tests,
        brittle_tests=brittle_tests,
        avg_test_lines=avg_test_lines,
        coverage_pct=measured_cov,
        coverage_floor_active=cov_floor_active,
        fast_deep_split_active=fast_split,
        fast_gate_timeout_min=fast_timeout,
        flaky_reruns=remote.flaky_reruns if remote.status == "live" else 0,
        noqa_count=noqa_count,
        type_ignore_count=type_ignore_count,
        zero_deps=zero_deps,
    )


def check_g6_coverage_floor(garden_dir: pathlib.Path, coverage_json: pathlib.Path | None) -> GateCheck:
    """Check G6: CI >=80% core coverage floor and optional measured coverage JSON."""
    ci_active = _strip_yaml_comments(_read_text(garden_dir / ".github" / "workflows" / "ci.yml"))
    has_floor = "coverage run --source=garden,metrics,stack" in ci_active and "--fail-under=80" in ci_active
    measured_pct, cov_err = _read_coverage_pct(coverage_json)
    if cov_err is not None:
        return GateCheck(
            "G6", "Core Coverage Floor", ("SRC-06", "SRC-14"), "FAIL", cov_err, f"coverage error: {cov_err}"
        )
    ok = has_floor and (measured_pct is None or (80.0 <= measured_pct <= 100.0))
    metric = f"measured={measured_pct}% (floor>=80%)" if measured_pct is not None else "ci_floor>=80%"
    return GateCheck(
        gate_id="G6",
        name="Core Coverage Floor",
        sources=("SRC-06", "SRC-14"),
        status="PASS" if ok else "FAIL",
        metric=metric,
        detail="coverage.py >=80% gate enforced in CI fast-gate"
        if ok
        else "Coverage floor missing or measured coverage below 80%",
    )


def _check_g7_package_smoke(ci_active: str, proj_license: object) -> GateCheck:
    ok = (
        "package-smoke:" in ci_active
        and "python3 -m build" in ci_active
        and "--no-deps" in ci_active
        and isinstance(proj_license, str)
        and bool(proj_license.strip())
    )
    return GateCheck(
        "G7",
        "PEP 517 Wheel & --no-deps Smoke",
        ("SRC-07", "SRC-21", "SRC-25"),
        "PASS" if ok else "FAIL",
        "wheel+venv_smoke=ok" if ok else "incomplete",
        "Build-once PEP 517 wheel + isolated --no-deps CLI smoke + PEP 639 SPDX license",
    )


def _check_g8_pages_smoke(pages_active: str) -> GateCheck:
    ok = (
        "smoke-test:" in pages_active
        and "permissions: {}" in pages_active
        and "http_code" in pages_active
        and "/Users/" in pages_active
    )
    return GateCheck(
        "G8",
        "Post-Deploy Live Pages Smoke",
        ("SRC-08", "SRC-21", "SRC-25"),
        "PASS" if ok else "FAIL",
        "http_200_smoke=wired" if ok else "missing",
        "Zero-permission post-deploy HTTP 200, SVG badge & zero-/Users/ check in pages.yml",
    )


def _check_g9_continuous_security(sec_active: str, sec_policy: str) -> GateCheck:
    ok = (
        "schedule:" in sec_active
        and "ossf/scorecard-action@" in sec_active
        and "github/codeql-action/analyze@" in sec_active
        and "advisories/new" in sec_policy
    )
    return GateCheck(
        "G9",
        "Continuous Security (Scorecard + CodeQL)",
        ("SRC-17", "SRC-19", "SRC-26"),
        "PASS" if ok else "FAIL",
        "scorecard+codeql+policy" if ok else "missing",
        "Weekly + push/PR CodeQL, OpenSSF Scorecard & SECURITY.md advisory policy",
    )


def _check_g10_watch_cron_dependabot(ci_active: str, dep_active: str, ga_active: str) -> GateCheck:
    ok = (
        (".github/**" in ci_active or ".github/workflows/**" in ci_active)
        and "concurrency:" in ci_active
        and 'package-ecosystem: "github-actions"' in dep_active
        and "schedule:" in ga_active
        and "gate-audit --self-test" in ga_active
        and "--fail-on-escape" in ga_active
    )
    return GateCheck(
        "G10",
        "Workflow Watch, Daily Audit & Dependabot",
        ("SRC-26", "SRC-27"),
        "PASS" if ok else "FAIL",
        "paths+cron+dependabot" if ok else "missing",
        "ci.yml watches .github/**, daily gate-audit.yml cron (--self-test+--fail-on-escape) & Dependabot",
    )


def _check_g11_ownership_and_ssot(codeowners: str, pr_tpl: str, gate_ref: str) -> GateCheck:
    ok = "* @" in codeowners and "## 1." in pr_tpl and "SRC-01" in gate_ref
    return GateCheck(
        "G11",
        "Ownership, PR Template & Reference SSOT",
        ("SRC-17", "SRC-24"),
        "PASS" if ok else "FAIL",
        "codeowners+pr_tpl+ref" if ok else "missing",
        "Non-empty CODEOWNERS, Why/How/Verify/Limit PR template, and ref/CI_CD_GATE_REFERENCE.md present",
    )


def _check_g12_slsa_provenance(ci_active: str) -> GateCheck:
    ok = (
        "slsa-attest:" in ci_active
        and "actions/attest-build-provenance@" in ci_active
        and "attestations: write" in ci_active
        and "github.event_name == 'push' && github.ref == 'refs/heads/main'" in ci_active
    )
    return GateCheck(
        "G12",
        "SLSA Level 2 Build Provenance",
        ("SRC-20", "SRC-27"),
        "PASS" if ok else "FAIL",
        "main_only_attestation" if ok else "missing",
        "Cryptographic OIDC SLSA provenance restricted strictly to post-gate main pushes",
    )


def check_g7_to_g12(garden_dir: pathlib.Path) -> tuple[GateCheck, ...]:
    """Run packaging, Pages smoke, continuous security, cron, ownership, and SLSA gates (G7-G12)."""
    wf_dir = garden_dir / ".github" / "workflows"
    ci_active = _strip_yaml_comments(_read_text(wf_dir / "ci.yml"))
    pages_active = _strip_yaml_comments(_read_text(wf_dir / "pages.yml"))
    sec_active = _strip_yaml_comments(_read_text(wf_dir / "security.yml"))
    ga_active = _strip_yaml_comments(_read_text(wf_dir / "gate-audit.yml"))
    dep_active = _strip_yaml_comments(_read_text(garden_dir / ".github" / "dependabot.yml"))
    parsed_toml = parse_pyproject_sections(_read_text(garden_dir / "pyproject.toml"))
    proj_license = get_toml_section(parsed_toml, "project").get("license")
    sec_policy = _read_text(garden_dir / ".github" / "SECURITY.md")
    codeowners = _read_text(garden_dir / ".github" / "CODEOWNERS")
    pr_tpl = _read_text(garden_dir / ".github" / "PULL_REQUEST_TEMPLATE.md")
    gate_ref = _read_text(garden_dir / "ref" / "CI_CD_GATE_REFERENCE.md")
    return (
        _check_g7_package_smoke(ci_active, proj_license),
        _check_g8_pages_smoke(pages_active),
        _check_g9_continuous_security(sec_active, sec_policy),
        _check_g10_watch_cron_dependabot(ci_active, dep_active, ga_active),
        _check_g11_ownership_and_ssot(codeowners, pr_tpl, gate_ref),
        _check_g12_slsa_provenance(ci_active),
    )
