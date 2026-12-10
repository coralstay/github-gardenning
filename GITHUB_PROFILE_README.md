<div align="center">

# coralstay

**지식의 코드 표현 · 자연어 태스크-코드 추적 (`Backlog.md`) · 붕괴 지점과 변화 측정 · 프롬프트 기반 Agent OS 제어**

`Agent OS` · `Agent Harness` · `Text-to-Executable-Code Pipeline` · `Deterministic Verification Gates`

[![저장소](./badges/repos.svg)](https://github.com/coralstay?tab=repositories)
[![런타임 환경](./badges/runtime.svg)](https://github.com/coralstay/dev-toolchain)
[![작업 방식](./badges/languages.svg)](https://github.com/coralstay/coralstay-software-factory)
[![추적 기록](./badges/archive.svg)](https://github.com/coralstay/central-docs)

</div>

---

이 공간의 26개 저장소는 대학 시절 만들던 **발화 의도 추론 시스템(당시 앞단 STT는 완성하지 못함)** 에서 품었던 질문—*“사람의 자연어 발화 속 의도를 어떻게 놓치지 않고 시스템 동작으로 옮길 것인가”*—의 연장선에 있습니다.
현재는 텍스트로 이루어진 모든 파일을 실행 코드와 단위 테스트로 가져오고, 축적된 코드 중 필요한 자산을 역색인 검색(Apache Lucene)으로 선별해 **Agent OS(에이전트 하네스)** 위에서 태스크 카드·물리 훅·프로세스 격리·커널 실측으로 소프트웨어를 만들어 보며, **실제로 쓰는 도구와 에러가 터져 만든 장치, 설계가 틀려 다시 해야 하는 실험이 함께 놓인 개인 엔지니어링 작업장**입니다.

### 전체 프로그램 동작 흐름 (저장소별 실제 역할 · 프로토콜 및 LLM 에이전트 배치 고민 지점)

> 점선 박스(`❓`)는 현재 설계 중인 **CLI ↔ CLI / CLI·데몬 ↔ 웹페이지 간 통신 프로토콜 선택 문제**와, 무-LLM 결정론적 도구 사이에 **“여기에 LLM 에이전트를 꽂을까 말까?”** 를 저울질하는 아키텍처 분기점입니다.

```mermaid
flowchart TD
    classDef dilemma fill:#fffbeb,stroke:#d97706,stroke-width:2px,stroke-dasharray: 5 5,color:#78350f;
    classDef proto fill:#eff6ff,stroke:#2563eb,stroke-width:2px,stroke-dasharray: 5 5,color:#1e3a8a;

    subgraph BASE["0. 기반 환경 · 통합 CLI 허브 · 서명 분리 (dev-toolchain · bin · upkeep)"]
        ENV["dev-toolchain · bin · upkeep<br/>언어 버전·오프라인 오픈소스 48종·통합 CLI 56종 고정 및 사람(Touch ID)/AI 서명 키 물리 분리"]
    end

    subgraph STEP1["1. 텍스트 파일 인제스천 및 검증 코드 축적 · 검색 선별 (freeride · doctree · Apache Lucene)"]
        DOCTREE["doctree (CLI: doctree)<br/>텍스트로 이루어진 모든 파일을 구조화하고 코드 실습·검증 스켈레톤 생성"]

        subgraph TRACKS["freeride 하위 실행 트랙 (CS 실습 저장소 6종 + 확장 스캐폴딩 트랙 9종)"]
            LLM_DOC["갈래 A · LLM이 해석한 자연어-코드<br/>텍스트 기반 목표 코드와 자주 틀리는 주의사항(PITFALLS) 정리본"]
            HUMAN_DOC["갈래 B · 사람이 직접 타이핑한 동작 코드<br/>빈 뼈대에 직접 타이핑(omnivim)하고 테스트를 통과시킨 코드"]
            DOMAIN_DOC["갈래 C · 확장 트랙 산식·요건 코드 패키지<br/>비-CS 텍스트 원문의 요건과 산식을 실행·단위 테스트 코드로 변환"]
        end

        LLM_Q1{{"🤖❓ 여기에 LLM 에이전트를 꽂을까 말까? [인제스천·코드 추출 경계]<br/>텍스트로 이루어진 모든 파일 → 실행 가능한 코드 스켈레톤 추출 시<br/>결정론적 파서(OCR·정규식)만 둘까 vs 2단 VLM·LLM 구조화 에이전트를 심을까?"}}:::dilemma

        PICK{"주입할 참고 코드 검색 · 선택 — Apache Lucene<br/>(“어떤 코드를 가져올 것인가”: 단일 JVM 내장 역색인·BM25로<br/>LLM 정리본 · 사람 작성본 · 검증 테스트 코드 선별)"}

        DOCTREE --> LLM_DOC & HUMAN_DOC & DOMAIN_DOC
        DOCTREE -.- LLM_Q1
        LLM_DOC -->|"LLM 정리본"| PICK
        HUMAN_DOC -->|"사람 작성본"| PICK
        DOMAIN_DOC -->|"산식·검증 테스트"| PICK
    end

    subgraph STEP2["2. 요구사항 정형화 · 태스크 승인 · 프로세스 킬 문맥 초기화 · 격리 구현 (Agent OS · coralstay-software-factory 계열)"]
        PLAN["requirements-engineering + Backlog.md + agile-hooks (CLI: req-lint · backlog · work-order)<br/>EARS·양방향 추적성(RTM) 및 완료 조건·작업 순서를 린트·훅으로 검증한 뒤 사람이 승인해 태스크 카드로 확정"]
        KILL1["작성 프로세스 강제 종료 (Sigkill Foundry)<br/>카드 확정 즉시 작성하던 CLI 세션을 kill로 종료해 이전 대화 문맥 소거"]
        SIGN["upkeep + claude-code-agile-hooks (2차 Touch ID 착수 승인)<br/>사람이 하드웨어 키(Touch ID)로 계획 승인 서명 커밋을 남겨야 착수 허용"]
        ORCH["agent-orchestrator (CLI: agent-orchestrator)<br/>격리 git worktree에서 문맥 없는 새 프로세스 스폰 시 태스크 카드 + Lucene 선별 코드 주입"]
        GATE["agile-hooks · source-header · git-commit-tool<br/>테스트·머리말 4절 통과 시 출처 트레일러를 기록하고 격리 프로세스가 커버리지·품질 판정"]
        KILL2["agent-orchestrator 프로세스 회수 · 3차 사람 최종 병합<br/>종료 즉시 에이전트 프로세스를 kill로 폐기·판정 (원격 push 차단 ➔ 사람이 리뷰 후 PR 병합)"]

        LLM_Q2{{"🤖❓ 여기에 LLM 에이전트를 꽂을까 말까? [태스크 분해·독립 심판 경계]<br/>태스크 초안 분해 · 코드 정합성 검토 · 의미론적 코드 리뷰에<br/>무-LLM 정적 게이트(훅·린트·단위 테스트)로 끝낼까 vs 격리된 LLM 심판 에이전트를 심을까?"}}:::dilemma

        PROTO_CLI{{"🔌❓ CLI ↔ CLI 파이프라인 프로토콜 무엇을 고를까?<br/>17종 자체 CLI(doctree ↔ req-lint ↔ work-order ↔ agent-orchestrator ↔ source-header ↔ central-docs) 결합:<br/>파일 원장(Markdown·TSV·Git) vs stdio JSONL 파이프 vs Unix Socket / JSON-RPC(MCP) · gRPC?"}}:::proto

        PLAN --> KILL1 --> SIGN --> ORCH --> GATE --> KILL2
        PLAN -.- LLM_Q2
        GATE -.- LLM_Q2
        ORCH -.- PROTO_CLI
    end

    subgraph STEP3["3. 실환경 커널 측정 · 웹 관측 및 감사 역추적 (타겟 서비스 · eBPF 측정기 · 중앙 아카이브)"]
        TARGET["react-next-spring-postgresql-terraform-aws<br/>검증·병합된 코드가 리눅스 서버(Rocky Linux VM · k3s)와 풀스택 웹 환경에서 구동"]
        EBPF["ebpf-wire-to-code-tracer (CLI: krayctl · tracer_daemon)<br/>패킷 수신 ➔ 커널·스케줄러 대기 ➔ 함수 실행 전 구간을 나노초 실측해 숨은 병목 판별"]
        ARCHIVE["troubleshooting · central-docs-collector (CLI: central-docs) ➔ central-docs · github-gardenning<br/>병목·장애를 최소 코드로 재현하고 프롬프트·결정·커밋·서지 원장을 정화·보관해 다음 태스크로 환류"]

        PROTO_WEB{{"🌐❓ CLI·커널 데몬 ↔ 웹페이지 간 프로토콜 무엇을 고를까?<br/>krayctl/tracer_daemon · agent-orchestrator 상태 ↔ 웹 대시보드(trace_dashboard · Next.js) 전달:<br/>정적 JSON/SVG 스냅샷 vs REST + SSE(단방향 스트림) vs WebSocket(양방향 제어) vs gRPC-Web?"}}:::proto

        LLM_Q3{{"🤖❓ 여기에 LLM 에이전트를 꽂을까 말까? [커널 관측·장애 RCA 환류 경계]<br/>나노초 eBPF 병목 로그([VERDICT]) → 근본 원인 요약 및 재현 태스크 카드 초안 생성 시<br/>결정론적 임계치 판정기만 둘까 vs RCA 진단 에이전트(tracer_agent)를 심을까?"}}:::dilemma

        TARGET --> EBPF --> ARCHIVE
        TARGET -.- PROTO_WEB
        EBPF -.- PROTO_WEB
        EBPF -.- LLM_Q3
        ARCHIVE -.- LLM_Q3
    end

    ENV -->|"고정 런타임 · 오픈소스 번들"| DOCTREE
    ENV -->|"고정 런타임 · 분리 서명 키"| PLAN
    PICK -->|"Apache Lucene으로 선별한 참고 코드 첨부"| ORCH
    KILL2 -->|"사람 리뷰 후 PR 병합"| TARGET
    ARCHIVE -->|"실측 병목 · 개선점 환류"| PLAN
```

---

## 1. 저장소 아키텍처 카탈로그 (설계 배경 · 핵심 책임 · CLI 도구 · 참조/트리거 · 산출물)

### [기반 플랫폼] 런타임 고정 · 통합 CLI 허브 · 하드웨어 서명 분리 · 엔트리포인트 (`4개`)

| 저장소 | 설계 배경 | 핵심 책임 | CLI 도구 (`bin/` · 스크립트) | 참조 · 트리거 | 산출물 (Artifacts) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **01**<br>[dev-toolchain](https://github.com/coralstay/dev-toolchain) | 도구 자동 업데이트에 따른 환경 드리프트를 차단하고 동일한 로컬 런타임 기준선 재현 | 언어 런타임(`asdf`), 오픈소스 48종(`.bundle`), 저장소 심링크·주 담당(`Steward`) 단일 선언 및 드리프트 검증 | `dev-toolchain`<br>`dev-toolchain-uninstall` | `.tool-versions`, `workspace/{repos,links,tools}.tsv` | 고정된 로컬 런타임·버전별 워크트리, 드리프트 감지 시 `exit 1` |
| **02**<br>[bin](https://github.com/coralstay/bin) | 하위 20여 개 저장소별 실행 경로 파편화와 시스템 전역 바이너리 혼입 드리프트를 단일 허브로 통합 | 자체 제작 도구 `17종`과 핀 고정 `@oss` 오픈소스 도구 `39종`을 단일 POSIX 상대 심볼릭 링크(`56종`) 허브로 집약 | `~/githubs/bin/*` *(56종 통합 CLI 허브)* | `dev-toolchain/workspace/{links,tools}.tsv` 매니페스트 | 단일 `PATH` 실행 진입점 허브 및 56종 CLI 카탈로그 |
| **03**<br>[upkeep](https://github.com/coralstay/upkeep) | 사람의 최종 승인권(Touch ID)과 AI 에이전트 서명 신원을 암호학적으로 분리하고 운영 사고 예방 | Secure Enclave 기반 3신원(`human` / `ai-claude-code` / `ai-antigravity`) SSH 서명 분리, 저장소 재초기화·이관 가드 및 운영 마찰 기록 | `scripts/{reinit-preview,reinit,archive-transfer,install-antigravity-rules}.sh`<br>`scripts/identity/apply-identity.sh` | 하드웨어 공개키, 운영 백로그 스펙, 사용자 Touch ID 서명 이벤트 | 분리된 Git 서명 환경, 아카이브 이관·재초기화 스크립트 및 런북 |
| **04**<br>[coralstay](https://github.com/coralstay/coralstay) | 26개 저장소의 출발 질문과 종단간 Agent OS 파이프라인 토폴로지를 단일 진입점에서 안내 | 자체 정적 SVG 배지, 전체 프로그램 동작 흐름도(프로토콜·LLM 배치 분기 포함) 및 26개 저장소 카탈로그 제공 | — *(정적 프로필 엔트리포인트)* | 파이프라인 토폴로지 다이어그램 및 저장소별 명세 | `github.com/coralstay` 프로필 대문 및 로컬 루트(`~/githubs/README.md`) 가이드 |

---

### [지식 인제스천 · 검증 샌드박스] 텍스트 기반 파일의 코드화 및 다언어 실행 검증 (`9개`)

| 저장소 | 설계 배경 | 핵심 책임 | CLI 도구 (`bin/` · 스크립트) | 참조 · 트리거 | 산출물 (Artifacts) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **05**<br>[freeride](https://github.com/coralstay/freeride) | 텍스트로 이루어진 모든 파일(234권 도서·논문·원문 데이터 등)의 개념과 요건을 열람에 그치지 않고 실행 코드·단위 테스트 패키지로 표준화 | 하위 실습 저장소 6종 및 확장 스캐폴딩 트랙 9종(순수 스켈레톤 직접 추적)의 공통 토폴로지(`layout.yaml`), 저작권 원본 3중 격리(`.gitignore`), 표준 카타 디렉터리 규격 정의 | — *(`layout.yaml` 매니페스트 · `doctree` CLI로 제어)* | `layout.yaml` 컴포넌트 매니페스트 및 카타 레이아웃 규약 | 전 트랙 표준 검증 패키지(`main.*`, `test.*`, `PITFALLS.md`, `.skeleton/`) |
| **06**<br>[doctree](https://github.com/coralstay/doctree) | 텍스트 기반 파일·PDF에서 서식 왜곡·악성 객체 없이 본문과 코드를 추출하고 트랙 스켈레톤 프로비저닝 | 234권 서재 `SHA-256` 3-Way 동기화·분류, 64B 슬라이딩 윈도 PDF 위협 감사, Apple Vision OCR·2단 VLM 추출, 15개 트랙 스캐폴딩·초기화 제어 | `doctree` *(18종 서브커맨드: `update`·`classify`·`sync`·`pull`·`organize`·`audit`·`scaffold`·`parse`·`ocr`·`vlm`·`practice`·`snippet` 등)* | Google Drive 메타데이터(`readonly`), 로컬 텍스트 기반 파일·PDF 코퍼스, `category_tree.yaml` | 정적 도서 분류 트리, 페이지별 구조화 마크다운/섹션 IR, 트랙별 코드 스켈레톤 |
| **07**<br>[handcrafted-python](https://github.com/coralstay/handcrafted-python) | 문서 추출 파이프라인의 실패 경계를 통계로 실증하고 CPython 내부·ML/LLM 원리를 코드로 검증 | 13권(`7,344p`) 층화 표본 100쪽 대응표본 통제 실험(순수 파이썬 정확 통계 엔진 `stats.py`) 및 Python·ML 실행 모듈/스니펫 검증 | `./hc`<br>`./{run,test,reset,locate,snippets,help}.py` | 100쪽 고정 표본, Python/ML 원서 예제 및 오픈소스 소스 | 전사 통제 실험 프레임워크 *(기존 `EAR 0%` 실험 설계 결함 확인 ➔ 재설계·재수행 예정)*, 실행 검증 모듈 및 승인 스니펫 |
| **08**<br>[handcrafted-cpp](https://github.com/coralstay/handcrafted-cpp) | CMake 전체 재빌드 지연을 제거하고 C/C++17·알고리즘·리눅스 시스템 코드의 가짜 그린 테스트 차단 | `libgtest_main.a` 직접 링크 기반 `0.1초` 고속 테스트 러너 구동 및 C++/알고리즘/시스템 코드 검증 *(신규 추출 파이프라인 재적용 중)* | `./scripts/{run,test,reset,locate,snippets,help}.sh` | C++17·알고리즘·TLPI 예제, `main.cpp`/`test.cpp` | 고속 단위 테스트 바이너리·판정 로그 및 공허한 단언(`EXPECT_TRUE(true)`) 반증 기록 |
| **09**<br>[handcrafted-java](https://github.com/coralstay/handcrafted-java) | AI 정답 대필을 차단한 빈 스켈레톤 위에서 Java 25 언어·JVM 명세(JLS/JVMS) 원전 동작 검증 | JLS 25 1~19장 챕터별 `TODO`·`@Disabled` 빈 스캐폴드 제공 및 JDK 25 `--enable-preview` + JUnit 6 실행 검증 *(스켈레톤 리셋 상태)* | `./scripts/{run,test,reset,locate,snippets,help}.sh`<br>`./gradlew` | JLS 25 챕터 명세, 스켈레톤 기반 `*Demo.java` 구현체 | JLS 규약별 컴파일·JUnit 검증 리포트 및 JVM 스니펫 |
| **10**<br>[databases](https://github.com/coralstay/databases) | 이론적 DB 모델과 실제 스토리지 엔진별 옵티마이저 실행계획·MVCC·락 경합 사이의 차이 실측 | 18권 DB 서적 기반 7종 DBMS 컨테이너(`PostgreSQL`, `MySQL`, `Oracle XE` 등) 구동 및 실행계획(`EXPLAIN`) 비교 *(실재 쿼리 전환 중)* | `./scripts/{run,test,reset,locate,snippets,help}.sh` | `schema.sql`, `main.sql`·`test.sql` 쿼리 워크로드 | 엔진별 `EXPLAIN` 실행계획·성능 실측치 및 SQL 안티패턴 경계 |
| **11**<br>[devOps-LifeCycle](https://github.com/coralstay/devOps-LifeCycle) | 클라우드 인프라의 상태 전이 결함과 아무것도 검증하지 않고 통과하는 공허한 형식 명세를 오프라인에서 검출 | 30개 AWS 시나리오의 Terraform `mock_provider` 테스트, OPA 정책 검증, 66개 `TLA+` 불변식(고의 버그 주입 반증 포함) 검증 | `./scripts/{run,test,reset,locate,snippets,help}.sh` | Terraform 모듈 36종, `spec.tla`/`.cfg`, OPA Rego 정책 | 돌연변이 버그 주입을 포착한 상태 불변식 및 오프라인 IaC 검증 리포트 |
| **12**<br>[coding-style-refactoring-principles](https://github.com/coralstay/coding-style-refactoring-principles) | 9대 설계·리팩터링·테스트 고전의 원칙 적용 시 모듈 결합도와 회귀 테스트 안정성 변화 검증 | 명령-조회 분리(CQS) 상태 검증 테스트와 다언어(`Python`·`Java`·`C++`·`TS`) 동작 보존 리팩터링 샌드박스 *(원서 예제 기반 재구축 중)* | `./scripts/{run,test,reset,locate,snippets,help}.sh` | 코드 스멜·강결합 레거시 예제 및 리팩터링 스펙 | 하류 훅 게이트 및 독립 코드 리뷰 판정용 품질 규칙 |
| **13**<br>[omnivim](https://github.com/coralstay/omnivim) | 멀티 에디터 간 키맵 불일치 마찰을 제거하고 144개 텍스트 편집 연산을 바이트 단위 결과로 결정론적 채점 | 4개 환경(Neovim·Vim·IdeaVim·VS Code) 키바인딩 단일 원천 동기화 및 헤드리스 Neovim `0.1초` 바이트 `diff` 채점기 운영 | `omnivim` · `omnivim-ai`<br>`practice` · `check` · `reset` | 단일 키맵 명세(`vimrc_practical.vim`), 키스트로크 시퀀스 | 멀티 에디터 동기화 설정 및 무-LLM 결정론적 바이트 채점 결과 |

---

### [요구사항 공학 · Agent OS 오케스트레이션 · 정책 게이트] 요구사항 린트 · 백로그 격리 실행 · 프로비넌스 (`6개`)

| 저장소 | 설계 배경 | 핵심 책임 | CLI 도구 (`bin/` · 스크립트) | 참조 · 트리거 | 산출물 (Artifacts) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **14**<br>[requirements-engineering](https://github.com/coralstay/requirements-engineering) | 상류 자연어 명세의 모호어·환경 가정(`D`) 누락·추적성 단절이 하류 코드 생성 결함을 증폭시키는 것을 사전 차단 | `P0·P1·P2` 요구공학 체계(`ISO/IEC/IEEE 29148` · `Zave & Jackson` · `EARS` · `GORE` · `Promptware RE`), 표준 템플릿 및 무의존성 요구사항·양방향 추적성(`RTM`) 린터 | `req-lint` *(`check` · `stats` · `--require-trace` · `--strict`)* | 마크다운 `SRS` 표(`FR-*`·`NFR-*`·`ASM-*`) 및 `RTM` 추적 매트릭스 | `R000~R008` 정적 진단 리포트(`exit 0/1`), `EARS` 구문·우선순위 통계 JSON |
| **15**<br>[coralstay-software-factory](https://github.com/coralstay/coralstay-software-factory) | 단일 세션이 구현과 검증을 겸할 때 발생하는 자기합리화와 문맥 오염을 프로세스 격리로 차단 | `Backlog.md` 태스크 분해 + ‘독립 프로세스 스폰 및 `kill -9` 회수’ 아키텍처(Sigkill Foundry) 5부작 SDD 설계서, 설계 전파 계약(`Refs:`), 아키텍처 반증·미결 질문 20종 정의 | `build-diagrams`<br>`backlog` *(`@oss` 번들 CLI)* | 시스템 요구사항, 아키텍처 결정(ADR), Graphviz/Mermaid 원본 | 상위 SDD 설계 계약서(`26문서`) 및 테마 적응형 SVG 아키텍처 도식(`21종`) |
| **16**<br>[agent-orchestrator](https://github.com/coralstay/agent-orchestrator) | `Backlog.md` 태스크 스펙과 상류에서 선별한 참고 코드(Apache Lucene 역색인 연동 예정)를 문맥이 비워진 격리 워크트리 프로세스에 주입해 실행하고 독립 판정 수행 | 미병합 브랜치 락 검사, 임베디드 Apache Lucene 기반 참고 코드 역색인 선별(`DRAFT-9`), 태스크별 `git worktree` 격리 스폰(`$1` 상한·`push` 차단), `SIGTERM -> SIGKILL` 회수, 백로그 상태 기반 독립 `Verdict` 판정 | `agent-orchestrator` | `Backlog.md` 태스크 카드(`task-ID.md`), 상류 검증 코드 색인, `AllocationPolicy` | 격리 태스크 브랜치 커밋, `Verdict` 판정 로그, 실패 시 디버깅용 보존 워크트리 |
| **17**<br>[claude-code-agile-hooks](https://github.com/coralstay/claude-code-agile-hooks) | 프롬프트 지시만으로는 우회·생략되는 애자일 절차와 테스트 규율을 밀리초 단위 런타임 훅으로 물리 강제 | 훅 간 `import 0건` 독립 스크립트 39종으로 계획 승인(Touch ID 서명 키 검증), 선행 테스트(TDD), 설정 변조 차단, `Backlog.md` 위상 정렬 순서 강제 | `agile-hooks-install`<br>`work-order`<br>*(+ 런타임 훅 `hooks/*.py` 39종)* | 에이전트 라이프사이클 훅 이벤트 JSON(`PreToolUse` 등), `backlog/` 상태 | 실행 허용(`exit 0`) 또는 사유 피드백 차단(`exit 2`), 파이프라인 감사 트레이스 |
| **18**<br>[coding-agent-git-commit-tool](https://github.com/coralstay/coding-agent-git-commit-tool) | 태스크 카드(`Task-Id`)와 실제 코드 커밋·생성 모델 간의 프로비넌스(출처) 사슬을 우회 없이 기록 | `--no-verify` 우회 불가 `prepare-commit-msg` 단일 훅에서 커밋 포맷 검증 및 태스크·에이전트 귀속 트레일러 자동 주입 | `git-commit-tool`<br>*(+ `githooks/prepare-commit-msg`)* | `git commit -m/-F` 페이로드, `task/<ID>` 브랜치 컨텍스트, 에이전트 환경변수 | `Task-Id`·`AI-Agent`·`Hooks-Commit`·`Signed-off-by` 트레일러가 기록된 Git 커밋 |
| **19**<br>[source-header](https://github.com/coralstay/source-header) | 프롬프트 기반 제어 환경에서 모든 소스 파일이 설계 이유·검증 근거·적용 한계를 파일 자체에 명시하도록 강제 | 외부 의존성 없는 23종 확장자 SPDX 라이선스 검증, `[왜·동작·확인·한계]` 4단 머리말 검사, 하단 번호 주석 매칭 린트 | `source-header` | 23종 확장자 소스·문서 파일 및 `.source-header.json` 정책 | 헤더·설계 메타데이터 린트 리포트(`exit 0/1`) 및 표준 헤더 보일러플레이트 |

---

### [타겟 워크로드 · 커널 관측 · 감사 원장] 풀스택/폴리글랏 런타임 · eBPF 실측 · 아카이브 역추적 (`7개`)

| 저장소 | 설계 배경 | 핵심 책임 | CLI 도구 (`bin/` · 스크립트) | 참조 · 트리거 | 산출물 (Artifacts) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **20**<br>[react-next-spring-postgresql-terraform-aws](https://github.com/coralstay/react-next-spring-postgresql-terraform-aws) | 상위 정책 게이트와 오케스트레이션 파이프라인을 실제 풀스택 웹·DB·클라우드 인프라 워크로드에서 종단간 검증 | Next.js 16 · Spring Boot 4(Java 25) · PostgreSQL 18(`SQLState` 분리·비풀링 마이그레이션) · Rocky VM `k3s` · 월 `$30` Spot 비용 하드 게이트 통합 타겟 | `./scripts/{dev-stack,vm,k8s,deploy-backend,deploy-frontend,cost,cost-guard,test,e2e}.sh` | HTTP/OAuth 트래픽, DB 트랜잭션, Terraform IaC·VM 매니페스트 | 경계면 검증된 풀스택 애플리케이션 아티팩트 및 운영 마찰·비용 게이트 실측 데이터 |
| **21**<br>[media-orchestrator](https://github.com/coralstay/media-orchestrator) | 다언어(Python 게이트웨이 ↔ Go 워커) 서비스 간 비정형 JSON 결합 대신 강타입 Protobuf/gRPC 경계 실험 | `proto/media.proto` 단일 인터페이스 계약 기반 `gateway-fastapi` ↔ `worker-gin` 폴리글랏 작업 오케스트레이션 토폴로지 *(초기 스켈레톤 단계)* | — *(초기 스켈레톤 · `docker-compose` 구성 예정)* | `proto/media.proto` RPC 스키마 및 미디어 작업 요청 | Protobuf v3 서비스 계약 및 게이트웨이·워커 분리 디렉터리 골격 |
| **22**<br>[ebpf-wire-to-code-tracer](https://github.com/coralstay/ebpf-wire-to-code-tracer) | 애플리케이션 런타임 시계가 놓치는 커널 내부 유령 지연을 나노초 단위로 계측하고 유저스페이스 시뮬레이터 착시 반증 | C/Python 기반 `L2 XDP ~ L7 Uprobe` 커널 eBPF 트레이서 구동 및 Rocky Linux 실커널 대조 검증 *(무음 폴백·오프셋 불일치 적발 실험장)* | `krayctl`<br>`tracer_daemon`<br>`tracer_agent.py` | 리눅스 커널 BTF·트레이스포인트 이벤트(`progs/*.bpf.c`), 실커널 네트워크 패킷 | 단일 `req_id` 계층별 나노초 텔레메트리, 병목 판정(`[VERDICT]`) 및 시뮬레이터 괴리 감사 리포트 |
| **23**<br>[troubleshooting](https://github.com/coralstay/troubleshooting) | 실전 런타임 장애 발생 시 추측을 배제하고 업스트림 원전 코드 대조와 결정론적 최소 재현 코드로 붕괴 조건 규명 | 장애별 RCA(근본 원인 분석서)와 100% 재현·복구 바이너리 보관 (사례 #1: OpenSSH·Secretive 원전 대조로 `SOCK_STREAM` 4B `short read` 붕괴 조건 `0/5 -> 5/5` 재현 및 C 프레임 재조립 실증) | `troubleshooting-1/secretive_repro.py`<br>`framing_demo` *(C 릴레이)* | 장애 증상 로그, 업스트림 C/Swift 소스, 분할 바이트 스트림 | 결정론적 장애 재현 스크립트, C 프레임 재조립 릴레이(`framing_demo.c`), RCA 리포트 |
| **24**<br>[central-docs-collector](https://github.com/coralstay/central-docs-collector) | 로컬 세션 만료(30일)로 휘발되는 프롬프트와 백로그 의사결정·커밋 이력을 민감정보 노출 없이 영구 수집 | 4대 AI 클라이언트 세션 로그 Append-only 병합, 다계층 PII·시크릿·저작권 정화 파이프라인, 권한·맥락 5계층(시스템 정책~실행 결과) 분류 및 `launchd` 주기 스냅샷 | `central-docs` *(`--git-snapshot` · `--install-launchd` · `--test` · `-f`)* | 전 저장소 문서·`Backlog.md` 아티팩트·Git 로그 및 로컬 에이전트 트랜스크립트 | 정화 완료된 공개 중앙 아카이브([`central-docs`](https://github.com/coralstay/central-docs)) 스냅샷 및 수집 커버리지 감사표 |
| **25**<br>[central-docs](https://github.com/coralstay/central-docs) | 참조 문헌·자연어 프롬프트·아키텍처 결정이 시스템 변화로 이어진 전 과정을 외부 검증 가능한 공개 원장으로 제공 | 설계·태스크·규칙 자산(5단계 맥락 계층), 정화 프롬프트 원장, `234`건(`111,056p`) 보유 도서·논문 전수 판권지 Vision OCR(`206권`)·`ISBN-13`(`211권` 체크섬 100%)·`DOI`/`arXiv`(`13편`) 및 구매·소장 추정 구간(전자책 열람증빙 `42건` 포함) 원장 호스팅 | — *(`central-docs` CLI가 자동 발행·검증)* | `central-docs-collector` 정화 파이프라인 출력 및 전수 재검증 서지 메타데이터 | 저장소별 `by-repo/`, 계층별 `prompt-hierarchy/`, [`verified-library-catalog.md`](https://github.com/coralstay/central-docs/blob/main/references/verified-library-catalog.md) |
| **26**<br>[github-gardenning](https://github.com/coralstay/github-gardenning) | 자연어 프롬프트 코퍼스와 실제 코드 커밋·게이트 구현체 간의 인과 매핑 및 아키텍처 역추적 분석 | 전체 워크스페이스 토폴로지 맵(`maps/00~06`), 프롬프트 의도별 코드 결정·붕괴 방어 매핑(`prompt-methods/01~09`), 프로필 엔트리포인트 설계 원본 및 한계 원장 관리 | — *(정적 아키텍처 분석 및 `trace_dashboard.html` 뷰어)* | 전 저장소 소스 트리·커밋 히스토리·프롬프트 코퍼스 및 서지 원장 | 9편의 프롬프트-코드 프로비넌스 분석 보고서 및 워크스페이스 종합 아키텍처 맵 |

> **확장 스캐폴딩 트랙 (`freeride`) 및 구 이력 보관 조직**:
> - [`freeride/layout.yaml`](https://github.com/coralstay/freeride/blob/main/layout.yaml)에는 독립 Git 저장소 6종 외에 확장 스캐폴딩 트랙 9종(`handcrafted-ts`, `math`, `it-certifications`, `law`, `business`, `real-estate`, `architecture`, `learning`, `research`)이 정의되어 있으며, 저작권 원본(`contents/`·`content_data/`·`.opensource/`)은 3중 격리한 채 순수 카타 스켈레톤 골격만 [`freeride`](https://github.com/coralstay/freeride) 저장소에서 직접 추적·공유합니다.
> - 재초기화 이전의 초기 실험 커밋·PR·이슈 원형(18개 저장소)은 읽기 전용 보관 조직 **[coralstay-archive](https://github.com/coralstay-archive)** 에 전부 공개(`Public · Archived`)되어 있습니다.

---

## 2. 현재 고민 중인 아키텍처 분기점 및 미완성 한계 · 아이디어 원장

상단 흐름도에 표시한 참고 코드 선별 구조와 `❓` 미결 설계 질문들은 임의로 기술 스택을 고정하지 않고 **`Why(문제) · How(후보별 원리) · Verify(실측 기준) · Limit(대가·한계)`** 기준으로 비교 실험하며 결정합니다.

| 고민 주제 | 왜 필요한가 (`Why`) | 후보 및 동작 원리 (`How`) | 무엇으로 확인하는가 (`Verify`) | 적용 경계 및 한계 (`Limit`) |
| :--- | :--- | :--- | :--- | :--- |
| **🔍 참고 코드 검색·선별 경계 (`STEP 1 PICK ➔ STEP 2 ORCH` · Apache Lucene)** | 텍스트로 이루어진 모든 파일을 실행 코드로 옮겨 축적할수록 전체 코드를 프롬프트에 다 넣으면 토큰 폭증·문맥 오염이 생기고, 외부 상주 벡터 DB를 띄우면 로컬 무데몬 원칙이 깨짐 | 단일 JVM(`agent-orchestrator`, Java 25) 내부에 서버 데몬 없이 내장되는 **Apache Lucene**(역색인·`BM25`·코드 식별자 토큰 검색)으로 태스크 카드 요구사항에 맞는 검증 코드·주의사항(`PITFALLS`)만 선별해 프롬프트 주입 (`DRAFT-9`) | 대표 태스크별 목표 코드 재현율(`Recall@K`), 무차별 주입 대비 토큰 절감률 및 의도 드리프트·재작업 감소율, 로컬 색인·조회 지연(`ms`) 실측 | 외부 검색 클러스터·상주 벡터 DB 데몬 없이 임베디드 Lucene 역색인으로 경계를 제한하며, 추상적 의미 유사도 한계는 `BM25` 베이스라인 실측 후에만 확장 여부 판단 |
| **🔌 CLI ↔ CLI 파이프라인 프로토콜 선택** | 17종 자체 CLI(`doctree` · `req-lint` · `work-order` · `agent-orchestrator` · `source-header` 등)가 셸 문자열 파싱으로만 얽히면 스키마 깨짐과 부분 실패 추적이 어려움 | ① **파일 원장(`Markdown`·`TSV`·`Git`)**: 영속 감사성 최고, 지연 큼<br>② **`stdio JSONL` 파이프**: 무데몬·저지연 스트리밍<br>③ **`Unix Socket` / `JSON-RPC(MCP)` · `gRPC`**: 강타입 양방향 호출 | 스키마 불일치 검출률, 프로세스 비정상 종료(`SIGKILL`) 시 상태 복구 가능성, 호출당 오버헤드(`ms`) 비교 | 로컬 단일 머신 작업장에 불필요한 브로커 데몬 상주를 피하고, 감사 추적이 필요한 경계는 파일 원장을 유지 |
| **🌐 CLI·데몬 ↔ 웹페이지 프로토콜 선택** | `krayctl`/`tracer_daemon` 나노초 계측치와 `agent-orchestrator` 격리 실행 상태를 웹 대시보드(`trace_dashboard` · `Next.js`)로 전달할 때 폴링 지연과 연결 복잡도가 충돌함 | ① **정적 `JSON/SVG` 스냅샷**: 서버리스·재현성 최고<br>② **`REST + SSE`**: HTTP 기반 단방향 실시간 로그·텔레메트리 스트림<br>③ **`WebSocket` / `gRPC-Web`**: 웹에서 프로세스 중단·제어까지 양방향 수행 | 초당 이벤트 처리량, 연결 단절 재연결 복구성, 브라우저·프록시 디버깅 단순성 실측 | 웹 UI에서 에이전트/트레이서 제어(`kill`/필터 변경)를 허용할지 읽기 전용 관측만 허용할지에 따라 단방향(`SSE`) vs 양방향(`WS`) 경계 확정 |
| **🤖 파이프라인 구간별 LLM 에이전트 배치 (`? 여기에 꽂을까 말까?`)** | 모든 단계에 LLM을 꽂으면 비용·지연·비결정성(환각)이 폭증하고, 반대로 정적 정규식만 쓰면 비정형 텍스트 파일·장애 맥락 해석에서 한계가 발생함 | ① **인제스천(`STEP 1`)**: OCR 정규식 vs 2단 VLM·LLM 코드 구조화<br>② **태스크·심판(`STEP 2`)**: 무-LLM 훅·단위 테스트 게이트 vs 격리 LLM 태스크 분해·의미 리뷰<br>③ **커널 RCA(`STEP 3`)**: 임계치 `[VERDICT]` vs RCA 초안 에이전트 | 결정론적 게이트 단독 베이스라인 대비 결함 포착 증가분(`Recall`), 오탐·환각률, 건당 비용(`$1` 상한)·지연 시간 대조 | 바이트 채점(`omnivim`), 요구사항 문법·추적 린트(`req-lint`), 서명·브랜치 격리(`agile-hooks`), 헤더 린트(`source-header`), 체크섬·컴파일 검증 등 **결정론적으로 판정 가능한 게이트에는 LLM을 절대 꽂지 않음** |

각 저장소에서 아직 해결하지 못한 한계, 구상 중인 아이디어, 후속 작업은 Git 마크다운 원장([`PROJECT_LIMITS_AND_IDEAS.md`](https://github.com/coralstay/github-gardenning/blob/main/PROJECT_LIMITS_AND_IDEAS.md))에 통합 갈무리한 뒤, 실제 착수 시점에 대상 저장소의 `backlog/drafts/`로 승격합니다 *(GitHub Issues는 외부 문의·제보 창구로만 사용합니다)*.

---

## 3. 로컬 워크스페이스 디렉터리 구조 (`~/githubs`)

로컬 루트(`~/githubs`)는 단일 `PATH` 진입점 저장소([`bin/`](https://github.com/coralstay/bin) 56종 CLI: 자체 도구 17종 + `Backlog.md` 등 오픈소스 39종)와 포크 없는 오프라인 오픈소스 번들 보관소(`opensource/` 48종, `Backlog.md`·`ruff`·`googletest`·`shellspec` 등 포함)로 묶여 재현됩니다.

```text
~/githubs/
├── .github-profile/             # [04] GitHub 프로필 대문 (루트 README.md 심링크 원본 + 자체 SVG 배지)
├── bin/                         # [02] 통합 실행 CLI 심링크 저장소 56종 (자체 도구 17종 + @oss 오픈소스 39종)
├── coralstay-software-factory/  # [15~18] Agent OS 상위 SDD 설계 + components/ 3개 태스크 실행·훅·커밋 추적 저장소
├── dev-tools/                   # [01, 13, 14, 19, 22, 24] 툴체인 · 요구공학(req-lint) · eBPF · 에디터 · 헤더 · 수집기
├── freeride/                    # [05~12] 텍스트 기반 파일의 실행 코드화 루트 + doctree + 실습 저장소 6종 + 스캐폴딩 9종
├── media-orchestrator/          # [21] Python FastAPI 게이트웨이 <-> Protobuf/gRPC <-> Go 워커 폴리글랏 스켈레톤
├── opensource/                  # 48종 외부 오픈소스 Git Bundle (.bundle + 태그별 워크트리, Fork 0개)
├── toy-project/                 # [20] 풀스택 · 리눅스 VM · 클라우드 경계 검증 타겟
├── troubleshooting/             # [23] 실전 장애 붕괴 조건 규명 · 100% 재현 코드 아카이브
└── upkeep/                      # [03] 하드웨어 서명 신원 분리 · 저장소 운영 가드
```
