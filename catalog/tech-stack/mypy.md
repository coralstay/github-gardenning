---
doc_type: tech-stack
purls: [pkg:pypi/mypy]
name: mypy
title: mypy (Python PEP 484 정적 타입 체커)
category: ci-tool
radar_ring: adopt
status: active
docs_url: https://mypy.readthedocs.io/en/stable/
github_url: https://github.com/python/mypy
created_date: '2026-12-12'
updated_date: '2026-12-12'
---

# mypy (Python PEP 484 정적 타입 체커)

- **카테고리**: `ci-tool` · **레이더**: `adopt` · **공식 링크**: [공식 문서](https://mypy.readthedocs.io/en/stable/) · [GitHub 원본](https://github.com/python/mypy)

## 1. 핵심 기능 및 특징 (Features)

- Python 공식 타이핑 PEP(`484` · `544 Protocol` · `563` · `585` · `604`)의 레퍼런스 구현으로, 파일 경계를 넘는 함수 시그니처·`None` 미처리·`Protocol` 계약 위반을 실행 전에 차단한다.

## 2. 선택 이유 및 대안 비교 (Why)

- `pyright`는 빠르고 Pylance와 일치하지만 Node.js 런타임 의존성을 동반한다. Python 단일 스택과 `pyproject.toml` `[tool.mypy]` 통일성을 위해 `mypy`를 채택했다.
- 에이전트가 다수 파일을 동시 리팩터링할 때 테스트 분기가 닿지 않은 경로의 타입 결함을 1~2초 안에 잡아낸다.

## 3. 트레이드오프 및 한계 (Trade-offs & Limits)

- 최신 `mypy`는 `python_version >= 3.10`을 요구하므로, `mypy`는 타입 계약을 검증하고 실제 Python 3.9 문법·런타임 호환은 `ruff`(`py39`)와 CI Python 3.9 잡이 분담한다.

## 4. 업데이트 · 버전 정책 (Update Policy)

- 로컬은 `uvx mypy`, CI는 `static-and-security` 잡에서 실행하며 `# type: ignore` 0건 유지를 원칙으로 한다.
