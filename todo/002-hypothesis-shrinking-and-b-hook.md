---
doc_type: todo
id: TODO-002
title: Hypothesis 슈링킹 실증 및 기둥 B 물리 차단률(B_hook) 활성화
status: open
priority: medium
owner: antigravity+claude
target_repo: coralstay-software-factory/components/claude-code-agile-hooks
created_date: '2026-12-12'
updated_date: '2026-12-12'
---

# TODO-002. `Hypothesis` 슈링킹 실증 및 기둥 B 물리 차단률(`B_hook`) 활성화

- **상태**: `open` · **우선순위**: `medium` · **담당**: `antigravity` (Hypothesis 실행) + `claude` (`DRAFT-15` 구현)
- **관련 문서**: [`CLAUDE_HANDOFF.md`](../CLAUDE_HANDOFF.md) (#10) · [`tests/test_properties.py`](../tests/test_properties.py) · [`metrics/collectors/hooks_collector.py`](../metrics/collectors/hooks_collector.py)

## 1. 왜 필요한가 (`Why`)
1. **프로퍼티 테스트 슈링킹 실증**: [`tests/test_properties.py`](../tests/test_properties.py)는 Hypothesis `@given`과 순수 stdlib 시드 생성기(200회) 이중 호환으로 작성되었으나, 현재 로컬 기본 Python에는 `hypothesis` 패키지가 미설치되어 fallback 경로만 실행되었습니다.
2. **기둥 B `B_hook` 완성**: 현재 `~/.claude/hooks-logs/hook-blocks.jsonl`이 없어 기둥 B가 `partial` 상태입니다(`E_tool`·`V_plan`·`P_draft`만 집계, `B_hook`은 측정 불가).

## 2. 어떻게 동작하는가 (`How`)
1. **Hypothesis 실행 (`owner: antigravity`)**:
   - 격리된 임시 환경(`uv run --with hypothesis --with pytest pytest -p no:cacheprovider tests/test_properties.py`)으로 `@given` 전략·반례 축소(shrinking) 경로가 `.hypothesis` 캐시 없이 통과함을 확인합니다.
2. **`hook-blocks.jsonl` 연동 (`owner: claude` 인계)**:
   - Claude 세션에서 [`CLAUDE_HANDOFF.md`](../CLAUDE_HANDOFF.md) #10(`claude-code-agile-hooks` `DRAFT-15`)을 승격·구현해 `sys.exit(2)` 차단 이벤트를 `~/.claude/hooks-logs/hook-blocks.jsonl`에 기록합니다.
   - [`hooks_collector.py`](../metrics/collectors/hooks_collector.py)는 `hook-blocks.jsonl` 생성 즉시 추가 코드 수정 없이 `status: live`와 `B_hook`을 자동 계산합니다.

## 3. 무엇으로 확인하는가 (`Verify`)
- `uv run --with hypothesis --with pytest pytest -p no:cacheprovider tests/test_properties.py`에서 `HAS_HYPOTHESIS == True` 상태로 전수 통과 및 `.hypothesis` 디렉터리 미생성 확인.
- `~/.claude/hooks-logs/hook-blocks.jsonl` 생성 후 `garden metrics --json`에서 `hook_metrics.status == "live"` 및 `hook_block_rate_pct != null` 확인.

## 4. 경계 및 한계 (`Limit`)
- `claude-code-agile-hooks`는 `owner: claude` 저장소이므로 `antigravity` 세션에서 훅 코드를 직접 수정하지 않고 `DRAFT-15` 인계 경계를 지킵니다.
- `github-gardenning`의 프로덕션 런타임은 계속 시스템 Python 3.9+ 표준 라이브러리 무의존성 원칙을 유지하며, `hypothesis`/`pytest`는 선택적 개발 검증 도구로만 사용합니다.
