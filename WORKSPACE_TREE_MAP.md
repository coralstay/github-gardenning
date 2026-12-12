# `~/githubs` · `~/github-gardenning` · `~/central-docs` 통합 트리·역할·입출력·CLI 지도 (Single Master Atlas)

- **작성/통합일**: `2026-11-26` *(실측 기준일: `2026-11-22`, 링크·최신 반영 검증: `2026-11-26`)*
- **상위 인덱스**: [`README.md`](./README.md)
- **원본 분할 맵 (도메인별 편집용 SSOT)**: [`maps/00` ~ `maps/06`](./maps/)
- **조사 원칙**: [`~/githubs`](file:///Users/coralstay/githubs) 및 [`~/central-docs`](file:///Users/coralstay/central-docs) 100% 읽기 전용(Read-Only) 전수 실측. 최하단 말단 파일까지의 `tree` 구조와 모든 디렉터리·말단 파일의 **역할 · 동작 · 입력(In) · 출력(Out)** 및 **전체 CLI 도구 사용법**을 하나의 통합 지도로 엮었습니다.

---

## 통합 목차 (7개 파트 · 원본 합계 6,968줄)

| 파트 | 영역 | 원본 분할 파일 | 줄 수 |
| :-: | :--- | :--- | --: |
| **Part 00** | 워크스페이스 토폴로지 · 공용 인프라 (`bin/` 55종 · `opensource/` 48종 · `central-docs` · `github-gardenning`) | [`maps/00-workspace-and-infra.md`](./maps/00-workspace-and-infra.md) | 594 |
| **Part 01** | `coralstay-software-factory` (Sigkill Foundry 4개 저장소) | [`maps/01-coralstay-software-factory.md`](./maps/01-coralstay-software-factory.md) | 1,154 |
| **Part 02** | `dev-tools` (개발 인프라 · 커널 관측 · 생산성 도구 5개 저장소) | [`maps/02-dev-tools.md`](./maps/02-dev-tools.md) | 699 |
| **Part 03** | `freeride` 플랫폼 루트 · `doctree` 엔진 · 7개 스캐폴딩 트랙 | [`maps/03-freeride-platform-and-doctree.md`](./maps/03-freeride-platform-and-doctree.md) | 736 |
| **Part 04** | `freeride` 수련 저장소 6종 (Kata Repositories) | [`maps/04-freeride-kata-repos.md`](./maps/04-freeride-kata-repos.md) | 1,093 |
| **Part 05** | `toy-project` · `upkeep` · `troubleshooting` (3개 저장소) | [`maps/05-toy-project-ops-and-troubleshooting.md`](./maps/05-toy-project-ops-and-troubleshooting.md) | 1,638 |
| **Part 06** | 전체 CLI 도구 통합 사용 설명서 (`~/githubs/bin/` 55종 + 저장소별 CLI 전수) | [`maps/06-cli-tools-reference.md`](./maps/06-cli-tools-reference.md) | 1,054 |

---

## 최상위 워크스페이스 전체 조감도 (`tree` 1~2 Depth 요약)

```text
~/
├── githubs/                                        # [Read-Only] 메인 코드·인프라·수련 워크스페이스 (21개 직접 Git 레포 + 7개 스캐폴딩 + bin 55종 + opensource 48종)
│   ├── README.md -> .github-profile/README.md      # GitHub 프로필 대문 심링크
│   ├── .github-profile/                            # [Git] coralstay 프로필 저장소 (Part 00)
│   ├── bin/                                        # 통합 실행 CLI 심링크 55종: 자체 16종 + 오픈소스 39종 (Part 00, Part 06)
│   ├── coralstay-software-factory/                 # [Git] Sigkill Foundry 상위 SDD 설계 저장소 (Part 01)
│   │   └── components/
│   │       ├── agent-orchestrator/                 # [Git] Java 25 역할 에이전트 프로세스 오케스트레이터
│   │       ├── claude-code-agile-hooks/            # [Git] Claude Code 39종 규율·보안·관측 훅
│   │       └── coding-agent-git-commit-tool/       # [Git] 코딩 에이전트 커밋 포맷·트레일러 검증 훅
│   ├── dev-tools/                                  # 개발 인프라·커널 관측·생산성 도구군 (Part 02)
│   │   ├── central-docs-collector/                 # [Git] 문서·글로벌 AI 프롬프트 평탄 수집/검색 CLI
│   │   ├── dev-toolchain/                          # [Git] 2계층 .tool-versions (언어 8 + @oss 48) SSOT 매니저
│   │   ├── ebpf-wire-to-code-tracer/               # [Git] 7계층 eBPF 커널 트레이서 (`kray`/`krayctl`)
│   │   ├── omnivim/                                # [Git] 크로스 IDE 키바인딩 SSOT + Practical Vim 144 드릴
│   │   └── source-header/                          # [Git] 소스 파일 YAML 프론트매터 린트·초기화 CLI
│   ├── ebpf-wire-to-code-tracer -> dev-tools/...   # 하위 호환 상대 심링크 (Part 00, Part 02)
│   ├── freeride/                                   # [Git] F.R.E.E.-R.I.D.E. 연합 루트 + layout.yaml (Part 03, Part 04)
│   │   ├── dev-toolchain -> ../dev-tools/...       # 툴체인 SSOT 심링크
│   │   ├── doctree/                                # [Git] 도서 대장·3-Way 동기화·보안감사·OCR/VLM/IR CLI (Part 03)
│   │   ├── handcrafted-cpp/                        # [Git] C/C++·Linux·알고리즘 수련 (추적 56 / 로컬 84,506) (Part 04)
│   │   ├── handcrafted-python/                     # [Git] Python·AI/ML 수련 18,179카타 (추적 340 / 로컬 302,574) (Part 04)
│   │   ├── handcrafted-java/                       # [Git] Java 25 JLS Ch.01~19 실습 (105파일) (Part 04)
│   │   ├── databases/                              # [Git] 7대 DBMS·18권 SQL/튜닝 실습 (Part 04)
│   │   ├── devOps-LifeCycle/                       # [Git] Terraform 36모듈·30시나리오·66 TLA+·OPA (Part 04)
│   │   ├── coding-style-refactoring-principles/    # [Git] SW공학 9대 명저 + 리팩터링 카타 509종 (Part 04)
│   │   └── {handcrafted-ts, architecture, business, learning, math, real-estate, research}/  # 비-Git 스캐폴딩 7트랙 (Part 03)
│   ├── opensource/                                 # 포크 없는 Git Bundle 오픈소스 48종: in-use(46) + to-study(2) (Part 00)
│   ├── toy-project/
│   │   └── react-next-spring-postgresql-terraform-aws/  # [Git] 풀스택·AWS Terraform·Rocky VM·k3d·SonarQube 모노레포 (Part 05)
│   ├── upkeep/                                     # [Git, Private] 신원·키·재초기화·보관 이전·마찰 운영 허브 (Part 05)
│   └── troubleshooting/                            # [Git] 실전 장애 근본원인·재현 아카이브 (#1 Secretive short read) (Part 05)
├── github-gardenning/                              # [Read/Write] 아키텍처 사유·분석·시각화·통합 지도 공간 (현재 위치, Part 00)
└── central-docs/                                   # [Read-Only] central-docs-collector 평탄 아카이브 2,371파일 + 프롬프트 4,059건 (Part 00)
```

---


<!-- BEGIN PART 00: maps/00-workspace-and-infra.md -->

## 00. 워크스페이스 토폴로지 · 공용 인프라(bin / opensource / central-docs) 구조 및 파일 역할 맵

- **작성일**: `2026-11-22`
- **상위 인덱스**: [`../README.md`](./README.md) ([`~/github-gardenning/README.md`](file:///Users/coralstay/github-gardenning/README.md))
- **대상 경로 (Read-Only / 분석 기준)**:
  - [`~/githubs`](file:///Users/coralstay/githubs) *(100% Read-Only)*
  - [`~/central-docs`](file:///Users/coralstay/central-docs) *(100% Read-Only)*
  - [`~/github-gardenning`](file:///Users/coralstay/github-gardenning) *(Read/Write 아키텍처 사유·지도 보관실)*
- **전역 런타임·오픈소스 SSOT**: [`~/.tool-versions`](file:///Users/coralstay/.tool-versions) → [`dev-tools/dev-toolchain/.tool-versions`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/.tool-versions) *(언어 런타임 8종 + `@oss` 오픈소스 48종)*

---

### 목차

1. [전체 워크스페이스 3대 형제 구조 (`~/githubs` · `~/github-gardenning` · `~/central-docs`)](#1-전체-워크스페이스-3대-형제-구조)
2. [`~/githubs/.github-profile` 구조 및 현실 워크스페이스 대조](#2-githubsgithub-profile-구조-및-현실-워크스페이스-대조)
3. [`~/githubs/bin/` 통합 CLI 55종 전수 구조 및 역할·입출력 맵](#3-githubsbin-통합-cli-55종-전수-구조-및-역할입출력-맵)
4. [`~/githubs/opensource/` 48종 (`in-use` 46종 + `to-study` 2종) 전수 구조 및 역할·입출력 맵](#4-githubsopensource-48종-전수-구조-및-역할입출력-맵)
5. [정합성 점검 및 특이사항 요약](#5-정합성-점검-및-특이사항-요약)

---

### 1. 전체 워크스페이스 3대 형제 구조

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

#### 1-1. `~/githubs` 최상위 디렉터리·심링크·숨김항목 역할·동작·입출력 맵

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

#### 1-2. `~/github-gardenning` 구조 및 말단 파일 전수 역할·동작·입출력 맵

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

#### 1-3. `~/central-docs` 구조, 평탄화 + 저장소별(`by-repo/`) 규칙 및 정확한 집계

[`~/central-docs`](file:///Users/coralstay/central-docs)는 [`central-docs-collector.py`](file:///Users/coralstay/githubs/dev-tools/central-docs-collector/central-docs-collector.py)가 `~/githubs`, 형제 폴더 `~/github-gardenning`, 그리고 4대 글로벌 AI 경로(`~/.claude`, `~/.gemini`, `~/.codex`, `~/.cursor`)를 스캔해 **루트 평탄(flat) 사본**과 <strong>저장소별 구조화 디렉터리(`by-repo/<저장소>/`)</strong>를 동시에 생성하는 중앙 아카이브입니다.

- **최종 갱신 시각 (`MANIFEST.json` 기준)**: `2026-11-29T19:26:10.652432`
- **총 수집 파일 수 (`MANIFEST.json`)**: **2,920개** (마크다운 `.md` **2,500개** + 비-MD 설정·스크립트·형식명세·로그 **420개**) + 메타 인덱스 3종(`INDEX.md`, `DECISIONS_INDEX.md`, `MANIFEST.json`)
- **저장소별 정리 디렉터리 (`by-repo/`)**: **32개** 버킷 (`_global`, `githubs`, `github-gardenning`, `coralstay-software-factory/*`, `dev-tools/*`, `freeride/*`, `toy-project/*`, `troubleshooting`, `upkeep`) — 구(舊) 프로젝트명(`gdrive-book-markdown-pipeline`, `pdf-to-markdown`, `langtoolchain`, `stoneCpp`, `jls` 등)도 현재 정규 저장소에 자동 귀속
- **핵심 결정·메모리·플랜·마찰·전역규칙 집계 (`DECISIONS_INDEX.md`)**: **469개**
- **전수 추출된 고유 프롬프트 수**: **4,495건** (Claude Code **3,120건** + Antigravity **1,350건** + Codex **21건** + Cursor **4건**)

##### 평탄화 파일명 및 `by-repo/` 생성 규칙 (`build_flat_filename`, `write_by_repo_structure_and_decisions_index`)
1. **기본 포맷**: `{category}__{origin_slug}` (디렉터리 구분자 `/`를 이중 언더바 `__`로 치환, 공백은 `_`로 치환, macOS NFD→NFC 정규화).
   - 워크스페이스 파일 예: `decision__coralstay-software-factory__backlog__config.yml` (`{category}__{project}__{rel_path}`)
   - 글로벌 AI 경로 정규화: `.claude/` → `claude/`, `.gemini/` → `gemini/`, `.codex/` → `codex/`, `.cursor/` → `cursor/` 치환 (예: `agent__gemini__config__rules__coralstay-repo-ownership.md`).
2. **UUID / 동기화 버킷 디렉터리 축약**: 디렉터리명 부분이 36자 표준 UUID 또는 73자 synced 버킷(`-` 8개 + `_` 포함)이면 앞 **8자리**로 축약해 가독성 유지.
3. **macOS APFS 255B 파일명 제한 대응 (`MAX_FLAT_FILENAME_BYTES = 240`)**: UTF-8 기준 240바이트를 초과하면 원본 `"{origin_scope}:{nfc_rel_path}"`의 SHA-1 앞 8자리를 추출해 끝부분을 잘라내고 `~{sha1[:8]}{ext}` 접미사를 자동 부착 (예: `decision__...~cf8f1274.md`).
4. **프롬프트·메모리 통합 추출 아카이브**: `prompt__EXTRACTED__<NAME>.{md|jsonl}` 5종 + `decision__EXTRACTED__CODEX_MEMORIES_GOALS.md` 1종 고정 파일명 생성.
5. **저장소별 트리 (`by-repo/<저장소>/`)**: 각 저장소 폴더 아래 `REPO_SUMMARY.md`, `decisions/`(ADR·메모리·플랜·전역규칙·마찰·초안), `tasks/`(백로그 태스크), `prompts/PROMPTS.md`(해당 저장소 전체 도구 통합 프롬프트), `agent/`, `skill/`, `design/`, `ops-sec/`로 깔끔히 분리 배치.

##### 핵심 메타 파일 및 통합 추출 아카이브 6종 역할·동작·입출력 맵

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

##### 6대 카테고리별 정확한 파일 수 집계 및 역할·동작·입출력 (`2026-11-29` `MANIFEST.json` 기준)

| 카테고리 접두사 | 파일 수 | 비중 | 주요 세부 분류 (`subcategory`) | 대표 실물 말단 파일 예시 | 역할 · 동작 · 입력(In) → 출력(Out) |
| :--- | ---: | ---: | :--- | :--- | :--- |
| `decision__` | **1,495** | 51.2% | `backlog-task`, `backlog-decision`, `backlog-draft`, `backlog-milestone`, `architecture-decision`, `codex-memories-goals` 등 | `decision__coralstay-software-factory__backlog__config.yml`, `decision__EXTRACTED__CODEX_MEMORIES_GOALS.md` | **역할**: 확정된 아키텍처·정책 결정 및 백로그 태스크·시행착오·Codex 메모리/목표 보관 · **In**: `backlog/**/*.md`, ADR `.md`, `~/.codex/*.sqlite` · **Out**: `decision__<slug>` 사본 + `by-repo/*/decisions/`·`tasks/` |
| `design__` | **826** | 28.3% | `formal-spec`, `design-doc`, `project-readme`, `workspace-doc`, `backlog-doc`, `engineering-tip`, `architecture-doc`, `design-diagram-spec`, `impl-convention` | `design__github-gardenning__WORKSPACE_TREE_MAP.md`, `design__coralstay-software-factory__README.md` | **역할**: SDD 설계서, TLA+ 형식 명세(`.tla`/`.cfg`), 다이어그램 원본(`.dot`/`.gv`/`.mmd`), README·사유 노트·워크스페이스 지도 보관 · **In**: `design/`, `README.md`, `github-gardenning/**/*.md` · **Out**: `design__<slug>` 사본 + `by-repo/*/design/` |
| `agent__` | **294** | 10.1% | `claude-project-memory`, `antigravity-brain-artifact`, `antigravity-brain-meta`, `antigravity-global-rule`, `claude-plan`, `agent-config`, `agent-doc`, `cursor-agent` 등 | `agent__claude__CLAUDE.md`, `agent__gemini__config__rules__coralstay-repo-ownership.md` | **역할**: Claude 메모리/플랜/지침, Antigravity 브레인·전역 규칙(`~/.gemini/config/rules/`), Cursor 에이전트/규칙, 프로젝트 에이전트 설정 통합 보관 · **Out**: `agent__<slug>` 사본 + `by-repo/*/decisions/`·`agent/` |
| `skill__` | **166** | 5.7% | `global-claude-hook`, `project-hook`, `global-claude-skill`, `global-codex-skill`, `global-cursor-skill`, `claude-command`, `agent-skill` | `skill__codex__skills__...`, `skill__cursor__skills-cursor__...` | **역할**: Claude·Codex·Cursor 및 프로젝트별 에이전트 스킬(`SKILL.md`), 슬래시 커맨드, Git/에이전트 훅 스크립트 보관 · **Out**: `skill__<slug>` 사본 + `by-repo/*/skill/` |
| `ops-sec__` | **86** | 2.9% | `ops-config`, `hook-pipeline-log`, `ci-workflow`, `security-policy`, `collector-script` | `ops-sec__coralstay-software-factory__components__agent-orchestrator__.tool-versions` | **역할**: CI/CD 워크플로, `.tool-versions`, OPA/Rego·보안 정책, 훅 실행 파이프라인 로그 중앙 보관 · **Out**: `ops-sec__<slug>` 사본 + `by-repo/*/ops-sec/` |
| `prompt__` | **53** | 1.8% | `daily-standup-log`, `extracted-*` 5종, `antigravity-prompt-*`, `claude-prompt-history`, `codex-session-index` | `prompt__EXTRACTED__ALL_PROMPTS_TIMELINE.md`, `prompt__EXTRACTED__CODEX_CURSOR_PROMPTS.md` | **역할**: 일일 스탠드업, 프롬프트 명세·히스토리 및 4대 AI 도구 전수 추출 통합 아카이브 보관 · **Out**: `prompt__<slug>` + `prompt__EXTRACTED__*` 5종 + `by-repo/*/prompts/PROMPTS.md` |
| **합계** | **2,920** | **100%** | *(+ 메타 파일 `INDEX.md`, `DECISIONS_INDEX.md`, `MANIFEST.json` 3개 + `by-repo/` 32개 버킷)* | — | — |

##### `origin_scope`별 · 확장자별 · 상위 프로젝트별 분포 (`MANIFEST.json` 기준)
- **`origin_scope` (4개 영역, 합계 2,369개)**: `workspace` **2,009개** / `global-claude` **312개** / `global-antigravity` **44개** / `extracted-prompts` **4개**
- **확장자 분포 (16종, 합계 2,369개)**: `.md` **1,971**, `.py` **83**, `.json` **74**, `.cfg` **66**, `.tla` **66**, `.yml` **30**, 확장자 없음(`.tool-versions`·`prepare-commit-msg` 등) **23**, `.yaml` **18**, `.dot` **15**, `.jsonl` **9**, `.gv` **4**, `.toml` **4**, `.example` **2**, `.rego` **2**, `.mmd` **1**, `.hcl` **1**
- **상위 10개 출처/프로젝트 (전체 33개 중)**: `freeride/devOps-LifeCycle`(**699**), `dev-tools/dev-toolchain`(**337**), `global-claude`(**312**), `coralstay-software-factory/coding-agent-git-commit-tool`(**269**), `coralstay-software-factory/claude-code-agile-hooks`(**191**), `toy-project/react-next-spring-postgresql-terraform-aws`(**134**), `coralstay-software-factory/agent-orchestrator`(**89**), `coralstay-software-factory`(**61**), `global-antigravity-cli`(**43**), `dev-tools/source-header`(**41**) — `github-gardenning`은 **3개**(`README.md`, 10-30 노트, 11-06 노트) 수집됨.

---

### 2. `~/githubs/.github-profile` 구조 및 현실 워크스페이스 대조

[`~/githubs/.github-profile`](file:///Users/coralstay/githubs/.github-profile)는 GitHub 프로필 저장소(`git@github.com:coralstay/coralstay.git`)의 로컬 클론이며, 루트 [`~/githubs/README.md`](file:///Users/coralstay/githubs/README.md)가 이 폴더의 `README.md`를 심볼릭 링크로 직접 참조합니다.

```text
~/githubs/.github-profile/
├── .git/        # 원격 origin: git@github.com:coralstay/coralstay.git (HEAD: 86b835d "chore: initial commit", clean)
├── LICENSE      # (34,523 B, Nov 01) GNU Affero General Public License v3.0 (AGPL-3.0) 전문
└── README.md    # (8,262 B, 102줄, Oct 30) 4-Domain 아키텍처·저장소 표·2-Tier .tool-versions/Git Bundle 개요
```

#### 2-1. 말단 파일 역할·동작·입출력 맵

| 경로 | 유형 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :---: | :--- | :--- | :--- | :--- |
| [`~/githubs/.github-profile/.git/`](file:///Users/coralstay/githubs/.github-profile/.git) | 디렉터리 | GitHub 프로필 저장소 Git 메타데이터 | `coralstay/coralstay` 원격과 버전 동기화 (`86b835d` 단일 커밋, 워킹 트리 클린) | `git` 명령어 | 커밋 이력·원격 브랜치 상태 |
| [`~/githubs/.github-profile/LICENSE`](file:///Users/coralstay/githubs/.github-profile/LICENSE) | 텍스트 (34,523 B) | 저장소 법적 라이선스 전문 | GNU AGPL-3.0 (2007-11-19) 라이선스 조항 명시 | 라이선스 열람/감사 도구 | 법적 사용·배포·수정 소스 공개 의무 기준 |
| [`~/githubs/.github-profile/README.md`](file:///Users/coralstay/githubs/.github-profile/README.md) | 마크다운 (8,262 B) | GitHub 프로필 메인 겸 `~/githubs/README.md` 원본 | 4대 도메인(`coralstay-software-factory`, `dev-tools`, `freeride`, `toy-project`) + `opensource/` 아키텍처, 주요 CLI 및 2계층 `.tool-versions` 사용법 안내 | 수동 마크다운 편집 | GitHub `github.com/coralstay` 랜딩 페이지, 로컬 `~/githubs/README.md` 심링크 대상 |

#### 2-2. `.github-profile/README.md` vs 실제 현재 워크스페이스 차이·누락 메모

`README.md`의 최종 수정일이 <strong>`2026-10-30`</strong>이므로, 그 이후(10월 31일~11월 22일) 추가·개편된 아래 항목들이 반영되지 않은 상태입니다.

| 구분 | `README.md` 기재 내용 (`2026-10-30`) | 실제 현재 `~/githubs` 상태 (`2026-11-22`) | 차이 · 누락 요약 |
| :--- | :--- | :--- | :--- |
| **`bin/` 명령어 수** | `통합 실행 명령어 (53종)` | **55종** | `source-header`(10/31), `krayctl`(11/17) 추가분 +2종 미반영; 또한 `dev-tools` 표의 `omnivim` 행에 `omnivim-ai` 미기재 |
| **최상위 디렉터리** | 4개 도메인 + `bin/` + `opensource/` (6개만 표시) | 총 **13개** 최상위 항목 | **`troubleshooting/`**, **`upkeep/`**, **`.github-profile/`**, **`ebpf-wire-to-code-tracer` 심링크**, `.ruff_cache/` 미기재 |
| **`dev-tools/` 저장소** | 4개 (`dev-toolchain`, `ebpf-wire-to-code-tracer`, `omnivim`, `central-docs-collector`) | **5개** (+ `source-header`) | **`dev-tools/source-header`** 저장소와 `source-header` CLI 전체 누락; `ebpf-wire-to-code-tracer` CLI가 `—`로 적혀 있으나 실제로는 **`krayctl`** 존재 |
| **`freeride/` 구성** | 7개 저장소 기재 (`freeride`, `doctree`, `handcrafted-cpp`, `handcrafted-java`, `databases`, `devOps-LifeCycle`, `coding-style-refactoring-principles`) | 독립 Git 저장소 **8개** + 비-Git 트랙 **7개** + `dev-toolchain` 심링크 | **`freeride/handcrafted-python`** 독립 Git 저장소 누락; `architecture/`, `business/`, `handcrafted-ts/`, `learning/`, `math/`, `real-estate/`, `research/` 트랙 디렉터리 및 `dev-toolchain -> ../dev-tools/dev-toolchain` 미명시 |
| **커밋 이력** | 프로필 저장소 `86b835d` | 10/31 일괄 라이선스/재초기화 이후 11월 변경 누적 | 11월 추가 산출물(`troubleshooting`, `upkeep`, `krayctl`, `maps/`)을 프로필에 반영할 필요 있음 |

---

### 3. `~/githubs/bin/` 통합 CLI 55종 전수 구조 및 역할·입출력 맵

[`~/githubs/bin/`](file:///Users/coralstay/githubs/bin)은 워크스페이스 전역 `PATH`에 등록되는 단일 명령어 진입점입니다.

#### 3-1. 요약 통계 (전수 실측)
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

#### 3-2. `~/githubs/bin/` 55종 말단 `tree` (심링크 타겟 전수)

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

#### 3-3. `~/githubs/bin/` 55종 전수 상세 표 (타입 · 타겟 · 상태 · 역할 · 동작 · 입력 · 출력)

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

### 4. `~/githubs/opensource/` 48종 전수 구조 및 역할·입출력 맵

[`~/githubs/opensource/`](file:///Users/coralstay/githubs/opensource)는 외부 오픈소스를 포크 없이 **2계층 `.tool-versions` + Git Bundle** 방식으로 관리하는 영역입니다.

#### 4-1. 2계층 `.tool-versions` SSOT 및 표준 디렉터리 레이아웃

- **1계층 (Global SSOT)**: [`~/.tool-versions`](file:///Users/coralstay/.tool-versions) → [`~/githubs/dev-tools/dev-toolchain/.tool-versions`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/.tool-versions)
  - **언어 런타임 8종 (`asdf`)**: `nodejs lts`, `pnpm 10.33.0`, `java temurin-25.0.2+10.0.LTS`, `gradle 9.4.1`, `python 3.12.13`, `uv 0.12.9`, `rust 1.94.0`, `golang 1.26.1`
  - **오픈소스 48종 (`# @oss`)**: `in-use/` **46종**(`core` 20 + `sh` 6 + `python` 3 + `cpp` 4 + `infra` 13) + `to-study/` **2종**(`study` 2) = **총 48종** (`.tool-versions`와 디스크 100% 1:1 일치)
- **2계층 (Project Local Override)**: `<project>/.tool-versions`에 `# @oss <domain> <name> <ref>`를 선언하면 `dev-toolchain sync`가 `<project>/.opensource/<name>` → `~/githubs/opensource/in-use/<name>/<ref>` 심링크를 자동 생성
- **번들 아카이브 총 용량**: `in-use/` 46개 번들 합계 **324.3 MiB** (`340,002,271 B`), `to-study/` 2개 번들 합계 **4.3 MiB** (`4,498,772 B`)

##### 표준 내부 패턴 및 `opensource/` 전체 `tree`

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

#### 4-2. `opensource/in-use/` 46종 전수 상세 표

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

#### 4-3. `opensource/to-study/` 2개 저장소 구조 및 말단 역할·동작·입출력 맵

[`~/githubs/opensource/to-study/`](file:///Users/coralstay/githubs/opensource/to-study)는 실행 도구 배포가 아닌 **학습·원서 실습 참조용** 오픈소스 2종을 동일한 `upstream/` + `bundles/` + `<branch>/` + `current` 규격으로 오프라인 보관하는 공간입니다.

##### 1) [`build-your-own-x`](file:///Users/coralstay/githubs/opensource/to-study/build-your-own-x) (`codecrafters-io/build-your-own-x`)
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

##### 2) [`Pro-Spring-7`](file:///Users/coralstay/githubs/opensource/to-study/Pro-Spring-7) (`Apress/Pro-Spring-7`)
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

### 5. 정합성 점검 및 특이사항 요약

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

---


<!-- BEGIN PART 01: maps/01-coralstay-software-factory.md -->

## 01. coralstay-software-factory (Sigkill Foundry) 구조 및 파일 역할 맵

- **작성일**: `2026-11-22`
- **상위 인덱스**: [`../README.md`](./README.md)
- **대상 저장소 (100% Read-Only)**:
  1. [`~/githubs/coralstay-software-factory`](file:///Users/coralstay/githubs/coralstay-software-factory) *(상위 설계 저장소)*
  2. [`~/githubs/coralstay-software-factory/components/claude-code-agile-hooks`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks) *(규율·게이트·관측 레이어)*
  3. [`~/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool) *(커밋 포맷·귀속 트레일러 레이어)*
  4. [`~/githubs/coralstay-software-factory/components/agent-orchestrator`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator) *(JVM 역할 에이전트 오케스트레이터)*
- **조사 원칙**: 모든 디렉터리 트리·말단 파일의 역할·동작·입력·출력은 실제 소스 코드·문서·Git 메타데이터를 읽기 전용으로 직접 확인해 작성했습니다(추정 없음). 트리에서는 `.git`, `.gradle`, `build`, `__pycache__`, `.pytest_cache`, `.ruff_cache`, `.venv`, `.DS_Store`, `.opensource` 내부 업스트림 파일만 제외하고 모든 실물 디렉터리와 말단 파일을 100% 전수 반영했습니다.

---

### 1. 4개 저장소 관계도 및 종합 요약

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

#### 4개 저장소 메타데이터 요약

| 저장소 | 원격 (`origin`) | 브랜치 / 최신 커밋 (총 커밋) | 주 언어·스택 | 핵심 역할 | 핵심 파일 수 | 연결 `~/githubs/bin/*` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| [`coralstay-software-factory`](file:///Users/coralstay/githubs/coralstay-software-factory) | `coralstay/coralstay-software-factory` | `main` / `62f9f2f` (`2026-11-18`, 30건) | Markdown, Graphviz DOT, Mermaid, Python 3 | Sigkill Foundry 최상위 5문서 SDD 설계 및 다이어그램 원본 | 루트 6, `design/` 47(문서 26·빌드 1·다이어그램/공통 20), `backlog/` 카드 20·결정 3 | `build-diagrams` |
| [`claude-code-agile-hooks`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks) | `coralstay/claude-code-agile-hooks` | `main` / `5a13b3c` (`2026-11-22`, 102건) | Python 3(표준 라이브러리), Bash, pytest(100% 분기 커버리지) | Claude Code 11개 이벤트에 거는 39개 독립 훅(절차·안전·관측) 및 `work-order` 생성기 | 루트/CI/OSS 22, 훅 39, 훅 테스트 47, 공통 2(`conftest.py`, `workflow_guide.md`), `scripts/` 4, `design/` 28, `backlog/` 태스크 77·결정 15 | `agile-hooks-install`, `work-order` |
| [`coding-agent-git-commit-tool`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool) | `coralstay/coding-agent-git-commit-tool` | `main` / `ae19b22` (`2026-11-12`, 21건) | POSIX sh, Python 3(표준 라이브러리), unittest | `.githooks/` 공용 디스패처 + `prepare-commit-msg` 단일 커밋 형식 검증·AI 귀속 트레일러 부착 | 루트/CI/OSS 14, `githooks/` 4, `hooks/` 3, `template/hooks/` 3, `tests/` 23, `design/` 28, `backlog/` 태스크 147·결정 32 | `git-commit-tool` |
| [`agent-orchestrator`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator) | `coralstay/agent-orchestrator` | `main` / `661580f` (`2026-11-18`, 21건) | Java 25(Temurin), Gradle 9.4.1, JUnit 5, JaCoCo 0.8.16(100% line·branch) | `run <taskId>` 단발 CLI 오케스트레이터(worktree 격리·`claude -p` 스폰·세션 회수·브랜치 상태 판정) | 루트/wrapper/script 15, `src/main/java` 10(구현 6·스텁 4), `src/test/java` 22, `src/test/resources` 6, `design/` 28, `backlog/` 태스크 33·결정 14 | `agent-orchestrator` |

#### 전역 `~/githubs/bin/*` CLI 심볼릭 링크 매핑

| 경로 | 대상 파일 | 역할 | 동작 | 입력 | 출력 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [`~/githubs/bin/build-diagrams`](file:///Users/coralstay/githubs/bin/build-diagrams) | [`design/build-diagrams.py`](file:///Users/coralstay/githubs/coralstay-software-factory/design/build-diagrams.py) | 상위 설계 다이어그램 SVG 일괄 빌드 | `dot`/`mermaid-cli` 렌더 + CSS 변수 토큰화 + 다크/라이트 `<style>` 삽입 | CLI `[-h\|--help]`, `design/diagrams/*.{dot,mmd}`, `mermaid-theme.json` | `design/diagrams/*.svg`, 바이트 수 로그(stdout), 실패 시 non-zero 종료 |
| [`~/githubs/bin/agile-hooks-install`](file:///Users/coralstay/githubs/bin/agile-hooks-install) | [`components/claude-code-agile-hooks/install.sh`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/install.sh) | Claude Code 애자일 훅 전역 설치·병합 | 훅·테스트·`workflow_guide.md`·`work_order.py` 복사 및 `~/.claude/settings.json` 가산 병합 | CLI `[-h\|--help]`, 저장소 `hooks/*`, `scripts/*`, `settings.hooks.json`, 기존 `~/.claude/settings.json` | `~/.claude/hooks/claude-code-agile-hooks/*`, 갱신된 `settings.json` + `.bak.<ts>`, 안내(stdout) |
| [`~/githubs/bin/work-order`](file:///Users/coralstay/githubs/bin/work-order) | [`components/claude-code-agile-hooks/scripts/work_order.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/scripts/work_order.py) | 미완료 백로그 태스크 위상 정렬(Kahn) 작업 순서 생성 | 프런트매터 `dependencies` 파싱·위상 정렬·SHA-256 신선도 해시 기록 | CLI `[project_dir]`(생략 시 `$PWD`), `backlog/config.yml`, `backlog/tasks/*.md` | `backlog/work-order.md`, 작성 경로(stdout), exit `0`/`1`(순환·비백로그)/`2`(인자 오류) |
| [`~/githubs/bin/git-commit-tool`](file:///Users/coralstay/githubs/bin/git-commit-tool) | [`components/coding-agent-git-commit-tool/install.sh`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/install.sh) | 대상 저장소 `.githooks/` 설치·마이그레이션 및 플러그인 훅 실행 진입점 | `install`/`migrate`로 `.githooks/` 복사·git config 설정, `hook prepare-commit-msg` 시 본체 훅 `exec` | `install\|migrate [--plugins ...] [target]` 또는 `hook prepare-commit-msg <msgfile> [src] [ref]` | `<target>/.githooks/*`, `core.hooksPath=.githooks`·`commit.template`, 또는 `hooks/prepare-commit-msg` 결과 |
| [`~/githubs/bin/agent-orchestrator`](file:///Users/coralstay/githubs/bin/agent-orchestrator) | [`components/agent-orchestrator/build/install/agent-orchestrator/bin/agent-orchestrator`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/build/install/agent-orchestrator/bin/agent-orchestrator) | Gradle `installDist` JVM 오케스트레이터 실행기 *(2026-11-17 실물 존재 확인)* | `Main` 진입 → `RunCommand` 실행(워크트리·`claude -p` 스폰·회수·판정) | `run <taskId>` 또는 `-h\|--help`, env `ORCHESTRATOR_MAX_BUDGET_USD`, `ORCHESTRATOR_TIMEOUT_MINUTES`, `$PWD` git 저장소 | 에이전트 stdout/stderr + 판정 리포트, `task/<id>` 브랜치/워크트리, exit `0`/`1`/`2`/`3` |

---

### 2. `coralstay-software-factory` (상위 설계 저장소)

#### 2.1 개요
- **경로**: [`~/githubs/coralstay-software-factory`](file:///Users/coralstay/githubs/coralstay-software-factory)
- **목적**: 구현 코드 없이 Sigkill Foundry 전체의 <strong>단일 설계 원본(SSOT)</strong>만 보관하는 스펙 주도 개발(SDD) 저장소입니다. 5문서 체계(`1-제안서` → `2-요구사항-명세서` → `3-아키텍처-설계서` → `4-구현-계획서` → `5-구현-결과-보고서`)와 Graphviz DOT/Mermaid 다이어그램 소스를 관리하며, `design/00-문서-정보.md`의 **장 대응표**를 통해 하위 컴포넌트 저장소로의 설계 전파 규칙(`require_design_propagation.py`)을 구동합니다.
- **라이선스**: GNU AGPL-3.0-only ([`LICENSE`](file:///Users/coralstay/githubs/coralstay-software-factory/LICENSE), 단독 저작권자 듀얼 라이선스 가능).
- **특징**: 루트에 `.tool-versions`, `.opensource/`, `.github/`는 두지 않고, `components/`는 `.gitignore`로 분리해 각 컴포넌트를 독립 저장소로 운용합니다.

#### 2.2 전체 디렉터리 트리 (최하단 말단 파일 전수)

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

#### 2.3 디렉터리 및 말단 파일별 역할·동작·입출력

##### 루트 설정 및 문서 (6개 전수)

| 경로 | 역할 | 동작 | 입력 | 출력 |
| :--- | :--- | :--- | :--- | :--- |
| [`.claude-code-agile-hooks.json`](file:///Users/coralstay/githubs/coralstay-software-factory/.claude-code-agile-hooks.json) | 프로젝트 훅 설정 파일 | `claude-code-agile-hooks`가 저장소 루트에서 읽어 설정 참조(`"humanSigners": ["human"]`만 정의, `testCommand`/`coverageCommand` 없음) | JSON 텍스트(사람이 관리) | 훅 판정 설정(단, TASK-72 이후 `humanSigners`는 비사용 안내만 유발) |
| [`.gitignore`](file:///Users/coralstay/githubs/coralstay-software-factory/.gitignore) | Git 추적 제외 규칙 | `components/`와 `.DS_Store`를 상위 저장소 추적에서 제외 | Git 워킹트리 경로 | 독립 컴포넌트 저장소 격리 |
| [`.mailmap`](file:///Users/coralstay/githubs/coralstay-software-factory/.mailmap) | Git 작성자 신원 정규화 파일 | 2026-11-06 새 출발 이후 주석만 남긴 빈 매핑 유지 | `git log`/`shortlog` 커밋 저자 정보 | 정규화된 작성자 표시(현재 변환 없음) |
| [`.source-header.json`](file:///Users/coralstay/githubs/coralstay-software-factory/.source-header.json) | `source-header` 검사 범위 설정 | `**` 포함, `README.md`/`CHANGELOG.md`/`backlog/**`/`.opensource/**`/`contents/**`/`content_data/**`/`components/**` 제외 | `source-header` CLI 실행 | 소스 헤더 검사 대상/제외 파일 목록 |
| [`LICENSE`](file:///Users/coralstay/githubs/coralstay-software-factory/LICENSE) | 라이선스 전문 | 저장소 전체(문서·아티팩트 포함)에 적용되는 GNU AGPL-3.0-only 법적 조건 명시 | 없음(정적 법률 문서) | 라이선스 권리·의무 고지 |
| [`README.md`](file:///Users/coralstay/githubs/coralstay-software-factory/README.md) | 저장소 대문 문서 | Sigkill Foundry 개념, `design/` 목차 링크, 5개 컴포넌트(토큰 계량 미정·backlog.md 포함) 표, 듀얼 라이선스 안내, 영문 요약 제공 | 사람/에이전트 열람 | 프로젝트 개요 및 컴포넌트 링크 허브 |
| [`components/`](file:///Users/coralstay/githubs/coralstay-software-factory/components) | 하위 컴포넌트 저장소 마운트 디렉터리 | `.gitignore` 처리되며, 최상위 설계의 `장 대응표` 전파 검사(`require_design_propagation.py`)가 하위 3개 독립 저장소를 찾는 기준 경로 | `git log --all` 전파 검사 | 컴포넌트별 전파 커밋 증거 조회 대상 |

##### `design/` 설계 문서 체계 (26개 마크다운 전수)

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

##### `design/build-diagrams.py` 및 `design/diagrams/` (21개 말단 파일 전수)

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

##### `backlog/` 구조 및 주요 결정·작업 요약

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

#### 2.4 연결된 `~/githubs/bin/*` CLI 및 특이사항
- **연결 CLI**: [`~/githubs/bin/build-diagrams`](file:///Users/coralstay/githubs/bin/build-diagrams) → `design/build-diagrams.py` *(주의: `ROOT = Path(__file__).resolve().parent`이므로 어느 디렉터리에서 실행해도 **상위 저장소** `coralstay-software-factory/design/diagrams/`만 빌드합니다. 각 컴포넌트에는 별도 `design/build-diagrams.py` 사본이 있음)*.
- **특이사항**:
  1. `design/5-구현-결과-보고서/` 4개 장은 아직 전부 `작성 전` 자리표시 상태입니다.
  2. `TASK-19`(충돌 결정 A1~A6·C2 반영)가 `In Progress`, `TASK-21`(agent-orchestrator 서술 동기화)·`TASK-22`(claude-code-agile-hooks 서술 동기화)가 `To Do`로 남아 있어, 최상위 설계 문서와 하위 컴포넌트 코드의 최종 동기화가 진행 중입니다.
  3. `.claude-code-agile-hooks.json`에 `"humanSigners": ["human"]`이 남아 있으나, `claude-code-agile-hooks` TASK-72 이후 판정은 `~/.claude/hooks/claude-code-agile-hooks/human-signers` 키 지문 목록으로 이동했습니다.

---

### 3. `components/claude-code-agile-hooks` (규율·게이트·관측 레이어)

#### 3.1 개요
- **경로**: [`~/githubs/coralstay-software-factory/components/claude-code-agile-hooks`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks)
- **목적**: 이전 이름 `claude-rails`. Claude Code의 11개 훅 이벤트(`SessionStart`, `UserPromptSubmit`, `InstructionsLoaded`, `PreToolUse`, `PermissionRequest`, `PostToolUse`, `PostToolUseFailure`, `Stop`, `PreCompact`, `ConfigChange`, `SessionEnd`)에 **39개의 완전 독립형 Python 3 훅**을 배치해, Backlog.md 애자일 절차·테스트/커버리지 게이트·보안/설정 보호·세션 관측을 물리적으로 강제·기록합니다.
- **설계 원칙**:
  - **완전 독립형(No Shared Imports, `decision-3`)**: 훅 간 `import`를 일절 금지하고, 39개 중복 유틸 함수의 일치성은 `dedup_drift_guard.py`의 `REGISTRY`(`decision-2`)와 `test_dedup_registry.py`로 사후 검증합니다.
  - **대상 저장소 기준 판정(`TASK-75`)**: 세션 `cwd`가 아닌 명령(`cd`, `git -C`)·편집 파일 경로의 git 루트로 백로그 프로젝트 여부와 설정을 판정합니다.
  - **분기 커버리지 100% 게이트**: `pyproject.toml`(`branch = true`, `fail_under = 100`)과 `.github/workflows/ci.yml`(Ubuntu/macOS × Python 3.11/3.12)로 전 훅·스크립트 100% 커버리지를 강제합니다.

#### 3.2 전체 디렉터리 트리 (최하단 말단 파일 전수)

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

#### 3.3 디렉터리 및 말단 파일별 역할·동작·입출력

##### 루트 설정·설치·CI·로컬 산출물·`.opensource/` (전수)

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

##### `scripts/` 유틸리티 및 테스트 (4개 전수)

| 경로 | 역할 | 동작 | 입력 | 출력 |
| :--- | :--- | :--- | :--- | :--- |
| [`scripts/`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/scripts) | 보조 CLI 스크립트·테스트 디렉터리 | 설치 병합기 및 백로그 작업 순서 생성기와 각각의 pytest 스위트 보관 | `install.sh`, `bin/work-order`, `pytest` | 설정 병합·`work-order.md` 생성 |
| [`scripts/merge_settings.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/scripts/merge_settings.py) | `settings.json` 가산 전용 병합기 (263L) | 기존 타 도구 훅·비-훅 키 보존, `(event, matcher, command)` 기준 신규 추가·필드 갱신, 구 `claude-rails/` 경로 자동 마이그레이션(중복 제거), 깨진 JSON은 fail-closed 중단, 타임스탬프 백업 후 왕복 검증·원자적 `os.replace` | `argv[1]=<settings.json>`, `argv[2]=<settings.hooks.json>` | 갱신된 `<settings.json>` + `.bak.<epoch>`, 변경 요약(stdout), exit `0`/`1`(깨진 JSON)/`2`(인자 오류) |
| [`scripts/work_order.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/scripts/work_order.py) | 백로그 작업 순서 생성기 (`bin/work-order` 원본, 294L) | `backlog/tasks/*.md` 프런트매터 `dependencies` 파싱 → 미완료(status≠Done) 태스크 Kahn 위상 정렬(자연순 `TASK-2 < TASK-10`) → 순환 의존 시 `CycleError`로 무쓰기 실패 → 첫 줄 SHA-256 신선도 해시 + 단계 표 기록 | `argv[1]=[project_dir]`(기본 `$PWD`), `backlog/config.yml`, `backlog/tasks/*.md` | `backlog/work-order.md`, 작성 경로(stdout), exit `0`/`1`(비백로그·순환)/`2`(인자 오류) |
| [`scripts/test_merge_settings.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/scripts/test_merge_settings.py) | `merge_settings.py` 단위 테스트 (35 tests, 573L) | 가산 병합, 멱등성, `claude-rails/` 마이그레이션, 깨진 JSON fail-closed, 원자적 교체·백업 검증 | 임시 디렉터리 JSON 픽스처 | pytest 통과 및 100% 분기 커버리지 |
| [`scripts/test_work_order.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/scripts/test_work_order.py) | `work_order.py` 단위 테스트 (27 tests, 323L) | 프런트매터 파싱, 자연 정렬, Kahn 단계 분류, 순환 감지, 해시 안정성, CLI 종료코드 검증 | 임시 백로그 디렉터리 픽스처 | pytest 통과 및 100% 분기 커버리지 |

##### `hooks/` 실행 훅 39개 전수

> 모든 훅은 기본적으로 **Claude Code가 stdin으로 넘기는 이벤트 JSON**(`cwd`, `session_id`, `hook_event_name`, `tool_name`, `tool_input`, `tool_response`, `transcript_path` 등)을 읽으며, 차단 시 **exit `2` + stderr 메시지** 또는 **exit `0` + stdout `hookSpecificOutput.permissionDecision: "deny"` JSON**을 반환합니다.

###### ① Backlog.md 절차 강제 훅 (13개)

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

###### ② 범용 품질·안전·보안 게이트 훅 (14개)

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

###### ③ 기록·관측·편의 훅 (12개)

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

##### `hooks/` 공통 지원 파일(2개) 및 테스트 47개 전수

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

##### `design/` (28개 전수) 및 `backlog/` 요약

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

#### 3.4 연결된 `~/githubs/bin/*` CLI 및 특이사항
- **연결 CLI**:
  - [`~/githubs/bin/agile-hooks-install`](file:///Users/coralstay/githubs/bin/agile-hooks-install) → `install.sh`
  - [`~/githubs/bin/work-order`](file:///Users/coralstay/githubs/bin/work-order) → `scripts/work_order.py`
- **특이사항**:
  1. **문서-코드 훅 수 불일치**: 실제 `hooks/` 실행 훅은 **39개**(`settings.hooks.json`에 59건 등록, README 표에도 39개 전부 등재)이지만, `README.md` 본문 서두는 옛 숫자 **"34개(9+25)"**, `design/diagrams/01-three-natures.dot`은 <strong>"33개(9+12+12)"</strong>로 남아 있습니다(`TASK-65`에서 현행화 예정).
  2. **서명 판정 진화(TASK-72)**: `require_implementation_plan.py`는 더 이상 프로젝트 `.claude-code-agile-hooks.json`의 `humanSigners`를 신뢰하지 않고, `config_guard.py`가 보호하는 `~/.claude/hooks/claude-code-agile-hooks/human-signers`의 SSH 공개키 지문(`SHA256:...`)만 신뢰합니다.
  3. **로컬 잔존 산출물**: `.coverage`, `hooks/.coverage`, `coverage.xml`, `.claude-code-agile-hooks/coverage-log.jsonl`, 구 명칭 `.claude-rails/coverage-log.jsonl`이 `.gitignore` 상태로 로컬 워킹트리에 존재합니다.

---

### 4. `components/coding-agent-git-commit-tool` (커밋 포맷·귀속 트레일러 레이어)

#### 4.1 개요
- **경로**: [`~/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool)
- **목적**: 이전 이름 `git-format` → `git-logbook` → `git-trail` → `coding-agent-git-commit-tool`(`decision-25, 26, 29`). 커밋 생성 전 `--no-verify`로도 우회 불가능한 단일 훅 `prepare-commit-msg`로 커밋 메시지 규칙을 강제하고, 통과한 커밋에 출처·귀속 트레일러(`Task-Id`, `AI-Agent`, `Co-Authored-By`, `Hooks-Commit`, 사람 커밋 전용 `Signed-off-by`)를 자동 삽입합니다.
- **범위 경계**: 언어별 lint(`decision-23`)와 토큰·툴콜 계량(`decision-31`, GF-146)을 모두 제거해 순수 **커밋 포맷·출처 기록 레이어**로 단순화했습니다. 배포 방식도 `decision-32`로 저장소 커밋형 `.githooks/` 공용 디스패처 + 플러그인 구조로 전환했습니다.

#### 4.2 전체 디렉터리 트리 (최하단 말단 파일 전수)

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

#### 4.3 디렉터리 및 말단 파일별 역할·동작·입출력

##### 루트 설정·설치기·CI·문서·`.claude/`·`.opensource/` (전수)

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

##### `githooks/`, `hooks/`, `template/hooks/` 핵심 기능 파일 (10개 전수)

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

##### `tests/` 테스트 스위트 23개 전수 (Python 표준 `unittest`, 총 146개 테스트)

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

##### `design/` (28개 전수) 및 `backlog/` 요약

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

#### 4.4 연결된 `~/githubs/bin/*` CLI 및 특이사항
- **연결 CLI**: [`~/githubs/bin/git-commit-tool`](file:///Users/coralstay/githubs/bin/git-commit-tool) → `install.sh`
- **특이사항**:
  1. **`--no-verify` 우회 불가 원리**: `commit-msg`/`post-commit`을 폐지하고 `prepare-commit-msg` 하나로 통합(`decision-18`)했기 때문에, `git commit --no-verify`를 써도 커밋 형식 검증과 트레일러 삽입이 그대로 실행됩니다(대가로 에디터 커밋 경로를 거부하며, `--amend` 에디터 수정 검증 한계는 의도적 수용).
  2. **레거시 잔존물**: `.gitignore` 대상인 `template/hooks/` 심볼릭 링크 3개가 로컬에 남아 있고, `.claude/commands/review-full.md`는 개명·전환 이전 이름(`git-trail`, `tests/*.bats`, `hooks/checks/*.sh`)을 참조하고 있습니다.
  3. **미완료 후속 작업**: `GF-130`(검증 가능한 에이전트 판정 신호: `SESSION_ID`/`PID`), `GF-131`(`applypatch-msg`로 `git am` 차단), `GF-132`(`.gitmessage` 제거), `GF-151`(`pre-push` 서명·수동 검증 플러그인)이 `To Do`로 대기 중입니다.

---

### 5. `components/agent-orchestrator` (JVM 역할 에이전트 오케스트레이터)

#### 5.1 개요
- **경로**: [`~/githubs/coralstay-software-factory/components/agent-orchestrator`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator)
- **목적**: Sigkill Foundry의 JVM 오케스트레이터 워킹스켈레톤입니다. Java 25(virtual threads + `ProcessHandle`)와 Gradle 9.4.1로 외부 런타임 의존성 0개(표준 JDK만 사용)로 구현되었습니다. 현재 CLI `agent-orchestrator run <taskId>`로 단일 Implementer 에이전트를 전용 `git worktree`(`<repo>-wt/<id>`, `task/<id>` 브랜치)에서 헤드리스 실행(`claude -p`)·회수(`SIGTERM → 500ms → SIGKILL`)하고, 워크트리 카드 상태와 커밋 수로 성공/실패를 판정합니다.
- **구현 현황**: `src/main/java` **10개 클래스 중 6개 구현 완료**(`Main`, `RunCommand`, `BacklogClient`, `WorktreeManager`, `AgentSpawner`, `SessionRegistry`), **4개는 시그니처 스텁**(`AgentRunner$ClaudeCodeRunner`, `TaskCardSource`, `BacklogCardSource`, `ModelPolicy` — 모두 `UnsupportedOperationException("pending: DRAFT-n")`, `build.gradle.kts`의 `pendingStubClasses`에 등록되어 JaCoCo 100% LINE·BRANCH 게이트에서 임시 제외).

#### 5.2 전체 디렉터리 트리 (최하단 말단 파일 전수)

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

#### 5.3 디렉터리 및 말단 파일별 역할·동작·입출력

##### 루트 빌드·설정·Gradle Wrapper·스크립트 (전수)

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

##### `src/main/java/com/coralstay/orchestrator/` 전체 Java 소스 (10개 전수)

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

##### `src/test/java/` (22개 전수) 및 `src/test/resources/` (6개 전수)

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

##### `design/` (28개 전수) 및 `backlog/` 요약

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

#### 5.4 연결된 `~/githubs/bin/*` CLI 및 특이사항
- **연결 CLI**: [`~/githubs/bin/agent-orchestrator`](file:///Users/coralstay/githubs/bin/agent-orchestrator) → `build/install/agent-orchestrator/bin/agent-orchestrator` *(2026-11-17 `installDist` 빌드 산출물 실존 확인)*.
- **미완성·특이사항**:
  1. **스텁 4개와 정책 대체 예정**: `TaskCardSource`·`BacklogCardSource`·`AgentRunner$ClaudeCodeRunner`·`ModelPolicy`는 시그니처 스텁(`pendingStubClasses`)이며, 특히 `ModelPolicy`는 `decision-10` 기반이지만 `decision-12`(`AO-25`)에서 자바 코드 기반 `AllocationPolicy`(`-Dpolicy.class`/`ServiceLoader`)로 대체하기로 결정되어 `DRAFT-4` 구현 시 교체 예정입니다.
  2. **남은 핵심 미완료 태스크**: `AO-6`(`CommitLedger`), `AO-7`(전체 `run` 배선·토큰 기록·`runs.jsonl`), `AO-8`(실제 `claude` E2E 검증), `AO-20`(`RunCommand` 확장 선행 테스트), `AO-21`(E2E 골격), `AO-31`(상위 `TASK-21` 설계 전파).
  3. **`Main.java`의 비동기 종료 패턴**: `System.exit(code)`는 복귀하지 않아 JaCoCo 커버리지 프로브가 100%를 채우지 못하는 문제(`AO-32`)를 해결하기 위해 `Thread.ofPlatform().name("exit-" + code).start(() -> System.exit(code))`로 종료합니다.
  4. **사소한 표기 오타**: `README.md` 1행 제목과 `src/test/resources/{backlog,card}/ao-*-plain.txt` 픽스처 경로에 옛 오타(`agent-orchestartor`)가 남아 있습니다.
  5. **자손 프로세스 회수 한계(`Q-17`)**: `AgentSpawner.terminate()`와 `SessionRegistry.retire()`는 `root`가 살아 있을 때만 `ProcessHandle.descendants()`를 스냅샷할 수 있어, `root`가 이미 정상 종료한 뒤 init으로 재부모화된 백그라운드 자손은 회수하지 못합니다.

---


<!-- BEGIN PART 02: maps/02-dev-tools.md -->

## 02. dev-tools (개발 인프라 · 커널 관측 · 생산성 도구) 구조 및 파일 역할 맵

- **작성일**: `2026-11-22`
- **대상 경로 (Read-Only)**: [`~/githubs/dev-tools`](file:///Users/coralstay/githubs/dev-tools) (연동 허브: [`~/githubs/bin`](file:///Users/coralstay/githubs/bin), 루트 심링크: [`~/githubs/ebpf-wire-to-code-tracer`](file:///Users/coralstay/githubs/ebpf-wire-to-code-tracer))
- **상위 인덱스**: [../README.md](./README.md)
- **조사 원칙**: `~/githubs` 100% 읽기 전용(Read-Only) 실물 대조 기반. 캐시(`.git`, `__pycache__`, `.ruff_cache`, `.pytest_cache`, `*.dSYM`, 컴파일 산출물 `*.o`/`*.dylib`)와 `.opensource/` 외부 심링크 내부를 제외한 **모든 소스·eBPF C·헤더·스크립트·설정·템플릿·테스트·문서 말단 파일**의 역할·동작·입력·출력을 정리합니다.

---

### 0. 5개 저장소 한눈에 보기 & `~/githubs/bin/*` CLI 매핑

#### 0.1 저장소 총괄표

| # | 저장소 | 핵심 역할 | 주요 스택 | Git 브랜치 / 최신 커밋 / 상태 | 라이선스 | 핵심 파일 규모 |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | [`dev-toolchain`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain) | macOS 언어 런타임(`asdf`) · 오픈소스(`@oss`) · 워크스페이스 배치/도구(`workspace/*.tsv`) 통합 버전 매니저 | POSIX `sh`, Python 3.9+ stdlib, ShellSpec, pytest | `main` · `8361632` (`2026-11-22`) · clean | AGPL-3.0-only *(스타일가이드 CC BY 3.0)* | 진입점 2, 스크립트 20, TSV 3, 문서 7, Spec 19(228예제), pytest 1(37테스트), 백로그 327 |
| 2 | [`central-docs-collector`](file:///Users/coralstay/githubs/dev-tools/central-docs-collector) | `~/githubs`·`~/github-gardenning`·글로벌 AI(`~/.claude`, `~/.gemini`, `~/.codex`, `~/.cursor`) 6대 관점·L0~L4 프롬프트 계층 수집·감사·`launchd` 자동화 CLI | Python 3.12 stdlib, `unittest` | `main` · `27a91ca` (`2026-11-30`) · clean | AGPL-3.0-only | 핵심 Python 2(26테스트·`ruff` 0건), 설정·문서 6 |
| 3 | [`source-header`](file:///Users/coralstay/githubs/dev-tools/source-header) | 소스 파일 머리 주석 YAML 프론트매터 스키마 검증(`lint`)·초기화(`init`)·갱신(`fix`)·pre-commit 훅 CLI | Python 3.12 stdlib, `git`, `unittest` | **`task/TASK-42`** · `fe5a80e` (`2026-11-22`) · clean | AGPL-3.0-only | 핵심 Python 1(`1,200L`), 테스트 2(94테스트), 템플릿 6, 설정·문서 7, 백로그 57 |
| 4 | [`ebpf-wire-to-code-tracer`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer) | L2 XDP ~ L7 Uprobe 7계층 나노초 종단간 eBPF 커널 관측 데몬 · 시뮬레이터 · 22종 프로토콜 분석기 · `krayctl` | eBPF C (CO-RE/libbpf), C11, C++17, Python 3.12 | `main` · `7acc271` (`2026-11-04`) · **dirty 41건** (`36 M`, `5 ??`) | Dual: AGPL-3.0-only + GPL-2.0 | BPF C/H 10(54훅), 데몬 C/H 5, C++ 타겟 2, Python 제어/엔진 9, 테스트 6, 커스텀 참조문서 21+3 JSONL |
| 5 | [`omnivim`](file:///Users/coralstay/githubs/dev-tools/omnivim) | JetBrains·VS Code·Vim·Neovim 크로스 IDE 단축키 SSOT + Practical Vim 144개 실습 드릴 + AI/MCP/Computer Use 브리지 | Bash, Python 3.12, Lua, Vimscript, XML/JSON | `main` · `521d6c7` (`2026-11-17`) · clean | AGPL-3.0-only *(원서 예제·데이터 제외)* | CLI 래퍼 5, IDE 설정 8, 엔진/스크립트 11, 문서 8, 드릴 22장 144팁(576파일), 원서예제 137파일 |

#### 0.2 연결된 `~/githubs/bin/*` CLI 심볼릭 링크 총괄 (10개)

| `~/githubs/bin` 링크 | 대상 경로 (상대 링크) | 소속 저장소 | 용도 |
| :--- | :--- | :--- | :--- |
| [`bin/dev-toolchain`](file:///Users/coralstay/githubs/bin/dev-toolchain) | `../dev-tools/dev-toolchain/install.sh` | `dev-toolchain` | 런타임 설치, `@oss` 조회·동기화(`status`/`sync`), `workspace` 관리 통합 진입점 |
| [`bin/dev-toolchain-uninstall`](file:///Users/coralstay/githubs/bin/dev-toolchain-uninstall) | `../dev-tools/dev-toolchain/uninstall.sh` | `dev-toolchain` | 런타임·플러그인·rc·asdf 본체 조건부 제거 진입점 |
| [`bin/central-docs`](file:///Users/coralstay/githubs/bin/central-docs) | `../dev-tools/central-docs-collector/central-docs-collector.py` | `central-docs-collector` | 중앙 문서(`~/central-docs`) 수집·검증·키워드 검색(`-f`) |
| [`bin/source-header`](file:///Users/coralstay/githubs/bin/source-header) | `../dev-tools/source-header/source-header.py` | `source-header` | 소스 YAML 헤더 `lint`/`init`/`fix`/`status`/`new`/`hook` |
| [`bin/krayctl`](file:///Users/coralstay/githubs/bin/krayctl) | `../dev-tools/ebpf-wire-to-code-tracer/krayctl` | `ebpf-wire-to-code-tracer` | eBPF 트레이서 제어, VM 빌드·셀프테스트·100개 실전 시나리오(`verify`) |
| [`bin/omnivim`](file:///Users/coralstay/githubs/bin/omnivim) | `../dev-tools/omnivim/bin/omnivim` | `omnivim` | OmniVim AI 에이전트 메인 CLI (`tips`/`tip`/`exec`/`solve`/`check`/`reset`/`gui`/`keymaps`) |
| [`bin/omnivim-ai`](file:///Users/coralstay/githubs/bin/omnivim-ai) | `../dev-tools/omnivim/bin/omnivim-ai` | `omnivim` | `omnivim`과 동일 대상(`scripts/omnivim_ai.py`)을 호출하는 AI 에이전트 별칭 래퍼 |
| [`bin/practice`](file:///Users/coralstay/githubs/bin/practice) | `../dev-tools/omnivim/bin/practice` | `omnivim` | fzf TUI 팁 검색 및 에디터(`--vim`/`--nvim`/`--code`/`--clion`/`--pycharm`/`--idea`) 실행기 |
| [`bin/check`](file:///Users/coralstay/githubs/bin/check) | `../dev-tools/omnivim/bin/check` | `omnivim` | 실습 파일(`practice.*`) vs 정답(`expected_*`) `diff -u` 0.1초 자동 채점기 |
| [`bin/reset`](file:///Users/coralstay/githubs/bin/reset) | `../dev-tools/omnivim/bin/reset` | `omnivim` | `.original_*` 백업에서 단일 팁 또는 `--all` 전체 원본 복원기 |

---

### 1. `dev-toolchain` — macOS 언어 런타임(`asdf`) · 오픈소스(`@oss`) · 워크스페이스 SSOT 매니저

#### 1.1 개요

- **경로**: [`~/githubs/dev-tools/dev-toolchain`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain)
- **Git**: `main` · 원격 `git@github.com:coralstay/dev-toolchain.git` · 최신 커밋 `8361632` (`2026-11-22`, `chore(backlog): TASK-179 문서 연결, 작업 순서 갱신`) · 워킹트리 clean
- **목적**: macOS 전용 개인 개발환경 부트스트래퍼. 단일 [`.tool-versions`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/.tool-versions) SSOT로 **언어/동반 런타임 8종**(`nodejs`, `pnpm`, `java`, `gradle`, `python`, `uv`, `rust`, `golang`)과 **`# @oss` 오픈소스 카탈로그 48종**(6개 도메인: `core` 20, `sh` 6, `python` 3, `cpp` 4, `infra` 13, `study` 2)을 관리하고, `workspace/*.tsv`로 `~/githubs` 저장소 배치·심볼릭 링크·`~/githubs/bin/*` 실행 파일 공급자까지 선언적으로 검증·복원합니다.
- **설계 핵심**: 순수 POSIX `sh` 호환(`dash -n`·`shellcheck -s sh` 검증), Phase별 독립 프로세스 실행, 설치 전 `asdf` 사전 상태 스냅샷 기반 안전한 조건부 제거, `curl|sh` 고정 커밋 SHA 핀 + Homebrew 설치 스크립트 SHA-256 검증.

#### 1.2 전체 디렉터리 트리 (최하단 말단 파일 기준)

```text
dev-toolchain/
├── .claude/
│   ├── commands/
│   │   └── backlogging.md                  # Epic->Story->Task 백로그 분할 슬래시 커맨드
│   └── worktrees/                          # (빈 디렉터리, gitignore 대상)
├── .github/
│   └── workflows/
│       └── e2e-verify.yml                  # 실기 macOS(arm64+Intel) E2E 설치/제거 및 린트 CI
├── .claude-code-agile-hooks.json           # humanSigners 훅 설정
├── .gitignore                              # .claude/worktrees/ 무시
├── .mailmap                                # git 작성자 정규화(현재 비어 있음)
├── .shellspec                              # ShellSpec 기본 옵션(--require spec_helper)
├── .source-header.json                     # source-header 포함/제외 글롭 규칙
├── .tool-versions                          # 글로벌 SSOT (언어/동반 8종 + # @oss 48종)
├── CLAUDE.md                               # Backlog.md 및 POSIX sh 작업 지침
├── LICENSE                                 # GNU AGPL-3.0-only 전문
├── README.md                               # 사용법, 규격, 신뢰 경계, 한계 총괄 문서
├── install.sh                              # CLI(`dev-toolchain`) 및 curl|sh 진입점
├── uninstall.sh                            # CLI(`dev-toolchain-uninstall`) 및 curl|sh 제거 진입점
├── workspace/                              # 워크스페이스 배치·링크·도구 SSOT
│   ├── repos.tsv                           # 21개 coralstay 저장소 배치 목록
│   ├── links.tsv                           # 116개 githubs/home 심볼릭 링크 목록
│   └── tools.tsv                           # 63개 선행 도구(prereq)+bin/* 공급자 목록
├── scripts/
│   ├── lib.sh                              # 공용 POSIX sh 라이브러리 (2,202L, 42개 함수)
│   ├── oss_sync.sh                         # @oss 번들/worktree/.opensource 동기화 및 조회
│   ├── workspace.py                        # 표준 라이브러리 전용 워크스페이스/도구 관리 CLI
│   ├── lint/
│   │   └── check-hardcoded-paths.sh        # .asdf 및 /opt/homebrew·/usr/local 하드코딩 린터
│   ├── install/                            # 설치 파이프라인 (Phase 00~07 + 오케스트레이터)
│   │   ├── main.sh
│   │   ├── 00_select.sh
│   │   ├── 01_bootstrap_asdf.sh
│   │   ├── 02_install_plugins.sh
│   │   ├── 03_install_system_deps.sh
│   │   ├── 04_configure_shell_env.sh
│   │   ├── 05_install_runtimes.sh
│   │   ├── 06_set_globals.sh
│   │   └── 07_validate.sh
│   └── uninstall/                          # 제거 파이프라인 (Phase 01~06 + 오케스트레이터)
│       ├── main.sh
│       ├── 01_uninstall_runtimes.sh
│       ├── 02_remove_plugins.sh
│       ├── 03_clean_env_vars.sh
│       ├── 04_remove_system_deps.sh
│       ├── 05_purge_asdf_core.sh
│       └── 06_validate_teardown.sh
├── docs/                                   # 아키텍처·보안·이식성·스타일 기술 문서 (7개)
│   ├── architecture.md
│   ├── download-integrity-techniques.md
│   ├── download-points-inventory.md
│   ├── hardcoded-paths-patterns.md
│   ├── posix-sh-vs-bash-research.md
│   ├── sed-portability-audit.md
│   └── shell-style-guide.md
├── spec/                                   # ShellSpec 단위·회귀 테스트 스위트 (19개 파일, 228개 예제)
│   ├── spec_helper.sh
│   ├── bootstrap_asdf_spec.sh
│   ├── clean_env_vars_spec.sh
│   ├── configure_shell_env_spec.sh
│   ├── entrypoints_spec.sh
│   ├── install_plugins_spec.sh
│   ├── install_runtimes_spec.sh
│   ├── install_system_deps_spec.sh
│   ├── lib_spec.sh
│   ├── main_entrypoints_spec.sh
│   ├── purge_asdf_core_spec.sh
│   ├── remove_plugins_spec.sh
│   ├── remove_system_deps_spec.sh
│   ├── repo_override_spec.sh
│   ├── select_spec.sh
│   ├── set_globals_spec.sh
│   ├── uninstall_runtimes_spec.sh
│   ├── validate_spec.sh
│   └── validate_teardown_spec.sh
├── tests/
│   └── test_workspace.py                   # workspace.py pytest 스위트 (970L, 37개 테스트)
└── backlog/                                # Backlog.md 로컬 전용 트래커 (총 327개 마크다운+설정)
    ├── config.yml                          # project_name: langtoolchain, filesystem_only: true
    ├── readme.md                           # 백로그 폴더 구조 안내
    ├── work-order.md                       # work_order.py 자동 생성 실행 순서표 (TASK-179)
    ├── tasks/                              # task-1 ~ task-179 등 256개 카드
    ├── decisions/                          # decision-1 ~ decision-24 + readme.md (25개)
    ├── milestones/                         # m-0 ~ m-23 + readme.md (24개)
    ├── drafts/                             # draft-1 ~ draft-19 + readme.md (18개)
    ├── docs/                               # doc-1(m-11~m-14 회고) + readme.md (2개)
    ├── completed/                          # readme.md (1개)
    └── archive/
        └── milestones/                     # m-9 - 쉘-파일명-역할별-프리픽스-네이밍.md (1개)
```

#### 1.3 그룹별 디렉터리 · 말단 파일 역할 / 동작 / 입출력 표

##### A. 루트 진입점 · 설정 · 워크플로

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`install.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/install.sh) | 메인 CLI(`dev-toolchain`) 및 `curl\|sh` 원라인 설치 진입점 | 로컬 클론 여부(`$0` 심링크 추적)를 판별해 로컬이면 `status`/`current`/`project`/`sync`/`help`→`scripts/oss_sync.sh`, `workspace`→`scripts/workspace.py`, 그 외 플래그→`scripts/install/main.sh`로 `exec` 위임. 파이프 실행이면 고정 커밋 SHA(`10818873...`)를 30초 타임아웃·최대 3회 재시도로 임시 clone 후 `scripts/install/main.sh` 실행(`EXIT` trap으로 임시폴더 정리) | CLI 인자(`status`, `sync`, `workspace`, `--all`, `--yes`, `--dry-run`, `--local[=DIR]`), env(`LANGTOOLCHAIN_REPO_URL`, `LANGTOOLCHAIN_BRANCH`, `LANGTOOLCHAIN_CLONE_TIMEOUT`) | 위임 대상 프로세스 stdout/stderr 및 exit code, 임시 clone 생성/삭제 |
| [`uninstall.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/uninstall.sh) | 제거 CLI(`dev-toolchain-uninstall`) 및 `curl\|sh` 제거 진입점 | `install.sh`와 동일한 로컬/원격 판별 및 고정 SHA clone 로직으로 `scripts/uninstall/main.sh`에 인자 전달 | CLI 인자(`--yes`, `--dry-run`, `-h`/`--help`), env(`LANGTOOLCHAIN_REPO_URL`, `LANGTOOLCHAIN_BRANCH`, `LANGTOOLCHAIN_CLONE_TIMEOUT`) | `scripts/uninstall/main.sh` stdout/stderr 및 exit code |
| [`.tool-versions`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/.tool-versions) | 글로벌 언어 런타임 + `@oss` 오픈소스 카탈로그 단일 SSOT | `asdf` 표준 행(8종: `nodejs lts`, `pnpm 10.33.0`, `java temurin-25.0.2+10.0.LTS`, `gradle 9.4.1`, `python 3.12.13`, `uv 0.12.9`, `rust 1.94.0`, `golang 1.26.1`)과 `# @oss <도메인> <이름> <ref> <url>` 주석 행 48종(`core` 20, `sh` 6, `python` 3, `cpp` 4, `infra` 13, `study` 2)을 선언 | 사람 편집 (버전/도구 갱신) | `~/.tool-versions` 심링크 타겟, `oss_sync.sh`·`00_select.sh`·`02/05/06/07`의 입력 데이터 |
| [`README.md`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/README.md) | 사용자·기여자 종합 매뉴얼 | CLI 사용법, 2계층 `.tool-versions` 규격, `workspace/*.tsv` 사용법, 새 Mac 6단계 복원 절차, 신뢰 경계(m-11) 및 한계 문서화 | 마크다운 읽기 | 사용자 안내 문서 |
| [`CLAUDE.md`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/CLAUDE.md) | 에이전트 작업 규율 및 POSIX sh 지침 | `backlog` CLI 전용 편집 규칙, `require_active_task.py`/`pre_merge_check.py` 훅 유의점, `shellcheck -s sh`→`dash -n`→`shellspec` 검증 절차 명시 | Claude/AI 에이전트 컨텍스트 로드 | 에이전트 행동 제약 |
| [`.github/workflows/e2e-verify.yml`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/.github/workflows/e2e-verify.yml) | GitHub Actions 실기 macOS E2E 검증 파이프라인 | 5개 잡(`lint-hardcoded-paths` on Ubuntu, `full-cycle` arm64+Intel, `no-homebrew-bootstrap`, `no-git-curl-pipe`, `interrupt-and-resume`)으로 실제 설치·제거·복구 검증 | `push`/`pull_request`(`main`, 핵심 경로 변경 시) 또는 `workflow_dispatch` | CI 통과/실패 상태 및 잡 로그 |
| [`.claude/commands/backlogging.md`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/.claude/commands/backlogging.md) | Claude 슬래시 커맨드 프롬프트 | 설계 논의를 `backlog` CLI만 사용해 Milestone(Epic)→Story→Task 계층 카드로 변환 | `$ARGUMENTS` 또는 직전 대화 맥락 | `backlog/milestones/`, `backlog/tasks/` 카드 생성 지시 |
| [`.claude-code-agile-hooks.json`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/.claude-code-agile-hooks.json) / [`.shellspec`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/.shellspec) / [`.source-header.json`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/.source-header.json) / [`.gitignore`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/.gitignore) / [`.mailmap`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/.mailmap) / [`LICENSE`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/LICENSE) | 저장소 메타·린트·라이선스 설정 | 훅 서명자(`human`), ShellSpec `spec_helper` 자동 로드, `source-header` 제외 경로(`docs/shell-style-guide.md` 등), `.claude/worktrees/` 무시, 빈 mailmap, AGPL-3.0-only 원문 제공 | 각 도구(`agile-hooks`, `shellspec`, `source-header`, `git`) 로드 | 각 도구의 런타임 동작 규칙 |

##### B. `scripts/` 공용 라이브러리 · `@oss` 동기화 · `workspace` · 린터

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`scripts/lib.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/lib.sh) | 전체 설치/제거 Phase 공용 POSIX sh 라이브러리 (`2,202L`, 42함수) | 아키텍처별 Homebrew 접두사(`lt_homebrew_prefix`), `ASDF_DATA_DIR` 해소, 사전 상태 스냅샷 기록/조회(`lt_snapshot_prior_asdf_state`/`lt_prior_state_get`), rc 환경변수 SSOT(`lt_env_var_defs`), 배타 락(`acquire_lock`/`release_lock`), `run_phase`/인터럽트 처리, 벽시계 타임아웃(`lt_run_with_timeout`)·재시도(`retry`), 언어별 공식 최신 버전·목록 실시간 fetch 및 TTL 캐시(`lt_resolve_default_version`/`lt_resolve_version_list`) 제공 | 각 스크립트에서 `. "$SCRIPT_DIR/../lib.sh"` 소싱, env(`DRY_RUN`, `ASDF_DATA_DIR`, `LT_LOCK_DIR`, `LT_PRIOR_STATE_FILE`, `LT_VERSION_FETCH_TIMEOUT` 등) | 함수 반환값/stdout, 락 디렉터리 생성/해제, 사전 상태 스냅샷 및 버전 캐시 파일 |
| [`scripts/oss_sync.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/oss_sync.sh) | 글로벌/로컬 `.tool-versions` 및 `@oss` 컨테이너 관리자 (`401L`) | `status`/`current`/`project`/`sync`/`help` 디스패치. `sync` 시 `opensource/{in-use,to-study}/<이름>`에 `upstream/` 얕은 clone, `bundles/<ref>.bundle` 생성, `git worktree add`로 `<ref>/` 폴더 구체화, `current`·`bin`/`dist` 링크(Homebrew 바이너리 폴백 포함), 각 프로젝트 `.opensource/<이름>` 심링크 생성 및 `.git/info/exclude`에 `.opensource/` 등록 | 서브커맨드(`status`, `current`, `project <필터>`, `sync`, `help`), `TOOL_VERSIONS_FILE`, 각 하위 프로젝트 `.tool-versions` | stdout 현황표/로그, `opensource/{in-use,to-study}/*` 번들·워크트리·심링크, `<project>/.opensource/*` 링크 |
| [`scripts/workspace.py`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/workspace.py) | `~/githubs` 저장소·심볼릭 링크·`bin/*` 도구 SSOT 검증/복원 CLI (`947L`, stdlib 전용 Python 3.9+) | `status`(드리프트 탐지: `OK`/`MISSING`/`WRONG-REMOTE`/`WRONG-TARGET`/`NOT-A-LINK`/`DANGLING`/`UNTRACKED`), `link [--force]`(실파일 보호 멱등 링크), `bootstrap`(미존재 저장소만 타임아웃 제어 clone 후 link), `capture`(결정적 TSV 생성, `$HOME`→`~` 정규화), `tools [status\|install\|capture]`(`prereq`→`brew`→`cask`→`uv-tool`→`dev-toolchain sync`→`repo` 빌드→`link` 순차 미설치 항목만 설치) | CLI(`status`/`link`/`bootstrap`/`capture`/`tools ...`, `--dry-run`, `--force`), env(`WORKSPACE_ROOT`, `WORKSPACE_MANIFEST_DIR`, `WORKSPACE_OWNER_PATTERNS`, `WORKSPACE_GIT_TIMEOUT`, `WORKSPACE_TOOLS_TIMEOUT`, `DRY_RUN`), `workspace/*.tsv` | stdout 표/계획(`  + ...`), `workspace/{repos,links,tools}.tsv` 원자적 갱신(`os.replace`), 심볼릭 링크·클론·패키지 설치, exit `0`(일치)/`1`(드리프트·실패)/`2`(매니페스트 오류) |
| [`scripts/lint/check-hardcoded-paths.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/lint/check-hardcoded-paths.sh) | 경로/환경변수 하드코딩 회귀 감지 린터 (`166L`) | 대상 파일에서 주석 줄과 `lib.sh` 유일 정의 allowlist를 제외하고 `.asdf` 리터럴, `/opt/homebrew`·`/usr/local`, `$HOME/.asdf`·`~/.asdf` 3대 금지 패턴을 `grep -nE`로 탐지 | 파일 인자 목록(미지정 시 `install.sh`, `uninstall.sh`, `scripts/lib.sh`, `scripts/workspace.py`, `scripts/{install,uninstall}/*.sh`) | 위반 시 stderr `file:line: 메시지` + exit `1`, 정상 시 stdout `OK` + exit `0` |

##### C. `workspace/` SSOT 매니페스트 디렉터리

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`workspace/`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/workspace) | 워크스페이스 배치·링크·실행파일 SSOT 보관 디렉터리 | `scripts/workspace.py`와 `tests/test_workspace.py`가 읽고 `capture`가 결정적으로 재생성 | `dev-toolchain workspace [tools] capture` | 3종 TSV 매니페스트 파일 |
| [`workspace/repos.tsv`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/workspace/repos.tsv) | `~/githubs` 하위 `coralstay` 소유 저장소 배치 목록 (`21`개 엔트리) | `<상대경로><TAB><원격URL>` 형식으로 깊이 1~3 저장소 선언(`opensource/` 제외) | `workspace capture` 스캔 결과 | `workspace status`·`bootstrap`의 기준 데이터 |
| [`workspace/links.tsv`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/workspace/links.tsv) | `githubs`·`home` 범위 심볼릭 링크 목록 (`116`개 엔트리) | `<범위><TAB><링크><TAB><대상>` 형식으로 `bin/*`, `~/.local/bin/*`, `~/.tool-versions`, 별칭 링크(`ebpf-wire-to-code-tracer`, `freeride/dev-toolchain` 등) 선언. R1~R3 정규화 불변식(`~/.local/bin/*`→`~/githubs/bin/*` 단일 허브, `current` 경유) 준수 | `workspace capture` 스캔 결과 | `workspace status`·`link`·`tools status` 및 `test_workspace.py` R1~R3 검증 기준 |
| [`workspace/tools.tsv`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/workspace/tools.tsv) | 선행 도구(`prereq`) 및 `~/githubs/bin/*` 공급자 목록 (`63`개 엔트리) | `<명령><TAB><공급자><TAB><패키지>[<TAB><비고>]` 형식으로 `prereq`/`brew`/`cask`/`uv-tool`/`oss`/`repo`/`system` 공급자 및 `check:`/`build:` 명세 선언 | `workspace tools capture` (prereq 행은 수동 유지) | `workspace tools status`·`install`의 기준 데이터 |

##### D. `scripts/install/` 설치 파이프라인 (Phase 00~07)

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`scripts/install/main.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/install/main.sh) | 설치 파이프라인 오케스트레이터 (`187L`) | 배타 락 획득→`INT`/`TERM` trap 설정→디스크 여유 공간(5GB) 점검→`00_select.sh` 실행해 `TOOL_VERSIONS_FILE` export→`lt_snapshot_prior_asdf_state` 스냅샷 저장→`01`~`07` 각 Phase를 `run_phase`로 별도 `sh` 프로세스 순차 실행→임시 선택 파일·락 정리 | CLI(`--dry-run`, `--all`, `--yes`, `--local[=DIR]`) | stdout 진행 로그 및 완료 안내, exit `0`/`1`/`130` |
| [`scripts/install/00_select.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/install/00_select.sh) | 대화형/비대화형 언어·버전·스코프 선택기 (`911L`) | TTY에서는 raw `stty` 화살표 메뉴(`lt_arrow_menu`)로 언어 5종+동반 도구(pnpm/gradle/uv) 선택, 공식 버전 목록 조회·뒤로가기 지원, 전역/로컬 스코프 선택. 비-TTY나 `--all`이면 기본값 자동 선택 | CLI(`--all`, `--yes`, `--local[=DIR]`), `.tool-versions`, `/dev/tty` 키 입력, 원격 버전 API/캐시 | `/dev/tty` TUI 프롬프트, **stdout에는 생성된 임시 선택 파일 경로 1줄만 출력**(`# scope: ...` 포함), 취소 시 exit `1` |
| [`scripts/install/01_bootstrap_asdf.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/install/01_bootstrap_asdf.sh) | 설치 Phase 1: Homebrew · `asdf` 부트스트랩 (`246L`) | macOS 확인 후 `brew` 미설치 시 고정 커밋(`c8188c1d...`) Homebrew 설치 스크립트를 HTTPS 강제 다운로드→SHA-256 검증(`12479a24...`)→`NONINTERACTIVE=1 bash` 실행. `asdf` 미설치 시 `brew install asdf` 실행 | env(`DRY_RUN`, `LT_DOWNLOAD_TIMEOUT`), 네트워크 | Homebrew·`asdf` 설치, stdout 로그 및 감사 리포트 |
| [`scripts/install/02_install_plugins.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/install/02_install_plugins.sh) | 설치 Phase 2: `asdf` 플러그인 등록 (`100L`) | 기존 플러그인 업데이트(`\|\| true`) 후 선택 목록의 미설치 플러그인을 `lt_run_with_timeout`(30s)·`retry 3 5`로 추가. 실패 항목은 `FAILED`에 격리 누적 후 종료 시 일괄 보고 | `TOOL_VERSIONS_FILE`(또는 루트 `.tool-versions`), `LT_PLUGIN_TIMEOUT`, `DRY_RUN` | `$ASDF_DATA_DIR/plugins/*` 추가, 실패 시 exit `1` |
| [`scripts/install/03_install_system_deps.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/install/03_install_system_deps.sh) | 설치 Phase 3: Python 빌드용 시스템 패키지 설치 (`39L`) | `lib.sh`의 `$LT_BUILD_DEPS`(`openssl`, `readline`, `sqlite3`, `xz`, `zlib`, `tcl-tk`) 6종을 단일 `retry 3 5 run brew install` 호출로 멱등 설치 | `LT_BUILD_DEPS`, `DRY_RUN` | Homebrew 6개 포뮬러 설치, stdout 로그 |
| [`scripts/install/04_configure_shell_env.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/install/04_configure_shell_env.sh) | 설치 Phase 4: 셸 rc 환경변수 등록 (`86L`) | `$SHELL` 기준 `detect_rc_file()`로 대상 rc(`.zshrc`/`.bash_profile` 등)를 고르고, `lt_env_var_defs` SSOT 정의대로 `brew shellenv`는 `prepend`, `asdf` shims·Java 훅(`set-java-home.{zsh,bash}`)·컴파일 플래그는 `append` | `$SHELL`, `HOME`, `DRY_RUN`, `lib.sh`의 `lt_env_var_defs` | 사용자 rc 파일 수정(멱등), stdout 로그 |
| [`scripts/install/05_install_runtimes.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/install/05_install_runtimes.sh) | 설치 Phase 5: 언어 런타임 컴파일/설치 (`79L`) | `ensure_asdf_on_path`+`ensure_build_flags`로 현재 프로세스에 빌드 플래그 주입 후 선택 목록별 `asdf install <plugin> <ver>` 실행. 개별 실패 격리 후 최종 요약 실패 처리 | `TOOL_VERSIONS_FILE`, `DRY_RUN` | `$ASDF_DATA_DIR/installs/*` 설치, 실패 목록 보고 |
| [`scripts/install/06_set_globals.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/install/06_set_globals.sh) | 설치 Phase 6: 전역/로컬 버전 고정 및 shim 재생성 (`101L`) | 선택 파일 첫 줄 `# scope:`를 읽어 로컬이면 `<TARGET_DIR>`에서 `asdf set` 실행 및 `$ASDF_DATA_DIR/$LT_LOCAL_PINS_FILE_NAME`에 경로 기록, 전역이면 `asdf set -u` 실행 후 `asdf reshim` | `TOOL_VERSIONS_FILE`, `DRY_RUN` | `~/.tool-versions` 또는 `<DIR>/.tool-versions` 갱신, 로컬 핀 추적 파일 갱신, shims 재생성 |
| [`scripts/install/07_validate.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/install/07_validate.sh) | 설치 Phase 7: 사후 전수 검증 (`162L`) | `set -e` 없이 선택된 모든 도구의 `command -v` shim 경로 일치(`WARN` 정책, decision-3)와 버전 출력 코어 일치를 끝까지 점검(`DRY_RUN=true` 시 생략) | `TOOL_VERSIONS_FILE`, 현재 `PATH`, `ASDF_DATA_DIR` | 항목별 `OK`/`WARN`/`FAIL` stdout 로그, `FAIL` 존재 시 exit `1` |

##### E. `scripts/uninstall/` 제거 파이프라인 (Phase 01~06)

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`scripts/uninstall/main.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/uninstall/main.sh) | 제거 파이프라인 오케스트레이터 (`176L`) | `install/main.sh`와 동일 락 획득→`confirm_uninstall`(TTY 확인, `--yes`/비-TTY 자동 통과)→`01`~`05` `run_phase` 순차 실행→`06_validate_teardown.sh` 종료 코드를 캡처해 깨끗함(`0`) vs 세션 캐시 잔재(`1`) 안내 | CLI(`--yes`, `--dry-run`, `-h`/`--help`), `/dev/tty` | stdout 제거 로그 및 `exec $SHELL` 안내, exit `0`/`1` |
| [`scripts/uninstall/01_uninstall_runtimes.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/uninstall/01_uninstall_runtimes.sh) | 제거 Phase 1: `asdf` 런타임 제거 (`120L`) | `TOOL_VERSIONS_FILE` → `~/.tool-versions` → 저장소 `.tool-versions` 순으로 설정을 읽고, `$ASDF_DATA_DIR/$LT_LOCAL_PINS_FILE_NAME`의 로컬 핀 디렉터리까지 순회해 `asdf uninstall` 수행 | `TOOL_VERSIONS_FILE`, `~/.tool-versions`, 로컬 핀 기록 파일, `DRY_RUN` | 설치된 런타임 삭제, stdout 로그 |
| [`scripts/uninstall/02_remove_plugins.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/uninstall/02_remove_plugins.sh) | 제거 Phase 2: `asdf` 플러그인 조건부 제거 (`107L`) | 설치 시점 스냅샷의 `asdf_plugins_preexisting` 목록을 조회해 설치 전부터 있던 플러그인은 보존하고, 이 도구가 추가한 플러그인만 `asdf plugin remove` | `LT_PRIOR_STATE_FILE` 스냅샷, `asdf plugin list`, `DRY_RUN` | 도구 관리 플러그인 삭제 또는 보존 경고 로그 |
| [`scripts/uninstall/03_clean_env_vars.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/uninstall/03_clean_env_vars.sh) | 제거 Phase 3: 셸 rc 설정 줄 삭제 (`86L`) | `$LT_KNOWN_RC_FILES`의 모든 존재하는 rc 파일에서 설치 4단계가 쓴 줄을 `sed -i.bak`로 제거(원본 `.bak` 백업 보존) | `HOME`, `LT_KNOWN_RC_FILES`, `lt_env_var_defs`, `DRY_RUN` | 정리된 rc 파일 + `<rc>.bak` 백업 생성 |
| [`scripts/uninstall/04_remove_system_deps.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/uninstall/04_remove_system_deps.sh) | 제거 Phase 4: Homebrew 빌드 의존성 제거 (`47L`) | `$LT_BUILD_DEPS` 6종 중 설치된 포뮬러만 `brew uninstall` 시도(다른 패키지가 의존해 거부되면 오류 대신 스킵 안내) | `LT_BUILD_DEPS`, `brew list`, `DRY_RUN` | 공유되지 않는 빌드 포뮬러 제거, stdout 로그 |
| [`scripts/uninstall/05_purge_asdf_core.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/uninstall/05_purge_asdf_core.sh) | 제거 Phase 5: `asdf` 본체·데이터 디렉터리 조건부 삭제 (`136L`) | 스냅샷에서 `asdf_preexisting=false`일 때만 `brew uninstall asdf`, `asdf_data_dir_preexisting=false`일 때만 `rm -rf "$TARGET_ASDF_DATA_DIR"`("모르면 안 지움" 기본 안전). `~/.tool-versions` 삭제 후 전체 성공 시 스냅샷 파일 삭제(decision-8) | `LT_PRIOR_STATE_FILE`, `ASDF_DATA_DIR`, `DRY_RUN` | 조건부 `asdf`/`$ASDF_DATA_DIR`/`~/.tool-versions`/스냅샷 삭제, 스킵 시 수동 명령 안내 |
| [`scripts/uninstall/06_validate_teardown.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/uninstall/06_validate_teardown.sh) | 제거 Phase 6: 제거 잔재 검증 (`86L`) | `set -e` 없이 `command -v asdf`, `:$PATH:` 내 `$ASDF_DATA_DIR/shims`, `$JAVA_HOME`의 `$ASDF_DATA_DIR` 참조 여부를 점검 | 현재 셸 `PATH`, `JAVA_HOME`, `ASDF_DATA_DIR`, `DRY_RUN` | `OK`/`FAIL` 로그, 깨끗하면 exit `0`, 세션 캐시 잔재면 exit `1` |

##### F. `docs/` 기술 문서 · `spec/` 및 `tests/` 테스트 · `backlog/`

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`docs/architecture.md`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/docs/architecture.md) | 아키텍처 개요 (`82L`) | install/uninstall Phase 흐름과 스냅샷 안전장치 개입 지점을 Mermaid 다이어그램으로 기술 | 아키텍처 참조 | Mermaid 흐름도 문서 |
| [`docs/download-integrity-techniques.md`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/docs/download-integrity-techniques.md) | 다운로드 무결성/진위 검증 기법 조사 (`170L`) | SHA-256, PGP, 커밋 SHA 핀 등 검증 기법의 보장 범위와 POSIX sh/macOS 적용 가능성 평가 | TASK-116.1 조사 | m-11 의사결정 근거 문서 |
| [`docs/download-points-inventory.md`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/docs/download-points-inventory.md) | 원격 다운로드 지점 전수 매핑 (`94L`) | 저장소 내 모든 원격 fetch 지점을 "하드닝 대상" vs "통제 밖(신뢰 위임)"으로 분류 | TASK-116.2 감사 | 신뢰 경계 매핑표 |
| [`docs/hardcoded-paths-patterns.md`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/docs/hardcoded-paths-patterns.md) | 경로/환경변수 하드코딩 회귀 패턴 (`83L`) | 실제 회귀 버그 5건(TASK-57/61/65/70/78)의 diff에서 금지 리터럴 패턴 도출 | 과거 회귀 커밋 | `check-hardcoded-paths.sh` 규칙 명세 |
| [`docs/posix-sh-vs-bash-research.md`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/docs/posix-sh-vs-bash-research.md) | POSIX sh 유지 근거 조사 (`171L`) | SonarCloud `shelldre:S7688` 14건 계기로 POSIX sh vs bash 트레이드오프 비교(decision-19) | SonarCloud 분석 | 언어 정책 원자료 |
| [`docs/sed-portability-audit.md`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/docs/sed-portability-audit.md) | `sed` BSD/GNU 이식성 전수 감사 (`84L`) | 저장소 전체 `sed` 실제 호출 2곳의 `-i` 호환성 및 회귀 여부 감사(TASK-126) | 코드베이스 grep | 이식성 감사 보고서 |
| [`docs/shell-style-guide.md`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/docs/shell-style-guide.md) | POSIX sh 코딩 스타일 가이드 (`84L`, CC BY 3.0 2차 저작) | Google Shell Style Guide 시각 규칙 + POSIX sh 제약 + 함수 헤더 규약(decision-11) 정리 | 기여자 참조 | 코딩 컨벤션 기준 |
| [`spec/spec_helper.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/spec/spec_helper.sh) + 18개 `spec/*_spec.sh` | ShellSpec 단위·회귀 테스트 스위트 (**19파일, 228개 `It` 예제**) | 실제 `brew`/`asdf`를 건드리지 않고 모킹·`DRY_RUN=true`·로컬 bare git으로 검증: `lib_spec.sh`(146), `purge_asdf_core_spec.sh`(11), `validate_spec.sh`(9), `remove_plugins_spec.sh`(7), `validate_teardown_spec.sh`(6), `repo_override_spec.sh`(5), `select_spec.sh`(5), `bootstrap_asdf_spec.sh`(4), `clean_env_vars_spec.sh`(4), `entrypoints_spec.sh`(4), `install_plugins_spec.sh`(4), `main_entrypoints_spec.sh`(4), `set_globals_spec.sh`(4), `uninstall_runtimes_spec.sh`(4), `configure_shell_env_spec.sh`(3), `install_runtimes_spec.sh`(3), `remove_system_deps_spec.sh`(3), `install_system_deps_spec.sh`(2) | `shellspec` / `shellspec --shell dash` 실행 | 228개 테스트 PASS/FAIL 결과 및 exit code |
| [`tests/test_workspace.py`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/tests/test_workspace.py) | `scripts/workspace.py` pytest 스위트 (`970L`, **37개 테스트**) | 임시 가짜 HOME·로컬 bare 저장소 샌드박스에서 `status`/`link`/`bootstrap`/`capture`/`tools` 및 시스템 `python3(3.9)` 호환성 검증 + 커밋된 `workspace/{links,tools}.tsv`의 R1~R3·정합성 검사 | `uvx --with pytest pytest -q -p no:cacheprovider tests` | 37개 테스트 결과 및 exit code |
| [`backlog/`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/backlog) (`config.yml`, `readme.md`, `work-order.md` + 7개 하위 폴더) | 로컬 전용 Backlog.md 프로젝트 트래커 (`327`파일) | `filesystem_only: true`, `remote_operations: false`, `task_prefix: "task"`. `tasks/`(256건), `decisions/`(25건: `decision-1`~`24`, 최근 `decision-24`는 Python 전환 결정), `milestones/`(24건: `m-0`~`m-23`), `drafts/`(18건: `ltl` 지속 CLI·Python 전환 등), `docs/`(2건), `completed/`(1건), `archive/milestones/`(1건) | `backlog` CLI, `work_order.py` | 태스크/의사결정/마일스톤 마크다운 및 실행 순서표(`work-order.md` → 현재 대기 `TASK-179`) |

#### 1.4 연결된 CLI · 심볼릭 링크 및 특이사항

- **CLI 링크**: `~/githubs/bin/dev-toolchain` → `install.sh`, `~/githubs/bin/dev-toolchain-uninstall` → `uninstall.sh`.
- **추가 워크스페이스 심링크**: `~/.tool-versions` → `~/githubs/dev-tools/dev-toolchain/.tool-versions`, `~/githubs/freeride/dev-toolchain` → `../dev-tools/dev-toolchain`.
- **특이사항**:
  1. `README.md`에는 ShellSpec 예제 수가 `183개`로 기재돼 있으나, 실제 디스크 `spec/*.sh`의 `It` 블록은 총 **228개**입니다.
  2. `backlog/decisions/decision-24` 및 `draft-19`에서 향후 `install.sh` 진입점만 POSIX sh로 남기고 본체를 Python으로 전환하는 방향이 기록되어 있으며, `scripts/workspace.py`가 이미 표준 라이브러리 Python 3.9+ 호환으로 구현되어 있습니다.

---

### 2. `central-docs-collector` — 중앙 문서 · AI 프롬프트 통합 수집(평탄 + 저장소별) 및 검색 CLI

#### 2.1 개요

- **경로**: [`~/githubs/dev-tools/central-docs-collector`](file:///Users/coralstay/githubs/dev-tools/central-docs-collector)
- **Git**: `main` · 원격 `git@github.com:coralstay/central-docs-collector.git` · 최신 커밋 `27a91ca` (`2026-11-30`, `feat: launchd 자가 설치·상태관리, --git-push 추가 및 ruff 린트 0건 해소`) · 워킹트리 clean
- **목적**: `~/githubs`(및 형제 `~/github-gardenning`) 워크스페이스의 엔지니어링·보안·설계·의사결정 문서·Git 커밋 이력과 4대 글로벌 AI 경로(`~/.claude`, `~/.gemini`, `~/.codex`, `~/.cursor`)의 지침·전역규칙·메모리·스킬·훅·프롬프트 로그를 6대 관점 + **L0~L4 프롬프트·컨텍스트 계층**으로 분류해 [`~/central-docs`](file:///Users/coralstay/central-docs)에 평탄 사본 + `prompt-hierarchy/` + `references/` + 저장소별 `by-repo/<저장소>/` 트리로 동시 수집하고, `COVERAGE_AUDIT.md`·`--git-snapshot`/`--git-push`·macOS `launchd` 자가 설치/관리까지 제공하는 단일 스크립트 CLI 도구입니다.

#### 2.2 전체 디렉터리 트리 (최하단 말단 파일 기준)

```text
central-docs-collector/
├── .opensource/
│   └── ruff -> ~/githubs/opensource/in-use/ruff/0.16.5   # dev-toolchain sync 생성 외부 심링크
├── .gitignore                              # Python/ruff/pytest 캐시, *.pdf, *.epub, .opensource/ 제외
├── .mailmap                                # git 작성자 정규화(비어 있음)
├── .source-header.json                     # source-header 적용 범위 규칙
├── .tool-versions                          # python 3.12.13 + @oss python ruff 0.16.5
├── LICENSE                                 # GNU AGPL-3.0-only 전문
├── README.md                               # 프로젝트 소개 및 빠른 실행·launchd 설치 예시
├── central-docs-collector.py               # 핵심 수집·분류·L0~L4·감사·launchd·검색 CLI (7개 섹션, ruff 0건)
└── test_central_docs_collector.py          # 단위·통합·AST 정합성 검증 테스트 스위트 (26개 메서드, ruff 0건)
```

#### 2.3 전체 파일 역할 / 동작 / 입출력 표

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`central-docs-collector.py`](file:///Users/coralstay/githubs/dev-tools/central-docs-collector/central-docs-collector.py) | 메인 수집·추출·L0~L4 계층화·감사·`launchd` 관리·검색 CLI (stdlib 전용, `ruff` 0건) | CLI 인자를 해석해 `--test`(단독 테스트), `--install-launchd`/`--uninstall-launchd`/`--launchd-status`(macOS 스케줄러 관리), `-f`/`--find`(키워드 검색), 또는 기본 수집(사전 테스트 자동 실행 후 `collect_all()` 수행) 실행 | CLI 옵션(`-w`, `-t`, `-f`, `--test`, `--skip-test`, `--no-global`, `--include-tasks`, `--no-tasks`, `--clean-all`, `--git-snapshot`, `--git-push`, `--notify`, `--install-launchd`, `--uninstall-launchd`, `--launchd-status`, `--launchd-interval`), 워크스페이스(`~/githubs`+`~/github-gardenning`), `~/.claude`, `~/.gemini`, `~/.codex`, `~/.cursor` | `~/central-docs/` 평탄 복사 파일, `prompt-hierarchy/00-L0..04-L4/`, `references/`, `by-repo/<저장소>/00-L0..04-L4/{PROMPTS.md,GIT_LOG.md,REPO_SUMMARY.md}`, `PROMPT_HIERARCHY.md`, `DECISIONS_INDEX.md`, `COVERAGE_AUDIT.md`, 5종 프롬프트 아카이브(Append-only), `INDEX.md`, `MANIFEST.json`, 로컬 Git 스냅샷(+선택 push), LaunchAgent plist |
| [`test_central_docs_collector.py`](file:///Users/coralstay/githubs/dev-tools/central-docs-collector/test_central_docs_collector.py) | 단위·통합·문서-코드 AST 정합성 테스트 (6개 `TestCase` 클래스, **26개 테스트**, `ruff` 0건) | 하이픈 파일명을 `importlib`으로 동적 로드해 6개 영역 검증: ① 보안 필터(2), ② 분류(6), ③ 평탄 파일명(4), ④ E2E 수집(1), ⑤ 마크다운/AST 표 일치(4), ⑥ Codex/Cursor/L0~L4/Append-only/Git 로그/스냅샷/`launchd` 설치·상태·해제/`--git-push`(9) | `python3 -m unittest` 또는 `central-docs --test` | 26개 테스트 PASS/FAIL 출력, exit `0`/`1` |
| [`README.md`](file:///Users/coralstay/githubs/dev-tools/central-docs-collector/README.md) | 퀵스타트 안내 | 기본 수집, `--test`, `-f` 검색 실행 예시 및 `by-repo/`·`DECISIONS_INDEX.md` 구조 안내 | 마크다운 읽기 | 사용자 안내 |
| [`.tool-versions`](file:///Users/coralstay/githubs/dev-tools/central-docs-collector/.tool-versions) | 로컬 런타임·오픈소스 핀 | `python 3.12.13` 및 `# @oss python ruff 0.16.5` 선언 | `asdf`, `dev-toolchain sync` | `.opensource/ruff` 링크 생성 근거 |
| [`.source-header.json`](file:///Users/coralstay/githubs/dev-tools/central-docs-collector/.source-header.json) / [`.gitignore`](file:///Users/coralstay/githubs/dev-tools/central-docs-collector/.gitignore) / [`.mailmap`](file:///Users/coralstay/githubs/dev-tools/central-docs-collector/.mailmap) / [`LICENSE`](file:///Users/coralstay/githubs/dev-tools/central-docs-collector/LICENSE) | 저장소 메타·린트·라이선스 설정 | `source-header` 제외 규칙(`**/README.md` 등), 캐시/PDF/EPUB/`.opensource/` 무시, mailmap, AGPL-3.0-only 전문 | 각 도구 로드 | 린트/git/라이선스 정책 |

#### 2.4 `central-docs-collector.py` 내부 7개 섹션 및 핵심 함수·모델 요약

| 섹션 | 주요 구성요소 (상수·모델·함수) | 입력 → 처리 → 출력 |
| :--- | :--- | :--- |
| **[섹션 1] 사용자 설정** | `DEFAULT_WORKSPACE_DIR`, `DEFAULT_TARGET_DIR`, `CLAUDE_HOME`, `GEMINI_HOME`, `CODEX_HOME`, `CURSOR_HOME`, `MAX_FLAT_FILENAME_BYTES(240)`, `CATEGORY_META`, `DECISION_DIGEST_SUBCATS`, `LEGACY_PROJECT_ALIASES`, `SECRET_FILE_NAMES`/`SECRET_SUFFIXES`, 내부 메시지·Guardian·트라이비얼 명령 필터 | 전역 설정 상수 → 분류기·필터·저장소 귀속 규칙 제공 |
| **[섹션 2] 데이터 모델** | `@dataclass CollectedItem`(11필드), `@dataclass PromptRecord`(8필드) | 수집 파일 및 프롬프트 1건의 구조화 모델 |
| **[섹션 3] 보안·경로 필터** | `_nfc()`, `is_secret_or_blocked()`, `should_skip_path()`, `detect_project_name()`, `build_flat_filename()` | 파일 `Path` → macOS NFD→NFC 정규화, `.env`/토큰/인증서 차단, 프로젝트명 추론, UUID 8자리 축약 및 240B UTF-8 안전 절단(`~{sha1[:8]}`) |
| **[섹션 4] 파일 분류·스캔** | `classify_workspace_file()`, `scan_workspace()`, `_scan_claude_global()`, `_scan_antigravity_global()`(`config/rules/` 포함), `_scan_codex_global()`, `_scan_cursor_global()`, `scan_global_ai_dirs()` | 워크스페이스(`~/githubs` + 형제 `~/github-gardenning`) 및 `~/.claude`·`~/.gemini`·`~/.codex`·`~/.cursor` → 노이즈 폴더 프루닝 후 후보 리스트 |
| **[섹션 5] 프롬프트 추출기** | `_parse_timestamp()`, `_normalize_project_label()`, `_extract_user_text_from_claude_message()`, `_read_sqlite_readonly()`, `_extract_codex_text()`, `_normalize_cursor_project_slug()`, `extract_all_prompt_records()` | Claude + Antigravity + Codex(SQLite `mode=ro` + `sessions/*.jsonl`) + Cursor(`agent-transcripts/**/*.jsonl`) → 서브에이전트·Guardian review·내부 래퍼 제외 + 시간창 중복 제거 → 시계열 정렬 `list[PromptRecord]` |
| **[섹션 6] 아카이브·저장소별 구조·인덱스** | `compute_sha256()`, `format_size()`, `_to_file_uri()`, `_escape_md_table()`, `_wrap_markdown_code_block()`, `write_codex_memories_goals_archive()`, `write_extracted_prompt_archives()`, `_resolve_repo_bucket()`, `write_by_repo_structure_and_decisions_index()`, `generate_index_markdown()` | 5종 프롬프트 아카이브 + Codex 메모리/목표 아카이브 + `by-repo/<저장소>/` 트리 + `DECISIONS_INDEX.md` + `INDEX.md` 생성 |
| **[섹션 7] 메인 파이프라인·CLI** | `_validate_target_dir()`, `_clean_previous_managed_files()`, `collect_all()`, `run_keyword_search()`, `run_self_tests()`, `build_arg_parser()`, `main()` | 위험 타겟 경로 차단 → 이전 관리 파일/`by-repo/` 정리 → 복사·추출·`by-repo/`·`DECISIONS_INDEX.md`·`INDEX.md`·`MANIFEST.json` 기록 또는 `-f` 통합 검색 |

#### 2.5 연결된 CLI 및 특이사항

- **CLI 링크**: `~/githubs/bin/central-docs` → `../dev-tools/central-docs-collector/central-docs-collector.py`.
- **특이사항**:
  1. 기본 실행 시 수집 전에 자동으로 `run_self_tests(verbose=False)`를 실행하는 **자체 테스트 게이트**가 내장되어 있으며, `test_documentation_tables_match_code_ast()`가 파일 상단 주석의 변수/함수 명세표와 실제 Python AST가 100% 일치하는지 강제합니다.
  2. `~/githubs`를 기본 워크스페이스로 실행하면 형제 폴더인 [`~/github-gardenning`](file:///Users/coralstay/github-gardenning)의 마크다운 노트도 자동 동반 수집됩니다.

---

### 3. `source-header` — 소스 파일 머리 주석 YAML 프론트매터 린트 · 초기화 · pre-commit 도구

#### 3.1 개요

- **경로**: [`~/githubs/dev-tools/source-header`](file:///Users/coralstay/githubs/dev-tools/source-header)
- **Git**: **`task/TASK-42`** *(주의: `main` 아님)* · 원격 `git@github.com:coralstay/source-header.git` · 최신 커밋 `fe5a80e` (`2026-11-22`, `chore(backlog): TASK-42 PR 기록, DoD #3 체크`) · 워킹트리 clean
- **목적**: 소스 파일 자체의 최상단 주석 YAML 헤더(`--- ... ---`)를 프로젝트 상태 관리의 SSOT로 삼아, 23개 확장자(주석 접두사 `#`, `//`, `--`, 없음 `.md`)에 대해 19개 규칙 코드(`H001`/`H002`/`F001`~`F005`/`S001`/`D001`/`B1`~`B6`/`B8`/`B9`/`L1`/`L2`)를 검사하고, `git` 이력·`.mailmap`·`LICENSE`에서 메타데이터를 자동 유도·갱신하며, `.source-header.json` opt-in 기반 `pre-commit` 훅 진입점을 제공합니다.
- **표준화 규격**: 파일 하단 `본문 노트 표식`(`# ---- N` / `// ---- N` / `-- ---- N` + `======== 노트 ========`) 규격의 SSOT 저장소이기도 합니다.

#### 3.2 전체 디렉터리 트리 (최하단 말단 파일 기준)

```text
source-header/
├── .claude-code-agile-hooks/
│   └── coverage-log.jsonl                  # (gitignore) 커버리지 게이트 실행 로그 (5줄)
├── .claude-code-agile-hooks.json           # pytest/pytest-cov 명령, testFirst 글롭, humanSigners 설정
├── .coverage                               # (gitignore) pytest-cov 바이너리 측정 파일
├── .gitignore                              # Python/캐시/커버리지/.claude-code-agile-hooks/ 제외
├── .mailmap                                # git 작성자 정규화(비어 있음)
├── .source-header.json                     # 이 저장소의 source-header 대상 include/exclude 설정
├── .tool-versions                          # python 3.12.13 + @oss python ruff 0.16.5
├── LICENSE                                 # GNU AGPL-3.0-only 전문
├── README.md                               # 헤더 형식, 19개 규칙, status 전이, 본문 노트 표식, ruff ERA001 가이드 (328L)
├── coverage.xml                            # (gitignore) Cobertura 형식 커버리지 리포트
├── source-header.py                        # 단일 파일 표준 라이브러리 CLI 도구 (1,200L)
├── test_source_header.py                   # 핵심 기능·규칙·git·mailmap·훅·노트표식 테스트 스위트 (1,354L, 84개 테스트)
├── test_backlog_cleanup.py                 # TASK-42 브랜치 병합·백로그 카드 정리 검증 테스트 (141L, 10개 테스트)
├── templates/                              # 6개 언어별 주석 설명 포함 시작 템플릿
│   ├── go.go                               # // 접두사 Go 템플릿 + 본문 노트 표식 예시
│   ├── markdown.md                         # 접두사 없는 일반 --- YAML 프론트매터 템플릿
│   ├── python.py                           # #!/usr/bin/env python3 + # 접두사 템플릿 + 노트 표식
│   ├── shell.sh                            # #!/usr/bin/env bash + # 접두사 템플릿 + 노트 표식
│   ├── sql.sql                             # -- 접두사 SQL 템플릿 + 노트 표식
│   └── typescript.ts                       # // 접두사 TypeScript 템플릿 + 노트 표식
└── backlog/                                # Backlog.md 트래커 (총 59파일)
    ├── config.yml                          # project_name: source-header, check_active_branches: true
    ├── work-order.md                       # 대기 태스크 6건(TASK-14, 26, 27, 28, 35, 36) 순서표
    ├── tasks/                              # 31개 카드 (도구 1·2·6단계, 전 저장소 1·2차 헤더 적용 카드)
    ├── drafts/                             # 5개 초안 (draft-1, 3, 9, 11, 14)
    ├── decisions/                          # (비어 있음)
    ├── docs/                               # (비어 있음)
    ├── milestones/                         # (비어 있음)
    └── archive/
        ├── tasks/                          # 11개 보관 카드 (TASK-17~22 upkeep 이관 등)
        ├── drafts/                         # 10개 보관 초안
        └── milestones/                     # (비어 있음)
```

#### 3.3 그룹별 디렉터리 · 말단 파일 역할 / 동작 / 입출력 표

##### A. 핵심 CLI · 테스트 · 설정

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`source-header.py`](file:///Users/coralstay/githubs/dev-tools/source-header/source-header.py) | 메인 YAML 헤더 검증·유도·갱신·훅 CLI (`1,200L`, Python 3.12 stdlib) | ① 파서(`parse_frontmatter`, `agile-hooks` `work_order.py` 사본)·`extract_header()`·`render_header()`(고정 `FIELD_ORDER` 유지) ② 10개 규칙 함수(`RULES`: 필수/빈값 `F001`/`F005`, 미지필드 `F002`, 타입 `F003`/`F004`, 상태 `S001`, 날짜 `D001`, 수명주기 `B1`~`B3`, 날짜순서 `B4`, SPDX 파서·`LICENSE` 대조 `B5`/`L1`/`L2`, `THIRD_PARTY_NOTICES.md` 대조 `B6`, staged 본문 변경 신선도 `B8`) ③ 6개 서브커맨드: `lint [paths] [--staged\|--since REF] [--strict]`, `init [paths] [--license]`, `fix --staged`(부분 staged는 `B9` 차단), `status [--status] [--task]`, `new <path> --title ...`, `hook pre-commit`(`.source-header.json` opt-in 확인 후 `fix --staged` → `lint --staged`) | CLI 서브커맨드·플래그, 대상 파일 또는 git 인덱스(`git show :rel`), `HEAD:rel`, `.source-header.json`, 저장소 `LICENSE`·`.mailmap`·`THIRD_PARTY_NOTICES.md` | `path:line: level: msg (code)` 컴파일러식 출력(`lint`/`fix`), `STATUS FILE TASK UPDATED` 표(`status`), 파일 헤더 삽입/갱신+`git add`(`init`/`fix`/`new`), exit `0`(통과)/`1`(규칙 오류)/`2`(인자·경로·ref 오류) |
| [`test_source_header.py`](file:///Users/coralstay/githubs/dev-tools/source-header/test_source_header.py) | 핵심 기능 전수 테스트 스위트 (`1,354L`, **84개 테스트**) | 임시 디렉터리(`TempDirCase`) 및 임시 git 저장소(`GitCase`)에서 추출/렌더, `agile-hooks` 파서 동일성, 19개 규칙 코드, `--staged`/`--since`, `init` 멱등성·mailmap, `fix --staged` 부분 스테이지 차단(`B9`), `status`/`new`, `templates/` 및 자기자신 dogfooding·`ruff` 통과, `hook pre-commit`, 심링크 실행, 본문 노트 표식 간섭 없음 검증 | `pytest` 또는 `python3 -m unittest` | 84개 테스트 결과 및 exit code |
| [`test_backlog_cleanup.py`](file:///Users/coralstay/githubs/dev-tools/source-header/test_backlog_cleanup.py) | TASK-42 이력·백로그 정리 검증 테스트 (`141L`, **10개 테스트**) | 실제 저장소의 `git` 이력(`task/TASK-4`·`25`·`20` 커밋 조상 여부, `Plan-Approved` 보존)과 백로그 카드 상태/증거/아카이브 이동, `source-header lint --strict .` 통과 여부 검증 | 현재 저장소 `.git` 및 `backlog/` | 10개 테스트 결과 및 exit code |
| [`README.md`](file:///Users/coralstay/githubs/dev-tools/source-header/README.md) | 규격서 및 사용 가이드 (`328L`) | 확장자-주석 접두사 표, 필수/선택 필드 16종, 규칙 코드 19종, 5단계 `status` 전이, CLI/pre-commit 사용법, 본문 노트 표식(`---- N` + `======== 노트 ========`) 규격, 기존 주석 변환 규칙, `ruff ERA001` 충돌 해결책 문서화 | 사람·에이전트 참조 | 규격 문서 |
| [`.claude-code-agile-hooks.json`](file:///Users/coralstay/githubs/dev-tools/source-header/.claude-code-agile-hooks.json) | Agile 훅 테스트·커버리지 게이트 설정 | `testCommand`, `coverageCommand`(pytest-cov XML+term-missing), `testFirst`(`source-header.py` ↔ `test_*.py`), `humanSigners` 정의 | `claude-code-agile-hooks` 훅 실행 | 테스트/커버리지 게이트 적용 및 `.coverage`/`coverage.xml`/`.claude-code-agile-hooks/coverage-log.jsonl` 산출 |
| [`.source-header.json`](file:///Users/coralstay/githubs/dev-tools/source-header/.source-header.json) / [`.tool-versions`](file:///Users/coralstay/githubs/dev-tools/source-header/.tool-versions) / [`.gitignore`](file:///Users/coralstay/githubs/dev-tools/source-header/.gitignore) / [`.mailmap`](file:///Users/coralstay/githubs/dev-tools/source-header/.mailmap) / [`LICENSE`](file:///Users/coralstay/githubs/dev-tools/source-header/LICENSE) | 저장소 설정·런타임 핀·라이선스 | `source-header` opt-in 활성화(`README.md`까지 포함 검사!), `python 3.12.13` + `@oss ruff 0.16.5`, 캐시·커버리지 산출물 제외, AGPL-3.0-only 원문 | 각 도구 로드 | 린트 대상 선택 및 저장소 규칙 |

##### B. `templates/` 언어별 헤더 템플릿 (6종) 및 `backlog/`

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`templates/`](file:///Users/coralstay/githubs/dev-tools/source-header/templates) | 6개 언어용 복사-사용 시작 템플릿 디렉터리 | 모든 템플릿이 필수/선택 필드 인라인 YAML 주석과(Markdown 제외) 본문 노트 표식 예시를 포함하며 `test_source_header.py`가 유효성을 자동 검사 | 새 파일 작성 시 복사 | 표준 준수 헤더 초안 |
| [`templates/python.py`](file:///Users/coralstay/githubs/dev-tools/source-header/templates/python.py) | Python 템플릿 | `#!/usr/bin/env python3` + `# ---` 블록 + `def main()` `# ---- 1` + `# ======== 노트 ========` | 복사 후 편집 | Python 표준 소스 파일 |
| [`templates/shell.sh`](file:///Users/coralstay/githubs/dev-tools/source-header/templates/shell.sh) | Shell 템플릿 | `#!/usr/bin/env bash` + `# ---` 블록 + `set -euo pipefail  # ---- 1` + 노트 구역 | 복사 후 편집 | Shell 표준 스크립트 |
| [`templates/go.go`](file:///Users/coralstay/githubs/dev-tools/source-header/templates/go.go) | Go 템플릿 | `// ---` 블록 + `package example  // ---- 1` + `// ======== 노트 ========` | 복사 후 편집 | Go 표준 소스 파일 |
| [`templates/typescript.ts`](file:///Users/coralstay/githubs/dev-tools/source-header/templates/typescript.ts) | TypeScript 템플릿 | `// ---` 블록 + `export const main = ...  // ---- 1` + 노트 구역 | 복사 후 편집 | TS/JS 표준 소스 파일 |
| [`templates/sql.sql`](file:///Users/coralstay/githubs/dev-tools/source-header/templates/sql.sql) | SQL 템플릿 | `-- ---` 블록 + `select 1;  -- ---- 1` + `-- ======== 노트 ========` | 복사 후 편집 | SQL/Lua 표준 파일 |
| [`templates/markdown.md`](file:///Users/coralstay/githubs/dev-tools/source-header/templates/markdown.md) | Markdown 템플릿 | 1번 줄 접두사 없는 `--- ... ---` YAML 프론트매터(본문 노트 표식 없음) | 복사 후 편집 | Markdown 표준 문서 |
| [`backlog/`](file:///Users/coralstay/githubs/dev-tools/source-header/backlog) (`config.yml`, `work-order.md`, `tasks/` 31, `drafts/` 5, `archive/` 21) | 전 워크스페이스 `source-header` 롤아웃 백로그 | `config.yml`(`check_active_branches: true`), `work-order.md`(대기 6건: `ebpf-wire-to-code-tracer`·`handcrafted-python`·`dev-toolchain` 노트 변환·`.githooks` 확대 등), 완료/아카이브 카드 관리 | `backlog` CLI, `work_order.py` | 태스크/초안/아카이브 카드 및 실행 순서표 |

#### 3.4 연결된 CLI 및 특이사항

- **CLI 링크**: `~/githubs/bin/source-header` → `../dev-tools/source-header/source-header.py` (`coding-agent-git-commit-tool`의 `.githooks/pre-commit.d/20-source-header`가 호출하는 진입점).
- **특이사항**:
  1. 현재 워킹 디렉터리가 `main`이 아닌 **`task/TASK-42` 브랜치**에 체크아웃되어 있습니다(워킹트리는 clean).
  2. `README.md` 21번 줄에는 "이 저장소에는 아직 `LICENSE` 파일이 없다"는 과거 문장이 남아 있으나, 실제로는 `LICENSE`(AGPL-3.0-only) 파일이 존재하고 324번 줄에도 `LICENSE`가 문서화되어 있습니다.
  3. 다른 저장소들과 달리 이 저장소의 `.source-header.json`은 `**/README.md`를 제외하지 않아 `README.md` 자체도 YAML 헤더를 보유·검증합니다.

---

### 4. `ebpf-wire-to-code-tracer` (`kray`) — 7계층 나노초 커널 관측 데몬 · 시뮬레이터 · CLI

#### 4.1 개요

- **경로**: [`~/githubs/dev-tools/ebpf-wire-to-code-tracer`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer)
- **루트 심볼릭 링크**: [`~/githubs/ebpf-wire-to-code-tracer`](file:///Users/coralstay/githubs/ebpf-wire-to-code-tracer) → `dev-tools/ebpf-wire-to-code-tracer` (구 루트 경로 호환 및 문서 내부 링크 유지용)
- **Git**: `main` · 원격 `git@github.com:coralstay/ebpf-wire-to-code-tracer.git` · 최신 커밋 `7acc271` (`2026-11-04`, `docs: add industry eBPF comparison and 11 real-world application scenarios to README`) · **미커밋 변경 41건** (`36 M`, `5 ??`: `kray/catalog_100.py`, `references/`, `ai_diagnosis.json`, `trace_output.{dot,svg}`)
- **목적**: 물리 NIC 도착(L2 XDP) → IP 라우팅(L3) → TCP/UDP/UNIX(L4) → 소켓 버퍼 체류·메모리 복사·페이지 폴트·블록 I/O(L5) → Futex·스레드 풀 핸드오프·CPU 런큐 대기(L6) → 스트립된 공유 라이브러리 포함 유저 함수 실행(L7 Uprobe/16단 Shadow Stack) → Egress 송신까지 <strong>단일 64비트 `req_id`</strong>로 상관 추적하는 Rocky Linux 9.8(`5.14.0-687.10.1.el9_8.0.1.aarch64`) 타겟 eBPF 관측성 플랫폼입니다.
- **이중 실행 아키텍처**: ① Linux 타겟 VM에서 `libbpf` CO-RE Skeleton(`tracer_daemon`, `test_progs`)으로 실제 커널 실행 ② macOS 호스트에서 `mock_bpf_runtime.h` + `kernel_sim_harness.c`(`libtracer_kernel_sim.dylib`)로 동일 BPF 소스를 네이티브 컴파일해 단위·통합 검증 및 `tracer_agent.py` 시각화 수행.

#### 4.2 전체 디렉터리 트리 (최하단 말단 파일 기준)

```text
ebpf-wire-to-code-tracer/   (← ~/githubs/ebpf-wire-to-code-tracer 심링크 대상)
├── .opensource/
│   ├── bcc -> ~/githubs/opensource/in-use/bcc/v0.34.0
│   ├── bpftool -> ~/githubs/opensource/in-use/bpftool/v7.8.1
│   └── libbpf -> ~/githubs/opensource/in-use/libbpf/v1.8.0
├── .gitignore                              # references/* 대용량·빌드 산출물(*.o/*.so/*.dylib/*.skel.h)/archive/ 제외
├── .tool-versions                          # @oss cpp: libbpf v1.8.0, bpftool v7.8.1, bcc v0.34.0
├── Dockerfile                              # Rocky Linux 9 컨테이너 빌드 정의 (구 test_harness.sh 참조 주의)
├── LICENSE                                 # GNU AGPL-3.0-only (유저 공간 도구)
├── LICENSE.GPL-2.0                         # GNU GPL-2.0 (커널 eBPF 프로그램 듀얼 라이선스)
├── Makefile                                # BPF·스켈레톤·데몬·셀프테스트·목업·시뮬레이터 통합 빌드
├── README.md                               # 10-Book 통합 마스터 명세서 (11,137L — 구 PROMPT_SPEC.md=Book IX 포함)
│
├── progs/                                  # [Kernel eBPF 마이크로 모듈: 총 54개 훅, CO-RE]
│   ├── Makefile                            # 개별 *.bpf.o, *.skel.h 및 tracer_modular_combined.bpf.o 빌드
│   ├── kray_common.h                       # 공용 64B 이벤트·16개 BPF 맵·락프리 64-슬롯 핸드오프 링·헬퍼 (645L)
│   ├── tracer_l2_xdp.bpf.c                 # L2 XDP/netif/net_dev_queue/net_dev_xmit (4훅, 712L)
│   ├── tracer_l3_ip.bpf.c                  # L3 ip_rcv/ipv6_rcv/ip_output/ip6_output/icmp_rcv/arp_rcv (6훅, 505L)
│   ├── tracer_l4_tcp.bpf.c                 # L4 TCP/UDP/UNIX 송수신, inet_sock_set_state, retransmit, kfree_skb (14훅, 1,098L)
│   ├── tracer_l5_syscall.bpf.c             # L5 tcp/udp_recvmsg, copy_datagram, mm_fault, epoll, read/write, block_rq (21훅, 936L)
│   ├── tracer_l6_sched.bpf.c               # L6 futex enter/exit, fork, sched_waking/wakeup/switch (6훅, 311L)
│   └── tracer_l7_uprobe.bpf.c              # L7 uprobe entry, ret_insn, uretprobe return (3훅, 274L)
│   # (+ 빌드 산출물: progs/*.bpf.o 6개, 루트 tracer_kernel_bpf.o)
│
├── tracer_kernel.c                         # progs/kray_common.h + 6개 *.bpf.c 단일 통합 래퍼 (34L)
├── kray_bpf_core_compat.h                  # BCC 매크로 -> libbpf CO-RE BTF & RHEL9 trace_event_raw_* 브리지 (132L)
├── mock_bpf_runtime.h                      # macOS/유저공간용 BPF 맵·링버퍼·장애주입 에뮬레이션 런타임 (535L)
├── kernel_sim_harness.c                    # tracer_kernel.c를 KRAY_USER_SIM으로 노출하는 C 하네스 (1,118L -> libtracer_kernel_sim.dylib)
│
├── tracer_daemon.c                         # 프로덕션 C eBPF 텔레메트리 데몬 진입점 (610L)
├── daemon/                                 # C 데몬 기능별 모듈 헤더 (4종)
│   ├── daemon_types.h                      # 설정 구조체, 원자 카운터, 시그널 핸들러 (106L)
│   ├── daemon_preflight.h                  # 권한·BTF·Cgroups v2 메모리·ELF/eh_frame 심볼/RET 오프셋 해석 (876L)
│   ├── daemon_sweeper.h                    # 고아 XDP 청소 및 30초 TTL 유휴 플로우 스위퍼 (62L)
│   └── daemon_formatter.h                  # ARM64 메모리 배리어·링버퍼 소비자·ANSI/JSON 출력·병목 판정 (466L)
│
├── mock_server.cpp                         # 멀티스레드 C++17 HTTP/TCP 서버(I/O->CondVar->Worker 풀) (420L -> mock_server)
├── libcrypto_mock.cpp                      # strip 대상 공유 라이브러리 타겟 (34L -> libcrypto_mock.so)
│
├── krayctl                                 # 휴먼 오퍼레이터 Pure Python 3 CLI 진입점 (101L)
├── kray/                                   # Zero-.sh 파이썬 컨트롤 플레인 패키지 (6모듈)
│   ├── __init__.py                         # 버전, VM 타겟 env, BSD <sysexits.h> 코드, ANSI 컬러 (33L)
│   ├── catalog_100.py                      # 100개 실전 단일-VM 실습/장애 시나리오 선언 카탈로그 (953L, untracked)
│   ├── help_docs.py                        # 서브커맨드 도움말, 매뉴얼, 리눅스 네이티브 치트시트 (254L)
│   ├── host_ops.py                         # 호스트 측 rsync/ssh(shell=False) 오케스트레이션 및 install/uninstall (404L)
│   ├── remote_target.py                    # 타겟 Rocky 9.8 VM 내부 네이티브 빌드·트레이스·검증 엔진 (875L)
│   └── verify_scenarios.py                 # `krayctl verify` 시나리오 조회·단건/배치 실행기 (188L)
│
├── kray_proto_dissector.py                 # 22종 네트워크/L7 프로토콜 비트 단위 파서 + 242종 퍼징 방어 (1,931L)
├── tracer_agent.py                         # 통합 유저공간 엔진(상관분석, 3티어 심볼화, Graphviz, HTML 대시보드, TUI, MCP/REST) (3,998L)
│
├── test_progs.c                            # 리눅스 업스트림 스타일 네이티브 C BPF 셀프테스트 러너 (376L, 7개 테스트)
├── test_verification_suite.py              # TEST-01~24 아키텍처·시뮬레이터 마스터 통합 검증 (2,414L, 24개 테스트)
├── test_all_command_scenarios.py           # 110개 CLI 명령어 시나리오 전수 검증 (675L, 59개 메서드)
├── test_cli_standards.py                   # TLPI/POSIX/sysexits CLI 규격 검증 (159L, 9개 테스트)
├── test_failure_conditions.py              # FAIL-01~08 장애 모드·하드닝 검증 (687L, 8개 테스트)
├── test_live_packets.py                    # 실제 소켓 패킷 송수신·22종 프로토콜 검증 (806L, 23개 테스트)
│
├── [트레이스·진단 산출물 16종]
│   ├── ai_diagnosis{,_baseline,_overflow,_patched,_zoom}.json   # 5개 시나리오별 AI 진단 JSON
│   ├── trace_{output,baseline,overflow,patched,zoom}.{dot,svg}  # 10개 Graphviz 토폴로지 DOT/SVG 쌍
│   └── trace_dashboard.html                                     # 인터랙티브 7계층 HTML 대시보드
│
└── references/                             # 기술 명세·아키텍처·감사·세션 아카이브 및 외부 참조 저장소 (untracked)
    ├── README.md                           # 6대 필라 + 외부 참조 마스터 카탈로그 (66L)
    ├── failure_conditions_20_iterations_report.json  # 20회 연속 장애 검증 실측 JSON 리포트
    ├── BPF-성능-분석-도구.pdf              # (gitignore) Brendan Gregg 원서 PDF (246MB)
    ├── specifications/                     # [Pillar 1] 01_protocol_rfcs_and_framing.md, 02_telemetry_contracts_and_w3c.md, 03_iana_assigned_numbers_matrix.md (3파일)
    ├── kernel_architecture/                # [Pillar 2] 01_skb_lifecycle.. ~ 05_rhel9_drop_reasons.. (5파일)
    ├── ebpf_internals/                     # [Pillar 3] 01_verifier_rules.. ~ 03_rhel9_multi_attach.. (3파일)
    ├── runtime_abi/                        # [Pillar 4] 01_elf_dwarf.. ~ 03_aarch64_unwind_safe_uprobes.. (3파일)
    ├── audit_and_verification/             # [Pillar 5] 01_live_ebpf_vs_harness_audit.md, 02_verification_history_and_postmortem.md (2파일)
    ├── experiment_archives/                # [Pillar 6] 00_MASTER.. ~ 03_audit_session.. (4 MD) + raw_transcripts/ (3 JSONL)
    └── [외부 참조 저장소 10종 (gitignore)]  # rocky9.8-kernel(101,890파일), ebpf-docs-master(1,292), bcc-libbpf-tools(223), xdp-tutorial(113), coroot-node-agent(66), bpftrace(64), libbpf-bootstrap(61), grafana-beyla(25), upstream-kernel-bpf-docs(9), bpf-core-and-verifier-guides(4 HTML)
```

#### 4.3 그룹별 디렉터리 · 말단 파일 역할 / 동작 / 입출력 표

##### A. 커널 eBPF 마이크로 모듈 (`progs/`) 및 호환/시뮬레이션 하네스

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`progs/kray_common.h`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/progs/kray_common.h) | 공통 구조체·BPF 맵·헬퍼 헤더 (`645L`) | 64B packed `kray_event_t`, 16B `kray_runtime_cfg_t`, `flow_key_t`(16B), `flow_state_t`, `tid_ctx_t`(16단 Shadow Stack 포함), 64-슬롯 락프리 `handoff_ring_t` 및 16개 BPF 맵(`runtime_config_map`, `ingress/egress_flow_map`, `active_ctx_map`, `pending_handoff_map`, `skb_egress_map`, `inflight_bio_map`, `ipv6_addr_map`, `req_meta_map`, `flow_meta_map`, `sock_req_map`, `sock_role_map`, `events` 64KB RingBuf, `drop_cnt_map`, `uprobe_rate_limit_map`, `kprobe_recursion_guard`), `emit_kray_event()`/`publish_handoff_slot_ex()`/`claim_handoff_slot()` 정의 | `KRAY_BPF_CORE` / `KRAY_USER_SIM` / `KRAY_USER_DAEMON` / BCC 빌드 매크로 | 모든 `progs/*.bpf.c`·`tracer_daemon.c`·`kernel_sim_harness.c`의 단일 ABI 정의 |
| [`progs/tracer_l2_xdp.bpf.c`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/progs/tracer_l2_xdp.bpf.c) | L2 NIC Ingress/Egress BPF 모듈 (`712L`, **4훅**) | `xdp_ingress_filter`(802.1Q/802.1ad VLAN 언래핑, 페이로드 판별, 64비트 `req_id` 채번, TCP RST 퇴거), `tp/net/netif_receive_skb`, `tp/net/net_dev_queue`, `tp/net/net_dev_xmit`로 L2 양방향 타임스탬프 계측 | XDP 프레임(`xdp_md`), `sk_buff` 커널 트레이스포인트, `runtime_config_map` | `ingress_flow_map`·`egress_flow_map` 갱신, `LAYER_INGRESS_NIC`/`LAYER_EGRESS_NIC` 링버퍼 이벤트 |
| [`progs/tracer_l3_ip.bpf.c`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/progs/tracer_l3_ip.bpf.c) | L3 IP/ICMP/ARP BPF 모듈 (`505L`, **6훅**) | `kprobe/ip_rcv`, `ipv6_rcv`(확장 헤더 언롤링), `ip_output`, `ip6_output`, `icmp_rcv`, `arp_rcv`에서 라우팅·단편화·Netfilter 구간 지연 계측 및 IPv6 32비트 폴딩 해시(`ipv6_addr_map`) 기록 | 커널 `sk_buff` / `sock` 인자 | `flow_state_t` L3 타임스탬프 갱신, `OSI_L3_IP` 이벤트 |
| [`progs/tracer_l4_tcp.bpf.c`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/progs/tracer_l4_tcp.bpf.c) | L4 전송계층 TCP/UDP/UNIX BPF 모듈 (`1,098L`, **14훅**) | `tcp_v4_rcv`/`tcp_v6_rcv`, `tp/sock/inet_sock_set_state`(연결 수명주기), `tp/tcp/tcp_retransmit_skb`, `tp/skb/kfree_skb`(`reason > 2` 드롭 사유 귀속), `__tcp_transmit_skb`, `udp{,v6}_rcv`, `udp{,v6}_sendmsg`(enter/ret), `unix_stream_{recv,send}msg` 계측 | 커널 `sk_buff`, `sock`, `msghdr`, tracepoint 컨텍스트 | `ingress/egress_flow_map`, `skb_egress_map`, `sock_req_map`, `OSI_L4_TCP`·`FLAG_SKB_DROP`/`FLAG_TCP_RETRANSMIT` 이벤트 |
| [`progs/tracer_l5_syscall.bpf.c`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/progs/tracer_l5_syscall.bpf.c) | L5 소켓 큐·메모리 복사·블록 I/O BPF 모듈 (`936L`, **21훅**) | `tcp_recvmsg`(enter/ret, `sk_rcvbuf` 체류 `dwell_ns` 산출), `sys_enter_read`, `skb_copy_datagram_iovec`/`iter` retprobe, `handle_mm_fault`(페이지 폴트 카운트), `epoll_pwait`/`epoll_wait`(enter/exit), `sys_{enter,exit}_write`, `tcp_sendmsg`(enter/ret, 스트리밍 TX 추적), `udp{,v6}_recvmsg`(enter/ret), `block_rq_{insert,issue,complete}` 계측 | 소켓/시스템콜/블록 I/O 커널 이벤트 | `active_ctx_map`, `inflight_bio_map`, `OSI_L4_SOCKET`/`OSI_L5_SYSCALL_MEM` 이벤트 |
| [`progs/tracer_l6_sched.bpf.c`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/progs/tracer_l6_sched.bpf.c) | L6 Futex · 스레드 핸드오프 · 스케줄러 BPF 모듈 (`311L`, **6훅**) | `sys_{enter,exit}_futex`(락 대기 및 핸드오프 슬롯 발행), `sched_process_fork`, `sched_waking`, `sched_wakeup`, `sched_switch`(워커 스레드 `req_id` 인계, 런큐 대기 `runqlat`, 코어 마이그레이션, 누적 Off-CPU 시간 `acc_off_cpu_ns` 산출) | `syscalls`/`sched` tracepoint 이벤트 | `pending_handoff_map`, `active_ctx_map`, `OSI_L6_PRE_COMPUTE` 이벤트 |
| [`progs/tracer_l7_uprobe.bpf.c`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/progs/tracer_l7_uprobe.bpf.c) | L7 유저 함수 ALU Shadow Stack BPF 모듈 (`274L`, **3훅**) | `trace_uprobe_entry`(핸드오프 슬롯 클레임, 16단 Shadow Stack push, `acc_off_cpu_ns` 스냅샷, 10k/s 적응형 속도 제한), `trace_uprobe_ret_insn`(ARM64 unwind-safe RET 인스트럭션 uprobe), `trace_uprobe_return`(uretprobe 트램펄린 IP 왜곡 보정 및 순수 연산 시간 계산) | 유저 공간 `pt_regs` + attach cookie | `active_ctx_map` Shadow Stack 갱신, `LAYER_USER_FUNC`/`OSI_L7_APP` 이벤트 |
| [`progs/Makefile`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/progs/Makefile) | 마이크로 BPF 모듈 빌드 규칙 (`43L`) | `clang -target bpf -mcpu=v3 -DKRAY_BPF_CORE`로 6개 `*.bpf.o` 컴파일, `bpftool`로 `*.skel.h` 및 `tracer_modular_combined.bpf.o` 링크 | `progs/*.bpf.c`, `kray_common.h`, `vmlinux.h` | `progs/*.bpf.o`, `progs/*.skel.h`, `tracer_modular_combined.bpf.o` |
| [`tracer_kernel.c`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/tracer_kernel.c) | 단일 컴포짓 BPF 래퍼 (`34L`) | `progs/kray_common.h`와 6개 `progs/tracer_l*.bpf.c`를 순서대로 `#include`해 통합 오브젝트·시뮬레이터 간 100% 동일 소스 보장 | C/BPF 컴파일러 입력 | `tracer_kernel_bpf.o` / `libtracer_kernel_sim.dylib` 단일 번역 단위 |
| [`kray_bpf_core_compat.h`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/kray_bpf_core_compat.h) | BCC → libbpf CO-RE 변환 헤더 (`132L`) | BCC 스타일 `TRACEPOINT_PROBE`, `BPF_LRU_HASH`, `BPF_RINGBUF_OUTPUT` 매크로를 Rocky 9.8 `vmlinux.h` 기반 `trace_event_raw_*` 및 BTF 맵 선언으로 매핑 | `#ifdef KRAY_BPF_CORE` 빌드 | 표준 libbpf CO-RE BPF ELF 섹션 |
| [`mock_bpf_runtime.h`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/mock_bpf_runtime.h) | 유저공간 BPF 에뮬레이션 런타임 (`535L`) | BPF 맵/PerCPU 배열/링버퍼, 가상 시계(`g_sim_clock_ns`), 컨텍스트(`pid_tgid`/`cpu_id`), 링버퍼 포화 장애 주입을 유저공간 C로 에뮬레이트 | `#define KRAY_USER_SIM 1` 빌드 | macOS/Linux 유저공간에서 실행 가능한 BPF 훅 API |
| [`kernel_sim_harness.c`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/kernel_sim_harness.c) | 네이티브 C 시뮬레이션 공유 라이브러리 하네스 (`1,118L`) | `tracer_kernel.c`를 `KRAY_USER_SIM`으로 품고 Python `ctypes`용 `sim_*` API 25종(`sim_reset_all`, `sim_run_full_wire_to_code_pipeline`, `sim_tcp_v4_ingress_pipeline`, `sim_uprobe_call`, `sim_ipv6_tcp_pipeline`, `sim_unix_stream_pipeline`, `sim_udp_unconnected_pipeline` 등)을 export | `make sim-lib` 빌드, Python `ctypes` 호출 | `libtracer_kernel_sim.{dylib,so}` 공유 라이브러리, 시뮬레이션 `kray_event_t` 스트림 |

##### B. 프로덕션 C 데몬 (`tracer_daemon.c` · `daemon/`) 및 C++ 목업 타겟

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`tracer_daemon.c`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/tracer_daemon.c) | 프로덕션 C eBPF 데몬 진입점 (`610L`) | `getopt_long`으로 `-p`/`-t`/`-L`/`-i`/`-b`/`-s`/`-o`/`-m`/`-d`/`-c`/`-j`/`-v`/`-V`/`-h` 파싱→사전 점검→`tracer_kernel.skel.h` 로드(선택 계층 `-L` 시 불필요 훅 autoload 차단)→XDP/Uprobe(심볼·`.eh_frame` RET 오프셋) 부착→링버퍼 폴링+스위퍼 루프→종료 시 안전 탈착 및 `[VERDICT]` 병목 진단 요약 출력 | CLI 옵션, 커널 링버퍼 `kray_event_t`, 시그널(`SIGINT`/`SIGTERM`/`SIGHUP`) | `stdout` 텔레메트리(ANSI 컬러 또는 `-j` 순수 JSON Lines), `stderr` 배너·진단·`[VERDICT]` 요약, `<sysexits.h>` exit code(`0`/`64`/`69`/`71`/`77`) |
| [`daemon/daemon_types.h`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/daemon/daemon_types.h) | 데몬 상태·설정·시그널 헤더 (`106L`) | `struct daemon_cfg`, 전역 설정·원자 시퀀스/드롭 카운터, 시그널 핸들러(`sig_handler`) 선언 | `tracer_daemon.c` 포함 | 공유 런타임 상태 구조체 |
| [`daemon/daemon_preflight.h`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/daemon/daemon_preflight.h) | 사전 점검 & ELF/DWARF `.eh_frame` 해석 헤더 (`876L`) | `has_ebpf_capabilities()`, Cgroups v2 `memory.max`/`memory.current` 헤드룸(`<64MB`) 가드, `/sys/kernel/btf/vmlinux` 및 `bpffs` 점검, `.symtab`/`.dynsym` 심볼 오프셋 해석(`resolve_elf_symbol_offset`), ARM64 C++ 예외 unwind-safe Uprobe용 `.eh_frame` FDE 파싱 및 함수 `RET` 오프셋 수집(`collect_elf_func_ret_offsets`) | `/proc`, `/sys/kernel/btf`, `/sys/fs/cgroup`, 타겟 ELF 바이너리/`.so` | 사전 점검 에러 코드(`0`/`-EPERM`/`-ENOENT`), 심볼·RET 파일 오프셋 배열 |
| [`daemon/daemon_sweeper.h`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/daemon/daemon_sweeper.h) | 고아 XDP·유휴 플로우 정리 헤더 (`62L`) | `flush_orphan_xdp(ifindex)`로 `SIGKILL` 잔존 XDP 링크 선제 청소, `sweep_stale_flows(fd, max_age_ns)`로 30초 TTL 초과 미종료 플로우 맵 엔트리 청소 | 인터페이스 인덱스, `ingress_flow_map` fd, `max_age_ns` | XDP 탈착, 오래된 BPF 맵 키 삭제 |
| [`daemon/daemon_formatter.h`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/daemon/daemon_formatter.h) | 링버퍼 이벤트 포매터·병목 판정기 (`466L`) | ARM64 약한 메모리 순서 배리어 적용, `req_meta_map`/`flow_meta_map`/`ipv6_addr_map` 역조회, 최소 지연 필터(`-m`), ANSI 컬러 또는 순수 JSON Lines 출력(`handle_event`), 종료 시 7계층 집계표 및 1순위 병목 `[VERDICT]` 출력(`print_production_diagnostic_summary`) | 링버퍼 `kray_event_t` 콜백, BPF 메타 맵 fd | `stdout` 이벤트 스트림, `stderr` `[VERDICT]` 요약표 |
| [`mock_server.cpp`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/mock_server.cpp) | 테스트용 멀티스레드 C++17 TCP/HTTP 서버 (`420L`) | I/O 스레드(`recv`→`parse_http_request`→`dlopen("libcrypto_mock.so")` `validate_auth_header`) → `std::condition_variable` 핸드오프 → 워커 스레드(`execute_storage_query`: 기본 18ms 병목 vs `--fast-storage` 1.2ms) → `format_http_response`→`send` 시뮬레이션 | CLI 플래그(`--port`, `--fast-storage` 등), TCP/HTTP 클라이언트 요청, `libcrypto_mock.so` | HTTP 응답, `mock_server` 바이너리(eBPF L2~L7 실증 타겟) |
| [`libcrypto_mock.cpp`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/libcrypto_mock.cpp) | Strip 대상 공유 라이브러리 타겟 (`34L`) | `verify_request_token()` → static `noinline` `verify_hmac_signature_internal()`(8,192 라운드 해시 연산) 구현. `strip -x` 후 Tier-3 `.dynsym`/오프셋 심볼화 검증 타겟 | `mock_server`에서 `dlopen`/`dlsym` 호출 | `libcrypto_mock.so` (토큰 검증 `0`/`1`) |

##### C. 파이썬 컨트롤 플레인(`krayctl` · `kray/`), 프로토콜 파서, 통합 에이전트

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`krayctl`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/krayctl) | 휴먼 오퍼레이터 Pure Python 3 CLI (`101L`, `Zero-.sh`) | 심링크 실제 경로 해소 후 15개 서브커맨드(`status`, `verify`, `test`, `sync`, `build`, `selftest`, `trace`, `proto`/`frame`, `chaos`, `dashboard`, `inspect`, `claims`, `run-all`, `install`, `uninstall`, `help`, `version`)를 `kray/*` 모듈로 디스패치 | CLI 인자, env(`KRAY_HOST`/`VM_HOST`, `KRAY_DIR`/`VM_DIR`, `NO_COLOR`) | 하위 커맨드 stdout/stderr, `<sysexits.h>` exit code |
| [`kray/__init__.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/kray/__init__.py) | `kray` 패키지 공용 상수 (`33L`) | `VERSION("2.0.0")`, 기본 타겟(`ebpf-vm`), `<sysexits.h>` 상수(`EX_OK`~`EX_NOPERM`), TTY·`NO_COLOR` 감지 ANSI 컬러 상수 정의 | 환경변수, `sys.stdout.isatty()` | 패키지 공용 상수 |
| [`kray/catalog_100.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/kray/catalog_100.py) | 100개 단일-VM 실습·장애 시나리오 카탈로그 (`953L`, untracked) | 핵심 아키텍처 검증(1~5), 실무 활용 랩(6~11), 프로덕션 장애 20선(12~31, `inc1..20`), L2~L7·프로토콜·FinOps·보안·카오스 딥다이브(32~100)를 `SCENARIOS_100` 선언 리스트로 정의 | `verify_scenarios.py`·`remote_target.py` import | 시나리오 메타·실행 인자·기대 출력 패턴 |
| [`kray/help_docs.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/kray/help_docs.py) | 매뉴얼·도움말·네이티브 힌트 모듈 (`254L`) | `usage()`, 서브커맨드별 `help_*()`, `cmd_version()`, `cmd_inspect()`(`bpftool`/`ss`/`ip`/`curl` 명령어 모음) 출력 | `krayctl help [sub]`, `krayctl inspect` | stdout/stderr 매뉴얼 및 치트시트, exit `0` |
| [`kray/host_ops.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/kray/host_ops.py) | 호스트 측 원격 동기화·오케스트레이션 (`404L`) | `shell=False` 직접 `execve`로 `rsync` 동기화(`_sync_workspace`) 및 `ssh ebpf-vm python3 kray/remote_target.py ...` 호출(`cmd_status`, `cmd_build`, `cmd_selftest`, `cmd_trace`, `cmd_proto`, `cmd_chaos`, `cmd_dashboard`, `cmd_claims`, `cmd_run_all`, `cmd_test`, `cmd_install`, `cmd_uninstall`) | CLI 서브커맨드 인자, 로컬 워크스페이스 | 원격 동기화, VM 실행 결과 스트리밍, `~/.local/bin/krayctl` 설치/제거, exit code |
| [`kray/remote_target.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/kray/remote_target.py) | Rocky 9.8 VM 내부 네이티브 실행 엔진 (`875L`) | 구 셸 스크립트(`vmtest.sh`, `verify_all_claims.sh`, `test_harness.sh`)를 완전 대체. VFS(`/sys/kernel/btf`, `/proc/mounts`, cgroup) 상태 진단, `make` 빌드, `test_progs` 실행, `mock_server`+`tracer_daemon`+`curl` 라이브 트레이스, 6대 실증·SIGKILL 복구·JSON 순수도·심볼해석·배치 시나리오(`1..100`) 검증 수행 | 액션 인자(`status`, `build`, `selftest`, `trace`, `claims`, `verify-batch` 등) | 리눅스 커널/데몬 실행 결과, 검증 로그, exit code |
| [`kray/verify_scenarios.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/kray/verify_scenarios.py) | `krayctl verify` 시나리오 실행기 (`188L`) | ID/별칭(`ingress`, `inc1`, `all`, `1..100` 범위)으로 `SCENARIOS_100` 조회, 메커니즘 상세 안내 출력 또는 `--live` 시 타겟 VM 실시간 실행·기대 문자열 검증 | `krayctl verify [list\|ID\|alias\|range] [--live]` | 시나리오 가이드 또는 라이브 검증 PASS/FAIL |
| [`kray_proto_dissector.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/kray_proto_dissector.py) | 22종 프로토콜 비트 단위 파서 (`1,931L`) | Ethernet 802.3, VLAN/QinQ, IPv4/IPv6, TCP/UDP, ICMP, ARP, AF_UNIX, Wi-Fi 802.11, Bluetooth, HTTP/1.1, HTTP/2/gRPC, TLS 1.2/1.3, WebSocket, DNS, Redis, MySQL, PostgreSQL, Kafka, MQTT, SSH, NTP, NFS, SMB, FTP, iSCSI, Memcached 자동 판별(`detect_protocol`), 비트 분해(`dissect_frame`), hexdump 및 242종 퍼징 방어 셀프테스트 제공 | 원시 바이트(`bytes`), 포트/프로토콜 힌트 또는 CLI(`ports`/`ieee`/`inspect`/`test`) | `DissectedFrame` 객체 또는 터미널 비트 분석·검증 결과 |
| [`tracer_agent.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/tracer_agent.py) | 통합 유저공간 분석·시각화·MCP/REST 게이트웨이 (`3,998L`) | `KrayEvent` `ctypes` 디코딩, `RequestCorrelator` 7계층 상관분석, `BinarySymbolicator` 3티어 심볼화(DWARF/ELF/`objdump`), `libtracer_kernel_sim` C 하네스 연동, Graphviz `.dot`/`.svg` 생성, 인터랙티브 HTML 대시보드 렌더링, Mermaid/FlameGraph 포맷 출력, `--compare` 전후 비교, 대화형 TUI, `MCPGatewayServer`(stdin/stdout JSON-RPC), 배경 REST/Web 서버(`ThreadingHTTPServer`) 통합 제공 | CLI(`--mode live\|simulate`, `--ui none\|web\|tui`, `--serve none\|mcp\|rest`, `--net-layer`, `--proto`, `--discover-ports`, `--compare`, `--binary`, `--lib`, `--port`, `--out`, `--ai-report`, `--html-out` 등) | `ai_diagnosis*.json`, `trace_*.dot`/`.svg`, `trace_dashboard.html`, 7계층 매트릭스 stdout, REST HTTP(`127.0.0.1:8090`), MCP JSON-RPC 응답 |

##### D. 빌드 · 컨테이너 · 테스트 스위트 · 산출물 · `references/`

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`Makefile`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/Makefile) | 통합 빌드·테스트·설치 하네스 (`129L`) | OS(`Darwin`/`Linux`) 자동 분기로 `bpf`, `skeleton`, `tracer_daemon`, `test_progs`, `mock-binaries`, `sim-lib`, `test`, `vmtest*`, `install`/`uninstall`, `clean` 타겟 제공 | `make <target>`, `ARCH`, `VM_HOST`, `VM_DIR` | `*.bpf.o`, `*.skel.h`, `mock_server`, `libcrypto_mock.so`, `libtracer_kernel_sim.{dylib,so}`, Linux 바이너리 |
| [`Dockerfile`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/Dockerfile) | Rocky Linux 9 컨테이너 이미지 정의 (`25L`) | `clang`, `llvm`, `gcc-c++`, `libelf-devel`, `graphviz`, `iproute`, `pytest`, `pyelftools` 설치 후 포트 `8080`/`8090` 노출 *(주의: `CMD ["/workspace/test_harness.sh"]`는 Zero-`.sh` 이전의 구 스크립트 참조)* | `docker build` | Rocky 9 테스트 컨테이너 이미지 |
| [`README.md`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/README.md) | 10-Book 통합 마스터 명세서 (`11,137L`) | Book I(개요·5대 검증·7계층·산업 비교), Book II(UTM/Rocky 9.8 VM 가이드), Book III(`ARCHITECTURE.md`), Book IV(`LICENSING.md`), Book V(`UNIFIED_TECHNICAL_SPECIFICATION.md` 105개 CLI 카탈로그), Book VI(CLI 표준), Book VII(프로덕션 장애 부검·ARM64), Book VIII(8대 실패모드 하드닝), **Book IX(구 `PROMPT_SPEC.md` 전문)**, Book X(33개 검증 보고서) 단일 파일 통합 | 문서 참조 | 프로젝트 전체 설계·명세·증거 마스터북 |
| [`test_progs.c`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/test_progs.c) | 리눅스 업스트림 스타일 네이티브 C BPF 셀프테스트 (`376L`, **7테스트**) | `progs/tracer_l{2..7}_*.skel.h` 6종과 통합 `tracer_kernel.skel.h`를 실제 커널에 open·load·verify·attach 검증(`test_l2_xdp`~`test_unified_composite`) | Linux VM에서 `sudo ./test_progs [filter]` | 7/7 스켈레톤 PASS/FAIL 리포트, exit code |
| [`test_verification_suite.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/test_verification_suite.py) | 24-스위트 마스터 통합·아키텍처 검증기 (`2,414L`, **24테스트**) | `libtracer_kernel_sim` `ctypes` 호출과 `tracer_agent.py` 파이프라인으로 TEST-01~24 및 45개 사전 설계 감사 불변식 검증 | `python3 test_verification_suite.py -v` 또는 `pytest` | 24개 테스트 PASS/FAIL 및 exit code |
| [`test_all_command_scenarios.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/test_all_command_scenarios.py) | 110개 CLI 명령어 시나리오 전수 검증 (`675L`, **59개 테스트 메서드**) | 호스트·타겟 VM에서 `krayctl` 전 서브커맨드, 플래그, 에러 코드, stdout/stderr 분리 불변식, 멱등성·복구·문서 정합성 검증 | `python3 test_all_command_scenarios.py` | 59개 메서드(110시나리오) 검증 결과 |
| [`test_cli_standards.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/test_cli_standards.py) | TLPI/POSIX/`<sysexits.h>` CLI 규격 검증 (`159L`, **9테스트**) | `tracer_daemon`·`krayctl`의 옵션 에러(`EX_USAGE=64`), 권한 에러(`EX_NOPERM=77`), 스트림 분리 준수 여부 검증 | `python3 test_cli_standards.py` | 9개 CLI 표준 검증 결과 |
| [`test_failure_conditions.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/test_failure_conditions.py) | 8대 장애 모드(`FAIL-01`~`08`) 방어 검증 (`687L`, **8테스트**) | 권한/BTF 차단, 링버퍼 포화 드롭, TIME_WAIT 포트 재사용, 고아 플로우 TTL 청소, 22종 프로토콜 퍼징, strip/ASLR 드리프트, 핸드오프 링 랩어라운드, IP 단편화 검증 | `python3 test_failure_conditions.py` | 장애 모드별 PASS/FAIL 및 리포트 |
| [`test_live_packets.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/test_live_packets.py) | 실제 로컬 소켓 패킷 송수신·파싱 검증 (`806L`, **23테스트**) | `EphemeralServer`를 띄워 실제 TCP/UDP/UNIX/HTTP/DB 와이어 패킷을 주고받고 `kray_proto_dissector`·`tracer_agent` 일치 검증 | `python3 test_live_packets.py` | 23개 실패킷 테스트 결과 |
| `ai_diagnosis*.json` (5), `trace_*.{dot,svg}` (10), [`trace_dashboard.html`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/trace_dashboard.html) (1) | 5개 시나리오(`default`, `baseline`, `overflow`, `patched`, `zoom`) 트레이스 산출물 (`16`파일) | `tracer_agent.py`가 생성한 진단 JSON, Graphviz 토폴로지 DOT/SVG, 인터랙티브 HTML 대시보드 스냅샷 | `tracer_agent.py` 실행 | 브라우저/CLI 시각화 및 `--compare` 비교 입력 |
| [`references/`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/references) ([`README.md`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/references/README.md) + 6대 커스텀 필라 20 MD·3 JSONL + 실측 JSON 1 + 외부 참조 10종·PDF 1) | 커널·ABI·프로토콜·감사·세션 원자료 아카이브 | 자체 작성 6대 필라: `specifications/`(3 MD), `kernel_architecture/`(5 MD), `ebpf_internals/`(3 MD), `runtime_abi/`(3 MD), `audit_and_verification/`(2 MD), `experiment_archives/`(4 MD + `raw_transcripts/` 3 JSONL) + `failure_conditions_20_iterations_report.json` + 외부 참조 10종(Rocky 9.8 커널 소스 `101,890`파일, `ebpf-docs-master` `1,292`파일, `bcc-libbpf-tools` `223`파일, `xdp-tutorial` `113`파일 등) | 설계 근거 조사, `Makefile` BTF 헤더(`rocky9.8-kernel-.../btf-and-headers`) | Verifier·CO-RE·ABI 불변식 근거 및 `vmlinux.h` 제공 |

#### 4.4 연결된 CLI · 심볼릭 링크 및 특이사항

- **CLI 링크**: `~/githubs/bin/krayctl` → `../dev-tools/ebpf-wire-to-code-tracer/krayctl`.
- **루트 심링크**: `~/githubs/ebpf-wire-to-code-tracer` → `dev-tools/ebpf-wire-to-code-tracer`.
- **특이사항**:
  1. **워킹트리 대량 미커밋 상태(41건)**: 2026-11-04 커밋 이후 대규모 기능 보강(100개 시나리오 `kray/catalog_100.py`, 64-슬롯 핸드오프 링, ARM64 `.eh_frame` unwind-safe Uprobe, 6대 커스텀 `references/` 문서)이 로컬 워킹트리에 누적되어 있습니다. 이로 인해 `README.md`("46개 훅")·`tracer_kernel.c` 주석("47개 훅")과 실제 `progs/*.bpf.c`의 현재 훅 수(**54개**) 사이에 차이가 있습니다.
  2. **독립 `PROMPT_SPEC.md` 미존재**: 초기 프롬프트 명세서는 별도 파일 대신 [`README.md`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/README.md)의 **Book IX**로 완전 통합되어 있습니다.
  3. **`Dockerfile` 구 진입점 잔존**: 본체는 Zero-`.sh`(`kray/remote_target.py`)로 전환되었으나 `Dockerfile` 21·25번 줄은 삭제된 `/workspace/test_harness.sh`를 여전히 참조하고 있습니다.

---

### 5. `omnivim` — 크로스 IDE 단축키 SSOT · Practical Vim 144개 실습 툴킷 · AI/MCP 브리지

#### 5.1 개요

- **경로**: [`~/githubs/dev-tools/omnivim`](file:///Users/coralstay/githubs/dev-tools/omnivim)
- **Git**: `main` · 원격 `git@github.com:coralstay/omnivim.git` · 최신 커밋 `521d6c7` (`2026-11-17`, `Merge pull request #2 from coralstay/task/SH-41`) · 워킹트리 dirty 1건(`M practice/ch01_the_vim_way/tip01_meet_the_dot_command/practice.js`)
- **목적**: JetBrains 전 제품군(IdeaVim + Unified Master Keymap), VS Code(VSCodeVim), CLI Vim, Neovim 간 `<Space>` 니모닉 리더키 단축키를 단일 SSOT(`configs/`)로 일원화하고, 《Practical Vim, Second Edition》 123개 팁 + 모던 플러그인 11개 + 크로스 IDE 실무 훈련 10개(**총 22개 챕터, 144개 자가완비형 실습 드릴**) 및 3계층 AI 에이전트 인터페이스(CLI · Anthropic MCP stdio 서버 · macOS Computer Use AppleScript 브리지)를 제공합니다.

#### 5.2 전체 디렉터리 트리 (최하단 말단 파일 기준)

```text
omnivim/
├── .github/
│   └── workflows/
│       └── ci.yml                          # macOS CI: 구문검사->install->verify_all->144팁 자동풀이->audit_all
├── .opensource/
│   ├── ideavim -> ~/githubs/opensource/in-use/ideavim/2.21.0
│   ├── neovim  -> ~/githubs/opensource/in-use/neovim/v0.12.5
│   └── vim     -> ~/githubs/opensource/in-use/vim/v9.2.1000
├── .gitignore                              # OS/Vim/IDE 캐시 + 저작권 제외(/official_sources/, /scripts/data/all_tips.py, tip119~121)
├── .mailmap                                # git 작성자 정규화(비어 있음)
├── .source-header.json                     # official_sources/**, practice/**, scripts/data/** 제외 규칙
├── .tool-versions                          # python 3.12.13 + @oss core: neovim, vim, ideavim
├── LICENSE                                 # GNU AGPL-3.0-only 전문
├── AGENTS.md                               # AI 페어 프로그래밍 지침 및 사용법 응답 트리거 (58L)
├── AI_AGENT_INTERFACE.md                   # CLI·MCP·Computer Use 3계층 AI 연동 명세서 (210L)
├── GEMINI.md                               # Gemini CLI용 진입 안내 문서 (20L)
├── JETBRAINS_VIM_KEYMAP_PRACTICE.md        # JetBrains & Vim 10대 실무 집중 훈련 교본
├── PRACTICAL_VIM_MAP.md                    # 크로스 에디터 단축키 명세 + 144팁 전체 색인 (269L)
├── PRACTICE_GUIDE.md                       # 5단계 폐쇄 루프 실습 가이드 (257L)
├── PROJECT_STRUCTURE.md                    # 아키텍처·디렉터리 설계 명세서 (191L)
├── README.md                               # 홈·22장 현황표·단축키 매트릭스·저작권 안내 (210L)
├── install.sh                              # 6단계 크로스 IDE 설정 일괄 백업·배포·스캐폴딩 마스터 설치기 (188L)
├── verify_all.sh                           # 배포 설정·Vim 구문·144팁 구축 요약 검증기 (129L)
├── nvim.log                                # (gitignore) 0바이트 빈 로그 파일
│
├── bin/                                    # 전역 $PATH 심링크용 얇은 Bash 래퍼 (5개, 각 14L)
│   ├── omnivim                             # -> exec python3 scripts/omnivim_ai.py "$@"
│   ├── omnivim-ai                          # -> exec python3 scripts/omnivim_ai.py "$@"
│   ├── practice                            # -> exec bash scripts/practice.sh "$@"
│   ├── check                               # -> exec bash scripts/check.sh "$@"
│   └── reset                               # -> exec bash scripts/reset.sh "$@"
│
├── configs/                                # 크로스 IDE 설정 SSOT (6개 하위 폴더, 8개 파일)
│   ├── ideavim/
│   │   └── .ideavimrc                      # JetBrains IdeaVim 공통 설정·12플러그인·sethandler (153L)
│   ├── jetbrains/
│   │   ├── Unified-Master-Keymap.xml       # JetBrains 전 제품군 통합 키맵 XML (77L)
│   │   └── keymap.xml                      # 활성 키맵을 'Unified Master Keymap'으로 지정 (5L)
│   ├── nvim/
│   │   └── keymaps.lua                     # Neovim VeryLazy 통합 키맵 및 LSP/진단 매핑 (79L)
│   ├── practical_vim/
│   │   └── vimrc_practical.vim             # 모든 Vim 계열이 공통 source하는 코어 설정 (112L)
│   ├── vim/
│   │   └── .vimrc                          # CLI Vim 설정(vimrc_practical 로드 + vim-plug 14플러그인) (59L)
│   └── vscode/
│       ├── keybindings.json                # VS Code JetBrains 패리티 키바인딩 (134L)
│       └── settings.json                   # VSCodeVim 리더키·handleKeys·NonRecursive 매핑 (122L)
│
├── scripts/                                # 자동화 툴체인·런처·채점·AI/MCP/GUI 브리지 (11개 파일)
│   ├── data/
│   │   └── all_tips.py                     # (gitignore, 로컬 보유) 144개 팁 선언적 메타데이터 SSOT (154L)
│   ├── audit_all.py                        # 9개 영역 81+ 항목 전수 무결성 감사 스위트 (535L)
│   ├── check.sh                            # practice.* vs expected_* diff -u 0.1초 자동 채점기 (107L)
│   ├── computer_use.py                     # AppleScript 기반 macOS GUI 단축키 주입 브리지 (176L)
│   ├── generate_practice.py                # all_tips.py 기반 144개 팁 멱등 스캐폴드 생성/검증기 (152L)
│   ├── headless_plugin_shims.lua           # 헤드리스 Neovim 채점용 7종 플러그인(surround/commentary/exchange 등) Lua 대역 (179L)
│   ├── interactive_menu.py                 # fzf + bat/cat 실시간 미리보기 TUI 검색 런처 (147L)
│   ├── mcp_server.py                       # Anthropic MCP(JSON-RPC 2.0 over stdio) 6개 도구 서버 (303L)
│   ├── omnivim_ai.py                       # 헤드리스 Neovim 자율 제어 코어(OmniVimAI) 및 JSON CLI (449L)
│   ├── practice.sh                         # 팁 번호/이름 해소 및 6종 에디터 오픈 런처 (177L)
│   └── reset.sh                            # .original_* 백업 기반 단일/--all 원본 복원기 (103L)
│
├── official_sources/                       # (gitignore, 로컬 보유) 원서 공식 예제 코드 아카이브 (137파일)
│   └── code/                               # essential.vim + 21개 주제별 하위 폴더(auto_complete..visual_mode)
│
└── practice/                               # 22개 챕터, 144개 팁 디렉터리, 총 576개 자가완비형 드릴 파일
    ├── ch01_the_vim_way/                   # Tip 001~006 (6팁, 24파일)
    │   ├── tip01_meet_the_dot_command/     # [표준 4-파일 말단 샘플]
    │   │   ├── README.md                   #   출처·개념·미션·권장 키스트로크 안내
    │   │   ├── practice.js                 #   학습자 편집 대상 파일 (현재 워킹트리 M 상태)
    │   │   ├── expected_practice.js        #   채점 기준 정답 파일
    │   │   └── .original_practice.js       #   reset 복원용 숨김 원본 백업
    │   └── tip02..tip06/                   #   (동일 4-파일 구조)
    ├── ch02_normal_mode/ ... ch20_spell_checker/   # Practical Vim 원서 1~20장 (Tip 007~123, 117팁, 468파일)
    ├── ch21_essential_plugins/             # 모던 필수 플러그인 11선 (Tip 124~134, 11팁, 44파일)
    └── ch22_ide_keymap_drills/             # 크로스 IDE 실전 훈련 10선 (Tip 135~144, 10팁, 40파일)
```

#### 5.3 그룹별 디렉터리 · 말단 파일 역할 / 동작 / 입출력 표

##### A. 루트 설치/검증/CI/문서 및 `bin/` 래퍼

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`install.sh`](file:///Users/coralstay/githubs/dev-tools/omnivim/install.sh) | 크로스 IDE 마스터 설치·배포기 (`188L`) | 기존 설정을 `~/.vim_ide_backups/<타임스탬프>/`에 자동 백업 후 ① `~/practical-vim/vimrc_practical.vim` ② `~/.ideavimrc` ③ 감지된 모든 JetBrains IDE 프로필(`CLion*`, `IntelliJ*`, `PyCharm*` 등 14패턴)의 `Unified-Master-Keymap.xml`+`keymap.xml` ④ VS Code `settings.json`/`keybindings.json`+`vscodevim.vim` 확장 ⑤ `~/.vimrc`+`~/.config/nvim/lua/config/keymaps.lua` 배포 → 실행 권한 부여 → `generate_practice.py` 실행 → `verify_all.sh` 호출 | OS(`Darwin`/Linux), `configs/*`, `scripts/data/all_tips.py` | 백업 폴더, 전 IDE 설정 파일 덮어쓰기, `practice/` 스캐폴딩, 검증 리포트 |
| [`verify_all.sh`](file:///Users/coralstay/githubs/dev-tools/omnivim/verify_all.sh) | 배포 환경 7대 항목 요약 검증기 (`129L`) | `vimrc_practical.vim`, `.ideavimrc`, JetBrains 키맵, VS Code 설정 2종, `vim -u ~/.vimrc -e -s -c 'q'` 구문 검사, Neovim `keymaps.lua`, `practice/` 팁 디렉터리 수(`>=144`) 점검 | 홈/시스템 IDE 설정 경로, `practice/` | 항목별 `[PASS]`/`[FAIL]` 요약 리포트 |
| [`.github/workflows/ci.yml`](file:///Users/coralstay/githubs/dev-tools/omnivim/.github/workflows/ci.yml) | macOS GitHub Actions CI (`90L`) | `neovim` 설치→`bash -n` 구문 검사→`install.sh`→`verify_all.sh`→`OmniVimAI().solve_tip(1..144)` 전수 자동 풀이 감사→`scripts/audit_all.py` 실행 | `main` push / PR | 144/144 자동 풀이 및 시스템 감사 CI 결과 |
| [`bin/omnivim`](file:///Users/coralstay/githubs/dev-tools/omnivim/bin/omnivim), [`bin/omnivim-ai`](file:///Users/coralstay/githubs/dev-tools/omnivim/bin/omnivim-ai) | AI 에이전트 메인 CLI 래퍼 (각 `14L`) | 심링크를 끝까지 추적해 `PROJECT_ROOT`를 계산한 뒤 `exec python3 "$PROJECT_ROOT/scripts/omnivim_ai.py" "$@"` 실행 | `omnivim_ai.py` CLI 인자 전부 전달 | `omnivim_ai.py` 출력 및 exit code |
| [`bin/practice`](file:///Users/coralstay/githubs/dev-tools/omnivim/bin/practice), [`bin/check`](file:///Users/coralstay/githubs/dev-tools/omnivim/bin/check), [`bin/reset`](file:///Users/coralstay/githubs/dev-tools/omnivim/bin/reset) | 실습 런처·채점·복원 래퍼 (각 `14L`) | 심링크 해소 후 각각 `scripts/practice.sh`, `scripts/check.sh`, `scripts/reset.sh`로 `exec bash` 위임 | 팁 번호/이름/옵션(`-i`, `--nvim`, `--all` 등) | 위임 스크립트 출력 및 exit code |
| [`README.md`](file:///Users/coralstay/githubs/dev-tools/omnivim/README.md), [`PROJECT_STRUCTURE.md`](file:///Users/coralstay/githubs/dev-tools/omnivim/PROJECT_STRUCTURE.md), [`PRACTICE_GUIDE.md`](file:///Users/coralstay/githubs/dev-tools/omnivim/PRACTICE_GUIDE.md), [`PRACTICAL_VIM_MAP.md`](file:///Users/coralstay/githubs/dev-tools/omnivim/PRACTICAL_VIM_MAP.md), [`JETBRAINS_VIM_KEYMAP_PRACTICE.md`](file:///Users/coralstay/githubs/dev-tools/omnivim/JETBRAINS_VIM_KEYMAP_PRACTICE.md), [`AI_AGENT_INTERFACE.md`](file:///Users/coralstay/githubs/dev-tools/omnivim/AI_AGENT_INTERFACE.md), [`AGENTS.md`](file:///Users/coralstay/githubs/dev-tools/omnivim/AGENTS.md), [`GEMINI.md`](file:///Users/coralstay/githubs/dev-tools/omnivim/GEMINI.md) | 8종 사용자·아키텍처·색인·AI 에이전트 문서 | 22장 커리큘럼, `<Space>` 니모닉 단축키 매트릭스, 5단계 폐쇄 루프 가이드, 144팁 한국어 요약 색인, 10대 실무 훈련, CLI·MCP·Computer Use 스펙, AI 에이전트 지침 제공 | 사람·AI 에이전트 참조 | 학습/운영/에이전트 연동 문서 |
| [`.tool-versions`](file:///Users/coralstay/githubs/dev-tools/omnivim/.tool-versions) / [`.source-header.json`](file:///Users/coralstay/githubs/dev-tools/omnivim/.source-header.json) / [`.gitignore`](file:///Users/coralstay/githubs/dev-tools/omnivim/.gitignore) / [`.mailmap`](file:///Users/coralstay/githubs/dev-tools/omnivim/.mailmap) / [`LICENSE`](file:///Users/coralstay/githubs/dev-tools/omnivim/LICENSE) / `nvim.log` | 메타 설정·저작권 제외 규칙·라이선스 | `python 3.12.13` + `@oss neovim/vim/ideavim`, 원서 저작권 파일(`official_sources/`, `all_tips.py`, `tip119~121`) git 제외, `source-header` 범위 지정, AGPL-3.0-only, 0B `nvim.log` | 각 도구 로드 | 저장소 위생·라이선스·`.opensource/` 링크 관리 |

##### B. `configs/` 크로스 IDE 설정 SSOT (8개 파일 전수)

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`configs/practical_vim/vimrc_practical.vim`](file:///Users/coralstay/githubs/dev-tools/omnivim/configs/practical_vim/vimrc_practical.vim) | 전 Vim 계열 공통 코어 SSOT (`112L`) | UTF-8/클립보드 연동, 2칸 스페이스 인덴트, `incsearch`/`smartcase`, 상대 줄번호, `virtualedit=block`, `<Space>` 리더키, 중앙 고정 검색(`nzz`), Visual 줄 이동(`J`/`K`), 창(`C-h/j/k/l`, `<leader>sv/sh`)·버퍼·마크 매핑 정의 | `~/.ideavimrc`, `~/.vimrc`에서 `source` | `~/practical-vim/vimrc_practical.vim`로 배포되어 공통 키맵 적용 |
| [`configs/ideavim/.ideavimrc`](file:///Users/coralstay/githubs/dev-tools/omnivim/configs/ideavim/.ideavimrc) | JetBrains IdeaVim 공통 설정 (`153L`) | `vimrc_practical.vim` 로드, 12개 에뮬레이션 플러그인(`surround`, `commentary`, `argtextobj`, `textobj-entire`, `replaceWithRegister`, `exchange`, `unimpaired`, `matchit`, `highlightedyank`, `multiple-cursors`, `which-key`, `quickscope`) 활성화, 15개 `sethandler <C-*> a:vim` 충돌 해제 및 `<Space>` 리더키→JetBrains Action ID 바인딩 | JetBrains IDE(CLion/IntelliJ/PyCharm 등) 로드 또는 `:source ~/.ideavimrc` | `~/.ideavimrc`로 배포, 전 JetBrains IDE 동일 Vim 동작 |
| [`configs/jetbrains/Unified-Master-Keymap.xml`](file:///Users/coralstay/githubs/dev-tools/omnivim/configs/jetbrains/Unified-Master-Keymap.xml) | JetBrains 통합 키맵 XML (`77L`) | `Mac OS X 10.5+` 상속, 주석/포맷(`⌘⌥L`)/리네임(`⇧F6`)/인텐션(`⌥Enter`)/정의(`⌘B`/`F12`)/구현/참조/구조/실행·디버그 단축키 표준화 | JetBrains IDE KeymapManager 로드 | `<IDE>/keymaps/Unified-Master-Keymap.xml` 배포 |
| [`configs/jetbrains/keymap.xml`](file:///Users/coralstay/githubs/dev-tools/omnivim/configs/jetbrains/keymap.xml) | JetBrains 활성 키맵 지정자 (`5L`) | `<active_keymap name="Unified Master Keymap" />` 선언 | JetBrains IDE 부팅 시 `options/mac/keymap.xml`(Linux: `options/`) 로드 | 통합 키맵 자동 활성화 |
| [`configs/vim/.vimrc`](file:///Users/coralstay/githubs/dev-tools/omnivim/configs/vim/.vimrc) | CLI Vim 설정 (`59L`) | `vimrc_practical.vim` 로드, `~/.vim/autoload/plug.vim` 존재 가드 하에 `vim-plug` 14개 플러그인(`seoul256`, `fzf.vim`, `nerdtree`, `vim-surround`, `vim-commentary`, `vim-repeat`, `vim-unimpaired`, `vim-argtextobj`, `vim-textobj-entire`, `ReplaceWithRegister`, `vim-exchange`, `highlightedyank` 등) 및 `<leader>e`/`f` 탐색 매핑 선언 | CLI `vim` 실행 | `~/.vimrc`로 배포 |
| [`configs/nvim/keymaps.lua`](file:///Users/coralstay/githubs/dev-tools/omnivim/configs/nvim/keymaps.lua) | Neovim 통합 키맵 (`79L`) | `vim.keymap.set`으로 저장/종료, `<Esc>` 하이라이트 해제, 중앙 고정 이동(`nzzzv`), Visual `J`/`K` 줄 이동, 분할/창 이동, `vim.lsp.buf.*`(`<leader>cr`/`ca`, `K`/`gh`, `gd`/`gD`/`gi`/`gr`) 및 `vim.diagnostic.goto_{prev,next}`(`[d`/`]d`) 등록 | Neovim `VeryLazy` 이벤트 | `~/.config/nvim/lua/config/keymaps.lua`로 배포 |
| [`configs/vscode/settings.json`](file:///Users/coralstay/githubs/dev-tools/omnivim/configs/vscode/settings.json) | VSCodeVim 설정 (`122L`) | `vim.leader: "<space>"`, `surround`/`commentary`/`easymotion`/`replaceWithRegister`/`highlightedyank` 활성화, `vim.handleKeys` 충돌 해소 및 JetBrains 패리티 `normalModeKeyBindingsNonRecursive` 매핑 선언 | VS Code User 설정 로드 | `Code/User/settings.json`으로 배포 |
| [`configs/vscode/keybindings.json`](file:///Users/coralstay/githubs/dev-tools/omnivim/configs/vscode/keybindings.json) | VS Code 네이티브 키바인딩 (`134L`) | `alt+enter`(quickFix), `cmd+alt+l`(formatDocument), `shift+f6`(rename), `ctrl+alt+o`(organizeImports), `cmd+b`/`f12`(revealDefinition), `alt+f7`(goToReferences) 등 JetBrains 단축키 패리티 구현 | VS Code 키바인딩 엔진 | `Code/User/keybindings.json`으로 배포 |

##### C. `scripts/` 런처 · 채점 · 스캐폴드 · AI/MCP/GUI 브리지 · 감사 (11개 파일 전수)

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`scripts/practice.sh`](file:///Users/coralstay/githubs/dev-tools/omnivim/scripts/practice.sh) | 대화형 실습 런처 (`177L`) | 인자 없음(TTY) 또는 `-i` 시 `interactive_menu.py` 실행, `--list` 시 144팁 목록 출력, 팁 번호/이름/경로 해소(8진수 방지 `10#`) 후 `README.md` 요약 출력 및 지정 에디터(`--vim`/`--nvim`/`--code`/`--idea`/`--clion`/`--pycharm`)로 `practice.*` 오픈 | 팁 번호/이름/경로, 에디터 플래그, `practice/` | 선택한 에디터 프로세스 실행, 미션 요약 stdout |
| [`scripts/check.sh`](file:///Users/coralstay/githubs/dev-tools/omnivim/scripts/check.sh) | 0.1초 자동 채점기 (`107L`) | 팁 디렉터리 해소 후 `diff -u practice.* expected_* > /tmp/vim_diff.txt` 비교로 100% 일치 시 `[PASS]`(exit `0`), 불일치 시 Unified Diff 출력 및 `[FAIL]`(exit `1`) | `<tip_num\|tip_name\|tip_dir>`, `practice.*`, `expected_*` | `/tmp/vim_diff.txt`, 컬러 PASS/FAIL 결과, exit `0`/`1` |
| [`scripts/reset.sh`](file:///Users/coralstay/githubs/dev-tools/omnivim/scripts/reset.sh) | 실습 파일 원본 복원기 (`103L`) | 단일 팁 또는 `--all`에 대해 숨김 백업 `.original_*`를 찾아 접두사를 뗀 `practice.*`에 덮어쓰기 복원 | `<tip_num\|tip_name\|tip_dir>` 또는 `--all`, `.original_*` | `practice.*` 원본 복구, stdout 확인 메시지, exit `0`/`1` |
| [`scripts/interactive_menu.py`](file:///Users/coralstay/githubs/dev-tools/omnivim/scripts/interactive_menu.py) | fzf TUI 퍼지 검색 런처 (`147L`) | `all_tips.py`의 144팁을 탭 구분 행으로 `fzf`에 전달하고 우측 55% 창에서 `bat`/`cat`으로 `README.md` 실시간 미리보기(`fzf` 부재 시 터미널 검색 폴백). 선택 시 `os.execvp`로 `scripts/practice.sh <번호>` 교체 실행 | TTY 키 입력, `all_tips.py`, 에디터 옵션(`--nvim` 등) | 선택된 팁으로 `practice.sh` 실행(비-TTY 시 exit `1`) |
| [`scripts/data/all_tips.py`](file:///Users/coralstay/githubs/dev-tools/omnivim/scripts/data/all_tips.py) | 144개 팁 선언적 메타데이터 SSOT (`154L`, **gitignore/로컬 보유**) | `TIPS` 리스트(144개 딕셔너리: `tip_num`, `chapter_id`, `chapter_title`, `tip_id`, `title`, `book_page`, `concept`, `mission`, `keys`, `practice_file`, `practice_content`, `expected_content`) 정의 | Python import(`generate_practice.py`, `interactive_menu.py`, `omnivim_ai.py`) | 144개 팁 메타·초기 코드·정답·권장 키 데이터 |
| [`scripts/generate_practice.py`](file:///Users/coralstay/githubs/dev-tools/omnivim/scripts/generate_practice.py) | 144팁 멱등 스캐폴드 생성/검증기 (`152L`) | `TIPS`를 순회해 `README.md`·`expected_*`는 항상 동기화하고, `practice.*`·`.original_*`는 미존재 또는 `--force`일 때만 생성(학습자 작업 보호). `--verify`는 읽기 전용 누락 점검 | CLI(`--force`/`-f`, `--verify`/`-v`), `data/all_tips.py` | `practice/chXX/tipYY/` 4종 파일 생성·갱신 또는 누락 리포트, exit `0`/`1` |
| [`scripts/headless_plugin_shims.lua`](file:///Users/coralstay/githubs/dev-tools/omnivim/scripts/headless_plugin_shims.lua) | 헤드리스 Neovim 플러그인 대역 Lua 모듈 (`179L`) | `--clean` 헤드리스 채점 시 외부 플러그인 없이도 팁 124~134가 동작하도록 Hit-Enter 방지(`grepprg=true`), `vim-repeat`(`.` 대역), `vim-surround`(`cs"'`/`ds"`/`ysiw]`), `vim-commentary`(`gcc`), `vim-unimpaired`(`]e`/`[e`), `vim-argtextobj`(`daa`), `replaceWithRegister`(`griw`), `vim-exchange`(`cxiw` 2단계 상태기계) 구현 | `omnivim_ai.py`의 `nvim --headless --clean` Lua 로더 | 헤드리스 Neovim 키맵 등록 및 버퍼 변환 |
| [`scripts/omnivim_ai.py`](file:///Users/coralstay/githubs/dev-tools/omnivim/scripts/omnivim_ai.py) | AI 에이전트 헤드리스 제어 코어 & JSON CLI (`449L`) | `OmniVimAI` 클래스로 `list_tips`, `inspect_tip`, `execute_vim_keys`(`nvim --headless --clean -n` + `headless_plugin_shims.lua` + `nvim_feedkeys` 10초 타임아웃), `check_tip`, `reset_tip`, `solve_tip`(reset→키 주입→채점 멱등 루프) 제공. CLI 8개 서브커맨드(`tips`, `tip`, `exec`, `solve`, `check`, `reset`, `gui`, `keymaps`, 공통 `--json`) 지원 | CLI 서브커맨드·`--json`, `all_tips.py`, 대상 파일, `computer_use.py`(선택 의존) | 사람이 읽는 텍스트 또는 100% JSON 출력, 파일 편집/복구, exit `0`/`1` |
| [`scripts/mcp_server.py`](file:///Users/coralstay/githubs/dev-tools/omnivim/scripts/mcp_server.py) | Anthropic MCP 표준 stdio 서버 (`303L`) | JSON-RPC 2.0(`protocolVersion: 2024-11-05`) over `stdin`/`stdout`(로그는 `stderr` 분리)으로 `initialize`, `tools/list`, `tools/call`, `ping` 처리. 6개 MCP 도구(`omnivim_list_tips`, `omnivim_get_tip`, `omnivim_solve_tip`, `omnivim_apply_vim_keys`, `omnivim_trigger_gui_action`, `omnivim_get_unified_keymap`) 노출 | `stdin` JSON-RPC 요청 라인 | `stdout` JSON-RPC 응답 라인(`-32601`/`-32603` 오류 처리 포함) |
| [`scripts/computer_use.py`](file:///Users/coralstay/githubs/dev-tools/omnivim/scripts/computer_use.py) | macOS GUI 단축키 주입 브리지 (`176L`) | `ACTIONS` 딕셔너리(`focus-editor`, `explorer`, `terminal`, `compile`, `run-test`, `debug`, `format`, `rename` 등)를 AppleScript `osascript` `System Events` 키코드/키스트로크로 변환해 활성 JetBrains IDE 또는 VS Code 창에 주입 | `action` 이름, 선택 `target_app` (macOS Accessibility 권한 필요) | `(bool, msg)` 반환 및 활성 IDE GUI 단축키 실행 |
| [`scripts/audit_all.py`](file:///Users/coralstay/githubs/dev-tools/omnivim/scripts/audit_all.py) | 전수 시스템 무결성 감사 스위트 (`535L`) | `AuditRunner`로 9개 영역(`core_vim`, `ideavim`, `jetbrains_keymaps`, `vscode`, `terminal_vim_nvim`, `practice_tips` 정확히 144개, `scripts_functionality`, `documentation`, `ai_interfaces` MCP initialize 왕복 포함)을 정밀 검증 | `python3 scripts/audit_all.py` | 81+ 항목 `[PASS]`/`[FAIL]`/`[WARN]` 리포트, 실패 시 exit `1` |

##### D. `practice/` 22개 챕터 · 144개 실습 드릴(576파일) 및 `official_sources/` 요약

- **실습 드릴 표준 4-파일 템플릿** (`practice/<chXX_...>/<tipNN_...>/`):
  1. `README.md`: 원서 페이지·챕터·Concept·Mission·Recommended Keys·실습/채점/복원 명령 안내
  2. `practice.<ext>`: 학습자 편집 대상 파일 (확장자 분포: `.txt` 116, `.js` 13, `.css` 4, `.py` 3, `.html` 2, `.csv`/`.java`/`.log`/`.md`/`.sh`/`.ts` 각 1 = 총 144개)
  3. `expected_practice.<ext>`: `check.sh`/`OmniVimAI.check_tip()` 채점 기준 정답 파일 (144개)
  4. `.original_practice.<ext>`: `reset.sh`/`OmniVimAI.reset_tip()` 복원용 숨김 원본 백업 (144개)
- **22개 챕터 · 3개 트랙 전수 인벤토리**:

| 트랙 | 챕터 디렉터리 | 팁 범위 | 팁 수 / 파일 수 | 핵심 주제 |
| :--- | :--- | :---: | :---: | :--- |
| **Track 1: Practical Vim 원서 (ch01~ch20, 123팁)** | `ch01_the_vim_way` | Tip 001 ~ 006 | 6팁 / 24파일 | 마침표(`.`) 공식, DRY, 오퍼레이터-모션 결합 |
| | `ch02_normal_mode` | Tip 007 ~ 012 | 6팁 / 24파일 | Undo 청크, 반복 가능 편집, 숫자 증감(`C-a`/`C-x`) |
| | `ch03_insert_mode` | Tip 013 ~ 019 | 7팁 / 28파일 | `<C-h/w/u>`, `<C-o>` 일회성 노멀, `<C-r>=` 수식 레지스터 |
| | `ch04_visual_mode` | Tip 020 ~ 026 | 7팁 / 28파일 | 영역 재선택(`gv`), 열 블록(`<C-v>`), 멀티라인 수정 |
| | `ch05_cmdline_mode` | Tip 027 ~ 034 | 8팁 / 32파일 | Ex 명령 범위, `:copy`/`:move`, `:normal` 배치 |
| | `ch06_manage_multiple_files` | Tip 035 ~ 039 | 5팁 / 20파일 | 버퍼(`:ls`), 인자 목록(`:args`), 창 분할, 탭 |
| | `ch07_open_files_and_save` | Tip 040 ~ 044 | 5팁 / 20파일 | `:edit %:h`, `:find`, netrw, `sudo tee` 저장 |
| | `ch08_navigate_with_motions` | Tip 045 ~ 053 | 9팁 / 36파일 | `gj`/`gk`, 단어(`w`/`b`/`e`), `f`/`t`, 텍스트 오브젝트 |
| | `ch09_navigate_with_jumps` | Tip 054 ~ 059 | 6팁 / 24파일 | 점프 리스트(`<C-o>`/`<C-i>`), 변경 목록(`g;`), 마크 |
| | `ch10_copy_and_paste` | Tip 060 ~ 064 | 5팁 / 20파일 | 무명/명칭/시스템 레지스터, Visual 덮어쓰기 |
| | `ch11_macros` | Tip 065 ~ 072 | 8팁 / 32파일 | 매크로 녹화(`q`), `@@`, 직렬·병렬 실행, 매크로 편집 |
| | `ch12_matching_patterns` | Tip 073 ~ 077 | 5팁 / 20파일 | Very Magic(`\v`), 대소문자, 단어 경계, 하위 일치 |
| | `ch13_search` | Tip 078 ~ 085 | 8팁 / 32파일 | `*`/`#`, 검색 오프셋, 히스토리, 하이라이트 |
| | `ch14_substitution` | Tip 086 ~ 096 | 11팁 / 44파일 | `:s` 플래그(`/g`, `/c`), 레지스터·수식 연동 치환 |
| | `ch15_global_commands` | Tip 097 ~ 100 | 4팁 / 16파일 | `:global`, `:vglobal` 일괄 삭제·수집 |
| | `ch16_ctags` | Tip 101 ~ 105 | 5팁 / 20파일 | 태그 인덱싱, `<C-]>` 정의 점프, `<C-t>` 스택 복귀 |
| | `ch17_quickfix` | Tip 106 ~ 109 | 4팁 / 16파일 | `:cnext`/`:cprev`, Quickfix·Location 리스트 |
| | `ch18_grep` | Tip 110 ~ 112 | 3팁 / 12파일 | `:vimgrep`, 외부 `rg`/`grep` → Quickfix 파이프라인 |
| | `ch19_autocompletion` | Tip 113 ~ 119 | 7팁 / 28파일 | `<C-n>` 단어, `<C-x><C-l>` 행, 경로·Omni 완성 *(tip119 gitignored)* |
| | `ch20_spell_checker` | Tip 120 ~ 123 | 4팁 / 16파일 | `:setlocal spell`, `]s`, `z=`, `zg` *(tip120~121 gitignored)* |
| **Track 2: 모던 플러그인 (ch21, 11팁)** | `ch21_essential_plugins` | Tip 124 ~ 134 | 11팁 / 44파일 | `surround`, `repeat`, `commentary`, `unimpaired`, `argtextobj`, `entire`, `replaceWithRegister`, `exchange`, `matchit`, `highlightedyank`, `multi-cursor` |
| **Track 3: 크로스 IDE 실전 훈련 (ch22, 10팁)** | `ch22_ide_keymap_drills` | Tip 135 ~ 144 | 10팁 / 40파일 | 탐색기 포커스, 단일 컴파일/진단, 단일 테스트 디버그, 터미널 토글, 심볼 점프, 리팩터링, 창 분할, 플러그인 조합 훈련 |
| **원서 공식 예제 아카이브 (로컬 전용)** | [`official_sources/code/`](file:///Users/coralstay/githubs/dev-tools/omnivim/official_sources/code) | `essential.vim` + 21개 폴더 | 137파일 *(gitignore)* | 《Practical Vim, 2nd Ed.》 출판사 공식 예제 원본(로컬 참조용, 공개 저장소 미포함) |

#### 5.4 연결된 CLI 및 특이사항

- **CLI 링크 (5개)**: `~/githubs/bin/{omnivim,omnivim-ai,practice,check,reset}` → `../dev-tools/omnivim/bin/*`.
- **특이사항**:
  1. **저작권 경계 분리 (TASK-16)**: `official_sources/`(137파일), `scripts/data/all_tips.py`, 그리고 원서 예제와 동일한 `tip119`·`tip120`·`tip121`은 `.gitignore`로 공개 Git 이력에서 제외되어 있으나 로컬 디스크에는 완비(`144`팁 `576`파일, git 추적 `561`파일)되어 있습니다. 공개 클론 환경에서도 `interactive_menu.py`·`omnivim_ai.py`는 `all_tips.py` 부재 시 빈 목록으로 안전 저하(graceful degradation)합니다.
  2. **워킹트리 변경 1건**: `practice/ch01_the_vim_way/tip01_meet_the_dot_command/practice.js`가 실습 진행 흔적으로 수정(`M`) 상태입니다.
  3. **`check.sh` 동시성 주의**: 임시 diff 출력 경로가 고정된 `/tmp/vim_diff.txt`이므로 동시 다중 실행 시 덮어쓰기 경합이 발생할 수 있습니다(코드 하단 노트 3에도 명시).

---


<!-- BEGIN PART 03: maps/03-freeride-platform-and-doctree.md -->

## 03. freeride 플랫폼 루트 · doctree 엔진 · 스캐폴딩 트랙 구조 및 파일 역할 맵

- **작성일**: `2026-11-22`
- **상위 인덱스**: [../README.md](./README.md)
- **대상 경로 (Read-Only)**:
  - 마스터 연합 루트: [`~/githubs/freeride`](file:///Users/coralstay/githubs/freeride)
  - 중앙 CLI 엔진: [`~/githubs/freeride/doctree`](file:///Users/coralstay/githubs/freeride/doctree)
  - 전역 CLI 심링크: [`~/githubs/bin/doctree`](file:///Users/coralstay/githubs/bin/doctree)
  - 스캐폴딩 트랙 7종: [`handcrafted-ts`](file:///Users/coralstay/githubs/freeride/handcrafted-ts), [`architecture`](file:///Users/coralstay/githubs/freeride/architecture), [`business`](file:///Users/coralstay/githubs/freeride/business), [`learning`](file:///Users/coralstay/githubs/freeride/learning), [`math`](file:///Users/coralstay/githubs/freeride/math), [`real-estate`](file:///Users/coralstay/githubs/freeride/real-estate), [`research`](file:///Users/coralstay/githubs/freeride/research)
- **조사 원칙**: `~/githubs` 100% 읽기 전용(Read-Only) 전수 실측. 모든 디렉터리와 말단 파일을 최하단까지 확인하고 **역할 · 동작 · 입력(In) · 출력(Out)** 4요소를 근거 기반으로 기록한다.

---

### 1. `freeride` 마스터 연합 루트 구조 및 토폴로지

[`freeride`](file:///Users/coralstay/githubs/freeride) (`F.R.E.E.-R.I.D.E.`: *Federated Repositories for Extracting Every Reference Into Developer-Executed Katas*)는 234권의 원서 PDF 메타데이터를 중앙 CLI([`doctree`](file:///Users/coralstay/githubs/freeride/doctree))로 관리하고, 15개 하위 트랙·도구 컴포넌트를 규격화하는 마스터 연합 루트 저장소(`git@github.com:coralstay/freeride.git`, 브랜치 `main`, 최신 커밋 `a050b9f`)다.

#### 1.1 `freeride` 루트 전체 트리 (`tree` 구조)

```text
~/githubs/freeride/
├── .DS_Store                                # macOS Finder 메타데이터 (gitignored)
├── .git/                                    # 마스터 연합 루트 Git 저장소 (origin: coralstay/freeride.git)
├── .gitignore                               # 하위 전체 디렉터리(/*/)·심링크·PDF/EPUB·.opensource/ 차단 규칙
├── .mailmap                                 # Git 작성자 신원 매핑 안내 (2026-11-06 이후 비움)
├── .source-header.json                      # source-header CLI 프론트매터 검사 include/exclude 규칙
├── LICENSE                                  # GNU AGPL-3.0-only 라이선스 전문
├── README.md                                # freeride 마스터 구현 계획서 (Step 0~4, DOT 표준, 파일 사전)
├── layout.yaml                              # 15개 하위 컴포넌트 및 3대 프로필(controller/handcrafted/toolchain) SSOT 명세
│
├── [독립 Git 저장소 — 7개 디렉터리 + 1개 심링크 = 8개]
├── doctree/                                 # [controller] 중앙 대장·동기화·보안감사·OCR/VLM/IR·스캐폴딩 CLI (상세: §2~§5)
├── handcrafted-cpp/                         # [handcrafted] C/C++·Linux·알고리즘 기준 모델 (PDF 20권, .doctree-track.yaml 보유)
├── handcrafted-java/                        # [handcrafted] Java·JVM 생태계 실습 트랙 (PDF 0권)
├── handcrafted-python/                      # [handcrafted] Python·AI·ML·LLM·데이터과학 트랙 (PDF 13권, .doctree-track.yaml 보유)
├── coding-style-refactoring-principles/     # [handcrafted] SW 공학 9대 명저 실습 트랙 (PDF 9권)
├── databases/                               # [handcrafted] DB 18권 SQL·스키마·튜닝 실습 트랙 (PDF 18권)
├── devOps-LifeCycle/                        # [handcrafted] Terraform·AWS 클라우드·보안 실습 트랙 (PDF 19권)
├── dev-toolchain -> ../dev-tools/dev-toolchain  # [toolchain] 독립 SSOT 저장소로 연결된 상대 심볼릭 링크
│
└── [스캐폴딩 트랙 일반 디렉터리 — .git 없음, 7개 (상세: §6)]
    ├── handcrafted-ts/                      # [handcrafted] JS·TS·React·Next.js 스캐폴딩 트랙 (18개 말단 파일, 3개 빈 분류 쌍)
    ├── architecture/                        # [handcrafted] 건축·건설관리 스캐폴딩 트랙 (18개 말단 파일, 2개 빈 분류 쌍)
    ├── business/                            # [handcrafted] 경영·회계·금융·보험 스캐폴딩 트랙 (18개 말단 파일, 5개 빈 분류 쌍)
    ├── learning/                            # [handcrafted] 학습·글쓰기·교양·영어·PM 스캐폴딩 트랙 (18개 말단 파일, 5개 빈 분류 쌍)
    ├── math/                                # [handcrafted] 수학 5대 분야 스캐폴딩 트랙 (18개 말단 파일, 5개 빈 분류 쌍)
    ├── real-estate/                         # [handcrafted] 부동산·감정평가·법 스캐폴딩 트랙 (18개 말단 파일, 3개 빈 분류 쌍)
    └── research/                            # [handcrafted] 논문·심화 리서치 스캐폴딩 트랙 (18개 말단 파일, 0개 하위 분류)
```

#### 1.2 `freeride` 루트 개별 파일 및 심링크 역할 · 동작 · 입출력 맵

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`.git/`](file:///Users/coralstay/githubs/freeride/.git) | 루트 Git 메타데이터 저장소 | 루트 문서·명세(`README.md`, `layout.yaml`, `LICENSE`, 설정 파일)의 버전 이력 관리 (`main...origin/main`, 커밋 `a050b9f`) | Git 커밋·풀·푸시 명령 | 루트 저장소 커밋 그래프 및 원격 동기화 상태 |
| [`.gitignore`](file:///Users/coralstay/githubs/freeride/.gitignore) | 루트 Git 추적 차단 규칙서 | `/*/` 패턴과 15개 하위 디렉터리명·`dev-toolchain` 심링크·`.DS_Store`·`*.pdf`·`*.epub`·`.opensource/`를 모두 무시해 하위 독립 저장소가 루트 인덱스에 혼입되지 않게 차단 | Git 워킹 트리 경로 목록 | 루트 저장소가 추적에서 제외할 경로 집합 |
| [`.mailmap`](file:///Users/coralstay/githubs/freeride/.mailmap) | Git 작성자 신원 정규화 파일 | 주석 2줄만 포함한 빈 매핑 파일로, 2026-11-06 새 출발 이후 옛 신원 이력이 없음을 기록하고 백업 위치 안내 | `git log` / `git shortlog` 실행 시 작성자 메타데이터 | 변경 없음(전역 `mailmap.file` 호환 플레이스홀더) |
| [`.source-header.json`](file:///Users/coralstay/githubs/freeride/.source-header.json) | 소스 파일 프론트매터 검사 설정 | `~/githubs/bin/source-header`가 `**` 전체를 대상으로 하되 `README.md`, `CHANGELOG.md`, `backlog/**`, `.opensource/**`, `contents/**`, `content_data/**`, `node_modules/**`, `.venv/**`, `__pycache__/**`, `.skeleton/**`, `practice/**/main.*`를 제외하도록 규정 | `source-header` CLI 실행 | 헤더 검사 대상/제외 파일 필터 목록 |
| [`.DS_Store`](file:///Users/coralstay/githubs/freeride/.DS_Store) | macOS Finder 폴더 뷰 캐시 | Finder 아이콘·정렬 상태 저장 (`.gitignore`로 추적 제외) | macOS Finder 탐색 이벤트 | 바이너리 폴더 레이아웃 캐시 |
| [`LICENSE`](file:///Users/coralstay/githubs/freeride/LICENSE) | 루트 저장소 라이선스 전문 | 루트에서 직접 작성한 문서·설정에 GNU AGPL-3.0-only 법적 조건 부여 (하위 디렉터리는 각자 별도 라이선스 적용) | 사용자·기여자의 복제/배포 행위 | AGPL-3.0-only 권리·의무 고지 |
| [`README.md`](file:///Users/coralstay/githubs/freeride/README.md) | 마스터 아키텍처·구현 계획서 | 3대 원칙(`doctree` 선행, `contents/` 통일, Graphviz DOT 단일 확정), Step 0~4 진행 현황·흐름도, 7대 시각 자료 DOT 규격, `doctree`·로컬 프로젝트 파일 사전을 문서화 | 개발자·AI 에이전트 열람 | 연합 플랫폼 전체 워크플로 및 규격 가이드 |
| [`layout.yaml`](file:///Users/coralstay/githubs/freeride/layout.yaml) | 연합 워크스페이스 토폴로지 SSOT 명세 | `schema_version: 1` 아래 `workspace`, 15개 `components`(프로필·경로·원격 URL·역할), 3개 `profiles`(`controller`, `handcrafted`, `toolchain`)의 표준 디렉터리·필수 파일·gitignore 규격을 선언 | 아키텍트·자동화 도구·문서 감사기 참조 | 15개 컴포넌트 토폴로지 정의 및 3대 레이아웃 스키마 |
| [`dev-toolchain`](file:///Users/coralstay/githubs/freeride/dev-toolchain) | 외부 SSOT 툴체인 심볼릭 링크 | 상대 심링크 `../dev-tools/dev-toolchain` → 실제 경로 [`~/githubs/dev-tools/dev-toolchain`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain) (독립 Git 저장소 `coralstay/dev-toolchain.git`, `main [ahead 4]`)로 포워딩 | 경로 접근(`cd`, `ls`, 스크립트 참조) | `dev-tools/dev-toolchain` 워크스페이스 실체 |

#### 1.3 `layout.yaml` 3대 프로필 및 15개 하위 컴포넌트 토폴로지 매핑 표

> **참고 (8개 vs 15개 구조 실체)**: [`freeride/README.md`](file:///Users/coralstay/githubs/freeride/README.md)는 초기 구축 시점 기준 "로컬 8개 프로젝트"를 언급하지만, 실제 [`layout.yaml`](file:///Users/coralstay/githubs/freeride/layout.yaml)은 **15개 컴포넌트**를 정의한다. 디스크 실측 결과 정확히 **8개가 독립 Git 저장소**(직접 디렉터리 7개 + `dev-toolchain` 심링크 1개)이고, 나머지 **7개가 `.git` 없는 스캐폴딩 트랙 디렉터리**로 구성되어 있다.

##### 프로필 3종 규격 (`layout.yaml` vs `doctree/config/project_layout_profiles.yaml`)

| 프로필 | `layout.yaml` 정의 | `project_layout_profiles.yaml` 정의 | 표준 최상위 디렉터리 | 필수 파일 | 필수 `.gitignore` 항목 |
| :--- | :---: | :---: | :--- | :--- | :--- |
| `controller` | O | 미정의 *(로컬 프로젝트 스캐폴드 대상 외)* | `config`, `snapshots`, `src`, `tests` | `.gitignore`, `README.md`, `pyproject.toml`, `requirements.txt`, `config/{category_tree,content_category_map,project_layout_profiles}.yaml` | `/snapshots/`, `credentials.json`, `token.json` |
| `handcrafted` | O | O (`MANDATORY_PROFILE_DIRECTORIES` 강제) | `content_data`, `contents`, `practice`, `scripts`, `tips`, `.opensource` | `.gitignore`, `README.md`, `PROJECT_STRUCTURE.md`, `PRACTICE_GUIDE.md`, `scripts/{run,test,reset,locate,snippets,help}.sh` | `/contents/`, `/content_data/`, `practice/**/README.md`, `practice/**/assets/`, `practice/**/.skeleton/` |
| `toolchain` | O | O | `contents`, `docs`, `scripts`, `spec` | `.gitignore`, `README.md`, `install.sh`, `uninstall.sh` | `/contents/` |

##### 15개 하위 컴포넌트 전체 매핑 표

| # | 컴포넌트 경로 | 프로필 | 유형 / 실제 Git 실체 | `layout.yaml` 원격 선언 | `.doctree-track.yaml` | 로컬 PDF 수 | 역할 (`layout.yaml` 근거) |
| :-: | :--- | :--- | :--- | :--- | :-: | :-: | :--- |
| 1 | [`doctree/`](file:///Users/coralstay/githubs/freeride/doctree) | `controller` | **Git 저장소** (`main [ahead 1]`, `coralstay/doctree.git`) | `coralstay/doctree.git` | 없음 | 0 | 구글 드라이브 도서 대장 관리, 3-Way 동기화, 디렉터리 스캐폴딩 및 PDF/OCR/VLM/IR CLI |
| 2 | [`handcrafted-cpp/`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp) | `handcrafted` | **Git 저장소** (`main`, `coralstay/handcrafted-cpp.git`) | `coralstay/handcrafted-cpp.git` | **있음** | 20 | C/C++ 및 Linux 시스템 프로그래밍·알고리즘 실습 프레임워크 (표준 기준 모델) |
| 3 | [`handcrafted-java/`](file:///Users/coralstay/githubs/freeride/handcrafted-java) | `handcrafted` | **Git 저장소** (`main`, `coralstay/handcrafted-java.git`) | `coralstay/handcrafted-java.git` | 없음 | 0 | Java 및 JVM 생태계 실습 프레임워크 |
| 4 | [`handcrafted-python/`](file:///Users/coralstay/githubs/freeride/handcrafted-python) | `handcrafted` | **Git 저장소** (`main`, `coralstay/handcrafted-python.git`) | `null` *(드리프트: 실제 Git 승격 완료)* | **있음** | 13 | Python 코어 및 AI·ML·LLM·데이터 과학 실습 프레임워크 |
| 5 | [`coding-style-refactoring-principles/`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles) | `handcrafted` | **Git 저장소** (`main`, `coralstay/coding-style-refactoring-principles.git`) | `coralstay/coding-style-refactoring-principles.git` | 없음 | 9 | 소프트웨어 공학 9대 명저 클린 코드·리팩터링·테스팅 다국어 실습 프레임워크 |
| 6 | [`databases/`](file:///Users/coralstay/githubs/freeride/databases) | `handcrafted` | **Git 저장소** (`main`, `coralstay/databases.git`) | `coralstay/databases.git` | 없음 | 18 | 데이터베이스 18권 SQL·스키마·실행계획 튜닝 실습 프레임워크 |
| 7 | [`devOps-LifeCycle/`](file:///Users/coralstay/githubs/freeride/devOps-LifeCycle) | `handcrafted` | **Git 저장소** (`main`, `coralstay/devOps-LifeCycle.git`) | `coralstay/devOps-LifeCycle.git` | 없음 | 19 | Terraform 기반 AWS 클라우드 인프라·아키텍처·보안 자격증 실습 프레임워크 |
| 8 | [`dev-toolchain`](file:///Users/coralstay/githubs/freeride/dev-toolchain) | `toolchain` | **심링크 → Git 저장소** (`../dev-tools/dev-toolchain`, `coralstay/dev-toolchain.git`) | `coralstay/dev-toolchain.git` (`ssot_path` 지정) | 없음 | 0 | macOS 언어 런타임(asdf) 및 오픈소스 툴체인(`@oss`) 통합 버전 매니저 |
| 9 | [`handcrafted-ts/`](file:///Users/coralstay/githubs/freeride/handcrafted-ts) | `handcrafted` | 일반 디렉터리 (No `.git`) | `null` | 없음 | 0 | JavaScript·TypeScript·React·Next.js 웹 애플리케이션 실습 프레임워크 |
| 10 | [`math/`](file:///Users/coralstay/githubs/freeride/math) | `handcrafted` | 일반 디렉터리 (No `.git`) | `null` | 없음 | 0 | 수학 13권(실측 배정 14권) 수식·증명·코드 실습 프레임워크 |
| 11 | [`real-estate/`](file:///Users/coralstay/githubs/freeride/real-estate) | `handcrafted` | 일반 디렉터리 (No `.git`) | `null` | 없음 | 0 | 부동산·감정평가사·도시개발법·토지보상·법문서(17권) 실무 계산·사례 실습 |
| 12 | [`architecture/`](file:///Users/coralstay/githubs/freeride/architecture) | `handcrafted` | 일반 디렉터리 (No `.git`) | `null` | 없음 | 0 | 건축기사·실내건축기사·건설사업관리(6권) 실습 프레임워크 |
| 13 | [`business/`](file:///Users/coralstay/githubs/freeride/business) | `handcrafted` | 일반 디렉터리 (No `.git`) | `null` | 없음 | 0 | 재경관리사·보험계리사·핀테크·리스크·호텔경영·보건의료(13권 표기, 실측 배정 15권) |
| 14 | [`learning/`](file:///Users/coralstay/githubs/freeride/learning) | `handcrafted` | 일반 디렉터리 (No `.git`) | `null` | 없음 | 0 | 세컨드 브레인·학습법·개발자 글쓰기·교양과학·영어 어휘·PMBOK(14권) |
| 15 | [`research/`](file:///Users/coralstay/githubs/freeride/research) | `handcrafted` | 일반 디렉터리 (No `.git`) | `null` | 없음 | 0 | 논문 및 심화 기술 리서치 실습 프레임워크 (실측 논문 배정 13권) |

> 로컬 PDF 실측 합계: `20 + 13 + 9 + 18 + 19 = 79권` — [`doctree/snapshots/.local_contents_cache.json`](file:///Users/coralstay/githubs/freeride/doctree/snapshots/.local_contents_cache.json)의 캐시 엔트리 수(`79`개)와 100% 일치한다.

---

### 2. `freeride/doctree` 전체 `tree` 구조 및 전역 CLI 연결

[`~/githubs/freeride/doctree`](file:///Users/coralstay/githubs/freeride/doctree)는 `freeride` 연합의 중앙 컨트롤 타워이자 Python 3.11+(`src/` 레이아웃, `pyproject.toml`) 기반 CLI 엔진이다.
- **Git 상태 (실측)**: `main...origin/main [ahead 1]` (`origin: git@github.com:coralstay/doctree.git`), HEAD `2e6cc6b` (`refactor(pipeline): convert intermediate page artifacts to .txt and support .ocr.txt/.vlm.txt caches`). 워킹 트리에 수정(`M`) 13건, 미추적(`??`) 6건(`src/doctree/pipeline/`, `src/doctree/drive_sync/contents_organizer.py`, `src/doctree/runtime_env/track_manifest.py` 및 각 테스트)이 존재한다.
- **디렉터리 참고**: `doctree` 루트에는 `scripts/` 디렉터리가 존재하지 않는다. 설치/해제 스크립트는 루트의 [`install.sh`](file:///Users/coralstay/githubs/freeride/doctree/install.sh)·[`uninstall.sh`](file:///Users/coralstay/githubs/freeride/doctree/uninstall.sh)이며, 학습 트랙용 `scripts/*.sh` 템플릿은 [`project_scaffolder.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/runtime_env/project_scaffolder.py) 내부에 내장되어 있다.

#### 2.1 `doctree` 최하단 말단 파일 전체 트리 (`tree` 구조)

*(빌드·테스트 런타임 캐시 내부 파일인 `.git/`, `.venv/`, `.hypothesis/`, `.pytest_cache/`, `.ruff_cache/`, `__pycache__/`는 디렉터리 노드만 표기하고, 프로젝트의 모든 실제 소스·설정·문서·테스트·IDE·패키징 말단 파일은 100% 전수 나열한다.)*

```text
~/githubs/freeride/doctree/
├── .agents/
│   └── skills/
│       └── invariant-grilling-and-fuzzing/
│           └── SKILL.md
├── .coverage                                        # pytest-cov 커버리지 SQLite 데이터 (gitignored)
├── .env                                             # 로컬 런타임 환경 변수 실파일 (gitignored, 비밀값 비공개)
├── .env.example                                     # 환경 변수 설정 템플릿
├── .git/                                            # Git 저장소 (main, ahead 1 + 워킹 트리 변경)
├── .gitignore                                       # 시크릿·스냅샷·캐시·빌드물·content_category_map.yaml 차단
├── .hypothesis/                                     # Hypothesis 퍼징 상수/예제 캐시 디렉터리 (gitignored)
├── .idea/                                           # JetBrains/PyCharm IDE 설정 (gitignored)
│   ├── .gitignore
│   ├── doctree.iml
│   ├── misc.xml
│   ├── modules.xml
│   ├── vcs.xml
│   ├── workspace.xml
│   └── inspectionProfiles/
│       ├── Project_Default.xml
│       └── profiles_settings.xml
├── .mailmap                                         # 전역 mailmap 호환 안내 파일
├── .opensource/                                     # @oss 오픈소스 도구 버전 고정 심링크 모음 (gitignored)
│   ├── Backlog.md -> ~/githubs/opensource/in-use/Backlog.md/v1.55.3
│   ├── ruff -> ~/githubs/opensource/in-use/ruff/0.16.5
│   └── vulture -> ~/githubs/opensource/in-use/vulture/v2.16
├── .pytest_cache/                                   # pytest 실행 캐시 (gitignored)
├── .ruff_cache/                                     # ruff 정적 분석 캐시 (gitignored)
├── .source-header.json                              # source-header 검사 include/exclude 규칙
├── .tool-versions                                   # asdf 언어 런타임 및 @oss 도구 버전 핀 파일
├── .venv/                                           # 프로젝트 전용 Python 3.12 가상환경 (editable 설치, gitignored)
├── AGENTS.md                                        # 분류·스냅샷 아키텍처 불변 규칙 정의서
├── LICENSE                                          # GNU AGPL-3.0-only 전문
├── README.md                                        # 프로젝트 종합 매뉴얼·스키마·PEP·CLI 레퍼런스
├── backlog/                                         # Backlog.md 칸반/ADR 관리 디렉터리
│   ├── .locks/                                      # (빈 디렉터리) 동시성 락 저장소
│   ├── archive/
│   │   ├── drafts/                                  # (빈 디렉터리)
│   │   ├── milestones/                              # (빈 디렉터리)
│   │   └── tasks/                                   # (빈 디렉터리)
│   ├── completed/                                   # (빈 디렉터리)
│   ├── config.yml                                   # Backlog.md 프로젝트 설정 (task_prefix: kbi)
│   ├── decisions/
│   │   ├── decision-1 - PDF→Markdown-파이프라인-폐기-드라이브-도서-목록-대장으로-전환.md
│   │   ├── decision-2 - Drive-인증은-OAuth-테스트-모드-수동-실행.md
│   │   └── decision-3 - 고정-분류-트리와-파일-ID별-배정.md
│   ├── docs/                                        # (빈 디렉터리)
│   ├── drafts/                                      # (빈 디렉터리)
│   ├── milestones/                                  # (빈 디렉터리)
│   └── tasks/
│       ├── kbi-1 - 파이프라인-컴포넌트-삭제-및-knowledge-base-index로-이름-변경.md
│       ├── kbi-2 - Drive-조회-모듈을-목록-전용으로-정리.md
│       ├── kbi-3 - categories.yaml-기반-분야-분류.md
│       ├── kbi-4 - 스냅샷-저장과-변경-이력.md
│       ├── kbi-5 - 중복·파일명-점검.md
│       └── kbi-6 - 대장-렌더링과-kb-index-update-명령.md
├── config/
│   ├── category_tree.yaml                           # 16개 대분야·55개 세부분야 고정 분류 트리 SSOT
│   ├── content_category_map.example.yaml            # Drive file_id -> category_id 매핑 예시 템플릿
│   ├── content_category_map.yaml                    # 실제 234권 Drive file_id 배정표 (로컬 전용, gitignored)
│   └── project_layout_profiles.yaml                 # handcrafted / toolchain 레이아웃 프로필 규격서
├── credentials.json                                 # Google OAuth 2.0 클라이언트 자격증명 (로컬 전용, gitignored)
├── docs/
│   └── screenshots/                                 # Rich Console(record=True) SVG 실행 캡처 9종
│       ├── doctree_audit.svg
│       ├── doctree_classify.svg
│       ├── doctree_error_guard.svg
│       ├── doctree_layout.svg
│       ├── doctree_parse.svg
│       ├── doctree_practice.svg
│       ├── doctree_scaffold.svg
│       ├── doctree_sync.svg
│       └── doctree_update.svg
├── install.sh                                       # .venv 생성·editable 설치·전역 심링크 등록 스크립트
├── pyproject.toml                                   # PEP 517/518/621 패키지·엔트리포인트·pytest·coverage(100%)·ruff·vulture 설정
├── requirements.txt                                 # 런타임 및 개발·테스트 의존성 목록
├── snapshots/                                       # 일별 Drive 스냅샷 및 해시 캐시 (gitignored)
│   ├── .local_contents_cache.json                   # 로컬 */contents/*.pdf 79권 SHA-256 캐시
│   ├── 2026-10-21.json                              # 232권 스냅샷 (2026-10-21T23:05:56+09:00)
│   ├── 2026-10-22.json                              # 234권 스냅샷 (2026-10-22T14:46:58+09:00)
│   ├── 2026-10-27.json                              # 234권 스냅샷 (2026-10-27T20:34:00+09:00)
│   └── 2026-10-28.json                              # 234권 스냅샷 (2026-10-28T01:48:07+09:00)
├── src/
│   ├── doctree/                                     # 6개 도메인 패키지, 총 32개 말단 파일 (Python 31 + Swift 1)
│   │   ├── __init__.py
│   │   ├── content_taxonomy/
│   │   │   ├── __init__.py
│   │   │   ├── category_classifier.py
│   │   │   ├── duplicate_and_naming_linter.py
│   │   │   ├── practice_kata_builder.py
│   │   │   └── snippet_registry.py
│   │   ├── doctree_cli/
│   │   │   ├── __init__.py
│   │   │   ├── command_dispatcher.py
│   │   │   └── terminal_tree_renderer.py
│   │   ├── drive_sync/
│   │   │   ├── __init__.py
│   │   │   ├── contents_organizer.py
│   │   │   ├── drive_pdf_fetcher.py
│   │   │   ├── snapshot_diff_tracker.py
│   │   │   └── workspace_sync_engine.py
│   │   ├── pdf_threat_audit/
│   │   │   ├── __init__.py
│   │   │   ├── pdf_byte_inspector.py
│   │   │   ├── pdf_page_ingestor.py
│   │   │   └── threat_intel_client.py
│   │   ├── pipeline/
│   │   │   ├── __init__.py
│   │   │   ├── book_structurer.py
│   │   │   ├── ocr_pdf.swift
│   │   │   ├── section_ir.py
│   │   │   ├── two_stage_vlm.py
│   │   │   ├── verify_rules.py
│   │   │   ├── vision_ocr.py
│   │   │   └── vlm_prompts.py
│   │   └── runtime_env/
│   │       ├── __init__.py
│   │       ├── boundary_errors.py
│   │       ├── layout_profile_store.py
│   │       ├── project_scaffolder.py
│   │       ├── track_manifest.py
│   │       └── workspace_settings.py
│   └── doctree.egg-info/                            # setuptools editable 메타데이터 (gitignored)
│       ├── PKG-INFO
│       ├── SOURCES.txt
│       ├── dependency_links.txt
│       ├── entry_points.txt
│       ├── requires.txt
│       └── top_level.txt
├── tests/                                           # 6개 도메인 테스트, 총 34개 말단 파일 (test_*.py 24 + __init__ 6 + 명세 4)
│   ├── __init__.py
│   ├── content_taxonomy/
│   │   ├── __init__.py
│   │   ├── test_category_classifier.py
│   │   ├── test_duplicate_and_naming_linter.py
│   │   ├── test_practice_kata_builder.py
│   │   └── test_snippet_registry.py
│   ├── doctree_cli/
│   │   ├── __init__.py
│   │   ├── cli_golden_transcripts.yaml
│   │   ├── doctree_workflows.feature
│   │   ├── test_command_dispatcher.py
│   │   └── test_terminal_tree_renderer.py
│   ├── drive_sync/
│   │   ├── __init__.py
│   │   ├── drive_api_cassettes.yaml
│   │   ├── test_contents_organizer.py
│   │   ├── test_drive_pdf_fetcher.py
│   │   ├── test_snapshot_diff_tracker.py
│   │   └── test_workspace_sync_engine.py
│   ├── pdf_threat_audit/
│   │   ├── __init__.py
│   │   ├── http_cassettes.yaml
│   │   ├── test_pdf_byte_inspector.py
│   │   ├── test_pdf_page_ingestor.py
│   │   └── test_threat_intel_client.py
│   ├── pipeline/                                    # 참고: __init__.py 미존재
│   │   ├── test_book_structurer.py
│   │   ├── test_section_ir.py
│   │   ├── test_two_stage_vlm.py
│   │   ├── test_verify_rules.py
│   │   ├── test_vision_ocr.py
│   │   └── test_vlm_prompts.py
│   └── runtime_env/
│       ├── __init__.py
│       ├── test_boundary_errors.py
│       ├── test_layout_profile_store.py
│       ├── test_project_scaffolder.py
│       ├── test_track_manifest.py
│       └── test_workspace_settings.py
├── token.json                                       # OAuth 2.0 액세스/리프레시 토큰 (로컬 전용, gitignored)
└── uninstall.sh                                     # 전역 심링크 제거 스크립트
```

#### 2.2 연결된 `~/githubs/bin/doctree` 전역 CLI 체인 및 특이사항

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| `~/.local/bin/doctree` | 사용자 PATH 진입 심링크 | `~/githubs/bin/doctree`로 포워딩하는 1차 심볼릭 링크 | 셸 `doctree <args...>` 호출 | `~/githubs/bin/doctree` 실행 위임 |
| [`~/githubs/bin/doctree`](file:///Users/coralstay/githubs/bin/doctree) | 워크스페이스 공용 `bin/` 심링크 | 상대 경로 `../freeride/doctree/.venv/bin/doctree`로 포워딩하는 2차 심볼릭 링크 | CLI 인자·환경 변수 | `.venv/bin/doctree` 실행 위임 |
| [`doctree/.venv/bin/doctree`](file:///Users/coralstay/githubs/freeride/doctree/.venv/bin/doctree) | Console Script 래퍼 실행 파일 | `#!~/githubs/freeride/doctree/.venv/bin/python3`로 구동되어 `doctree.doctree_cli.command_dispatcher:main()` 호출 | `sys.argv`, `os.environ`, CWD | stdout/stderr 출력 및 종료 코드(`0` / `1` / `130`) |

- **특이사항 1 (Editable 실시간 반영)**: `.venv/lib/python3.12/site-packages/`에 `__editable__.doctree-0.1.0.pth`와 `_doctree_src.pth`(둘 다 `~/githubs/freeride/doctree/src` 지정)가 설치되어 있어, 미커밋 상태의 신규 패키지(`pipeline/`, `contents_organizer.py`, `track_manifest.py`)도 `doctree` 전역 명령에서 즉시 로드된다.
- **특이사항 2 (`google-genai` 미설치)**: `pyproject.toml`에 `[project.optional-dependencies].pipeline = ["google-genai>=1.0.0"]`가 추가되었으나 현재 `.venv`의 `site-packages`에는 `google-genai`가 설치되어 있지 않다. 따라서 `doctree vlm` 실호출 시 `GeminiVlmClient`가 지연 임포트 단계에서 `SnapshotStorageError`를 발생시킨다.
- **특이사항 3 (레거시 `.env` 잔재)**: 로컬 `.env`에는 `GOOGLE_DRIVE_FOLDER_ID` 외에 폐기된 구 파이프라인의 키 이름(`OPENAI_API_KEY`, `OPENAI_MODEL`, `SIMILARITY_THRESHOLD`)이 남아 있고, 신규 `GEMINI_API_KEY` 키는 정의되어 있지 않다.

---

### 3. `doctree` 루트 설정 · 문서 · 백로그 · 스냅샷 · IDE 파일 맵

#### 3.1 루트 설정 · 스크립트 · 자격증명 · 에이전트/툴체인 숨김 파일

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`pyproject.toml`](file:///Users/coralstay/githubs/freeride/doctree/pyproject.toml) | PEP 517/518/621 단일 빌드·품질 설정서 | 패키지 메타(`doctree 0.1.0`, Python `>=3.11`), 6개 런타임 의존성, `dev`/`pipeline` extras, console script `doctree`, `ocr_pdf.swift` package-data, pytest 마커(`unit`/`integration`/`e2e`), coverage `branch=true, fail_under=100`, ruff(`C901<=7`, `PLR0912/0913<=7`, `PLR0915<=50`), vulture 설정 선언 | `pip`, `pytest`, `ruff`, `vulture` 도구 실행 | 패키지 빌드 메타데이터 및 정적·커버리지 품질 게이트 기준 |
| [`requirements.txt`](file:///Users/coralstay/githubs/freeride/doctree/requirements.txt) | 평탄 의존성 목록 | 런타임 6종(`google-api-python-client`, `google-auth-httplib2`, `google-auth-oauthlib`, `PyYAML`, `python-dotenv`, `rich`) + 개발 7종(`pytest`, `pytest-cov`, `coverage`, `pytest-bdd`, `pytest-html`, `ruff`, `vulture`) 명시 *(참고: `hypothesis`, `google-genai` 미기재)* | `pip install -r requirements.txt` | 가상환경 패키지 설치 |
| [`.tool-versions`](file:///Users/coralstay/githubs/freeride/doctree/.tool-versions) | asdf & `@oss` 도구 버전 핀 파일 | `python 3.12.13`, `uv 0.12.9` 및 주석 태그 `# @oss`로 `ruff 0.16.5`, `vulture v2.16`, `Backlog.md v1.55.3` 버전 고정 | `asdf`, `dev-toolchain` | 프로젝트 런타임 및 오픈소스 툴체인 버전 해석 |
| [`.opensource/`](file:///Users/coralstay/githubs/freeride/doctree/.opensource) | `@oss` 심링크 디렉터리 | `Backlog.md`, `ruff`, `vulture` 3개 심링크를 `~/githubs/opensource/in-use/<tool>/<ver>`로 연결 (gitignored) | `dev-toolchain` 관리 스크립트 | 로컬 고정 버전 바이너리 접근 경로 |
| [`install.sh`](file:///Users/coralstay/githubs/freeride/doctree/install.sh) | 전역 CLI 설치 스크립트 (`755`) | `.venv` 미존재 시 `python3 -m venv` 생성 → `pip install -e .` 실행 → `${DOCTREE_BIN_DIR:-~/.local/bin}/doctree` 심링크를 `.venv/bin/doctree`로 멱등 생성 | 환경 변수 `DOCTREE_BIN_DIR`(선택), `pyproject.toml` | `.venv/` 설치 및 전역 `doctree` 심링크 |
| [`uninstall.sh`](file:///Users/coralstay/githubs/freeride/doctree/uninstall.sh) | 전역 CLI 링크 제거 스크립트 (`755`) | `${DOCTREE_BIN_DIR:-~/.local/bin}/doctree`가 심링크 또는 일반 파일일 때만 `rm -f` 수행 (`.venv`와 저장소는 보존) | 환경 변수 `DOCTREE_BIN_DIR`(선택) | 전역 CLI 심링크 삭제 및 상태 메시지 |
| [`AGENTS.md`](file:///Users/coralstay/githubs/freeride/doctree/AGENTS.md) | AI 에이전트 작업 불변 규칙서 | `category_tree.yaml` SSOT, `content_category_map.yaml` 명시적 ID 배정, 추측 분류 금지, `--strict` 스냅샷 보호, `ledger/` 미생성, 오프라인 테스트 원칙을 8개 조항으로 명시 | 코딩 에이전트 세션 컨텍스트 | 아키텍처 불변 제약 준수 |
| [`.agents/skills/invariant-grilling-and-fuzzing/SKILL.md`](file:///Users/coralstay/githubs/freeride/doctree/.agents/skills/invariant-grilling-and-fuzzing/SKILL.md) | 리팩터링·퍼징 전문 스킬 정의서 | 기능 동결 상태의 4대 핵심 경계 Hypothesis 속성 퍼징, 10-Pass 엔지니어링 프로토콜(AST 적합성·불변/슬롯·NFC·압축폭탄 방어·원자 교체·상태기계·메타모픽·뮤테이션), 3대 품질 게이트(`ruff`, `vulture`, `pytest --cov=100%`) 절차 정의 | 에이전트 그릴링/퍼징 요청 | 10-Pass 검증 및 하드 품질 게이트 실행 지침 |
| [`README.md`](file:///Users/coralstay/githubs/freeride/doctree/README.md) | `doctree` 종합 기술 매뉴얼 | 7대 핵심 특징, 5대 아키텍처 불변식, Mermaid 4대 경계 흐름도, `src/`↔`tests/` 아틀라스, 5대 입출력 스키마, SVG 스크린샷 9종, Code Complete 2·PEP·경계 예외 표, CLI 레퍼런스 문서화 | 사용자·개발자·AI 에이전트 열람 | 사용법·아키텍처·테스트 검증 가이드 |
| [`LICENSE`](file:///Users/coralstay/githubs/freeride/doctree/LICENSE) | 소프트웨어 라이선스 전문 | GNU AGPL-3.0-only 전문 보관 | 법적 고지 참조 | 라이선스 조건 선언 |
| [`.gitignore`](file:///Users/coralstay/githubs/freeride/doctree/.gitignore) | Git 추적 제외 규칙서 | 시크릿(`.env`, `credentials.json`, `token.json`), 캐시(`*.json`, `.pytest_cache`, `.hypothesis`, `.coverage`), `snapshots/`, `config/content_category_map.yaml`, `*.pdf`, `.opensource/`, `.idea/` 차단 | `git status` / `git add` | 민감정보·부산물 커밋 원천 방지 |
| [`.env.example`](file:///Users/coralstay/githubs/freeride/doctree/.env.example) | 런타임 환경 변수 템플릿 | `GOOGLE_SERVICE_ACCOUNT_FILE`, `GOOGLE_DRIVE_FOLDER_ID`, `VIRUSTOTAL_API_KEY`, 7개 `DOCTREE_*`/`FREERIDE_WORKSPACE_DIR` 경로 재정의 변수 목록 제공 | 신규 환경 구축 시 `.env`로 복사 | 표준 환경 변수 키 구성 |
| [`.env`](file:///Users/coralstay/githubs/freeride/doctree/.env) | 로컬 환경 변수 실파일 (gitignored) | `workspace_settings.py`가 `python-dotenv`로 로드하는 로컬 설정값 보관 (키: `GOOGLE_DRIVE_FOLDER_ID` 및 레거시 `OPENAI_*`/`SIMILARITY_THRESHOLD`) | `load_dotenv()` 호출 | 프로세스 `os.environ` 주입 |
| [`credentials.json`](file:///Users/coralstay/githubs/freeride/doctree/credentials.json) | Google OAuth 2.0 클라이언트 키 (gitignored) | `GoogleDriveManager`가 서비스 계정 또는 설치형 OAuth 앱(`InstalledAppFlow`) 인증 초기화에 사용 | `doctree auth` / `status` / `update` / `pull` | OAuth 브라우저 로그인 플로우 또는 서비스 계정 자격증명 |
| [`token.json`](file:///Users/coralstay/githubs/freeride/doctree/token.json) | OAuth 2.0 사용자 토큰 (gitignored) | 승인된 `drive.readonly` 액세스·리프레시 토큰 저장; 만료 시 자동 refresh 후 원자적 갱신(테스트 모드 7일 주기 만료) | `GoogleDriveManager._try_load_or_refresh_token()` | Google Drive API v3 인증 세션 |
| [`.mailmap`](file:///Users/coralstay/githubs/freeride/doctree/.mailmap) | Git 신원 매핑 안내 | `freeride/.mailmap`과 동일하게 2026-11-06 이후 비움 안내 주석 2줄 보관 | Git 명령 참조 | 없음 |
| [`.source-header.json`](file:///Users/coralstay/githubs/freeride/doctree/.source-header.json) | 소스 헤더 검사 범위 설정 | `src/**`, `tests/**`, `install.sh`, `uninstall.sh`를 포함하고 `tests/**/*.yaml`, `tests/**/*.feature`, `docs/**`, `snapshots/**` 등을 제외 | `source-header` CLI | 검사 대상 파일 목록 |
| [`.coverage`](file:///Users/coralstay/githubs/freeride/doctree/.coverage) | 테스트 커버리지 DB (gitignored) | 최근 `pytest --cov` 실행 시 수집된 라인·분기 커버리지 SQLite 데이터베이스 (`421 KB`) | `pytest-cov` 실행 | 커버리지 리포트 입력 데이터 |

#### 3.2 `config/` · `snapshots/` · `docs/screenshots/` 말단 파일 맵

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`config/category_tree.yaml`](file:///Users/coralstay/githubs/freeride/doctree/config/category_tree.yaml) | 고정 분류 트리 SSOT (`schema_version: 1`) | 16개 대분야(`cs`, `languages`, `software`, `web`, `databases`, `infrastructure`, `ai`, `mathematics`, `interviews`, `it-certifications`, `real-estate`, `architecture`, `business`, `learning`, `languages-human`, `papers`)와 55개 세부분야의 고정 ID·이름·출력 순서를 정의 | `category_classifier.load_catalog()` | `tuple[Category, ...]` 및 유효 `leaf_ids` 집합 |
| [`config/content_category_map.example.yaml`](file:///Users/coralstay/githubs/freeride/doctree/config/content_category_map.example.yaml) | 파일 ID 배정표 공개 예시 | 가짜 `file_id` 3건으로 `schema_version: 1`, `contents[].{file_id, title, category_id}` 스키마 규격을 예시 제공 | 신규 사용자 복사(`cp`) | 로컬 `content_category_map.yaml` 초안 |
| [`config/content_category_map.yaml`](file:///Users/coralstay/githubs/freeride/doctree/config/content_category_map.yaml) | 실제 Drive 파일 ID별 분류 배정표 (gitignored) | 실제 구글 드라이브 PDF **234권**의 영속 `file_id`를 55개 세부분야 중 하나에 명시적 매핑 | `category_classifier.load_catalog()` | `tuple[ContentAssignment, ...]` (결정론적 분류 매핑) |
| [`config/project_layout_profiles.yaml`](file:///Users/coralstay/githubs/freeride/doctree/config/project_layout_profiles.yaml) | 레이아웃 프로필 규격서 (`schema_version: 1`) | `handcrafted`(6개 디렉터리·10개 필수 파일·5개 gitignore), `toolchain`(4개 디렉터리·4개 필수 파일·1개 gitignore) 규격 저장 | `doctree layout` / `doctree scaffold` | 프로필별 스키마 딕셔너리 또는 원자적 갱신된 YAML |
| [`snapshots/2026-10-21.json`](file:///Users/coralstay/githubs/freeride/doctree/snapshots/2026-10-21.json) | 1일차 드라이브 스냅샷 (gitignored) | `2026-10-21T23:05:56+09:00` 기준 Drive PDF **232권** 메타데이터(`id`, `name`, `folder_path`, `size_bytes`, `sha256`, `modified_time`, `web_view_link`) 저장 | `doctree update` 원자적 저장 | `classify`/`sync`/`audit`/`diff_snapshots` 과거 기준선 |
| [`snapshots/2026-10-22.json`](file:///Users/coralstay/githubs/freeride/doctree/snapshots/2026-10-22.json) | 2일차 드라이브 스냅샷 (gitignored) | `2026-10-22T14:46:58+09:00` 기준 Drive PDF **234권**(+2권) 메타데이터 저장 | `doctree update` | 변경 추적 기준선 |
| [`snapshots/2026-10-27.json`](file:///Users/coralstay/githubs/freeride/doctree/snapshots/2026-10-27.json) | 3일차 드라이브 스냅샷 (gitignored) | `2026-10-27T20:34:00+09:00` 기준 Drive PDF **234권** 메타데이터 저장 | `doctree update` | 변경 추적 기준선 |
| [`snapshots/2026-10-28.json`](file:///Users/coralstay/githubs/freeride/doctree/snapshots/2026-10-28.json) | 최신 드라이브 스냅샷 (gitignored) | `2026-10-28T01:48:07+09:00` 기준 Drive PDF **234권** 메타데이터 저장 (`load_latest_snapshot` 기본 선택 대상) | `doctree update` | `classify`/`sync`/`pull`/`audit` 기본 입력 스냅샷 |
| [`snapshots/.local_contents_cache.json`](file:///Users/coralstay/githubs/freeride/doctree/snapshots/.local_contents_cache.json) | 로컬 PDF 고속 해시 캐시 (gitignored) | 워크스페이스 하위 `*/contents/*.pdf` **79권**의 `{relative_path: {size_bytes, mtime_ns, sha256}}` 캐시 보관 (변경 없는 파일 재해시 생략) | `workspace_sync_engine.scan_workspace_contents()` | 고속 3-Way `sync`/`organize`/`pull` 해시 캐시 적중 |
| [`docs/screenshots/doctree_audit.svg`](file:///Users/coralstay/githubs/freeride/doctree/docs/screenshots/doctree_audit.svg) | `doctree audit --strict` SVG 캡처 | Rich Console 벡터 출력 스냅샷 (`README.md` 임베드용) | `Console(record=True).save_svg()` | 터미널 출력 시각 증빙 |
| [`docs/screenshots/doctree_classify.svg`](file:///Users/coralstay/githubs/freeride/doctree/docs/screenshots/doctree_classify.svg) | `doctree classify` SVG 캡처 | 오프라인 분류 트리·미분류 출력 벡터 스크린샷 | `Console(record=True).save_svg()` | 문서 시각 증빙 |
| [`docs/screenshots/doctree_error_guard.svg`](file:///Users/coralstay/githubs/freeride/doctree/docs/screenshots/doctree_error_guard.svg) | 경계 오류·스냅샷 보존 가드 SVG 캡처 | `doctree update --strict` 실패 및 기존 스냅샷 보존 안내 출력 캡처 | `Console(record=True).save_svg()` | 문서 시각 증빙 |
| [`docs/screenshots/doctree_layout.svg`](file:///Users/coralstay/githubs/freeride/doctree/docs/screenshots/doctree_layout.svg) | `doctree layout get` SVG 캡처 | 레이아웃 프로필 조회 출력 캡처 | `Console(record=True).save_svg()` | 문서 시각 증빙 |
| [`docs/screenshots/doctree_parse.svg`](file:///Users/coralstay/githubs/freeride/doctree/docs/screenshots/doctree_parse.svg) | `doctree parse --verify` SVG 캡처 | Step 3 페이지별 파싱 및 5대 검증 출력 캡처 | `Console(record=True).save_svg()` | 문서 시각 증빙 |
| [`docs/screenshots/doctree_practice.svg`](file:///Users/coralstay/githubs/freeride/doctree/docs/screenshots/doctree_practice.svg) | `doctree practice` SVG 캡처 | Step 4 실습(Kata) 생성 출력 캡처 | `Console(record=True).save_svg()` | 문서 시각 증빙 |
| [`docs/screenshots/doctree_scaffold.svg`](file:///Users/coralstay/githubs/freeride/doctree/docs/screenshots/doctree_scaffold.svg) | `doctree scaffold` SVG 캡처 | Step 2 프로젝트 스캐폴딩 출력 캡처 | `Console(record=True).save_svg()` | 문서 시각 증빙 |
| [`docs/screenshots/doctree_sync.svg`](file:///Users/coralstay/githubs/freeride/doctree/docs/screenshots/doctree_sync.svg) | `doctree sync` SVG 캡처 | Step 1 3-Way 동기화 비교 출력 캡처 | `Console(record=True).save_svg()` | 문서 시각 증빙 |
| [`docs/screenshots/doctree_update.svg`](file:///Users/coralstay/githubs/freeride/doctree/docs/screenshots/doctree_update.svg) | `doctree update --strict` SVG 캡처 | Step 0 스냅샷 갱신·VT 확인·변경 요약 출력 캡처 | `Console(record=True).save_svg()` | 문서 시각 증빙 |

#### 3.3 `backlog/` · `.idea/` · `src/doctree.egg-info/` 말단 파일 맵

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`backlog/config.yml`](file:///Users/coralstay/githubs/freeride/doctree/backlog/config.yml) | `Backlog.md` 프로젝트 설정 | `project_name: doctree`, `task_prefix: kbi`, 상태(`To Do`/`In Progress`/`Done`), 로컬 포트 `6420` 정의 | `backlog` CLI | 칸반 보드·태스크 번호 규칙 |
| [`backlog/decisions/decision-1 - PDF→Markdown-파이프라인-폐기-드라이브-도서-목록-대장으로-전환.md`](file:///Users/coralstay/githubs/freeride/doctree/backlog/decisions/decision-1%20-%20PDF%E2%86%92Markdown-%ED%8C%8C%EC%9D%B4%ED%94%84%EB%9D%BC%EC%9D%B8-%ED%8F%90%EA%B8%B0-%EB%93%9C%EB%9D%BC%EC%9D%B4%EB%B8%8C-%EB%8F%84%EC%84%9C-%EB%AA%A9%EB%A1%9D-%EB%8C%80%EC%9E%A5%EC%9C%BC%EB%A1%9C-%EC%A0%84%ED%99%98.md) | ADR-1 (2026-10-21, `accepted`) | 초기 Marker/MinerU 기반 PDF→MD 5단계 파이프라인을 폐기하고 Drive 도서 목록 대장 관리로 전환 결정 기록 | 설계 회고 및 모듈 주석 참조 | 아키텍처 전환 근거 |
| [`backlog/decisions/decision-2 - Drive-인증은-OAuth-테스트-모드-수동-실행.md`](file:///Users/coralstay/githubs/freeride/doctree/backlog/decisions/decision-2%20-%20Drive-%EC%9D%B8%EC%A6%9D%EC%9D%80-OAuth-%ED%85%8C%EC%8A%A4%ED%8A%B8-%EB%AA%A8%EB%93%9C-%EC%88%98%EB%8F%99-%EC%8B%A4%ED%96%89.md) | ADR-2 (2026-10-21, `accepted`) | GCP 프로젝트 `BookNotes` OAuth 데스크톱 테스트 모드(7일 만료) + 수동 실행 채택 결정 기록 | 인증 모듈 설계 참조 | OAuth 인증 정책 근거 |
| [`backlog/decisions/decision-3 - 고정-분류-트리와-파일-ID별-배정.md`](file:///Users/coralstay/githubs/freeride/doctree/backlog/decisions/decision-3%20-%20%EA%B3%A0%EC%A0%95-%EB%B6%84%EB%A5%98-%ED%8A%B8%EB%A6%AC%EC%99%80-%ED%8C%8C%EC%9D%BC-ID%EB%B3%84-%EB%B0%B0%EC%A0%95.md) | ADR-3 (2026-10-22, `accepted`) | Drive 폴더 구조와 무관한 고정 분류 트리 + 영속 `file_id` 배정 + 미분류 격리 + `--strict` 정책 확정 | 분류기 설계 참조 | 분류 불변식 근거 |
| [`backlog/tasks/kbi-1` ~ `kbi-6`](file:///Users/coralstay/githubs/freeride/doctree/backlog/tasks) | 완료(`Done`) 태스크 카드 6건 | `kbi-1`(파이프라인 정리·개명), `kbi-2`(Drive 목록 전용 정리), `kbi-3`(categories.yaml 분류), `kbi-4`(스냅샷·변경이력), `kbi-5`(중복·파일명 점검), `kbi-6`(`update` 명령) 요구사항·완료 기록 (빈 보조 폴더: `.locks/`, `archive/{drafts,milestones,tasks}/`, `completed/`, `docs/`, `drafts/`, `milestones/`) | `backlog` CLI / 설계 이력 추적 | 기능 구현 추적성(KBI-1~KBI-6) |
| [`.idea/`](file:///Users/coralstay/githubs/freeride/doctree/.idea) (8개 파일) | PyCharm/IntelliJ 프로젝트 설정 (gitignored) | `.gitignore`(IDE 무시 규칙), `doctree.iml`(소스 루트 `src/`, 제외 `.venv/`, Python SDK 지정), `misc.xml`(프로젝트 SDK), `modules.xml`(모듈 등록), `vcs.xml`(Git 매핑), `workspace.xml`(로컬 UI/창 상태), `inspectionProfiles/{Project_Default.xml,profiles_settings.xml}`(검사 프로필 비활성 및 stub 경고 억제) | JetBrains IDE 오픈 | IDE 프로젝트 인덱싱·검사·VCS 설정 |
| [`src/doctree.egg-info/`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree.egg-info) (6개 파일) | setuptools 패키지 메타데이터 (gitignored) | `PKG-INFO`(메타·README), `entry_points.txt`(`doctree = doctree.doctree_cli.command_dispatcher:main`), `requires.txt`(의존성), `SOURCES.txt`(포함 파일), `top_level.txt`(`doctree`), `dependency_links.txt`(빈 줄) 보관 | `pip install -e .` 실행 | `importlib.metadata` 및 console script 엔트리포인트 해석 |

---

### 4. `src/doctree/` 전체 6개 도메인 패키지 · 32개 모듈 상세 맵

`src/doctree/`는 PyPA `src/` 레이아웃 아래 **6개 도메인 패키지**(루트 `__init__.py` 1개 + 6개 패키지 `__init__.py` 6개 + 기능 Python 모듈 24개 + macOS Swift 네이티브 소스 1개 = **총 32개 말단 파일**)로 구성된다. 모든 도메인 `__init__.py`는 PEP 562 `__getattr__` + `MappingProxyType` 지연 임포트를 사용한다.

```text
외부 세계(Shell/Terminal · Drive/VT/Gemini API · Local Disk/PDF · OS Clock)
   │
   ▼
doctree_cli/  ──► command_dispatcher.py (17개 서브커맨드) · terminal_tree_renderer.py (Rich UI)
   │
   ├──► drive_sync/       (Drive API v3 수집 · 스냅샷 5종 Diff · 3-Way sync/pull · contents organize)
   ├──► content_taxonomy/ (16×55 고정 분류 · 5종 린터 · Kata 생성/검증 · @snippet 레지스트리)
   ├──► pdf_threat_audit/ (PDF 헤더/EOF/6대 위험태그 바이트 스캔 · VT v3 평판 · 레거시 페이지 파서)
   ├──► pipeline/         (Apple Vision OCR[Swift] · 2단 VLM 정제 · R1~R9 규칙 · 책 구조화 · .txt IR)
   │
   ▼ (모든 도메인이 단방향으로 의존하는 최하위 기반 계층)
runtime_env/  ──► workspace_settings · boundary_errors · layout_profile_store · project_scaffolder · track_manifest
```

#### 4.1 패키지 루트 & 도메인 1: `runtime_env/` (7개 파일)

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`src/doctree/__init__.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/__init__.py) | 최상위 패키지 엔트리 | 패키지 버전 상수 `__version__ = "0.1.0"`만 노출 | `import doctree` | `__version__` (`str`) |
| [`src/doctree/runtime_env/__init__.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/runtime_env/__init__.py) | `runtime_env` PEP 562 지연 로딩 파사드 | `_EXPORTS`(35개 심볼) 조회 시 `resolve_lazy_attribute()`로 하위 모듈을 최초 1회 지연 로드 후 캐싱 | `from doctree.runtime_env import <심볼>` | 5개 하위 모듈의 공개 클래스·함수·상수 |
| [`src/doctree/runtime_env/workspace_settings.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/runtime_env/workspace_settings.py) | 환경 설정 및 파일/프로세스 공용 기반 유틸리티 | `.env` 로드, 불변 `WorkspaceSettings.from_env()` 생성, `normalize_nfc()`, `sanitize_dot_label()`, `resolve_lazy_attribute()`, `format_record_path()`, 임시파일 `.tmp`+`chmod`+`replace` 원자 쓰기(`atomic_write_bytes`/`text`), 1MiB 청크 `compute_sha256()`, 심링크 중복 제거 `discover_local_pdfs()`, Graphviz `render_dot_to_svg()`(실패 시 폴백 SVG), `build_default_toc_entry()` 제공 | `os.environ`/`.env`, 파일 경로, 바이트/UTF-8 문자열, DOT 소스 | `WorkspaceSettings`, NFC 문자열, SHA-256 hex, 원자 저장된 `Path`, SVG 파일 |
| [`src/doctree/runtime_env/boundary_errors.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/runtime_env/boundary_errors.py) | 4대 외부 경계 통합 예외 계층 및 HTTP GET 핸들러 | `ExternalBoundary`(4종)·`BoundaryKind`(6종) 매핑, `DoctreeBoundaryError` 및 5개 하위 예외(`DriveAuthError`, `DriveListError`, `ClassificationError`, `SnapshotStorageError`, `SecurityAuditError`)의 일관된 한국어 `format_error()` 생성, 저수준 예외 승격 `coerce_boundary_error()`, `http/https` 검증 및 10MiB 상한 적용 `execute_json_http_get()` 제공 | 예외 인스턴스, REST URL·HTTP 헤더·타임아웃 | 규격화된 한국어 에러 메시지, `(dict\|None, status_code\|None, detail)` 튜플 |
| [`src/doctree/runtime_env/layout_profile_store.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/runtime_env/layout_profile_store.py) | 레이아웃 프로필 저장소 및 공용 엄격 YAML 검증기 | 중복 키 차단 `_UniqueKeySafeLoader`(`read_strict_yaml`), 공통 스키마 검증기 6종(`validate_mapping_keys`, `validate_schema_version_one`, `validate_nonempty_str`, `validate_identifier`, `validate_list`, `validate_unique_item`), 경로 탈출 차단 `_validate_safe_relative_path()`, `handcrafted` 6대 필수 디렉터리 보호(`MANDATORY_PROFILE_DIRECTORIES`), 프로필 조회(`get_layout_value`)·포맷(`yaml`/`json`/`lines`)·원자적 수정(`set`/`add`/`remove`) 수행 | `config/project_layout_profiles.yaml`, 프로필·필드·값 인자 | 검증 완료 프로필 `dict`, 직렬화 텍스트, 원자 갱신된 YAML `Path` |
| [`src/doctree/runtime_env/project_scaffolder.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/runtime_env/project_scaffolder.py) | Step 2 로컬 프로젝트 표준 구조 강제 스캐폴더 | 레이아웃 프로필과 대상 루트의 `.doctree-track.yaml` 오버라이드를 병합해 디렉터리 생성, 내장 템플릿(`_FILE_TEMPLATES`: `README.md`, `PROJECT_STRUCTURE.md`, `PRACTICE_GUIDE.md`, `scripts/{run,test,reset,locate,snippets,help}.sh`, `install.sh`, `uninstall.sh`) 렌더링 및 실행 권한(`0o755`) 부여, `.gitignore` 누락 항목 보강, 미생성 검증(`verify_project_scaffold`) 수행 | 프로필명, 대상 경로, `layout_file`, `overwrite` | `ScaffoldResult`(생성/보존 목록), `(ok: bool, missing: tuple[str, ...])`, 생성된 프로젝트 디렉터리·파일 |
| [`src/doctree/runtime_env/track_manifest.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/runtime_env/track_manifest.py) | 형제 저장소 `.doctree-track.yaml` 매니페스트 로더 | 대상 프로젝트 루트에 `.doctree-track.yaml`이 있으면 엄격 YAML 검증(`schema_version: 1`, `track`, `target_lang`, 선택 `content_langs`, `cli_entrypoint`, `docs_in_readme`, `gitignore_entries`, `runner.{compile_check,run,test}`) 후 불변 `TrackManifest` 반환 | 프로젝트 디렉터리 경로 | `TrackManifest \| None` (미존재 시 `None`, 스키마 오류 시 `ClassificationError`) |

#### 4.2 도메인 2: `drive_sync/` (5개 파일)

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`src/doctree/drive_sync/__init__.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/drive_sync/__init__.py) | `drive_sync` PEP 562 지연 로딩 파사드 | `_EXPORTS`(29개 심볼)를 4개 하위 모듈에서 지연 로드해 노출 | `from doctree.drive_sync import <심볼>` | 드라이브 수집·스냅샷·동기화·정리 공개 API |
| [`src/doctree/drive_sync/drive_pdf_fetcher.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/drive_sync/drive_pdf_fetcher.py) | Google Drive API v3 읽기 전용 메타데이터 수집기 | `token.json` 로드/자동 refresh 또는 `credentials.json`(Service Account / OAuth `InstalledAppFlow`)으로 `drive.readonly` 인증, `about.get` 계정·스토리지(GiB·%) 조회, `files.list`(pageSize 1000, `trashed=false`) 페이지네이션 수집, 부모 체인 역추적으로 `folder_path` 계산(순환 방지 `visited`), PDF 판정(`is_pdf_item`) 및 NFC 정규화 | `credentials.json`, `token.json`, `GOOGLE_DRIVE_FOLDER_ID`, Google Drive API v3 응답 | 계정/쿼터 `dict \| None`, 정렬된 `list[DrivePdfRecord]` (실패 시 `DriveListError`) |
| [`src/doctree/drive_sync/snapshot_diff_tracker.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/drive_sync/snapshot_diff_tracker.py) | KST 일별 스냅샷 저장소 및 5종 변경 비교기 | 시간대 포함 시각을 KST(`UTC+9`) 날짜로 변환(`snapshot_date`), `id`·키 사전순 결정론적 JSON 원자 저장(`save_snapshot`), `count`/`records` 정합성 검증 로드(`load_snapshot_records`, `load_latest_snapshot`), `file_id` 기준 5종 변경(`added`, `removed`, `renamed`, `moved`, `content_changed`[SHA-256 우선·size 폴백]) 계산(`diff_snapshots`), 직전 스냅샷 읽기→비교→오늘 저장 오케스트레이션(`record_run`) 및 1줄 요약(`change_summary`) | `DrivePdfRecord` 시퀀스, `snapshots_dir`, `datetime` | `snapshots/YYYY-MM-DD.json`, `Changes`, `RunResult`, 한국어 변경 요약 문자열 |
| [`src/doctree/drive_sync/workspace_sync_engine.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/drive_sync/workspace_sync_engine.py) | Step 1 로컬 고속 스캔 · 3-Way 대조 · PDF 다운로드(`pull`) 엔진 | 워크스페이스 하위 `*/contents/` 자동 탐지(`discover_workspace_content_dirs`), `(size_bytes, mtime_ns)` 캐시(`.local_contents_cache.json`) 기반 고속 SHA-256 스캔(`scan_workspace_contents`), 드라이브 vs 로컬 SHA-256 3-Way 분류(`compare_drive_and_local`: `matched`/`drive_only`/`local_only`) 및 보고서 포맷(`format_sync_report`), 4단계 우선순위(`id`>`sha256`>정확이름>부분이름) 도서 해석(`resolve_drive_record_for_pull`), 파일명·경로 살균 후 `get_media` 다운로드 + SHA-256 무결성 검증 + 원자 저장(`pull_drive_pdf_to_project`) | 스냅샷 레코드, `workspace_dir`, `cache_path`, `query`/`project`/`subdir`/`output_name`, `GoogleDriveManager` | `SyncComparisonResult`, 터미널 보고서, 갱신된 `.local_contents_cache.json`, 로컬 `contents/<도서>/<도서>.pdf` |
| [`src/doctree/drive_sync/contents_organizer.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/drive_sync/contents_organizer.py) | `contents/*.pdf` 폴더 자동 정리기 (`doctree organize`) | 경로 탈출(`..`/워크스페이스 외부) 차단 프로젝트 해석(`resolve_project_dir`), `contents/` 바로 아래 놓인 PDF를 `contents/<파일명>/<파일명>.pdf`로 옮길 계획 수립 및 충돌 감지(`plan_contents_relocation`), `--apply` 시 동일 파일시스템 원자적 `Path.replace` 이동 및 로컬 해시 캐시 갱신(`apply_contents_relocation`), 미리보기/결과 보고서 생성(`format_relocation_plan`) | 프로젝트명/경로, `workspace_dir`, `cache_path` | `RelocationPlan`(`moves`/`conflicts`), 원자 이동된 PDF, 갱신된 해시 캐시, 보고서 텍스트 |

#### 4.3 도메인 3: `content_taxonomy/` (5개 파일)

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`src/doctree/content_taxonomy/__init__.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/content_taxonomy/__init__.py) | `content_taxonomy` PEP 562 지연 로딩 파사드 | `_EXPORTS`(30개 심볼)를 4개 하위 모듈에서 지연 로드해 노출 | `from doctree.content_taxonomy import <심볼>` | 분류기·린터·실습 빌더·스니펫 레지스트리 API |
| [`src/doctree/content_taxonomy/category_classifier.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/content_taxonomy/category_classifier.py) | 고정 분류 트리 검증기 및 영속 `file_id` 분류기 | `category_tree.yaml`의 전역 유일 노드 ID·형제 이름 중복 금지·말단 `leaf_ids` 수집과 `content_category_map.yaml`의 유일 `file_id`·유효 말단 `category_id` 검증(`load_catalog`), 스냅샷 레코드를 오직 `file_id`(NFC 정규화)로만 배정하고 미등록 항목을 `category_id=None`으로 격리하며 `strict=True` 시 미분류 존재 시 `ClassificationError` 발생(`classify_records`) | `category_tree.yaml`, `content_category_map.yaml`, 스냅샷 레코드 목록, `strict` | `ClassificationCatalog`, `ClassificationResult`(`contents`, `unclassified`) |
| [`src/doctree/content_taxonomy/duplicate_and_naming_linter.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/content_taxonomy/duplicate_and_naming_linter.py) | 순수 함수 기반 중복·파일명 5종 린터 | 입력을 변경하지 않고 제목 정규화 키(`title_key`: NFC→`.pdf` 제거→`Copy of ` 제거→하이픈/공백 제거→소문자)를 계산해 5종 `WarningKind`(`EXACT_DUPLICATE`, `SAME_TITLE_DIFFERENT_CONTENT`, `MISSING_PDF_EXTENSION`, `COPY_OF_PREFIX`, `SURROUNDING_WHITESPACE`) 경고를 고정 종류순·경로순으로 검출(`run_checks`) | 스냅샷 레코드 `Iterable[dict]` | 정렬된 `list[CheckWarning]` |
| [`src/doctree/content_taxonomy/practice_kata_builder.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/content_taxonomy/practice_kata_builder.py) | Step 4 실습(Kata) 프레임워크 생성·보강·검증 빌더 | 언어 추론(`explicit_lang` > `.doctree-track.yaml` > 경로 키워드 > 기본 `py`), `content_data/<도서>/index.json` + 페이지 `.txt`/`.md` 기반 생성(`build_practice_katas`) 및 통합 `.txt` IR 항목 목록 기반 생성(`build_practice_katas_from_items`) 모두 지원; 각 절 폴더에 읽기 전용(`444`) `README.md`·`PITFALLS.md`·`assets/*.svg`·`.skeleton/{main,test}.*` 및 쓰기 가능(`644`) `main.*`·`test.*` 원자 생성; 기존 폴더 누락 파일 일괄 보강(`backfill_practice_pitfalls`) 및 4대 표준 파일 검증(`verify_practice_katas`) 수행 | `content_data/<도서>` 또는 IR `items`, `practice_root`, `lang`, `overwrite`, `dot_bin` | `PracticeBuildResult`, 생성/보강된 `practice/<도서>/<장>/<절>/` 패키지, `(ok, missing)` |
| [`src/doctree/content_taxonomy/snippet_registry.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/content_taxonomy/snippet_registry.py) | 코드 스니펫 추출 · SHA-256 인간 검증 레지스트리 · 블로그 내보내기 엔진 | `practice/` 하위 8개 확장자(`.py/.cpp/.cc/.c/.h/.hpp/.java/.sql`)에서 `[[snippet(...)]]` / `@snippet` 마커 블록을 파싱해 대표 심볼·SHA-256 추출(`scan_project_snippets`), `tips/snippets_registry.json`의 검증 해시와 대조해 `VERIFIED`/`PENDING_REVIEW`/`OUTDATED` 판정(`sync_snippet_registry`), 인간 검토 승인(`verify_snippet`), 터미널 보고서(`format_snippets_report`), 마크다운 대시보드 `tips/snippets.md`(`export_snippets_markdown`), YAML 프론트매터 포함 블로그 원고 `tips/posts/YYYY-MM-DD-<slug>.md`(`export_snippets_blog_posts`) 생성 | 프로젝트/`practice/` 경로, `tips/snippets_registry.json`, `target_symbol`/`reviewer`/`query` | `tuple[SnippetRecord, ...]`, `tips/snippets_registry.json`, `tips/snippets.md`, `tips/posts/*.md` |

#### 4.4 도메인 4: `pdf_threat_audit/` (4개 파일)

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`src/doctree/pdf_threat_audit/__init__.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/pdf_threat_audit/__init__.py) | `pdf_threat_audit` PEP 562 지연 로딩 파사드 | `_EXPORTS`(24개 심볼)를 3개 하위 모듈에서 지연 로드해 노출 | `from doctree.pdf_threat_audit import <심볼>` | 바이트 검사기·페이지 파서·위협 인텔리전스 API |
| [`src/doctree/pdf_threat_audit/pdf_byte_inspector.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/pdf_threat_audit/pdf_byte_inspector.py) | 로컬 PDF 원시 바이트 무결성·위험 태그 정적 스캐너 | 최소 크기 8B 검사, 앞 1KiB 내 `%PDF-` 헤더 검사, 뒤 64KiB 내 `%%EOF` 종료 마커 검사, 1MiB 청크 + 64B 경계 겹침(overlap) 슬라이딩 윈도우로 6대 위험 실행 태그(`/JavaScript`, `/JS`, `/Launch`, `/EmbeddedFiles`, `/RichMedia`, `/XFA`) 정규식 탐지(`inspect_pdf_bytes`); 결과를 불변 `LocalPdfAudit`(파생 프로퍼티 `is_safe`)로 모델링 | 로컬 PDF 파일 경로 | `(valid_header: bool, valid_eof: bool, dangerous_tags: tuple[str, ...])`, `LocalPdfAudit` |
| [`src/doctree/pdf_threat_audit/threat_intel_client.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/pdf_threat_audit/threat_intel_client.py) | 위협 인텔리전스 해시 평판 조회 클라이언트 및 캐시 | PEP 544 `@runtime_checkable` `ThreatIntelProvider` 프로토콜 및 `VirusTotalClient`(VirusTotal API v3 `/files/{sha256}`, 파일 업로드 없이 해시만 조회) 구현, `.vt_cache.json` 읽기/원자적 쓰기(`load_vt_cache`/`save_vt_cache`, `ERROR` 상태는 미캐싱으로 재시도 보장), 드라이브 스냅샷 해시 일괄 감사(`audit_drive_records`) 및 로컬 PDF 해시+바이트+VT 복합 감사(`audit_local_pdfs`) 수행 | SHA-256 목록 / 드라이브 레코드 / 로컬 루트 경로, `VIRUSTOTAL_API_KEY`, `.vt_cache.json` | `VtVerdict`, 갱신된 `.vt_cache.json`, `(checked_count, flagged_list)`, `list[LocalPdfAudit]` |
| [`src/doctree/pdf_threat_audit/pdf_page_ingestor.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/pdf_threat_audit/pdf_page_ingestor.py) | Step 3 레거시 페이지별 PDF 파서 및 5대 동일성 기계 검증기 | 외부 PDF 라이브러리 없이 `/Type /Page` 청크 분할·FlateDecode `zlib` 최대 16MiB 압축폭탄 방어 해제·PDF 리터럴 디코딩 및 `.ocr`/`.ocr-cache` 폴백(`.vlm.txt`>`.ocr.txt`>`.txt`)으로 페이지별 원문 추출(`extract_raw_pdf_pages`), `*-Npage.txt`·최소 유효 PNG(`MINIMAL_PNG_BYTES`)·DOT SVG 렌더링(`parse_pdf_to_content_data`), 5대 동일성(전수 페이지, 토큰 재현율 ≥ 0.99 & 숫자/식별자 100%, 도식 개수 일치, Python AST/C++/SQL/DOT 구문, 원본 PNG+SVG 병렬 배치) 기계 검증 후 `index.json`에 `PASS`/`WARN` 성적표 기록(`verify_single_page`, `verify_content_data`) | 원본 PDF 경로, `output_dir`, `verify`, `dot_bin` | `content_data/<도서>/{index.json, *-Npage.txt, assets/*-figM.png, assets/*-diagM.svg}`, `ContentParseResult` |

#### 4.5 도메인 5: `pipeline/` (8개 파일 — 신규 Stage 1~3 공통 엔진, 워킹 트리 `??`)

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`src/doctree/pipeline/__init__.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/pipeline/__init__.py) | `pipeline` PEP 562 지연 로딩 파사드 | `_EXPORTS`(106개 심볼)를 6개 Python 하위 모듈에서 지연 로드해 노출 | `from doctree.pipeline import <심볼>` | OCR·VLM·검증규칙·책 구조화·IR 코덱 API |
| [`src/doctree/pipeline/ocr_pdf.swift`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/pipeline/ocr_pdf.swift) | macOS Apple Vision + PDFKit 네이티브 고속 OCR 엔진 (Swift) | `PDFKit`으로 목차 아웃라인(`toc.json`, `TOC.md`) 추출 후 `DispatchQueue`+`DispatchSemaphore` 병렬 워커로 페이지별 `auto`/`ocr`/`text` 추출 수행; OCR 시 `CGContext`로 지정 배율(`2.5x`) 렌더링 후 `VNRecognizeTextRequest`(`ko-KR`, `en-US`, `.accurate`, `usesLanguageCorrection=false`)로 바운딩 박스 Y좌표 정렬 및 X오프셋 기반 들여쓰기 복원 | `<pdf_path> <out_dir> [--start N] [--end N] [--mode auto\|ocr\|text] [--scale F] [--workers N] [--force]` | `out_dir/{toc.json, TOC.md, page_NNNN.ocr.txt}` 및 진행률 stdout |
| [`src/doctree/pipeline/vision_ocr.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/pipeline/vision_ocr.py) | Stage 1 Apple Vision OCR 오케스트레이터 (`doctree ocr`) | `ocr_pdf.swift`를 `~/.cache/doctree/ocr_pdf`로 필요 시 `swiftc -O` 자동 컴파일(`build_ocr_binary`), 도서 PDF 해석(`resolve_book_pdf`)·서브프로세스 실행(`run_vision_ocr`), DRM 워터마크(`WATERMARK_RE`)·러닝 헤더/푸터(`is_running_header_or_footer`)·코드 행번호/원문자 콜아웃 제거(`clean_ocr_text`, `strip_code_line_numbers`), 페이지 우선순위 해석(`md`>`vlm.txt`>`ocr.txt`>`txt`, 격리 `.failed.*` 처리), 현황 집계(`get_ocr_status`), 키워드 검색(`search_ocr_text`), 단일 통합 마크다운 내보내기(`export_ocr_markdown`) 수행 | 프로젝트 경로, 도서 검색어, `OcrRunOptions` / `OcrSearchOptions` | `OcrRunResult`, `list[OcrBookStatus]`, `list[OcrSearchHit]`, `<도서>_FULL.md`, 상태 보고서 |
| [`src/doctree/pipeline/vlm_prompts.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/pipeline/vlm_prompts.py) | VLM 프롬프트 템플릿 및 블록 인지형 OCR 불일치 추출기 | Stage 1-B 평문 전사·자기교정·역추적 프롬프트, Stage 2 구조화·시각보조·자기교정 프롬프트, 1차 분류·검수 프롬프트 상수 11종 정의; VLM 마크다운과 OCR 텍스트를 블록 유형(`code`/`formula`/`table`/`figure`/`prose`)별 가중치와 광학 혼동 패턴(`detect_optical_confusion`: `0↔8`, `m↔rn`, `l↔1`, 한글 단일음절)으로 정렬·우선순위화해 상위 불일치 추출(`extract_disagreements`), 바깥 ` ```markdown ` 펜스 제거(`strip_outer_fence`), 8대 요소 JSON 파싱(`parse_elements`) 수행 | VLM 초안 마크다운, OCR 텍스트, 요소 분류 응답 JSON | 프롬프트 문자열, 우선순위 `list[Disagreement]`, 정제 마크다운, 요소 리스트 |
| [`src/doctree/pipeline/verify_rules.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/pipeline/verify_rules.py) | Stage 1-B/2/3 다언어 9대 무인 자동 판정 규칙(R1~R9) 및 IR 검증기 | 마크다운 요소 분해(`split_page_parts`), 9대 규칙 판정(`auto_verify_page`): R1 디지털 원본 앵커, R2 원본 코드 유사도, R3 OCR 고신뢰 앵커 보존, R4 읽기 순서 단조성(`compute_reading_order_metrics`: NID·Kendall τ_b·LIS·Footrule·ARD·Block Coherence), R5 워터마크/4회 이상 반복 환각 루프 검출(`has_repetition_loop`), R6 다언어 코드 구문(`ast.parse`+`symtable` 호모글리프 오타 탐지·C/Java/TS/SQL 구분자 균형·JSON 파싱), R7 표 직사각형·OCR 그라운딩, R8 LaTeX 중괄호·`\left/\right`·행렬 열 수·이항연산자 항수(`diagnose_formula_syntax`), R9 `figure`/mermaid 스키마·수치 `deplot_rnss`; 추가적으로 IR 항목 목록 필수 필드+구문 검증(`validate_ir_items`) 수행 | 후보 페이지 텍스트, OCR 원문, `PageVerifyOptions`, IR `items` 목록 | `AutoPageVerdict`(통과율·규칙별 bool·세부 `UnitTest`), `tuple[IRValidationIssue, ...]` |
| [`src/doctree/pipeline/two_stage_vlm.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/pipeline/two_stage_vlm.py) | 2단 분리 VLM 정제 파이프라인 (`doctree vlm`) | `VlmClient` 프로토콜 및 지연 로드 `GeminiVlmClient`(`google-genai`, `GEMINI_API_KEY`) 제공; 단일 페이지(`run_two_stage_page`)에서 **Stage 1-B** 이미지+OCR힌트→순수 평문 `.vlm.txt`→`sanitize_stage1b_plain_text`→Gate 1(`verify_stage1b_perception`: R1~R5+마크다운 미오염)+1회 자기교정 → **Stage 2** 시각 모호성 트리거 탐지(`detect_visual_consult_triggers`: 도해/불균일 탭표/다줄 수식일 때만 이미지 첨부)→`.md` 생성→Gate 2(`auto_verify_page`+`verify_lexical_preservation` 토큰/숫자 재현율·정밀도)→실패 시 원문 오독 판별(`classify_stage2_failure_for_escalation`) 및 1회 Stage 1-B 역추적 + Stage 2 자기교정; 도서 단위 일괄 실행(`run_two_stage_book`) 시 합격/실패 파일(`.vlm.txt`/`.vlm.failed.txt`, `.md`/`.failed.md`)과 `visual_consult_log.json` 원자 기록; 기합격 `.md`→`.vlm.txt` 역변환(`markdown_to_plain_vlm_text`) 제공 | 도서 `.ocr/` PNG 이미지 + OCR 힌트, `VlmClient`, `TwoStagePageOptions` | `TwoStagePageResult`, `TwoStageBookResult`, `page_NNNN.{vlm.txt,md}` / `.failed.*`, `visual_consult_log.json` |
| [`src/doctree/pipeline/section_ir.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/pipeline/section_ir.py) | 통합 섹션형 `.txt` IR 코덱 및 레거시 `.py` 마이그레이션 엔진 (`doctree migrate`) | `=== TAG ===` 헤더와 백슬래시 이스케이프(`_escape_ir_lines`/`_unescape_ir_lines`), 스칼라/텍스트/목록(`STEP`/`PITFALL`/`FORMULA`/`TABLE`/`FIGURE` 등)/JSON 섹션, `=== NEXT_ITEM ===` 구분자로 무손실 직렬화(`format_items_txt`)·복원(`parse_items_txt`); 도서 디렉터리 스캔(`discover_data_files`: `.txt` 우선, `.py` 폴백), 레거시 `.py` 모듈(`ITEMS`/`ITEM`/`SECTIONS` 및 `ENGINE`/`SCHEMA_FIXTURES`/`PART` 속성) 동적 로드(`load_raw_items`, `load_book_items`) 및 `.txt` 일괄 변환(`migrate_legacy_module`, `migrate_data_directory`) 수행 | `.txt` IR 문자열/파일 또는 레거시 `.py` 데이터 모듈 디렉터리 | `list[dict[str, Any]]`, 섹션형 `.txt` IR 파일, `IRMigrationReport` |
| [`src/doctree/pipeline/book_structurer.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/pipeline/book_structurer.py) | Stage 3 전사 페이지 → 섹션 `.txt` IR 구조 파서 (`doctree parse --book`) | 전사된 `.md`/`.vlm.txt`/`.ocr.txt` 페이지들에서 장/절 제목, 코드 펜스, `$$`·인라인 수식, 마크다운 표, 도해 펜스, 본문 문단을 파싱해 `ParagraphUnit` 리스트 구성(`parse_pages_into_units`, 필요 시 페이지 경계 문장 이어붙이기 지원), 원문 대비 토큰·코드·표·수식·도해 무손실 포함관계 감사(`verify_content_inclusion`), 항목 딕셔너리 변환(`format_unit_as_item`) 후 `content_data/<도서>/<도서>_<PPP>_<LL>.txt` 원자 기록(`build_book_content_data`) | 프로젝트 경로, 도서 검색어, 페이지 범위(`start`/`end`), `target_lang`, `force` | `BookParseResult`(`ContentInclusionReport` 포함), `content_data/<도서>/*.txt` IR 파일들 |

#### 4.6 도메인 6: `doctree_cli/` (3개 파일) 및 17개 CLI 서브커맨드 맵

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`src/doctree/doctree_cli/__init__.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/doctree_cli/__init__.py) | `doctree_cli` PEP 562 지연 로딩 파사드 | `_EXPORTS`(22개 심볼) 지연 로딩 제공 (`command_dispatcher`의 무거운 `rich`/`google` 임포트 지연) *(참고: 최근 추가된 `cmd_organize`/`cmd_ocr`/`cmd_vlm`/`cmd_validate`/`cmd_migrate`는 `_EXPORTS` 미등재)* | `from doctree.doctree_cli import <심볼>` | CLI 커맨드 핸들러 및 렌더러 심볼 |
| [`src/doctree/doctree_cli/command_dispatcher.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/doctree_cli/command_dispatcher.py) | CLI `argparse` 파서 및 17개 서브커맨드 통합 디스패처 | `build_parser()`로 루트 옵션(`-V/--version`)과 17개 서브커맨드(및 `layout` 4개 하위 액션) 등록, `_boundary_guarded` 데코레이터로 모든 `DoctreeBoundaryError`/`OSError`/`UnicodeError`/`JSONDecodeError`를 일관된 한국어 오류(`❌ ...`)와 종료 코드 `1`로 변환, `KeyboardInterrupt`→`130`·`BrokenPipeError`→`0` 안전 종료 | `sys.argv`, `os.environ`, 설정/스냅샷/프로젝트 파일 | Rich 터미널 출력, 스냅샷·캐시·IR·실습·스니펫 산출물, 종료 코드(`0`/`1`/`130`) |
| [`src/doctree/doctree_cli/terminal_tree_renderer.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/doctree_cli/terminal_tree_renderer.py) | Rich 터미널 분류 트리 · 스토리지 대시보드 렌더러 | 공용 `console = Console()`, 로컬 PDF 감사 주의 사유 조합(`format_local_audit_reasons`), 비출력 제어문자 정화(`_single_line`) 후 16대 분야·55세부분야 고정 순서 트리(빈 분야 `(0)` 포함) 및 `[미분류·검토 대기]` 문자열 렌더링(`format_classification_summary`), 20칸 ASCII 게이지 바 포함 계정/스토리지 Rich 테이블 출력(`print_account_dashboard`) | `ClassificationResult`, `LocalPdfAudit`, `account_info: dict \| None` | UTF-8 트리 문자열, Rich 표 stdout |

##### `command_dispatcher.py`가 등록하는 17개 CLI 서브커맨드 요약

| 그룹 | 서브커맨드 | 핸들러 함수 | 핵심 호출 대상 및 입출력 |
| :--- | :--- | :--- | :--- |
| 기본/도움말 | `help [TOPIC...]` | `cmd_help` | `topic_parsers` 매핑 조회 → 전체 또는 특정 커맨드(예: `layout get`) 한글 도움말 출력 |
| 인증/상태 | `auth` / `status` | `cmd_auth` / `cmd_status` | `GoogleDriveManager` OAuth 인증·토큰 갱신 → `print_account_dashboard` 출력 |
| 스냅샷/분류 | `update [--strict]` | `cmd_update` | Drive 조회 → `classify_records` → `run_checks` → `audit_drive_records` → `record_run`(원자 저장; 오류/`--strict` 위반 시 기존 스냅샷 보존) |
| 스냅샷/분류 | `classify [--strict]` | `cmd_classify` | 완전 오프라인 스냅샷 로드 → `classify_records` → `format_classification_summary` 출력 |
| 보안/트랙감사 | `audit [--strict] [--track]` | `cmd_audit` | 드라이브 스냅샷 VT 감사 + 로컬 `*/contents/*.pdf` 바이트/VT 감사 + (`--track` 시 `.doctree-track.yaml` 스캐폴드·IR 무결성 점검) |
| 레이아웃 | `layout get\|set\|add\|remove` | `cmd_layout` | `config/project_layout_profiles.yaml` `yaml`/`json`/`lines` 조회 및 원자적 필드/항목 수정 |
| Step 1 동기화 | `sync` / `pull` / `organize` | `cmd_sync` / `cmd_pull` / `cmd_organize` | 로컬 79권 캐시 스캔·3-Way 대조(`sync`), Drive PDF 다운로드+SHA-256 검증(`pull`), `contents/*.pdf`→`contents/<도서>/` 정리(`organize [--apply]`) |
| Stage 1~3 파이프라인 | `ocr` / `vlm` / `validate` / `migrate` | `cmd_ocr` / `cmd_vlm` / `cmd_validate` / `cmd_migrate` | Apple Vision OCR 실행·현황·검색·내보내기(`ocr`), 2단 VLM 정제(`vlm`), IR 스키마·구문 검증(`validate`), 레거시 `.py`→`.txt` IR 변환(`migrate`) |
| Step 2~4 빌드 | `scaffold` / `parse` / `practice` | `cmd_scaffold` / `cmd_parse` / `cmd_practice` | 프로젝트 구조 생성/검증(`scaffold`), `--book` IR 구조화 또는 레거시 PDF 파싱+5대 검증(`parse`), `practice/` 4대 표준 파일 생성/보강/검증(`practice`) |
| 지식 자산 | `snippet` | `cmd_snippet` | `[[snippet]]`/`@snippet` 스캔·레지스트리 동기화·`--verify` 승인·`--export` 대시보드·`--export-blog` 포스트 생성 |

---

### 5. `doctree/tests/` 테스트 구조 및 34개 말단 파일 맵

`tests/`는 `src/doctree/`의 6개 도메인·24개 기능 모듈과 **정확히 1:1 대칭되는 24개 테스트 모듈**(`test_*.py`, `def test_*` **250개** + Hypothesis `@given`/`RuleBasedStateMachine` 속성·상태기계 퍼징 + `pytest-bdd` Gherkin 시나리오 5건), **6개 `__init__.py`** *(참고: `tests/pipeline/`에는 `__init__.py`가 없음)*, 그리고 **4개 선언형 테스트 명세 파일**(`.yaml` 3개, `.feature` 1개) = **총 34개 말단 파일**로 구성된다. `pyproject.toml`은 라인·분기 커버리지 <strong>100% (`fail_under = 100`)</strong>를 강제한다.

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`tests/__init__.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/__init__.py) | 최상위 테스트 패키지 마커 | `tests` 네임스페이스 초기화 (`source-header` 포함) | `pytest` 수집 | 테스트 패키지 인식 |
| [`tests/runtime_env/__init__.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/runtime_env/__init__.py) | `runtime_env` 테스트 패키지 초기화 | 도메인 테스트 패키지 마커 | `pytest` 수집 | 패키지 인식 |
| [`tests/runtime_env/test_workspace_settings.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/runtime_env/test_workspace_settings.py) | 설정·AST 아키텍처 적합성 테스트 (14 tests, Hyp 1) | `WorkspaceSettings.from_env`, 원자 쓰기, `compute_sha256`, `discover_local_pdfs`, `render_dot_to_svg`, `src/`↔`tests/` 1:1 대칭·단방향 의존성·함수 복잡도/깊이/길이 AST 적합성 검사 | 임시 디렉터리, `src/doctree` AST, `pyproject.toml` | 아키텍처 불변식 통과 여부 |
| [`tests/runtime_env/test_boundary_errors.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/runtime_env/test_boundary_errors.py) | 4대 외부 경계 예외·계약 테스트 (11 tests, Hyp 1) | 예외 계층·`coerce_boundary_error`·`execute_json_http_get` 10MiB/스킴 가드, KST 자정 1초 롤오버, APFS NFD↔NFC, 파이프 폭 30 강제개행 방지, `Ctrl+C`/`BrokenPipe`, 실제 저장소 `config/*.yaml`↔`snapshots/*.json` 계약 검증 | 경계 모의 객체, 로컬 실제 YAML/스냅샷 | 4대 경계 계약 검증 결과 |
| [`tests/runtime_env/test_layout_profile_store.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/runtime_env/test_layout_profile_store.py) | 레이아웃 프로필 저장소·상태기계 테스트 (8 tests, Hyp 3) | `_UniqueKeySafeLoader` 중복 키 차단, 경로 탈출 거부, `MANDATORY_PROFILE_DIRECTORIES` 삭제 방지, `get`/`set`/`add`/`remove` 및 `LayoutProfileStoreStateMachine` 상태기계 퍼징 | 임시 YAML, Hypothesis 연산 시퀀스 | 스키마·원자성·상태 일관성 검증 |
| [`tests/runtime_env/test_project_scaffolder.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/runtime_env/test_project_scaffolder.py) | Step 2 스캐폴더 단위·통합 테스트 (6 tests, Hyp 1) | `handcrafted`/`toolchain` 디렉터리·필수 파일·`.sh` 실행권한·`.gitignore` 동치 보강·`.doctree-track.yaml` 오버라이드·`--check` 검증 | 임시 프로젝트 디렉터리, 레이아웃 프로필 | 멱등 스캐폴딩 및 누락 검출 확인 |
| [`tests/runtime_env/test_track_manifest.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/runtime_env/test_track_manifest.py) | `.doctree-track.yaml` 로더 테스트 (3 tests) | 미존재 시 `None`, 정상 매니페스트·runner 커맨드 파싱, 스키마/타입 위반 시 `ClassificationError` 검증 | 임시 `.doctree-track.yaml` | `TrackManifest` 파싱/오류 검증 |
| [`tests/drive_sync/__init__.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/drive_sync/__init__.py) | `drive_sync` 테스트 패키지 초기화 | 도메인 테스트 패키지 마커 | `pytest` 수집 | 패키지 인식 |
| [`tests/drive_sync/drive_api_cassettes.yaml`](file:///Users/coralstay/githubs/freeride/doctree/tests/drive_sync/drive_api_cassettes.yaml) | [선언형 명세] Google Drive API v3 응답 카세트 | `about.get`(100GB/무제한 계정) 및 `files.list` 2페이지 페이지네이션·NFD 한글명·슬래시 포함 파일명·비PDF·서브트리 외 항목 페이로드 명세 | `test_drive_pdf_fetcher.py` 로드 | 오프라인 결정론적 API 응답 재현 |
| [`tests/drive_sync/test_drive_pdf_fetcher.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/drive_sync/test_drive_pdf_fetcher.py) | Drive 수집기 단위·통합 테스트 (28 tests, Hyp 1) | OAuth/서비스 계정 인증 분기, 토큰 refresh 원자 저장, `about.get` 쿼터 계산, `files.list` 페이지네이션·순환 부모·서브트리 필터·카세트 재생 검증 | `drive_api_cassettes.yaml`, 모의 Google API | `DrivePdfRecord` 및 오류 처리 검증 |
| [`tests/drive_sync/test_snapshot_diff_tracker.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/drive_sync/test_snapshot_diff_tracker.py) | 스냅샷·Diff·상태기계 테스트 (24 tests, Hyp 3) | KST 날짜 변환, 바이트 결정론적 저장, 손상 스냅샷 거부, 5종 Diff 반사성·대칭성·상호배타성 Hypothesis 퍼징 및 `SnapshotTimelineStateMachine` 검증 | 다일차 스냅샷, 쓰기 장애 주입 | 스냅샷 무결성·대수적 불변식 검증 |
| [`tests/drive_sync/test_workspace_sync_engine.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/drive_sync/test_workspace_sync_engine.py) | 3-Way 동기화·`pull`·상태기계 테스트 (8 tests, Hyp 4) | `(size, mtime_ns)` 캐시 적중/재계산, 3-Way 메타모픽 변환, `pull` 4단계 질의 우선순위 충돌·경로 살균·SHA-256 변조 차단 및 `WorkspaceSyncStateMachine` 검증 | 임시 워크스페이스, 모의 `get_media` | 동기화·다운로드·경로 보안 검증 |
| [`tests/drive_sync/test_contents_organizer.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/drive_sync/test_contents_organizer.py) | `contents/*.pdf` 정리기 테스트 (2 tests) | `plan_contents_relocation` 미리보기/충돌 감지, `apply_contents_relocation` 원자 이동·캐시 갱신, `..`/워크스페이스 외부 경로 탈출 차단 검증 | 임시 `contents/*.pdf` | `RelocationPlan` 및 보안 경계 검증 |
| [`tests/content_taxonomy/__init__.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/content_taxonomy/__init__.py) | `content_taxonomy` 테스트 패키지 초기화 | 도메인 테스트 패키지 마커 | `pytest` 수집 | 패키지 인식 |
| [`tests/content_taxonomy/test_category_classifier.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/content_taxonomy/test_category_classifier.py) | 고정 분류기 단위·속성 테스트 (23 tests, Hyp 1) | YAML 중복 키/ID·대분야 직접 배정·빈 목록 거부, 치환(Permutation) 불변성·보존 법칙·미분류 승격 메타모픽 관계·`--strict` 실패 검증 | 임시 YAML, Hypothesis 레코드 치환 | 분류 결정론·보존 법칙 검증 |
| [`tests/content_taxonomy/test_duplicate_and_naming_linter.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/content_taxonomy/test_duplicate_and_naming_linter.py) | 중복·파일명 린터 단위·메타모픽 테스트 (17 tests, Hyp 1) | 5종 `WarningKind` 검출·정렬, NFD↔NFC 정규화, 입력 무변경(순수성), 동일 SHA-256 복제 메타모픽 성질 검증 | 레코드 목록, NFD/NFC 파일명 | 린터 경고 정확성·순수성 검증 |
| [`tests/content_taxonomy/test_practice_kata_builder.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/content_taxonomy/test_practice_kata_builder.py) | Step 4 실습 빌더 단위·통합 테스트 (7 tests, Hyp 1) | `index.json` 및 `.txt` IR 양쪽 경로의 `practice/` 4대 파일·`.skeleton/`·DOT SVG 생성, 언어 추론(`.doctree-track.yaml` 포함), `backfill_practice_pitfalls`, `verify_practice_katas` 검증 | 임시 `content_data/`, IR 항목 | `PracticeBuildResult` 및 4대 파일 무결성 검증 |
| [`tests/content_taxonomy/test_snippet_registry.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/content_taxonomy/test_snippet_registry.py) | 스니펫 추출·검증·블로그 내보내기 테스트 (5 tests, Hyp 1) | `[[snippet]]`/`@snippet` 파싱, `PENDING_REVIEW`→`VERIFIED`→코드 수정 시 `OUTDATED` 상태 전이, `snippets.md` 및 `tips/posts/*.md` 생성 검증 | 다언어 소스 파일, 임시 `practice/` | 해시 검증 상태 전이·내보내기 검증 |
| [`tests/pdf_threat_audit/__init__.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/pdf_threat_audit/__init__.py) | `pdf_threat_audit` 테스트 패키지 초기화 | 도메인 테스트 패키지 마커 | `pytest` 수집 | 패키지 인식 |
| [`tests/pdf_threat_audit/http_cassettes.yaml`](file:///Users/coralstay/githubs/freeride/doctree/tests/pdf_threat_audit/http_cassettes.yaml) | [선언형 명세] VirusTotal v3 HTTP 카세트 | `/vt/files/` 엔드포인트, 필수 `x-apikey` 헤더, `200`(clean/malicious)·`401`·`404`·`429` 응답 본문 명세 | `test_threat_intel_client.py` 로컬 TCP 서버 | 실제 소켓 HTTP 통합 테스트 재현 |
| [`tests/pdf_threat_audit/test_pdf_byte_inspector.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/pdf_threat_audit/test_pdf_byte_inspector.py) | PDF 바이트 검사기 단위·경계값 테스트 (8 tests, Hyp 1) | 7B/8B 경계, 1024B 헤더 창(offset 1019 vs 1020), 64KiB EOF 창, 1MiB 청크 경계에 걸친 6대 위험 태그 분할 탐지, 주석 패딩 메타모픽 불변성 검증 | 합성 PDF 바이트열, Hypothesis 바이너리 | 바이트 스캐너 정확도·뮤테이션 내성 검증 |
| [`tests/pdf_threat_audit/test_pdf_page_ingestor.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/pdf_threat_audit/test_pdf_page_ingestor.py) | 레거시 PDF 페이지 파서·5대 검증 테스트 (8 tests, Hyp 2) | FlateDecode 압축폭탄 상한, 깨진 8진수 이스케이프, `.ocr`/`.ocr-cache` 폴백(`.vlm.txt`>`.ocr.txt`>`.txt`), DOT 이스케이프, 5대 검증 `PASS`→`WARN` 전이 검증 | 합성 PDF, 모의 `dot`, Hypothesis 문자열 | 파싱 안정성·5대 검증 정확도 확인 |
| [`tests/pdf_threat_audit/test_threat_intel_client.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/pdf_threat_audit/test_threat_intel_client.py) | 위협 인텔리전스 HTTP 통합·캐시 테스트 (7 tests, Hyp 1) | `127.0.0.1:0` 로컬 TCP HTTP 서버로 `http_cassettes.yaml` 재생, `ERROR` 미캐싱·손상 캐시 복구·드라이브/로컬 복합 감사 검증 | `http_cassettes.yaml`, 임시 캐시/PDF | 실제 소켓 통신 및 캐시 원자성 검증 |
| [`tests/pipeline/test_vision_ocr.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/pipeline/test_vision_ocr.py) | Stage 1 Apple Vision OCR 테스트 (6 tests) | `build_ocr_binary` 캐시/컴파일, `clean_ocr_text`/워터마크/행번호 제거, 페이지 우선순위·격리, `get_ocr_status`·`search_ocr_text`·`export_ocr_markdown`, CLI `organize`/`ocr` 통합 검증 | 임시 PDF/페이지 파일, 모의 `swiftc`/바이너리 | OCR 오케스트레이션·정제·검색 검증 |
| [`tests/pipeline/test_vlm_prompts.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/pipeline/test_vlm_prompts.py) | VLM 프롬프트·불일치 추출 테스트 (3 tests) | `detect_optical_confusion`, 블록별 가중치 `extract_disagreements`·`format_disagreements`, `strip_outer_fence`, `parse_elements` 검증 | 샘플 마크다운·OCR 텍스트·JSON | 광학 혼동 탐지·불일치 우선순위 검증 |
| [`tests/pipeline/test_verify_rules.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/pipeline/test_verify_rules.py) | 9대 규칙(R1~R9) 및 IR 구문 검증 테스트 (6 tests) | R1~R9 각 규칙 합격/불합격, LaTeX 수식·행렬 진단, Python AST+`symtable` 호모글리프 오타, C++/SQL/JSON 구분자 검증, `deplot_rnss`, `validate_ir_items` 검증 | 합성 페이지 마크다운, IR 항목 | 무인 자동 판정 정확성 검증 |
| [`tests/pipeline/test_two_stage_vlm.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/pipeline/test_two_stage_vlm.py) | 2단 VLM 정제 파이프라인 테스트 (5 tests) | `GeminiVlmClient` 키/패키지 가드, 평문 정제, 시각 참조 트리거 로그, `verify_lexical_preservation`, Stage 1-B 역추적·자기교정, `markdown_to_plain_vlm_text`, `run_two_stage_book` 일괄 저장 검증 | 가짜 `VlmClient`, 임시 `.ocr/` PNG+OCR | 2단 VLM 상태 전이·로그·파일 저장 검증 |
| [`tests/pipeline/test_section_ir.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/pipeline/test_section_ir.py) | 통합 섹션 `.txt` IR 코덱·마이그레이션 테스트 (4 tests) | `=== TAG ===` 라운드트립·헤더 이스케이프·`NEXT_ITEM`, 레거시 `.py`(`ITEMS`/`ITEM`/`SECTIONS`/`ENGINE`/`SCHEMA_FIXTURES`) 로드 및 `migrate_data_directory` 검증 | 샘플 IR 딕셔너리, 레거시 `.py` 모듈 | 무손실 직렬화·마이그레이션 검증 |
| [`tests/pipeline/test_book_structurer.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/pipeline/test_book_structurer.py) | Stage 3 책 구조 파서·포함관계 감사 테스트 (3 tests) | 장/절/문단/코드/수식/표/도해 파싱(`parse_pages_into_units`), 페이지 간 문장 연결, `verify_content_inclusion`, `build_book_content_data` `.txt` 생성 검증 | 임시 `.ocr/` 페이지 파일, `.doctree-track.yaml` | 구조화 파싱·재현율 감사 검증 |
| [`tests/doctree_cli/__init__.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/doctree_cli/__init__.py) | `doctree_cli` 테스트 패키지 초기화 | 도메인 테스트 패키지 마커 | `pytest` 수집 | 패키지 인식 |
| [`tests/doctree_cli/cli_golden_transcripts.yaml`](file:///Users/coralstay/githubs/freeride/doctree/tests/doctree_cli/cli_golden_transcripts.yaml) | [선언형 명세] CLI E2E 골든 트랜스크립트 15종 | 실제 `.venv/bin/doctree` 서브프로세스의 `--version`, `--help`, `help update`, `auth`/`status` 무자격증명, `classify`(정상/미분류/strict), `audit`(정상/JS감염), `update` 보존가드, `sync`, `scaffold`, `parse`, `practice` 기대 종료 코드·표준출력 명세 | `test_command_dispatcher.py` 서브프로세스 E2E | 블랙박스 CLI 입출력 계약 검증 |
| [`tests/doctree_cli/doctree_workflows.feature`](file:///Users/coralstay/githubs/freeride/doctree/tests/doctree_cli/doctree_workflows.feature) | [선언형 명세] `pytest-bdd` 한글 Gherkin 시나리오 5종 | ① 전체 `update --strict` 파이프라인, ② 다일차 Diff+린터+미분류, ③ `/JavaScript` PDF E2E 감사 차단, ④ 무자격증명 스냅샷 보존 E2E 가드, ⑤ Step 1~4(`sync`→`scaffold`→`parse`→`practice`) 통합 시나리오 명세 | `test_command_dispatcher.py` `@scenario` 바인딩 | 실행 가능한 한글 행위 명세 검증 |
| [`tests/doctree_cli/test_command_dispatcher.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/doctree_cli/test_command_dispatcher.py) | 전 CLI 서브커맨드 단위·통합·BDD·E2E 테스트 (41 tests, Hyp 4) | 17개 전 서브커맨드 핸들러, `cli_golden_transcripts.yaml` 블랙박스 E2E, `doctree_workflows.feature` BDD 5건, 오류 가드 및 종료 코드 검증 | 골든 YAML, Gherkin feature, 임시 워크스페이스 | 전 CLI 워크플로 100% 커버리지 검증 |
| [`tests/doctree_cli/test_terminal_tree_renderer.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/doctree_cli/test_terminal_tree_renderer.py) | 터미널 트리·대시보드 렌더러 테스트 (4 tests, Hyp 1) | 트리 순서·빈 세부분야·미분류 포맷, 제어문자 한 줄 정화, `print_account_dashboard` 게이지 바 경계값(`0%`, `4.9%`, `5.0%`, `100%`, `125%`, 무제한) 검증 | `ClassificationResult`, `account_info` 경계값 | 터미널 출력 포맷·게이지 정밀도 검증 |

---

### 6. `freeride` 하위 7개 스캐폴딩 트랙 구조 및 파일 역할 맵

[`handcrafted-ts`](file:///Users/coralstay/githubs/freeride/handcrafted-ts), [`architecture`](file:///Users/coralstay/githubs/freeride/architecture), [`business`](file:///Users/coralstay/githubs/freeride/business), [`learning`](file:///Users/coralstay/githubs/freeride/learning), [`math`](file:///Users/coralstay/githubs/freeride/math), [`real-estate`](file:///Users/coralstay/githubs/freeride/real-estate), [`research`](file:///Users/coralstay/githubs/freeride/research) 7개 디렉터리는 **모두 `.git`이 없는 일반 디렉터리**다. 2026-10-30 시점에 `doctree scaffold handcrafted` 및 초기 스타터 실습·스니펫 동기화로 일괄 생성된 상태이며, 7개 모두 실제 PDF나 파싱 데이터 파일이 **0건**이고 동일한 **18개 말단 스캐폴딩 파일**을 공유한다.

#### 6.1 7개 스캐폴딩 트랙 최하단 말단 파일 전체 트리 (`tree` 구조)

```text
~/githubs/freeride/
├── handcrafted-ts/                                  # [No .git] 18개 말단 파일 + 3쌍 빈 하위 분류 디렉터리
│   ├── .gitignore                                   # (644)
│   ├── PRACTICE_GUIDE.md                            # (644) 트랙명 치환
│   ├── PROJECT_STRUCTURE.md                         # (644) 트랙명 치환
│   ├── README.md                                    # (644) 트랙명 치환
│   ├── content_data/
│   │   ├── javascript/                              # (빈 디렉터리)
│   │   ├── react-nextjs/                            # (빈 디렉터리)
│   │   └── typescript/                              # (빈 디렉터리)
│   ├── contents/
│   │   ├── javascript/                              # (빈 디렉터리)
│   │   ├── react-nextjs/                            # (빈 디렉터리)
│   │   └── typescript/                              # (빈 디렉터리)
│   ├── practice/
│   │   └── 01_starter/
│   │       └── 01_fundamentals/
│   │           └── 01_intro/
│   │               ├── .skeleton/
│   │               │   ├── main.py                  # (444) 읽기 전용 스켈레톤 원본
│   │               │   └── test.py                  # (444) 읽기 전용 테스트 원본
│   │               ├── PITFALLS.md                  # (444) 읽기 전용 함정 체크리스트
│   │               ├── README.md                    # (444) 읽기 전용 실습 안내서
│   │               ├── main.py                      # (644) 학습자 작성 실습 파일
│   │               └── test.py                      # (644) 학습자 실행 테스트 파일
│   ├── scripts/
│   │   ├── help.sh                                  # (755)
│   │   ├── locate.sh                                # (755)
│   │   ├── reset.sh                                 # (755)
│   │   ├── run.sh                                   # (755)
│   │   ├── snippets.sh                              # (755)
│   │   └── test.sh                                  # (755)
│   └── tips/
│       ├── snippets.md                              # (644) 트랙명 치환
│       └── snippets_registry.json                   # (644)
│
├── architecture/                                    # [No .git] 18개 말단 파일 + 2쌍 빈 하위 분류 디렉터리
│   ├── .gitignore
│   ├── PRACTICE_GUIDE.md
│   ├── PROJECT_STRUCTURE.md
│   ├── README.md
│   ├── content_data/
│   │   ├── certifications/                          # (빈 디렉터리)
│   │   └── construction-management/                 # (빈 디렉터리)
│   ├── contents/
│   │   ├── certifications/                          # (빈 디렉터리)
│   │   └── construction-management/                 # (빈 디렉터리)
│   ├── practice/01_starter/01_fundamentals/01_intro/
│   │   ├── .skeleton/{main.py, test.py}
│   │   ├── PITFALLS.md
│   │   ├── README.md
│   │   ├── main.py
│   │   └── test.py
│   ├── scripts/{help.sh, locate.sh, reset.sh, run.sh, snippets.sh, test.sh}
│   └── tips/{snippets.md, snippets_registry.json}
│
├── business/                                        # [No .git] 18개 말단 파일 + 5쌍 빈 하위 분류 디렉터리
│   ├── .gitignore
│   ├── PRACTICE_GUIDE.md
│   ├── PROJECT_STRUCTURE.md
│   ├── README.md
│   ├── content_data/
│   │   ├── accounting/                              # (빈 디렉터리)
│   │   ├── health-informatics/                      # (빈 디렉터리)
│   │   ├── hotel-management/                        # (빈 디렉터리)
│   │   ├── insurance-finance/                       # (빈 디렉터리)
│   │   └── management-risk/                         # (빈 디렉터리)
│   ├── contents/
│   │   ├── accounting/                              # (빈 디렉터리)
│   │   ├── health-informatics/                      # (빈 디렉터리)
│   │   ├── hotel-management/                        # (빈 디렉터리)
│   │   ├── insurance-finance/                       # (빈 디렉터리)
│   │   └── management-risk/                         # (빈 디렉터리)
│   ├── practice/01_starter/01_fundamentals/01_intro/
│   │   ├── .skeleton/{main.py, test.py}
│   │   ├── PITFALLS.md
│   │   ├── README.md
│   │   ├── main.py
│   │   └── test.py
│   ├── scripts/{help.sh, locate.sh, reset.sh, run.sh, snippets.sh, test.sh}
│   └── tips/{snippets.md, snippets_registry.json}
│
├── learning/                                        # [No .git] 18개 말단 파일 + 5쌍 빈 하위 분류 디렉터리
│   ├── .gitignore
│   ├── PRACTICE_GUIDE.md
│   ├── PROJECT_STRUCTURE.md
│   ├── README.md
│   ├── content_data/
│   │   ├── english-vocabulary/                      # (빈 디렉터리)
│   │   ├── knowledge-management/                    # (빈 디렉터리)
│   │   ├── popular-science/                         # (빈 디렉터리)
│   │   ├── project-management/                      # (빈 디렉터리)
│   │   └── writing/                                 # (빈 디렉터리)
│   ├── contents/
│   │   ├── english-vocabulary/                      # (빈 디렉터리)
│   │   ├── knowledge-management/                    # (빈 디렉터리)
│   │   ├── popular-science/                         # (빈 디렉터리)
│   │   ├── project-management/                      # (빈 디렉터리)
│   │   └── writing/                                 # (빈 디렉터리)
│   ├── practice/01_starter/01_fundamentals/01_intro/
│   │   ├── .skeleton/{main.py, test.py}
│   │   ├── PITFALLS.md
│   │   ├── README.md
│   │   ├── main.py
│   │   └── test.py
│   ├── scripts/{help.sh, locate.sh, reset.sh, run.sh, snippets.sh, test.sh}
│   └── tips/{snippets.md, snippets_registry.json}
│
├── math/                                            # [No .git] 18개 말단 파일 + 5쌍 빈 하위 분류 디렉터리
│   ├── .gitignore
│   ├── PRACTICE_GUIDE.md
│   ├── PROJECT_STRUCTURE.md
│   ├── README.md
│   ├── content_data/
│   │   ├── analysis-topology/                       # (빈 디렉터리)
│   │   ├── discrete-logic/                          # (빈 디렉터리)
│   │   ├── engineering-numerical/                   # (빈 디렉터리)
│   │   ├── linear-algebra/                          # (빈 디렉터리)
│   │   └── statistics/                              # (빈 디렉터리)
│   ├── contents/
│   │   ├── analysis-topology/                       # (빈 디렉터리)
│   │   ├── discrete-logic/                          # (빈 디렉터리)
│   │   ├── engineering-numerical/                   # (빈 디렉터리)
│   │   ├── linear-algebra/                          # (빈 디렉터리)
│   │   └── statistics/                              # (빈 디렉터리)
│   ├── practice/01_starter/01_fundamentals/01_intro/
│   │   ├── .skeleton/{main.py, test.py}
│   │   ├── PITFALLS.md
│   │   ├── README.md
│   │   ├── main.py
│   │   └── test.py
│   ├── scripts/{help.sh, locate.sh, reset.sh, run.sh, snippets.sh, test.sh}
│   └── tips/{snippets.md, snippets_registry.json}
│
├── real-estate/                                     # [No .git] 18개 말단 파일 + 3쌍 빈 하위 분류 디렉터리
│   ├── .gitignore
│   ├── PRACTICE_GUIDE.md
│   ├── PROJECT_STRUCTURE.md
│   ├── README.md
│   ├── content_data/
│   │   ├── appraisal/                               # (빈 디렉터리)
│   │   ├── development-compensation/                # (빈 디렉터리)
│   │   └── law/                                     # (빈 디렉터리)
│   ├── contents/
│   │   ├── appraisal/                               # (빈 디렉터리)
│   │   ├── development-compensation/                # (빈 디렉터리)
│   │   └── law/                                     # (빈 디렉터리)
│   ├── practice/01_starter/01_fundamentals/01_intro/
│   │   ├── .skeleton/{main.py, test.py}
│   │   ├── PITFALLS.md
│   │   ├── README.md
│   │   ├── main.py
│   │   └── test.py
│   ├── scripts/{help.sh, locate.sh, reset.sh, run.sh, snippets.sh, test.sh}
│   └── tips/{snippets.md, snippets_registry.json}
│
└── research/                                        # [No .git] 18개 말단 파일 + 하위 분류 없음
    ├── .gitignore
    ├── PRACTICE_GUIDE.md
    ├── PROJECT_STRUCTURE.md
    ├── README.md
    ├── content_data/                                # (빈 디렉터리)
    ├── contents/                                    # (빈 디렉터리)
    ├── practice/01_starter/01_fundamentals/01_intro/
    │   ├── .skeleton/{main.py, test.py}
    │   ├── PITFALLS.md
    │   ├── README.md
    │   ├── main.py
    │   └── test.py
    ├── scripts/{help.sh, locate.sh, reset.sh, run.sh, snippets.sh, test.sh}
    └── tips/{snippets.md, snippets_registry.json}
```

#### 6.2 7개 트랙 공통 디렉터리(5종) 및 말단 파일(18개) 개별 역할 · 동작 · 입출력 맵

*(대표 경로 링크는 `handcrafted-ts` 기준이며, 7개 트랙 모두 동일한 상대 경로에 위치한다. 18개 파일 중 14개는 7개 트랙 간 **바이트 단위 100% 동일**, 4개(`README.md`, `PROJECT_STRUCTURE.md`, `PRACTICE_GUIDE.md`, `tips/snippets.md`)는 1행 제목의 `<트랙명>`만 치환되어 있다.)*

| 경로 (`<track>/...`) | 권한 / 일치성 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :---: | :--- | :--- | :--- | :--- |
| [`contents/`](file:///Users/coralstay/githubs/freeride/handcrafted-ts/contents) | dir | 원본 PDF 보관 디렉터리 | `doctree pull`로 가져온 원본 PDF를 보관 (현재 7개 트랙 모두 파일 0건; `research` 제외 6개 트랙은 도메인별 빈 서브디렉터리 보유) | `doctree pull` 다운로드 PDF | `doctree parse`/`ocr`/`sync` 입력 소스 |
| [`content_data/`](file:///Users/coralstay/githubs/freeride/handcrafted-ts/content_data) | dir | PDF 파싱 중간 결과물 디렉터리 | `contents/` 하위를 1:1 미러링해 페이지별 중간 결과물·`index.json`·`assets/`를 저장할 빈 공간 (현재 파일 0건) | `doctree parse` 출력 | `doctree practice` 입력 중간 산출물 |
| [`practice/`](file:///Users/coralstay/githubs/freeride/handcrafted-ts/practice) | dir | 최종 실습(Kata) 루트 디렉터리 | 장·절별 수련 과제(`01_starter/01_fundamentals/01_intro/`) 보관 | `doctree practice` 생성물 | 학습자 실행·테스트·스니펫 추출 대상 |
| [`scripts/`](file:///Users/coralstay/githubs/freeride/handcrafted-ts/scripts) | dir | 실습 실행·검증·리셋·추적 도구 모음 | 6개 Bash 스크립트(`run`, `test`, `reset`, `locate`, `snippets`, `help`) 보관 | 사용자 CLI 호출 | 고속 실행·채점·복원·검색 결과 |
| [`tips/`](file:///Users/coralstay/githubs/freeride/handcrafted-ts/tips) | dir | 스니펫 지식 자산 보관 디렉터리 | `doctree snippet`이 생성하는 검증 레지스트리 JSON과 마크다운 대시보드 보관 | `doctree snippet` 동기화 | `snippets_registry.json`, `snippets.md` |
| [`.gitignore`](file:///Users/coralstay/githubs/freeride/handcrafted-ts/.gitignore) | `644` / 7종 동일 | 저작권·생성물 Git 추적 차단 규칙 | `/contents/`, `/content_data/`, `practice/**/README.md`, `practice/**/assets/`, `practice/**/.skeleton/` 5개 경로 무시 규칙 정의 (향후 Git 초기화 대비) | Git 추적 검사 | 원문 PDF·중간 산출물·읽기전용 가이드 추적 제외 |
| [`README.md`](file:///Users/coralstay/githubs/freeride/handcrafted-ts/README.md) | `644` / 제목만 치환 | 트랙 개요 및 1:1 미러링 규격서 | `handcrafted` 프로필 3대 핵심 폴더(`contents/`, `content_data/`, `practice/`) 역할 요약 *(2026-10-30 구버전 스캐폴드 템플릿)* | 개발자·학습자 열람 | 트랙 기본 구조 안내 |
| [`PROJECT_STRUCTURE.md`](file:///Users/coralstay/githubs/freeride/handcrafted-ts/PROJECT_STRUCTURE.md) | `644` / 제목만 치환 | 디렉터리·아키텍처 상세 규격서 | `doctree scaffold handcrafted`로 강제되는 `contents/`→`content_data/`→`practice/` 3계층 미러링 규격 서술 *(구버전 템플릿; `.opensource/`·`tips/` 미반영)* | 개발자 열람 | 프로젝트 폴더 계약 문서 |
| [`PRACTICE_GUIDE.md`](file:///Users/coralstay/githubs/freeride/handcrafted-ts/PRACTICE_GUIDE.md) | `644` / 제목만 치환 | 수련(Kata) 실습 절차 안내서 | `./scripts/{run,test,locate,snippets}.sh` 및 `PITFALLS.md` 활용 5단계 수련 워크플로 안내 *(구버전 템플릿; `reset.sh` 미기재)* | 학습자 열람 | 실습 실행·검증 매뉴얼 |
| [`practice/01_starter/01_fundamentals/01_intro/README.md`](file:///Users/coralstay/githubs/freeride/handcrafted-ts/practice/01_starter/01_fundamentals/01_intro/README.md) | `444` / 7종 동일 | 스타터 실습 읽기 전용 안내서 | `01_starter/01_fundamentals/01_intro` 목표 코드(`solve_kata() -> 42`, Python) 및 예상 출력(`PASS: 01_intro`) 제시 | 학습자 참조 | 목표 구현 명세 |
| [`practice/01_starter/01_fundamentals/01_intro/PITFALLS.md`](file:///Users/coralstay/githubs/freeride/handcrafted-ts/practice/01_starter/01_fundamentals/01_intro/PITFALLS.md) | `444` / 7종 동일 | 스타터 실습 읽기 전용 함정 체크리스트 | 4개 섹션(실패 조건·경계값, 자주 하는 실수, `.py` 성능·환경 유의사항, 디버깅 체크리스트) 제공 | 학습자 자가 점검 | 오답·경계값 누락 예방 가이드 |
| [`practice/01_starter/01_fundamentals/01_intro/main.py`](file:///Users/coralstay/githubs/freeride/handcrafted-ts/practice/01_starter/01_fundamentals/01_intro/main.py) | `644` / 7종 동일 | 스타터 실습 본문 코드 (`@snippet 01_intro`) | `solve_kata() -> int`가 `42`를 반환하고 `__main__`에서 출력; 첫 줄 `@snippet 01_intro` 마커로 `tips/` 레지스트리에 자동 등록 | `./scripts/run.sh` 실행 | 표준 출력 `42` |
| [`practice/01_starter/01_fundamentals/01_intro/test.py`](file:///Users/coralstay/githubs/freeride/handcrafted-ts/practice/01_starter/01_fundamentals/01_intro/test.py) | `644` / 7종 동일 | 스타터 실습 단위 테스트 코드 | 같은 폴더 `main.py` 파일 존재를 `assert`한 뒤 `PASS: 01_intro` 출력 | `./scripts/test.sh` 실행 | 표준 출력 `PASS: 01_intro`, 종료 코드 `0` |
| [`practice/01_starter/01_fundamentals/01_intro/.skeleton/main.py`](file:///Users/coralstay/githubs/freeride/handcrafted-ts/practice/01_starter/01_fundamentals/01_intro/.skeleton/main.py) | `444` / 7종 동일 | `main.py` 초기 상태 읽기 전용 백업 | `scripts/reset.sh` 호출 시 `../main.py`로 복사되어 실습을 초기 상태로 복원 | `scripts/reset.sh` 복사 소스 | 복원된 `main.py` (`644`) |
| [`practice/01_starter/01_fundamentals/01_intro/.skeleton/test.py`](file:///Users/coralstay/githubs/freeride/handcrafted-ts/practice/01_starter/01_fundamentals/01_intro/.skeleton/test.py) | `444` / 7종 동일 | `test.py` 초기 상태 읽기 전용 백업 | `scripts/reset.sh` 호출 시 `../test.py`로 복사되어 테스트를 초기 상태로 복원 | `scripts/reset.sh` 복사 소스 | 복원된 `test.py` (`644`) |
| [`scripts/run.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-ts/scripts/run.sh) | `755` / 7종 동일 | 실습 과제 고속 실행기 | 대상 폴더(생략 시 `practice/` 접두어 자동 보완)에서 `main.py`(`python3`), `main.cpp`(`clang++ -std=c++20 -O2`), `main.java`(`java`), `main.sql`(`cat`) 순으로 탐지 실행 *(주의: `main.ts` 분기 미구현)* | `<실습_폴더> [인자...]` | 대상 프로그램 실행 stdout/stderr 및 종료 코드 |
| [`scripts/test.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-ts/scripts/test.sh) | `755` / 7종 동일 | 실습 과제 고속 단위 채점기 | 대상 폴더에서 `test.py`, `test.cpp`, `test.java`, `test.sql`(SQL 키워드 `grep`) 순으로 탐지 실행 *(주의: `test.ts` 분기 미구현)* | `<실습_폴더>` | 테스트 채점 stdout 및 종료 코드 |
| [`scripts/reset.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-ts/scripts/reset.sh) | `755` / 7종 동일 | 실습 과제 스켈레톤 리셋 도구 | 대상 또는 하위 모든 `.skeleton/`을 찾아 내부 파일을 상위 폴더로 덮어쓰고 권한을 `644`로 복원 | `<실습_폴더_또는_상위_디렉터리>` | 초기화된 `main.*`/`test.*` 및 `초기화 완료:` 메시지 |
| [`scripts/locate.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-ts/scripts/locate.sh) | `755` / 7종 동일 | 실습·원문 역추적 네비게이터 | 인자 없음/`--tree` 시 `find practice content_data -maxdepth 4` 정렬 출력, 그 외 키워드 지정 시 `grep -rn` 재귀 검색 | `[--tree \| <키워드>]` | 트리 목록 또는 일치 파일·줄 번호 목록 |
| [`scripts/snippets.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-ts/scripts/snippets.sh) | `755` / 7종 동일 | 코드 스니펫 검색·검증 래퍼 | PATH에 `doctree`가 있으면 `exec doctree snippet "$@"`로 위임, 없으면 `grep -rn`으로 `practice/`·`tips/` 검색 폴백 | `[키워드 \| doctree snippet 옵션]` | 스니펫 상태·검증·내보내기 출력 |
| [`scripts/help.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-ts/scripts/help.sh) | `755` / 7종 동일 | 실습 명령어 치트시트 출력기 | `run.sh`, `test.sh`, `locate.sh`, `snippets.sh` 4줄 사용법 안내 출력 *(구버전 템플릿: `reset.sh` 미포함)* | 없음 | 터미널 치트시트 텍스트 |
| [`tips/snippets_registry.json`](file:///Users/coralstay/githubs/freeride/handcrafted-ts/tips/snippets_registry.json) | `644` / 7종 동일 | 스니펫 SHA-256 검증 레지스트리 | `schema_version: 1`, `practice/01_starter/01_fundamentals/01_intro/main.py::solve_kata` 1건을 `PENDING_REVIEW`(SHA-256 `523764912fce...`) 상태로 기록 | `doctree snippet` 동기화/검증 | 인간 검토 상태 영속 JSON |
| [`tips/snippets.md`](file:///Users/coralstay/githubs/freeride/handcrafted-ts/tips/snippets.md) | `644` / 제목만 치환 | 스니펫 마크다운 대시보드 | `tips/snippets_registry.json`의 `solve_kata` 1건(`PENDING_REVIEW`)을 코드 블록과 메타데이터로 렌더링한 대시보드 | `doctree snippet --export` | 사람이 열람하는 스니펫 요약 문서 |

#### 6.3 7개 스캐폴딩 트랙 차이점 · 할당 도메인 · 도서 수 비교 매트릭스

*(할당 도서 수는 [`freeride/layout.yaml`](file:///Users/coralstay/githubs/freeride/layout.yaml) 표기치와 [`doctree/config/content_category_map.yaml`](file:///Users/coralstay/githubs/freeride/doctree/config/content_category_map.yaml) 실측 집계치를 모두 병기한다.)*

| 트랙 디렉터리 | Git 여부 | `contents/` ↔ `content_data/` 하위 분류 폴더 (모두 비어 있음) | 매핑 `category_tree.yaml` 세부분야 및 실측 도서 수 | `layout.yaml` 표기 도서 수 | 실측 로컬 PDF | 트랙별 고유 차이점 및 특이사항 |
| :--- | :---: | :--- | :--- | :---: | :---: | :--- |
| [`handcrafted-ts`](file:///Users/coralstay/githubs/freeride/handcrafted-ts) | 일반 디렉터리 (No `.git`) | **3쌍**: `javascript/`, `react-nextjs/`, `typescript/` | `languages.javascript-typescript` (**4권**) | 미명시 | 0 | TS/JS 트랙임에도 스타터 실습이 `main.py`/`test.py`로 생성되었고 `scripts/{run,test}.sh`에도 `.ts` 실행 분기가 없음 |
| [`architecture`](file:///Users/coralstay/githubs/freeride/architecture) | 일반 디렉터리 (No `.git`) | **2쌍**: `certifications/`, `construction-management/` | `architecture.certifications`(2) + `architecture.construction-management`(4) = **6권** | 6권 (일치) | 0 | 2개 세부분야와 하위 디렉터리가 1:1 정확히 대응 |
| [`business`](file:///Users/coralstay/githubs/freeride/business) | 일반 디렉터리 (No `.git`) | **5쌍**: `accounting/`, `health-informatics/`, `hotel-management/`, `insurance-finance/`, `management-risk/` | `business.accounting`(4) + `health-informatics`(1) + `hotel-management`(3) + `insurance-finance`(5) + `management-risk`(2) = **15권** | 13권 *(실측 +2권 드리프트)* | 0 | `layout.yaml` 표기(13권)보다 실제 배정표에 2권 더 많음 |
| [`learning`](file:///Users/coralstay/githubs/freeride/learning) | 일반 디렉터리 (No `.git`) | **5쌍**: `english-vocabulary/`, `knowledge-management/`, `popular-science/`, `project-management/`, `writing/` | `languages-human.english-vocabulary`(3) + `learning.knowledge-management`(3) + `learning.popular-science`(1) + `software.project-management`(2) + `learning.writing`(5) = **14권** | 14권 (일치) | 0 | `category_tree.yaml`의 3개 대분야(`learning`, `languages-human`, `software.project-management`)를 단일 학습 트랙에 통합 수용 |
| [`math`](file:///Users/coralstay/githubs/freeride/math) | 일반 디렉터리 (No `.git`) | **5쌍**: `analysis-topology/`, `discrete-logic/`, `engineering-numerical/`, `linear-algebra/`, `statistics/` | `mathematics.analysis-topology`(3) + `discrete-logic`(4) + `engineering-numerical`(4) + `linear-algebra`(2) + `statistics`(1) = **14권** | 13권 *(실측 +1권 드리프트)* | 0 | `layout.yaml` 표기(13권)보다 실제 배정표에 1권 더 많음 |
| [`real-estate`](file:///Users/coralstay/githubs/freeride/real-estate) | 일반 디렉터리 (No `.git`) | **3쌍**: `appraisal/`, `development-compensation/`, `law/` | `real-estate.appraisal`(9) + `development-compensation`(5) + `law`(3) = **17권** | 17권 (일치) | 0 | 7개 스캐폴딩 트랙 중 배정 도서 수 최다(17권) |
| [`research`](file:///Users/coralstay/githubs/freeride/research) | 일반 디렉터리 (No `.git`) | **0쌍** (`contents/`, `content_data/` 빈 루트만 존재) | `papers.ai-ml`(7) + `distributed-security`(3) + `numerical-algorithms`(1) + `unidentified-arxiv`(2) = **13권** | 미명시 | 0 | 7개 중 유일하게 하위 분류 폴더가 없으며, `freeride/README.md`에는 별도 `research` 프로필(`notes/`, `experiments/`)로 적혀 있으나 실제로는 `handcrafted` 프로필로 스캐폴딩됨 |

---

### 7. 실측으로 확인된 구조적 특이사항 및 문서-코드 드리프트 요약

1. **7개 스캐폴딩 트랙의 최신 `handcrafted` 프로필 충족 확인 (`2026-11-26` 해소)**: `2026-11-22` 시점에는 `.opensource/` 누락이 있었으나 `2026-11-26` 검증 기준 7개 트랙 모두 `.opensource/` 보유 및 `doctree scaffold handcrafted <path> --check` 7/7 통과를 확인했다.
2. **`research` 프로필 폐기·통합 및 `freeride/README.md` 드리프트 → ✅ 해소 완료 (`2026-11-29`, 커밋 `605a781` 푸시)**: `freeride/README.md`의 구 "로컬 8개 프로젝트"·`drive_ledger/`·폐기된 `research` 프로필 표기를 `layout.yaml` 15개 컴포넌트·`handcrafted` 통합 프로필(`.opensource/` 포함)·`doctree` 6대 도메인(`drive_sync/`·`pipeline/` 포함) 구조로 일치시켰다. *(참고: `doctree/README.md`의 구 문구는 추후 필요 시 정리 가능)*
3. **`doctree`의 신·구 파이프라인 공존 상태**: [`backlog/decisions/decision-1`](file:///Users/coralstay/githubs/freeride/doctree/backlog/decisions/decision-1%20-%20PDF%E2%86%92Markdown-%ED%8C%8C%EC%9D%B4%ED%94%84%EB%9D%BC%EC%9D%B8-%ED%8F%90%EA%B8%B0-%EB%93%9C%EB%9D%BC%EC%9D%B4%EB%B8%8C-%EB%8F%84%EC%84%9C-%EB%AA%A9%EB%A1%9D-%EB%8C%80%EC%9E%A5%EC%9C%BC%EB%A1%9C-%EC%A0%84%ED%99%98.md)은 과거 PDF→MD 파이프라인 폐기를 선언했고 일부 주석에 잔재 메모가 남아 있으나, 커밋 `74407e7` 이후 최신 Stage 0~3 파이프라인(`src/doctree/pipeline/` 8개 파일, `contents_organizer.py`, `track_manifest.py`, 신규 CLI 5종)이 정식 통합·커밋되었다.
4. **`doctree/tests/pipeline/__init__.py` 및 `doctree_cli/__init__.py` 누락 항목 → ✅ 해소 완료 (`2026-11-29`, 커밋 `b867fc7` 푸시)**: `tests/pipeline/__init__.py`를 추가하고 `doctree_cli/__init__.py`의 `_EXPORTS`에 신규 핸들러 5종(`cmd_organize`, `cmd_ocr`, `cmd_vlm`, `cmd_validate`, `cmd_migrate`)을 등록했으며 `pytest --cov`(318 passed, 100.00% 분기 커버리지)·`ruff`·`vulture`·`source-header lint` 전 게이트를 통과했다.
5. **`layout.yaml` 메타데이터 드리프트 → ✅ 해소 완료 (`2026-11-29`, 커밋 `d6c82fc` 푸시)**: `handcrafted-python`의 `repository`를 `git@github.com:coralstay/handcrafted-python.git`으로 교정하고 `business`(15권)·`math`(14권) 도서 수 표기를 실측치와 일치시켰다.
6. **전역 CLI `~/githubs/bin/doctree` 런타임 `google-genai` → ✅ 설치 완료 (`2026-11-29`)**: `doctree/.venv`에 `google-genai 3.6.1`(`[pipeline]` 선택 의존성)을 설치해 `doctree vlm` 실행 준비를 마쳤다.

---


<!-- BEGIN PART 04: maps/04-freeride-kata-repos.md -->

## 04. freeride 수련 저장소 6종 (Kata Repositories) 구조 및 파일 역할 맵

- **작성일**: `2026-11-22`
- **상위 인덱스**: [`../README.md`](./README.md)
- **대상 경로 (100% Read-Only)**: [`~/githubs/freeride/`](file:///Users/coralstay/githubs/freeride)
  1. [`handcrafted-cpp`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp)
  2. [`handcrafted-python`](file:///Users/coralstay/githubs/freeride/handcrafted-python)
  3. [`handcrafted-java`](file:///Users/coralstay/githubs/freeride/handcrafted-java)
  4. [`databases`](file:///Users/coralstay/githubs/freeride/databases)
  5. [`devOps-LifeCycle`](file:///Users/coralstay/githubs/freeride/devOps-LifeCycle)
  6. [`coding-style-refactoring-principles`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles)
- **조사 원칙**: `git ls-files`로 확인한 **① Git 추적(Tracked) 파일**과 `.gitignore`로 분리된 **② 로컬 콘텐츠·생성물·빌드·가상환경 파일**을 엄격히 구분하고, 모든 인프라·엔진·스크립트·설정·정책 파일은 **최하단 말단 파일까지 전수** 조사해 **역할 · 동작 · 입력(In) · 출력(Out)** 4요소로 매핑함.

---

### 0. 6개 수련 저장소 종합 비교 요약

#### 0.1 저장소별 규모·도메인·실행기·현황 비교

| # | 저장소 | 언어 / 런타임 | 도메인 | Git 추적 파일 | 디스크 총 파일 (`.git` 제외) | 실측 카타 / 모듈 규모 | 핵심 실행기 | Git 브랜치 · 최신 커밋 · 상태 |
| :-: | :--- | :--- | :--- | --: | --: | :--- | :--- | :--- |
| 1 | [`handcrafted-cpp`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp) | C / C++17·20·23, Shell, Python, Swift | C/C++ 명저·알고리즘·Linux TLPI/CLI/BPF/ARM | **56** | **84,506** | **2,590 카타** *(BPF/ARM 미러 제외 2,548)* · CMake 빌드 50,096 파일 | `run.sh`, `test.sh` (Fast-path GTest), `linux_run.sh`, `CMakeLists.txt` | `main` @ `e09e2ac` (`2026-11-17`) · clean (0) |
| 2 | [`handcrafted-python`](file:///Users/coralstay/githubs/freeride/handcrafted-python) | Python 3.10+, Swift, uv, pytest, ruff | 파이썬/알고리즘/데이터/DL/LLM 13권 + 자체 집필 2트랙 + VLM/OCR 2단 파이프라인 | **340** | **302,574** | **18,179 카타** *(OCR 13권 18,140 + 자체 집필 2트랙 39)* · `audit_report` 0오류 | `scripts/hc` (`handcrafted.cli`), `run.py`, `test.py`, `ocr.py` | `main` @ `691f561` (`2026-11-18`) · **dirty (11)** *(`doctree` 위임 리팩터링 중)* |
| 3 | [`handcrafted-java`](file:///Users/coralstay/githubs/freeride/handcrafted-java) | Java 25 (`--enable-preview`), Gradle 9.4/9.6, JUnit 6.0 | JLS 25 스펙 1~19장 데모·테스트 + 스타터 카타 1개 | **102** | **105** | JLS **19장** (38 main + 38 test) + `practice` **1카타** *(5대 도메인 폴더 비어 있음)* | `./gradlew test`, `scripts/run.sh`, `scripts/test.sh` | `main` @ `6277600` (`2026-11-12`) · clean (0) |
| 4 | [`databases`](file:///Users/coralstay/githubs/freeride/databases) | SQL (MySQL 8.4, PG 17, Oracle 23ai, SQLite, DuckDB), MQL (Mongo 7), Python, Shell | 6트랙 18권 DB·SQL 튜닝·자격증 + 7대 DBMS 오프라인 문서 | **323** | **1,646** | **57 카타** *(1~15권 54 추적, 16~18권 기출 3 로컬)* + `SQL-docs` 1,057 파일 | `db.sh`, `run.sh`, `test.sh`, `runner_core.py`, `compose.yaml` | `main` @ `24fe74e` (`2026-11-17`) · clean (0) |
| 5 | [`devOps-LifeCycle`](file:///Users/coralstay/githubs/freeride/devOps-LifeCycle) | Terraform 1.16+, AWS Provider 5.x, TLA+, OPA/Rego, k6 JS, Shell | AWS IaC 3계층(`modules`→`scenarios`→`live`) + TLA+ 정형 명세 + 보안/정책 CI | **1,064** | **1,232** | **36 모듈** · **30 시나리오** · **66쌍 TLA+ 명세** · **401 Backlog 태스크** · 1 Podman 카타 | `terraform`, `conftest`, `tla2tools.jar`, `k6`, `scripts/*.sh` | `main` @ `22e359b` (`2026-11-12`) · clean (0) |
| 6 | [`coding-style-refactoring-principles`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles) | TypeScript 7.x, Java 25, Python 3.14+, C++17/20, Shell | 9대 SW공학 명저 + 4대 도메인 카타 뱅크 + AI 코딩 컨텍스트 지침 | **1,617** | **3,543** | **509 카타** *(9대 명저 501 + 4-File Formula 8)* · 1,301 트리 노드 메타 | `scripts/run.sh` (4언어 통합), `scripts/test.sh`, `sync_all.sh` | `main` @ `0e124f0` (`2026-11-12`) · clean (0) |

#### 0.2 6개 저장소 공통 아키텍처 패턴 (Shared `freeride` Blueprint)

```text
[원서 PDF / 공식문서] ──(macOS Vision OCR / VLM 2단)──▶ [content_data/ 메타·IR]
   (contents/, gitignore)                                  (gitignore 또는 로컬 데이터)
                                                                    │
                                                     (generate_*.py / hc generate)
                                                                    ▼
[학습자 폐쇄 루프] ◀── locate.sh/py · run.sh/py · test.sh/py · reset.sh/py ──▶ [practice/<도서>/<장>/<절>/]
       │                                                                         ├── README.md (읽기 전용 가이드, gitignore)
       │ (@snippet / [[snippet]] 태깅)                                           ├── PITFALLS.md (함정·경계조건)
       ▼                                                                         ├── main.* (학습자 타이핑 파일)
[tips/snippets.md + snippets_registry.json + posts/*.md]                         ├── test.* (단위 테스트)
  (SHA-256 코드 해시 기반 VERIFIED / PENDING_REVIEW / OUTDATED 검증)              └── .skeleton/ (초기 스켈레톤 사본, gitignore)
```

- **저작권·용량 경계 (`.gitignore`)**: 모든 저장소가 상용 도서 PDF(`contents/`), 도서 기반 중간 데이터(`content_data/`, `scripts/*_data/`), 생성된 학습 가이드(`practice/**/README.md`), 스켈레톤 백업(`practice/**/.skeleton/`), 빌드/가상환경(`cmake-build-*/`, `.venv/`, `.terraform/`)을 Git에서 배제하고 **엔진·규약·자체 집필 코드**만 버전 관리합니다.
- **표준 메타 헤더 (`.source-header.json`)**: `handcrafted-python`을 제외한 5개 저장소 루트에 동일한 `.source-header.json`이 배치되어 `dev-tools/source-header` 린트 대상과 제외 경로(`README.md`, `practice/**/main.*`, `.skeleton/**` 등)를 통일하고 있습니다.
- **`doctree` 연동**: 6개 저장소 모두 `scripts/snippets.sh`(또는 `doctree_bridge.py`)와 `PROJECT_STRUCTURE.md`를 통해 상위 오케스트레이터 [`../doctree`](file:///Users/coralstay/githubs/freeride/doctree) CLI 규약과 연동됩니다.

---

### 1. [`handcrafted-cpp`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp)

#### 1.1 개요 및 Git 추적 vs 로컬 파일 분포

- **원격 저장소**: `git@github.com:coralstay/handcrafted-cpp.git` (`main` @ `e09e2ac`, `2026-11-17`, 워킹 트리 clean)
- **핵심 성격**: C/C++17·20·23, Linux 시스템 프로그래밍(TLPI·CLI·eBPF·ARM 커널), 알고리즘(큰돌 강의·종만북·Knuth TAOCP 4A) **2,590개 카타**를 선언적 메타데이터와 생성기 스크립트로 로컬에 물질화하는 C++ 수련 저장소.
- **실제 파일 분포 (Git 추적 56개 vs 디스크 84,506개)**:

| 구분 | 최상위 경로 | Git 추적 파일 | 디스크 총 파일 | 비고 |
| :--- | :--- | --: | --: | :--- |
| **① Git 추적** | `(root)` | 11 | 12 | 추적 11 + `.DS_Store` 1 |
| **① Git 추적** | `scripts/` | 41 | 52 | 추적 41 + 로컬 `generate_practice-01..03.py` 3 + `__pycache__` 8 |
| **① Git 추적** | `tips/` | 4 | 4 | 스니펫 레지스트리·해설·블로그 포스트 |
| **② 로컬 전용** | `practice/` | 0 | 17,790 | 7개 최상위 트랙 · **2,590 카타** *(미러 제외 2,548)* |
| **② 로컬 전용** | `contents/` | 0 | 16,308 | `.ocr-cache/` 5,560 · `cpp-reference/` 6,756 · `linux/` 3,951 · `googletest/` 24 · 도서 PDF 17 |
| **② 로컬 전용** | `content_data/` | 0 | 237 | 13개 Python 도서 데이터 패키지 + `__init__.py` + `__pycache__` |
| **② 로컬 전용** | `cmake-build-practice/` | 0 | 45,001 | CMake 실습 타깃 빌드 산출물(`.make`, `.cmake`, `.json`, `.ts` 등) |
| **② 로컬 전용** | `cmake-build-debug/` | 0 | 5,095 | CLion 디버그 CMake 빌드 산출물 |
| **② 로컬 전용** | `.idea/` · `external_libs/` | 0 | 10 | CLion IDE 설정 9 + `external_libs/README.md` 1 |
| **합계** | — | **56** | **84,506** | `.git/` 제외 실측치 |

#### 1.2 최하단 말단 파일 포함 `tree` 구조

```text
handcrafted-cpp/                                   # [Git 추적 56개 | 디스크 84,506개]
├── .gitignore                                     # [TR] 원문·실습·데이터·빌드 제외 규칙
├── .mailmap                                       # [TR] 전역 Git 저자 매핑 안내
├── .source-header.json                            # [TR] source-header 린트 포함/제외 규칙
├── .tool-versions                                 # [TR] 의존 오픈소스(googletest v1.15.2) 명세
├── CMakeLists.txt                                 # [TR] 루트 CMake 4.3 · C++17 · GTest · 전 트랙 타깃 자동 등록
├── EXTERNAL_LIBRARIES.md                          # [TR] libc++/POSIX/GTest 심볼 3,686개 소스 줄번호 색인 (310 KB)
├── LICENSE                                        # [TR] AGPL-3.0 전문
├── PRACTICE_GUIDE.md                              # [TR] 폐쇄 루프 수련 가이드
├── PROJECT_STRUCTURE.md                           # [TR] 5대 아키텍처 원칙 및 구조 설계서
├── README.md                                      # [TR] 저장소 개요 및 퀵스타트
├── main.cpp                                       # [TR] 루트 handcrafted-cpp 실행 타깃 Hello World 진입점
├── .idea/                                         # [UN] CLion IDE 프로젝트 설정 (9파일)
├── .opensource/                                   # [UN] 오픈소스 캐시 디렉터리 (비어 있음)
├── cmake-build-debug/                             # [UN] CLion 디버그 빌드 트리 (5,095파일)
├── cmake-build-practice/                          # [UN] 전 실습 타깃 CMake 빌드 트리 (45,001파일)
├── external_libs/                                 # [UN] 외부 라이브러리 소스 심볼릭 링크 영역
│   └── README.md                                  # [UN] 외부 헤더 링크 안내
├── tips/                                          # [TR] 스니펫 레지스트리·해설·블로그 포스트 (4파일)
│   ├── snippets.md                                # [TR] @snippet 추출·검증 상태 대시보드
│   ├── snippets_registry.json                     # [TR] 스니펫별 SHA-256·검증자 영구 레지스트리
│   ├── string_split_해설.md                        # [TR] C++ 코딩테스트 string split 상세 해설
│   └── posts/
│       └── 2026-10-24-split.md                    # [TR] Jekyll/GitHub Pages 발행 스니펫 포스트
├── scripts/                                       # [TR 41 + UN 3 소스 + UN 8 pyc = 52파일]
│   ├── _init_paths.py                             # [TR] content_data·루트를 sys.path 맨 앞에 등록
│   ├── apply_file_frontmatter.py                  # [TR] practice/ 말단 파일 source-header 멱등 주입기
│   ├── audit_and_verify_all.py                    # [TR] 전 트랙 항목 전수 감사 + main.cpp 병렬 컴파일·실행 검증
│   ├── build_all.sh                               # [TR] CMake 전체 실습/테스트 타깃 일괄 빌드 검증
│   ├── cxx_wrapper.sh                             # [TR] @snippet/[[snippet]] 공백 치환 투명 컴파일러 래퍼
│   ├── generate_arm_kernel_full.py                # [TR] ARM 리눅스 커널(04_arm_kernel) 전수 생성기
│   ├── generate_bpf_full.py                       # [TR] BPF 성능 분석 도구(03_bpf_performance_tools) 전수 생성기
│   ├── generate_content_01.py                     # [TR] C언어 300제(01_c_300) 스캐폴드 생성·컴파일 검증기
│   ├── generate_content_02.py                     # [TR] 실무자 C언어 100제(02_c_100) 스캐폴드 생성기
│   ├── generate_content_03.py                     # [TR] A Tour of C++(03_tour_of_cpp) 스캐폴드 생성기
│   ├── generate_content_04.py                     # [TR] C++ STL 프로그래밍(04_cpp_stl) 스캐폴드 생성기
│   ├── generate_content_05.py                     # [TR] 고성능 C++(05_high_perf_cpp) 스캐폴드 생성기
│   ├── generate_content_06.py                     # [TR] 알고리즘 산책(06_algo_generic) 스캐폴드 생성기
│   ├── generate_content_07.py                     # [TR] Extreme C 구(stone/) 경로 생성기
│   ├── generate_content_07_full.py                # [TR] Extreme C 23장(07_extreme_c) 전수 생성기
│   ├── generate_content_08.py                     # [TR] Professional C++ 구(stone/) 경로 생성기
│   ├── generate_content_08_full.py                # [TR] Professional C++ 34장 499항목(08_prof_cpp) 전수 생성기
│   ├── generate_external_libs_index.py            # [TR] libc++·POSIX·GTest 심볼 역추적 → EXTERNAL_LIBRARIES.md
│   ├── generate_jongmanbook_full.py               # [TR] 종만북 32장 + .in/.out 케이스 전수 생성기
│   ├── generate_knuth.py                          # [TR] Knuth TAOCP 4A 7.1·7.2절(knuth) 생성기
│   ├── generate_linux_cli.py                      # [TR] Linux CLI 구(stone/) 경로 생성기
│   ├── generate_linux_cli_full.py                 # [TR] Efficient/Adventures Linux CLI 24장 전수 생성기
│   ├── generate_linux_tlpi.py                     # [TR] TLPI 구(stone/) 경로 생성기
│   ├── generate_linux_tlpi_full.py                # [TR] TLPI 1·2권 68장 전수 생성기
│   ├── generate_practice-01.py                    # [UN] 큰돌 01_문법_STL 교안 생성기 (로컬 전용)
│   ├── generate_practice-02.py                    # [UN] 큰돌 02_알고리즘_개념 교안 생성기 (로컬 전용)
│   ├── generate_practice-03.py                    # [UN] 큰돌 03_실전_문제풀이 교안 생성기 (로컬 전용)
│   ├── header_keep.py                             # [TR] 재생성 시 기존 source-header 보존 헬퍼(keep_header)
│   ├── help.sh                                    # [TR] CLI 명령어 치트시트 출력
│   ├── linux_run.sh                               # [TR] 리눅스 C/C++17·Shell 로컬/Docker 실행 래퍼
│   ├── locate.py                                  # [TR] 도서·장·절·페이지 카드/트리/JSON 위치 네비게이터
│   ├── locate.sh                                  # [TR] locate.py 셸 진입점
│   ├── man.sh                                     # [TR] 로컬 man7 리눅스 매뉴얼 오프라인 뷰어
│   ├── new_content.py                             # [TR] 신규 도서 content_data 패키지 스캐폴더 + 즉시 검증
│   ├── ocr_pdf.swift                              # [TR] macOS Apple Vision PDF→page_%04d.ocr.txt 고속 OCR
│   ├── reset.sh                                   # [TR] main.*/test.* → .skeleton/ 초기 복원
│   ├── run.sh                                     # [TR] 단일 main.cpp CMake 없이 0.1초 직접 빌드·실행
│   ├── snippets.py                                # [TR] @snippet/[[snippet]] 추출·검증·tips/블로그 발행기
│   ├── snippets.sh                                # [TR] doctree snippet 위임 또는 grep 폴백 래퍼
│   ├── sync_all.sh                                # [TR] 프론트매터·색인 일괄 동기화 마스터 파이프라인
│   ├── test.sh                                    # [TR] 단일 항목 GoogleTest(test.cpp) Fast-path 실행기
│   ├── test_apply_file_frontmatter.py             # [TR] apply_file_frontmatter.py unittest
│   ├── test_header_keep.py                        # [TR] header_keep + locate.clean_frontmatter unittest
│   ├── validate_content_data.py                   # [TR] content_data ITEMS 스키마·(선택)C++ 구문 검증기
│   └── __pycache__/                               # [UN] Python 바이트코드 캐시 (8파일)
├── content_data/                                  # [UN] 선언적 도서 데이터 패키지 (237파일)
│   ├── __init__.py                                # 패키지 표지
│   ├── content01_data/ ~ content08_data/          # C/C++ 8권별 ITEMS 데이터 모듈 (*.py + __pycache__)
│   ├── linux_data/                                # TLPI(tlpi_*.py) · CLI(cli_*.py) 데이터 모듈
│   ├── bpf_data/ & BPF-tooling/                   # BPF 성능 분석 도구 챕터 데이터 모듈 (동일 구조 미러)
│   ├── arm_kernel_data/ & arm-with-code/          # ARM 리눅스 커널 챕터 데이터 모듈 (동일 구조 미러)
│   └── c-and-cpp/ · linux/                        # 8권·4트랙 빈 미러 폴더
├── contents/                                      # [UN] 저작권 원서 PDF · 오프라인 레퍼런스 · OCR 캐시 (16,308파일)
│   ├── .ocr-cache/                                # 12개 도서/목차 OCR 캐시 + bin/ocr_pdf (5,560파일)
│   │   ├── bin/ocr_pdf                            # 컴파일된 Swift Vision OCR 바이너리
│   │   └── 01_c_300/                              # 대표 말단: page_0001.ocr.txt ~ page_0666.ocr.txt (666파일)
│   ├── c-and-cpp/01_c_300/초보자를-위한-C언어-300제.pdf  # 등 8권 PDF (8파일)
│   ├── cpp-reference/cpp-ref-book-20250209-/      # 오프라인 cppreference HTML/XML (6,756파일)
│   ├── googletest/                                # GoogleTest/GoogleMock 공식 문서 (24파일)
│   ├── linux/01_tlpi_system_programming/          # TLPI-1/2.pdf + man-pages/(3,393) + tlpi-dist/(553)
│   ├── linux/02_cli_and_shell_automation/         # Efficient/Adventures Linux CLI PDF (2파일)
│   ├── stone-lecture/{01_문법_STL,02_알고리즘_개념,03_실전_문제풀이}/*.pdf (3파일)
│   ├── jongmanbook/{종만북-1권.pdf,종만북-2권.pdf} · knuth/the-art-of-programming-4a.pdf
│   └── BPF-tooling/*.pdf · arm-with-code/{index.yaml,*.pdf} · test-ref-doc/(빈 폴더)
└── practice/                                      # [UN] 생성된 2,590 카타 작업 공간 (17,790파일)
    ├── c-and-cpp/01_c_300/                        # [대표 실물 말단 트리 ①: 표준 4파일 카타]
    │   ├── README.md                              # 도서 목차 인덱스
    │   └── 01_PART1_입문/
    │       ├── README.md                          # 섹션 목차 인덱스
    │       └── 001_C_프로그램_시작하기/
    │           ├── PITFALLS.md                    # 경계값·오답 패턴·주의사항
    │           ├── README.md                      # 개념 설명·목표 코드·실행법
    │           ├── main.cpp                       # 학습자 직접 타이핑용 구현 파일
    │           ├── test.cpp                       # GoogleTest 기반 자동 검증 파일
    │           └── .skeleton/{main.cpp,test.cpp}  # reset.sh 복원용 초기 스켈레톤 사본
    ├── c-and-cpp/07_extreme_c/01_essential_features/01_example_01/   # [대표 ②: 원서 C 공식예제 포함]
    │   └── {ExtremeC_examples_chapter1_1.c, PITFALLS.md, README.md, main.cpp, test.cpp, .skeleton/}
    ├── linux/02_cli_and_shell_automation/01_combine_commands/01_pipes_and_tee/  # [대표 ③: Shell 포함]
    │   └── {PITFALLS.md, README.md, main.cpp, script.sh, test.cpp, .skeleton/}
    ├── jongmanbook/01_problem_solving_and_contests/01_festival/      # [대표 ④: 알고스팟 공식문제]
    │   └── {Makefile, PITFALLS.md, README.md, inp, main.cpp, rockfestival.cpp, test.cpp, .skeleton/}
    └── {stone-lecture/, linux/, knuth/, BPF-tooling/, arm-with-code/}
```

#### 1.3 핵심·스크립트 개별 파일 역할·동작·입출력 표

##### (1) 루트 설정·빌드·`tips/` 개별 파일 (16개 + 로컬 2종)

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`CMakeLists.txt`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/CMakeLists.txt) | CMake 4.3 루트 빌드 명세 | `stonecpp_add_practice_dir()`로 `practice/` 하위 모든 `main.cpp`·`test.cpp`를 독립 실행·GTest 타깃으로 등록, `cxx_wrapper.sh`를 전역 `RULE_LAUNCH_COMPILE`로 연결 | `main.cpp`, `practice/**/main.cpp`, `test.cpp`, `-DACTIVE_BOOK`, `.opensource/googletest` | `cmake-build-*/bin/<target>`, `<target>_test`, CTest 등록 |
| [`main.cpp`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/main.cpp) | 루트 진입점 | CLion 기본 타깃 `handcrafted-cpp`의 Hello World 출력 | 없음 | 표준출력(`Hello and welcome to C++!`, `i = 1..5`) |
| [`.tool-versions`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/.tool-versions) | 툴체인 버전 명세 | 오픈소스 의존성(`googletest v1.15.2`) 선언 | 버전 관리 툴 / 사람 | 도구 설치 기준 |
| [`.source-header.json`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/.source-header.json) | 헤더 린트 설정 | `source-header`가 검사할 포함(`**`)·제외(`README.md`, `practice/**/main.*`, `.skeleton/**` 등) 경로 정의 | `source-header` CLI | 파일 헤더 검증 범위 결정 |
| [`.gitignore`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/.gitignore) | Git 제외 정책 | 저작권 원서(`/contents/`, `/practice/`, `/content_data/`), 빌드 산출물(`cmake-build-*/`), `/external_libs/` 배제 | Git 워킹 트리 | 초경량 56파일 추적 상태 유지 |
| [`.mailmap`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/.mailmap) | 저자 신원 매핑 | Git 전역 mailmap 안내 주석 보관 | `git log` | 커밋 저자 표시 정규화 |
| [`EXTERNAL_LIBRARIES.md`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/EXTERNAL_LIBRARIES.md) | 외부 심볼 색인 | C++17 표준 헤더 110종·libc++·POSIX·GoogleTest 3,686개 심볼의 로컬 SDK 파일·줄번호 링크 보관 | `generate_external_libs_index.py` 생성물 | 개발자·에이전트 소스 역추적 참조 |
| [`README.md`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/README.md) · [`PRACTICE_GUIDE.md`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/PRACTICE_GUIDE.md) · [`PROJECT_STRUCTURE.md`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/PROJECT_STRUCTURE.md) | 저장소 가이드·설계서 | 퀵스타트, 5단계 폐쇄 루프 실습법, 5대 아키텍처 원칙 명세 | 학습자·에이전트 열람 | 워크플로·구조 이해 |
| [`LICENSE`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/LICENSE) | 라이선스 전문 | GNU AGPL-3.0 전문 명시 | 법적 고지 참조 | 라이선스 준수 기준 |
| [`tips/snippets.md`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/tips/snippets.md) | 스니펫 대시보드 | `snippets.py --export`로 추출된 C++ 스니펫 코드와 검증 상태(`VERIFIED`/`PENDING_REVIEW`/`OUTDATED`) 표시 | `snippets.py` 실행 | 마크다운 스니펫 색인 |
| [`tips/snippets_registry.json`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/tips/snippets_registry.json) | 스니펫 검증 Record | 스니펫 키별 `code_sha256`, `verified_sha256`, `reviewer`, `verified_at`, `status` JSON 저장 | `snippets.py --verify` / `--export` | 무결성 해시 비교 기준 |
| [`tips/string_split_해설.md`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/tips/string_split_해설.md) | 알고리즘 팁 노트 | C++ `std::string` split 구현 방식 및 코딩테스트 실전 주의점 해설 | 학습자 열람 | 패턴 참조 |
| [`tips/posts/2026-10-24-split.md`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/tips/posts/2026-10-24-split.md) | 블로그 발행 포스트 | `snippets.py --export-blog`가 생성한 GitHub Pages/Jekyll 호환 독립 포스트 | `tips/snippets_registry.json` + 원본 코드 | 블로그 게시용 마크다운 |
| [`external_libs/README.md`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/external_libs/README.md) *(UN)* | 외부 링크 디렉터리 안내 | 로컬 SDK·오픈소스 심볼릭 링크 생성 위치 설명 | `generate_external_libs_index.py` | 로컬 소스 탐색 보조 |

##### (2) `scripts/` 전체 개별 파일 (Git 추적 41개 + 로컬 3개 = 44개 전수)

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`scripts/run.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/run.sh) | 초고속 단일 실행기 | CMake 재구성 없이 `cxx_wrapper.sh` + `clang++/g++`로 `main.cpp` 단일 파일을 0.1초 컴파일 후 실행 | `<실습_폴더_또는_main.cpp> [인자]` | 바이너리 실행 stdout/stderr 및 종료코드 |
| [`scripts/test.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/test.sh) | 초고속 GTest 채점기 | 사전 빌드된 `libgtest_main.a` 직접 링크 Fast-path 또는 CMake 타깃 빌드로 `test.cpp` 실행 | `<실습_폴더_경로>` | GoogleTest 통과/실패 리포트 및 종료코드 |
| [`scripts/build_all.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/build_all.sh) | 전 타깃 CMake 빌드기 | `cmake -S . -B cmake-build-practice` 구성 후 모든 `main.cpp`·`test.cpp` 타깃 일괄 빌드 | `CMakeLists.txt`, `practice/**` | `cmake-build-practice/` 빌드 산출물 및 컴파일 성공/실패 |
| [`scripts/cxx_wrapper.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/cxx_wrapper.sh) | 투명 컴파일러 인터셉터 | 컴파일 대상 소스에서 `@snippet(...)` / `[[snippet]]` 태그를 동일 길이 공백으로 치환한 임시 파일로 컴파일러 호출 | `<compiler> <flags...> <src.cpp>` | 컴파일러 진단(줄번호 유지) 및 `.o`/실행파일 |
| [`scripts/linux_run.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/linux_run.sh) | 리눅스 트랙 실행 래퍼 | macOS 환경에서 Linux 전용 시스템콜/셸 예제를 로컬 또는 Linux Docker 컨테이너로 라우팅해 빌드·실행 | `practice/linux/<트랙>/<장>/<절>` | 리눅스 바이너리/셸 실행 출력 |
| [`scripts/man.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/man.sh) | 오프라인 man7 뷰어 | `contents/linux/01_tlpi_system_programming/man-pages/`에서 함수명·섹션 번호로 매뉴얼 파일 검색·표시 | `<시스템콜/함수명> [섹션 2\|3\|7]` | 터미널 페이저(`man`/`groff`) 출력 |
| [`scripts/help.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/help.sh) | CLI 치트시트 출력기 | `run.sh`, `test.sh`, `locate.sh`, `snippets.sh`, `man.sh`, `reset.sh` 사용 예제를 화면 출력 | 없음 | 터미널 도움말 텍스트 |
| [`scripts/locate.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/locate.sh) | 위치 추적 셸 진입점 | 시스템 `python3`로 `scripts/locate.py`에 인자를 그대로 전달 | `[경로\|키워드\|--tree\|--json]` | `locate.py` 출력 전달 |
| [`scripts/locate.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/locate.py) | 위치 색인 네비게이터 | 실습 경로·README 메타·트랙 매핑을 파싱해 도서·장·절·페이지 카드 박스·목차 트리·JSON 출력 (`clean_frontmatter` 포함) | 파일 경로 또는 검색 키워드, `--tree`, `--json` | 카드 박스 / 트리 / JSON stdout |
| [`scripts/reset.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/reset.sh) | 카타 초기화 도구 | 실습 폴더의 `.skeleton/main.*`·`.skeleton/test.*`를 작업 디렉터리로 덮어써 초기 스켈레톤 복원 | `<실습_폴더_경로>` | 초기화된 `main.*`, `test.*` |
| [`scripts/snippets.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/snippets.sh) | 스니펫 검색 진입점 | `doctree` 바이너리가 있으면 `doctree snippet`에 위임, 없으면 `grep` 폴백 실행 | `[키워드\|옵션]` | 스니펫 목록/상태 stdout |
| [`scripts/snippets.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/snippets.py) | 스니펫 관리자 (1,263L) | `practice/` 내 `@snippet`/`[[snippet]]` 함수·클래스를 파싱·해싱해 검색, 사람 검증(`--verify`), 마크다운/블로그 내보내기 수행 | `practice/**`, `tips/snippets_registry.json`, CLI 플래그 | `tips/snippets.md`, `tips/snippets_registry.json`, `tips/posts/*.md` |
| [`scripts/sync_all.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/sync_all.sh) | 마스터 동기화 파이프라인 | `apply_file_frontmatter.py` 등 프론트매터·색인 갱신 단계를 멱등하게 일괄 실행 | `practice/**` | 갱신된 헤더·색인 및 요약 로그 |
| [`scripts/_init_paths.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/_init_paths.py) | 임포트 경로 부트스트랩 | 저장소 루트와 `content_data/`를 `sys.path[0]`에 삽입 | 생성기 스크립트 `import _init_paths` | `content*_data` 모듈 임포트 가능 상태 |
| [`scripts/header_keep.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/header_keep.py) | 헤더 보존 도우미 | 파일 덮어쓰기 전 기존 최상단 `source-header` YAML 블록을 추출해 새 내용 앞에 무손실 재부착(`keep_header`) | 기존 파일 경로, 새 문자열 내용 | 헤더가 보존된 최종 파일 텍스트 |
| [`scripts/apply_file_frontmatter.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/apply_file_frontmatter.py) | 프론트매터 정규화기 | `practice/` 말단 파일(C/C++, Sh, Py, Md)의 구 `@file/@path/@book` 배너 제거 후 표준 `source-header` 멱등 주입 | `practice/**` | 정규화된 헤더를 가진 소스/문서 파일 |
| [`scripts/audit_and_verify_all.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/audit_and_verify_all.py) | 전 트랙 감사·검증기 | 전 도서·트랙의 필수 파일 존재 감사 + `main.cpp` 병렬 컴파일·실행 검증 | `practice/**`, 워커 수 옵션 | 트랙별 통과/실패 집계표 및 종료코드 |
| [`scripts/validate_content_data.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/validate_content_data.py) | 데이터 스키마 검증기 | `content_data/`의 `ITEMS` 필수 필드(`section_dir`, `num`, `slug`, `title`, `page`, `concept`, `target_code`) 검사 + `--compile` 시 C++ 구문 컴파일 검증 | `[도서명]`, `--compile`, `content_data/**` | 위반 리포트 및 종료코드(0/1) |
| [`scripts/new_content.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/new_content.py) | 신규 도서 스캐폴더 | 새 도서용 `content_data/<pkg>/` 표준 스키마 패키지 생성 후 `validate_content_data.py` 즉시 실행 | 도서 ID·슬러그·메타 CLI 인자 | `content_data/<pkg>/__init__.py` 등 템플릿 + 검증 결과 |
| [`scripts/generate_external_libs_index.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/generate_external_libs_index.py) | 외부 심볼 색인 생성기 | 로컬 macOS SDK·libc++·POSIX·GoogleTest 헤더를 파싱해 심볼 정의 줄번호 추출 및 `external_libs/` 심볼릭 링크 구성 | 시스템 SDK 헤더, `.opensource/googletest` | `EXTERNAL_LIBRARIES.md` (3,686 심볼), `external_libs/` |
| `scripts/ocr_pdf.swift` *(이후 [`doctree/src/doctree/pipeline/ocr_pdf.swift`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/pipeline/ocr_pdf.swift)로 통합 이관)* | macOS Vision OCR 도구 | PDFKit으로 각 페이지를 래스터화하고 Apple Vision(`VNRecognizeTextRequest`, ko/en)으로 고속 텍스트 추출 | `<pdf_path> <out_dir> [start_p] [end_p]` | `<out_dir>/page_%04d.ocr.txt` |
| [`scripts/generate_content_01.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/generate_content_01.py) ~ [`06.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/generate_content_06.py) *(6개)* | C/C++ 1~6권 생성기 | `content01_data`~`content06_data`의 `ITEMS`를 읽어 `practice/c-and-cpp/01_c_300`~`06_algo_generic`의 `README.md`·`main.cpp`·`test.cpp` 생성 및 선택적 컴파일 검증 | `content_data/content0{1..6}_data/*.py`, CLI 옵션 | `practice/c-and-cpp/0{1..6}_*/<장>/<절>/*` |
| [`scripts/generate_content_07.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/generate_content_07.py) · [`08.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/generate_content_08.py) · [`generate_linux_cli.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/generate_linux_cli.py) · [`generate_linux_tlpi.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/generate_linux_tlpi.py) *(4개)* | 구(`stone/`) 경로 생성기 | 리팩터링 전 `stone/` 경로를 대상으로 하던 초기 생성기 버전 (하위 호환·이력 보관) | `content_data/{content07,content08,linux}_data/*.py` | 구 `stone/` 계층 스캐폴드 |
| [`scripts/generate_content_07_full.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/generate_content_07_full.py) | Extreme C 전수 생성기 | Extreme C 23장 및 원서 C 공식 예제까지 `practice/c-and-cpp/07_extreme_c/`로 123카타 전수 생성 | `content_data/content07_data/*.py` + 공식 C 소스 | `practice/c-and-cpp/07_extreme_c/**` (1,287파일) |
| [`scripts/generate_content_08_full.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/generate_content_08_full.py) | Prof C++ 전수 생성기 | Professional C++ 6th 34장 공식 예제·연습문제 499카타를 `practice/c-and-cpp/08_prof_cpp/`로 생성 | `content_data/content08_data/*.py` + 공식 예제 | `practice/c-and-cpp/08_prof_cpp/**` (4,252파일) |
| [`scripts/generate_linux_tlpi_full.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/generate_linux_tlpi_full.py) | TLPI 68장 전수 생성기 | TLPI 1·2권 68장(공식 예제+연습문제 510카타)을 `practice/linux/01_tlpi_system_programming/`으로 생성 | `content_data/linux_data/tlpi_*.py`, `contents/linux/.../tlpi-dist/` | `practice/linux/01_tlpi_system_programming/**` (3,125파일) |
| [`scripts/generate_linux_cli_full.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/generate_linux_cli_full.py) | Linux CLI 24장 전수 생성기 | Efficient/Adventures Linux CLI 24장 46카타(`main.cpp`+`script.sh`+`test.cpp`) 생성 | `content_data/linux_data/cli_*.py` | `practice/linux/02_cli_and_shell_automation/**` (347파일) |
| [`scripts/generate_bpf_full.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/generate_bpf_full.py) | BPF 트랙 전수 생성기 | BPF 성능 분석 도구 18장 26카타 생성 | `content_data/bpf_data/*.py` | `practice/linux/03_bpf_performance_tools/**` (157파일) |
| [`scripts/generate_arm_kernel_full.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/generate_arm_kernel_full.py) | ARM 커널 전수 생성기 | 코드로 알아보는 ARM 리눅스 커널 9장 16카타 생성 | `content_data/arm_kernel_data/*.py` | `practice/linux/04_arm_kernel/**` (97파일) |
| [`scripts/generate_jongmanbook_full.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/generate_jongmanbook_full.py) | 종만북 32장 전수 생성기 | 종만북 32장 94문제 + 알고스팟 공식 소스·`Makefile`·`.in`/`.out`/`inp` 테스트베드 생성 | 종만북 메타데이터 + 공식 소스/입출력 | `practice/jongmanbook/**` (1,007파일) |
| [`scripts/generate_knuth.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/generate_knuth.py) | Knuth TAOCP 4A 생성기 | TAOCP Vol 4A 7.1·7.2절 조합 알고리즘 13카타 및 타 트랙 교차 참조 생성 | 내장 13개 조합 알고리즘 명세 | `practice/knuth/**` (79파일) |
| [`scripts/generate_practice-01.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/generate_practice-01.py) ~ [`03.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/generate_practice-03.py) *(UN, 3개)* | 큰돌 강의 교안 생성기 | 01 문법/STL(182), 02 알고리즘 개념(67), 03 실전 문제풀이(160) 타이핑 스켈레톤 생성 *(교안 원문 포함으로 gitignore)* | 내장 교안 절/문제 데이터 | `practice/stone-lecture/{01,02,03}_*/**` (2,498파일) |
| [`scripts/test_apply_file_frontmatter.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/test_apply_file_frontmatter.py) | 프론트매터 단위 테스트 | `apply_file_frontmatter.py`의 옛 배너 제거·`source-header` 변환·멱등성·린트 통과 검증 (`unittest`) | 임시 파일 픽스처 | 테스트 통과/실패 결과 |
| [`scripts/test_header_keep.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/test_header_keep.py) | 헤더 보존 단위 테스트 | `header_keep.keep_header`의 바이트 단위 보존·멱등성 및 `locate.clean_frontmatter` 검증 (`unittest`) | 임시 마크다운/코드 픽스처 | 테스트 통과/실패 결과 |

##### (3) 로컬 대량 말단 파일 유형별 역할·동작·입출력

| 경로 패턴 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| `practice/<트랙>/<도서>/<장>/<절>/main.cpp` | 학습자 타이핑 구현 파일 | 학습자가 README 목표를 보고 직접 타이핑; `run.sh` 또는 CMake 타깃으로 컴파일·실행 | stdin / 인자 | 콘솔 stdout / 종료코드 |
| `practice/<트랙>/<도서>/<장>/<절>/test.cpp` | GoogleTest 단위 테스트 | `TEST(...)` 매크로로 구현 동작·경계값 검증; `test.sh` 또는 `ctest`로 실행 | `main.cpp` 또는 독립 테스트 대상 | GTest PASS/FAIL 리포트 |
| `practice/<트랙>/<도서>/<장>/<절>/README.md` | 항목별 학습 가이드 | 책 출처·페이지·핵심 개념·목표 코드·실행 명령 제공 (`locate.py` 파싱 소스) | `generate_*.py` 출력 | 학습자 안내 및 `locate.py` 색인 |
| `practice/<트랙>/<도서>/<장>/<절>/PITFALLS.md` | 함정·경계조건 체크리스트 | 오답 패턴·UB(Undefined Behavior)·메모리/성능 함정 정리 | `doctree practice` 또는 생성기 | 디버깅·복습 체크리스트 |
| `practice/**/.skeleton/{main.cpp,test.cpp}` | 초기 스켈레톤 백업 | `reset.sh` 실행 시 학습자 수정본을 초기 상태로 되돌리는 원본 사본 | 생성기 초기 출력 | `reset.sh` 복원 소스 |
| `practice/jongmanbook/**/{Makefile,inp,*.in,*.out,*.cpp}` | 알고스팟 문제 테스트베드 | 종만북 원서 공식 풀이 코드와 입출력 케이스 파일 제공 | `make` / `run.sh` | 공식 정답 대조 결과 |
| `practice/linux/02_cli_and_shell_automation/**/script.sh` | 리눅스 CLI 셸 실습 파일 | 파이프라인·필터·프로세스 자동화 셸 스크립트 실습 | `linux_run.sh` / bash | 셸 명령 실행 출력 |
| `contents/.ocr-cache/<도서>/page_%04d.ocr.txt` | 페이지별 OCR 텍스트 캐시 | `ocr_pdf.swift`가 추출한 원서 페이지 텍스트(총 5,559쪽) | `contents/**/*.pdf` | 목차·예제 추출 입력 |
| `content_data/<pkg>/*.py` | 선언적 도서 `ITEMS` 데이터 | 장/절/번호/페이지/개념/`target_code` 딕셔너리 리스트 정의 | 수작업/OCR 정제 | `generate_*.py` · `validate_content_data.py` 입력 |

#### 1.4 트랙·도서 전수 목록 및 카타/파일 분포 (`practice/`)

| 트랙 | 도서/하위 디렉터리 | 카타 수 (`.skeleton` 제외) | 디스크 파일 수 | CMake 타깃 접두사 |
| :--- | :--- | --: | --: | :--- |
| **큰돌 강의** (`stone-lecture`) | `01_문법_STL` | 182 | 1,106 | `stone_lec01` |
| **큰돌 강의** (`stone-lecture`) | `02_알고리즘_개념` | 67 | 424 | `stone_lec02` |
| **큰돌 강의** (`stone-lecture`) | `03_실전_문제풀이` | 160 | 968 | `stone_lec03` |
| **C/C++ 8대 명저** (`c-and-cpp`) | `01_c_300` (초보자를 위한 C언어 300제) | 315 | 1,897 | `book01` |
| **C/C++ 8대 명저** (`c-and-cpp`) | `02_c_100` (실무자를 위한 C언어 100제) | 100 | 606 | `book02` |
| **C/C++ 8대 명저** (`c-and-cpp`) | `03_tour_of_cpp` (A Tour of C++ 3rd) | 113 | 695 | `book03` |
| **C/C++ 8대 명저** (`c-and-cpp`) | `04_cpp_stl` (C++ STL 프로그래밍) | 100 | 611 | `book04` |
| **C/C++ 8대 명저** (`c-and-cpp`) | `05_high_perf_cpp` (고성능을 위한 C++) | 80 | 492 | `book05` |
| **C/C++ 8대 명저** (`c-and-cpp`) | `06_algo_generic` (알고리즘 산책) | 104 | 640 | `book06` |
| **C/C++ 8대 명저** (`c-and-cpp`) | `07_extreme_c` (Extreme C) | 123 | 1,287 | `book07` |
| **C/C++ 8대 명저** (`c-and-cpp`) | `08_prof_cpp` (Professional C++ 6th) | 499 | 4,252 | `book08` |
| **Linux** (`linux`) | `01_tlpi_system_programming` (TLPI 1·2권) | 510 | 3,125 | `linux_tlpi` |
| **Linux** (`linux`) | `02_cli_and_shell_automation` (Linux CLI 2권) | 46 | 347 | `linux_cli` |
| **Linux** (`linux`) | `03_bpf_performance_tools` (BPF 성능 분석 도구) | 26 | 157 | *(직접 실행)* |
| **Linux** (`linux`) | `04_arm_kernel` (코드로 알아보는 ARM 리눅스 커널) | 16 | 97 | *(직접 실행)* |
| **알고리즘 고전** | `jongmanbook` (종만북 1·2권, 32장) | 94 | 1,007 | `jongman` |
| **알고리즘 고전** | `knuth` (TAOCP Vol 4A 7.1~7.2) | 13 | 79 | `knuth` |
| **상위 미러** | `BPF-tooling` · `arm-with-code` | 26 + 16 | 157 + 97 | `linux/03`, `04`와 동일 |
| **합계** | **17개 디렉터리 (미러 2 포함)** | **2,590 *(순수 2,548)*** | **17,790** | — |

---

### 2. [`handcrafted-python`](file:///Users/coralstay/githubs/freeride/handcrafted-python)

#### 2.1 개요 및 Git 추적 vs 로컬 파일 분포

- **원격 저장소**: `git@github.com:coralstay/handcrafted-python.git` (`main` @ `691f561`, `2026-11-18`)
- **현재 워킹 트리 상태 (Dirty 11건)**: `doctree` 파이프라인 공통화 리팩터링이 진행 중임.
  - 수정(`M`, 8개): `scripts/handcrafted/{catalog,ingest,loader,schema,structurer,two_stage_vlm,verify_rules,vlm_prompts}.py` (`doctree.pipeline.*` 위임 어댑터화)
  - 삭제(`D`, 2개): `scripts/ocr_pdf`, `scripts/ocr_pdf.swift` (`doctree`로 이관)
  - 미추적(`??`, 1개): `.doctree-track.yaml`
- **302,574개 디스크 파일의 실제 정체**: 단순 도서 파일이 아니라 **① 13권 원서 PDF의 2단 VLM 전사 아티팩트(7,344쪽 × 4종 = 29,232+)** + **② 15권 18,179개 문항의 섹션 IR(`.txt`) 및 바이트코드 캐시(36,421)** + **③ 문항별 1:1 생성기 스크립트(18,179)** + **④ 생성된 18,179개 카타(163,906)** + <strong>⑤ `.venv`(33,071) & `.ruff_cache`(18,773)</strong>가 합쳐진 대규모 로컬 파이프라인 결과물입니다.

| 구분 | 최상위 경로 | Git 추적 파일 | 디스크 총 파일 | 실측 구성 |
| :--- | :--- | --: | --: | :--- |
| **① Git 추적** | `(root)` | 6 | 9 | 추적 6 + 로컬 `.doctree-track.yaml`, `.env`, `audit_report.txt` |
| **① Git 추적** | `scripts/` | 100 | 18,314 | 추적: 최상위 CLI 20 + `handcrafted/` 39 + `tests/` 2 + 자체 집필 2트랙 39; 로컬: 13권 개별 생성기 18,140 + `.build`/`.egg-info`/`__pycache__` |
| **① Git 추적** | `practice/` | 156 | 163,906 | 추적: 자체 집필 2트랙(72+84=156); 로컬: OCR 13권 18,140카타 + `README.md`/`.skeleton/`/`__pycache__` |
| **① Git 추적** | `sample/` | 76 | 2,808 | 추적: 9개 라운드 리포트/매니페스트/결과 JSON + `FINAL_EXPERIMENT_REPORT.md` 2종; 로컬: 라운드별 `pages/` PNG/PDF/중간산출물 |
| **① Git 추적** | `tips/` | 2 | 2 | `snippets.md`, `snippets_registry.json` |
| **② 로컬 전용** | `content_data/` | 0 | 36,421 | 15권 섹션 IR `.txt` **18,179** + 도서 `.py` 15 + `__pycache__/*.pyc` **18,227** |
| **② 로컬 전용** | `contents/` | 0 | 29,265 | PDF 13 + `.ocr.txt` 7,344 + `.vlm.txt` 7,344 + `.md` 7,344 + `.eval.json` 7,200 + CPython/PyTorch/NumPy C헤더 19 + `_audit_20_passes_report.json` 1 |
| **② 로컬 전용** | `.venv/` · `.ruff_cache/` · `.pytest_cache/` | 0 | 51,849 | `.venv/` 33,071 + `.ruff_cache/` 18,773 + `.pytest_cache/` 5 |
| **합계** | — | **340** | **302,574** | `.git/` 제외 실측치 |

#### 2.2 최하단 말단 파일 포함 `tree` 구조

```text
handcrafted-python/                                # [Git 추적 340개 | 디스크 302,574개]
├── .doctree-track.yaml                            # [UN] doctree 트랙 매니페스트(schema v1, runner/gitignore 규약)
├── .env                                           # [UN] Gemini/vLLM API 키 등 로컬 환경변수
├── .gitignore                                     # [TR] 상용 원서 13권 제외 · 자체 집필 *-핸드크래프티드만 허용
├── LICENSE                                        # [TR] AGPL-3.0 전문
├── README.md                                      # [TR] 전체 파이프라인·SOTA 검증 방법론·CLI 가이드 (193 KB)
├── audit_report.txt                               # [UN] 15권 18,179항목 전수 감사 성적표 (전 항목 0오류)
├── pyproject.toml                                 # [TR] setuptools 패키지 · hc 엔트리포인트 · pytest/ruff 설정
├── uv.lock                                        # [TR] uv 의존성 잠금 파일 (785 KB)
├── 실험방법참고.md                                  # [TR] CVPR/ACL/SOTA 82편 논문 ↔ 코드 3중 추적 매핑서 (77 KB)
├── .venv/ · .ruff_cache/ · .pytest_cache/         # [UN] 가상환경(33,071) · 린트캐시(18,773) · pytest캐시(5)
├── tips/                                          # [TR] 스니펫 레지스트리 (2파일)
│   ├── snippets.md                                # [TR] 스니펫 목록 문서
│   └── snippets_registry.json                     # [TR] 스니펫 해시 레지스트리
├── scripts/                                       # [TR 100 + UN 18,214 = 18,314파일]
│   ├── hc                                         # [TR] 통합 CLI 셸 진입점 (`handcrafted.cli:main`)
│   ├── apply_file_frontmatter.py                  # [TR] 프론트매터 배너 동기화 CLI 래퍼
│   ├── audit_and_verify_all.py                    # [TR] practice/ 전수 감사·ruff·pytest CLI 래퍼
│   ├── generate.py                                # [TR] 실습 패키지 생성 CLI 래퍼 (`generate_all.py`와 동형)
│   ├── generate_all.py                            # [TR] 전 도서 실습 패키지 및 개별 scripts 생성 CLI 래퍼
│   ├── generate_external_libs_index.py            # [TR] import 모듈 소스 색인 CLI 래퍼
│   ├── help.py                                    # [TR] `hc help` 치트시트 래퍼
│   ├── locate.py                                  # [TR] `hc locate` 위치 색인·검색 래퍼
│   ├── new_content.py                             # [TR] `hc new` 신규 도서/예제 스캐폴딩 래퍼
│   ├── ocr.py                                     # [TR] PDF OCR·VLM·검색·내보내기·목차 전용 CLI
│   ├── ocr_pdf · ocr_pdf.swift                    # [TR→D] 워킹트리에서 삭제됨(doctree로 이관)
│   ├── reset.py                                   # [TR] `hc reset` .skeleton 복원 래퍼
│   ├── run.py                                     # [TR] `hc run` 단일 main.py 실행 래퍼
│   ├── sample.py.legacy                           # [TR] 구형 단일패스 표본 실험 CLI (비활성 보관)
│   ├── sample_render.swift                        # [TR] PDFKit+CoreGraphics 표본 페이지 PDF/PNG 일괄 렌더러
│   ├── snippets.py                                # [TR] `hc snippets` doctree 스니펫 연동 래퍼
│   ├── sync_all.py                                # [TR] 5단계 파이프라인 원자적·멱등 동기화 (`hc sync`)
│   ├── test.py                                    # [TR] `hc test` pytest 실행 래퍼
│   ├── validate_content_data.py                   # [TR] `content_data` 스키마·실행 검증 CLI 래퍼
│   ├── handcrafted/                               # [TR 39개 전체 모듈 | 5개 도메인 계층 + legacy 4종]
│   │   ├── __init__.py                            # [TR] 5계층 패키지 구조 문서화 표지
│   │   ├── __main__.py                            # [TR] `python3 -m handcrafted` 진입점
│   │   ├── paths.py                               # [TR] [계층1] 프로젝트 루트 Layout 및 표준 경로 해석
│   │   ├── atomic.py                              # [TR] [계층1] 표준 종료코드(0/1/2/3/130) · tmp+fsync+replace 원자 쓰기
│   │   ├── ingest.py                              # [TR,M] [계층2] Vision OCR·노이즈 정제·검색 어댑터(`doctree` 위임)
│   │   ├── vlm_prompts.py                         # [TR,M] [계층2] VLM 프롬프트·OCR 불일치 구간 추출(`doctree` 위임)
│   │   ├── vlm.py                                 # [TR] [계층2] Gemini/vLLM HTTP·지수백오프·Logprobs 클라이언트
│   │   ├── vlm_pipeline.py                        # [TR] [계층2] 프로덕션 2단 전사·9규칙·자기교정·격리 파이프라인
│   │   ├── benchmark.py                           # [TR] [계층3] CVPR/ICDAR 문서 채점(CER, NED, BLEU-4, TEDS, GriTS)
│   │   ├── verify_rules.py                        # [TR,M] [계층3] 9대 무인 자동 판정 규칙(R1~R9, DePlot RNSS) 어댑터
│   │   ├── stats.py                               # [TR] [계층3] 집단순차검정·마팅게일 CS·PPI++·복합표본 추론(무의존)
│   │   ├── sampling.py                            # [TR] [계층3] 층화 비례배분·SHA-256 결정론적 순열 비복원 표본추출
│   │   ├── copyrisk.py                            # [TR] [계층3] 5대 합성 오류 주입·모달리티 충돌(Copy-Risk) 측정
│   │   ├── evaluate.py                            # [TR] [계층3] GT 대비 다중 엔진 통계 집계 및 보고서 렌더러
│   │   ├── two_stage_vlm.py                       # [TR,M] [계층4] Stage 1-B(.vlm.txt)→Stage 2(.md) 단일페이지 오케스트레이터
│   │   ├── exp_two_stage.py                       # [TR] [계층4] 2단 분리 대응표본 실험기(run|score) · 최종보고서 생성
│   │   ├── exp_round0.py.legacy                   # [TR] [계층4-비활성] 구 0라운드 Copy-Risk 파일럿 실험기
│   │   ├── exp_round0_flash.py.legacy             # [TR] [계층4-비활성] 구 0라운드 Flash 전용 복사본
│   │   ├── exp_round0_pro.py.legacy               # [TR] [계층4-비활성] 구 0라운드 Pro 전용 복사본
│   │   ├── exp_rounds.py.legacy                   # [TR] [계층4-비활성] 구 1~30라운드 집단순차 실험 오케스트레이터
│   │   ├── sample_cli.py.legacy                   # [TR] [계층4-비활성] 구 표본 실험 CLI 파서
│   │   ├── catalog.py                             # [TR,M] [계층5] contents·content_data·practice 도서 카탈로그 탐색
│   │   ├── loader.py                              # [TR,M] [계층5] `.txt` IR / 레거시 `.py` 동적 로더(`doctree` 위임)
│   │   ├── schema.py                              # [TR,M] [계층5] ITEMS 스키마 검증·정규화·구문 검사
│   │   ├── structurer.py                          # [TR,M] [계층5] Stage 3 문서 구조화 파서·R→Python 합성(`doctree` 위임)
│   │   ├── context_exercises.py                   # [TR] [계층5] 도서 문맥·수식·표 맞춤형 실습 코드 합성 라이브러리
│   │   ├── courseware_audit_20.py                 # [TR] [계층5] 전 도서(15권·18,179문항) 20회 맥락 정합성 감사·교정 엔진
│   │   ├── newbook.py                             # [TR] [계층5] 새 도서/예제 스캐폴더 + 24대 R→Python 결정론적 변환기
│   │   ├── masters.py                             # [TR] [계층5] 파이썬 대가·PEP 원문 링크 기반 맥락별 조언 매칭 엔진
│   │   ├── render.py                              # [TR] [계층5] README.md·main.py·test_main.py 마크다운/코드 렌더러
│   │   ├── generator.py                           # [TR] [계층5] practice/ 원자적 패키지 생성기(기존 학습자 코드 보존)
│   │   ├── frontmatter.py                         # [TR] [계층5] @file/@path/@book 배너 주입·정규화
│   │   ├── extlibs.py                             # [TR] [계층5] import 모듈 실제 소스 경로 역추적 → EXTERNAL_LIBRARIES.md
│   │   ├── runner.py                              # [TR] [계층5] main.py 실행·pytest 채점·.skeleton 복원 실행기
│   │   ├── locate.py                              # [TR] [계층5] 원천 ITEMS 기반 실습 위치 검색·목차 트리
│   │   ├── audit.py                               # [TR] [계층5] practice/ 구문·ruff·pytest 전수 감사 엔진
│   │   ├── docs.py                                # [TR] [계층5] 오프라인 pydoc 문서 조회(`hc doc`)
│   │   ├── doctree_bridge.py                      # [TR] [계층5] 외부 `doctree` CLI 호출 브리지(practice/snippet)
│   │   └── cli.py                                 # [TR] [계층5] 최상위 통합 `hc` 서브커맨드 라우터(19개 명령)
│   ├── tests/                                     # [TR] 패키지 단위·E2E 테스트 (2파일 + __pycache__)
│   │   ├── test_handcrafted.py                    # [TR] handcrafted 패키지 단위·통합 unittest (1,036L)
│   │   └── test_scenarios.py                      # [TR] 13대 실행 시나리오 E2E 검증 unittest (460L)
│   ├── CPython-앤-AI-툴콜링-핸드크래프티드/          # [TR] 자체 집필 트랙 개별 생성기 18개 (`*_NNN_01.py`)
│   ├── 파이토치-넘파이-판다스-사이킷런-핸드크래프티드/ # [TR] 자체 집필 트랙 개별 생성기 21개 (`*_NNN_01.py`)
│   └── <OCR 원서 13권 각 폴더>/                    # [UN] 문항별 1:1 개별 생성기 18,140개 (예: flunt-python_001_01.py)
├── sample/                                        # [TR 76 + UN 2,732 = 2,808파일] VLM 2단 대응표본 실험실
│   ├── FINAL_EXPERIMENT_REPORT.md                 # [TR] 100쪽(flash_round1~5) 2단 분리 대응표본 최종 성적표
│   ├── FINAL_EXPERIMENT_REPORT.md.legacy          # [TR] 구 단일패스 실험 보고서 보존본
│   ├── reports/{two_stage_eval_20p.json,two_stage_eval_100p.json}  # [TR] 20쪽·100쪽 2단 평가 집계 JSON
│   ├── flash_round1/ ~ flash_round5/              # [TR 각 8파일 + UN pages/ 360파일] 5라운드(각 20쪽, 총 100쪽)
│   │   ├── {manifest.json, report_B.md, report_ab.md, report_strict.md}  # [TR]
│   │   ├── {results_B.json, results_ab.json, results_strict.json, run_strict.json}  # [TR]
│   │   └── pages/F01-001_95가지-파이썬-알고리즘-인터뷰_p0082/             # [UN 대표 말단 18파일]
│   │       └── {page.pdf, page.png, ocr_vision.txt, hint_clean.txt, hint_corrupt.txt,
│   │            injections.json, diffs_B_clean.json, diffs_B_corrupt.json,
│   │            stage1b_clean.vlm.txt, stage1b_corrupt.vlm.txt, ...}
│   └── {round0/, pro_round0/, pro_round1/, pro_round2/}  # [TR 각 8파일 + UN pages/]
├── contents/                                      # [UN] 원서 PDF · 2단 전사 캐시 · 네이티브 C/C++ 헤더 (29,265파일)
│   ├── _audit_20_passes_report.json               # 20회 맥락 정합성 전수 감사 리포트
│   ├── CPython-앤-AI-툴콜링-핸드크래프티드/cpython_src/Include/{Python.h,object.h,...,cpython/*.h} (15파일)
│   ├── 파이토치-넘파이-판다스-사이킷런-핸드크래프티드/native_src/{numpy/ndarraytypes.h,torch/c10/core/{StorageImpl,TensorImpl}.h,torch/csrc/autograd/variable.h} (4파일)
│   └── flunt-python/                              # [대표 말단: 13권 공통 OCR/VLM 캐시 구조]
│       ├── flunt-python.pdf                       # 원서 PDF
│       └── .ocr/flunt-python/                     # 쪽별 4종 파일 × 페이지수 (총 4,235파일)
│           └── {page_0001.ocr.txt, page_0001.vlm.txt, page_0001.md, page_0001.eval.json, ...}
├── content_data/                                  # [UN] 15권 섹션 IR `.txt` 18,179 + `.py` 15 + `.pyc` 18,227 (36,421파일)
│   └── CPython-앤-AI-툴콜링-핸드크래프티드/         # [대표 말단]
│       ├── CPython-앤-AI-툴콜링-핸드크래프티드_010_01.txt  # 섹션형 IR 데이터 (18파일 + 메타)
│       └── __pycache__/*.cpython-313.pyc          # 바이트코드 캐시
└── practice/                                      # [TR 156 + UN 163,750 = 163,906파일 | 15권 18,179카타]
    ├── CPython-앤-AI-툴콜링-핸드크래프티드/          # [TR 72 + UN 79 = 151파일 | 6장 18카타]
    │   ├── README.md                              # [UN] 도서 목차
    │   └── 01_CPython_객체모델과_메모리/
    │       ├── README.md                          # [UN] 장 목차
    │       └── 001_pyobject_refcnt_and_type_pointer/
    │           ├── PITFALLS.md                    # [TR] 함정·경계조건
    │           ├── README.md                      # [UN] 학습 가이드 + 대가의 조언
    │           ├── main.py                        # [TR] 학습자 구현 파일
    │           ├── test.py                        # [TR] 호환 테스트 래퍼
    │           ├── test_main.py                   # [TR] pytest 단위 테스트
    │           ├── .skeleton/{main.py,test_main.py} # [UN] 초기 스켈레톤 사본
    │           └── __pycache__/                   # [UN] 실행 캐시
    ├── 파이토치-넘파이-판다스-사이킷런-핸드크래프티드/ # [TR 84 + UN 92 = 176파일 | 7장 21카타]
    └── <OCR 원서 13권 각 폴더>/                    # [UN] 18,140카타 (동일한 5파일 + .skeleton/ 구조)
```

#### 2.3 핵심·스크립트·`scripts/handcrafted/` 39개 모듈 전체 역할·동작·입출력 표

##### (1) 루트 설정·`tips/` 및 `scripts/` 최상위 CLI·테스트 파일 (29개)

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`pyproject.toml`](file:///Users/coralstay/githubs/freeride/handcrafted-python/pyproject.toml) | 패키지·도구 통합 명세 | `setuptools` 패키징(`scripts/handcrafted`), `hc = handcrafted.cli:main` 콘솔 스크립트, extras(`ocr`,`data`,`ml`,`web`,`dev`,`all`), `pytest`/`ruff` 설정 정의 | `uv sync` / `pip` / `pytest` / `ruff` | `.venv/` 설치 및 린트/테스트 규약 |
| [`uv.lock`](file:///Users/coralstay/githubs/freeride/handcrafted-python/uv.lock) | 의존성 잠금 파일 | 전이적 의존성 정확 버전·해시 고정 | `pyproject.toml` | 재현 가능한 `.venv/` 환경 |
| [`.doctree-track.yaml`](file:///Users/coralstay/githubs/freeride/handcrafted-python/.doctree-track.yaml) *(UN)* | `doctree` 트랙 선언 | 트랙 언어(`python`/`sql`), `cli_entrypoint(scripts/hc)`, gitignore 패턴, `compile_check`/`run`/`test` 커맨드 템플릿 선언 | `doctree` 오케스트레이터 | 트랙 통합 실행·검증 규칙 |
| [`.gitignore`](file:///Users/coralstay/githubs/freeride/handcrafted-python/.gitignore) | 저작권·캐시 제외 규칙 | `/contents/`, `/content_data/`, 상용 13권 `/practice/*/`·`/scripts/*/` 제외, `*-핸드크래프티드/`와 `scripts/{handcrafted,tests}/`만 예외 추적 | Git 워킹 트리 | 340파일 추적 유지 |
| [`.env`](file:///Users/coralstay/githubs/freeride/handcrafted-python/.env) *(UN)* | 로컬 API 시크릿 | Gemini/vLLM API 키 등 런타임 환경변수 보관 | `handcrafted.vlm` | 외부 VLM API 인증 |
| [`audit_report.txt`](file:///Users/coralstay/githubs/freeride/handcrafted-python/audit_report.txt) *(UN)* | 전수 감사 성적표 | `hc audit --report`가 저장한 15권 18,179항목 무결성 마크다운 표 (전 항목 0오류) | `audit.py` | 감사 증적 리포트 |
| [`README.md`](file:///Users/coralstay/githubs/freeride/handcrafted-python/README.md) · [`실험방법참고.md`](file:///Users/coralstay/githubs/freeride/handcrafted-python/실험방법참고.md) | 총괄 가이드 · 학술 추적서 | 파이프라인 설명, 11대 분야 82편 CVPR/ACL/통계 논문과 코드 라인 3중 추적 링크 제공 | 연구자·개발자 열람 | 이론·구현 추적 근거 |
| [`tips/snippets.md`](file:///Users/coralstay/githubs/freeride/handcrafted-python/tips/snippets.md) · [`tips/snippets_registry.json`](file:///Users/coralstay/githubs/freeride/handcrafted-python/tips/snippets_registry.json) | 스니펫 레지스트리 | `@snippet` 추출 스니펫 문서와 SHA-256 검증 상태 Record | `doctree snippet` / `hc snippets` | 스니펫 색인 및 상태 |
| [`scripts/hc`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/hc) | 최상위 통합 CLI 실행 파일 | `scripts/`를 `PYTHONPATH`에 추가하고 `handcrafted.cli:main` 실행 | `hc <subcommand> [args]` | 각 서브커맨드 결과 및 표준 종료코드 |
| [`scripts/apply_file_frontmatter.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/apply_file_frontmatter.py) | 프론트매터 CLI 래퍼 | `handcrafted.frontmatter.apply_all()` 호출 | 없음 (`--root`) | `practice/**/*.py,.md` 배너 정규화 |
| [`scripts/audit_and_verify_all.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/audit_and_verify_all.py) | 전수 감사 CLI 래퍼 | `handcrafted.audit` 호출해 4대 파일·구문·ruff·(선택)pytest 전수 검사 | `[도서명]`, `--run-tests`, `--report` | 감사 표 stdout / `audit_report.txt` |
| [`scripts/generate.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/generate.py) · [`scripts/generate_all.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/generate_all.py) | 실습 생성 CLI 래퍼 | `handcrafted.generator` 호출해 도서별 `practice/` 및 `scripts/<도서>/` 생성 *(두 파일 내용 동일)* | `[도서명]`, `--all`, `--force` | `practice/<도서>/**`, `scripts/<도서>/*.py` |
| [`scripts/generate_external_libs_index.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/generate_external_libs_index.py) | 외부 색인 CLI 래퍼 | `handcrafted.extlibs` 호출해 import 모듈 실제 소스 경로 수집 | `practice/**`, `content_data/**` | `EXTERNAL_LIBRARIES.md` |
| [`scripts/help.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/help.py) · [`locate.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/locate.py) · [`reset.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/reset.py) · [`run.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/run.py) · [`snippets.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/snippets.py) · [`test.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/test.py) *(6개)* | 얇은 `hc` 단축 래퍼 | 각각 `hc help/locate/reset/run/snippets/test`에 인자를 위임하는 15줄 실행 진입점 | 대상 경로/키워드/옵션 | 각 `handcrafted.*` 실행 결과 |
| [`scripts/new_content.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/new_content.py) | 신규 도서/예제 CLI 래퍼 | `handcrafted.newbook` 호출해 도서·페이지·줄 기반 `content_data`·`scripts` 스캐폴드 생성 | `<도서명> [페이지] [줄] [--title ...]` | `content_data/<도서>/*`, `scripts/<도서>/*` |
| [`scripts/ocr.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/ocr.py) | OCR/VLM 전용 CLI (207L) | `extract`, `vlm`, `search`, `status`, `export`, `toc` 6개 서브커맨드로 원서 OCR·VLM 전사 및 텍스트 검색 수행 | `<도서명>`, `--start`, `--end`, `--mode`, `--method` | `contents/<도서>/.ocr/**`, 검색 결과, 마크다운 내보내기 |
| [`scripts/sample_render.swift`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/sample_render.swift) | 표본 페이지 렌더러 | stdin의 `<pdf_path>\t<page>\t<out_dir>` 목록을 받아 PDFKit+CoreGraphics로 단일 페이지 PDF·PNG 렌더링 | stdin 탭 구분 페이지 목록 | `<out_dir>/page.pdf`, `<out_dir>/page.png` |
| [`scripts/sample.py.legacy`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/sample.py.legacy) | 구 표본 실험 CLI *(비활성)* | 구 단일패스 실험 진입점(`.legacy` 확장자로 오실행 차단) | *(비활성)* | 없음 |
| [`scripts/sync_all.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/sync_all.py) | 5단계 마스터 동기화 CLI | `hc sync` 호출: `[1/5] validate --run → [2/5] generate --all → [3/5] frontmatter → [4/5] extlibs → [5/5] audit --run-tests` | `--no-run`, `--no-tests`, `--no-doctree` | 동기화된 전 트랙 + 감사 결과 |
| [`scripts/validate_content_data.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/validate_content_data.py) | 데이터 검증 CLI 래퍼 | `handcrafted.schema`로 ITEMS 스키마 검증 및 `--run` 시 목표 코드 실행 대조 | `[도서명]`, `--run` | 검증 이슈 리포트 및 종료코드 |
| [`scripts/tests/test_handcrafted.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/tests/test_handcrafted.py) | 패키지 단위·통합 테스트 | `paths`, `catalog`, `schema`, `generator`, `runner`, `locate`, `audit` 등 핵심 모듈 전수 unittest (1,036L) | `python3 -m unittest discover -s scripts/tests` | 단위/통합 테스트 리포트 |
| [`scripts/tests/test_scenarios.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/tests/test_scenarios.py) | 13대 E2E 시나리오 테스트 | 정상·멱등성·사전조건·일시적오류·게이트격리·자기교정·학습자루프 13개 종단 시나리오 검증 (460L) | 가짜 라운드 픽스처 | E2E 검증 PASS/FAIL |

##### (2) `scripts/handcrafted/` 39개 전체 Python 모듈 개별 역할·동작·입출력 (5계층 전수)

| 계층 | 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 표지 | [`__init__.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/__init__.py) · [`__main__.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/__main__.py) | 패키지 명세 · 모듈 진입점 | 5계층 아키텍처 문서화 및 `python3 -m handcrafted` → `cli.main()` 실행 | CLI 인자 | `cli.main()` 종료코드 |
| **1. 인프라** | [`paths.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/paths.py) | 프로젝트 경로 해석기 | `Layout.resolve()`로 루트·`contents`·`content_data`·`practice`·`sample`·`.venv` 바이너리 경로 표준화 | 선택적 `--root` 경로 | `Layout` 데이터클래스 |
| **1. 인프라** | [`atomic.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/atomic.py) | 원자적 I/O · 종료코드 규약 | `EXIT_OK(0)`/`GATE_FAIL(1)`/`PRECONDITION(2)`/`TRANSIENT(3)`/`INTERRUPTED(130)` 정의, `.tmp`+`fsync`+`os.replace` 원자 쓰기 | 대상 `Path`, 텍스트/JSON 데이터 | 부분 쓰기 없는 안전한 파일 + 변경 여부 bool |
| **2. 수집·VLM** | [`ingest.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/ingest.py) *(M)* | OCR·정제·검색 어댑터 | `doctree.pipeline.vision_ocr` 위임: Vision OCR 호출, 워터마크·헤더 노이즈 제거, 도서별 원문/골드코드 검색 | PDF 경로, 도서명, 검색어 | `page_NNNN.ocr.txt`, `OcrSearchResult`, `OcrBookStatus` |
| **2. 수집·VLM** | [`vlm_prompts.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/vlm_prompts.py) *(M)* | VLM 프롬프트·대조 어댑터 | `doctree.pipeline.vlm_prompts` 위임: 방식 A/B/단독/자기교정 프롬프트 생성 및 VLM vs OCR 불일치 구간 토큰화 추출 | 1차 전사 마크다운, OCR 텍스트 | 프롬프트 문자열, 불일치 구간 목록 |
| **2. 수집·VLM** | [`vlm.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/vlm.py) | VLM API HTTP 클라이언트 | Google Gemini API 및 vLLM OpenAI 호환 API 호출, 지수 백오프(2s→4s→8s) 재시도, Logprobs/Perplexity 추출 및 오류 분류 | 프롬프트, 페이지 이미지(선택), 모델명, `.env` 키 | `VlmResult` / `ContrastiveResult` / `VlmTransientError` |
| **2. 수집·VLM** | [`vlm_pipeline.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/vlm_pipeline.py) | 프로덕션 2단 전사 파이프라인 | `hc vlm` 실행: `ocr.txt`→Stage 1-B(`.vlm.txt`)→Stage 2(`.md`)→9규칙 검증→1회 자기교정→불합격 격리(Quarantine) 및 시각 재참조 감사 로그 기록 | 도서 PDF/OCR, 페이지 범위, 모델·방식 옵션 | `page_NNNN.{vlm.txt,md,eval.json}`, `visual_consult_manifest` |
| **3. 검증·통계** | [`benchmark.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/benchmark.py) | SOTA 문서 파싱 채점기 (1,668L) | 후보 출력과 GT 마크다운을 텍스트·표·수식·코드·도해로 분해(`split_parts`)해 CER, NED, BLEU-4, Kuhn-Munkres 이분매칭, TEDS/GriTS 계산 | 후보 텍스트/MD, GT 마크다운 | `AutoPageVerdict` 및 요소별 정량 점수 dict |
| **3. 검증·통계** | [`verify_rules.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/verify_rules.py) *(M)* | 9대 무인 자동 판정 어댑터 | `doctree.pipeline.verify_rules` 위임: `R1_gold_text`~`R9_figure_schema`, Python/LaTeX 구문, DePlot RNSS/RMS, 읽기 순서, R→Python 정합성 검증 | 페이지 텍스트/MD, OCR/골드코드 | 규칙별 합격 여부·사유 및 종합 판정 |
| **3. 검증·통계** | [`stats.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/stats.py) | 무의존 SOTA 통계 엔진 (1,674L) | scipy 없이 표준 라이브러리만으로 표본크기, 정확이항·McNemar·Cochran 검정, Lan-DeMets O'Brien-Fleming 순차경계, 마팅게일 CS, PPI++, 복합표본 추론 계산 | 표본 비율·횟수·유의수준(`α=0.0005`) | 검정통계량, p-value, 신뢰구간/수열, 조기종료 판정 |
| **3. 검증·통계** | [`sampling.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/sampling.py) | 결정론적 표본 추출 엔진 (859L) | 13권 코퍼스 전수 조사, 해밀턴 최대 나머지 비례 배분, SHA-256 결정론적 순열, 라운드 간 비복원 추출 및 `manifest.json` 사전 등록 | `contents/` 13권 PDF, 시드, 표본 크기 | `sample/<round>/manifest.json`, `SamplePage` 목록 |
| **3. 검증·통계** | [`copyrisk.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/copyrisk.py) | 모달리티 충돌(Copy-Risk) 측정기 | 5대 합성 오류(한글 종성 변형 등) 주입, 실제 OCR 오타 탐지, 힌트형 vs 2단계 대조형(방식 B)의 베낌률(CR)·유효교정률(VGR)·외란율(EAR) 채점 | OCR 힌트 텍스트, VLM 전사 출력 | `injections.json`, CR/VGR/EAR 지표, 우승 방식 선정 |
| **3. 검증·통계** | [`evaluate.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/evaluate.py) | 다중 엔진 통계 리포터 | 사람 검증 GT 대비 여러 OCR/VLM 엔진의 채점 결과를 집계해 비교 표와 통계 검정 보고서 렌더링 | `sample/` 엔진별 출력·GT | `sample/reports/report.md`, `results.json` |
| **4. 실험** | [`two_stage_vlm.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/two_stage_vlm.py) *(M)* | 2단 분리 단일페이지 엔진 | `doctree.pipeline.two_stage_vlm` 위임: Stage 1-B 지각(Gate 1)→Stage 2 구조 조립(Gate 2 + Lexical Diff)→실패 원인 분류 시 1회 역추적(Escalation) | 페이지 PNG, `ocr.txt`, `Vlm` 클라이언트 | `.vlm.txt`, `.md`, `visual_consult_log`, `escalation_log` |
| **4. 실험** | [`exp_two_stage.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/exp_two_stage.py) | 대응표본 실험 오케스트레이터 | `hc sample run\|score` 실행: 동일 층화 표본(`flash_round1~5`, 100쪽)에 대해 2단 분리 파이프라인을 병렬 실행·채점하고 최종 보고서 작성 | `--rounds`, `--workers`, `sample/<round>/manifest.json` | `two_stage_eval_*.json`, `sample/FINAL_EXPERIMENT_REPORT.md` |
| **4. 실험(구)** | `exp_round0.py.legacy` · `exp_round0_flash.py.legacy` · `exp_round0_pro.py.legacy` · `exp_rounds.py.legacy` · `sample_cli.py.legacy` *(5개)* | 구 단일패스 실험 코드 *(비활성)* | 2단 분리 전환 이전의 0라운드 Copy-Risk·1~30라운드 집단순차 실험 및 CLI 구현 (`.legacy`로 영구 비활성화) | *(비활성)* | 이력 참조 전용 |
| **5. 실습생성** | [`catalog.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/catalog.py) *(M)* | 도서 카탈로그 탐색기 | `contents/<rel>/*.pdf ↔ content_data/<rel>/*.txt ↔ practice/<rel>/` 3대 경로를 `Book` 객체로 통합 매핑 | `Layout`, 도서 질의 문자열 | `list[Book]`, `Book` |
| **5. 실습생성** | [`loader.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/loader.py) *(M)* | 항목 IR/모듈 로더 | `doctree.pipeline.section_ir` 위임: 섹션형 `.txt` IR과 레거시 `.py`(`ITEMS`)를 통합 파싱·직렬화 | `content_data/<도서>/*.txt` 또는 `.py` | `list[dict]` 항목 데이터 |
| **5. 실습생성** | [`schema.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/schema.py) *(M)* | ITEMS 스키마 검증·정규화기 | 필수 필드(`section_dir`, `num`, `slug`, `title`, `target_code` 등) 검증, 슬러그 생성, Python AST 구문 검사 | raw item dict 목록 | `list[Item]`, `ValidationReport` |
| **5. 실습생성** | [`structurer.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/structurer.py) *(M)* | Stage 3 문서 구조화 파서 | `doctree.pipeline.book_structurer` 위임: 전사된 페이지(`.md`/`.vlm.txt`)를 장·절·문단으로 분할, 교차 페이지 문장 스티칭, 무손실 포함 감사, `.txt` IR 직렬화 | `contents/<도서>/.ocr/**` | `content_data/<도서>/*.txt`, `ContentInclusionReport` |
| **5. 실습생성** | [`context_exercises.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/context_exercises.py) | 문맥 맞춤형 실습 합성기 (1,286L) | 기계적 플레이스홀더를 제거하고 도서·수식·표·원문 코드 맥락에 맞는 실행 가능한 파이썬 실습 코드·테스트·함정 합성 | 페이지 문맥, 수식/마크다운 표, 도서 도메인 | `ContextualExerciseSpec`(코드·해설·테스트) |
| **5. 실습생성** | [`courseware_audit_20.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/courseware_audit_20.py) | 20회 맥락 정합성 감사·교정기 | 15권 18,179문항의 개수를 절대 보존하면서 원서 페이지 전후 맥락과 대조해 최대 20회 자동 감사·교정 | `contents/` 원문, `content_data/`, `practice/` | 교정된 문항 파일 + `contents/_audit_20_passes_report.json` |
| **5. 실습생성** | [`newbook.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/newbook.py) | 도서 스캐폴더 + R→Python 변환기 | `<도서명>_<페이지:3>_<줄:2>` 명명 규칙으로 데이터·생성기 템플릿 생성 + 24대 통계/ML R 코드를 결정론적 Python 코드로 변환 | 도서명, 페이지, 줄, (선택)원서 R 코드 | `content_data/<도서>/*`, `scripts/<도서>/*`, `RTranslationResult` |
| **5. 실습생성** | [`masters.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/masters.py) | 파이썬 대가 조언 레지스트리 | 항목의 개념·코드 키워드를 분석해 검증 가능한 원문 URL(PEP·공식문서·코어 개발자 발언) 기반 조언 자동 매칭 | `Item` 메타·코드 | `list[MasterAdvice]` (`README.md` 주입) |
| **5. 실습생성** | [`render.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/render.py) | 실습 파일 템플릿 렌더러 | `Item`과 `masters` 조언으로 `README.md`, `main.py` 스텁, `test_main.py` pytest 파일, 장/도서 목차 마크다운 생성 | `Book`, `Item`, `practice_rel` | 각 파일 렌더링 문자열 |
| **5. 실습생성** | [`generator.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/generator.py) | 원자적 실습 패키지 생성기 | `content_data`를 읽어 `practice/`에 4대 파일과 `scripts/<도서>/*.py` 생성; 기존 학습자 작성 `main.py`/`test_main.py`는 `--force` 없으면 보존 | `Layout`, `Book`, `--force`, `--no-doctree` | `practice/<도서>/**`, `scripts/<도서>/*.py`, `GenerateStats` |
| **5. 실습생성** | [`frontmatter.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/frontmatter.py) | 배너 프론트매터 정규화기 | `practice/` 전 `.py`·`.md` 상단에 `@file`/`@path`/`@book` 표준 배너 주입·정규화 | `Layout`, 파일 텍스트 | 정규화된 파일 및 `(updated, total)` 통계 |
| **5. 실습생성** | [`extlibs.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/extlibs.py) | 외부 라이브러리 소스 색인기 | `practice/**/*.py`·`content_data`의 AST import 모듈을 수집해 실제 로컬 `.venv`/표준라이브러리 파일 경로를 `EXTERNAL_LIBRARIES.md`로 생성 | `Layout`, AST import 목록 | `EXTERNAL_LIBRARIES.md` |
| **5. 실습생성** | [`runner.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/runner.py) | 실습 실행·채점·리셋 엔진 | 도서별 환경 확인 후 `main.py` 실행(`run`), `pytest` 단건/하위일괄 검증(`test`), `.skeleton/` 복원(`reset`) | `Layout`, 대상 경로, 실행 인자 | stdout/stderr 및 종료코드 |
| **5. 실습생성** | [`locate.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/locate.py) | 원천 데이터 기반 위치 색인기 | 경로·키워드로 카탈로그와 `content_data` ITEMS를 직접 조회해 정확한 도서·장·절·페이지 반환 | `Layout`, 경로 또는 키워드 | `Location` 카드 / 목차 트리 / JSON |
| **5. 실습생성** | [`audit.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/audit.py) | 전수 품질 감사 엔진 | 도서별로 `content_data` 대 `practice/` 누락·고아항목·구문오류·`ruff` 경고·(선택)`pytest` 실패를 전수 점검 | `Layout`, `Book`, `--run-tests` | `BookAudit` 집계표 |
| **5. 실습생성** | [`docs.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/docs.py) | 오프라인 파이썬 문서 뷰어 | 표준 `python3 -m pydoc <이름>` 및 `pydoc -k <키워드>` 래핑 | 모듈/심볼명 또는 `--list 키워드` | 오프라인 pydoc 출력 |
| **5. 실습생성** | [`doctree_bridge.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/doctree_bridge.py) | 외부 `doctree` CLI 브리지 | `doctree practice` 보강/점검(`PITFALLS.md`, `.skeleton/`) 및 `doctree snippet` 호출 래핑 | 대상 경로, snippet 인자 | `DoctreeResult`(returncode, stdout, stderr) |
| **5. 실습생성** | [`cli.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/cli.py) | 최상위 통합 CLI 라우터 (565L) | 19개 서브커맨드(`books`, `new`, `validate`, `generate`, `run`, `test`, `reset`, `locate`, `audit`, `frontmatter`, `sync`, `ocr`, `vlm`, `parse`, `sample`, `doc`, `extlibs`, `snippets`, `help`) 파싱·디스패치 | `argv`, `--root` | 하위 모듈 실행 및 표준 종료코드 반환 |

#### 2.4 15권 트랙 전수 목록 및 카타·데이터·전사 파일 분포

| 구분 | 도서 / 트랙 디렉터리 | Git 추적 | 카타 수 (`audit_report` 일치) | `practice/` 파일 | `content_data/` 파일 | `contents/` 파일 | `scripts/<도서>/` 파일 |
| :--- | :--- | :---: | --: | --: | --: | --: | --: |
| **자체 집필** | `CPython-앤-AI-툴콜링-핸드크래프티드` *(6장)* | **추적** (72+18) | **18** | 151 | 38 | 15 *(CPython `.h`)* | 18 |
| **자체 집필** | `파이토치-넘파이-판다스-사이킷런-핸드크래프티드` *(7장)* | **추적** (84+21) | **21** | 176 | 44 | 4 *(PyTorch/NumPy `.h`)* | 21 |
| **OCR 원서** | `ADP-필기-데이터-분석-전문가` | 로컬 | 3,032 | 27,321 | 6,066 | 4,369 | 3,032 |
| **OCR 원서** | `flunt-python` (전문가를 위한 파이썬) | 로컬 | 2,632 | 23,737 | 5,266 | 4,236 | 2,632 |
| **OCR 원서** | `95가지-파이썬-알고리즘-인터뷰` | 로컬 | 1,831 | 16,510 | 3,667 | 2,898 | 1,831 |
| **OCR 원서** | `파이썬-머신러닝-완벽가이드` | 로컬 | 1,648 | 14,838 | 3,302 | 2,579 | 1,648 |
| **OCR 원서** | `파이썬-한권으로-끝내기-ADP-빅분기-실기대비` | 로컬 | 1,287 | 11,596 | 2,576 | 2,030 | 1,287 |
| **OCR 원서** | `Deep-Learning-from-Scratch-3` | 로컬 | 1,234 | 11,168 | 2,470 | 2,200 | 1,234 |
| **OCR 원서** | `LLM을-활용한-실전-AI-애플리케이션-개발` | 로컬 | 1,222 | 11,022 | 2,451 | 2,207 | 1,222 |
| **OCR 원서** | `빅데이터분석기사-실기-파이썬` | 로컬 | 944 | 8,508 | 1,890 | 1,170 | 944 |
| **OCR 원서** | `쓰면서-익히는-알고리즘과-자료구조` | 로컬 | 944 | 8,508 | 1,890 | 1,546 | 944 |
| **OCR 원서** | `Doing-Data-Science` | 로컬 | 901 | 8,132 | 1,804 | 1,578 | 901 |
| **OCR 원서** | `통계와-머신러닝-파이썬-코드북` | 로컬 | 878 | 7,933 | 1,758 | 1,682 | 878 |
| **OCR 원서** | `초보자를-위한-파이썬-200제` | 로컬 | 817 | 7,365 | 1,640 | 1,508 | 817 |
| **OCR 원서** | `Deep-Learning-from-scratch` | 로컬 | 770 | 6,941 | 1,559 | 1,242 | 770 |
| **합계** | **15개 도서/트랙** | **2트랙 추적** | **18,179** | **163,906** | **36,421** | **29,264** *(+리포트1)* | **18,179** |

> [!NOTE]
> `handcrafted-python/contents/`의 일부 한글 디렉터리(`95가지-...`, `LLM을-...`, `초보자를-...`, `파이썬-머신러닝-...`)는 macOS 파일시스템 특성상 NFD(분해형)로 저장되어 있으며, `sampling.py` 및 `catalog.py` 내부에서 `_nfc()` 정규화로 안전하게 매칭합니다.

---

### 3. [`handcrafted-java`](file:///Users/coralstay/githubs/freeride/handcrafted-java)

#### 3.1 개요 및 실제 파일 분포 (깊이 제한 없는 전수 확인 결과)

- **원격 저장소**: `git@github.com:coralstay/handcrafted-java.git` (`main` @ `6277600`, `2026-11-12`, 워킹 트리 clean)
- **핵심 특이사항**:
  - 디스크 전체 파일이 단 <strong>105개(Git 추적 102개 + 로컬 미추적 3개)</strong>에 불과한 **초기 골격 + JLS 25 전 챕터 스텁 상태**입니다.
  - `contents/`와 `content_data/` 아래 5대 도메인 폴더(`interviews`, `java-core`, `java-web`, `kotlin`, `spring-jpa`) 및 `.opensource/Pro-Spring-7/`은 **모두 비어 있는 빈 디렉터리**입니다(JVM/Spring 도서 PDF·카타 미실체화).
  - 반면 `src/main/java/com/coralstay/jls/`와 `src/test/java/com/coralstay/jls/`에는 **Java Language Specification(JLS) 25의 Chapter 01 ~ Chapter 19 전체 19개 패키지**가 `*Demo.java` + `package-info.java` + `*DemoTest.java` + `package-info.java` 세트로 빠짐없이 배치되어 있으며, 테스트 메서드는 구현 대기(`@Disabled`) 스텁입니다.
  - `README.md`가 언급하는 `docs/java/jls-notes/` 및 `docs/jls-spec/` 디렉터리는 현재 저장소에 존재하지 않습니다.

| 구분 | 최상위 경로 | Git 추적 파일 | 디스크 총 파일 | 비고 |
| :--- | :--- | --: | --: | :--- |
| **① Git 추적** | `(root)` | 12 | 12 | Gradle Kotlin DSL, Wrapper, 가이드, `.tool-versions` |
| **① Git 추적** | `gradle/wrapper/` | 2 | 2 | `gradle-wrapper.jar`, `gradle-wrapper.properties` (9.6.0) |
| **① Git 추적** | `scripts/` | 6 | 6 | `doctree scaffold handcrafted` 표준 6종 셸 스크립트 |
| **① Git 추적** | `src/main/` · `src/test/` | 39 + 38 = 77 | 77 | `Main.java` + JLS Ch01~Ch19 데모(38) · 테스트(38) |
| **① Git 추적** | `tips/` | 2 | 2 | `snippets.md`, `snippets_registry.json` (`solveKata` 1건) |
| **①+② 혼합** | `practice/` | 3 | 6 | `01_starter/01_fundamentals/01_intro/`: 추적 3 + 로컬 `README.md`·`.skeleton/{main,test}.java` 3 |
| **② 로컬(빈 폴더)** | `contents/` · `content_data/` · `.opensource/` | 0 | 0 | 5대 도메인 빈 폴더 × 2 + `.opensource/Pro-Spring-7/` 빈 폴더 |
| **합계** | — | **102** | **105** | `.git/` 제외 100% 전수 실측치 |

#### 3.2 디스크 전체 105개 파일 + 빈 디렉터리 100% 전수 `tree`

```text
handcrafted-java/                                  # [Git 추적 102개 | 디스크 105개 | 빈 폴더 11개]
├── .gitignore                                     # [TR] .gradle, build/, IDE, 로컬 콘텐츠 제외 규칙
├── .mailmap                                       # [TR] 전역 Git 저자 매핑 안내
├── .source-header.json                            # [TR] source-header 린트 포함/제외 설정
├── .tool-versions                                 # [TR] java temurin-25.0.2+10.0.LTS, gradle 9.4.1, @oss Pro-Spring-7
├── LICENSE                                        # [TR] AGPL-3.0 전문
├── PRACTICE_GUIDE.md                              # [TR] 5단계 수련 가이드
├── PROJECT_STRUCTURE.md                           # [TR] doctree handcrafted 규격 설명
├── README.md                                      # [TR] JLS 25 챕터별 학습 레포 개요 (`java-study`)
├── build.gradle.kts                               # [TR] Java 25 toolchain, --enable-preview, JUnit BOM 6.0.0
├── gradlew                                        # [TR] Unix Gradle Wrapper 실행 스크립트
├── gradlew.bat                                    # [TR] Windows Gradle Wrapper 배치 파일
├── settings.gradle.kts                            # [TR] rootProject.name = "jls"
├── gradle/wrapper/
│   ├── gradle-wrapper.jar                         # [TR] Gradle 부트스트랩 JAR
│   └── gradle-wrapper.properties                  # [TR] gradle-9.6.0-bin.zip 배포 URL 설정
├── scripts/                                       # [TR] doctree 표준 실습 툴체인 6종
│   ├── help.sh                                    # [TR] CLI 치트시트 출력
│   ├── locate.sh                                  # [TR] practice·content_data 트리(--tree)/키워드 grep 역추적
│   ├── reset.sh                                   # [TR] main.*/test.* → .skeleton/ 복원
│   ├── run.sh                                     # [TR] 다국어(py/cpp/java/sql) 0.1초 단일 실행기
│   ├── snippets.sh                                # [TR] doctree snippet 위임 또는 grep 폴백
│   └── test.sh                                    # [TR] 다국어(py/cpp/java/sql) 단일 테스트 실행기
├── tips/                                          # [TR] 스니펫 레지스트리 (2파일)
│   ├── snippets.md                                # [TR] 1건(PENDING_REVIEW: solveKata) 스니펫 대시보드
│   └── snippets_registry.json                     # [TR] solveKata SHA-256 검증 상태 Record
├── practice/01_starter/01_fundamentals/01_intro/  # [TR 3 + UN 3 = 6파일] 유일한 실체화 스타터 카타
│   ├── PITFALLS.md                                # [TR] 경계값·함정 체크리스트
│   ├── README.md                                  # [UN] 카타 설명 가이드
│   ├── main.java                                  # [TR] @snippet 01_intro · Main.solveKata() -> 42
│   ├── test.java                                  # [TR] PASS: 01_intro 자리표시자 테스트
│   └── .skeleton/                                 # [UN] reset.sh 초기 스켈레톤 백업
│       ├── main.java                              # [UN]
│       └── test.java                              # [UN]
├── src/main/java/com/coralstay/                   # [TR 39파일] 루트 Main + JLS 25 Ch01~Ch19 데모
│   ├── Main.java                                  # [TR] Java 25 IO.println 기본 Hello World 진입점
│   └── jls/
│       ├── chapter01/introduction/{IntroductionDemo.java, package-info.java}
│       ├── chapter02/grammars/{GrammarsDemo.java, package-info.java}
│       ├── chapter03/lexicalstructure/{LexicalStructureDemo.java, package-info.java}
│       ├── chapter04/typesvaluesandvariables/{TypesValuesAndVariablesDemo.java, package-info.java}
│       ├── chapter05/conversionsandcontexts/{ConversionsAndContextsDemo.java, package-info.java}
│       ├── chapter06/names/{NamesDemo.java, package-info.java}
│       ├── chapter07/packagesandmodules/{PackagesAndModulesDemo.java, package-info.java}
│       ├── chapter08/classes/{ClassesDemo.java, package-info.java}
│       ├── chapter09/interfaces/{InterfacesDemo.java, package-info.java}
│       ├── chapter10/arrays/{ArraysDemo.java, package-info.java}
│       ├── chapter11/exceptions/{ExceptionsDemo.java, package-info.java}
│       ├── chapter12/execution/{ExecutionDemo.java, package-info.java}
│       ├── chapter13/binarycompatibility/{BinaryCompatibilityDemo.java, package-info.java}
│       ├── chapter14/blocksstatementsandpatterns/{BlocksStatementsAndPatternsDemo.java, package-info.java}
│       ├── chapter15/expressions/{ExpressionsDemo.java, package-info.java}
│       ├── chapter16/definiteassignment/{DefiniteAssignmentDemo.java, package-info.java}
│       ├── chapter17/threadsandlocks/{ThreadsAndLocksDemo.java, package-info.java}
│       ├── chapter18/typeinference/{TypeInferenceDemo.java, package-info.java}
│       └── chapter19/syntax/{SyntaxDemo.java, package-info.java}
├── src/test/java/com/coralstay/jls/               # [TR 38파일] JLS Ch01~Ch19 1:1 JUnit 테스트 스텁
│   ├── chapter01/introduction/{IntroductionDemoTest.java, package-info.java}
│   ├── ... (chapter02 ~ chapter18 동일 1:1 패키지·파일 구조)
│   └── chapter19/syntax/{SyntaxDemoTest.java, package-info.java}
├── contents/{interviews/, java-core/, java-web/, kotlin/, spring-jpa/}      # [UN] 5개 빈 폴더 (PDF 미배치)
├── content_data/{interviews/, java-core/, java-web/, kotlin/, spring-jpa/}  # [UN] 5개 빈 폴더 (IR 미생성)
└── .opensource/Pro-Spring-7/                      # [UN] 빈 폴더 (외부 오픈소스 클론 자리)
```

#### 3.3 전체 파일·디렉터리 역할·동작·입출력 표

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`build.gradle.kts`](file:///Users/coralstay/githubs/freeride/handcrafted-java/build.gradle.kts) | Gradle 빌드 명세 | Java 25 툴체인 고정, `JavaCompile`/`Test`에 `--enable-preview` 주입, `junit-bom:6.0.0` + JUnit Jupiter 플랫폼 구성 | `src/main/**`, `src/test/**`, Maven Central | `build/classes/`, JUnit 테스트 리포트 |
| [`settings.gradle.kts`](file:///Users/coralstay/githubs/freeride/handcrafted-java/settings.gradle.kts) | Gradle 루트 프로젝트 정의 | `rootProject.name = "jls"` 선언 | Gradle 초기화 | 단일 모듈 프로젝트 식별 |
| [`gradlew`](file:///Users/coralstay/githubs/freeride/handcrafted-java/gradlew) · [`gradlew.bat`](file:///Users/coralstay/githubs/freeride/handcrafted-java/gradlew.bat) · [`gradle/wrapper/*`](file:///Users/coralstay/githubs/freeride/handcrafted-java/gradle/wrapper/gradle-wrapper.properties) | Gradle Wrapper | 로컬 설치 없이 Gradle 9.6.0 배포판을 자동 내려받아 빌드·테스트 실행 | Gradle 태스크 인자(`test`, `compileJava`) | 빌드 산출물 및 종료코드 |
| [`.tool-versions`](file:///Users/coralstay/githubs/freeride/handcrafted-java/.tool-versions) | 런타임·OSS 버전 명세 | `java temurin-25.0.2+10.0.LTS`, `gradle 9.4.1`, `@oss study Pro-Spring-7 main` 선언 | asdf/mise/도구 설치기 | 개발 환경 버전 기준 |
| [`.gitignore`](file:///Users/coralstay/githubs/freeride/handcrafted-java/.gitignore) · [`.source-header.json`](file:///Users/coralstay/githubs/freeride/handcrafted-java/.source-header.json) · [`.mailmap`](file:///Users/coralstay/githubs/freeride/handcrafted-java/.mailmap) | Git·헤더 정책 | `.gradle`, `build/`, IDE 파일 및 로컬 콘텐츠 제외; `source-header` 규칙 적용 | Git / `source-header` | 추적 범위 및 파일 헤더 일관성 |
| [`README.md`](file:///Users/coralstay/githubs/freeride/handcrafted-java/README.md) · [`PRACTICE_GUIDE.md`](file:///Users/coralstay/githubs/freeride/handcrafted-java/PRACTICE_GUIDE.md) · [`PROJECT_STRUCTURE.md`](file:///Users/coralstay/githubs/freeride/handcrafted-java/PROJECT_STRUCTURE.md) | 문서·가이드 | JLS 25 1~19장 학습 구조, 5단계 수련법, `doctree scaffold handcrafted` 규격 안내 | 학습자 열람 | 워크플로 안내 |
| [`scripts/help.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-java/scripts/help.sh) | 치트시트 출력기 | `run.sh`, `test.sh`, `locate.sh`, `snippets.sh` 4대 명령 사용법 출력 | 없음 | 터미널 가이드 텍스트 |
| [`scripts/locate.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-java/scripts/locate.sh) | 원문·실습 역추적기 | 인자가 없거나 `--tree`면 `find practice content_data -maxdepth 4` 정렬 출력, 키워드면 `grep -rn` 검색 | `[--tree\|키워드]` | 경로 트리 또는 매칭 행 stdout |
| [`scripts/reset.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-java/scripts/reset.sh) | 스켈레톤 복원기 | 대상 카타 폴더의 `.skeleton/` 사본으로 `main.*`·`test.*` 덮어쓰기 | `<실습_폴더_경로>` | 초기화된 `main.java`, `test.java` |
| [`scripts/run.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-java/scripts/run.sh) | 단일 카타 고속 실행기 | 폴더 내 `main.{py,cpp,java,sql}`를 감지해 해당 런타임으로 즉시 컴파일·실행 | `<실습_폴더_또는_파일> [인자]` | 프로그램 실행 stdout/stderr |
| [`scripts/test.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-java/scripts/test.sh) | 단일 카타 고속 채점기 | 폴더 내 `test.{py,cpp,java,sql}`를 언어별로 실행해 통과 여부 채점 | `<실습_폴더_경로>` | 채점 stdout(`PASS: ...`) 및 종료코드 |
| [`scripts/snippets.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-java/scripts/snippets.sh) | 스니펫 검색기 | `doctree` 존재 시 `doctree snippet` 위임, 없으면 `practice`·`tips`에서 `@snippet` grep | `[키워드\|옵션]` | 스니펫 검색 결과 |
| [`tips/snippets.md`](file:///Users/coralstay/githubs/freeride/handcrafted-java/tips/snippets.md) · [`tips/snippets_registry.json`](file:///Users/coralstay/githubs/freeride/handcrafted-java/tips/snippets_registry.json) | 스니펫 레지스트리 | `practice/01_starter/.../main.java::solveKata` 1건(`PENDING_REVIEW`)의 해시·코드·검증 상태 기록 | `doctree snippet` | 스니펫 대시보드 및 JSON Record |
| [`src/main/java/com/coralstay/Main.java`](file:///Users/coralstay/githubs/freeride/handcrafted-java/src/main/java/com/coralstay/Main.java) | 루트 데모 진입점 | Java 25 `IO.println`으로 1~5 루프 출력 | 없음 | 콘솔 출력 |
| `src/main/java/com/coralstay/jls/chapter01..19/<주제>/*Demo.java` *(19개)* | JLS 25 절별 단독 데모 | 각 장의 절마다 `private static` 메서드 스텁과 JLS Example 번호 Javadoc을 두고 `main()`에서 순차 호출 | `java --enable-preview -cp ... <Demo>` | 챕터별 스펙 동작 확인 stdout |
| `src/main/java/com/coralstay/jls/chapter01..19/<주제>/package-info.java` *(19개)* | JLS 챕터 학습 노트 | 각 JLS 장의 목차·핵심 섹션 요약을 Javadoc으로 보관 | Javadoc / 학습자 열람 | 챕터 스펙 요약 참조 |
| `src/test/java/com/coralstay/jls/chapter01..19/<주제>/*DemoTest.java` *(19개)* + `package-info.java` *(19개)* | JLS 25 절별 JUnit 6 테스트 | 대응 `*Demo`의 절별 경계값·예외 검증 메서드 스텁(`@Disabled("TODO: JLS §...")` 상태) | `./gradlew test` | JUnit 실행/스킵/통과 리포트 |
| [`practice/01_starter/01_fundamentals/01_intro/{main.java,test.java,PITFALLS.md,README.md,.skeleton/*}`](file:///Users/coralstay/githubs/freeride/handcrafted-java/practice/01_starter/01_fundamentals/01_intro) | 스타터 카타 1종 | `doctree` 4대 표준 실습 파일 구조를 시연하는 최소 입문 카타(`solveKata() -> 42`) | `./scripts/run.sh`, `./scripts/test.sh` | `42`, `PASS: 01_intro` |

---

### 4. [`databases`](file:///Users/coralstay/githubs/freeride/databases)

#### 4.1 개요 및 Git 추적 vs 로컬 파일 분포

- **원격 저장소**: `git@github.com:coralstay/databases.git` (`main` @ `24fe74e`, `2026-11-17`, 워킹 트리 clean)
- **핵심 성격**: 7대 DBMS(MySQL 8.4, PostgreSQL 17, Oracle 23ai Free, MongoDB 7.0, SQLite 3.54, DuckDB, MS SQL Server) 환경에서 **6개 트랙 · 18권 DB 도서 · 57개 실습 카타**를 스키마 자동 주입으로 0.1초 실행·검증하고, `SQL-docs/` 오프라인 공식 매뉴얼(1,057파일)을 병행하는 DB 엔지니어링 수련 저장소.
- **공개 제외 정책(`.gitignore`)**: `contents/`(18권 PDF), `SQL-docs/`, `content_data/`, `scripts/content*_data/`, 기출문제 트랙 3종(`practice/16_sqld_500`, `17_sqlp_1`, `18_sqlp_2`), `practice/**/README.md`, `practice/**/.skeleton/`을 로컬 전용으로 분리.

| 구분 | 최상위 경로 | Git 추적 파일 | 디스크 총 파일 | 비고 |
| :--- | :--- | --: | --: | :--- |
| **① Git 추적** | `(root)` | 13 | 15 | 추적 13 + 로컬 `.env`, `.DS_Store` |
| **① Git 추적** | `scripts/` | 35 | 95 | 추적 35 + 로컬 `ocr_pdf` 1 + `content01..18_data/` 52 `.py` + `__pycache__` 7 |
| **① Git 추적** | `tips/` | 5 | 5 | 스니펫 2 + 치트시트·SQL 스니펫·튜닝 실무 노트 3 |
| **①+② 혼합** | `practice/` | 270 | 456 | 추적: 1~15권 54카타 × 5파일(270); 로컬: 16~18권 기출 3카타 + 전 57카타 `README.md`·`.skeleton/*` |
| **② 로컬 전용** | `SQL-docs/` | 0 | 1,057 | 7대 DBMS 오프라인 공식 레퍼런스 (SQLite HTML 1,037 + PDF/MD 20) |
| **② 로컬 전용** | `contents/` | 0 | 18 | 18권 DB/SQL 원서 PDF (수 GB 로컬 보관) |
| **② 로컬 전용** | `content_data/` · `.idea/` | 0 | 55 + 5 | `content01..18_data/` 미러 + IDE 설정 *(task-8 집계 시 `content_data/` 포함/별도)* |
| **합계** | — | **323** | **1,646** | `.git/` 제외 실측치 |

#### 4.2 최하단 말단 파일 포함 `tree` 구조

```text
databases/                                         # [Git 추적 323개 | 디스크 1,646개]
├── .env                                           # [UN] 로컬 DB 포트·비밀번호 환경변수 (`env.example` 사본)
├── .gitignore                                     # [TR] 원서·SQL-docs·기출 16~18권·content*_data·볼륨 제외
├── .mailmap                                       # [TR] 전역 Git 저자 매핑 안내
├── .source-header.json                            # [TR] source-header 린트 포함/제외 설정
├── .tool-versions                                 # [TR] python 3.12.13, sqlfluff 4.3.0, podman v6.1.4, docker-compose v5.6.1
├── AGENTS.md                                      # [TR] AI 페어 프로그래밍 폐쇄 루프 대응 지침
├── DATABASE_SYSTEMS.md                            # [TR] 7대 DBMS 접속 정보·포트·SQL 표준 호환 매트릭스 SSOT
├── LICENSE                                        # [TR] AGPL-3.0 전문
├── PRACTICE_GUIDE.md                              # [TR] 5단계 DB 수련 가이드
├── PROJECT_STRUCTURE.md                           # [TR] 저장소 구조 및 아키텍처 설계서
├── README.md                                      # [TR] 18권 트랙 개요 및 퀵스타트
├── compose.yaml                                   # [TR] OCI 표준 Compose (MySQL 8.4, PG 17, Mongo 7, Oracle Free)
├── docker-compose.yml                             # [TR] compose.yaml 동일 내용 구 파일명 호환본
├── env.example                                    # [TR] 5대 컨테이너 DB 포트·계정 템플릿
├── tips/                                          # [TR 5파일]
│   ├── cheatsheet.md                              # [TR] DBMS별 CLI·EXPLAIN·실습 명령 치트시트
│   ├── snippets.md                                # [TR] @snippet 자동 추출 대시보드 (`main_L1` 1건)
│   ├── snippets_registry.json                     # [TR] @snippet SHA-256 검증 상태 Record
│   ├── sql_snippets.md                            # [TR] 실무 핵심 SQL 패턴 스니펫 모음
│   └── sql_tuning_pragmatic.md                    # [TR] 실용 SQL 튜닝 핵심 가이드
├── scripts/                                       # [TR 35 + UN 53 소스/바이너리 + UN 7 pyc = 95파일]
│   ├── content_registry.py                        # [TR] 18권 도서·PDF·엔진·컨테이너 매핑 SSOT
│   ├── db.sh                                      # [TR] OrbStack/Podman/Docker 자동감지 컨테이너 관리·CLI 접속기
│   ├── runner_core.py                             # [TR] @engine 파싱 → DBMS 컨테이너/SQLite 실행·검증 코어 엔진
│   ├── scaffold_engine.py                         # [TR] ITEMS → README/schema/main/test/expected_output 공통 생성 엔진
│   ├── generate_all.py                            # [TR] generate_content_01~18 순차 일괄 생성/검증 마스터
│   ├── generate_content_01.py ~ 18.py             # [TR 18개] 01~18권 개별 스캐폴드 생성·검증기
│   ├── header_keep.py                             # [TR] 재생성 시 source-header 보존 헬퍼
│   ├── help.sh                                    # [TR] 컨테이너·실습·검증·스니펫 통합 치트시트
│   ├── locate.py                                  # [TR] 도서·장·절·페이지·타겟 DBMS 카드/JSON/트리 네비게이터
│   ├── locate.sh                                  # [TR] locate.py 셸 래퍼
│   ├── ocr_pdf.swift                              # [TR] macOS Vision PDF 목차 OCR 도구
│   ├── ocr_pdf                                    # [UN] 컴파일된 Swift OCR 바이너리
│   ├── reset.sh                                   # [TR] main.*/test.* → .skeleton/ 복원
│   ├── run.sh                                     # [TR] runner_core.py 단일 쿼리 실행 래퍼
│   ├── snippets.py                                # [TR] @snippet 쿼리 추출·해시 검증·블로그 발행기
│   ├── snippets.sh                                # [TR] doctree snippet 위임 또는 grep 폴백 래퍼
│   ├── test.sh                                    # [TR] runner_core.py --test 단언 검증 래퍼
│   ├── test_all.sh                                # [TR] practice/ 전체 test.sql·test.js 일괄 검증기
│   ├── test_header_keep.py                        # [TR] header_keep.py unittest
│   └── content01_data/ ~ content18_data/          # [UN 52 .py] 18권별 챕터 ITEMS 데이터 모듈 (`__init__.py`, `ch*.py`, `part*.py`)
├── SQL-docs/                                      # [UN 1,057파일] 7대 DBMS 오프라인 공식 레퍼런스
│   ├── README.md                                  # 7대 DBMS 문서 인덱스
│   ├── duckdb/ (6파일: llms.txt, *.md)            # DuckDB 개요·Friendly SQL
│   ├── mongodb/ (3파일: *.txt)                    # MongoDB 개요·SQL↔MQL·Aggregation 비교
│   ├── mssql/ (5파일: *.md)                       # T-SQL 레퍼런스·쿼리·함수
│   ├── mysql/mysql-8.4-refman-a4.pdf              # MySQL 8.4 공식 매뉴얼 PDF
│   ├── oracle/{oracle-19c-database-concepts.pdf, oracle-sql-language-reference.pdf}
│   ├── postgresql/postgresql-17-A4.pdf            # PostgreSQL 17 공식 매뉴얼 PDF
│   ├── sqlite/{sqlite-doc-3540100.zip, sqlite-doc-3540100/*.html,...} (1,037파일)
│   └── standard-comparison/SQL-Standard-and-7DB-Comparison.md
├── contents/                                      # [UN 18파일] 18권 원서 PDF (`mysql8.0-1.pdf` ~ `sqlp2.pdf`)
├── content_data/content01_data/ ~ content18_data/ # [UN] 18권 도서 데이터 미러 패키지
└── practice/                                      # [TR 270 + UN 186 = 456파일 | 18권 57카타]
    ├── 01_real_mysql_1/01_소개/01_01_01_mysql_version_and_features/  # [대표 ①: SQL 5+3파일 카타]
    │   ├── PITFALLS.md                            # [TR] 함정·실행계획 주의점
    │   ├── README.md                              # [UN] 개념·목표 쿼리·실행법
    │   ├── expected_output.txt                    # [TR] 기대 출력 스냅샷
    │   ├── main.sql                               # [TR] `@engine: mysql` 학습자 타이핑 쿼리
    │   ├── schema.sql                             # [TR] 자동 사전 주입 DDL/시드 데이터
    │   ├── test.sql                               # [TR] `test_passed: 1` 자동 채점 단언 쿼리
    │   └── .skeleton/{main.sql, test.sql}         # [UN] 초기 스켈레톤 백업
    ├── 15_real_mongodb/03_aggregation/03_01_01_aggregation_group_and_sort/  # [대표 ②: MongoDB MQL 카타]
    │   ├── {PITFALLS.md, expected_output.txt, main.js, schema.js, test.js}  # [TR]
    │   └── {README.md, .skeleton/{main.js, test.js}}                        # [UN]
    ├── 02_real_mysql_2/ ~ 14_sql_antipatterns/    # [TR+UN] SQL 카타 동일 템플릿
    └── 16_sqld_500/ · 17_sqlp_1/ · 18_sqlp_2/     # [UN] 기출문제 3트랙 (로컬 전용)
```

#### 4.3 루트·Compose·`scripts/`·`tips/`·말단 파일 역할·동작·입출력 표

##### (1) 루트·컨테이너 Compose·`tips/` 개별 파일

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`compose.yaml`](file:///Users/coralstay/githubs/freeride/databases/compose.yaml) · [`docker-compose.yml`](file:///Users/coralstay/githubs/freeride/databases/docker-compose.yml) | 4대 DBMS OCI Compose 명세 | `mysql:8.4` (`13306`, 512M), `postgres:17-alpine` (`15432`, 512M), `mongo:7.0` (`27017`, 512M), `gvenzl/oracle-free` (`11521`, 2G) 컨테이너·헬스체크·영속 볼륨 4개 정의 *(두 파일 동일)* | `.env` 포트·비밀번호, `db.sh` | 실행 중인 4개 DB 컨테이너 (`db_practice_*`) |
| [`env.example`](file:///Users/coralstay/githubs/freeride/databases/env.example) · `.env` *(UN)* | DB 접속 환경변수 | MySQL·PostgreSQL·Oracle·MongoDB·MSSQL 포트·계정·비밀번호 정의 | Compose / `runner_core.py` | 컨테이너 포트 바인딩 및 인증값 |
| [`DATABASE_SYSTEMS.md`](file:///Users/coralstay/githubs/freeride/databases/DATABASE_SYSTEMS.md) | 7대 DBMS SSOT 색인 | 7대 DBMS 접속 정보, `SQL-docs/` 경로 매핑, SQL 방언 호환 매트릭스 정의 | 학습자·에이전트 참조 | DBMS별 실행·방언 기준 |
| [`AGENTS.md`](file:///Users/coralstay/githubs/freeride/databases/AGENTS.md) · [`README.md`](file:///Users/coralstay/githubs/freeride/databases/README.md) · [`PRACTICE_GUIDE.md`](file:///Users/coralstay/githubs/freeride/databases/PRACTICE_GUIDE.md) · [`PROJECT_STRUCTURE.md`](file:///Users/coralstay/githubs/freeride/databases/PROJECT_STRUCTURE.md) | 가이드·에이전트 지침 | 5단계 DB 폐쇄 루프, EXPLAIN 디버깅, 스니펫 검증 흐름 안내 | 학습자·AI 에이전트 | 일관된 수련 안내 |
| [`.tool-versions`](file:///Users/coralstay/githubs/freeride/databases/.tool-versions) · [`.gitignore`](file:///Users/coralstay/githubs/freeride/databases/.gitignore) · [`.source-header.json`](file:///Users/coralstay/githubs/freeride/databases/.source-header.json) | 환경·Git·헤더 규칙 | Python 3.12.13, sqlfluff, podman, compose 버전 및 기출/원서 gitignore 선언 | 개발 툴·Git | 추적 경계(323파일) 유지 |
| [`tips/cheatsheet.md`](file:///Users/coralstay/githubs/freeride/databases/tips/cheatsheet.md) · [`tips/sql_snippets.md`](file:///Users/coralstay/githubs/freeride/databases/tips/sql_snippets.md) · [`tips/sql_tuning_pragmatic.md`](file:///Users/coralstay/githubs/freeride/databases/tips/sql_tuning_pragmatic.md) | DB 실무 팁·치트시트 | DBMS CLI·EXPLAIN 치트시트, 핵심 SQL 패턴, 인덱스·조인·소트 실전 튜닝 요약 | 학습자 참조 | 빠른 쿼리/튜닝 참고 |
| [`tips/snippets.md`](file:///Users/coralstay/githubs/freeride/databases/tips/snippets.md) · [`tips/snippets_registry.json`](file:///Users/coralstay/githubs/freeride/databases/tips/snippets_registry.json) | `@snippet` 검증 Record | `practice/`에서 추출한 SQL 스니펫의 위치·SHA-256·검증 상태 기록 | `scripts/snippets.py` | 스니펫 문서 및 JSON Record |

##### (2) `scripts/` 전체 개별 파일 (추적 35개 + 로컬 데이터·바이너리)

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`scripts/content_registry.py`](file:///Users/coralstay/githubs/freeride/databases/scripts/content_registry.py) | 18권 콘텐츠 레지스트리 SSOT | `ContentInfo` 18건(`id`, `slug`, `title`, `pdf_file`, `engine`, `track`, `container_service`) 정의 및 ID/슬러그/경로 조회 API 제공 | `content_id`, `slug`, 파일 경로 | `ContentInfo` 메타데이터 |
| [`scripts/db.sh`](file:///Users/coralstay/githubs/freeride/databases/scripts/db.sh) | 멀티-런타임 DB 컨테이너 관리자 | OrbStack·Podman·Docker를 자동 감지해 `up`/`down`/`status`/`logs`/`cli <엔진>`으로 4대 DB 컨테이너 기동·대화형 CLI 접속 | `up\|down\|status\|cli <mysql\|postgres\|mongo\|oracle>` | 컨테이너 제어 및 대화형 SQL/mongosh 세션 |
| [`scripts/runner_core.py`](file:///Users/coralstay/githubs/freeride/databases/scripts/runner_core.py) | 멀티-DBMS 쿼리 실행·채점 엔진 | 파일 상단 `-- @engine:` 주석(또는 레지스트리)을 파싱해 `schema.sql/js` 자동 적재 후 해당 컨테이너(MySQL/PG/Oracle/Mongo) 또는 로컬 SQLite/DuckDB에서 `main`/`test` 실행 | `<폴더_또는_파일>`, `[--test]` | ASCII 표 결과, `test_passed: 1` 판정 및 종료코드 |
| [`scripts/scaffold_engine.py`](file:///Users/coralstay/githubs/freeride/databases/scripts/scaffold_engine.py) | 공통 DB 카타 생성 엔진 | 각 도서 `ITEMS` 데이터에서 `README.md`, `schema.{sql,js}`, `main.{sql,js}`, `test.{sql,js}`, `expected_output.txt`를 일괄 생성하고 `target_code` 검증 | `ContentInfo`, `ITEMS` 리스트, CLI 옵션 | `practice/<slug>/<장>/<절>/*` |
| [`scripts/generate_all.py`](file:///Users/coralstay/githubs/freeride/databases/scripts/generate_all.py) | 18권 마스터 생성·검증기 | `generate_content_01.py`~`18.py`를 순차 실행해 전 도서 스캐폴드 일괄 생성 또는 검증 | CLI 옵션 (`--verify` 등) | 18권 전체 `practice/` 및 요약 로그 |
| [`scripts/generate_content_01.py`](file:///Users/coralstay/githubs/freeride/databases/scripts/generate_content_01.py) ~ [`18.py`](file:///Users/coralstay/githubs/freeride/databases/scripts/generate_content_18.py) *(18개)* | 도서별 스캐폴드 생성기 | 대응 `contentNN_data`를 로드해 `scaffold_engine.py`로 해당 도서의 `practice/<slug>/` 생성 및 검증 | `scripts/contentNN_data/*.py` | `practice/NN_<slug>/**` |
| [`scripts/run.sh`](file:///Users/coralstay/githubs/freeride/databases/scripts/run.sh) · [`scripts/test.sh`](file:///Users/coralstay/githubs/freeride/databases/scripts/test.sh) | 단건 실행·채점 셸 래퍼 | 인자를 `runner_core.py` (실행 / `--test` 모드)로 전달 | `<실습_폴더_또는_main.sql>` | 쿼리 실행 표 / 테스트 PASS·FAIL |
| [`scripts/test_all.sh`](file:///Users/coralstay/githubs/freeride/databases/scripts/test_all.sh) | 전체 카타 일괄 검증기 | `practice/` 하위 모든 `test.sql`·`test.js`를 순회 실행해 통과/점검 필요 건수 요약 | `practice/**` | 전체 PASS/점검 집계 리포트 |
| [`scripts/locate.sh`](file:///Users/coralstay/githubs/freeride/databases/scripts/locate.sh) · [`scripts/locate.py`](file:///Users/coralstay/githubs/freeride/databases/scripts/locate.py) | 위치·목차 네비게이터 | 경로·키워드·`--tree`로 도서·장·절·페이지·타겟 DBMS를 카드/JSON/트리로 출력 | `[경로\|키워드\|--tree\|--json]` | 카드 박스 / 18권 목차 트리 / JSON |
| [`scripts/reset.sh`](file:///Users/coralstay/githubs/freeride/databases/scripts/reset.sh) · [`scripts/help.sh`](file:///Users/coralstay/githubs/freeride/databases/scripts/help.sh) | 리셋 · 치트시트 | `.skeleton/` 사본 복원 / 컨테이너·실습 명령어 치트시트 출력 | `<실습_폴더>` / 없음 | 복원된 파일 / 도움말 stdout |
| [`scripts/snippets.sh`](file:///Users/coralstay/githubs/freeride/databases/scripts/snippets.sh) · [`scripts/snippets.py`](file:///Users/coralstay/githubs/freeride/databases/scripts/snippets.py) | SQL 스니펫 관리자 | `-- @snippet("설명")` 쿼리 추출·검색·SHA-256 검증(`--verify`)·마크다운/블로그 발행 | `practice/**`, `tips/snippets_registry.json` | `tips/snippets.md`, `snippets_registry.json`, `tips/posts/*.md` |
| [`scripts/header_keep.py`](file:///Users/coralstay/githubs/freeride/databases/scripts/header_keep.py) · [`scripts/test_header_keep.py`](file:///Users/coralstay/githubs/freeride/databases/scripts/test_header_keep.py) | 헤더 보존 도우미 · 테스트 | 생성기 재실행 시 접두사(`--`, `#`, `//`)별 `source-header` 무손실 보존 및 unittest 검증 | 기존 파일 + 새 텍스트 | 헤더 보존 텍스트 / unittest 결과 |
| `scripts/ocr_pdf.swift` · `scripts/ocr_pdf` *(UN — 이후 [`doctree/src/doctree/pipeline/ocr_pdf.swift`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/pipeline/ocr_pdf.swift)로 통합 이관)* | macOS Vision OCR 도구 | DB 원서 PDF 목차·본문 페이지를 한/영 OCR 텍스트로 추출 | `<pdf_path> <out_dir> [start] [end]` | `<out_dir>/page_%04d.ocr.txt` |
| `scripts/content01_data/` ~ `content18_data/` *(UN, 52 `.py`)* | 도서별 `ITEMS` 데이터 | 18권별 스키마·개념·목표 쿼리·테스트 단언 정의 모듈 | 수작업/OCR 정리 | `generate_content_01~18.py` 입력 |

#### 4.4 6대 트랙 · 18권 DB 도서 전수 목록 및 카타/추적 현황

| 트랙 | ID | `practice/` 슬러그 | 도서명 | 타겟 엔진 / 컨테이너 | 원서 PDF (`contents/`) | Git 추적 | 카타 수 |
| :--- | :-: | :--- | :--- | :--- | :--- | :-: | --: |
| **Track 1: MySQL Core** | 01 | `01_real_mysql_1` | Real MySQL 8.0 (1권) | `mysql` / `mysql` | `mysql8.0-1.pdf` | 추적 | 11 |
| **Track 1: MySQL Core** | 02 | `02_real_mysql_2` | Real MySQL 8.0 (2권) | `mysql` / `mysql` | `mysql8.0-2.pdf` | 추적 | 5 |
| **Track 2: Oracle SQL & Tuning** | 03 | `03_friendly_sql_tuning` | 친절한 SQL 튜닝 | `oracle` / `oracle` | `친절한-SQL-튜닝.pdf` | 추적 | 15 |
| **Track 2: Oracle SQL & Tuning** | 04 | `04_oracle_adv_arch_concurrency` | 오라클 성능 고도화: 아키텍처·동시성 | `oracle` / `oracle` | `오라클-성능-고도화-...아키텍처...pdf` | 추적 | 1 |
| **Track 2: Oracle SQL & Tuning** | 05 | `05_oracle_adv_index_join` | 오라클 성능 고도화: 인덱스와 조인 | `oracle` / `oracle` | `오라클-성능-고도화-...인덱스와-조인.pdf` | 추적 | 1 |
| **Track 2: Oracle SQL & Tuning** | 06 | `06_oracle_adv_sort_partition` | 오라클 성능 고도화: 소트·파티션·병렬 | `oracle` / `oracle` | `오라클-성능-고도화-...소트튜닝...pdf` | 추적 | 1 |
| **Track 2: Oracle SQL & Tuning** | 07 | `07_oracle_adv_optimizer_rewrite` | 오라클 성능 고도화: 옵티마이저·쿼리변환 | `oracle` / `oracle` | `오라클-성능-고도화-...옵티마이저...pdf` | 추적 | 1 |
| **Track 2: Oracle SQL & Tuning** | 08 | `08_oracle_adv_3_tuning_factors` | 오라클 성능 고도화: DB 3대 튜닝요소 | `oracle` / `oracle` | `오라클-성능-고도화-...3대-튜닝요소.pdf` | 추적 | 1 |
| **Track 2: Oracle SQL & Tuning** | 09 | `09_sql_expert_guide` | SQL 전문가 가이드 (K-Data) | `oracle` / `oracle` | `SQL-전문가-가이드.pdf` | 추적 | 3 |
| **Track 3: PostgreSQL & Analytics** | 10 | `10_practical_sql` | 실용 SQL (Practical SQL) | `postgres` / `postgres` | `실용-SQL.pdf` | 추적 | 3 |
| **Track 3: PostgreSQL & Analytics** | 11 | `11_sql_recipes_data_analysis` | 데이터 분석을 위한 SQL 레시피 | `postgres` / `postgres` | `데이터-분석을-위한-SQL-레시피.pdf` | 추적 | 2 |
| **Track 4: Foundation & Multi-DB** | 12 | `12_learning_sql` | 러닝 SQL (Learning SQL) | `mysql` / `mysql` | `러닝-SQL.pdf` | 추적 | 3 |
| **Track 4: Foundation & Multi-DB** | 13 | `13_sql_cookbook` | SQL Cookbook (2nd Ed) | `multi` / `postgres` | `sql-cookbook.pdf` | 추적 | 1 |
| **Track 4: Foundation & Multi-DB** | 14 | `14_sql_antipatterns` | SQL 안티패턴 | `postgres` / `postgres` | `SQL-안티패턴.pdf` | 추적 | 3 |
| **Track 5: NoSQL Document** | 15 | `15_real_mongodb` | Real MongoDB | `mongo` / `mongo` | `real-mongoDB.pdf` | 추적 | 3 |
| **Track 6: Certification** | 16 | `16_sqld_500` | SQLD 기출문제 핵심 500제 | `oracle` / `oracle` | `SQL-개발자-기출문제-핵심-500제.pdf` | **로컬** | 1 |
| **Track 6: Certification** | 17 | `17_sqlp_1` | SQLP 자격검정 실전문제 1 | `oracle` / `oracle` | `sqlp1.pdf` | **로컬** | 1 |
| **Track 6: Certification** | 18 | `18_sqlp_2` | SQLP 자격검정 실전문제 2 | `oracle` / `oracle` | `sqlp2.pdf` | **로컬** | 1 |
| **합계** | — | **18개 도서 트랙** | — | **7대 DBMS 지원** | **18권 PDF** | **15추적/3로컬** | **57** |

---

### 5. [`devOps-LifeCycle`](file:///Users/coralstay/githubs/freeride/devOps-LifeCycle)

#### 5.1 개요 및 Git 추적 vs 로컬 파일 분포

- **원격 저장소**: `git@github.com:coralstay/devOps-LifeCycle.git` (`main` @ `22e359b`, `2026-11-12`, 워킹 트리 clean)
- **핵심 성격**: AWS 인프라를 **`modules/`(36개 부품) → `scenarios/`(30개 조합 레시피) → `live/`(실배포 스택)** 3계층 Terraform 코드로 설계·학습하면서, **66쌍의 TLA+ 정형 명세(`specs/`)**, **OPA/Conftest 정책(`policy/`)**, **7중 IaC 보안·품질·비용 게이트(Checkov, Trivy, Gitleaks, TFLint, terraform-docs, Infracost, pre-commit)**, **k6 부하테스트(`tools/loadtest/`)**, <strong>Backlog.md 401개 학습 태스크(`backlog/`)</strong>까지 결합한 풀-라이프사이클 DevOps/IaC 저장소 *(README 프로젝트명: `aws-launcher`)*.
- **5대 아키텍처 결정(ADR, `backlog/decisions/`)**:
  1. `decision-1`: DynamoDB 락 대신 S3 네이티브 락(`use_lockfile = true`, Terraform >= 1.11) 채택
  2. `decision-2`: 모듈 정적 불변식은 TLA+ 대신 Terraform `precondition`/`postcondition` 사용
  3. `decision-3`: 시나리오 레벨 런타임 상태 머신 명세에 TLA+ 채택 (`specs/<scenario>/`)
  4. `decision-4`: 모듈 스코프 동작 명세에 입력→연산→출력 함수형 TLA+ 적용 (`specs/modules/<module>/`)
  5. `decision-5`: Terraform `apply`/배포 자동화 전체 제거 — CI는 `plan`·보안·정책·비용 검증만 유지

| 구분 | 최상위 경로 | Git 추적 파일 | 디스크 총 파일 | 비고 |
| :--- | :--- | --: | --: | :--- |
| **① Git 추적** | `(root)` | 17 | 18 | 보안·품질·IaC 설정 12 + 가이드 5 (+ 로컬 `.DS_Store` 1) |
| **① Git 추적** | `.github/` · `bootstrap/` · `live/` | 3 + 7 + 8 = 18 | 3 + 10 + 11 = 24 | 로컬 `.terraform/` 프로바이더 캐시(각 3파일) 제외 |
| **① Git 추적** | `policy/` · `scripts/` · `tools/` · `tips/` | 3 + 6 + 2 + 2 = 13 | 13 | OPA/Rego 2, 셸 6, k6 부하테스트 2, 스니펫 2 |
| **① Git 추적** | `modules/` (36개) | 219 | 255 | 표준 6파일×36 + `.tftest.hcl` 3 (+ 로컬 `.terraform.lock.hcl` 36) |
| **① Git 추적** | `scenarios/` (30개) | 184 | 281 | 표준 6파일×30 + `src/handler.py` 3 + `providers.tf` 1 (+ 로컬 `.terraform/`·`.lock.hcl` 97) |
| **① Git 추적** | `specs/` (66쌍) | 134 | 134 | `specs/README.md` + 30 시나리오×2 + `specs/modules/README.md` + 36 모듈×2 |
| **① Git 추적** | `backlog/` | 476 | 476 | 태스크 401 + 아카이브 45 + 마일스톤 22 + ADR 5 + `doc-1` + `config.yml` + `work-order.md` |
| **①+② 혼합** | `practice/` | 3 | 7 | `docs-podman-io-en-stable/01_기본_개념/01_페이지_핵심/`: 추적 3 + 로컬 4(SVG 포함) |
| **② 로컬 전용** | `contents/` · `content_data/` · `.tla-tools/` | 0 | 21 + 2 + 1 = 24 | 인프라·아키텍처·K8s/Docker/AWS 원서 PDF/MD 21 + Podman IR 2 + `tla2tools.jar` 1 |
| **합계** | — | **1,064** | **1,232** | `.git/` 제외 실측치 |

#### 5.2 최하단 말단 파일 포함 `tree` 구조

```text
devOps-LifeCycle/                                  # [Git 추적 1,064개 | 디스크 1,232개]
├── .checkov.yaml                                  # [TR] Checkov IaC 보안 스캔 설정 (modules/bootstrap/live, soft-fail)
├── .claude-code-agile-hooks.json                  # [TR] humanSigners: ["human"] 훅 서명 설정
├── .gitignore                                     # [TR] .terraform/, *.tfstate, *.tfvars, modules·scenarios lockfile, .tla-tools/ 제외
├── .gitleaks.toml                                 # [TR] gitleaks 기본 규칙 + .terraform* allowlist
├── .mailmap                                       # [TR] 전역 Git 저자 매핑 안내
├── .pre-commit-config.yaml                        # [TR] terraform fmt/validate/tflint/docs + trivy/checkov/gitleaks 훅
├── .source-header.json                            # [TR] source-header 린트 포함/제외 규칙
├── .terraform-docs.yml                            # [TR] 모듈 README BEGIN_TF_DOCS 자동 표 주입 설정
├── .tflint.hcl                                    # [TR] TFLint terraform recommended + AWS 0.35.0 룰셋
├── .tool-versions                                 # [TR] nodejs, terraform 1.16, tflint, trivy, checkov, gitleaks, infracost, conftest, k6, actionlint, shellcheck
├── .trivy.yaml                                    # [TR] Trivy misconfig/secret 스캔(CRITICAL~MEDIUM, scenarios 제외)
├── AGENTS.md                                      # [TR] Backlog.md CLI 전용 태스크 운영 강제 지침
├── LICENSE                                        # [TR] AGPL-3.0 전문
├── PRACTICE_GUIDE.md                              # [TR] doctree 수련 가이드
├── PROJECT_STRUCTURE.md                           # [TR] doctree handcrafted 규격 설명
├── README.md                                      # [TR] aws-launcher 3계층(modules→scenarios→live) 소개
├── infracost.yml                                  # [TR] live/example-dev 비용 추정 설정
├── .tla-tools/tla2tools.jar                       # [UN] TLC 모델 체커 + SANY 파서 Java 실행 JAR
├── .github/                                       # [TR 3파일] CI/CD 및 코드 소유권
│   ├── CODEOWNERS                                 # [TR] 전역 및 workflows/policy/iam-github-oidc 소유권(@coralstay)
│   └── workflows/
│       ├── terraform-ci.yml                       # [TR] PR 게이트: gitleaks→fmt/validate/tflint/docs→trivy/checkov→tf test→conftest→infracost→plan 코멘트
│       └── loadtest.yml                           # [TR] 수동(workflow_dispatch) k6 부하테스트 (AWS 자격증명 0)
├── bootstrap/                                     # [TR 7 + UN 3] S3 원격 상태 버킷(네이티브 락) 1회 부트스트랩 스택
│   └── {.terraform.lock.hcl, README.md, main.tf, outputs.tf, providers.tf, variables.tf, versions.tf}
├── live/example-dev/                              # [TR 8 + UN 3] 실배포 예제 스택 (vpc + s3-bucket + SLO)
│   └── {.terraform.lock.hcl, SLO.md, backend.tf, main.tf, outputs.tf, providers.tf, variables.tf, versions.tf}
├── policy/                                        # [TR 3파일] OPA/Rego v1 + Conftest 가드레일 정책
│   ├── README.md                                  # [TR] conftest 실행법 및 deny vs warn 운영 원칙
│   ├── required_tags.rego                         # [TR] [warn] 7대 AWS 리소스 Project 태그 누락 경고
│   └── s3_public_access.rego                      # [TR] [deny] S3 퍼블릭 액세스 차단 4플래그 false 시 CI 차단
├── scripts/                                       # [TR 6파일] doctree 표준 실습 툴체인 6종
│   └── {help.sh, locate.sh, reset.sh, run.sh, snippets.sh, test.sh}
├── tools/loadtest/                                # [TR 2파일] k6 부하테스트 템플릿
│   ├── README.md                                  # [TR] 로컬/CI k6 실행 및 SLO 대조 가이드
│   └── basic-load.js                              # [TR] steady_state(20 VU) + spike(500 VU/10s) SLO 임계값 테스트
├── tips/{snippets.md, snippets_registry.json}     # [TR 2파일] 스니펫 레지스트리
├── modules/                                       # [TR 219 + UN 36 = 255파일 | 36개 AWS Terraform 모듈]
│   ├── vpc/                                       # [대표 ①: tests/*.tftest.hcl 포함 3개 모듈 중 1개]
│   │   ├── {Lesson-and-learn.md, README.md, main.tf, outputs.tf, variables.tf, versions.tf}  # [TR]
│   │   ├── tests/vpc.tftest.hcl                   # [TR] Terraform 네이티브 단위 테스트 (s3-bucket, iam-github-oidc에도 존재)
│   │   └── .terraform.lock.hcl                    # [UN] 로컬 검증 잠금 파일
│   └── <나머지 35개 모듈>/                          # [대표 ②: 표준 6파일 세트]
│       └── {Lesson-and-learn.md, README.md, main.tf, outputs.tf, variables.tf, versions.tf}
├── scenarios/                                     # [TR 184 + UN 97 = 281파일 | 30개 AWS 아키텍처 조합 레시피]
│   ├── serverless-api/                            # [대표 ①: Lambda 핸들러 포함 3개 시나리오 중 1개]
│   │   ├── {Lesson-and-learn.md, README.md, main.tf, outputs.tf, variables.tf, versions.tf}  # [TR]
│   │   ├── src/handler.py                         # [TR] Lambda 런타임 핸들러 (event-driven-microservices, scheduled-batch-jobs에도 존재)
│   │   └── {.terraform/, .terraform.lock.hcl}     # [UN] 로컬 init 캐시
│   ├── multi-region-active-active/                # [대표 ②: 멀티리전 providers.tf 추가]
│   │   └── {..., providers.tf}                    # [TR 7파일]
│   └── <나머지 26개 시나리오>/                      # [대표 ③: 표준 6파일 세트]
├── specs/                                         # [TR 134파일 | 66쌍 TLA+ 정형 명세]
│   ├── README.md                                  # [TR] 시나리오 런타임 TLA+ 실행·검증 가이드
│   ├── standard-web/                              # [대표 ①: 30개 시나리오 런타임 상태 머신 명세]
│   │   ├── spec.tla                               # [TR] 상태 전이·안전/활성 불변식 (예: NoResurrection)
│   │   └── spec.cfg                               # [TR] TLC CONSTANTS·INVARIANT·CHECK_DEADLOCK 설정
│   └── modules/                                   # [TR 73파일] 36개 모듈 입력→연산→출력 계약 명세
│       ├── README.md                              # [TR] 모듈 함수형 TLA+ 계약 설명
│       └── <36개 모듈 각 폴더>/{spec.tla, spec.cfg}
├── backlog/                                       # [TR 476파일] Backlog.md 학습·엔지니어링 관리 시스템
│   ├── config.yml · work-order.md · docs/doc-1 - 학습-노트-vpc-모듈.md
│   ├── decisions/ (5개 ADR: decision-1 ~ decision-5)
│   ├── milestones/ (22개 마일스톤: m-0 ~ m-21)
│   ├── tasks/ (401개 학습·실습 태스크) · archive/ (45개) · completed/(빈) · .locks/(빈)
├── practice/docs-podman-io-en-stable/01_기본_개념/01_페이지_핵심/  # [TR 3 + UN 4] Podman 공식문서 카타 1종
│   ├── {PITFALLS.md, main.py, test.py}            # [TR]
│   └── {README.md, .skeleton/{main.py, test.py}, assets/01_페이지_핵심-diag1.svg}  # [UN]
├── contents/                                      # [UN 21파일] K8s/Docker/Podman/AWS/아키텍처/HTTP/관찰가능성 PDF 19 + 공식문서 MD 2
└── content_data/docs-podman-io-en-stable/         # [UN 2파일] docs-podman-io-en-stable-1page.md, index.json
```

#### 5.3 핵심·보안·정책·CI·TLA+·스크립트 개별 파일 역할·동작·입출력 표

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`.checkov.yaml`](file:///Users/coralstay/githubs/freeride/devOps-LifeCycle/.checkov.yaml) | Checkov IaC 보안 정책 | `modules/`, `bootstrap/`, `live/` 대상 Terraform 그래프 보안 점검 (`scenarios/` 제외, soft-fail 리포트) | `*.tf` 파일 | 보안 취약점 진단 리포트 |
| [`.trivy.yaml`](file:///Users/coralstay/githubs/freeride/devOps-LifeCycle/.trivy.yaml) | Trivy IaC·시크릿 스캔 | `misconfig`·`secret` 스캐너 활성화(`CRITICAL`/`HIGH`/`MEDIUM`, `scenarios/` 제외, CI 비차단 가시화) | 저장소 파일 트리 | 오설정·시크릿 탐지 결과 |
| [`.gitleaks.toml`](file:///Users/coralstay/githubs/freeride/devOps-LifeCycle/.gitleaks.toml) | 시크릿 유출 차단 설정 | gitleaks 기본 규칙 상속 + `.terraform/**`·`.terraform.lock.hcl` 오탐 허용 목록 지정 | Git 커밋·파일 diff | 유출 시크릿 탐지 및 CI 차단 |
| [`.tflint.hcl`](file:///Users/coralstay/githubs/freeride/devOps-LifeCycle/.tflint.hcl) | TFLint AWS 규칙 | `terraform recommended` + `tflint-ruleset-aws 0.35.0` 활성화, 네이밍·변수/출력 문서화·타입 강제 | `*.tf` | HCL 린트 경고/오류 |
| [`.terraform-docs.yml`](file:///Users/coralstay/githubs/freeride/devOps-LifeCycle/.terraform-docs.yml) | IaC 문서 자동 주입 설정 | `variables.tf`·`outputs.tf`를 파싱해 `README.md`의 `BEGIN_TF_DOCS` 마커 사이를 마크다운 표로 갱신 | `main.tf`, `variables.tf`, `outputs.tf` | 갱신된 모듈 `README.md` |
| [`.pre-commit-config.yaml`](file:///Users/coralstay/githubs/freeride/devOps-LifeCycle/.pre-commit-config.yaml) | 커밋 전 품질 훅 | `terraform_fmt`, `terraform_validate`, `terraform_tflint`, `terraform_docs`, `trivy`, `checkov`, `gitleaks` 순차 실행 | 스테이징된 변경 파일 | 포맷·문서 갱신 및 커밋 허용/차단 |
| [`infracost.yml`](file:///Users/coralstay/githubs/freeride/devOps-LifeCycle/infracost.yml) | 클라우드 비용 추정 설정 | `live/example-dev` 실배포 스택의 월간 AWS 비용 산출·PR diff 기준 정의 (`scenarios/` 의도적 제외) | `live/example-dev/*.tf` | 비용 분석 표 / `infracost.json` |
| [`.tool-versions`](file:///Users/coralstay/githubs/freeride/devOps-LifeCycle/.tool-versions) · [`.claude-code-agile-hooks.json`](file:///Users/coralstay/githubs/freeride/devOps-LifeCycle/.claude-code-agile-hooks.json) · [`AGENTS.md`](file:///Users/coralstay/githubs/freeride/devOps-LifeCycle/AGENTS.md) | 툴 버전 · 에이전트 거버넌스 | 11종 DevOps CLI 버전 선언, 인간 서명자 지정, `backlog` CLI 강제 지침 | 도구 설치기 · AI 에이전트 | 일관된 도구 버전·태스크 운영 |
| [`.github/workflows/terraform-ci.yml`](file:///Users/coralstay/githubs/freeride/devOps-LifeCycle/.github/workflows/terraform-ci.yml) | Terraform PR 품질 CI (167L) | `modules/`·`scenarios/`·`live/`·`policy/` PR마다 9단계 게이트(gitleaks~conftest~infracost~plan 코멘트) 실행; `apply` 절대 미수행 | Pull Request diff, AWS OIDC(plan 전용) | PR 코멘트(plan·비용 diff) 및 상태 체크 |
| [`.github/workflows/loadtest.yml`](file:///Users/coralstay/githubs/freeride/devOps-LifeCycle/.github/workflows/loadtest.yml) · [`.github/CODEOWNERS`](file:///Users/coralstay/githubs/freeride/devOps-LifeCycle/.github/CODEOWNERS) | 수동 k6 워크플로 · 코드 소유권 | 권한 있는 사용자가 수동 입력한 `target_url`에 AWS 자격증명 없이 k6 스모크/부하 테스트 실행 | `workflow_dispatch` 입력(`target_url`, `smoke_test`) | k6 지연/에러율 SLO 통과 여부 |
| [`policy/s3_public_access.rego`](file:///Users/coralstay/githubs/freeride/devOps-LifeCycle/policy/s3_public_access.rego) | OPA 하드 가드레일 (`deny`) | `aws_s3_bucket_public_access_block` 4개 플래그(`block_public_acls` 등) 중 하나라도 `false`면 CI 실패 | `terraform show -json` (`plan.json`) | `deny` 위반 메시지 + 비-0 종료코드 |
| [`policy/required_tags.rego`](file:///Users/coralstay/githubs/freeride/devOps-LifeCycle/policy/required_tags.rego) | OPA 태깅 거버넌스 (`warn`) | 7대 AWS 리소스(`vpc`, `s3`, `db`, `ecs`, `eks`, `lambda`, `dynamodb`)에 `Project` 태그 누락 시 경고 출력 | `plan.json` | `warn` 안내 메시지 (CI 비차단) |
| [`bootstrap/{main,variables,outputs,providers,versions}.tf`](file:///Users/coralstay/githubs/freeride/devOps-LifeCycle/bootstrap/main.tf) | 원격 상태 부트스트랩 | `modules/s3-bucket`을 호출해 버전관리 활성·`force_destroy=false` S3 상태 버킷(네이티브 락) 1회 생성 | `state_bucket_name` 변수 | 원격 State S3 버킷 ARN/이름 |
| [`live/example-dev/{main,backend,variables,outputs,providers,versions}.tf`](file:///Users/coralstay/githubs/freeride/devOps-LifeCycle/live/example-dev/main.tf) · [`SLO.md`](file:///Users/coralstay/githubs/freeride/devOps-LifeCycle/live/example-dev/SLO.md) | 실배포 예제 스택 · SLO 명세 | `modules/vpc` + `modules/s3-bucket` 최소 배포 스택 및 가용성 99.9%·p99 300ms·에러버짓 43분 동결 정책 정의 | `name`, `availability_zones`, S3 백엔드 | 배포된 AWS VPC/S3 및 SLO 기준 |
| [`tools/loadtest/basic-load.js`](file:///Users/coralstay/githubs/freeride/devOps-LifeCycle/tools/loadtest/basic-load.js) | k6 부하 테스트 스크립트 | `steady_state`(20 VU) + `spike`(10초 내 500 VU 급증) 시나리오로 `SLO.md` p99·에러율 임계값 검증 | `TARGET_URL` 환경변수 | k6 메트릭 요약 및 SLO 위반 시 비-0 종료 |
| [`scripts/{help,locate,reset,run,snippets,test}.sh`](file:///Users/coralstay/githubs/freeride/devOps-LifeCycle/scripts) *(6개)* | `doctree` 표준 실습 툴체인 | `handcrafted-java`와 동일한 6종 셸 스크립트(`practice/docs-podman-io-en-stable/` 실행·채점·리셋·추적·스니펫 검색) | 실습 폴더/키워드/옵션 | 실행 출력·채점 결과·경로 목록 |
| `modules/<name>/{main,variables,outputs,versions}.tf` · `README.md` · `Lesson-and-learn.md` · `tests/*.tftest.hcl` | AWS 단일 리소스 모듈 (36종) | 최소 기본값 + `precondition`/`postcondition` 불변식 포함 AWS 리소스 선언 및 학습 회고·네이티브 테스트 | 모듈 입력 변수 | AWS 리소스 및 출력값(ID/ARN 등) |
| `scenarios/<name>/{main,variables,outputs,versions}.tf` · `README.md` · `Lesson-and-learn.md` · (`src/handler.py`, `providers.tf`) | AWS 아키텍처 레시피 (30종) | 여러 `modules/*`를 조합해 실전 클라우드 아키텍처 패턴을 선언(단독 배포용이 아닌 복사·참조 레시피) | 필수 변수(일부 무기본값) | 조합 아키텍처 그래프 및 출력 |
| `specs/<scenario>/spec.{tla,cfg}` *(30쌍)* · `specs/modules/<module>/spec.{tla,cfg}` *(36쌍)* | TLA+ 정형 명세 (66쌍) | 시나리오 런타임 상태 전이·안전/활성 속성(예: `NoResurrection`) 및 모듈 입력→API연산→후행조건을 TLC로 모델 체킹 | `.tla-tools/tla2tools.jar -config spec.cfg spec.tla` | 상태 공간 탐색 결과 (`No error` 또는 반례 트레이스) |

#### 5.4 36개 AWS Terraform 모듈 · 30개 AWS 시나리오 전수 목록

- **36개 AWS Terraform 모듈 (`modules/` ↔ `specs/modules/` 1:1 36쌍 완비)**:
  - **네트워크·엣지 (6)**: `vpc` *(+`.tftest.hcl`)*, `vpc-endpoints`, `alb`, `cloudfront`, `route53`, `waf-shield`
  - **보안·ID·거버넌스 (6)**: `acm`, `iam`, `iam-github-oidc` *(+`.tftest.hcl`)*, `kms`, `organizations-landing-zone`, `secrets-manager`
  - **컴퓨트·컨테이너·서버리스 (7)**: `api-gateway`, `codedeploy`, `ec2`, `ecr`, `ecs-service`, `eks`, `lambda`
  - **스토리지·DB·캐시 (6)**: `aws-backup`, `dynamodb`, `elasticache-redis`, `rds-postgres`, `redshift`, `s3-bucket` *(+`.tftest.hcl`)*
  - **메시징·이벤트·워크플로 (5)**: `amazon-mq`, `eventbridge`, `msk-kafka`, `sns-sqs`, `step-functions`
  - **데이터·분석·AI/ML·관찰가능성 (6)**: `athena`, `bedrock-opensearch`, `dms`, `glue`, `observability`, `sagemaker`
- **30개 AWS 아키텍처 시나리오 (`scenarios/` ↔ `specs/<scenario>/` 1:1 30쌍 완비)**:
  - **웹·컨테이너·트래픽·배포 (9)**: `standard-web`, `static-site-cdn`, `ecs-fargate-microservices`, `eks-multi-tenant-cluster`, `blue-green-deployment`, `canary-deployment`, `high-traffic-spike`, `cost-optimized-spot-fleet`, `multi-tenant-saas`
  - **서버리스·이벤트·배치·캐싱 (7)**: `serverless-api` *(+`src/handler.py`)*, `event-driven-microservices` *(+`src/handler.py`)*, `scheduled-batch-jobs` *(+`src/handler.py`)*, `pub-sub-fanout`, `read-heavy-caching`, `session-store`, `real-time-streaming`
  - **데이터·분석·ML/AI (7)**: `cdc-pipeline`, `data-lake`, `data-warehouse`, `etl-batch`, `llm-rag-service`, `ml-realtime-inference`, `ml-training-pipeline`
  - **보안·랜딩존·재해복구·관찰가능성 (7)**: `zero-trust-edge`, `private-vpc-only`, `multi-account-landing-zone`, `multi-region-active-active` *(+`providers.tf`)*, `disaster-recovery-pilot-light`, `backup-restore-baseline`, `observability-only-baseline`

---

### 6. [`coding-style-refactoring-principles`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles)

#### 6.1 개요 및 Git 추적 vs 로컬 파일 분포

- **원격 저장소**: `git@github.com:coralstay/coding-style-refactoring-principles.git` (`main` @ `0e124f0`, `2026-11-12`, 워킹 트리 clean)
- **핵심 성격**: 소프트웨어 엔지니어링 **9대 고전 명저(501 카타)** + **4대 도메인 실전 리팩터링 카타 뱅크(8 카타)** = <strong>총 509개 다국어 카타(TypeScript 7.x, Java 25, Python 3.14+, C++17/20)</strong>를 `scripts/run.sh` 단일 통합 실행기로 0.1초 실행·채점하고, `context/`에 Claude·Cursor·Copilot·Gemini 주입용 범용 코딩 규율을 자산화한 저장소.
- **디렉터리 구조 특이점**: `tracks/01_code_complete` ~ `tracks/10_refactoring_katas` 10개 항목은 모두 `../practice/<slug>`를 가리키는 **상대 경로 심볼릭 링크**입니다(`tracks/` 경로와 `practice/` 경로 모두 동일 실물을 가리킴).

| 구분 | 최상위 경로 | Git 추적 파일 | 디스크 총 파일 | 비고 |
| :--- | :--- | --: | --: | :--- |
| **① Git 추적** | `(root)` | 10 | 11 | 추적 10 + 로컬 `contents-overview-tocs.md` (82 KB 무축약 목차) |
| **① Git 추적** | `context/` | 7 | 7 | `.cursorrules`, `copilot-instructions.md`, `UNIVERSAL_CODING_RULES.md`, 4대 도메인 심화 모듈 |
| **① Git 추적** | `scripts/` | 25 | 65 | 추적 25(`data/` 5 포함) + 로컬 26(`contents_data/` 11, `katas_expansion/` 11, OCR/TOC/패치 4) + `__pycache__` 14 |
| **① Git 추적** | `tips/` | 6 | 6 | `snippets.md`, `snippets_registry.json`, 블로그 포스트 4편 |
| **① Git 추적** | `tracks/` | 11 | 1 *(+심볼릭링크 10)* | `tracks/README.md` 1 + `../practice/*` 심볼릭 링크 10 |
| **①+② 혼합** | `practice/` | 1,558 | 3,210 | 추적: 509카타의 `main.*`·`test.*`·`PITFALLS.md`·`bad/good_code.cpp`; 로컬: `README.md`·`.skeleton/*`·Java `.class`(118) |
| **② 로컬 전용** | `docs/` · `contents/` · `.vscode/` | 0 | 239 + 9 + 1 = 249 | `docs/`(메타 JSON/MD 5 + `.ocr-cache/` 234) + 9권 PDF + `.vscode/tasks.json` |
| **합계** | — | **1,617** | **3,543** | `.git/` 제외 실측치 |

#### 6.2 최하단 말단 파일 포함 `tree` 구조

```text
coding-style-refactoring-principles/               # [Git 추적 1,617개 | 디스크 3,543개]
├── .gitignore                                     # [TR] 빌드산출물(*.class,*.out), contents/, docs/, README/skeleton 제외
├── .mailmap                                       # [TR] 전역 Git 저자 매핑 안내
├── .source-header.json                            # [TR] source-header 린트 포함/제외 규칙
├── AGENTS.md                                      # [TR] AI 페어 프로그래밍 폐쇄 루프 지침
├── CHEATSHEET.md                                  # [TR] CLI·테스트 스타일·리팩터링 트레이드오프·런타임 1장 치트시트
├── GEMINI.md                                      # [TR] Gemini 어시스턴트 전용 언어버전·테스트·리팩터링 지침
├── LICENSE                                        # [TR] AGPL-3.0 전문
├── PRACTICE_GUIDE.md                              # [TR] 다국어 수련 폐쇄 루프 가이드
├── PROJECT_STRUCTURE.md                           # [TR] 저장소 아키텍처·디렉터리 트리 상세 설계서
├── README.md                                      # [TR] 9대 명저 501카타 + 4대 도메인 카타 뱅크 개요
├── contents-overview-tocs.md                      # [UN] 9대 명저 원서/OCR 대조 무축약 마스터 목차 (82 KB)
├── .vscode/tasks.json                             # [UN] VS Code 현재 카타 Run/Test 태스크 단축 연결
├── context/                                       # [TR 7파일] AI 코딩 어시스턴트 주입용 9대 명저 원칙 팩
│   ├── .cursorrules                               # [TR] Cursor IDE 주입용 핵심 원칙
│   ├── UNIVERSAL_CODING_RULES.md                  # [TR] Claude/ChatGPT/Windsurf 범용 시스템 프롬프트 지침
│   ├── .github/copilot-instructions.md            # [TR] GitHub Copilot 저장소 지침
│   └── modules/
│       ├── module_01_code_quality_and_contracts.md       # [TR] 코드 품질·계약·마이크로 설계
│       ├── module_02_unit_testing_and_tdd.md             # [TR] 단위 테스트·TDD·검증 (Khorikov/Beck/Langr)
│       ├── module_03_refactoring_mechanics_and_smells.md # [TR] 리팩터링 절차·24대 코드 악취 (Fowler)
│       └── module_04_evolutionary_patterns_and_legacy.md # [TR] 패턴 진화·레거시 Seam/Sprout (Kerievsky/Feathers)
├── tips/                                          # [TR 6파일] 스니펫 Record + 8대 얼개 블로그 포스트 4편
│   ├── snippets.md                                # [TR] 8건(PENDING_REVIEW) 스니펫 대시보드
│   ├── snippets_registry.json                     # [TR] 8건 SHA-256 검증 상태 Record
│   └── posts/
│       ├── 2026-10-25-encapsulate_collection.md          # [TR] Encapsulate Collection 리팩터링 포스트
│       ├── 2026-10-25-humble_object_pure_calculation.md  # [TR] Humble Object 순수 계산 분리 포스트
│       ├── 2026-10-25-legacy_seam_interface.md           # [TR] 레거시 Seam 인터페이스 분리 포스트
│       └── 2026-10-25-money_value_object.md              # [TR] TDD 삼각측량 Money 값 객체 포스트
├── scripts/                                       # [TR 25 + UN 26 소스 + UN 14 pyc = 65파일]
│   ├── apply_file_frontmatter.py                  # [TR] practice/ 말단 파일 source-header 멱등 주입기
│   ├── cxx_wrapper.sh                             # [TR] C++ [[snippet]]/@snippet 공백 치환 g++ 래퍼
│   ├── generate_all_contents.py                   # [TR] contents_data → tracks/ 스캐폴드 생성 + 4언어 구문 검증
│   ├── generate_katas.py                          # [TR] scripts/data → practice/10_refactoring_katas 생성 + C++17 검증
│   ├── generate_missing_content_katas.py          # [TR] katas_expansion 확장 카타 일괄 기록 생성기
│   ├── generate_testing_and_refactoring_metadata.py # [TR] 테스트/리팩터링 트레이드오프 메타 JSON·MD 생성기
│   ├── generate_tree_metadata.py                  # [TR] 무축약 목차 ↔ 카타 대조 → docs/TREE_METADATA.{json,md}
│   ├── generate_unabbreviated_tocs.py             # [UN] docs/.ocr-cache → contents-overview-tocs.md 생성기 (1,439L)
│   ├── header_keep.py                             # [TR] 재생성 시 source-header 보존 도우미
│   ├── help.sh                                    # [TR] CLI 치트시트 출력
│   ├── locate.py · locate.sh                      # [TR] 도서·파트·챕터·카타·원서페이지 카드/트리 네비게이터
│   ├── ocr_cache.py · ocr_pdf.swift               # [UN] docs/.ocr-cache 목차 OCR 파이프라인
│   ├── patch_missing_chapters.py                  # [UN] 누락 챕터 카타 일괄 보충 패치 스크립트 (779L)
│   ├── reset.sh                                   # [TR] main.*/test.* → .skeleton/ 복원
│   ├── run.sh                                     # [TR] C++/TS/Java/Python 자동감지 통합 실행·테스트기 (--test)
│   ├── snippets.py · snippets.sh                  # [TR] @snippet 추출·검증·블로그 발행·린트 CLI 및 래퍼
│   ├── sync_all.sh                                # [TR] 4단계(프론트매터→트리검증→메타검증→스니펫) 마스터 동기화
│   ├── test.sh                                    # [TR] run.sh --test 전용 채점 진입점
│   ├── test_apply_file_frontmatter.py             # [TR] apply_file_frontmatter.py unittest
│   ├── test_header_keep.py                        # [TR] header_keep.py unittest
│   ├── validate_content_data.py                   # [TR] docs/ 3대 JSON 메타(1,301노드) + tracks/ 카타 무결성 검증기
│   ├── data/                                      # [TR 5파일] 10_refactoring_katas 4대 도메인 카타 데이터
│   │   └── {__init__.py, cat01_code_quality.py, cat02_unit_testing.py, cat03_refactoring_smells.py, cat04_legacy_and_patterns.py}
│   └── contents_data/                             # [UN 22파일] 9대 명저 ITEMS + 레지스트리 + 확장 카타 데이터
│       ├── {__init__.py, content01_code_complete.py ~ content09_junit_action.py, content_metadata_registry.py}
│       └── katas_expansion/{__init__.py, batch2_expansion.py, batch3_expansion.py, content01~03·05~09_expansion.py}
├── tracks/                                        # [TR 11항목] README.md + 10개 심볼릭 링크(`../practice/01..10_*`)
├── docs/                                          # [UN 239파일]
│   ├── {CONTENT_METADATA_AND_TOC.json, TESTING_AND_REFACTORING_METADATA.{json,md}, TREE_METADATA.{json,md}}
│   └── .ocr-cache/{bin/ocr_pdf, 01_code_complete_toc/ ~ 09_junit_in_action_toc/} (234파일)
├── contents/                                      # [UN 9파일] 9대 명저 원서 PDF
├── content_data/                                  # [UN] 빈 디렉터리
└── practice/                                      # [TR 1,558 + UN 1,652 = 3,210파일 | 10트랙 509카타]
    ├── 01_code_complete/01_welcome_to_construction/01_core_example/  # [대표 ①: 9대 명저 표준 카타 (C++/TS/Java/Py)]
    │   ├── {PITFALLS.md, main.cpp, test.cpp}      # [TR] (언어별 main.ts/test.ts, Main.java/Test.java, main.py/test.py)
    │   └── {README.md, .skeleton/{main.cpp, test.cpp}}  # [UN]
    └── 10_refactoring_katas/01_code_quality/01_make_code_hard_to_misuse/  # [대표 ②: 4-File Formula 리팩터링 카타]
        ├── {PITFALLS.md, bad_code.cpp, good_code.cpp, main.cpp, test.cpp} # [TR 5파일]
        └── {README.md, .skeleton/{main.cpp, test.cpp}}                    # [UN]
```

#### 6.3 루트·`context/`·`scripts/`·`tips/`·말단 파일 역할·동작·입출력 표

##### (1) 루트·`context/`·`tips/`·`tracks/` 개별 파일

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`AGENTS.md`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/AGENTS.md) · [`GEMINI.md`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/GEMINI.md) · [`CHEATSHEET.md`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/CHEATSHEET.md) | AI 지침 · 1장 치트시트 | 9대 명저 501카타 폐쇄 루프, 테스트 스타일, 리팩터링 트레이드오프, 4언어 런타임 표준 요약 | AI 에이전트 · 학습자 | 일관된 코드·테스트·리팩터링 가이드 |
| [`README.md`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/README.md) · [`PRACTICE_GUIDE.md`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/PRACTICE_GUIDE.md) · [`PROJECT_STRUCTURE.md`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/PROJECT_STRUCTURE.md) | 개요·실습·설계서 | 저장소 비전, 실행/채점 워크플로, 디렉터리 설계 의도 명세 | 학습자·기여자 열람 | 온보딩 및 아키텍처 기준 |
| [`contents-overview-tocs.md`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/contents-overview-tocs.md) *(UN)* | 9대 명저 무축약 마스터 목차 | 9권 원서 PDF·OCR 캐시를 전수 대조한 173장·1,072절 무축약 목차 | `generate_unabbreviated_tocs.py` | `generate_tree_metadata.py` 파싱 입력 |
| [`context/.cursorrules`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/context/.cursorrules) · [`context/.github/copilot-instructions.md`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/context/.github/copilot-instructions.md) · [`context/UNIVERSAL_CODING_RULES.md`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/context/UNIVERSAL_CODING_RULES.md) | AI 도구별 코딩 규율 팩 | Cursor·Copilot·Claude/ChatGPT에 주입해 테스트 선행, 리팩터링 내성, Fail-Fast, 불변성, 24대 악취, Seam 원칙 강제 | IDE/LLM 시스템 컨텍스트 | 규율 준수 코드 생성·리뷰 |
| [`context/modules/module_01..04_*.md`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/context/modules) *(4개)* | 4대 도메인 심화 컨텍스트 | ① 코드 품질·계약, ② 단위 테스트·TDD, ③ 리팩터링·악취, ④ 진화적 패턴·레거시 심화 원칙 제공 | 도메인별 작업 컨텍스트 | 심화 설계·리팩터링 기준 |
| [`tips/snippets.md`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/tips/snippets.md) · [`tips/snippets_registry.json`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/tips/snippets_registry.json) · [`tips/posts/*.md`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/tips/posts) *(6개)* | 스니펫 Record · 블로그 4편 | `10_refactoring_katas`에서 추출한 8건 스니펫 SHA-256 레지스트리 + 8대 얼개 기술 블로그 포스트 4편 | `scripts/snippets.py` | 스니펫 검증 대시보드 · 블로그 포스트 |
| [`tracks/README.md`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/tracks/README.md) · `tracks/01..10_*` *(심볼릭 링크 10개)* | 트랙 진입점 별칭 | 10개 트랙 경로를 `../practice/<slug>`로 연결해 구 `tracks/` 명령어와 `practice/` 표준 구조 양립 | `run.sh`, `test.sh`, `locate.sh` | 동일 카타 실물 경로 해석 |
| [`.vscode/tasks.json`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/.vscode/tasks.json) *(UN)* | VS Code 실행/테스트 태스크 | 현재 열린 카타 폴더(`${fileDirname}`)에 `./scripts/run.sh`·`./scripts/test.sh`를 기본 빌드/테스트 단축키로 바인딩 | VS Code 빌드/테스트 실행 | 터미널 즉시 실행·채점 |

##### (2) `scripts/` 전체 개별 파일 (추적 25개 + 로컬 26개 소스)

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`scripts/run.sh`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/run.sh) | 4개 언어 통합 고속 실행기 | 폴더 내 파일 확장자(`main.cpp`, `main.ts`, `Main.java`, `main.py`)를 자동 감지해 `cxx_wrapper.sh`+`g++`/`clang++`, Node/TS, `javac`/`java`, `python3`로 실행 또는 `--test` 채점 | `<카타_폴더_경로> [--test]` | 프로그램 stdout 또는 `[ PASS ]`/`[ FAIL ]` |
| [`scripts/test.sh`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/test.sh) | 단위 테스트 전용 래퍼 | 대상 카타 폴더를 `scripts/run.sh <dir> --test`로 위임 실행 | `<예제_폴더_경로>` | 테스트 PASS/FAIL 및 종료코드 |
| [`scripts/cxx_wrapper.sh`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/cxx_wrapper.sh) | C++ 스니펫 투명 래퍼 | `[[snippet]]`/`@snippet` 태그를 동일 길이 공백으로 치환한 임시 소스를 컴파일러에 전달 | `<compiler> <args> <src.cpp>` | 컴파일 산출물 (줄번호 보존) |
| [`scripts/locate.sh`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/locate.sh) · [`scripts/locate.py`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/locate.py) | 위치·목차 네비게이터 | 경로나 키워드로 도서·파트·챕터·카타·원서 페이지·실행 명령을 카드 박스나 목차 트리로 출력 | `[경로\|키워드\|--tree]` | 카드 박스 / 9대 명저 트리 stdout |
| [`scripts/reset.sh`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/reset.sh) · [`scripts/help.sh`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/help.sh) | 스켈레톤 리셋 · 치트시트 | `.skeleton/` 사본으로 `main.*`/`test.*` 복원 / 전체 CLI 명령어 요약 출력 | `<폴더>` / 없음 | 초기화된 카타 / 도움말 stdout |
| [`scripts/snippets.sh`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/snippets.sh) · [`scripts/snippets.py`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/snippets.py) | 스니펫·블로그 관리자 | `@snippet` 코드 추출, 레지스트리 등록, 사람 검증(`--verify`), 마크다운/블로그 포스트 발행, 린트 수행 | `practice/**`, `tips/snippets_registry.json` | `tips/snippets.md`, `snippets_registry.json`, `tips/posts/*.md` |
| [`scripts/sync_all.sh`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/sync_all.sh) | 4단계 마스터 동기화기 | ① 프론트매터 동기화 → ② 목차 트리 검증 → ③ 메타데이터 검증 → ④ `tips/` 스니펫·블로그 갱신 일괄 실행 | 저장소 전체 | 동기화된 헤더·메타·팁 + 감사 로그 |
| [`scripts/apply_file_frontmatter.py`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/apply_file_frontmatter.py) · [`scripts/header_keep.py`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/header_keep.py) | 프론트매터 주입 · 헤더 보존 | `practice/` 말단 파일(C++/TS/Java/Py/Sh/Md)에 `source-header` 멱등 주입(`tracks/` 심볼릭링크 중복 제외) 및 재생성 시 헤더 보존 | `practice/**` | 정규화·보존된 헤더 |
| [`scripts/test_apply_file_frontmatter.py`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/test_apply_file_frontmatter.py) · [`scripts/test_header_keep.py`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/test_header_keep.py) | 생성기 자체 unittest | 프론트매터 변환·제외 규칙(`practice/**/main.*`, `README.md`)·`keep_header` 멱등성 검증 | 임시 파일 픽스처 | unittest PASS/FAIL |
| [`scripts/generate_all_contents.py`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/generate_all_contents.py) | 9대 명저 기본 생성기 | `scripts/contents_data/`의 `ITEMS`로 `tracks/` 아래 `README`·`main`·`test` 스캐폴드 생성 및 4개 언어 구문 전수 검증 | `scripts/contents_data/content01..09_*.py` | `practice/01..09_*/**` |
| [`scripts/generate_missing_content_katas.py`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/generate_missing_content_katas.py) | 확장 카타 생성기 | `katas_expansion/` 확장 카타 데이터를 `tracks/` 아래 `main`·`test`·`README`로 일괄 기록 | `scripts/contents_data/katas_expansion/*.py` | 추가 확장 카타 파일 |
| [`scripts/generate_katas.py`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/generate_katas.py) + [`scripts/data/{__init__,cat01..04}.py`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/data) *(6개)* | 4-File Formula 카타 생성기 | 4대 도메인(`cat01`~`cat04`) 데이터로 `practice/10_refactoring_katas/`의 `bad_code.cpp`, `good_code.cpp`, `main.cpp`, `test.cpp`, `README.md` 생성 + C++17 검증 | `scripts/data/cat01..04_*.py` | `practice/10_refactoring_katas/**` (8카타) |
| [`scripts/generate_tree_metadata.py`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/generate_tree_metadata.py) | 트리 메타데이터 생성기 | `contents-overview-tocs.md` 파싱 + `tracks/` 카타 대조 → 1,301개 계층 노드 JSON/MD 내보내기 | `contents-overview-tocs.md`, `tracks/**` | `docs/TREE_METADATA.{json,md}` |
| [`scripts/generate_testing_and_refactoring_metadata.py`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/generate_testing_and_refactoring_metadata.py) | 테스트·리팩터링 메타 생성기 | 테스트 적용 원리·리팩터링 트레이드오프 상수 테이블을 구조화 JSON/MD로 직렬화 | 내장 공학 메타 상수 | `docs/TESTING_AND_REFACTORING_METADATA.{json,md}` |
| [`scripts/validate_content_data.py`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/validate_content_data.py) | 메타·카타 무결성 검증기 | `docs/` 3종 JSON(9대 명저 173장·1,072절·1,301노드) 스키마 및 `tracks/` 카타 파일 존재 전수 검증 | `docs/*.json`, `tracks/**` | 검증 리포트 및 종료코드 |
| `scripts/generate_unabbreviated_tocs.py` · `ocr_cache.py` · `ocr_pdf.swift` · `patch_missing_chapters.py` *(UN, 4개)* | 로컬 OCR·목차·보충 도구 | PDF 목차 OCR(`docs/.ocr-cache/`), 무축약 목차 생성(`contents-overview-tocs.md`), 누락 챕터 패치 | `contents/*.pdf`, `docs/.ocr-cache/` | `contents-overview-tocs.md`, 보충 카타 |
| `scripts/contents_data/{content01..09_*.py, content_metadata_registry.py, katas_expansion/*}` *(UN, 22개)* | 도서별 `ITEMS`·확장 데이터 | 9대 명저별 챕터·절·페이지·다국어 예제 데이터 및 레지스트리(`docs/CONTENT_METADATA_AND_TOC.json` 익스포트) | 원서/OCR 정제 | `generate_*` 입력 · 메타 JSON |

#### 6.4 9대 명저 + 4대 도메인 카타 뱅크 전수 목록 및 다국어 분포 (`practice/` ↔ `tracks/`)

| 트랙 (`practice/` · `tracks/`) | 원서 / 도메인 | 주 실습 언어 | 카타 수 (`.skeleton` 제외) | Git 추적 파일 | 디스크 총 파일 | 카타 파일 템플릿 |
| :--- | :--- | :--- | --: | --: | --: | :--- |
| `01_code_complete` | Code Complete 2 (`Code-Complete-2.pdf`) | **C++** (`.cpp`) | 87 | 261 | 522 | `main.cpp`, `test.cpp`, `PITFALLS.md` (+로컬 `README.md`, `.skeleton/`) |
| `02_good_code_bad_code` | 굿 코드, 배드 코드 (`굳코드-배드코드.pdf`) | **TypeScript** (`.ts`) | 69 | 207 | 414 | `main.ts`, `test.ts`, `PITFALLS.md` (+로컬 `README.md`, `.skeleton/`) |
| `03_refactoring_2nd` | 리팩터링 2판 (`리팩터링-2판.pdf`) | **TypeScript** (`.ts`) | 72 | 216 | 432 | `main.ts`, `test.ts`, `PITFALLS.md` (+로컬 `README.md`, `.skeleton/`) |
| `04_refactoring_to_patterns` | 패턴을 활용한 리팩토링 (`패턴을-활용한-리팩토링.pdf`) | **Java** (`.java`) | 29 | 87 | 174 | `Main.java`, `Test.java`, `PITFALLS.md` (+로컬 `README.md`, `.skeleton/`) |
| `05_legacy_code` | 레거시 코드 활용 전략 (`레거시코드활용전략.pdf`) | **C++** (`.cpp`) | 70 | 210 | 420 | `main.cpp`, `test.cpp`, `PITFALLS.md` (+로컬 `README.md`, `.skeleton/`) |
| `06_tdd` | 테스트 주도 개발 (`테스트-주도-개발.pdf`) | **Java + Python** (1부 Java 54, 2부 Py 55) | 47 | 156 | 342 | `Main.java`/`Test.java` 또는 `main.py`/`test.py` + `PITFALLS.md` |
| `07_unit_testing` | 단위 테스트 (`유닛-테스팅-단위-테스트.pdf`) | **TypeScript** (`.ts`) | 32 | 96 | 192 | `main.ts`, `test.ts`, `PITFALLS.md` (+로컬 `README.md`, `.skeleton/`) |
| `08_pragmatic_unit_testing` | 자바와 JUnit을 활용한 실용주의 단위 테스트 | **Java** (`.java`) | 48 | 144 | 367 | `Main.java`, `Test.java`, `PITFALLS.md` *(+로컬 컴파일 `.class`)* |
| `09_junit_in_action` | JUnit in Action 3rd (`Junit-In-Action-3th.pdf`) | **Java** (`.java`) | 47 | 141 | 282 | `Main.java`, `Test.java`, `PITFALLS.md` (+로컬 `README.md`, `.skeleton/`) |
| `10_refactoring_katas` | 4대 도메인 실전 카타 뱅크 (`01_code_quality`~`04_legacy_and_patterns`) | **C++** (`.cpp`) | 8 | 40 | 65 | **4-File Formula**: `bad_code.cpp`, `good_code.cpp`, `main.cpp`, `test.cpp`, `PITFALLS.md` (+로컬 `README.md`, `.skeleton/`) |
| **합계** | **9대 명저 (501) + 4대 도메인 카타 뱅크 (8)** | **4개 언어 (C++·TS·Java·Py)** | **509** | **1,558** | **3,210** | — |

---

### 7. 6개 저장소 횡단 관찰 및 구조적 특이사항 요약

1. **Git 추적 경계와 로컬 물질화 규모의 극명한 대비**:
   - `handcrafted-cpp`(추적 56 vs 디스크 84,506)와 `handcrafted-python`(추적 340 vs 디스크 302,574)은 Git 저장소를 경량 엔진·규약 중심으로 유지하면서 로컬에 수만~수십만 개 카타·OCR/VLM 캐시·빌드 산출물을 재생성하는 **생성기-중심(Scaffold Engine) 극단형**입니다.
   - 반대로 `coding-style-refactoring-principles`(추적 1,617 / 디스크 3,543)와 `devOps-LifeCycle`(추적 1,064 / 디스크 1,232)은 실습 코드·IaC·TLA+·Backlog 자체가 Git에 직접 버전 관리되는 **아티팩트-추적형**입니다.
2. **성숙도 격차**:
   - **최고 성숙(파이프라인·자동검증 완비)**: `handcrafted-python`(39개 5계층 엔진 모듈 + 82편 학술 추적 + 15권 18,179카타 0오류 감사 + `doctree` 위임 진행 중), `devOps-LifeCycle`(36모듈·30시나리오·66쌍 TLA+·OPA·9단계 PR CI), `coding-style-refactoring-principles`(509 다국어 카타 + AI 컨텍스트 팩), `handcrafted-cpp`(2,590 카타 + Fast-path GTest + 3,686 심볼 색인).
   - **중간 성숙(멀티 DBMS 컨테이너 완비, 일부 도서 1카타 시드)**: `databases`(4대 OCI DB 컨테이너·7대 DBMS 문서 완비, 1~3권에 31카타 집중, 4~8·13·16~18권은 각 1카타 시드).
   - **초기 골격 단계**: `handcrafted-java`(총 105파일; JLS 25 Ch01~Ch19 스텁과 스타터 카타 1개만 존재하며 `contents/`·`content_data/` 5대 도메인 폴더와 `.opensource/Pro-Spring-7/`은 빈 상태).
3. **`doctree` 통합 수렴 중**:
   - `handcrafted-python`의 워킹 트리 변경 11건(`scripts/handcrafted/` 8개 모듈의 `doctree.pipeline.*` 위임, `ocr_pdf*` 삭제, `.doctree-track.yaml` 신설)은 개별 저장소에 중복 존재하던 OCR/VLM/구조화/스니펫 도구를 형제 저장소 [`../doctree`](file:///Users/coralstay/githubs/freeride/doctree)로 수렴시키는 현재 진행형 리팩터링의 직접 증거입니다.

---


<!-- BEGIN PART 05: maps/05-toy-project-ops-and-troubleshooting.md -->

## 05. toy-project · upkeep · troubleshooting 구조 및 파일 역할 맵

- **작성일**: `2026-11-22`
- **상위 인덱스**: [`../README.md`](./README.md)
- **대상 저장소 (100% Read-Only)**:
  1. [`toy-project/react-next-spring-postgresql-terraform-aws`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws)
  2. [`upkeep`](file:///Users/coralstay/githubs/upkeep)
  3. [`troubleshooting`](file:///Users/coralstay/githubs/troubleshooting)
- **전수 조사 범위 및 제외 기준**:
  - 모든 3개 저장소의 **Git 추적 소스·설정·Terraform·k8s·스크립트·런북·테스트·문서·백로그 말단 파일 100% 전수**와, `upkeep`의 로컬 전용 민감 패턴 정의 파일([`local/patterns.sh`](file:///Users/coralstay/githubs/upkeep/local/patterns.sh), 내용은 보안상 마스킹하고 인터페이스·입출력만 기술)을 포함해 **총 152개 디렉터리, 822개 말단 파일**을 최하단까지 누락 없이 매핑했습니다.
  - 빌드·캐시·생성 산출물만 제외했습니다: `.git/`, `node_modules/`, `.next/`, `out/`, `coverage/`, `build/`, `.gradle/`, `.terraform/`, 모듈 로컬 `.terraform.lock.hcl`, `.opensource/`, `.ruff_cache/`, `__pycache__/`, `frontend/.scannerwork/`, `frontend/e2e/artifacts/`, `frontend/next-env.d.ts`, `frontend/tsconfig.tsbuildinfo`, `.todo/`, `backlog.log`.

---

### 0. 3개 저장소 한눈에 보기

| # | 저장소 | 경로 (Read-Only) | 브랜치 / 최신 커밋 | 성격 및 핵심 역할 | 핵심 기술 스택 | 디렉터리 / 매핑 파일 수 | 특이사항 |
| :-: | :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| 1 | `react-next-spring-postgresql-terraform-aws` | [`toy-project/react-next-spring-postgresql-terraform-aws`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws) | `task/TASK-68`<br>`0257997` (`2026-11-21`) | 7종 인증(LOCAL·소셜 4종·Cognito·휴대폰 OTP)·게시판·이미지 첨부·관리자·보안·관측·비용·품질 게이트까지 갖춘 풀스택 모노레포 + AWS(레거시 `main` + 신규 `platform`) Terraform IaC + Rocky VM/k3d/SonarQube 운영 자동화 | Java 25, Spring Boot 4.1.1, PostgreSQL 18, Flyway, Next.js 16.4.3, React 19, TypeScript, Tailwind/shadcn, Vitest, Playwright, Terraform ≥1.10, AWS, k3d/k3s, Podman, Infracost, SonarQube, Graphviz | 137 / 759 *(추적 759, 미추적 0)* | `TASK-68`(source-header 적용) 진행 중, `TASK-66`(Infracost) 진행 중; AWS 배포 스택이 레거시 `infra/main`에서 관리형 미사용 단일 스팟 k3s 노드 `infra/platform`으로 전환 설계됨(`decision-11`) |
| 2 | `upkeep` | [`upkeep`](file:///Users/coralstay/githubs/upkeep) | `task/TASK-8`<br>`9b1f6ac` (`2026-11-22`) | `~/githubs` 전 저장소 운영·유지보수 허브(Private 전용): Secure Enclave 신원·키 적용, 보관 조직(`coralstay-archive`) 이전·재초기화 스크립트, Claude 설정 아카이브, Secretive 쇼트 리드 런북, 운영 마찰(`friction`) 백로그 | POSIX sh, Python 3, C(재조립 데모), `gh` CLI, OpenSSH/Secretive, gitleaks, pytest | 12 / 52 *(추적 51 + gitignored `local/patterns.sh` 1)* | **Private 전용(공개 금지)**; `TASK-8`(미병합 `task/TASK-1` 병합 및 카드 정리) PR 완료 상태, `TASK-2·3·4`는 사람 서명 `Manual-Verified` 게이트 대기; `local/patterns.sh`에 민감 패턴 정규식 분리 보관 |
| 3 | `troubleshooting` | [`troubleshooting`](file:///Users/coralstay/githubs/troubleshooting) | `main`<br>`d6b01cb` (`2026-11-12`) | 실전 장애의 근본 원인 추적·재현·검증 아카이브(`troubleshooting-N.md` + `troubleshooting-N/` 코드 쌍). 현재 1호 사건: Secretive 4.0.0 SSH 에이전트 `SOCK_STREAM` 쇼트 리드 결함 분석 및 C 프레임 재조립 릴레이 검증 | Markdown(Mermaid), Python 3 stdlib, C(POSIX `AF_UNIX`/`pthread`), OpenSSH `ssh-keygen`/`ssh-agent` | 3 / 11 *(추적 11, 미추적 0)* | 워킹 트리에 `troubleshooting-1.md` 1줄 미커밋 수정 존재(`written` → `drafted ... (not posted)`); `upkeep/runbooks/secretive-short-read/`의 심화·정제판이며 `source-header` 헤더+본문 노트 표식 적용 완료(`TASK-1`) |

#### 저장소 간 연계 관계
- **`upkeep` ↔ `troubleshooting`**: `upkeep/runbooks/secretive-short-read/`에서 발견·분석한 Secretive 4.0.0 쇼트 리드 결함(`DRAFT-17`)을 독립 리포트와 C 재조립 릴레이 내장 재현기로 정제한 저장소가 `troubleshooting`(`troubleshooting-1.md`, `troubleshooting-1/`)입니다.
- **`upkeep` ↔ `toy-project`**: `upkeep/scripts/reinit.sh`의 재초기화 대상 목록에 `toy-project/react-next-spring-postgresql-terraform-aws`가 포함되며, `upkeep/backlog/drafts/draft-14`에서 발견된 `scripts/_vm.sh`의 `UseKeychain` 소실·무암호 키 생성 문제가 `toy-project`의 `DRAFT-24` → `TASK-69 AC #5`로 흡수 해결되었습니다.

---

### 1. `toy-project/react-next-spring-postgresql-terraform-aws`

#### 1.1 개요
- **목적**: 실제 운영 수준의 예외 처리·보안·동시성·배포 자동화·비용/품질 게이트를 End-to-End로 구현한 게시판 풀스택 모노레포.
- **애플리케이션 계층**:
  - **백엔드** ([`backend/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend)): Java 25 + Spring Boot 4.1.1 + PostgreSQL 18 + Flyway(V1~V16). 컨텍스트 경로 `/api` 아래 단일 `SecurityFilterChain`에서 `Authorization: Bearer`(HS256 자체 서명 JWT)와 Spring Session JDBC 쿠키(`SESSION` + `XSRF-TOKEN` CSRF)를 분기 처리합니다(`decision-5`). 7종 로그인 수단(`LOCAL`, `GOOGLE`, `GITHUB`, `NAVER`, `KAKAO`, `COGNITO`, `PHONE` OTP)을 `users` 1:N `user_identities`로 통합하고(`decision-4`), 재활용 번호 보호를 위한 제한 세션(`stepUpRequired`), DB 슬라이딩 창 레이트리밋, S3/MinIO presigned PUT 이미지 업로드, ShedLock 분산 스케줄러, 관리자 감사 로그를 제공합니다.
  - **프론트엔드** ([`frontend/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend)): Next.js 16.4.3 정적 export(`output: 'export'`, `trailingSlash: true`) + React 19 + TanStack Query v5 + Tailwind v4 + shadcn/Base UI. 동적 라우트 대신 쿼리 파라미터(`/posts/view/?id=…`, `/posts/edit/?id=…`)를 쓰며(`decision-10`), `next dev`에서만 `/api/*`를 백엔드로 프록시합니다. 세션 만료 시 `sessionStorage` 초안 자동 보존, 낙관적 좋아요 롤백, 오프라인/35초 쓰기 타임아웃 처리, 오픈 리다이렉트 방어(`safeNext`), Vitest(MSW) + Playwright E2E를 완비합니다.
- **인프라·로컬 플랫폼·운영 계층**:
  - **Terraform** ([`infra/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra)): `bootstrap`(S3 state + native lockfile), `main`(레거시: EC2 `t4g.small` Compose + EBS/DLM + CloudFront 단일 오리진 + S3 web/uploads + Cognito + OIDC CI), `platform`(신규 `decision-11`: 관리형 미사용, Rocky 9.8 `t4g.large` 스팟 k3s 단일 노드 + gp3 데이터 볼륨 + 선택 HAProxy LB + AWS Budgets).
  - **로컬 실행 및 검증** ([`deploy/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy), [`scripts/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts), [`Makefile`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/Makefile)): macOS에서 Docker를 제거하고 UTM Rocky 9.8 VM(`board-rocky9.8`) + Podman으로 통일(`TASK-64`, `TASK-69`). 8GB 머신 메모리 규율(`deploy/k8s/budgets.txt`)에 따라 k3d·Testcontainers·SonarQube의 동시 기동을 스크립트 사전 검사로 차단합니다.

#### 1.2 전체 디렉터리 트리 (137개 디렉터리 · 759개 말단 파일 전수)

```text
react-next-spring-postgresql-terraform-aws/
├── .claude-code-agile-hooks.json
├── .github/
│   └── workflows/
│       ├── ci.yml
│       ├── cost.yml
│       ├── deploy.yml
│       └── sonar.yml
├── .gitignore
├── .gitleaksignore
├── .sonarlint/
│   ├── connectedMode.json
│   └── frontend.json
├── .tool-versions
├── LICENSE
├── Makefile
├── README.md
├── backend/
│   ├── .dockerignore
│   ├── .gitattributes
│   ├── Dockerfile
│   ├── build.gradle.kts
│   ├── gradle/
│   │   └── wrapper/
│   │       ├── gradle-wrapper.jar
│   │       └── gradle-wrapper.properties
│   ├── gradlew
│   ├── gradlew.bat
│   ├── settings.gradle.kts
│   └── src/
│       ├── main/
│       │   ├── java/
│       │   │   └── com/
│       │   │       └── example/
│       │   │           └── board/
│       │   │               ├── BoardApplication.java
│       │   │               ├── admin/
│       │   │               │   ├── AdminAction.java
│       │   │               │   ├── AdminActionController.java
│       │   │               │   ├── AdminActionRepository.java
│       │   │               │   ├── AdminAudit.java
│       │   │               │   ├── AdminCategoryController.java
│       │   │               │   ├── AdminCategoryRequests.java
│       │   │               │   ├── AdminCategoryService.java
│       │   │               │   ├── AdminPostController.java
│       │   │               │   ├── AdminPostService.java
│       │   │               │   ├── AdminRequests.java
│       │   │               │   ├── AdminUserController.java
│       │   │               │   └── AdminUserService.java
│       │   │               ├── attachment/
│       │   │               │   ├── Attachment.java
│       │   │               │   ├── AttachmentController.java
│       │   │               │   ├── AttachmentRepository.java
│       │   │               │   ├── AttachmentRequests.java
│       │   │               │   ├── AttachmentResponses.java
│       │   │               │   ├── AttachmentService.java
│       │   │               │   ├── AttachmentStatus.java
│       │   │               │   ├── CleanupBudget.java
│       │   │               │   ├── DisabledUploadStorage.java
│       │   │               │   ├── ImageTypes.java
│       │   │               │   ├── OrphanAttachmentCleanup.java
│       │   │               │   ├── PendingAttachmentCleanup.java
│       │   │               │   ├── S3UploadStorage.java
│       │   │               │   ├── StorageUnavailableException.java
│       │   │               │   ├── UploadConfiguration.java
│       │   │               │   ├── UploadProperties.java
│       │   │               │   └── UploadStorage.java
│       │   │               ├── auth/
│       │   │               │   ├── AuthController.java
│       │   │               │   ├── AuthErrors.java
│       │   │               │   ├── AuthRateLimits.java
│       │   │               │   ├── AuthUser.java
│       │   │               │   ├── AuthUserAuthentication.java
│       │   │               │   ├── CsrfController.java
│       │   │               │   ├── SessionLogin.java
│       │   │               │   ├── StepUpController.java
│       │   │               │   ├── StepUpLocalRequest.java
│       │   │               │   ├── UserSessions.java
│       │   │               │   ├── UserSummary.java
│       │   │               │   ├── identity/
│       │   │               │   │   ├── IdentityController.java
│       │   │               │   │   ├── IdentityInUseException.java
│       │   │               │   │   ├── IdentityResolver.java
│       │   │               │   │   ├── IdentityResponse.java
│       │   │               │   │   ├── IdentityService.java
│       │   │               │   │   └── Nicknames.java
│       │   │               │   ├── jwt/
│       │   │               │   │   ├── JwtProperties.java
│       │   │               │   │   └── JwtTokenService.java
│       │   │               │   ├── local/
│       │   │               │   │   ├── AdminBootstrap.java
│       │   │               │   │   ├── Emails.java
│       │   │               │   │   ├── LocalAccountService.java
│       │   │               │   │   ├── LocalCredential.java
│       │   │               │   │   ├── LocalCredentialRepository.java
│       │   │               │   │   ├── LoginRequest.java
│       │   │               │   │   ├── PasswordPolicy.java
│       │   │               │   │   └── SignupRequest.java
│       │   │               │   ├── oauth/
│       │   │               │   │   ├── CognitoUserInfoMapper.java
│       │   │               │   │   ├── GitHubUserInfoMapper.java
│       │   │               │   │   ├── GoogleUserInfoMapper.java
│       │   │               │   │   ├── KakaoUserInfoMapper.java
│       │   │               │   │   ├── LinkAwareAuthorizationRequestResolver.java
│       │   │               │   │   ├── LinkIntent.java
│       │   │               │   │   ├── NaverUserInfoMapper.java
│       │   │               │   │   ├── OAuth2ClientRegistrations.java
│       │   │               │   │   ├── OAuth2HttpClients.java
│       │   │               │   │   ├── OAuth2HttpProperties.java
│       │   │               │   │   ├── OAuth2LoginConfig.java
│       │   │               │   │   ├── OAuth2LoginCustomizer.java
│       │   │               │   │   ├── OAuth2LoginFailureHandler.java
│       │   │               │   │   ├── OAuth2LoginSuccessHandler.java
│       │   │               │   │   ├── OAuth2Logs.java
│       │   │               │   │   ├── OAuth2Properties.java
│       │   │               │   │   ├── OAuth2Redirects.java
│       │   │               │   │   ├── OAuth2UserInfo.java
│       │   │               │   │   ├── OAuth2UserInfoMapper.java
│       │   │               │   │   └── PublicUrls.java
│       │   │               │   ├── phone/
│       │   │               │   │   ├── OtpChallenge.java
│       │   │               │   │   ├── OtpChallengeRepository.java
│       │   │               │   │   ├── OtpChallengeResponse.java
│       │   │               │   │   ├── OtpCodes.java
│       │   │               │   │   ├── OtpProperties.java
│       │   │               │   │   ├── OtpRateLimiter.java
│       │   │               │   │   ├── PhoneAuthController.java
│       │   │               │   │   ├── PhoneIdentityService.java
│       │   │               │   │   ├── PhoneOtpRequest.java
│       │   │               │   │   ├── PhoneOtpService.java
│       │   │               │   │   └── PhoneVerifyRequest.java
│       │   │               │   └── token/
│       │   │               │       ├── RefreshRequest.java
│       │   │               │       ├── RefreshToken.java
│       │   │               │       ├── RefreshTokenRepository.java
│       │   │               │       ├── TokenResponse.java
│       │   │               │       └── TokenService.java
│       │   │               ├── category/
│       │   │               │   ├── Category.java
│       │   │               │   ├── CategoryController.java
│       │   │               │   └── CategoryRepository.java
│       │   │               ├── comment/
│       │   │               │   ├── Comment.java
│       │   │               │   ├── CommentController.java
│       │   │               │   ├── CommentRepository.java
│       │   │               │   ├── CommentRequest.java
│       │   │               │   ├── CommentResponse.java
│       │   │               │   └── CommentService.java
│       │   │               ├── common/
│       │   │               │   ├── ApiErrorController.java
│       │   │               │   ├── ApiErrors.java
│       │   │               │   ├── ApiException.java
│       │   │               │   ├── ApiExceptionHandler.java
│       │   │               │   ├── ClockConfiguration.java
│       │   │               │   ├── ClockEntityListener.java
│       │   │               │   ├── ControlCharacters.java
│       │   │               │   ├── DbErrors.java
│       │   │               │   ├── DbFailureFilter.java
│       │   │               │   ├── DbSessionTimeoutOverride.java
│       │   │               │   ├── FilterConfiguration.java
│       │   │               │   ├── InputIntegrityConfiguration.java
│       │   │               │   ├── MigrationDataSourceConfiguration.java
│       │   │               │   ├── MigrationJob.java
│       │   │               │   ├── PageResponse.java
│       │   │               │   ├── Paging.java
│       │   │               │   ├── ParameterConfiguration.java
│       │   │               │   ├── PgTrgmFailureAnalyzer.java
│       │   │               │   ├── RateLimitProperties.java
│       │   │               │   ├── RateLimitedException.java
│       │   │               │   ├── RateLimiter.java
│       │   │               │   ├── RequestBodyLimitFilter.java
│       │   │               │   ├── SchedulingConfiguration.java
│       │   │               │   ├── SqlErrors.java
│       │   │               │   └── Timestamped.java
│       │   │               ├── post/
│       │   │               │   ├── Post.java
│       │   │               │   ├── PostController.java
│       │   │               │   ├── PostLikeController.java
│       │   │               │   ├── PostLikeService.java
│       │   │               │   ├── PostQuery.java
│       │   │               │   ├── PostRepository.java
│       │   │               │   ├── PostRequests.java
│       │   │               │   ├── PostResponses.java
│       │   │               │   ├── PostSearchDocument.java
│       │   │               │   ├── PostService.java
│       │   │               │   ├── PostSort.java
│       │   │               │   ├── PostSpecifications.java
│       │   │               │   ├── PostViewService.java
│       │   │               │   ├── SearchFunctions.java
│       │   │               │   └── ViewerKeys.java
│       │   │               ├── retention/
│       │   │               │   ├── RetentionCleanup.java
│       │   │               │   └── RetentionProperties.java
│       │   │               ├── security/
│       │   │               │   ├── BearerRequests.java
│       │   │               │   ├── ClientIpResolver.java
│       │   │               │   ├── CorruptSessionFilter.java
│       │   │               │   ├── CurrentUserFilter.java
│       │   │               │   ├── JsonSecurityErrorHandler.java
│       │   │               │   ├── LenientBearerTokenResolver.java
│       │   │               │   ├── OwnedResource.java
│       │   │               │   ├── OwnershipChecker.java
│       │   │               │   ├── ProductionMode.java
│       │   │               │   ├── ProductionSafetyCheck.java
│       │   │               │   ├── SecurityConfig.java
│       │   │               │   ├── SessionLoginRecheckFilter.java
│       │   │               │   ├── SessionUnlessBearerSecurityContextRepository.java
│       │   │               │   ├── StepUpRequiredException.java
│       │   │               │   ├── StepUpRequiredWriteFilter.java
│       │   │               │   ├── SuspendedUserException.java
│       │   │               │   └── SuspendedUserWriteFilter.java
│       │   │               ├── sms/
│       │   │               │   ├── ConsoleSmsSender.java
│       │   │               │   ├── EndUserMessagingSmsSender.java
│       │   │               │   ├── InMemorySmsSender.java
│       │   │               │   ├── PhoneNumbers.java
│       │   │               │   ├── SmsConfiguration.java
│       │   │               │   ├── SmsDeliveryException.java
│       │   │               │   ├── SmsProperties.java
│       │   │               │   └── SmsSender.java
│       │   │               ├── tag/
│       │   │               │   ├── Tag.java
│       │   │               │   ├── TagController.java
│       │   │               │   ├── TagNames.java
│       │   │               │   ├── TagRepository.java
│       │   │               │   └── TagService.java
│       │   │               └── user/
│       │   │                   ├── AuthProvider.java
│       │   │                   ├── Role.java
│       │   │                   ├── User.java
│       │   │                   ├── UserIdentity.java
│       │   │                   ├── UserIdentityRepository.java
│       │   │                   ├── UserRepository.java
│       │   │                   └── UserStatus.java
│       │   └── resources/
│       │       ├── META-INF/
│       │       │   ├── services/
│       │       │   │   └── org.hibernate.boot.model.FunctionContributor
│       │       │   └── spring.factories
│       │       ├── application-k8s.properties
│       │       ├── application.properties
│       │       └── db/
│       │           └── migration/
│       │               ├── V10__admin_actions.sql
│       │               ├── V11__rate_limit_events.sql
│       │               ├── V12__post_version.sql
│       │               ├── V13__attachment_orphan_cleanup.sql
│       │               ├── V14__shedlock.sql
│       │               ├── V15__attachment_cleanup_start.sql
│       │               ├── V16__retention_cleanup_indexes.sql
│       │               ├── V1__baseline.sql
│       │               ├── V2__accounts_and_sessions.sql
│       │               ├── V3__otp_challenges.sql
│       │               ├── V4__refresh_token_step_up.sql
│       │               ├── V5__board.sql
│       │               ├── V6__comments_likes_views.sql
│       │               ├── V7__post_search.sql
│       │               ├── V8__post_search_trgm.sql
│       │               └── V9__attachments.sql
│       └── test/
│           └── java/
│               └── com/
│                   └── example/
│                       └── board/
│                           ├── BoardApplicationScaffoldTest.java
│                           ├── HealthEndpointTest.java
│                           ├── TestBoardApplication.java
│                           ├── TestcontainersConfiguration.java
│                           ├── admin/
│                           │   ├── AdminCategoryApiTest.java
│                           │   ├── AdminCategoryIntegrityTest.java
│                           │   ├── AdminCategorySortOrderTest.java
│                           │   ├── AdminPostApiTest.java
│                           │   ├── AdminRevokeSessionsTest.java
│                           │   ├── AdminSecurityMatrixTest.java
│                           │   ├── AdminSuspendSessionFailureTest.java
│                           │   └── AdminUserApiTest.java
│                           ├── attachment/
│                           │   ├── AttachmentCleanupMigrationTest.java
│                           │   ├── AttachmentConfirmTest.java
│                           │   ├── AttachmentExpiryRaceTest.java
│                           │   ├── AttachmentFlowTest.java
│                           │   ├── AttachmentPresignTest.java
│                           │   ├── AttachmentStorageFailureTest.java
│                           │   ├── CleanupBudgets.java
│                           │   ├── OrphanAttachmentCleanupRaceTest.java
│                           │   ├── OrphanAttachmentCleanupTest.java
│                           │   ├── PendingAttachmentCleanupTest.java
│                           │   ├── PostAttachmentTest.java
│                           │   ├── PresignQuotaTest.java
│                           │   ├── PresignTransactionTest.java
│                           │   ├── S3ClientTimeoutTest.java
│                           │   ├── StorageProbe.java
│                           │   └── UploadConfigurationTest.java
│                           ├── auth/
│                           │   ├── AdminBootstrapTest.java
│                           │   ├── AuthRateLimitTest.java
│                           │   ├── AuthRateLimitsTest.java
│                           │   ├── ExpiredBearerTest.java
│                           │   ├── LoginSuspensionRaceTest.java
│                           │   ├── LoginTest.java
│                           │   ├── LogoutTest.java
│                           │   ├── MeTest.java
│                           │   ├── RefreshTest.java
│                           │   ├── SignupTest.java
│                           │   ├── SuspendedSessionLoginFamilyTest.java
│                           │   ├── identity/
│                           │   │   ├── IdentitiesApiTest.java
│                           │   │   ├── IdentityLinkTest.java
│                           │   │   ├── IdentityResolverTest.java
│                           │   │   ├── KakaoAccountCreationTest.java
│                           │   │   └── NicknamesTest.java
│                           │   ├── jwt/
│                           │   │   └── JwtTokenServiceTest.java
│                           │   ├── local/
│                           │   │   └── LocalAccountServiceTest.java
│                           │   ├── oauth/
│                           │   │   ├── CognitoLoginTest.java
│                           │   │   ├── CognitoUserInfoMapperTest.java
│                           │   │   ├── KakaoUserInfoMapperTest.java
│                           │   │   ├── LinkIntentTest.java
│                           │   │   ├── NaverKakaoLoginTest.java
│                           │   │   ├── NaverUserInfoMapperTest.java
│                           │   │   ├── OAuth2CallbackFailureTest.java
│                           │   │   ├── OAuth2ClientRegistrationsTest.java
│                           │   │   ├── OAuth2FailureLogTest.java
│                           │   │   ├── OAuth2HttpClientsTest.java
│                           │   │   ├── OAuth2LoginSuccessHandlerFailureTest.java
│                           │   │   ├── OAuth2LoginTest.java
│                           │   │   ├── OAuth2ProviderFailureTest.java
│                           │   │   ├── OAuth2ProviderTimeoutTest.java
│                           │   │   └── OAuth2UserInfoMapperTest.java
│                           │   └── phone/
│                           │       ├── OtpChallengeLifecycleTest.java
│                           │       ├── OtpPropertiesTest.java
│                           │       ├── PhoneOtpRateLimitTest.java
│                           │       ├── PhoneOtpSendTest.java
│                           │       ├── PhoneSendRegionTest.java
│                           │       ├── PhoneStepUpTest.java
│                           │       ├── PhoneVerifyAttemptsTest.java
│                           │       ├── PhoneVerifyRecoveryTest.java
│                           │       ├── PhoneVerifySessionOrderTest.java
│                           │       └── PhoneVerifyTest.java
│                           ├── comment/
│                           │   └── CommentApiTest.java
│                           ├── common/
│                           │   ├── CaseInsensitiveEnumConverterTest.java
│                           │   ├── ClockBeanTest.java
│                           │   ├── ClockConfigurationTest.java
│                           │   ├── ClockUsageTest.java
│                           │   ├── DbErrorsTest.java
│                           │   ├── DbFailureTest.java
│                           │   ├── DbTimeoutDefaultsTest.java
│                           │   ├── ErrorContractTest.java
│                           │   ├── InputIntegrityTest.java
│                           │   ├── MigrationJobTest.java
│                           │   ├── PagingLimitTest.java
│                           │   ├── ParameterErrorTest.java
│                           │   ├── PgTrgmFailureAnalyzerTest.java
│                           │   ├── RequestBodyLimitTest.java
│                           │   ├── RequestBodyStrictnessTest.java
│                           │   ├── SchedulerLockTest.java
│                           │   ├── SqlErrorLogPrivacyTest.java
│                           │   └── ValidationMessageTest.java
│                           ├── post/
│                           │   ├── BoardSchemaTest.java
│                           │   ├── CategoryTagApiTest.java
│                           │   ├── PostConcurrentModificationTest.java
│                           │   ├── PostLikeTest.java
│                           │   ├── PostLikeVisibilityLockTest.java
│                           │   ├── PostPopularSortTest.java
│                           │   ├── PostReadTest.java
│                           │   ├── PostSearchSchemaTest.java
│                           │   ├── PostSearchTest.java
│                           │   ├── PostViewFailureTest.java
│                           │   ├── PostViewTest.java
│                           │   ├── PostWriteTest.java
│                           │   └── WriteRateLimitTest.java
│                           ├── retention/
│                           │   ├── RetentionCleanupTest.java
│                           │   ├── RetentionPropertiesTest.java
│                           │   └── TagCleanupRaceTest.java
│                           ├── security/
│                           │   ├── AuthorizationTest.java
│                           │   ├── BoardSecurityMatrixTest.java
│                           │   ├── ClientIpResolverTest.java
│                           │   ├── CorruptSessionTest.java
│                           │   ├── CsrfTest.java
│                           │   ├── InteractionSecurityMatrixTest.java
│                           │   ├── ProductionSafetyCheckTest.java
│                           │   ├── RoleFreshnessTest.java
│                           │   ├── SecurityChainTest.java
│                           │   ├── SecurityMatrixTest.java
│                           │   └── SessionLoginRecheckFilterTest.java
│                           ├── sms/
│                           │   ├── PhoneNumbersTest.java
│                           │   ├── SmsClientTimeoutTest.java
│                           │   └── SmsSenderTest.java
│                           ├── support/
│                           │   ├── Api.java
│                           │   ├── AuthClient.java
│                           │   ├── AuthFixtures.java
│                           │   ├── BoardFixtures.java
│                           │   ├── ErrorContractTestController.java
│                           │   ├── FailingDelete.java
│                           │   ├── FailingInsert.java
│                           │   ├── IntegrationTest.java
│                           │   ├── IntegrationTestSupportTest.java
│                           │   ├── MutableClock.java
│                           │   ├── OAuthFlow.java
│                           │   ├── OAuthProviderStub.java
│                           │   ├── Parallel.java
│                           │   ├── PhoneClient.java
│                           │   ├── ProtectedResourceTestController.java
│                           │   ├── RowLock.java
│                           │   ├── TestFixturesConfiguration.java
│                           │   └── UploadClient.java
│                           ├── tag/
│                           │   └── TagNamesTest.java
│                           └── user/
│                               └── AccountSchemaTest.java
├── backlog/
│   ├── archive/
│   │   ├── drafts/
│   │   │   ├── draft-17 - AWS-데이터-보호-볼륨·마운트·백업·복원.md
│   │   │   ├── draft-18 - AWS-배포-스크립트-견고성.md
│   │   │   ├── draft-19 - AWS-호스트-런타임-안정성.md
│   │   │   ├── draft-20 - AWS-모니터링·알림·로그.md
│   │   │   ├── draft-21 - AWS-CI-CD-견고성.md
│   │   │   ├── draft-22 - AWS-Terraform-운영-문서와-destroy-안전.md
│   │   │   ├── draft-24 - _vm.sh-ssh-설정-재생성-시-UseKeychain-유지-VM-키를-암호-없이-만들지-않기.md
│   │   │   └── draft-24 - npm-audit-남은-취약점-정리shadcn·zod·undici·body-parser·fast-uri·ip-address.md
│   │   └── tasks/
│   │       └── task-59 - 검진센터-장애-주입-연습.md
│   ├── config.yml
│   ├── decisions/
│   │   ├── decision-1 - 백엔드-호스팅-EC2-1대-Docker-Compose-us-east-1.md
│   │   ├── decision-10 - 프론트-Next-static-export-Tailwind-shadcn-쿼리-파라미터-라우팅.md
│   │   ├── decision-11 - 실배포-인프라-관리형-미사용-·-스팟-노드-1대-·-LB·CloudFront-없음.md
│   │   ├── decision-2 - DB-EC2-내-PostgreSQL-컨테이너-별도-EBS-DLM-스냅샷.md
│   │   ├── decision-3 - 단일-오리진-CloudFront가-api-는-EC2-나머지는-S3로-라우팅.md
│   │   ├── decision-4 - 계정-모델-통합-계정-1개-로그인-수단-N개-user_identities.md
│   │   ├── decision-5 - 자격-발급-같은-엔드포인트에서-Bearer-헤더로-세션-JWT-분기.md
│   │   ├── decision-6 - Cognito는-OIDC-제공자-중-하나로-취급.md
│   │   ├── decision-7 - 휴대폰-OTP는-비밀번호-없는-로그인-수단.md
│   │   ├── decision-8 - 계정-연결은-로그인-상태에서만-명시적으로-자동-병합-금지.md
│   │   └── decision-9 - 도메인-우선-cloudfront.net-Route53ACM은-변수로-토글.md
│   ├── docs/
│   │   ├── doc-1-architecture-plan.md
│   │   ├── doc-2 - 예외-상황-전수-목록.md
│   │   ├── doc-3 - 보안-현황-조사-2026-10-24.md
│   │   └── doc-4 - 플랫폼-전환-결정-기록-2026-10-24.md
│   ├── drafts/
│   │   └── draft-23 - 시각-응답-정책-DB-확정-시각-반환-작성-응답에-시각-미포함-좋아요-최근-시각-표시.md
│   ├── tasks/
│   │   ├── task-1 - 리포-골격-로컬-개발환경.md
│   │   ├── task-10 - 게시판-검색.md
│   │   ├── task-11 - 첨부-S3-presigned-이미지-업로드.md
│   │   ├── task-12 - 관리자-API.md
│   │   ├── task-13 - 프론트-기반-인증-화면.md
│   │   ├── task-14 - 프론트-게시판-화면.md
│   │   ├── task-15 - 프론트-관리자-화면.md
│   │   ├── task-16 - Terraform-인프라.md
│   │   ├── task-17 - 배포-스크립트-GitHub-Actions.md
│   │   ├── task-18 - 첫-배포-외부-설정-문서.md
│   │   ├── task-19 - CI-녹색화-구버전-shellcheck-경고-수정-반영.md
│   │   ├── task-2 - 백엔드-기반-통합-계정-스키마-단일-보안-체인-인가-공통.md
│   │   ├── task-20 - 백엔드-오류-응답-계약-통일.md
│   │   ├── task-21 - 백엔드-운영-설정-fail-fast-보안-기본값.md
│   │   ├── task-22 - 백엔드-레이트리밋-확대.md
│   │   ├── task-23 - 백엔드-DB-타임아웃·잠금·동시성.md
│   │   ├── task-24 - 백엔드-인증-경계-정리.md
│   │   ├── task-25 - 백엔드-외부-호출-견고성OAuth·SMS·OTP.md
│   │   ├── task-26 - 백엔드-첨부-정합성.md
│   │   ├── task-27 - 백엔드-정리-작업과-관리·조회-견고성.md
│   │   ├── task-28 - 프론트-오픈-리다이렉트와-오류-메시지-매핑.md
│   │   ├── task-29 - 프론트-세션-만료·정지-시-입력-보존과-캐시-리셋.md
│   │   ├── task-3 - 인증-LOCAL-가입·로그인·로그아웃·me-JWT.md
│   │   ├── task-30 - 프론트-네트워크·오프라인·타임아웃.md
│   │   ├── task-31 - 프론트-편집기·업로드-견고성-PRG.md
│   │   ├── task-32 - 프론트-step-up·계정-화면-일관성.md
│   │   ├── task-33 - 프론트-목록·관리자-엣지-케이스와-좋아요-롤백.md
│   │   ├── task-34 - 프론트-오류-경계·404·접근성.md
│   │   ├── task-35 - 로컬-도구-정리테스트·E2E·Makefile.md
│   │   ├── task-36 - 플랫폼-k3d-로컬-플랫폼-부트스트랩.md
│   │   ├── task-37 - 플랫폼-프론트-Next-서버-분리.md
│   │   ├── task-38 - 보안-백엔드-하드닝-CORS·헤더·인증·세션·로그.md
│   │   ├── task-39 - 보안-프론트-하드닝-CSP·헤더·SSR-방어.md
│   │   ├── task-4 - 인증-OAuth2-Google·GitHub-계정-연결-해제.md
│   │   ├── task-40 - 보안-공급망·CI-보안.md
│   │   ├── task-41 - 플랫폼-GitOps-매니페스트-Argo-CD-core.md
│   │   ├── task-42 - 플랫폼-CI-CD-파이프라인.md
│   │   ├── task-43 - 플랫폼-관측성-Prometheus.md
│   │   ├── task-44 - 배포-카나리-Argo-Rollouts-Traefik.md
│   │   ├── task-45 - 배포-섀도우-Traefik-미러링.md
│   │   ├── task-46 - 프로토콜-이벤트-백본-outbox-Kafka.md
│   │   ├── task-47 - 프로토콜-gRPC-ConnectgRPC-Web.md
│   │   ├── task-48 - 프로토콜-GraphQL-JSON-RPC.md
│   │   ├── task-49 - 프로토콜-WebSocketSTOMP-SSE.md
│   │   ├── task-5 - 인증-Naver·Kakao-비표준-매퍼.md
│   │   ├── task-50 - 프로토콜-Webhook-MQTT.md
│   │   ├── task-51 - 보안-전체-보안-점검.md
│   │   ├── task-52 - AWS-k3s·자체-LB-배포와-CloudWatch나중-단계.md
│   │   ├── task-53 - 관측-eBPF-에이전트-기반-pod별-네트워크-건강-모니터.md
│   │   ├── task-54 - 관측-eBPF-런타임-보안-감시-모듈.md
│   │   ├── task-55 - 관측-eBPF-지연-프로파일러-모듈.md
│   │   ├── task-56 - 검진센터-기반-서비스-종합-건강-점검.md
│   │   ├── task-57 - 검진센터-자동-진단-스냅샷.md
│   │   ├── task-58 - 검진센터-인시던트-관리-런북.md
│   │   ├── task-6 - 인증-Cognito-OIDC.md
│   │   ├── task-60 - 운영-백업·복구·무중단.md
│   │   ├── task-61 - 운영-SLO·알림·런북.md
│   │   ├── task-62 - 운영-배포-안전장치.md
│   │   ├── task-63 - 운영-개인정보·법규.md
│   │   ├── task-64 - 플랫폼-Rocky-개발-VMUTM-Podman.md
│   │   ├── task-65 - AWS-플랫폼-Terraform-얼개-infra-platform.md
│   │   ├── task-66 - 비용-Infracost-로컬·CI.md
│   │   ├── task-67 - 품질-SonarQube·SonarQube-for-IDE-로컬·CI.md
│   │   ├── task-68 - source-header-적용-toy-project-react-next-spring-postgresql-terraform-aws.md
│   │   ├── task-69 - 플랫폼-개발-VM-이름에-서비스명·버전-명시-신원-검증.md
│   │   ├── task-7 - 인증-휴대폰-OTP-로그인.md
│   │   ├── task-8 - 게시판-글-CRUD-페이징-카테고리-태그.md
│   │   └── task-9 - 게시판-댓글-좋아요-조회수.md
│   └── work-order.md
├── deploy/
│   ├── dev-vm/
│   │   └── create-vm.applescript
│   ├── docker-compose.prod.yml
│   ├── k8s/
│   │   ├── base/
│   │   │   ├── kustomization.yaml
│   │   │   └── namespace.yaml
│   │   ├── budgets.txt
│   │   ├── k3d/
│   │   │   └── cluster.yaml
│   │   ├── profiles/
│   │   │   └── core/
│   │   │       ├── backend.yaml
│   │   │       ├── kustomization.yaml
│   │   │       ├── migrate-job.yaml
│   │   │       ├── minio.yaml
│   │   │       └── postgres.yaml
│   │   └── schemas/
│   │       ├── configmap-v1.json
│   │       ├── deployment-apps-v1.json
│   │       ├── ingress-networking-v1.json
│   │       ├── job-batch-v1.json
│   │       ├── namespace-v1.json
│   │       ├── service-v1.json
│   │       └── statefulset-apps-v1.json
│   ├── remote-deploy.sh
│   ├── render-env.sh
│   ├── rocky/
│   │   └── install.sh
│   ├── secrets.example.txt
│   └── sonar/
│       ├── compose.yaml
│       └── scanner/
│           └── Containerfile
├── diagrams/
│   ├── README.md
│   ├── architecture.dot
│   ├── auth-model.dot
│   ├── deploy-pipeline.dot
│   ├── platform-aws.dot
│   └── render-env.txt
├── docker-compose.yml
├── docs/
│   ├── api.md
│   ├── diagrams/
│   │   ├── architecture.svg
│   │   ├── auth-model.svg
│   │   ├── deploy-pipeline.svg
│   │   └── platform-aws.svg
│   ├── first-deploy.md
│   ├── frontend.md
│   ├── oauth-setup.md
│   ├── sms-setup.md
│   └── terraform-state.md
├── example.env
├── frontend/
│   ├── .gitignore
│   ├── AGENTS.md
│   ├── components.json
│   ├── e2e/
│   │   ├── docker-compose.e2e.yml
│   │   ├── helpers.ts
│   │   └── smoke.spec.ts
│   ├── eslint.config.mjs
│   ├── next.config.ts
│   ├── package-lock.json
│   ├── package.json
│   ├── playwright.config.ts
│   ├── sonar-project.properties
│   ├── src/
│   │   ├── app/
│   │   │   ├── account/
│   │   │   │   ├── account-view.tsx
│   │   │   │   ├── account.test.tsx
│   │   │   │   └── page.tsx
│   │   │   ├── admin/
│   │   │   │   ├── admin-edges.test.tsx
│   │   │   │   ├── admin-guard.test.tsx
│   │   │   │   ├── admin-view.tsx
│   │   │   │   ├── admin.test.tsx
│   │   │   │   └── page.tsx
│   │   │   ├── auth/
│   │   │   │   └── callback/
│   │   │   │       ├── callback-view.tsx
│   │   │   │       ├── callback.test.tsx
│   │   │   │       └── page.tsx
│   │   │   ├── error-pages.test.tsx
│   │   │   ├── error.tsx
│   │   │   ├── favicon.ico
│   │   │   ├── global-error.tsx
│   │   │   ├── globals.css
│   │   │   ├── layout.tsx
│   │   │   ├── login/
│   │   │   │   ├── login-view.tsx
│   │   │   │   ├── login.test.tsx
│   │   │   │   └── page.tsx
│   │   │   ├── not-found.tsx
│   │   │   ├── page.test.tsx
│   │   │   ├── page.tsx
│   │   │   ├── post-list-edges.test.tsx
│   │   │   ├── post-list-view.tsx
│   │   │   ├── post-list.test.tsx
│   │   │   ├── posts/
│   │   │   │   ├── edit/
│   │   │   │   │   ├── page.tsx
│   │   │   │   │   └── post-edit-view.tsx
│   │   │   │   ├── editor-errors.test.tsx
│   │   │   │   ├── editor-uploads.test.tsx
│   │   │   │   ├── leave-guard.test.tsx
│   │   │   │   ├── mutation-timeout.test.tsx
│   │   │   │   ├── new/
│   │   │   │   │   └── page.tsx
│   │   │   │   ├── post-editor.test.tsx
│   │   │   │   ├── post-prg.test.tsx
│   │   │   │   ├── session-draft.test.tsx
│   │   │   │   └── view/
│   │   │   │       ├── like-rollback.test.tsx
│   │   │   │       ├── page.tsx
│   │   │   │       ├── post-detail-view.tsx
│   │   │   │       ├── post-detail.test.tsx
│   │   │   │       └── post-permissions.test.tsx
│   │   │   ├── refetch-error.test.tsx
│   │   │   └── signup/
│   │   │       ├── page.tsx
│   │   │       ├── signup-session.test.tsx
│   │   │       ├── signup-view.tsx
│   │   │       └── signup.test.tsx
│   │   ├── components/
│   │   │   ├── a11y-roles.test.tsx
│   │   │   ├── account-switch.test.tsx
│   │   │   ├── admin/
│   │   │   │   ├── actions-tab.tsx
│   │   │   │   ├── categories-tab.tsx
│   │   │   │   ├── confirm-dialog.tsx
│   │   │   │   ├── pager.tsx
│   │   │   │   ├── posts-tab.tsx
│   │   │   │   └── users-tab.tsx
│   │   │   ├── auth/
│   │   │   │   ├── form-error.tsx
│   │   │   │   ├── login-form.tsx
│   │   │   │   ├── phone-otp-form.tsx
│   │   │   │   └── social-buttons.tsx
│   │   │   ├── auth-shell.test.tsx
│   │   │   ├── board/
│   │   │   │   ├── api-error-alert.tsx
│   │   │   │   ├── comment-section.tsx
│   │   │   │   ├── comment-session.test.tsx
│   │   │   │   ├── post-actions.tsx
│   │   │   │   ├── post-editor.tsx
│   │   │   │   └── post-flags.tsx
│   │   │   ├── guards.tsx
│   │   │   ├── logout.test.tsx
│   │   │   ├── me-error.test.tsx
│   │   │   ├── offline-banner.tsx
│   │   │   ├── offline.test.tsx
│   │   │   ├── providers.tsx
│   │   │   ├── session-expired-banner.tsx
│   │   │   ├── session-expiry.test.tsx
│   │   │   ├── site-header.tsx
│   │   │   ├── step-up-banner.tsx
│   │   │   ├── step-up-notice.tsx
│   │   │   ├── step-up.test.tsx
│   │   │   └── ui/
│   │   │       ├── alert-dialog.tsx
│   │   │       ├── alert.tsx
│   │   │       ├── badge.tsx
│   │   │       ├── button.tsx
│   │   │       ├── card.tsx
│   │   │       ├── input.tsx
│   │   │       ├── label.tsx
│   │   │       ├── separator.tsx
│   │   │       ├── tabs.tsx
│   │   │       └── textarea.tsx
│   │   ├── hooks/
│   │   │   ├── use-countdown.ts
│   │   │   ├── use-current-path.ts
│   │   │   ├── use-draft-autosave.test.tsx
│   │   │   ├── use-draft-autosave.ts
│   │   │   └── use-leave-guard.ts
│   │   ├── lib/
│   │   │   ├── admin.ts
│   │   │   ├── api.test.ts
│   │   │   ├── api.ts
│   │   │   ├── auth.test.ts
│   │   │   ├── auth.ts
│   │   │   ├── board-query.test.ts
│   │   │   ├── board-query.ts
│   │   │   ├── board-validation.ts
│   │   │   ├── board.ts
│   │   │   ├── drafts.test.ts
│   │   │   ├── drafts.ts
│   │   │   ├── errors.test.ts
│   │   │   ├── errors.ts
│   │   │   ├── identities.ts
│   │   │   ├── providers.ts
│   │   │   ├── query.ts
│   │   │   ├── tags.test.ts
│   │   │   ├── tags.ts
│   │   │   ├── uploads.test.ts
│   │   │   ├── uploads.ts
│   │   │   ├── utils.ts
│   │   │   └── validation.ts
│   │   ├── next-config.test.ts
│   │   └── test/
│   │       ├── board.ts
│   │       ├── server.ts
│   │       ├── utils.tsx
│   │       └── xhr.ts
│   ├── tsconfig.json
│   ├── vitest.config.mts
│   └── vitest.setup.ts
├── infra/
│   ├── bootstrap/
│   │   ├── .terraform.lock.hcl
│   │   ├── README.md
│   │   ├── main.tf
│   │   ├── outputs.tf
│   │   ├── tests/
│   │   │   └── bootstrap.tftest.hcl
│   │   ├── variables.tf
│   │   └── versions.tf
│   ├── main/
│   │   ├── .terraform.lock.hcl
│   │   ├── backend.tf
│   │   ├── envs/
│   │   │   ├── prod.backend.hcl
│   │   │   └── prod.tfvars
│   │   ├── main.tf
│   │   ├── modules/
│   │   │   ├── backend_host/
│   │   │   │   ├── main.tf
│   │   │   │   ├── outputs.tf
│   │   │   │   ├── tests/
│   │   │   │   │   └── backend_host.tftest.hcl
│   │   │   │   ├── user_data.sh.tftpl
│   │   │   │   ├── variables.tf
│   │   │   │   └── versions.tf
│   │   │   ├── ci_oidc/
│   │   │   │   ├── main.tf
│   │   │   │   ├── outputs.tf
│   │   │   │   ├── tests/
│   │   │   │   │   └── ci_oidc.tftest.hcl
│   │   │   │   ├── variables.tf
│   │   │   │   └── versions.tf
│   │   │   ├── cognito/
│   │   │   │   ├── README.md
│   │   │   │   ├── main.tf
│   │   │   │   ├── outputs.tf
│   │   │   │   ├── tests/
│   │   │   │   │   └── cognito.tftest.hcl
│   │   │   │   ├── variables.tf
│   │   │   │   └── versions.tf
│   │   │   ├── dns_cert/
│   │   │   │   ├── main.tf
│   │   │   │   ├── outputs.tf
│   │   │   │   ├── tests/
│   │   │   │   │   └── dns_cert.tftest.hcl
│   │   │   │   ├── variables.tf
│   │   │   │   └── versions.tf
│   │   │   ├── frontend_cdn/
│   │   │   │   ├── functions/
│   │   │   │   │   └── index_rewrite.js
│   │   │   │   ├── main.tf
│   │   │   │   ├── outputs.tf
│   │   │   │   ├── tests/
│   │   │   │   │   └── frontend_cdn.tftest.hcl
│   │   │   │   ├── variables.tf
│   │   │   │   └── versions.tf
│   │   │   ├── network/
│   │   │   │   ├── main.tf
│   │   │   │   ├── outputs.tf
│   │   │   │   ├── tests/
│   │   │   │   │   └── network.tftest.hcl
│   │   │   │   ├── variables.tf
│   │   │   │   └── versions.tf
│   │   │   └── uploads/
│   │   │       ├── README.md
│   │   │       ├── main.tf
│   │   │       ├── outputs.tf
│   │   │       ├── tests/
│   │   │       │   └── uploads.tftest.hcl
│   │   │       ├── variables.tf
│   │   │       └── versions.tf
│   │   ├── outputs.tf
│   │   ├── providers.tf
│   │   ├── tests/
│   │   │   └── main.tftest.hcl
│   │   ├── variables.tf
│   │   └── versions.tf
│   └── platform/
│       ├── .terraform.lock.hcl
│       ├── backend.tf
│       ├── budgets.tf
│       ├── envs/
│       │   ├── prod.backend.hcl
│       │   └── prod.tfvars
│       ├── main.tf
│       ├── modules/
│       │   ├── k3s_node/
│       │   │   ├── files/
│       │   │   │   ├── data-volume.sh
│       │   │   │   └── node-ready.sh
│       │   │   ├── main.tf
│   │   │   │   ├── outputs.tf
│   │   │   │   ├── tests/
│   │   │   │   │   └── k3s_node.tftest.hcl
│   │   │   │   ├── user_data.sh.tftpl
│   │   │   │   ├── variables.tf
│   │   │   │   └── versions.tf
│   │   │   └── lb_node/
│   │   │       ├── main.tf
│   │   │       ├── outputs.tf
│   │   │       ├── tests/
│   │   │       │   └── lb_node.tftest.hcl
│   │   │       ├── user_data.sh.tftpl
│   │   │       ├── variables.tf
│   │   │       └── versions.tf
│   │   ├── outputs.tf
│   │   ├── providers.tf
│   │   ├── snapshots.tf
│   │   ├── tests/
│   │   │   └── platform.tftest.hcl
│   │   ├── variables.tf
│   │   └── versions.tf
├── infracost-usage-main.yml
├── infracost-usage.yml
├── infracost.yml
└── scripts/
    ├── _k3d.sh
    ├── _lib.sh
    ├── _proc.sh
    ├── _sonar.sh
    ├── _vm.sh
    ├── build-backend.sh
    ├── build-diagrams.py
    ├── ci/
    │   └── install-infracost.sh
    ├── cost-guard.sh
    ├── cost.sh
    ├── deploy-backend.sh
    ├── deploy-frontend.sh
    ├── e2e.sh
    ├── frontend-deps.sh
    ├── k3d.sh
    ├── k8s-validate.sh
    ├── local-env.sh
    ├── put-secrets.sh
    ├── sonar.sh
    ├── test/
    │   ├── cf_function_test.mjs
    │   ├── cost_test.sh
    │   ├── deploy_test.sh
    │   ├── fixtures/
    │   │   └── infracost/
    │   │       ├── breakdown-broken.json
    │   │       ├── breakdown-exact.json
    │   │       ├── breakdown-null.json
    │   │       ├── breakdown-over.json
    │   │       ├── breakdown-two-projects.json
    │   │       ├── breakdown-under.json
    │   │       └── diff-two-projects.json
    │   ├── k8s_test.sh
    │   ├── platform_test.sh
    │   ├── repo_test.sh
    │   ├── smoke_test.sh
    │   ├── sonar_test.sh
    │   ├── tools_test.sh
    │   └── vm_test.sh
    ├── test-integration.sh
    ├── test.sh
    ├── tf-outputs.sh
    └── vm.sh
```

#### 1.3 그룹별 디렉터리 · 말단 파일 역할 · 동작 · 입력 · 출력 맵

##### 1.3.1 루트 설정 · CI 워크플로 · SonarLint (18개 파일)

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`.claude-code-agile-hooks.json`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/.claude-code-agile-hooks.json) | Agile 훅 정책 설정 | 커밋 전 `testCommand` 실행, `testFirst`(`sourceGlobs`/`testGlobs`) 강제, `humanSigners` 지정 | `claude-code-agile-hooks` 훅 실행 시 자동 로드 | 테스트 미통과·TDD 표식 누락 시 편집/커밋 차단 |
| [`.github/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/.github) · [`.github/workflows/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/.github/workflows) | GitHub Actions 워크플로 모음 | PR·브랜치 검증, 비용 추정, 코드 품질 게이트, `main` 운영 배포 파이프라인 정의 | GitHub 이벤트(`pull_request`, `push`, `workflow_dispatch`, `workflow_call`) | 체크 상태, PR 코멘트, ECR/EC2/S3/CloudFront 배포 |
| [`.github/workflows/ci.yml`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/.github/workflows/ci.yml) | 통합 CI 테스트 워크플로 | `ubuntu-24.04`에서 Java 25·Node 24·Terraform·도구 설치 후 `make test`(스크립트·k8s·TF·백엔드·프론트) 및 빌드 실행 | PR, 비-`main` push, `deploy.yml`의 `workflow_call` | 테스트 통과/실패 상태(취소 정책: `main` 제외 cancel-in-progress) |
| [`.github/workflows/cost.yml`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/.github/workflows/cost.yml) | PR 월 비용 추정·상한 게이트 | `infra/**`·`infracost*.yml` 변경 PR에서 `scripts/ci/install-infracost.sh` → `scripts/cost.sh diff` → `cost-guard.sh`($30 상한) 실행 후 PR 코멘트 게시 | `pull_request`(지정 경로 변경), secret `INFRACOST_API_KEY`(없으면 경고 후 스킵) | PR 월 비용 diff 코멘트, `$RUNNER_TEMP/cost` JSON, 상한 초과 시 실패 |
| [`.github/workflows/deploy.yml`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/.github/workflows/deploy.yml) | 운영 무중단 배포 파이프라인 | `ci.yml` 재사용 테스트 통과 후 `ubuntu-24.04-arm`에서 AWS OIDC(`main` 전용 trust) assume → `build-backend.sh` → `deploy-backend.sh` → `deploy-frontend.sh` 직렬 실행 | `main` push / `workflow_dispatch`, Repo Variables(`AWS_DEPLOY_ROLE_ARN`, `AWS_REGION`, `ECR_REPOSITORY_URL`, `WEB_BUCKET`, `DISTRIBUTION_ID`, `INSTANCE_ID`) | ARM64 ECR 이미지 push, SSM 원격 EC2 배포, S3 sync + CloudFront invalidation |
| [`.github/workflows/sonar.yml`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/.github/workflows/sonar.yml) | CI SonarQube 품질 게이트 | `postgres:18-alpine`·`sonarqube:26.10.0.133078-community`(다이제스트 고정) 서비스 컨테이너 기동 → `scripts/sonar.sh init` → `scan` 실행(secret 미사용, 실행마다 랜덤 암호/토큰 생성) | `pull_request` / `workflow_dispatch`, JaCoCo XML·Vitest lcov | 백엔드(`board-backend`)·프론트(`board-frontend`) 품질 게이트 통과/실패 |
| [`.gitignore`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/.gitignore) | Git 추적 제외 규칙 | `.env*`, 인증서/키(`*.pem`, `*.jks`), Gradle/Next/Terraform/Sonar/E2E 산출물·`deploy/secrets.local.txt` 추적 차단(`gradle-wrapper.jar` 예외) | 워킹 트리 파일 경로 | Git 인덱스 제외 목록 |
| [`.gitleaksignore`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/.gitleaksignore) | gitleaks 오탐 허용 목록 | 테스트 픽스처의 가짜 시크릿(`dev-only-insecure-*` 등) 11개 핑거프린트만 예외 등록(`TASK-68`) | `gitleaks` 스캔 시 참조 | 알려진 테스트 오탐 무시, 신규 실제 시크릿은 계속 차단 |
| [`.sonarlint/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/.sonarlint) | SonarQube for IDE 연결 설정 | 로컬 IDE에서 VM SonarQube 서버(`http://localhost:9000`)와 프로젝트 바인딩 | SonarQube for IDE 플러그인 | IDE 실시간 규칙 동기화 |
| [`.sonarlint/connectedMode.json`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/.sonarlint/connectedMode.json) | 백엔드 IDE 바인딩 | `sonarQubeUri: http://localhost:9000`, `projectKey: board-backend` 지정 | IDE(IntelliJ/VS Code) | 백엔드 서버 품질 프로파일 동기화 |
| [`.sonarlint/frontend.json`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/.sonarlint/frontend.json) | 프론트 IDE 바인딩 | `sonarQubeUri: http://localhost:9000`, `projectKey: board-frontend` 지정 | IDE(프론트 워크스페이스) | 프론트 서버 품질 프로파일 동기화 |
| [`.tool-versions`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/.tool-versions) | 런타임·도구 버전 명세 | `java temurin-25.0.2+10.0.LTS`, `gradle 9.4.1`, `nodejs lts` 및 `@oss` 주석으로 terraform/kubeconform/k3d/infracost/podman/yq/shellcheck/actionlint 버전 고정 | asdf/mise 및 `dev-toolchain` 참조 | 일관된 로컬 도구 버전 매핑 |
| [`LICENSE`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/LICENSE) | 오픈소스 라이선스 전문 | GNU AGPL-3.0 전문 | 저장소 배포·이용자 | 법적 라이선스 조건(AGPL-3.0-only) |
| [`Makefile`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/Makefile) | 통합 작업 진입점(37개 타깃) | `LOCAL_ENV`(로컬 실행 타깃 한정 `.env` 로드) 규율 아래 테스트(`test`, `test-integration`, `e2e`), VM(`vm-*`), k3d(`k3d-*`), DB/스토리지(`dev-*`), 백엔드/프론트 빌드·실행, `diagrams`, `cost`/`cost-diff`, `sonar-*`, 배포(`deploy*`, `put-secrets`, `tf-outputs`, `smoke`) 오케스트레이션 | Make 타깃·명령줄 변수(`POSTGRES_PORT`, `PROFILES`, `DRY_RUN` 등)·`.env`(로컬 실행 타깃 한정) | 각 스크립트/Gradle/npm/Terraform 실행 결과 및 종료 코드 |
| [`README.md`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/README.md) | 프로젝트 종합 가이드(833줄) | 아키텍처, 빠른 시작, Rocky VM·k3d 메모리 규율, SonarQube, 테스트·E2E, 다이어그램, 인증·인가, 인프라·비용 추정·배포·문제 해결 안내 | 독자·운영자·`build-diagrams.py`(`<!--dot:*-->` 마커) | 인라인 SVG 링크가 동기화된 최상위 문서 |
| [`docker-compose.yml`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/docker-compose.yml) | 로컬 개발 인프라 Compose | `postgres:18-alpine`(5432, `pgdata` 볼륨), Chainguard `minio`(9000/9001, CORS 허용, 다이제스트 고정), `minio-init`(버킷 `board-uploads` 생성 + `uploads/` 익명 읽기) 기동 | `POSTGRES_*`, `MINIO_ROOT_*`, 포트 환경변수 / `.env` | 로컬 PostgreSQL·S3 호환 MinIO 컨테이너 실행 |
| [`example.env`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/example.env) | 로컬 `.env` 템플릿(128줄) | PostgreSQL, DB 타임아웃, JWT/OTP 시크릿, OAuth 5종, SMS, MinIO 업로드, 레이트리밋, 보존 정리 환경변수 예시 및 기본값 문서화 | 개발자가 `.env`로 복사·수정 | `Makefile` 로컬 타깃 및 백엔드 환경변수 기준표 |
| [`infracost.yml`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infracost.yml) | Infracost 멀티 프로젝트 설정 | `platform`(`infra/platform` + `envs/prod.tfvars` + `infracost-usage.yml`)과 비교용 레거시 `main`(`infra/main` + `infracost-usage-main.yml`) 정의 | `scripts/cost.sh`, `.github/workflows/cost.yml` | 두 스택별 월 비용 breakdown/diff 산출 |
| [`infracost-usage.yml`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infracost-usage.yml) | `platform` 비용 사용량 가정 | `k3s_node` 스팟 보정 환산 시간(`monthly_hrs: 282`, `730 × 0.026 / 0.0672`) + `aws_data_transfer.us_east_1`(10GB/월) 정의 | Infracost CLI | 스팟 단가·아웃바운드 트래픽이 반영된 `platform` 월 비용 |
| [`infracost-usage-main.yml`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infracost-usage-main.yml) | `main` 비용 사용량 가정 | 온디맨드 `t4g.small` 상시 가동(`monthly_hrs: 730`)만 정의(데이터 전송량 이중 계산 방지) | Infracost CLI | 레거시 `main` 스택 리소스 월 비용 |

##### 1.3.2 다이어그램 원본 및 운영 문서 (16개 파일)

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`diagrams/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/diagrams) | Graphviz DOT 원본 보관 | `make diagrams`가 읽어 `docs/diagrams/*.svg`를 생성하는 원본 소스 및 렌더 환경 핀 보관 | `.dot` 편집, `build-diagrams.py` | `docs/diagrams/*.svg` 및 마크다운 `<!--dot:*-->` 치환 |
| [`diagrams/README.md`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/diagrams/README.md) | 다이어그램 작성·빌드 규칙 | DOT 원본과 SVG 생성물 분리, 센티넬 hex 색 치환, `--check` 검증 절차 설명 | 문서 편집자 | 다이어그램 유지보수 가이드 |
| [`diagrams/architecture.dot`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/diagrams/architecture.dot) | 레거시 AWS 아키텍처 DOT | 브라우저 → CloudFront(S3 web / EC2 `/api` / S3 `/uploads`) → EC2 Compose(Spring Boot + PostgreSQL) + Cognito/SMS/ECR/SSM/CloudWatch 관계 정의 | `build-diagrams.py` + `dot` | `docs/diagrams/architecture.svg` |
| [`diagrams/auth-model.dot`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/diagrams/auth-model.dot) | 인증·계정 모델 DOT | `users` 1:N `user_identities`(7종 provider), `local_credentials`, `refresh_tokens`, 단일 보안 체인(Bearer JWT vs SESSION+CSRF) 흐름 정의 | `build-diagrams.py` + `dot` | `docs/diagrams/auth-model.svg` |
| [`diagrams/deploy-pipeline.dot`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/diagrams/deploy-pipeline.dot) | 배포 파이프라인 DOT | 로컬 `make deploy`와 GHA `deploy.yml`의 공통 경로(ECR buildx arm64 → SSM `remote-deploy.sh` + 헬스 대기/롤백, 프론트 S3 sync + CF invalidation) 정의 | `build-diagrams.py` + `dot` | `docs/diagrams/deploy-pipeline.svg` |
| [`diagrams/platform-aws.dot`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/diagrams/platform-aws.dot) | 신규 플랫폼 AWS 설계 DOT | `decision-11` 구조(브라우저 → EIP → Rocky 9.8 `t4g.large` 스팟 k3s 노드 + Traefik 80/443 + gp3 `/data` DLM 스냅샷 + 선택 HAProxy `lb_node`) 정의 | `build-diagrams.py` + `dot` | `docs/diagrams/platform-aws.svg` |
| [`diagrams/render-env.txt`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/diagrams/render-env.txt) | SVG 바이트 비교 환경 핀 | `graphviz=16.1.0`, `os=Darwin` 기록 — 같은 환경에서는 바이트 동일 검사, 다른 환경에서는 구조·텍스트·색상 동치 검사로 자동 전환 | `build-diagrams.py --check` / `--env` | 크로스-OS false positive 없는 SVG 최신성 검증 |
| [`docs/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/docs) | 상세 레퍼런스·런북 모음 | API/프론트 명세와 AWS 첫 배포·OAuth·SMS·Terraform state 운영 절차 문서 보관 | 개발자·운영자 | 단계별 운영 체크리스트 및 API/UI 계약 명세 |
| [`docs/api.md`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/docs/api.md) | 백엔드 API 상세 레퍼런스(387줄) | 오류 계약(`{status,error,message,fields?}`), 레이트리밋, LOCAL·OTP·소셜 5종·계정 연결, 글·댓글·좋아요·조회수·검색·첨부·관리자·보존 정리 명세 | 개발자·프론트 연동 | `/api/**` 엔드포인트 요청/응답/상태코드 기준서 |
| [`docs/first-deploy.md`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/docs/first-deploy.md) | AWS 첫 배포 런북(259줄) | 빈 AWS 계정(us-east-1)에서 bootstrap → tfvars → `infra/main` apply → EC2 SSM 확인 → `put-secrets` → `make deploy` → `pg_trgm` 확인 → 스모크 7단계 절차 | 운영자(AWS 자격 증명) | 검증 통과한 최초 운영 환경 |
| [`docs/frontend.md`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/docs/frontend.md) | 프론트 화면·상태 규격(223줄) | 정적 export 라우트, 세션 만료·초안 보존, 네트워크/오프라인/타임아웃, 게시판·관리자 UI, step-up·오류 경계·접근성 규약 | 프론트 개발자·QA | UI 상태 전이 및 오류 처리 기준서 |
| [`docs/oauth-setup.md`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/docs/oauth-setup.md) | 소셜 5종 콘솔 설정 가이드(163줄) | Google·GitHub·Naver·Kakao·Cognito 콜백 URL 등록, client id/secret 발급 및 `deploy/secrets.local.txt` → SSM 입력 체크리스트 | 운영자(외부 IdP 콘솔) | SSM에 저장되는 OAuth 자격 증명 |
| [`docs/sms-setup.md`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/docs/sms-setup.md) | AWS End User Messaging SMS 가이드(117줄) | `pinpoint-sms-voice-v2` 샌드박스 시험, 한국(+82) 발신 경로, production access 해제, 지출 한도 설정 절차 | 운영자(AWS 콘솔/CLI) | 운영 SMS 발송 활성화(`SMS_PROVIDER=aws`) |
| [`docs/terraform-state.md`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/docs/terraform-state.md) | Terraform state 운영 런북(116줄) | S3 native lockfile(`.tflock`) 고착 시 `force-unlock`, S3 버저닝 백업·복구, bootstrap 로컬 state 백업, `infra/platform` EBS 스냅샷 복원 절차 | 운영자(`terraform`, `aws`) | 안전한 state 잠금 해제 및 장애 복구 |
| [`docs/diagrams/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/docs/diagrams) | 렌더된 SVG 아티팩트 디렉터리 | `make diagrams`가 생성한 라이트/다크 테마 대응 SVG 4종 저장 | `build-diagrams.py` | 마크다운 문서 임베딩용 정적 SVG |
| [`docs/diagrams/architecture.svg`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/docs/diagrams/architecture.svg) | 아키텍처 SVG 생성물 | `diagrams/architecture.dot` 렌더 결과(센티넬 hex → CSS 변수 치환) | `diagrams/architecture.dot` | `README.md` 인라인 이미지 |
| [`docs/diagrams/auth-model.svg`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/docs/diagrams/auth-model.svg) | 인증 모델 SVG 생성물 | `diagrams/auth-model.dot` 렌더 결과 | `diagrams/auth-model.dot` | 문서 인라인 이미지 |
| [`docs/diagrams/deploy-pipeline.svg`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/docs/diagrams/deploy-pipeline.svg) | 배포 파이프라인 SVG 생성물 | `diagrams/deploy-pipeline.dot` 렌더 결과 | `diagrams/deploy-pipeline.dot` | 문서 인라인 이미지 |
| [`docs/diagrams/platform-aws.svg`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/docs/diagrams/platform-aws.svg) | 플랫폼 AWS SVG 생성물 | `diagrams/platform-aws.dot` 렌더 결과 | `diagrams/platform-aws.dot` | 문서 인라인 이미지 |

##### 1.3.3 배포 · 로컬 k8s · Rocky VM · SonarQube (`deploy/`, 24개 파일)

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`deploy/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy) | 런타임·호스트·클러스터 배포 매니페스트 모음 | EC2 Compose 배포, Rocky VM 프로비저닝, 로컬 k3d/k8s 프로필, SonarQube 컨테이너 구성 보관 | 배포 스크립트(`scripts/*`), cloud-init, `kubectl` | 운영 EC2/로컬 VM/k3d/SonarQube 런타임 상태 |
| [`deploy/dev-vm/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/dev-vm) · [`deploy/dev-vm/create-vm.applescript`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/dev-vm/create-vm.applescript) | UTM AppleScript VM 생성기 | UTM Apple Virtualization 백엔드에 NAT(shared) 네트워크·raw 디스크·cloud-init `cidata` seed ISO를 복사 연결한 신규 VM 생성 | `argv`: `[vmName, memMiB, cpuCount, diskRawPath, seedIsoPath]` | 생성된 UTM VM ID(stdout) 및 UTM 앱 내 VM 등록 |
| [`deploy/docker-compose.prod.yml`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/docker-compose.prod.yml) | 운영 EC2 Docker Compose 명세 | `db`(`postgres:18-alpine`, `log_error_verbosity=terse`, `/srv/pgdata` 바인드)와 `api`(ECR `IMAGE_TAG`, `app.env`, `awslogs` non-blocking) 구성 | 환경변수(`ECR_REPOSITORY_URL`, `IMAGE_TAG`, `AWS_REGION`, `LOG_GROUP`, `DEPLOY_DIR`, `DATA_DIR`), `app.env`, `db.env` | 운영 `db`+`api` 컨테이너 실행 및 CloudWatch 로그 스트림 |
| [`deploy/remote-deploy.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/remote-deploy.sh) | EC2 원격 배포·헬스체크·롤백 스크립트 | `render-env.sh` 실행 → ECR 로그인 → `compose pull && up -d` → `127.0.0.1:8080/api/actuator/health` `UP` 대기(240초) → 성공 시 `current_tag` 갱신·구 이미지 정리, 실패 시 로그 출력 후 `prev_tag`로 롤백 | 환경변수(`ECR_REPOSITORY_URL`, `IMAGE_TAG`, `AWS_REGION`, `DEPLOY_DIR`, `SSM_PARAMETER_PATH`, `HEALTH_*`), `docker-compose.prod.yml` | 기동 완료 및 `$DEPLOY_DIR/current_tag` 갱신(실패 시 롤백 후 exit ≠ 0) |
| [`deploy/render-env.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/render-env.sh) | SSM → Compose env 파일 변환기 | `aws ssm get-parameters-by-path --recursive --with-decryption` 조회 후 필수 키(`DB_PASSWORD`, `JWT_SECRET`, `OTP_HASH_KEY`) 검증, 따옴표 이스케이프 및 `PRODUCTION_MODE=true` 기본 주입으로 `app.env`/`db.env` 원자적 생성(`umask 077`, 권한 600) | 인자 `<ssm-path> <out-dir>`, `AWS_REGION`, EC2 인스턴스 IAM Role | `<out-dir>/app.env`, `<out-dir>/db.env`(권한 600) |
| [`deploy/secrets.example.txt`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/secrets.example.txt) | 운영 시크릿 입력 템플릿 | `put-secrets.sh` 입력용 `KEY=VALUE` 목록(`DB_PASSWORD`, `JWT_SECRET`, `OTP_HASH_KEY`, `ADMIN_EMAIL`, OAuth 4종, `SMS_*`) 예시 | 운영자가 `deploy/secrets.local.txt`로 복사해 작성 | `scripts/put-secrets.sh` 입력 파일 |
| [`deploy/rocky/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/rocky) · [`deploy/rocky/install.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/rocky/install.sh) | Rocky Linux 9 호스트 공통 프로비저닝(330줄) | 개발 VM(`--profile dev`)과 AWS EC2(`--profile server`) 공용 멱등 설치 스크립트. SELinux enforcing 강제 확인, Podman rootless 소켓+linger, 고정 버전+SHA-256 바이너리(kubectl/kubeconform/yq/Node 24/ShellCheck/actionlint/infracost/Java 25/clang·libbpf/terraform/graphviz), VirtioFS `/repo` 마운트(`container_file_t`), Sonar 커널 파라미터 설정 | CLI 플래그 `--profile server\|dev`, `--user <name>`, `--share-tag`, `--share-path` | 도구 설치 완료 상태, `/etc/fstab`·sysctl 설정, 설치 마커 파일 |
| [`deploy/k8s/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/k8s) | 로컬 k3d/k8s 매니페스트·예산·스키마 루트 | 메모리 예산, 클러스터 구성, Kustomize `base`/`profiles/core`, 오프라인 JSON 스키마 보관 | `scripts/k3d.sh`, `scripts/k8s-validate.sh` | k3d 클러스터 및 `board` 네임스페이스 워크로드 |
| [`deploy/k8s/budgets.txt`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/k8s/budgets.txt) | 메모리 예산 단일 진실 원천(MiB) | `docker-min 4608`, `vm-min 4500`, `mac-free-min 512`, `sonar 2600`, `sonar-rss 2000`, `limit 3072`, `profile core 1600` 정의 | `_k3d.sh`, `_vm.sh`, `_sonar.sh`, `k8s_test.sh` | 사전 검사 임계치 및 프로필 한도 검증 기준 |
| [`deploy/k8s/base/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/k8s/base) · [`kustomization.yaml`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/k8s/base/kustomization.yaml) · [`namespace.yaml`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/k8s/base/namespace.yaml) | 공통 k8s 베이스(`board` 네임스페이스) | 프로필 삭제 시에도 PVC 보존을 위해 분리 적용하는 `Namespace/board`(`app.kubernetes.io/part-of: board`) Kustomization | `kubectl apply -k deploy/k8s/base` | 클러스터 내 `board` 네임스페이스 |
| [`deploy/k8s/k3d/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/k8s/k3d) · [`cluster.yaml`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/k8s/k3d/cluster.yaml) | k3d 클러스터 설정(`k3d.io/v1alpha5`) | 단일 서버(`servers:1, agents:0`), `rancher/k3s:v1.36.4-k3s1`, `127.0.0.1:80:80` LB→Traefik, 로컬 레지스트리 `registry.localhost:5001`, `--disable=metrics-server` | `k3d cluster create --config` | 로컬 k3d 클러스터 `board` + kubeconfig 컨텍스트 `k3d-board` |
| [`deploy/k8s/profiles/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/k8s/profiles) · [`core/kustomization.yaml`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/k8s/profiles/core/kustomization.yaml) | `core` 프로필 Kustomization(예산 1600Mi) | 모든 리소스·Pod 템플릿에 `board.dev/profile: core` 라벨 부여, `board-backend-config` ConfigMap 생성(`PUBLIC_BASE_URL=http://board.localhost`, MinIO/SMS 설정), 4개 워크로드 조합 | `kubectl apply -k deploy/k8s/profiles/core`, Secret `board-env` | `board` 네임스페이스에 core 스택 전체 배포 |
| [`deploy/k8s/profiles/core/backend.yaml`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/k8s/profiles/core/backend.yaml) | 백엔드 Service·Deployment·Ingress | `Recreate` 전략(768Mi 한도, `-Xmx384m`), initContainer에서 `MigrationJob await` 대기 후 `k8s` 프로필 기동, Traefik Ingress(`board.localhost`) 노출 | 이미지 `k3d-registry.localhost:5001/board-backend:dev`, ConfigMap `board-backend-config`, Secret `board-env` | `Service/board-backend:8080`, `Deployment/board-backend`, `Ingress/board-backend` |
| [`deploy/k8s/profiles/core/migrate-job.yaml`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/k8s/profiles/core/migrate-job.yaml) | Flyway 마이그레이션 Job | Spring 없이 `com.example.board.common.MigrationJob migrate` 단독 실행(non-root 10001, `-Xmx128m`, `board.dev/rerun=true`) | Secret `board-env`(DB 접속 정보), 백엔드 이미지 내 `db/migration` | PostgreSQL 스키마 마이그레이션 완료 |
| [`deploy/k8s/profiles/core/minio.yaml`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/k8s/profiles/core/minio.yaml) | MinIO Service·StatefulSet·초기화 Job | Chainguard MinIO(256Mi, 9000/9001, PVC)와 `board-minio-init` Job(64Mi, `board-uploads` 버킷 생성 + `uploads/` 익명 읽기) 정의 | Secret `board-env`(`MINIO_ROOT_*`) | 클러스터 내 S3 호환 저장소 `http://board-minio:9000` |
| [`deploy/k8s/profiles/core/postgres.yaml`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/k8s/profiles/core/postgres.yaml) | PostgreSQL Service·StatefulSet | `postgres:18-alpine`(256Mi, `shared_buffers=64MB`, `max_connections=40`, PVC) 정의 | Secret `board-env`(`POSTGRES_*`) | 클러스터 내 DB `board-postgres:5432` |
| [`deploy/k8s/schemas/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/k8s/schemas) (7개 JSON: [`configmap-v1.json`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/k8s/schemas/configmap-v1.json), [`deployment-apps-v1.json`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/k8s/schemas/deployment-apps-v1.json), [`ingress-networking-v1.json`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/k8s/schemas/ingress-networking-v1.json), [`job-batch-v1.json`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/k8s/schemas/job-batch-v1.json), [`namespace-v1.json`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/k8s/schemas/namespace-v1.json), [`service-v1.json`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/k8s/schemas/service-v1.json), [`statefulset-apps-v1.json`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/k8s/schemas/statefulset-apps-v1.json)) | 오프라인 k8s JSON 스키마 벤더 | `yannh/kubernetes-json-schema`(고정 SHA)에서 받은 7개 리소스 종류의 strict JSON Schema 저장 | `scripts/k8s-validate.sh` (`kubeconform -strict`) | 네트워크 없는 결정적 k8s 매니페스트 스키마 검증 결과 |
| [`deploy/sonar/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/sonar) · [`compose.yaml`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/sonar/compose.yaml) | 로컬 SonarQube Compose 명세 | `board-sonar` 프로젝트로 `postgres:18-alpine`(내부 네트워크 전용) + `sonarqube:26.10.0.133078-community`(다이제스트 고정, 힙 384m) 기동 | `scripts/sonar.sh up/down`, 볼륨 `sonar_db`/`sonarqube_data`/`sonarqube_logs` | VM 내 `http://<VM IP>:9000` SonarQube 서버 |
| [`deploy/sonar/scanner/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/sonar/scanner) · [`Containerfile`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/sonar/scanner/Containerfile) | ARM64 호환 `sonar-scanner-cli` 이미지 | 멀티아키 `eclipse-temurin:21-jre-noble` + `node:24.22.1-bookworm-slim`(JS/TS 분석기용) + `sonar-scanner-cli-8.1.0.6389.jar`(SHA-256 고정) 빌드 | `podman build`/`docker build` (`ARG SCANNER_VERSION`), 런타임 `SONAR_HOST_URL`·`SONAR_TOKEN` | 프론트엔드 SonarQube 정적 분석 컨테이너 이미지 |

##### 1.3.4 자동화 · 검증 스크립트 및 픽스처 (`scripts/`, 40개 파일)

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`scripts/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts) | 개발·테스트·VM·k3d·비용·품질·배포 스크립트 루트 | `Makefile`과 GitHub Actions가 공유하는 모든 실행·검증 스크립트 보관 | CLI 인자, 환경변수, `.env` | 빌드·테스트·배포·검증 결과 및 종료 코드 |
| [`scripts/_lib.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/_lib.sh) | 배포 스크립트 공통 라이브러리 | `die`, `log`, `is_dry_run`, `quote_args`, `run`(`DRY_RUN=1` 시 `[dry-run]` 출력), `require_vars`, `resolve_image_tag`(dirty 트리 차단, `ALLOW_DIRTY=1` 예외) 제공 | `source`로 로드, `DRY_RUN`, `IMAGE_TAG`, `ALLOW_DIRTY` | 표준화된 로그·실행 래핑·이미지 태그 결정 |
| [`scripts/_proc.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/_proc.sh) | 프로세스 그룹 수명주기 라이브러리 | `set -m`으로 자기 PGID에서 백그라운드 실행(`proc_start`), TERM→KILL 에스컬레이션 종료(`proc_stop`/`proc_stop_all`), `PGID\|시작시각` 파일 기록·PID 재사용 검증 후 정리(`proc_record`/`proc_stop_recorded`) | 명령·인자, 상태 파일 경로, `PROC_STOP_TIMEOUT`(10s) | `PROC_LAST`, `PROC_PIDS`, 고아 프로세스 없는 안전한 종료 |
| [`scripts/_vm.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/_vm.sh) | Rocky 개발 VM 공통·프록시 라이브러리(625줄) | macOS 감지(`vm_on_mac`), UTM 상태/DHCP IP 조회, SSH 설정 생성(`~/.ssh/config.d/$VM_SSH_HOST`, `UseKeychain yes` 유지), 게스트 hostname 신원 검증(`vm_verify_identity`), 메모리 사전 검사(`vm_preflight`), macOS→VM rsync 동기화+락(`/tmp/board-repo-test.lock`)+SSH 원격 실행 프록시(`vm_proxy_if_mac`) | `VM_NAME`, `VM_SSH_HOST`, `VM_HOSTNAME`, `VM_MEMORY_MIB`, `deploy/k8s/budgets.txt`, `utmctl` | VM 신원·메모리 검증, SSH config 갱신, VM 내 명령 실행 종료 코드 전달 |
| [`scripts/_k3d.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/_k3d.sh) | k3d 메모리·충돌 방어 라이브러리(133줄) | `budgets.txt` 파싱, Docker VM 메모리·Testcontainers·Sonar 충돌·프로필 합계 ≤ `limit`(3072Mi, `FORCE=1` 예외) 사전 검사(`k3d_preflight`), 테스트 시작 전 실행 중 k3d 자동 정지(`k3d_stop_if_running`), `kc`(`kubectl --context k3d-board`) 제공 | 프로필 목록, `FORCE`, `K3D_*`, `deploy/k8s/budgets.txt` | 메모리 초과·충돌 차단 또는 k3d 컨테이너 정지 |
| [`scripts/_sonar.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/_sonar.sh) | SonarQube 단독 모드·자격 관리 라이브러리(251줄) | k3s/k3d/Testcontainers/잠금/`MemAvailable < 2600Mi` 검사(`sonar_preflight`), 테스트 진입점용 차단(`sonar_refuse_if_running`), API `/api/system/status` UP 대기, 관리자 비밀번호 랜덤 교체 및 `GLOBAL_ANALYSIS_TOKEN` 발급(`~/.config/board-sonar` 권한 600 저장, CI 마스킹) | `SONAR_HOST_URL`, `SONAR_CONFIG_DIR`, `SONAR_TOKEN`, `/proc/meminfo`, `podman compose` | 안전한 로컬/CI 자격 파일 및 단독 모드 보장 |
| [`scripts/vm.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/vm.sh) | Rocky 개발 VM CLI | `create`(이미지 SHA-256·raw 변환·seed ISO·AppleScript·cloud-init 대기), `start`, `stop`(정상 종료 후 타임아웃 시 강제 종료), `status`(IP·메모리·OS/커널 버전 일치 검사), `ssh`, `ssh-config`, `preflight`, `run`, `on-mac` 제공 | 하위 명령 + 인자, `VM_*` 환경변수 | UTM VM 생성·제어·상태 보고·원격 실행 |
| [`scripts/k3d.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/k3d.sh) | 로컬 k3d 플랫폼 CLI(251줄) | 모든 진입점에서 `k3d_preflight` 선행. `up`(이미지 빌드→클러스터 생성/시작→로컬 레지스트리 push→base/Secret/프로필 적용→Job/롤아웃 대기), `profile`(동적 프로필 전환·삭제), `smoke`(health UP 확인), `stop`, `down` | 하위 명령, `PROFILES`(기본 `core`), `SKIP_BUILD`, `POSTGRES_*`/`MINIO_*`/`JWT_SECRET`/`OTP_HASH_KEY` | 로컬 k8s 스택 기동·프로필 전환·스모크 검증·종료 |
| [`scripts/k8s-validate.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/k8s-validate.sh) | 오프라인 k8s 매니페스트 검증기 | `kubectl kustomize` 렌더 결과를 `deploy/k8s/schemas/` 기준 `kubeconform -strict`로 검증; `--update-schemas`로 고정 커밋 SHA에서 스키마 갱신 | 대상 디렉터리(기본 `base` + `profiles/*`) 또는 `--update-schemas` | 스키마 위반 시 exit ≠ 0, 갱신 시 `deploy/k8s/schemas/*.json` |
| [`scripts/sonar.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/sonar.sh) | SonarQube 로컬·CI 진입 CLI | `up`, `down [--purge]`, `status`, `init`(CI용 대기+암호/토큰 생성), `scan`(백엔드 `./gradlew -Pcoverage test jacocoTestReport sonar` + 프론트 vitest lcov + scanner 컨테이너, `qualitygate.wait=true`), `refuse-if-running` | 하위 명령, `SONAR_*`, `VM_SSH_HOST`(macOS 프록시) | SonarQube 기동·품질 게이트 분석 통과/실패 |
| [`scripts/local-env.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/local-env.sh) | `.env` 안전 export 변환기 | 지정된 `.env` 파일을 셸 문법으로 파싱하되 **이미 환경에 정의된 변수는 덮어쓰지 않고** 미정의 키만 `export KEY='...'` 형태로 출력(문법 오류 시 exit 1) | 파일 경로(기본 `.env`), 현재 환경변수 | `eval` 가능한 `export` 구문(stdout) |
| [`scripts/frontend-deps.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/frontend-deps.sh) | 프론트 의존성 lock 동기화기 | `package.json`+`package-lock.json` SHA-256을 `node_modules/.deps-stamp`와 대조해 불일치 시 원자적 `mkdir` 락(`.deps-lock`, stale PID 복구)을 잡고 `npm ci` 실행 후 스탬프 기록 | `FRONTEND_DIR`, `FRONTEND_DEPS_LOCK_TIMEOUT`(600s) | 최신화된 `frontend/node_modules` 및 `.deps-stamp` |
| [`scripts/build-diagrams.py`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/build-diagrams.py) | DOT → SVG 렌더·문서 동기화기(315줄) | `diagrams/*.dot`을 `dot -Tsvg`로 렌더하고 센티넬 hex를 CSS 라이트/다크 변수로 치환, `README.md`·`docs/*.md`의 `<!--dot:*-->` 블록 갱신; `--check`로 CI 최신성 검증(`render-env.txt` 기반 바이트/구조 비교), `--env`로 환경 출력 | CLI 플래그(`--check`, `--env`), `diagrams/*.dot`, `diagrams/render-env.txt` | `docs/diagrams/*.svg`, 문서 마커 갱신 또는 diff/exit 1 |
| [`scripts/build-backend.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/build-backend.sh) | 백엔드 ARM64 ECR 빌드·푸시 | ECR 로그인 후 `docker buildx build --platform linux/arm64`로 `backend/Dockerfile` 빌드해 `<sha>` 및 `latest` 태그로 push | `AWS_REGION`, `ECR_REPOSITORY_URL`, 선택 `IMAGE_TAG`·`DRY_RUN`·`ALLOW_DIRTY` | ECR 이미지 `<sha>` + `latest` |
| [`scripts/deploy-backend.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/deploy-backend.sh) | SSM 원격 백엔드 배포기 | `docker-compose.prod.yml`·`render-env.sh`·`remote-deploy.sh`를 base64 인라인해 `aws ssm send-command`(`AWS-RunShellScript`) 전송 후 `get-command-invocation` 폴링 | `AWS_REGION`, `ECR_REPOSITORY_URL`, `INSTANCE_ID`, 선택 `IMAGE_TAG`·`DEPLOY_DIR`·`SSM_PARAMETER_PATH`·`LOG_GROUP`·`DRY_RUN` | EC2 원격 stdout/stderr 출력 및 배포 성공/실패 코드 |
| [`scripts/deploy-frontend.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/deploy-frontend.sh) | 프론트 정적 S3/CF 배포기 | `npm ci && npm run build` → `_next/static` 먼저 sync(`max-age=31536000, immutable`, 삭제 없음) → 나머지 HTML/RSC sync(`no-cache` + `--delete`) → CloudFront `/*` invalidation | `AWS_REGION`, `WEB_BUCKET`, `DISTRIBUTION_ID`, 선택 `SKIP_BUILD`·`FRONTEND_OUT_DIR`·`DRY_RUN` | S3 객체 업로드 및 CloudFront 무효화 ID |
| [`scripts/put-secrets.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/put-secrets.sh) | SSM Parameter Store 시크릿 업로드 | `terraform output app_env` + `cognito_client_secret` + 입력 파일(`KEY=VALUE`)을 병합해 `<SSM_PARAMETER_PATH>/<KEY>`에 저장(민감 키는 SecureString, `--generate-missing` 시 필수 3키 32B hex 생성) | `[--generate-missing] [--no-terraform] <입력파일>`, `AWS_REGION`, `SSM_PARAMETER_PATH`, `TF_DIR` | SSM 파라미터 생성/갱신 및 처리 요약 |
| [`scripts/tf-outputs.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/tf-outputs.sh) | Terraform output → 배포 env 매핑기 | `infra/main`의 `terraform output -json`에서 필수 5개+선택 3개 출력을 CI 변수명(`AWS_REGION`, `ECR_REPOSITORY_URL`, `WEB_BUCKET`, `DISTRIBUTION_ID`, `INSTANCE_ID` 등)으로 export 또는 `-- <명령>` 래핑 실행 | `TF_DIR`(기본 `infra/main`), 선택 `-- <명령...>` | `export` 문 출력 또는 하위 명령 실행 결과 |
| [`scripts/cost.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/cost.sh) | Infracost 월 비용 추정 진입점 | macOS면 VM 프록시. `breakdown [상한]`(표 출력 + `cost-guard.sh` 검사), `diff [ref]`(`git archive` 기준 ref와 diff JSON/표 생성). 키/CLI 미설치 시 경고 후 0 스킵 | `breakdown\|diff`, `INFRACOST_API_KEY`(또는 VM 설정), `COST_OUT_DIR` | 월 비용 표, `breakdown.json`/`base.json`/`diff.json`, 상한 검사 결과 |
| [`scripts/cost-guard.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/cost-guard.sh) | 월 비용 상한 검사기 | Infracost JSON의 전체 또는 `--project` 월 비용이 상한(인자 > `COST_LIMIT_USD` > 30 USD)을 초과하는지 판정 | `[--project <이름>] <JSON> [상한]` | 종료 코드 `0`(통과), `1`(상한 초과), `2`(형식/입력 오류) |
| [`scripts/e2e.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/e2e.sh) | Playwright E2E 스택 오케스트레이터(166줄) | k3d 정지 → 별도 Compose(`board-e2e`, 포트 55432/59000) 기동 → 백엔드 `bootJar` 실행(:18080, `SMS_PROVIDER=console`)·관리자 가입 후 재시작 승격 → `next dev`(:3100) 기동 → `npx playwright test` → 종료 시 `_proc.sh`로 프로세스 그룹·Compose 완전 정리(`E2E_KEEP` 지원) | `E2E_*` 포트/계정 환경변수, `frontend/e2e/smoke.spec.ts` | Playwright 테스트 결과 및 `frontend/e2e/artifacts/`(로그·리포트·스크린샷) |
| [`scripts/test.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/test.sh) | 통합 테스트 마스터 러너(81줄) | macOS면 VM 프록시(`VM_PROXY=0` 예외). Sonar 실행 거부 + k3d 정지 → `scripts/test/*` 9종(shellcheck·actionlint·가짜 CLI 테스트) → Terraform `fmt`/`init -backend=false`/`validate`/`test` → 백엔드 `./gradlew test` → 프론트 `vitest run` 순차 실행 | `VM_PROXY`, `REQUIRE_LINTERS`, `TF_PLUGIN_CACHE_DIR` | 전 계층 통합 테스트 합격/불합격 |
| [`scripts/test-integration.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/test-integration.sh) | 백엔드 통합 테스트 러너 | macOS VM 프록시 + Sonar 차단 + k3d 정지 후 Testcontainers 기반 백엔드 통합 테스트 실행 | `VM_PROXY`, Gradle test 환경 | 통합 테스트 실행 결과 |
| [`scripts/ci/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/ci) · [`install-infracost.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/ci/install-infracost.sh) | CI용 Infracost 고정 버전 설치기 | `amd64`/`arm64`별 고정 버전·SHA-256 검증 후 지정 디렉터리에 `infracost` 바이너리 설치(동일 버전 존재 시 스킵) | `<설치 디렉터리>`, `INFRACOST_VERSION`/`INFRACOST_SHA256_*` | 검증된 `infracost` 실행 파일 |
| [`scripts/test/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/test) | 셸·인프라·도구 오프라인 테스트 스위트 | 실제 AWS/Docker/UTM/Infracost API 없이 가짜 CLI·픽스처로 모든 운영 스크립트·규약을 검증 | `scripts/test.sh` 호출, `REQUIRE_LINTERS` | 스위트별 PASS/FAIL 리포트 |
| [`scripts/test/cf_function_test.mjs`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/test/cf_function_test.mjs) | CloudFront Function 단위 테스트 | `index_rewrite.js`를 Node에서 직접 로드해 `viewer-request`/`viewer-response` 리라이트, 404 상태 변환, `/api/*`·`/uploads/*` 패스스루, `PAGES` 배열과 `frontend/src/app/**/page.tsx` 1:1 일치 검증 | `index_rewrite.js`, `frontend/src/app` 디렉터리 트리 | Node assertion 통과/실패 |
| [`scripts/test/cost_test.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/test/cost_test.sh) | Infracost·비용 가드 오프라인 테스트(431줄) | 가짜 `curl`/`infracost`/`uname`과 `fixtures/infracost/*.json`으로 설치 SHA-256, `install.sh` 버전 동기화, 스팟 환산 시간 산식, `cost-guard.sh` 경계값, `cost.sh` breakdown/diff 동작 검증 | `fixtures/infracost/*.json`, 가짜 PATH | 비용 스크립트 검증 결과 |
| [`scripts/test/deploy_test.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/test/deploy_test.sh) | 배포 스크립트·워크플로 테스트(712줄) | `shellcheck`·`actionlint`, `DRY_RUN=1` 출력, 가짜 `aws`/`docker`/`terraform`/`curl`/`npm`으로 `build-backend`·`deploy-backend`·`remote-deploy`(롤백 포함)·`render-env`·`deploy-frontend`·`put-secrets`·`tf-outputs`·`smoke_test` 검증 | `scripts/*.sh`, `deploy/*.sh`, `.github/workflows/*.yml` | 배포 자동화 계약 검증 결과 |
| [`scripts/test/k8s_test.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/test/k8s_test.sh) | k8s 매니페스트·k3d 절차 테스트(756줄) | `k8s-validate.sh` 오프라인 검증, 모든 컨테이너 `requests`/`limits`·`budgets.txt` 합계 ≤ 예산 확인, 가짜 CLI로 `k3d.sh` 사전 검사(메모리·TC·Sonar·예산·`FORCE=1`) 및 자동 정지 검증 | `deploy/k8s/**`, `scripts/k3d.sh`, `scripts/_k3d.sh` | k8s/k3d 규율 검증 결과 |
| [`scripts/test/platform_test.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/test/platform_test.sh) | `infra/platform` 노드 스크립트 테스트(367줄) | 가짜 `blkid`/`mkfs.xfs`/`mount`/`systemctl`로 `data-volume.sh`(포맷·재실행·fstab·SELinux·가드)와 `node-ready.sh` 및 `B3` 금지 서비스 배제 검증 | `infra/platform/modules/k3s_node/files/*.sh`, `infra/platform/**` | 플랫폼 노드 부트스트랩 검증 결과 |
| [`scripts/test/repo_test.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/test/repo_test.sh) | 리포 골격·다이어그램·설정 테스트(203줄) | 필수 파일·Makefile 타깃·`build-diagrams.py --check`·`.tool-versions` 등 저장소 불변식 검증 | 리포 파일 구조, `diagrams/` | 골격 일관성 검증 결과 |
| [`scripts/test/smoke_test.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/test/smoke_test.sh) | 운영 배포 HTTP 스모크 테스트(95줄) | `SMOKE_BASE_URL` 대상으로 `/api/actuator/health`(200 UP), `/`(200 HTML + `no-cache`), 참조된 `/_next/static/*`(200 + `immutable`) 읽기 전용 검증(변수 없으면 SKIP) | `SMOKE_BASE_URL`, `SMOKE_TIMEOUT` | 항목별 OK/FAIL 또는 SKIP(exit 0) |
| [`scripts/test/sonar_test.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/test/sonar_test.sh) | SonarQube 스크립트·CI 동기화 테스트(760줄) | 가짜 `podman`/`curl`/`ssh`로 단독 모드 사전 검사, API 암호 교체·토큰 생성, `compose.yaml`↔`sonar.yml` 이미지 다이제스트 일치, `scan` 게이트 실패 처리 검증 | `scripts/sonar.sh`, `scripts/_sonar.sh`, `deploy/sonar/*`, `.github/workflows/sonar.yml` | Sonar 자동화 검증 결과 |
| [`scripts/test/tools_test.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/test/tools_test.sh) | 로컬 도구 규율 테스트(430줄) | `build-diagrams.py --check` 환경 핀/구조 비교, `_proc.sh` TERM→KILL 정리, `frontend-deps.sh` 해시·락, `local-env.sh`·`Makefile` env 격리 검증 | `scripts/build-diagrams.py`, `_proc.sh`, `frontend-deps.sh`, `local-env.sh`, `Makefile` | 로컬 도구 회귀 검증 결과 |
| [`scripts/test/vm_test.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/test/vm_test.sh) | Rocky VM·Podman·install.sh 테스트(1135줄) | 가짜 `utmctl`/`ssh`/`qemu-img`로 `vm.sh` create/start/stop/status/ssh·신원 검증(`TASK-69`)·`UseKeychain` 유지·`deploy/rocky/install.sh` 고정 SHA/SELinux/fstab 검증 | `scripts/vm.sh`, `_vm.sh`, `deploy/rocky/install.sh`, `deploy/dev-vm/create-vm.applescript` | VM 생명주기·보안 검증 결과 |
| [`scripts/test/fixtures/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/test/fixtures) · [`infracost/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/test/fixtures/infracost) (7개 JSON: [`breakdown-broken.json`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/test/fixtures/infracost/breakdown-broken.json), [`breakdown-exact.json`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/test/fixtures/infracost/breakdown-exact.json), [`breakdown-null.json`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/test/fixtures/infracost/breakdown-null.json), [`breakdown-over.json`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/test/fixtures/infracost/breakdown-over.json), [`breakdown-two-projects.json`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/test/fixtures/infracost/breakdown-two-projects.json), [`breakdown-under.json`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/test/fixtures/infracost/breakdown-under.json), [`diff-two-projects.json`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/test/fixtures/infracost/diff-two-projects.json)) | Infracost 테스트 픽스처 7종 | 깨진 JSON(`broken`), 정확히 $30(`exact`), null 비용(`null`), 상한 초과(`over`), 미만(`under`), 2개 프로젝트 breakdown/diff 샘플 제공 | `scripts/test/cost_test.sh` → `cost-guard.sh`/`cost.sh` | 경계값·오류 코드(0/1/2) 결정적 테스트 입력 |

##### 1.3.5 인프라 — Terraform (`infra/`, 82개 파일)

> 모든 스택·모듈은 Terraform `>= 1.10`, `hashicorp/aws ~> 6.0`을 요구하며, 모든 `*.tftest.hcl`은 `mock_provider "aws"` 기반 오프라인 검증을 수행합니다.

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`infra/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra) | AWS IaC 루트 디렉터리 | 상태 버킷(`bootstrap`), 레거시 운영 스택(`main`), 신규 단일 k3s 노드 플랫폼 스택(`platform`)을 3개 루트 스택으로 분리 관리 | `terraform` CLI, `envs/*.tfvars`, `envs/*.backend.hcl` | AWS 인프라 리소스 및 스택 출력값 |
| [`infra/bootstrap/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/bootstrap) | Terraform 원격 State 버킷 스택(계정당 1회) | S3 native lockfile(`use_lockfile = true`)을 지원하는 암호화·버저닝·HTTPS 강제 S3 state 버킷 생성 | 로컬 state, `variables.tf` | S3 state 버킷 및 `backend_config` 스니펫 |
| [`infra/bootstrap/.terraform.lock.hcl`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/bootstrap/.terraform.lock.hcl) | 프로바이더 의존성 락 | `registry.terraform.io/hashicorp/aws` 버전·해시 고정 | `terraform init` | 재현 가능한 프로바이더 바이너리 검증 |
| [`infra/bootstrap/README.md`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/bootstrap/README.md) | `bootstrap` 1회 적용 가이드 | 로컬 state로 state 버킷을 생성하고 `backend_config`를 추출하는 절차 안내 | 운영자 | `infra/main`·`infra/platform` 백엔드 설정 절차 |
| [`infra/bootstrap/versions.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/bootstrap/versions.tf) | 버전·프로바이더 제약 | Terraform `>= 1.10`, `aws ~> 6.0`, 기본 AWS provider 리전 바인딩 선언 | `var.region` | 프로바이더 구성 |
| [`infra/bootstrap/variables.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/bootstrap/variables.tf) | 입력 변수 4종 선언 | `region`, `state_bucket_name`(명명 검증), `state_key`, `noncurrent_version_days` 정의 | `terraform apply -var` | `main.tf`·`outputs.tf` 변수 참조 |
| [`infra/bootstrap/main.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/bootstrap/main.tf) | S3 state 버킷 리소스 7종 | `aws_s3_bucket`(prevent_destroy), versioning, SSE 암호화, PublicAccessBlock, OwnershipControls, 비현행 버전 lifecycle, TLS 강제 bucket policy 생성 | `variables.tf` 4개 변수 | 하드닝된 S3 state 버킷 |
| [`infra/bootstrap/outputs.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/bootstrap/outputs.tf) | 출력 2종 | `state_bucket`(버킷명), `backend_config`(`prod.backend.hcl`용 텍스트) 노출 | `aws_s3_bucket.state` | 다른 스택 `init -backend-config` 입력 |
| [`infra/bootstrap/tests/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/bootstrap/tests) · [`bootstrap.tftest.hcl`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/bootstrap/tests/bootstrap.tftest.hcl) | `bootstrap` 오프라인 plan 테스트 | 4개 run(`state_bucket_hardened`, `policy_and_lifecycle`, `backend_config_output`, `invalid_bucket_name_rejected`) 검증 | `mock_provider "aws"` | state 버킷 보안·출력·검증 규칙 통과 |
| [`infra/main/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main) | 레거시 AWS 운영 스택 루트(49개 파일) | `network`→`backend_host`(EC2 Compose+EBS+DLM)+`uploads`(S3)→`frontend_cdn`(CloudFront+S3+ECR)+`dns_cert`(선택)+`cognito`+`ci_oidc`(선택) 7개 모듈 배선(`TASK-52`에서 철거 예정) | `envs/prod.backend.hcl`, `envs/prod.tfvars` | CloudFront 단일 오리진 풀스택 인프라 및 `app_env` 출력 |
| [`infra/main/.terraform.lock.hcl`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/.terraform.lock.hcl) | `main` 스택 프로바이더 락 | `hashicorp/aws` 버전·해시 고정 | `terraform init` | 일관된 프로바이더 검증 |
| [`infra/main/versions.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/versions.tf) | Terraform/AWS 버전 제약 | `>= 1.10`, `aws ~> 6.0` 선언 | Terraform 코어 | 호환성 검증 |
| [`infra/main/backend.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/backend.tf) | S3 원격 state partial backend | `backend "s3" { use_lockfile = true }` 선언 | `envs/prod.backend.hcl` | S3 원격 state 저장·잠금 |
| [`infra/main/providers.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/providers.tf) | AWS 프로바이더 2개 구성 | 기본 리전 프로바이더(`var.region`) + CloudFront ACM용 `us-east-1` alias 프로바이더 구성 | `var.region`, `var.environment`, `var.name` | 기본 태그 및 리전별 프로바이더 |
| [`infra/main/envs/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/envs) · [`prod.backend.hcl`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/envs/prod.backend.hcl) | `main` prod 원격 backend 설정 | `bootstrap` 버킷명·키(`main/prod/terraform.tfstate`)·리전 주입 템플릿 | `terraform init -backend-config` | 원격 state 연결 |
| [`infra/main/envs/prod.tfvars`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/envs/prod.tfvars) | `main` prod 변수 값 파일 | us-east-1, `t4g.small`, 버킷·ECR·SSM 경로·도메인/CI 토글 기본값 지정 | `terraform plan/apply -var-file` / Infracost | 프로덕션 리소스 파라미터 |
| [`infra/main/variables.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/variables.tf) | `main` 스택 입력 변수 23종 | `region`, `environment`, `name`, `availability_zone`, `instance_type`, `data_volume_size`, 버킷·ECR·SSM·로그·Cognito·`domain_name`·`github_repository` 등 23개 변수 정의 | `prod.tfvars` 또는 `-var` | 7개 모듈 입력 파라미터 |
| [`infra/main/main.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/main.tf) | 7개 하위 모듈 조합 루트 | `network`, `uploads`, `backend_host`, `dns_cert`(조건부), `frontend_cdn`, `cognito`, `ci_oidc`(조건부) 모듈 간 ARN·도메인·정책 배선 | `variables.tf` | 7개 모듈 인스턴스 및 통합 아키텍처 |
| [`infra/main/outputs.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/outputs.tf) | `main` 출력 18종 | `cloudfront_domain`, `distribution_id`, `public_base_url`, `instance_id`, `eip_public_dns`, `ecr_repository_url`, `web_bucket`, `uploads_bucket`, `cognito`, `cognito_client_secret`(sensitive), `ci_role_arn`, `log_group`, `ssm_parameter_path`, `data_mount_path`, `deploy_dir`, `region`, `dns_name_servers`, `app_env` | 하위 모듈 outputs | `scripts/tf-outputs.sh`·`put-secrets.sh`·배포 스크립트 입력 |
| [`infra/main/tests/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/tests) · [`main.tftest.hcl`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/tests/main.tftest.hcl) | `main` 루트 스택 통합 테스트 | 6개 run(`defaults_cloudfront_domain`, `wiring`, `outputs`, `custom_domain`, `ci_enabled`, `cognito_local_callback`) 검증 | `mock_provider "aws"` | 모듈 배선·토글·출력 정합성 검증 |
| [`infra/main/modules/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules) | `main` 스택 재사용 모듈 7종 디렉터리 | `network`, `backend_host`, `uploads`, `frontend_cdn`, `dns_cert`, `cognito`, `ci_oidc` 모듈 보관 | `infra/main/main.tf`, `infra/platform/main.tf`(일부 재사용) | AWS 리소스 모듈 출력 |
| [`infra/main/modules/backend_host/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/backend_host) (`main.tf`, `variables.tf`, `outputs.tf`, `versions.tf`, `user_data.sh.tftpl`, `tests/backend_host.tftest.hcl`) | EC2 Compose 백엔드 호스트 모듈(6개 파일) | [`main.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/backend_host/main.tf): AL2023 arm64 `t4g.small`(IMDSv2) + 데이터 EBS + EIP + DLM 일일 스냅샷 + CloudFront prefix list 전용 SG(8080, SSH 없음) + SSM/ECR/CW/SMS IAM Role 등 16개 리소스.<br>[`variables.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/backend_host/variables.tf)(21 vars), [`outputs.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/backend_host/outputs.tf)(13 outs: `instance_id`, `public_dns`, `data_volume_id`, `app_policy_json` 등), [`versions.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/backend_host/versions.tf), [`user_data.sh.tftpl`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/backend_host/user_data.sh.tftpl)(Nitro NVMe 볼륨 ID 탐색·포맷·마운트·Docker/Compose 설치), [`tests/backend_host.tftest.hcl`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/backend_host/tests/backend_host.tftest.hcl)(8 runs) | `vpc_id`, `subnet_id`, `availability_zone`, `instance_type`, `data_volume_size`, `ecr_repository_arn`, `ssm_parameter_path`, `extra_policy_jsons` 등 21개 변수 | EC2·EIP·EBS·DLM·SG·IAM 및 `instance_id`/`public_dns`/`log_group_name` 등 13개 출력 |
| [`infra/main/modules/ci_oidc/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/ci_oidc) (`main.tf`, `variables.tf`, `outputs.tf`, `versions.tf`, `tests/ci_oidc.tftest.hcl`) | GitHub Actions OIDC 배포 Role 모듈(5개 파일) | [`main.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/ci_oidc/main.tf): OIDC Provider(선택 생성) + `repo:<owner>/<repo>:ref:refs/heads/<branch>` 정확 일치 trust Role + ECR/S3/CF/SSM 최소 권한 정책 3개 리소스.<br>[`variables.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/ci_oidc/variables.tf)(9 vars), [`outputs.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/ci_oidc/outputs.tf)(3 outs: `role_arn`, `oidc_provider_arn`, `policy_json`), [`versions.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/ci_oidc/versions.tf), [`tests/ci_oidc.tftest.hcl`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/ci_oidc/tests/ci_oidc.tftest.hcl)(5 runs) | `github_repository`, `github_branch`, 대상 ECR/S3/CF/EC2 ARN 등 9개 변수 | 장기 키 없는 OIDC 배포 IAM Role ARN |
| [`infra/main/modules/cognito/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/cognito) (`README.md`, `main.tf`, `variables.tf`, `outputs.tf`, `versions.tf`, `tests/cognito.tftest.hcl`) | Cognito OIDC User Pool 모듈(6개 파일) | [`main.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/cognito/main.tf): `aws_cognito_user_pool`, app client(secret 생성), Hosted UI domain, managed login branding 4개 리소스(`main`·`platform` 공용).<br>[`README.md`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/cognito/README.md), [`variables.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/cognito/variables.tf)(9 vars), [`outputs.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/cognito/outputs.tf)(8 outs: `user_pool_id`, `issuer_uri`, `client_id`, `client_secret`, `domain_url` 등), [`versions.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/cognito/versions.tf), [`tests/cognito.tftest.hcl`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/cognito/tests/cognito.tftest.hcl)(10 runs) | `name`, `public_base_url`, `domain_prefix`, `callback_urls`, `logout_urls`, `managed_login_version`, `deletion_protection` 등 9개 변수 | Spring OAuth2 `COGNITO_*` 설정용 출력 8종 |
| [`infra/main/modules/dns_cert/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/dns_cert) (`main.tf`, `variables.tf`, `outputs.tf`, `versions.tf`, `tests/dns_cert.tftest.hcl`) | 커스텀 도메인 Route53 + ACM 모듈(5개 파일) | [`main.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/dns_cert/main.tf): 기존/신규 Hosted Zone + `us-east-1` ACM DNS 검증 인증서 + CloudFront A/AAAA Alias 5개 리소스.<br>[`variables.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/dns_cert/variables.tf)(7 vars), [`outputs.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/dns_cert/outputs.tf)(4 outs: `certificate_arn`, `aliases`, `zone_id`, `name_servers`), [`versions.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/dns_cert/versions.tf), [`tests/dns_cert.tftest.hcl`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/dns_cert/tests/dns_cert.tftest.hcl)(5 runs) | `domain_name`, `zone_name`, `create_hosted_zone`, `cloudfront_domain_name` 등 7개 변수 | 검증된 ACM ARN 및 Route53 별칭 레코드 |
| [`infra/main/modules/frontend_cdn/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/frontend_cdn) (`main.tf`, `variables.tf`, `outputs.tf`, `versions.tf`, `functions/index_rewrite.js`, `tests/frontend_cdn.tftest.hcl`) | 단일 오리진 CloudFront + web S3 + ECR 모듈(6개 파일) | [`main.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/frontend_cdn/main.tf): ECR 리포지토리+라이프사이클, OAC 전용 web S3, CloudFront Function, API OriginRequestPolicy(`CloudFront-Viewer-Address` 포함), 단일 Distribution(기본=S3, `/api/*`=EC2, `/uploads/*`=uploads S3) 11개 리소스.<br>[`functions/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/frontend_cdn/functions) · [`index_rewrite.js`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/frontend_cdn/functions/index_rewrite.js)(`cloudfront-js-2.0`: `viewer-request`에서 `PAGES` 9개 경로→`/x/index.html`, 미등록 경로→`/404.html`, `/api/*`·`/uploads/*` 패스스루; `viewer-response`에서 `/404.html` 200→404 변환).<br>[`variables.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/frontend_cdn/variables.tf)(13 vars), [`outputs.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/frontend_cdn/outputs.tf)(11 outs), [`versions.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/frontend_cdn/versions.tf), [`tests/frontend_cdn.tftest.hcl`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/frontend_cdn/tests/frontend_cdn.tftest.hcl)(9 runs) | `web_bucket_name`, `ecr_repository_name`, `api_origin_domain`, `uploads_bucket_regional_domain_name`, `aliases`, `acm_certificate_arn` 등 13개 변수 | CloudFront 도메인·ID, web S3 버킷, ECR URL 등 11개 출력 |
| [`infra/main/modules/network/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/network) (`main.tf`, `variables.tf`, `outputs.tf`, `versions.tf`, `tests/network.tftest.hcl`) | 최소 VPC·퍼블릭 서브넷 모듈(5개 파일) | [`main.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/network/main.tf): NAT 없는 VPC 1 + Public Subnet 1 + IGW + Route Table 6개 리소스(`main`·`platform` 공용).<br>[`variables.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/network/variables.tf)(5 vars: `name`, `vpc_cidr`, `public_subnet_cidr`, `availability_zone`, `tags`), [`outputs.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/network/outputs.tf)(3 outs: `vpc_id`, `subnet_id`, `availability_zone`), [`versions.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/network/versions.tf), [`tests/network.tftest.hcl`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/network/tests/network.tftest.hcl)(3 runs) | VPC/서브넷 CIDR, AZ 등 5개 변수 | `vpc_id`, `subnet_id`, `availability_zone` |
| [`infra/main/modules/uploads/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/uploads) (`README.md`, `main.tf`, `variables.tf`, `outputs.tf`, `versions.tf`, `tests/uploads.tftest.hcl`) | 이미지 첨부 S3 버킷 모듈(6개 파일) | [`main.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/uploads/main.tf): 퍼블릭 차단·암호화 S3 + 브라우저 presigned PUT CORS + `status=pending` 1일 만료 lifecycle + CloudFront OAC 읽기 전용 정책 + 앱 IAM 정책 JSON 등 7개 리소스.<br>[`README.md`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/uploads/README.md), [`variables.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/uploads/variables.tf)(6 vars), [`outputs.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/uploads/outputs.tf)(7 outs: `bucket_name`, `app_policy_json`, `bucket_regional_domain_name` 등), [`versions.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/uploads/versions.tf), [`tests/uploads.tftest.hcl`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/uploads/tests/uploads.tftest.hcl)(8 runs) | `bucket_name`, `allowed_origins`, `cloudfront_distribution_arn`, `pending_expiration_days` 등 6개 변수 | S3 버킷 및 `backend_host` 전달용 `app_policy_json` 등 7개 출력 |
| [`infra/platform/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform) | 신규 실배포 플랫폼 스택 루트(`decision-11`, 26개 파일) | 관리형 DB/LB/CloudFront 없이 단일 Rocky 9.8 `t4g.large` 스팟 k3s 노드에서 앱·DB·Kafka·MinIO·모니터링을 모두 실행하는 스택 | `envs/prod.backend.hcl`, `envs/prod.tfvars` | 스팟 k3s 노드, 데이터 gp3 볼륨, 선택 LB/DLM/Budgets, Cognito |
| [`infra/platform/.terraform.lock.hcl`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/.terraform.lock.hcl) · [`versions.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/versions.tf) · [`backend.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/backend.tf) · [`providers.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/providers.tf) | `platform` 스택 코어 설정(4개 파일) | `bootstrap` state 버킷 공유(`platform/terraform.tfstate` 키 분리), `use_lockfile = true`, `aws ~> 6.0`, 기본 태그 프로바이더 정의 | `envs/prod.backend.hcl`, `var.region` | 원격 state 연결 및 프로바이더 바인딩 |
| [`infra/platform/envs/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/envs) · [`prod.backend.hcl`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/envs/prod.backend.hcl) · [`prod.tfvars`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/envs/prod.tfvars) | `platform` prod 백엔드·변수 파일(2개 파일) | S3 state 키 `platform/terraform.tfstate`와 `t4g.large` 스팟·`enable_lb_node=false`·`budget_monthly_usd` 등 prod 변수 값 지정 | `terraform init/plan/apply`, `infracost.yml` | 프로덕션 플랫폼 파라미터 |
| [`infra/platform/variables.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/variables.tf) | `platform` 입력 변수 20종 | `region`, `node_instance_type`, `data_volume_size`, `data_snapshot_id`, `repo_commit`(고정 SHA), `k3s_install_cmd`, `domain_name`, `enable_lb_node`, `enable_snapshots`, `budget_monthly_usd`, `budget_email`, `cognito_*` 등 20개 변수 정의 | `prod.tfvars` | 루트·모듈 리소스 파라미터 |
| [`infra/platform/main.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/main.tf) | `platform` 모듈 조합 루트 | `../main/modules/network`·`../main/modules/cognito` 재사용 + 신규 `k3s_node`·`lb_node`(조건부 `enable_lb_node`) 배선 | `variables.tf` | 플랫폼 4개 모듈 배선 |
| [`infra/platform/budgets.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/budgets.tf) | AWS Budgets 월 비용 경보 | `budget_email` 설정 시 무료 `aws_budgets_budget.monthly` 생성 | `budget_monthly_usd`, `budget_email` | 월 예산 초과 시 이메일 알림 |
| [`infra/platform/snapshots.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/snapshots.tf) | 데이터 EBS DLM 일일 스냅샷 | `enable_snapshots` 활성화 시 `aws_iam_role.dlm` + `aws_dlm_lifecycle_policy.data`로 k3s 데이터 볼륨 일일 스냅샷 구성 | `enable_snapshots`, `snapshot_time_utc`, `snapshot_retain_count`, `k3s_node.snapshot_tag` | 자동화된 gp3 일일 스냅샷 |
| [`infra/platform/outputs.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/outputs.tf) | `platform` 출력 13종 | `region`, `vpc_id`, `subnet_id`, `node_instance_id`, `node_public_ip`, `node_ready_check`, `repo_commit`, `data_volume_id`, `public_base_url`, `lb_public_ip`, `cognito`, `cognito_client_secret`, `managed_services` | 하위 모듈 outputs | 운영자 SSM 접속·준비 점검·배포 정보 |
| [`infra/platform/tests/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/tests) · [`platform.tftest.hcl`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/tests/platform.tftest.hcl) | `platform` 루트 스택 오프라인 테스트 | 7개 run(`network_reuse`, `node_wiring`, `node_bootstrap`, `toggles_default`, `toggles_on`, `b3_no_lb_by_default`, `b3_lb_node_on`) 검증 | `mock_provider "aws"` | 관리형 미사용·기본 LB 비활성화 등 불변식 검증 |
| [`infra/platform/modules/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/modules) · [`k3s_node/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/modules/k3s_node) (`main.tf`, `variables.tf`, `outputs.tf`, `versions.tf`, `user_data.sh.tftpl`, `files/data-volume.sh`, `files/node-ready.sh`, `tests/k3s_node.tftest.hcl`) | 단일 스팟 k3s 노드 모듈(8개 파일) | [`main.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/modules/k3s_node/main.tf): Rocky 9.8 arm64 AMI 조회 + `t4g.large` 스팟 EC2 + gp3 데이터 볼륨(스냅샷 복원 지원) + EIP + SG(80/443만, SSH 없음) + SSM/파라미터 최소 권한 IAM 12개 리소스.<br>[`user_data.sh.tftpl`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/modules/k3s_node/user_data.sh.tftpl): 고정 커밋 `deploy/rocky/install.sh --profile server` 실행 + 부트스트랩 스크립트 배치 + 선택 `k3s_install_cmd` 훅.<br>[`files/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/modules/k3s_node/files) · [`data-volume.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/modules/k3s_node/files/data-volume.sh)(NVMe 볼륨 ID 식별·XFS 포맷/마운트·fstab·SELinux 컨텍스트·서비스 디렉터리 생성), [`node-ready.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/modules/k3s_node/files/node-ready.sh)(배포 전 cloud-init·SELinux·마운트·Podman 점검).<br>[`variables.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/modules/k3s_node/variables.tf)(20 vars), [`outputs.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/modules/k3s_node/outputs.tf)(13 outs), [`versions.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/modules/k3s_node/versions.tf), [`tests/k3s_node.tftest.hcl`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/modules/k3s_node/tests/k3s_node.tftest.hcl)(16 runs) | `vpc_id`, `subnet_id`, `instance_type`, `data_volume_size`, `data_snapshot_id`, `repo_url`, `repo_commit`, `k3s_install_cmd` 등 20개 변수 | k3s 스팟 노드·데이터 볼륨·EIP·`ready_check_command` 등 13개 출력 |
| [`infra/platform/modules/lb_node/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/modules/lb_node) (`main.tf`, `variables.tf`, `outputs.tf`, `versions.tf`, `user_data.sh.tftpl`, `tests/lb_node.tftest.hcl`) | 선택 HAProxy TCP 패스스루 LB 모듈(6개 파일) | [`main.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/modules/lb_node/main.tf): 기본 꺼짐(`enable_lb_node=false`); 활성화 시 `t4g.small` + EIP + 80/443 SG + SSM IAM 8개 리소스 생성.<br>[`user_data.sh.tftpl`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/modules/lb_node/user_data.sh.tftpl): HAProxy 설치 및 80·443 TCP 그대로 `backend_ip`(k3s Traefik) 전달 구성(TLS 종료는 노드 cert-manager 유지).<br>[`variables.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/modules/lb_node/variables.tf)(8 vars), [`outputs.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/modules/lb_node/outputs.tf)(4 outs: `instance_id`, `public_ip`, `backend_ip`, `ami_id`), [`versions.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/modules/lb_node/versions.tf), [`tests/lb_node.tftest.hcl`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/modules/lb_node/tests/lb_node.tftest.hcl)(3 runs) | `vpc_id`, `subnet_id`, `ami_id`, `instance_type`, `backend_ip` 등 8개 변수 | HAProxy LB EC2·EIP 및 `public_ip` 출력 |

##### 1.3.6 백엔드 — Gradle · Docker · `src/main` (`backend/`, 210개 파일)

###### A. 빌드 · Docker · 애플리케이션 진입점 · `admin` · `attachment` · `auth/**` (102개 파일)

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`backend/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend) | Spring Boot 4.1.1 (Java 25) 백엔드 루트 | `/api` 컨텍스트 REST API, JPA/Flyway, 단일 SecurityFilterChain, S3/SMS 연동 구현 | HTTP `/api/**`, 환경변수, PostgreSQL, S3/MinIO, IdP | JSON 응답, 쿠키/JWT, DB 상태, S3 객체, SMS |
| [`backend/.dockerignore`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/.dockerignore) | Docker 빌드 컨텍스트 제외 규칙 | `build`, `.gradle`, `bin`, `out`, `*.iml`, `.idea`를 빌드 컨텍스트에서 제외 | `docker build` | 경량 빌드 컨텍스트 |
| [`backend/.gitattributes`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/.gitattributes) | 줄바꿈·바이너리 속성 고정 | `/gradlew` LF, `*.bat` CRLF, `*.jar` binary 지정 | Git checkout/commit | OS 간 Gradle wrapper 손상 방지 |
| [`backend/Dockerfile`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/Dockerfile) | 멀티스테이지 운영 컨테이너 이미지 | `eclipse-temurin:25-jdk`에서 `bootJar` 빌드 후 `jarmode=tools` 레이어 분리 → `eclipse-temurin:25-jre` non-root(`10001:10001`), `-XX:MaxRAMPercentage=60`, `JarLauncher` 실행 | `gradlew`, `build.gradle.kts`, `src/` | `linux/arm64` 실행 이미지(`EXPOSE 8080`) |
| [`backend/build.gradle.kts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/build.gradle.kts) | Gradle 빌드·의존성·품질 설정 | Spring Boot 4.1.1, Java 25, JPA/Flyway/Security/OAuth2/Session-JDBC/Actuator, libphonenumber, AWS SDK v2(url-connection-client 전용), ShedLock, Testcontainers/WireMock, `-Pcoverage` JaCoCo XML, SonarQube(`board-backend`) 구성 | `./gradlew` 태스크, `-Pcoverage`, `SONAR_*` | `bootJar`, JUnit 테스트 결과, JaCoCo XML |
| [`backend/settings.gradle.kts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/settings.gradle.kts) | Gradle 프로젝트 이름 정의 | `rootProject.name = "board"` 선언 | Gradle 초기화 | 루트 프로젝트 식별자 `board` |
| [`backend/gradle/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/gradle) · [`wrapper/gradle-wrapper.properties`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/gradle/wrapper/gradle-wrapper.properties) · [`gradle-wrapper.jar`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/gradle/wrapper/gradle-wrapper.jar) | Gradle Wrapper(9.7.1) 고정 배포본 | 지정된 배포 URL(`gradle-9.7.1-bin.zip`) 검증 및 자동 다운로드·부트스트랩 | `./gradlew` 실행 | 고정 버전 Gradle 런타임 |
| [`backend/gradlew`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/gradlew) · [`backend/gradlew.bat`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/gradlew.bat) | POSIX / Windows Gradle 실행 래퍼 | `gradle-wrapper.jar`로 빌드·테스트 태스크 위임 | CLI 태스크(`test`, `bootJar`, `bootRun`, `sonar`) | 빌드 산출물 및 종료 코드 |
| [`backend/src/main/java/com/example/board/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board) · [`BoardApplication.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/BoardApplication.java) | Spring Boot 메인 진입점 | `@SpringBootApplication`으로 컴포넌트 스캔 및 내장 Tomcat(`/api`) 기동 | `String[] args`, `application*.properties`, env | 실행 중인 Spring 웹 애플리케이션 |
| [`.../board/admin/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/admin) | 관리자 도메인 패키지(12개 파일) | `ROLE_ADMIN` 전용 사용자 정지/세션 폐기·글 숨김/복구·카테고리 CRUD·감사 로그 조회 제공 | `/api/admin/**` 요청(ADMIN 인증 + CSRF) | 관리 변경 JSON 응답 및 `admin_actions` 감사 행 |
| [`.../admin/AdminAction.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/admin/AdminAction.java) | 감사 로그 JPA 엔티티(`admin_actions`) | 불변 관리 이력(`adminId`, `action: Type`, `targetType: Target`, `targetId`, `reason`, `createdAt`) 모델링 | `AdminAudit.record(...)` | `admin_actions` 테이블 행 |
| [`.../admin/AdminActionController.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/admin/AdminActionController.java) | 감사 로그 조회 API | `GET /admin/actions` 최신순 페이징 조회 + 관리자 닉네임 배치 조회(`AdminActionResponse`) | `page`(0), `size` | `PageResponse<AdminActionResponse>` |
| [`.../admin/AdminActionRepository.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/admin/AdminActionRepository.java) | 감사 로그 JPA 리포지토리 | `AdminAction` 저장 및 페이징 조회 | `Pageable` | `Page<AdminAction>` |
| [`.../admin/AdminAudit.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/admin/AdminAudit.java) | 트랜잭션 강제 감사 기록 컴포넌트 | `Propagation.MANDATORY`로 호출 서비스 트랜잭션 안에서만 감사 행 기록(원자적 롤백 보장) | `(adminId, Type, targetId, reason)` | `admin_actions` 행 삽입 |
| [`.../admin/AdminCategoryController.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/admin/AdminCategoryController.java) | 관리자 카테고리 REST API | `POST /admin/categories`, `PATCH /admin/categories/{id}`, `DELETE /admin/categories/{id}` 처리 | `AdminCategoryRequests.Create/Update`, `id`, `AuthUser` | `CategoryResponse` 또는 204 |
| [`.../admin/AdminCategoryRequests.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/admin/AdminCategoryRequests.java) | 카테고리 생성/수정 요청 DTO | `Create`/`Update` 레코드: `slug`(`^[a-z0-9-]{2,30}$`), `name`(1~50), `sortOrder`(0~10000), `adminOnly` Bean Validation | JSON 요청 본문 | 검증된 DTO 또는 400 `validation` |
| [`.../admin/AdminCategoryService.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/admin/AdminCategoryService.java) | 카테고리 관리 서비스 | 생성·부분수정·삭제 수행, `categories_slug_uk` 충돌 시 409 `slug_taken` 변환, `AdminAudit` 동시 기록 | `AuthUser`, `id`, `Create/Update` | `CategoryResponse` 및 DB/감사 로그 반영 |
| [`.../admin/AdminPostController.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/admin/AdminPostController.java) | 관리자 글 조정 REST API | `POST /admin/posts/{id}/hide`, `unhide`, `restore` 처리 | `id`, 선택 `ReasonRequest`, `AuthUser` | `AdminPostResponse(id, hidden, deleted)` |
| [`.../admin/AdminPostService.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/admin/AdminPostService.java) | 글 숨김·복구 서비스 | `hiddenAt`/`deletedAt` 멱등 변경(낙관적 잠금 `@Version` 적용) + 호출마다 감사 로그 기록 | `AuthUser`, `postId`, `reason` | `AdminPostResponse`, DB·감사 로그 갱신 |
| [`.../admin/AdminRequests.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/admin/AdminRequests.java) | 공통 관리 사유 DTO | `ReasonRequest(reason: @Size(max=500))` 정의 | JSON `{reason?}` | 검증된 사유 문자열 |
| [`.../admin/AdminUserController.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/admin/AdminUserController.java) | 관리자 사용자 REST API | `GET /admin/users`(검색·상태·페이징), `POST /admin/users/{id}/suspend`, `unsuspend`, `sessions/revoke` 처리 | `q`, `status`, `page`, `size`, `id`, `ReasonRequest` | `PageResponse<AdminUserResponse>`, `SuspendResponse`, `RevokeSessionsResponse` |
| [`.../admin/AdminUserService.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/admin/AdminUserService.java) | 사용자 정지·해제·세션 폐기 서비스 | 자기/타 ADMIN 정지 차단; 한 트랜잭션에서 `SUSPENDED`+모든 refresh 토큰 폐기+감사 기록 커밋 후 Spring Session 삭제(실패 시 200 + `warnings:["session_revoke_failed"]`) | `AuthUser`, `userId`, `reason`, 조회 필터 | 사용자 상태·세션 갱신, 경고 목록 포함 응답 |
| [`.../board/attachment/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/attachment) | 이미지 첨부 도메인 패키지(17개 파일) | S3/MinIO presigned PUT 직접 업로드, `HeadObject` 사후 검증·확정, 글 연결, 미확정/고아 지연 정리 수행 | `/api/attachments/**`, `app.uploads.*`, S3 API | presigned URL, 첨부 메타데이터, S3 객체 정리 |
| [`.../attachment/Attachment.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/attachment/Attachment.java) | 첨부 JPA 엔티티(`attachments`) | `pending()` → `confirm(now)` → `attachTo(postId)` → `detach(now)` 상태 전이 및 `s3Key`, `ownerId`, `postId`, `detachedAt` 관리 | `AttachmentService` | `attachments` 테이블 행 |
| [`.../attachment/AttachmentController.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/attachment/AttachmentController.java) | 첨부 REST API | `POST /attachments/presign`, `POST /attachments/{id}/confirm` 노출(인증 + CSRF + 정지/step-up 필터 적용) | `AttachmentRequests.Presign`, `id`, `AuthUser` | `Presigned`, `AttachmentView` |
| [`.../attachment/AttachmentRepository.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/attachment/AttachmentRepository.java) | 첨부 JPA 리포지토리 | `FOR UPDATE` 행 잠금 조회, 글별 첨부 조회, 미확정/고아/삭제 글 첨부 배치 조회·조건부 삭제 및 `attachment_cleanup_start` cutoff 판정 | `ownerId`, `postId`, `cutoff`, `Pageable` | 첨부 목록·삭제 행 수 |
| [`.../attachment/AttachmentRequests.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/attachment/AttachmentRequests.java) | presign 요청 DTO | `Presign(contentType, size)` Bean Validation 정의 | JSON `{contentType, size}` | 검증된 업로드 요청 |
| [`.../attachment/AttachmentResponses.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/attachment/AttachmentResponses.java) | 첨부 응답 DTO | `Presigned(attachmentId, key, uploadUrl, headers, expiresIn)` 및 `AttachmentView(id, url, contentType, size, status)` 정의 | `AttachmentService` | JSON 응답 |
| [`.../attachment/AttachmentService.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/attachment/AttachmentService.java) | 첨부 비즈니스 서비스(277줄) | 타입/5MB·할당량(PENDING ≤20, 시간당 60회) 검증 → **트랜잭션 밖** presign 서명(`If-None-Match: *`) → `confirm` 시 `HeadObject` 일치 검증·`pending` 태그 제거(만료 시 410, 불일치 시 객체 삭제) → `replaceLinks` 본인 첨부만 연결 | `AuthUser`, `Presign`, `attachmentId`, `postId` | `Presigned`, `AttachmentView`, DB·S3 정합성 |
| [`.../attachment/AttachmentStatus.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/attachment/AttachmentStatus.java) | 첨부 상태 열거형 | `PENDING`(presign 직후), `CONFIRMED`(HeadObject 검증 완료) | `Attachment` | DB `status` 컬럼 값 |
| [`.../attachment/CleanupBudget.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/attachment/CleanupBudget.java) | 정리 작업 실행 예산 제어기 | 1회 스케줄 실행의 최대 건수(`cleanup-max-items`)와 최대 시간(`cleanup-max-duration`) 초과 여부를 추적 | `UploadProperties`, `Clock` | 루프 중단 판정(`boolean`) |
| [`.../attachment/DisabledUploadStorage.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/attachment/DisabledUploadStorage.java) | 업로드 비활성 스텁 저장소 | `app.uploads.bucket`이 비어 있을 때 등록되며 `available()=false`, 모든 작업에서 503 `uploads_unavailable` 발생 | 버킷 미설정 환경 | 앱 정상 기동 유지 + 업로드 호출 시 503 |
| [`.../attachment/ImageTypes.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/attachment/ImageTypes.java) | 허용 이미지 MIME/확장자 유틸 | `image/png`, `image/jpeg`, `image/webp`, `image/gif`(5MB 이하)만 허용하고 MIME에서 안전한 확장자 결정 | `contentType` 문자열 | 정규화 MIME, `Optional<extension>`, 허용 여부 |
| [`.../attachment/OrphanAttachmentCleanup.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/attachment/OrphanAttachmentCleanup.java) | 고아·삭제 글 첨부 지연 정리 스케줄러 | ShedLock 분산 락 아래 유예 기간(`orphan-grace-period`, 기본 7일) 경과 미연결/삭제 글 첨부의 DB 행을 조건부 삭제한 뒤 S3 객체 삭제(예산 제한 준수) | `@Scheduled`, `UploadProperties`, `Clock` | 정리된 첨부 건수, DB·S3 정리 |
| [`.../attachment/PendingAttachmentCleanup.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/attachment/PendingAttachmentCleanup.java) | 미확정(PENDING) 첨부 정리 스케줄러 | ShedLock 아래 `pending-ttl`(24시간) 초과 PENDING 행을 먼저 삭제한 뒤 S3 객체 best-effort 삭제(미태그 고아 감지 시 WARN) | `@Scheduled`, `UploadProperties`, `Clock` | 정리된 PENDING 건수 |
| [`.../attachment/S3UploadStorage.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/attachment/S3UploadStorage.java) | AWS S3/MinIO 저장소 구현체 | `S3Client`/`S3Presigner`로 `status=pending` 태그 포함 presigned PUT, `HeadObject`, 태그 제거, 삭제 수행; SDK/403/5xx/타임아웃 오류는 `StorageUnavailableException`(503) 변환 | `UploadProperties`, `key`, `contentType`, `size` | `PresignedUpload`, `Optional<StoredObject>`, S3 변경 |
| [`.../attachment/StorageUnavailableException.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/attachment/StorageUnavailableException.java) | 저장소 장애 예외(`503 storage_unavailable`) | S3 403/5xx/연결·타임아웃 오류를 공통 오류 계약(503)으로 표현 | `S3UploadStorage` | `ApiExceptionHandler`가 503 JSON으로 직렬화 |
| [`.../attachment/UploadConfiguration.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/attachment/UploadConfiguration.java) | 업로드 저장소 빈 구성 | `bucket` 설정 여부에 따라 `S3UploadStorage`(타임아웃·path-style·자격 체인 적용, 종료 시 `close()`) 또는 `DisabledUploadStorage` 빈 선택 | `UploadProperties` | `UploadStorage` 빈 |
| [`.../attachment/UploadProperties.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/attachment/UploadProperties.java) | `app.uploads.*` 바인딩 레코드 | 버킷·리전·엔드포인트·TTL·유예기간·정리 예산·API 타임아웃 기동 시 검증 및 공개 URL 조립(`publicUrl`) | `application.properties` / `UPLOADS_*` env | 검증된 업로드 설정 및 공개 URL |
| [`.../attachment/UploadStorage.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/attachment/UploadStorage.java) | 첨부 객체 저장소 인터페이스 | `available`, `presignPut`, `head`, `clearPendingTag`, `delete` 추상화 | `AttachmentService`, 정리 스케줄러 | 저장소 독립 계약 |
| [`.../board/auth/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth) | 인증 코어 패키지(11개 파일 + 6개 하위 패키지) | 세션(쿠키+CSRF)·Bearer(JWT) 공용 가입/로그인/로그아웃/refresh/me/CSRF/step-up 제어 | `/api/auth/**`, `/api/me/identities/**` | 세션 쿠키, JWT/refresh 토큰, `UserSummary` |
| [`.../auth/AuthController.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/AuthController.java) | 통합 인증 REST API(204줄) | `POST /auth/signup`, `POST /auth/login`(`?token=jwt` 분기), `POST /auth/logout`, `POST /auth/token/refresh`, `GET /auth/me` 처리 | `SignupRequest`, `LoginRequest`, `RefreshRequest`, `?token=`, `AuthUser` | `UserSummary` 또는 `TokenResponse`, 세션/쿠키 설정 |
| [`.../auth/AuthErrors.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/AuthErrors.java) | 인증 공용 예외 팩토리 | 정지 계정 로그인/쓰기 403 `suspended` `ApiException` 생성 | 로그인/인가 흐름 | 일관된 `ApiException` |
| [`.../auth/AuthRateLimits.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/AuthRateLimits.java) | 로그인·가입·step-up 레이트리밋 | 로그인 실패`(email, ip)`+`ip`, 가입 `ip`, step-up `userId` 슬라이딩 창 검사; 성공 시 예약 해제(`release` 실패해도 성공 유지) | `email`, `clientIp`, `userId`, `Supplier<T>` | 통과 결과 또는 429 `rate_limited` + `Retry-After` |
| [`.../auth/AuthUser.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/AuthUser.java) | 애플리케이션 인증 주체 레코드 | `Serializable` 레코드`(id, role, status, stepUpRequired)` — 세션·JWT 경로 모두 동일 principal 타입 사용 | `User`, `stepUpRequired` | `SecurityContext` principal |
| [`.../auth/AuthUserAuthentication.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/AuthUserAuthentication.java) | Spring Security `Authentication` 구현 | `AuthUser`에 `ROLE_USER`/`ROLE_ADMIN` 권한 부여, `getName()=String.valueOf(userId)`(Spring Session 인덱스 키) | `AuthUser` | 인증 완료 `Authentication` 토큰 |
| [`.../auth/CsrfController.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/CsrfController.java) | CSRF 쿠키 부트스트랩 API | `GET /auth/csrf`로 `CsrfToken`을 터치해 `XSRF-TOKEN` 쿠키 발급(본문에 원문 미노출) | `CsrfToken` | `Set-Cookie: XSRF-TOKEN=...`, `{}` |
| [`.../auth/SessionLogin.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/SessionLogin.java) | 웹 세션 로그인/로그아웃 헬퍼 | 세션 고정 방지(ID 교체) → `SecurityContext` 저장 → CSRF 토큰 회전 → 로그아웃 시 세션 무효화 및 `discardLogin` 롤백 지원 | `User`, `stepUpRequired`, `HttpServletRequest/Response` | `SESSION`·`XSRF-TOKEN` 쿠키 및 `SPRING_SESSION` 저장 |
| [`.../auth/StepUpController.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/StepUpController.java) | 제한 세션 step-up 해제 API | `POST /auth/step-up/local`로 비밀번호 재검증(레이트리밋 포함) 후 제한 없는 세션/JWT 재발급 및 기존 제한 refresh family 폐기 | `StepUpLocalRequest`, `AuthUser`, 요청 경로(세션/Bearer) | `UserSummary` 또는 `TokenResponse`(제한 해제) |
| [`.../auth/StepUpLocalRequest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/StepUpLocalRequest.java) | step-up 비밀번호 요청 DTO | `password`(필수), 선택 `refreshToken` 레코드 | JSON 요청 본문 | 검증된 step-up 입력 |
| [`.../auth/UserSessions.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/UserSessions.java) | 사용자별 JDBC 세션 일괄 삭제기 | `FindByIndexNameSessionRepository`로 `PRINCIPAL_NAME=userId`인 모든 웹 세션 삭제 | `Long userId` | 삭제된 세션 수(`int`) |
| [`.../auth/UserSummary.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/UserSummary.java) | 사용자 요약 응답 DTO | `(id, nickname, email, role, status, providers, stepUpRequired, stepUpProviders)` 직렬화 | `User`, 연결된 `AuthProvider` 목록 | `/auth/me`·로그인·가입 JSON 응답 |
| [`.../auth/identity/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/identity) | 외부 수단 해석·연결/해제 패키지(6개 파일) | `decision-4·8`(이메일 자동 병합 금지, 명시적 연결만 허용, 마지막 수단 해제 금지) 구현 | `OAuth2UserInfo`, `/api/me/identities/**` | 계정 생성/매칭, 수단 목록/해제/연결 시작 |
| [`.../auth/identity/IdentityController.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/identity/IdentityController.java) | 내 로그인 수단 REST API | `GET /me/identities`, `DELETE /me/identities/{id}`, `GET /me/identities/link/{provider}`(세션 전용 `LinkIntent` 기록 후 OAuth 인가로 302) | `AuthUser`, `id`, `provider` | `List<IdentityResponse>`, 204, 302 리다이렉트 |
| [`.../auth/identity/IdentityInUseException.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/identity/IdentityInUseException.java) | 수단 중복 연결 예외(409) | 이미 타 계정에 연결된 `(provider, subject)` 연결 시도 시 발생 | `IdentityResolver.link` | 409 JSON 또는 OAuth 실패 코드 리다이렉트 |
| [`.../auth/identity/IdentityResolver.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/identity/IdentityResolver.java) | 수단→계정 해석·연결 서비스 | `resolveForLogin`: `(provider, subject)` 존재 시 그 계정 반환, 없으면 신규 계정 생성(이메일 자동 병합 안 함); `link`: 현재 계정에 명시 연결(타 계정 소유 시 409) | `OAuth2UserInfo`, `userId` | `User` 또는 신규 연결 여부(`boolean`) |
| [`.../auth/identity/IdentityResponse.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/identity/IdentityResponse.java) | 로그인 수단 응답 DTO | `(id, provider, email, linkedAt)` 노출(`subject` 비노출) | `UserIdentity` | JSON 항목 |
| [`.../auth/identity/IdentityService.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/identity/IdentityService.java) | 수단 목록·해제 서비스 | `list(userId)` 및 `unlink(userId, identityId)`(남은 수단 1개 이하 시 409 `last_identity` 거부) | `userId`, `identityId` | 수단 목록 또는 삭제 완료 |
| [`.../auth/identity/Nicknames.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/identity/Nicknames.java) | 소셜 닉네임 정규화기 | 제어문자 제거·연속 공백 축약·20 코드포인트 절삭·2자 미만 시 `user1234` 폴백 | 제공자 표시 이름(`String`) | 가입 규칙(2~20자)을 항상 만족하는 닉네임 |
| [`.../auth/jwt/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/jwt) · [`JwtProperties.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/jwt/JwtProperties.java) | HS256 JWT 설정 바인딩 | `app.jwt.*`(`secret` ≥32B 검증, `issuer`, `accessTokenTtl`, `refreshTokenTtl`) 기동 시 검증 | `JWT_SECRET`, `JWT_REFRESH_TTL`, `application.properties` | 검증된 JWT 설정 레코드 |
| [`.../auth/jwt/JwtTokenService.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/jwt/JwtTokenService.java) | 자체 서명 JWT 발급·디코드 서비스 | HS256 access 토큰 발급(`typ=JWT`, `iss`, `sub`, `role`, `step_up`), `Clock` 기반 디코드·검증, 만료만 된 토큰 식별(`expiredOnly`), `AuthUserAuthentication` 변환 | `AuthUser` 또는 Bearer 문자열 | 서명된 JWT 문자열, `Jwt`, `AuthUserAuthentication` |
| [`.../auth/local/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/local) | LOCAL(이메일/비밀번호) 인증 패키지(8개 파일) | 이메일 정규화, BCrypt 해시, 타이밍 균등화 인증, 비밀번호 정책, 기동 시 첫 ADMIN 승격 구현 | `SignupRequest`, `LoginRequest`, `ADMIN_EMAIL` | LOCAL 계정/자격 증명 및 인증된 `User` |
| [`.../auth/local/AdminBootstrap.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/local/AdminBootstrap.java) | 기동 시 첫 ADMIN 승격 러너 | 기동 시(`ApplicationRunner`) 기존 ADMIN이 0명이고 `app.admin.email`과 일치하는 LOCAL 계정이 존재하면 1회 ADMIN 승격(가입 시 자동 승격 없음) | `app.admin.email`, `UserRepository` | 해당 `User.role = ADMIN` 갱신 |
| [`.../auth/local/Emails.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/local/Emails.java) | 이메일 정규화 유틸 | trim + `Locale.ROOT` 소문자 변환으로 LOCAL `subject` 통일 | 원시 이메일 문자열 | 정규화 이메일 |
| [`.../auth/local/LocalAccountService.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/local/LocalAccountService.java) | LOCAL 가입·인증 서비스 | `signup`(중복 409 `email_taken`), `authenticate`(미존재 이메일에도 더미 BCrypt 수행으로 타이밍 균등화·계정 존재 비노출), `verifyPassword`(step-up용) | `SignupRequest`, `email`, `password`, `userId` | `User`, `boolean`, 또는 401/409 `ApiException` |
| [`.../auth/local/LocalCredential.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/local/LocalCredential.java) | 비밀번호 해시 엔티티(`local_credentials`) | `identityId`(PK)와 `DelegatingPasswordEncoder`(`{bcrypt}...`) 해시 저장 | `LocalAccountService` | `local_credentials` 테이블 행 |
| [`.../auth/local/LocalCredentialRepository.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/local/LocalCredentialRepository.java) | LOCAL 자격 리포지토리 | `identityId` 기반 비밀번호 해시 CRUD | `Long identityId` | `Optional<LocalCredential>` |
| [`.../auth/local/LoginRequest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/local/LoginRequest.java) | 로그인 요청 DTO | `email`, `password` 공백 여부만 검증(정책 정보 비노출) | JSON `{email, password}` | 검증된 로그인 입력 |
| [`.../auth/local/PasswordPolicy.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/local/PasswordPolicy.java) | 비밀번호 커스텀 제약 애너테이션+검증기 | 8자 이상, UTF-8 72바이트 이하(BCrypt 절삭 한계), 문자+숫자 각 1개 이상 포함 검증 | 비밀번호 문자열 | 유효 여부 및 한국어 오류 문구 |
| [`.../auth/local/SignupRequest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/local/SignupRequest.java) | 가입 요청 DTO | `email`(형식), `password`(`@PasswordPolicy`), `nickname`(2~20자) 공백 제거 및 검증 | JSON `{email, password, nickname}` | 검증된 가입 입력 |
| [`.../auth/oauth/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/oauth) | OAuth2/OIDC 5종 연동 패키지(20개 파일) | Google·GitHub·Naver·Kakao·Cognito 동적 등록, 타임아웃 HTTP 클라이언트, 로그인/계정연결 모드 분기, 실패 시 무조건 프론트 302 보장 | `app.oauth2.*`, `/api/oauth2/authorization/{id}`, `/api/login/oauth2/code/{id}` | 웹 세션 생성 또는 수단 연결 후 프론트 302 리다이렉트 |
| [`.../auth/oauth/OAuth2UserInfoMapper.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/oauth/OAuth2UserInfoMapper.java) | 제공자 확장 SPI 인터페이스 | 각 제공자의 `provider()`, `registrationId()`, `ClientRegistration` 생성 및 `OAuth2User`→`OAuth2UserInfo` 매핑 규약 | 제공자 설정·`OAuth2User` | 정규화 `OAuth2UserInfo` |
| [`.../auth/oauth/OAuth2UserInfo.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/oauth/OAuth2UserInfo.java) | 정규화 소셜 사용자 레코드 | `(provider, subject, email, emailVerified, displayName)` | 각 매퍼 | `IdentityResolver` 입력 |
| [`.../auth/oauth/GoogleUserInfoMapper.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/oauth/GoogleUserInfoMapper.java) | Google OIDC 매퍼 | OIDC `sub`, `email`, `email_verified`, `name` 추출 | Google ID 토큰/userinfo | `OAuth2UserInfo(GOOGLE, ...)` |
| [`.../auth/oauth/GitHubUserInfoMapper.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/oauth/GitHubUserInfoMapper.java) | GitHub OAuth2 매퍼 | `/user` 숫자 `id`를 문자열 `subject`로, 공개 `email`·`name`/`login` 매핑 | GitHub `/user` 응답 | `OAuth2UserInfo(GITHUB, ...)` |
| [`.../auth/oauth/NaverUserInfoMapper.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/oauth/NaverUserInfoMapper.java) | Naver OAuth2 매퍼 | `{"resultcode":"00","response":{...}}` 래핑 해제 및 `client_secret_post` 설정 | Naver `/v1/nid/me` 응답 | `OAuth2UserInfo(NAVER, ...)` |
| [`.../auth/oauth/KakaoUserInfoMapper.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/oauth/KakaoUserInfoMapper.java) | Kakao OAuth2 매퍼 | 숫자 `id`, 동의된 `kakao_account.email`(미동의 시 `null` 허용), `profile.nickname` 추출 | Kakao `/v2/user/me` 응답 | `OAuth2UserInfo(KAKAO, ...)` |
| [`.../auth/oauth/CognitoUserInfoMapper.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/oauth/CognitoUserInfoMapper.java) | AWS Cognito OIDC 매퍼 | 기동 시 원격 디스커버리 없이 `domain`+`issuerUri`로 엔드포인트/JWKS 조합, 문자열 `"true"` `email_verified` 정규화 | Cognito 설정·OIDC 클레임 | `OAuth2UserInfo(COGNITO, ...)` |
| [`.../auth/oauth/OAuth2Properties.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/oauth/OAuth2Properties.java) | `app.oauth2.*` 설정 레코드 | `loginRedirectPath`, `linkRedirectPath`, `linkIntentTtl`, `registrations` 맵 바인딩 | `application.properties`, `*_CLIENT_ID/SECRET` | 등록·리다이렉트 설정 |
| [`.../auth/oauth/OAuth2HttpProperties.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/oauth/OAuth2HttpProperties.java) | OAuth HTTP 타임아웃 설정 | `connectTimeout`(3s), `readTimeout`(5s) 양수 기동 검증 | `OAUTH_HTTP_*_TIMEOUT` | `OAuth2HttpClients` 타임아웃 |
| [`.../auth/oauth/OAuth2HttpClients.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/oauth/OAuth2HttpClients.java) | 타임아웃 적용 OAuth HTTP 클라이언트 팩토리 | JDK `HttpClient` 기반 `tokenResponseClient`, `userService`, `oidcUserService`, `idTokenDecoderFactory`(JWKS) 생성 | `OAuth2HttpProperties` | 무한 대기 방지된 OAuth 외부 통신 클라이언트 |
| [`.../auth/oauth/OAuth2ClientRegistrations.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/oauth/OAuth2ClientRegistrations.java) | 동적 `ClientRegistrationRepository` | `client-id`가 채워진 제공자만 등록(미설정 환경에서도 기동 유지), `PublicUrls` 기준 콜백 URI 생성 | `OAuth2Properties`, `List<OAuth2UserInfoMapper>`, `PublicUrls` | 활성 제공자 `ClientRegistration` 조회 |
| [`.../auth/oauth/PublicUrls.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/oauth/PublicUrls.java) | 공개 기준 URL 조립기 | CloudFront가 Host를 넘기지 않으므로 `app.public-base-url` 기준으로 절대 URL 생성·검증 | `PUBLIC_BASE_URL`, 상대 경로 | 절대 redirect/callback URL |
| [`.../auth/oauth/OAuth2Redirects.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/oauth/OAuth2Redirects.java) | OAuth 결과 프론트 URL 빌더 | `loginSucceeded` (`?status=ok`), `loginFailed` (`?error=`), `linked` (`?linked=`), `linkFailed` (`?error=`) URL 생성 | `PublicUrls`, `OAuth2Properties`, 결과 코드 | 302 `Location` URL |
| [`.../auth/oauth/LinkIntent.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/oauth/LinkIntent.java) | 계정 연결 모드 세션 플래그 | `(userId, registrationId, expiresAt)`을 세션에 저장/소비/폐기(`start`/`take`/`discard`)하고 사용자·제공자·TTL 일치 검증 | `HttpServletRequest`, `AuthUser`, `Clock` | 로그인 vs 계정 연결 모드 판별 |
| [`.../auth/oauth/LinkAwareAuthorizationRequestResolver.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/oauth/LinkAwareAuthorizationRequestResolver.java) | 인가 시작 요청 리졸버 | `?link=true` 없는 일반 로그인 시작 시 세션에 잔류한 `LinkIntent`를 폐기해 오연결 방지 | `HttpServletRequest`, `clientRegistrationId` | `OAuth2AuthorizationRequest` |
| [`.../auth/oauth/OAuth2LoginConfig.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/oauth/OAuth2LoginConfig.java) | OAuth2 빈 구성 | `OAuth2ClientRegistrations`, `OAuth2HttpClients`, 성공/실패 핸들러, `OAuth2LoginCustomizer` 조립 | 매퍼 목록·설정 빈 | `SecurityConfig` 주입용 OAuth2 빈 |
| [`.../auth/oauth/OAuth2LoginCustomizer.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/oauth/OAuth2LoginCustomizer.java) | SecurityChain `oauth2Login` 커스터마이저 | `NullSecurityContextRepository` 적용(기본 토큰 세션 저장 차단), 타임아웃 클라이언트·리졸버·핸들러·no-op `AuthorizedClientService` 연결 | `OAuth2LoginConfigurer<HttpSecurity>` | 하드닝된 OAuth2 로그인 필터 구성 |
| [`.../auth/oauth/OAuth2LoginSuccessHandler.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/oauth/OAuth2LoginSuccessHandler.java) | OAuth 콜백 성공 핸들러(228줄) | `LinkIntent` 유무에 따라 계정 연결 또는 로그인/step-up 해제 수행; 정지 계정 차단; 내부 예외 발생 시에도 500 대신 프론트 302(`?error=`) 보장 및 `OAuth2Logs` WARN 기록 | `OAuth2AuthenticationToken`, `HttpServletRequest/Response` | 세션 갱신/수단 연결 + 프론트 302 리다이렉트 |
| [`.../auth/oauth/OAuth2LoginFailureHandler.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/oauth/OAuth2LoginFailureHandler.java) | OAuth 실패 핸들러 | 인가 거부·토큰/userinfo/JWKS 오류를 표준 오류 코드로 매핑해 프론트 302(`?error=코드`) 전송 + 민감값 배제 WARN 로깅 | `AuthenticationException`, `HttpServletRequest/Response` | 프론트 302 리다이렉트 |
| [`.../auth/oauth/OAuth2Logs.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/oauth/OAuth2Logs.java) | OAuth 민감정보 배제 로그 유틸 | 예외 메시지 원문(토큰·이메일·제공자 응답 포함 가능)을 제외하고 예외 클래스·오류 코드만 요약 | `Throwable` | 안전한 WARN 로그 요약 문자열 |
| [`.../auth/phone/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/phone) | 휴대폰 OTP 인증 패키지(11개 파일) | 6자리 HMAC 해시 OTP 발급·발송, DB 슬라이딩 창 레이트리밋, 행 잠금 5회 제한 검증, 재활용 번호 `stepUpRequired` 판정 | `/api/auth/phone/otp`, `/api/auth/phone/verify`, `app.otp.*` | `OtpChallengeResponse`, 세션/JWT 또는 401/429/503 |
| [`.../auth/phone/OtpChallenge.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/phone/OtpChallenge.java) | OTP 챌린지 엔티티(`otp_challenges`) | UUID PK(`Persistable`), `phone`, `codeHash`, `attempts`, `expiresAt`, `consumedAt` 상태와 `isUsable`/`failedAttempt`/`consume` 제공 | `PhoneOtpService` | `otp_challenges` 테이블 행 |
| [`.../auth/phone/OtpChallengeRepository.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/phone/OtpChallengeRepository.java) | OTP 챌린지 리포지토리 | `SELECT ... FOR UPDATE` 행 잠금 조회(동시 검증 직렬화) 및 번호/IP별 최근 발송 카운트 조회 | `UUID id`, `phone`, `ip`, `since` | 잠긴 `OtpChallenge`, 발송 횟수 |
| [`.../auth/phone/OtpChallengeResponse.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/phone/OtpChallengeResponse.java) | OTP 발송 응답 DTO(202) | `(challengeId, expiresIn)`(계정 존재 여부 미포함) | `PhoneOtpService.send` | 202 JSON 응답 |
| [`.../auth/phone/OtpCodes.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/phone/OtpCodes.java) | 6자리 OTP 생성·HMAC 해시 유틸 | `SecureRandom` 6자리 생성 및 `HMAC-SHA256(hashKey, challengeId\|phone\|code)` 상수시간 비교(`matches`) | `OtpProperties.hashKey`, `challengeId`, `phone`, `code` | 6자리 코드, hex 해시, 일치 여부 |
| [`.../auth/phone/OtpProperties.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/phone/OtpProperties.java) | `app.otp.*` 설정 바인딩·검증 | `ttl`(3m), `maxAttempts`(5), `hashKey`(≥32B), `phoneCooldown`(60s), `phoneDailyLimit`(10), `ipHourlyLimit`(20) 기동 시 검증 | `OTP_*` 환경변수 | 검증된 OTP 정책 |
| [`.../auth/phone/OtpRateLimiter.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/phone/OtpRateLimiter.java) | OTP 발송 슬라이딩 창 리미터 | `otp_challenges.created_at` 기준으로 번호 60초 쿨다운·24시간 한도·IP 1시간 한도 검사 및 가장 긴 보존 창 계산 | `phone`, `ip`, `now` | 통과 또는 429 `RateLimitedException` |
| [`.../auth/phone/PhoneAuthController.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/phone/PhoneAuthController.java) | 휴대폰 OTP REST API(201줄) | `POST /auth/phone/otp`(202), `POST /auth/phone/verify`(로그인/신규가입/계정연결·`?token=jwt` 분기·후속 처리 실패 시 챌린지 복원 `release` 및 세션 롤백) | `PhoneOtpRequest`, `PhoneVerifyRequest`, `ClientIpResolver` | `OtpChallengeResponse`, `UserSummary`/`TokenResponse` |
| [`.../auth/phone/PhoneIdentityService.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/phone/PhoneIdentityService.java) | PHONE 수단 계정 해석·연결 서비스 | `IdentityResolver`를 재사용해 `(PHONE, E.164)` 로그인/신규가입/명시적 연결 수행 | `e164`, `userId` | `User` 또는 409 |
| [`.../auth/phone/PhoneOtpRequest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/phone/PhoneOtpRequest.java) | OTP 발송 요청 DTO | `phone` 필수 검증(E.164 정규화는 서비스 수행) | JSON `{phone}` | 검증된 요청 |
| [`.../auth/phone/PhoneOtpService.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/phone/PhoneOtpService.java) | OTP 발급·검증·복원 서비스(144줄) | `send`(허용 지역/휴대폰 유형 검증→레이트리밋→해시 저장→SMS 발송), `verify`(FOR UPDATE 잠금→만료/5회 검증→소모), `release`(후속 DB/세션 실패 시 소모 취소) | `rawPhone`, `clientIp`, `challengeId`, `code` | `OtpChallengeResponse`, `Optional<e164>` |
| [`.../auth/phone/PhoneVerifyRequest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/phone/PhoneVerifyRequest.java) | OTP 검증 요청 DTO | `challengeId`, `code` 필수 및 선택 `link` 플래그 | JSON `{challengeId, code, link?}` | 검증된 요청 |
| [`.../auth/token/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/token) | 불투명 Refresh 토큰 로테이션 패키지(5개 파일) | SHA-256 해시 저장, `familyId` 단위 로테이션 및 재사용 감지 시 전체 family 즉시 폐기(`stepUpRequired` 승계) | `User`, `rawRefreshToken` | `TokenResponse`, `Rotation` 결과 |
| [`.../auth/token/RefreshRequest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/token/RefreshRequest.java) | Refresh 토큰 요청 DTO | `refreshToken` 필수 문자열 레코드 | JSON `{refreshToken}` | 검증된 요청 |
| [`.../auth/token/RefreshToken.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/token/RefreshToken.java) | Refresh 토큰 엔티티(`refresh_tokens`) | `tokenHash`, `familyId`, `replacedBy`, `revokedAt`, `expiresAt`, `stepUpRequired` 상태 및 `rotatedTo`/`isRotated`/`isRevoked`/`isExpired` 관리 | `TokenService` | `refresh_tokens` 테이블 행 |
| [`.../auth/token/RefreshTokenRepository.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/token/RefreshTokenRepository.java) | Refresh 토큰 리포지토리 | `FOR UPDATE` 해시 조회(동시 로테이션 직렬화), 사용자/family 일괄 폐기 쿼리 | `tokenHash`, `familyId`, `userId`, `now` | 잠긴 `RefreshToken`, 폐기 행 수 |
| [`.../auth/token/TokenResponse.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/token/TokenResponse.java) | JWT 토큰 쌍 응답 DTO | `(accessToken, refreshToken, tokenType="Bearer", expiresIn)` | `TokenService` | JSON 토큰 응답 |
| [`.../auth/token/TokenService.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/token/TokenService.java) | Refresh 발급·로테이션·폐기 서비스(190줄) | `issueForLogin`, `rotate`(이미 로테이션된 토큰 재사용 감지 시 family 전체 폐기 + `stepUpRequired` 유지 + 정지 계정 검증), `revokeFamilyOf`, SHA-256 `hash` | `User`, `rawRefreshToken` | `TokenResponse`, `Rotation(Outcome, tokens)` |

###### B. `category` · `comment` · `common` · `post` · `retention` · `security` · `sms` · `tag` · `user` · `resources/**` (108개 파일)

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`.../board/category/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/category) | 게시판 카테고리 공개 조회 패키지(3개 파일) | `categories` 테이블 모델링 및 공개 목록 API 제공(관리는 `admin/` 패키지) | `GET /api/categories` | 정렬된 카테고리 목록 JSON |
| [`.../category/Category.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/category/Category.java) | 카테고리 JPA 엔티티(`categories`) | `slug`, `name`, `sortOrder`, `adminOnly` 보관 및 `create`/`update` 상태 전이(`notice`는 ADMIN 전용) | `AdminCategoryService` | `categories` 테이블 행 |
| [`.../category/CategoryController.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/category/CategoryController.java) | 카테고리 공개 REST API | `GET /categories`를 `sortOrder`, `id` 순으로 조회해 `CategoryResponse(id, slug, name, sortOrder, adminOnly)` 반환 | 익명/인증 GET 요청 | `List<CategoryResponse>` |
| [`.../category/CategoryRepository.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/category/CategoryRepository.java) | 카테고리 리포지토리 | 정렬 조회, `slug` 조회/존재 확인, 최대 `sortOrder` 조회(신규 기본 정렬값 산출용) | `slug`, `id` | `Category` 목록/단건, 최대 정렬값 |
| [`.../board/comment/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/comment) | 댓글 도메인 패키지(6개 파일) | 글별 댓글 페이징 조회(삭제 댓글 자리표시 유지), 작성(레이트리밋+글 가시성 잠금), 작성자/ADMIN soft delete 제공 | `/api/posts/{postId}/comments`, `/api/comments/{id}` | 댓글 페이지/단건 JSON, 204 |
| [`.../comment/Comment.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/comment/Comment.java) | 댓글 JPA 엔티티(`comments`) | `post`, `author`, `content`, `createdAt`, `updatedAt`, `deletedAt` 보관 및 `softDelete(now)`, `OwnedResource` 구현 | `CommentService` | `comments` 테이블 행 |
| [`.../comment/CommentController.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/comment/CommentController.java) | 댓글 REST API | `GET /posts/{postId}/comments`(공개), `POST /posts/{postId}/comments`(201, 인증+CSRF), `DELETE /comments/{id}`(204, `@PreAuthorize`) | `postId`, `id`, `page`, `size`, `CommentRequest`, `AuthUser` | `PageResponse<CommentResponse>`, `CommentResponse`, 204 |
| [`.../comment/CommentRepository.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/comment/CommentRepository.java) | 댓글 JPA 리포지토리 | 작성자 fetch join으로 N+1 없이 글별 댓글 페이징 조회 | `postId`, `Pageable` | `Page<Comment>` |
| [`.../comment/CommentRequest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/comment/CommentRequest.java) | 댓글 작성 요청 DTO | `content`(공백 불가, 1~2000자) Bean Validation | JSON `{content}` | 검증된 요청 |
| [`.../comment/CommentResponse.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/comment/CommentResponse.java) | 댓글 응답 DTO | `(id, postId, content, author, createdAt, updatedAt, deleted, editable)` — 삭제된 댓글은 `deleted=true`, `content`/`author=null` 마스킹 | `Comment`, `AuthUser viewer` | JSON 응답 |
| [`.../comment/CommentService.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/comment/CommentService.java) | 댓글 비즈니스 서비스(`@Service("commentService")`) | `list`(글 가시성 검사), `create`(분당 10회 레이트리밋 + 삭제/숨김 글 차단 + `FOR SHARE` 글 잠금), `delete`(soft delete), `ownerOf`(`@PreAuthorize`용) | `postId`, `id`, `AuthUser`, `CommentRequest` | 댓글 페이지/단건, 소유자 ID |
| [`.../board/common/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/common) | 횡단 관심사·오류 계약·DB/시간/레이트리밋·마이그레이션 패키지(25개 파일) | 전역 JSON 오류 통일, 제어문자·알 수 없는 JSON 필드 차단, 64KB 요청 상한, DB 타임아웃/장애 분류, 단일 `Clock`, DB 슬라이딩 창 `RateLimiter`, ShedLock, 독립 `MigrationJob` 제공 | 모든 HTTP 요청, DB 예외, 스케줄 작업, CLI | 일관된 JSON 오류, 보호된 리소스/DB 경계 |
| [`.../common/ApiErrorController.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/common/ApiErrorController.java) | 서블릿 `/error` 폴백 컨트롤러 | 필터·컨테이너(`sendError`) 오류를 Spring 기본 대신 공통 `{status, error, message}` JSON으로 통일 | `HttpServletRequest` 오류 속성 | 표준 오류 `ResponseEntity` |
| [`.../common/ApiErrors.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/common/ApiErrors.java) | 표준 오류 응답 빌더 | HTTP 상태→snake_case `error` 코드·한국어 기본 문구 매핑 및 `{status, error, message, fields?}` 맵/응답 생성 | `HttpStatusCode`, `error`, `message`, `fields` | 표준 JSON 본문/`ResponseEntity` |
| [`.../common/ApiException.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/common/ApiException.java) | 도메인 API 예외 | `(HttpStatus, errorCode, message, fields?)` 보유 런타임 예외 | 서비스/컨트롤러 | `ApiExceptionHandler`가 지정 상태 JSON 응답으로 변환 |
| [`.../common/ApiExceptionHandler.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/common/ApiExceptionHandler.java) | 전역 `@RestControllerAdvice`(296줄) | `ApiException`, Bean Validation, Jackson 알 수 없는 필드/타입 오류, 파라미터 변환, `RateLimitedException`(429+`Retry-After`), `OptimisticLockingFailureException`(409), `DbErrors`, `DataIntegrityViolationException`, 405/415/406/500을 단일 JSON 계약으로 매핑 | 컨트롤러에서 발생한 모든 예외 | 표준 `{status, error, message, fields?}` JSON 응답 |
| [`.../common/ClockConfiguration.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/common/ClockConfiguration.java) | 애플리케이션 유일 `Clock` 빈 | PostgreSQL `TIMESTAMPTZ` 정밀도와 일치하도록 마이크로초 절삭(`microsecondClock`)된 단일 `Clock` 제공 | 시스템 UTC 시계(또는 테스트 `MutableClock`) | 앱 전역 `Clock` 빈 |
| [`.../common/ClockEntityListener.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/common/ClockEntityListener.java) | JPA 엔티티 타임스탬프 리스너 | `@PrePersist`/`@PreUpdate` 시 시스템 시계 대신 `Clock` 빈 시각을 `Timestamped` 엔티티에 주입 | `Timestamped` 엔티티, `Clock` | DB 저장 전 결정적 생성/수정 시각 |
| [`.../common/ControlCharacters.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/common/ControlCharacters.java) | 금지 제어문자 판별 유틸 | 탭(`\t`)·개행(`\n`)·CR(`\r`)을 제외한 C0(NUL 포함)·DEL·C1 제어문자 포함 여부 검사 | `CharSequence` | `boolean` |
| [`.../common/DbErrors.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/common/DbErrors.java) | DB 장애/타임아웃 예외 분류기 | SQLState·예외 사슬 분석: 연결 장애→503 `db_unavailable`, `55P03`/`40P01`→409 `lock_timeout`, `57014`/`25P04`→503 `db_timeout` 변환 | `Throwable` | `ApiException`(또는 비-DB 예외면 `null`) |
| [`.../common/DbFailureFilter.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/common/DbFailureFilter.java) | 최외곽 DB 장애 JSON 필터 | Spring Session·보안 필터 등 MVC 바깥에서 발생한 DB 장애/타임아웃을 포착해 `DbErrors` JSON으로 즉시 응답 | 모든 HTTP 요청 | 503/409 표준 JSON 응답 |
| [`.../common/DbSessionTimeoutOverride.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/common/DbSessionTimeoutOverride.java) | HikariCP 커넥션 폐기 판정 보강 | PostgreSQL `transaction_timeout`(SQLState `25P04`)으로 종료된 커넥션을 풀에서 즉시 evict하도록 Hikari에 알림 | `SQLException` | `Override.MUST_EVICT` |
| [`.../common/FilterConfiguration.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/common/FilterConfiguration.java) | 공통 서블릿 필터 순서 등록 | `DbFailureFilter`와 `RequestBodyLimitFilter`를 Spring Session·Security 체인보다 바깥 우선순위로 등록 | `app.request.max-body-size`, `ObjectMapper` | `FilterRegistrationBean` 2개 |
| [`.../common/InputIntegrityConfiguration.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/common/InputIntegrityConfiguration.java) | MVC 입력 무결성·엄격 JSON 구성 | MVC 전용 Jackson 변환기에 `FAIL_ON_UNKNOWN_PROPERTIES` + 제어문자 거부 문자열 역직렬화기 적용 + 쿼리 파라미터 제어문자 차단 `HandlerInterceptor` 등록 | MVC HTTP 요청 본문/쿼리 | 400 `validation` 거부(외부 OAuth `RestClient`는 영향 없음) |
| [`.../common/MigrationDataSourceConfiguration.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/common/MigrationDataSourceConfiguration.java) | Flyway 전용 비-풀 DataSource 구성 | 앱 Hikari 풀의 `statement_timeout`/`socketTimeout`에 걸리지 않도록 Flyway 전용 커넥션(`@FlywayDataSource`, `lock_timeout`만 유지) 생성 | `DB_URL`, `DB_USERNAME`, `DB_PASSWORD`, `app.db.lock-timeout` | Flyway 전용 `DataSource` |
| [`.../common/MigrationJob.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/common/MigrationJob.java) | 독립 Flyway CLI 러너(121줄) | Spring 없이 `migrate`(DB 기동 대기 후 적용) 또는 `await`(미적용 마이그레이션 0개 될 때까지 폴링 — k8s initContainer용) 실행 | CLI 인자 `migrate\|await`, `DB_*` env | 종료 코드 0(완료) / 1(오류/시간초과) |
| [`.../common/PageResponse.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/common/PageResponse.java) | 공용 페이지 응답 레코드 | `{items, page, size, totalElements, totalPages}` 변환(`PageResponse.of(Page, mapper)`) | Spring `Page<S>`, 매퍼 함수 | 표준 페이징 JSON |
| [`.../common/Paging.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/common/Paging.java) | 페이징·오프셋 상한 검증기 | `page >= 0`, `1 <= size <= maxSize`, `page * size <= 10,000`(깊은 OFFSET 스캔 방지) 검사 | `page`, `size`, `maxSize` | 통과 또는 400 `validation` + `fields` |
| [`.../common/ParameterConfiguration.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/common/ParameterConfiguration.java) | 대소문자 무시 Enum 변환기 등록 | 쿼리·경로 Enum 파라미터의 trim + 대소문자 무시 매핑(`?status=suspended` 등) | 문자열 파라미터 | Enum 상수 또는 변환 실패(400 `validation`) |
| [`.../common/PgTrgmFailureAnalyzer.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/common/PgTrgmFailureAnalyzer.java) | `pg_trgm` 기동 실패 분석기 | Flyway V8 `CREATE EXTENSION pg_trgm` 권한 부족 오류를 원인과 슈퍼유저 조치 명령이 담긴 `FailureAnalysis`로 변환 | 기동 예외(`Throwable`) | 사람이 읽기 쉬운 기동 실패 리포트 |
| [`.../common/RateLimitProperties.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/common/RateLimitProperties.java) | `app.rate-limit.*` 정책 바인딩 | 로그인(계정+IP 5/15m, IP 30/1h), 가입(10/1h), step-up(5/15m), 글(3/1m·30/1h), 댓글(10/1m), presign(60/1h, maxPending=20) 한도 및 최장 창 계산 | `RATE_LIMIT_*` env | 검증된 정책 레코드 |
| [`.../common/RateLimitedException.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/common/RateLimitedException.java) | 429 레이트리밋 초과 예외 | `retryAfterSeconds`를 담아 429 `rate_limited` + `Retry-After` 헤더 생성 유도 | `RateLimiter`, `OtpRateLimiter` | 429 JSON + `Retry-After` 헤더 |
| [`.../common/RateLimiter.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/common/RateLimiter.java) | DB 슬라이딩 창 공용 리미터(156줄) | `(bucket, SHA-256(key))`별 PostgreSQL 트랜잭션 advisory lock으로 직렬화해 `rate_limit_events` 카운트·삽입(`hit`), 예약·해제(`reserve`/`release`) 수행 | `Rule(bucket, key, Policy)...` | `Reservation(ids)` 또는 `RateLimitedException` |
| [`.../common/RequestBodyLimitFilter.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/common/RequestBodyLimitFilter.java) | 64KB 요청 본문 크기 제한 필터(182줄) | `Content-Length` 사전 검사 + chunked 스트림 카운팅 래퍼로 64KB 초과 요청 즉시 차단(form 크기 초과 포함) | 모든 HTTP 요청 스트림 | 통과 또는 413 `payload_too_large` JSON |
| [`.../common/SchedulingConfiguration.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/common/SchedulingConfiguration.java) | 분산 스케줄링(`@EnableScheduling`+ShedLock) 구성 | PostgreSQL `shedlock` 테이블 기반 `JdbcTemplateLockProvider`(`usingDbTime`) 등록 | `JdbcTemplate`, `app.scheduling.lock-at-least-for` | 다중 인스턴스 중복 실행 방지 `LockProvider` |
| [`.../common/SqlErrors.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/common/SqlErrors.java) | JDBC `SQLException` 원인 추출 유틸 | 드라이버 비종속적으로 원인 사슬에서 `sqlState`, PostgreSQL `constraintName`, 특정 제약 위반(`violates`) 판별 | `Throwable`, 제약명 | SQLState·제약명·일치 여부 |
| [`.../common/Timestamped.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/common/Timestamped.java) | 시계 주입 대상 엔티티 인터페이스 | `onCreate(Instant)`, `onUpdate(Instant)` 콜백 계약 정의 | `ClockEntityListener` | 엔티티 시각 필드 초기화/갱신 |
| [`.../board/post/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/post) | 게시글·좋아요·조회수·검색 도메인 패키지(15개 파일) | 글 CRUD(낙관적 잠금·soft delete), 목록 필터/정렬(`latest`/`popular`)/FTS+trgm 검색, 멱등 좋아요, 30분 중복 제거 조회수 집계 제공 | `/api/posts/**` | 글 요약/상세 JSON, 좋아요·조회수 상태 |
| [`.../post/Post.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/post/Post.java) | 게시글 JPA 엔티티(`posts`, 220줄) | `author`, `category`, `title`, `content`, `tags`, `likeCount`, `viewCount`, `deletedAt`, `hiddenAt`, `@Version version` 및 상태 변경 메서드(`write`/`softDelete`/`hide`/`unhide`/`restore`) | `PostService`, `AdminPostService` | `posts`, `post_tags` 행 |
| [`.../post/PostController.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/post/PostController.java) | 게시글 REST API(146줄) | `GET /posts`(카테고리·태그·검색어·정렬·페이징·ADMIN `includeHidden`), `GET /posts/{id}`(상세+30분 조회수 기록+`VID` 쿠키), `POST /posts`(201), `PATCH /posts/{id}`, `DELETE /posts/{id}`(204) | 쿼리/경로 파라미터, `PostRequests.Create/Update`, `AuthUser`, `HttpServletRequest/Response` | `PageResponse<PostSummary>`, `PostDetail`, 204 |
| [`.../post/PostLikeController.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/post/PostLikeController.java) | 좋아요 REST API | `POST /posts/{id}/like`, `DELETE /posts/{id}/like`(둘 다 멱등 200) | `id`, `AuthUser` | `LikeResponse(liked, likeCount)` |
| [`.../post/PostLikeService.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/post/PostLikeService.java) | 좋아요 서비스 | `FOR NO KEY UPDATE` 가시성 잠금 → `post_likes` PK`(post_id, user_id)` `ON CONFLICT DO NOTHING`/삭제 영향 행 수에 따라 `posts.like_count` SQL ±1 원자 갱신 | `postId`, `AuthUser` | `LikeResponse`, `isLiked` |
| [`.../post/PostQuery.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/post/PostQuery.java) | 글 목록 조회 조건 레코드 | `(categorySlug, tag, includeHidden, sort, q)` | `PostController.list` | `PostSpecifications.of` 입력 |
| [`.../post/PostRepository.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/post/PostRepository.java) | 게시글 JPA/Specification 리포지토리 | `JpaSpecificationExecutor`, N+1 방지 배치 fetch join(`author`/`category`/`tags`), 잠금 조회 쿼리 | `Specification<Post>`, `id`, `Pageable` | `Page<Post>`, `Optional<Post>` |
| [`.../post/PostRequests.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/post/PostRequests.java) | 글 작성/수정 요청 DTO | `Create`/`Update`: `title`(1~100), `content`(1~20000), `categoryId`, `tags`(최대 5), `attachmentIds`(최대 10) Bean Validation | JSON 요청 본문 | 검증된 DTO |
| [`.../post/PostResponses.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/post/PostResponses.java) | 글 응답 DTO 모음 | `AuthorRef`, `CategoryRef`, `PostSummary`(발췌 `excerpt` 포함), `PostDetail`(`editable`, `likedByMe`, `attachments` 포함) | `Post`, `AuthUser`, `attachments`, `likedByMe` | JSON 응답 |
| [`.../post/PostSearchDocument.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/post/PostSearchDocument.java) | FTS 전용 읽기 매핑 엔티티 | `posts.search_tsv` 생성 컬럼을 `Post` 쓰기에 영향을 주지 않고 Criteria에서 참조하기 위한 보조 매핑 | `PostSpecifications` | `search_tsv` 조인 조건 |
| [`.../post/PostService.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/post/PostService.java) | 게시글 비즈니스 서비스(218줄, `@Service("postService")`) | 목록·상세 가시성(`canSee`), 작성(분당 3/시간당 30 레이트리밋·`adminOnly` 카테고리 검증·태그 upsert·첨부 연결), 수정/soft delete(낙관적 잠금·소유자/ADMIN 검사) | `PostQuery`, `PostRequests`, `AuthUser`, `id` | `PageResponse<PostSummary>`, `PostDetail`, `ownerOf` |
| [`.../post/PostSort.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/post/PostSort.java) | 글 정렬 기준 열거형 | `LATEST`(`createdAt DESC, id DESC`), `POPULAR`(`likeCount DESC, createdAt DESC, id DESC`) 파싱(미지원 값 400) | `sort` 쿼리 문자열 | Spring `Sort` |
| [`.../post/PostSpecifications.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/post/PostSpecifications.java) | 동적 JPA Specification 빌더 | 가시성, 카테고리, 태그, FTS(`post_fts`) + 한국어 부분일치 `ILIKE`(와일드카드 이스케이프) 조건 조립 | `PostQuery` | `Specification<Post>` |
| [`.../post/PostViewService.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/post/PostViewService.java) | 조회수 30분 중복 제거 집계 서비스 | `post_views` upsert로 동일 `viewerKey` 30분 창 내 1회만 `posts.view_count + 1` 수행(DB 장애 시 상세 응답 200 유지 + WARN) | `postId`, `viewerKey` | 신규 집계 여부(`boolean`) |
| [`.../post/SearchFunctions.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/post/SearchFunctions.java) | Hibernate 커스텀 FTS 함수 등록기 | `FunctionContributor` SPI로 `post_fts(search_tsv, q)` → `(?1 @@ websearch_to_tsquery('simple', ?2))` 등록 | Hibernate 부팅 | Criteria/HQL `post_fts` 함수 |
| [`.../post/ViewerKeys.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/post/ViewerKeys.java) | 조회수 방문자 식별키 생성기 | 로그인 사용자는 `u:<userId>`, 익명 사용자는 HttpOnly `VID` 쿠키 발급(미존재/위조 시 교체) 후 `s:<SHA-256(VID)>` 반환 | `AuthUser`, `HttpServletRequest/Response` | 방문자 키 문자열 + 선택 `Set-Cookie: VID` |
| [`.../board/retention/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/retention) · [`RetentionProperties.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/retention/RetentionProperties.java) | 데이터 보존 정리 패키지·설정(2개 파일) | `app.retention.*`(`interval` 1h, `refreshTokenRetention` 7d, `otpRetention` 1d, `batchSize` 1000, `maxItems` 50000, `maxDuration` 10m) 기동 시 검증 | `RETENTION_*` env | 검증된 보존 정책 |
| [`.../retention/RetentionCleanup.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/retention/RetentionCleanup.java) | 5개 테이블 배치 정리 스케줄러(259줄) | ShedLock(`retention-cleanup`) 아래 `refresh_tokens`(살아 있는 토큰 없는 죽은 family만), `otp_challenges`, `post_views`, 미사용 `tags`, `rate_limit_events`를 배치/예산 한도 내에서 테이블별 독립 정리 | `@Scheduled`, `RetentionProperties`, `Clock` | `Result(refreshTokens, otpChallenges, postViews, tags, rateLimitEvents)` |
| [`.../board/security/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/security) | 단일 보안 체인·인가·운영 안전성 패키지(17개 파일) | Bearer JWT / Session+CSRF 통합 체인, DB 최신 역할/상태 동기화, 정지·step-up 쓰기 차단, 손상 세션 복구, 운영 안전 fail-fast 검사 | 모든 `/api/**` 요청, `Environment` | `SecurityFilterChain`, 401/403 JSON, 기동 차단 |
| [`.../security/SecurityConfig.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/security/SecurityConfig.java) | 단일 `SecurityFilterChain` 구성(266줄) | 경로별 인가(`/admin/**` ADMIN, 공개 GET/인증 엔드포인트, 기본 authenticated), Bearer JWT Resource Server + CookieCsrfTokenRepository(Bearer 면제) + 커스텀 필터 순서 배치 + `PasswordEncoder` 빈 등록 | `JwtTokenService`, `OAuth2LoginCustomizer`, 보안 필터 빈 | 단일 `SecurityFilterChain` |
| [`.../security/BearerRequests.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/security/BearerRequests.java) | Bearer 경로 판별 유틸 | `Authorization: Bearer ...` 헤더 존재 여부로 세션/CSRF 우회 경로 결정 | `HttpServletRequest` | `boolean` |
| [`.../security/ClientIpResolver.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/security/ClientIpResolver.java) | 신뢰 클라이언트 IP 추출기 | `app.client-ip.header`(운영 `CloudFront-Viewer-Address`)에서 IP:port 파싱, 미설정 시 `remoteAddr`, 헤더 누락 시 1분 주기 WARN | `HttpServletRequest`, `app.client-ip.header` | 정규화 IP 문자열 |
| [`.../security/CorruptSessionFilter.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/security/CorruptSessionFilter.java) | 손상된 직렬화 세션 복구 필터 | 배포 후 역직렬화 불가 세션 예외를 포착해 세션 삭제·쿠키 만료 후 익명으로 진행(500 방지) | `HttpServletRequest/Response` | 정리된 익명 요청 흐름 |
| [`.../security/CurrentUserFilter.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/security/CurrentUserFilter.java) | DB 최신 역할·상태 동기화 필터 | 매 인증 요청마다 `UserRepository`에서 최신 `role`/`status`를 읽어 `AuthUserAuthentication` 교체(강등된 ADMIN 즉시 차단, 삭제 계정은 비인증 처리) | `SecurityContext`, `UserRepository` | 최신화된 `AuthUserAuthentication` |
| [`.../security/JsonSecurityErrorHandler.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/security/JsonSecurityErrorHandler.java) | 401/403 JSON 보안 오류 핸들러 | `AuthenticationEntryPoint`/`AccessDeniedHandler` 구현: 리다이렉트 없이 표준 JSON + 401 시 `WWW-Authenticate: Bearer` 응답 | 보안 예외(`AuthenticationException`/`AccessDeniedException`) | 401/403 JSON 응답 |
| [`.../security/LenientBearerTokenResolver.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/security/LenientBearerTokenResolver.java) | 만료 Bearer 관용 리졸버 | refresh·logout·공개 GET 경로에서 **만료만 된** Bearer 토큰을 무시해 익명 진행 허용(서명 위조·보호 API는 401 유지) | `HttpServletRequest`, `JwtTokenService` | 토큰 문자열 또는 `null` |
| [`.../security/OwnedResource.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/security/OwnedResource.java) | 소유 리소스 마커 인터페이스 | `getOwnerId()` 계약 정의(`Post`, `Comment` 등 구현) | `OwnershipChecker` | 소유자 ID(`Long`) |
| [`.../security/OwnershipChecker.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/security/OwnershipChecker.java) | `@PreAuthorize` 소유권 검사기(`@Component("ownership")`) | `canModify`(본인 또는 ADMIN) 및 `isOwner` 판정 | `Authentication`, `ownerId`/`OwnedResource` | 인가 여부(`boolean`) |
| [`.../security/ProductionMode.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/security/ProductionMode.java) | 운영 모드 판별기 | `PRODUCTION_MODE=auto`일 때 `PUBLIC_BASE_URL`이 `https://`면 운영 모드로 판정(`true`/`false` 강제 가능) | `Environment` | `boolean` |
| [`.../security/ProductionSafetyCheck.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/security/ProductionSafetyCheck.java) | 운영 안전 설정 fail-fast 검증기 | `BeanFactoryPostProcessor`: 운영 모드에서 dev JWT/OTP 키, `COOKIE_SECURE=false`, `SMS_PROVIDER=console`, 기본 DB 비밀번호, `CLIENT_IP_HEADER` 누락 등 위반 항목 전부 나열 후 기동 중단 | `Environment` | 안전 통과 또는 기동 실패 예외 |
| [`.../security/SessionLoginRecheckFilter.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/security/SessionLoginRecheckFilter.java) | 세션 로그인-정지 경쟁 방어 필터 | 세션 저장 직후 DB에서 사용자 `status`를 재확인해 `ACTIVE`가 아니면(또는 확인 실패 시) 해당 사용자 모든 세션 즉시 삭제 | 로그인 응답 완료 시점 `HttpServletRequest` | 정지 계정 잔존 세션 제거 |
| [`.../security/SessionUnlessBearerSecurityContextRepository.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/security/SessionUnlessBearerSecurityContextRepository.java) | Bearer/Session 분기 컨텍스트 저장소 | Bearer 요청이면 요청 범위 저장소만 사용해 세션 쿠키 무시·생성 금지, 그 외에는 `HttpSessionSecurityContextRepository` 위임 | `HttpServletRequest` | 격리된 `SecurityContext` 로드/저장 |
| [`.../security/StepUpRequiredException.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/security/StepUpRequiredException.java) · [`StepUpRequiredWriteFilter.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/security/StepUpRequiredWriteFilter.java) | 제한 세션 쓰기 차단 예외·필터 | `AuthUser.stepUpRequired()==true`인 사용자의 상태 변경 요청(logout·step-up·로그인 계열 제외)을 403 `step_up_required`로 차단 | 인증 완료 쓰기 요청 | 통과 또는 403 `step_up_required` JSON |
| [`.../security/SuspendedUserException.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/security/SuspendedUserException.java) · [`SuspendedUserWriteFilter.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/security/SuspendedUserWriteFilter.java) | 정지 계정 쓰기 차단 예외·필터 | `AuthUser.isSuspended()` 사용자의 모든 쓰기 요청(로그인 계열·logout 제외)을 403 `suspended`로 차단(읽기 허용) | 인증 완료 쓰기 요청 | 통과 또는 403 `suspended` JSON |
| [`.../board/sms/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/sms) | SMS 발송·전화번호 정규화 패키지(8개 파일) | `libphonenumber` 기반 E.164·국가/휴대폰 유형 검증 및 `console`/`memory`/`aws` 3종 발송기 전략 패턴 제공 | `app.sms.*`, 원시 번호, OTP 메시지 | 정규화 E.164, SMS 발송 또는 400/503 |
| [`.../sms/SmsSender.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/sms/SmsSender.java) | SMS 발송 전략 인터페이스 | `send(String e164, String message)` 계약 정의 | `PhoneOtpService` | 구현체별 발송 |
| [`.../sms/ConsoleSmsSender.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/sms/ConsoleSmsSender.java) | 로컬 개발 콘솔 발송기 | 번호 마스킹 후 로그로 인증번호 출력(E2E가 로그에서 파싱, 운영 모드 기동 차단) | `e164`, `message` | `[SMS console]` 로그 라인 |
| [`.../sms/EndUserMessagingSmsSender.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/sms/EndUserMessagingSmsSender.java) | AWS End User Messaging 발송기 | `PinpointSmsVoiceV2Client.sendTextMessage(TRANSACTIONAL)` 호출(타임아웃 적용), 오류 시 민감값 없이 `SmsDeliveryException` 발생 | `e164`, `message`, `SmsProperties.Aws` | AWS SMS 발송 또는 503 `sms_unavailable` |
| [`.../sms/InMemorySmsSender.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/sms/InMemorySmsSender.java) | 테스트용 메모리 SMS 수신함 | 번호별 발송 메시지 리스트 보관(`messagesTo`, `lastMessageTo`, `clear`) | `e164`, `message` | 통합 테스트 검증용 인메모리 수신함 |
| [`.../sms/PhoneNumbers.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/sms/PhoneNumbers.java) | libphonenumber E.164·허용지역 검증기 | `normalize`(E.164 변환), `sendable`(허용 국가코드 `KR` + 휴대폰 유형만 허용, SMS pumping 차단), `mask`(로그 마스킹) | 원시 번호, `SmsProperties` | E.164 문자열, 마스킹 문자열, 또는 400 `invalid_phone`/`phone_not_allowed` |
| [`.../sms/SmsConfiguration.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/sms/SmsConfiguration.java) | `SmsSender` 구현체 선택 구성 | `app.sms.provider` 값(`console`/`memory`/`aws`)에 따라 빈 등록(`aws`일 때만 SDK 클라이언트 생성) | `SmsProperties` | `SmsSender` 빈 |
| [`.../sms/SmsDeliveryException.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/sms/SmsDeliveryException.java) | SMS 발송 실패 예외 | 번호·인증번호를 메시지에 싣지 않는 발송 예외(503 `sms_unavailable` 매핑) | `EndUserMessagingSmsSender` | 503 JSON 오류 |
| [`.../sms/SmsProperties.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/sms/SmsProperties.java) | `app.sms.*` 설정 바인딩·검증 | `provider`, `defaultRegion`, `allowedRegions`(ISO 국가코드 검증), `Aws(region, originationIdentity, configurationSetName, apiCallTimeout, apiCallAttemptTimeout)` 검증 | `SMS_*` env | 검증된 SMS 설정 |
| [`.../board/tag/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/tag) | 태그 정규화·집계 패키지(5개 파일) | NFC+소문자 정규화, 동시 안전 upsert, 보이는 글 기준 인기 태그 목록 API 제공 | `GET /api/tags`, 글 작성/수정 태그 목록 | `List<TagCount>`, `List<Tag>` |
| [`.../tag/Tag.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/tag/Tag.java) | 태그 JPA 엔티티(`tags`) | 정규화 고유 `name`(UNIQUE) 보유 | `TagService` | `tags` 테이블 행 |
| [`.../tag/TagController.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/tag/TagController.java) | 태그 공개 REST API | `GET /tags` — 보이는 글에 쓰인 태그만 글 수 내림차순 조회(`?q=` 접두어 이스케이프, `?limit=`) | `q`, `limit` | `List<TagCount(name, postCount)>` |
| [`.../tag/TagNames.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/tag/TagNames.java) | 태그 이름 정규화기 | NFC → strip → 내부 연속 공백 1칸 → 소문자(`Locale.ROOT`), 1~30 코드포인트 검증 + 검색 접두어 정규화 | 원시 태그 문자열 | 정규화 태그명 또는 400 |
| [`.../tag/TagRepository.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/tag/TagRepository.java) | 태그 리포지토리 | 이름 집합 조회, `INSERT ... ON CONFLICT DO NOTHING` upsert, 보이는 글 집계 쿼리 | 이름 목록, `q`, `limit` | `Tag` 목록, 집계 결과 |
| [`.../tag/TagService.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/tag/TagService.java) | 태그 해석·생성 서비스 | `normalizeAll`(중복 제거·최대 5개), `resolve`(동시성 안전 upsert 후 재조회) | `Collection<String>` | 영속 `List<Tag>` |
| [`.../board/user/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/user) | 통합 계정 모델 패키지(7개 파일) | `users` 1:N `user_identities` 핵심 엔티티·열거형·리포지토리 제공(`decision-4`) | 인증·게시판·관리자 서비스 | 영속 사용자·로그인 수단 상태 |
| [`.../user/AuthProvider.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/user/AuthProvider.java) | 7종 로그인 수단 열거형 | `LOCAL`, `GOOGLE`, `GITHUB`, `NAVER`, `KAKAO`, `COGNITO`, `PHONE` | `UserIdentity`, OAuth/OTP 서비스 | DB `provider` 값 |
| [`.../user/Role.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/user/Role.java) | 사용자 역할 열거형 | `USER`, `ADMIN` 및 `authority()`(`ROLE_USER`/`ROLE_ADMIN`) | `User`, `AuthUserAuthentication` | Spring Security `GrantedAuthority` |
| [`.../user/UserStatus.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/user/UserStatus.java) | 계정 상태 열거형 | `ACTIVE`, `SUSPENDED` | `User`, `SuspendedUserWriteFilter` | 쓰기 차단·관리자 필터 기준 |
| [`.../user/User.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/user/User.java) | 통합 계정 엔티티(`users`) | `nickname`, 표시용 `email`/`phone`, `role`, `status`, `createdAt`, `updatedAt` 및 `suspend`/`unsuspend`/`changeRole` 관리 | 가입·관리자 서비스 | `users` 테이블 행 |
| [`.../user/UserIdentity.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/user/UserIdentity.java) | 로그인 수단 엔티티(`user_identities`) | 고유 키 `(provider, subject)` → `user` 매핑 및 수단별 `email`, `linkedAt` 저장 | `IdentityResolver`, `LocalAccountService` | `user_identities` 테이블 행 |
| [`.../user/UserIdentityRepository.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/user/UserIdentityRepository.java) | 수단 리포지토리 | `(provider, subject)` 조회, `userId`별 연결 순 조회·개수·제공자 목록 배치 조회 | `provider`, `subject`, `userId` | `Optional<UserIdentity>`, 목록 |
| [`.../user/UserRepository.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/user/UserRepository.java) | 사용자 리포지토리 | `CurrentUserFilter`용 경량 `(role, status)` 프로젝션 조회, 관리자 검색·상태 필터 페이징, ADMIN 수 카운트 | `id`, `q`, `status`, `Pageable` | 프로젝션·`Page<User>` |
| [`backend/src/main/resources/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/resources) | 리소스·SPI·설정·Flyway 루트(20개 파일) | 앱 설정, Hibernate/Spring SPI 등록, PostgreSQL 스키마 마이그레이션 V1~V16 보관 | Spring Boot 클래스패스 | 런타임 구성 및 DB 스키마 |
| [`.../resources/application.properties`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/resources/application.properties) | 백엔드 기본 설정(225줄) | `/api` 컨텍스트, Hikari+PostgreSQL 17+ 타임아웃(5s/5s/10s), `ddl-auto=validate`, 64KB 요청 상한, Actuator health, Spring Session 14d, JWT/OAuth 5종/SMS/OTP/Uploads/ShedLock/Retention/RateLimit 기본값·env 바인딩 | 환경변수(`${DB_URL:...}` 등) | 전체 앱 설정 바인딩 |
| [`.../resources/application-k8s.properties`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/resources/application-k8s.properties) | k8s 프로필 오버라이드 | `spring.flyway.enabled=false`(기동 마이그레이션 끄고 `board-migrate` Job에 위임) 및 k8s 프로브 활성화 | `SPRING_PROFILES_ACTIVE=k8s` | k3d/k8s 전용 런타임 구성 |
| [`.../resources/META-INF/services/org.hibernate.boot.model.FunctionContributor`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/resources/META-INF/services/org.hibernate.boot.model.FunctionContributor) | Hibernate SPI 등록 | `com.example.board.post.SearchFunctions` 자동 등록 | Hibernate ServiceLoader | `post_fts` 함수 활성화 |
| [`.../resources/META-INF/spring.factories`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/resources/META-INF/spring.factories) | Spring Boot FailureAnalyzer 등록 | `PgTrgmFailureAnalyzer`를 `org.springframework.boot.diagnostics.FailureAnalyzer`로 등록 | Spring Boot 기동 실패 시 | `pg_trgm` 원인·해결 안내 출력 |
| [`.../resources/db/migration/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/resources/db/migration) · [`V1__baseline.sql`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/resources/db/migration/V1__baseline.sql) ~ [`V16__retention_cleanup_indexes.sql`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/resources/db/migration/V16__retention_cleanup_indexes.sql) | Flyway SQL 마이그레이션 16개 파일 | [`V1__baseline.sql`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/resources/db/migration/V1__baseline.sql)(베이스라인) → [`V2__accounts_and_sessions.sql`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/resources/db/migration/V2__accounts_and_sessions.sql)(`users`, `user_identities`, `local_credentials`, `refresh_tokens`, `SPRING_SESSION`) → [`V3__otp_challenges.sql`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/resources/db/migration/V3__otp_challenges.sql)(`otp_challenges`+phone/ip 인덱스) → [`V4__refresh_token_step_up.sql`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/resources/db/migration/V4__refresh_token_step_up.sql)(`step_up_required` 컬럼) → [`V5__board.sql`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/resources/db/migration/V5__board.sql)(`categories`+시드, `posts`, `tags`, `post_tags`) → [`V6__comments_likes_views.sql`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/resources/db/migration/V6__comments_likes_views.sql)(`comments`, `post_likes`, `post_views`, `like_count`/`view_count`) → [`V7__post_search.sql`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/resources/db/migration/V7__post_search.sql)(`search_tsv` 생성 컬럼+GIN) → [`V8__post_search_trgm.sql`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/resources/db/migration/V8__post_search_trgm.sql)(`pg_trgm` 확장+제목/본문 GIN) → [`V9__attachments.sql`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/resources/db/migration/V9__attachments.sql)(`attachments`) → [`V10__admin_actions.sql`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/resources/db/migration/V10__admin_actions.sql)(`admin_actions`) → [`V11__rate_limit_events.sql`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/resources/db/migration/V11__rate_limit_events.sql)(`rate_limit_events`) → [`V12__post_version.sql`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/resources/db/migration/V12__post_version.sql)(`posts.version` 낙관적 잠금) → [`V13__attachment_orphan_cleanup.sql`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/resources/db/migration/V13__attachment_orphan_cleanup.sql)(`detached_at`+정리 인덱스) → [`V14__shedlock.sql`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/resources/db/migration/V14__shedlock.sql)(`shedlock`) → [`V15__attachment_cleanup_start.sql`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/resources/db/migration/V15__attachment_cleanup_start.sql)(`attachment_cleanup_start` 배포 유예 기준시각) → [`V16__retention_cleanup_indexes.sql`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/resources/db/migration/V16__retention_cleanup_indexes.sql)(보존 정리 전용 인덱스 4개) | PostgreSQL 18 DB, Flyway / `MigrationJob` | 전체 프로덕션 DB 스키마 및 `flyway_schema_history` |

##### 1.3.7 백엔드 테스트 (`backend/src/test/`, 140개 파일)

> 모든 통합 테스트는 `@IntegrationTest` 메타 애너테이션으로 단일 Spring Boot 컨텍스트 + Testcontainers(PostgreSQL 18 + Chainguard MinIO) + WireMock(`OAuthProviderStub`) + `MutableClock`을 공유해 빠르고 결정적인 동시성·보안·장애 주입 검증을 수행합니다.

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`backend/src/test/java/com/example/board/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board) | 백엔드 테스트 스위트 루트(140개 파일) | 단위·통합·보안 매트릭스·동시성·장애 주입 테스트 및 공용 테스트 픽스처 보관 | `./gradlew test` (JUnit 5 + Testcontainers) | 테스트 패스/실패 및 `-Pcoverage` 시 JaCoCo XML |
| [`.../test/.../BoardApplicationScaffoldTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/BoardApplicationScaffoldTest.java) | 스캐폴드 단위 테스트 | `BoardApplication`에 `@SpringBootApplication` 애너테이션 존재 검증 | 리플렉션 | 스캐폴드 단언 |
| [`.../test/.../HealthEndpointTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/HealthEndpointTest.java) | 헬스·Flyway 기동 테스트 | `/api/actuator/health` `UP` 및 Flyway 베이스라인 적용 검증 | 실제 HTTP + Testcontainers PG | 200 UP 및 스키마 적용 단언 |
| [`.../test/.../TestBoardApplication.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/TestBoardApplication.java) | Testcontainers 로컬 실행 진입점 | `TestcontainersConfiguration`과 함께 `BoardApplication` 기동 | `main(args)` | 로컬 임시 컨테이너 앱 |
| [`.../test/.../TestcontainersConfiguration.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/TestcontainersConfiguration.java) | 공용 Testcontainers 빈 구성 | `postgres:18-alpine` (`@ServiceConnection`) + Chainguard `minio` 컨테이너·버킷 초기화 및 프로퍼티 주입 | Docker/Podman 소켓 | 통합 테스트용 PG/MinIO 연결 |
| [`.../test/.../admin/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/admin) | 관리자 API·보안·장애 테스트(8개 파일) | 카테고리·글·사용자·세션 폐기·감사 로그·권한 매트릭스 검증 | `Api`, `AuthClient` | 관리자 불변식 검증 |
| [`.../test/.../admin/AdminCategoryApiTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/admin/AdminCategoryApiTest.java) | 관리자 카테고리 CRUD 테스트(6건) | 생성·기본값·검증·수정·삭제·감사 기록 확인 | ADMIN 요청 | 200/204/400/409 검증 |
| [`.../test/.../admin/AdminCategoryIntegrityTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/admin/AdminCategoryIntegrityTest.java) | 카테고리 무결성 제약 분기 테스트(3건) | `categories_slug_uk` 위반만 409 `slug_taken`, 기타 제약 위반은 별도 처리 검증 | 중복 slug·기타 DB 예외 | 409 vs 400/500 분기 검증 |
| [`.../test/.../admin/AdminCategorySortOrderTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/admin/AdminCategorySortOrderTest.java) | 카테고리 `sortOrder` 범위 테스트(3건) | 0~10000 범위 경계 검증 및 자동 기본 정렬값 오버플로 방지 확인 | 범위 내/외 `sortOrder` | 400 `validation` (`fields.sortOrder`) 검증 |
| [`.../test/.../admin/AdminPostApiTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/admin/AdminPostApiTest.java) | 관리자 글 숨김/복구·감사 테스트(5건) | `hide`/`unhide`/`restore`, 복구 후 재편집 가능 여부, `/admin/actions` 조회 검증 | ADMIN 요청, 글 ID | 상태 전이 및 감사 로그 단언 |
| [`.../test/.../admin/AdminRevokeSessionsTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/admin/AdminRevokeSessionsTest.java) | 세션 끊기 재시도 API 테스트(4건) | `POST /admin/users/{id}/sessions/revoke`의 활성 세션 삭제, 실패 시 경고, 가드 검증 | ADMIN 요청, 대상 세션 | 200 `{warnings}` 및 세션 삭제 확인 |
| [`.../test/.../admin/AdminSecurityMatrixTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/admin/AdminSecurityMatrixTest.java) | `/api/admin/**` 보안 매트릭스 테스트 | 익명 401, 비-ADMIN 403, ADMIN도 CSRF 및 step-up 제한 적용 검증 | 익명/USER/ADMIN/step-up 요청 | 상태 코드 매트릭스 통과 |
| [`.../test/.../admin/AdminSuspendSessionFailureTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/admin/AdminSuspendSessionFailureTest.java) | 정지 시 세션 삭제 실패 복원력 테스트(2건) | 세션 삭제 예외가 나도 정지 커밋은 유지되고 200 + `warnings:["session_revoke_failed"]` 응답 확인 | 실패 주입 + 정지 요청 | 커밋 유지 + 경고 반환 검증 |
| [`.../test/.../admin/AdminUserApiTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/admin/AdminUserApiTest.java) | 관리자 사용자 목록·정지/해제 테스트(6건) | 검색·상태 필터·providers 포함, 정지 즉시 반영, 해제 복구, 자기/타 ADMIN 정지 금지 검증 | ADMIN 요청 | 상태·토큰 폐기·403/400 검증 |
| [`.../test/.../attachment/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/attachment) | 첨부 업로드·정합성·정리 테스트(16개 파일) | presign·MinIO PUT·confirm·할당량·만료/정리 경쟁·S3 장애·타임아웃 전수 검증 | MinIO Testcontainer, `StorageProbe`, `MutableClock`, `RowLock` | 첨부 정합성·경쟁 안전성 검증 |
| [`.../test/.../attachment/AttachmentCleanupMigrationTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/attachment/AttachmentCleanupMigrationTest.java) | V15 배포 유예 마이그레이션 테스트 | V13 이전 `detached_at` 백필 및 `attachment_cleanup_start` 기록 검증 | Flyway DB 상태 | 배포 직후 기존 고아 즉시 삭제 방지 확인 |
| [`.../test/.../attachment/AttachmentConfirmTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/attachment/AttachmentConfirmTest.java) | 첨부 확정(`confirm`) 테스트(4건) | 본인 전용, 미업로드 400, 타입/크기 불일치 시 객체 삭제, `pending` 태그 제거 검증 | `UploadClient`, MinIO | CONFIRMED 상태 및 객체 정합성 |
| [`.../test/.../attachment/AttachmentExpiryRaceTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/attachment/AttachmentExpiryRaceTest.java) | 만료·정리·confirm 경쟁 테스트(6건) | 만료 410, 동시 confirm/정리 시 DB 행 선삭제 후 객체 삭제 불변식 검증 | `MutableClock`, `RowLock`, `Parallel` | 객체 유실/고아 없음 검증 |
| [`.../test/.../attachment/AttachmentFlowTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/attachment/AttachmentFlowTest.java) | MinIO End-to-End 업로드·CORS 테스트(2건) | presign→실제 PUT→confirm→글 연결→조회 및 CORS preflight 검증 | MinIO Testcontainer | 전 구간 정상 동작 확인 |
| [`.../test/.../attachment/AttachmentPresignTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/attachment/AttachmentPresignTest.java) | presign 정책·덮어쓰기 방지 테스트(10건) | 허용 MIME·5MB 상한, `status=pending` 태그, `If-None-Match: *` 재업로드 차단 검증 | `UploadClient` | 200/400 및 S3 조건부 PUT 거부 확인 |
| [`.../test/.../attachment/AttachmentStorageFailureTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/attachment/AttachmentStorageFailureTest.java) | S3 오류 503 변환 테스트(4건) | Head 403/5xx/연결불가, 태그 제거 실패 시 503 `storage_unavailable` 응답 확인 | `StorageProbe` 장애 주입 | 503 JSON 계약 검증 |
| [`.../test/.../attachment/CleanupBudgets.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/attachment/CleanupBudgets.java) | 정리 예산 테스트 헬퍼 | 테스트용 `CleanupBudget` 건수/시간 조절 유틸 | 정리 테스트 클래스 | 결정적 예산 한도 주입 |
| [`.../test/.../attachment/OrphanAttachmentCleanupRaceTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/attachment/OrphanAttachmentCleanupRaceTest.java) | 고아 정리 vs 재연결/복구 경쟁 테스트(3건) | 조건부 DELETE와 동시 재연결·글 복구 충돌 시 데이터 보존 검증 | `RowLock`, `OrphanAttachmentCleanup` | 재연결/복구 우선 보존 확인 |
| [`.../test/.../attachment/OrphanAttachmentCleanupTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/attachment/OrphanAttachmentCleanupTest.java) | 고아·삭제 글 첨부 지연 삭제 테스트(9건) | 7일 유예 경과 후 삭제, 유예 내 재연결·복구 유지, 예산 제한 검증 | `MutableClock`, MinIO | 지연 삭제 정책 전수 검증 |
| [`.../test/.../attachment/PendingAttachmentCleanupTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/attachment/PendingAttachmentCleanupTest.java) | 미확정 PENDING 정리 테스트(4건) | 24시간 초과 PENDING 행·객체 삭제, 미태그 고아 WARN, 건수 예산, `@Scheduled` 확인 | `MutableClock`, `StorageProbe` | PENDING 정리 동작 검증 |
| [`.../test/.../attachment/PostAttachmentTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/attachment/PostAttachmentTest.java) | 글-첨부 연결 권한 테스트(8건) | 작성/수정 시 본인 CONFIRMED 첨부만 연결, 타인 첨부·ADMIN 대리 연결 차단 검증 | `UploadClient`, `Post` API | 403/400 및 `attachments` 상세 노출 확인 |
| [`.../test/.../attachment/PresignQuotaTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/attachment/PresignQuotaTest.java) | presign 할당량·동시성 테스트(5건) | PENDING 20개 상한(409), 동시 요청 직렬화, confirm 시 해제, 시간당 60회(429) 검증 | `Parallel`, `UploadClient` | 409/429 및 정확한 카운팅 검증 |
| [`.../test/.../attachment/PresignTransactionTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/attachment/PresignTransactionTest.java) | presign 트랜잭션 외부 서명 테스트(2건) | SDK 서명이 DB 트랜잭션 밖에서 실행되고 서명 실패 시 행 미생성 확인 | `StorageProbe` | DB 커넥션 점유 방지 검증 |
| [`.../test/.../attachment/S3ClientTimeoutTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/attachment/S3ClientTimeoutTest.java) | S3 클라이언트 타임아웃 테스트(4건) | 기본값·설정·잘못된 값 거부 및 지연 서버 타임아웃 503 확인 | WireMock/로컬 소켓 지연 | 타임아웃 fail-fast 검증 |
| [`.../test/.../attachment/StorageProbe.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/attachment/StorageProbe.java) | 테스트 전용 `@Primary` 저장소 데코레이터 | 평소 MinIO 위임, 테스트별 콜백/장애 주입 훅 제공 | 통합 테스트 컨텍스트 | S3 장애·경쟁 결정적 재현 |
| [`.../test/.../attachment/UploadConfigurationTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/attachment/UploadConfigurationTest.java) | 업로드 설정 분기·검증 테스트(5건) | 버킷 미설정 시 비활성(503), 설정 시 활성, 유예기간/예산/공개 URL 검증 | `ApplicationContextRunner` | 설정 바인딩·유효성 검증 |
| [`.../test/.../auth/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth) | 인증 코어 테스트(11개 파일 + 5개 하위 패키지 32개 파일) | 가입·로그인·로그아웃·me·refresh·레이트리밋·정지 경쟁·만료 Bearer·OAuth 5종·OTP 전수 검증 | `AuthClient`, `OAuthFlow`, `PhoneClient`, `RowLock` | 인증 계약·보안 경계 검증 |
| [`.../test/.../auth/AdminBootstrapTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/AdminBootstrapTest.java) | 첫 ADMIN 기동 승격 테스트(7건) | 가입 시 비승격, 기동 시 기존 LOCAL 계정 1회 승격, 비-LOCAL 무시 확인 | `AdminBootstrap`, `UserRepository` | 안전한 ADMIN 부트스트랩 검증 |
| [`.../test/.../auth/AuthRateLimitTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/AuthRateLimitTest.java) | 로그인·가입·step-up 레이트리밋 통합 테스트(12건) | 계정+IP 5회, IP 30회, 동시 실패 직렬화, 성공 비카운팅, 창 경과 해제 검증 | `Parallel`, `MutableClock` | 429 + `Retry-After` 검증 |
| [`.../test/.../auth/AuthRateLimitsTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/AuthRateLimitsTest.java) | `AuthRateLimits` 예약 해제 복원력 단위 테스트(3건) | `release()` 실패 시에도 성공 응답 유지·원래 예외 마스킹 방지 확인 | Mock `RateLimiter` | 장애 격리 단언 |
| [`.../test/.../auth/ExpiredBearerTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/ExpiredBearerTest.java) | 만료 Bearer 경계 테스트(6건) | 만료 토큰으로 refresh/logout/공개 GET 통과, 보호 API 및 위조 서명 401 유지 확인 | 만료/위조 JWT | `LenientBearerTokenResolver` 검증 |
| [`.../test/.../auth/LoginSuspensionRaceTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/LoginSuspensionRaceTest.java) | 로그인 vs 정지 동시성 테스트(3건) | JWT 로그인·세션 로그인·refresh 로테이션이 정지와 겹쳐도 활성 세션/토큰 미잔존 확인 | `RowLock`, `Parallel` | 정지 즉시 무효화 불변식 검증 |
| [`.../test/.../auth/LoginTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/LoginTest.java) | `POST /auth/login` 테스트(11건) | 세션 로그인·CSRF·세션 고정 방지·CSRF 회전, `?token=jwt` 발급, 잘못된 자격 비노출 검증 | `AuthClient` | 세션·JWT 양쪽 로그인 계약 검증 |
| [`.../test/.../auth/LogoutTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/LogoutTest.java) | `POST /auth/logout` 테스트(7건) | 세션 무효화·CSRF 필수, 익명 no-op, Bearer refresh family 폐기 검증 | `AuthClient` | 204 및 세션/토큰 무효화 검증 |
| [`.../test/.../auth/MeTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/MeTest.java) | `GET /auth/me` 테스트(5건) | 세션/Bearer 조회, 익명·삭제 계정 401, 최신 상태 반영 검증 | `AuthClient` | `UserSummary` 및 401 검증 |
| [`.../test/.../auth/RefreshTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/RefreshTest.java) | `POST /auth/token/refresh` 테스트(8건) | 로테이션, CSRF 면제, 무효/공백 401/400, 재사용 감지 시 family 전체 폐기 검증 | `AuthClient` | 토큰 로테이션·재사용 방어 검증 |
| [`.../test/.../auth/SignupTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/SignupTest.java) | `POST /auth/signup` 테스트(7건) | LOCAL 계정 생성, 비자동로그인, CSRF 필수, 경계값·중복 409 검증 | `AuthClient` | 가입 검증·409/400 계약 확인 |
| [`.../test/.../auth/SuspendedSessionLoginFamilyTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/SuspendedSessionLoginFamilyTest.java) | 정지 세션의 로그인 계열 허용 테스트(6건) | 정지 세션 쿠키가 남아도 타 계정 로그인·가입·refresh·OTP는 각 계약대로 동작, 수단 연결은 차단 확인 | 정지 세션/Bearer | 필터 예외 경로 검증 |
| [`.../test/.../auth/identity/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/identity) (`IdentitiesApiTest`, `IdentityLinkTest`, `IdentityResolverTest`, `KakaoAccountCreationTest`, `NicknamesTest`) | 수단 조회·연결/해제·해석·닉네임 테스트(5개 파일) | [`IdentitiesApiTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/identity/IdentitiesApiTest.java)(목록·해제·타인 404·마지막 수단 409, 8건), [`IdentityLinkTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/identity/IdentityLinkTest.java)(명시적 연결·Bearer 차단·중복 409, 11건), [`IdentityResolverTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/identity/IdentityResolverTest.java)(이메일 자동 병합 금지, 6건), [`KakaoAccountCreationTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/identity/KakaoAccountCreationTest.java)(이메일 미동의 계정 생성, 1건), [`NicknamesTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/identity/NicknamesTest.java)(닉네임 정규화, 1건) | `OAuthFlow`, `AuthClient` | `decision-4·8` 불변식 검증 |
| [`.../test/.../auth/jwt/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/jwt) · [`JwtTokenServiceTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/jwt/JwtTokenServiceTest.java) | JWT 서비스 단위 테스트(5건) | 발급/디코드 라운드트립, 타 `iss`/짧은 시크릿/비-JWT 거부, `expiredOnly` 검증 | 테스트 시크릿·`Clock` | JWT 보안 계약 확인 |
| [`.../test/.../auth/local/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/local) · [`LocalAccountServiceTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/local/LocalAccountServiceTest.java) | LOCAL 인증 단위 테스트(2건) | 미존재 이메일에도 더미 BCrypt 호출(타이밍 균등화) 및 정규화 subject 조회 확인 | Mock 리포지토리·인코더 | 타이밍 공격 방어 단언 |
| [`.../test/.../auth/oauth/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/oauth) (15개 파일) | OAuth2/OIDC 5종 매퍼·흐름·실패·타임아웃 테스트 | [`CognitoLoginTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/oauth/CognitoLoginTest.java)(10건), [`CognitoUserInfoMapperTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/oauth/CognitoUserInfoMapperTest.java)(10건), [`KakaoUserInfoMapperTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/oauth/KakaoUserInfoMapperTest.java)(7건), [`LinkIntentTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/oauth/LinkIntentTest.java)(2건), [`NaverKakaoLoginTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/oauth/NaverKakaoLoginTest.java)(12건), [`NaverUserInfoMapperTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/oauth/NaverUserInfoMapperTest.java)(5건), [`OAuth2CallbackFailureTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/oauth/OAuth2CallbackFailureTest.java)(8건 — 모든 실패 302 보장), [`OAuth2ClientRegistrationsTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/oauth/OAuth2ClientRegistrationsTest.java)(4건), [`OAuth2FailureLogTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/oauth/OAuth2FailureLogTest.java)(3건 — 민감정보 비로깅), [`OAuth2HttpClientsTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/oauth/OAuth2HttpClientsTest.java)(6건), [`OAuth2LoginSuccessHandlerFailureTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/oauth/OAuth2LoginSuccessHandlerFailureTest.java)(1건), [`OAuth2LoginTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/oauth/OAuth2LoginTest.java)(13건 — Google/GitHub), [`OAuth2ProviderFailureTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/oauth/OAuth2ProviderFailureTest.java)(3건), [`OAuth2ProviderTimeoutTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/oauth/OAuth2ProviderTimeoutTest.java)(3건), [`OAuth2UserInfoMapperTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/oauth/OAuth2UserInfoMapperTest.java)(4건) | WireMock `OAuthProviderStub`, `OAuthFlow`, `FailingInsert` | 5종 OAuth 로그인·연결·302 실패·타임아웃 검증 |
| [`.../test/.../auth/phone/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/phone) (10개 파일) | 휴대폰 OTP 수명·한도·step-up·복구 테스트 | [`OtpChallengeLifecycleTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/phone/OtpChallengeLifecycleTest.java)(4건 — 3분 만료·1회 소모), [`OtpPropertiesTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/phone/OtpPropertiesTest.java)(1건), [`PhoneOtpRateLimitTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/phone/PhoneOtpRateLimitTest.java)(7건 — 60초/24시간/IP), [`PhoneOtpSendTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/phone/PhoneOtpSendTest.java)(5건 — 해시만 저장), [`PhoneSendRegionTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/phone/PhoneSendRegionTest.java)(3건 — KR/휴대폰만), [`PhoneStepUpTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/phone/PhoneStepUpTest.java)(12건 — 재활용 번호 제한·해제), [`PhoneVerifyAttemptsTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/phone/PhoneVerifyAttemptsTest.java)(4건 — 5회 폐기·동시성), [`PhoneVerifyRecoveryTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/phone/PhoneVerifyRecoveryTest.java)(3건 — 실패 시 챌린지 복원), [`PhoneVerifySessionOrderTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/phone/PhoneVerifySessionOrderTest.java)(2건 — 세션 롤백 순서), [`PhoneVerifyTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/phone/PhoneVerifyTest.java)(13건 — 가입/로그인/JWT/연결) | `PhoneClient`, `InMemorySmsSender`, `MutableClock`, `FailingInsert` | OTP 보안·복구·레이트리밋 전수 검증 |
| [`.../test/.../comment/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/comment) · [`CommentApiTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/comment/CommentApiTest.java) | 댓글 API 통합 테스트(15건) | 목록·작성·삭제(작성자/ADMIN), 삭제/숨김 글 작성 거부, 삭제 댓글 자리표시 검증 | `Api`, `AuthClient` | 댓글 CRUD·가시성 계약 확인 |
| [`.../test/.../common/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/common) (18개 파일) | 횡단 오류 계약·DB 장애·시계·입력·Job 테스트 | [`CaseInsensitiveEnumConverterTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/common/CaseInsensitiveEnumConverterTest.java)(2건), [`ClockBeanTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/common/ClockBeanTest.java)(4건), [`ClockConfigurationTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/common/ClockConfigurationTest.java)(3건 — 마이크로초 절삭), [`ClockUsageTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/common/ClockUsageTest.java)(1건 — 정적 검사: `ClockConfiguration` 외 시스템 시계 직접 호출 금지), [`DbErrorsTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/common/DbErrorsTest.java)(3건), [`DbFailureTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/common/DbFailureTest.java)(4건 — 전용 PG 컨테이너 pause/lock/statement/transaction timeout), [`DbTimeoutDefaultsTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/common/DbTimeoutDefaultsTest.java)(4건), [`ErrorContractTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/common/ErrorContractTest.java)(15건 — 404/405/415/406/500/`/error`), [`InputIntegrityTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/common/InputIntegrityTest.java)(12건 — NUL/제어문자 차단), [`MigrationJobTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/common/MigrationJobTest.java)(4건 — `migrate`/`await`/`k8s` 프로필), [`PagingLimitTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/common/PagingLimitTest.java)(3건 — OFFSET 10,000 상한), [`ParameterErrorTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/common/ParameterErrorTest.java)(6건), [`PgTrgmFailureAnalyzerTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/common/PgTrgmFailureAnalyzerTest.java)(4건), [`RequestBodyLimitTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/common/RequestBodyLimitTest.java)(5건 — 64KB/chunked/form), [`RequestBodyStrictnessTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/common/RequestBodyStrictnessTest.java)(6건 — 알 수 없는 필드 거부), [`SchedulerLockTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/common/SchedulerLockTest.java)(3건 — 모든 `@Scheduled` ShedLock 검증), [`SqlErrorLogPrivacyTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/common/SqlErrorLogPrivacyTest.java)(1건 — SQL Detail 비로깅), [`ValidationMessageTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/common/ValidationMessageTest.java)(2건 — 모든 Bean Validation 제약 한국어 문구 강제) | `ErrorContractTestController`, 소스 리플렉션, 전용 PG 컨테이너 | 오류 계약·DB 복원력·개인정보·한국어 문구 불변식 검증 |
| [`.../test/.../post/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/post) (13개 파일) | 게시글·좋아요·조회수·검색·동시성 테스트 | [`BoardSchemaTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/post/BoardSchemaTest.java)(5건), [`CategoryTagApiTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/post/CategoryTagApiTest.java)(3건), [`PostConcurrentModificationTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/post/PostConcurrentModificationTest.java)(4건 — 낙관적 잠금 409), [`PostLikeTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/post/PostLikeTest.java)(9건 — 멱등·동시 좋아요), [`PostLikeVisibilityLockTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/post/PostLikeVisibilityLockTest.java)(3건 — `FOR NO KEY UPDATE`), [`PostPopularSortTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/post/PostPopularSortTest.java)(3건), [`PostReadTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/post/PostReadTest.java)(10건), [`PostSearchSchemaTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/post/PostSearchSchemaTest.java)(6건 — `search_tsv`+`pg_trgm`), [`PostSearchTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/post/PostSearchTest.java)(8건 — 영어 FTS+한국어 부분일치+이스케이프), [`PostViewFailureTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/post/PostViewFailureTest.java)(1건 — 조회수 실패 시 상세 200 유지), [`PostViewTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/post/PostViewTest.java)(8건 — 30분 중복 제거·`VID` 쿠키), [`PostWriteTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/post/PostWriteTest.java)(17건 — CRUD·권한·태그), [`WriteRateLimitTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/post/WriteRateLimitTest.java)(5건 — 글/댓글 쓰기 한도) | `BoardFixtures`, `RowLock`, `Parallel`, `FailingInsert` | 게시판 도메인·동시성·검색 전수 검증 |
| [`.../test/.../retention/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/retention) (3개 파일) | 보존 정리·태그 경쟁 테스트 | [`RetentionCleanupTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/retention/RetentionCleanupTest.java)(13건 — 5개 테이블 정리·활성 family 보존·표별 오류 격리), [`RetentionPropertiesTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/retention/RetentionPropertiesTest.java)(1건), [`TagCleanupRaceTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/retention/TagCleanupRaceTest.java)(2건 — 미사용 태그 삭제 vs 동시 글 저장 경쟁) | `MutableClock`, `RowLock`, `FailingDelete` | 데이터 보존·경쟁 안전성 검증 |
| [`.../test/.../security/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/security) (11개 파일) | 보안 체인·매트릭스·운영 안전성 테스트 | [`AuthorizationTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/security/AuthorizationTest.java)(9건), [`BoardSecurityMatrixTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/security/BoardSecurityMatrixTest.java)(게시판 매트릭스), [`ClientIpResolverTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/security/ClientIpResolverTest.java)(6건), [`CorruptSessionTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/security/CorruptSessionTest.java)(3건 — 깨진 세션 401/익명), [`CsrfTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/security/CsrfTest.java)(7건), [`InteractionSecurityMatrixTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/security/InteractionSecurityMatrixTest.java)(댓글·좋아요 매트릭스), [`ProductionSafetyCheckTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/security/ProductionSafetyCheckTest.java)(16건 — 운영 fail-fast 전 항목), [`RoleFreshnessTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/security/RoleFreshnessTest.java)(4건 — DB 최신 역할 반영), [`SecurityChainTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/security/SecurityChainTest.java)(10건), [`SecurityMatrixTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/security/SecurityMatrixTest.java)(익명/세션/Bearer × 5행위 매트릭스), [`SessionLoginRecheckFilterTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/security/SessionLoginRecheckFilterTest.java)(4건) | `ProtectedResourceTestController`, `AuthFixtures` | 단일 체인·CSRF·소유권·운영 fail-fast 전수 검증 |
| [`.../test/.../sms/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/sms) (3개 파일) | SMS 발송·번호 정규화·타임아웃 테스트 | [`PhoneNumbersTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/sms/PhoneNumbersTest.java)(5건 — E.164·국제·지역 허용·마스킹), [`SmsClientTimeoutTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/sms/SmsClientTimeoutTest.java)(4건), [`SmsSenderTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/sms/SmsSenderTest.java)(11건 — `console`/`memory`/`aws` 선택) | `ApplicationContextRunner`, 로컬 지연 서버 | SMS 전략·타임아웃 검증 |
| [`.../test/.../support/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/support) (18개 파일) | 통합 테스트 공용 하네스·픽스처·장애 주입 | [`Api.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/support/Api.java)(비-리다이렉트 실포트 HTTP 클라이언트), [`AuthClient.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/support/AuthClient.java)(인증 HTTP 헬퍼), [`AuthFixtures.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/support/AuthFixtures.java)(계정/세션 직접 생성), [`BoardFixtures.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/support/BoardFixtures.java)(글/카테고리 SQL 픽스처), [`ErrorContractTestController.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/support/ErrorContractTestController.java)(`/test/**` 오류 테스트 전용 컨트롤러), [`FailingDelete.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/support/FailingDelete.java) · [`FailingInsert.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/support/FailingInsert.java)(특정 행 DELETE/INSERT만 실패시키는 PostgreSQL 임시 트리거), [`IntegrationTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/support/IntegrationTest.java)(공유 컨텍스트 메타 애너테이션), [`IntegrationTestSupportTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/support/IntegrationTestSupportTest.java)(베이스 검증), [`MutableClock.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/support/MutableClock.java)(오프셋 조절 가능 테스트 시계), [`OAuthFlow.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/support/OAuthFlow.java)(브라우저 OAuth 쿠키 흐름 드라이버), [`OAuthProviderStub.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/support/OAuthProviderStub.java)(542줄 WireMock 5종 IdP 스텁), [`Parallel.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/support/Parallel.java)(`CountDownLatch` 동시성 드라이버), [`PhoneClient.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/support/PhoneClient.java)(OTP HTTP 헬퍼), [`ProtectedResourceTestController.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/support/ProtectedResourceTestController.java)(소유권 매트릭스 전용 컨트롤러), [`RowLock.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/support/RowLock.java)(`pg_stat_activity` 기반 결정적 행 잠금 경쟁 조율기), [`TestFixturesConfiguration.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/support/TestFixturesConfiguration.java)(픽스처 빈 등록), [`UploadClient.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/support/UploadClient.java)(presign→MinIO PUT→confirm 드라이버) | 각 통합 테스트 클래스 | sleep 없는 결정적 HTTP·OAuth·동시성·DB 장애 테스트 환경 |
| [`.../test/.../tag/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/tag) · [`TagNamesTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/tag/TagNamesTest.java) | 태그 정규화 단위 테스트 | NFC·trim·공백 축약·소문자·30자 제한·빈 값 거부 검증 | 원시 태그 문자열 | 정규화 결과 및 400 예외 단언 |
| [`.../test/.../user/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/user) · [`AccountSchemaTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/user/AccountSchemaTest.java) | 통합 계정 스키마·JPA 테스트(5건) | `users`/`user_identities` 테이블·기본값·`(provider, subject)` 유니크 제약 검증 | Flyway DB + JPA 리포지토리 | 계정 스키마 정합성 확인 |


##### 1.3.8 프론트엔드 — Next.js 16 · React 19 · TypeScript · Vitest · Playwright (`frontend/`, 134개 파일 전수)

###### A. 루트 설정 · E2E 스택 (`frontend/` 루트 12개 + `e2e/` 3개 = 15개 파일)

| 경로 (디렉터리 / 말단 파일) | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`frontend/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend) | Next.js 16 + React 19 프론트엔드 워크스페이스 | `output: 'export'` 정적 사이트 빌드 및 로컬 개발(`/api` 프록시)·Vitest·Playwright 테스트 수행 | `src/**`, `e2e/**`, 설정 파일 | 정적 산출물(`out/`), 테스트·커버리지 리포트 |
| [`frontend/.gitignore`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/.gitignore) | 프론트 Git 무시 규칙 | `node_modules/`, `.next/`, `out/`, `coverage/`, `next-env.d.ts`, `tsconfig.tsbuildinfo`, `.scannerwork/`, `e2e/artifacts/` 제외 | Git 워킹 트리 | 추적 제외 경로 집합 |
| [`frontend/AGENTS.md`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/AGENTS.md) | Next.js 16 자동 생성 에이전트 규약 | `next dev`가 생성·유지하는 Next.js 16 변경 API 주의 지침 (`node_modules/next/dist/docs/` 참조 유도) | AI 코딩 에이전트 열람 | Next.js 16 버전별 호환 가이드 |
| [`frontend/components.json`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/components.json) | shadcn/ui 컴포넌트 레지스트리 설정 | `base-nova` 스타일, `rsc: true`, `tsx: true`, `src/app/globals.css` 및 `@/components`/`@/lib/utils` 경로 별칭 선언 | `shadcn` CLI | UI 컴포넌트 생성 경로·스타일 규칙 |
| [`frontend/eslint.config.mjs`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/eslint.config.mjs) | ESLint Flat Config | `eslint-config-next/core-web-vitals` + `eslint-config-next/typescript` 조합 및 빌드 산출물 전역 무시 | `npm run lint` | 정적 린트 위반 보고 |
| [`frontend/next.config.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/next.config.ts) | Next.js 빌드/개발 분기 설정 | `next build` 시 `output: 'export'` + `trailingSlash: true`(S3·CloudFront 서빙), `next dev` 시 `/api/*`를 로컬 백엔드로 `rewrites()` 프록시 | `NODE_ENV`, `BACKEND_URL` | Next.js 컴파일·라우팅·프록시 동작 |
| [`frontend/package.json`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/package.json) · [`package-lock.json`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/package-lock.json) | npm 패키지 매니페스트 · 잠금 파일 | 7개 스크립트(`dev`, `build`, `start`, `lint`, `test`, `test:watch`, `test:coverage`)와 Next 16.4.3·React 19·TanStack Query v5·Base UI·Vitest·MSW·Playwright 의존성 고정 | `npm ci` / `npm run <script>` | 결정적 `node_modules/` 및 실행 스크립트 |
| [`frontend/playwright.config.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/playwright.config.ts) | Playwright E2E 설정 | `scripts/e2e.sh`가 기동한 로컬 스택을 대상으로 단일 Chromium 프로젝트 직렬 실행·실패 시 아티팩트 저장 | `e2e/*.spec.ts`, `E2E_BASE_URL` | E2E 리포트 및 `e2e/artifacts/` |
| [`frontend/sonar-project.properties`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/sonar-project.properties) | SonarQube 프론트 분석 설정 | 프로젝트 키 `board-frontend`, `sonar.sources=src`, 테스트 패턴 `src/**/*.test.ts(x)` 및 `lcov` 경로 지정(토큰·URL은 환경변수 주입) | `make sonar-scan` (`deploy/sonar/scanner`) | SonarQube 품질 게이트 결과 |
| [`frontend/tsconfig.json`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/tsconfig.json) | TypeScript 컴파일러 설정 | `strict: true`, `noEmit: true`, `target: ES2017`, `@/*` → `./src/*` 경로 별칭 정의 | `tsc`, Next.js, Vitest | 타입 검사 결과 |
| [`frontend/vitest.config.mts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/vitest.config.mts) · [`vitest.setup.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/vitest.setup.ts) | Vitest 실행 설정 및 공통 셋업 | React 플러그인·`@` 별칭·jsdom·coverage 설정 + 테스트 전후 MSW 서버 생명주기·쿠키/`sessionStorage` 정리·Testing Library 대기 시간 구성 | `npm test`, `npm run test:coverage` | 단위/컴포넌트 테스트 결과 및 `coverage/lcov.info` |
| [`frontend/e2e/docker-compose.e2e.yml`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/e2e/docker-compose.e2e.yml) | E2E 전용 Compose 오버라이드 | 개발용 PostgreSQL·MinIO와 컨테이너명·볼륨·포트가 충돌하지 않도록 E2E 전용 스택 격리 정의 | `scripts/e2e.sh` | 격리된 E2E용 DB·스토리지 컨테이너 |
| [`frontend/e2e/helpers.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/e2e/helpers.ts) | Playwright E2E 공용 헬퍼 | API 가입·로그인·쿠키 세션 유지 호출, 콘솔 SMS 로그에서 OTP 코드 파싱, 최소 유효 PNG 바이트 생성 제공 | Playwright `APIRequestContext`, 백엔드 로그 | E2E 테스트 픽스처·OTP 코드·테스트 이미지 |
| [`frontend/e2e/smoke.spec.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/e2e/smoke.spec.ts) | 풀스택 통합 E2E 스모크 시나리오 | 실제 로컬 스택에서 가입·글쓰기(이미지 첨부)·검색·좋아요·댓글·타인 글 수정 403·관리자 정지 후 401/403·OTP 오답/성공·삭제 확인을 종단 검증 | 실행 중인 프론트+백엔드+PG+MinIO 스택 | Playwright PASS/FAIL 결과 |

###### B. App Router 화면 및 페이지 테스트 (`frontend/src/app/`, 46개 파일)

| 경로 (디렉터리 / 말단 파일) | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`frontend/src/app/layout.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/layout.tsx) · [`globals.css`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/globals.css) · [`favicon.ico`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/favicon.ico) | 루트 레이아웃 · 전역 스타일 · 파비콘 | `Providers` 아래 `SiteHeader`, `OfflineBanner`, `StepUpBanner`, `SessionExpiredBanner`를 모든 페이지 공통으로 배치하고 Tailwind v4·shadcn 테마 토큰 적용 | 하위 라우트 `children` | 공통 셸이 감싼 HTML 문서 |
| [`frontend/src/app/error.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/error.tsx) · [`global-error.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/global-error.tsx) · [`not-found.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/not-found.tsx) | 오류 경계(Route/Global) 및 404 정적 페이지 | 렌더 예외 시 원문 오류를 숨기고 한국어 안내+다시 시도(`reset`)를 제공(`global-error`는 자체 `html/body`); `not-found.tsx`는 `out/404.html`로 빌드되어 CloudFront Function이 미존재 경로에 응답 | 런타임 `Error` 또는 미존재 URL | 한국어 오류/404 화면 |
| [`frontend/src/app/page.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/page.tsx) · [`post-list-view.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/post-list-view.tsx) | 홈(`/`) 게시판 목록 라우트·본체 | 카테고리 탭·인기 태그·검색어(`q`)·정렬(`sort`)·페이지(`page`)·ADMIN 숨김 토글을 URL 쿼리와 양방향 동기화하고 범위 밖 `page`를 클램프 | URL 검색 파라미터, `GET /api/posts`·`/categories`·`/tags` | 필터링·페이징된 게시글 목록 UI |
| [`frontend/src/app/login/page.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/login/page.tsx) · [`login-view.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/login/login-view.tsx) | 로그인(`/login/`) 라우트·본체 | 이메일·비밀번호 탭, 휴대폰 OTP 탭, 소셜 5종 버튼과 `?error=` 한국어 안내 제공; 로그인 성공 시 `safeNext`로 검증된 `next` 경로로 이동 | `?next=`, `?error=`, 사용자 인증 입력 | 세션 수립 후 안전 리다이렉트 |
| [`frontend/src/app/signup/page.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/signup/page.tsx) · [`signup-view.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/signup/signup-view.tsx) | LOCAL 가입(`/signup/`) 라우트·본체 | 클라이언트 검증(`validateSignup`) 후 가입→자동 로그인→`replace` 이동 수행; 이중 제출 차단 및 자동 로그인 실패 시 `safeNext` 로그인 링크 표시 | 이메일·비밀번호·닉네임, `?next=` | 가입 완료·자동 로그인 또는 로그인 안내 |
| [`frontend/src/app/auth/callback/page.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/auth/callback/page.tsx) · [`callback-view.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/auth/callback/callback-view.tsx) | OAuth2/OIDC 콜백(`/auth/callback/`) 착지 화면 | `?status=ok`면 `me` 재조회 후 저장된 `next`로 복귀, `?error=` 또는 확인 실패 시 저장된 `next` 삭제 후 돌아가기 링크에 `safeNext` 실어 안내 | `?status=`, `?error=`, `sessionStorage` 저장 `next` | 로그인 완료 이동 또는 오류 안내 |
| [`frontend/src/app/account/page.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/account/page.tsx) · [`account-view.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/account/account-view.tsx) | 내 계정(`/account/`) 라우트·본체 | `RequireAuth` 아래 연결된 로그인 수단 조회·해제(마지막 수단 409 처리), 소셜/휴대폰 추가 연결, `?linked`/`?error` 알림 후 URL 정리, 제한 세션 step-up 해제 수행 | `GET/DELETE /api/me/identities`, `?linked`, `?error` | 계정·로그인 수단 관리 및 step-up 해제 UI |
| [`frontend/src/app/admin/page.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/admin/page.tsx) · [`admin-view.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/admin/admin-view.tsx) | 관리자(`/admin/`) 라우트·본체 | `RequireAdmin` 아래 사용자·글·카테고리·감사 로그 4개 탭을 URL `?tab=`과 동기화하고 활성 탭만 지연 마운트 | `?tab=`, ADMIN 세션 | 선택된 관리 탭 UI |
| [`frontend/src/app/posts/new/page.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/posts/new/page.tsx) | 글쓰기(`/posts/new/`) 라우트 | `RequireAuth` + `Suspense`로 신규 작성 모드의 `PostEditor` 래핑 | 로그인 세션 | 새 글 작성 편집기 |
| [`frontend/src/app/posts/edit/page.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/posts/edit/page.tsx) · [`post-edit-view.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/posts/edit/post-edit-view.tsx) | 글 수정(`/posts/edit/?id=`) 라우트·본체 | `GET /api/posts/{id}` 조회 후 `editable === true`일 때만 `PostEditor`를 열고, 세션 만료 뒤에도 열린 편집기와 입력을 유지 | `?id=`, `GET /api/posts/{id}` | 기존 글 수정 편집기 또는 권한 없음/404 안내 |
| [`frontend/src/app/posts/view/page.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/posts/view/page.tsx) · [`post-detail-view.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/posts/view/post-detail-view.tsx) | 글 상세(`/posts/view/?id=`) 라우트·본체 | 본문·첨부 이미지·태그·좋아요(낙관적 반영/롤백)·수정/삭제 버튼(`PostActions`)·댓글(`CommentSection`) 표시, 404 안내 및 재조회 실패 배너 제공 | `?id=`, `GET /api/posts/{id}` | 게시글 상세 및 상호작용 UI |
| `frontend/src/app/` 페이지·시나리오 테스트 (22개 파일) | 라우트·상태 전이·엣지 케이스 Vitest 스위트 | [`page.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/page.test.tsx)(홈 스모크), [`post-list.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/post-list.test.tsx) · [`post-list-edges.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/post-list-edges.test.tsx)(목록·클램프·OFFSET 상한), [`error-pages.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/error-pages.test.tsx)(오류 경계/404), [`refetch-error.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/refetch-error.test.tsx)(재조회 실패 배너), [`login/login.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/login/login.test.tsx), [`signup/signup.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/signup/signup.test.tsx) · [`signup-session.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/signup/signup-session.test.tsx), [`auth/callback/callback.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/auth/callback/callback.test.tsx), [`account/account.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/account/account.test.tsx), [`admin/admin.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/admin/admin.test.tsx) · [`admin-guard.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/admin/admin-guard.test.tsx) · [`admin-edges.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/admin/admin-edges.test.tsx), [`posts/post-editor.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/posts/post-editor.test.tsx) · [`post-prg.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/posts/post-prg.test.tsx) · [`editor-errors.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/posts/editor-errors.test.tsx) · [`editor-uploads.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/posts/editor-uploads.test.tsx) · [`leave-guard.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/posts/leave-guard.test.tsx) · [`mutation-timeout.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/posts/mutation-timeout.test.tsx) · [`session-draft.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/posts/session-draft.test.tsx), [`posts/view/post-detail.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/posts/view/post-detail.test.tsx) · [`post-permissions.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/posts/view/post-permissions.test.tsx) · [`like-rollback.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/posts/view/like-rollback.test.tsx) | MSW 핸들러, jsdom, Testing Library | 전 화면 기능·오류·세션·타임아웃 회귀 검증 |

###### C. 도메인 · 공용 · UI 컴포넌트 (`frontend/src/components/`, 41개 파일)

| 경로 (디렉터리 / 말단 파일) | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`frontend/src/components/providers.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/providers.tsx) | 전역 클라이언트 Provider | 마운트 시 `createQueryClient()`를 `useState`로 1회 생성해 `QueryClientProvider` 공급 | `children` | React Query 전역 컨텍스트 |
| [`frontend/src/components/site-header.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/site-header.tsx) | 상단 네비게이션 헤더 | 로그인 여부에 따라 로그인/가입 또는 닉네임·내 계정·관리자 링크·로그아웃 버튼 렌더링; `me` 5xx 오류 시 로그아웃으로 오인하지 않고 다시 시도 표시 | `useMe()`, 로그아웃 뮤테이션 | 전역 헤더 UI |
| [`frontend/src/components/guards.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/guards.tsx) | 접근 가드(`RequireAuth`, `RequireAdmin`) | 익명 접근 시 `next` 실어 로그인 유도, USER의 `/admin`은 403 안내; 로그인 상태였다가 세션 만료 시 열린 화면·입력을 유지하고 하단 재로그인 안내, 계정 전환 시 재마운트 | `useMe()`, 현재 경로, `children` | 인가된 화면 또는 로그인/403/재시도 UI |
| [`frontend/src/components/offline-banner.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/offline-banner.tsx) · [`session-expired-banner.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/session-expired-banner.tsx) · [`step-up-banner.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/step-up-banner.tsx) · [`step-up-notice.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/step-up-notice.tsx) | 전역 상태 배너 3종 + step-up 단일 안내 | 오프라인 감지(`onlineManager`), 로그인 후 401 만료 시 복귀 링크 제공, `me.stepUpRequired` 시 배너·403·작성 차단 모두 단일 `StepUpNotice` 컴포넌트로 통일 | 온라인 상태, 세션 만료 플래그, `me.stepUpRequired` | 상단/인라인 상태 안내 배너 |
| `frontend/src/components/auth/` (4개): [`form-error.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/auth/form-error.tsx), [`login-form.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/auth/login-form.tsx), [`phone-otp-form.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/auth/phone-otp-form.tsx), [`social-buttons.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/auth/social-buttons.tsx) | 인증 폼 컴포넌트 4종 | `role=alert` 오류 표시(`form-error`), LOCAL 이메일/비번 로그인(`login-form`), 휴대폰 OTP 발송·검증·유효시간/429 카운트다운·5회 오답 잠금(`phone-otp-form`), fetch 대신 페이지 이동 링크로 5종 OAuth 시작(`social-buttons`) | 사용자 입력, API 응답, `mode`(login/link) | 인증 요청 실행 및 `onLoggedIn`/리다이렉트 |
| `frontend/src/components/board/` (5개 + 테스트 1개): [`api-error-alert.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/board/api-error-alert.tsx), [`comment-section.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/board/comment-section.tsx), [`post-actions.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/board/post-actions.tsx), [`post-editor.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/board/post-editor.tsx), [`post-flags.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/board/post-flags.tsx), [`comment-session.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/board/comment-session.test.tsx) | 게시판 핵심 위젯 및 792줄 통합 편집기 | 오류 알림·재조회 배너(`api-error-alert`), 댓글 목록·작성·삭제·초안 보존(`comment-section`), `editable` 기반 수정/삭제(`post-actions`), 카테고리·태그·이미지 XHR 업로드·초안 자동 저장·PRG·이중 제출 차단·이탈 경고(`post-editor`), ADMIN용 삭제/숨김 배지(`post-flags`) | 게시글/댓글 데이터, 파일 선택, 사용자 편집 입력 | CRUD API 호출, S3 업로드, 초안 저장 |
| `frontend/src/components/admin/` (6개): [`actions-tab.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/admin/actions-tab.tsx), [`categories-tab.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/admin/categories-tab.tsx), [`confirm-dialog.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/admin/confirm-dialog.tsx), [`pager.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/admin/pager.tsx), [`posts-tab.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/admin/posts-tab.tsx), [`users-tab.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/admin/users-tab.tsx) | 관리자 콘솔 4탭 + 확인 창 + 페이저 | 감사 로그 조회(`actions-tab`), 카테고리 생성·최소 PATCH·삭제(`categories-tab`), 사유 입력 접근성 `alertdialog`(`confirm-dialog`), OFFSET 상한 클램프 페이저(`pager`), 글 숨김/복구(`posts-tab`), 사용자 검색·정지/해제·세션 종료 실패 경고 재시도(`users-tab`) | `/api/admin/**` 응답, 관리자 액션 | 관리 상태 변경 및 관련 쿼리 무효화 |
| `frontend/src/components/ui/` (10개): [`alert-dialog.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/ui/alert-dialog.tsx), [`alert.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/ui/alert.tsx), [`badge.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/ui/badge.tsx), [`button.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/ui/button.tsx), [`card.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/ui/card.tsx), [`input.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/ui/input.tsx), [`label.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/ui/label.tsx), [`separator.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/ui/separator.tsx), [`tabs.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/ui/tabs.tsx), [`textarea.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/ui/textarea.tsx) | Base UI + CVA 기반 shadcn 디자인 프리미티브 | `@base-ui/react` 프리미티브와 Tailwind `cn`·`cva` 변형 props를 조합해 접근성 있는 UI 원자 컴포넌트 제공 | `variant`, `size`, DOM/ARIA props | 스타일·접근성이 통일된 React 요소 |
| `frontend/src/components/` 횡단 컴포넌트 테스트 (8개): [`a11y-roles.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/a11y-roles.test.tsx), [`account-switch.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/account-switch.test.tsx), [`auth-shell.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/auth-shell.test.tsx), [`logout.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/logout.test.tsx), [`me-error.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/me-error.test.tsx), [`offline.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/offline.test.tsx), [`session-expiry.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/session-expiry.test.tsx), [`step-up.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/step-up.test.tsx) | 인증 셸·세션·오프라인·접근성 테스트 | `role=alert`/`status`/`aria-describedby`, 같은 탭 계정 전환 시 캐시·초안 리셋, 로그아웃 500 시 상태 보존, `me` 5xx 오류, 오프라인 뮤테이션 즉시 실패, 401 세션 만료 감지, step-up 사전 차단 검증 | MSW 서버, 가짜 타이머 | 횡단 UX 불변식 회귀 검증 |

###### D. 커스텀 훅 · 라이브러리 · 테스트 대역 (`src/hooks/` 5개 + `src/lib/` 22개 + `src/next-config.test.ts` 1개 + `src/test/` 4개 = 32개 파일)

| 경로 (디렉터리 / 말단 파일) | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`frontend/src/hooks/use-countdown.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/hooks/use-countdown.ts) | 초 단위 카운트다운 훅 | 마감 시각 기준 남은 초 계산 및 `m:ss` 포맷 문자열 생성 (OTP 유효시간·429 대기 표시) | 목표 타임스탬프(ms) | `{ remainingSeconds, formatted }` |
| [`frontend/src/hooks/use-current-path.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/hooks/use-current-path.ts) | 현재 경로+쿼리 조합 훅 | 로그인 복귀 `?next=` 생성을 위해 `pathname + search` 문자열 반환 | Next.js `usePathname`·`useSearchParams` | 상대 경로 문자열 |
| [`frontend/src/hooks/use-draft-autosave.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/hooks/use-draft-autosave.ts) · [`use-draft-autosave.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/hooks/use-draft-autosave.test.tsx) | 초안 자동 저장 훅 + 테스트 | 입력 변경 시 디바운스로 `sessionStorage` 저장, 언마운트·`pagehide` 즉시 flush, 비면 삭제, 로그아웃/계정 전환 시 저장 차단 | 초안 키, 사용자 ID, 편집 상태 | `sessionStorage` 초안 동기화 및 `discard()` |
| [`frontend/src/hooks/use-leave-guard.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/hooks/use-leave-guard.ts) | 페이지 이탈 경고 훅 | 편집·업로드·저장 중 `beforeunload` 이벤트와 앱 내 `<a>` 클릭을 가로채 확인 다이얼로그로 보호 | `active` boolean | 이탈 방지 이벤트 리스너 |
| [`frontend/src/lib/api.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/lib/api.ts) · [`api.test.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/lib/api.test.ts) | 핵심 백엔드 `fetch` 래퍼 + 테스트 | `credentials: 'include'`, `XSRF-TOKEN` 쿠키→`X-XSRF-TOKEN` 헤더 주입 및 403 CSRF 재시도, 35초 쓰기 타임아웃, 비-JSON 2xx 및 HTTP 오류를 구조화된 `ApiError`로 변환 | 경로, method/body/options | 파싱된 JSON 응답 또는 `ApiError` 예외 |
| [`frontend/src/lib/auth.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/lib/auth.ts) · [`auth.test.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/lib/auth.test.ts) | 인증 상태 훅 및 `safeNext` 방어 + 테스트 | `useMe`, 로그인/로그아웃 캐시 리셋, 만료 뒤 마지막 사용자 기억, 동일 오리진 경로만 허용(역슬래시·제어문자·인코딩 우회 차단)하는 `safeNext()` 제공 | `/api/auth/me`, `?next=` 문자열 | 인증 상태·안전 리다이렉트 경로 |
| [`frontend/src/lib/query.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/lib/query.ts) | React Query 키 팩토리 및 `QueryClient` | 전체 쿼리 키 네임스페이스 정의, 401 세션 만료 전역 감지, 재시도 정책 및 오프라인 뮤테이션 즉시 실패 정책 구성 | `ApiError`, 온라인 상태 | 구성된 `QueryClient` 인스턴스 |
| [`frontend/src/lib/board.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/lib/board.ts) · [`admin.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/lib/admin.ts) · [`identities.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/lib/identities.ts) · [`providers.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/lib/providers.ts) | 도메인 API 타입·React Query 훅 4종 | 게시글·좋아요(낙관적 업데이트/롤백)·댓글 훅(`board.ts`), 관리자 사용자·글·카테고리(최소 PATCH)·감사 로그 훅(`admin.ts`), 로그인 수단 목록/해제 훅(`identities.ts`), OAuth 제공자 5종 메타·URL 빌더(`providers.ts`) | API 요청 파라미터 | 타입 안전 React Query/Mutation 훅 |
| [`frontend/src/lib/board-query.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/lib/board-query.ts) · [`board-query.test.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/lib/board-query.test.ts) | URL ↔ 필터 ↔ API 쿼리 변환기 + 테스트 | 정렬/페이지 기본값 보정, 검색어 2~100 코드포인트·NBSP 정규화, OFFSET 10,000 상한 페이지 클램프 왕복 변환 | `URLSearchParams` 또는 필터 객체 | 정규화된 쿼리 객체·URL 쿼리 문자열 |
| [`frontend/src/lib/board-validation.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/lib/board-validation.ts) · [`validation.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/lib/validation.ts) · [`tags.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/lib/tags.ts) · [`tags.test.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/lib/tags.test.ts) | 백엔드 미러 입력 검증·태그 정규화 | 백엔드 Bean Validation·`PasswordPolicy`(72바이트)·`TagNames.normalize`(NFC·소문자·30자·최대 5개·중복 병합) 규칙을 클라이언트에서 사전 검증 | 폼 입력 문자열·태그 배열 | 필드별 한국어 오류 또는 정규화 태그 목록 |
| [`frontend/src/lib/drafts.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/lib/drafts.ts) · [`drafts.test.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/lib/drafts.test.ts) | 사용자별 `sessionStorage` 초안 저장소 + 테스트 | 화면·글별 키 관리, 소유자 ID 대조 복원, 개수/용량 상한·QuotaExceeded 방어, 사용자 전환/로그아웃 일괄 삭제 | 사용자 ID, 키, 초안 JSON | 보존/복원된 초안 데이터 |
| [`frontend/src/lib/errors.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/lib/errors.ts) · [`errors.test.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/lib/errors.test.ts) | 오류 코드 → 한국어 문장 매핑 + 테스트 | 문서화된 모든 백엔드·OAuth 오류 코드와 HTTP 상태 범위를 원문/내부 코드 비노출 한국어 안내로 변환 | `ApiError`, `?error=` 코드 | 화면 표시용 한국어 오류 문장 |
| [`frontend/src/lib/uploads.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/lib/uploads.ts) · [`uploads.test.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/lib/uploads.test.ts) | 3단계 이미지 업로드 클라이언트 + 테스트 | MIME/크기 선검증 → `presign` → `XMLHttpRequest` 직접 S3/MinIO PUT(진행률·30초 정체·5분 상한·취소·412) → `confirm`(일시 오류 시 confirm만 재시도) | `File`, `AbortSignal`, 진행 콜백 | 확정된 `attachmentId`·메타데이터 |
| [`frontend/src/lib/utils.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/lib/utils.ts) | Tailwind 클래스 병합 유틸 | `clsx` + `tailwind-merge` 기반 `cn()` 함수 재수출 | 클래스명 인자 목록 | 충돌 제거된 className 문자열 |
| [`frontend/src/next-config.test.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/next-config.test.ts) | `next.config.ts` 단위 테스트 | dev 환경 `/api` 프록시 `rewrites`와 prod 빌드 `output: 'export'` 유지 검증 | `next.config.ts` 함수 | 설정 불변식 PASS/FAIL |
| `frontend/src/test/` (4개): [`board.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/test/board.ts), [`server.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/test/server.ts), [`utils.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/test/utils.tsx), [`xhr.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/test/xhr.ts) | Vitest 공용 MSW·렌더·XHR 테스트 하네스 | 게시판 픽스처/MSW 핸들러(`board.ts`), 공용 MSW 서버·CSRF/오류 헬퍼(`server.ts`), React Query·`next/navigation` 렌더 래퍼(`utils.tsx`), 진행률/중단 제어 가능 가짜 `XMLHttpRequest`(`xhr.ts`) | 각 `*.test.ts(x)` 스위트 | 격리된 결정적 프론트 테스트 환경 |

##### 1.3.9 백로그 · 의사결정 · 아키텍처 문서 (`backlog/`, 95개 파일 전수)

| 경로 (디렉터리 / 말단 파일) | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`backlog/config.yml`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backlog/config.yml) · [`work-order.md`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backlog/work-order.md) | Backlog.md 설정 및 위상정렬 작업 순서표 | 프로젝트 `board-app` 설정 및 `work_order.py`가 의존성 그래프로 산출한 미완료 태스크 실행 단계(Stage 1: `TASK-66`, `TASK-69` → Stage 2: `TASK-36`…) 기록 | `backlog/tasks/*.md` 의존관계 | 결정적 작업 순서표 (`work-order-hash` 검증) |
| [`backlog/decisions/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backlog/decisions) (`decision-1` ~ `decision-11`, 11개 전수) | 핵심 아키텍처 결정 기록(ADR) | `decision-1`(EC2+Compose), `decision-2`(컨테이너 PG+EBS+DLM), `decision-3`(CloudFront 단일 오리진), `decision-4`(통합 계정 1:N `user_identities`), `decision-5`(Bearer 헤더 세션/JWT 분기), `decision-6`(Cognito=OIDC 공급자), `decision-7`(휴대폰 OTP 비밀번호리스 로그인), `decision-8`(로그인 후 명시적 연결·자동 병합 금지), `decision-9`(Route53/ACM 토글), `decision-10`(Next static export+쿼리 라우팅), `decision-11`(실배포 관리형 미사용·단일 스팟 k3s 노드로 전환) | 설계 선택지·제약 조건 | 승인된 아키텍처 불변식 문서 |
| [`backlog/docs/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backlog/docs) (4개 전수) | 계획·감사·전환 기준 문서 | [`doc-1-architecture-plan.md`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backlog/docs/doc-1-architecture-plan.md)(전체 초기 아키텍처 계획), [`doc-2 - 예외-상황-전수-목록.md`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backlog/docs/doc-2%20-%20%EC%98%88%EC%99%B8-%EC%83%81%ED%99%A9-%EC%A0%84%EC%88%98-%EB%AA%A9%EB%A1%9D.md)(3개 감사 에이전트 예외 전수), [`doc-3 - 보안-현황-조사-2026-10-24.md`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backlog/docs/doc-3%20-%20%EB%B3%B4%EC%95%88-%ED%98%84%ED%99%A9-%EC%A1%B0%EC%82%AC-2026-10-24.md)(플랫폼 전환 전 보안 감사), [`doc-4 - 플랫폼-전환-결정-기록-2026-10-24.md`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backlog/docs/doc-4%20-%20%ED%94%8C%EB%9E%AB%ED%8F%BC-%EC%A0%84%ED%99%98-%EA%B2%B0%EC%A0%95-%EA%B8%B0%EB%A1%9D-2026-10-24.md)(단일 k3s 전환 근거) | 코드 감사·운영 제약 | 후속 태스크 분할 근거 문서 |
| [`backlog/drafts/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backlog/drafts) (1개) · [`archive/drafts/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backlog/archive/drafts) (8개) · [`archive/tasks/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backlog/archive/tasks) (1개) | 미승격 초안 및 보관된 초안/태스크 | 활성 초안 `draft-23`(시각 응답 정책), 보관 초안 `draft-17`~`22`(레거시 AWS 운영 6건)·`draft-24` 2건(npm audit 및 `_vm.sh UseKeychain` → `TASK-69` 흡수), 보관 태스크 `task-59`(장애 주입 연습) | 개선 아이디어·마찰 제보 | 승격 대기 또는 아카이브 이력 |
| [`backlog/tasks/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backlog/tasks) (`task-1`~`task-69` 중 68개 전수) | 전체 기능·플랫폼·보안·운영 태스크 카드 | **Done 39건**(`TASK-1`~`35` 앱/인증/게시판/관리자/Terraform/CI/로컬 도구 + `TASK-64` Rocky VM + `TASK-65` `infra/platform` + `TASK-67` SonarQube + `TASK-69` VM 신원검증), **In Progress 2건**(`TASK-66` Infracost, `TASK-68` `source-header` 적용), **To Do 27건**(`TASK-36`~`58`, `TASK-60`~`63`: VM k3s·Next 서버 분리·보안 하드닝·GitOps/Argo·Prometheus·카나리/섀도우·Kafka/gRPC/GraphQL/WS/MQTT·eBPF 관측·검진센터·운영 SLO) | `backlog` CLI · 애자일 훅 | 1:1 태스크 추적성 및 완료 증적 |

#### 1.4 연결된 CLI · `Makefile` 및 특이사항
- **단일 실행 진입점**: 루트 [`Makefile`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/Makefile) 30개 타깃이 테스트·VM·k3d·SonarQube·Infracost·다이어그램·AWS 배포 전체를 조율하며, macOS에서는 컨테이너 기반 작업을 `scripts/vm.sh`를 통해 UTM Rocky 9.8 VM으로 자동 프록시합니다(상세 사용법은 [`06-cli-tools-reference.md` §B-3](./maps/06-cli-tools-reference.md) 참조).
- **특이사항**:
  1. `infra/main`(레거시 EC2+CloudFront+S3)과 `infra/platform`(신규 `decision-11` 단일 스팟 k3s 노드)이 공존하며, 신규 플랫폼 전환(`TASK-36`~`52`)이 백로그 대기 중입니다.
  2. 현재 브랜치 `task/TASK-68`에서 전 저장소 `source-header` 프론트매터 적용이 완료 단계이며, `TASK-66`(Infracost)도 진행 중입니다.

---

### 2. `upkeep` (Private 운영 · 유지보수 허브)

#### 2.1 개요
- **경로 (Read-Only)**: [`~/githubs/upkeep`](file:///Users/coralstay/githubs/upkeep)
- **Git 상태**: `task/TASK-8` (`9b1f6ac`, `2026-11-22`), **Private 전용(공개 금지)**.
- **핵심 역할**: `~/githubs` 전 저장소의 신원·Secure Enclave SSH 서명 키·보관 조직(`coralstay-archive`) 이전·`.git` 재초기화·보안 기준선·운영 런북·도구 마찰(`friction`) 백로그를 중앙 관리합니다. 외부 상태를 변경하는 스크립트는 에이전트가 아니라 **사용자가 별도 터미널에서 직접 실행**하며, 민감 정규식은 미추적 파일 `local/patterns.sh`에 격리합니다.

#### 2.2 전체 디렉터리 트리 (12개 디렉터리 · 52개 말단 파일 전수)

```text
upkeep/
├── .claude-code-agile-hooks.json             # scripts/** → tests/test_* TDD 및 humanSigners=["human"] 설정
├── .gitignore                                # /local/, Python/pytest/ruff 캐시, .DS_Store 제외
├── .mailmap                                  # 전역 mailmap 호환 빈 파일(옛 항목 백업 위치 안내)
├── .source-header.json                       # scripts/**·runbooks/** 헤더 검사 규칙
├── LICENSE                                   # GNU AGPL-3.0-only 라이선스 전문
├── README.md                                 # Private 운영 저장소 목적·구성·수동 검증·friction 규칙 안내
├── backlog/
│   ├── archive/
│   │   └── drafts/
│   │       └── draft-7 - 훅이-명령의-대상-저장소가-아니라-세션-작업-폴더를-기준으로-판정한다.md
│   ├── config.yml                            # project_name: "upkeep", friction 라벨, auto_open_browser: false
│   ├── drafts/                               # 운영·도구 마찰 기록 17건 (draft-1~6, 8~18)
│   │   ├── draft-1 - ebpf-wire-to-code-tracer·handcrafted-python-정리와-재초기화Antigravity-작업-끝난-뒤.md
│   │   ├── draft-2 - 옮긴-저장소의-옛-주소가-보관본으로-자동-연결돼-gh-repo-view가-성공한다.md
│   │   ├── draft-3 - bash-3.2에서-var-바로-뒤의-한글이-변수-이름으로-읽혀-unbound-variable.md
│   │   ├── draft-4 - push-실패를-끝남으로-오판-—-스크립트는-원격-상태로-결과를-확인해야-한다.md
│   │   ├── draft-5 - rm-rf-.git-하면-.git-info-exclude로컬-전용-제외-목록가-사라진다.md
│   │   ├── draft-6 - Antigravity가-commit.gpgsign을-우회해-서명-없이-커밋한다.md
│   │   ├── draft-8 - 운영-카드테스트-없음를-Done으로-옮길-수-없다.md
│   │   ├── draft-9 - 지금-브랜치의-카드가-아니면-Done-게이트를-건너뛴다.md
│   │   ├── draft-10 - 사람-서명-판정에-쓰는-설정allowed_signers·humanSigners·allowedSignersFile이-보호되지-않는다.md
│   │   ├── draft-11 - 설치본과-저장소-훅-파일이-어긋나-있다.md
│   │   ├── draft-12 - backlog-draft-create에-ac가-없고-저장소-사이에-카드를-옮길-수-없다.md
│   │   ├── draft-13 - 테스트가-날짜와-전역-git-설정에-의존해-간헐-실패한다.md
│   │   ├── draft-14 - toy-project-_vm.sh가-VM-접속-설정을-다시-만들며-UseKeychain을-빼고-새-키를-암호-없이-만든다.md
│   │   ├── draft-15 - ~-.claude-설정-변경과-외부-작업은-유저만-할-수-있다의도된-마찰.md
│   │   ├── draft-16 - 훅-안내대로-설치본-work_order.py를-실행하면-config_guard가-막는다.md
│   │   ├── draft-17 - Secretive-에이전트의-쇼트-리드로-서명이-communication-with-agent-failed로-실패한다.md
│   │   └── draft-18 - private-저장소에-main-보호가-없고-에이전트가-사람과-같은-gh-토큰-·-SSH-키를-쓴다.md
│   ├── tasks/                                # 운영 태스크 8건 (To Do 6: TASK-1~6, Done 2: TASK-7~8)
│   │   ├── task-1 - 중앙-점검-워크플로-모든-public-저장소의-main-protect-규칙-자동-적용·복구.md
│   │   ├── task-2 - 공개-전-민감정보-정리-Drive-ID·책-데이터·로컬-VM-정보·실명·옛-이메일.md
│   │   ├── task-3 - 신원·키·계정-보안-재설계-사람-키Secure-Enclave·AI-키Claude·Antigravity·이메일-비공개.md
│   │   ├── task-4 - 기존-이력-보관과-전-저장소-재초기화-coralstay-archive-이전-로컬-mirror-새-첫-커밋.md
│   │   ├── task-5 - 보안-기준선-점검으로-확장-비밀값-스캔·push-보호·Dependabot·Actions-권한·SECURITY.md.md
│   │   ├── task-6 - 저장소별-공개-전환-재검사·기준선-확인-후-하나씩.md
│   │   ├── task-7 - ~-.claude-CLAUDE.md-를-claude-config-에-기록으로-남기고-지운다.md
│   │   └── task-8 - 미병합-브랜치-task-TASK-1운영-카드-TASK-1~6·runbooks·draft-18장-병합과-카드-상태-정리.md
│   └── work-order.md                         # work_order.py 자동 생성 실행 순서표
├── claude-config/
│   ├── CLAUDE.md-2026-11-21.md               # 삭제 직전 ~/.claude/CLAUDE.md 바이트 동일 아카이브
│   └── README.md                             # 기록 상태·3개 절 요약·재적용 안내
├── local/                                    # .gitignore 대상 (커밋 금지)
│   └── patterns.sh                           # [민감 내용 비노출] reinit*.sh용 민감 패턴 정규식 변수 정의
├── runbooks/
│   ├── README.md                             # 반복 운영 절차 목차(재초기화·보관 이전)
│   └── secretive-short-read/
│       ├── NOTES.md                          # 소켓·프레이밍·Secretive 쇼트 리드 원인 분석 노트
│       ├── README.md                         # 결함 요약·근거 커밋(54e0d00)·대조 실험 결과
│       ├── framing_demo.c                    # buggy_serve(1 read=1 msg) vs fixed_serve(재조립) C 데모
│       ├── issue-577-comment.md              # upstream maxgoedjen/secretive#577 보고용 영문 코멘트 초안
│       └── secretive_short_read_repro.py     # 경량 순수 Python 쇼트 리드 재현기
├── scripts/
│   ├── archive-transfer.sh                   # coralstay-archive 조직 이전 + Archived + 전후 비교
│   ├── identity/
│   │   ├── apply-identity.sh                 # GitHub SSH 키 4종·allowed_signers·ssh/git 전역 서명 적용
│   │   ├── migrate-ai-keys.sh                # AI 서명 키 2종 Secretive 이전·유효기간 부여·~/.zshrc 갱신
│   │   ├── protect-vm-key.sh                 # VM 접속 키 암호 설정 + macOS UseKeychain 연동
│   │   └── zshrc.snippet                     # SSH_AUTH_SOCK(Secretive) + agy() AI 서명 래퍼 조각
│   ├── reinit-preview.sh                     # 읽기 전용 첫 커밋 대상 추출·민감패턴·gitleaks·용량 사전 감사
│   └── reinit.sh                             # 6중 안전 가드 통과 시 .git 재초기화·사람 서명 첫 커밋·Private push
└── tests/
    ├── test_backlog_cleanup.py               # TASK-8 브랜치 병합·카드 상태·수동검증 대기 불변식 검증
    └── test_claude_config.py                 # TASK-7 claude-config 아카이브 SHA-256 일치·README 검증
```

#### 2.3 디렉터리 및 말단 파일별 역할 · 동작 · 입력 · 출력 맵 (52개 파일 전수)

##### A. 루트 설정 · 아카이브 · 로컬 민감 설정 · 테스트 (11개 파일)

| 경로 (말단 파일) | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`.claude-code-agile-hooks.json`](file:///Users/coralstay/githubs/upkeep/.claude-code-agile-hooks.json) | 애자일 훅 프로젝트 설정 | `scripts/**` 변경 시 `tests/test_*` 테스트 선행 강제 및 `humanSigners: ["human"]` 사람 서명 검증 규칙 지정 | `claude-code-agile-hooks` 훅 | TDD·`Manual-Verified` 게이트 적용 범위 |
| [`.gitignore`](file:///Users/coralstay/githubs/upkeep/.gitignore) | Git 추적 제외 규칙 | `/local/`(민감 패턴·키 목록), Python/pytest/ruff 캐시, `.DS_Store` 커밋 차단 | Git 워킹 트리 | 민감 파일 유출 방지 |
| [`.mailmap`](file:///Users/coralstay/githubs/upkeep/.mailmap) | 전역 mailmap 자리표시 | 2026-11-06 새 출발 이후 옛 신원 이력이 없어 비워 두고 백업 경로만 주석 기록 | `git log`/`shortlog` | 매핑 없음 |
| [`.source-header.json`](file:///Users/coralstay/githubs/upkeep/.source-header.json) | 소스 헤더 검사 설정 | `scripts/**`·`runbooks/**` 포함, 문서(`README.md`/`NOTES.md`/`issue-577-comment.md`), `backlog/**`, `zshrc.snippet` 제외 | `source-header` CLI | 헤더 검사 대상 필터 |
| [`LICENSE`](file:///Users/coralstay/githubs/upkeep/LICENSE) · [`README.md`](file:///Users/coralstay/githubs/upkeep/README.md) | 라이선스 및 저장소 운영 헌장 | GNU AGPL-3.0-only 전문 및 Private 전용 원칙, 디렉터리 구성, `[수동 검증]`/`Manual-Verified` 규칙, `friction` 드래프트 기록 규칙 문서화 | 운영자·에이전트 열람 | 운영 절차 기준서 |
| [`claude-config/CLAUDE.md-2026-11-21.md`](file:///Users/coralstay/githubs/upkeep/claude-config/CLAUDE.md-2026-11-21.md) · [`claude-config/README.md`](file:///Users/coralstay/githubs/upkeep/claude-config/README.md) | 과거 `~/.claude/CLAUDE.md` 아카이브 및 안내 | 2026-11-21 삭제 직전 전역 Claude 지침 전문을 바이트 동일하게 보존(비활성 상태)하고 3개 절 구성·재적용 방법 설명 | `TASK-7` 아카이브, `test_claude_config.py` | 과거 전역 프롬프트 이력 보존 |
| [`local/patterns.sh`](file:///Users/coralstay/githubs/upkeep/local/patterns.sh) *(미추적, 내용 비노출)* | 로컬 민감 패턴 정규식 모듈 | `reinit-preview.sh`와 `reinit.sh`가 `source`하여 사용하는 민감 문자열 탐지 정규식 변수(`PAT_PREVIEW`, `PAT_REINIT`) 정의 *(보안상 패턴 본문 미기재)* | `reinit*.sh` 내부 로드 | 셸 정규식 패턴 환경변수 |
| [`tests/test_backlog_cleanup.py`](file:///Users/coralstay/githubs/upkeep/tests/test_backlog_cleanup.py) | `TASK-8` 병합·카드 정리 검증 테스트 | `task/TASK-1`·`origin/main` 조상 관계, 양쪽 파일 존재, 수동 검증 대기 카드(`TASK-2·3·4`) 미완료 유지 여부 검증 | `git rev-list`, `backlog/**`, `runbooks/**` | pytest PASS/FAIL |
| [`tests/test_claude_config.py`](file:///Users/coralstay/githubs/upkeep/tests/test_claude_config.py) | `TASK-7` 아카이브 무결성 테스트 | `claude-config/CLAUDE.md-2026-11-21.md`의 SHA-256을 고정 해시와 대조하고 `README.md` 필수 안내 포함 여부 검증 | `claude-config/*`, 기대 SHA-256 | pytest PASS/FAIL |

##### B. 운영 스크립트 (`scripts/`, 7개 파일) & 런북 (`runbooks/`, 6개 파일)

| 경로 (말단 파일) | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`scripts/reinit-preview.sh`](file:///Users/coralstay/githubs/upkeep/scripts/reinit-preview.sh) | 읽기 전용 재초기화 사전 감사기 | `~/githubs` 전 저장소 첫 커밋 대상 파일(`.gitignore` 제외)을 추출해 민감 패턴(`local/patterns.sh`), `gitleaks dir`, >1MB 파일, 제3자 흔적, `doctree` Drive ID 유출 검사 | `[out_dir]`, `local/patterns.sh` | `<out>/<repo>.{files,findings}` 및 요약표 (종료 `0`/`1`) |
| [`scripts/reinit.sh`](file:///Users/coralstay/githubs/upkeep/scripts/reinit.sh) | 6중 가드 저장소 재초기화 실행기 | 로컬 mirror·`coralstay-archive` Archived·미리보기 파일 수 일치·민감 패턴 0건·사람 서명 키·비-AI 환경 6중 검증 후 `.git` 삭제→Touch ID 사람 서명 첫 커밋→Private 생성·push·메타 복원(멱등) | `[로컬경로]`(생략 시 17개 목록), `local/patterns.sh`, 백업 baseline | 새 `coralstay/<repo>` Private push + `verified=true` 확인 |
| [`scripts/archive-transfer.sh`](file:///Users/coralstay/githubs/upkeep/scripts/archive-transfer.sh) | 보관 조직 이전·아카이브 스크립트 | `archive-baseline.tsv` 목록의 저장소를 `coralstay-archive`로 `gh api .../transfer` 이전 + `Archived` 전환 후 PR/이슈/릴리스 수 전후 비교(멱등) | `~/githubs-backup/.../archive-baseline.tsv`, `gh` | 이전/Archived 상태 및 무결성 대조표 |
| [`scripts/identity/apply-identity.sh`](file:///Users/coralstay/githubs/upkeep/scripts/identity/apply-identity.sh) | 신원·키·전역 Git 서명 일괄 적용기 | GitHub 인증/서명 SSH 키 4종 등록, `~/.ssh/allowed_signers`(`human`/`ai-claude-code`/`ai-antigravity`), `~/.ssh/config` Secretive 설정, `git config --global` 서명·noreply 적용(백업 1회, 멱등) | `~/.ssh/*.pub` 4종, `gh` CLI | 갱신된 SSH/Git 전역 설정 및 `ssh -T git@github.com` 검증 |
| [`scripts/identity/migrate-ai-keys.sh`](file:///Users/coralstay/githubs/upkeep/scripts/identity/migrate-ai-keys.sh) | AI 서명 키 Secretive 이전기 | AI 서명 키 2종을 파일 키에서 Secure Enclave(Secretive)로 이전하고 `allowed_signers` 유효기간(사람 1년/AI 6개월) 설정 및 `~/.zshrc` `agy()` 키 경로 갱신 | Secretive 내 AI 키 2종 | 공개키 추출·GitHub 등록·`allowed_signers`/`~/.zshrc` 갱신 |
| [`scripts/identity/protect-vm-key.sh`](file:///Users/coralstay/githubs/upkeep/scripts/identity/protect-vm-key.sh) | VM SSH 키 암호화·키체인 연동기 | `~/.ssh/rocky-dev_ed25519`에 `ssh-keygen -p` 암호 설정 후 `~/.ssh/config.d/{rocky-dev,ebpf-tracer-v2.0.0}`에 `UseKeychain yes` 추가(멱등) | `~/.ssh/rocky-dev_ed25519`, SSH config.d | 암호화된 VM 키 + 키체인 자동 해제 설정 |
| [`scripts/identity/zshrc.snippet`](file:///Users/coralstay/githubs/upkeep/scripts/identity/zshrc.snippet) | 셸 신원·Antigravity 서명 조각 | Secretive `SSH_AUTH_SOCK` export 및 `agy()` 래퍼(`AI_AGENT="antigravity_agy"`, `GIT_CONFIG_*` AI 서명키·모델 주입) 정의 | `~/.zshrc`에 수동 반영 | Antigravity 커밋의 AI 서명·트레일러 자동 귀속 |
| [`runbooks/README.md`](file:///Users/coralstay/githubs/upkeep/runbooks/README.md) | 운영 런북 인덱스 | 저장소 재초기화(`reinit-preview`→`reinit`)와 보관 조직 이전(`archive-transfer`) 표준 절차 요약 | 운영자 열람 | 반복 운영 런북 진입점 |
| [`runbooks/secretive-short-read/README.md`](file:///Users/coralstay/githubs/upkeep/runbooks/secretive-short-read/README.md) · [`NOTES.md`](file:///Users/coralstay/githubs/upkeep/runbooks/secretive-short-read/NOTES.md) · [`issue-577-comment.md`](file:///Users/coralstay/githubs/upkeep/runbooks/secretive-short-read/issue-577-comment.md) | Secretive 4.0.0 쇼트 리드 런북·노트·이슈 초안 | `agile-hooks` 병렬 pytest 중 발생한 `communication with agent failed` 원인을 `SocketController.swift` `availableData` 단일 읽기(커밋 `54e0d00`)로 규명하고 upstream `#577` 보고 초안 정리 | Secretive·OpenSSH 소스, 실험 결과 | 결함 분석 기록 및 이슈 코멘트 초안 |
| [`runbooks/secretive-short-read/framing_demo.c`](file:///Users/coralstay/githubs/upkeep/runbooks/secretive-short-read/framing_demo.c) | SSH 에이전트 프레이밍 C 비교 데모 | `AF_UNIX SOCK_STREAM`에서 `buggy_serve()`(1 `read` = 1 메시지) vs `fixed_serve()`(4바이트 빅엔디언 길이 누적·추출·잔여 보존) 동작 비교 | `cc` 컴파일 후 단독 실행 | 분할 전송 시 실패 vs 재조립 성공 대조 출력 |
| [`runbooks/secretive-short-read/secretive_short_read_repro.py`](file:///Users/coralstay/githubs/upkeep/runbooks/secretive-short-read/secretive_short_read_repro.py) | 경량 Python 쇼트 리드 재현기 | 순수 Python 릴레이로 4바이트 길이와 본문 사이에 `--delay`를 삽입해 direct / zero-gap / split 및 선택적 `--control-ssh-agent` 성공률 비교 | `<pubkey.pub>`, `--runs`, `--delay`, `--agent`, `--control-ssh-agent` | 모드별 서명 성공률 비교표 (종료 `0`) |

##### C. 운영 백로그 (`backlog/`, 28개 파일 전수)

| 경로 (디렉터리 / 말단 파일) | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`backlog/config.yml`](file:///Users/coralstay/githubs/upkeep/backlog/config.yml) · [`work-order.md`](file:///Users/coralstay/githubs/upkeep/backlog/work-order.md) | 백로그 설정 및 작업 순서표 | `project_name: "upkeep"`, `friction` 라벨 설정 및 미완료 운영 카드(`TASK-1`~`6`) 위상정렬 순서표 관리 | `backlog/tasks/*.md` | 실행 순서(`Stage 1: TASK-1·2·3` → 후속 단계) |
| [`backlog/tasks/`](file:///Users/coralstay/githubs/upkeep/backlog/tasks) (`task-1`~`task-8`, 8개 전수) | 핵심 보안·신원·공개 운영 카드 | **To Do 6건**(`TASK-1` public main-protect 자동 점검, `TASK-2` 민감정보 정리, `TASK-3` Secure Enclave/AI 키·이메일 비공개 재설계, `TASK-4` `coralstay-archive` 이전·재초기화, `TASK-5` 보안 기준선 점검 확장, `TASK-6` 저장소별 공개 전환 — 이 중 `TASK-2·3·4`는 `Manual-Verified` 사람 서명 대기) + **Done 2건**(`TASK-7` `~/.claude/CLAUDE.md` 아카이브·삭제, `TASK-8` `task/TASK-1` 병합 및 카드 정리) | 수동 검증 증거·스크립트 결과 | 운영 작업 추적 및 승인 게이트 |
| [`backlog/drafts/`](file:///Users/coralstay/githubs/upkeep/backlog/drafts) (17개: `draft-1`~`6`, `8`~`18`) · [`archive/drafts/`](file:///Users/coralstay/githubs/upkeep/backlog/archive/drafts) (`draft-7`, 1개) | 도구·규칙 마찰(`friction`) 및 후속 재초기화 초안 | `draft-1`(Antigravity 2개 저장소 후속 재초기화), `draft-2`~`6`(보관 리다이렉트·bash 3.2 한글 변수·push 오판·`.git/info/exclude` 소실·Antigravity 서명 우회), `draft-7`(보관됨: 훅 대상 경로 판정), `draft-8`~`16`(운영 카드 Done 게이트·브랜치 외 Done 누락·서명 설정 보호 누락·훅 설치본 드리프트·`backlog` CLI 제약·테스트 날짜 의존·`_vm.sh UseKeychain` 누락·`~/.claude` 의도된 마찰·`work_order.py` `config_guard` 충돌), `draft-17`(Secretive 쇼트 리드), `draft-18`(private main 보호·에이전트 키 분리) | 실전 운영 중 발생한 마찰 증상·재현 | 각 도구 저장소 개선 태스크의 원천 피드백 |

---

### 3. `troubleshooting` (장애 근본 원인 추적 · 재현 아카이브)

#### 3.1 개요
- **경로 (Read-Only)**: [`~/githubs/troubleshooting`](file:///Users/coralstay/githubs/troubleshooting)
- **Git 상태**: `main` (`d6b01cb`, `2026-11-12`); 워킹 트리에 `troubleshooting-1.md` 1줄 미커밋 수정 존재(`written` → `drafted ... (not posted)`).
- **핵심 역할**: 실전 장애를 끝까지 추적한 사건 기록(`troubleshooting-N.md`)과 독립 재현·검증 코드(`troubleshooting-N/`)를 쌍으로 보관하는 공개용 아카이브입니다. `upkeep/runbooks/secretive-short-read/`의 심화·정제판(C 재조립 릴레이 내장 검증 포함)을 담고 있습니다.

#### 3.2 전체 디렉터리 트리 (3개 디렉터리 · 11개 말단 파일 전수)

```text
troubleshooting/
├── .gitignore                                # .DS_Store, __pycache__, *.py[cod], /troubleshooting-*/framing_demo 제외
├── .mailmap                                  # 전역 mailmap 호환 빈 파일(옛 항목 백업 위치 안내)
├── .source-header.json                       # troubleshooting-*/** 헤더 검사 규칙 (README·backlog 제외)
├── LICENSE                                   # GNU AGPL-3.0-only 라이선스 전문
├── README.md                                 # 사건 목록표(#1 Secretive short read) 및 표준 문서 구조 안내
├── troubleshooting-1.md                      # 사건 #1 심층 리포트 (521줄, 요약→발견→데이터흐름→실험→원인/증거→남은질문)
├── backlog/
│   ├── config.yml                            # project_name: "troubleshooting" 백로그 설정
│   ├── tasks/
│   │   └── task-1 - source-header-적용-troubleshooting-헤더-본문-노트-표식.md   # Done: 헤더+본문 노트 표식 적용
│   └── work-order.md                         # work_order.py 자동 생성 순서표
└── troubleshooting-1/
    ├── framing_demo.c                        # AF_UNIX SOCK_STREAM 1-read(결함) vs 누적·재조립(정상) 비교 C 데모 (247줄)
    └── secretive_repro.py                    # 6단계 Secretive short read 재현·C 재조립 릴레이 검증 CLI (382줄)
```

#### 3.3 디렉터리 및 말단 파일별 역할 · 동작 · 입력 · 출력 맵 (11개 파일 전수)

| 경로 (말단 파일) | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`.gitignore`](file:///Users/coralstay/githubs/troubleshooting/.gitignore) | Git 무시 규칙 | `.DS_Store`, Python 바이트코드, 컴파일된 `/troubleshooting-*/framing_demo` 바이너리 제외 | Git 워킹 트리 | 추적 제외 목록 |
| [`.mailmap`](file:///Users/coralstay/githubs/troubleshooting/.mailmap) | 전역 mailmap 자리표시 | 2026-11-06 새 출발 이후 비워 둔 호환 파일 | `git log` | 매핑 없음 |
| [`.source-header.json`](file:///Users/coralstay/githubs/troubleshooting/.source-header.json) | 소스 헤더 검사 설정 | `troubleshooting-*/**`만 검사 대상으로 포함하고 `**/README.md`·`backlog/**` 제외 | `source-header` CLI | 헤더 검증 대상 필터 |
| [`LICENSE`](file:///Users/coralstay/githubs/troubleshooting/LICENSE) · [`README.md`](file:///Users/coralstay/githubs/troubleshooting/README.md) | 라이선스 및 사건 인덱스 | 코드에 AGPL-3.0-only 적용(인용된 OpenSSH·Secretive·man-pages 출처 구분), 6단계 표준 문서 구조 및 사건 #1 목록표 제공 | 독자·기여자 열람 | 사건별 진입 링크 및 라이선스 경계 |
| [`troubleshooting-1.md`](file:///Users/coralstay/githubs/troubleshooting/troubleshooting-1.md) | 사건 #1 심층 원인 분석 보고서 (521줄) | Secretive 4.0.0 SSH 에이전트가 `SOCK_STREAM` 소켓 1회 읽기를 1개 메시지로 간주해 OpenSSH의 2회 `write()`(4B 길이 + 본문)를 유실하는 메커니즘을 소스·Mermaid 흐름도·6단계 실측 데이터로 증명 | `secretive_repro.py` 실측, OpenSSH/Secretive 소스 | upstream `#577`/`#579` 근거 기술 보고서 |
| [`troubleshooting-1/framing_demo.c`](file:///Users/coralstay/githubs/troubleshooting/troubleshooting-1/framing_demo.c) | 소켓 프레이밍 비교 C 데모 (247줄) | 동일 클라이언트 분할·연속 바이트 패턴을 `read()` 1회=1메시지 서버와 누적·프레임 추출·잔여 보존 서버에 각각 전송해 short read 결함과 해결 패턴을 시연 | `cc -O2 framing_demo.c -o framing_demo && ./framing_demo` | 결함 서버 실패 vs 재조립 서버 성공 비교 출력 |
| [`troubleshooting-1/secretive_repro.py`](file:///Users/coralstay/githubs/troubleshooting/troubleshooting-1/secretive_repro.py) | 6단계 쇼트 리드 재현·검증 CLI (382줄) | 내장 C 프레임 재조립 릴레이를 `/tmp/sr-*`에서 즉석 `cc -O2` 컴파일한 뒤 direct·split·split+C 릴레이·동시 부하(`--concurrency`)·`git commit -S`·OpenSSH `ssh-agent` 대조군 6단계를 자동 실행하고 임시 파일 정리 | `<pubkey.pub>`, `--agent`, `--delay`, `--runs`, `--concurrency`, `--rounds` | 단계별 성공/실패 비교표 stdout (종료 `0`/`1`) |
| [`backlog/config.yml`](file:///Users/coralstay/githubs/troubleshooting/backlog/config.yml) · [`work-order.md`](file:///Users/coralstay/githubs/troubleshooting/backlog/work-order.md) · [`tasks/task-1 - source-header-적용-troubleshooting-헤더-본문-노트-표식.md`](file:///Users/coralstay/githubs/troubleshooting/backlog/tasks/task-1%20-%20source-header-%EC%A0%81%EC%9A%A9-troubleshooting-%ED%97%A4%EB%8D%94-%EB%B3%B8%EB%AC%B8-%EB%85%B8%ED%8A%B8-%ED%91%9C%EC%8B%9D.md) | 백로그 설정·순서표·완료 태스크 1건 | `troubleshooting` 백로그 메타데이터 및 `TASK-1`(Done: `source-header` 헤더+본문 노트 표식 적용 완료) 기록 | `backlog` CLI · `work_order.py` | 작업 이력 및 순서표 |

---


<!-- BEGIN PART 06: maps/06-cli-tools-reference.md -->

## 06. 전체 CLI 도구 통합 사용 설명서 (`~/githubs/bin` + 저장소별 CLI 전수)

- **작성일**: `2026-11-22`
- **대상 경로 (Read-Only)**: [`~/githubs`](file:///Users/coralstay/githubs) · [`~/githubs/bin`](file:///Users/coralstay/githubs/bin) · [`~/central-docs`](file:///Users/coralstay/central-docs)
- **상위 인덱스**: [../README.md](./README.md)
- **조사 원칙**: `~/githubs` 내 실제 소스 코드(`argparse`, `getopt_long`, Java `Main`, POSIX `sh`/`bash` `case`/`usage()`, `pyproject.toml`, `package.json`, `Makefile`, `build.gradle.kts`, `workspace/tools.tsv`)를 **100% 읽기 전용**으로 직접 대조하여 추출함 (추측·미확인 옵션 제외).

---

### 개요 및 전수 집계

[`~/githubs/bin`](file:///Users/coralstay/githubs/bin)은 이 워크스페이스의 **유일한 CLI 허브**다(`~/.local/bin/*` 심볼릭 링크가 `~/githubs/bin/*`를 가리키며, [`dev-toolchain workspace tools`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/workspace/tools.tsv)가 SSOT로 추적). 모든 55개 심볼릭 링크는 정상 해소(`exists=True`) 상태다.

| 구분 | 수량 | 범위 및 특징 |
| :--- | :---: | :--- |
| **Part A-1. `~/githubs/bin/` 자체 제작 CLI** | **16종** | `coralstay-software-factory`(5종), `dev-tools`(10종), `freeride/doctree`(1종) |
| **Part A-2. `~/githubs/bin/` 외부 오픈소스·개발 도구 CLI** | **39종** | `opensource/in-use/*/current` 경유(brew 30, cask 1, oss 6, uv-tool 1, system 1) |
| **`~/githubs/bin/` 합계** | **55종** | `ls -1 ~/githubs/bin \| wc -l == 55` |
| **Part B. `bin/` 미등록 저장소별 CLI·스크립트·빌드 엔트리** | **21개 Git 저장소 + `freeride` 스캐폴드 7개** | 실행 스크립트, Python/C CLI, 훅 본체, `Makefile`, `gradlew`, `package.json`, `docker-compose`, `upkeep`/`troubleshooting` 운영 스크립트 전수 |
| **Part C. 목적별 빠른 참조 치트시트** | **7대 시나리오** | 환경 동기화·문서 수집·커밋/애자일·보안/린트·eBPF·원서 카타·운영/유지보수 |

> **선행 도구 (`workspace/tools.tsv` `prereq` 8종)**: `xcode-clt`(manual), `homebrew`(dev-toolchain), `git`(xcode-clt), `python3`(xcode-clt), `uv`(dev-toolchain), `java`(dev-toolchain), `claude`(cask:claude-code), `secretive`(cask:secretive).

---

### Part A. `~/githubs/bin/` 전체 CLI 도구 (55종 전수)

#### A-1. 자체 제작(Custom) CLI 도구 (16종 상세 매뉴얼)

| # | 명령어 | 소속 저장소 | 구현 언어 | 핵심 역할 |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `agent-orchestrator` | `coralstay-software-factory/components/agent-orchestrator` | Java 25 (Gradle) | 승인된 Backlog 태스크를 격리 git worktree + 헤드리스 `claude -p`로 실행·판정 |
| 2 | `agile-hooks-install` | `coralstay-software-factory/components/claude-code-agile-hooks` | Bash | 38종 애자일 훅과 `work_order.py`·`workflow_guide.md`를 `~/.claude/`에 전역 설치 |
| 3 | `build-diagrams` | `coralstay-software-factory` | Python 3 | `design/diagrams/*.dot`·`*.mmd`를 라이트/다크 테마 대응 독립 SVG로 빌드 |
| 4 | `central-docs` | `dev-tools/central-docs-collector` | Python 3 | 워크스페이스·글로벌 AI 문서와 프롬프트를 `~/central-docs`에 평탄 수집·검색 |
| 5 | `check` | `dev-tools/omnivim` | Bash | OmniVim 실습 파일(`practice.*`)과 정답(`expected_*`)을 `diff -u` 채점 |
| 6 | `dev-toolchain` | `dev-tools/dev-toolchain` | POSIX sh + Python 3 | asdf 언어 런타임 설치 + `@oss` 48종 동기화 + `~/githubs` 워크스페이스·도구 관리 |
| 7 | `dev-toolchain-uninstall` | `dev-tools/dev-toolchain` | POSIX sh | `dev-toolchain`이 설치한 런타임·플러그인·rc 설정·asdf 본체 6단계 제거 |
| 8 | `doctree` | `freeride/doctree` | Python 3 (`.venv`) | Google Drive PDF 스냅샷·분류·보안감사·OCR/VLM/IR·카타·스니펫 통합 CLI |
| 9 | `git-commit-tool` | `coralstay-software-factory/components/coding-agent-git-commit-tool` | POSIX sh + Python 3 | 대상 저장소에 `.githooks/` 디스패처·플러그인 설치 및 `prepare-commit-msg` 실행 |
| 10 | `krayctl` | `dev-tools/ebpf-wire-to-code-tracer` | Python 3 | Rocky 9.8 aarch64 대상 7-Layer eBPF 트레이싱·22종 프로토콜·100개 실습 제어 CLI |
| 11 | `omnivim` | `dev-tools/omnivim` | Bash → Python 3 | OmniVim AI·헤드리스 Neovim 키실행·채점·GUI 브리지 메인 CLI (`omnivim_ai.py`) |
| 12 | `omnivim-ai` | `dev-tools/omnivim` | Bash → Python 3 | `omnivim`과 동일한 `scripts/omnivim_ai.py` AI 에이전트 전용 별칭 래퍼 |
| 13 | `practice` | `dev-tools/omnivim` | Bash + Python 3 | Practical Vim 144팁 실습 런처 (`fzf` 대화형 메뉴 및 6종 에디터 실행) |
| 14 | `reset` | `dev-tools/omnivim` | Bash | OmniVim 실습 파일을 `.original_*` 백업에서 원본 상태로 초기화 |
| 15 | `source-header` | `dev-tools/source-header` | Python 3 | 소스 파일 머리 YAML 헤더 검사(`lint`)·초기화(`init`)·자동갱신(`fix`)·현황(`status`)·훅 |
| 16 | `work-order` | `coralstay-software-factory/components/claude-code-agile-hooks` | Python 3 | `backlog/tasks/*.md` 의존성을 Kahn 위상 정렬해 `backlog/work-order.md` 생성 |

---

##### 1. `agent-orchestrator`

- **심링크 경로**: [`~/githubs/bin/agent-orchestrator`](file:///Users/coralstay/githubs/bin/agent-orchestrator) → [`coralstay-software-factory/components/agent-orchestrator/build/install/agent-orchestrator/bin/agent-orchestrator`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/build/install/agent-orchestrator/bin/agent-orchestrator)
- **실제 소스**: [`Main.java`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/src/main/java/com/coralstay/orchestrator/Main.java), [`RunCommand.java`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/src/main/java/com/coralstay/orchestrator/RunCommand.java), [`AgentSpawner.java`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/src/main/java/com/coralstay/orchestrator/spawn/AgentSpawner.java)
- **소속 저장소 / 빌드**: `coralstay-software-factory/components/agent-orchestrator` (`./gradlew installDist`)
- **역할 및 내부 동작 원리**:
  - 현재 디렉터리(`$PWD`)의 Git 저장소를 대상으로 백로그 태스크 1건을 자율 실행하는 Java 25 오케스트레이터다.
  - 실행 전 **Fail-Closed 사전 검사(B1)**: HEAD가 `main`인지, 카드 상태가 `To Do`인지, 모든 의존 태스크가 `Done`인지, 미병합 `task/<id>` 브랜치가 없는지를 확인하고 하나라도 어긋나면 워크트리·프로세스를 만들지 않고 즉시 종료 코드 `3`을 반환한다.
  - 통과 시 전용 git worktree(`task/<id>`)를 생성 → `SessionRegistry.admit()` → `claude -p <고정 프롬프트> --permission-mode auto --permission-prompts none --output-format json --max-budget-usd <금액> --disallowedTools "Bash(git push:*)"` 스폰(`--bare` 금지) → `finally`에서 `retire()`(프로세스 + 자손 SIGTERM→500ms→SIGKILL)한다.
  - **브랜치 상태 판정(B3)**: 에이전트 종료 코드가 아닌 워크트리 카드 상태(`Done` ∧ 모든 AC 체크 ∧ `main..task/<id>` 커밋 수 ≥ AC 수)로 판정한다. 성공 시 워크트리 제거(브랜치는 보존), 실패 시 디버깅용 워크트리 보존.

| 서브커맨드/옵션/환경변수 | 동작 | 입력 | 출력/종료코드 |
| :--- | :--- | :--- | :--- |
| `run <taskId>` | 지정한 백로그 태스크에 대해 Implementer 헤드리스 에이전트 세션 1회 실행 및 판정 | `<taskId>` (예: `SB-1`, `AO-33`), `$PWD`의 Git/Backlog 저장소 | stdout: 에이전트 stdout, 판정(`성공`/`실패`/`착수 안 됨`), 카드 상태, 커밋/AC 수, 워크트리 상태. 종료: `0`(성공), `1`(실패/착수 안 됨), `2`(인자·환경변수 오류), `3`(실행 불가) |
| `-h`, `--help`, `help` | 사용법(`usage: orchestrator run <taskId>`) 출력 | 없음 | stdout 도움말, 종료 `0` |
| `ORCHESTRATOR_MAX_BUDGET_USD` *(환경변수)* | 헤드리스 세션 1회 최대 비용 상한(USD) 지정 | 양의 소수 문자열 (기본 `1.00`) | 잘못된 형식이면 실행 전 stderr 오류 및 종료 `2` |
| `ORCHESTRATOR_TIMEOUT_MINUTES` *(환경변수)* | 에이전트 세션 최대 대기 한도(분) 지정 | 양의 정수 (기본 `30`) | 초과 시 자손 포함 종료 후 `timedOut: true`, 잘못된 값이면 종료 `2` |

```bash
# 도움말 확인
agent-orchestrator --help

# main 브랜치의 승인·승격된 태스크 SB-1을 기본 예산($1.00, 30분)으로 실행
cd ~/githubs-work/ao-sandbox && agent-orchestrator run SB-1

# 비용 상한 $2.50, 타임아웃 45분으로 실행
ORCHESTRATOR_MAX_BUDGET_USD=2.50 ORCHESTRATOR_TIMEOUT_MINUTES=45 agent-orchestrator run AO-33
```

---

##### 2. `agile-hooks-install`

- **심링크 경로**: [`~/githubs/bin/agile-hooks-install`](file:///Users/coralstay/githubs/bin/agile-hooks-install) → [`coralstay-software-factory/components/claude-code-agile-hooks/install.sh`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/install.sh)
- **소속 저장소**: `coralstay-software-factory/components/claude-code-agile-hooks`
- **역할 및 내부 동작 원리**:
  - `claude-code-agile-hooks`의 모든 훅 스크립트(`hooks/*.py`, 테스트 포함), 워크플로 안내문(`hooks/workflow_guide.md`), 작업 순서 생성기(`scripts/work_order.py`)를 `~/.claude/hooks/claude-code-agile-hooks/`에 복사한다.
  - `scripts/merge_settings.py`를 호출해 `settings.hooks.json`을 `~/.claude/settings.json`에 **추가 전용(Additive) 병합**한다(기존 다른 도구 훅 보존, 옛 `claude-rails` 경로 자동 마이그레이션, 수정 전 타임스탬프 백업 + 원자적 교체).
  - `~/.claude/CLAUDE.md`는 절대 수정하지 않으며, 옛 마커(`CLAUDE-CODE-AGILE-HOOKS:BEGIN`, `CLAUDE-RAILS:BEGIN`)나 옛 `claude-rails` 폴더, 그리고 사람 키 지문 파일(`~/.claude/hooks/claude-code-agile-hooks/human-signers`) 누락 여부만 안내한다. 멱등(재실행 안전).

| 서브커맨드/옵션 | 동작 | 입력 | 출력/종료코드 |
| :--- | :--- | :--- | :--- |
| *(인자 없음)* | 훅·가이드·`work_order.py` 복사 및 `~/.claude/settings.json` 병합, 사전 점검 안내 | 로컬 `python3`(필수), `backlog`(권장), 저장소 내 `hooks/`, `scripts/`, `settings.hooks.json` | `~/.claude/hooks/claude-code-agile-hooks/*` 갱신, `~/.claude/settings.json` 병합(+ `.bak.<epoch>`). 종료: `0`(성공), `1`(`python3` 부재 또는 JSON 파싱/복사 실패) |
| `-h`, `--help`, `help` | 설치 동작 요약 도움말 출력 | 없음 | stdout 도움말, 종료 `0` |

```bash
# 설치 동작 확인
agile-hooks-install --help

# 전역 훅 설치 및 settings.json 최신화 (멱등 재실행 가능)
agile-hooks-install
```

---

##### 3. `build-diagrams`

- **심링크 경로**: [`~/githubs/bin/build-diagrams`](file:///Users/coralstay/githubs/bin/build-diagrams) → [`coralstay-software-factory/design/build-diagrams.py`](file:///Users/coralstay/githubs/coralstay-software-factory/design/build-diagrams.py)
- **소속 저장소**: `coralstay-software-factory`
- **역할 및 내부 동작 원리**:
  - 스크립트 실제 위치 기준 `design/diagrams/` 디렉터리의 `*.dot`(Graphviz) 및 `*.mmd`(Mermaid) 원본을 라이트/다크 테마 대응 독립 `.svg`로 렌더링한다.
  - DOT 원본의 16종 센티넬 hex(`#f00001`~`#f00010`)와 Mermaid 팔레트를 CSS 변수(`var(--diagram-*)`)로 치환하고 `<style>:root{...} @media (prefers-color-scheme: dark){...}</style>` 및 생성 표지(`data-generated-by="design/build-diagrams.py"`)를 주입한다.
  - `.dot`은 `dot -Tsvg`로 즉시 렌더(실패 시 종료), `.mmd`는 `npx -y @mermaid-js/mermaid-cli@11` + 로컬 Chrome(`PUPPETEER_EXECUTABLE_PATH`)으로 렌더하며 실패 시 기존 SVG가 있으면 표지 유지 또는 토큰화 폴백한다.

| 서브커맨드/옵션/환경변수 | 동작 | 입력 | 출력/종료코드 |
| :--- | :--- | :--- | :--- |
| *(인자 없음)* | `coralstay-software-factory/design/diagrams/*.{dot,mmd}` 전체를 `.svg`로 렌더링 | `design/diagrams/*.dot`, `*.mmd`, `mermaid-theme.json`, `dot`(Graphviz), `npx`+Chrome | 같은 디렉터리에 `<이름>.svg` 생성/덮어쓰기 및 바이트 요약 출력. 종료: `0`(성공), `1`(소스 없음·`dot` 실패·mermaid 대체 SVG 없음) |
| `-h`, `--help`, `help` | 사용법과 대상 디렉터리 출력 | 없음 | stdout 도움말, 종료 `0` |
| `PUPPETEER_EXECUTABLE_PATH` *(환경변수)* | Mermaid 렌더용 Chrome 실행 파일 경로 오버라이드 | 실행 파일 경로 (기본 `/Applications/Google Chrome.app/Contents/MacOS/Google Chrome`) | `npx @mermaid-js/mermaid-cli@11` 실행 환경에 전달 |

```bash
# 도움말 확인
build-diagrams --help

# coralstay-software-factory/design/diagrams/*.dot, *.mmd 일괄 SVG 빌드
build-diagrams
```

---

##### 4. `central-docs`

- **심링크 경로**: [`~/githubs/bin/central-docs`](file:///Users/coralstay/githubs/bin/central-docs) → [`dev-tools/central-docs-collector/central-docs-collector.py`](file:///Users/coralstay/githubs/dev-tools/central-docs-collector/central-docs-collector.py)
- **소속 저장소**: `dev-tools/central-docs-collector`
- **역할 및 내부 동작 원리**:
  - `~/githubs`(기본 워크스페이스 실행 시 형제 폴더 `~/github-gardenning` 자동 포함)와 4대 글로벌 AI 경로(`~/.claude`, `~/.gemini`, `~/.codex`, `~/.cursor`)에서 설계·의사결정·전역규칙·메모리·프롬프트·에이전트·스킬/훅·운영/보안 문서를 6대 관점(`decision`, `prompt`, `agent`, `skill`, `design`, `ops-sec`)으로 분류해 `~/central-docs/`에 **루트 평탄 파일(`{category}__{출처경로}`)과 저장소별 `by-repo/<저장소>/` 트리**로 동시 수집한다.
  - **보안 차단 불변식**: `.env`, `credentials.json`, `token.json`, `*.pem`/`*.key`, OAuth 토큰, `.db` 등은 절대 수집하지 않으며(`~/.codex/*.sqlite`만 `mode=ro` 읽기 전용 조회), 타겟 폴더가 워크스페이스 내부·상위·홈 자체인 경우 `ValueError`로 중단한다.
  - 기본 수집 전 `test_central_docs_collector.py` 단위/통합 테스트(26건)를 자동 실행해 분류기·보안 필터가 깨졌으면 수집을 중단한다.
  - 4대 AI 도구(Claude Code, Antigravity CLI/IDE, Codex, Cursor) 로그에서 서브에이전트·Guardian review·내부 시스템 메시지·중복을 제거한 순수 사용자 프롬프트를 Append-only 병합으로 추출해 아카이브 5종(`ALL_PROMPTS_TIMELINE.md`, `CLAUDE_PROMPTS_BY_PROJECT.md`, `ANTIGRAVITY_GEMINI_PROMPTS.md`, `CODEX_CURSOR_PROMPTS.md`, `ALL_PROMPTS_DATASET.jsonl`), Codex 메모리/목표 아카이브(`decision__EXTRACTED__CODEX_MEMORIES_GOALS.md`), `prompt-hierarchy/00-L0..04-L4/`, `references/`, 저장소별 `by-repo/<저장소>/00-L0..04-L4/{REPO_SUMMARY.md,PROMPTS.md,GIT_LOG.md,...}`, `PROMPT_HIERARCHY.md`, `DECISIONS_INDEX.md`, `COVERAGE_AUDIT.md`, `INDEX.md`, `MANIFEST.json`을 생성한다.

| 서브커맨드/옵션 | 동작 | 입력 | 출력/종료코드 |
| :--- | :--- | :--- | :--- |
| *(옵션 없음)* | 사전 테스트 실행 후 워크스페이스 + 4대 글로벌 AI 문서·결정·프롬프트 전수 수집 | `~/githubs`, `~/github-gardenning`, `~/.claude`, `~/.gemini`, `~/.codex`, `~/.cursor` | `~/central-docs/` 평탄 파일 + `prompt-hierarchy/` + `references/` + `by-repo/` 저장소별 폴더, 프롬프트 아카이브 5종, `PROMPT_HIERARCHY.md`, `DECISIONS_INDEX.md`, `COVERAGE_AUDIT.md`, `INDEX.md`, `MANIFEST.json`, 관점별 통계 출력. 종료: `0`(성공), `!=0`(사전 테스트 실패/오류) |
| `-f`, `--find <KEYWORD>` | **읽기 전용** 키워드 검색 (`MANIFEST.json` 파일/경로 + 프롬프트 JSONL 본문 동시 NFC 정규화 검색) | 검색어 문자열 (`-t`로 중앙 폴더 지정 가능) | stdout: 일치 파일 목록 + 프롬프트 본문 최대 20건 미리보기. 종료 `0` |
| `--test` | `test_central_docs_collector.py` unittest만 상세(`-v`) 단독 실행 | 없음 | unittest 상세 결과 출력. 종료: 테스트 결과 코드(`0`/`1`) |
| `--skip-test` | 수집 전 자동 사전 검증 테스트 생략 | 수집 모드와 조합 | 빠른 수집 실행 |
| `-w`, `--workspace <DIR>` | 스캔할 워크스페이스 루트 경로 지정 (기본 `~/githubs`; 임의 경로 지정 시 `github-gardenning` 미포함) | 디렉터리 경로 | 지정 워크스페이스 기준 수집 |
| `-t`, `--target <DIR>` | 수집 결과 저장 중앙 폴더 경로 지정 (기본 `<workspace>/../central-docs`) | 디렉터리 경로 | 지정 타겟 폴더에 산출물 기록 |
| `--no-global` | `~/.claude`, `~/.gemini`, `~/.codex`, `~/.cursor` 스캔 및 프롬프트 전수 추출 제외 | 플래그 | 워크스페이스 문서만 수집 |
| `--include-tasks` | `backlog/tasks/*.md` 및 완료 태스크 수집 포함 (기본 `True`) | 플래그 | `decision/backlog-task` 포함 |
| `--no-tasks` | `backlog/tasks` 및 `completed` 태스크 카드 수집 제외 | 플래그 | 태스크 카드 제외하고 수집 |
| `--clean-all` | 타겟 폴더 기존 파일을 모두 비운 뒤 처음부터 클린 수집 (`.git`/`.gitignore`/`references/` 보존) | 플래그 | 타겟 폴더 전체 초기화 후 재생성 |
| `--git-snapshot` | 수집 완료 후 `~/central-docs` 로컬 Git 저장소에 변경분만 비대화형 스냅샷 커밋 (`commit.gpgsign=false`) | 플래그 | 로컬 Git 스냅샷 커밋 생성 (`launchd` 백그라운드용) |
| `--git-push` | `--git-snapshot` 커밋 후 `origin` 원격 저장소가 연결된 경우 자동 `push` (Private 원격 권장; 미연결 시 안전 생략) | 플래그 | 로컬 스냅샷 + 원격 백업 `origin` push |
| `--notify` | 사전 테스트 실패·미분류 문서 발견·단조감소 발생 시 macOS 알림 센터 알림 전송 | 플래그 | macOS `osascript` 알림 출력 |
| `--install-launchd` | macOS `~/Library/LaunchAgents/com.coralstay.central-docs.plist` 생성 및 `launchctl bootstrap` 등록 (`--launchd-interval`, `--git-push` 조합 가능) | 플래그 | 무인 백그라운드 자동 수집 활성화 |
| `--uninstall-launchd` | 등록된 macOS LaunchAgent `launchctl bootout` 해제 및 plist 파일 삭제 | 플래그 | 백그라운드 스케줄러 제거 |
| `--launchd-status` | macOS LaunchAgent plist 설정, `launchctl print` 활성 상태, 최근 stdout/stderr 로그 확인 | 플래그 | 상태 리포트 출력. 종료: `0`(활성), `1`(미설치/비활성) |
| `--launchd-interval <SEC>` | `--install-launchd` 실행 주기(초) 지정 (기본 `10800` = 3시간, 최소 `60`초) | 양의 정수(초) | plist `StartInterval` 반영 |
| `-h`, `--help` | 전체 옵션 도움말 출력 | 없음 | stdout 도움말, 종료 `0` |

```bash
# 읽기 전용: 수집된 문서 경로 + 과거 AI 프롬프트 본문에서 키워드 검색
central-docs -f "PostgreSQL"
central-docs --find "eBPF"

# 전체 수집 실행 (사전 검증 테스트 26건 포함)
central-docs

# macOS launchd 백그라운드 스케줄러 설치 / 상태 확인 / 해제
central-docs --install-launchd
central-docs --install-launchd --launchd-interval 3600 --git-push
central-docs --launchd-status
central-docs --uninstall-launchd

# 수집기 자체 테스트만 단독 검증
central-docs --test
```

---

##### 5. `check` (OmniVim 채점기)

- **심링크 경로**: [`~/githubs/bin/check`](file:///Users/coralstay/githubs/bin/check) → [`dev-tools/omnivim/bin/check`](file:///Users/coralstay/githubs/dev-tools/omnivim/bin/check) → `exec bash scripts/check.sh "$@"`
- **실제 소스**: [`dev-tools/omnivim/scripts/check.sh`](file:///Users/coralstay/githubs/dev-tools/omnivim/scripts/check.sh)
- **소속 저장소**: `dev-tools/omnivim`
- **역할 및 내부 동작 원리**:
  - Practical Vim & 플러그인/키맵 144개 실습 팁의 작업 파일(`practice.*`)과 정답 파일(`expected_*`)을 `diff -u`로 바이트 단위 비교해 PASS/FAIL을 판정한다.
  - 인자는 디렉터리 경로 → 저장소 상대 경로 → 숫자(`10#` 10진수 변환으로 `08`/`09` 8진수 오류 방지) → `tipNN` → 부분 문자열 순으로 해석한다. diff 결과는 `/tmp/vim_diff.txt`에 기록한다.

| 서브커맨드/옵션 | 동작 | 입력 | 출력/종료코드 |
| :--- | :--- | :--- | :--- |
| `<tip_number \| tip_name \| tip_dir>` | 지정 팁의 `practice.*`와 `expected_*`를 `diff -u` 비교 | 예: `1`, `08`, `tip01`, `dot_command`, 디렉터리 경로 | 일치 시 PASS 출력 및 종료 `0`, 불일치 시 unified diff + 재편집/리셋 명령 안내 및 종료 `1` |
| `-h`, `--help` | 사용법 출력 | 없음 | stdout 사용법, 종료 `0` (인자 생략 시 사용법 출력 후 종료 `1`) |

```bash
check 1
check tip08
check dot_command
```

---

##### 6. `dev-toolchain`

- **심링크 경로**: [`~/githubs/bin/dev-toolchain`](file:///Users/coralstay/githubs/bin/dev-toolchain) → [`dev-tools/dev-toolchain/install.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/install.sh)
- **내부 위임 대상**:
  - `status`/`current`/`project`/`sync`/`help` → [`scripts/oss_sync.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/oss_sync.sh)
  - `workspace` → [`scripts/workspace.py`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/workspace.py)
  - 그 외(설치 플래그 포함) → [`scripts/install/main.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/install/main.sh) (7단계 프로세스 격리 설치기 `00_select.sh`~`07_validate.sh`)
- **소속 저장소**: `dev-tools/dev-toolchain`
- **역할 및 내부 동작 원리**:
  - **단일 진입점 3중 역할**: (1) macOS 언어 런타임 8종(`nodejs`, `pnpm`, `java`, `gradle`, `python`, `uv`, `rust`, `golang`) asdf 설치기, (2) 전역/로컬 `.tool-versions`의 `# @oss` 오픈소스 48종(`upstream/` 클론 + `bundles/<ref>.bundle` + `<ref>/` worktree + `current` 심링크 + 프로젝트 `.opensource/<name>` 연결) 동기화기, (3) `~/githubs` 저장소 배치(`workspace/repos.tsv`)·심볼릭 링크(`workspace/links.tsv`)·`bin/*` 실행 파일 공급자(`workspace/tools.tsv`) SSOT 관리기.
  - 로컬 클론에서 실행 시 네트워크 없이 바로 위임하며, `curl | sh` 실행 시 고정된 커밋 SHA를 최대 3회 재시도·벽시계 타임아웃(`LANGTOOLCHAIN_CLONE_TIMEOUT`, 기본 30초)으로 받아 실행한다. 설치·제거는 공유 배타 잠금(`acquire_lock`)과 5GB 디스크 여유 공간 검사로 보호된다.

| 서브커맨드/옵션 | 동작 | 입력 | 출력/종료코드 |
| :--- | :--- | :--- | :--- |
| `status` (`--status`) | 전역 SSOT(`.tool-versions`) 언어 8종 + `@oss` 48종 상태(`OK:bundle+ref`/`PARTIAL`/`MISSING`) + 프로젝트별 로컬 오버라이드 전체 출력 | `dev-toolchain/.tool-versions` 및 각 프로젝트 `.tool-versions` | stdout 통합 현황표. 종료 `0` |
| `current` (`--current`) | 현재 디렉터리(`$PWD`)의 로컬 `.tool-versions` 또는 상속 중인 전역 SSOT 출력 | `$PWD/.tool-versions` | stdout 버전 목록. 종료 `0` |
| `project <이름>` (`--project`) | 이름이 부분 일치(대소문자 무시)하는 프로젝트의 로컬 `.tool-versions` 조회 | `<이름>` 필터 문자열 | 일치 프로젝트별 `.tool-versions` 원문 출력. 종료 `0`/`1`(인자 누락) |
| `sync` (`--sync`) | 전역/로컬 `.tool-versions`의 `@oss` 기준 `upstream/` 클론, `bundles/<ref>.bundle` 생성, `<ref>/` worktree, `current`·`bin` 링크, 프로젝트 `.opensource/<name>` 및 `.git/info/exclude` 일괄 동기화 | `.tool-versions` `@oss` 선언, Git 네트워크(최초 클론 시) | `~/githubs/opensource/{in-use,to-study}/*` 및 프로젝트 `.opensource/*` 갱신. 종료 `0`/`1` |
| `workspace [status]` | `workspace/{repos,links}.tsv`와 실제 `~/githubs`·`$HOME` 심볼릭 링크를 비교해 `OK`/`MISSING`/`WRONG-*`/`DANGLING`/`UNTRACKED` 출력 | `workspace/repos.tsv`, `workspace/links.tsv` | 비교표 및 요약. 종료: `0`(일치), `1`(어긋남 있음), `2`(매니페스트 형식 오류) |
| `workspace link [--force] [--dry-run]` | `links.tsv`에 있는데 없는 링크 생성 (`--force`로 대상 불일치 링크 교체; 실제 파일/폴더는 절대 덮지 않음) | `workspace/links.tsv` | 링크 생성 계획(`+ ...`) 및 생성. 종료 `0`/`1` |
| `workspace bootstrap [--dry-run]` | `repos.tsv`에서 없는 저장소만 `git clone`(타임아웃 `WORKSPACE_GIT_TIMEOUT` 기본 300초) 후 `link` 수행 | `workspace/repos.tsv`, `links.tsv` | 누락 저장소 클론 및 링크 복원. 종료 `0`/`1` |
| `workspace capture [--dry-run]` | 현재 머신의 `coralstay` 저장소와 심볼릭 링크를 스캔해 `workspace/{repos,links}.tsv`를 결정적으로 재생성 | 현재 `~/githubs`, `$HOME` | `repos.tsv`, `links.tsv` 원자적 갱신. 종료 `0` |
| `workspace tools [status]` | `workspace/tools.tsv`의 선행 도구 8종 + `bin/*` 55종 실체 공급자 검사 및 `links.tsv` 대조 | `workspace/tools.tsv`, `links.tsv` | 도구별 상태표 및 요약. 종료: `0`(일치), `1`(어긋남), `2`(오류) |
| `workspace tools install [--dry-run]` | 빠진 도구만 `prereq` 확인 → `brew` → `cask` → `uv tool` → `dev-toolchain sync` → 저장소 빌드 → `link` 순으로 설치 (업그레이드/삭제 없음) | `workspace/tools.tsv`, `WORKSPACE_TOOLS_TIMEOUT`(기본 3600초) | 설치 실행/계획 출력. 종료: `0`(완료), `1`(선행도구 누락/설치 실패) |
| `workspace tools capture [--dry-run]` | `~/githubs/bin/*` 실체를 분류해 `workspace/tools.tsv` 재생성 (`prereq` 행 보존) | 현재 `~/githubs/bin/*` | `tools.tsv` 원자적 갱신. 종료 `0` |
| *(인자 없음)* / `--all` / `--yes` / `--dry-run` / `--local[=DIR]` | asdf 언어 런타임 7단계 설치기 실행 (`--all` 선택 생략, `--yes` 확인 생략, `--dry-run` 미리보기, `--local[=DIR]` 로컬 고정) | `.tool-versions`, `DRY_RUN`, `LANGTOOLCHAIN_REPO_URL`/`BRANCH`/`CLONE_TIMEOUT` | asdf/플러그인/시스템의존성/셸rc/런타임 설치 및 검증. 종료 `0`/`1`/`130`(Ctrl-C) |
| `help`, `--help`, `-h` | 통합 도움말 출력 | 없음 | stdout 도움말, 종료 `0` |

```bash
# 읽기 전용 상태 점검 (런타임·@oss·워크스페이스·bin 공급자)
dev-toolchain status
dev-toolchain current
dev-toolchain project doctree
dev-toolchain workspace status
dev-toolchain workspace tools status

# 변경 사항 미리보기 (dry-run)
dev-toolchain --all --dry-run
dev-toolchain workspace link --dry-run
dev-toolchain workspace tools install --dry-run

# @oss 동기화 및 새 머신 복원
dev-toolchain sync
dev-toolchain workspace bootstrap && dev-toolchain workspace tools install
```

---

##### 7. `dev-toolchain-uninstall`

- **심링크 경로**: [`~/githubs/bin/dev-toolchain-uninstall`](file:///Users/coralstay/githubs/bin/dev-toolchain-uninstall) → [`dev-tools/dev-toolchain/uninstall.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/uninstall.sh) → `exec sh scripts/uninstall/main.sh "$@"`
- **실제 소스**: [`dev-tools/dev-toolchain/scripts/uninstall/main.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/uninstall/main.sh)
- **소속 저장소**: `dev-tools/dev-toolchain`
- **역할 및 내부 동작 원리**:
  - `dev-toolchain`과 같은 배타 잠금(`acquire_lock`)을 획득하고, 대화형 확인(`Continue? [y/N]`)을 거친 뒤 6단계(`01_uninstall_runtimes.sh` → `02_remove_plugins.sh` → `03_clean_env_vars.sh` → `04_remove_system_deps.sh` → `05_purge_asdf_core.sh` → `06_validate_teardown.sh`)를 독립 프로세스로 실행한다. 설치 전 스냅샷(`lt_snapshot_prior_asdf_state`)을 기준으로 원래 있던 상태는 보존한다.

| 서브커맨드/옵션 | 동작 | 입력 | 출력/종료코드 |
| :--- | :--- | :--- | :--- |
| *(인자 없음)* | 대화형 확인 후 6단계 제거 실행 (TTY가 없으면 자동 진행) | `/dev/tty` 응답 (`y`/`yes`) | 제거 진행 로그 및 `06_validate_teardown.sh` 결과. 종료: `0`(깨끗함), `1`(취소/경고/세션 잔재) |
| `--yes` | 확인 프롬프트 생략하고 즉시 제거 실행 | 플래그 | 비대화형 제거 실행 |
| `--dry-run` | 실제 삭제·변경 없이 제거 예정 항목만 미리보기 | 플래그 | 미리보기 출력 후 종료 `0` |
| `-h`, `--help`, `help` | 도움말 출력 | 없음 | stdout 도움말, 종료 `0` |

```bash
# 제거 예정 항목만 안전하게 미리보기
dev-toolchain-uninstall --dry-run

# 확인 없이 즉시 제거
dev-toolchain-uninstall --yes
```

---

##### 8. `doctree`

- **심링크 경로**: [`~/githubs/bin/doctree`](file:///Users/coralstay/githubs/bin/doctree) → [`freeride/doctree/.venv/bin/doctree`](file:///Users/coralstay/githubs/freeride/doctree/.venv/bin/doctree)
- **실제 소스**: [`freeride/doctree/src/doctree/doctree_cli/command_dispatcher.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/doctree_cli/command_dispatcher.py) (`pyproject.toml` `[project.scripts] doctree = "doctree.doctree_cli.command_dispatcher:main"`)
- **소속 저장소 / 빌드**: `freeride/doctree` (`uv venv .venv && uv pip install --python .venv -e .`)
- **역할 및 내부 동작 원리**:
  - Google Drive 기술 도서 PDF 메타데이터 스냅샷(`snapshots/YYYY-MM-DD.json`), 16개 대분야·55개 세부분야 고정 분류 체계(`config/category_tree.yaml`, `config/content_category_map.yaml`), VirusTotal SHA-256 + 로컬 PDF 위험 태그 6종(`/JavaScript`, `/JS`, `/Launch`, `/EmbeddedFiles`, `/RichMedia`, `/XFA`) 이중 보안 감사, 프로젝트 레이아웃 프로필(`config/project_layout_profiles.yaml`), 그리고 로컬 학습 프로젝트 4단계 파이프라인(`sync`/`pull`/`organize`/`ocr`/`vlm`/`validate`/`migrate` → `scaffold` → `parse` → `practice` → `snippet`)을 총괄하는 통합 CLI다.
  - 모든 경계 예외는 `_boundary_guarded`가 포착해 `❌ <경계 접두어>: <상세>`와 종료 코드 `1`로 통일하며, `update` 실패 시 기존 스냅샷을 보존한다.

| 서브커맨드/옵션 | 동작 | 입력 | 출력/종료코드 |
| :--- | :--- | :--- | :--- |
| `-V`, `--version` | 설치된 `doctree` 버전(`0.1.0`) 출력 | 없음 | stdout 버전, 종료 `0` |
| `help [topic...]` | 전체 워크플로 또는 지정 서브커맨드(`layout get` 등 하위 액션 포함) 상세 도움말 출력 | `[topic...]` | stdout 도움말. 종료 `0`/`1`(미등록 명령) |
| `auth` | Google Drive OAuth 2.0(`drive.readonly`) 인증 및 `token.json` 생성·갱신 후 계정 대시보드 출력 | `credentials.json` / 브라우저 승인 | `token.json` 갱신 및 계정·용량 대시보드. 종료 `0`/`1` |
| `status` | 연동된 Google Drive 계정과 스토리지 사용량(GB/비율 게이지) 조회 | `token.json` | 터미널 대시보드. 종료 `0`/`1` |
| `classify [--snapshot PATH] [--category-tree PATH] [--content-map PATH] [--strict]` | 오프라인 로컬 스냅샷을 16대 분야·55개 세부분야로 분류·검토 | 스냅샷 JSON(생략 시 최신), 분류 YAML 2종 | 분류 트리 및 `[미분류·검토 대기]` 출력. 종료 `0`/`1`(`--strict` 미분류 존재 시) |
| `update [--snapshots-dir DIR] [--category-tree PATH] [--content-map PATH] [--strict]` | Drive 조회 → 분류 → 중복/명명 린팅 → VT 감사 → 5종 Diff → 오늘자 `snapshots/YYYY-MM-DD.json` 원자적 저장 | Drive API, `VIRUSTOTAL_API_KEY`(선택) | 스냅샷 JSON 생성 및 요약 출력. `--strict` 위반/0건 조회 시 기존 스냅샷 보존 후 종료 `1` |
| `audit [PATHS...] [--snapshot PATH] [--snapshots-dir DIR] [--vt-api-key KEY] [--vt-cache PATH] [--track] [--strict]` | 스냅샷 SHA-256 VT 평판 + 로컬 PDF 헤더/EOF/6대 위험 태그 점검 (`--track` 시 `.doctree-track.yaml` 스캐폴드·IR 검증 추가) | 로컬 PDF/디렉터리(생략 시 워크스페이스 전체 `contents/`) | 보안 점검 요약 및 경고 목록. 종료 `0`/`1`(`--strict` 위반 시) |
| `layout get [PROFILE] [FIELD] [--format yaml\|json\|lines] [--file PATH]` | 프로젝트 레이아웃 프로필(`handcrafted`/`research`/`toolchain`) 조회 | 프로필·필드(선택), `--format` | YAML/JSON/줄 단위 출력. 종료 `0`/`1` |
| `layout set\|add\|remove <PROFILE> <FIELD> <VALUES...> [--file PATH]` | 레이아웃 프로필 스칼라/목록 필드를 원자적 수정·추가·제거 | 프로필, 필드, 값/항목들 | `project_layout_profiles.yaml` 원자적 갱신. 종료 `0`/`1` |
| `sync [--snapshot PATH] [--snapshots-dir DIR] [--workspace-dir DIR] [--cache-file PATH]` | Drive 스냅샷(SHA-256) ⟷ 로컬 `*/contents/*.pdf`(SHA-256) 3-Way 정합성 대조 | 스냅샷 + 로컬 워크스페이스 | `[양쪽 일치 · 드라이브 전용 · 로컬 전용]` 리포트 및 해시 캐시 갱신. 종료 `0`/`1` |
| `pull <QUERY> <PROJECT> [--subdir SUB] [--output-name NAME] [--snapshot ...] [--workspace-dir ...] [--cache-file ...]` | Drive 스냅샷에서 ID/해시/제목 키워드로 도서를 찾아 `<PROJECT>/contents/<도서>/`로 다운로드 및 SHA-256 검증 | `query`, 대상 프로젝트 | PDF 다운로드 + 해시 검증 + 캐시 갱신. 종료 `0`/`1` |
| `organize <PROJECT> [--apply] [--workspace-dir DIR] [--cache-file PATH]` | `contents/*.pdf`를 `contents/<도서명>/<도서명>.pdf`로 정리 (기본 dry-run, `--apply`로 실제 이동) | 프로젝트명/경로 | 이동 계획표 또는 실제 이동 + 캐시 갱신. 종료 `0`/`1` |
| `ocr <PROJECT> [BOOK] [--status] [--start N] [--end M] [--mode ocr\|text\|both] [--force] [--scale F] [--workers N] [--search KW] [--export-md] [--output PATH]` | macOS Apple Vision OCR(`ocr_pdf.swift`) 실행, 진행 현황(`--status`), 키워드 검색(`--search`), 단일 MD 내보내기(`--export-md`) | 프로젝트, 도서 검색어 | `.ocr/` 텍스트 추출 / 현황표 / 검색 결과 / `<도서>_FULL.md`. 종료 `0`/`1` |
| `vlm <PROJECT> <BOOK> [--lang L] [--force] [--no-self-correct] [--no-escalation] [--strict] [--workspace-dir DIR]` | `.ocr/` PNG+OCR에 대해 2단 VLM 정제(`.vlm.txt` → `.md`)·Lexical Diff·1회 자기교정/역추적 실행 | 프로젝트, 도서명, `google-genai` | 처리/합격/실패/스킵 요약. 종료 `0`/`1`(`--strict` 실패 페이지 존재 시) |
| `validate <PROJECT> [BOOK] [--lang L] [--workspace-dir DIR]` | `content_data/` 섹션 IR 및 레거시 모듈의 필수 스키마·다언어 구문 일괄 검증 | 프로젝트, 도서 필터(선택) | 통과 요약 또는 오류 상위 20건 출력. 종료 `0`/`1` |
| `migrate <SOURCE_DIR> [--output-dir DIR] [--overwrite]` | 레거시 `.py` 데이터 모듈(`ITEMS`/`ITEM`/`ENGINE`/`SECTIONS`)을 통합 섹션형 `.txt` IR로 일괄 변환 | 소스 디렉터리 | 변환/건너뜀/항목 수 요약 및 `.txt` IR 출력. 종료 `0`/`1` |
| `scaffold <PROFILE> <PATH> [--file PATH] [--overwrite] [--check]` | `handcrafted`/`research`/`toolchain` 표준 디렉터리·문서·`scripts/*.sh`·`.gitignore` 생성 또는 규격 검증(`--check`) | 프로필명, 대상 경로 | 생성/보존 요약 또는 누락 항목 오류. 종료 `0`/`1` |
| `parse <TARGET> [--book B] [--start N] [--end M] [--lang L] [--force] [--output-dir DIR] [--verify] [--strict] [--dot-bin PATH]` | `--book` 시 `.ocr` → 섹션 `.txt` IR 구조화; 기본은 PDF → 페이지별 `.txt`·크롭 `.png`·DOT `.svg`·`index.json` + 5대 동일성 검증 | PDF 파일 또는 프로젝트 디렉터리 | `content_data/<도서>/` 산출물 + PASS/WARN 요약. 종료 `0`/`1` |
| `practice <TARGET> [--practice-dir DIR] [--lang py\|cpp\|java\|sql] [--overwrite] [--check] [--dot-bin PATH]` | `content_data/` 기반 `practice/<도서>/<장>/<절>/` 4대 표준 파일(`README.md`, `PITFALLS.md`, `main.*`, `test.*`) 생성/보강 또는 검증(`--check`) | `content_data` 또는 프로젝트 디렉터리 | 실습 패키지 생성·PITFALLS 백필 또는 누락 검증. 종료 `0`/`1` |
| `snippet [QUERY] [--path DIR] [--list] [--status] [--verify SYMBOL] [--reviewer NAME] [--export [OUT]] [--export-blog [DIR]]` | `practice/` 내 `[[snippet]]`/`@snippet` 추출, SHA-256 인간 검증(`--verify`), 마크다운 대시보드(`tips/snippets.md`)·블로그 포스트(`tips/posts/`) 발행 | 프로젝트/practice 경로, 심볼·키워드 | 레지스트리(`tips/snippets_registry.json`), 대시보드/블로그 MD, 상태 리포트. 종료 `0`/`1` (`Ctrl-C` 시 `130`) |

```bash
# 오프라인 분류 트리 검토 및 보안 감사 (읽기 전용)
doctree classify
doctree audit --strict
doctree sync

# 레이아웃 프로필 조회 및 프로젝트 규격 검증
doctree layout get handcrafted directories --format lines
doctree scaffold handcrafted ~/githubs/freeride/databases --check

# 도서 OCR 현황 조회 및 스니펫 상태 확인
doctree ocr handcrafted-python --status
doctree snippet --path ~/githubs/freeride/handcrafted-cpp --status
```

---

##### 9. `git-commit-tool`

- **심링크 경로**: [`~/githubs/bin/git-commit-tool`](file:///Users/coralstay/githubs/bin/git-commit-tool) → [`coralstay-software-factory/components/coding-agent-git-commit-tool/install.sh`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/install.sh)
- **실제 훅 본체**: [`hooks/prepare-commit-msg`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/hooks/prepare-commit-msg), [`githooks/`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/githooks)
- **소속 저장소**: `coralstay-software-factory/components/coding-agent-git-commit-tool`
- **역할 및 내부 동작 원리**:
  - 대상 Git 저장소에 커밋 가능한 공용 훅 디스패처 `.githooks/{pre-commit,prepare-commit-msg}`와 플러그인(`.githooks/prepare-commit-msg.d/10-commit-format`, `.githooks/pre-commit.d/20-source-header`)을 설치하고 `core.hooksPath=.githooks`, `commit.template`을 설정한다.
  - 이미 다른 `core.hooksPath`나 수동 `.git/hooks/*`가 있으면 **Fail-Closed**로 덮어쓰지 않고 종료 `1`한다.
  - `.githooks/` 플러그인이 커밋 시 `git-commit-tool hook prepare-commit-msg "$@"`를 호출하면, `hooks/prepare-commit-msg`를 `exec`하여 커밋 메시지 형식 검증(`gitformat.conf`)과 AI/출처 트레일러 삽입을 수행한다(`--no-verify`로도 우회 불가).

| 서브커맨드/옵션 | 동작 | 입력 | 출력/종료코드 |
| :--- | :--- | :--- | :--- |
| `[install] [--plugins 이름,...] [target-repo-dir]` | 대상 Git 저장소(생략 시 `$PWD`)에 `.githooks/` 디스패처 + 선택 플러그인 복사, `core.hooksPath=.githooks` 및 `commit.template` 설정 (기존 커스텀 파일 보존) | 플러그인명: `commit-format`, `source-header` (생략 시 둘 다). 대상 Git 저장소 경로 | `.githooks/` 생성·유지 로그, git config 갱신. 종료: `0`(성공), `1`(비-git 저장소·충돌 `hooksPath`·비관리 훅·알 수 없는 플러그인·`python3` 부재) |
| `migrate [--plugins 이름,...] [target-repo-dir]` | 옛 방식(`core.hooksPath=<클론>/hooks`) 설치를 `.githooks` 구조로 멱등 마이그레이션 | 대상 Git 저장소 경로 | `.githooks/` 생성 및 `core.hooksPath=.githooks` 전환. 종료 `0`/`1` |
| `hook prepare-commit-msg <훅 인자...>` | `.githooks/prepare-commit-msg.d/10-commit-format` 플러그인 내부 진입점 (`hooks/prepare-commit-msg`를 `exec`) | Git 훅 인자(`$1=메시지 파일`, `$2=source`, `$3=ref`) | 커밋 메시지 검증 + 트레일러 삽입. 종료: `0`(통과), `1`(규칙 위반/미지원 훅) |
| `--no-global` | 하위 호환용 no-op 플래그 (전역 설치 안 함) | 플래그 | 무시하고 진행 |
| `--global` | 폐지된 전역 `init.templateDir` 옵션 — 즉시 거부 및 안내 출력 | 플래그 | stderr 폐지 안내 후 종료 `1` |
| `-h`, `--help`, `help` | 사용법 출력 | 없음 | stdout 사용법, 종료 `0` |

```bash
# 현재 저장소에 commit-format + source-header 훅 설치
git-commit-tool

# 특정 저장소에 commit-format 플러그인만 설치
git-commit-tool install --plugins commit-format ~/githubs/my-repo

# 옛 방식 hooksPath 설치를 .githooks로 마이그레이션
git-commit-tool migrate ~/githubs/my-repo
```

---

##### 10. `krayctl`

- **심링크 경로**: [`~/githubs/bin/krayctl`](file:///Users/coralstay/githubs/bin/krayctl) → [`dev-tools/ebpf-wire-to-code-tracer/krayctl`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/krayctl)
- **실제 모듈**: [`kray/__init__.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/kray/__init__.py), [`kray/help_docs.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/kray/help_docs.py), [`kray/host_ops.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/kray/host_ops.py), [`kray/verify_scenarios.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/kray/verify_scenarios.py), [`kray/remote_target.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/kray/remote_target.py)
- **소속 저장소**: `dev-tools/ebpf-wire-to-code-tracer`
- **역할 및 내부 동작 원리**:
  - 셸 스크립트 없이 순수 Python 3 `execve`(`shell=False`)로 동작하는 **7-Layer eBPF Wire-to-Code Tracer** 운영 제어 CLI(`v2.0.0`).
  - macOS 호스트에서는 `rsync`로 워크스페이스를 Rocky Linux 9.8 aarch64 VM(`KRAY_HOST`/`VM_HOST`, 기본 `ebpf-vm`, 디렉터리 `KRAY_DIR`/`VM_DIR`, 기본 `ebpf-wire-to-code-tracer`)에 동기화한 뒤 `ssh`로 `kray/remote_target.py`를 호출하며, Linux 게스트 안에서는 로컬 직접 실행한다.
  - BSD `<sysexits.h>` 표준 종료 코드(`0` OK, `2` 잘못된 명령, `64` USAGE, `65` DATAERR, `69` UNAVAILABLE, `70` SOFTWARE, `71` OSERR, `77` NOPERM)와 stdout/stderr 스트림 분리를 엄격히 준수한다.

| 서브커맨드/옵션 | 동작 | 입력 | 출력/종료코드 |
| :--- | :--- | :--- | :--- |
| `-v`, `-V`, `--version`, `version` | 버전(`2.0.0`) 및 타겟 커널 정보 출력 | 없음 | stdout 버전 정보, 종료 `0` |
| `-h`, `--help`, `help [subcmd]` | 전체 도움말 또는 개별 서브커맨드 매뉴얼 출력 | `[subcmd]` (예: `trace`, `verify`, `proto`) | stdout 매뉴얼, 종료 `0` |
| `status` | 타겟 VM SSH 연결, 커널 릴리스, BTF(`/sys/kernel/btf/vmlinux`), BPF JIT, Clang, bpftool, Cgroups v2 점검 | `KRAY_HOST`, `KRAY_DIR` | 환경 진단 리포트. 종료 `0`(정상)/`1`(비정상) |
| `sync` | 로컬 워크스페이스를 타겟 VM으로 `rsync -avz --delete` 동기화 (`.git`, `references`, 바이너리 제외) | `KRAY_HOST`, `KRAY_DIR` | 동기화 로그. 종료: `rsync` 종료 코드 |
| `build` | `sync` 후 VM에서 6개 마이크로 BPF 모듈, 통합 `tracer_kernel_bpf.o`, `tracer_kernel.skel.h`, `tracer_daemon`, `test_progs`, `mock_server`, `libcrypto_mock.so` 컴파일 | 타겟 VM 컴파일러/bpftool | 원격 빌드 로그. 종료 `0`/`!=0` |
| `selftest [all\|l2\|l3\|l4\|l5\|l6\|l7]` | `sync` 후 VM에서 네이티브 C BPF 스켈레톤 셀프테스트(`sudo ./test_progs <layer>`) 실행 | 레이어 필터(기본 `all`) | 7개 레이어 셀프테스트 PASS/FAIL 결과. 종료 `0`/`1` |
| `trace [옵션] [URL_PATH]` | 실시간 7-Layer eBPF 추적 실행 (`-L/--layer 2..7`, `-j/--json`, `-p/--port`, `-t/--pid`, `-i/--iface`, `-b/--binary`, `-s/--symbol`, `-o/--offset`, `-m/--min-latency-us`, `-d/--duration`, `-c/--max-events`, `-u/--url`, `-v/--verbose`, `--no-autostart`, `--proto`) | 필터/타겟 옵션 및 URL 경로(기본 `/compute?input=live_kray_eval`) | stdout: 상관 텔레메트리 또는 순수 JSONL(`-j`). 종료: `tracer_daemon` sysexits 코드 |
| `verify [list\|incidents\|all-11\|all-20\|all-100\|1..100\|inc1..inc20] [--live\|-l]` | 100개 실전 프로덕션 I/O·커널·장애 시나리오 명세 조회(기본) 또는 타겟 VM 실시간 실행(`--live`) | 시나리오 번호/별칭/배치명, `--live` | 시나리오 상세 카드 또는 실시간 커널 검증 결과. 종료 `0`/`2`(미등록 시나리오)/`1`(검증 실패) |
| `proto` (`frame`) `<list\|ports\|ieee\|inspect <proto>\|test>` | `kray_proto_dissector.py` 호출 — 22종 프로토콜 목록, 4대 포트 그룹, IEEE 802 표준, 패킷 트리/헥스덤프, 22/22 비트 정확 디코드 테스트 | 액션 및 프로토콜 ID(예: `http1`, `wifi`, `postgres`, `kafka`) | 프로토콜 분석 출력. 종료 `0`/`1` |
| `test [--failure\|-f] [--cli\|-c] [--scenarios\|-m] [--remote\|-r] [--suite\|-s] [--all]` | 기본: `test_live_packets.py`; 옵션별 실패조건(8종)·TLPI CLI 표준·105 시나리오 매트릭스·24개 통합 스위트·전체 7대 스위트 실행 | 테스트 모드 플래그 | 각 테스트 스위트 결과. 종료 `0`/`1` |
| `claims` | 타겟 VM에서 6대 실증 클레임(커널·ARM64 `dmb ishld`·방어 맵 BTF·라이브 BPF 로드·TLPI CLI·실패조건 5회) 검증 | `KRAY_HOST` | 6대 클레임 검증 로그. 종료 `0`/`1` |
| `run-all` | 7대 마스터 자동 테스트 스위트(350/350 테스트) 순차 전체 실행 | 로컬 + 타겟 VM | 전체 스위트 PASS/FAIL 요약. 종료 `0`/`1` |
| `chaos` | `test_verification_suite.py -v -k "adv_04\|adv_05\|adv_06\|adv_08"` 카오스/퍼징 스트레스 테스트 실행 | 없음 | 카오스 테스트 결과. 종료 `0`/`1` |
| `dashboard` | `tracer_agent.py`로 `trace_dashboard.html`·SVG 재생성 후 macOS `open`으로 브라우저 열기 | 없음 | `trace_dashboard.html`, `trace_output.{dot,svg}`, `ai_diagnosis.json`. 종료 `0`/`1` |
| `inspect` | `bpftool`, `ip`, `ss`, `curl`, `trace_pipe` 등 리눅스 운영자 명령 치트시트 출력 | 없음 | stdout 치트시트, 종료 `0` |
| `install [--user\|--system\|-s]` / `uninstall [--user\|--system]` | `~/.local/bin/krayctl` 또는 `/usr/local/bin/krayctl` 심링크 설치/제거 | 설치 범위 플래그 | 심링크 생성/제거. 종료 `0` |

```bash
# 로컬 오프라인 22종 프로토콜 검사 (VM 불필요)
krayctl proto list
krayctl proto inspect postgres
krayctl proto test

# 100개 실전 시나리오 카탈로그 확인 및 VM 실시간 실행
krayctl verify list
krayctl verify 1
krayctl verify 1 --live

# 타겟 VM 헬스체크 및 L4 TCP 계층 JSONL 추적
krayctl status
krayctl trace -L 4 -j -d 3
```

---

##### 11 & 12. `omnivim` 및 `omnivim-ai`

- **심링크 경로**:
  - [`~/githubs/bin/omnivim`](file:///Users/coralstay/githubs/bin/omnivim) → [`dev-tools/omnivim/bin/omnivim`](file:///Users/coralstay/githubs/dev-tools/omnivim/bin/omnivim) → `exec python3 scripts/omnivim_ai.py "$@"`
  - [`~/githubs/bin/omnivim-ai`](file:///Users/coralstay/githubs/bin/omnivim-ai) → [`dev-tools/omnivim/bin/omnivim-ai`](file:///Users/coralstay/githubs/dev-tools/omnivim/bin/omnivim-ai) → `exec python3 scripts/omnivim_ai.py "$@"`
- **실제 소스**: [`dev-tools/omnivim/scripts/omnivim_ai.py`](file:///Users/coralstay/githubs/dev-tools/omnivim/scripts/omnivim_ai.py)
- **소속 저장소**: `dev-tools/omnivim`
- **역할 및 내부 동작 원리**:
  - `omnivim`과 `omnivim-ai`는 완전히 동일한 래퍼로, OmniVim의 헤드리스 Neovim 키 실행·실습 자동 채점·macOS GUI 자동화(`computer_use.py`) 엔진을 제공한다.
  - `exec`/`solve`는 `nvim --clean --headless -n`에서 `scripts/headless_plugin_shims.lua`를 로드하고 `vim.api.nvim_replace_termcodes` + `vim.api.nvim_feedkeys(..., 'x', false)`로 실제 키 입력(`<Esc>`, `<C-v>`, 텍스트 객체, `.` 반복 등)을 10초 타임아웃 하에 실행·저장한다.
  - 모든 서브커맨드가 `--json` 공통 플래그를 지원하여 AI 에이전트가 구조화된 JSON으로 입출력할 수 있다.

| 서브커맨드/옵션 | 동작 | 입력 | 출력/종료코드 |
| :--- | :--- | :--- | :--- |
| `--json` *(전역/공통)* | 모든 서브커맨드 출력을 기계 판독용 JSON으로 포맷 | 플래그 | stdout JSON |
| `tips [--chapter CH] [--keyword KW]` | 144개 실습 팁 목록과 현재 완료 상태(`DONE`/`TODO`) 조회 | `--chapter`, `--keyword` 필터(선택) | 팁 목록(텍스트 또는 JSON). 종료 `0` |
| `tip <id>` | 특정 팁의 개념·미션·권장 키·현재 파일·정답·완료 여부 상세 조회 | `<id>` (정수 `1..144`) | 상세 명세. 종료: `0`(존재), `1`(미존재, 텍스트 모드) |
| `exec --file <PATH> --keys <KEYS>` | 임의 로컬 파일에 Vim 키스트로크를 헤드리스 Neovim으로 직접 적용 | `--file` 대상 경로, `--keys` Vim 키 문자열 | 파일 수정 결과. 종료 `0`(성공)/`1`(실패) |
| `solve <id> [--keys <KEYS>]` | 팁을 원본으로 `reset` → 키스트로크(생략 시 권장 키) 헤드리스 실행 → `check` 자동 채점 | `<id>`, `--keys`(선택) | PASS/FAIL 및 diff 보고서. 종료 `0`(PASS)/`1`(FAIL) |
| `check <id>` | `difflib.unified_diff`로 실습 파일과 정답 파일 정확 일치 판정 | `<id>` | PASS/FAIL 및 diff. 종료 `0`/`1` |
| `reset <id>` | `.original_*` 백업에서 해당 팁의 `practice.*` 원본 복구 | `<id>` | 복구 경로. 종료 `0`/`1` |
| `gui <action> [--app <APP>]` | macOS AppleScript(`osascript`)로 JetBrains/VS Code에 OmniVim 통합 단축키 주입 | `<action>` (22종: `compile`, `run-test`, `debug`, `format`, `rename`, `focus-editor`, `explorer`, `terminal` 등), `--app`(선택) | 주입 성공/실패 메시지. 종료 `0`/`1` |
| `keymaps` | 크로스-IDE 통합 키맵 매트릭스(`<Space>` 리더 및 7대 니모닉 프리픽스) 출력 | 없음 | 키맵 매트릭스(텍스트/JSON). 종료 `0` |

```bash
# 팁 목록 JSON 조회 및 1번 팁 상세 확인
omnivim tips --chapter ch01 --json
omnivim-ai tip 1

# 1번 팁 헤드리스 자동 풀이·채점 후 원복
omnivim-ai solve 1 --json
omnivim-ai reset 1

# 통합 키맵 조회 및 macOS GUI 액션 주입
omnivim keymaps
omnivim-ai gui format --app "IntelliJ IDEA"
```

---

##### 13. `practice` (OmniVim 실습 런처)

- **심링크 경로**: [`~/githubs/bin/practice`](file:///Users/coralstay/githubs/bin/practice) → [`dev-tools/omnivim/bin/practice`](file:///Users/coralstay/githubs/dev-tools/omnivim/bin/practice) → `exec bash scripts/practice.sh "$@"`
- **실제 소스**: [`dev-tools/omnivim/scripts/practice.sh`](file:///Users/coralstay/githubs/dev-tools/omnivim/scripts/practice.sh), [`scripts/interactive_menu.py`](file:///Users/coralstay/githubs/dev-tools/omnivim/scripts/interactive_menu.py)
- **소속 저장소**: `dev-tools/omnivim`
- **역할 및 내부 동작 원리**:
  - 144개 Practical Vim 실습 팁의 미션 요약을 터미널에 출력하고, 지정한 에디터(Vim/Neovim/VS Code/IntelliJ IDEA/CLion/PyCharm)로 `practice.*` 파일을 연다.
  - 인자 없이 TTY 터미널에서 실행하거나 `-i`/`--interactive`를 넘기면 `interactive_menu.py`로 `exec`하여 `fzf` + `bat` 실시간 README 미리보기 TUI 런처를 띄운다.

| 서브커맨드/옵션 | 동작 | 입력 | 출력/종료코드 |
| :--- | :--- | :--- | :--- |
| *(인자 없음, TTY)* / `-i`, `--interactive` | `fzf` 기반 144팁 대화형 검색·미리보기 TUI 실행 후 선택한 팁 열기 | 에디터 옵션 전달 가능 | `practice.sh <선택팁>`으로 프로세스 교체(`execvp`). 비-TTY 시 종료 `1` |
| `<tip_number \| tip_name \| tip_dir>` | 해당 팁의 미션 요약 출력 후 에디터로 `practice.*` 열기 | 팁 번호(`1`), 이름(`tip01`), 부분 문자열 또는 경로 | 에디터 실행. 미존재 시 종료 `1` |
| `--vim` *(기본)* / `--nvim` / `--code` / `--idea` / `--clion` / `--pycharm` | 실습 파일을 열 에디터 지정 (JetBrains 3종은 macOS `open -a` 사용) | 팁 인자 뒤에 결합 | 지정 에디터 실행 |
| `--list` | `practice/` 아래 전체 팁 목록과 README 제목 출력 | 플래그 | stdout 팁 목록, 종료 `0` |
| `-h`, `--help` | 사용법 출력 | 없음 | stdout 사용법, 종료 `0` |

```bash
practice                  # fzf 대화형 TUI 런처 실행
practice 1                # Tip 1을 기본 vim으로 열기
practice 113 --nvim       # Tip 113을 Neovim으로 열기
practice 87 --code        # Tip 87을 VS Code로 열기
practice --list           # 전체 144팁 목록 조회
```

---

##### 14. `reset` (OmniVim 실습 초기화)

- **심링크 경로**: [`~/githubs/bin/reset`](file:///Users/coralstay/githubs/bin/reset) → [`dev-tools/omnivim/bin/reset`](file:///Users/coralstay/githubs/dev-tools/omnivim/bin/reset) → `exec bash scripts/reset.sh "$@"`
- **실제 소스**: [`dev-tools/omnivim/scripts/reset.sh`](file:///Users/coralstay/githubs/dev-tools/omnivim/scripts/reset.sh)
- **소속 저장소**: `dev-tools/omnivim`
- **역할 및 내부 동작 원리**:
  - 각 팁 폴더의 숨김 원본 백업 파일(`.original_*`)을 대상 `practice.*` 파일로 덮어써 편집 전 초기 상태로 복원한다. *(주의: macOS 기본 `/usr/bin/reset` 터미널 초기화 명령과 이름이 같으므로 `~/githubs/bin`이 PATH 앞에 있으면 OmniVim `reset`이 우선 실행된다.)*

| 서브커맨드/옵션 | 동작 | 입력 | 출력/종료코드 |
| :--- | :--- | :--- | :--- |
| `<tip_number \| tip_name \| tip_dir>` | 지정 팁 하나의 `practice.*`를 `.original_*`에서 복구 | 팁 번호·이름·경로 | 복구 완료 메시지. 종료 `0`/`1`(미존재 또는 백업 누락) |
| `--all` | 전체 144개 팁의 모든 실습 파일을 최초 상태로 일괄 덮어쓰기 복구 *(파괴적)* | 플래그 | 전체 복구 완료 출력. 종료 `0` |
| `-h`, `--help` | 사용법 출력 | 없음 | stdout 사용법, 종료 `0` (인자 생략 시 종료 `1`) |

```bash
reset 1
reset tip08
reset --all
```

---

##### 15. `source-header`

- **심링크 경로**: [`~/githubs/bin/source-header`](file:///Users/coralstay/githubs/bin/source-header) → [`dev-tools/source-header/source-header.py`](file:///Users/coralstay/githubs/dev-tools/source-header/source-header.py)
- **소속 저장소**: `dev-tools/source-header`
- **역할 및 내부 동작 원리**:
  - 외부 패키지 없이 Python 3 표준 라이브러리와 `git`만으로 소스 파일 머리 주석의 YAML 헤더(`--- ... ---`)를 파싱·검사·생성·갱신하는 도구다.
  - 확장자별 주석 접두사(`.py`/`.sh`/`.yaml`/`.toml`/`.rb` → `#`, `.js`/`.ts`/`.go`/`.rs`/`.java`/`.c`/`.cpp`/`.kt`/`.swift` → `//`, `.sql`/`.lua` → `--`, `.md` → 접두사 없음)를 자동 처리하고, 저장소 루트의 `.source-header.json`(`include`/`exclude` 글롭)과 `.mailmap`을 해석한다.
  - **10대 규칙 엔진(`RULES`)**: 헤더 누락/미닫힘(`H001`/`H002`), 필수 필드(`title`, `description`, `authors`, `license`, `status`, `created_date`, `updated_date`) 누락/빈 값(`F001`/`F005`), 미지 필드(`F002`), 타입 오류(`F003`/`F004`), 상태값(`draft`/`review`/`published`/`deprecated`/`archived`, `S001`), 날짜 형식(`D001`), 수명주기 필수 필드(`B1`~`B3`), 날짜 순서(`B4`), SPDX 라이선스 식·`SPDX-License-Identifier` 일치·저장소 `LICENSE` 계열 비교(`B5`/`L1`/`L2`), `upstream`의 `THIRD_PARTY_NOTICES.md` 등재(`B6`), `--staged` 본문 변경 시 `updated_date` 오늘 날짜 일치(`B8`) 및 부분 staged 차단(`B9`).

| 서브커맨드/옵션 | 동작 | 입력 | 출력/종료코드 |
| :--- | :--- | :--- | :--- |
| `lint [paths...] [--staged] [--since REF] [--strict]` | 헤더 규칙 검사 (`--staged`는 작업 트리가 아닌 `git show :path` 인덱스 검사 + B8 검사, `--since REF`는 CI용 diff 검사, `--strict`는 `F002`도 error 승격) | 파일/디렉터리(기본 `.`), `--staged`, `--since REF`, `--strict` | `<path>:<line>: <level>: <msg> (<code>)` 형식 출력. 종료: `0`(오류 없음), `1`(error 1건 이상), `2`(경로/ref 없음) |
| `init [paths...] [--license SPDX]` | 헤더가 없는 파일에만 `git log --follow --use-mailmap`으로 유도한 기본 헤더를 멱등 삽입 (기존 헤더 유지) | 파일/디렉터리(기본 `.`), `--license`(선택) | `<file>: header added`. 종료 `0` |
| `fix --staged` | stage된 파일 중 HEAD 대비 본문이 바뀐 파일의 `updated_date`만 오늘 날짜로 갱신하고 `git add` 재스테이징 (부분 staged 파일은 `B9` 오류로 보호) | `--staged` *(필수)* | `<file>: updated_date old -> new` 또는 `B9` 오류. 종료: `0`(성공), `1`(`B9` 오류), `2`(`--staged` 누락) |
| `status [paths...] [--status STATUS] [--task TASK_ID]` | 모든 소스 헤더를 모아 `STATUS / FILE / TASK / UPDATED` 프로젝트 상태 표 출력 | 경로(기본 `.`), `--status`, `--task`(대소문자 무시) | 정렬된 상태 표. 종료 `0` |
| `new <path> --title TITLE [--task ID] [--description DESC] [--license SPDX]` | 헤더(및 `.sh`/`.bash` shebang)가 채워진 새 소스 파일 생성 | 생성 경로, `--title` *(필수)*, 선택 메타데이터 | `<path>: created`. 종료: `0`(생성), `1`(이미 존재), `2`(주석 미지원 확장자) |
| `hook pre-commit` | `.githooks/pre-commit.d/20-source-header` 진입점 — 루트에 `.source-header.json`이 있을 때만(opt-in) `fix --staged` → `lint --staged` 순차 실행 | `pre-commit` | `fix` 실패 시 즉시 중단(B1), 이어서 `lint` 결과 반환. 종료 `0`/`1` |

```bash
# 현재 저장소 전체 헤더 린트 / staged 커밋 직전 검사
source-header lint
source-header lint --staged --strict

# 헤더 없는 파일에 git 이력 기반 헤더 일괄 초기화
source-header init src/

# 커밋 전 staged 파일 updated_date 자동 갱신 및 재스테이징
source-header fix --staged

# 특정 태스크·상태별 파일 현황 조회 및 새 파일 생성
source-header status --status draft --task TASK-1
source-header new scripts/helper.py --title helper --task TASK-2 --description "보조 스크립트"
```

---

##### 16. `work-order`

- **심링크 경로**: [`~/githubs/bin/work-order`](file:///Users/coralstay/githubs/bin/work-order) → [`coralstay-software-factory/components/claude-code-agile-hooks/scripts/work_order.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/scripts/work_order.py)
- **소속 저장소**: `coralstay-software-factory/components/claude-code-agile-hooks`
- **역할 및 내부 동작 원리**:
  - Backlog.md 프로젝트(`backlog/config.yml` 필수)의 `backlog/tasks/*.md` 프론트매터에서 `dependencies:`를 직접 파싱(서브프로세스 없음)하여, 미완료(상태가 `Done`이 아닌) 태스크를 **Kahn 위상 정렬**로 병렬/순차 실행 단계(Level 1..N)로 정렬해 `backlog/work-order.md`를 생성한다.
  - 첫 줄에 `<!-- work-order-hash: <sha256> -->`(미완료 ID + 의존성 집합만의 해시)를 기록하여 `require_work_order.py` 훅이 파일 재생성 없이 최신 여부를 판정할 수 있게 한다. 순환 의존 감지 시 **Fail-Closed**로 파일을 쓰지 않고 순환 경로를 출력하며 종료 `1`한다.

| 서브커맨드/옵션 | 동작 | 입력 | 출력/종료코드 |
| :--- | :--- | :--- | :--- |
| `[project_dir]` | `backlog/tasks/*.md` 의존성을 Kahn 위상 정렬하여 `backlog/work-order.md` 덮어쓰기 생성 | 프로젝트 경로 (생략 시 `$PWD`) | `<project_dir>/backlog/work-order.md` 작성, stdout `작성: <경로>`. 종료: `0`(성공), `1`(`backlog/config.yml` 없음 또는 순환 의존), `2`(인자 2개 이상) |
| `-h`, `--help`, `help` | 사용법 출력 | 없음 | stdout 사용법, 종료 `0` |

```bash
# 현재 Backlog 프로젝트의 작업 순서표 생성/갱신
work-order

# 특정 저장소 경로를 지정해 작업 순서표 생성
work-order ~/githubs/coralstay-software-factory
```

---

#### A-2. 외부 오픈소스 / 언어 / 개발 도구 CLI (39종 전수)

모든 외부 CLI는 `~/githubs/bin/<명령>` → `../opensource/in-use/<프로젝트>/current/...` 심볼릭 링크 구조를 거쳐 실체 바이너리로 연결된다(`brew` 30, `cask` 1, `oss` 6, `uv-tool` 1, `system` 1). 아래 7개 카테고리로 전수 정리한다.

##### 1) 런타임·백로그·GitHub·도움말 (4종)

| 명령어 | 심링크 타겟 → 실체 경로 (공급자·버전) | 역할 | 자주 쓰는 핵심 사용법 (예시) | 주요 입력 / 출력·종료코드 |
| :--- | :--- | :--- | :--- | :--- |
| `asdf` | [`../opensource/in-use/asdf/current/bin/asdf`](file:///Users/coralstay/githubs/opensource/in-use/asdf/current/bin/asdf) → `/opt/homebrew/Cellar/asdf/0.20.0/bin/asdf` (`brew` `0.20.0`) | 다언어 런타임 버전 매니저 (`.tool-versions` SSOT 기반) | `asdf current` · `asdf list` · `asdf install` · `asdf set -u python 3.12.13` · `asdf plugin list` | 입력: `~/.tool-versions`·로컬 `.tool-versions` / 출력: 활성 버전·플러그인 목록, 종료 `0`/`1` |
| `backlog` | [`../opensource/in-use/Backlog.md/current/dist/backlog`](file:///Users/coralstay/githubs/opensource/in-use/Backlog.md/current/dist/backlog) → [`Backlog.md/.../backlog`](file:///Users/coralstay/githubs/opensource/in-use/Backlog.md/upstream/node_modules/backlog.md-darwin-arm64/backlog) (`oss` `v1.55.3`) | Markdown 기반 로컬 칸반·드래프트·태스크·의사결정 관리 CLI | `backlog task list --plain` · `backlog task view TASK-1 --plain` · `backlog draft create "제목"` · `backlog draft promote DRAFT-1` · `backlog task edit TASK-1 -s "In Progress" --check-ac 1` · `backlog board` | 입력: `backlog/{config.yml,tasks,drafts,decisions}` / 출력: 카드 MD 생성·갱신, 종료 `0`/`1` |
| `gh` | [`../opensource/in-use/gh/current/bin/gh`](file:///Users/coralstay/githubs/opensource/in-use/gh/current/bin/gh) → `/opt/homebrew/Cellar/gh/2.102.0/bin/gh` (`brew` `2.102.0`) | GitHub 공식 CLI (저장소·PR·이슈·Actions·SSH 키·REST/GraphQL API) | `gh auth status` · `gh repo view --json visibility,isArchived` · `gh pr create --fill` · `gh pr list --state all` · `gh run watch` · `gh api repos/<owner>/<repo>/commits/main` | 입력: GitHub API 토큰·옵션 / 출력: 표·JSON(`--json`, `-q`), 종료 `0`/`1`/`4`(미인증) |
| `tldr` | [`../opensource/in-use/tlrc/current/bin/tldr`](file:///Users/coralstay/githubs/opensource/in-use/tlrc/current/bin/tldr) → `/opt/homebrew/Cellar/tlrc/1.13.1/bin/tldr` (`brew` `1.13.1`) | Rust 기반 고속 tldr-pages 명령어 요약 매뉴얼 클라이언트 (`tlrc`) | `tldr tar` · `tldr rsync` · `tldr --update` · `tldr -p linux ip` | 입력: 명령어명·플랫폼 / 출력: 핵심 실전 예시 카드, 종료 `0`/`1`(미등록 페이지) |

##### 2) 에디터·터미널·멀티플렉서·Git 뷰어·코드 통계 (8종)

| 명령어 | 심링크 타겟 → 실체 경로 (공급자·버전) | 역할 | 자주 쓰는 핵심 사용법 (예시) | 주요 입력 / 출력·종료코드 |
| :--- | :--- | :--- | :--- | :--- |
| `nvim` | [`../opensource/in-use/neovim/current/bin/nvim`](file:///Users/coralstay/githubs/opensource/in-use/neovim/current/bin/nvim) → `/opt/homebrew/Cellar/neovim/0.12.5_1/bin/nvim` (`brew` `0.12.5_1`) | Lua 내장 차세대 모달 에디터 (OmniVim 헤드리스 채점 엔진 겸용) | `nvim file.py` · `nvim --clean --headless -n file -c "lua ..." -c qall!` · `nvim -d a b` | 입력: 파일·Lua 스크립트 / 출력: 편집 버퍼·stdout/stderr, 종료 `0`/`1` |
| `vim` | [`../opensource/in-use/vim/current/bin/vim`](file:///Users/coralstay/githubs/opensource/in-use/vim/current/bin/vim) → `/opt/homebrew/Cellar/vim/9.2.1000/bin/vim` (`brew` `9.2.1000`) | 클래식 터미널 모달 에디터 (OmniVim 기본 실습 에디터) | `vim file.txt` · `vim -u ~/.vimrc -e -s -c q` *(구문 검사)* · `vimdiff a b` | 입력: 파일·vimrc / 출력: 편집 또는 Ex 검증 종료 `0`/`!=0` |
| `tmux` | [`../opensource/in-use/tmux/current/bin/tmux`](file:///Users/coralstay/githubs/opensource/in-use/tmux/current/bin/tmux) → `/opt/homebrew/Cellar/tmux/3.7c/bin/tmux` (`brew` `3.7c`) | 터미널 멀티플렉서 (세션 유지·윈도/패인 분할) | `tmux new -s work` · `tmux ls` · `tmux attach -t work` · `tmux kill-session -t work` | 입력: 서브커맨드·세션명 / 출력: TUI 멀티플렉서·세션 목록, 종료 `0`/`1` |
| `tmuxinator` | [`../opensource/in-use/tmuxinator/current/bin/tmuxinator`](file:///Users/coralstay/githubs/opensource/in-use/tmuxinator/current/bin/tmuxinator) → `/opt/homebrew/Cellar/tmuxinator/3.4.1/bin/tmuxinator` (`brew` `3.4.1`) | YAML 프로젝트 레이아웃으로 `tmux` 세션·패인 자동 구성 | `tmuxinator list` · `tmuxinator start <project>` · `tmuxinator stop <project>` · `tmuxinator doctor` | 입력: `~/.config/tmuxinator/*.yml` / 출력: 구성된 tmux 세션, 종료 `0`/`1` |
| `tig` | [`../opensource/in-use/tig/current/bin/tig`](file:///Users/coralstay/githubs/opensource/in-use/tig/current/bin/tig) → `/opt/homebrew/Cellar/tig/2.6.1/bin/tig` (`brew` `2.6.1`) | ncurses 기반 인터랙티브 Git 히스토리·스테이징·blame 브라우저 | `tig` · `tig status` · `tig blame path/to/file` · `tig --all` | 입력: Git 저장소·rev-list 옵션 / 출력: TUI 커밋 그래프·diff, 종료 `0`/`1` |
| `btop` | [`../opensource/in-use/btop/current/bin/btop`](file:///Users/coralstay/githubs/opensource/in-use/btop/current/bin/btop) → `/opt/homebrew/Cellar/btop/1.4.7/bin/btop` (`brew` `1.4.7`) | CPU·메모리·디스크·네트워크·프로세스 실시간 리소스 모니터 | `btop` · `btop -p 1` *(프리셋 지정)* · `btop --utf-force` | 입력: 시스템 메트릭 / 출력: TUI 실시간 대시보드, 종료 `0` |
| `bat` | [`../opensource/in-use/bat/current/bin/bat`](file:///Users/coralstay/githubs/opensource/in-use/bat/current/bin/bat) → `/opt/homebrew/Cellar/bat/0.26.1/bin/bat` (`brew` `0.26.1`) | 구문 강조·Git diff 마커·줄번호 지원 `cat` 대체재 (`fzf` 미리보기용) | `bat file.py` · `bat --color=always --style=plain README.md` · `bat -r 10:40 main.c` | 입력: 파일·stdin / 출력: ANSI 하이라이트 텍스트, 종료 `0`/`1` |
| `tokei` | [`../opensource/in-use/tokei/current/bin/tokei`](file:///Users/coralstay/githubs/opensource/in-use/tokei/current/bin/tokei) → `/opt/homebrew/Cellar/tokei/14.0.0/bin/tokei` (`brew` `14.0.0`) | 언어별 소스 코드·주석·빈 줄 고속 통계(LOC) 카운터 | `tokei .` · `tokei -o json src/` · `tokei -e node_modules -e .venv` | 입력: 디렉터리·제외 패턴 / 출력: 언어별 LOC 표 또는 JSON/YAML, 종료 `0` |

##### 3) 검색·퍼지 파인더·JSON/YAML 가공 (5종)

| 명령어 | 심링크 타겟 → 실체 경로 (공급자·버전) | 역할 | 자주 쓰는 핵심 사용법 (예시) | 주요 입력 / 출력·종료코드 |
| :--- | :--- | :--- | :--- | :--- |
| `rg` | [`../opensource/in-use/ripgrep/current/bin/rg`](file:///Users/coralstay/githubs/opensource/in-use/ripgrep/current/bin/rg) → `/opt/homebrew/Cellar/ripgrep/15.2.0/bin/rg` (`brew` `15.2.0`) | `.gitignore` 인식 초고속 정규식 재귀 검색기 (`ripgrep`) | `rg "pattern" src/` · `rg -n -t py "def main"` · `rg --files -g "*.md"` · `rg -F --hidden "literal"` | 입력: 패턴·경로 / 출력: 매칭 줄(파일:줄번호), 종료 `0`(매치)/`1`(없음)/`2`(오류) |
| `fzf` | [`../opensource/in-use/fzf/current/bin/fzf`](file:///Users/coralstay/githubs/opensource/in-use/fzf/current/bin/fzf) → [`fzf/v0.74.5/bin/fzf`](file:///Users/coralstay/githubs/opensource/in-use/fzf/v0.74.5/bin/fzf) (`oss` `v0.74.5`) | 범용 커맨드라인 인터랙티브 퍼지 파인더 (`omnivim` TUI 런처 핵심) | `rg --files \| fzf --preview 'bat --color=always {}'` · `fzf --delimiter='\t' --with-nth=1` | 입력: stdin 줄 목록 / 출력: 선택 항목 stdout, 종료 `0`(선택)/`1`(매치 없음)/`130`(ESC/Ctrl-C) |
| `fzf-tmux` | [`../opensource/in-use/fzf/current/bin/fzf-tmux`](file:///Users/coralstay/githubs/opensource/in-use/fzf/current/bin/fzf-tmux) → [`fzf/v0.74.5/bin/fzf-tmux`](file:///Users/coralstay/githubs/opensource/in-use/fzf/v0.74.5/bin/fzf-tmux) (`oss` `v0.74.5`) | `tmux` 팝업 또는 분할 패인 안에서 `fzf`를 여는 래퍼 스크립트 | `rg --files \| fzf-tmux -p 80%,70% --preview 'bat --color=always {}'` | 입력: stdin + `-p`/`-d`/`-r` 패인 옵션 / 출력: 선택 항목 stdout, 종료 `fzf`와 동일 |
| `jq` | [`../opensource/in-use/jq/current/bin/jq`](file:///Users/coralstay/githubs/opensource/in-use/jq/current/bin/jq) → `/usr/bin/jq` (`system` `1.7.1`) | 경량 스트리밍 JSON 쿼리·필터·변환 프로세서 | `jq -r '.items[] \| [.category, .flat_filename] \| @tsv' MANIFEST.json` · `jq -e '.status == "UP"'` | 입력: JSON 파일·stdin + 필터식 / 출력: 변환 JSON/원시 텍스트(`-r`), 종료 `0`/`1`(`-e` false)/`5`(파싱 오류) |
| `yq` | [`../opensource/in-use/yq/current/bin/yq`](file:///Users/coralstay/githubs/opensource/in-use/yq/current/bin/yq) → [`yq/v4.54.1/bin/yq`](file:///Users/coralstay/githubs/opensource/in-use/yq/v4.54.1/bin/yq) (`oss` `v4.54.1`) | Go 기반 YAML/JSON/XML/TOML 쿼리·편집 프로세서 (`mikefarah/yq` v4) | `yq -r '.projects[].usage_file // ""' infracost.yml` · `yq -o=json '.' config.yaml` · `yq -i '.version = "2"' file.yaml` | 입력: YAML/JSON/TOML 파일·stdin / 출력: 조회값 또는 `-i` 제자리 수정, 종료 `0`/`1` |

##### 4) 코드 린트·포매팅·정적 분석·정책 검증 (7종)

| 명령어 | 심링크 타겟 → 실체 경로 (공급자·버전) | 역할 | 자주 쓰는 핵심 사용법 (예시) | 주요 입력 / 출력·종료코드 |
| :--- | :--- | :--- | :--- | :--- |
| `ruff` | [`../opensource/in-use/ruff/current/bin/ruff`](file:///Users/coralstay/githubs/opensource/in-use/ruff/current/bin/ruff) → `/opt/homebrew/Cellar/ruff/0.16.5/bin/ruff` (`brew` `0.16.5`) | Rust 기반 초고속 Python 린터 + 포매터 (`doctree`/`handcrafted-python` 표준) | `ruff check src tests` · `ruff check --fix .` · `ruff format --check .` | 입력: `.py` 파일 + `pyproject.toml`/`ruff.toml` / 출력: 진단 목록·수정, 종료 `0`(깨끗)/`1`(위반)/`2`(설정 오류) |
| `vulture` | [`../opensource/in-use/vulture/current/bin/vulture`](file:///Users/coralstay/githubs/opensource/in-use/vulture/current/bin/vulture) → `~/.local/share/uv/tools/vulture/bin/vulture` (`uv-tool` `v2.16`) | Python 미사용 코드(Dead Code: 함수·변수·임포트·클래스) 정적 탐지기 | `vulture src/ tests/ --min-confidence 60` · `vulture --make-whitelist src/` | 입력: Python 경로·`[tool.vulture]` / 출력: 의심 항목 + 신뢰도(%), 종료 `0`(없음)/`3`(데드코드 발견) |
| `sqlfluff` | [`../opensource/in-use/sqlfluff/current/bin/sqlfluff`](file:///Users/coralstay/githubs/opensource/in-use/sqlfluff/current/bin/sqlfluff) → `/opt/homebrew/Cellar/sqlfluff/4.3.0/libexec/bin/sqlfluff` (`brew` `4.3.0`) | 멀티 방언(PostgreSQL/MySQL/Oracle/SQLite 등) SQL 린터·포매터 | `sqlfluff lint --dialect postgres query.sql` · `sqlfluff fix --dialect mysql schema.sql` | 입력: `.sql` 파일 + `--dialect` / 출력: 규칙 위반 보고·자동 수정, 종료 `0`/`1` |
| `shellcheck` | [`../opensource/in-use/shellcheck/current/bin/shellcheck`](file:///Users/coralstay/githubs/opensource/in-use/shellcheck/current/bin/shellcheck) → `/opt/homebrew/Cellar/shellcheck/0.11.0/bin/shellcheck` (`brew` `0.11.0`) | POSIX `sh`/`bash`/`dash`/`ksh` 정적 버그·인용·함정 분석기 | `shellcheck -x scripts/*.sh` · `shellcheck -s sh install.sh` · `shellcheck -f gcc *.sh` | 입력: 셸 스크립트 / 출력: SC 코드별 경고·오류, 종료 `0`(통과)/`1`(경고·오류) |
| `shfmt` | [`../opensource/in-use/shfmt/current/bin/shfmt`](file:///Users/coralstay/githubs/opensource/in-use/shfmt/current/bin/shfmt) → `/opt/homebrew/Cellar/shfmt/3.14.0/bin/shfmt` (`brew` `3.14.0`) | POSIX `sh`/Bash/mksh 소스 코드 자동 포매터 및 diff 검사기 | `shfmt -d -i 2 -ci scripts/` *(검사)* · `shfmt -w -i 2 -ci scripts/*.sh` *(적용)* | 입력: 셸 스크립트 / 출력: diff(`-d`) 또는 제자리 포맷(`-w`), 종료 `0`/`1`(차이·구문오류) |
| `actionlint` | [`../opensource/in-use/actionlint/current/bin/actionlint`](file:///Users/coralstay/githubs/opensource/in-use/actionlint/current/bin/actionlint) → `/opt/homebrew/Cellar/actionlint/1.7.12/bin/actionlint` (`brew` `1.7.12`) | GitHub Actions 워크플로(`.github/workflows/*.yml`) 정적 검사기 (내장 `shellcheck` 연동) | `actionlint` · `actionlint -color .github/workflows/ci.yml` | 입력: `.github/workflows/*.{yml,yaml}` / 출력: 표현식·스텝·셸 오류 목록, 종료 `0`/`1` |
| `conftest` | [`../opensource/in-use/conftest/current/bin/conftest`](file:///Users/coralstay/githubs/opensource/in-use/conftest/current/bin/conftest) → `/opt/homebrew/Cellar/conftest/0.69.0/bin/conftest` (`brew` `0.69.0`) | OPA Rego 정책(`policy/*.rego`) 기반 구조화 설정(K8s·Terraform·Dockerfile) 검증기 | `conftest test -p policy/ deploy/k8s/` · `conftest verify -p policy/` | 입력: 설정 파일 + Rego 정책 / 출력: FAIL/WARN/PASS 요약, 종료 `0`/`1` |

##### 5) 테스트·벤치마크·부하 테스트 (4종)

| 명령어 | 심링크 타겟 → 실체 경로 (공급자·버전) | 역할 | 자주 쓰는 핵심 사용법 (예시) | 주요 입력 / 출력·종료코드 |
| :--- | :--- | :--- | :--- | :--- |
| `bats` | [`../opensource/in-use/bats-core/current/bin/bats`](file:///Users/coralstay/githubs/opensource/in-use/bats-core/current/bin/bats) → [`bats-core/v1.14.0/bin/bats`](file:///Users/coralstay/githubs/opensource/in-use/bats-core/v1.14.0/bin/bats) (`oss` `v1.14.0`) | TAP 호환 Bash Automated Testing System 프레임워크 | `bats tests/` · `bats --tap -j 4 tests/*.bats` · `bats -f "pattern" tests/` | 입력: `*.bats` 테스트 파일 / 출력: TAP 결과, 종료 `0`(전체 통과)/`1`(실패) |
| `shellspec` | [`../opensource/in-use/shellspec/current/bin/shellspec`](file:///Users/coralstay/githubs/opensource/in-use/shellspec/current/bin/shellspec) → [`shellspec/0.29.0-dev/shellspec`](file:///Users/coralstay/githubs/opensource/in-use/shellspec/0.29.0-dev/shellspec) (`oss` `0.29.0-dev`) | BDD 스타일 POSIX 셸 스크립트 단위 테스트 프레임워크 (`dev-toolchain` 표준) | `shellspec` · `shellspec -s sh spec/lib_spec.sh` · `shellspec --format d` | 입력: `spec/*_spec.sh` + `.shellspec` / 출력: 스펙 통과/실패 요약, 종료 `0`/`101`(실패) |
| `hyperfine` | [`../opensource/in-use/hyperfine/current/bin/hyperfine`](file:///Users/coralstay/githubs/opensource/in-use/hyperfine/current/bin/hyperfine) → `/opt/homebrew/Cellar/hyperfine/1.20.0/bin/hyperfine` (`brew` `1.20.0`) | 통계적 커맨드라인 실행 시간 벤치마킹 도구 (워밍업·이상치 탐지·MD/JSON 내보내기) | `hyperfine --warmup 3 'rg foo' 'grep -r foo'` · `hyperfine --export-markdown bench.md './a' './b'` | 입력: 비교할 셸 명령어들 / 출력: 평균·표준편차·비율 비교표, 종료 `0`/`1` |
| `k6` | [`../opensource/in-use/k6/current/bin/k6`](file:///Users/coralstay/githubs/opensource/in-use/k6/current/bin/k6) → `/opt/homebrew/Cellar/k6/2.2.0/bin/k6` (`brew` `2.2.0`) | Grafana Go/JS 기반 HTTP/WebSocket/gRPC 부하·성능 테스트 CLI | `k6 run --vus 10 --duration 30s loadtest.js` · `k6 run --summary-export=out.json script.js` | 입력: JS 시나리오 스크립트 / 출력: p95/p99 지연·RPS·임계치 결과, 종료 `0`/`99`(임계치 위반) |

##### 6) 보안·시크릿·취약점·IaC 컴플라이언스 스캔 (3종)

| 명령어 | 심링크 타겟 → 실체 경로 (공급자·버전) | 역할 | 자주 쓰는 핵심 사용법 (예시) | 주요 입력 / 출력·종료코드 |
| :--- | :--- | :--- | :--- | :--- |
| `gitleaks` | [`../opensource/in-use/gitleaks/current/bin/gitleaks`](file:///Users/coralstay/githubs/opensource/in-use/gitleaks/current/bin/gitleaks) → `/opt/homebrew/Cellar/gitleaks/8.30.1/bin/gitleaks` (`brew` `8.30.1`) | Git 이력·워킹트리·디렉터리의 API 키/토큰/시크릿 유출 스캐너 (`upkeep` 재초기화 검증에 사용) | `gitleaks git --redact` · `gitleaks dir --no-banner --redact --report-format json --report-path out.json .` | 입력: Git/디렉터리 + `.gitleaks.toml` / 출력: 탐지 리포트, 종료 `0`(없음)/`1`(유출 감지) |
| `trivy` | [`../opensource/in-use/trivy/current/bin/trivy`](file:///Users/coralstay/githubs/opensource/in-use/trivy/current/bin/trivy) → `/opt/homebrew/Cellar/trivy/0.74.0/bin/trivy` (`brew` `0.74.0`) | 컨테이너 이미지·파일시스템·IaC·SBOM·시크릿 통합 보안 스캐너 | `trivy fs --scanners vuln,secret,misconfig .` · `trivy config infra/` · `trivy image --severity HIGH,CRITICAL app:latest` | 입력: 경로/이미지 + `.trivy.yaml` / 출력: CVE·설정오류 표·SARIF/JSON, 종료 `0`/`1`(`--exit-code 1`) |
| `checkov` | [`../opensource/in-use/checkov/current/bin/checkov`](file:///Users/coralstay/githubs/opensource/in-use/checkov/current/bin/checkov) → `/opt/homebrew/Cellar/checkov/3.3.10/libexec/bin/checkov` (`brew` `3.3.10`) | Terraform·Kubernetes·Dockerfile·GitHub Actions IaC 보안 정적 분석기 | `checkov -d infra/ --compact` · `checkov -f deploy/k8s/base/kustomization.yaml --quiet` | 입력: IaC 디렉터리/파일 + `.checkov.yaml` / 출력: CKV 정책 통과/실패 보고, 종료 `0`/`1` |

##### 7) IaC·Terraform·FinOps·Kubernetes·컨테이너 (8종)

| 명령어 | 심링크 타겟 → 실체 경로 (공급자·버전) | 역할 | 자주 쓰는 핵심 사용법 (예시) | 주요 입력 / 출력·종료코드 |
| :--- | :--- | :--- | :--- | :--- |
| `terraform` | [`../opensource/in-use/terraform/current/bin/terraform`](file:///Users/coralstay/githubs/opensource/in-use/terraform/current/bin/terraform) → `/opt/homebrew/Cellar/terraform/1.16.0/bin/terraform` (`brew` `1.16.0`) | 선언적 클라우드 인프라(IaC) 프로비저닝·검증·포맷 CLI | `terraform fmt -check -recursive` · `terraform init -backend=false && terraform validate` · `terraform plan` · `terraform output -json` | 입력: `*.tf`, `*.tfvars` / 출력: 플랜·상태·JSON 출력, 종료 `0`/`1`/`2`(`-detailed-exitcode` 변경 있음) |
| `tflint` | [`../opensource/in-use/tflint/current/bin/tflint`](file:///Users/coralstay/githubs/opensource/in-use/tflint/current/bin/tflint) → `/opt/homebrew/Caskroom/tflint/0.64.0/tflint` (`cask` `0.64.0`) | Terraform 전용 플러그인 린터 (AWS 리소스·인스턴스 타입·deprecated 문법 검사) | `tflint --init` · `tflint --recursive` · `tflint --chdir=infra/platform --format=compact` | 입력: `*.tf` + `.tflint.hcl` / 출력: 이슈 목록, 종료 `0`/`2`(이슈 발견)/`3`(오류) |
| `terraform-docs` | [`../opensource/in-use/terraform-docs/current/bin/terraform-docs`](file:///Users/coralstay/githubs/opensource/in-use/terraform-docs/current/bin/terraform-docs) → `/opt/homebrew/Cellar/terraform-docs/0.24.0/bin/terraform-docs` (`brew` `0.24.0`) | Terraform 모듈의 inputs/outputs/providers/resources 문서를 Markdown 등으로 자동 생성 | `terraform-docs markdown table infra/platform` · `terraform-docs markdown --output-file README.md --output-check infra/main` | 입력: 모듈 경로 + `.terraform-docs.yml` / 출력: 문서 텍스트·주입, 종료 `0`/`1`(`--output-check` 드리프트) |
| `infracost` | [`../opensource/in-use/infracost/current/bin/infracost`](file:///Users/coralstay/githubs/opensource/in-use/infracost/current/bin/infracost) → `/opt/homebrew/Cellar/infracost/2.16.2/bin/infracost` (`brew` `2.16.2` / `@oss` `v0.10.47`) | Terraform 코드 기반 클라우드 월간 예상 비용 산출 및 브랜치 간 비용 Diff (FinOps) | `infracost breakdown --config-file infracost.yml --format table` · `infracost diff --config-file infracost.yml --compare-to base.json` | 입력: `infracost.yml`, `INFRACOST_API_KEY` / 출력: 월 비용 표·JSON, 종료 `0`/`1` |
| `kubeconform` | [`../opensource/in-use/kubeconform/current/bin/kubeconform`](file:///Users/coralstay/githubs/opensource/in-use/kubeconform/current/bin/kubeconform) → `/opt/homebrew/Cellar/kubeconform/0.8.0/bin/kubeconform` (`brew` `0.8.0`) | 오프라인/온라인 JSON Schema 기반 고속 Kubernetes 매니페스트 검증기 | `kubectl kustomize deploy/k8s/profiles/core \| kubeconform -strict -summary` | 입력: K8s YAML 파일·stdin / 출력: Valid/Invalid/Errors 요약, 종료 `0`/`1` |
| `k3d` | [`../opensource/in-use/k3d/current/bin/k3d`](file:///Users/coralstay/githubs/opensource/in-use/k3d/current/bin/k3d) → `/opt/homebrew/Cellar/k3d/5.9.0/bin/k3d` (`brew` `5.9.0`) | 컨테이너(Docker/Podman) 위 경량 k3s Kubernetes 로컬 클러스터 매니저 | `k3d cluster create --config deploy/k8s/k3d/cluster.yaml` · `k3d cluster list` · `k3d cluster stop <name>` · `k3d cluster delete <name>` | 입력: 클러스터 설정 YAML / 출력: 로컬 kubeconfig 및 클러스터 제어, 종료 `0`/`1` |
| `podman` | [`../opensource/in-use/podman/current/bin/podman`](file:///Users/coralstay/githubs/opensource/in-use/podman/current/bin/podman) → `/opt/homebrew/Cellar/podman/6.1.4/bin/podman-remote` (`brew` `6.1.4`) | 데몬리스·루트리스 OCI 컨테이너·포드·이미지·머신 관리 CLI | `podman machine list` · `podman ps -a` · `podman compose up -d` · `podman build -t app:dev .` | 입력: Containerfile/Dockerfile·compose / 출력: 컨테이너/이미지 제어, 종료 `0`/`125` |
| `docker-compose` | [`../opensource/in-use/docker-compose/current/bin/docker-compose`](file:///Users/coralstay/githubs/opensource/in-use/docker-compose/current/bin/docker-compose) → `/opt/homebrew/Cellar/docker-compose/5.5.0/bin/docker-compose` (`brew` `5.5.0`) | 멀티 컨테이너 애플리케이션 정의(`compose.yaml`/`docker-compose.yml`) 기동·중지·로그 CLI | `docker-compose up -d --wait` · `docker-compose ps` · `docker-compose logs -f` · `docker-compose down -v` | 입력: `compose.yaml` / `docker-compose.yml` / 출력: 서비스 스택 제어, 종료 `0`/`1` |

---

### Part B. `~/githubs/bin/` 미등록 저장소별 CLI 도구 및 실행 스크립트 전수

전체 **21개 Git 저장소**와 **`freeride` 하위 스캐폴드 디렉터리 7개**를 전수 조사하여, `~/githubs/bin/`에 링크되지 않았지만 직접 실행할 수 있는 CLI, 실행 스크립트, 훅 본체, `Makefile`, `gradlew`, `package.json`, `docker-compose`, 운영/재현 스크립트를 저장소별로 정리한다. *(이미 Part A-1에서 다룬 `bin/` 직결 파일은 중복 매뉴얼 대신 역할 연결만 표기한다.)*

---

#### B-1. 프로필 & Coralstay Software Factory (5개 저장소)

##### 1) `.github-profile`
- **경로**: [`~/githubs/.github-profile`](file:///Users/coralstay/githubs/.github-profile)
- **CLI/스크립트 현황**: 없음 (`README.md`, `LICENSE`만 존재하는 GitHub 프로필 저장소).

##### 2) `coralstay-software-factory` (루트)
- **경로**: [`~/githubs/coralstay-software-factory`](file:///Users/coralstay/githubs/coralstay-software-factory)
- **CLI/스크립트 현황**: 루트 실행 스크립트 [`design/build-diagrams.py`](file:///Users/coralstay/githubs/coralstay-software-factory/design/build-diagrams.py)는 Part A-1의 `bin/build-diagrams`로 승격되어 있다. 나머지 실행 CLI는 하위 `components/*` 3개 독립 Git 저장소에 위치한다.

##### 3) `coralstay-software-factory/components/agent-orchestrator`
- **경로**: [`~/githubs/coralstay-software-factory/components/agent-orchestrator`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator)

| 경로 | 역할 및 동작 | 입력 (인자/옵션/환경변수) | 출력 / 생성물 / 종료코드 | 실행 예시 |
| :--- | :--- | :--- | :--- | :--- |
| [`gradlew`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/gradlew) ([`build.gradle.kts`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/build.gradle.kts)) | Java 25 Gradle 빌드·테스트·커버리지 검증·배포 바이너리 생성기 (`LINE`/`BRANCH` 100% JaCoCo 강제) | `installDist`(CLI 생성), `test`(`pending` 제외), `pendingTest`(`@Tag("pending")` 전용), `jacocoTestReport`, `jacocoTestCoverageVerification`, `check` | `build/install/agent-orchestrator/bin/agent-orchestrator`, `build/reports/jacoco/test/`. 종료 `0`/`1` | `./gradlew installDist` · `./gradlew check` · `./gradlew pendingTest` |
| [`scripts/make-sandbox.sh`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/scripts/make-sandbox.sh) | `agent-orchestrator run` 실전 검증용 일회용 원격 없는 Git+Backlog 저장소(`SB-1` 카드 1건: `hello.txt`) 생성 | `<경로>` (필수 1개; 이미 존재하면 거부) | 새 샌드박스 Git 저장소 초기화 + 다음 단계(`git commit --allow-empty -S -m "Plan-Approved: SB-1"`) 안내 출력. 종료 `0`/`1`/`2` | `sh scripts/make-sandbox.sh ~/githubs-work/ao-sandbox` |
| [`design/build-diagrams.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/design/build-diagrams.py) | 이 컴포넌트의 `design/diagrams/*.{dot,mmd}`를 라이트/다크 대응 `.svg`로 렌더 | `dot`, `npx`+Chrome, `PUPPETEER_EXECUTABLE_PATH` | `design/diagrams/*.svg` 생성. 종료 `0`/`1` | `python3 design/build-diagrams.py` |

##### 4) `coralstay-software-factory/components/claude-code-agile-hooks`
- **경로**: [`~/githubs/coralstay-software-factory/components/claude-code-agile-hooks`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks)
- **참고**: `install.sh` → `bin/agile-hooks-install`, `scripts/work_order.py` → `bin/work-order`로 승격.

| 경로 | 역할 및 동작 | 입력 (인자/옵션/환경변수) | 출력 / 생성물 / 종료코드 | 실행 예시 |
| :--- | :--- | :--- | :--- | :--- |
| [`scripts/merge_settings.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/scripts/merge_settings.py) | `settings.hooks.json`을 `~/.claude/settings.json`에 추가 전용 병합 + 옛 `claude-rails/` 경로 자동 마이그레이션 + 왕복 검증 후 원자적 교체 | `<settings.json> <settings.hooks.json>` (필수 2개) | `<settings.json>.bak.<epoch>` 백업 생성 및 병합 결과 출력. 종료 `0`(성공)/`1`(깨진 JSON)/`2`(인자 오류) | `python3 scripts/merge_settings.py ~/.claude/settings.json settings.hooks.json` |
| [`hooks/recap_archive.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/recap_archive.py) | Claude Code 세션 recap(`away_summary`) 영구 보관 훅 **겸 직접 조회 CLI (`query` 서브커맨드)** | `query [--project SUBSTR] [--since YYYY-MM-DD] [--until YYYY-MM-DD] [--limit N] [--json]`, 환경변수 `CC_RECAP_ARCHIVE_DIR`, `CC_RECAP_PROJECTS_DIR` | 아카이브(`~/.claude/hooks-logs/recap-archive.jsonl`)에서 조건 일치 recap을 텍스트 또는 JSONL 출력. 종료 `0` | `python3 hooks/recap_archive.py query --project doctree --limit 10 --json` |
| [`design/build-diagrams.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/design/build-diagrams.py) | 애자일 훅 설계 다이어그램(`design/diagrams/*.{dot,mmd}`) SVG 빌드 | `dot`, `npx`+Chrome | `design/diagrams/*.svg` 생성. 종료 `0`/`1` | `python3 design/build-diagrams.py` |
| [`pyproject.toml`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/pyproject.toml) | `pytest` 수집 경로(`hooks`, `scripts`) 및 분기 커버리지 100%(`fail_under = 100`) 테스트 러너 설정 | `pytest --cov` | 테스트·커버리지 보고서. 종료 `0`/`1` | `pytest --cov` |
| [`hooks/*.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks) *(38종 이벤트 훅 본체)* | [`settings.hooks.json`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/settings.hooks.json)에 연결되어 Claude Code 라이프사이클 10개 이벤트에서 stdin JSON을 받아 검사·차단·로깅·보조 컨텍스트 주입 수행 | stdin: Claude Code 훅 JSON 페이로드 (`hook_event_name`, `tool_name`, `tool_input`, `cwd` 등) | stdout: JSON 결정/additionalContext 또는 stderr 차단 사유. 종료 `0`(허용)/`2`(차단) | *(Claude Code가 자동 실행; 단독 디버깅 시 `echo '{...}' \| python3 hooks/<hook>.py`)* |

<details>
<summary><strong>38종 <code>claude-code-agile-hooks/hooks/*.py</code> 이벤트별 매핑 전체 목록 (클릭하여 펼치기)</strong></summary>

- **SessionStart (7종)**: `session_start.py`, `session_logger.py`, `dead_rules_audit.py`, `standup_autopilot.py`, `bounty_board.py`, `context_flags.py`, `recap_archive.py`
- **UserPromptSubmit (4종)**: `instructions_audit.py`, `session_logger.py`, `dead_end_registry.py`, `pipeline_trace.py`
- **PreToolUse — `Edit|Write` (4종)**: `require_active_task.py`, `dead_end_registry.py`, `require_test_first.py`, `require_test_layout.py`
- **PreToolUse — `Bash` (16종)**: `pre_commit_check.py`, `backlog_commit_scope.py`, `require_draft_first.py`, `require_implementation_plan.py`, `require_stage_committed.py`, `require_work_order.py`, `require_test_first.py`, `require_design_propagation.py`, `dedup_drift_guard.py`(`git *`), `pre_push_check.py`, `pre_push_coverage_check.py`, `require_coverage_on_done.py`, `block_dangerous_commands.py`, `pre_git_safety_check.py`, `case_insensitive_guard.py`, `pr_provenance_stamp.py`(`gh pr create*`)
- **PreToolUse — `Read|Edit|Write|Bash` / `Bash|Edit|Write` / 전체 (4종)**: `protect_secrets.py`, `protect_tests.py`, `config_guard.py`, `instructions_audit.py`
- **PostToolUse (7종)**: `session_logger.py`, `nerf_receipts.py`, `pipeline_trace.py`, `auto_stage.py`, `dead_rules_audit.py`, `bounty_board.py`, `context_hogs.py`
- **PostToolUseFailure (1종)**: `nerf_receipts.py`
- **Stop (6종)**: `block_stop_if_dirty.py`, `reserved_tag_guard.py`, `nerf_receipts.py`, `standup_autopilot.py`, `context_flags.py`, `pipeline_trace.py`
- **SessionEnd (4종)**: `session_logger.py`, `dead_rules_audit.py`, `standup_autopilot.py`, `recap_archive.py`
- **ConfigChange / PreCompact / PermissionRequest / InstructionsLoaded (5종)**: `config_watch.py`, `pre_compact_backup.py`, `context_flags.py`, `permission_auto_allow.py`, `instructions_audit.py`

</details>

##### 5) `coralstay-software-factory/components/coding-agent-git-commit-tool`
- **경로**: [`~/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool)
- **참고**: `install.sh` → `bin/git-commit-tool`로 승격.

| 경로 | 역할 및 동작 | 입력 (인자/옵션/환경변수) | 출력 / 생성물 / 종료코드 | 실행 예시 |
| :--- | :--- | :--- | :--- | :--- |
| [`hooks/prepare-commit-msg`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/hooks/prepare-commit-msg) | 커밋 메시지 형식 검증(`gitformat.conf`) + 에디터 경로 차단 + AI/출처 트레일러 자동 삽입 본체 (`--no-verify` 우회 불가) | `$1=메시지 파일`, `$2=source`, `$3=ref`, 환경변수 `AI_AGENT`, `CLAUDE_CODE_SESSION_ID`, `gitformat.aiModel` | 메시지 파일에 트레일러 삽입 또는 stderr 위반 사유. 종료 `0`(통과)/`1`(차단) | `git-commit-tool hook prepare-commit-msg .git/COMMIT_EDITMSG message` |
| [`githooks/pre-commit`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/githooks/pre-commit) · [`githooks/prepare-commit-msg`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/githooks/prepare-commit-msg) | `.githooks/<훅>.d/*` 플러그인을 이름순 실행하는 공용 디스패처 템플릿 (`127` 명령 부재 시 경고 후 통과, 비실행 파일 경고) | Git 훅 인자 `"$@"` | 플러그인 실행 결과 전파. 종료 `0` 또는 첫 실패 플러그인 코드 | *(대상 저장소 `.githooks/`에 복사되어 `core.hooksPath=.githooks`로 자동 실행)* |
| [`githooks/prepare-commit-msg.d/10-commit-format`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/githooks/prepare-commit-msg.d/10-commit-format) · [`githooks/pre-commit.d/20-source-header`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/githooks/pre-commit.d/20-source-header) | 각각 `exec git-commit-tool hook prepare-commit-msg "$@"` 및 `exec source-header hook pre-commit "$@"` 한 줄 플러그인 템플릿 | Git 훅 인자 | 해당 CLI 훅 실행. PATH 미존재 시 `127` 반환 | *(디스패처가 자동 실행)* |
| [`design/build-diagrams.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/design/build-diagrams.py) | 이 저장소의 `design/diagrams/*.dot` → `.svg` 렌더러 | `dot` | `design/diagrams/*.svg` 생성. 종료 `0`/`1` | `python3 design/build-diagrams.py` |

---

#### B-2. 개발 도구 (`dev-tools/*`, 5개 저장소)

##### 6) `dev-tools/central-docs-collector`
- **경로**: [`~/githubs/dev-tools/central-docs-collector`](file:///Users/coralstay/githubs/dev-tools/central-docs-collector) (`central-docs-collector.py` → `bin/central-docs`)

| 경로 | 역할 및 동작 | 입력 | 출력 / 종료코드 | 실행 예시 |
| :--- | :--- | :--- | :--- | :--- |
| [`test_central_docs_collector.py`](file:///Users/coralstay/githubs/dev-tools/central-docs-collector/test_central_docs_collector.py) | 6대 관점 분류기·시크릿 차단·프롬프트 추출·타겟 경로 가드레일·주석 명세표 동기화 단위/통합 테스트 스위트 | `unittest` 표준 인자 (`-v`, `-k` 등) | 테스트 결과 출력. 종료 `0`/`1` | `python3 -m unittest -v test_central_docs_collector.py` (또는 `central-docs --test`) |

##### 7) `dev-tools/dev-toolchain`
- **경로**: [`~/githubs/dev-tools/dev-toolchain`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain) (`install.sh` → `bin/dev-toolchain`, `uninstall.sh` → `bin/dev-toolchain-uninstall`)

| 경로 | 역할 및 동작 | 입력 (인자/옵션/환경변수) | 출력 / 생성물 / 종료코드 | 실행 예시 |
| :--- | :--- | :--- | :--- | :--- |
| [`scripts/oss_sync.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/oss_sync.sh) | 전역/로컬 `.tool-versions` 및 `@oss` 48종 조회·동기화 본체 (`dev-toolchain status\|current\|project\|sync`의 실체) | `status\|current\|project <이름>\|sync\|help`, `TOOL_VERSIONS_FILE` | `@oss` 번들·worktree·심링크 동기화. 종료 `0`/`1` | `sh scripts/oss_sync.sh status` |
| [`scripts/workspace.py`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/workspace.py) | `workspace/{repos,links,tools}.tsv` SSOT 비교·링크·부트스트랩·도구설치·캡처 본체 (`dev-toolchain workspace`의 실체) | `status\|link\|bootstrap\|capture\|tools [status\|install\|capture]`, `--dry-run`, `--force`, `WORKSPACE_ROOT`, `WORKSPACE_MANIFEST_DIR`, `WORKSPACE_GIT_TIMEOUT`, `WORKSPACE_TOOLS_TIMEOUT` | 워크스페이스/도구 상태표 또는 복원·캡처. 종료 `0`/`1`/`2` | `python3 scripts/workspace.py tools status` |
| [`scripts/lint/check-hardcoded-paths.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/lint/check-hardcoded-paths.sh) | `.asdf`, `/opt/homebrew`, `/usr/local`, `$HOME/.asdf` 리터럴 하드코딩 회귀 탐지 린터 (allowlist 지원) | `[file ...]` (생략 시 제품 스크립트 전체 스캔) | 위반 시 `file:line: 사유` stderr 출력 및 종료 `1`, 깨끗하면 종료 `0` | `sh scripts/lint/check-hardcoded-paths.sh` |
| [`scripts/install/main.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/install/main.sh) + [`00_select.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/install/00_select.sh) ~ [`07_validate.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/install/07_validate.sh) | 독립 실행 가능한 8개 설치 단계 스크립트 (`00` 언어선택 → `01` asdf부트스트랩 → `02` 플러그인 → `03` 시스템의존성 → `04` 셸환경 → `05` 런타임 → `06` 전역설정 → `07` 검증) | `DRY_RUN=true\|false`, `TOOL_VERSIONS_FILE`, `--all`, `--yes`, `--local[=DIR]` | 단계별 설치/검증 결과. 종료 `0`/`1` | `DRY_RUN=true sh scripts/install/07_validate.sh` |
| [`scripts/uninstall/main.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/uninstall/main.sh) + [`01_uninstall_runtimes.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/uninstall/01_uninstall_runtimes.sh) ~ [`06_validate_teardown.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/uninstall/06_validate_teardown.sh) | 독립 실행 가능한 6개 제거 단계 스크립트 (`01` 런타임 → `02` 플러그인 → `03` 환경변수정리 → `04` 시스템의존성 → `05` asdf본체 → `06` 잔재검증) | `DRY_RUN=true\|false`, `--yes` | 단계별 제거 및 잔재 점검. 종료 `0`/`1` | `DRY_RUN=true sh scripts/uninstall/06_validate_teardown.sh` |
| [`spec/*_spec.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/spec) *(19개 스펙)* | ShellSpec BDD 단위/통합 테스트 스위트 (`.shellspec` 설정) | `shellspec` 옵션 | 전 단계 스크립트 회귀 테스트. 종료 `0`/`101` | `shellspec` |

##### 8) `dev-tools/ebpf-wire-to-code-tracer`
- **경로**: [`~/githubs/dev-tools/ebpf-wire-to-code-tracer`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer) (루트 심링크 `~/githubs/ebpf-wire-to-code-tracer`, `krayctl` → `bin/krayctl`)

| 경로 | 역할 및 동작 | 입력 (인자/옵션/환경변수) | 출력 / 생성물 / 종료코드 | 실행 예시 |
| :--- | :--- | :--- | :--- | :--- |
| [`Makefile`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/Makefile) · [`progs/Makefile`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/progs/Makefile) | 커널 스타일 CO-RE BPF(`clang -target bpf -mcpu=v3`), `bpftool` 스켈레톤, C 데몬/셀프테스트, C++ mock 바이너리 및 시뮬레이션 라이브러리 빌드 하네스 | 타깃: `all`, `bpf`, `skeleton`, `progs-skeletons`, `tracer_daemon`, `test_progs`, `mock-binaries`, `sim-lib`, `test`, `vmtest`, `vmtest-load`, `vmtest-skeleton`, `vmtest-progs`, `vmtest-trace`, `install`, `uninstall`, `clean`. 변수: `ARCH`, `VM_HOST`, `VM_DIR`, `CLANG_BPF` | `tracer_kernel_bpf.o`, `tracer_kernel.skel.h`, `progs/*.{bpf.o,skel.h}`, `tracer_daemon`, `test_progs`, `mock_server`, `libcrypto_mock.so`, `libtracer_kernel_sim.{dylib,so}`. 종료 `0`/`2` | `make all` · `make -C progs all` · `make test` · `make vmtest` |
| [`tracer_agent.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/tracer_agent.py) | 7-Layer Pre-Compute·ALU 분석기, 3-Tier ELF/DWARF/Stripped 심볼리케이터, Graphviz SVG/Mermaid/Flamegraph/HTML 대시보드 생성기, 대화형 TUI 및 **MCP(JSON-RPC stdio) / REST HTTP 서비스 게이트웨이** | `--mode {live,simulate}`, `--ui {none,web,tui}`, `--serve {none,mcp,rest}`, `--net-layer {all,l2,l3,l4,socket,syscall,sched,l7}`, `--proto {all,tcp,udp,icmp,arp,ipv4,ipv6,unix,tls}`, `--discover-ports`, `--ui-port`/`--rest-port` (기본 8090), `--html-out`, `--pid`, `--binary`, `--lib`, `--port` (기본 8080/`all`), `--iface`, `--out`, `--ai-report`, `--focus-symbol`, `--uprobe-offset`, `--simulate-drops`, `--fast-mode`, `--compare BASELINE PATCHED` | `trace_output.{dot,svg}`, `ai_diagnosis.json`, `trace_dashboard.html`, 7-Layer 매트릭스 stdout, 또는 MCP/REST 서버 구동. 종료 `0`/`1` | `python3 tracer_agent.py --mode simulate --net-layer all` · `python3 tracer_agent.py --serve mcp` · `python3 tracer_agent.py --ui web --ui-port 8090` · `python3 tracer_agent.py --compare base.json patched.json` |
| [`kray_proto_dissector.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/kray_proto_dissector.py) | OSI L2~L7 22종 프로토콜(Ethernet/VLAN/Wi-Fi/BLE/ARP/IP/ICMP/TCP/UDP/UNIX/HTTP1·2/TLS/WS/DNS/Redis/MySQL/Postgres/Kafka/MQTT/SSH/NTP/NFS/SMB/FTP/iSCSI) 비트 정밀 해부기 | `list` \| `ports` \| `ieee` (`standards`) \| `inspect <proto>` (`show`/`dump`/`frame`) \| `test` (기본값) | 프로토콜 카탈로그·포트표·IEEE 802 가이드·필드 트리+헥스덤프·22/22 검증 결과. 종료 `0`/`1` | `python3 kray_proto_dissector.py inspect kafka` · `python3 kray_proto_dissector.py test` |
| [`kray/remote_target.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/kray/remote_target.py) | 타겟 Rocky Linux 9.8 aarch64 게스트 전용 순수 Python 실행기 (`krayctl`이 SSH로 원격 호출) | `status` \| `build` \| `selftest [layer]` \| `trace [옵션]` \| `verify-claims` \| `check-artifacts` \| `test-sigkill-recovery` \| `test-invalid-nic` \| `test-json-purity` \| `test-symbol-resolve` \| `test-selective-layer` \| `test-verdict-and-max-events` \| `verify-batch [START] [END]` | 원격 빌드·BPF 부착·배치 검증 결과 및 `live_trace.{log,json,maps}`. 종료 `0`/`1`/`2`/daemon sysexits | `python3 kray/remote_target.py status` · `python3 kray/remote_target.py verify-batch 1 11` |
| `tracer_daemon` ([`tracer_daemon.c`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/tracer_daemon.c)) | Linux 커널 상용 C eBPF 7-Layer 텔레메트리 데몬 (`getopt_long` + Kerrisk TLPI + `<sysexits.h>` + ARM64 `dmb ishld` 배리어) | `-p/--port <0..65535>`, `-t/--pid <pid>`, `-L/--layer <2..7\|l2..l7>`, `-i/--iface <dev>`, `-b/--binary <path>`, `-s/--symbol <name[,...]>`, `-o/--offset <hex[,...]>`, `-m/--min-latency-us <us>`, `-d/--duration <1..86400>`, `-c/--max-events <N>`, `-j/--json`, `-v/--verbose`, `-V/--version`, `-h/--help` | stdout: 텔레메트리 또는 JSONL(`-j`); stderr: 사전점검·`[VERDICT]` 병목 진단. 종료: `0`(OK), `64`(USAGE), `65`(DATAERR), `66`(NOINPUT), `69`(UNAVAILABLE), `71`(OSERR), `77`(NOPERM) | `sudo ./tracer_daemon -p 8080 -L 4 -j -d 3 -c 10` |
| `test_progs` ([`test_progs.c`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/test_progs.c)) | 커널 스타일 네이티브 C BPF 스켈레톤 7종 셀프테스트 러너 (`l2_xdp`..`l7_uprobe`, `unified_composite`) | `[all \| l2..l7 \| 1..7]` (생략 시 전체 7종) | `#1/7..#7/7 OK/FAILED` 요약. 종료 `0`/`1` | `sudo ./test_progs all` · `sudo ./test_progs l4` |
| [`mock_server`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/mock_server) ([`mock_server.cpp`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/mock_server.cpp)) | I/O 스레드 → Futex/CondVar 핸드오프 → 워커 스레드(`execute_storage_query`, `dlopen libcrypto_mock.so`) C++17 테스트 서버 | `[port]` (기본 8080), `--fast-storage`, `--once` 등 | HTTP 응답 및 의도적 병목/스톨 트리거(`/compute?input=gc_pause\|futex\|slow_consumer`). 종료 `0` | `./mock_server 8080` |
| 검증 테스트 스위트 5종: [`test_verification_suite.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/test_verification_suite.py), [`test_failure_conditions.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/test_failure_conditions.py), [`test_live_packets.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/test_live_packets.py), [`test_cli_standards.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/test_cli_standards.py), [`test_all_command_scenarios.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/test_all_command_scenarios.py) | 24개 통합/아키텍처 검증, 8대 장애조건 반복 신뢰성(`-i/--iterations N`, `-j/--json PATH`), 23개 실패킷 주입 검증, TLPI CLI 표준·스트림 분리 검증, 110개 전 명령 시나리오 매트릭스 검증 | `unittest`/`pytest` 인자 (`-v`, `-k`), `test_failure_conditions.py`는 `--iterations N --json PATH`, 환경변수 `KRAY_HOST`, `KRAY_DIR` | 각 테스트 리포트 및 JSON 아카이브. 종료 `0`/`1` | `python3 test_verification_suite.py -v` · `python3 test_failure_conditions.py --iterations 20` · `python3 test_all_command_scenarios.py` |

##### 9) `dev-tools/omnivim`
- **경로**: [`~/githubs/dev-tools/omnivim`](file:///Users/coralstay/githubs/dev-tools/omnivim) (`bin/{omnivim,omnivim-ai,practice,check,reset}` → `~/githubs/bin/`)

| 경로 | 역할 및 동작 | 입력 (인자/옵션/환경변수) | 출력 / 생성물 / 종료코드 | 실행 예시 |
| :--- | :--- | :--- | :--- | :--- |
| [`install.sh`](file:///Users/coralstay/githubs/dev-tools/omnivim/install.sh) | Vim·Neovim·IdeaVim·JetBrains 전 제품군·VS Code 설정을 타임스탬프 백업(`~/.vim_ide_backups/`) 후 일괄 배포하고 144팁 실습 스캐폴딩 + `verify_all.sh` 실행 | 인자 없음 (macOS/Linux 자동 감지) | `~/practical-vim/vimrc_practical.vim`, `~/.ideavimrc`, `~/.vimrc`, `~/.config/nvim/lua/config/keymaps.lua`, JetBrains/VS Code 키맵 배포. 종료 `0`/`1` | `bash install.sh` |
| [`verify_all.sh`](file:///Users/coralstay/githubs/dev-tools/omnivim/verify_all.sh) | Vim·Neovim·IdeaVim·JetBrains·VS Code 설정 배포 및 `vim -u ~/.vimrc -e -s -c q` 구문·144팁 존재 검증 | 인자 없음 | 항목별 PASS/FAIL 리포트. 종료 `0` | `bash verify_all.sh` |
| [`scripts/audit_all.py`](file:///Users/coralstay/githubs/dev-tools/omnivim/scripts/audit_all.py) | 9대 영역(Core Vim, IdeaVim, JetBrains XML, VS Code JSONC, Vim/Neovim 로드, 144팁 4종 파일, 스크립트 E2E, 문서 크기, AI CLI + MCP `initialize`) 전수 무결성 감사기 | 인자 없음 *(주의: 실행 중 Tip 1의 `practice.js`를 임시 덮어쓰고 reset으로 복구함)* | 9대 영역 PASS/FAIL/WARN 보고서. 종료 `0`(실패 0)/`1`(실패 존재) | `python3 scripts/audit_all.py` |
| [`scripts/generate_practice.py`](file:///Users/coralstay/githubs/dev-tools/omnivim/scripts/generate_practice.py) | `scripts/data/all_tips.py` 메타데이터에서 144개 실습 폴더(`README.md`, `practice.*`, `expected_*`, `.original_*`) 생성/검증 | `-f`/`--force`(기존 파일 덮어쓰기), `-v`/`--verify`(누락 검증만) | `practice/chXX/tipNN_*/` 생성 또는 검증 리포트. 종료 `0`/`1` | `python3 scripts/generate_practice.py --verify` |
| [`scripts/interactive_menu.py`](file:///Users/coralstay/githubs/dev-tools/omnivim/scripts/interactive_menu.py) | `fzf` + `bat` 실시간 README 미리보기 144팁 대화형 TUI 런처 (`fzf` 없으면 순수 터미널 검색 폴백; `practice -i`의 실체) | `[--vim\|--nvim\|--code\|--idea\|--clion\|--pycharm]` (TTY 필수) | 선택 팁으로 `practice.sh` `execvp`. 비-TTY 종료 `1` | `python3 scripts/interactive_menu.py --nvim` |
| [`scripts/computer_use.py`](file:///Users/coralstay/githubs/dev-tools/omnivim/scripts/computer_use.py) | macOS AppleScript(`osascript`) 기반 22종 IDE 단축키 GUI 자동화 브리지 (`omnivim gui`의 실체) | `<action> [target_app]` 또는 `-h`/`--help`/`--list` | 대상 앱 활성화 후 키 이벤트 주입 (macOS 접근성 권한 필요). 종료 `0`/`1` | `python3 scripts/computer_use.py --list` · `python3 scripts/computer_use.py run-test "IntelliJ IDEA"` |
| [`scripts/mcp_server.py`](file:///Users/coralstay/githubs/dev-tools/omnivim/scripts/mcp_server.py) | Anthropic MCP 사양(`2024-11-05`) 준수 stdio JSON-RPC 2.0 서버 — 6개 MCP 도구(`omnivim_list_tips`, `omnivim_get_tip`, `omnivim_solve_tip`, `omnivim_apply_vim_keys`, `omnivim_trigger_gui_action`, `omnivim_get_unified_keymap`) 노출 | stdin: 줄 단위 JSON-RPC 2.0 요청 (`initialize`, `tools/list`, `tools/call`, `ping`) | stdout: 줄 단위 JSON-RPC 응답; stderr: `[OmniVim-MCP]` 로그. 종료 `0` | `python3 scripts/mcp_server.py` *(MCP 클라이언트 설정에 등록)* |

##### 10) `dev-tools/source-header`
- **경로**: [`~/githubs/dev-tools/source-header`](file:///Users/coralstay/githubs/dev-tools/source-header) (`source-header.py` → `bin/source-header`)
- **추가 파일**: 실행 권한을 가진 헤더 템플릿 샘플 [`templates/python.py`](file:///Users/coralstay/githubs/dev-tools/source-header/templates/python.py), [`templates/shell.sh`](file:///Users/coralstay/githubs/dev-tools/source-header/templates/shell.sh) (직접 실행 CLI가 아닌 주석 설명 포함 레퍼런스 템플릿).

---

#### B-3. 풀스택 토이 프로젝트 (1개 저장소)

##### 11) `toy-project/react-next-spring-postgresql-terraform-aws`
- **경로**: [`~/githubs/toy-project/react-next-spring-postgresql-terraform-aws`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws)
- **오케스트레이션 구조**: 루트 [`Makefile`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/Makefile)(30개 타깃)이 모든 로컬·VM·k3d·SonarQube·FinOps·AWS 배포 스크립트의 단일 관문이며, macOS 호스트에서는 컨테이너가 필요한 작업(`test`, `test-integration`, `backend-test`, `backend-build`, `cost`, `sonar-*`)을 UTM Rocky Linux 9.8 개발 VM(`scripts/vm.sh`)으로 자동 프록시한다.

###### 11-1. 루트 `Makefile` · `backend/gradlew` · `frontend/package.json` · Compose 스택

| 진입점 / 경로 | 주요 타깃·스크립트 | 입력 (변수/환경변수) | 출력 / 동작 | 실행 예시 |
| :--- | :--- | :--- | :--- | :--- |
| [`Makefile`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/Makefile) | **테스트**: `test`, `test-integration`, `e2e`, `smoke` · **개발 VM**: `vm-create`, `vm-start`, `vm-stop`, `vm-status`, `vm-ssh` · **로컬 k3d**: `k3d-up`, `k3d-profile`, `k3d-smoke`, `k3d-stop`, `k3d-down` · **로컬 DB/앱**: `dev-db`, `dev-storage`, `dev-db-down`, `backend-run`, `backend-test`, `backend-build`, `frontend-install`, `frontend-dev`, `frontend-test`, `frontend-build` · **품질/비용/문서**: `sonar-up`, `sonar-down`, `sonar-status`, `sonar-scan`, `cost`, `cost-diff`, `diagrams` · **운영 배포**: `deploy`, `deploy-backend`, `deploy-frontend`, `put-secrets`, `tf-outputs`, `help` | `PROFILES`, `FORCE=1`, `SKIP_BUILD=1`, `DRY_RUN=1`, `COST_LIMIT`, `COST_LIMIT_USD`, `COST_BASE`, `PURGE=1`, `E2E_ARGS`, `SECRETS_FILE`, `PUT_SECRETS_FLAGS`, `SMOKE_BASE_URL` | 각 하위 스크립트·Gradle·npm·Compose 호출 (로컬 실행 타깃만 `.env`를 `scripts/local-env.sh`로 격리 로드) | `make help` · `make test` · `make vm-status` · `make k3d-up PROFILES=core` · `make deploy DRY_RUN=1` |
| [`backend/gradlew`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/gradlew) | Spring Boot 백엔드 빌드·실행·단위/통합 테스트·JaCoCo/Sonar 분석 | `bootRun`, `test`, `build`, `bootJar`, `jacocoTestReport`, `sonar` | `backend/build/libs/*.jar`, 테스트/커버리지 리포트 | `cd backend && ./gradlew test` |
| [`frontend/package.json`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/package.json) | Next.js 16 + React 19 + Vitest 프론트엔드 7개 스크립트 | `dev` (`next dev`), `build` (`next build`), `start` (`next start`), `lint` (`eslint`), `test` (`vitest run`), `test:watch`, `test:coverage` | 개발 서버(`:3000`), 정적 export(`frontend/out`), `lcov` 커버리지 | `cd frontend && npm test` · `npm run build` |
| Compose 명세 4종: [`docker-compose.yml`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/docker-compose.yml), [`deploy/docker-compose.prod.yml`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/docker-compose.prod.yml), [`deploy/sonar/compose.yaml`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/sonar/compose.yaml), [`frontend/e2e/docker-compose.e2e.yml`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/e2e/docker-compose.e2e.yml) | 로컬 개발(Postgres/MinIO), 운영 EC2, VM 단독 SonarQube, Playwright E2E 스택 정의 | `.env` 또는 `render-env.sh` 생성 `app.env`/`db.env` | 컨테이너 스택 기동·중지 | `docker compose up -d --wait postgres` |

###### 11-2. `scripts/*` · `deploy/*` · `infra/*` 실행 스크립트 전수

| 경로 | 역할 및 동작 | 입력 (인자/옵션/환경변수) | 출력 / 생성물 / 종료코드 | 실행 예시 |
| :--- | :--- | :--- | :--- | :--- |
| [`scripts/test.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/test.sh) · [`scripts/test-integration.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/test-integration.sh) | 리포·k8s·Terraform·백엔드·프론트 전체 테스트(`test.sh`) 및 Testcontainers 백엔드 통합 테스트(`test-integration.sh`); 실행 전 k3d 정지·Sonar 단독모드 충돌 차단 | macOS 시 VM 자동 프록시 | 테스트 스위트 전체 결과. 종료 `0`/`1` | `./scripts/test.sh` · `./scripts/test-integration.sh` |
| [`scripts/e2e.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/e2e.sh) | 로컬 compose·백엔드·`next dev` 스택을 프로세스 그룹(`_proc.sh`)으로 기동 → Playwright Chromium E2E 실행 → 자동 정리 | `[Playwright 인자...]` | E2E 리포트. 종료 `0`/`1` | `./scripts/e2e.sh --grep "login"` |
| [`scripts/vm.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/vm.sh) *(공용 `_vm.sh`)* | UTM Rocky Linux 9.8 개발 VM(`board-rocky9.8-*`) 생성·시작·종료·상태·SSH·원격명령 프록시 | `create` \| `start` \| `stop` \| `status` \| `ssh [명령]` \| `ssh-config` \| `preflight` \| `run <명령>` \| `on-mac`, `VM_STOP_TIMEOUT`(90초) | `~/.ssh/config.d/board-rocky9.8` 갱신, 신원/커널 버전 검증. 종료 `0`/`1`/`2` | `./scripts/vm.sh status` · `./scripts/vm.sh run make backend-test` |
| [`scripts/k3d.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/k3d.sh) *(공용 `_k3d.sh`)* | 로컬 k3d Kubernetes 플랫폼 관리 (사전 메모리/예산 `deploy/k8s/budgets.txt` 검사 필수, stdin Secret 적용, Job 실패 즉시 로그 출력) | `up` \| `profile` \| `smoke` \| `stop` \| `down` \| `stop-if-running <누가>`, `PROFILES`, `FORCE=1`, `SKIP_BUILD=1`, `K3D_WAIT_TIMEOUT`(300s), `SMOKE_TIMEOUT`(60s), `K3D_HTTP_PORT`(80) | 로컬 k3d 클러스터·프로필 제어 및 `/api/actuator/health` UP 검증. 종료 `0`/`1`/`2` | `PROFILES=core ./scripts/k3d.sh up` · `./scripts/k3d.sh smoke` |
| [`scripts/k8s-validate.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/k8s-validate.sh) | `kubectl kustomize` 렌더 → `kubeconform -strict` 오프라인 K8s 스키마 검증 | 인자 없음 | 프로필별 매니페스트 검증 결과. 종료 `0`/`1` | `./scripts/k8s-validate.sh` |
| [`scripts/sonar.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/sonar.sh) *(공용 `_sonar.sh`)* | VM Podman 단독 모드 SonarQube 기동·중지·상태·백엔드/프론트 품질게이트 스캔(`sonar.qualitygate.wait=true`) | `up` \| `down [--purge]` \| `status` \| `scan` \| `init` \| `refuse-if-running <누가>`, `SONAR_TOKEN`, `SONAR_CONFIG_DIR` | 품질 게이트 결과 (실패 시 non-zero). 종료 `0`/`1`/`2` | `./scripts/sonar.sh up` · `./scripts/sonar.sh scan` |
| [`scripts/cost.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/cost.sh) · [`scripts/cost-guard.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/cost-guard.sh) | `infracost.yml` 기반 Terraform 월 비용 추정·브랜치 Diff(`cost.sh`) 및 월 상한 USD 게이트 검사(`cost-guard.sh`, 기본 $30) | `cost.sh breakdown [상한USD] \| diff [기준ref]` (`COST_OUT_DIR`, `INFRACOST`); `cost-guard.sh [--project NAME] <json> [상한USD]` (`COST_LIMIT_USD`) | 비용 표/Diff JSON 출력; 상한 초과 시 종료 `1`, 형식 오류 `2`, 통과 `0` | `./scripts/cost.sh breakdown 30` · `./scripts/cost.sh diff main` |
| [`scripts/build-backend.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/build-backend.sh) · [`scripts/deploy-backend.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/deploy-backend.sh) · [`scripts/deploy-frontend.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/deploy-frontend.sh) | `linux/arm64` 백엔드 이미지 빌드·ECR push, SSH 없이 AWS SSM `send-command`로 EC2 배포·헬스·롤백, 프론트 정적 export S3 sync + CloudFront invalidation (공용 `_lib.sh`) | `AWS_REGION`, `ECR_REPOSITORY_URL`, `INSTANCE_ID`, `WEB_BUCKET`, `DISTRIBUTION_ID`, `IMAGE_TAG`, `ALLOW_DIRTY=1`, `SKIP_BUILD=1`, `DEPLOY_DIR`, `DEPLOY_TIMEOUT`(900s), `DRY_RUN=1` | ECR push / EC2 롤아웃 / CloudFront 무효화 (`DRY_RUN=1` 시 명령만 출력). 종료 `0`/`1` | `DRY_RUN=1 ./scripts/tf-outputs.sh -- ./scripts/deploy-backend.sh` |
| [`scripts/put-secrets.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/put-secrets.sh) · [`scripts/tf-outputs.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/tf-outputs.sh) | SSM Parameter Store에 시크릿 안전 등록(`--cli-input-json` 600 임시파일, 출력 마스킹) 및 `terraform output` 값을 환경변수로 내보내 하위 명령 실행 | `put-secrets.sh [--generate-missing] [--no-terraform] <secrets-file>` (`DRY_RUN=1`); `tf-outputs.sh [-- <command...>]` (`TF_DIR`) | SSM 파라미터 기록 또는 배포 환경변수 주입. 종료 `0`/`1`/`2` | `./scripts/tf-outputs.sh` · `DRY_RUN=1 ./scripts/put-secrets.sh --generate-missing deploy/secrets.local.txt` |
| [`scripts/local-env.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/local-env.sh) · [`scripts/frontend-deps.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/frontend-deps.sh) | 미정의 키만 `export`문으로 출력하는 로컬 `.env` 로더 및 `package-lock.json` 변경 시에만 `npm ci` 실행하는 의존성 동기화기 | `local-env.sh [env파일]`; `frontend-deps.sh [--force]` | stdout `export` 구문 또는 `node_modules` 동기화. 종료 `0`/`2` | `./scripts/frontend-deps.sh --force` |
| [`scripts/build-diagrams.py`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/build-diagrams.py) | `diagrams/*.dot` → `docs/diagrams/*.svg` 렌더 + 문서 `<!--dot:이름-->` 블록 갱신 + 환경 고정(`diagrams/render-env.txt`) 검증 | `[--check]` (드리프트 검사), `[--env]` (현재 Graphviz/OS 환경 출력) | SVG·문서 갱신 또는 드리프트 diff 출력. 종료 `0`/`1` | `python3 scripts/build-diagrams.py --check` |
| [`scripts/ci/install-infracost.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/ci/install-infracost.sh) | CI(`cost.yml`)용 Infracost 고정 버전 SHA-256 검증 설치기 | 환경변수(설치 경로) | `infracost` 바이너리 설치. 종료 `0`/`1` | `bash scripts/ci/install-infracost.sh` |
| [`scripts/test/*_test.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/test) *(9종)* + [`cf_function_test.mjs`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/test/cf_function_test.mjs) | 오프라인 가짜 바이너리 기반 스크립트·인프라 단위 테스트 9종(`cost`, `deploy`, `k8s`, `platform`, `repo`, `smoke`, `sonar`, `tools`, `vm`) + Node CloudFront Function 테스트 | `smoke_test.sh`는 `SMOKE_BASE_URL` (없으면 SKIP 종료 `0`) | 각 도메인 검증 PASS/FAIL. 종료 `0`/`1` | `SMOKE_BASE_URL=https://<cf> ./scripts/test/smoke_test.sh` · `node scripts/test/cf_function_test.mjs` |
| [`deploy/remote-deploy.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/remote-deploy.sh) · [`deploy/render-env.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/render-env.sh) · [`deploy/rocky/install.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/rocky/install.sh) | EC2 원격 배포 본체, SSM→`app.env`/`db.env` 렌더러(`render-env.sh <ssm-path> <out-dir>`), Rocky Linux 9 호스트 프로비저닝(`--profile server\|dev --user <이름> [--share-tag TAG --share-path /repo]`, SELinux enforcing 강제) | 원격 root 실행, `AWS_REGION`, `SSM_PARAMETER_PATH`, `DEPLOY_DIR` | EC2 서비스 롤아웃·롤백 / 호스트 고정 버전 도구 설치. 종료 `0`/`1` | *(SSM/cloud-init으로 실행)* `sudo bash deploy/rocky/install.sh --profile dev --user dev` |
| [`infra/platform/modules/k3s_node/files/data-volume.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/modules/k3s_node/files/data-volume.sh) · [`node-ready.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/modules/k3s_node/files/node-ready.sh) | k3s 노드 EBS 볼륨 by-id 식별·XFS 포맷/확장·SELinux 레이블·systemd 마운트 가드(`board-data-volume.sh <vol-id> <mnt> [svc...]`) 및 cloud-init 완료/표식 검증(`board-node-ready`) | `BY_ID_DIR`, `WAIT_TRIES`, `DATA_VOLUME_LIB=1`(테스트); `MARKER`, `WAIT_TIMEOUT`(1800s) | EBS 마운트·systemd 드롭인 / `ready: <marker>` 출력. 종료 `0`/`1` | `sudo /usr/local/sbin/board-node-ready` |

---

#### B-4. 트러블슈팅 & 운영·유지보수 (`troubleshooting`, `upkeep`, 2개 저장소)

##### 12) `troubleshooting`
- **경로**: [`~/githubs/troubleshooting`](file:///Users/coralstay/githubs/troubleshooting)

| 경로 | 역할 및 동작 | 입력 (인자/옵션) | 출력 / 생성물 / 종료코드 | 실행 예시 |
| :--- | :--- | :--- | :--- | :--- |
| [`troubleshooting-1/secretive_repro.py`](file:///Users/coralstay/githubs/troubleshooting/troubleshooting-1/secretive_repro.py) | Secretive SSH 에이전트 short read(`communication with agent failed`) 결함을 6단계(direct, split, split+C 재조립 릴레이, 동시 부하, `git commit -S`, OpenSSH `ssh-agent` 대조군)로 재현·검증 (실행 시 `/tmp/sr-*`에서 내장 C 릴레이를 `cc -O2` 컴파일) | `<pubkey.pub>` *(필수)*, `--agent <sock>` (기본 Secretive 소켓), `--delay <sec>` (기본 `0.05`), `--runs <N>` (기본 `5`), `--concurrency <N>` (기본 `16`), `--rounds <N>` (기본 `3`) | 단계별 성공/실패 비율 비교표 stdout 출력 (실행 후 임시 파일 자동 정리). 종료 `0`/`1` | `python3 troubleshooting-1/secretive_repro.py ~/.ssh/secretive_ai_claude_code.pub --delay 0.05 --runs 5` |

##### 13) `upkeep` *(Private 운영 전용 저장소)*
- **경로**: [`~/githubs/upkeep`](file:///Users/coralstay/githubs/upkeep)
- **운영 원칙**: 외부 상태(GitHub 저장소 이전/생성/push, Touch ID 서명)를 바꾸는 스크립트는 에이전트가 아닌 **사용자가 별도 터미널에서 직접 실행**한다. 민감 패턴은 `.gitignore` 대상인 [`local/patterns.sh`](file:///Users/coralstay/githubs/upkeep/local/patterns.sh)에 격리 보관된다.

| 경로 | 역할 및 동작 | 입력 (인자/옵션/선행 파일) | 출력 / 생성물 / 종료코드 | 실행 예시 |
| :--- | :--- | :--- | :--- | :--- |
| [`scripts/reinit-preview.sh`](file:///Users/coralstay/githubs/upkeep/scripts/reinit-preview.sh) | **읽기 전용** 재초기화 사전 감사기 — `~/githubs` 전 저장소의 첫 커밋 대상 파일(`.gitignore` 제외)을 추출해 민감 패턴(`local/patterns.sh`), `gitleaks dir`, 1MB 초과 파일, 제3자 흔적, `doctree` Drive ID 유출 여부를 검사 | `[out_dir]` (기본 `~/githubs-backup/2026-11-01/reinit-preview`), `local/patterns.sh` | `<out>/<이름>.files`, `<out>/<이름>.findings` 및 저장소별 요약 표. 종료 `0`/`1` | `sh scripts/reinit-preview.sh /tmp/reinit-check` |
| [`scripts/reinit.sh`](file:///Users/coralstay/githubs/upkeep/scripts/reinit.sh) | 로컬 mirror·GitHub `coralstay-archive`(Archived)·미리보기 파일 수 일치·민감 패턴 0건·사람 서명 키(`secretive_git_signing.pub`)·비-AI 환경 6중 가드 통과 시 `.git` 재초기화 → Touch ID 사람 서명 첫 커밋 → Private 저장소 생성·push·메타데이터 복원 (멱등) | `[로컬경로]` (생략 시 내장 17개 목록 순회; 예: `freeride/databases`), `local/patterns.sh`, `archive-baseline` 백업 | 새 `coralstay/<이름>` Private 저장소 push + `verified=true` 확인 출력. 종료 `0`/`1` | `sh scripts/reinit.sh freeride/databases` |
| [`scripts/archive-transfer.sh`](file:///Users/coralstay/githubs/upkeep/scripts/archive-transfer.sh) | `archive-baseline.tsv` 기준 `coralstay` 저장소들을 `coralstay-archive` 조직으로 `gh api .../transfer` 이전 + `Archived` 전환 후 PR/이슈/릴리스 수 전후 비교 (멱등) | `~/githubs-backup/2026-11-01/archive-baseline.tsv`, `gh` 인증 | 이전/보관 상태 및 baseline 일치 비교표. 종료 `0`/`1` | `sh scripts/archive-transfer.sh` |
| [`scripts/identity/apply-identity.sh`](file:///Users/coralstay/githubs/upkeep/scripts/identity/apply-identity.sh) | GitHub SSH 인증/서명 키 4개 등록 + `~/.ssh/allowed_signers`(`human`/`ai-claude-code`/`ai-antigravity`) + `~/.ssh/config` Secretive 설정 + `git config --global` 서명·noreply 일괄 적용 (`.bak-2026-11` 1회 백업, 멱등) | `~/.ssh/{secretive_github_auth,secretive_git_signing,ai_claude_code_signing,ai_antigravity_signing}.pub`, `gh` | GitHub 키 등록·SSH/Git 전역 설정 갱신 및 `ssh -T git@github.com` 확인. 종료 `0`/`1` | `sh scripts/identity/apply-identity.sh` |
| [`scripts/identity/migrate-ai-keys.sh`](file:///Users/coralstay/githubs/upkeep/scripts/identity/migrate-ai-keys.sh) | AI 서명 키 2종을 파일 키에서 Secretive(Secure Enclave)로 이전, `allowed_signers`에 유효기간(사람 1년·AI 6개월) 부여, `~/.zshrc`의 `agy()` 키 경로 갱신 및 `~/.claude/settings.json` 수동 변경 안내 (`.bak-ai-2026-11` 백업) | Secretive 내 `ai-claude-code`, `ai-antigravity` 키 | 공개키 추출·GitHub 등록·`allowed_signers`/`~/.zshrc` 갱신. 종료 `0`/`1` | `sh scripts/identity/migrate-ai-keys.sh` |
| [`scripts/identity/protect-vm-key.sh`](file:///Users/coralstay/githubs/upkeep/scripts/identity/protect-vm-key.sh) | VM 접속 키(`~/.ssh/rocky-dev_ed25519`)에 암호 설정(`ssh-keygen -p`) 및 `~/.ssh/config.d/{rocky-dev,ebpf-tracer-v2.0.0}`에 `UseKeychain yes` 추가 (멱등) | `~/.ssh/rocky-dev_ed25519` | 암호 보호 + macOS 키체인 연동 및 접속 테스트. 종료 `0`/`1` | `sh scripts/identity/protect-vm-key.sh` |
| [`scripts/identity/zshrc.snippet`](file:///Users/coralstay/githubs/upkeep/scripts/identity/zshrc.snippet) | `SSH_AUTH_SOCK`(Secretive) 내보내기 및 `agy()` 래퍼 함수(`AI_AGENT="antigravity_agy"`, `GIT_CONFIG_*` AI 서명키·모델 주입) 셸 설정 조각 | `~/.zshrc`에 수동 포함 | Antigravity CLI 커밋 시 AI 키 서명 및 트레일러 식별 활성화 | `source scripts/identity/zshrc.snippet` |
| [`runbooks/secretive-short-read/secretive_short_read_repro.py`](file:///Users/coralstay/githubs/upkeep/runbooks/secretive-short-read/secretive_short_read_repro.py) | 운영 런북용 경량 Secretive short read 재현기 (순수 Python, C 컴파일 불필요; direct / zero-gap relay / split relay + 선택적 OpenSSH 대조군) | `<pubkey.pub>`, `--runs N`(5), `--delay SEC`(0.05), `--agent SOCK`, `--control-ssh-agent` | 릴레이별 서명 성공률 비교 출력. 종료 `0` | `python3 runbooks/secretive-short-read/secretive_short_read_repro.py ~/.ssh/secretive_ai_claude_code.pub --control-ssh-agent` |
| [`local/patterns.sh`](file:///Users/coralstay/githubs/upkeep/local/patterns.sh) *(로컬 전용, 미추적)* | `reinit-preview.sh`와 `reinit.sh`가 `source`하여 읽는 민감 패턴 정규식(`PAT_PREVIEW`, `PAT_REINIT`) 정의 파일 | 직접 실행하지 않음 (`reinit*.sh`가 내부 로드) | 민감 패턴 변수 export (저장소·문서에 실제 패턴 값 비노출) | *(직접 실행 안 함)* |

---

#### B-5. 학습·카타 에코시스템 (`freeride` 루트 + 7개 하위 Git 저장소 + 7개 스캐폴드 디렉터리)

##### 14) `freeride` (루트 저장소)
- **경로**: [`~/githubs/freeride`](file:///Users/coralstay/githubs/freeride)
- **CLI/스크립트 현황**: 루트 자체에는 실행 스크립트가 없으며 [`layout.yaml`](file:///Users/coralstay/githubs/freeride/layout.yaml) 규격과 하위 7개 독립 Git 저장소·7개 표준 스캐폴드 트랙을 묶는 우산 저장소다 (`freeride/dev-toolchain` → `../dev-tools/dev-toolchain` 심링크 포함).

##### 15) `freeride/doctree`
- **경로**: [`~/githubs/freeride/doctree`](file:///Users/coralstay/githubs/freeride/doctree) (`pyproject.toml` `[project.scripts] doctree = "doctree.doctree_cli.command_dispatcher:main"` → `bin/doctree`)

| 경로 | 역할 및 동작 | 입력 (환경변수) | 출력 / 생성물 / 종료코드 | 실행 예시 |
| :--- | :--- | :--- | :--- | :--- |
| [`install.sh`](file:///Users/coralstay/githubs/freeride/doctree/install.sh) | 저장소 `.venv` 생성, 편집 가능 모드(`pip install -e .`) 설치, `~/.local/bin/doctree` 심링크 등록 (멱등) | `DOCTREE_BIN_DIR` (기본 `~/.local/bin`) | `.venv/bin/doctree` + 심링크 생성. 종료 `0`/`1` | `bash install.sh` |
| [`uninstall.sh`](file:///Users/coralstay/githubs/freeride/doctree/uninstall.sh) | 전역 `doctree` 심링크만 제거 (`.venv`와 저장소는 보존) | `DOCTREE_BIN_DIR` (기본 `~/.local/bin`) | 링크 삭제 또는 미존재 안내. 종료 `0` | `bash uninstall.sh` |
| [`pyproject.toml`](file:///Users/coralstay/githubs/freeride/doctree/pyproject.toml) | `pytest` (`unit`/`integration`/`e2e` 마커 + 100% 분기 커버리지 `fail_under = 100`), `ruff`(복잡도 ≤ 7), `vulture` 품질 게이트 설정 | `.venv/bin/pytest`, `ruff`, `vulture` | 테스트·커버리지·린트 리포트. 종료 `0`/`1` | `.venv/bin/pytest --cov` · `ruff check src tests` |

##### 16) `freeride/handcrafted-python`
- **경로**: [`~/githubs/freeride/handcrafted-python`](file:///Users/coralstay/githubs/freeride/handcrafted-python)
- **통합 CLI (`hc`)**: [`pyproject.toml`](file:///Users/coralstay/githubs/freeride/handcrafted-python/pyproject.toml) `[project.scripts] hc = "handcrafted.cli:main"`, 실행 진입점 [`scripts/hc`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/hc) → [`scripts/handcrafted/cli.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/cli.py).

| 경로 / 서브커맨드 | 역할 및 동작 | 입력 (인자/옵션) | 출력 / 생성물 / 종료코드 | 실행 예시 |
| :--- | :--- | :--- | :--- | :--- |
| [`scripts/hc`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/hc) (`--root DIR`) — **19개 서브커맨드 통합 CLI** | **목록·생성**: `books`, `new <도서> [page] [line] [--title --author --publisher --track]`, `validate [도서] [--run]`, `generate [도서] [--all --force --no-doctree]` · **실행·검증**: `run <대상> [인자...]`, `test <대상>`, `reset <대상>`, `locate [대상] [--tree [도서]] [--json]`, `audit [도서] [--run-tests --report]`, `frontmatter`, `sync [--no-run --no-tests --no-doctree]` · **OCR/VLM/IR**: `ocr <도서> [--start --end --force]`, `vlm <도서> [--start --end --method A\|B\|only\|none --provider gemini\|vllm --model M --no-self-correct --force]`, `parse <도서> [--start --end --generate --force]`, `sample <run\|score ...>` · **보조**: `doc [이름] [--list 키워드]`, `extlibs`, `snippets [인자...]`, `help` | 각 서브커맨드 인자 (전역 `--root` 지원) | `practice/`, `content_data/`, `EXTERNAL_LIBRARIES.md`, `audit_report.txt`, OCR/VLM 전사물. 종료 `0`(OK) / `1`(검증 실패) / `2`(인자 오류) / 게이트·사전조건·SIGINT 코드 | `./scripts/hc books` · `./scripts/hc validate --run` · `./scripts/hc test 초보자를-위한-파이썬-200제` · `./scripts/hc sync` |
| [`scripts/ocr.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/ocr.py) | 고성능 PDF Vision OCR · VLM 대조 전사 · 키워드 검색 · 현황 · 통합 MD 내보내기 · 목차 출력 전용 CLI | `extract <도서> [--start --end --mode auto\|ocr\|text --scale 2.5 --workers N --force]` · `vlm <도서> [--method B\|A\|only --provider gemini\|vllm --model M --no-self-correct --force]` · `search <도서> <키워드> [--context 2 --case-sensitive]` · `status [도서]` · `export <도서> [--out PATH]` · `toc <도서>` | `contents/<도서>/.ocr/<도서>/page_NNNN.{ocr.txt,vlm.txt,md}`, 검색 결과, `<도서>_FULL.md`, TOC. 종료 `0`/`1` | `./scripts/ocr.py status` · `./scripts/ocr.py search 초보자를-위한-파이썬-200제 "listdata"` |
| 개별 호환 래퍼 CLI 13종: [`new_content.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/new_content.py), [`validate_content_data.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/validate_content_data.py), [`generate.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/generate.py) / [`generate_all.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/generate_all.py), [`run.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/run.py), [`test.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/test.py), [`reset.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/reset.py), [`locate.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/locate.py), [`audit_and_verify_all.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/audit_and_verify_all.py), [`apply_file_frontmatter.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/apply_file_frontmatter.py), [`generate_external_libs_index.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/generate_external_libs_index.py), [`snippets.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/snippets.py), [`sync_all.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/sync_all.py), [`help.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/help.py) | `handcrafted-cpp`와 동일한 워크플로 명령명을 유지하는 독립 실행 래퍼 (내부적으로 `scripts/handcrafted/*` 패키지를 호출) | 각각 `hc` 대응 서브커맨드 인자(`--force`, `--run-tests`, `--tree` 등) | 대응 `hc` 커맨드와 동일한 산출물·종료코드 | `./scripts/locate.py --tree` · `./scripts/audit_and_verify_all.py --run-tests` |
| 도서별 개별 생성 스크립트(`scripts/<도서명>/<도서>_<쪽>_<줄>.py`) + [`scripts/sample_render.swift`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/sample_render.swift) | 14개 도서 폴더별 예제 단위 재생성/검증 스크립트 및 Swift PDF 페이지 렌더러 | `python3 scripts/<도서>/<예제>.py` | 해당 실습 항목 생성·검증 | `python3 scripts/flunt-python/<예제>.py` |

##### 17) `freeride/handcrafted-cpp`
- **경로**: [`~/githubs/freeride/handcrafted-cpp`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp)

| 경로 | 역할 및 동작 | 입력 (인자/옵션) | 출력 / 생성물 / 종료코드 | 실행 예시 |
| :--- | :--- | :--- | :--- | :--- |
| [`scripts/run.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/run.sh) · [`scripts/test.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/test.sh) · [`scripts/build_all.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/build_all.sh) | `run.sh`: CMake 재구성 없이 단일 `main.cpp` 직접 컴파일·즉시 실행; `test.sh`: GoogleTest(`test.cpp`) CMake 타깃 빌드·채점; `build_all.sh`: 전체 CMake 타깃 일괄 빌드 검증 | `run.sh <폴더\|main.cpp> [실행인자...]`; `test.sh <항목폴더>`; `build_all.sh` | 실행 출력 / GoogleTest PASS·FAIL / 전체 컴파일 검증. 종료 `0`/`1` | `./scripts/run.sh practice/stone-lecture/01_문법_STL/01_기본/02_typedef` · `./scripts/test.sh practice/...` · `./scripts/build_all.sh` |
| [`scripts/linux_run.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/linux_run.sh) · [`scripts/man.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/man.sh) | 리눅스 트랙 C/C++17·셸 예제의 로컬/Docker 빌드·실행기 및 오프라인 man7 매뉴얼 뷰어 | `linux_run.sh [--docker] <경로> [인자...]`; `man.sh <시스템콜/함수> [섹션 2\|3\|7]` | 로컬/컨테이너 실행 결과 또는 man 페이지 출력. 종료 `0`/`1` | `./scripts/linux_run.sh --docker practice/01_tlpi/...` · `./scripts/man.sh epoll_wait 2` |
| [`scripts/locate.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/locate.sh) ([`locate.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/locate.py)) · [`scripts/reset.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/reset.sh) · [`scripts/help.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/help.sh) | 실습 파일의 도서·장·절·페이지 역추적 카드/트리/JSON, `.skeleton` 복원, 치트시트 출력 | `locate.py [target] [--tree [트랙]] [--json]`; `reset.sh <실습폴더>` | 위치 카드/트리/JSON 또는 원본 복구. 종료 `0`/`1` | `./scripts/locate.sh --tree` · `./scripts/reset.sh practice/...` |
| [`scripts/snippets.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/snippets.sh) · [`scripts/snippets.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/snippets.py) | `[[snippet]]` C++17 태그 추출·검색·SHA-256 앞 12자리 해시 기반 사람 검증(`VERIFIED`/`OUTDATED`)·`tips/snippets.md`·`tips/posts/` 블로그 발행·규격 린트 | `[keywords...] [--list] [--status] [--verify ID] [--reviewer NAME] [--notes TXT] [--export [FILE]] [--export-blog [DIR]] [--lint]` | `tips/snippets_registry.json`, `tips/snippets.md`, `tips/posts/*.md`. 종료 `0`/`1` | `python3 scripts/snippets.py --status` · `python3 scripts/snippets.py --lint` |
| [`scripts/new_content.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/new_content.py) · [`scripts/validate_content_data.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/validate_content_data.py) · [`scripts/audit_and_verify_all.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/audit_and_verify_all.py) · [`scripts/sync_all.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/sync_all.sh) | 새 도서 패키지 스캐폴딩(`--id --title [--chapters 3]`), 데이터 무결성/C++ `-fsyntax-only`(`-c/--compile`) 검증, 병렬 전수 감사, 마스터 동기화 파이프라인 | 각 옵션 (`book`, `-c/--compile`) | 검증 리포트·스캐폴드·색인 동기화. 종료 `0`/`1` | `python3 scripts/validate_content_data.py -c` · `./scripts/sync_all.sh` |
| [`scripts/apply_file_frontmatter.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/apply_file_frontmatter.py) · [`scripts/generate_external_libs_index.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/generate_external_libs_index.py) · [`scripts/cxx_wrapper.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/cxx_wrapper.sh) | `source-header` 멱등 적용, `EXTERNAL_LIBRARIES.md` 생성, `[[snippet]]` 태그 공백 마스킹 컴파일러 래퍼 | 옵션 없음 또는 `cxx_wrapper.sh <컴파일러> <인자...>` | 헤더·`EXTERNAL_LIBRARIES.md` 갱신·컴파일 결과. 종료 `0`/`1` | `python3 scripts/generate_external_libs_index.py` |
| 도서별 스캐폴드 생성기 20종: [`generate_content_01~08*.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts), `generate_arm_kernel_full.py`, `generate_bpf_full.py`, `generate_jongmanbook_full.py`, `generate_knuth.py`, `generate_linux_cli{,_full}.py`, `generate_linux_tlpi{,_full}.py`, `generate_practice-01~03.py` | 각 C++/커널/BPF/알고리즘/TLPI 도서 데이터 모듈에서 `practice/` 항목(`README.md`, `main.cpp`, `test.cpp`) 일괄 생성 | `[--force]` (덮어쓰기), 일부 `[--verify]` (구문/실행 검증) | `practice/<트랙>/` 카타 생성. 종료 `0`/`1` | `python3 scripts/generate_linux_tlpi_full.py` |

##### 18) `freeride/handcrafted-java`
- **경로**: [`~/githubs/freeride/handcrafted-java`](file:///Users/coralstay/githubs/freeride/handcrafted-java)

| 경로 | 역할 및 동작 | 입력 (인자/옵션) | 출력 / 생성물 / 종료코드 | 실행 예시 |
| :--- | :--- | :--- | :--- | :--- |
| [`gradlew`](file:///Users/coralstay/githubs/freeride/handcrafted-java/gradlew) ([`build.gradle.kts`](file:///Users/coralstay/githubs/freeride/handcrafted-java/build.gradle.kts)) | Java 25 (`--enable-preview`) + JUnit 6.0.0 Gradle 빌드/테스트 래퍼 | `build`, `test`, `clean` | 컴파일 산출물 및 JUnit 테스트 결과. 종료 `0`/`1` | `./gradlew test` |
| 표준 6종 실습 스크립트: [`scripts/run.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-java/scripts/run.sh), [`test.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-java/scripts/test.sh), [`reset.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-java/scripts/reset.sh), [`locate.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-java/scripts/locate.sh), [`snippets.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-java/scripts/snippets.sh), [`help.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-java/scripts/help.sh) | `main.{java,py,cpp,sql}` 실행, `test.*` 채점, `.skeleton/` 복원, `practice`/`content_data` 역추적(`--tree`/키워드), `doctree snippet`/grep 스니펫 검색, 치트시트 출력 | `<실습폴더> [인자...]`, `<키워드\|--tree>` | 실행/채점/검색 결과. 종료 `0`/`1` | `./scripts/run.sh practice/<항목>` · `./scripts/test.sh practice/<항목>` |

##### 19) `freeride/databases`
- **경로**: [`~/githubs/freeride/databases`](file:///Users/coralstay/githubs/freeride/databases)

| 경로 | 역할 및 동작 | 입력 (인자/옵션/환경변수) | 출력 / 생성물 / 종료코드 | 실행 예시 |
| :--- | :--- | :--- | :--- | :--- |
| [`scripts/db.sh`](file:///Users/coralstay/githubs/freeride/databases/scripts/db.sh) + [`docker-compose.yml`](file:///Users/coralstay/githubs/freeride/databases/docker-compose.yml) / [`compose.yaml`](file:///Users/coralstay/githubs/freeride/databases/compose.yaml) | OrbStack > Podman > Docker 런타임 자동 감지 후 4대 DBMS 컨테이너(`mysql` :13306, `postgres` :15432, `mongo` :27017, `oracle` :11521) 제어 및 대화형 DB CLI 접속 | `up [서비스...]` \| `down` \| `status` (`ps`) \| `logs [서비스]` \| `cli <mysql\|postgres\|mongo\|oracle>` \| `orb [start\|stop\|status\|restart]` \| `machine [start\|stop\|status\|init]`. 환경변수: `MYSQL_PORT`, `POSTGRES_PORT`, `MONGO_PORT`, `ORACLE_PORT` 등 | 컨테이너 기동/중지/로그 또는 `mysql`/`psql`/`mongosh`/`sqlplus` 셸. 종료 `0`/`1` | `./scripts/db.sh up postgres mysql` · `./scripts/db.sh status` · `./scripts/db.sh cli postgres` |
| [`scripts/runner_core.py`](file:///Users/coralstay/githubs/freeride/databases/scripts/runner_core.py) · [`scripts/run.sh`](file:///Users/coralstay/githubs/freeride/databases/scripts/run.sh) · [`scripts/test.sh`](file:///Users/coralstay/githubs/freeride/databases/scripts/test.sh) · [`scripts/test_all.sh`](file:///Users/coralstay/githubs/freeride/databases/scripts/test_all.sh) | 실습 파일의 `@engine` 주석을 읽어 해당 DBMS 컨테이너(또는 로컬 SQLite)로 `main.{sql,js}` 실행 / `test.{sql,js}` 단언 채점 / 전체 일괄 검증(`test_all.sh`) | `runner_core.py <경로> [--test]`; `run.sh <폴더\|main.sql>`; `test.sh <폴더>`; `test_all.sh` | 쿼리 실행 결과 또는 PASS/SKIP·FAIL 집계. 종료 `0`/`1` | `./scripts/run.sh practice/<도서>/<항목>` · `./scripts/test.sh practice/<도서>/<항목>` · `./scripts/test_all.sh` |
| [`scripts/locate.sh`](file:///Users/coralstay/githubs/freeride/databases/scripts/locate.sh) ([`locate.py`](file:///Users/coralstay/githubs/freeride/databases/scripts/locate.py)) · [`scripts/snippets.sh`](file:///Users/coralstay/githubs/freeride/databases/scripts/snippets.sh) ([`snippets.py`](file:///Users/coralstay/githubs/freeride/databases/scripts/snippets.py)) · [`scripts/reset.sh`](file:///Users/coralstay/githubs/freeride/databases/scripts/reset.sh) · [`scripts/help.sh`](file:///Users/coralstay/githubs/freeride/databases/scripts/help.sh) | 18권 DB 도서 위치·타겟 DBMS 역추적(`--tree`/`--list`/`--json`), `@snippet` SQL 추출·검증·블로그 발행, `.skeleton/` 리셋, 치트시트 | `locate.py [target] [--tree\|--list] [--json]`; `snippets.py [query] [--list --status --verify --reviewer --notes --export --export-blog]`; `reset.sh <폴더>` | 위치 카드/트리, `tips/snippets.md`, `tips/posts/`, 원본 복구. 종료 `0`/`1` | `./scripts/locate.sh --tree` · `python3 scripts/snippets.py --status` |
| [`scripts/generate_all.py`](file:///Users/coralstay/githubs/freeride/databases/scripts/generate_all.py) + [`generate_content_01~18.py`](file:///Users/coralstay/githubs/freeride/databases/scripts) + [`scaffold_engine.py`](file:///Users/coralstay/githubs/freeride/databases/scripts/scaffold_engine.py) | 18개 도서 데이터셋(`content01_data`~`content18_data`)에서 실습 스캐폴드 일괄 생성/검증 (공용 `scaffold_engine.py` 기반) | `generate_all.py [--force] [--verify]` | `practice/` 전 도서 스캐폴드 생성·검증. 종료 `0`/`1` | `python3 scripts/generate_all.py --verify` |

##### 20) `freeride/coding-style-refactoring-principles`
- **경로**: [`~/githubs/freeride/coding-style-refactoring-principles`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles)

| 경로 | 역할 및 동작 | 입력 (인자/옵션) | 출력 / 생성물 / 종료코드 | 실행 예시 |
| :--- | :--- | :--- | :--- | :--- |
| [`scripts/run.sh`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/run.sh) · [`scripts/test.sh`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/test.sh) · [`scripts/reset.sh`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/reset.sh) · [`scripts/cxx_wrapper.sh`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/cxx_wrapper.sh) | C++·TypeScript·Java·Python 소스를 자동 감지해 `main` 또는 `--test` 모드로 빌드·실행하는 다국어 통합 실행기, 전용 테스트 래퍼, `.skeleton/` 리셋, `@snippet` 마스킹 `g++` 래퍼 | `run.sh <예제폴더> [--test]`; `test.sh <예제폴더>`; `reset.sh <실습폴더>` | 다언어 빌드·실행·테스트 결과. 종료 `0`/`1` | `./scripts/run.sh tracks/<항목>` · `./scripts/test.sh tracks/<항목>` |
| [`scripts/locate.sh`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/locate.sh) ([`locate.py`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/locate.py)) · [`scripts/snippets.sh`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/snippets.sh) ([`snippets.py`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/snippets.py)) · [`scripts/help.sh`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/help.sh) | 9대 명저(`content01`~`content09`) 카타 위치 카드/트리/JSON, `@snippet` 추출·검증·8대 얼개 블로그 발행·린트(`--lint`), 치트시트 | `locate.py [target] [--tree [도서]] [--list] [--json]`; `snippets.py [query] [--status --list --verify --reviewer --notes --export --export-blog --lint]` | 위치 카드/트리, `tips/snippets.md`, `tips/posts/*.md`. 종료 `0`/`1` | `./scripts/locate.sh --list` · `python3 scripts/snippets.py --lint` |
| [`scripts/sync_all.sh`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/sync_all.sh) · [`scripts/validate_content_data.py`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/validate_content_data.py) · [`scripts/apply_file_frontmatter.py`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/apply_file_frontmatter.py) · [`scripts/ocr_cache.py`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/ocr_cache.py) | 4단계 마스터 동기화(프론트매터→목차 트리→메타데이터→스니펫·블로그), JSON 메타데이터 3종·카타 무결성(`--compile`) 검사, `doctree.pipeline.vision_ocr` 연동 도서 목차 OCR 캐시 관리(`--status`/`--extract-all`/`--extract`/`--read`/`--force`) | 각 플래그 | 동기화·검증 결과 및 OCR 목차 캐시. 종료 `0`/`1` | `./scripts/sync_all.sh` · `python3 scripts/validate_content_data.py --compile` · `python3 scripts/ocr_cache.py --status` |
| 스캐폴드/메타데이터 생성기 7종: [`generate_all_contents.py`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/generate_all_contents.py), [`generate_katas.py`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/generate_katas.py), [`generate_missing_content_katas.py`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/generate_missing_content_katas.py), [`generate_testing_and_refactoring_metadata.py`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/generate_testing_and_refactoring_metadata.py), [`generate_tree_metadata.py`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/generate_tree_metadata.py), [`generate_unabbreviated_tocs.py`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/generate_unabbreviated_tocs.py), [`patch_missing_chapters.py`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/patch_missing_chapters.py) | `tracks/` 4개 언어 카타·`practice/10_refactoring_katas`·`docs/{TREE,TESTING_AND_REFACTORING}_METADATA.{json,md}`·완전 목차 생성 및 4개 언어 구문 검증 | `generate_all_contents.py`·`generate_katas.py`: `[--force] [--verify]` | 카타 파일 및 메타데이터 문서 생성. 종료 `0`/`1` | `python3 scripts/generate_all_contents.py --verify` |

##### 21) `freeride/devOps-LifeCycle` 및 표준 스캐폴드 하위 7개 디렉터리
- **대상 경로 (총 8개 디렉터리 — Git 저장소 1개 + `freeride` 내 스캐폴드 하위 7개)**:
  - Git 저장소: [`freeride/devOps-LifeCycle`](file:///Users/coralstay/githubs/freeride/devOps-LifeCycle)
  - 스캐폴드 하위 7개: [`freeride/architecture`](file:///Users/coralstay/githubs/freeride/architecture), [`freeride/business`](file:///Users/coralstay/githubs/freeride/business), [`freeride/handcrafted-ts`](file:///Users/coralstay/githubs/freeride/handcrafted-ts), [`freeride/learning`](file:///Users/coralstay/githubs/freeride/learning), [`freeride/math`](file:///Users/coralstay/githubs/freeride/math), [`freeride/real-estate`](file:///Users/coralstay/githubs/freeride/real-estate), [`freeride/research`](file:///Users/coralstay/githubs/freeride/research)
- **공통 구성 (`doctree scaffold handcrafted` 규격 6종 × 8개 디렉터리 = 48개 스크립트)**:

| 스크립트 (각 디렉터리 `scripts/` 하위) | 역할 및 동작 | 입력 | 출력 / 종료코드 | 실행 예시 |
| :--- | :--- | :--- | :--- | :--- |
| `scripts/run.sh` | 실습 폴더의 `main.py`·`main.cpp`·`main.java`·`main.sql` 자동 감지 고속 실행 | `<실습_폴더_또는_파일> [인자...]` | 실행 출력. 종료 `0`/`1` | `./scripts/run.sh practice/<도서>/<장>/<절>` |
| `scripts/test.sh` | 실습 폴더의 `test.py`·`test.cpp`·`test.java`·`test.sql` 자동 감지 고속 채점 | `<실습_폴더>` | 테스트 결과. 종료 `0`/`1` | `./scripts/test.sh practice/<도서>/<장>/<절>` |
| `scripts/reset.sh` | 실습 폴더의 `main.*`·`test.*`를 `.skeleton/` 초기 상태로 복원 | `<실습_폴더>` | 원본 복원. 종료 `0`/`1` | `./scripts/reset.sh practice/<도서>/<장>/<절>` |
| `scripts/locate.sh` | `practice/`·`content_data/` 키워드 역추적 검색 또는 `--tree` 구조 출력 | `<키워드 \| --tree>` | 일치 목록/트리. 종료 `0`/`1` | `./scripts/locate.sh --tree` |
| `scripts/snippets.sh` | `doctree` 존재 시 `doctree snippet` 위임, 부재 시 `practice`/`tips` `@snippet` grep | `[doctree snippet 인자 또는 검색어]` | 스니펫 목록/검색 결과. 종료 `0`/`1` | `./scripts/snippets.sh --list` |
| `scripts/help.sh` | 해당 프로젝트의 6종 표준 명령어 치트시트 출력 | 없음 | stdout 치트시트. 종료 `0` | `./scripts/help.sh` |

---

### Part C. 목적별 빠른 참조 치트시트 (Quick Reference)

#### 1. 환경 점검 · 부트스트랩 · 워크스페이스 동기화
```bash
# 1) 현재 언어 런타임(8종) · @oss(48종) · 로컬 오버라이드 현황 점검
dev-toolchain status
dev-toolchain current

# 2) ~/githubs 저장소 배치 · 심볼릭 링크 · bin/* 55종 공급자 정합성 검증
dev-toolchain workspace status
dev-toolchain workspace tools status

# 3) 새 머신 복원 또는 빠진 @oss/도구만 안전 설치 (먼저 dry-run 권장)
dev-toolchain workspace bootstrap --dry-run
dev-toolchain sync
dev-toolchain workspace tools install --dry-run
dev-toolchain workspace tools install

# 4) 현재 머신 상태를 workspace/*.tsv SSOT로 기록
dev-toolchain workspace capture && dev-toolchain workspace tools capture
```

#### 2. 문서 · 과거 프롬프트 · 도서 자산 수집 / 검색
```bash
# 1) 과거 Claude·Antigravity 프롬프트 본문 + 전 저장소 설계·의사결정 문서 즉시 검색 (읽기 전용)
central-docs -f "검색어"

# 2) 중앙 문서·프롬프트 아카이브 최신화 (사전 테스트 통과 시 ~/central-docs 갱신)
central-docs

# 3) 도서 PDF 카탈로그 분류 트리·로컬 3-Way 동기화·보안 감사 확인
doctree classify
doctree sync
doctree audit --strict

# 4) 워크스페이스 고속 코드 검색 + 미리보기
rg -n "패턴" ~/githubs/dev-tools
rg --files ~/githubs/coralstay-software-factory | fzf --preview 'bat --color=always {}'
```

#### 3. 커밋 · 훅 · 애자일 워크플로 & 자율 에이전트 실행
```bash
# 1) 새 Git 저장소에 공용 .githooks/(commit-format + source-header) 설치 및 전역 애자일 훅 최신화
git-commit-tool
agile-hooks-install

# 2) Backlog 드래프트 → 승격 → 작업 순서표(work-order.md) 갱신
backlog draft create "기능 제목" -d "설명"
backlog draft promote DRAFT-1
work-order

# 3) 커밋 직전 소스 헤더 자동 갱신 및 엄격 검증
source-header fix --staged
source-header lint --staged --strict

# 4) 승인(Plan-Approved 사람 서명)된 태스크를 격리 워크트리에서 자율 에이전트로 실행
ORCHESTRATOR_MAX_BUDGET_USD=1.00 ORCHESTRATOR_TIMEOUT_MINUTES=30 agent-orchestrator run TASK-1

# 5) 과거 Claude Code 세션 recap 아카이브 조회
python3 ~/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/recap_archive.py query --limit 10
```

#### 4. 보안 · 시크릿 · 린트 · 정적 분석 · IaC 비용/품질 게이트
```bash
# 시크릿·취약점·IaC 컴플라이언스 스캔
gitleaks git --redact
trivy fs --scanners vuln,secret,misconfig .
checkov -d infra/ --compact

# 언어·셸·SQL·Actions 정적 분석 & 포맷 검사
ruff check . && ruff format --check . && vulture src/ --min-confidence 60
shellcheck -x scripts/*.sh && shfmt -d -i 2 -ci scripts/
sqlfluff lint --dialect postgres sql/
actionlint

# Terraform · Kubernetes · FinOps 비용 상한 검증
terraform fmt -check -recursive && tflint --recursive
kubectl kustomize deploy/k8s/profiles/core | kubeconform -strict -summary
conftest test -p policy/ deploy/k8s/
infracost breakdown --config-file infracost.yml --format table

# 풀스택 토이 프로젝트 통합 게이트 (VM 자동 프록시)
cd ~/githubs/toy-project/react-next-spring-postgresql-terraform-aws
make test && make cost && make sonar-up && make sonar-scan
```

#### 5. eBPF 7-Layer 커널 트레이싱 및 프로토콜 해부
```bash
# 1) 타겟 Rocky 9.8 aarch64 VM 준비 상태 확인 및 빌드·셀프테스트
krayctl status
krayctl build
krayctl selftest all

# 2) 실시간 7-Layer / 특정 계층(L4 TCP, L6 Sched 등) 추적 및 JSONL 스트림 가공
krayctl trace
krayctl trace -L 4 -j -d 3 | jq .

# 3) 22종 와이어 프로토콜 비트 해부 및 100개 프로덕션 장애 시나리오 검증
krayctl proto list
krayctl proto inspect http2
krayctl verify list
krayctl verify inc1 --live

# 4) 로컬 시뮬레이션·웹 대시보드·MCP 서버 구동
cd ~/githubs/dev-tools/ebpf-wire-to-code-tracer
python3 tracer_agent.py --mode simulate --ui web --ui-port 8090
python3 tracer_agent.py --serve mcp
```

#### 6. 원서 카타 실습 · 채점 · 스니펫 발행
```bash
# A) OmniVim (Practical Vim 144팁)
practice                   # fzf TUI 선택 후 에디터 실행
check 1                    # diff 채점
reset 1                    # 원본 복구
omnivim-ai solve 1 --json  # 헤드리스 Neovim 자동 풀이·채점

# B) handcrafted-python (hc 통합 CLI)
cd ~/githubs/freeride/handcrafted-python
./scripts/hc books
./scripts/hc locate --tree
./scripts/hc run <도서>/<장>/<항목>
./scripts/hc test <도서>/<장>/<항목>
./scripts/hc sync

# C) handcrafted-cpp / databases / coding-style-refactoring-principles
cd ~/githubs/freeride/databases && ./scripts/db.sh up postgres && ./scripts/test.sh practice/<도서>/<항목>
cd ~/githubs/freeride/handcrafted-cpp && ./scripts/run.sh practice/<트랙>/<항목> && ./scripts/test.sh practice/<트랙>/<항목>
cd ~/githubs/freeride/coding-style-refactoring-principles && ./scripts/run.sh tracks/<항목> --test

# D) 학습 스니펫 검증 및 기술 블로그 포스트 내보내기
doctree snippet --path ~/githubs/freeride/handcrafted-cpp --status
doctree snippet --path ~/githubs/freeride/handcrafted-cpp --verify <심볼> --reviewer coralstay
doctree snippet --path ~/githubs/freeride/handcrafted-cpp --export-blog
```

#### 7. 운영 · 신원 · 키 · 저장소 재초기화 / 유지보수 (`upkeep` & `troubleshooting`)
```bash
# 1) 새 신원(Secretive Secure Enclave 키·allowed_signers·git 전역 서명) 적용 및 AI 키 이전
cd ~/githubs/upkeep
sh scripts/identity/apply-identity.sh
sh scripts/identity/migrate-ai-keys.sh
sh scripts/identity/protect-vm-key.sh

# 2) 저장소 재초기화 전 읽기 전용 보안·민감패턴·gitleaks 사전 검사
sh scripts/reinit-preview.sh /tmp/reinit-preview

# 3) 보관 조직 이전 및 사람 서명 재초기화 (반드시 별도 일반 터미널에서 실행)
sh scripts/archive-transfer.sh
sh scripts/reinit.sh <로컬경로>

# 4) Secretive SSH 에이전트 short read 결함 재현/진단
python3 ~/githubs/troubleshooting/troubleshooting-1/secretive_repro.py ~/.ssh/secretive_ai_claude_code.pub --runs 5
```

---
