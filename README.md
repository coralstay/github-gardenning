# github-gardenning

형제 디렉터리인 `~/githubs` 아래의 저장소들을 <strong>읽기 전용(Read-Only)</strong>으로 탐구·분석하며, **1인 + 멀티 AI 에이전트 + 30개 저장소 환경에 맞는 공학 지표 체계를 설계·실험하는 전용 가드닝 저장소**입니다. 현재 **`3×3` 운영 매트릭스 + α(코드 성숙도 후보) · 코리코프(Khorikov) 테스트 가치 공식 · DORA · 에이전트 훅/eBPF 관측 지표**의 조합과 적용 경계를 실험 중이며, 아키텍처 사유·중앙 아카이브(`~/central-docs/MANIFEST.json`) 통합 집계·전체 지도 스냅샷·시각화 산출물을 함께 축적합니다.

> **지표 설계 실험실 (Work in Progress)**: 코드를 직접 고치는 작업장이 아니라, 여러 저장소를 한 발 떨어져 조망하며 **"어떤 지표를 남기고, 어떻게 결합하고, 무엇을 버릴지"** 를 실험·반증하고 개선 명세를 다듬는 **지표 설계·사유·관측 기록실**입니다.
> - **지표 설계 1장 요약서**: [`METRICS_DESIGN.md`](./METRICS_DESIGN.md) — `3×3 + α`(코드 성숙도 등) · 코리코프 · DORA · SPACE 현재 설계 지도, 결합 가설, 미결 질문 6선
> - **진행 중인 실험·할 일 큐**: [`todo/README.md`](./todo/README.md) — [`TODO-003`](./todo/003-metrics-design-3x3-alpha-khorikov-dora.md) (`3×3+α`·코리코프·DORA 설계 검증) · [`TODO-001`](./todo/001-ebpf-pillar-c-snapshot.md) (기둥 C eBPF) · [`TODO-002`](./todo/002-hypothesis-shrinking-and-b-hook.md) (Hypothesis · 기둥 B `B_hook`)

---

## 1. 목적 및 운영 원칙

1. **지표 설계 실험실로서 가설·실측·미결을 정직하게 구분한다.**
   - **`3×3 + α`(현재 `+ α` 후보: 코드 성숙도) · 코리코프 `V_test` · DORA · SPACE · 토큰 효율** 등 지표 체계 전반을 실험 중이며, 확정된 실측과 아직 답을 모르는 열린 질문은 1장 설계서 [`METRICS_DESIGN.md`](./METRICS_DESIGN.md)와 [`todo/`](./todo/README.md)에서 투명하게 추적합니다.
2. **`~/githubs`와 `~/central-docs`는 항상 읽기 전용(Read-Only)으로 유지한다.**
   - 이 공간에서 진행하는 모든 대화·분석·자동 수집(`metrics`, `garden`)은 `~/githubs`와 `~/central-docs` 내부의 코드, 설정, Git 상태(브랜치·인덱스·워킹 트리), 캐시를 일절 수정하지 않습니다.
   - 수정 제안이나 패치 초안이 나오더라도 `~/githubs`에 직접 적용하지 않고, 이 디렉터리의 마크다운 문서 안에 명세 형태로만 기록하거나 담당 규칙에 따라 `backlog/drafts/` 초안으로 인계합니다.
3. **사실 구간과 해석 구간을 분리해 결정론적으로 갱신한다.**
   - [metrics/](./metrics/)(`git log` · `~/.claude/hooks-logs/` · 선택적 `eBPF` · `~/central-docs/MANIFEST.json`)와 [garden/](./garden/)이 `<!-- AUTO:BEGIN ... -->` ~ `<!-- AUTO:END ... -->` 마커 구간만 멱등 갱신하고, 마커 바깥의 수기 서술(ADR·트레이드오프·해석)은 바이트 단위로 보존합니다.
4. **근거 중심(Evidence-First)으로 기록한다.**
   - 분석과 주장은 실제 파일 경로·라인 번호, Git 이력, `~/central-docs/MANIFEST.json`, 또는 실측 CLI 출력 등 재현 가능한 근거와 함께 남깁니다.
5. **중앙 문서 수집기와 연동되는 구조를 유지한다.**
   - [`central-docs-collector`](https://github.com/coralstay/central-docs-collector) 실행 시 형제 폴더인 `~/github-gardenning`의 마크다운 문서도 함께 스캔되어 `~/central-docs`에 `github-gardenning` 접두사로 수집됩니다.

---

## 2. 주변 디렉터리와의 관계 및 자동 집계 스냅샷

| 경로 | 역할 | 이 공간에서의 접근 방식 |
| :--- | :--- | :---: |
| `~/githubs` | 실제 소스 코드·설계서·도구·수련 저장소 모음 (`repos.tsv` + `bin/` + `opensource/`) | **Read-Only** |
| `~/github-gardenning` *(현재 디렉터리)* | 크로스-레포 아키텍처 사유 노트, `3×3` 통합 Record, 결정론적 `metrics`/`garden` CLI, 프로필 미러 원고, 지도 스냅샷 보관 | **Read / Write** |
| `~/githubs/dev-tools/central-docs-collector` | `~/githubs`·`~/github-gardenning` 문서 및 4대 글로벌 AI 프롬프트·설정을 평탄·5계층(`L0`~`L4`) 수집·검색하는 CLI 도구 | **Read-Only** |
| `~/central-docs` | `central-docs-collector`가 수동 스냅샷으로 갱신하는 중앙 문서·결정·프롬프트·실행 궤적 아카이브 (`MANIFEST.json`, `PROMPT_HIERARCHY.md`, `DECISIONS_INDEX.md`, `COVERAGE_AUDIT.md`, `INDEX.md`) | **Read-Only** *(입력 바인딩)* |

<!-- AUTO:BEGIN README_LIVE_SNAPSHOT -->
> **자동 집계 스냅샷 (`2026-12-12 16:37 +0900`)** — `python3 -m garden sync` · 검증 `python3 -m garden check --strict-upstream`

| 관측 입력원 | 상태 | 핵심 실측 요약 |
| :--- | :---: | :--- |
| **워크스페이스 SSOT (`repos.tsv` · `bin/`)** | `live` | 총 **`30개` 저장소** (`~/githubs` 28 + 형제 2; 담당: `antigravity` 22 · `claude` 5 · `claude-other` 1) · `~/githubs/bin/` **`51종`** (자체 `12` · 외부 `39`) |
| **기둥 A · `git log` (`metrics`)** | `live` | `30개` 저장소 · `30d` `955건` (실질 `432` · 절차 `54.8%` · 전역 `Q_fix=9.3%`) · `3×3` 경보 `4건` · 재작업 주의 `1건` |
| **기둥 B · Claude 훅 (`~/.claude/hooks-logs`)** | `partial` | 도구 실패율 `E_tool=2.26%` · 계획 위반 `V_plan=35.00%` · 초안 승격 `P_draft=72.38%` · 물리 차단 `B_hook=측정 불가` |
| **기둥 C · eBPF 런타임 (`krayctl`)** | `not_connected` | `R_net=측정 불가` · `R_tail=측정 불가` · `R_verdict=측정 불가` (`traced=0`) |
| **중앙 아카이브 (`~/central-docs/MANIFEST.json`)** | `live` | 수집 `1,933건` (비-혼입 `1,933` · `.md 1,644`) · 프롬프트 **`5,217건`** · L4 궤적 `63세션` · 민감정보 정화 `49,419건` |
<!-- AUTO:END README_LIVE_SNAPSHOT -->

---

## 3. 워크스페이스 전체 구조 · 파일 역할 · CLI 통합 지도 *(스냅샷 아카이브)*

<!-- AUTO:BEGIN README_MAPS_TABLE -->
> **시점 고정 스냅샷 아카이브** — 아래 7개 분할 맵(합계 `6,968줄`)과 통합본 [`WORKSPACE_TREE_MAP.md`](./WORKSPACE_TREE_MAP.md)(`7,073줄`)은 실측 기준일 스냅샷으로 보존되며, 현재 실시간 수치·지표는 상단 자동 스냅샷과 [`PROJECT_LIMITS_AND_IDEAS.md`](./PROJECT_LIMITS_AND_IDEAS.md)를 정본으로 삼습니다.

| 번호 | 분할 맵 파일 | 스냅샷 기준일 | 제목 | 줄 수 |
| :-: | :--- | :---: | :--- | --: |
| **00** | [`maps/00-workspace-and-infra.md`](./maps/00-workspace-and-infra.md) | `2026-11-22` | 00. 워크스페이스 토폴로지 · 공용 인프라(bin / opensource / central-docs) 구조 및 파일 역할 맵 | 594 |
| **01** | [`maps/01-coralstay-software-factory.md`](./maps/01-coralstay-software-factory.md) | `2026-11-22` | 01. coralstay-software-factory (Sigkill Foundry) 구조 및 파일 역할 맵 | 1,154 |
| **02** | [`maps/02-dev-tools.md`](./maps/02-dev-tools.md) | `2026-11-22` | 02. dev-tools (개발 인프라 · 커널 관측 · 생산성 도구) 구조 및 파일 역할 맵 | 699 |
| **03** | [`maps/03-freeride-platform-and-doctree.md`](./maps/03-freeride-platform-and-doctree.md) | `2026-11-22` | 03. freeride 플랫폼 루트 · doctree 엔진 · 스캐폴딩 트랙 구조 및 파일 역할 맵 | 736 |
| **04** | [`maps/04-freeride-kata-repos.md`](./maps/04-freeride-kata-repos.md) | `2026-11-22` | 04. freeride 수련 저장소 6종 (Kata Repositories) 구조 및 파일 역할 맵 | 1,093 |
| **05** | [`maps/05-toy-project-ops-and-troubleshooting.md`](./maps/05-toy-project-ops-and-troubleshooting.md) | `2026-11-22` | 05. toy-project · upkeep · troubleshooting 구조 및 파일 역할 맵 | 1,638 |
| **06** | [`maps/06-cli-tools-reference.md`](./maps/06-cli-tools-reference.md) | `2026-11-22` | 06. 전체 CLI 도구 통합 사용 설명서 (`~/githubs/bin` + 저장소별 CLI 전수) | 1,054 |
<!-- AUTO:END README_MAPS_TABLE -->

---

## 4. 기록 및 산출물 인덱스

<!-- AUTO:BEGIN README_GARDEN_INVENTORY -->
### 상시 갱신 정본 · 프로그래머블 패키지 · 보조 자산

| 구분 | 경로 | 역할 / 현황 |
| :--- | :--- | :--- |
| 상시 정본 | [`README.md`](./README.md) | 운영 헌장 · 통합 인덱스 · 지표 설계 실험실 안내 · 자동 동기화 게이트 |
| 상시 정본 | [`METRICS_DESIGN.md`](./METRICS_DESIGN.md) | 지표 설계 실험실 1장 설계서 — `3×3 + α`(코드 성숙도 등) · 코리코프 · DORA · SPACE 실험 및 미결 분기점 |
| 상시 정본 | [`PROJECT_LIMITS_AND_IDEAS.md`](./PROJECT_LIMITS_AND_IDEAS.md) | 30개 저장소 통합 할 일 · 아키텍처 분기점 · 3×3 매트릭스 · 실측 Record (SSOT) |
| 상시 정본 | [`GITHUB_PROFILE_README.md`](./GITHUB_PROFILE_README.md) | `github.com/coralstay` 프로필 대문 미러 원고 |
| 상시 정본 | [`CLAUDE_HANDOFF.md`](./CLAUDE_HANDOFF.md) | `owner: claude` / `claude-other` 저장소 인계서 및 커밋 기준 상태 표 |
| 상시 정본 | [`TECH_STACK_CATALOG.md`](./TECH_STACK_CATALOG.md) | 워크스페이스 · `github-gardenning` 런타임·라이브러리 통합 카탈로그 (`PURL` · CycloneDX · 선택 이유) |
| 상시 정본 | [`WORKSPACE_TREE_MAP.md`](./WORKSPACE_TREE_MAP.md) | `maps/00~06` 단일 통합 지도 (시점 고정 스냅샷 합본) |
| Python 패키지 | [`metrics/`](./metrics/) | Python 표준 라이브러리 모듈 `11개` |
| Python 패키지 | [`garden/`](./garden/) | Python 표준 라이브러리 모듈 `15개` |
| Python 패키지 | [`stack/`](./stack/) | Python 표준 라이브러리 모듈 `7개` |
| Python 패키지 | [`scripts/`](./scripts/) | Python 표준 라이브러리 모듈 `2개` |
| Python 패키지 | [`tests/`](./tests/) | Python 표준 라이브러리 모듈 `11개` |
| 가드닝 할 일 큐 | [`todo/README.md`](./todo/README.md) | 총 `3건` (`open 3건` · `requirements-engineering`/`Backlog.md` 분리 운영) |
| 운영 런북 | [`runbooks/`](./runbooks/) | 총 `1건` ([`ci-operations.md`](./runbooks/ci-operations.md)) |
| 학술 근거 색인 | [`ref/README.md`](./ref/README.md) | `3×3` 매트릭스 · DORA · 에이전트 하네스 근거 문헌 색인 *(PDF는 `.gitignore` 격리)* |
| 프롬프트 인과 분석 | [`prompt-methods/README.md`](./prompt-methods/README.md) | 6대 공학 기준군 프롬프트·코드 결정 매핑(`00`~`09`, `2026-11-30` 스냅샷) |
| 프로필 배지 | [`badges/`](./badges/) | SVG `4종` ([`archive.svg`](./badges/archive.svg) · [`languages.svg`](./badges/languages.svg) · [`repos.svg`](./badges/repos.svg) · [`runtime.svg`](./badges/runtime.svg)) |
| 시각화 산출물 | [`trace_dashboard.html`](./trace_dashboard.html) | `eBPF-WireToCode-Tracer` 7-Layer 인터랙티브 대시보드 |

### 날짜별 아키텍처 사유 · 회고 · ADR 노트 *(시점 고정 기록)*

| 작성일 | 파일 | 제목 | 줄 수 |
| :---: | :--- | :--- | --: |
| `2026-10-30` | [`2026-10-30-boundary-hooks-and-review-visualization.md`](./2026-10-30-boundary-hooks-and-review-visualization.md) | 외부 경계면 방어·훅 규칙 묶음·인지부하 절감 리뷰 시각화 아키텍처 기록 | 226 |
| `2026-11-06` | [`2026-11-06-claude-cli-vs-antigravity-project-mapping.md`](./2026-11-06-claude-cli-vs-antigravity-project-mapping.md) | `~/githubs` 프로젝트별 구현 도구 매핑 (Claude Code CLI vs Antigravity CLI) 및 특성 분석 | 62 |
| `2026-11-29` | [`2026-11-29-prompt-hierarchy-and-provenance-architecture.md`](./2026-11-29-prompt-hierarchy-and-provenance-architecture.md) | 프롬프트 · 컨텍스트 5계층 아키텍처 및 엔지니어링 프로비넌스 검증 설계 | 82 |
| `2026-11-30` | [`2026-11-30-central-docs-prompt-hierarchy-retrospective.md`](./2026-11-30-central-docs-prompt-hierarchy-retrospective.md) | 세션 회고: 중앙 프롬프트·컨텍스트 5계층 아카이브 구축 및 `launchd` 자동화 | 75 |
| `2026-11-30` | [`2026-11-30-intentional-prompting-methods-and-evidence-map.md`](./2026-11-30-intentional-prompting-methods-and-evidence-map.md) | 전수 프롬프트(`4,552건`) 기반 LLM 활용 방법론 및 실물 증거 매핑표 | 70 |
| `2026-12-10` | [`2026-12-10-ebpf-tracer-track-c-decision-and-sla-roadmap.md`](./2026-12-10-ebpf-tracer-track-c-decision-and-sla-roadmap.md) | eBPF Wire-to-Code Tracer 차기 아키텍처 설계 결정: 트랙 C 채택 및 국제 표준 기반 SLA 아젠다 | 47 |
| `2026-12-12` | [`2026-12-12-ci-cd-and-markdown-governance-decision.md`](./2026-12-12-ci-cd-and-markdown-governance-decision.md) | CI/CD 아키텍처 · 마크다운 9종 포맷 강제 · AI 에이전트 가드레일 설계 결정 | 92 |
<!-- AUTO:END README_GARDEN_INVENTORY -->

---

## 5. 문서 네이밍 및 결정론적 운영 컨벤션

### 파일 네이밍
- **분석·사유·결정 마크다운 (9종 스키마 강제)**: `garden new <decision|note|prompt|retrospective|runbook|todo|reference> <slug>`로 표준 프론트매터·필수 섹션 생성 (`2026-12-12` 이전 노트 6편·`maps/`·`prompt-methods/`는 `L1` 보존)
- **상시 갱신 정본 (`living` · `AUTO` 마커 관리)**: [`README.md`](./README.md), [`METRICS_DESIGN.md`](./METRICS_DESIGN.md), [`PROJECT_LIMITS_AND_IDEAS.md`](./PROJECT_LIMITS_AND_IDEAS.md), [`CLAUDE_HANDOFF.md`](./CLAUDE_HANDOFF.md), [`TECH_STACK_CATALOG.md`](./TECH_STACK_CATALOG.md), [`todo/README.md`](./todo/README.md)
- **운영 런북 · 기술 스택 카드 · 할 일 큐**: [`runbooks/ci-operations.md`](./runbooks/ci-operations.md) (`runbooks/<slug>.md`) · [`catalog/tech-stack/`](./TECH_STACK_CATALOG.md) (`doc_type: tech-stack` · CycloneDX `1.6` SBOM) · [`todo/`](./todo/README.md) (`todo/NNN-<slug>.md`)
- **프로필 미러 원고 (`SHA-256` 일치 검증)**: [`GITHUB_PROFILE_README.md`](./GITHUB_PROFILE_README.md) ↔ `~/githubs/.github-profile/README.md`
- **자동 생성 SVG 배지 (`badges.drift` 검증)**: [`badges/repos.svg`](./badges/repos.svg), [`badges/archive.svg`](./badges/archive.svg) *(수동 배지 `runtime.svg`·`languages.svg`는 고정)*
- **기준 스냅샷 · CI/CD · 거버넌스**: `snapshots/baseline.json` · [`.github/workflows/ci.yml`](./.github/workflows/ci.yml) · [`.github/workflows/pages.yml`](./.github/workflows/pages.yml) · [`.github/dependabot.yml`](./.github/dependabot.yml) · [`2026-12-12-ci-cd-and-markdown-governance-decision.md`](./2026-12-12-ci-cd-and-markdown-governance-decision.md)
- **도메인별 구조 지도 스냅샷**: `maps/NN-<domain-slug>.md` 및 단일 통합본 [`WORKSPACE_TREE_MAP.md`](./WORKSPACE_TREE_MAP.md)
- **시각화·정적 산출물**: [`trace_dashboard.html`](./trace_dashboard.html), [`badges/`](./badges/)

### 문서 상단 메타데이터 권장 형식
새 마크다운 노트를 작성할 때는 문서 맨 위에 아래 항목을 간결히 적습니다.
- **작성일**: `YYYY-MM-DD`
- **대상 워크스페이스 / 저장소 (Read-Only)**: 분석한 `~/githubs/...` 경로 또는 저장소명
- **조사 근거**: 참조한 코드, 설정, Git 이력, `~/central-docs/MANIFEST.json` 또는 실측 출력

### `central-docs-collector` 자동 분류 연동 규칙
- 일반 `.md` 노트 및 `maps/*.md`·`WORKSPACE_TREE_MAP.md` → `design / workspace-doc`으로 수집
- 파일명에 `decision` 또는 `설계-결정`이 포함되거나 `decisions/`·`adr/` 하위에 둔 `.md` → `decision` 카테고리로 분류
- 파일명에 `prompt`가 포함된 `.md` → `prompt / prompt-spec`으로 분류
- `.html` 등 비-마크다운 시각화 산출물 → 수집 대상에서 제외되므로 핵심 해석은 마크다운 노트에 남깁니다.

---

## 6. AI 에이전트 / 세션 작업 가이드 (`garden` CLI · `metrics`)

`./garden-cli.py` (또는 `~/.local/bin/garden` 심볼릭 링크)는 POSIX·GNU·`NO_COLOR`·Agent-Ergonomic(`cli-audit --strict`) 계약을 충족하는 Python 3.9+ 표준 라이브러리 단일 CLI입니다.

### 통합 `garden` CLI 명령어 (권장)
```sh
garden new decision my-adr --title "제목"  # 10종 마크다운 스키마 템플릿 생성 (decision/note/prompt/retrospective/runbook/todo/reference/tech-stack)
garden stack --enrich --sync              # 29개 저장소(github-gardenning 포함) 런타임·라이브러리 수집 + deps.dev 보강 + CycloneDX 1.6 SBOM·카탈로그 갱신
garden verify --with-linters              # 프로필 미러 + SVG 배지 + AUTO 2회 멱등 → 로컬/UTC check(8종) → 테스트 → ruff/source-header/cli-audit/vulture/gitleaks/actionlint
garden verify --check-only --json         # 파일 수정 없이 검증만 수행하고 순수 JSON 리포트 출력
garden sync --dry-run --json              # 디스크 변경 없이 갱신 대상 미리보기 (--no-profile-mirror · --no-badges · --update-baseline 지원)
garden check --strict-upstream --json     # 드리프트·마크다운 9종 스키마·링크·/Users/ 경로·프로필 미러·SVG 배지·단조성·MANIFEST 판정 (exit 0/1)
garden diff --json                        # snapshots/baseline.json 대비 지표 변화량·3×3 셀 이동·회귀 경보 출력 (--fail-on-regression 지원)
garden build-site --from-snapshot snapshots/baseline.json --out _site  # GitHub Pages 정적 대시보드 빌드 (G2-a)
garden report --format markdown           # 통합 관측 리포트(실시간 미커밋 포함) 출력 (--json 지원)
garden metrics --json                     # 3대 기둥 + MANIFEST.json 실측 스냅샷 단독 출력 (--as-of 고정 지원)
./scripts/garden-reconcile.py --dry-run --open-pr --json               # G2-c 엣지 트리거 감지 · 조용한 단일 PR 리컨실러
```

### 호환 모듈 · 래퍼 호출 (Python 3.9 · 3.14)
```sh
./garden-cli.py --help                               # 저장소 루트 직접 실행 (`~/.local/bin/garden` 미연결 환경)
python3 scripts/garden-sync.py --with-linters        # `garden verify` 호환 래퍼
python3 -m unittest discover -s tests -v             # 단위·계약·회귀·프로퍼티 테스트 전체 실행
```

### 동기화 커밋 규약 (고정점 불변식)
- `garden sync`로 갱신된 문서(`GITHUB_PROFILE_README.md`, `README.md`, `PROJECT_LIMITS_AND_IDEAS.md`, `CLAUDE_HANDOFF.md`)만 커밋할 때는 커밋 메시지 접두어를 **`docs(sync): ...`** 로 남깁니다.
- `metrics`/`garden`은 `docs(sync):` 발행 커밋을 기준 시각(`as_of`)과 커밋 집계에서 제외하므로 **`sync → docs(sync): 커밋 → check`가 항상 고정점(`exit 0`)** 을 유지하며, 실제 작업 커밋(`feat:`·`fix:`·`docs:` 등)이 들어오면 즉시 드리프트를 감지합니다.

### 오프라인 스냅샷 저장 · 재생 · 추세 비교
```sh
garden sync --update-baseline                                 # snapshots/baseline.json 기준 스냅샷 갱신
garden check --from-snapshot snapshots/baseline.json --json   # GitHub Actions CI와 동일한 오프라인 재현 게이트
garden diff --base snapshots/baseline.json --fail-on-regression
```

### 세션 시작 체크리스트
1. 이 [`README.md`](./README.md), 지표 설계 1장 요약서 [`METRICS_DESIGN.md`](./METRICS_DESIGN.md), 그리고 실측 원장 [`PROJECT_LIMITS_AND_IDEAS.md`](./PROJECT_LIMITS_AND_IDEAS.md)와 [`todo/README.md`](./todo/README.md)를 먼저 읽어 중복 탐색을 피합니다.
2. `~/githubs` 및 `~/central-docs` 탐색 시 **읽기 전용 도구·명령만 사용**합니다(`upkeep/local/` 등 민감 파일과 `*.bak` 격리 파일은 열람하지 않음).
3. 문서를 추가·수정한 뒤에는 `garden verify --with-linters`로 멱등성·게이트·회귀/프로퍼티 테스트·린트·CLI 계약을 일괄 통과시킨 뒤 `docs(sync):` 커밋으로 확정합니다.
