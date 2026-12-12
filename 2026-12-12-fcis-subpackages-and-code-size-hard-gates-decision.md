---
doc_type: decision
title: FCIS·도메인 서브패키지 아키텍처 및 코드 크기·복잡도 5대 하드 게이트 결정
status: accepted
created_date: '2026-12-12'
updated_date: '2026-12-12'
target_repos: [github-gardenning]
---

# FCIS · 도메인 서브패키지 아키텍처 및 코드 크기·복잡도 5대 하드 게이트 결정

- **작성일**: `2026-12-12` · **상태**: `accepted` · **적용 대상**: `github-gardenning` (선행 적용 후 타 Python 저장소 확장 검토)
- **관련 문서**: [`ref/PEP_REFERENCE.md`](./ref/PEP_REFERENCE.md) · [`ref/CI_CD_GATE_REFERENCE.md`](./ref/CI_CD_GATE_REFERENCE.md) · [`pyproject.toml`](./pyproject.toml) · [`tests/test_fitness_and_mutation.py`](./tests/test_fitness_and_mutation.py)

---

## 1. 왜 필요한가 (`Why` · 문제와 배경)

1. **파일·함수 비대화와 평면 구조 누적**: `2026-12-12` 실측 기준 `github-gardenning` 프로덕션 Python 코드(`13,376줄`, 42개 파일) 중 `500줄` 초과 파일이 11개(`516~829줄`), `45줄` 초과 함수가 60개(최대 `229줄`), `garden/` 단일 폴더에 전체 코드의 67%(`8,904줄`, 21개 파일)가 평면으로 몰려 있었습니다.
2. **느슨한 정적 기준과 면제 구멍**: [`pyproject.toml`](./pyproject.toml)에 `line-length = 120`, `max-complexity = 20`으로 완화된 값이 걸려 있었고, 프로덕션 파일 15개에 `E501`(줄 길이) 면제가 남아 있어 가로·세로 가독성이 함께 저하되었습니다.
3. **전면 헥사고날 과잉 추상화 회피**: `stack/`처럼 다중 외부 어댑터(Git·로컬 카드·원격 `deps.dev`)가 존재하는 영역에는 `Protocol` 포트·어댑터가 유효하지만, 단순 CLI·린터·마커 패처까지 전면 헥사고날로 감싸면 교체할 백엔드가 없는데도 보일러플레이트만 증가합니다.

---

## 2. 어떻게 동작하는가 (`How` · 아키텍처 및 5대 하드 게이트와 1차 근거)

### 2.1 아키텍처 원칙 — FCIS + 도메인 서브패키지 + 선택적 헥사고날

- **공통 원칙 (`FCIS`, Functional Core / Imperative Shell)**: 모든 패키지는 부수효과·파일·프로세스·네트워크 I/O가 없는 **순수 코어**와, 디스크·`git`/`gh`·CLI 인자 처리만 담당하는 **명령형 셸**로 분리합니다.
- **선택적 헥사고날**: 외부 데이터 원천·캐시·원격 API를 교체해야 하는 [`stack/`](./stack/)에만 `Protocol` 포트(`stack/ports.py`)와 어댑터(`stack/adapters/`)를 유지합니다.
- **도메인 서브패키지 분리**: 평면 폴더였던 `garden/`과 대형 파일(`stack/parsers.py`, `stack/adapters.py`, `scripts/garden-reconcile.py`)을 변경 축별로 서브패키지화하고, 기존 공개 진입점(`garden.cli`, `garden.catalog`, `garden.checker`, `garden.gate_audit`, `garden.gate_audit_core`, `garden.markdown_schema`, `stack.parsers`, `stack.adapters`)은 100% 하위 호환 파사드로 유지합니다.

```text
metrics/        # 1계층 — 지표 순수 코어(models · matrix) + 읽기 전용 수집기(collectors/) + renderer/cli
stack/          # 2계층 — 헥사고날 도메인(domain · ports · core) + parsers/ + renderer + adapters/
garden/         # 3계층 — 도메인 서브패키지
├── catalog/    #   models(순수) · scanner · git_meta
├── check/      #   models(순수) · links · integrity (+ checker.py 호환 파사드)
├── cli/        #   parser_core · parser_tools · io · cmd_core · cmd_tools
├── gate_audit/ #   models · scoring · render(순수) · checks_* · telemetry_* · selftest_* (+ gate_audit_core.py 호환)
├── markdown/   #   frontmatter · lint_core · lint_hygiene · scaffold(순수) · repo_check (+ markdown_schema.py 호환)
├── reconcile/  #   core(순수 상태 전이) · shell(worktree/PR 실행)
└── badges.py · diff.py · doc_commands.py · markers.py · markers_render.py · pages.py · verifier.py
scripts/        # 4계층 — 얇은 실행 래퍼(garden-sync.py · garden-reconcile.py)
```

### 2.2 5대 하드 게이트 수치 및 1차 출처 근거

모든 게이트는 **프로덕션 `.py` 전체(`garden/`, `metrics/`, `stack/`, `scripts/`, `garden-cli.py`)** 에 예외 없이 적용합니다.

| # | 하드 게이트 | 채택 상한 | 권장 목표 | 강제 수단 | 1차 출처 및 기준 근거 |
| :-: | :--- | :---: | :---: | :--- | :--- |
| **1** | **파일당 줄 수**<br>*(물리 줄, 헤더 포함)* | **`≤ 400줄`** | `150 ~ 300줄` | AST 피트니스 (`G1`) | • **Robert C. Martin**, *Clean Code* Ch. 5 (*Formatting*, Fig. 5-1): JUnit·FitNesse·Tomcat 등 오픈소스 실측에서 소규모 유지보수 파일 범위를 `200~500줄`(FitNesse 최대 약 `400줄`, 평균 `65줄`)로 제시<br>• **Pylint `C0302`** (`max-module-lines=1000`) · **SonarSource `python:S104`** (`1000줄`)의 레거시 기본값보다 엄격하게 제한<br>• `source-header` 4절 머리말(~18줄)과 import(~20줄)을 제외하면 실제 코드 본문이 약 `320~350줄` 이내로 수렴 |
| **2** | **함수·메서드당 줄 수**<br>*(AST span 포함)* | **`≤ 50줄`** | `15 ~ 40줄` | AST 피트니스 (`G1`) | • **Google Python Style Guide** (§3.19 *Function Length*): `40줄`을 넘기면 프로그램 구조를 해치지 않는 선에서 분리를 검토하도록 권고<br>• **Mark Seemann** (`2021`, 보유 도서 `#045` `ISBN 9791140709274`), *Code That Fits in Your Head*: 한 화면에 들어오는 `80×24` 박스 휴리스틱<br>• **SIG / Joost Visser** (`2016`), *Building Maintainable Software*: 이상적 단위 `15줄`<br>• **Pylint `R0915`** (`too-many-statements=50`) · **Steve McConnell** (`2004`, 보유 도서 `#039` `ISBN 9791158394035`), *Code Complete 2* Ch. 7 §7.4 (`200줄` 상한 경고)<br>• 시그니처·독스트링을 포함한 AST `50줄`은 실행 본문 약 `35~40줄`에 해당 |
| **3** | **순환 복잡도**<br>*(McCabe `C901`)* | **`≤ 10`** | `≤ 7` | `ruff` (`C901`) | • **NIST SP 500-235** (Arthur H. Watson & Thomas J. McCabe, `1996`, *Structured Testing: A Testing Methodology Using the Cyclomatic Complexity Metric*): 표준 모듈 복잡도 상한 `10`<br>• **Ruff `C901`** 공식 기본값 `10`<br>• **Mark Seemann** (`#045`): 인간 작업 기억 한계(`7±2`) 기준 휴리스틱 `7` |
| **4** | **가로 줄 길이**<br>*(Line Width `E501`)* | **`≤ 99자`** | `≤ 88자` | `ruff` (`E501`, 면제 0건) | • **PEP 8** (로컬 검증 원문 `ref/peps/pep-0008.rst#L208-L231`, `SHA-256 6028935c6cb2c674`): 기본 `79자`, 팀 합의 상향 **최대 `99자`**<br>• **Google Python Style Guide** (§3.2): `80자`<br>• **Black / Ruff 포매터** 기본값: `88자`<br>• 기존 `120자`와 프로덕션 파일 15건의 `E501` 면제를 전면 폐지하고 PEP 8 공식 상한 `99자`로 통일 |
| **5** | **아키텍처 경계**<br>*(FCIS · 단방향 DAG)* | **순수 코어 I/O `0건` · 하향 의존만 허용** | 모듈당 단일 책임 | AST 피트니스 (`G1`) | • **Gary Bernhardt** (`2012`), *Boundaries* (SCNA 2012): Functional Core, Imperative Shell (순수 함수형 코어와 I/O 셸 분리)<br>• **Alistair Cockburn** (`2005`), *Hexagonal Architecture (Ports and Adapters)*: 다중 어댑터 경계(`stack/`) 선택 적용<br>• **Mark Richards & Neal Ford** (`2020`, 보유 도서 `#059` `ISBN 9791162246450`), *Fundamentals of Software Architecture* & **Neal Ford, Rebecca Parsons, & Patrick Kua** (`2023`), *Building Evolutionary Architectures, 2nd Ed.*: 자동화 피트니스 함수(`G1`)<br>• **David L. Parnas** (`1972`), *On the Criteria To Be Used in Decomposing Systems into Modules* (`CACM 15(12)`): 변경 축 기준 정보 은닉 분할 |

---

## 3. 무엇으로 확인하는가 (`Verify` · 판정 기준)

1. **AST 아키텍처·크기 하드 게이트**: [`tests/test_fitness_and_mutation.py`](./tests/test_fitness_and_mutation.py) 실행 시 프로덕션 전체 `.py` 파일이 `≤ 400줄`, 모든 함수·메서드가 `≤ 50줄`, 순수 코어 무-I/O, 단방향 DAG, 외부 의존성 `0개`를 전부 통과해야 합니다.
2. **정적 린트·복잡도·타입·데드코드**:
   - `ruff check .` (`line-length = 99`, `max-complexity = 10`, 프로덕션 `E501` 면제 `0건`) → `0 errors`
   - `uvx mypy garden metrics stack scripts garden-cli.py` → `0 errors`
   - `vulture --min-confidence 80 garden-cli.py metrics garden stack scripts tests` → `0 dead code`
   - `source-header lint --strict garden-cli.py garden metrics stack scripts tests` → `0 errors`
3. **회귀·계약·카나리아·문서 정합**:
   - 전체 `unittest` 11개 스위트(`tests/`), `cli-audit --strict ./garden-cli.py` (`5/5 PASS`), `garden gate-audit --self-test` (`28/28 KILL`), `garden check --strict-upstream` (`9/9 PASS`).

---

## 4. 어디까지이고 대가·한계는 무엇인가 (`Limit & Trade-off`)

1. **적용 경계 (`tests/` 예외)**: `tests/*.py`는 반복 테스트 픽스처·긴 인라인 마크다운/JSON 문자열 특성상 `400줄`/`50줄`/`E501` 하드 게이트 대상에서 제외합니다(대신 `ruff` 기본 린트와 Khorikov `V_test` 측정을 유지).
2. **줄 수 분할의 한계**: 물리 줄 수 상한은 "길어서 안 읽히는 파일·함수"와 책임 혼재를 기계적으로 막아 주지만, 모듈 경계의 의미적 응집도 자체를 증명하지는 못합니다. 과도하게 잘게(`~30~50줄` 미만) 쪼개지 않도록 목표 구간(`150~300줄`)을 함께 기준으로 둡니다.
3. **하위 호환 파사드 유지 비용**: 기존 외부·테스트 임포트 경로(`garden.cli`, `garden.markdown_schema`, `garden.gate_audit`, `garden.gate_audit_core`, `garden.checker`, `stack.parsers`, `stack.adapters`)를 깨지 않기 위해 얇은 `__init__.py` 및 호환 shim 3파일(`checker.py`, `gate_audit_core.py`, `markdown_schema.py`)을 유지합니다.
4. **적용 범위**: 본 결정은 `github-gardenning`에 먼저 실전 적용·검증한 뒤, 타 Python 저장소(`~/githubs`)로 확장할 때 별도 합의를 거쳐 이식합니다.
