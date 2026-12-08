<div align="center">

# coralstay

**Reference-Driven Engineering Kata Workbench · Deterministic ACI Harness · Systems Observability**

[![Repositories](https://img.shields.io/badge/repositories-23%20Public%20%2B%2018%20Archive-181717?logo=github&logoColor=white)](https://github.com/coralstay?tab=repositories)
[![CentralDocs](https://img.shields.io/badge/central--docs-4%2C770%20Prompts%20%C2%B7%20234%20ISBN%20Ledger-6E56CF)](https://github.com/coralstay/central-docs)
[![Library](https://img.shields.io/badge/references-234%20Books%20%26%20Papers%20%2B%2048%20OSS%20Bundles-0969DA)](https://github.com/coralstay/central-docs/blob/main/references/verified-library-catalog.md)
[![Platform](https://img.shields.io/badge/platform-macOS%20arm64%20%C2%B7%20Linux%20eBPF-000000?logo=apple&logoColor=white)](https://github.com/coralstay/dev-toolchain)
[![Stack](https://img.shields.io/badge/stack-C%2FC%2B%2B17%20%C2%B7%20Java%2025%20%C2%B7%20Python%203.12%20%C2%B7%20SQL%20%C2%B7%20TLA%2B%20%C2%B7%20POSIX%20sh-2EA44F)](https://github.com/coralstay/dev-toolchain)

</div>

---

## 소개: 왜 이 23개 저장소를 만들고 실험하는가

이 워크스페이스의 23개 공개 저장소(실행 워크스페이스 `21개` + 중앙 지식·프롬프트·서재 대장 아카이브 **[central-docs](https://github.com/coralstay/central-docs)** + 아키텍처·프롬프트 역공학 분석 **[github-gardenning](https://github.com/coralstay/github-gardenning)**, 및 구 이력 보존 조직 **[coralstay-archive](https://github.com/coralstay-archive)** `18개`)는 유행하는 AI 메타툴링(도구를 위한 도구)이 아닙니다.  
**대학에서 전공한 컴퓨터공학·소프트웨어학 기초 원리**(학부 시절 수행한 그래프 신경망 `GCN` 텍스트 분류와 자연어 처리 `STT 발화 의도 분석`·형태소 분석 프로젝트를 비롯해 시스템분석및설계, 운영체제, 시스템프로그래밍, 자료구조·알고리즘, 데이터베이스, 객체지향, 이산·공학수학)와 **230여 권(`234건`: 16개 분야 단행본 `222권` + 상시 참조 논문 `12편` + 설계 인용 논문 `69편+`)의 원서·학술 논문 및 `48종` 오픈소스 코드를 만화책처럼 읽는 습관**에서 출발한 **현재진행형 개인 공학 실험실**입니다.

- **일하는 태도 (`Computational Thinking`과 실전 현장 경험)**: 문제를 분해·추상화하고 불변식과 자동 검증으로 풀어내는 **컴퓨테이셔널 씽킹(Computational Thinking)** 은 주로 소프트웨어 엔지니어로서 코드와 시스템을 다룰 때 사용하는 도구입니다. 동시에 **공사 현장 경험과 숙박업 운영 경험**을 거치며 현장의 변수 속에서 다양한 사람들과 직접 부딪히고 소통·조율하며 **사람과 함께 일하는 방식 또한 몸으로 익혔기에**, 기계와 코드에는 엄격한 규칙을 적용하되 사람과의 협업에서는 현장의 호흡과 신뢰를 우선합니다.
- **탐구 질문**: *무엇이 실질적인 소프트웨어 생산성을 만들고, 프로그래밍 품질과 ‘좋은 코드의 조건’(경계 은닉, 낮은 결합·높은 응집, 검증 가능한 불변식, 거짓 통과 없는 테스트)을 결정하는가?*
- **동작 원리 (`freeride` 추출 ➔ `agent-orchestrator` 주입)**: 상류 **[freeride](https://github.com/coralstay/freeride)** 트랙에서 원서·논문·오픈소스를 **코딩 카타(Coding Kata)**로 직접 치고 검증해 인간 설계자의 판단 오류를 줄이고, 거기서 정제된 스니펫·오답 경계(`PITFALLS`)·채점 기준(`Q-1`)을 하류 **[agent-orchestrator](https://github.com/coralstay/agent-orchestrator)** 및 결정론적 훅 게이트(**[claude-code-agile-hooks](https://github.com/coralstay/claude-code-agile-hooks)**)에 주입합니다.
- **동시 체득**: 이 워크벤치와 에이전트-컴퓨터 인터페이스(ACI) 하니스를 **만드는 사람**(파서·훅·오케스트레이터·eBPF·`TLA+` 구현자)과 **사용하는 사람**(AI 정답 대필이 차단된 스켈레톤 수련자) 모두가 컴퓨터공학 원리를 몸으로 체득하고 반증 실험할 수 있도록 설계되어 있습니다.

---

## 전체 아키텍처 다이어그램 (23개 저장소 직렬·순환 구조)

```mermaid
flowchart TD
    subgraph L0["[계층 0] 기반 런타임 · 신원 보안 · 대문 (3개 저장소 + @oss 48종)"]
        R01["01. dev-toolchain<br/>언어 8종 · @oss 48종 번들 · 21레포 SSOT"]
        R02["02. upkeep<br/>인간(Touch ID)/AI 서명키 분리 · 운영 가드"]
        R03["03. coralstay (.github-profile)<br/>전체 아키텍처 대문 · 워크스페이스 진입점"]
    end

    subgraph L1["[계층 1 · 상류] 234권 원서·논문 해부 -> 수동 코딩 카타 체득 -> 스니펫·판정기준 추출 (9개 저장소)"]
        R04["04. freeride<br/>수련 연합 루트 토폴로지 (layout.yaml)"]
        R05["05. doctree<br/>234권 대장 · 2단 VLM 추출 · 카타 스캐폴더"]
        R06["06. handcrafted-python<br/>100쪽 통제 실험 · CPython/ML 카타"]
        R07["07. handcrafted-cpp<br/>C/C++17 · 알고리즘 · Linux/BPF 카타"]
        R08["08. handcrafted-java<br/>Java 25 JLS/JVMS 원전 검증 카타"]
        R09["09. databases<br/>7종 DBMS 실행계획 · MVCC · SQL 튜닝 카타"]
        R10["10. devOps-LifeCycle<br/>AWS IaC · 66개 TLA+ 불변식 · OPA 검증"]
        R11["11. coding-style-refactoring-principles<br/>9대 고전 명저 리팩터링 · CQS 테스트 카타"]
        R12["12. omnivim<br/>4대 에디터 키맵 단일화 · 144팁 무-LLM 채점"]
        R04 --> R05
        R05 --> R06 & R07 & R08 & R09 & R10 & R11
    end

    subgraph L2["[계층 2 · 하류] 추출 기준(Q-1)·규칙 주입 및 격리 에이전트 실행 하니스 (5개 저장소)"]
        R13["13. coralstay-software-factory<br/>Sigkill Foundry 상위 SDD 5문서 · 반증 기준"]
        R14["14. agent-orchestrator<br/>독립 worktree 스폰·회수 · Q-1/정책 주입"]
        R15["15. claude-code-agile-hooks<br/>39종 무의존 절차·TDD·보안·서명 게이트"]
        R16["16. coding-agent-git-commit-tool<br/>우회 불가 단일 훅 · 출처 트레일러 기록"]
        R17["17. source-header<br/>SPDX 헤더 · [왜·동작·확인·한계] 4단 린터"]
        R13 --> R14 & R15 & R16
    end

    subgraph L3["[계층 3] 실환경 타겟 검증 · 커널/소켓 원천 실측 · 전수 아카이브 환류 (6개 저장소)"]
        R18["18. react-next-spring-postgresql-terraform-aws<br/>풀스택 · Rocky VM · Spot $30 IaC 타겟"]
        R19["19. ebpf-wire-to-code-tracer<br/>L2~L7 eBPF 프로토타입 · 실커널 교차검증"]
        R20["20. troubleshooting<br/>SOCK_STREAM short read 재현 · C 재조립"]
        R21["21. central-docs-collector<br/>4대 AI 프롬프트·결정·커밋 다계층 정화 수집기"]
        R22["22. central-docs<br/>4,770 프롬프트 · 234권 서지 검증 공개 원장"]
        R23["23. github-gardenning<br/>아키텍처 지도 · 의도적 프롬프트 역공학 분석"]
        R21 --> R22
        R22 --> R23
    end

    L0 -->|"고정 런타임 · @oss 번들 · 서명키 공급"| L1 & L2 & L3
    L1 -->|"검증된 스니펫 · PITFALLS · Q-1 판정기준 주입"| L2
    L2 -->|"격리 실행 · 39종 훅 · 헤더/커밋 규율 적용"| L3
    R18 & R19 & R20 -->|"실행 로그 · 실패 패턴 · ADR 생성"| R21
    R22 & R23 -->|"오류 군집화 분석 및 규칙·카타 환류"| L1 & L2
```

---

## 23개 프로젝트 요약 명세 (의도 · 역할과 책임 · 입력 · 출력)

### [계층 0] 기반 런타임 · 신원 보안 · 대문 (`3개`)

| 저장소 | 만든 의도 | 역할과 책임 | 입력 (`In`) | 출력 (`Out`) |
| :--- | :--- | :--- | :--- | :--- |
| **01**<br>[dev-toolchain](https://github.com/coralstay/dev-toolchain) | 자동 업데이트로 도구·참조 코드가 깨지는 외재적 부하를 없애고 환경을 결정론적으로 재현하기 위해 제작 | 언어 런타임 8종(`asdf`), 오픈소스 48종(`.bundle`), 21개 저장소 심링크·에이전트 담당(`owner`) 단일 선언 및 드리프트 검증 (`dev-toolchain`) | `.tool-versions`, `workspace/{repos,links,tools}.tsv` | 고정된 로컬 런타임·버전별 워크트리, 불일치 시 `exit 1` |
| **02**<br>[upkeep](https://github.com/coralstay/upkeep) | 인간 승인권(Touch ID)과 AI 에이전트 서명 신원을 암호학적으로 분리하고 운영 실수를 막기 위해 제작 | Secure Enclave 기반 3신원(`human` / `ai-claude-code` / `ai-antigravity`) SSH 서명 분리, 6중 안전 게이트 저장소 재초기화·이관 런북 관리 | 하드웨어 공개키, 운영 백로그 카드, 사용자 Touch ID 승인 | 분리된 Git 서명 환경, 안전한 저장소 재초기화·마찰 기록 |
| **03**<br>[coralstay](https://github.com/coralstay/coralstay) | 전체 저장소 간의 유기적 흐름과 입출력을 외부 방문자와 로컬 루트(`~/githubs/README.md`)에 한눈에 안내하기 위해 제작 | 21개 저장소 통합 아키텍처 대문 렌더링 및 워크스페이스 진입점 제공 | 계층별 아키텍처 다이어그램 및 저장소 명세 마크다운 | `github.com/coralstay` 프로필 대문 및 로컬 루트 안내서 |

---

### [계층 1 · 상류] 원서·논문 해부 ➔ 코딩 카타 체득 ➔ 스니펫·판정기준 추출 (`9개`)

| 저장소 | 만든 의도 | 역할과 책임 | 입력 (`In`) | 출력 (`Out`) |
| :--- | :--- | :--- | :--- | :--- |
| **04**<br>[freeride](https://github.com/coralstay/freeride) | 234권 원서·논문을 눈으로만 읽지 않고 직접 손으로 치고 테스트해 원리를 체득·추출하기 위해 제작 | 하위 수련 저장소·스캐폴딩 트랙의 공통 토폴로지(`layout.yaml`), 저작권 원본 3중 격리(`.gitignore`), 공통 카타 디렉터리 규격 정의 | `layout.yaml` 컴포넌트 선언 및 공통 도식·카타 규약 | 전 트랙 표준 카타 구조(`main.*`, `test.*`, `PITFALLS.md`, `.skeleton/`) |
| **05**<br>[doctree](https://github.com/coralstay/doctree) | 대량 기술 PDF에서 서식 왜곡·악성 객체 없이 코드와 본문을 정확히 추출하고 순수 수련 뼈대를 배포하기 위해 제작 | 234권 서재 `SHA-256` 동기화·분류, 64B 슬라이딩 윈도 PDF 위협 감사, 2단 VLM 추출(평문 교정 + 선택적 비전 `34%`), 트랙 스캐폴딩 (`doctree`) | Google Drive 메타(`readonly`), 로컬 PDF, `category_tree.yaml` | 정적 도서 대장, 무왜곡(`EAR 0%`) 마크다운/IR, 초기화된 카타 스켈레톤 |
| **06**<br>[handcrafted-python](https://github.com/coralstay/handcrafted-python) | 추출 파이프라인 품질을 통계적으로 실증하고 CPython 내부·ML/LLM 원리를 코드로 검증하기 위해 제작 | 13권(`7,344p`) 층화 표본 100쪽 대응표본 통제 실험(순수 파이썬 정확 통계 엔진 `stats.py`) 수행 및 Python·ML 심화 카타/스니펫 추출 | 100쪽 고정 표본, Python/ML 원서 예제 및 오픈소스 참조 | 통제 실험 성적표(`EAR 0.00%`), 심화 카타 모듈 및 검증 스니펫 |
| **07**<br>[handcrafted-cpp](https://github.com/coralstay/handcrafted-cpp) | CMake 재빌드 지연 없이 C/C++17·알고리즘·리눅스 시스템 원서를 즉각 실험하고 가짜 스텁 한계를 검증하기 위해 제작 | `libgtest_main.a` 직접 링크 기반 `0.1초` 고속 테스트 러너 구동 및 C++/알고리즘/시스템 카타 프로토타이핑 *(신규 추출 파이프라인 재적용 중)* | C++17·알고리즘·TLPI 예제, 학습자 작성 `main.cpp`/`test.cpp` | 고속 단위 테스트 판정 및 가짜 통과(`EXPECT_TRUE(true)`) 반증 교훈 |
| **08**<br>[handcrafted-java](https://github.com/coralstay/handcrafted-java) | AI 정답 대필로 인한 학습 저하를 막고 Java 25 언어·JVM 명세(JLS/JVMS) 원전을 직접 검증하기 위해 제작 | JLS 25 1~19장 챕터별 `TODO`·`@Disabled` 빈 스캐폴드 제공 및 JDK 25 `--enable-preview` + JUnit 6 실행 검증 *(스켈레톤 리셋 상태)* | JLS 25 챕터 명세, 학습자 직접 타이핑 `*Demo.java` | JLS 규약별 컴파일·단위 테스트 검증 결과 및 JVM 스니펫 |
| **09**<br>[databases](https://github.com/coralstay/databases) | 추상적인 DB 이론 대신 실제 엔진별 옵티마이저 실행계획·MVCC·락 경합을 눈으로 확인하기 위해 제작 | 18권 DB 원서 기반 7종 DBMS 컨테이너(`PostgreSQL`, `MySQL`, `Oracle XE` 등) 구동 및 실행계획(`EXPLAIN`) 대조 카타 *(원서 실재 쿼리 전환 중)* | `schema.sql`, 학습자 작성 `main.sql`·`test.sql` | 엔진별 실행계획·성능 실측치 및 SQL 튜닝/안티패턴 규칙 |
| **10**<br>[devOps-LifeCycle](https://github.com/coralstay/devOps-LifeCycle) | 클라우드 배포 전 상태 전이 버그와 ‘공허한 참(Vacuous Truth)’ 명세 오류를 오프라인에서 먼저 잡기 위해 제작 | 30개 AWS 시나리오의 Terraform `mock_provider` 테스트, OPA 정책 검증, 66개 `TLA+` 시제 불변식(고의 버그 주입 비공허성 검증) 수행 | Terraform 모듈 36종, `spec.tla`/`.cfg`, OPA Rego 정책 | 비공허성이 입증된 아키텍처 불변식 및 오프라인 IaC 검증 리포트 |
| **11**<br>[coding-style-refactoring-principles](https://github.com/coralstay/coding-style-refactoring-principles) | 9대 소프트웨어 설계·리팩터링·테스트 고전에서 ‘좋은 코드의 조건’을 실행 가능한 규칙으로 뽑아내기 위해 제작 | 명령-조회 분리(CQS)에 따른 상태 검증 우선 테스트와 다언어(`C++`·`TS`·`Java`·`Python`) 동작 보존 리팩터링 수련 *(원서 예제 기반 재구축 중)* | 코드 스멜·강결합 예제 코드 및 리팩터링 과제 | 하류 훅 게이트와 리뷰어 판정 기준(`Q-1`)에 주입할 품질 규칙 |
| **12**<br>[omnivim](https://github.com/coralstay/omnivim) | 에디터마다 다른 단축키 마찰을 없애고 144개 텍스트 편집 기술을 즉각적인 피드백으로 체화하기 위해 제작 | 4개 환경(Neovim·Vim·IdeaVim·VS Code) 키바인딩 단일 원천 동기화 및 헤드리스 Neovim `0.1초` 바이트 `diff` 채점기(`omnivim-ai`) 운영 | 공통 키맵(`vimrc_practical.vim`), 사용자 실제 키 입력 시퀀스 | 크로스 IDE 설정 동기화 및 LLM 없는 결정론적 편집 채점 결과 |

---

### [계층 2 · 하류] 추출 기준(`Q-1`)·규칙 주입 및 격리 에이전트 실행 하니스 (`5개`)

| 저장소 | 만든 의도 | 역할과 책임 | 입력 (`In`) | 출력 (`Out`) |
| :--- | :--- | :--- | :--- | :--- |
| **13**<br>[coralstay-software-factory](https://github.com/coralstay/coralstay-software-factory) | 한 세션 안에서 구현과 검토를 겸할 때 생기는 자기합리화 편향을 프로세스 격리로 끊기 위해 제작 | ‘독립 프로세스 스폰 + 종료 시 `kill -9` 회수’ 아키텍처(Sigkill Foundry) 5부작 SDD 설계서, 하위 저장소 전파 계약(`Refs:`), 반증 실험(`Q-1~Q-20`) 정의 | 아키텍처 요구사항, 논증 사슬, Graphviz/Mermaid 도식 원본 | 상위 설계 계약서(`26문서`) 및 테마 적응형 SVG 다이어그램(`21종`) |
| **14**<br>[agent-orchestrator](https://github.com/coralstay/agent-orchestrator) | 상류(`freeride`)에서 추출한 채점 기준·정책을 주입받아 에이전트를 격리 워크트리에서 안전하게 구동·심사하기 위해 제작 | 미병합 브랜치 락 확인, 태스크별 `git worktree` 격리 스폰(`$1` 상한·`push` 차단), `SIGTERM -> SIGKILL` 회수, 백로그 상태 기반 독립 `Verdict` 판정 *(워킹 스켈레톤 검증 완료, `Q-1` 주입 실험 중)* | 백로그 태스크 ID, 할당 정책(`AllocationPolicy`), 상류 판정 기준(`Q-1`) | 격리된 태스크 브랜치 커밋, 실패 시 검시용 보존 워크트리 |
| **15**<br>[claude-code-agile-hooks](https://github.com/coralstay/claude-code-agile-hooks) | 자연어 프롬프트 지시를 무시하는 에이전트의 편집·커밋·종료를 밀리초 단위로 가로채 공학 규율을 물리 강제하기 위해 제작 | 훅 간 `import 0건` 독립 스크립트 39종으로 계획 승인(Touch ID `%GK`), 편집 시점 선행 테스트(TDD), 설정 변조 차단, 위상 정렬 작업 순서를 강제 (`agile-hooks-install`, `work-order`) | 에이전트 생애주기 이벤트 JSON(`PreToolUse` 등), `backlog/` 카드 | 허용(`exit 0`) 또는 사유 피드백 차단(`exit 2`), 세션 감사 로그 |
| **16**<br>[coding-agent-git-commit-tool](https://github.com/coralstay/coding-agent-git-commit-tool) | 에이전트의 `--no-verify` 훅 우회를 막고 모든 커밋에 위조 없는 작업·모델 출처를 남기기 위해 제작 | 우회 불가능한 `prepare-commit-msg` 단일 훅에서 제목 규격 검사 및 출처 트레일러 자동 부착 *(강결합을 부르던 토큰 계측은 분리 제거)* | `git commit -m/-F` 메시지, 태스크 브랜치명, 에이전트 환경변수 | `Task-Id`·`AI-Agent`·`Signed-off-by`가 기록된 정규화 커밋 |
| **17**<br>[source-header](https://github.com/coralstay/source-header) | 모든 코드 파일이 스스로 존재 이유와 한계를 밝히게 하고 본문 중간의 장황한 주석 오염을 막기 위해 제작 | 외부 의존성 없는 23종 확장자 SPDX 라이선스 검증, `[왜·동작·확인·한계]` 4단 머리말 검사(`Q001`), 파일 하단 번호 노트(`---- N`) 매칭 린트 (`source-header`) | 23종 확장자 소스·문서 파일 및 `.source-header.json` | 라이선스·설계 의도·하단 노트 정합성 판정 및 자동 초기화 헤더 |

---

### [계층 3] 실환경 타겟 검증 · 커널/소켓 원천 실측 · 전수 아카이브 환류 (`6개`)

| 저장소 | 만든 의도 | 역할과 책임 | 입력 (`In`) | 출력 (`Out`) |
| :--- | :--- | :--- | :--- | :--- |
| **18**<br>[react-next-spring-postgresql-terraform-aws](https://github.com/coralstay/react-next-spring-postgresql-terraform-aws) | 상·하류에서 만든 경계 방어·테스트·비용 가드 규칙이 실제 풀스택 웹·인프라 코드에서 작동하는지 실증하기 위해 제작 | Next.js 16 · Spring Boot 4(Java 25) · PostgreSQL 18(`SQLState` 분리·비풀링 마이그레이션) · Rocky VM `k3s` · 월 `$30` Spot 비용 하드 게이트 통합 검증 *(실배포 전 검증 단계)* | HTTP/OAuth 요청, DB 트랜잭션, Terraform·VM 설정 | E2E/경계면 검증된 풀스택 베이스라인 및 하니스 실전 마찰 데이터 |
| **19**<br>[ebpf-wire-to-code-tracer](https://github.com/coralstay/ebpf-wire-to-code-tracer) | NIC 패킷부터 소켓·스케줄러·유저 코드까지의 지연을 추적하고, 에이전트의 ‘시뮬레이터 가짜 통과’를 실커널로 검증하기 위해 제작 | L2~L7 6계층 eBPF 프로토타입(`krayctl`) 구현 및 Rocky Linux 실커널 대조 감사 *(본체 수동 검수 초기 단계 — 시뮬레이터 무음 폴백·오프셋 오보고 적발 실험장)* | 커널·RFC 명세, `progs/*.bpf.c` 이벤트, 실커널 네트워크 트래픽 | 계층별 지연 추적 데이터 및 시뮬레이터 vs 실커널 괴리 감사 리포트 |
| **20**<br>[troubleshooting](https://github.com/coralstay/troubleshooting) | ‘동시성 문제일 것’이라는 피상적 추측을 배격하고 업스트림 원전 코드 독해와 재현 실험으로 근본 원인을 규명하기 위해 제작 | 장애별 원인 분석서와 결정론적 재현·수정 POC 보관 (사례 #1: OpenSSH·Secretive 원전 대조로 `SOCK_STREAM` 4B `short read` 결함 `0/5 -> 5/5` 완벽 재현 및 C 프레임 재조립 실증) | 장애 현상, 업스트림 C/Swift 원문, 분할 바이트 스트림(`secretive_repro.py`) | 100% 재현 스크립트, C 재조립 릴레이(`framing_demo.c`), 근본 원인 보고서 |
| **21**<br>[central-docs-collector](https://github.com/coralstay/central-docs-collector) | 30일 뒤 휘발되는 AI 세션 로그와 흩어진 설계 결정을 유실·민감정보 노출 없이 모아 상·하류 규칙 개선의 원천 데이터로 환류시키기 위해 제작 | 4대 AI 도구(`Claude`·`Antigravity`·`Codex`·`Cursor`) 프롬프트 Append-only 병합, 다계층 개인정보·시크릿·저작권 정화 필터, `L0~L4` 5계층 분류 및 `launchd` 스냅샷 (`central-docs`) | 워크스페이스 문서·ADR, 로컬 AI 세션 로그(읽기 전용), 비공개 정화 사전 | 정화 완료된 공개 중앙 지식 베이스([`central-docs`](https://github.com/coralstay/central-docs)) 및 감사 리포트 |
| **22**<br>[central-docs](https://github.com/coralstay/central-docs) | 전 저장소를 만들며 작성한 실제 프롬프트 코퍼스와 아키텍처 의사결정, 보유 도서·논문 234건의 실물 서지 근거를 투명하게 검증·보존하기 위해 제작 | `1,838`개 설계·결정·규칙 자산(`L0~L4`), `4,770`건 정화 프롬프트 원장, `234`건 보유 서재 `ISBN-13`(체크섬 100%·판권 OCR 25권)·`DOI`·`arXiv` 시계열 대장 통합 공개 | `central-docs-collector` 정화 파이프라인 산출물 및 서지 검증 대장 | 저장소별 `by-repo/`, 계층별 `prompt-hierarchy/`, [`verified-library-catalog.md`](https://github.com/coralstay/central-docs/blob/main/references/verified-library-catalog.md) |
| **23**<br>[github-gardenning](https://github.com/coralstay/github-gardenning) | 4,700+ 프롬프트와 21개 코드베이스를 역추적해 어떤 공학적 의도와 피드백 루프가 실제 설계 결정으로 이어졌는지 정리하기 위해 제작 | 전체 워크스페이스 트리 맵(`maps/00~06`), 도메인별 의도적 프롬프트 기법 및 코드 결정 매핑(`prompt-methods/01~09`), 프로필 대문 설계 원본 보관 | 전 저장소 코드베이스·커밋·프롬프트 코퍼스 및 서지 메타데이터 | 9편의 프롬프트 공학·코드 결정 검증 보고서 및 워크스페이스 종합 지도 |

> **보조 확장 트랙 및 과거 이력 보관 조직**:
> - [`freeride/layout.yaml`](https://github.com/coralstay/freeride/blob/main/layout.yaml)에는 독립 Git 저장소 외에 도메인 확장용 로컬 스캐폴딩 폴더 7종(`handcrafted-ts`, `math`, `real-estate`, `architecture`, `business`, `learning`, `research`)이 정의되어 있습니다.
> - 재초기화 이전의 초기 실험 커밋·PR·이슈 원형(18개 저장소)은 읽기 전용 보관 조직 **[coralstay-archive](https://github.com/coralstay-archive)** 에 전부 공개(`Public · Archived`)되어 있습니다.

---

## 로컬 워크스페이스 토폴로지 & 2계층 `.tool-versions` / `@oss` 번들

로컬 루트(`~/githubs`)는 단일 `PATH` 진입점(`bin/` 55종 CLI)과 포크 없는 오프라인 오픈소스 번들 보관소(`opensource/` 48종)로 묶여 재현됩니다.

```text
~/githubs/
├── .github-profile/             # [03] GitHub 프로필 대문 (루트 README.md 심링크 원본)
├── bin/                         # 통합 실행 CLI 심링크 55종 (자체 도구 16종 + 오픈소스 39종)
├── coralstay-software-factory/  # [13~16] 상위 SDD 설계 + components/ 3개 하니스 저장소
├── dev-tools/                   # [01, 12, 17, 19, 21] 툴체인 · eBPF · 에디터 · 헤더 · 문서 수집기
├── freeride/                    # [04~11] 원서 해부 루트 + doctree + 코딩 카타 저장소 6종 + 스캐폴딩 7종
├── opensource/                  # 48종 외부 오픈소스 Git Bundle (.bundle + 태그별 워크트리, Fork 0개)
├── toy-project/                 # [18] 풀스택 · 클라우드 IaC 타겟 레퍼런스
├── troubleshooting/             # [20] 실전 장애 근본 원인 규명 · 재현 코드 아카이브
└── upkeep/                      # [02] 하드웨어 서명 신원 분리 · 저장소 운영 가드
```

- **1계층 (전역 SSOT)**: [`dev-toolchain/.tool-versions`](https://github.com/coralstay/dev-toolchain/blob/main/.tool-versions) (`~/.tool-versions` 심링크) — 언어 런타임 8종(`nodejs`, `pnpm`, `java`, `gradle`, `python`, `uv`, `rust`, `golang`) + 오픈소스 48종(`# @oss`) 태그 고정
- **2계층 (프로젝트 오버라이드)**: `<project>/.tool-versions` — 프로젝트별 버전을 선언하면 `dev-toolchain sync`가 `.opensource/<이름>` 심링크와 오프라인 `.bundle` 워크트리를 동기화합니다.
