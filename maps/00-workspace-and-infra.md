# 00. 워크스페이스 토폴로지 · 공용 인프라(bin / opensource / central-docs) 구조 및 파일 역할 맵

- **작성일**: `2026-11-22`
- **상위 인덱스**: [`../README.md`](../README.md) ([`~/github-gardenning/README.md`](file:///Users/coralstay/github-gardenning/README.md))
- **대상 경로 (Read-Only / 분석 기준)**:
  - [`~/githubs`](file:///Users/coralstay/githubs) *(100% Read-Only)*
  - [`~/central-docs`](file:///Users/coralstay/central-docs) *(100% Read-Only)*
  - [`~/github-gardenning`](file:///Users/coralstay/github-gardenning) *(Read/Write 아키텍처 사유·지도 보관실)*
- **전역 런타임·오픈소스 SSOT**: [`~/.tool-versions`](file:///Users/coralstay/.tool-versions) → [`dev-tools/dev-toolchain/.tool-versions`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/.tool-versions) *(언어 런타임 8종 + `@oss` 오픈소스 48종)*

---

## 목차

1. [전체 워크스페이스 3대 형제 구조 (`~/githubs` · `~/github-gardenning` · `~/central-docs`)](#1-전체-워크스페이스-3대-형제-구조)
2. [`~/githubs/.github-profile` 구조 및 현실 워크스페이스 대조](#2-githubsgithub-profile-구조-및-현실-워크스페이스-대조)
3. [`~/githubs/bin/` 통합 CLI 55종 전수 구조 및 역할·입출력 맵](#3-githubsbin-통합-cli-55종-전수-구조-및-역할입출력-맵)
4. [`~/githubs/opensource/` 48종 (`in-use` 46종 + `to-study` 2종) 전수 구조 및 역할·입출력 맵](#4-githubsopensource-48종-전수-구조-및-역할입출력-맵)
5. [정합성 점검 및 특이사항 요약](#5-정합성-점검-및-특이사항-요약)

---

## 1. 전체 워크스페이스 3대 형제 구조

홈 디렉터리(`~`) 아래에서 개발·사유·문서 집계가 **3대 형제 디렉터리**로 역할 분리되어 연동됩니다.

```text
~/
├── .tool-versions -> ~/githubs/dev-tools/dev-toolchain/.tool-versions
│
├── githubs/                                      # [1] 실전 코드·도구·수련·오픈소스 본진 (Read-Only 조사 대상, 13개 최상위 항목)
│   ├── .DS_Store                                 # macOS Finder 디렉터리 메타데이터 (6,148 B)
│   ├── .github-profile/                          # GitHub 프로필 저장소 (coralstay/coralstay, 3항목)
│   │   ├── .git/                                 # 로컬 Git 메타 (origin: git@github.com:coralstay/coralstay.git)
│   │   ├── LICENSE                               # GNU AGPL-3.0 전문 (34,523 B)
│   │   └── README.md                             # GitHub 프로필 겸 워크스페이스 개요 (8,262 B)
│   ├── .ruff_cache/                              # Ruff 0.16.5 정적 분석 캐시 (총 51개 파일)
│   │   ├── .gitignore                            # 캐시 전체 무시 설정 (35 B)
│   │   ├── CACHEDIR.TAG                          # 표준 캐시 디렉터리 시그니처 (8a477f59...)
│   │   └── 0.16.5/                               # 버전별 해시 캐시 엔트리 (49개 파일)
│   ├── README.md -> .github-profile/README.md    # 루트 README 심링크 (정상)
│   ├── bin/                                      # PATH 통합 실행 CLI 심링크 55종 (깨짐 0, +x 누락 2)
│   ├── coralstay-software-factory/               # [도메인 1] Sigkill Foundry 설계 + 3개 핵심 컴포넌트 저장소
│   │   ├── .git/ · LICENSE · README.md
│   │   ├── backlog/                              # 최상위 팩토리 백로그 (config.yml, decisions, tasks, work-order.md)
│   │   ├── design/                               # 5문서 SDD 설계서 + diagrams/ + build-diagrams.py
│   │   └── components/                           # 3개 독립 Git 저장소 (agent-orchestrator, claude-code-agile-hooks, coding-agent-git-commit-tool)
│   ├── dev-tools/                                # [도메인 2] 개발 인프라·커널 관측·편집·문서·헤더 도구 (5개 저장소)
│   │   ├── central-docs-collector/               # 중앙 문서·프롬프트 평탄 수집기
│   │   ├── dev-toolchain/                        # macOS 언어 8종 + @oss 48종 2계층 버전 매니저
│   │   ├── ebpf-wire-to-code-tracer/             # eBPF L2~L7 패킷/코드 트레이서 + krayctl (+ references/ 6개 외부 Git 클론)
│   │   ├── omnivim/                              # 크로스 IDE Vim 키바인딩 단일화 및 144개 실습 드릴
│   │   └── source-header/                        # 소스 머리 주석 YAML 헤더 린트/자동화 단일 파일 도구
│   ├── ebpf-wire-to-code-tracer -> dev-tools/ebpf-wire-to-code-tracer  # 하위 호환/단축 경로 심링크 (정상)
│   ├── freeride/                                 # [도메인 3] 원서 해부·수련 연합체 (총 8개 Git 저장소 + 7개 트랙 폴더)
│   │   ├── .git/ · .gitignore · .mailmap · .source-header.json · LICENSE · README.md · layout.yaml
│   │   ├── dev-toolchain -> ../dev-tools/dev-toolchain
│   │   ├── doctree/ · handcrafted-cpp/ · handcrafted-java/ · handcrafted-python/
│   │   ├── databases/ · devOps-LifeCycle/ · coding-style-refactoring-principles/
│   │   └── architecture/ · business/ · handcrafted-ts/ · learning/ · math/ · real-estate/ · research/
│   ├── opensource/                               # [도메인 5] 48종 외부 오픈소스 Git Bundle + 버전 워크트리
│   │   ├── in-use/                               # 실사용 46종 (번들 총 324.3 MiB)
│   │   └── to-study/                             # 학습·레퍼런스 2종 (build-your-own-x, Pro-Spring-7; 번들 총 4.3 MiB)
│   ├── toy-project/                              # [도메인 4] 풀스택·클라우드 IaC 레퍼런스
│   │   └── react-next-spring-postgresql-terraform-aws/
│   ├── troubleshooting/                          # [운영·분석] 근본 원인 추적 사례집 (troubleshooting-1.md + 재현 코드)
│   └── upkeep/                                   # [운영·유지보수] Private 전용 환경·키·저장소 운영 카드/스크립트/런북
│
├── github-gardenning/                            # [2] Read-Only 분석·사유 노트·시각화·지도 보관실 (Read/Write)
│   ├── README.md                                 # 운영 원칙, 주변 디렉터리 관계, 산출물 인덱스 (7,545 B)
│   ├── 2026-10-30-boundary-hooks-and-review-visualization.md  # 경계면 방어·훅 규칙 묶음·리뷰 시각화 노트 (21,669 B, 226줄)
│   ├── 2026-11-06-claude-cli-vs-antigravity-project-mapping.md # 26개 저장소 구현 도구 매핑 및 결함 비교 (13,852 B, 62줄)
│   ├── trace_dashboard.html                      # eBPF-WireToCode-Tracer 7-Layer 인터랙티브 대시보드 (56,171 B, 1,203줄)
│   └── maps/                                     # 전체 워크스페이스 최하단 파일 역할 지도 시리즈
│       └── 00-workspace-and-infra.md             # (본 문서) 워크스페이스 토폴로지 & 공용 인프라 전수 맵
│
└── central-docs/                                 # [3] 통합 중앙 지식·결정·프롬프트 아카이브 (평탄 + L0~L4 prompt-hierarchy/ + references/ + by-repo/ + 로컬 Git 스냅샷)
    ├── INDEX.md                                  # 관점·프로젝트별 클릭 가능 마크다운 통합 인덱스
    ├── PROMPT_HIERARCHY.md                       # L0~L4 프롬프트·컨텍스트 5계층 현황 요약 인덱스
    ├── DECISIONS_INDEX.md                        # 저장소별 ADR·Claude 메모리·플랜·전역규칙·프롬프트·Git 커밋 통합 인덱스
    ├── COVERAGE_AUDIT.md                         # 워크스페이스 누락 감사(미분류 0건) & 단조 증가 불변식 리포트
    ├── MANIFEST.json                             # 전체 수집 파일 메타데이터 + L0~L4 분포 + SHA-256 매니페스트
    ├── references/                               # Chip Huyen 공식 링크 15종(chip-huyen-ai-engineering.md) + 논문 9종(prompt-hierarchy-papers.md) *(사용자 추가 파일 보존)*
    ├── prompt-hierarchy/                         # 최상위 5계층 통합 디렉터리 (README.md + 00-L0..04-L4/{LAYER_SPEC.md,LAYER_INDEX.md})
    ├── by-repo/<저장소>/                         # [32개 버킷] 저장소별 L0~L4 분류 트리 (REPO_SUMMARY.md, 00-L0..04-L4, PROMPTS.md, GIT_LOG.md)
    ├── decision__EXTRACTED__CODEX_MEMORIES_GOALS.md     # Codex SQLite 메모리·목표 아카이브
    ├── prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl     # 전체 고유 프롬프트 4,495건 정규화 JSONL (Claude·Antigravity·Codex·Cursor)
    ├── prompt__EXTRACTED__ALL_PROMPTS_TIMELINE.md       # 전체 고유 프롬프트 4,495건 시계열 통합본
    ├── prompt__EXTRACTED__CLAUDE_PROMPTS_BY_PROJECT.md  # Claude Code 프롬프트 3,120건 프로젝트별 모음
    ├── prompt__EXTRACTED__ANTIGRAVITY_GEMINI_PROMPTS.md # Antigravity/Gemini 프롬프트 1,350건 세션별 모음
    ├── prompt__EXTRACTED__CODEX_CURSOR_PROMPTS.md       # Codex(21건) & Cursor(4건) 프롬프트 모음
    ├── decision__<origin_slug>                   # [1,495개] 백로그 태스크·결정·드래프트·마일스톤·ADR·Codex 메모리/목표
    ├── design__<origin_slug>                     # [826개]   요구사항·아키텍처·설계서·README·형식명세(TLA+)·다이어그램
    ├── agent__<origin_slug>                      # [294개]   Claude 메모리·플랜·Antigravity 브레인·~/.gemini/config/rules·에이전트 설정
    ├── skill__<origin_slug>                      # [166개]   글로벌/프로젝트 훅·스킬·슬래시 커맨드 (Claude·Codex·Cursor 포함)
    ├── ops-sec__<origin_slug>                    # [86개]    .tool-versions·CI 워크플로·보안 정책·훅 파이프라인 로그
    └── prompt__<origin_slug>                     # [53개]    스탠드업 로그·프롬프트 히스토리/명세 + EXTRACTED 5종
```

> **Git 저장소 수 확인**: `~/githubs` 내부(`opensource/` 제외)에는 총 **27개**의 독립 Git 저장소(직접 작성·관리 저장소 21개 + `dev-tools/ebpf-wire-to-code-tracer/references/` 외부 참조 클론 6개)가 존재합니다.

---

### 1-1. `~/githubs` 최상위 디렉터리·심링크·숨김항목 역할·동작·입출력 맵

| 경로 | 유형 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :---: | :--- | :--- | :--- | :--- |
| [`~/githubs/.DS_Store`](file:///Users/coralstay/githubs/.DS_Store) | 파일 | macOS Finder 폴더 뷰 메타데이터 | Finder 탐색 시 아이콘 배치·창 상태 자동 캐싱 | macOS Finder GUI 이벤트 | 바이너리 폴더 뷰 상태 (6,148 B) |
| [`~/githubs/.github-profile/`](file:///Users/coralstay/githubs/.github-profile) | 디렉터리 (Git) | `coralstay` GitHub 프로필 저장소 (`coralstay/coralstay`) | 루트 `README.md` 심링크의 실물 원본 및 라이선스 관리 | 프로필 마크다운 편집, Git 커밋/푸시 | GitHub 프로필 메인 페이지, `~/githubs/README.md` 내용 |
| [`~/githubs/.ruff_cache/`](file:///Users/coralstay/githubs/.ruff_cache) | 디렉터리 | Ruff(`0.16.5`) 증분 린트 캐시 (51개 파일) | `~/githubs` 루트 기준 `ruff` 실행 시 파일별 해시 결과 재사용 | Python 소스 파일 경로·mtime·내용 | `.gitignore`, `CACHEDIR.TAG`, `0.16.5/<hash>` 캐시(49개) |
| [`~/githubs/README.md`](file:///Users/coralstay/githubs/README.md) | 심링크 | 워크스페이스 최상위 안내 진입점 | `.github-profile/README.md`로 투명하게 역참조 | 문서 조회 요청 | `.github-profile/README.md` (8,262 B) |
| [`~/githubs/bin/`](file:///Users/coralstay/githubs/bin) | 디렉터리 | 55종 통합 CLI 단일 `PATH` 진입점 | 자체 제작 16종 + 오픈소스 39종 실행 파일을 심링크로 단일 노출 | 셸 `PATH` 명령어 호출 | 각 하위 프로젝트 스크립트/바이너리 또는 Homebrew/uv/시스템 바이너리 실행 |
| [`~/githubs/coralstay-software-factory/`](file:///Users/coralstay/githubs/coralstay-software-factory) | 디렉터리 (Git×4) | Sigkill Foundry 에이전트 소프트웨어 공장 도메인 | SDD 5문서 설계(`design/`)와 3개 컴포넌트(`agent-orchestrator`, `claude-code-agile-hooks`, `coding-agent-git-commit-tool`) 통합 관리 | 백로그 카드, 설계 DOT/MMD, 에이전트 훅 이벤트 | 독립 SVG 다이어그램, 훅 게이트 판정, 커밋 트레일러, 격리 에이전트 실행 |
| [`~/githubs/dev-tools/`](file:///Users/coralstay/githubs/dev-tools) | 디렉터리 (Git×11) | macOS 개발 인프라·커널 관측·에디터·문서·헤더 도구군 | 5개 자체 도구(`dev-toolchain`, `ebpf-wire-to-code-tracer`, `omnivim`, `central-docs-collector`, `source-header`) 보관·실행 | `.tool-versions`, 커널 패킷/심볼, Vim 드릴, 워크스페이스 문서, 소스 헤더 | 동기화된 툴체인·번들, eBPF 트레이스/대시보드, 채점 결과, `~/central-docs`, 검증된 소스 헤더 |
| [`~/githubs/ebpf-wire-to-code-tracer`](file:///Users/coralstay/githubs/ebpf-wire-to-code-tracer) | 심링크 | `ebpf-wire-to-code-tracer` 루트 단축·하위 호환 링크 | `dev-tools/ebpf-wire-to-code-tracer`로 투명하게 역참조 (`krayctl` 주석·구 스크립트 호환) | `~/githubs/ebpf-wire-to-code-tracer/...` 경로 접근 | `dev-tools/ebpf-wire-to-code-tracer/` 실물 디렉터리 |
| [`~/githubs/freeride/`](file:///Users/coralstay/githubs/freeride) | 디렉터리 (Git×8) | F.R.E.E.-R.I.D.E. 원서 해부·Kata 수련 연합 워크스페이스 | `layout.yaml` 토폴로지 아래 7개 하위 Git 저장소 + 7개 트랙 폴더 + `dev-toolchain` 심링크 묶음 운영 | PDF 도서 대장(`doctree`), C++/Java/Python/SQL/Terraform 실습 코드 | 일별 PDF 스냅샷·분류 트리, 컴파일/테스트 통과 Kata 산출물 |
| [`~/githubs/opensource/`](file:///Users/coralstay/githubs/opensource) | 디렉터리 | 48종 외부 오픈소스 Git Bundle·버전 워크트리 저장소 | `in-use/`(46종)와 `to-study/`(2종)를 포크 없이 `upstream` + `.bundle` + `<tag>/` + `current`로 오프라인 재현 관리 | `dev-toolchain sync`, `.tool-versions`의 `# @oss` 선언 | 오프라인 `.bundle` 아카이브, 버전별 워크트리, `bin/`/`dist/` 심링크 타겟 |
| [`~/githubs/toy-project/`](file:///Users/coralstay/githubs/toy-project) | 디렉터리 (Git×1) | 풀스택·클라우드 IaC 종단간 레퍼런스 공간 | `react-next-spring-postgresql-terraform-aws` 단일 통합 프로젝트 보관 | Next.js·Spring Boot·PostgreSQL·Terraform·k3d 소스 및 설정 | 컨테이너·로컬 k3d·AWS IaC 검증 및 앱 실행 산출물 |
| [`~/githubs/troubleshooting/`](file:///Users/coralstay/githubs/troubleshooting) | 디렉터리 (Git×1) | 장애·버그 근본 원인 끝장 추적 사례집 | 사건별 `troubleshooting-N.md` 분석서와 동일 이름 폴더(`troubleshooting-N/`)의 최소 재현·검증 코드 보관 (현재 #1: Secretive SSH agent short read) | 장애 재현 조건, 프로토콜 패킷·소켓 바이트 스트림 (`secretive_repro.py`, `framing_demo.c`) | 원인 분석 문서, 재현 검증 결과, C 재조립 릴레이 POC |
| [`~/githubs/upkeep/`](file:///Users/coralstay/githubs/upkeep) | 디렉터리 (Git×1) | Private 전용 워크스페이스 운영·보안·신원 유지보수실 | 계정·SSH/서명 키, 저장소 재초기화(`reinit*.sh`), 아카이브 이전(`archive-transfer.sh`), 런북 및 수동 검증 백로그 관리 (`local/`은 Git 무시) | 운영 백로그 카드, `local/patterns.sh`, 사용자 직접 실행 승인(Touch ID 서명) | 저장소 재초기화/이전 실행, 신원·키 설정 적용, 운영 감사 기록 |

---

### 1-2. `~/github-gardenning` 구조 및 말단 파일 전수 역할·동작·입출력 맵

`~/github-gardenning`은 형제 디렉터리 `~/githubs`를 **100% Read-Only**로 분석해 크로스-레포 설계 사유, 결함 비교, 시각화, 전체 구조 지도를 기록하는 전용 공간입니다. `central-docs-collector`를 기본 워크스페이스(`~/githubs`)로 실행하면 이 디렉터리의 `.md` 파일도 `github-gardenning` 프로젝트 접두사로 자동 수집됩니다(비-MD `.html`은 제외).

```text
~/github-gardenning/
├── README.md                                                  # (7,545 B, 79줄)  공간 운영 원칙·주변 관계·산출물 인덱스·컨벤션
├── 2026-10-30-boundary-hooks-and-review-visualization.md      # (21,669 B, 226줄) 경계면 방어·훅 규칙 묶음·리뷰 시각화 설계 노트
├── 2026-11-06-claude-cli-vs-antigravity-project-mapping.md    # (13,852 B, 62줄)  26개 저장소 구현 도구 매핑 및 결함 패턴 분석
├── trace_dashboard.html                                       # (56,171 B, 1,203줄) eBPF-WireToCode-Tracer 7-Layer 인터랙티브 대시보드
└── maps/                                                      # 워크스페이스 전 영역 최하단 파일 역할 지도 모음
    └── 00-workspace-and-infra.md                              # (본 문서) 워크스페이스 토폴로지 & 공용 인프라 전수 맵
```

| 경로 | 유형 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :---: | :--- | :--- | :--- | :--- |
| [`~/github-gardenning/README.md`](file:///Users/coralstay/github-gardenning/README.md) | 마크다운 (7,545 B) | `github-gardenning` 운영 헌장 및 산출물 마스터 인덱스 | Read-Only 원칙, 주변 디렉터리 매트릭스, 파일 네이밍·메타데이터 컨벤션, `central-docs-collector` 분류 규칙 및 세션 체크리스트 정의 | 신규 노트·시각화 추가 시 수동 인덱스 갱신 | 사람·AI 세션 온보딩 가이드, `central-docs` 자동 수집(`design/workspace-doc`) |
| [`~/github-gardenning/2026-10-30-boundary-hooks-and-review-visualization.md`](file:///Users/coralstay/github-gardenning/2026-10-30-boundary-hooks-and-review-visualization.md) | 마크다운 (21,669 B) | 크로스-레포 경계면 방어·훅 번들·리뷰 시각화 아키텍처 사유 노트 | 100% 커버리지·빈 슬롯 제로 규율의 기하학적 잠금장치(Software Vise) 분석, 외부 경계면 4대→11대 확장 및 `doctree` 가짜 그린 패치 명세, Bundle 1~4 훅 설계, 인지부하 절감 시각화 제안 기록 | `coralstay-software-factory`, `freeride/doctree`, `dev-tools/dev-toolchain`, `ebpf-wire-to-code-tracer` 코드·설계 근거 | 향후 구현용 패치 명세·아키텍처 트레이드오프 기록, `central-docs` 자동 수집 |
| [`~/github-gardenning/2026-11-06-claude-cli-vs-antigravity-project-mapping.md`](file:///Users/coralstay/github-gardenning/2026-11-06-claude-cli-vs-antigravity-project-mapping.md) | 마크다운 (13,852 B) | `~/githubs` 26개 저장소 구현 도구 매핑 및 품질·결함 패턴 비교 노트 | 2026-10-31 라이선스/재초기화 커밋 착시를 걷어내고, 구(舊) 디렉터리명(`stoneCpp`, `jls`, `langtoolchain` 등)까지 역추적해 Claude Code CLI vs Antigravity CLI 실제 구현 주체와 결함 성격을 대조 | `~/.claude/history.jsonl`, `~/.claude/projects/`, `~/.gemini/antigravity-cli/brain/`, `~/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl`, 각 저장소 `.git` 로그 | 26개 저장소 구현 도구 매핑표, 두 도구의 구조적 강점/결함 대비 분석, `central-docs` 자동 수집 |
| [`~/github-gardenning/trace_dashboard.html`](file:///Users/coralstay/github-gardenning/trace_dashboard.html) | 정적 HTML (56,171 B) | `eBPF-WireToCode-Tracer` 7-Layer Wire-to-PreCompute-to-ALU 인터랙티브 시각화 산출물 | 단일 HTML 파일 내 Graphviz SVG 토폴로지, 노드 인스펙터, 6-Layer 타임라인, 7-Layer 매트릭스, `--compare` 비교 탭을 브라우저에서 클라이언트 사이드로 렌더 | 내장된 트레이스 JSON/SVG 스냅샷 및 사용자 브라우저 클릭/탭 전환 | 브라우저 인터랙티브 계층 관측 대시보드 (`central-docs-collector` 비-MD 자동 제외) |
| [`~/github-gardenning/maps/`](file:///Users/coralstay/github-gardenning/maps) | 디렉터리 | 워크스페이스 전체 디렉터리·말단 파일 지도 모음 폴더 | 영역별 최하단 `tree` 및 역할·동작·입력·출력 표를 모듈화하여 보관 | `~/githubs`, `~/central-docs` Read-Only 전수 조사 결과 | 영역별 탐색 지도 마크다운 (`00-workspace-and-infra.md` 등) |

---

### 1-3. `~/central-docs` 구조, 평탄화 + 저장소별(`by-repo/`) 규칙 및 정확한 집계

[`~/central-docs`](file:///Users/coralstay/central-docs)는 [`central-docs-collector.py`](file:///Users/coralstay/githubs/dev-tools/central-docs-collector/central-docs-collector.py)가 `~/githubs`, 형제 폴더 `~/github-gardenning`, 그리고 4대 글로벌 AI 경로(`~/.claude`, `~/.gemini`, `~/.codex`, `~/.cursor`)를 스캔해 **루트 평탄(flat) 사본**과 <strong>저장소별 구조화 디렉터리(`by-repo/<저장소>/`)</strong>를 동시에 생성하는 중앙 아카이브입니다.

- **최종 갱신 시각 (`MANIFEST.json` 기준)**: `2026-11-29T19:26:10.652432`
- **총 수집 파일 수 (`MANIFEST.json`)**: **2,920개** (마크다운 `.md` **2,500개** + 비-MD 설정·스크립트·형식명세·로그 **420개**) + 메타 인덱스 3종(`INDEX.md`, `DECISIONS_INDEX.md`, `MANIFEST.json`)
- **저장소별 정리 디렉터리 (`by-repo/`)**: **32개** 버킷 (`_global`, `githubs`, `github-gardenning`, `coralstay-software-factory/*`, `dev-tools/*`, `freeride/*`, `toy-project/*`, `troubleshooting`, `upkeep`) — 구(舊) 프로젝트명(`gdrive-book-markdown-pipeline`, `pdf-to-markdown`, `langtoolchain`, `stoneCpp`, `jls` 등)도 현재 정규 저장소에 자동 귀속
- **핵심 결정·메모리·플랜·마찰·전역규칙 집계 (`DECISIONS_INDEX.md`)**: **469개**
- **전수 추출된 고유 프롬프트 수**: **4,495건** (Claude Code **3,120건** + Antigravity **1,350건** + Codex **21건** + Cursor **4건**)

#### 평탄화 파일명 및 `by-repo/` 생성 규칙 (`build_flat_filename`, `write_by_repo_structure_and_decisions_index`)
1. **기본 포맷**: `{category}__{origin_slug}` (디렉터리 구분자 `/`를 이중 언더바 `__`로 치환, 공백은 `_`로 치환, macOS NFD→NFC 정규화).
   - 워크스페이스 파일 예: `decision__coralstay-software-factory__backlog__config.yml` (`{category}__{project}__{rel_path}`)
   - 글로벌 AI 경로 정규화: `.claude/` → `claude/`, `.gemini/` → `gemini/`, `.codex/` → `codex/`, `.cursor/` → `cursor/` 치환 (예: `agent__gemini__config__rules__coralstay-repo-ownership.md`).
2. **UUID / 동기화 버킷 디렉터리 축약**: 디렉터리명 부분이 36자 표준 UUID 또는 73자 synced 버킷(`-` 8개 + `_` 포함)이면 앞 **8자리**로 축약해 가독성 유지.
3. **macOS APFS 255B 파일명 제한 대응 (`MAX_FLAT_FILENAME_BYTES = 240`)**: UTF-8 기준 240바이트를 초과하면 원본 `"{origin_scope}:{nfc_rel_path}"`의 SHA-1 앞 8자리를 추출해 끝부분을 잘라내고 `~{sha1[:8]}{ext}` 접미사를 자동 부착 (예: `decision__...~cf8f1274.md`).
4. **프롬프트·메모리 통합 추출 아카이브**: `prompt__EXTRACTED__<NAME>.{md|jsonl}` 5종 + `decision__EXTRACTED__CODEX_MEMORIES_GOALS.md` 1종 고정 파일명 생성.
5. **저장소별 트리 (`by-repo/<저장소>/`)**: 각 저장소 폴더 아래 `REPO_SUMMARY.md`, `decisions/`(ADR·메모리·플랜·전역규칙·마찰·초안), `tasks/`(백로그 태스크), `prompts/PROMPTS.md`(해당 저장소 전체 도구 통합 프롬프트), `agent/`, `skill/`, `design/`, `ops-sec/`로 깔끔히 분리 배치.

#### 핵심 메타 파일 및 통합 추출 아카이브 6종 역할·동작·입출력 맵

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`~/central-docs/DECISIONS_INDEX.md`](file:///Users/coralstay/central-docs/DECISIONS_INDEX.md) | 저장소별 결정사항·프롬프트 통합 마스터 인덱스 | 32개 저장소 버킷별 ADR·메모리·플랜·전역규칙·초안/마찰(469개) 및 프롬프트 건수 요약표와 상세 `file://` 링크 생성 | `CollectedItem` 목록 + `PromptRecord` 버킷 귀속 결과 | 저장소별 의사결정·프롬프트 한눈에 조회 인덱스 |
| [`~/central-docs/by-repo/`](file:///Users/coralstay/central-docs/by-repo) | 저장소별 구조화 디렉터리 트리 (32개 버킷) | 저장소별 `REPO_SUMMARY.md`, `decisions/`, `tasks/`, `prompts/PROMPTS.md`, `agent/`, `skill/`, `design/`, `ops-sec/` 생성 | 평탄 수집본 + 저장소별 프롬프트 목록 | 저장소 단위로 바로 탐색 가능한 폴더 구조 |
| [`~/central-docs/INDEX.md`](file:///Users/coralstay/central-docs/INDEX.md) | 중앙 저장소 사람·에이전트용 전체 마스터 인덱스 | `DECISIONS_INDEX.md`/`by-repo/` 바로가기, 관점별 요약표, 프로젝트별 분포표, 6대 카테고리별 원본↔평탄 사본 `file://` 링크 렌더링 | `central-docs-collector.py` 스캔 결과(`Item` 목록) + 프롬프트 통계 | Markdown 통합 목차 및 상호 링크 테이블 |
| [`~/central-docs/MANIFEST.json`](file:///Users/coralstay/central-docs/MANIFEST.json) | 기계 판독용 메타데이터·증분 정리 SSOT | 2,920개 파일의 `category`, `subcategory`, `project`, `origin_scope`, `source_path`, `display_rel_path`, `flat_filename`, `extension`, `size_bytes`, `modified_at`, `sha256` 저장; 재실행 시 옛 사본 청소 및 `-f` 키워드 검색 인덱스 역할 | `central-docs-collector.py` 수집 메타데이터 | 구조화 JSON (`generated_at`, `workspace_root`, `target_dir`, `total_count`, `extracted_prompt_count`, `counts_by_category`, `items[2920]`) |
| [`~/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl`](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl) | 전수 추출 고유 프롬프트 정규화 데이터셋 (JSONL) | 4대 AI 도구(Claude·Antigravity·Codex·Cursor) 세션 로그에서 중복·내부 메시지 제거·시간순 정렬한 프롬프트 4,495건을 NDJSON으로 직렬화 | `~/.claude/**`, `~/.gemini/antigravity*/**`, `~/.codex/{state_5,thread_history_1}.sqlite`+`sessions/**`, `~/.cursor/projects/*/agent-transcripts/**` | 스크립트·`-f` 검색·통계 분석용 NDJSON 4,495 레코드 |
| [`~/central-docs/prompt__EXTRACTED__ALL_PROMPTS_TIMELINE.md`](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_TIMELINE.md) | 전체 AI 프롬프트 시계열 통합 열람본 | 4,495건 전체(Claude 3,120 + Antigravity 1,350 + Codex 21 + Cursor 4)를 시간순 마크다운 섹션과 원본 `file://` 링크로 렌더링 | 정규화된 4,495건 프롬프트 데이터셋 | 시간순 전체 대화 지시 이력 마크다운 |
| [`~/central-docs/prompt__EXTRACTED__CLAUDE_PROMPTS_BY_PROJECT.md`](file:///Users/coralstay/central-docs/prompt__EXTRACTED__CLAUDE_PROMPTS_BY_PROJECT.md) | Claude Code 프로젝트별 프롬프트 아카이브 | Claude Code 프롬프트 **3,120건**을 작업 프로젝트 경로별로 그룹화·요약표와 함께 렌더링 | `~/.claude/history.jsonl`, `~/.claude/projects/**/*.jsonl`, `~/.claude/hooks-logs/sessions/*.jsonl` | 프로젝트별 Claude 프롬프트 열람 마크다운 |
| [`~/central-docs/prompt__EXTRACTED__ANTIGRAVITY_GEMINI_PROMPTS.md`](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ANTIGRAVITY_GEMINI_PROMPTS.md) | Antigravity & Gemini 세션별 프롬프트 아카이브 | Antigravity 및 Gemini 프롬프트 **1,350건**을 프로젝트·세션별로 그룹화·요약표와 함께 렌더링 | `~/.gemini/antigravity*/history.jsonl`, `~/.gemini/antigravity*/brain/**/transcript*.jsonl` | 세션별 Antigravity/Gemini 프롬프트 열람 마크다운 |
| [`~/central-docs/prompt__EXTRACTED__CODEX_CURSOR_PROMPTS.md`](file:///Users/coralstay/central-docs/prompt__EXTRACTED__CODEX_CURSOR_PROMPTS.md) | Codex & Cursor 프롬프트 아카이브 | Codex **21건** + Cursor **4건** = **25건**을 Guardian review·시스템 래퍼 제외 후 시간순 렌더링 | `~/.codex/{state_5,thread_history_1}.sqlite` + `sessions/**/*.jsonl`, `~/.cursor/projects/*/agent-transcripts/**/*.jsonl` | Codex·Cursor 프롬프트 열람 마크다운 |
| [`~/central-docs/decision__EXTRACTED__CODEX_MEMORIES_GOALS.md`](file:///Users/coralstay/central-docs/decision__EXTRACTED__CODEX_MEMORIES_GOALS.md) | Codex 메모리·목표 아카이브 | `~/.codex/memories_1.sqlite`(`stage1_outputs`) 및 `goals_1.sqlite`(`thread_goals`)를 읽기 전용 URI(`mode=ro`)로 추출 | `~/.codex/{memories_1,goals_1}.sqlite` | Codex 메모리·목표 정리 마크다운 |

#### 6대 카테고리별 정확한 파일 수 집계 및 역할·동작·입출력 (`2026-11-29` `MANIFEST.json` 기준)

| 카테고리 접두사 | 파일 수 | 비중 | 주요 세부 분류 (`subcategory`) | 대표 실물 말단 파일 예시 | 역할 · 동작 · 입력(In) → 출력(Out) |
| :--- | ---: | ---: | :--- | :--- | :--- |
| `decision__` | **1,495** | 51.2% | `backlog-task`, `backlog-decision`, `backlog-draft`, `backlog-milestone`, `architecture-decision`, `codex-memories-goals` 등 | `decision__coralstay-software-factory__backlog__config.yml`, `decision__EXTRACTED__CODEX_MEMORIES_GOALS.md` | **역할**: 확정된 아키텍처·정책 결정 및 백로그 태스크·시행착오·Codex 메모리/목표 보관 · **In**: `backlog/**/*.md`, ADR `.md`, `~/.codex/*.sqlite` · **Out**: `decision__<slug>` 사본 + `by-repo/*/decisions/`·`tasks/` |
| `design__` | **826** | 28.3% | `formal-spec`, `design-doc`, `project-readme`, `workspace-doc`, `backlog-doc`, `engineering-tip`, `architecture-doc`, `design-diagram-spec`, `impl-convention` | `design__github-gardenning__WORKSPACE_TREE_MAP.md`, `design__coralstay-software-factory__README.md` | **역할**: SDD 설계서, TLA+ 형식 명세(`.tla`/`.cfg`), 다이어그램 원본(`.dot`/`.gv`/`.mmd`), README·사유 노트·워크스페이스 지도 보관 · **In**: `design/`, `README.md`, `github-gardenning/**/*.md` · **Out**: `design__<slug>` 사본 + `by-repo/*/design/` |
| `agent__` | **294** | 10.1% | `claude-project-memory`, `antigravity-brain-artifact`, `antigravity-brain-meta`, `antigravity-global-rule`, `claude-plan`, `agent-config`, `agent-doc`, `cursor-agent` 등 | `agent__claude__CLAUDE.md`, `agent__gemini__config__rules__coralstay-repo-ownership.md` | **역할**: Claude 메모리/플랜/지침, Antigravity 브레인·전역 규칙(`~/.gemini/config/rules/`), Cursor 에이전트/규칙, 프로젝트 에이전트 설정 통합 보관 · **Out**: `agent__<slug>` 사본 + `by-repo/*/decisions/`·`agent/` |
| `skill__` | **166** | 5.7% | `global-claude-hook`, `project-hook`, `global-claude-skill`, `global-codex-skill`, `global-cursor-skill`, `claude-command`, `agent-skill` | `skill__codex__skills__...`, `skill__cursor__skills-cursor__...` | **역할**: Claude·Codex·Cursor 및 프로젝트별 에이전트 스킬(`SKILL.md`), 슬래시 커맨드, Git/에이전트 훅 스크립트 보관 · **Out**: `skill__<slug>` 사본 + `by-repo/*/skill/` |
| `ops-sec__` | **86** | 2.9% | `ops-config`, `hook-pipeline-log`, `ci-workflow`, `security-policy`, `collector-script` | `ops-sec__coralstay-software-factory__components__agent-orchestrator__.tool-versions` | **역할**: CI/CD 워크플로, `.tool-versions`, OPA/Rego·보안 정책, 훅 실행 파이프라인 로그 중앙 보관 · **Out**: `ops-sec__<slug>` 사본 + `by-repo/*/ops-sec/` |
| `prompt__` | **53** | 1.8% | `daily-standup-log`, `extracted-*` 5종, `antigravity-prompt-*`, `claude-prompt-history`, `codex-session-index` | `prompt__EXTRACTED__ALL_PROMPTS_TIMELINE.md`, `prompt__EXTRACTED__CODEX_CURSOR_PROMPTS.md` | **역할**: 일일 스탠드업, 프롬프트 명세·히스토리 및 4대 AI 도구 전수 추출 통합 아카이브 보관 · **Out**: `prompt__<slug>` + `prompt__EXTRACTED__*` 5종 + `by-repo/*/prompts/PROMPTS.md` |
| **합계** | **2,920** | **100%** | *(+ 메타 파일 `INDEX.md`, `DECISIONS_INDEX.md`, `MANIFEST.json` 3개 + `by-repo/` 32개 버킷)* | — | — |

#### `origin_scope`별 · 확장자별 · 상위 프로젝트별 분포 (`MANIFEST.json` 기준)
- **`origin_scope` (4개 영역, 합계 2,369개)**: `workspace` **2,009개** / `global-claude` **312개** / `global-antigravity` **44개** / `extracted-prompts` **4개**
- **확장자 분포 (16종, 합계 2,369개)**: `.md` **1,971**, `.py` **83**, `.json` **74**, `.cfg` **66**, `.tla` **66**, `.yml` **30**, 확장자 없음(`.tool-versions`·`prepare-commit-msg` 등) **23**, `.yaml` **18**, `.dot` **15**, `.jsonl` **9**, `.gv` **4**, `.toml` **4**, `.example` **2**, `.rego` **2**, `.mmd` **1**, `.hcl` **1**
- **상위 10개 출처/프로젝트 (전체 33개 중)**: `freeride/devOps-LifeCycle`(**699**), `dev-tools/dev-toolchain`(**337**), `global-claude`(**312**), `coralstay-software-factory/coding-agent-git-commit-tool`(**269**), `coralstay-software-factory/claude-code-agile-hooks`(**191**), `toy-project/react-next-spring-postgresql-terraform-aws`(**134**), `coralstay-software-factory/agent-orchestrator`(**89**), `coralstay-software-factory`(**61**), `global-antigravity-cli`(**43**), `dev-tools/source-header`(**41**) — `github-gardenning`은 **3개**(`README.md`, 10-30 노트, 11-06 노트) 수집됨.

---

## 2. `~/githubs/.github-profile` 구조 및 현실 워크스페이스 대조

[`~/githubs/.github-profile`](file:///Users/coralstay/githubs/.github-profile)는 GitHub 프로필 저장소(`git@github.com:coralstay/coralstay.git`)의 로컬 클론이며, 루트 [`~/githubs/README.md`](file:///Users/coralstay/githubs/README.md)가 이 폴더의 `README.md`를 심볼릭 링크로 직접 참조합니다.

```text
~/githubs/.github-profile/
├── .git/        # 원격 origin: git@github.com:coralstay/coralstay.git (HEAD: 86b835d "chore: initial commit", clean)
├── LICENSE      # (34,523 B, Nov 01) GNU Affero General Public License v3.0 (AGPL-3.0) 전문
└── README.md    # (8,262 B, 102줄, Oct 30) 4-Domain 아키텍처·저장소 표·2-Tier .tool-versions/Git Bundle 개요
```

### 2-1. 말단 파일 역할·동작·입출력 맵

| 경로 | 유형 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :---: | :--- | :--- | :--- | :--- |
| [`~/githubs/.github-profile/.git/`](file:///Users/coralstay/githubs/.github-profile/.git) | 디렉터리 | GitHub 프로필 저장소 Git 메타데이터 | `coralstay/coralstay` 원격과 버전 동기화 (`86b835d` 단일 커밋, 워킹 트리 클린) | `git` 명령어 | 커밋 이력·원격 브랜치 상태 |
| [`~/githubs/.github-profile/LICENSE`](file:///Users/coralstay/githubs/.github-profile/LICENSE) | 텍스트 (34,523 B) | 저장소 법적 라이선스 전문 | GNU AGPL-3.0 (2007-11-19) 라이선스 조항 명시 | 라이선스 열람/감사 도구 | 법적 사용·배포·수정 소스 공개 의무 기준 |
| [`~/githubs/.github-profile/README.md`](file:///Users/coralstay/githubs/.github-profile/README.md) | 마크다운 (8,262 B) | GitHub 프로필 메인 겸 `~/githubs/README.md` 원본 | 4대 도메인(`coralstay-software-factory`, `dev-tools`, `freeride`, `toy-project`) + `opensource/` 아키텍처, 주요 CLI 및 2계층 `.tool-versions` 사용법 안내 | 수동 마크다운 편집 | GitHub `github.com/coralstay` 랜딩 페이지, 로컬 `~/githubs/README.md` 심링크 대상 |

### 2-2. `.github-profile/README.md` vs 실제 현재 워크스페이스 차이·누락 메모

`README.md`의 최종 수정일이 <strong>`2026-10-30`</strong>이므로, 그 이후(10월 31일~11월 22일) 추가·개편된 아래 항목들이 반영되지 않은 상태입니다.

| 구분 | `README.md` 기재 내용 (`2026-10-30`) | 실제 현재 `~/githubs` 상태 (`2026-11-22`) | 차이 · 누락 요약 |
| :--- | :--- | :--- | :--- |
| **`bin/` 명령어 수** | `통합 실행 명령어 (53종)` | **55종** | `source-header`(10/31), `krayctl`(11/17) 추가분 +2종 미반영; 또한 `dev-tools` 표의 `omnivim` 행에 `omnivim-ai` 미기재 |
| **최상위 디렉터리** | 4개 도메인 + `bin/` + `opensource/` (6개만 표시) | 총 **13개** 최상위 항목 | **`troubleshooting/`**, **`upkeep/`**, **`.github-profile/`**, **`ebpf-wire-to-code-tracer` 심링크**, `.ruff_cache/` 미기재 |
| **`dev-tools/` 저장소** | 4개 (`dev-toolchain`, `ebpf-wire-to-code-tracer`, `omnivim`, `central-docs-collector`) | **5개** (+ `source-header`) | **`dev-tools/source-header`** 저장소와 `source-header` CLI 전체 누락; `ebpf-wire-to-code-tracer` CLI가 `—`로 적혀 있으나 실제로는 **`krayctl`** 존재 |
| **`freeride/` 구성** | 7개 저장소 기재 (`freeride`, `doctree`, `handcrafted-cpp`, `handcrafted-java`, `databases`, `devOps-LifeCycle`, `coding-style-refactoring-principles`) | 독립 Git 저장소 **8개** + 비-Git 트랙 **7개** + `dev-toolchain` 심링크 | **`freeride/handcrafted-python`** 독립 Git 저장소 누락; `architecture/`, `business/`, `handcrafted-ts/`, `learning/`, `math/`, `real-estate/`, `research/` 트랙 디렉터리 및 `dev-toolchain -> ../dev-tools/dev-toolchain` 미명시 |
| **커밋 이력** | 프로필 저장소 `86b835d` | 10/31 일괄 라이선스/재초기화 이후 11월 변경 누적 | 11월 추가 산출물(`troubleshooting`, `upkeep`, `krayctl`, `maps/`)을 프로필에 반영할 필요 있음 |

---

## 3. `~/githubs/bin/` 통합 CLI 55종 전수 구조 및 역할·입출력 맵

[`~/githubs/bin/`](file:///Users/coralstay/githubs/bin)은 워크스페이스 전역 `PATH`에 등록되는 단일 명령어 진입점입니다.

### 3-1. 요약 통계 (전수 실측)
- **총 항목 수**: **55종** (`Non-symlink`: **0건** — 55개 전부 심볼릭 링크; 단, 타겟 파일 쪽에 자체 래퍼 스크립트 존재)
- **깨진 심링크**: **0건** (55개 모두 실존 대상에 정상 해소)
- **실행 권한(`+x`) 누락 주의**: **2건** — [`build-diagrams`](file:///Users/coralstay/githubs/bin/build-diagrams) (`mode=0644`), [`work-order`](file:///Users/coralstay/githubs/bin/work-order) (`mode=0644`) → 직접 명령어명 실행 시 `Permission denied` 발생 가능(`python3`로 실행 필요)
- **대분류**:
  - **자체 제작 CLI**: **16종** (`coralstay-software-factory` 5종, `dev-tools` 10종, `freeride` 1종)
  - **오픈소스/언어 도구 CLI**: **39종** (`opensource/in-use/` 38개 패키지에서 제공 — `fzf` 패키지가 `fzf` + `fzf-tmux` 2종 제공)
- **오픈소스 39종의 최종 실행 바이너리 출처**:
  - Homebrew Cellar (`/opt/homebrew/Cellar/...`): **30종**
  - Homebrew Caskroom (`/opt/homebrew/Caskroom/...`): **1종** (`tflint`)
  - macOS 시스템 (`/usr/bin/...`): **1종** (`jq`)
  - `uv tool` (`~/.local/share/uv/tools/...`): **1종** (`vulture`)
  - `opensource/in-use/` 로컬 워크트리 직접 포함: **6종** (`backlog`, `bats`, `fzf`, `fzf-tmux`, `shellspec`, `yq`)

### 3-2. `~/githubs/bin/` 55종 말단 `tree` (심링크 타겟 전수)

```text
~/githubs/bin/ (55 entries, all symlinks)
├── actionlint              -> ../opensource/in-use/actionlint/current/bin/actionlint
├── agent-orchestrator      -> ../coralstay-software-factory/components/agent-orchestrator/build/install/agent-orchestrator/bin/agent-orchestrator
├── agile-hooks-install     -> ../coralstay-software-factory/components/claude-code-agile-hooks/install.sh
├── asdf                    -> ../opensource/in-use/asdf/current/bin/asdf
├── backlog                 -> ../opensource/in-use/Backlog.md/current/dist/backlog
├── bat                     -> ../opensource/in-use/bat/current/bin/bat
├── bats                    -> ../opensource/in-use/bats-core/current/bin/bats
├── btop                    -> ../opensource/in-use/btop/current/bin/btop
├── build-diagrams          -> ../coralstay-software-factory/design/build-diagrams.py          [mode 0644, +x 없음]
├── central-docs            -> ../dev-tools/central-docs-collector/central-docs-collector.py
├── check                   -> ../dev-tools/omnivim/bin/check
├── checkov                 -> ../opensource/in-use/checkov/current/bin/checkov
├── conftest                -> ../opensource/in-use/conftest/current/bin/conftest
├── dev-toolchain           -> ../dev-tools/dev-toolchain/install.sh
├── dev-toolchain-uninstall -> ../dev-tools/dev-toolchain/uninstall.sh
├── docker-compose          -> ../opensource/in-use/docker-compose/current/bin/docker-compose
├── doctree                 -> ../freeride/doctree/.venv/bin/doctree
├── fzf                     -> ../opensource/in-use/fzf/current/bin/fzf
├── fzf-tmux                -> ../opensource/in-use/fzf/current/bin/fzf-tmux
├── gh                      -> ../opensource/in-use/gh/current/bin/gh
├── git-commit-tool         -> ../coralstay-software-factory/components/coding-agent-git-commit-tool/install.sh
├── gitleaks                -> ../opensource/in-use/gitleaks/current/bin/gitleaks
├── hyperfine               -> ../opensource/in-use/hyperfine/current/bin/hyperfine
├── infracost               -> ../opensource/in-use/infracost/current/bin/infracost
├── jq                      -> ../opensource/in-use/jq/current/bin/jq
├── k3d                     -> ../opensource/in-use/k3d/current/bin/k3d
├── k6                      -> ../opensource/in-use/k6/current/bin/k6
├── krayctl                 -> ../dev-tools/ebpf-wire-to-code-tracer/krayctl
├── kubeconform             -> ../opensource/in-use/kubeconform/current/bin/kubeconform
├── nvim                    -> ../opensource/in-use/neovim/current/bin/nvim
├── omnivim                 -> ../dev-tools/omnivim/bin/omnivim
├── omnivim-ai              -> ../dev-tools/omnivim/bin/omnivim-ai
├── podman                  -> ../opensource/in-use/podman/current/bin/podman
├── practice                -> ../dev-tools/omnivim/bin/practice
├── reset                   -> ../dev-tools/omnivim/bin/reset
├── rg                      -> ../opensource/in-use/ripgrep/current/bin/rg
├── ruff                    -> ../opensource/in-use/ruff/current/bin/ruff
├── shellcheck              -> ../opensource/in-use/shellcheck/current/bin/shellcheck
├── shellspec               -> ../opensource/in-use/shellspec/current/bin/shellspec
├── shfmt                   -> ../opensource/in-use/shfmt/current/bin/shfmt
├── source-header           -> ../dev-tools/source-header/source-header.py
├── sqlfluff                -> ../opensource/in-use/sqlfluff/current/bin/sqlfluff
├── terraform               -> ../opensource/in-use/terraform/current/bin/terraform
├── terraform-docs          -> ../opensource/in-use/terraform-docs/current/bin/terraform-docs
├── tflint                  -> ../opensource/in-use/tflint/current/bin/tflint
├── tig                     -> ../opensource/in-use/tig/current/bin/tig
├── tldr                    -> ../opensource/in-use/tlrc/current/bin/tldr
├── tmux                    -> ../opensource/in-use/tmux/current/bin/tmux
├── tmuxinator              -> ../opensource/in-use/tmuxinator/current/bin/tmuxinator
├── tokei                   -> ../opensource/in-use/tokei/current/bin/tokei
├── trivy                   -> ../opensource/in-use/trivy/current/bin/trivy
├── vim                     -> ../opensource/in-use/vim/current/bin/vim
├── vulture                 -> ../opensource/in-use/vulture/current/bin/vulture
├── work-order              -> ../coralstay-software-factory/components/claude-code-agile-hooks/scripts/work_order.py  [mode 0644, +x 없음]
└── yq                      -> ../opensource/in-use/yq/current/bin/yq
```

### 3-3. `~/githubs/bin/` 55종 전수 상세 표 (타입 · 타겟 · 상태 · 역할 · 동작 · 입력 · 출력)

> **타겟 래퍼 스크립트 확인 메모**: `bin/` 자체는 55개 모두 심링크이지만, 그중 **`omnivim`**, <strong>`omnivim-ai`</strong>는 동일한 14줄짜리 Bash 래퍼(`dev-tools/omnivim/bin/{omnivim,omnivim-ai}`)로 `exec python3 "$PROJECT_ROOT/scripts/omnivim_ai.py" "$@"`를 호출하며, **`practice`**, **`check`**, <strong>`reset`</strong>도 각각 14줄짜리 Bash 래퍼(`dev-tools/omnivim/bin/*`)로 심링크를 역참조한 뒤 `scripts/{practice,check,reset}.sh`를 `exec bash`합니다. <strong>`agent-orchestrator`</strong>는 Gradle이 생성한 250줄 POSIX sh 런처(`#!/bin/sh`), <strong>`doctree`</strong>는 `.venv` 콘솔 진입점 Python 래퍼(8줄)입니다.

| # | 명령어 (`~/githubs/bin/`) | 분류 | 링크/실체 타입 & 상태 | 심링크 타겟 → 최종 해소 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :-: | :--- | :---: | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | [`actionlint`](file:///Users/coralstay/githubs/bin/actionlint) | 오픈소스 | 심링크 → Mach-O (`OK`, `+x`) | `../opensource/in-use/actionlint/current/bin/actionlint` → `/opt/homebrew/Cellar/actionlint/1.7.12/bin/actionlint` | GitHub Actions 워크플로 정적 린터 | YAML 구문·표현식·액션 입출력·내장 shellcheck 교차 검사 | `.github/workflows/*.yml` | 오류/경고 라인 리포트, 종료 코드 |
| 2 | [`agent-orchestrator`](file:///Users/coralstay/githubs/bin/agent-orchestrator) | 자체 제작 | 심링크 → Gradle POSIX sh 런처 (`OK`, `+x`) | `../coralstay-software-factory/components/agent-orchestrator/build/install/agent-orchestrator/bin/agent-orchestrator` | Sigkill Foundry JVM 에이전트 오케스트레이터 CLI | Java 25 런타임으로 `orchestrator run <taskId>` 실행, git worktree 격리·역할별 에이전트 프로세스 스폰 및 회수 | `run <taskId>`, 백로그 카드(`Token-Budget`), 정책 클래스 | 격리된 worktree 작업·커밋, 오케스트레이션 실행 로그 |
| 3 | [`agile-hooks-install`](file:///Users/coralstay/githubs/bin/agile-hooks-install) | 자체 제작 | 심링크 → Bash 스크립트 (`OK`, `+x`) | `../coralstay-software-factory/components/claude-code-agile-hooks/install.sh` | `claude-code-agile-hooks` 글로벌 설치기 | `hooks/*.py`·`workflow_guide.md`·`work_order.py`를 `~/.claude/hooks/claude-code-agile-hooks/`로 복사 후 `settings.hooks.json`을 `~/.claude/settings.json`에 비파괴 병합 (`CLAUDE.md` 미수정) | `[-h\|--help]`, 저장소 `hooks/`·`settings.hooks.json` | 복사된 글로벌 훅 파일, 병합된 `~/.claude/settings.json` |
| 4 | [`asdf`](file:///Users/coralstay/githubs/bin/asdf) | 오픈소스 | 심링크 → Mach-O (`OK`, `+x`) | `../opensource/in-use/asdf/current/bin/asdf` → `/opt/homebrew/Cellar/asdf/0.20.0/bin/asdf` | 다중 언어 런타임 버전 매니저 | `.tool-versions` 계층을 해석해 8종 언어 런타임(`nodejs`, `pnpm`, `java`, `gradle`, `python`, `uv`, `rust`, `golang`) 플러그인 설치·심(shim) 전환 | 서브커맨드(`install`, `current`, `plugin`, …), `.tool-versions` | 설치된 런타임 바이너리 및 shims, 버전 상태 출력 |
| 5 | [`backlog`](file:///Users/coralstay/githubs/bin/backlog) | 오픈소스 | 심링크 → Mach-O (`OK`, `+x`) | `../opensource/in-use/Backlog.md/current/dist/backlog` → `../opensource/in-use/Backlog.md/upstream/node_modules/backlog.md-darwin-arm64/backlog` | Markdown 기반 Git 네이티브 백로그 CLI | 마일스톤·태스크·드래프트·의사결정 카드 CRUD, 의존성 편집(`--dep`), 보드/TUI 조회 | `backlog task/board/doc/...`, `backlog/` 마크다운 파일 | 갱신된 `backlog/**/*.md` 카드, CLI 보드 출력 |
| 6 | [`bat`](file:///Users/coralstay/githubs/bin/bat) | 오픈소스 | 심링크 → Mach-O (`OK`, `+x`) | `../opensource/in-use/bat/current/bin/bat` → `/opt/homebrew/Cellar/bat/0.26.1/bin/bat` | 구문 강조·Git diff 통합 파일 뷰어 (`cat` 대체) | 파일 확장자 기반 문법 하이라이팅, 줄번호·Git 수정 마커와 함께 페이저 출력 | 텍스트/소스 파일 경로 또는 stdin | ANSI 구문 강조 텍스트 스트림 |
| 7 | [`bats`](file:///Users/coralstay/githubs/bin/bats) | 오픈소스 | 심링크 → Bash 스크립트 (`OK`, `+x`) | `../opensource/in-use/bats-core/current/bin/bats` → `../opensource/in-use/bats-core/v1.14.0/bin/bats` | Bash 자동화 테스트 러너 (TAP) | `.bats` 테스트 스위트를 격리 실행하고 TAP 규격으로 통과/실패 집계 | `*.bats` 테스트 파일, 실행 옵션 | TAP 테스트 결과 리포트 및 종료 코드 |
| 8 | [`btop`](file:///Users/coralstay/githubs/bin/btop) | 오픈소스 | 심링크 → Mach-O (`OK`, `+x`) | `../opensource/in-use/btop/current/bin/btop` → `/opt/homebrew/Cellar/btop/1.4.7/bin/btop` | 터미널 시스템 리소스 모니터 TUI | CPU·메모리·디스크·네트워크·프로세스 실시간 메트릭 그래프 표시 | macOS 커널/프로세스 통계, 키보드 TUI 조작 | 인터랙티브 실시간 터미널 대시보드 |
| 9 | [`build-diagrams`](file:///Users/coralstay/githubs/bin/build-diagrams) | 자체 제작 | 심링크 → Python 스크립트 (**`OK`, `mode 0644` `+x` 누락**) | `../coralstay-software-factory/design/build-diagrams.py` | SDD 다이어그램 라이트/다크 대응 SVG 빌더 | `design/diagrams/*.dot`·`.mmd` 원본을 `dot`/`npx mmdc`로 렌더하고 센티넬 hex(`#f00001`…)를 CSS 변수(`var(--diagram-*)`)·`@media (prefers-color-scheme: dark)`로 치환 | `design/diagrams/*.dot`, `*.mmd`, `mermaid-theme.json` | 독립 SVG 파일 (`design/diagrams/<이름>.svg`) |
| 10 | [`central-docs`](file:///Users/coralstay/githubs/bin/central-docs) | 자체 제작 | 심링크 → Python 스크립트 (`OK`, `+x`) | `../dev-tools/central-docs-collector/central-docs-collector.py` | 중앙 문서·AI 프롬프트 평탄 수집 및 검색 CLI | 사전 단위 테스트 실행 후 `~/githubs`·`~/github-gardenning`·`~/.claude`·`~/.gemini/antigravity*`를 스캔·분류·240B 안전 평탄화하고 프롬프트 4종 추출 및 `-f` 통합 검색 제공 | CLI 플래그(기본 수집, `-f/--find`, `--test`, `-w`), 워크스페이스 및 글로벌 AI 파일 | `~/central-docs/` 평탄 사본 2,369개, `INDEX.md`, `MANIFEST.json`, `prompt__EXTRACTED__*` 4종 또는 검색 결과 |
| 11 | [`check`](file:///Users/coralstay/githubs/bin/check) | 자체 제작 | 심링크 → Bash 래퍼 (`OK`, `+x`) | `../dev-tools/omnivim/bin/check` → `exec bash scripts/check.sh` | OmniVim 실습 해답 자동 채점기 | 지정된 팁의 편집본(`practice.*`)과 정답(`expected_*`)을 `diff`로 비교해 PASS/FAIL 판정 | `<tip_number \| tip_name \| tip_dir>`, `practice/` 파일 | PASS/FAIL 컬러 판정, diff 출력, 종료 코드 |
| 12 | [`checkov`](file:///Users/coralstay/githubs/bin/checkov) | 오픈소스 | 심링크 → Python 스크립트 (`OK`, `+x`) | `../opensource/in-use/checkov/current/bin/checkov` → `/opt/homebrew/Cellar/checkov/3.3.10/libexec/bin/checkov` | IaC 정적 보안·컴플라이언스 스캐너 | Terraform·Kubernetes·Dockerfile·GitHub Actions 설정의 보안 오설정 정책 검사 | `-d <dir>` / `-f <file>`, IaC 코드 | 정책 통과/위반 리포트(CLI/JSON/SARIF), 종료 코드 |
| 13 | [`conftest`](file:///Users/coralstay/githubs/bin/conftest) | 오픈소스 | 심링크 → Mach-O (`OK`, `+x`) | `../opensource/in-use/conftest/current/bin/conftest` → `/opt/homebrew/Cellar/conftest/0.69.0/bin/conftest` | OPA Rego 기반 구조화 설정 정책 테스트기 | Terraform plan·Kubernetes YAML·JSON 등에 대해 Rego 정책 규칙(`deny`/`warn`) 평가 | 설정 파일(YAML/JSON/HCL 등), `policy/*.rego` | 정책 위반/경고 목록 및 종료 코드 |
| 14 | [`dev-toolchain`](file:///Users/coralstay/githubs/bin/dev-toolchain) | 자체 제작 | 심링크 → POSIX sh 진입점 (`OK`, `+x`) | `../dev-tools/dev-toolchain/install.sh` → `scripts/install/main.sh` 위임 | macOS 언어 8종 + `@oss` 48종 통합 버전 매니저 | 로컬 클론 또는 고정 커밋 SHA 체크아웃 후 `status`·`current`·`project`·`sync` 및 대화형 설치 실행, `.bundle`·`<tag>/`·`.opensource/` 심링크 동기화 | 서브커맨드(`status`, `current`, `project <name>`, `sync`, 설치 플래그), `.tool-versions` | 언어/오픈소스 현황표, 동기화된 `opensource/*` 번들·워크트리·프로젝트 `.opensource/` 심링크 |
| 15 | [`dev-toolchain-uninstall`](file:///Users/coralstay/githubs/bin/dev-toolchain-uninstall) | 자체 제작 | 심링크 → POSIX sh 진입점 (`OK`, `+x`) | `../dev-tools/dev-toolchain/uninstall.sh` → `scripts/uninstall/main.sh` 위임 | `dev-toolchain` 설치 항목 원복·제거기 | `dev-toolchain`이 설치한 설정·도구를 `.bak` 백업을 남기며 안전하게 롤백·제거 | 제거 대상 플래그, 로컬 환경 설정 파일 | 정리된 환경 및 `.bak` 백업 파일 |
| 16 | [`docker-compose`](file:///Users/coralstay/githubs/bin/docker-compose) | 오픈소스 | 심링크 → Mach-O (`OK`, `+x`, **버전 드리프트**) | `../opensource/in-use/docker-compose/current/bin/docker-compose` → `/opt/homebrew/Cellar/docker-compose/5.5.0/bin/docker-compose` *(tag `v5.6.1` vs Cellar `5.5.0`)* | 멀티 컨테이너 애플리케이션 오케스트레이터 | `compose.yaml` 정의에 따라 컨테이너·네트워크·볼륨 스택 생성/기동/종료 | `compose.yml`/`docker-compose.yml`, 서브커맨드(`up`, `down`, `ps` 등) | 컨테이너 스택 상태 변경 및 로그 스트림 |
| 17 | [`doctree`](file:///Users/coralstay/githubs/bin/doctree) | 자체 제작 | 심링크 → Python `.venv` 진입점 (`OK`, `+x`) | `../freeride/doctree/.venv/bin/doctree` → `doctree.doctree_cli.command_dispatcher:main` | 기술 도서 PDF 스냅샷·분류·레이아웃·보안 감사 CLI | Google Drive 메타데이터(`file_id`·SHA-256) 무다운로드 스냅샷 수집, 16대/55세부분야 분류 검증, 다일차 Diff, 중복·파일명 린팅, Kata/스니펫 동기화, 이중 PDF 위협 감사 | CLI 서브커맨드, Drive API 메타, `category_tree.yaml`, 로컬 PDF | `snapshots/YYYY-MM-DD.json`, 분류/Diff/린트/감사 리포트, Kata/블로그 산출물 |
| 18 | [`fzf`](file:///Users/coralstay/githubs/bin/fzf) | 오픈소스 | 심링크 → Mach-O (`OK`, `+x`) | `../opensource/in-use/fzf/current/bin/fzf` → `../opensource/in-use/fzf/v0.74.5/bin/fzf` | 범용 커맨드라인 퍼지 파인더 | stdin 목록을 실시간 퍼지 매칭·미리보기 UI로 필터링 (`omnivim` `practice -i` 등에서도 사용) | 개행 구분 stdin 스트림, 키보드 검색어 | 사용자가 선택한 행(들) stdout |
| 19 | [`fzf-tmux`](file:///Users/coralstay/githubs/bin/fzf-tmux) | 오픈소스 | 심링크 → Bash 스크립트 (`OK`, `+x`) | `../opensource/in-use/fzf/current/bin/fzf-tmux` → `../opensource/in-use/fzf/v0.74.5/bin/fzf-tmux` | `tmux` 팝업/분할 패널용 `fzf` 래퍼 | 현재 `tmux` 세션 안에 팝업(`-p`) 또는 split pane을 열어 `fzf`를 실행하고 선택 결과를 반환 | `tmux` 레이아웃 옵션 + stdin 목록 | 선택된 항목 stdout |
| 20 | [`gh`](file:///Users/coralstay/githubs/bin/gh) | 오픈소스 | 심링크 → Mach-O (`OK`, `+x`) | `../opensource/in-use/gh/current/bin/gh` → `/opt/homebrew/Cellar/gh/2.102.0/bin/gh` | GitHub 공식 CLI | 저장소·PR·이슈·Actions·API 작업을 터미널에서 인증 세션으로 실행 | 서브커맨드(`repo`, `pr`, `issue`, `api`, …), 인증 토큰 | GitHub 원격 상태 변경, JSON/표 출력 |
| 21 | [`git-commit-tool`](file:///Users/coralstay/githubs/bin/git-commit-tool) | 자체 제작 | 심링크 → POSIX sh 스크립트 (`OK`, `+x`) | `../coralstay-software-factory/components/coding-agent-git-commit-tool/install.sh` | 코딩 에이전트 Git 커밋 규격·트레일러 훅 설치/디스패처 | 대상 저장소에 `.githooks/` 디스패처·플러그인(`commit-format`, `source-header`) 설치, `core.hooksPath=.githooks`·`commit.template` 설정, `migrate` 및 `hook <이름>` 런타임 디스패치 수행 | `[install\|migrate\|hook]`, `--plugins`, `[target-repo-dir]`, Git 훅 인자 | `.githooks/`, 갱신된 `.git/config`, 커밋 메시지 검증/트레일러 주입 결과 |
| 22 | [`gitleaks`](file:///Users/coralstay/githubs/bin/gitleaks) | 오픈소스 | 심링크 → Mach-O (`OK`, `+x`) | `../opensource/in-use/gitleaks/current/bin/gitleaks` → `/opt/homebrew/Cellar/gitleaks/8.30.1/bin/gitleaks` | Git/디렉터리 시크릿·자격증명 누출 탐지기 | 정규식·엔트로피 규칙으로 커밋 이력·스테이지 변경분·파일의 API 키·토큰·개인키 탐지 | `detect`/`protect`, Git 저장소·디렉터리, `.gitleaks.toml` | 누출 위치·규칙 리포트, 종료 코드 |
| 23 | [`hyperfine`](file:///Users/coralstay/githubs/bin/hyperfine) | 오픈소스 | 심링크 → Mach-O (`OK`, `+x`) | `../opensource/in-use/hyperfine/current/bin/hyperfine` → `/opt/homebrew/Cellar/hyperfine/1.20.0/bin/hyperfine` | 커맨드라인 통계 벤치마킹 도구 | 지정 명령어를 워밍업 포함 다회 반복 실행해 평균·표준편차·상대 속도비 계산 | 벤치마크 대상 셸 명령어 문자열(들), `--warmup`/`--export-json` | 통계 비교표 stdout, JSON/Markdown/CSV 내보내기 |
| 24 | [`infracost`](file:///Users/coralstay/githubs/bin/infracost) | 오픈소스 | 심링크 → Mach-O (`OK`, `+x`, **버전 드리프트**) | `../opensource/in-use/infracost/current/bin/infracost` → `/opt/homebrew/Cellar/infracost/2.16.2/bin/infracost` *(tag `v0.10.47` vs Cellar `2.16.2`)* | Terraform 클라우드 비용 추정 CLI | Terraform 코드/플랜을 파싱해 AWS 등 월간 예상 비용과 변경 전후 비용 차분 산출 | `breakdown`/`diff`, Terraform 디렉터리 또는 plan JSON | 리소스별 월간 비용표·차분 리포트(표/JSON/HTML) |
| 25 | [`jq`](file:///Users/coralstay/githubs/bin/jq) | 오픈소스 | 심링크 → Mach-O (`OK`, `+x`) | `../opensource/in-use/jq/current/bin/jq` → `/usr/bin/jq` *(macOS 시스템 바이너리)* | 경량 JSON 스트림 쿼리·변환 프로세서 | 필터 표현식으로 JSON 파싱·조회·필터링·재조립 수행 | jq 필터식, JSON 파일 또는 stdin | 변환·포맷된 JSON/원시 텍스트 stdout |
| 26 | [`k3d`](file:///Users/coralstay/githubs/bin/k3d) | 오픈소스 | 심링크 → Mach-O (`OK`, `+x`) | `../opensource/in-use/k3d/current/bin/k3d` → `/opt/homebrew/Cellar/k3d/5.9.0/bin/k3d` | 컨테이너 기반 경량 로컬 Kubernetes(`k3s`) 클러스터 매니저 | Docker/Podman 위에서 k3s 멀티노드 클러스터 생성·포트 매핑·kubeconfig 병합·삭제 | `cluster create/delete/list`, 설정 YAML | 로컬 k3s 클러스터 컨테이너, 갱신된 kubeconfig |
| 27 | [`k6`](file:///Users/coralstay/githubs/bin/k6) | 오픈소스 | 심링크 → Mach-O (`OK`, `+x`) | `../opensource/in-use/k6/current/bin/k6` → `/opt/homebrew/Cellar/k6/2.2.0/bin/k6` | JavaScript 기반 HTTP/API 부하·성능 테스트 엔진 | 가상 사용자(VU) 시나리오를 병렬 실행해 지연시간(p95/p99)·처리량·임계치(Threshold) 검증 | `k6 run <script.js>`, VU/duration 옵션 | 부하 메트릭 요약, 임계치 통과 여부 종료 코드 |
| 28 | [`krayctl`](file:///Users/coralstay/githubs/bin/krayctl) | 자체 제작 | 심링크 → Python 스크립트 (`OK`, `+x`) | `../dev-tools/ebpf-wire-to-code-tracer/krayctl` (`kray/*` 패키지 로드) | `eBPF-WireToCode-Tracer` 운영자 제어 CLI | `shell=False` 직접 `execve`로 15종 서브커맨드(`status`, `verify`, `test`, `sync`, `build`, `selftest`, `trace`, `proto`/`frame`, `chaos`, `dashboard`, `inspect`, `claims`, `run-all`, `install`, `uninstall`) 실행 및 원격 타겟 VM 제어 | 서브커맨드 + 옵션 (`krayctl verify/trace/dashboard/...`) | eBPF 빌드/검증/카오스 결과, 트레이스 JSON, 인터랙티브 HTML 대시보드, BSD `<sysexits.h>` 종료 코드 |
| 29 | [`kubeconform`](file:///Users/coralstay/githubs/bin/kubeconform) | 오픈소스 | 심링크 → Mach-O (`OK`, `+x`) | `../opensource/in-use/kubeconform/current/bin/kubeconform` → `/opt/homebrew/Cellar/kubeconform/0.8.0/bin/kubeconform` | 고속 Kubernetes 매니페스트 JSON Schema 검증기 | YAML/JSON K8s 리소스를 공식/CRD 스키마와 대조해 필드·타입 오류 검증 | K8s 매니페스트 파일/디렉터리/stdin, `-kubernetes-version` | 스키마 유효성 검증 리포트(text/json/tap) 및 종료 코드 |
| 30 | [`nvim`](file:///Users/coralstay/githubs/bin/nvim) | 오픈소스 | 심링크 → Mach-O (`OK`, `+x`) | `../opensource/in-use/neovim/current/bin/nvim` → `/opt/homebrew/Cellar/neovim/0.12.5_1/bin/nvim` | 확장형 모달 텍스트 에디터 (Neovim) | Lua 설정·LSP·Treesitter·헤드리스 RPC 기반으로 파일 편집 및 `omnivim` 실습 실행 | 편집 대상 파일, Lua 설정(`init.lua`), 키스트로크/RPC | 수정된 파일, 헤드리스 실행 결과 |
| 31 | [`omnivim`](file:///Users/coralstay/githubs/bin/omnivim) | 자체 제작 | 심링크 → Bash 래퍼 (`OK`, `+x`) | `../dev-tools/omnivim/bin/omnivim` → `exec python3 scripts/omnivim_ai.py` | OmniVim 메인 CLI (`omnivim-ai`와 동일 엔진) | `tips`/`tip`/`exec`/`solve`/`check`/`reset`/`gui`/`keymaps` 서브커맨드로 144개 팁 조회, 헤드리스 Vim 키스트로크 실행, 자동 채점, macOS GUI 자동화, 통합 키맵 조회 | 서브커맨드, `--json`, `--file`/`--keys`/`--app` | 텍스트 또는 `--json` 기계 판독 결과, 편집된 파일 |
| 32 | [`omnivim-ai`](file:///Users/coralstay/githubs/bin/omnivim-ai) | 자체 제작 | 심링크 → Bash 래퍼 (`OK`, `+x`) | `../dev-tools/omnivim/bin/omnivim-ai` → `exec python3 scripts/omnivim_ai.py` | OmniVim AI 에이전트/MCP 전용 별칭 CLI | `omnivim`과 동일한 14줄 래퍼 구조로 `scripts/omnivim_ai.py`를 호출해 AI 에이전트용 헤드리스 Vim RPC·채점·Computer Use 액션 수행 | `omnivim`과 동일 (`tips`, `exec`, `solve`, `check`, `gui`, `--json`) | 구조화 JSON/텍스트 출력 및 파일·GUI 액션 결과 |
| 33 | [`podman`](file:///Users/coralstay/githubs/bin/podman) | 오픈소스 | 심링크 → Mach-O (`OK`, `+x`) | `../opensource/in-use/podman/current/bin/podman` → `/opt/homebrew/Cellar/podman/6.1.4/bin/podman-remote` | 데몬리스 OCI 컨테이너·파드 관리 CLI (macOS 원격 클라이언트) | Podman Linux VM 머신과 통신해 이미지 빌드·컨테이너/파드 실행 (`Pro-Spring-7` 테스트 컨테이너 등) | `machine`, `run`, `build`, `ps`, `compose` 등 + Containerfile | OCI 이미지, 실행 중 컨테이너/머신 상태 |
| 34 | [`practice`](file:///Users/coralstay/githubs/bin/practice) | 자체 제작 | 심링크 → Bash 래퍼 (`OK`, `+x`) | `../dev-tools/omnivim/bin/practice` → `exec bash scripts/practice.sh` | OmniVim 대화형 드릴 실행기 | 팁 번호 직접 선택 또는 `-i`(`fzf`) 검색 후 `--vim`/`--nvim`/`--code`/`--idea`/`--clion`/`--pycharm` 지정 에디터로 실습 파일 오픈 | `[tip_number \| -i \| --list]`, 에디터 플래그 | 선택된 에디터에서 열린 `practice/` 실습 파일 및 안내 메시지 |
| 35 | [`reset`](file:///Users/coralstay/githubs/bin/reset) | 자체 제작 | 심링크 → Bash 래퍼 (`OK`, `+x`) | `../dev-tools/omnivim/bin/reset` → `exec bash scripts/reset.sh` | OmniVim 실습 파일 원본 복원기 | `.original_*` 숨김 백업본을 복사해 특정 팁 또는 `--all` 전체 실습 파일을 편집 전 초기 상태로 되돌림 | `<tip_number \| tip_name \| tip_dir> \| --all` | 원복된 `practice/` 실습 파일 |
| 36 | [`rg`](file:///Users/coralstay/githubs/bin/rg) | 오픈소스 | 심링크 → Mach-O (`OK`, `+x`) | `../opensource/in-use/ripgrep/current/bin/rg` → `/opt/homebrew/Cellar/ripgrep/15.2.0/bin/rg` | 초고속 정규식 재귀 텍스트 검색기 (`ripgrep`) | `.gitignore`를 자동 존중하며 멀티스레드 SIMD 정규식 엔진으로 파일 내용 고속 검색 | 정규식 패턴, 대상 경로, 필터 옵션(`-t`, `-g`, `-l` 등) | 매칭 파일명·줄번호·일치 행 stdout |
| 37 | [`ruff`](file:///Users/coralstay/githubs/bin/ruff) | 오픈소스 | 심링크 → Mach-O (`OK`, `+x`) | `../opensource/in-use/ruff/current/bin/ruff` → `/opt/homebrew/Cellar/ruff/0.16.5/bin/ruff` | Rust 기반 초고속 Python 린터·포매터 | `check`/`format` 실행, 캐시(`.ruff_cache/`) 활용으로 수백 개 린트 규칙 검사 및 자동 포맷 | Python 파일/디렉터리, `pyproject.toml`/`ruff.toml` | 진단 리포트, 자동 수정/포맷된 `.py` 파일 |
| 38 | [`shellcheck`](file:///Users/coralstay/githubs/bin/shellcheck) | 오픈소스 | 심링크 → Mach-O (`OK`, `+x`) | `../opensource/in-use/shellcheck/current/bin/shellcheck` → `/opt/homebrew/Cellar/shellcheck/0.11.0/bin/shellcheck` | POSIX sh / Bash 정적 분석 린터 | 셸 스크립트의 쿼팅 오류, 미정의 변수, Bashism, SCxxxx 안티패턴 탐지 | `.sh`/셸 스크립트 파일, `-s sh\|bash` | SC 코드별 경고/오류·수정 제안 및 종료 코드 |
| 39 | [`shellspec`](file:///Users/coralstay/githubs/bin/shellspec) | 오픈소스 | 심링크 → POSIX sh 스크립트 (`OK`, `+x`) | `../opensource/in-use/shellspec/current/bin/shellspec` → `../opensource/in-use/shellspec/0.29.0-dev/shellspec` | POSIX sh 호환 BDD 셸 테스트 프레임워크 | `spec/*_spec.sh` 명세를 다양한 셸에서 격리 실행하고 모킹·커버리지 검증 | `spec/**/*_spec.sh`, `.shellspec` 설정 | BDD 테스트 리포트(progress/doc/tap/junit) 및 종료 코드 |
| 40 | [`shfmt`](file:///Users/coralstay/githubs/bin/shfmt) | 오픈소스 | 심링크 → Mach-O (`OK`, `+x`) | `../opensource/in-use/shfmt/current/bin/shfmt` → `/opt/homebrew/Cellar/shfmt/3.14.0/bin/shfmt` | 셸 스크립트 AST 포매터 (`mvdan/sh`) | POSIX sh/Bash/mksh AST를 파싱해 일관된 들여쓰기·스타일로 검사(`-d`) 또는 덮어쓰기(`-w`) | 셸 스크립트 파일 또는 stdin, 스타일 플래그(`-i`, `-ci` 등) | 포맷된 스크립트 또는 스타일 diff |
| 41 | [`source-header`](file:///Users/coralstay/githubs/bin/source-header) | 자체 제작 | 심링크 → Python 스크립트 (`OK`, `+x`) | `../dev-tools/source-header/source-header.py` | 소스 파일 머리 주석 YAML 헤더 검사·유지 단일 CLI | 표준 라이브러리만으로 `lint`/`init`/`fix`/`status`/`new`/`hook` 실행; `work_order.py`와 동일한 frontmatter 파서로 git 인덱스(`--staged`) 검사·`updated_date` 자동 갱신·헤더 현황표 출력 | 서브커맨드(`lint`, `init`, `fix --staged`, `status`, `new`, `hook pre-commit`), 대상 경로, `.source-header.json`, Git 이력/인덱스 | 린트 진단, 삽입/갱신된 소스 헤더, `STATUS·FILE·TASK·UPDATED` 표 |
| 42 | [`sqlfluff`](file:///Users/coralstay/githubs/bin/sqlfluff) | 오픈소스 | 심링크 → Python 스크립트 (`OK`, `+x`) | `../opensource/in-use/sqlfluff/current/bin/sqlfluff` → `/opt/homebrew/Cellar/sqlfluff/4.3.0/libexec/bin/sqlfluff` | 다중 방언(PostgreSQL 등) SQL 린터·포매터 | SQL 파싱·스타일 규칙 검사(`lint`) 및 자동 정렬(`fix`), `freeride/databases` 검증에 사용 | `.sql` 파일, `--dialect`, `.sqlfluff` | SQL 규칙 위반 목록 또는 자동 수정된 `.sql` |
| 43 | [`terraform`](file:///Users/coralstay/githubs/bin/terraform) | 오픈소스 | 심링크 → Mach-O (`OK`, `+x`) | `../opensource/in-use/terraform/current/bin/terraform` → `/opt/homebrew/Cellar/terraform/1.16.0/bin/terraform` | 선언형 인프라 코드(IaC) 프로비저닝 엔진 | HCL 구성 초기화(`init`)·검증(`validate`)·실행계획(`plan`)·적용(`apply`)·포맷(`fmt`) | `*.tf`, `*.tfvars`, 프로바이더 설정 | 실행 계획, 상태 파일(`terraform.tfstate`), 클라우드 리소스 변경 |
| 44 | [`terraform-docs`](file:///Users/coralstay/githubs/bin/terraform-docs) | 오픈소스 | 심링크 → Mach-O (`OK`, `+x`) | `../opensource/in-use/terraform-docs/current/bin/terraform-docs` → `/opt/homebrew/Cellar/terraform-docs/0.24.0/bin/terraform-docs` | Terraform 모듈 자동 문서 생성기 | HCL 모듈의 providers·inputs·outputs·resources를 파싱해 Markdown/YAML/JSON 문서 생성 | Terraform 모듈 디렉터리, 출력 포맷(`markdown table` 등) | 자동 생성/갱신된 `README.md` 또는 표준 출력 문서 |
| 45 | [`tflint`](file:///Users/coralstay/githubs/bin/tflint) | 오픈소스 | 심링크 → Mach-O (`OK`, `+x`) | `../opensource/in-use/tflint/current/bin/tflint` → `/opt/homebrew/Caskroom/tflint/0.64.0/tflint` | 플러그인 기반 Terraform 정적 린터 | AWS/GCP/Azure 프로바이더별 유효하지 않은 인스턴스 타입·미사용 선언·네이밍 규칙 탐지 | `*.tf`, `.tflint.hcl` | 린트 이슈 리포트 및 종료 코드 |
| 46 | [`tig`](file:///Users/coralstay/githubs/bin/tig) | 오픈소스 | 심링크 → Mach-O (`OK`, `+x`) | `../opensource/in-use/tig/current/bin/tig` → `/opt/homebrew/Cellar/tig/2.6.1/bin/tig` | ncurses 기반 텍스트 모드 Git 이력 브라우저 | 커밋 그래프·diff·스테이지·블레임·스태시를 인터랙티브 터미널 UI로 탐색 | Git 저장소, `git log` 스타일 인자 | 인터랙티브 Git TUI 화면 |
| 47 | [`tldr`](file:///Users/coralstay/githubs/bin/tldr) | 오픈소스 | 심링크 → Mach-O (`OK`, `+x`) | `../opensource/in-use/tlrc/current/bin/tldr` → `/opt/homebrew/Cellar/tlrc/1.13.1/bin/tldr` | Rust 기반 `tldr-pages` 실전 커맨드 요약 클라이언트 (`tlrc`) | man 페이지 대신 명령어별 핵심 실용 예제를 로컬 캐시에서 즉시 조회 | 명령어 이름(예: `tldr tar`), `--update` | 컬러 요약 예제 페이지 stdout |
| 48 | [`tmux`](file:///Users/coralstay/githubs/bin/tmux) | 오픈소스 | 심링크 → Mach-O (`OK`, `+x`) | `../opensource/in-use/tmux/current/bin/tmux` → `/opt/homebrew/Cellar/tmux/3.7c/bin/tmux` | 터미널 멀티플렉서 | 단일 터미널에서 영속 세션·윈도우·분할 패인 관리 및 백그라운드 데몬 유지 | `~/.tmux.conf`, 세션/윈도우 제어 명령 | 다중 터미널 세션·패인 UI |
| 49 | [`tmuxinator`](file:///Users/coralstay/githubs/bin/tmuxinator) | 오픈소스 | 심링크 → Bash 래퍼(Homebrew) (`OK`, `+x`) | `../opensource/in-use/tmuxinator/current/bin/tmuxinator` → `/opt/homebrew/Cellar/tmuxinator/3.4.1/bin/tmuxinator` | 선언형 `tmux` 세션 레이아웃 자동화 매니저 | YAML 프로젝트 템플릿을 읽어 다중 윈도우·패인·초기 명령어가 배치된 `tmux` 세션 일괄 기동 | `start/stop/list <project>`, `~/.config/tmuxinator/*.yml` | 구성된 `tmux` 세션 실행 |
| 50 | [`tokei`](file:///Users/coralstay/githubs/bin/tokei) | 오픈소스 | 심링크 → Mach-O (`OK`, `+x`) | `../opensource/in-use/tokei/current/bin/tokei` → `/opt/homebrew/Cellar/tokei/14.0.0/bin/tokei` | 고속 프로그래밍 언어별 코드 라인 수(LOC) 집계기 | 디렉터리를 병렬 스캔해 언어별 파일 수·코드 줄·주석 줄·공백 줄 집계 | 대상 디렉터리/파일, `-o json\|yaml` | 언어별 LOC 통계표 또는 JSON/YAML |
| 51 | [`trivy`](file:///Users/coralstay/githubs/bin/trivy) | 오픈소스 | 심링크 → Mach-O (`OK`, `+x`) | `../opensource/in-use/trivy/current/bin/trivy` → `/opt/homebrew/Cellar/trivy/0.74.0/bin/trivy` | 올인원 취약점(CVE)·IaC 오설정·시크릿·SBOM 스캐너 | 컨테이너 이미지·파일시스템·Git 저장소·Terraform/K8s 설정의 CVE 및 보안 이슈 탐지 | `fs`/`image`/`config`/`repo`, 대상 경로/이미지 | 심각도별 취약점·오설정 리포트(표/JSON/SARIF) |
| 52 | [`vim`](file:///Users/coralstay/githubs/bin/vim) | 오픈소스 | 심링크 → Mach-O (`OK`, `+x`) | `../opensource/in-use/vim/current/bin/vim` → `/opt/homebrew/Cellar/vim/9.2.1000/bin/vim` | 클래식 모달 텍스트 에디터 (Vim 9.2) | 터미널 기반 파일 편집 및 `omnivim` 기본 실습(`practice --vim`)·헤드리스 키스트로크 실행 대상 | 파일 경로, `.vimrc`, Vim 명령/키스트로크 | 편집된 텍스트 파일 |
| 53 | [`vulture`](file:///Users/coralstay/githubs/bin/vulture) | 오픈소스 | 심링크 → Python (`uv tool`) (`OK`, `+x`) | `../opensource/in-use/vulture/current/bin/vulture` → `~/.local/share/uv/tools/vulture/bin/vulture` | Python 데드 코드(미사용 심볼) 정적 탐지기 | Python AST를 분석해 도달 불가 코드·미사용 함수/클래스/변수/임포트 검출 (빈 슬롯 제로 규율 게이트) | Python 파일/디렉터리, 화이트리스트, `--min-confidence` | 미사용 심볼·신뢰도 리포트 및 종료 코드 |
| 54 | [`work-order`](file:///Users/coralstay/githubs/bin/work-order) | 자체 제작 | 심링크 → Python 스크립트 (**`OK`, `mode 0644` `+x` 누락**) | `../coralstay-software-factory/components/claude-code-agile-hooks/scripts/work_order.py` | 백로그 열린 태스크 위상 정렬 작업 순서 생성기 | `backlog/tasks/*.md` frontmatter의 `dependencies:`를 직접 파싱해 미완료 태스크를 Kahn 알고리즘 레벨(병렬/순차 단계)로 정렬하고 누락 ID 경고 포함 출력 | `[project_dir]` (기본 `$PWD`), `backlog/tasks/*.md` | 갱신된 `<project_dir>/backlog/work-order.md` |
| 55 | [`yq`](file:///Users/coralstay/githubs/bin/yq) | 오픈소스 | 심링크 → Mach-O (`OK`, `+x`) | `../opensource/in-use/yq/current/bin/yq` → `../opensource/in-use/yq/v4.54.1/bin/yq` | YAML/JSON/XML/TOML 프로세서 (`mikefarah/yq`) | `jq`와 유사한 표현식으로 YAML·JSON·TOML 조회·수정·병합·포맷 변환 수행 | yq 표현식, YAML/JSON/TOML 파일 또는 stdin | 변환된 구조화 문서 stdout 또는 `-i` 인플레이스 갱신 |

---

## 4. `~/githubs/opensource/` 48종 전수 구조 및 역할·입출력 맵

[`~/githubs/opensource/`](file:///Users/coralstay/githubs/opensource)는 외부 오픈소스를 포크 없이 **2계층 `.tool-versions` + Git Bundle** 방식으로 관리하는 영역입니다.

### 4-1. 2계층 `.tool-versions` SSOT 및 표준 디렉터리 레이아웃

- **1계층 (Global SSOT)**: [`~/.tool-versions`](file:///Users/coralstay/.tool-versions) → [`~/githubs/dev-tools/dev-toolchain/.tool-versions`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/.tool-versions)
  - **언어 런타임 8종 (`asdf`)**: `nodejs lts`, `pnpm 10.33.0`, `java temurin-25.0.2+10.0.LTS`, `gradle 9.4.1`, `python 3.12.13`, `uv 0.12.9`, `rust 1.94.0`, `golang 1.26.1`
  - **오픈소스 48종 (`# @oss`)**: `in-use/` **46종**(`core` 20 + `sh` 6 + `python` 3 + `cpp` 4 + `infra` 13) + `to-study/` **2종**(`study` 2) = **총 48종** (`.tool-versions`와 디스크 100% 1:1 일치)
- **2계층 (Project Local Override)**: `<project>/.tool-versions`에 `# @oss <domain> <name> <ref>`를 선언하면 `dev-toolchain sync`가 `<project>/.opensource/<name>` → `~/githubs/opensource/in-use/<name>/<ref>` 심링크를 자동 생성
- **번들 아카이브 총 용량**: `in-use/` 46개 번들 합계 **324.3 MiB** (`340,002,271 B`), `to-study/` 2개 번들 합계 **4.3 MiB** (`4,498,772 B`)

#### 표준 내부 패턴 및 `opensource/` 전체 `tree`

```text
~/githubs/opensource/ (48 packages = in-use 46 + to-study 2)
├── in-use/                                    # [46종] 실사용 오픈소스 도구·라이브러리·셸 플러그인
│   │  ┌── 표준 내부 레이아웃 (모든 46종 공통) ──────────────────────────────────────────────┐
│   │  │ <repo>/                                                                          │
│   │  │ ├── upstream/              # 원본 GitHub 저장소 클론 (.git 포함)                  │
│   │  │ ├── bundles/               # 오프라인 재현용 git bundle 아카이브                  │
│   │  │ │   └── <tag>.bundle       # 고정 릴리스 태그/브랜치 1개 번들                     │
│   │  │ ├── <tag>/                 # 번들에서 추출된 고정 버전 워크트리                   │
│   │  │ │   └── [bin/ | dist/]     # (CLI 38종만 존재) 실행 바이너리/심링크               │
│   │  │ ├── current -> <tag>       # 전역 기본 버전 심링크 (46종 모두 OK)                 │
│   │  │ └── [bin -> current/bin | dist -> current/dist]  # (CLI 38종만 존재)              │
│   │  └──────────────────────────────────────────────────────────────────────────────────┘
│   ├── actionlint/            (current -> v1.7.12    | bundles/v1.7.12.bundle   | bin/actionlint -> brew)
│   ├── asdf/                  (current -> v0.20.0    | bundles/v0.20.0.bundle   | bin/asdf -> brew)
│   ├── Backlog.md/            (current -> v1.55.3    | bundles/v1.55.3.bundle   | dist/backlog -> local, ⚠️ dist/dist 깨짐)
│   ├── bat/                   (current -> v0.26.1    | bundles/v0.26.1.bundle   | bin/bat -> brew)
│   ├── bats-core/             (current -> v1.14.0    | bundles/v1.14.0.bundle   | bin/bats [로컬 파일])
│   ├── bcc/                   (current -> v0.34.0    | bundles/v0.34.0.bundle   | 소스·라이브러리 전용, bin 없음)
│   ├── bpftool/               (current -> v7.8.1     | bundles/v7.8.1.bundle    | 소스·커널 도구 전용, bin 없음)
│   ├── btop/                  (current -> v1.4.7     | bundles/v1.4.7.bundle    | bin/btop -> brew)
│   ├── checkov/               (current -> 3.3.10     | bundles/3.3.10.bundle    | bin/checkov -> brew, bin/checkov.cmd)
│   ├── conftest/              (current -> v0.69.0    | bundles/v0.69.0.bundle   | bin/conftest -> brew)
│   ├── docker-compose/        (current -> v5.6.1     | bundles/v5.6.1.bundle    | bin/docker-compose -> brew 5.5.0)
│   ├── fzf/                   (current -> v0.74.5    | bundles/v0.74.5.bundle   | bin/{fzf,fzf-tmux,fzf-preview.sh} [로컬 파일])
│   ├── gh/                    (current -> v2.102.0   | bundles/v2.102.0.bundle  | bin/gh -> brew)
│   ├── gitleaks/              (current -> v8.30.1    | bundles/v8.30.1.bundle   | bin/gitleaks -> brew)
│   ├── googletest/            (current -> v1.15.2    | bundles/v1.15.2.bundle   | C++ 라이브러리 전용, bin 없음)
│   ├── hyperfine/             (current -> v1.20.0    | bundles/v1.20.0.bundle   | bin/hyperfine -> brew)
│   ├── ideavim/               (current -> 2.21.0     | bundles/2.21.0.bundle    | IDE 플러그인 레퍼런스, bin 없음)
│   ├── infracost/             (current -> v0.10.47   | bundles/v0.10.47.bundle  | bin/infracost -> brew 2.16.2)
│   ├── jq/                    (current -> jq-1.7.1   | bundles/jq-1.7.1.bundle  | bin/jq -> /usr/bin/jq)
│   ├── k3d/                   (current -> v5.9.0     | bundles/v5.9.0.bundle    | bin/k3d -> brew)
│   ├── k6/                    (current -> v2.2.0     | bundles/v2.2.0.bundle    | bin/k6 -> brew)
│   ├── kubeconform/           (current -> v0.8.0     | bundles/v0.8.0.bundle    | bin/kubeconform -> brew, bin/.gitignore)
│   ├── libbpf/                (current -> v1.8.0     | bundles/v1.8.0.bundle    | C/eBPF 라이브러리 전용, bin 없음)
│   ├── neovim/                (current -> v0.12.5    | bundles/v0.12.5.bundle   | bin/nvim -> brew 0.12.5_1)
│   ├── ohmyzsh/               (current -> master     | bundles/master.bundle    | Zsh 프레임워크, bin 없음)
│   ├── podman/                (current -> v6.1.4     | bundles/v6.1.4.bundle    | bin/podman -> brew podman-remote)
│   ├── ripgrep/               (current -> 15.2.0     | bundles/15.2.0.bundle    | bin/rg -> brew)
│   ├── ruff/                  (current -> 0.16.5     | bundles/0.16.5.bundle    | bin/ruff -> brew)
│   ├── shellcheck/            (current -> v0.11.0    | bundles/v0.11.0.bundle   | bin/shellcheck -> brew)
│   ├── shellspec/             (current -> 0.29.0-dev | bundles/0.29.0-dev.bundle| bin/shellspec -> ../shellspec)
│   ├── shfmt/                 (current -> v3.14.0    | bundles/v3.14.0.bundle   | bin/shfmt -> brew)
│   ├── sqlfluff/              (current -> 4.3.0      | bundles/4.3.0.bundle     | bin/sqlfluff -> brew)
│   ├── terraform/             (current -> v1.16.0    | bundles/v1.16.0.bundle   | bin/terraform -> brew)
│   ├── terraform-docs/        (current -> v0.24.0    | bundles/v0.24.0.bundle   | bin/terraform-docs -> brew)
│   ├── tflint/                (current -> v0.64.0    | bundles/v0.64.0.bundle   | bin/tflint -> brew Caskroom)
│   ├── tig/                   (current -> tig-2.6.1  | bundles/tig-2.6.1.bundle | bin/tig -> brew)
│   ├── tlrc/                  (current -> v1.13.1    | bundles/v1.13.1.bundle   | bin/tldr -> brew)
│   ├── tmux/                  (current -> 3.7c       | bundles/3.7c.bundle      | bin/tmux -> brew)
│   ├── tmuxinator/            (current -> v3.4.1     | bundles/v3.4.1.bundle    | bin/tmuxinator -> brew)
│   ├── tokei/                 (current -> v14.0.0    | bundles/v14.0.0.bundle   | bin/tokei -> brew)
│   ├── trivy/                 (current -> v0.74.0    | bundles/v0.74.0.bundle   | bin/trivy -> brew)
│   ├── vim/                   (current -> v9.2.1000  | bundles/v9.2.1000.bundle | bin/vim -> brew)
│   ├── vulture/               (current -> v2.16      | bundles/v2.16.bundle     | bin/vulture -> ~/.local/share/uv/tools/...)
│   ├── yq/                    (current -> v4.54.1    | bundles/v4.54.1.bundle   | bin/yq [로컬 바이너리])
│   ├── zsh-autosuggestions/   (current -> v0.7.1     | bundles/v0.7.1.bundle    | Zsh 플러그인, bin 없음)
│   └── zsh-syntax-highlighting/ (current -> 0.8.0    | bundles/0.8.0.bundle     | Zsh 플러그인, bin 없음)
│
└── to-study/                                  # [2종] 학습·아키텍처 참고용 오픈소스 저장소
    ├── build-your-own-x/                      # (codecrafters-io/build-your-own-x, HEAD: aa17439)
    │   ├── upstream/
    │   ├── bundles/
    │   │   └── master.bundle                  # (1,114,381 B)
    │   ├── current -> master
    │   └── master/                            # (5개 말단 항목)
    │       ├── .git/
    │       ├── .gitattributes
    │       ├── ISSUE_TEMPLATE.md
    │       ├── README.md                      # (505줄) 분야별 밑바닥 구현 튜토리얼 큐레이션
    │       └── codecrafters-banner.png
    └── Pro-Spring-7/                          # (Apress/Pro-Spring-7, HEAD: 83b7ad0)
        ├── upstream/
        ├── bundles/
        │   └── main.bundle                    # (3,384,391 B)
        ├── current -> main
        └── main/                              # (10개 최상위 항목)
            ├── .git/
            ├── .gitattributes
            ├── .gitignore
            ├── 979-8-8688-2591-0.png          # 도서 표지 이미지
            ├── Contributing.adoc              # 기여 가이드
            ├── Errata.adoc                    # 도서 정오표
            ├── README.adoc                    # (61줄) JDK 26 + Gradle 9.4.1 + Podman 빌드 안내
            ├── build.sh                       # (15줄) boot + classic 일괄 gradle 빌드 스크립트
            ├── pro-spring-7-boot/             # (33항목: chapter00~chapter19-*, gradle/, build.gradle.kts, settings.gradle.kts, .sdkmanrc)
            └── pro-spring-7-classic/          # (26항목: chapter01~chapter18, gradle/, build.gradle.kts, settings.gradle.kts, .sdkmanrc)
```

---

### 4-2. `opensource/in-use/` 46종 전수 상세 표

> 모든 46종은 `upstream/`, `bundles/<tag>.bundle`, `<tag>/`, `current -> <tag>` 4대 핵심 구성요소를 공통 보유하며(46개 `current` 심링크 전부 정상), CLI 제공 38종은 최상위에 `bin -> current/bin` (또는 `Backlog.md`의 `dist -> current/dist`) 심링크를 추가로 갖습니다.

| # | 디렉터리 (`opensource/in-use/`) | 도메인 (`@oss`) | `current` 타겟 & 번들 크기 | `bin`/`dist` 노출 및 해소 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :-: | :--- | :---: | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | [`actionlint`](file:///Users/coralstay/githubs/opensource/in-use/actionlint) | `sh` | `v1.7.12` (`1.66 MiB`) | `bin/actionlint` → Homebrew `1.7.12` | GitHub Actions 워크플로 정적 린터 | 워크플로 YAML 문법·식·액션 계약 정적 검증 (`rhysd/actionlint`) | `.github/workflows/*.yml` | 린트 진단 결과, 종료 코드 |
| 2 | [`asdf`](file:///Users/coralstay/githubs/opensource/in-use/asdf) | `core` | `v0.20.0` (`383.2 KiB`) | `bin/asdf` → Homebrew `0.20.0` | 다중 언어 런타임 버전 매니저 | `.tool-versions` 기반 8종 언어 플러그인·버전 전환 (`asdf-vm/asdf`) | `.tool-versions`, `asdf` CLI 명령 | 설치된 런타임 및 shims |
| 3 | [`Backlog.md`](file:///Users/coralstay/githubs/opensource/in-use/Backlog.md) | `core` | `v1.55.3` (`48.18 MiB`) | `dist/backlog` → `upstream/node_modules/.../backlog` (**⚠️ `dist/dist` 깨진 심링크**) | Git 네이티브 마크다운 백로그 엔진 | 마일스톤·태스크·결정·드래프트 카드 CLI/TUI 관리 (`MrLesk/Backlog.md`) | `backlog` CLI, `backlog/` 폴더 | 갱신된 백로그 `.md` 카드, 보드 뷰 |
| 4 | [`bat`](file:///Users/coralstay/githubs/opensource/in-use/bat) | `core` | `v0.26.1` (`2.24 MiB`) | `bin/bat` → Homebrew `0.26.1` | 구문 강조 파일 뷰어 | 소스 코드 하이라이팅 및 Git diff 거터 표시 (`sharkdp/bat`) | 파일 경로 또는 stdin | 구문 강조 텍스트 출력 |
| 5 | [`bats-core`](file:///Users/coralstay/githubs/opensource/in-use/bats-core) | `sh` | `v1.14.0` (`231.1 KiB`) | `bin/bats` *(로컬 파일, 3,019 B)* | Bash 자동화 테스트 프레임워크 | `.bats` 테스트 파일 격리 실행 및 TAP 출력 (`bats-core/bats-core`) | `*.bats` 테스트 스크립트 | TAP 통과/실패 결과 |
| 6 | [`bcc`](file:///Users/coralstay/githubs/opensource/in-use/bcc) | `cpp` | `v0.34.0` (`5.29 MiB`) | *(bin 없음 — 소스/참조)* | BPF Compiler Collection (eBPF 툴킷) | Linux 커널 eBPF 트레이싱 C/Python 툴·매크로 레퍼런스 제공 (`iovisor/bcc`) | eBPF 트레이서 개발 참조, `dev-toolchain` 번들 동기화 | 커널 관측 도구 패턴 및 C/Python 레퍼런스 소스 |
| 7 | [`bpftool`](file:///Users/coralstay/githubs/opensource/in-use/bpftool) | `cpp` | `v7.8.1` (`388.9 KiB`) | *(bin 없음 — 소스/참조)* | eBPF 프로그램·맵·BTF 검사/스켈레톤 생성기 | 커널 BTF 헤더(`vmlinux.h`) 및 CO-RE 스켈레톤 생성 사양 참조 (`libbpf/bpftool`) | eBPF 오브젝트/BTF 명세 참조 | 커널 eBPF 빌드·디버깅 레퍼런스 소스 |
| 8 | [`btop`](file:///Users/coralstay/githubs/opensource/in-use/btop) | `core` | `v1.4.7` (`1.23 MiB`) | `bin/btop` → Homebrew `1.4.7` | 터미널 시스템 리소스 모니터 | CPU·RAM·디스크·네트워크·프로세스 실시간 TUI 그래프 (`aristocratos/btop`) | 시스템 메트릭, 사용자 키 입력 | 실시간 터미널 대시보드 |
| 9 | [`checkov`](file:///Users/coralstay/githubs/opensource/in-use/checkov) | `infra` | `3.3.10` (`33.18 MiB`) | `bin/checkov` → Homebrew `3.3.10` *(+ `bin/checkov.cmd`)* | IaC 보안·컴플라이언스 정적 스캐너 | Terraform/K8s/Docker/CI 설정의 보안 정책 위반 점검 (`bridgecrewio/checkov`) | IaC 디렉터리/파일 | 보안 검사 리포트, 종료 코드 |
| 10 | [`conftest`](file:///Users/coralstay/githubs/opensource/in-use/conftest) | `infra` | `v0.69.0` (`222.2 KiB`) | `bin/conftest` → Homebrew `0.69.0` | OPA Rego 설정 정책 테스트기 | 구조화 설정 데이터에 Rego 정책 규칙 실행 (`open-policy-agent/conftest`) | 설정 파일(YAML/JSON/HCL) + `.rego` | 정책 pass/fail/warn 판정 |
| 11 | [`docker-compose`](file:///Users/coralstay/githubs/opensource/in-use/docker-compose) | `infra` | `v5.6.1` (`1.12 MiB`) | `bin/docker-compose` → Homebrew `5.5.0` *(⚠️ 드리프트)* | 멀티 컨테이너 스택 실행기 | `compose.yaml` 정의에 따라 컨테이너·네트워크 라이프사이클 제어 (`docker/compose`) | `compose.yaml`, CLI 명령 | 기동/중지된 컨테이너 스택 및 로그 |
| 12 | [`fzf`](file:///Users/coralstay/githubs/opensource/in-use/fzf) | `core` | `v0.74.5` (`8.52 MiB`) | `bin/{fzf, fzf-tmux, fzf-preview.sh}` *(로컬 파일)* | 범용 퍼지 파인더 (`bin/`에 `fzf`, `fzf-tmux` 2종 노출) | 대화형 퍼지 검색 및 tmux 팝업 연동 (`junegunn/fzf`, `git@github.com` 원격) | stdin 텍스트 라인 목록 | 선택 항목 stdout |
| 13 | [`gh`](file:///Users/coralstay/githubs/opensource/in-use/gh) | `core` | `v2.102.0` (`14.93 MiB`) | `bin/gh` → Homebrew `2.102.0` | GitHub 공식 CLI | 원격 저장소·PR·이슈·Actions·API 자동화 (`cli/cli`) | `gh` 서브커맨드, 인증 토큰 | GitHub 원격 변경, CLI/JSON 출력 |
| 14 | [`gitleaks`](file:///Users/coralstay/githubs/opensource/in-use/gitleaks) | `infra` | `v8.30.1` (`352.3 KiB`) | `bin/gitleaks` → Homebrew `8.30.1` | 시크릿·키 누출 탐지기 | Git 커밋 이력·파일의 자격증명 패턴/엔트로피 스캔 (`gitleaks/gitleaks`) | Git 저장소·디렉터리, 규칙 TOML | 탐지된 시크릿 리포트 |
| 15 | [`googletest`](file:///Users/coralstay/githubs/opensource/in-use/googletest) | `cpp` | `v1.15.2` (`986.6 KiB`) | *(bin 없음 — C++ 소스 라이브러리)* | C++ 단위 테스트·모킹 프레임워크 (GTest/GMock) | `freeride/handcrafted-cpp` 등에서 `.opensource/googletest`로 링크해 CMake 테스트 빌드 (`google/googletest`) | C++ 테스트 소스, CMake 설정 | 컴파일·실행되는 C++ 단위 테스트 바이너리 |
| 16 | [`hyperfine`](file:///Users/coralstay/githubs/opensource/in-use/hyperfine) | `sh` | `v1.20.0` (`334.3 KiB`) | `bin/hyperfine` → Homebrew `1.20.0` | CLI 벤치마킹 도구 | 명령어 다회 실행 시간 통계 분석 (`sharkdp/hyperfine`) | 셸 명령어 목록 | 평균/표준편차/속도비 리포트 |
| 17 | [`ideavim`](file:///Users/coralstay/githubs/opensource/in-use/ideavim) | `core` | `2.21.0` (`36.50 MiB`) | *(bin 없음 — IDE 플러그인 소스)* | JetBrains IDE용 Vim 에뮬레이션 플러그인 레퍼런스 | `dev-tools/omnivim`의 `.ideavimrc` 키바인딩 단일화·액션 ID 검증 기준 소스 (`JetBrains/ideavim`) | JetBrains IDE 액션·Vim 키맵 사양 조회 | 호환 검증된 `.ideavimrc` 규칙 |
| 18 | [`infracost`](file:///Users/coralstay/githubs/opensource/in-use/infracost) | `infra` | `v0.10.47` (`5.44 MiB`) | `bin/infracost` → Homebrew `2.16.2` *(⚠️ 드리프트)* | 클라우드 인프라 비용 추정 CLI | Terraform 구성 기반 AWS 등 월간 비용 계산·차분 (`infracost/infracost`) | Terraform 코드/플랜 | 월간 예상 비용표·차분 리포트 |
| 19 | [`jq`](file:///Users/coralstay/githubs/opensource/in-use/jq) | `core` | `jq-1.7.1` (`1.19 MiB`) | `bin/jq` → `/usr/bin/jq` *(시스템)* | JSON 스트림 쿼리·변환기 | 필터식으로 JSON 파싱·변환 (`jqlang/jq`) | jq 필터 + JSON 입력 | 변환된 JSON/텍스트 stdout |
| 20 | [`k3d`](file:///Users/coralstay/githubs/opensource/in-use/k3d) | `infra` | `v5.9.0` (`6.72 MiB`) | `bin/k3d` → Homebrew `5.9.0` | 로컬 경량 Kubernetes(`k3s`) 클러스터 매니저 | 컨테이너 기반 k3s 클러스터 생성·관리 (`k3d-io/k3d`) | 클러스터 설정 YAML, CLI 명령 | 실행 중인 로컬 k3s 클러스터, kubeconfig |
| 21 | [`k6`](file:///Users/coralstay/githubs/opensource/in-use/k6) | `infra` | `v2.2.0` (`11.22 MiB`) | `bin/k6` → Homebrew `2.2.0` | 성능·부하 테스트 도구 | JS 시나리오 기반 동시 요청 부하 및 임계치 검증 (`grafana/k6`) | 테스트 `.js` 스크립트 | 지연·처리량 메트릭, 임계치 결과 |
| 22 | [`kubeconform`](file:///Users/coralstay/githubs/opensource/in-use/kubeconform) | `infra` | `v0.8.0` (`1.03 MiB`) | `bin/kubeconform` → Homebrew `0.8.0` *(+ `bin/.gitignore`)* | Kubernetes 매니페스트 스키마 검증기 | K8s YAML/JSON 리소스의 JSON Schema 고속 검증 (`yannh/kubeconform`) | K8s 매니페스트 파일/디렉터리 | 스키마 유효성 검증 리포트 |
| 23 | [`libbpf`](file:///Users/coralstay/githubs/opensource/in-use/libbpf) | `cpp` | `v1.8.0` (`2.39 MiB`) | *(bin 없음 — C 라이브러리)* | Linux eBPF CO-RE C 라이브러리 | `ebpf-wire-to-code-tracer`·`handcrafted-cpp`의 BPF 로더·헬퍼 헤더 참조 및 빌드 (`libbpf/libbpf`) | eBPF C 프로그램, BTF/CO-RE API | 커널 eBPF 오브젝트/로더 연동 |
| 24 | [`neovim`](file:///Users/coralstay/githubs/opensource/in-use/neovim) | `core` | `v0.12.5` (`13.48 MiB`) | `bin/nvim` → Homebrew `0.12.5_1` | 확장형 모달 코드 에디터 | Lua·LSP·헤드리스 RPC 편집 환경 제공 (`neovim/neovim`) | 편집 파일, `init.lua`, 키/RPC 입력 | 편집된 파일, RPC 응답 |
| 25 | [`ohmyzsh`](file:///Users/coralstay/githubs/opensource/in-use/ohmyzsh) | `core` | `master` (`3.53 MiB`) | *(bin 없음 — Zsh 프레임워크)* | Zsh 설정·플러그인·테마 프레임워크 | `~/.zshrc`에서 로드되어 셸 테마·alias·자동완성 환경 제공 (`ohmyzsh/ohmyzsh`) | `~/.zshrc` 플러그인·테마 선언 | 구성된 인터랙티브 Zsh 셸 환경 |
| 26 | [`podman`](file:///Users/coralstay/githubs/opensource/in-use/podman) | `infra` | `v6.1.4` (`19.30 MiB`) | `bin/podman` → Homebrew `6.1.4` (`podman-remote`) | 데몬리스 OCI 컨테이너 엔진 | Linux VM 머신과 통신해 루트리스 컨테이너·이미지 관리 (`containers/podman`) | Containerfile, `podman` CLI 명령 | 컨테이너·이미지·파드 실행 상태 |
| 27 | [`ripgrep`](file:///Users/coralstay/githubs/opensource/in-use/ripgrep) | `core` | `15.2.0` (`644.9 KiB`) | `bin/rg` → Homebrew `15.2.0` | 고속 정규식 텍스트 검색기 | `.gitignore` 준수 병렬 파일 내용 검색 (`BurntSushi/ripgrep`) | 정규식 패턴, 검색 경로 | 매칭 파일·줄번호·텍스트 |
| 28 | [`ruff`](file:///Users/coralstay/githubs/opensource/in-use/ruff) | `python` | `0.16.5` (`15.71 MiB`) | `bin/ruff` → Homebrew `0.16.5` | Python 고속 린터·포매터 | 정적 린트 검사 및 코드 포맷 자동화 (`astral-sh/ruff`) | `.py` 파일, `pyproject.toml` | 진단 결과, 포맷된 Python 코드 |
| 29 | [`shellcheck`](file:///Users/coralstay/githubs/opensource/in-use/shellcheck) | `sh` | `v0.11.0` (`489.9 KiB`) | `bin/shellcheck` → Homebrew `0.11.0` | 셸 스크립트 정적 분석기 | POSIX sh/Bash 구문·안전성 경고 검출 (`koalaman/shellcheck`) | 셸 스크립트 파일 | SCxxxx 진단 리포트 |
| 30 | [`shellspec`](file:///Users/coralstay/githubs/opensource/in-use/shellspec) | `sh` | `0.29.0-dev` (`506.6 KiB`) | `bin/shellspec` → `../shellspec` *(로컬 파일)* | POSIX sh BDD 테스트 러너 | `dev-toolchain` 등의 POSIX sh 스크립트 명세 테스트 실행 (`shellspec/shellspec`) | `spec/*_spec.sh` | BDD 테스트 결과·커버리지 |
| 31 | [`shfmt`](file:///Users/coralstay/githubs/opensource/in-use/shfmt) | `sh` | `v3.14.0` (`419.0 KiB`) | `bin/shfmt` → Homebrew `3.14.0` | 셸 스크립트 AST 포매터 | 일관된 셸 코드 들여쓰기/포맷팅 (`mvdan/sh`) | 셸 스크립트 파일/stdin | 포맷된 코드 또는 diff |
| 32 | [`sqlfluff`](file:///Users/coralstay/githubs/opensource/in-use/sqlfluff) | `python` | `4.3.0` (`4.57 MiB`) | `bin/sqlfluff` → Homebrew `4.3.0` | 다중 방언 SQL 린터·포매터 | SQL 스타일·구문 린트 및 자동 정렬 (`sqlfluff/sqlfluff`) | `.sql` 파일, 방언 설정 | 린트 진단 또는 포맷된 `.sql` |
| 33 | [`terraform`](file:///Users/coralstay/githubs/opensource/in-use/terraform) | `infra` | `v1.16.0` (`6.61 MiB`) | `bin/terraform` → Homebrew `1.16.0` | 선언형 IaC 프로비저닝 도구 | HCL 인프라 검증·계획·배포 (`hashicorp/terraform`) | `*.tf`, `*.tfvars` | 플랜, 상태 파일, 클라우드 인프라 |
| 34 | [`terraform-docs`](file:///Users/coralstay/githubs/opensource/in-use/terraform-docs) | `infra` | `v0.24.0` (`276.0 KiB`) | `bin/terraform-docs` → Homebrew `0.24.0` | Terraform 모듈 문서 자동화기 | 모듈 입력/출력/리소스 표 자동 생성 (`terraform-docs/terraform-docs`) | Terraform 모듈 디렉터리 | Markdown/YAML/JSON 문서 |
| 35 | [`tflint`](file:///Users/coralstay/githubs/opensource/in-use/tflint) | `infra` | `v0.64.0` (`1.41 MiB`) | `bin/tflint` → Homebrew Caskroom `0.64.0` | Terraform 정적 린터 | 클라우드 프로바이더 특화 HCL 오류·규칙 검사 (`terraform-linters/tflint`) | `*.tf`, `.tflint.hcl` | 린트 리포트, 종료 코드 |
| 36 | [`tig`](file:///Users/coralstay/githubs/opensource/in-use/tig) | `core` | `tig-2.6.1` (`1.10 MiB`) | `bin/tig` → Homebrew `2.6.1` | 텍스트 모드 Git TUI 브라우저 | 커밋 이력·diff·블레임 인터랙티브 탐색 (`jonas/tig`) | Git 저장소, 키 입력 | 터미널 Git 이력 뷰 |
| 37 | [`tlrc`](file:///Users/coralstay/githubs/opensource/in-use/tlrc) | `core` | `v1.13.1` (`50.2 KiB`) | `bin/tldr` → Homebrew `1.13.1` | Rust 기반 `tldr-pages` 클라이언트 | CLI 명령어 실전 예제 요약 조회 (`tldr-pages/tlrc`) | 명령어 이름 | 요약 예제 페이지 stdout |
| 38 | [`tmux`](file:///Users/coralstay/githubs/opensource/in-use/tmux) | `core` | `3.7c` (`1.20 MiB`) | `bin/tmux` → Homebrew `3.7c` | 터미널 멀티플렉서 | 다중 세션·윈도우·패인 분할 및 영속화 (`tmux/tmux`) | `~/.tmux.conf`, CLI/키 명령 | 멀티플렉싱 터미널 UI |
| 39 | [`tmuxinator`](file:///Users/coralstay/githubs/opensource/in-use/tmuxinator) | `core` | `v3.4.1` (`72.2 KiB`) | `bin/tmuxinator` → Homebrew `3.4.1` | `tmux` 세션 템플릿 매니저 | YAML 선언대로 `tmux` 작업 레이아웃 자동 기동 (`tmuxinator/tmuxinator`) | 프로젝트 YAML | 자동 배치된 `tmux` 세션 |
| 40 | [`tokei`](file:///Users/coralstay/githubs/opensource/in-use/tokei) | `core` | `v14.0.0` (`182.2 KiB`) | `bin/tokei` → Homebrew `14.0.0` | 언어별 코드 통계(LOC) 집계기 | 디렉터리 스캔 후 코드·주석·공백 라인 통계 산출 (`XAMPPRocky/tokei`) | 대상 디렉터리/파일 | 언어별 LOC 통계표 |
| 41 | [`trivy`](file:///Users/coralstay/githubs/opensource/in-use/trivy) | `infra` | `v0.74.0` (`50.79 MiB`) | `bin/trivy` → Homebrew `0.74.0` | 종합 보안 취약점·IaC·시크릿 스캐너 | 이미지/FS/IaC/저장소의 CVE·오설정 탐지 (`aquasecurity/trivy`) | 대상 경로/컨테이너 이미지 | 보안 스캔 리포트(표/JSON/SARIF) |
| 42 | [`vim`](file:///Users/coralstay/githubs/opensource/in-use/vim) | `core` | `v9.2.1000` (`19.59 MiB`) | `bin/vim` → Homebrew `9.2.1000` | 클래식 모달 텍스트 에디터 | 터미널 편집 및 `omnivim` 기본 실습 런타임 (`vim/vim`) | 파일 경로, `.vimrc`, 키 입력 | 편집된 파일 |
| 43 | [`vulture`](file:///Users/coralstay/githubs/opensource/in-use/vulture) | `python` | `v2.16` (`54.0 KiB`) | `bin/vulture` → `uv tool` (`~/.local/share/uv/tools/vulture/...`) | Python 데드 코드 탐지기 | AST 분석으로 미사용 코드 0건 규율 검증 (`jendrikseipp/vulture`) | `.py` 소스, 화이트리스트 | 미사용 심볼 목록, 종료 코드 |
| 44 | [`yq`](file:///Users/coralstay/githubs/opensource/in-use/yq) | `core` | `v4.54.1` (`476.5 KiB`) | `bin/yq` *(로컬 Mach-O, 13.4 MB)* | YAML/JSON/XML/TOML 프로세서 | 표현식 기반 설정 파일 질의·편집 (`mikefarah/yq`) | yq 식 + YAML/JSON/TOML | 변환·갱신된 문서 |
| 45 | [`zsh-autosuggestions`](file:///Users/coralstay/githubs/opensource/in-use/zsh-autosuggestions) | `core` | `v0.7.1` (`36.5 KiB`) | *(bin 없음 — Zsh 플러그인)* | Zsh 명령어 히스토리 자동 제안 플러그인 | 입력 중인 커맨드에 과거 히스토리 기반 회색 인라인 제안 표시 (`zsh-users/zsh-autosuggestions`) | Zsh 셸 키 입력, `~/.zsh_history` | 터미널 인라인 자동완성 제안 |
| 46 | [`zsh-syntax-highlighting`](file:///Users/coralstay/githubs/opensource/in-use/zsh-syntax-highlighting) | `core` | `0.8.0` (`181.5 KiB`) | *(bin 없음 — Zsh 플러그인)* | Zsh 명령줄 실시간 구문 강조 플러그인 | 프롬프트 입력 명령어의 유효성·경로·옵션을 실행 전 실시간 색칠 (`zsh-users/zsh-syntax-highlighting`) | Zsh 프롬프트 버퍼, `PATH` 명령 존재 여부 | 실시간 컬러 강조된 명령줄 |

---

### 4-3. `opensource/to-study/` 2개 저장소 구조 및 말단 역할·동작·입출력 맵

[`~/githubs/opensource/to-study/`](file:///Users/coralstay/githubs/opensource/to-study)는 실행 도구 배포가 아닌 **학습·원서 실습 참조용** 오픈소스 2종을 동일한 `upstream/` + `bundles/` + `<branch>/` + `current` 규격으로 오프라인 보관하는 공간입니다.

#### 1) [`build-your-own-x`](file:///Users/coralstay/githubs/opensource/to-study/build-your-own-x) (`codecrafters-io/build-your-own-x`)
- **원격 / 브랜치 / 커밋**: `https://github.com/codecrafters-io/build-your-own-x.git` · `current -> master` · `upstream` HEAD `aa17439` (*Merge pull request #1844*)
- **번들**: `bundles/master.bundle` (`1,114,381 B` / `1.06 MiB`)
- **역할**: 3D 렌더러, AI 모델, BitTorrent, 블록체인, DB, Docker, 에뮬레이터, OS, 컴파일러 등 핵심 기술을 밑바닥부터 직접 구현하는 단계별 튜토리얼 레퍼런스 대장

| 경로 (`to-study/build-your-own-x/`) | 유형 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :---: | :--- | :--- | :--- | :--- |
| [`upstream/`](file:///Users/coralstay/githubs/opensource/to-study/build-your-own-x/upstream) | 디렉터리 (Git) | 업스트림 원본 클론 | `dev-toolchain sync` 시 최신 커밋 fetch 및 번들 생성 원천 | GitHub 원격 저장소 | `bundles/master.bundle` 생성 원천 |
| [`bundles/master.bundle`](file:///Users/coralstay/githubs/opensource/to-study/build-your-own-x/bundles/master.bundle) | Git Bundle (1.11 MB) | 오프라인 버전 스냅샷 아카이브 | 네트워크 없이 `master/` 워크트리 재현 | `git bundle create` (`upstream/`) | 재현 가능한 `master/` Git 체크아웃 |
| [`current`](file:///Users/coralstay/githubs/opensource/to-study/build-your-own-x/current) | 심링크 (`-> master`) | 기본 학습 브랜치 진입점 | `master/` 워크트리로 투명 역참조 | 디렉터리 접근 | `master/` 콘텐츠 |
| [`current/README.md`](file:///Users/coralstay/githubs/opensource/to-study/build-your-own-x/current/README.md) | 마크다운 (505줄) | 분야별 밑바닥 구현 튜토리얼 카탈로그 | 3D Renderer·Database·Docker·OS 등 수십 개 도메인별 외부 구현 가이드 링크 정리 | 학습 주제 탐색 | 시스템/Kata 구현 커리큘럼 레퍼런스 |
| [`current/ISSUE_TEMPLATE.md`](file:///Users/coralstay/githubs/opensource/to-study/build-your-own-x/current/ISSUE_TEMPLATE.md) | 마크다운 | 업스트림 이슈 제출 템플릿 | GitHub 이슈 작성 규격 안내 | 업스트림 기여자 | 정형화된 이슈 본문 |
| [`current/.gitattributes`](file:///Users/coralstay/githubs/opensource/to-study/build-your-own-x/current/.gitattributes) | 설정 | Git 줄바꿈/파일 속성 정의 | 체크아웃 시 파일 정규화 규칙 적용 | Git 체크아웃/커밋 | 정규화된 텍스트/바이너리 파일 |
| [`current/codecrafters-banner.png`](file:///Users/coralstay/githubs/opensource/to-study/build-your-own-x/current/codecrafters-banner.png) | 이미지 | README 상단 배너 자산 | 저장소 문서 헤더 시각 요소 표시 | Markdown 렌더링 | 배너 이미지 표시 |

#### 2) [`Pro-Spring-7`](file:///Users/coralstay/githubs/opensource/to-study/Pro-Spring-7) (`Apress/Pro-Spring-7`)
- **원격 / 브랜치 / 커밋**: `https://github.com/Apress/Pro-Spring-7.git` · `current -> main` · `upstream` HEAD `83b7ad0` (*Merge pull request #1 from Apress/oct-upgrade*)
- **번들**: `bundles/main.bundle` (`3,384,391 B` / `3.23 MiB`)
- **역할**: *Pro Spring 7* (Apress, 2026) 공식 동반 예제 소스 모음 (`freeride/handcrafted-java`의 Spring 7 학습 레퍼런스; 요구 환경: JDK 26, Gradle 9.4.1, Podman, Chapter 19 Native용 Docker)

| 경로 (`to-study/Pro-Spring-7/`) | 유형 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :---: | :--- | :--- | :--- | :--- |
| [`upstream/`](file:///Users/coralstay/githubs/opensource/to-study/Pro-Spring-7/upstream) | 디렉터리 (Git) | 업스트림 원본 클론 | 원격 최신화 및 번들 생성 원천 | `Apress/Pro-Spring-7` 원격 | `bundles/main.bundle` 생성 원천 |
| [`bundles/main.bundle`](file:///Users/coralstay/githubs/opensource/to-study/Pro-Spring-7/bundles/main.bundle) | Git Bundle (3.38 MB) | 오프라인 버전 스냅샷 아카이브 | 네트워크 없이 `main/` 워크트리 재현 | `git bundle create` | 재현 가능한 `main/` Git 체크아웃 |
| [`current`](file:///Users/coralstay/githubs/opensource/to-study/Pro-Spring-7/current) | 심링크 (`-> main`) | 기본 학습 브랜치 진입점 | `main/` 워크트리로 투명 역참조 | 디렉터리 접근 | `main/` 콘텐츠 |
| [`current/README.adoc`](file:///Users/coralstay/githubs/opensource/to-study/Pro-Spring-7/current/README.adoc) | AsciiDoc (61줄) | 도서 코드 빌드·실행 환경 가이드 | JDK 26·Gradle 9.4.1·Podman(및 Ch.19 Docker)·Testcontainers 주의사항 및 `gradle wrapper` 안내 | 개발자 열람 | 환경 구성 및 빌드 절차 안내 |
| [`current/Errata.adoc`](file:///Users/coralstay/githubs/opensource/to-study/Pro-Spring-7/current/Errata.adoc) | AsciiDoc | 도서 정오표 | 출판본 오탈자·수정 내역 문서화 | 학습자 대조 | 책 본문 오류 보정 정보 |
| [`current/Contributing.adoc`](file:///Users/coralstay/githubs/opensource/to-study/Pro-Spring-7/current/Contributing.adoc) | AsciiDoc | 기여 가이드 | 업스트림 PR/이슈 작성 규칙 안내 | 기여자 열람 | 기여 절차 기준 |
| [`current/979-8-8688-2591-0.png`](file:///Users/coralstay/githubs/opensource/to-study/Pro-Spring-7/current/979-8-8688-2591-0.png) | 이미지 | 도서 표지 이미지 | `README.adoc`에 임베드되는 표지 그래픽 | AsciiDoc 렌더러 | 표지 렌더링 |
| [`current/build.sh`](file:///Users/coralstay/githubs/opensource/to-study/Pro-Spring-7/current/build.sh) | POSIX sh (15줄) | 전체 멀티프로젝트 일괄 빌드 스크립트 | `pro-spring-7-boot`와 `pro-spring-7-classic`에 순차 `pushd` 후 기본 `gradle` 태스크(`clean`, `build`) 실행 *(Read-Only 환경에서는 미실행)* | 로컬 JDK 26 + Gradle 9.4.1 + Podman | 두 트랙 전체 빌드/테스트 산출물 |
| [`current/pro-spring-7-boot/`](file:///Users/coralstay/githubs/opensource/to-study/Pro-Spring-7/current/pro-spring-7-boot) | 디렉터리 (33항목) | Spring Boot 기반 챕터별 실습 프로젝트 모음 | `chapter00`~`chapter18`, `chapter09/10-mongo`, `chapter10-r2dbc`, `chapter13-reactive`, `chapter17-{artemis,kafka,letters}`, `chapter19-{ai,graphql,kotlin,modulith,native}` 및 Gradle 설정(`build.gradle.kts`, `settings.gradle.kts`, `gradle.properties`, `.sdkmanrc`) 구성 | 각 챕터 Java/Kotlin 소스 및 Gradle 빌드 | Spring Boot 챕터별 실행 앱·테스트 결과 |
| [`current/pro-spring-7-classic/`](file:///Users/coralstay/githubs/opensource/to-study/Pro-Spring-7/current/pro-spring-7-classic) | 디렉터리 (26항목) | Classic Spring Framework 기반 챕터별 실습 모음 | `chapter01`~`chapter18`(+ `chapter06-jooq`, `chapter09/10-mongo`, `chapter10-r2dbc`, `chapter13-fct`) 및 Gradle 설정으로 Boot 없는 순수 Spring IoC/AOP/JDBC/Web MVC 예제 구성 | 각 챕터 Java 소스 및 Gradle 빌드 | Classic Spring 챕터별 실행 앱·테스트 결과 |
| [`current/.gitattributes`](file:///Users/coralstay/githubs/opensource/to-study/Pro-Spring-7/current/.gitattributes) · [`.gitignore`](file:///Users/coralstay/githubs/opensource/to-study/Pro-Spring-7/current/.gitignore) | Git 설정 | 파일 속성 및 빌드 부산물 무시 규칙 | 체크아웃 정규화 및 Gradle/IDE 부산물 추적 제외 | Git 작업 | 청결한 워킹 트리 유지 |

---

## 5. 정합성 점검 및 특이사항 요약

실측 전수 조사(`2026-11-22`)에서 확인된 주요 정합성 이슈와 **`2026-11-26` 사용자 명시 요청에 따른 조치 결과**는 아래와 같습니다.

1. **깨진 심링크 (Broken Symlink) — `bin/` 0건, `opensource/in-use/` 1건 → ✅ 해결 완료 (`2026-11-26`)**
   - [`~/githubs/bin/`](file:///Users/coralstay/githubs/bin): 55개 심링크 **전부 정상 (깨진 링크 0건)**.
   - `~/githubs/opensource/in-use/Backlog.md/v1.55.3/dist/dist -> ../upstream/dist` 깨진 중복 심링크를 제거해 `opensource/in-use/`도 **깨진 링크 0건**으로 정리 (`bin/backlog` 정상 동작 확인).
2. **실행 권한(`+x`) 누락 — `bin/` 타겟 2건 → ✅ 해결 완료 (`2026-11-26`)**
   - [`~/githubs/bin/build-diagrams`](file:///Users/coralstay/githubs/bin/build-diagrams) → [`coralstay-software-factory/design/build-diagrams.py`](file:///Users/coralstay/githubs/coralstay-software-factory/design/build-diagrams.py): `mode 0644` → **`0755`** (`build-diagrams --help` 정상 통과).
   - [`~/githubs/bin/work-order`](file:///Users/coralstay/githubs/bin/work-order) → [`coralstay-software-factory/components/claude-code-agile-hooks/scripts/work_order.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/scripts/work_order.py): `mode 0644` → **`0755`** (`work-order --help` 정상 통과).
3. **오픈소스 업스트림 최신화 및 Homebrew 바이너리 갱신 → ✅ `fetch/pull` 및 `brew upgrade` 완료 (`2026-11-26`)**
   - `upstream/` 5개 저장소 `fetch --tags --prune` + `pull --ff-only` 완료: `Backlog.md`(`3a296c0f`→`92be610a`, 최신 태그 `v1.57.4`), `docker-compose`(`ed976f1`→`78bad178b`, 최신 태그 `v5.8.0`), `infracost`(`98c9711`→`aa717670`, 최신 태그 `v0.10.51`), `build-your-own-x`(`aa17439`→`94e4be4`), `Pro-Spring-7`(`83b7ad0`→`e34aba3`).
   - Homebrew 업그레이드: `docker-compose` `5.5.0` → **`5.8.0`**, `infracost` `2.16.2` → **`2.21.0`**. *(참고: `.tool-versions` 핀 태그 자체는 유지 중이며, 번들 갱신 시 `dev-toolchain sync` 실행 필요)*
4. **`.github-profile/README.md` 문서 드리프트 → ✅ 반영 완료 (`2026-11-26`, 미커밋 워킹 트리)**
   - `bin/` `55종`, `dev-tools/source-header`(`Public`), `krayctl`, `omnivim-ai`, `freeride/handcrafted-python`(`Private`) + 7개 스캐폴딩 트랙, `troubleshooting`(`Public`) 반영 완료 (Private 전용 `upkeep`은 공개 프로필에서 의도적 제외).
5. **`~/central-docs` 통합 확장, L0~L4 프롬프트 계층화 및 `launchd` 자동화 완료 (`2026-11-29`, 커밋 `bdc578a`)**
   - `central-docs-collector.py`에 `~/.codex`(SQLite + sessions + skills), `~/.cursor`(agents + skills + rules + transcripts), `~/.gemini/config/rules/`, `.github-profile`, `workspace/*.tsv`, 22개 Git 저장소 커밋 이력(`GIT_LOG.md`), **L0~L4 프롬프트·컨텍스트 5계층(`by-repo/*/00-L0..04-L4`, `PROMPT_HIERARCHY.md`)**, **Append-only 프롬프트 영구 보존**, **누락 감사(`COVERAGE_AUDIT.md`)**, **로컬 Git 자동 스냅샷(`--git-snapshot`)** 및 **macOS `launchd` (`~/Library/LaunchAgents/com.coralstay.central-docs.plist`, 3시간 주기 + 로그인 1회)** 등록을 완료했습니다.
