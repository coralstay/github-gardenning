# 지표 설계 메모 — `3×3 + C` (미정 상수 `C` 탐색) · 코리코프 · DORA (1-Page Notes)

> **문서 성격**: 거창한 로드맵을 확정하는 계획서가 아니라, **1인 + 멀티 AI 에이전트 + 30개 저장소 환경에서 `3×3 + C` 매트릭스의 미정 상수 `C`를 무엇으로 둘지 찾고, 어떤 지표를 남기고 무엇을 버릴지 실험하며 적어 두는 아이디어·질문 메모장**입니다.
> 지금 당장은 로드맵 설계보다 **단어 정합 · 회귀 검증 · 코드 리팩토링**에 집중하고, 지표 아이디어는 이 1장 메모에 계속 덧붙이거나 덜어냅니다.

- **실측 Record (SSOT)**: [`PROJECT_LIMITS_AND_IDEAS.md`](./PROJECT_LIMITS_AND_IDEAS.md) · **할 일 큐**: [`todo/README.md`](./todo/README.md) ([`TODO-003`](./todo/003-metrics-design-3x3-alpha-khorikov-dora.md))
- **학술·표준 근거**: [`ref/README.md`](./ref/README.md) (`Cox` · `Krisper` · `Taggart/Wilke` · `DORA 2024` · `Aliabadi 2026`) · [`ref/AGENT_SE_PROCESS_REFERENCE.md`](./ref/AGENT_SE_PROCESS_REFERENCE.md) (`Kim 2026` · `He ACM TOSEM 2025` · `SOEN-101` · `Ha 2025`) · [`ref/CI_CD_GATE_REFERENCE.md`](./ref/CI_CD_GATE_REFERENCE.md) (`Khorikov` · `G1`~`G12` · `E1`~`E8`)

---

## 1. 왜 지표를 다시 설계하는가 (`Why`)

1. **기존 단일 프레임워크는 이 환경에 그대로 맞지 않는다.**
   - **DORA 4대 지표**는 상시 배포되는 프로덕션 서비스 팀을 전제로 하지만, `~/githubs` 30개 저장소 중 상당수는 CLI 도구·설계 SSOT·학습 카타·eBPF 실험실처럼 프로덕션 배포 주기가 아예 없거나 형태가 다릅니다.
   - **단순 활동량(커밋 수 · 코드 줄 수 · 커버리지 %)** 은 AI 에이전트가 쉽게 부풀릴 수 있는 **보상 해킹(Goodhart의 법칙)** 대상입니다. 실제로 절차 메타 커밋을 빼지 않으면 분모가 `71~94%` 부풀어 결함률이 숨겨짐을 이미 실측했습니다.
   - **테스트 커버리지 숫자**만으로는 리팩터링할 때마다 깨지는 취약한 목 테스트(거짓 양성)와 실제 버그를 잡는 고가치 테스트를 가를 수 없습니다.
2. **그렇다고 임의로 점수를 합치면 수학적으로 망가진다.**
   - `Cox (2008)`와 `Krisper (2021)`(`GM-01`)가 증명했듯, 서열 격자(`3×3`)와 비율 지표를 임의 가중 평균(예: "종합 84점")으로 뭉개면 **한 축의 치명적 결함을 다른 축의 고득점이 덮어 버리는 보상 효과와 순위 역전**이 생깁니다.
   - 그래서 지금 `github-gardenning`에서는 **서로 다른 질문에 답하는 지표 축들을 억지로 1개 점수로 합치지 않고, 어떤 축을 남기고 어떻게 연결할지 실험으로 좁혀 가는 중**입니다.

---

## 2. 한눈에 보는 현재 지표 설계 지도 (`3×3 + C` · 코리코프 · DORA · 에이전트/SE 프로세스)

```mermaid
flowchart TD
    Root["github-gardenning 지표 설계 메모"]

    Root --> M33["1. 3x3 운영 매트릭스 (Live)"]
    Root --> ConstC["2. + C 미정 상수 탐색 축 (Unknown / Experimenting)"]
    Root --> Khor["3. 코리코프 테스트 가치 V_test (Live Proxy)"]
    Root --> Dora["4. DORA 4대 지표 + Rework (Partial / Undecided)"]
    Root --> Aux["5. 보조 및 SE 프로세스·에이전트 축 (Partial / Undecided)"]

    M33 --> M33Detail["파급 범위(3) x 실질 빈도 W_7(3) -> 9개 행동 칸 + 경보(3, 6)"]
    ConstC --> ConstCDetail["C는 아직 미정: 코드 성숙도(McCabe/G1~G12/E1~E8) vs 에이전트 스케일링(GM-07) vs SE 프로세스(GM-08~10) 대조 탐색"]
    Khor --> KhorDetail["V_test = P_reg x R_ref x F_fast x M_maint (0 붕괴 비토)"]
    Dora --> DoraDetail["DF / LT / CFR / MTTR + Rework -> 로컬 프록시(Q_fix, E5) vs 실서비스 적용 경계"]
    Aux --> AuxDetail["기둥 B(훅 마찰) + 기둥 C(eBPF 런타임) + SPACE + 토큰 효율(보류)"]
```

| 지표 축 | 던지는 핵심 질문 | 핵심 수식 · 구성 요소 | 현재 상태 | 가장 큰 열린 질문 (모르는 점) |
| :--- | :--- | :--- | :---: | :--- |
| **1. `3×3` 운영 매트릭스**<br>*(Cox · Krisper · Taggart)* | 이 저장소는 **얼려야 하나, 실험해야 하나, 달려야 하나?** | 파급 범위(전역·구간·단일) × 실질 7일 빈도 $`W_7`$, 경보 단조성, 균형 대각선(`①→⑤→⑨`) | **`Live`** | `W_7` 임계치(`0~2` / `3~10` / `11+`)가 30개 저장소 계절성에도 안정적인가? |
| **2. `+ C` 미정 상수 탐색 축 (구 `+ α`)**<br>*(Ford · Kim `GM-07` · He `GM-08` · SOEN-101 `GM-09` · Ha `GM-10`)* | **`3×3`에 더할 상수값 `C`를 무엇으로 두어야 하는가?** | 후보군: 코드 성숙도(`McCabe` · `G1`~`G12` · `E1`~`E8`), 에이전트 스케일링 한계(`GM-07`), SE 프로세스 선택(`Waterfall`/`Agile`/`TDD`, `GM-08`~`GM-10`) | **`Experimenting`** | **상수값 `C`를 무엇으로 둘지 아직 모른다.** 코드 성숙도인지, 작업 분해·조율 구조인지, 적용할 SE 프로세스 특성인지 실측으로 찾아야 함 |
| **3. 코리코프 테스트 가치**<br>*(Khorikov Ch.4 §4.4.1)* | 이 테스트 스위트가 **진짜 회귀를 막고 리팩터링에 버티는가?** | $`V_{\text{test}} = P_{\text{reg}} \times R_{\text{ref}} \times F_{\text{fast}} \times M_{\text{maint}}`$, $`\text{Accuracy} = \text{Signal}/\text{Noise}`$ | **`Live Proxy`**<br>*(가드닝 적용)* | 도메인 유의성·의미적 리팩터링 내성처럼 자동화 불가능한 축을 사람 리뷰와 어떻게 분담할 것인가? 29개 형제 저장소로 확장할 가치가 있는가? |
| **4. DORA 4대 지표 + Rework**<br>*(Forsgren · DORA 2024)* | 변경이 **얼마나 빠르고 안정적으로 전달·복구되는가?** | `DF`(배포 빈도) · `LT`(리드 타임) · `CFR`(변경 실패율) · `MTTR`(복구 시간) · `Rework Rate` | **`Partial` · `Undecided`** | 프로덕션 배포가 없는 도구·카타 저장소에도 DORA를 변형 적용할 것인가, 아니면 실서비스(`24 toy-project`)에만 쓰고 나머지는 `Q_fix`·`E5`로 선을 그을 것인가? |
| **5. 보조 · 보류 축**<br>*(기둥 B · 기둥 C · SPACE · 토큰)* | **에이전트 마찰 · 커널 런타임 · 작업 흐름 · 비용**이 건강한가? | 기둥 B(`E_tool`, `V_plan`, `P_draft`, `B_hook`), 기둥 C(`R_net`, `R_tail`, `R_verdict`), SPACE 5축, 토큰 효율($`C_{\text{verified}}`$) | **`Partial` / `Undecided`** | `B_hook`·기둥 C 연결 후 실제 결함 예측력이 올라가는가? SPACE·토큰 효율은 채택할 것인가 버릴 것인가? |

---

## 3. 핵심 수식과 결합 원칙 (`How` — 현재 가설)

### 3.1 곱셈 비토(Veto) 공식 vs 병렬 관측 축 구분

코리코프 공식은 **어느 한 기둥이라도 `0`이면 테스트 전체 가치가 `0`으로 붕괴**하므로 곱셈 구조를 유지합니다.

```math
V_{\text{test}} = P_{\text{reg}} \times R_{\text{ref}} \times F_{\text{fast}} \times M_{\text{maint}} \in [0, 1]
```

반면 `3×3` 운영 위치, 미정 상수 `C`(코드 성숙도·에이전트 조율·SE 프로세스 후보 탐색 중), DORA 전달 안정성(`Q_fix` · `E1` · `E5`), 에이전트·런타임 기둥(B · C)은 **서로 다른 물리 단위와 트레이드오프를 가지므로 하나의 총점으로 합치지 않고 계층별 병렬 패널로 관측**하는 것이 현재 1차 가설입니다.

```math
\text{RepoHealth}(r) = \Big(\underbrace{\text{Cell}_{3\times 3}(r)}_{\text{운영 위치}},\; \underbrace{C_{\text{unknown}}(r)}_{\text{미정 상수 C 탐색}},\; \underbrace{V_{\text{test}}(r)}_{\text{테스트 가치 비토}},\; \underbrace{\text{DORA}_{\text{local/prod}}(r)}_{\text{안정성·복구}}\Big)
```

### 3.2 결합 방식 대안 비교 (실험 중 · 미확정)

| 대안 | 동작 방식 (`How`) | 판정 기준 (`Verify`) | 대가 및 한계 (`Limit`) |
| :--- | :--- | :--- | :--- |
| **A안 (현재 1차 가설 · 다축 병렬 + 3×3 오버레이)** | `3×3`은 변경 통제 분기판으로 고정하고, 각 저장소 카드 옆에 `+ C`(미정 상수 후보군: 코드 성숙도·SE 프로세스·조율 마찰), 코리코프 `V_test`(비토 경고), DORA 프록시(`Q_fix`·`E5`)를 독립 배지로 병기 | 실제 장애·재작업 핑퐁(`E1`·`E5`) 발생 시 4축 중 최소 1축이 사전에 `WATCH`/`BREACH`를 울리는지 30일 백테스트 | 한눈에 "1개 숫자"로 순위를 매길 수 없고, 읽는 사람이 4개 신호를 함께 해석해야 함 |
| **B안 (2단 계층 게이트 · `P0` 비토 중심)** | `P0`(코리코프 0 붕괴 · `G1`~`G12` 위반 · `③`/`⑥` 경보)만 즉시 차단/경보로 올리고, `P1`(상수 `C` 후보 래칫 · `Q_fix`)과 `P2`(DORA 추세 · SPACE)는 주간 회고 리포트로 분리 | 일일 알림 피로(Alert Fatigue) 0건 유지 + 치명 회귀 탈출 0건 | 저빈도 성숙 저장소(`⑦`)의 서서히 진행되는 부식(`GM-03`) 감지가 늦어질 수 있음 |
| **C안 (DORA 전면 도입 · 전 저장소 표준화)** | 모든 저장소에 릴리스 태그·이슈 생성~머지 리드타임·실패 복구 시간을 강제 계측해 DORA 4대 지표 통일 | 30개 저장소 중 몇 개에서 유의미한 표본(`>= 10` 배포/월)이 모이는지 실측 | 배포 개념이 없는 카타·문서·실험 저장소에 인위적 릴리스 절차를 억지로 붙이는 관료화 위험 |

---

## 4. 아직 잘 모르는 것들 — 열린 질문 메모 6선 (`Open Questions` & `Verify`)

> **로드맵을 미리 과설계하지 않고, 아직 답을 모르는 지점만 짧은 메모로 걸어 둡니다.**

| 번호 | 열린 질문 (메모) | 나중에 확인할 기준 (`Verify`) | 추적 카드 |
| :---: | :--- | :--- | :---: |
| **Q1** | **`3×3 + C`의 미정 상수값 `C`를 무엇으로 두어야 하는가?** (코드 성숙도 · 아키텍처 부식 · 에이전트 스케일링/오류 증폭 `GM-07` · 적용 SE 프로세스 `GM-08`~`GM-10` 중 무엇인가?) | `freeride`/`dev-tools` 실측 지표(`McCabe`, AST 피트니스, `G1`~`G12` 통과율, 변이 생존율)와 에이전트 조율·SE 프로세스별 실측을 5개 이상 저장소에 시험 적용해 실제 결함·수정 빈도(`Q_fix`)와 상관이 있는지 대조 | [`TODO-003`](./todo/003-metrics-design-3x3-alpha-khorikov-dora.md) |
| **Q2** | **코리코프 `V_test` 프록시를 `github-gardenning` 밖으로도 확장할 수 있는가?** | `V_test` AST 측정기를 타 Python/C/Java 저장소에 시험 적용 시 거짓 양성(정상 테스트를 brittle로 오탐) 비율과 실행 시간 측정 | [`TODO-003`](./todo/003-metrics-design-3x3-alpha-khorikov-dora.md) |
| **Q3** | **DORA 4대 지표를 이 워크스페이스에서 어디까지 써야 하는가?** | 프로덕션 대상(`24 toy-project`)과 비배포 도구·카타 저장소를 분리해 `DF`/`LT`/`CFR`/`MTTR` 중 실제 측정 가능·행동 변화 유도 지표만 선별 | [`TODO-003`](./todo/003-metrics-design-3x3-alpha-khorikov-dora.md) |
| **Q4** | **기둥 B(`B_hook`)와 기둥 C(`eBPF`)가 붙으면 앞선 지표와 중복되는가, 아니면 새로운 사각지대를 잡는가?** | `hook-blocks.jsonl` 연동(`TODO-002`) 및 `krayctl` 스냅샷 연동(`TODO-001`) 후 `Q_fix`·`E1`이 놓친 실패를 실제로 포착하는지 비교 | [`TODO-001`](./todo/001-ebpf-pillar-c-snapshot.md) · [`TODO-002`](./todo/002-hypothesis-shrinking-and-b-hook.md) |
| **Q5** | **SPACE 프레임워크(만족도·흐름 마찰)를 1인+AI 환경에서 가볍게 잴 방법이 있는가?** | 세션 회고·`V_plan`·`E_tool`·컨텍스트 전환 빈도가 실제 작업 마찰 체감과 일치하는지 2~4주 파일럿 기록으로 확인 | [`TODO-003`](./todo/003-metrics-design-3x3-alpha-khorikov-dora.md) |
| **Q6** | **토큰 효율(`Token Efficiency`)은 완전히 폐기할 것인가, 아니면 `비용 / 통과 AC`로 재도입할 것인가?** | `LOC/Token`은 기각 확정. `C_verified = 유효 비용 / 검증 통과 완료 단위`가 재작업 비용을 줄이는 데 실익이 있는지 표본 10건 이상 수집 후 결정 | [`TODO-003`](./todo/003-metrics-design-3x3-alpha-khorikov-dora.md) |

---

## 5. 실행 · 관측 명령 및 경계 (`Limit`)

### 현재 동작 중인 실험 도구 실행

```sh
garden report --format markdown                                             # 3x3 매트릭스 + 기둥 A/B/C 통합 관측 리포트
garden gate-audit --from-snapshot snapshots/baseline.json --format markdown # G1~G12 + E1~E8 + 코리코프 V_test 스코어카드
garden diff --base snapshots/baseline.json                                  # 기준 스냅샷 대비 3x3 셀 이동 및 지표 변화량
```

### 의도적으로 선을 긋는 경계 (`Limit`)

1. **단일 만능 점수 금지**: `3×3`, 미정 상수 `C`, 코리코프 `V_test`, DORA를 하나의 가중 평균 숫자로 뭉개지 않습니다.
2. **프록시와 본질의 구분**: 자동 계측되는 모든 숫자(`Q_fix`, `V_test`, `G1`~`G12`)는 **결정론적 프록시**이며, 도메인 유의성·제품 가치·아키텍처의 의미적 타당성은 사람 검토와 실전 반증으로만 확정합니다.
3. **실험 실패 허용**: 이 문서에 적힌 지표 후보(DORA 일부, SPACE, 토큰 효율 등)는 2~4주 실측에서 **행동을 바꾸지 못하거나 노이즈만 늘린다고 판명되면 즉시 기각하고 기각 사유를 남깁니다.**
