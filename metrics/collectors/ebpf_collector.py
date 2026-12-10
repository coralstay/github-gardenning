# ---
# title: ebpf-collector
# description: 기둥 C 수집기 — ebpf-wire-to-code-tracer 실운영 타겟 JSON 스냅샷 기반 R_net·R_tail·R_verdict 산출 및 미연결 정직 표기
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-11'
# updated_date: '2026-12-11'
# ---
# [왜] 26 ebpf-wire-to-code-tracer와 24 react-next-spring-postgresql-terraform-aws가 아직 연결되지 않은 상태에서 가짜 0%를 출력하면 안 된다.
# [동작] 입력: 선택적 krayctl 요약 JSON 경로 → 처리: 스냅샷이 없으면 not_connected(None) 반환, 존재하면 공식대로 R_net·R_tail·R_verdict 계산 → 출력: EbpfMetrics 불변 모델.
# [확인] tests/test_metrics.py 미연결/스냅샷 연결 두 시나리오 단위 테스트로 확인.
# [한계] 실시간 데몬 스트리밍은 다루지 않으며 ebpf DRAFT-4 완료 후 생성되는 정적 JSON 스냅샷 계약만 읽는다.
"""Pillar C collector: runtime eBPF fault & tail-latency adapter (honest not-connected fallback)."""

from __future__ import annotations

import json
import pathlib
from typing import Optional

from metrics.models import EbpfMetrics

DEFAULT_TARGET_SERVICE = "react-next-spring-postgresql-terraform-aws"


def collect_ebpf_pillar(
    snapshot_path: Optional[pathlib.Path] = None,
    target_service: str = DEFAULT_TARGET_SERVICE,
) -> EbpfMetrics:
    """Compute Pillar C metrics from a krayctl summary JSON snapshot or report not_connected."""
    if snapshot_path is None or not snapshot_path.is_file():
        return EbpfMetrics(
            status="not_connected",
            target_service=target_service,
            traced_requests=0,
            net_drop_retransmit_rate_pct=None,
            tail_latency_exceed_rate_pct=None,
            verdict_fault_rate_pct=None,
            note="26 ebpf-wire-to-code-tracer ↔ 24 실운영 타겟 미연결 (ebpf DRAFT-4 연동 예정)",
        )

    data = json.loads(snapshot_path.read_text(encoding="utf-8"))
    traced_requests = int(data.get("traced_requests") or 0)
    kfree_drops = int(data.get("kfree_skb_drops") or 0)
    tcp_retransmits = int(data.get("tcp_retransmits") or 0)
    tail_exceed = int(data.get("tail_latency_exceeded") or 0)
    verdict_faults = int(data.get("verdict_faults") or 0)
    service_name = str(data.get("target_service") or target_service)

    if traced_requests <= 0:
        return EbpfMetrics(
            status="not_connected",
            target_service=service_name,
            traced_requests=0,
            net_drop_retransmit_rate_pct=None,
            tail_latency_exceed_rate_pct=None,
            verdict_fault_rate_pct=None,
            note="스냅샷의 traced_requests가 0건이어서 비율 산출 불가",
        )

    return EbpfMetrics(
        status="live",
        target_service=service_name,
        traced_requests=traced_requests,
        net_drop_retransmit_rate_pct=round(100.0 * (kfree_drops + tcp_retransmits) / traced_requests, 3),
        tail_latency_exceed_rate_pct=round(100.0 * tail_exceed / traced_requests, 3),
        verdict_fault_rate_pct=round(100.0 * verdict_faults / traced_requests, 3),
        note=f"스냅샷 기반 실측 ({snapshot_path.name})",
    )
