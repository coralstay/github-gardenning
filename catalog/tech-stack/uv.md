---
doc_type: tech-stack
purls: [pkg:asdf/uv]
name: uv
title: uv (Astral 초고속 Python 패키지 · 격리 도구 실행기)
category: runtime
radar_ring: adopt
status: active
docs_url: https://docs.astral.sh/uv/
github_url: https://github.com/astral-sh/uv
created_date: '2026-12-12'
updated_date: '2026-12-12'
---

# `uv` (Python 패키지 · `uvx` 격리 실행기)

- **카테고리**: `runtime` · **레이더**: `adopt` · **공식 링크**: [공식 문서](https://docs.astral.sh/uv/) · [GitHub 원본](https://github.com/astral-sh/uv)

## 1. 핵심 기능 및 특징 (Features)

- Rust 기반 초고속 의존성 해석·락파일(`uv.lock`) 관리 및 `uvx` 임시 격리 실행(`uvx mypy`, `uv run --with hypothesis pytest`)을 제공한다.

## 2. 선택 이유 및 대안 비교 (Why)

- `dev-toolchain` `decision-5`에서 `poetry` 대신 채택했으며, 전역 Python 환경을 오염시키지 않고 `mypy`·`vulture`·`hypothesis` 같은 개발 도구를 밀리초 단위로 격리 실행할 수 있다.

## 3. 트레이드오프 및 한계 (Trade-offs & Limits)

- `github-gardenning` 프로덕션 런타임은 `uv` 없이도 시스템 `/usr/bin/python3`만으로 동작하도록 의존성 0개 경계를 유지한다.

## 4. 업데이트 · 버전 정책 (Update Policy)

- `dev-toolchain/.tool-versions`(`uv 0.12.9`)에서 전역 단일 버전으로 고정 관리한다.
