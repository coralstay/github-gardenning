---
doc_type: reference
title: pep-reference
description: github-gardenning Python 3.9+ 표준 라이브러리 CLI·패키지에 강제 적용하는 공식 Python PEP 14종 레퍼런스 및 자동 검증 매핑
authors: [coralstay]
license: AGPL-3.0-only
status: active
created_date: '2026-12-12'
updated_date: '2026-12-12'
---

# Python PEP 공식 레퍼런스 및 적용 기준 (`ref/peps/` 14종)

> **원문 보관 원칙**: 공식 Python PEP 원문(`.rst`, Public Domain / CC0-1.0, 출처 [`python/peps`](https://github.com/python/peps)) 14종은 로컬 `ref/peps/pep-XXXX.rst`에 다운로드·`SHA-256` 검증하여 보관하고(`.gitignore` 격리), 이 기준 문서와 [`pyproject.toml`](../pyproject.toml)의 `ruff` 규칙으로 기계적 준수를 강제합니다.

- 상위 문헌 보관함: [`ref/README.md`](./README.md) · 프로젝트 설정: [`pyproject.toml`](../pyproject.toml) · 프로젝트 루트: [`README.md`](../README.md)

---

## 1. 설계 결정 (`Why · How · Verify · Limit`)

| 항목 | 내용 |
| :--- | :--- |
| **1. 왜 필요한가 (`Why`)** | Python 코드가 여러 세션·에이전트에서 작성될 때 네이밍(`PEP 8`), 독스트링(`PEP 257`), 타입 힌트(`PEP 484`·`563`·`585`·`604`), 패키징 메타데이터(`PEP 517`·`518`·`621`) 기준이 구두 지시에만 머물면 스타일과 Python 3.9/3.14 호환성이 쉽게 흔들립니다. |
| **2. 어떻게 동작하는가 (`How`)** | ① 공식 PEP 14종 원문(`.rst`)을 로컬 `ref/peps/`에 확보해 오프라인 근거로 참조하고,<br>② [`pyproject.toml`](../pyproject.toml)에 `PEP 517/518/621` 프로젝트 메타데이터·엔트리포인트(`garden`, `garden-metrics`)와 `[tool.ruff]` PEP 강제 규칙(`E`·`W`·`F`·`I`·`N`·`UP`·`B`·`D`·`RUF`·`TRY004`)을 선언해 `ruff check`가 매 실행마다 기계적으로 위반을 차단합니다. |
| **3. 무엇으로 확인하는가 (`Verify`)** | • `~/githubs/bin/ruff check garden-cli.py metrics garden scripts tests` (`0 errors`)<br>• `/usr/bin/python3 -m py_compile` + `/usr/bin/python3 -m unittest discover -s tests -v` (Python 3.9.6 호환)<br>• `garden verify --check-only --with-linters` (Python 3.14.11 + `ruff` + `source-header --strict` + `cli-audit --strict` + `actionlint`) |
| **4. 경계 및 한계 (`Limit`)** | • 외부 런타임 의존성 0개(표준 라이브러리 전용) 원칙을 유지하면서 `ruff` + `mypy` + Python 3.9/3.14 양쪽 실실행 테스트로 검증합니다.<br>• `PEP 8` 최대 줄 길이는 `ref/peps/pep-0008.rst#L229`의 팀 합의 상향 상한에 맞춰 **`99자`** 로 고정하며(프로덕션 `E501` 면제 `0건`), 순환 복잡도(`C901`)는 NIST/Ruff 표준 **`≤ 10`** 으로 강제합니다([`2026-12-12-fcis-subpackages-and-code-size-hard-gates-decision.md`](../2026-12-12-fcis-subpackages-and-code-size-hard-gates-decision.md)). |

---

## 2. 로컬 확보 완료 공식 PEP 14종 매핑표

| PEP | 상태 | 공식 제목 | 로컬 원문 (`ref/peps/`) · 크기 | `SHA-256` (앞 16자) | `github-gardenning` 강제 적용 및 검증 수단 |
| :---: | :---: | :--- | :---: | :---: | :--- |
| **[PEP 8](https://peps.python.org/pep-0008/)** | `Active` | *Style Guide for Python Code* | `pep-0008.rst` · `50.8 KB` | `6028935c6cb2c674` | `ruff` (`E`, `W`, `I`, `N`) — 4칸 들여쓰기, `snake_case`/`PascalCase`/`UPPER_CASE`, 임포트 3그룹 정렬, `is None` 관용구, 최대 99자 (`E501` 면제 0건) |
| **[PEP 20](https://peps.python.org/pep-0020/)** | `Active` | *The Zen of Python* | `pep-0020.rst` · `1.6 KB` | `742999637cc96eef` | 명시적 오류(`AE-04`, `fail-closed`), 평탄한 모듈 분리(`metrics/`·`garden/`), 무음 실패 금지 |
| **[PEP 257](https://peps.python.org/pep-0257/)** | `Active` | *Docstring Conventions* | `pep-0257.rst` · `10.6 KB` | `7db41c5aaea3bfde` | `ruff` (`D`, `convention = "pep257"`) — 공개 모듈·클래스·함수 명령형 1줄 요약 + 마침표·다중 줄 공백 규약 |
| **[PEP 440](https://peps.python.org/pep-0440/)** | `Final` | *Version Identification and Dependency Specification* | `pep-0440.rst` · `66.8 KB` | `73e66234348131cc` | `pyproject.toml` `version = "0.1.0"`, `requires-python = ">=3.9"`, `garden/__init__.py`·`metrics/__init__.py` `__version__` 일치 |
| **[PEP 484](https://peps.python.org/pep-0484/)** | `Final` | *Type Hints* | `pep-0484.rst` · `88.6 KB` | `ddfe61c36a61b3ba` | 전 공개 함수·메서드·데이터클래스 매개변수 및 반환 타입 명시 |
| **[PEP 517](https://peps.python.org/pep-0517/)** | `Final` | *A build-system independent format for source trees* | `pep-0517.rst` · `46.8 KB` | `fcc588817c7d8223` | [`pyproject.toml`](../pyproject.toml) `[build-system]` 선언 |
| **[PEP 518](https://peps.python.org/pep-0518/)** | `Final` | *Specifying Minimum Build System Requirements for Python Projects* | `pep-0518.rst` · `20.7 KB` | `511eef59d353f152` | [`pyproject.toml`](../pyproject.toml) 단일 도구 설정 SSOT (`[tool.ruff]`) |
| **[PEP 557](https://peps.python.org/pep-0557/)** | `Final` | *Data Classes* | `pep-0557.rst` · `36.4 KB` | `5f616e7d2fb9a563` | 모든 도메인 모델(`WorkspaceSnapshot`, `GardenCatalog`, `CheckReport`, `SnapshotDiff` 등) `@dataclass(frozen=True)` 불변 선언 |
| **[PEP 563](https://peps.python.org/pep-0563/)** | `Superseded` | *Postponed Evaluation of Annotations* | `pep-0563.rst` · `27.7 KB` | `5512e8a43ace196d` | 전 모듈 최상단 `from __future__ import annotations` 선언 — Python 3.9 런타임에서 PEP 585/604 문법 안전 보장 |
| **[PEP 585](https://peps.python.org/pep-0585/)** | `Final` | *Type Hinting Generics In Standard Collections* | `pep-0585.rst` · `13.3 KB` | `918bf996d429379f` | `ruff` (`UP006`, `UP035`) — `typing.List`/`Dict` 대신 내장 `list`·`dict`·`tuple` 및 `collections.abc` 사용 |
| **[PEP 604](https://peps.python.org/pep-0604/)** | `Final` | *Allow writing union types as `X \| Y`* | `pep-0604.rst` · `7.0 KB` | `c6d87a6c7ea65964` | `ruff` (`UP007`, `UP045`) — `Optional[T]` 대신 `T \| None` 사용 (`isinstance`는 Python 3.9 호환 튜플 유지) |
| **[PEP 621](https://peps.python.org/pep-0621/)** | `Final` | *Storing project metadata in `pyproject.toml`* | `pep-0621.rst` · `30.0 KB` | `8710ea6fcc2f5d19` | [`pyproject.toml`](../pyproject.toml) `[project]` 메타데이터 및 `[project.scripts]` (`garden`, `garden-metrics`) 선언 |
| **[PEP 649](https://peps.python.org/pep-0649/)** | `Final` | *Deferred Evaluation Of Annotations Using Descriptors* | `pep-0649.rst` · `63.8 KB` | `58948a3b8fb4b8a5` | Python 3.14 기본 지연 평가 표준 참조 (`PEP 563`과 함께 3.9~3.14 양쪽 호환 확인) |
| **[PEP 723](https://peps.python.org/pep-0723/)** | `Final` | *Inline script metadata* | `pep-0723.rst` · `34.6 KB` | `17de64ccc1b03003` | 독립 실행 스크립트 메타데이터 규격 참조 (현재 전 스크립트 표준 라이브러리 전용이라 외부 의존 블록 불필요) |

---

## 3. 핵심 준수 규칙 요약 (코드 작성 체크리스트)

1. **임포트 및 어노테이션 (`PEP 8` · `PEP 563` · `PEP 585` · `PEP 604`)**:
   - 모든 `.py` 파일은 `from __future__ import annotations`로 시작합니다.
   - 임포트는 `표준 라이브러리 → 서드파티 → 로컬 패키지` 순으로 빈 줄로 구분하고 알파벳순 정렬합니다.
   - 타입 힌트는 `list[str]`, `dict[str, object]`, `str | None`, `collections.abc.Sequence`를 쓰되, 런타임 `isinstance(x, (int, float))`는 Python 3.9 호환 튜플 형식을 지킵니다.
2. **네이밍 및 관용구 (`PEP 8` · `PEP 20`)**:
   - 모듈/함수/변수는 `snake_case`, 클래스는 `PascalCase`, 상수는 `UPPER_SNAKE_CASE`, 내부 헬퍼는 `_leading_underscore`를 사용합니다.
   - `None` 비교는 항상 `is None` / `is not None`을 쓰고, 타입 오류는 `TypeError`(`TRY004`), 값 오류는 `ValueError`로 구분합니다.
3. **독스트링 (`PEP 257`)**:
   - 모든 공개 모듈·클래스·함수에는 `"""..."""` 독스트링을 작성하며 첫 줄은 마침표(`.`)로 끝나는 명령형 요약으로 둡니다.
4. **패키징 및 버전 (`PEP 440` · `PEP 517` · `PEP 518` · `PEP 621`)**:
   - 프로젝트 메타데이터·최소 Python 버전(`>=3.9`)·CLI 엔트리포인트·린터 설정의 단일 정본(SSOT)은 [`pyproject.toml`](../pyproject.toml)입니다.
