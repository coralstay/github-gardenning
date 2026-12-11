# ---
# title: metrics-package
# description: 3×3 운영 매트릭스 및 3대 에이전틱 관측 지표(git log · Claude 훅 · eBPF 런타임) 컴포넌트 패키지
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-11'
# updated_date: '2026-12-11'
# ---
# [왜] 30개 저장소의 변경 빈도·질 지표·훅 마찰·런타임 장애를 수동 집계하면 스냅샷이 낡고 수식이 흔들린다.
# [동작] 입력: 워크스페이스·훅 로그·선택적 eBPF 스냅샷 → 처리: collectors·matrix·renderer 독립 실행 →
#   출력: Markdown/JSON 실측 리포트.
# [확인] tests/test_metrics.py 단위 테스트 및 로컬 30개 저장소 실환경 실행으로 검증.
# [한계] Python 3.9+ 표준 라이브러리만 사용하며 원격 저장소 조회나 상주 데몬 없이 로컬 읽기 전용 스냅샷만 산출한다.
"""Componentized workspace metrics package for 3x3 matrix and quality telemetry."""

from __future__ import annotations

__version__ = "0.1.0"
