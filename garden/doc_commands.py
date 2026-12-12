# ---
# title: garden-doc-commands
# description: 실행 가능한 문서 검증기(lint.doc_commands) 및 AUTO:CLI_COMMANDS_REFERENCE 렌더러
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] README·런북·기준 문서의 CLI 명령 예시가 플래그 변경으로 조용히 깨지는 문제를 막기 위해
#   실제 argparse 파서 + 의미 검증기(_validate_args)로 문서 명령을 검증하고 명령표를 생성한다.
# [동작] 입력: garden_dir의 마크다운 셸 블록(인용문 포함) → 처리: 토큰화·플레이스홀더 치환 후
#   garden/metrics/garden-sync/garden-reconcile 파서 검증 → 출력: DocCommandReport 및 Markdown 표.
# [확인] tests/test_doc_commands.py·garden check·ruff C901<=10/E501<=99 통과로 확인.
# [한계] 저장소 소속 CLI 문법·플래그를 검증하며 외부 OS 명령(launchctl·curl·gh)은 실행하지 않는다.
"""Executable Docs-as-Code validator (lint.doc_commands) and CLI commands table renderer."""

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
_REPO_CMD_HINTS = ("garden", "garden-cli.py", "garden-sync.py", "garden-reconcile.py")
_HELP_FLAGS = ("--help", "-h", "--version")
_TOP_DOC_FILES = (
    "README.md", "METRICS_DESIGN.md", "PROJECT_LIMITS_AND_IDEAS.md",
    "TECH_STACK_CATALOG.md", "CLAUDE_HANDOFF.md",
)
_EXACT_PLACEHOLDERS: dict[str, str] = {
    "type": "decision", "doc_type": "decision", "doc-type": "decision",
    "id": "10", "run-id": "10", "days": "10", "num": "10", "seconds": "10",
    "format": "json", "priority": "medium",
}
_PY_BINS = frozenset({"python3", "python", "/usr/bin/python3"})
_PY_MODULE_MAP: dict[str, str] = {"garden": "garden", "metrics": "metrics"}
_SCRIPT_CLI_MAP: dict[str, str] = {
    "garden-cli.py": "garden",
    "scripts/garden-sync.py": "garden-sync",
    "scripts/garden-reconcile.py": "garden-reconcile",
}
_DIRECT_CLI_MAP: dict[str, str] = {
    **_SCRIPT_CLI_MAP, "garden": "garden", "garden-metrics": "metrics",
    "garden-sync": "garden-sync", "garden-reconcile": "garden-reconcile",
}
_COMMON_CLI_FLAGS = frozenset({
    "-h", "--help", "--garden-dir", "--workspace", "--central-docs", "--hooks-dir",
    "--ebpf-snapshot", "--as-of", "--short-days", "--long-days", "--from-snapshot",
    "--write-snapshot", "--local-only", "--timeout",
})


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


def _replace_placeholder(match: re.Match[str]) -> str:
    key = match.group(1).strip().lower()
    if key in _EXACT_PLACEHOLDERS:
        return _EXACT_PLACEHOLDERS[key]
    if "path" in key or "file" in key or "snapshot" in key:
        return "snapshots/baseline.json"
    if "url" in key:
        return "https://example.org/docs"
    return "sample-slug"


def _substitute_placeholder(token: str) -> str:
    if "<" not in token or ">" not in token:
        return token
    return _PLACEHOLDER_RE.sub(_replace_placeholder, token)


def _match_shell_fence_open(raw: str) -> tuple[bool, str, int] | None:
    m = _FENCE_OPEN_RE.match(raw)
    if not m:
        return None
    marker, info = m.group(1), m.group(2).strip()
    lang = info.split()[0].lower() if info else ""
    if lang not in _SHELL_FENCE_LANGS:
        return None
    return (">" in raw[: m.start(1)], marker[0], len(marker))


def _iter_shell_blocks(text: str) -> Iterator[list[tuple[int, str]]]:
    in_shell, is_quoted, fence_char, fence_len = False, False, "", 0
    block: list[tuple[int, str]] = []
    for lineno, raw in enumerate(text.splitlines(), start=1):
        if not in_shell:
            opened = _match_shell_fence_open(raw)
            if opened is not None:
                is_quoted, fence_char, fence_len = opened
                in_shell, block = True, []
            continue
        cleaned = (_BLOCKQUOTE_PREFIX_RE.sub("", raw) if is_quoted else raw).strip()
        if cleaned and set(cleaned) == {fence_char} and len(cleaned) >= fence_len:
            yield block
            in_shell, is_quoted, block = False, False, []
            continue
        block.append((lineno, cleaned))
    if in_shell and block:
        yield block


def _iter_block_commands(block: Sequence[tuple[int, str]]) -> Iterator[tuple[int, str]]:
    buf: list[str] = []
    buf_start = 0
    for lineno, cleaned in block:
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


def _iter_shell_commands(text: str) -> Iterator[tuple[int, str]]:
    for block in _iter_shell_blocks(text):
        yield from _iter_block_commands(block)


def _split_shell_segments(command: str) -> tuple[list[list[str]], str | None]:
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
        elif tok in _REDIRECT_OPS:
            skip_next = True
        elif not (tok.startswith((">", "2>", "1>", "&>")) and len(tok) > 1):
            current.append(tok)
    if current:
        segments.append(current)
    return (segments, None)


def _extract_repo_cli_invocation(tokens: Sequence[str]) -> tuple[str, list[str]] | None:
    idx = 0
    while idx < len(tokens) and (tokens[idx] == "$" or _ENV_ASSIGN_RE.match(tokens[idx])):
        idx += 1
    if idx >= len(tokens):
        return None
    head = tokens[idx].removeprefix("./")
    rest = list(tokens[idx + 1 :])
    if head in _DIRECT_CLI_MAP:
        return (_DIRECT_CLI_MAP[head], rest)
    if head in _PY_BINS and rest:
        if len(rest) >= 2 and rest[0] == "-m" and rest[1] in _PY_MODULE_MAP:
            return (_PY_MODULE_MAP[rest[1]], rest[2:])
        script_key = rest[0].removeprefix("./")
        if script_key in _SCRIPT_CLI_MAP:
            return (_SCRIPT_CLI_MAP[script_key], rest[1:])
    return None


def _load_script_parser(
    script_path: pathlib.Path,
    mod_name: str,
) -> argparse.ArgumentParser | None:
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
        parser = builder() if callable(builder) else None
        return parser if isinstance(parser, argparse.ArgumentParser) else None
    except (OSError, ImportError, AttributeError, RuntimeError, ValueError):
        return None


def build_repo_cli_parsers(garden_dir: pathlib.Path) -> dict[str, argparse.ArgumentParser]:
    """Build live ArgumentParser instances for garden, metrics, and present CLI scripts."""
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
        candidate = garden_dir / rel if (garden_dir / rel).is_file() else repo_root / rel
        p = _load_script_parser(candidate, mod_name)
        if p is not None:
            parsers[key] = p
    return parsers


def collect_doc_command_files(garden_dir: pathlib.Path) -> tuple[str, ...]:
    """Return sorted relative paths of operational docs whose shell blocks are validated."""
    candidates: list[str] = [name for name in _TOP_DOC_FILES if (garden_dir / name).is_file()]
    for sub in ("runbooks", "ref"):
        sdir = garden_dir / sub
        if not sdir.is_dir():
            continue
        candidates.extend(
            f"{sub}/{p.name}"
            for p in sorted(sdir.glob("*.md"), key=lambda x: x.name)
            if ".bak" not in p.name.lower()
        )
    return tuple(candidates)


def _check_trailing_after_help(argv: list[str]) -> str | None:
    for help_flag in _HELP_FLAGS:
        if help_flag in argv:
            trailing = [t for t in argv[argv.index(help_flag) + 1 :] if t not in _HELP_FLAGS]
            if trailing:
                return f"unexpected trailing tokens after {help_flag}: {' '.join(trailing)}"
    return None


def _validate_parsed_command(
    tool_key: str,
    parser: argparse.ArgumentParser,
    argv: list[str],
) -> str | None:
    trailing_err = _check_trailing_after_help(argv)
    if trailing_err is not None:
        return trailing_err
    err_buf, out_buf = io.StringIO(), io.StringIO()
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


def _validate_command_segments(
    rel: str,
    lineno: int,
    segments: Sequence[Sequence[str]],
    live_parsers: Mapping[str, argparse.ArgumentParser],
) -> tuple[int, list[DocCommandViolation]]:
    checked = 0
    violations: list[DocCommandViolation] = []
    for seg in segments:
        inv = _extract_repo_cli_invocation(seg)
        if inv is None or inv[0] not in live_parsers:
            continue
        tool_key, raw_argv = inv
        checked += 1
        argv = [_substitute_placeholder(tok) for tok in raw_argv]
        err_msg = _validate_parsed_command(tool_key, live_parsers[tool_key], argv)
        if err_msg is not None:
            violations.append(DocCommandViolation(rel, lineno, " ".join(seg), err_msg))
    return checked, violations


def validate_doc_commands(
    garden_dir: pathlib.Path,
    *,
    parsers: Mapping[str, argparse.ArgumentParser] | None = None,
    files: Sequence[str] | None = None,
) -> DocCommandReport:
    """Validate every documented repository CLI command against live parsers + semantic rules."""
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
                if any(tok in raw_cmd for tok in _REPO_CMD_HINTS):
                    commands_checked += 1
                    violations.append(DocCommandViolation(rel, lineno, raw_cmd, lex_err))
                continue
            seg_checked, seg_v = _validate_command_segments(rel, lineno, segments, live_parsers)
            commands_checked += seg_checked
            violations.extend(seg_v)
    return DocCommandReport(len(target_files), commands_checked, tuple(violations))


def _format_subparser_options(subparser: argparse.ArgumentParser) -> str:
    opts = [
        f"`{opt}`"
        for sub_act in subparser._actions
        for opt in sub_act.option_strings
        if opt.startswith("--") and opt not in _COMMON_CLI_FLAGS
    ]
    if not opts:
        return "`(공통 옵션)`"
    return ", ".join(opts[:7]) + (" 외" if len(opts) > 7 else "")


def render_cli_commands_reference(parser: argparse.ArgumentParser) -> str:
    """Introspect live garden ArgumentParser and render deterministic CLI reference table."""
    lines: list[str] = [
        "> 아래 표는 `garden/cli.py`의 실제 `build_parser()`에서 자동 생성됩니다"
        "(`garden sync` · `lint.doc_commands` 검증).",
        "",
        "| 서브커맨드 | 역할 | 주요 전용 옵션 |",
        "| :--- | :--- | :--- |",
    ]
    for action in parser._actions:
        if not isinstance(action, argparse._SubParsersAction):
            continue
        help_by_name = {str(c.dest): str(c.help or "").strip() for c in action._choices_actions}
        for name, subparser in action.choices.items():
            desc = help_by_name.get(name, "").replace("|", "\\|")
            lines.append(f"| `garden {name}` | {desc} | {_format_subparser_options(subparser)} |")
    lines.extend([
        "",
        "- **공통 POSIX 종료 코드**: `0` (정상/통과) · `1` (검증 실패/런타임 오류) "
        "· `2` (잘못된 인자) · `130` (`SIGINT`).",
    ])
    return "\n".join(lines)
