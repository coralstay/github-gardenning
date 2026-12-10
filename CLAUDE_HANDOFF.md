# Claude Code 핸드오프 작업 목록 (`owner: claude`)

- **작성일**: `2026-12-10` *(최종 갱신)*
- **작성 주체**: Antigravity (`ai-antigravity`)
- **적용 규칙**: [`~/.gemini/config/rules/coralstay-repo-ownership.md`](file:///Users/coralstay/.gemini/config/rules/coralstay-repo-ownership.md) (`dev-toolchain workspace owner <경로>` 기준 `claude` 담당 저장소는 Antigravity가 편집·커밋하지 않고 이 문서로 인계)
- **상위 인덱스**: [`README.md`](./README.md)

---

## 운영 방식 (왜 여기에 기록하는가?)

1. **담당 충돌 제로**: `~/githubs/upkeep` 및 아래 대상 저장소는 모두 `owner: claude`이므로, Antigravity가 직접 백로그 파일이나 코드를 건드리지 않고 자기 기록 공간인 `~/github-gardenning/CLAUDE_HANDOFF.md`에 인계 항목을 적습니다.
2. **`central-docs` 자동 수집**: `central-docs` 실행 시 이 파일도 `~/central-docs`에 자동 수집되어 양쪽 에이전트에서 키워드 검색이 가능합니다.
3. **인계 실행 절차**:
   - **즉시 처리**: Claude Code 세션에서 아래 **복사-붙여넣기용 프롬프트** 한 줄을 전달해 바로 검토·커밋·푸시합니다.
   - **장기 추적 필요 시**: Claude Code가 해당 항목을 [`~/githubs/upkeep/backlog/drafts/`](file:///Users/coralstay/githubs/upkeep/backlog/drafts) 또는 각 저장소의 `backlog/drafts/` 카드로 승격시켜 기존 백로그 흐름에 편입합니다.
   - 처리 완료된 항목은 아래 상태 열을 `Done`으로 바꾸거나 하단 완료 이력으로 옮깁니다.

---

## 대기 중인 작업 목록 (`owner: claude`)

| # | 상태 | 우선순위 | 대상 저장소 | 현재 상태 / 변경 내용 | Claude Code에서 할 일 |
| :-: | :-: | :-: | :--- | :--- | :--- |
| 1 | `Done` | 높음 | [`~/githubs/coralstay-software-factory`](file:///Users/coralstay/githubs/coralstay-software-factory) | `design/build-diagrams.py` 실행 권한(`+x`)은 `TASK-25`(`d53d0d7`)에서 병합 완료 | 처리 완료 (추가 조치 불필요) |
| 2 | `Done` | 높음 | [`~/githubs/.github-profile`](file:///Users/coralstay/githubs/.github-profile) (`coralstay/coralstay`) | `main` 브랜치, 워킹 트리 clean (`README.md` 55종 드리프트 반영 완료 확인) | 처리 완료 (추가 조치 불필요) |
| 3 | `Open` | 중간 | [`~/githubs/troubleshooting`](file:///Users/coralstay/githubs/troubleshooting) | `main` 브랜치, `M troubleshooting-1.md` (미커밋 수정분 존재) | `git diff` 검토 후 `ai-claude-code` 서명으로 커밋·푸시 또는 보류 여부 결정 |
| 4 | `Open` | 선택 | [`~/githubs/dev-tools/dev-toolchain`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain) | `opensource/in-use/{Backlog.md,docker-compose,infracost}/upstream`은 이미 `fetch/pull` 최신화 완료, Homebrew `docker-compose` `5.8.0`·`infracost` `2.21.0` 업그레이드 완료. 다만 [`.tool-versions`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/.tool-versions)의 `# @oss` 핀은 아직 구버전(`Backlog.md v1.55.3`, `docker-compose v5.6.1`, `infracost v0.10.47`) 유지 중 | 최신 태그(`Backlog.md v1.57.4`, `docker-compose v5.8.0`, `infracost v0.10.51`)로 `.tool-versions` 핀 상향 여부를 결정하고, 상향 시 `dev-toolchain sync`로 `.bundle`·`<tag>/` 재생성 후 커밋 |
| 5 | `Open` | **최우선** | [`~/githubs/.github-profile`](file:///Users/coralstay/githubs/.github-profile) (`coralstay/coralstay`, `owner: claude`) | 대문 최신 원고 [`GITHUB_PROFILE_README.md`](./GITHUB_PROFILE_README.md) 갱신 완료 (`2026-12-10`: ① 순수 Agent OS·소프트웨어 엔지니어링 작업장 톤 고정 ② 입력 대상 ‘텍스트로 이루어진 모든 파일’ 일반화 및 `STEP 1 PICK ➔ STEP 2 ORCH` 임베디드 **Apache Lucene** 역색인 선별 반영 ③ 23개 저장소별 `CLI 도구` 열 추가 ④ Mermaid `CLI ↔ CLI` / `CLI·데몬 ↔ 웹페이지` 프로토콜 선택 및 `? 여기에 꽂을까 말까?` LLM 배치 분기점 반영 ⑤ `234권` 전수 판권지 Vision OCR 재검증 반영) | [`GITHUB_PROFILE_README.md`](./GITHUB_PROFILE_README.md) 내용을 [`~/githubs/.github-profile/README.md`](file:///Users/coralstay/githubs/.github-profile/README.md)에 그대로 동기화 후 `ai-claude-code` 서명으로 커밋·`origin/main` 푸시 |
| 6 | `Open` | 선택 | [`~/githubs/toy-project/react-next-spring-postgresql-terraform-aws`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws) (`owner: claude-other`) | 원격 `PUBLIC` 전환 완료 (`2026-12-04`, `gitleaks` 실 시크릿 0건 확인). 로컬 `task/TASK-36` 진행 중 | 담당 세션(`claude-other`) 작업 완료 시 `origin/main` 병합·푸시 |
| 7 | `Open` | 높음 | [`~/githubs/dev-tools/ebpf-wire-to-code-tracer`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer) (`owner: claude-other`) | 로컬 미커밋 수정 41개 보존 중. 내부 [`references/experiment_archives/03_audit_session_full_dialogue_transcript.md`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/references/experiment_archives/03_audit_session_full_dialogue_transcript.md)(과거 커리어 질의응답 대화록) 및 `README.md`(`#L367`, `#L398`) 정리 대기 (`backlog/` 없음) | 담당 세션(`claude-other`)에서 순수 커널·시스템 엔지니어링 범위 밖의 과거 커리어 대화록 삭제(또는 비공개 격리) 및 문서 문구 정리 처리 |
| 8 | `Open` | 높음 | [`~/githubs/coralstay-software-factory/components/agent-orchestrator`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator) (`owner: claude`) | `backlog draft create`로 **`DRAFT-9`** (`축적된 코드 중 태스크에 주입할 참고 코드를 Apache Lucene 역색인 검색으로 선별한다`) 생성 및 `ai-antigravity` 서명 커밋(`c0bc50e`) 완료 (코드·설정 미수정) | `DRAFT-9` 검토·푸시 및 착수 시 태스크 승격(`backlog draft promote`) |
| 9 | `Open` | 높음 | [`~/githubs/coralstay-software-factory`](file:///Users/coralstay/githubs/coralstay-software-factory) (`owner: claude`) | `backlog draft create`로 **`DRAFT-1`** (`CLI 간 · 웹페이지 간 통신 프로토콜 선택 기준 및 파이프라인 구간별 LLM 에이전트 배치 경계 정립`) 생성 및 `ai-antigravity` 서명 단일 커밋(`46ac5da`) 완료 (코드·설정 미수정) | `DRAFT-1` 검토·푸시 및 착수 시 태스크 승격(`backlog draft promote`) |

### 참고 (이미 정리되어 조치 불필요)
- [`~/githubs/coralstay-software-factory/components/claude-code-agile-hooks`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks): `task/TASK-78` 브랜치, 워킹 트리 clean (`work_order.py` 실행 권한 및 테스트 상태 이미 정상).
- `owner: antigravity` 및 형제 저장소(`2026-12-10` 로컬 `ai-antigravity` 서명 커밋 완료): `github-gardenning`, `freeride` (`2b1006e`), `freeride/doctree` (`11b9d05`), `dev-tools/omnivim` (`05bdbf5`), `dev-tools/central-docs-collector` (`73e42ea`), `central-docs` (`19285169`) — 순수 Agent OS·소프트웨어 엔지니어링 문서로 정화 완료.

---

## Claude Code에 붙여 넣을 프롬프트 예시

### 1) `claude` 담당 세션용 (대문 동기화 + 백로그 초안 2건 반영)
```text
~/github-gardenning/CLAUDE_HANDOFF.md 의 #5, #8, #9 항목을 처리해 줘. (외부 직무·커리어 서사 없이 순수 Agent OS·소프트웨어 엔지니어링 원문 그대로 유지할 것)
1) .github-profile (coralstay/coralstay): ~/github-gardenning/GITHUB_PROFILE_README.md 최신본을 ~/githubs/.github-profile/README.md 에 바이트 단위로 그대로 동기화하고 ai-claude-code 서명으로 커밋·origin/main 푸시해 줘.
2) coralstay-software-factory: backlog/drafts/ 의 DRAFT-1(CLI·웹 프로토콜 선택 기준 및 파이프라인 LLM 에이전트 배치 경계 정립, 커밋 46ac5da)을 검토해 origin/main 에 푸시하거나 태스크 승격 여부를 처리해 줘.
3) agent-orchestrator: backlog/drafts/ 의 DRAFT-9(Apache Lucene 참고 코드 역색인 선별, 커밋 c0bc50e)를 검토해 origin/main 에 푸시하거나 태스크 승격 여부를 처리해 줘.
```

### 2) `claude-other` 담당 세션용 (`ebpf-wire-to-code-tracer` 내 과거 커리어 대화록 정리 시)
```text
~/githubs/dev-tools/ebpf-wire-to-code-tracer (owner: claude-other) 저장소에서 순수 커널·시스템 엔지니어링과 무관한 과거 커리어 질의응답 대화록(references/experiment_archives/03_audit_session_full_dialogue_transcript.md)을 제거(또는 격리)해 순수 기술 실험 기록만 남도록 정리해 줘.
```
