# ---
# title: metrics-main
# description: python3 -m metrics 실행 진입점
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-11'
# updated_date: '2026-12-11'
# ---
# [왜] 별도 래퍼 셸 스크립트 없이 표준 파이썬 모듈 실행(python3 -m metrics)을 지원하기 위함이다.
# [동작] 입력: CLI 인자 → 처리: metrics.cli.main() 호출 → 출력: 종료 코드 전달.
# [확인] tests/test_metrics.py CLI 서브프로세스 테스트로 확인.
# [한계] 직접 실행 로직은 두지 않고 metrics.cli.main()에만 위임한다.
"""Module entry point for `python3 -m metrics`."""

from __future__ import annotations

import sys

from metrics.cli import main

if __name__ == "__main__":
    raise SystemExit(main())
