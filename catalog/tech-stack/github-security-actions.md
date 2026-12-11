---
doc_type: tech-stack
purls: [pkg:github/actions/attest-build-provenance, pkg:github/ossf/scorecard-action, pkg:github/github/codeql-action]
name: GitHub Supply-Chain & Security Actions
title: GitHub 공급망·보안 Actions (SLSA Provenance · OpenSSF Scorecard · CodeQL)
category: ci-tool
radar_ring: adopt
status: active
docs_url: https://docs.github.com/en/actions/security-for-github-actions/using-artifact-attestations
github_url: https://github.com/actions/attest-build-provenance
created_date: '2026-12-12'
updated_date: '2026-12-12'
---

# GitHub 공급망·보안 Actions (`SLSA` · `OpenSSF Scorecard` · `CodeQL`)

- **카테고리**: `ci-tool` · **레이더**: `adopt` · **공식 링크**: [공식 문서](https://docs.github.com/en/actions/security-for-github-actions/using-artifact-attestations) · [GitHub 원본](https://github.com/actions/attest-build-provenance)

## 1. 핵심 기능 및 특징 (Features)

- `actions/attest-build-provenance`: `main` 빌드 아티팩트(`.whl`, `.tar.gz`, CycloneDX SBOM)에 암호학적 SLSA Level 2 빌드 증명(Sigstore OIDC 기반)을 자동 서명한다.
- `ossf/scorecard-action`: 저장소 공급망 보안 태세(SHA 핀닝·권한·보안 정책·취약점 등)를 주간·푸시마다 정량 점수화해 SARIF로 게시한다.
- `github/codeql-action`: Python 코드의 시맨틱 데이터플로/오염 분석(SAST)과 SARIF 업로드를 GitHub Code Scanning에 연동한다.

## 2. 선택 이유 및 대안 비교 (Why)

- OWASP Top 10 CI/CD Security Risks, OpenSSF Scorecard, SLSA 프레임워크의 3대 표준(지속적 태세 평가 · 시맨틱 SAST · 아티팩트 빌드 증명)을 별도 외부 SaaS 토큰 없이 GitHub 네이티브 OIDC만으로 통합하기 위해 채택했다.

## 3. 트레이드오프 및 한계 (Trade-offs & Limits)

- `attest-build-provenance`·`scorecard`·`codeql`은 모두 `security-events: write` 또는 `attestations: write`가 필요하므로, 권한을 각 전용 잡에만 최소 범위로 격리하고 `static-and-security`/`fast-gate`/`deep-gate`에는 절대 부여하지 않는다.

## 4. 업데이트 · 버전 정책 (Update Policy)

- 세 액션 모두 40자리 불변 커밋 SHA로 고정하며 `.github/dependabot.yml` 주간 업데이트 PR로 최신 보안 패치를 추종한다.
