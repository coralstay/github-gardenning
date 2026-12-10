# 30개 저장소별 하지 못한 한계 · 아이디어 · 아키텍처 분기점 · 앞으로 할 일 원장

> 대문([`coralstay/README.md`](https://github.com/coralstay/coralstay/blob/main/README.md))을 검토하며 떠오르는 프로젝트별 **하지 못한 한계**, **아이디어**, **아키텍처 분기점(`Why · How · Verify · Limit`)**, **앞으로 할 일(TODO)** 을 한곳에 통합 갈무리하는 단일 원장입니다.
> - **우선순위 분류 기준 (`P0 · P1 · P2`)**: [`requirements-engineering` · `P0/P1/P2` 결정론적 판정 기준표](https://github.com/coralstay/requirements-engineering/blob/main/docs/01-p1-lifecycle-gore-prioritization-and-traceability.md#3-우선순위-결정-p0--p1--p2-triage--정량-산정--wiegers--beatty-2013) (`P0` 필수 불변식·결함 차단 · `P1` 핵심 운영·가독성 · `P2` 확장·실험)
> - **착수 승격 규칙**: 이 원장에서 갈무리한 항목 중 실제 착수할 작업만 대상 저장소의 `Backlog.md`(`backlog draft create`)로 승격합니다 *(GitHub Issues는 외부 문의·제보 창구로만 사용합니다)*.

---

## 1. 앞으로 할 일 — 3대 엔지니어링 표준 원서 심화 ([`engineering-standards`](https://github.com/coralstay/engineering-standards))

> [!IMPORTANT]
> **아래 표준 문서는 참고용(Reference)일 뿐이며, 작성자는 닐 포드(Neal Ford)와 마틴 파울러(Martin Fowler)의 아키텍처 정의를 따릅니다.** *(바꾸기 어려운 중요한 결정들 · 모든 아키텍처 결정은 트레이드오프 · How보다 Why · 피트니스 함수 기반 진화적 아키텍처 — [Martin Fowler](https://martinfowler.com/architecture/) · [Fundamentals of Software Architecture](https://fundamentalsofsoftwarearchitecture.com/) · [Evolutionary Architecture](https://evolutionaryarchitecture.com/))*

상세 원서 인벤토리·장절 색인·실무 템플릿은 [`engineering-standards/README.md`](https://github.com/coralstay/engineering-standards/blob/main/README.md)에서 관리하며, 이 섹션이 워크스페이스 전역의 **3대 공학 표준 원서 심화 단일 로드맵(SSOT)** 입니다 *(실제 보유 원서·공식 실러버스 PDF 5종 `.gitignore` 격리 본문 직접 대조)*.

- [ ] **1. `SWEBOK® Guide V4.0a` 원서 챕터별 심화 문서화** (`raw/swebok-v4.pdf`, 411쪽) — 핵심 KA(`Ch 01 Requirements` · `Ch 02 Architecture` · `Ch 04 Construction` · `Ch 05 Testing` · `Ch 06 Operations` · `Ch 08 SCM` · `Ch 12 Quality` · `Ch 13 Security` · `Ch 16 §9.6 AI & SE`) 및 `Appendix B` 국제 표준 매핑 정독 후 챕터별 실전 기준서·체크리스트 작성
- [ ] **2. `PMBOK® Guide 8th Edition` 원서 도메인별 심화 문서화** (`raw/PMBOK-8th.pdf`, 335쪽) — Part 1(가치 전달 시스템 · 6대 원칙 · 5대 Focus Areas) 및 Part 2(7개 성과 도메인 × 40개 프로세스 · 4단계 테일러링 · `Appendix X3` AI) 전수 정독 후 `Backlog.md` · ADR · Agent OS 거버넌스 기준 고도화
- [ ] **3. `Software Testing` 표준 원문 기반 심화 기준서 및 검증 규칙 작성** (`raw/istqb-ctfl-v4.pdf` · `raw/istqb-ct-ai-v2.pdf` · `raw/owasp-asvs-5.0.0.pdf`) — `ISO/IEC/IEEE 29119`(+ `TR 29119-11` AI) · `ISTQB CTFL v4.0.1` · `ISTQB CT-AI v2.0 GA`(Test Oracles · GenAI/LLM Red Teaming · Metamorphic/Drift/Back-to-Back Testing) · `IEEE Std 1012-2024` · `OWASP ASVS v5.0.0`(`V1~V17`) 정독 후 프로젝트별 테스트 기준서·자동 감사 규칙 확립

---

## 2. 횡단 아키텍처 분기점 (`Why · How · Verify · Limit`)

대문 흐름도에 표시한 참고 코드 선별 구조와 `❓` 미결 설계 질문들은 임의로 기술 스택을 고정하지 않고 **`Why(문제) · How(후보별 원리) · Verify(실측 기준) · Limit(대가·한계)`** 기준으로 비교 실험하며 결정합니다.

### 🔍 참고 코드 검색·선별 경계 (`STEP 1 PICK ➔ STEP 2 ORCH` · Apache Lucene)
- **왜 필요한가 (`Why`)**: 텍스트로 이루어진 모든 파일을 실행 코드로 옮겨 축적할수록 전체 코드를 프롬프트에 다 넣으면 토큰 폭증·문맥 오염이 생기고, 외부 상주 벡터 DB를 띄우면 로컬 무데몬 원칙이 깨집니다.
- **후보 및 동작 원리 (`How`)**: 단일 JVM(`agent-orchestrator`, Java 25) 내부에 서버 데몬 없이 내장되는 **Apache Lucene**(역색인·`BM25`·코드 식별자 토큰 검색)으로 태스크 카드 요구사항에 맞는 검증 코드·주의사항(`PITFALLS`)만 선별해 프롬프트에 주입합니다 (`DRAFT-9`).
- **무엇으로 확인하는가 (`Verify`)**: 대표 태스크별 목표 코드 재현율(`Recall@K`), 무차별 주입 대비 토큰 절감률 및 의도 드리프트·재작업 감소율, 로컬 색인·조회 지연(`ms`)을 실측합니다.
- **적용 경계 및 한계 (`Limit`)**: 외부 검색 클러스터·상주 벡터 DB 데몬 없이 임베디드 Lucene 역색인으로 경계를 제한하며, 추상적 의미 유사도 한계는 `BM25` 베이스라인 실측 후에만 확장 여부를 판단합니다.

### 🔌 CLI ↔ CLI 파이프라인 프로토콜 선택
- **왜 필요한가 (`Why`)**: 18종 자체 CLI(`doctree` · `req-lint` · `cli-audit` · `work-order` · `agent-orchestrator` · `source-header` 등)가 셸 문자열 파싱으로만 얽히면 스키마 깨짐과 부분 실패 추적이 어렵습니다.
- **후보 및 동작 원리 (`How`)**:
  1. **파일 원장(`Markdown`·`TSV`·`Git`)**: 영속 감사성 최고, 지연 큼
  2. **`stdio JSONL` 파이프**: 무데몬·저지연 스트리밍
  3. **`Unix Socket` / `JSON-RPC(MCP)` · `gRPC`**: 강타입 양방향 호출
- **무엇으로 확인하는가 (`Verify`)**: 스키마 불일치 검출률, 프로세스 비정상 종료(`SIGKILL`) 시 상태 복구 가능성, 호출당 오버헤드(`ms`)를 비교합니다.
- **적용 경계 및 한계 (`Limit`)**: 로컬 단일 머신 환경에 불필요한 브로커 데몬 상주를 피하고, 감사 추적이 필요한 경계는 파일 원장을 유지합니다.

### 🌐 CLI·데몬 ↔ 웹페이지 프로토콜 선택
- **왜 필요한가 (`Why`)**: `krayctl`/`tracer_daemon` 나노초 계측치와 `agent-orchestrator` 격리 실행 상태를 웹 대시보드(`trace_dashboard` · `Next.js`)로 전달할 때 폴링 지연과 연결 복잡도가 충돌합니다.
- **후보 및 동작 원리 (`How`)**:
  1. **정적 `JSON/SVG` 스냅샷**: 서버리스·재현성 최고
  2. **`REST + SSE`**: HTTP 기반 단방향 실시간 로그·텔레메트리 스트림
  3. **`WebSocket` / `gRPC-Web`**: 웹에서 프로세스 중단·제어까지 양방향 수행
- **무엇으로 확인하는가 (`Verify`)**: 초당 이벤트 처리량, 연결 단절 재연결 복구성, 브라우저·프록시 디버깅 단순성을 실측합니다.
- **적용 경계 및 한계 (`Limit`)**: 웹 UI에서 에이전트/트레이서 제어(`kill`/필터 변경)를 허용할지 읽기 전용 관측만 허용할지에 따라 단방향(`SSE`) vs 양방향(`WS`) 경계를 확정합니다.

### 🤖 파이프라인 구간별 LLM 에이전트 배치 (`? 여기에 꽂을까 말까?`)
- **왜 필요한가 (`Why`)**: 모든 단계에 LLM을 꽂으면 비용·지연·비결정성(환각)이 폭증하고, 반대로 정적 정규식만 쓰면 비정형 텍스트 파일·장애 맥락 해석에서 한계가 발생합니다.
- **후보 및 동작 원리 (`How`)**:
  1. **인제스천(`STEP 1`)**: OCR 정규식 vs 2단 VLM·LLM 코드 구조화
  2. **태스크·심판(`STEP 2`)**: 무-LLM 훅·단위 테스트 게이트 vs 격리 LLM 태스크 분해·의미 리뷰
  3. **커널 RCA(`STEP 3`)**: 임계치 `[VERDICT]` vs RCA 초안 에이전트
- **무엇으로 확인하는가 (`Verify`)**: 결정론적 게이트 단독 베이스라인 대비 결함 포착 증가분(`Recall`), 오탐·환각률, 건당 비용(`$1` 상한)·지연 시간을 대조합니다.
- **적용 경계 및 한계 (`Limit`)**: 바이트 채점(`omnivim`), 요구사항 문법·추적 린트(`req-lint`), CLI 계약 감사(`cli-audit`), 서명·브랜치 격리(`agile-hooks`), 헤더 린트(`source-header`), 체크섬·컴파일 검증 등 **결정론적으로 판정 가능한 게이트에는 LLM을 절대 꽂지 않습니다.**

---

## 3. 30개 저장소별 하지 못한 한계 · 아이디어 · 해야 할 일

<details open>
<summary><strong>1계층 — 기반 플랫폼 · 역할: 런타임 고정, 통합 CLI 허브, 하드웨어 서명 분리, 프로필 대문 (01 ~ 04)</strong></summary>

#### 01. `dev-toolchain` (`backlog/` 있음)
- **하지 못한 한계**: `~/githubs` 외부 형제 저장소(`~/github-gardenning`, `~/central-docs`)는 아직 `workspace/repos.tsv` 담당 테이블 범위 밖에 있어 `dev-toolchain workspace owner` 조회 시 `unknown`으로 반환됨.
- **아이디어**: 형제 아카이브·설계 저장소까지 포함한 워크스페이스 소유권·심링크 감사 범위 확장 여부 검토.
- **해야 할 일**:

#### 02. `bin`
- **하지 못한 한계**:
- **아이디어**:
- **해야 할 일**:

#### 03. `upkeep` (`backlog/` 있음)
- **하지 못한 한계**:
- **아이디어**:
- **해야 할 일**:

#### 04. `coralstay`
- **하지 못한 한계**: `.github-profile` 저장소 자체에는 `backlog/`가 없어 초안·아이디어는 이 문서(`github-gardenning/PROJECT_LIMITS_AND_IDEAS.md`)에서 먼저 갈무리함 (`owner: antigravity`).
- **아이디어**: 대문은 첫 방문자도 10초 안에 전체 큰 그림(워킹 스켈레톤 · 반복·점진적 애자일 · 진화적 아키텍처)과 `CLI · 프롬프트` 실험 의도를 이해할 수 있게 담백하게 유지하고, 세부 로드맵·분기점·한계는 전담 문서로 링크 연결.
- **해야 할 일**:

</details>

<details open>
<summary><strong>2계층 — 지식 코드화 · 실행 검증 · 역할: 책·문서 원문의 코드화 및 다언어·DB·클라우드·아키텍처·네트워크 실험 (05 ~ 15)</strong></summary>

#### 05. `freeride`
- **하지 못한 한계**: 9개 확장 스캐폴딩 트랙(`handcrafted-ts`·`math`·`it-certifications`·`law`·`business`·`real-estate`·`architecture`·`learning`·`research`)에 텍스트 원문 파일·PDF 코퍼스는 적재되어 있으나, 이를 실행·단위 테스트 코드(`practice/`)로 변환하는 작업은 아직 초기 스캐폴딩 단계임.
- **아이디어**: 분야와 무관하게 텍스트로 이루어진 원문 파일의 개념·산식·제약 조건을 `main.*` + `test.*` 검증 코드 패키지로 변환해 축적하고, 하류 태스크 실행 시 역색인 검색(`Apache Lucene`)으로 필요한 코드만 선별 주입.
- **해야 할 일**: 확장 스캐폴딩 트랙 원문을 `practice/` 표준 단위 테스트 패키지로 순차 코드화하기.

#### 06. `doctree` (`backlog/` 있음)
- **하지 못한 한계**: 2단 VLM 전사 품질 검증에서 근거로 삼았던 `EAR 0%`(외란율 0%) 실험 설계가 잘못되어 전사 무왜곡이 타당하게 입증되지 않은 상태.
- **아이디어**: 텍스트 기반 파일·PDF 전사 시 결정론적 파서(OCR·정규식)만 둘 경계와 2단 VLM·LLM 구조화를 거칠 경계를 오류율·비용 실측치로 분리 (`doctree` `DRAFT-1`).
- **해야 할 일**: `handcrafted-python`과 연결된 OCR·VLM 전사 검증 실험 설계를 다시 잡고 재실험·재측정하기.

#### 07. `handcrafted-python`
- **하지 못한 한계**: 기존 100쪽 통제 실험의 `EAR 0%`(외란율 0.00%) 결과는 실험 설계 자체가 잘못되어 유효한 실증 근거로 쓸 수 없음.
- **아이디어**:
- **해야 할 일**: 잘못 설계된 `EAR 0%` 전사 검증 실험을 처음부터 다시 설계하고 재수행하기.

#### 08. `handcrafted-cpp`
- **하지 못한 한계**:
- **아이디어**:
- **해야 할 일**:

#### 09. `handcrafted-java`
- **하지 못한 한계**:
- **아이디어**:
- **해야 할 일**:

#### 10. `databases`
- **하지 못한 한계**: 단일 `main.sql`/`test.sql` 카타 틀만으로는 DB 설정(`config`) 파라미터 조정과 2-세션 동시성(MVCC·락·격리수준) 실험을 표현하기에 제약이 있음.
- **아이디어**: 개념(엔티티·관계) · 논리(데이터 모델·정규화·SQL) · 물리(스토리지·인덱스·트랜잭션·설정 `config`) 3계층 관점으로 다양한 DBMS를 해석하고, 컨피그 A/B 대조 및 다중 세션 시나리오 실험 구조 검토.
- **해야 할 일**:

#### 11. `cloud-devops`
- **하지 못한 한계**: 구 `devOps-LifeCycle`에서 분할 후 순수 `doctree handcrafted` 스켈레톤 리셋 상태.
- **아이디어**: 클라우드(AWS)·컨테이너(Docker/K8s/Podman)·관찰성·신뢰성 원서 9권 + 공식문서 3종 기반으로 재구축.
- **해야 할 일**:

#### 12. `software-architecture`
- **하지 못한 한계**: 신규 분할·스캐폴딩 초기 상태.
- **아이디어**: 소프트웨어 아키텍처·대규모 분산 시스템(DDIA)·확장성·API 설계 10권 기반 트레이드오프 분석 및 분산 패턴 실험 구축.
- **해야 할 일**:

#### 13. `networking`
- **하지 못한 한계**: 신규 분할·스캐폴딩 초기 상태.
- **아이디어**: HTTP·데이터통신·통신이론·멀티미디어 4권 및 HTTP/TLS RFC 표준 기반 프로토콜·프레이밍 실험 구축(`ebpf-wire-to-code-tracer` 계측 해석과 연계).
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
- **하지 못한 한계**: 3대 공학 표준 원서 PDF 5종 기반 상위 기준서는 정리되었으나 챕터·도메인별 심화 기준서 및 테스트 규칙은 단계적 작성 예정.
- **아이디어**: 참고용 원장으로 유지하되 아키텍처 판단은 닐 포드·마틴 파울러 정의를 준용.
- **해야 할 일**: 상단 [`1. 앞으로 할 일 — 3대 엔지니어링 표준 원서 심화`](#1-앞으로-할-일--3대-엔지니어링-표준-원서-심화-engineering-standards) 단일 체크리스트에서 통합 관리.

#### 17. `requirements-engineering`
- **하지 못한 한계**:
- **아이디어**: `P0 · P1 · P2` 우선순위 판정 기준(`docs/01-p1-...`)을 전 저장소 백로그 트리아지 기준으로 활용.
- **해야 할 일**:

#### 18. `engineering-baselines`
- **하지 못한 한계**:
- **아이디어**: `bin/` 등록 자체 CLI 18종 대상 `cli-audit --strict` 일괄 감사 정례화.
- **해야 할 일**:

#### 19. `coralstay-software-factory` (`backlog/` 있음)
- **하지 못한 한계**: 파이프라인 내 CLI 도구 간 결합 프로토콜(파일 원장 vs `stdio JSONL` vs `Unix Socket`/`JSON-RPC(MCP)`/`gRPC`)과 CLI·데몬 ↔ 웹 대시보드 간 프로토콜(정적 스냅샷 vs `REST+SSE` vs `WebSocket`), 그리고 각 파이프라인 경계별 LLM 에이전트 투입 기준(`? 여기에 꽂을까 말까?`)이 단일 ADR로 확정되지 않음.
- **아이디어**: 무-LLM 결정론적 하드 게이트로 고정할 경계와 격리 LLM 에이전트를 심을 경계를 비용(`$1` 상한)·지연·환각 위험 실측치로 판별하는 아키텍처 의사결정 매트릭스 수립 (`coralstay-software-factory` `DRAFT-1`).
- **해야 할 일**: CLI 간 · 웹페이지 간 프로토콜 선택 및 파이프라인 구간별 LLM 에이전트 배치 트레이드오프 SDD/ADR 작성 및 프로토타입 벤치마크 수행.

#### 20. `agent-orchestrator` (`backlog/` 있음)
- **하지 못한 한계**:
  - 상류(`freeride` · `doctree`)에서 텍스트 기반 파일을 변환해 축적한 수많은 검증 코드·주의사항(`PITFALLS`) 중 현재 태스크에 어떤 코드만 골라 문맥 오염 없이 프롬프트에 넣을지(`STEP 1 PICK ➔ STEP 2 ORCH`) 결정론적 검색·선별기가 아직 연결되지 않음.
  - 현재 격리 워크트리 프로세스 실행 상태와 `Verdict` 판정 결과를 외부 CLI나 웹 대시보드에 실시간 스트리밍하는 표준 IPC/웹 프로토콜 인터페이스가 없음.
- **아이디어**:
  - 단일 JVM(Java 25) 내부에 별도 서버 데몬 없이 임베디드 **Apache Lucene**(역색인·`BM25`·코드 식별자 토큰 검색)을 두어 태스크 카드 요구사항에 맞는 상위 참고 코드만 선별 주입 (`agent-orchestrator` `DRAFT-9`).
  - `stdio JSONL` 이벤트 스트림 또는 `SSE` 읽기 전용 상태 엔드포인트 경량 노출 검토.
- **해야 할 일**: `DRAFT-9` 기준으로 임베디드 Apache Lucene 색인·조회 포트 설계 및 목표 스니펫 `Recall@K`·토큰 절감률 실측.

#### 21. `claude-code-agile-hooks` (`backlog/` 있음)
- **하지 못한 한계**:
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

#### 24. `react-next-spring-postgresql-terraform-aws` (`backlog/` 있음)
- **하지 못한 한계**:
- **아이디어**: `Next.js ↔ Spring Boot` 실시간 상태 스트림 전달 구간에서 `REST + SSE` vs `WebSocket` 프로토콜 선택 실험 타겟으로 활용.
- **해야 할 일**:

#### 25. `media-orchestrator`
- **하지 못한 한계**: 초기 스켈레톤 단계 (`docker-compose` 및 워커 구현 예정).
- **아이디어**: Python FastAPI 게이트웨이 ↔ Protobuf/gRPC ↔ Go 워커 경계를 `ebpf-wire-to-code-tracer` 실측 대상으로 활용.
- **해야 할 일**:

#### 26. `ebpf-wire-to-code-tracer` (`backlog/` 있음)
- **하지 못한 한계**:
  - `BPF_RINGBUF_OUTPUT(events, 1 << 16)`이 `256 MB` 고정 커널 메모리를 점유하나 `s_cgroup_low_headroom`(`< 64 MB`) 가드가 LRU 해시맵만 축소해 소형 컨테이너(`128~256 MB`)에서 `ENOMEM`/OOM 위험이 남으며, `-m`(`--min-latency-us`) 필터가 유저 공간 사후 드롭 방식이라 고부하 RingBuf 대역폭을 줄이지 못함.
  - 단일 TCP 소켓 위 HTTP/2·gRPC 동시 스트림 멀티플렉싱(`sock_req_map` 1소켓=1`req_id`)과 M:N 유저 공간 코루틴(Go `goid`, Rust `Tokio`, JVM Virtual Thread — `active_ctx_map` OS `TID` 키)은 런타임 ABI 파편화 및 Verifier 복잡도 억제를 위해 현 단계 명시적 비목표(Non-Goals)로 선을 그음 (`decision-1`).
  - `trace_dashboard.html` 갱신이 정적 파일 방식이며 `tracer_agent.py`(LLM 병목 해석기)의 실시간 vs 사후 오프라인 RCA 경계가 미확정됨.
- **아이디어**:
  - **트랙 C 채택 (`decision-1`)**: 언어 비종속적 프로덕션 SLA 하드닝(`DRAFT-1`·`DRAFT-2`)과 커널 내 계층별(L2~L7) `BPF_PERCPU_ARRAY` `log2` 지연 히스토그램 상시 집계(`0 B` 전송) + 꼬리 지연 스파이크(Tail Exemplar) 선별 방출 2단 엔진(`DRAFT-3`) 결합.
  - 커널 데몬 ➔ 웹 대시보드 구간 `SSE` vs `WebSocket` 지연·부하 실측 및 무-LLM `[VERDICT]` 규칙 판정 대비 LLM RCA 에이전트 효용 검증.
- **해야 할 일**:
  - `DRAFT-1`: `256 MB` 고정 RingBuf의 `s_cgroup_low_headroom` 동적 축소 연동 및 `--ringbuf-mb` 옵션 추가.
  - `DRAFT-2`: 리눅스 표준 커널 프로파일링(`bpf_stats_enabled`, `veristat`, `kretprobe nmissed`) 및 개방 루프 Zero-Drop RPS / `Δp99.9` SLA 성적표 수립.
  - `DRAFT-3`: 커널 내 L2~L7 상시 `log2` 지연 히스토그램 + 꼬리 지연 Exemplar 선별 방출 2단 엔진 구현.

#### 27. `troubleshooting` (`backlog/` 있음)
- **하지 못한 한계**:
- **아이디어**:
- **해야 할 일**:

#### 28. `central-docs-collector`
- **하지 못한 한계**:
- **아이디어**:
- **해야 할 일**:

#### 29. `central-docs`
- **하지 못한 한계**: 서점 결제 영수증 원본이 없는 종이책 스캔본은 정확한 결제일 대신 `[판권지 최신 쇄 발행일 ~ PDF 스캔 생성일/Drive 입고일]` 상·하한 구간으로만 구매·소장 시점을 추정할 수 있음.
- **아이디어**: 로컬 234권 전수 PDF의 앞·뒤 판권지 Apple Vision OCR 및 PDF 메타데이터(`/CreationDate`, 페이지 수)를 전수 재추출해 구판 스캔본-신판 ISBN 역전과 서명 오매칭을 교정하고 도서별 소장 추정 구간을 명세.
- **해야 할 일**: 추후 온라인 서점(알라딘·예스24·교보문고 등) 주문내역 CSV 확보 시 결제일 단위로 소장 시점 상·하한 폭 좁히기.

#### 30. `github-gardenning`
- **하지 못한 한계**:
- **아이디어**:
- **해야 할 일**:

</details>
