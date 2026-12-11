---
doc_type: tech-stack
purls: [pkg:pypi/vulture, pkg:github/jendrikseipp/vulture]
name: Vulture
title: Vulture (Python 미사용 코드 정적 탐지기)
category: ci-tool
radar_ring: adopt
status: active
docs_url: https://github.com/jendrikseipp/vulture#readme
github_url: https://github.com/jendrikseipp/vulture
created_date: '2026-12-12'
updated_date: '2026-12-12'
---

# Vulture (Python 죽은 코드 탐지기)

- **카테고리**: `ci-tool` · **레이더**: `adopt` · **공식 링크**: [공식 문서](https://github.com/jendrikseipp/vulture#readme) · [GitHub 원본](https://github.com/jendrikseipp/vulture)

## 1. 핵심 기능 및 특징 (Features)

- AST 정적 분석으로 프로젝트 전체에서 호출되지 않는 함수·클래스·변수·임포트를 신뢰도 점수(`--min-confidence 80`) 기준으로 탐지한다.

## 2. 선택 이유 및 대안 비교 (Why)

- 에이전트 반복 리팩터링 과정에서 남기 쉬운 고아 헬퍼 함수와 죽은 분기를 `SWEBOK V4.0a G3` 정적 품질 게이트 단계에서 자동 제거하기 위해 채택했다.

## 3. 트레이드오프 및 한계 (Trade-offs & Limits)

- 동적 호출(`getattr`, 플러그인 리플렉션)에서는 오탐이 날 수 있어 `--min-confidence 80` 기준과 정적 레지스트리 등록 패턴을 함께 사용한다.

## 4. 업데이트 · 버전 정책 (Update Policy)

- 로컬은 `dev-toolchain` `uv-tool`(`v2.16`), CI `static-and-security` 잡에서 매 코드 변경마다 실행한다.
