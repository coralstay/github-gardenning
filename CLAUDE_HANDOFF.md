# Claude Code 핸드오프 작업 목록 (`owner: claude`)

- **작성일**: `2026-12-04` *(최종 갱신)*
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
| 1 | `Open` | 높음 | [`~/githubs/coralstay-software-factory`](file:///Users/coralstay/githubs/coralstay-software-factory) | `main` 브랜치, `M design/build-diagrams.py` (`0644 → 0755` 실행 권한 부여 완료, `~/githubs/bin/build-diagrams --help` 정상 동작 확인) | `git diff` 확인 후 `ai-claude-code` 서명으로 커밋 및 `origin/main` 푸시 (훅/백로그 절차 준수) |
| 2 | `Done` | 높음 | [`~/githubs/.github-profile`](file:///Users/coralstay/githubs/.github-profile) (`coralstay/coralstay`) | `main` 브랜치, 워킹 트리 clean (`README.md` 55종 드리프트 반영 완료 확인) | 처리 완료 (추가 조치 불필요) |
| 3 | `Open` | 중간 | [`~/githubs/troubleshooting`](file:///Users/coralstay/githubs/troubleshooting) | `main` 브랜치, `M troubleshooting-1.md` (미커밋 수정분 존재) | `git diff` 검토 후 `ai-claude-code` 서명으로 커밋·푸시 또는 보류 여부 결정 |
| 4 | `Open` | 선택 | [`~/githubs/dev-tools/dev-toolchain`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain) | `opensource/in-use/{Backlog.md,docker-compose,infracost}/upstream`은 이미 `fetch/pull` 최신화 완료, Homebrew `docker-compose` `5.8.0`·`infracost` `2.21.0` 업그레이드 완료. 다만 [`.tool-versions`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/.tool-versions)의 `# @oss` 핀은 아직 구버전(`Backlog.md v1.55.3`, `docker-compose v5.6.1`, `infracost v0.10.47`) 유지 중 | 최신 태그(`Backlog.md v1.57.4`, `docker-compose v5.8.0`, `infracost v0.10.51`)로 `.tool-versions` 핀 상향 여부를 결정하고, 상향 시 `dev-toolchain sync`로 `.bundle`·`<tag>/` 재생성 후 커밋 |
| 5 | `Open` | **최우선** | [`~/githubs/.github-profile`](file:///Users/coralstay/githubs/.github-profile) (`coralstay/coralstay`, `owner: claude`) | 원격 `coralstay/coralstay`를 포함한 **21개 전 저장소 `PUBLIC` 전환 완료** (`2026-12-04`). 대문 교체 완성본을 [`GITHUB_PROFILE_README.md`](./GITHUB_PROFILE_README.md)에 작성 완료(서문·21개 아키텍처 다이어그램·`[만든 의도 · 역할과 책임 · 입력 · 출력]` 압축 표) | [`GITHUB_PROFILE_README.md`](./GITHUB_PROFILE_README.md) 내용을 [`~/githubs/.github-profile/README.md`](file:///Users/coralstay/githubs/.github-profile/README.md)에 그대로 반영 후 `ai-claude-code` 서명으로 커밋·`origin/main` 푸시 |
| 6 | `Open` | 선택 | [`~/githubs/toy-project/react-next-spring-postgresql-terraform-aws`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws) (`owner: claude-other`) | 원격 `PUBLIC` 전환 완료 (`2026-12-04`, `gitleaks` 실 시크릿 0건 확인). 로컬 `task/TASK-36` 진행 중 | 담당 세션(`claude-other`) 작업 완료 시 `origin/main` 병합·푸시 |
| 7 | `Open` | 선택 | [`~/githubs/dev-tools/ebpf-wire-to-code-tracer`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer) (`owner: claude-other`) | 원격 `coralstay/ebpf-wire-to-code-tracer` `PUBLIC` 생성 및 기존 커밋(`main` `7acc271`) 푸시 완료 (`2026-12-04`). 로컬 미커밋 수정 41개는 무손상 보존 | 담당 세션(`claude-other`)에서 로컬 미커밋 41개 및 `README.md` 미검수(`~2%`) 경계 정리 후 커밋·푸시 |

### 참고 (이미 정리되어 조치 불필요)
- [`~/githubs/coralstay-software-factory/components/claude-code-agile-hooks`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks): `task/TASK-78` 브랜치, 워킹 트리 clean (`work_order.py` 실행 권한 및 테스트 상태 이미 정상).
- `owner: antigravity` 저장소 정리 완료 (`2026-11-30`): `dev-tools/central-docs-collector` (`27a91ca` 푸시, `ruff` 0건·26/26 테스트·`launchd` CLI 추가), `freeride/handcrafted-python` (`34e8b5c` 푸시, `prompts/llm-practice-pipeline.md`), `dev-tools/omnivim` (`practice.js` 드릴 복원 완료, clean).

---

## Claude Code에 붙여 넣을 프롬프트 예시

```text
~/github-gardenning/CLAUDE_HANDOFF.md 를 읽고 Open 상태인 claude 담당 항목들을 처리해 줘.
1) .github-profile (coralstay/coralstay): ~/github-gardenning/GITHUB_PROFILE_README.md 내용을 ~/githubs/.github-profile/README.md 에 그대로 반영해 ai-claude-code 서명으로 커밋하고 origin/main 에 푸시해 줘.
2) coralstay-software-factory (design/build-diagrams.py +x 변경분) 및 troubleshooting (troubleshooting-1.md 수정분) 검토 후 커밋·푸시해 줘.
```
