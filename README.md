<div align="center">

# github-gardenning

**읽기 전용 크로스-레포 관측 · `3×3` 운영 매트릭스 · 기술 스택 Record · 결정론적 정합·회귀 게이트**

`Read-Only Observatory` · `3×3 Operating Matrix` · `Deterministic Verification` · `Zero-Dep Python 3.9+`

[![저장소](./badges/repos.svg)](./PROJECT_LIMITS_AND_IDEAS.md)
[![런타임 환경](./badges/runtime.svg)](./TECH_STACK_CATALOG.md)
[![작업 방식](./badges/languages.svg)](./runbooks/ci-operations.md)
[![추적 기록](./badges/archive.svg)](./ref/README.md)

</div>

---

> **To-do:** 가드닝 할 일 큐([`todo/README.md`](./todo/README.md)) · 30개 저장소 통합 Record([`PROJECT_LIMITS_AND_IDEAS.md`](./PROJECT_LIMITS_AND_IDEAS.md)) · 비-`antigravity` 인계서([`CLAUDE_HANDOFF.md`](./CLAUDE_HANDOFF.md))
>
> **지표 메모:** `3×3 + α`(코드 성숙도 후보) · 코리코프 `V_test` · DORA 아이디어와 열린 질문은 가벼운 1장 메모([`METRICS_DESIGN.md`](./METRICS_DESIGN.md))로 유지하고, 이 저장소는 **단어 정합 · 회귀 검증 · 결정론적 자동화**에 집중합니다.

형제 디렉터리인 `~/githubs`와 `~/central-docs`를 <strong>읽기 전용(Read-Only)</strong>으로 조망하며, 30개 저장소의 변경 흐름·기술 스택·아키텍처 사유·검증 게이트를 한곳에 정리하는 **관측·정합·기록 전용 저장소**입니다.

코드를 직접 고치는 작업장이 아니라, 외부 런타임 의존성 `0개`(Python 3.9+ 표준 라이브러리) CLI인 `garden` / `metrics` / `stack`으로 사실 데이터를 결정론적으로 수집하고, `<!-- AUTO:BEGIN ... -->` 마커 구간만 멱등 갱신해 수기 해석과 기계 사실을 깔끔하게 분리합니다.

이 공간을 `~/githubs` 바깥에 분리해 둔 이유:

- **읽기 전용 경계 고정**: 이 공간의 모든 분석과 CLI 실행은 `~/githubs`·`~/central-docs` 내부의 코드·설정·Git 상태를 단 1바이트도 수정하지 않습니다.
- **단어 정합과 회귀 검증 우선**: 거창한 로드맵을 먼저 그리기보다, 10종 마크다운 스키마·`Record` 용어 통일·CLI 문서 파싱 계약(`lint.doc_commands`)·CI 방어 게이트(`G1`~`G12`)와 28종 자가검증 카나리아로 **기존 규칙이 깨지지 않음**을 반복 검증합니다.
- **중앙 아카이브·프로필 미러 연동**: [`central-docs-collector`](https://github.com/coralstay/central-docs-collector)에 자동 수집되며, `github.com/coralstay` 대문([`GITHUB_PROFILE_README.md`](./GITHUB_PROFILE_README.md))의 `SHA-256` 미러 정합을 상시 검사합니다.

---

## 핵심 Record · 산출물 바로가기

| 영역 | 바로가기 | 다루는 내용 |
| :--- | :--- | :--- |
| **30개 저장소 통합 Record (SSOT)** | [`PROJECT_LIMITS_AND_IDEAS.md`](./PROJECT_LIMITS_AND_IDEAS.md) | `3×3` 운영 매트릭스 · `git log`/훅/`eBPF` 실측 스냅샷 · 횡단·종단 할 일과 한계 |
| **지표 설계 메모 (1장)** | [`METRICS_DESIGN.md`](./METRICS_DESIGN.md) | `3×3 + α`(코드 성숙도 후보) · 코리코프 `V_test` · DORA 아이디어 및 열린 질문 6선 메모 |
| **기술 스택 카탈로그 Record** | [`TECH_STACK_CATALOG.md`](./TECH_STACK_CATALOG.md) · [`deps-sbom.json`](./snapshots/deps-sbom.json) | 29개 저장소 런타임·라이브러리 `PURL` 수집 + `catalog/tech-stack/` 선택 이유 + CycloneDX `1.6` SBOM |
| **GitHub 프로필 대문 미러** | [`GITHUB_PROFILE_README.md`](./GITHUB_PROFILE_README.md) · [`badges/`](./badges/) | `coralstay/coralstay` 대문 원고 (`SHA-256` 자동 일치 검증) 및 정적 SVG 배지 4종 |
| **에이전트 인계 · 할 일 큐** | [`CLAUDE_HANDOFF.md`](./CLAUDE_HANDOFF.md) · [`todo/README.md`](./todo/README.md) | `owner: claude` / `claude-other` 인계 현황과 가드닝 경량 큐(`TODO-001`~`003`) |
| **학술 · 표준 · 게이트 기준서** | [`ref/README.md`](./ref/README.md) · [`CI_CD_GATE_REFERENCE.md`](./ref/CI_CD_GATE_REFERENCE.md) · [`PEP_REFERENCE.md`](./ref/PEP_REFERENCE.md) | `3×3`/DORA 논문 6종 색인 · CI/CD `G1`~`G12` / `E1`~`E8` 출처 · Python PEP 14종 규칙 |
| **운영 런북 · 시각화** | [`runbooks/ci-operations.md`](./runbooks/ci-operations.md) · [`trace_dashboard.html`](./trace_dashboard.html) | CI/Pages/게이트 감사 운영 절차 및 `eBPF` 7-Layer 인터랙티브 대시보드 |

---

## 전체 동작 흐름 (Read-Only 입력 ➔ 결정론적 엔진 ➔ 정본·게이트 발행)

```mermaid
flowchart LR
    subgraph IN["1. Read-Only 외부 입력원"]
        GH["~/githubs (28개 저장소)<br/>git log · repos.tsv · tools.tsv · .github-profile"]
        HK["~/.claude/hooks-logs<br/>도구 실패 · 계획 위반 · 초안 승격"]
        CD["~/central-docs/MANIFEST.json<br/>수집 파일 · 프롬프트 · L4 궤적"]
        EB["선택적 eBPF 스냅샷<br/>krayctl JSON 요약"]
    end

    subgraph ENG["2. 무의존성 Python 3.9+ 엔진"]
        MET["metrics/<br/>기둥 A·B·C 수집 + 3×3 단조 분류"]
        STK["stack/<br/>헥사고날 10종 파서 + L2 카드 조인 + SBOM"]
        GDN["garden/<br/>AUTO 동기화 · 10종 스키마 · 9종 check · G1~G12 감사"]
    end

    subgraph OUT["3. 자동 정본 · 회귀 게이트 · 정적 발행"]
        DOC["상시 정본 5파일<br/>README · PROJECT_LIMITS · CLAUDE_HANDOFF · todo · TECH_STACK"]
        SNP["snapshots/baseline.json<br/>오프라인 재현 · diff 추세 비교"]
        CI["GitHub Actions + Pages<br/>3.9/3.14 fast/deep-gate · 28종 카나리아 · 정적 대시보드"]
    end

    GH & HK & CD & EB --> MET
    GH --> STK
    MET & STK --> GDN
    GDN --> DOC & SNP & CI
```

---

## 1. 실시간 자동 집계 스냅샷

<!-- AUTO:BEGIN README_LIVE_SNAPSHOT -->
> **자동 집계 스냅샷 (`2026-12-12 19:14 +0900`)** — `python3 -m garden sync` · 검증 `python3 -m garden check --strict-upstream`

| 관측 입력원 | 상태 | 핵심 실측 요약 |
| :--- | :---: | :--- |
| **워크스페이스 SSOT (`repos.tsv` · `bin/`)** | `live` | 총 **`30개` 저장소** (`~/githubs` 28 + 형제 2; 담당: `antigravity` 22 · `claude` 5 · `claude-other` 1) · `~/githubs/bin/` **`51종`** (자체 `12` · 외부 `39`) |
| **기둥 A · `git log` (`metrics`)** | `live` | `30개` 저장소 · `30d` `959건` (실질 `436` · 절차 `54.5%` · 전역 `Q_fix=9.2%`) · `3×3` 경보 `4건` · 재작업 주의 `1건` |
| **기둥 B · Claude 훅 (`~/.claude/hooks-logs`)** | `partial` | 도구 실패율 `E_tool=2.26%` · 계획 위반 `V_plan=35.00%` · 초안 승격 `P_draft=72.38%` · 물리 차단 `B_hook=측정 불가` |
| **기둥 C · eBPF 런타임 (`krayctl`)** | `not_connected` | `R_net=측정 불가` · `R_tail=측정 불가` · `R_verdict=측정 불가` (`traced=0`) |
| **중앙 아카이브 (`~/central-docs/MANIFEST.json`)** | `live` | 수집 `1,933건` (비-혼입 `1,933` · `.md 1,644`) · 프롬프트 **`5,217건`** · L4 궤적 `63세션` · 민감정보 정화 `49,419건` |
<!-- AUTO:END README_LIVE_SNAPSHOT -->

---

## 2. 패키지 · 모듈 아키텍처 및 `garden` CLI

> `tests/test_fitness_and_mutation.py`의 `G1` AST 피트니스 함수가 **단방향 의존성(`metrics/`는 상위 계층 import 금지, `stack/` 내부 코어는 어댑터 import 금지)** 과 **순수 코어 무-I/O 격리**를 매 커밋 강제합니다.

```text
[1계층 — 독립 관측 코어 · 외부 패키지 의존성 0]
  metrics/
  ├── models.py · matrix.py              # 순수 코어 (I/O 0) — 3×3 단조 분류 · 불변 데이터 모델
  ├── collectors/                        # Read-Only 수집기 (git · Claude hooks · eBPF · central-docs)
  └── renderer.py · cli.py               # Markdown/JSON 렌더러 및 standalone CLI

[2계층 — 헥사고날 기술 스택 카탈로그]
  stack/
  ├── domain.py · ports.py · core.py     # 순수 코어 (I/O 0) — PURL 정규화 · L1/L2/L3 조인
  ├── parsers.py · renderer.py           # 10종 선언 파일 파서 · Markdown/JSON/CycloneDX 1.6 렌더러
  └── adapters.py                        # git ls-files 스캐너 · L2 카드 로더 · 선택적 deps.dev 캐시

[3계층 — 통합 오케스트레이션 · 스키마 · 게이트 감사]
  garden/
  ├── cli.py · cli_parser.py · cli_io.py # 10종 서브커맨드 파서 · 원자적 쓰기 · GardenBundle 동기화
  ├── catalog.py · markers.py · badges.py# 워크스페이스 SSOT 수집 · AUTO 마커 패치 · SVG 배지
  ├── markdown_schema.py · markdown_lint.py · markdown_scaffold.py
  │                                      # 10종 마크다운 스키마 · GFM/수식/CJK 린터 · garden new 생성기
  ├── checker.py · doc_commands.py · diff.py · pages.py · verifier.py
  │                                      # 9종 무결성 check · 실행 문서 검증 · 스냅샷 diff · Pages 빌드
  └── gate_audit.py · gate_audit_core.py · gate_audit_checks.py · gate_audit_telemetry.py · gate_audit_selftest.py
                                         # G1~G12 방어 태세 · E1~E8 누출 · 코리코프 V_test · 28종 카나리아

[4계층 — 진입점 래퍼 · 회귀 검증 스위트]
  garden-cli.py · scripts/               # 단일 실행 CLI · garden-sync 래퍼 · G2-c 조용한 PR 리컨실러
  tests/                                 # 단위 · 계약 · 회귀 · 프로퍼티 · G1 AST 피트니스 · G5 변이 테스트
```

<details>
<summary><strong>빠른 <code>garden</code> CLI 명령어 모음 · 고정점 커밋 규약 (클릭해 펼치기)</strong></summary>

`./garden-cli.py` (또는 `~/.local/bin/garden`)는 POSIX · GNU · `NO_COLOR` · `cli-audit --strict` 계약을 만족하는 단일 CLI입니다. 아래 블록의 모든 명령은 `lint.doc_commands`가 실제 `argparse` 파서로 자동 검증합니다.

```sh
garden new decision my-adr --title "제목"  # 10종 스키마 생성 (decision/note/prompt/retrospective/runbook/todo/reference/tech-stack)
garden sync --dry-run --json              # 파일 수정 없이 미러·배지·AUTO 갱신 미리보기 (--update-baseline 지원)
garden check --strict-upstream --json     # 9종 무결성 판정: 단조성·AUTO·10종 스키마·문서 CLI·경로·링크·미러·배지·MANIFEST
garden verify --with-linters              # 5단계: 2회 멱등 sync → 로컬/UTC check(9종) → 테스트 → ruff/source-header/cli-audit
garden verify --check-only --json         # 파일 수정 없이 검증만 실행 후 순수 JSON 출력
garden diff --base snapshots/baseline.json --fail-on-regression
garden stack --enrich --sync              # 29개 저장소(github-gardenning 포함) 런타임·라이브러리 수집 + SBOM·카탈로그 갱신
garden gate-audit --from-snapshot snapshots/baseline.json --format markdown
garden gate-audit --self-test --format markdown
garden build-site --from-snapshot snapshots/baseline.json --out _site
garden report --format markdown           # 3대 기둥 + 중앙 아카이브 + 핸드오프 통합 관측 리포트
garden metrics --json                     # 3×3 매트릭스 + 3대 기둥 단독 JSON 출력
./scripts/garden-reconcile.py --dry-run --open-pr --json
```

**호환 래퍼 · 오프라인 스냅샷 재생**

```sh
./garden-cli.py --help
python3 scripts/garden-sync.py --with-linters
python3 -m unittest discover -s tests -v
garden sync --update-baseline
garden check --from-snapshot snapshots/baseline.json --json
```

**고정점 커밋 규약 (`docs(sync):`)**
- `garden sync`로 갱신된 문서(`GITHUB_PROFILE_README.md`, `README.md`, `PROJECT_LIMITS_AND_IDEAS.md`, `CLAUDE_HANDOFF.md`, `todo/README.md`, `snapshots/baseline.json`)만 커밋할 때는 접두어 **`docs(sync): ...`** 를 사용합니다.
- `metrics`/`garden`은 `docs(sync):` 커밋을 기준 시각(`as_of`)과 커밋 집계에서 제외하므로 **`sync → docs(sync): 커밋 → check`가 항상 고정점(`exit 0`)** 을 유지합니다.

</details>

---

## 3. 기록 및 산출물 전체 인덱스

<details>
<summary><strong>상시 정본 · Python 패키지 · 날짜별 아키텍처/ADR 노트 전체 보기 (클릭해 펼치기)</strong></summary>

<!-- AUTO:BEGIN README_GARDEN_INVENTORY -->
### 상시 갱신 정본 · 프로그래머블 패키지 · 보조 자산

| 구분 | 경로 | 역할 / 현황 |
| :--- | :--- | :--- |
| 상시 정본 | [`README.md`](./README.md) | 운영 헌장 · 대문형 통합 인덱스 · 자동 동기화 게이트 안내 |
| 상시 정본 | [`METRICS_DESIGN.md`](./METRICS_DESIGN.md) | 지표 설계 메모 (1장) — `3×3 + α`(코드 성숙도 후보) · 코리코프 · DORA · SPACE 아이디어 및 열린 질문 |
| 상시 정본 | [`PROJECT_LIMITS_AND_IDEAS.md`](./PROJECT_LIMITS_AND_IDEAS.md) | 30개 저장소 통합 할 일 · 아키텍처 분기점 · 3×3 매트릭스 · 실측 Record (SSOT) |
| 상시 정본 | [`GITHUB_PROFILE_README.md`](./GITHUB_PROFILE_README.md) | `github.com/coralstay` 프로필 대문 미러 원고 |
| 상시 정본 | [`CLAUDE_HANDOFF.md`](./CLAUDE_HANDOFF.md) | `owner: claude` / `claude-other` 저장소 인계서 및 커밋 기준 상태 표 |
| 상시 정본 | [`TECH_STACK_CATALOG.md`](./TECH_STACK_CATALOG.md) | 워크스페이스 · `github-gardenning` 런타임·라이브러리 통합 카탈로그 Record (`PURL` · CycloneDX · 선택 이유) |
| 상시 정본 | [`WORKSPACE_TREE_MAP.md`](./WORKSPACE_TREE_MAP.md) | `maps/00~06` 단일 통합 지도 (시점 고정 스냅샷 합본) |
| Python 패키지 | [`metrics/`](./metrics/) | Python 표준 라이브러리 모듈 `11개` |
| Python 패키지 | [`garden/`](./garden/) | Python 표준 라이브러리 모듈 `21개` |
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

</details>

---

## 4. 워크스페이스 전체 지도 스냅샷 아카이브 (`maps/00~06`)

<details>
<summary><strong>시점 고정 분할 맵 7편 + 통합본 <code>WORKSPACE_TREE_MAP.md</code> 보기 (클릭해 펼치기)</strong></summary>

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

</details>

---

## 5. 운영 규약 · 디렉터리 구조 (`~/github-gardenning`)

| 규약 | 내용 |
| :--- | :--- |
| **주변 경로 접근 경계** | `~/githubs` · `~/central-docs` · `~/.claude/hooks-logs`는 항상 **Read-Only** (`*.bak` 및 `upkeep/local/` 열람 금지) |
| **10종 마크다운 · 용어 정합** | `garden new` 8종 + `living` + `snapshot` 스키마 강제, 실시간 문서 표준 용어는 **`Record`** 단일화 (용어 회귀 테스트 적용) |
| **`central-docs` 자동 수집** | 일반 `.md` → `design/workspace-doc`, `*decision*` → `decision`, `*prompt*` → `prompt/prompt-spec` 자동 분류 |
| **세션 시작 · 마무리** | 시작 시 [`README.md`](./README.md)·[`PROJECT_LIMITS_AND_IDEAS.md`](./PROJECT_LIMITS_AND_IDEAS.md)·[`todo/README.md`](./todo/README.md) 확인 → 수정 후 `garden verify --with-linters` 통과 및 `docs(sync):` 커밋 확정 |

```text
~/github-gardenning/
├── README.md · METRICS_DESIGN.md · PROJECT_LIMITS_AND_IDEAS.md  # 대문 인덱스 · 지표 메모 · 30개 저장소 통합 Record
├── GITHUB_PROFILE_README.md · CLAUDE_HANDOFF.md · TECH_STACK_CATALOG.md  # 프로필 미러 · 인계서 · 기술 스택 Record
├── garden-cli.py · garden/ · metrics/ · stack/ · scripts/       # 무의존성 Python 3.9+ CLI 및 계층 패키지
├── tests/                                                       # 단위 · 계약 · 회귀 · 프로퍼티 · AST 피트니스 · 변이 테스트
├── todo/ · runbooks/ · catalog/tech-stack/ · ref/               # 경량 할 일 큐 · 런북 · L2 스택 카드 · 논문/표준 색인
├── snapshots/ · badges/ · .github/                              # 오프라인 기준 스냅샷/SBOM · SVG 배지 · CI/Pages/보안 워크플로
└── maps/ · prompt-methods/ · WORKSPACE_TREE_MAP.md · trace_dashboard.html  # 시점 고정 아카이브 및 시각화
```
