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

### 전체 프로그램 동작 흐름 (저장소별 실제 역할과 연결 과정)

```mermaid
flowchart TD
    subgraph BASE["0. 기반 환경과 서명 분리 (dev-toolchain · upkeep)"]
        ENV["dev-toolchain · upkeep<br/>모든 저장소의 언어 버전과 오프라인 오픈소스 도구(Backlog.md 등 48종)를 고정하고<br/>사람(Touch ID 하드웨어 키)과 AI 에이전트의 서명 키를 물리적으로 분리"]
    end

    subgraph STEP1["1. 문서를 읽고 두 갈래 코드로 축적 (freeride · doctree · 실습 저장소들)"]
        DOCTREE["doctree<br/>기술 서적·문서(PDF)를 광학 인식(OCR)과 시각 모델(VLM)로 깨짐 없이 읽어 구조화하고<br/>장·절별 코드 실습 뼈대를 자동 생성"]

        subgraph TRACKS["freeride 하위 실습 저장소 (handcrafted-python/cpp/java · databases · devOps-LifeCycle · coding-style-refactoring-principles)"]
            LLM_DOC["갈래 A · LLM이 해석한 자연어-코드 파일<br/>문서 내용을 바탕으로 정리한 목표 코드와 자주 틀리는 주의사항"]
            HUMAN_DOC["갈래 B · 사람이 직접 타이핑한 동작 코드<br/>빈 뼈대 위에 직접 손으로 치고(omnivim) 테스트까지 통과시킨 검증된 코드"]
        end

        PICK{"참고할 코드 선택<br/>(LLM 정리본 vs 사람 작성본)"}

        DOCTREE --> LLM_DOC & HUMAN_DOC
        LLM_DOC -->|"LLM 정리본 선택"| PICK
        HUMAN_DOC -->|"사람 작성본 선택"| PICK
    end

    subgraph STEP2["2. 태스크 승인 · 프로세스 킬 문맥 초기화 · 격리 구현 (coralstay-software-factory 계열)"]
        PLAN["Backlog.md + claude-code-agile-hooks (태스크 초안 작성 · 1차 사람 승인)<br/>구현 계획·완료 조건·작업 순서를 훅으로 검사한 뒤 사람이 승인해야 정식 태스크 카드로 확정"]
        KILL1["작성 에이전트 프로세스 강제 종료 (coralstay-software-factory 원칙)<br/>태스크 카드가 확정되면 카드를 쓰던 Claude / CLI 에이전트 프로세스를 kill로 종료해 이전 문맥을 비움"]
        SIGN["upkeep + claude-code-agile-hooks (2차 Touch ID 착수 승인)<br/>사람이 하드웨어 키(Touch ID)로 직접 계획 승인 서명 커밋을 남겨야 코드 작업 착수 허용"]
        ORCH["agent-orchestrator (단일 JVM 오케스트레이터 스폰 · 프롬프트 주입)<br/>전용 작업 공간(git worktree)을 열고 문맥이 비워진 새 CLI 에이전트 프로세스를 부를 때<br/>확정된 태스크 카드 + 1단계에서 고른 참고 코드 파일을 프롬프트로 함께 주입"]
        GATE["claude-code-agile-hooks · source-header · coding-agent-git-commit-tool<br/>선행 테스트·파일 머리말(왜·동작·확인·한계) 통과 시 태스크 ID·에이전트 출처를 커밋에 자동 기록하고<br/>문맥이 분리된 별도 검증 프로세스가 코드 리뷰와 테스트 커버리지를 독립 판정"]
        KILL2["agent-orchestrator 프로세스 강제 회수 · 3차 사람 최종 병합<br/>작업 종료 즉시 에이전트 프로세스를 kill로 제거해 문맥을 폐기하고 완료 여부를 판정<br/>(에이전트는 원격 push 차단 ➔ 사람이 최종 코드 리뷰 후 PR 병합)"]

        PLAN --> KILL1 --> SIGN --> ORCH --> GATE --> KILL2
    end

    subgraph STEP3["3. 실환경 커널 측정 및 기록 · 역추적 (타겟 서비스 · eBPF 측정기 · 중앙 아카이브)"]
        TARGET["react-next-spring-postgresql-terraform-aws<br/>검증·병합된 코드가 리눅스 서버(Rocky Linux VM)와 풀스택 애플리케이션 환경에서 실제 구동"]
        EBPF["ebpf-wire-to-code-tracer (리눅스 커널 나노초 측정기)<br/>애플리케이션 로그로는 보이지 않는 네트워크 패킷 수신 ➔ 커널 대기·스케줄러 지연 ➔ 실제 함수 실행까지<br/>전 구간 시간을 나노초 단위로 실측해 숨은 병목과 시뮬레이터 착시를 판별"]
        ARCHIVE["troubleshooting · central-docs-collector ➔ central-docs · github-gardenning<br/>실측된 장애·병목은 최소 코드로 재현해 남기고, 모든 프롬프트·결정·커밋 변화를 정화·보관하여<br/>다음 태스크 카드의 개선 근거로 다시 전달"]

        TARGET --> EBPF --> ARCHIVE
    end

    ENV -->|"고정 런타임 · 오픈소스 번들 공급"| DOCTREE
    ENV -->|"고정 런타임 · 분리된 서명 키 공급"| PLAN
    PICK -->|"선택한 참고 코드를 프롬프트에 첨부"| ORCH
    KILL2 -->|"사람 최종 리뷰 후 PR 병합"| TARGET
    ARCHIVE -->|"실측된 병목 · 개선점을 다음 태스크 카드로 환류"| PLAN
```

---

## 1. 저장소 아키텍처 카탈로그 (설계 배경 · 핵심 책임 · 참조/트리거 · 산출물)

### [기반 플랫폼] 런타임 고정 · 하드웨어 서명 분리 · 엔트리포인트 (`3개`)

| 저장소 | 설계 배경 | 핵심 책임 | 참조 · 트리거 | 산출물 (Artifacts) |
| :--- | :--- | :--- | :--- | :--- |
| **01**<br>[dev-toolchain](https://github.com/coralstay/dev-toolchain) | 도구 자동 업데이트에 따른 환경 드리프트를 차단하고 동일한 로컬 런타임 기준선 재현 | 언어 런타임(`asdf`), 오픈소스 48종(`.bundle`), 저장소 심링크·주 담당(`Steward`) 단일 선언 및 드리프트 검증 (`dev-toolchain`) | `.tool-versions`, `workspace/{repos,links,tools}.tsv` | 고정된 로컬 런타임·버전별 워크트리, 드리프트 감지 시 `exit 1` |
| **02**<br>[upkeep](https://github.com/coralstay/upkeep) | 사람의 최종 승인권(Touch ID)과 AI 에이전트 서명 신원을 암호학적으로 분리하고 운영 사고 예방 | Secure Enclave 기반 3신원(`human` / `ai-claude-code` / `ai-antigravity`) SSH 서명 분리, 저장소 재초기화·이관 가드 및 운영 마찰 기록 | 하드웨어 공개키, 운영 백로그 스펙, 사용자 Touch ID 서명 이벤트 | 분리된 Git 서명 환경, 아카이브 이관·재초기화 스크립트 및 런북 |
| **03**<br>[coralstay](https://github.com/coralstay/coralstay) | 23개 저장소의 출발 질문과 종단간 파이프라인 토폴로지를 단일 진입점에서 안내 | 자체 정적 SVG 배지, 전체 프로그램 동작 흐름도 및 23개 저장소 아키텍처 카탈로그 제공 | 파이프라인 토폴로지 다이어그램 및 저장소별 명세 | `github.com/coralstay` 프로필 엔트리포인트 및 로컬 루트 가이드 |

---

### [지식 인제스천 · 검증 샌드박스] 기술 문헌 구조화 및 다언어 실행 검증 (`9개`)

| 저장소 | 설계 배경 | 핵심 책임 | 참조 · 트리거 | 산출물 (Artifacts) |
| :--- | :--- | :--- | :--- | :--- |
| **04**<br>[freeride](https://github.com/coralstay/freeride) | 234권 도서·논문의 개념을 열람에 그치지 않고 짧은 실행 코드·단위 테스트 패키지로 표준화 | 하위 실습 저장소·스캐폴딩 트랙의 공통 토폴로지(`layout.yaml`), 저작권 원본 3중 격리(`.gitignore`), 표준 카타 디렉터리 규격 정의 | `layout.yaml` 컴포넌트 매니페스트 및 카타 레이아웃 규약 | 전 트랙 표준 검증 패키지(`main.*`, `test.*`, `PITFALLS.md`, `.skeleton/`) |
| **05**<br>[doctree](https://github.com/coralstay/doctree) | 기술 PDF에서 서식 왜곡·악성 객체 없이 본문과 코드를 추출하고 실습 스켈레톤 프로비저닝 | 234권 서재 `SHA-256` 동기화·분류, 64B 슬라이딩 윈도 PDF 위협 감사, 2단 VLM 추출(평문 교정 + 선택적 비전 `34%`), 트랙 스캐폴딩 (`doctree`) | Google Drive 메타데이터(`readonly`), 로컬 PDF, `category_tree.yaml` | 정적 도서 분류 트리, 무왜곡(`EAR 0%`) 마크다운/섹션 IR, 코드 스켈레톤 |
| **06**<br>[handcrafted-python](https://github.com/coralstay/handcrafted-python) | 문서 추출 파이프라인의 실패 경계를 통계로 실증하고 CPython 내부·ML/LLM 원리를 코드로 검증 | 13권(`7,344p`) 층화 표본 100쪽 대응표본 통제 실험(순수 파이썬 정확 통계 엔진 `stats.py`) 및 Python·ML 실행 모듈/스니펫 검증 | 100쪽 고정 표본, Python/ML 원서 예제 및 오픈소스 소스 | 통제 실험 리포트(`EAR 0.00%`), 실행 검증 모듈 및 승인 스니펫 |
| **07**<br>[handcrafted-cpp](https://github.com/coralstay/handcrafted-cpp) | CMake 전체 재빌드 지연을 제거하고 C/C++17·알고리즘·리눅스 시스템 코드의 가짜 그린 테스트 차단 | `libgtest_main.a` 직접 링크 기반 `0.1초` 고속 테스트 러너 구동 및 C++/알고리즘/시스템 코드 검증 *(신규 추출 파이프라인 재적용 중)* | C++17·알고리즘·TLPI 예제, `main.cpp`/`test.cpp` | 고속 단위 테스트 바이너리·판정 로그 및 공허한 단언(`EXPECT_TRUE(true)`) 반증 기록 |
| **08**<br>[handcrafted-java](https://github.com/coralstay/handcrafted-java) | AI 정답 대필을 차단한 빈 스켈레톤 위에서 Java 25 언어·JVM 명세(JLS/JVMS) 원전 동작 검증 | JLS 25 1~19장 챕터별 `TODO`·`@Disabled` 빈 스캐폴드 제공 및 JDK 25 `--enable-preview` + JUnit 6 실행 검증 *(스켈레톤 리셋 상태)* | JLS 25 챕터 명세, 스켈레톤 기반 `*Demo.java` 구현체 | JLS 규약별 컴파일·JUnit 검증 리포트 및 JVM 스니펫 |
| **09**<br>[databases](https://github.com/coralstay/databases) | 이론적 DB 모델과 실제 스토리지 엔진별 옵티마이저 실행계획·MVCC·락 경합 사이의 차이 실측 | 18권 DB 서적 기반 7종 DBMS 컨테이너(`PostgreSQL`, `MySQL`, `Oracle XE` 등) 구동 및 실행계획(`EXPLAIN`) 비교 *(실재 쿼리 전환 중)* | `schema.sql`, `main.sql`·`test.sql` 쿼리 워크로드 | 엔진별 `EXPLAIN` 실행계획·성능 실측치 및 SQL 안티패턴 경계 |
| **10**<br>[devOps-LifeCycle](https://github.com/coralstay/devOps-LifeCycle) | 클라우드 인프라의 상태 전이 결함과 아무것도 검증하지 않고 통과하는 공허한 형식 명세를 오프라인에서 검출 | 30개 AWS 시나리오의 Terraform `mock_provider` 테스트, OPA 정책 검증, 66개 `TLA+` 불변식(고의 버그 주입 반증 포함) 검증 | Terraform 모듈 36종, `spec.tla`/`.cfg`, OPA Rego 정책 | 돌연변이 버그 주입을 포착한 상태 불변식 및 오프라인 IaC 검증 리포트 |
| **11**<br>[coding-style-refactoring-principles](https://github.com/coralstay/coding-style-refactoring-principles) | 9대 설계·리팩터링·테스트 고전의 원칙 적용 시 모듈 결합도와 회귀 테스트 안정성 변화 검증 | 명령-조회 분리(CQS) 상태 검증 테스트와 다언어(`Python`·`Java`·`C++`·`TS`) 동작 보존 리팩터링 샌드박스 *(원서 예제 기반 재구축 중)* | 코드 스멜·강결합 레거시 예제 및 리팩터링 스펙 | 하류 훅 게이트 및 코드 리뷰 판정 기준(`Q-1`)용 품질 규칙 |
| **12**<br>[omnivim](https://github.com/coralstay/omnivim) | 멀티 에디터 간 키맵 불일치 마찰을 제거하고 144개 텍스트 편집 연산을 바이트 단위 결과로 결정론적 채점 | 4개 환경(Neovim·Vim·IdeaVim·VS Code) 키바인딩 단일 원천 동기화 및 헤드리스 Neovim `0.1초` 바이트 `diff` 채점기(`omnivim-ai`) 운영 | 단일 키맵 명세(`vimrc_practical.vim`), 키스트로크 시퀀스 | 멀티 에디터 동기화 설정 및 무-LLM 결정론적 바이트 채점 결과 |

---

### [오케스트레이션 · 정책 게이트] 백로그 오케스트레이션 · 실행 훅 게이트 · 커밋 프로비넌스 (`5개`)

| 저장소 | 설계 배경 | 핵심 책임 | 참조 · 트리거 | 산출물 (Artifacts) |
| :--- | :--- | :--- | :--- | :--- |
| **13**<br>[coralstay-software-factory](https://github.com/coralstay/coralstay-software-factory) | 단일 세션이 구현과 검증을 겸할 때 발생하는 자기합리화와 문맥 오염을 프로세스 격리로 차단 | `Backlog.md` 태스크 분해 + ‘독립 프로세스 스폰 및 `kill -9` 회수’ 아키텍처(Sigkill Foundry) 5부작 SDD 설계서, 전파 계약(`Refs:`), 반증 질문(`Q-1~Q-20`) 정의 | 시스템 요구사항, 아키텍처 결정(ADR), Graphviz/Mermaid 원본 | 상위 SDD 설계 계약서(`26문서`) 및 테마 적응형 SVG 아키텍처 도식(`21종`) |
| **14**<br>[agent-orchestrator](https://github.com/coralstay/agent-orchestrator) | `Backlog.md` 태스크 스펙을 문맥이 비워진 격리 워크트리 프로세스로 실행하고 독립 판정 수행 | 미병합 브랜치 락 검사, 태스크별 `git worktree` 격리 스폰(`$1` 상한·`push` 차단), `SIGTERM -> SIGKILL` 회수, 백로그 상태 기반 독립 `Verdict` 판정 | `Backlog.md` 태스크 카드(`task-ID.md`), `AllocationPolicy`, 판정 기준(`Q-1`) | 격리 태스크 브랜치 커밋, `Verdict` 판정 로그, 실패 시 디버깅용 보존 워크트리 |
| **15**<br>[claude-code-agile-hooks](https://github.com/coralstay/claude-code-agile-hooks) | 프롬프트 지시만으로는 우회·생략되는 애자일 절차와 테스트 규율을 밀리초 단위 런타임 훅으로 물리 강제 | 훅 간 `import 0건` 독립 스크립트 39종으로 계획 승인(Touch ID `%GK`), 선행 테스트(TDD), 설정 변조 차단, `Backlog.md` 위상 정렬 순서 강제 (`agile-hooks-install`, `work-order`) | 에이전트 라이프사이클 훅 이벤트 JSON(`PreToolUse` 등), `backlog/` 상태 | 실행 허용(`exit 0`) 또는 사유 피드백 차단(`exit 2`), 파이프라인 감사 트레이스 |
| **16**<br>[coding-agent-git-commit-tool](https://github.com/coralstay/coding-agent-git-commit-tool) | 태스크 카드(`Task-Id`)와 실제 코드 커밋·생성 모델 간의 프로비넌스(출처) 사슬을 우회 없이 기록 | `--no-verify` 우회 불가 `prepare-commit-msg` 단일 훅에서 커밋 포맷 검증 및 태스크·에이전트 귀속 트레일러 자동 주입 | `git commit -m/-F` 페이로드, `task/<ID>` 브랜치 컨텍스트, 에이전트 환경변수 | `Task-Id`·`AI-Agent`·`Hooks-Commit`·`Signed-off-by` 트레일러가 기록된 Git 커밋 |
| **17**<br>[source-header](https://github.com/coralstay/source-header) | 프롬프트 기반 제어 환경에서 모든 소스 파일이 설계 이유·검증 근거·적용 한계를 파일 자체에 명시하도록 강제 | 외부 의존성 없는 23종 확장자 SPDX 라이선스 검증, `[왜·동작·확인·한계]` 4단 머리말 검사(`Q001`), 하단 번호 노트(`---- N`) 매칭 린트 (`source-header`) | 23종 확장자 소스·문서 파일 및 `.source-header.json` 정책 | 헤더·설계 메타데이터 린트 리포트(`exit 0/1`) 및 표준 헤더 보일러플레이트 |

---

### [타겟 워크로드 · 커널 관측 · 감사 원장] 풀스택 런타임 · eBPF 실측 · 아카이브 역추적 (`6개`)

| 저장소 | 설계 배경 | 핵심 책임 | 참조 · 트리거 | 산출물 (Artifacts) |
| :--- | :--- | :--- | :--- | :--- |
| **18**<br>[react-next-spring-postgresql-terraform-aws](https://github.com/coralstay/react-next-spring-postgresql-terraform-aws) | 상위 정책 게이트와 오케스트레이션 파이프라인을 실제 풀스택 웹·DB·클라우드 인프라 워크로드에서 종단간 검증 | Next.js 16 · Spring Boot 4(Java 25) · PostgreSQL 18(`SQLState` 분리·비풀링 마이그레이션) · Rocky VM `k3s` · 월 `$30` Spot 비용 하드 게이트 통합 타겟 | HTTP/OAuth 트래픽, DB 트랜잭션, Terraform IaC·VM 매니페스트 | 경계면 검증된 풀스택 애플리케이션 아티팩트 및 운영 마찰·비용 게이트 실측 데이터 |
| **19**<br>[ebpf-wire-to-code-tracer](https://github.com/coralstay/ebpf-wire-to-code-tracer) | 애플리케이션 런타임 시계가 놓치는 커널 내부 유령 지연을 나노초 단위로 계측하고 유저스페이스 시뮬레이터 착시 반증 | C/Python 기반 `L2 XDP ~ L7 Uprobe` 커널 eBPF 트레이서(`krayctl` · `tracer_daemon`) 구동 및 Rocky Linux 실커널 대조 검증 *(무음 폴백·오프셋 불일치 적발 실험장)* | 리눅스 커널 BTF·트레이스포인트 이벤트(`progs/*.bpf.c`), 실커널 네트워크 패킷 | 단일 `req_id` 계층별 나노초 텔레메트리, 병목 판정(`[VERDICT]`) 및 시뮬레이터 괴리 감사 리포트 |
| **20**<br>[troubleshooting](https://github.com/coralstay/troubleshooting) | 실전 런타임 장애 발생 시 추측을 배제하고 업스트림 원전 코드 대조와 결정론적 최소 재현 코드로 붕괴 조건 규명 | 장애별 RCA(근본 원인 분석서)와 100% 재현·복구 바이너리 보관 (사례 #1: OpenSSH·Secretive 원전 대조로 `SOCK_STREAM` 4B `short read` 붕괴 조건 `0/5 -> 5/5` 재현 및 C 프레임 재조립 실증) | 장애 증상 로그, 업스트림 C/Swift 소스, 분할 바이트 스트림(`secretive_repro.py`) | 결정론적 장애 재현 스크립트, C 프레임 재조립 릴레이(`framing_demo.c`), RCA 리포트 |
| **21**<br>[central-docs-collector](https://github.com/coralstay/central-docs-collector) | 로컬 세션 만료(30일)로 휘발되는 프롬프트와 백로그 의사결정·커밋 이력을 민감정보 노출 없이 영구 수집 | 4대 AI 클라이언트 세션 로그 Append-only 병합, 다계층 PII·시크릿·저작권 정화 파이프라인, `L0~L4` 5계층 분류 및 `launchd` 주기 스냅샷 (`central-docs`) | 전 저장소 문서·`Backlog.md` 아티팩트·Git 로그 및 로컬 에이전트 트랜스크립트 | 정화 완료된 공개 중앙 아카이브([`central-docs`](https://github.com/coralstay/central-docs)) 스냅샷 및 수집 커버리지 감사표 |
| **22**<br>[central-docs](https://github.com/coralstay/central-docs) | 참조 문헌·자연어 프롬프트·아키텍처 결정이 시스템 변화로 이어진 전 과정을 외부 검증 가능한 공개 원장으로 제공 | `1,838`개 설계·태스크·규칙 자산(`L0~L4`), `4,770`건 정화 프롬프트 원장, `234`건 보유 도서·논문 `ISBN-13`(체크섬 100%·판권 OCR 25권)·`DOI`·`arXiv` 서지 원장 호스팅 | `central-docs-collector` 정화 파이프라인 출력 및 검증된 서지 메타데이터 | 저장소별 `by-repo/`, 계층별 `prompt-hierarchy/`, [`verified-library-catalog.md`](https://github.com/coralstay/central-docs/blob/main/references/verified-library-catalog.md) |
| **23**<br>[github-gardenning](https://github.com/coralstay/github-gardenning) | 4,770건의 자연어 프롬프트 코퍼스와 실제 코드 커밋·게이트 구현체 간의 인과 매핑 및 아키텍처 역추적 분석 | 전체 워크스페이스 토폴로지 맵(`maps/00~06`), 프롬프트 의도별 코드 결정·붕괴 방어 매핑(`prompt-methods/01~09`), 프로필 엔트리포인트 설계 원본 관리 | 전 저장소 소스 트리·커밋 히스토리·프롬프트 코퍼스 및 서지 원장 | 9편의 프롬프트-코드 프로비넌스 분석 보고서 및 워크스페이스 종합 아키텍처 맵 |

> **보조 확장 트랙 및 구 이력 보관 조직**:
> - [`freeride/layout.yaml`](https://github.com/coralstay/freeride/blob/main/layout.yaml)에는 독립 Git 저장소 외에 도메인 확장용 로컬 스캐폴딩 폴더 7종(`handcrafted-ts`, `math`, `real-estate`, `architecture`, `business`, `learning`, `research`)이 정의되어 있습니다.
> - 재초기화 이전의 초기 실험 커밋·PR·이슈 원형(18개 저장소)은 읽기 전용 보관 조직 **[coralstay-archive](https://github.com/coralstay-archive)** 에 전부 공개(`Public · Archived`)되어 있습니다.

---

## 2. 프로젝트별 미완성 한계 · 아이디어 · 향후 과제 기록

각 저장소에서 아직 해결하지 못한 한계, 구상 중인 아이디어, 후속 작업은 Git 마크다운 원장([`PROJECT_LIMITS_AND_IDEAS.md`](https://github.com/coralstay/github-gardenning/blob/main/PROJECT_LIMITS_AND_IDEAS.md))에 통합 갈무리한 뒤, 실제 착수 시점에 대상 저장소의 `backlog/drafts/`로 승격합니다 *(GitHub Issues는 외부 문의·제보 창구로만 사용합니다)*.

| 저장소 | 하지 못한 한계 (Known Limits) | 아이디어 · 해야 할 일 (Ideas & Next) |
| :--- | :--- | :--- |
| *(기록 대기 — `01 ~ 23`번 순차 정리 중)* | — | — |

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
