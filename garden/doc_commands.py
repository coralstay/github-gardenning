# ---
# title: garden-doc-commands
# description: 실행 가능한 문서 검증기(lint.doc_commands) 및 argparse 인트로스펙션 기반 AUTO:CLI_COMMANDS_REFERENCE 렌더러
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] README·런북·기준 문서의 운영 CLI 명령 예시가 수기 작성에만 의존하면 플래그 변경 시 문서가 조용히 깨진다.
#   문서 내 모든 저장소 CLI 명령을 실제 argparse 파서로 자동 검증하고 공식 명령표를 자동 생성해 드리프트를 원천 차단한다.
# [동작] 입력: garden_dir의 마크다운 문서 셸 코드 블록 → 처리: 명령 토큰화·플레이스홀더 치환 후
#   실제 garden/garden-sync/garden-reconcile build_parser().parse_args()로 검증 및 공식 명령표 렌더링 →
#   출력: DocCommandReport(검증 수·위반 목록) 및 Markdown 표.
# [확인] tests/test_doc_commands.py, `garden check --strict-upstream`(9/9 PASS) 및 CI fast-gate 실행으로 확인.
# [한계] 저장소 소속 CLI(garden·garden-cli.py·garden-sync.py·garden-reconcile.py)의 문법·플래그를 검증하며,
#   외부 OS 명령(launchctl·curl·gh)은 부작용 방지를 위해 실행하지 않는다.
"""Executable Docs-as-Code validator (lint.doc_commands) and AUTO:CLI_COMMANDS_REFERENCE renderer."""

from __future__ import annotations

import argparse
import importlib.util
import io
import pathlib
import re
import shlex
from collections.abc import Iterator, Mapping, Sequence
from contextlib import redirect_stderr, redirect_stdout
from dataclasses import dataclass

from garden.markers import _FENCE_OPEN_RE

_SHELL_FENCE_LANGS = frozenset({"sh", "bash", "zsh", "shell", "console"})
_ENV_ASSIGN_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*=.*$")
_PLACEHOLDER_RE = re.compile(r"<([^<>]+)>")
_SHELL_OPS = frozenset({"&&", "||", ";", "|"})
_REDIRECT_OPS = frozenset({">", ">>", "<", "2>", "2>>", "1>", "&>"})


@dataclass(frozen=True)
class DocCommandViolation:
    """Single invalid CLI invocation found inside a Markdown shell block."""

    rel_path: str
    line: int
    command: str
    reason: str

    def format_line(self) -> str:
        """Render concise file:line diagnostic for CLI/CI output."""
        return f"{self.rel_path}:{self.line}: `{self.command}` -> {self.reason}"


@dataclass(frozen=True)
class DocCommandReport:
    """Summary of all documented repository CLI commands validated against live parsers."""

    files_checked: int
    commands_checked: int
    violations: tuple[DocCommandViolation, ...]


def _substitute_placeholder(token: str) -> str:
    """Replace angle-bracket doc placeholders like <type>, <slug>, <path> with valid dummy values."""
    if "<" not in token or ">" not in token:
        return token

    def _rep(match: re.Match[str]) -> str:
        key = match.group(1).strip().lower()
        if key in ("type", "doc_type", "doc-type"):
            return "decision"
        if "path" in key or "file" in key or "snapshot" in key:
            return "snapshots/baseline.json"
        if "url" in key:
            return "https://example.org/docs"
        if "id" in key or "num" in key or "days" in key:
            return "10"
        return "sample-slug"

    return _PLACEHOLDER_RE.sub(_rep, token)


def _iter_shell_commands(text: str) -> Iterator[tuple[int, str]]:
    """Yield (start_line, logical_command) pairs from fenced sh/bash/zsh blocks."""
    in_shell = False
    fence_char = ""
    fence_len = 0
    buf: list[str] = []
    buf_start = 0

    for lineno, raw in enumerate(text.splitlines(), start=1):
        stripped = raw.strip()
        if not in_shell:
            m = _FENCE_OPEN_RE.match(raw)
            if m:
                marker, info = m.group(1), m.group(2).strip()
                lang = info.split()[0].lower() if info else ""
                if lang in _SHELL_FENCE_LANGS:
                    in_shell = True
                    fence_char = marker[0]
                    fence_len = len(marker)
            continue

        # Check fence close
        if stripped and set(stripped) == {fence_char} and len(stripped) >= fence_len:
            if buf:
                yield buf_start, " ".join(buf)
                buf = []
            in_shell = False
            continue

        if not stripped or stripped.startswith("#"):
            if buf:
                yield buf_start, " ".join(buf)
                buf = []
            continue

        if not buf:
            buf_start = lineno
        if stripped.endswith("\\"):
            buf.append(stripped[:-1].rstrip())
        else:
            buf.append(stripped)
            yield buf_start, " ".join(buf)
            buf = []

    if buf:
        yield buf_start, " ".join(buf)


def _split_shell_segments(command: str) -> list[list[str]]:
    """Split a shell line on &&, ||, ;, | while honoring quotes and stripping redirections."""
    lexer = shlex.shlex(command, posix=True)
    lexer.whitespace_split = True
    lexer.commenters = "#"
    try:
        raw_tokens = list(lexer)
    except ValueError:
        return []

    segments: list[list[str]] = []
    current: list[str] = []
    skip_next = False
    for tok in raw_tokens:
        if skip_next:
            skip_next = False
            continue
        if tok in _SHELL_OPS:
            if current:
                segments.append(current)
                current = []
            continue
        if tok in _REDIRECT_OPS:
            skip_next = True
            continue
        if tok.startswith((">", "2>", "1>", "&>")) and len(tok) > 1:
            continue
        current.append(tok)
    if current:
        segments.append(current)
    return segments


def _extract_repo_cli_invocation(tokens: Sequence[str]) -> tuple[str, list[str]] | None:
    """Return (tool_key, argv) if tokens invoke a repository CLI, else None."""
    idx = 0
    while idx < len(tokens) and (tokens[idx] == "$" or _ENV_ASSIGN_RE.match(tokens[idx])):
        idx += 1
    if idx >= len(tokens):
        return None
    head = tokens[idx]
    rest = list(tokens[idx + 1 :])

    if head in ("garden", "./garden-cli.py", "garden-cli.py"):
        return ("garden", rest)
    if head in ("python3", "python", "/usr/bin/python3") and len(rest) >= 2 and rest[0] == "-m" and rest[1] == "garden":
        return ("garden", rest[2:])
    if head in ("python3", "python", "/usr/bin/python3") and rest and rest[0] in ("./garden-cli.py", "garden-cli.py"):
        return ("garden", rest[1:])
    if head in ("./scripts/garden-sync.py", "scripts/garden-sync.py", "garden-sync"):
        return ("garden-sync", rest)
    if head in ("./scripts/garden-reconcile.py", "scripts/garden-reconcile.py", "garden-reconcile"):
        return ("garden-reconcile", rest)
    return None


def _load_script_parser(script_path: pathlib.Path, mod_name: str) -> argparse.ArgumentParser | None:
    if not script_path.is_file():
        return None
    try:
        spec = importlib.util.spec_from_file_location(mod_name, str(script_path))
        if spec is None or spec.loader is None:
            return None
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        builder = getattr(mod, "build_parser", None)
        if callable(builder):
            parser = builder()
            if isinstance(parser, argparse.ArgumentParser):
                return parser
    except (OSError, ImportError, AttributeError, RuntimeError, ValueError):
        return None
    return None


def build_repo_cli_parsers(garden_dir: pathlib.Path) -> dict[str, argparse.ArgumentParser]:
    """Build live ArgumentParser instances for garden and any present repository CLI scripts."""
    from garden.cli import build_parser as build_garden_parser

    parsers: dict[str, argparse.ArgumentParser] = {"garden": build_garden_parser()}
    for key, rel, mod_name in (
        ("garden-sync", "scripts/garden-sync.py", "_doc_cmd_garden_sync"),
        ("garden-reconcile", "scripts/garden-reconcile.py", "_doc_cmd_garden_reconcile"),
    ):
        p = _load_script_parser(garden_dir / rel, mod_name)
        if p is not None:
            parsers[key] = p
    return parsers


def collect_doc_command_files(garden_dir: pathlib.Path) -> tuple[str, ...]:
    """Return sorted relative paths of operational docs whose shell blocks are contract-validated."""
    candidates: list[str] = []
    for name in ("README.md", "PROJECT_LIMITS_AND_IDEAS.md", "TECH_STACK_CATALOG.md", "CLAUDE_HANDOFF.md"):
        if (garden_dir / name).is_file():
            candidates.append(name)
    runbooks_dir = garden_dir / "runbooks"
    if runbooks_dir.is_dir():
        for p in sorted(runbooks_dir.glob("*.md"), key=lambda x: x.name):
            if not p.name.lower().endswith(".bak"):
                candidates.append(f"runbooks/{p.name}")
    ref_gate = garden_dir / "ref" / "CI_CD_GATE_REFERENCE.md"
    if ref_gate.is_file():
        candidates.append("ref/CI_CD_GATE_REFERENCE.md")
    return tuple(candidates)


def validate_doc_commands(
    garden_dir: pathlib.Path,
    *,
    parsers: Mapping[str, argparse.ArgumentParser] | None = None,
    files: Sequence[str] | None = None,
) -> DocCommandReport:
    """Validate every documented repository CLI command against live ArgumentParser definitions."""
    live_parsers = dict(parsers) if parsers is not None else build_repo_cli_parsers(garden_dir)
    target_files = tuple(files) if files is not None else collect_doc_command_files(garden_dir)

    commands_checked = 0
    violations: list[DocCommandViolation] = []

    for rel in target_files:
        path = garden_dir / rel
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for lineno, raw_cmd in _iter_shell_commands(text):
            for seg in _split_shell_segments(raw_cmd):
                inv = _extract_repo_cli_invocation(seg)
                if inv is None:
                    continue
                tool_key, raw_argv = inv
                parser = live_parsers.get(tool_key)
                if parser is None:
                    continue
                commands_checked += 1
                argv = [_substitute_placeholder(tok) for tok in raw_argv]
                err_buf = io.StringIO()
                out_buf = io.StringIO()
                try:
                    with redirect_stderr(err_buf), redirect_stdout(out_buf):
                        parser.parse_args(argv)
                except SystemExit as exc:
                    if exc.code not in (0, None):
                        reason = err_buf.getvalue().strip().splitlines()[-1] if err_buf.getvalue().strip() else f"exit {exc.code}"
                        violations.append(DocCommandViolation(rel, lineno, " ".join(seg), reason))

    return DocCommandReport(
        files_checked=len(target_files),
        commands_checked=commands_checked,
        violations=tuple(violations),
    )


def render_cli_commands_reference(parser: argparse.ArgumentParser) -> str:
    """Introspect live garden ArgumentParser and render deterministic Markdown CLI reference table."""
    lines: list[str] = [
        "> 아래 표는 `garden/cli.py`의 실제 `build_parser()`에서 자동 생성됩니다(`garden sync` · `lint.doc_commands` 검증).",
        "",
        "| 서브커맨드 | 역할 | 주요 전용 옵션 |",
        "| :--- | :--- | :--- |",
    ]
    common_flags = {
        "-h",
        "--help",
        "--garden-dir",
        "--workspace",
        "--central-docs",
        "--hooks-dir",
        "--ebpf-snapshot",
        "--as-of",
        "--short-days",
        "--long-days",
        "--from-snapshot",
        "--write-snapshot",
        "--local-only",
        "--timeout",
    }

    for action in parser._actions:
        if not isinstance(action, argparse._SubParsersAction):
            continue
        help_by_name: dict[str, str] = {}
        for choice_act in action._choices_actions:
            help_by_name[str(choice_act.dest)] = str(choice_act.help or "").strip()

        for name, subparser in action.choices.items():
            desc = help_by_name.get(name, "").replace("|", "\\|")
            opts: list[str] = []
            for sub_act in subparser._actions:
                for opt in sub_act.option_strings:
                    if opt.startswith("--") and opt not in common_flags:
                        opts.append(f"`{opt}`")
            opts_str = ", ".join(opts[:7]) + (" 외" if len(opts) > 7 else "") if opts else "`(공통 옵션)`"
            lines.append(f"| `garden {name}` | {desc} | {opts_str} |")

    lines.extend(
        [
            "",
            "- **공통 POSIX 종료 코드**: `0` (정상/통과) · `1` (검증 실패/런타임 오류) · `2` (잘못된 인자) · `130` (`SIGINT`).",
        ]
    )
    return "\n".join(lines)
