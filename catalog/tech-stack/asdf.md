---
doc_type: tech-stack
purls: [pkg:github/asdf-vm/asdf, pkg:brew/asdf]
name: asdf
title: asdf (다언어 .tool-versions 런타임 버전 매니저)
category: cli
radar_ring: adopt
status: active
docs_url: https://asdf-vm.com/
github_url: https://github.com/asdf-vm/asdf
created_date: '2026-12-12'
updated_date: '2026-12-12'
---

# `asdf` (`.tool-versions` 다언어 런타임 매니저)

- **카테고리**: `cli` · **레이더**: `adopt` · **공식 링크**: [공식 문서](https://asdf-vm.com/) · [GitHub 원본](https://github.com/asdf-vm/asdf)

## 1. 핵심 기능 및 특징 (Features)

- 단일 `.tool-versions` 규격으로 Python · Node.js · Java · Rust · Go · Gradle · pnpm · uv 8종 런타임 버전을 전역·프로젝트 2계층으로 고정한다.

## 2. 선택 이유 및 대안 비교 (Why)

- `nvm`/`pyenv`/`sdkman` 같은 언어별 매니저 파편화를 제거하고, `dev-toolchain`의 `# @oss` 주석 규격과 GitHub Actions `setup-python`의 `python-version-file: ".tool-versions"`까지 단일 SSOT로 연결한다.

## 3. 트레이드오프 및 한계 (Trade-offs & Limits)

- 셸 shim 경유 호출 시 서브프로세스 오버헤드가 생기며, 플러그인 자체 커밋 고정은 지원하지 않는 한계가 있다(`dev-toolchain/README.md` 명시).

## 4. 업데이트 · 버전 정책 (Update Policy)

- `dev-toolchain/.tool-versions`(`# @oss core asdf v0.20.0`) 및 `dev-toolchain runtime check`로 드리프트를 감시한다.
