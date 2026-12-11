# ---
# title: garden-main
# description: python3 -m garden 실행 진입점
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-11'
# updated_date: '2026-12-11'
# ---
# [왜] 별도 셸 래퍼 없이 표준 파이썬 모듈 실행(python3 -m garden sync|check|report)을 제공한다.
# [동작] 입력: CLI 인자 → 처리: garden.cli.main() 호출 → 출력: POSIX 종료 코드(0/1/2).
# [확인] tests/test_garden.py CLI 테스트로 확인.
# [한계] 진입점 위임만 수행하며 직접 비즈니스 로직을 두지 않는다.
"""Module entry point for `python3 -m garden`."""

from __future__ import annotations

from garden.cli import main

if __name__ == "__main__":
    raise SystemExit(main())
