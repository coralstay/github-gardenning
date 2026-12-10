# github-gardenning

형제 디렉터리인 [`~/githubs`](file:///Users/coralstay/githubs) 아래의 저장소들을 **읽기 전용(Read-Only)**으로 탐구·분석하며 나눈 아키텍처 논의, 설계 아이디어, 경계면 분석, 트레이드오프 회고, **전체 트리·파일 역할·입출력·CLI 통합 지도**, 그리고 시각화 산출물을 기록·축적하는 전용 공간입니다.

> 코드를 직접 고치는 작업장이 아니라, 여러 저장소를 한 발 떨어져 조망하며 구조적 통찰·전체 지도·개선 명세를 다듬어 두는 **설계·사유 기록실**입니다.

---

## 1. 목적 및 운영 원칙

1. **[`~/githubs`](file:///Users/coralstay/githubs)는 항상 읽기 전용(Read-Only)으로 유지한다.**
   - 이 공간에서 진행하는 모든 대화·분석 세션은 `~/githubs` 내부의 코드, 설정, Git 상태(브랜치·인덱스·워킹 트리), 캐시를 일절 수정하지 않습니다.
   - 수정 제안이나 패치 초안이 나오더라도 `~/githubs`에 직접 적용하지 않고, 이 디렉터리의 마크다운 문서 안에 코드 블록·명세 형태로만 기록합니다.
2. **[`~/github-gardenning`](file:///Users/coralstay/github-gardenning)은 분석·사유·지도·시각화 기록 전용으로 사용한다.**
   - 여러 저장소를 가로지르는 아키텍처 패턴, 경계면 취약점, 훅/게이트 설계, 도구별 구현 회고, 전수 디렉터리/말단 파일 지도, CLI 사용 매뉴얼, 시각화 산출물(HTML/SVG 등)을 축적합니다.
3. **근거 중심(Evidence-First)으로 기록한다.**
   - 분석과 주장은 가능한 한 `~/githubs`의 실제 파일 경로·라인 번호, Git 이력, 또는 [`~/central-docs`](file:///Users/coralstay/central-docs) 및 세션 로그 등 검증 가능한 근거와 함께 남깁니다.
4. **중앙 문서 수집기와 연동되는 구조를 유지한다.**
   - [`central-docs-collector`](file:///Users/coralstay/githubs/dev-tools/central-docs-collector)를 기본 워크스페이스(`~/githubs`)로 실행하면 형제 폴더인 `~/github-gardenning`의 마크다운 문서(`README.md`, `WORKSPACE_TREE_MAP.md`, `maps/*.md`, 날짜별 노트)도 함께 스캔되어 [`~/central-docs`](file:///Users/coralstay/central-docs)에 `github-gardenning` 접두사로 자동 수집됩니다.

---

## 2. 주변 디렉터리와의 관계

| 경로 | 역할 | 이 공간에서의 접근 방식 |
| :--- | :--- | :---: |
| [`~/githubs`](file:///Users/coralstay/githubs) | 실제 소스 코드·설계서·도구·수련 저장소 모음 (직접 관리 Git 레포 21개 + 스캐폴딩 7개 + `bin/` 55종 + `opensource/` 48종) | **Read-Only** |
| [`~/github-gardenning`](file:///Users/coralstay/github-gardenning) *(현재 디렉터리)* | 크로스-레포 아키텍처 사유 노트, 전체 트리·파일 역할·CLI 지도, 시각화 산출물 보관 | **Read / Write** |
| [`~/githubs/dev-tools/central-docs-collector`](file:///Users/coralstay/githubs/dev-tools/central-docs-collector) | `~/githubs`·`~/github-gardenning` 문서 및 글로벌 AI 프롬프트·설정을 평탄 수집·검색하는 CLI 도구 | **Read-Only** *(조회·검색 참고)* |
| [`~/central-docs`](file:///Users/coralstay/central-docs) | `central-docs-collector`가 `launchd`(3시간 주기)로 자동 갱신·로컬 Git 스냅샷하는 중앙 문서·결정·프롬프트·커밋 아카이브([`PROMPT_HIERARCHY.md`](file:///Users/coralstay/central-docs/PROMPT_HIERARCHY.md), [`DECISIONS_INDEX.md`](file:///Users/coralstay/central-docs/DECISIONS_INDEX.md), [`COVERAGE_AUDIT.md`](file:///Users/coralstay/central-docs/COVERAGE_AUDIT.md), [`INDEX.md`](file:///Users/coralstay/central-docs/INDEX.md)) | **Read-Only** *(교차 검색 참고)* |

---

## 3. 워크스페이스 전체 구조 · 파일 역할 · CLI 통합 지도

전체 워크스페이스(`~/githubs` + `~/github-gardenning` + `~/central-docs`)의 **최하단 말단 파일 `tree` 구조**, **각 디렉터리·말단 파일별 역할·동작·입력·출력**, 그리고 **`~/githubs/bin/` 55종 및 전 저장소 CLI 도구 사용법**을 두 가지 형태로 제공합니다.

- **단일 통합 지도 (한 파일에서 전체 열람·검색)**: [`WORKSPACE_TREE_MAP.md`](./WORKSPACE_TREE_MAP.md) *(7,052줄 — 아래 7개 분할 맵 전체를 하나로 통합)*
- **도메인별 상세 맵 7종 (`maps/`, 유지보수·영역별 열람용 SSOT)**:

| 번호 | 분할 맵 파일 | 담당 범위 | 핵심 수록 내용 | 줄 수 |
| :-: | :--- | :--- | :--- | --: |
| **00** | [`maps/00-workspace-and-infra.md`](./maps/00-workspace-and-infra.md) | 워크스페이스 토폴로지 · 공용 인프라 | 3대 형제 구조, `.github-profile` 드리프트 대조, `bin/` 55종 심링크 전수, `opensource/` 48종(`in-use` 46 + `to-study` 2), `~/central-docs` 2,371파일 집계·평탄화 규칙, `~/github-gardenning` 구조 | 582 |
| **01** | [`maps/01-coralstay-software-factory.md`](./maps/01-coralstay-software-factory.md) | `coralstay-software-factory` (4개 Git 레포) | 상위 SDD 설계(`design/` 26문서 + 다이어그램 21개), `claude-code-agile-hooks`(39종 훅 + 47테스트 전수), `coding-agent-git-commit-tool`(훅·설치기·23테스트), `agent-orchestrator`(Java 25 소스 10개 + 22테스트) | 1,154 |
| **02** | [`maps/02-dev-tools.md`](./maps/02-dev-tools.md) | `dev-tools/` (5개 Git 레포) | `dev-toolchain`(2계층 `.tool-versions`·설치/제거 파이프라인), `central-docs-collector`(내부 7섹션 전수), `source-header`(6종 템플릿·CLI), `ebpf-wire-to-code-tracer`(`kray`/`krayctl`·eBPF C·데몬), `omnivim`(크로스 IDE 설정 SSOT + 144팁 드릴) | 699 |
| **03** | [`maps/03-freeride-platform-and-doctree.md`](./maps/03-freeride-platform-and-doctree.md) | `freeride` 루트 · `doctree` · 스캐폴딩 7트랙 | `layout.yaml` 15개 컴포넌트 토폴로지, `doctree` 6개 도메인 32개 모듈 + 34개 테스트 전수, 7개 비-Git 스캐폴딩 트랙(`handcrafted-ts`, `architecture`, `business`, `learning`, `math`, `real-estate`, `research`) 공통 18파일 및 드리프트 | 736 |
| **04** | [`maps/04-freeride-kata-repos.md`](./maps/04-freeride-kata-repos.md) | `freeride` 수련 저장소 6종 (Git 레포) | Git 추적 vs 로컬 `.gitignore` 분리 전수: `handcrafted-cpp`(추적 56 / 로컬 84,506), `handcrafted-python`(추적 340 / 로컬 302,574, `scripts/handcrafted/` 39모듈), `handcrafted-java`(105파일 JLS 25), `databases`(7 DBMS·18권), `devOps-LifeCycle`(36모듈·30시나리오·66 TLA+·OPA), `coding-style-refactoring-principles`(509카타) | 1,093 |
| **05** | [`maps/05-toy-project-ops-and-troubleshooting.md`](./maps/05-toy-project-ops-and-troubleshooting.md) | `toy-project` · `upkeep` · `troubleshooting` (3개 Git 레포) | `toy-project` 풀스택 모노레포 759파일 전수(Java 25 백엔드·Next.js 16 프론트·Terraform `main`/`platform`·k3d/Rocky VM/Sonar/Infracost), `upkeep`(Private 운영 허브 52파일 전수, `local/patterns.sh` 내용 비노출), `troubleshooting`(사건 #1 Secretive 쇼트 리드 11파일 전수) | 1,638 |
| **06** | [`maps/06-cli-tools-reference.md`](./maps/06-cli-tools-reference.md) | **전체 CLI 도구 통합 사용 설명서** | `~/githubs/bin/` 55종 전수(자체 제작 16종 상세 매뉴얼 + 외부 OSS 39종 사용법), `bin/` 미등록 21개 저장소 CLI·스크립트·`Makefile`·`gradlew`·`package.json`·훅 93개 엔트리(174파일), 7대 목적별 빠른 참조 치트시트 | 1,045 |

### 워크스페이스 1~2 Depth 한눈에 보기

```text
~/
├── githubs/                                   # [Read-Only] 21개 직접 Git 레포 + 7개 스캐폴딩 + bin 55종 + opensource 48종
│   ├── .github-profile/                       # [Map 00] GitHub 프로필 대문 (README.md 심링크 대상)
│   ├── bin/                                   # [Map 00, 06] 통합 CLI 심링크 55종 (자체 16 + OSS 39)
│   ├── coralstay-software-factory/            # [Map 01] Sigkill Foundry 상위 설계 + components/ 3개 레포
│   ├── dev-tools/                             # [Map 02] dev-toolchain, central-docs-collector, source-header, ebpf-wire-to-code-tracer, omnivim
│   ├── freeride/                              # [Map 03, 04] 연합 루트 + doctree + 수련 레포 6종 + 스캐폴딩 7종 + dev-toolchain 심링크
│   ├── opensource/                            # [Map 00] 포크 없는 Git Bundle 오픈소스 48종 (in-use 46 + to-study 2)
│   ├── toy-project/                           # [Map 05] react-next-spring-postgresql-terraform-aws 풀스택 모노레포
│   ├── upkeep/                                # [Map 05] Private 운영·신원·키·재초기화·마찰 허브
│   └── troubleshooting/                       # [Map 05] 실전 장애 근본원인·재현 아카이브
├── github-gardenning/                         # [Read/Write] 현재 디렉터리 (통합 지도·도메인 맵·아키텍처 사유 노트·시각화)
└── central-docs/                              # [Read-Only] 중앙 문서·프롬프트 평탄 아카이브 (2,371파일)
```

---

## 4. 기록 및 산출물 인덱스

| 작성일 | 유형 | 파일 | 핵심 내용 | 주요 대상 |
| :--- | :--- | :--- | :--- | :--- |
| `2026-10-30` | 아키텍처·경계면 노트 | [2026-10-30-boundary-hooks-and-review-visualization.md](./2026-10-30-boundary-hooks-and-review-visualization.md) | 100% 커버리지·빈 슬롯 제로 규율의 트레이드오프, 외부 경계면 4대→11대 확장 및 `doctree` 가짜 그린 패치 명세, 4단계 훅 규칙 묶음(Bundle 1~4), 인지부하 절감 리뷰 시각화 설계 | `coralstay-software-factory`, `freeride/doctree`, `dev-tools/*` |
| `2026-11-06` | 도구·히스토리 분석 | [2026-11-06-claude-cli-vs-antigravity-project-mapping.md](./2026-11-06-claude-cli-vs-antigravity-project-mapping.md) | `~/githubs` 26개 저장소별 실제 구현 도구(Claude Code CLI vs Antigravity CLI) 매핑 및 작업 방식에 따른 품질·결함 패턴 비교 분석 | `~/githubs` 전 저장소, `~/.claude`, `~/.gemini`, `~/central-docs` |
| `2026-11-22` | 시각화 산출물 (HTML) | [trace_dashboard.html](./trace_dashboard.html) | `eBPF-WireToCode-Tracer` 7-Layer Wire-to-PreCompute-to-ALU 인터랙티브 대시보드 (Graphviz SVG 토폴로지, 노드 인스펙터, 6-Layer 타임라인, 7-Layer 매트릭스, `--compare` 비교 탭) | `dev-tools/ebpf-wire-to-code-tracer` |
| `2026-11-26` | 전체 통합 지도 (Atlas) | [WORKSPACE_TREE_MAP.md](./WORKSPACE_TREE_MAP.md) · [`maps/00`~`06`](./maps/) | `~/githubs`·`~/github-gardenning`·`~/central-docs` 최하단 말단 파일 `tree`, 디렉터리/파일별 역할·동작·입출력, `bin/` 55종 및 저장소별 전체 CLI 사용법 | 전체 워크스페이스 (21개 Git 레포 + 공용 인프라 + 형제 2종) |
| `2026-11-29` | 크로스-에이전트 인계서 | [CLAUDE_HANDOFF.md](./CLAUDE_HANDOFF.md) | `coralstay-repo-ownership` 규칙에 따라 `owner: claude` 저장소(`coralstay-software-factory`, `.github-profile`, `dev-toolchain`)의 후속 커밋·푸시·동기화 인계 목록 및 Claude Code용 프롬프트 | `claude` 담당 저장소 3종 |
| `2026-11-29` | 프롬프트 계층·근거 노트 | [2026-11-29-prompt-hierarchy-and-provenance-architecture.md](./2026-11-29-prompt-hierarchy-and-provenance-architecture.md) | AI Provenance / Intent Log 용어 체계, Chip Huyen(*AI Engineering*, 2025) 및 8편 핵심 논문 근거, `~/central-docs` L0~L4 5계층 구조, Append-only 보존·누락 감사·`launchd` 설계 | `dev-tools/central-docs-collector`, `~/central-docs` |
| `2026-11-30` | 프롬프트 · 코드 결정 · 서문 근거 정본 | [2026-11-30-intentional-prompting-methods-and-evidence-map.md](./2026-11-30-intentional-prompting-methods-and-evidence-map.md) · [`prompt-methods/`](./prompt-methods/README.md) ([`00` 서문·근거](./prompt-methods/00-preface-foundations-and-references.md) · [`07` 코드 결정표](./prompt-methods/07-code-decisions-and-implementation-evidence.md) · [`08` 21개 전 저장소 1장 시트](./prompt-methods/08-all-21-repositories-one-page-architecture.md) · **[`09` 234권 ISBN·소장 검증 대장](./prompt-methods/09-verified-234-library-isbn-and-provenance-ledger.md)**) | **21개 전 저장소 1장 시트(`08`)**, **234건 보유 도서·논문 `ISBN-13`/`DOI` 일치 및 소장 시점 검증 대장(`09`)**, 서문(`00`), 전수 프롬프트 6대 공인 기준군(`01~06`), 실제 코드 결정 `#L` 증거(`07`) | 전체 AI 채널(`Claude`·`Antigravity`·`Codex`·`Cursor`) 및 21개 저장소 |
| `2026-11-30` | 세션 회고 | [2026-11-30-central-docs-prompt-hierarchy-retrospective.md](./2026-11-30-central-docs-prompt-hierarchy-retrospective.md) | `central-docs` 4대 AI 통합·L0~L4 실물화·저작권 정화·`launchd` 자동화·`ruff` 0건 달성 회고(Keep/Problem/Lessons) 및 후속 개선 백로그 기록 | `dev-tools/central-docs-collector`, `~/central-docs`, `~/github-gardenning` |
| `2026-12-04` | GitHub 프로필 대문 원고 | [GITHUB_PROFILE_README.md](./GITHUB_PROFILE_README.md) | `github.com/coralstay` (`.github-profile/README.md`) 교체용 통합 대문 — 학부 전공·234권 서문, 21개 전 저장소 아키텍처 다이어그램, 프로젝트별 `[만든 의도 · 역할과 책임 · 입력(In) · 출력(Out)]` 압축 명세 | `~/githubs/.github-profile` (`owner: antigravity`) |
| `2026-12-10` | 아키텍처 설계 결정 (ADR) | [2026-12-10-ebpf-tracer-track-c-decision-and-sla-roadmap.md](./2026-12-10-ebpf-tracer-track-c-decision-and-sla-roadmap.md) | `ebpf-wire-to-code-tracer` 차기 방향 **트랙 C 채택**(`decision-1`, `DRAFT-1~3`: `256MB` RingBuf 동적 축소 + 5대 국제 표준 SLA 벤치마크 + 커널 내 상시 `log2` 히스토그램 & 꼬리 지연 Exemplar 2단 엔진) 및 HTTP/2·코루틴 ABI 명시적 비목표 확정 | `dev-tools/ebpf-wire-to-code-tracer` (`owner: antigravity`) |

---

## 5. 문서 네이밍 및 분류 컨벤션

### 파일 네이밍
- **분석·사유 마크다운 노트**: `YYYY-MM-DD-<kebab-case-topic>.md`
  - 날짜 접두사로 시간순 흐름을 유지하고, 영문 소문자 케밥 케이스로 주제를 명확히 드러냅니다.
- **상시 갱신형 구조·CLI 지도**: `maps/NN-<domain-slug>.md` (도메인별 원본 SSOT) 및 루트 `WORKSPACE_TREE_MAP.md` (단일 통합본)
  - 분할 맵을 갱신한 뒤 통합본을 재생성해 정합성을 유지합니다.
- **시각화·정적 산출물 (`.html`, `.svg` 등)**: 역할이 드러나는 간결한 파일명을 사용합니다(예: `trace_dashboard.html`). 산출물이 늘어나면 날짜 접두사를 붙이거나 별도 하위 디렉터리로 정리합니다.

### 문서 상단 메타데이터 권장 형식
새 마크다운 노트를 작성할 때는 문서 맨 위에 아래 항목을 간결히 적습니다.
- **작성일**: `YYYY-MM-DD`
- **대상 워크스페이스 / 저장소 (Read-Only)**: 분석한 `~/githubs/...` 경로 링크
- **조사 근거**: 참조한 코드, 설정, Git 이력, `~/central-docs` 또는 세션 로그 경로

### `central-docs-collector` 자동 분류 연동 규칙
[`central-docs-collector.py`](file:///Users/coralstay/githubs/dev-tools/central-docs-collector/central-docs-collector.py)의 분류 기준에 따라 이 디렉터리의 파일은 아래처럼 처리됩니다.
- 일반 `.md` 노트 및 `maps/*.md`·`WORKSPACE_TREE_MAP.md` → `design / workspace-doc`으로 자동 수집
- 파일명에 `decision` 또는 `설계-결정`이 포함되거나 `decisions/`·`adr/` 하위에 둔 `.md` → `decision` 카테고리로 분류
- 파일명에 `prompt`가 포함된 `.md` → `prompt / prompt-spec`으로 분류
- `.html` 등 비-마크다운 시각화 산출물 → 수집 대상에서 자동 제외되므로, 핵심 해석은 마크다운 노트에 함께 남기고 이 `README.md` 인덱스에 등록합니다.

---

## 6. AI 에이전트 / 세션 작업 가이드

### 세션 시작 체크리스트
1. 이 [`README.md`](./README.md)와 주제에 해당하는 [`maps/00`~`06`](./maps/) 또는 [`WORKSPACE_TREE_MAP.md`](./WORKSPACE_TREE_MAP.md)를 먼저 읽어 중복 탐색을 피합니다.
2. `~/githubs` 탐색 시 **읽기 전용 도구·명령만 사용**합니다(파일 편집, 빌드/테스트 부산물 생성, `git` 상태 변경 금지; `upkeep/local/patterns.sh` 같은 로컬 민감 파일 내용은 절대 문서에 옮기지 않음).
3. 과거 프롬프트나 여러 저장소의 결정사항을 빠르게 찾을 때는 `~/central-docs/INDEX.md`를 참고하거나, 읽기 전용 검색 옵션을 활용합니다.
   ```bash
   python3 ~/githubs/dev-tools/central-docs-collector/central-docs-collector.py -f "<검색어>"
   ```

### 기록 워크플로
1. **탐색 & 대조**: `~/githubs`의 실제 코드·문서·이력을 읽어 사실관계를 확인하고 구조적 쟁점과 트레이드오프를 도출합니다.
2. **문서화**: 결론·설계안·패치 명세를 `YYYY-MM-DD-<topic>.md`로 정리하거나, 구조 변경 사항을 해당 `maps/NN-*.md`에 반영합니다. 실제 코드 변경이 필요한 항목은 "어느 파일의 어느 부분을 왜 바꾸는지" 명세 수준으로만 남깁니다.
3. **인덱스 및 통합 지도 동기화**: 새 노트·산출물을 추가했거나 `maps/`를 수정했다면 `WORKSPACE_TREE_MAP.md`와 이 `README.md`의 표를 함께 갱신합니다.
