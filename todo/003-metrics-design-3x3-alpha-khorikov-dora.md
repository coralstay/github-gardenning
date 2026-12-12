---
doc_type: todo
id: TODO-003
title: 3×3+C(상수 C 탐색)·코리코프·DORA 더 나은 SW 지표 실험 메모 유지
status: open
priority: medium
owner: antigravity
target_repo: github-gardenning
created_date: '2026-12-12'
updated_date: '2026-12-12'
---

# TODO-003. `3×3 + C`(상수 `C` 탐색) · 코리코프 · DORA 더 나은 SW 지표 실험 메모 유지

- **상태**: `open` · **우선순위**: `medium` · **담당**: `antigravity`
- **대상 저장소**: `github-gardenning`
- **관련 문서**: [`METRICS_DESIGN.md`](../METRICS_DESIGN.md) · [`PROJECT_LIMITS_AND_IDEAS.md`](../PROJECT_LIMITS_AND_IDEAS.md) · [`ref/README.md`](../ref/README.md) · [`ref/AGENT_SE_PROCESS_REFERENCE.md`](../ref/AGENT_SE_PROCESS_REFERENCE.md) · [`ref/CI_CD_GATE_REFERENCE.md`](../ref/CI_CD_GATE_REFERENCE.md)

## 1. 왜 필요한가 (`Why`)

- 더 나은 소프트웨어를 만들기 위한 취미 실험으로 `3×3 + C`(상수 `C` 탐색) · 코리코프 `V_test` · DORA · SPACE 등 다양한 지표 체계를 비교·적용해 보고 있습니다.
- 당장은 **단어 정합 · 회귀 검증 · 코드 리팩토링**으로 기반을 다지면서, 실전 운영 중 떠오른 지표 아이디어와 미결 질문(`Q1`~`Q6`)만 [`METRICS_DESIGN.md`](../METRICS_DESIGN.md)에 가볍게 메모해 둡니다.

## 2. 어떻게 동작하는가 (`How`)

1. 새로운 지표 아이디어·의문·기각 사유가 생기면 [`METRICS_DESIGN.md`](../METRICS_DESIGN.md) 1장 메모에 짧게 추가·수정합니다.
2. 실제로 행동 변화를 일으키는 신호가 확인될 때만 `garden` / `metrics` 코드나 별도 ADR(`garden new decision`)로 승격합니다.
3. 별도 구현 트랙인 기둥 C(`eBPF`)와 기둥 B(`B_hook`)는 각각 [`TODO-001`](./001-ebpf-pillar-c-snapshot.md) · [`TODO-002`](./002-hypothesis-shrinking-and-b-hook.md)에서 독립 관리합니다.

## 3. 무엇으로 확인하는가 (`Verify`)

- [`METRICS_DESIGN.md`](../METRICS_DESIGN.md)가 1장 분량을 유지하고, `garden check --strict-upstream` (`lint.markdown_schema`, `lint.doc_commands`, `lint.relative_links`, `Record` 용어 정합)을 항상 통과하는지 확인합니다.

## 4. 경계 및 한계 (`Limit`)

- 이 카드에서는 다중 저장소 대규모 백테스트나 새 지표 프레임워크 구현을 강제하지 않습니다(아이디어·열린 질문 메모 유지가 경계).
- `3×3`, 상수 `C` 탐색 축, 코리코프 `V_test`, DORA를 하나의 가중 평균 총점으로 억지 통합하지 않습니다.
