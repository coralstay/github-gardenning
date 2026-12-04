# 세션 회고: 중앙 프롬프트·컨텍스트 5계층 아카이브 구축 및 `launchd` 자동화

- **작성일**: `2026-11-30`
- **세션 기간**: `2026-11-29` ~ `2026-11-30`
- **작성 주체**: Antigravity (`ai-antigravity`)
- **대상 워크스페이스 / 산출물**:
  - [`~/githubs/dev-tools/central-docs-collector`](file:///Users/coralstay/githubs/dev-tools/central-docs-collector) (`owner: antigravity`)
  - [`~/central-docs`](file:///Users/coralstay/central-docs) (자동 수집 아카이브 · 5계층 디렉터리 · 레퍼런스 · 감사 리포트)
  - [`~/github-gardenning`](file:///Users/coralstay/github-gardenning) (아키텍처 노트 · 통합 트리 맵 · 핸드오프 문서)
- **최종 검증 근거**:
  - [`~/central-docs/COVERAGE_AUDIT.md`](file:///Users/coralstay/central-docs/COVERAGE_AUDIT.md): **✅ PASS** (파일 **2,941개**, 프롬프트 **4,552건**, Git 커밋 **774건 / 22개 저장소**, 미분류 문서 **0건**, 경고 **0건**)
  - [`~/Library/Logs/central-docs.log`](file:///Users/coralstay/Library/Logs/central-docs.log) / [`central-docs.err.log`](file:///Users/coralstay/Library/Logs/central-docs.err.log): macOS `launchd` **5회 연속 무인 실행 성공**, 에러 로그 **0 B**
  - 품질 게이트: `central-docs --test` **26/26 OK**, `ruff check` **65건 → 0건**, `source-header lint` **0건**

---

## 1. 세션 목표와 실제 달성 결과

"센트럴 독스 말고 내가 프롬프트하거나 결정한 사항이 어디 흩어져 있나?"라는 질문에서 출발해, **4대 AI 도구 + 22개 저장소 Git 이력 + 전역 규칙·결정사항을 빠짐없이 수집·계층화·검증·무인 실행하는 단일 파이프라인**으로 완성했습니다.

### 주요 마일스톤 및 확정 커밋

| 단계 | 핵심 구현 내용 | 커밋 / 산출물 |
| :--- | :--- | :--- |
| **1. 전수 원천 통합** | `~/.claude`, `~/.gemini`(`config/rules/` 포함), `~/.codex`(읽기 전용 SQLite + `sessions/` + `skills/`), `~/.cursor`(`agents/`, `skills-cursor/`, `projects/*/rules/`, `agent-transcripts/`)와 `~/githubs`·`~/github-gardenning`·`workspace/*.tsv`·22개 저장소 Git 커밋 이력 통합 수집 | `central-docs-collector` (`09a2eb7` → `10bb395`) |
| **2. L0~L4 5계층 실물화 & 문헌 근거** | Chip Huyen (*AI Engineering*, 2025, Ch.5–6) 및 핵심 논문 8편(`arXiv:2404.13208`, `2307.03172`, `2310.08560`, `2406.06608`, `2503.02400`, `2506.18824`, `2507.13334`, Anthropic 2025) 근거로 `prompt-hierarchy/00-L0..04-L4/` 및 `by-repo/<저장소>/00-L0..04-L4/` 실물 배치 | [`PROMPT_HIERARCHY.md`](file:///Users/coralstay/central-docs/PROMPT_HIERARCHY.md), [`2026-11-29-prompt-hierarchy-and-provenance-architecture.md`](./2026-11-29-prompt-hierarchy-and-provenance-architecture.md) |
| **3. 저작권 전수 감사 및 정화** | 모든 제3자 원문 PDF·HTML·초록 사본 삭제 및 `~/central-docs` 로컬 Git 히스토리 정리(`gc --prune=now`); 원문 URL + 정확한 라이선스 + `BIBLIOGRAPHY.bib` + 자기 말 한국어 5단 읽기 노트 9편으로 전환 | [`~/central-docs/references/README.md`](file:///Users/coralstay/central-docs/references/README.md), [`prompt-hierarchy-papers.md`](file:///Users/coralstay/central-docs/references/prompt-hierarchy-papers.md) |
| **4. 영구 보존 · 감사 · `launchd` 자가 설치** | Append-only 프롬프트 병합(Claude 30일 TTL 방어), `COVERAGE_AUDIT.md` 단조 증가·미분류 감사, `--git-snapshot`(`commit.gpgsign=false` 격리), `--git-push`, `--install-launchd`/`--uninstall-launchd`/`--launchd-status`/`--launchd-interval`, `ruff` 65건→0건 해소 | `central-docs-collector` **`27a91ca`** (`origin/main` 푸시, `ai-antigravity` 서명 검증) |
| **5. 담당 저장소·문서 동기화** | `freeride/handcrafted-python` 프롬프트 명세 커밋·푸시(`34e8b5c`), `dev-tools/omnivim` Tip 01 실습 파일 원복, `~/github-gardenning` 맵·핸드오프·통합 트리 맵 갱신(`e20591a`) | `handcrafted-python` **`34e8b5c`**, `github-gardenning` **`e20591a`**, [`CLAUDE_HANDOFF.md`](./CLAUDE_HANDOFF.md) |

---

## 2. 잘한 점 (Keep — 유지할 원칙과 판단)

1. **저작권 리스크를 즉시 멈추고 원천 정화함**
   - 단순 파일 삭제에 그치지 않고, 각 논문의 arXiv 개별 라이선스(`CC BY 4.0` vs `arXiv nonexclusive-distrib 1.0`)와 출판사/기업 저작권(`All Rights Reserved`)을 전수 확인한 뒤, 사용자 본인의 기존 규약([`coralstay-software-factory/design/참고-노트/README.md`](file:///Users/coralstay/githubs/coralstay-software-factory/design/참고-노트/README.md))에 맞춰 원문 사본·Git 히스토리까지 깨끗하게 정리하고 자기 말 읽기 노트 9편으로 대체했습니다.
2. **백그라운드 무인 실행의 실패 모드를 설계 단계에서 차단함**
   - `cron` 대신 macOS `launchd`(`RunAtLoad=true`, `StartInterval=10800`, `ProcessType=Background`)를 채택해 맥북 잠자기/재부팅 누락을 막았고, `~/central-docs` 스냅샷 커밋에는 `commit.gpgsign=false`를 격리해 백그라운드 실행이 사람 Touch ID 키를 건드리지 않게 했습니다. 실제 5회 연속 무오류 실행(`err.log 0 B`)으로 입증되었습니다.
3. **사전 테스트 + AST 문서 정합성 + 린트 3중 게이트 유지**
   - `central-docs` 실행 전 자체 단위·통합 테스트 26건이 자동 실행되고, 상단 주석 명세표와 실제 Python AST가 100% 일치하지 않으면 테스트가 실패하도록 묶어 문서 드리프트를 구조적으로 방지했습니다. `ruff` 경고 65건도 0건으로 정리했습니다.
4. **멀티 에이전트 저장소 소유권 경계 준수**
   - `coralstay-repo-ownership` 규칙대로 `owner: antigravity` 저장소만 수정·서명(`ai-antigravity`)·푸시했고, `owner: claude` / `claude-other` 저장소와 `~/.claude/settings.json`·Antigravity 권한 설정 파일은 일절 건드리지 않고 [`CLAUDE_HANDOFF.md`](./CLAUDE_HANDOFF.md)로 인계했습니다.

---

## 3. 아쉬웠던 점 및 교훈 (Problem & Lessons Learned)

1. **외부 문헌 수집 전 저작권·라이선스 선검토 미흡**
   - *사실*: 초기 단계에서 참고 자료를 한데 모으려다 arXiv PDF와 웹 문서를 로컬에 내려받았고, 사용자 확인 후 전수 삭제와 Git 히스토리 정리를 수행했습니다.
   - *교훈*: 외부 논문·서적·블로그는 다운로드 전에 라이선스 및 개인 참고 노트 규약부터 먼저 확인하고, 기본 전략을 **원문 URL + 서지 메타데이터(`.bib`) + 자기 말 요약 노트**로 고정합니다.
2. **작업 중심 경로와 다른 워크스페이스에서 세션을 시작해 승인 마찰 증가**
   - *사실*: `~/github-gardenning`을 워크스페이스로 연 상태에서 `~/githubs`, `~/central-docs`, `~/.ssh`, `~/Library/LaunchAgents` 명령을 반복 실행해 샌드박스 외부 실행 승인이 여러 차례 발생했습니다.
   - *교훈*: `~/githubs` 코드 변경·Git 커밋·푸시가 주 목적인 세션은 `~/githubs` 루트에서 시작하거나, 사용자가 직접 `/permissions`에서 반복 안전 명령을 허용해 두는 편이 훨씬 효율적입니다.
3. **초기 분류·감사 경계 케이스 누락과 쿼타 중단**
   - *사실*: 첫 `COVERAGE_AUDIT`에서 `sample/.../pages/`가 924건 미분류로 잡혔고, `antigravity-config`/`antigravity-settings`가 `L4`로 오분류되었습니다. 또한 `2026-11-29 20:37` 쿼타 소진으로 세션이 한 차례 끊겼습니다.
   - *교훈*: 스캐너 제외 조건과 감사기 제외 조건은 반드시 단일 기준을 공유하고 회귀 테스트로 고정해야 합니다. 작은 커밋 단위로 끊어 진행한 덕분에 쿼타 복구 후 손실 없이 깔끔하게 이어갈 수 있었습니다.

---

## 4. 다음 세션을 위해 의도적으로 보류한 개선 백로그 (Later)

현재 시스템은 완전 정상 동작 중이므로 아래 항목은 급하지 않으며, 추후 필요할 때 우선순위대로 꺼내 쓰면 됩니다.

1. **무변경 시 빈 Git 스냅샷 커밋 방지 + `by-repo/` 하드링크 전환** *(가장 체감 효과 큼)*
   - 현재 생성 문서 ~100개에 매 실행 시각(`now_str`)이 기록되어 파일·프롬프트 변경이 0건이어도 3시간마다 스냅샷 커밋이 누적됩니다(연 ~2,920회). 콘텐츠 지문(수집 항목 SHA-256 + 프롬프트/커밋 요약)이 직전 `MANIFEST.json`과 같으면 커밋을 생략하고, `by-repo/` 사본도 `shutil.copy2` 대신 `_link_or_copy()` 하드링크로 전환하면 이력과 디스크를 모두 깔끔하게 유지할 수 있습니다.
2. **`_global` 버킷(2,007건) 미매핑 별칭 ~494건 저장소 귀속**
   - [`CLAUDE_PROMPTS_BY_PROJECT.md`](file:///Users/coralstay/central-docs/prompt__EXTRACTED__CLAUDE_PROMPTS_BY_PROJECT.md) · [`ANTIGRAVITY_GEMINI_PROMPTS.md`](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ANTIGRAVITY_GEMINI_PROMPTS.md) 실측상 `~/simple_react_spring_web`(+worktree 154건), `~/githubs/ebpf-wire-to-code-tracer`(150건), `~/githubs/Free-Ride`(49건), `databases`(49건), `agent-orchestartor`(28건), `Coding-style-refactoring-principles`(28건), `handcrafted-cpp`(28건), `coding-agent-git-commit-tool`(7건), `interlock`(1건) 등 ~494건을 `LEGACY_PROJECT_ALIASES`에 추가하면 저장소별 프롬프트 정확도가 크게 올라갑니다.
3. **`central-docs -f` 본문·계층(`--layer`)·저장소(`--repo`) 필터 검색 확장**
   - 파일명/프롬프트 검색에 더해 ADR·읽기 노트 마크다운 본문(`--content`) 및 `L0`~`L4`/저장소별 필터 지원.
4. **원격 백업 및 권한 정책 결정 (사용자 판단 영역)**
   - `~/central-docs` Private 원격 생성 후 `central-docs --install-launchd --git-push` 연동 여부
   - `~/github-gardenning` Private 원격 백업 연결 여부
   - Antigravity CLI `/permissions` 프리셋·Allow 규칙 조정 여부
5. **Claude Code 인계 항목 3건 처리**
   - [`CLAUDE_HANDOFF.md`](./CLAUDE_HANDOFF.md)의 `Open` 항목(`coralstay-software-factory`, `troubleshooting`, 선택적 `dev-toolchain` `@oss` 핀)을 Claude Code 세션에 전달.
