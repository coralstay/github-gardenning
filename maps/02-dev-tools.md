# 02. dev-tools (개발 인프라 · 커널 관측 · 생산성 도구) 구조 및 파일 역할 맵

- **작성일**: `2026-11-22`
- **대상 경로 (Read-Only)**: [`~/githubs/dev-tools`](file:///Users/coralstay/githubs/dev-tools) (연동 허브: [`~/githubs/bin`](file:///Users/coralstay/githubs/bin), 루트 심링크: [`~/githubs/ebpf-wire-to-code-tracer`](file:///Users/coralstay/githubs/ebpf-wire-to-code-tracer))
- **상위 인덱스**: [../README.md](../README.md)
- **조사 원칙**: `~/githubs` 100% 읽기 전용(Read-Only) 실물 대조 기반. 캐시(`.git`, `__pycache__`, `.ruff_cache`, `.pytest_cache`, `*.dSYM`, 컴파일 산출물 `*.o`/`*.dylib`)와 `.opensource/` 외부 심링크 내부를 제외한 **모든 소스·eBPF C·헤더·스크립트·설정·템플릿·테스트·문서 말단 파일**의 역할·동작·입력·출력을 정리합니다.

---

## 0. 5개 저장소 한눈에 보기 & `~/githubs/bin/*` CLI 매핑

### 0.1 저장소 총괄표

| # | 저장소 | 핵심 역할 | 주요 스택 | Git 브랜치 / 최신 커밋 / 상태 | 라이선스 | 핵심 파일 규모 |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | [`dev-toolchain`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain) | macOS 언어 런타임(`asdf`) · 오픈소스(`@oss`) · 워크스페이스 배치/도구(`workspace/*.tsv`) 통합 버전 매니저 | POSIX `sh`, Python 3.9+ stdlib, ShellSpec, pytest | `main` · `8361632` (`2026-11-22`) · clean | AGPL-3.0-only *(스타일가이드 CC BY 3.0)* | 진입점 2, 스크립트 20, TSV 3, 문서 7, Spec 19(228예제), pytest 1(37테스트), 백로그 327 |
| 2 | [`central-docs-collector`](file:///Users/coralstay/githubs/dev-tools/central-docs-collector) | `~/githubs`·`~/github-gardenning`·글로벌 AI(`~/.claude`, `~/.gemini`, `~/.codex`, `~/.cursor`) 6대 관점·L0~L4 프롬프트 계층 수집·감사·`launchd` 자동화 CLI | Python 3.12 stdlib, `unittest` | `main` · `27a91ca` (`2026-11-30`) · clean | AGPL-3.0-only | 핵심 Python 2(26테스트·`ruff` 0건), 설정·문서 6 |
| 3 | [`source-header`](file:///Users/coralstay/githubs/dev-tools/source-header) | 소스 파일 머리 주석 YAML 프론트매터 스키마 검증(`lint`)·초기화(`init`)·갱신(`fix`)·pre-commit 훅 CLI | Python 3.12 stdlib, `git`, `unittest` | **`task/TASK-42`** · `fe5a80e` (`2026-11-22`) · clean | AGPL-3.0-only | 핵심 Python 1(`1,200L`), 테스트 2(94테스트), 템플릿 6, 설정·문서 7, 백로그 57 |
| 4 | [`ebpf-wire-to-code-tracer`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer) | L2 XDP ~ L7 Uprobe 7계층 나노초 종단간 eBPF 커널 관측 데몬 · 시뮬레이터 · 22종 프로토콜 분석기 · `krayctl` | eBPF C (CO-RE/libbpf), C11, C++17, Python 3.12 | `main` · `7acc271` (`2026-11-04`) · **dirty 41건** (`36 M`, `5 ??`) | Dual: AGPL-3.0-only + GPL-2.0 | BPF C/H 10(54훅), 데몬 C/H 5, C++ 타겟 2, Python 제어/엔진 9, 테스트 6, 커스텀 참조문서 21+3 JSONL |
| 5 | [`omnivim`](file:///Users/coralstay/githubs/dev-tools/omnivim) | JetBrains·VS Code·Vim·Neovim 크로스 IDE 단축키 SSOT + Practical Vim 144개 실습 드릴 + AI/MCP/Computer Use 브리지 | Bash, Python 3.12, Lua, Vimscript, XML/JSON | `main` · `521d6c7` (`2026-11-17`) · clean | AGPL-3.0-only *(원서 예제·데이터 제외)* | CLI 래퍼 5, IDE 설정 8, 엔진/스크립트 11, 문서 8, 드릴 22장 144팁(576파일), 원서예제 137파일 |

### 0.2 연결된 `~/githubs/bin/*` CLI 심볼릭 링크 총괄 (10개)

| `~/githubs/bin` 링크 | 대상 경로 (상대 링크) | 소속 저장소 | 용도 |
| :--- | :--- | :--- | :--- |
| [`bin/dev-toolchain`](file:///Users/coralstay/githubs/bin/dev-toolchain) | `../dev-tools/dev-toolchain/install.sh` | `dev-toolchain` | 런타임 설치, `@oss` 조회·동기화(`status`/`sync`), `workspace` 관리 통합 진입점 |
| [`bin/dev-toolchain-uninstall`](file:///Users/coralstay/githubs/bin/dev-toolchain-uninstall) | `../dev-tools/dev-toolchain/uninstall.sh` | `dev-toolchain` | 런타임·플러그인·rc·asdf 본체 조건부 제거 진입점 |
| [`bin/central-docs`](file:///Users/coralstay/githubs/bin/central-docs) | `../dev-tools/central-docs-collector/central-docs-collector.py` | `central-docs-collector` | 중앙 문서(`~/central-docs`) 수집·검증·키워드 검색(`-f`) |
| [`bin/source-header`](file:///Users/coralstay/githubs/bin/source-header) | `../dev-tools/source-header/source-header.py` | `source-header` | 소스 YAML 헤더 `lint`/`init`/`fix`/`status`/`new`/`hook` |
| [`bin/krayctl`](file:///Users/coralstay/githubs/bin/krayctl) | `../dev-tools/ebpf-wire-to-code-tracer/krayctl` | `ebpf-wire-to-code-tracer` | eBPF 트레이서 제어, VM 빌드·셀프테스트·100개 실전 시나리오(`verify`) |
| [`bin/omnivim`](file:///Users/coralstay/githubs/bin/omnivim) | `../dev-tools/omnivim/bin/omnivim` | `omnivim` | OmniVim AI 에이전트 메인 CLI (`tips`/`tip`/`exec`/`solve`/`check`/`reset`/`gui`/`keymaps`) |
| [`bin/omnivim-ai`](file:///Users/coralstay/githubs/bin/omnivim-ai) | `../dev-tools/omnivim/bin/omnivim-ai` | `omnivim` | `omnivim`과 동일 대상(`scripts/omnivim_ai.py`)을 호출하는 AI 에이전트 별칭 래퍼 |
| [`bin/practice`](file:///Users/coralstay/githubs/bin/practice) | `../dev-tools/omnivim/bin/practice` | `omnivim` | fzf TUI 팁 검색 및 에디터(`--vim`/`--nvim`/`--code`/`--clion`/`--pycharm`/`--idea`) 실행기 |
| [`bin/check`](file:///Users/coralstay/githubs/bin/check) | `../dev-tools/omnivim/bin/check` | `omnivim` | 실습 파일(`practice.*`) vs 정답(`expected_*`) `diff -u` 0.1초 자동 채점기 |
| [`bin/reset`](file:///Users/coralstay/githubs/bin/reset) | `../dev-tools/omnivim/bin/reset` | `omnivim` | `.original_*` 백업에서 단일 팁 또는 `--all` 전체 원본 복원기 |

---

## 1. `dev-toolchain` — macOS 언어 런타임(`asdf`) · 오픈소스(`@oss`) · 워크스페이스 SSOT 매니저

### 1.1 개요

- **경로**: [`~/githubs/dev-tools/dev-toolchain`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain)
- **Git**: `main` · 원격 `git@github.com:coralstay/dev-toolchain.git` · 최신 커밋 `8361632` (`2026-11-22`, `chore(backlog): TASK-179 문서 연결, 작업 순서 갱신`) · 워킹트리 clean
- **목적**: macOS 전용 개인 개발환경 부트스트래퍼. 단일 [`.tool-versions`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/.tool-versions) SSOT로 **언어/동반 런타임 8종**(`nodejs`, `pnpm`, `java`, `gradle`, `python`, `uv`, `rust`, `golang`)과 **`# @oss` 오픈소스 카탈로그 48종**(6개 도메인: `core` 20, `sh` 6, `python` 3, `cpp` 4, `infra` 13, `study` 2)을 관리하고, `workspace/*.tsv`로 `~/githubs` 저장소 배치·심볼릭 링크·`~/githubs/bin/*` 실행 파일 공급자까지 선언적으로 검증·복원합니다.
- **설계 핵심**: 순수 POSIX `sh` 호환(`dash -n`·`shellcheck -s sh` 검증), Phase별 독립 프로세스 실행, 설치 전 `asdf` 사전 상태 스냅샷 기반 안전한 조건부 제거, `curl|sh` 고정 커밋 SHA 핀 + Homebrew 설치 스크립트 SHA-256 검증.

### 1.2 전체 디렉터리 트리 (최하단 말단 파일 기준)

```text
dev-toolchain/
├── .claude/
│   ├── commands/
│   │   └── backlogging.md                  # Epic->Story->Task 백로그 분할 슬래시 커맨드
│   └── worktrees/                          # (빈 디렉터리, gitignore 대상)
├── .github/
│   └── workflows/
│       └── e2e-verify.yml                  # 실기 macOS(arm64+Intel) E2E 설치/제거 및 린트 CI
├── .claude-code-agile-hooks.json           # humanSigners 훅 설정
├── .gitignore                              # .claude/worktrees/ 무시
├── .mailmap                                # git 작성자 정규화(현재 비어 있음)
├── .shellspec                              # ShellSpec 기본 옵션(--require spec_helper)
├── .source-header.json                     # source-header 포함/제외 글롭 규칙
├── .tool-versions                          # 글로벌 SSOT (언어/동반 8종 + # @oss 48종)
├── CLAUDE.md                               # Backlog.md 및 POSIX sh 작업 지침
├── LICENSE                                 # GNU AGPL-3.0-only 전문
├── README.md                               # 사용법, 규격, 신뢰 경계, 한계 총괄 문서
├── install.sh                              # CLI(`dev-toolchain`) 및 curl|sh 진입점
├── uninstall.sh                            # CLI(`dev-toolchain-uninstall`) 및 curl|sh 제거 진입점
├── workspace/                              # 워크스페이스 배치·링크·도구 SSOT
│   ├── repos.tsv                           # 21개 coralstay 저장소 배치 목록
│   ├── links.tsv                           # 116개 githubs/home 심볼릭 링크 목록
│   └── tools.tsv                           # 63개 선행 도구(prereq)+bin/* 공급자 목록
├── scripts/
│   ├── lib.sh                              # 공용 POSIX sh 라이브러리 (2,202L, 42개 함수)
│   ├── oss_sync.sh                         # @oss 번들/worktree/.opensource 동기화 및 조회
│   ├── workspace.py                        # 표준 라이브러리 전용 워크스페이스/도구 관리 CLI
│   ├── lint/
│   │   └── check-hardcoded-paths.sh        # .asdf 및 /opt/homebrew·/usr/local 하드코딩 린터
│   ├── install/                            # 설치 파이프라인 (Phase 00~07 + 오케스트레이터)
│   │   ├── main.sh
│   │   ├── 00_select.sh
│   │   ├── 01_bootstrap_asdf.sh
│   │   ├── 02_install_plugins.sh
│   │   ├── 03_install_system_deps.sh
│   │   ├── 04_configure_shell_env.sh
│   │   ├── 05_install_runtimes.sh
│   │   ├── 06_set_globals.sh
│   │   └── 07_validate.sh
│   └── uninstall/                          # 제거 파이프라인 (Phase 01~06 + 오케스트레이터)
│       ├── main.sh
│       ├── 01_uninstall_runtimes.sh
│       ├── 02_remove_plugins.sh
│       ├── 03_clean_env_vars.sh
│       ├── 04_remove_system_deps.sh
│       ├── 05_purge_asdf_core.sh
│       └── 06_validate_teardown.sh
├── docs/                                   # 아키텍처·보안·이식성·스타일 기술 문서 (7개)
│   ├── architecture.md
│   ├── download-integrity-techniques.md
│   ├── download-points-inventory.md
│   ├── hardcoded-paths-patterns.md
│   ├── posix-sh-vs-bash-research.md
│   ├── sed-portability-audit.md
│   └── shell-style-guide.md
├── spec/                                   # ShellSpec 단위·회귀 테스트 스위트 (19개 파일, 228개 예제)
│   ├── spec_helper.sh
│   ├── bootstrap_asdf_spec.sh
│   ├── clean_env_vars_spec.sh
│   ├── configure_shell_env_spec.sh
│   ├── entrypoints_spec.sh
│   ├── install_plugins_spec.sh
│   ├── install_runtimes_spec.sh
│   ├── install_system_deps_spec.sh
│   ├── lib_spec.sh
│   ├── main_entrypoints_spec.sh
│   ├── purge_asdf_core_spec.sh
│   ├── remove_plugins_spec.sh
│   ├── remove_system_deps_spec.sh
│   ├── repo_override_spec.sh
│   ├── select_spec.sh
│   ├── set_globals_spec.sh
│   ├── uninstall_runtimes_spec.sh
│   ├── validate_spec.sh
│   └── validate_teardown_spec.sh
├── tests/
│   └── test_workspace.py                   # workspace.py pytest 스위트 (970L, 37개 테스트)
└── backlog/                                # Backlog.md 로컬 전용 트래커 (총 327개 마크다운+설정)
    ├── config.yml                          # project_name: langtoolchain, filesystem_only: true
    ├── readme.md                           # 백로그 폴더 구조 안내
    ├── work-order.md                       # work_order.py 자동 생성 실행 순서표 (TASK-179)
    ├── tasks/                              # task-1 ~ task-179 등 256개 카드
    ├── decisions/                          # decision-1 ~ decision-24 + readme.md (25개)
    ├── milestones/                         # m-0 ~ m-23 + readme.md (24개)
    ├── drafts/                             # draft-1 ~ draft-19 + readme.md (18개)
    ├── docs/                               # doc-1(m-11~m-14 회고) + readme.md (2개)
    ├── completed/                          # readme.md (1개)
    └── archive/
        └── milestones/                     # m-9 - 쉘-파일명-역할별-프리픽스-네이밍.md (1개)
```

### 1.3 그룹별 디렉터리 · 말단 파일 역할 / 동작 / 입출력 표

#### A. 루트 진입점 · 설정 · 워크플로

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`install.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/install.sh) | 메인 CLI(`dev-toolchain`) 및 `curl\|sh` 원라인 설치 진입점 | 로컬 클론 여부(`$0` 심링크 추적)를 판별해 로컬이면 `status`/`current`/`project`/`sync`/`help`→`scripts/oss_sync.sh`, `workspace`→`scripts/workspace.py`, 그 외 플래그→`scripts/install/main.sh`로 `exec` 위임. 파이프 실행이면 고정 커밋 SHA(`10818873...`)를 30초 타임아웃·최대 3회 재시도로 임시 clone 후 `scripts/install/main.sh` 실행(`EXIT` trap으로 임시폴더 정리) | CLI 인자(`status`, `sync`, `workspace`, `--all`, `--yes`, `--dry-run`, `--local[=DIR]`), env(`LANGTOOLCHAIN_REPO_URL`, `LANGTOOLCHAIN_BRANCH`, `LANGTOOLCHAIN_CLONE_TIMEOUT`) | 위임 대상 프로세스 stdout/stderr 및 exit code, 임시 clone 생성/삭제 |
| [`uninstall.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/uninstall.sh) | 제거 CLI(`dev-toolchain-uninstall`) 및 `curl\|sh` 제거 진입점 | `install.sh`와 동일한 로컬/원격 판별 및 고정 SHA clone 로직으로 `scripts/uninstall/main.sh`에 인자 전달 | CLI 인자(`--yes`, `--dry-run`, `-h`/`--help`), env(`LANGTOOLCHAIN_REPO_URL`, `LANGTOOLCHAIN_BRANCH`, `LANGTOOLCHAIN_CLONE_TIMEOUT`) | `scripts/uninstall/main.sh` stdout/stderr 및 exit code |
| [`.tool-versions`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/.tool-versions) | 글로벌 언어 런타임 + `@oss` 오픈소스 카탈로그 단일 SSOT | `asdf` 표준 행(8종: `nodejs lts`, `pnpm 10.33.0`, `java temurin-25.0.2+10.0.LTS`, `gradle 9.4.1`, `python 3.12.13`, `uv 0.12.9`, `rust 1.94.0`, `golang 1.26.1`)과 `# @oss <도메인> <이름> <ref> <url>` 주석 행 48종(`core` 20, `sh` 6, `python` 3, `cpp` 4, `infra` 13, `study` 2)을 선언 | 사람 편집 (버전/도구 갱신) | `~/.tool-versions` 심링크 타겟, `oss_sync.sh`·`00_select.sh`·`02/05/06/07`의 입력 데이터 |
| [`README.md`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/README.md) | 사용자·기여자 종합 매뉴얼 | CLI 사용법, 2계층 `.tool-versions` 규격, `workspace/*.tsv` 사용법, 새 Mac 6단계 복원 절차, 신뢰 경계(m-11) 및 한계 문서화 | 마크다운 읽기 | 사용자 안내 문서 |
| [`CLAUDE.md`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/CLAUDE.md) | 에이전트 작업 규율 및 POSIX sh 지침 | `backlog` CLI 전용 편집 규칙, `require_active_task.py`/`pre_merge_check.py` 훅 유의점, `shellcheck -s sh`→`dash -n`→`shellspec` 검증 절차 명시 | Claude/AI 에이전트 컨텍스트 로드 | 에이전트 행동 제약 |
| [`.github/workflows/e2e-verify.yml`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/.github/workflows/e2e-verify.yml) | GitHub Actions 실기 macOS E2E 검증 파이프라인 | 5개 잡(`lint-hardcoded-paths` on Ubuntu, `full-cycle` arm64+Intel, `no-homebrew-bootstrap`, `no-git-curl-pipe`, `interrupt-and-resume`)으로 실제 설치·제거·복구 검증 | `push`/`pull_request`(`main`, 핵심 경로 변경 시) 또는 `workflow_dispatch` | CI 통과/실패 상태 및 잡 로그 |
| [`.claude/commands/backlogging.md`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/.claude/commands/backlogging.md) | Claude 슬래시 커맨드 프롬프트 | 설계 논의를 `backlog` CLI만 사용해 Milestone(Epic)→Story→Task 계층 카드로 변환 | `$ARGUMENTS` 또는 직전 대화 맥락 | `backlog/milestones/`, `backlog/tasks/` 카드 생성 지시 |
| [`.claude-code-agile-hooks.json`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/.claude-code-agile-hooks.json) / [`.shellspec`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/.shellspec) / [`.source-header.json`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/.source-header.json) / [`.gitignore`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/.gitignore) / [`.mailmap`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/.mailmap) / [`LICENSE`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/LICENSE) | 저장소 메타·린트·라이선스 설정 | 훅 서명자(`human`), ShellSpec `spec_helper` 자동 로드, `source-header` 제외 경로(`docs/shell-style-guide.md` 등), `.claude/worktrees/` 무시, 빈 mailmap, AGPL-3.0-only 원문 제공 | 각 도구(`agile-hooks`, `shellspec`, `source-header`, `git`) 로드 | 각 도구의 런타임 동작 규칙 |

#### B. `scripts/` 공용 라이브러리 · `@oss` 동기화 · `workspace` · 린터

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`scripts/lib.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/lib.sh) | 전체 설치/제거 Phase 공용 POSIX sh 라이브러리 (`2,202L`, 42함수) | 아키텍처별 Homebrew 접두사(`lt_homebrew_prefix`), `ASDF_DATA_DIR` 해소, 사전 상태 스냅샷 기록/조회(`lt_snapshot_prior_asdf_state`/`lt_prior_state_get`), rc 환경변수 SSOT(`lt_env_var_defs`), 배타 락(`acquire_lock`/`release_lock`), `run_phase`/인터럽트 처리, 벽시계 타임아웃(`lt_run_with_timeout`)·재시도(`retry`), 언어별 공식 최신 버전·목록 실시간 fetch 및 TTL 캐시(`lt_resolve_default_version`/`lt_resolve_version_list`) 제공 | 각 스크립트에서 `. "$SCRIPT_DIR/../lib.sh"` 소싱, env(`DRY_RUN`, `ASDF_DATA_DIR`, `LT_LOCK_DIR`, `LT_PRIOR_STATE_FILE`, `LT_VERSION_FETCH_TIMEOUT` 등) | 함수 반환값/stdout, 락 디렉터리 생성/해제, 사전 상태 스냅샷 및 버전 캐시 파일 |
| [`scripts/oss_sync.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/oss_sync.sh) | 글로벌/로컬 `.tool-versions` 및 `@oss` 컨테이너 관리자 (`401L`) | `status`/`current`/`project`/`sync`/`help` 디스패치. `sync` 시 `opensource/{in-use,to-study}/<이름>`에 `upstream/` 얕은 clone, `bundles/<ref>.bundle` 생성, `git worktree add`로 `<ref>/` 폴더 구체화, `current`·`bin`/`dist` 링크(Homebrew 바이너리 폴백 포함), 각 프로젝트 `.opensource/<이름>` 심링크 생성 및 `.git/info/exclude`에 `.opensource/` 등록 | 서브커맨드(`status`, `current`, `project <필터>`, `sync`, `help`), `TOOL_VERSIONS_FILE`, 각 하위 프로젝트 `.tool-versions` | stdout 현황표/로그, `opensource/{in-use,to-study}/*` 번들·워크트리·심링크, `<project>/.opensource/*` 링크 |
| [`scripts/workspace.py`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/workspace.py) | `~/githubs` 저장소·심볼릭 링크·`bin/*` 도구 SSOT 검증/복원 CLI (`947L`, stdlib 전용 Python 3.9+) | `status`(드리프트 탐지: `OK`/`MISSING`/`WRONG-REMOTE`/`WRONG-TARGET`/`NOT-A-LINK`/`DANGLING`/`UNTRACKED`), `link [--force]`(실파일 보호 멱등 링크), `bootstrap`(미존재 저장소만 타임아웃 제어 clone 후 link), `capture`(결정적 TSV 생성, `$HOME`→`~` 정규화), `tools [status\|install\|capture]`(`prereq`→`brew`→`cask`→`uv-tool`→`dev-toolchain sync`→`repo` 빌드→`link` 순차 미설치 항목만 설치) | CLI(`status`/`link`/`bootstrap`/`capture`/`tools ...`, `--dry-run`, `--force`), env(`WORKSPACE_ROOT`, `WORKSPACE_MANIFEST_DIR`, `WORKSPACE_OWNER_PATTERNS`, `WORKSPACE_GIT_TIMEOUT`, `WORKSPACE_TOOLS_TIMEOUT`, `DRY_RUN`), `workspace/*.tsv` | stdout 표/계획(`  + ...`), `workspace/{repos,links,tools}.tsv` 원자적 갱신(`os.replace`), 심볼릭 링크·클론·패키지 설치, exit `0`(일치)/`1`(드리프트·실패)/`2`(매니페스트 오류) |
| [`scripts/lint/check-hardcoded-paths.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/lint/check-hardcoded-paths.sh) | 경로/환경변수 하드코딩 회귀 감지 린터 (`166L`) | 대상 파일에서 주석 줄과 `lib.sh` 유일 정의 allowlist를 제외하고 `.asdf` 리터럴, `/opt/homebrew`·`/usr/local`, `$HOME/.asdf`·`~/.asdf` 3대 금지 패턴을 `grep -nE`로 탐지 | 파일 인자 목록(미지정 시 `install.sh`, `uninstall.sh`, `scripts/lib.sh`, `scripts/workspace.py`, `scripts/{install,uninstall}/*.sh`) | 위반 시 stderr `file:line: 메시지` + exit `1`, 정상 시 stdout `OK` + exit `0` |

#### C. `workspace/` SSOT 매니페스트 디렉터리

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`workspace/`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/workspace) | 워크스페이스 배치·링크·실행파일 SSOT 보관 디렉터리 | `scripts/workspace.py`와 `tests/test_workspace.py`가 읽고 `capture`가 결정적으로 재생성 | `dev-toolchain workspace [tools] capture` | 3종 TSV 매니페스트 파일 |
| [`workspace/repos.tsv`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/workspace/repos.tsv) | `~/githubs` 하위 `coralstay` 소유 저장소 배치 목록 (`21`개 엔트리) | `<상대경로><TAB><원격URL>` 형식으로 깊이 1~3 저장소 선언(`opensource/` 제외) | `workspace capture` 스캔 결과 | `workspace status`·`bootstrap`의 기준 데이터 |
| [`workspace/links.tsv`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/workspace/links.tsv) | `githubs`·`home` 범위 심볼릭 링크 목록 (`116`개 엔트리) | `<범위><TAB><링크><TAB><대상>` 형식으로 `bin/*`, `~/.local/bin/*`, `~/.tool-versions`, 별칭 링크(`ebpf-wire-to-code-tracer`, `freeride/dev-toolchain` 등) 선언. R1~R3 정규화 불변식(`~/.local/bin/*`→`~/githubs/bin/*` 단일 허브, `current` 경유) 준수 | `workspace capture` 스캔 결과 | `workspace status`·`link`·`tools status` 및 `test_workspace.py` R1~R3 검증 기준 |
| [`workspace/tools.tsv`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/workspace/tools.tsv) | 선행 도구(`prereq`) 및 `~/githubs/bin/*` 공급자 목록 (`63`개 엔트리) | `<명령><TAB><공급자><TAB><패키지>[<TAB><비고>]` 형식으로 `prereq`/`brew`/`cask`/`uv-tool`/`oss`/`repo`/`system` 공급자 및 `check:`/`build:` 명세 선언 | `workspace tools capture` (prereq 행은 수동 유지) | `workspace tools status`·`install`의 기준 데이터 |

#### D. `scripts/install/` 설치 파이프라인 (Phase 00~07)

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`scripts/install/main.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/install/main.sh) | 설치 파이프라인 오케스트레이터 (`187L`) | 배타 락 획득→`INT`/`TERM` trap 설정→디스크 여유 공간(5GB) 점검→`00_select.sh` 실행해 `TOOL_VERSIONS_FILE` export→`lt_snapshot_prior_asdf_state` 스냅샷 저장→`01`~`07` 각 Phase를 `run_phase`로 별도 `sh` 프로세스 순차 실행→임시 선택 파일·락 정리 | CLI(`--dry-run`, `--all`, `--yes`, `--local[=DIR]`) | stdout 진행 로그 및 완료 안내, exit `0`/`1`/`130` |
| [`scripts/install/00_select.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/install/00_select.sh) | 대화형/비대화형 언어·버전·스코프 선택기 (`911L`) | TTY에서는 raw `stty` 화살표 메뉴(`lt_arrow_menu`)로 언어 5종+동반 도구(pnpm/gradle/uv) 선택, 공식 버전 목록 조회·뒤로가기 지원, 전역/로컬 스코프 선택. 비-TTY나 `--all`이면 기본값 자동 선택 | CLI(`--all`, `--yes`, `--local[=DIR]`), `.tool-versions`, `/dev/tty` 키 입력, 원격 버전 API/캐시 | `/dev/tty` TUI 프롬프트, **stdout에는 생성된 임시 선택 파일 경로 1줄만 출력**(`# scope: ...` 포함), 취소 시 exit `1` |
| [`scripts/install/01_bootstrap_asdf.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/install/01_bootstrap_asdf.sh) | 설치 Phase 1: Homebrew · `asdf` 부트스트랩 (`246L`) | macOS 확인 후 `brew` 미설치 시 고정 커밋(`c8188c1d...`) Homebrew 설치 스크립트를 HTTPS 강제 다운로드→SHA-256 검증(`12479a24...`)→`NONINTERACTIVE=1 bash` 실행. `asdf` 미설치 시 `brew install asdf` 실행 | env(`DRY_RUN`, `LT_DOWNLOAD_TIMEOUT`), 네트워크 | Homebrew·`asdf` 설치, stdout 로그 및 감사 리포트 |
| [`scripts/install/02_install_plugins.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/install/02_install_plugins.sh) | 설치 Phase 2: `asdf` 플러그인 등록 (`100L`) | 기존 플러그인 업데이트(`\|\| true`) 후 선택 목록의 미설치 플러그인을 `lt_run_with_timeout`(30s)·`retry 3 5`로 추가. 실패 항목은 `FAILED`에 격리 누적 후 종료 시 일괄 보고 | `TOOL_VERSIONS_FILE`(또는 루트 `.tool-versions`), `LT_PLUGIN_TIMEOUT`, `DRY_RUN` | `$ASDF_DATA_DIR/plugins/*` 추가, 실패 시 exit `1` |
| [`scripts/install/03_install_system_deps.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/install/03_install_system_deps.sh) | 설치 Phase 3: Python 빌드용 시스템 패키지 설치 (`39L`) | `lib.sh`의 `$LT_BUILD_DEPS`(`openssl`, `readline`, `sqlite3`, `xz`, `zlib`, `tcl-tk`) 6종을 단일 `retry 3 5 run brew install` 호출로 멱등 설치 | `LT_BUILD_DEPS`, `DRY_RUN` | Homebrew 6개 포뮬러 설치, stdout 로그 |
| [`scripts/install/04_configure_shell_env.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/install/04_configure_shell_env.sh) | 설치 Phase 4: 셸 rc 환경변수 등록 (`86L`) | `$SHELL` 기준 `detect_rc_file()`로 대상 rc(`.zshrc`/`.bash_profile` 등)를 고르고, `lt_env_var_defs` SSOT 정의대로 `brew shellenv`는 `prepend`, `asdf` shims·Java 훅(`set-java-home.{zsh,bash}`)·컴파일 플래그는 `append` | `$SHELL`, `HOME`, `DRY_RUN`, `lib.sh`의 `lt_env_var_defs` | 사용자 rc 파일 수정(멱등), stdout 로그 |
| [`scripts/install/05_install_runtimes.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/install/05_install_runtimes.sh) | 설치 Phase 5: 언어 런타임 컴파일/설치 (`79L`) | `ensure_asdf_on_path`+`ensure_build_flags`로 현재 프로세스에 빌드 플래그 주입 후 선택 목록별 `asdf install <plugin> <ver>` 실행. 개별 실패 격리 후 최종 요약 실패 처리 | `TOOL_VERSIONS_FILE`, `DRY_RUN` | `$ASDF_DATA_DIR/installs/*` 설치, 실패 목록 보고 |
| [`scripts/install/06_set_globals.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/install/06_set_globals.sh) | 설치 Phase 6: 전역/로컬 버전 고정 및 shim 재생성 (`101L`) | 선택 파일 첫 줄 `# scope:`를 읽어 로컬이면 `<TARGET_DIR>`에서 `asdf set` 실행 및 `$ASDF_DATA_DIR/$LT_LOCAL_PINS_FILE_NAME`에 경로 기록, 전역이면 `asdf set -u` 실행 후 `asdf reshim` | `TOOL_VERSIONS_FILE`, `DRY_RUN` | `~/.tool-versions` 또는 `<DIR>/.tool-versions` 갱신, 로컬 핀 추적 파일 갱신, shims 재생성 |
| [`scripts/install/07_validate.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/install/07_validate.sh) | 설치 Phase 7: 사후 전수 검증 (`162L`) | `set -e` 없이 선택된 모든 도구의 `command -v` shim 경로 일치(`WARN` 정책, decision-3)와 버전 출력 코어 일치를 끝까지 점검(`DRY_RUN=true` 시 생략) | `TOOL_VERSIONS_FILE`, 현재 `PATH`, `ASDF_DATA_DIR` | 항목별 `OK`/`WARN`/`FAIL` stdout 로그, `FAIL` 존재 시 exit `1` |

#### E. `scripts/uninstall/` 제거 파이프라인 (Phase 01~06)

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`scripts/uninstall/main.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/uninstall/main.sh) | 제거 파이프라인 오케스트레이터 (`176L`) | `install/main.sh`와 동일 락 획득→`confirm_uninstall`(TTY 확인, `--yes`/비-TTY 자동 통과)→`01`~`05` `run_phase` 순차 실행→`06_validate_teardown.sh` 종료 코드를 캡처해 깨끗함(`0`) vs 세션 캐시 잔재(`1`) 안내 | CLI(`--yes`, `--dry-run`, `-h`/`--help`), `/dev/tty` | stdout 제거 로그 및 `exec $SHELL` 안내, exit `0`/`1` |
| [`scripts/uninstall/01_uninstall_runtimes.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/uninstall/01_uninstall_runtimes.sh) | 제거 Phase 1: `asdf` 런타임 제거 (`120L`) | `TOOL_VERSIONS_FILE` → `~/.tool-versions` → 저장소 `.tool-versions` 순으로 설정을 읽고, `$ASDF_DATA_DIR/$LT_LOCAL_PINS_FILE_NAME`의 로컬 핀 디렉터리까지 순회해 `asdf uninstall` 수행 | `TOOL_VERSIONS_FILE`, `~/.tool-versions`, 로컬 핀 기록 파일, `DRY_RUN` | 설치된 런타임 삭제, stdout 로그 |
| [`scripts/uninstall/02_remove_plugins.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/uninstall/02_remove_plugins.sh) | 제거 Phase 2: `asdf` 플러그인 조건부 제거 (`107L`) | 설치 시점 스냅샷의 `asdf_plugins_preexisting` 목록을 조회해 설치 전부터 있던 플러그인은 보존하고, 이 도구가 추가한 플러그인만 `asdf plugin remove` | `LT_PRIOR_STATE_FILE` 스냅샷, `asdf plugin list`, `DRY_RUN` | 도구 관리 플러그인 삭제 또는 보존 경고 로그 |
| [`scripts/uninstall/03_clean_env_vars.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/uninstall/03_clean_env_vars.sh) | 제거 Phase 3: 셸 rc 설정 줄 삭제 (`86L`) | `$LT_KNOWN_RC_FILES`의 모든 존재하는 rc 파일에서 설치 4단계가 쓴 줄을 `sed -i.bak`로 제거(원본 `.bak` 백업 보존) | `HOME`, `LT_KNOWN_RC_FILES`, `lt_env_var_defs`, `DRY_RUN` | 정리된 rc 파일 + `<rc>.bak` 백업 생성 |
| [`scripts/uninstall/04_remove_system_deps.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/uninstall/04_remove_system_deps.sh) | 제거 Phase 4: Homebrew 빌드 의존성 제거 (`47L`) | `$LT_BUILD_DEPS` 6종 중 설치된 포뮬러만 `brew uninstall` 시도(다른 패키지가 의존해 거부되면 오류 대신 스킵 안내) | `LT_BUILD_DEPS`, `brew list`, `DRY_RUN` | 공유되지 않는 빌드 포뮬러 제거, stdout 로그 |
| [`scripts/uninstall/05_purge_asdf_core.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/uninstall/05_purge_asdf_core.sh) | 제거 Phase 5: `asdf` 본체·데이터 디렉터리 조건부 삭제 (`136L`) | 스냅샷에서 `asdf_preexisting=false`일 때만 `brew uninstall asdf`, `asdf_data_dir_preexisting=false`일 때만 `rm -rf "$TARGET_ASDF_DATA_DIR"`("모르면 안 지움" 기본 안전). `~/.tool-versions` 삭제 후 전체 성공 시 스냅샷 파일 삭제(decision-8) | `LT_PRIOR_STATE_FILE`, `ASDF_DATA_DIR`, `DRY_RUN` | 조건부 `asdf`/`$ASDF_DATA_DIR`/`~/.tool-versions`/스냅샷 삭제, 스킵 시 수동 명령 안내 |
| [`scripts/uninstall/06_validate_teardown.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/scripts/uninstall/06_validate_teardown.sh) | 제거 Phase 6: 제거 잔재 검증 (`86L`) | `set -e` 없이 `command -v asdf`, `:$PATH:` 내 `$ASDF_DATA_DIR/shims`, `$JAVA_HOME`의 `$ASDF_DATA_DIR` 참조 여부를 점검 | 현재 셸 `PATH`, `JAVA_HOME`, `ASDF_DATA_DIR`, `DRY_RUN` | `OK`/`FAIL` 로그, 깨끗하면 exit `0`, 세션 캐시 잔재면 exit `1` |

#### F. `docs/` 기술 문서 · `spec/` 및 `tests/` 테스트 · `backlog/`

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`docs/architecture.md`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/docs/architecture.md) | 아키텍처 개요 (`82L`) | install/uninstall Phase 흐름과 스냅샷 안전장치 개입 지점을 Mermaid 다이어그램으로 기술 | 아키텍처 참조 | Mermaid 흐름도 문서 |
| [`docs/download-integrity-techniques.md`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/docs/download-integrity-techniques.md) | 다운로드 무결성/진위 검증 기법 조사 (`170L`) | SHA-256, PGP, 커밋 SHA 핀 등 검증 기법의 보장 범위와 POSIX sh/macOS 적용 가능성 평가 | TASK-116.1 조사 | m-11 의사결정 근거 문서 |
| [`docs/download-points-inventory.md`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/docs/download-points-inventory.md) | 원격 다운로드 지점 전수 매핑 (`94L`) | 저장소 내 모든 원격 fetch 지점을 "하드닝 대상" vs "통제 밖(신뢰 위임)"으로 분류 | TASK-116.2 감사 | 신뢰 경계 매핑표 |
| [`docs/hardcoded-paths-patterns.md`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/docs/hardcoded-paths-patterns.md) | 경로/환경변수 하드코딩 회귀 패턴 (`83L`) | 실제 회귀 버그 5건(TASK-57/61/65/70/78)의 diff에서 금지 리터럴 패턴 도출 | 과거 회귀 커밋 | `check-hardcoded-paths.sh` 규칙 명세 |
| [`docs/posix-sh-vs-bash-research.md`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/docs/posix-sh-vs-bash-research.md) | POSIX sh 유지 근거 조사 (`171L`) | SonarCloud `shelldre:S7688` 14건 계기로 POSIX sh vs bash 트레이드오프 비교(decision-19) | SonarCloud 분석 | 언어 정책 원자료 |
| [`docs/sed-portability-audit.md`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/docs/sed-portability-audit.md) | `sed` BSD/GNU 이식성 전수 감사 (`84L`) | 저장소 전체 `sed` 실제 호출 2곳의 `-i` 호환성 및 회귀 여부 감사(TASK-126) | 코드베이스 grep | 이식성 감사 보고서 |
| [`docs/shell-style-guide.md`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/docs/shell-style-guide.md) | POSIX sh 코딩 스타일 가이드 (`84L`, CC BY 3.0 2차 저작) | Google Shell Style Guide 시각 규칙 + POSIX sh 제약 + 함수 헤더 규약(decision-11) 정리 | 기여자 참조 | 코딩 컨벤션 기준 |
| [`spec/spec_helper.sh`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/spec/spec_helper.sh) + 18개 `spec/*_spec.sh` | ShellSpec 단위·회귀 테스트 스위트 (**19파일, 228개 `It` 예제**) | 실제 `brew`/`asdf`를 건드리지 않고 모킹·`DRY_RUN=true`·로컬 bare git으로 검증: `lib_spec.sh`(146), `purge_asdf_core_spec.sh`(11), `validate_spec.sh`(9), `remove_plugins_spec.sh`(7), `validate_teardown_spec.sh`(6), `repo_override_spec.sh`(5), `select_spec.sh`(5), `bootstrap_asdf_spec.sh`(4), `clean_env_vars_spec.sh`(4), `entrypoints_spec.sh`(4), `install_plugins_spec.sh`(4), `main_entrypoints_spec.sh`(4), `set_globals_spec.sh`(4), `uninstall_runtimes_spec.sh`(4), `configure_shell_env_spec.sh`(3), `install_runtimes_spec.sh`(3), `remove_system_deps_spec.sh`(3), `install_system_deps_spec.sh`(2) | `shellspec` / `shellspec --shell dash` 실행 | 228개 테스트 PASS/FAIL 결과 및 exit code |
| [`tests/test_workspace.py`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/tests/test_workspace.py) | `scripts/workspace.py` pytest 스위트 (`970L`, **37개 테스트**) | 임시 가짜 HOME·로컬 bare 저장소 샌드박스에서 `status`/`link`/`bootstrap`/`capture`/`tools` 및 시스템 `python3(3.9)` 호환성 검증 + 커밋된 `workspace/{links,tools}.tsv`의 R1~R3·정합성 검사 | `uvx --with pytest pytest -q -p no:cacheprovider tests` | 37개 테스트 결과 및 exit code |
| [`backlog/`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/backlog) (`config.yml`, `readme.md`, `work-order.md` + 7개 하위 폴더) | 로컬 전용 Backlog.md 프로젝트 트래커 (`327`파일) | `filesystem_only: true`, `remote_operations: false`, `task_prefix: "task"`. `tasks/`(256건), `decisions/`(25건: `decision-1`~`24`, 최근 `decision-24`는 Python 전환 결정), `milestones/`(24건: `m-0`~`m-23`), `drafts/`(18건: `ltl` 지속 CLI·Python 전환 등), `docs/`(2건), `completed/`(1건), `archive/milestones/`(1건) | `backlog` CLI, `work_order.py` | 태스크/의사결정/마일스톤 마크다운 및 실행 순서표(`work-order.md` → 현재 대기 `TASK-179`) |

### 1.4 연결된 CLI · 심볼릭 링크 및 특이사항

- **CLI 링크**: `~/githubs/bin/dev-toolchain` → `install.sh`, `~/githubs/bin/dev-toolchain-uninstall` → `uninstall.sh`.
- **추가 워크스페이스 심링크**: `~/.tool-versions` → `~/githubs/dev-tools/dev-toolchain/.tool-versions`, `~/githubs/freeride/dev-toolchain` → `../dev-tools/dev-toolchain`.
- **특이사항**:
  1. `README.md`에는 ShellSpec 예제 수가 `183개`로 기재돼 있으나, 실제 디스크 `spec/*.sh`의 `It` 블록은 총 **228개**입니다.
  2. `backlog/decisions/decision-24` 및 `draft-19`에서 향후 `install.sh` 진입점만 POSIX sh로 남기고 본체를 Python으로 전환하는 방향이 기록되어 있으며, `scripts/workspace.py`가 이미 표준 라이브러리 Python 3.9+ 호환으로 구현되어 있습니다.

---

## 2. `central-docs-collector` — 중앙 문서 · AI 프롬프트 통합 수집(평탄 + 저장소별) 및 검색 CLI

### 2.1 개요

- **경로**: [`~/githubs/dev-tools/central-docs-collector`](file:///Users/coralstay/githubs/dev-tools/central-docs-collector)
- **Git**: `main` · 원격 `git@github.com:coralstay/central-docs-collector.git` · 최신 커밋 `27a91ca` (`2026-11-30`, `feat: launchd 자가 설치·상태관리, --git-push 추가 및 ruff 린트 0건 해소`) · 워킹트리 clean
- **목적**: `~/githubs`(및 형제 `~/github-gardenning`) 워크스페이스의 엔지니어링·보안·설계·의사결정 문서·Git 커밋 이력과 4대 글로벌 AI 경로(`~/.claude`, `~/.gemini`, `~/.codex`, `~/.cursor`)의 지침·전역규칙·메모리·스킬·훅·프롬프트 로그를 6대 관점 + **L0~L4 프롬프트·컨텍스트 계층**으로 분류해 [`~/central-docs`](file:///Users/coralstay/central-docs)에 평탄 사본 + `prompt-hierarchy/` + `references/` + 저장소별 `by-repo/<저장소>/` 트리로 동시 수집하고, `COVERAGE_AUDIT.md`·`--git-snapshot`/`--git-push`·macOS `launchd` 자가 설치/관리까지 제공하는 단일 스크립트 CLI 도구입니다.

### 2.2 전체 디렉터리 트리 (최하단 말단 파일 기준)

```text
central-docs-collector/
├── .opensource/
│   └── ruff -> ~/githubs/opensource/in-use/ruff/0.16.5   # dev-toolchain sync 생성 외부 심링크
├── .gitignore                              # Python/ruff/pytest 캐시, *.pdf, *.epub, .opensource/ 제외
├── .mailmap                                # git 작성자 정규화(비어 있음)
├── .source-header.json                     # source-header 적용 범위 규칙
├── .tool-versions                          # python 3.12.13 + @oss python ruff 0.16.5
├── LICENSE                                 # GNU AGPL-3.0-only 전문
├── README.md                               # 프로젝트 소개 및 빠른 실행·launchd 설치 예시
├── central-docs-collector.py               # 핵심 수집·분류·L0~L4·감사·launchd·검색 CLI (7개 섹션, ruff 0건)
└── test_central_docs_collector.py          # 단위·통합·AST 정합성 검증 테스트 스위트 (26개 메서드, ruff 0건)
```

### 2.3 전체 파일 역할 / 동작 / 입출력 표

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`central-docs-collector.py`](file:///Users/coralstay/githubs/dev-tools/central-docs-collector/central-docs-collector.py) | 메인 수집·추출·L0~L4 계층화·감사·`launchd` 관리·검색 CLI (stdlib 전용, `ruff` 0건) | CLI 인자를 해석해 `--test`(단독 테스트), `--install-launchd`/`--uninstall-launchd`/`--launchd-status`(macOS 스케줄러 관리), `-f`/`--find`(키워드 검색), 또는 기본 수집(사전 테스트 자동 실행 후 `collect_all()` 수행) 실행 | CLI 옵션(`-w`, `-t`, `-f`, `--test`, `--skip-test`, `--no-global`, `--include-tasks`, `--no-tasks`, `--clean-all`, `--git-snapshot`, `--git-push`, `--notify`, `--install-launchd`, `--uninstall-launchd`, `--launchd-status`, `--launchd-interval`), 워크스페이스(`~/githubs`+`~/github-gardenning`), `~/.claude`, `~/.gemini`, `~/.codex`, `~/.cursor` | `~/central-docs/` 평탄 복사 파일, `prompt-hierarchy/00-L0..04-L4/`, `references/`, `by-repo/<저장소>/00-L0..04-L4/{PROMPTS.md,GIT_LOG.md,REPO_SUMMARY.md}`, `PROMPT_HIERARCHY.md`, `DECISIONS_INDEX.md`, `COVERAGE_AUDIT.md`, 5종 프롬프트 아카이브(Append-only), `INDEX.md`, `MANIFEST.json`, 로컬 Git 스냅샷(+선택 push), LaunchAgent plist |
| [`test_central_docs_collector.py`](file:///Users/coralstay/githubs/dev-tools/central-docs-collector/test_central_docs_collector.py) | 단위·통합·문서-코드 AST 정합성 테스트 (6개 `TestCase` 클래스, **26개 테스트**, `ruff` 0건) | 하이픈 파일명을 `importlib`으로 동적 로드해 6개 영역 검증: ① 보안 필터(2), ② 분류(6), ③ 평탄 파일명(4), ④ E2E 수집(1), ⑤ 마크다운/AST 표 일치(4), ⑥ Codex/Cursor/L0~L4/Append-only/Git 로그/스냅샷/`launchd` 설치·상태·해제/`--git-push`(9) | `python3 -m unittest` 또는 `central-docs --test` | 26개 테스트 PASS/FAIL 출력, exit `0`/`1` |
| [`README.md`](file:///Users/coralstay/githubs/dev-tools/central-docs-collector/README.md) | 퀵스타트 안내 | 기본 수집, `--test`, `-f` 검색 실행 예시 및 `by-repo/`·`DECISIONS_INDEX.md` 구조 안내 | 마크다운 읽기 | 사용자 안내 |
| [`.tool-versions`](file:///Users/coralstay/githubs/dev-tools/central-docs-collector/.tool-versions) | 로컬 런타임·오픈소스 핀 | `python 3.12.13` 및 `# @oss python ruff 0.16.5` 선언 | `asdf`, `dev-toolchain sync` | `.opensource/ruff` 링크 생성 근거 |
| [`.source-header.json`](file:///Users/coralstay/githubs/dev-tools/central-docs-collector/.source-header.json) / [`.gitignore`](file:///Users/coralstay/githubs/dev-tools/central-docs-collector/.gitignore) / [`.mailmap`](file:///Users/coralstay/githubs/dev-tools/central-docs-collector/.mailmap) / [`LICENSE`](file:///Users/coralstay/githubs/dev-tools/central-docs-collector/LICENSE) | 저장소 메타·린트·라이선스 설정 | `source-header` 제외 규칙(`**/README.md` 등), 캐시/PDF/EPUB/`.opensource/` 무시, mailmap, AGPL-3.0-only 전문 | 각 도구 로드 | 린트/git/라이선스 정책 |

### 2.4 `central-docs-collector.py` 내부 7개 섹션 및 핵심 함수·모델 요약

| 섹션 | 주요 구성요소 (상수·모델·함수) | 입력 → 처리 → 출력 |
| :--- | :--- | :--- |
| **[섹션 1] 사용자 설정** | `DEFAULT_WORKSPACE_DIR`, `DEFAULT_TARGET_DIR`, `CLAUDE_HOME`, `GEMINI_HOME`, `CODEX_HOME`, `CURSOR_HOME`, `MAX_FLAT_FILENAME_BYTES(240)`, `CATEGORY_META`, `DECISION_DIGEST_SUBCATS`, `LEGACY_PROJECT_ALIASES`, `SECRET_FILE_NAMES`/`SECRET_SUFFIXES`, 내부 메시지·Guardian·트라이비얼 명령 필터 | 전역 설정 상수 → 분류기·필터·저장소 귀속 규칙 제공 |
| **[섹션 2] 데이터 모델** | `@dataclass CollectedItem`(11필드), `@dataclass PromptRecord`(8필드) | 수집 파일 및 프롬프트 1건의 구조화 모델 |
| **[섹션 3] 보안·경로 필터** | `_nfc()`, `is_secret_or_blocked()`, `should_skip_path()`, `detect_project_name()`, `build_flat_filename()` | 파일 `Path` → macOS NFD→NFC 정규화, `.env`/토큰/인증서 차단, 프로젝트명 추론, UUID 8자리 축약 및 240B UTF-8 안전 절단(`~{sha1[:8]}`) |
| **[섹션 4] 파일 분류·스캔** | `classify_workspace_file()`, `scan_workspace()`, `_scan_claude_global()`, `_scan_antigravity_global()`(`config/rules/` 포함), `_scan_codex_global()`, `_scan_cursor_global()`, `scan_global_ai_dirs()` | 워크스페이스(`~/githubs` + 형제 `~/github-gardenning`) 및 `~/.claude`·`~/.gemini`·`~/.codex`·`~/.cursor` → 노이즈 폴더 프루닝 후 후보 리스트 |
| **[섹션 5] 프롬프트 추출기** | `_parse_timestamp()`, `_normalize_project_label()`, `_extract_user_text_from_claude_message()`, `_read_sqlite_readonly()`, `_extract_codex_text()`, `_normalize_cursor_project_slug()`, `extract_all_prompt_records()` | Claude + Antigravity + Codex(SQLite `mode=ro` + `sessions/*.jsonl`) + Cursor(`agent-transcripts/**/*.jsonl`) → 서브에이전트·Guardian review·내부 래퍼 제외 + 시간창 중복 제거 → 시계열 정렬 `list[PromptRecord]` |
| **[섹션 6] 아카이브·저장소별 구조·인덱스** | `compute_sha256()`, `format_size()`, `_to_file_uri()`, `_escape_md_table()`, `_wrap_markdown_code_block()`, `write_codex_memories_goals_archive()`, `write_extracted_prompt_archives()`, `_resolve_repo_bucket()`, `write_by_repo_structure_and_decisions_index()`, `generate_index_markdown()` | 5종 프롬프트 아카이브 + Codex 메모리/목표 아카이브 + `by-repo/<저장소>/` 트리 + `DECISIONS_INDEX.md` + `INDEX.md` 생성 |
| **[섹션 7] 메인 파이프라인·CLI** | `_validate_target_dir()`, `_clean_previous_managed_files()`, `collect_all()`, `run_keyword_search()`, `run_self_tests()`, `build_arg_parser()`, `main()` | 위험 타겟 경로 차단 → 이전 관리 파일/`by-repo/` 정리 → 복사·추출·`by-repo/`·`DECISIONS_INDEX.md`·`INDEX.md`·`MANIFEST.json` 기록 또는 `-f` 통합 검색 |

### 2.5 연결된 CLI 및 특이사항

- **CLI 링크**: `~/githubs/bin/central-docs` → `../dev-tools/central-docs-collector/central-docs-collector.py`.
- **특이사항**:
  1. 기본 실행 시 수집 전에 자동으로 `run_self_tests(verbose=False)`를 실행하는 **자체 테스트 게이트**가 내장되어 있으며, `test_documentation_tables_match_code_ast()`가 파일 상단 주석의 변수/함수 명세표와 실제 Python AST가 100% 일치하는지 강제합니다.
  2. `~/githubs`를 기본 워크스페이스로 실행하면 형제 폴더인 [`~/github-gardenning`](file:///Users/coralstay/github-gardenning)의 마크다운 노트도 자동 동반 수집됩니다.

---

## 3. `source-header` — 소스 파일 머리 주석 YAML 프론트매터 린트 · 초기화 · pre-commit 도구

### 3.1 개요

- **경로**: [`~/githubs/dev-tools/source-header`](file:///Users/coralstay/githubs/dev-tools/source-header)
- **Git**: **`task/TASK-42`** *(주의: `main` 아님)* · 원격 `git@github.com:coralstay/source-header.git` · 최신 커밋 `fe5a80e` (`2026-11-22`, `chore(backlog): TASK-42 PR 기록, DoD #3 체크`) · 워킹트리 clean
- **목적**: 소스 파일 자체의 최상단 주석 YAML 헤더(`--- ... ---`)를 프로젝트 상태 관리의 SSOT로 삼아, 23개 확장자(주석 접두사 `#`, `//`, `--`, 없음 `.md`)에 대해 19개 규칙 코드(`H001`/`H002`/`F001`~`F005`/`S001`/`D001`/`B1`~`B6`/`B8`/`B9`/`L1`/`L2`)를 검사하고, `git` 이력·`.mailmap`·`LICENSE`에서 메타데이터를 자동 유도·갱신하며, `.source-header.json` opt-in 기반 `pre-commit` 훅 진입점을 제공합니다.
- **표준화 규격**: 파일 하단 `본문 노트 표식`(`# ---- N` / `// ---- N` / `-- ---- N` + `======== 노트 ========`) 규격의 SSOT 저장소이기도 합니다.

### 3.2 전체 디렉터리 트리 (최하단 말단 파일 기준)

```text
source-header/
├── .claude-code-agile-hooks/
│   └── coverage-log.jsonl                  # (gitignore) 커버리지 게이트 실행 로그 (5줄)
├── .claude-code-agile-hooks.json           # pytest/pytest-cov 명령, testFirst 글롭, humanSigners 설정
├── .coverage                               # (gitignore) pytest-cov 바이너리 측정 파일
├── .gitignore                              # Python/캐시/커버리지/.claude-code-agile-hooks/ 제외
├── .mailmap                                # git 작성자 정규화(비어 있음)
├── .source-header.json                     # 이 저장소의 source-header 대상 include/exclude 설정
├── .tool-versions                          # python 3.12.13 + @oss python ruff 0.16.5
├── LICENSE                                 # GNU AGPL-3.0-only 전문
├── README.md                               # 헤더 형식, 19개 규칙, status 전이, 본문 노트 표식, ruff ERA001 가이드 (328L)
├── coverage.xml                            # (gitignore) Cobertura 형식 커버리지 리포트
├── source-header.py                        # 단일 파일 표준 라이브러리 CLI 도구 (1,200L)
├── test_source_header.py                   # 핵심 기능·규칙·git·mailmap·훅·노트표식 테스트 스위트 (1,354L, 84개 테스트)
├── test_backlog_cleanup.py                 # TASK-42 브랜치 병합·백로그 카드 정리 검증 테스트 (141L, 10개 테스트)
├── templates/                              # 6개 언어별 주석 설명 포함 시작 템플릿
│   ├── go.go                               # // 접두사 Go 템플릿 + 본문 노트 표식 예시
│   ├── markdown.md                         # 접두사 없는 일반 --- YAML 프론트매터 템플릿
│   ├── python.py                           # #!/usr/bin/env python3 + # 접두사 템플릿 + 노트 표식
│   ├── shell.sh                            # #!/usr/bin/env bash + # 접두사 템플릿 + 노트 표식
│   ├── sql.sql                             # -- 접두사 SQL 템플릿 + 노트 표식
│   └── typescript.ts                       # // 접두사 TypeScript 템플릿 + 노트 표식
└── backlog/                                # Backlog.md 트래커 (총 59파일)
    ├── config.yml                          # project_name: source-header, check_active_branches: true
    ├── work-order.md                       # 대기 태스크 6건(TASK-14, 26, 27, 28, 35, 36) 순서표
    ├── tasks/                              # 31개 카드 (도구 1·2·6단계, 전 저장소 1·2차 헤더 적용 카드)
    ├── drafts/                             # 5개 초안 (draft-1, 3, 9, 11, 14)
    ├── decisions/                          # (비어 있음)
    ├── docs/                               # (비어 있음)
    ├── milestones/                         # (비어 있음)
    └── archive/
        ├── tasks/                          # 11개 보관 카드 (TASK-17~22 upkeep 이관 등)
        ├── drafts/                         # 10개 보관 초안
        └── milestones/                     # (비어 있음)
```

### 3.3 그룹별 디렉터리 · 말단 파일 역할 / 동작 / 입출력 표

#### A. 핵심 CLI · 테스트 · 설정

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`source-header.py`](file:///Users/coralstay/githubs/dev-tools/source-header/source-header.py) | 메인 YAML 헤더 검증·유도·갱신·훅 CLI (`1,200L`, Python 3.12 stdlib) | ① 파서(`parse_frontmatter`, `agile-hooks` `work_order.py` 사본)·`extract_header()`·`render_header()`(고정 `FIELD_ORDER` 유지) ② 10개 규칙 함수(`RULES`: 필수/빈값 `F001`/`F005`, 미지필드 `F002`, 타입 `F003`/`F004`, 상태 `S001`, 날짜 `D001`, 수명주기 `B1`~`B3`, 날짜순서 `B4`, SPDX 파서·`LICENSE` 대조 `B5`/`L1`/`L2`, `THIRD_PARTY_NOTICES.md` 대조 `B6`, staged 본문 변경 신선도 `B8`) ③ 6개 서브커맨드: `lint [paths] [--staged\|--since REF] [--strict]`, `init [paths] [--license]`, `fix --staged`(부분 staged는 `B9` 차단), `status [--status] [--task]`, `new <path> --title ...`, `hook pre-commit`(`.source-header.json` opt-in 확인 후 `fix --staged` → `lint --staged`) | CLI 서브커맨드·플래그, 대상 파일 또는 git 인덱스(`git show :rel`), `HEAD:rel`, `.source-header.json`, 저장소 `LICENSE`·`.mailmap`·`THIRD_PARTY_NOTICES.md` | `path:line: level: msg (code)` 컴파일러식 출력(`lint`/`fix`), `STATUS FILE TASK UPDATED` 표(`status`), 파일 헤더 삽입/갱신+`git add`(`init`/`fix`/`new`), exit `0`(통과)/`1`(규칙 오류)/`2`(인자·경로·ref 오류) |
| [`test_source_header.py`](file:///Users/coralstay/githubs/dev-tools/source-header/test_source_header.py) | 핵심 기능 전수 테스트 스위트 (`1,354L`, **84개 테스트**) | 임시 디렉터리(`TempDirCase`) 및 임시 git 저장소(`GitCase`)에서 추출/렌더, `agile-hooks` 파서 동일성, 19개 규칙 코드, `--staged`/`--since`, `init` 멱등성·mailmap, `fix --staged` 부분 스테이지 차단(`B9`), `status`/`new`, `templates/` 및 자기자신 dogfooding·`ruff` 통과, `hook pre-commit`, 심링크 실행, 본문 노트 표식 간섭 없음 검증 | `pytest` 또는 `python3 -m unittest` | 84개 테스트 결과 및 exit code |
| [`test_backlog_cleanup.py`](file:///Users/coralstay/githubs/dev-tools/source-header/test_backlog_cleanup.py) | TASK-42 이력·백로그 정리 검증 테스트 (`141L`, **10개 테스트**) | 실제 저장소의 `git` 이력(`task/TASK-4`·`25`·`20` 커밋 조상 여부, `Plan-Approved` 보존)과 백로그 카드 상태/증거/아카이브 이동, `source-header lint --strict .` 통과 여부 검증 | 현재 저장소 `.git` 및 `backlog/` | 10개 테스트 결과 및 exit code |
| [`README.md`](file:///Users/coralstay/githubs/dev-tools/source-header/README.md) | 규격서 및 사용 가이드 (`328L`) | 확장자-주석 접두사 표, 필수/선택 필드 16종, 규칙 코드 19종, 5단계 `status` 전이, CLI/pre-commit 사용법, 본문 노트 표식(`---- N` + `======== 노트 ========`) 규격, 기존 주석 변환 규칙, `ruff ERA001` 충돌 해결책 문서화 | 사람·에이전트 참조 | 규격 문서 |
| [`.claude-code-agile-hooks.json`](file:///Users/coralstay/githubs/dev-tools/source-header/.claude-code-agile-hooks.json) | Agile 훅 테스트·커버리지 게이트 설정 | `testCommand`, `coverageCommand`(pytest-cov XML+term-missing), `testFirst`(`source-header.py` ↔ `test_*.py`), `humanSigners` 정의 | `claude-code-agile-hooks` 훅 실행 | 테스트/커버리지 게이트 적용 및 `.coverage`/`coverage.xml`/`.claude-code-agile-hooks/coverage-log.jsonl` 산출 |
| [`.source-header.json`](file:///Users/coralstay/githubs/dev-tools/source-header/.source-header.json) / [`.tool-versions`](file:///Users/coralstay/githubs/dev-tools/source-header/.tool-versions) / [`.gitignore`](file:///Users/coralstay/githubs/dev-tools/source-header/.gitignore) / [`.mailmap`](file:///Users/coralstay/githubs/dev-tools/source-header/.mailmap) / [`LICENSE`](file:///Users/coralstay/githubs/dev-tools/source-header/LICENSE) | 저장소 설정·런타임 핀·라이선스 | `source-header` opt-in 활성화(`README.md`까지 포함 검사!), `python 3.12.13` + `@oss ruff 0.16.5`, 캐시·커버리지 산출물 제외, AGPL-3.0-only 원문 | 각 도구 로드 | 린트 대상 선택 및 저장소 규칙 |

#### B. `templates/` 언어별 헤더 템플릿 (6종) 및 `backlog/`

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`templates/`](file:///Users/coralstay/githubs/dev-tools/source-header/templates) | 6개 언어용 복사-사용 시작 템플릿 디렉터리 | 모든 템플릿이 필수/선택 필드 인라인 YAML 주석과(Markdown 제외) 본문 노트 표식 예시를 포함하며 `test_source_header.py`가 유효성을 자동 검사 | 새 파일 작성 시 복사 | 표준 준수 헤더 초안 |
| [`templates/python.py`](file:///Users/coralstay/githubs/dev-tools/source-header/templates/python.py) | Python 템플릿 | `#!/usr/bin/env python3` + `# ---` 블록 + `def main()` `# ---- 1` + `# ======== 노트 ========` | 복사 후 편집 | Python 표준 소스 파일 |
| [`templates/shell.sh`](file:///Users/coralstay/githubs/dev-tools/source-header/templates/shell.sh) | Shell 템플릿 | `#!/usr/bin/env bash` + `# ---` 블록 + `set -euo pipefail  # ---- 1` + 노트 구역 | 복사 후 편집 | Shell 표준 스크립트 |
| [`templates/go.go`](file:///Users/coralstay/githubs/dev-tools/source-header/templates/go.go) | Go 템플릿 | `// ---` 블록 + `package example  // ---- 1` + `// ======== 노트 ========` | 복사 후 편집 | Go 표준 소스 파일 |
| [`templates/typescript.ts`](file:///Users/coralstay/githubs/dev-tools/source-header/templates/typescript.ts) | TypeScript 템플릿 | `// ---` 블록 + `export const main = ...  // ---- 1` + 노트 구역 | 복사 후 편집 | TS/JS 표준 소스 파일 |
| [`templates/sql.sql`](file:///Users/coralstay/githubs/dev-tools/source-header/templates/sql.sql) | SQL 템플릿 | `-- ---` 블록 + `select 1;  -- ---- 1` + `-- ======== 노트 ========` | 복사 후 편집 | SQL/Lua 표준 파일 |
| [`templates/markdown.md`](file:///Users/coralstay/githubs/dev-tools/source-header/templates/markdown.md) | Markdown 템플릿 | 1번 줄 접두사 없는 `--- ... ---` YAML 프론트매터(본문 노트 표식 없음) | 복사 후 편집 | Markdown 표준 문서 |
| [`backlog/`](file:///Users/coralstay/githubs/dev-tools/source-header/backlog) (`config.yml`, `work-order.md`, `tasks/` 31, `drafts/` 5, `archive/` 21) | 전 워크스페이스 `source-header` 롤아웃 백로그 | `config.yml`(`check_active_branches: true`), `work-order.md`(대기 6건: `ebpf-wire-to-code-tracer`·`handcrafted-python`·`dev-toolchain` 노트 변환·`.githooks` 확대 등), 완료/아카이브 카드 관리 | `backlog` CLI, `work_order.py` | 태스크/초안/아카이브 카드 및 실행 순서표 |

### 3.4 연결된 CLI 및 특이사항

- **CLI 링크**: `~/githubs/bin/source-header` → `../dev-tools/source-header/source-header.py` (`coding-agent-git-commit-tool`의 `.githooks/pre-commit.d/20-source-header`가 호출하는 진입점).
- **특이사항**:
  1. 현재 워킹 디렉터리가 `main`이 아닌 **`task/TASK-42` 브랜치**에 체크아웃되어 있습니다(워킹트리는 clean).
  2. `README.md` 21번 줄에는 "이 저장소에는 아직 `LICENSE` 파일이 없다"는 과거 문장이 남아 있으나, 실제로는 `LICENSE`(AGPL-3.0-only) 파일이 존재하고 324번 줄에도 `LICENSE`가 문서화되어 있습니다.
  3. 다른 저장소들과 달리 이 저장소의 `.source-header.json`은 `**/README.md`를 제외하지 않아 `README.md` 자체도 YAML 헤더를 보유·검증합니다.

---

## 4. `ebpf-wire-to-code-tracer` (`kray`) — 7계층 나노초 커널 관측 데몬 · 시뮬레이터 · CLI

### 4.1 개요

- **경로**: [`~/githubs/dev-tools/ebpf-wire-to-code-tracer`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer)
- **루트 심볼릭 링크**: [`~/githubs/ebpf-wire-to-code-tracer`](file:///Users/coralstay/githubs/ebpf-wire-to-code-tracer) → `dev-tools/ebpf-wire-to-code-tracer` (구 루트 경로 호환 및 문서 내부 링크 유지용)
- **Git**: `main` · 원격 `git@github.com:coralstay/ebpf-wire-to-code-tracer.git` · 최신 커밋 `7acc271` (`2026-11-04`, `docs: add industry eBPF comparison and 11 real-world application scenarios to README`) · **미커밋 변경 41건** (`36 M`, `5 ??`: `kray/catalog_100.py`, `references/`, `ai_diagnosis.json`, `trace_output.{dot,svg}`)
- **목적**: 물리 NIC 도착(L2 XDP) → IP 라우팅(L3) → TCP/UDP/UNIX(L4) → 소켓 버퍼 체류·메모리 복사·페이지 폴트·블록 I/O(L5) → Futex·스레드 풀 핸드오프·CPU 런큐 대기(L6) → 스트립된 공유 라이브러리 포함 유저 함수 실행(L7 Uprobe/16단 Shadow Stack) → Egress 송신까지 <strong>단일 64비트 `req_id`</strong>로 상관 추적하는 Rocky Linux 9.8(`5.14.0-687.10.1.el9_8.0.1.aarch64`) 타겟 eBPF 관측성 플랫폼입니다.
- **이중 실행 아키텍처**: ① Linux 타겟 VM에서 `libbpf` CO-RE Skeleton(`tracer_daemon`, `test_progs`)으로 실제 커널 실행 ② macOS 호스트에서 `mock_bpf_runtime.h` + `kernel_sim_harness.c`(`libtracer_kernel_sim.dylib`)로 동일 BPF 소스를 네이티브 컴파일해 단위·통합 검증 및 `tracer_agent.py` 시각화 수행.

### 4.2 전체 디렉터리 트리 (최하단 말단 파일 기준)

```text
ebpf-wire-to-code-tracer/   (← ~/githubs/ebpf-wire-to-code-tracer 심링크 대상)
├── .opensource/
│   ├── bcc -> ~/githubs/opensource/in-use/bcc/v0.34.0
│   ├── bpftool -> ~/githubs/opensource/in-use/bpftool/v7.8.1
│   └── libbpf -> ~/githubs/opensource/in-use/libbpf/v1.8.0
├── .gitignore                              # references/* 대용량·빌드 산출물(*.o/*.so/*.dylib/*.skel.h)/archive/ 제외
├── .tool-versions                          # @oss cpp: libbpf v1.8.0, bpftool v7.8.1, bcc v0.34.0
├── Dockerfile                              # Rocky Linux 9 컨테이너 빌드 정의 (구 test_harness.sh 참조 주의)
├── LICENSE                                 # GNU AGPL-3.0-only (유저 공간 도구)
├── LICENSE.GPL-2.0                         # GNU GPL-2.0 (커널 eBPF 프로그램 듀얼 라이선스)
├── Makefile                                # BPF·스켈레톤·데몬·셀프테스트·목업·시뮬레이터 통합 빌드
├── README.md                               # 10-Book 통합 마스터 명세서 (11,137L — 구 PROMPT_SPEC.md=Book IX 포함)
│
├── progs/                                  # [Kernel eBPF 마이크로 모듈: 총 54개 훅, CO-RE]
│   ├── Makefile                            # 개별 *.bpf.o, *.skel.h 및 tracer_modular_combined.bpf.o 빌드
│   ├── kray_common.h                       # 공용 64B 이벤트·16개 BPF 맵·락프리 64-슬롯 핸드오프 링·헬퍼 (645L)
│   ├── tracer_l2_xdp.bpf.c                 # L2 XDP/netif/net_dev_queue/net_dev_xmit (4훅, 712L)
│   ├── tracer_l3_ip.bpf.c                  # L3 ip_rcv/ipv6_rcv/ip_output/ip6_output/icmp_rcv/arp_rcv (6훅, 505L)
│   ├── tracer_l4_tcp.bpf.c                 # L4 TCP/UDP/UNIX 송수신, inet_sock_set_state, retransmit, kfree_skb (14훅, 1,098L)
│   ├── tracer_l5_syscall.bpf.c             # L5 tcp/udp_recvmsg, copy_datagram, mm_fault, epoll, read/write, block_rq (21훅, 936L)
│   ├── tracer_l6_sched.bpf.c               # L6 futex enter/exit, fork, sched_waking/wakeup/switch (6훅, 311L)
│   └── tracer_l7_uprobe.bpf.c              # L7 uprobe entry, ret_insn, uretprobe return (3훅, 274L)
│   # (+ 빌드 산출물: progs/*.bpf.o 6개, 루트 tracer_kernel_bpf.o)
│
├── tracer_kernel.c                         # progs/kray_common.h + 6개 *.bpf.c 단일 통합 래퍼 (34L)
├── kray_bpf_core_compat.h                  # BCC 매크로 -> libbpf CO-RE BTF & RHEL9 trace_event_raw_* 브리지 (132L)
├── mock_bpf_runtime.h                      # macOS/유저공간용 BPF 맵·링버퍼·장애주입 에뮬레이션 런타임 (535L)
├── kernel_sim_harness.c                    # tracer_kernel.c를 KRAY_USER_SIM으로 노출하는 C 하네스 (1,118L -> libtracer_kernel_sim.dylib)
│
├── tracer_daemon.c                         # 프로덕션 C eBPF 텔레메트리 데몬 진입점 (610L)
├── daemon/                                 # C 데몬 기능별 모듈 헤더 (4종)
│   ├── daemon_types.h                      # 설정 구조체, 원자 카운터, 시그널 핸들러 (106L)
│   ├── daemon_preflight.h                  # 권한·BTF·Cgroups v2 메모리·ELF/eh_frame 심볼/RET 오프셋 해석 (876L)
│   ├── daemon_sweeper.h                    # 고아 XDP 청소 및 30초 TTL 유휴 플로우 스위퍼 (62L)
│   └── daemon_formatter.h                  # ARM64 메모리 배리어·링버퍼 소비자·ANSI/JSON 출력·병목 판정 (466L)
│
├── mock_server.cpp                         # 멀티스레드 C++17 HTTP/TCP 서버(I/O->CondVar->Worker 풀) (420L -> mock_server)
├── libcrypto_mock.cpp                      # strip 대상 공유 라이브러리 타겟 (34L -> libcrypto_mock.so)
│
├── krayctl                                 # 휴먼 오퍼레이터 Pure Python 3 CLI 진입점 (101L)
├── kray/                                   # Zero-.sh 파이썬 컨트롤 플레인 패키지 (6모듈)
│   ├── __init__.py                         # 버전, VM 타겟 env, BSD <sysexits.h> 코드, ANSI 컬러 (33L)
│   ├── catalog_100.py                      # 100개 실전 단일-VM 실습/장애 시나리오 선언 카탈로그 (953L, untracked)
│   ├── help_docs.py                        # 서브커맨드 도움말, 매뉴얼, 리눅스 네이티브 치트시트 (254L)
│   ├── host_ops.py                         # 호스트 측 rsync/ssh(shell=False) 오케스트레이션 및 install/uninstall (404L)
│   ├── remote_target.py                    # 타겟 Rocky 9.8 VM 내부 네이티브 빌드·트레이스·검증 엔진 (875L)
│   └── verify_scenarios.py                 # `krayctl verify` 시나리오 조회·단건/배치 실행기 (188L)
│
├── kray_proto_dissector.py                 # 22종 네트워크/L7 프로토콜 비트 단위 파서 + 242종 퍼징 방어 (1,931L)
├── tracer_agent.py                         # 통합 유저공간 엔진(상관분석, 3티어 심볼화, Graphviz, HTML 대시보드, TUI, MCP/REST) (3,998L)
│
├── test_progs.c                            # 리눅스 업스트림 스타일 네이티브 C BPF 셀프테스트 러너 (376L, 7개 테스트)
├── test_verification_suite.py              # TEST-01~24 아키텍처·시뮬레이터 마스터 통합 검증 (2,414L, 24개 테스트)
├── test_all_command_scenarios.py           # 110개 CLI 명령어 시나리오 전수 검증 (675L, 59개 메서드)
├── test_cli_standards.py                   # TLPI/POSIX/sysexits CLI 규격 검증 (159L, 9개 테스트)
├── test_failure_conditions.py              # FAIL-01~08 장애 모드·하드닝 검증 (687L, 8개 테스트)
├── test_live_packets.py                    # 실제 소켓 패킷 송수신·22종 프로토콜 검증 (806L, 23개 테스트)
│
├── [트레이스·진단 산출물 16종]
│   ├── ai_diagnosis{,_baseline,_overflow,_patched,_zoom}.json   # 5개 시나리오별 AI 진단 JSON
│   ├── trace_{output,baseline,overflow,patched,zoom}.{dot,svg}  # 10개 Graphviz 토폴로지 DOT/SVG 쌍
│   └── trace_dashboard.html                                     # 인터랙티브 7계층 HTML 대시보드
│
└── references/                             # 기술 명세·아키텍처·감사·세션 아카이브 및 외부 참조 저장소 (untracked)
    ├── README.md                           # 6대 필라 + 외부 참조 마스터 카탈로그 (66L)
    ├── failure_conditions_20_iterations_report.json  # 20회 연속 장애 검증 실측 JSON 리포트
    ├── BPF-성능-분석-도구.pdf              # (gitignore) Brendan Gregg 원서 PDF (246MB)
    ├── specifications/                     # [Pillar 1] 01_protocol_rfcs_and_framing.md, 02_telemetry_contracts_and_w3c.md, 03_iana_assigned_numbers_matrix.md (3파일)
    ├── kernel_architecture/                # [Pillar 2] 01_skb_lifecycle.. ~ 05_rhel9_drop_reasons.. (5파일)
    ├── ebpf_internals/                     # [Pillar 3] 01_verifier_rules.. ~ 03_rhel9_multi_attach.. (3파일)
    ├── runtime_abi/                        # [Pillar 4] 01_elf_dwarf.. ~ 03_aarch64_unwind_safe_uprobes.. (3파일)
    ├── audit_and_verification/             # [Pillar 5] 01_live_ebpf_vs_harness_audit.md, 02_verification_history_and_postmortem.md (2파일)
    ├── experiment_archives/                # [Pillar 6] 00_MASTER.. ~ 03_audit_session.. (4 MD) + raw_transcripts/ (3 JSONL)
    └── [외부 참조 저장소 10종 (gitignore)]  # rocky9.8-kernel(101,890파일), ebpf-docs-master(1,292), bcc-libbpf-tools(223), xdp-tutorial(113), coroot-node-agent(66), bpftrace(64), libbpf-bootstrap(61), grafana-beyla(25), upstream-kernel-bpf-docs(9), bpf-core-and-verifier-guides(4 HTML)
```

### 4.3 그룹별 디렉터리 · 말단 파일 역할 / 동작 / 입출력 표

#### A. 커널 eBPF 마이크로 모듈 (`progs/`) 및 호환/시뮬레이션 하네스

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`progs/kray_common.h`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/progs/kray_common.h) | 공통 구조체·BPF 맵·헬퍼 헤더 (`645L`) | 64B packed `kray_event_t`, 16B `kray_runtime_cfg_t`, `flow_key_t`(16B), `flow_state_t`, `tid_ctx_t`(16단 Shadow Stack 포함), 64-슬롯 락프리 `handoff_ring_t` 및 16개 BPF 맵(`runtime_config_map`, `ingress/egress_flow_map`, `active_ctx_map`, `pending_handoff_map`, `skb_egress_map`, `inflight_bio_map`, `ipv6_addr_map`, `req_meta_map`, `flow_meta_map`, `sock_req_map`, `sock_role_map`, `events` 64KB RingBuf, `drop_cnt_map`, `uprobe_rate_limit_map`, `kprobe_recursion_guard`), `emit_kray_event()`/`publish_handoff_slot_ex()`/`claim_handoff_slot()` 정의 | `KRAY_BPF_CORE` / `KRAY_USER_SIM` / `KRAY_USER_DAEMON` / BCC 빌드 매크로 | 모든 `progs/*.bpf.c`·`tracer_daemon.c`·`kernel_sim_harness.c`의 단일 ABI 정의 |
| [`progs/tracer_l2_xdp.bpf.c`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/progs/tracer_l2_xdp.bpf.c) | L2 NIC Ingress/Egress BPF 모듈 (`712L`, **4훅**) | `xdp_ingress_filter`(802.1Q/802.1ad VLAN 언래핑, 페이로드 판별, 64비트 `req_id` 채번, TCP RST 퇴거), `tp/net/netif_receive_skb`, `tp/net/net_dev_queue`, `tp/net/net_dev_xmit`로 L2 양방향 타임스탬프 계측 | XDP 프레임(`xdp_md`), `sk_buff` 커널 트레이스포인트, `runtime_config_map` | `ingress_flow_map`·`egress_flow_map` 갱신, `LAYER_INGRESS_NIC`/`LAYER_EGRESS_NIC` 링버퍼 이벤트 |
| [`progs/tracer_l3_ip.bpf.c`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/progs/tracer_l3_ip.bpf.c) | L3 IP/ICMP/ARP BPF 모듈 (`505L`, **6훅**) | `kprobe/ip_rcv`, `ipv6_rcv`(확장 헤더 언롤링), `ip_output`, `ip6_output`, `icmp_rcv`, `arp_rcv`에서 라우팅·단편화·Netfilter 구간 지연 계측 및 IPv6 32비트 폴딩 해시(`ipv6_addr_map`) 기록 | 커널 `sk_buff` / `sock` 인자 | `flow_state_t` L3 타임스탬프 갱신, `OSI_L3_IP` 이벤트 |
| [`progs/tracer_l4_tcp.bpf.c`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/progs/tracer_l4_tcp.bpf.c) | L4 전송계층 TCP/UDP/UNIX BPF 모듈 (`1,098L`, **14훅**) | `tcp_v4_rcv`/`tcp_v6_rcv`, `tp/sock/inet_sock_set_state`(연결 수명주기), `tp/tcp/tcp_retransmit_skb`, `tp/skb/kfree_skb`(`reason > 2` 드롭 사유 귀속), `__tcp_transmit_skb`, `udp{,v6}_rcv`, `udp{,v6}_sendmsg`(enter/ret), `unix_stream_{recv,send}msg` 계측 | 커널 `sk_buff`, `sock`, `msghdr`, tracepoint 컨텍스트 | `ingress/egress_flow_map`, `skb_egress_map`, `sock_req_map`, `OSI_L4_TCP`·`FLAG_SKB_DROP`/`FLAG_TCP_RETRANSMIT` 이벤트 |
| [`progs/tracer_l5_syscall.bpf.c`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/progs/tracer_l5_syscall.bpf.c) | L5 소켓 큐·메모리 복사·블록 I/O BPF 모듈 (`936L`, **21훅**) | `tcp_recvmsg`(enter/ret, `sk_rcvbuf` 체류 `dwell_ns` 산출), `sys_enter_read`, `skb_copy_datagram_iovec`/`iter` retprobe, `handle_mm_fault`(페이지 폴트 카운트), `epoll_pwait`/`epoll_wait`(enter/exit), `sys_{enter,exit}_write`, `tcp_sendmsg`(enter/ret, 스트리밍 TX 추적), `udp{,v6}_recvmsg`(enter/ret), `block_rq_{insert,issue,complete}` 계측 | 소켓/시스템콜/블록 I/O 커널 이벤트 | `active_ctx_map`, `inflight_bio_map`, `OSI_L4_SOCKET`/`OSI_L5_SYSCALL_MEM` 이벤트 |
| [`progs/tracer_l6_sched.bpf.c`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/progs/tracer_l6_sched.bpf.c) | L6 Futex · 스레드 핸드오프 · 스케줄러 BPF 모듈 (`311L`, **6훅**) | `sys_{enter,exit}_futex`(락 대기 및 핸드오프 슬롯 발행), `sched_process_fork`, `sched_waking`, `sched_wakeup`, `sched_switch`(워커 스레드 `req_id` 인계, 런큐 대기 `runqlat`, 코어 마이그레이션, 누적 Off-CPU 시간 `acc_off_cpu_ns` 산출) | `syscalls`/`sched` tracepoint 이벤트 | `pending_handoff_map`, `active_ctx_map`, `OSI_L6_PRE_COMPUTE` 이벤트 |
| [`progs/tracer_l7_uprobe.bpf.c`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/progs/tracer_l7_uprobe.bpf.c) | L7 유저 함수 ALU Shadow Stack BPF 모듈 (`274L`, **3훅**) | `trace_uprobe_entry`(핸드오프 슬롯 클레임, 16단 Shadow Stack push, `acc_off_cpu_ns` 스냅샷, 10k/s 적응형 속도 제한), `trace_uprobe_ret_insn`(ARM64 unwind-safe RET 인스트럭션 uprobe), `trace_uprobe_return`(uretprobe 트램펄린 IP 왜곡 보정 및 순수 연산 시간 계산) | 유저 공간 `pt_regs` + attach cookie | `active_ctx_map` Shadow Stack 갱신, `LAYER_USER_FUNC`/`OSI_L7_APP` 이벤트 |
| [`progs/Makefile`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/progs/Makefile) | 마이크로 BPF 모듈 빌드 규칙 (`43L`) | `clang -target bpf -mcpu=v3 -DKRAY_BPF_CORE`로 6개 `*.bpf.o` 컴파일, `bpftool`로 `*.skel.h` 및 `tracer_modular_combined.bpf.o` 링크 | `progs/*.bpf.c`, `kray_common.h`, `vmlinux.h` | `progs/*.bpf.o`, `progs/*.skel.h`, `tracer_modular_combined.bpf.o` |
| [`tracer_kernel.c`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/tracer_kernel.c) | 단일 컴포짓 BPF 래퍼 (`34L`) | `progs/kray_common.h`와 6개 `progs/tracer_l*.bpf.c`를 순서대로 `#include`해 통합 오브젝트·시뮬레이터 간 100% 동일 소스 보장 | C/BPF 컴파일러 입력 | `tracer_kernel_bpf.o` / `libtracer_kernel_sim.dylib` 단일 번역 단위 |
| [`kray_bpf_core_compat.h`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/kray_bpf_core_compat.h) | BCC → libbpf CO-RE 변환 헤더 (`132L`) | BCC 스타일 `TRACEPOINT_PROBE`, `BPF_LRU_HASH`, `BPF_RINGBUF_OUTPUT` 매크로를 Rocky 9.8 `vmlinux.h` 기반 `trace_event_raw_*` 및 BTF 맵 선언으로 매핑 | `#ifdef KRAY_BPF_CORE` 빌드 | 표준 libbpf CO-RE BPF ELF 섹션 |
| [`mock_bpf_runtime.h`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/mock_bpf_runtime.h) | 유저공간 BPF 에뮬레이션 런타임 (`535L`) | BPF 맵/PerCPU 배열/링버퍼, 가상 시계(`g_sim_clock_ns`), 컨텍스트(`pid_tgid`/`cpu_id`), 링버퍼 포화 장애 주입을 유저공간 C로 에뮬레이트 | `#define KRAY_USER_SIM 1` 빌드 | macOS/Linux 유저공간에서 실행 가능한 BPF 훅 API |
| [`kernel_sim_harness.c`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/kernel_sim_harness.c) | 네이티브 C 시뮬레이션 공유 라이브러리 하네스 (`1,118L`) | `tracer_kernel.c`를 `KRAY_USER_SIM`으로 품고 Python `ctypes`용 `sim_*` API 25종(`sim_reset_all`, `sim_run_full_wire_to_code_pipeline`, `sim_tcp_v4_ingress_pipeline`, `sim_uprobe_call`, `sim_ipv6_tcp_pipeline`, `sim_unix_stream_pipeline`, `sim_udp_unconnected_pipeline` 등)을 export | `make sim-lib` 빌드, Python `ctypes` 호출 | `libtracer_kernel_sim.{dylib,so}` 공유 라이브러리, 시뮬레이션 `kray_event_t` 스트림 |

#### B. 프로덕션 C 데몬 (`tracer_daemon.c` · `daemon/`) 및 C++ 목업 타겟

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`tracer_daemon.c`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/tracer_daemon.c) | 프로덕션 C eBPF 데몬 진입점 (`610L`) | `getopt_long`으로 `-p`/`-t`/`-L`/`-i`/`-b`/`-s`/`-o`/`-m`/`-d`/`-c`/`-j`/`-v`/`-V`/`-h` 파싱→사전 점검→`tracer_kernel.skel.h` 로드(선택 계층 `-L` 시 불필요 훅 autoload 차단)→XDP/Uprobe(심볼·`.eh_frame` RET 오프셋) 부착→링버퍼 폴링+스위퍼 루프→종료 시 안전 탈착 및 `[VERDICT]` 병목 진단 요약 출력 | CLI 옵션, 커널 링버퍼 `kray_event_t`, 시그널(`SIGINT`/`SIGTERM`/`SIGHUP`) | `stdout` 텔레메트리(ANSI 컬러 또는 `-j` 순수 JSON Lines), `stderr` 배너·진단·`[VERDICT]` 요약, `<sysexits.h>` exit code(`0`/`64`/`69`/`71`/`77`) |
| [`daemon/daemon_types.h`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/daemon/daemon_types.h) | 데몬 상태·설정·시그널 헤더 (`106L`) | `struct daemon_cfg`, 전역 설정·원자 시퀀스/드롭 카운터, 시그널 핸들러(`sig_handler`) 선언 | `tracer_daemon.c` 포함 | 공유 런타임 상태 구조체 |
| [`daemon/daemon_preflight.h`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/daemon/daemon_preflight.h) | 사전 점검 & ELF/DWARF `.eh_frame` 해석 헤더 (`876L`) | `has_ebpf_capabilities()`, Cgroups v2 `memory.max`/`memory.current` 헤드룸(`<64MB`) 가드, `/sys/kernel/btf/vmlinux` 및 `bpffs` 점검, `.symtab`/`.dynsym` 심볼 오프셋 해석(`resolve_elf_symbol_offset`), ARM64 C++ 예외 unwind-safe Uprobe용 `.eh_frame` FDE 파싱 및 함수 `RET` 오프셋 수집(`collect_elf_func_ret_offsets`) | `/proc`, `/sys/kernel/btf`, `/sys/fs/cgroup`, 타겟 ELF 바이너리/`.so` | 사전 점검 에러 코드(`0`/`-EPERM`/`-ENOENT`), 심볼·RET 파일 오프셋 배열 |
| [`daemon/daemon_sweeper.h`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/daemon/daemon_sweeper.h) | 고아 XDP·유휴 플로우 정리 헤더 (`62L`) | `flush_orphan_xdp(ifindex)`로 `SIGKILL` 잔존 XDP 링크 선제 청소, `sweep_stale_flows(fd, max_age_ns)`로 30초 TTL 초과 미종료 플로우 맵 엔트리 청소 | 인터페이스 인덱스, `ingress_flow_map` fd, `max_age_ns` | XDP 탈착, 오래된 BPF 맵 키 삭제 |
| [`daemon/daemon_formatter.h`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/daemon/daemon_formatter.h) | 링버퍼 이벤트 포매터·병목 판정기 (`466L`) | ARM64 약한 메모리 순서 배리어 적용, `req_meta_map`/`flow_meta_map`/`ipv6_addr_map` 역조회, 최소 지연 필터(`-m`), ANSI 컬러 또는 순수 JSON Lines 출력(`handle_event`), 종료 시 7계층 집계표 및 1순위 병목 `[VERDICT]` 출력(`print_production_diagnostic_summary`) | 링버퍼 `kray_event_t` 콜백, BPF 메타 맵 fd | `stdout` 이벤트 스트림, `stderr` `[VERDICT]` 요약표 |
| [`mock_server.cpp`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/mock_server.cpp) | 테스트용 멀티스레드 C++17 TCP/HTTP 서버 (`420L`) | I/O 스레드(`recv`→`parse_http_request`→`dlopen("libcrypto_mock.so")` `validate_auth_header`) → `std::condition_variable` 핸드오프 → 워커 스레드(`execute_storage_query`: 기본 18ms 병목 vs `--fast-storage` 1.2ms) → `format_http_response`→`send` 시뮬레이션 | CLI 플래그(`--port`, `--fast-storage` 등), TCP/HTTP 클라이언트 요청, `libcrypto_mock.so` | HTTP 응답, `mock_server` 바이너리(eBPF L2~L7 실증 타겟) |
| [`libcrypto_mock.cpp`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/libcrypto_mock.cpp) | Strip 대상 공유 라이브러리 타겟 (`34L`) | `verify_request_token()` → static `noinline` `verify_hmac_signature_internal()`(8,192 라운드 해시 연산) 구현. `strip -x` 후 Tier-3 `.dynsym`/오프셋 심볼화 검증 타겟 | `mock_server`에서 `dlopen`/`dlsym` 호출 | `libcrypto_mock.so` (토큰 검증 `0`/`1`) |

#### C. 파이썬 컨트롤 플레인(`krayctl` · `kray/`), 프로토콜 파서, 통합 에이전트

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`krayctl`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/krayctl) | 휴먼 오퍼레이터 Pure Python 3 CLI (`101L`, `Zero-.sh`) | 심링크 실제 경로 해소 후 15개 서브커맨드(`status`, `verify`, `test`, `sync`, `build`, `selftest`, `trace`, `proto`/`frame`, `chaos`, `dashboard`, `inspect`, `claims`, `run-all`, `install`, `uninstall`, `help`, `version`)를 `kray/*` 모듈로 디스패치 | CLI 인자, env(`KRAY_HOST`/`VM_HOST`, `KRAY_DIR`/`VM_DIR`, `NO_COLOR`) | 하위 커맨드 stdout/stderr, `<sysexits.h>` exit code |
| [`kray/__init__.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/kray/__init__.py) | `kray` 패키지 공용 상수 (`33L`) | `VERSION("2.0.0")`, 기본 타겟(`ebpf-vm`), `<sysexits.h>` 상수(`EX_OK`~`EX_NOPERM`), TTY·`NO_COLOR` 감지 ANSI 컬러 상수 정의 | 환경변수, `sys.stdout.isatty()` | 패키지 공용 상수 |
| [`kray/catalog_100.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/kray/catalog_100.py) | 100개 단일-VM 실습·장애 시나리오 카탈로그 (`953L`, untracked) | 핵심 아키텍처 검증(1~5), 실무 활용 랩(6~11), 프로덕션 장애 20선(12~31, `inc1..20`), L2~L7·프로토콜·FinOps·보안·카오스 딥다이브(32~100)를 `SCENARIOS_100` 선언 리스트로 정의 | `verify_scenarios.py`·`remote_target.py` import | 시나리오 메타·실행 인자·기대 출력 패턴 |
| [`kray/help_docs.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/kray/help_docs.py) | 매뉴얼·도움말·네이티브 힌트 모듈 (`254L`) | `usage()`, 서브커맨드별 `help_*()`, `cmd_version()`, `cmd_inspect()`(`bpftool`/`ss`/`ip`/`curl` 명령어 모음) 출력 | `krayctl help [sub]`, `krayctl inspect` | stdout/stderr 매뉴얼 및 치트시트, exit `0` |
| [`kray/host_ops.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/kray/host_ops.py) | 호스트 측 원격 동기화·오케스트레이션 (`404L`) | `shell=False` 직접 `execve`로 `rsync` 동기화(`_sync_workspace`) 및 `ssh ebpf-vm python3 kray/remote_target.py ...` 호출(`cmd_status`, `cmd_build`, `cmd_selftest`, `cmd_trace`, `cmd_proto`, `cmd_chaos`, `cmd_dashboard`, `cmd_claims`, `cmd_run_all`, `cmd_test`, `cmd_install`, `cmd_uninstall`) | CLI 서브커맨드 인자, 로컬 워크스페이스 | 원격 동기화, VM 실행 결과 스트리밍, `~/.local/bin/krayctl` 설치/제거, exit code |
| [`kray/remote_target.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/kray/remote_target.py) | Rocky 9.8 VM 내부 네이티브 실행 엔진 (`875L`) | 구 셸 스크립트(`vmtest.sh`, `verify_all_claims.sh`, `test_harness.sh`)를 완전 대체. VFS(`/sys/kernel/btf`, `/proc/mounts`, cgroup) 상태 진단, `make` 빌드, `test_progs` 실행, `mock_server`+`tracer_daemon`+`curl` 라이브 트레이스, 6대 실증·SIGKILL 복구·JSON 순수도·심볼해석·배치 시나리오(`1..100`) 검증 수행 | 액션 인자(`status`, `build`, `selftest`, `trace`, `claims`, `verify-batch` 등) | 리눅스 커널/데몬 실행 결과, 검증 로그, exit code |
| [`kray/verify_scenarios.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/kray/verify_scenarios.py) | `krayctl verify` 시나리오 실행기 (`188L`) | ID/별칭(`ingress`, `inc1`, `all`, `1..100` 범위)으로 `SCENARIOS_100` 조회, 메커니즘 상세 안내 출력 또는 `--live` 시 타겟 VM 실시간 실행·기대 문자열 검증 | `krayctl verify [list\|ID\|alias\|range] [--live]` | 시나리오 가이드 또는 라이브 검증 PASS/FAIL |
| [`kray_proto_dissector.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/kray_proto_dissector.py) | 22종 프로토콜 비트 단위 파서 (`1,931L`) | Ethernet 802.3, VLAN/QinQ, IPv4/IPv6, TCP/UDP, ICMP, ARP, AF_UNIX, Wi-Fi 802.11, Bluetooth, HTTP/1.1, HTTP/2/gRPC, TLS 1.2/1.3, WebSocket, DNS, Redis, MySQL, PostgreSQL, Kafka, MQTT, SSH, NTP, NFS, SMB, FTP, iSCSI, Memcached 자동 판별(`detect_protocol`), 비트 분해(`dissect_frame`), hexdump 및 242종 퍼징 방어 셀프테스트 제공 | 원시 바이트(`bytes`), 포트/프로토콜 힌트 또는 CLI(`ports`/`ieee`/`inspect`/`test`) | `DissectedFrame` 객체 또는 터미널 비트 분석·검증 결과 |
| [`tracer_agent.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/tracer_agent.py) | 통합 유저공간 분석·시각화·MCP/REST 게이트웨이 (`3,998L`) | `KrayEvent` `ctypes` 디코딩, `RequestCorrelator` 7계층 상관분석, `BinarySymbolicator` 3티어 심볼화(DWARF/ELF/`objdump`), `libtracer_kernel_sim` C 하네스 연동, Graphviz `.dot`/`.svg` 생성, 인터랙티브 HTML 대시보드 렌더링, Mermaid/FlameGraph 포맷 출력, `--compare` 전후 비교, 대화형 TUI, `MCPGatewayServer`(stdin/stdout JSON-RPC), 배경 REST/Web 서버(`ThreadingHTTPServer`) 통합 제공 | CLI(`--mode live\|simulate`, `--ui none\|web\|tui`, `--serve none\|mcp\|rest`, `--net-layer`, `--proto`, `--discover-ports`, `--compare`, `--binary`, `--lib`, `--port`, `--out`, `--ai-report`, `--html-out` 등) | `ai_diagnosis*.json`, `trace_*.dot`/`.svg`, `trace_dashboard.html`, 7계층 매트릭스 stdout, REST HTTP(`127.0.0.1:8090`), MCP JSON-RPC 응답 |

#### D. 빌드 · 컨테이너 · 테스트 스위트 · 산출물 · `references/`

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`Makefile`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/Makefile) | 통합 빌드·테스트·설치 하네스 (`129L`) | OS(`Darwin`/`Linux`) 자동 분기로 `bpf`, `skeleton`, `tracer_daemon`, `test_progs`, `mock-binaries`, `sim-lib`, `test`, `vmtest*`, `install`/`uninstall`, `clean` 타겟 제공 | `make <target>`, `ARCH`, `VM_HOST`, `VM_DIR` | `*.bpf.o`, `*.skel.h`, `mock_server`, `libcrypto_mock.so`, `libtracer_kernel_sim.{dylib,so}`, Linux 바이너리 |
| [`Dockerfile`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/Dockerfile) | Rocky Linux 9 컨테이너 이미지 정의 (`25L`) | `clang`, `llvm`, `gcc-c++`, `libelf-devel`, `graphviz`, `iproute`, `pytest`, `pyelftools` 설치 후 포트 `8080`/`8090` 노출 *(주의: `CMD ["/workspace/test_harness.sh"]`는 Zero-`.sh` 이전의 구 스크립트 참조)* | `docker build` | Rocky 9 테스트 컨테이너 이미지 |
| [`README.md`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/README.md) | 10-Book 통합 마스터 명세서 (`11,137L`) | Book I(개요·5대 검증·7계층·산업 비교), Book II(UTM/Rocky 9.8 VM 가이드), Book III(`ARCHITECTURE.md`), Book IV(`LICENSING.md`), Book V(`UNIFIED_TECHNICAL_SPECIFICATION.md` 105개 CLI 카탈로그), Book VI(CLI 표준), Book VII(프로덕션 장애 부검·ARM64), Book VIII(8대 실패모드 하드닝), **Book IX(구 `PROMPT_SPEC.md` 전문)**, Book X(33개 검증 보고서) 단일 파일 통합 | 문서 참조 | 프로젝트 전체 설계·명세·증거 마스터북 |
| [`test_progs.c`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/test_progs.c) | 리눅스 업스트림 스타일 네이티브 C BPF 셀프테스트 (`376L`, **7테스트**) | `progs/tracer_l{2..7}_*.skel.h` 6종과 통합 `tracer_kernel.skel.h`를 실제 커널에 open·load·verify·attach 검증(`test_l2_xdp`~`test_unified_composite`) | Linux VM에서 `sudo ./test_progs [filter]` | 7/7 스켈레톤 PASS/FAIL 리포트, exit code |
| [`test_verification_suite.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/test_verification_suite.py) | 24-스위트 마스터 통합·아키텍처 검증기 (`2,414L`, **24테스트**) | `libtracer_kernel_sim` `ctypes` 호출과 `tracer_agent.py` 파이프라인으로 TEST-01~24 및 45개 사전 설계 감사 불변식 검증 | `python3 test_verification_suite.py -v` 또는 `pytest` | 24개 테스트 PASS/FAIL 및 exit code |
| [`test_all_command_scenarios.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/test_all_command_scenarios.py) | 110개 CLI 명령어 시나리오 전수 검증 (`675L`, **59개 테스트 메서드**) | 호스트·타겟 VM에서 `krayctl` 전 서브커맨드, 플래그, 에러 코드, stdout/stderr 분리 불변식, 멱등성·복구·문서 정합성 검증 | `python3 test_all_command_scenarios.py` | 59개 메서드(110시나리오) 검증 결과 |
| [`test_cli_standards.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/test_cli_standards.py) | TLPI/POSIX/`<sysexits.h>` CLI 규격 검증 (`159L`, **9테스트**) | `tracer_daemon`·`krayctl`의 옵션 에러(`EX_USAGE=64`), 권한 에러(`EX_NOPERM=77`), 스트림 분리 준수 여부 검증 | `python3 test_cli_standards.py` | 9개 CLI 표준 검증 결과 |
| [`test_failure_conditions.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/test_failure_conditions.py) | 8대 장애 모드(`FAIL-01`~`08`) 방어 검증 (`687L`, **8테스트**) | 권한/BTF 차단, 링버퍼 포화 드롭, TIME_WAIT 포트 재사용, 고아 플로우 TTL 청소, 22종 프로토콜 퍼징, strip/ASLR 드리프트, 핸드오프 링 랩어라운드, IP 단편화 검증 | `python3 test_failure_conditions.py` | 장애 모드별 PASS/FAIL 및 리포트 |
| [`test_live_packets.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/test_live_packets.py) | 실제 로컬 소켓 패킷 송수신·파싱 검증 (`806L`, **23테스트**) | `EphemeralServer`를 띄워 실제 TCP/UDP/UNIX/HTTP/DB 와이어 패킷을 주고받고 `kray_proto_dissector`·`tracer_agent` 일치 검증 | `python3 test_live_packets.py` | 23개 실패킷 테스트 결과 |
| `ai_diagnosis*.json` (5), `trace_*.{dot,svg}` (10), [`trace_dashboard.html`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/trace_dashboard.html) (1) | 5개 시나리오(`default`, `baseline`, `overflow`, `patched`, `zoom`) 트레이스 산출물 (`16`파일) | `tracer_agent.py`가 생성한 진단 JSON, Graphviz 토폴로지 DOT/SVG, 인터랙티브 HTML 대시보드 스냅샷 | `tracer_agent.py` 실행 | 브라우저/CLI 시각화 및 `--compare` 비교 입력 |
| [`references/`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/references) ([`README.md`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/references/README.md) + 6대 커스텀 필라 20 MD·3 JSONL + 실측 JSON 1 + 외부 참조 10종·PDF 1) | 커널·ABI·프로토콜·감사·세션 원자료 아카이브 | 자체 작성 6대 필라: `specifications/`(3 MD), `kernel_architecture/`(5 MD), `ebpf_internals/`(3 MD), `runtime_abi/`(3 MD), `audit_and_verification/`(2 MD), `experiment_archives/`(4 MD + `raw_transcripts/` 3 JSONL) + `failure_conditions_20_iterations_report.json` + 외부 참조 10종(Rocky 9.8 커널 소스 `101,890`파일, `ebpf-docs-master` `1,292`파일, `bcc-libbpf-tools` `223`파일, `xdp-tutorial` `113`파일 등) | 설계 근거 조사, `Makefile` BTF 헤더(`rocky9.8-kernel-.../btf-and-headers`) | Verifier·CO-RE·ABI 불변식 근거 및 `vmlinux.h` 제공 |

### 4.4 연결된 CLI · 심볼릭 링크 및 특이사항

- **CLI 링크**: `~/githubs/bin/krayctl` → `../dev-tools/ebpf-wire-to-code-tracer/krayctl`.
- **루트 심링크**: `~/githubs/ebpf-wire-to-code-tracer` → `dev-tools/ebpf-wire-to-code-tracer`.
- **특이사항**:
  1. **워킹트리 대량 미커밋 상태(41건)**: 2026-11-04 커밋 이후 대규모 기능 보강(100개 시나리오 `kray/catalog_100.py`, 64-슬롯 핸드오프 링, ARM64 `.eh_frame` unwind-safe Uprobe, 6대 커스텀 `references/` 문서)이 로컬 워킹트리에 누적되어 있습니다. 이로 인해 `README.md`("46개 훅")·`tracer_kernel.c` 주석("47개 훅")과 실제 `progs/*.bpf.c`의 현재 훅 수(**54개**) 사이에 차이가 있습니다.
  2. **독립 `PROMPT_SPEC.md` 미존재**: 초기 프롬프트 명세서는 별도 파일 대신 [`README.md`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/README.md)의 **Book IX**로 완전 통합되어 있습니다.
  3. **`Dockerfile` 구 진입점 잔존**: 본체는 Zero-`.sh`(`kray/remote_target.py`)로 전환되었으나 `Dockerfile` 21·25번 줄은 삭제된 `/workspace/test_harness.sh`를 여전히 참조하고 있습니다.

---

## 5. `omnivim` — 크로스 IDE 단축키 SSOT · Practical Vim 144개 실습 툴킷 · AI/MCP 브리지

### 5.1 개요

- **경로**: [`~/githubs/dev-tools/omnivim`](file:///Users/coralstay/githubs/dev-tools/omnivim)
- **Git**: `main` · 원격 `git@github.com:coralstay/omnivim.git` · 최신 커밋 `521d6c7` (`2026-11-17`, `Merge pull request #2 from coralstay/task/SH-41`) · 워킹트리 dirty 1건(`M practice/ch01_the_vim_way/tip01_meet_the_dot_command/practice.js`)
- **목적**: JetBrains 전 제품군(IdeaVim + Unified Master Keymap), VS Code(VSCodeVim), CLI Vim, Neovim 간 `<Space>` 니모닉 리더키 단축키를 단일 SSOT(`configs/`)로 일원화하고, 《Practical Vim, Second Edition》 123개 팁 + 모던 플러그인 11개 + 크로스 IDE 실무 훈련 10개(**총 22개 챕터, 144개 자가완비형 실습 드릴**) 및 3계층 AI 에이전트 인터페이스(CLI · Anthropic MCP stdio 서버 · macOS Computer Use AppleScript 브리지)를 제공합니다.

### 5.2 전체 디렉터리 트리 (최하단 말단 파일 기준)

```text
omnivim/
├── .github/
│   └── workflows/
│       └── ci.yml                          # macOS CI: 구문검사->install->verify_all->144팁 자동풀이->audit_all
├── .opensource/
│   ├── ideavim -> ~/githubs/opensource/in-use/ideavim/2.21.0
│   ├── neovim  -> ~/githubs/opensource/in-use/neovim/v0.12.5
│   └── vim     -> ~/githubs/opensource/in-use/vim/v9.2.1000
├── .gitignore                              # OS/Vim/IDE 캐시 + 저작권 제외(/official_sources/, /scripts/data/all_tips.py, tip119~121)
├── .mailmap                                # git 작성자 정규화(비어 있음)
├── .source-header.json                     # official_sources/**, practice/**, scripts/data/** 제외 규칙
├── .tool-versions                          # python 3.12.13 + @oss core: neovim, vim, ideavim
├── LICENSE                                 # GNU AGPL-3.0-only 전문
├── AGENTS.md                               # AI 페어 프로그래밍 지침 및 사용법 응답 트리거 (58L)
├── AI_AGENT_INTERFACE.md                   # CLI·MCP·Computer Use 3계층 AI 연동 명세서 (210L)
├── GEMINI.md                               # Gemini CLI용 진입 안내 문서 (20L)
├── JETBRAINS_VIM_KEYMAP_PRACTICE.md        # JetBrains & Vim 10대 실무 집중 훈련 교본
├── PRACTICAL_VIM_MAP.md                    # 크로스 에디터 단축키 명세 + 144팁 전체 색인 (269L)
├── PRACTICE_GUIDE.md                       # 5단계 폐쇄 루프 실습 가이드 (257L)
├── PROJECT_STRUCTURE.md                    # 아키텍처·디렉터리 설계 명세서 (191L)
├── README.md                               # 홈·22장 현황표·단축키 매트릭스·저작권 안내 (210L)
├── install.sh                              # 6단계 크로스 IDE 설정 일괄 백업·배포·스캐폴딩 마스터 설치기 (188L)
├── verify_all.sh                           # 배포 설정·Vim 구문·144팁 구축 요약 검증기 (129L)
├── nvim.log                                # (gitignore) 0바이트 빈 로그 파일
│
├── bin/                                    # 전역 $PATH 심링크용 얇은 Bash 래퍼 (5개, 각 14L)
│   ├── omnivim                             # -> exec python3 scripts/omnivim_ai.py "$@"
│   ├── omnivim-ai                          # -> exec python3 scripts/omnivim_ai.py "$@"
│   ├── practice                            # -> exec bash scripts/practice.sh "$@"
│   ├── check                               # -> exec bash scripts/check.sh "$@"
│   └── reset                               # -> exec bash scripts/reset.sh "$@"
│
├── configs/                                # 크로스 IDE 설정 SSOT (6개 하위 폴더, 8개 파일)
│   ├── ideavim/
│   │   └── .ideavimrc                      # JetBrains IdeaVim 공통 설정·12플러그인·sethandler (153L)
│   ├── jetbrains/
│   │   ├── Unified-Master-Keymap.xml       # JetBrains 전 제품군 통합 키맵 XML (77L)
│   │   └── keymap.xml                      # 활성 키맵을 'Unified Master Keymap'으로 지정 (5L)
│   ├── nvim/
│   │   └── keymaps.lua                     # Neovim VeryLazy 통합 키맵 및 LSP/진단 매핑 (79L)
│   ├── practical_vim/
│   │   └── vimrc_practical.vim             # 모든 Vim 계열이 공통 source하는 코어 설정 (112L)
│   ├── vim/
│   │   └── .vimrc                          # CLI Vim 설정(vimrc_practical 로드 + vim-plug 14플러그인) (59L)
│   └── vscode/
│       ├── keybindings.json                # VS Code JetBrains 패리티 키바인딩 (134L)
│       └── settings.json                   # VSCodeVim 리더키·handleKeys·NonRecursive 매핑 (122L)
│
├── scripts/                                # 자동화 툴체인·런처·채점·AI/MCP/GUI 브리지 (11개 파일)
│   ├── data/
│   │   └── all_tips.py                     # (gitignore, 로컬 보유) 144개 팁 선언적 메타데이터 SSOT (154L)
│   ├── audit_all.py                        # 9개 영역 81+ 항목 전수 무결성 감사 스위트 (535L)
│   ├── check.sh                            # practice.* vs expected_* diff -u 0.1초 자동 채점기 (107L)
│   ├── computer_use.py                     # AppleScript 기반 macOS GUI 단축키 주입 브리지 (176L)
│   ├── generate_practice.py                # all_tips.py 기반 144개 팁 멱등 스캐폴드 생성/검증기 (152L)
│   ├── headless_plugin_shims.lua           # 헤드리스 Neovim 채점용 7종 플러그인(surround/commentary/exchange 등) Lua 대역 (179L)
│   ├── interactive_menu.py                 # fzf + bat/cat 실시간 미리보기 TUI 검색 런처 (147L)
│   ├── mcp_server.py                       # Anthropic MCP(JSON-RPC 2.0 over stdio) 6개 도구 서버 (303L)
│   ├── omnivim_ai.py                       # 헤드리스 Neovim 자율 제어 코어(OmniVimAI) 및 JSON CLI (449L)
│   ├── practice.sh                         # 팁 번호/이름 해소 및 6종 에디터 오픈 런처 (177L)
│   └── reset.sh                            # .original_* 백업 기반 단일/--all 원본 복원기 (103L)
│
├── official_sources/                       # (gitignore, 로컬 보유) 원서 공식 예제 코드 아카이브 (137파일)
│   └── code/                               # essential.vim + 21개 주제별 하위 폴더(auto_complete..visual_mode)
│
└── practice/                               # 22개 챕터, 144개 팁 디렉터리, 총 576개 자가완비형 드릴 파일
    ├── ch01_the_vim_way/                   # Tip 001~006 (6팁, 24파일)
    │   ├── tip01_meet_the_dot_command/     # [표준 4-파일 말단 샘플]
    │   │   ├── README.md                   #   출처·개념·미션·권장 키스트로크 안내
    │   │   ├── practice.js                 #   학습자 편집 대상 파일 (현재 워킹트리 M 상태)
    │   │   ├── expected_practice.js        #   채점 기준 정답 파일
    │   │   └── .original_practice.js       #   reset 복원용 숨김 원본 백업
    │   └── tip02..tip06/                   #   (동일 4-파일 구조)
    ├── ch02_normal_mode/ ... ch20_spell_checker/   # Practical Vim 원서 1~20장 (Tip 007~123, 117팁, 468파일)
    ├── ch21_essential_plugins/             # 모던 필수 플러그인 11선 (Tip 124~134, 11팁, 44파일)
    └── ch22_ide_keymap_drills/             # 크로스 IDE 실전 훈련 10선 (Tip 135~144, 10팁, 40파일)
```

### 5.3 그룹별 디렉터리 · 말단 파일 역할 / 동작 / 입출력 표

#### A. 루트 설치/검증/CI/문서 및 `bin/` 래퍼

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`install.sh`](file:///Users/coralstay/githubs/dev-tools/omnivim/install.sh) | 크로스 IDE 마스터 설치·배포기 (`188L`) | 기존 설정을 `~/.vim_ide_backups/<타임스탬프>/`에 자동 백업 후 ① `~/practical-vim/vimrc_practical.vim` ② `~/.ideavimrc` ③ 감지된 모든 JetBrains IDE 프로필(`CLion*`, `IntelliJ*`, `PyCharm*` 등 14패턴)의 `Unified-Master-Keymap.xml`+`keymap.xml` ④ VS Code `settings.json`/`keybindings.json`+`vscodevim.vim` 확장 ⑤ `~/.vimrc`+`~/.config/nvim/lua/config/keymaps.lua` 배포 → 실행 권한 부여 → `generate_practice.py` 실행 → `verify_all.sh` 호출 | OS(`Darwin`/Linux), `configs/*`, `scripts/data/all_tips.py` | 백업 폴더, 전 IDE 설정 파일 덮어쓰기, `practice/` 스캐폴딩, 검증 리포트 |
| [`verify_all.sh`](file:///Users/coralstay/githubs/dev-tools/omnivim/verify_all.sh) | 배포 환경 7대 항목 요약 검증기 (`129L`) | `vimrc_practical.vim`, `.ideavimrc`, JetBrains 키맵, VS Code 설정 2종, `vim -u ~/.vimrc -e -s -c 'q'` 구문 검사, Neovim `keymaps.lua`, `practice/` 팁 디렉터리 수(`>=144`) 점검 | 홈/시스템 IDE 설정 경로, `practice/` | 항목별 `[PASS]`/`[FAIL]` 요약 리포트 |
| [`.github/workflows/ci.yml`](file:///Users/coralstay/githubs/dev-tools/omnivim/.github/workflows/ci.yml) | macOS GitHub Actions CI (`90L`) | `neovim` 설치→`bash -n` 구문 검사→`install.sh`→`verify_all.sh`→`OmniVimAI().solve_tip(1..144)` 전수 자동 풀이 감사→`scripts/audit_all.py` 실행 | `main` push / PR | 144/144 자동 풀이 및 시스템 감사 CI 결과 |
| [`bin/omnivim`](file:///Users/coralstay/githubs/dev-tools/omnivim/bin/omnivim), [`bin/omnivim-ai`](file:///Users/coralstay/githubs/dev-tools/omnivim/bin/omnivim-ai) | AI 에이전트 메인 CLI 래퍼 (각 `14L`) | 심링크를 끝까지 추적해 `PROJECT_ROOT`를 계산한 뒤 `exec python3 "$PROJECT_ROOT/scripts/omnivim_ai.py" "$@"` 실행 | `omnivim_ai.py` CLI 인자 전부 전달 | `omnivim_ai.py` 출력 및 exit code |
| [`bin/practice`](file:///Users/coralstay/githubs/dev-tools/omnivim/bin/practice), [`bin/check`](file:///Users/coralstay/githubs/dev-tools/omnivim/bin/check), [`bin/reset`](file:///Users/coralstay/githubs/dev-tools/omnivim/bin/reset) | 실습 런처·채점·복원 래퍼 (각 `14L`) | 심링크 해소 후 각각 `scripts/practice.sh`, `scripts/check.sh`, `scripts/reset.sh`로 `exec bash` 위임 | 팁 번호/이름/옵션(`-i`, `--nvim`, `--all` 등) | 위임 스크립트 출력 및 exit code |
| [`README.md`](file:///Users/coralstay/githubs/dev-tools/omnivim/README.md), [`PROJECT_STRUCTURE.md`](file:///Users/coralstay/githubs/dev-tools/omnivim/PROJECT_STRUCTURE.md), [`PRACTICE_GUIDE.md`](file:///Users/coralstay/githubs/dev-tools/omnivim/PRACTICE_GUIDE.md), [`PRACTICAL_VIM_MAP.md`](file:///Users/coralstay/githubs/dev-tools/omnivim/PRACTICAL_VIM_MAP.md), [`JETBRAINS_VIM_KEYMAP_PRACTICE.md`](file:///Users/coralstay/githubs/dev-tools/omnivim/JETBRAINS_VIM_KEYMAP_PRACTICE.md), [`AI_AGENT_INTERFACE.md`](file:///Users/coralstay/githubs/dev-tools/omnivim/AI_AGENT_INTERFACE.md), [`AGENTS.md`](file:///Users/coralstay/githubs/dev-tools/omnivim/AGENTS.md), [`GEMINI.md`](file:///Users/coralstay/githubs/dev-tools/omnivim/GEMINI.md) | 8종 사용자·아키텍처·색인·AI 에이전트 문서 | 22장 커리큘럼, `<Space>` 니모닉 단축키 매트릭스, 5단계 폐쇄 루프 가이드, 144팁 한국어 요약 색인, 10대 실무 훈련, CLI·MCP·Computer Use 스펙, AI 에이전트 지침 제공 | 사람·AI 에이전트 참조 | 학습/운영/에이전트 연동 문서 |
| [`.tool-versions`](file:///Users/coralstay/githubs/dev-tools/omnivim/.tool-versions) / [`.source-header.json`](file:///Users/coralstay/githubs/dev-tools/omnivim/.source-header.json) / [`.gitignore`](file:///Users/coralstay/githubs/dev-tools/omnivim/.gitignore) / [`.mailmap`](file:///Users/coralstay/githubs/dev-tools/omnivim/.mailmap) / [`LICENSE`](file:///Users/coralstay/githubs/dev-tools/omnivim/LICENSE) / `nvim.log` | 메타 설정·저작권 제외 규칙·라이선스 | `python 3.12.13` + `@oss neovim/vim/ideavim`, 원서 저작권 파일(`official_sources/`, `all_tips.py`, `tip119~121`) git 제외, `source-header` 범위 지정, AGPL-3.0-only, 0B `nvim.log` | 각 도구 로드 | 저장소 위생·라이선스·`.opensource/` 링크 관리 |

#### B. `configs/` 크로스 IDE 설정 SSOT (8개 파일 전수)

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`configs/practical_vim/vimrc_practical.vim`](file:///Users/coralstay/githubs/dev-tools/omnivim/configs/practical_vim/vimrc_practical.vim) | 전 Vim 계열 공통 코어 SSOT (`112L`) | UTF-8/클립보드 연동, 2칸 스페이스 인덴트, `incsearch`/`smartcase`, 상대 줄번호, `virtualedit=block`, `<Space>` 리더키, 중앙 고정 검색(`nzz`), Visual 줄 이동(`J`/`K`), 창(`C-h/j/k/l`, `<leader>sv/sh`)·버퍼·마크 매핑 정의 | `~/.ideavimrc`, `~/.vimrc`에서 `source` | `~/practical-vim/vimrc_practical.vim`로 배포되어 공통 키맵 적용 |
| [`configs/ideavim/.ideavimrc`](file:///Users/coralstay/githubs/dev-tools/omnivim/configs/ideavim/.ideavimrc) | JetBrains IdeaVim 공통 설정 (`153L`) | `vimrc_practical.vim` 로드, 12개 에뮬레이션 플러그인(`surround`, `commentary`, `argtextobj`, `textobj-entire`, `replaceWithRegister`, `exchange`, `unimpaired`, `matchit`, `highlightedyank`, `multiple-cursors`, `which-key`, `quickscope`) 활성화, 15개 `sethandler <C-*> a:vim` 충돌 해제 및 `<Space>` 리더키→JetBrains Action ID 바인딩 | JetBrains IDE(CLion/IntelliJ/PyCharm 등) 로드 또는 `:source ~/.ideavimrc` | `~/.ideavimrc`로 배포, 전 JetBrains IDE 동일 Vim 동작 |
| [`configs/jetbrains/Unified-Master-Keymap.xml`](file:///Users/coralstay/githubs/dev-tools/omnivim/configs/jetbrains/Unified-Master-Keymap.xml) | JetBrains 통합 키맵 XML (`77L`) | `Mac OS X 10.5+` 상속, 주석/포맷(`⌘⌥L`)/리네임(`⇧F6`)/인텐션(`⌥Enter`)/정의(`⌘B`/`F12`)/구현/참조/구조/실행·디버그 단축키 표준화 | JetBrains IDE KeymapManager 로드 | `<IDE>/keymaps/Unified-Master-Keymap.xml` 배포 |
| [`configs/jetbrains/keymap.xml`](file:///Users/coralstay/githubs/dev-tools/omnivim/configs/jetbrains/keymap.xml) | JetBrains 활성 키맵 지정자 (`5L`) | `<active_keymap name="Unified Master Keymap" />` 선언 | JetBrains IDE 부팅 시 `options/mac/keymap.xml`(Linux: `options/`) 로드 | 통합 키맵 자동 활성화 |
| [`configs/vim/.vimrc`](file:///Users/coralstay/githubs/dev-tools/omnivim/configs/vim/.vimrc) | CLI Vim 설정 (`59L`) | `vimrc_practical.vim` 로드, `~/.vim/autoload/plug.vim` 존재 가드 하에 `vim-plug` 14개 플러그인(`seoul256`, `fzf.vim`, `nerdtree`, `vim-surround`, `vim-commentary`, `vim-repeat`, `vim-unimpaired`, `vim-argtextobj`, `vim-textobj-entire`, `ReplaceWithRegister`, `vim-exchange`, `highlightedyank` 등) 및 `<leader>e`/`f` 탐색 매핑 선언 | CLI `vim` 실행 | `~/.vimrc`로 배포 |
| [`configs/nvim/keymaps.lua`](file:///Users/coralstay/githubs/dev-tools/omnivim/configs/nvim/keymaps.lua) | Neovim 통합 키맵 (`79L`) | `vim.keymap.set`으로 저장/종료, `<Esc>` 하이라이트 해제, 중앙 고정 이동(`nzzzv`), Visual `J`/`K` 줄 이동, 분할/창 이동, `vim.lsp.buf.*`(`<leader>cr`/`ca`, `K`/`gh`, `gd`/`gD`/`gi`/`gr`) 및 `vim.diagnostic.goto_{prev,next}`(`[d`/`]d`) 등록 | Neovim `VeryLazy` 이벤트 | `~/.config/nvim/lua/config/keymaps.lua`로 배포 |
| [`configs/vscode/settings.json`](file:///Users/coralstay/githubs/dev-tools/omnivim/configs/vscode/settings.json) | VSCodeVim 설정 (`122L`) | `vim.leader: "<space>"`, `surround`/`commentary`/`easymotion`/`replaceWithRegister`/`highlightedyank` 활성화, `vim.handleKeys` 충돌 해소 및 JetBrains 패리티 `normalModeKeyBindingsNonRecursive` 매핑 선언 | VS Code User 설정 로드 | `Code/User/settings.json`으로 배포 |
| [`configs/vscode/keybindings.json`](file:///Users/coralstay/githubs/dev-tools/omnivim/configs/vscode/keybindings.json) | VS Code 네이티브 키바인딩 (`134L`) | `alt+enter`(quickFix), `cmd+alt+l`(formatDocument), `shift+f6`(rename), `ctrl+alt+o`(organizeImports), `cmd+b`/`f12`(revealDefinition), `alt+f7`(goToReferences) 등 JetBrains 단축키 패리티 구현 | VS Code 키바인딩 엔진 | `Code/User/keybindings.json`으로 배포 |

#### C. `scripts/` 런처 · 채점 · 스캐폴드 · AI/MCP/GUI 브리지 · 감사 (11개 파일 전수)

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`scripts/practice.sh`](file:///Users/coralstay/githubs/dev-tools/omnivim/scripts/practice.sh) | 대화형 실습 런처 (`177L`) | 인자 없음(TTY) 또는 `-i` 시 `interactive_menu.py` 실행, `--list` 시 144팁 목록 출력, 팁 번호/이름/경로 해소(8진수 방지 `10#`) 후 `README.md` 요약 출력 및 지정 에디터(`--vim`/`--nvim`/`--code`/`--idea`/`--clion`/`--pycharm`)로 `practice.*` 오픈 | 팁 번호/이름/경로, 에디터 플래그, `practice/` | 선택한 에디터 프로세스 실행, 미션 요약 stdout |
| [`scripts/check.sh`](file:///Users/coralstay/githubs/dev-tools/omnivim/scripts/check.sh) | 0.1초 자동 채점기 (`107L`) | 팁 디렉터리 해소 후 `diff -u practice.* expected_* > /tmp/vim_diff.txt` 비교로 100% 일치 시 `[PASS]`(exit `0`), 불일치 시 Unified Diff 출력 및 `[FAIL]`(exit `1`) | `<tip_num\|tip_name\|tip_dir>`, `practice.*`, `expected_*` | `/tmp/vim_diff.txt`, 컬러 PASS/FAIL 결과, exit `0`/`1` |
| [`scripts/reset.sh`](file:///Users/coralstay/githubs/dev-tools/omnivim/scripts/reset.sh) | 실습 파일 원본 복원기 (`103L`) | 단일 팁 또는 `--all`에 대해 숨김 백업 `.original_*`를 찾아 접두사를 뗀 `practice.*`에 덮어쓰기 복원 | `<tip_num\|tip_name\|tip_dir>` 또는 `--all`, `.original_*` | `practice.*` 원본 복구, stdout 확인 메시지, exit `0`/`1` |
| [`scripts/interactive_menu.py`](file:///Users/coralstay/githubs/dev-tools/omnivim/scripts/interactive_menu.py) | fzf TUI 퍼지 검색 런처 (`147L`) | `all_tips.py`의 144팁을 탭 구분 행으로 `fzf`에 전달하고 우측 55% 창에서 `bat`/`cat`으로 `README.md` 실시간 미리보기(`fzf` 부재 시 터미널 검색 폴백). 선택 시 `os.execvp`로 `scripts/practice.sh <번호>` 교체 실행 | TTY 키 입력, `all_tips.py`, 에디터 옵션(`--nvim` 등) | 선택된 팁으로 `practice.sh` 실행(비-TTY 시 exit `1`) |
| [`scripts/data/all_tips.py`](file:///Users/coralstay/githubs/dev-tools/omnivim/scripts/data/all_tips.py) | 144개 팁 선언적 메타데이터 SSOT (`154L`, **gitignore/로컬 보유**) | `TIPS` 리스트(144개 딕셔너리: `tip_num`, `chapter_id`, `chapter_title`, `tip_id`, `title`, `book_page`, `concept`, `mission`, `keys`, `practice_file`, `practice_content`, `expected_content`) 정의 | Python import(`generate_practice.py`, `interactive_menu.py`, `omnivim_ai.py`) | 144개 팁 메타·초기 코드·정답·권장 키 데이터 |
| [`scripts/generate_practice.py`](file:///Users/coralstay/githubs/dev-tools/omnivim/scripts/generate_practice.py) | 144팁 멱등 스캐폴드 생성/검증기 (`152L`) | `TIPS`를 순회해 `README.md`·`expected_*`는 항상 동기화하고, `practice.*`·`.original_*`는 미존재 또는 `--force`일 때만 생성(학습자 작업 보호). `--verify`는 읽기 전용 누락 점검 | CLI(`--force`/`-f`, `--verify`/`-v`), `data/all_tips.py` | `practice/chXX/tipYY/` 4종 파일 생성·갱신 또는 누락 리포트, exit `0`/`1` |
| [`scripts/headless_plugin_shims.lua`](file:///Users/coralstay/githubs/dev-tools/omnivim/scripts/headless_plugin_shims.lua) | 헤드리스 Neovim 플러그인 대역 Lua 모듈 (`179L`) | `--clean` 헤드리스 채점 시 외부 플러그인 없이도 팁 124~134가 동작하도록 Hit-Enter 방지(`grepprg=true`), `vim-repeat`(`.` 대역), `vim-surround`(`cs"'`/`ds"`/`ysiw]`), `vim-commentary`(`gcc`), `vim-unimpaired`(`]e`/`[e`), `vim-argtextobj`(`daa`), `replaceWithRegister`(`griw`), `vim-exchange`(`cxiw` 2단계 상태기계) 구현 | `omnivim_ai.py`의 `nvim --headless --clean` Lua 로더 | 헤드리스 Neovim 키맵 등록 및 버퍼 변환 |
| [`scripts/omnivim_ai.py`](file:///Users/coralstay/githubs/dev-tools/omnivim/scripts/omnivim_ai.py) | AI 에이전트 헤드리스 제어 코어 & JSON CLI (`449L`) | `OmniVimAI` 클래스로 `list_tips`, `inspect_tip`, `execute_vim_keys`(`nvim --headless --clean -n` + `headless_plugin_shims.lua` + `nvim_feedkeys` 10초 타임아웃), `check_tip`, `reset_tip`, `solve_tip`(reset→키 주입→채점 멱등 루프) 제공. CLI 8개 서브커맨드(`tips`, `tip`, `exec`, `solve`, `check`, `reset`, `gui`, `keymaps`, 공통 `--json`) 지원 | CLI 서브커맨드·`--json`, `all_tips.py`, 대상 파일, `computer_use.py`(선택 의존) | 사람이 읽는 텍스트 또는 100% JSON 출력, 파일 편집/복구, exit `0`/`1` |
| [`scripts/mcp_server.py`](file:///Users/coralstay/githubs/dev-tools/omnivim/scripts/mcp_server.py) | Anthropic MCP 표준 stdio 서버 (`303L`) | JSON-RPC 2.0(`protocolVersion: 2024-11-05`) over `stdin`/`stdout`(로그는 `stderr` 분리)으로 `initialize`, `tools/list`, `tools/call`, `ping` 처리. 6개 MCP 도구(`omnivim_list_tips`, `omnivim_get_tip`, `omnivim_solve_tip`, `omnivim_apply_vim_keys`, `omnivim_trigger_gui_action`, `omnivim_get_unified_keymap`) 노출 | `stdin` JSON-RPC 요청 라인 | `stdout` JSON-RPC 응답 라인(`-32601`/`-32603` 오류 처리 포함) |
| [`scripts/computer_use.py`](file:///Users/coralstay/githubs/dev-tools/omnivim/scripts/computer_use.py) | macOS GUI 단축키 주입 브리지 (`176L`) | `ACTIONS` 딕셔너리(`focus-editor`, `explorer`, `terminal`, `compile`, `run-test`, `debug`, `format`, `rename` 등)를 AppleScript `osascript` `System Events` 키코드/키스트로크로 변환해 활성 JetBrains IDE 또는 VS Code 창에 주입 | `action` 이름, 선택 `target_app` (macOS Accessibility 권한 필요) | `(bool, msg)` 반환 및 활성 IDE GUI 단축키 실행 |
| [`scripts/audit_all.py`](file:///Users/coralstay/githubs/dev-tools/omnivim/scripts/audit_all.py) | 전수 시스템 무결성 감사 스위트 (`535L`) | `AuditRunner`로 9개 영역(`core_vim`, `ideavim`, `jetbrains_keymaps`, `vscode`, `terminal_vim_nvim`, `practice_tips` 정확히 144개, `scripts_functionality`, `documentation`, `ai_interfaces` MCP initialize 왕복 포함)을 정밀 검증 | `python3 scripts/audit_all.py` | 81+ 항목 `[PASS]`/`[FAIL]`/`[WARN]` 리포트, 실패 시 exit `1` |

#### D. `practice/` 22개 챕터 · 144개 실습 드릴(576파일) 및 `official_sources/` 요약

- **실습 드릴 표준 4-파일 템플릿** (`practice/<chXX_...>/<tipNN_...>/`):
  1. `README.md`: 원서 페이지·챕터·Concept·Mission·Recommended Keys·실습/채점/복원 명령 안내
  2. `practice.<ext>`: 학습자 편집 대상 파일 (확장자 분포: `.txt` 116, `.js` 13, `.css` 4, `.py` 3, `.html` 2, `.csv`/`.java`/`.log`/`.md`/`.sh`/`.ts` 각 1 = 총 144개)
  3. `expected_practice.<ext>`: `check.sh`/`OmniVimAI.check_tip()` 채점 기준 정답 파일 (144개)
  4. `.original_practice.<ext>`: `reset.sh`/`OmniVimAI.reset_tip()` 복원용 숨김 원본 백업 (144개)
- **22개 챕터 · 3개 트랙 전수 인벤토리**:

| 트랙 | 챕터 디렉터리 | 팁 범위 | 팁 수 / 파일 수 | 핵심 주제 |
| :--- | :--- | :---: | :---: | :--- |
| **Track 1: Practical Vim 원서 (ch01~ch20, 123팁)** | `ch01_the_vim_way` | Tip 001 ~ 006 | 6팁 / 24파일 | 마침표(`.`) 공식, DRY, 오퍼레이터-모션 결합 |
| | `ch02_normal_mode` | Tip 007 ~ 012 | 6팁 / 24파일 | Undo 청크, 반복 가능 편집, 숫자 증감(`C-a`/`C-x`) |
| | `ch03_insert_mode` | Tip 013 ~ 019 | 7팁 / 28파일 | `<C-h/w/u>`, `<C-o>` 일회성 노멀, `<C-r>=` 수식 레지스터 |
| | `ch04_visual_mode` | Tip 020 ~ 026 | 7팁 / 28파일 | 영역 재선택(`gv`), 열 블록(`<C-v>`), 멀티라인 수정 |
| | `ch05_cmdline_mode` | Tip 027 ~ 034 | 8팁 / 32파일 | Ex 명령 범위, `:copy`/`:move`, `:normal` 배치 |
| | `ch06_manage_multiple_files` | Tip 035 ~ 039 | 5팁 / 20파일 | 버퍼(`:ls`), 인자 목록(`:args`), 창 분할, 탭 |
| | `ch07_open_files_and_save` | Tip 040 ~ 044 | 5팁 / 20파일 | `:edit %:h`, `:find`, netrw, `sudo tee` 저장 |
| | `ch08_navigate_with_motions` | Tip 045 ~ 053 | 9팁 / 36파일 | `gj`/`gk`, 단어(`w`/`b`/`e`), `f`/`t`, 텍스트 오브젝트 |
| | `ch09_navigate_with_jumps` | Tip 054 ~ 059 | 6팁 / 24파일 | 점프 리스트(`<C-o>`/`<C-i>`), 변경 목록(`g;`), 마크 |
| | `ch10_copy_and_paste` | Tip 060 ~ 064 | 5팁 / 20파일 | 무명/명칭/시스템 레지스터, Visual 덮어쓰기 |
| | `ch11_macros` | Tip 065 ~ 072 | 8팁 / 32파일 | 매크로 녹화(`q`), `@@`, 직렬·병렬 실행, 매크로 편집 |
| | `ch12_matching_patterns` | Tip 073 ~ 077 | 5팁 / 20파일 | Very Magic(`\v`), 대소문자, 단어 경계, 하위 일치 |
| | `ch13_search` | Tip 078 ~ 085 | 8팁 / 32파일 | `*`/`#`, 검색 오프셋, 히스토리, 하이라이트 |
| | `ch14_substitution` | Tip 086 ~ 096 | 11팁 / 44파일 | `:s` 플래그(`/g`, `/c`), 레지스터·수식 연동 치환 |
| | `ch15_global_commands` | Tip 097 ~ 100 | 4팁 / 16파일 | `:global`, `:vglobal` 일괄 삭제·수집 |
| | `ch16_ctags` | Tip 101 ~ 105 | 5팁 / 20파일 | 태그 인덱싱, `<C-]>` 정의 점프, `<C-t>` 스택 복귀 |
| | `ch17_quickfix` | Tip 106 ~ 109 | 4팁 / 16파일 | `:cnext`/`:cprev`, Quickfix·Location 리스트 |
| | `ch18_grep` | Tip 110 ~ 112 | 3팁 / 12파일 | `:vimgrep`, 외부 `rg`/`grep` → Quickfix 파이프라인 |
| | `ch19_autocompletion` | Tip 113 ~ 119 | 7팁 / 28파일 | `<C-n>` 단어, `<C-x><C-l>` 행, 경로·Omni 완성 *(tip119 gitignored)* |
| | `ch20_spell_checker` | Tip 120 ~ 123 | 4팁 / 16파일 | `:setlocal spell`, `]s`, `z=`, `zg` *(tip120~121 gitignored)* |
| **Track 2: 모던 플러그인 (ch21, 11팁)** | `ch21_essential_plugins` | Tip 124 ~ 134 | 11팁 / 44파일 | `surround`, `repeat`, `commentary`, `unimpaired`, `argtextobj`, `entire`, `replaceWithRegister`, `exchange`, `matchit`, `highlightedyank`, `multi-cursor` |
| **Track 3: 크로스 IDE 실전 훈련 (ch22, 10팁)** | `ch22_ide_keymap_drills` | Tip 135 ~ 144 | 10팁 / 40파일 | 탐색기 포커스, 단일 컴파일/진단, 단일 테스트 디버그, 터미널 토글, 심볼 점프, 리팩터링, 창 분할, 플러그인 조합 훈련 |
| **원서 공식 예제 아카이브 (로컬 전용)** | [`official_sources/code/`](file:///Users/coralstay/githubs/dev-tools/omnivim/official_sources/code) | `essential.vim` + 21개 폴더 | 137파일 *(gitignore)* | 《Practical Vim, 2nd Ed.》 출판사 공식 예제 원본(로컬 참조용, 공개 저장소 미포함) |

### 5.4 연결된 CLI 및 특이사항

- **CLI 링크 (5개)**: `~/githubs/bin/{omnivim,omnivim-ai,practice,check,reset}` → `../dev-tools/omnivim/bin/*`.
- **특이사항**:
  1. **저작권 경계 분리 (TASK-16)**: `official_sources/`(137파일), `scripts/data/all_tips.py`, 그리고 원서 예제와 동일한 `tip119`·`tip120`·`tip121`은 `.gitignore`로 공개 Git 이력에서 제외되어 있으나 로컬 디스크에는 완비(`144`팁 `576`파일, git 추적 `561`파일)되어 있습니다. 공개 클론 환경에서도 `interactive_menu.py`·`omnivim_ai.py`는 `all_tips.py` 부재 시 빈 목록으로 안전 저하(graceful degradation)합니다.
  2. **워킹트리 변경 1건**: `practice/ch01_the_vim_way/tip01_meet_the_dot_command/practice.js`가 실습 진행 흔적으로 수정(`M`) 상태입니다.
  3. **`check.sh` 동시성 주의**: 임시 diff 출력 경로가 고정된 `/tmp/vim_diff.txt`이므로 동시 다중 실행 시 덮어쓰기 경합이 발생할 수 있습니다(코드 하단 노트 3에도 명시).
