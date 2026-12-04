# 06. 전체 CLI 도구 통합 사용 설명서 (`~/githubs/bin` + 저장소별 CLI 전수)

- **작성일**: `2026-11-22`
- **대상 경로 (Read-Only)**: [`~/githubs`](file:///Users/coralstay/githubs) · [`~/githubs/bin`](file:///Users/coralstay/githubs/bin) · [`~/central-docs`](file:///Users/coralstay/central-docs)
- **상위 인덱스**: [../README.md](../README.md)
- **조사 원칙**: `~/githubs` 내 실제 소스 코드(`argparse`, `getopt_long`, Java `Main`, POSIX `sh`/`bash` `case`/`usage()`, `pyproject.toml`, `package.json`, `Makefile`, `build.gradle.kts`, `workspace/tools.tsv`)를 **100% 읽기 전용**으로 직접 대조하여 추출함 (추측·미확인 옵션 제외).

---

## 개요 및 전수 집계

[`~/githubs/bin`](file:///Users/coralstay/githubs/bin)은 이 워크스페이스의 **유일한 CLI 허브**다(`~/.local/bin/*` 심볼릭 링크가 `~/githubs/bin/*`를 가리키며, [`dev-toolchain workspace tools`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/workspace/tools.tsv)가 SSOT로 추적). 모든 55개 심볼릭 링크는 정상 해소(`exists=True`) 상태다.

| 구분 | 수량 | 범위 및 특징 |
| :--- | :---: | :--- |
| **Part A-1. `~/githubs/bin/` 자체 제작 CLI** | **16종** | `coralstay-software-factory`(5종), `dev-tools`(10종), `freeride/doctree`(1종) |
| **Part A-2. `~/githubs/bin/` 외부 오픈소스·개발 도구 CLI** | **39종** | `opensource/in-use/*/current` 경유(brew 30, cask 1, oss 6, uv-tool 1, system 1) |
| **`~/githubs/bin/` 합계** | **55종** | `ls -1 ~/githubs/bin \| wc -l == 55` |
| **Part B. `bin/` 미등록 저장소별 CLI·스크립트·빌드 엔트리** | **21개 Git 저장소 + `freeride` 스캐폴드 7개** | 실행 스크립트, Python/C CLI, 훅 본체, `Makefile`, `gradlew`, `package.json`, `docker-compose`, `upkeep`/`troubleshooting` 운영 스크립트 전수 |
| **Part C. 목적별 빠른 참조 치트시트** | **7대 시나리오** | 환경 동기화·문서 수집·커밋/애자일·보안/린트·eBPF·원서 카타·운영/유지보수 |

> **선행 도구 (`workspace/tools.tsv` `prereq` 8종)**: `xcode-clt`(manual), `homebrew`(dev-toolchain), `git`(xcode-clt), `python3`(xcode-clt), `uv`(dev-toolchain), `java`(dev-toolchain), `claude`(cask:claude-code), `secretive`(cask:secretive).

---

## Part A. `~/githubs/bin/` 전체 CLI 도구 (55종 전수)

### A-1. 자체 제작(Custom) CLI 도구 (16종 상세 매뉴얼)

| # | 명령어 | 소속 저장소 | 구현 언어 | 핵심 역할 |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `agent-orchestrator` | `coralstay-software-factory/components/agent-orchestrator` | Java 25 (Gradle) | 승인된 Backlog 태스크를 격리 git worktree + 헤드리스 `claude -p`로 실행·판정 |
| 2 | `agile-hooks-install` | `coralstay-software-factory/components/claude-code-agile-hooks` | Bash | 38종 애자일 훅과 `work_order.py`·`workflow_guide.md`를 `~/.claude/`에 전역 설치 |
| 3 | `build-diagrams` | `coralstay-software-factory` | Python 3 | `design/diagrams/*.dot`·`*.mmd`를 라이트/다크 테마 대응 독립 SVG로 빌드 |
| 4 | `central-docs` | `dev-tools/central-docs-collector` | Python 3 | 워크스페이스·글로벌 AI 문서와 프롬프트를 `~/central-docs`에 평탄 수집·검색 |
| 5 | `check` | `dev-tools/omnivim` | Bash | OmniVim 실습 파일(`practice.*`)과 정답(`expected_*`)을 `diff -u` 채점 |
| 6 | `dev-toolchain` | `dev-tools/dev-toolchain` | POSIX sh + Python 3 | asdf 언어 런타임 설치 + `@oss` 48종 동기화 + `~/githubs` 워크스페이스·도구 관리 |
| 7 | `dev-toolchain-uninstall` | `dev-tools/dev-toolchain` | POSIX sh | `dev-toolchain`이 설치한 런타임·플러그인·rc 설정·asdf 본체 6단계 제거 |
| 8 | `doctree` | `freeride/doctree` | Python 3 (`.venv`) | Google Drive PDF 스냅샷·분류·보안감사·OCR/VLM/IR·카타·스니펫 통합 CLI |
| 9 | `git-commit-tool` | `coralstay-software-factory/components/coding-agent-git-commit-tool` | POSIX sh + Python 3 | 대상 저장소에 `.githooks/` 디스패처·플러그인 설치 및 `prepare-commit-msg` 실행 |
| 10 | `krayctl` | `dev-tools/ebpf-wire-to-code-tracer` | Python 3 | Rocky 9.8 aarch64 대상 7-Layer eBPF 트레이싱·22종 프로토콜·100개 실습 제어 CLI |
| 11 | `omnivim` | `dev-tools/omnivim` | Bash → Python 3 | OmniVim AI·헤드리스 Neovim 키실행·채점·GUI 브리지 메인 CLI (`omnivim_ai.py`) |
| 12 | `omnivim-ai` | `dev-tools/omnivim` | Bash → Python 3 | `omnivim`과 동일한 `scripts/omnivim_ai.py` AI 에이전트 전용 별칭 래퍼 |
| 13 | `practice` | `dev-tools/omnivim` | Bash + Python 3 | Practical Vim 144팁 실습 런처 (`fzf` 대화형 메뉴 및 6종 에디터 실행) |
| 14 | `reset` | `dev-tools/omnivim` | Bash | OmniVim 실습 파일을 `.original_*` 백업에서 원본 상태로 초기화 |
| 15 | `source-header` | `dev-tools/source-header` | Python 3 | 소스 파일 머리 YAML 헤더 검사(`lint`)·초기화(`init`)·자동갱신(`fix`)·현황(`status`)·훅 |
| 16 | `work-order` | `coralstay-software-factory/components/claude-code-agile-hooks` | Python 3 | `backlog/tasks/*.md` 의존성을 Kahn 위상 정렬해 `backlog/work-order.md` 생성 |

---

#### 1. `agent-orchestrator`

- **심링크 경로**: [`~/githubs/bin/agent-orchestrator`](file:///Users/coralstay/githubs/bin/agent-orchestrator) → [`coralstay-software-factory/components/agent-orchestrator/build/install/agent-orchestrator/bin/agent-orchestrator`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/build/install/agent-orchestrator/bin/agent-orchestrator)
- **실제 소스**: [`Main.java`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/src/main/java/com/coralstay/orchestrator/Main.java), [`RunCommand.java`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/src/main/java/com/coralstay/orchestrator/RunCommand.java), [`AgentSpawner.java`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/src/main/java/com/coralstay/orchestrator/spawn/AgentSpawner.java)
- **소속 저장소 / 빌드**: `coralstay-software-factory/components/agent-orchestrator` (`./gradlew installDist`)
- **역할 및 내부 동작 원리**:
  - 현재 디렉터리(`$PWD`)의 Git 저장소를 대상으로 백로그 태스크 1건을 자율 실행하는 Java 25 오케스트레이터다.
  - 실행 전 **Fail-Closed 사전 검사(B1)**: HEAD가 `main`인지, 카드 상태가 `To Do`인지, 모든 의존 태스크가 `Done`인지, 미병합 `task/<id>` 브랜치가 없는지를 확인하고 하나라도 어긋나면 워크트리·프로세스를 만들지 않고 즉시 종료 코드 `3`을 반환한다.
  - 통과 시 전용 git worktree(`task/<id>`)를 생성 → `SessionRegistry.admit()` → `claude -p <고정 프롬프트> --permission-mode auto --permission-prompts none --output-format json --max-budget-usd <금액> --disallowedTools "Bash(git push:*)"` 스폰(`--bare` 금지) → `finally`에서 `retire()`(프로세스 + 자손 SIGTERM→500ms→SIGKILL)한다.
  - **브랜치 상태 판정(B3)**: 에이전트 종료 코드가 아닌 워크트리 카드 상태(`Done` ∧ 모든 AC 체크 ∧ `main..task/<id>` 커밋 수 ≥ AC 수)로 판정한다. 성공 시 워크트리 제거(브랜치는 보존), 실패 시 디버깅용 워크트리 보존.

| 서브커맨드/옵션/환경변수 | 동작 | 입력 | 출력/종료코드 |
| :--- | :--- | :--- | :--- |
| `run <taskId>` | 지정한 백로그 태스크에 대해 Implementer 헤드리스 에이전트 세션 1회 실행 및 판정 | `<taskId>` (예: `SB-1`, `AO-33`), `$PWD`의 Git/Backlog 저장소 | stdout: 에이전트 stdout, 판정(`성공`/`실패`/`착수 안 됨`), 카드 상태, 커밋/AC 수, 워크트리 상태. 종료: `0`(성공), `1`(실패/착수 안 됨), `2`(인자·환경변수 오류), `3`(실행 불가) |
| `-h`, `--help`, `help` | 사용법(`usage: orchestrator run <taskId>`) 출력 | 없음 | stdout 도움말, 종료 `0` |
| `ORCHESTRATOR_MAX_BUDGET_USD` *(환경변수)* | 헤드리스 세션 1회 최대 비용 상한(USD) 지정 | 양의 소수 문자열 (기본 `1.00`) | 잘못된 형식이면 실행 전 stderr 오류 및 종료 `2` |
| `ORCHESTRATOR_TIMEOUT_MINUTES` *(환경변수)* | 에이전트 세션 최대 대기 한도(분) 지정 | 양의 정수 (기본 `30`) | 초과 시 자손 포함 종료 후 `timedOut: true`, 잘못된 값이면 종료 `2` |

```bash
# 도움말 확인
agent-orchestrator --help

# main 브랜치의 승인·승격된 태스크 SB-1을 기본 예산($1.00, 30분)으로 실행
cd ~/githubs-work/ao-sandbox && agent-orchestrator run SB-1

# 비용 상한 $2.50, 타임아웃 45분으로 실행
ORCHESTRATOR_MAX_BUDGET_USD=2.50 ORCHESTRATOR_TIMEOUT_MINUTES=45 agent-orchestrator run AO-33
```

---

#### 2. `agile-hooks-install`

- **심링크 경로**: [`~/githubs/bin/agile-hooks-install`](file:///Users/coralstay/githubs/bin/agile-hooks-install) → [`coralstay-software-factory/components/claude-code-agile-hooks/install.sh`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/install.sh)
- **소속 저장소**: `coralstay-software-factory/components/claude-code-agile-hooks`
- **역할 및 내부 동작 원리**:
  - `claude-code-agile-hooks`의 모든 훅 스크립트(`hooks/*.py`, 테스트 포함), 워크플로 안내문(`hooks/workflow_guide.md`), 작업 순서 생성기(`scripts/work_order.py`)를 `~/.claude/hooks/claude-code-agile-hooks/`에 복사한다.
  - `scripts/merge_settings.py`를 호출해 `settings.hooks.json`을 `~/.claude/settings.json`에 **추가 전용(Additive) 병합**한다(기존 다른 도구 훅 보존, 옛 `claude-rails` 경로 자동 마이그레이션, 수정 전 타임스탬프 백업 + 원자적 교체).
  - `~/.claude/CLAUDE.md`는 절대 수정하지 않으며, 옛 마커(`CLAUDE-CODE-AGILE-HOOKS:BEGIN`, `CLAUDE-RAILS:BEGIN`)나 옛 `claude-rails` 폴더, 그리고 사람 키 지문 파일(`~/.claude/hooks/claude-code-agile-hooks/human-signers`) 누락 여부만 안내한다. 멱등(재실행 안전).

| 서브커맨드/옵션 | 동작 | 입력 | 출력/종료코드 |
| :--- | :--- | :--- | :--- |
| *(인자 없음)* | 훅·가이드·`work_order.py` 복사 및 `~/.claude/settings.json` 병합, 사전 점검 안내 | 로컬 `python3`(필수), `backlog`(권장), 저장소 내 `hooks/`, `scripts/`, `settings.hooks.json` | `~/.claude/hooks/claude-code-agile-hooks/*` 갱신, `~/.claude/settings.json` 병합(+ `.bak.<epoch>`). 종료: `0`(성공), `1`(`python3` 부재 또는 JSON 파싱/복사 실패) |
| `-h`, `--help`, `help` | 설치 동작 요약 도움말 출력 | 없음 | stdout 도움말, 종료 `0` |

```bash
# 설치 동작 확인
agile-hooks-install --help

# 전역 훅 설치 및 settings.json 최신화 (멱등 재실행 가능)
agile-hooks-install
```

---

#### 3. `build-diagrams`

- **심링크 경로**: [`~/githubs/bin/build-diagrams`](file:///Users/coralstay/githubs/bin/build-diagrams) → [`coralstay-software-factory/design/build-diagrams.py`](file:///Users/coralstay/githubs/coralstay-software-factory/design/build-diagrams.py)
- **소속 저장소**: `coralstay-software-factory`
- **역할 및 내부 동작 원리**:
  - 스크립트 실제 위치 기준 `design/diagrams/` 디렉터리의 `*.dot`(Graphviz) 및 `*.mmd`(Mermaid) 원본을 라이트/다크 테마 대응 독립 `.svg`로 렌더링한다.
  - DOT 원본의 16종 센티넬 hex(`#f00001`~`#f00010`)와 Mermaid 팔레트를 CSS 변수(`var(--diagram-*)`)로 치환하고 `<style>:root{...} @media (prefers-color-scheme: dark){...}</style>` 및 생성 표지(`data-generated-by="design/build-diagrams.py"`)를 주입한다.
  - `.dot`은 `dot -Tsvg`로 즉시 렌더(실패 시 종료), `.mmd`는 `npx -y @mermaid-js/mermaid-cli@11` + 로컬 Chrome(`PUPPETEER_EXECUTABLE_PATH`)으로 렌더하며 실패 시 기존 SVG가 있으면 표지 유지 또는 토큰화 폴백한다.

| 서브커맨드/옵션/환경변수 | 동작 | 입력 | 출력/종료코드 |
| :--- | :--- | :--- | :--- |
| *(인자 없음)* | `coralstay-software-factory/design/diagrams/*.{dot,mmd}` 전체를 `.svg`로 렌더링 | `design/diagrams/*.dot`, `*.mmd`, `mermaid-theme.json`, `dot`(Graphviz), `npx`+Chrome | 같은 디렉터리에 `<이름>.svg` 생성/덮어쓰기 및 바이트 요약 출력. 종료: `0`(성공), `1`(소스 없음·`dot` 실패·mermaid 대체 SVG 없음) |
| `-h`, `--help`, `help` | 사용법과 대상 디렉터리 출력 | 없음 | stdout 도움말, 종료 `0` |
| `PUPPETEER_EXECUTABLE_PATH` *(환경변수)* | Mermaid 렌더용 Chrome 실행 파일 경로 오버라이드 | 실행 파일 경로 (기본 `/Applications/Google Chrome.app/Contents/MacOS/Google Chrome`) | `npx @mermaid-js/mermaid-cli@11` 실행 환경에 전달 |

```bash
# 도움말 확인
build-diagrams --help

# coralstay-software-factory/design/diagrams/*.dot, *.mmd 일괄 SVG 빌드
build-diagrams
```

---

#### 4. `central-docs`

- **심링크 경로**: [`~/githubs/bin/central-docs`](file:///Users/coralstay/githubs/bin/central-docs) → [`dev-tools/central-docs-collector/central-docs-collector.py`](file:///Users/coralstay/githubs/dev-tools/central-docs-collector/central-docs-collector.py)
- **소속 저장소**: `dev-tools/central-docs-collector`
- **역할 및 내부 동작 원리**:
  - `~/githubs`(기본 워크스페이스 실행 시 형제 폴더 `~/github-gardenning` 자동 포함)와 4대 글로벌 AI 경로(`~/.claude`, `~/.gemini`, `~/.codex`, `~/.cursor`)에서 설계·의사결정·전역규칙·메모리·프롬프트·에이전트·스킬/훅·운영/보안 문서를 6대 관점(`decision`, `prompt`, `agent`, `skill`, `design`, `ops-sec`)으로 분류해 `~/central-docs/`에 **루트 평탄 파일(`{category}__{출처경로}`)과 저장소별 `by-repo/<저장소>/` 트리**로 동시 수집한다.
  - **보안 차단 불변식**: `.env`, `credentials.json`, `token.json`, `*.pem`/`*.key`, OAuth 토큰, `.db` 등은 절대 수집하지 않으며(`~/.codex/*.sqlite`만 `mode=ro` 읽기 전용 조회), 타겟 폴더가 워크스페이스 내부·상위·홈 자체인 경우 `ValueError`로 중단한다.
  - 기본 수집 전 `test_central_docs_collector.py` 단위/통합 테스트(26건)를 자동 실행해 분류기·보안 필터가 깨졌으면 수집을 중단한다.
  - 4대 AI 도구(Claude Code, Antigravity CLI/IDE, Codex, Cursor) 로그에서 서브에이전트·Guardian review·내부 시스템 메시지·중복을 제거한 순수 사용자 프롬프트를 Append-only 병합으로 추출해 아카이브 5종(`ALL_PROMPTS_TIMELINE.md`, `CLAUDE_PROMPTS_BY_PROJECT.md`, `ANTIGRAVITY_GEMINI_PROMPTS.md`, `CODEX_CURSOR_PROMPTS.md`, `ALL_PROMPTS_DATASET.jsonl`), Codex 메모리/목표 아카이브(`decision__EXTRACTED__CODEX_MEMORIES_GOALS.md`), `prompt-hierarchy/00-L0..04-L4/`, `references/`, 저장소별 `by-repo/<저장소>/00-L0..04-L4/{REPO_SUMMARY.md,PROMPTS.md,GIT_LOG.md,...}`, `PROMPT_HIERARCHY.md`, `DECISIONS_INDEX.md`, `COVERAGE_AUDIT.md`, `INDEX.md`, `MANIFEST.json`을 생성한다.

| 서브커맨드/옵션 | 동작 | 입력 | 출력/종료코드 |
| :--- | :--- | :--- | :--- |
| *(옵션 없음)* | 사전 테스트 실행 후 워크스페이스 + 4대 글로벌 AI 문서·결정·프롬프트 전수 수집 | `~/githubs`, `~/github-gardenning`, `~/.claude`, `~/.gemini`, `~/.codex`, `~/.cursor` | `~/central-docs/` 평탄 파일 + `prompt-hierarchy/` + `references/` + `by-repo/` 저장소별 폴더, 프롬프트 아카이브 5종, `PROMPT_HIERARCHY.md`, `DECISIONS_INDEX.md`, `COVERAGE_AUDIT.md`, `INDEX.md`, `MANIFEST.json`, 관점별 통계 출력. 종료: `0`(성공), `!=0`(사전 테스트 실패/오류) |
| `-f`, `--find <KEYWORD>` | **읽기 전용** 키워드 검색 (`MANIFEST.json` 파일/경로 + 프롬프트 JSONL 본문 동시 NFC 정규화 검색) | 검색어 문자열 (`-t`로 중앙 폴더 지정 가능) | stdout: 일치 파일 목록 + 프롬프트 본문 최대 20건 미리보기. 종료 `0` |
| `--test` | `test_central_docs_collector.py` unittest만 상세(`-v`) 단독 실행 | 없음 | unittest 상세 결과 출력. 종료: 테스트 결과 코드(`0`/`1`) |
| `--skip-test` | 수집 전 자동 사전 검증 테스트 생략 | 수집 모드와 조합 | 빠른 수집 실행 |
| `-w`, `--workspace <DIR>` | 스캔할 워크스페이스 루트 경로 지정 (기본 `~/githubs`; 임의 경로 지정 시 `github-gardenning` 미포함) | 디렉터리 경로 | 지정 워크스페이스 기준 수집 |
| `-t`, `--target <DIR>` | 수집 결과 저장 중앙 폴더 경로 지정 (기본 `<workspace>/../central-docs`) | 디렉터리 경로 | 지정 타겟 폴더에 산출물 기록 |
| `--no-global` | `~/.claude`, `~/.gemini`, `~/.codex`, `~/.cursor` 스캔 및 프롬프트 전수 추출 제외 | 플래그 | 워크스페이스 문서만 수집 |
| `--include-tasks` | `backlog/tasks/*.md` 및 완료 태스크 수집 포함 (기본 `True`) | 플래그 | `decision/backlog-task` 포함 |
| `--no-tasks` | `backlog/tasks` 및 `completed` 태스크 카드 수집 제외 | 플래그 | 태스크 카드 제외하고 수집 |
| `--clean-all` | 타겟 폴더 기존 파일을 모두 비운 뒤 처음부터 클린 수집 (`.git`/`.gitignore`/`references/` 보존) | 플래그 | 타겟 폴더 전체 초기화 후 재생성 |
| `--git-snapshot` | 수집 완료 후 `~/central-docs` 로컬 Git 저장소에 변경분만 비대화형 스냅샷 커밋 (`commit.gpgsign=false`) | 플래그 | 로컬 Git 스냅샷 커밋 생성 (`launchd` 백그라운드용) |
| `--git-push` | `--git-snapshot` 커밋 후 `origin` 원격 저장소가 연결된 경우 자동 `push` (Private 원격 권장; 미연결 시 안전 생략) | 플래그 | 로컬 스냅샷 + 원격 백업 `origin` push |
| `--notify` | 사전 테스트 실패·미분류 문서 발견·단조감소 발생 시 macOS 알림 센터 알림 전송 | 플래그 | macOS `osascript` 알림 출력 |
| `--install-launchd` | macOS `~/Library/LaunchAgents/com.coralstay.central-docs.plist` 생성 및 `launchctl bootstrap` 등록 (`--launchd-interval`, `--git-push` 조합 가능) | 플래그 | 무인 백그라운드 자동 수집 활성화 |
| `--uninstall-launchd` | 등록된 macOS LaunchAgent `launchctl bootout` 해제 및 plist 파일 삭제 | 플래그 | 백그라운드 스케줄러 제거 |
| `--launchd-status` | macOS LaunchAgent plist 설정, `launchctl print` 활성 상태, 최근 stdout/stderr 로그 확인 | 플래그 | 상태 리포트 출력. 종료: `0`(활성), `1`(미설치/비활성) |
| `--launchd-interval <SEC>` | `--install-launchd` 실행 주기(초) 지정 (기본 `10800` = 3시간, 최소 `60`초) | 양의 정수(초) | plist `StartInterval` 반영 |
| `-h`, `--help` | 전체 옵션 도움말 출력 | 없음 | stdout 도움말, 종료 `0` |

```bash
# 읽기 전용: 수집된 문서 경로 + 과거 AI 프롬프트 본문에서 키워드 검색
central-docs -f "PostgreSQL"
central-docs --find "eBPF"

# 전체 수집 실행 (사전 검증 테스트 26건 포함)
central-docs

# macOS launchd 백그라운드 스케줄러 설치 / 상태 확인 / 해제
central-docs --install-launchd
central-docs --install-launchd --launchd-interval 3600 --git-push
central-docs --launchd-status
central-docs --uninstall-launchd

# 수집기 자체 테스트만 단독 검증
central-docs --test
```

---

#### 5. `check` (OmniVim 채점기)

- **심링크 경로**: [`~/githubs/bin/check`](file:///Users/coralstay/githubs/bin/check) → [`dev-tools/omnivim/bin/check`](file:///Users/coralstay/githubs/dev-tools/omnivim/bin/check) → `exec bash scripts/check.sh "$@"`
- **실제 소스**: [`dev-tools/omnivim/scripts/check.sh`](file:///Users/coralstay/githubs/dev-tools/omnivim/scripts/check.sh)
- **소속 저장소**: `dev-tools/omnivim`
- **역할 및 내부 동작 원리**:
  - Practical Vim & 플러그인/키맵 144개 실습 팁의 작업 파일(`practice.*`)과 정답 파일(`expected_*`)을 `diff -u`로 바이트 단위 비교해 PASS/FAIL을 판정한다.
  - 인자는 디렉터리 경로 → 저장소 상대 경로 → 숫자(`10#` 10진수 변환으로 `08`/`09` 8진수 오류 방지) → `tipNN` → 부분 문자열 순으로 해석한다. diff 결과는 `/tmp/vim_diff.txt`에 기록한다.

| 서브커맨드/옵션 | 동작 | 입력 | 출력/종료코드 |
| :--- | :--- | :--- | :--- |
| `<tip_number \| tip_name \| tip_dir>` | 지정 팁의 `practice.*`와 `expected_*`를 `diff -u` 비교 | 예: `1`, `08`, `tip01`, `dot_command`, 디렉터리 경로 | 일치 시 PASS 출력 및 종료 `0`, 불일치 시 unified diff + 재편집/리셋 명령 안내 및 종료 `1` |
| `-h`, `--help` | 사용법 출력 | 없음 | stdout 사용법, 종료 `0` (인자 생략 시 사용법 출력 후 종료 `1`) |

```bash
check 1
check tip08
check dot_command
```

---

#### 6. `dev-toolchain`

- **심링크 경로**: [`~/githubs/bin/dev-toolchain`](file:///Users/coralstay/githubs/bin/dev-toolchain) → [`dev-tools/dev-toolchain/install.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/install.sh)
- **내부 위임 대상**:
  - `status`/`current`/`project`/`sync`/`help` → [`scripts/oss_sync.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/oss_sync.sh)
  - `workspace` → [`scripts/workspace.py`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/workspace.py)
  - 그 외(설치 플래그 포함) → [`scripts/install/main.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/install/main.sh) (7단계 프로세스 격리 설치기 `00_select.sh`~`07_validate.sh`)
- **소속 저장소**: `dev-tools/dev-toolchain`
- **역할 및 내부 동작 원리**:
  - **단일 진입점 3중 역할**: (1) macOS 언어 런타임 8종(`nodejs`, `pnpm`, `java`, `gradle`, `python`, `uv`, `rust`, `golang`) asdf 설치기, (2) 전역/로컬 `.tool-versions`의 `# @oss` 오픈소스 48종(`upstream/` 클론 + `bundles/<ref>.bundle` + `<ref>/` worktree + `current` 심링크 + 프로젝트 `.opensource/<name>` 연결) 동기화기, (3) `~/githubs` 저장소 배치(`workspace/repos.tsv`)·심볼릭 링크(`workspace/links.tsv`)·`bin/*` 실행 파일 공급자(`workspace/tools.tsv`) SSOT 관리기.
  - 로컬 클론에서 실행 시 네트워크 없이 바로 위임하며, `curl | sh` 실행 시 고정된 커밋 SHA를 최대 3회 재시도·벽시계 타임아웃(`LANGTOOLCHAIN_CLONE_TIMEOUT`, 기본 30초)으로 받아 실행한다. 설치·제거는 공유 배타 잠금(`acquire_lock`)과 5GB 디스크 여유 공간 검사로 보호된다.

| 서브커맨드/옵션 | 동작 | 입력 | 출력/종료코드 |
| :--- | :--- | :--- | :--- |
| `status` (`--status`) | 전역 SSOT(`.tool-versions`) 언어 8종 + `@oss` 48종 상태(`OK:bundle+ref`/`PARTIAL`/`MISSING`) + 프로젝트별 로컬 오버라이드 전체 출력 | `dev-toolchain/.tool-versions` 및 각 프로젝트 `.tool-versions` | stdout 통합 현황표. 종료 `0` |
| `current` (`--current`) | 현재 디렉터리(`$PWD`)의 로컬 `.tool-versions` 또는 상속 중인 전역 SSOT 출력 | `$PWD/.tool-versions` | stdout 버전 목록. 종료 `0` |
| `project <이름>` (`--project`) | 이름이 부분 일치(대소문자 무시)하는 프로젝트의 로컬 `.tool-versions` 조회 | `<이름>` 필터 문자열 | 일치 프로젝트별 `.tool-versions` 원문 출력. 종료 `0`/`1`(인자 누락) |
| `sync` (`--sync`) | 전역/로컬 `.tool-versions`의 `@oss` 기준 `upstream/` 클론, `bundles/<ref>.bundle` 생성, `<ref>/` worktree, `current`·`bin` 링크, 프로젝트 `.opensource/<name>` 및 `.git/info/exclude` 일괄 동기화 | `.tool-versions` `@oss` 선언, Git 네트워크(최초 클론 시) | `~/githubs/opensource/{in-use,to-study}/*` 및 프로젝트 `.opensource/*` 갱신. 종료 `0`/`1` |
| `workspace [status]` | `workspace/{repos,links}.tsv`와 실제 `~/githubs`·`$HOME` 심볼릭 링크를 비교해 `OK`/`MISSING`/`WRONG-*`/`DANGLING`/`UNTRACKED` 출력 | `workspace/repos.tsv`, `workspace/links.tsv` | 비교표 및 요약. 종료: `0`(일치), `1`(어긋남 있음), `2`(매니페스트 형식 오류) |
| `workspace link [--force] [--dry-run]` | `links.tsv`에 있는데 없는 링크 생성 (`--force`로 대상 불일치 링크 교체; 실제 파일/폴더는 절대 덮지 않음) | `workspace/links.tsv` | 링크 생성 계획(`+ ...`) 및 생성. 종료 `0`/`1` |
| `workspace bootstrap [--dry-run]` | `repos.tsv`에서 없는 저장소만 `git clone`(타임아웃 `WORKSPACE_GIT_TIMEOUT` 기본 300초) 후 `link` 수행 | `workspace/repos.tsv`, `links.tsv` | 누락 저장소 클론 및 링크 복원. 종료 `0`/`1` |
| `workspace capture [--dry-run]` | 현재 머신의 `coralstay` 저장소와 심볼릭 링크를 스캔해 `workspace/{repos,links}.tsv`를 결정적으로 재생성 | 현재 `~/githubs`, `$HOME` | `repos.tsv`, `links.tsv` 원자적 갱신. 종료 `0` |
| `workspace tools [status]` | `workspace/tools.tsv`의 선행 도구 8종 + `bin/*` 55종 실체 공급자 검사 및 `links.tsv` 대조 | `workspace/tools.tsv`, `links.tsv` | 도구별 상태표 및 요약. 종료: `0`(일치), `1`(어긋남), `2`(오류) |
| `workspace tools install [--dry-run]` | 빠진 도구만 `prereq` 확인 → `brew` → `cask` → `uv tool` → `dev-toolchain sync` → 저장소 빌드 → `link` 순으로 설치 (업그레이드/삭제 없음) | `workspace/tools.tsv`, `WORKSPACE_TOOLS_TIMEOUT`(기본 3600초) | 설치 실행/계획 출력. 종료: `0`(완료), `1`(선행도구 누락/설치 실패) |
| `workspace tools capture [--dry-run]` | `~/githubs/bin/*` 실체를 분류해 `workspace/tools.tsv` 재생성 (`prereq` 행 보존) | 현재 `~/githubs/bin/*` | `tools.tsv` 원자적 갱신. 종료 `0` |
| *(인자 없음)* / `--all` / `--yes` / `--dry-run` / `--local[=DIR]` | asdf 언어 런타임 7단계 설치기 실행 (`--all` 선택 생략, `--yes` 확인 생략, `--dry-run` 미리보기, `--local[=DIR]` 로컬 고정) | `.tool-versions`, `DRY_RUN`, `LANGTOOLCHAIN_REPO_URL`/`BRANCH`/`CLONE_TIMEOUT` | asdf/플러그인/시스템의존성/셸rc/런타임 설치 및 검증. 종료 `0`/`1`/`130`(Ctrl-C) |
| `help`, `--help`, `-h` | 통합 도움말 출력 | 없음 | stdout 도움말, 종료 `0` |

```bash
# 읽기 전용 상태 점검 (런타임·@oss·워크스페이스·bin 공급자)
dev-toolchain status
dev-toolchain current
dev-toolchain project doctree
dev-toolchain workspace status
dev-toolchain workspace tools status

# 변경 사항 미리보기 (dry-run)
dev-toolchain --all --dry-run
dev-toolchain workspace link --dry-run
dev-toolchain workspace tools install --dry-run

# @oss 동기화 및 새 머신 복원
dev-toolchain sync
dev-toolchain workspace bootstrap && dev-toolchain workspace tools install
```

---

#### 7. `dev-toolchain-uninstall`

- **심링크 경로**: [`~/githubs/bin/dev-toolchain-uninstall`](file:///Users/coralstay/githubs/bin/dev-toolchain-uninstall) → [`dev-tools/dev-toolchain/uninstall.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/uninstall.sh) → `exec sh scripts/uninstall/main.sh "$@"`
- **실제 소스**: [`dev-tools/dev-toolchain/scripts/uninstall/main.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/uninstall/main.sh)
- **소속 저장소**: `dev-tools/dev-toolchain`
- **역할 및 내부 동작 원리**:
  - `dev-toolchain`과 같은 배타 잠금(`acquire_lock`)을 획득하고, 대화형 확인(`Continue? [y/N]`)을 거친 뒤 6단계(`01_uninstall_runtimes.sh` → `02_remove_plugins.sh` → `03_clean_env_vars.sh` → `04_remove_system_deps.sh` → `05_purge_asdf_core.sh` → `06_validate_teardown.sh`)를 독립 프로세스로 실행한다. 설치 전 스냅샷(`lt_snapshot_prior_asdf_state`)을 기준으로 원래 있던 상태는 보존한다.

| 서브커맨드/옵션 | 동작 | 입력 | 출력/종료코드 |
| :--- | :--- | :--- | :--- |
| *(인자 없음)* | 대화형 확인 후 6단계 제거 실행 (TTY가 없으면 자동 진행) | `/dev/tty` 응답 (`y`/`yes`) | 제거 진행 로그 및 `06_validate_teardown.sh` 결과. 종료: `0`(깨끗함), `1`(취소/경고/세션 잔재) |
| `--yes` | 확인 프롬프트 생략하고 즉시 제거 실행 | 플래그 | 비대화형 제거 실행 |
| `--dry-run` | 실제 삭제·변경 없이 제거 예정 항목만 미리보기 | 플래그 | 미리보기 출력 후 종료 `0` |
| `-h`, `--help`, `help` | 도움말 출력 | 없음 | stdout 도움말, 종료 `0` |

```bash
# 제거 예정 항목만 안전하게 미리보기
dev-toolchain-uninstall --dry-run

# 확인 없이 즉시 제거
dev-toolchain-uninstall --yes
```

---

#### 8. `doctree`

- **심링크 경로**: [`~/githubs/bin/doctree`](file:///Users/coralstay/githubs/bin/doctree) → [`freeride/doctree/.venv/bin/doctree`](file:///Users/coralstay/githubs/freeride/doctree/.venv/bin/doctree)
- **실제 소스**: [`freeride/doctree/src/doctree/doctree_cli/command_dispatcher.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/doctree_cli/command_dispatcher.py) (`pyproject.toml` `[project.scripts] doctree = "doctree.doctree_cli.command_dispatcher:main"`)
- **소속 저장소 / 빌드**: `freeride/doctree` (`uv venv .venv && uv pip install --python .venv -e .`)
- **역할 및 내부 동작 원리**:
  - Google Drive 기술 도서 PDF 메타데이터 스냅샷(`snapshots/YYYY-MM-DD.json`), 16개 대분야·55개 세부분야 고정 분류 체계(`config/category_tree.yaml`, `config/content_category_map.yaml`), VirusTotal SHA-256 + 로컬 PDF 위험 태그 6종(`/JavaScript`, `/JS`, `/Launch`, `/EmbeddedFiles`, `/RichMedia`, `/XFA`) 이중 보안 감사, 프로젝트 레이아웃 프로필(`config/project_layout_profiles.yaml`), 그리고 로컬 학습 프로젝트 4단계 파이프라인(`sync`/`pull`/`organize`/`ocr`/`vlm`/`validate`/`migrate` → `scaffold` → `parse` → `practice` → `snippet`)을 총괄하는 통합 CLI다.
  - 모든 경계 예외는 `_boundary_guarded`가 포착해 `❌ <경계 접두어>: <상세>`와 종료 코드 `1`로 통일하며, `update` 실패 시 기존 스냅샷을 보존한다.

| 서브커맨드/옵션 | 동작 | 입력 | 출력/종료코드 |
| :--- | :--- | :--- | :--- |
| `-V`, `--version` | 설치된 `doctree` 버전(`0.1.0`) 출력 | 없음 | stdout 버전, 종료 `0` |
| `help [topic...]` | 전체 워크플로 또는 지정 서브커맨드(`layout get` 등 하위 액션 포함) 상세 도움말 출력 | `[topic...]` | stdout 도움말. 종료 `0`/`1`(미등록 명령) |
| `auth` | Google Drive OAuth 2.0(`drive.readonly`) 인증 및 `token.json` 생성·갱신 후 계정 대시보드 출력 | `credentials.json` / 브라우저 승인 | `token.json` 갱신 및 계정·용량 대시보드. 종료 `0`/`1` |
| `status` | 연동된 Google Drive 계정과 스토리지 사용량(GB/비율 게이지) 조회 | `token.json` | 터미널 대시보드. 종료 `0`/`1` |
| `classify [--snapshot PATH] [--category-tree PATH] [--content-map PATH] [--strict]` | 오프라인 로컬 스냅샷을 16대 분야·55개 세부분야로 분류·검토 | 스냅샷 JSON(생략 시 최신), 분류 YAML 2종 | 분류 트리 및 `[미분류·검토 대기]` 출력. 종료 `0`/`1`(`--strict` 미분류 존재 시) |
| `update [--snapshots-dir DIR] [--category-tree PATH] [--content-map PATH] [--strict]` | Drive 조회 → 분류 → 중복/명명 린팅 → VT 감사 → 5종 Diff → 오늘자 `snapshots/YYYY-MM-DD.json` 원자적 저장 | Drive API, `VIRUSTOTAL_API_KEY`(선택) | 스냅샷 JSON 생성 및 요약 출력. `--strict` 위반/0건 조회 시 기존 스냅샷 보존 후 종료 `1` |
| `audit [PATHS...] [--snapshot PATH] [--snapshots-dir DIR] [--vt-api-key KEY] [--vt-cache PATH] [--track] [--strict]` | 스냅샷 SHA-256 VT 평판 + 로컬 PDF 헤더/EOF/6대 위험 태그 점검 (`--track` 시 `.doctree-track.yaml` 스캐폴드·IR 검증 추가) | 로컬 PDF/디렉터리(생략 시 워크스페이스 전체 `contents/`) | 보안 점검 요약 및 경고 목록. 종료 `0`/`1`(`--strict` 위반 시) |
| `layout get [PROFILE] [FIELD] [--format yaml\|json\|lines] [--file PATH]` | 프로젝트 레이아웃 프로필(`handcrafted`/`research`/`toolchain`) 조회 | 프로필·필드(선택), `--format` | YAML/JSON/줄 단위 출력. 종료 `0`/`1` |
| `layout set\|add\|remove <PROFILE> <FIELD> <VALUES...> [--file PATH]` | 레이아웃 프로필 스칼라/목록 필드를 원자적 수정·추가·제거 | 프로필, 필드, 값/항목들 | `project_layout_profiles.yaml` 원자적 갱신. 종료 `0`/`1` |
| `sync [--snapshot PATH] [--snapshots-dir DIR] [--workspace-dir DIR] [--cache-file PATH]` | Drive 스냅샷(SHA-256) ⟷ 로컬 `*/contents/*.pdf`(SHA-256) 3-Way 정합성 대조 | 스냅샷 + 로컬 워크스페이스 | `[양쪽 일치 · 드라이브 전용 · 로컬 전용]` 리포트 및 해시 캐시 갱신. 종료 `0`/`1` |
| `pull <QUERY> <PROJECT> [--subdir SUB] [--output-name NAME] [--snapshot ...] [--workspace-dir ...] [--cache-file ...]` | Drive 스냅샷에서 ID/해시/제목 키워드로 도서를 찾아 `<PROJECT>/contents/<도서>/`로 다운로드 및 SHA-256 검증 | `query`, 대상 프로젝트 | PDF 다운로드 + 해시 검증 + 캐시 갱신. 종료 `0`/`1` |
| `organize <PROJECT> [--apply] [--workspace-dir DIR] [--cache-file PATH]` | `contents/*.pdf`를 `contents/<도서명>/<도서명>.pdf`로 정리 (기본 dry-run, `--apply`로 실제 이동) | 프로젝트명/경로 | 이동 계획표 또는 실제 이동 + 캐시 갱신. 종료 `0`/`1` |
| `ocr <PROJECT> [BOOK] [--status] [--start N] [--end M] [--mode ocr\|text\|both] [--force] [--scale F] [--workers N] [--search KW] [--export-md] [--output PATH]` | macOS Apple Vision OCR(`ocr_pdf.swift`) 실행, 진행 현황(`--status`), 키워드 검색(`--search`), 단일 MD 내보내기(`--export-md`) | 프로젝트, 도서 검색어 | `.ocr/` 텍스트 추출 / 현황표 / 검색 결과 / `<도서>_FULL.md`. 종료 `0`/`1` |
| `vlm <PROJECT> <BOOK> [--lang L] [--force] [--no-self-correct] [--no-escalation] [--strict] [--workspace-dir DIR]` | `.ocr/` PNG+OCR에 대해 2단 VLM 정제(`.vlm.txt` → `.md`)·Lexical Diff·1회 자기교정/역추적 실행 | 프로젝트, 도서명, `google-genai` | 처리/합격/실패/스킵 요약. 종료 `0`/`1`(`--strict` 실패 페이지 존재 시) |
| `validate <PROJECT> [BOOK] [--lang L] [--workspace-dir DIR]` | `content_data/` 섹션 IR 및 레거시 모듈의 필수 스키마·다언어 구문 일괄 검증 | 프로젝트, 도서 필터(선택) | 통과 요약 또는 오류 상위 20건 출력. 종료 `0`/`1` |
| `migrate <SOURCE_DIR> [--output-dir DIR] [--overwrite]` | 레거시 `.py` 데이터 모듈(`ITEMS`/`ITEM`/`ENGINE`/`SECTIONS`)을 통합 섹션형 `.txt` IR로 일괄 변환 | 소스 디렉터리 | 변환/건너뜀/항목 수 요약 및 `.txt` IR 출력. 종료 `0`/`1` |
| `scaffold <PROFILE> <PATH> [--file PATH] [--overwrite] [--check]` | `handcrafted`/`research`/`toolchain` 표준 디렉터리·문서·`scripts/*.sh`·`.gitignore` 생성 또는 규격 검증(`--check`) | 프로필명, 대상 경로 | 생성/보존 요약 또는 누락 항목 오류. 종료 `0`/`1` |
| `parse <TARGET> [--book B] [--start N] [--end M] [--lang L] [--force] [--output-dir DIR] [--verify] [--strict] [--dot-bin PATH]` | `--book` 시 `.ocr` → 섹션 `.txt` IR 구조화; 기본은 PDF → 페이지별 `.txt`·크롭 `.png`·DOT `.svg`·`index.json` + 5대 동일성 검증 | PDF 파일 또는 프로젝트 디렉터리 | `content_data/<도서>/` 산출물 + PASS/WARN 요약. 종료 `0`/`1` |
| `practice <TARGET> [--practice-dir DIR] [--lang py\|cpp\|java\|sql] [--overwrite] [--check] [--dot-bin PATH]` | `content_data/` 기반 `practice/<도서>/<장>/<절>/` 4대 표준 파일(`README.md`, `PITFALLS.md`, `main.*`, `test.*`) 생성/보강 또는 검증(`--check`) | `content_data` 또는 프로젝트 디렉터리 | 실습 패키지 생성·PITFALLS 백필 또는 누락 검증. 종료 `0`/`1` |
| `snippet [QUERY] [--path DIR] [--list] [--status] [--verify SYMBOL] [--reviewer NAME] [--export [OUT]] [--export-blog [DIR]]` | `practice/` 내 `[[snippet]]`/`@snippet` 추출, SHA-256 인간 검증(`--verify`), 마크다운 대시보드(`tips/snippets.md`)·블로그 포스트(`tips/posts/`) 발행 | 프로젝트/practice 경로, 심볼·키워드 | 레지스트리(`tips/snippets_registry.json`), 대시보드/블로그 MD, 상태 리포트. 종료 `0`/`1` (`Ctrl-C` 시 `130`) |

```bash
# 오프라인 분류 트리 검토 및 보안 감사 (읽기 전용)
doctree classify
doctree audit --strict
doctree sync

# 레이아웃 프로필 조회 및 프로젝트 규격 검증
doctree layout get handcrafted directories --format lines
doctree scaffold handcrafted ~/githubs/freeride/databases --check

# 도서 OCR 현황 조회 및 스니펫 상태 확인
doctree ocr handcrafted-python --status
doctree snippet --path ~/githubs/freeride/handcrafted-cpp --status
```

---

#### 9. `git-commit-tool`

- **심링크 경로**: [`~/githubs/bin/git-commit-tool`](file:///Users/coralstay/githubs/bin/git-commit-tool) → [`coralstay-software-factory/components/coding-agent-git-commit-tool/install.sh`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/install.sh)
- **실제 훅 본체**: [`hooks/prepare-commit-msg`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/hooks/prepare-commit-msg), [`githooks/`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/githooks)
- **소속 저장소**: `coralstay-software-factory/components/coding-agent-git-commit-tool`
- **역할 및 내부 동작 원리**:
  - 대상 Git 저장소에 커밋 가능한 공용 훅 디스패처 `.githooks/{pre-commit,prepare-commit-msg}`와 플러그인(`.githooks/prepare-commit-msg.d/10-commit-format`, `.githooks/pre-commit.d/20-source-header`)을 설치하고 `core.hooksPath=.githooks`, `commit.template`을 설정한다.
  - 이미 다른 `core.hooksPath`나 수동 `.git/hooks/*`가 있으면 **Fail-Closed**로 덮어쓰지 않고 종료 `1`한다.
  - `.githooks/` 플러그인이 커밋 시 `git-commit-tool hook prepare-commit-msg "$@"`를 호출하면, `hooks/prepare-commit-msg`를 `exec`하여 커밋 메시지 형식 검증(`gitformat.conf`)과 AI/출처 트레일러 삽입을 수행한다(`--no-verify`로도 우회 불가).

| 서브커맨드/옵션 | 동작 | 입력 | 출력/종료코드 |
| :--- | :--- | :--- | :--- |
| `[install] [--plugins 이름,...] [target-repo-dir]` | 대상 Git 저장소(생략 시 `$PWD`)에 `.githooks/` 디스패처 + 선택 플러그인 복사, `core.hooksPath=.githooks` 및 `commit.template` 설정 (기존 커스텀 파일 보존) | 플러그인명: `commit-format`, `source-header` (생략 시 둘 다). 대상 Git 저장소 경로 | `.githooks/` 생성·유지 로그, git config 갱신. 종료: `0`(성공), `1`(비-git 저장소·충돌 `hooksPath`·비관리 훅·알 수 없는 플러그인·`python3` 부재) |
| `migrate [--plugins 이름,...] [target-repo-dir]` | 옛 방식(`core.hooksPath=<클론>/hooks`) 설치를 `.githooks` 구조로 멱등 마이그레이션 | 대상 Git 저장소 경로 | `.githooks/` 생성 및 `core.hooksPath=.githooks` 전환. 종료 `0`/`1` |
| `hook prepare-commit-msg <훅 인자...>` | `.githooks/prepare-commit-msg.d/10-commit-format` 플러그인 내부 진입점 (`hooks/prepare-commit-msg`를 `exec`) | Git 훅 인자(`$1=메시지 파일`, `$2=source`, `$3=ref`) | 커밋 메시지 검증 + 트레일러 삽입. 종료: `0`(통과), `1`(규칙 위반/미지원 훅) |
| `--no-global` | 하위 호환용 no-op 플래그 (전역 설치 안 함) | 플래그 | 무시하고 진행 |
| `--global` | 폐지된 전역 `init.templateDir` 옵션 — 즉시 거부 및 안내 출력 | 플래그 | stderr 폐지 안내 후 종료 `1` |
| `-h`, `--help`, `help` | 사용법 출력 | 없음 | stdout 사용법, 종료 `0` |

```bash
# 현재 저장소에 commit-format + source-header 훅 설치
git-commit-tool

# 특정 저장소에 commit-format 플러그인만 설치
git-commit-tool install --plugins commit-format ~/githubs/my-repo

# 옛 방식 hooksPath 설치를 .githooks로 마이그레이션
git-commit-tool migrate ~/githubs/my-repo
```

---

#### 10. `krayctl`

- **심링크 경로**: [`~/githubs/bin/krayctl`](file:///Users/coralstay/githubs/bin/krayctl) → [`dev-tools/ebpf-wire-to-code-tracer/krayctl`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/krayctl)
- **실제 모듈**: [`kray/__init__.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/kray/__init__.py), [`kray/help_docs.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/kray/help_docs.py), [`kray/host_ops.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/kray/host_ops.py), [`kray/verify_scenarios.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/kray/verify_scenarios.py), [`kray/remote_target.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/kray/remote_target.py)
- **소속 저장소**: `dev-tools/ebpf-wire-to-code-tracer`
- **역할 및 내부 동작 원리**:
  - 셸 스크립트 없이 순수 Python 3 `execve`(`shell=False`)로 동작하는 **7-Layer eBPF Wire-to-Code Tracer** 운영 제어 CLI(`v2.0.0`).
  - macOS 호스트에서는 `rsync`로 워크스페이스를 Rocky Linux 9.8 aarch64 VM(`KRAY_HOST`/`VM_HOST`, 기본 `ebpf-vm`, 디렉터리 `KRAY_DIR`/`VM_DIR`, 기본 `ebpf-wire-to-code-tracer`)에 동기화한 뒤 `ssh`로 `kray/remote_target.py`를 호출하며, Linux 게스트 안에서는 로컬 직접 실행한다.
  - BSD `<sysexits.h>` 표준 종료 코드(`0` OK, `2` 잘못된 명령, `64` USAGE, `65` DATAERR, `69` UNAVAILABLE, `70` SOFTWARE, `71` OSERR, `77` NOPERM)와 stdout/stderr 스트림 분리를 엄격히 준수한다.

| 서브커맨드/옵션 | 동작 | 입력 | 출력/종료코드 |
| :--- | :--- | :--- | :--- |
| `-v`, `-V`, `--version`, `version` | 버전(`2.0.0`) 및 타겟 커널 정보 출력 | 없음 | stdout 버전 정보, 종료 `0` |
| `-h`, `--help`, `help [subcmd]` | 전체 도움말 또는 개별 서브커맨드 매뉴얼 출력 | `[subcmd]` (예: `trace`, `verify`, `proto`) | stdout 매뉴얼, 종료 `0` |
| `status` | 타겟 VM SSH 연결, 커널 릴리스, BTF(`/sys/kernel/btf/vmlinux`), BPF JIT, Clang, bpftool, Cgroups v2 점검 | `KRAY_HOST`, `KRAY_DIR` | 환경 진단 리포트. 종료 `0`(정상)/`1`(비정상) |
| `sync` | 로컬 워크스페이스를 타겟 VM으로 `rsync -avz --delete` 동기화 (`.git`, `references`, 바이너리 제외) | `KRAY_HOST`, `KRAY_DIR` | 동기화 로그. 종료: `rsync` 종료 코드 |
| `build` | `sync` 후 VM에서 6개 마이크로 BPF 모듈, 통합 `tracer_kernel_bpf.o`, `tracer_kernel.skel.h`, `tracer_daemon`, `test_progs`, `mock_server`, `libcrypto_mock.so` 컴파일 | 타겟 VM 컴파일러/bpftool | 원격 빌드 로그. 종료 `0`/`!=0` |
| `selftest [all\|l2\|l3\|l4\|l5\|l6\|l7]` | `sync` 후 VM에서 네이티브 C BPF 스켈레톤 셀프테스트(`sudo ./test_progs <layer>`) 실행 | 레이어 필터(기본 `all`) | 7개 레이어 셀프테스트 PASS/FAIL 결과. 종료 `0`/`1` |
| `trace [옵션] [URL_PATH]` | 실시간 7-Layer eBPF 추적 실행 (`-L/--layer 2..7`, `-j/--json`, `-p/--port`, `-t/--pid`, `-i/--iface`, `-b/--binary`, `-s/--symbol`, `-o/--offset`, `-m/--min-latency-us`, `-d/--duration`, `-c/--max-events`, `-u/--url`, `-v/--verbose`, `--no-autostart`, `--proto`) | 필터/타겟 옵션 및 URL 경로(기본 `/compute?input=live_kray_eval`) | stdout: 상관 텔레메트리 또는 순수 JSONL(`-j`). 종료: `tracer_daemon` sysexits 코드 |
| `verify [list\|incidents\|all-11\|all-20\|all-100\|1..100\|inc1..inc20] [--live\|-l]` | 100개 실전 프로덕션 I/O·커널·장애 시나리오 명세 조회(기본) 또는 타겟 VM 실시간 실행(`--live`) | 시나리오 번호/별칭/배치명, `--live` | 시나리오 상세 카드 또는 실시간 커널 검증 결과. 종료 `0`/`2`(미등록 시나리오)/`1`(검증 실패) |
| `proto` (`frame`) `<list\|ports\|ieee\|inspect <proto>\|test>` | `kray_proto_dissector.py` 호출 — 22종 프로토콜 목록, 4대 포트 그룹, IEEE 802 표준, 패킷 트리/헥스덤프, 22/22 비트 정확 디코드 테스트 | 액션 및 프로토콜 ID(예: `http1`, `wifi`, `postgres`, `kafka`) | 프로토콜 분석 출력. 종료 `0`/`1` |
| `test [--failure\|-f] [--cli\|-c] [--scenarios\|-m] [--remote\|-r] [--suite\|-s] [--all]` | 기본: `test_live_packets.py`; 옵션별 실패조건(8종)·TLPI CLI 표준·105 시나리오 매트릭스·24개 통합 스위트·전체 7대 스위트 실행 | 테스트 모드 플래그 | 각 테스트 스위트 결과. 종료 `0`/`1` |
| `claims` | 타겟 VM에서 6대 실증 클레임(커널·ARM64 `dmb ishld`·방어 맵 BTF·라이브 BPF 로드·TLPI CLI·실패조건 5회) 검증 | `KRAY_HOST` | 6대 클레임 검증 로그. 종료 `0`/`1` |
| `run-all` | 7대 마스터 자동 테스트 스위트(350/350 테스트) 순차 전체 실행 | 로컬 + 타겟 VM | 전체 스위트 PASS/FAIL 요약. 종료 `0`/`1` |
| `chaos` | `test_verification_suite.py -v -k "adv_04\|adv_05\|adv_06\|adv_08"` 카오스/퍼징 스트레스 테스트 실행 | 없음 | 카오스 테스트 결과. 종료 `0`/`1` |
| `dashboard` | `tracer_agent.py`로 `trace_dashboard.html`·SVG 재생성 후 macOS `open`으로 브라우저 열기 | 없음 | `trace_dashboard.html`, `trace_output.{dot,svg}`, `ai_diagnosis.json`. 종료 `0`/`1` |
| `inspect` | `bpftool`, `ip`, `ss`, `curl`, `trace_pipe` 등 리눅스 운영자 명령 치트시트 출력 | 없음 | stdout 치트시트, 종료 `0` |
| `install [--user\|--system\|-s]` / `uninstall [--user\|--system]` | `~/.local/bin/krayctl` 또는 `/usr/local/bin/krayctl` 심링크 설치/제거 | 설치 범위 플래그 | 심링크 생성/제거. 종료 `0` |

```bash
# 로컬 오프라인 22종 프로토콜 검사 (VM 불필요)
krayctl proto list
krayctl proto inspect postgres
krayctl proto test

# 100개 실전 시나리오 카탈로그 확인 및 VM 실시간 실행
krayctl verify list
krayctl verify 1
krayctl verify 1 --live

# 타겟 VM 헬스체크 및 L4 TCP 계층 JSONL 추적
krayctl status
krayctl trace -L 4 -j -d 3
```

---

#### 11 & 12. `omnivim` 및 `omnivim-ai`

- **심링크 경로**:
  - [`~/githubs/bin/omnivim`](file:///Users/coralstay/githubs/bin/omnivim) → [`dev-tools/omnivim/bin/omnivim`](file:///Users/coralstay/githubs/dev-tools/omnivim/bin/omnivim) → `exec python3 scripts/omnivim_ai.py "$@"`
  - [`~/githubs/bin/omnivim-ai`](file:///Users/coralstay/githubs/bin/omnivim-ai) → [`dev-tools/omnivim/bin/omnivim-ai`](file:///Users/coralstay/githubs/dev-tools/omnivim/bin/omnivim-ai) → `exec python3 scripts/omnivim_ai.py "$@"`
- **실제 소스**: [`dev-tools/omnivim/scripts/omnivim_ai.py`](file:///Users/coralstay/githubs/dev-tools/omnivim/scripts/omnivim_ai.py)
- **소속 저장소**: `dev-tools/omnivim`
- **역할 및 내부 동작 원리**:
  - `omnivim`과 `omnivim-ai`는 완전히 동일한 래퍼로, OmniVim의 헤드리스 Neovim 키 실행·실습 자동 채점·macOS GUI 자동화(`computer_use.py`) 엔진을 제공한다.
  - `exec`/`solve`는 `nvim --clean --headless -n`에서 `scripts/headless_plugin_shims.lua`를 로드하고 `vim.api.nvim_replace_termcodes` + `vim.api.nvim_feedkeys(..., 'x', false)`로 실제 키 입력(`<Esc>`, `<C-v>`, 텍스트 객체, `.` 반복 등)을 10초 타임아웃 하에 실행·저장한다.
  - 모든 서브커맨드가 `--json` 공통 플래그를 지원하여 AI 에이전트가 구조화된 JSON으로 입출력할 수 있다.

| 서브커맨드/옵션 | 동작 | 입력 | 출력/종료코드 |
| :--- | :--- | :--- | :--- |
| `--json` *(전역/공통)* | 모든 서브커맨드 출력을 기계 판독용 JSON으로 포맷 | 플래그 | stdout JSON |
| `tips [--chapter CH] [--keyword KW]` | 144개 실습 팁 목록과 현재 완료 상태(`DONE`/`TODO`) 조회 | `--chapter`, `--keyword` 필터(선택) | 팁 목록(텍스트 또는 JSON). 종료 `0` |
| `tip <id>` | 특정 팁의 개념·미션·권장 키·현재 파일·정답·완료 여부 상세 조회 | `<id>` (정수 `1..144`) | 상세 명세. 종료: `0`(존재), `1`(미존재, 텍스트 모드) |
| `exec --file <PATH> --keys <KEYS>` | 임의 로컬 파일에 Vim 키스트로크를 헤드리스 Neovim으로 직접 적용 | `--file` 대상 경로, `--keys` Vim 키 문자열 | 파일 수정 결과. 종료 `0`(성공)/`1`(실패) |
| `solve <id> [--keys <KEYS>]` | 팁을 원본으로 `reset` → 키스트로크(생략 시 권장 키) 헤드리스 실행 → `check` 자동 채점 | `<id>`, `--keys`(선택) | PASS/FAIL 및 diff 보고서. 종료 `0`(PASS)/`1`(FAIL) |
| `check <id>` | `difflib.unified_diff`로 실습 파일과 정답 파일 정확 일치 판정 | `<id>` | PASS/FAIL 및 diff. 종료 `0`/`1` |
| `reset <id>` | `.original_*` 백업에서 해당 팁의 `practice.*` 원본 복구 | `<id>` | 복구 경로. 종료 `0`/`1` |
| `gui <action> [--app <APP>]` | macOS AppleScript(`osascript`)로 JetBrains/VS Code에 OmniVim 통합 단축키 주입 | `<action>` (22종: `compile`, `run-test`, `debug`, `format`, `rename`, `focus-editor`, `explorer`, `terminal` 등), `--app`(선택) | 주입 성공/실패 메시지. 종료 `0`/`1` |
| `keymaps` | 크로스-IDE 통합 키맵 매트릭스(`<Space>` 리더 및 7대 니모닉 프리픽스) 출력 | 없음 | 키맵 매트릭스(텍스트/JSON). 종료 `0` |

```bash
# 팁 목록 JSON 조회 및 1번 팁 상세 확인
omnivim tips --chapter ch01 --json
omnivim-ai tip 1

# 1번 팁 헤드리스 자동 풀이·채점 후 원복
omnivim-ai solve 1 --json
omnivim-ai reset 1

# 통합 키맵 조회 및 macOS GUI 액션 주입
omnivim keymaps
omnivim-ai gui format --app "IntelliJ IDEA"
```

---

#### 13. `practice` (OmniVim 실습 런처)

- **심링크 경로**: [`~/githubs/bin/practice`](file:///Users/coralstay/githubs/bin/practice) → [`dev-tools/omnivim/bin/practice`](file:///Users/coralstay/githubs/dev-tools/omnivim/bin/practice) → `exec bash scripts/practice.sh "$@"`
- **실제 소스**: [`dev-tools/omnivim/scripts/practice.sh`](file:///Users/coralstay/githubs/dev-tools/omnivim/scripts/practice.sh), [`scripts/interactive_menu.py`](file:///Users/coralstay/githubs/dev-tools/omnivim/scripts/interactive_menu.py)
- **소속 저장소**: `dev-tools/omnivim`
- **역할 및 내부 동작 원리**:
  - 144개 Practical Vim 실습 팁의 미션 요약을 터미널에 출력하고, 지정한 에디터(Vim/Neovim/VS Code/IntelliJ IDEA/CLion/PyCharm)로 `practice.*` 파일을 연다.
  - 인자 없이 TTY 터미널에서 실행하거나 `-i`/`--interactive`를 넘기면 `interactive_menu.py`로 `exec`하여 `fzf` + `bat` 실시간 README 미리보기 TUI 런처를 띄운다.

| 서브커맨드/옵션 | 동작 | 입력 | 출력/종료코드 |
| :--- | :--- | :--- | :--- |
| *(인자 없음, TTY)* / `-i`, `--interactive` | `fzf` 기반 144팁 대화형 검색·미리보기 TUI 실행 후 선택한 팁 열기 | 에디터 옵션 전달 가능 | `practice.sh <선택팁>`으로 프로세스 교체(`execvp`). 비-TTY 시 종료 `1` |
| `<tip_number \| tip_name \| tip_dir>` | 해당 팁의 미션 요약 출력 후 에디터로 `practice.*` 열기 | 팁 번호(`1`), 이름(`tip01`), 부분 문자열 또는 경로 | 에디터 실행. 미존재 시 종료 `1` |
| `--vim` *(기본)* / `--nvim` / `--code` / `--idea` / `--clion` / `--pycharm` | 실습 파일을 열 에디터 지정 (JetBrains 3종은 macOS `open -a` 사용) | 팁 인자 뒤에 결합 | 지정 에디터 실행 |
| `--list` | `practice/` 아래 전체 팁 목록과 README 제목 출력 | 플래그 | stdout 팁 목록, 종료 `0` |
| `-h`, `--help` | 사용법 출력 | 없음 | stdout 사용법, 종료 `0` |

```bash
practice                  # fzf 대화형 TUI 런처 실행
practice 1                # Tip 1을 기본 vim으로 열기
practice 113 --nvim       # Tip 113을 Neovim으로 열기
practice 87 --code        # Tip 87을 VS Code로 열기
practice --list           # 전체 144팁 목록 조회
```

---

#### 14. `reset` (OmniVim 실습 초기화)

- **심링크 경로**: [`~/githubs/bin/reset`](file:///Users/coralstay/githubs/bin/reset) → [`dev-tools/omnivim/bin/reset`](file:///Users/coralstay/githubs/dev-tools/omnivim/bin/reset) → `exec bash scripts/reset.sh "$@"`
- **실제 소스**: [`dev-tools/omnivim/scripts/reset.sh`](file:///Users/coralstay/githubs/dev-tools/omnivim/scripts/reset.sh)
- **소속 저장소**: `dev-tools/omnivim`
- **역할 및 내부 동작 원리**:
  - 각 팁 폴더의 숨김 원본 백업 파일(`.original_*`)을 대상 `practice.*` 파일로 덮어써 편집 전 초기 상태로 복원한다. *(주의: macOS 기본 `/usr/bin/reset` 터미널 초기화 명령과 이름이 같으므로 `~/githubs/bin`이 PATH 앞에 있으면 OmniVim `reset`이 우선 실행된다.)*

| 서브커맨드/옵션 | 동작 | 입력 | 출력/종료코드 |
| :--- | :--- | :--- | :--- |
| `<tip_number \| tip_name \| tip_dir>` | 지정 팁 하나의 `practice.*`를 `.original_*`에서 복구 | 팁 번호·이름·경로 | 복구 완료 메시지. 종료 `0`/`1`(미존재 또는 백업 누락) |
| `--all` | 전체 144개 팁의 모든 실습 파일을 최초 상태로 일괄 덮어쓰기 복구 *(파괴적)* | 플래그 | 전체 복구 완료 출력. 종료 `0` |
| `-h`, `--help` | 사용법 출력 | 없음 | stdout 사용법, 종료 `0` (인자 생략 시 종료 `1`) |

```bash
reset 1
reset tip08
reset --all
```

---

#### 15. `source-header`

- **심링크 경로**: [`~/githubs/bin/source-header`](file:///Users/coralstay/githubs/bin/source-header) → [`dev-tools/source-header/source-header.py`](file:///Users/coralstay/githubs/dev-tools/source-header/source-header.py)
- **소속 저장소**: `dev-tools/source-header`
- **역할 및 내부 동작 원리**:
  - 외부 패키지 없이 Python 3 표준 라이브러리와 `git`만으로 소스 파일 머리 주석의 YAML 헤더(`--- ... ---`)를 파싱·검사·생성·갱신하는 도구다.
  - 확장자별 주석 접두사(`.py`/`.sh`/`.yaml`/`.toml`/`.rb` → `#`, `.js`/`.ts`/`.go`/`.rs`/`.java`/`.c`/`.cpp`/`.kt`/`.swift` → `//`, `.sql`/`.lua` → `--`, `.md` → 접두사 없음)를 자동 처리하고, 저장소 루트의 `.source-header.json`(`include`/`exclude` 글롭)과 `.mailmap`을 해석한다.
  - **10대 규칙 엔진(`RULES`)**: 헤더 누락/미닫힘(`H001`/`H002`), 필수 필드(`title`, `description`, `authors`, `license`, `status`, `created_date`, `updated_date`) 누락/빈 값(`F001`/`F005`), 미지 필드(`F002`), 타입 오류(`F003`/`F004`), 상태값(`draft`/`review`/`published`/`deprecated`/`archived`, `S001`), 날짜 형식(`D001`), 수명주기 필수 필드(`B1`~`B3`), 날짜 순서(`B4`), SPDX 라이선스 식·`SPDX-License-Identifier` 일치·저장소 `LICENSE` 계열 비교(`B5`/`L1`/`L2`), `upstream`의 `THIRD_PARTY_NOTICES.md` 등재(`B6`), `--staged` 본문 변경 시 `updated_date` 오늘 날짜 일치(`B8`) 및 부분 staged 차단(`B9`).

| 서브커맨드/옵션 | 동작 | 입력 | 출력/종료코드 |
| :--- | :--- | :--- | :--- |
| `lint [paths...] [--staged] [--since REF] [--strict]` | 헤더 규칙 검사 (`--staged`는 작업 트리가 아닌 `git show :path` 인덱스 검사 + B8 검사, `--since REF`는 CI용 diff 검사, `--strict`는 `F002`도 error 승격) | 파일/디렉터리(기본 `.`), `--staged`, `--since REF`, `--strict` | `<path>:<line>: <level>: <msg> (<code>)` 형식 출력. 종료: `0`(오류 없음), `1`(error 1건 이상), `2`(경로/ref 없음) |
| `init [paths...] [--license SPDX]` | 헤더가 없는 파일에만 `git log --follow --use-mailmap`으로 유도한 기본 헤더를 멱등 삽입 (기존 헤더 유지) | 파일/디렉터리(기본 `.`), `--license`(선택) | `<file>: header added`. 종료 `0` |
| `fix --staged` | stage된 파일 중 HEAD 대비 본문이 바뀐 파일의 `updated_date`만 오늘 날짜로 갱신하고 `git add` 재스테이징 (부분 staged 파일은 `B9` 오류로 보호) | `--staged` *(필수)* | `<file>: updated_date old -> new` 또는 `B9` 오류. 종료: `0`(성공), `1`(`B9` 오류), `2`(`--staged` 누락) |
| `status [paths...] [--status STATUS] [--task TASK_ID]` | 모든 소스 헤더를 모아 `STATUS / FILE / TASK / UPDATED` 프로젝트 상태 표 출력 | 경로(기본 `.`), `--status`, `--task`(대소문자 무시) | 정렬된 상태 표. 종료 `0` |
| `new <path> --title TITLE [--task ID] [--description DESC] [--license SPDX]` | 헤더(및 `.sh`/`.bash` shebang)가 채워진 새 소스 파일 생성 | 생성 경로, `--title` *(필수)*, 선택 메타데이터 | `<path>: created`. 종료: `0`(생성), `1`(이미 존재), `2`(주석 미지원 확장자) |
| `hook pre-commit` | `.githooks/pre-commit.d/20-source-header` 진입점 — 루트에 `.source-header.json`이 있을 때만(opt-in) `fix --staged` → `lint --staged` 순차 실행 | `pre-commit` | `fix` 실패 시 즉시 중단(B1), 이어서 `lint` 결과 반환. 종료 `0`/`1` |

```bash
# 현재 저장소 전체 헤더 린트 / staged 커밋 직전 검사
source-header lint
source-header lint --staged --strict

# 헤더 없는 파일에 git 이력 기반 헤더 일괄 초기화
source-header init src/

# 커밋 전 staged 파일 updated_date 자동 갱신 및 재스테이징
source-header fix --staged

# 특정 태스크·상태별 파일 현황 조회 및 새 파일 생성
source-header status --status draft --task TASK-1
source-header new scripts/helper.py --title helper --task TASK-2 --description "보조 스크립트"
```

---

#### 16. `work-order`

- **심링크 경로**: [`~/githubs/bin/work-order`](file:///Users/coralstay/githubs/bin/work-order) → [`coralstay-software-factory/components/claude-code-agile-hooks/scripts/work_order.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/scripts/work_order.py)
- **소속 저장소**: `coralstay-software-factory/components/claude-code-agile-hooks`
- **역할 및 내부 동작 원리**:
  - Backlog.md 프로젝트(`backlog/config.yml` 필수)의 `backlog/tasks/*.md` 프론트매터에서 `dependencies:`를 직접 파싱(서브프로세스 없음)하여, 미완료(상태가 `Done`이 아닌) 태스크를 **Kahn 위상 정렬**로 병렬/순차 실행 단계(Level 1..N)로 정렬해 `backlog/work-order.md`를 생성한다.
  - 첫 줄에 `<!-- work-order-hash: <sha256> -->`(미완료 ID + 의존성 집합만의 해시)를 기록하여 `require_work_order.py` 훅이 파일 재생성 없이 최신 여부를 판정할 수 있게 한다. 순환 의존 감지 시 **Fail-Closed**로 파일을 쓰지 않고 순환 경로를 출력하며 종료 `1`한다.

| 서브커맨드/옵션 | 동작 | 입력 | 출력/종료코드 |
| :--- | :--- | :--- | :--- |
| `[project_dir]` | `backlog/tasks/*.md` 의존성을 Kahn 위상 정렬하여 `backlog/work-order.md` 덮어쓰기 생성 | 프로젝트 경로 (생략 시 `$PWD`) | `<project_dir>/backlog/work-order.md` 작성, stdout `작성: <경로>`. 종료: `0`(성공), `1`(`backlog/config.yml` 없음 또는 순환 의존), `2`(인자 2개 이상) |
| `-h`, `--help`, `help` | 사용법 출력 | 없음 | stdout 사용법, 종료 `0` |

```bash
# 현재 Backlog 프로젝트의 작업 순서표 생성/갱신
work-order

# 특정 저장소 경로를 지정해 작업 순서표 생성
work-order ~/githubs/coralstay-software-factory
```

---

### A-2. 외부 오픈소스 / 언어 / 개발 도구 CLI (39종 전수)

모든 외부 CLI는 `~/githubs/bin/<명령>` → `../opensource/in-use/<프로젝트>/current/...` 심볼릭 링크 구조를 거쳐 실체 바이너리로 연결된다(`brew` 30, `cask` 1, `oss` 6, `uv-tool` 1, `system` 1). 아래 7개 카테고리로 전수 정리한다.

#### 1) 런타임·백로그·GitHub·도움말 (4종)

| 명령어 | 심링크 타겟 → 실체 경로 (공급자·버전) | 역할 | 자주 쓰는 핵심 사용법 (예시) | 주요 입력 / 출력·종료코드 |
| :--- | :--- | :--- | :--- | :--- |
| `asdf` | [`../opensource/in-use/asdf/current/bin/asdf`](file:///Users/coralstay/githubs/opensource/in-use/asdf/current/bin/asdf) → `/opt/homebrew/Cellar/asdf/0.20.0/bin/asdf` (`brew` `0.20.0`) | 다언어 런타임 버전 매니저 (`.tool-versions` SSOT 기반) | `asdf current` · `asdf list` · `asdf install` · `asdf set -u python 3.12.13` · `asdf plugin list` | 입력: `~/.tool-versions`·로컬 `.tool-versions` / 출력: 활성 버전·플러그인 목록, 종료 `0`/`1` |
| `backlog` | [`../opensource/in-use/Backlog.md/current/dist/backlog`](file:///Users/coralstay/githubs/opensource/in-use/Backlog.md/current/dist/backlog) → [`Backlog.md/.../backlog`](file:///Users/coralstay/githubs/opensource/in-use/Backlog.md/upstream/node_modules/backlog.md-darwin-arm64/backlog) (`oss` `v1.55.3`) | Markdown 기반 로컬 칸반·드래프트·태스크·의사결정 관리 CLI | `backlog task list --plain` · `backlog task view TASK-1 --plain` · `backlog draft create "제목"` · `backlog draft promote DRAFT-1` · `backlog task edit TASK-1 -s "In Progress" --check-ac 1` · `backlog board` | 입력: `backlog/{config.yml,tasks,drafts,decisions}` / 출력: 카드 MD 생성·갱신, 종료 `0`/`1` |
| `gh` | [`../opensource/in-use/gh/current/bin/gh`](file:///Users/coralstay/githubs/opensource/in-use/gh/current/bin/gh) → `/opt/homebrew/Cellar/gh/2.102.0/bin/gh` (`brew` `2.102.0`) | GitHub 공식 CLI (저장소·PR·이슈·Actions·SSH 키·REST/GraphQL API) | `gh auth status` · `gh repo view --json visibility,isArchived` · `gh pr create --fill` · `gh pr list --state all` · `gh run watch` · `gh api repos/<owner>/<repo>/commits/main` | 입력: GitHub API 토큰·옵션 / 출력: 표·JSON(`--json`, `-q`), 종료 `0`/`1`/`4`(미인증) |
| `tldr` | [`../opensource/in-use/tlrc/current/bin/tldr`](file:///Users/coralstay/githubs/opensource/in-use/tlrc/current/bin/tldr) → `/opt/homebrew/Cellar/tlrc/1.13.1/bin/tldr` (`brew` `1.13.1`) | Rust 기반 고속 tldr-pages 명령어 요약 매뉴얼 클라이언트 (`tlrc`) | `tldr tar` · `tldr rsync` · `tldr --update` · `tldr -p linux ip` | 입력: 명령어명·플랫폼 / 출력: 핵심 실전 예시 카드, 종료 `0`/`1`(미등록 페이지) |

#### 2) 에디터·터미널·멀티플렉서·Git 뷰어·코드 통계 (8종)

| 명령어 | 심링크 타겟 → 실체 경로 (공급자·버전) | 역할 | 자주 쓰는 핵심 사용법 (예시) | 주요 입력 / 출력·종료코드 |
| :--- | :--- | :--- | :--- | :--- |
| `nvim` | [`../opensource/in-use/neovim/current/bin/nvim`](file:///Users/coralstay/githubs/opensource/in-use/neovim/current/bin/nvim) → `/opt/homebrew/Cellar/neovim/0.12.5_1/bin/nvim` (`brew` `0.12.5_1`) | Lua 내장 차세대 모달 에디터 (OmniVim 헤드리스 채점 엔진 겸용) | `nvim file.py` · `nvim --clean --headless -n file -c "lua ..." -c qall!` · `nvim -d a b` | 입력: 파일·Lua 스크립트 / 출력: 편집 버퍼·stdout/stderr, 종료 `0`/`1` |
| `vim` | [`../opensource/in-use/vim/current/bin/vim`](file:///Users/coralstay/githubs/opensource/in-use/vim/current/bin/vim) → `/opt/homebrew/Cellar/vim/9.2.1000/bin/vim` (`brew` `9.2.1000`) | 클래식 터미널 모달 에디터 (OmniVim 기본 실습 에디터) | `vim file.txt` · `vim -u ~/.vimrc -e -s -c q` *(구문 검사)* · `vimdiff a b` | 입력: 파일·vimrc / 출력: 편집 또는 Ex 검증 종료 `0`/`!=0` |
| `tmux` | [`../opensource/in-use/tmux/current/bin/tmux`](file:///Users/coralstay/githubs/opensource/in-use/tmux/current/bin/tmux) → `/opt/homebrew/Cellar/tmux/3.7c/bin/tmux` (`brew` `3.7c`) | 터미널 멀티플렉서 (세션 유지·윈도/패인 분할) | `tmux new -s work` · `tmux ls` · `tmux attach -t work` · `tmux kill-session -t work` | 입력: 서브커맨드·세션명 / 출력: TUI 멀티플렉서·세션 목록, 종료 `0`/`1` |
| `tmuxinator` | [`../opensource/in-use/tmuxinator/current/bin/tmuxinator`](file:///Users/coralstay/githubs/opensource/in-use/tmuxinator/current/bin/tmuxinator) → `/opt/homebrew/Cellar/tmuxinator/3.4.1/bin/tmuxinator` (`brew` `3.4.1`) | YAML 프로젝트 레이아웃으로 `tmux` 세션·패인 자동 구성 | `tmuxinator list` · `tmuxinator start <project>` · `tmuxinator stop <project>` · `tmuxinator doctor` | 입력: `~/.config/tmuxinator/*.yml` / 출력: 구성된 tmux 세션, 종료 `0`/`1` |
| `tig` | [`../opensource/in-use/tig/current/bin/tig`](file:///Users/coralstay/githubs/opensource/in-use/tig/current/bin/tig) → `/opt/homebrew/Cellar/tig/2.6.1/bin/tig` (`brew` `2.6.1`) | ncurses 기반 인터랙티브 Git 히스토리·스테이징·blame 브라우저 | `tig` · `tig status` · `tig blame path/to/file` · `tig --all` | 입력: Git 저장소·rev-list 옵션 / 출력: TUI 커밋 그래프·diff, 종료 `0`/`1` |
| `btop` | [`../opensource/in-use/btop/current/bin/btop`](file:///Users/coralstay/githubs/opensource/in-use/btop/current/bin/btop) → `/opt/homebrew/Cellar/btop/1.4.7/bin/btop` (`brew` `1.4.7`) | CPU·메모리·디스크·네트워크·프로세스 실시간 리소스 모니터 | `btop` · `btop -p 1` *(프리셋 지정)* · `btop --utf-force` | 입력: 시스템 메트릭 / 출력: TUI 실시간 대시보드, 종료 `0` |
| `bat` | [`../opensource/in-use/bat/current/bin/bat`](file:///Users/coralstay/githubs/opensource/in-use/bat/current/bin/bat) → `/opt/homebrew/Cellar/bat/0.26.1/bin/bat` (`brew` `0.26.1`) | 구문 강조·Git diff 마커·줄번호 지원 `cat` 대체재 (`fzf` 미리보기용) | `bat file.py` · `bat --color=always --style=plain README.md` · `bat -r 10:40 main.c` | 입력: 파일·stdin / 출력: ANSI 하이라이트 텍스트, 종료 `0`/`1` |
| `tokei` | [`../opensource/in-use/tokei/current/bin/tokei`](file:///Users/coralstay/githubs/opensource/in-use/tokei/current/bin/tokei) → `/opt/homebrew/Cellar/tokei/14.0.0/bin/tokei` (`brew` `14.0.0`) | 언어별 소스 코드·주석·빈 줄 고속 통계(LOC) 카운터 | `tokei .` · `tokei -o json src/` · `tokei -e node_modules -e .venv` | 입력: 디렉터리·제외 패턴 / 출력: 언어별 LOC 표 또는 JSON/YAML, 종료 `0` |

#### 3) 검색·퍼지 파인더·JSON/YAML 가공 (5종)

| 명령어 | 심링크 타겟 → 실체 경로 (공급자·버전) | 역할 | 자주 쓰는 핵심 사용법 (예시) | 주요 입력 / 출력·종료코드 |
| :--- | :--- | :--- | :--- | :--- |
| `rg` | [`../opensource/in-use/ripgrep/current/bin/rg`](file:///Users/coralstay/githubs/opensource/in-use/ripgrep/current/bin/rg) → `/opt/homebrew/Cellar/ripgrep/15.2.0/bin/rg` (`brew` `15.2.0`) | `.gitignore` 인식 초고속 정규식 재귀 검색기 (`ripgrep`) | `rg "pattern" src/` · `rg -n -t py "def main"` · `rg --files -g "*.md"` · `rg -F --hidden "literal"` | 입력: 패턴·경로 / 출력: 매칭 줄(파일:줄번호), 종료 `0`(매치)/`1`(없음)/`2`(오류) |
| `fzf` | [`../opensource/in-use/fzf/current/bin/fzf`](file:///Users/coralstay/githubs/opensource/in-use/fzf/current/bin/fzf) → [`fzf/v0.74.5/bin/fzf`](file:///Users/coralstay/githubs/opensource/in-use/fzf/v0.74.5/bin/fzf) (`oss` `v0.74.5`) | 범용 커맨드라인 인터랙티브 퍼지 파인더 (`omnivim` TUI 런처 핵심) | `rg --files \| fzf --preview 'bat --color=always {}'` · `fzf --delimiter='\t' --with-nth=1` | 입력: stdin 줄 목록 / 출력: 선택 항목 stdout, 종료 `0`(선택)/`1`(매치 없음)/`130`(ESC/Ctrl-C) |
| `fzf-tmux` | [`../opensource/in-use/fzf/current/bin/fzf-tmux`](file:///Users/coralstay/githubs/opensource/in-use/fzf/current/bin/fzf-tmux) → [`fzf/v0.74.5/bin/fzf-tmux`](file:///Users/coralstay/githubs/opensource/in-use/fzf/v0.74.5/bin/fzf-tmux) (`oss` `v0.74.5`) | `tmux` 팝업 또는 분할 패인 안에서 `fzf`를 여는 래퍼 스크립트 | `rg --files \| fzf-tmux -p 80%,70% --preview 'bat --color=always {}'` | 입력: stdin + `-p`/`-d`/`-r` 패인 옵션 / 출력: 선택 항목 stdout, 종료 `fzf`와 동일 |
| `jq` | [`../opensource/in-use/jq/current/bin/jq`](file:///Users/coralstay/githubs/opensource/in-use/jq/current/bin/jq) → `/usr/bin/jq` (`system` `1.7.1`) | 경량 스트리밍 JSON 쿼리·필터·변환 프로세서 | `jq -r '.items[] \| [.category, .flat_filename] \| @tsv' MANIFEST.json` · `jq -e '.status == "UP"'` | 입력: JSON 파일·stdin + 필터식 / 출력: 변환 JSON/원시 텍스트(`-r`), 종료 `0`/`1`(`-e` false)/`5`(파싱 오류) |
| `yq` | [`../opensource/in-use/yq/current/bin/yq`](file:///Users/coralstay/githubs/opensource/in-use/yq/current/bin/yq) → [`yq/v4.54.1/bin/yq`](file:///Users/coralstay/githubs/opensource/in-use/yq/v4.54.1/bin/yq) (`oss` `v4.54.1`) | Go 기반 YAML/JSON/XML/TOML 쿼리·편집 프로세서 (`mikefarah/yq` v4) | `yq -r '.projects[].usage_file // ""' infracost.yml` · `yq -o=json '.' config.yaml` · `yq -i '.version = "2"' file.yaml` | 입력: YAML/JSON/TOML 파일·stdin / 출력: 조회값 또는 `-i` 제자리 수정, 종료 `0`/`1` |

#### 4) 코드 린트·포매팅·정적 분석·정책 검증 (7종)

| 명령어 | 심링크 타겟 → 실체 경로 (공급자·버전) | 역할 | 자주 쓰는 핵심 사용법 (예시) | 주요 입력 / 출력·종료코드 |
| :--- | :--- | :--- | :--- | :--- |
| `ruff` | [`../opensource/in-use/ruff/current/bin/ruff`](file:///Users/coralstay/githubs/opensource/in-use/ruff/current/bin/ruff) → `/opt/homebrew/Cellar/ruff/0.16.5/bin/ruff` (`brew` `0.16.5`) | Rust 기반 초고속 Python 린터 + 포매터 (`doctree`/`handcrafted-python` 표준) | `ruff check src tests` · `ruff check --fix .` · `ruff format --check .` | 입력: `.py` 파일 + `pyproject.toml`/`ruff.toml` / 출력: 진단 목록·수정, 종료 `0`(깨끗)/`1`(위반)/`2`(설정 오류) |
| `vulture` | [`../opensource/in-use/vulture/current/bin/vulture`](file:///Users/coralstay/githubs/opensource/in-use/vulture/current/bin/vulture) → `~/.local/share/uv/tools/vulture/bin/vulture` (`uv-tool` `v2.16`) | Python 미사용 코드(Dead Code: 함수·변수·임포트·클래스) 정적 탐지기 | `vulture src/ tests/ --min-confidence 60` · `vulture --make-whitelist src/` | 입력: Python 경로·`[tool.vulture]` / 출력: 의심 항목 + 신뢰도(%), 종료 `0`(없음)/`3`(데드코드 발견) |
| `sqlfluff` | [`../opensource/in-use/sqlfluff/current/bin/sqlfluff`](file:///Users/coralstay/githubs/opensource/in-use/sqlfluff/current/bin/sqlfluff) → `/opt/homebrew/Cellar/sqlfluff/4.3.0/libexec/bin/sqlfluff` (`brew` `4.3.0`) | 멀티 방언(PostgreSQL/MySQL/Oracle/SQLite 등) SQL 린터·포매터 | `sqlfluff lint --dialect postgres query.sql` · `sqlfluff fix --dialect mysql schema.sql` | 입력: `.sql` 파일 + `--dialect` / 출력: 규칙 위반 보고·자동 수정, 종료 `0`/`1` |
| `shellcheck` | [`../opensource/in-use/shellcheck/current/bin/shellcheck`](file:///Users/coralstay/githubs/opensource/in-use/shellcheck/current/bin/shellcheck) → `/opt/homebrew/Cellar/shellcheck/0.11.0/bin/shellcheck` (`brew` `0.11.0`) | POSIX `sh`/`bash`/`dash`/`ksh` 정적 버그·인용·함정 분석기 | `shellcheck -x scripts/*.sh` · `shellcheck -s sh install.sh` · `shellcheck -f gcc *.sh` | 입력: 셸 스크립트 / 출력: SC 코드별 경고·오류, 종료 `0`(통과)/`1`(경고·오류) |
| `shfmt` | [`../opensource/in-use/shfmt/current/bin/shfmt`](file:///Users/coralstay/githubs/opensource/in-use/shfmt/current/bin/shfmt) → `/opt/homebrew/Cellar/shfmt/3.14.0/bin/shfmt` (`brew` `3.14.0`) | POSIX `sh`/Bash/mksh 소스 코드 자동 포매터 및 diff 검사기 | `shfmt -d -i 2 -ci scripts/` *(검사)* · `shfmt -w -i 2 -ci scripts/*.sh` *(적용)* | 입력: 셸 스크립트 / 출력: diff(`-d`) 또는 제자리 포맷(`-w`), 종료 `0`/`1`(차이·구문오류) |
| `actionlint` | [`../opensource/in-use/actionlint/current/bin/actionlint`](file:///Users/coralstay/githubs/opensource/in-use/actionlint/current/bin/actionlint) → `/opt/homebrew/Cellar/actionlint/1.7.12/bin/actionlint` (`brew` `1.7.12`) | GitHub Actions 워크플로(`.github/workflows/*.yml`) 정적 검사기 (내장 `shellcheck` 연동) | `actionlint` · `actionlint -color .github/workflows/ci.yml` | 입력: `.github/workflows/*.{yml,yaml}` / 출력: 표현식·스텝·셸 오류 목록, 종료 `0`/`1` |
| `conftest` | [`../opensource/in-use/conftest/current/bin/conftest`](file:///Users/coralstay/githubs/opensource/in-use/conftest/current/bin/conftest) → `/opt/homebrew/Cellar/conftest/0.69.0/bin/conftest` (`brew` `0.69.0`) | OPA Rego 정책(`policy/*.rego`) 기반 구조화 설정(K8s·Terraform·Dockerfile) 검증기 | `conftest test -p policy/ deploy/k8s/` · `conftest verify -p policy/` | 입력: 설정 파일 + Rego 정책 / 출력: FAIL/WARN/PASS 요약, 종료 `0`/`1` |

#### 5) 테스트·벤치마크·부하 테스트 (4종)

| 명령어 | 심링크 타겟 → 실체 경로 (공급자·버전) | 역할 | 자주 쓰는 핵심 사용법 (예시) | 주요 입력 / 출력·종료코드 |
| :--- | :--- | :--- | :--- | :--- |
| `bats` | [`../opensource/in-use/bats-core/current/bin/bats`](file:///Users/coralstay/githubs/opensource/in-use/bats-core/current/bin/bats) → [`bats-core/v1.14.0/bin/bats`](file:///Users/coralstay/githubs/opensource/in-use/bats-core/v1.14.0/bin/bats) (`oss` `v1.14.0`) | TAP 호환 Bash Automated Testing System 프레임워크 | `bats tests/` · `bats --tap -j 4 tests/*.bats` · `bats -f "pattern" tests/` | 입력: `*.bats` 테스트 파일 / 출력: TAP 결과, 종료 `0`(전체 통과)/`1`(실패) |
| `shellspec` | [`../opensource/in-use/shellspec/current/bin/shellspec`](file:///Users/coralstay/githubs/opensource/in-use/shellspec/current/bin/shellspec) → [`shellspec/0.29.0-dev/shellspec`](file:///Users/coralstay/githubs/opensource/in-use/shellspec/0.29.0-dev/shellspec) (`oss` `0.29.0-dev`) | BDD 스타일 POSIX 셸 스크립트 단위 테스트 프레임워크 (`dev-toolchain` 표준) | `shellspec` · `shellspec -s sh spec/lib_spec.sh` · `shellspec --format d` | 입력: `spec/*_spec.sh` + `.shellspec` / 출력: 스펙 통과/실패 요약, 종료 `0`/`101`(실패) |
| `hyperfine` | [`../opensource/in-use/hyperfine/current/bin/hyperfine`](file:///Users/coralstay/githubs/opensource/in-use/hyperfine/current/bin/hyperfine) → `/opt/homebrew/Cellar/hyperfine/1.20.0/bin/hyperfine` (`brew` `1.20.0`) | 통계적 커맨드라인 실행 시간 벤치마킹 도구 (워밍업·이상치 탐지·MD/JSON 내보내기) | `hyperfine --warmup 3 'rg foo' 'grep -r foo'` · `hyperfine --export-markdown bench.md './a' './b'` | 입력: 비교할 셸 명령어들 / 출력: 평균·표준편차·비율 비교표, 종료 `0`/`1` |
| `k6` | [`../opensource/in-use/k6/current/bin/k6`](file:///Users/coralstay/githubs/opensource/in-use/k6/current/bin/k6) → `/opt/homebrew/Cellar/k6/2.2.0/bin/k6` (`brew` `2.2.0`) | Grafana Go/JS 기반 HTTP/WebSocket/gRPC 부하·성능 테스트 CLI | `k6 run --vus 10 --duration 30s loadtest.js` · `k6 run --summary-export=out.json script.js` | 입력: JS 시나리오 스크립트 / 출력: p95/p99 지연·RPS·임계치 결과, 종료 `0`/`99`(임계치 위반) |

#### 6) 보안·시크릿·취약점·IaC 컴플라이언스 스캔 (3종)

| 명령어 | 심링크 타겟 → 실체 경로 (공급자·버전) | 역할 | 자주 쓰는 핵심 사용법 (예시) | 주요 입력 / 출력·종료코드 |
| :--- | :--- | :--- | :--- | :--- |
| `gitleaks` | [`../opensource/in-use/gitleaks/current/bin/gitleaks`](file:///Users/coralstay/githubs/opensource/in-use/gitleaks/current/bin/gitleaks) → `/opt/homebrew/Cellar/gitleaks/8.30.1/bin/gitleaks` (`brew` `8.30.1`) | Git 이력·워킹트리·디렉터리의 API 키/토큰/시크릿 유출 스캐너 (`upkeep` 재초기화 검증에 사용) | `gitleaks git --redact` · `gitleaks dir --no-banner --redact --report-format json --report-path out.json .` | 입력: Git/디렉터리 + `.gitleaks.toml` / 출력: 탐지 리포트, 종료 `0`(없음)/`1`(유출 감지) |
| `trivy` | [`../opensource/in-use/trivy/current/bin/trivy`](file:///Users/coralstay/githubs/opensource/in-use/trivy/current/bin/trivy) → `/opt/homebrew/Cellar/trivy/0.74.0/bin/trivy` (`brew` `0.74.0`) | 컨테이너 이미지·파일시스템·IaC·SBOM·시크릿 통합 보안 스캐너 | `trivy fs --scanners vuln,secret,misconfig .` · `trivy config infra/` · `trivy image --severity HIGH,CRITICAL app:latest` | 입력: 경로/이미지 + `.trivy.yaml` / 출력: CVE·설정오류 표·SARIF/JSON, 종료 `0`/`1`(`--exit-code 1`) |
| `checkov` | [`../opensource/in-use/checkov/current/bin/checkov`](file:///Users/coralstay/githubs/opensource/in-use/checkov/current/bin/checkov) → `/opt/homebrew/Cellar/checkov/3.3.10/libexec/bin/checkov` (`brew` `3.3.10`) | Terraform·Kubernetes·Dockerfile·GitHub Actions IaC 보안 정적 분석기 | `checkov -d infra/ --compact` · `checkov -f deploy/k8s/base/kustomization.yaml --quiet` | 입력: IaC 디렉터리/파일 + `.checkov.yaml` / 출력: CKV 정책 통과/실패 보고, 종료 `0`/`1` |

#### 7) IaC·Terraform·FinOps·Kubernetes·컨테이너 (8종)

| 명령어 | 심링크 타겟 → 실체 경로 (공급자·버전) | 역할 | 자주 쓰는 핵심 사용법 (예시) | 주요 입력 / 출력·종료코드 |
| :--- | :--- | :--- | :--- | :--- |
| `terraform` | [`../opensource/in-use/terraform/current/bin/terraform`](file:///Users/coralstay/githubs/opensource/in-use/terraform/current/bin/terraform) → `/opt/homebrew/Cellar/terraform/1.16.0/bin/terraform` (`brew` `1.16.0`) | 선언적 클라우드 인프라(IaC) 프로비저닝·검증·포맷 CLI | `terraform fmt -check -recursive` · `terraform init -backend=false && terraform validate` · `terraform plan` · `terraform output -json` | 입력: `*.tf`, `*.tfvars` / 출력: 플랜·상태·JSON 출력, 종료 `0`/`1`/`2`(`-detailed-exitcode` 변경 있음) |
| `tflint` | [`../opensource/in-use/tflint/current/bin/tflint`](file:///Users/coralstay/githubs/opensource/in-use/tflint/current/bin/tflint) → `/opt/homebrew/Caskroom/tflint/0.64.0/tflint` (`cask` `0.64.0`) | Terraform 전용 플러그인 린터 (AWS 리소스·인스턴스 타입·deprecated 문법 검사) | `tflint --init` · `tflint --recursive` · `tflint --chdir=infra/platform --format=compact` | 입력: `*.tf` + `.tflint.hcl` / 출력: 이슈 목록, 종료 `0`/`2`(이슈 발견)/`3`(오류) |
| `terraform-docs` | [`../opensource/in-use/terraform-docs/current/bin/terraform-docs`](file:///Users/coralstay/githubs/opensource/in-use/terraform-docs/current/bin/terraform-docs) → `/opt/homebrew/Cellar/terraform-docs/0.24.0/bin/terraform-docs` (`brew` `0.24.0`) | Terraform 모듈의 inputs/outputs/providers/resources 문서를 Markdown 등으로 자동 생성 | `terraform-docs markdown table infra/platform` · `terraform-docs markdown --output-file README.md --output-check infra/main` | 입력: 모듈 경로 + `.terraform-docs.yml` / 출력: 문서 텍스트·주입, 종료 `0`/`1`(`--output-check` 드리프트) |
| `infracost` | [`../opensource/in-use/infracost/current/bin/infracost`](file:///Users/coralstay/githubs/opensource/in-use/infracost/current/bin/infracost) → `/opt/homebrew/Cellar/infracost/2.16.2/bin/infracost` (`brew` `2.16.2` / `@oss` `v0.10.47`) | Terraform 코드 기반 클라우드 월간 예상 비용 산출 및 브랜치 간 비용 Diff (FinOps) | `infracost breakdown --config-file infracost.yml --format table` · `infracost diff --config-file infracost.yml --compare-to base.json` | 입력: `infracost.yml`, `INFRACOST_API_KEY` / 출력: 월 비용 표·JSON, 종료 `0`/`1` |
| `kubeconform` | [`../opensource/in-use/kubeconform/current/bin/kubeconform`](file:///Users/coralstay/githubs/opensource/in-use/kubeconform/current/bin/kubeconform) → `/opt/homebrew/Cellar/kubeconform/0.8.0/bin/kubeconform` (`brew` `0.8.0`) | 오프라인/온라인 JSON Schema 기반 고속 Kubernetes 매니페스트 검증기 | `kubectl kustomize deploy/k8s/profiles/core \| kubeconform -strict -summary` | 입력: K8s YAML 파일·stdin / 출력: Valid/Invalid/Errors 요약, 종료 `0`/`1` |
| `k3d` | [`../opensource/in-use/k3d/current/bin/k3d`](file:///Users/coralstay/githubs/opensource/in-use/k3d/current/bin/k3d) → `/opt/homebrew/Cellar/k3d/5.9.0/bin/k3d` (`brew` `5.9.0`) | 컨테이너(Docker/Podman) 위 경량 k3s Kubernetes 로컬 클러스터 매니저 | `k3d cluster create --config deploy/k8s/k3d/cluster.yaml` · `k3d cluster list` · `k3d cluster stop <name>` · `k3d cluster delete <name>` | 입력: 클러스터 설정 YAML / 출력: 로컬 kubeconfig 및 클러스터 제어, 종료 `0`/`1` |
| `podman` | [`../opensource/in-use/podman/current/bin/podman`](file:///Users/coralstay/githubs/opensource/in-use/podman/current/bin/podman) → `/opt/homebrew/Cellar/podman/6.1.4/bin/podman-remote` (`brew` `6.1.4`) | 데몬리스·루트리스 OCI 컨테이너·포드·이미지·머신 관리 CLI | `podman machine list` · `podman ps -a` · `podman compose up -d` · `podman build -t app:dev .` | 입력: Containerfile/Dockerfile·compose / 출력: 컨테이너/이미지 제어, 종료 `0`/`125` |
| `docker-compose` | [`../opensource/in-use/docker-compose/current/bin/docker-compose`](file:///Users/coralstay/githubs/opensource/in-use/docker-compose/current/bin/docker-compose) → `/opt/homebrew/Cellar/docker-compose/5.5.0/bin/docker-compose` (`brew` `5.5.0`) | 멀티 컨테이너 애플리케이션 정의(`compose.yaml`/`docker-compose.yml`) 기동·중지·로그 CLI | `docker-compose up -d --wait` · `docker-compose ps` · `docker-compose logs -f` · `docker-compose down -v` | 입력: `compose.yaml` / `docker-compose.yml` / 출력: 서비스 스택 제어, 종료 `0`/`1` |

---

## Part B. `~/githubs/bin/` 미등록 저장소별 CLI 도구 및 실행 스크립트 전수

전체 **21개 Git 저장소**와 **`freeride` 하위 스캐폴드 디렉터리 7개**를 전수 조사하여, `~/githubs/bin/`에 링크되지 않았지만 직접 실행할 수 있는 CLI, 실행 스크립트, 훅 본체, `Makefile`, `gradlew`, `package.json`, `docker-compose`, 운영/재현 스크립트를 저장소별로 정리한다. *(이미 Part A-1에서 다룬 `bin/` 직결 파일은 중복 매뉴얼 대신 역할 연결만 표기한다.)*

---

### B-1. 프로필 & Coralstay Software Factory (5개 저장소)

#### 1) `.github-profile`
- **경로**: [`~/githubs/.github-profile`](file:///Users/coralstay/githubs/.github-profile)
- **CLI/스크립트 현황**: 없음 (`README.md`, `LICENSE`만 존재하는 GitHub 프로필 저장소).

#### 2) `coralstay-software-factory` (루트)
- **경로**: [`~/githubs/coralstay-software-factory`](file:///Users/coralstay/githubs/coralstay-software-factory)
- **CLI/스크립트 현황**: 루트 실행 스크립트 [`design/build-diagrams.py`](file:///Users/coralstay/githubs/coralstay-software-factory/design/build-diagrams.py)는 Part A-1의 `bin/build-diagrams`로 승격되어 있다. 나머지 실행 CLI는 하위 `components/*` 3개 독립 Git 저장소에 위치한다.

#### 3) `coralstay-software-factory/components/agent-orchestrator`
- **경로**: [`~/githubs/coralstay-software-factory/components/agent-orchestrator`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator)

| 경로 | 역할 및 동작 | 입력 (인자/옵션/환경변수) | 출력 / 생성물 / 종료코드 | 실행 예시 |
| :--- | :--- | :--- | :--- | :--- |
| [`gradlew`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/gradlew) ([`build.gradle.kts`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/build.gradle.kts)) | Java 25 Gradle 빌드·테스트·커버리지 검증·배포 바이너리 생성기 (`LINE`/`BRANCH` 100% JaCoCo 강제) | `installDist`(CLI 생성), `test`(`pending` 제외), `pendingTest`(`@Tag("pending")` 전용), `jacocoTestReport`, `jacocoTestCoverageVerification`, `check` | `build/install/agent-orchestrator/bin/agent-orchestrator`, `build/reports/jacoco/test/`. 종료 `0`/`1` | `./gradlew installDist` · `./gradlew check` · `./gradlew pendingTest` |
| [`scripts/make-sandbox.sh`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/scripts/make-sandbox.sh) | `agent-orchestrator run` 실전 검증용 일회용 원격 없는 Git+Backlog 저장소(`SB-1` 카드 1건: `hello.txt`) 생성 | `<경로>` (필수 1개; 이미 존재하면 거부) | 새 샌드박스 Git 저장소 초기화 + 다음 단계(`git commit --allow-empty -S -m "Plan-Approved: SB-1"`) 안내 출력. 종료 `0`/`1`/`2` | `sh scripts/make-sandbox.sh ~/githubs-work/ao-sandbox` |
| [`design/build-diagrams.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/design/build-diagrams.py) | 이 컴포넌트의 `design/diagrams/*.{dot,mmd}`를 라이트/다크 대응 `.svg`로 렌더 | `dot`, `npx`+Chrome, `PUPPETEER_EXECUTABLE_PATH` | `design/diagrams/*.svg` 생성. 종료 `0`/`1` | `python3 design/build-diagrams.py` |

#### 4) `coralstay-software-factory/components/claude-code-agile-hooks`
- **경로**: [`~/githubs/coralstay-software-factory/components/claude-code-agile-hooks`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks)
- **참고**: `install.sh` → `bin/agile-hooks-install`, `scripts/work_order.py` → `bin/work-order`로 승격.

| 경로 | 역할 및 동작 | 입력 (인자/옵션/환경변수) | 출력 / 생성물 / 종료코드 | 실행 예시 |
| :--- | :--- | :--- | :--- | :--- |
| [`scripts/merge_settings.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/scripts/merge_settings.py) | `settings.hooks.json`을 `~/.claude/settings.json`에 추가 전용 병합 + 옛 `claude-rails/` 경로 자동 마이그레이션 + 왕복 검증 후 원자적 교체 | `<settings.json> <settings.hooks.json>` (필수 2개) | `<settings.json>.bak.<epoch>` 백업 생성 및 병합 결과 출력. 종료 `0`(성공)/`1`(깨진 JSON)/`2`(인자 오류) | `python3 scripts/merge_settings.py ~/.claude/settings.json settings.hooks.json` |
| [`hooks/recap_archive.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/recap_archive.py) | Claude Code 세션 recap(`away_summary`) 영구 보관 훅 **겸 직접 조회 CLI (`query` 서브커맨드)** | `query [--project SUBSTR] [--since YYYY-MM-DD] [--until YYYY-MM-DD] [--limit N] [--json]`, 환경변수 `CC_RECAP_ARCHIVE_DIR`, `CC_RECAP_PROJECTS_DIR` | 아카이브(`~/.claude/hooks-logs/recap-archive.jsonl`)에서 조건 일치 recap을 텍스트 또는 JSONL 출력. 종료 `0` | `python3 hooks/recap_archive.py query --project doctree --limit 10 --json` |
| [`design/build-diagrams.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/design/build-diagrams.py) | 애자일 훅 설계 다이어그램(`design/diagrams/*.{dot,mmd}`) SVG 빌드 | `dot`, `npx`+Chrome | `design/diagrams/*.svg` 생성. 종료 `0`/`1` | `python3 design/build-diagrams.py` |
| [`pyproject.toml`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/pyproject.toml) | `pytest` 수집 경로(`hooks`, `scripts`) 및 분기 커버리지 100%(`fail_under = 100`) 테스트 러너 설정 | `pytest --cov` | 테스트·커버리지 보고서. 종료 `0`/`1` | `pytest --cov` |
| [`hooks/*.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks) *(38종 이벤트 훅 본체)* | [`settings.hooks.json`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/settings.hooks.json)에 연결되어 Claude Code 라이프사이클 10개 이벤트에서 stdin JSON을 받아 검사·차단·로깅·보조 컨텍스트 주입 수행 | stdin: Claude Code 훅 JSON 페이로드 (`hook_event_name`, `tool_name`, `tool_input`, `cwd` 등) | stdout: JSON 결정/additionalContext 또는 stderr 차단 사유. 종료 `0`(허용)/`2`(차단) | *(Claude Code가 자동 실행; 단독 디버깅 시 `echo '{...}' \| python3 hooks/<hook>.py`)* |

<details>
<summary><strong>38종 <code>claude-code-agile-hooks/hooks/*.py</code> 이벤트별 매핑 전체 목록 (클릭하여 펼치기)</strong></summary>

- **SessionStart (7종)**: `session_start.py`, `session_logger.py`, `dead_rules_audit.py`, `standup_autopilot.py`, `bounty_board.py`, `context_flags.py`, `recap_archive.py`
- **UserPromptSubmit (4종)**: `instructions_audit.py`, `session_logger.py`, `dead_end_registry.py`, `pipeline_trace.py`
- **PreToolUse — `Edit|Write` (4종)**: `require_active_task.py`, `dead_end_registry.py`, `require_test_first.py`, `require_test_layout.py`
- **PreToolUse — `Bash` (16종)**: `pre_commit_check.py`, `backlog_commit_scope.py`, `require_draft_first.py`, `require_implementation_plan.py`, `require_stage_committed.py`, `require_work_order.py`, `require_test_first.py`, `require_design_propagation.py`, `dedup_drift_guard.py`(`git *`), `pre_push_check.py`, `pre_push_coverage_check.py`, `require_coverage_on_done.py`, `block_dangerous_commands.py`, `pre_git_safety_check.py`, `case_insensitive_guard.py`, `pr_provenance_stamp.py`(`gh pr create*`)
- **PreToolUse — `Read|Edit|Write|Bash` / `Bash|Edit|Write` / 전체 (4종)**: `protect_secrets.py`, `protect_tests.py`, `config_guard.py`, `instructions_audit.py`
- **PostToolUse (7종)**: `session_logger.py`, `nerf_receipts.py`, `pipeline_trace.py`, `auto_stage.py`, `dead_rules_audit.py`, `bounty_board.py`, `context_hogs.py`
- **PostToolUseFailure (1종)**: `nerf_receipts.py`
- **Stop (6종)**: `block_stop_if_dirty.py`, `reserved_tag_guard.py`, `nerf_receipts.py`, `standup_autopilot.py`, `context_flags.py`, `pipeline_trace.py`
- **SessionEnd (4종)**: `session_logger.py`, `dead_rules_audit.py`, `standup_autopilot.py`, `recap_archive.py`
- **ConfigChange / PreCompact / PermissionRequest / InstructionsLoaded (5종)**: `config_watch.py`, `pre_compact_backup.py`, `context_flags.py`, `permission_auto_allow.py`, `instructions_audit.py`

</details>

#### 5) `coralstay-software-factory/components/coding-agent-git-commit-tool`
- **경로**: [`~/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool)
- **참고**: `install.sh` → `bin/git-commit-tool`로 승격.

| 경로 | 역할 및 동작 | 입력 (인자/옵션/환경변수) | 출력 / 생성물 / 종료코드 | 실행 예시 |
| :--- | :--- | :--- | :--- | :--- |
| [`hooks/prepare-commit-msg`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/hooks/prepare-commit-msg) | 커밋 메시지 형식 검증(`gitformat.conf`) + 에디터 경로 차단 + AI/출처 트레일러 자동 삽입 본체 (`--no-verify` 우회 불가) | `$1=메시지 파일`, `$2=source`, `$3=ref`, 환경변수 `AI_AGENT`, `CLAUDE_CODE_SESSION_ID`, `gitformat.aiModel` | 메시지 파일에 트레일러 삽입 또는 stderr 위반 사유. 종료 `0`(통과)/`1`(차단) | `git-commit-tool hook prepare-commit-msg .git/COMMIT_EDITMSG message` |
| [`githooks/pre-commit`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/githooks/pre-commit) · [`githooks/prepare-commit-msg`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/githooks/prepare-commit-msg) | `.githooks/<훅>.d/*` 플러그인을 이름순 실행하는 공용 디스패처 템플릿 (`127` 명령 부재 시 경고 후 통과, 비실행 파일 경고) | Git 훅 인자 `"$@"` | 플러그인 실행 결과 전파. 종료 `0` 또는 첫 실패 플러그인 코드 | *(대상 저장소 `.githooks/`에 복사되어 `core.hooksPath=.githooks`로 자동 실행)* |
| [`githooks/prepare-commit-msg.d/10-commit-format`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/githooks/prepare-commit-msg.d/10-commit-format) · [`githooks/pre-commit.d/20-source-header`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/githooks/pre-commit.d/20-source-header) | 각각 `exec git-commit-tool hook prepare-commit-msg "$@"` 및 `exec source-header hook pre-commit "$@"` 한 줄 플러그인 템플릿 | Git 훅 인자 | 해당 CLI 훅 실행. PATH 미존재 시 `127` 반환 | *(디스패처가 자동 실행)* |
| [`design/build-diagrams.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/design/build-diagrams.py) | 이 저장소의 `design/diagrams/*.dot` → `.svg` 렌더러 | `dot` | `design/diagrams/*.svg` 생성. 종료 `0`/`1` | `python3 design/build-diagrams.py` |

---

### B-2. 개발 도구 (`dev-tools/*`, 5개 저장소)

#### 6) `dev-tools/central-docs-collector`
- **경로**: [`~/githubs/dev-tools/central-docs-collector`](file:///Users/coralstay/githubs/dev-tools/central-docs-collector) (`central-docs-collector.py` → `bin/central-docs`)

| 경로 | 역할 및 동작 | 입력 | 출력 / 종료코드 | 실행 예시 |
| :--- | :--- | :--- | :--- | :--- |
| [`test_central_docs_collector.py`](file:///Users/coralstay/githubs/dev-tools/central-docs-collector/test_central_docs_collector.py) | 6대 관점 분류기·시크릿 차단·프롬프트 추출·타겟 경로 가드레일·주석 명세표 동기화 단위/통합 테스트 스위트 | `unittest` 표준 인자 (`-v`, `-k` 등) | 테스트 결과 출력. 종료 `0`/`1` | `python3 -m unittest -v test_central_docs_collector.py` (또는 `central-docs --test`) |

#### 7) `dev-tools/dev-toolchain`
- **경로**: [`~/githubs/dev-tools/dev-toolchain`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain) (`install.sh` → `bin/dev-toolchain`, `uninstall.sh` → `bin/dev-toolchain-uninstall`)

| 경로 | 역할 및 동작 | 입력 (인자/옵션/환경변수) | 출력 / 생성물 / 종료코드 | 실행 예시 |
| :--- | :--- | :--- | :--- | :--- |
| [`scripts/oss_sync.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/oss_sync.sh) | 전역/로컬 `.tool-versions` 및 `@oss` 48종 조회·동기화 본체 (`dev-toolchain status\|current\|project\|sync`의 실체) | `status\|current\|project <이름>\|sync\|help`, `TOOL_VERSIONS_FILE` | `@oss` 번들·worktree·심링크 동기화. 종료 `0`/`1` | `sh scripts/oss_sync.sh status` |
| [`scripts/workspace.py`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/workspace.py) | `workspace/{repos,links,tools}.tsv` SSOT 비교·링크·부트스트랩·도구설치·캡처 본체 (`dev-toolchain workspace`의 실체) | `status\|link\|bootstrap\|capture\|tools [status\|install\|capture]`, `--dry-run`, `--force`, `WORKSPACE_ROOT`, `WORKSPACE_MANIFEST_DIR`, `WORKSPACE_GIT_TIMEOUT`, `WORKSPACE_TOOLS_TIMEOUT` | 워크스페이스/도구 상태표 또는 복원·캡처. 종료 `0`/`1`/`2` | `python3 scripts/workspace.py tools status` |
| [`scripts/lint/check-hardcoded-paths.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/lint/check-hardcoded-paths.sh) | `.asdf`, `/opt/homebrew`, `/usr/local`, `$HOME/.asdf` 리터럴 하드코딩 회귀 탐지 린터 (allowlist 지원) | `[file ...]` (생략 시 제품 스크립트 전체 스캔) | 위반 시 `file:line: 사유` stderr 출력 및 종료 `1`, 깨끗하면 종료 `0` | `sh scripts/lint/check-hardcoded-paths.sh` |
| [`scripts/install/main.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/install/main.sh) + [`00_select.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/install/00_select.sh) ~ [`07_validate.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/install/07_validate.sh) | 독립 실행 가능한 8개 설치 단계 스크립트 (`00` 언어선택 → `01` asdf부트스트랩 → `02` 플러그인 → `03` 시스템의존성 → `04` 셸환경 → `05` 런타임 → `06` 전역설정 → `07` 검증) | `DRY_RUN=true\|false`, `TOOL_VERSIONS_FILE`, `--all`, `--yes`, `--local[=DIR]` | 단계별 설치/검증 결과. 종료 `0`/`1` | `DRY_RUN=true sh scripts/install/07_validate.sh` |
| [`scripts/uninstall/main.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/uninstall/main.sh) + [`01_uninstall_runtimes.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/uninstall/01_uninstall_runtimes.sh) ~ [`06_validate_teardown.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/uninstall/06_validate_teardown.sh) | 독립 실행 가능한 6개 제거 단계 스크립트 (`01` 런타임 → `02` 플러그인 → `03` 환경변수정리 → `04` 시스템의존성 → `05` asdf본체 → `06` 잔재검증) | `DRY_RUN=true\|false`, `--yes` | 단계별 제거 및 잔재 점검. 종료 `0`/`1` | `DRY_RUN=true sh scripts/uninstall/06_validate_teardown.sh` |
| [`spec/*_spec.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/spec) *(19개 스펙)* | ShellSpec BDD 단위/통합 테스트 스위트 (`.shellspec` 설정) | `shellspec` 옵션 | 전 단계 스크립트 회귀 테스트. 종료 `0`/`101` | `shellspec` |

#### 8) `dev-tools/ebpf-wire-to-code-tracer`
- **경로**: [`~/githubs/dev-tools/ebpf-wire-to-code-tracer`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer) (루트 심링크 `~/githubs/ebpf-wire-to-code-tracer`, `krayctl` → `bin/krayctl`)

| 경로 | 역할 및 동작 | 입력 (인자/옵션/환경변수) | 출력 / 생성물 / 종료코드 | 실행 예시 |
| :--- | :--- | :--- | :--- | :--- |
| [`Makefile`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/Makefile) · [`progs/Makefile`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/progs/Makefile) | 커널 스타일 CO-RE BPF(`clang -target bpf -mcpu=v3`), `bpftool` 스켈레톤, C 데몬/셀프테스트, C++ mock 바이너리 및 시뮬레이션 라이브러리 빌드 하네스 | 타깃: `all`, `bpf`, `skeleton`, `progs-skeletons`, `tracer_daemon`, `test_progs`, `mock-binaries`, `sim-lib`, `test`, `vmtest`, `vmtest-load`, `vmtest-skeleton`, `vmtest-progs`, `vmtest-trace`, `install`, `uninstall`, `clean`. 변수: `ARCH`, `VM_HOST`, `VM_DIR`, `CLANG_BPF` | `tracer_kernel_bpf.o`, `tracer_kernel.skel.h`, `progs/*.{bpf.o,skel.h}`, `tracer_daemon`, `test_progs`, `mock_server`, `libcrypto_mock.so`, `libtracer_kernel_sim.{dylib,so}`. 종료 `0`/`2` | `make all` · `make -C progs all` · `make test` · `make vmtest` |
| [`tracer_agent.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/tracer_agent.py) | 7-Layer Pre-Compute·ALU 분석기, 3-Tier ELF/DWARF/Stripped 심볼리케이터, Graphviz SVG/Mermaid/Flamegraph/HTML 대시보드 생성기, 대화형 TUI 및 **MCP(JSON-RPC stdio) / REST HTTP 서비스 게이트웨이** | `--mode {live,simulate}`, `--ui {none,web,tui}`, `--serve {none,mcp,rest}`, `--net-layer {all,l2,l3,l4,socket,syscall,sched,l7}`, `--proto {all,tcp,udp,icmp,arp,ipv4,ipv6,unix,tls}`, `--discover-ports`, `--ui-port`/`--rest-port` (기본 8090), `--html-out`, `--pid`, `--binary`, `--lib`, `--port` (기본 8080/`all`), `--iface`, `--out`, `--ai-report`, `--focus-symbol`, `--uprobe-offset`, `--simulate-drops`, `--fast-mode`, `--compare BASELINE PATCHED` | `trace_output.{dot,svg}`, `ai_diagnosis.json`, `trace_dashboard.html`, 7-Layer 매트릭스 stdout, 또는 MCP/REST 서버 구동. 종료 `0`/`1` | `python3 tracer_agent.py --mode simulate --net-layer all` · `python3 tracer_agent.py --serve mcp` · `python3 tracer_agent.py --ui web --ui-port 8090` · `python3 tracer_agent.py --compare base.json patched.json` |
| [`kray_proto_dissector.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/kray_proto_dissector.py) | OSI L2~L7 22종 프로토콜(Ethernet/VLAN/Wi-Fi/BLE/ARP/IP/ICMP/TCP/UDP/UNIX/HTTP1·2/TLS/WS/DNS/Redis/MySQL/Postgres/Kafka/MQTT/SSH/NTP/NFS/SMB/FTP/iSCSI) 비트 정밀 해부기 | `list` \| `ports` \| `ieee` (`standards`) \| `inspect <proto>` (`show`/`dump`/`frame`) \| `test` (기본값) | 프로토콜 카탈로그·포트표·IEEE 802 가이드·필드 트리+헥스덤프·22/22 검증 결과. 종료 `0`/`1` | `python3 kray_proto_dissector.py inspect kafka` · `python3 kray_proto_dissector.py test` |
| [`kray/remote_target.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/kray/remote_target.py) | 타겟 Rocky Linux 9.8 aarch64 게스트 전용 순수 Python 실행기 (`krayctl`이 SSH로 원격 호출) | `status` \| `build` \| `selftest [layer]` \| `trace [옵션]` \| `verify-claims` \| `check-artifacts` \| `test-sigkill-recovery` \| `test-invalid-nic` \| `test-json-purity` \| `test-symbol-resolve` \| `test-selective-layer` \| `test-verdict-and-max-events` \| `verify-batch [START] [END]` | 원격 빌드·BPF 부착·배치 검증 결과 및 `live_trace.{log,json,maps}`. 종료 `0`/`1`/`2`/daemon sysexits | `python3 kray/remote_target.py status` · `python3 kray/remote_target.py verify-batch 1 11` |
| `tracer_daemon` ([`tracer_daemon.c`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/tracer_daemon.c)) | Linux 커널 상용 C eBPF 7-Layer 텔레메트리 데몬 (`getopt_long` + Kerrisk TLPI + `<sysexits.h>` + ARM64 `dmb ishld` 배리어) | `-p/--port <0..65535>`, `-t/--pid <pid>`, `-L/--layer <2..7\|l2..l7>`, `-i/--iface <dev>`, `-b/--binary <path>`, `-s/--symbol <name[,...]>`, `-o/--offset <hex[,...]>`, `-m/--min-latency-us <us>`, `-d/--duration <1..86400>`, `-c/--max-events <N>`, `-j/--json`, `-v/--verbose`, `-V/--version`, `-h/--help` | stdout: 텔레메트리 또는 JSONL(`-j`); stderr: 사전점검·`[VERDICT]` 병목 진단. 종료: `0`(OK), `64`(USAGE), `65`(DATAERR), `66`(NOINPUT), `69`(UNAVAILABLE), `71`(OSERR), `77`(NOPERM) | `sudo ./tracer_daemon -p 8080 -L 4 -j -d 3 -c 10` |
| `test_progs` ([`test_progs.c`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/test_progs.c)) | 커널 스타일 네이티브 C BPF 스켈레톤 7종 셀프테스트 러너 (`l2_xdp`..`l7_uprobe`, `unified_composite`) | `[all \| l2..l7 \| 1..7]` (생략 시 전체 7종) | `#1/7..#7/7 OK/FAILED` 요약. 종료 `0`/`1` | `sudo ./test_progs all` · `sudo ./test_progs l4` |
| [`mock_server`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/mock_server) ([`mock_server.cpp`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/mock_server.cpp)) | I/O 스레드 → Futex/CondVar 핸드오프 → 워커 스레드(`execute_storage_query`, `dlopen libcrypto_mock.so`) C++17 테스트 서버 | `[port]` (기본 8080), `--fast-storage`, `--once` 등 | HTTP 응답 및 의도적 병목/스톨 트리거(`/compute?input=gc_pause\|futex\|slow_consumer`). 종료 `0` | `./mock_server 8080` |
| 검증 테스트 스위트 5종: [`test_verification_suite.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/test_verification_suite.py), [`test_failure_conditions.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/test_failure_conditions.py), [`test_live_packets.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/test_live_packets.py), [`test_cli_standards.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/test_cli_standards.py), [`test_all_command_scenarios.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/test_all_command_scenarios.py) | 24개 통합/아키텍처 검증, 8대 장애조건 반복 신뢰성(`-i/--iterations N`, `-j/--json PATH`), 23개 실패킷 주입 검증, TLPI CLI 표준·스트림 분리 검증, 110개 전 명령 시나리오 매트릭스 검증 | `unittest`/`pytest` 인자 (`-v`, `-k`), `test_failure_conditions.py`는 `--iterations N --json PATH`, 환경변수 `KRAY_HOST`, `KRAY_DIR` | 각 테스트 리포트 및 JSON 아카이브. 종료 `0`/`1` | `python3 test_verification_suite.py -v` · `python3 test_failure_conditions.py --iterations 20` · `python3 test_all_command_scenarios.py` |

#### 9) `dev-tools/omnivim`
- **경로**: [`~/githubs/dev-tools/omnivim`](file:///Users/coralstay/githubs/dev-tools/omnivim) (`bin/{omnivim,omnivim-ai,practice,check,reset}` → `~/githubs/bin/`)

| 경로 | 역할 및 동작 | 입력 (인자/옵션/환경변수) | 출력 / 생성물 / 종료코드 | 실행 예시 |
| :--- | :--- | :--- | :--- | :--- |
| [`install.sh`](file:///Users/coralstay/githubs/dev-tools/omnivim/install.sh) | Vim·Neovim·IdeaVim·JetBrains 전 제품군·VS Code 설정을 타임스탬프 백업(`~/.vim_ide_backups/`) 후 일괄 배포하고 144팁 실습 스캐폴딩 + `verify_all.sh` 실행 | 인자 없음 (macOS/Linux 자동 감지) | `~/practical-vim/vimrc_practical.vim`, `~/.ideavimrc`, `~/.vimrc`, `~/.config/nvim/lua/config/keymaps.lua`, JetBrains/VS Code 키맵 배포. 종료 `0`/`1` | `bash install.sh` |
| [`verify_all.sh`](file:///Users/coralstay/githubs/dev-tools/omnivim/verify_all.sh) | Vim·Neovim·IdeaVim·JetBrains·VS Code 설정 배포 및 `vim -u ~/.vimrc -e -s -c q` 구문·144팁 존재 검증 | 인자 없음 | 항목별 PASS/FAIL 리포트. 종료 `0` | `bash verify_all.sh` |
| [`scripts/audit_all.py`](file:///Users/coralstay/githubs/dev-tools/omnivim/scripts/audit_all.py) | 9대 영역(Core Vim, IdeaVim, JetBrains XML, VS Code JSONC, Vim/Neovim 로드, 144팁 4종 파일, 스크립트 E2E, 문서 크기, AI CLI + MCP `initialize`) 전수 무결성 감사기 | 인자 없음 *(주의: 실행 중 Tip 1의 `practice.js`를 임시 덮어쓰고 reset으로 복구함)* | 9대 영역 PASS/FAIL/WARN 보고서. 종료 `0`(실패 0)/`1`(실패 존재) | `python3 scripts/audit_all.py` |
| [`scripts/generate_practice.py`](file:///Users/coralstay/githubs/dev-tools/omnivim/scripts/generate_practice.py) | `scripts/data/all_tips.py` 메타데이터에서 144개 실습 폴더(`README.md`, `practice.*`, `expected_*`, `.original_*`) 생성/검증 | `-f`/`--force`(기존 파일 덮어쓰기), `-v`/`--verify`(누락 검증만) | `practice/chXX/tipNN_*/` 생성 또는 검증 리포트. 종료 `0`/`1` | `python3 scripts/generate_practice.py --verify` |
| [`scripts/interactive_menu.py`](file:///Users/coralstay/githubs/dev-tools/omnivim/scripts/interactive_menu.py) | `fzf` + `bat` 실시간 README 미리보기 144팁 대화형 TUI 런처 (`fzf` 없으면 순수 터미널 검색 폴백; `practice -i`의 실체) | `[--vim\|--nvim\|--code\|--idea\|--clion\|--pycharm]` (TTY 필수) | 선택 팁으로 `practice.sh` `execvp`. 비-TTY 종료 `1` | `python3 scripts/interactive_menu.py --nvim` |
| [`scripts/computer_use.py`](file:///Users/coralstay/githubs/dev-tools/omnivim/scripts/computer_use.py) | macOS AppleScript(`osascript`) 기반 22종 IDE 단축키 GUI 자동화 브리지 (`omnivim gui`의 실체) | `<action> [target_app]` 또는 `-h`/`--help`/`--list` | 대상 앱 활성화 후 키 이벤트 주입 (macOS 접근성 권한 필요). 종료 `0`/`1` | `python3 scripts/computer_use.py --list` · `python3 scripts/computer_use.py run-test "IntelliJ IDEA"` |
| [`scripts/mcp_server.py`](file:///Users/coralstay/githubs/dev-tools/omnivim/scripts/mcp_server.py) | Anthropic MCP 사양(`2024-11-05`) 준수 stdio JSON-RPC 2.0 서버 — 6개 MCP 도구(`omnivim_list_tips`, `omnivim_get_tip`, `omnivim_solve_tip`, `omnivim_apply_vim_keys`, `omnivim_trigger_gui_action`, `omnivim_get_unified_keymap`) 노출 | stdin: 줄 단위 JSON-RPC 2.0 요청 (`initialize`, `tools/list`, `tools/call`, `ping`) | stdout: 줄 단위 JSON-RPC 응답; stderr: `[OmniVim-MCP]` 로그. 종료 `0` | `python3 scripts/mcp_server.py` *(MCP 클라이언트 설정에 등록)* |

#### 10) `dev-tools/source-header`
- **경로**: [`~/githubs/dev-tools/source-header`](file:///Users/coralstay/githubs/dev-tools/source-header) (`source-header.py` → `bin/source-header`)
- **추가 파일**: 실행 권한을 가진 헤더 템플릿 샘플 [`templates/python.py`](file:///Users/coralstay/githubs/dev-tools/source-header/templates/python.py), [`templates/shell.sh`](file:///Users/coralstay/githubs/dev-tools/source-header/templates/shell.sh) (직접 실행 CLI가 아닌 주석 설명 포함 레퍼런스 템플릿).

---

### B-3. 풀스택 토이 프로젝트 (1개 저장소)

#### 11) `toy-project/react-next-spring-postgresql-terraform-aws`
- **경로**: [`~/githubs/toy-project/react-next-spring-postgresql-terraform-aws`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws)
- **오케스트레이션 구조**: 루트 [`Makefile`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/Makefile)(30개 타깃)이 모든 로컬·VM·k3d·SonarQube·FinOps·AWS 배포 스크립트의 단일 관문이며, macOS 호스트에서는 컨테이너가 필요한 작업(`test`, `test-integration`, `backend-test`, `backend-build`, `cost`, `sonar-*`)을 UTM Rocky Linux 9.8 개발 VM(`scripts/vm.sh`)으로 자동 프록시한다.

##### 11-1. 루트 `Makefile` · `backend/gradlew` · `frontend/package.json` · Compose 스택

| 진입점 / 경로 | 주요 타깃·스크립트 | 입력 (변수/환경변수) | 출력 / 동작 | 실행 예시 |
| :--- | :--- | :--- | :--- | :--- |
| [`Makefile`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/Makefile) | **테스트**: `test`, `test-integration`, `e2e`, `smoke` · **개발 VM**: `vm-create`, `vm-start`, `vm-stop`, `vm-status`, `vm-ssh` · **로컬 k3d**: `k3d-up`, `k3d-profile`, `k3d-smoke`, `k3d-stop`, `k3d-down` · **로컬 DB/앱**: `dev-db`, `dev-storage`, `dev-db-down`, `backend-run`, `backend-test`, `backend-build`, `frontend-install`, `frontend-dev`, `frontend-test`, `frontend-build` · **품질/비용/문서**: `sonar-up`, `sonar-down`, `sonar-status`, `sonar-scan`, `cost`, `cost-diff`, `diagrams` · **운영 배포**: `deploy`, `deploy-backend`, `deploy-frontend`, `put-secrets`, `tf-outputs`, `help` | `PROFILES`, `FORCE=1`, `SKIP_BUILD=1`, `DRY_RUN=1`, `COST_LIMIT`, `COST_LIMIT_USD`, `COST_BASE`, `PURGE=1`, `E2E_ARGS`, `SECRETS_FILE`, `PUT_SECRETS_FLAGS`, `SMOKE_BASE_URL` | 각 하위 스크립트·Gradle·npm·Compose 호출 (로컬 실행 타깃만 `.env`를 `scripts/local-env.sh`로 격리 로드) | `make help` · `make test` · `make vm-status` · `make k3d-up PROFILES=core` · `make deploy DRY_RUN=1` |
| [`backend/gradlew`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/gradlew) | Spring Boot 백엔드 빌드·실행·단위/통합 테스트·JaCoCo/Sonar 분석 | `bootRun`, `test`, `build`, `bootJar`, `jacocoTestReport`, `sonar` | `backend/build/libs/*.jar`, 테스트/커버리지 리포트 | `cd backend && ./gradlew test` |
| [`frontend/package.json`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/package.json) | Next.js 16 + React 19 + Vitest 프론트엔드 7개 스크립트 | `dev` (`next dev`), `build` (`next build`), `start` (`next start`), `lint` (`eslint`), `test` (`vitest run`), `test:watch`, `test:coverage` | 개발 서버(`:3000`), 정적 export(`frontend/out`), `lcov` 커버리지 | `cd frontend && npm test` · `npm run build` |
| Compose 명세 4종: [`docker-compose.yml`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/docker-compose.yml), [`deploy/docker-compose.prod.yml`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/docker-compose.prod.yml), [`deploy/sonar/compose.yaml`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/sonar/compose.yaml), [`frontend/e2e/docker-compose.e2e.yml`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/e2e/docker-compose.e2e.yml) | 로컬 개발(Postgres/MinIO), 운영 EC2, VM 단독 SonarQube, Playwright E2E 스택 정의 | `.env` 또는 `render-env.sh` 생성 `app.env`/`db.env` | 컨테이너 스택 기동·중지 | `docker compose up -d --wait postgres` |

##### 11-2. `scripts/*` · `deploy/*` · `infra/*` 실행 스크립트 전수

| 경로 | 역할 및 동작 | 입력 (인자/옵션/환경변수) | 출력 / 생성물 / 종료코드 | 실행 예시 |
| :--- | :--- | :--- | :--- | :--- |
| [`scripts/test.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/test.sh) · [`scripts/test-integration.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/test-integration.sh) | 리포·k8s·Terraform·백엔드·프론트 전체 테스트(`test.sh`) 및 Testcontainers 백엔드 통합 테스트(`test-integration.sh`); 실행 전 k3d 정지·Sonar 단독모드 충돌 차단 | macOS 시 VM 자동 프록시 | 테스트 스위트 전체 결과. 종료 `0`/`1` | `./scripts/test.sh` · `./scripts/test-integration.sh` |
| [`scripts/e2e.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/e2e.sh) | 로컬 compose·백엔드·`next dev` 스택을 프로세스 그룹(`_proc.sh`)으로 기동 → Playwright Chromium E2E 실행 → 자동 정리 | `[Playwright 인자...]` | E2E 리포트. 종료 `0`/`1` | `./scripts/e2e.sh --grep "login"` |
| [`scripts/vm.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/vm.sh) *(공용 `_vm.sh`)* | UTM Rocky Linux 9.8 개발 VM(`board-rocky9.8-*`) 생성·시작·종료·상태·SSH·원격명령 프록시 | `create` \| `start` \| `stop` \| `status` \| `ssh [명령]` \| `ssh-config` \| `preflight` \| `run <명령>` \| `on-mac`, `VM_STOP_TIMEOUT`(90초) | `~/.ssh/config.d/board-rocky9.8` 갱신, 신원/커널 버전 검증. 종료 `0`/`1`/`2` | `./scripts/vm.sh status` · `./scripts/vm.sh run make backend-test` |
| [`scripts/k3d.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/k3d.sh) *(공용 `_k3d.sh`)* | 로컬 k3d Kubernetes 플랫폼 관리 (사전 메모리/예산 `deploy/k8s/budgets.txt` 검사 필수, stdin Secret 적용, Job 실패 즉시 로그 출력) | `up` \| `profile` \| `smoke` \| `stop` \| `down` \| `stop-if-running <누가>`, `PROFILES`, `FORCE=1`, `SKIP_BUILD=1`, `K3D_WAIT_TIMEOUT`(300s), `SMOKE_TIMEOUT`(60s), `K3D_HTTP_PORT`(80) | 로컬 k3d 클러스터·프로필 제어 및 `/api/actuator/health` UP 검증. 종료 `0`/`1`/`2` | `PROFILES=core ./scripts/k3d.sh up` · `./scripts/k3d.sh smoke` |
| [`scripts/k8s-validate.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/k8s-validate.sh) | `kubectl kustomize` 렌더 → `kubeconform -strict` 오프라인 K8s 스키마 검증 | 인자 없음 | 프로필별 매니페스트 검증 결과. 종료 `0`/`1` | `./scripts/k8s-validate.sh` |
| [`scripts/sonar.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/sonar.sh) *(공용 `_sonar.sh`)* | VM Podman 단독 모드 SonarQube 기동·중지·상태·백엔드/프론트 품질게이트 스캔(`sonar.qualitygate.wait=true`) | `up` \| `down [--purge]` \| `status` \| `scan` \| `init` \| `refuse-if-running <누가>`, `SONAR_TOKEN`, `SONAR_CONFIG_DIR` | 품질 게이트 결과 (실패 시 non-zero). 종료 `0`/`1`/`2` | `./scripts/sonar.sh up` · `./scripts/sonar.sh scan` |
| [`scripts/cost.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/cost.sh) · [`scripts/cost-guard.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/cost-guard.sh) | `infracost.yml` 기반 Terraform 월 비용 추정·브랜치 Diff(`cost.sh`) 및 월 상한 USD 게이트 검사(`cost-guard.sh`, 기본 $30) | `cost.sh breakdown [상한USD] \| diff [기준ref]` (`COST_OUT_DIR`, `INFRACOST`); `cost-guard.sh [--project NAME] <json> [상한USD]` (`COST_LIMIT_USD`) | 비용 표/Diff JSON 출력; 상한 초과 시 종료 `1`, 형식 오류 `2`, 통과 `0` | `./scripts/cost.sh breakdown 30` · `./scripts/cost.sh diff main` |
| [`scripts/build-backend.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/build-backend.sh) · [`scripts/deploy-backend.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/deploy-backend.sh) · [`scripts/deploy-frontend.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/deploy-frontend.sh) | `linux/arm64` 백엔드 이미지 빌드·ECR push, SSH 없이 AWS SSM `send-command`로 EC2 배포·헬스·롤백, 프론트 정적 export S3 sync + CloudFront invalidation (공용 `_lib.sh`) | `AWS_REGION`, `ECR_REPOSITORY_URL`, `INSTANCE_ID`, `WEB_BUCKET`, `DISTRIBUTION_ID`, `IMAGE_TAG`, `ALLOW_DIRTY=1`, `SKIP_BUILD=1`, `DEPLOY_DIR`, `DEPLOY_TIMEOUT`(900s), `DRY_RUN=1` | ECR push / EC2 롤아웃 / CloudFront 무효화 (`DRY_RUN=1` 시 명령만 출력). 종료 `0`/`1` | `DRY_RUN=1 ./scripts/tf-outputs.sh -- ./scripts/deploy-backend.sh` |
| [`scripts/put-secrets.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/put-secrets.sh) · [`scripts/tf-outputs.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/tf-outputs.sh) | SSM Parameter Store에 시크릿 안전 등록(`--cli-input-json` 600 임시파일, 출력 마스킹) 및 `terraform output` 값을 환경변수로 내보내 하위 명령 실행 | `put-secrets.sh [--generate-missing] [--no-terraform] <secrets-file>` (`DRY_RUN=1`); `tf-outputs.sh [-- <command...>]` (`TF_DIR`) | SSM 파라미터 기록 또는 배포 환경변수 주입. 종료 `0`/`1`/`2` | `./scripts/tf-outputs.sh` · `DRY_RUN=1 ./scripts/put-secrets.sh --generate-missing deploy/secrets.local.txt` |
| [`scripts/local-env.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/local-env.sh) · [`scripts/frontend-deps.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/frontend-deps.sh) | 미정의 키만 `export`문으로 출력하는 로컬 `.env` 로더 및 `package-lock.json` 변경 시에만 `npm ci` 실행하는 의존성 동기화기 | `local-env.sh [env파일]`; `frontend-deps.sh [--force]` | stdout `export` 구문 또는 `node_modules` 동기화. 종료 `0`/`2` | `./scripts/frontend-deps.sh --force` |
| [`scripts/build-diagrams.py`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/build-diagrams.py) | `diagrams/*.dot` → `docs/diagrams/*.svg` 렌더 + 문서 `<!--dot:이름-->` 블록 갱신 + 환경 고정(`diagrams/render-env.txt`) 검증 | `[--check]` (드리프트 검사), `[--env]` (현재 Graphviz/OS 환경 출력) | SVG·문서 갱신 또는 드리프트 diff 출력. 종료 `0`/`1` | `python3 scripts/build-diagrams.py --check` |
| [`scripts/ci/install-infracost.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/ci/install-infracost.sh) | CI(`cost.yml`)용 Infracost 고정 버전 SHA-256 검증 설치기 | 환경변수(설치 경로) | `infracost` 바이너리 설치. 종료 `0`/`1` | `bash scripts/ci/install-infracost.sh` |
| [`scripts/test/*_test.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/test) *(9종)* + [`cf_function_test.mjs`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/test/cf_function_test.mjs) | 오프라인 가짜 바이너리 기반 스크립트·인프라 단위 테스트 9종(`cost`, `deploy`, `k8s`, `platform`, `repo`, `smoke`, `sonar`, `tools`, `vm`) + Node CloudFront Function 테스트 | `smoke_test.sh`는 `SMOKE_BASE_URL` (없으면 SKIP 종료 `0`) | 각 도메인 검증 PASS/FAIL. 종료 `0`/`1` | `SMOKE_BASE_URL=https://<cf> ./scripts/test/smoke_test.sh` · `node scripts/test/cf_function_test.mjs` |
| [`deploy/remote-deploy.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/remote-deploy.sh) · [`deploy/render-env.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/render-env.sh) · [`deploy/rocky/install.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/rocky/install.sh) | EC2 원격 배포 본체, SSM→`app.env`/`db.env` 렌더러(`render-env.sh <ssm-path> <out-dir>`), Rocky Linux 9 호스트 프로비저닝(`--profile server\|dev --user <이름> [--share-tag TAG --share-path /repo]`, SELinux enforcing 강제) | 원격 root 실행, `AWS_REGION`, `SSM_PARAMETER_PATH`, `DEPLOY_DIR` | EC2 서비스 롤아웃·롤백 / 호스트 고정 버전 도구 설치. 종료 `0`/`1` | *(SSM/cloud-init으로 실행)* `sudo bash deploy/rocky/install.sh --profile dev --user dev` |
| [`infra/platform/modules/k3s_node/files/data-volume.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/modules/k3s_node/files/data-volume.sh) · [`node-ready.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/modules/k3s_node/files/node-ready.sh) | k3s 노드 EBS 볼륨 by-id 식별·XFS 포맷/확장·SELinux 레이블·systemd 마운트 가드(`board-data-volume.sh <vol-id> <mnt> [svc...]`) 및 cloud-init 완료/표식 검증(`board-node-ready`) | `BY_ID_DIR`, `WAIT_TRIES`, `DATA_VOLUME_LIB=1`(테스트); `MARKER`, `WAIT_TIMEOUT`(1800s) | EBS 마운트·systemd 드롭인 / `ready: <marker>` 출력. 종료 `0`/`1` | `sudo /usr/local/sbin/board-node-ready` |

---

### B-4. 트러블슈팅 & 운영·유지보수 (`troubleshooting`, `upkeep`, 2개 저장소)

#### 12) `troubleshooting`
- **경로**: [`~/githubs/troubleshooting`](file:///Users/coralstay/githubs/troubleshooting)

| 경로 | 역할 및 동작 | 입력 (인자/옵션) | 출력 / 생성물 / 종료코드 | 실행 예시 |
| :--- | :--- | :--- | :--- | :--- |
| [`troubleshooting-1/secretive_repro.py`](file:///Users/coralstay/githubs/troubleshooting/troubleshooting-1/secretive_repro.py) | Secretive SSH 에이전트 short read(`communication with agent failed`) 결함을 6단계(direct, split, split+C 재조립 릴레이, 동시 부하, `git commit -S`, OpenSSH `ssh-agent` 대조군)로 재현·검증 (실행 시 `/tmp/sr-*`에서 내장 C 릴레이를 `cc -O2` 컴파일) | `<pubkey.pub>` *(필수)*, `--agent <sock>` (기본 Secretive 소켓), `--delay <sec>` (기본 `0.05`), `--runs <N>` (기본 `5`), `--concurrency <N>` (기본 `16`), `--rounds <N>` (기본 `3`) | 단계별 성공/실패 비율 비교표 stdout 출력 (실행 후 임시 파일 자동 정리). 종료 `0`/`1` | `python3 troubleshooting-1/secretive_repro.py ~/.ssh/secretive_ai_claude_code.pub --delay 0.05 --runs 5` |

#### 13) `upkeep` *(Private 운영 전용 저장소)*
- **경로**: [`~/githubs/upkeep`](file:///Users/coralstay/githubs/upkeep)
- **운영 원칙**: 외부 상태(GitHub 저장소 이전/생성/push, Touch ID 서명)를 바꾸는 스크립트는 에이전트가 아닌 **사용자가 별도 터미널에서 직접 실행**한다. 민감 패턴은 `.gitignore` 대상인 [`local/patterns.sh`](file:///Users/coralstay/githubs/upkeep/local/patterns.sh)에 격리 보관된다.

| 경로 | 역할 및 동작 | 입력 (인자/옵션/선행 파일) | 출력 / 생성물 / 종료코드 | 실행 예시 |
| :--- | :--- | :--- | :--- | :--- |
| [`scripts/reinit-preview.sh`](file:///Users/coralstay/githubs/upkeep/scripts/reinit-preview.sh) | **읽기 전용** 재초기화 사전 감사기 — `~/githubs` 전 저장소의 첫 커밋 대상 파일(`.gitignore` 제외)을 추출해 민감 패턴(`local/patterns.sh`), `gitleaks dir`, 1MB 초과 파일, 제3자 흔적, `doctree` Drive ID 유출 여부를 검사 | `[out_dir]` (기본 `~/githubs-backup/2026-11-01/reinit-preview`), `local/patterns.sh` | `<out>/<이름>.files`, `<out>/<이름>.findings` 및 저장소별 요약 표. 종료 `0`/`1` | `sh scripts/reinit-preview.sh /tmp/reinit-check` |
| [`scripts/reinit.sh`](file:///Users/coralstay/githubs/upkeep/scripts/reinit.sh) | 로컬 mirror·GitHub `coralstay-archive`(Archived)·미리보기 파일 수 일치·민감 패턴 0건·사람 서명 키(`secretive_git_signing.pub`)·비-AI 환경 6중 가드 통과 시 `.git` 재초기화 → Touch ID 사람 서명 첫 커밋 → Private 저장소 생성·push·메타데이터 복원 (멱등) | `[로컬경로]` (생략 시 내장 17개 목록 순회; 예: `freeride/databases`), `local/patterns.sh`, `archive-baseline` 백업 | 새 `coralstay/<이름>` Private 저장소 push + `verified=true` 확인 출력. 종료 `0`/`1` | `sh scripts/reinit.sh freeride/databases` |
| [`scripts/archive-transfer.sh`](file:///Users/coralstay/githubs/upkeep/scripts/archive-transfer.sh) | `archive-baseline.tsv` 기준 `coralstay` 저장소들을 `coralstay-archive` 조직으로 `gh api .../transfer` 이전 + `Archived` 전환 후 PR/이슈/릴리스 수 전후 비교 (멱등) | `~/githubs-backup/2026-11-01/archive-baseline.tsv`, `gh` 인증 | 이전/보관 상태 및 baseline 일치 비교표. 종료 `0`/`1` | `sh scripts/archive-transfer.sh` |
| [`scripts/identity/apply-identity.sh`](file:///Users/coralstay/githubs/upkeep/scripts/identity/apply-identity.sh) | GitHub SSH 인증/서명 키 4개 등록 + `~/.ssh/allowed_signers`(`human`/`ai-claude-code`/`ai-antigravity`) + `~/.ssh/config` Secretive 설정 + `git config --global` 서명·noreply 일괄 적용 (`.bak-2026-11` 1회 백업, 멱등) | `~/.ssh/{secretive_github_auth,secretive_git_signing,ai_claude_code_signing,ai_antigravity_signing}.pub`, `gh` | GitHub 키 등록·SSH/Git 전역 설정 갱신 및 `ssh -T git@github.com` 확인. 종료 `0`/`1` | `sh scripts/identity/apply-identity.sh` |
| [`scripts/identity/migrate-ai-keys.sh`](file:///Users/coralstay/githubs/upkeep/scripts/identity/migrate-ai-keys.sh) | AI 서명 키 2종을 파일 키에서 Secretive(Secure Enclave)로 이전, `allowed_signers`에 유효기간(사람 1년·AI 6개월) 부여, `~/.zshrc`의 `agy()` 키 경로 갱신 및 `~/.claude/settings.json` 수동 변경 안내 (`.bak-ai-2026-11` 백업) | Secretive 내 `ai-claude-code`, `ai-antigravity` 키 | 공개키 추출·GitHub 등록·`allowed_signers`/`~/.zshrc` 갱신. 종료 `0`/`1` | `sh scripts/identity/migrate-ai-keys.sh` |
| [`scripts/identity/protect-vm-key.sh`](file:///Users/coralstay/githubs/upkeep/scripts/identity/protect-vm-key.sh) | VM 접속 키(`~/.ssh/rocky-dev_ed25519`)에 암호 설정(`ssh-keygen -p`) 및 `~/.ssh/config.d/{rocky-dev,ebpf-tracer-v2.0.0}`에 `UseKeychain yes` 추가 (멱등) | `~/.ssh/rocky-dev_ed25519` | 암호 보호 + macOS 키체인 연동 및 접속 테스트. 종료 `0`/`1` | `sh scripts/identity/protect-vm-key.sh` |
| [`scripts/identity/zshrc.snippet`](file:///Users/coralstay/githubs/upkeep/scripts/identity/zshrc.snippet) | `SSH_AUTH_SOCK`(Secretive) 내보내기 및 `agy()` 래퍼 함수(`AI_AGENT="antigravity_agy"`, `GIT_CONFIG_*` AI 서명키·모델 주입) 셸 설정 조각 | `~/.zshrc`에 수동 포함 | Antigravity CLI 커밋 시 AI 키 서명 및 트레일러 식별 활성화 | `source scripts/identity/zshrc.snippet` |
| [`runbooks/secretive-short-read/secretive_short_read_repro.py`](file:///Users/coralstay/githubs/upkeep/runbooks/secretive-short-read/secretive_short_read_repro.py) | 운영 런북용 경량 Secretive short read 재현기 (순수 Python, C 컴파일 불필요; direct / zero-gap relay / split relay + 선택적 OpenSSH 대조군) | `<pubkey.pub>`, `--runs N`(5), `--delay SEC`(0.05), `--agent SOCK`, `--control-ssh-agent` | 릴레이별 서명 성공률 비교 출력. 종료 `0` | `python3 runbooks/secretive-short-read/secretive_short_read_repro.py ~/.ssh/secretive_ai_claude_code.pub --control-ssh-agent` |
| [`local/patterns.sh`](file:///Users/coralstay/githubs/upkeep/local/patterns.sh) *(로컬 전용, 미추적)* | `reinit-preview.sh`와 `reinit.sh`가 `source`하여 읽는 민감 패턴 정규식(`PAT_PREVIEW`, `PAT_REINIT`) 정의 파일 | 직접 실행하지 않음 (`reinit*.sh`가 내부 로드) | 민감 패턴 변수 export (저장소·문서에 실제 패턴 값 비노출) | *(직접 실행 안 함)* |

---

### B-5. 학습·카타 에코시스템 (`freeride` 루트 + 7개 하위 Git 저장소 + 7개 스캐폴드 디렉터리)

#### 14) `freeride` (루트 저장소)
- **경로**: [`~/githubs/freeride`](file:///Users/coralstay/githubs/freeride)
- **CLI/스크립트 현황**: 루트 자체에는 실행 스크립트가 없으며 [`layout.yaml`](file:///Users/coralstay/githubs/freeride/layout.yaml) 규격과 하위 7개 독립 Git 저장소·7개 표준 스캐폴드 트랙을 묶는 우산 저장소다 (`freeride/dev-toolchain` → `../dev-tools/dev-toolchain` 심링크 포함).

#### 15) `freeride/doctree`
- **경로**: [`~/githubs/freeride/doctree`](file:///Users/coralstay/githubs/freeride/doctree) (`pyproject.toml` `[project.scripts] doctree = "doctree.doctree_cli.command_dispatcher:main"` → `bin/doctree`)

| 경로 | 역할 및 동작 | 입력 (환경변수) | 출력 / 생성물 / 종료코드 | 실행 예시 |
| :--- | :--- | :--- | :--- | :--- |
| [`install.sh`](file:///Users/coralstay/githubs/freeride/doctree/install.sh) | 저장소 `.venv` 생성, 편집 가능 모드(`pip install -e .`) 설치, `~/.local/bin/doctree` 심링크 등록 (멱등) | `DOCTREE_BIN_DIR` (기본 `~/.local/bin`) | `.venv/bin/doctree` + 심링크 생성. 종료 `0`/`1` | `bash install.sh` |
| [`uninstall.sh`](file:///Users/coralstay/githubs/freeride/doctree/uninstall.sh) | 전역 `doctree` 심링크만 제거 (`.venv`와 저장소는 보존) | `DOCTREE_BIN_DIR` (기본 `~/.local/bin`) | 링크 삭제 또는 미존재 안내. 종료 `0` | `bash uninstall.sh` |
| [`pyproject.toml`](file:///Users/coralstay/githubs/freeride/doctree/pyproject.toml) | `pytest` (`unit`/`integration`/`e2e` 마커 + 100% 분기 커버리지 `fail_under = 100`), `ruff`(복잡도 ≤ 7), `vulture` 품질 게이트 설정 | `.venv/bin/pytest`, `ruff`, `vulture` | 테스트·커버리지·린트 리포트. 종료 `0`/`1` | `.venv/bin/pytest --cov` · `ruff check src tests` |

#### 16) `freeride/handcrafted-python`
- **경로**: [`~/githubs/freeride/handcrafted-python`](file:///Users/coralstay/githubs/freeride/handcrafted-python)
- **통합 CLI (`hc`)**: [`pyproject.toml`](file:///Users/coralstay/githubs/freeride/handcrafted-python/pyproject.toml) `[project.scripts] hc = "handcrafted.cli:main"`, 실행 진입점 [`scripts/hc`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/hc) → [`scripts/handcrafted/cli.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/cli.py).

| 경로 / 서브커맨드 | 역할 및 동작 | 입력 (인자/옵션) | 출력 / 생성물 / 종료코드 | 실행 예시 |
| :--- | :--- | :--- | :--- | :--- |
| [`scripts/hc`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/hc) (`--root DIR`) — **19개 서브커맨드 통합 CLI** | **목록·생성**: `books`, `new <도서> [page] [line] [--title --author --publisher --track]`, `validate [도서] [--run]`, `generate [도서] [--all --force --no-doctree]` · **실행·검증**: `run <대상> [인자...]`, `test <대상>`, `reset <대상>`, `locate [대상] [--tree [도서]] [--json]`, `audit [도서] [--run-tests --report]`, `frontmatter`, `sync [--no-run --no-tests --no-doctree]` · **OCR/VLM/IR**: `ocr <도서> [--start --end --force]`, `vlm <도서> [--start --end --method A\|B\|only\|none --provider gemini\|vllm --model M --no-self-correct --force]`, `parse <도서> [--start --end --generate --force]`, `sample <run\|score ...>` · **보조**: `doc [이름] [--list 키워드]`, `extlibs`, `snippets [인자...]`, `help` | 각 서브커맨드 인자 (전역 `--root` 지원) | `practice/`, `content_data/`, `EXTERNAL_LIBRARIES.md`, `audit_report.txt`, OCR/VLM 전사물. 종료 `0`(OK) / `1`(검증 실패) / `2`(인자 오류) / 게이트·사전조건·SIGINT 코드 | `./scripts/hc books` · `./scripts/hc validate --run` · `./scripts/hc test 초보자를-위한-파이썬-200제` · `./scripts/hc sync` |
| [`scripts/ocr.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/ocr.py) | 고성능 PDF Vision OCR · VLM 대조 전사 · 키워드 검색 · 현황 · 통합 MD 내보내기 · 목차 출력 전용 CLI | `extract <도서> [--start --end --mode auto\|ocr\|text --scale 2.5 --workers N --force]` · `vlm <도서> [--method B\|A\|only --provider gemini\|vllm --model M --no-self-correct --force]` · `search <도서> <키워드> [--context 2 --case-sensitive]` · `status [도서]` · `export <도서> [--out PATH]` · `toc <도서>` | `contents/<도서>/.ocr/<도서>/page_NNNN.{ocr.txt,vlm.txt,md}`, 검색 결과, `<도서>_FULL.md`, TOC. 종료 `0`/`1` | `./scripts/ocr.py status` · `./scripts/ocr.py search 초보자를-위한-파이썬-200제 "listdata"` |
| 개별 호환 래퍼 CLI 13종: [`new_content.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/new_content.py), [`validate_content_data.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/validate_content_data.py), [`generate.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/generate.py) / [`generate_all.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/generate_all.py), [`run.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/run.py), [`test.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/test.py), [`reset.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/reset.py), [`locate.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/locate.py), [`audit_and_verify_all.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/audit_and_verify_all.py), [`apply_file_frontmatter.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/apply_file_frontmatter.py), [`generate_external_libs_index.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/generate_external_libs_index.py), [`snippets.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/snippets.py), [`sync_all.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/sync_all.py), [`help.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/help.py) | `handcrafted-cpp`와 동일한 워크플로 명령명을 유지하는 독립 실행 래퍼 (내부적으로 `scripts/handcrafted/*` 패키지를 호출) | 각각 `hc` 대응 서브커맨드 인자(`--force`, `--run-tests`, `--tree` 등) | 대응 `hc` 커맨드와 동일한 산출물·종료코드 | `./scripts/locate.py --tree` · `./scripts/audit_and_verify_all.py --run-tests` |
| 도서별 개별 생성 스크립트(`scripts/<도서명>/<도서>_<쪽>_<줄>.py`) + [`scripts/sample_render.swift`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/sample_render.swift) | 14개 도서 폴더별 예제 단위 재생성/검증 스크립트 및 Swift PDF 페이지 렌더러 | `python3 scripts/<도서>/<예제>.py` | 해당 실습 항목 생성·검증 | `python3 scripts/flunt-python/<예제>.py` |

#### 17) `freeride/handcrafted-cpp`
- **경로**: [`~/githubs/freeride/handcrafted-cpp`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp)

| 경로 | 역할 및 동작 | 입력 (인자/옵션) | 출력 / 생성물 / 종료코드 | 실행 예시 |
| :--- | :--- | :--- | :--- | :--- |
| [`scripts/run.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/run.sh) · [`scripts/test.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/test.sh) · [`scripts/build_all.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/build_all.sh) | `run.sh`: CMake 재구성 없이 단일 `main.cpp` 직접 컴파일·즉시 실행; `test.sh`: GoogleTest(`test.cpp`) CMake 타깃 빌드·채점; `build_all.sh`: 전체 CMake 타깃 일괄 빌드 검증 | `run.sh <폴더\|main.cpp> [실행인자...]`; `test.sh <항목폴더>`; `build_all.sh` | 실행 출력 / GoogleTest PASS·FAIL / 전체 컴파일 검증. 종료 `0`/`1` | `./scripts/run.sh practice/stone-lecture/01_문법_STL/01_기본/02_typedef` · `./scripts/test.sh practice/...` · `./scripts/build_all.sh` |
| [`scripts/linux_run.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/linux_run.sh) · [`scripts/man.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/man.sh) | 리눅스 트랙 C/C++17·셸 예제의 로컬/Docker 빌드·실행기 및 오프라인 man7 매뉴얼 뷰어 | `linux_run.sh [--docker] <경로> [인자...]`; `man.sh <시스템콜/함수> [섹션 2\|3\|7]` | 로컬/컨테이너 실행 결과 또는 man 페이지 출력. 종료 `0`/`1` | `./scripts/linux_run.sh --docker practice/01_tlpi/...` · `./scripts/man.sh epoll_wait 2` |
| [`scripts/locate.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/locate.sh) ([`locate.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/locate.py)) · [`scripts/reset.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/reset.sh) · [`scripts/help.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/help.sh) | 실습 파일의 도서·장·절·페이지 역추적 카드/트리/JSON, `.skeleton` 복원, 치트시트 출력 | `locate.py [target] [--tree [트랙]] [--json]`; `reset.sh <실습폴더>` | 위치 카드/트리/JSON 또는 원본 복구. 종료 `0`/`1` | `./scripts/locate.sh --tree` · `./scripts/reset.sh practice/...` |
| [`scripts/snippets.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/snippets.sh) · [`scripts/snippets.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/snippets.py) | `[[snippet]]` C++17 태그 추출·검색·SHA-256 앞 12자리 해시 기반 사람 검증(`VERIFIED`/`OUTDATED`)·`tips/snippets.md`·`tips/posts/` 블로그 발행·규격 린트 | `[keywords...] [--list] [--status] [--verify ID] [--reviewer NAME] [--notes TXT] [--export [FILE]] [--export-blog [DIR]] [--lint]` | `tips/snippets_registry.json`, `tips/snippets.md`, `tips/posts/*.md`. 종료 `0`/`1` | `python3 scripts/snippets.py --status` · `python3 scripts/snippets.py --lint` |
| [`scripts/new_content.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/new_content.py) · [`scripts/validate_content_data.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/validate_content_data.py) · [`scripts/audit_and_verify_all.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/audit_and_verify_all.py) · [`scripts/sync_all.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/sync_all.sh) | 새 도서 패키지 스캐폴딩(`--id --title [--chapters 3]`), 데이터 무결성/C++ `-fsyntax-only`(`-c/--compile`) 검증, 병렬 전수 감사, 마스터 동기화 파이프라인 | 각 옵션 (`book`, `-c/--compile`) | 검증 리포트·스캐폴드·색인 동기화. 종료 `0`/`1` | `python3 scripts/validate_content_data.py -c` · `./scripts/sync_all.sh` |
| [`scripts/apply_file_frontmatter.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/apply_file_frontmatter.py) · [`scripts/generate_external_libs_index.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/generate_external_libs_index.py) · [`scripts/cxx_wrapper.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/cxx_wrapper.sh) | `source-header` 멱등 적용, `EXTERNAL_LIBRARIES.md` 생성, `[[snippet]]` 태그 공백 마스킹 컴파일러 래퍼 | 옵션 없음 또는 `cxx_wrapper.sh <컴파일러> <인자...>` | 헤더·`EXTERNAL_LIBRARIES.md` 갱신·컴파일 결과. 종료 `0`/`1` | `python3 scripts/generate_external_libs_index.py` |
| 도서별 스캐폴드 생성기 20종: [`generate_content_01~08*.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts), `generate_arm_kernel_full.py`, `generate_bpf_full.py`, `generate_jongmanbook_full.py`, `generate_knuth.py`, `generate_linux_cli{,_full}.py`, `generate_linux_tlpi{,_full}.py`, `generate_practice-01~03.py` | 각 C++/커널/BPF/알고리즘/TLPI 도서 데이터 모듈에서 `practice/` 항목(`README.md`, `main.cpp`, `test.cpp`) 일괄 생성 | `[--force]` (덮어쓰기), 일부 `[--verify]` (구문/실행 검증) | `practice/<트랙>/` 카타 생성. 종료 `0`/`1` | `python3 scripts/generate_linux_tlpi_full.py` |

#### 18) `freeride/handcrafted-java`
- **경로**: [`~/githubs/freeride/handcrafted-java`](file:///Users/coralstay/githubs/freeride/handcrafted-java)

| 경로 | 역할 및 동작 | 입력 (인자/옵션) | 출력 / 생성물 / 종료코드 | 실행 예시 |
| :--- | :--- | :--- | :--- | :--- |
| [`gradlew`](file:///Users/coralstay/githubs/freeride/handcrafted-java/gradlew) ([`build.gradle.kts`](file:///Users/coralstay/githubs/freeride/handcrafted-java/build.gradle.kts)) | Java 25 (`--enable-preview`) + JUnit 6.0.0 Gradle 빌드/테스트 래퍼 | `build`, `test`, `clean` | 컴파일 산출물 및 JUnit 테스트 결과. 종료 `0`/`1` | `./gradlew test` |
| 표준 6종 실습 스크립트: [`scripts/run.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-java/scripts/run.sh), [`test.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-java/scripts/test.sh), [`reset.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-java/scripts/reset.sh), [`locate.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-java/scripts/locate.sh), [`snippets.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-java/scripts/snippets.sh), [`help.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-java/scripts/help.sh) | `main.{java,py,cpp,sql}` 실행, `test.*` 채점, `.skeleton/` 복원, `practice`/`content_data` 역추적(`--tree`/키워드), `doctree snippet`/grep 스니펫 검색, 치트시트 출력 | `<실습폴더> [인자...]`, `<키워드\|--tree>` | 실행/채점/검색 결과. 종료 `0`/`1` | `./scripts/run.sh practice/<항목>` · `./scripts/test.sh practice/<항목>` |

#### 19) `freeride/databases`
- **경로**: [`~/githubs/freeride/databases`](file:///Users/coralstay/githubs/freeride/databases)

| 경로 | 역할 및 동작 | 입력 (인자/옵션/환경변수) | 출력 / 생성물 / 종료코드 | 실행 예시 |
| :--- | :--- | :--- | :--- | :--- |
| [`scripts/db.sh`](file:///Users/coralstay/githubs/freeride/databases/scripts/db.sh) + [`docker-compose.yml`](file:///Users/coralstay/githubs/freeride/databases/docker-compose.yml) / [`compose.yaml`](file:///Users/coralstay/githubs/freeride/databases/compose.yaml) | OrbStack > Podman > Docker 런타임 자동 감지 후 4대 DBMS 컨테이너(`mysql` :13306, `postgres` :15432, `mongo` :27017, `oracle` :11521) 제어 및 대화형 DB CLI 접속 | `up [서비스...]` \| `down` \| `status` (`ps`) \| `logs [서비스]` \| `cli <mysql\|postgres\|mongo\|oracle>` \| `orb [start\|stop\|status\|restart]` \| `machine [start\|stop\|status\|init]`. 환경변수: `MYSQL_PORT`, `POSTGRES_PORT`, `MONGO_PORT`, `ORACLE_PORT` 등 | 컨테이너 기동/중지/로그 또는 `mysql`/`psql`/`mongosh`/`sqlplus` 셸. 종료 `0`/`1` | `./scripts/db.sh up postgres mysql` · `./scripts/db.sh status` · `./scripts/db.sh cli postgres` |
| [`scripts/runner_core.py`](file:///Users/coralstay/githubs/freeride/databases/scripts/runner_core.py) · [`scripts/run.sh`](file:///Users/coralstay/githubs/freeride/databases/scripts/run.sh) · [`scripts/test.sh`](file:///Users/coralstay/githubs/freeride/databases/scripts/test.sh) · [`scripts/test_all.sh`](file:///Users/coralstay/githubs/freeride/databases/scripts/test_all.sh) | 실습 파일의 `@engine` 주석을 읽어 해당 DBMS 컨테이너(또는 로컬 SQLite)로 `main.{sql,js}` 실행 / `test.{sql,js}` 단언 채점 / 전체 일괄 검증(`test_all.sh`) | `runner_core.py <경로> [--test]`; `run.sh <폴더\|main.sql>`; `test.sh <폴더>`; `test_all.sh` | 쿼리 실행 결과 또는 PASS/SKIP·FAIL 집계. 종료 `0`/`1` | `./scripts/run.sh practice/<도서>/<항목>` · `./scripts/test.sh practice/<도서>/<항목>` · `./scripts/test_all.sh` |
| [`scripts/locate.sh`](file:///Users/coralstay/githubs/freeride/databases/scripts/locate.sh) ([`locate.py`](file:///Users/coralstay/githubs/freeride/databases/scripts/locate.py)) · [`scripts/snippets.sh`](file:///Users/coralstay/githubs/freeride/databases/scripts/snippets.sh) ([`snippets.py`](file:///Users/coralstay/githubs/freeride/databases/scripts/snippets.py)) · [`scripts/reset.sh`](file:///Users/coralstay/githubs/freeride/databases/scripts/reset.sh) · [`scripts/help.sh`](file:///Users/coralstay/githubs/freeride/databases/scripts/help.sh) | 18권 DB 도서 위치·타겟 DBMS 역추적(`--tree`/`--list`/`--json`), `@snippet` SQL 추출·검증·블로그 발행, `.skeleton/` 리셋, 치트시트 | `locate.py [target] [--tree\|--list] [--json]`; `snippets.py [query] [--list --status --verify --reviewer --notes --export --export-blog]`; `reset.sh <폴더>` | 위치 카드/트리, `tips/snippets.md`, `tips/posts/`, 원본 복구. 종료 `0`/`1` | `./scripts/locate.sh --tree` · `python3 scripts/snippets.py --status` |
| [`scripts/generate_all.py`](file:///Users/coralstay/githubs/freeride/databases/scripts/generate_all.py) + [`generate_content_01~18.py`](file:///Users/coralstay/githubs/freeride/databases/scripts) + [`scaffold_engine.py`](file:///Users/coralstay/githubs/freeride/databases/scripts/scaffold_engine.py) | 18개 도서 데이터셋(`content01_data`~`content18_data`)에서 실습 스캐폴드 일괄 생성/검증 (공용 `scaffold_engine.py` 기반) | `generate_all.py [--force] [--verify]` | `practice/` 전 도서 스캐폴드 생성·검증. 종료 `0`/`1` | `python3 scripts/generate_all.py --verify` |

#### 20) `freeride/coding-style-refactoring-principles`
- **경로**: [`~/githubs/freeride/coding-style-refactoring-principles`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles)

| 경로 | 역할 및 동작 | 입력 (인자/옵션) | 출력 / 생성물 / 종료코드 | 실행 예시 |
| :--- | :--- | :--- | :--- | :--- |
| [`scripts/run.sh`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/run.sh) · [`scripts/test.sh`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/test.sh) · [`scripts/reset.sh`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/reset.sh) · [`scripts/cxx_wrapper.sh`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/cxx_wrapper.sh) | C++·TypeScript·Java·Python 소스를 자동 감지해 `main` 또는 `--test` 모드로 빌드·실행하는 다국어 통합 실행기, 전용 테스트 래퍼, `.skeleton/` 리셋, `@snippet` 마스킹 `g++` 래퍼 | `run.sh <예제폴더> [--test]`; `test.sh <예제폴더>`; `reset.sh <실습폴더>` | 다언어 빌드·실행·테스트 결과. 종료 `0`/`1` | `./scripts/run.sh tracks/<항목>` · `./scripts/test.sh tracks/<항목>` |
| [`scripts/locate.sh`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/locate.sh) ([`locate.py`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/locate.py)) · [`scripts/snippets.sh`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/snippets.sh) ([`snippets.py`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/snippets.py)) · [`scripts/help.sh`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/help.sh) | 9대 명저(`content01`~`content09`) 카타 위치 카드/트리/JSON, `@snippet` 추출·검증·8대 얼개 블로그 발행·린트(`--lint`), 치트시트 | `locate.py [target] [--tree [도서]] [--list] [--json]`; `snippets.py [query] [--status --list --verify --reviewer --notes --export --export-blog --lint]` | 위치 카드/트리, `tips/snippets.md`, `tips/posts/*.md`. 종료 `0`/`1` | `./scripts/locate.sh --list` · `python3 scripts/snippets.py --lint` |
| [`scripts/sync_all.sh`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/sync_all.sh) · [`scripts/validate_content_data.py`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/validate_content_data.py) · [`scripts/apply_file_frontmatter.py`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/apply_file_frontmatter.py) · [`scripts/ocr_cache.py`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/ocr_cache.py) | 4단계 마스터 동기화(프론트매터→목차 트리→메타데이터→스니펫·블로그), JSON 메타데이터 3종·카타 무결성(`--compile`) 검사, `doctree.pipeline.vision_ocr` 연동 도서 목차 OCR 캐시 관리(`--status`/`--extract-all`/`--extract`/`--read`/`--force`) | 각 플래그 | 동기화·검증 결과 및 OCR 목차 캐시. 종료 `0`/`1` | `./scripts/sync_all.sh` · `python3 scripts/validate_content_data.py --compile` · `python3 scripts/ocr_cache.py --status` |
| 스캐폴드/메타데이터 생성기 7종: [`generate_all_contents.py`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/generate_all_contents.py), [`generate_katas.py`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/generate_katas.py), [`generate_missing_content_katas.py`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/generate_missing_content_katas.py), [`generate_testing_and_refactoring_metadata.py`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/generate_testing_and_refactoring_metadata.py), [`generate_tree_metadata.py`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/generate_tree_metadata.py), [`generate_unabbreviated_tocs.py`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/generate_unabbreviated_tocs.py), [`patch_missing_chapters.py`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/patch_missing_chapters.py) | `tracks/` 4개 언어 카타·`practice/10_refactoring_katas`·`docs/{TREE,TESTING_AND_REFACTORING}_METADATA.{json,md}`·완전 목차 생성 및 4개 언어 구문 검증 | `generate_all_contents.py`·`generate_katas.py`: `[--force] [--verify]` | 카타 파일 및 메타데이터 문서 생성. 종료 `0`/`1` | `python3 scripts/generate_all_contents.py --verify` |

#### 21) `freeride/devOps-LifeCycle` 및 표준 스캐폴드 하위 7개 디렉터리
- **대상 경로 (총 8개 디렉터리 — Git 저장소 1개 + `freeride` 내 스캐폴드 하위 7개)**:
  - Git 저장소: [`freeride/devOps-LifeCycle`](file:///Users/coralstay/githubs/freeride/devOps-LifeCycle)
  - 스캐폴드 하위 7개: [`freeride/architecture`](file:///Users/coralstay/githubs/freeride/architecture), [`freeride/business`](file:///Users/coralstay/githubs/freeride/business), [`freeride/handcrafted-ts`](file:///Users/coralstay/githubs/freeride/handcrafted-ts), [`freeride/learning`](file:///Users/coralstay/githubs/freeride/learning), [`freeride/math`](file:///Users/coralstay/githubs/freeride/math), [`freeride/real-estate`](file:///Users/coralstay/githubs/freeride/real-estate), [`freeride/research`](file:///Users/coralstay/githubs/freeride/research)
- **공통 구성 (`doctree scaffold handcrafted` 규격 6종 × 8개 디렉터리 = 48개 스크립트)**:

| 스크립트 (각 디렉터리 `scripts/` 하위) | 역할 및 동작 | 입력 | 출력 / 종료코드 | 실행 예시 |
| :--- | :--- | :--- | :--- | :--- |
| `scripts/run.sh` | 실습 폴더의 `main.py`·`main.cpp`·`main.java`·`main.sql` 자동 감지 고속 실행 | `<실습_폴더_또는_파일> [인자...]` | 실행 출력. 종료 `0`/`1` | `./scripts/run.sh practice/<도서>/<장>/<절>` |
| `scripts/test.sh` | 실습 폴더의 `test.py`·`test.cpp`·`test.java`·`test.sql` 자동 감지 고속 채점 | `<실습_폴더>` | 테스트 결과. 종료 `0`/`1` | `./scripts/test.sh practice/<도서>/<장>/<절>` |
| `scripts/reset.sh` | 실습 폴더의 `main.*`·`test.*`를 `.skeleton/` 초기 상태로 복원 | `<실습_폴더>` | 원본 복원. 종료 `0`/`1` | `./scripts/reset.sh practice/<도서>/<장>/<절>` |
| `scripts/locate.sh` | `practice/`·`content_data/` 키워드 역추적 검색 또는 `--tree` 구조 출력 | `<키워드 \| --tree>` | 일치 목록/트리. 종료 `0`/`1` | `./scripts/locate.sh --tree` |
| `scripts/snippets.sh` | `doctree` 존재 시 `doctree snippet` 위임, 부재 시 `practice`/`tips` `@snippet` grep | `[doctree snippet 인자 또는 검색어]` | 스니펫 목록/검색 결과. 종료 `0`/`1` | `./scripts/snippets.sh --list` |
| `scripts/help.sh` | 해당 프로젝트의 6종 표준 명령어 치트시트 출력 | 없음 | stdout 치트시트. 종료 `0` | `./scripts/help.sh` |

---

## Part C. 목적별 빠른 참조 치트시트 (Quick Reference)

### 1. 환경 점검 · 부트스트랩 · 워크스페이스 동기화
```bash
# 1) 현재 언어 런타임(8종) · @oss(48종) · 로컬 오버라이드 현황 점검
dev-toolchain status
dev-toolchain current

# 2) ~/githubs 저장소 배치 · 심볼릭 링크 · bin/* 55종 공급자 정합성 검증
dev-toolchain workspace status
dev-toolchain workspace tools status

# 3) 새 머신 복원 또는 빠진 @oss/도구만 안전 설치 (먼저 dry-run 권장)
dev-toolchain workspace bootstrap --dry-run
dev-toolchain sync
dev-toolchain workspace tools install --dry-run
dev-toolchain workspace tools install

# 4) 현재 머신 상태를 workspace/*.tsv SSOT로 기록
dev-toolchain workspace capture && dev-toolchain workspace tools capture
```

### 2. 문서 · 과거 프롬프트 · 도서 자산 수집 / 검색
```bash
# 1) 과거 Claude·Antigravity 프롬프트 본문 + 전 저장소 설계·의사결정 문서 즉시 검색 (읽기 전용)
central-docs -f "검색어"

# 2) 중앙 문서·프롬프트 아카이브 최신화 (사전 테스트 통과 시 ~/central-docs 갱신)
central-docs

# 3) 도서 PDF 카탈로그 분류 트리·로컬 3-Way 동기화·보안 감사 확인
doctree classify
doctree sync
doctree audit --strict

# 4) 워크스페이스 고속 코드 검색 + 미리보기
rg -n "패턴" ~/githubs/dev-tools
rg --files ~/githubs/coralstay-software-factory | fzf --preview 'bat --color=always {}'
```

### 3. 커밋 · 훅 · 애자일 워크플로 & 자율 에이전트 실행
```bash
# 1) 새 Git 저장소에 공용 .githooks/(commit-format + source-header) 설치 및 전역 애자일 훅 최신화
git-commit-tool
agile-hooks-install

# 2) Backlog 드래프트 → 승격 → 작업 순서표(work-order.md) 갱신
backlog draft create "기능 제목" -d "설명"
backlog draft promote DRAFT-1
work-order

# 3) 커밋 직전 소스 헤더 자동 갱신 및 엄격 검증
source-header fix --staged
source-header lint --staged --strict

# 4) 승인(Plan-Approved 사람 서명)된 태스크를 격리 워크트리에서 자율 에이전트로 실행
ORCHESTRATOR_MAX_BUDGET_USD=1.00 ORCHESTRATOR_TIMEOUT_MINUTES=30 agent-orchestrator run TASK-1

# 5) 과거 Claude Code 세션 recap 아카이브 조회
python3 ~/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/recap_archive.py query --limit 10
```

### 4. 보안 · 시크릿 · 린트 · 정적 분석 · IaC 비용/품질 게이트
```bash
# 시크릿·취약점·IaC 컴플라이언스 스캔
gitleaks git --redact
trivy fs --scanners vuln,secret,misconfig .
checkov -d infra/ --compact

# 언어·셸·SQL·Actions 정적 분석 & 포맷 검사
ruff check . && ruff format --check . && vulture src/ --min-confidence 60
shellcheck -x scripts/*.sh && shfmt -d -i 2 -ci scripts/
sqlfluff lint --dialect postgres sql/
actionlint

# Terraform · Kubernetes · FinOps 비용 상한 검증
terraform fmt -check -recursive && tflint --recursive
kubectl kustomize deploy/k8s/profiles/core | kubeconform -strict -summary
conftest test -p policy/ deploy/k8s/
infracost breakdown --config-file infracost.yml --format table

# 풀스택 토이 프로젝트 통합 게이트 (VM 자동 프록시)
cd ~/githubs/toy-project/react-next-spring-postgresql-terraform-aws
make test && make cost && make sonar-up && make sonar-scan
```

### 5. eBPF 7-Layer 커널 트레이싱 및 프로토콜 해부
```bash
# 1) 타겟 Rocky 9.8 aarch64 VM 준비 상태 확인 및 빌드·셀프테스트
krayctl status
krayctl build
krayctl selftest all

# 2) 실시간 7-Layer / 특정 계층(L4 TCP, L6 Sched 등) 추적 및 JSONL 스트림 가공
krayctl trace
krayctl trace -L 4 -j -d 3 | jq .

# 3) 22종 와이어 프로토콜 비트 해부 및 100개 프로덕션 장애 시나리오 검증
krayctl proto list
krayctl proto inspect http2
krayctl verify list
krayctl verify inc1 --live

# 4) 로컬 시뮬레이션·웹 대시보드·MCP 서버 구동
cd ~/githubs/dev-tools/ebpf-wire-to-code-tracer
python3 tracer_agent.py --mode simulate --ui web --ui-port 8090
python3 tracer_agent.py --serve mcp
```

### 6. 원서 카타 실습 · 채점 · 스니펫 발행
```bash
# A) OmniVim (Practical Vim 144팁)
practice                   # fzf TUI 선택 후 에디터 실행
check 1                    # diff 채점
reset 1                    # 원본 복구
omnivim-ai solve 1 --json  # 헤드리스 Neovim 자동 풀이·채점

# B) handcrafted-python (hc 통합 CLI)
cd ~/githubs/freeride/handcrafted-python
./scripts/hc books
./scripts/hc locate --tree
./scripts/hc run <도서>/<장>/<항목>
./scripts/hc test <도서>/<장>/<항목>
./scripts/hc sync

# C) handcrafted-cpp / databases / coding-style-refactoring-principles
cd ~/githubs/freeride/databases && ./scripts/db.sh up postgres && ./scripts/test.sh practice/<도서>/<항목>
cd ~/githubs/freeride/handcrafted-cpp && ./scripts/run.sh practice/<트랙>/<항목> && ./scripts/test.sh practice/<트랙>/<항목>
cd ~/githubs/freeride/coding-style-refactoring-principles && ./scripts/run.sh tracks/<항목> --test

# D) 학습 스니펫 검증 및 기술 블로그 포스트 내보내기
doctree snippet --path ~/githubs/freeride/handcrafted-cpp --status
doctree snippet --path ~/githubs/freeride/handcrafted-cpp --verify <심볼> --reviewer coralstay
doctree snippet --path ~/githubs/freeride/handcrafted-cpp --export-blog
```

### 7. 운영 · 신원 · 키 · 저장소 재초기화 / 유지보수 (`upkeep` & `troubleshooting`)
```bash
# 1) 새 신원(Secretive Secure Enclave 키·allowed_signers·git 전역 서명) 적용 및 AI 키 이전
cd ~/githubs/upkeep
sh scripts/identity/apply-identity.sh
sh scripts/identity/migrate-ai-keys.sh
sh scripts/identity/protect-vm-key.sh

# 2) 저장소 재초기화 전 읽기 전용 보안·민감패턴·gitleaks 사전 검사
sh scripts/reinit-preview.sh /tmp/reinit-preview

# 3) 보관 조직 이전 및 사람 서명 재초기화 (반드시 별도 일반 터미널에서 실행)
sh scripts/archive-transfer.sh
sh scripts/reinit.sh <로컬경로>

# 4) Secretive SSH 에이전트 short read 결함 재현/진단
python3 ~/githubs/troubleshooting/troubleshooting-1/secretive_repro.py ~/.ssh/secretive_ai_claude_code.pub --runs 5
```
