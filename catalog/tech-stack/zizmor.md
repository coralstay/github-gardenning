---
doc_type: tech-stack
purls: [pkg:pypi/zizmor, pkg:github/zizmorcore/zizmor]
name: zizmor
title: zizmor (GitHub Actions 공급망 보안 정적 분석기)
category: ci-tool
radar_ring: adopt
status: active
docs_url: https://docs.zizmor.sh/
github_url: https://github.com/zizmorcore/zizmor
created_date: '2026-12-12'
updated_date: '2026-12-12'
---

# `zizmor` (GitHub Actions 보안 정적 분석기)

- **카테고리**: `ci-tool` · **레이더**: `adopt` · **공식 링크**: [공식 문서](https://docs.zizmor.sh/) · [GitHub 원본](https://github.com/zizmorcore/zizmor)

## 1. 핵심 기능 및 특징 (Features)

- GitHub Actions 워크플로(`.github/workflows/*.yml`)의 공급망·권한 취약점(`artipacked` 자격증명 잔존, 템플릿 인젝션, 과도한 `permissions`, 미고정 참조, 위험 트리거)을 Rust 기반 단일 바이너리로 빠르게 탐지한다.

## 2. 선택 이유 및 대안 비교 (Why)

- `actionlint`가 YAML 문법과 표현식 타입 오류를 잡는다면, `zizmor`는 CI 공급망 공격면(`persist-credentials: false` 누락 등)을 전문적으로 차단한다.
- 실제로 최초 감사에서 `ci.yml`·`pages.yml`의 `artipacked` 경고 4건을 즉시 검출해 수정 근거를 제공했다.

## 3. 트레이드오프 및 한계 (Trade-offs & Limits)

- 오프라인 기본 모드에서는 GitHub API를 통한 최신 릴리스/커밋 무결성 조회 일부를 건너뛰며, 시크릿 유출 탐지는 별도 `gitleaks`가 분담한다.

## 4. 업데이트 · 버전 정책 (Update Policy)

- CI `static-and-security` 잡에서 최신 안정 `zizmor` 휠로 실행하며, 신규 규칙으로 인한 경고 발생 시 워크플로를 먼저 수정하고 예외 억제는 최소화한다.
