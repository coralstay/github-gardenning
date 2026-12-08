<div align="center">

# coralstay

**지식의 코드 표현 · 자연어 태스크-코드 추적 (`Backlog.md`) · 붕괴 지점과 변화 측정 · 프롬프트 기반 시스템 제어**

[![저장소](./badges/repos.svg)](https://github.com/coralstay?tab=repositories)
[![런타임 환경](./badges/runtime.svg)](https://github.com/coralstay/dev-toolchain)
[![작업 방식](./badges/languages.svg)](https://github.com/coralstay/coralstay-software-factory)
[![추적 기록](./badges/archive.svg)](https://github.com/coralstay/central-docs)

</div>

---

이 공간의 23개 저장소는 대학 시절 만들던 **발화 의도 추론 시스템(당시 앞단 STT는 완성하지 못함)** 에서 품었던 질문—*“사람의 자연어 발화 속 의도를 어떻게 놓치지 않고 시스템 동작으로 옮길 것인가”*—의 연장선에 있습니다.

### 프로그램 동작 흐름 (카타 지식 파이프라인 ➔ Sigkill Foundry 승인·실행 ➔ eBPF 실커널 계측)

```mermaid
flowchart TD
    subgraph KATA_PIPE["1. 카타 지식 파이프라인 (freeride · doctree · handcrafted-*)"]
        PDF["원서 · 기술 문서 PDF<br/>contents/도서명/*.pdf (SHA-256 동기화 · 바이트 위협 감사)"]
        IR["전사 · 섹션 IR 구조화 (doctree ocr · vlm · parse)<br/>Apple Vision OCR · 2단 VLM 정제 ➔ content_data/*.txt"]

        subgraph PKG["실습(Kata) 패키지 (doctree practice ➔ practice/도서/장/절/)"]
            REF_CODE["원문 · LLM 근거 목표 코드 및 오답 경계<br/>README.md (target_code) · .generated/*.json · PITFALLS.md · .skeleton/"]
            VERIFIED_CODE["손코딩 검증 구현체 · 승인 스니펫<br/>main.* (실행·테스트 통과) · tips/snippets.md (@snippet VERIFIED)"]
        end

        PICK{"참조 산출물 선택<br/>(target_code vs @snippet main.*)"}

        PDF --> IR
        IR --> REF_CODE & VERIFIED_CODE
        REF_CODE -->|"목표 코드 · PITFALLS 선택"| PICK
        VERIFIED_CODE -->|"손코딩 @snippet 선택"| PICK
    end

    subgraph FOUNDRY["2. Sigkill Foundry 승인 · 격리 실행 파이프라인 (coralstay-software-factory)"]
        PHASE_B["Phase B 백로깅 · 1차 사람 초안 승인<br/>Backlog.md CLI (@oss 번들): draft create (SOAP 계획 · AC · DoD)<br/>➔ 사람 초안 승인 ➔ draft promote (task-ID.md) + work-order 위상 정렬 검증"]
        APPROVE["2차 하드웨어 서명 계획 승인 게이트 (upkeep · require_implementation_plan)<br/>사람 키(Touch ID human-signers)로 서명한 Plan-Approved: ID 커밋 확인 전 착수 차단"]
        SPAWN["Phase C 격리 스폰 · 컨텍스트 주입 (agent-orchestrator)<br/>전용 git worktree (task/ID 브랜치 · git push 차단) 생성 후 claude -p 독립 프로세스 기동<br/>조상 설계 문서 + task-ID.md + 선택된 카타 산출물 결합 주입"]
        AC_LOOP["AC 구현 루프 · 39종 물리 게이트 · 컨텍스트 격리 병렬 판정<br/>• Implementer: 선행 테스트(ID#n) · source-header([왜·동작·확인·한계]) 통과 후 커밋<br/>• coding-agent-git-commit-tool: prepare-commit-msg에서 Task-Id · AI-Agent 트레일러 기록<br/>• Reviewer · Verifier: 격리 프로세스에서 코드 리뷰 및 100% 커버리지 병렬 검증"]
        RETIRE["프로세스 강제 회수 · Verdict 판정 · 3차 사람 최종 병합<br/>SIGTERM ➔ SIGKILL로 세션·컨텍스트 폐기 및 독립 Verdict 판정<br/>➔ 사람 코드 리뷰 후 target-project (예: react-next-spring-postgresql-terraform-aws) PR 병합"]

        PHASE_B --> APPROVE --> SPAWN --> AC_LOOP --> RETIRE
    end

    subgraph EBPF["3. 실커널 나노초 계측 · 반증 (ebpf-wire-to-code-tracer · kray / krayctl)"]
        TRACE["L2 XDP ~ L7 Uprobe Wire-to-Code 커널 실측 (Rocky Linux 9.8 VM · tracer_daemon)<br/>L2 XDP 수신 ➔ L3/L4 TCP·kfree_skb 드롭 ➔ L5 sk_rcvbuf 체류·페이지 폴트<br/>➔ L6 futex·스케줄러 런큐 ➔ L7 Uprobe On/Off-CPU를 단일 64비트 req_id로 추적"]
        BOTTLENECK["유령 지연 규명 및 병목 판정 (krayctl trace · krayctl verify 1..5)<br/>언어 런타임·시뮬레이터가 못 보는 커널 사각지대 수치 판정([VERDICT])"]

        TRACE --> BOTTLENECK
    end

    PICK -->|"--doc / --add-ref 및 구현 컨텍스트 주입"| SPAWN
    RETIRE -->|"구동 중인 target-project 프로세스 관측"| TRACE
    BOTTLENECK -->|"실측 병목 · 반증 근거를 다음 Backlog.md 태스크로 환류"| PHASE_B
```

- **3단계 사람 승인 경계 (`human-signers`)**: ① 초안(`draft`)에서 정식 태스크(`task-<ID>`)로의 승격 승인, ② Secure Enclave Touch ID로 직접 서명하는 착수 승인(`Plan-Approved: <ID>`), ③ 완료 판정(`Verdict`) 이후 최종 코드 리뷰 및 PR 병합(에이전트 프로세스는 `git push` 물리 차단)은 항상 사람이 수행합니다.
- **Sigkill Foundry 프로세스·컨텍스트 격리**: `Implementer`(구현)와 `Reviewer`·`Verifier`(판정)가 추론 컨텍스트를 공유하며 자기합리화하지 못하도록 독립 헤드리스 프로세스(`claude -p`)와 전용 `git worktree`로 격리하고, 태스크가 끝나면 `SIGTERM ➔ SIGKILL`로 프로세스와 세션 컨텍스트를 즉시 폐기합니다.
- **eBPF 측정기 (`ebpf-wire-to-code-tracer` · `kray` / `krayctl`)의 역할**: 애플리케이션 언어 런타임(JVM·Node·Go 등)의 시계가 켜지기 전후에 리눅스 커널 내부에서 발생하는 4대 사각지대—① 소켓 수신 버퍼 적체(`L5 sk_rcvbuf` Dwell), ② 스레드 핸드오프 `futex` 락·CPU 런큐 대기(`L6 Pre-Compute`), ③ 함수 실행 중 페이지 폴트·블록 I/O·스케줄러 선점 착시(`L7` On/Off-CPU 분리), ④ 송신 반환 후 커널 내부 드롭·재전송(`L4 kfree_skb`)—를 `L2 XDP ~ L7 Uprobe` 전 구간 단일 64비트 `req_id` 나노초 타임스탬프로 실측해, 유저스페이스 로그·시뮬레이터의 ‘가짜 정상 판정’을 반증하고 다음 `Backlog.md` 태스크의 정량 근거(`[VERDICT]`)를 공급합니다.

---

## 1. 전체 시스템 흐름도 (지식 코드화 ➔ 자연어 태스크 반영 ➔ 붕괴·변화 측정)

```mermaid
flowchart TD
    subgraph L0["[기반 환경] 런타임 버전 고정 · 서명 분리 · 대문 (3개 저장소 + @oss 48종)"]
        R01["01. dev-toolchain<br/>언어 런타임 · @oss 48종 번들 · 배치 SSOT"]
        R02["02. upkeep<br/>인간(Touch ID)/AI 서명키 분리 · 운영 가드"]
        R03["03. coralstay (.github-profile)<br/>시스템 전체 구조 대문 · 진입점"]
    end

    subgraph L1["[1단계 · 지식의 코드 표현] 234권 도서·논문의 내용을 짧은 코드와 실험으로 표현·검증 (9개 저장소)"]
        R04["04. freeride<br/>카타 트랙 공통 토폴로지 (layout.yaml)"]
        R05["05. doctree<br/>234권 대장 · 2단 VLM 추출 · 스캐폴더"]
        R06["06. handcrafted-python<br/>100쪽 통제 실험 · CPython/ML 검증"]
        R07["07. handcrafted-cpp<br/>C/C++17 · 알고리즘 · Linux/BPF 실험"]
        R08["08. handcrafted-java<br/>Java 25 JLS/JVMS 원전 검증"]
        R09["09. databases<br/>7종 DBMS 실행계획 · MVCC · 락 실험"]
        R10["10. devOps-LifeCycle<br/>AWS IaC · 66개 TLA+ 상태 붕괴 반증"]
        R11["11. coding-style-refactoring-principles<br/>9대 설계 고전 리팩터링 · CQS 테스트"]
        R12["12. omnivim<br/>4대 에디터 키맵 단일화 · 144팁 바이트 채점"]
        R04 --> R05
        R05 --> R06 & R07 & R08 & R09 & R10 & R11
    end

    subgraph L2["[2단계 · 자연어 태스크-코드 추적] Backlog.md 자연어 카드를 격리 실행·훅·커밋으로 코드에 연결 (5개 저장소)"]
        R13["13. coralstay-software-factory<br/>독립 프로세스 스폰·회수 설계 (SDD)"]
        R14["14. agent-orchestrator<br/>Backlog.md 태스크별 worktree 스폰·판정"]
        R15["15. claude-code-agile-hooks<br/>39종 절차·TDD·보안·서명 물리 게이트"]
        R16["16. coding-agent-git-commit-tool<br/>Task-Id · 에이전트 출처 트레일러 기록"]
        R17["17. source-header<br/>SPDX 헤더 · [왜·동작·확인·한계] 린터"]
        R13 --> R14 & R15 & R16
    end

    subgraph L3["[3단계 · 붕괴 지점과 변화 측정] 코드 반영 후 시스템이 무너지는 조건을 실측·기록·역추적 (6개 저장소)"]
        R18["18. react-next-spring-postgresql-terraform-aws<br/>풀스택 · Rocky VM · 월 $30 경계 검증 타겟"]
        R19["19. ebpf-wire-to-code-tracer<br/>L2~L7 커널 추적 · 시뮬레이터 괴리 실측"]
        R20["20. troubleshooting<br/>실전 장애(short read) 100% 재현 · C 복구"]
        R21["21. central-docs-collector<br/>프롬프트·결정·커밋 다계층 정화 수집기"]
        R22["22. central-docs<br/>4,770 프롬프트 · 234권 서지 검증 공개 원장"]
        R23["23. github-gardenning<br/>프롬프트 의도 -> 코드 변화 역추적 분석"]
        R21 --> R22
        R22 --> R23
    end

    L0 -->|"고정 런타임 · @oss 번들 · 서명키 공급"| L1 & L2 & L3
    L1 -->|"검증된 코드 규칙 · 오답 경계(PITFALLS) · 판정 기준"| L2
    L2 -->|"자연어 태스크(Backlog.md) -> 코드 반영 및 게이트 검증"| L3
    R18 & R19 & R20 -->|"붕괴 지점 · 실패 패턴 · 실행 흔적"| R21
    R22 & R23 -->|"변화 재측정 및 다음 실험·규칙 보정"| L1 & L2
```

---

## 2. 23개 프로젝트 요약 명세 (만든 의도 · 역할과 책임 · 입력 · 출력)

### [기반 환경] 런타임 고정 · 서명 분리 · 대문 (`3개`)

| 저장소 | 만든 의도 | 역할과 책임 | 입력 (`In`) | 출력 (`Out`) |
| :--- | :--- | :--- | :--- | :--- |
| **01**<br>[dev-toolchain](https://github.com/coralstay/dev-toolchain) | 도구 자동 업데이트로 실험 기준선이 흔들리는 변수를 없애고 동일한 런타임 환경을 재현하기 위해 제작 | 언어 런타임(`asdf`), 오픈소스 48종(`.bundle`), 저장소 심링크·주 담당(`Steward`) 단일 선언 및 드리프트 검증 (`dev-toolchain`) | `.tool-versions`, `workspace/{repos,links,tools}.tsv` | 고정된 로컬 런타임·버전별 워크트리, 불일치 시 `exit 1` |
| **02**<br>[upkeep](https://github.com/coralstay/upkeep) | 사람의 최종 승인권(Touch ID)과 AI 에이전트 서명 신원을 암호학적으로 분리하고 운영 실수를 막기 위해 제작 | Secure Enclave 기반 3신원(`human` / `ai-claude-code` / `ai-antigravity`) SSH 서명 분리, 저장소 재초기화·이관 가드 및 마찰 기록 관리 | 하드웨어 공개키, 운영 백로그 카드, 사용자 Touch ID 승인 | 분리된 Git 서명 환경, 안전한 저장소 재초기화·마찰 기록 |
| **03**<br>[coralstay](https://github.com/coralstay/coralstay) | 23개 저장소가 어떤 질문에서 출발해 어떻게 맞물려 돌아가는지 한눈에 안내하기 위해 제작 | 자체 정적 SVG 배지, 전체 시스템 추적 흐름도 및 23개 저장소 입출력 요약 대문 제공 | 아키텍처 다이어그램 및 저장소별 입출력 명세 | `github.com/coralstay` 프로필 대문 및 로컬 루트 안내서 |

---

### [1단계 · 지식의 코드 표현] 도서·논문·정보를 코드로 옮기고 짧게 검증 (`9개`)

| 저장소 | 만든 의도 | 역할과 책임 | 입력 (`In`) | 출력 (`Out`) |
| :--- | :--- | :--- | :--- | :--- |
| **04**<br>[freeride](https://github.com/coralstay/freeride) | 234권 도서·논문의 내용을 눈으로만 읽지 않고 짧은 실행 코드와 테스트 단위로 옮겨 동작과 한계를 확인하기 위해 제작 | 하위 실습 저장소·스캐폴딩 트랙의 공통 토폴로지(`layout.yaml`), 저작권 원본 3중 격리(`.gitignore`), 표준 카타 디렉터리 규격 정의 | `layout.yaml` 컴포넌트 선언 및 공통 카타 규약 | 전 트랙 표준 검증 구조(`main.*`, `test.*`, `PITFALLS.md`, `.skeleton/`) |
| **05**<br>[doctree](https://github.com/coralstay/doctree) | 기술 PDF에서 서식 왜곡·악성 객체 없이 코드와 본문을 정확히 뽑아내고 실습 뼈대를 만들기 위해 제작 | 234권 서재 `SHA-256` 동기화·분류, 64B 슬라이딩 윈도 PDF 위협 감사, 2단 VLM 추출(평문 교정 + 선택적 비전 `34%`), 트랙 스캐폴딩 (`doctree`) | Google Drive 메타(`readonly`), 로컬 PDF, `category_tree.yaml` | 정적 도서 분류표, 무왜곡(`EAR 0%`) 마크다운/IR, 초기화된 코드 스켈레톤 |
| **06**<br>[handcrafted-python](https://github.com/coralstay/handcrafted-python) | 추출 파이프라인이 언제 무너지는지 통계로 실증하고 CPython 내부·ML/LLM 원리를 코드로 검증하기 위해 제작 | 13권(`7,344p`) 층화 표본 100쪽 대응표본 통제 실험(순수 파이썬 정확 통계 엔진 `stats.py`) 수행 및 Python·ML 검증 모듈/스니펫 추출 | 100쪽 고정 표본, Python/ML 도서 예제 및 오픈소스 참조 | 통제 실험 성적표(`EAR 0.00%`), 검증 모듈 및 스니펫 |
| **07**<br>[handcrafted-cpp](https://github.com/coralstay/handcrafted-cpp) | CMake 재빌드 지연 없이 C/C++17·알고리즘·리눅스 시스템 코드를 즉각 실행하고 가짜 통과 테스트를 걸러내기 위해 제작 | `libgtest_main.a` 직접 링크 기반 `0.1초` 고속 테스트 러너 구동 및 C++/알고리즘/시스템 코드 실험 *(신규 추출 파이프라인 재적용 중)* | C++17·알고리즘·TLPI 예제, `main.cpp`/`test.cpp` | 고속 단위 테스트 판정 및 가짜 통과(`EXPECT_TRUE(true)`) 반증 기록 |
| **08**<br>[handcrafted-java](https://github.com/coralstay/handcrafted-java) | AI 정답 대필이 차단된 빈 스켈레톤 위에서 Java 25 언어·JVM 명세(JLS/JVMS) 원전이 어떻게 동작하는지 검증하기 위해 제작 | JLS 25 1~19장 챕터별 `TODO`·`@Disabled` 빈 스캐폴드 제공 및 JDK 25 `--enable-preview` + JUnit 6 실행 검증 *(스켈레톤 리셋 상태)* | JLS 25 챕터 명세, 스켈레톤에 채우는 `*Demo.java` | JLS 규약별 컴파일·단위 테스트 검증 결과 및 JVM 스니펫 |
| **09**<br>[databases](https://github.com/coralstay/databases) | 책에 적힌 DB 이론이 실제 엔진별 옵티마이저 실행계획·MVCC·락 경합에서 언제 달라지는지 눈으로 확인하기 위해 제작 | 18권 DB 서적 기반 7종 DBMS 컨테이너(`PostgreSQL`, `MySQL`, `Oracle XE` 등) 구동 및 실행계획(`EXPLAIN`) 비교 *(실재 쿼리 전환 중)* | `schema.sql`, `main.sql`·`test.sql` | 엔진별 실행계획·성능 실측치 및 SQL 안티패턴 경계 |
| **10**<br>[devOps-LifeCycle](https://github.com/coralstay/devOps-LifeCycle) | 클라우드 아키텍처의 상태 전이 버그와 ‘아무것도 안 검사하고 통과하는 공허한 명세’가 언제 무너지는지 오프라인에서 잡기 위해 제작 | 30개 AWS 시나리오의 Terraform `mock_provider` 테스트, OPA 정책 검증, 66개 `TLA+` 불변식(고의 버그 주입 반증 포함) 수행 | Terraform 모듈 36종, `spec.tla`/`.cfg`, OPA Rego 정책 | 고의 버그 주입을 잡아낸 상태 불변식 및 오프라인 IaC 검증 리포트 |
| **11**<br>[coding-style-refactoring-principles](https://github.com/coralstay/coding-style-refactoring-principles) | 9대 설계·리팩터링·테스트 서적의 원칙을 코드에 적용했을 때 결합도와 테스트 안정성이 어떻게 바뀌는지 확인하기 위해 제작 | 명령-조회 분리(CQS) 상태 검증 테스트와 다언어(`Python`·`Java`·`C++`·`TS`) 동작 보존 리팩터링 실험 *(원서 예제 기반 재구축 중)* | 코드 스멜·강결합 예제 코드 및 리팩터링 과제 | 하류 훅 게이트와 코드 판정 기준(`Q-1`)에 반영할 품질 규칙 |
| **12**<br>[omnivim](https://github.com/coralstay/omnivim) | 에디터마다 다른 단축키 마찰을 없애고 144개 텍스트 편집 동작을 바이트 단위 결과로 즉시 검증하기 위해 제작 | 4개 환경(Neovim·Vim·IdeaVim·VS Code) 키바인딩 단일 원천 동기화 및 헤드리스 Neovim `0.1초` 바이트 `diff` 채점기(`omnivim-ai`) 운영 | 공통 키맵(`vimrc_practical.vim`), 실제 키 입력 시퀀스 | 크로스 에디터 설정 동기화 및 무-LLM 결정론적 편집 채점 결과 |

---

### [2단계 · 자연어 태스크-코드 추적] `Backlog.md` 자연어 카드를 코드와 커밋으로 연결 (`5개`)

| 저장소 | 만든 의도 | 역할과 책임 | 입력 (`In`) | 출력 (`Out`) |
| :--- | :--- | :--- | :--- | :--- |
| **13**<br>[coralstay-software-factory](https://github.com/coralstay/coralstay-software-factory) | 한 세션이 구현과 검증을 동시에 맡을 때 생기는 자기합리화로 시스템이 무너지는 지점을 프로세스 격리로 끊기 위해 제작 | `Backlog.md` 태스크 분해 + ‘독립 프로세스 스폰 및 `kill -9` 회수’ 아키텍처(Sigkill Foundry) 5부작 SDD 설계서, 전파 계약(`Refs:`), 반증 질문(`Q-1~Q-20`) 정의 | 아키텍처 요구사항, 논증 사슬, Graphviz/Mermaid 도식 원본 | 상위 설계 계약서(`26문서`) 및 테마 적응형 SVG 다이어그램(`21종`) |
| **14**<br>[agent-orchestrator](https://github.com/coralstay/agent-orchestrator) | `Backlog.md`에 적힌 자연어 태스크 카드를 격리된 워크트리에서 코드로 실행하고 독립된 프로세스로 판정하기 위해 제작 | 미병합 브랜치 락 확인, 태스크별 `git worktree` 격리 스폰(`$1` 상한·`push` 차단), `SIGTERM -> SIGKILL` 회수, 백로그 상태 기반 독립 `Verdict` 판정 | `Backlog.md` 태스크 ID, 할당 정책(`AllocationPolicy`), 판정 기준(`Q-1`) | 격리된 태스크 브랜치 커밋, 실패 시 원인 추적용 보존 워크트리 |
| **15**<br>[claude-code-agile-hooks](https://github.com/coralstay/claude-code-agile-hooks) | 자연어 지시만으로는 에이전트가 절차를 건너뛰며 무너지는 지점을 밀리초 단위 실행 훅으로 가로채 측정·차단하기 위해 제작 | 훅 간 `import 0건` 독립 스크립트 39종으로 계획 승인(Touch ID `%GK`), 선행 테스트(TDD), 설정 변조 차단, `Backlog.md` 위상 정렬 순서를 강제 (`agile-hooks-install`, `work-order`) | 도구 실행 이벤트 JSON(`PreToolUse` 등), `backlog/` 태스크 카드 | 허용(`exit 0`) 또는 사유 피드백 차단(`exit 2`), 세션 파이프라인 추적 로그 |
| **16**<br>[coding-agent-git-commit-tool](https://github.com/coralstay/coding-agent-git-commit-tool) | 어떤 자연어 태스크 카드(`Task-Id`)가 어떤 코드 커밋으로 바뀌었는지 누락·우회 없이 역추적하기 위해 제작 | 우회 불가능한 `prepare-commit-msg` 단일 훅에서 커밋 제목 규격 검사 및 태스크·에이전트 출처 트레일러 자동 기록 | `git commit -m/-F` 메시지, `task/<ID>` 브랜치명, 에이전트 환경변수 | `Task-Id`·`AI-Agent`·`Signed-off-by`가 박힌 추적 가능한 커밋 |
| **17**<br>[source-header](https://github.com/coralstay/source-header) | 직접 코드를 짜지 않고 프롬프트로 제어할 때도 각 파일이 ‘왜 만들었고 어떻게 확인하며 어디서 한계가 오는지’ 스스로 밝히게 하기 위해 제작 | 외부 의존성 없는 23종 확장자 SPDX 라이선스 검증, `[왜·동작·확인·한계]` 4단 머리말 검사(`Q001`), 파일 하단 번호 노트(`---- N`) 매칭 린트 (`source-header`) | 23종 확장자 소스·문서 파일 및 `.source-header.json` | 라이선스·설계 의도·한계 기술 정합성 판정 및 초기화 헤더 |

---

### [3단계 · 붕괴 지점과 변화 측정] 실환경·커널 실측 및 프롬프트·결정 역추적 (`6개`)

| 저장소 | 만든 의도 | 역할과 책임 | 입력 (`In`) | 출력 (`Out`) |
| :--- | :--- | :--- | :--- | :--- |
| **18**<br>[react-next-spring-postgresql-terraform-aws](https://github.com/coralstay/react-next-spring-postgresql-terraform-aws) | 앞서 세운 규칙과 태스크 추적 체계가 실제 풀스택 웹·DB·인프라 변경에서 어디서 마찰을 겪고 어떻게 동작하는지 시험하기 위해 제작 | Next.js 16 · Spring Boot 4(Java 25) · PostgreSQL 18(`SQLState` 분리·비풀링 마이그레이션) · Rocky VM `k3s` · 월 `$30` Spot 비용 하드 게이트 통합 타겟 | HTTP/OAuth 요청, DB 트랜잭션, Terraform·VM 설정 | 경계면 검증된 풀스택 베이스라인 및 실전 붕괴·마찰 측정 데이터 |
| **19**<br>[ebpf-wire-to-code-tracer](https://github.com/coralstay/ebpf-wire-to-code-tracer) | 패킷부터 소켓·스케줄러·유저 코드까지의 실제 지연을 재고, 유저스페이스 시뮬레이터의 ‘가짜 정상 판정’이 실커널에서 무너지는 지점을 잡기 위해 제작 | C/Python 기반 L2~L7 6계층 eBPF 프로토타입(`krayctl`) 구현 및 Rocky Linux 실커널 대조 검증 *(무음 폴백·오프셋 불일치 적발 실험장)* | 커널·RFC 명세, `progs/*.bpf.c` 이벤트, 실커널 네트워크 트래픽 | 계층별 지연 실측치 및 시뮬레이터 vs 실커널 괴리 감사 리포트 |
| **20**<br>[troubleshooting](https://github.com/coralstay/troubleshooting) | 실제 시스템이 무너진 장애 상황에서 추측을 버리고 업스트림 원전 코드와 최소 재현 실험으로 정확한 붕괴 조건을 규명하기 위해 제작 | 장애별 원인 분석서와 100% 재현·복구 코드 보관 (사례 #1: OpenSSH·Secretive 원전 대조로 `SOCK_STREAM` 4B `short read` 붕괴 조건 `0/5 -> 5/5` 재현 및 C 프레임 재조립 실증) | 장애 현상, 업스트림 C/Swift 원문, 분할 바이트 스트림(`secretive_repro.py`) | 결정론적 재현 스크립트, C 재조립 릴레이(`framing_demo.c`), 근본 원인 보고서 |
| **21**<br>[central-docs-collector](https://github.com/coralstay/central-docs-collector) | 30일 뒤 사라지는 자연어 프롬프트와 태스크 결정·실행 흔적을 유실·민감정보 노출 없이 모아 시계열 변화를 추적하기 위해 제작 | 4대 AI 도구 프롬프트 Append-only 병합, 다계층 개인정보·시크릿·저작권 정화 필터, `L0~L4` 5계층 분류 및 `launchd` 주기 스냅샷 (`central-docs`) | 워크스페이스 문서·`Backlog.md` 카드·커밋 및 로컬 세션 로그 | 정화 완료된 공개 중앙 아카이브([`central-docs`](https://github.com/coralstay/central-docs)) 및 커버리지 감사표 |
| **22**<br>[central-docs](https://github.com/coralstay/central-docs) | 어떤 도서를 읽고 어떤 자연어 프롬프트와 의사결정 카드를 거쳐 시스템이 변해왔는지 원장 그대로 검증·열람할 수 있게 하기 위해 제작 | `1,838`개 설계·태스크·규칙 자산(`L0~L4`), `4,770`건 정화 프롬프트 원장, `234`건 보유 도서·논문 `ISBN-13`(체크섬 100%·판권 OCR 25권)·`DOI`·`arXiv` 대장 공개 | `central-docs-collector` 정화 산출물 및 서지 검증 대장 | 저장소별 `by-repo/`, 계층별 `prompt-hierarchy/`, [`verified-library-catalog.md`](https://github.com/coralstay/central-docs/blob/main/references/verified-library-catalog.md) |
| **23**<br>[github-gardenning](https://github.com/coralstay/github-gardenning) | 4,770건의 자연어 프롬프트와 코드 커밋을 대조해 의도가 코드로 반영될 때 실제로 어떤 변화가 일어났는지 재측정·정리하기 위해 제작 | 전체 워크스페이스 트리 맵(`maps/00~06`), 프롬프트 의도별 코드 결정·붕괴 방어 매핑(`prompt-methods/01~09`), 프로필 대문 설계 원본 보관 | 전 저장소 코드베이스·커밋·프롬프트 코퍼스 및 서지 메타데이터 | 9편의 의도-코드 추적 보고서 및 워크스페이스 종합 지도 |

> **보조 확장 트랙 및 구 이력 보관 조직**:
> - [`freeride/layout.yaml`](https://github.com/coralstay/freeride/blob/main/layout.yaml)에는 독립 Git 저장소 외에 도메인 확장용 로컬 스캐폴딩 폴더 7종(`handcrafted-ts`, `math`, `real-estate`, `architecture`, `business`, `learning`, `research`)이 정의되어 있습니다.
> - 재초기화 이전의 초기 실험 커밋·PR·이슈 원형(18개 저장소)은 읽기 전용 보관 조직 **[coralstay-archive](https://github.com/coralstay-archive)** 에 전부 공개(`Public · Archived`)되어 있습니다.

---

## 3. 로컬 워크스페이스 디렉터리 구조 (`~/githubs`)

로컬 루트(`~/githubs`)는 단일 `PATH` 진입점(`bin/` 55종 CLI)과 포크 없는 오프라인 오픈소스 번들 보관소(`opensource/` 48종, `Backlog.md`·`ruff`·`googletest`·`shellspec` 등 포함)로 묶여 재현됩니다.

```text
~/githubs/
├── .github-profile/             # [03] GitHub 프로필 대문 (루트 README.md 심링크 원본 + 자체 SVG 배지)
├── bin/                         # 통합 실행 CLI 심링크 55종 (자체 도구 16종 + Backlog.md 등 오픈소스 39종)
├── coralstay-software-factory/  # [13~16] 상위 SDD 설계 + components/ 3개 태스크 실행·훅·커밋 추적 저장소
├── dev-tools/                   # [01, 12, 17, 19, 21] 런타임 툴체인 · eBPF · 에디터 · 헤더 · 아카이브 수집기
├── freeride/                    # [04~11] 도서·논문 코드 표현 루트 + doctree + 실험 저장소 6종 + 스캐폴딩 7종
├── opensource/                  # 48종 외부 오픈소스 Git Bundle (.bundle + 태그별 워크트리, Fork 0개)
├── toy-project/                 # [18] 풀스택 · 리눅스 VM · 클라우드 경계 검증 타겟
├── troubleshooting/             # [20] 실전 장애 붕괴 조건 규명 · 100% 재현 코드 아카이브
└── upkeep/                      # [02] 하드웨어 서명 신원 분리 · 저장소 운영 가드
```
