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
#   문서 내 모든 저장소 CLI 명령을 실제 argparse 파서 + 의미 검증기(_validate_args)로 자동 검증하고 공식 명령표를 자동 생성한다.
# [동작] 입력: garden_dir의 마크다운 문서 셸 코드 블록(인용문 `> ```sh` 포함) → 처리:
#   토큰화(닫히지 않은 따옴표 실패 처리)·플레이스홀더 치환 후 garden/metrics/garden-sync/garden-reconcile 파서+의미 검증 →
#   출력: DocCommandReport(검증 수·위반 목록) 및 Markdown 표.
# [확인] tests/test_doc_commands.py, `garden check --strict-upstream`(9/9 PASS) 및 CI fast-gate 실행으로 확인.
# [한계] 저장소 소속 CLI(garden·garden-cli.py·garden-metrics·garden-sync.py·garden-reconcile.py)의 문법·플래그를 검증하며,
#   외부 OS 명령(launchctl·curl·gh)은 부작용 방지를 위해 실행하지 않는다.
"""Executable Docs-as-Code validator (lint.doc_commands) and AUTO:CLI_COMMANDS_REFERENCE renderer."""

from __future__ import annotations

import argparse
import importlib.util
import io
import pathlib
import re
import shlex
import sys
from collections.abc import Iterator, Mapping, Sequence
from contextlib import redirect_stderr, redirect_stdout
from dataclasses import dataclass

from garden.markers import _FENCE_OPEN_RE

_SHELL_FENCE_LANGS = frozenset({"sh", "bash", "zsh", "shell", "console"})
_ENV_ASSIGN_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*=.*$")
_PLACEHOLDER_RE = re.compile(r"<([^<>]+)>")
_BLOCKQUOTE_PREFIX_RE = re.compile(r"^[ \t>]+")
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
        if key in ("id", "run-id", "days", "num", "seconds"):
            return "10"
        if key == "format":
            return "json"
        if key == "priority":
            return "medium"
        return "sample-slug"

    return _PLACEHOLDER_RE.sub(_rep, token)


def _strip_quote_prefix(line: str, quoted: bool) -> str:
    return _BLOCKQUOTE_PREFIX_RE.sub("", line) if quoted else line


def _iter_shell_commands(text: str) -> Iterator[tuple[int, str]]:
    """Yield (start_line, logical_command) pairs from fenced sh/bash/zsh blocks (including blockquotes)."""
    in_shell = False
    is_quoted = False
    fence_char = ""
    fence_len = 0
    buf: list[str] = []
    buf_start = 0

    for lineno, raw in enumerate(text.splitlines(), start=1):
        if not in_shell:
            m = _FENCE_OPEN_RE.match(raw)
            if m:
                marker, info = m.group(1), m.group(2).strip()
                lang = info.split()[0].lower() if info else ""
                if lang in _SHELL_FENCE_LANGS:
                    in_shell = True
                    is_quoted = ">" in raw[: m.start(1)]
                    fence_char = marker[0]
                    fence_len = len(marker)
            continue

        cleaned = _strip_quote_prefix(raw, is_quoted).strip()
        if cleaned and set(cleaned) == {fence_char} and len(cleaned) >= fence_len:
            if buf:
                yield buf_start, " ".join(buf)
                buf = []
            in_shell = False
            is_quoted = False
            continue

        if not cleaned or cleaned.startswith("#"):
            if buf:
                yield buf_start, " ".join(buf)
                buf = []
            continue

        if not buf:
            buf_start = lineno
        if cleaned.endswith("\\"):
            buf.append(cleaned[:-1].rstrip())
        else:
            buf.append(cleaned)
            yield buf_start, " ".join(buf)
            buf = []

    if buf:
        yield buf_start, " ".join(buf)


def _split_shell_segments(command: str) -> tuple[list[list[str]], str | None]:
    """Split a shell line on &&, ||, ;, | while honoring quotes; return parse error on unclosed quotes."""
    lexer = shlex.shlex(command, posix=True, punctuation_chars=";&|")
    lexer.whitespace_split = True
    lexer.commenters = "#"
    try:
        raw_tokens = list(lexer)
    except ValueError as exc:
        return ([], f"malformed shell quoting: {exc}")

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
    return (segments, None)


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
    if head in ("garden-metrics",):
        return ("metrics", rest)
    if head in ("python3", "python", "/usr/bin/python3") and rest:
        if len(rest) >= 2 and rest[0] == "-m" and rest[1] == "garden":
            return ("garden", rest[2:])
        if len(rest) >= 2 and rest[0] == "-m" and rest[1] == "metrics":
            return ("metrics", rest[2:])
        if rest[0] in ("./garden-cli.py", "garden-cli.py"):
            return ("garden", rest[1:])
        if rest[0] in ("./scripts/garden-sync.py", "scripts/garden-sync.py"):
            return ("garden-sync", rest[1:])
        if rest[0] in ("./scripts/garden-reconcile.py", "scripts/garden-reconcile.py"):
            return ("garden-reconcile", rest[1:])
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
        prev = sys.modules.get(mod_name)
        sys.modules[mod_name] = mod
        try:
            spec.loader.exec_module(mod)
        finally:
            if prev is None:
                sys.modules.pop(mod_name, None)
            else:
                sys.modules[mod_name] = prev
        builder = getattr(mod, "build_parser", None)
        if callable(builder):
            parser = builder()
            if isinstance(parser, argparse.ArgumentParser):
                return parser
    except (OSError, ImportError, AttributeError, RuntimeError, ValueError):
        return None
    return None


def build_repo_cli_parsers(garden_dir: pathlib.Path) -> dict[str, argparse.ArgumentParser]:
    """Build live ArgumentParser instances for garden, metrics, and any present repository CLI scripts."""
    from garden.cli import build_parser as build_garden_parser
    from metrics.cli import build_parser as build_metrics_parser

    parsers: dict[str, argparse.ArgumentParser] = {
        "garden": build_garden_parser(),
        "metrics": build_metrics_parser(),
    }
    repo_root = pathlib.Path(__file__).resolve().parent.parent
    for key, rel, mod_name in (
        ("garden-sync", "scripts/garden-sync.py", "_doc_cmd_garden_sync"),
        ("garden-reconcile", "scripts/garden-reconcile.py", "_doc_cmd_garden_reconcile"),
    ):
        candidate = garden_dir / rel
        if not candidate.is_file():
            candidate = repo_root / rel
        p = _load_script_parser(candidate, mod_name)
        if p is not None:
            parsers[key] = p
    return parsers


def collect_doc_command_files(garden_dir: pathlib.Path) -> tuple[str, ...]:
    """Return sorted relative paths of operational docs whose shell blocks are contract-validated."""
    candidates: list[str] = []
    for name in ("README.md", "METRICS_DESIGN.md", "PROJECT_LIMITS_AND_IDEAS.md", "TECH_STACK_CATALOG.md", "CLAUDE_HANDOFF.md"):
        if (garden_dir / name).is_file():
            candidates.append(name)
    for sub in ("runbooks", "ref"):
        sdir = garden_dir / sub
        if not sdir.is_dir():
            continue
        for p in sorted(sdir.glob("*.md"), key=lambda x: x.name):
            if ".bak" not in p.name.lower():
                candidates.append(f"{sub}/{p.name}")
    return tuple(candidates)


def _validate_parsed_command(
    tool_key: str,
    parser: argparse.ArgumentParser,
    argv: list[str],
) -> str | None:
    # Reject trailing unknown flags hidden behind --help/--version early exit
    for help_flag in ("--help", "-h", "--version"):
        if help_flag in argv:
            idx = argv.index(help_flag)
            trailing = [tok for tok in argv[idx + 1 :] if tok not in ("--help", "-h", "--version")]
            if trailing:
                return f"unexpected trailing tokens after {help_flag}: {' '.join(trailing)}"

    err_buf = io.StringIO()
    out_buf = io.StringIO()
    try:
        with redirect_stderr(err_buf), redirect_stdout(out_buf):
            ns = parser.parse_args(argv)
    except SystemExit as exc:
        if exc.code in (0, None):
            return None
        lines = err_buf.getvalue().strip().splitlines()
        return lines[-1] if lines else f"exit {exc.code}"

    if tool_key == "garden":
        from garden.cli import _validate_args

        semantic_err = _validate_args(ns)
        if semantic_err is not None:
            return semantic_err.strip().splitlines()[0]
    return None


def validate_doc_commands(
    garden_dir: pathlib.Path,
    *,
    parsers: Mapping[str, argparse.ArgumentParser] | None = None,
    files: Sequence[str] | None = None,
) -> DocCommandReport:
    """Validate every documented repository CLI command against live ArgumentParser + semantic rules."""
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
            segments, lex_err = _split_shell_segments(raw_cmd)
            if lex_err is not None:
                if any(tok in raw_cmd for tok in ("garden", "garden-cli.py", "garden-sync.py", "garden-reconcile.py")):
                    commands_checked += 1
                    violations.append(DocCommandViolation(rel, lineno, raw_cmd, lex_err))
                continue
            for seg in segments:
                inv = _extract_repo_cli_invocation(seg)
                if inv is None:
                    continue
                tool_key, raw_argv = inv
                parser = live_parsers.get(tool_key)
                if parser is None:
                    continue
                commands_checked += 1
                argv = [_substitute_placeholder(tok) for tok in raw_argv]
                err_msg = _validate_parsed_command(tool_key, parser, argv)
                if err_msg is not None:
                    violations.append(DocCommandViolation(rel, lineno, " ".join(seg), err_msg))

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
