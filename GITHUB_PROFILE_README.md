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

이 공간의 28개 저장소는 대학 시절 만들던 **발화 의도 추론 시스템(당시 앞단 STT는 완성하지 못함)** 에서 품었던 질문—*“사람의 자연어 발화 속 의도를 어떻게 놓치지 않고 시스템 동작으로 옮길 것인가”*—의 연장선에 있습니다.

현재는 텍스트로 이루어진 모든 파일을 실행 코드와 단위 테스트로 가져오고, 축적된 코드 중 필요한 자산을 역색인 검색(Apache Lucene)으로 선별해 **Agent OS(에이전트 하네스)** 위에서 태스크 카드·물리 훅·프로세스 격리·커널 실측으로 소프트웨어를 만들어 보며, **실제로 쓰는 도구와 에러가 터져 만든 장치, 설계가 틀려 다시 해야 하는 실험이 함께 놓인 개인 엔지니어링 작업장**입니다.

---

## 공유 프롬프트 · 의사결정 · 서지 공개 아카이브

이 작업장에서 주고받은 **자연어 프롬프트 원문(PII·시크릿 정화 완료)**, **5계층 맥락·의사결정 계보**, **프롬프트 ➔ 코드 인과 분석**, **234권 서재 재검증 원장**은 모두 공개 저장소로 투명하게 공유합니다 *(수집은 주기적 백그라운드 알림 없이 필요 시 `central-docs` 수동 스냅샷으로 갱신합니다)*.

| 공개 자산 | 바로가기 | 포함된 내용 |
| :--- | :--- | :--- |
| **Claude · Antigravity 프롬프트 쇼케이스** | [`prompts/README.md`](https://github.com/coralstay/central-docs/tree/main/prompts) · [`claude-and-antigravity.jsonl`](https://github.com/coralstay/central-docs/blob/main/prompts/data/claude-and-antigravity.jsonl) | Claude Code + Antigravity 전체 사용자 프롬프트(`5,000+건`, 최신 건수는 `prompts/README.md` 참조) — GitHub 웹 즉시 열람용 400 KB 이하 월별 분할 마크다운 + 정화 Raw JSONL ([`claude.jsonl`](https://github.com/coralstay/central-docs/blob/main/prompts/data/claude.jsonl) · [`antigravity.jsonl`](https://github.com/coralstay/central-docs/blob/main/prompts/data/antigravity.jsonl)) |
| **전체 4도구 통합 시계열 원장** | [`ALL_PROMPTS_TIMELINE.md`](https://github.com/coralstay/central-docs/blob/main/prompt__EXTRACTED__ALL_PROMPTS_TIMELINE.md) · [`DATASET.jsonl`](https://github.com/coralstay/central-docs/blob/main/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl) | Claude · Antigravity · Codex · Cursor 4대 도구 통합 시계열 프롬프트 원문(`5,000+건`) |
| **5계층 맥락 · 저장소별 프롬프트** | [`PROMPT_HIERARCHY.md`](https://github.com/coralstay/central-docs/blob/main/PROMPT_HIERARCHY.md) · [`by-repo/`](https://github.com/coralstay/central-docs/tree/main/by-repo) | 시스템 정책(`L0`)~실행 궤적(`L4`) 계층 분류 및 저장소별 프롬프트·ADR·커밋 로그 |
| **프롬프트 ➔ 코드 인과 분석** | [`github-gardenning/prompt-methods/`](https://github.com/coralstay/github-gardenning/tree/main/prompt-methods) | 프롬프트 의도가 실제 코드 결정·테스트·게이트 구현으로 이어진 9편의 분석 보고서 |
| **234권 서재 판권지 재검증 원장** | [`verified-library-catalog.md`](https://github.com/coralstay/central-docs/blob/main/references/verified-library-catalog.md) | 보유 도서·논문 234건(`111,056p`) 전수 판권지 Vision OCR(`206권`)·`ISBN-13`·소장 추정 구간 |
| **doctree 공식문서 · 표준 · 최신 소스 허브** | [`OFFICIAL_DOCS_AND_SOURCES.md`](https://github.com/coralstay/freeride/blob/main/references/OFFICIAL_DOCS_AND_SOURCES.md) · [`index.json`](https://github.com/coralstay/freeride/blob/main/references/index.json) · [`registry.yaml`](https://github.com/coralstay/freeride/blob/main/references/registry.yaml) | `doctree` 라이브 SSOT 포인터(`81개 정준 category_id` · Drive 스냅샷 + 로컬 코퍼스 전수 동적 연동) × 업스트림 오픈소스(`70종`) · 공식문서 · 국제/국가 표준(`54종`) 및 `doctree oss find\|check\|sync` 허브 |

---

## 전체 프로그램 동작 흐름 (저장소별 역할 · 프로토콜 및 LLM 배치 고민 지점)

> 점선 박스(`❓`)는 현재 설계 중인 **CLI ↔ CLI / CLI·데몬 ↔ 웹페이지 간 통신 프로토콜 선택 문제**와, 무-LLM 결정론적 도구 사이에 **“여기에 LLM 에이전트를 꽂을까 말까?”** 를 저울질하는 아키텍처 분기점입니다.

```mermaid
flowchart TD
    classDef dilemma fill:#fffbeb,stroke:#d97706,stroke-width:2px,stroke-dasharray: 5 5,color:#78350f;
    classDef proto fill:#eff6ff,stroke:#2563eb,stroke-width:2px,stroke-dasharray: 5 5,color:#1e3a8a;

    subgraph BASE["0. 기반 환경 · 통합 CLI 허브 · 서명 분리"]
        ENV["dev-toolchain · bin · upkeep<br/>런타임·오프라인 오픈소스 48종·통합 CLI 57종 고정<br/>사람(Touch ID) / AI 서명 키 물리 분리"]
    end

    subgraph STEP1["1. 텍스트 파일 인제스천 · 검증 코드 축적 · 검색 선별 (freeride · doctree · Apache Lucene)"]
        DOCTREE["doctree (CLI: doctree)<br/>텍스트로 이루어진 모든 파일을 구조화하고<br/>코드 실습·검증 스켈레톤 생성"]

        subgraph TRACKS["freeride 하위 실행 트랙 (CS 실습 저장소 6종 + 확장 스캐폴딩 9종)"]
            LLM_DOC["갈래 A · LLM 정리본<br/>목표 코드와 주의사항(PITFALLS)"]
            HUMAN_DOC["갈래 B · 사람 작성본<br/>직접 타이핑(omnivim)·테스트 통과"]
            DOMAIN_DOC["갈래 C · 확장 트랙 산식·요건<br/>비-CS 텍스트의 실행·단위 테스트화"]
        end

        LLM_Q1{{"🤖❓ 여기에 LLM 에이전트를 꽂을까 말까? [인제스천 경계]<br/>텍스트 파일 → 실행 코드 스켈레톤 추출 시<br/>결정론적 파서(OCR·정규식)만 둘까 vs 2단 VLM·LLM 구조화를 심을까?"}}:::dilemma

        PICK{"참고 코드 검색 · 선별 — Apache Lucene<br/>단일 JVM 내장 역색인·BM25로<br/>LLM 정리본 · 사람 작성본 · 검증 테스트 코드 선별"}

        DOCTREE --> LLM_DOC & HUMAN_DOC & DOMAIN_DOC
        DOCTREE -.- LLM_Q1
        LLM_DOC -->|"LLM 정리본"| PICK
        HUMAN_DOC -->|"사람 작성본"| PICK
        DOMAIN_DOC -->|"산식·검증 테스트"| PICK
    end

    subgraph STEP2["2. 요구사항 정형화 · 공학 표준 · 태스크 승인 · 프로세스 킬 초기화 · 격리 구현 (Agent OS)"]
        PLAN["requirements-engineering + engineering-standards + Backlog.md + agile-hooks<br/>(CLI: req-lint · backlog · work-order)<br/>SWEBOK·PMBOK·Testing 표준 및 EARS·양방향 추적성(RTM) 검증 후 사람 승인"]
        KILL1["작성 프로세스 강제 종료 (Sigkill Foundry)<br/>카드 확정 즉시 작성 CLI 세션 kill → 이전 대화 문맥 소거"]
        SIGN["upkeep + agile-hooks (2차 Touch ID 착수 승인)<br/>사람의 하드웨어 키 계획 승인 서명 커밋 후 착수 허용"]
        ORCH["agent-orchestrator (CLI: agent-orchestrator)<br/>격리 git worktree 새 프로세스 스폰 시<br/>태스크 카드 + Apache Lucene 선별 코드 주입"]
        GATE["agile-hooks · source-header · cli-audit · git-commit-tool<br/>테스트·머리말 4절·CLI 계약 통과 시 출처 트레일러 기록 및 독립 판정"]
        KILL2["agent-orchestrator 프로세스 회수 · 3차 사람 최종 병합<br/>종료 즉시 에이전트 프로세스 kill 폐기 (push 차단 ➔ 사람 PR 병합)"]

        LLM_Q2{{"🤖❓ 여기에 LLM 에이전트를 꽂을까 말까? [태스크 분해·심판 경계]<br/>태스크 초안 분해 · 코드 정합성 검토 · 의미론적 리뷰에<br/>무-LLM 정적 게이트로 끝낼까 vs 격리 LLM 심판 에이전트를 심을까?"}}:::dilemma

        PROTO_CLI{{"🔌❓ CLI ↔ CLI 파이프라인 프로토콜 무엇을 고를까?<br/>18종 자체 CLI(doctree ↔ req-lint ↔ cli-audit ↔ work-order ↔ agent-orchestrator ↔ source-header ↔ central-docs):<br/>파일 원장(Markdown·TSV·Git) vs stdio JSONL vs Unix Socket / JSON-RPC(MCP) · gRPC?"}}:::proto

        PLAN --> KILL1 --> SIGN --> ORCH --> GATE --> KILL2
        PLAN -.- LLM_Q2
        GATE -.- LLM_Q2
        ORCH -.- PROTO_CLI
    end

    subgraph STEP3["3. 실환경 커널 측정 · 웹 관측 · 감사 역추적"]
        TARGET["react-next-spring-postgresql-terraform-aws · media-orchestrator<br/>병합된 코드가 리눅스 서버(Rocky VM · k3s)·풀스택/폴리글랏 환경에서 구동"]
        EBPF["ebpf-wire-to-code-tracer (CLI: krayctl · tracer_daemon)<br/>패킷 수신 ➔ 커널·스케줄러 대기 ➔ 함수 실행 나노초 실측"]
        ARCHIVE["troubleshooting · central-docs-collector (CLI: central-docs)<br/>➔ central-docs · github-gardenning<br/>장애 최소 재현 및 프롬프트·결정·커밋·서지 정화 보관 ➔ 다음 태스크 환류"]

        PROTO_WEB{{"🌐❓ CLI·커널 데몬 ↔ 웹페이지 프로토콜 무엇을 고를까?<br/>krayctl/tracer_daemon · agent-orchestrator 상태 ↔ 웹 대시보드(trace_dashboard · Next.js):<br/>정적 JSON/SVG 스냅샷 vs REST + SSE vs WebSocket vs gRPC-Web?"}}:::proto

        LLM_Q3{{"🤖❓ 여기에 LLM 에이전트를 꽂을까 말까? [커널 관측·RCA 환류 경계]<br/>나노초 eBPF 병목 로그([VERDICT]) → 원인 요약·재현 태스크 초안 생성 시<br/>결정론적 임계치 판정기만 둘까 vs RCA 진단 에이전트(tracer_agent)를 심을까?"}}:::dilemma

        TARGET --> EBPF --> ARCHIVE
        TARGET -.- PROTO_WEB
        EBPF -.- PROTO_WEB
        EBPF -.- LLM_Q3
        ARCHIVE -.- LLM_Q3
    end

    ENV -->|"고정 런타임 · 오픈소스 번들"| DOCTREE
    ENV -->|"고정 런타임 · 분리 서명 키"| PLAN
    PICK -->|"Apache Lucene 선별 코드 첨부"| ORCH
    KILL2 -->|"사람 리뷰 후 PR 병합"| TARGET
    ARCHIVE -->|"실측 병목 · 개선점 환류"| PLAN
```

---

## 1. 28개 저장소 아키텍처 카탈로그

> 가로로 좁은 다열 표 대신, **빠른 CLI 색인(접기)** 과 **전체 폭 상세 카드**로 구성해 모든 문장을 줄바꿈 압박 없이 읽을 수 있게 정리했습니다.

<details>
<summary><strong>빠른 CLI · 저장소 색인표 (28개 저장소 한눈에 보기 — 클릭해 펼치기)</strong></summary>

| # · 저장소 | 영역 | CLI 도구 (`bin/` · 로컬 스크립트) |
| :--- | :--- | :--- |
| **01** [dev-toolchain](https://github.com/coralstay/dev-toolchain) | 기반 플랫폼 | `dev-toolchain`, `dev-toolchain-uninstall` |
| **02** [bin](https://github.com/coralstay/bin) | 기반 플랫폼 | `~/githubs/bin/*` *(57종 통합 허브)* |
| **03** [upkeep](https://github.com/coralstay/upkeep) | 기반 플랫폼 | `scripts/{reinit-preview,reinit,archive-transfer,install-antigravity-rules}.sh`, `scripts/identity/apply-identity.sh` |
| **04** [coralstay](https://github.com/coralstay/coralstay) | 기반 플랫폼 | — *(정적 프로필 엔트리포인트)* |
| **05** [freeride](https://github.com/coralstay/freeride) | 지식 인제스천 | — *(`layout.yaml` · `doctree` CLI 제어)* |
| **06** [doctree](https://github.com/coralstay/doctree) | 지식 인제스천 | `doctree` *(19종 서브커맨드)* |
| **07** [handcrafted-python](https://github.com/coralstay/handcrafted-python) | 지식 인제스천 | `./hc`, `./{run,test,reset,locate,snippets,help}.py` |
| **08** [handcrafted-cpp](https://github.com/coralstay/handcrafted-cpp) | 지식 인제스천 | `./scripts/{run,test,reset,locate,snippets,help}.sh` |
| **09** [handcrafted-java](https://github.com/coralstay/handcrafted-java) | 지식 인제스천 | `./scripts/{run,test,reset,locate,snippets,help}.sh`, `./gradlew` |
| **10** [databases](https://github.com/coralstay/databases) | 지식 인제스천 | `./scripts/{run,test,reset,locate,snippets,help}.sh` |
| **11** [devOps-LifeCycle](https://github.com/coralstay/devOps-LifeCycle) | 지식 인제스천 | `./scripts/{run,test,reset,locate,snippets,help}.sh` |
| **12** [coding-style-refactoring-principles](https://github.com/coralstay/coding-style-refactoring-principles) | 지식 인제스천 | `./scripts/{run,test,reset,locate,snippets,help}.sh` |
| **13** [omnivim](https://github.com/coralstay/omnivim) | 지식 인제스천 | `omnivim`, `omnivim-ai`, `practice`, `check`, `reset` |
| **14** [requirements-engineering](https://github.com/coralstay/requirements-engineering) | 요구공학 · 기준 · Agent OS | `req-lint` *(`check`, `stats`, `--require-trace`, `--strict`)* |
| **15** [engineering-standards](https://github.com/coralstay/engineering-standards) | 요구공학 · 기준 · Agent OS | — *(SWEBOK V4.0a · PMBOK 8th · Testing 3대 표준 원서 원장)* |
| **16** [engineering-baselines](https://github.com/coralstay/engineering-baselines) | 요구공학 · 기준 · Agent OS | `cli-audit` *(`--strict`, `--json`, `--timeout`)* |
| **17** [coralstay-software-factory](https://github.com/coralstay/coralstay-software-factory) | 요구공학 · 기준 · Agent OS | `build-diagrams`, `backlog` *(`@oss` 번들 CLI)* |
| **18** [agent-orchestrator](https://github.com/coralstay/agent-orchestrator) | 요구공학 · 기준 · Agent OS | `agent-orchestrator` |
| **19** [claude-code-agile-hooks](https://github.com/coralstay/claude-code-agile-hooks) | 요구공학 · 기준 · Agent OS | `agile-hooks-install`, `work-order` *(+ `hooks/*.py` 39종)* |
| **20** [coding-agent-git-commit-tool](https://github.com/coralstay/coding-agent-git-commit-tool) | 요구공학 · 기준 · Agent OS | `git-commit-tool` *(+ `githooks/prepare-commit-msg`)* |
| **21** [source-header](https://github.com/coralstay/source-header) | 요구공학 · 기준 · Agent OS | `source-header` |
| **22** [react-next-spring-postgresql-terraform-aws](https://github.com/coralstay/react-next-spring-postgresql-terraform-aws) | 워크로드 · 관측 · 원장 | `./scripts/{dev-stack,vm,k8s,deploy-backend,deploy-frontend,cost,cost-guard,test,e2e}.sh` |
| **23** [media-orchestrator](https://github.com/coralstay/media-orchestrator) | 워크로드 · 관측 · 원장 | — *(초기 스켈레톤 · `docker-compose` 구성 예정)* |
| **24** [ebpf-wire-to-code-tracer](https://github.com/coralstay/ebpf-wire-to-code-tracer) | 워크로드 · 관측 · 원장 | `krayctl`, `tracer_daemon`, `tracer_agent.py` |
| **25** [troubleshooting](https://github.com/coralstay/troubleshooting) | 워크로드 · 관측 · 원장 | `troubleshooting-1/secretive_repro.py`, `framing_demo` *(C 릴레이)* |
| **26** [central-docs-collector](https://github.com/coralstay/central-docs-collector) | 워크로드 · 관측 · 원장 | `central-docs` *(`--git-snapshot`, `--test`, `-f`)* |
| **27** [central-docs](https://github.com/coralstay/central-docs) | 워크로드 · 관측 · 원장 | — *(`central-docs` CLI가 발행·검증)* |
| **28** [github-gardenning](https://github.com/coralstay/github-gardenning) | 워크로드 · 관측 · 원장 | — *(정적 분석 및 `trace_dashboard.html` 뷰어)* |

</details>

---

### [기반 플랫폼] 런타임 고정 · 통합 CLI 허브 · 하드웨어 서명 분리 · 엔트리포인트 (`4개`)

#### 01. [dev-toolchain](https://github.com/coralstay/dev-toolchain) · CLI: `dev-toolchain`, `dev-toolchain-uninstall`
- **설계 배경**: 도구 자동 업데이트에 따른 환경 드리프트를 차단하고 동일한 로컬 런타임 기준선 재현
- **핵심 책임**: 언어 런타임(`asdf`), 오픈소스 48종(`.bundle`), 저장소 심링크·주 담당(`Steward`) 단일 선언 및 드리프트 검증
- **참조 · 트리거**: `.tool-versions`, `workspace/{repos,links,tools}.tsv`
- **산출물**: 고정된 로컬 런타임·버전별 워크트리, 드리프트 감지 시 `exit 1`

#### 02. [bin](https://github.com/coralstay/bin) · CLI: `~/githubs/bin/*` *(57종 통합 CLI 허브)*
- **설계 배경**: 하위 20여 개 저장소별 실행 경로 파편화와 시스템 전역 바이너리 혼입 드리프트를 단일 허브로 통합
- **핵심 책임**: 자체 제작 도구 `18종`과 핀 고정 `@oss` 오픈소스 도구 `39종`을 단일 POSIX 상대 심볼릭 링크(`57종`) 허브로 집약
- **참조 · 트리거**: `dev-toolchain/workspace/{links,tools}.tsv` 매니페스트
- **산출물**: 단일 `PATH` 실행 진입점 허브 및 57종 CLI 카탈로그

#### 03. [upkeep](https://github.com/coralstay/upkeep) · CLI: `scripts/{reinit-preview,reinit,archive-transfer,install-antigravity-rules}.sh`, `scripts/identity/apply-identity.sh`
- **설계 배경**: 사람의 최종 승인권(Touch ID)과 AI 에이전트 서명 신원을 암호학적으로 분리하고 운영 사고 예방
- **핵심 책임**: Secure Enclave 기반 3신원(`human` / `ai-claude-code` / `ai-antigravity`) SSH 서명 분리, 저장소 재초기화·이관 가드 및 운영 마찰 기록
- **참조 · 트리거**: 하드웨어 공개키, 운영 백로그 스펙, 사용자 Touch ID 서명 이벤트
- **산출물**: 분리된 Git 서명 환경, 아카이브 이관·재초기화 스크립트 및 런북

#### 04. [coralstay](https://github.com/coralstay/coralstay) · *(정적 프로필 엔트리포인트)*
- **설계 배경**: 28개 저장소의 출발 질문과 종단간 Agent OS 파이프라인 토폴로지를 단일 진입점에서 안내
- **핵심 책임**: 자체 정적 SVG 배지, 전체 프로그램 동작 흐름도(프로토콜·LLM 배치 분기 포함) 및 28개 저장소 카탈로그 제공
- **참조 · 트리거**: 파이프라인 토폴로지 다이어그램 및 저장소별 명세
- **산출물**: `github.com/coralstay` 프로필 대문 및 로컬 루트(`~/githubs/README.md`) 가이드

---

### [지식 인제스천 · 검증 샌드박스] 텍스트 기반 파일의 코드화 및 다언어 실행 검증 (`9개`)

#### 05. [freeride](https://github.com/coralstay/freeride) · *(`layout.yaml` 매니페스트 · `doctree` CLI로 제어)*
- **설계 배경**: 텍스트로 이루어진 모든 파일(234권 도서·논문·원문 데이터 등)의 개념과 요건을 열람에 그치지 않고 실행 코드·단위 테스트 패키지로 표준화
- **핵심 책임**: 하위 실습 저장소 6종 및 확장 스캐폴딩 트랙 9종(순수 스켈레톤 직접 추적)의 공통 토폴로지(`layout.yaml`), 저작권 원본 3중 격리(`.gitignore`), 표준 카타 디렉터리 규격 정의
- **참조 · 트리거**: `layout.yaml` 컴포넌트 매니페스트 및 카타 레이아웃 규약
- **산출물**: 전 트랙 표준 검증 패키지(`main.*`, `test.*`, `PITFALLS.md`, `.skeleton/`)

#### 06. [doctree](https://github.com/coralstay/doctree) · CLI: `doctree` *(19종 서브커맨드: `update`·`classify`·`sync`·`pull`·`organize`·`audit`·`scaffold`·`parse`·`ocr`·`vlm`·`practice`·`snippet`·`oss` 등)*
- **설계 배경**: 텍스트 기반 파일·PDF에서 서식 왜곡·악성 객체 없이 본문과 코드를 추출하고 트랙 스켈레톤 프로비저닝
- **핵심 책임**: 234권 서재 `SHA-256` 3-Way 동기화·분류, 64B 슬라이딩 윈도 PDF 위협 감사, Apple Vision OCR·2단 VLM 추출, 15개 트랙 스캐폴딩·초기화 제어
- **참조 · 트리거**: Google Drive 메타데이터(`readonly`), 로컬 텍스트 기반 파일·PDF 코퍼스, `category_tree.yaml`
- **산출물**: 정적 도서 분류 트리, 페이지별 구조화 마크다운/섹션 IR, 트랙별 코드 스켈레톤

#### 07. [handcrafted-python](https://github.com/coralstay/handcrafted-python) · CLI: `./hc`, `./{run,test,reset,locate,snippets,help}.py`
- **설계 배경**: 문서 추출 파이프라인의 실패 경계를 통계로 실증하고 CPython 내부·ML/LLM 원리를 코드로 검증
- **핵심 책임**: 13권(`7,344p`) 층화 표본 100쪽 대응표본 통제 실험(순수 파이썬 정확 통계 엔진 `stats.py`) 및 Python·ML 실행 모듈/스니펫 검증
- **참조 · 트리거**: 100쪽 고정 표본, Python/ML 원서 예제 및 오픈소스 소스
- **산출물**: 전사 통제 실험 프레임워크 *(기존 `EAR 0%` 실험 설계 결함 확인 ➔ 재설계·재수행 예정)*, 실행 검증 모듈 및 승인 스니펫

#### 08. [handcrafted-cpp](https://github.com/coralstay/handcrafted-cpp) · CLI: `./scripts/{run,test,reset,locate,snippets,help}.sh`
- **설계 배경**: CMake 전체 재빌드 지연을 제거하고 C/C++17·알고리즘·리눅스 시스템 코드의 가짜 그린 테스트 차단
- **핵심 책임**: `libgtest_main.a` 직접 링크 기반 `0.1초` 고속 테스트 러너 구동 및 C++/알고리즘/시스템 코드 검증 *(신규 추출 파이프라인 재적용 중)*
- **참조 · 트리거**: C++17·알고리즘·TLPI 예제, `main.cpp`/`test.cpp`
- **산출물**: 고속 단위 테스트 바이너리·판정 로그 및 공허한 단언(`EXPECT_TRUE(true)`) 반증 기록

#### 09. [handcrafted-java](https://github.com/coralstay/handcrafted-java) · CLI: `./scripts/{run,test,reset,locate,snippets,help}.sh`, `./gradlew`
- **설계 배경**: AI 정답 대필을 차단한 빈 스켈레톤 위에서 Java 25 언어·JVM 명세(JLS/JVMS) 원전 동작 검증
- **핵심 책임**: JLS 25 1~19장 챕터별 `TODO`·`@Disabled` 빈 스캐폴드 제공 및 JDK 25 `--enable-preview` + JUnit 6 실행 검증 *(스켈레톤 리셋 상태)*
- **참조 · 트리거**: JLS 25 챕터 명세, 스켈레톤 기반 `*Demo.java` 구현체
- **산출물**: JLS 규약별 컴파일·JUnit 검증 리포트 및 JVM 스니펫

#### 10. [databases](https://github.com/coralstay/databases) · CLI: `./scripts/{run,test,reset,locate,snippets,help}.sh`
- **설계 배경**: 이론적 DB 모델과 실제 스토리지 엔진별 옵티마이저 실행계획·MVCC·락 경합 사이의 차이 실측
- **핵심 책임**: 18권 DB 서적 기반 7종 DBMS 컨테이너(`PostgreSQL`, `MySQL`, `Oracle XE` 등) 구동 및 실행계획(`EXPLAIN`) 비교 *(실재 쿼리 전환 중)*
- **참조 · 트리거**: `schema.sql`, `main.sql`·`test.sql` 쿼리 워크로드
- **산출물**: 엔진별 `EXPLAIN` 실행계획·성능 실측치 및 SQL 안티패턴 경계

#### 11. [devOps-LifeCycle](https://github.com/coralstay/devOps-LifeCycle) · CLI: `./scripts/{run,test,reset,locate,snippets,help}.sh`
- **설계 배경**: 클라우드 인프라의 상태 전이 결함과 아무것도 검증하지 않고 통과하는 공허한 형식 명세를 오프라인에서 검출
- **핵심 책임**: 30개 AWS 시나리오의 Terraform `mock_provider` 테스트, OPA 정책 검증, 66개 `TLA+` 불변식(고의 버그 주입 반증 포함) 검증
- **참조 · 트리거**: Terraform 모듈 36종, `spec.tla`/`.cfg`, OPA Rego 정책
- **산출물**: 돌연변이 버그 주입을 포착한 상태 불변식 및 오프라인 IaC 검증 리포트

#### 12. [coding-style-refactoring-principles](https://github.com/coralstay/coding-style-refactoring-principles) · CLI: `./scripts/{run,test,reset,locate,snippets,help}.sh`
- **설계 배경**: 9대 설계·리팩터링·테스트 고전의 원칙 적용 시 모듈 결합도와 회귀 테스트 안정성 변화 검증
- **핵심 책임**: 명령-조회 분리(CQS) 상태 검증 테스트와 다언어(`Python`·`Java`·`C++`·`TS`) 동작 보존 리팩터링 샌드박스 *(원서 예제 기반 재구축 중)*
- **참조 · 트리거**: 코드 스멜·강결합 레거시 예제 및 리팩터링 스펙
- **산출물**: 하류 훅 게이트 및 독립 코드 리뷰 판정용 품질 규칙

#### 13. [omnivim](https://github.com/coralstay/omnivim) · CLI: `omnivim`, `omnivim-ai`, `practice`, `check`, `reset`
- **설계 배경**: 멀티 에디터 간 키맵 불일치 마찰을 제거하고 144개 텍스트 편집 연산을 바이트 단위 결과로 결정론적 채점
- **핵심 책임**: 4개 환경(Neovim·Vim·IdeaVim·VS Code) 키바인딩 단일 원천 동기화 및 헤드리스 Neovim `0.1초` 바이트 `diff` 채점기 운영
- **참조 · 트리거**: 단일 키맵 명세(`vimrc_practical.vim`), 키스트로크 시퀀스
- **산출물**: 멀티 에디터 동기화 설정 및 무-LLM 결정론적 바이트 채점 결과

> **확장 스캐폴딩 트랙 (`freeride`) 및 구 이력 보관 조직**:
> - [`freeride/layout.yaml`](https://github.com/coralstay/freeride/blob/main/layout.yaml)에는 독립 Git 저장소 6종 외에 확장 스캐폴딩 트랙 9종(`handcrafted-ts`, `math`, `it-certifications`, `law`, `business`, `real-estate`, `architecture`, `learning`, `research`)이 정의되어 있으며, 저작권 원본(`contents/`·`content_data/`·`.opensource/`)은 3중 격리한 채 순수 카타 스켈레톤 골격만 [`freeride`](https://github.com/coralstay/freeride) 저장소에서 직접 추적·공유합니다.
> - 재초기화 이전의 초기 실험 커밋·PR·이슈 원형(18개 저장소)은 읽기 전용 보관 조직 **[coralstay-archive](https://github.com/coralstay-archive)** 에 전부 공개(`Public · Archived`)되어 있습니다.

---

### [요구사항 공학 · 엔지니어링 표준 · Agent OS 오케스트레이션 · 정책 게이트] 요구사항·표준 원서·CLI 감사 · 백로그 격리 실행 (`8개`)

#### 14. [requirements-engineering](https://github.com/coralstay/requirements-engineering) · CLI: `req-lint` *(`check` · `stats` · `--require-trace` · `--strict`)*
- **설계 배경**: 상류 자연어 명세의 모호어·환경 가정(`D`) 누락·추적성 단절이 하류 코드 생성 결함을 증폭시키는 것을 사전 차단
- **핵심 책임**: `P0·P1·P2` 요구공학 체계(`ISO/IEC/IEEE 29148` · `Zave & Jackson` · `EARS` · `GORE` · `Promptware RE`), 표준 템플릿 및 무의존성 요구사항·양방향 추적성(`RTM`) 린터
- **참조 · 트리거**: 마크다운 `SRS` 표(`FR-*`·`NFR-*`·`ASM-*`) 및 `RTM` 추적 매트릭스
- **산출물**: `R000~R008` 정적 진단 리포트(`exit 0/1`), `EARS` 구문·우선순위 통계 JSON

#### 15. [engineering-standards](https://github.com/coralstay/engineering-standards) · *(3대 공학 표준 원서 참고 원장 · `raw/` 5종 PDF 격리 — 참고용)*
- **설계 배경**: 소프트웨어 공학(`SWEBOK`), 프로젝트 거버넌스(`PMBOK`), 소프트웨어 테스팅(`ISO 29119` · `ISTQB` · `IEEE 1012` · `OWASP ASVS`)을 실행 도구와 분리된 독립 참고 원장으로 체계화 *(이 문서는 참고용일 뿐이며, 아키텍처는 닐 포드·마틴 파울러의 정의를 따름)*
- **핵심 책임**: 로컬 보유 5종 원서·공식 PDF(`SWEBOK V4.0a` 411p · `PMBOK 8th` 335p · `ISTQB CTFL v4.0.1` 78p · `ISTQB CT-AI v2.0 GA` 93p · `OWASP ASVS v5.0.0` 120p) 직접 대조 기반 18 KA·40 프로세스·`Appendix X3` AI·AI/결정론적 테스트 게이트·헌장/테스트 계획 템플릿 관리
- **참조 · 트리거**: 로컬 `raw/` 5종 원서 PDF(`.gitignore` 영구 격리) 및 국제 표준 공식 원천
- **산출물**: 원서 장·절·표 색인 기반 기준서(`docs/{swebok-v4,pmbok-8th,testing-standards}/`) 및 실무 템플릿(`templates/`)

#### 16. [engineering-baselines](https://github.com/coralstay/engineering-baselines) · CLI: `cli-audit` *(`--strict` · `--json` · `--timeout`)*
- **설계 배경**: 다수 자체 CLI가 늘어날 때 `--help`·`--version`·`NO_COLOR`·종료 코드·비-TTY 계약이 도구마다 표류하는 문제를 자동 감사로 방지
- **핵심 책임**: `CLI 표준 10선`(POSIX·GNU·`clig.dev`·`12-Factor`·`XDG`·`NO_COLOR`·`sysexits`·`RFC 2119`·`SemVer`·Agent-Ergonomic CLI 규격) 정의 및 무의존성 Python 3.9 블랙박스 CLI 계약 감사기(`cli-audit.py`)
- **참조 · 트리거**: 대상 CLI 실행 파일(`PATH` 또는 경로), `CLI-01 ~ CLI-05` 계약 규칙
- **산출물**: 결정론적 CLI 감사 리포트(사람용 표 · `--json`, `exit 0/1/2`) 및 CLI 릴리스 체크리스트

#### 17. [coralstay-software-factory](https://github.com/coralstay/coralstay-software-factory) · CLI: `build-diagrams`, `backlog` *(`@oss` 번들 CLI)*
- **설계 배경**: 단일 세션이 구현과 검증을 겸할 때 발생하는 자기합리화와 문맥 오염을 프로세스 격리로 차단
- **핵심 책임**: `Backlog.md` 태스크 분해 + ‘독립 프로세스 스폰 및 `kill -9` 회수’ 아키텍처(Sigkill Foundry) 5부작 SDD 설계서, 설계 전파 계약(`Refs:`), 아키텍처 반증·미결 질문 20종 정의
- **참조 · 트리거**: 시스템 요구사항, 아키텍처 결정(ADR), Graphviz/Mermaid 원본
- **산출물**: 상위 SDD 설계 계약서(`26문서`) 및 테마 적응형 SVG 아키텍처 도식(`21종`)

#### 18. [agent-orchestrator](https://github.com/coralstay/agent-orchestrator) · CLI: `agent-orchestrator`
- **설계 배경**: `Backlog.md` 태스크 스펙과 상류에서 선별한 참고 코드(Apache Lucene 역색인 연동 예정)를 문맥이 비워진 격리 워크트리 프로세스에 주입해 실행하고 독립 판정 수행
- **핵심 책임**: 미병합 브랜치 락 검사, 임베디드 Apache Lucene 기반 참고 코드 역색인 선별(`DRAFT-9`), 태스크별 `git worktree` 격리 스폰(`$1` 상한·`push` 차단), `SIGTERM -> SIGKILL` 회수, 백로그 상태 기반 독립 `Verdict` 판정
- **참조 · 트리거**: `Backlog.md` 태스크 카드(`task-ID.md`), 상류 검증 코드 색인, `AllocationPolicy`
- **산출물**: 격리 태스크 브랜치 커밋, `Verdict` 판정 로그, 실패 시 디버깅용 보존 워크트리

#### 19. [claude-code-agile-hooks](https://github.com/coralstay/claude-code-agile-hooks) · CLI: `agile-hooks-install`, `work-order` *(+ 런타임 훅 `hooks/*.py` 39종)*
- **설계 배경**: 프롬프트 지시만으로는 우회·생략되는 애자일 절차와 테스트 규율을 밀리초 단위 런타임 훅으로 물리 강제
- **핵심 책임**: 훅 간 `import 0건` 독립 스크립트 39종으로 계획 승인(Touch ID 서명 키 검증), 선행 테스트(TDD), 설정 변조 차단, `Backlog.md` 위상 정렬 순서 강제
- **참조 · 트리거**: 에이전트 라이프사이클 훅 이벤트 JSON(`PreToolUse` 등), `backlog/` 상태
- **산출물**: 실행 허용(`exit 0`) 또는 사유 피드백 차단(`exit 2`), 파이프라인 감사 트레이스

#### 20. [coding-agent-git-commit-tool](https://github.com/coralstay/coding-agent-git-commit-tool) · CLI: `git-commit-tool` *(+ `githooks/prepare-commit-msg`)*
- **설계 배경**: 태스크 카드(`Task-Id`)와 실제 코드 커밋·생성 모델 간의 프로비넌스(출처) 사슬을 우회 없이 기록
- **핵심 책임**: `--no-verify` 우회 불가 `prepare-commit-msg` 단일 훅에서 커밋 포맷 검증 및 태스크·에이전트 귀속 트레일러 자동 주입
- **참조 · 트리거**: `git commit -m/-F` 페이로드, `task/<ID>` 브랜치 컨텍스트, 에이전트 환경변수
- **산출물**: `Task-Id`·`AI-Agent`·`Hooks-Commit`·`Signed-off-by` 트레일러가 기록된 Git 커밋

#### 21. [source-header](https://github.com/coralstay/source-header) · CLI: `source-header`
- **설계 배경**: 프롬프트 기반 제어 환경에서 모든 소스 파일이 설계 이유·검증 근거·적용 한계를 파일 자체에 명시하도록 강제
- **핵심 책임**: 외부 의존성 없는 23종 확장자 SPDX 라이선스 검증, `[왜·동작·확인·한계]` 4단 머리말 검사, 하단 번호 주석 매칭 린트
- **참조 · 트리거**: 23종 확장자 소스·문서 파일 및 `.source-header.json` 정책
- **산출물**: 헤더·설계 메타데이터 린트 리포트(`exit 0/1`) 및 표준 헤더 보일러플레이트

---

### [타겟 워크로드 · 커널 관측 · 감사 원장] 풀스택/폴리글랏 런타임 · eBPF 실측 · 아카이브 역추적 (`7개`)

#### 22. [react-next-spring-postgresql-terraform-aws](https://github.com/coralstay/react-next-spring-postgresql-terraform-aws) · CLI: `./scripts/{dev-stack,vm,k8s,deploy-backend,deploy-frontend,cost,cost-guard,test,e2e}.sh`
- **설계 배경**: 상위 정책 게이트와 오케스트레이션 파이프라인을 실제 풀스택 웹·DB·클라우드 인프라 워크로드에서 종단간 검증
- **핵심 책임**: Next.js 16 · Spring Boot 4(Java 25) · PostgreSQL 18(`SQLState` 분리·비풀링 마이그레이션) · Rocky VM `k3s` · 월 `$30` Spot 비용 하드 게이트 통합 타겟
- **참조 · 트리거**: HTTP/OAuth 트래픽, DB 트랜잭션, Terraform IaC·VM 매니페스트
- **산출물**: 경계면 검증된 풀스택 애플리케이션 아티팩트 및 운영 마찰·비용 게이트 실측 데이터

#### 23. [media-orchestrator](https://github.com/coralstay/media-orchestrator) · *(초기 스켈레톤 · `docker-compose` 구성 예정)*
- **설계 배경**: 다언어(Python 게이트웨이 ↔ Go 워커) 서비스 간 비정형 JSON 결합 대신 강타입 Protobuf/gRPC 경계 실험
- **핵심 책임**: `proto/media.proto` 단일 인터페이스 계약 기반 `gateway-fastapi` ↔ `worker-gin` 폴리글랏 작업 오케스트레이션 토폴로지 *(초기 스켈레톤 단계)*
- **참조 · 트리거**: `proto/media.proto` RPC 스키마 및 미디어 작업 요청
- **산출물**: Protobuf v3 서비스 계약 및 게이트웨이·워커 분리 디렉터리 골격

#### 24. [ebpf-wire-to-code-tracer](https://github.com/coralstay/ebpf-wire-to-code-tracer) · CLI: `krayctl`, `tracer_daemon`, `tracer_agent.py`
- **설계 배경**: 애플리케이션 런타임 시계가 놓치는 커널 내부 유령 지연을 나노초 단위로 계측하고 유저스페이스 시뮬레이터 착시 반증
- **핵심 책임**: C/Python 기반 `L2 XDP ~ L7 Uprobe` 커널 eBPF 트레이서 구동 및 Rocky Linux 실커널 대조 검증 *(무음 폴백·오프셋 불일치 적발 실험장)*
- **참조 · 트리거**: 리눅스 커널 BTF·트레이스포인트 이벤트(`progs/*.bpf.c`), 실커널 네트워크 패킷
- **산출물**: 단일 `req_id` 계층별 나노초 텔레메트리, 병목 판정(`[VERDICT]`) 및 시뮬레이터 괴리 감사 리포트

#### 25. [troubleshooting](https://github.com/coralstay/troubleshooting) · CLI: `troubleshooting-1/secretive_repro.py`, `framing_demo` *(C 릴레이)*
- **설계 배경**: 실전 런타임 장애 발생 시 추측을 배제하고 업스트림 원전 코드 대조와 결정론적 최소 재현 코드로 붕괴 조건 규명
- **핵심 책임**: 장애별 RCA(근본 원인 분석서)와 100% 재현·복구 바이너리 보관 (사례 #1: OpenSSH·Secretive 원전 대조로 `SOCK_STREAM` 4B `short read` 붕괴 조건 `0/5 -> 5/5` 재현 및 C 프레임 재조립 실증)
- **참조 · 트리거**: 장애 증상 로그, 업스트림 C/Swift 소스, 분할 바이트 스트림
- **산출물**: 결정론적 장애 재현 스크립트, C 프레임 재조립 릴레이(`framing_demo.c`), RCA 리포트

#### 26. [central-docs-collector](https://github.com/coralstay/central-docs-collector) · CLI: `central-docs` *(`--git-snapshot` · `--git-push` · `--test` · `-f`)*
- **설계 배경**: 로컬 세션 만료(30일)로 휘발되는 프롬프트와 백로그 의사결정·커밋 이력을 민감정보 노출 없이 영구 수집
- **핵심 책임**: 4대 AI 클라이언트 세션 로그 Append-only 병합, 다계층 PII·시크릿·저작권 정화 파이프라인, 권한·맥락 5계층(시스템 정책~실행 결과) 분류 및 수동 온디맨드 스냅샷 발행 *(알림 기본 OFF)*
- **참조 · 트리거**: 전 저장소 문서·`Backlog.md` 아티팩트·Git 로그 및 로컬 에이전트 트랜스크립트
- **산출물**: 정화 완료된 공개 중앙 아카이브([`central-docs`](https://github.com/coralstay/central-docs)) 스냅샷 및 수집 커버리지 감사표

#### 27. [central-docs](https://github.com/coralstay/central-docs) · *(`central-docs` CLI가 발행·검증)*
- **설계 배경**: 참조 문헌·자연어 프롬프트·아키텍처 결정이 시스템 변화로 이어진 전 과정을 외부 검증 가능한 공개 원장으로 제공
- **핵심 책임**: 설계·태스크·규칙 자산(5단계 맥락 계층), 정화 프롬프트 원장, `234`건(`111,056p`) 보유 도서·논문 전수 판권지 Vision OCR(`206권`)·`ISBN-13`(`211권` 체크섬 100%)·`DOI`/`arXiv`(`13편`) 및 구매·소장 추정 구간(전자책 열람증빙 `42건` 포함) 원장 호스팅
- **참조 · 트리거**: `central-docs-collector` 정화 파이프라인 출력 및 전수 재검증 서지 메타데이터
- **산출물**: 저장소별 `by-repo/`, 계층별 `prompt-hierarchy/`, [`ALL_PROMPTS_TIMELINE.md`](https://github.com/coralstay/central-docs/blob/main/prompt__EXTRACTED__ALL_PROMPTS_TIMELINE.md), [`verified-library-catalog.md`](https://github.com/coralstay/central-docs/blob/main/references/verified-library-catalog.md)

#### 28. [github-gardenning](https://github.com/coralstay/github-gardenning) · *(정적 아키텍처 분석 및 `trace_dashboard.html` 뷰어)*
- **설계 배경**: 자연어 프롬프트 코퍼스와 실제 코드 커밋·게이트 구현체 간의 인과 매핑 및 아키텍처 역추적 분석
- **핵심 책임**: 전체 워크스페이스 토폴로지 맵(`maps/00~06`), 프롬프트 의도별 코드 결정·붕괴 방어 매핑(`prompt-methods/01~09`), 프로필 엔트리포인트 설계 원본 및 한계 원장 관리
- **참조 · 트리거**: 전 저장소 소스 트리·커밋 히스토리·프롬프트 코퍼스 및 서지 원장
- **산출물**: 9편의 프롬프트-코드 프로비넌스 분석 보고서 및 워크스페이스 종합 아키텍처 맵

---

## 2. 앞으로 할 일 (3대 공학 표준 심화) 및 아키텍처 분기점 · 한계 원장

### 📚 앞으로 할 일 — 3대 엔지니어링 표준 원서 심화 ([`engineering-standards`](https://github.com/coralstay/engineering-standards))

> [!IMPORTANT]
> **아래 표준 문서는 참고용(Reference)일 뿐이며, 지원자(작성자)는 닐 포드(Neal Ford)와 마틴 파울러(Martin Fowler)의 아키텍처 정의를 따릅니다.** *(바꾸기 어려운 중요한 결정들 · 모든 아키텍처 결정은 트레이드오프 · How보다 Why · 피트니스 함수 기반 진화적 아키텍처 — [Martin Fowler](https://martinfowler.com/architecture/) · [Fundamentals of Software Architecture](https://fundamentalsofsoftwarearchitecture.com/) · [Evolutionary Architecture](https://evolutionaryarchitecture.com/))*

워크스페이스 전역의 공학·거버넌스·검증 참고 원천을 실제 보유 원서·공식 실러버스 PDF 5종(`.gitignore` 격리)에 직접 근거해 단계적으로 심화합니다.

- [ ] **1. `SWEBOK® Guide V4.0a` 원서 챕터별 심화 기준서 작성** (`raw/swebok-v4.pdf`, 411쪽) — 18개 KA 중 핵심 장(Requirements · Architecture · Construction · Testing · Operations · SCM · Quality · Security · `Ch 16 §9.6 AI & SE`) 및 Appendix B 국제 표준 매핑 정교화
- [ ] **2. `PMBOK® Guide 8th Edition` 원서 도메인별 심화 기준서 작성** (`raw/PMBOK-8th.pdf`, 335쪽) — 6대 원칙 · 5대 Focus Areas · 7개 성과 도메인 × 40개 프로세스 · 4단계 테일러링 · `Appendix X3(AI)` 전수 정독 및 `Backlog.md`/ADR/Agent OS 거버넌스 고도화
- [ ] **3. `Software Testing` 국제 표준 심화 기준서 및 검증 규칙 확립** (`ISO/IEC/IEEE 29119` + `TR 29119-11` AI · `ISTQB CTFL v4.0.1` · `ISTQB CT-AI v2.0 GA` · `IEEE Std 1012-2024` · `OWASP ASVS v5.0.0`) — 결정론적 게이트와 AI/LLM 테스트 오라클·메타모픽·레드티밍·보안 검증 기준 체계화

---

상단 흐름도에 표시한 참고 코드 선별 구조와 `❓` 미결 설계 질문들은 임의로 기술 스택을 고정하지 않고 **`Why(문제) · How(후보별 원리) · Verify(실측 기준) · Limit(대가·한계)`** 기준으로 비교 실험하며 결정합니다.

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
- **적용 경계 및 한계 (`Limit`)**: 로컬 단일 머신 작업장에 불필요한 브로커 데몬 상주를 피하고, 감사 추적이 필요한 경계는 파일 원장을 유지합니다.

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

> 각 저장소에서 아직 해결하지 못한 한계, 구상 중인 아이디어, 후속 작업은 Git 마크다운 원장([`PROJECT_LIMITS_AND_IDEAS.md`](https://github.com/coralstay/github-gardenning/blob/main/PROJECT_LIMITS_AND_IDEAS.md))에 통합 갈무리한 뒤, 실제 착수 시점에 대상 저장소의 `backlog/drafts/`로 승격합니다 *(GitHub Issues는 외부 문의·제보 창구로만 사용합니다)*.

---

## 3. 로컬 워크스페이스 디렉터리 구조 (`~/githubs`)

로컬 루트(`~/githubs`)는 단일 `PATH` 진입점 저장소([`bin/`](https://github.com/coralstay/bin) 57종 CLI: 자체 도구 18종 + `Backlog.md` 등 오픈소스 39종)와 포크 없는 오프라인 오픈소스 번들 보관소(`opensource/` 48종, `Backlog.md`·`ruff`·`googletest`·`shellspec` 등 포함)로 묶여 재현됩니다.

```text
~/githubs/
├── .github-profile/             # [04] GitHub 프로필 대문 (루트 README.md 심링크 원본 + 자체 SVG 배지)
├── bin/                         # [02] 통합 실행 CLI 심링크 저장소 57종 (자체 도구 18종 + @oss 오픈소스 39종)
├── coralstay-software-factory/  # [17~20] Agent OS 상위 SDD 설계 + components/ 3개 태스크 실행·훅·커밋 추적 저장소
├── dev-tools/                   # [01, 13~16, 21, 24, 26] 툴체인 · 요구공학 · 3대 공학 표준 · CLI 감사 · eBPF · 에디터 · 헤더 · 수집기
├── freeride/                    # [05~12] 텍스트 기반 파일의 실행 코드화 루트 + doctree + 실습 저장소 6종 + 스캐폴딩 9종
├── media-orchestrator/          # [23] Python FastAPI 게이트웨이 <-> Protobuf/gRPC <-> Go 워커 폴리글랏 스켈레톤
├── opensource/                  # 48종 외부 오픈소스 Git Bundle (.bundle + 태그별 워크트리, Fork 0개)
├── toy-project/                 # [22] 풀스택 · 리눅스 VM · 클라우드 경계 검증 타겟
├── troubleshooting/             # [25] 실전 장애 붕괴 조건 규명 · 100% 재현 코드 아카이브
└── upkeep/                      # [03] 하드웨어 서명 신원 분리 · 저장소 운영 가드
```
