---
title: garden-todo-index
description: github-gardenning 전용 후속 할 일(Todo) 카드 인덱스 — requirements-engineering·Backlog.md와 분리된 가드닝 경량 큐
authors: [coralstay]
license: AGPL-3.0-only
status: active
created_date: '2026-12-12'
updated_date: '2026-12-12'
---

# `github-gardenning` 할 일 큐 (`todo/`)

> **분리 원칙**: 요구사항 공학 표준·도구(`~/githubs/dev-tools/requirements-engineering`)나 소프트웨어 팩토리 구현 백로그(`Backlog.md`)와 섞지 않고, `github-gardenning` 자체의 후속 관측·연동·품질 과제를 가벼운 마크다운 카드로 관리합니다.

- 상위 인덱스: [`README.md`](../README.md) · 인계 목록: [`CLAUDE_HANDOFF.md`](../CLAUDE_HANDOFF.md) · 통합 지표: [`PROJECT_LIMITS_AND_IDEAS.md`](../PROJECT_LIMITS_AND_IDEAS.md)
- **운영 규칙**:
  1. 새 항목은 `todo/NNN-<kebab-case-slug>.md`로 추가하고 상단 YAML 머리말(`id`, `title`, `status`, `priority`, `owner`, `target_repo`)과 `Why · How · Verify · Limit` 4절을 적습니다.
  2. `garden sync` 실행 시 아래 `AUTO:TODO_INDEX` 표가 자동 갱신되며, `garden check`가 `todo/*.md`의 깨진 상대 링크와 `/Users/` 하드코딩 경로를 자동 검사합니다.
  3. 정식 요구사항 명세(EARS/RTM)가 필요한 규모로 커지면 대상 저장소의 `backlog/drafts/` 또는 `requirements-engineering` 템플릿으로 승격합니다.

<!-- AUTO:BEGIN TODO_INDEX -->
*(초기화 대기 — `garden sync` 실행 시 자동 갱신)*
<!-- AUTO:END TODO_INDEX -->
