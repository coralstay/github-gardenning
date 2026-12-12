# ---
# title: garden-gate-audit-selftest-posture
# description: gate-audit 방어 태세 16종 적대적 카나리아(G1-G12 + RT-G1/G3/G4/G5) 검증기
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] G1-G12 방어 태세 검사기에 파싱 오류·우회 구멍·가짜 녹색이 생기지 않도록
#   격리 합성 저장소에 16종 결함을 주입해 PASS→FAIL 전이를 자동 증명한다.
# [동작] 입력: 없음(임시 디렉터리 합성 저장소 생성) → 처리: G1-G12(12종) 및 Red-Team
#   우회(4종: RT-G1/G3/G4/G5) 결함 주입 후 해당 검사기 실행 → 출력: CanaryCaseResult 목록.
# [확인] `garden gate-audit --self-test` 및 tests/test_gate_audit.py 통과로 확인.
# [한계] E1-E8 누출·원격·Khorikov 12종 카나리아는 selftest_escape.py가 담당한다.
"""Adversarial 16-fault posture canary injector (G1-G12 + RT-G1/G3/G4/G5) for gate-audit."""

from __future__ import annotations

import json
import pathlib
import subprocess
import tempfile
from collections.abc import Callable

from garden.gate_audit.checks_code import (
    check_g1_ast_fitness,
    check_g4_ruff_s_and_c901,
)
from garden.gate_audit.checks_khorikov import check_g5_guardrail_and_mutation
from garden.gate_audit.checks_repo import (
    check_g2_self_stack,
    check_g3_workflow_supply_chain,
    check_g6_coverage_floor,
    check_g7_to_g12,
)
from garden.gate_audit.models import CanaryCaseResult

_DUMMY_SHA = "a" * 40
CanarySpec = tuple[str, str, Callable[[pathlib.Path], None], Callable[[pathlib.Path], str]]


def _write(path: pathlib.Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def _replace_in_file(path: pathlib.Path, old: str, new: str, count: int = -1) -> None:
    text = path.read_text(encoding="utf-8")
    _write(path, text.replace(old, new) if count < 0 else text.replace(old, new, count))


def _write_core_configs(root: pathlib.Path) -> None:
    _write(
        root / "pyproject.toml",
        '[build-system]\nrequires = ["setuptools>=77.0"]\n[project]\nname = "demo"\n'
        'license = "AGPL-3.0-only"\nrequires-python = ">=3.9"\ndependencies = []\n'
        '[tool.ruff.lint]\nselect = ["E", "S", "C901"]\nignore = ["D103"]\n'
        "[tool.ruff.lint.mccabe]\nmax-complexity = 20\n"
        "[tool.mypy]\ndisallow_untyped_defs = true\n",
    )
    _write(root / "garden-cli.py", "def main() -> int:\n    return 0\n")
    _write(root / "garden" / "__init__.py", "__version__ = '0.1.0'\n")
    _write(
        root / ".github" / "dependabot.yml",
        'version: 2\nupdates:\n  - package-ecosystem: "github-actions"\n',
    )
    _write(
        root / ".github" / "SECURITY.md",
        "Report via https://github.com/coralstay/demo/security/advisories/new\n",
    )
    _write(root / ".github" / "CODEOWNERS", "* @coralstay\n")
    _write(root / ".github" / "PULL_REQUEST_TEMPLATE.md", "## 1. Why\n\n## 2. How\n")
    _write(root / "ref" / "CI_CD_GATE_REFERENCE.md", "# Ref\n- SRC-01\n")


def _write_workflows(root: pathlib.Path) -> None:
    ci_yml = (
        'on:\n  push:\n    paths:\n      - ".github/**"\n'
        "concurrency:\n  group: ci\n"
        "  cancel-in-progress: ${{ github.ref != 'refs/heads/main' }}\n"
        "jobs:\n  s:\n    steps:\n"
        f"      - uses: actions/checkout@{_DUMMY_SHA} # v7\n"
        "        with:\n          persist-credentials: false\n"
        "      - run: python3 -m pip install --quiet ruff==0.17.7\n"
        "      - run: zizmor --persona pedantic .github/workflows && actionlint\n"
        "      - run: coverage run --source=garden,metrics,stack -m unittest "
        "&& coverage report --fail-under=80\n"
        "  package-smoke:\n    steps:\n"
        "      - run: python3 -m build && pip install --no-deps dist/*.whl\n"
        "  slsa-attest:\n"
        "    if: github.event_name == 'push' && github.ref == 'refs/heads/main'\n"
        "    permissions:\n      attestations: write\n"
        f"    steps:\n      - uses: actions/attest-build-provenance@{_DUMMY_SHA} # v4\n"
    )
    _write(root / ".github" / "workflows" / "ci.yml", ci_yml)
    _write(
        root / ".github" / "workflows" / "pages.yml",
        "jobs:\n  smoke-test:\n    permissions: {}\n    steps:\n"
        "      - run: curl -w '%{http_code}' https://example.org "
        "&& ! grep /Users/ /tmp/x\n",
    )
    _write(
        root / ".github" / "workflows" / "security.yml",
        "on:\n  schedule:\n    - cron: '30 1 * * 1'\njobs:\n  sec:\n    steps:\n"
        f"      - uses: ossf/scorecard-action@{_DUMMY_SHA} # v2\n"
        f"      - uses: github/codeql-action/analyze@{_DUMMY_SHA} # v4\n",
    )
    _write(
        root / ".github" / "workflows" / "gate-audit.yml",
        "on:\n  schedule:\n    - cron: '30 0 * * *'\njobs:\n  ga:\n    steps:\n"
        "      - run: ./garden-cli.py gate-audit --self-test --json\n"
        "      - run: ./garden-cli.py gate-audit --online --fail-on-escape --json\n",
    )


def _write_catalog_and_tests(root: pathlib.Path) -> None:
    purls = (
        "purls: [pkg:asdf/python, pkg:pypi/setuptools, pkg:pypi/ruff, pkg:pypi/mypy, "
        "pkg:github/actions/checkout, pkg:github/actions/attest-build-provenance, "
        "pkg:github/ossf/scorecard-action, pkg:github/github/codeql-action]\n"
    )
    _write(
        root / "catalog" / "tech-stack" / "bundle.md",
        "---\ndoc_type: tech-stack\n"
        + purls
        + "name: bundle\ntitle: bundle\ncategory: ci-tool\n"
        "radar_ring: adopt\nstatus: active\n"
        "docs_url: https://example.org\n"
        "github_url: https://github.com/coralstay/demo\n"
        "created_date: '2026-12-12'\nupdated_date: '2026-12-12'\n---\n# Bundle\n",
    )
    _write(root / "cov.json", json.dumps({"totals": {"percent_covered": 88.5}}))

    header = "import unittest\n\n\nclass CoreInvariantMutationSelfCheckTests(unittest.TestCase):\n"
    test_lines = [header]
    for i in range(80):
        test_lines.append(f"    def test_{i}(self) -> None:\n        val = {i}\n")
        for j in range(7):
            test_lines.append(f"        self.assertEqual(val + {j}, {i + j})\n")
    _write(root / "tests" / "test_fitness_and_mutation.py", "".join(test_lines))


def build_healthy_synthetic_repo(root: pathlib.Path) -> pathlib.Path:
    """Create a minimal synthetic repo passing all 12 posture gates G1..G12 cleanly."""
    _write_core_configs(root)
    _write_workflows(root)
    _write_catalog_and_tests(root)
    return root


def _g7_12_status(root: pathlib.Path, gate_id: str) -> str:
    return next(c.status for c in check_g7_to_g12(root) if c.gate_id == gate_id)


def _inject_tracked_uppercase_bak(root: pathlib.Path) -> None:
    subprocess.run(["git", "init", "-q", str(root)], check=True)
    _write(root / "secret.BAK", "leaked\n")
    subprocess.run(["git", "-C", str(root), "add", "secret.BAK"], check=True)


def _inject_mypy_ignore_and_bak(root: pathlib.Path) -> None:
    body = "# " + "mypy: ignore-errors\ndef main() -> int:\n    return 0\n"
    _write(root / "garden-cli.py", body)
    _inject_tracked_uppercase_bak(root)


def _inject_skip_padded_tests(root: pathlib.Path) -> None:
    body = "".join(
        f"    @unittest.skip('pad')\n    def test_{i}(self) -> None:\n"
        "        self.assertTrue(True)\n"
        for i in range(80)
    )
    _write(
        root / "tests" / "test_fitness_and_mutation.py",
        "import unittest\nclass CoreInvariantMutationSelfCheckTests(unittest.TestCase):\n" + body,
    )


def _specs_g1_to_g6() -> list[CanarySpec]:
    eval_src = "def main() -> int:\n    return int(eval('0'))\n"
    short_test = "import unittest\nclass T(unittest.TestCase):\n    def test_0(self): pass\n"
    return [
        (
            "G1", "Inject forbidden eval() call in garden-cli.py",
            lambda r: _write(r / "garden-cli.py", eval_src),
            lambda r: check_g1_ast_fitness(r).status,
        ),
        (
            "G2", "Add uncurated package `rogue-pkg` in ci.yml",
            lambda r: _replace_in_file(
                r / ".github" / "workflows" / "ci.yml",
                "ruff==0.17.7", "ruff==0.17.7 rogue-pkg==1.0.0", 1,
            ),
            lambda r: check_g2_self_stack(r, timeout=10.0).status,
        ),
        (
            "G3", "Replace 40-char SHA pin with mutable @v7 tag",
            lambda r: _replace_in_file(
                r / ".github" / "workflows" / "ci.yml", f"@{_DUMMY_SHA}", "@v7", 1
            ),
            lambda r: check_g3_workflow_supply_chain(r).status,
        ),
        (
            "G4", "Inject inline type-ignore suppression in production file",
            lambda r: _write(r / "garden-cli.py", "x = 1  # " + "type: ignore[misc]\n"),
            lambda r: check_g4_ruff_s_and_c901(r).status,
        ),
        (
            "G5", "Delete tests below >=75 / >=500 floor",
            lambda r: _write(r / "tests" / "test_fitness_and_mutation.py", short_test),
            lambda r: check_g5_guardrail_and_mutation(r).status,
        ),
        (
            "G6", "Supply coverage.json with 61.0% (< 80% floor)",
            lambda r: _write(r / "cov.json", json.dumps({"totals": {"percent_covered": 61.0}})),
            lambda r: check_g6_coverage_floor(r, r / "cov.json").status,
        ),
    ]


def _specs_g7_to_g12() -> list[CanarySpec]:
    return [
        (
            "G7", "Revert PEP 639 SPDX license string to deprecated table",
            lambda r: _replace_in_file(
                r / "pyproject.toml",
                'license = "AGPL-3.0-only"', 'license = { text = "AGPL-3.0-only" }',
            ),
            lambda r: _g7_12_status(r, "G7"),
        ),
        (
            "G8", "Remove post-deploy smoke-test job from pages.yml",
            lambda r: _write(
                r / ".github" / "workflows" / "pages.yml", "jobs:\n  deploy:\n    steps: []\n"
            ),
            lambda r: _g7_12_status(r, "G8"),
        ),
        (
            "G9", "Remove private advisory link from SECURITY.md",
            lambda r: _write(r / ".github" / "SECURITY.md", "# Security\nContact email.\n"),
            lambda r: _g7_12_status(r, "G9"),
        ),
        (
            "G10", "Remove concurrency guard from ci.yml",
            lambda r: _replace_in_file(
                r / ".github" / "workflows" / "ci.yml", "concurrency:", "disabled:"
            ),
            lambda r: _g7_12_status(r, "G10"),
        ),
        (
            "G11", "Delete .github/CODEOWNERS",
            lambda r: (r / ".github" / "CODEOWNERS").unlink(),
            lambda r: _g7_12_status(r, "G11"),
        ),
        (
            "G12", "Remove SLSA attest-build-provenance from ci.yml",
            lambda r: _replace_in_file(
                r / ".github" / "workflows" / "ci.yml", "attest-build-provenance", "noop"
            ),
            lambda r: _g7_12_status(r, "G12"),
        ),
    ]


def _specs_red_team_posture() -> list[CanarySpec]:
    return [
        (
            "RT-G1",
            "Bypass shell=True check via subprocess.run(..., shell=1) and aliased os.system",
            lambda r: _write(
                r / "garden-cli.py",
                "import subprocess\ndef main() -> int:\n"
                "    subprocess.run(['echo'], shell=1)\n    return 0\n",
            ),
            lambda r: check_g1_ast_fitness(r).status,
        ),
        (
            "RT-G3",
            "Smuggle unpinned action inside .yaml workflow extension",
            lambda r: _write(
                r / ".github" / "workflows" / "sneaky.yaml",
                "jobs:\n  j:\n    steps:\n      - uses: 'actions/checkout@v4'\n",
            ),
            lambda r: check_g3_workflow_supply_chain(r).status,
        ),
        (
            "RT-G4",
            "Smuggle # mypy: ignore-errors and uppercase tracked secret.BAK",
            _inject_mypy_ignore_and_bak,
            lambda r: check_g4_ruff_s_and_c901(r).status,
        ),
        (
            "RT-G5",
            "Pad test suite with @unittest.skip and trivial assertTrue(True)",
            _inject_skip_padded_tests,
            lambda r: check_g5_guardrail_and_mutation(r).status,
        ),
    ]


def run_posture_canaries() -> list[CanaryCaseResult]:
    """Execute all 16 posture and Red-Team posture fault-injection canaries."""
    specs = _specs_g1_to_g6() + _specs_g7_to_g12() + _specs_red_team_posture()
    cases: list[CanaryCaseResult] = []
    for gate_id, desc, mutate, evaluate in specs:
        with tempfile.TemporaryDirectory() as tmp:
            repo = build_healthy_synthetic_repo(pathlib.Path(tmp))
            baseline_st = evaluate(repo)
            mutate(repo)
            mutated_st = evaluate(repo)
            killed = baseline_st == "PASS" and mutated_st == "FAIL"
            cases.append(CanaryCaseResult(gate_id, desc, killed, f"{baseline_st} -> {mutated_st}"))
    return cases


__all__ = [
    "build_healthy_synthetic_repo",
    "run_posture_canaries",
]
