---
doc_type: todo
id: TODO-003
title: 3×3+α(코드 성숙도)·코리코프·DORA 지표 체계 설계 및 실험 검증
status: open
priority: high
owner: antigravity
target_repo: github-gardenning
created_date: '2026-12-12'
updated_date: '2026-12-12'
---

# TODO-003. `3×3 + α`(코드 성숙도) · 코리코프 · DORA 지표 체계 설계 및 실험 검증

- **상태**: `open` · **우선순위**: `high` · **담당**: `antigravity`
- **대상 저장소**: `github-gardenning` (전 워크스페이스 지표 설계 실험실)
- **관련 문서**: [`METRICS_DESIGN.md`](../METRICS_DESIGN.md) · [`PROJECT_LIMITS_AND_IDEAS.md`](../PROJECT_LIMITS_AND_IDEAS.md) · [`ref/README.md`](../ref/README.md) · [`ref/CI_CD_GATE_REFERENCE.md`](../ref/CI_CD_GATE_REFERENCE.md)

## 1. 왜 필요한가 (`Why`)

- `github-gardenning`은 단순 기록 보관소가 아니라, **1인 + 멀티 AI 에이전트 + 30개 저장소 환경에서 실제로 작동하는 공학 지표 체계를 설계·실험하는 공간**입니다.
- 현재 `3×3` 운영 매트릭스(`Live`), 코리코프 테스트 가치 프록시(`Live Proxy`), DORA 로컬 프록시(`Q_fix` · `E5`), 코드 성숙도(`+ α` 후보), SPACE·토큰 효율 후보가 **각각 따로 존재하거나 아직 채택·결합 기준이 미확정** 상태입니다.
- "무엇을 남기고 무엇을 버릴지 아직 잘 모르는 지점(`Q1`~`Q6`)"을 감으로 결정하지 않고, 실제 저장소 데이터와 반증 실험을 통해 **결정론적·비보상적 지표 체계**로 좁혀야 합니다.

## 2. 어떻게 동작하는가 (`How`)

[`METRICS_DESIGN.md`](../METRICS_DESIGN.md) §4의 미결 질문 6건(`Q1`~`Q6`)을 4개 실험 트랙으로 나누어 검증하고, 결과를 `METRICS_DESIGN.md`와 ADR(`garden new decision`)로 확정합니다.

1. **트랙 1 — `3×3 + α`에서 `+ α`(코드 성숙도) 정의 확정 (`Q1`)**:
   - `McCabe` 복잡도, AST 아키텍처 피트니스(`G1`), 공급망·보안 게이트(`G3`·`G9`·`G12`), 누출 계측(`E1`~`E8`), 래칫 베이스라인을 5개 이상 저장소에 시험 적용합니다.
   - `3×3` 셀 위에 코드 성숙도를 어떤 형태로 겹쳐 보여줄지(A안: 다축 병렬 배지 vs B안: `P0` 비토 중심 2단 계층) 실측으로 비교합니다.
2. **트랙 2 — 코리코프 `V_test` 프록시 실전 교정 및 확장성 실험 (`Q2`)**:
   - `garden gate-audit`의 `TestValueScorecard`(`P_reg × R_ref × F_fast × M_maint`)를 타 저장소 테스트 스위트에 시범 적용해 거짓 양성(정상 테스트를 brittle로 오탐) 비율과 사람 리뷰 필수 경계를 확인합니다.
3. **트랙 3 — DORA 4대 지표(`DF` · `LT` · `CFR` · `MTTR` + `Rework Rate`) 적용 경계 결정 (`Q3`)**:
   - 상시 배포 대상(`24 react-next-spring-postgresql-terraform-aws`)과 비배포 도구·카타 저장소를 분리하여, 정통 DORA 적용 범위 vs 로컬 프록시(`Q_fix` · `E1` · `E5`) 유지 범위를 확정합니다.
4. **트랙 4 — 보조·보류 축(`SPACE` · 토큰 효율) 채택 또는 기각 판정 (`Q5`, `Q6`)**:
   - `SPACE`(흐름 마찰 · 인지 부하) 경량 기록 파일럿과 대안 토큰 비용 지표($`C_{\text{verified}}`$)의 실익 여부를 표본 실측으로 판정하고, 실익이 없으면 명시적으로 기각합니다.

## 3. 무엇으로 확인하는가 (`Verify`)

- 30일 백테스트 및 5개 이상 저장소 파일럿에서 **실제 재작업·회귀(`E1` · `E5` · `Q_fix`) 발생 전에 설계된 지표 축 중 최소 1축이 `WATCH`/`BREACH` 신호를 포착**함을 수치로 확인합니다.
- 모든 채택 지표가 `Cox (2008)` / `Krisper (2021)`의 **서열-비율 비혼용 원칙**과 `Taggart & Wilke (2025)`의 **경보 단조성**을 깨지 않음을 단위·프로퍼티 테스트로 검증합니다.
- 각 트랙 결론(`채택` / `수정` / `기각`)을 [`METRICS_DESIGN.md`](../METRICS_DESIGN.md)에 반영하고, 확정된 설계는 `garden new decision` ADR로 승격합니다.

## 4. 경계 및 한계 (`Limit`)

- `3×3`, `+ α`(코드 성숙도), 코리코프 `V_test`, DORA를 하나의 가중 평균 총점으로 억지 통합하지 않습니다(보상 효과·순위 역전 차단).
- 기둥 C(`eBPF` 런타임 연동)와 기둥 B(`B_hook` 로그 연동)의 구현 작업은 각각 [`TODO-001`](./001-ebpf-pillar-c-snapshot.md)과 [`TODO-002`](./002-hypothesis-shrinking-and-b-hook.md)에서 분리 추적하고, 이 카드는 그 결과를 포함한 **상위 지표 체계 설계·채택 판정**에 집중합니다.
- 도메인 가치·제품 적합성·사용자 만족도처럼 정량 프록시로 환원할 수 없는 판단은 자동화 대상에서 의도적으로 제외합니다.
