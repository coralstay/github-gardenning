---
doc_type: tech-stack
purls: [pkg:github/actions/checkout, pkg:github/actions/setup-python, pkg:github/actions/upload-artifact, pkg:github/actions/download-artifact, pkg:github/actions/configure-pages, pkg:github/actions/upload-pages-artifact, pkg:github/actions/deploy-pages]
name: GitHub Actions Core
title: GitHub Actions 공식 코어 액션군 (SHA 핀닝 · Pages CD)
category: ci-tool
radar_ring: adopt
status: active
docs_url: https://docs.github.com/en/actions
github_url: https://github.com/actions/checkout
created_date: '2026-12-12'
updated_date: '2026-12-12'
---

# GitHub Actions 공식 코어 액션군

- **카테고리**: `ci-tool` · **레이더**: `adopt` · **공식 링크**: [공식 문서](https://docs.github.com/en/actions) · [GitHub 원본](https://github.com/actions/checkout)

## 1. 핵심 기능 및 특징 (Features)

- `checkout` · `setup-python`(`.tool-versions` 네이티브 파싱) · `upload-artifact`(에이전트 Self-Annealing JSON) · `configure/upload/deploy-pages`(무커밋 정적 CD)로 CI/CD 파이프라인을 구성한다.

## 2. 선택 이유 및 대안 비교 (Why)

- 공개 저장소 무료 한도에서 클린 Linux 독립 재현과 무커밋 GitHub Pages 배포를 제공하고, 모든 `uses:`를 40자리 커밋 SHA로 고정해 태그 변조 공급망 공격을 차단한다.

## 3. 트레이드오프 및 한계 (Trade-offs & Limits)

- 원격 클라우드 러너는 로컬 `~/githubs`·`~/central-docs`에 접근할 수 없으므로 오프라인 스냅샷 재생과 코드/스키마 게이트만 담당하고 실데이터 수집은 로컬 `garden verify`와 분업한다.

## 4. 업데이트 · 버전 정책 (Update Policy)

- `.github/dependabot.yml` 주간 `github-actions` 업데이트 PR로 SHA 핀을 최신 보안 패치로 유지한다.
