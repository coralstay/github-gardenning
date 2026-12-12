# ---
# title: test-fitness-and-mutation
# description: G1 AST 아키텍처 피트니스 함수(순수 코어 격리·stdlib 전용·위험 호출 차단) 및 G5 경량 변이 자가검증(False Green 반증) 테스트
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] 린트·단위 테스트만으로는 헥사고날 계층 침범(순수 코어의 I/O·네트워크 import), 무의존성 계약(dependencies=[]) 파손,
#   그리고 테스트가 결함을 못 잡는 False Green(변이 생존)을 결정론적으로 막기 어렵다.
# [동작] 입력: 저장소 전체 프로덕션 .py AST 및 핵심 불변식 모듈 → 처리:
#   ① G1 순수 코어 무-I/O·헥사고날 단방향 DAG·stdlib 전용·동적 실행/shell=True 0건 검증
#   ② G5 인메모리 변이 주입(3×3 단조성·마크다운 스키마·스택 드리프트·checker 탈출·diff 마크다운)으로 탐지력 검증 → 출력: unittest PASS/FAIL.
# [확인] python3 -m unittest tests.test_fitness_and_mutation -v (Python 3.9/3.14 양쪽) 및 CI fast-gate 실행으로 확인.
# [한계] 디스크 원본을 변조하지 않는 경량 핵심 불변식 변이 테스트이며, 전체 연산자 전수 변이(mutmut)는 대체하지 않는다.
"""Architecture fitness functions (G1) and lightweight core-invariant mutation self-checks (G5)."""

from __future__ import annotations

import ast
import importlib.util
import pathlib
import sys
import sysconfig
import tempfile
import unittest
from unittest import mock

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
LOCAL_PACKAGES = frozenset({"garden", "metrics", "stack"})

MAX_PRODUCTION_FILE_LINES = 400
MAX_PRODUCTION_FUNCTION_LINES = 50

# Truly pure Functional Core & Domain modules: ZERO filesystem, OS, process, or network imports.
STRICT_PURE_MODULES = (
    "stack/core.py",
    "stack/domain.py",
    "stack/ports.py",
    "metrics/matrix.py",
    "metrics/models.py",
    "garden/badges.py",
    "garden/markers.py",
    "garden/markers_render.py",
    "garden/catalog/models.py",
    "garden/check/models.py",
    "garden/gate_audit/models.py",
    "garden/gate_audit/scoring.py",
    "garden/gate_audit/render.py",
    "garden/gate_audit_core.py",
    "garden/markdown/frontmatter.py",
    "garden/markdown/lint_core.py",
    "garden/markdown/lint_hygiene.py",
    "garden/reconcile/core.py",
)

# Pure parsers, renderers, validators, and diff engines: ZERO subprocess or network imports.
NO_PROCESS_OR_NET_MODULES = (
    *STRICT_PURE_MODULES,
    "stack/parsers/__init__.py",
    "stack/parsers/common.py",
    "stack/parsers/python_js.py",
    "stack/parsers/jvm_native.py",
    "stack/parsers/infra.py",
    "stack/renderer.py",
    "metrics/renderer.py",
    "garden/cli/parser_core.py",
    "garden/cli/parser_tools.py",
    "garden/diff.py",
    "garden/pages.py",
    "garden/markdown/__init__.py",
    "garden/markdown/scaffold.py",
    "garden/markdown/repo_check.py",
    "garden/markdown_schema.py",
)

FORBIDDEN_IO_MODULES = frozenset(
    {
        "os",
        "io",
        "posix",
        "pty",
        "importlib",
        "signal",
        "resource",
        "pathlib",
        "subprocess",
        "urllib",
        "http",
        "socket",
        "shutil",
        "tempfile",
        "ftplib",
        "smtplib",
        "ssl",
        "sqlite3",
        "ctypes",
        "multiprocessing",
        "asyncio",
        "webbrowser",
    }
)

FORBIDDEN_PROCESS_OR_NET_MODULES = frozenset(
    {
        "subprocess",
        "posix",
        "pty",
        "urllib",
        "http",
        "socket",
        "ftplib",
        "smtplib",
        "ssl",
        "webbrowser",
    }
)

FORBIDDEN_DYNAMIC_CALLS = frozenset({"eval", "exec", "compile", "__import__"})
FORBIDDEN_ATTR_CALLS = frozenset(
    {
        ("os", "system"),
        ("os", "popen"),
        ("posix", "system"),
        ("pty", "spawn"),
        ("pickle", "load"),
        ("pickle", "loads"),
        ("marshal", "load"),
        ("marshal", "loads"),
    }
)
SUBPROCESS_EXEC_FUNCS = frozenset({"run", "Popen", "call", "check_call", "check_output"})


def _iter_production_py_files() -> list[pathlib.Path]:
    files: list[pathlib.Path] = [REPO_ROOT / "garden-cli.py"]
    for pkg in ("garden", "metrics", "stack", "scripts"):
        pkg_dir = REPO_ROOT / pkg
        if pkg_dir.is_dir():
            files.extend(sorted(pkg_dir.rglob("*.py")))
    return files


def _resolve_relative_import(py_path: pathlib.Path, node: ast.ImportFrom) -> tuple[str, ...]:
    rel_parts = list(py_path.relative_to(REPO_ROOT).parts)
    pkg_parts = rel_parts[:-1] if rel_parts else []
    up = max(0, node.level - 1)
    if up > len(pkg_parts):
        base_parts: list[str] = []
    else:
        base_parts = pkg_parts[: len(pkg_parts) - up]
    if node.module:
        base_parts.extend(node.module.split("."))
    resolved: list[str] = []
    if base_parts:
        base_mod = ".".join(base_parts)
        resolved.append(base_mod)
        for alias in node.names:
            if alias.name != "*":
                resolved.append(f"{base_mod}.{alias.name}")
    else:
        for alias in node.names:
            if alias.name != "*":
                resolved.append(alias.name)
    return tuple(resolved)


def _extract_top_level_imports(py_path: pathlib.Path) -> set[str]:
    tree = ast.parse(py_path.read_text(encoding="utf-8"), filename=str(py_path))
    imports: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name.split(".")[0])
        elif isinstance(node, ast.ImportFrom):
            if node.level == 0 and node.module:
                imports.add(node.module.split(".")[0])
            elif node.level > 0:
                for full_mod in _resolve_relative_import(py_path, node):
                    imports.add(full_mod.split(".")[0])
    return imports


def _extract_full_import_paths(py_path: pathlib.Path) -> set[str]:
    tree = ast.parse(py_path.read_text(encoding="utf-8"), filename=str(py_path))
    paths: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                paths.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            if node.level == 0 and node.module:
                paths.add(node.module)
                for alias in node.names:
                    paths.add(f"{node.module}.{alias.name}")
            elif node.level > 0:
                paths.update(_resolve_relative_import(py_path, node))
    return paths


def _is_stdlib_module(name: str) -> bool:
    stdlib_names = getattr(sys, "stdlib_module_names", None)
    if stdlib_names is not None:
        return name in stdlib_names
    if name in sys.builtin_module_names or name in ("__future__", "tomllib"):
        return True
    spec = importlib.util.find_spec(name)
    if spec is None or not spec.origin or spec.origin in ("built-in", "frozen"):
        return bool(spec is not None and spec.origin in ("built-in", "frozen"))
    origin_resolved = str(pathlib.Path(spec.origin).resolve())
    if "site-packages" in origin_resolved or "dist-packages" in origin_resolved:
        return False
    std_roots = tuple(
        str(pathlib.Path(p).resolve())
        for p in (sysconfig.get_path("stdlib"), sysconfig.get_path("platstdlib"))
        if p
    )
    return any(origin_resolved.startswith(root) for root in std_roots)


class ArchitectureFitnessTests(unittest.TestCase):
    """G1: Deterministic AST fitness functions enforcing architectural boundaries."""

    def test_pure_functional_core_has_zero_io_or_network_imports(self) -> None:
        for rel in STRICT_PURE_MODULES:
            path = REPO_ROOT / rel
            self.assertTrue(path.is_file(), f"missing expected pure core module: {rel}")
            imports = _extract_top_level_imports(path)
            leaks = sorted(imports & FORBIDDEN_IO_MODULES)
            self.assertEqual(leaks, [], f"pure core module {rel} imported forbidden I/O module(s): {leaks}")
            tree = ast.parse(path.read_text(encoding="utf-8"), filename=rel)
            for node in ast.walk(tree):
                if isinstance(node, ast.Name) and node.id == "open" and isinstance(node.ctx, ast.Load):
                    self.fail(f"pure core module {rel}:{node.lineno} references forbidden builtin `open`")

        for rel in NO_PROCESS_OR_NET_MODULES:
            path = REPO_ROOT / rel
            self.assertTrue(path.is_file(), f"missing expected pure module: {rel}")
            imports = _extract_top_level_imports(path)
            leaks = sorted(imports & FORBIDDEN_PROCESS_OR_NET_MODULES)
            self.assertEqual(leaks, [], f"module {rel} imported forbidden process/network module(s): {leaks}")

    def test_hexagonal_layers_respect_unidirectional_dag(self) -> None:
        # Hexagonal inner layers in stack/ MUST NEVER depend on stack.adapters or garden
        stack_inner = [
            "stack/domain.py",
            "stack/ports.py",
            "stack/core.py",
            "stack/renderer.py",
            *(
                str(p.relative_to(REPO_ROOT))
                for p in sorted((REPO_ROOT / "stack" / "parsers").glob("*.py"))
            ),
        ]
        for rel in stack_inner:
            full_paths = _extract_full_import_paths(REPO_ROOT / rel)
            forbidden = [p for p in sorted(full_paths) if p.startswith(("stack.adapters", "garden"))]
            self.assertEqual(forbidden, [], f"{rel} violated hexagonal dependency rule: {forbidden}")

        # metrics/ MUST NEVER depend on higher-level garden/ or stack/ packages
        for path in sorted((REPO_ROOT / "metrics").rglob("*.py")):
            imports = _extract_top_level_imports(path)
            forbidden = sorted(imports & {"garden", "stack"})
            self.assertEqual(forbidden, [], f"{path.relative_to(REPO_ROOT)} imported higher layer: {forbidden}")

        # Pure subpackage cores under garden/ MUST NEVER depend on garden.cli or scripts
        garden_pure = [p for p in STRICT_PURE_MODULES if p.startswith("garden/")]
        for rel in garden_pure:
            full_paths = _extract_full_import_paths(REPO_ROOT / rel)
            forbidden = [p for p in sorted(full_paths) if p.startswith(("garden.cli", "scripts"))]
            self.assertEqual(forbidden, [], f"{rel} violated FCIS core boundary: {forbidden}")

    def test_production_files_and_functions_obey_hard_size_gates(self) -> None:
        pyproject = (REPO_ROOT / "pyproject.toml").read_text(encoding="utf-8")
        self.assertIn("line-length = 99", pyproject, "PEP 8 team ceiling (99 chars) must be enforced")
        self.assertIn("max-complexity = 10", pyproject, "NIST/McCabe C901 ceiling (10) must be enforced")

        file_violations: list[str] = []
        fn_violations: list[str] = []
        for py_path in _iter_production_py_files():
            rel = str(py_path.relative_to(REPO_ROOT))
            text = py_path.read_text(encoding="utf-8")
            line_count = len(text.splitlines())
            if line_count > MAX_PRODUCTION_FILE_LINES:
                file_violations.append(f"{rel}: {line_count} lines > {MAX_PRODUCTION_FILE_LINES}")
            tree = ast.parse(text, filename=rel)
            for node in ast.walk(tree):
                if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.end_lineno:
                    span = node.end_lineno - node.lineno + 1
                    if span > MAX_PRODUCTION_FUNCTION_LINES:
                        fn_violations.append(
                            f"{rel}:{node.lineno} {node.name}(): {span} lines > {MAX_PRODUCTION_FUNCTION_LINES}"
                        )
        self.assertEqual(file_violations, [], f"Production file size gate exceeded: {file_violations}")
        self.assertEqual(fn_violations, [], f"Production function size gate exceeded: {fn_violations}")

    def test_production_code_imports_only_stdlib_and_local_packages(self) -> None:
        pyproject = (REPO_ROOT / "pyproject.toml").read_text(encoding="utf-8")
        self.assertIn("dependencies = []", pyproject, "pyproject.toml MUST keep zero runtime dependencies")

        for py_path in _iter_production_py_files():
            imports = _extract_top_level_imports(py_path)
            for mod in sorted(imports):
                if mod in LOCAL_PACKAGES:
                    continue
                self.assertTrue(
                    _is_stdlib_module(mod),
                    f"{py_path.relative_to(REPO_ROOT)} imported non-stdlib third-party package: {mod!r}",
                )

    def _assert_safe_call(
        self,
        rel: str,
        node: ast.Call,
        mod_aliases: dict[str, str],
        sym_aliases: dict[str, tuple[str, str]],
    ) -> None:
        target: tuple[str, str] | None = None
        if isinstance(node.func, ast.Name):
            target = sym_aliases.get(node.func.id)
        elif isinstance(node.func, ast.Attribute) and isinstance(node.func.value, ast.Name):
            target = (mod_aliases.get(node.func.value.id, node.func.value.id), node.func.attr)
        if target is not None:
            self.assertNotIn(target, FORBIDDEN_ATTR_CALLS, f"{rel}:{node.lineno} calls forbidden `{target[0]}.{target[1]}`")
        is_sub = target is not None and target[0] == "subprocess" and target[1] in SUBPROCESS_EXEC_FUNCS
        for kw in node.keywords:
            if is_sub and kw.arg is None:
                self.fail(f"{rel}:{node.lineno} passes opaque **kwargs into subprocess execution")
            if kw.arg == "shell" and not (isinstance(kw.value, ast.Constant) and kw.value.value is False):
                self.fail(f"{rel}:{node.lineno} uses non-False `shell` argument")

    def test_no_dynamic_exec_or_shell_true_in_production_code(self) -> None:
        for py_path in _iter_production_py_files():
            rel = str(py_path.relative_to(REPO_ROOT))
            tree = ast.parse(py_path.read_text(encoding="utf-8"), filename=rel)
            mod_aliases = {
                alias.asname or alias.name.split(".")[0]: alias.name
                for node in ast.walk(tree)
                if isinstance(node, ast.Import)
                for alias in node.names
            }
            sym_aliases = {
                alias.asname or alias.name: (node.module, alias.name)
                for node in ast.walk(tree)
                if isinstance(node, ast.ImportFrom) and node.level == 0 and node.module
                for alias in node.names
            }
            for node in ast.walk(tree):
                if isinstance(node, ast.Name) and node.id in FORBIDDEN_DYNAMIC_CALLS and isinstance(node.ctx, ast.Load):
                    self.fail(f"{rel}:{node.lineno} references forbidden dynamic builtin `{node.id}`")
                if isinstance(node, ast.Call):
                    self._assert_safe_call(rel, node, mod_aliases, sym_aliases)


class CoreInvariantMutationSelfCheckTests(unittest.TestCase):
    """G5: Lightweight in-memory mutation self-checks proving gates catch real defects (anti-False-Green)."""

    def test_mutation_kill_matrix_monotonicity_violation(self) -> None:
        from metrics import matrix

        self.assertTrue(matrix.verify_monotonicity(), "baseline 3x3 matrix must satisfy monotonicity")

        # Mutant 1: higher frequency band has LOWER severity rank than medium band
        mutated_freq = dict(matrix.CELL_TABLE)
        mutated_freq[("global", "fast")] = ("③", "mutated", 0, True)
        with mock.patch.dict(matrix.CELL_TABLE, mutated_freq, clear=True):
            self.assertFalse(matrix.verify_monotonicity(), "SURVIVED: frequency monotonicity mutant was not caught")

        # Mutant 2: higher blast-radius scope has LOWER severity rank than pipeline scope
        mutated_scope = dict(matrix.CELL_TABLE)
        mutated_scope[("global", "medium")] = ("②", "mutated", 0, False)
        with mock.patch.dict(matrix.CELL_TABLE, mutated_scope, clear=True):
            self.assertFalse(matrix.verify_monotonicity(), "SURVIVED: scope monotonicity mutant was not caught")

    def test_mutation_kill_markdown_schema_corruptions(self) -> None:
        from garden.markdown_schema import scaffold_markdown_document, validate_markdown_document

        rel_dec, clean_dec = scaffold_markdown_document(
            "decision",
            "mutation-probe",
            title="Mutation Probe Decision",
            target_repos=("github-gardenning",),
            created_date="2026-12-12",
        )
        self.assertEqual(validate_markdown_document(rel_dec, clean_dec, strict_since="2026-12-12"), [])

        import re

        dropped_h2 = re.sub(r"(?m)^##\s+4\..*$", "## 4. Notes", clean_dec)
        self.assertNotEqual(dropped_h2, clean_dec, "mutation setup failed to modify H2 heading")
        mutants: list[tuple[str, str]] = [
            ("strip_frontmatter", clean_dec.split("---\n", 2)[-1]),
            ("wrong_doc_type", clean_dec.replace("doc_type: decision", "doc_type: note", 1)),
            ("reversed_dates", clean_dec.replace("updated_date: '2026-12-12'", "updated_date: '2026-12-01'", 1)),
            ("drop_required_h2", dropped_h2),
            ("skip_heading_level", clean_dec + "\n#### Skipped Level\n\nBody.\n"),
            ("bare_code_fence", clean_dec + "\n```\nbare\n```\n"),
            ("broken_math_gfm", clean_dec + "\n$$Q_{\\text{fix}} = 100\\%$$\n"),
        ]
        for name, mutated_text in mutants:
            violations = validate_markdown_document(rel_dec, mutated_text, strict_since="2026-12-12")
            self.assertGreater(
                len(violations),
                0,
                f"SURVIVED: markdown schema validator failed to kill mutant `{name}`",
            )

    def test_mutation_kill_stack_uncurated_and_version_drift(self) -> None:
        from stack.core import join_stack_report
        from stack.domain import CuratedRationale, DependencyFact

        base_fact = DependencyFact(
            purl="pkg:pypi/ruff",
            name="ruff",
            ecosystem="pypi",
            category="ci-tool",
            version_spec="0.16.5",
            repo_name="github-gardenning",
            source_file="pyproject.toml",
        )
        rationale = CuratedRationale(
            rel_path="catalog/tech-stack/ruff.md",
            purls=("pkg:pypi/ruff",),
            name="ruff",
            category="ci-tool",
            radar_ring="adopt",
            status="active",
            docs_url="https://docs.astral.sh/ruff/",
            github_url="https://github.com/astral-sh/ruff",
            summary_features="Fast Rust linter",
            summary_why="Unified PEP 8/257/Bandit linter.",
            summary_tradeoffs="Rule churn across minor versions",
            update_policy="Pinned via dev-toolchain",
            updated_date="2026-12-12",
        )

        clean = join_stack_report(
            repos_scanned=("github-gardenning",),
            manifests_parsed=1,
            facts=(base_fact,),
            rationales=(rationale,),
            enrichments={},
            generated_at="2026-12-12 00:00 +0900",
        )
        self.assertEqual(clean.uncurated_count, 0)
        self.assertEqual(clean.drift_count, 0)

        # Mutant 1: introduce an uncurated package -> G2 (--check-uncurated) MUST catch it
        uncurated_fact = DependencyFact(
            purl="pkg:pypi/rogue-tool",
            name="rogue-tool",
            ecosystem="pypi",
            category="ci-tool",
            version_spec="1.0.0",
            repo_name="github-gardenning",
            source_file=".github/workflows/ci.yml",
        )
        mut_uncurated = join_stack_report(
            repos_scanned=("github-gardenning",),
            manifests_parsed=2,
            facts=(base_fact, uncurated_fact),
            rationales=(rationale,),
            enrichments={},
            generated_at="2026-12-12 00:00 +0900",
        )
        self.assertEqual(mut_uncurated.uncurated_count, 1, "SURVIVED: uncurated package mutant was not caught")

        # Mutant 2: introduce a conflicting version pin across repos -> drift detector MUST catch it
        drift_fact = DependencyFact(
            purl="pkg:pypi/ruff",
            name="ruff",
            ecosystem="pypi",
            category="ci-tool",
            version_spec="0.15.0",
            repo_name="other-repo",
            source_file="pyproject.toml",
        )
        mut_drift = join_stack_report(
            repos_scanned=("github-gardenning", "other-repo"),
            manifests_parsed=2,
            facts=(base_fact, drift_fact),
            rationales=(rationale,),
            enrichments={},
            generated_at="2026-12-12 00:00 +0900",
        )
        self.assertEqual(mut_drift.drift_count, 1, "SURVIVED: version drift mutant was not caught")
        self.assertTrue(mut_drift.entries[0].version_drift)

    def test_mutation_kill_checker_and_diff_markdown_render(self) -> None:
        from garden.checker import run_checks
        from garden.cli import (
            build_managed_blocks,
            load_or_build_bundle,
            sync_managed_badges,
            sync_managed_files,
        )
        from garden.diff import compute_snapshot_diff, render_diff_markdown
        from tests.test_garden import _create_fixture

        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            ws, cd, hooks, garden = _create_fixture(root)
            bundle = load_or_build_bundle(
                garden_dir=garden,
                workspace_dir=ws,
                hooks_logs_dir=hooks,
                central_docs_dir=cd,
                ebpf_snapshot=None,
                as_of_raw=None,
                short_days=7,
                long_days=30,
                from_snapshot=None,
                local_only=False,
                timeout=30.0,
            )
            blocks = build_managed_blocks(bundle.catalog, bundle.snapshot)
            from garden.badges import build_managed_badges

            sync_managed_badges(garden, build_managed_badges(bundle.catalog, bundle.snapshot), dry_run=False)
            sync_managed_files(garden, blocks, dry_run=False)

            # Refresh bundle after badge creation so clean baseline passes 100%
            bundle = load_or_build_bundle(
                garden_dir=garden,
                workspace_dir=ws,
                hooks_logs_dir=hooks,
                central_docs_dir=cd,
                ebpf_snapshot=None,
                as_of_raw=None,
                short_days=7,
                long_days=30,
                from_snapshot=None,
                local_only=False,
                timeout=30.0,
            )
            blocks = build_managed_blocks(bundle.catalog, bundle.snapshot)
            sync_managed_files(garden, blocks, dry_run=False)

            clean_rep = run_checks(
                garden_dir=garden,
                catalog=bundle.catalog,
                snapshot=bundle.snapshot,
                blocks=blocks,
                workspace_dir=None,
                strict_upstream=True,
            )
            self.assertEqual(clean_rep.exit_code, 0, f"expected clean fixture PASS, got: {clean_rep.results}")

            # Verify render_diff_markdown also renders clean unchanged summary cleanly
            diff_same = compute_snapshot_diff(bundle.snapshot, bundle.snapshot)
            diff_md = render_diff_markdown(diff_same)
            self.assertIn("변화 없음", diff_md)

            # Mutant A: Inject XML XXE DOCTYPE into managed SVG badge -> badges.drift MUST catch it
            badge_path = garden / "badges" / "repos.svg"
            orig_badge = badge_path.read_text(encoding="utf-8")
            badge_path.write_text('<!DOCTYPE svg [<!ENTITY x "y">]><svg>&x;</svg>\n', encoding="utf-8")
            mut_a = run_checks(
                garden_dir=garden,
                catalog=bundle.catalog,
                snapshot=bundle.snapshot,
                blocks=blocks,
                workspace_dir=None,
                strict_upstream=True,
            )
            self.assertEqual(mut_a.exit_code, 1, "SURVIVED: XXE SVG badge mutant was not caught")
            mut_a_badge = next(r for r in mut_a.results if r.check_id == "badges.drift")
            self.assertEqual(mut_a_badge.status, "FAIL", f"expected badges.drift FAIL, got {mut_a_badge}")
            self.assertTrue(
                any("DOCTYPE/ENTITY" in d or "unsafe" in d.lower() for d in mut_a_badge.details),
                f"expected XXE detail on badges.drift, got {mut_a_badge.details}",
            )
            badge_path.write_text(orig_badge, encoding="utf-8")

            # Mutant B: Corrupt managed AUTO block in README.md -> markers.drift MUST catch it
            readme = garden / "README.md"
            orig_readme = readme.read_text(encoding="utf-8")
            mutated_readme = orig_readme.replace("<!-- AUTO:END ", "STALE_MUTATION\n<!-- AUTO:END ", 1)
            self.assertNotEqual(mutated_readme, orig_readme, "mutation setup failed to modify README AUTO block")
            readme.write_text(mutated_readme, encoding="utf-8")
            mut_b = run_checks(
                garden_dir=garden,
                catalog=bundle.catalog,
                snapshot=bundle.snapshot,
                blocks=blocks,
                workspace_dir=None,
                strict_upstream=True,
            )
            self.assertEqual(mut_b.exit_code, 1, "SURVIVED: AUTO block drift mutant was not caught")
            mut_b_marker = next(r for r in mut_b.results if r.check_id == "markers.drift")
            self.assertEqual(mut_b_marker.status, "FAIL", f"expected markers.drift FAIL, got {mut_b_marker}")
            readme.write_text(orig_readme, encoding="utf-8")


if __name__ == "__main__":
    unittest.main()
