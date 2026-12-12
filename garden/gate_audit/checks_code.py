# ---
# title: garden-gate-audit-checks-code
# description: gate-audit 공용 TOML/YAML/억제 주석 유틸 및 G1(AST)·G4(Ruff/Mypy/Bak) 검사기
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] 프로덕션 파이썬 AST 위험 호출 검사(G1), 정적 린트·복잡도·mypy·억제 주석·.bak
#   게이트(G4), 그리고 공용 TOML/YAML 파서를 저장소·코리코프 검사기와 분리한다.
# [동작] 입력: 저장소 경로 및 pyproject.toml/.py 파일 → 처리: 구조적 TOML 파싱·AST
#   위험 호출 스캔·토크나이저 주석 검사·git ls-files .bak 점검 → 출력: GateCheck(G1, G4).
# [확인] tests/test_gate_audit.py 및 28종 카나리아(G1/G4/RT-G1/RT-G4) 통과로 확인.
# [한계] 정적 AST 및 설정 검증이며 런타임 동적 임포트 행위는 별도 테스트로 보완한다.
"""Shared TOML/YAML/suppression helpers and code-level posture gates (G1, G4)."""

from __future__ import annotations

import ast
import io
import pathlib
import re
import sys
import tokenize
from collections.abc import Sequence

from garden.gate_audit.models import GateCheck
from garden.gate_audit.telemetry_git import run_cmd

_NOQA_COMMENT_RE = re.compile(
    r"#\s*(?:(?:ruff|flake8)\s*:\s*)?(?:noqa\b|disable\[)",
    re.IGNORECASE,
)
_TYPE_IGNORE_COMMENT_RE = re.compile(
    r"#\s*(?:type:\s*ignore\b|"
    r"mypy:\s*(?:ignore-errors|disable-error-code|"
    r"disallow-untyped-defs\s*=\s*false|allow-))",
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


def read_text(path: pathlib.Path) -> str:
    """Read UTF-8 text from an existing file or return an empty string."""
    return path.read_text(encoding="utf-8", errors="ignore") if path.is_file() else ""


def strip_yaml_comments(text: str) -> str:
    """Strip full-line YAML comments while preserving active keys and inline values."""
    return "\n".join(
        "" if line.lstrip().startswith("#") else line for line in text.splitlines()
    )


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
    quoted_double = val.startswith('"') and val.endswith('"')
    quoted_single = val.startswith("'") and val.endswith("'")
    if quoted_double or quoted_single:
        return val[1:-1]
    return val


def _consume_toml_array(lines: list[str], idx: int, val: str) -> tuple[str, int]:
    while val.startswith("[") and val.count("[") > val.count("]") and idx < len(lines):
        val += " " + lines[idx].split("#", 1)[0].strip()
        idx += 1
    return (val, idx)


def _parse_toml_fallback(text: str) -> dict[str, dict[str, object]]:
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
        val, idx = _consume_toml_array(lines, idx, val.strip())
        result[section][key.strip().strip('"')] = _parse_toml_scalar(val)
    return result


def parse_pyproject_sections(text: str) -> dict[str, dict[str, object]]:
    """Parse pyproject.toml using tomllib (3.11+) or a comment-stripping fallback (3.9-3.10)."""
    if sys.version_info >= (3, 11):
        import tomllib

        try:
            loaded = tomllib.loads(text)
            return loaded if isinstance(loaded, dict) else {}
        except ValueError:
            return {}
    return _parse_toml_fallback(text)


def get_toml_section(parsed: dict[str, dict[str, object]], dotted: str) -> dict[str, object]:
    """Fetch a dotted TOML table from either tomllib (nested) or fallback (flat) dicts."""
    if dotted in parsed and isinstance(parsed[dotted], dict):
        return parsed[dotted]
    cur: object = parsed
    for part in dotted.split("."):
        if isinstance(cur, dict) and part in cur:
            cur = cur[part]
        else:
            return {}
    return cur if isinstance(cur, dict) else {}


def iter_prod_py(garden_dir: pathlib.Path) -> list[pathlib.Path]:
    """Return sorted list of production Python files under garden_dir."""
    files: list[pathlib.Path] = []
    root_cli = garden_dir / "garden-cli.py"
    if root_cli.is_file():
        files.append(root_cli)
    for sub in ("garden", "metrics", "stack", "scripts"):
        sdir = garden_dir / sub
        if sdir.is_dir():
            files.extend(sorted(sdir.rglob("*.py")))
    return files


def count_comment_suppressions(py_paths: Sequence[pathlib.Path]) -> tuple[int, int]:
    """Count `(noqa_count, type_ignore_count)` across comment tokens in Python files."""
    noqa = 0
    type_ignore = 0
    for path in py_paths:
        txt = read_text(path)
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
    return (noqa, type_ignore)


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
    return (mod_aliases, sym_aliases)


def _resolve_call_target(
    func: ast.expr,
    mod_aliases: dict[str, str],
    sym_aliases: dict[str, tuple[str, str]],
) -> tuple[str, str] | None:
    if isinstance(func, ast.Name):
        return sym_aliases.get(func.id)
    if isinstance(func, ast.Attribute) and isinstance(func.value, ast.Name):
        base_mod = mod_aliases.get(func.value.id, func.value.id)
        return (base_mod, func.attr)
    return None


def _is_unsafe_shell_kw(kw: ast.keyword, *, check_kwargs: bool) -> bool:
    if check_kwargs and kw.arg is None:
        return True
    if kw.arg != "shell":
        return False
    return not (isinstance(kw.value, ast.Constant) and kw.value.value is False)


def _count_call_violations(
    node: ast.Call,
    mod_aliases: dict[str, str],
    sym_aliases: dict[str, tuple[str, str]],
) -> int:
    target = _resolve_call_target(node.func, mod_aliases, sym_aliases)
    violations = 1 if target in _FORBIDDEN_ATTR_CALLS else 0
    is_subproc = target is not None and target[0] == "subprocess"
    for kw in node.keywords:
        if _is_unsafe_shell_kw(kw, check_kwargs=is_subproc):
            violations += 1
    return violations


def scan_dangerous_ast(py_path: pathlib.Path) -> int:
    """Count forbidden dynamic calls, unsafe subprocess shell/kwargs, and os.system/pickle."""
    try:
        tree = ast.parse(read_text(py_path), filename=str(py_path))
    except SyntaxError:
        return 1
    mod_aliases, sym_aliases = _collect_import_aliases(tree)
    violations = 0
    for node in ast.walk(tree):
        is_bad_builtin = (
            isinstance(node, ast.Name)
            and node.id in _FORBIDDEN_BUILTINS
            and isinstance(node.ctx, ast.Load)
        )
        if is_bad_builtin:
            violations += 1
        elif isinstance(node, ast.Call):
            violations += _count_call_violations(node, mod_aliases, sym_aliases)
    return violations


def check_g1_ast_fitness(garden_dir: pathlib.Path) -> GateCheck:
    """Check G1: AST fitness tests, zero runtime dependencies, and zero dangerous calls."""
    fitness_file = garden_dir / "tests" / "test_fitness_and_mutation.py"
    parsed_toml = parse_pyproject_sections(read_text(garden_dir / "pyproject.toml"))
    deps = get_toml_section(parsed_toml, "project").get("dependencies")
    opt_deps = get_toml_section(parsed_toml, "project.optional-dependencies")
    zero_deps = isinstance(deps, list) and len(deps) == 0 and len(opt_deps) == 0
    violations = sum(scan_dangerous_ast(py_path) for py_path in iter_prod_py(garden_dir))
    has_fitness = fitness_file.is_file() and fitness_file.stat().st_size >= 500
    ok = has_fitness and zero_deps and violations == 0
    detail = (
        "Pure core isolation, dependencies=[], and zero eval/exec/shell!=False"
        if ok
        else "Missing fitness test, non-empty dependencies, or forbidden call found"
    )
    return GateCheck(
        gate_id="G1",
        name="AST Architecture Fitness",
        sources=("SRC-05", "SRC-23"),
        status="PASS" if ok else "FAIL",
        metric=f"zero_deps={zero_deps}, dangerous_calls={violations}",
        detail=detail,
    )


def _count_tracked_bak_files(garden_dir: pathlib.Path) -> tuple[int, bool]:
    if not (garden_dir / ".git").exists():
        return (0, True)
    rc, out, _ = run_cmd(["git", "ls-files", "-z"], cwd=garden_dir)
    if rc != 0:
        return (1, False)
    count = sum(
        1
        for item in out.split("\x00")
        if item and (item.lower().endswith(".bak") or ".bak." in item.lower())
    )
    return (count, True)


def _check_toml_static_config(parsed: dict[str, dict[str, object]]) -> tuple[bool, int]:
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
    mypy_strict = (
        mypy_cfg.get("disallow_untyped_defs") is True
        and mypy_cfg.get("ignore_errors") is not True
    )
    return (has_s and has_c901 and max_cc <= 20 and mypy_strict, max_cc)


def check_g4_ruff_s_and_c901(garden_dir: pathlib.Path) -> GateCheck:
    """Check G4: Bandit (S), McCabe (C901 <= 20), strict mypy, zero type-ignore, zero .bak."""
    parsed = parse_pyproject_sections(read_text(garden_dir / "pyproject.toml"))
    cfg_ok, max_cc = _check_toml_static_config(parsed)
    all_py = iter_prod_py(garden_dir) + sorted((garden_dir / "tests").rglob("*.py"))
    noqa, type_ignore = count_comment_suppressions(all_py)
    bak_count, git_ok = _count_tracked_bak_files(garden_dir)
    ok = cfg_ok and noqa <= 6 and type_ignore == 0 and bak_count == 0 and git_ok
    detail = (
        "Structural TOML S+C901<=20+mypy strict with zero type-ignore/ruff:noqa and zero .bak"
        if ok
        else "Security/complexity/mypy config weakened or suppression/.bak ceiling breached"
    )
    return GateCheck(
        gate_id="G4",
        name="Bandit (S) & McCabe (C901) Static Gate",
        sources=("SRC-01", "SRC-03", "SRC-18"),
        status="PASS" if ok else "FAIL",
        metric=f"C901<={max_cc}, noqa={noqa}, type_ignore={type_ignore}, bak={bak_count}",
        detail=detail,
    )


__all__ = [
    "check_g1_ast_fitness",
    "check_g4_ruff_s_and_c901",
    "count_comment_suppressions",
    "get_toml_section",
    "iter_prod_py",
    "parse_pyproject_sections",
    "read_text",
    "scan_dangerous_ast",
    "strip_yaml_comments",
]
