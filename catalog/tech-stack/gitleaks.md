---
doc_type: tech-stack
purls: [pkg:github/gitleaks/gitleaks, pkg:github/gitleaks/gitleaks-action, pkg:brew/gitleaks]
name: Gitleaks
title: Gitleaks (Git 이력 · 파일 시크릿 유출 차단 스캐너)
category: ci-tool
radar_ring: adopt
status: active
docs_url: https://gitleaks.io/
github_url: https://github.com/gitleaks/gitleaks
created_date: '2026-12-12'
updated_date: '2026-12-12'
---

# Gitleaks (시크릿 · 토큰 유출 스캐너)

- **카테고리**: `ci-tool` · **레이더**: `adopt` · **공식 링크**: [공식 문서](https://gitleaks.io/) · [GitHub 원본](https://github.com/gitleaks/gitleaks)

## 1. 핵심 기능 및 특징 (Features)

- Go 단일 바이너리로 전체 Git 이력과 작업 디렉터리를 1초 이내에 스캔해 API 키·개인키·토큰 유출을 차단한다(`OWASP ASVS v5.0` · `SWEBOK G5`).

## 2. 선택 이유 및 대안 비교 (Why)

- 공개 GitHub 저장소 특성상 시크릿 1건 유출도 즉시 사고로 이어진다. 로컬(`garden verify --with-linters`)과 원격 CI(`gitleaks/gitleaks-action`, 40자리 SHA 핀) 이중 방어선으로 채택했다.

## 3. 트레이드오프 및 한계 (Trade-offs & Limits)

- 정규식·엔트로피 기반 탐지이므로 테스트용 모의 토큰 문자열에서 간헐적 오탐이 날 수 있으며, GitHub 조직(Org) 계정에서는 유료 라이선스 확인이 필요하다(개인 User 계정은 무료).

## 4. 업데이트 · 버전 정책 (Update Policy)

- 로컬은 `dev-toolchain/.tool-versions`(`v8.30.1`), 원격 Action SHA 핀은 `Dependabot` 주간 PR로 갱신한다.
