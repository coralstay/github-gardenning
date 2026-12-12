# ---
# title: garden-gate-audit
# description: CI/CD 게이트(G1-G12) 정량 측정 및 누출·돌파(E1-E8) 오케스트레이션 어댑터 (git·gh·로컬 보안도구·Pages 프로브)
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] ref/CI_CD_GATE_REFERENCE.md에 기록한 G1-G12 방어 태세와 E1-E8 누출 신호를
#   단일 CLI 명령(`garden gate-audit`)으로 매번 정량 측정하고 외부 보안 도구 결과를 통합해야 한다.
# [동작] 입력: 저장소 경로·스냅샷·옵션(--online, --with-tools, --days, --coverage-json) → 처리:
#   ① G1-G12 로컬 태세 검사(AST·TOML 구조 파싱·YAML 주석 제거·대소문자 무관 .bak/억제 탐지)
#   ② git log 기반 E1-E4 누출 계측 ③ 선택적 gh API·Pages HTTPS fail-closed 프로브(E5-E8) ·
#   로컬 린터/보안 도구 실행 → 출력: 불변 GateAuditReport.
# [확인] tests/test_gate_audit.py 단위/통합 테스트, 25+ 카나리아 --self-test, CI fast-gate 및 `--online --with-tools` 실측으로 확인.
# [한계] 기본 오프라인 모드는 원격 GitHub 실행 이력(MTTR·Flaky·CodeQL)을 건너뛰며 `--online` 시에만 `gh` API를 호출한다.
"""Imperative-shell orchestrator for measurable CI/CD gate posture (G1-G12) and escape telemetry (E1-E8)."""

from __future__ import annotations

import ast
import datetime
import http.client
import io
import json
import math
import os
import pathlib
import re
import shutil
import ssl
import subprocess
import sys
import tokenize
import urllib.parse
from collections.abc import Sequence

from garden.diff import load_snapshot_from_json
from garden.gate_audit_core import (
    GATE_AUDIT_SCHEMA_VERSION,
    CommitEvent,
    GateAuditReport,
    GateCheck,
    RemoteTelemetry,
    TestValueScorecard,
    ToolProbeResult,
    WorkflowRunRecord,
    compute_escape_metrics,
    compute_khorikov_test_value,
    compute_remote_run_metrics,
    evaluate_gate_verdict,
)
from stack.adapters import GitWorkspaceScanner, MarkdownRationaleRepository
from stack.core import join_stack_report, parse_manifests
from stack.parsers import build_default_registry

_USES_RE = re.compile(r"""(?:^|\{|,)\s*-?\s*["']?uses["']?\s*:\s*["']?([^\s#,"'}]+)["']?""", re.M)
_SHA_PIN_RE = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)*@[0-9a-f]{40}$")
_GH_SLUG_RE = re.compile(r"github\.com[:/]([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+?)(?:\.git)?$")
_USERS_PATH_RE = re.compile(r"/Users/[A-Za-z0-9._-]+", re.IGNORECASE)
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
_MONITORED_WORKFLOWS = frozenset({"CI", "Pages", "Security", "Gate Audit"})
_DEFAULT_PAGES_URL = "https://coralstay.github.io/github-gardenning/"


def _run_cmd(cmd: Sequence[str], cwd: pathlib.Path, timeout: float = 30.0) -> tuple[int, str, str]:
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


def _read_text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore") if path.is_file() else ""


def _strip_yaml_comments(text: str) -> str:
    """Strip full-line YAML comments while preserving active keys and inline values."""
    out: list[str] = []
    for line in text.splitlines():
        if line.lstrip().startswith("#"):
            out.append("")
        else:
            out.append(line)
    return "\n".join(out)


def _parse_pyproject_sections(text: str) -> dict[str, dict[str, object]]:
    """Parse pyproject.toml structurally using tomllib (3.11+) or a strict comment-stripping fallback (3.9-3.10)."""
    if sys.version_info >= (3, 11):
        import tomllib

        try:
            loaded = tomllib.loads(text)
            return loaded if isinstance(loaded, dict) else {}
        except ValueError:
            return {}

    # Minimal Python 3.9/3.10 fallback for [project], [tool.ruff.lint], [tool.ruff.lint.mccabe], [tool.mypy]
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
        if val.startswith("[") and val.endswith("]"):
            items = re.findall(r'"([^"]+)"|\'([^\']+)\'', val)
            result[section][key] = [a or b for a, b in items]
        elif val.startswith("{") and val.endswith("}"):
            result[section][key] = {"_inline_table": val}
        elif val in ("true", "false"):
            result[section][key] = val == "true"
        elif val.isdigit():
            result[section][key] = int(val)
        elif (val.startswith('"') and val.endswith('"')) or (val.startswith("'") and val.endswith("'")):
            result[section][key] = val[1:-1]
        else:
            result[section][key] = val
    return result


def _get_toml_section(parsed: dict[str, dict[str, object]], dotted: str) -> dict[str, object]:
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


def _scan_dangerous_ast(py_path: pathlib.Path) -> int:
    """Count forbidden dynamic calls, unsafe subprocess shell/kwargs, and aliased os.system/pickle calls."""
    try:
        tree = ast.parse(_read_text(py_path), filename=str(py_path))
    except SyntaxError:
        return 1

    mod_aliases: dict[str, str] = {}
    sym_aliases: dict[str, tuple[str, str]] = {}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                mod_aliases[alias.asname or alias.name.split(".")[0]] = alias.name
        elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            for alias in node.names:
                sym_aliases[alias.asname or alias.name] = (node.module, alias.name)

    violations = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Name) and node.id in _FORBIDDEN_BUILTINS and isinstance(node.ctx, ast.Load):
            violations += 1
        if not isinstance(node, ast.Call):
            continue
        if isinstance(node.func, ast.Name):
            target = sym_aliases.get(node.func.id)
            if target in _FORBIDDEN_ATTR_CALLS:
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


def _check_g1_ast_fitness(garden_dir: pathlib.Path) -> GateCheck:
    fitness_file = garden_dir / "tests" / "test_fitness_and_mutation.py"
    parsed_toml = _parse_pyproject_sections(_read_text(garden_dir / "pyproject.toml"))
    proj = _get_toml_section(parsed_toml, "project")
    deps = proj.get("dependencies")
    opt_deps = _get_toml_section(parsed_toml, "project.optional-dependencies")
    zero_deps = isinstance(deps, list) and len(deps) == 0 and len(opt_deps) == 0
    violations = sum(_scan_dangerous_ast(py_path) for py_path in _iter_prod_py(garden_dir))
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


def _check_g2_self_stack(garden_dir: pathlib.Path, timeout: float) -> GateCheck:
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
        detail = "All local stack entries have L2 curated cards" if ok else f"Uncurated: {', '.join(rep.uncurated_ids[:5])}"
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


def _check_g3_workflow_supply_chain(garden_dir: pathlib.Path) -> GateCheck:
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
        lines = active.splitlines()
        for idx, line in enumerate(lines):
            if "actions/checkout@" in line.lower():
                checkout_total += 1
                step_lines: list[str] = []
                for nxt in lines[idx + 1 : idx + 8]:
                    if re.match(r"^\s*-\s+(?:name|uses|run)\s*:", nxt):
                        break
                    step_lines.append(nxt.split("#", 1)[0])
                if re.search(r"\bpersist-credentials\s*:\s*false\b", "\n".join(step_lines), re.IGNORECASE):
                    checkout_hardened += 1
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
    is_git = (garden_dir / ".git").exists()
    if is_git:
        rc, out, _ = _run_cmd(["git", "ls-files", "-z"], cwd=garden_dir)
        if rc != 0:
            return (1, False)
        count = sum(1 for item in out.split("\x00") if item and (item.lower().endswith(".bak") or ".bak." in item.lower()))
        return (count, True)
    return (0, True)


def _check_g4_ruff_s_and_c901(garden_dir: pathlib.Path) -> GateCheck:
    parsed = _parse_pyproject_sections(_read_text(garden_dir / "pyproject.toml"))
    ruff_lint = _get_toml_section(parsed, "tool.ruff.lint")
    ruff_mccabe = _get_toml_section(parsed, "tool.ruff.lint.mccabe")
    mypy_cfg = _get_toml_section(parsed, "tool.mypy")

    select = ruff_lint.get("select")
    ignore = ruff_lint.get("ignore")
    select_list = select if isinstance(select, list) else []
    ignore_list = ignore if isinstance(ignore, list) else []
    has_s = "S" in select_list and "S" not in ignore_list and "S602" not in ignore_list and "S101" not in ignore_list
    has_c901 = "C901" in select_list and "C901" not in ignore_list
    raw_cc = ruff_mccabe.get("max-complexity")
    max_cc = int(raw_cc) if isinstance(raw_cc, int) and not isinstance(raw_cc, bool) else 999
    mypy_strict = mypy_cfg.get("disallow_untyped_defs") is True and mypy_cfg.get("ignore_errors") is not True

    all_py = _iter_prod_py(garden_dir) + sorted((garden_dir / "tests").rglob("*.py"))
    noqa, type_ignore = _count_comment_suppressions(all_py)
    bak_count, git_ok = _count_tracked_bak_files(garden_dir)
    ok = has_s and has_c901 and max_cc <= 20 and mypy_strict and noqa <= 6 and type_ignore == 0 and bak_count == 0 and git_ok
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
    name = ""
    if isinstance(dec, ast.Attribute):
        name = dec.attr
    elif isinstance(dec, ast.Name):
        name = dec.id
    elif isinstance(dec, ast.Call):
        return _is_skip_decorator(dec.func)
    return name in ("skip", "skipIf", "skipUnless")


def _is_trivial_constant_assert(call: ast.Call) -> bool:
    if not isinstance(call.func, ast.Attribute):
        return False
    if call.func.attr == "assertTrue" and call.args and isinstance(call.args[0], ast.Constant) and bool(call.args[0].value):
        return True
    if call.func.attr == "assertFalse" and call.args and isinstance(call.args[0], ast.Constant) and not bool(call.args[0].value):
        return True
    if (
        call.func.attr == "assertEqual"
        and len(call.args) >= 2
        and isinstance(call.args[0], ast.Constant)
        and isinstance(call.args[1], ast.Constant)
        and call.args[0].value == call.args[1].value
    ):
        return True
    return False


def _count_ast_tests_and_asserts(tests_dir: pathlib.Path) -> tuple[int, int, int, int]:
    """Return (active_tests, real_asserts, skipped_tests, mutation_tests) via Python AST."""
    active_tests = 0
    real_asserts = 0
    skipped_tests = 0
    mutation_tests = 0
    if not tests_dir.is_dir():
        return (0, 0, 0, 0)
    for p in sorted(tests_dir.glob("test_*.py")):
        try:
            tree = ast.parse(_read_text(p), filename=str(p))
        except SyntaxError:
            continue
        for node in tree.body:
            if not isinstance(node, ast.ClassDef):
                continue
            is_testcase = any(
                (isinstance(b, ast.Attribute) and b.attr == "TestCase") or (isinstance(b, ast.Name) and b.id == "TestCase")
                for b in node.bases
            )
            if not is_testcase:
                continue
            is_mut_cls = node.name == "CoreInvariantMutationSelfCheckTests"
            cls_skipped = any(_is_skip_decorator(d) for d in node.decorator_list)
            for item in node.body:
                if not isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef)) or not item.name.startswith("test_"):
                    continue
                if cls_skipped or any(_is_skip_decorator(d) for d in item.decorator_list):
                    skipped_tests += 1
                    continue
                active_tests += 1
                if is_mut_cls:
                    mutation_tests += 1
                for sub in ast.walk(item):
                    if isinstance(sub, ast.Call) and isinstance(sub.func, ast.Attribute):
                        if sub.func.attr.startswith("assert") and isinstance(sub.func.value, ast.Name) and sub.func.value.id == "self":
                            if not _is_trivial_constant_assert(sub):
                                real_asserts += 1
    return (active_tests, real_asserts, skipped_tests, mutation_tests)


def _check_g5_guardrail_and_mutation(garden_dir: pathlib.Path) -> GateCheck:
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


def _test_method_is_brittle(item: ast.FunctionDef | ast.AsyncFunctionDef) -> bool:
    """Return True if a test couples to private internals or mock call-interaction assertions (Khorikov Ch.5)."""
    for sub in ast.walk(item):
        if isinstance(sub, ast.Attribute) and sub.attr in _MOCK_INTERACTION_ATTRS:
            return True
        if isinstance(sub, ast.Call):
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
    if not tests_dir.is_dir():
        return (0, 0.0)
    for p in sorted(tests_dir.glob("test_*.py")):
        try:
            tree = ast.parse(_read_text(p), filename=str(p))
        except SyntaxError:
            continue
        for node in tree.body:
            if not isinstance(node, ast.ClassDef):
                continue
            is_testcase = any(
                (isinstance(b, ast.Attribute) and b.attr == "TestCase") or (isinstance(b, ast.Name) and b.id == "TestCase")
                for b in node.bases
            )
            if not is_testcase:
                continue
            for item in node.body:
                if not isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef)) or not item.name.startswith("test_"):
                    continue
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


def _evaluate_khorikov_test_value(
    garden_dir: pathlib.Path,
    coverage_json: pathlib.Path | None,
    remote: RemoteTelemetry,
) -> TestValueScorecard:
    """Collect deterministic AST/CI inputs and compute Khorikov Ch.4 §4.4.1 multiplicative TestValueScorecard."""
    active_tests, real_asserts, skipped_tests, mut_tests = _count_ast_tests_and_asserts(garden_dir / "tests")
    brittle_tests, avg_test_lines = _measure_test_suite_khorikov_signals(garden_dir / "tests")
    all_py = _iter_prod_py(garden_dir) + sorted((garden_dir / "tests").rglob("*.py"))
    noqa_count, type_ignore_count = _count_comment_suppressions(all_py)
    parsed_toml = _parse_pyproject_sections(_read_text(garden_dir / "pyproject.toml"))
    deps = _get_toml_section(parsed_toml, "project").get("dependencies")
    zero_deps = isinstance(deps, list) and len(deps) == 0
    ci_active = _strip_yaml_comments(_read_text(garden_dir / ".github" / "workflows" / "ci.yml"))
    cov_floor_active = "coverage run --source=garden,metrics,stack" in ci_active and "--fail-under=80" in ci_active
    measured_cov: float | None = None
    if coverage_json is not None and coverage_json.is_file():
        try:
            cov_data = json.loads(coverage_json.read_text(encoding="utf-8"))
            raw_pct = cov_data.get("totals", {}).get("percent_covered") if isinstance(cov_data, dict) else None
            if isinstance(raw_pct, (int, float)) and not isinstance(raw_pct, bool) and math.isfinite(float(raw_pct)):
                measured_cov = round(float(raw_pct), 1)
        except (OSError, json.JSONDecodeError, AttributeError):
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


def _check_g6_coverage_floor(garden_dir: pathlib.Path, coverage_json: pathlib.Path | None) -> GateCheck:
    ci_active = _strip_yaml_comments(_read_text(garden_dir / ".github" / "workflows" / "ci.yml"))
    has_floor = "coverage run --source=garden,metrics,stack" in ci_active and "--fail-under=80" in ci_active
    measured_pct: float | None = None
    if coverage_json is not None:
        if not coverage_json.is_file():
            return GateCheck("G6", "Core Coverage Floor", ("SRC-06", "SRC-14"), "FAIL", "missing_coverage_json", f"missing {coverage_json}")
        try:
            data = json.loads(coverage_json.read_text(encoding="utf-8"))
            raw_pct = data.get("totals", {}).get("percent_covered") if isinstance(data, dict) else None
            if not isinstance(raw_pct, (int, float)) or isinstance(raw_pct, bool) or not math.isfinite(float(raw_pct)):
                return GateCheck("G6", "Core Coverage Floor", ("SRC-06", "SRC-14"), "FAIL", "invalid_coverage_json", "non-finite or missing percent_covered")
            measured_pct = round(float(raw_pct), 1)
        except (OSError, json.JSONDecodeError, AttributeError):
            return GateCheck("G6", "Core Coverage Floor", ("SRC-06", "SRC-14"), "FAIL", "corrupt_coverage_json", "unparseable coverage.json")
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


def _check_g7_to_g12(garden_dir: pathlib.Path) -> tuple[GateCheck, ...]:
    wf_dir = garden_dir / ".github" / "workflows"
    ci_active = _strip_yaml_comments(_read_text(wf_dir / "ci.yml"))
    pages_active = _strip_yaml_comments(_read_text(wf_dir / "pages.yml"))
    sec_active = _strip_yaml_comments(_read_text(wf_dir / "security.yml"))
    ga_active = _strip_yaml_comments(_read_text(wf_dir / "gate-audit.yml"))
    dep_active = _strip_yaml_comments(_read_text(garden_dir / ".github" / "dependabot.yml"))
    parsed_toml = _parse_pyproject_sections(_read_text(garden_dir / "pyproject.toml"))
    proj_license = _get_toml_section(parsed_toml, "project").get("license")
    sec_policy = _read_text(garden_dir / ".github" / "SECURITY.md")
    codeowners = _read_text(garden_dir / ".github" / "CODEOWNERS")
    pr_tpl = _read_text(garden_dir / ".github" / "PULL_REQUEST_TEMPLATE.md")
    gate_ref = _read_text(garden_dir / "ref" / "CI_CD_GATE_REFERENCE.md")

    g7_ok = (
        "package-smoke:" in ci_active
        and "python3 -m build" in ci_active
        and "--no-deps" in ci_active
        and isinstance(proj_license, str)
        and bool(proj_license.strip())
    )
    g8_ok = (
        "smoke-test:" in pages_active
        and "permissions: {}" in pages_active
        and "http_code" in pages_active
        and "/Users/" in pages_active
    )
    g9_ok = (
        "schedule:" in sec_active
        and "ossf/scorecard-action@" in sec_active
        and "github/codeql-action/analyze@" in sec_active
        and "advisories/new" in sec_policy
    )
    g10_ok = (
        (".github/**" in ci_active or ".github/workflows/**" in ci_active)
        and "concurrency:" in ci_active
        and 'package-ecosystem: "github-actions"' in dep_active
        and "schedule:" in ga_active
        and "gate-audit --self-test" in ga_active
        and "--fail-on-escape" in ga_active
    )
    g11_ok = (
        "* @" in codeowners
        and "## 1." in pr_tpl
        and "SRC-01" in gate_ref
    )
    g12_ok = (
        "slsa-attest:" in ci_active
        and "actions/attest-build-provenance@" in ci_active
        and "attestations: write" in ci_active
        and "github.event_name == 'push' && github.ref == 'refs/heads/main'" in ci_active
    )
    return (
        GateCheck(
            "G7",
            "PEP 517 Wheel & --no-deps Smoke",
            ("SRC-07", "SRC-21", "SRC-25"),
            "PASS" if g7_ok else "FAIL",
            "wheel+venv_smoke=ok" if g7_ok else "incomplete",
            "Build-once PEP 517 wheel + isolated --no-deps CLI smoke + PEP 639 SPDX license",
        ),
        GateCheck(
            "G8",
            "Post-Deploy Live Pages Smoke",
            ("SRC-08", "SRC-21", "SRC-25"),
            "PASS" if g8_ok else "FAIL",
            "http_200_smoke=wired" if g8_ok else "missing",
            "Zero-permission post-deploy HTTP 200, SVG badge & zero-/Users/ check in pages.yml",
        ),
        GateCheck(
            "G9",
            "Continuous Security (Scorecard + CodeQL)",
            ("SRC-17", "SRC-19", "SRC-26"),
            "PASS" if g9_ok else "FAIL",
            "scorecard+codeql+policy" if g9_ok else "missing",
            "Weekly + push/PR CodeQL, OpenSSF Scorecard & SECURITY.md advisory policy",
        ),
        GateCheck(
            "G10",
            "Workflow Watch, Daily Audit & Dependabot",
            ("SRC-26", "SRC-27"),
            "PASS" if g10_ok else "FAIL",
            "paths+cron+dependabot" if g10_ok else "missing",
            "ci.yml watches .github/**, daily gate-audit.yml cron (--self-test+--fail-on-escape) & Dependabot",
        ),
        GateCheck(
            "G11",
            "Ownership, PR Template & Reference SSOT",
            ("SRC-17", "SRC-24"),
            "PASS" if g11_ok else "FAIL",
            "codeowners+pr_tpl+ref" if g11_ok else "missing",
            "Non-empty CODEOWNERS, Why/How/Verify/Limit PR template, and ref/CI_CD_GATE_REFERENCE.md present",
        ),
        GateCheck(
            "G12",
            "SLSA Level 2 Build Provenance",
            ("SRC-20", "SRC-27"),
            "PASS" if g12_ok else "FAIL",
            "main_only_attestation" if g12_ok else "missing",
            "Cryptographic OIDC SLSA provenance restricted strictly to post-gate main pushes",
        ),
    )


def _collect_git_commits(
    garden_dir: pathlib.Path,
    *,
    window_days: int,
    as_of: datetime.datetime | None,
    timeout: float,
) -> tuple[list[CommitEvent], str]:
    git_prefix: list[str] = ["git", "-c", "core.quotePath=false"]
    rc_sig_cfg, out_sig_cfg, _ = _run_cmd(
        ["git", "config", "--get", "gpg.ssh.allowedSignersFile"],
        cwd=garden_dir,
        timeout=timeout,
    )
    if rc_sig_cfg != 0 or not out_sig_cfg.strip():
        git_prefix.extend(["-c", f"gpg.ssh.allowedSignersFile={os.devnull}"])

    cmd = [*git_prefix, "log", "-m", "--date=iso-strict", "--format=COMMIT%x1f%H%x1f%cI%x1f%G?%x1f%s", "--name-only"]
    if as_of is not None:
        cutoff = as_of - datetime.timedelta(days=window_days)
        cmd.extend(["--since", cutoff.isoformat(), "--until", as_of.isoformat()])
        anchor_str = as_of.strftime("%Y-%m-%d %H:%M %z")
    else:
        rc_head, out_head, _ = _run_cmd(["git", "log", "-1", "--format=%cI"], cwd=garden_dir, timeout=timeout)
        head_iso = out_head.strip() if rc_head == 0 else ""
        if head_iso:
            dt_head = datetime.datetime.fromisoformat(head_iso.replace("Z", "+00:00"))
            cutoff = dt_head - datetime.timedelta(days=window_days)
            cmd.extend(["--since", cutoff.isoformat(), "--until", dt_head.isoformat()])
            anchor_str = dt_head.strftime("%Y-%m-%d %H:%M %z")
        else:
            anchor_str = "unknown"

    rc, out, _ = _run_cmd(cmd, cwd=garden_dir, timeout=timeout)
    if rc != 0:
        if (garden_dir / ".git").exists():
            return ([CommitEvent("0000000", "", "git-log-failed", "E", ())], anchor_str)
        return ([], anchor_str)

    events: list[CommitEvent] = []
    seen_shas: dict[str, int] = {}
    cur_header: tuple[str, str, str, str] | None = None
    cur_files: list[str] = []

    def _flush() -> None:
        if cur_header is None:
            return
        sha = cur_header[0]
        if sha in seen_shas:
            prev = events[seen_shas[sha]]
            merged_files = tuple(dict.fromkeys((*prev.changed_files, *cur_files)))
            events[seen_shas[sha]] = CommitEvent(prev.sha, prev.timestamp_iso, prev.subject, prev.sig_status, merged_files)
        else:
            seen_shas[sha] = len(events)
            events.append(CommitEvent(*cur_header, tuple(dict.fromkeys(cur_files))))

    for raw in out.splitlines():
        if raw.startswith("COMMIT\x1f"):
            _flush()
            parts = raw.split("\x1f", 4)
            if len(parts) == 5:
                cur_header = (parts[1], parts[2], parts[4], parts[3])
                cur_files = []
            else:
                cur_header = None
                cur_files = []
        elif raw.strip() and cur_header is not None:
            cur_files.append(raw.strip())

    _flush()
    return (events, anchor_str)


def _read_baseline_pillars(snapshot_path: pathlib.Path | None) -> tuple[float | None, float | None, tuple[str, ...], str]:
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


def _detect_github_slug(garden_dir: pathlib.Path, timeout: float) -> str | None:
    rc, out, _ = _run_cmd(["git", "remote", "get-url", "origin"], cwd=garden_dir, timeout=timeout)
    if rc != 0:
        return None
    m = _GH_SLUG_RE.search(out.strip())
    return m.group(1) if m else None


def _probe_https_pages(url: str, timeout: float) -> tuple[int | None, bool | None]:
    parsed = urllib.parse.urlsplit(url)
    if parsed.scheme != "https" or not parsed.hostname:
        return (None, None)
    path = parsed.path or "/"
    conn: http.client.HTTPSConnection | None = None
    try:
        conn = http.client.HTTPSConnection(
            parsed.hostname,
            port=parsed.port or 443,
            timeout=timeout,
            context=ssl.create_default_context(),
        )
        conn.request("GET", path, headers={"User-Agent": "coralstay-garden-gate-audit/0.1", "Cache-Control": "no-cache"})
        resp = conn.getresponse()
        body = resp.read().decode("utf-8", errors="ignore")
        return (resp.status, bool(_USERS_PATH_RE.search(body)))
    except (OSError, http.client.HTTPException, ssl.SSLError):
        return (None, None)
    finally:
        if conn is not None:
            conn.close()


def _parse_code_scanning_alerts(raw_json: str) -> tuple[int | None, int | None, int | None]:
    try:
        parsed = json.loads(raw_json)
    except json.JSONDecodeError:
        return (None, None, None)
    flat: list[object] = []
    if isinstance(parsed, list):
        for item in parsed:
            if isinstance(item, list):
                flat.extend(item)
            else:
                flat.append(item)
    else:
        return (None, None, None)

    codeql_open = 0
    codeql_high = 0
    scorecard_open = 0
    for a in flat:
        if not isinstance(a, dict):
            continue
        tool_name = str((a.get("tool") or {}).get("name", ""))
        rule = a.get("rule") or {}
        sev = str(rule.get("security_severity_level") or rule.get("severity") or "").lower()
        if tool_name == "CodeQL":
            codeql_open += 1
            if sev in ("critical", "high"):
                codeql_high += 1
        elif tool_name == "Scorecard":
            scorecard_open += 1
    return (codeql_open, codeql_high, scorecard_open)


def _collect_remote_telemetry(garden_dir: pathlib.Path, *, pages_url: str, timeout: float) -> RemoteTelemetry:
    if shutil.which("gh") is None:
        return RemoteTelemetry("unavailable", 0, 0, None, 0, None, None, None, None, 0, None, None, "gh CLI not found")

    slug = _detect_github_slug(garden_dir, timeout) or "coralstay/github-gardenning"
    rc_r, out_r, err_r = _run_cmd(
        [
            "gh",
            "run",
            "list",
            "--repo",
            slug,
            "--limit",
            "30",
            "--json",
            "databaseId,workflowName,conclusion,status,createdAt,updatedAt,headSha,attempt",
        ],
        cwd=garden_dir,
        timeout=timeout,
    )
    if rc_r != 0:
        return RemoteTelemetry(
            "unavailable", 0, 0, None, 0, None, None, None, None, 0, None, None, err_r.strip()[:160] or "gh run list failed"
        )

    runs: list[WorkflowRunRecord] = []
    try:
        raw_runs = json.loads(out_r)
        if not isinstance(raw_runs, list):
            raise TypeError("gh run list returned non-list JSON")
        for item in raw_runs:
            if not isinstance(item, dict):
                continue
            wf_name = str(item.get("workflowName", ""))
            if wf_name not in _MONITORED_WORKFLOWS:
                continue
            runs.append(
                WorkflowRunRecord(
                    run_id=int(item.get("databaseId", 0)),
                    workflow_name=wf_name,
                    status=str(item.get("status", "")),
                    conclusion=str(item.get("conclusion", "")),
                    attempt=int(item.get("attempt", 1) or 1),
                    created_at=str(item.get("createdAt", "")),
                    updated_at=str(item.get("updatedAt", "")),
                    head_sha=str(item.get("headSha", "")),
                )
            )
    except (json.JSONDecodeError, ValueError, TypeError) as exc:
        return RemoteTelemetry("unavailable", 0, 0, None, 0, None, None, None, None, 0, None, None, f"gh run JSON error: {exc}")

    analyzed, breaches, pass_rate, flaky, mttr, ci_ok = compute_remote_run_metrics(runs)

    codeql_open: int | None = None
    codeql_high: int | None = None
    scorecard_open: int | None = None
    rc_a, out_a, _ = _run_cmd(
        ["gh", "api", "--paginate", "--slurp", f"repos/{slug}/code-scanning/alerts?state=open&per_page=100"],
        cwd=garden_dir,
        timeout=timeout,
    )
    if rc_a == 0:
        codeql_open, codeql_high, scorecard_open = _parse_code_scanning_alerts(out_a)

    pages_http, pages_leak = _probe_https_pages(pages_url, timeout=min(timeout, 10.0))
    return RemoteTelemetry(
        status="live",
        runs_analyzed=analyzed,
        loud_breaches=breaches,
        pass_rate_pct=pass_rate,
        flaky_reruns=flaky,
        mttr_minutes=mttr,
        open_codeql_alerts=codeql_open,
        open_codeql_high_alerts=codeql_high,
        open_scorecard_alerts=scorecard_open,
        slsa_runs_passed=ci_ok,
        pages_http_status=pages_http,
        pages_has_users_leak=pages_leak,
        detail=f"Queried {slug} (CI/Pages/Security/Gate Audit) & {pages_url}",
    )


def _resolve_tool(bin_dir: pathlib.Path, name: str) -> str | None:
    cand = bin_dir / name
    if cand.is_file():
        return str(cand)
    return shutil.which(name)


def _run_tool_probes(garden_dir: pathlib.Path, workspace_dir: pathlib.Path, timeout: float) -> tuple[ToolProbeResult, ...]:
    bin_dir = workspace_dir / "bin"
    py_targets = [
        p
        for p in ("garden-cli.py", "metrics", "garden", "stack", "scripts", "tests")
        if (garden_dir / p).exists()
    ]
    wf_dir = garden_dir / ".github" / "workflows"
    wf_rel = ".github/workflows"
    wf_files = (
        sorted(f"{wf_rel}/{p.name}" for p in list(wf_dir.glob("*.yml")) + list(wf_dir.glob("*.yaml")))
        if wf_dir.is_dir()
        else []
    )

    uvx_exe = shutil.which("uvx")
    specs: list[tuple[str, list[str] | None]] = [
        ("ruff", ([exe, "check", *py_targets] if (exe := _resolve_tool(bin_dir, "ruff")) else None)),
        (
            "mypy",
            ([exe, *py_targets] if (exe := _resolve_tool(bin_dir, "mypy")) else ([uvx_exe, "mypy", *py_targets] if uvx_exe else None)),
        ),
        ("vulture", ([exe, "--min-confidence", "80", *py_targets] if (exe := _resolve_tool(bin_dir, "vulture")) else None)),
        (
            "zizmor",
            ([exe, "--persona", "pedantic", wf_rel] if (exe := _resolve_tool(bin_dir, "zizmor")) else ([uvx_exe, "zizmor", "--persona", "pedantic", wf_rel] if uvx_exe else None)),
        ),
        ("actionlint", ([exe, *wf_files] if (wf_files and (exe := _resolve_tool(bin_dir, "actionlint"))) else None)),
        ("gitleaks", ([exe, "dir", ".", "--no-banner"] if (exe := _resolve_tool(bin_dir, "gitleaks")) else None)),
        ("source-header", ([exe, "lint", "--strict", *py_targets] if (exe := _resolve_tool(bin_dir, "source-header")) else None)),
    ]

    results: list[ToolProbeResult] = []
    for label, cmd in specs:
        if cmd is None:
            results.append(ToolProbeResult(label, "SKIP", 0, "tool not installed"))
            continue
        rc, out, err = _run_cmd(cmd, cwd=garden_dir, timeout=timeout)
        summary = (err or out).strip().splitlines()[-1][:140] if (err or out).strip() else ("0 issues" if rc == 0 else "failed")
        results.append(ToolProbeResult(label, "PASS" if rc == 0 else "FAIL", rc, summary))
    return tuple(results)


def run_gate_audit(
    *,
    garden_dir: pathlib.Path,
    workspace_dir: pathlib.Path,
    from_snapshot: pathlib.Path | None = None,
    coverage_json: pathlib.Path | None = None,
    window_days: int = 30,
    as_of: datetime.datetime | None = None,
    online: bool = False,
    with_tools: bool = False,
    pages_url: str = _DEFAULT_PAGES_URL,
    timeout: float = 30.0,
) -> GateAuditReport:
    """Run full measurable G1-G12 posture + E1-E8 escape audit and return immutable GateAuditReport."""
    checks: tuple[GateCheck, ...] = (
        _check_g1_ast_fitness(garden_dir),
        _check_g2_self_stack(garden_dir, timeout=timeout),
        _check_g3_workflow_supply_chain(garden_dir),
        _check_g4_ruff_s_and_c901(garden_dir),
        _check_g5_guardrail_and_mutation(garden_dir),
        _check_g6_coverage_floor(garden_dir, coverage_json),
        *_check_g7_to_g12(garden_dir),
    )

    commits, anchor_str = _collect_git_commits(garden_dir, window_days=window_days, as_of=as_of, timeout=timeout)
    snap_path = from_snapshot if from_snapshot is not None else (garden_dir / "snapshots" / "baseline.json")
    t_fail, unplan, warn_cells, ebpf_st = _read_baseline_pillars(snap_path)
    escape = compute_escape_metrics(
        commits,
        window_days=window_days,
        pillar_b_tool_fail_pct=t_fail,
        pillar_b_unplanned_pct=unplan,
        warning_cells=warn_cells,
        ebpf_status=ebpf_st,
    )

    remote = (
        _collect_remote_telemetry(garden_dir, pages_url=pages_url, timeout=timeout)
        if online
        else RemoteTelemetry("offline", 0, 0, None, 0, None, None, None, None, 0, None, None, "offline mode (pass --online)")
    )
    probes = _run_tool_probes(garden_dir, workspace_dir, timeout=timeout) if with_tools else ()
    test_value = _evaluate_khorikov_test_value(garden_dir, coverage_json, remote)

    passed = sum(1 for c in checks if c.status == "PASS")
    total = len(checks)
    score_pct = round(100.0 * passed / total, 1) if total else 0.0
    verdict, findings = evaluate_gate_verdict(checks, escape, remote, probes, test_value=test_value)

    return GateAuditReport(
        schema_version=GATE_AUDIT_SCHEMA_VERSION,
        generated_at=anchor_str,
        repo_name=garden_dir.resolve().name,
        posture_passed=passed,
        posture_total=total,
        posture_score_pct=score_pct,
        verdict=verdict,
        checks=checks,
        escape=escape,
        remote=remote,
        tool_probes=probes,
        findings=findings,
        test_value=test_value,
    )
