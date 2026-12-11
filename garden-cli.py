#!/usr/bin/env python3
# ---
# title: garden-cli-entrypoint
# description: github-gardenning 단일 실행 CLI(garden) 진입점 (sync·check·report·metrics·verify·diff)
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-11'
# updated_date: '2026-12-12'
# ---
# [왜] 흩어진 모듈·스크립트 호출을 PATH에서 바로 실행하는 단일 POSIX/Agent-Ergonomic CLI(`garden`)로 통합한다.
# [동작] 입력: CLI 인자(sync|check|report|metrics|verify|diff) → 처리: 심볼릭 링크 실경로 기준
#   저장소 루트를 sys.path에 등록 후 garden.cli.main() 호출 → 출력: 텍스트/JSON 및 종료 코드(0/1/2/130).
# [확인] `cli-audit garden --strict`, tests/test_cli_contract.py, tests/test_properties.py 통과로 확인.
# [한계] 실행 시 저장소 루트에 garden/·metrics/가 함께 있어야 하며 ~/githubs·~/central-docs는 읽기 전용이다.
"""Standalone executable CLI entrypoint (`garden`) for github-gardenning."""

from __future__ import annotations

import pathlib
import sys


def _entrypoint() -> int:
    repo_root = pathlib.Path(__file__).resolve().parent
    if str(repo_root) not in sys.path:
        sys.path.insert(0, str(repo_root))
    from garden.cli import main

    invoked = pathlib.Path(sys.argv[0]).name if sys.argv else "garden"
    prog = "garden" if invoked in ("garden", "garden-cli.py", "") else invoked
    return main(prog=prog)


if __name__ == "__main__":
    raise SystemExit(_entrypoint())
