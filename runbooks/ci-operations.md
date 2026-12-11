---
doc_type: runbook
title: github-gardenning CI/CD · 마크다운 거버넌스 · G2-c 리컨실러 운영 런북
status: active
created_date: '2026-12-12'
updated_date: '2026-12-12'
owner: antigravity
---

# `github-gardenning` CI/CD · 마크다운 거버넌스 · `G2-c` 리컨실러 운영 런북

- **관련 설계 결정**: [`2026-12-12-ci-cd-and-markdown-governance-decision.md`](../2026-12-12-ci-cd-and-markdown-governance-decision.md)
- **대상 워크플로**: [`.github/workflows/ci.yml`](../.github/workflows/ci.yml) · [`.github/workflows/pages.yml`](../.github/workflows/pages.yml) · [`.github/dependabot.yml`](../.github/dependabot.yml)

## 1. 사전 조건 (Prerequisites)

- 로컬 도구 확인:
  - Python 표준 런타임: `asdf` `.tool-versions` (`3.14.11`) 및 macOS 시스템 하한선 `/usr/bin/python3` (`3.9.6`)
  - `~/githubs/bin/` 린터: `ruff`, `vulture`, `gitleaks`, `actionlint`, `source-header`, `cli-audit`
  - 타입 체커: `uvx mypy` (선택 설치, CI `static-and-security`에서는 자동 설치)
  - GitHub CLI (`gh auth status`) 및 `ai-antigravity` SSH 서명 키 활성화

## 2. 단계별 실행 절차 (Procedure)

### 2.1 새 마크다운 문서 작성 (10종 포맷 강제)

```sh
garden new decision my-topic --title "의사결정 제목" --target-repo github-gardenning
garden new note my-analysis --title "분석 노트 제목"
garden new prompt my-prompt --title "프롬프트 명세 제목"
garden new retrospective my-retro --title "세션 회고 제목"
garden new runbook my-ops --title "운영 절차서 제목" --owner antigravity
garden new todo my-task --title "후속 과제 제목" --priority high --target-repo github-gardenning
garden new reference my-ref --title "참고 기준서 제목"
garden new tech-stack my-tool --purl pkg:pypi/my-tool --category ci-tool --radar-ring adopt --docs-url https://example.com
```

### 2.2 커밋·푸시 전 로컬 Pre-Push 게이트 (Tier B)

```sh
garden stack --sync
garden sync --update-baseline
garden verify --check-only --with-linters
uvx mypy garden-cli.py metrics garden stack scripts tests
uvx zizmor .github/workflows
/usr/bin/python3 -m unittest tests.test_markdown_schema tests.test_metrics tests.test_garden tests.test_stack tests.test_cli_contract tests.test_reconcile tests.test_fitness_and_mutation -v
```

### 2.3 정적 GitHub Pages 로컬 미리보기 (`G2-a`)

```sh
garden build-site --from-snapshot snapshots/baseline.json --out _site --json
```

### 2.4 `G2-c` 조용한 단일 PR 리컨실러 수동 실행 및 선택적 `launchd` 등록

```sh
# 1) 드라이런 미리보기 (파일·브랜치·PR 무변경)
./scripts/garden-reconcile.py --dry-run --open-pr --json

# 2) 드리프트 존재 시 격리 git worktree에서 단일 chore/garden-sync PR 1건 생성/갱신
./scripts/garden-reconcile.py --open-pr --json

# 3) macOS LaunchAgent 수동 설치 (선택 — 기본 6시간 간격, 성공 시 완전 무소음)
./scripts/garden-reconcile.py --print-launchd-plist --open-pr > ~/Library/LaunchAgents/com.coralstay.github-gardenning.reconcile.plist
launchctl load ~/Library/LaunchAgents/com.coralstay.github-gardenning.reconcile.plist
```

### 2.5 CI/CD 게이트 태세(`G1`~`G12`) 및 누출(`E1`~`E8`) 정량 계측

```sh
# 1) 오프라인 결정론 감사 (CI fast-gate와 동일, 네트워크 0)
garden gate-audit --from-snapshot snapshots/baseline.json --fail-on-posture-breach

# 2) 원격 GitHub 텔레메트리(MTTR·Flaky·CodeQL·Scorecard·Pages HTTP 200) + 로컬 도구 통합 실측
garden gate-audit --online --with-tools --format markdown
```

## 3. 성공 판정 기준 (Verify)

- `garden verify --check-only --with-linters` 종료 코드 `0` (`8/8` 체크 `PASS`, `ALL STAGES PASSED`)
- `uvx mypy garden-cli.py metrics garden scripts tests` 종료 코드 `0` (`Success: no issues found`)
- `git verify-commit HEAD` 출력에 `Good "git" signature for ai-antigravity` 확인
- `gh run list --limit 3`에서 최신 `CI` · `Pages` 워크플로가 `completed / success`

## 4. 장애 대응 · 롤백 · 월간 규칙 가지치기 (Triage & Rollback)

### 4.1 CI 실패 유형별 1차 복구 표

| 실패 잡 / 체크 | 1차 진단 명령 | 즉시 복구 조치 |
| :--- | :--- | :--- |
| **`static-and-security` (`ruff` `S`/`C901` · `mypy` · `vulture`)** | `~/githubs/bin/ruff check . && uvx mypy garden-cli.py metrics garden stack scripts tests` | `# noqa`/`# type: ignore` 남용 없이 보안 규칙·복잡도(<=20)·타입 근본 수정 |
| **`static-and-security` (`zizmor` · `actionlint`)** | `uvx zizmor .github/workflows && ~/githubs/bin/actionlint .github/workflows/*.yml` | SHA 핀닝·`persist-credentials: false`·권한·표현식 결함 수정 |
| **`static-and-security` (에이전트 가드레일)** | `git ls-files '*.bak'` · 테스트/단언 수 확인 | 삭제된 테스트·단언 복원, `# type: ignore` 0건 유지, `.bak` 추적 제거 |
| **`static-and-security` (`gitleaks`)** | `~/githubs/bin/gitleaks dir . --no-banner` | 노출 시크릿 즉시 폐기·회전 후 커밋 정화 |
| **`fast-gate` (`--check-uncurated` · 자체 스택 100%)** | `./garden-cli.py stack --local-only --check-uncurated --json` | 신규 추가 도구/액션의 `catalog/tech-stack/<tool>.md` 카드 작성(`garden new tech-stack`) |
| **`fast-gate` (`test_fitness_and_mutation` · `coverage < 80%`)** | `python3 -m unittest tests.test_fitness_and_mutation -v` | 순수 코어 I/O 침범·서드파티 import 제거, 누락 분기 테스트 보강 |
| **`package-smoke` / `slsa-attest` (`G7` · `G12`)** | `uvx --from build pyproject-build --outdir /tmp/dist` | `pyproject.toml` 패키지 포함 목록(`[tool.setuptools.packages.find]`)·엔트리포인트·`dependencies=[]` 확인 |
| **`pages.yml` `smoke-test` (`G8`)** | `curl -fsSL https://coralstay.github.io/github-gardenning/ \| head` | Pages 배포 URL 200 응답·배지/대시보드 경로·`/Users/` 미노출 점검 후 재배포 |
| **`security.yml` (`OpenSSF Scorecard` · `CodeQL` · `G9`)** | `gh api repos/coralstay/github-gardenning/code-scanning/alerts` | GitHub Security 탭 SARIF 알림 확인 후 코드/워크플로 취약점 해소 |
| **`lint.markdown_schema` 실패** | `garden check --from-snapshot snapshots/baseline.json --json` | 누락 프론트매터·필수 H2·헤딩 점프·펜스 언어·표 열 수 교정 |
| **`Python 3.9 floor`만 실패** | `/usr/bin/python3 -m unittest discover -s tests -v` | 3.10+ 문법 또는 표준 라이브러리 동작 차이 제거 + 회귀 테스트 추가 |
| **`markers.drift` / `badges.drift`** | `garden sync --update-baseline && garden check --strict-upstream` | `docs(sync):` 서명 커밋으로 기준선·마커·배지 일괄 동기화 |
| **에이전트 자가 수정 (Self-Annealing)** | `gh run view <run-id> --log-failed` · `gh run download <run-id> -n ci-fast-report-py-pinned` | 구조화 JSON 아티팩트(`check-local.json`·`coverage.json`) 파싱 후 수정 |

### 4.2 `G2-c` `launchd` 비활성화 및 롤백

```sh
launchctl unload ~/Library/LaunchAgents/com.coralstay.github-gardenning.reconcile.plist
rm -f ~/Library/LaunchAgents/com.coralstay.github-gardenning.reconcile.plist
rm -f ~/.cache/github-gardenning/reconcile-state.json
```

### 4.3 월 1회 규칙 가지치기 (Rule Pruning · `GM-06`)

1. 최근 30일 `CI` 실행 시간 점검: `fast-gate < 45초`, `deep-gate < 90초` 유지 여부 확인.
2. Flaky 발생 건수 `0건` 확인(재실행으로 덮은 실패가 있으면 즉시 원인 제거).
3. `paths` 필터와 실제 저장소 디렉터리 일치 여부 및 Dependabot Actions SHA PR 병합 상태 점검.
4. 노이즈만 유발하는 린트/테스트 규칙은 사유를 `decision` 문서에 남기고 과감히 정리.
