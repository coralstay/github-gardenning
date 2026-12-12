# 01. coralstay-software-factory (Sigkill Foundry) 구조 및 파일 역할 맵

- **작성일**: `2026-11-22`
- **상위 인덱스**: [`../README.md`](../README.md)
- **대상 저장소 (100% Read-Only)**:
  1. [`~/githubs/coralstay-software-factory`](file:///Users/coralstay/githubs/coralstay-software-factory) *(상위 설계 저장소)*
  2. [`~/githubs/coralstay-software-factory/components/claude-code-agile-hooks`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks) *(규율·게이트·관측 레이어)*
  3. [`~/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool) *(커밋 포맷·귀속 트레일러 레이어)*
  4. [`~/githubs/coralstay-software-factory/components/agent-orchestrator`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator) *(JVM 역할 에이전트 오케스트레이터)*
- **조사 원칙**: 모든 디렉터리 트리·말단 파일의 역할·동작·입력·출력은 실제 소스 코드·문서·Git 메타데이터를 읽기 전용으로 직접 확인해 작성했습니다(추정 없음). 트리에서는 `.git`, `.gradle`, `build`, `__pycache__`, `.pytest_cache`, `.ruff_cache`, `.venv`, `.DS_Store`, `.opensource` 내부 업스트림 파일만 제외하고 모든 실물 디렉터리와 말단 파일을 100% 전수 반영했습니다.

---

## 1. 4개 저장소 관계도 및 종합 요약

**Sigkill Foundry**는 소프트웨어 태스크를 `backlog.md` 계층(마일스톤 → 태스크 → AC)으로 분해하고, 태스크마다 역할형 에이전트(Implementer · Reviewer · Verifier · Logger)를 독립 프로세스로 스폰·회수(`SIGTERM → SIGKILL`)하는 소프트웨어 공장입니다. 상위 설계 저장소 아래 `components/` 디렉터리(`.gitignore` 처리)에 3개의 독립 Git 저장소가 컴포넌트 구현으로 배치됩니다.

```mermaid
flowchart LR
    subgraph ROOT["coralstay-software-factory (상위 SDD 설계)"]
        R_DESIGN["design/ (5문서 SDD · 9개 다이어그램)"]
        R_BL["backlog/ (TASK-5~24 · decision-1~3)"]
    end

    subgraph COMP["components/ (3개 독립 Git 저장소)"]
        AO["agent-orchestrator\n(Java 25 / Gradle 9.4.1)\n역할 에이전트 스폰 · 회수"]
        HOOKS["claude-code-agile-hooks\n(Python 3 · 39개 독립 훅)\n절차 강제 · 안전 게이트 · 관측"]
        GCT["coding-agent-git-commit-tool\n(POSIX sh + Python 3)\n커밋 형식 검증 · 출처 트레일러"]
    end

    subgraph BIN["~/githubs/bin/ (전역 CLI 심볼릭 링크)"]
        B_DIA["build-diagrams"]
        B_AO["agent-orchestrator"]
        B_HI["agile-hooks-install"]
        B_WO["work-order"]
        B_GCT["git-commit-tool"]
    end

    subgraph EXT["외부 연동 도구"]
        BL["backlog CLI (Backlog.md)"]
        CLAUDE["claude -p (Claude Code CLI)"]
        SH["source-header (dev-tools)"]
        TOK["토큰 계량 컴포넌트 (분리 예정 · 미정)"]
    end

    R_DESIGN -- "장 대응표 전파\n(require_design_propagation)" --> AO
    R_DESIGN -- "장 대응표 전파" --> HOOKS
    R_DESIGN -- "장 대응표 전파" --> GCT

    AO -- "worktree 생성 후\nclaude -p 스폰" --> CLAUDE
    AO -- "task view --plain\n& git cherry" --> BL
    CLAUDE -- "Claude Code 훅 이벤트\n(~/.claude/settings.json)" --> HOOKS
    CLAUDE -- "git commit 시\n.githooks/ 디스패처" --> GCT
    GCT -- "pre-commit.d/\n20-source-header" --> SH
    HOOKS -- "backlog CLI 호출\n& 카드 검사" --> BL
    GCT -. "decision-31 분리" .-> TOK

    B_DIA --> R_DESIGN
    B_AO --> AO
    B_HI --> HOOKS
    B_WO --> HOOKS
    B_GCT --> GCT
```

### 4개 저장소 메타데이터 요약

| 저장소 | 원격 (`origin`) | 브랜치 / 최신 커밋 (총 커밋) | 주 언어·스택 | 핵심 역할 | 핵심 파일 수 | 연결 `~/githubs/bin/*` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| [`coralstay-software-factory`](file:///Users/coralstay/githubs/coralstay-software-factory) | `coralstay/coralstay-software-factory` | `main` / `62f9f2f` (`2026-11-18`, 30건) | Markdown, Graphviz DOT, Mermaid, Python 3 | Sigkill Foundry 최상위 5문서 SDD 설계 및 다이어그램 원본 | 루트 6, `design/` 47(문서 26·빌드 1·다이어그램/공통 20), `backlog/` 카드 20·결정 3 | `build-diagrams` |
| [`claude-code-agile-hooks`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks) | `coralstay/claude-code-agile-hooks` | `main` / `5a13b3c` (`2026-11-22`, 102건) | Python 3(표준 라이브러리), Bash, pytest(100% 분기 커버리지) | Claude Code 11개 이벤트에 거는 39개 독립 훅(절차·안전·관측) 및 `work-order` 생성기 | 루트/CI/OSS 22, 훅 39, 훅 테스트 47, 공통 2(`conftest.py`, `workflow_guide.md`), `scripts/` 4, `design/` 28, `backlog/` 태스크 77·결정 15 | `agile-hooks-install`, `work-order` |
| [`coding-agent-git-commit-tool`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool) | `coralstay/coding-agent-git-commit-tool` | `main` / `ae19b22` (`2026-11-12`, 21건) | POSIX sh, Python 3(표준 라이브러리), unittest | `.githooks/` 공용 디스패처 + `prepare-commit-msg` 단일 커밋 형식 검증·AI 귀속 트레일러 부착 | 루트/CI/OSS 14, `githooks/` 4, `hooks/` 3, `template/hooks/` 3, `tests/` 23, `design/` 28, `backlog/` 태스크 147·결정 32 | `git-commit-tool` |
| [`agent-orchestrator`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator) | `coralstay/agent-orchestrator` | `main` / `661580f` (`2026-11-18`, 21건) | Java 25(Temurin), Gradle 9.4.1, JUnit 5, JaCoCo 0.8.16(100% line·branch) | `run <taskId>` 단발 CLI 오케스트레이터(worktree 격리·`claude -p` 스폰·세션 회수·브랜치 상태 판정) | 루트/wrapper/script 15, `src/main/java` 10(구현 6·스텁 4), `src/test/java` 22, `src/test/resources` 6, `design/` 28, `backlog/` 태스크 33·결정 14 | `agent-orchestrator` |

### 전역 `~/githubs/bin/*` CLI 심볼릭 링크 매핑

| 경로 | 대상 파일 | 역할 | 동작 | 입력 | 출력 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [`~/githubs/bin/build-diagrams`](file:///Users/coralstay/githubs/bin/build-diagrams) | [`design/build-diagrams.py`](file:///Users/coralstay/githubs/coralstay-software-factory/design/build-diagrams.py) | 상위 설계 다이어그램 SVG 일괄 빌드 | `dot`/`mermaid-cli` 렌더 + CSS 변수 토큰화 + 다크/라이트 `<style>` 삽입 | CLI `[-h\|--help]`, `design/diagrams/*.{dot,mmd}`, `mermaid-theme.json` | `design/diagrams/*.svg`, 바이트 수 로그(stdout), 실패 시 non-zero 종료 |
| [`~/githubs/bin/agile-hooks-install`](file:///Users/coralstay/githubs/bin/agile-hooks-install) | [`components/claude-code-agile-hooks/install.sh`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/install.sh) | Claude Code 애자일 훅 전역 설치·병합 | 훅·테스트·`workflow_guide.md`·`work_order.py` 복사 및 `~/.claude/settings.json` 가산 병합 | CLI `[-h\|--help]`, 저장소 `hooks/*`, `scripts/*`, `settings.hooks.json`, 기존 `~/.claude/settings.json` | `~/.claude/hooks/claude-code-agile-hooks/*`, 갱신된 `settings.json` + `.bak.<ts>`, 안내(stdout) |
| [`~/githubs/bin/work-order`](file:///Users/coralstay/githubs/bin/work-order) | [`components/claude-code-agile-hooks/scripts/work_order.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/scripts/work_order.py) | 미완료 백로그 태스크 위상 정렬(Kahn) 작업 순서 생성 | 프런트매터 `dependencies` 파싱·위상 정렬·SHA-256 신선도 해시 기록 | CLI `[project_dir]`(생략 시 `$PWD`), `backlog/config.yml`, `backlog/tasks/*.md` | `backlog/work-order.md`, 작성 경로(stdout), exit `0`/`1`(순환·비백로그)/`2`(인자 오류) |
| [`~/githubs/bin/git-commit-tool`](file:///Users/coralstay/githubs/bin/git-commit-tool) | [`components/coding-agent-git-commit-tool/install.sh`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/install.sh) | 대상 저장소 `.githooks/` 설치·마이그레이션 및 플러그인 훅 실행 진입점 | `install`/`migrate`로 `.githooks/` 복사·git config 설정, `hook prepare-commit-msg` 시 본체 훅 `exec` | `install\|migrate [--plugins ...] [target]` 또는 `hook prepare-commit-msg <msgfile> [src] [ref]` | `<target>/.githooks/*`, `core.hooksPath=.githooks`·`commit.template`, 또는 `hooks/prepare-commit-msg` 결과 |
| [`~/githubs/bin/agent-orchestrator`](file:///Users/coralstay/githubs/bin/agent-orchestrator) | [`components/agent-orchestrator/build/install/agent-orchestrator/bin/agent-orchestrator`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/build/install/agent-orchestrator/bin/agent-orchestrator) | Gradle `installDist` JVM 오케스트레이터 실행기 *(2026-11-17 실물 존재 확인)* | `Main` 진입 → `RunCommand` 실행(워크트리·`claude -p` 스폰·회수·판정) | `run <taskId>` 또는 `-h\|--help`, env `ORCHESTRATOR_MAX_BUDGET_USD`, `ORCHESTRATOR_TIMEOUT_MINUTES`, `$PWD` git 저장소 | 에이전트 stdout/stderr + 판정 리포트, `task/<id>` 브랜치/워크트리, exit `0`/`1`/`2`/`3` |

---

## 2. `coralstay-software-factory` (상위 설계 저장소)

### 2.1 개요
- **경로**: [`~/githubs/coralstay-software-factory`](file:///Users/coralstay/githubs/coralstay-software-factory)
- **목적**: 구현 코드 없이 Sigkill Foundry 전체의 <strong>단일 설계 원본(SSOT)</strong>만 보관하는 스펙 주도 개발(SDD) 저장소입니다. 5문서 체계(`1-제안서` → `2-요구사항-명세서` → `3-아키텍처-설계서` → `4-구현-계획서` → `5-구현-결과-보고서`)와 Graphviz DOT/Mermaid 다이어그램 소스를 관리하며, `design/00-문서-정보.md`의 **장 대응표**를 통해 하위 컴포넌트 저장소로의 설계 전파 규칙(`require_design_propagation.py`)을 구동합니다.
- **라이선스**: GNU AGPL-3.0-only ([`LICENSE`](file:///Users/coralstay/githubs/coralstay-software-factory/LICENSE), 단독 저작권자 듀얼 라이선스 가능).
- **특징**: 루트에 `.tool-versions`, `.opensource/`, `.github/`는 두지 않고, `components/`는 `.gitignore`로 분리해 각 컴포넌트를 독립 저장소로 운용합니다.

### 2.2 전체 디렉터리 트리 (최하단 말단 파일 전수)

```text
coralstay-software-factory/
├── .claude-code-agile-hooks.json
├── .gitignore
├── .mailmap
├── .source-header.json
├── LICENSE
├── README.md
├── components/                                    # .gitignore 대상 (3개 독립 Git 저장소 마운트 위치)
│   ├── agent-orchestrator/                        # → 섹션 5 참조
│   ├── claude-code-agile-hooks/                   # → 섹션 3 참조
│   └── coding-agent-git-commit-tool/              # → 섹션 4 참조
├── design/
│   ├── README.md
│   ├── 00-문서-정보.md
│   ├── build-diagrams.py
│   ├── 부록-용어집.md
│   ├── 부록-참고-문헌.md
│   ├── 1-제안서/
│   │   ├── 01-배경과-문제.md
│   │   ├── 02-원칙.md
│   │   ├── 03-목표와-범위.md
│   │   └── 04-기대-효과와-리스크.md
│   ├── 2-요구사항-명세서/
│   │   ├── 01-이해관계자와-운영-환경.md
│   │   ├── 02-도메인-모델.md
│   │   ├── 03-기능-요구사항.md
│   │   └── 04-품질-요구사항.md
│   ├── 3-아키텍처-설계서/
│   │   ├── 01-시스템-구성.md
│   │   ├── 02-동작-명세.md
│   │   ├── 03-컴포넌트-명세.md
│   │   ├── 04-인터페이스-계약.md
│   │   └── 05-설계-결정.md
│   ├── 4-구현-계획서/
│   │   ├── 01-마일스톤과-작업-분해.md
│   │   ├── 02-수용-기준과-검증.md
│   │   └── 03-미결-사항.md
│   ├── 5-구현-결과-보고서/
│   │   ├── 01-산출물.md
│   │   ├── 02-수용-기준-판정.md
│   │   ├── 03-계획-대비-편차.md
│   │   └── 04-후속-과제.md
│   ├── diagrams/
│   │   ├── _common.gv
│   │   ├── mermaid-theme.json
│   │   ├── 01-hierarchy.dot
│   │   ├── 01-hierarchy.svg
│   │   ├── 02-bootstrap.dot
│   │   ├── 02-bootstrap.svg
│   │   ├── 03-backlogging.dot
│   │   ├── 03-backlogging.svg
│   │   ├── 04-scope-reentry.dot
│   │   ├── 04-scope-reentry.svg
│   │   ├── 05-seq-par.dot
│   │   ├── 05-seq-par.svg
│   │   ├── 06-phase-c.dot
│   │   ├── 06-phase-c.svg
│   │   ├── 07-task-sequence.mmd
│   │   ├── 07-task-sequence.svg
│   │   ├── 08-agent-attach.dot
│   │   ├── 08-agent-attach.svg
│   │   ├── 09-orchestrator.dot
│   │   └── 09-orchestrator.svg
│   └── 참고-노트/
│       ├── README.md
│       └── 54-2512.08296.md
└── backlog/
    ├── .locks/                                    # 빈 디렉터리 (Backlog.md 런타임 락)
    ├── config.yml
    ├── work-order.md
    ├── archive/
    │   ├── drafts/                                # 0개
    │   ├── milestones/                            # 0개
    │   └── tasks/                                 # 0개
    ├── completed/                                 # 0개
    ├── decisions/                                 # 3개 (전수)
    │   ├── decision-1 - Plan-Review-Go의-go는-사람이-직접-남기는-서명-커밋Go-태스크-ID-으로-기록하고-훅은-그-커밋을-확인한다.md
    │   ├── decision-2 - decision-1-대체-계획-승인구-go은-사람-키로-서명한-빈-커밋-Plan-Approved-ID-승인-게이트는-서명자가-humanSigners에-있을-때만-통과claude-code-agile-hooks-decision-14.md
    │   └── decision-3 - decision-2의-착수-시점-대체-착수는-미병합-task-ID-브랜치의-존재이고-계획-승인-게이트와-작업-순서-검사는-그-브랜치-생성-·-전환-때-훅이-한다In-Progress-전환은-기록.-오케스트레이터-배정-조건은-isReady-∧-To-Do-∧-브랜치-없음.md
    ├── docs/                                      # 0개
    ├── drafts/                                    # 0개
    ├── milestones/                                # 0개
    └── tasks/                                     # 20개 전수 (task-5 ~ task-24: Done 17, In Progress 1, To Do 2)
        ├── task-5 - 설계서를-제안서·요구사항-명세서·아키텍처-설계서·구현-계획서·구현-결과-보고서-5문서-체계로-재편.md
        ├── task-6 - 문서의-부품-용어를-컴포넌트로-바꾼다.md
        ├── task-7 - README-라이선스-절에-AGPL-3.0-원문-링크-추가.md
        ├── task-8 - claude-rails-언급을-interlock으로-바꾸기.md
        ├── task-9 - 루트-문서를-Sigkill-Foundry-설계-문서로-통합하고-원본-삭제.md
        ├── task-10 - 정책을-자바-코드로-AllocationPolicy-클래스-Dpolicy.class-ServiceLoader.md
        ├── task-11 - 설계-문서의-원본을-design-하나로-Claude-앱-편집-원본-폐지.md
        ├── task-12 - 테스트-먼저AC-단위-TDD-비즈니스-규칙-설계-결정과-정책-폴백-삭제.md
        ├── task-13 - 프로젝트-설정-testFirst를-설계-문서에-반영.md
        ├── task-14 - coding-agent-git-commit-tool을-포맷-레이어로-토큰-계량을-별도-컴포넌트로-설계-문서에-반영.md
        ├── task-15 - 구현-계획-필수-·-단계별-커밋-·-작업-순서-·-커버리지-100-·-테스트-파일-구조를-설계-문서에-반영.md
        ├── task-16 - 설계-문서-계층의-이유와-최상위-→-컴포넌트-전파-규칙을-최상위-문서에-넣는다.md
        ├── task-17 - go-서명-커밋의-서명-키-전제를-설계-문서에서-삭제한다.md
        ├── task-18 - go-용어를-계획-승인으로-바꾸고-hooks-구현TASK-58-~-63에서-정해진-미정-항목을-설계-문서에-반영한다.md
        ├── task-19 - 충돌-결정-A1~A6-·-C2를-설계-문서에-반영한다착수-task-브랜치-승인-·-작업-순서-게이트-시점-수동-DoD-커밋-메시지-태스크-ID.md
        ├── task-20 - coding-agent-git-commit-tool-서술을-코드에-맞춘다AI-Agent-트레일러-·-훅-하나-·-형식-규칙.md
        ├── task-21 - agent-orchestrator-서술을-코드에-맞춘다완료-기록-·-회수-·-배정-조건-·-plain-판독-·-구성-표.md
        ├── task-22 - claude-code-agile-hooks-서술을-코드에-맞춘다구현-요구사항-범위-·-설정-키-·-검사-시점-·-요구사항-한계.md
        ├── task-23 - source-header-적용-coralstay-software-factory.md
        └── task-24 - 참고-문헌-54-에이전트-스케일링-논문을-들이고-읽기-노트-디렉터리design-참고-노트-를-만든다.md
```

### 2.3 디렉터리 및 말단 파일별 역할·동작·입출력

#### 루트 설정 및 문서 (6개 전수)

| 경로 | 역할 | 동작 | 입력 | 출력 |
| :--- | :--- | :--- | :--- | :--- |
| [`.claude-code-agile-hooks.json`](file:///Users/coralstay/githubs/coralstay-software-factory/.claude-code-agile-hooks.json) | 프로젝트 훅 설정 파일 | `claude-code-agile-hooks`가 저장소 루트에서 읽어 설정 참조(`"humanSigners": ["human"]`만 정의, `testCommand`/`coverageCommand` 없음) | JSON 텍스트(사람이 관리) | 훅 판정 설정(단, TASK-72 이후 `humanSigners`는 비사용 안내만 유발) |
| [`.gitignore`](file:///Users/coralstay/githubs/coralstay-software-factory/.gitignore) | Git 추적 제외 규칙 | `components/`와 `.DS_Store`를 상위 저장소 추적에서 제외 | Git 워킹트리 경로 | 독립 컴포넌트 저장소 격리 |
| [`.mailmap`](file:///Users/coralstay/githubs/coralstay-software-factory/.mailmap) | Git 작성자 신원 정규화 파일 | 2026-11-06 새 출발 이후 주석만 남긴 빈 매핑 유지 | `git log`/`shortlog` 커밋 저자 정보 | 정규화된 작성자 표시(현재 변환 없음) |
| [`.source-header.json`](file:///Users/coralstay/githubs/coralstay-software-factory/.source-header.json) | `source-header` 검사 범위 설정 | `**` 포함, `README.md`/`CHANGELOG.md`/`backlog/**`/`.opensource/**`/`contents/**`/`content_data/**`/`components/**` 제외 | `source-header` CLI 실행 | 소스 헤더 검사 대상/제외 파일 목록 |
| [`LICENSE`](file:///Users/coralstay/githubs/coralstay-software-factory/LICENSE) | 라이선스 전문 | 저장소 전체(문서·아티팩트 포함)에 적용되는 GNU AGPL-3.0-only 법적 조건 명시 | 없음(정적 법률 문서) | 라이선스 권리·의무 고지 |
| [`README.md`](file:///Users/coralstay/githubs/coralstay-software-factory/README.md) | 저장소 대문 문서 | Sigkill Foundry 개념, `design/` 목차 링크, 5개 컴포넌트(토큰 계량 미정·backlog.md 포함) 표, 듀얼 라이선스 안내, 영문 요약 제공 | 사람/에이전트 열람 | 프로젝트 개요 및 컴포넌트 링크 허브 |
| [`components/`](file:///Users/coralstay/githubs/coralstay-software-factory/components) | 하위 컴포넌트 저장소 마운트 디렉터리 | `.gitignore` 처리되며, 최상위 설계의 `장 대응표` 전파 검사(`require_design_propagation.py`)가 하위 3개 독립 저장소를 찾는 기준 경로 | `git log --all` 전파 검사 | 컴포넌트별 전파 커밋 증거 조회 대상 |

#### `design/` 설계 문서 체계 (26개 마크다운 전수)

| 경로 | 역할 | 동작 | 입력 | 출력 |
| :--- | :--- | :--- | :--- | :--- |
| [`design/`](file:///Users/coralstay/githubs/coralstay-software-factory/design) | SDD 설계 문서 루트 | 5문서·부록·참고노트·다이어그램 원본 보관 | 설계 수정 커밋 | 최상위 설계 원본(SSOT) |
| [`design/README.md`](file:///Users/coralstay/githubs/coralstay-software-factory/design/README.md) | 설계 문서 목차 | 5개 문서의 질문 매핑과 0~5장·부록별 상태(`초안`/`작성 전`) 색인 제공 | 독자 탐색 | 장별 내비게이션 |
| [`design/00-문서-정보.md`](file:///Users/coralstay/githubs/coralstay-software-factory/design/00-문서-정보.md) | 문서 규약 및 장 대응표(기계 판독 대상) | SDD 성격, 규범 용어, 요구사항 ID 규칙, `## 문서 계층 > ### 장 대응표` 정의 | 설계 변경 및 `require_design_propagation.py` 파싱 | 컴포넌트별 설계 전파 매핑 테이블(기계 검증 입력) |
| [`design/1-제안서/`](file:///Users/coralstay/githubs/coralstay-software-factory/design/1-제안서) | 1. 프로젝트 제안서 디렉터리 | "왜 만들고 어디까지 하는가"를 4개 장으로 기술 | 설계 의도 | 제안서 4개 장 |
| [`design/1-제안서/01-배경과-문제.md`](file:///Users/coralstay/githubs/coralstay-software-factory/design/1-제안서/01-배경과-문제.md) | 제안서 1.01 — 배경과 문제 (119L) | Sigkill Foundry의 정의와 출발 질문(왜·언제·어떻게·얼마나) 정리 | 문제 의식 | 배경·문제 정의서 |
| [`design/1-제안서/02-원칙.md`](file:///Users/coralstay/githubs/coralstay-software-factory/design/1-제안서/02-원칙.md) | 제안서 1.02 — 불변 원칙 (91L) | 자동화가 아닌 "판단의 독립성(컨텍스트 격리)" 등 모든 요구사항이 따를 불변 원칙 명시 | 설계 철학 | 하위 컴포넌트가 상속하는 불변 원칙 |
| [`design/1-제안서/03-목표와-범위.md`](file:///Users/coralstay/githubs/coralstay-software-factory/design/1-제안서/03-목표와-범위.md) | 제안서 1.03 — 목표와 범위 (100L) | 공장 시스템의 목표와 비목표(범위 밖) 경계 정의 | 요구 범위 | 목표/비목표 경계 명세 |
| [`design/1-제안서/04-기대-효과와-리스크.md`](file:///Users/coralstay/githubs/coralstay-software-factory/design/1-제안서/04-기대-효과와-리스크.md) | 제안서 1.04 — 기대 효과와 리스크 (78L) | 측정으로 검증할 기대 효과 가설과 미확정 판단 기준·난이도 리스크 정리 | 가설·위험 요인 | 리스크·검증 가설 목록 |
| [`design/2-요구사항-명세서/`](file:///Users/coralstay/githubs/coralstay-software-factory/design/2-요구사항-명세서) | 2. 요구사항 명세서 디렉터리 | "무엇을 만족해야 하는가"를 4개 장으로 기술 | 제안서 원칙·범위 | 요구사항 ID 체계 |
| [`design/2-요구사항-명세서/01-이해관계자와-운영-환경.md`](file:///Users/coralstay/githubs/coralstay-software-factory/design/2-요구사항-명세서/01-이해관계자와-운영-환경.md) | 요구사항 2.01 — 이해관계자·운영 환경 (87L) | 사람의 개입 지점 3곳, 4개 에이전트 역할, 단일 JVM 호스트 환경 정의 | 운영 전제 | 이해관계자·역할·환경 명세 |
| [`design/2-요구사항-명세서/02-도메인-모델.md`](file:///Users/coralstay/githubs/coralstay-software-factory/design/2-요구사항-명세서/02-도메인-모델.md) | 요구사항 2.02 — 도메인 모델 (206L) | `backlog.md` 계층(태스크=파일, AC=함수, 커밋=함수)과 카드 구성 정의(`01-hierarchy.svg` 참조) | 백로그 모델 | 도메인 엔티티·상태 계약 |
| [`design/2-요구사항-명세서/03-기능-요구사항.md`](file:///Users/coralstay/githubs/coralstay-software-factory/design/2-요구사항-명세서/03-기능-요구사항.md) | 요구사항 2.03 — 기능 요구사항 (143L) | `ORC`·`RAIL`·커밋 포맷·토큰 계량·`BL` 영역별 기능 요구사항 ID 부여 | 도메인 모델 | 추적 가능한 기능 요구사항 명세 |
| [`design/2-요구사항-명세서/04-품질-요구사항.md`](file:///Users/coralstay/githubs/coralstay-software-factory/design/2-요구사항-명세서/04-품질-요구사항.md) | 요구사항 2.04 — 품질 요구사항 (81L) | 병렬의 두 층위, 그래프 폭 계측 정의, 토큰 기록 등 계측 가능 NFR 정의 | 운영 품질 목표 | 비기능 요구사항(NFR) |
| [`design/3-아키텍처-설계서/`](file:///Users/coralstay/githubs/coralstay-software-factory/design/3-아키텍처-설계서) | 3. 아키텍처 설계서 디렉터리 | "어떻게 구성되고 동작하는가"를 5개 장으로 기술 | 요구사항 명세 | 아키텍처·계약·ADR |
| [`design/3-아키텍처-설계서/01-시스템-구성.md`](file:///Users/coralstay/githubs/coralstay-software-factory/design/3-아키텍처-설계서/01-시스템-구성.md) | 아키텍처 3.01 — 시스템 구성 (108L) | 단일 JVM 오케스트레이터와 컴포넌트 배치·의존 방향 서술(`08-agent-attach.svg`, `09-orchestrator.svg`) | 기능·품질 요구사항 | 컴포넌트 지도 및 의존 규칙 |
| [`design/3-아키텍처-설계서/02-동작-명세.md`](file:///Users/coralstay/githubs/coralstay-software-factory/design/3-아키텍처-설계서/02-동작-명세.md) | 아키텍처 3.02 — 동작 명세 (176L) | Phase A(부트스트랩)·Phase B(백로깅)·Phase C(태스크 실행)와 범위 재진입 시퀀스 명세(`02~07` SVG) | 시스템 구성 | 단계별 실행 프로토콜 |
| [`design/3-아키텍처-설계서/03-컴포넌트-명세.md`](file:///Users/coralstay/githubs/coralstay-software-factory/design/3-아키텍처-설계서/03-컴포넌트-명세.md) | 아키텍처 3.03 — 컴포넌트 명세 (171L) | `§1 agent-orchestrator`·`claude-code-agile-hooks`·`coding-agent-git-commit-tool`·`backlog.md` 상세 명세 | 동작 명세 | 컴포넌트별 책임·구성 명세 |
| [`design/3-아키텍처-설계서/04-인터페이스-계약.md`](file:///Users/coralstay/githubs/coralstay-software-factory/design/3-아키텍처-설계서/04-인터페이스-계약.md) | 아키텍처 3.04 — 인터페이스 계약 (252L) | 태스크 카드·커밋 트레일러·판정 WAL 등 컴포넌트 간 텍스트 산출물 포맷 계약 | 컴포넌트 명세 | 크로스-컴포넌트 텍스트 인터페이스 스펙 |
| [`design/3-아키텍처-설계서/05-설계-결정.md`](file:///Users/coralstay/githubs/coralstay-software-factory/design/3-아키텍처-설계서/05-설계-결정.md) | 아키텍처 3.05 — 설계 결정 (245L) | 확정된 ADR 목록과 맥락·근거·기각한 대안 기록 | `backlog/decisions/` 및 구현 경험 | 통합 ADR 문서 |
| [`design/4-구현-계획서/`](file:///Users/coralstay/githubs/coralstay-software-factory/design/4-구현-계획서) | 4. 구현 계획서 디렉터리 | "어떤 순서로 만들고 무엇으로 판정하는가"를 3개 장으로 기술 | 아키텍처 설계 | 마일스톤·수용기준·미결사항 |
| [`design/4-구현-계획서/01-마일스톤과-작업-분해.md`](file:///Users/coralstay/githubs/coralstay-software-factory/design/4-구현-계획서/01-마일스톤과-작업-분해.md) | 계획 4.01 — 마일스톤과 작업 분해 (96L) | M1(walking skeleton)부터 M6까지의 마일스톤과 완료 조건 정의 | 아키텍처 | 단계별 구현 로드맵 |
| [`design/4-구현-계획서/02-수용-기준과-검증.md`](file:///Users/coralstay/githubs/coralstay-software-factory/design/4-구현-계획서/02-수용-기준과-검증.md) | 계획 4.02 — 수용 기준과 검증 (121L) | 요구사항 ↔ 수용 기준 매핑 및 검증 방법(테스트·실측·원문 대조) 정의 | 요구사항·마일스톤 | 검증 매트릭스 |
| [`design/4-구현-계획서/03-미결-사항.md`](file:///Users/coralstay/githubs/coralstay-software-factory/design/4-구현-계획서/03-미결-사항.md) | 계획 4.03 — 미결 사항 (176L) | 실측으로만 확정 가능한 `TBD Q-n`(Q-16 회수 유예, Q-17 자손 추적, Q-18 토큰 계량 등) 추적 | 미확정 쟁점 | 미결 질문 목록 |
| [`design/5-구현-결과-보고서/`](file:///Users/coralstay/githubs/coralstay-software-factory/design/5-구현-결과-보고서) | 5. 구현 결과 보고서 디렉터리 | 구현 완료 후 결과를 채울 4개 자리표시(placeholder) 장 보관 | 구현 산출물 | 결과 보고서 골격(전 장 `작성 전`) |
| [`design/5-구현-결과-보고서/01-산출물.md`](file:///Users/coralstay/githubs/coralstay-software-factory/design/5-구현-결과-보고서/01-산출물.md) | 보고 5.01 — 산출물 *(작성 전, 25L)* | 구현 산출물과 위치를 기록할 자리표시 | 완료된 컴포넌트 | 산출물 목록 템플릿 |
| [`design/5-구현-결과-보고서/02-수용-기준-판정.md`](file:///Users/coralstay/githubs/coralstay-software-factory/design/5-구현-결과-보고서/02-수용-기준-판정.md) | 보고 5.02 — 수용 기준 판정 *(작성 전, 26L)* | 요구사항·AC별 통과 여부와 증거를 기록할 자리표시 | 테스트·실측 증거 | 판정표 템플릿 |
| [`design/5-구현-결과-보고서/03-계획-대비-편차.md`](file:///Users/coralstay/githubs/coralstay-software-factory/design/5-구현-결과-보고서/03-계획-대비-편차.md) | 보고 5.03 — 계획 대비 편차 *(작성 전, 26L)* | 계획 대비 달라진 점과 사유를 기록할 자리표시 | 계획 vs 구현 차이 | 편차 기록 템플릿 |
| [`design/5-구현-결과-보고서/04-후속-과제.md`](file:///Users/coralstay/githubs/coralstay-software-factory/design/5-구현-결과-보고서/04-후속-과제.md) | 보고 5.04 — 후속 과제 *(작성 전, 25L)* | 다음 반복으로 넘길 과제를 기록할 자리표시 | 잔여 과제 | 후속 과제 템플릿 |
| [`design/부록-용어집.md`](file:///Users/coralstay/githubs/coralstay-software-factory/design/부록-용어집.md) | 부록 — 용어집 (167L) | 설계 문서 전반의 시스템·컴포넌트·도메인 용어 정의와 정의 장 매핑 | 전 문서 용어 | 표준 용어집 |
| [`design/부록-참고-문헌.md`](file:///Users/coralstay/githubs/coralstay-software-factory/design/부록-참고-문헌.md) | 부록 — 참고 문헌 (140L) | 설계 근거·비교 대상 논문/실사례 목록 및 인용 원칙 | 외부 연구·사례 | 번호 부여 참고 문헌(`#1`~`#54`) |
| [`design/참고-노트/`](file:///Users/coralstay/githubs/coralstay-software-factory/design/참고-노트) | 외부 문헌 읽기 노트 디렉터리 | `TASK-24`로 신설된 참고 문헌 요약·연결 노트 보관 | 참고 문헌 논문 | 문헌별 읽기 노트 |
| [`design/참고-노트/README.md`](file:///Users/coralstay/githubs/coralstay-software-factory/design/참고-노트/README.md) | 참고 노트 규약·색인 (28L) | 파일명 규칙(`<번호>-<식별자>.md`), 노트 형식, 저작권 원칙(자기 말 요약), 색인 제공 | 참고 노트 파일들 | 읽기 노트 가이드 |
| [`design/참고-노트/54-2512.08296.md`](file:///Users/coralstay/githubs/coralstay-software-factory/design/참고-노트/54-2512.08296.md) | 참고 문헌 `[54]` 읽기 노트 (75L) | Kim et al. *"Towards a Science of Scaling Agent Systems"* (arXiv `2512.08296` v3) 요약 및 Sigkill Foundry 설계 연결 | arXiv `2512.08296` v3 | 설계 근거 분석 노트 |

#### `design/build-diagrams.py` 및 `design/diagrams/` (21개 말단 파일 전수)

| 경로 | 역할 | 동작 | 입력 | 출력 |
| :--- | :--- | :--- | :--- | :--- |
| [`design/build-diagrams.py`](file:///Users/coralstay/githubs/coralstay-software-factory/design/build-diagrams.py) | 다이어그램 SVG 빌드 스크립트 (`bin/build-diagrams` 원본, 212L) | `diagrams/*.dot`은 `dot -Tsvg`, `*.mmd`는 `npx @mermaid-js/mermaid-cli@11`(로컬 Chrome)으로 렌더 후 센티넬 hex(`#f00001`~`#f00010`)를 CSS 변수(`var(--diagram-*)`)로 치환하고 라이트/다크 `@media` `<style>`과 `data-generated-by` 마커 주입. `mermaid-cli` 실패 시 기존 표지 SVG 유지 또는 원시 SVG 토큰화 폴백 | CLI `[-h\|--help]`, `design/diagrams/*.{dot,mmd}`, `mermaid-theme.json`, 외부 `dot`/`npx`/Chrome | `design/diagrams/*.svg` 덮어쓰기, 바이트 수 로그(stdout), 실패 시 `sys.exit` |
| [`design/diagrams/`](file:///Users/coralstay/githubs/coralstay-software-factory/design/diagrams) | 다이어그램 원본·생성물 디렉터리 | DOT/Mermaid 소스 9종과 테마 파일 2종, 빌드된 SVG 9종을 나란히 보관 | 다이어그램 소스 편집 | 장별 임베드 SVG 제공 |
| [`design/diagrams/_common.gv`](file:///Users/coralstay/githubs/coralstay-software-factory/design/diagrams/_common.gv) | DOT 센티넬 팔레트 참고 주석 | `#f00001`~`#f00010` 16개 센티넬 hex와 시맨틱 토큰(`ink`, `role-impl` 등) 대응표 문서화(3개 컴포넌트와 바이트 동일) | 없음(정적 참고 파일) | `.dot` 작성 시 색상 기준 |
| [`design/diagrams/mermaid-theme.json`](file:///Users/coralstay/githubs/coralstay-software-factory/design/diagrams/mermaid-theme.json) | Mermaid 렌더 테마 설정 | `mermaid-cli -c`에 전달해 시퀀스 다이어그램에 센티넬 hex(`#f00001`~`#f00008`)와 `IBM Plex Sans` 적용 | `build-diagrams.py`가 `-c`로 전달 | 토큰화 가능한 원시 Mermaid SVG |
| [`design/diagrams/01-hierarchy.dot`](file:///Users/coralstay/githubs/coralstay-software-factory/design/diagrams/01-hierarchy.dot) | 백로그 계층 DOT 원본 | 프로젝트→마일스톤/독립 태스크→태스크→서브태스크·AC 계층 정의 | Graphviz `dot` 입력 | 원시 SVG |
| [`design/diagrams/01-hierarchy.svg`](file:///Users/coralstay/githubs/coralstay-software-factory/design/diagrams/01-hierarchy.svg) | 백로그 계층 생성 SVG | `build-diagrams.py`로 생성된 다크/라이트 대응 독립 SVG | `01-hierarchy.dot` | `2.02 도메인 모델` 임베드 이미지 |
| [`design/diagrams/02-bootstrap.dot`](file:///Users/coralstay/githubs/coralstay-software-factory/design/diagrams/02-bootstrap.dot) | Phase A 부트스트랩 DOT 원본 | `git init`→`backlog.md`→`backlog init`→`commit-tool`→`agile-hooks` 순차 파이프라인 정의 | Graphviz `dot` 입력 | 원시 SVG |
| [`design/diagrams/02-bootstrap.svg`](file:///Users/coralstay/githubs/coralstay-software-factory/design/diagrams/02-bootstrap.svg) | Phase A 부트스트랩 생성 SVG | `build-diagrams.py`로 생성된 테마 대응 SVG | `02-bootstrap.dot` | `3.02 동작 명세` 임베드 이미지 |
| [`design/diagrams/03-backlogging.dot`](file:///Users/coralstay/githubs/coralstay-software-factory/design/diagrams/03-backlogging.dot) | Phase B 백로깅 DOT 원본 | 브리핑→plan mode→`draft create`→사용자 승인→`draft promote`→보드 반영 흐름 정의 | Graphviz `dot` 입력 | 원시 SVG |
| [`design/diagrams/03-backlogging.svg`](file:///Users/coralstay/githubs/coralstay-software-factory/design/diagrams/03-backlogging.svg) | Phase B 백로깅 생성 SVG | `build-diagrams.py`로 생성된 테마 대응 SVG | `03-backlogging.dot` | `3.02 동작 명세` 임베드 이미지 |
| [`design/diagrams/04-scope-reentry.dot`](file:///Users/coralstay/githubs/coralstay-software-factory/design/diagrams/04-scope-reentry.dot) | 범위 재진입 분기 DOT 원본 | AC 밖 작업 발견→사용자 확인(승인→Phase B 재진입 / 반려→현재 범위 유지) 분기 정의 | Graphviz `dot` 입력 | 원시 SVG |
| [`design/diagrams/04-scope-reentry.svg`](file:///Users/coralstay/githubs/coralstay-software-factory/design/diagrams/04-scope-reentry.svg) | 범위 재진입 분기 생성 SVG | `build-diagrams.py`로 생성된 테마 대응 SVG | `04-scope-reentry.dot` | `3.02 동작 명세` 임베드 이미지 |
| [`design/diagrams/05-seq-par.dot`](file:///Users/coralstay/githubs/coralstay-software-factory/design/diagrams/05-seq-par.dot) | 순차·병렬 배정 DOT 원본 | 순차 의존 체인(DB→API→프론트)과 독립 노드의 병렬 배정 비교 정의 | Graphviz `dot` 입력 | 원시 SVG |
| [`design/diagrams/05-seq-par.svg`](file:///Users/coralstay/githubs/coralstay-software-factory/design/diagrams/05-seq-par.svg) | 순차·병렬 배정 생성 SVG | `build-diagrams.py`로 생성된 테마 대응 SVG | `05-seq-par.dot` | `3.02 동작 명세` 임베드 이미지 |
| [`design/diagrams/06-phase-c.dot`](file:///Users/coralstay/githubs/coralstay-software-factory/design/diagrams/06-phase-c.dot) | Phase C 실행 루프 DOT 원본 | Ready→4-agent 동적 생성→AC 루프→최종 Verifier·AC 판정→Done/재진입 흐름 정의 | Graphviz `dot` 입력 | 원시 SVG |
| [`design/diagrams/06-phase-c.svg`](file:///Users/coralstay/githubs/coralstay-software-factory/design/diagrams/06-phase-c.svg) | Phase C 실행 루프 생성 SVG | `build-diagrams.py`로 생성된 테마 대응 SVG | `06-phase-c.dot` | `3.02 동작 명세` 임베드 이미지 |
| [`design/diagrams/07-task-sequence.mmd`](file:///Users/coralstay/githubs/coralstay-software-factory/design/diagrams/07-task-sequence.mmd) | 태스크 1건 시퀀스 Mermaid 원본 | 보드·Implementer·Reviewer·Verifier(DoD/AC)·Logger 6개 참여자 AC 루프 시퀀스 정의(유일한 `.mmd`) | `mermaid-cli` + `mermaid-theme.json` | 원시 Mermaid SVG |
| [`design/diagrams/07-task-sequence.svg`](file:///Users/coralstay/githubs/coralstay-software-factory/design/diagrams/07-task-sequence.svg) | 태스크 1건 시퀀스 생성 SVG | `build-diagrams.py`로 viewBox→고정 `width`/`height` 보정 및 CSS 토큰화 완료된 SVG | `07-task-sequence.mmd` | `3.02 동작 명세` 임베드 이미지 |
| [`design/diagrams/08-agent-attach.dot`](file:///Users/coralstay/githubs/coralstay-software-factory/design/diagrams/08-agent-attach.dot) | 계층별 에이전트 부착 DOT 원본 | 프로젝트→마일스톤(Verifier+Logger 2~3개)→태스크(4역할) 부착 구조 정의 | Graphviz `dot` 입력 | 원시 SVG |
| [`design/diagrams/08-agent-attach.svg`](file:///Users/coralstay/githubs/coralstay-software-factory/design/diagrams/08-agent-attach.svg) | 계층별 에이전트 부착 생성 SVG | `build-diagrams.py`로 생성된 테마 대응 SVG | `08-agent-attach.dot` | `3.01 시스템 구성` 임베드 이미지 |
| [`design/diagrams/09-orchestrator.dot`](file:///Users/coralstay/githubs/coralstay-software-factory/design/diagrams/09-orchestrator.dot) | 오케스트레이터 내부 구조 DOT 원본 | Board Watcher→Request Queue→Dispatcher(+Allocation Policy)→Agent Spawner & Session Registry 정의 | Graphviz `dot` 입력 | 원시 SVG |
| [`design/diagrams/09-orchestrator.svg`](file:///Users/coralstay/githubs/coralstay-software-factory/design/diagrams/09-orchestrator.svg) | 오케스트레이터 내부 구조 생성 SVG | `build-diagrams.py`로 생성된 테마 대응 SVG | `09-orchestrator.dot` | `3.01 시스템 구성` 임베드 이미지 |

#### `backlog/` 구조 및 주요 결정·작업 요약

| 경로 | 역할 | 동작 | 입력 | 출력 |
| :--- | :--- | :--- | :--- | :--- |
| [`backlog/`](file:///Users/coralstay/githubs/coralstay-software-factory/backlog) | Backlog.md 저장소 루트 | 최상위 설계 작업 카드·ADR·작업 순서 관리 | `backlog` CLI · 훅 | 프로젝트 상태·이력 |
| [`backlog/config.yml`](file:///Users/coralstay/githubs/coralstay-software-factory/backlog/config.yml) | Backlog.md 설정 | `task_prefix: "task"`, 상태 `["To Do", "In Progress", "Done"]`, `remote_operations: true`, `check_active_branches: true` 정의 | `backlog` CLI · 애자일 훅 | 백로그 프로젝트 판정 근거 및 ID 발번 규칙 |
| [`backlog/work-order.md`](file:///Users/coralstay/githubs/coralstay-software-factory/backlog/work-order.md) | 미완료 태스크 작업 순서 생성물 | `work_order.py`가 생성한 해시 주석(`work-order-hash`)과 2단계 순서표(1단계: `TASK-19`, `TASK-21` / 2단계: `TASK-22`) | `backlog/tasks/*.md` 의존성 | `require_work_order.py` 신선도 검증 대상 |
| [`backlog/decisions/decision-1 ...md`](file:///Users/coralstay/githubs/coralstay-software-factory/backlog/decisions/decision-1%20-%20Plan-Review-Go%EC%9D%98-go%EB%8A%94-%EC%82%AC%EB%9E%8C%EC%9D%B4-%EC%A7%81%EC%A0%91-%EB%82%A8%EA%B8%B0%EB%8A%94-%EC%84%9C%EB%AA%85-%EC%BB%A4%EB%B0%8BGo-%ED%83%9C%EC%8A%A4%ED%81%AC-ID-%EC%9C%BC%EB%A1%9C-%EA%B8%B0%EB%A1%9D%ED%95%98%EA%B3%A0-%ED%9B%85%EC%9D%80-%EA%B7%B8-%EC%BB%A4%EB%B0%8B%EC%9D%84-%ED%99%95%EC%9D%B8%ED%95%9C%EB%8B%A4.md) | ADR 1 (`decision-2`로 대체됨) | Plan-Review-Go의 `go`를 서명 커밋 `Go: <ID>`로 기록하도록 초기 결정 | 초기 설계 논의 | 후속 ADR 계보 기점 |
| [`backlog/decisions/decision-2 ...md`](file:///Users/coralstay/githubs/coralstay-software-factory/backlog/decisions/decision-2%20-%20decision-1-%EB%8C%80%EC%B2%B4-%EA%B3%84%ED%9A%8D-%EC%8A%B9%EC%9D%B8%EA%B5%AC-go%EC%9D%80-%EC%82%AC%EB%9E%8C-%ED%82%A4%EB%A1%9C-%EC%84%9C%EB%AA%85%ED%95%9C-%EB%B9%88-%EC%BB%A4%EB%B0%8B-Plan-Approved-ID-%EC%8A%B9%EC%9D%B8-%EA%B2%8C%EC%9D%B4%ED%8A%B8%EB%8A%94-%EC%84%9C%EB%AA%85%EC%9E%90%EA%B0%80-humanSigners%EC%97%90-%EC%9E%88%EC%9D%84-%EB%95%8C%EB%A7%8C-%ED%86%B5%EA%B3%BCclaude-code-agile-hooks-decision-14.md) | ADR 2 (착수 시점은 `decision-3`으로 대체) | 계획 승인 커밋 형식을 `Plan-Approved: <ID>` 빈 서명 커밋으로 개정 | `claude-code-agile-hooks` `decision-14` | 계획 승인 커밋 계약 |
| [`backlog/decisions/decision-3 ...md`](file:///Users/coralstay/githubs/coralstay-software-factory/backlog/decisions/decision-3%20-%20decision-2%EC%9D%98-%EC%B0%A9%EC%88%98-%EC%8B%9C%EC%A0%90-%EB%8C%80%EC%B2%B4-%EC%B0%A9%EC%88%98%EB%8A%94-%EB%AF%B8%EB%B3%91%ED%95%A9-task-ID-%EB%B8%8C%EB%9E%9C%EC%B9%98%EC%9D%98-%EC%A1%B4%EC%9E%AC%EC%9D%B4%EA%B3%A0-%EA%B3%84%ED%9A%8D-%EC%8A%B9%EC%9D%B8-%EA%B2%8C%EC%9D%B4%ED%8A%B8%EC%99%80-%EC%9E%91%EC%97%85-%EC%88%9C%EC%84%9C-%EA%B2%80%EC%82%AC%EB%8A%94-%EA%B7%B8-%EB%B8%8C%EB%9E%9C%EC%B9%98-%EC%83%9D%EC%84%B1-%C2%B7-%EC%A0%84%ED%99%98-%EB%95%8C-%ED%9B%85%EC%9D%B4-%ED%95%9C%EB%8B%A4In-Progress-%EC%A0%84%ED%99%98%EC%9D%80-%EA%B8%B0%EB%A1%9D.-%EC%98%A4%EC%BC%80%EC%8A%A4%ED%8A%B8%EB%A0%88%EC%9D%B4%ED%84%B0-%EB%B0%B0%EC%A0%95-%EC%A1%B0%EA%B1%B4%EC%9D%80-isReady-%E2%88%A7-To-Do-%E2%88%A7-%EB%B8%8C%EB%9E%9C%EC%B9%98-%EC%97%86%EC%9D%8C.md) | ADR 3 (현행 최신) | 착수 = 미병합 `task/<ID>` 브랜치 존재(A2), 착수 검사는 브랜치 생성·전환 및 `-s "In Progress"` 이중 검사(A1·A5), 오케스트레이터 배정 = `isReady ∧ To Do ∧ 브랜치 없음` 확정 | `backlog.md` 1.51.0 실측·`TASK-19` 결정 | 전 컴포넌트 공통 착수·배정 규범 |
| [`backlog/tasks/`](file:///Users/coralstay/githubs/coralstay-software-factory/backlog/tasks) | 최상위 설계 작업 카드 20건 | `task-5` ~ `task-24` (Done 17, **In Progress 1(`TASK-19`)**, **To Do 2(`TASK-21`, `TASK-22`)**). 5문서 재편, 정책 자바화, 테스트 먼저, 컴포넌트 코드-문서 동기화 추적 | `backlog` CLI 조작 | 마크다운 카드(프런트매터+AC/DoD/Plan) |
| `backlog/{.locks,completed,docs,drafts,milestones,archive/{drafts,milestones,tasks}}/` | 보조 디렉터리 (전부 0건) | Backlog.md 표준 빈 슬롯 유지 | `backlog` CLI | 향후 완료·초안·보관 저장소 |

### 2.4 연결된 `~/githubs/bin/*` CLI 및 특이사항
- **연결 CLI**: [`~/githubs/bin/build-diagrams`](file:///Users/coralstay/githubs/bin/build-diagrams) → `design/build-diagrams.py` *(주의: `ROOT = Path(__file__).resolve().parent`이므로 어느 디렉터리에서 실행해도 **상위 저장소** `coralstay-software-factory/design/diagrams/`만 빌드합니다. 각 컴포넌트에는 별도 `design/build-diagrams.py` 사본이 있음)*.
- **특이사항**:
  1. `design/5-구현-결과-보고서/` 4개 장은 아직 전부 `작성 전` 자리표시 상태입니다.
  2. `TASK-19`(충돌 결정 A1~A6·C2 반영)가 `In Progress`, `TASK-21`(agent-orchestrator 서술 동기화)·`TASK-22`(claude-code-agile-hooks 서술 동기화)가 `To Do`로 남아 있어, 최상위 설계 문서와 하위 컴포넌트 코드의 최종 동기화가 진행 중입니다.
  3. `.claude-code-agile-hooks.json`에 `"humanSigners": ["human"]`이 남아 있으나, `claude-code-agile-hooks` TASK-72 이후 판정은 `~/.claude/hooks/claude-code-agile-hooks/human-signers` 키 지문 목록으로 이동했습니다.

---

## 3. `components/claude-code-agile-hooks` (규율·게이트·관측 레이어)

### 3.1 개요
- **경로**: [`~/githubs/coralstay-software-factory/components/claude-code-agile-hooks`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks)
- **목적**: 이전 이름 `claude-rails`. Claude Code의 11개 훅 이벤트(`SessionStart`, `UserPromptSubmit`, `InstructionsLoaded`, `PreToolUse`, `PermissionRequest`, `PostToolUse`, `PostToolUseFailure`, `Stop`, `PreCompact`, `ConfigChange`, `SessionEnd`)에 **39개의 완전 독립형 Python 3 훅**을 배치해, Backlog.md 애자일 절차·테스트/커버리지 게이트·보안/설정 보호·세션 관측을 물리적으로 강제·기록합니다.
- **설계 원칙**:
  - **완전 독립형(No Shared Imports, `decision-3`)**: 훅 간 `import`를 일절 금지하고, 39개 중복 유틸 함수의 일치성은 `dedup_drift_guard.py`의 `REGISTRY`(`decision-2`)와 `test_dedup_registry.py`로 사후 검증합니다.
  - **대상 저장소 기준 판정(`TASK-75`)**: 세션 `cwd`가 아닌 명령(`cd`, `git -C`)·편집 파일 경로의 git 루트로 백로그 프로젝트 여부와 설정을 판정합니다.
  - **분기 커버리지 100% 게이트**: `pyproject.toml`(`branch = true`, `fail_under = 100`)과 `.github/workflows/ci.yml`(Ubuntu/macOS × Python 3.11/3.12)로 전 훅·스크립트 100% 커버리지를 강제합니다.

### 3.2 전체 디렉터리 트리 (최하단 말단 파일 전수)

```text
claude-code-agile-hooks/
├── .claude/                                       # 빈 디렉터리
├── .claude-code-agile-hooks/
│   └── coverage-log.jsonl                         # 로컬 커버리지 게이트 실행 로그 (.gitignore)
├── .claude-rails/
│   └── coverage-log.jsonl                         # 구 명칭 시절 커버리지 로그 (.gitignore)
├── .claude-code-agile-hooks.json
├── .claude-code-agile-hooks.json.example
├── .coverage                                      # pytest-cov 로컬 DB (.gitignore)
├── .github/
│   └── workflows/
│       └── ci.yml
├── .gitignore
├── .mailmap
├── .opensource/                                   # 로컬 오픈소스 도구 심볼릭 링크 (내부 업스트림 생략)
│   ├── bats-core -> ~/githubs/opensource/in-use/bats-core/v1.14.0
│   ├── hyperfine -> ~/githubs/opensource/in-use/hyperfine/v1.20.0
│   ├── jq -> ~/githubs/opensource/in-use/jq/jq-1.7.1
│   ├── shellcheck -> ~/githubs/opensource/in-use/shellcheck/v0.11.0
│   └── shfmt -> ~/githubs/opensource/in-use/shfmt/v3.14.0
├── .source-header.json
├── .tool-versions
├── LICENSE
├── README.md
├── THIRD_PARTY_NOTICES.md
├── coverage.xml                                   # pytest-cov 로컬 리포트 (.gitignore)
├── install.sh
├── pyproject.toml
├── settings.hooks.json
├── scripts/
│   ├── merge_settings.py
│   ├── test_merge_settings.py
│   ├── test_work_order.py
│   └── work_order.py
├── hooks/
│   ├── .coverage                                  # hooks 내 로컬 커버리지 산출물 (.gitignore)
│   ├── conftest.py                                # pytest 자동 git 설정 격리 픽스처
│   ├── workflow_guide.md                          # session_start가 주입하는 짧은 워크플로 안내문
│   ├── auto_stage.py                              # ── 실행 훅 39개 (알파벳순) ──
│   ├── backlog_commit_scope.py
│   ├── block_dangerous_commands.py
│   ├── block_stop_if_dirty.py
│   ├── bounty_board.py
│   ├── case_insensitive_guard.py
│   ├── config_guard.py
│   ├── config_watch.py
│   ├── context_flags.py
│   ├── context_hogs.py
│   ├── dead_end_registry.py
│   ├── dead_rules_audit.py
│   ├── dedup_drift_guard.py
│   ├── instructions_audit.py
│   ├── nerf_receipts.py
│   ├── permission_auto_allow.py
│   ├── pipeline_trace.py
│   ├── pr_provenance_stamp.py
│   ├── pre_commit_check.py
│   ├── pre_compact_backup.py
│   ├── pre_git_safety_check.py
│   ├── pre_push_check.py
│   ├── pre_push_coverage_check.py
│   ├── protect_secrets.py
│   ├── protect_tests.py
│   ├── recap_archive.py
│   ├── require_active_task.py
│   ├── require_coverage_on_done.py
│   ├── require_design_propagation.py
│   ├── require_draft_first.py
│   ├── require_implementation_plan.py
│   ├── require_stage_committed.py
│   ├── require_test_first.py
│   ├── require_test_layout.py
│   ├── require_work_order.py
│   ├── reserved_tag_guard.py
│   ├── session_logger.py
│   ├── session_start.py
│   ├── standup_autopilot.py
│   ├── test_auto_stage.py                         # ── 테스트 47개 (알파벳순) ──
│   ├── test_backlog_commit_scope.py
│   ├── test_backlog_commit_scope_merge.py
│   ├── test_block_dangerous_commands.py
│   ├── test_block_stop_if_dirty.py
│   ├── test_bounty_board.py
│   ├── test_case_insensitive_guard.py
│   ├── test_config_guard.py
│   ├── test_config_watch.py
│   ├── test_conftest_git_isolation.py
│   ├── test_context_flags.py
│   ├── test_context_hogs.py
│   ├── test_dead_end_registry.py
│   ├── test_dead_rules_audit.py
│   ├── test_dedup_drift_guard.py
│   ├── test_dedup_registry.py
│   ├── test_hook_registration_contract.py
│   ├── test_hook_runtime_contract.py
│   ├── test_human_signature.py
│   ├── test_instructions_audit.py
│   ├── test_nerf_receipts.py
│   ├── test_permission_auto_allow.py
│   ├── test_pipeline_trace.py
│   ├── test_pr_provenance_stamp.py
│   ├── test_pre_commit_check.py
│   ├── test_pre_compact_backup.py
│   ├── test_pre_git_safety_check.py
│   ├── test_pre_push_check.py
│   ├── test_pre_push_coverage_check.py
│   ├── test_protect_secrets.py
│   ├── test_protect_tests.py
│   ├── test_recap_archive.py
│   ├── test_require_active_task.py
│   ├── test_require_coverage_on_done.py
│   ├── test_require_design_propagation.py
│   ├── test_require_draft_first.py
│   ├── test_require_implementation_plan.py
│   ├── test_require_stage_committed.py
│   ├── test_require_test_first.py
│   ├── test_require_test_layout.py
│   ├── test_require_work_order.py
│   ├── test_reserved_tag_guard.py
│   ├── test_session_logger.py
│   ├── test_session_start.py
│   ├── test_standup_autopilot.py
│   ├── test_target_repo.py
│   └── test_workflow_guide.py
├── design/
│   ├── README.md
│   ├── 00-문서-정보.md
│   ├── build-diagrams.py
│   ├── 부록-용어집.md
│   ├── 부록-참고-문헌.md
│   ├── 1-제안서/
│   │   ├── 01-배경과-문제.md
│   │   ├── 02-원칙.md
│   │   ├── 03-목표와-범위.md
│   │   └── 04-기대-효과와-리스크.md
│   ├── 2-요구사항-명세서/
│   │   ├── 01-이해관계자와-운영-환경.md
│   │   ├── 02-도메인-모델.md
│   │   ├── 03-기능-요구사항.md
│   │   └── 04-품질-요구사항.md
│   ├── 3-아키텍처-설계서/
│   │   ├── 01-시스템-구성.md
│   │   ├── 02-동작-명세.md
│   │   ├── 03-컴포넌트-명세.md
│   │   ├── 04-인터페이스-계약.md
│   │   └── 05-설계-결정.md
│   ├── 4-구현-계획서/
│   │   ├── 01-마일스톤과-작업-분해.md
│   │   ├── 02-수용-기준과-검증.md
│   │   └── 03-미결-사항.md
│   ├── 5-구현-결과-보고서/
│   │   ├── 01-산출물.md
│   │   ├── 02-수용-기준-판정.md
│   │   ├── 03-계획-대비-편차.md
│   │   └── 04-후속-과제.md
│   └── diagrams/
│       ├── _common.gv
│       ├── 01-three-natures.dot
│       └── 01-three-natures.svg
└── backlog/
    ├── .locks/
    ├── config.yml
    ├── readme.md
    ├── work-order.md
    ├── archive/
    │   ├── readme.md
    │   ├── drafts/                                # 0개
    │   ├── milestones/                            # 0개
    │   └── tasks/                                 # 0개
    ├── completed/
    │   └── readme.md                              # 완료 이동 카드 0건 (readme.md 1개)
    ├── decisions/                                 # 15개 ADR + readme.md
    │   ├── readme.md
    │   ├── decision-1 - 커맨드-문자열-매칭-훅은-basename-정규화까지만-—-syscall-레벨-강제는-범위-밖.md
    │   ├── ... (decision-2 ~ decision-14)
    │   └── decision-15 - 최상위-→-컴포넌트-전파-확인-로컬-components-모든-브랜치의-Refs-커밋-영향-없음은-Propagation-None-컴포넌트-사유-차단-시점은-최상위-s-Done.md
    ├── docs/                                      # 4개 문서 + readme.md
    │   ├── readme.md
    │   ├── doc-1 - 세션-회고-훅-안전장치-감사부터-PR-머지까지-2026-09-19.md
    │   ├── doc-2 - claude-code-agile-hooks-상세-레퍼런스.md
    │   ├── doc-3 - 훅-시스템-구조적-문제-5가지와-컨텍스트-플래그-1차-구현.md
    │   └── doc-4 - 작업-파이프라인-관측-설계.md
    ├── drafts/                                    # 10개 초안 + readme.md (draft-1 ~ draft-10)
    │   ├── readme.md
    │   ├── draft-1 - dedup_drift_guard.py-사후검증REGISTRY에서-codegen생성검증으로-전환-검토.md
    │   ├── ... (draft-2 ~ draft-9)
    │   └── draft-10 - pre_git_safety_check-gh-api-·-GraphQL로-main에-직접-쓰는-경로merges-·-git-refs-·-contents-PUT-·-자동-병합도-막는다.md
    ├── milestones/                                # 3개 마일스톤 + readme.md
    │   ├── readme.md
    │   ├── m-0 - 훅-안전장치-감사-및-수정.md
    │   ├── m-1 - readme-재작성.md
    │   └── m-2 - 문서-체계-정리.md
    └── tasks/                                     # 77개 태스크 카드 + readme.md (Done 69, To Do 8)
        ├── readme.md
        ├── task-1 - is_backlog_project-중복-버그-수정-drift-방지-테스트.md
        ├── ... (네이밍: task-<N> - <한글-제목>.md, 총 77건)
        └── task-77 - backlog_commit_scope-충돌-병합을-마무리하는-커밋MERGE_HEAD은-막지-않는다.md
```

### 3.3 디렉터리 및 말단 파일별 역할·동작·입출력

#### 루트 설정·설치·CI·로컬 산출물·`.opensource/` (전수)

| 경로 | 역할 | 동작 | 입력 | 출력 |
| :--- | :--- | :--- | :--- | :--- |
| [`install.sh`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/install.sh) | 전역 훅 설치기 (`bin/agile-hooks-install` 원본, 110L) | 심볼릭 링크를 풀어 저장소 경로 파악 → `hooks/*.py`·`workflow_guide.md`·`work_order.py`를 `~/.claude/hooks/claude-code-agile-hooks/`에 복사 → `merge_settings.py`로 `~/.claude/settings.json` 가산 병합 → `~/.claude/CLAUDE.md`는 건드리지 않고 옛 마커/옛 디렉터리/`human-signers` 부재 안내만 출력 | CLI `[-h\|--help]`, 저장소 내 훅·스크립트·`settings.hooks.json`, 기존 `~/.claude/settings.json` | 설치된 훅 파일들, 갱신된 `~/.claude/settings.json` + `.bak.<ts>`, 안내 메시지(stdout), `python3` 부재 시 exit `1` |
| [`settings.hooks.json`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/settings.hooks.json) | Claude Code 훅 등록 매니페스트(SSOT, 335L) | 11개 이벤트(`SessionStart`~`InstructionsLoaded`)별 matcher·`if` 필터·실행 명령(`python3 $HOME/.claude/hooks/claude-code-agile-hooks/<hook>.py`) 59건 정의 | `merge_settings.py`가 읽음 | `~/.claude/settings.json`의 `hooks` 섹션 병합 원본 |
| [`pyproject.toml`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/pyproject.toml) | pytest 및 커버리지 정책 | `testpaths = ["hooks", "scripts"]`, `branch = true`, `omit = ["*/test_*.py"]`, `fail_under = 100` 강제 | `pytest --cov` 실행 | 100% 분기 커버리지 미달 시 테스트 실패(non-zero) |
| [`.github/workflows/ci.yml`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/.github/workflows/ci.yml) | GitHub Actions CI | `push(main)`/`pull_request` 시 Ubuntu·macOS × Python 3.11·3.12 매트릭스로 `bash -n install.sh`, `json.tool` 검증, `uvx pytest -n auto --cov`(100% 게이트) 실행 | Git push/PR 이벤트 | CI 통과/실패 상태 |
| [`.claude-code-agile-hooks.json`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/.claude-code-agile-hooks.json) | 자기 저장소 훅 설정 | `testCommand`(pytest-xdist), `coverageCommand`(pytest-cov + xml), `humanSigners`(레거시) 정의 | `pre_commit_check`, `pre_push_coverage_check`, `require_coverage_on_done` | 커밋·Done·push 시 실행할 명령 문자열 |
| [`.claude-code-agile-hooks.json.example`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/.claude-code-agile-hooks.json.example) | 최소 설정 예시 | `{"testCommand": "npm test"}` 최소 템플릿 제공 | 신규 프로젝트 사용자 | 프로젝트 설정 작성 참고 |
| [`.gitignore`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/.gitignore) | Git 추적 제외 규칙 | `__pycache__/`, `.pytest_cache/`, `.coverage*`, `coverage.xml`, `htmlcov/`, `.claude-code-agile-hooks/`, `.claude-rails/` 무시 | Git 워킹트리 | 테스트/커버리지 로컬 부산물 제외 |
| [`.mailmap`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/.mailmap) | Git 작성자 매핑 | 2026-11-06 이후 빈 주석 상태 유지 | `git log` | 신원 매핑(변환 없음) |
| [`.source-header.json`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/.source-header.json) | `source-header` 검사 범위 설정 | `**` 포함, `README.md`/`CHANGELOG.md`/`backlog/**`/`.opensource/**`/가상환경·캐시 제외 | `source-header` CLI | 헤더 검사 대상 필터링 |
| [`.tool-versions`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/.tool-versions) | 로컬 오픈소스 도구 버전 주석 | `@oss` 주석으로 `bats-core v1.14.0`, `shellcheck v0.11.0`, `shfmt v3.14.0`, `hyperfine v1.20.0`, `jq jq-1.7.1` 기록 | 로컬 개발 도구 관리 | `.opensource/` 심볼릭 링크 기준 |
| [`.opensource/{bats-core,hyperfine,jq,shellcheck,shfmt}`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/.opensource) | 오픈소스 로컬 링크 5개 | `~/githubs/opensource/in-use/<tool>/<ver>`를 가리키는 심볼릭 링크 | 셸 분석·벤치마크 시 참조 | 로컬 업스트림 소스/바이너리 연결 |
| [`README.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/README.md) | 상세 운영·규칙 문서(SSOT, 579L) | 생애주기 Mermaid, 59건 이벤트-훅 매핑 표, 설치/설정/워크플로 가이드 제공 | 사용자/에이전트 열람 | 사용 가이드 및 규칙 기준 |
| [`THIRD_PARTY_NOTICES.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/THIRD_PARTY_NOTICES.md) | 서드파티 MIT 라이선스 고지 | `karanb192/claude-code-hooks`(MIT)에서 포팅한 18개 파일 목록과 원문 MIT 라이선스 전문 수록 | 법적 고지 열람 | 오픈소스 라이선스 준수 증거 |
| [`LICENSE`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/LICENSE) | 라이선스 전문 | GNU AGPL-3.0-only 전문 | 없음(정적 문서) | 법적 배포 조건 고지 |
| [`.claude-code-agile-hooks/coverage-log.jsonl`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/.claude-code-agile-hooks/coverage-log.jsonl) | 커버리지 게이트 실행 로그 (`.gitignore`) | `pre_push_coverage_check.py`가 실행 시각·브랜치·태스크·결과·출력 요약을 append | push 게이트 실행 | 로컬 감사 JSONL |
| [`.claude-rails/coverage-log.jsonl`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/.claude-rails/coverage-log.jsonl) | 구 명칭 시절 커버리지 로그 (`.gitignore`) | `claude-rails` 명칭 시절 누적된 커버리지 실행 기록 보관 | 레거시 기록 | 과거 커버리지 이력 |
| `coverage.xml` · `.coverage` · `hooks/.coverage` | 로컬 pytest-cov 산출물 (`.gitignore`) | 마지막 로컬 커버리지 측정 시 생성된 Cobertura XML 및 SQLite 커버리지 DB | `pytest --cov` 실행 | 커버리지 게이트 신선도 검증 근거 |
| `.claude/` | 빈 로컬 Claude 디렉터리 | 프로젝트 로컬 Claude 설정 슬롯(현재 비어 있음) | 없음 | 없음 |

#### `scripts/` 유틸리티 및 테스트 (4개 전수)

| 경로 | 역할 | 동작 | 입력 | 출력 |
| :--- | :--- | :--- | :--- | :--- |
| [`scripts/`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/scripts) | 보조 CLI 스크립트·테스트 디렉터리 | 설치 병합기 및 백로그 작업 순서 생성기와 각각의 pytest 스위트 보관 | `install.sh`, `bin/work-order`, `pytest` | 설정 병합·`work-order.md` 생성 |
| [`scripts/merge_settings.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/scripts/merge_settings.py) | `settings.json` 가산 전용 병합기 (263L) | 기존 타 도구 훅·비-훅 키 보존, `(event, matcher, command)` 기준 신규 추가·필드 갱신, 구 `claude-rails/` 경로 자동 마이그레이션(중복 제거), 깨진 JSON은 fail-closed 중단, 타임스탬프 백업 후 왕복 검증·원자적 `os.replace` | `argv[1]=<settings.json>`, `argv[2]=<settings.hooks.json>` | 갱신된 `<settings.json>` + `.bak.<epoch>`, 변경 요약(stdout), exit `0`/`1`(깨진 JSON)/`2`(인자 오류) |
| [`scripts/work_order.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/scripts/work_order.py) | 백로그 작업 순서 생성기 (`bin/work-order` 원본, 294L) | `backlog/tasks/*.md` 프런트매터 `dependencies` 파싱 → 미완료(status≠Done) 태스크 Kahn 위상 정렬(자연순 `TASK-2 < TASK-10`) → 순환 의존 시 `CycleError`로 무쓰기 실패 → 첫 줄 SHA-256 신선도 해시 + 단계 표 기록 | `argv[1]=[project_dir]`(기본 `$PWD`), `backlog/config.yml`, `backlog/tasks/*.md` | `backlog/work-order.md`, 작성 경로(stdout), exit `0`/`1`(비백로그·순환)/`2`(인자 오류) |
| [`scripts/test_merge_settings.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/scripts/test_merge_settings.py) | `merge_settings.py` 단위 테스트 (35 tests, 573L) | 가산 병합, 멱등성, `claude-rails/` 마이그레이션, 깨진 JSON fail-closed, 원자적 교체·백업 검증 | 임시 디렉터리 JSON 픽스처 | pytest 통과 및 100% 분기 커버리지 |
| [`scripts/test_work_order.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/scripts/test_work_order.py) | `work_order.py` 단위 테스트 (27 tests, 323L) | 프런트매터 파싱, 자연 정렬, Kahn 단계 분류, 순환 감지, 해시 안정성, CLI 종료코드 검증 | 임시 백로그 디렉터리 픽스처 | pytest 통과 및 100% 분기 커버리지 |

#### `hooks/` 실행 훅 39개 전수

> 모든 훅은 기본적으로 **Claude Code가 stdin으로 넘기는 이벤트 JSON**(`cwd`, `session_id`, `hook_event_name`, `tool_name`, `tool_input`, `tool_response`, `transcript_path` 등)을 읽으며, 차단 시 **exit `2` + stderr 메시지** 또는 **exit `0` + stdout `hookSpecificOutput.permissionDecision: "deny"` JSON**을 반환합니다.

##### ① Backlog.md 절차 강제 훅 (13개)

| 경로 | 역할 (등록 이벤트·매처) | 동작 | 입력 | 출력 |
| :--- | :--- | :--- | :--- | :--- |
| [`hooks/session_start.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/session_start.py) | 세션 워크플로 브리핑 (`SessionStart`, 128L) | 모든 세션에 옆자리 `workflow_guide.md` 주입 + 대상이 backlog 프로젝트면 `backlog instructions overview`·무결성 이슈 추가 주입(비차단) | stdin JSON(`cwd`), 옆자리 `workflow_guide.md`, `backlog` CLI | exit `0`, stdout JSON(`hookSpecificOutput.additionalContext`, `systemMessage`) |
| [`hooks/require_draft_first.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/require_draft_first.py) | 태스크 직접 생성 차단 (`PreToolUse: Bash`, 469L) | 명령 위치의 `backlog task create` 탐지 시 드래프트 생성→승격 흐름으로 유도하며 차단 | stdin JSON(`cwd`, `tool_input.command`), env `CDPATH`, 대상 저장소 `backlog/config.yml` | 허용 시 exit `0`; 위반 시 exit `2` + stderr 안내 |
| [`hooks/require_implementation_plan.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/require_implementation_plan.py) | SOAP 구현 계획·계획 승인 게이트 (`PreToolUse: Bash`, 915L) | `draft promote` 시 SOAP 계획·AC·DoD 존재 검증; `-s "In Progress"` 시 이에 더해 `git log`에서 `Plan-Approved: <ID>` 빈 커밋의 유효 서명(`%G?=G`)과 서명 키 지문(`%GK`)이 훅 디렉터리 `human-signers`에 있는지 검증(fail-closed, `ssh-keygen`/`gpg` 프로그램 경로 고정) | stdin JSON(`cwd`, `tool_input.command`), `backlog/drafts/*.md`·`tasks/*.md`, 옆자리 `human-signers`, `$HOME/.ssh/allowed_signers`, `git log` | 허용 시 exit `0`; 계획/AC/DoD/서명 누락 시 exit `2` + stderr(설정 안내 포함) |
| [`hooks/require_stage_committed.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/require_stage_committed.py) | 단계별 선행 커밋 강제 (`PreToolUse: Bash`, 558L) | `draft create`/`promote`/`-s "In Progress"`/`-s Done` 실행 전 `git status --porcelain -- backlog/`에 미커밋 변경이 있으면 다음 단계 진입 차단 | stdin JSON(`cwd`, `tool_input.command`), `git status --porcelain -z` | 깨끗하면 exit `0`; 미커밋 `backlog/` 존재 시 exit `2` + stderr |
| [`hooks/require_work_order.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/require_work_order.py) | 작업 순서 신선도 게이트 (`PreToolUse: Bash`, 672L) | `draft promote`·`-s "In Progress"` 전 `backlog/tasks/*.md`로부터 SHA-256 해시를 직접 재계산해 `backlog/work-order.md` 첫 줄 해시와 비교, 없거나 낡으면 차단 | stdin JSON(`cwd`, `tool_input.command`), `backlog/tasks/*.md`, `backlog/work-order.md` | 최신이면 exit `0`; 누락/불일치 시 exit `2` + `work_order.py` 실행 안내(stderr) |
| [`hooks/backlog_commit_scope.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/backlog_commit_scope.py) | 백로그 커밋 범위 격리 (`PreToolUse: Bash`, 1038L) | `git commit` 시 스테이징 인덱스(`git diff --cached --name-status -M -z`) 검사: 드래프트 생성(2장 이상 또는 타 파일 혼입), 드래프트 승격(타 파일 혼입), 상태 전환, 작업 순서 커밋 분리 강제. 충돌 병합 마무리(`MERGE_HEAD` 존재)는 면제(TASK-77) | stdin JSON(`cwd`, `tool_input.command`), git index/blob/`MERGE_HEAD` | 통과 시 exit `0`; 범위 혼입 시 exit `2` + stderr |
| [`hooks/require_active_task.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/require_active_task.py) | 활성 태스크·열람 확인 게이트 (`PreToolUse: Edit\|Write`, 161L) | 편집 파일의 git 루트가 backlog 프로젝트면 `In Progress` 태스크 존재 여부와 세션 트랜스크립트 내 `backlog task view` 열람 이력 확인(프로젝트 밖 경로 제외) | stdin JSON(`cwd`, `tool_input.file_path\|notebook_path`, `transcript_path`), `backlog task list` | 충족 시 exit `0`; 미착수/미열람 시 exit `2` + stderr |
| [`hooks/require_test_first.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/require_test_first.py) | AC 단위 TDD 강제 (`PreToolUse: Edit\|Write`, `Bash`, 942L) | opt-in `testFirst` 설정 시: 소스 편집 전 다음 미체크 AC의 `<ID>#<n>` 및 관련 규칙 `<ID>#B<k>` 테스트 표식 확인; `-s Done` 전 모든 AC·규칙·DoD 표식 확인 | stdin JSON(`tool_name`, `tool_input`, `cwd`), `.claude-code-agile-hooks.json`, 현재 브랜치·카드(`backlog task view --plain`), 테스트 파일 | 충족 또는 미opt-in 시 exit `0`; 표식 누락 시 exit `2` + stderr |
| [`hooks/require_test_layout.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/require_test_layout.py) | 테스트 파일 구조 검사 (`PreToolUse: Edit\|Write`, 499L) | 테스트 파일이 "요약 헤더 → AC/DoD 테스트 → 커버리지 보충 테스트" 순서를 지키는지 편집 후 예상 내용으로 검증(신규·규칙 위반은 차단, 기존 레거시 파일은 안내 메시지) | stdin JSON(`tool_name`, `tool_input.{file_path,content,old_string,new_string,replace_all}`, `cwd`), 프로젝트 설정 | 통과 exit `0`, 기존 파일 경고 시 stdout JSON(`additionalContext`/`systemMessage`), 신규 위반 시 exit `2` + stderr |
| [`hooks/pre_commit_check.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/pre_commit_check.py) | 커밋 브랜치·테스트 게이트 (`PreToolUse: Bash`, 568L) | `git commit` 시 현재 브랜치가 `task/<ID>`(또는 백로그 전용 커밋 예외)인지 확인하고, 프로젝트 설정에 `testCommand`가 있으면 실행해 통과해야만 커밋 허용 | stdin JSON(`cwd`, `tool_input.command`), `.claude-code-agile-hooks.json`, `git rev-parse`, `backlog task list` | 통과 시 exit `0`; 브랜치 위반·테스트 실패 시 exit `2` + stderr |
| [`hooks/require_coverage_on_done.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/require_coverage_on_done.py) | Done 전환 커버리지 게이트 (`PreToolUse: Bash`, 719L) | `backlog task edit <ID> -s Done` 전 언어 매니페스트 감지 → `coverageCommand` 필수 실행 및 신선한 리포트(`coverage.xml` 등) 생성·성공 여부 검증 | stdin JSON(`tool_name`, `tool_input.command`, `cwd`), 프로젝트 설정, 매니페스트·커버리지 리포트 파일 | exit `0` + stdout JSON(통과 시 `systemMessage` 리포트, 실패/미설정 시 `permissionDecision: "deny"`) |
| [`hooks/require_design_propagation.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/require_design_propagation.py) | 최상위→컴포넌트 설계 전파 게이트 (`PreToolUse: Bash`, 679L) | 최상위 `design/00-문서-정보.md`의 `장 대응표`를 동적 파싱해 태스크 브랜치에서 수정된 장에 대응하는 `components/<C>`에 `Refs: coralstay-software-factory <ID>` 커밋 또는 `Propagation-None:` 트레일러가 없으면 `-s Done` 차단 | stdin JSON(`cwd`, `tool_input.command`), `design/00-문서-정보.md`, 최상위·`components/*` `git log` | 전파 충족/비대상 시 exit `0`; 미전파 또는 대응표 문법 오류 시 exit `2` + stderr |
| [`hooks/pre_push_check.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/pre_push_check.py) | push 전 Done·최종요약 게이트 (`PreToolUse: Bash`, 554L) | `git push` 시 `task/<ID>` 브랜치의 태스크가 `Done`이고 `finalSummary`가 채워졌는지 `backlog task view <ID> --json`으로 검증 | stdin JSON(`cwd`, `tool_input.command`), `git rev-parse --abbrev-ref HEAD`, `backlog task view --json` | 충족 시 exit `0`; 미완료/요약 누락 시 exit `2` + stderr |

##### ② 범용 품질·안전·보안 게이트 훅 (14개)

| 경로 | 역할 (등록 이벤트·매처) | 동작 | 입력 | 출력 |
| :--- | :--- | :--- | :--- | :--- |
| [`hooks/block_stop_if_dirty.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/block_stop_if_dirty.py) | 미커밋 상태 턴 종료 차단 (`Stop`, 138L) | backlog 프로젝트에서 `In Progress` 태스크가 있고 백그라운드 태스크가 없을 때 `git status --porcelain`이 dirty면 턴 종료 차단 | stdin JSON(`cwd`, `background_tasks`), `backlog task list`, `git status` | clean/비대상 시 exit `0`; dirty 시 exit `2` + stderr |
| [`hooks/reserved_tag_guard.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/reserved_tag_guard.py) | 하네스 예약 태그 출력 차단 (`Stop`, 200L) | `last_assistant_message`에 하네스 전용 예약 태그(사용자 `!` 출력 위조 등)가 포함되면 턴 종료를 막고 정정 요구(`stop_hook_active`로 무한루프 방지) | stdin JSON(`last_assistant_message`, `stop_hook_active`) | 정상 시 exit `0`; 예약 태그 감지 시 exit `2` + stderr |
| [`hooks/instructions_audit.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/instructions_audit.py) | 적대적 지침·숨은 유니코드 감사 (`InstructionsLoaded`, `UserPromptSubmit`, `PreToolUse`, 197L) | 로드되는 `CLAUDE.md`/규칙 파일에서 제로폭·태그 문자·bidi 오버라이드·비밀 유출·`curl\|sh`·설정 변조 지시 탐지 시 세션 락 파일 생성 및 이후 모든 프롬프트·도구 호출 차단 | stdin JSON(`hook_event_name`, `content`, `file_path`, `session_id`), env `HOOK_AUDIT_LEVEL`, `HOOK_AUDIT_WARN_ONLY`, 락 파일(`~/.claude/hooks-logs/`) | 통과/경고모드 exit `0`; 위협 탐지·세션 잠금 시 락 파일 기록 + exit `2` + stderr |
| [`hooks/protect_secrets.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/protect_secrets.py) | 비밀 파일 접근·유출 차단 (`PreToolUse: Read\|Edit\|Write\|Bash`, 175L) | `.env`, SSH 개인키, AWS/GCP 자격증명, keystore 등의 읽기·수정·셸 유출(delegation sink 포함) 패턴 차단 | stdin JSON(`tool_name`, `tool_input.{file_path,command}`) | 정상 시 exit `0`; 비밀 접근 탐지 시 exit `2` + stderr |
| [`hooks/protect_tests.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/protect_tests.py) | 가짜 그린(테스트 무력화) 방지 (`PreToolUse: Bash\|Edit\|Write`, 118L) | 테스트 파일 삭제·비테스트명 변경, `skip`/`xfail`/`@Disabled` 등 테스트 비활성화 편집 차단 | stdin JSON(`tool_name`, `tool_input.{command,file_path,content,new_string}`) | 정상 시 exit `0`; 무력화 시도 시 exit `2` + stderr |
| [`hooks/config_guard.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/config_guard.py) | 가드레일 자기 설정 보호 (`PreToolUse: Bash\|Edit\|Write`, 1020L) | 에이전트가 `~/.claude/settings.json`, `~/.claude/hooks/`(포함 `human-signers`), `.claude/settings*.json`, `.mcp.json`, 플러그인 매니페스트를 수정·삭제·우회 편집하는 것을 차단 | stdin JSON(`tool_name`, `tool_input.{file_path,command}`), env `CONFIG_GUARD_ALLOW` | 정상 시 exit `0`; 설정 변조 시도 시 exit `2` + stderr |
| [`hooks/config_watch.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/config_watch.py) | 아웃오브밴드 설정 변경 감시 (`ConfigChange`, 84L) | 에이전트 외 경로로 세션 중 설정이 바뀌면 `~/.claude/hooks-logs/config-watch.jsonl`에 기록하고 가시적 알림 출력(`CONFIG_WATCH_BLOCK=true` 시 차단) | stdin JSON(`config_type`, `file`, `file_path`, `source`), env `CONFIG_WATCH_BLOCK` | 로그 추가 + stdout JSON 알림(exit `0`), 차단 모드 시 exit `2` + stderr |
| [`hooks/block_dangerous_commands.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/block_dangerous_commands.py) | 치명적 셸 명령 차단 (`PreToolUse: Bash`, 130L) | `rm -rf /`, 디스크 덮어쓰기, 포크 폭탄 등 고위험 셸 명령을 `HOOK_SAFETY_LEVEL`에 따라 차단(`main` force push는 `pre_git_safety_check`에 위임) | stdin JSON(`tool_input.command`), env `HOOK_SAFETY_LEVEL` | 허용 시 exit `0`; 위험 명령 시 exit `2` + stderr |
| [`hooks/case_insensitive_guard.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/case_insensitive_guard.py) | APFS 대소문자 경로 삭제 보호 (`PreToolUse: Bash`, 111L) | macOS APFS 등 대소문자 비구분 FS에서 `rm -rf content`가 실제 디렉터리 `Content`를 오발 삭제하는 사고를 실디스크 엔트리 대조로 차단 | stdin JSON(`cwd`, `tool_input.command`), 파일시스템 디렉터리 목록 | 일치/비삭제 시 exit `0`; 대소문자 불일치 충돌 시 exit `2` + stderr |
| [`hooks/pre_git_safety_check.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/pre_git_safety_check.py) | Git·`gh` 안전 가드레일 (`PreToolUse: Bash`, 910L) | basename 정규화·compound 명령 분해로 `main` 직접 push/force-push, 파괴적 `git reset --hard`/`clean -f`, 파괴적 `gh` CLI(`gh pr merge`, `gh repo delete` 등) 차단 | stdin JSON(`cwd`, `tool_input.command`), env `CDPATH`, `git` 상태 조회 | 안전 시 exit `0`; 위험 git/gh 연산 시 exit `2` + stderr |
| [`hooks/pre_push_coverage_check.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/pre_push_coverage_check.py) | push 전 실측 커버리지 게이트 (`PreToolUse: Bash`, 497L) | `git push` 전 언어 감지 시 `coverageCommand` 필수 실행 → 실패·리포트 미생성 시 거부, 실행 이력을 `.claude-code-agile-hooks/coverage-log.jsonl`에 영구 기록 | stdin JSON(`cwd`, `session_id`, `tool_input.command`), 프로젝트 설정, 커버리지 리포트 | JSONL 로그 기록 + exit `0` + stdout JSON(`permissionDecision: "deny"` 또는 리포트 `systemMessage`) |
| [`hooks/dedup_drift_guard.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/dedup_drift_guard.py) | 복붙 함수 드리프트 감시 (`PreToolUse: Bash`, `if: Bash(git *)`, 545L) | `git commit` 시 내장 `REGISTRY`(39개 함수 × 훅/`../scripts/work_order.py`)에 등재된 복붙 함수들이 AST/본문상 일치하는지 검증해 드리프트 시 커밋 차단 | stdin JSON(`cwd`, `tool_input.command`), `hooks/*.py`, `scripts/work_order.py` | 일치 시 exit `0`; 드리프트 발견 시 exit `2` + 불일치 함수 목록(stderr) |
| [`hooks/permission_auto_allow.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/permission_auto_allow.py) | 읽기 전용 도구·명령 자동 허용 (`PermissionRequest`, 97L) | `Read`/`Glob`/`Grep` 및 메타문자 없는 단순 읽기 명령(`ls`, `pwd`, `cat`, `echo`, `whoami`, `date`, `which`, `head`, `tail`, `wc`, `find`, `git status\|log\|diff\|show\|branch\|remote`)만 자동 승인, 그 외 무응답(기본 프롬프트 위임) | stdin JSON(`tool_name`, `tool_input.command`) | 허용 대상 시 exit `0` + stdout JSON(`hookSpecificOutput` allow); 그 외 무출력 exit `0` |
| [`hooks/auto_stage.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/auto_stage.py) | 편집 파일 자동 스테이징 (`PostToolUse: Edit\|Write`, 73L) | Claude가 수정·작성한 파일이 git 워킹트리 내부이면 `git add -- <path>` 자동 실행(비-git·외부 파일은 조용히 무시) | stdin JSON(`tool_name`, `tool_input.file_path`), `git rev-parse --show-toplevel` | git index 스테이징, exit `0` |

##### ③ 기록·관측·편의 훅 (12개)

| 경로 | 역할 (등록 이벤트·매처) | 동작 | 입력 | 출력 |
| :--- | :--- | :--- | :--- | :--- |
| [`hooks/session_logger.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/session_logger.py) | 세션 영구 JSONL 감사 로그 (`SessionStart`, `UserPromptSubmit`, `PostToolUse`, `SessionEnd`, 146L) | 세션 시작·프롬프트·파일 편집·Bash 명령(비밀값 마스킹)·종료 이벤트를 세션별 JSONL에 기록 | stdin JSON(`hook_event_name`, `session_id`, `cwd`, `prompt`, `tool_name`, `tool_input`, `reason`), env `CC_SESSION_LOG_DIR`, `git rev-parse` | `~/.claude/hooks-logs/sessions/<session_id>.jsonl` append, exit `0` |
| [`hooks/standup_autopilot.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/standup_autopilot.py) | 일일 스탠드업 생성·재주입 (`SessionStart`, `Stop`, `SessionEnd`, 144L) | `session_logger` 로그를 읽어 일일 스탠드업 마크다운 갱신, 다음 `SessionStart(startup)` 때 전날 미해결 항목 재주입 | stdin JSON(`hook_event_name`, `session_id`, `source`), `~/.claude/hooks-logs/sessions/*.jsonl` | `~/.claude/hooks-logs/standup/<date>.md` 갱신, `SessionStart` 시 stdout JSON(`additionalContext`), exit `0` |
| [`hooks/recap_archive.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/recap_archive.py) | 세션 recap 영구 아카이브 & CLI 조회 (`SessionStart`, `SessionEnd`, CLI `query`, 371L) | 트랜스크립트(`~/.claude/projects/`)의 `away_summary` 레코드를 추출해 정리 주기 밖 아카이브에 적재. `recap_archive.py query [--project --since --until --limit --json]` CLI 조회 모드 겸용 | 훅: stdin JSON + `~/.claude/projects/**.jsonl`, env `CC_RECAP_ARCHIVE_DIR`, `CC_RECAP_PROJECTS_DIR`; CLI: `argv` | `~/.claude/hooks-logs/recaps.jsonl` 적재 또는 CLI 조회 결과(stdout), exit `0` |
| [`hooks/dead_end_registry.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/dead_end_registry.py) | 막다른 길 접근 기록·경고 (`UserPromptSubmit`, `PreToolUse: Edit\|Write`, 152L) | 되돌림(revert) 패턴 프롬프트에서 실패 접근을 기록하고, 동일 파일·접근 재편집 전 경고 주입 | stdin JSON(`hook_event_name`, `prompt`, `session_id`, `tool_input.file_path`), `dead-end-registry.jsonl` | `~/.claude/hooks-logs/dead-end-registry.jsonl` append, 재시도 시 stdout JSON/stderr 경고, exit `0` |
| [`hooks/dead_rules_audit.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/dead_rules_audit.py) | CLAUDE.md 규칙 준수 스코어카드 (`SessionStart`, `PostToolUse: Edit\|Write`, `SessionEnd`, 161L) | 프로젝트 규칙 대비 실제 편집 준수/무시 횟수를 집계해 만성 무시 규칙을 훅 승격 후보로 기록 | stdin JSON(`hook_event_name`, `cwd`, `session_id`, `tool_input.file_path`), `CLAUDE.md` | `~/.claude/hooks-logs/dead-rules-audit.jsonl` append, exit `0` |
| [`hooks/nerf_receipts.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/nerf_receipts.py) | 모델별 실패율·편집 반복·토큰 기록기 (`PostToolUse`, `PostToolUseFailure`, `Stop`, 132L) | 도구 성공/실패·수정 churn·트랜스크립트 모델/토큰을 기록해 모델 버전 교체 후 회귀를 감지 | stdin JSON(`hook_event_name`, `session_id`, `tool_name`, `tool_input`, `transcript_path`) | `~/.claude/hooks-logs/nerf-receipts.jsonl` append, exit `0` |
| [`hooks/context_hogs.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/context_hogs.py) | 컨텍스트 소비 리더보드 (`PostToolUse: Read\|Grep\|Glob\|Bash`, 147L) | 도구 결과 크기를 대략적 토큰으로 환산해 파일별 누적 컨텍스트 비용 기록 | stdin JSON(`session_id`, `tool_name`, `tool_input`, `tool_response`) | `~/.claude/hooks-logs/context-hogs.jsonl` append, exit `0` |
| [`hooks/pipeline_trace.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/pipeline_trace.py) | 작업 파이프라인 관측·미계획 수정 경고 (`UserPromptSubmit`, `PostToolUse`, `Stop`, 456L) | plan mode→승인→드래프트→커밋→승격 흐름을 세션별 JSONL로 추적, `Stop` 시 플랜 기록 없는 프로젝트 편집이 있으면 비차단 경고 1회 출력 | stdin JSON(`hook_event_name`, `session_id`, `cwd`, `permission_mode`, `tool_name`, `tool_input`), env `CC_PIPELINE_DIR` | `~/.claude/hooks-logs/pipeline/<session_id>.jsonl` append, 경고 시 stdout JSON(`systemMessage`), exit `0` |
| [`hooks/bounty_board.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/bounty_board.py) | TODO/FIXME/HACK 부채 현상금 (`SessionStart`, `PostToolUse: Edit\|Write`, 179L) | 코드 내 TODO/FIXME/HACK 마커를 나이별 XP 현상금으로 추적하고, 제거 시 XP 지급 알림 주입 | stdin JSON(`hook_event_name`, `tool_input`), `bounty-board.json`, 대상 파일 | `~/.claude/hooks-logs/bounty-board.json` 갱신, stdout JSON(`additionalContext`), exit `0` |
| [`hooks/context_flags.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/context_flags.py) | 세션 상태 플래그 공유 저장소 (`SessionStart`, `PreCompact`, `Stop`, 171L) | Claude Code 페이로드에 없는 세션 상태(`post_compact`, `compact_trigger`, `parallel_session`)를 세션별 JSON 플래그 파일에 기록 | stdin JSON(`hook_event_name`, `session_id`, `source`, `trigger`, `background_tasks`), env `CC_HOOK_FLAGS_DIR` | `~/.claude/hooks-logs/flags/<session_id>.json` 갱신, exit `0` |
| [`hooks/pre_compact_backup.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/pre_compact_backup.py) | 압축 전 트랜스크립트 원본 백업 (`PreCompact`, 65L) | 컨텍스트 압축 직전 `transcript_path`를 바이트 그대로 백업 디렉터리에 복사 | stdin JSON(`session_id`, `transcript_path`) | `~/.claude/hooks-logs/transcript_backups/<session_id>-<UTC>.jsonl` 생성, exit `0` |
| [`hooks/pr_provenance_stamp.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/pr_provenance_stamp.py) | PR 생성 시 작업 출처 스탬프 삽입 (`PreToolUse: Bash`, `if: Bash(gh pr create*)`, 317L) | `session_logger` 로그에서 프롬프트 수·테스트 실행·에이전트 수정 파일 수를 집계해 `gh pr create` 명령 본문에 provenance 블록을 자동 덧붙임 | stdin JSON(`session_id`, `tool_input.command`), `~/.claude/hooks-logs/sessions/<session_id>.jsonl` | exit `0` + stdout JSON(`hookSpecificOutput.updatedInput.command` 재작성) |

#### `hooks/` 공통 지원 파일(2개) 및 테스트 47개 전수

| 경로 | 역할 | 동작 | 입력 | 출력 |
| :--- | :--- | :--- | :--- | :--- |
| [`hooks/conftest.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/conftest.py) | pytest 자동 git 격리 픽스처 (66L) | `autouse=True`로 `GIT_CONFIG_GLOBAL`을 빈 파일로 교체하고 `GIT_CONFIG_NOSYSTEM=1` 설정 및 `GIT_CONFIG_COUNT`/`KEY_n`/`VALUE_n`/`PARAMETERS` 제거(실제 SSH 서명 에이전트·Touch ID 간섭 차단) | pytest 세션, `monkeypatch`, `tmp_path_factory` | 격리된 테스트 git 환경 |
| [`hooks/workflow_guide.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/workflow_guide.md) | 세션 주입 워크플로 안내문 (29L) | 브리핑→계획→사람 키 계획 승인→실행→대상 저장소 규칙→완료 6단계 요약; `install.sh`가 훅 디렉터리에 복사하고 `session_start.py`가 매 세션 주입 | `session_start.py` 읽기 | `additionalContext` 안내 문자열 |
| [`hooks/test_auto_stage.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/test_auto_stage.py) | `auto_stage.py` 테스트 (8 tests, 94L) | git 내부 편집 자동 스테이징·외부/비-git 무동작·오류 경계 검증 | 가짜 페이로드·`tmp_path` | pytest 통과 + 100% 커버리지 |
| [`hooks/test_backlog_commit_scope.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/test_backlog_commit_scope.py) | `backlog_commit_scope.py` 테스트 (77 tests, 837L) | 드래프트 생성(단독/2장)·승격·상태전환·작업순서 커밋 혼입 차단 및 정상 통과 검증 | 임시 git 인덱스·가짜 명령 | pytest 통과 + 100% 커버리지 |
| [`hooks/test_backlog_commit_scope_merge.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/test_backlog_commit_scope_merge.py) | 충돌 병합 면제 통합 테스트 (6 tests, 154L) | 실제 git 충돌 병합(`MERGE_HEAD` 존재) 마무리 커밋 면제 및 실패 시 fail-closed 검증 | 실제 임시 git 저장소 | pytest 통과 |
| [`hooks/test_block_dangerous_commands.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/test_block_dangerous_commands.py) | `block_dangerous_commands.py` 테스트 (32 tests, 184L) | `rm -rf` 변형·위험 명령 패턴 및 `HOOK_SAFETY_LEVEL`별 차단/허용 검증 | 가짜 Bash 페이로드·env | pytest 통과 + 100% 커버리지 |
| [`hooks/test_block_stop_if_dirty.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/test_block_stop_if_dirty.py) | `block_stop_if_dirty.py` 테스트 (21 tests, 211L) | dirty 시 턴 종료 차단, clean/백그라운드 실행 중/비백로그 시 통과 검증 | 가짜 Stop 페이로드·임시 git | pytest 통과 + 100% 커버리지 |
| [`hooks/test_bounty_board.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/test_bounty_board.py) | `bounty_board.py` 테스트 (17 tests, 178L) | TODO/FIXME/HACK 탐지·나이별 XP 산정·제거 시 지급 알림 검증 | 임시 소스 파일·JSON 상태 | pytest 통과 + 100% 커버리지 |
| [`hooks/test_case_insensitive_guard.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/test_case_insensitive_guard.py) | `case_insensitive_guard.py` 테스트 (16 tests, 120L) | 대소문자 불일치 삭제 차단 및 정확 일치/비삭제 통과 검증 | 임시 디렉터리·가짜 rm 명령 | pytest 통과 + 100% 커버리지 |
| [`hooks/test_config_guard.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/test_config_guard.py) | `config_guard.py` 테스트 (48 tests, 679L) | `settings.json`·`hooks/`·`human-signers`·`.mcp.json` 편집/셸 우회 차단 및 `CONFIG_GUARD_ALLOW` 검증 | 가짜 Edit/Write/Bash 페이로드 | pytest 통과 + 100% 커버리지 |
| [`hooks/test_config_watch.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/test_config_watch.py) | `config_watch.py` 테스트 (7 tests, 83L) | ConfigChange 로그 기록·알림 및 `CONFIG_WATCH_BLOCK=true` 차단 검증 | 가짜 ConfigChange 페이로드 | pytest 통과 + 100% 커버리지 |
| [`hooks/test_conftest_git_isolation.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/test_conftest_git_isolation.py) | `conftest.py` 격리 자가 검증 (3 tests, 133L) | 오염된 git 서명 설정이 내부 pytest 세션에서 차단되는지 검증 | 오염 환경변수 + 서브 pytest | pytest 통과 |
| [`hooks/test_context_flags.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/test_context_flags.py) | `context_flags.py` 테스트 (20 tests, 180L) | `SessionStart`/`PreCompact`/`Stop`별 세션 플래그 JSON 기록 검증 | 가짜 이벤트 페이로드 | pytest 통과 + 100% 커버리지 |
| [`hooks/test_context_hogs.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/test_context_hogs.py) | `context_hogs.py` 테스트 (12 tests, 148L) | 도구 응답 크기→토큰 추정·파일별 귀속 로그 기록 검증 | 가짜 PostToolUse 페이로드 | pytest 통과 + 100% 커버리지 |
| [`hooks/test_dead_end_registry.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/test_dead_end_registry.py) | `dead_end_registry.py` 테스트 (12 tests, 143L) | 되돌림 프롬프트 등록 및 동일 접근 재편집 전 경고 검증 | 가짜 프롬프트·Edit 페이로드 | pytest 통과 + 100% 커버리지 |
| [`hooks/test_dead_rules_audit.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/test_dead_rules_audit.py) | `dead_rules_audit.py` 테스트 (11 tests, 124L) | CLAUDE.md 규칙 파싱·준수/무시 스코어카드 집계 검증 | 임시 CLAUDE.md·이벤트 | pytest 통과 + 100% 커버리지 |
| [`hooks/test_dedup_drift_guard.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/test_dedup_drift_guard.py) | `dedup_drift_guard.py` 테스트 (48 tests, 880L) | AST/본문 드리프트 감지, 정상 커밋 통과, REGISTRY 예외 경계 검증 | 임시 훅 사본들 | pytest 통과 + 100% 커버리지 |
| [`hooks/test_dedup_registry.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/test_dedup_registry.py) | 복붙 함수 일치 계약 테스트 (1 test, 71L) | 실제 `hooks/*.py`·`scripts/work_order.py` 간 REGISTRY 39개 함수 동일성 상시 검증 | 저장소 실물 파일들 | 드리프트 0건 검증 |
| [`hooks/test_hook_registration_contract.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/test_hook_registration_contract.py) | 등록 계약 테스트 (12 tests, 455L) | `settings.hooks.json`의 이벤트·matcher·`if` 필터가 각 훅 구현 및 우회 방지 정책과 일치하는지 검증 | `settings.hooks.json`, `hooks/*.py` | 등록-구현 정합성 검증 |
| [`hooks/test_hook_runtime_contract.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/test_hook_runtime_contract.py) | 런타임 계약 테스트 (8 tests, 365L) | 모든 훅을 설치본 형태(`python3 <hook>.py`)로 서브프로세스 실행해 비정상 stdin·종료코드 검증 | 실제 서브프로세스 | 런타임 안전성 검증 |
| [`hooks/test_human_signature.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/test_human_signature.py) | SSH 키 지문 서명 검증 테스트 (18 tests, 590L) | 실제 `ssh-keygen` 키쌍·임시 git 저장소로 `Plan-Approved: <ID>`의 `%GK` 지문·`human-signers` 핀닝 검증 | 임시 SSH 키 + git 저장소 | 서명 게이트 보안 검증 |
| [`hooks/test_instructions_audit.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/test_instructions_audit.py) | `instructions_audit.py` 테스트 (15 tests, 144L) | 숨은 유니코드·bidi·적대적 지시 탐지, 락 파일 잠금 및 후속 차단 검증 | 악성/정상 지침 문자열 | pytest 통과 + 100% 커버리지 |
| [`hooks/test_nerf_receipts.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/test_nerf_receipts.py) | `nerf_receipts.py` 테스트 (15 tests, 196L) | 모델·토큰·실패율·수정 churn 기록 및 경계 검증 | 가짜 트랜스크립트·이벤트 | pytest 통과 + 100% 커버리지 |
| [`hooks/test_permission_auto_allow.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/test_permission_auto_allow.py) | `permission_auto_allow.py` 테스트 (8 tests, 81L) | 읽기 전용 도구/단순 명령 허용 및 메타문자·쓰기 명령 무응답 검증 | 가짜 PermissionRequest | pytest 통과 + 100% 커버리지 |
| [`hooks/test_pipeline_trace.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/test_pipeline_trace.py) | `pipeline_trace.py` 테스트 (43 tests, 520L) | 파이프라인 단계 기록·미계획 수정 Stop 1회 경고·비차단 검증 | 가짜 이벤트 시퀀스 | pytest 통과 + 100% 커버리지 |
| [`hooks/test_pr_provenance_stamp.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/test_pr_provenance_stamp.py) | `pr_provenance_stamp.py` 테스트 (27 tests, 346L) | `gh pr create` 명령 재작성(`updatedInput`)·세션 로그 집계·인용 안전성 검증 | 가짜 세션 로그·gh 명령 | pytest 통과 + 100% 커버리지 |
| [`hooks/test_pre_commit_check.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/test_pre_commit_check.py) | `pre_commit_check.py` 테스트 (32 tests, 343L) | `task/<ID>` 브랜치 강제·`testCommand` 실행 성공/실패·백로그 전용 예외 검증 | 임시 git·가짜 testCommand | pytest 통과 + 100% 커버리지 |
| [`hooks/test_pre_compact_backup.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/test_pre_compact_backup.py) | `pre_compact_backup.py` 테스트 (6 tests, 76L) | 압축 전 트랜스크립트 바이트 동일 백업 및 누락 파일 처리 검증 | 임시 트랜스크립트 파일 | pytest 통과 + 100% 커버리지 |
| [`hooks/test_pre_git_safety_check.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/test_pre_git_safety_check.py) | `pre_git_safety_check.py` 테스트 (71 tests, 865L) | main push/force-push, destructive git/gh, 절대경로·compound 우회 차단 검증 | 71종 git/gh 명령 케이스 | pytest 통과 + 100% 커버리지 |
| [`hooks/test_pre_push_check.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/test_pre_push_check.py) | `pre_push_check.py` 테스트 (37 tests, 407L) | Done+finalSummary 충족 시 허용, 미완료·요약 누락·비-task 브랜치 차단 검증 | 가짜 backlog JSON·git | pytest 통과 + 100% 커버리지 |
| [`hooks/test_pre_push_coverage_check.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/test_pre_push_coverage_check.py) | `pre_push_coverage_check.py` 테스트 (47 tests, 631L) | 언어 감지·`coverageCommand` 필수·리포트 신선도·JSONL 기록·deny 페이로드 검증 | 임시 프로젝트·리포트 | pytest 통과 + 100% 커버리지 |
| [`hooks/test_protect_secrets.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/test_protect_secrets.py) | `protect_secrets.py` 테스트 (21 tests, 136L) | `.env`/SSH키/클라우드 자격증명 읽기·편집·delegation sink 차단 검증 | 가짜 Read/Edit/Bash | pytest 통과 + 100% 커버리지 |
| [`hooks/test_protect_tests.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/test_protect_tests.py) | `protect_tests.py` 테스트 (18 tests, 147L) | 테스트 삭제·이름변경·skip/xfail 삽입 차단 및 정상 수정 허용 검증 | 가짜 Bash/Edit/Write | pytest 통과 + 100% 커버리지 |
| [`hooks/test_recap_archive.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/test_recap_archive.py) | `recap_archive.py` 테스트 (37 tests, 514L) | `away_summary` 추출·중복 제거 적재 및 `query` CLI 필터(`--project`/`--since`/`--until`/`--limit`/`--json`) 검증 | 임시 트랜스크립트·CLI 인자 | pytest 통과 + 100% 커버리지 |
| [`hooks/test_require_active_task.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/test_require_active_task.py) | `require_active_task.py` 테스트 (26 tests, 289L) | In Progress 존재·`backlog task view` 열람 확인·프로젝트 밖 경로 제외 검증 | 임시 트랜스크립트·git | pytest 통과 + 100% 커버리지 |
| [`hooks/test_require_coverage_on_done.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/test_require_coverage_on_done.py) | `require_coverage_on_done.py` 테스트 (16 tests, 252L) | `-s Done` 트리거 파싱·언어별 `coverageCommand` 필수·리포트 판정 검증 | 가짜 Bash 명령·프로젝트 | pytest 통과 + 100% 커버리지 |
| [`hooks/test_require_design_propagation.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/test_require_design_propagation.py) | `require_design_propagation.py` 테스트 (50 tests, 816L) | `장 대응표` 동적 파싱, `Refs:` 커밋·`Propagation-None:` 증거 판정, 깨진 표 차단 검증 | 다중 임시 git 저장소 | pytest 통과 + 100% 커버리지 |
| [`hooks/test_require_draft_first.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/test_require_draft_first.py) | `require_draft_first.py` 테스트 (12 tests, 152L) | `backlog task create` 명령 위치 차단 및 문자열 인자 오탐 방지 검증 | 가짜 Bash 명령 | pytest 통과 + 100% 커버리지 |
| [`hooks/test_require_implementation_plan.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/test_require_implementation_plan.py) | `require_implementation_plan.py` 테스트 (44 tests, 722L) | SOAP 계획/AC/DoD 검증, `draft promote`·`-s "In Progress"` 서명 게이트 및 경계 검증 | 임시 카드·git 커밋 | pytest 통과 + 100% 커버리지 |
| [`hooks/test_require_stage_committed.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/test_require_stage_committed.py) | `require_stage_committed.py` 테스트 (21 tests, 260L) | 미커밋 `backlog/` 변경 시 다음 단계 명령 차단 및 clean 통과 검증 | 임시 git·단계 명령 | pytest 통과 + 100% 커버리지 |
| [`hooks/test_require_test_first.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/test_require_test_first.py) | `require_test_first.py` 테스트 (57 tests, 654L) | `testFirst` opt-in 시 AC(`<ID>#<n>`)·규칙(`<ID>#B<k>`)·DoD 표식 검사 및 Done 게이트 검증 | 임시 소스/테스트·카드 | pytest 통과 + 100% 커버리지 |
| [`hooks/test_require_test_layout.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/test_require_test_layout.py) | `require_test_layout.py` 테스트 (48 tests, 592L) | 테스트 파일 3단 레이아웃(헤더→AC/DoD→Coverage) 위반 차단 및 기존 파일 경고 검증 | 가짜 Edit/Write 내용 | pytest 통과 + 100% 커버리지 |
| [`hooks/test_require_work_order.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/test_require_work_order.py) | `require_work_order.py` 테스트 (18 tests, 283L) | `work-order.md` 부재·해시 불일치 시 승격/착수 차단 및 최신 통과 검증 | 임시 태스크·`work-order.md` | pytest 통과 + 100% 커버리지 |
| [`hooks/test_reserved_tag_guard.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/test_reserved_tag_guard.py) | `reserved_tag_guard.py` 테스트 (30 tests, 218L) | 하네스 예약 태그 탐지 차단 및 `stop_hook_active` 루프 방지 검증 | 가짜 Stop 메시지 | pytest 통과 + 100% 커버리지 |
| [`hooks/test_session_logger.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/test_session_logger.py) | `session_logger.py` 테스트 (11 tests, 138L) | 4개 이벤트 JSONL 기록·비밀 마스킹·경로 오버라이드 검증 | 가짜 이벤트·env | pytest 통과 + 100% 커버리지 |
| [`hooks/test_session_start.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/test_session_start.py) | `session_start.py` 테스트 (11 tests, 135L) | 모든 세션 `workflow_guide.md` 주입 + backlog 프로젝트 공식 안내/무결성 주입 검증 | 임시 프로젝트·가짜 `backlog` | pytest 통과 + 100% 커버리지 |
| [`hooks/test_standup_autopilot.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/test_standup_autopilot.py) | `standup_autopilot.py` 테스트 (10 tests, 132L) | 세션 로그 기반 스탠드업 생성 및 다음날 미해결 항목 재주입 검증 | 임시 세션 로그 | pytest 통과 + 100% 커버리지 |
| [`hooks/test_target_repo.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/test_target_repo.py) | 대상 저장소 판정 계약 테스트 (35 tests, 803L) | `cd`/`git -C`/타 저장소 파일 편집 시 세션 cwd가 아니라 대상 저장소로 판정하는지 훅 사본마다 검증 | 다중 임시 저장소 | 크로스-레포 판정 일관성 검증 |
| [`hooks/test_workflow_guide.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/test_workflow_guide.py) | 워크플로 안내문·설치 계약 테스트 (15 tests, 329L) | `workflow_guide.md` 내용·길이·README 대응, `session_start.py` 배달, `install.sh`의 `CLAUDE.md` 비수정 검증 | `workflow_guide.md`, `install.sh`, `session_start.py` | 안내문 배달 계약 검증 |

#### `design/` (28개 전수) 및 `backlog/` 요약

| 경로 | 역할 | 동작 | 입력 | 출력 |
| :--- | :--- | :--- | :--- | :--- |
| [`design/README.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/design/README.md) (79L) | 컴포넌트 설계 문서 목차 | 5문서·부록 색인과 작성 상태 제공 | 독자 열람 | 장별 내비게이션 |
| [`design/00-문서-정보.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/design/00-문서-정보.md) (92L) | 문서 정보 *(작성됨)* | 컴포넌트 설계 위치·구성·상위 `00-문서-정보` 대응 명시 | 상위 전파 | 컴포넌트 문서 규약 |
| [`design/1-제안서/01-배경과-문제.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/design/1-제안서/01-배경과-문제.md) (83L) | 제안서 1.01 *(작성됨)* | `claude-code-agile-hooks` 배경 및 해결 문제 서술 | 상위 제안서 | 컴포넌트 배경 명세 |
| [`design/1-제안서/02-원칙.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/design/1-제안서/02-원칙.md) (33L) · [`03-목표와-범위.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/design/1-제안서/03-목표와-범위.md) (28L) · [`04-기대-효과와-리스크.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/design/1-제안서/04-기대-효과와-리스크.md) (27L) | 제안서 1.02~1.04 *(자리표시)* | `TASK-65`에서 현행 동작 기준 작성 예정인 3개 장 골격 | 상위 전파 | 제안서 자리표시 |
| [`design/2-요구사항-명세서/01-이해관계자와-운영-환경.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/design/2-요구사항-명세서/01-이해관계자와-운영-환경.md) (27L) · [`02-도메인-모델.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/design/2-요구사항-명세서/02-도메인-모델.md) (27L) · [`03-기능-요구사항.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/design/2-요구사항-명세서/03-기능-요구사항.md) (28L) · [`04-품질-요구사항.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/design/2-요구사항-명세서/04-품질-요구사항.md) (28L) | 요구사항 명세서 2.01~2.04 *(자리표시)* | 상위 `RAIL` 요구사항을 상속할 4개 장 골격 | 상위 요구사항 | 요구사항 자리표시 |
| [`design/3-아키텍처-설계서/01-시스템-구성.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/design/3-아키텍처-설계서/01-시스템-구성.md) (144L) | 아키텍처 3.01 *(작성됨)* | 11개 이벤트 × 3가지 성격(절차·게이트·관측) 훅 배치와 `01-three-natures.svg` 설명 | 구현 훅·`settings.hooks.json` | 시스템 구성 명세 |
| [`design/3-아키텍처-설계서/02-동작-명세.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/design/3-아키텍처-설계서/02-동작-명세.md) (28L) · [`03-컴포넌트-명세.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/design/3-아키텍처-설계서/03-컴포넌트-명세.md) (28L) · [`04-인터페이스-계약.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/design/3-아키텍처-설계서/04-인터페이스-계약.md) (28L) · [`05-설계-결정.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/design/3-아키텍처-설계서/05-설계-결정.md) (24L) | 아키텍처 3.02~3.05 *(자리표시)* | 훅 동작·컴포넌트·계약·결정을 채울 4개 장 골격 | 구현 현황 | 아키텍처 자리표시 |
| [`design/4-구현-계획서/01-마일스톤과-작업-분해.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/design/4-구현-계획서/01-마일스톤과-작업-분해.md) (26L) · [`02-수용-기준과-검증.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/design/4-구현-계획서/02-수용-기준과-검증.md) (26L) | 구현 계획서 4.01~4.02 *(자리표시)* | 마일스톤·수용 기준 골격 | 백로그 계획 | 계획 자리표시 |
| [`design/4-구현-계획서/03-미결-사항.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/design/4-구현-계획서/03-미결-사항.md) (125L) | 구현 계획서 4.03 — 미결 사항 *(작성됨)* | 훅 시스템 미결 사항(`Q-n`) 추적 목록 | 미확정 쟁점 | 미결 사항 목록 |
| [`design/5-구현-결과-보고서/01-산출물.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/design/5-구현-결과-보고서/01-산출물.md) (25L) · [`02-수용-기준-판정.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/design/5-구현-결과-보고서/02-수용-기준-판정.md) (25L) · [`03-계획-대비-편차.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/design/5-구현-결과-보고서/03-계획-대비-편차.md) (24L) · [`04-후속-과제.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/design/5-구현-결과-보고서/04-후속-과제.md) (24L) · [`부록-용어집.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/design/부록-용어집.md) (26L) · [`부록-참고-문헌.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/design/부록-참고-문헌.md) (27L) | 보고서 5.01~5.04 & 부록 2종 *(자리표시)* | 구현 결과 및 용어·문헌 부록 골격 | 완료 결과 | 보고서·부록 자리표시 |
| [`design/build-diagrams.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/design/build-diagrams.py) | 컴포넌트 다이어그램 빌더 | `design/diagrams/*.dot`을 라이트/다크 CSS 변수 SVG로 렌더 | `design/diagrams/01-three-natures.dot` | `design/diagrams/01-three-natures.svg` |
| [`design/diagrams/_common.gv`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/design/diagrams/_common.gv) | 센티넬 팔레트 참고 파일 | 상위 `_common.gv`와 바이트 동일 | 없음 | 색상 규약 참고 |
| [`design/diagrams/01-three-natures.dot`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/design/diagrams/01-three-natures.dot) / [`.svg`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/design/diagrams/01-three-natures.svg) | 11이벤트×3성격 매핑 다이어그램 원본 / 생성 SVG | ① 절차 강제(9) · ② 품질/안전 게이트(12) · ③ 기록/관측(12) 총 33개 훅과 11개 이벤트 연결 표현 | DOT 원본 → `build-diagrams.py` | `3.01` 임베드 SVG *(실제 39개 대비 구버전 33개)* |
| [`backlog/`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/backlog) | 백로그 운영 데이터 | `config.yml`(`task_prefix: "task"`), `work-order.md`(미완료 8건 2단계), `decisions/` 15건(`decision-2` REGISTRY, `decision-3` 완전 독립형, `decision-12` AC TDD, `decision-14` `Plan-Approved`, `decision-15` 설계 전파), `docs/` 4건, `drafts/` 10건(syscall 샌드박스·gitleaks·gh API 차단 검토 등), `milestones/` 3건(`m-0`~`m-2`), `tasks/` **77건**(Done 69, To Do 8: `TASK-64~70, 73`), `completed/` 0건 | `backlog` CLI · `work_order.py` | 작업 이력·ADR·작업 순서 |

### 3.4 연결된 `~/githubs/bin/*` CLI 및 특이사항
- **연결 CLI**:
  - [`~/githubs/bin/agile-hooks-install`](file:///Users/coralstay/githubs/bin/agile-hooks-install) → `install.sh`
  - [`~/githubs/bin/work-order`](file:///Users/coralstay/githubs/bin/work-order) → `scripts/work_order.py`
- **특이사항**:
  1. **문서-코드 훅 수 불일치**: 실제 `hooks/` 실행 훅은 **39개**(`settings.hooks.json`에 59건 등록, README 표에도 39개 전부 등재)이지만, `README.md` 본문 서두는 옛 숫자 **"34개(9+25)"**, `design/diagrams/01-three-natures.dot`은 <strong>"33개(9+12+12)"</strong>로 남아 있습니다(`TASK-65`에서 현행화 예정).
  2. **서명 판정 진화(TASK-72)**: `require_implementation_plan.py`는 더 이상 프로젝트 `.claude-code-agile-hooks.json`의 `humanSigners`를 신뢰하지 않고, `config_guard.py`가 보호하는 `~/.claude/hooks/claude-code-agile-hooks/human-signers`의 SSH 공개키 지문(`SHA256:...`)만 신뢰합니다.
  3. **로컬 잔존 산출물**: `.coverage`, `hooks/.coverage`, `coverage.xml`, `.claude-code-agile-hooks/coverage-log.jsonl`, 구 명칭 `.claude-rails/coverage-log.jsonl`이 `.gitignore` 상태로 로컬 워킹트리에 존재합니다.

---

## 4. `components/coding-agent-git-commit-tool` (커밋 포맷·귀속 트레일러 레이어)

### 4.1 개요
- **경로**: [`~/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool)
- **목적**: 이전 이름 `git-format` → `git-logbook` → `git-trail` → `coding-agent-git-commit-tool`(`decision-25, 26, 29`). 커밋 생성 전 `--no-verify`로도 우회 불가능한 단일 훅 `prepare-commit-msg`로 커밋 메시지 규칙을 강제하고, 통과한 커밋에 출처·귀속 트레일러(`Task-Id`, `AI-Agent`, `Co-Authored-By`, `Hooks-Commit`, 사람 커밋 전용 `Signed-off-by`)를 자동 삽입합니다.
- **범위 경계**: 언어별 lint(`decision-23`)와 토큰·툴콜 계량(`decision-31`, GF-146)을 모두 제거해 순수 **커밋 포맷·출처 기록 레이어**로 단순화했습니다. 배포 방식도 `decision-32`로 저장소 커밋형 `.githooks/` 공용 디스패처 + 플러그인 구조로 전환했습니다.

### 4.2 전체 디렉터리 트리 (최하단 말단 파일 전수)

```text
coding-agent-git-commit-tool/
├── .claude/
│   ├── commands/
│   │   └── review-full.md                         # 저장소 종합 리뷰 슬래시 커맨드 정의
│   └── worktrees/                                 # 빈 디렉터리
├── .claude-code-agile-hooks.json
├── .github/
│   └── workflows/
│       └── test.yml
├── .gitignore
├── .gitmessage
├── .mailmap
├── .opensource/
│   ├── Backlog.md -> ~/githubs/opensource/in-use/Backlog.md/v1.55.3
│   └── ruff -> ~/githubs/opensource/in-use/ruff/0.16.5
├── .source-header.json
├── .tool-versions
├── CLAUDE.md
├── LICENSE
├── README.md
├── install.sh                                     # bin/git-commit-tool 원본
├── githooks/                                      # 대상 저장소 .githooks/ 배포 템플릿
│   ├── pre-commit                                 # 공용 디스패처 (prepare-commit-msg와 바이트 동일)
│   ├── pre-commit.d/
│   │   └── 20-source-header                       # source-header 연동 플러그인
│   ├── prepare-commit-msg                         # 공용 디스패처
│   └── prepare-commit-msg.d/
│       └── 10-commit-format                       # git-commit-tool hook 호출 플러그인
├── hooks/                                         # 실제 훅 로직 본체
│   ├── gitformat.conf
│   ├── prepare-commit-msg
│   └── readme.md
├── template/                                      # 레거시 init.templateDir 잔존 (.gitignore: /template/hooks/)
│   └── hooks/
│       ├── gitformat.conf -> .../hooks/gitformat.conf
│       ├── prepare-commit-msg -> .../hooks/prepare-commit-msg
│       └── readme.md -> .../hooks/readme.md
├── tests/                                         # Python 표준 unittest 23개 전수
│   ├── isolated_repo.py                           # 블랙박스 임시 git 저장소 테스트 헬퍼
│   ├── test_branch_task_id_required.py
│   ├── test_config_file_unreadable.py
│   ├── test_config_keys_match_hooks.py
│   ├── test_editor_commit_rejected.py
│   ├── test_end_to_end_commit.py
│   ├── test_format_only_trailers.py
│   ├── test_githooks_commit_format.py
│   ├── test_githooks_dispatcher.py
│   ├── test_githooks_source_header.py
│   ├── test_install_githooks.py
│   ├── test_install_script.py
│   ├── test_message_format_enforced.py
│   ├── test_migrate_githooks.py
│   ├── test_non_utf8_locale.py
│   ├── test_python3_missing.py
│   ├── test_replay_commits_untouched.py
│   ├── test_shell_metacharacters_safe.py
│   ├── test_trailer_ai_attribution.py
│   ├── test_trailer_hooks_commit.py
│   ├── test_trailer_key_dedup.py
│   ├── test_trailer_task_id.py
│   └── test_verify_bypass_detection.py
├── design/
│   ├── README.md
│   ├── 00-문서-정보.md
│   ├── build-diagrams.py
│   ├── 부록-용어집.md
│   ├── 부록-참고-문헌.md
│   ├── 1-제안서/
│   │   ├── 01-배경과-문제.md
│   │   ├── 02-원칙.md
│   │   ├── 03-목표와-범위.md
│   │   └── 04-기대-효과와-리스크.md
│   ├── 2-요구사항-명세서/
│   │   ├── 01-이해관계자와-운영-환경.md
│   │   ├── 02-도메인-모델.md
│   │   ├── 03-기능-요구사항.md
│   │   └── 04-품질-요구사항.md
│   ├── 3-아키텍처-설계서/
│   │   ├── 01-시스템-구성.md
│   │   ├── 02-동작-명세.md
│   │   ├── 03-컴포넌트-명세.md
│   │   ├── 04-인터페이스-계약.md
│   │   └── 05-설계-결정.md
│   ├── 4-구현-계획서/
│   │   ├── 01-마일스톤과-작업-분해.md
│   │   ├── 02-수용-기준과-검증.md
│   │   └── 03-미결-사항.md
│   ├── 5-구현-결과-보고서/
│   │   ├── 01-산출물.md
│   │   ├── 02-수용-기준-판정.md
│   │   ├── 03-계획-대비-편차.md
│   │   └── 04-후속-과제.md
│   └── diagrams/
│       ├── _common.gv
│       ├── 01-commit-flow.dot
│       └── 01-commit-flow.svg
└── backlog/
    ├── .locks/
    ├── config.yml                                 # task_prefix: "GF"
    ├── readme.md
    ├── work-order.md
    ├── archive/
    │   ├── readme.md
    │   ├── drafts/                                # 6개 (draft-15~18, 22~23)
    │   ├── milestones/                            # 2개 (m-1, m-2)
    │   └── tasks/                                 # 7개 (gf-42, gf-42.1 ~ gf-42.6)
    ├── completed/                                 # 2개 + readme.md
    │   ├── readme.md
    │   ├── gf-43 - checks-cpp.sh·sql.sh의-NUL-safe-파일목록-수집-패턴-중복-제거.md
    │   └── gf-114 - 다른-AI-코딩-도구용-Tokens-Used-Tool-Calls-실측-채널-지원-검토.md
    ├── decisions/                                 # 32개 ADR (decision-1 ~ decision-32) + readme.md
    ├── docs/                                      # 22개 레퍼런스·실측 문서 (doc-1 ~ doc-22) + readme.md
    ├── drafts/                                    # 4개 (draft-18 ~ draft-21) + readme.md
    ├── milestones/                                # 3개 (m-0, m-3, m-4) + readme.md
    └── tasks/                                     # 147개 태스크 카드 + readme.md (Done 140, In Progress 1, To Do 6)
        ├── readme.md
        ├── gf-1 - gitmessage-commit.template-작성.md
        ├── ... (네이밍: gf-<N> - <한글-제목>.md; 진행중 gf-150, 대기 gf-130~134·151)
        └── gf-151 - pre-push-플러그인-서명-없는-커밋과-수동-검증-게이트를-통과하지-못한-Done-카드의-push를-git-단계에서-거부.md
```

### 4.3 디렉터리 및 말단 파일별 역할·동작·입출력

#### 루트 설정·설치기·CI·문서·`.claude/`·`.opensource/` (전수)

| 경로 | 역할 | 동작 | 입력 | 출력 |
| :--- | :--- | :--- | :--- | :--- |
| [`install.sh`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/install.sh) | POSIX sh 설치·마이그레이션·훅 진입점 (`bin/git-commit-tool` 원본, 383L) | ① `gitformat.conf`·`python3` fail-closed 가드 ② `hook prepare-commit-msg` 시 `hooks/prepare-commit-msg` 절대경로 exec ③ `install`: 기존 `core.hooksPath`/비링크 `.git/hooks/*` 충돌 시 중단, 없으면 `.githooks/`(디스패처+선택 `--plugins`) 멱등 복사 및 `core.hooksPath=.githooks`·`commit.template` 설정 ④ `migrate`: 옛 `hooks/` 직접 연결을 `.githooks/`로 이전 (`--global`은 `decision-32` 폐지로 거부) | `install\|migrate [--plugins commit-format,source-header] [target-dir]` 또는 `hook prepare-commit-msg <args...>` | `<target>/.githooks/*` 생성, git config 갱신, 안내(stdout)/오류(stderr), exit `0`/`1` |
| [`.gitmessage`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/.gitmessage) | Git 커밋 메시지 주석 템플릿 | `[type][subsystem] <description>` 형식, 50/72자 제한, 11개 허용 type, 트레일러 예시 안내(`GF-132`에서 제거 예정) | `git config commit.template` 설정 | 커밋 메시지 작성 참고 주석 |
| [`.github/workflows/test.yml`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/.github/workflows/test.yml) | 개발용 CI 워크플로 | `static-analysis`: `shellcheck -s sh`(`install.sh`, `githooks/*` 디스패처) + 셔뱅 탐색 포함 `ruff check`; `tests`: `unittest` 직접 경로 1회 + `GITFORMAT_TEST_VIA_GITHOOKS=1` 플러그인 경로 1회(총 2모드) 실행 | Git push/PR | 정적 분석 및 2모드 테스트 통과/실패 |
| [`CLAUDE.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/CLAUDE.md) | 저장소 작업 지침 (68L) | Backlog.md 지침, `decision` 대체 계보 본문 확인 관례, POSIX sh 안전 패턴(`readonly` 2줄 분리, 파이프 왼쪽 실패 미삼킴) 명시 | Claude Code 세션 로드 | 코딩·리뷰 규범 |
| [`.claude/commands/review-full.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/.claude/commands/review-full.md) | `/review-full` 리뷰 프롬프트 | 저장소 전체를 재정독해 9개 섹션 HTML 아티팩트 리포트를 갱신하는 절차 정의 *(구 명칭 `git-trail`/`.bats` 흔적 포함)* | 사용자 `/review-full` 호출 | 종합 리뷰 아티팩트 지시 |
| `.claude/worktrees/` | 빈 작업트리 디렉터리 | Claude Code 작업트리 슬롯(비어 있음) | 없음 | 없음 |
| [`.claude-code-agile-hooks.json`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/.claude-code-agile-hooks.json) | 프로젝트 훅 설정 | `{"humanSigners": ["human"]}` 정의 | 애자일 훅 | 프로젝트 설정 |
| [`.gitignore`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/.gitignore) | Git 추적 제외 규칙 | `/template/hooks/`, `.claude/`, `.tool-versions`, `.env*`, `__pycache__/`, `*.swp` 제외 | Git 워킹트리 | 로컬 환경·캐시 제외 |
| [`.mailmap`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/.mailmap) | Git 작성자 매핑 | 2026-11-06 이후 빈 주석 상태 유지 | `git log` | 신원 매핑(변환 없음) |
| [`.source-header.json`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/.source-header.json) | `source-header` 검사 범위 설정 | `**` 포함, `README.md`/`readme.md`/`CLAUDE.md`/`backlog/**`/`.opensource/**`/`githooks/**` 제외 | `source-header` CLI | 헤더 검사 대상 필터링 |
| [`.tool-versions`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/.tool-versions) | asdf·오픈소스 버전 고정 | `nodejs lts`, `python 3.12.13`, `uv 0.12.9` + `@oss` `ruff 0.16.5`, `Backlog.md v1.55.3` | 로컬 개발 환경 | 런타임·도구 버전 고정 |
| [`.opensource/{Backlog.md,ruff}`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/.opensource) | 오픈소스 로컬 링크 2개 | `~/githubs/opensource/in-use/{Backlog.md/v1.55.3,ruff/0.16.5}` 심볼릭 링크 | 로컬 린트·백로그 참조 | 로컬 업스트림 연결 |
| [`README.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/README.md) | 저장소 사용 설명서 | 커밋 포맷 규칙, AI 귀속 트레일러, 설치·마이그레이션 가이드, 필요조건(`git + python3`) 정리 | 사용자/에이전트 열람 | 사용 가이드 |
| [`LICENSE`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/LICENSE) | 라이선스 전문 | GNU AGPL-3.0-only 전문 | 없음 | 법적 배포 조건 고지 |

#### `githooks/`, `hooks/`, `template/hooks/` 핵심 기능 파일 (10개 전수)

| 경로 | 역할 | 동작 | 입력 | 출력 |
| :--- | :--- | :--- | :--- | :--- |
| [`githooks/`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/githooks) | 대상 저장소 `.githooks/` 배포 템플릿 | `install.sh`가 대상 저장소 `.githooks/`에 복사하는 공용 디스패처와 플러그인 보관 | `install.sh` 복사 | 대상 저장소 커밋용 훅 디렉터리 |
| [`githooks/pre-commit`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/githooks/pre-commit) | 공용 Git 훅 디스패처 (`pre-commit`) | 자기 파일명(`$0`) 기준 `pre-commit.d/*`를 이름순 실행, 비실행 파일 경고 후 건너뜀, 종료코드 `127`(PATH 부재)은 경고 후 통과(CI 강제), 그 외 non-zero는 즉시 중단 | Git `pre-commit` 인자(`"$@"`), `pre-commit.d/*` | 첫 실패 플러그인 종료코드 또는 `0`, 경고(stderr) |
| [`githooks/pre-commit.d/20-source-header`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/githooks/pre-commit.d/20-source-header) | `source-header` 훅 플러그인 | `exec source-header hook pre-commit` 한 줄 위임(`source-header` 미설치 머신에서는 exit `127`로 디스패처가 경고 후 건너뜀) | PATH의 `source-header`, 스테이징 파일 | `source-header` 검사 결과(exit `0`/non-zero/`127`) |
| [`githooks/prepare-commit-msg`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/githooks/prepare-commit-msg) | 공용 Git 훅 디스패처 (`prepare-commit-msg`) | `githooks/pre-commit`과 바이트 동일. `prepare-commit-msg.d/*`를 순서대로 실행하며 `"$@"` 전달 | Git `prepare-commit-msg` 인자(`<msgfile> [source] [ref]`) | 플러그인 종료코드 또는 `0`, 경고(stderr) |
| [`githooks/prepare-commit-msg.d/10-commit-format`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/githooks/prepare-commit-msg.d/10-commit-format) | 커밋 포맷 플러그인 | `exec git-commit-tool hook prepare-commit-msg "$@"` 호출로 본체 훅 실행 | `"$@"`(`<msgfile> [source] [ref]`), PATH의 `git-commit-tool` | `hooks/prepare-commit-msg` 종료코드(`0`/`1`) 또는 `127` |
| [`hooks/`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/hooks) | 실제 훅 본체·설정 디렉터리 | `install.sh hook prepare-commit-msg`가 실행하는 본체 스크립트와 내부 기본값 파일 보관 | `git-commit-tool hook` | 커밋 검증·트레일러 부착 실행 |
| [`hooks/prepare-commit-msg`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/hooks/prepare-commit-msg) | 커밋 규칙 검증·트레일러 삽입 본체 (Python 3 stdlib, 786L) | UTF-8 강제 출력 + `gitformat.conf` 가드 후 4단계 순차 실행: ① 재생·병합 면제(`source` in `merge`/`squash` 또는 `MERGE/CHERRY_PICK/REBASE/REVERT_HEAD`) ② 에디터 경로 거부(비주석 줄 0개 시 차단) ③ 메시지 검증(`[type][subsystem]` 형식·`Revert`/`Reapply` 예외, 제목 50자·본문 72자·등록 트레일러 줄 예외, 빈 줄, `Fixes:` 실재 해시, 브랜치 `<prefix>-<N>` 강제·예외 브랜치 합집합, 비-Claude AI `gitformat.aiModel` 화이트리스트 게이트) ④ 키 단위 중복 검사 후 `git interpret-trailers --in-place`로 `Task-Id`, `AI-Agent`(`<tool>/<ver> (<model>)`, Claude는 트랜스크립트 마지막 200줄에서 실측·fail-open), `Co-Authored-By`(claude-code만), `Hooks-Commit`(클론 HEAD), `Signed-off-by`(사람 커밋만) 삽입 | `argv[1]=<msgfile>`, `argv[2]=[source]`, `gitformat.conf`, 로컬 git config(`taskPrefix`, `branchExempt`, `aiModel`), env `AI_AGENT`·`CLAUDE_CODE_SESSION_ID`·`PWD`·`HOME`, `~/.claude/projects/<slug>/<sid>.jsonl` | `<msgfile>` 인플레이스 트레일러 삽입 + exit `0`; 위반·설정 오류 시 stderr 메시지 + exit `1` |
| [`hooks/gitformat.conf`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/hooks/gitformat.conf) | 내부 기본값 상수 파일(git config 형식) | `taskPrefixDefault=GF`, `branchExempt`(4개), `aiToolClaudeCode=claude-code`, `coAuthoredBy`, `knownModel`(8개), 허용 `type`(11개), `subjectMaxLength=50`, `bodyLineMaxLength=72`, `[gitformat "trailer"]` 7개 키 정의 | `git config --file`로 `prepare-commit-msg`·`install.sh`가 조회 | 기본 규칙 상수 및 72자 예외 트레일러 키 목록 |
| [`hooks/readme.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/hooks/readme.md) | 훅 디렉터리 운영 안내서 | `.githooks/` → `git-commit-tool hook` → `hooks/prepare-commit-msg` 호출 체인, 4단계 실행 순서, Python PATH 제약, 관련 명령 정리 | 개발자/에이전트 열람 | 유지보수 레퍼런스 |
| [`template/hooks/gitformat.conf`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/template/hooks/gitformat.conf) · [`prepare-commit-msg`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/template/hooks/prepare-commit-msg) · [`readme.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/template/hooks/readme.md) | 폐지된 `--global` 템플릿 심볼릭 링크 3개 (`.gitignore`) | `decision-2` 시절 `init.templateDir` 용도로 생성되어 `hooks/*`를 가리키는 로컬 잔존 심볼릭 링크(`decision-32`로 폐지) | 옛 전역 설정 잔재 | 실제 `hooks/*` 파일과 동일 대상 |

#### `tests/` 테스트 스위트 23개 전수 (Python 표준 `unittest`, 총 146개 테스트)

| 경로 | 역할 | 동작 (검증 초점) | 입력 | 출력 |
| :--- | :--- | :--- | :--- | :--- |
| [`tests/isolated_repo.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/tests/isolated_repo.py) | 블랙박스 테스트 공용 헬퍼 (452L) | `HOME`/git 설정·서명 환경변수를 완전 격리한 임시 git 저장소 생성, 직접 `hooksPath` 모드와 `GITFORMAT_TEST_VIA_GITHOOKS=1` 플러그인 모드 전환 지원 | 테스트 케이스 호출, env `GITFORMAT_TEST_VIA_GITHOOKS` | 격리된 임시 저장소·커밋 실행기·환경 dict |
| [`tests/test_branch_task_id_required.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/tests/test_branch_task_id_required.py) | 브랜치 Task-Id 강제 테스트 (7 tests, 88L) | 패턴 유무, 앵커링 오매치 방지, 예외 브랜치 합집합(`--add`), detached HEAD 면제 검증 | 임시 브랜치명·커밋 | unittest 통과 |
| [`tests/test_config_file_unreadable.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/tests/test_config_file_unreadable.py) | 설정 읽기 실패 가드 테스트 (2 tests, 83L) | `gitformat.conf` 누락·문법 손상 시 훅과 `install.sh`의 fail-closed 즉시 실패 검증 | 깨진/없는 conf 사본 | exit `1` + 명확한 stderr 확인 |
| [`tests/test_config_keys_match_hooks.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/tests/test_config_keys_match_hooks.py) | 설정 키 정합성 계약 테스트 (2 tests, 130L) | 훅이 참조하는 모든 `gitformat.*` 키와 `.gitmessage` type 목록이 `gitformat.conf`와 1:1 일치하는지 검증 | `prepare-commit-msg`, `gitformat.conf`, `.gitmessage` | 키 누락/유령 키 0건 검증 |
| [`tests/test_editor_commit_rejected.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/tests/test_editor_commit_rejected.py) | 에디터 커밋 경로 거부 테스트 (5 tests, 159L) | 비주석 본문 없는 에디터 경로(템플릿 유무 모두) 차단, `-m`/`-F`/`--amend --no-edit` 허용 검증 | 다양한 git commit 인자 | 에디터 거부/허용 확인 |
| [`tests/test_end_to_end_commit.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/tests/test_end_to_end_commit.py) | 최소 E2E 커밋 테스트 (4 tests, 101L) | 정상 커밋 1건이 검증·트레일러 삽입을 거쳐 최종 커밋 객체까지 완성되는 종단 흐름 검증 | 실제 `git commit -m` | 최종 커밋 메시지·트레일러 검증 |
| [`tests/test_format_only_trailers.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/tests/test_format_only_trailers.py) | 포맷 전용 경계 테스트 (8 tests, 213L) | `Tokens-Used`/`Tool-Calls` 미삽입, 토큰 커서 파일 미생성, 수동 작성 줄의 72자 일반 본문 취급 검증(`decision-31`) | Claude 세션 환경 + 커밋 | 측정 비결합 보장 |
| [`tests/test_githooks_commit_format.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/tests/test_githooks_commit_format.py) | `10-commit-format` 플러그인 테스트 (5 tests, 112L) | `.githooks/prepare-commit-msg.d/10-commit-format` → `git-commit-tool hook` 경로 및 PATH 부재 시 건너뜀 검증 | `.githooks/` 설치 저장소 | 플러그인 실행·건너뜀 확인 |
| [`tests/test_githooks_dispatcher.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/tests/test_githooks_dispatcher.py) | 공용 디스패처 동작 테스트 (8 tests, 164L) | `<hook>.d/*` 알파벳/숫자순 실행, non-zero 즉시 중단, `127`/비실행 파일 경고 후 계속, 숨김파일 무시 검증 | 가짜 플러그인 스크립트들 | 실행 순서·종료코드·stderr 확인 |
| [`tests/test_githooks_source_header.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/tests/test_githooks_source_header.py) | `20-source-header` 플러그인 테스트 (4 tests, 112L) | `pre-commit` 시 가짜 `source-header hook pre-commit` 호출·차단·PATH 부재 시 건너뜀 검증 | 가짜 `source-header` 바이너리 | 연동·차단·건너뜀 확인 |
| [`tests/test_install_githooks.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/tests/test_install_githooks.py) | `install` 명령 테스트 (14 tests, 248L) | `.githooks/` 생성, `--plugins` 선택/오류 거부, 사용자 수정 파일 비덮어쓰기, 기존 `hooksPath`/`.git/hooks` 충돌 거부, `--global` 폐지 거부 검증 | 임시 git 저장소 + `install.sh` | 멱등·fail-closed 설치 확인 |
| [`tests/test_install_script.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/tests/test_install_script.py) | `install.sh` 일반 분기 테스트 (6 tests, 180L) | `-h`, 비-git 디렉터리, 알 수 없는 옵션, `hook` 미지원 이름, 전역 `init.templateDir` 잔존 경고 검증 | HOME 격리 환경 + CLI 인자 | exit 코드·안내 메시지 확인 |
| [`tests/test_message_format_enforced.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/tests/test_message_format_enforced.py) | 메시지 형식·길이·Fixes·모델 게이트 종합 테스트 (37 tests, 361L) | `[type][subsystem]`, `Revert`/`Reapply` 예외, 유니코드 50/72자, 빈 줄, `Fixes:` 해시, 비-Claude `aiModel` 화이트리스트 전수 검증 | 37종 커밋 메시지·설정 케이스 | 통과/거부 정확성 검증 |
| [`tests/test_migrate_githooks.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/tests/test_migrate_githooks.py) | `migrate` 명령 테스트 (9 tests, 179L) | 옛 `core.hooksPath=hooks/` → `.githooks` 이전, 재실행 멱등성, 타 도구 `hooksPath` 비수정 거부 검증 | 옛 방식/타 방식 설치 저장소 | 안전한 마이그레이션 확인 |
| [`tests/test_non_utf8_locale.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/tests/test_non_utf8_locale.py) | 비-UTF-8 로케일 견고성 테스트 (4 tests, 131L) | `LC_ALL=C` 환경 및 깨진 UTF-8 바이트 메시지에서 크래시 없이 한글 에러·정상 커밋 처리 확인 | `LC_ALL=C`, 비정상 바이트열 | 크래시 0건 확인 |
| [`tests/test_python3_missing.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/tests/test_python3_missing.py) | `python3` 부재 fail-closed 테스트 (1 test, 76L) | PATH에서 `python3` 제거 시 `install.sh` 가드가 exit `1`로 커밋을 막아 127 조용한 통과 방지 확인 | 제한된 PATH | exit `1` 차단 확인 |
| [`tests/test_replay_commits_untouched.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/tests/test_replay_commits_untouched.py) | 재생·병합 커밋 면제 테스트 (7 tests, 222L) | `merge`, `squash`, `cherry-pick`, `rebase`, 충돌 `revert` 커밋이 형식·트레일러 변경 없이 통과 확인 | 실제 git 재생 연산 | 원본 메시지·트레일러 보존 확인 |
| [`tests/test_shell_metacharacters_safe.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/tests/test_shell_metacharacters_safe.py) | 셸 인젝션 방어 네거티브 테스트 (7 tests, 140L) | `$(...)`, 백틱, 따옴표, 세미콜론이 든 브랜치명·메시지가 셸 명령으로 실행되지 않음 검증 | 공격 문자열 포함 입력 | 명령 미실행 확인 |
| [`tests/test_trailer_ai_attribution.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/tests/test_trailer_ai_attribution.py) | `AI-Agent`·`Co-Authored-By` 트레일러 테스트 (7 tests, 174L) | `AI_AGENT` 파싱, Claude 트랜스크립트 모델 실측·부재 시 `model-unavailable` fail-open, 비-Claude 모델 설정 검증 | 가짜 트랜스크립트·환경변수 | 트레일러 포맷 검증 |
| [`tests/test_trailer_hooks_commit.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/tests/test_trailer_hooks_commit.py) | `Hooks-Commit`·`Signed-off-by` 테스트 (4 tests, 93L) | 클론 HEAD 해시 삽입(비-git 사본 생략), 사람 커밋만 `Signed-off-by` 삽입(`decision-30`) 검증 | 사람/AI 커밋 | 트레일러 유무·값 검증 |
| [`tests/test_trailer_key_dedup.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/tests/test_trailer_key_dedup.py) | 키 단위 중복 방지 테스트 (6 tests, 133L) | 대소문자 무시 키 비교, 빈 줄 위 문단 키 인식, 기존 수동 값 비덮어쓰기 검증 | 기존 트레일러 포함 메시지 | 중복 미발생 확인 |
| [`tests/test_trailer_task_id.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/tests/test_trailer_task_id.py) | `Task-Id` 트레일러 테스트 (2 tests, 54L) | 브랜치에서 추출한 `<prefix>-<N>`이 정확히 1회 부착되는지 검증 | 태스크 브랜치 커밋 | `Task-Id:` 1줄 확인 |
| [`tests/test_verify_bypass_detection.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/tests/test_verify_bypass_detection.py) | `--no-verify` 무력화·`Verify-Bypassed` 폐지 고정 테스트 (3 tests, 73L) | `git commit --no-verify`로도 `prepare-commit-msg`가 실행되며 폐지된 `Verify-Bypassed`가 재출현하지 않음 검증 | `git commit --no-verify` | 우회 차단·트레일러 부재 확인 |

#### `design/` (28개 전수) 및 `backlog/` 요약

| 경로 | 역할 | 동작 | 입력 | 출력 |
| :--- | :--- | :--- | :--- | :--- |
| [`design/README.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/design/README.md) (78L) | 컴포넌트 설계 문서 목차 | 5문서·부록 색인과 작성 상태 제공 | 독자 열람 | 장별 내비게이션 |
| [`design/00-문서-정보.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/design/00-문서-정보.md) (88L) | 문서 정보 *(작성됨)* | 컴포넌트 문서 구성·장/절 표기법·상위 대응 안내 | 상위 전파 | 컴포넌트 문서 규약 |
| [`design/1-제안서/01-배경과-문제.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/design/1-제안서/01-배경과-문제.md) (96L) · [`02-원칙.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/design/1-제안서/02-원칙.md) (60L) | 제안서 1.01~1.02 *(작성됨)* | 커밋 포맷 도구의 필요성·동작과 불변 원칙(단일 훅·비결합·감사 가능성) 서술 | 상위 원칙·결정 | 배경·원칙 명세 |
| [`design/1-제안서/03-목표와-범위.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/design/1-제안서/03-목표와-범위.md) (27L) · [`04-기대-효과와-리스크.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/design/1-제안서/04-기대-효과와-리스크.md) (25L) | 제안서 1.03~1.04 *(자리표시)* | 목표·범위 및 효과·리스크 골격 | 상위 전파 | 제안서 자리표시 |
| [`design/2-요구사항-명세서/01-이해관계자와-운영-환경.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/design/2-요구사항-명세서/01-이해관계자와-운영-환경.md) (26L) · [`02-도메인-모델.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/design/2-요구사항-명세서/02-도메인-모델.md) (28L) · [`03-기능-요구사항.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/design/2-요구사항-명세서/03-기능-요구사항.md) (26L) · [`04-품질-요구사항.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/design/2-요구사항-명세서/04-품질-요구사항.md) (27L) | 요구사항 명세서 2.01~2.04 *(자리표시)* | 훅 사용자·도메인·기능·품질 요구사항 골격 | 상위 요구사항 | 요구사항 자리표시 |
| [`design/3-아키텍처-설계서/01-시스템-구성.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/design/3-아키텍처-설계서/01-시스템-구성.md) (121L) | 아키텍처 3.01 *(작성됨)* | `prepare-commit-msg` 훅, `gitformat.conf`, `install.sh`, `01-commit-flow.svg` 시스템 구성 설명 | 구현 코드 | 시스템 구성 명세 |
| [`design/3-아키텍처-설계서/02-동작-명세.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/design/3-아키텍처-설계서/02-동작-명세.md) (29L) · [`03-컴포넌트-명세.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/design/3-아키텍처-설계서/03-컴포넌트-명세.md) (27L) · [`04-인터페이스-계약.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/design/3-아키텍처-설계서/04-인터페이스-계약.md) (28L) · [`05-설계-결정.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/design/3-아키텍처-설계서/05-설계-결정.md) (26L) | 아키텍처 3.02~3.05 *(자리표시)* | 판단 순서·책임·인터페이스·ADR 골격 | 구현 현황 | 아키텍처 자리표시 |
| [`design/4-구현-계획서/01-마일스톤과-작업-분해.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/design/4-구현-계획서/01-마일스톤과-작업-분해.md) (24L) · [`02-수용-기준과-검증.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/design/4-구현-계획서/02-수용-기준과-검증.md) (26L) · [`03-미결-사항.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/design/4-구현-계획서/03-미결-사항.md) (29L) · [`5-구현-결과-보고서/01~04`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/design/5-구현-결과-보고서) (4개, 각 23~25L) · [`부록-용어집.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/design/부록-용어집.md) (25L) · [`부록-참고-문헌.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/design/부록-참고-문헌.md) (27L) | 계획 4.01~4.03 · 보고 5.01~5.04 · 부록 2종 *(자리표시)* | 마일스톤·검증·미결·보고·부록 9개 장 골격 | 백로그·완료 산출물 | 계획/보고/부록 자리표시 |
| [`design/build-diagrams.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/design/build-diagrams.py) | 컴포넌트 다이어그램 빌더 | `design/diagrams/*.dot`을 라이트/다크 CSS 변수 SVG로 렌더 | `design/diagrams/01-commit-flow.dot` | `design/diagrams/01-commit-flow.svg` |
| [`design/diagrams/_common.gv`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/design/diagrams/_common.gv) | 센티넬 팔레트 참고 파일 | 상위 `_common.gv`와 바이트 동일 | 없음 | 색상 규약 참고 |
| [`design/diagrams/01-commit-flow.dot`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/design/diagrams/01-commit-flow.dot) / [`.svg`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/design/diagrams/01-commit-flow.svg) | 커밋 4단계 흐름 다이어그램 원본 / 생성 SVG | ① 재생/병합 면제 → ② 에디터 거부 → ③ 메시지 검증 → ④ 트레일러 삽입 → 커밋 생성 시각화 | DOT 원본 → `build-diagrams.py` | `3.01` 임베드 SVG |
| [`backlog/`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/backlog) | 백로그 운영 데이터 | `config.yml`(`task_prefix: "GF"`), `work-order.md`(미완료 8건 3단계), `decisions/` **32건**(리누스 스타일 `decision-10`, Python 전환 `decision-16`, `prepare-commit-msg` 단일화 `decision-18`, `AI-Agent` 통합 `decision-19`, unittest 전환 `decision-21`, lint 제거 `decision-23`, 사람 전용 `Signed-off-by` `decision-30`, 토큰 분리 `decision-31`, `.githooks/` 전환 `decision-32`), `docs/` 22건(실측·계보·레퍼런스), `drafts/` 4건, `milestones/` 3건(`m-0, m-3, m-4`), `tasks/` **147건**(Done 140, In Progress 1 `GF-150`, To Do 6 `GF-130~134, 151`), `completed/` 2건, `archive/`(drafts 6, milestones 2, tasks 7) | `backlog` CLI · `work_order.py` | 결정 계보·작업 이력 |

### 4.4 연결된 `~/githubs/bin/*` CLI 및 특이사항
- **연결 CLI**: [`~/githubs/bin/git-commit-tool`](file:///Users/coralstay/githubs/bin/git-commit-tool) → `install.sh`
- **특이사항**:
  1. **`--no-verify` 우회 불가 원리**: `commit-msg`/`post-commit`을 폐지하고 `prepare-commit-msg` 하나로 통합(`decision-18`)했기 때문에, `git commit --no-verify`를 써도 커밋 형식 검증과 트레일러 삽입이 그대로 실행됩니다(대가로 에디터 커밋 경로를 거부하며, `--amend` 에디터 수정 검증 한계는 의도적 수용).
  2. **레거시 잔존물**: `.gitignore` 대상인 `template/hooks/` 심볼릭 링크 3개가 로컬에 남아 있고, `.claude/commands/review-full.md`는 개명·전환 이전 이름(`git-trail`, `tests/*.bats`, `hooks/checks/*.sh`)을 참조하고 있습니다.
  3. **미완료 후속 작업**: `GF-130`(검증 가능한 에이전트 판정 신호: `SESSION_ID`/`PID`), `GF-131`(`applypatch-msg`로 `git am` 차단), `GF-132`(`.gitmessage` 제거), `GF-151`(`pre-push` 서명·수동 검증 플러그인)이 `To Do`로 대기 중입니다.

---

## 5. `components/agent-orchestrator` (JVM 역할 에이전트 오케스트레이터)

### 5.1 개요
- **경로**: [`~/githubs/coralstay-software-factory/components/agent-orchestrator`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator)
- **목적**: Sigkill Foundry의 JVM 오케스트레이터 워킹스켈레톤입니다. Java 25(virtual threads + `ProcessHandle`)와 Gradle 9.4.1로 외부 런타임 의존성 0개(표준 JDK만 사용)로 구현되었습니다. 현재 CLI `agent-orchestrator run <taskId>`로 단일 Implementer 에이전트를 전용 `git worktree`(`<repo>-wt/<id>`, `task/<id>` 브랜치)에서 헤드리스 실행(`claude -p`)·회수(`SIGTERM → 500ms → SIGKILL`)하고, 워크트리 카드 상태와 커밋 수로 성공/실패를 판정합니다.
- **구현 현황**: `src/main/java` **10개 클래스 중 6개 구현 완료**(`Main`, `RunCommand`, `BacklogClient`, `WorktreeManager`, `AgentSpawner`, `SessionRegistry`), **4개는 시그니처 스텁**(`AgentRunner$ClaudeCodeRunner`, `TaskCardSource`, `BacklogCardSource`, `ModelPolicy` — 모두 `UnsupportedOperationException("pending: DRAFT-n")`, `build.gradle.kts`의 `pendingStubClasses`에 등록되어 JaCoCo 100% LINE·BRANCH 게이트에서 임시 제외).

### 5.2 전체 디렉터리 트리 (최하단 말단 파일 전수)

```text
agent-orchestrator/
├── .claude-code-agile-hooks/
│   └── coverage-log.jsonl                         # 로컬 커버리지 게이트 실행 로그 (.gitignore)
├── .claude-code-agile-hooks.json
├── .gitignore
├── .mailmap
├── .source-header.json
├── .tool-versions
├── LICENSE
├── README.md
├── build.gradle.kts
├── settings.gradle.kts
├── gradlew
├── gradlew.bat
├── gradle/
│   └── wrapper/
│       ├── gradle-wrapper.jar
│       └── gradle-wrapper.properties
├── scripts/
│   └── make-sandbox.sh
├── src/
│   ├── main/
│   │   └── java/
│   │       └── com/
│   │           └── coralstay/
│   │               └── orchestrator/
│   │                   ├── Main.java                             # 구현 완료
│   │                   ├── RunCommand.java                       # 구현 완료
│   │                   ├── agent/
│   │                   │   └── AgentRunner.java                  # 포트 + 값타입 구현 / ClaudeCodeRunner 스텁 (DRAFT-3)
│   │                   ├── backlog/
│   │                   │   └── BacklogClient.java                # 구현 완료
│   │                   ├── card/
│   │                   │   ├── BacklogCardSource.java            # 스텁 (DRAFT-2)
│   │                   │   └── TaskCardSource.java               # 포트 + 값타입 스텁 (DRAFT-1)
│   │                   ├── policy/
│   │                   │   └── ModelPolicy.java                  # 스텁 (DRAFT-4 → AllocationPolicy 대체 예정)
│   │                   ├── registry/
│   │                   │   └── SessionRegistry.java              # 구현 완료
│   │                   ├── spawn/
│   │                   │   └── AgentSpawner.java                 # 구현 완료
│   │                   └── workspace/
│   │                       └── WorktreeManager.java              # 구현 완료
│   └── test/
│       ├── java/
│       │   └── com/
│       │       └── coralstay/
│       │           └── orchestrator/
│       │               ├── MainCoverageTest.java
│       │               ├── MainTest.java
│       │               ├── MakeSandboxScriptTest.java
│       │               ├── RunCommandDefinitionOfDoneTest.java
│       │               ├── RunCommandTest.java
│       │               ├── agent/
│       │               │   ├── AgentRunnerTest.java              # @Tag("pending")
│       │               │   └── AgentRunnerValuesTest.java
│       │               ├── backlog/
│       │               │   ├── BacklogClientEdgeTest.java
│       │               │   └── BacklogClientTest.java
│       │               ├── card/
│       │               │   ├── BacklogCardSourceTest.java        # @Tag("pending")
│       │               │   ├── CardSourceApiTest.java
│       │               │   ├── CardValuesTest.java
│       │               │   └── TaskCardSourceTest.java           # @Tag("pending")
│       │               ├── coverage/
│       │               │   └── CoverageBuildConfigTest.java
│       │               ├── policy/
│       │               │   ├── ModelPolicyTest.java              # @Tag("pending")
│       │               │   └── ModelPolicyValuesTest.java
│       │               ├── registry/
│       │               │   ├── SessionRegistryArgsTest.java
│       │               │   └── SessionRegistryTest.java
│       │               ├── spawn/
│       │               │   ├── AgentSpawnerEdgeTest.java
│       │               │   └── AgentSpawnerTest.java
│       │               └── workspace/
│       │                   ├── WorktreeManagerArgsTest.java
│       │                   └── WorktreeManagerTest.java
│       └── resources/
│           ├── agent/
│           │   └── claude-headless-result.json
│           ├── backlog/
│           │   ├── ao-1-plain.txt
│           │   ├── ao-2-plain.txt
│           │   └── ao-7-plain.txt
│           └── card/
│               ├── ao-90-plain.txt
│               └── ao-91-plain.txt
├── design/
│   ├── README.md
│   ├── 00-문서-정보.md
│   ├── build-diagrams.py
│   ├── 부록-용어집.md
│   ├── 부록-참고-문헌.md
│   ├── 1-제안서/
│   │   ├── 01-배경과-문제.md
│   │   ├── 02-원칙.md
│   │   ├── 03-목표와-범위.md
│   │   └── 04-기대-효과와-리스크.md
│   ├── 2-요구사항-명세서/
│   │   ├── 01-이해관계자와-운영-환경.md
│   │   ├── 02-도메인-모델.md
│   │   ├── 03-기능-요구사항.md
│   │   └── 04-품질-요구사항.md
│   ├── 3-아키텍처-설계서/
│   │   ├── 01-시스템-구성.md
│   │   ├── 02-동작-명세.md
│   │   ├── 03-컴포넌트-명세.md
│   │   ├── 04-인터페이스-계약.md
│   │   └── 05-설계-결정.md
│   ├── 4-구현-계획서/
│   │   ├── 01-마일스톤과-작업-분해.md
│   │   ├── 02-수용-기준과-검증.md
│   │   └── 03-미결-사항.md
│   ├── 5-구현-결과-보고서/
│   │   ├── 01-산출물.md
│   │   ├── 02-수용-기준-판정.md
│   │   ├── 03-계획-대비-편차.md
│   │   └── 04-후속-과제.md
│   └── diagrams/
│       ├── _common.gv
│       ├── 01-packages.dot
│       └── 01-packages.svg
└── backlog/
    ├── .locks/
    ├── config.yml                                 # task_prefix: "AO"
    ├── work-order.md
    ├── decisions/                                 # 14개 ADR (decision-1 ~ decision-14)
    ├── docs/                                      # 2개 (doc-1, doc-2)
    ├── drafts/                                    # 8개 (draft-1 ~ draft-8)
    ├── milestones/                                # 2개 (m-0, m-1)
    └── tasks/                                     # 33개 태스크 카드 (ao-1 ~ ao-33: Done 27, To Do 6)
        ├── ao-1 - Gradle-골격과-CLI-진입점Main을-만든다.md
        ├── ... (미완료 6건: ao-6, ao-7, ao-8, ao-20, ao-21, ao-31)
        └── ao-33 - 최소-run-에이전트-1개를-실제로-띄워-카드-1장을-처리한다.md
```

### 5.3 디렉터리 및 말단 파일별 역할·동작·입출력

#### 루트 빌드·설정·Gradle Wrapper·스크립트 (전수)

| 경로 | 역할 | 동작 | 입력 | 출력 |
| :--- | :--- | :--- | :--- | :--- |
| [`build.gradle.kts`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/build.gradle.kts) | Gradle 빌드·테스트·커버리지 명세 (110L) | `application`+`jacoco`(0.8.16) 플러그인, Java 25 toolchain, 메인 클래스 `Main`, 런타임 의존성 0개(테스트만 JUnit 5.13.4). `test`는 `@Tag("pending")` 제외, `pendingTest`는 `pending`만 실행. `pendingStubClasses` 7개 클래스파일 제외 후 `jacocoTestCoverageVerification`에서 LINE·BRANCH 모두 `1.0`(100%) 미달 시 빌드 실패(`check`에 연결), `jacocoTestReport`는 `upToDateWhen { false }`로 매번 XML/HTML 재작성 | `./gradlew test\|pendingTest\|check\|installDist` | `build/install/agent-orchestrator/bin/agent-orchestrator`, `build/reports/jacoco/` XML·HTML, 100% 검증 결과 |
| [`settings.gradle.kts`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/settings.gradle.kts) | Gradle 루트 프로젝트 이름 정의 | `rootProject.name = "agent-orchestrator"` 설정 | Gradle 초기화 | 배포물·아티팩트 이름 결정 |
| [`gradlew`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/gradlew) | Unix/macOS Gradle Wrapper 실행 스크립트 | `gradle-wrapper.properties`의 Gradle 9.4.1을 내려받아 부트스트랩 실행 | CLI 태스크 인자 | Gradle 프로세스 실행 결과 |
| [`gradlew.bat`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/gradlew.bat) | Windows용 Gradle Wrapper 배치 파일 | Windows 환경에서 Gradle 9.4.1 Wrapper 실행 | CLI 태스크 인자 | Gradle 프로세스 실행 결과 |
| [`gradle/wrapper/gradle-wrapper.jar`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/gradle/wrapper/gradle-wrapper.jar) | Gradle Wrapper 부트스트래퍼 JAR | 지정 버전 Gradle 배포판 다운로드·검증·호출 | `gradle-wrapper.properties` | Gradle 런타임 기동 |
| [`gradle/wrapper/gradle-wrapper.properties`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/gradle/wrapper/gradle-wrapper.properties) | Wrapper 배포판 버전 설정 | `distributionUrl=https://services.gradle.org/distributions/gradle-9.4.1-bin.zip`, `validateDistributionUrl=true` 지정 | `gradlew` | 고정 버전 Gradle 9.4.1 로드 |
| [`.tool-versions`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/.tool-versions) | asdf 도구 버전 고정 | `java temurin-25.0.2+10.0.LTS`, `gradle 9.4.1` 고정 | asdf 셸 환경 | JDK/Gradle 버전 선택 |
| [`.claude-code-agile-hooks.json`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/.claude-code-agile-hooks.json) | 훅 게이트 설정 | `testCommand: "./gradlew test"`, `testFirst`(opt-in: `src/main/java/**` ↔ `src/test/java/**`), `coverageCommand: "./gradlew test jacocoTestReport jacocoTestCoverageVerification"`, `humanSigners` 정의 | `claude-code-agile-hooks` | 커밋·TDD·Done·push 게이트 기준 |
| [`.claude-code-agile-hooks/coverage-log.jsonl`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/.claude-code-agile-hooks/coverage-log.jsonl) | 커버리지 게이트 실행 로그 (`.gitignore`) | `pre_push_coverage_check.py`가 Java JaCoCo 검증 통과 이력 기록 | push 게이트 실행 | 로컬 감사 JSONL |
| [`.gitignore`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/.gitignore) | Git 추적 제외 규칙 | `.gradle/`, `build/`, `.orchestrator/`, `.idea/`, `*.iml`, `/.claude-code-agile-hooks/` 제외 | Git 워킹트리 | 빌드·런타임 산출물 제외 |
| [`.mailmap`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/.mailmap) | Git 작성자 매핑 | 2026-11-06 이후 빈 주석 상태 유지 | `git log` | 신원 매핑(변환 없음) |
| [`.source-header.json`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/.source-header.json) | `source-header` 검사 범위 설정 | `**` 포함, `README.md`/`CHANGELOG.md`/`backlog/**`/`.opensource/**`/`**/build/**` 제외 | `source-header` CLI | 헤더 검사 대상 필터링 |
| [`README.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/README.md) | 저장소 개요 (17L) | 워킹스켈레톤 CLI(`run <taskId>`), `./gradlew test`/`pendingTest`, AGPL-3.0-only 듀얼 라이선스 안내 *(제목 오타 `# agent-orchestartor`)* | 사용자 열람 | 개요·빌드 안내 |
| [`LICENSE`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/LICENSE) | 라이선스 전문 | GNU AGPL-3.0-only 전문 | 없음 | 법적 배포 조건 고지 |
| [`scripts/make-sandbox.sh`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/scripts/make-sandbox.sh) | 실전 스모크용 일회용 샌드박스 생성기 (87L) | 대상 경로가 이미 있으면 중단 → `git init -b main` → `backlog init ao-sandbox --task-prefix SB` → 드래프트 생성·편집(AC 1·DoD 1·SOAP 계획)·승격(`SB-1`) → `main` 커밋 → 사람이 직접 실행할 `Plan-Approved: SB-1` 서명 명령과 `agent-orchestrator run SB-1` 안내 출력 | `argv[1]=<새 디렉터리 경로>` | 원격 없는 샌드박스 git 저장소(`SB-1` To Do), 안내(stdout), exit `0`/`1`/`2` |

#### `src/main/java/com/coralstay/orchestrator/` 전체 Java 소스 (10개 전수)

| 경로 (구현 상태) | 역할 | 동작 | 입력 | 출력 |
| :--- | :--- | :--- | :--- | :--- |
| [`Main.java`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/src/main/java/com/coralstay/orchestrator/Main.java) *(구현 완료, 129L)* | CLI 진입점 | 순수 함수 `parse(args)`로 `Command("run", taskId)` / `Help` / `UsageError` 해석 → `run()`에서 `RunCommand.forRepo($PWD, System::getenv)` 조립·실행 → `main()`에서 `code != 0`이면 JaCoCo 100% 통과를 위해 별도 platform 스레드(`exit-<code>`)에서 `System.exit(code)` 호출 | CLI `args` (`run <taskId>`, `-h\|--help\|help`), `$PWD`, `System::getenv` | `out`/`err` 출력, 종료코드 `0`(성공/도움말)/`1`(실패)/`2`(인자·환경 설정 오류)/`3`(실행 불가) |
| [`RunCommand.java`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/src/main/java/com/coralstay/orchestrator/RunCommand.java) *(구현 완료, 363L)* | `run <taskId>` 최소 실행 파이프라인 | ① `notRunnableReason`: `HEAD == main` ∧ `BacklogClient.isRunnable`(To Do ∧ 의존 Done ∧ 미병합 `task/<id>` 없음) 확인(위반 시 무생성 exit `3`) ② `worktrees.create(taskId)` ③ `registry.admit` → `spawner.start(ROLE="Implementer", worktree, PROMPT, timeout)` → `attach` → `await` → `finally { retire }` ④ `judge`: 워크트리 카드(`worktreeBacklog`)와 `git rev-list --count main..task/<id>`로 `Verdict` 판정(`To Do`→`NOT_STARTED`, `Done ∧ AC전부체크 ∧ commits≥AC수`→`SUCCESS`, 그 외→`FAILURE`) ⑤ 성공 시만 `worktrees.remove`(브랜치는 유지), 실패 시 워크트리 보존 | `taskId`, `repoRoot`, env `ORCHESTRATOR_MAX_BUDGET_USD`(기본 `1.00`)·`ORCHESTRATOR_TIMEOUT_MINUTES`(기본 `30`), DI 부품 6개 | 에이전트 stdout/stderr + 판정 리포트(`out`/`err`), `task/<id>` 브랜치, 종료코드 `0`/`1`/`3` (설정 오류 시 `IllegalArgumentException`) |
| [`backlog/BacklogClient.java`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/src/main/java/com/coralstay/orchestrator/backlog/BacklogClient.java) *(구현 완료, 318L)* | `backlog` CLI 래퍼·파서·배정 판정기 | `view(id)`: `backlog task view <id> --plain` 실행 후 순수 함수 `parse()`로 `Task(id, title, status, criteria, directDependencies)` 생성(섹션 헤더+`---` 밑줄 느슨한 파싱, 1단계 직접 의존만 추출). `processExecutor(dir)`: virtual thread로 stderr 동시 드레인(파이프 교착 방지). `isRunnable()`: To Do ∧ 의존 Done ∧ `!hasUnmergedTaskBranch()`. `hasUnmergedTaskBranch(id)`: `git for-each-ref`로 로컬/원격 `task/<id>` 검색 후 `git cherry main <ref>`에 `+` 줄 존재 여부 판정 | `id`, `plainText`, `workingDir`, `executor` DI 함수 | `Task` 레코드, `boolean`(`isRunnable`/`hasUnmergedTaskBranch`), `ProcessResult`, 실패 시 `BacklogException` / `IllegalArgumentException` / `IllegalStateException` |
| [`workspace/WorktreeManager.java`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/src/main/java/com/coralstay/orchestrator/workspace/WorktreeManager.java) *(구현 완료, 140L)* | 태스크별 git worktree·브랜치 관리자 | `requireValid(taskId)`(`[A-Za-z0-9][A-Za-z0-9_-]*`, 경로 조작 방어) 검증. `create(id)`: `<parent>/<repo>-wt/<id>` 경로 및 `refs/heads/task/<id>` 기존 존재 확인(있으면 무변경 예외) 후 `git worktree add -b task/<id> <path>`. `remove(id)`: `--force` 없이 `git worktree remove` + `git worktree prune`(미커밋 변경 시 예외로 보존, 브랜치는 남김) | `repoRoot`, `taskId`, `executor` DI 함수 | 생성된 워크트리 `Path`, `task/<id>` 브랜치, 실패 시 `WorktreeException` / `IllegalArgumentException` |
| [`spawn/AgentSpawner.java`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/src/main/java/com/coralstay/orchestrator/spawn/AgentSpawner.java) *(구현 완료, 375L)* | `claude -p` 헤드리스 프로세스 스포너·종료기 | `command(role, prompt)`: `[exec, -p, <prompt>, --permission-mode, auto, --permission-prompts, none, --output-format, json, --max-budget-usd, <usd>, --disallowedTools, Bash(git push:*)]` 조립(`--bare` 절대 미사용). `start()`: stdin 즉시 닫고 stdout/stderr virtual thread 드레인 + 대기 virtual thread에서 `timeout` 초과 시 `terminate()` 호출. `terminate(root)`: 자손 스냅샷 → `destroy`(SIGTERM) → `500ms` 유예 → 생존자 `destroyForcibly`(SIGKILL) → `500ms` 대기 | `executable`, `permissionMode`, `maxBudgetUsd`/`ORCHESTRATOR_MAX_BUDGET_USD`, `role`, `cwd`, `prompt`, `timeout` | `SpawnedAgent`(PID·`ProcessHandle`·`await()`), `AgentResult(exitCode, stdout, stderr, pid, timedOut, duration)`, `terminate()` boolean |
| [`registry/SessionRegistry.java`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/src/main/java/com/coralstay/orchestrator/registry/SessionRegistry.java) *(구현 완료, 225L)* | 동시 세션 추적·회수 레지스트리 | 공정 `Semaphore(capacity, true)`(기본 `1`) + `ConcurrentHashMap<taskId, Session>`으로 `admit → attach(CAS 1회) → retire` 생명주기 관리. 동일 `taskId` 중복 `admit`은 허가 반납 후 예외, `retire`는 `AgentSpawner.terminate` 호출 후 `remove(k, v)` 성공 시에만 허가 1회 반납(멱등) | `capacity`, `taskId`, `role`, `Session`, `ProcessHandle` | `Session`, `List<LiveSession>` 불변 스냅샷, `retire()` boolean, `availablePermits()`, 위반 시 `IllegalStateException`/`IllegalArgumentException` |
| [`agent/AgentRunner.java`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/src/main/java/com/coralstay/orchestrator/agent/AgentRunner.java) *(포트·값타입 구현 / `ClaudeCodeRunner` **스텁 DRAFT-3**, 173L)* | 에이전트 실행 포트 & Claude 구현 스텁 | `AgentRunner`/`RunningAgent` 포트 인터페이스 및 `AgentRun`, `Tokens`(음수 거부), `Session`(`of`/`unavailable`/`available`) 값 타입 구현 완료. `ClaudeCodeRunner`의 `command`, `parseSession`, `start`는 모두 `UnsupportedOperationException("pending: DRAFT-3")` | `role`, `cwd`, `prompt`, `model`, `timeout`, `stdoutJson` | (구현 예정) `RunningAgent`/`AgentRun`/`Session`; 현재 `ClaudeCodeRunner` 호출 시 `UnsupportedOperationException` |
| [`card/TaskCardSource.java`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/src/main/java/com/coralstay/orchestrator/card/TaskCardSource.java) *(포트·일부 생성자 구현 / 파싱·검증 **스텁 DRAFT-1**, 167L)* | 카드 접근 포트 & `Token Budget` 값 모델 스텁 | `Card`, `TokenBudget`, `Tokens`, `Attempt`, `Actual`, `CardCheck` 레코드 정의(`Attempt`/`Actual` null 검사 구현). `validate`, `Card.withTokenBudget`, `TokenBudget.parse/render/withAttempt/withActual`, `Tokens.parse/toString`은 모두 `UnsupportedOperationException("pending: DRAFT-1")` | 카드 ID, `### Token Budget` 텍스트, `Attempt`/`Actual` | (구현 예정) `Card`/`CardCheck`/`TokenBudget`; 현재 스텁 호출 시 `UnsupportedOperationException` |
| [`card/BacklogCardSource.java`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/src/main/java/com/coralstay/orchestrator/card/BacklogCardSource.java) *(**스텁 DRAFT-2**, 108L)* | `TaskCardSource`의 `backlog.md` CLI 어댑터 스텁 | `STRIPPED_ENV = ["AI_AGENT", "CLAUDE_CODE_SESSION_ID", "CLAUDE_PID"]`와 `CommandRunner` 인터페이스·생성자 방어적 복사만 구현. `processRunner`, `read`, `recordAttempt`, `recordActual`은 `UnsupportedOperationException("pending: DRAFT-2")` | `CommandRunner`, `repoRoot`, `worktreeOf`, `parentEnv`, 카드 ID | (구현 예정) 워크트리 카드 갱신·커밋; 현재 스텁 호출 시 `UnsupportedOperationException` |
| [`policy/ModelPolicy.java`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/src/main/java/com/coralstay/orchestrator/policy/ModelPolicy.java) *(**스텁 DRAFT-4**, 144L)* | 예상 토큰 기반 모델 선택 정책 스텁 *(AO-25로 `AllocationPolicy` 자바 코드 방식 대체 예정)* | `Source`, `Choice`, `PolicyFormatException` 및 임시 기본 상수(`200_000L`, `haiku`/`sonnet`)만 정의. `load`, `builtIn`, `choose`, `buckets`, `defaultModel`, `source` 모두 `UnsupportedOperationException("pending: DRAFT-4")` | key=value 설정 파일 `Path`, 예상 `in+out` 토큰 수 | (구현 예정) `Choice(model, source)`; 현재 스텁 호출 시 `UnsupportedOperationException` |

#### `src/test/java/` (22개 전수) 및 `src/test/resources/` (6개 전수)

| 경로 | 역할 (테스트 수 · 태그) | 동작 (검증 대상) | 입력 | 출력 |
| :--- | :--- | :--- | :--- | :--- |
| [`MainTest.java`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/src/test/java/com/coralstay/orchestrator/MainTest.java) | `Main` 파싱·실행 테스트 (9 tests, 130L) | `Main.parse`의 `run <taskId>`, 공백/누락/알 수 없는 명령, usage 오류 exit `2` 검증 | CLI 인자 배열, 가짜 `TaskRunner` | JUnit 통과 |
| [`MainCoverageTest.java`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/src/test/java/com/coralstay/orchestrator/MainCoverageTest.java) | `Main` 커버리지 보충 테스트 (6 tests, 169L) | `-h`/`--help`/`help`, null 인자, 설정 오류, `main()`의 실제 non-daemon 종료 스레드 경로 검증 | CLI 인자·서브 JVM | JUnit 통과 + 100% 커버리지 |
| [`MakeSandboxScriptTest.java`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/src/test/java/com/coralstay/orchestrator/MakeSandboxScriptTest.java) | `scripts/make-sandbox.sh` 테스트 (3 tests, 157L) | 임시 디렉터리 샌드박스 생성(`SB-1` To Do 카드·커밋), 기존 경로 거부, 인자 오류 검증 | 임시 디렉터리 + `sh scripts/make-sandbox.sh` | JUnit 통과 |
| [`RunCommandTest.java`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/src/test/java/com/coralstay/orchestrator/RunCommandTest.java) | `RunCommand` 통합 흐름 테스트 (24 tests, 590L) | 임시 git 저장소+가짜 `backlog`+가짜 `claude`로 실행 불가(exit 3)·성공(워크트리 제거, exit 0)·실패/착수안됨(워크트리 보존, exit 1)·`finally retire`·환경변수 검증 | 임시 git 저장소, 가짜 셸 스크립트 | JUnit 통과 + 100% 커버리지 |
| [`RunCommandDefinitionOfDoneTest.java`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/src/test/java/com/coralstay/orchestrator/RunCommandDefinitionOfDoneTest.java) | AO-33 DoD 구조 검증 테스트 (4 tests, 130L) | AO-33 완료 조건 중 저장소 내 확인 가능 항목을 빌드 설정과 테스트 소스로 검사 | `build.gradle.kts`, 테스트 소스 | DoD 준수 검증 |
| [`agent/AgentRunnerTest.java`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/src/test/java/com/coralstay/orchestrator/agent/AgentRunnerTest.java) | `AgentRunner`·`ClaudeCodeRunner` 선행 계약 테스트 (6 tests, `@Tag("pending")`, 157L) | DRAFT-3 구현 시 만족해야 할 argv·`parseSession`·`start` 계약 검증 | `claude-headless-result.json` | `./gradlew pendingTest` 대상 |
| [`agent/AgentRunnerValuesTest.java`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/src/test/java/com/coralstay/orchestrator/agent/AgentRunnerValuesTest.java) | `AgentRunner` 값 타입 테스트 (4 tests, 113L) | `Tokens`(음수 거부)·`Session`(`of`/`unavailable`/`available`)·`AgentRun` 동작 검증 | 값 객체 인스턴스 | JUnit 통과 + 100% 커버리지 |
| [`backlog/BacklogClientTest.java`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/src/test/java/com/coralstay/orchestrator/backlog/BacklogClientTest.java) | `BacklogClient` 정상 파싱·판정 테스트 (18 tests, 401L) | `ao-{1,2,7}-plain.txt` 파싱, 직접/전이 의존 구분, `isRunnable`·`hasUnmergedTaskBranch`(`git cherry`) 검증 | `resources/backlog/*.txt`, 임시 git | JUnit 통과 + 100% 커버리지 |
| [`backlog/BacklogClientEdgeTest.java`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/src/test/java/com/coralstay/orchestrator/backlog/BacklogClientEdgeTest.java) | `BacklogClient` 경계·오류 테스트 (7 tests, 122L) | Task/Status 누락, 비정상 종료코드(`BacklogException`), `processExecutor` 예외·인터럽트 경계 검증 | 경계 텍스트·가짜 실행기 | JUnit 통과 + 100% 커버리지 |
| [`card/BacklogCardSourceTest.java`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/src/test/java/com/coralstay/orchestrator/card/BacklogCardSourceTest.java) | `BacklogCardSource` 선행 계약 테스트 (7 tests, `@Tag("pending")`, 327L) | DRAFT-2 구현 시 `read`/`recordAttempt`/`recordActual` 명령 인자·워크트리 경로·`STRIPPED_ENV` 제거 검증 | `ao-90/91-plain.txt`, 가짜 `CommandRunner` | `./gradlew pendingTest` 대상 |
| [`card/CardSourceApiTest.java`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/src/test/java/com/coralstay/orchestrator/card/CardSourceApiTest.java) | 카드 포트 공개 API 형태 테스트 (4 tests, 98L) | `TaskCardSource`·`BacklogCardSource`의 공개 시그니처·생성자·상수 계약 고정 | 리플렉션/인스턴스 | JUnit 통과 + 100% 커버리지 |
| [`card/CardValuesTest.java`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/src/test/java/com/coralstay/orchestrator/card/CardValuesTest.java) | 카드 값 타입 동등성 테스트 (1 test, 44L) | `CardCheck`/`Attempt`/`Actual` 동등성 및 null 방어 검증 | 값 객체 인스턴스 | JUnit 통과 + 100% 커버리지 |
| [`card/TaskCardSourceTest.java`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/src/test/java/com/coralstay/orchestrator/card/TaskCardSourceTest.java) | `TaskCardSource` 선행 계약 테스트 (13 tests, `@Tag("pending")`, 313L) | DRAFT-1 구현 시 `validate`, `TokenBudget.parse/render`, `Tokens.parse/toString` 계약 검증 | 샘플 Token Budget 텍스트 | `./gradlew pendingTest` 대상 |
| [`coverage/CoverageBuildConfigTest.java`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/src/test/java/com/coralstay/orchestrator/coverage/CoverageBuildConfigTest.java) | `build.gradle.kts` JaCoCo 설정 테스트 (7 tests, 330L) | JaCoCo 1.0 LINE/BRANCH 규칙·`check` 의존·`pendingStubClasses` 정합성 검증 | `build.gradle.kts` 텍스트 | 빌드 커버리지 게이트 회귀 방지 |
| [`policy/ModelPolicyTest.java`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/src/test/java/com/coralstay/orchestrator/policy/ModelPolicyTest.java) | `ModelPolicy` 선행 계약 테스트 (9 tests, `@Tag("pending")`, 215L) | DRAFT-4 구현 시 설정 파일 파싱·오류 줄 번호·토큰 구간 모델 선택 계약 검증 | 임시 정책 파일 | `./gradlew pendingTest` 대상 |
| [`policy/ModelPolicyValuesTest.java`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/src/test/java/com/coralstay/orchestrator/policy/ModelPolicyValuesTest.java) | `ModelPolicy` 값 타입 테스트 (2 tests, 53L) | `Choice.builtIn()`, `Source`, `PolicyFormatException.lineNumber()` 동작 검증 | 값 객체 인스턴스 | JUnit 통과 + 100% 커버리지 |
| [`registry/SessionRegistryArgsTest.java`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/src/test/java/com/coralstay/orchestrator/registry/SessionRegistryArgsTest.java) | `SessionRegistry` 인자 검증 테스트 (1 test, 40L) | `admit`의 null/빈 인자 거부 검증 | null/blank 문자열 | JUnit 통과 + 100% 커버리지 |
| [`registry/SessionRegistryTest.java`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/src/test/java/com/coralstay/orchestrator/registry/SessionRegistryTest.java) | `SessionRegistry` 동시성·회수 테스트 (16 tests, 328L) | Semaphore 대기·공정성, 중복 `taskId` 거부, 1회 `attach`, 멱등 `retire`, 실제 자식 프로세스 회수 검증 | 멀티스레드·임시 자식 프로세스 | JUnit 통과 + 100% 커버리지 |
| [`spawn/AgentSpawnerEdgeTest.java`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/src/test/java/com/coralstay/orchestrator/spawn/AgentSpawnerEdgeTest.java) | `AgentSpawner` 경계·예외 테스트 (9 tests, 207L) | 실행 파일 부재, 잘못된 timeout/예산/인자, `settle` 인터럽트·예외·`drain` IOException 검증 | 잘못된 인자·가짜 스트림 | JUnit 통과 + 100% 커버리지 |
| [`spawn/AgentSpawnerTest.java`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/src/test/java/com/coralstay/orchestrator/spawn/AgentSpawnerTest.java) | `AgentSpawner` 스폰·타임아웃·자손 종료 테스트 (15 tests, 315L) | 가짜 셸 스크립트로 argv(`--bare` 부재·`--max-budget-usd`·`--disallowedTools`), 대용량 파이프, 타임아웃, SIGTERM→SIGKILL 자손 종료 검증 | 가짜 셸 스크립트·임시 cwd | JUnit 통과 + 100% 커버리지 |
| [`workspace/WorktreeManagerArgsTest.java`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/src/test/java/com/coralstay/orchestrator/workspace/WorktreeManagerArgsTest.java) | `WorktreeManager` 인자 검증 테스트 (1 test, 34L) | null/빈/경로 조작 태스크 ID 거부 검증 | null/잘못된 ID | JUnit 통과 + 100% 커버리지 |
| [`workspace/WorktreeManagerTest.java`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/src/test/java/com/coralstay/orchestrator/workspace/WorktreeManagerTest.java) | `WorktreeManager` worktree 생성·삭제 테스트 (7 tests, 200L) | 임시 git 저장소에서 worktree 생성, 기존 경로/브랜치 중복 거부, 미커밋 보존, 삭제 후 prune 검증 | 임시 git 저장소 | JUnit 통과 + 100% 커버리지 |
| [`src/test/resources/agent/claude-headless-result.json`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/src/test/resources/agent/claude-headless-result.json) | Claude 헤드리스 JSON 실측 픽스처 (65L) | `claude -p --output-format json` 실제 출력(`session_id`, `total_cost_usd`, `usage`) 제공 | `AgentRunnerTest` 읽기 | JSON 파싱 검증 입력 |
| [`src/test/resources/backlog/ao-1-plain.txt`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/src/test/resources/backlog/ao-1-plain.txt) | `backlog task view AO-1 --plain` 픽스처 (89L) | 완료/의존 없는 태스크 파싱 샘플 제공 | `BacklogClientTest` 읽기 | 파서 검증 입력 |
| [`src/test/resources/backlog/ao-2-plain.txt`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/src/test/resources/backlog/ao-2-plain.txt) | `backlog task view AO-2 --plain` 픽스처 (72L) | 단일 의존 태스크 파싱 샘플 제공 | `BacklogClientTest` 읽기 | 파서 검증 입력 |
| [`src/test/resources/backlog/ao-7-plain.txt`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/src/test/resources/backlog/ao-7-plain.txt) | `backlog task view AO-7 --plain` 픽스처 (81L) | 다중·전이 의존 그래프 파싱 샘플 제공 | `BacklogClientTest` 읽기 | 직접 의존 추출 검증 입력 |
| [`src/test/resources/card/ao-90-plain.txt`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/src/test/resources/card/ao-90-plain.txt) | 카드 소스 읽기 픽스처 (43L) | `### Token Budget` 포함 `To Do` 카드 샘플 제공 | `BacklogCardSourceTest` 읽기 | 카드 파싱 검증 입력 |
| [`src/test/resources/card/ao-91-plain.txt`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/src/test/resources/card/ao-91-plain.txt) | 카드 소스 기록 픽스처 (40L) | 워크트리 내 `In Progress` 카드 샘플 제공 | `BacklogCardSourceTest` 읽기 | 시도·실제치 기록 검증 입력 |

#### `design/` (28개 전수) 및 `backlog/` 요약

| 경로 | 역할 | 동작 | 입력 | 출력 |
| :--- | :--- | :--- | :--- | :--- |
| [`design/README.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/design/README.md) (77L) | 컴포넌트 설계 문서 목차 | 5문서·부록 색인과 작성 상태 제공 | 독자 열람 | 장별 내비게이션 |
| [`design/00-문서-정보.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/design/00-문서-정보.md) (90L) | 문서 정보 *(작성됨)* | `agent-orchestrator` SDD 성격과 상위 문서 관계 명시 | 상위 전파 | 컴포넌트 문서 규약 |
| [`design/1-제안서/01-배경과-문제.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/design/1-제안서/01-배경과-문제.md) (80L) · [`02-원칙.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/design/1-제안서/02-원칙.md) (62L) | 제안서 1.01~1.02 *(작성됨)* | Sigkill Foundry 내 오케스트레이터의 자리·문제와 불변 원칙 서술 | 상위 원칙·결정 | 배경·원칙 명세 |
| [`design/1-제안서/03-목표와-범위.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/design/1-제안서/03-목표와-범위.md) (28L) · [`04-기대-효과와-리스크.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/design/1-제안서/04-기대-효과와-리스크.md) (27L) | 제안서 1.03~1.04 *(자리표시)* | 목표·범위 및 기대효과·실패 지점 골격 | 상위 전파 | 제안서 자리표시 |
| [`design/2-요구사항-명세서/01-이해관계자와-운영-환경.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/design/2-요구사항-명세서/01-이해관계자와-운영-환경.md) (26L) · [`02-도메인-모델.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/design/2-요구사항-명세서/02-도메인-모델.md) (31L) · [`03-기능-요구사항.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/design/2-요구사항-명세서/03-기능-요구사항.md) (31L) · [`04-품질-요구사항.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/design/2-요구사항-명세서/04-품질-요구사항.md) (28L) | 요구사항 명세서 2.01~2.04 *(자리표시)* | 상위 `ORC`/`NFR` 요구사항 상속 골격 | 상위 요구사항 | 요구사항 자리표시 |
| [`design/3-아키텍처-설계서/01-시스템-구성.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/design/3-아키텍처-설계서/01-시스템-구성.md) (87L) | 아키텍처 3.01 *(작성됨)* | 단일 JVM 내부 패키지 지도, 패키지별 책임·구현 상태, `01-packages.svg` 설명 | Java 패키지 구조 | 패키지 구성 명세 |
| [`design/3-아키텍처-설계서/02-동작-명세.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/design/3-아키텍처-설계서/02-동작-명세.md) (32L) · [`03-컴포넌트-명세.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/design/3-아키텍처-설계서/03-컴포넌트-명세.md) (29L) · [`04-인터페이스-계약.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/design/3-아키텍처-설계서/04-인터페이스-계약.md) (35L) · [`05-설계-결정.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/design/3-아키텍처-설계서/05-설계-결정.md) (29L) | 아키텍처 3.02~3.05 *(자리표시)* | 실행 순서·클래스 API·계약·ADR 골격 | 구현 현황 | 아키텍처 자리표시 |
| [`design/4-구현-계획서/01~03`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/design/4-구현-계획서) (3개, 27~29L) · [`5-구현-결과-보고서/01~04`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/design/5-구현-결과-보고서) (4개, 25~26L) · [`부록-용어집.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/design/부록-용어집.md) (28L) · [`부록-참고-문헌.md`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/design/부록-참고-문헌.md) (33L) | 계획 4.01~4.03 · 보고 5.01~5.04 · 부록 2종 *(자리표시)* | 마일스톤·검증·미결·보고·부록 9개 장 골격 | 백로그·완료 산출물 | 계획/보고/부록 자리표시 |
| [`design/build-diagrams.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/design/build-diagrams.py) | 컴포넌트 다이어그램 빌더 | `design/diagrams/*.dot`을 테마 대응 독립 SVG로 렌더 | `design/diagrams/01-packages.dot` | `design/diagrams/01-packages.svg` |
| [`design/diagrams/_common.gv`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/design/diagrams/_common.gv) | 센티넬 팔레트 참고 파일 | 상위 `_common.gv`와 바이트 동일 | 없음 | 색상 규약 참고 |
| [`design/diagrams/01-packages.dot`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/design/diagrams/01-packages.dot) / [`.svg`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/design/diagrams/01-packages.svg) | 패키지 의존 다이어그램 원본 / 생성 SVG | 내부 8개 패키지(구현 5 + 점선 스텁 3)와 외부 프로세스(`backlog`, `git`, `claude -p`) 연결 표현 *(AO-33의 `RunCommand`는 미반영)* | DOT 원본 → `build-diagrams.py` | `3.01` 임베드 SVG |
| [`backlog/`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/backlog) | 백로그 운영 데이터 | `config.yml`(`task_prefix: "AO"`, `remote_operations: false`), `work-order.md`(미완료 6건 3단계), `decisions/` **14건**(Java 25/Gradle `decision-1`, 단발 `run` CLI `decision-2`, worktree 격리 `decision-3`, 토큰 외부 측정·트레일러/세션 분리 `decision-5·6·8`, `AgentRunner` 포트 `decision-7`, `AllocationPolicy` 자바화 `decision-12`, AC 단위 TDD `decision-13`, claim 커밋 폐기·착수=`task/<id>` 브랜치 `decision-14`), `docs/` 2건(팩토리 문서 검증·반영 로그), `drafts/` 8건(`draft-1`~`4` 스텁 구현, `draft-5`~`8` M2 확장), `milestones/` 2건(`m-0` M1 walking skeleton, `m-1` M2 확장), `tasks/` **33건**(Done 27, To Do 6: `AO-6, 7, 8, 20, 21, 31`) | `backlog` CLI · `work_order.py` | 결정 계보·작업 이력 |

### 5.4 연결된 `~/githubs/bin/*` CLI 및 특이사항
- **연결 CLI**: [`~/githubs/bin/agent-orchestrator`](file:///Users/coralstay/githubs/bin/agent-orchestrator) → `build/install/agent-orchestrator/bin/agent-orchestrator` *(2026-11-17 `installDist` 빌드 산출물 실존 확인)*.
- **미완성·특이사항**:
  1. **스텁 4개와 정책 대체 예정**: `TaskCardSource`·`BacklogCardSource`·`AgentRunner$ClaudeCodeRunner`·`ModelPolicy`는 시그니처 스텁(`pendingStubClasses`)이며, 특히 `ModelPolicy`는 `decision-10` 기반이지만 `decision-12`(`AO-25`)에서 자바 코드 기반 `AllocationPolicy`(`-Dpolicy.class`/`ServiceLoader`)로 대체하기로 결정되어 `DRAFT-4` 구현 시 교체 예정입니다.
  2. **남은 핵심 미완료 태스크**: `AO-6`(`CommitLedger`), `AO-7`(전체 `run` 배선·토큰 기록·`runs.jsonl`), `AO-8`(실제 `claude` E2E 검증), `AO-20`(`RunCommand` 확장 선행 테스트), `AO-21`(E2E 골격), `AO-31`(상위 `TASK-21` 설계 전파).
  3. **`Main.java`의 비동기 종료 패턴**: `System.exit(code)`는 복귀하지 않아 JaCoCo 커버리지 프로브가 100%를 채우지 못하는 문제(`AO-32`)를 해결하기 위해 `Thread.ofPlatform().name("exit-" + code).start(() -> System.exit(code))`로 종료합니다.
  4. **사소한 표기 오타**: `README.md` 1행 제목과 `src/test/resources/{backlog,card}/ao-*-plain.txt` 픽스처 경로에 옛 오타(`agent-orchestartor`)가 남아 있습니다.
  5. **자손 프로세스 회수 한계(`Q-17`)**: `AgentSpawner.terminate()`와 `SessionRegistry.retire()`는 `root`가 살아 있을 때만 `ProcessHandle.descendants()`를 스냅샷할 수 있어, `root`가 이미 정상 종료한 뒤 init으로 재부모화된 백그라운드 자손은 회수하지 못합니다.
