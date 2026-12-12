<div align="center">

# github-gardenning

**30개 저장소를 읽기 전용으로 관측·기록하고 규칙 정합을 검증하는 저장소**

`Read-Only Observatory` · `3×3 Operating Matrix` · `Tech Stack Record` · `Regression Guard`

[![저장소](./badges/repos.svg)](./PROJECT_LIMITS_AND_IDEAS.md)
[![런타임 환경](./badges/runtime.svg)](./TECH_STACK_CATALOG.md)
[![작업 방식](./badges/languages.svg)](./runbooks/ci-operations.md)
[![추적 기록](./badges/archive.svg)](./ref/README.md)

</div>

---

> **To-do:** 현재 작업은 문서 용어(`Record`) 정합, 회귀 검증, 코드 정리에 두고 있습니다 ([할 일 큐](./todo/README.md) · [30개 저장소 통합 Record](./PROJECT_LIMITS_AND_IDEAS.md) · [에이전트 인계서](./CLAUDE_HANDOFF.md)).
>
> **지표 설계 메모:** 더 나은 소프트웨어를 만들기 위한 취미 실험으로 `3×3 + C`(상수 `C` 탐색), 코리코프 `V_test`, DORA 등 다양한 지표를 적용해 보는 1장 메모([`METRICS_DESIGN.md`](./METRICS_DESIGN.md))를 유지합니다.

이 저장소는 형제 디렉터리인 `~/githubs`(30개 저장소)와 `~/central-docs`를 **읽기 전용(Read-Only)** 으로 참조해 변경 이력, 기술 스택, 설계 기록을 모아 두는 공간입니다.

코드를 직접 수정하는 작업장이 아닙니다. 외부 패키지 없이 Python 3.9+ 표준 라이브러리로 작성한 `garden` CLI가 로컬 저장소에서 사실 데이터를 수집하고, 문서 안의 `AUTO` 마커 구간만 갱신합니다. 사람이 작성한 해석과 도구가 채우는 집계 데이터가 서로 덮어쓰지 않도록 구역을 나눴습니다.

이 저장소를 `~/githubs` 바깥에 분리해 둔 이유:

- **읽기 전용 경계 유지**: 이 저장소에서 실행하는 분석과 검증은 `~/githubs`와 `~/central-docs`의 코드·설정·Git 상태를 변경하지 않습니다.
- **규칙과 용어 회귀 검증**: 문서 형식(10종), `Record` 용어 통일, 문서 속 CLI 명령의 파서 일치 여부, CI 방어 게이트 동작을 반복 검사합니다.
- **대문과 중앙 아카이브 연동**: [`github.com/coralstay` 프로필 대문](./GITHUB_PROFILE_README.md)의 미러 일치와 중앙 아카이브([`central-docs-collector`](https://github.com/coralstay/central-docs-collector)) 수집 정합을 함께 점검합니다.

---

## 주요 Record 바로가기

| 항목 | 바로가기 | 내용 |
| :--- | :--- | :--- |
| **30개 저장소 통합 Record** | [`PROJECT_LIMITS_AND_IDEAS.md`](./PROJECT_LIMITS_AND_IDEAS.md) | `3×3` 운영 매트릭스, 실측 지표, 저장소별 한계와 할 일 |
| **지표 설계 메모** | [`METRICS_DESIGN.md`](./METRICS_DESIGN.md) | 더 나은 SW를 위한 `3×3 + C`(상수 `C` 탐색), 코리코프 `V_test`, DORA 취미 실험 메모 |
| **기술 스택 카탈로그 Record** | [`TECH_STACK_CATALOG.md`](./TECH_STACK_CATALOG.md) · [`deps-sbom.json`](./snapshots/deps-sbom.json) | 29개 저장소의 런타임·의존성 목록, 기술 선택 이유, CycloneDX SBOM |
| **GitHub 프로필 대문 미러** | [`GITHUB_PROFILE_README.md`](./GITHUB_PROFILE_README.md) · [`badges/`](./badges/) | `coralstay/coralstay` 대문 원고(미러 일치 검증)와 정적 SVG 배지 4종 |
| **에이전트 인계 · 할 일 큐** | [`CLAUDE_HANDOFF.md`](./CLAUDE_HANDOFF.md) · [`todo/README.md`](./todo/README.md) | `claude` 담당 저장소 인계 현황과 가드닝 할 일 목록 |
| **논문 · 게이트 · Python 기준서** | [`ref/README.md`](./ref/README.md) · [`AGENT_SE_PROCESS_REFERENCE.md`](./ref/AGENT_SE_PROCESS_REFERENCE.md) · [`CI_CD_GATE_REFERENCE.md`](./ref/CI_CD_GATE_REFERENCE.md) · [`PEP_REFERENCE.md`](./ref/PEP_REFERENCE.md) | 논문 10종 색인(`GM-01`~`GM-10`), 에이전트·SE 프로세스 기준, CI/CD 게이트 출처, PEP 14종 |
| **운영 런북 · 대시보드** | [`runbooks/ci-operations.md`](./runbooks/ci-operations.md) · [`trace_dashboard.html`](./trace_dashboard.html) | CI·Pages 운영 절차와 `eBPF` 7-Layer 시각화 |

---

## 전체 동작 흐름

> 외부 저장소와 로그는 읽기만 하며, Python 도구가 이를 집계·검증해 문서와 기준 스냅샷을 갱신합니다.

```mermaid
flowchart TD
    subgraph IN["1. 읽기 전용 입력원"]
        GH["~/githubs (28개 저장소)<br/>Git 이력 · 저장소/도구 목록 · 프로필 대문"]
        HK["~/.claude/hooks-logs<br/>도구 실패 · 계획 위반 · 초안 승격 로그"]
        CD["~/central-docs/MANIFEST.json<br/>수집 문서 · 프롬프트 · 실행 궤적 통계"]
        EB["eBPF 스냅샷 (선택)<br/>krayctl JSON 요약"]
    end

    subgraph ENG["2. Python 3.9+ 표준 라이브러리 엔진 (외부 의존성 0)"]
        MET["metrics/<br/>기둥 A·B·C 집계 + 3×3 운영 매트릭스 분류"]
        STK["stack/<br/>10종 의존성 파일 파싱 + 선택 이유 결합 + SBOM"]
        GDN["garden/<br/>AUTO 구역 갱신 · 10종 문서 검사 · 9종 정합 체크 · 게이트 감사"]
    end

    subgraph OUT["3. 갱신 대상과 검증"]
        DOC["상시 Record 문서<br/>README · PROJECT_LIMITS · CLAUDE_HANDOFF · todo · TECH_STACK"]
        SNP["오프라인 기준 스냅샷<br/>snapshots/baseline.json (시점 간 변화 비교)"]
        CI["CI · 회귀 검증<br/>Python 3.9/3.14 게이트 · 28종 카나리아 자가검증 · Pages 발행"]
    end

    GH & HK & CD & EB --> MET
    GH --> STK
    MET & STK --> GDN
    GDN --> DOC & SNP & CI
```

---

## 1. 실시간 집계 스냅샷

아래 표는 `garden sync`가 로컬 저장소와 로그에서 수집해 자동으로 채운 요약입니다.

<!-- AUTO:BEGIN README_LIVE_SNAPSHOT -->
> **자동 집계 스냅샷 (`2026-12-12 21:18 +0900`)** — `python3 -m garden sync` · 검증 `python3 -m garden check --strict-upstream`

| 관측 입력원 | 상태 | 핵심 실측 요약 |
| :--- | :---: | :--- |
| **워크스페이스 SSOT (`repos.tsv` · `bin/`)** | `live` | 총 **`30개` 저장소** (`~/githubs` 28 + 형제 2; 담당: `antigravity` 22 · `claude` 5 · `claude-other` 1) · `~/githubs/bin/` **`51종`** (자체 `12` · 외부 `39`) |
| **기둥 A · `git log` (`metrics`)** | `live` | `30개` 저장소 · `30d` `900건` (실질 `416` · 절차 `53.8%` · 전역 `Q_fix=9.6%`) · `3×3` 경보 `4건` · 재작업 주의 `3건` |
| **기둥 B · Claude 훅 (`~/.claude/hooks-logs`)** | `partial` | 도구 실패율 `E_tool=2.26%` · 계획 위반 `V_plan=35.00%` · 초안 승격 `P_draft=72.38%` · 물리 차단 `B_hook=측정 불가` |
| **기둥 C · eBPF 런타임 (`krayctl`)** | `not_connected` | `R_net=측정 불가` · `R_tail=측정 불가` · `R_verdict=측정 불가` (`traced=0`) |
| **중앙 아카이브 (`~/central-docs/MANIFEST.json`)** | `live` | 수집 `1,933건` (비-혼입 `1,933` · `.md 1,644`) · 프롬프트 **`5,217건`** · L4 궤적 `63세션` · 민감정보 정화 `49,419건` |
<!-- AUTO:END README_LIVE_SNAPSHOT -->

---

## 2. 코드 구조와 `garden` CLI

코드는 4개 계층과 도메인 서브패키지(FCIS: 순수 코어 · I/O 셸)로 구성됩니다. `tests/test_fitness_and_mutation.py`와 `pyproject.toml`이 의존성 경계와 코드 크기·복잡도 5대 하드 게이트(파일 `≤ 400줄`, 함수 `≤ 50줄`, 복잡도 `≤ 10`, 가로 `≤ 99자`, 순수 코어 무-I/O)를 강제합니다([설계 결정서](./2026-12-12-fcis-subpackages-and-code-size-hard-gates-decision.md)).

```text
[1계층 — 지표 계산 · FCIS · 외부 의존성 0]
  metrics/   순수 코어(models · matrix)와 읽기 전용 수집기(collectors/)로 Git 이력 ·
             Claude 훅 · eBPF · 중앙 아카이브를 집계하고 3×3 매트릭스를 계산합니다.

[2계층 — 기술 스택 분석 · 헥사고날 구조]
  stack/     도메인(domain · ports · core), 파서(parsers/), 렌더러(renderer),
             어댑터(adapters/)로 29개 저장소 의존성 Record와 CycloneDX SBOM을 생성합니다.

[3계층 — 문서 동기화 · 스키마 검사 · 게이트 감사 · 도메인 서브패키지]
  garden/
  ├── cli/        파서(parser_*) · 핸들러(cmd_*) · 동기화 I/O(io)
  ├── catalog/    워크스페이스·문서 모델(models) · 스캐너(scanner) · Git 메타(git_meta)
  ├── markdown/   10종 프론트매터 · 린터(lint_*) · 생성기(scaffold) · 저장소 검사
  ├── check/      9종 무결성 체크(models · links · integrity) · CLI 문서 검증(doc_commands)
  ├── gate_audit/ G1~G12 · E1~E8 · 코리코프 · 28종 카나리아(models · scoring · checks_* · selftest_*)
  └── reconcile/  G2-c 리컨실러 순수 상태 전이(core) · worktree/PR 실행(shell)

[4계층 — 진입점과 회귀 테스트]
  garden-cli.py · scripts/   단일 실행 CLI와 얇은 보조 래퍼(garden-sync · garden-reconcile)
  tests/                     단위 · 계약 · 회귀 · 프로퍼티 · AST 피트니스 · 변이 테스트
```

<details>
<summary><strong><code>garden</code> CLI 명령어와 커밋 규칙 (클릭해 펼치기)</strong></summary>

`./garden-cli.py`(또는 `~/.local/bin/garden`)는 외부 의존성 없이 실행하는 단일 CLI입니다. 아래 예시는 실제 `argparse` 파서와 일치하는지(`lint.doc_commands`) 자동 검증됩니다.

```sh
garden new decision my-adr --title "제목"  # 문서 생성 (decision/note/prompt/retrospective/runbook/todo/reference/tech-stack)
garden sync --dry-run --json              # 파일 수정 없이 동기화 대상 미리보기 (--update-baseline 지원)
garden check --strict-upstream --json     # 9종 무결성 검사 (단조성·AUTO·문서 형식·CLI 예시·경로·링크·대문 미러·배지·MANIFEST)
garden verify --with-linters              # 전체 검증 (2회 동기화 → 9종 검사 → 테스트 → 정적 린터)
garden verify --check-only --json         # 파일 수정 없이 검증 결과만 JSON 출력
garden diff --base snapshots/baseline.json --fail-on-regression
garden stack --enrich --sync              # 29개 저장소 기술 스택 수집 + 카탈로그·SBOM 갱신
garden gate-audit --from-snapshot snapshots/baseline.json --format markdown
garden gate-audit --self-test --format markdown
garden build-site --from-snapshot snapshots/baseline.json --out _site
garden report --format markdown           # 3대 기둥 + 중앙 아카이브 + 인계 현황 통합 리포트
garden metrics --json                     # 3×3 매트릭스와 3대 기둥 지표 JSON 출력
./scripts/garden-reconcile.py --dry-run --open-pr --json
```

**호환 명령과 오프라인 스냅샷 재생**

```sh
./garden-cli.py --help
python3 scripts/garden-sync.py --with-linters
python3 -m unittest discover -s tests -v
garden sync --update-baseline
garden check --from-snapshot snapshots/baseline.json --json
```

**자동 갱신 커밋 규칙 (`docs(sync):`)**
- `garden sync`가 갱신한 파일(`GITHUB_PROFILE_README.md`, `README.md`, `PROJECT_LIMITS_AND_IDEAS.md`, `CLAUDE_HANDOFF.md`, `todo/README.md`, `snapshots/baseline.json`)만 커밋할 때는 **`docs(sync): ...`** 접두어를 사용합니다.
- 집계 엔진이 `docs(sync):` 커밋을 기준 시각과 커밋 집계에서 제외하므로, **`sync → docs(sync): 커밋 → check`가 항상 `exit 0`으로 고정** 됩니다.

</details>

---

## 3. 문서와 기록 인덱스

<details>
<summary><strong>상시 Record · Python 패키지 · 날짜별 노트 전체 보기 (클릭해 펼치기)</strong></summary>

<!-- AUTO:BEGIN README_GARDEN_INVENTORY -->
### 상시 갱신 Record · Python 패키지 · 보조 자산

| 구분 | 경로 | 역할 / 현황 |
| :--- | :--- | :--- |
| 상시 Record | [`README.md`](./README.md) | 저장소 대문과 전체 안내 |
| 상시 Record | [`METRICS_DESIGN.md`](./METRICS_DESIGN.md) | 지표 설계 메모 (1장) — 더 나은 SW를 위한 `3×3 + C`(상수 `C` 탐색), 코리코프, DORA 취미 실험 |
| 상시 Record | [`PROJECT_LIMITS_AND_IDEAS.md`](./PROJECT_LIMITS_AND_IDEAS.md) | 30개 저장소 통합 Record (SSOT) — `3×3` 매트릭스, 실측 데이터, 할 일과 한계 |
| 상시 Record | [`GITHUB_PROFILE_README.md`](./GITHUB_PROFILE_README.md) | `github.com/coralstay` 프로필 대문 미러 원고 |
| 상시 Record | [`CLAUDE_HANDOFF.md`](./CLAUDE_HANDOFF.md) | `claude` · `claude-other` 담당 저장소 인계 현황표 |
| 상시 Record | [`TECH_STACK_CATALOG.md`](./TECH_STACK_CATALOG.md) | 29개 저장소의 런타임·라이브러리 기술 스택 Record (`PURL` · CycloneDX · 선택 이유) |
| 상시 Record | [`WORKSPACE_TREE_MAP.md`](./WORKSPACE_TREE_MAP.md) | 워크스페이스 전체 지도 통합본 (`maps/00~06` 시점 고정 합본) |
| Python 패키지 | [`metrics/`](./metrics/) | Python 표준 라이브러리 모듈 `11개` |
| Python 패키지 | [`garden/`](./garden/) | Python 표준 라이브러리 모듈 `47개` |
| Python 패키지 | [`stack/`](./stack/) | Python 표준 라이브러리 모듈 `13개` |
| Python 패키지 | [`scripts/`](./scripts/) | Python 표준 라이브러리 모듈 `2개` |
| Python 패키지 | [`tests/`](./tests/) | Python 표준 라이브러리 모듈 `11개` |
| 가드닝 할 일 큐 | [`todo/README.md`](./todo/README.md) | 총 `3건` (`open 3건` · `requirements-engineering`/`Backlog.md` 분리 운영) |
| 운영 런북 | [`runbooks/`](./runbooks/) | 총 `1건` ([`ci-operations.md`](./runbooks/ci-operations.md)) |
| 학술 근거 색인 | [`ref/README.md`](./ref/README.md) | `3×3 + C` · DORA · 에이전트 스케일링 · SE 프로세스 근거 문헌 색인 *(PDF는 `.gitignore` 격리)* |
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
| `2026-12-12` | [`2026-12-12-fcis-subpackages-and-code-size-hard-gates-decision.md`](./2026-12-12-fcis-subpackages-and-code-size-hard-gates-decision.md) | FCIS · 도메인 서브패키지 아키텍처 및 코드 크기·복잡도 5대 하드 게이트 결정 | 79 |
<!-- AUTO:END README_GARDEN_INVENTORY -->

</details>

---

## 4. 워크스페이스 전체 지도 아카이브 (`maps/00~06`)

<details>
<summary><strong>시점 고정 분할 지도 7편과 통합본 <code>WORKSPACE_TREE_MAP.md</code> 보기 (클릭해 펼치기)</strong></summary>

<!-- AUTO:BEGIN README_MAPS_TABLE -->
> **시점 고정 스냅샷 아카이브** — 아래 분할 지도 7편(합계 `6,968줄`)과 통합본 [`WORKSPACE_TREE_MAP.md`](./WORKSPACE_TREE_MAP.md)(`7,073줄`)은 실측 기준일 당시의 구조를 보존한 기록입니다. 최신 수치와 현황은 상단 자동 스냅샷과 [`PROJECT_LIMITS_AND_IDEAS.md`](./PROJECT_LIMITS_AND_IDEAS.md)에 있습니다.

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

</details>

---

## 5. 운영 규약

- **외부 경로 읽기 전용**: `~/githubs`, `~/central-docs`, `~/.claude/hooks-logs`는 읽기 전용으로만 접근하며, 격리 백업(`*.bak`)과 비공개 로컬 디렉터리(`upkeep/local/`)는 열람하지 않습니다.
- **문서 형식과 용어 통일**: 관리 문서는 10종 스키마 규칙을 따르며, 기록 문서는 **`Record`** 로 용어를 통일합니다(회귀 테스트 적용).
- **중앙 아카이브 자동 분류**: `central-docs`는 일반 `.md`를 설계 문서로, `*decision*`을 의사결정 기록으로, `*prompt*`를 프롬프트 명세로 자동 분류합니다.
- **작업 마무리 절차**: 수정 후 `garden verify --with-linters`로 동기화·링크·스키마·테스트를 확인하고, 자동 갱신 파일은 `docs(sync):` 커밋으로 반영합니다.
