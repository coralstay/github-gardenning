---
doc_type: decision
title: CI/CD 아키텍처·마크다운 9종 포맷 강제·AI 에이전트 가드레일 설계 결정
status: accepted
created_date: '2026-12-12'
updated_date: '2026-12-12'
target_repos: [github-gardenning]
---

# CI/CD 아키텍처 · 마크다운 9종 포맷 강제 · AI 에이전트 가드레일 설계 결정

- **작성일**: `2026-12-12` · **상태**: `accepted` · **대상**: `github-gardenning`
- **관련 산출물**: [`.github/workflows/ci.yml`](./.github/workflows/ci.yml) · [`.github/workflows/pages.yml`](./.github/workflows/pages.yml) · [`.github/dependabot.yml`](./.github/dependabot.yml) · [`runbooks/ci-operations.md`](./runbooks/ci-operations.md) · [`garden/markdown_schema.py`](./garden/markdown_schema.py) · [`garden/pages.py`](./garden/pages.py) · [`scripts/garden-reconcile.py`](./scripts/garden-reconcile.py)

## 1. 왜 필요한가 (Why · 문제와 배경)

1. **하이브리드 저장소의 검증 공백**: `github-gardenning`은 로컬 실데이터(`~/githubs` · `~/central-docs` · `~/.claude`) 수집 CLI이면서 동시에 GitHub에 공개되는 코드·스냅샷·배지·운영 기록 저장소다. 로컬 검증만 두면 "내 Mac 환경 의존 결함"과 에이전트의 검증 누락 푸시를 막을 수 없고, 반대로 클라우드 단독 CI나 공개 레포 Self-Hosted Runner는 실데이터 접근 불가·보안 경계 붕괴 문제를 낳는다(《SRE를 위한 시스템 설계와 구축》 `#109`).
2. **마크다운 형식 파편화**: 기존 문서들이 YAML 프론트매터 유무·필수 섹션·헤딩 계층이 제각각이어서, 여러 AI 코딩 에이전트 세션이 임의 포맷으로 문서를 만들며 드리프트가 누적되는 구조적 구멍이 있었다(《Docs for Developers》 `#213`, `GM-06` Aliabadi 2026 문서 드리프트 최다 `48/118`).
3. **AI 코딩 에이전트 시대의 품질 역설**: 코드 생성 속도가 폭증할 때 결정론적 검증·정적 타입(`mypy`)·테스트 약화(Reward Hacking) 차단·실패 로그 기계 소비(Self-Annealing)가 없으면 `Change Failure Rate`와 `Rework Rate`가 오히려 악화된다(DORA 2024 `GM-05`, `ISTQB CT-AI v2.0`).
4. **알림 피로(Alert Fatigue)와 SSH 서명 정책**: 무인 GitOps 봇이 `main`에 직접 커밋하면 `ai-antigravity` SSH 서명 정책과 충돌하고, 단순 주기 알림은 알림 피로를 유발한다(《실전 관찰 가능성 엔지니어링》 `#110`, 《프로메테우스》 `#112`).

## 2. 어떻게 동작하는가 (How · 8개 축 확정 청사진)

### 2.1 실행 플랫폼(`P3`) 및 CD/GitOps(`G2-a · G2-b · G2-c`)

```mermaid
flowchart LR
    subgraph Local["로컬 Mac (Inner · Pre-Push · G2-c)"]
        L1["garden new <type> <slug>\n표준 마크다운 생성"]
        L2["garden verify --with-linters\n2회 멱등 sync · TZ · unittest · 린트"]
        L3["scripts/garden-reconcile.py\n엣지 트리거 감지 · 조용한 단일 PR"]
    end

    subgraph Remote["GitHub Actions (Outer · G2-a · Dependabot)"]
        R1["static-and-security\nruff · mypy · vulture · gitleaks · 에이전트 가드레일"]
        R2["fast-gate (.tool-versions + 3.9)\n오프라인 재생 · 마크다운 9종 · TZ diff · 단위/계약"]
        R3["deep-gate (.tool-versions + 3.9)\n프로퍼티 불변식 · 다중 커밋 회귀"]
        R4["pages.yml (G2-a)\n_site 정적 대시보드 무커밋 배포"]
    end

    L1 --> L2 --> R1
    L2 --> R2
    L2 --> R3
    R2 --> R4
    L3 -. "chore/garden-sync 단일 PR" .-> R1
```

| 결정 축 | 확정안 | 핵심 동작 원리 |
| :--- | :--- | :--- |
| **1~2. 플랫폼 (`P3`)** | 로컬 + GitHub Actions 하이브리드 | 실데이터 수집·동기화·`source-header`/`cli-audit`는 로컬 전담; 클린 Linux 재현·정적/보안·오프라인 게이트·Pages CD는 GitHub Actions 전담 |
| **3. CD · GitOps (`G2`)** | `G2-a` Pages + `G2-b` 현행 미러 + `G2-c` 조용한 단일 PR | `G2-a`: `pages.yml`이 커밋 없이 `_site`(3×3·지표·배지·`trace_dashboard.html`) 배포.<br>`G2-b`: `~/githubs/.github-profile/README.md` → `GITHUB_PROFILE_README.md` 단방향 `SHA-256` 미러 유지.<br>`G2-c`: `scripts/garden-reconcile.py`가 격리 `git worktree`에서 단일 브랜치(`chore/garden-sync`) 서명 커밋 후 PR 1건만 생성/갱신(`main` 직접 푸시 금지). |
| **4. 마크다운 9종 강제** | `garden new` 생성 + `lint.markdown_schema` 검증 (`L1` 컷오프) | `decision`·`note`·`prompt`·`retrospective`·`runbook`(`runbooks/`)·`todo`·`reference`·`living`·`snapshot` 9종 스키마를 로컬·CI 동일 엔진으로 강제; 과거 노트 6편(`2026-10-30`~`2026-12-10`)은 `L1` 보존. |
| **5. CI 피처 (`F1~F7`)** | `ruff` + `mypy` + `vulture` + `gitleaks` + SHA 핀 + `Dependabot` + Fast/Deep 병렬 | Action은 40자리 커밋 SHA 고정 + 주간 Dependabot PR; `main` 직접 push 허용 + CI 감시; `.tool-versions`(`3.14.11`) SSOT + `3.9` 하한선(`decision-26`) 병렬 실행. |
| **6. 에이전트 가드레일** | 5대 기계 장치 | ① `garden new` 생성 강제 ② 최소 테스트 수·`# noqa`/`# type: ignore`·`.bak` 상한 감시 ③ 워크플로 메타-계약 테스트 ④ 실패 시 `$GITHUB_STEP_SUMMARY` + JSON 아티팩트(Self-Annealing) ⑤ `concurrency`·`timeout-minutes` 폭주 상한. |
| **7. 알림 (`N1`)** | 무소음 · 엣지 트리거 · 조용한 단일 PR | 성공 알림 `0건`; 상태 전이(`Green→Red`) 1회만 알림 + 24시간 쿨다운 중복 억제; `G2-c` 드리프트는 팝업 대신 단일 PR만 조용히 갱신. |
| **8. 운영 · 가지치기** | `runbooks/ci-operations.md` | 실패 유형별 1차 복구 명령과 월 1회 Flaky/실행 시간/규칙 부채 가지치기(`GM-06`) 절차 고정. |

### 2.2 마크다운 9종 문서 분류 및 필수 스키마 (`garden/markdown_schema.py`)

| `doc_type` | 경로 · 파일명 규약 | 필수 Frontmatter | 필수 본문 구조 |
| :--- | :--- | :--- | :--- |
| **`decision`** | `YYYY-MM-DD-<slug>-decision.md` | `doc_type`, `title`, `status`, `created_date`, `updated_date`, `target_repos` | `Why` · `How` · `Verify` · `Limit` 4개 H2 |
| **`note`** | `YYYY-MM-DD-<slug>.md` | `doc_type`, `title`, `status`, `created_date`, `updated_date`, `target_repos` | 배경/목적 · 근거 · 분석/결론 3개 H2 |
| **`prompt`** | `YYYY-MM-DD-<slug>-prompt.md` | `doc_type`, `title`, `status`, `created_date`, `updated_date`, `target_repos` | 목적/역할 · 입력 · 제약 · 출력 · 검증 예시 5개 H2 |
| **`retrospective`** | `YYYY-MM-DD-<slug>-retrospective.md` | `doc_type`, `title`, `status`, `created_date`, `updated_date`, `target_repos` | 타임라인/사실 · 잘된 점 · 문제/원인 · 재발 방지 4개 H2 |
| **`runbook`** | `runbooks/<slug>.md` | `doc_type`, `title`, `status`, `created_date`, `updated_date`, `owner` | 사전 조건 · 실행 절차 · 성공 판정 · 복구/롤백 4개 H2 |
| **`todo`** | `todo/NNN-<slug>.md` | `doc_type`, `id`(`TODO-NNN`), `title`, `status`, `priority`, `owner`, `target_repo`, `created_date`, `updated_date` | `Why` · `How` · `Verify` · `Limit` 4개 H2 |
| **`reference`** | `ref/*.md` | `doc_type`, `title`, `status`, `created_date`, `updated_date` | H2 1개 이상 + 출처 식별자 표 1개 이상 |
| **`living`** | `README.md`, `PROJECT_LIMITS_AND_IDEAS.md`, `CLAUDE_HANDOFF.md`, `todo/README.md` | *(선택)* | 필수 `AUTO` 마커 + 공통 문법 위생 |
| **`snapshot`** | `maps/NN-*.md`, `WORKSPACE_TREE_MAP.md`, `prompt-methods/*.md`, `GITHUB_PROFILE_README.md`, `2026-12-12` 이전 노트 6편 | *(동결 보존)* | `GITHUB_PROFILE_README.md` `SHA-256` 미러 검증, 과거 기록 원형 보존 |

공통 문법 위생(전 관리 문서): UTF-8 LF 개행, 끝 개행, H1 정확히 1개, 헤딩 단계 건너뛰기 금지, 코드 펜스 언어 태그 필수, 표 열 개수 일치, `/Users/` 절대 경로 `0건`, 깨진/탈출 상대 링크 `0건`.

## 3. 무엇으로 확인하는가 (Verify · 판정 기준)

1. **로컬 통합 게이트**: `garden verify --with-linters` (`sync` 2회 멱등 + 로컬/UTC cross-TZ + `8/8` check PASS + 전수 테스트 + `ruff` · `source-header --strict` · `cli-audit --strict` · `vulture` · `gitleaks` · `actionlint` 0건).
2. **정적 타입 검증**: `uvx mypy garden-cli.py metrics garden scripts tests` (`0 errors`, `pyproject.toml` `[tool.mypy]` `python_version = "3.10"`, 3.9 호환은 `ruff` `py39` + Python 3.9 실실행 잡이 담당).
3. **Python 3.9 하한선 실실행**: `/usr/bin/python3 -m py_compile` + `/usr/bin/python3 -m unittest discover -s tests -v` 전수 통과.
4. **생성↔검증 불변식 (PBT)**: `garden new` 7종 생성 결과가 항상 `validate_markdown_document` 0오류를 만족하고, 워크플로 메타-계약 테스트가 `.github/workflows/ci.yml` · `pages.yml` · `dependabot.yml`의 SHA 핀·권한·가드레일을 단언.
5. **원격 실실행 확인**: 푸시 후 GitHub Actions `CI` (`static-and-security` · `fast-gate` 2종 · `deep-gate` 2종) 및 `Pages` 실행 녹색 통과.

## 4. 어디까지이고 대가·한계는 무엇인가 (Limit & Trade-off)

- **적용 경계 (Non-Goals & Residual Limits)**:
  - **`main` 직접 푸시 허용 · Branch Protection 미강제**: `main` 직접 푸시 허용 정책(기존 합의)에 따라 GitHub Branch Protection 강제는 적용하지 않았으므로, 강제 차단은 사후 `CI`·`Security`·일일 `Gate Audit` 알림과 `E3`(게이트 설정 변경 이력 추적)로 보완한다.
  - **CI 도구 `pip install` 해시 핀 미도입**: `--require-hashes` + lockfile까지는 도입하지 않고, 정확한 버전 핀(`==`)과 `dependabot` 7일 쿨다운에서 선을 그었다(CI 도구 전용·런타임 무의존성 `dependencies = []` 유지).
  - 과거 노트 6편(`2026-10-30`~`2026-12-10`), `maps/`(`2026-11-22`), `prompt-methods/`(`2026-11-30`)은 `L1` 정책에 따라 시점 고정 아카이브(`snapshot`)로 보존하며 소급 변환하지 않는다.
  - `launchd` 자동 스케줄은 저장소 코드가 임의 설치하지 않고 [`runbooks/ci-operations.md`](./runbooks/ci-operations.md) 절차로 사용자가 직접 활성화한다.
  - 외부 HTTP 링크 라이브 점검이나 LLM 평가는 비결정성과 Flaky 원인이므로 CI 게이트에서 제외한다.
- **감수하는 대가 및 참조 근거**:
  - `mypy`와 9종 마크다운 스키마 도입으로 초기 작성 시 프론트매터·타입 명시가 필요해지지만 `garden new` 템플릿과 `pyproject.toml` 설정으로 마찰을 최소화한다.
  - **보유 도서·표준 근거**: 《Code Complete 2》(`#039`), 《레거시 코드 활용 전략》(`#042`), 《리팩터링 2판》(`#043`), 《읽기 쉬운 코드》(`#045`), 《Tidy First?》(`#047`), 《소프트웨어 아키텍처 101》(`#059`), 《The Hard Parts》(`#064`), 《단위 테스트》(`#069`), 《TDD》(`#071`), 《클라우드 네이티브》(`#104`), 《SRE를 위한 시스템 설계와 구축》(`#109`), 《실전 관찰 가능성 엔지니어링》(`#110`), 《AWS 효과적인 데브옵스 2/e》(`#111`), 《프로메테우스》(`#112`), 《Docs for Developers》(`#213`), 《개발자의 글쓰기》(`#215`), `arXiv:2512.08296` (`#231`), `GM-05` DORA 2024, `GM-06` Aliabadi 2026, `SWEBOK V4.0a`, `IEEE Std 1012-2024`, `ISTQB CT-AI v2.0`, `OWASP ASVS v5.0`.
