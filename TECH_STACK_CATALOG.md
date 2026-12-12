# 워크스페이스 · `github-gardenning` 기술 스택 · 런타임 · 라이브러리 통합 카탈로그

> **3계층 결정론적 조인(Join) Record** — `stack/` (프로토콜 OOP + 헥사고날 + 불변 함수형 코어)
> - **L1 (기계 수집 사실)**: `dev-toolchain/workspace/repos.tsv` 28개 저장소 + `github-gardenning` 자체의 커밋된 선언 파일(`git ls-files`)을 `PURL` 정규화 키로 추출 (`snapshots/deps-sbom.json` CycloneDX `1.6` SBOM).
> - **L2 (선택 이유 · 트레이드오프 · 특징 카드)**: `catalog/tech-stack/*.md` (`doc_type: tech-stack` 10번째 마크다운 스키마 강제, `garden new tech-stack <slug>`로 생성).
> - **L3 (공식 문서 · GitHub 원본 · 최신 버전 캐시)**: `garden stack --enrich` 실행 시에만 Google `deps.dev` / PyPI 공개 API로 `snapshots/deps-enrichment.json` 갱신(평상시·CI는 100% 오프라인 캐시 사용).

## 1. 갱신 및 카드 추가 명령어

```sh
garden stack --sync                                            # 오프라인 수집 + TECH_STACK_CATALOG.md + CycloneDX 1.6 SBOM 갱신
garden stack --enrich --sync                                   # deps.dev/PyPI 최신 버전·공식문서·GitHub 캐시 보강 후 갱신
garden stack --local-only --format cyclonedx                   # github-gardenning 자체 컴포넌트 SBOM 출력
garden new tech-stack my-lib --purl pkg:pypi/my-lib --category library --radar-ring adopt --docs-url https://... --github-url https://github.com/...
```

## 2. 자동 수집 · 큐레이션 통합 인덱스

<!-- AUTO:BEGIN TECH_STACK_INDEX -->
> **자동 수집 기술 스택 스냅샷 (`2026-12-12 10:49 +0900`)** — 스캔 `29개` 저장소 (`github-gardenning` 포함) · 매니페스트 `62건` · 고유 컴포넌트 **`230종`** (큐레이션 완료 `30` · 미작성 `200` · 버전 편차 `9`)

### `github-gardenning` 자체 사용 런타임 · 도구 요약

| 구분 | 이름 | 고정/선언 버전 | 최신(캐시) | 레이더 | 링크 |
| :---: | :--- | :--- | :---: | :---: | :--- |
| `runtime` | **Python (3.9 floor · 3.14.11 SSOT)** | `3.14.11`, `>=3.11`, `>=3.9` | — | `adopt` | [카드](./catalog/tech-stack/python.md) · [공식문서](https://docs.python.org/3/) · [GitHub](https://github.com/python/cpython) |
| `library` | **setuptools** | `>=61.0`, `>=77.0`, `configured` | `84.2.1` | `adopt` | [카드](./catalog/tech-stack/setuptools.md) · [공식문서](https://setuptools.pypa.io/en/latest/) · [GitHub](https://github.com/pypa/setuptools) |
| `ci-tool` | **actions/checkout** | `v4`, `v7`, `v7.0.1 (3d3c42e)` | — | `adopt` | [카드](./catalog/tech-stack/github-actions-core.md) · [공식문서](https://docs.github.com/en/actions) · [GitHub](https://github.com/actions/checkout) |
| `ci-tool` | **ruff** | `0.17.7`, `>=0.1.0`, `>=0.8.0` | `0.17.7` | `adopt` | [카드](./catalog/tech-stack/ruff.md) · [공식문서](https://docs.astral.sh/ruff/) · [GitHub](https://github.com/astral-sh/ruff) |
| `ci-tool` | **actions/setup-python** | `v5`, `v7`, `v7.1.0 (6d4fd22)` | — | `adopt` | [카드](./catalog/tech-stack/github-actions-core.md) · [공식문서](https://docs.github.com/en/actions) · [GitHub](https://github.com/actions/setup-python) |
| `ci-tool` | **vulture** | `2.16`, `>=2.14`, `configured` | `2.16.0` | `adopt` | [카드](./catalog/tech-stack/vulture.md) · [공식문서](https://github.com/jendrikseipp/vulture#readme) · [GitHub](https://github.com/jendrikseipp/vulture) |
| `ci-tool` | **coverage** | `7.18.0`, `>=7.0.0` | `7.18.0` | `adopt` | [카드](./catalog/tech-stack/coverage.md) · [공식문서](https://coverage.readthedocs.io/) · [GitHub](https://github.com/nedbat/coveragepy) |
| `ci-tool` | **actionlint-py** | `1.7.12.25` | `1.7.12.25` | `adopt` | [카드](./catalog/tech-stack/actionlint.md) · [공식문서](https://github.com/rhysd/actionlint/blob/main/docs/usage.md) · [GitHub](https://github.com/rhysd/actionlint) |
| `ci-tool` | **actions/attest-build-provenance** | `v4.2.2 (4d10147)` | — | `adopt` | [카드](./catalog/tech-stack/github-security-actions.md) · [공식문서](https://docs.github.com/en/actions/security-for-github-actions/using-artifact-attestations) · [GitHub](https://github.com/actions/attest-build-provenance) |
| `ci-tool` | **actions/configure-pages** | `v6.0.0 (45bfe01)` | — | `adopt` | [카드](./catalog/tech-stack/github-actions-core.md) · [공식문서](https://docs.github.com/en/actions) · [GitHub](https://github.com/actions/configure-pages) |
| `ci-tool` | **actions/deploy-pages** | `v5.0.1 (368f825)` | — | `adopt` | [카드](./catalog/tech-stack/github-actions-core.md) · [공식문서](https://docs.github.com/en/actions) · [GitHub](https://github.com/actions/deploy-pages) |
| `ci-tool` | **actions/download-artifact** | `v8.0.2 (9000827)` | — | `adopt` | [카드](./catalog/tech-stack/github-actions-core.md) · [공식문서](https://docs.github.com/en/actions) · [GitHub](https://github.com/actions/download-artifact) |
| `ci-tool` | **actions/upload-artifact** | `v7.0.2 (cf430e0)` | — | `adopt` | [카드](./catalog/tech-stack/github-actions-core.md) · [공식문서](https://docs.github.com/en/actions) · [GitHub](https://github.com/actions/upload-artifact) |
| `ci-tool` | **actions/upload-pages-artifact** | `v5.0.0 (fc324d3)` | — | `adopt` | [카드](./catalog/tech-stack/github-actions-core.md) · [공식문서](https://docs.github.com/en/actions) · [GitHub](https://github.com/actions/upload-pages-artifact) |
| `ci-tool` | **build** | `1.6.1` | `1.6.1` | `adopt` | [카드](./catalog/tech-stack/pypa-build.md) · [공식문서](https://build.pypa.io/en/stable/) · [GitHub](https://github.com/pypa/build) |
| `ci-tool` | **github/codeql-action** | `v4 (8195958)` | — | `adopt` | [카드](./catalog/tech-stack/github-security-actions.md) · [공식문서](https://docs.github.com/en/actions/security-for-github-actions/using-artifact-attestations) · [GitHub](https://github.com/github/codeql-action) |
| `ci-tool` | **gitleaks/gitleaks-action** | `v3.0.0 (e0c47f4)` | — | `adopt` | [카드](./catalog/tech-stack/gitleaks.md) · [공식문서](https://gitleaks.io/) · [GitHub](https://github.com/gitleaks/gitleaks-action) |
| `ci-tool` | **mypy** | `2.4.1`, `configured` | `2.4.1` | `adopt` | [카드](./catalog/tech-stack/mypy.md) · [공식문서](https://mypy.readthedocs.io/en/stable/) · [GitHub](https://github.com/python/mypy) |
| `ci-tool` | **ossf/scorecard-action** | `v2.6.0 (23f22cd)` | — | `adopt` | [카드](./catalog/tech-stack/github-security-actions.md) · [공식문서](https://docs.github.com/en/actions/security-for-github-actions/using-artifact-attestations) · [GitHub](https://github.com/ossf/scorecard-action) |
| `ci-tool` | **zizmor** | `1.33.1` | `1.33.1` | `adopt` | [카드](./catalog/tech-stack/zizmor.md) · [공식문서](https://docs.zizmor.sh/) · [GitHub](https://github.com/zizmorcore/zizmor) |

### 큐레이션 완료 컴포넌트 (`catalog/tech-stack/*.md` · 선택 이유 · 트레이드오프)

| 레이더 | 이름 | 버전 (최신) | 사용 저장소 | 선택 이유 · 트레이드오프 요약 | 링크 |
| :---: | :--- | :--- | :--- | :--- | :--- |
| `adopt` | **Python (3.9 floor · 3.14.11 SSOT)** ⚠️ | `3.14.11`, `>=3.11` | `central-docs-collector`, `coding-style-refactoring-principles`, `databases`, `dev-toolchain` 외 `12` | `dev-toolchain` `decision-26`에 따라 원격 진입점(`install.sh`)을 제외한 모든 실행 스크립트를 POSIX sh 대신 Python으로 통일해 가독성·타입 안전성·테스트 용이성을 확보했다. / 3.9… | [카드](./catalog/tech-stack/python.md) · [공식문서](https://docs.python.org/3/) · [GitHub](https://github.com/python/cpython) |
| `adopt` | **uv** | `0.12.9` | `dev-toolchain`, `doctree` | `dev-toolchain` `decision-5`에서 `poetry` 대신 채택했으며, 전역 Python 환경을 오염시키지 않고 `mypy`·`vulture`·`hypothesis` 같은 개발 도구를 밀리초 단위로 격리 실행할… | [카드](./catalog/tech-stack/uv.md) · [공식문서](https://docs.astral.sh/uv/) · [GitHub](https://github.com/astral-sh/uv) |
| `adopt` | **setuptools** ⚠️ | `>=61.0`, `>=77.0` *(최신 `84.2.1`)* | `doctree`, `github-gardenning`, `handcrafted-python` | 순수 표준 라이브러리 프로젝트에 가장 널리 검증된 PyPA 표준 빌드 백엔드이며, 별도 런타임 의존성을 끌고 오지 않고 `pyproject.toml` 한 파일로 패키징과 도구 설정을 통합한다. / 런타임 실행에는 사용하지 않고… | [카드](./catalog/tech-stack/setuptools.md) · [공식문서](https://setuptools.pypa.io/en/latest/) · [GitHub](https://github.com/pypa/setuptools) |
| `adopt` | **asdf** | `managed` | `dev-toolchain` | `nvm`/`pyenv`/`sdkman` 같은 언어별 매니저 파편화를 제거하고, `dev-toolchain`의 `# @oss` 주석 규격과 GitHub Actions `setup-python`의… | [카드](./catalog/tech-stack/asdf.md) · [공식문서](https://asdf-vm.com/) · [GitHub](https://github.com/asdf-vm/asdf) |
| `adopt` | **asdf** | `v0.20.0` | `dev-toolchain` | `nvm`/`pyenv`/`sdkman` 같은 언어별 매니저 파편화를 제거하고, `dev-toolchain`의 `# @oss` 주석 규격과 GitHub Actions `setup-python`의… | [카드](./catalog/tech-stack/asdf.md) · [공식문서](https://asdf-vm.com/) · [GitHub](https://github.com/asdf-vm/asdf) |
| `adopt` | **actions/checkout** ⚠️ | `v4`, `v7` | `claude-code-agile-hooks`, `coding-agent-git-commit-tool`, `dev-toolchain`, `github-gardenning` 외 `2` | 공개 저장소 무료 한도에서 클린 Linux 독립 재현과 무커밋 GitHub Pages 배포를 제공하고, 모든 `uses:`를 40자리 커밋 SHA로 고정해 태그 변조 공급망 공격을 차단한다. / 원격 클라우드 러너는 로컬… | [카드](./catalog/tech-stack/github-actions-core.md) · [공식문서](https://docs.github.com/en/actions) · [GitHub](https://github.com/actions/checkout) |
| `adopt` | **ruff** ⚠️ | `0.17.7`, `>=0.1.0` *(최신 `0.17.7`)* | `coding-agent-git-commit-tool`, `doctree`, `github-gardenning`, `handcrafted-python` | AI 코딩 에이전트 Inner Loop(<2초 피드백)에서 `flake8`+`isort`+`black`+`pylint` 다중 도구 조합은 느리고 설정이 분산되는 반면, Ruff 하나로 전체 PEP 규칙을 즉각 강제할 수 있다.… | [카드](./catalog/tech-stack/ruff.md) · [공식문서](https://docs.astral.sh/ruff/) · [GitHub](https://github.com/astral-sh/ruff) |
| `adopt` | **actions/setup-python** ⚠️ | `v5`, `v7` | `claude-code-agile-hooks`, `github-gardenning`, `omnivim` | 공개 저장소 무료 한도에서 클린 Linux 독립 재현과 무커밋 GitHub Pages 배포를 제공하고, 모든 `uses:`를 40자리 커밋 SHA로 고정해 태그 변조 공급망 공격을 차단한다. / 원격 클라우드 러너는 로컬… | [카드](./catalog/tech-stack/github-actions-core.md) · [공식문서](https://docs.github.com/en/actions) · [GitHub](https://github.com/actions/setup-python) |
| `adopt` | **vulture** ⚠️ | `2.16`, `>=2.14` *(최신 `2.16.0`)* | `dev-toolchain`, `doctree`, `github-gardenning` | 에이전트 반복 리팩터링 과정에서 남기 쉬운 고아 헬퍼 함수와 죽은 분기를 `SWEBOK V4.0a G3` 정적 품질 게이트 단계에서 자동 제거하기 위해 채택했다. / 동적 호출(`getattr`, 플러그인 리플렉션)에서는 오탐이… | [카드](./catalog/tech-stack/vulture.md) · [공식문서](https://github.com/jendrikseipp/vulture#readme) · [GitHub](https://github.com/jendrikseipp/vulture) |
| `adopt` | **coverage** ⚠️ | `7.18.0`, `>=7.0.0` *(최신 `7.18.0`)* | `doctree`, `github-gardenning` | 프로덕션 런타임 의존성(`dependencies = []`)을 0으로 유지하면서도, CI에서 신규 코드가 테스트 없이 누적되는 "사각지대 팽창"을 막기 위해 Python 표준 사실상 도구인 `coverage.py`를 CI 전용으로… | [카드](./catalog/tech-stack/coverage.md) · [공식문서](https://coverage.readthedocs.io/) · [GitHub](https://github.com/nedbat/coveragepy) |
| `adopt` | **actionlint** | `managed` | `dev-toolchain` | 워크플로 YAML 오타를 푸시 후 원격 러너 실패로 발견하는 느린 루프를 없애고, 로컬 `garden verify --with-linters`에서 즉시 차단하기 위해 채택했다(Shift-Left). / 구문·표현식 검증에… | [카드](./catalog/tech-stack/actionlint.md) · [공식문서](https://github.com/rhysd/actionlint/blob/main/docs/usage.md) · [GitHub](https://github.com/rhysd/actionlint) |
| `adopt` | **actionlint** | `v1.7.12` | `dev-toolchain` | 워크플로 YAML 오타를 푸시 후 원격 러너 실패로 발견하는 느린 루프를 없애고, 로컬 `garden verify --with-linters`에서 즉시 차단하기 위해 채택했다(Shift-Left). / 구문·표현식 검증에… | [카드](./catalog/tech-stack/actionlint.md) · [공식문서](https://github.com/rhysd/actionlint/blob/main/docs/usage.md) · [GitHub](https://github.com/rhysd/actionlint) |
| `adopt` | **actionlint-py** | `1.7.12.25` *(최신 `1.7.12.25`)* | `github-gardenning` | 워크플로 YAML 오타를 푸시 후 원격 러너 실패로 발견하는 느린 루프를 없애고, 로컬 `garden verify --with-linters`에서 즉시 차단하기 위해 채택했다(Shift-Left). / 구문·표현식 검증에… | [카드](./catalog/tech-stack/actionlint.md) · [공식문서](https://github.com/rhysd/actionlint/blob/main/docs/usage.md) · [GitHub](https://github.com/rhysd/actionlint) |
| `adopt` | **actions/attest-build-provenance** | `v4.2.2 (4d10147)` | `github-gardenning` | OWASP Top 10 CI/CD Security Risks, OpenSSF Scorecard, SLSA 프레임워크의 3대 표준(지속적 태세 평가 · 시맨틱 SAST · 아티팩트 빌드 증명)을 별도 외부 SaaS 토큰 없이… | [카드](./catalog/tech-stack/github-security-actions.md) · [공식문서](https://docs.github.com/en/actions/security-for-github-actions/using-artifact-attestations) · [GitHub](https://github.com/actions/attest-build-provenance) |
| `adopt` | **actions/configure-pages** | `v6.0.0 (45bfe01)` | `github-gardenning` | 공개 저장소 무료 한도에서 클린 Linux 독립 재현과 무커밋 GitHub Pages 배포를 제공하고, 모든 `uses:`를 40자리 커밋 SHA로 고정해 태그 변조 공급망 공격을 차단한다. / 원격 클라우드 러너는 로컬… | [카드](./catalog/tech-stack/github-actions-core.md) · [공식문서](https://docs.github.com/en/actions) · [GitHub](https://github.com/actions/configure-pages) |
| `adopt` | **actions/deploy-pages** | `v5.0.1 (368f825)` | `github-gardenning` | 공개 저장소 무료 한도에서 클린 Linux 독립 재현과 무커밋 GitHub Pages 배포를 제공하고, 모든 `uses:`를 40자리 커밋 SHA로 고정해 태그 변조 공급망 공격을 차단한다. / 원격 클라우드 러너는 로컬… | [카드](./catalog/tech-stack/github-actions-core.md) · [공식문서](https://docs.github.com/en/actions) · [GitHub](https://github.com/actions/deploy-pages) |
| `adopt` | **actions/download-artifact** | `v8.0.2 (9000827)` | `github-gardenning` | 공개 저장소 무료 한도에서 클린 Linux 독립 재현과 무커밋 GitHub Pages 배포를 제공하고, 모든 `uses:`를 40자리 커밋 SHA로 고정해 태그 변조 공급망 공격을 차단한다. / 원격 클라우드 러너는 로컬… | [카드](./catalog/tech-stack/github-actions-core.md) · [공식문서](https://docs.github.com/en/actions) · [GitHub](https://github.com/actions/download-artifact) |
| `adopt` | **actions/upload-artifact** | `v7.0.2 (cf430e0)` | `github-gardenning` | 공개 저장소 무료 한도에서 클린 Linux 독립 재현과 무커밋 GitHub Pages 배포를 제공하고, 모든 `uses:`를 40자리 커밋 SHA로 고정해 태그 변조 공급망 공격을 차단한다. / 원격 클라우드 러너는 로컬… | [카드](./catalog/tech-stack/github-actions-core.md) · [공식문서](https://docs.github.com/en/actions) · [GitHub](https://github.com/actions/upload-artifact) |
| `adopt` | **actions/upload-pages-artifact** | `v5.0.0 (fc324d3)` | `github-gardenning` | 공개 저장소 무료 한도에서 클린 Linux 독립 재현과 무커밋 GitHub Pages 배포를 제공하고, 모든 `uses:`를 40자리 커밋 SHA로 고정해 태그 변조 공급망 공격을 차단한다. / 원격 클라우드 러너는 로컬… | [카드](./catalog/tech-stack/github-actions-core.md) · [공식문서](https://docs.github.com/en/actions) · [GitHub](https://github.com/actions/upload-pages-artifact) |
| `adopt` | **build** | `1.6.1` *(최신 `1.6.1`)* | `github-gardenning` | 《Continuous Delivery》(Humble & Farley)의 "한 번 빌드한 아티팩트를 그대로 검증(Build Once)" 원칙을 구현하기 위해 채택했다. / CI `package-and-attest` 단계에서만… | [카드](./catalog/tech-stack/pypa-build.md) · [공식문서](https://build.pypa.io/en/stable/) · [GitHub](https://github.com/pypa/build) |
| `adopt` | **github/codeql-action** | `v4 (8195958)` | `github-gardenning` | OWASP Top 10 CI/CD Security Risks, OpenSSF Scorecard, SLSA 프레임워크의 3대 표준(지속적 태세 평가 · 시맨틱 SAST · 아티팩트 빌드 증명)을 별도 외부 SaaS 토큰 없이… | [카드](./catalog/tech-stack/github-security-actions.md) · [공식문서](https://docs.github.com/en/actions/security-for-github-actions/using-artifact-attestations) · [GitHub](https://github.com/github/codeql-action) |
| `adopt` | **gitleaks** | `managed` | `dev-toolchain` | 공개 GitHub 저장소 특성상 시크릿 1건 유출도 즉시 사고로 이어진다. 로컬(`garden verify --with-linters`)과 원격 CI(`gitleaks/gitleaks-action`, 40자리 SHA 핀) 이중… | [카드](./catalog/tech-stack/gitleaks.md) · [공식문서](https://gitleaks.io/) · [GitHub](https://github.com/gitleaks/gitleaks) |
| `adopt` | **gitleaks** | `v8.30.1` | `dev-toolchain` | 공개 GitHub 저장소 특성상 시크릿 1건 유출도 즉시 사고로 이어진다. 로컬(`garden verify --with-linters`)과 원격 CI(`gitleaks/gitleaks-action`, 40자리 SHA 핀) 이중… | [카드](./catalog/tech-stack/gitleaks.md) · [공식문서](https://gitleaks.io/) · [GitHub](https://github.com/gitleaks/gitleaks) |
| `adopt` | **gitleaks/gitleaks-action** | `v3.0.0 (e0c47f4)` | `github-gardenning` | 공개 GitHub 저장소 특성상 시크릿 1건 유출도 즉시 사고로 이어진다. 로컬(`garden verify --with-linters`)과 원격 CI(`gitleaks/gitleaks-action`, 40자리 SHA 핀) 이중… | [카드](./catalog/tech-stack/gitleaks.md) · [공식문서](https://gitleaks.io/) · [GitHub](https://github.com/gitleaks/gitleaks-action) |
| `adopt` | **mypy** | `2.4.1`, `configured` *(최신 `2.4.1`)* | `github-gardenning` | `pyright`는 빠르고 Pylance와 일치하지만 Node.js 런타임 의존성을 동반한다. Python 단일 스택과 `pyproject.toml` `[tool.mypy]` 통일성을 위해 `mypy`를 채택했다. / 최신… | [카드](./catalog/tech-stack/mypy.md) · [공식문서](https://mypy.readthedocs.io/en/stable/) · [GitHub](https://github.com/python/mypy) |
| `adopt` | **ossf/scorecard-action** | `v2.6.0 (23f22cd)` | `github-gardenning` | OWASP Top 10 CI/CD Security Risks, OpenSSF Scorecard, SLSA 프레임워크의 3대 표준(지속적 태세 평가 · 시맨틱 SAST · 아티팩트 빌드 증명)을 별도 외부 SaaS 토큰 없이… | [카드](./catalog/tech-stack/github-security-actions.md) · [공식문서](https://docs.github.com/en/actions/security-for-github-actions/using-artifact-attestations) · [GitHub](https://github.com/ossf/scorecard-action) |
| `adopt` | **ruff** | `managed` | `dev-toolchain` | AI 코딩 에이전트 Inner Loop(<2초 피드백)에서 `flake8`+`isort`+`black`+`pylint` 다중 도구 조합은 느리고 설정이 분산되는 반면, Ruff 하나로 전체 PEP 규칙을 즉각 강제할 수 있다.… | [카드](./catalog/tech-stack/ruff.md) · [공식문서](https://docs.astral.sh/ruff/) · [GitHub](https://github.com/astral-sh/ruff) |
| `adopt` | **ruff** | `0.16.5` | `dev-toolchain` | AI 코딩 에이전트 Inner Loop(<2초 피드백)에서 `flake8`+`isort`+`black`+`pylint` 다중 도구 조합은 느리고 설정이 분산되는 반면, Ruff 하나로 전체 PEP 규칙을 즉각 강제할 수 있다.… | [카드](./catalog/tech-stack/ruff.md) · [공식문서](https://docs.astral.sh/ruff/) · [GitHub](https://github.com/astral-sh/ruff) |
| `adopt` | **vulture** | `v2.16` | `dev-toolchain` | 에이전트 반복 리팩터링 과정에서 남기 쉬운 고아 헬퍼 함수와 죽은 분기를 `SWEBOK V4.0a G3` 정적 품질 게이트 단계에서 자동 제거하기 위해 채택했다. / 동적 호출(`getattr`, 플러그인 리플렉션)에서는 오탐이… | [카드](./catalog/tech-stack/vulture.md) · [공식문서](https://github.com/jendrikseipp/vulture#readme) · [GitHub](https://github.com/jendrikseipp/vulture) |
| `adopt` | **zizmor** | `1.33.1` *(최신 `1.33.1`)* | `github-gardenning` | `actionlint`가 YAML 문법과 표현식 타입 오류를 잡는다면, `zizmor`는 CI 공급망 공격면(`persist-credentials: false` 누락 등)을 전문적으로 차단한다. / 오프라인 기본 모드에서는… | [카드](./catalog/tech-stack/zizmor.md) · [공식문서](https://docs.zizmor.sh/) · [GitHub](https://github.com/zizmorcore/zizmor) |

### 런타임 · 언어 실행기 (`runtime`) (`8종`)

| PURL (정규화 키) | 이름 | 버전 | 사용 저장소 | 상태 | 링크 |
| :--- | :--- | :--- | :--- | :---: | :--- |
| `pkg:asdf/python` | Python (3.9 floor · 3.14.11 SSOT) | `3.14.11`, `>=3.11`, `>=3.9` | `central-docs-collector`, `coding-style-refactoring-principles`, `databases`, `dev-toolchain` 외 `12` | `adopt` · `drift` | [카드](./catalog/tech-stack/python.md) · [공식문서](https://docs.python.org/3/) · [GitHub](https://github.com/python/cpython) |
| `pkg:asdf/uv` | uv | `0.12.9` | `dev-toolchain`, `doctree` | `adopt` | [카드](./catalog/tech-stack/uv.md) · [공식문서](https://docs.astral.sh/uv/) · [GitHub](https://github.com/astral-sh/uv) |
| `pkg:asdf/gradle` | gradle | `9.4.1` | `agent-orchestrator`, `dev-toolchain`, `react-next-spring-postgresql-terraform-aws` | `uncurated` | — |
| `pkg:asdf/java` | java | `temurin-25.0.2+10.0.LTS` | `agent-orchestrator`, `dev-toolchain`, `react-next-spring-postgresql-terraform-aws` | `uncurated` | — |
| `pkg:asdf/nodejs` | nodejs | `lts` | `dev-toolchain`, `react-next-spring-postgresql-terraform-aws` | `uncurated` | — |
| `pkg:asdf/golang` | golang | `1.26.1` | `dev-toolchain` | `uncurated` | — |
| `pkg:asdf/pnpm` | pnpm | `10.33.0` | `dev-toolchain` | `uncurated` | — |
| `pkg:asdf/rust` | rust | `1.94.0` | `dev-toolchain` | `uncurated` | — |

### 프레임워크 (`framework`) (`20종`)

| PURL (정규화 키) | 이름 | 버전 | 사용 저장소 | 상태 | 링크 |
| :--- | :--- | :--- | :--- | :---: | :--- |
| `pkg:npm/next` | next | `16.4.3` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [공식문서](https://nextjs.org) · [GitHub](https://github.com/vercel/next.js/issues) |
| `pkg:maven/org.springframework.boot/org.springframework.boot` | org.springframework.boot | `4.1.1` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | — |
| `pkg:maven/org.springframework.boot/spring-boot-starter-actuator` | org.springframework.boot:spring-boot-starter-actuator | `bom-managed` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [공식문서](https://spring.io/projects/spring-boot) · [GitHub](https://github.com/spring-projects/spring-boot) |
| `pkg:maven/org.springframework.boot/spring-boot-starter-actuator-test` | org.springframework.boot:spring-boot-starter-actuator-test | `bom-managed` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [공식문서](https://spring.io/projects/spring-boot) · [GitHub](https://github.com/spring-projects/spring-boot) |
| `pkg:maven/org.springframework.boot/spring-boot-starter-data-jpa` | org.springframework.boot:spring-boot-starter-data-jpa | `bom-managed` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [공식문서](https://spring.io/projects/spring-boot) · [GitHub](https://github.com/spring-projects/spring-boot) |
| `pkg:maven/org.springframework.boot/spring-boot-starter-data-jpa-test` | org.springframework.boot:spring-boot-starter-data-jpa-test | `bom-managed` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [공식문서](https://spring.io/projects/spring-boot) · [GitHub](https://github.com/spring-projects/spring-boot) |
| `pkg:maven/org.springframework.boot/spring-boot-starter-flyway` | org.springframework.boot:spring-boot-starter-flyway | `bom-managed` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [공식문서](https://spring.io/projects/spring-boot) · [GitHub](https://github.com/spring-projects/spring-boot) |
| `pkg:maven/org.springframework.boot/spring-boot-starter-flyway-test` | org.springframework.boot:spring-boot-starter-flyway-test | `bom-managed` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [공식문서](https://spring.io/projects/spring-boot) · [GitHub](https://github.com/spring-projects/spring-boot) |
| `pkg:maven/org.springframework.boot/spring-boot-starter-security` | org.springframework.boot:spring-boot-starter-security | `bom-managed` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [공식문서](https://spring.io/projects/spring-boot) · [GitHub](https://github.com/spring-projects/spring-boot) |
| `pkg:maven/org.springframework.boot/spring-boot-starter-security-oauth2-client` | org.springframework.boot:spring-boot-starter-security-oauth2-client | `bom-managed` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [공식문서](https://spring.io/projects/spring-boot) · [GitHub](https://github.com/spring-projects/spring-boot) |
| `pkg:maven/org.springframework.boot/spring-boot-starter-security-oauth2-resource-server` | org.springframework.boot:spring-boot-starter-security-oauth2-resource-server | `bom-managed` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [공식문서](https://spring.io/projects/spring-boot) · [GitHub](https://github.com/spring-projects/spring-boot) |
| `pkg:maven/org.springframework.boot/spring-boot-starter-security-test` | org.springframework.boot:spring-boot-starter-security-test | `bom-managed` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [공식문서](https://spring.io/projects/spring-boot) · [GitHub](https://github.com/spring-projects/spring-boot) |
| `pkg:maven/org.springframework.boot/spring-boot-starter-session-jdbc` | org.springframework.boot:spring-boot-starter-session-jdbc | `bom-managed` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [공식문서](https://spring.io/projects/spring-boot) · [GitHub](https://github.com/spring-projects/spring-boot) |
| `pkg:maven/org.springframework.boot/spring-boot-starter-validation` | org.springframework.boot:spring-boot-starter-validation | `bom-managed` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [공식문서](https://spring.io/projects/spring-boot) · [GitHub](https://github.com/spring-projects/spring-boot) |
| `pkg:maven/org.springframework.boot/spring-boot-starter-validation-test` | org.springframework.boot:spring-boot-starter-validation-test | `bom-managed` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [공식문서](https://spring.io/projects/spring-boot) · [GitHub](https://github.com/spring-projects/spring-boot) |
| `pkg:maven/org.springframework.boot/spring-boot-starter-webmvc` | org.springframework.boot:spring-boot-starter-webmvc | `bom-managed` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [공식문서](https://spring.io/projects/spring-boot) · [GitHub](https://github.com/spring-projects/spring-boot) |
| `pkg:maven/org.springframework.boot/spring-boot-starter-webmvc-test` | org.springframework.boot:spring-boot-starter-webmvc-test | `bom-managed` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [공식문서](https://spring.io/projects/spring-boot) · [GitHub](https://github.com/spring-projects/spring-boot) |
| `pkg:maven/org.springframework.boot/spring-boot-testcontainers` | org.springframework.boot:spring-boot-testcontainers | `bom-managed` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [공식문서](https://spring.io/projects/spring-boot) · [GitHub](https://github.com/spring-projects/spring-boot) |
| `pkg:npm/react` | react | `19.3.0` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [공식문서](https://react.dev/) · [GitHub](https://github.com/react/react/issues) |
| `pkg:npm/react-dom` | react-dom | `19.3.0` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [공식문서](https://react.dev/) · [GitHub](https://github.com/react/react/issues) |

### 라이브러리 (`library`) (`40종`)

| PURL (정규화 키) | 이름 | 버전 | 사용 저장소 | 상태 | 링크 |
| :--- | :--- | :--- | :--- | :---: | :--- |
| `pkg:pypi/setuptools` | setuptools | `>=61.0`, `>=77.0`, `configured` | `doctree`, `github-gardenning`, `handcrafted-python` | `adopt` · `drift` | [카드](./catalog/tech-stack/setuptools.md) · [공식문서](https://setuptools.pypa.io/en/latest/) · [GitHub](https://github.com/pypa/setuptools) |
| `pkg:pypi/pytest` | pytest | `>=7.0.0`, `>=8.0.0`, `ci-latest` 외 `1` | `claude-code-agile-hooks`, `doctree`, `handcrafted-python` | `uncurated` · `drift` | [공식문서](https://docs.pytest.org/en/latest/) · [GitHub](https://github.com/pytest-dev/pytest) |
| `pkg:maven/org.junit.platform/junit-platform-launcher` | org.junit.platform:junit-platform-launcher | `bom-managed` | `agent-orchestrator`, `react-next-spring-postgresql-terraform-aws` | `uncurated` | [공식문서](https://junit.org/) · [GitHub](https://github.com/junit-team/junit-framework) |
| `pkg:pypi/pytest-cov` | pytest-cov | `>=5.0.0`, `ci-latest` | `claude-code-agile-hooks`, `doctree` | `uncurated` | [공식문서](https://pytest-cov.readthedocs.io/) · [GitHub](https://github.com/pytest-dev/pytest-cov/issues) |
| `pkg:npm/@base-ui/react` | @base-ui/react | `^1.9.0` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [공식문서](https://base-ui.com) · [GitHub](https://github.com/mui/base-ui/issues) |
| `pkg:npm/@tanstack/react-query` | @tanstack/react-query | `^5.104.2` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [공식문서](https://tanstack.com/query) |
| `pkg:npm/class-variance-authority` | class-variance-authority | `^0.7.1` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [GitHub](https://github.com/joe-bell/cva#readme) |
| `pkg:npm/cn` | cn | `^0.4.0` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [GitHub](https://github.com/shadcn-ui/cn#readme) |
| `pkg:maven/com.googlecode.libphonenumber/libphonenumber` | com.googlecode.libphonenumber:libphonenumber | `9.0.41` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [공식문서](https://github.com/google/libphonenumber/) · [GitHub](https://github.com/google/libphonenumber) |
| `pkg:maven/com.networknt/json-schema-validator` | com.networknt:json-schema-validator | `3.0.9` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [공식문서](https://github.com/networknt/json-schema-validator) · [GitHub](https://github.com/networknt/json-schema-validator.git) |
| `pkg:pypi/google-api-python-client` | google-api-python-client | `>=2.0.0` | `doctree` | `uncurated` | [GitHub](https://github.com/googleapis/google-api-python-client) |
| `pkg:pypi/google-auth-httplib2` | google-auth-httplib2 | `>=0.1.0` | `doctree` | `uncurated` | [GitHub](https://github.com/googleapis/google-cloud-python) |
| `pkg:pypi/google-auth-oauthlib` | google-auth-oauthlib | `>=1.0.0` | `doctree` | `uncurated` | [GitHub](https://github.com/googleapis/google-cloud-python) |
| `pkg:maven/io.swagger.core.v3/swagger-annotations-jakarta` | io.swagger.core.v3:swagger-annotations-jakarta | `2.2.55` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [공식문서](https://github.com/swagger-api/swagger-core) · [GitHub](https://github.com/swagger-api/swagger-core) |
| `pkg:cpp/libbpf` | libbpf | `system` | `ebpf-wire-to-code-tracer` | `uncurated` | — |
| `pkg:cpp/libelf` | libelf | `system` | `ebpf-wire-to-code-tracer` | `uncurated` | — |
| `pkg:cpp/libpthread` | libpthread | `system` | `ebpf-wire-to-code-tracer` | `uncurated` | — |
| `pkg:cpp/libz` | libz | `system` | `ebpf-wire-to-code-tracer` | `uncurated` | — |
| `pkg:npm/lucide-react` | lucide-react | `^1.55.0` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [공식문서](https://lucide.dev) · [GitHub](https://github.com/lucide-icons/lucide/issues) |
| `pkg:maven/net.javacrumbs.shedlock/shedlock-provider-jdbc-template` | net.javacrumbs.shedlock:shedlock-provider-jdbc-template | `7.10.1` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [GitHub](https://github.com/lukas-krecan/ShedLock) |
| `pkg:maven/net.javacrumbs.shedlock/shedlock-spring` | net.javacrumbs.shedlock:shedlock-spring | `7.10.1` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [GitHub](https://github.com/lukas-krecan/ShedLock) |
| `pkg:maven/org.flywaydb/flyway-database-postgresql` | org.flywaydb:flyway-database-postgresql | `bom-managed` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [공식문서](https://flywaydb.org) · [GitHub](https://github.com/flyway/flyway) |
| `pkg:maven/org.junit.jupiter/junit-jupiter` | org.junit.jupiter:junit-jupiter | `bom-managed` | `agent-orchestrator` | `uncurated` | [공식문서](https://junit.org/) · [GitHub](https://github.com/junit-team/junit-framework) |
| `pkg:maven/org.junit.jupiter/junit-jupiter-params` | org.junit.jupiter:junit-jupiter-params | `bom-managed` | `agent-orchestrator` | `uncurated` | [공식문서](https://junit.org/) · [GitHub](https://github.com/junit-team/junit-framework) |
| `pkg:maven/org.postgresql/postgresql` | org.postgresql:postgresql | `bom-managed` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [공식문서](https://jdbc.postgresql.org) · [GitHub](https://github.com/pgjdbc/pgjdbc) |
| `pkg:maven/org.springdoc/springdoc-openapi-starter-webmvc-api` | org.springdoc:springdoc-openapi-starter-webmvc-api | `3.2.0` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [공식문서](https://springdoc.org/) |
| `pkg:maven/org.testcontainers/testcontainers-junit-jupiter` | org.testcontainers:testcontainers-junit-jupiter | `bom-managed` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [공식문서](https://java.testcontainers.org) · [GitHub](https://github.com/testcontainers/testcontainers-java) |
| `pkg:maven/org.testcontainers/testcontainers-minio` | org.testcontainers:testcontainers-minio | `bom-managed` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [공식문서](https://java.testcontainers.org) · [GitHub](https://github.com/testcontainers/testcontainers-java) |
| `pkg:maven/org.testcontainers/testcontainers-postgresql` | org.testcontainers:testcontainers-postgresql | `bom-managed` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [공식문서](https://java.testcontainers.org) · [GitHub](https://github.com/testcontainers/testcontainers-java) |
| `pkg:maven/org.wiremock/wiremock-standalone` | org.wiremock:wiremock-standalone | `3.13.2` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [공식문서](https://wiremock.org) · [GitHub](https://github.com/wiremock/wiremock) |
| `pkg:pypi/pytest-bdd` | pytest-bdd | `>=8.0.0` | `doctree` | `uncurated` | [공식문서](https://pytest-bdd.readthedocs.io/) · [GitHub](https://github.com/pytest-dev/pytest-bdd) |
| `pkg:pypi/pytest-html` | pytest-html | `>=4.0.0` | `doctree` | `uncurated` | [GitHub](https://github.com/pytest-dev/pytest-html) |
| `pkg:pypi/python-dotenv` | python-dotenv | `>=1.0.0` | `doctree` | `uncurated` | [GitHub](https://github.com/theskumar/python-dotenv) |
| `pkg:pypi/pyyaml` | pyyaml | `>=6.0` | `doctree` | `uncurated` | [공식문서](https://pyyaml.org/wiki/PyYAMLDocumentation) · [GitHub](https://github.com/yaml/pyyaml) |
| `pkg:pypi/rich` | rich | `>=13.0.0` | `doctree` | `uncurated` | [공식문서](https://rich.readthedocs.io/en/latest/) · [GitHub](https://github.com/Textualize/rich) |
| `pkg:npm/shadcn` | shadcn | `^4.21.4` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [공식문서](https://ui.shadcn.com) · [GitHub](https://github.com/shadcn-ui/ui/issues) |
| `pkg:maven/software.amazon.awssdk/pinpointsmsvoicev2` | software.amazon.awssdk:pinpointsmsvoicev2 | `bom-managed` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [공식문서](https://aws.amazon.com/sdkforjava) · [GitHub](https://github.com/aws/aws-sdk-java-v2) |
| `pkg:maven/software.amazon.awssdk/s3` | software.amazon.awssdk:s3 | `bom-managed` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [공식문서](https://aws.amazon.com/sdkforjava) · [GitHub](https://github.com/aws/aws-sdk-java-v2) |
| `pkg:maven/software.amazon.awssdk/url-connection-client` | software.amazon.awssdk:url-connection-client | `bom-managed` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [공식문서](https://aws.amazon.com/sdkforjava) · [GitHub](https://github.com/aws/aws-sdk-java-v2) |
| `pkg:npm/tw-animate-css` | tw-animate-css | `^1.4.0` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [GitHub](https://github.com/Wombosvideo/tw-animate-css#readme) |

### CLI · 개발 도구 (`cli`) (`62종`)

| PURL (정규화 키) | 이름 | 버전 | 사용 저장소 | 상태 | 링크 |
| :--- | :--- | :--- | :--- | :---: | :--- |
| `pkg:brew/asdf` | asdf | `managed` | `dev-toolchain` | `adopt` | [카드](./catalog/tech-stack/asdf.md) · [공식문서](https://asdf-vm.com/) · [GitHub](https://github.com/asdf-vm/asdf) |
| `pkg:github/asdf-vm/asdf` | asdf | `v0.20.0` | `dev-toolchain` | `adopt` | [카드](./catalog/tech-stack/asdf.md) · [공식문서](https://asdf-vm.com/) · [GitHub](https://github.com/asdf-vm/asdf) |
| `pkg:github/mrlesk/backlog.md` | Backlog.md | `v1.55.3` | `dev-toolchain` | `uncurated` | [GitHub](https://github.com/MrLesk/Backlog.md) |
| `pkg:oss/backlog.md` | Backlog.md | `v1.55.3` | `doctree` | `uncurated` | — |
| `pkg:brew/bat` | bat | `managed` | `dev-toolchain` | `uncurated` | — |
| `pkg:github/sharkdp/bat` | bat | `v0.26.1` | `dev-toolchain` | `uncurated` | [GitHub](https://github.com/sharkdp/bat) |
| `pkg:github/iovisor/bcc` | bcc | `v0.34.0` | `dev-toolchain` | `uncurated` | [GitHub](https://github.com/iovisor/bcc) |
| `pkg:oss/bcc` | bcc | `v0.34.0` | `ebpf-wire-to-code-tracer` | `uncurated` | — |
| `pkg:github/libbpf/bpftool` | bpftool | `v7.8.1` | `dev-toolchain` | `uncurated` | [GitHub](https://github.com/libbpf/bpftool) |
| `pkg:oss/bpftool` | bpftool | `v7.8.1` | `ebpf-wire-to-code-tracer` | `uncurated` | — |
| `pkg:brew/btop` | btop | `managed` | `dev-toolchain` | `uncurated` | — |
| `pkg:github/aristocratos/btop` | btop | `v1.4.7` | `dev-toolchain` | `uncurated` | [GitHub](https://github.com/aristocratos/btop) |
| `pkg:brew/checkov` | checkov | `managed` | `dev-toolchain` | `uncurated` | — |
| `pkg:brew/conftest` | conftest | `managed` | `dev-toolchain` | `uncurated` | — |
| `pkg:brew/docker-compose` | docker-compose | `managed` | `dev-toolchain` | `uncurated` | — |
| `pkg:github/junegunn/fzf` | fzf | `v0.74.5` | `dev-toolchain` | `uncurated` | [GitHub](https://github.com/junegunn/fzf) |
| `pkg:brew/gh` | gh | `managed` | `dev-toolchain` | `uncurated` | — |
| `pkg:github/cli/cli` | gh | `v2.102.0` | `dev-toolchain` | `uncurated` | [GitHub](https://github.com/cli/cli) |
| `pkg:github/google/googletest` | googletest | `v1.15.2` | `dev-toolchain` | `uncurated` | [GitHub](https://github.com/google/googletest) |
| `pkg:oss/googletest` | googletest | `v1.15.2` | `handcrafted-cpp` | `uncurated` | — |
| `pkg:brew/hyperfine` | hyperfine | `managed` | `dev-toolchain` | `uncurated` | — |
| `pkg:github/jetbrains/ideavim` | ideavim | `2.21.0` | `dev-toolchain` | `uncurated` | [GitHub](https://github.com/JetBrains/ideavim) |
| `pkg:oss/ideavim` | ideavim | `2.21.0` | `omnivim` | `uncurated` | — |
| `pkg:brew/infracost` | infracost | `managed` | `dev-toolchain` | `uncurated` | — |
| `pkg:github/jqlang/jq` | jq | `jq-1.7.1` | `dev-toolchain` | `uncurated` | [GitHub](https://github.com/jqlang/jq) |
| `pkg:oss/jq` | jq | `jq-1.7.1` | `claude-code-agile-hooks` | `uncurated` | — |
| `pkg:brew/k3d` | k3d | `managed` | `dev-toolchain` | `uncurated` | — |
| `pkg:brew/k6` | k6 | `managed` | `dev-toolchain` | `uncurated` | — |
| `pkg:brew/kubeconform` | kubeconform | `managed` | `dev-toolchain` | `uncurated` | — |
| `pkg:github/libbpf/libbpf` | libbpf | `v1.8.0` | `dev-toolchain` | `uncurated` | [GitHub](https://github.com/libbpf/libbpf) |
| `pkg:oss/libbpf` | libbpf | `v1.8.0` | `ebpf-wire-to-code-tracer` | `uncurated` | — |
| `pkg:brew/neovim` | neovim | `managed` | `dev-toolchain` | `uncurated` | — |
| `pkg:github/neovim/neovim` | neovim | `v0.12.5` | `dev-toolchain` | `uncurated` | [GitHub](https://github.com/neovim/neovim) |
| `pkg:oss/neovim` | neovim | `v0.12.5` | `omnivim` | `uncurated` | — |
| `pkg:github/ohmyzsh/ohmyzsh` | ohmyzsh | `master` | `dev-toolchain` | `uncurated` | [GitHub](https://github.com/ohmyzsh/ohmyzsh) |
| `pkg:brew/podman` | podman | `managed` | `dev-toolchain` | `uncurated` | — |
| `pkg:brew/ripgrep` | ripgrep | `managed` | `dev-toolchain` | `uncurated` | — |
| `pkg:github/burntsushi/ripgrep` | ripgrep | `15.2.0` | `dev-toolchain` | `uncurated` | [GitHub](https://github.com/BurntSushi/ripgrep) |
| `pkg:brew/shellcheck` | shellcheck | `managed` | `dev-toolchain` | `uncurated` | — |
| `pkg:brew/shfmt` | shfmt | `managed` | `dev-toolchain` | `uncurated` | — |
| `pkg:brew/sqlfluff` | sqlfluff | `managed` | `dev-toolchain` | `uncurated` | — |
| `pkg:brew/terraform` | terraform | `managed` | `dev-toolchain` | `uncurated` | — |
| `pkg:brew/terraform-docs` | terraform-docs | `managed` | `dev-toolchain` | `uncurated` | — |
| `pkg:cask/tflint` | tflint | `managed` | `dev-toolchain` | `uncurated` | — |
| `pkg:brew/tig` | tig | `managed` | `dev-toolchain` | `uncurated` | — |
| `pkg:github/jonas/tig` | tig | `tig-2.6.1` | `dev-toolchain` | `uncurated` | [GitHub](https://github.com/jonas/tig) |
| `pkg:brew/tlrc` | tlrc | `managed` | `dev-toolchain` | `uncurated` | — |
| `pkg:github/tldr-pages/tlrc` | tlrc | `v1.13.1` | `dev-toolchain` | `uncurated` | [GitHub](https://github.com/tldr-pages/tlrc) |
| `pkg:brew/tmux` | tmux | `managed` | `dev-toolchain` | `uncurated` | — |
| `pkg:github/tmux/tmux` | tmux | `3.7c` | `dev-toolchain` | `uncurated` | [GitHub](https://github.com/tmux/tmux) |
| `pkg:brew/tmuxinator` | tmuxinator | `managed` | `dev-toolchain` | `uncurated` | — |
| `pkg:github/tmuxinator/tmuxinator` | tmuxinator | `v3.4.1` | `dev-toolchain` | `uncurated` | [GitHub](https://github.com/tmuxinator/tmuxinator) |
| `pkg:brew/tokei` | tokei | `managed` | `dev-toolchain` | `uncurated` | — |
| `pkg:github/xampprocky/tokei` | tokei | `v14.0.0` | `dev-toolchain` | `uncurated` | [GitHub](https://github.com/XAMPPRocky/tokei) |
| `pkg:brew/trivy` | trivy | `managed` | `dev-toolchain` | `uncurated` | — |
| `pkg:brew/vim` | vim | `managed` | `dev-toolchain` | `uncurated` | — |
| `pkg:github/vim/vim` | vim | `v9.2.1000` | `dev-toolchain` | `uncurated` | [GitHub](https://github.com/vim/vim) |
| `pkg:oss/vim` | vim | `v9.2.1000` | `omnivim` | `uncurated` | — |
| `pkg:github/mikefarah/yq` | yq | `v4.54.1` | `dev-toolchain` | `uncurated` | [GitHub](https://github.com/mikefarah/yq) |
| `pkg:oss/yq` | yq | `v4.54.1` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | — |
| `pkg:github/zsh-users/zsh-autosuggestions` | zsh-autosuggestions | `v0.7.1` | `dev-toolchain` | `uncurated` | [GitHub](https://github.com/zsh-users/zsh-autosuggestions) |
| `pkg:github/zsh-users/zsh-syntax-highlighting` | zsh-syntax-highlighting | `0.8.0` | `dev-toolchain` | `uncurated` | [GitHub](https://github.com/zsh-users/zsh-syntax-highlighting) |

### 인프라 · IaC (`infra`) (`20종`)

| PURL (정규화 키) | 이름 | 버전 | 사용 저장소 | 상태 | 링크 |
| :--- | :--- | :--- | :--- | :---: | :--- |
| `pkg:oss/docker-compose` | docker-compose | `v5.6.1` | `databases`, `react-next-spring-postgresql-terraform-aws` | `uncurated` | — |
| `pkg:oss/podman` | podman | `v6.1.4` | `databases`, `react-next-spring-postgresql-terraform-aws` | `uncurated` | — |
| `pkg:github/bridgecrewio/checkov` | checkov | `3.3.10` | `dev-toolchain` | `uncurated` | [GitHub](https://github.com/bridgecrewio/checkov) |
| `pkg:github/open-policy-agent/conftest` | conftest | `v0.69.0` | `dev-toolchain` | `uncurated` | [GitHub](https://github.com/open-policy-agent/conftest) |
| `pkg:github/docker/compose` | docker-compose | `v5.6.1` | `dev-toolchain` | `uncurated` | [GitHub](https://github.com/docker/compose) |
| `pkg:terraform/hashicorp/aws` | hashicorp/aws | `unspecified` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | — |
| `pkg:github/infracost/infracost` | infracost | `v0.10.47` | `dev-toolchain` | `uncurated` | [GitHub](https://github.com/infracost/infracost) |
| `pkg:oss/infracost` | infracost | `v0.10.47` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | — |
| `pkg:github/k3d-io/k3d` | k3d | `v5.9.0` | `dev-toolchain` | `uncurated` | [GitHub](https://github.com/k3d-io/k3d) |
| `pkg:oss/k3s` | k3s | `v1.36.4+k3s1` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | — |
| `pkg:github/grafana/k6` | k6 | `v2.2.0` | `dev-toolchain` | `uncurated` | [GitHub](https://github.com/grafana/k6) |
| `pkg:github/yannh/kubeconform` | kubeconform | `v0.8.0` | `dev-toolchain` | `uncurated` | [GitHub](https://github.com/yannh/kubeconform) |
| `pkg:oss/kubeconform` | kubeconform | `v0.8.0` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | — |
| `pkg:github/containers/podman` | podman | `v6.1.4` | `dev-toolchain` | `uncurated` | [GitHub](https://github.com/containers/podman) |
| `pkg:github/hashicorp/terraform` | terraform | `v1.16.0` | `dev-toolchain` | `uncurated` | [GitHub](https://github.com/hashicorp/terraform) |
| `pkg:oss/terraform` | terraform | `v1.16.0` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | — |
| `pkg:terraform/hashicorp/terraform` | terraform | `>= 1.10` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | — |
| `pkg:github/terraform-docs/terraform-docs` | terraform-docs | `v0.24.0` | `dev-toolchain` | `uncurated` | [GitHub](https://github.com/terraform-docs/terraform-docs) |
| `pkg:github/terraform-linters/tflint` | tflint | `v0.64.0` | `dev-toolchain` | `uncurated` | [GitHub](https://github.com/terraform-linters/tflint) |
| `pkg:github/aquasecurity/trivy` | trivy | `v0.74.0` | `dev-toolchain` | `uncurated` | [GitHub](https://github.com/aquasecurity/trivy) |

### 컨테이너 이미지 (`container`) (`6종`)

| PURL (정규화 키) | 이름 | 버전 | 사용 저장소 | 상태 | 링크 |
| :--- | :--- | :--- | :--- | :---: | :--- |
| `pkg:oci/cgr.dev/chainguard/minio@sha256` | cgr.dev/chainguard/minio@sha256 | `7df55d002b698e4494a131b848dd553361bbe58b7e19f62d9623c29af1ba9ccf` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | — |
| `pkg:oci/docker.io/library/postgres@18-alpine` | docker.io/library/postgres | `18-alpine@sha256:10a5c69a83035ab5239f5620d708520e8b28f5aa1f2b20143e6024532edadfb5` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | — |
| `pkg:oci/docker.io/library/sonarqube@26.10.0.133078-community` | docker.io/library/sonarqube | `26.10.0.133078-community@sha256:aa0d41212704d1ed35f7ae3b49886b39f639590baf8020cdb191c2a2eb8f9eae` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | — |
| `pkg:oci/eclipse-temurin` | eclipse-temurin | `25-jdk`, `25-jre` | `react-next-spring-postgresql-terraform-aws` | `uncurated` · `drift` | — |
| `pkg:oci/postgres` | postgres | `18-alpine` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | — |
| `pkg:oci/rockylinux` | rockylinux | `9` | `ebpf-wire-to-code-tracer` | `uncurated` | — |

### CI/CD · 정적 분석 · 품질 도구 (`ci-tool`) (`74종`)

| PURL (정규화 키) | 이름 | 버전 | 사용 저장소 | 상태 | 링크 |
| :--- | :--- | :--- | :--- | :---: | :--- |
| `pkg:github/actions/checkout` | actions/checkout | `v4`, `v7`, `v7.0.1 (3d3c42e)` | `claude-code-agile-hooks`, `coding-agent-git-commit-tool`, `dev-toolchain`, `github-gardenning` 외 `2` | `adopt` · `drift` | [카드](./catalog/tech-stack/github-actions-core.md) · [공식문서](https://docs.github.com/en/actions) · [GitHub](https://github.com/actions/checkout) |
| `pkg:pypi/ruff` | ruff | `0.17.7`, `>=0.1.0`, `>=0.8.0` 외 `2` | `coding-agent-git-commit-tool`, `doctree`, `github-gardenning`, `handcrafted-python` | `adopt` · `drift` | [카드](./catalog/tech-stack/ruff.md) · [공식문서](https://docs.astral.sh/ruff/) · [GitHub](https://github.com/astral-sh/ruff) |
| `pkg:github/actions/setup-python` | actions/setup-python | `v5`, `v7`, `v7.1.0 (6d4fd22)` | `claude-code-agile-hooks`, `github-gardenning`, `omnivim` | `adopt` · `drift` | [카드](./catalog/tech-stack/github-actions-core.md) · [공식문서](https://docs.github.com/en/actions) · [GitHub](https://github.com/actions/setup-python) |
| `pkg:pypi/vulture` | vulture | `2.16`, `>=2.14`, `configured` 외 `1` | `dev-toolchain`, `doctree`, `github-gardenning` | `adopt` · `drift` | [카드](./catalog/tech-stack/vulture.md) · [공식문서](https://github.com/jendrikseipp/vulture#readme) · [GitHub](https://github.com/jendrikseipp/vulture) |
| `pkg:pypi/coverage` | coverage | `7.18.0`, `>=7.0.0` | `doctree`, `github-gardenning` | `adopt` · `drift` | [카드](./catalog/tech-stack/coverage.md) · [공식문서](https://coverage.readthedocs.io/) · [GitHub](https://github.com/nedbat/coveragepy) |
| `pkg:brew/actionlint` | actionlint | `managed` | `dev-toolchain` | `adopt` | [카드](./catalog/tech-stack/actionlint.md) · [공식문서](https://github.com/rhysd/actionlint/blob/main/docs/usage.md) · [GitHub](https://github.com/rhysd/actionlint) |
| `pkg:github/rhysd/actionlint` | actionlint | `v1.7.12` | `dev-toolchain` | `adopt` | [카드](./catalog/tech-stack/actionlint.md) · [공식문서](https://github.com/rhysd/actionlint/blob/main/docs/usage.md) · [GitHub](https://github.com/rhysd/actionlint) |
| `pkg:pypi/actionlint-py` | actionlint-py | `1.7.12.25` | `github-gardenning` | `adopt` | [카드](./catalog/tech-stack/actionlint.md) · [공식문서](https://github.com/rhysd/actionlint/blob/main/docs/usage.md) · [GitHub](https://github.com/rhysd/actionlint) |
| `pkg:github/actions/attest-build-provenance` | actions/attest-build-provenance | `v4.2.2 (4d10147)` | `github-gardenning` | `adopt` | [카드](./catalog/tech-stack/github-security-actions.md) · [공식문서](https://docs.github.com/en/actions/security-for-github-actions/using-artifact-attestations) · [GitHub](https://github.com/actions/attest-build-provenance) |
| `pkg:github/actions/configure-pages` | actions/configure-pages | `v6.0.0 (45bfe01)` | `github-gardenning` | `adopt` | [카드](./catalog/tech-stack/github-actions-core.md) · [공식문서](https://docs.github.com/en/actions) · [GitHub](https://github.com/actions/configure-pages) |
| `pkg:github/actions/deploy-pages` | actions/deploy-pages | `v5.0.1 (368f825)` | `github-gardenning` | `adopt` | [카드](./catalog/tech-stack/github-actions-core.md) · [공식문서](https://docs.github.com/en/actions) · [GitHub](https://github.com/actions/deploy-pages) |
| `pkg:github/actions/download-artifact` | actions/download-artifact | `v8.0.2 (9000827)` | `github-gardenning` | `adopt` | [카드](./catalog/tech-stack/github-actions-core.md) · [공식문서](https://docs.github.com/en/actions) · [GitHub](https://github.com/actions/download-artifact) |
| `pkg:github/actions/upload-artifact` | actions/upload-artifact | `v7.0.2 (cf430e0)` | `github-gardenning` | `adopt` | [카드](./catalog/tech-stack/github-actions-core.md) · [공식문서](https://docs.github.com/en/actions) · [GitHub](https://github.com/actions/upload-artifact) |
| `pkg:github/actions/upload-pages-artifact` | actions/upload-pages-artifact | `v5.0.0 (fc324d3)` | `github-gardenning` | `adopt` | [카드](./catalog/tech-stack/github-actions-core.md) · [공식문서](https://docs.github.com/en/actions) · [GitHub](https://github.com/actions/upload-pages-artifact) |
| `pkg:pypi/build` | build | `1.6.1` | `github-gardenning` | `adopt` | [카드](./catalog/tech-stack/pypa-build.md) · [공식문서](https://build.pypa.io/en/stable/) · [GitHub](https://github.com/pypa/build) |
| `pkg:github/github/codeql-action` | github/codeql-action | `v4 (8195958)` | `github-gardenning` | `adopt` | [카드](./catalog/tech-stack/github-security-actions.md) · [공식문서](https://docs.github.com/en/actions/security-for-github-actions/using-artifact-attestations) · [GitHub](https://github.com/github/codeql-action) |
| `pkg:brew/gitleaks` | gitleaks | `managed` | `dev-toolchain` | `adopt` | [카드](./catalog/tech-stack/gitleaks.md) · [공식문서](https://gitleaks.io/) · [GitHub](https://github.com/gitleaks/gitleaks) |
| `pkg:github/gitleaks/gitleaks` | gitleaks | `v8.30.1` | `dev-toolchain` | `adopt` | [카드](./catalog/tech-stack/gitleaks.md) · [공식문서](https://gitleaks.io/) · [GitHub](https://github.com/gitleaks/gitleaks) |
| `pkg:github/gitleaks/gitleaks-action` | gitleaks/gitleaks-action | `v3.0.0 (e0c47f4)` | `github-gardenning` | `adopt` | [카드](./catalog/tech-stack/gitleaks.md) · [공식문서](https://gitleaks.io/) · [GitHub](https://github.com/gitleaks/gitleaks-action) |
| `pkg:pypi/mypy` | mypy | `2.4.1`, `configured` | `github-gardenning` | `adopt` | [카드](./catalog/tech-stack/mypy.md) · [공식문서](https://mypy.readthedocs.io/en/stable/) · [GitHub](https://github.com/python/mypy) |
| `pkg:github/ossf/scorecard-action` | ossf/scorecard-action | `v2.6.0 (23f22cd)` | `github-gardenning` | `adopt` | [카드](./catalog/tech-stack/github-security-actions.md) · [공식문서](https://docs.github.com/en/actions/security-for-github-actions/using-artifact-attestations) · [GitHub](https://github.com/ossf/scorecard-action) |
| `pkg:brew/ruff` | ruff | `managed` | `dev-toolchain` | `adopt` | [카드](./catalog/tech-stack/ruff.md) · [공식문서](https://docs.astral.sh/ruff/) · [GitHub](https://github.com/astral-sh/ruff) |
| `pkg:github/astral-sh/ruff` | ruff | `0.16.5` | `dev-toolchain` | `adopt` | [카드](./catalog/tech-stack/ruff.md) · [공식문서](https://docs.astral.sh/ruff/) · [GitHub](https://github.com/astral-sh/ruff) |
| `pkg:github/jendrikseipp/vulture` | vulture | `v2.16` | `dev-toolchain` | `adopt` | [카드](./catalog/tech-stack/vulture.md) · [공식문서](https://github.com/jendrikseipp/vulture#readme) · [GitHub](https://github.com/jendrikseipp/vulture) |
| `pkg:pypi/zizmor` | zizmor | `1.33.1` | `github-gardenning` | `adopt` | [카드](./catalog/tech-stack/zizmor.md) · [공식문서](https://docs.zizmor.sh/) · [GitHub](https://github.com/zizmorcore/zizmor) |
| `pkg:oss/ruff` | ruff | `0.16.5` | `central-docs-collector`, `doctree`, `source-header` | `uncurated` | — |
| `pkg:oss/shellcheck` | shellcheck | `v0.11.0` | `claude-code-agile-hooks`, `react-next-spring-postgresql-terraform-aws` | `uncurated` | — |
| `pkg:npm/@playwright/test` | @playwright/test | `^1.64.0` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [공식문서](https://playwright.dev) · [GitHub](https://github.com/microsoft/playwright/issues) |
| `pkg:npm/@stryker-mutator/core` | @stryker-mutator/core | `10.1.1` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [공식문서](https://stryker-mutator.io/) · [GitHub](https://github.com/stryker-mutator/stryker-js/issues) |
| `pkg:npm/@stryker-mutator/vitest-runner` | @stryker-mutator/vitest-runner | `10.1.1` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [공식문서](https://stryker-mutator.io/docs/stryker-js/vitest-runner) · [GitHub](https://github.com/stryker-mutator/stryker-js/issues) |
| `pkg:npm/@tailwindcss/turbopack` | @tailwindcss/turbopack | `^4` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [공식문서](https://tailwindcss.com) · [GitHub](https://github.com/tailwindlabs/tailwindcss/issues) |
| `pkg:npm/@testing-library/dom` | @testing-library/dom | `^10.4.2` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [GitHub](https://github.com/testing-library/dom-testing-library#readme) |
| `pkg:npm/@testing-library/jest-dom` | @testing-library/jest-dom | `^7.0.1` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [GitHub](https://github.com/testing-library/jest-dom#readme) |
| `pkg:npm/@testing-library/react` | @testing-library/react | `^16.3.3` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [GitHub](https://github.com/testing-library/react-testing-library#readme) |
| `pkg:npm/@testing-library/user-event` | @testing-library/user-event | `^14.6.7` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [GitHub](https://github.com/testing-library/user-event#readme) |
| `pkg:npm/@types/node` | @types/node | `^24.19.2` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [GitHub](https://github.com/DefinitelyTyped/DefinitelyTyped/tree/master/types/node) |
| `pkg:npm/@types/react` | @types/react | `^19` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [GitHub](https://github.com/DefinitelyTyped/DefinitelyTyped/tree/master/types/react) |
| `pkg:npm/@types/react-dom` | @types/react-dom | `^19` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [GitHub](https://github.com/DefinitelyTyped/DefinitelyTyped/tree/master/types/react-dom) |
| `pkg:npm/@vitejs/plugin-react` | @vitejs/plugin-react | `^6.1.2` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [GitHub](https://github.com/vitejs/vite-plugin-react/tree/main/packages/plugin-react#readme) |
| `pkg:npm/@vitest/coverage-v8` | @vitest/coverage-v8 | `^5.0.3` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [공식문서](https://vitest.dev/guide/coverage) · [GitHub](https://github.com/vitest-dev/vitest/issues) |
| `pkg:oss/actionlint` | actionlint | `v1.7.12` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | — |
| `pkg:github/actions/setup-java` | actions/setup-java | `v6` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [GitHub](https://github.com/actions/setup-java) |
| `pkg:github/actions/setup-node` | actions/setup-node | `v7` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [GitHub](https://github.com/actions/setup-node) |
| `pkg:npm/ajv` | ajv | `8.20.0` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [공식문서](https://ajv.js.org) · [GitHub](https://github.com/ajv-validator/ajv/issues) |
| `pkg:npm/ajv-formats` | ajv-formats | `3.0.1` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [GitHub](https://github.com/ajv-validator/ajv-formats#readme) |
| `pkg:github/astral-sh/setup-uv` | astral-sh/setup-uv | `v10.2.0` | `claude-code-agile-hooks` | `uncurated` | [GitHub](https://github.com/astral-sh/setup-uv) |
| `pkg:pypi/auto` | auto | `ci-latest` | `claude-code-agile-hooks` | `uncurated` | — |
| `pkg:github/aws-actions/configure-aws-credentials` | aws-actions/configure-aws-credentials | `v6` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [GitHub](https://github.com/aws-actions/configure-aws-credentials) |
| `pkg:npm/axe-core` | axe-core | `4.14.1` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [공식문서](https://www.deque.com/axe/) · [GitHub](https://github.com/dequelabs/axe-core.git) |
| `pkg:github/bats-core/bats-core` | bats-core | `v1.14.0` | `dev-toolchain` | `uncurated` | [GitHub](https://github.com/bats-core/bats-core) |
| `pkg:oss/bats-core` | bats-core | `v1.14.0` | `claude-code-agile-hooks` | `uncurated` | — |
| `pkg:github/docker/setup-buildx-action` | docker/setup-buildx-action | `v4` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [GitHub](https://github.com/docker/setup-buildx-action) |
| `pkg:npm/eslint` | eslint | `^9` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [공식문서](https://eslint.org) · [GitHub](https://github.com/eslint/eslint/issues) |
| `pkg:npm/eslint-config-next` | eslint-config-next | `16.4.3` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [공식문서](https://nextjs.org/docs/app/api-reference/config/eslint) |
| `pkg:github/hashicorp/setup-terraform` | hashicorp/setup-terraform | `v4` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [GitHub](https://github.com/hashicorp/setup-terraform) |
| `pkg:github/sharkdp/hyperfine` | hyperfine | `v1.20.0` | `dev-toolchain` | `uncurated` | [GitHub](https://github.com/sharkdp/hyperfine) |
| `pkg:oss/hyperfine` | hyperfine | `v1.20.0` | `claude-code-agile-hooks` | `uncurated` | — |
| `pkg:maven/info.solidsoft.pitest/info.solidsoft.pitest` | info.solidsoft.pitest | `1.19.0` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | — |
| `pkg:maven/io.spring.dependency-management/io.spring.dependency-management` | io.spring.dependency-management | `1.1.7` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | — |
| `pkg:npm/jsdom` | jsdom | `^30.1.2` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [GitHub](https://github.com/jsdom/jsdom#readme) |
| `pkg:npm/msw` | msw | `^2.15.0` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [공식문서](https://mswjs.io) |
| `pkg:npm/openapi-typescript` | openapi-typescript | `7.13.0` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [공식문서](https://openapi-ts.dev) · [GitHub](https://github.com/openapi-ts/openapi-typescript/issues) |
| `pkg:maven/org.sonarqube/org.sonarqube` | org.sonarqube | `7.5.0.8588` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | — |
| `pkg:pypi/pytest-xdist` | pytest-xdist | `ci-latest` | `claude-code-agile-hooks` | `uncurated` | — |
| `pkg:github/koalaman/shellcheck` | shellcheck | `v0.11.0` | `dev-toolchain` | `uncurated` | [GitHub](https://github.com/koalaman/shellcheck) |
| `pkg:github/shellspec/shellspec` | shellspec | `0.29.0-dev` | `dev-toolchain` | `uncurated` | [GitHub](https://github.com/shellspec/shellspec) |
| `pkg:github/mvdan/sh` | shfmt | `v3.14.0` | `dev-toolchain` | `uncurated` | [GitHub](https://github.com/mvdan/sh) |
| `pkg:oss/shfmt` | shfmt | `v3.14.0` | `claude-code-agile-hooks` | `uncurated` | — |
| `pkg:github/sqlfluff/sqlfluff` | sqlfluff | `4.3.0` | `dev-toolchain` | `uncurated` | [GitHub](https://github.com/sqlfluff/sqlfluff) |
| `pkg:oss/sqlfluff` | sqlfluff | `4.3.0` | `databases` | `uncurated` | — |
| `pkg:npm/tailwindcss` | tailwindcss | `^4` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [공식문서](https://tailwindcss.com) · [GitHub](https://github.com/tailwindlabs/tailwindcss/issues) |
| `pkg:npm/typescript` | typescript | `^5` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [공식문서](https://www.typescriptlang.org/) · [GitHub](https://github.com/microsoft/TypeScript/issues) |
| `pkg:npm/vitest` | vitest | `^5.0.3` | `react-next-spring-postgresql-terraform-aws` | `uncurated` | [공식문서](https://vitest.dev) · [GitHub](https://github.com/vitest-dev/vitest/issues) |
| `pkg:oss/vulture` | vulture | `v2.16` | `doctree` | `uncurated` | — |
<!-- AUTO:END TECH_STACK_INDEX -->
