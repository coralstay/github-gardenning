---
doc_type: tech-stack
purls: [pkg:asdf/python]
name: Python (3.9 floor · 3.14.11 SSOT)
title: Python 런타임 (3.9 하한선 · 3.14.11 표준)
category: runtime
radar_ring: adopt
status: active
docs_url: https://docs.python.org/3/
github_url: https://github.com/python/cpython
created_date: '2026-12-12'
updated_date: '2026-12-12'
---

# Python 런타임 (`3.9` 하한선 · `3.14.11` 표준)

- **카테고리**: `runtime` · **레이더**: `adopt` · **공식 링크**: [공식 문서](https://docs.python.org/3/) · [GitHub 원본](https://github.com/python/cpython) · [`ref/PEP_REFERENCE.md`](../../ref/PEP_REFERENCE.md)

## 1. 핵심 기능 및 특징 (Features)

- 풍부한 표준 라이브러리(`pathlib`, `dataclasses`, `json`, `subprocess`, `unittest`, `urllib`, `xml.etree`)만으로 외부 의존성 `0개` 결정론 CLI와 데이터 파이프라인을 구축할 수 있다.
- macOS Xcode CLT 기본 `/usr/bin/python3`(3.9.6)과 `asdf` `.tool-versions`(3.14.11) 이중 환경에서 `from __future__ import annotations`(PEP 563)로 PEP 585/604 현대 문법을 함께 사용한다.

## 2. 선택 이유 및 대안 비교 (Why)

- `dev-toolchain` `decision-26`에 따라 원격 진입점(`install.sh`)을 제외한 모든 실행 스크립트를 POSIX sh 대신 Python으로 통일해 가독성·타입 안전성·테스트 용이성을 확보했다.
- Bash/POSIX sh는 복잡한 JSON/날짜/배열 처리에서 이식성 함정이 많고, Go/Rust는 컴파일 배포 단계가 필요해 경량 가드닝 스크립트에는 Python 표준 라이브러리가 최적이다.

## 3. 트레이드오프 및 한계 (Trade-offs & Limits)

- 3.9 하한선과 3.14 표준을 함께 유지하려면 3.10+ 전용 문법(`match`, `datetime.UTC`)을 피하고 `Path.is_dir()` 권한 오류 차이 같은 런타임 차이를 CI 2중 잡으로 계속 방어해야 한다.

## 4. 업데이트 · 버전 정책 (Update Policy)

- 전역·프로젝트 `.tool-versions`는 `dev-toolchain runtime patch python 3.14.x`로 일괄 갱신하며, GitHub Actions CI가 `python-version-file: ".tool-versions"`로 자동 추종한다.
