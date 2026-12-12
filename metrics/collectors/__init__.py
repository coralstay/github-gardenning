# ---
# title: metrics-collectors-init
# description: 3대 에이전틱 관측 기둥(git·hooks·ebpf) 수집기 서브패키지 초기화
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-11'
# updated_date: '2026-12-12'
# ---
# [왜] 기둥 A(git)·기둥 B(hooks)·기둥 C(eBPF) 수집 책임을 서로 격리해 한 수집기 변경이
#   다른 기둥을 깨뜨리지 않게 한다.
# [동작] 입력: 없음 → 처리: 각 기둥 수집기 모듈 공개 → 출력: collectors 네임스페이스.
# [확인] tests/test_metrics.py import 및 단위 테스트로 확인.
# [한계] 읽기 전용 로컬 수집기만 포함하며 네트워크 호출은 수행하지 않는다.
"""Read-only telemetry collectors for Pillar A (git), Pillar B (hooks), and Pillar C (eBPF)."""

from __future__ import annotations
