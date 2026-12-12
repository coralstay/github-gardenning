# ---
# title: garden-gate-audit-checks-repo
# description: gate-audit 저장소·워크플로 방어 태세 검사기(G2·G3·G6·G7-G12)
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] 스택 큐레이션(G2), 워크플로 공급망 SHA 고정(G3), 커버리지 하한(G6), 패키징·
#   Pages·지속 보안·cron·CODEOWNERS·SLSA(G7-G12)를 코드 AST 검사기와 분리한다.
# [동작] 입력: 저장소 경로·coverage.json·타임아웃 → 처리: stack 어댑터 스캔 및
#   .github/workflows·보안 정책·pyproject.toml 점검 → 출력: GateCheck(G2·G3·G6·G7-G12).
# [확인] tests/test_gate_audit.py·28종 카나리아(G2/G3/G6-G12/RT-G3) 통과로 확인.
# [한계] 로컬 저장소 파일·워크플로 정의를 정적으로 검증하며 원격 실행 결과는 별도 조회한다.
"""Repository, stack curation, workflow supply-chain, coverage, and SLSA gates (G2, G3, G6-G12)."""

from __future__ import annotations

import pathlib
import re

from garden.gate_audit.checks_code import (
    get_toml_section,
    parse_pyproject_sections,
    read_text,
    strip_yaml_comments,
)
from garden.gate_audit.checks_khorikov import read_coverage_pct
from garden.gate_audit.models import GateCheck
from stack.adapters import GitWorkspaceScanner, MarkdownRationaleRepository
from stack.core import join_stack_report, parse_manifests
from stack.parsers import build_default_registry

_USES_RE = re.compile(
    r"""(?:^|\{|,)\s*-?\s*["']?uses["']?\s*:\s*["']?([^\s#,"'}]+)["']?""",
    re.M,
)
_SHA_PIN_RE = re.compile(
    r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)*@[0-9a-f]{40}$"
)


def check_g2_self_stack(garden_dir: pathlib.Path, timeout: float) -> GateCheck:
    """Check G2: 100% L2 curation across local stack entries."""
    try:
        registry = build_default_registry()
        scanner = GitWorkspaceScanner(garden_dir, None, registry, timeout=timeout)
        repos, manifests = scanner.scan()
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
        return GateCheck(
            "G2", "Self-Stack 100% Curation", ("SRC-10", "SRC-20"), "FAIL", "error", str(exc)
        )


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
        block = "\n".join(step_lines)
        if re.search(r"\bpersist-credentials\s*:\s*false\b", block, re.IGNORECASE):
            hardened += 1
    return (total, hardened)


def _scan_workflow_file(wf: pathlib.Path) -> tuple[int, int, int, int]:
    active = strip_yaml_comments(read_text(wf))
    refs = _USES_RE.findall(active)
    pinned = sum(1 for ref in refs if _SHA_PIN_RE.match(ref))
    ct, ch = _count_checkout_hardening(active)
    return (len(refs), pinned, ct, ch)


def check_g3_workflow_supply_chain(garden_dir: pathlib.Path) -> GateCheck:
    """Check G3: 100% 40-char SHA pinning, persist-credentials:false, zizmor/actionlint."""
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
    for wf in wf_files:
        tu, pu, ct, ch = _scan_workflow_file(wf)
        total_uses += tu
        pinned_uses += pu
        checkout_total += ct
        checkout_hardened += ch
    ci_active = strip_yaml_comments(read_text(wf_dir / "ci.yml"))
    has_tools = bool(re.search(r"\bzizmor\b", ci_active)) and bool(
        re.search(r"\bactionlint\b", ci_active)
    )
    ok = (
        total_uses > 0
        and pinned_uses == total_uses
        and checkout_hardened == checkout_total
        and has_tools
    )
    detail = (
        "100% 40-char SHA pins (*.yml/*.yaml), persist-credentials:false, zizmor & actionlint"
        if ok
        else "Unpinned action SHA, missing persist-credentials:false, or missing zizmor/actionlint"
    )
    metric = (
        f"sha={pinned_uses}/{total_uses}, "
        f"persist_false={checkout_hardened}/{checkout_total}"
    )
    return GateCheck(
        gate_id="G3",
        name="Workflow Supply-Chain Hardening",
        sources=("SRC-17", "SRC-19", "SRC-27"),
        status="PASS" if ok else "FAIL",
        metric=metric,
        detail=detail,
    )


def check_g6_coverage_floor(
    garden_dir: pathlib.Path,
    coverage_json: pathlib.Path | None,
) -> GateCheck:
    """Check G6: CI >=80% core coverage floor and optional measured coverage JSON."""
    ci_active = strip_yaml_comments(read_text(garden_dir / ".github" / "workflows" / "ci.yml"))
    has_floor = (
        "coverage run --source=garden,metrics,stack" in ci_active
        and "--fail-under=80" in ci_active
    )
    measured_pct, cov_err = read_coverage_pct(coverage_json)
    if cov_err is not None:
        return GateCheck(
            "G6",
            "Core Coverage Floor",
            ("SRC-06", "SRC-14"),
            "FAIL",
            cov_err,
            f"coverage error: {cov_err}",
        )
    ok = has_floor and (measured_pct is None or (80.0 <= measured_pct <= 100.0))
    metric = (
        f"measured={measured_pct}% (floor>=80%)" if measured_pct is not None else "ci_floor>=80%"
    )
    detail = (
        "coverage.py >=80% gate enforced in CI fast-gate"
        if ok
        else "Coverage floor missing or measured coverage below 80%"
    )
    return GateCheck(
        gate_id="G6",
        name="Core Coverage Floor",
        sources=("SRC-06", "SRC-14"),
        status="PASS" if ok else "FAIL",
        metric=metric,
        detail=detail,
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


def _check_g10_watch_cron_dependabot(
    ci_active: str,
    dep_active: str,
    ga_active: str,
) -> GateCheck:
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
        "ci.yml watches .github/**, daily gate-audit.yml cron & Dependabot",
    )


def _check_g11_ownership_and_ssot(codeowners: str, pr_tpl: str, gate_ref: str) -> GateCheck:
    ok = "* @" in codeowners and "## 1." in pr_tpl and "SRC-01" in gate_ref
    return GateCheck(
        "G11",
        "Ownership, PR Template & Reference SSOT",
        ("SRC-17", "SRC-24"),
        "PASS" if ok else "FAIL",
        "codeowners+pr_tpl+ref" if ok else "missing",
        "Non-empty CODEOWNERS, Why/How/Verify/Limit PR template, and CI_CD_GATE_REFERENCE.md",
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
    """Run packaging, Pages smoke, security, cron, ownership, and SLSA gates (G7-G12)."""
    wf_dir = garden_dir / ".github" / "workflows"
    ci_active = strip_yaml_comments(read_text(wf_dir / "ci.yml"))
    pages_active = strip_yaml_comments(read_text(wf_dir / "pages.yml"))
    sec_active = strip_yaml_comments(read_text(wf_dir / "security.yml"))
    ga_active = strip_yaml_comments(read_text(wf_dir / "gate-audit.yml"))
    dep_active = strip_yaml_comments(read_text(garden_dir / ".github" / "dependabot.yml"))
    parsed_toml = parse_pyproject_sections(read_text(garden_dir / "pyproject.toml"))
    proj_license = get_toml_section(parsed_toml, "project").get("license")
    sec_policy = read_text(garden_dir / ".github" / "SECURITY.md")
    codeowners = read_text(garden_dir / ".github" / "CODEOWNERS")
    pr_tpl = read_text(garden_dir / ".github" / "PULL_REQUEST_TEMPLATE.md")
    gate_ref = read_text(garden_dir / "ref" / "CI_CD_GATE_REFERENCE.md")
    return (
        _check_g7_package_smoke(ci_active, proj_license),
        _check_g8_pages_smoke(pages_active),
        _check_g9_continuous_security(sec_active, sec_policy),
        _check_g10_watch_cron_dependabot(ci_active, dep_active, ga_active),
        _check_g11_ownership_and_ssot(codeowners, pr_tpl, gate_ref),
        _check_g12_slsa_provenance(ci_active),
    )


__all__ = [
    "check_g2_self_stack",
    "check_g3_workflow_supply_chain",
    "check_g6_coverage_floor",
    "check_g7_to_g12",
]
