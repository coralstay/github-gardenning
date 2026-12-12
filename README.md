<div align="center">

# github-gardenning

**30개 저장소를 바깥에서 읽기만 하며 기록하고 검증하는 관측 저장소**

`Read-Only Observatory` · `3×3 Operating Matrix` · `Tech Stack Record` · `Regression Guard`

[![저장소](./badges/repos.svg)](./PROJECT_LIMITS_AND_IDEAS.md)
[![런타임 환경](./badges/runtime.svg)](./TECH_STACK_CATALOG.md)
[![작업 방식](./badges/languages.svg)](./runbooks/ci-operations.md)
[![추적 기록](./badges/archive.svg)](./ref/README.md)

</div>

---

> **지금 집중하는 일:** 거창한 새 로드맵을 넓히기보다 **문서 용어(`Record`) 정합 · 회귀 검증 · 코드 정리**에 집중하고 있습니다 ([할 일 큐](./todo/README.md) · [30개 저장소 통합 Record](./PROJECT_LIMITS_AND_IDEAS.md) · [에이전트 인계서](./CLAUDE_HANDOFF.md)).
>
> **지표 설계 메모:** `3×3 + C` 매트릭스(미정 상수 `C`를 무엇으로 둘지 찾는 실험), 코리코프 `V_test`, DORA 등 다양한 지표 아이디어와 아직 답을 모르는 질문들은 1장짜리 메모([`METRICS_DESIGN.md`](./METRICS_DESIGN.md))로 가볍게 남겨 두고 있습니다.

이 저장소는 형제 폴더인 `~/githubs`(30개 저장소)와 `~/central-docs`를 **바깥에서 읽기만 하며** 전체 변경 흐름, 기술 스택, 설계 기록을 한곳에 모아 두는 관측실입니다.

코드를 직접 고치는 작업장은 아닙니다. 외부 라이브러리 없이 Python 3.9+ 표준 라이브러리만으로 만든 `garden` CLI가 로컬 저장소의 사실 데이터를 읽어 와 문서 안의 자동 구역(`AUTO` 마커)만 채워 넣습니다. 덕분에 **사람이 적은 생각과 판단**은 그대로 두고, **도구가 집계하는 숫자와 목록**만 몇 번을 돌려도 같은 결과가 나오도록 깔끔하게 갱신합니다.

이 공간을 `~/githubs` 바깥에 따로 분리해 둔 이유:

- **다른 저장소를 절대 건드리지 않기 위해**: 여기서 어떤 분석이나 검증 명령을 돌려도 `~/githubs`와 `~/central-docs` 안의 코드·설정·Git 이력은 단 1바이트도 바뀌지 않습니다.
- **새 계획보다 기존 규칙과 용어가 깨지지 않는지부터 지키기 위해**: 문서 형식(10종), `Record` 용어 통일, 문서 속 CLI 예시의 실제 동작 여부, CI 방어 게이트가 제대로 살아 있는지 매번 자동으로 다시 확인합니다.
- **GitHub 대문과 기록이 늘 같은 사실을 가리키게 하기 위해**: [`github.com/coralstay` 프로필 대문](./GITHUB_PROFILE_README.md)과 중앙 아카이브([`central-docs-collector`](https://github.com/coralstay/central-docs-collector))가 서로 어긋나지 않는지 상시 맞춰 둡니다.

---

## 무엇을 찾으시나요? (핵심 Record 바로가기)

| 보고 싶은 내용 | 바로가기 | 다루는 내용 |
| :--- | :--- | :--- |
| **30개 저장소 전체 현황과 할 일** | [`PROJECT_LIMITS_AND_IDEAS.md`](./PROJECT_LIMITS_AND_IDEAS.md) | `3×3` 운영 매트릭스, 실측 지표, 저장소별 한계와 할 일을 모은 핵심 Record |
| **지표 설계 아이디어와 열린 질문** | [`METRICS_DESIGN.md`](./METRICS_DESIGN.md) | `3×3 + C`(미정 상수 `C` 탐색), 코리코프 `V_test`, DORA 등 다양한 지표 실험 메모 |
| **어떤 언어·라이브러리를 쓰는지** | [`TECH_STACK_CATALOG.md`](./TECH_STACK_CATALOG.md) · [`deps-sbom.json`](./snapshots/deps-sbom.json) | 29개 저장소의 런타임·의존성 Record와 기술 선택 이유, CycloneDX SBOM |
| **GitHub 프로필 대문과 배지** | [`GITHUB_PROFILE_README.md`](./GITHUB_PROFILE_README.md) · [`badges/`](./badges/) | `coralstay/coralstay` 대문 원고(자동 미러 일치 검증)와 정적 SVG 배지 4종 |
| **다른 에이전트 인계와 할 일 큐** | [`CLAUDE_HANDOFF.md`](./CLAUDE_HANDOFF.md) · [`todo/README.md`](./todo/README.md) | `claude` 담당 저장소 인계 현황과 가드닝 자체 할 일 목록 |
| **논문 · CI 게이트 · Python 기준서** | [`ref/README.md`](./ref/README.md) · [`AGENT_SE_PROCESS_REFERENCE.md`](./ref/AGENT_SE_PROCESS_REFERENCE.md) · [`CI_CD_GATE_REFERENCE.md`](./ref/CI_CD_GATE_REFERENCE.md) · [`PEP_REFERENCE.md`](./ref/PEP_REFERENCE.md) | 지표·에이전트 스케일링·ACM/SE 프로세스 논문 10종 색인, CI/CD 게이트 출처, PEP 14종 |
| **CI 운영 절차와 커널 대시보드** | [`runbooks/ci-operations.md`](./runbooks/ci-operations.md) · [`trace_dashboard.html`](./trace_dashboard.html) | 워크플로·Pages 운영 런북과 `eBPF` 7-Layer 인터랙티브 시각화 |

---

## 전체 동작 흐름 (어디서 읽어 와 무엇을 만드는가)

> 외부 저장소와 로그는 **읽기만** 하고, 무의존성 Python 도구가 이를 집계·검증해 문서와 기준선을 업데이트합니다.

```mermaid
flowchart TD
    subgraph IN["1. 바깥에서 읽기만 하는 입력원 (Read-Only)"]
        GH["~/githubs (28개 저장소)<br/>Git 이력 · 저장소/도구 목록 · 프로필 대문"]
        HK["~/.claude/hooks-logs<br/>에이전트 도구 실패 · 계획 위반 · 초안 승격 로그"]
        CD["~/central-docs/MANIFEST.json<br/>수집 문서 · 프롬프트 · 실행 궤적 통계"]
        EB["eBPF 런타임 스냅샷 (선택)<br/>krayctl JSON 요약"]
    end

    subgraph ENG["2. Python 3.9+ 표준 라이브러리 엔진 (외부 의존성 0)"]
        MET["metrics/<br/>기둥 A·B·C 집계 + 3×3 운영 매트릭스 분류"]
        STK["stack/<br/>10종 의존성 파일 파싱 + 기술 선택 이유 결합 + SBOM"]
        GDN["garden/<br/>AUTO 구역 갱신 · 10종 문서 검사 · 9종 정합 체크 · 게이트 감사"]
    end

    subgraph OUT["3. 갱신되는 Record · 기준선 · 회귀 검증"]
        DOC["상시 Record 문서<br/>README · PROJECT_LIMITS · CLAUDE_HANDOFF · todo · TECH_STACK"]
        SNP["오프라인 기준 스냅샷<br/>snapshots/baseline.json (이전 시점과 변화 비교)"]
        CI["CI · 회귀 방어선<br/>Python 3.9/3.14 게이트 · 28종 카나리아 자가검증 · Pages 대시보드"]
    end

    GH & HK & CD & EB --> MET
    GH --> STK
    MET & STK --> GDN
    GDN --> DOC & SNP & CI
```

---

## 1. 지금 측정된 워크스페이스 현황

아래 표는 `garden sync`가 로컬 저장소와 로그에서 읽어 와 자동으로 채워 둔 최신 요약입니다.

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

## 2. 코드 구조와 `garden` CLI

코드는 아래 4개 계층으로 나뉘어 있으며, 하위 계층이 상위 계층을 거꾸로 참조하지 못하도록 자동 테스트(`tests/test_fitness_and_mutation.py`)가 매 커밋마다 구조 경계를 지킵니다.

```text
[1계층 — 지표 계산 · 외부 패키지 의존성 0]
  metrics/   Git 이력 · Claude 훅 · eBPF · 중앙 아카이브를 읽기 전용으로 집계하고
             3×3 운영 매트릭스를 계산합니다. (순수 코어는 파일·네트워크 I/O 없음)

[2계층 — 기술 스택 분석 · 헥사고날 구조]
  stack/     29개 저장소의 의존성 선언 파일(10종)을 파싱하고, 사람이 적은 선택 이유(L2 카드)를
             결합해 카탈로그 Record와 CycloneDX SBOM을 만듭니다.

[3계층 — 문서 동기화 · 스키마 검사 · 게이트 감사]
  garden/    CLI 명령(cli · cli_parser · cli_io), AUTO 구역 동기화(markers · badges),
             10종 문서 검사(markdown_schema · markdown_lint · markdown_scaffold),
             9종 무결성 체크(checker · doc_commands · diff · pages),
             방어 게이트 감사와 28종 자가검증(gate_audit*)을 담당합니다.

[4계층 — 실행 진입점과 회귀 테스트]
  garden-cli.py · scripts/   터미널에서 바로 쓰는 단일 CLI와 보조 동기화·PR 정리 스크립트
  tests/                     단위 · 계약 · 회귀 · 프로퍼티 · 구조 경계(AST) · 변이 테스트
```

<details>
<summary><strong>자주 쓰는 <code>garden</code> CLI 명령어와 커밋 규칙 (클릭해 펼치기)</strong></summary>

`./garden-cli.py`(또는 `~/.local/bin/garden`)는 외부 의존성 없이 바로 실행할 수 있는 단일 CLI입니다. 아래 예시는 모두 실제 `argparse` 파서와 맞는지(`lint.doc_commands`) 자동으로 검증됩니다.

```sh
garden new decision my-adr --title "제목"  # 새 문서 생성 (decision/note/prompt/retrospective/runbook/todo/reference/tech-stack)
garden sync --dry-run --json              # 파일은 건드리지 않고 동기화될 내용 미리보기 (--update-baseline 지원)
garden check --strict-upstream --json     # 9종 무결성 검사 (단조성·AUTO·문서 형식·CLI 예시·경로·링크·대문 미러·배지·MANIFEST)
garden verify --with-linters              # 한 번에 끝내는 전체 검증 (2회 동기화 → 9종 검사 → 테스트 → 정적 린터)
garden verify --check-only --json         # 파일 수정 없이 검증 결과만 JSON으로 확인
garden diff --base snapshots/baseline.json --fail-on-regression
garden stack --enrich --sync              # 29개 저장소 기술 스택 수집 + 카탈로그·SBOM 갱신
garden gate-audit --from-snapshot snapshots/baseline.json --format markdown
garden gate-audit --self-test --format markdown
garden build-site --from-snapshot snapshots/baseline.json --out _site
garden report --format markdown           # 3대 기둥 + 중앙 아카이브 + 인계 현황 통합 리포트
garden metrics --json                     # 3×3 매트릭스와 3대 기둥 지표만 JSON으로 출력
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
- `garden sync`가 바꾼 파일(`GITHUB_PROFILE_README.md`, `README.md`, `PROJECT_LIMITS_AND_IDEAS.md`, `CLAUDE_HANDOFF.md`, `todo/README.md`, `snapshots/baseline.json`)만 따로 커밋할 때는 **`docs(sync): ...`** 접두어를 씁니다.
- 집계 엔진이 `docs(sync):` 커밋을 기준 시각과 커밋 수에서 자동으로 빼 주기 때문에, **`sync → docs(sync): 커밋 → check`를 돌려도 숫자가 흔들리지 않고 항상 통과(`exit 0`)** 합니다.

</details>

---

## 3. 전체 문서와 날짜별 기록 인덱스

<details>
<summary><strong>상시 Record · Python 패키지 · 날짜별 아키텍처/회고 노트 전체 보기 (클릭해 펼치기)</strong></summary>

<!-- AUTO:BEGIN README_GARDEN_INVENTORY -->
### 상시 갱신 Record · Python 패키지 · 보조 자산

| 구분 | 경로 | 역할 / 현황 |
| :--- | :--- | :--- |
| 상시 Record | [`README.md`](./README.md) | 이 저장소의 대문이자 전체 안내서 |
| 상시 Record | [`METRICS_DESIGN.md`](./METRICS_DESIGN.md) | 지표 설계 메모 (1장) — `3×3 + C`(미정 상수 C 탐색), 코리코프, DORA 아이디어와 열린 질문 |
| 상시 Record | [`PROJECT_LIMITS_AND_IDEAS.md`](./PROJECT_LIMITS_AND_IDEAS.md) | 30개 저장소 통합 Record (SSOT) — `3×3` 매트릭스, 실측 데이터, 할 일과 한계 |
| 상시 Record | [`GITHUB_PROFILE_README.md`](./GITHUB_PROFILE_README.md) | `github.com/coralstay` 프로필 대문 미러 원고 |
| 상시 Record | [`CLAUDE_HANDOFF.md`](./CLAUDE_HANDOFF.md) | `claude` · `claude-other` 담당 저장소 인계 현황표 |
| 상시 Record | [`TECH_STACK_CATALOG.md`](./TECH_STACK_CATALOG.md) | 29개 저장소의 런타임·라이브러리 기술 스택 Record (`PURL` · CycloneDX · 선택 이유) |
| 상시 Record | [`WORKSPACE_TREE_MAP.md`](./WORKSPACE_TREE_MAP.md) | 워크스페이스 전체 지도 통합본 (`maps/00~06` 시점 고정 합본) |
| Python 패키지 | [`metrics/`](./metrics/) | Python 표준 라이브러리 모듈 `11개` |
| Python 패키지 | [`garden/`](./garden/) | Python 표준 라이브러리 모듈 `21개` |
| Python 패키지 | [`stack/`](./stack/) | Python 표준 라이브러리 모듈 `7개` |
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
<!-- AUTO:END README_GARDEN_INVENTORY -->

</details>

---

## 4. 워크스페이스 전체 지도 아카이브 (`maps/00~06`)

<details>
<summary><strong>시점 고정 분할 지도 7편과 통합본 <code>WORKSPACE_TREE_MAP.md</code> 보기 (클릭해 펼치기)</strong></summary>

<!-- AUTO:BEGIN README_MAPS_TABLE -->
> **시점 고정 스냅샷 아카이브** — 아래 분할 지도 7편(합계 `6,968줄`)과 통합본 [`WORKSPACE_TREE_MAP.md`](./WORKSPACE_TREE_MAP.md)(`7,073줄`)은 실측 기준일 당시의 구조를 그대로 보존한 기록입니다. 최신 수치와 현황은 위의 자동 스냅샷과 [`PROJECT_LIMITS_AND_IDEAS.md`](./PROJECT_LIMITS_AND_IDEAS.md)에서 확인하세요.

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

## 5. 이 저장소에서 지키는 약속

- **바깥 폴더는 읽기만 합니다**: `~/githubs`, `~/central-docs`, `~/.claude/hooks-logs`는 항상 읽기 전용으로 다루며, 격리 백업(`*.bak`)과 비공개 로컬 폴더(`upkeep/local/`)는 열람하지 않습니다.
- **문서 형식과 용어를 하나로 맞춥니다**: 모든 관리 문서는 10종 스키마 규칙을 따르며, 기록 문서를 가리키는 용어는 **`Record`** 로 통일합니다(회귀 테스트로 자동 감시).
- **중앙 아카이브와 자연스럽게 이어집니다**: `central-docs`가 일반 `.md`는 설계 문서로, `*decision*`은 의사결정 기록으로, `*prompt*`는 프롬프트 명세로 자동 분류해 보관합니다.
- **마무리는 검증 한 번으로 끝냅니다**: 문서를 고친 뒤에는 `garden verify --with-linters`로 동기화·링크·스키마·테스트를 한 번에 확인하고, 자동 갱신분은 `docs(sync):` 커밋으로 깔끔하게 남깁니다.
