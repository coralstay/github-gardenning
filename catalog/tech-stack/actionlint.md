---
doc_type: tech-stack
purls: [pkg:github/rhysd/actionlint, pkg:brew/actionlint, pkg:pypi/actionlint-py]
name: actionlint
title: actionlint (GitHub Actions 워크플로 정적 검증기)
category: ci-tool
radar_ring: adopt
status: active
docs_url: https://github.com/rhysd/actionlint/blob/main/docs/usage.md
github_url: https://github.com/rhysd/actionlint
created_date: '2026-12-12'
updated_date: '2026-12-12'
---

# `actionlint` (GitHub Actions 정적 린터)

- **카테고리**: `ci-tool` · **레이더**: `adopt` · **공식 링크**: [공식 문서](https://github.com/rhysd/actionlint/blob/main/docs/usage.md) · [GitHub 원본](https://github.com/rhysd/actionlint)

## 1. 핵심 기능 및 특징 (Features)

- `.github/workflows/*.yml`의 표현식 타입(`${{ ... }}`), 러너 라벨, 이벤트 트리거, `run:` 블록 내부 셸 문법(shellcheck 연동)을 푸시 전에 로컬에서 정적 검증한다.

## 2. 선택 이유 및 대안 비교 (Why)

- 워크플로 YAML 오타를 푸시 후 원격 러너 실패로 발견하는 느린 루프를 없애고, 로컬 `garden verify --with-linters`에서 즉시 차단하기 위해 채택했다(Shift-Left).

## 3. 트레이드오프 및 한계 (Trade-offs & Limits)

- 구문·표현식 검증에 집중하며, 원격 러너의 특정 Python 패치 가용 여부(`ubuntu-24.04` vs `26.04`) 같은 런타임 환경 차이는 실제 Actions 실행으로 확인해야 한다.

## 4. 업데이트 · 버전 정책 (Update Policy)

- `dev-toolchain/.tool-versions`(`# @oss sh actionlint v1.7.12`) 및 Homebrew로 고정 관리한다.
