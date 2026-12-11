---
doc_type: tech-stack
purls: [pkg:pypi/ruff, pkg:github/astral-sh/ruff, pkg:brew/ruff]
name: Ruff
title: Ruff (초고속 Rust 기반 Python PEP 8/257/585/604 린터)
category: ci-tool
radar_ring: adopt
status: active
docs_url: https://docs.astral.sh/ruff/
github_url: https://github.com/astral-sh/ruff
created_date: '2026-12-12'
updated_date: '2026-12-12'
---

# Ruff (Python PEP 8/257/585/604 정적 린터)

- **카테고리**: `ci-tool` · **레이더**: `adopt` · **공식 링크**: [공식 문서](https://docs.astral.sh/ruff/) · [GitHub 원본](https://github.com/astral-sh/ruff)

## 1. 핵심 기능 및 특징 (Features)

- Rust로 작성되어 밀리초 단위로 `flake8` · `isort` · `pydocstyle(PEP 257)` · `pyupgrade(PEP 585/604)` · `bugbear` 규칙을 단일 바이너리로 강제한다.
- `pyproject.toml`의 `target-version = "py39"` 설정으로 Python 3.9 문법 하한선을 정적으로 보호한다.

## 2. 선택 이유 및 대안 비교 (Why)

- AI 코딩 에이전트 Inner Loop(<2초 피드백)에서 `flake8`+`isort`+`black`+`pylint` 다중 도구 조합은 느리고 설정이 분산되는 반면, Ruff 하나로 전체 PEP 규칙을 즉각 강제할 수 있다.

## 3. 트레이드오프 및 한계 (Trade-offs & Limits)

- 구문·스타일·단일 파일 결함에 특화되어 있으므로 파일 간 타입 불일치 검증은 `mypy`와 분업해야 한다.

## 4. 업데이트 · 버전 정책 (Update Policy)

- 로컬 버전은 `dev-toolchain/.tool-versions`(`# @oss python ruff`) 및 Homebrew로 고정하고, 규칙 변경 시 전 파일 0오류를 확인한 뒤 올린다.
