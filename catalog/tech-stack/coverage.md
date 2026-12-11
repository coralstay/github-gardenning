---
doc_type: tech-stack
purls: [pkg:pypi/coverage, pkg:github/nedbat/coveragepy]
name: coverage.py
title: coverage.py (Python 핵심 패키지 커버리지 측정·하한 게이트)
category: ci-tool
radar_ring: adopt
status: active
docs_url: https://coverage.readthedocs.io/
github_url: https://github.com/nedbat/coveragepy
created_date: '2026-12-12'
updated_date: '2026-12-12'
---

# `coverage.py` (Python 테스트 커버리지 측정기)

- **카테고리**: `ci-tool` · **레이더**: `adopt` · **공식 링크**: [공식 문서](https://coverage.readthedocs.io/) · [GitHub 원본](https://github.com/nedbat/coveragepy)

## 1. 핵심 기능 및 특징 (Features)

- Python 표준 `unittest` 실행 중 `garden`, `metrics`, `stack` 핵심 패키지의 라인 실행률을 측정하고 `--fail-under` 하한 게이트 및 JSON/Markdown 요약을 생성한다.

## 2. 선택 이유 및 대안 비교 (Why)

- 프로덕션 런타임 의존성(`dependencies = []`)을 0으로 유지하면서도, CI에서 신규 코드가 테스트 없이 누적되는 "사각지대 팽창"을 막기 위해 Python 표준 사실상 도구인 `coverage.py`를 CI 전용으로 채택했다.
- 커버리지 자체는 목표가 아니라 누락 탐지 신호이므로, `100%` 강제 대신 실용 하한선(`>= 80%`)과 변이 자가검증(`test_fitness_and_mutation.py`)을 병행한다.

## 3. 트레이드오프 및 한계 (Trade-offs & Limits)

- 라인 커버리지가 높아도 단언문(assertion)이 부실하면 결함을 놓칠 수 있다(False Green). 이를 보완하기 위해 `assert` 수 하한 가드레일과 핵심 불변식 변이 테스트를 함께 운영한다.

## 4. 업데이트 · 버전 정책 (Update Policy)

- CI `fast-gate`의 `.tool-versions` 고정 Python 잡에서만 설치·실행하며, `Python 3.9` 하한선 잡은 순수 stdlib 무설치 검증을 유지한다.
