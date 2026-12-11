---
doc_type: tech-stack
purls: [pkg:pypi/setuptools]
name: setuptools
title: setuptools (PEP 517/518/621 빌드 백엔드)
category: library
radar_ring: adopt
status: active
docs_url: https://setuptools.pypa.io/en/latest/
github_url: https://github.com/pypa/setuptools
created_date: '2026-12-12'
updated_date: '2026-12-12'
---

# `setuptools` (PEP 517/518/621 빌드 백엔드)

- **카테고리**: `library` · **레이더**: `adopt` · **공식 링크**: [공식 문서](https://setuptools.pypa.io/en/latest/) · [GitHub 원본](https://github.com/pypa/setuptools)

## 1. 핵심 기능 및 특징 (Features)

- `pyproject.toml`의 PEP 517/518/621 메타데이터와 `[project.scripts]` 엔트리포인트(`garden`, `garden-metrics`)를 선언적으로 패키징한다.

## 2. 선택 이유 및 대안 비교 (Why)

- 순수 표준 라이브러리 프로젝트에 가장 널리 검증된 PyPA 표준 빌드 백엔드이며, 별도 런타임 의존성을 끌고 오지 않고 `pyproject.toml` 한 파일로 패키징과 도구 설정을 통합한다.
- `hatchling`/`poetry-core` 대비 생태계 호환성이 넓고 기존 도구체인과 마찰이 없다.

## 3. 트레이드오프 및 한계 (Trade-offs & Limits)

- 런타임 실행에는 사용하지 않고 패키징 메타데이터 규격(`pyproject.toml`) 충족 용도로만 선언한다.

## 4. 업데이트 · 버전 정책 (Update Policy)

- `pyproject.toml` `[build-system]`에 `setuptools>=77.0`(PEP 621 · PEP 639 SPDX 라이선스 지원선)으로 고정한다.
