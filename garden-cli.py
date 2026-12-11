#!/usr/bin/env python3
# ---
# title: garden-cli-entrypoint
# description: github-gardenning 단일 실행 CLI(garden) 진입점 — sync·check·report·metrics·verify 서브커맨드 제공
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-11'
# updated_date: '2026-12-11'
# ---
# [왜] python3 -m garden · python3 -m metrics · scripts/garden-sync.py로 흩어진 호출을 PATH에서 바로 실행하는 단일 POSIX/Agent-Ergonomic CLI(`garden`)로 통합한다.
# [동작] 입력: CLI 인자(sync|check|report|metrics|verify · --help · --version · --json · --timeout) → 처리: 심볼릭 링크 실경로 기준 저장소 루트를 sys.path에 자동 등록 후 garden.cli.main() 호출 → 출력: 표준출력(텍스트/JSON) 및 POSIX 종료 코드(0/1/2/130).
# [확인] `cli-audit garden --strict`, tests/test_cli_contract.py, tests/test_properties.py 및 Python 3.9/3.14 실실행으로 확인.
# [한계] 실행 시 저장소 루트 아래 garden/·metrics/ 패키지가 함께 존재해야 하며, ~/githubs 및 ~/central-docs는 읽기 전용으로만 접근한다.
"""Standalone executable CLI entrypoint (`garden`) for github-gardenning."""

from __future__ import annotations

import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from garden.cli import main

if __name__ == "__main__":
    invoked = pathlib.Path(sys.argv[0]).name if sys.argv else "garden"
    prog = "garden" if invoked in ("garden", "garden-cli.py", "") else invoked
    raise SystemExit(main(prog=prog))
