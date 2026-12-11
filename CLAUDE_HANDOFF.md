# Claude Code 핸드오프 작업 목록 (`owner: claude` · `claude-other`)

- **작성일**: `2026-12-11` *(자동 상태 블록 연동)*
- **작성 주체**: Antigravity (`ai-antigravity`)
- **적용 규칙**: `~/.gemini/config/rules/coralstay-repo-ownership.md` (`dev-toolchain workspace owner <경로>` 기준 비-`antigravity` 담당 저장소는 코드·설정을 직접 수정하지 않고 `backlog draft create` 또는 이 문서로 인계)
- **상위 인덱스**: [`README.md`](./README.md)

---

## 운영 방식 (왜 여기에 기록하는가?)

1. **담당 충돌 제로**: `owner: claude` / `claude-other` 대상 저장소는 코드·설정을 직접 고치지 않고 `backlog draft create`로 초안만 만들거나 이 문서에 인계 항목을 적습니다.
2. **`central-docs` 자동 수집**: `central-docs` 실행 시 이 파일도 `~/central-docs`에 자동 수집되어 양쪽 에이전트에서 키워드 검색이 가능합니다.
3. **인계 실행 절차**:
   - **즉시 처리**: Claude Code 세션에서 아래 **복사-붙여넣기용 프롬프트**를 전달해 바로 검토·커밋·푸시합니다.
   - **장기 추적 필요 시**: 담당 에이전트가 `backlog/drafts/` 카드를 `backlog draft promote`로 승격시켜 기존 백로그 흐름에 편입합니다.
   - 처리 완료된 항목은 아래 상태 열을 `Done`으로 바꾸거나 하단 완료 이력으로 옮깁니다.

---

## 실시간 비-`antigravity` 담당 저장소 현황 (자동 수집)

<!-- AUTO:BEGIN HANDOFF_LIVE_STATUS -->
> **실시간 읽기 전용 상태 (`2026-12-11 15:39 +0900`)** — `repos.tsv`에서 `owner != antigravity` 저장소의 브랜치·워킹트리·`backlog/drafts/`를 자동 수집합니다.

| 담당 | 저장소 | 현재 브랜치 | 미커밋 변경 | 대기 `backlog/drafts/` |
| :---: | :--- | :--- | :---: | :--- |
| `claude` | `coralstay-software-factory` | `main` | clean | `2건` (`DRAFT-1`, `DRAFT-2`) |
| `claude` | `coralstay-software-factory/components/agent-orchestrator` | `main` | clean | `10건` (`DRAFT-1`, `DRAFT-2`, `DRAFT-3`, `DRAFT-4`, `DRAFT-5`, `DRAFT-6` 외 4건) |
| `claude` | `coralstay-software-factory/components/claude-code-agile-hooks` | `task/TASK-83` | **`5건`** | `13건` (`DRAFT-1`, `DRAFT-2`, `DRAFT-3`, `DRAFT-4`, `DRAFT-5`, `DRAFT-6` 외 7건) |
| `claude` | `coralstay-software-factory/components/coding-agent-git-commit-tool` | `main` | clean | `5건` (`DRAFT-18`, `DRAFT-19`, `DRAFT-20`, `DRAFT-21`, `DRAFT-22`) |
| `claude` | `troubleshooting` | `main` | **`1건`** | `2건` (`DRAFT-1`, `DRAFT-2`) |
| `claude-other` | `toy-project/react-next-spring-postgresql-terraform-aws` | `task/TASK-74` | **`64건`** | `1건` (`DRAFT-23`) |
<!-- AUTO:END HANDOFF_LIVE_STATUS -->

---

## 대기 중인 작업 목록 (`owner: claude` · `claude-other`)

| # | 상태 | 우선순위 | 대상 저장소 | 현재 상태 / 변경 내용 | Claude Code에서 할 일 |
| :-: | :-: | :-: | :--- | :--- | :--- |
| 1 | `Done` | 높음 | `~/githubs/coralstay-software-factory` | `design/build-diagrams.py` 실행 권한(`+x`)은 `TASK-25`(`d53d0d7`)에서 병합 완료 | 처리 완료 (추가 조치 불필요) |
| 2 | `Done` | 높음 | `~/githubs/.github-profile` (`coralstay/coralstay`) | `main` 브랜치, 워킹 트리 clean (`README.md` 55종 드리프트 반영 완료 확인) | 처리 완료 (추가 조치 불필요) |
| 3 | `Open` | 중간 | `~/githubs/troubleshooting` | `main` 브랜치, `M troubleshooting-1.md` (미커밋 수정분 존재) | `git diff` 검토 후 `ai-claude-code` 서명으로 커밋·푸시 또는 보류 여부 결정 |
| 4 | `Done` | 선택 | `~/githubs/dev-tools/dev-toolchain` | `2026-12-10` 담당 조정으로 `owner: antigravity`로 이관 완료 (`.github-profile`, `upkeep`, `dev-tools/dev-toolchain`, `dev-tools/source-header` 4종) | 이관 완료 (Antigravity 직접 담당) |
| 5 | `Done` | **최우선** | `~/githubs/.github-profile` (`coralstay/coralstay`, `owner: antigravity`) | `2026-12-10` 담당 조정으로 `owner: antigravity`로 이관 후 [`GITHUB_PROFILE_README.md`](./GITHUB_PROFILE_README.md) 최신본을 `.github-profile/README.md`에 직접 동기화·커밋·푸시 완료 | 처리 완료 (추가 조치 불필요) |
| 6 | `Open` | 선택 | `~/githubs/toy-project/react-next-spring-postgresql-terraform-aws` (`owner: claude-other`) | 원격 `PUBLIC` 전환 완료 (`2026-12-04`, `gitleaks` 실 시크릿 0건 확인). 로컬 작업 진행 중 | 담당 세션(`claude-other`) 작업 완료 시 `origin/main` 병합·푸시 |
| 7 | `Done` | 높음 | `~/githubs/dev-tools/ebpf-wire-to-code-tracer` (`owner: antigravity`) | `2026-12-10` 담당 조정으로 `owner: antigravity`로 이관 완료 (`dev-toolchain/workspace/repos.tsv` 반영, `backlog/` `decision-1` 및 트랙 C `DRAFT-1~3` 아젠다 등록 완료) | 이관 완료 (Antigravity 직접 담당) |
| 8 | `Open` | 높음 | `~/githubs/coralstay-software-factory/components/agent-orchestrator` (`owner: claude`) | `backlog draft create`로 **`DRAFT-9`** (`축적된 코드 중 태스크에 주입할 참고 코드를 Apache Lucene 역색인 검색으로 선별한다`) 생성 및 `ai-antigravity` 서명 커밋(`c0bc50e`) 완료 (코드·설정 미수정) | `DRAFT-9` 검토·푸시 및 착수 시 태스크 승격(`backlog draft promote`) |
| 9 | `Open` | 높음 | `~/githubs/coralstay-software-factory` (`owner: claude`) | `backlog draft create`로 **`DRAFT-1`** (`CLI 간 · 웹페이지 간 통신 프로토콜 선택 기준 및 파이프라인 구간별 LLM 에이전트 배치 경계 정립`) 생성 및 `ai-antigravity` 서명 단일 커밋(`46ac5da`) 완료 (코드·설정 미수정) | `DRAFT-1` 검토·푸시 및 착수 시 태스크 승격(`backlog draft promote`) |
| 10 | `Open` | 높음 | `~/githubs/coralstay-software-factory/components/claude-code-agile-hooks` (`owner: claude`) | `DRAFT-15` (`sys.exit(2)` 차단 훅 JSONL 통계 로깅 `hook-blocks.jsonl` 및 $B_{\text{hook}}$ 집계 연동) 발행 | `DRAFT-15` 검토·승격 및 `hook-blocks.jsonl` 로깅 구현 |

### 참고 (이미 정리되어 조치 불필요)
- `~/githubs/coralstay-software-factory/components/claude-code-agile-hooks`: `work_order.py` 실행 권한 및 테스트 상태 정상.
- `owner: antigravity` 및 형제 저장소(`2026-12-10` 로컬 `ai-antigravity` 서명 커밋 완료): `github-gardenning`, `freeride` (`2b1006e`), `freeride/doctree` (`11b9d05`), `dev-tools/omnivim` (`05bdbf5`), `dev-tools/central-docs-collector` (`73e42ea`), `central-docs` (`19285169`).

---

## Claude Code에 붙여 넣을 프롬프트 예시

### 1) `claude` 담당 세션용 (백로그 초안 반영)
```text
~/github-gardenning/CLAUDE_HANDOFF.md 의 #8, #9, #10 항목을 처리해 줘.
1) coralstay-software-factory: backlog/drafts/ 의 DRAFT-1(CLI·웹 프로토콜 선택 기준 및 파이프라인 LLM 에이전트 배치 경계 정립, 커밋 46ac5da)을 검토해 origin/main 에 푸시하거나 태스크 승격 여부를 처리해 줘.
2) agent-orchestrator: backlog/drafts/ 의 DRAFT-9(Apache Lucene 참고 코드 역색인 선별, 커밋 c0bc50e)를 검토해 origin/main 에 푸시하거나 태스크 승격 여부를 처리해 줘.
3) claude-code-agile-hooks: backlog/drafts/ 의 DRAFT-15(sys.exit(2) 물리 차단 훅 hook-blocks.jsonl 로깅)를 검토·승격해 줘.
```
