# 30개 저장소 통합 할 일 · 아키텍처 분기점 · 한계 Record (횡단 · 종단 · 3×3)

> 대문([`coralstay/README.md`](https://github.com/coralstay/coralstay/blob/main/README.md))의 **단일 통합 Record(SSOT)** 입니다.
> - **관심사 분리**: **`1. 횡단 관심사`**(전역 토대 · 구간 인터페이스)와 **`2. 종단 관심사`**(30개 저장소별 격리) 2대 영역으로 나누고, **파급 범위(3) × 실질 변경 빈도(3) = `3×3` 운영 매트릭스**와 **3대 에이전틱 관측 지표(`git log` · Claude 훅 · eBPF 런타임)** 로 통제 강도와 이상 신호를 관리합니다.
> - **학술·실증 근거 원문**: [`ref/README.md`](./ref/README.md) (`arXiv` 5편 · `DORA 2024` 공식 PDF 6종 로컬 격리 검증 + 고전 원전 DOI Record)
> - **우선순위 기준 (`P0 · P1 · P2`)**: [`requirements-engineering` · `P0/P1/P2` 결정론적 판정 기준표](https://github.com/coralstay/requirements-engineering/blob/main/docs/01-p1-lifecycle-gore-prioritization-and-traceability.md#3-우선순위-결정-p0--p1--p2-triage--정량-산정--wiegers--beatty-2013) (`[P0]` 필수 불변식·결함 차단 · `[P1]` 핵심 운영·가독성 · `[P2]` 확장·실험)
> - **착수 승격 규칙**: 실제 고빈도 실행 항목(`⑨`)은 대상 저장소의 `Backlog.md`(`backlog draft create`)로 승격해 Record 비대화를 막습니다 *(GitHub Issues는 외부 문의·제보 창구로만 사용합니다)*.

---

## 0. `3×3` 운영 매트릭스 · 학술 근거 · 계산식 · 3대 관측 실측

### 0.1 왜 `3×3`인가 — 논문 기반 수학적·인지적 근거 ([`ref/README.md`](./ref/README.md))

1. **일관성 공리를 만족하는 최소 격자 (`Cox 2008` · `Krisper 2021`, `GM-01` Fig. 9 p.8)**:
   - Cox(2008)는 리스크 매트릭스가 **약한 일관성(Weak Consistency) · 중간성(Betweenness) · 일관 채색(Consistent Coloring)** 3대 공리를 만족하려면 `3×3`이 선형 척도 × 3등급(`L/M/H`) 출력의 **최소 일관 격자**임을 보였습니다.
   - `4×4`·`5×5`로 칸을 늘려도 서열 척도의 구조적 한계(범위 압축·순위 역전)는 해결되지 않으며, 오히려 인간이 넓은 척도의 극단을 피하는 **`Centering Bias`(중앙 편향, `GM-01` p.7)** 와 경계 자의성만 커집니다.
2. **서열 산술 금지 ➔ 비율 척도 계산식 결합 (`Krisper 2021` p.7 · `Taggart & Wilke 2025`, `GM-02`)**:
   - 서열 라벨끼리 임의로 곱하는 계산(`High × Low`)은 수학적으로 무효이므로(`GM-01` p.7), **`3×3`은 행동·경보 분기판으로만 쓰고 실제 칸 배정과 경보는 아래 `0.3`의 비율 척도(Ratio Scale) 계산식**으로 판정합니다. 또한 경보 등급은 심각도·빈도가 오르는데 거꾸로 내려가지 않는 **단조성(`GM-02`)** 을 지켜야 합니다.
3. **작업 기억 상한 (`Cowan 2001/2010`) & 변경 지점 분리 (`Parnas 1972`)**:
   - 인간 작업 기억의 순수 청크 상한은 `~4`개이므로 축당 3단계(`저·중·고`)가 경계 혼동 없는 분류 상한입니다.
4. **질(Quality) 지표와 동시 변경·에이전트 하네스 실증 (`DORA 2024` `GM-05` · `Hrishikesh 2025` `GM-04` · `Le 2021` `GM-03` · `Aliabadi 2026` `GM-06`)**:
   - **DORA 2024 (`p.11`)** 는 `Change Failure Rate`와 **`Rework Rate`** 가 함께 **Software Delivery Stability** 단일 요인을 이룸을 실증했습니다 ➔ 고빈도 변경의 질을 `Q_fix`(실질 작업 대비 `fix:`/`revert` 비율)로 가릅니다.
   - **동시 변경 결합(`GM-04`)** 과 **아키텍처 부식(`GM-03`)** 은 결함·변경 유발을 직접 예측하며, **AI 코딩 에이전트 하네스 6주 실증(`GM-06`, 118건 실패 Record)** 은 문서 드리프트(`48/118`)가 최대 실패 유형이고 **결정론적 자동 검사만이 재발을 100% 차단**함을 보여 줍니다.

### 0.2 `3×3` 운영 매트릭스 (`파급 범위 × 실질 변경 빈도 W7`)

> **임계치**: 절차 메타 커밋(`chore(backlog):` · `Plan-Approved:` · `Merge PR`)을 제외한 **7일 실질 작업 커밋 수 $`W_7(r)`$** 기준 — `저빈도(Slow)` $`0 \le W_7 \le 2`$ · `중빈도(Medium)` $`3 \le W_7 \le 10`$ · `고빈도(Fast)` $`W_7 \ge 11`$ *(고빈도 저장소는 질 지표 $`Q_{\text{fix}}`$로 “좋은 고빈도” vs “나쁜 고빈도”를 추가 판별)*

| 파급 범위 \ 실질 변경 빈도 ($`W_7`$) | **저빈도 (`Slow`, 0~2회/7d)** | **중빈도 (`Medium`, 3~10회/7d)** | **고빈도 (`Fast`, 11회+/7d)** |
| :--- | :--- | :--- | :--- |
| **전역 횡단**<br>*(전 저장소 공통 파급)* | **① 헌법 · 토대 (정상 · 안정)**<br>3대 표준 · `P0/P1/P2` · 3신원 서명 · `bin`<br>➔ SSOT + ADR + 자동 린터/훅 고정 | **② 전역 진화 (계획적 개편)**<br>워크스페이스 규약·계층 재정비·새 린터 도입<br>➔ `Why·How·Verify·Limit` 합의 + 회귀 검증 | **③ 전역 위험 경보 (토대 불안정)**<br>전역 토대·서명·프로필이 수시로 흔들림<br>➔ **즉시 경계 고정·동결 검토** |
| **구간 횡단**<br>*(인접 저장소 경계 · 프로토콜)* | **④ 확정 계약 (안정 인터페이스)**<br>확정된 `layout.yaml` · `req-lint` · 커밋 트레일러<br>➔ 계약 테스트(`cli-audit` 등)로 회귀 차단 | **⑤ 설계 분기점 대기실 (핵심 실험)**<br>Apache Lucene · `CLI↔CLI` · `CLI↔웹` · LLM 배치(`?`)<br>➔ 비교 실측 후 ④(확정 계약)로 승격 | **⑥ 결합 마찰 경보 (경계 누수)**<br>인접 저장소 2~3곳이 매번 같이 깨지며 수정됨<br>➔ **인터페이스 분리·스키마 고정** |
| **단일 종단**<br>*(1개 저장소 내부 격리)* | **⑦ 성숙 · 보관 (안정)**<br>종결된 장애 RCA · 안정화된 실습 트랙<br>➔ 회귀 테스트 유지, 불필요한 변경 억제 | **⑧ 저장소 마일스톤 (기능·실험 단위)**<br>트랙 재구축(`databases` 3계층 등) · 중형 실험<br>➔ 본 문서 §2에서 갈무리 후 착수 | **⑨ 일상 애자일 실행 (정상 작업)**<br>단위 기능 · 버그 수정 · 문서 다듬기<br>➔ 대상 저장소 **`backlog/drafts/`** 승격 + $`Q_{\text{fix}}`$ 감시 |

- **정상 균형 대각선 (`① ➔ ⑤ ➔ ⑨`)**: 전역 토대는 느리게(①), 구간 분기점은 실험하며 중속으로(⑤), 단일 저장소 작업은 빠르게(⑨) 유지합니다.

### 0.3 3대 에이전틱 관측 기둥 및 지표별 계산식

#### 기둥 A · 코드 변경 · 절차 오버헤드 · 질 지표 (`git log` — **연결됨 · Live**)

임의의 저장소 $`r`$, 관측 기간 $`d \in \{7, 30\}`$일(기준 시각 `2026-12-11`)에 대해:
- $`C_d(r)`$: 기간 $`d`$ 동안의 전체 커밋 집합 *(자동 문서 동기화 발행 커밋 `docs(sync):`는 자기 참조 드리프트 방지를 위해 집계와 기준 시각 산출에서 제외)*
- $`P_d(r) \subseteq C_d(r)`$: 절차·상태 전이 메타 커밋 집합 (`chore(backlog):`, `Plan-Approved:`, `Merge pull request/branch`, `chore: TASK-|AO-|DRAFT-|work-order`)
- $`W_d^{\text{set}}(r) = C_d(r) \setminus P_d(r)`$: 실질 코드·문서·설계 작업 커밋 집합
- $`F_d(r) = \{ c \in W_d^{\text{set}}(r) \mid \text{subject}(c) \text{ matches } R_{\text{fix}} \}`$ — 여기서 정규식 $`R_{\text{fix}}`$는 `^(fix|revert|hotfix|bugfix)(\([^)]*\))?!?:|^Revert\s+"`
- $`D_{30}(r)`$: 최근 30일 중 저장소 $`r`$에 커밋이 1건 이상 발생한 날짜(`YYYY-MM-DD`) 집합

**1. 실질 변경 빈도 (*Effective Change Frequency*)**

```math
W_d(r) = |C_d(r) \setminus P_d(r)|
```

**2. 절차 오버헤드 비율 (*Process Commit Overhead*)** — 훅·백로그 절차 커밋이 전체 커밋에서 차지하는 비중:

```math
O_{\text{proc}}(r) = \frac{|P_{30}(r)|}{|C_{30}(r)|} \times 100\% \quad (|C_{30}(r)| > 0)
```

**3. 횡단 동시 변경 결합도 (*Temporal / Logical Coupling*, `Gall 1998` · `GM-04`)**

```math
K_{30}(r_i, r_j) = |D_{30}(r_i) \cap D_{30}(r_j)|, \qquad J_{30}(r_i, r_j) = \frac{|D_{30}(r_i) \cap D_{30}(r_j)|}{|D_{30}(r_i) \cup D_{30}(r_j)|} \times 100\%
```

**4. 질(Quality) 지표 — 실질 수정·되돌림 비율 (*Rework / Fix-Revert Proxy*, `DORA 2024` `GM-05` CFR+Rework 로컬 프록시)**

```math
Q_{\text{fix}}(r) = \frac{|F_{30}(r)|}{|W_{30}^{\text{set}}(r)|} \times 100\% \quad (|W_{30}^{\text{set}}(r)| > 0)
```

- **판독 기준**: 실질 작업 표본 $`W_{30} < 5`$이면 `low_sample`, 그 이상에서는 미반올림 원비율 기준 $`Q_{\text{fix}} \le 15\%`$ `healthy` · $`15\% < Q_{\text{fix}} \le 25\%`$ `watch` · $`Q_{\text{fix}} > 25\%`$ `rework_alert`(재작업 핑퐁 주의)로 판정합니다.
- **정직한 한계**: 정통 DORA CFR은 프로덕션 배포 실패율이며, $`Q_{\text{fix}}`$는 로컬 `git log` 기반 프록시이므로 커밋 접두어(`fix:`/`revert:`) 규약 준수도에 의존합니다 *(분모에서 절차 메타 커밋 $`P_{30}`$을 제거하지 않으면 `71~94%`의 메타 커밋이 분모를 부풀려 결함률이 과소 추정되는 교란이 발생함을 실측으로 확인함)*.

#### 기둥 B · 에이전트 훅 실행·마찰 통계 (`~/.claude/hooks-logs/` — **부분 연결 · Partial**)

**5. 도구 실패율 (*Tool Failure Rate*, `nerf-receipts.jsonl`)**

```math
E_{\text{tool}} = \frac{N_{\text{PostToolUseFailure}}}{N_{\text{PostToolUse}} + N_{\text{PostToolUseFailure}}} \times 100\%
```

**6. 계획 선행 위반률 (*Unplanned Edit Rate*, `pipeline/*.json`)**

```math
V_{\text{plan}} = \frac{S_{\text{edited\_before\_plan}}}{S_{\text{edited}}} \times 100\%
```

**7. 초안 승격률 (*Draft Promotion Rate*, `pipeline/*.json`)**

```math
P_{\text{draft}} = \frac{N_{\text{draft\_promote}}}{N_{\text{draft\_create}}} \times 100\%
```

**8. 훅 물리 차단률 (*Hook Block Rate*, 사각지대 — 현재 `측정 불가`)**

```math
B_{\text{hook}} = \frac{N_{\text{exit2}}}{N_{\text{PreToolUse}} + N_{\text{Stop}}} \times 100\%
```

- **확인된 관측 사각지대**: `require_active_task.py` · `pre_commit_check.py` · `protect_tests.py` · `config_guard.py` · `block_stop_if_dirty.py` 등 `sys.exit(2)` 차단 훅 대부분이 차단 횟수·사유를 JSONL 로그로 남기지 않아 현재 $`N_{\text{exit2}}`$는 **측정 불가** 상태입니다.

#### 기둥 C · 실서비스 런타임 장애·지연 빈도 (`26 ebpf` ↔ `24 react-next-...` — **미연결 · Not Connected**)

> **정직한 현황**: 현재 `26 ebpf-wire-to-code-tracer`는 자체 Rocky Linux VM 5대 검증 시나리오만 구동되며, **실제 운영 서비스가 될 `24 react-next-spring-postgresql-terraform-aws`와는 아직 연결되어 있지 않습니다.** 따라서 아래 3개 지표는 모두 **`미연결(측정 불가)`** 상태이며, 연동 시 적용할 공식만 선고정합니다.

**9. 커널 네트워크 드롭·재전송률 (*Kernel Drop & Retransmit Rate*)**

```math
R_{\text{net}} = \frac{N_{\text{kfree\_skb}(\text{reason}>2)} + N_{\text{tcp\_retransmit}}}{N_{\text{req}}} \times 100\%
```

**10. 커널 지연 꼬리 초과율 (*Kernel Queue Tail-Latency Rate*, `L5 dwell` · `L6 runq`)**

```math
R_{\text{tail}} = \frac{|\{ q \in Q \mid \text{dwell\_ns}(q) > \tau_5 \lor \text{runq\_ns}(q) > \tau_6 \}|}{|Q|} \times 100\%
```

**11. 병목·장애 판정 빈도 (*Verdict Fault Rate*)**

```math
R_{\text{verdict}} = \frac{N_{\text{VERDICT}\neq\text{OK}}}{N_{\text{traced\_req}}} \times 100\%
```

#### 테스트 품질 가치 공식 — 블라디미르 코리코프 《단위 테스트》 (`Ch.4 §4.4.1`, 소장 `#069` — **연결됨 · Live Proxy**)

**12. 좋은 단위 테스트 4대 기둥 곱셈 공식 (*Khorikov Test Value*, `SRC-06`)** — 4요소 모두 $`[0, 1]`$ 구간이며 **덧셈이 아니라 곱셈**이므로 단 1축이라도 $`0`$이면 전체 테스트 가치가 $`0`$으로 붕괴합니다:

```math
V_{\text{test}} = P_{\text{reg}} \times R_{\text{ref}} \times F_{\text{fast}} \times M_{\text{maint}} \quad \in [0, 1]
```

- **회귀 방지 ($`P_{\text{reg}}`$, `§4.1.1`)**: 테스트 중 실행되는 코드량 · 복잡도 · 도메인 유의성 (`garden gate-audit` 프록시: 변이 자가검증 수 × 활성 테스트/비자명 단언 하한 × 커버리지 비율).
- **리팩터링 내성 ($`R_{\text{ref}}`$, `§4.1.2`)**: 내부 구현 변경 시 거짓 양성(False Positive) 저항력 (`garden gate-audit` 프록시: 내부 private 패치·목 호출 상호작용 단언 없는 테스트 비율 × Flaky 무재실행 계수).
- **빠른 피드백 ($`F_{\text{fast}}`$, `§4.3`)**: `fast-gate`/`deep-gate` 분리 및 타임아웃 예산(`<= 5분`).
- **유지 보수성 ($`M_{\text{maint}}`$, `§4.3`)**: 테스트 평균 길이(`<= 50줄`), `# type: ignore`/`@unittest.skip` 억제 0건, 런타임 무의존성(`dependencies = []`).
- **`P0 · P1 · P2` 우선순위 연동 및 정직한 한계**: `P0`(필수 불변식·보안·파서)은 `V_test` 4축 모두 0 붕괴 금지 + 변이 검증 필수, `P1`(핵심 운영)은 리팩터링 내성·빠른 피드백 유지, `P2`(실험·확장)는 과도한 목 테스트 대신 핵심 동작만 검증합니다. 단, 도메인 유의성과 의미적 리팩터링 내성은 자동 계측으로 완전 대체할 수 없으므로 `garden gate-audit`의 수치는 **결정론적 프록시**로만 해석합니다.

**보조 공식 — 테스트 정확도 (`Ch.4 §4.2.1`)**

```math
\text{Test Accuracy} = \frac{\text{Signal (발견된 실제 버그 수 · 회귀 방지)}}{\text{Noise (허위 경보 수 · 리팩터링 내성 부족)}}
```

#### 후보 지표 (미확정 · 채택 여부 미정) — 토큰량 대비 출력물 (`Token Efficiency`)

> **현재 상태**: **사용 여부를 아직 정하지 않은 검토 보류 지표(`Undecided`)** 입니다. 단순 코드 줄 수 기반 토큰 효율(`LOC / Token`)은 아래 한계가 뚜렷해 채택하지 않으며, 추후 도입 여부 자체를 미결로 둡니다.

- **단순 `LOC / Token`의 3가지 한계**:
  1. **Goodhart의 법칙(코드 부풀리기)**: 출력 코드 줄 수를 분자로 놓으면 장황한 보일러플레이트·복붙 코드를 쏟아낼수록 점수가 올라가는 역효과가 생깁니다.
  2. **리팩터링 역설**: 중복 코드 200줄을 지워 단순화한 고품질 작업이 출력량 음수·0으로 최악의 점수를 받습니다.
  3. **토큰 성격·난이도 비대칭**: 프롬프트 캐시 입력 토큰과 신규 출력·추론 토큰의 비용·의미가 다르고, 치명적 버그 1줄 수정에 5만 토큰을 쓴 가치가 단순 CRUD 500줄 생성보다 훨씬 큽니다.

**추후 재검토 시 대안 후보 수식 (미확정)**

```math
C_{\text{verified}} = \frac{\text{유효 토큰 또는 비용 (USD)}}{\text{검증 통과 완료 단위 (Done Task 또는 통과 AC 수)}}
```

*(이 대안도 태스크 난이도 편차 한계가 남으므로 `기둥 A·B·C` 베이스라인이 충분히 쌓인 뒤 채택 여부를 다시 판단합니다.)*

### 0.4 실측 스냅샷 · 재현 및 자동 동기화 CLI ([`metrics/`](./metrics/) · [`garden/`](./garden/))

> 아래 기둥 A·B·C 지표와 `~/central-docs/MANIFEST.json` 입력, `3×3` 판정은 외부 의존성 없는 Python 3.9+ 컴포넌트 패키지([`metrics/`](./metrics/) · [`garden/`](./garden/) · [`tests/`](./tests/))로 언제든 동일하게 재현·갱신·검증할 수 있습니다.
> ```sh
> python3 -m garden sync                     # 아래 AUTO 마커 블록을 실측 입력으로 멱등 갱신
> python3 -m garden check                    # 드리프트·링크·절대경로·미러·단조성 게이트 판정 (exit 0/1)
> python3 -m metrics --format markdown       # 3×3 표 + 3대 기둥 + MANIFEST.json 단독 출력 (--format json / --as-of 지원)
> python3 -m unittest discover -s tests -v   # 결정론적 단위·멱등성 테스트 실행
> ```

<!-- AUTO:BEGIN METRICS_SNAPSHOT -->
#### 3대 에이전틱 관측 실측 스냅샷 (`2026-12-12 21:18 +0900`)

> 저장소 `30개` · 최근 `30일` 총 커밋 `900건` (절차 메타 `484건` `53.8%` + 실질 작업 `416건`, `fix:`/`revert` `40건` · 전역 `Q_fix=9.6%`)

##### 기둥 A — `git log` 실질 변경 빈도 · 절차 비중 · 질 지표 (`3×3`)

| 저장소 | 7d | `W7` | 30d | `W30` | `O_proc%` | `Fix` | `Q_fix%` | `3×3` 셀 | 질 판정 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `github-gardenning` | 68 | **68** | 69 | 69 | `0.0%` | 8 | `11.6%` | `③` ⚠️ | `healthy` |
| `coralstay` | 48 | **48** | 51 | 50 | `2.0%` | 0 | `0.0%` | `③` ⚠️ | `healthy` |
| `central-docs` | 41 | **41** | 52 | 52 | `0.0%` | 0 | `0.0%` | `③` ⚠️ | `healthy` |
| `dev-toolchain` | 28 | **16** | 107 | 36 | `66.4%` | 1 | `2.8%` | `③` ⚠️ | `healthy` |
| `doctree` | 10 | **10** | 15 | 14 | `6.7%` | 1 | `7.1%` | `⑤` | `healthy` |
| `react-next-spring-postgresql-terraform-aws` | 32 | **9** | 76 | 21 | `72.4%` | 7 | `33.3%` | `⑧` | `rework_alert` |
| `central-docs-collector` | 9 | **9** | 18 | 18 | `0.0%` | 2 | `11.1%` | `②` | `healthy` |
| `freeride` | 9 | **9** | 13 | 13 | `0.0%` | 2 | `15.4%` | `⑤` | `watch` |
| `claude-code-agile-hooks` | 73 | **6** | 147 | 24 | `83.7%` | 3 | `12.5%` | `⑤` | `healthy` |
| `upkeep` | 18 | **6** | 77 | 16 | `79.2%` | 1 | `6.2%` | `②` | `healthy` |
| `ebpf-wire-to-code-tracer` | 10 | **6** | 10 | 6 | `40.0%` | 1 | `16.7%` | `⑤` | `watch` |
| `engineering-baselines` | 6 | **6** | 6 | 6 | `0.0%` | 1 | `16.7%` | `②` | `watch` |
| `engineering-standards` | 6 | **6** | 6 | 6 | `0.0%` | 0 | `0.0%` | `②` | `healthy` |
| `requirements-engineering` | 6 | **6** | 6 | 6 | `0.0%` | 1 | `16.7%` | `②` | `watch` |
| `bin` | 5 | **5** | 5 | 5 | `0.0%` | 0 | `0.0%` | `②` | `healthy` |
| `omnivim` | 4 | **4** | 10 | 9 | `10.0%` | 1 | `11.1%` | `⑧` | `healthy` |
| `handcrafted-python` | 3 | **3** | 11 | 11 | `0.0%` | 1 | `9.1%` | `⑧` | `healthy` |
| `databases` | 3 | **3** | 6 | 6 | `0.0%` | 2 | `33.3%` | `⑧` | `rework_alert` |
| `handcrafted-cpp` | 3 | **3** | 5 | 5 | `0.0%` | 2 | `40.0%` | `⑧` | `rework_alert` |
| `media-orchestrator` | 3 | **3** | 3 | 3 | `0.0%` | 0 | `0.0%` | `⑧` | `low_sample` |
| `source-header` | 4 | **2** | 74 | 10 | `86.5%` | 1 | `10.0%` | `①` | `healthy` |
| `coding-style-refactoring-principles` | 2 | **2** | 4 | 4 | `0.0%` | 1 | `25.0%` | `⑦` | `low_sample` |
| `cloud-devops` | 2 | **2** | 3 | 3 | `0.0%` | 1 | `33.3%` | `⑦` | `low_sample` |
| `networking` | 2 | **2** | 2 | 2 | `0.0%` | 1 | `50.0%` | `⑦` | `low_sample` |
| `software-architecture` | 2 | **2** | 2 | 2 | `0.0%` | 1 | `50.0%` | `⑦` | `low_sample` |
| `coralstay-software-factory` | 10 | **1** | 34 | 6 | `82.4%` | 0 | `0.0%` | `④` | `healthy` |
| `troubleshooting` | 8 | **1** | 16 | 1 | `93.8%` | 0 | `0.0%` | `⑦` | `low_sample` |
| `handcrafted-java` | 1 | **1** | 2 | 2 | `0.0%` | 1 | `50.0%` | `⑦` | `low_sample` |
| `agent-orchestrator` | 2 | **0** | 54 | 9 | `83.3%` | 0 | `0.0%` | `④` | `healthy` |
| `coding-agent-git-commit-tool` | 1 | **0** | 16 | 1 | `93.8%` | 0 | `0.0%` | `④` | `low_sample` |

##### 횡단 동시 변경 결합 상위 쌍 (`K_30` · `J_30`)

| 동시 변경 (`K_30`) | 결합률 (`J_30`) | 저장소 쌍 |
| :---: | :---: | :--- |
| `9일` | `75.0%` | `claude-code-agile-hooks` ↔ `dev-toolchain` |
| `9일` | `75.0%` | `claude-code-agile-hooks` ↔ `react-next-spring-postgresql-terraform-aws` |
| `8일` | `66.7%` | `dev-toolchain` ↔ `react-next-spring-postgresql-terraform-aws` |
| `7일` | `70.0%` | `dev-toolchain` ↔ `upkeep` |
| `7일` | `63.6%` | `claude-code-agile-hooks` ↔ `upkeep` |
| `6일` | `60.0%` | `coralstay-software-factory` ↔ `dev-toolchain` |
| `6일` | `54.5%` | `agent-orchestrator` ↔ `dev-toolchain` |
| `6일` | `54.5%` | `agent-orchestrator` ↔ `react-next-spring-postgresql-terraform-aws` |
| `6일` | `54.5%` | `claude-code-agile-hooks` ↔ `coralstay-software-factory` |
| `6일` | `50.0%` | `agent-orchestrator` ↔ `claude-code-agile-hooks` |

##### 기둥 B — Claude 훅 통계 (`status: partial`)

| 지표 | 실측값 | 세부 수치 |
| :--- | :---: | :--- |
| 도구 실패율 (`E_tool`) | **2.26%** | `PostToolUseFailure=689` / `30489` · 상위 실패: `Bash` 661, `Read` 19, `WebFetch` 4 |
| 계획 선행 위반률 (`V_plan`) | **35.00%** | `7 / 20` 편집 세션 (총 `25`세션) |
| 초안 승격률 (`P_draft`) | **72.38%** | `131 / 181` |
| 훅 물리 차단률 (`B_hook`) | **측정 불가** | `hook-blocks.jsonl` 미생성 ([`agile-hooks DRAFT-15`](https://github.com/coralstay/claude-code-agile-hooks/tree/main/backlog/drafts) 대기) |

##### 기둥 C — 실서비스 `eBPF` 런타임 장애 빈도 (`status: not_connected`)

| 지표 | 실측값 | 비고 |
| :--- | :---: | :--- |
| 커널 드롭·재전송률 (`R_net`) | **측정 불가** | 26 `ebpf-wire-to-code-tracer` ↔ 24 실운영 타겟 미연결 ([`ebpf DRAFT-4`](https://github.com/coralstay/ebpf-wire-to-code-tracer/tree/main/backlog/drafts) 연동 예정) |
| 커널 큐 지연 초과율 (`R_tail`) | **측정 불가** | 대상: `react-next-spring-postgresql-terraform-aws` |
| 병목·장애 판정 빈도 (`R_verdict`) | **측정 불가** | `traced_requests=0` |

##### 연결 입력 — `~/central-docs/MANIFEST.json` (`status: live`)

| 항목 | 실측값 | 비고 |
| :--- | :---: | :--- |
| 수집 파일 (전체 / 비-혼입) | **`1,933`** / `1,933` | 비-혼입 `.md=1,644` · 비-MD=`289` · `workspace=1,445` · `.opensource` 혼입=`0` |
| 영구 보존 프롬프트 (Append-only) | **`5,217건`** | 이전 아카이브 승계 `120건` |
| L4 실행 궤적 · Git 커밋 | **`63세션`** / `1,191커밋` | 총 `62,297` 스텝 |
| 핵심 결정·메모리 · 민감정보 정화 | **`417건`** / `49,419치환` | 스냅샷 시각 `2026-12-11T16:00:25.515875+09:00` |
| 5계층 분포 (`L0`~`L4`) | `5계층` | `L0-system-policy`=61 · `L1-repo-context`=655 · `L2-skills-tools`=175 · `L3-intent-prompts`=962 · `L4-execution-trace`=80 |
<!-- AUTO:END METRICS_SNAPSHOT -->

---

## 1. 횡단 관심사 (`Cross-Cutting Concerns` — 전역 토대 · 구간 인터페이스)

여러 저장소에 공통으로 파급되는 **① 저빈도 공학 표준 토대**와 **⑤ 중빈도 아키텍처 분기점**을 분리해 관리합니다.

### 1.1 전역 횡단 · 저빈도 (`①`) — 3대 공학 표준 원서 심화

> [!IMPORTANT]
> **아래 표준 문서는 참고용(Reference)일 뿐이며, 작성자는 닐 포드(Neal Ford)와 마틴 파울러(Martin Fowler)의 아키텍처 정의를 따릅니다.** *(바꾸기 어려운 중요한 결정들 · 모든 아키텍처 결정은 트레이드오프 · How보다 Why · 피트니스 함수 기반 진화적 아키텍처 — [Martin Fowler](https://martinfowler.com/architecture/) · [Fundamentals of Software Architecture](https://fundamentalsofsoftwarearchitecture.com/) · [Evolutionary Architecture](https://evolutionaryarchitecture.com/))*

상세 원서 인벤토리·장절 색인·실무 템플릿은 [`engineering-standards/README.md`](https://github.com/coralstay/engineering-standards/blob/main/README.md)에서 관리하며, 이 섹션이 워크스페이스 전역의 **3대 공학 표준 원서 심화 단일 로드맵(SSOT)** 입니다 *(실제 보유 원서·공식 실러버스 PDF 5종 `.gitignore` 격리 본문 직접 대조)*.

- [ ] **`[P1]` `①` 1. `SWEBOK® Guide V4.0a` 원서 챕터별 심화 문서화** (`raw/swebok-v4.pdf`, 411쪽) — 핵심 KA(`Ch 01 Requirements` · `Ch 02 Architecture` · `Ch 04 Construction` · `Ch 05 Testing` · `Ch 06 Operations` · `Ch 08 SCM` · `Ch 12 Quality` · `Ch 13 Security` · `Ch 16 §9.6 AI & SE`) 및 `Appendix B` 국제 표준 매핑 정독 후 챕터별 실전 기준서·체크리스트 작성
- [ ] **`[P1]` `①` 2. `PMBOK® Guide 8th Edition` 원서 도메인별 심화 문서화** (`raw/PMBOK-8th.pdf`, 335쪽) — Part 1(가치 전달 시스템 · 6대 원칙 · 5대 Focus Areas) 및 Part 2(7개 성과 도메인 × 40개 프로세스 · 4단계 테일러링 · `Appendix X3` AI) 전수 정독 후 `Backlog.md` · ADR · Agent OS 거버넌스 기준 고도화
- [ ] **`[P1]` `①` 3. `Software Testing` 표준 원문 기반 심화 기준서 및 검증 규칙 작성** (`raw/istqb-ctfl-v4.pdf` · `raw/istqb-ct-ai-v2.pdf` · `raw/owasp-asvs-5.0.0.pdf`) — `ISO/IEC/IEEE 29119`(+ `TR 29119-11` AI) · `ISTQB CTFL v4.0.1` · `ISTQB CT-AI v2.0 GA`(Test Oracles · GenAI/LLM Red Teaming · Metamorphic/Drift/Back-to-Back Testing) · `IEEE Std 1012-2024` · `OWASP ASVS v5.0.0`(`V1~V17`) 정독 후 프로젝트별 테스트 기준서·자동 감사 규칙 확립

### 1.2 구간 횡단 · 중빈도 (`⑤`) — 아키텍처 분기점 대기실 (`Why · How · Verify · Limit`)

대문 흐름도에 표시한 참고 코드 선별 구조와 `❓` 미결 설계 질문들은 임의로 기술 스택을 고정하지 않고 **`Why(문제) · How(후보별 원리) · Verify(실측 기준) · Limit(대가·한계)`** 기준으로 비교 실험한 뒤 확정 계약(`④`)으로 승격합니다.

#### 🔍 `[P1]` `⑤` 참고 코드 검색·선별 경계 (`STEP 1 PICK ➔ STEP 2 ORCH` · Apache Lucene)
- **영향 구간**: `05~14 freeride` ➔ `20 agent-orchestrator`
- **왜 필요한가 (`Why`)**: 텍스트로 이루어진 모든 파일을 실행 코드로 옮겨 축적할수록 전체 코드를 프롬프트에 다 넣으면 토큰 폭증·문맥 오염이 생기고, 외부 상주 벡터 DB를 띄우면 로컬 무데몬 원칙이 깨집니다.
- **후보 및 동작 원리 (`How`)**: 단일 JVM(`agent-orchestrator`, Java 25) 내부에 서버 데몬 없이 내장되는 **Apache Lucene**(역색인·`BM25`·코드 식별자 토큰 검색)으로 태스크 카드 요구사항에 맞는 검증 코드·주의사항(`PITFALLS`)만 선별해 프롬프트에 주입합니다 (`DRAFT-9`).
- **무엇으로 확인하는가 (`Verify`)**: 대표 태스크별 목표 코드 재현율(`Recall@K`), 무차별 주입 대비 토큰 절감률 및 의도 드리프트·재작업 감소율, 로컬 색인·조회 지연(`ms`)을 실측합니다.
- **적용 경계 및 한계 (`Limit`)**: 외부 검색 클러스터·상주 벡터 DB 데몬 없이 임베디드 Lucene 역색인으로 경계를 제한하며, 추상적 의미 유사도 한계는 `BM25` 베이스라인 실측 후에만 확장 여부를 판단합니다.

#### 🔌 `[P1]` `⑤` CLI ↔ CLI 파이프라인 프로토콜 선택
- **영향 구간**: `02 bin` 등록 자체 CLI 18종(`doctree` ↔ `req-lint` ↔ `cli-audit` ↔ `work-order` ↔ `agent-orchestrator` ↔ `source-header` ↔ `central-docs`)
- **왜 필요한가 (`Why`)**: 18종 자체 CLI가 셸 문자열 파싱으로만 얽히면 스키마 깨짐과 부분 실패 추적이 어렵습니다.
- **후보 및 동작 원리 (`How`)**:
  1. **파일 Record(`Markdown`·`TSV`·`Git`)**: 영속 감사성 최고, 지연 큼
  2. **`stdio JSONL` 파이프**: 무데몬·저지연 스트리밍
  3. **`Unix Socket` / `JSON-RPC(MCP)` · `gRPC`**: 강타입 양방향 호출
- **무엇으로 확인하는가 (`Verify`)**: 스키마 불일치 검출률, 프로세스 비정상 종료(`SIGKILL`) 시 상태 복구 가능성, 호출당 오버헤드(`ms`)를 비교합니다.
- **적용 경계 및 한계 (`Limit`)**: 로컬 단일 머신 환경에 불필요한 브로커 데몬 상주를 피하고, 감사 추적이 필요한 경계는 파일 Record를 유지합니다.

#### 🌐 `[P2]` `⑤` CLI·데몬 ↔ 웹페이지 프로토콜 선택
- **영향 구간**: `20 agent-orchestrator` · `26 ebpf-wire-to-code-tracer` ↔ `24 Next.js` · `30 trace_dashboard`
- **왜 필요한가 (`Why`)**: `krayctl`/`tracer_daemon` 나노초 계측치와 `agent-orchestrator` 격리 실행 상태를 웹 대시보드로 전달할 때 폴링 지연과 연결 복잡도가 충돌합니다.
- **후보 및 동작 원리 (`How`)**:
  1. **정적 `JSON/SVG` 스냅샷**: 서버리스·재현성 최고
  2. **`REST + SSE`**: HTTP 기반 단방향 실시간 로그·텔레메트리 스트림
  3. **`WebSocket` / `gRPC-Web`**: 웹에서 프로세스 중단·제어까지 양방향 수행
- **무엇으로 확인하는가 (`Verify`)**: 초당 이벤트 처리량, 연결 단절 재연결 복구성, 브라우저·프록시 디버깅 단순성을 실측합니다.
- **적용 경계 및 한계 (`Limit`)**: 웹 UI에서 에이전트/트레이서 제어(`kill`/필터 변경)를 허용할지 읽기 전용 관측만 허용할지에 따라 단방향(`SSE`) vs 양방향(`WS`) 경계를 확정합니다.

#### 🤖 `[P0]` `⑤` 파이프라인 구간별 LLM 에이전트 배치 (`? 여기에 꽂을까 말까?`)
- **영향 구간**: `06 doctree`(인제스천) · `19~22 Agent OS`(태스크/심판) · `26 ebpf`(커널 RCA)
- **왜 필요한가 (`Why`)**: 모든 단계에 LLM을 꽂으면 비용·지연·비결정성(환각)이 폭증하고, 반대로 정적 정규식만 쓰면 비정형 텍스트 파일·장애 맥락 해석에서 한계가 발생합니다.
- **후보 및 동작 원리 (`How`)**:
  1. **인제스천(`STEP 1`)**: OCR 정규식 vs 2단 VLM·LLM 코드 구조화
  2. **태스크·심판(`STEP 2`)**: 무-LLM 훅·단위 테스트 게이트 vs 격리 LLM 태스크 분해·의미 리뷰
  3. **커널 RCA(`STEP 3`)**: 임계치 `[VERDICT]` vs RCA 초안 에이전트
- **무엇으로 확인하는가 (`Verify`)**: 결정론적 게이트 단독 베이스라인 대비 결함 포착 증가분(`Recall`), 오탐·환각률, 건당 비용(`$1` 상한)·지연 시간을 대조합니다.
- **적용 경계 및 한계 (`Limit`)**: 바이트 채점(`omnivim`), 요구사항 문법·추적 린트(`req-lint`), CLI 계약 감사(`cli-audit`), 서명·브랜치 격리(`agile-hooks`), 헤더 린트(`source-header`), 체크섬·컴파일 검증 등 **결정론적으로 판정 가능한 게이트에는 LLM을 절대 꽂지 않습니다.**

---

## 2. 종단 관심사 (`Vertical Concerns` — 30개 저장소별 한계 · 아이디어 · 해야 할 일)

> 개별 저장소 내부에 격리된 한계·아이디어·할 일을 `1계층 ~ 4계층` 순으로 정리합니다. 실제 착수 시 `backlog/` 보유 저장소는 `backlog/drafts/`로 승격합니다.

<details open>
<summary><strong>1계층 — 기반 플랫폼 · 역할: 런타임 고정, 통합 CLI 허브, 하드웨어 서명 분리, 프로필 대문 (01 ~ 04)</strong></summary>

### 01. `dev-toolchain` (`backlog/` 있음 · `②/③` 토대 안정화 점검)
- **하지 못한 한계**:
  - `[P1]` `~/githubs` 외부 형제 저장소(`~/github-gardenning`, `~/central-docs`)는 아직 `workspace/repos.tsv` 담당 테이블 범위 밖에 있어 `dev-toolchain workspace owner` 조회 시 `unknown`으로 반환됨.
  - `[P1]` `1계층` 토대 저장소임에도 높은 실질 변경 빈도(`W7`, `O_proc`, `agile-hooks`·타겟과의 동시 변경 결합 — 최신 수치는 상단 `§0.4` 실측 표 참조)를 보여 기준선 동결 시점 점검이 필요함.
- **아이디어**: `[P2]` 형제 아카이브·설계 저장소까지 포함한 워크스페이스 소유권·심링크 감사 범위 확장 여부 검토.
- **해야 할 일**:

### 02. `bin`
- **하지 못한 한계**:
- **아이디어**:
- **해야 할 일**:

### 03. `upkeep` (`backlog/` 있음 · `②` 초기 안정화)
- **하지 못한 한계**:
- **아이디어**:
- **해야 할 일**:

### 04. `coralstay`
- **하지 못한 한계**: `[P2]` `.github-profile` 저장소 자체에는 `backlog/`가 없어 초안·아이디어는 이 문서(`github-gardenning/PROJECT_LIMITS_AND_IDEAS.md`)에서 먼저 갈무리함 (`owner: antigravity`).
- **아이디어**: `[P1]` 대문은 첫 방문자도 10초 안에 전체 큰 그림(워킹 스켈레톤 · 반복·점진적 애자일 · 진화적 아키텍처)과 `CLI · 프롬프트` 실험 의도를 이해할 수 있게 담백하게 유지하고, 세부 로드맵·분기점·한계는 본 통합 Record로 연결.
- **해야 할 일**:

</details>

<details open>
<summary><strong>2계층 — 지식 코드화 · 실행 검증 · 역할: 책·문서 원문의 코드화 및 다언어·DB·클라우드·아키텍처·네트워크 실험 (05 ~ 15)</strong></summary>

### 05. `freeride`
- **하지 못한 한계**: `[P2]` 9개 확장 스캐폴딩 트랙(`handcrafted-ts`·`math`·`it-certifications`·`law`·`business`·`real-estate`·`architecture`·`learning`·`research`)에 텍스트 원문 파일·PDF 코퍼스는 적재되어 있으나, 이를 실행·단위 테스트 코드(`practice/`)로 변환하는 작업은 아직 초기 스캐폴딩 단계임.
- **아이디어**: `[P2]` 분야와 무관하게 텍스트로 이루어진 원문 파일의 개념·산식·제약 조건을 `main.*` + `test.*` 검증 코드 패키지로 변환해 축적하고, 하류 태스크 실행 시 역색인 검색(`Apache Lucene`)으로 필요한 코드만 선별 주입.
- **해야 할 일**: `[P2]` `⑧` 확장 스캐폴딩 트랙 원문을 `practice/` 표준 단위 테스트 패키지로 순차 코드화하기.

### 06. `doctree` (`backlog/` 있음)
- **하지 못한 한계**: `[P0]` 2단 VLM 전사 품질 검증에서 근거로 삼았던 `EAR 0%`(외란율 0%) 실험 설계가 잘못되어 전사 무왜곡이 타당하게 입증되지 않은 상태.
- **아이디어**: `[P1]` 텍스트 기반 파일·PDF 전사 시 결정론적 파서(OCR·정규식)만 둘 경계와 2단 VLM·LLM 구조화를 거칠 경계를 오류율·비용 실측치로 분리 (`doctree` `DRAFT-1`).
- **해야 할 일**: `[P0]` `⑧` `handcrafted-python`과 연결된 OCR·VLM 전사 검증 실험 설계를 다시 잡고 재실험·재측정하기.

### 07. `handcrafted-python`
- **하지 못한 한계**: `[P0]` 기존 100쪽 통제 실험의 `EAR 0%`(외란율 0.00%) 결과는 실험 설계 자체가 잘못되어 유효한 실증 근거로 쓸 수 없음.
- **아이디어**:
- **해야 할 일**: `[P0]` `⑧` 잘못 설계된 `EAR 0%` 전사 검증 실험을 처음부터 다시 설계하고 재수행하기.

### 08. `handcrafted-cpp`
- **하지 못한 한계**:
- **아이디어**:
- **해야 할 일**:

### 09. `handcrafted-java`
- **하지 못한 한계**:
- **아이디어**:
- **해야 할 일**:

### 10. `databases`
- **하지 못한 한계**: `[P1]` 단일 `main.sql`/`test.sql` 카타 틀만으로는 DB 설정(`config`) 파라미터 조정과 2-세션 동시성(MVCC·락·격리수준) 실험을 표현하기에 제약이 있음.
- **아이디어**: `[P1]` 개념(엔티티·관계) · 논리(데이터 모델·정규화·SQL) · 물리(스토리지·인덱스·트랜잭션·설정 `config`) 3계층 관점으로 다양한 DBMS를 해석하고, 컨피그 A/B 대조 및 다중 세션 시나리오 실험 구조 검토.
- **해야 할 일**: `[P1]` `⑧` 개념·논리·물리 3계층 기반 SQL·기능·`config` 실험 구조 구체화.

### 11. `cloud-devops`
- **하지 못한 한계**: `[P2]` 구 `devOps-LifeCycle`에서 분할 후 순수 `doctree handcrafted` 스켈레톤 리셋 상태.
- **아이디어**: `[P2]` 클라우드(AWS)·컨테이너(Docker/K8s/Podman)·관찰성·신뢰성 원서 9권 + 공식문서 3종 기반으로 재구축.
- **해야 할 일**:

### 12. `software-architecture`
- **하지 못한 한계**: `[P2]` 신규 분할·스캐폴딩 초기 상태.
- **아이디어**: `[P2]` 소프트웨어 아키텍처·대규모 분산 시스템(DDIA)·확장성·API 설계 10권 기반 트레이드오프 분석 및 분산 패턴 실험 구축.
- **해야 할 일**:

### 13. `networking`
- **하지 못한 한계**: `[P2]` 신규 분할·스캐폴딩 초기 상태.
- **아이디어**: `[P2]` HTTP·데이터통신·통신이론·멀티미디어 4권 및 HTTP/TLS RFC 표준 기반 프로토콜·프레이밍 실험 구축(`ebpf-wire-to-code-tracer` 계측 해석과 연계).
- **해야 할 일**:

### 14. `coding-style-refactoring-principles`
- **하지 못한 한계**:
- **아이디어**:
- **해야 할 일**:

### 15. `omnivim`
- **하지 못한 한계**:
- **아이디어**:
- **해야 할 일**:

</details>

<details open>
<summary><strong>3계층 — 공학 기준 · 요구공학 · Agent OS · 역할: 표준 참고 Record, 요구사항·CLI 감사, 백로그 격리 실행 및 정책 게이트 (16 ~ 23)</strong></summary>

### 16. `engineering-standards`
- **하지 못한 한계**: `[P1]` 3대 공학 표준 원서 PDF 5종 기반 상위 기준서는 정리되었으나 챕터·도메인별 심화 기준서 및 테스트 규칙은 단계적 작성 예정.
- **아이디어**: `[P1]` 참고용 Record로 유지하되 아키텍처 판단은 닐 포드·마틴 파울러 정의를 준용.
- **해야 할 일**: 상단 [`1.1 전역 횡단 · 저빈도 (①) — 3대 공학 표준 원서 심화`](#11-전역-횡단--저빈도---3대-공학-표준-원서-심화) 단일 체크리스트에서 통합 관리.

### 17. `requirements-engineering`
- **하지 못한 한계**:
- **아이디어**: `[P1]` `P0 · P1 · P2` 우선순위 판정 기준(`docs/01-p1-...`)을 전 저장소 백로그 트리아지 기준으로 활용.
- **해야 할 일**:

### 18. `engineering-baselines`
- **하지 못한 한계**:
- **아이디어**: `[P1]` `bin/` 등록 자체 CLI 18종 대상 `cli-audit --strict` 일괄 감사 정례화.
- **해야 할 일**:

### 19. `coralstay-software-factory` (`backlog/` 있음)
- **하지 못한 한계**: `[P1]` 파이프라인 내 CLI 도구 간 결합 프로토콜, CLI·데몬 ↔ 웹 대시보드 간 프로토콜, 각 파이프라인 경계별 LLM 에이전트 투입 기준(`? 여기에 꽂을까 말까?`)이 단일 ADR로 확정되지 않음.
- **아이디어**: `[P0]` 무-LLM 결정론적 하드 게이트로 고정할 경계와 격리 LLM 에이전트를 심을 경계를 비용(`$1` 상한)·지연·환각 위험 실측치로 판별하는 아키텍처 의사결정 매트릭스 수립 (`coralstay-software-factory` `DRAFT-1`).
- **해야 할 일**: `[P1]` `⑤` 상단 `1.2` 분기점 기준 SDD/ADR 작성 및 프로토타입 벤치마크 수행.

### 20. `agent-orchestrator` (`backlog/` 있음)
- **하지 못한 한계**:
  - `[P1]` 상류(`freeride` · `doctree`)에서 축적한 검증 코드·주의사항(`PITFALLS`) 중 현재 태스크에 필요한 코드만 골라 주입할 결정론적 검색·선별기가 아직 연결되지 않음.
  - `[P2]` 격리 워크트리 프로세스 실행 상태와 `Verdict` 판정 결과를 외부 CLI나 웹 대시보드에 스트리밍하는 표준 인터페이스가 없음.
- **아이디어**:
  - `[P1]` 단일 JVM(Java 25) 내부에 임베디드 **Apache Lucene**(역색인·`BM25`)을 두어 상위 참고 코드 선별 주입 (`agent-orchestrator` `DRAFT-9`).
  - `[P2]` `stdio JSONL` 이벤트 스트림 또는 `SSE` 읽기 전용 상태 엔드포인트 경량 노출 검토.
- **해야 할 일**: `[P1]` `⑤` `DRAFT-9` 기준 임베디드 Apache Lucene 색인·조회 포트 설계 및 목표 스니펫 `Recall@K`·토큰 절감률 실측.

### 21. `claude-code-agile-hooks` (`backlog/` 있음 · `⑤/⑥` 동시변경 경보)
- **하지 못한 한계**:
  - `[P0]` **`sys.exit(2)` 차단 이벤트 로깅 사각지대**: `require_active_task.py` · `pre_commit_check.py` · `protect_tests.py` · `config_guard.py` · `block_stop_if_dirty.py` 등 물리 차단 훅이 차단 횟수·사유를 로그 파일에 남기지 않아 훅 물리 차단률($`B_{\text{hook}}`$) 측정 불가.
  - `[P1]` 절차 커밋 오버헤드($`O_{\text{proc}} = 81.8\%`$) 및 `dev-toolchain`·`react-next-...`와 30일 중 `9일` 동시 변경 결합(`⑥` 경보).
- **아이디어**: `[P1]` 훅별 `exit 2` 차단 사유·대상 도구·세션 ID를 경량 JSONL(`~/.claude/hooks-logs/hook-blocks.jsonl`)에 기록해 훅 마찰률($`B_{\text{hook}}`$) 실측 (`owner: claude` 담당 — **`DRAFT-15` 발행 완료**).
- **해야 할 일**: `[P1]` `⑤` **`DRAFT-15`**(`claude` 담당 인계): 물리 차단 훅(`exit 2`) JSONL 통계 로깅 및 $`B_{\text{hook}}`$ 집계 구현.

### 22. `coding-agent-git-commit-tool` (`backlog/` 있음)
- **하지 못한 한계**:
- **아이디어**:
- **해야 할 일**:

### 23. `source-header` (`backlog/` 있음)
- **하지 못한 한계**:
- **아이디어**:
- **해야 할 일**:

</details>

<details open>
<summary><strong>4계층 — 타겟 워크로드 · 커널 관측 · 장애 · 공개 Record · 역할: 풀스택/폴리글랏 검증, eBPF 나노초 실측, 장애 재현, 공개 아카이브 (24 ~ 30)</strong></summary>

### 24. `react-next-spring-postgresql-terraform-aws` (`backlog/` 있음 · `rework_alert` 모니터링)
- **하지 못한 한계**:
  - `[P1]` 실질 작업 대비 `fix:` 비중(`Q_fix`, 최신 수치는 상단 `§0.4` 실측 표 참조)이 `25%` 임계치를 넘어 리뷰·재작업 비중 모니터링이 필요함.
  - `[P1]` 실운영 타겟 서비스이나 아직 **`26 ebpf-wire-to-code-tracer`와 미연결** 상태로, 런타임 커널 장애·지연 지표($`R_{\text{net}}, R_{\text{tail}}, R_{\text{verdict}}`$) 측정 불가.
- **아이디어**: `[P2]` `Next.js ↔ Spring Boot` 실시간 상태 스트림 전달 구간에서 `REST + SSE` vs `WebSocket` 프로토콜 선택 실험 타겟 및 `26 ebpf` 실운영 연동 타겟으로 활용 (`owner: claude-other`).
- **해야 할 일**:

### 25. `media-orchestrator`
- **하지 못한 한계**: `[P2]` 초기 스켈레톤 단계 (`docker-compose` 및 워커 구현 예정, `26 ebpf` 미연결).
- **아이디어**: `[P2]` Python FastAPI 게이트웨이 ↔ Protobuf/gRPC ↔ Go 워커 경계를 `ebpf-wire-to-code-tracer` 실측 대상으로 활용.
- **해야 할 일**:

### 26. `ebpf-wire-to-code-tracer` (`backlog/` 있음)
- **하지 못한 한계**:
  - `[P0]` `BPF_RINGBUF_OUTPUT(events, 1 << 16)`이 `256 MB` 고정 커널 메모리를 점유하나 `s_cgroup_low_headroom`(`< 64 MB`) 가드가 LRU 해시맵만 축소해 소형 컨테이너(`128~256 MB`)에서 `ENOMEM`/OOM 위험이 남으며, `-m`(`--min-latency-us`) 필터가 유저 공간 사후 드롭 방식이라 고부하 RingBuf 대역폭을 줄이지 못함.
  - `[P1]` **실운영 서비스(`24 react-next-spring-postgresql-terraform-aws`)와 아직 미연결** — 현재는 자체 Rocky VM 5대 검증 시나리오만 구동되며 실서비스 장애 빈도($`R_{\text{net}}, R_{\text{tail}}, R_{\text{verdict}}`$) 미수집.
  - `[P2]` 단일 TCP 소켓 위 HTTP/2·gRPC 동시 스트림 멀티플렉싱(`sock_req_map` 1소켓=1`req_id`)과 M:N 유저 공간 코루틴(Go `goid`, Rust `Tokio`, JVM Virtual Thread — `active_ctx_map` OS `TID` 키)은 런타임 ABI 파편화 및 Verifier 복잡도 억제를 위해 현 단계 명시적 비목표(Non-Goals)로 선을 그음 (`decision-1`).
  - `[P2]` `trace_dashboard.html` 갱신이 정적 파일 방식이며 `tracer_agent.py`(LLM 병목 해석기)의 실시간 vs 사후 오프라인 RCA 경계가 미확정됨.
- **아이디어**:
  - `[P0]` **트랙 C 채택 (`decision-1`)**: 언어 비종속적 프로덕션 SLA 하드닝(`DRAFT-1`·`DRAFT-2`)과 커널 내 계층별(L2~L7) `BPF_PERCPU_ARRAY` `log2` 지연 히스토그램 상시 집계(`0 B` 전송) + 꼬리 지연 스파이크(Tail Exemplar) 선별 방출 2단 엔진(`DRAFT-3`) 결합.
  - `[P1]` `24 react-next-spring-postgresql-terraform-aws` Rocky VM/k3s 환경에 `krayctl`을 부착해 실서비스 런타임 장애·지연 빈도(`기둥 C`) 실측 파이프라인 연결.
  - `[P2]` 커널 데몬 ➔ 웹 대시보드 구간 `SSE` vs `WebSocket` 지연·부하 실측 및 무-LLM `[VERDICT]` 규칙 판정 대비 LLM RCA 에이전트 효용 검증.
- **해야 할 일**:
  - `[P0]` `⑧` `DRAFT-1`: `256 MB` 고정 RingBuf의 `s_cgroup_low_headroom` 동적 축소 연동 및 `--ringbuf-mb` 옵션 추가.
  - `[P1]` `⑧` `DRAFT-2`: 리눅스 표준 커널 프로파일링(`bpf_stats_enabled`, `veristat`, `kretprobe nmissed`) 및 개방 루프 Zero-Drop RPS / `Δp99.9` SLA 성적표 수립.
  - `[P1]` `⑧` `DRAFT-3`: 커널 내 L2~L7 상시 `log2` 지연 히스토그램 + 꼬리 지연 Exemplar 선별 방출 2단 엔진 구현.
  - `[P1]` `⑤` **`DRAFT-4`**: `24` 실운영 타겟 서비스와 `ebpf-wire-to-code-tracer` 비침습 연동 및 `R_net` · `R_tail` · `R_verdict` JSON 스냅샷 실측 착수.

### 27. `troubleshooting` (`backlog/` 있음)
- **하지 못한 한계**:
- **아이디어**:
- **해야 할 일**:

### 28. `central-docs-collector`
- **하지 못한 한계**:
- **아이디어**: `[P2]` 주간/마일스톤별 30개 저장소 `git log`(기둥 A) 및 `~/.claude/hooks-logs/`(기둥 B) 스냅샷 자동 집계 확장 검토.
- **해야 할 일**:

### 29. `central-docs`
- **하지 못한 한계**: `[P2]` 서점 결제 영수증 원본이 없는 종이책 스캔본은 정확한 결제일 대신 `[판권지 최신 쇄 발행일 ~ PDF 스캔 생성일/Drive 입고일]` 상·하한 구간으로만 구매·소장 시점을 추정할 수 있음.
- **아이디어**: `[P2]` 로컬 234권 전수 PDF의 앞·뒤 판권지 Apple Vision OCR 및 PDF 메타데이터(`/CreationDate`, 페이지 수)를 전수 재추출해 구판 스캔본-신판 ISBN 역전과 서명 오매칭을 교정하고 도서별 소장 추정 구간을 명세.
- **해야 할 일**: `[P2]` `⑦` 추후 온라인 서점(알라딘·예스24·교보문고 등) 주문내역 CSV 확보 시 결제일 단위로 소장 시점 상·하한 폭 좁히기.

### 30. `github-gardenning`
- **하지 못한 한계**:
  - `[P2]` `garden/`(`sync`·`check`·`report`)과 `metrics/`가 `~/central-docs/MANIFEST.json`·`repos.tsv`·`git log`·`hooks-logs`를 입력으로 묶어 마커 구간을 멱등 갱신·검증하도록 구현했으나, 토큰 효율 후보 지표(`C_verified`) 채택 여부와 `badges/*.svg`·`maps/` 자동 생성 전환은 아직 미확정 상태.
  - `[P2]` **CI/CD 의도적 적용 경계 ([`CI_CD_GATE_REFERENCE.md §7`](./ref/CI_CD_GATE_REFERENCE.md) · [`2026-12-12-ci-cd-and-markdown-governance-decision.md §4`](./2026-12-12-ci-cd-and-markdown-governance-decision.md))**: ① `main` 직접 푸시 허용 정책에 따라 GitHub Branch Protection 강제를 미적용(사후 `CI`·`Security`·일일 `Gate Audit` 알림 + `E3` 게이트 변경 이력 추적으로 보완), ② CI 도구 `pip install`에 `--require-hashes` + lockfile 미도입(정확한 버전 핀 `==` + `dependabot` 7일 쿨다운에서 선을 그음, 런타임 무의존성 유지).
- **아이디어**: `[P2]` `metrics/`(`collectors/{git,hooks,ebpf,central_docs}_collector.py`)와 `garden/`에 `ebpf DRAFT-4` 요약 JSON·`agile-hooks DRAFT-15` `hook-blocks.jsonl`·`coverage-log.jsonl`이 생기는 즉시 자동 연동되도록 확장 유지.
- **해야 할 일**:

</details>
