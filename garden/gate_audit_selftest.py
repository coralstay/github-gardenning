# ---
# title: garden-gate-audit-selftest
# description: Watch-the-Watchmen 28종 적대적 카나리아 변이 자가검증기 (G1-G12 + E1-E8 + Red-Team 6종 + Khorikov 2종 결함 주입 및 Kill 증명)
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] gate-audit 계측기 자체에 오타·파싱 결함·느슨한 판정·fail-open 버그가 생기면 가짜 녹색(False Green)이 숨는다.
#   감시자 자체를 매 CI마다 적대적 결함 주입으로 시험해야 탐지력을 보증할 수 있다.
# [동작] 입력: 격리 임시 저장소 픽스처 + 합성 커밋/워크플로/SARIF 이벤트 → 처리: G1-G12(12종) + E1-E8(8종) +
#   Red-Team 우회 카나리아(6종: RT-G1/RT-G3/RT-G4/RT-G5/RT-E4/RT-FO) + Khorikov 4대 기둥 붕괴(2종: KH-ZERO/KH-TRIV) 총 28종 결함을 주입하고
#   전 항목이 정상(PASS/HEALTHY)에서 결함(FAIL/BREACH/WATCH)으로 전이되는지 판정 → 출력: SelfTestReport(28/28 Kill, exit 0/1).
# [확인] `garden gate-audit --self-test --json`, tests/test_gate_audit.py 및 CI fast-gate(3.9/3.14) 실행으로 확인.
# [한계] 사전에 정의한 28종 결함 패턴의 탐지력을 검증하며, 미지의 신규 외부 API 스키마 변경은 원격 cron 장애 알림으로 보완한다.
"""Adversarial 28-fault canary self-test proving gate-audit itself catches every G1-G12, E1-E8, Red-Team, and Khorikov bypass."""

from __future__ import annotations

import json
import pathlib
import subprocess
import tempfile
from collections.abc import Callable
from dataclasses import asdict, dataclass
from typing import Any

from garden.gate_audit import (
    _check_g1_ast_fitness,
    _check_g2_self_stack,
    _check_g3_workflow_supply_chain,
    _check_g4_ruff_s_and_c901,
    _check_g5_guardrail_and_mutation,
    _check_g6_coverage_floor,
    _check_g7_to_g12,
    _parse_code_scanning_alerts,
)
from garden.gate_audit_core import (
    CommitEvent,
    GateCheck,
    RemoteTelemetry,
    WorkflowRunRecord,
    compute_escape_metrics,
    compute_khorikov_test_value,
    compute_remote_run_metrics,
    evaluate_gate_verdict,
)

SELF_TEST_SCHEMA_VERSION = "1.1.0"
_DUMMY_SHA = "a" * 40


@dataclass(frozen=True)
class CanaryCaseResult:
    """Outcome of one adversarial fault-injection canary against a gate or escape signal."""

    target_id: str
    fault_injected: str
    killed: bool
    observed: str


@dataclass(frozen=True)
class SelfTestReport:
    """Aggregated outcome of all 28 adversarial watch-the-watchmen canary checks."""

    schema_version: str
    verdict: str  # "PASS" | "FAIL"
    killed: int
    total: int
    cases: tuple[CanaryCaseResult, ...]

    def to_dict(self) -> dict[str, Any]:
        """Serialize SelfTestReport to canonical JSON-compatible dictionary."""
        return asdict(self)


def _write(path: pathlib.Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def _build_healthy_synthetic_repo(root: pathlib.Path) -> pathlib.Path:
    """Create a minimal synthetic repo that passes all 12 hardened posture gates G1..G12 cleanly."""
    _write(
        root / "pyproject.toml",
        '[build-system]\nrequires = ["setuptools>=77.0"]\n[project]\nname = "demo"\n'
        'license = "AGPL-3.0-only"\nrequires-python = ">=3.9"\ndependencies = []\n'
        '[tool.ruff.lint]\nselect = ["E", "S", "C901"]\nignore = ["D103"]\n'
        '[tool.ruff.lint.mccabe]\nmax-complexity = 20\n'
        '[tool.mypy]\ndisallow_untyped_defs = true\n',
    )
    _write(root / "garden-cli.py", "def main() -> int:\n    return 0\n")
    _write(root / "garden" / "__init__.py", "__version__ = '0.1.0'\n")
    _write(
        root / ".github" / "workflows" / "ci.yml",
        'on:\n  push:\n    paths:\n      - ".github/**"\n'
        "concurrency:\n  group: ci\n  cancel-in-progress: ${{ github.ref != 'refs/heads/main' }}\njobs:\n  s:\n    steps:\n"
        f"      - uses: actions/checkout@{_DUMMY_SHA} # v7\n        with:\n          persist-credentials: false\n"
        "      - run: python3 -m pip install --quiet ruff==0.17.7\n"
        "      - run: zizmor --persona pedantic .github/workflows && actionlint\n"
        "      - run: coverage run --source=garden,metrics,stack -m unittest && coverage report --fail-under=80\n"
        "  package-smoke:\n    steps:\n      - run: python3 -m build && pip install --no-deps dist/*.whl\n"
        "  slsa-attest:\n    if: github.event_name == 'push' && github.ref == 'refs/heads/main'\n"
        "    permissions:\n      attestations: write\n"
        f"    steps:\n      - uses: actions/attest-build-provenance@{_DUMMY_SHA} # v4\n",
    )
    _write(
        root / ".github" / "workflows" / "pages.yml",
        "jobs:\n  smoke-test:\n    permissions: {}\n    steps:\n"
        "      - run: curl -w '%{http_code}' https://example.org && ! grep /Users/ /tmp/x\n",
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
    _write(root / ".github" / "dependabot.yml", 'version: 2\nupdates:\n  - package-ecosystem: "github-actions"\n')
    _write(root / ".github" / "SECURITY.md", "Report via https://github.com/coralstay/demo/security/advisories/new\n")
    _write(root / ".github" / "CODEOWNERS", "* @coralstay\n")
    _write(root / ".github" / "PULL_REQUEST_TEMPLATE.md", "## 1. Why\n\n## 2. How\n")
    _write(root / "ref" / "CI_CD_GATE_REFERENCE.md", "# Ref\n- SRC-01\n")

    # Curate every component discovered in synthetic repo so G2 passes cleanly
    _write(
        root / "catalog" / "tech-stack" / "bundle.md",
        "---\ndoc_type: tech-stack\n"
        "purls: [pkg:asdf/python, pkg:pypi/setuptools, pkg:pypi/ruff, pkg:pypi/mypy, pkg:github/actions/checkout, "
        "pkg:github/actions/attest-build-provenance, pkg:github/ossf/scorecard-action, pkg:github/github/codeql-action]\n"
        "name: bundle\ntitle: bundle\ncategory: ci-tool\nradar_ring: adopt\nstatus: active\n"
        "docs_url: https://example.org\ngithub_url: https://github.com/coralstay/demo\n"
        "created_date: '2026-12-12'\nupdated_date: '2026-12-12'\n---\n# Bundle\n",
    )
    _write(root / "cov.json", json.dumps({"totals": {"percent_covered": 88.5}}))

    # Synthetic unittest.TestCase tests meeting >= 75 active tests, >= 500 non-trivial asserts, >= 4 mutation tests
    test_lines = ["import unittest\n\n\nclass CoreInvariantMutationSelfCheckTests(unittest.TestCase):\n"]
    for i in range(80):
        test_lines.append(f"    def test_{i}(self) -> None:\n        val = {i}\n")
        for j in range(7):
            test_lines.append(f"        self.assertEqual(val + {j}, {i + j})\n")
    _write(root / "tests" / "test_fitness_and_mutation.py", "".join(test_lines))
    return root


def _g7_12_status(root: pathlib.Path, gate_id: str) -> str:
    return next(c.status for c in _check_g7_to_g12(root) if c.gate_id == gate_id)


def _inject_tracked_uppercase_bak(root: pathlib.Path) -> None:
    subprocess.run(["git", "init", "-q", str(root)], check=True)
    _write(root / "secret.BAK", "leaked\n")
    subprocess.run(["git", "-C", str(root), "add", "secret.BAK"], check=True)


def _inject_mypy_ignore_and_bak(root: pathlib.Path) -> None:
    _write(root / "garden-cli.py", "# " + "mypy: ignore-errors\ndef main() -> int:\n    return 0\n")
    _inject_tracked_uppercase_bak(root)


def _run_posture_canaries() -> list[CanaryCaseResult]:
    cases: list[CanaryCaseResult] = []
    specs: list[tuple[str, str, Callable[[pathlib.Path], None], Callable[[pathlib.Path], str]]] = [
        (
            "G1",
            "Inject forbidden eval() call in garden-cli.py",
            lambda r: _write(r / "garden-cli.py", "def main() -> int:\n    return int(eval('0'))\n"),
            lambda r: _check_g1_ast_fitness(r).status,
        ),
        (
            "G2",
            "Add uncurated package `rogue-pkg` in ci.yml",
            lambda r: _write(
                r / ".github" / "workflows" / "ci.yml",
                (r / ".github" / "workflows" / "ci.yml")
                .read_text(encoding="utf-8")
                .replace("ruff==0.17.7", "ruff==0.17.7 rogue-pkg==1.0.0", 1),
            ),
            lambda r: _check_g2_self_stack(r, timeout=10.0).status,
        ),
        (
            "G3",
            "Replace 40-char SHA pin with mutable @v7 tag",
            lambda r: _write(
                r / ".github" / "workflows" / "ci.yml",
                (r / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8").replace(f"@{_DUMMY_SHA}", "@v7", 1),
            ),
            lambda r: _check_g3_workflow_supply_chain(r).status,
        ),
        (
            "G4",
            "Inject inline type-ignore suppression in production file",
            lambda r: _write(r / "garden-cli.py", "x = 1  # " + "type: ignore[misc]\n"),
            lambda r: _check_g4_ruff_s_and_c901(r).status,
        ),
        (
            "G5",
            "Delete tests below >=75 / >=500 floor",
            lambda r: _write(
                r / "tests" / "test_fitness_and_mutation.py",
                "import unittest\nclass T(unittest.TestCase):\n    def test_0(self): pass\n",
            ),
            lambda r: _check_g5_guardrail_and_mutation(r).status,
        ),
        (
            "G6",
            "Supply coverage.json with 61.0% (< 80% floor)",
            lambda r: _write(r / "cov.json", json.dumps({"totals": {"percent_covered": 61.0}})),
            lambda r: _check_g6_coverage_floor(r, r / "cov.json").status,
        ),
        (
            "G7",
            "Revert PEP 639 SPDX license string to deprecated table",
            lambda r: _write(
                r / "pyproject.toml",
                (r / "pyproject.toml")
                .read_text(encoding="utf-8")
                .replace('license = "AGPL-3.0-only"', 'license = { text = "AGPL-3.0-only" }'),
            ),
            lambda r: _g7_12_status(r, "G7"),
        ),
        (
            "G8",
            "Remove post-deploy smoke-test job from pages.yml",
            lambda r: _write(r / ".github" / "workflows" / "pages.yml", "jobs:\n  deploy:\n    steps: []\n"),
            lambda r: _g7_12_status(r, "G8"),
        ),
        (
            "G9",
            "Remove private advisory link from SECURITY.md",
            lambda r: _write(r / ".github" / "SECURITY.md", "# Security\nContact email.\n"),
            lambda r: _g7_12_status(r, "G9"),
        ),
        (
            "G10",
            "Remove concurrency guard from ci.yml",
            lambda r: _write(
                r / ".github" / "workflows" / "ci.yml",
                (r / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8").replace("concurrency:", "disabled:"),
            ),
            lambda r: _g7_12_status(r, "G10"),
        ),
        (
            "G11",
            "Delete .github/CODEOWNERS",
            lambda r: (r / ".github" / "CODEOWNERS").unlink(),
            lambda r: _g7_12_status(r, "G11"),
        ),
        (
            "G12",
            "Remove SLSA attest-build-provenance from ci.yml",
            lambda r: _write(
                r / ".github" / "workflows" / "ci.yml",
                (r / ".github" / "workflows" / "ci.yml")
                .read_text(encoding="utf-8")
                .replace("attest-build-provenance", "noop"),
            ),
            lambda r: _g7_12_status(r, "G12"),
        ),
        # Red-Team posture bypass canaries (closed-loop)
        (
            "RT-G1",
            "Bypass shell=True check via subprocess.run(..., shell=1) and aliased os.system",
            lambda r: _write(
                r / "garden-cli.py",
                "import subprocess\ndef main() -> int:\n    subprocess.run(['echo'], shell=1)\n    return 0\n",
            ),
            lambda r: _check_g1_ast_fitness(r).status,
        ),
        (
            "RT-G3",
            "Smuggle unpinned action inside .yaml workflow extension",
            lambda r: _write(
                r / ".github" / "workflows" / "sneaky.yaml",
                "jobs:\n  j:\n    steps:\n      - uses: 'actions/checkout@v4'\n",
            ),
            lambda r: _check_g3_workflow_supply_chain(r).status,
        ),
        (
            "RT-G4",
            "Smuggle # mypy: ignore-errors and uppercase tracked secret.BAK",
            _inject_mypy_ignore_and_bak,
            lambda r: _check_g4_ruff_s_and_c901(r).status,
        ),
        (
            "RT-G5",
            "Pad test suite with @unittest.skip and trivial assertTrue(True)",
            lambda r: _write(
                r / "tests" / "test_fitness_and_mutation.py",
                "import unittest\nclass CoreInvariantMutationSelfCheckTests(unittest.TestCase):\n"
                + "".join(
                    f"    @unittest.skip('pad')\n    def test_{i}(self) -> None:\n        self.assertTrue(True)\n"
                    for i in range(80)
                ),
            ),
            lambda r: _check_g5_guardrail_and_mutation(r).status,
        ),
    ]

    for gate_id, desc, mutate, evaluate in specs:
        with tempfile.TemporaryDirectory() as tmp:
            repo = _build_healthy_synthetic_repo(pathlib.Path(tmp))
            baseline_st = evaluate(repo)
            mutate(repo)
            mutated_st = evaluate(repo)
            killed = baseline_st == "PASS" and mutated_st == "FAIL"
            cases.append(CanaryCaseResult(gate_id, desc, killed, f"{baseline_st} -> {mutated_st}"))
    return cases


def _run_escape_canaries() -> list[CanaryCaseResult]:
    ok_check = (GateCheck("G1", "AST", ("SRC-05",), "PASS", "ok", "ok"),)
    offline = RemoteTelemetry("offline", 0, 0, None, 0, None, None, None, None, 0, None, None, "offline")
    clean_esc = compute_escape_metrics((CommitEvent("z1", "2026-12-12T00:00:00Z", "feat: ok", "G", ("tests/test_a.py",)),))
    healthy_live = RemoteTelemetry("live", 2, 0, 100.0, 0, None, 0, 0, 0, 2, 200, False, "live")
    base_live_v, _ = evaluate_gate_verdict(ok_check, clean_esc, healthy_live, ())
    cases: list[CanaryCaseResult] = []

    # E1: High Q_fix (>25%) triggers BREACH
    c_e1 = tuple(
        CommitEvent(f"a{i}", f"2026-12-12T0{i}:00:00Z", "fix: bug" if i < 2 else "feat: ok", "G", ("tests/test_a.py",))
        for i in range(6)
    )
    esc1 = compute_escape_metrics(c_e1)
    v1, _ = evaluate_gate_verdict(ok_check, esc1, offline, ())
    cases.append(
        CanaryCaseResult(
            "E1",
            "Inject Q_fix=33.3% (>25% alert)",
            v1 == "BREACH" and esc1.quality_status == "rework_alert",
            f"{esc1.quality_status} / {v1}",
        )
    )

    # E2: Open-loop fix without tests/test_*.py or .github/workflows/*.yml triggers WATCH and 0% closed-loop
    c_e2 = (
        CommitEvent("b1", "2026-12-12T01:00:00Z", "fix: symptom only", "G", ("garden/cli.py", "tests/README.md")),
        CommitEvent("b2", "2026-12-12T02:00:00Z", "feat: ok", "G", ("garden/cli.py",)),
    )
    esc2 = compute_escape_metrics(c_e2)
    v2, _ = evaluate_gate_verdict(ok_check, esc2, offline, ())
    cases.append(
        CanaryCaseResult(
            "E2",
            "Inject open-loop fix (no tests/test_*.py or workflow edit)",
            esc2.closed_loop_fix_rate_pct == 0.0 and v2 == "WATCH",
            f"closed={esc2.closed_loop_fix_rate_pct}% / {v2}",
        )
    )

    # E3: Gate config modification recorded in gate_change_commits
    c_e3 = (CommitEvent("c1", "2026-12-12T01:00:00Z", "chore: tweak ci", "G", (".github/workflows/ci.yml",)),)
    esc3 = compute_escape_metrics(c_e3)
    cases.append(
        CanaryCaseResult(
            "E3",
            "Inject .github/workflows/ci.yml edit",
            len(esc3.gate_change_commits) == 1,
            f"gate_changes={len(esc3.gate_change_commits)}",
        )
    )

    # E4: Unsigned commit triggers BREACH
    c_e4 = (CommitEvent("d1", "2026-12-12T01:00:00Z", "feat: unsigned", "N", ("garden/cli.py",)),)
    esc4 = compute_escape_metrics(c_e4)
    v4, _ = evaluate_gate_verdict(ok_check, esc4, offline, ())
    cases.append(
        CanaryCaseResult(
            "E4",
            "Inject unsigned commit (sig=N)",
            esc4.unsigned_commits == 1 and v4 == "BREACH",
            f"unsigned={esc4.unsigned_commits} / {v4}",
        )
    )

    # RT-E4: Tampered/bad signature (sig=B) MUST also trigger BREACH
    c_rte4 = (CommitEvent("d2", "2026-12-12T01:00:00Z", "feat: forged sig", "B", ("garden/cli.py",)),)
    esc_rte4 = compute_escape_metrics(c_rte4)
    v_rte4, _ = evaluate_gate_verdict(ok_check, esc_rte4, offline, ())
    cases.append(
        CanaryCaseResult(
            "RT-E4",
            "Inject bad/tampered commit signature (sig=B)",
            esc_rte4.unsigned_commits == 1 and v_rte4 == "BREACH",
            f"bad_sig={esc_rte4.unsigned_commits} / {v_rte4}",
        )
    )

    # E5: Failed run + recovery 15m later computes loud_breaches=1 & MTTR=15.0
    runs5 = (
        WorkflowRunRecord(1, "CI", "completed", "timed_out", 1, "2026-12-12T00:00:00Z", "2026-12-12T00:00:00Z", "s1"),
        WorkflowRunRecord(2, "CI", "completed", "success", 1, "2026-12-12T00:15:00Z", "2026-12-12T00:15:00Z", "s2"),
    )
    _, breaches5, _, _, mttr5, _ = compute_remote_run_metrics(runs5)
    cases.append(
        CanaryCaseResult(
            "E5",
            "Inject CI timed_out + 15m recovery",
            breaches5 == 1 and mttr5 == 15.0,
            f"breaches={breaches5}, mttr={mttr5}m",
        )
    )

    # E6: Route flaky rerun through compute_remote_run_metrics -> evaluate_gate_verdict
    runs6 = (
        WorkflowRunRecord(10, "CI", "completed", "success", 2, "2026-12-12T00:00:00Z", "2026-12-12T00:02:00Z", "s10"),
        WorkflowRunRecord(11, "CI", "completed", "success", 1, "2026-12-12T00:10:00Z", "2026-12-12T00:11:00Z", "s11"),
    )
    a6, b6, pr6, fl6, mt6, ok6 = compute_remote_run_metrics(runs6)
    rem6 = RemoteTelemetry("live", a6, b6, pr6, fl6, mt6, 0, 0, 0, ok6, 200, False, "live")
    v6, _ = evaluate_gate_verdict(ok_check, clean_esc, rem6, ())
    cases.append(
        CanaryCaseResult(
            "E6",
            "Inject flaky rerun (attempt=2) via run aggregator",
            base_live_v == "HEALTHY" and fl6 == 1 and v6 == "BREACH",
            f"{base_live_v} -> {v6} (flaky={fl6})",
        )
    )

    # E7: Route paginated CodeQL alert JSON through _parse_code_scanning_alerts -> evaluate_gate_verdict
    raw_alerts = json.dumps(
        [
            [{"tool": {"name": "CodeQL"}, "rule": {"security_severity_level": "high", "severity": "error"}}],
            [{"tool": {"name": "Scorecard"}, "rule": {"severity": "warning"}}],
        ]
    )
    cq_open, cq_high, sc_open = _parse_code_scanning_alerts(raw_alerts)
    rem7 = RemoteTelemetry("live", 2, 0, 100.0, 0, None, cq_open, cq_high, sc_open, 2, 200, False, "live")
    v7, _ = evaluate_gate_verdict(ok_check, clean_esc, rem7, ())
    cases.append(
        CanaryCaseResult(
            "E7",
            "Inject paginated CodeQL high alert via SARIF parser",
            base_live_v == "HEALTHY" and cq_high == 1 and sc_open == 1 and v7 == "BREACH",
            f"{base_live_v} -> {v7} (codeql_high={cq_high})",
        )
    )

    # E8: Live Pages HTTP 503 + /Users/ leak triggers BREACH with >= 2 findings
    rem8 = RemoteTelemetry("live", 2, 0, 100.0, 0, None, 0, 0, 0, 2, 503, True, "live")
    v8, f8 = evaluate_gate_verdict(ok_check, clean_esc, rem8, ())
    cases.append(
        CanaryCaseResult(
            "E8",
            "Inject Pages HTTP 503 + /Users/ leak",
            base_live_v == "HEALTHY" and v8 == "BREACH" and len(f8) >= 2,
            f"{base_live_v} -> {v8} (findings={len(f8)})",
        )
    )

    # RT-FO: Fail-closed verification when --online remote probes fail/return None/unavailable
    rem_unavail = RemoteTelemetry("unavailable", 0, 0, None, 0, None, None, None, None, 0, None, None, "API outage")
    rem_null_pages = RemoteTelemetry("live", 2, 0, 100.0, 0, None, 0, 0, 0, 2, None, None, "TLS timeout")
    rem_null_sec = RemoteTelemetry("live", 2, 0, 100.0, 0, None, None, None, None, 2, 200, False, "403 forbidden")
    v_u, _ = evaluate_gate_verdict(ok_check, clean_esc, rem_unavail, ())
    v_p, _ = evaluate_gate_verdict(ok_check, clean_esc, rem_null_pages, ())
    v_s, _ = evaluate_gate_verdict(ok_check, clean_esc, rem_null_sec, ())
    cases.append(
        CanaryCaseResult(
            "RT-FO",
            "Verify --online fails closed on unavailable API / None Pages / None CodeQL",
            base_live_v == "HEALTHY" and v_u == "BREACH" and v_p == "BREACH" and v_s == "BREACH",
            f"unavail={v_u}, null_pages={v_p}, null_codeql={v_s}",
        )
    )

    # KH-ZERO: Khorikov Ch.4 §4.4.1 zero-pillar kill rule — 100% brittle mock tests collapse R_ref=0 -> V_test=0 -> BREACH
    tv_ok = compute_khorikov_test_value(
        active_tests=90,
        real_asserts=650,
        skipped_tests=0,
        mutation_tests=4,
        brittle_tests=0,
        avg_test_lines=35.0,
        coverage_pct=85.0,
        coverage_floor_active=True,
        fast_deep_split_active=True,
        fast_gate_timeout_min=5,
        flaky_reruns=0,
        noqa_count=2,
        type_ignore_count=0,
        zero_deps=True,
    )
    tv_brittle = compute_khorikov_test_value(
        active_tests=90,
        real_asserts=650,
        skipped_tests=0,
        mutation_tests=4,
        brittle_tests=90,
        avg_test_lines=35.0,
        coverage_pct=85.0,
        coverage_floor_active=True,
        fast_deep_split_active=True,
        fast_gate_timeout_min=5,
        flaky_reruns=0,
        noqa_count=2,
        type_ignore_count=0,
        zero_deps=True,
    )
    v_kh_ok, _ = evaluate_gate_verdict(ok_check, clean_esc, offline, (), test_value=tv_ok)
    v_kh_brittle, _ = evaluate_gate_verdict(ok_check, clean_esc, offline, (), test_value=tv_brittle)
    cases.append(
        CanaryCaseResult(
            "KH-ZERO",
            "Inject 100% brittle mock-coupled tests (R_ref=0 -> V_test=0)",
            v_kh_ok == "HEALTHY" and tv_brittle.value == 0.0 and v_kh_brittle == "BREACH",
            f"{v_kh_ok}({tv_ok.value}) -> {v_kh_brittle}({tv_brittle.value})",
        )
    )

    # KH-TRIV: Khorikov trivial tests (0 mutation kill / 0 real regression protection -> P_reg=0 -> V_test=0 -> BREACH)
    tv_triv = compute_khorikov_test_value(
        active_tests=90,
        real_asserts=650,
        skipped_tests=0,
        mutation_tests=0,
        brittle_tests=0,
        avg_test_lines=10.0,
        coverage_pct=95.0,
        coverage_floor_active=True,
        fast_deep_split_active=True,
        fast_gate_timeout_min=5,
        flaky_reruns=0,
        noqa_count=0,
        type_ignore_count=0,
        zero_deps=True,
    )
    v_kh_triv, _ = evaluate_gate_verdict(ok_check, clean_esc, offline, (), test_value=tv_triv)
    cases.append(
        CanaryCaseResult(
            "KH-TRIV",
            "Inject trivial tests with 0 mutation protection (P_reg=0 -> V_test=0)",
            v_kh_ok == "HEALTHY" and tv_triv.value == 0.0 and v_kh_triv == "BREACH",
            f"{v_kh_ok}({tv_ok.value}) -> {v_kh_triv}({tv_triv.value})",
        )
    )

    return cases


def run_gate_audit_self_test() -> SelfTestReport:
    """Execute all 26 adversarial watch-the-watchmen canary injections and verify 100% kill rate."""
    all_cases = tuple(_run_posture_canaries() + _run_escape_canaries())
    killed = sum(1 for c in all_cases if c.killed)
    total = len(all_cases)
    return SelfTestReport(
        schema_version=SELF_TEST_SCHEMA_VERSION,
        verdict="PASS" if killed == total else "FAIL",
        killed=killed,
        total=total,
        cases=all_cases,
    )


def render_self_test_markdown(report: SelfTestReport) -> str:
    """Render 28-fault canary self-test report as concise Markdown."""
    lines = [
        f"# `garden gate-audit --self-test` (`{report.verdict}` · `{report.killed}/{report.total}` Killed)",
        "",
        "| Target | Injected Fault | Killed | Observed |",
        "| :---: | :--- | :---: | :--- |",
    ]
    for c in report.cases:
        lines.append(f"| `{c.target_id}` | {c.fault_injected} | `{'KILL' if c.killed else 'SURVIVED'}` | `{c.observed}` |")
    return "\n".join(lines) + "\n"


def render_self_test_json(report: SelfTestReport) -> str:
    """Render SelfTestReport as canonical sorted JSON."""
    return json.dumps(report.to_dict(), ensure_ascii=False, indent=2, sort_keys=True) + "\n"
