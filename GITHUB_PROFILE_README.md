<div align="center">

# coralstay

**문서·지식의 코드화 · 태스크-코드 추적 (`Backlog.md`) · 붕괴 지점 실측 · CLI·프롬프트 기반 AI 개발 실험**

`CLI & Prompt Control` · `Agent Harness` · `Evolutionary Architecture` · `Deterministic Verification`

[![저장소](./badges/repos.svg)](https://github.com/coralstay?tab=repositories)
[![런타임 환경](./badges/runtime.svg)](https://github.com/coralstay/dev-toolchain)
[![작업 방식](./badges/languages.svg)](https://github.com/coralstay/coralstay-software-factory)
[![추적 기록](./badges/archive.svg)](https://github.com/coralstay/central-docs)

</div>

---

> **To-do:** 우선순위 기준([`P0 · P1 · P2` 판정 기준표](https://github.com/coralstay/requirements-engineering/blob/main/docs/01-p1-lifecycle-gore-prioritization-and-traceability.md#3-우선순위-결정-p0--p1--p2-triage--정량-산정--wiegers--beatty-2013)) · 통합 할 일·분기점·한계 Record([`PROJECT_LIMITS_AND_IDEAS.md`](https://github.com/coralstay/github-gardenning/blob/main/PROJECT_LIMITS_AND_IDEAS.md) — `3×3` 매트릭스 · `git log`/훅/`eBPF` 지표·계산식 · 횡단·종단 관심사) *(저장소별 `backlog/drafts/` 11종 · Record 앵커 19종 링크는 아래 카탈로그 참조)*
>
> **문서 정리 (우선):** `central-docs`와 각 저장소에 형식이 제각각 쌓인 마크다운 문서의 종류와 포맷 기준을 먼저 정하고 정리 중입니다.
>
> **지표 설계 (진행 중):** 1인 + 멀티 AI 에이전트 환경에서 거짓 없는 신호를 줄 공학 지표 체계(`3×3 + C` 미정 상수 `C` 탐색 · 코리코프 `V_test` · DORA · 훅/`eBPF`)를 단일 총점으로 뭉개지 않고 다축으로 설계·실험 중입니다 ([`METRICS_DESIGN.md`](https://github.com/coralstay/github-gardenning/blob/main/METRICS_DESIGN.md)).

이 공간의 30개 저장소는 대학 시절 만들던 **발화 의도 추론 시스템(당시 앞단 STT는 완성하지 못함)** 에서 품었던 질문—*“사람의 자연어 발화 속 의도를 어떻게 놓치지 않고 시스템 동작으로 옮길 것인가”*—의 연장선에 있습니다.

전체 **큰 그림과 뼈대(스캐폴드 · 워킹 스켈레톤)를 먼저 세우고**, 저장소를 하나씩 훑으며 만들고·검증하고·다시 고치는 **반복적·점진적 애자일 방식**으로 완성도를 높여 가는 중입니다. 문제가 드러날 때마다 자동 검증 장치를 붙여 큰 그림 자체도 함께 다듬는 **진화적 아키텍처**를 적용해 가고 있습니다.

프로젝트 전체의 관리 지표는 **[`github-gardenning`](https://github.com/coralstay/github-gardenning)** 저장소에서 실측·관리합니다 — **[`3×3` 운영 매트릭스(파급 범위 × 실질 변경 빈도), 코드 질 지표(`Q_fix` · 절차 비중), 에이전트 훅 마찰, 런타임 `eBPF` 장애 빈도](https://github.com/coralstay/github-gardenning/blob/main/PROJECT_LIMITS_AND_IDEAS.md#0-33-운영-매트릭스--학술-근거--계산식--3대-관측-실측)** 를 계산식과 함께 추적합니다.

상단에 **CLI · 프롬프트 제어**를 내건 이유:

- **가장 단순한 도구부터 실험**: Claude Code · Antigravity 같은 AI 도구를 프로그래밍에 어떻게 쓰는 게 맞는지 아직 답을 몰라, 가장 다루기 쉬운 프롬프트와 CLI부터 하나씩 뜯어보며 실험하는 중입니다.
- **통제 장치 vs 프롬프트 단독 제어 비교**: 코드는 쏟아지듯 나오지만, 훅·린트 같은 통제 장치를 겹겹이 거는 게 나은지, 프롬프트만으로 가볍게 제어하는 게 나은지 아직 결론을 내리지 못했습니다. 직접 부딪혀 보며 그 경계를 가늠하는 중입니다.
- **이 도구들로 직접 구축**: 바로 이 도구들(Claude Code · Antigravity · CLI · 프롬프트)을 직접 써 가며 이 30개 저장소를 만들었습니다.

---

## 공유 프롬프트 · 의사결정 · 서지 공개 아카이브

개발 과정에서 주고받은 **자연어 프롬프트 원문(PII·시크릿 정화 완료)**, **프롬프트·맥락 5계층·의사결정 계보**, **프롬프트 ➔ 코드 인과 분석**, **234권 서재 재검증 Record**는 모두 공개 저장소로 투명하게 공유합니다 *(수집은 주기적 백그라운드 알림 없이 필요 시 `central-docs` 수동 스냅샷으로 갱신합니다)*.

| 공개 자산 | 바로가기 | 포함된 내용 |
| :--- | :--- | :--- |
| **Claude · Antigravity 프롬프트 쇼케이스** | [`prompts/README.md`](https://github.com/coralstay/central-docs/tree/main/prompts) · [`claude-and-antigravity.jsonl`](https://github.com/coralstay/central-docs/blob/main/prompts/data/claude-and-antigravity.jsonl) | Claude Code + Antigravity 전체 사용자 프롬프트(`5,000+건`, 최신 건수는 `prompts/README.md` 참조) — GitHub 웹 즉시 열람용 400 KB 이하 월별 분할 마크다운 + 정화 Raw JSONL ([`claude.jsonl`](https://github.com/coralstay/central-docs/blob/main/prompts/data/claude.jsonl) · [`antigravity.jsonl`](https://github.com/coralstay/central-docs/blob/main/prompts/data/antigravity.jsonl)) |
| **전체 4도구 통합 시계열 Record** | [`ALL_PROMPTS_TIMELINE.md`](https://github.com/coralstay/central-docs/blob/main/prompt__EXTRACTED__ALL_PROMPTS_TIMELINE.md) · [`DATASET.jsonl`](https://github.com/coralstay/central-docs/blob/main/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl) | Claude · Antigravity · Codex · Cursor 4대 도구 통합 시계열 프롬프트 원문(`5,000+건`) |
| **5계층 맥락 · 저장소별 프롬프트** | [`PROMPT_HIERARCHY.md`](https://github.com/coralstay/central-docs/blob/main/PROMPT_HIERARCHY.md) · [`by-repo/`](https://github.com/coralstay/central-docs/tree/main/by-repo) | 시스템 정책(`L0`)~실행 궤적(`L4`) 계층 분류 및 저장소별 프롬프트·ADR·커밋 로그 |
| **프롬프트 ➔ 코드 인과 분석** | [`github-gardenning/prompt-methods/`](https://github.com/coralstay/github-gardenning/tree/main/prompt-methods) | 프롬프트 의도가 실제 코드 결정·테스트·게이트 구현으로 이어진 9편의 분석 보고서 |
| **234권 서재 판권지 재검증 Record** | [`verified-library-catalog.md`](https://github.com/coralstay/central-docs/blob/main/references/verified-library-catalog.md) | 보유 도서·논문 234건(`111,056p`) 전수 판권지 Vision OCR(`206권`)·`ISBN-13`·소장 추정 구간 |
| **doctree 2트랙 지식 · 참조 허브** | [`OFFICIAL_DOCS_AND_SOURCES.md`](https://github.com/coralstay/freeride/blob/main/references/OFFICIAL_DOCS_AND_SOURCES.md) · [`index.json`](https://github.com/coralstay/freeride/blob/main/references/index.json) · [`registry.yaml`](https://github.com/coralstay/freeride/blob/main/references/registry.yaml) | `doctree` 라이브 SSOT 포인터(`81개 정준 category_id` · Drive 스냅샷 + 로컬 코퍼스 전수 동적 연동) × **트랙 1 로컬 도서 부록(`7종`, `.book-sources/` 불변)** · **트랙 2 외부 OSS·공식문서(`63종`, `.opensource/` 릴리즈 추적)** · 국제/국가 표준(`54종`) 및 `doctree oss find\|check\|sync` 허브 |

---

## 전체 프로그램 동작 흐름 (저장소별 역할 · 프로토콜 및 LLM 배치 고민 지점)

> 점선 박스(`❓`)는 현재 설계 중인 **CLI ↔ CLI / CLI·데몬 ↔ 웹페이지 간 통신 프로토콜 선택 문제**와, 무-LLM 결정론적 도구 사이에 **“여기에 LLM 에이전트를 꽂을까 말까?”** 를 저울질하는 아키텍처 분기점입니다.

```mermaid
flowchart TD
    classDef dilemma fill:#fffbeb,stroke:#d97706,stroke-width:2px,stroke-dasharray: 5 5,color:#78350f;
    classDef proto fill:#eff6ff,stroke:#2563eb,stroke-width:2px,stroke-dasharray: 5 5,color:#1e3a8a;

    subgraph BASE["1. 기반 환경 · 통합 CLI 허브 · 서명 분리"]
        ENV["dev-toolchain · bin · upkeep<br/>런타임·오프라인 오픈소스 46종·횡단 통합 CLI 51종 고정<br/>사람(Touch ID) / AI 서명 키 물리 분리"]
    end

    subgraph STEP1["2. 지식 코드화(인제스천) · 검증 코드 축적 · 검색 선별 (freeride · doctree · Apache Lucene)"]
        DOCTREE["doctree (CLI: doctree)<br/>텍스트로 이루어진 모든 파일을 구조화하고<br/>코드 실습·검증 스켈레톤 생성"]

        subgraph TRACKS["freeride 하위 실행 트랙 (독립 실습 저장소 8종 + 확장 스캐폴딩 9종)"]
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

    subgraph STEP2["3. 요구사항 정형화 · 공학 표준 · 태스크 승인 · 프로세스 킬 초기화 · 격리 구현 (Agent OS)"]
        PLAN["requirements-engineering + engineering-standards + Backlog.md + agile-hooks<br/>(CLI: req-lint · backlog · work-order)<br/>SWEBOK·PMBOK·Testing 표준 및 EARS·양방향 추적성(RTM) 검증 후 사람 승인"]
        KILL1["작성 프로세스 강제 종료 (Sigkill Foundry)<br/>카드 확정 즉시 작성 CLI 세션 kill → 이전 대화 문맥 소거"]
        SIGN["upkeep + agile-hooks (2차 Touch ID 착수 승인)<br/>사람의 하드웨어 키 계획 승인 서명 커밋 후 착수 허용"]
        ORCH["agent-orchestrator (CLI: agent-orchestrator)<br/>격리 git worktree 새 프로세스 스폰 시<br/>태스크 카드 + Apache Lucene 선별 코드 주입"]
        GATE["agile-hooks · source-header · cli-audit · git-commit-tool<br/>테스트·머리말 4절·CLI 계약 통과 시 출처 트레일러 기록 및 독립 판정"]
        KILL2["agent-orchestrator 프로세스 회수 · 3차 사람 최종 병합<br/>종료 즉시 에이전트 프로세스 kill 폐기 (push 차단 ➔ 사람 PR 병합)"]

        LLM_Q2{{"🤖❓ 여기에 LLM 에이전트를 꽂을까 말까? [태스크 분해·심판 경계]<br/>태스크 초안 분해 · 코드 정합성 검토 · 의미론적 리뷰에<br/>무-LLM 정적 게이트로 끝낼까 vs 격리 LLM 심판 에이전트를 심을까?"}}:::dilemma

        PROTO_CLI{{"🔌❓ CLI ↔ CLI 파이프라인 프로토콜 무엇을 고를까?<br/>횡단 자체 CLI 12종(req-lint ↔ cli-audit ↔ work-order ↔ agent-orchestrator ↔ source-header ↔ central-docs) + 도메인 CLI(doctree):<br/>파일 Record(Markdown·TSV·Git) vs stdio JSONL vs Unix Socket / JSON-RPC(MCP) · gRPC?"}}:::proto

        PLAN --> KILL1 --> SIGN --> ORCH --> GATE --> KILL2
        PLAN -.- LLM_Q2
        GATE -.- LLM_Q2
        ORCH -.- PROTO_CLI
    end

    subgraph STEP3["4. 실환경 커널 측정 · 웹 관측 · 감사 역추적"]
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

## 1. 30개 저장소 아키텍처 카탈로그

> **위계 · 종속 트리(한눈에 보기)**, **접이식 CLI · 종속 색인표**, **계층별 접이식 상세 카드(`1계층 ~ 4계층`)** 3단계로 구성해 소속 위계(`상위 ➔ 하위`)와 의존 방향(`← / ➔`)을 부담 없이 따라갈 수 있게 정리했습니다.

### 30개 저장소 위계 · 종속 트리

> 기호 구분: `├── / └──` 직접 소속(상위 루트 → 하위 저장소) · `└─▶` 1:1 발행(수집기 → 공개 Record) · `← / ➔` 의존(입력·참조) · 제어 · 검증 · 환류

```text
[1계층 — 기반 플랫폼 · 역할: 전 저장소 공통 토대]
  01 dev-toolchain — 런타임·저장소 배치·링크 SSOT (➔ 02 · 로컬 전 저장소 28종 드리프트 검증)
  02 bin — 51종 횡단 공통 CLI 허브 (← 01 매니페스트 · 횡단 CLI 12종 + @oss 39종 집약)
  03 upkeep (비공개) — 3신원 하드웨어 서명·운영 가드 (➔ 전 저장소 서명 · 21 승인 키 제공)
  04 coralstay — GitHub 프로필 대문 (← 01~30 카탈로그 · 30 분석 반영)

[2계층 — 지식 코드화 · 실행 검증 · 역할: 책·문서 원문 ➔ 검증 코드·실험]
  05 freeride — 상위 루트 · layout.yaml 규약 (← 01 심링크)
  ├── 06 doctree — 하위 컨트롤러 CLI (➔ 07~14 + 확장 9트랙 스캐폴딩·추출 제어)
  ├── 07 handcrafted-python — 하위 실습 트랙 (← 05·06)
  ├── 08 handcrafted-cpp — 하위 실습 트랙 (← 05·06)
  ├── 09 handcrafted-java — 하위 실습 트랙 (← 05·06)
  ├── 10 databases — 하위 트랙 · 개념·논리·물리 3계층 기반 다양한 DB 해석·실험 (← 05·06)
  ├── 11 cloud-devops — 하위 트랙 · 클라우드·컨테이너·DevOps·관찰성 (← 05·06)
  ├── 12 software-architecture — 하위 트랙 · 아키텍처·분산 시스템·API 설계 (← 05·06)
  ├── 13 networking — 하위 트랙 · 네트워크·HTTP·데이터통신·프로토콜 (← 05·06 ➔ 26 참고)
  └── 14 coding-style-refactoring-principles — 하위 실습 트랙 (← 05·06 ➔ 21·리뷰 규칙 환류)
  15 omnivim — 독립 에디터·채점 도구 (➔ 07~14 및 전 저장소 편집)

[3계층 — 공학 기준 · 요구공학 · Agent OS · 역할: 설계 · 격리 실행 · 게이트]
  16 engineering-standards — 3대 공학 표준 참고 Record (➔ 17·19·테스트 게이트 참고)
  17 requirements-engineering — 상류 SRS·RTM 린터 · P0/P1/P2 기준 (← 16 참고 ➔ 19~21 입력 검증)
  18 engineering-baselines — CLI 계약 감사기 (➔ 02 등록 횡단 CLI 12종 감사)
  19 coralstay-software-factory — Agent OS 상위 SDD 설계 (← 16·17 · components/ 3종 명세)
  ├── 20 agent-orchestrator — 하위 컴포넌트 · 실행 (← 19 · 05~14 코드 선별 예정 · 21·22 연동)
  ├── 21 claude-code-agile-hooks — 하위 컴포넌트 · 규율 (← 19 · 03 서명 검증 · 절차 강제)
  └── 22 coding-agent-git-commit-tool — 하위 컴포넌트 · 커밋 (← 19 · 태스크·에이전트 출처 트레일러)
  23 source-header — 독립 정책 린터 (➔ 전 저장소 소스·테스트 4절 헤더 검사)

[4계층 — 타겟 워크로드 · 커널 관측 · 장애 · 공개 Record · 역할: 실행 ➔ 실측 ➔ 환류]
  24 react-next-spring-postgresql-terraform-aws — 풀스택 검증 타겟 (← 3계층 적용 대상)
  25 media-orchestrator — 폴리글랏 gRPC 타겟 (← 3계층 적용 대상)
  26 ebpf-wire-to-code-tracer — 커널 나노초 계측 (← 24·25 연동 예정 ➔ 3계층 태스크 환류)
  27 troubleshooting — 장애 재현 · RCA (← 03 등 실전 장애 ➔ 1·3계층 설계 환류)
  28 central-docs-collector — 수집·정화 CLI (← 01~27 문서·프롬프트·Git ➔ 29 발행)
  └─▶ 29 central-docs — 공개 발행 Record (← 28 발행)
  30 github-gardenning — 인과 분석 · 토폴로지 맵 · 한계 Record (← 29·전 저장소 참조 ➔ 04·백로그 환류)
```

<details>
<summary><strong>빠른 CLI · 위계 · 종속 색인표 (30개 저장소 한눈에 보기 — 클릭해 펼치기)</strong></summary>

| # · 저장소 | 계층 | 상위 · 종속 | CLI 도구 (`bin/` · 로컬 스크립트) |
| :--- | :--- | :--- | :--- |
| **01** [dev-toolchain](https://github.com/coralstay/dev-toolchain) | `1계층` 기반 | 독립 SSOT ➔ `02`·로컬 28종 검증 | `dev-toolchain`, `dev-toolchain-uninstall` |
| **02** [bin](https://github.com/coralstay/bin) | `1계층` 기반 | ← `01` 매니페스트 · 횡단 CLI 12종 + `@oss` 39종 | `~/githubs/bin/*` *(51종 횡단 허브)* |
| **03** [upkeep](https://github.com/coralstay/upkeep) *(비공개)* | `1계층` 기반 | 독립 거버넌스 ➔ 전 저장소 서명 · `21` 키 검증 | `scripts/{reinit-preview,reinit,archive-transfer,install-antigravity-rules}.sh`, `scripts/identity/apply-identity.sh` |
| **04** [coralstay](https://github.com/coralstay/coralstay) | `1계층` 기반 | ← `01~30` 명세 · `30` 분석 반영 | — *(정적 프로필 엔트리포인트)* |
| **05** [freeride](https://github.com/coralstay/freeride) | `2계층` 지식 | **상위 루트** (`← 01`) ➔ `06~14` + 9트랙 규약 | — *(`layout.yaml` · `doctree` CLI 제어)* |
| ↳ **06** [doctree](https://github.com/coralstay/doctree) | `2계층` 지식 | `05` 하위 컨트롤러 ➔ `07~14` + 9트랙 제어 | `doctree` *(19종 서브커맨드)* |
| ↳ **07** [handcrafted-python](https://github.com/coralstay/handcrafted-python) | `2계층` 지식 | `05` 하위 트랙 (`← 06`) ➔ `20` 코드 풀(예정) | `./hc`, `./{run,test,reset,locate,snippets,help}.py` |
| ↳ **08** [handcrafted-cpp](https://github.com/coralstay/handcrafted-cpp) | `2계층` 지식 | `05` 하위 트랙 (`← 06`) ➔ `20` 코드 풀(예정) | `./scripts/{run,test,reset,locate,snippets,help}.sh` |
| ↳ **09** [handcrafted-java](https://github.com/coralstay/handcrafted-java) | `2계층` 지식 | `05` 하위 트랙 (`← 06`) ➔ `20` 코드 풀(예정) | `./scripts/{run,test,reset,locate,snippets,help}.sh`, `./gradlew` |
| ↳ **10** [databases](https://github.com/coralstay/databases) | `2계층` 지식 | `05` 하위 트랙 (`← 06`) · 개념·논리·물리 3계층 DB 해석 | `./scripts/{run,test,reset,locate,snippets,help}.sh` |
| ↳ **11** [cloud-devops](https://github.com/coralstay/cloud-devops) | `2계층` 지식 | `05` 하위 트랙 (`← 06`) ➔ `24` 인프라·관찰성 참고 | `./scripts/{run,test,reset,locate,snippets,help}.sh` |
| ↳ **12** [software-architecture](https://github.com/coralstay/software-architecture) | `2계층` 지식 | `05` 하위 트랙 (`← 06`) · 아키텍처·분산·API 실험 | `./scripts/{run,test,reset,locate,snippets,help}.sh` |
| ↳ **13** [networking](https://github.com/coralstay/networking) | `2계층` 지식 | `05` 하위 트랙 (`← 06`) ➔ `26` 프로토콜 해석 참고 | `./scripts/{run,test,reset,locate,snippets,help}.sh` |
| ↳ **14** [coding-style-refactoring-principles](https://github.com/coralstay/coding-style-refactoring-principles) | `2계층` 지식 | `05` 하위 트랙 (`← 06`) ➔ `21`·리뷰 규칙 | `./scripts/{run,test,reset,locate,snippets,help}.sh` |
| **15** [omnivim](https://github.com/coralstay/omnivim) | `2계층` 지식 | 독립 도구 ➔ `07~14` 및 전 저장소 편집 | `omnivim`, `omnivim-ai`, `practice`, `check`, `reset` |
| **16** [engineering-standards](https://github.com/coralstay/engineering-standards) | `3계층` 기준·OS | 최상위 참고 Record ➔ `17`·`19`·테스트 기준 | — *(SWEBOK V4.0a · PMBOK 8th · Testing 3대 표준 원서 Record)* |
| **17** [requirements-engineering](https://github.com/coralstay/requirements-engineering) | `3계층` 기준·OS | ← `16` 참고 · `P0/P1/P2` 기준 ➔ `19~21` 명세 검증 | `req-lint` *(`check`, `stats`, `--require-trace`, `--strict`)* |
| **18** [engineering-baselines](https://github.com/coralstay/engineering-baselines) | `3계층` 기준·OS | 독립 감사기 ➔ `02` 등록 횡단 CLI 12종 감사 | `cli-audit` *(`--strict`, `--json`, `--timeout`)* |
| **19** [coralstay-software-factory](https://github.com/coralstay/coralstay-software-factory) | `3계층` 기준·OS | **Agent OS 상위 설계** (`← 16·17`) ➔ `20~22` | `build-diagrams`, `backlog` *(`@oss` 번들 CLI)* |
| ↳ **20** [agent-orchestrator](https://github.com/coralstay/agent-orchestrator) | `3계층` 기준·OS | `19` 하위 실행 (`← 05~14` 예정 · `21·22`) ➔ `24·25` | `agent-orchestrator` |
| ↳ **21** [claude-code-agile-hooks](https://github.com/coralstay/claude-code-agile-hooks) | `3계층` 기준·OS | `19` 하위 규율 (`← 03` 키 · `14` 규칙) ➔ 전 저장소 | `agile-hooks-install`, `work-order` *(+ `hooks/*.py` 39종)* |
| ↳ **22** [coding-agent-git-commit-tool](https://github.com/coralstay/coding-agent-git-commit-tool) | `3계층` 기준·OS | `19` 하위 커밋 (`← 20·21`) ➔ 전 저장소 트레일러 | `git-commit-tool` *(+ `githooks/prepare-commit-msg`)* |
| **23** [source-header](https://github.com/coralstay/source-header) | `3계층` 기준·OS | 독립 린터 ➔ 전 저장소 소스·테스트 헤더 검사 | `source-header` |
| **24** [react-next-spring-postgresql-terraform-aws](https://github.com/coralstay/react-next-spring-postgresql-terraform-aws) | `4계층` 워크로드 | ← `3계층`(`19~23`) 적용 타겟 ➔ `26` 실측 대상 | `./scripts/{dev-stack,vm,k8s,deploy-backend,deploy-frontend,cost,cost-guard,test,e2e}.sh` |
| **25** [media-orchestrator](https://github.com/coralstay/media-orchestrator) | `4계층` 워크로드 | ← `3계층`(`19~23`) 적용 타겟 ➔ `26` 실측 대상 | — *(초기 스켈레톤 · `docker-compose` 구성 예정)* |
| **26** [ebpf-wire-to-code-tracer](https://github.com/coralstay/ebpf-wire-to-code-tracer) | `4계층` 워크로드 | ← `24·25` 커널 실측(연동 예정) ➔ `3계층` 병목 태스크 환류 | `krayctl`, `tracer_daemon`, `tracer_agent.py` |
| **27** [troubleshooting](https://github.com/coralstay/troubleshooting) | `4계층` 워크로드 | ← `03` 등 실전 장애 ➔ `1·3계층` 설계·가드 환류 | `troubleshooting-1/secretive_repro.py`, `framing_demo` *(C 릴레이)* |
| **28** [central-docs-collector](https://github.com/coralstay/central-docs-collector) | `4계층` 워크로드 | ← `01~27` 로그·프롬프트 수집 ➔ `29` 발행 | `central-docs` *(`--git-snapshot`, `--test`, `-f`)* |
| └─▶ **29** [central-docs](https://github.com/coralstay/central-docs) | `4계층` 워크로드 | `28` 발행 공개 Record ➔ `30` 분석 입력 | — *(`central-docs` CLI가 발행·검증)* |
| **30** [github-gardenning](https://github.com/coralstay/github-gardenning) | `4계층` 워크로드 | ← `29`·전 저장소 참조 ➔ `04`·백로그 환류 | `python3 -m metrics` *(+ `trace_dashboard.html` 뷰어)* |

</details>

---

### 계층별 저장소 상세 카드 (`1계층 ~ 4계층` — 삼각형 클릭해 펼치기)

<details>
<summary><strong>1계층 — 기반 플랫폼 · 역할: 런타임 고정, 통합 CLI 허브, 하드웨어 서명 분리, 프로필 대문 (4개)</strong></summary>

#### 01. [dev-toolchain](https://github.com/coralstay/dev-toolchain) · CLI: `dev-toolchain`, `dev-toolchain-uninstall`
- **위계 · 종속**: `1계층 기반 최상위 SSOT` · 독립 루트 ➔ **`02 bin` 링크 선언** 및 로컬 전 저장소(`28종`) 런타임·배치 드리프트 검증 (`05 freeride`에서 심링크 참조)
- **설계 배경**: 도구 자동 업데이트에 따른 환경 드리프트를 차단하고 동일한 로컬 런타임 기준선 재현
- **핵심 책임**: 언어 런타임(`asdf`), 오픈소스 46종(`.bundle`), 저장소 심링크·주 담당(`Steward`) 단일 선언 및 드리프트 검증
- **참조 · 트리거**: `.tool-versions`, `workspace/{repos,links,tools}.tsv`
- **산출물**: 고정된 로컬 런타임·버전별 워크트리, 드리프트 감지 시 `exit 1`
- **To-do (`P0·P1·P2`)**: [`backlog/drafts/`](https://github.com/coralstay/dev-toolchain/tree/main/backlog/drafts)

#### 02. [bin](https://github.com/coralstay/bin) · CLI: `~/githubs/bin/*` *(51종 횡단 공통 CLI 허브)*
- **위계 · 종속**: `1계층 기반 허브` · ← **`01 dev-toolchain`** 매니페스트(`links.tsv`·`tools.tsv`·`tools-ignore.tsv`) ➔ 횡단 자체 CLI `12종` + `@oss` `39종` 단일 `PATH` 집약 (`18 engineering-baselines`의 감사 대상; 도메인 전용 `doctree`·`omnivim`·`hc`는 제외)
- **설계 배경**: 여러 저장소별 공통 실행 경로 파편화와 시스템 전역 바이너리 혼입·충돌(`/usr/bin/reset` 등) 드리프트를 단일 허브로 차단
- **핵심 책임**: 워크스페이스 전역에서 가로질러 쓰는 자체 도구 `12종`과 핀 고정 `@oss` 오픈소스 도구 `39종`을 단일 POSIX 상대 심볼릭 링크(`51종`) 허브로 집약
- **참조 · 트리거**: `dev-toolchain/workspace/{links,tools,tools-ignore}.tsv` 매니페스트
- **산출물**: 단일 `PATH` 횡단 실행 진입점 허브 및 51종 CLI 카탈로그
- **To-do (`P0·P1·P2`)**: [`PROJECT_LIMITS_AND_IDEAS.md #02-bin`](https://github.com/coralstay/github-gardenning/blob/main/PROJECT_LIMITS_AND_IDEAS.md#02-bin)

#### 03. [upkeep](https://github.com/coralstay/upkeep) · *(비공개 저장소)* · CLI: `scripts/{reinit-preview,reinit,archive-transfer,install-antigravity-rules}.sh`, `scripts/identity/apply-identity.sh`
- **위계 · 종속**: `1계층 기반 거버넌스` · 독립 루트 ➔ 전 저장소 3신원 서명·운영 가드 제공, **`21 claude-code-agile-hooks`** 가 Touch ID 승인 서명 검증 (`27 troubleshooting`에 Secretive 장애 RCA 기록)
- **설계 배경**: 사람의 최종 승인권(Touch ID)과 AI 에이전트 서명 신원을 암호학적으로 분리하고 운영 사고 예방
- **핵심 책임**: Secure Enclave 기반 3신원(`human` / `ai-claude-code` / `ai-antigravity`) SSH 서명 분리, 저장소 재초기화·이관 가드 및 운영 마찰 기록
- **참조 · 트리거**: 하드웨어 공개키, 운영 백로그 스펙, 사용자 Touch ID 서명 이벤트
- **산출물**: 분리된 Git 서명 환경, 아카이브 이관·재초기화 스크립트 및 런북
- **To-do (`P0·P1·P2`)**: [`backlog/drafts/`](https://github.com/coralstay/upkeep/tree/main/backlog/drafts) *(비공개 저장소 — 소유자만 열람)*

#### 04. [coralstay](https://github.com/coralstay/coralstay) · *(정적 프로필 엔트리포인트)*
- **위계 · 종속**: `1계층 진입점` · ← **`01~30` 전 저장소 명세** 및 **`30 github-gardenning`** 분석·설계 원본 참조 ➔ 프로필 대문 및 로컬 루트 `~/githubs/README.md` 제공
- **설계 배경**: 30개 저장소의 출발 질문과 종단간 Agent OS 파이프라인 토폴로지를 단일 진입점에서 안내
- **핵심 책임**: 자체 정적 SVG 배지, 전체 프로그램 동작 흐름도(프로토콜·LLM 배치 분기 포함) 및 30개 저장소 카탈로그 제공
- **참조 · 트리거**: 파이프라인 토폴로지 다이어그램 및 저장소별 명세
- **산출물**: `github.com/coralstay` 프로필 대문 및 로컬 루트(`~/githubs/README.md`) 가이드
- **To-do (`P0·P1·P2`)**: [`PROJECT_LIMITS_AND_IDEAS.md #04-coralstay`](https://github.com/coralstay/github-gardenning/blob/main/PROJECT_LIMITS_AND_IDEAS.md#04-coralstay)

</details>

<details>
<summary><strong>2계층 — 지식 코드화 · 실행 검증 · 역할: 책·문서 원문의 코드화 및 다언어·DB·클라우드·아키텍처·네트워크 실험 (11개)</strong></summary>

#### 05. [freeride](https://github.com/coralstay/freeride) · `[상위 루트]` · *(`layout.yaml` 매니페스트 · `doctree` CLI로 제어)*
- **위계 · 종속**: `2계층 상위 루트` · ← `01 dev-toolchain`(심링크) ➔ 하위 컨트롤러 **`06 doctree`** + 하위 독립 저장소 **`07~14`**(8종) + 확장 스캐폴딩 9트랙의 `layout.yaml` 규약 정의
- **설계 배경**: 텍스트로 이루어진 모든 파일(234권 도서·논문·원문 데이터 등)의 개념과 요건을 열람에 그치지 않고 실행 코드·단위 테스트 패키지로 표준화
- **핵심 책임**: 하위 독립 저장소 8종 및 확장 스캐폴딩 트랙 9종(총 17개 트랙, 순수 스켈레톤 직접 추적)의 공통 토폴로지(`layout.yaml`), 저작권 원본 3중 격리(`.gitignore`), 표준 카타 디렉터리 규격 정의
- **참조 · 트리거**: `layout.yaml` 컴포넌트 매니페스트 및 카타 레이아웃 규약
- **산출물**: 전 트랙 표준 검증 패키지(`main.*`, `test.*`, `PITFALLS.md`, `.skeleton/`)
- **To-do (`P0·P1·P2`)**: [`PROJECT_LIMITS_AND_IDEAS.md #05-freeride`](https://github.com/coralstay/github-gardenning/blob/main/PROJECT_LIMITS_AND_IDEAS.md#05-freeride)

#### ↳ 06. [doctree](https://github.com/coralstay/doctree) · `[05 freeride 하위 컨트롤러]` · CLI: `doctree` *(19종 서브커맨드: `update`·`classify`·`sync`·`pull`·`organize`·`audit`·`scaffold`·`parse`·`ocr`·`vlm`·`practice`·`snippet`·`oss` 등)*
- **위계 · 종속**: `2계층 하위 컨트롤러 (05 freeride 소속)` · ← `05 freeride`(`layout.yaml`) ➔ **`07~14`** 및 확장 9트랙(총 17개 트랙) 스캐폴딩·동기화·추출 제어 *(도메인 전용 앱으로 `freeride/doctree/.venv/bin/doctree`에서 실행, 전역 `02 bin` 제외)*
- **설계 배경**: 텍스트 기반 파일·PDF에서 서식 왜곡·악성 객체 없이 본문과 코드를 추출하고 트랙 스켈레톤 프로비저닝
- **핵심 책임**: 234권 서재 `SHA-256` 3-Way 동기화·분류, 64B 슬라이딩 윈도 PDF 위협 감사, Apple Vision OCR·2단 VLM 추출, 17개 트랙 스캐폴딩·초기화 제어
- **참조 · 트리거**: Google Drive 메타데이터(`readonly`), 로컬 텍스트 기반 파일·PDF 코퍼스, `category_tree.yaml`
- **산출물**: 정적 도서 분류 트리, 페이지별 구조화 마크다운/섹션 IR, 트랙별 코드 스켈레톤
- **To-do (`P0·P1·P2`)**: [`backlog/drafts/`](https://github.com/coralstay/doctree/tree/main/backlog/drafts)

#### ↳ 07. [handcrafted-python](https://github.com/coralstay/handcrafted-python) · `[05 freeride 하위 트랙]` · CLI: `./hc`, `./{run,test,reset,locate,snippets,help}.py`
- **위계 · 종속**: `2계층 하위 트랙 (05 freeride 소속)` · ← `05 freeride` 규약 · `06 doctree` 제어 (`15 omnivim` 편집) ➔ 검증 코드·스니펫을 **`20 agent-orchestrator`** 선별 풀(예정)로 공급
- **설계 배경**: 문서 추출 파이프라인의 실패 경계를 통계로 실증하고 CPython 내부·ML/LLM 원리를 코드로 검증
- **핵심 책임**: 13권(`7,344p`) 층화 표본 100쪽 대응표본 통제 실험(순수 파이썬 정확 통계 엔진 `stats.py`) 및 Python·ML 실행 모듈/스니펫 검증
- **참조 · 트리거**: 100쪽 고정 표본, Python/ML 원서 예제 및 오픈소스 소스
- **산출물**: 전사 통제 실험 프레임워크 *(기존 `EAR 0%` 실험 설계 결함 확인 ➔ 재설계·재수행 예정)*, 실행 검증 모듈 및 승인 스니펫
- **To-do (`P0·P1·P2`)**: [`PROJECT_LIMITS_AND_IDEAS.md #07-handcrafted-python`](https://github.com/coralstay/github-gardenning/blob/main/PROJECT_LIMITS_AND_IDEAS.md#07-handcrafted-python)

#### ↳ 08. [handcrafted-cpp](https://github.com/coralstay/handcrafted-cpp) · `[05 freeride 하위 트랙]` · CLI: `./scripts/{run,test,reset,locate,snippets,help}.sh`
- **위계 · 종속**: `2계층 하위 트랙 (05 freeride 소속)` · ← `05 freeride` 규약 · `06 doctree` 제어 (`15 omnivim` 편집) ➔ 검증 코드·스니펫을 **`20 agent-orchestrator`** 선별 풀(예정)로 공급
- **설계 배경**: CMake 전체 재빌드 지연을 제거하고 C/C++17·알고리즘·리눅스 시스템 코드의 가짜 그린 테스트 차단
- **핵심 책임**: `libgtest_main.a` 직접 링크 기반 `0.1초` 고속 테스트 러너 구동 및 C++/알고리즘/시스템 코드 검증 *(신규 추출 파이프라인 재적용 중)*
- **참조 · 트리거**: C++17·알고리즘·TLPI 예제, `main.cpp`/`test.cpp`
- **산출물**: 고속 단위 테스트 바이너리·판정 로그 및 공허한 단언(`EXPECT_TRUE(true)`) 반증 기록
- **To-do (`P0·P1·P2`)**: [`PROJECT_LIMITS_AND_IDEAS.md #08-handcrafted-cpp`](https://github.com/coralstay/github-gardenning/blob/main/PROJECT_LIMITS_AND_IDEAS.md#08-handcrafted-cpp)

#### ↳ 09. [handcrafted-java](https://github.com/coralstay/handcrafted-java) · `[05 freeride 하위 트랙]` · CLI: `./scripts/{run,test,reset,locate,snippets,help}.sh`, `./gradlew`
- **위계 · 종속**: `2계층 하위 트랙 (05 freeride 소속)` · ← `05 freeride` 규약 · `06 doctree` 제어 (`15 omnivim` 편집) ➔ 검증 코드·스니펫을 **`20 agent-orchestrator`** 선별 풀(예정)로 공급
- **설계 배경**: AI 정답 대필을 차단한 빈 스켈레톤 위에서 Java 25 언어·JVM 명세(JLS/JVMS) 원전 동작 검증
- **핵심 책임**: JLS 25 1~19장 챕터별 `TODO`·`@Disabled` 빈 스캐폴드 제공 및 JDK 25 `--enable-preview` + JUnit 6 실행 검증 *(스켈레톤 리셋 상태)*
- **참조 · 트리거**: JLS 25 챕터 명세, 스켈레톤 기반 `*Demo.java` 구현체
- **산출물**: JLS 규약별 컴파일·JUnit 검증 리포트 및 JVM 스니펫
- **To-do (`P0·P1·P2`)**: [`PROJECT_LIMITS_AND_IDEAS.md #09-handcrafted-java`](https://github.com/coralstay/github-gardenning/blob/main/PROJECT_LIMITS_AND_IDEAS.md#09-handcrafted-java)

#### ↳ 10. [databases](https://github.com/coralstay/databases) · `[05 freeride 하위 트랙]` · CLI: `./scripts/{run,test,reset,locate,snippets,help}.sh`
- **위계 · 종속**: `2계층 하위 트랙 (05 freeride 소속)` · ← `05 freeride` 규약 · `06 doctree` 제어 *(개념·논리·물리 3계층 관점의 독립 DB 해석·실험 트랙)*
- **설계 배경**: 데이터베이스를 **개념(엔티티·관계) · 논리(데이터 모델·정규화·SQL) · 물리(스토리지·인덱스·트랜잭션·설정 `config`)** 3계층으로 나누어 다양한 DBMS의 동작과 기능을 일관된 틀로 해석·체득
- **핵심 책임**: 18권 DB 서적 기반 다종 DBMS 환경에서 3계층 관점별 SQL 실험, 각종 내장 기능 검증 및 설정(`config`)값 조정에 따른 물리적 동작 변화 관찰
- **참조 · 트리거**: 개념·논리 스키마, DB 설정(`config`) 파라미터, SQL 및 다중 세션 실험 스크립트
- **산출물**: 개념·논리·물리 3계층별 다양한 DB 해석 노트 및 SQL·기능·설정 재현 실험 기록
- **To-do (`P0·P1·P2`)**: [`PROJECT_LIMITS_AND_IDEAS.md #10-databases`](https://github.com/coralstay/github-gardenning/blob/main/PROJECT_LIMITS_AND_IDEAS.md#10-databases)

#### ↳ 11. [cloud-devops](https://github.com/coralstay/cloud-devops) · `[05 freeride 하위 트랙]` · CLI: `./scripts/{run,test,reset,locate,snippets,help}.sh`
- **위계 · 종속**: `2계층 하위 트랙 (05 freeride 소속)` · ← `05 freeride` 규약 · `06 doctree` 제어 ➔ 클라우드·컨테이너·IaC·관찰성 패턴을 하류 인프라(`24`)·검증에 참고
- **설계 배경**: 클라우드(AWS)·컨테이너(Docker/Kubernetes/Podman)·DevOps·관찰 가능성과 신뢰성 운영 원리를 단일 트랙으로 정리해 직접 실험·체득 *(구 `devOps-LifeCycle`에서 분할)*
- **핵심 책임**: 9권 원서(`Cloud Native`, `Docker Deep Dive`, `The Kubernetes Book`, `AWS 패턴·비용 최적화`, `Building Secure & Reliable Systems`, `관찰 가능성`, `이펙티브 데브옵스`, `Prometheus`) 및 Docker·Kubernetes·Podman 공식문서 3종 기반 인프라·컨테이너·관찰성 실습 *(순수 스켈레톤 리셋 상태)*
- **참조 · 트리거**: 클라우드·컨테이너·관찰성 원서 9권, 공식문서 3종, IaC·컨테이너·모니터링 설정
- **산출물**: 클라우드·컨테이너·관찰성 검증 스켈레톤 및 재현 실험 기록
- **To-do (`P0·P1·P2`)**: [`PROJECT_LIMITS_AND_IDEAS.md #11-cloud-devops`](https://github.com/coralstay/github-gardenning/blob/main/PROJECT_LIMITS_AND_IDEAS.md#11-cloud-devops)

#### ↳ 12. [software-architecture](https://github.com/coralstay/software-architecture) · `[05 freeride 하위 트랙]` · CLI: `./scripts/{run,test,reset,locate,snippets,help}.sh`
- **위계 · 종속**: `2계층 하위 트랙 (05 freeride 소속)` · ← `05 freeride` 규약 · `06 doctree` 제어 *(분산·아키텍처·API 설계 독립 실험 트랙)*
- **설계 배경**: 소프트웨어 아키텍처 트레이드오프 분석, 대규모 분산 시스템(DDIA·확장성), API 설계 원리를 독립 트랙으로 체계화
- **핵심 책임**: 10권 원서(`Fundamentals of Software Architecture`, `The Hard Parts`, `DDIA`, `The Art of Scalability`, `대규모 서비스를 지탱하는 기술`, `Cloud Native 패턴`, `모던 API`, `RESTful API`, `GraphQL`, `System Design Interview`) 기반 아키텍처·분산·API 실험 스켈레톤 *(신규 스캐폴딩)*
- **참조 · 트리거**: 소프트웨어 아키텍처·분산 시스템·API 원서 10권, `graphql-spec`·`postgres`·`kubernetes` 등 참조 오픈소스
- **산출물**: 아키텍처 트레이드오프·분산 패턴·API 계약 실험 코드 및 분석 노트
- **To-do (`P0·P1·P2`)**: [`PROJECT_LIMITS_AND_IDEAS.md #12-software-architecture`](https://github.com/coralstay/github-gardenning/blob/main/PROJECT_LIMITS_AND_IDEAS.md#12-software-architecture)

#### ↳ 13. [networking](https://github.com/coralstay/networking) · `[05 freeride 하위 트랙]` · CLI: `./scripts/{run,test,reset,locate,snippets,help}.sh`
- **위계 · 종속**: `2계층 하위 트랙 (05 freeride 소속)` · ← `05 freeride` 규약 · `06 doctree` 제어 ➔ 프로토콜·전송 원리를 하류 패킷·커널 계측(`26 ebpf-wire-to-code-tracer`) 해석에 참고
- **설계 배경**: TCP/IP·HTTP·데이터통신·통신이론·멀티미디어까지 계층별 네트워크 프로토콜 동작을 직접 실험·체득
- **핵심 책임**: 4권 원서(`HTTP 완벽 가이드`, `데이터통신과 네트워킹`, `통신이론`, `디지털 멀티미디어`) 기반 TCP/IP·HTTP·프레이밍·신호/전송 실험 스켈레톤 *(신규 스캐폴딩)*
- **참조 · 트리거**: 네트워크·통신 원서 4권, `linux` 커널·`curl`/`nginx` 및 HTTP/TLS RFC 표준
- **산출물**: 프로토콜 동작·패킷/프레이밍 재현 실험 코드 및 관찰 노트
- **To-do (`P0·P1·P2`)**: [`PROJECT_LIMITS_AND_IDEAS.md #13-networking`](https://github.com/coralstay/github-gardenning/blob/main/PROJECT_LIMITS_AND_IDEAS.md#13-networking)

#### ↳ 14. [coding-style-refactoring-principles](https://github.com/coralstay/coding-style-refactoring-principles) · `[05 freeride 하위 트랙]` · CLI: `./scripts/{run,test,reset,locate,snippets,help}.sh`
- **위계 · 종속**: `2계층 하위 트랙 (05 freeride 소속)` · ← `05 freeride` 규약 · `06 doctree` 제어 ➔ 품질·리팩터링 규칙을 **`21 claude-code-agile-hooks`** 및 하류 독립 리뷰 기준에 환류
- **설계 배경**: 9대 설계·리팩터링·테스트 고전의 원칙 적용 시 모듈 결합도와 회귀 테스트 안정성 변화 검증
- **핵심 책임**: 명령-조회 분리(CQS) 상태 검증 테스트와 다언어(`Python`·`Java`·`C++`·`TS`) 동작 보존 리팩터링 샌드박스 *(원서 예제 기반 재구축 중)*
- **참조 · 트리거**: 코드 스멜·강결합 레거시 예제 및 리팩터링 스펙
- **산출물**: 하류 훅 게이트 및 독립 코드 리뷰 판정용 품질 규칙
- **To-do (`P0·P1·P2`)**: [`PROJECT_LIMITS_AND_IDEAS.md #14-coding-style-refactoring-principles`](https://github.com/coralstay/github-gardenning/blob/main/PROJECT_LIMITS_AND_IDEAS.md#14-coding-style-refactoring-principles)

#### 15. [omnivim](https://github.com/coralstay/omnivim) · CLI: `omnivim`, `omnivim-ai`, `practice`, `check`, `reset`
- **위계 · 종속**: `2계층 독립 개발 도구 (dev-tools/)` · 독립 저장소 (`02 bin` 등록) ➔ **`07~14`** 및 전 저장소 코드 작성·바이트 채점 지원
- **설계 배경**: 멀티 에디터 간 키맵 불일치 마찰을 제거하고 144개 텍스트 편집 연산을 바이트 단위 결과로 결정론적 채점
- **핵심 책임**: 4개 환경(Neovim·Vim·IdeaVim·VS Code) 키바인딩 단일 원천 동기화 및 헤드리스 Neovim `0.1초` 바이트 `diff` 채점기 운영
- **참조 · 트리거**: 단일 키맵 명세(`vimrc_practical.vim`), 키스트로크 시퀀스
- **산출물**: 멀티 에디터 동기화 설정 및 무-LLM 결정론적 바이트 채점 결과
- **To-do (`P0·P1·P2`)**: [`PROJECT_LIMITS_AND_IDEAS.md #15-omnivim`](https://github.com/coralstay/github-gardenning/blob/main/PROJECT_LIMITS_AND_IDEAS.md#15-omnivim)

> **확장 스캐폴딩 트랙 (`freeride`)**:
> - [`freeride/layout.yaml`](https://github.com/coralstay/freeride/blob/main/layout.yaml)에는 독립 Git 저장소 8종 외에 확장 스캐폴딩 트랙 9종(`handcrafted-ts`, `math`, `it-certifications`, `law`, `business`, `real-estate`, `architecture`, `learning`, `research`)이 정의되어 있으며, 저작권 원본(`contents/`·`content_data/`·`.book-sources/`·`.opensource/`)은 3중 격리한 채 순수 카타 스켈레톤 골격만 [`freeride`](https://github.com/coralstay/freeride) 저장소에서 직접 추적·공유합니다.

</details>

<details>
<summary><strong>3계층 — 공학 기준 · 요구공학 · Agent OS · 역할: 표준 참고 Record, 요구사항·CLI 감사, 백로그 격리 실행 및 정책 게이트 (8개)</strong></summary>

#### 16. [engineering-standards](https://github.com/coralstay/engineering-standards) · *(3대 공학 표준 원서 참고 Record · `raw/` 5종 PDF 격리 — 참고용)*
- **위계 · 종속**: `3계층 최상위 공학 참고 Record (dev-tools/)` · 독립 원서 참고 저장소 ➔ **`17 requirements-engineering`** · **`19 coralstay-software-factory`** · 테스트 게이트의 기준 참고 *(참고용)*
- **설계 배경**: 소프트웨어 공학(`SWEBOK`), 프로젝트 거버넌스(`PMBOK`), 소프트웨어 테스팅(`ISO 29119` · `ISTQB` · `IEEE 1012` · `OWASP ASVS`)을 실행 도구와 분리된 독립 참고 Record로 체계화 *(이 문서는 참고용일 뿐이며, 아키텍처는 닐 포드·마틴 파울러의 정의를 따름)*
- **핵심 책임**: 로컬 보유 5종 원서·공식 PDF(`SWEBOK V4.0a` 411p · `PMBOK 8th` 335p · `ISTQB CTFL v4.0.1` 78p · `ISTQB CT-AI v2.0 GA` 93p · `OWASP ASVS v5.0.0` 120p) 직접 대조 기반 18 KA·40 프로세스·`Appendix X3` AI·AI/결정론적 테스트 게이트·헌장/테스트 계획 템플릿 관리
- **참조 · 트리거**: 로컬 `raw/` 5종 원서 PDF(`.gitignore` 영구 격리) 및 국제 표준 공식 원천
- **산출물**: 원서 장·절·표 색인 기반 기준서(`docs/{swebok-v4,pmbok-8th,testing-standards}/`) 및 실무 템플릿(`templates/`)
- **To-do (`P0·P1·P2`)**: [`PROJECT_LIMITS_AND_IDEAS.md #16-engineering-standards`](https://github.com/coralstay/github-gardenning/blob/main/PROJECT_LIMITS_AND_IDEAS.md#16-engineering-standards) *(상단 [`1.1 3대 공학 표준 심화`](https://github.com/coralstay/github-gardenning/blob/main/PROJECT_LIMITS_AND_IDEAS.md#11-전역-횡단--저빈도---3대-공학-표준-원서-심화) 통합 관리)*

#### 17. [requirements-engineering](https://github.com/coralstay/requirements-engineering) · CLI: `req-lint` *(`check` · `stats` · `--require-trace` · `--strict`)*
- **위계 · 종속**: `3계층 상류 요구공학 도구 (dev-tools/)` · ← **`16 engineering-standards`** 참고 (`02 bin`에 `req-lint` 등록) ➔ **`19 coralstay-software-factory`** · `20~21` 및 전 저장소 `SRS`/`RTM` 입력 검증
- **설계 배경**: 상류 자연어 명세의 모호어·환경 가정(`D`) 누락·추적성 단절이 하류 코드 생성 결함을 증폭시키는 것을 사전 차단
- **핵심 책임**: [`P0·P1·P2` 우선순위·요구공학 체계](https://github.com/coralstay/requirements-engineering/blob/main/docs/01-p1-lifecycle-gore-prioritization-and-traceability.md#3-우선순위-결정-p0--p1--p2-triage--정량-산정--wiegers--beatty-2013)(`ISO/IEC/IEEE 29148` · `Zave & Jackson` · `EARS` · `GORE` · `Promptware RE`), 표준 템플릿 및 무의존성 요구사항·양방향 추적성(`RTM`) 린터
- **참조 · 트리거**: 마크다운 `SRS` 표(`FR-*`·`NFR-*`·`ASM-*`) 및 `RTM` 추적 매트릭스
- **산출물**: `R000~R008` 정적 진단 리포트(`exit 0/1`), `EARS` 구문·우선순위 통계 JSON
- **To-do (`P0·P1·P2`)**: [`PROJECT_LIMITS_AND_IDEAS.md #17-requirements-engineering`](https://github.com/coralstay/github-gardenning/blob/main/PROJECT_LIMITS_AND_IDEAS.md#17-requirements-engineering)

#### 18. [engineering-baselines](https://github.com/coralstay/engineering-baselines) · CLI: `cli-audit` *(`--strict` · `--json` · `--timeout`)*
- **위계 · 종속**: `3계층 CLI 기준·감사 도구 (dev-tools/)` · 독립 저장소 (`02 bin`에 `cli-audit` 등록) ➔ **`02 bin`** 에 등록된 12종 자체 CLI 및 하류 CLI 계약 블랙박스 감사
- **설계 배경**: 다수 자체 CLI가 늘어날 때 `--help`·`--version`·`NO_COLOR`·종료 코드·비-TTY 계약이 도구마다 표류하는 문제를 자동 감사로 방지
- **핵심 책임**: `CLI 표준 10선`(POSIX·GNU·`clig.dev`·`12-Factor`·`XDG`·`NO_COLOR`·`sysexits`·`RFC 2119`·`SemVer`·Agent-Ergonomic CLI 규격) 정의 및 무의존성 Python 3.9 블랙박스 CLI 계약 감사기(`cli-audit.py`)
- **참조 · 트리거**: 대상 CLI 실행 파일(`PATH` 또는 경로), `CLI-01 ~ CLI-05` 계약 규칙
- **산출물**: 결정론적 CLI 감사 리포트(사람용 표 · `--json`, `exit 0/1/2`) 및 CLI 릴리스 체크리스트
- **To-do (`P0·P1·P2`)**: [`PROJECT_LIMITS_AND_IDEAS.md #18-engineering-baselines`](https://github.com/coralstay/github-gardenning/blob/main/PROJECT_LIMITS_AND_IDEAS.md#18-engineering-baselines)

#### 19. [coralstay-software-factory](https://github.com/coralstay/coralstay-software-factory) · `[Agent OS 상위 설계]` · CLI: `build-diagrams`, `backlog` *(`@oss` 번들 CLI)*
- **위계 · 종속**: `3계층 Agent OS 상위 SDD 설계 루트` · ← **`16 engineering-standards`** · **`17 requirements-engineering`** ➔ `components/` 하위 구현체 **`20 agent-orchestrator`** · **`21 claude-code-agile-hooks`** · **`22 coding-agent-git-commit-tool`** 설계 전파
- **설계 배경**: 단일 세션이 구현과 검증을 겸할 때 발생하는 자기합리화와 문맥 오염을 프로세스 격리로 차단
- **핵심 책임**: `Backlog.md` 태스크 분해 + ‘독립 프로세스 스폰 및 `kill -9` 회수’ 아키텍처(Sigkill Foundry) 5부작 SDD 설계서, 설계 전파 계약(`Refs:`), 아키텍처 반증·미결 질문 20종 정의
- **참조 · 트리거**: 시스템 요구사항, 아키텍처 결정(ADR), Graphviz/Mermaid 원본
- **산출물**: 상위 SDD 설계 계약서(`26문서`) 및 테마 적응형 SVG 아키텍처 도식(`21종`)
- **To-do (`P0·P1·P2`)**: [`backlog/`](https://github.com/coralstay/coralstay-software-factory/tree/main/backlog) *(드래프트 로컬 준비 중)*

#### ↳ 20. [agent-orchestrator](https://github.com/coralstay/agent-orchestrator) · `[19 하위 컴포넌트 · 실행]` · CLI: `agent-orchestrator`
- **위계 · 종속**: `3계층 하위 컴포넌트 (19 coralstay-software-factory 소속)` · ← `19` 설계 · `05~14` 검증 코드 선별(Apache Lucene 예정) · `21·22` 연동 ➔ **`24`·`25` 등 타겟 저장소** 격리 실행·독립 `Verdict` 판정
- **설계 배경**: `Backlog.md` 태스크 스펙과 상류에서 선별한 참고 코드(Apache Lucene 역색인 연동 예정)를 문맥이 비워진 격리 워크트리 프로세스에 주입해 실행하고 독립 판정 수행
- **핵심 책임**: 미병합 브랜치 락 검사, 임베디드 Apache Lucene 기반 참고 코드 역색인 선별(`DRAFT-9`), 태스크별 `git worktree` 격리 스폰(`$1` 상한·`push` 차단), `SIGTERM -> SIGKILL` 회수, 백로그 상태 기반 독립 `Verdict` 판정
- **참조 · 트리거**: `Backlog.md` 태스크 카드(`task-ID.md`), 상류 검증 코드 색인, `AllocationPolicy`
- **산출물**: 격리 태스크 브랜치 커밋, `Verdict` 판정 로그, 실패 시 디버깅용 보존 워크트리
- **To-do (`P0·P1·P2`)**: [`backlog/drafts/`](https://github.com/coralstay/agent-orchestrator/tree/main/backlog/drafts)

#### ↳ 21. [claude-code-agile-hooks](https://github.com/coralstay/claude-code-agile-hooks) · `[19 하위 컴포넌트 · 규율]` · CLI: `agile-hooks-install`, `work-order` *(+ 런타임 훅 `hooks/*.py` 39종)*
- **위계 · 종속**: `3계층 하위 컴포넌트 (19 coralstay-software-factory 소속)` · ← `19` 설계 · **`03 upkeep`** Touch ID 서명 키 · `14` 품질 규칙 ➔ `20` 실행 및 전 저장소 런타임 애자일·TDD 게이트 강제
- **설계 배경**: 프롬프트 지시만으로는 우회·생략되는 애자일 절차와 테스트 규율을 밀리초 단위 런타임 훅으로 물리 강제
- **핵심 책임**: 훅 간 `import 0건` 독립 스크립트 39종으로 계획 승인(Touch ID 서명 키 검증), 선행 테스트(TDD), 설정 변조 차단, `Backlog.md` 위상 정렬 순서 강제
- **참조 · 트리거**: 에이전트 라이프사이클 훅 이벤트 JSON(`PreToolUse` 등), `backlog/` 상태
- **산출물**: 실행 허용(`exit 0`) 또는 사유 피드백 차단(`exit 2`), 파이프라인 감사 트레이스
- **To-do (`P0·P1·P2`)**: [`backlog/drafts/`](https://github.com/coralstay/claude-code-agile-hooks/tree/main/backlog/drafts)

#### ↳ 22. [coding-agent-git-commit-tool](https://github.com/coralstay/coding-agent-git-commit-tool) · `[19 하위 컴포넌트 · 커밋]` · CLI: `git-commit-tool` *(+ `githooks/prepare-commit-msg`)*
- **위계 · 종속**: `3계층 하위 컴포넌트 (19 coralstay-software-factory 소속)` · ← `19` 설계 · `20·21` 태스크 브랜치 ➔ 전 저장소 Git 커밋에 `Task-Id`·에이전트 출처 트레일러 기록
- **설계 배경**: 태스크 카드(`Task-Id`)와 실제 코드 커밋·생성 모델 간의 프로비넌스(출처) 사슬을 우회 없이 기록
- **핵심 책임**: `--no-verify` 우회 불가 `prepare-commit-msg` 단일 훅에서 커밋 포맷 검증 및 태스크·에이전트 귀속 트레일러 자동 주입
- **참조 · 트리거**: `git commit -m/-F` 페이로드, `task/<ID>` 브랜치 컨텍스트, 에이전트 환경변수
- **산출물**: `Task-Id`·`AI-Agent`·`Hooks-Commit`·`Signed-off-by` 트레일러가 기록된 Git 커밋
- **To-do (`P0·P1·P2`)**: [`backlog/drafts/`](https://github.com/coralstay/coding-agent-git-commit-tool/tree/main/backlog/drafts)

#### 23. [source-header](https://github.com/coralstay/source-header) · CLI: `source-header`
- **위계 · 종속**: `3계층 독립 정책 린터 (dev-tools/)` · 독립 저장소 (`02 bin` 등록) ➔ 전 저장소 소스·테스트 파일의 YAML 헤더·4절 주석 검사 (`21` 게이트와 병행)
- **설계 배경**: 프롬프트 기반 제어 환경에서 모든 소스 파일이 설계 이유·검증 근거·적용 한계를 파일 자체에 명시하도록 강제
- **핵심 책임**: 외부 의존성 없는 23종 확장자 SPDX 라이선스 검증, `[왜·동작·확인·한계]` 4단 머리말 검사, 하단 번호 주석 매칭 린트
- **참조 · 트리거**: 23종 확장자 소스·문서 파일 및 `.source-header.json` 정책
- **산출물**: 헤더·설계 메타데이터 린트 리포트(`exit 0/1`) 및 표준 헤더 보일러플레이트
- **To-do (`P0·P1·P2`)**: [`backlog/drafts/`](https://github.com/coralstay/source-header/tree/main/backlog/drafts)

</details>

<details>
<summary><strong>4계층 — 타겟 워크로드 · 커널 관측 · 장애 · 공개 Record · 역할: 풀스택/폴리글랏 검증, eBPF 나노초 실측, 장애 재현, 공개 아카이브 (7개)</strong></summary>

#### 24. [react-next-spring-postgresql-terraform-aws](https://github.com/coralstay/react-next-spring-postgresql-terraform-aws) · CLI: `./scripts/{dev-stack,vm,k8s,deploy-backend,deploy-frontend,cost,cost-guard,test,e2e}.sh`
- **위계 · 종속**: `4계층 독립 검증 타겟 (toy-project/)` · ← **3계층(`19~23`) Agent OS·게이트** 적용 대상 (`11` 인프라·관찰성 참고) ➔ **`26 ebpf-wire-to-code-tracer`** 커널 실측 대상 *(현재 미연결 · 연동 예정)*
- **설계 배경**: 상위 정책 게이트와 오케스트레이션 파이프라인을 실제 풀스택 웹·DB·클라우드 인프라 워크로드에서 종단간 검증
- **핵심 책임**: Next.js 16 · Spring Boot 4(Java 25) · PostgreSQL 18(`SQLState` 분리·비풀링 마이그레이션) · Rocky VM `k3s` · 월 `$30` Spot 비용 하드 게이트 통합 타겟
- **참조 · 트리거**: HTTP/OAuth 트래픽, DB 트랜잭션, Terraform IaC·VM 매니페스트
- **산출물**: 경계면 검증된 풀스택 애플리케이션 아티팩트 및 운영 마찰·비용 게이트 실측 데이터
- **To-do (`P0·P1·P2`)**: [`backlog/drafts/`](https://github.com/coralstay/react-next-spring-postgresql-terraform-aws/tree/main/backlog/drafts)

#### 25. [media-orchestrator](https://github.com/coralstay/media-orchestrator) · *(초기 스켈레톤 · `docker-compose` 구성 예정)*
- **위계 · 종속**: `4계층 독립 검증 타겟 (루트)` · ← **3계층(`19~23`) Agent OS·게이트** 적용 대상 ➔ **`26 ebpf-wire-to-code-tracer`** 폴리글랏 gRPC 실측 대상 *(현재 미연결 · 연동 예정)*
- **설계 배경**: 다언어(Python 게이트웨이 ↔ Go 워커) 서비스 간 비정형 JSON 결합 대신 강타입 Protobuf/gRPC 경계 실험
- **핵심 책임**: `proto/media.proto` 단일 인터페이스 계약 기반 `gateway-fastapi` ↔ `worker-gin` 폴리글랏 작업 오케스트레이션 토폴로지 *(초기 스켈레톤 단계)*
- **참조 · 트리거**: `proto/media.proto` RPC 스키마 및 미디어 작업 요청
- **산출물**: Protobuf v3 서비스 계약 및 게이트웨이·워커 분리 디렉터리 골격
- **To-do (`P0·P1·P2`)**: [`PROJECT_LIMITS_AND_IDEAS.md #25-media-orchestrator`](https://github.com/coralstay/github-gardenning/blob/main/PROJECT_LIMITS_AND_IDEAS.md#25-media-orchestrator)

#### 26. [ebpf-wire-to-code-tracer](https://github.com/coralstay/ebpf-wire-to-code-tracer) · CLI: `krayctl`, `tracer_daemon`, `tracer_agent.py`
- **위계 · 종속**: `4계층 독립 커널 계측 도구 (dev-tools/)` · ← **`24`·`25`** 등 리눅스 실행 워크로드 실측 *(현재 미연결 · 연동 예정, `02 bin`에 `krayctl` 등록 · `13` 프로토콜 원리 참고)* ➔ 병목 `[VERDICT]`를 상류 태스크(`19~20`)로 환류
- **설계 배경**: 애플리케이션 런타임 시계가 놓치는 커널 내부 유령 지연을 나노초 단위로 계측하고 유저스페이스 시뮬레이터 착시 반증
- **핵심 책임**: C/Python 기반 `L2 XDP ~ L7 Uprobe` 커널 eBPF 트레이서 구동 및 Rocky Linux 실커널 대조 검증 *(무음 폴백·오프셋 불일치 적발 검증 환경)*
- **참조 · 트리거**: 리눅스 커널 BTF·트레이스포인트 이벤트(`progs/*.bpf.c`), 실커널 네트워크 패킷
- **산출물**: 단일 `req_id` 계층별 나노초 텔레메트리, 병목 판정(`[VERDICT]`) 및 시뮬레이터 괴리 감사 리포트
- **To-do (`P0·P1·P2`)**: [`backlog/drafts/`](https://github.com/coralstay/ebpf-wire-to-code-tracer/tree/main/backlog/drafts)

#### 27. [troubleshooting](https://github.com/coralstay/troubleshooting) · CLI: `troubleshooting-1/secretive_repro.py`, `framing_demo` *(C 릴레이)*
- **위계 · 종속**: `4계층 독립 장애 재현 아카이브 (루트)` · ← **`03 upkeep`**(Secretive/OpenSSH) 등 실전 장애 사례 수집 ➔ 근본 원인(RCA)과 재현 코드를 1·3계층 설계·가드로 환류
- **설계 배경**: 실전 런타임 장애 발생 시 추측을 배제하고 업스트림 원전 코드 대조와 결정론적 최소 재현 코드로 붕괴 조건 규명
- **핵심 책임**: 장애별 RCA(근본 원인 분석서)와 100% 재현·복구 바이너리 보관 (사례 #1: OpenSSH·Secretive 원전 대조로 `SOCK_STREAM` 4B `short read` 붕괴 조건 `0/5 -> 5/5` 재현 및 C 프레임 재조립 실증)
- **참조 · 트리거**: 장애 증상 로그, 업스트림 C/Swift 소스, 분할 바이트 스트림
- **산출물**: 결정론적 장애 재현 스크립트, C 프레임 재조립 릴레이(`framing_demo.c`), RCA 리포트
- **To-do (`P0·P1·P2`)**: [`backlog/drafts/`](https://github.com/coralstay/troubleshooting/tree/main/backlog/drafts)

#### 28. [central-docs-collector](https://github.com/coralstay/central-docs-collector) · CLI: `central-docs` *(`--git-snapshot` · `--git-push` · `--test` · `-f`)*
- **위계 · 종속**: `4계층 수집·정화 파이프라인 (dev-tools/)` · ← **`01~27`** 전 저장소 문서·`Backlog.md`·Git 로그·프롬프트 수집 (`02 bin`에 `central-docs` 등록) ➔ **`29 central-docs`** 발행·갱신
- **설계 배경**: 로컬 세션 만료(30일)로 휘발되는 프롬프트와 백로그 의사결정·커밋 이력을 민감정보 노출 없이 영구 수집
- **핵심 책임**: 4대 AI 클라이언트 세션 로그 Append-only 병합, 다계층 PII·시크릿·저작권 정화 파이프라인, 권한·맥락 5계층(시스템 정책~실행 결과) 분류 및 수동 온디맨드 스냅샷 발행 *(알림 기본 OFF)*
- **참조 · 트리거**: 전 저장소 문서·`Backlog.md` 아티팩트·Git 로그 및 로컬 에이전트 트랜스크립트
- **산출물**: 정화 완료된 공개 중앙 아카이브([`central-docs`](https://github.com/coralstay/central-docs)) 스냅샷 및 수집 커버리지 감사표
- **To-do (`P0·P1·P2`)**: [`PROJECT_LIMITS_AND_IDEAS.md #28-central-docs-collector`](https://github.com/coralstay/github-gardenning/blob/main/PROJECT_LIMITS_AND_IDEAS.md#28-central-docs-collector)

#### └─▶ 29. [central-docs](https://github.com/coralstay/central-docs) · `[28 발행 Record]` · *(`central-docs` CLI가 발행·검증)*
- **위계 · 종속**: `4계층 공개 발행 Record (28 central-docs-collector 발행)` · ← **`28 central-docs-collector`** 수동 스냅샷 발행 ➔ **`30 github-gardenning`** 분석 입력 및 외부 공개 Record 호스팅
- **설계 배경**: 참조 문헌·자연어 프롬프트·아키텍처 결정이 시스템 변화로 이어진 전 과정을 외부 검증 가능한 공개 Record로 제공
- **핵심 책임**: 설계·태스크·규칙 자산(5단계 맥락 계층), 정화 프롬프트 Record, `234`건(`111,056p`) 보유 도서·논문 전수 판권지 Vision OCR(`206권`)·`ISBN-13`(`211권` 체크섬 100%)·`DOI`/`arXiv`(`13편`) 및 구매·소장 추정 구간(전자책 열람증빙 `42건` 포함) Record 호스팅
- **참조 · 트리거**: `central-docs-collector` 정화 파이프라인 출력 및 전수 재검증 서지 메타데이터
- **산출물**: 저장소별 `by-repo/`, 계층별 `prompt-hierarchy/`, [`ALL_PROMPTS_TIMELINE.md`](https://github.com/coralstay/central-docs/blob/main/prompt__EXTRACTED__ALL_PROMPTS_TIMELINE.md), [`verified-library-catalog.md`](https://github.com/coralstay/central-docs/blob/main/references/verified-library-catalog.md)
- **To-do (`P0·P1·P2`)**: [`PROJECT_LIMITS_AND_IDEAS.md #29-central-docs`](https://github.com/coralstay/github-gardenning/blob/main/PROJECT_LIMITS_AND_IDEAS.md#29-central-docs)

#### 30. [github-gardenning](https://github.com/coralstay/github-gardenning) · CLI: `python3 -m metrics` *(3×3·질 지표 계산기 + `trace_dashboard.html` 뷰어)*
- **위계 · 종속**: `4계층 분석·역추적 저장소` · ← **`29 central-docs`** 및 전 저장소 소스·커밋 참조 ➔ **`04 coralstay`** 프로필 설계 반영 및 한계 Record(`PROJECT_LIMITS_AND_IDEAS.md`) ➔ 각 저장소 `backlog/drafts/` 승격
- **설계 배경**: 자연어 프롬프트 코퍼스와 실제 코드 커밋·게이트 구현체 간의 인과 매핑 및 아키텍처 역추적 분석
- **핵심 책임**: 전체 워크스페이스 토폴로지 맵(`maps/00~06`), 프롬프트 의도별 코드 결정·붕괴 방어 매핑(`prompt-methods/01~09`), 프로필 엔트리포인트 설계 원본 및 한계 Record 관리
- **참조 · 트리거**: 전 저장소 소스 트리·커밋 히스토리·프롬프트 코퍼스 및 서지 Record
- **산출물**: 9편의 프롬프트-코드 프로비넌스 분석 보고서 및 워크스페이스 종합 아키텍처 맵
- **To-do (`P0·P1·P2`)**: [`PROJECT_LIMITS_AND_IDEAS.md #30-github-gardenning`](https://github.com/coralstay/github-gardenning/blob/main/PROJECT_LIMITS_AND_IDEAS.md#30-github-gardenning)

</details>

> **구 이력 보관 조직**: 재초기화 이전의 초기 실험 커밋·PR·이슈 원형(18개 저장소)은 읽기 전용 보관 조직 **[coralstay-archive](https://github.com/coralstay-archive)** 에 전부 공개(`Public · Archived`)되어 있습니다.

---

## 2. 우선순위 기준 (`P0·P1·P2`) · 앞으로 할 일 · 아키텍처 분기점 · 한계 Record

> [!IMPORTANT]
> **공학 표준 문서는 참고용(Reference)일 뿐이며, 작성자는 닐 포드(Neal Ford)와 마틴 파울러(Martin Fowler)의 아키텍처 정의를 따릅니다.** *(바꾸기 어려운 중요한 결정들 · 모든 아키텍처 결정은 트레이드오프 · How보다 Why · 피트니스 함수 기반 진화적 아키텍처 — [Martin Fowler](https://martinfowler.com/architecture/) · [Fundamentals of Software Architecture](https://fundamentalsofsoftwarearchitecture.com/) · [Evolutionary Architecture](https://evolutionaryarchitecture.com/))*

상세한 로드맵, `Why · How · Verify · Limit` 설계 분기점 비교, 저장소별 한계·아이디어와 `P0 · P1 · P2` 우선순위 판정 기준은 아래 전담 Record 문서에서 관리하며, 실제 착수 시점에 대상 저장소의 `backlog/drafts/`로 승격합니다 *(GitHub Issues는 외부 문의·제보 창구로만 사용합니다)*.

| 구분 | 전담 Record 문서 | 다루는 내용 |
| :--- | :--- | :--- |
| **`P0 · P1 · P2` 우선순위 기준** | [`requirements-engineering` · `P0/P1/P2` 판정 기준표](https://github.com/coralstay/requirements-engineering/blob/main/docs/01-p1-lifecycle-gore-prioritization-and-traceability.md#3-우선순위-결정-p0--p1--p2-triage--정량-산정--wiegers--beatty-2013) · [전체 체계 요약](https://github.com/coralstay/requirements-engineering#2-p0--p1--p2-요구사항-공학-체계-요약) | `P0`(필수 불변식·결함 차단) · `P1`(핵심 운영·가독성) · `P2`(확장·실험) 결정론적 분류 기준 및 Wiegers 트리아지 |
| **통합 할 일 · 아키텍처 분기점 · 한계 Record** | [`github-gardenning/PROJECT_LIMITS_AND_IDEAS.md`](https://github.com/coralstay/github-gardenning/blob/main/PROJECT_LIMITS_AND_IDEAS.md) | `3×3` 매트릭스·논문 근거([`ref/`](https://github.com/coralstay/github-gardenning/blob/main/ref/README.md)) · 3대 지표 계산식(`git log`·`Q_fix`·Claude 훅·`eBPF` 미연결) · **횡단**(3대 표준·4대 분기점) · **종단**(30개 저장소 `[P0/P1/P2]`) 통합 정본(SSOT) |

---

## 3. 로컬 워크스페이스 디렉터리 구조 (`~/githubs`)

로컬 루트(`~/githubs`)는 단일 `PATH` 진입점 저장소([`bin/`](https://github.com/coralstay/bin) 51종 CLI: 자체 도구 12종 + `Backlog.md` 등 오픈소스 39종)와 포크 없는 오프라인 오픈소스 번들 보관소(`opensource/` 46종, `Backlog.md`·`ruff`·`googletest`·`shellspec` 등 포함)로 묶여 재현됩니다.

```text
~/githubs/
├── .github-profile/             # [04] GitHub 프로필 대문 (루트 README.md 심링크 원본 + 자체 SVG 배지)
├── bin/                         # [02] 통합 실행 CLI 심링크 저장소 51종 (자체 도구 12종 + @oss 오픈소스 39종)
├── coralstay-software-factory/  # [19~22] Agent OS 상위 SDD 설계 + components/ 3개 태스크 실행·훅·커밋 추적 저장소
├── dev-tools/                   # [01, 15~18, 23, 26, 28] 툴체인 · 요구공학 · 3대 공학 표준 · CLI 감사 · eBPF · 에디터 · 헤더 · 수집기
├── freeride/                    # [05~14] 텍스트 기반 파일의 실행 코드화 루트 + doctree + 독립 저장소 8종 + 스캐폴딩 9종
├── media-orchestrator/          # [25] Python FastAPI 게이트웨이 <-> Protobuf/gRPC <-> Go 워커 폴리글랏 스켈레톤
├── opensource/                  # 46종 외부 오픈소스 Git Bundle (.bundle + 태그별 워크트리, Fork 0개)
├── toy-project/                 # [24] 풀스택 · 리눅스 VM · 클라우드 경계 검증 타겟
├── troubleshooting/             # [27] 실전 장애 붕괴 조건 규명 · 100% 재현 코드 아카이브
└── upkeep/                      # [03] 하드웨어 서명 신원 분리 · 저장소 운영 가드 (비공개 저장소)
```

*(공개 발행 Record `[29] central-docs`와 분석·한계 Record `[30] github-gardenning`은 `~/githubs` 외부 형제 저장소로 분리되어 있습니다.)*
