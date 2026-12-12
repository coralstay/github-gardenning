---
doc_type: reference
title: ci-cd-gate-and-escape-reference
description: github-gardenning CI/CD 방어 게이트(G1-G12)와 누출·돌파 계측 지표(E1-E8)의 도서·표준·커리큘럼·공식문서 출처 총목록 및 garden gate-audit 측정 매핑
authors: [coralstay]
license: AGPL-3.0-only
status: active
created_date: '2026-12-12'
updated_date: '2026-12-12'
---

# CI/CD 게이트(`G1`~`G12`) 및 누출 계측(`E1`~`E8`) 출처·측정 기준서

> **목적**: `github-gardenning`의 모든 CI/CD 게이트와 "게이트가 언제 뚫렸는가?"를 판정하는 계측 지표의 출처(보유 도서 · 국제 표준 · 외부 핵심 서적 · Udacity/Udemy 커리큘럼 · 공식 보안 프레임워크)를 단일 버전 관리 파일에 기록하고, **`garden gate-audit`** 프로그램이 이를 매 실행마다 정량 측정할 수 있도록 1:1 매핑합니다.

- 상위 문헌 보관함: [`ref/README.md`](./README.md) · 설계 결정: [`2026-12-12-ci-cd-and-markdown-governance-decision.md`](../2026-12-12-ci-cd-and-markdown-governance-decision.md) · 운영 런북: [`runbooks/ci-operations.md`](../runbooks/ci-operations.md)

---

## 1. 설계 결정 (`Why · How · Verify · Limit`)

| 항목 | 내용 |
| :--- | :--- |
| **1. 왜 필요한가 (`Why`)** | CI 게이트가 12개로 늘어났더라도 ① 각 게이트가 어떤 도서·표준 근거에서 왔는지 문서로 고정되지 않으면 규칙 가지치기 시 근거를 잃고, ② "게이트가 정상 작동 중인가(Posture)"와 "녹색 CI를 뚫고 나간 결함이 있었는가(Escape)"를 정량 측정하는 실행기가 없으면 감각에 의존하게 됩니다. |
| **2. 어떻게 동작하는가 (`How`)** | ① **출처 기록**: 이 문서에 모든 출처(`SRC-01`~`SRC-27`)와 `G1`~`G12` / `E1`~`E8` 매핑을 고정합니다.<br>② **도구 오케스트레이션 + 자체 계측(`garden gate-audit`)**: 이미 검증된 외부 도구(`git`, `gh`, `ruff`, `mypy`, `vulture`, `zizmor`, `actionlint`, `gitleaks`, `coverage`, OpenSSF Scorecard, CodeQL)의 결과를 수집하고, 순수 Python 코어가 오프라인에서도 `G1`~`G12` 태세 점수·`Q_fix` 재작업률·**폐쇄 루프 수정률(Closed-Loop Fix Rate)**·게이트 약화 변경 이력을 계산해 Markdown/JSON으로 출력합니다. |
| **3. 무엇으로 확인하는가 (`Verify`)** | • 오프라인(CI `fast-gate`): `./garden-cli.py gate-audit --from-snapshot snapshots/baseline.json --fail-on-posture-breach --json`<br>• 온라인 실측(로컬): `./garden-cli.py gate-audit --online --with-tools --format markdown`<br>• 단위/프로퍼티 테스트: `tests/test_gate_audit.py` 및 `tests/test_properties.py` (순수 계측 수식 단조성·불변식 검증) |
| **4. 경계 및 한계 (`Limit`)** | • `garden gate-audit` 기본(오프라인) 모드는 네트워크 없이 `git`·파일·스냅샷만 읽어 100% 결정론을 보장하고, GitHub 원격 지표(`MTTR`, Flaky `run_attempt`, Code Scanning 알림, SLSA 증명 수, Pages 라이브 HTTP 200)는 `--online` 플래그로 명시적으로 호출할 때만 조회합니다.<br>• 자동 계측은 기록된 커밋(`fix:`/`revert:`)·CI 이력·정적 규칙에 기반하므로, 커밋 메시지가 규약을 어기거나 테스트가 아예 없는 도메인 오판은 사람 리뷰와 `eBPF` 런타임 관측(`TODO-001`)으로 보완해야 합니다. |

---

## 2. 원전 출처 전체 색인 (`27종`)

### 2.1 보유 도서 및 로컬 확보 논문 (`SRC-01` ~ `SRC-13`)

| ID | 분류 | 식별자 | 저자 (연도) · 공식 제목 | 적용 핵심 근거 |
| :---: | :---: | :---: | :--- | :--- |
| `SRC-01` | 보유 도서 | `#039` | Steve McConnell (`2004`), *Code Complete, 2nd Ed.* | 방어적 프로그래밍, 복잡도 제한(`C901`), 조기 결함 발견 비용 곡선 |
| `SRC-02` | 보유 도서 | `#042` | Michael Feathers (`2004`), *Working Effectively with Legacy Code* | 특성화 테스트(Characterization Test) 및 리팩터링 전 회귀 안전망 |
| `SRC-03` | 보유 도서 | `#043` | Martin Fowler (`2018`), *Refactoring, 2nd Ed.* | 고복잡도 함수 분해(`main`, `validate_markdown_document`, `run_verify`) 및 테스트 동반 리팩터링 |
| `SRC-04` | 보유 도서 | `#045` / `#047` | Dustin Boswell (`2011`) / Kent Beck (`2023`), *The Art of Readable Code* · *Tidy First?* | 작은 단위 정리 커밋과 기능 커밋 분리, 가독성 우선 구조 |
| `SRC-05` | 보유 도서 | `#059` / `#064` | Mark Richards & Neal Ford (`2020` / `2021`), *Fundamentals of Software Architecture* · *Software Architecture: The Hard Parts* | 아키텍처 피트니스 함수(`G1`), 순수 코어 격리, 변경 결합도 통제 |
| `SRC-06` | 보유 도서 | `#069` / `#071` | Vladimir Khorikov (`2020`) / Kent Beck (`2002`), *Unit Testing* · *Test-Driven Development* | 회귀 방지력·리팩터링 내성·빠른 피드백 4대 기둥, 결함 재현 Red→Green 폐쇄 루프 |
| `SRC-07` | 보유 도서 | `#104` / `#111` | Kevin Hoffman (`2016`) / Jennifer Davis & Ryn Daniels (`2016`), *Cloud Native* · *Effective DevOps* | 불변 아티팩트, 일회성(ephemeral) 클린 러너, 자동화된 배포 파이프라인 |
| `SRC-08` | 보유 도서 | `#109` | Betsy Beyer 외 (`2016`), *Site Reliability Engineering* (*SRE를 위한 시스템 설계와 구축*) | 공개 레포 Self-Hosted Runner 보안 경계, 배포 후 헬스체크/스모크 테스트(`G8`), 에러 버짓 |
| `SRC-09` | 보유 도서 | `#110` / `#112` | Charity Majors 외 (`2022`) / Brian Brazil (`2018`), *Observability Engineering* · *Prometheus* | 알림 피로(Alert Fatigue) 억제, 상태 전이(Edge-Triggered) 경보, 런타임 텔레메트리 |
| `SRC-10` | 보유 도서 | `#213` / `#215` | Jared Bhatti 외 (`2021`) / 변성윤 (`2020`), *Docs for Developers* · *개발자의 글쓰기* | 문서를 코드처럼 린트·테스트(Docs-as-Code), 10종 마크다운 스키마 강제 |
| `SRC-11` | 확보 논문 | `GM-01` · `GM-02` | Krisper (`2021`, `arXiv:2103.05440`) · Taggart & Wilke (`2025`, `arXiv:2502.08891`) | Cox `3×3` 매트릭스 단조성 불변식 및 일관된 경보 평가 |
| `SRC-12` | 확보 보고서 | `GM-05` | Google Cloud DORA (`2024`), *Accelerate State of DevOps Report 2024* | `Change Failure Rate`, `Rework Rate`(`Q_fix`), `Failed Deployment Recovery Time`(`MTTR`) |
| `SRC-13` | 확보 논문 | `GM-06` · `#231` | Aliabadi (`2026`, `arXiv:2610.32578`) · `arXiv:2512.08296` | AI 에이전트 실패 중 문서 드리프트 최다(`48/118`), 결정론적 게이트만 재발 100% 차단, 월간 규칙 가지치기 |

### 2.2 국제 표준 및 공식 보안 프레임워크 (`SRC-14` ~ `SRC-20`)

| ID | 표준 · 프레임워크 | 공식 식별자 · 링크 | 적용 핵심 근거 |
| :---: | :--- | :--- | :--- |
| `SRC-14` | **SWEBOK V4.0a** (IEEE CS) | [IEEE SWEBOK V4.0](https://www.computer.org/education/bodies-of-knowledge/software-engineering) | Ch 05 §3.4 변이 테스트(Mutation Testing, `G5`)로 테스트 스위트 자체의 False Green 반증 |
| `SRC-15` | **IEEE Std 1012-2024** | [IEEE 1012-2024 V&V](https://standards.ieee.org/ieee/1012/10964/) | 독립 검증(로컬 Mac과 분리된 클린 Linux CI 러너에서 재현 검증) |
| `SRC-16` | **ISTQB CT-AI v2.0** | [ISTQB CT-AI Syllabus](https://www.istqb.org/certifications/artificial-intelligence-tester) | AI 생성 코드의 비결정성·Reward Hacking 방어 및 결정론적 오라클 분리 |
| `SRC-17` | **OWASP Top 10 CI/CD Security Risks** | [OWASP CI/CD Top 10](https://owasp.org/www-project-top-10-ci-cd-security-risks/) | `CICD-SEC-1/5`(CODEOWNERS·흐름 통제), `CICD-SEC-2/6`(최소 권한·`persist-credentials: false`·OIDC), `CICD-SEC-3`(SHA 핀닝·SBOM), `CICD-SEC-4`(PPE 차단) |
| `SRC-18` | **OWASP ASVS v5.0** | [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/) | HTTPS 전용 통신(`S310`), XXE(`<!DOCTYPE`/`<!ENTITY`) 차단(`S314`), 동적 실행(`eval`/`exec`/`shell=True`) 금지 |
| `SRC-19` | **OpenSSF Scorecard** | [OpenSSF Scorecard](https://scorecard.dev/) · [`ossf/scorecard-action`](https://github.com/ossf/scorecard-action) | 40자리 SHA 핀닝, 최소 `GITHUB_TOKEN` 권한, `SECURITY.md`, 취약점/SAST(CodeQL), 주간 지속 평가(`G9`) |
| `SRC-20` | **SLSA v1.0 & CycloneDX 1.6** | [SLSA Specification](https://slsa.dev/) · [CycloneDX 1.6](https://cyclonedx.org/) | 호스팅 빌드 플랫폼 기반 암호학적 SLSA Level 2 빌드 증명(`G12`) 및 기계 판독 SBOM(`snapshots/deps-sbom.json`) |

### 2.3 외부 핵심 도서 · 실무 커리큘럼 · 공식 문서 (`SRC-21` ~ `SRC-27`)

| ID | 구분 | 저자 / 기관 · 제목 | 공식 링크 | 적용 핵심 근거 |
| :---: | :---: | :--- | :--- | :--- |
| `SRC-21` | 핵심 도서 | Jez Humble & David Farley (`2010`), *Continuous Delivery* | [continuousdelivery.com](https://continuousdelivery.com/) | Deployment Pipeline 단계화(Commit → Acceptance → Package → Smoke), **"Build Once, Test the Exact Artifact"**(`G7`), 빨간불 시 라인 정지 |
| `SRC-22` | 핵심 도서 | Nicole Forsgren, Jez Humble, & Gene Kim (`2018`), *Accelerate* | [itrevolution.com/accelerate](https://itrevolution.com/product/accelerate/) | DORA 4대 지표(배포 빈도, 리드 타임, 변경 실패율 `CFR`, 복구 시간 `MTTR`) 기반 객관적 성과 측정 |
| `SRC-23` | 핵심 도서 | Neal Ford, Rebecca Parsons, & Patrick Kua (`2017`/`2023`), *Building Evolutionary Architectures, 2nd Ed.* | [evolutionaryarchitecture.com](https://evolutionaryarchitecture.com/) | 자동화된 원자/전체 아키텍처 피트니스 함수(`G1`)를 CI 게이트로 내재화 |
| `SRC-24` | 핵심 도서 | Titus Winters, Tom Manshreck, & Hyrum Wright (`2020`), *Software Engineering at Google* | [abseil.io/resources/swe-book](https://abseil.io/resources/swe-book) | Flaky 테스트 무관용(`run_attempt > 1` 감시), 테스트 크기 분리(`fast-gate`/`deep-gate`), PR 리뷰 체크리스트(`G11`) |
| `SRC-25` | 실무 커리큘럼 | **Udacity** — *Cloud DevOps Engineer Nanodegree (CI/CD Pipeline)* | [Udacity Cloud DevOps](https://www.udacity.com/course/cloud-dev-ops-engineer-nanodegree--nd9991) | 7단계 파이프라인(Source → Lint → Security → Test → Build/Package → Deploy → **Post-Deploy Smoke Test `G8`**), Fail Fast, OIDC 무키 인증 |
| `SRC-26` | 실무 커리큘럼 | **Udemy** — *GitHub Actions: The Complete Guide (CI/CD Patterns)* | [GitHub Actions Docs](https://docs.github.com/en/actions) | Matrix 전략(`3.14.11` + `3.9` 하한선), `paths` 필터, `concurrency`, Job 간 Artifact 전달(`package-smoke` → `slsa-attest`), `schedule:` 주간 cron |
| `SRC-27` | 공식 문서 | **GitHub Security Hardening & Artifact Attestations** · **zizmor** | [GitHub Actions Security Hardening](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions) · [zizmor Docs](https://docs.zizmor.sh/) | `artipacked`(`persist-credentials: false`), 템플릿 인젝션 방지(`env:` 경유), `actions/attest-build-provenance`, `CodeQL` SARIF 연동 |

---

## 3. 방어 게이트(`G1`~`G12`) ↔ 출처 ↔ 측정 매핑표

| 게이트 | 이름 | 출처 ID | 실행 도구 / 메커니즘 | `garden gate-audit` 판정 기준 |
| :---: | :--- | :---: | :--- | :--- |
| **`G1`** | AST 아키텍처 피트니스 | `SRC-05`, `SRC-23` | `tests/test_fitness_and_mutation.py` (Python `ast`) | 순수 코어 무-I/O, 단방향 DAG, `dependencies = []`, stdlib 전용, 동적 실행 `0건` |
| **`G2`** | 자체 스택 100% 큐레이션 | `SRC-10`, `SRC-20` | `garden stack --local-only --check-uncurated` | `github-gardenning` 자체 컴포넌트 `uncurated == 0` (`100%` L2 카드 보유) |
| **`G3`** | 워크플로 공급망 하드닝 | `SRC-17`, `SRC-19`, `SRC-27` | `zizmor`, `actionlint`, 40자리 SHA 핀닝 | 전 워크플로 `uses:` `100%` 40자리 SHA 고정, `persist-credentials: false` `100%`, `zizmor`/`actionlint` 0건 |
| **`G4`** | 보안 정적분석 · 복잡도 상한 | `SRC-01`, `SRC-03`, `SRC-18` | `ruff`(`S`, `C901 <= 20`), `mypy`, `vulture` | `pyproject.toml` `S`+`C901` 선언, `# noqa <= 6`, `# type: ignore == 0`, `.bak == 0` |
| **`G5`** | Reward-Hacking 방어 · 변이 검증 | `SRC-13`, `SRC-14`, `SRC-16` | `ci.yml` 가드레일 + `test_fitness_and_mutation.py` | `def test_ >= 75`, `self.assert* >= 500`, 핵심 불변식 변이 Kill 테스트 존재 |
| **`G6`** | 핵심 커버리지 하한 | `SRC-06`, `SRC-14` | `coverage.py` (`--fail-under=80`) | `ci.yml` `--fail-under=80` 설정 + 최신 `coverage.json` 실측 `>= 80%` |
| **`G7`** | PEP 517 휠 패키징 스모크 | `SRC-07`, `SRC-21`, `SRC-25` | `python3 -m build` + 격리 venv `--no-deps` | `package-smoke` 잡 존재, `pyproject.toml` PEP 639 SPDX 라이선스, 격리 설치 CLI 동작 |
| **`G8`** | Pages 배포 후 라이브 스모크 | `SRC-08`, `SRC-21`, `SRC-25` | `pages.yml` `smoke-test` (`permissions: {}`) | `smoke-test` 잡 존재 + `--online` 시 실제 Pages HTTP `200`, `<svg`, `/Users/` `0건` |
| **`G9`** | 지속 보안 태세 (Scorecard·CodeQL) | `SRC-17`, `SRC-19`, `SRC-26` | `security.yml` (`ossf/scorecard-action`, `codeql-action`) | 주간 `schedule:` + Scorecard + CodeQL + `.github/SECURITY.md` 존재 |
| **`G10`** | 워크플로 변경 감시 · 동시성 | `SRC-26`, `SRC-27` | `ci.yml` `paths: .github/workflows/**`, `concurrency` | 모든 워크플로 변경이 CI 검증을 타며 중복 실행 자동 취소 |
| **`G11`** | 소유권 · PR 리뷰 거버넌스 | `SRC-17`, `SRC-24` | `.github/CODEOWNERS`, `.github/PULL_REQUEST_TEMPLATE.md` | 파이프라인 소유자 지정 및 `Why·How·Verify·Limit` PR 템플릿 존재 |
| **`G12`** | SLSA Level 2 빌드 증명 | `SRC-20`, `SRC-27` | `actions/attest-build-provenance` (`main` 한정) | `slsa-attest` 잡이 `main` push 전용 최소 권한으로 불변 아티팩트 암호 서명 |

---

## 4. 게이트 누출(Escape) · 돌파(Breach) 8대 계측 지표 (`E1`~`E8`)

> "CI 게이트가 언제 뚫렸는가?"를 **① 막아낸 돌파(Loud Breach)** 와 **② 녹색 CI를 뚫고 나간 누출(Silent Escape)** 로 분리해 측정합니다.

| ID | 지표명 | 구분 | 출처 ID | 계산 수식 / 관측 내용 | 정상 / 경보 기준 | 호출 도구 |
| :---: | :--- | :---: | :---: | :--- | :--- | :--- |
| **`E1`** | **사후 재작업률 (`Q_fix`)** | Silent Escape | `SRC-12`, `SRC-22` | 최근 30일 `fix:`/`revert:` 커밋 ÷ 실질 작업 커밋 × `100%` | `<= 15%` 정상 · `15~25%` 주의 · `> 25%` 경보 (표본 `>= 5`) | `git log` |
| **`E2`** | **폐쇄 루프 수정률 (`Closed-Loop Fix %`)** | Escape 치유력 | `SRC-06`, `SRC-13` | `fix:` 커밋 중 `tests/` 또는 `.github/`을 **함께 수정해 재발 게이트를 닫은 비율** | `>= 70%` 양호 · `< 50%` 재발 위험(증상만 패치) | `git log --name-only` |
| **`E3`** | **게이트 약화·우회 이력** | Silent Bypass | `SRC-13`, `SRC-16` | 최근 커밋 중 `.github/workflows/`·`pyproject.toml` 변경 건수, 테스트/단언 순감소(`delta < 0`), `# type: ignore > 0`, `.bak > 0` | 약화 이벤트 `0건` (변경 시 사람 diff 확인 대상) | `git log`, `ast`/regex |
| **`E4`** | **서명 무결성 위반** | Provenance | `SRC-17`, `SRC-20` | 최근 30일 커밋 중 미서명(`N`) 또는 예상 외 서명 키 커밋 수 | 미서명 `0건` | `git log --format=%G?` |
| **`E5`** | **원격 CI 돌파 횟수 & DORA `MTTR`** | Loud Breach | `SRC-12`, `SRC-22` | 최근 원격 `CI`/`Pages`/`Security` 실행 실패 건수 및 `failure → 다음 success` 평균 복구 시간(분) | 실패 원인 기록 및 `MTTR <= 60분` 목표 | `gh run list` (`--online`) |
| **`E6`** | **Flaky 재실행률 (`run_attempt > 1`)** | False Green | `SRC-13`, `SRC-24` | 같은 커밋 SHA를 재실행해 녹색으로 덮은 워크플로 건수 | `0건` (1건 이상 시 Flaky 원인 즉시 제거) | `gh run list` (`--online`) |
| **`E7`** | **열린 보안 알림 & SLSA 증명 수** | Supply Chain | `SRC-19`, `SRC-20` | GitHub Code Scanning 열린 알림 수(CodeQL·Scorecard) 및 발급된 SLSA 증명 누적 건수 | High/Critical `0건`, SLSA 증명 `>= 1건` | `gh api` (`--online`) |
| **`E8`** | **기둥 B·C 로컬 마찰 & 런타임 경보** | Upstream / Runtime | `SRC-08`, `SRC-09`, `SRC-11` | `snapshots/baseline.json`의 `E_tool`, `V_plan`, `3×3` 경보 셀(`③`·`⑥`), `eBPF` 상태 + Pages 라이브 HTTP 200 | 경보 셀 `0` 유지, Pages HTTP `200` + `/Users/` `0건` | `baseline.json` + HTTPS 프로브 |

---

## 5. `garden gate-audit` 도구 호출 구조

`garden gate-audit`는 모든 도구를 새로 구현하지 않고 **검증된 전문 도구를 오케스트레이션**하고, 도구들이 못 계산하는 **교차 계측(폐쇄 루프 수정률 · 게이트 약화 추적 · 12개 게이트 통합 점수 · DORA MTTR)** 만 순수 Python 표준 라이브러리로 계산합니다.

```sh
# 1) 오프라인 결정론 감사 (CI fast-gate 기본 실행, 네트워크 0)
garden gate-audit --from-snapshot snapshots/baseline.json --fail-on-posture-breach --json

# 2) 온라인 원격 텔레메트리 포함 감사 (gh run list · Code Scanning · SLSA · 라이브 Pages HTTP 200)
garden gate-audit --online --format markdown

# 3) 로컬 정적 도구 실실행까지 통합 감사 (ruff · mypy · vulture · zizmor · actionlint · gitleaks)
garden gate-audit --online --with-tools --format markdown
```

---

## 6. 테스트 가치 곱셈 공식 — Vladimir Khorikov 《단위 테스트》 (`SRC-06`, Ch.4 §4.4.1)

단순 커버리지(`G6`)는 “낮으면 나쁘지만 높아도 안전을 보장하지 않는” 지표이므로, `garden gate-audit`은 **코리코프 4대 기둥 곱셈 공식**을 결정론적 프록시(`TestValueScorecard`)로 함께 계산합니다.

```math
V_{\text{test}} = P_{\text{reg}} \times R_{\text{ref}} \times F_{\text{fast}} \times M_{\text{maint}} \quad \in [0, 1]
```

```math
\text{Test Accuracy} = \frac{\text{Signal (회귀 방지 · 발견된 버그)}}{\text{Noise (거짓 양성 · 리팩터링 내성 부족)}}
```

| 기둥 (`Ch.4`) | 의미 | `garden gate-audit` 결정론적 프록시 | `0` 붕괴 조건 (`BREACH`) |
| :--- | :--- | :--- | :--- |
| **회귀 방지 ($`P_{\text{reg}}`$)** | 실행 코드량 · 복잡도 · 도메인 유의성 기반 버그 검출력 | 변이 자가검증 수 × 활성 테스트/비자명 단언 하한 × 커버리지 비율 | 변이 테스트 `0`건 또는 활성 테스트/단언 `0`건 |
| **리팩터링 내성 ($`R_{\text{ref}}`$)** | 내부 구현 변경 시 거짓 양성(False Positive) 저항력 | 내부 `._*` 패치 및 `mock.assert_called*` 상호작용 결합 없는 비율 × 무-Flaky 계수 | 전체 테스트가 내부 구현 모킹에 과결합 |
| **빠른 피드백 ($`F_{\text{fast}}`$)** | 테스트 스위트 실행 속도 | `fast-gate`/`deep-gate` 분리 및 `timeout-minutes <= 5` | 타임아웃 미설정(`0`) |
| **유지 보수성 ($`M_{\text{maint}}`$)** | 테스트 코드 가독성 · 실행 단순성 | 평균 테스트 길이(`<= 50줄`), `@skip`/`type: ignore` `0`건, `dependencies = []` | 억제 남용 또는 테스트 `0`건 |

> **정직한 한계**: 도메인 유의성(`§4.1.1`)과 의미적 리팩터링 내성은 정적 분석만으로 완전 대체할 수 없으므로, 위 점수는 **결정론적 프록시**이며 `P0/P1/P2` 리뷰 판단을 보조합니다.

---

## 7. 의도적 적용 경계 및 남는 한계 (Residual Limits)

- **`main` 직접 푸시 허용 정책과 Branch Protection 미강제**: 개인 저장소 운영 합의(`main` 직접 푸시 허용)에 따라 GitHub Branch Protection 강제는 적용하지 않았습니다. 대신 강제 차단 공백은 사후 `CI` · `Security` · 일일 `Gate Audit` 알림과 `E3`(게이트 설정 변경 이력 추적)로 보완합니다.
- **CI 도구 `pip install` 해시 핀 미도입**: `--require-hashes` + lockfile까지는 도입하지 않고, 정확한 버전 핀(`==`)과 `dependabot` 7일 쿨다운에서 선을 그었습니다(CI 도구 전용이며 프로덕션 런타임 무의존성 `dependencies = []` 유지).
- **세부 의사결정 기록**: [2026-12-12-ci-cd-and-markdown-governance-decision.md](../2026-12-12-ci-cd-and-markdown-governance-decision.md) §4 참조.
