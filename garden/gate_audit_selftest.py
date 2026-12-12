# ---
# title: garden-gate-audit-selftest
# description: Watch-the-Watchmen 20종 적대적 카나리아 변이 자가검증기 (G1-G12 + E1-E8 전 항목 결함 주입 및 Kill 증명)
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] gate-audit 계측기 자체에 오타·파싱 결함·느슨한 판정 버그가 생기면 가짜 녹색(False Green)이 숨는다.
#   감시자 자체를 매 CI마다 적대적 결함 주입으로 시험해야 탐지력을 보증할 수 있다.
# [동작] 입력: 격리 임시 저장소 픽스처 + 합성 커밋/워크플로 이벤트 → 처리: G1-G12 각 1종(12개) + E1-E8 각 1종(8개)
#   총 20종 적대적 결함을 주입하고 전 항목이 FAIL/BREACH/WATCH로 잡히는지 판정 → 출력: SelfTestReport(20/20 Kill, exit 0/1).
# [확인] `garden gate-audit --self-test --json`, tests/test_gate_audit.py 및 CI fast-gate(3.9/3.14) 실행으로 확인.
# [한계] 사전에 정의한 20종 결함 패턴의 탐지력을 검증하며, 미지의 신규 외부 API 스키마 변경은 원격 cron 장애 알림으로 보완한다.
"""Adversarial 20-fault canary self-test proving gate-audit itself catches every G1-G12 and E1-E8 failure."""

from __future__ import annotations

import json
import pathlib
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
)
from garden.gate_audit_core import (
    CommitEvent,
    GateCheck,
    RemoteTelemetry,
    WorkflowRunRecord,
    compute_escape_metrics,
    compute_remote_run_metrics,
    evaluate_gate_verdict,
)

SELF_TEST_SCHEMA_VERSION = "1.0.0"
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
    """Aggregated outcome of all 20 adversarial watch-the-watchmen canary checks."""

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
    """Create a minimal synthetic repo that passes all 12 posture gates G1..G12 cleanly."""
    _write(
        root / "pyproject.toml",
        '[build-system]\nrequires = ["setuptools>=77.0"]\n[project]\nname = "demo"\n'
        'license = "AGPL-3.0-only"\nrequires-python = ">=3.9"\ndependencies = []\n'
        '[tool.ruff.lint]\nselect = ["E", "S", "C901"]\n[tool.ruff.lint.mccabe]\nmax-complexity = 20\n',
    )
    _write(root / "garden-cli.py", "def main() -> int:\n    return 0\n")
    _write(root / "garden" / "__init__.py", "__version__ = '0.1.0'\n")
    _write(
        root / ".github" / "workflows" / "ci.yml",
        "on:\n  push:\n    paths:\n      - \".github/workflows/**\"\n"
        "concurrency:\n  group: ci\n  cancel-in-progress: true\njobs:\n  s:\n    steps:\n"
        f"      - uses: actions/checkout@{_DUMMY_SHA} # v7\n        with:\n          persist-credentials: false\n"
        "      - run: python3 -m pip install --quiet ruff\n"
        "      - run: zizmor .github/workflows && actionlint .github/workflows/*.yml\n"
        "      - run: coverage run -m unittest && coverage report --fail-under=80\n"
        "  package-smoke:\n    steps:\n      - run: python3 -m build && pip install --no-deps dist/*.whl\n"
        "  slsa-attest:\n    if: github.ref == 'refs/heads/main'\n    permissions:\n      attestations: write\n"
        f"    steps:\n      - uses: actions/attest-build-provenance@{_DUMMY_SHA} # v4\n",
    )
    _write(
        root / ".github" / "workflows" / "pages.yml",
        "jobs:\n  smoke-test:\n    permissions: {}\n    steps:\n      - run: curl -w '%{http_code}' https://example.org\n",
    )
    _write(
        root / ".github" / "workflows" / "security.yml",
        "on:\n  schedule:\n    - cron: '30 1 * * 1'\njobs:\n  sec:\n    steps:\n"
        f"      - uses: ossf/scorecard-action@{_DUMMY_SHA} # v2\n"
        f"      - uses: github/codeql-action/analyze@{_DUMMY_SHA} # v4\n",
    )
    _write(root / ".github" / "dependabot.yml", 'version: 2\nupdates:\n  - package-ecosystem: "github-actions"\n')
    _write(root / ".github" / "SECURITY.md", "Report via https://github.com/coralstay/demo/security/advisories/new\n")
    _write(root / ".github" / "CODEOWNERS", "* @coralstay\n")
    _write(root / ".github" / "PULL_REQUEST_TEMPLATE.md", "## Why\n")
    _write(root / "ref" / "CI_CD_GATE_REFERENCE.md", "# Ref\n")

    # Curate every component discovered in synthetic repo so G2 passes cleanly
    _write(
        root / "catalog" / "tech-stack" / "bundle.md",
        "---\ndoc_type: tech-stack\n"
        "purls: [pkg:asdf/python, pkg:pypi/setuptools, pkg:pypi/ruff, pkg:github/actions/checkout, "
        "pkg:github/actions/attest-build-provenance, pkg:github/ossf/scorecard-action, pkg:github/github/codeql-action]\n"
        "name: bundle\ntitle: bundle\ncategory: ci-tool\nradar_ring: adopt\nstatus: active\n"
        "docs_url: https://example.org\ngithub_url: https://github.com/coralstay/demo\n"
        "created_date: '2026-12-12'\nupdated_date: '2026-12-12'\n---\n# Bundle\n",
    )

    # Synthetic tests meeting >= 75 test funcs, >= 500 assert calls, and mutation class marker
    test_lines = ["class CoreInvariantMutationSelfCheckTests:\n"]
    for i in range(80):
        test_lines.append(f"    def test_{i}(self) -> None:\n")
        for _ in range(7):
            test_lines.append("        self.assertTrue(True)\n")
    _write(root / "tests" / "test_fitness_and_mutation.py", "".join(test_lines))
    return root


def _g7_12_status(root: pathlib.Path, gate_id: str) -> str:
    return next(c.status for c in _check_g7_to_g12(root) if c.gate_id == gate_id)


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
                (r / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8").replace("ruff", "ruff rogue-pkg", 1),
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
            lambda r: _write(r / "tests" / "test_fitness_and_mutation.py", "class T:\n    def test_0(self): pass\n"),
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
                (r / "pyproject.toml").read_text(encoding="utf-8").replace('license = "AGPL-3.0-only"', 'license = { text = "AGPL-3.0-only" }'),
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
                (r / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8").replace("attest-build-provenance", "noop"),
            ),
            lambda r: _g7_12_status(r, "G12"),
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
    cases: list[CanaryCaseResult] = []

    # E1: High Q_fix (>25%) triggers BREACH
    c_e1 = tuple(
        CommitEvent(f"a{i}", f"2026-12-12T0{i}:00:00Z", "fix: bug" if i < 2 else "feat: ok", "G", ("tests/t.py",))
        for i in range(6)
    )
    esc1 = compute_escape_metrics(c_e1)
    v1, _ = evaluate_gate_verdict(ok_check, esc1, offline, ())
    cases.append(CanaryCaseResult("E1", "Inject Q_fix=33.3% (>25% alert)", v1 == "BREACH" and esc1.quality_status == "rework_alert", f"{esc1.quality_status} / {v1}"))

    # E2: Open-loop fix without tests/ or .github/ triggers WATCH and 0% closed-loop
    c_e2 = (
        CommitEvent("b1", "2026-12-12T01:00:00Z", "fix: symptom only", "G", ("garden/cli.py",)),
        CommitEvent("b2", "2026-12-12T02:00:00Z", "feat: ok", "G", ("garden/cli.py",)),
    )
    esc2 = compute_escape_metrics(c_e2)
    v2, _ = evaluate_gate_verdict(ok_check, esc2, offline, ())
    cases.append(CanaryCaseResult("E2", "Inject open-loop fix (no tests/.github)", esc2.closed_loop_fix_rate_pct == 0.0 and v2 == "WATCH", f"closed={esc2.closed_loop_fix_rate_pct}% / {v2}"))

    # E3: Gate config modification recorded in gate_change_commits
    c_e3 = (CommitEvent("c1", "2026-12-12T01:00:00Z", "chore: tweak ci", "G", (".github/workflows/ci.yml",)),)
    esc3 = compute_escape_metrics(c_e3)
    cases.append(CanaryCaseResult("E3", "Inject .github/workflows/ci.yml edit", len(esc3.gate_change_commits) == 1, f"gate_changes={len(esc3.gate_change_commits)}"))

    # E4: Unsigned commit triggers BREACH
    c_e4 = (CommitEvent("d1", "2026-12-12T01:00:00Z", "feat: unsigned", "N", ("garden/cli.py",)),)
    esc4 = compute_escape_metrics(c_e4)
    v4, _ = evaluate_gate_verdict(ok_check, esc4, offline, ())
    cases.append(CanaryCaseResult("E4", "Inject unsigned commit (sig=N)", esc4.unsigned_commits == 1 and v4 == "BREACH", f"unsigned={esc4.unsigned_commits} / {v4}"))

    # E5: Failed run + recovery 15m later computes loud_breaches=1 & MTTR=15.0
    runs5 = (
        WorkflowRunRecord(1, "CI", "completed", "failure", 1, "2026-12-12T00:00:00Z", "2026-12-12T00:00:00Z", "s1"),
        WorkflowRunRecord(2, "CI", "completed", "success", 1, "2026-12-12T00:15:00Z", "2026-12-12T00:15:00Z", "s2"),
    )
    _, breaches5, _, _, mttr5, _ = compute_remote_run_metrics(runs5)
    cases.append(CanaryCaseResult("E5", "Inject CI failure + 15m recovery", breaches5 == 1 and mttr5 == 15.0, f"breaches={breaches5}, mttr={mttr5}m"))

    clean_esc = compute_escape_metrics((CommitEvent("z1", "2026-12-12T00:00:00Z", "feat: ok", "G", ("tests/t.py",)),))

    # E6: Flaky rerun (attempt=2) triggers BREACH
    rem6 = RemoteTelemetry("live", 2, 0, 100.0, 1, None, 0, 0, 0, 2, 200, False, "live")
    v6, _ = evaluate_gate_verdict(ok_check, clean_esc, rem6, ())
    cases.append(CanaryCaseResult("E6", "Inject flaky rerun (attempt > 1)", v6 == "BREACH", f"flaky=1 / {v6}"))

    # E7: Open high CodeQL alert triggers BREACH
    rem7 = RemoteTelemetry("live", 2, 0, 100.0, 0, None, 1, 1, 0, 2, 200, False, "live")
    v7, _ = evaluate_gate_verdict(ok_check, clean_esc, rem7, ())
    cases.append(CanaryCaseResult("E7", "Inject open high CodeQL alert", v7 == "BREACH", f"codeql_high=1 / {v7}"))

    # E8: Live Pages HTTP 503 + /Users/ leak triggers BREACH with 2 findings
    rem8 = RemoteTelemetry("live", 2, 0, 100.0, 0, None, 0, 0, 0, 2, 503, True, "live")
    v8, f8 = evaluate_gate_verdict(ok_check, clean_esc, rem8, ())
    cases.append(CanaryCaseResult("E8", "Inject Pages HTTP 503 + /Users/ leak", v8 == "BREACH" and len(f8) >= 2, f"findings={len(f8)} / {v8}"))

    return cases


def run_gate_audit_self_test() -> SelfTestReport:
    """Execute all 20 adversarial watch-the-watchmen canary injections and verify 100% kill rate."""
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
    """Render 20-fault canary self-test report as concise Markdown."""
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
