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
#   ① G1-G12 로컬 태세 검사 ② git log 기반 E1-E4 누출 계측 ③ 선택적 gh API·Pages HTTPS 프로브(E5-E8) ·
#   로컬 린터/보안 도구 실행 → 출력: 불변 GateAuditReport.
# [확인] tests/test_gate_audit.py 단위/통합 테스트, CI fast-gate 실행, `--online --with-tools` 실측으로 확인.
# [한계] 기본 오프라인 모드는 원격 GitHub 실행 이력(MTTR·Flaky·CodeQL)을 건너뛰며 `--online` 시에만 `gh` API를 호출한다.
"""Imperative-shell orchestrator for measurable CI/CD gate posture (G1-G12) and escape telemetry (E1-E8)."""

from __future__ import annotations

import ast
import datetime
import http.client
import json
import os
import pathlib
import re
import shutil
import ssl
import subprocess
import urllib.parse
from collections.abc import Sequence

from garden.gate_audit_core import (
    GATE_AUDIT_SCHEMA_VERSION,
    CommitEvent,
    GateAuditReport,
    GateCheck,
    RemoteTelemetry,
    ToolProbeResult,
    WorkflowRunRecord,
    compute_escape_metrics,
    compute_remote_run_metrics,
    evaluate_gate_verdict,
)
from stack.adapters import GitWorkspaceScanner, MarkdownRationaleRepository
from stack.core import join_stack_report, parse_manifests
from stack.parsers import build_default_registry

_USES_RE = re.compile(r"^\s*uses:\s*([^\s#]+)", re.M)
_SHA_PIN_RE = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)*@[0-9a-f]{40}$")
_GH_SLUG_RE = re.compile(r"github\.com[:/]([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+?)(?:\.git)?$")
_USERS_PATH_RE = re.compile(r"/Users/[A-Za-z0-9._-]+")
_MAX_COMPLEXITY_RE = re.compile(r"max-complexity\s*=\s*(\d+)")
_SPDX_LICENSE_RE = re.compile(r'^\s*license\s*=\s*"[^"]+"', re.M)

_FORBIDDEN_BUILTINS = frozenset({"eval", "exec", "compile", "__import__"})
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


def _check_g1_ast_fitness(garden_dir: pathlib.Path) -> GateCheck:
    fitness_file = garden_dir / "tests" / "test_fitness_and_mutation.py"
    pyproject = _read_text(garden_dir / "pyproject.toml")
    zero_deps = "dependencies = []" in pyproject
    violations = 0
    for py_path in _iter_prod_py(garden_dir):
        try:
            tree = ast.parse(_read_text(py_path), filename=str(py_path))
        except SyntaxError:
            violations += 1
            continue
        for node in ast.walk(tree):
            if not isinstance(node, ast.Call):
                continue
            if isinstance(node.func, ast.Name) and node.func.id in _FORBIDDEN_BUILTINS:
                violations += 1
            for kw in node.keywords:
                if kw.arg == "shell" and isinstance(kw.value, ast.Constant) and kw.value.value is True:
                    violations += 1
    ok = fitness_file.is_file() and zero_deps and violations == 0
    return GateCheck(
        gate_id="G1",
        name="AST Architecture Fitness",
        sources=("SRC-05", "SRC-23"),
        status="PASS" if ok else "FAIL",
        metric=f"zero_deps={zero_deps}, dangerous_calls={violations}",
        detail="Pure core isolation, dependencies=[], and zero eval/exec/shell=True"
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
    wf_files = sorted(wf_dir.glob("*.yml")) if wf_dir.is_dir() else []
    total_uses = 0
    pinned_uses = 0
    checkout_total = 0
    checkout_hardened = 0
    ci_text = _read_text(wf_dir / "ci.yml")
    for wf in wf_files:
        txt = _read_text(wf)
        for ref in _USES_RE.findall(txt):
            total_uses += 1
            if _SHA_PIN_RE.match(ref):
                pinned_uses += 1
        lines = txt.splitlines()
        for idx, line in enumerate(lines):
            if "actions/checkout@" in line:
                checkout_total += 1
                window = "\n".join(lines[idx : idx + 5])
                if "persist-credentials: false" in window:
                    checkout_hardened += 1
    has_tools = "zizmor " in ci_text and "actionlint " in ci_text
    ok = total_uses > 0 and pinned_uses == total_uses and checkout_hardened == checkout_total and has_tools
    return GateCheck(
        gate_id="G3",
        name="Workflow Supply-Chain Hardening",
        sources=("SRC-17", "SRC-19", "SRC-27"),
        status="PASS" if ok else "FAIL",
        metric=f"sha={pinned_uses}/{total_uses}, persist_false={checkout_hardened}/{checkout_total}",
        detail="100% 40-char SHA pins, persist-credentials:false, zizmor & actionlint wired"
        if ok
        else "Unpinned action SHA, missing persist-credentials:false, or missing zizmor/actionlint",
    )


def _check_g4_ruff_s_and_c901(garden_dir: pathlib.Path) -> GateCheck:
    pyproject = _read_text(garden_dir / "pyproject.toml")
    has_s = '"S"' in pyproject
    has_c901 = '"C901"' in pyproject
    m_cc = _MAX_COMPLEXITY_RE.search(pyproject)
    max_cc = int(m_cc.group(1)) if m_cc else 999
    noqa = 0
    type_ignore = 0
    all_py = _iter_prod_py(garden_dir) + sorted((garden_dir / "tests").rglob("*.py"))
    for p in all_py:
        txt = _read_text(p)
        noqa += len(re.findall(r"#\s*noqa\b", txt))
        type_ignore += len(re.findall(r"#\s*type:\s*ignore\b", txt))
    rc_bak, out_bak, _ = _run_cmd(["git", "ls-files", "*.bak"], cwd=garden_dir)
    bak_count = len([ln for ln in out_bak.splitlines() if ln.strip()]) if rc_bak == 0 else 0
    ok = has_s and has_c901 and max_cc <= 20 and noqa <= 6 and type_ignore == 0 and bak_count == 0
    return GateCheck(
        gate_id="G4",
        name="Bandit (S) & McCabe (C901) Static Gate",
        sources=("SRC-01", "SRC-03", "SRC-18"),
        status="PASS" if ok else "FAIL",
        metric=f"C901<={max_cc}, noqa={noqa}, type_ignore={type_ignore}, bak={bak_count}",
        detail="Bandit S + C901<=20 enabled with zero type-ignore suppressions and zero tracked .bak"
        if ok
        else "Security/complexity config weakened or suppression ceiling breached",
    )


def _check_g5_guardrail_and_mutation(garden_dir: pathlib.Path) -> GateCheck:
    tests_dir = garden_dir / "tests"
    test_funcs = 0
    assert_calls = 0
    if tests_dir.is_dir():
        for p in sorted(tests_dir.glob("test_*.py")):
            txt = _read_text(p)
            test_funcs += len(re.findall(r"^\s+def test_", txt, re.M))
            assert_calls += len(re.findall(r"\bself\.assert[A-Za-z0-9_]*\(", txt))
    mut_txt = _read_text(tests_dir / "test_fitness_and_mutation.py")
    has_mutation = "CoreInvariantMutationSelfCheckTests" in mut_txt
    density = round(assert_calls / test_funcs, 1) if test_funcs > 0 else 0.0
    ok = test_funcs >= 75 and assert_calls >= 500 and has_mutation
    return GateCheck(
        gate_id="G5",
        name="Anti-Reward-Hacking & Mutation Check",
        sources=("SRC-13", "SRC-14", "SRC-16"),
        status="PASS" if ok else "FAIL",
        metric=f"tests={test_funcs}, asserts={assert_calls} ({density}/test)",
        detail="Floors (>=75 tests, >=500 asserts) and in-memory mutation kill checks active"
        if ok
        else "Test/assertion floor breached or mutation self-check missing",
    )


def _check_g6_coverage_floor(garden_dir: pathlib.Path, coverage_json: pathlib.Path | None) -> GateCheck:
    ci_text = _read_text(garden_dir / ".github" / "workflows" / "ci.yml")
    has_floor = "coverage run" in ci_text and "--fail-under=80" in ci_text
    measured_pct: float | None = None
    if coverage_json is not None and coverage_json.is_file():
        try:
            data = json.loads(coverage_json.read_text(encoding="utf-8"))
            raw_pct = data.get("totals", {}).get("percent_covered")
            if isinstance(raw_pct, (int, float)):
                measured_pct = round(float(raw_pct), 1)
        except (OSError, json.JSONDecodeError, AttributeError):
            measured_pct = None
    ok = has_floor and (measured_pct is None or measured_pct >= 80.0)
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
    ci_text = _read_text(garden_dir / ".github" / "workflows" / "ci.yml")
    pages_text = _read_text(garden_dir / ".github" / "workflows" / "pages.yml")
    sec_text = _read_text(garden_dir / ".github" / "workflows" / "security.yml")
    dep_text = _read_text(garden_dir / ".github" / "dependabot.yml")
    pyproject = _read_text(garden_dir / "pyproject.toml")
    sec_policy = _read_text(garden_dir / ".github" / "SECURITY.md")

    g7_ok = (
        "package-smoke:" in ci_text
        and "python3 -m build" in ci_text
        and "--no-deps" in ci_text
        and bool(_SPDX_LICENSE_RE.search(pyproject))
    )
    g8_ok = "smoke-test:" in pages_text and "permissions: {}" in pages_text and "http_code" in pages_text
    g9_ok = (
        "schedule:" in sec_text
        and "ossf/scorecard-action@" in sec_text
        and "github/codeql-action/analyze@" in sec_text
        and "advisories/new" in sec_policy
    )
    g10_ok = (
        ".github/workflows/**" in ci_text
        and "concurrency:" in ci_text
        and "cancel-in-progress: true" in ci_text
        and 'package-ecosystem: "github-actions"' in dep_text
    )
    g11_ok = (
        (garden_dir / ".github" / "CODEOWNERS").is_file()
        and (garden_dir / ".github" / "PULL_REQUEST_TEMPLATE.md").is_file()
        and (garden_dir / "ref" / "CI_CD_GATE_REFERENCE.md").is_file()
    )
    g12_ok = (
        "slsa-attest:" in ci_text
        and "actions/attest-build-provenance@" in ci_text
        and "attestations: write" in ci_text
        and "github.ref == 'refs/heads/main'" in ci_text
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
            "Weekly + push OpenSSF Scorecard, CodeQL Python SAST & SECURITY.md advisory policy",
        ),
        GateCheck(
            "G10",
            "Workflow Watch, Concurrency & Dependabot",
            ("SRC-26", "SRC-27"),
            "PASS" if g10_ok else "FAIL",
            "paths+concurrency+dependabot" if g10_ok else "missing",
            "ci.yml watches .github/workflows/** with cancel-in-progress & weekly Dependabot SHAs",
        ),
        GateCheck(
            "G11",
            "Ownership, PR Template & Reference SSOT",
            ("SRC-17", "SRC-24"),
            "PASS" if g11_ok else "FAIL",
            "codeowners+pr_tpl+ref" if g11_ok else "missing",
            "CODEOWNERS, Why/How/Verify/Limit PR template, and ref/CI_CD_GATE_REFERENCE.md present",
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
    git_prefix: list[str] = ["git"]
    rc_sig_cfg, out_sig_cfg, _ = _run_cmd(
        ["git", "config", "--get", "gpg.ssh.allowedSignersFile"],
        cwd=garden_dir,
        timeout=timeout,
    )
    if rc_sig_cfg != 0 or not out_sig_cfg.strip():
        # Clean CI runners lack gpg.ssh.allowedSignersFile; without a fallback path git reports %G?=N even for SSH-signed commits.
        git_prefix.extend(["-c", f"gpg.ssh.allowedSignersFile={os.devnull}"])

    cmd = [*git_prefix, "log", "--date=iso-strict", "--format=COMMIT%x1f%H%x1f%aI%x1f%G?%x1f%s", "--name-only"]
    if as_of is not None:
        cutoff = as_of - datetime.timedelta(days=window_days)
        cmd.extend(["--since", cutoff.isoformat(), "--until", as_of.isoformat()])
        anchor_str = as_of.strftime("%Y-%m-%d %H:%M %z")
    else:
        rc_head, out_head, _ = _run_cmd(["git", "log", "-1", "--format=%aI"], cwd=garden_dir, timeout=timeout)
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
        return ([], anchor_str)

    events: list[CommitEvent] = []
    cur_header: tuple[str, str, str, str] | None = None
    cur_files: list[str] = []

    for raw in out.splitlines():
        if raw.startswith("COMMIT\x1f"):
            if cur_header is not None:
                events.append(CommitEvent(*cur_header, tuple(cur_files)))
            parts = raw.split("\x1f", 4)
            if len(parts) == 5:
                cur_header = (parts[1], parts[2], parts[4], parts[3])
                cur_files = []
            else:
                cur_header = None
                cur_files = []
        elif raw.strip() and cur_header is not None:
            cur_files.append(raw.strip())

    if cur_header is not None:
        events.append(CommitEvent(*cur_header, tuple(cur_files)))
    return (events, anchor_str)


def _read_baseline_pillars(snapshot_path: pathlib.Path | None) -> tuple[float | None, float | None, tuple[str, ...], str]:
    if snapshot_path is None or not snapshot_path.is_file():
        return (None, None, (), "unavailable")
    try:
        raw = json.loads(snapshot_path.read_text(encoding="utf-8"))
        snap = raw.get("snapshot", raw) if isinstance(raw, dict) else {}
        hooks = snap.get("hook_metrics") or snap.get("hooks") or {} if isinstance(snap, dict) else {}
        ebpf = snap.get("ebpf_metrics") or snap.get("ebpf") or {} if isinstance(snap, dict) else {}
        assignments = snap.get("assignments", []) if isinstance(snap, dict) else []
        t_fail = hooks.get("tool_failure_rate_pct")
        unplan = hooks.get("unplanned_edit_rate_pct")
        warn_cells = tuple(
            f"{a['repo_name']}({a['cell_id']})"
            for a in assignments
            if isinstance(a, dict) and a.get("is_warning")
        )
        ebpf_st = str(ebpf.get("status", "not_connected"))
        return (
            float(t_fail) if isinstance(t_fail, (int, float)) else None,
            float(unplan) if isinstance(unplan, (int, float)) else None,
            warn_cells,
            ebpf_st,
        )
    except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError):
        return (None, None, (), "unavailable")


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
        conn.request("GET", path, headers={"User-Agent": "coralstay-garden-gate-audit/0.1"})
        resp = conn.getresponse()
        body = resp.read().decode("utf-8", errors="ignore")
        return (resp.status, bool(_USERS_PATH_RE.search(body)))
    except (OSError, http.client.HTTPException, ssl.SSLError):
        return (None, None)
    finally:
        if conn is not None:
            conn.close()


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
        if isinstance(raw_runs, list):
            for item in raw_runs:
                if not isinstance(item, dict):
                    continue
                wf_name = str(item.get("workflowName", ""))
                if wf_name not in ("CI", "Pages", "Security"):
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
    except (json.JSONDecodeError, ValueError, TypeError):
        pass

    analyzed, breaches, pass_rate, flaky, mttr, ci_ok = compute_remote_run_metrics(runs)

    codeql_open: int | None = None
    codeql_high: int | None = None
    scorecard_open: int | None = None
    rc_a, out_a, _ = _run_cmd(
        ["gh", "api", f"repos/{slug}/code-scanning/alerts?state=open&per_page=100"],
        cwd=garden_dir,
        timeout=timeout,
    )
    if rc_a == 0:
        try:
            alerts = json.loads(out_a)
            if isinstance(alerts, list):
                codeql_open = 0
                codeql_high = 0
                scorecard_open = 0
                for a in alerts:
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
        except (json.JSONDecodeError, TypeError):
            pass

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
        detail=f"Queried {slug} (CI/Pages/Security) & {pages_url}",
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
    wf_files = sorted(f"{wf_rel}/{p.name}" for p in wf_dir.glob("*.yml")) if wf_dir.is_dir() else []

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
            ([exe, wf_rel] if (exe := _resolve_tool(bin_dir, "zizmor")) else ([uvx_exe, "zizmor", wf_rel] if uvx_exe else None)),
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

    passed = sum(1 for c in checks if c.status == "PASS")
    total = len(checks)
    score_pct = round(100.0 * passed / total, 1) if total else 0.0
    verdict, findings = evaluate_gate_verdict(checks, escape, remote, probes)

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
    )
