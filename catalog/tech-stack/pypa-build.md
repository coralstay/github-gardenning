---
doc_type: tech-stack
purls: [pkg:pypi/build, pkg:github/pypa/build]
name: pypa/build
title: PyPA build (PEP 517 불변 wheel/sdist 패키징 빌더)
category: ci-tool
radar_ring: adopt
status: active
docs_url: https://build.pypa.io/en/stable/
github_url: https://github.com/pypa/build
created_date: '2026-12-12'
updated_date: '2026-12-12'
---

# `pypa/build` (PEP 517 표준 패키지 빌더)

- **카테고리**: `ci-tool` · **레이더**: `adopt` · **공식 링크**: [공식 문서](https://build.pypa.io/en/stable/) · [GitHub 원본](https://github.com/pypa/build)

## 1. 핵심 기능 및 특징 (Features)

- `pyproject.toml`의 PEP 517 빌드 백엔드(`setuptools.build_meta`)를 격리 환경에서 호출해 배포용 불변 아티팩트(`.whl`, `.tar.gz`)를 단일 명령(`python3 -m build`)으로 생성한다.

## 2. 선택 이유 및 대안 비교 (Why)

- 《Continuous Delivery》(Humble & Farley)의 "한 번 빌드한 아티팩트를 그대로 검증(Build Once)" 원칙을 구현하기 위해 채택했다.
- 소스 트리 단위 테스트만 통과하고 `pyproject.toml` 패키지 누락(`stack*` 등)으로 설치가 깨지는 회귀를 격리 venv `--no-deps` 스모크 테스트와 함께 차단한다.

## 3. 트레이드오프 및 한계 (Trade-offs & Limits)

- CI `package-and-attest` 단계에서만 사용하며 런타임 의존성(`dependencies = []`)에는 포함하지 않는다.

## 4. 업데이트 · 버전 정책 (Update Policy)

- CI 전용 도구로 `python3 -m pip install build`로 실행하며, 생성된 wheel/sdist는 `actions/attest-build-provenance`로 SLSA 증명을 첨부한다.
