# 30개 저장소 통합 할 일 · 아키텍처 분기점 · 한계 원장 (횡단 · 종단 · 3×3)

> 대문([`coralstay/README.md`](https://github.com/coralstay/coralstay/blob/main/README.md))의 **단일 통합 원장(SSOT)** 입니다.
> - **관심사 분리**: **`1. 횡단 관심사`**(전역 토대 · 구간 인터페이스)와 **`2. 종단 관심사`**(30개 저장소별 격리) 2대 영역으로 나누고, **파급 범위(3) × 변경 빈도(3) = `3×3` 운영 매트릭스**와 실제 `git log` 실측으로 통제 강도와 경계 이상 신호를 관리합니다.
> - **우선순위 기준 (`P0 · P1 · P2`)**: [`requirements-engineering` · `P0/P1/P2` 결정론적 판정 기준표](https://github.com/coralstay/requirements-engineering/blob/main/docs/01-p1-lifecycle-gore-prioritization-and-traceability.md#3-우선순위-결정-p0--p1--p2-triage--정량-산정--wiegers--beatty-2013) (`[P0]` 필수 불변식·결함 차단 · `[P1]` 핵심 운영·가독성 · `[P2]` 확장·실험)
> - **착수 승격 규칙**: 실제 고빈도 실행 항목(`⑨`)은 대상 저장소의 `Backlog.md`(`backlog draft create`)로 승격해 원장 비대화를 막습니다 *(GitHub Issues는 외부 문의·제보 창구로만 사용합니다)*.

---

## 0. `3×3` 운영 매트릭스 (`파급 범위 × 변경 빈도`) 및 `git log` 실측

### 0.1 `3×3` 운영 매트릭스 (통제 강도 · 경보 판정 기준)

> **빈도 임계치 (최근 7일 커밋 기준)**: `저빈도(Slow)` `0~2회` · `중빈도(Medium)` `3~10회` · `고빈도(Fast)` `11회+` *(신규 스캐폴딩·대규모 일괄 정비 직후 7일은 예외 판독)*

| 파급 범위 \ 변경 빈도 | **저빈도 (`Slow`, 0~2회/7d)** | **중빈도 (`Medium`, 3~10회/7d)** | **고빈도 (`Fast`, 11회+/7d)** |
| :--- | :--- | :--- | :--- |
| **전역 횡단**<br>*(전 저장소 공통 파급)* | **① 헌법 · 토대 (정상 · 안정)**<br>3대 표준 · `P0/P1/P2` · 3신원 서명 · `dev-toolchain`<br>➔ SSOT + ADR + 자동 린터/훅 고정 | **② 전역 진화 (계획적 개편)**<br>워크스페이스 규약·계층 재정비·새 린터 도입<br>➔ `Why·How·Verify·Limit` 합의 + 회귀 검증 | **③ 전역 위험 경보 (토대 불안정)**<br>전역 토대·서명·프로필이 수시로 흔들림<br>➔ **즉시 경계 고정·동결 검토** |
| **구간 횡단**<br>*(인접 저장소 경계 · 프로토콜)* | **④ 확정 계약 (안정 인터페이스)**<br>확정된 `layout.yaml` · `req-lint` · 커밋 트레일러<br>➔ 계약 테스트(`cli-audit` 등)로 회귀 차단 | **⑤ 설계 분기점 대기실 (핵심 실험)**<br>Apache Lucene · `CLI↔CLI` · `CLI↔웹` · LLM 배치(`?`)<br>➔ 비교 실측 후 ④(확정 계약)로 승격 | **⑥ 결합 마찰 경보 (경계 누수)**<br>인접 저장소 2~3곳이 매번 같이 깨지며 수정됨<br>➔ **인터페이스 분리·스키마 고정** |
| **단일 종단**<br>*(1개 저장소 내부 격리)* | **⑦ 성숙 · 보관 (안정)**<br>종결된 장애 RCA · 안정화된 실습 트랙<br>➔ 회귀 테스트 유지, 불필요한 변경 억제 | **⑧ 저장소 마일스톤 (기능·실험 단위)**<br>트랙 재구축(`databases` 3계층 등) · 중형 실험<br>➔ 본 문서 §2에서 갈무리 후 착수 | **⑨ 일상 애자일 실행 (정상 작업)**<br>단위 기능 · 버그 수정 · 문서 다듬기<br>➔ 대상 저장소 **`backlog/drafts/`** 로 승격·소멸 |

- **정상 균형 대각선 (`① ➔ ⑤ ➔ ⑨`)**: 전역 토대는 느리게(①), 구간 설계 분기점은 실험하며 중속으로(⑤), 단일 저장소 구현은 빠르게(⑨) 움직이는 상태가 건강합니다.
- **위험 경보 구역 (`③`, `⑥`)**: 파급 범위가 큰데 변경 빈도가 높으면 하류 재작업이 폭증합니다. 추측 대신 아래 실제 `git log` 빈도와 동시 변경 쌍으로 포착합니다.

### 0.2 로컬 30개 저장소 `git log` 실측 스냅샷 (`2026-12-11` 기준)

**상위 변경 빈도 Hotspot (최근 7일 커밋 `11회+` 고빈도 저장소)**

| 저장소 | 7일 | 30일 | 누적 | 최근 커밋 | 파급 범위 | 현재 `3×3` 판독 |
| :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| `claude-code-agile-hooks` | `61` | `132` | `185` | `2026-12-10` | 구간 횡단 | **⑥ 경보 (최상위 Hotspot)** — 타겟·툴체인과 30일 중 `9일` 동시 변경 |
| `central-docs` | `51` | `51` | `51` | `2026-12-10` | 전역 횡단 | *(예외: 수동 아카이브 발행 커밋 누적)* |
| `react-next-spring-postgresql-terraform-aws` | `44` | `76` | `79` | `2026-12-10` | 단일 종단 | **⑨ 정상 작업** — 풀스택 타겟 활발한 애자일 반복 |
| `coralstay` | `39` | `41` | `42` | `2026-12-11` | 전역 횡단 | **③/② 집중 정비** — 프로필 대문·카탈로그 일괄 개편 중 |
| `github-gardenning` | `37` | `37` | `37` | `2026-12-11` | 전역 횡단 | **③/② 집중 정비** — 분석·한계 원장·미러 동기화 중 |
| `dev-toolchain` | `32` | `102` | `112` | `2026-12-10` | 전역 횡단 | **③ 경보 (토대 고빈도)** — `agile-hooks`(`9일`)·타겟(`8일`)·`upkeep`(`7일`) 동시 변경 |
| `upkeep` | `29` | `76` | `133` | `2026-12-09` | 전역 횡단 | **③ 경보 (초기 안정화)** — 서명·운영 가드 집중 수정 후 정착 관찰 필요 |
| `coding-agent-git-commit-tool` | `15` | `25` | `36` | `2026-12-04` | 구간 횡단 | **⑥ ➔ ④ 진입** — `12/04` 이후 변경 정지 |
| `agent-orchestrator` | `14` | `54` | `58` | `2026-12-10` | 구간 횡단 | **⑥/⑤ 활성 개발** — 격리 워크트리 실행기 구현 집중 |
| `coralstay-software-factory` | `14` | `34` | `48` | `2026-12-10` | 구간 횡단 | **⑥/⑤ SDD 정비** — 하위 컴포넌트 3종과 연계 갱신 |
| `troubleshooting` | `12` | `16` | `32` | `2026-12-08` | 단일 종단 | **⑨ ➔ ⑦ 안정화** — 사례 #1 RCA·재현 완료 |

**실제 횡단 파급 (최근 30일 중 같은 날 동시 변경된 저장소 상위 쌍)**

| 동시 변경 일수 | 저장소 쌍 | 판독 |
| :---: | :--- | :--- |
| **`9일`** | `claude-code-agile-hooks` ↔ `dev-toolchain` | 훅 규율 변경과 툴체인·링크 선언이 강하게 결합 — 인터페이스 동결 점검 대상(`③`/`⑥`) |
| **`9일`** | `claude-code-agile-hooks` ↔ `react-next-spring-postgresql-terraform-aws` | 실제 타겟 작업 중 훅 마찰이 발견되어 훅을 즉시 고치는 진화적 피드백 루프 작동 중 |
| **`8일`** | `dev-toolchain` ↔ `react-next-spring-postgresql-terraform-aws` | 타겟 런타임·도구 요구가 툴체인 변경을 유발 — 런타임 기준선 동결 시점 점검 |
| **`7일`** | `claude-code-agile-hooks` ↔ `source-header` · `upkeep` / `dev-toolchain` ↔ `upkeep` | 정책 게이트·서명·툴체인 3축 동반 정비 (`source-header`는 최근 7일 `7회`로 이미 안정화 진입) |

<details>
<summary><strong>전체 30개 저장소 `git log` 실측 원장 펼치기 (`2026-12-11` 기준)</strong></summary>

| 저장소 | 7일 | 30일 | 누적 | 최근 커밋 |
| :--- | :---: | :---: | :---: | :---: |
| `claude-code-agile-hooks` | 61 | 132 | 185 | 2026-12-10 |
| `central-docs` | 51 | 51 | 51 | 2026-12-10 |
| `react-next-spring-postgresql-terraform-aws` | 44 | 76 | 79 | 2026-12-10 |
| `coralstay` | 39 | 41 | 42 | 2026-12-11 |
| `github-gardenning` | 37 | 37 | 37 | 2026-12-11 |
| `dev-toolchain` | 32 | 102 | 112 | 2026-12-10 |
| `upkeep` | 29 | 76 | 133 | 2026-12-09 |
| `coding-agent-git-commit-tool` | 15 | 25 | 36 | 2026-12-04 |
| `agent-orchestrator` | 14 | 54 | 58 | 2026-12-10 |
| `coralstay-software-factory` | 14 | 34 | 48 | 2026-12-10 |
| `troubleshooting` | 12 | 16 | 32 | 2026-12-08 |
| `source-header` | 7 | 169 | 242 | 2026-12-09 |
| `central-docs-collector` | 7 | 14 | 18 | 2026-12-10 |
| `freeride` | 6 | 13 | 14 | 2026-12-10 |
| `doctree` | 5 | 11 | 16 | 2026-12-10 |
| `ebpf-wire-to-code-tracer` | 5 | 5 | 13 | 2026-12-10 |
| `engineering-baselines` | 4 | 4 | 4 | 2026-12-10 |
| `engineering-standards` | 4 | 4 | 4 | 2026-12-11 |
| `bin` | 2 | 2 | 2 | 2026-12-10 |
| `media-orchestrator` | 2 | 2 | 2 | 2026-12-10 |
| `requirements-engineering` | 2 | 2 | 2 | 2026-12-10 |
| `handcrafted-python` | 1 | 8 | 12 | 2026-12-04 |
| `omnivim` | 1 | 8 | 12 | 2026-12-10 |
| `cloud-devops` | 1 | 6 | 7 | 2026-12-10 |
| `networking` | 1 | 1 | 1 | 2026-12-10 |
| `software-architecture` | 1 | 1 | 1 | 2026-12-10 |
| `coding-style-refactoring-principles` | 0 | 11 | 12 | 2026-11-29 |
| `handcrafted-cpp` | 0 | 10 | 11 | 2026-11-26 |
| `databases` | 0 | 9 | 10 | 2026-11-29 |
| `handcrafted-java` | 0 | 4 | 5 | 2026-11-26 |

</details>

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
  1. **파일 원장(`Markdown`·`TSV`·`Git`)**: 영속 감사성 최고, 지연 큼
  2. **`stdio JSONL` 파이프**: 무데몬·저지연 스트리밍
  3. **`Unix Socket` / `JSON-RPC(MCP)` · `gRPC`**: 강타입 양방향 호출
- **무엇으로 확인하는가 (`Verify`)**: 스키마 불일치 검출률, 프로세스 비정상 종료(`SIGKILL`) 시 상태 복구 가능성, 호출당 오버헤드(`ms`)를 비교합니다.
- **적용 경계 및 한계 (`Limit`)**: 로컬 단일 머신 환경에 불필요한 브로커 데몬 상주를 피하고, 감사 추적이 필요한 경계는 파일 원장을 유지합니다.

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

#### 01. `dev-toolchain` (`backlog/` 있음 · 현재 `③` 경보)
- **하지 못한 한계**:
  - `[P1]` `~/githubs` 외부 형제 저장소(`~/github-gardenning`, `~/central-docs`)는 아직 `workspace/repos.tsv` 담당 테이블 범위 밖에 있어 `dev-toolchain workspace owner` 조회 시 `unknown`으로 반환됨.
  - `[P1]` 최근 7일 `32회`(30일 `102회`) 변경 및 `agile-hooks`(`9일`)·타겟(`8일`)과 높은 동시 변경 결합(`③` 경보) — 기준선 안정화 시점 점검 필요.
- **아이디어**: `[P2]` 형제 아카이브·설계 저장소까지 포함한 워크스페이스 소유권·심링크 감사 범위 확장 여부 검토.
- **해야 할 일**:

#### 02. `bin`
- **하지 못한 한계**:
- **아이디어**:
- **해야 할 일**:

#### 03. `upkeep` (`backlog/` 있음 · 현재 `③` 초기 안정화)
- **하지 못한 한계**:
- **아이디어**:
- **해야 할 일**:

#### 04. `coralstay`
- **하지 못한 한계**: `[P2]` `.github-profile` 저장소 자체에는 `backlog/`가 없어 초안·아이디어는 이 문서(`github-gardenning/PROJECT_LIMITS_AND_IDEAS.md`)에서 먼저 갈무리함 (`owner: antigravity`).
- **아이디어**: `[P1]` 대문은 첫 방문자도 10초 안에 전체 큰 그림(워킹 스켈레톤 · 반복·점진적 애자일 · 진화적 아키텍처)과 `CLI · 프롬프트` 실험 의도를 이해할 수 있게 담백하게 유지하고, 세부 로드맵·분기점·한계는 본 통합 원장으로 연결.
- **해야 할 일**:

</details>

<details open>
<summary><strong>2계층 — 지식 코드화 · 실행 검증 · 역할: 책·문서 원문의 코드화 및 다언어·DB·클라우드·아키텍처·네트워크 실험 (05 ~ 15)</strong></summary>

#### 05. `freeride`
- **하지 못한 한계**: `[P2]` 9개 확장 스캐폴딩 트랙(`handcrafted-ts`·`math`·`it-certifications`·`law`·`business`·`real-estate`·`architecture`·`learning`·`research`)에 텍스트 원문 파일·PDF 코퍼스는 적재되어 있으나, 이를 실행·단위 테스트 코드(`practice/`)로 변환하는 작업은 아직 초기 스캐폴딩 단계임.
- **아이디어**: `[P2]` 분야와 무관하게 텍스트로 이루어진 원문 파일의 개념·산식·제약 조건을 `main.*` + `test.*` 검증 코드 패키지로 변환해 축적하고, 하류 태스크 실행 시 역색인 검색(`Apache Lucene`)으로 필요한 코드만 선별 주입.
- **해야 할 일**: `[P2]` `⑧` 확장 스캐폴딩 트랙 원문을 `practice/` 표준 단위 테스트 패키지로 순차 코드화하기.

#### 06. `doctree` (`backlog/` 있음)
- **하지 못한 한계**: `[P0]` 2단 VLM 전사 품질 검증에서 근거로 삼았던 `EAR 0%`(외란율 0%) 실험 설계가 잘못되어 전사 무왜곡이 타당하게 입증되지 않은 상태.
- **아이디어**: `[P1]` 텍스트 기반 파일·PDF 전사 시 결정론적 파서(OCR·정규식)만 둘 경계와 2단 VLM·LLM 구조화를 거칠 경계를 오류율·비용 실측치로 분리 (`doctree` `DRAFT-1`).
- **해야 할 일**: `[P0]` `⑧` `handcrafted-python`과 연결된 OCR·VLM 전사 검증 실험 설계를 다시 잡고 재실험·재측정하기.

#### 07. `handcrafted-python`
- **하지 못한 한계**: `[P0]` 기존 100쪽 통제 실험의 `EAR 0%`(외란율 0.00%) 결과는 실험 설계 자체가 잘못되어 유효한 실증 근거로 쓸 수 없음.
- **아이디어**:
- **해야 할 일**: `[P0]` `⑧` 잘못 설계된 `EAR 0%` 전사 검증 실험을 처음부터 다시 설계하고 재수행하기.

#### 08. `handcrafted-cpp`
- **하지 못한 한계**:
- **아이디어**:
- **해야 할 일**:

#### 09. `handcrafted-java`
- **하지 못한 한계**:
- **아이디어**:
- **해야 할 일**:

#### 10. `databases`
- **하지 못한 한계**: `[P1]` 단일 `main.sql`/`test.sql` 카타 틀만으로는 DB 설정(`config`) 파라미터 조정과 2-세션 동시성(MVCC·락·격리수준) 실험을 표현하기에 제약이 있음.
- **아이디어**: `[P1]` 개념(엔티티·관계) · 논리(데이터 모델·정규화·SQL) · 물리(스토리지·인덱스·트랜잭션·설정 `config`) 3계층 관점으로 다양한 DBMS를 해석하고, 컨피그 A/B 대조 및 다중 세션 시나리오 실험 구조 검토.
- **해야 할 일**: `[P1]` `⑧` 개념·논리·물리 3계층 기반 SQL·기능·`config` 실험 구조 구체화.

#### 11. `cloud-devops`
- **하지 못한 한계**: `[P2]` 구 `devOps-LifeCycle`에서 분할 후 순수 `doctree handcrafted` 스켈레톤 리셋 상태.
- **아이디어**: `[P2]` 클라우드(AWS)·컨테이너(Docker/K8s/Podman)·관찰성·신뢰성 원서 9권 + 공식문서 3종 기반으로 재구축.
- **해야 할 일**:

#### 12. `software-architecture`
- **하지 못한 한계**: `[P2]` 신규 분할·스캐폴딩 초기 상태.
- **아이디어**: `[P2]` 소프트웨어 아키텍처·대규모 분산 시스템(DDIA)·확장성·API 설계 10권 기반 트레이드오프 분석 및 분산 패턴 실험 구축.
- **해야 할 일**:

#### 13. `networking`
- **하지 못한 한계**: `[P2]` 신규 분할·스캐폴딩 초기 상태.
- **아이디어**: `[P2]` HTTP·데이터통신·통신이론·멀티미디어 4권 및 HTTP/TLS RFC 표준 기반 프로토콜·프레이밍 실험 구축(`ebpf-wire-to-code-tracer` 계측 해석과 연계).
- **해야 할 일**:

#### 14. `coding-style-refactoring-principles`
- **하지 못한 한계**:
- **아이디어**:
- **해야 할 일**:

#### 15. `omnivim`
- **하지 못한 한계**:
- **아이디어**:
- **해야 할 일**:

</details>

<details open>
<summary><strong>3계층 — 공학 기준 · 요구공학 · Agent OS · 역할: 표준 참고 원장, 요구사항·CLI 감사, 백로그 격리 실행 및 정책 게이트 (16 ~ 23)</strong></summary>

#### 16. `engineering-standards`
- **하지 못한 한계**: `[P1]` 3대 공학 표준 원서 PDF 5종 기반 상위 기준서는 정리되었으나 챕터·도메인별 심화 기준서 및 테스트 규칙은 단계적 작성 예정.
- **아이디어**: `[P1]` 참고용 원장으로 유지하되 아키텍처 판단은 닐 포드·마틴 파울러 정의를 준용.
- **해야 할 일**: 상단 [`1.1 전역 횡단 · 저빈도 (①) — 3대 공학 표준 원서 심화`](#11-전역-횡단--저빈도---3대-공학-표준-원서-심화) 단일 체크리스트에서 통합 관리.

#### 17. `requirements-engineering`
- **하지 못한 한계**:
- **아이디어**: `[P1]` `P0 · P1 · P2` 우선순위 판정 기준(`docs/01-p1-...`)을 전 저장소 백로그 트리아지 기준으로 활용.
- **해야 할 일**:

#### 18. `engineering-baselines`
- **하지 못한 한계**:
- **아이디어**: `[P1]` `bin/` 등록 자체 CLI 18종 대상 `cli-audit --strict` 일괄 감사 정례화.
- **해야 할 일**:

#### 19. `coralstay-software-factory` (`backlog/` 있음)
- **하지 못한 한계**: `[P1]` 파이프라인 내 CLI 도구 간 결합 프로토콜, CLI·데몬 ↔ 웹 대시보드 간 프로토콜, 각 파이프라인 경계별 LLM 에이전트 투입 기준(`? 여기에 꽂을까 말까?`)이 단일 ADR로 확정되지 않음.
- **아이디어**: `[P0]` 무-LLM 결정론적 하드 게이트로 고정할 경계와 격리 LLM 에이전트를 심을 경계를 비용(`$1` 상한)·지연·환각 위험 실측치로 판별하는 아키텍처 의사결정 매트릭스 수립 (`coralstay-software-factory` `DRAFT-1`).
- **해야 할 일**: `[P1]` `⑤` 상단 `1.2` 분기점 기준 SDD/ADR 작성 및 프로토타입 벤치마크 수행.

#### 20. `agent-orchestrator` (`backlog/` 있음)
- **하지 못한 한계**:
  - `[P1]` 상류(`freeride` · `doctree`)에서 축적한 검증 코드·주의사항(`PITFALLS`) 중 현재 태스크에 필요한 코드만 골라 주입할 결정론적 검색·선별기가 아직 연결되지 않음.
  - `[P2]` 격리 워크트리 프로세스 실행 상태와 `Verdict` 판정 결과를 외부 CLI나 웹 대시보드에 스트리밍하는 표준 인터페이스가 없음.
- **아이디어**:
  - `[P1]` 단일 JVM(Java 25) 내부에 임베디드 **Apache Lucene**(역색인·`BM25`)을 두어 상위 참고 코드 선별 주입 (`agent-orchestrator` `DRAFT-9`).
  - `[P2]` `stdio JSONL` 이벤트 스트림 또는 `SSE` 읽기 전용 상태 엔드포인트 경량 노출 검토.
- **해야 할 일**: `[P1]` `⑤` `DRAFT-9` 기준 임베디드 Apache Lucene 색인·조회 포트 설계 및 목표 스니펫 `Recall@K`·토큰 절감률 실측.

#### 21. `claude-code-agile-hooks` (`backlog/` 있음 · 현재 `⑥` 경보 최상위)
- **하지 못한 한계**: `[P0]` 최근 7일 `61회`(30일 `132회`) 변경 및 `dev-toolchain`·`react-next-...`와 30일 중 `9일` 동시 변경 발생(`⑥` 경보) — 훅 계약 안정화와 불필요한 마찰 축소 필요.
- **아이디어**:
- **해야 할 일**:

#### 22. `coding-agent-git-commit-tool` (`backlog/` 있음)
- **하지 못한 한계**:
- **아이디어**:
- **해야 할 일**:

#### 23. `source-header` (`backlog/` 있음)
- **하지 못한 한계**:
- **아이디어**:
- **해야 할 일**:

</details>

<details open>
<summary><strong>4계층 — 타겟 워크로드 · 커널 관측 · 장애 · 공개 원장 · 역할: 풀스택/폴리글랏 검증, eBPF 나노초 실측, 장애 재현, 공개 아카이브 (24 ~ 30)</strong></summary>

#### 24. `react-next-spring-postgresql-terraform-aws` (`backlog/` 있음 · 현재 `⑨` 정상 활성)
- **하지 못한 한계**:
- **아이디어**: `[P2]` `Next.js ↔ Spring Boot` 실시간 상태 스트림 전달 구간에서 `REST + SSE` vs `WebSocket` 프로토콜 선택 실험 타겟으로 활용.
- **해야 할 일**:

#### 25. `media-orchestrator`
- **하지 못한 한계**: `[P2]` 초기 스켈레톤 단계 (`docker-compose` 및 워커 구현 예정).
- **아이디어**: `[P2]` Python FastAPI 게이트웨이 ↔ Protobuf/gRPC ↔ Go 워커 경계를 `ebpf-wire-to-code-tracer` 실측 대상으로 활용.
- **해야 할 일**:

#### 26. `ebpf-wire-to-code-tracer` (`backlog/` 있음)
- **하지 못한 한계**:
  - `[P0]` `BPF_RINGBUF_OUTPUT(events, 1 << 16)`이 `256 MB` 고정 커널 메모리를 점유하나 `s_cgroup_low_headroom`(`< 64 MB`) 가드가 LRU 해시맵만 축소해 소형 컨테이너(`128~256 MB`)에서 `ENOMEM`/OOM 위험이 남으며, `-m`(`--min-latency-us`) 필터가 유저 공간 사후 드롭 방식이라 고부하 RingBuf 대역폭을 줄이지 못함.
  - `[P2]` 단일 TCP 소켓 위 HTTP/2·gRPC 동시 스트림 멀티플렉싱(`sock_req_map` 1소켓=1`req_id`)과 M:N 유저 공간 코루틴(Go `goid`, Rust `Tokio`, JVM Virtual Thread — `active_ctx_map` OS `TID` 키)은 런타임 ABI 파편화 및 Verifier 복잡도 억제를 위해 현 단계 명시적 비목표(Non-Goals)로 선을 그음 (`decision-1`).
  - `[P2]` `trace_dashboard.html` 갱신이 정적 파일 방식이며 `tracer_agent.py`(LLM 병목 해석기)의 실시간 vs 사후 오프라인 RCA 경계가 미확정됨.
- **아이디어**:
  - `[P0]` **트랙 C 채택 (`decision-1`)**: 언어 비종속적 프로덕션 SLA 하드닝(`DRAFT-1`·`DRAFT-2`)과 커널 내 계층별(L2~L7) `BPF_PERCPU_ARRAY` `log2` 지연 히스토그램 상시 집계(`0 B` 전송) + 꼬리 지연 스파이크(Tail Exemplar) 선별 방출 2단 엔진(`DRAFT-3`) 결합.
  - `[P2]` 커널 데몬 ➔ 웹 대시보드 구간 `SSE` vs `WebSocket` 지연·부하 실측 및 무-LLM `[VERDICT]` 규칙 판정 대비 LLM RCA 에이전트 효용 검증.
- **해야 할 일**:
  - `[P0]` `⑧` `DRAFT-1`: `256 MB` 고정 RingBuf의 `s_cgroup_low_headroom` 동적 축소 연동 및 `--ringbuf-mb` 옵션 추가.
  - `[P1]` `⑧` `DRAFT-2`: 리눅스 표준 커널 프로파일링(`bpf_stats_enabled`, `veristat`, `kretprobe nmissed`) 및 개방 루프 Zero-Drop RPS / `Δp99.9` SLA 성적표 수립.
  - `[P1]` `⑧` `DRAFT-3`: 커널 내 L2~L7 상시 `log2` 지연 히스토그램 + 꼬리 지연 Exemplar 선별 방출 2단 엔진 구현.

#### 27. `troubleshooting` (`backlog/` 있음)
- **하지 못한 한계**:
- **아이디어**:
- **해야 할 일**:

#### 28. `central-docs-collector`
- **하지 못한 한계**:
- **아이디어**: `[P2]` 주간/마일스톤별 30개 저장소 `git log` 변경 빈도·동시 변경(Temporal Coupling) 및 실패·수정(fix/revert) 비율 스냅샷 자동 집계 스크립트 확장 검토.
- **해야 할 일**:

#### 29. `central-docs`
- **하지 못한 한계**: `[P2]` 서점 결제 영수증 원본이 없는 종이책 스캔본은 정확한 결제일 대신 `[판권지 최신 쇄 발행일 ~ PDF 스캔 생성일/Drive 입고일]` 상·하한 구간으로만 구매·소장 시점을 추정할 수 있음.
- **아이디어**: `[P2]` 로컬 234권 전수 PDF의 앞·뒤 판권지 Apple Vision OCR 및 PDF 메타데이터(`/CreationDate`, 페이지 수)를 전수 재추출해 구판 스캔본-신판 ISBN 역전과 서명 오매칭을 교정하고 도서별 소장 추정 구간을 명세.
- **해야 할 일**: `[P2]` `⑦` 추후 온라인 서점(알라딘·예스24·교보문고 등) 주문내역 CSV 확보 시 결제일 단위로 소장 시점 상·하한 폭 좁히기.

#### 30. `github-gardenning`
- **하지 못한 한계**: `[P2]` 상단 `0.2` `git log` 실측 스냅샷이 현재 수동 1회 집계 표이므로 마일스톤마다 갱신이 필요함.
- **아이디어**: `[P2]` `0.2` 변경 빈도·동시 변경 표를 재실행 가능한 단일 Python 스크립트로 표준화하고, 커밋 중 `fix:`/`revert` 비율(재작업률) 지표 추가 검토.
- **해야 할 일**:

</details>
