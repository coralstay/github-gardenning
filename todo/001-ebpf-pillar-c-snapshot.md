---
doc_type: todo
id: TODO-001
title: 기둥 C eBPF 런타임 스냅샷(krayctl) 연동
status: open
priority: high
owner: antigravity
target_repo: dev-tools/ebpf-wire-to-code-tracer
created_date: '2026-12-12'
updated_date: '2026-12-12'
---

# TODO-001. 기둥 C `eBPF` 런타임 스냅샷(`krayctl`) 연동

- **상태**: `open` · **우선순위**: `high` · **담당**: `antigravity`
- **대상 저장소**: `~/githubs/dev-tools/ebpf-wire-to-code-tracer` (`krayctl`)
- **관련 문서**: [`2026-12-10-ebpf-tracer-track-c-decision-and-sla-roadmap.md`](../2026-12-10-ebpf-tracer-track-c-decision-and-sla-roadmap.md) · [`PROJECT_LIMITS_AND_IDEAS.md`](../PROJECT_LIMITS_AND_IDEAS.md)

## 1. 왜 필요한가 (`Why`)
- 현재 3대 관측 기둥 중 기둥 A(`git log`)는 `live`, 기둥 B(Claude 훅)는 `partial`이지만, **기둥 C(`eBPF` 런타임 장애 빈도: `R_net`, `R_tail`, `R_verdict`)만 `not_connected`(측정 불가)** 로 비어 있습니다.
- 코드 변경 지표(기둥 A)와 에이전트 작업 마찰(기둥 B)이 실제 런타임 커널 장애로 이어지는지 닫힌 루프로 관측하려면 `krayctl` 요약 JSON 연동이 필요합니다.

## 2. 어떻게 동작하는가 (`How`)
- `krayctl`에 `garden metrics --ebpf-snapshot <path>` 및 `garden sync --ebpf-snapshot <path>`가 바로 소비할 수 있는 JSON 요약 출력 모드를 추가합니다.
- `metrics/collectors/ebpf_collector.py`가 이미 기대하는 스키마:
  ```json
  {
    "target_service": "react-next-spring-postgresql-terraform-aws",
    "traced_requests": 100000,
    "kfree_skb_drops": 2,
    "tcp_retransmits": 3,
    "tail_latency_exceeded": 15,
    "verdict_faults": 4
  }
  ```

## 3. 무엇으로 확인하는가 (`Verify`)
- `krayctl` 출력 샘플 JSON을 `garden metrics --ebpf-snapshot <sample.json> --json`에 입력해 `ebpf_metrics.status == "live"`와 3자리 소수 비율(`R_net`, `R_tail`, `R_verdict`) 출력을 확인합니다.
- Linux VM + 타겟 서비스 실측 스냅샷으로 1회 end-to-end 갱신을 검증합니다.

## 4. 경계 및 한계 (`Limit`)
- 실제 커널 eBPF 프로브 수집은 Linux VM(OrbStack/Podman 등)과 타겟 서비스 기동이 필요하므로, macOS 로컬 호스트에서는 생성된 JSON 스냅샷 파일 읽기 연동까지를 `github-gardenning`의 경계로 둡니다.
