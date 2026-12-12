# 공인 소프트웨어공학 6대 기준군(24개 세부 기준) 기반 프롬프트 · 코드 결정 · 진행형 실험 정본 (`prompt-methods/`)

- **작성/갱신일**: `2026-11-30`
- **대상 워크스페이스 / 저장소 (Read-Only)**: [`~/githubs`](file:///Users/coralstay/githubs) 전 저장소(21개 직접 작성 Git 레포), [`~/central-docs`](file:///Users/coralstay/central-docs), [`~/resume`](file:///Users/coralstay/resume), [`~/.gemini/config/rules`](file:///Users/coralstay/.gemini/config/rules), [`~/.claude`](file:///Users/coralstay/.claude)
- **전수 조사 원천**:
  1. **프롬프트 원문 전수**: [`prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl`](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl) (`#L1` ~ `#L4552`, `2026-08-17` ~ `2026-11-30`)
  2. **실제 소스 코드 & 의사결정 Record**: 21개 저장소 실제 구현 코드(`file:line`), 각 저장소 `backlog/decisions/`, [`DECISIONS_INDEX.md`](file:///Users/coralstay/central-docs/DECISIONS_INDEX.md)(471건), `GIT_LOG.md`(774커밋)
- **상위 문서**: [`../README.md`](../README.md) · **서문 · 정체성 · 학술/실용/234권 장서 정본**: [`./00-preface-foundations-and-references.md`](./00-preface-foundations-and-references.md) · 12대 방법 요약본: [`../2026-11-30-intentional-prompting-methods-and-evidence-map.md`](../2026-11-30-intentional-prompting-methods-and-evidence-map.md)

---

## 0. 서문 (Preface): 유행하는 ‘메타툴링’이 아니라 기초 원리·독서 습관에서 나온 진행형 컴퓨터공학 실험실

> **전체 서문 · 학부 전공(`전공 73 / 총 141학점` · `GCN` 그래프/NLP · `STT` 발화 의도 분석) · `234권` 도서 대장 매핑 · 학술(`DOI`/`arXiv`) 및 실용 근거 상세 정본**: **[`00-preface-foundations-and-references.md`](./00-preface-foundations-and-references.md)**

1. **정체성과 뿌리 (Not Meta-Tooling)**: [`~/githubs`](file:///Users/coralstay/githubs)의 21개 저장소는 도구를 위한 도구(메타툴링)가 아닙니다. **대학 컴퓨터공학·소프트웨어학 전공 기초**(단국대 소프트웨어학 공학사, 학부 시절 **그래프 신경망[`GCN 텍스트 분류`]·자연어 처리[`STT 발화 의도 분석`·`Komoran`] 프로젝트**, `시스템분석및설계 A+`, `자료구조와알고리즘`, `운영체제`, `시스템프로그래밍`, `데이터베이스`, `객체지향프로그래밍`, `이산/공학수학`)와 **230여 권(`234건`: 16대 분야 단행본 `222권` + 저장 논문 `12편` 및 설계 인용 논문 `69편+`)의 원서·학술 논문을 만화책처럼 상시 탐독하는 습관**에서 나온 **현재진행형 개인 실험**입니다.
2. **탐구 목적**: 단순 실험을 넘어 **소프트웨어 생산성의 실질 조건**(`SPACE`, `Brooks`, `DORA 2024`, `METR 2025` vs `Peng 2023`, `ICSE 2026 인지편향`)과 **프로그래밍 품질 · 좋은 코드의 조건**(정보 은닉 `Parnas 1972`, 낮은 결합·높은 응집 `Constantine 1974`, 복잡도 상한 `McCabe 1976`, 가짜 커버리지 배격 `Inozemtseva 2014`, 중복 억제 `GitClear 2025`, 정형 불변식 `Lamport`·`AWS TLA+`)을 실제 코드와 데이터로 확인합니다.
3. **핵심 파이프라인(`freeride` 추출 $`\rightarrow`$ 현재 `agent-orchestrator` 주입)과 동시 체득**: 과장된 *‘에이전트 OS’*(`AIOS` 등 커널 스케줄러) 대신 본 환경은 “**레퍼런스 구동형 컴퓨터공학 카타 워크벤치 & 에이전트-컴퓨터 인터페이스(ACI) 하니스**”입니다. 특히 `freeride`와 `agent-orchestrator`는 별개 갈래가 아니라, **상류 `freeride`(`doctree`·`handcrafted-*`·`opensource/`)에서 234권 원서·논문·오픈소스를 코딩 카타로 직접 체득·검증해 뽑아낸 스니펫·오답 경계(`PITFALLS`)·채점 기준(`Q-1` PKM)을 하류인 현재 `agent-orchestrator` 쪽(`ContextInterceptor`·`AllocationPolicy`·`hooks` 39종·`gate/`)에 주입해 구동하는 직렬 구조**입니다([`#L3961`](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L3961), [`#L3967`](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L3967), [`03-미결-사항.md#L39-L43`](file:///Users/coralstay/githubs/coralstay-software-factory/design/4-구현-계획서/03-미결-사항.md#L39-L43)). 이 흐름 속에서 **만드는 사람**은 추출기·훅·오케스트레이터·검증기를 짜며 원리를 실험하고, **쓰는 사람**은 스켈레톤 카타와 결정론적 게이트 위에서 원리를 직접 체화합니다.

---

## 1. 목적 및 분류 체계 설계 (`Why · How · Verify · Limit`)

1. **왜 이 기준 체계와 코드 결정 매핑이 필요한가 (`Why`)**
   - 임의로 지어낸 기준 대신 <strong>학계·빅테크·시니어 엔지니어들이 공통으로 인정하는 6대 공인 기준군(24개 세부 엔지니어링 기준)</strong>을 잣대로 삼아야 객관적 설득력이 생깁니다.
   - 또한 프롬프트 발화만 보면 "말로만 지시했는지, 실제 코드에서 어떤 대안을 기각하고 어떻게 구현했는지"가 드러나지 않으므로, **프롬프트 시계열(`01~06.md`)과 실제 코드 구현 결정(`07.md`)을 같은 24개 기준으로 양면 매핑**해야 합니다.
2. **어떻게 구성되고 동작하는가 (`How`)**
   - **입력(`In`)**: 6대 공인 공학 표준 + 전수 프롬프트 `4,552건` + 21개 저장소 실제 소스 코드·ADR·Git 로그 + 현재 진행 중인 실험 백로그/워킹트리
   - **처리**: 각 기준마다 `1기 → 2기 → 3기 → 4기(현재 진행 중)`의 실험 궤적을 발화(`#L`)로 추적(`01~06.md`)하고, 코드 작성 시 내린 기술 선택·기각 대안·트레이드오프를 소스 파일 줄 번호(`#L`)에 1:1 연결(`07.md`)합니다.
   - **출력(`Out`)**: 본 인덱스(`README.md`) + 프롬프트 기준별 문서 6종(`01~06.md`) + **코드 결정·라인 증거 통합 매핑표(`07.md`)** — 3시간 주기 `launchd` 실행 시 [`~/central-docs`](file:///Users/coralstay/central-docs)에 자동 수집·스냅샷됩니다.
3. **무엇으로 확인하는가 (`Verify`)**
   - 모든 문서의 상대 경로, `file://` 절대 경로 실재 여부, 소스 코드 `#Lstart-Lend` 행 범위, `ALL_PROMPTS_DATASET.jsonl` 행 범위(`1..4552`)를 검증 스크립트로 전수 확인합니다.
4. **어디까지이고 한계는 무엇인가 (`Limit & Trade-off`)**
   - `~/githubs` 원본 저장소는 일절 수정하지 않으며(Read-Only), 과장 없이 실제 확인된 코드·결정·진행 중 실험만 기록합니다. 또한 이 기록은 고정된 완결본이 아니라 실험이 진행됨에 따라 계속 갱신되는 스냅샷입니다.

---

## 2. 시기 구분 기준 (`1기 ~ 4기 [현재 실험 진행 중]`)

> **중요**: 4기는 어떤 최종 결론으로 끝난 '수렴 완료' 단계가 아닙니다. 이전 시기의 가설을 코드와 실측으로 반증·폐기(`decision-19 → 24 → 26`, `ADR-011 → 021`, `CLAUDE.md` 삭제 후 최소 4단 규칙 재투입 등)하며 **지금 이 순간에도 새로운 경계와 구조를 시험하고 있는 진행형 실험 구간**입니다.

| 시기 | 날짜 및 행 구간 | 핵심 실험 질문 및 운용 특징 | 주력 도구 비중 |
| :---: | :--- | :--- | :--- |
| **1기** | `2026-08-17 ~ 09-03`<br>(`#L1 ~ #L900`) | **입문 · 원전 주입 · 수동 통제 실험**: AI 대필 제동, 공식 문서 원문 선행 수집, 직접 타이핑 카타, 수동 분할 커밋 | `Claude Code` 99.6% · `Cursor` 0.4% |
| **2기** | `2026-09-03 ~ 10-22`<br>(`#L901 ~ #L2339`) | **기계적 하니스 · 공간 격리 실험**: 39종 훅 강제, 공격자 시점 우회 레드팀 실험, 4세션 `worktree` 분리, 개인 포크 ↔ 사람 PR 경계 시험 | `Claude Code` 98.4% · `Codex` 1.6% |
| **3기** | `2026-10-22 ~ 11-12`<br>(`#L2340 ~ #L4125`) | **스웜 한계 · 실커널/통계 검증 실험**: 20~40기 병렬 스웜 스트레스 테스트, `github-gardenning` 무맥락 감사, `p-value` 표본·2단 VLM 실험, 소켓 C 원전 해부 | `Antigravity` 64% · `Claude Code` 36% |
| **4기**<br>*(진행 중)* | `2026-11-12 ~ 현재`<br>(`#L4126 ~ #L4552+`) | **경량화 · 계층화 · 전 저장소 재설계 진행형 실험**: 전역 `CLAUDE.md` 삭제 후 최소 4단 규칙 비교, `sh 진입점 + py 본체` 전환(`decision-26`), `source-header` `[왜·동작·확인·한계]` 린트(`TASK-44`), `1레포 1담당`, `freeride` 통합 파이프라인 재구축, `Q-1~Q-20` 미결 측정 진행 중 | `Claude Code` 52% · `Antigravity` 48% |

---

## 3. 문서 구성: 서문·학술/실용/장서 정본(`00`) + 6대 기준군 프롬프트 매핑(`01~06`) + 코드 결정 매핑(`07`)

| 번호 | 문서 | 공인 출처 / 역할 | 수록된 세부 기준 (`총 24개 기준` + 진행형 실험 트래커) |
| :-: | :--- | :--- | :--- |
| **00** | **[`00-preface-foundations-and-references.md`](./00-preface-foundations-and-references.md)** | **서문 · 정체성 선언 · 학부 전공 · 234권 장서 · 학술/실용 근거 정본**<br>*(왜 21개 저장소는 메타툴링이 아닌가)* | • `§0~§1`: 서문 & ‘워크벤치 + ACI 하니스 + 코딩 카타’ 용어 검증<br>• `§2~§3`: 단국대 소프트웨어학 전 과목·학부 그래프/NLP 프로젝트 & `doctree` 234권 매핑<br>• `§4`: 생산성·좋은 코드·코딩 카타 학술 논문(`DOI`/`arXiv`) × 실용 근거 × 도서 통합표 |
| **01** | [`01-software-craftsmanship-and-design.md`](./01-software-craftsmanship-and-design.md) | **고전 소프트웨어 설계·구현 4대 정전**<br>(*The Pragmatic Programmer* · *Code Complete 2* · *Refactoring 2판* · *Kent Beck TDD*) | `1-1` 우연에 맡기는 코딩 금지·원전 명세 확인<br>`1-2` 외부 통신 경계면 방어·예외 계약<br>`1-3` 낮은 결합도·단방향 흐름·과잉 설계 절단<br>`1-4` 기능 동결 리팩터링·복잡도 상한·선(先) 테스트 |
| **02** | [`02-google-swe-and-team-engineering.md`](./02-google-swe-and-team-engineering.md) | **빅테크 팀 엔지니어링 표준**<br>(*Software Engineering at Google* · *Good Code, Bad Code* · *Google Style & Code Review Guide*) | `2-1` 시간·환경 변화에 견디는 표준 이식성<br>`2-2` 작은 변경 단위(Small CL)·1파일 원자 태스크<br>`2-3` 메인테이너 코드 리뷰·가짜 커버리지 배격<br>`2-4` 코드로서의 문서화(Docs-as-Code)·ADR 추적 |
| **03** | [`03-dora-sre-and-operational-excellence.md`](./03-dora-sre-and-operational-excellence.md) | **전달 파이프라인 · 신뢰성(SRE) 표준**<br>(*Accelerate / Google DORA* · *Google SRE Book*) | `3-1` 선언적 개발 환경 재현성·버전 코드화<br>`3-2` 명령 멱등성(Idempotency)·실패 복구 계약<br>`3-3` 반복 수작업(Toil) 자동화 및 마찰 조율<br>`3-4` 재현 실험 기반 근본 원인 분석(RCA)·사후 기록 |
| **04** | [`04-security-supply-chain-and-provenance.md`](./04-security-supply-chain-and-provenance.md) | **보안 · 공급망 · 출처 무결성 표준**<br>(*NIST SSDF SP 800-218* · *OWASP SAMM* · *SLSA Provenance*) | `4-1` 최소 권한·시크릿 보호·권한 유도 탐지<br>`4-2` 암호학적 커밋 서명 분리·해시(SHA-256) 무결성<br>`4-3` 오픈소스 번들 핀닝·라이선스/저작권/개인정보 준수<br>`4-4` 공격자 시점 위협 모델링·가드레일 우회 실험 |
| **05** | [`05-ieee-swebok-lifecycle-and-economics.md`](./05-ieee-swebok-lifecycle-and-economics.md) | **국제 SW공학 생명주기 · 공학 경제성 표준**<br>(*IEEE SWEBOK v4.0* · *Escaping the Build Trap*) | `5-1` 수용 기준(AC/DoD) 명세화·사전 설계 결함 감사<br>`5-2` 상위-하위 아키텍처 정합성·구조 시각화(DOT)<br>`5-3` 형상관리 격리·착수 브랜치 락·비파괴 보존<br>`5-4` 공학 경제성(메모리·클라우드 비용·매몰비용 절단) |
| **06** | [`06-formal-methods-experiments-and-ai-engineering.md`](./06-formal-methods-experiments-and-ai-engineering.md) | **정형 검증 · 통제 실험 · AI 공학 표준**<br>(*Lamport TLA+* · *Kohavi 통제실험* · *Chip Huyen AI Engineering* · *Wallace Instruction Hierarchy* · *Kim et al. Agent Scaling*) | `6-1` 정형 불변식(Invariant) 명세·공허 참 검증<br>`6-2` 통계 표본(`p-value`) 산출·변인 통제·2단 분리 실험<br>`6-3` 명령 계층화(`L0~L4`)·`1레포 1담당`·스웜 한계 실측<br>`6-4` 무맥락 교차 감사·반(反)과장 사실 대사·수동 체화 |
| **07** | **[`07-code-decisions-and-implementation-evidence.md`](./07-code-decisions-and-implementation-evidence.md)** | **21개 저장소 실제 소스 코드 결정 & 진행형 실험 매핑 정본**<br>*(코드 작성 시 채택·기각한 대안 × ADR/커밋 × 소스 `#L` 라인 증거)* | • `§1~§6`: 위 **24개 세부 기준(`1-1`~`6-4`)별 실제 코드 구현 결정 50+건** 매핑표<br>• `§7`: **`2026-11-30` 현재 진행 중인 8대 코드·아키텍처 실험 트래커** |
| **08** | **[`08-all-21-repositories-one-page-architecture.md`](./08-all-21-repositories-one-page-architecture.md)** | **`~/githubs` 21개 전 저장소 단일 1장(1-Page) 통합 아키텍처 · 역할 · 동작 시트**<br>*(전체 직렬 파이프라인 다이어그램 + 21개 레포 1:1 명세)* | • `§1~§2`: 서문 및 **`freeride` 추출 ➔ `agent-orchestrator` 주입 21개 전 저장소 단일 다이어그램**<br>• `§3`: **#01~#21 전 저장소 역할 · `In➔처리➔Out` 동작 · 전공/234권/논문 뿌리 · `#L` 결정 일람표** |
| **09** | **[`09-verified-234-library-isbn-and-provenance-ledger.md`](./09-verified-234-library-isbn-and-provenance-ledger.md)** | **보유 도서·논문 234건 전수 `ISBN-13` · `DOI` · `arXiv` 체크디지트·서지 일치 및 소장 시점 검증 대장**<br>*(`~/central-docs/references/` 자동 동기화)* | • `§1~§2`: 3중 검증(`Modulo-10` 체크섬 · 로컬 PDF 판권 Vision OCR · 시계열 인과율) 및 16대 분야 집계<br>• `§3`: **#001~#234 전수 정식 서명 · 저자 · 출판사 · `ISBN-13`/`DOI` · 출간일➔스캔/입고 증빙일 · `SHA-256` 명세표** |
