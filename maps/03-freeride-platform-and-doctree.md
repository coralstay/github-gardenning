# 03. freeride 플랫폼 루트 · doctree 엔진 · 스캐폴딩 트랙 구조 및 파일 역할 맵

- **작성일**: `2026-11-22`
- **상위 인덱스**: [../README.md](../README.md)
- **대상 경로 (Read-Only)**:
  - 마스터 연합 루트: [`~/githubs/freeride`](file:///Users/coralstay/githubs/freeride)
  - 중앙 CLI 엔진: [`~/githubs/freeride/doctree`](file:///Users/coralstay/githubs/freeride/doctree)
  - 전역 CLI 심링크: [`~/githubs/bin/doctree`](file:///Users/coralstay/githubs/bin/doctree)
  - 스캐폴딩 트랙 7종: [`handcrafted-ts`](file:///Users/coralstay/githubs/freeride/handcrafted-ts), [`architecture`](file:///Users/coralstay/githubs/freeride/architecture), [`business`](file:///Users/coralstay/githubs/freeride/business), [`learning`](file:///Users/coralstay/githubs/freeride/learning), [`math`](file:///Users/coralstay/githubs/freeride/math), [`real-estate`](file:///Users/coralstay/githubs/freeride/real-estate), [`research`](file:///Users/coralstay/githubs/freeride/research)
- **조사 원칙**: `~/githubs` 100% 읽기 전용(Read-Only) 전수 실측. 모든 디렉터리와 말단 파일을 최하단까지 확인하고 **역할 · 동작 · 입력(In) · 출력(Out)** 4요소를 근거 기반으로 기록한다.

---

## 1. `freeride` 마스터 연합 루트 구조 및 토폴로지

[`freeride`](file:///Users/coralstay/githubs/freeride) (`F.R.E.E.-R.I.D.E.`: *Federated Repositories for Extracting Every Reference Into Developer-Executed Katas*)는 234권의 원서 PDF 메타데이터를 중앙 CLI([`doctree`](file:///Users/coralstay/githubs/freeride/doctree))로 관리하고, 15개 하위 트랙·도구 컴포넌트를 규격화하는 마스터 연합 루트 저장소(`git@github.com:coralstay/freeride.git`, 브랜치 `main`, 최신 커밋 `a050b9f`)다.

### 1.1 `freeride` 루트 전체 트리 (`tree` 구조)

```text
~/githubs/freeride/
├── .DS_Store                                # macOS Finder 메타데이터 (gitignored)
├── .git/                                    # 마스터 연합 루트 Git 저장소 (origin: coralstay/freeride.git)
├── .gitignore                               # 하위 전체 디렉터리(/*/)·심링크·PDF/EPUB·.opensource/ 차단 규칙
├── .mailmap                                 # Git 작성자 신원 매핑 안내 (2026-11-06 이후 비움)
├── .source-header.json                      # source-header CLI 프론트매터 검사 include/exclude 규칙
├── LICENSE                                  # GNU AGPL-3.0-only 라이선스 전문
├── README.md                                # freeride 마스터 구현 계획서 (Step 0~4, DOT 표준, 파일 사전)
├── layout.yaml                              # 15개 하위 컴포넌트 및 3대 프로필(controller/handcrafted/toolchain) SSOT 명세
│
├── [독립 Git 저장소 — 7개 디렉터리 + 1개 심링크 = 8개]
├── doctree/                                 # [controller] 중앙 대장·동기화·보안감사·OCR/VLM/IR·스캐폴딩 CLI (상세: §2~§5)
├── handcrafted-cpp/                         # [handcrafted] C/C++·Linux·알고리즘 기준 모델 (PDF 20권, .doctree-track.yaml 보유)
├── handcrafted-java/                        # [handcrafted] Java·JVM 생태계 실습 트랙 (PDF 0권)
├── handcrafted-python/                      # [handcrafted] Python·AI·ML·LLM·데이터과학 트랙 (PDF 13권, .doctree-track.yaml 보유)
├── coding-style-refactoring-principles/     # [handcrafted] SW 공학 9대 명저 실습 트랙 (PDF 9권)
├── databases/                               # [handcrafted] DB 18권 SQL·스키마·튜닝 실습 트랙 (PDF 18권)
├── devOps-LifeCycle/                        # [handcrafted] Terraform·AWS 클라우드·보안 실습 트랙 (PDF 19권)
├── dev-toolchain -> ../dev-tools/dev-toolchain  # [toolchain] 독립 SSOT 저장소로 연결된 상대 심볼릭 링크
│
└── [스캐폴딩 트랙 일반 디렉터리 — .git 없음, 7개 (상세: §6)]
    ├── handcrafted-ts/                      # [handcrafted] JS·TS·React·Next.js 스캐폴딩 트랙 (18개 말단 파일, 3개 빈 분류 쌍)
    ├── architecture/                        # [handcrafted] 건축·건설관리 스캐폴딩 트랙 (18개 말단 파일, 2개 빈 분류 쌍)
    ├── business/                            # [handcrafted] 경영·회계·금융·보험 스캐폴딩 트랙 (18개 말단 파일, 5개 빈 분류 쌍)
    ├── learning/                            # [handcrafted] 학습·글쓰기·교양·영어·PM 스캐폴딩 트랙 (18개 말단 파일, 5개 빈 분류 쌍)
    ├── math/                                # [handcrafted] 수학 5대 분야 스캐폴딩 트랙 (18개 말단 파일, 5개 빈 분류 쌍)
    ├── real-estate/                         # [handcrafted] 부동산·감정평가·법 스캐폴딩 트랙 (18개 말단 파일, 3개 빈 분류 쌍)
    └── research/                            # [handcrafted] 논문·심화 리서치 스캐폴딩 트랙 (18개 말단 파일, 0개 하위 분류)
```

### 1.2 `freeride` 루트 개별 파일 및 심링크 역할 · 동작 · 입출력 맵

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`.git/`](file:///Users/coralstay/githubs/freeride/.git) | 루트 Git 메타데이터 저장소 | 루트 문서·명세(`README.md`, `layout.yaml`, `LICENSE`, 설정 파일)의 버전 이력 관리 (`main...origin/main`, 커밋 `a050b9f`) | Git 커밋·풀·푸시 명령 | 루트 저장소 커밋 그래프 및 원격 동기화 상태 |
| [`.gitignore`](file:///Users/coralstay/githubs/freeride/.gitignore) | 루트 Git 추적 차단 규칙서 | `/*/` 패턴과 15개 하위 디렉터리명·`dev-toolchain` 심링크·`.DS_Store`·`*.pdf`·`*.epub`·`.opensource/`를 모두 무시해 하위 독립 저장소가 루트 인덱스에 혼입되지 않게 차단 | Git 워킹 트리 경로 목록 | 루트 저장소가 추적에서 제외할 경로 집합 |
| [`.mailmap`](file:///Users/coralstay/githubs/freeride/.mailmap) | Git 작성자 신원 정규화 파일 | 주석 2줄만 포함한 빈 매핑 파일로, 2026-11-06 새 출발 이후 옛 신원 이력이 없음을 기록하고 백업 위치 안내 | `git log` / `git shortlog` 실행 시 작성자 메타데이터 | 변경 없음(전역 `mailmap.file` 호환 플레이스홀더) |
| [`.source-header.json`](file:///Users/coralstay/githubs/freeride/.source-header.json) | 소스 파일 프론트매터 검사 설정 | `~/githubs/bin/source-header`가 `**` 전체를 대상으로 하되 `README.md`, `CHANGELOG.md`, `backlog/**`, `.opensource/**`, `contents/**`, `content_data/**`, `node_modules/**`, `.venv/**`, `__pycache__/**`, `.skeleton/**`, `practice/**/main.*`를 제외하도록 규정 | `source-header` CLI 실행 | 헤더 검사 대상/제외 파일 필터 목록 |
| [`.DS_Store`](file:///Users/coralstay/githubs/freeride/.DS_Store) | macOS Finder 폴더 뷰 캐시 | Finder 아이콘·정렬 상태 저장 (`.gitignore`로 추적 제외) | macOS Finder 탐색 이벤트 | 바이너리 폴더 레이아웃 캐시 |
| [`LICENSE`](file:///Users/coralstay/githubs/freeride/LICENSE) | 루트 저장소 라이선스 전문 | 루트에서 직접 작성한 문서·설정에 GNU AGPL-3.0-only 법적 조건 부여 (하위 디렉터리는 각자 별도 라이선스 적용) | 사용자·기여자의 복제/배포 행위 | AGPL-3.0-only 권리·의무 고지 |
| [`README.md`](file:///Users/coralstay/githubs/freeride/README.md) | 마스터 아키텍처·구현 계획서 | 3대 원칙(`doctree` 선행, `contents/` 통일, Graphviz DOT 단일 확정), Step 0~4 진행 현황·흐름도, 7대 시각 자료 DOT 규격, `doctree`·로컬 프로젝트 파일 사전을 문서화 | 개발자·AI 에이전트 열람 | 연합 플랫폼 전체 워크플로 및 규격 가이드 |
| [`layout.yaml`](file:///Users/coralstay/githubs/freeride/layout.yaml) | 연합 워크스페이스 토폴로지 SSOT 명세 | `schema_version: 1` 아래 `workspace`, 15개 `components`(프로필·경로·원격 URL·역할), 3개 `profiles`(`controller`, `handcrafted`, `toolchain`)의 표준 디렉터리·필수 파일·gitignore 규격을 선언 | 아키텍트·자동화 도구·문서 감사기 참조 | 15개 컴포넌트 토폴로지 정의 및 3대 레이아웃 스키마 |
| [`dev-toolchain`](file:///Users/coralstay/githubs/freeride/dev-toolchain) | 외부 SSOT 툴체인 심볼릭 링크 | 상대 심링크 `../dev-tools/dev-toolchain` → 실제 경로 [`~/githubs/dev-tools/dev-toolchain`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain) (독립 Git 저장소 `coralstay/dev-toolchain.git`, `main [ahead 4]`)로 포워딩 | 경로 접근(`cd`, `ls`, 스크립트 참조) | `dev-tools/dev-toolchain` 워크스페이스 실체 |

### 1.3 `layout.yaml` 3대 프로필 및 15개 하위 컴포넌트 토폴로지 매핑 표

> **참고 (8개 vs 15개 구조 실체)**: [`freeride/README.md`](file:///Users/coralstay/githubs/freeride/README.md)는 초기 구축 시점 기준 "로컬 8개 프로젝트"를 언급하지만, 실제 [`layout.yaml`](file:///Users/coralstay/githubs/freeride/layout.yaml)은 **15개 컴포넌트**를 정의한다. 디스크 실측 결과 정확히 **8개가 독립 Git 저장소**(직접 디렉터리 7개 + `dev-toolchain` 심링크 1개)이고, 나머지 **7개가 `.git` 없는 스캐폴딩 트랙 디렉터리**로 구성되어 있다.

#### 프로필 3종 규격 (`layout.yaml` vs `doctree/config/project_layout_profiles.yaml`)

| 프로필 | `layout.yaml` 정의 | `project_layout_profiles.yaml` 정의 | 표준 최상위 디렉터리 | 필수 파일 | 필수 `.gitignore` 항목 |
| :--- | :---: | :---: | :--- | :--- | :--- |
| `controller` | O | 미정의 *(로컬 프로젝트 스캐폴드 대상 외)* | `config`, `snapshots`, `src`, `tests` | `.gitignore`, `README.md`, `pyproject.toml`, `requirements.txt`, `config/{category_tree,content_category_map,project_layout_profiles}.yaml` | `/snapshots/`, `credentials.json`, `token.json` |
| `handcrafted` | O | O (`MANDATORY_PROFILE_DIRECTORIES` 강제) | `content_data`, `contents`, `practice`, `scripts`, `tips`, `.opensource` | `.gitignore`, `README.md`, `PROJECT_STRUCTURE.md`, `PRACTICE_GUIDE.md`, `scripts/{run,test,reset,locate,snippets,help}.sh` | `/contents/`, `/content_data/`, `practice/**/README.md`, `practice/**/assets/`, `practice/**/.skeleton/` |
| `toolchain` | O | O | `contents`, `docs`, `scripts`, `spec` | `.gitignore`, `README.md`, `install.sh`, `uninstall.sh` | `/contents/` |

#### 15개 하위 컴포넌트 전체 매핑 표

| # | 컴포넌트 경로 | 프로필 | 유형 / 실제 Git 실체 | `layout.yaml` 원격 선언 | `.doctree-track.yaml` | 로컬 PDF 수 | 역할 (`layout.yaml` 근거) |
| :-: | :--- | :--- | :--- | :--- | :-: | :-: | :--- |
| 1 | [`doctree/`](file:///Users/coralstay/githubs/freeride/doctree) | `controller` | **Git 저장소** (`main [ahead 1]`, `coralstay/doctree.git`) | `coralstay/doctree.git` | 없음 | 0 | 구글 드라이브 도서 대장 관리, 3-Way 동기화, 디렉터리 스캐폴딩 및 PDF/OCR/VLM/IR CLI |
| 2 | [`handcrafted-cpp/`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp) | `handcrafted` | **Git 저장소** (`main`, `coralstay/handcrafted-cpp.git`) | `coralstay/handcrafted-cpp.git` | **있음** | 20 | C/C++ 및 Linux 시스템 프로그래밍·알고리즘 실습 프레임워크 (표준 기준 모델) |
| 3 | [`handcrafted-java/`](file:///Users/coralstay/githubs/freeride/handcrafted-java) | `handcrafted` | **Git 저장소** (`main`, `coralstay/handcrafted-java.git`) | `coralstay/handcrafted-java.git` | 없음 | 0 | Java 및 JVM 생태계 실습 프레임워크 |
| 4 | [`handcrafted-python/`](file:///Users/coralstay/githubs/freeride/handcrafted-python) | `handcrafted` | **Git 저장소** (`main`, `coralstay/handcrafted-python.git`) | `null` *(드리프트: 실제 Git 승격 완료)* | **있음** | 13 | Python 코어 및 AI·ML·LLM·데이터 과학 실습 프레임워크 |
| 5 | [`coding-style-refactoring-principles/`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles) | `handcrafted` | **Git 저장소** (`main`, `coralstay/coding-style-refactoring-principles.git`) | `coralstay/coding-style-refactoring-principles.git` | 없음 | 9 | 소프트웨어 공학 9대 명저 클린 코드·리팩터링·테스팅 다국어 실습 프레임워크 |
| 6 | [`databases/`](file:///Users/coralstay/githubs/freeride/databases) | `handcrafted` | **Git 저장소** (`main`, `coralstay/databases.git`) | `coralstay/databases.git` | 없음 | 18 | 데이터베이스 18권 SQL·스키마·실행계획 튜닝 실습 프레임워크 |
| 7 | [`devOps-LifeCycle/`](file:///Users/coralstay/githubs/freeride/devOps-LifeCycle) | `handcrafted` | **Git 저장소** (`main`, `coralstay/devOps-LifeCycle.git`) | `coralstay/devOps-LifeCycle.git` | 없음 | 19 | Terraform 기반 AWS 클라우드 인프라·아키텍처·보안 자격증 실습 프레임워크 |
| 8 | [`dev-toolchain`](file:///Users/coralstay/githubs/freeride/dev-toolchain) | `toolchain` | **심링크 → Git 저장소** (`../dev-tools/dev-toolchain`, `coralstay/dev-toolchain.git`) | `coralstay/dev-toolchain.git` (`ssot_path` 지정) | 없음 | 0 | macOS 언어 런타임(asdf) 및 오픈소스 툴체인(`@oss`) 통합 버전 매니저 |
| 9 | [`handcrafted-ts/`](file:///Users/coralstay/githubs/freeride/handcrafted-ts) | `handcrafted` | 일반 디렉터리 (No `.git`) | `null` | 없음 | 0 | JavaScript·TypeScript·React·Next.js 웹 애플리케이션 실습 프레임워크 |
| 10 | [`math/`](file:///Users/coralstay/githubs/freeride/math) | `handcrafted` | 일반 디렉터리 (No `.git`) | `null` | 없음 | 0 | 수학 13권(실측 배정 14권) 수식·증명·코드 실습 프레임워크 |
| 11 | [`real-estate/`](file:///Users/coralstay/githubs/freeride/real-estate) | `handcrafted` | 일반 디렉터리 (No `.git`) | `null` | 없음 | 0 | 부동산·감정평가사·도시개발법·토지보상·법문서(17권) 실무 계산·사례 실습 |
| 12 | [`architecture/`](file:///Users/coralstay/githubs/freeride/architecture) | `handcrafted` | 일반 디렉터리 (No `.git`) | `null` | 없음 | 0 | 건축기사·실내건축기사·건설사업관리(6권) 실습 프레임워크 |
| 13 | [`business/`](file:///Users/coralstay/githubs/freeride/business) | `handcrafted` | 일반 디렉터리 (No `.git`) | `null` | 없음 | 0 | 재경관리사·보험계리사·핀테크·리스크·호텔경영·보건의료(13권 표기, 실측 배정 15권) |
| 14 | [`learning/`](file:///Users/coralstay/githubs/freeride/learning) | `handcrafted` | 일반 디렉터리 (No `.git`) | `null` | 없음 | 0 | 세컨드 브레인·학습법·개발자 글쓰기·교양과학·영어 어휘·PMBOK(14권) |
| 15 | [`research/`](file:///Users/coralstay/githubs/freeride/research) | `handcrafted` | 일반 디렉터리 (No `.git`) | `null` | 없음 | 0 | 논문 및 심화 기술 리서치 실습 프레임워크 (실측 논문 배정 13권) |

> 로컬 PDF 실측 합계: `20 + 13 + 9 + 18 + 19 = 79권` — [`doctree/snapshots/.local_contents_cache.json`](file:///Users/coralstay/githubs/freeride/doctree/snapshots/.local_contents_cache.json)의 캐시 엔트리 수(`79`개)와 100% 일치한다.

---

## 2. `freeride/doctree` 전체 `tree` 구조 및 전역 CLI 연결

[`~/githubs/freeride/doctree`](file:///Users/coralstay/githubs/freeride/doctree)는 `freeride` 연합의 중앙 컨트롤 타워이자 Python 3.11+(`src/` 레이아웃, `pyproject.toml`) 기반 CLI 엔진이다.
- **Git 상태 (실측)**: `main...origin/main [ahead 1]` (`origin: git@github.com:coralstay/doctree.git`), HEAD `2e6cc6b` (`refactor(pipeline): convert intermediate page artifacts to .txt and support .ocr.txt/.vlm.txt caches`). 워킹 트리에 수정(`M`) 13건, 미추적(`??`) 6건(`src/doctree/pipeline/`, `src/doctree/drive_sync/contents_organizer.py`, `src/doctree/runtime_env/track_manifest.py` 및 각 테스트)이 존재한다.
- **디렉터리 참고**: `doctree` 루트에는 `scripts/` 디렉터리가 존재하지 않는다. 설치/해제 스크립트는 루트의 [`install.sh`](file:///Users/coralstay/githubs/freeride/doctree/install.sh)·[`uninstall.sh`](file:///Users/coralstay/githubs/freeride/doctree/uninstall.sh)이며, 학습 트랙용 `scripts/*.sh` 템플릿은 [`project_scaffolder.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/runtime_env/project_scaffolder.py) 내부에 내장되어 있다.

### 2.1 `doctree` 최하단 말단 파일 전체 트리 (`tree` 구조)

*(빌드·테스트 런타임 캐시 내부 파일인 `.git/`, `.venv/`, `.hypothesis/`, `.pytest_cache/`, `.ruff_cache/`, `__pycache__/`는 디렉터리 노드만 표기하고, 프로젝트의 모든 실제 소스·설정·문서·테스트·IDE·패키징 말단 파일은 100% 전수 나열한다.)*

```text
~/githubs/freeride/doctree/
├── .agents/
│   └── skills/
│       └── invariant-grilling-and-fuzzing/
│           └── SKILL.md
├── .coverage                                        # pytest-cov 커버리지 SQLite 데이터 (gitignored)
├── .env                                             # 로컬 런타임 환경 변수 실파일 (gitignored, 비밀값 비공개)
├── .env.example                                     # 환경 변수 설정 템플릿
├── .git/                                            # Git 저장소 (main, ahead 1 + 워킹 트리 변경)
├── .gitignore                                       # 시크릿·스냅샷·캐시·빌드물·content_category_map.yaml 차단
├── .hypothesis/                                     # Hypothesis 퍼징 상수/예제 캐시 디렉터리 (gitignored)
├── .idea/                                           # JetBrains/PyCharm IDE 설정 (gitignored)
│   ├── .gitignore
│   ├── doctree.iml
│   ├── misc.xml
│   ├── modules.xml
│   ├── vcs.xml
│   ├── workspace.xml
│   └── inspectionProfiles/
│       ├── Project_Default.xml
│       └── profiles_settings.xml
├── .mailmap                                         # 전역 mailmap 호환 안내 파일
├── .opensource/                                     # @oss 오픈소스 도구 버전 고정 심링크 모음 (gitignored)
│   ├── Backlog.md -> ~/githubs/opensource/in-use/Backlog.md/v1.55.3
│   ├── ruff -> ~/githubs/opensource/in-use/ruff/0.16.5
│   └── vulture -> ~/githubs/opensource/in-use/vulture/v2.16
├── .pytest_cache/                                   # pytest 실행 캐시 (gitignored)
├── .ruff_cache/                                     # ruff 정적 분석 캐시 (gitignored)
├── .source-header.json                              # source-header 검사 include/exclude 규칙
├── .tool-versions                                   # asdf 언어 런타임 및 @oss 도구 버전 핀 파일
├── .venv/                                           # 프로젝트 전용 Python 3.12 가상환경 (editable 설치, gitignored)
├── AGENTS.md                                        # 분류·스냅샷 아키텍처 불변 규칙 정의서
├── LICENSE                                          # GNU AGPL-3.0-only 전문
├── README.md                                        # 프로젝트 종합 매뉴얼·스키마·PEP·CLI 레퍼런스
├── backlog/                                         # Backlog.md 칸반/ADR 관리 디렉터리
│   ├── .locks/                                      # (빈 디렉터리) 동시성 락 저장소
│   ├── archive/
│   │   ├── drafts/                                  # (빈 디렉터리)
│   │   ├── milestones/                              # (빈 디렉터리)
│   │   └── tasks/                                   # (빈 디렉터리)
│   ├── completed/                                   # (빈 디렉터리)
│   ├── config.yml                                   # Backlog.md 프로젝트 설정 (task_prefix: kbi)
│   ├── decisions/
│   │   ├── decision-1 - PDF→Markdown-파이프라인-폐기-드라이브-도서-목록-대장으로-전환.md
│   │   ├── decision-2 - Drive-인증은-OAuth-테스트-모드-수동-실행.md
│   │   └── decision-3 - 고정-분류-트리와-파일-ID별-배정.md
│   ├── docs/                                        # (빈 디렉터리)
│   ├── drafts/                                      # (빈 디렉터리)
│   ├── milestones/                                  # (빈 디렉터리)
│   └── tasks/
│       ├── kbi-1 - 파이프라인-컴포넌트-삭제-및-knowledge-base-index로-이름-변경.md
│       ├── kbi-2 - Drive-조회-모듈을-목록-전용으로-정리.md
│       ├── kbi-3 - categories.yaml-기반-분야-분류.md
│       ├── kbi-4 - 스냅샷-저장과-변경-이력.md
│       ├── kbi-5 - 중복·파일명-점검.md
│       └── kbi-6 - 대장-렌더링과-kb-index-update-명령.md
├── config/
│   ├── category_tree.yaml                           # 16개 대분야·55개 세부분야 고정 분류 트리 SSOT
│   ├── content_category_map.example.yaml            # Drive file_id -> category_id 매핑 예시 템플릿
│   ├── content_category_map.yaml                    # 실제 234권 Drive file_id 배정표 (로컬 전용, gitignored)
│   └── project_layout_profiles.yaml                 # handcrafted / toolchain 레이아웃 프로필 규격서
├── credentials.json                                 # Google OAuth 2.0 클라이언트 자격증명 (로컬 전용, gitignored)
├── docs/
│   └── screenshots/                                 # Rich Console(record=True) SVG 실행 캡처 9종
│       ├── doctree_audit.svg
│       ├── doctree_classify.svg
│       ├── doctree_error_guard.svg
│       ├── doctree_layout.svg
│       ├── doctree_parse.svg
│       ├── doctree_practice.svg
│       ├── doctree_scaffold.svg
│       ├── doctree_sync.svg
│       └── doctree_update.svg
├── install.sh                                       # .venv 생성·editable 설치·전역 심링크 등록 스크립트
├── pyproject.toml                                   # PEP 517/518/621 패키지·엔트리포인트·pytest·coverage(100%)·ruff·vulture 설정
├── requirements.txt                                 # 런타임 및 개발·테스트 의존성 목록
├── snapshots/                                       # 일별 Drive 스냅샷 및 해시 캐시 (gitignored)
│   ├── .local_contents_cache.json                   # 로컬 */contents/*.pdf 79권 SHA-256 캐시
│   ├── 2026-10-21.json                              # 232권 스냅샷 (2026-10-21T23:05:56+09:00)
│   ├── 2026-10-22.json                              # 234권 스냅샷 (2026-10-22T14:46:58+09:00)
│   ├── 2026-10-27.json                              # 234권 스냅샷 (2026-10-27T20:34:00+09:00)
│   └── 2026-10-28.json                              # 234권 스냅샷 (2026-10-28T01:48:07+09:00)
├── src/
│   ├── doctree/                                     # 6개 도메인 패키지, 총 32개 말단 파일 (Python 31 + Swift 1)
│   │   ├── __init__.py
│   │   ├── content_taxonomy/
│   │   │   ├── __init__.py
│   │   │   ├── category_classifier.py
│   │   │   ├── duplicate_and_naming_linter.py
│   │   │   ├── practice_kata_builder.py
│   │   │   └── snippet_registry.py
│   │   ├── doctree_cli/
│   │   │   ├── __init__.py
│   │   │   ├── command_dispatcher.py
│   │   │   └── terminal_tree_renderer.py
│   │   ├── drive_sync/
│   │   │   ├── __init__.py
│   │   │   ├── contents_organizer.py
│   │   │   ├── drive_pdf_fetcher.py
│   │   │   ├── snapshot_diff_tracker.py
│   │   │   └── workspace_sync_engine.py
│   │   ├── pdf_threat_audit/
│   │   │   ├── __init__.py
│   │   │   ├── pdf_byte_inspector.py
│   │   │   ├── pdf_page_ingestor.py
│   │   │   └── threat_intel_client.py
│   │   ├── pipeline/
│   │   │   ├── __init__.py
│   │   │   ├── book_structurer.py
│   │   │   ├── ocr_pdf.swift
│   │   │   ├── section_ir.py
│   │   │   ├── two_stage_vlm.py
│   │   │   ├── verify_rules.py
│   │   │   ├── vision_ocr.py
│   │   │   └── vlm_prompts.py
│   │   └── runtime_env/
│   │       ├── __init__.py
│   │       ├── boundary_errors.py
│   │       ├── layout_profile_store.py
│   │       ├── project_scaffolder.py
│   │       ├── track_manifest.py
│   │       └── workspace_settings.py
│   └── doctree.egg-info/                            # setuptools editable 메타데이터 (gitignored)
│       ├── PKG-INFO
│       ├── SOURCES.txt
│       ├── dependency_links.txt
│       ├── entry_points.txt
│       ├── requires.txt
│       └── top_level.txt
├── tests/                                           # 6개 도메인 테스트, 총 34개 말단 파일 (test_*.py 24 + __init__ 6 + 명세 4)
│   ├── __init__.py
│   ├── content_taxonomy/
│   │   ├── __init__.py
│   │   ├── test_category_classifier.py
│   │   ├── test_duplicate_and_naming_linter.py
│   │   ├── test_practice_kata_builder.py
│   │   └── test_snippet_registry.py
│   ├── doctree_cli/
│   │   ├── __init__.py
│   │   ├── cli_golden_transcripts.yaml
│   │   ├── doctree_workflows.feature
│   │   ├── test_command_dispatcher.py
│   │   └── test_terminal_tree_renderer.py
│   ├── drive_sync/
│   │   ├── __init__.py
│   │   ├── drive_api_cassettes.yaml
│   │   ├── test_contents_organizer.py
│   │   ├── test_drive_pdf_fetcher.py
│   │   ├── test_snapshot_diff_tracker.py
│   │   └── test_workspace_sync_engine.py
│   ├── pdf_threat_audit/
│   │   ├── __init__.py
│   │   ├── http_cassettes.yaml
│   │   ├── test_pdf_byte_inspector.py
│   │   ├── test_pdf_page_ingestor.py
│   │   └── test_threat_intel_client.py
│   ├── pipeline/                                    # 참고: __init__.py 미존재
│   │   ├── test_book_structurer.py
│   │   ├── test_section_ir.py
│   │   ├── test_two_stage_vlm.py
│   │   ├── test_verify_rules.py
│   │   ├── test_vision_ocr.py
│   │   └── test_vlm_prompts.py
│   └── runtime_env/
│       ├── __init__.py
│       ├── test_boundary_errors.py
│       ├── test_layout_profile_store.py
│       ├── test_project_scaffolder.py
│       ├── test_track_manifest.py
│       └── test_workspace_settings.py
├── token.json                                       # OAuth 2.0 액세스/리프레시 토큰 (로컬 전용, gitignored)
└── uninstall.sh                                     # 전역 심링크 제거 스크립트
```

### 2.2 연결된 `~/githubs/bin/doctree` 전역 CLI 체인 및 특이사항

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| `~/.local/bin/doctree` | 사용자 PATH 진입 심링크 | `~/githubs/bin/doctree`로 포워딩하는 1차 심볼릭 링크 | 셸 `doctree <args...>` 호출 | `~/githubs/bin/doctree` 실행 위임 |
| [`~/githubs/bin/doctree`](file:///Users/coralstay/githubs/bin/doctree) | 워크스페이스 공용 `bin/` 심링크 | 상대 경로 `../freeride/doctree/.venv/bin/doctree`로 포워딩하는 2차 심볼릭 링크 | CLI 인자·환경 변수 | `.venv/bin/doctree` 실행 위임 |
| [`doctree/.venv/bin/doctree`](file:///Users/coralstay/githubs/freeride/doctree/.venv/bin/doctree) | Console Script 래퍼 실행 파일 | `#!~/githubs/freeride/doctree/.venv/bin/python3`로 구동되어 `doctree.doctree_cli.command_dispatcher:main()` 호출 | `sys.argv`, `os.environ`, CWD | stdout/stderr 출력 및 종료 코드(`0` / `1` / `130`) |

- **특이사항 1 (Editable 실시간 반영)**: `.venv/lib/python3.12/site-packages/`에 `__editable__.doctree-0.1.0.pth`와 `_doctree_src.pth`(둘 다 `~/githubs/freeride/doctree/src` 지정)가 설치되어 있어, 미커밋 상태의 신규 패키지(`pipeline/`, `contents_organizer.py`, `track_manifest.py`)도 `doctree` 전역 명령에서 즉시 로드된다.
- **특이사항 2 (`google-genai` 미설치)**: `pyproject.toml`에 `[project.optional-dependencies].pipeline = ["google-genai>=1.0.0"]`가 추가되었으나 현재 `.venv`의 `site-packages`에는 `google-genai`가 설치되어 있지 않다. 따라서 `doctree vlm` 실호출 시 `GeminiVlmClient`가 지연 임포트 단계에서 `SnapshotStorageError`를 발생시킨다.
- **특이사항 3 (레거시 `.env` 잔재)**: 로컬 `.env`에는 `GOOGLE_DRIVE_FOLDER_ID` 외에 폐기된 구 파이프라인의 키 이름(`OPENAI_API_KEY`, `OPENAI_MODEL`, `SIMILARITY_THRESHOLD`)이 남아 있고, 신규 `GEMINI_API_KEY` 키는 정의되어 있지 않다.

---

## 3. `doctree` 루트 설정 · 문서 · 백로그 · 스냅샷 · IDE 파일 맵

### 3.1 루트 설정 · 스크립트 · 자격증명 · 에이전트/툴체인 숨김 파일

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`pyproject.toml`](file:///Users/coralstay/githubs/freeride/doctree/pyproject.toml) | PEP 517/518/621 단일 빌드·품질 설정서 | 패키지 메타(`doctree 0.1.0`, Python `>=3.11`), 6개 런타임 의존성, `dev`/`pipeline` extras, console script `doctree`, `ocr_pdf.swift` package-data, pytest 마커(`unit`/`integration`/`e2e`), coverage `branch=true, fail_under=100`, ruff(`C901<=7`, `PLR0912/0913<=7`, `PLR0915<=50`), vulture 설정 선언 | `pip`, `pytest`, `ruff`, `vulture` 도구 실행 | 패키지 빌드 메타데이터 및 정적·커버리지 품질 게이트 기준 |
| [`requirements.txt`](file:///Users/coralstay/githubs/freeride/doctree/requirements.txt) | 평탄 의존성 목록 | 런타임 6종(`google-api-python-client`, `google-auth-httplib2`, `google-auth-oauthlib`, `PyYAML`, `python-dotenv`, `rich`) + 개발 7종(`pytest`, `pytest-cov`, `coverage`, `pytest-bdd`, `pytest-html`, `ruff`, `vulture`) 명시 *(참고: `hypothesis`, `google-genai` 미기재)* | `pip install -r requirements.txt` | 가상환경 패키지 설치 |
| [`.tool-versions`](file:///Users/coralstay/githubs/freeride/doctree/.tool-versions) | asdf & `@oss` 도구 버전 핀 파일 | `python 3.12.13`, `uv 0.12.9` 및 주석 태그 `# @oss`로 `ruff 0.16.5`, `vulture v2.16`, `Backlog.md v1.55.3` 버전 고정 | `asdf`, `dev-toolchain` | 프로젝트 런타임 및 오픈소스 툴체인 버전 해석 |
| [`.opensource/`](file:///Users/coralstay/githubs/freeride/doctree/.opensource) | `@oss` 심링크 디렉터리 | `Backlog.md`, `ruff`, `vulture` 3개 심링크를 `~/githubs/opensource/in-use/<tool>/<ver>`로 연결 (gitignored) | `dev-toolchain` 관리 스크립트 | 로컬 고정 버전 바이너리 접근 경로 |
| [`install.sh`](file:///Users/coralstay/githubs/freeride/doctree/install.sh) | 전역 CLI 설치 스크립트 (`755`) | `.venv` 미존재 시 `python3 -m venv` 생성 → `pip install -e .` 실행 → `${DOCTREE_BIN_DIR:-~/.local/bin}/doctree` 심링크를 `.venv/bin/doctree`로 멱등 생성 | 환경 변수 `DOCTREE_BIN_DIR`(선택), `pyproject.toml` | `.venv/` 설치 및 전역 `doctree` 심링크 |
| [`uninstall.sh`](file:///Users/coralstay/githubs/freeride/doctree/uninstall.sh) | 전역 CLI 링크 제거 스크립트 (`755`) | `${DOCTREE_BIN_DIR:-~/.local/bin}/doctree`가 심링크 또는 일반 파일일 때만 `rm -f` 수행 (`.venv`와 저장소는 보존) | 환경 변수 `DOCTREE_BIN_DIR`(선택) | 전역 CLI 심링크 삭제 및 상태 메시지 |
| [`AGENTS.md`](file:///Users/coralstay/githubs/freeride/doctree/AGENTS.md) | AI 에이전트 작업 불변 규칙서 | `category_tree.yaml` SSOT, `content_category_map.yaml` 명시적 ID 배정, 추측 분류 금지, `--strict` 스냅샷 보호, `ledger/` 미생성, 오프라인 테스트 원칙을 8개 조항으로 명시 | 코딩 에이전트 세션 컨텍스트 | 아키텍처 불변 제약 준수 |
| [`.agents/skills/invariant-grilling-and-fuzzing/SKILL.md`](file:///Users/coralstay/githubs/freeride/doctree/.agents/skills/invariant-grilling-and-fuzzing/SKILL.md) | 리팩터링·퍼징 전문 스킬 정의서 | 기능 동결 상태의 4대 핵심 경계 Hypothesis 속성 퍼징, 10-Pass 엔지니어링 프로토콜(AST 적합성·불변/슬롯·NFC·압축폭탄 방어·원자 교체·상태기계·메타모픽·뮤테이션), 3대 품질 게이트(`ruff`, `vulture`, `pytest --cov=100%`) 절차 정의 | 에이전트 그릴링/퍼징 요청 | 10-Pass 검증 및 하드 품질 게이트 실행 지침 |
| [`README.md`](file:///Users/coralstay/githubs/freeride/doctree/README.md) | `doctree` 종합 기술 매뉴얼 | 7대 핵심 특징, 5대 아키텍처 불변식, Mermaid 4대 경계 흐름도, `src/`↔`tests/` 아틀라스, 5대 입출력 스키마, SVG 스크린샷 9종, Code Complete 2·PEP·경계 예외 표, CLI 레퍼런스 문서화 | 사용자·개발자·AI 에이전트 열람 | 사용법·아키텍처·테스트 검증 가이드 |
| [`LICENSE`](file:///Users/coralstay/githubs/freeride/doctree/LICENSE) | 소프트웨어 라이선스 전문 | GNU AGPL-3.0-only 전문 보관 | 법적 고지 참조 | 라이선스 조건 선언 |
| [`.gitignore`](file:///Users/coralstay/githubs/freeride/doctree/.gitignore) | Git 추적 제외 규칙서 | 시크릿(`.env`, `credentials.json`, `token.json`), 캐시(`*.json`, `.pytest_cache`, `.hypothesis`, `.coverage`), `snapshots/`, `config/content_category_map.yaml`, `*.pdf`, `.opensource/`, `.idea/` 차단 | `git status` / `git add` | 민감정보·부산물 커밋 원천 방지 |
| [`.env.example`](file:///Users/coralstay/githubs/freeride/doctree/.env.example) | 런타임 환경 변수 템플릿 | `GOOGLE_SERVICE_ACCOUNT_FILE`, `GOOGLE_DRIVE_FOLDER_ID`, `VIRUSTOTAL_API_KEY`, 7개 `DOCTREE_*`/`FREERIDE_WORKSPACE_DIR` 경로 재정의 변수 목록 제공 | 신규 환경 구축 시 `.env`로 복사 | 표준 환경 변수 키 구성 |
| [`.env`](file:///Users/coralstay/githubs/freeride/doctree/.env) | 로컬 환경 변수 실파일 (gitignored) | `workspace_settings.py`가 `python-dotenv`로 로드하는 로컬 설정값 보관 (키: `GOOGLE_DRIVE_FOLDER_ID` 및 레거시 `OPENAI_*`/`SIMILARITY_THRESHOLD`) | `load_dotenv()` 호출 | 프로세스 `os.environ` 주입 |
| [`credentials.json`](file:///Users/coralstay/githubs/freeride/doctree/credentials.json) | Google OAuth 2.0 클라이언트 키 (gitignored) | `GoogleDriveManager`가 서비스 계정 또는 설치형 OAuth 앱(`InstalledAppFlow`) 인증 초기화에 사용 | `doctree auth` / `status` / `update` / `pull` | OAuth 브라우저 로그인 플로우 또는 서비스 계정 자격증명 |
| [`token.json`](file:///Users/coralstay/githubs/freeride/doctree/token.json) | OAuth 2.0 사용자 토큰 (gitignored) | 승인된 `drive.readonly` 액세스·리프레시 토큰 저장; 만료 시 자동 refresh 후 원자적 갱신(테스트 모드 7일 주기 만료) | `GoogleDriveManager._try_load_or_refresh_token()` | Google Drive API v3 인증 세션 |
| [`.mailmap`](file:///Users/coralstay/githubs/freeride/doctree/.mailmap) | Git 신원 매핑 안내 | `freeride/.mailmap`과 동일하게 2026-11-06 이후 비움 안내 주석 2줄 보관 | Git 명령 참조 | 없음 |
| [`.source-header.json`](file:///Users/coralstay/githubs/freeride/doctree/.source-header.json) | 소스 헤더 검사 범위 설정 | `src/**`, `tests/**`, `install.sh`, `uninstall.sh`를 포함하고 `tests/**/*.yaml`, `tests/**/*.feature`, `docs/**`, `snapshots/**` 등을 제외 | `source-header` CLI | 검사 대상 파일 목록 |
| [`.coverage`](file:///Users/coralstay/githubs/freeride/doctree/.coverage) | 테스트 커버리지 DB (gitignored) | 최근 `pytest --cov` 실행 시 수집된 라인·분기 커버리지 SQLite 데이터베이스 (`421 KB`) | `pytest-cov` 실행 | 커버리지 리포트 입력 데이터 |

### 3.2 `config/` · `snapshots/` · `docs/screenshots/` 말단 파일 맵

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`config/category_tree.yaml`](file:///Users/coralstay/githubs/freeride/doctree/config/category_tree.yaml) | 고정 분류 트리 SSOT (`schema_version: 1`) | 16개 대분야(`cs`, `languages`, `software`, `web`, `databases`, `infrastructure`, `ai`, `mathematics`, `interviews`, `it-certifications`, `real-estate`, `architecture`, `business`, `learning`, `languages-human`, `papers`)와 55개 세부분야의 고정 ID·이름·출력 순서를 정의 | `category_classifier.load_catalog()` | `tuple[Category, ...]` 및 유효 `leaf_ids` 집합 |
| [`config/content_category_map.example.yaml`](file:///Users/coralstay/githubs/freeride/doctree/config/content_category_map.example.yaml) | 파일 ID 배정표 공개 예시 | 가짜 `file_id` 3건으로 `schema_version: 1`, `contents[].{file_id, title, category_id}` 스키마 규격을 예시 제공 | 신규 사용자 복사(`cp`) | 로컬 `content_category_map.yaml` 초안 |
| [`config/content_category_map.yaml`](file:///Users/coralstay/githubs/freeride/doctree/config/content_category_map.yaml) | 실제 Drive 파일 ID별 분류 배정표 (gitignored) | 실제 구글 드라이브 PDF **234권**의 영속 `file_id`를 55개 세부분야 중 하나에 명시적 매핑 | `category_classifier.load_catalog()` | `tuple[ContentAssignment, ...]` (결정론적 분류 매핑) |
| [`config/project_layout_profiles.yaml`](file:///Users/coralstay/githubs/freeride/doctree/config/project_layout_profiles.yaml) | 레이아웃 프로필 규격서 (`schema_version: 1`) | `handcrafted`(6개 디렉터리·10개 필수 파일·5개 gitignore), `toolchain`(4개 디렉터리·4개 필수 파일·1개 gitignore) 규격 저장 | `doctree layout` / `doctree scaffold` | 프로필별 스키마 딕셔너리 또는 원자적 갱신된 YAML |
| [`snapshots/2026-10-21.json`](file:///Users/coralstay/githubs/freeride/doctree/snapshots/2026-10-21.json) | 1일차 드라이브 스냅샷 (gitignored) | `2026-10-21T23:05:56+09:00` 기준 Drive PDF **232권** 메타데이터(`id`, `name`, `folder_path`, `size_bytes`, `sha256`, `modified_time`, `web_view_link`) 저장 | `doctree update` 원자적 저장 | `classify`/`sync`/`audit`/`diff_snapshots` 과거 기준선 |
| [`snapshots/2026-10-22.json`](file:///Users/coralstay/githubs/freeride/doctree/snapshots/2026-10-22.json) | 2일차 드라이브 스냅샷 (gitignored) | `2026-10-22T14:46:58+09:00` 기준 Drive PDF **234권**(+2권) 메타데이터 저장 | `doctree update` | 변경 추적 기준선 |
| [`snapshots/2026-10-27.json`](file:///Users/coralstay/githubs/freeride/doctree/snapshots/2026-10-27.json) | 3일차 드라이브 스냅샷 (gitignored) | `2026-10-27T20:34:00+09:00` 기준 Drive PDF **234권** 메타데이터 저장 | `doctree update` | 변경 추적 기준선 |
| [`snapshots/2026-10-28.json`](file:///Users/coralstay/githubs/freeride/doctree/snapshots/2026-10-28.json) | 최신 드라이브 스냅샷 (gitignored) | `2026-10-28T01:48:07+09:00` 기준 Drive PDF **234권** 메타데이터 저장 (`load_latest_snapshot` 기본 선택 대상) | `doctree update` | `classify`/`sync`/`pull`/`audit` 기본 입력 스냅샷 |
| [`snapshots/.local_contents_cache.json`](file:///Users/coralstay/githubs/freeride/doctree/snapshots/.local_contents_cache.json) | 로컬 PDF 고속 해시 캐시 (gitignored) | 워크스페이스 하위 `*/contents/*.pdf` **79권**의 `{relative_path: {size_bytes, mtime_ns, sha256}}` 캐시 보관 (변경 없는 파일 재해시 생략) | `workspace_sync_engine.scan_workspace_contents()` | 고속 3-Way `sync`/`organize`/`pull` 해시 캐시 적중 |
| [`docs/screenshots/doctree_audit.svg`](file:///Users/coralstay/githubs/freeride/doctree/docs/screenshots/doctree_audit.svg) | `doctree audit --strict` SVG 캡처 | Rich Console 벡터 출력 스냅샷 (`README.md` 임베드용) | `Console(record=True).save_svg()` | 터미널 출력 시각 증빙 |
| [`docs/screenshots/doctree_classify.svg`](file:///Users/coralstay/githubs/freeride/doctree/docs/screenshots/doctree_classify.svg) | `doctree classify` SVG 캡처 | 오프라인 분류 트리·미분류 출력 벡터 스크린샷 | `Console(record=True).save_svg()` | 문서 시각 증빙 |
| [`docs/screenshots/doctree_error_guard.svg`](file:///Users/coralstay/githubs/freeride/doctree/docs/screenshots/doctree_error_guard.svg) | 경계 오류·스냅샷 보존 가드 SVG 캡처 | `doctree update --strict` 실패 및 기존 스냅샷 보존 안내 출력 캡처 | `Console(record=True).save_svg()` | 문서 시각 증빙 |
| [`docs/screenshots/doctree_layout.svg`](file:///Users/coralstay/githubs/freeride/doctree/docs/screenshots/doctree_layout.svg) | `doctree layout get` SVG 캡처 | 레이아웃 프로필 조회 출력 캡처 | `Console(record=True).save_svg()` | 문서 시각 증빙 |
| [`docs/screenshots/doctree_parse.svg`](file:///Users/coralstay/githubs/freeride/doctree/docs/screenshots/doctree_parse.svg) | `doctree parse --verify` SVG 캡처 | Step 3 페이지별 파싱 및 5대 검증 출력 캡처 | `Console(record=True).save_svg()` | 문서 시각 증빙 |
| [`docs/screenshots/doctree_practice.svg`](file:///Users/coralstay/githubs/freeride/doctree/docs/screenshots/doctree_practice.svg) | `doctree practice` SVG 캡처 | Step 4 실습(Kata) 생성 출력 캡처 | `Console(record=True).save_svg()` | 문서 시각 증빙 |
| [`docs/screenshots/doctree_scaffold.svg`](file:///Users/coralstay/githubs/freeride/doctree/docs/screenshots/doctree_scaffold.svg) | `doctree scaffold` SVG 캡처 | Step 2 프로젝트 스캐폴딩 출력 캡처 | `Console(record=True).save_svg()` | 문서 시각 증빙 |
| [`docs/screenshots/doctree_sync.svg`](file:///Users/coralstay/githubs/freeride/doctree/docs/screenshots/doctree_sync.svg) | `doctree sync` SVG 캡처 | Step 1 3-Way 동기화 비교 출력 캡처 | `Console(record=True).save_svg()` | 문서 시각 증빙 |
| [`docs/screenshots/doctree_update.svg`](file:///Users/coralstay/githubs/freeride/doctree/docs/screenshots/doctree_update.svg) | `doctree update --strict` SVG 캡처 | Step 0 스냅샷 갱신·VT 확인·변경 요약 출력 캡처 | `Console(record=True).save_svg()` | 문서 시각 증빙 |

### 3.3 `backlog/` · `.idea/` · `src/doctree.egg-info/` 말단 파일 맵

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`backlog/config.yml`](file:///Users/coralstay/githubs/freeride/doctree/backlog/config.yml) | `Backlog.md` 프로젝트 설정 | `project_name: doctree`, `task_prefix: kbi`, 상태(`To Do`/`In Progress`/`Done`), 로컬 포트 `6420` 정의 | `backlog` CLI | 칸반 보드·태스크 번호 규칙 |
| [`backlog/decisions/decision-1 - PDF→Markdown-파이프라인-폐기-드라이브-도서-목록-대장으로-전환.md`](file:///Users/coralstay/githubs/freeride/doctree/backlog/decisions/decision-1%20-%20PDF%E2%86%92Markdown-%ED%8C%8C%EC%9D%B4%ED%94%84%EB%9D%BC%EC%9D%B8-%ED%8F%90%EA%B8%B0-%EB%93%9C%EB%9D%BC%EC%9D%B4%EB%B8%8C-%EB%8F%84%EC%84%9C-%EB%AA%A9%EB%A1%9D-%EB%8C%80%EC%9E%A5%EC%9C%BC%EB%A1%9C-%EC%A0%84%ED%99%98.md) | ADR-1 (2026-10-21, `accepted`) | 초기 Marker/MinerU 기반 PDF→MD 5단계 파이프라인을 폐기하고 Drive 도서 목록 대장 관리로 전환 결정 기록 | 설계 회고 및 모듈 주석 참조 | 아키텍처 전환 근거 |
| [`backlog/decisions/decision-2 - Drive-인증은-OAuth-테스트-모드-수동-실행.md`](file:///Users/coralstay/githubs/freeride/doctree/backlog/decisions/decision-2%20-%20Drive-%EC%9D%B8%EC%A6%9D%EC%9D%80-OAuth-%ED%85%8C%EC%8A%A4%ED%8A%B8-%EB%AA%A8%EB%93%9C-%EC%88%98%EB%8F%99-%EC%8B%A4%ED%96%89.md) | ADR-2 (2026-10-21, `accepted`) | GCP 프로젝트 `BookNotes` OAuth 데스크톱 테스트 모드(7일 만료) + 수동 실행 채택 결정 기록 | 인증 모듈 설계 참조 | OAuth 인증 정책 근거 |
| [`backlog/decisions/decision-3 - 고정-분류-트리와-파일-ID별-배정.md`](file:///Users/coralstay/githubs/freeride/doctree/backlog/decisions/decision-3%20-%20%EA%B3%A0%EC%A0%95-%EB%B6%84%EB%A5%98-%ED%8A%B8%EB%A6%AC%EC%99%80-%ED%8C%8C%EC%9D%BC-ID%EB%B3%84-%EB%B0%B0%EC%A0%95.md) | ADR-3 (2026-10-22, `accepted`) | Drive 폴더 구조와 무관한 고정 분류 트리 + 영속 `file_id` 배정 + 미분류 격리 + `--strict` 정책 확정 | 분류기 설계 참조 | 분류 불변식 근거 |
| [`backlog/tasks/kbi-1` ~ `kbi-6`](file:///Users/coralstay/githubs/freeride/doctree/backlog/tasks) | 완료(`Done`) 태스크 카드 6건 | `kbi-1`(파이프라인 정리·개명), `kbi-2`(Drive 목록 전용 정리), `kbi-3`(categories.yaml 분류), `kbi-4`(스냅샷·변경이력), `kbi-5`(중복·파일명 점검), `kbi-6`(`update` 명령) 요구사항·완료 기록 (빈 보조 폴더: `.locks/`, `archive/{drafts,milestones,tasks}/`, `completed/`, `docs/`, `drafts/`, `milestones/`) | `backlog` CLI / 설계 이력 추적 | 기능 구현 추적성(KBI-1~KBI-6) |
| [`.idea/`](file:///Users/coralstay/githubs/freeride/doctree/.idea) (8개 파일) | PyCharm/IntelliJ 프로젝트 설정 (gitignored) | `.gitignore`(IDE 무시 규칙), `doctree.iml`(소스 루트 `src/`, 제외 `.venv/`, Python SDK 지정), `misc.xml`(프로젝트 SDK), `modules.xml`(모듈 등록), `vcs.xml`(Git 매핑), `workspace.xml`(로컬 UI/창 상태), `inspectionProfiles/{Project_Default.xml,profiles_settings.xml}`(검사 프로필 비활성 및 stub 경고 억제) | JetBrains IDE 오픈 | IDE 프로젝트 인덱싱·검사·VCS 설정 |
| [`src/doctree.egg-info/`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree.egg-info) (6개 파일) | setuptools 패키지 메타데이터 (gitignored) | `PKG-INFO`(메타·README), `entry_points.txt`(`doctree = doctree.doctree_cli.command_dispatcher:main`), `requires.txt`(의존성), `SOURCES.txt`(포함 파일), `top_level.txt`(`doctree`), `dependency_links.txt`(빈 줄) 보관 | `pip install -e .` 실행 | `importlib.metadata` 및 console script 엔트리포인트 해석 |

---

## 4. `src/doctree/` 전체 6개 도메인 패키지 · 32개 모듈 상세 맵

`src/doctree/`는 PyPA `src/` 레이아웃 아래 **6개 도메인 패키지**(루트 `__init__.py` 1개 + 6개 패키지 `__init__.py` 6개 + 기능 Python 모듈 24개 + macOS Swift 네이티브 소스 1개 = **총 32개 말단 파일**)로 구성된다. 모든 도메인 `__init__.py`는 PEP 562 `__getattr__` + `MappingProxyType` 지연 임포트를 사용한다.

```text
외부 세계(Shell/Terminal · Drive/VT/Gemini API · Local Disk/PDF · OS Clock)
   │
   ▼
doctree_cli/  ──► command_dispatcher.py (17개 서브커맨드) · terminal_tree_renderer.py (Rich UI)
   │
   ├──► drive_sync/       (Drive API v3 수집 · 스냅샷 5종 Diff · 3-Way sync/pull · contents organize)
   ├──► content_taxonomy/ (16×55 고정 분류 · 5종 린터 · Kata 생성/검증 · @snippet 레지스트리)
   ├──► pdf_threat_audit/ (PDF 헤더/EOF/6대 위험태그 바이트 스캔 · VT v3 평판 · 레거시 페이지 파서)
   ├──► pipeline/         (Apple Vision OCR[Swift] · 2단 VLM 정제 · R1~R9 규칙 · 책 구조화 · .txt IR)
   │
   ▼ (모든 도메인이 단방향으로 의존하는 최하위 기반 계층)
runtime_env/  ──► workspace_settings · boundary_errors · layout_profile_store · project_scaffolder · track_manifest
```

### 4.1 패키지 루트 & 도메인 1: `runtime_env/` (7개 파일)

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`src/doctree/__init__.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/__init__.py) | 최상위 패키지 엔트리 | 패키지 버전 상수 `__version__ = "0.1.0"`만 노출 | `import doctree` | `__version__` (`str`) |
| [`src/doctree/runtime_env/__init__.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/runtime_env/__init__.py) | `runtime_env` PEP 562 지연 로딩 파사드 | `_EXPORTS`(35개 심볼) 조회 시 `resolve_lazy_attribute()`로 하위 모듈을 최초 1회 지연 로드 후 캐싱 | `from doctree.runtime_env import <심볼>` | 5개 하위 모듈의 공개 클래스·함수·상수 |
| [`src/doctree/runtime_env/workspace_settings.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/runtime_env/workspace_settings.py) | 환경 설정 및 파일/프로세스 공용 기반 유틸리티 | `.env` 로드, 불변 `WorkspaceSettings.from_env()` 생성, `normalize_nfc()`, `sanitize_dot_label()`, `resolve_lazy_attribute()`, `format_record_path()`, 임시파일 `.tmp`+`chmod`+`replace` 원자 쓰기(`atomic_write_bytes`/`text`), 1MiB 청크 `compute_sha256()`, 심링크 중복 제거 `discover_local_pdfs()`, Graphviz `render_dot_to_svg()`(실패 시 폴백 SVG), `build_default_toc_entry()` 제공 | `os.environ`/`.env`, 파일 경로, 바이트/UTF-8 문자열, DOT 소스 | `WorkspaceSettings`, NFC 문자열, SHA-256 hex, 원자 저장된 `Path`, SVG 파일 |
| [`src/doctree/runtime_env/boundary_errors.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/runtime_env/boundary_errors.py) | 4대 외부 경계 통합 예외 계층 및 HTTP GET 핸들러 | `ExternalBoundary`(4종)·`BoundaryKind`(6종) 매핑, `DoctreeBoundaryError` 및 5개 하위 예외(`DriveAuthError`, `DriveListError`, `ClassificationError`, `SnapshotStorageError`, `SecurityAuditError`)의 일관된 한국어 `format_error()` 생성, 저수준 예외 승격 `coerce_boundary_error()`, `http/https` 검증 및 10MiB 상한 적용 `execute_json_http_get()` 제공 | 예외 인스턴스, REST URL·HTTP 헤더·타임아웃 | 규격화된 한국어 에러 메시지, `(dict\|None, status_code\|None, detail)` 튜플 |
| [`src/doctree/runtime_env/layout_profile_store.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/runtime_env/layout_profile_store.py) | 레이아웃 프로필 저장소 및 공용 엄격 YAML 검증기 | 중복 키 차단 `_UniqueKeySafeLoader`(`read_strict_yaml`), 공통 스키마 검증기 6종(`validate_mapping_keys`, `validate_schema_version_one`, `validate_nonempty_str`, `validate_identifier`, `validate_list`, `validate_unique_item`), 경로 탈출 차단 `_validate_safe_relative_path()`, `handcrafted` 6대 필수 디렉터리 보호(`MANDATORY_PROFILE_DIRECTORIES`), 프로필 조회(`get_layout_value`)·포맷(`yaml`/`json`/`lines`)·원자적 수정(`set`/`add`/`remove`) 수행 | `config/project_layout_profiles.yaml`, 프로필·필드·값 인자 | 검증 완료 프로필 `dict`, 직렬화 텍스트, 원자 갱신된 YAML `Path` |
| [`src/doctree/runtime_env/project_scaffolder.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/runtime_env/project_scaffolder.py) | Step 2 로컬 프로젝트 표준 구조 강제 스캐폴더 | 레이아웃 프로필과 대상 루트의 `.doctree-track.yaml` 오버라이드를 병합해 디렉터리 생성, 내장 템플릿(`_FILE_TEMPLATES`: `README.md`, `PROJECT_STRUCTURE.md`, `PRACTICE_GUIDE.md`, `scripts/{run,test,reset,locate,snippets,help}.sh`, `install.sh`, `uninstall.sh`) 렌더링 및 실행 권한(`0o755`) 부여, `.gitignore` 누락 항목 보강, 미생성 검증(`verify_project_scaffold`) 수행 | 프로필명, 대상 경로, `layout_file`, `overwrite` | `ScaffoldResult`(생성/보존 목록), `(ok: bool, missing: tuple[str, ...])`, 생성된 프로젝트 디렉터리·파일 |
| [`src/doctree/runtime_env/track_manifest.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/runtime_env/track_manifest.py) | 형제 저장소 `.doctree-track.yaml` 매니페스트 로더 | 대상 프로젝트 루트에 `.doctree-track.yaml`이 있으면 엄격 YAML 검증(`schema_version: 1`, `track`, `target_lang`, 선택 `content_langs`, `cli_entrypoint`, `docs_in_readme`, `gitignore_entries`, `runner.{compile_check,run,test}`) 후 불변 `TrackManifest` 반환 | 프로젝트 디렉터리 경로 | `TrackManifest \| None` (미존재 시 `None`, 스키마 오류 시 `ClassificationError`) |

### 4.2 도메인 2: `drive_sync/` (5개 파일)

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`src/doctree/drive_sync/__init__.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/drive_sync/__init__.py) | `drive_sync` PEP 562 지연 로딩 파사드 | `_EXPORTS`(29개 심볼)를 4개 하위 모듈에서 지연 로드해 노출 | `from doctree.drive_sync import <심볼>` | 드라이브 수집·스냅샷·동기화·정리 공개 API |
| [`src/doctree/drive_sync/drive_pdf_fetcher.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/drive_sync/drive_pdf_fetcher.py) | Google Drive API v3 읽기 전용 메타데이터 수집기 | `token.json` 로드/자동 refresh 또는 `credentials.json`(Service Account / OAuth `InstalledAppFlow`)으로 `drive.readonly` 인증, `about.get` 계정·스토리지(GiB·%) 조회, `files.list`(pageSize 1000, `trashed=false`) 페이지네이션 수집, 부모 체인 역추적으로 `folder_path` 계산(순환 방지 `visited`), PDF 판정(`is_pdf_item`) 및 NFC 정규화 | `credentials.json`, `token.json`, `GOOGLE_DRIVE_FOLDER_ID`, Google Drive API v3 응답 | 계정/쿼터 `dict \| None`, 정렬된 `list[DrivePdfRecord]` (실패 시 `DriveListError`) |
| [`src/doctree/drive_sync/snapshot_diff_tracker.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/drive_sync/snapshot_diff_tracker.py) | KST 일별 스냅샷 저장소 및 5종 변경 비교기 | 시간대 포함 시각을 KST(`UTC+9`) 날짜로 변환(`snapshot_date`), `id`·키 사전순 결정론적 JSON 원자 저장(`save_snapshot`), `count`/`records` 정합성 검증 로드(`load_snapshot_records`, `load_latest_snapshot`), `file_id` 기준 5종 변경(`added`, `removed`, `renamed`, `moved`, `content_changed`[SHA-256 우선·size 폴백]) 계산(`diff_snapshots`), 직전 스냅샷 읽기→비교→오늘 저장 오케스트레이션(`record_run`) 및 1줄 요약(`change_summary`) | `DrivePdfRecord` 시퀀스, `snapshots_dir`, `datetime` | `snapshots/YYYY-MM-DD.json`, `Changes`, `RunResult`, 한국어 변경 요약 문자열 |
| [`src/doctree/drive_sync/workspace_sync_engine.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/drive_sync/workspace_sync_engine.py) | Step 1 로컬 고속 스캔 · 3-Way 대조 · PDF 다운로드(`pull`) 엔진 | 워크스페이스 하위 `*/contents/` 자동 탐지(`discover_workspace_content_dirs`), `(size_bytes, mtime_ns)` 캐시(`.local_contents_cache.json`) 기반 고속 SHA-256 스캔(`scan_workspace_contents`), 드라이브 vs 로컬 SHA-256 3-Way 분류(`compare_drive_and_local`: `matched`/`drive_only`/`local_only`) 및 보고서 포맷(`format_sync_report`), 4단계 우선순위(`id`>`sha256`>정확이름>부분이름) 도서 해석(`resolve_drive_record_for_pull`), 파일명·경로 살균 후 `get_media` 다운로드 + SHA-256 무결성 검증 + 원자 저장(`pull_drive_pdf_to_project`) | 스냅샷 레코드, `workspace_dir`, `cache_path`, `query`/`project`/`subdir`/`output_name`, `GoogleDriveManager` | `SyncComparisonResult`, 터미널 보고서, 갱신된 `.local_contents_cache.json`, 로컬 `contents/<도서>/<도서>.pdf` |
| [`src/doctree/drive_sync/contents_organizer.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/drive_sync/contents_organizer.py) | `contents/*.pdf` 폴더 자동 정리기 (`doctree organize`) | 경로 탈출(`..`/워크스페이스 외부) 차단 프로젝트 해석(`resolve_project_dir`), `contents/` 바로 아래 놓인 PDF를 `contents/<파일명>/<파일명>.pdf`로 옮길 계획 수립 및 충돌 감지(`plan_contents_relocation`), `--apply` 시 동일 파일시스템 원자적 `Path.replace` 이동 및 로컬 해시 캐시 갱신(`apply_contents_relocation`), 미리보기/결과 보고서 생성(`format_relocation_plan`) | 프로젝트명/경로, `workspace_dir`, `cache_path` | `RelocationPlan`(`moves`/`conflicts`), 원자 이동된 PDF, 갱신된 해시 캐시, 보고서 텍스트 |

### 4.3 도메인 3: `content_taxonomy/` (5개 파일)

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`src/doctree/content_taxonomy/__init__.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/content_taxonomy/__init__.py) | `content_taxonomy` PEP 562 지연 로딩 파사드 | `_EXPORTS`(30개 심볼)를 4개 하위 모듈에서 지연 로드해 노출 | `from doctree.content_taxonomy import <심볼>` | 분류기·린터·실습 빌더·스니펫 레지스트리 API |
| [`src/doctree/content_taxonomy/category_classifier.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/content_taxonomy/category_classifier.py) | 고정 분류 트리 검증기 및 영속 `file_id` 분류기 | `category_tree.yaml`의 전역 유일 노드 ID·형제 이름 중복 금지·말단 `leaf_ids` 수집과 `content_category_map.yaml`의 유일 `file_id`·유효 말단 `category_id` 검증(`load_catalog`), 스냅샷 레코드를 오직 `file_id`(NFC 정규화)로만 배정하고 미등록 항목을 `category_id=None`으로 격리하며 `strict=True` 시 미분류 존재 시 `ClassificationError` 발생(`classify_records`) | `category_tree.yaml`, `content_category_map.yaml`, 스냅샷 레코드 목록, `strict` | `ClassificationCatalog`, `ClassificationResult`(`contents`, `unclassified`) |
| [`src/doctree/content_taxonomy/duplicate_and_naming_linter.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/content_taxonomy/duplicate_and_naming_linter.py) | 순수 함수 기반 중복·파일명 5종 린터 | 입력을 변경하지 않고 제목 정규화 키(`title_key`: NFC→`.pdf` 제거→`Copy of ` 제거→하이픈/공백 제거→소문자)를 계산해 5종 `WarningKind`(`EXACT_DUPLICATE`, `SAME_TITLE_DIFFERENT_CONTENT`, `MISSING_PDF_EXTENSION`, `COPY_OF_PREFIX`, `SURROUNDING_WHITESPACE`) 경고를 고정 종류순·경로순으로 검출(`run_checks`) | 스냅샷 레코드 `Iterable[dict]` | 정렬된 `list[CheckWarning]` |
| [`src/doctree/content_taxonomy/practice_kata_builder.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/content_taxonomy/practice_kata_builder.py) | Step 4 실습(Kata) 프레임워크 생성·보강·검증 빌더 | 언어 추론(`explicit_lang` > `.doctree-track.yaml` > 경로 키워드 > 기본 `py`), `content_data/<도서>/index.json` + 페이지 `.txt`/`.md` 기반 생성(`build_practice_katas`) 및 통합 `.txt` IR 항목 목록 기반 생성(`build_practice_katas_from_items`) 모두 지원; 각 절 폴더에 읽기 전용(`444`) `README.md`·`PITFALLS.md`·`assets/*.svg`·`.skeleton/{main,test}.*` 및 쓰기 가능(`644`) `main.*`·`test.*` 원자 생성; 기존 폴더 누락 파일 일괄 보강(`backfill_practice_pitfalls`) 및 4대 표준 파일 검증(`verify_practice_katas`) 수행 | `content_data/<도서>` 또는 IR `items`, `practice_root`, `lang`, `overwrite`, `dot_bin` | `PracticeBuildResult`, 생성/보강된 `practice/<도서>/<장>/<절>/` 패키지, `(ok, missing)` |
| [`src/doctree/content_taxonomy/snippet_registry.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/content_taxonomy/snippet_registry.py) | 코드 스니펫 추출 · SHA-256 인간 검증 레지스트리 · 블로그 내보내기 엔진 | `practice/` 하위 8개 확장자(`.py/.cpp/.cc/.c/.h/.hpp/.java/.sql`)에서 `[[snippet(...)]]` / `@snippet` 마커 블록을 파싱해 대표 심볼·SHA-256 추출(`scan_project_snippets`), `tips/snippets_registry.json`의 검증 해시와 대조해 `VERIFIED`/`PENDING_REVIEW`/`OUTDATED` 판정(`sync_snippet_registry`), 인간 검토 승인(`verify_snippet`), 터미널 보고서(`format_snippets_report`), 마크다운 대시보드 `tips/snippets.md`(`export_snippets_markdown`), YAML 프론트매터 포함 블로그 원고 `tips/posts/YYYY-MM-DD-<slug>.md`(`export_snippets_blog_posts`) 생성 | 프로젝트/`practice/` 경로, `tips/snippets_registry.json`, `target_symbol`/`reviewer`/`query` | `tuple[SnippetRecord, ...]`, `tips/snippets_registry.json`, `tips/snippets.md`, `tips/posts/*.md` |

### 4.4 도메인 4: `pdf_threat_audit/` (4개 파일)

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`src/doctree/pdf_threat_audit/__init__.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/pdf_threat_audit/__init__.py) | `pdf_threat_audit` PEP 562 지연 로딩 파사드 | `_EXPORTS`(24개 심볼)를 3개 하위 모듈에서 지연 로드해 노출 | `from doctree.pdf_threat_audit import <심볼>` | 바이트 검사기·페이지 파서·위협 인텔리전스 API |
| [`src/doctree/pdf_threat_audit/pdf_byte_inspector.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/pdf_threat_audit/pdf_byte_inspector.py) | 로컬 PDF 원시 바이트 무결성·위험 태그 정적 스캐너 | 최소 크기 8B 검사, 앞 1KiB 내 `%PDF-` 헤더 검사, 뒤 64KiB 내 `%%EOF` 종료 마커 검사, 1MiB 청크 + 64B 경계 겹침(overlap) 슬라이딩 윈도우로 6대 위험 실행 태그(`/JavaScript`, `/JS`, `/Launch`, `/EmbeddedFiles`, `/RichMedia`, `/XFA`) 정규식 탐지(`inspect_pdf_bytes`); 결과를 불변 `LocalPdfAudit`(파생 프로퍼티 `is_safe`)로 모델링 | 로컬 PDF 파일 경로 | `(valid_header: bool, valid_eof: bool, dangerous_tags: tuple[str, ...])`, `LocalPdfAudit` |
| [`src/doctree/pdf_threat_audit/threat_intel_client.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/pdf_threat_audit/threat_intel_client.py) | 위협 인텔리전스 해시 평판 조회 클라이언트 및 캐시 | PEP 544 `@runtime_checkable` `ThreatIntelProvider` 프로토콜 및 `VirusTotalClient`(VirusTotal API v3 `/files/{sha256}`, 파일 업로드 없이 해시만 조회) 구현, `.vt_cache.json` 읽기/원자적 쓰기(`load_vt_cache`/`save_vt_cache`, `ERROR` 상태는 미캐싱으로 재시도 보장), 드라이브 스냅샷 해시 일괄 감사(`audit_drive_records`) 및 로컬 PDF 해시+바이트+VT 복합 감사(`audit_local_pdfs`) 수행 | SHA-256 목록 / 드라이브 레코드 / 로컬 루트 경로, `VIRUSTOTAL_API_KEY`, `.vt_cache.json` | `VtVerdict`, 갱신된 `.vt_cache.json`, `(checked_count, flagged_list)`, `list[LocalPdfAudit]` |
| [`src/doctree/pdf_threat_audit/pdf_page_ingestor.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/pdf_threat_audit/pdf_page_ingestor.py) | Step 3 레거시 페이지별 PDF 파서 및 5대 동일성 기계 검증기 | 외부 PDF 라이브러리 없이 `/Type /Page` 청크 분할·FlateDecode `zlib` 최대 16MiB 압축폭탄 방어 해제·PDF 리터럴 디코딩 및 `.ocr`/`.ocr-cache` 폴백(`.vlm.txt`>`.ocr.txt`>`.txt`)으로 페이지별 원문 추출(`extract_raw_pdf_pages`), `*-Npage.txt`·최소 유효 PNG(`MINIMAL_PNG_BYTES`)·DOT SVG 렌더링(`parse_pdf_to_content_data`), 5대 동일성(전수 페이지, 토큰 재현율 ≥ 0.99 & 숫자/식별자 100%, 도식 개수 일치, Python AST/C++/SQL/DOT 구문, 원본 PNG+SVG 병렬 배치) 기계 검증 후 `index.json`에 `PASS`/`WARN` 성적표 기록(`verify_single_page`, `verify_content_data`) | 원본 PDF 경로, `output_dir`, `verify`, `dot_bin` | `content_data/<도서>/{index.json, *-Npage.txt, assets/*-figM.png, assets/*-diagM.svg}`, `ContentParseResult` |

### 4.5 도메인 5: `pipeline/` (8개 파일 — 신규 Stage 1~3 공통 엔진, 워킹 트리 `??`)

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`src/doctree/pipeline/__init__.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/pipeline/__init__.py) | `pipeline` PEP 562 지연 로딩 파사드 | `_EXPORTS`(106개 심볼)를 6개 Python 하위 모듈에서 지연 로드해 노출 | `from doctree.pipeline import <심볼>` | OCR·VLM·검증규칙·책 구조화·IR 코덱 API |
| [`src/doctree/pipeline/ocr_pdf.swift`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/pipeline/ocr_pdf.swift) | macOS Apple Vision + PDFKit 네이티브 고속 OCR 엔진 (Swift) | `PDFKit`으로 목차 아웃라인(`toc.json`, `TOC.md`) 추출 후 `DispatchQueue`+`DispatchSemaphore` 병렬 워커로 페이지별 `auto`/`ocr`/`text` 추출 수행; OCR 시 `CGContext`로 지정 배율(`2.5x`) 렌더링 후 `VNRecognizeTextRequest`(`ko-KR`, `en-US`, `.accurate`, `usesLanguageCorrection=false`)로 바운딩 박스 Y좌표 정렬 및 X오프셋 기반 들여쓰기 복원 | `<pdf_path> <out_dir> [--start N] [--end N] [--mode auto\|ocr\|text] [--scale F] [--workers N] [--force]` | `out_dir/{toc.json, TOC.md, page_NNNN.ocr.txt}` 및 진행률 stdout |
| [`src/doctree/pipeline/vision_ocr.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/pipeline/vision_ocr.py) | Stage 1 Apple Vision OCR 오케스트레이터 (`doctree ocr`) | `ocr_pdf.swift`를 `~/.cache/doctree/ocr_pdf`로 필요 시 `swiftc -O` 자동 컴파일(`build_ocr_binary`), 도서 PDF 해석(`resolve_book_pdf`)·서브프로세스 실행(`run_vision_ocr`), DRM 워터마크(`WATERMARK_RE`)·러닝 헤더/푸터(`is_running_header_or_footer`)·코드 행번호/원문자 콜아웃 제거(`clean_ocr_text`, `strip_code_line_numbers`), 페이지 우선순위 해석(`md`>`vlm.txt`>`ocr.txt`>`txt`, 격리 `.failed.*` 처리), 현황 집계(`get_ocr_status`), 키워드 검색(`search_ocr_text`), 단일 통합 마크다운 내보내기(`export_ocr_markdown`) 수행 | 프로젝트 경로, 도서 검색어, `OcrRunOptions` / `OcrSearchOptions` | `OcrRunResult`, `list[OcrBookStatus]`, `list[OcrSearchHit]`, `<도서>_FULL.md`, 상태 보고서 |
| [`src/doctree/pipeline/vlm_prompts.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/pipeline/vlm_prompts.py) | VLM 프롬프트 템플릿 및 블록 인지형 OCR 불일치 추출기 | Stage 1-B 평문 전사·자기교정·역추적 프롬프트, Stage 2 구조화·시각보조·자기교정 프롬프트, 1차 분류·검수 프롬프트 상수 11종 정의; VLM 마크다운과 OCR 텍스트를 블록 유형(`code`/`formula`/`table`/`figure`/`prose`)별 가중치와 광학 혼동 패턴(`detect_optical_confusion`: `0↔8`, `m↔rn`, `l↔1`, 한글 단일음절)으로 정렬·우선순위화해 상위 불일치 추출(`extract_disagreements`), 바깥 ` ```markdown ` 펜스 제거(`strip_outer_fence`), 8대 요소 JSON 파싱(`parse_elements`) 수행 | VLM 초안 마크다운, OCR 텍스트, 요소 분류 응답 JSON | 프롬프트 문자열, 우선순위 `list[Disagreement]`, 정제 마크다운, 요소 리스트 |
| [`src/doctree/pipeline/verify_rules.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/pipeline/verify_rules.py) | Stage 1-B/2/3 다언어 9대 무인 자동 판정 규칙(R1~R9) 및 IR 검증기 | 마크다운 요소 분해(`split_page_parts`), 9대 규칙 판정(`auto_verify_page`): R1 디지털 원본 앵커, R2 원본 코드 유사도, R3 OCR 고신뢰 앵커 보존, R4 읽기 순서 단조성(`compute_reading_order_metrics`: NID·Kendall τ_b·LIS·Footrule·ARD·Block Coherence), R5 워터마크/4회 이상 반복 환각 루프 검출(`has_repetition_loop`), R6 다언어 코드 구문(`ast.parse`+`symtable` 호모글리프 오타 탐지·C/Java/TS/SQL 구분자 균형·JSON 파싱), R7 표 직사각형·OCR 그라운딩, R8 LaTeX 중괄호·`\left/\right`·행렬 열 수·이항연산자 항수(`diagnose_formula_syntax`), R9 `figure`/mermaid 스키마·수치 `deplot_rnss`; 추가적으로 IR 항목 목록 필수 필드+구문 검증(`validate_ir_items`) 수행 | 후보 페이지 텍스트, OCR 원문, `PageVerifyOptions`, IR `items` 목록 | `AutoPageVerdict`(통과율·규칙별 bool·세부 `UnitTest`), `tuple[IRValidationIssue, ...]` |
| [`src/doctree/pipeline/two_stage_vlm.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/pipeline/two_stage_vlm.py) | 2단 분리 VLM 정제 파이프라인 (`doctree vlm`) | `VlmClient` 프로토콜 및 지연 로드 `GeminiVlmClient`(`google-genai`, `GEMINI_API_KEY`) 제공; 단일 페이지(`run_two_stage_page`)에서 **Stage 1-B** 이미지+OCR힌트→순수 평문 `.vlm.txt`→`sanitize_stage1b_plain_text`→Gate 1(`verify_stage1b_perception`: R1~R5+마크다운 미오염)+1회 자기교정 → **Stage 2** 시각 모호성 트리거 탐지(`detect_visual_consult_triggers`: 도해/불균일 탭표/다줄 수식일 때만 이미지 첨부)→`.md` 생성→Gate 2(`auto_verify_page`+`verify_lexical_preservation` 토큰/숫자 재현율·정밀도)→실패 시 원문 오독 판별(`classify_stage2_failure_for_escalation`) 및 1회 Stage 1-B 역추적 + Stage 2 자기교정; 도서 단위 일괄 실행(`run_two_stage_book`) 시 합격/실패 파일(`.vlm.txt`/`.vlm.failed.txt`, `.md`/`.failed.md`)과 `visual_consult_log.json` 원자 기록; 기합격 `.md`→`.vlm.txt` 역변환(`markdown_to_plain_vlm_text`) 제공 | 도서 `.ocr/` PNG 이미지 + OCR 힌트, `VlmClient`, `TwoStagePageOptions` | `TwoStagePageResult`, `TwoStageBookResult`, `page_NNNN.{vlm.txt,md}` / `.failed.*`, `visual_consult_log.json` |
| [`src/doctree/pipeline/section_ir.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/pipeline/section_ir.py) | 통합 섹션형 `.txt` IR 코덱 및 레거시 `.py` 마이그레이션 엔진 (`doctree migrate`) | `=== TAG ===` 헤더와 백슬래시 이스케이프(`_escape_ir_lines`/`_unescape_ir_lines`), 스칼라/텍스트/목록(`STEP`/`PITFALL`/`FORMULA`/`TABLE`/`FIGURE` 등)/JSON 섹션, `=== NEXT_ITEM ===` 구분자로 무손실 직렬화(`format_items_txt`)·복원(`parse_items_txt`); 도서 디렉터리 스캔(`discover_data_files`: `.txt` 우선, `.py` 폴백), 레거시 `.py` 모듈(`ITEMS`/`ITEM`/`SECTIONS` 및 `ENGINE`/`SCHEMA_FIXTURES`/`PART` 속성) 동적 로드(`load_raw_items`, `load_book_items`) 및 `.txt` 일괄 변환(`migrate_legacy_module`, `migrate_data_directory`) 수행 | `.txt` IR 문자열/파일 또는 레거시 `.py` 데이터 모듈 디렉터리 | `list[dict[str, Any]]`, 섹션형 `.txt` IR 파일, `IRMigrationReport` |
| [`src/doctree/pipeline/book_structurer.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/pipeline/book_structurer.py) | Stage 3 전사 페이지 → 섹션 `.txt` IR 구조 파서 (`doctree parse --book`) | 전사된 `.md`/`.vlm.txt`/`.ocr.txt` 페이지들에서 장/절 제목, 코드 펜스, `$$`·인라인 수식, 마크다운 표, 도해 펜스, 본문 문단을 파싱해 `ParagraphUnit` 리스트 구성(`parse_pages_into_units`, 필요 시 페이지 경계 문장 이어붙이기 지원), 원문 대비 토큰·코드·표·수식·도해 무손실 포함관계 감사(`verify_content_inclusion`), 항목 딕셔너리 변환(`format_unit_as_item`) 후 `content_data/<도서>/<도서>_<PPP>_<LL>.txt` 원자 기록(`build_book_content_data`) | 프로젝트 경로, 도서 검색어, 페이지 범위(`start`/`end`), `target_lang`, `force` | `BookParseResult`(`ContentInclusionReport` 포함), `content_data/<도서>/*.txt` IR 파일들 |

### 4.6 도메인 6: `doctree_cli/` (3개 파일) 및 17개 CLI 서브커맨드 맵

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`src/doctree/doctree_cli/__init__.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/doctree_cli/__init__.py) | `doctree_cli` PEP 562 지연 로딩 파사드 | `_EXPORTS`(22개 심볼) 지연 로딩 제공 (`command_dispatcher`의 무거운 `rich`/`google` 임포트 지연) *(참고: 최근 추가된 `cmd_organize`/`cmd_ocr`/`cmd_vlm`/`cmd_validate`/`cmd_migrate`는 `_EXPORTS` 미등재)* | `from doctree.doctree_cli import <심볼>` | CLI 커맨드 핸들러 및 렌더러 심볼 |
| [`src/doctree/doctree_cli/command_dispatcher.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/doctree_cli/command_dispatcher.py) | CLI `argparse` 파서 및 17개 서브커맨드 통합 디스패처 | `build_parser()`로 루트 옵션(`-V/--version`)과 17개 서브커맨드(및 `layout` 4개 하위 액션) 등록, `_boundary_guarded` 데코레이터로 모든 `DoctreeBoundaryError`/`OSError`/`UnicodeError`/`JSONDecodeError`를 일관된 한국어 오류(`❌ ...`)와 종료 코드 `1`로 변환, `KeyboardInterrupt`→`130`·`BrokenPipeError`→`0` 안전 종료 | `sys.argv`, `os.environ`, 설정/스냅샷/프로젝트 파일 | Rich 터미널 출력, 스냅샷·캐시·IR·실습·스니펫 산출물, 종료 코드(`0`/`1`/`130`) |
| [`src/doctree/doctree_cli/terminal_tree_renderer.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/doctree_cli/terminal_tree_renderer.py) | Rich 터미널 분류 트리 · 스토리지 대시보드 렌더러 | 공용 `console = Console()`, 로컬 PDF 감사 주의 사유 조합(`format_local_audit_reasons`), 비출력 제어문자 정화(`_single_line`) 후 16대 분야·55세부분야 고정 순서 트리(빈 분야 `(0)` 포함) 및 `[미분류·검토 대기]` 문자열 렌더링(`format_classification_summary`), 20칸 ASCII 게이지 바 포함 계정/스토리지 Rich 테이블 출력(`print_account_dashboard`) | `ClassificationResult`, `LocalPdfAudit`, `account_info: dict \| None` | UTF-8 트리 문자열, Rich 표 stdout |

#### `command_dispatcher.py`가 등록하는 17개 CLI 서브커맨드 요약

| 그룹 | 서브커맨드 | 핸들러 함수 | 핵심 호출 대상 및 입출력 |
| :--- | :--- | :--- | :--- |
| 기본/도움말 | `help [TOPIC...]` | `cmd_help` | `topic_parsers` 매핑 조회 → 전체 또는 특정 커맨드(예: `layout get`) 한글 도움말 출력 |
| 인증/상태 | `auth` / `status` | `cmd_auth` / `cmd_status` | `GoogleDriveManager` OAuth 인증·토큰 갱신 → `print_account_dashboard` 출력 |
| 스냅샷/분류 | `update [--strict]` | `cmd_update` | Drive 조회 → `classify_records` → `run_checks` → `audit_drive_records` → `record_run`(원자 저장; 오류/`--strict` 위반 시 기존 스냅샷 보존) |
| 스냅샷/분류 | `classify [--strict]` | `cmd_classify` | 완전 오프라인 스냅샷 로드 → `classify_records` → `format_classification_summary` 출력 |
| 보안/트랙감사 | `audit [--strict] [--track]` | `cmd_audit` | 드라이브 스냅샷 VT 감사 + 로컬 `*/contents/*.pdf` 바이트/VT 감사 + (`--track` 시 `.doctree-track.yaml` 스캐폴드·IR 무결성 점검) |
| 레이아웃 | `layout get\|set\|add\|remove` | `cmd_layout` | `config/project_layout_profiles.yaml` `yaml`/`json`/`lines` 조회 및 원자적 필드/항목 수정 |
| Step 1 동기화 | `sync` / `pull` / `organize` | `cmd_sync` / `cmd_pull` / `cmd_organize` | 로컬 79권 캐시 스캔·3-Way 대조(`sync`), Drive PDF 다운로드+SHA-256 검증(`pull`), `contents/*.pdf`→`contents/<도서>/` 정리(`organize [--apply]`) |
| Stage 1~3 파이프라인 | `ocr` / `vlm` / `validate` / `migrate` | `cmd_ocr` / `cmd_vlm` / `cmd_validate` / `cmd_migrate` | Apple Vision OCR 실행·현황·검색·내보내기(`ocr`), 2단 VLM 정제(`vlm`), IR 스키마·구문 검증(`validate`), 레거시 `.py`→`.txt` IR 변환(`migrate`) |
| Step 2~4 빌드 | `scaffold` / `parse` / `practice` | `cmd_scaffold` / `cmd_parse` / `cmd_practice` | 프로젝트 구조 생성/검증(`scaffold`), `--book` IR 구조화 또는 레거시 PDF 파싱+5대 검증(`parse`), `practice/` 4대 표준 파일 생성/보강/검증(`practice`) |
| 지식 자산 | `snippet` | `cmd_snippet` | `[[snippet]]`/`@snippet` 스캔·레지스트리 동기화·`--verify` 승인·`--export` 대시보드·`--export-blog` 포스트 생성 |

---

## 5. `doctree/tests/` 테스트 구조 및 34개 말단 파일 맵

`tests/`는 `src/doctree/`의 6개 도메인·24개 기능 모듈과 **정확히 1:1 대칭되는 24개 테스트 모듈**(`test_*.py`, `def test_*` **250개** + Hypothesis `@given`/`RuleBasedStateMachine` 속성·상태기계 퍼징 + `pytest-bdd` Gherkin 시나리오 5건), **6개 `__init__.py`** *(참고: `tests/pipeline/`에는 `__init__.py`가 없음)*, 그리고 **4개 선언형 테스트 명세 파일**(`.yaml` 3개, `.feature` 1개) = **총 34개 말단 파일**로 구성된다. `pyproject.toml`은 라인·분기 커버리지 <strong>100% (`fail_under = 100`)</strong>를 강제한다.

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`tests/__init__.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/__init__.py) | 최상위 테스트 패키지 마커 | `tests` 네임스페이스 초기화 (`source-header` 포함) | `pytest` 수집 | 테스트 패키지 인식 |
| [`tests/runtime_env/__init__.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/runtime_env/__init__.py) | `runtime_env` 테스트 패키지 초기화 | 도메인 테스트 패키지 마커 | `pytest` 수집 | 패키지 인식 |
| [`tests/runtime_env/test_workspace_settings.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/runtime_env/test_workspace_settings.py) | 설정·AST 아키텍처 적합성 테스트 (14 tests, Hyp 1) | `WorkspaceSettings.from_env`, 원자 쓰기, `compute_sha256`, `discover_local_pdfs`, `render_dot_to_svg`, `src/`↔`tests/` 1:1 대칭·단방향 의존성·함수 복잡도/깊이/길이 AST 적합성 검사 | 임시 디렉터리, `src/doctree` AST, `pyproject.toml` | 아키텍처 불변식 통과 여부 |
| [`tests/runtime_env/test_boundary_errors.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/runtime_env/test_boundary_errors.py) | 4대 외부 경계 예외·계약 테스트 (11 tests, Hyp 1) | 예외 계층·`coerce_boundary_error`·`execute_json_http_get` 10MiB/스킴 가드, KST 자정 1초 롤오버, APFS NFD↔NFC, 파이프 폭 30 강제개행 방지, `Ctrl+C`/`BrokenPipe`, 실제 저장소 `config/*.yaml`↔`snapshots/*.json` 계약 검증 | 경계 모의 객체, 로컬 실제 YAML/스냅샷 | 4대 경계 계약 검증 결과 |
| [`tests/runtime_env/test_layout_profile_store.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/runtime_env/test_layout_profile_store.py) | 레이아웃 프로필 저장소·상태기계 테스트 (8 tests, Hyp 3) | `_UniqueKeySafeLoader` 중복 키 차단, 경로 탈출 거부, `MANDATORY_PROFILE_DIRECTORIES` 삭제 방지, `get`/`set`/`add`/`remove` 및 `LayoutProfileStoreStateMachine` 상태기계 퍼징 | 임시 YAML, Hypothesis 연산 시퀀스 | 스키마·원자성·상태 일관성 검증 |
| [`tests/runtime_env/test_project_scaffolder.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/runtime_env/test_project_scaffolder.py) | Step 2 스캐폴더 단위·통합 테스트 (6 tests, Hyp 1) | `handcrafted`/`toolchain` 디렉터리·필수 파일·`.sh` 실행권한·`.gitignore` 동치 보강·`.doctree-track.yaml` 오버라이드·`--check` 검증 | 임시 프로젝트 디렉터리, 레이아웃 프로필 | 멱등 스캐폴딩 및 누락 검출 확인 |
| [`tests/runtime_env/test_track_manifest.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/runtime_env/test_track_manifest.py) | `.doctree-track.yaml` 로더 테스트 (3 tests) | 미존재 시 `None`, 정상 매니페스트·runner 커맨드 파싱, 스키마/타입 위반 시 `ClassificationError` 검증 | 임시 `.doctree-track.yaml` | `TrackManifest` 파싱/오류 검증 |
| [`tests/drive_sync/__init__.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/drive_sync/__init__.py) | `drive_sync` 테스트 패키지 초기화 | 도메인 테스트 패키지 마커 | `pytest` 수집 | 패키지 인식 |
| [`tests/drive_sync/drive_api_cassettes.yaml`](file:///Users/coralstay/githubs/freeride/doctree/tests/drive_sync/drive_api_cassettes.yaml) | [선언형 명세] Google Drive API v3 응답 카세트 | `about.get`(100GB/무제한 계정) 및 `files.list` 2페이지 페이지네이션·NFD 한글명·슬래시 포함 파일명·비PDF·서브트리 외 항목 페이로드 명세 | `test_drive_pdf_fetcher.py` 로드 | 오프라인 결정론적 API 응답 재현 |
| [`tests/drive_sync/test_drive_pdf_fetcher.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/drive_sync/test_drive_pdf_fetcher.py) | Drive 수집기 단위·통합 테스트 (28 tests, Hyp 1) | OAuth/서비스 계정 인증 분기, 토큰 refresh 원자 저장, `about.get` 쿼터 계산, `files.list` 페이지네이션·순환 부모·서브트리 필터·카세트 재생 검증 | `drive_api_cassettes.yaml`, 모의 Google API | `DrivePdfRecord` 및 오류 처리 검증 |
| [`tests/drive_sync/test_snapshot_diff_tracker.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/drive_sync/test_snapshot_diff_tracker.py) | 스냅샷·Diff·상태기계 테스트 (24 tests, Hyp 3) | KST 날짜 변환, 바이트 결정론적 저장, 손상 스냅샷 거부, 5종 Diff 반사성·대칭성·상호배타성 Hypothesis 퍼징 및 `SnapshotTimelineStateMachine` 검증 | 다일차 스냅샷, 쓰기 장애 주입 | 스냅샷 무결성·대수적 불변식 검증 |
| [`tests/drive_sync/test_workspace_sync_engine.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/drive_sync/test_workspace_sync_engine.py) | 3-Way 동기화·`pull`·상태기계 테스트 (8 tests, Hyp 4) | `(size, mtime_ns)` 캐시 적중/재계산, 3-Way 메타모픽 변환, `pull` 4단계 질의 우선순위 충돌·경로 살균·SHA-256 변조 차단 및 `WorkspaceSyncStateMachine` 검증 | 임시 워크스페이스, 모의 `get_media` | 동기화·다운로드·경로 보안 검증 |
| [`tests/drive_sync/test_contents_organizer.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/drive_sync/test_contents_organizer.py) | `contents/*.pdf` 정리기 테스트 (2 tests) | `plan_contents_relocation` 미리보기/충돌 감지, `apply_contents_relocation` 원자 이동·캐시 갱신, `..`/워크스페이스 외부 경로 탈출 차단 검증 | 임시 `contents/*.pdf` | `RelocationPlan` 및 보안 경계 검증 |
| [`tests/content_taxonomy/__init__.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/content_taxonomy/__init__.py) | `content_taxonomy` 테스트 패키지 초기화 | 도메인 테스트 패키지 마커 | `pytest` 수집 | 패키지 인식 |
| [`tests/content_taxonomy/test_category_classifier.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/content_taxonomy/test_category_classifier.py) | 고정 분류기 단위·속성 테스트 (23 tests, Hyp 1) | YAML 중복 키/ID·대분야 직접 배정·빈 목록 거부, 치환(Permutation) 불변성·보존 법칙·미분류 승격 메타모픽 관계·`--strict` 실패 검증 | 임시 YAML, Hypothesis 레코드 치환 | 분류 결정론·보존 법칙 검증 |
| [`tests/content_taxonomy/test_duplicate_and_naming_linter.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/content_taxonomy/test_duplicate_and_naming_linter.py) | 중복·파일명 린터 단위·메타모픽 테스트 (17 tests, Hyp 1) | 5종 `WarningKind` 검출·정렬, NFD↔NFC 정규화, 입력 무변경(순수성), 동일 SHA-256 복제 메타모픽 성질 검증 | 레코드 목록, NFD/NFC 파일명 | 린터 경고 정확성·순수성 검증 |
| [`tests/content_taxonomy/test_practice_kata_builder.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/content_taxonomy/test_practice_kata_builder.py) | Step 4 실습 빌더 단위·통합 테스트 (7 tests, Hyp 1) | `index.json` 및 `.txt` IR 양쪽 경로의 `practice/` 4대 파일·`.skeleton/`·DOT SVG 생성, 언어 추론(`.doctree-track.yaml` 포함), `backfill_practice_pitfalls`, `verify_practice_katas` 검증 | 임시 `content_data/`, IR 항목 | `PracticeBuildResult` 및 4대 파일 무결성 검증 |
| [`tests/content_taxonomy/test_snippet_registry.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/content_taxonomy/test_snippet_registry.py) | 스니펫 추출·검증·블로그 내보내기 테스트 (5 tests, Hyp 1) | `[[snippet]]`/`@snippet` 파싱, `PENDING_REVIEW`→`VERIFIED`→코드 수정 시 `OUTDATED` 상태 전이, `snippets.md` 및 `tips/posts/*.md` 생성 검증 | 다언어 소스 파일, 임시 `practice/` | 해시 검증 상태 전이·내보내기 검증 |
| [`tests/pdf_threat_audit/__init__.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/pdf_threat_audit/__init__.py) | `pdf_threat_audit` 테스트 패키지 초기화 | 도메인 테스트 패키지 마커 | `pytest` 수집 | 패키지 인식 |
| [`tests/pdf_threat_audit/http_cassettes.yaml`](file:///Users/coralstay/githubs/freeride/doctree/tests/pdf_threat_audit/http_cassettes.yaml) | [선언형 명세] VirusTotal v3 HTTP 카세트 | `/vt/files/` 엔드포인트, 필수 `x-apikey` 헤더, `200`(clean/malicious)·`401`·`404`·`429` 응답 본문 명세 | `test_threat_intel_client.py` 로컬 TCP 서버 | 실제 소켓 HTTP 통합 테스트 재현 |
| [`tests/pdf_threat_audit/test_pdf_byte_inspector.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/pdf_threat_audit/test_pdf_byte_inspector.py) | PDF 바이트 검사기 단위·경계값 테스트 (8 tests, Hyp 1) | 7B/8B 경계, 1024B 헤더 창(offset 1019 vs 1020), 64KiB EOF 창, 1MiB 청크 경계에 걸친 6대 위험 태그 분할 탐지, 주석 패딩 메타모픽 불변성 검증 | 합성 PDF 바이트열, Hypothesis 바이너리 | 바이트 스캐너 정확도·뮤테이션 내성 검증 |
| [`tests/pdf_threat_audit/test_pdf_page_ingestor.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/pdf_threat_audit/test_pdf_page_ingestor.py) | 레거시 PDF 페이지 파서·5대 검증 테스트 (8 tests, Hyp 2) | FlateDecode 압축폭탄 상한, 깨진 8진수 이스케이프, `.ocr`/`.ocr-cache` 폴백(`.vlm.txt`>`.ocr.txt`>`.txt`), DOT 이스케이프, 5대 검증 `PASS`→`WARN` 전이 검증 | 합성 PDF, 모의 `dot`, Hypothesis 문자열 | 파싱 안정성·5대 검증 정확도 확인 |
| [`tests/pdf_threat_audit/test_threat_intel_client.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/pdf_threat_audit/test_threat_intel_client.py) | 위협 인텔리전스 HTTP 통합·캐시 테스트 (7 tests, Hyp 1) | `127.0.0.1:0` 로컬 TCP HTTP 서버로 `http_cassettes.yaml` 재생, `ERROR` 미캐싱·손상 캐시 복구·드라이브/로컬 복합 감사 검증 | `http_cassettes.yaml`, 임시 캐시/PDF | 실제 소켓 통신 및 캐시 원자성 검증 |
| [`tests/pipeline/test_vision_ocr.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/pipeline/test_vision_ocr.py) | Stage 1 Apple Vision OCR 테스트 (6 tests) | `build_ocr_binary` 캐시/컴파일, `clean_ocr_text`/워터마크/행번호 제거, 페이지 우선순위·격리, `get_ocr_status`·`search_ocr_text`·`export_ocr_markdown`, CLI `organize`/`ocr` 통합 검증 | 임시 PDF/페이지 파일, 모의 `swiftc`/바이너리 | OCR 오케스트레이션·정제·검색 검증 |
| [`tests/pipeline/test_vlm_prompts.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/pipeline/test_vlm_prompts.py) | VLM 프롬프트·불일치 추출 테스트 (3 tests) | `detect_optical_confusion`, 블록별 가중치 `extract_disagreements`·`format_disagreements`, `strip_outer_fence`, `parse_elements` 검증 | 샘플 마크다운·OCR 텍스트·JSON | 광학 혼동 탐지·불일치 우선순위 검증 |
| [`tests/pipeline/test_verify_rules.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/pipeline/test_verify_rules.py) | 9대 규칙(R1~R9) 및 IR 구문 검증 테스트 (6 tests) | R1~R9 각 규칙 합격/불합격, LaTeX 수식·행렬 진단, Python AST+`symtable` 호모글리프 오타, C++/SQL/JSON 구분자 검증, `deplot_rnss`, `validate_ir_items` 검증 | 합성 페이지 마크다운, IR 항목 | 무인 자동 판정 정확성 검증 |
| [`tests/pipeline/test_two_stage_vlm.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/pipeline/test_two_stage_vlm.py) | 2단 VLM 정제 파이프라인 테스트 (5 tests) | `GeminiVlmClient` 키/패키지 가드, 평문 정제, 시각 참조 트리거 로그, `verify_lexical_preservation`, Stage 1-B 역추적·자기교정, `markdown_to_plain_vlm_text`, `run_two_stage_book` 일괄 저장 검증 | 가짜 `VlmClient`, 임시 `.ocr/` PNG+OCR | 2단 VLM 상태 전이·로그·파일 저장 검증 |
| [`tests/pipeline/test_section_ir.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/pipeline/test_section_ir.py) | 통합 섹션 `.txt` IR 코덱·마이그레이션 테스트 (4 tests) | `=== TAG ===` 라운드트립·헤더 이스케이프·`NEXT_ITEM`, 레거시 `.py`(`ITEMS`/`ITEM`/`SECTIONS`/`ENGINE`/`SCHEMA_FIXTURES`) 로드 및 `migrate_data_directory` 검증 | 샘플 IR 딕셔너리, 레거시 `.py` 모듈 | 무손실 직렬화·마이그레이션 검증 |
| [`tests/pipeline/test_book_structurer.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/pipeline/test_book_structurer.py) | Stage 3 책 구조 파서·포함관계 감사 테스트 (3 tests) | 장/절/문단/코드/수식/표/도해 파싱(`parse_pages_into_units`), 페이지 간 문장 연결, `verify_content_inclusion`, `build_book_content_data` `.txt` 생성 검증 | 임시 `.ocr/` 페이지 파일, `.doctree-track.yaml` | 구조화 파싱·재현율 감사 검증 |
| [`tests/doctree_cli/__init__.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/doctree_cli/__init__.py) | `doctree_cli` 테스트 패키지 초기화 | 도메인 테스트 패키지 마커 | `pytest` 수집 | 패키지 인식 |
| [`tests/doctree_cli/cli_golden_transcripts.yaml`](file:///Users/coralstay/githubs/freeride/doctree/tests/doctree_cli/cli_golden_transcripts.yaml) | [선언형 명세] CLI E2E 골든 트랜스크립트 15종 | 실제 `.venv/bin/doctree` 서브프로세스의 `--version`, `--help`, `help update`, `auth`/`status` 무자격증명, `classify`(정상/미분류/strict), `audit`(정상/JS감염), `update` 보존가드, `sync`, `scaffold`, `parse`, `practice` 기대 종료 코드·표준출력 명세 | `test_command_dispatcher.py` 서브프로세스 E2E | 블랙박스 CLI 입출력 계약 검증 |
| [`tests/doctree_cli/doctree_workflows.feature`](file:///Users/coralstay/githubs/freeride/doctree/tests/doctree_cli/doctree_workflows.feature) | [선언형 명세] `pytest-bdd` 한글 Gherkin 시나리오 5종 | ① 전체 `update --strict` 파이프라인, ② 다일차 Diff+린터+미분류, ③ `/JavaScript` PDF E2E 감사 차단, ④ 무자격증명 스냅샷 보존 E2E 가드, ⑤ Step 1~4(`sync`→`scaffold`→`parse`→`practice`) 통합 시나리오 명세 | `test_command_dispatcher.py` `@scenario` 바인딩 | 실행 가능한 한글 행위 명세 검증 |
| [`tests/doctree_cli/test_command_dispatcher.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/doctree_cli/test_command_dispatcher.py) | 전 CLI 서브커맨드 단위·통합·BDD·E2E 테스트 (41 tests, Hyp 4) | 17개 전 서브커맨드 핸들러, `cli_golden_transcripts.yaml` 블랙박스 E2E, `doctree_workflows.feature` BDD 5건, 오류 가드 및 종료 코드 검증 | 골든 YAML, Gherkin feature, 임시 워크스페이스 | 전 CLI 워크플로 100% 커버리지 검증 |
| [`tests/doctree_cli/test_terminal_tree_renderer.py`](file:///Users/coralstay/githubs/freeride/doctree/tests/doctree_cli/test_terminal_tree_renderer.py) | 터미널 트리·대시보드 렌더러 테스트 (4 tests, Hyp 1) | 트리 순서·빈 세부분야·미분류 포맷, 제어문자 한 줄 정화, `print_account_dashboard` 게이지 바 경계값(`0%`, `4.9%`, `5.0%`, `100%`, `125%`, 무제한) 검증 | `ClassificationResult`, `account_info` 경계값 | 터미널 출력 포맷·게이지 정밀도 검증 |

---

## 6. `freeride` 하위 7개 스캐폴딩 트랙 구조 및 파일 역할 맵

[`handcrafted-ts`](file:///Users/coralstay/githubs/freeride/handcrafted-ts), [`architecture`](file:///Users/coralstay/githubs/freeride/architecture), [`business`](file:///Users/coralstay/githubs/freeride/business), [`learning`](file:///Users/coralstay/githubs/freeride/learning), [`math`](file:///Users/coralstay/githubs/freeride/math), [`real-estate`](file:///Users/coralstay/githubs/freeride/real-estate), [`research`](file:///Users/coralstay/githubs/freeride/research) 7개 디렉터리는 **모두 `.git`이 없는 일반 디렉터리**다. 2026-10-30 시점에 `doctree scaffold handcrafted` 및 초기 스타터 실습·스니펫 동기화로 일괄 생성된 상태이며, 7개 모두 실제 PDF나 파싱 데이터 파일이 **0건**이고 동일한 **18개 말단 스캐폴딩 파일**을 공유한다.

### 6.1 7개 스캐폴딩 트랙 최하단 말단 파일 전체 트리 (`tree` 구조)

```text
~/githubs/freeride/
├── handcrafted-ts/                                  # [No .git] 18개 말단 파일 + 3쌍 빈 하위 분류 디렉터리
│   ├── .gitignore                                   # (644)
│   ├── PRACTICE_GUIDE.md                            # (644) 트랙명 치환
│   ├── PROJECT_STRUCTURE.md                         # (644) 트랙명 치환
│   ├── README.md                                    # (644) 트랙명 치환
│   ├── content_data/
│   │   ├── javascript/                              # (빈 디렉터리)
│   │   ├── react-nextjs/                            # (빈 디렉터리)
│   │   └── typescript/                              # (빈 디렉터리)
│   ├── contents/
│   │   ├── javascript/                              # (빈 디렉터리)
│   │   ├── react-nextjs/                            # (빈 디렉터리)
│   │   └── typescript/                              # (빈 디렉터리)
│   ├── practice/
│   │   └── 01_starter/
│   │       └── 01_fundamentals/
│   │           └── 01_intro/
│   │               ├── .skeleton/
│   │               │   ├── main.py                  # (444) 읽기 전용 스켈레톤 원본
│   │               │   └── test.py                  # (444) 읽기 전용 테스트 원본
│   │               ├── PITFALLS.md                  # (444) 읽기 전용 함정 체크리스트
│   │               ├── README.md                    # (444) 읽기 전용 실습 안내서
│   │               ├── main.py                      # (644) 학습자 작성 실습 파일
│   │               └── test.py                      # (644) 학습자 실행 테스트 파일
│   ├── scripts/
│   │   ├── help.sh                                  # (755)
│   │   ├── locate.sh                                # (755)
│   │   ├── reset.sh                                 # (755)
│   │   ├── run.sh                                   # (755)
│   │   ├── snippets.sh                              # (755)
│   │   └── test.sh                                  # (755)
│   └── tips/
│       ├── snippets.md                              # (644) 트랙명 치환
│       └── snippets_registry.json                   # (644)
│
├── architecture/                                    # [No .git] 18개 말단 파일 + 2쌍 빈 하위 분류 디렉터리
│   ├── .gitignore
│   ├── PRACTICE_GUIDE.md
│   ├── PROJECT_STRUCTURE.md
│   ├── README.md
│   ├── content_data/
│   │   ├── certifications/                          # (빈 디렉터리)
│   │   └── construction-management/                 # (빈 디렉터리)
│   ├── contents/
│   │   ├── certifications/                          # (빈 디렉터리)
│   │   └── construction-management/                 # (빈 디렉터리)
│   ├── practice/01_starter/01_fundamentals/01_intro/
│   │   ├── .skeleton/{main.py, test.py}
│   │   ├── PITFALLS.md
│   │   ├── README.md
│   │   ├── main.py
│   │   └── test.py
│   ├── scripts/{help.sh, locate.sh, reset.sh, run.sh, snippets.sh, test.sh}
│   └── tips/{snippets.md, snippets_registry.json}
│
├── business/                                        # [No .git] 18개 말단 파일 + 5쌍 빈 하위 분류 디렉터리
│   ├── .gitignore
│   ├── PRACTICE_GUIDE.md
│   ├── PROJECT_STRUCTURE.md
│   ├── README.md
│   ├── content_data/
│   │   ├── accounting/                              # (빈 디렉터리)
│   │   ├── health-informatics/                      # (빈 디렉터리)
│   │   ├── hotel-management/                        # (빈 디렉터리)
│   │   ├── insurance-finance/                       # (빈 디렉터리)
│   │   └── management-risk/                         # (빈 디렉터리)
│   ├── contents/
│   │   ├── accounting/                              # (빈 디렉터리)
│   │   ├── health-informatics/                      # (빈 디렉터리)
│   │   ├── hotel-management/                        # (빈 디렉터리)
│   │   ├── insurance-finance/                       # (빈 디렉터리)
│   │   └── management-risk/                         # (빈 디렉터리)
│   ├── practice/01_starter/01_fundamentals/01_intro/
│   │   ├── .skeleton/{main.py, test.py}
│   │   ├── PITFALLS.md
│   │   ├── README.md
│   │   ├── main.py
│   │   └── test.py
│   ├── scripts/{help.sh, locate.sh, reset.sh, run.sh, snippets.sh, test.sh}
│   └── tips/{snippets.md, snippets_registry.json}
│
├── learning/                                        # [No .git] 18개 말단 파일 + 5쌍 빈 하위 분류 디렉터리
│   ├── .gitignore
│   ├── PRACTICE_GUIDE.md
│   ├── PROJECT_STRUCTURE.md
│   ├── README.md
│   ├── content_data/
│   │   ├── english-vocabulary/                      # (빈 디렉터리)
│   │   ├── knowledge-management/                    # (빈 디렉터리)
│   │   ├── popular-science/                         # (빈 디렉터리)
│   │   ├── project-management/                      # (빈 디렉터리)
│   │   └── writing/                                 # (빈 디렉터리)
│   ├── contents/
│   │   ├── english-vocabulary/                      # (빈 디렉터리)
│   │   ├── knowledge-management/                    # (빈 디렉터리)
│   │   ├── popular-science/                         # (빈 디렉터리)
│   │   ├── project-management/                      # (빈 디렉터리)
│   │   └── writing/                                 # (빈 디렉터리)
│   ├── practice/01_starter/01_fundamentals/01_intro/
│   │   ├── .skeleton/{main.py, test.py}
│   │   ├── PITFALLS.md
│   │   ├── README.md
│   │   ├── main.py
│   │   └── test.py
│   ├── scripts/{help.sh, locate.sh, reset.sh, run.sh, snippets.sh, test.sh}
│   └── tips/{snippets.md, snippets_registry.json}
│
├── math/                                            # [No .git] 18개 말단 파일 + 5쌍 빈 하위 분류 디렉터리
│   ├── .gitignore
│   ├── PRACTICE_GUIDE.md
│   ├── PROJECT_STRUCTURE.md
│   ├── README.md
│   ├── content_data/
│   │   ├── analysis-topology/                       # (빈 디렉터리)
│   │   ├── discrete-logic/                          # (빈 디렉터리)
│   │   ├── engineering-numerical/                   # (빈 디렉터리)
│   │   ├── linear-algebra/                          # (빈 디렉터리)
│   │   └── statistics/                              # (빈 디렉터리)
│   ├── contents/
│   │   ├── analysis-topology/                       # (빈 디렉터리)
│   │   ├── discrete-logic/                          # (빈 디렉터리)
│   │   ├── engineering-numerical/                   # (빈 디렉터리)
│   │   ├── linear-algebra/                          # (빈 디렉터리)
│   │   └── statistics/                              # (빈 디렉터리)
│   ├── practice/01_starter/01_fundamentals/01_intro/
│   │   ├── .skeleton/{main.py, test.py}
│   │   ├── PITFALLS.md
│   │   ├── README.md
│   │   ├── main.py
│   │   └── test.py
│   ├── scripts/{help.sh, locate.sh, reset.sh, run.sh, snippets.sh, test.sh}
│   └── tips/{snippets.md, snippets_registry.json}
│
├── real-estate/                                     # [No .git] 18개 말단 파일 + 3쌍 빈 하위 분류 디렉터리
│   ├── .gitignore
│   ├── PRACTICE_GUIDE.md
│   ├── PROJECT_STRUCTURE.md
│   ├── README.md
│   ├── content_data/
│   │   ├── appraisal/                               # (빈 디렉터리)
│   │   ├── development-compensation/                # (빈 디렉터리)
│   │   └── law/                                     # (빈 디렉터리)
│   ├── contents/
│   │   ├── appraisal/                               # (빈 디렉터리)
│   │   ├── development-compensation/                # (빈 디렉터리)
│   │   └── law/                                     # (빈 디렉터리)
│   ├── practice/01_starter/01_fundamentals/01_intro/
│   │   ├── .skeleton/{main.py, test.py}
│   │   ├── PITFALLS.md
│   │   ├── README.md
│   │   ├── main.py
│   │   └── test.py
│   ├── scripts/{help.sh, locate.sh, reset.sh, run.sh, snippets.sh, test.sh}
│   └── tips/{snippets.md, snippets_registry.json}
│
└── research/                                        # [No .git] 18개 말단 파일 + 하위 분류 없음
    ├── .gitignore
    ├── PRACTICE_GUIDE.md
    ├── PROJECT_STRUCTURE.md
    ├── README.md
    ├── content_data/                                # (빈 디렉터리)
    ├── contents/                                    # (빈 디렉터리)
    ├── practice/01_starter/01_fundamentals/01_intro/
    │   ├── .skeleton/{main.py, test.py}
    │   ├── PITFALLS.md
    │   ├── README.md
    │   ├── main.py
    │   └── test.py
    ├── scripts/{help.sh, locate.sh, reset.sh, run.sh, snippets.sh, test.sh}
    └── tips/{snippets.md, snippets_registry.json}
```

### 6.2 7개 트랙 공통 디렉터리(5종) 및 말단 파일(18개) 개별 역할 · 동작 · 입출력 맵

*(대표 경로 링크는 `handcrafted-ts` 기준이며, 7개 트랙 모두 동일한 상대 경로에 위치한다. 18개 파일 중 14개는 7개 트랙 간 **바이트 단위 100% 동일**, 4개(`README.md`, `PROJECT_STRUCTURE.md`, `PRACTICE_GUIDE.md`, `tips/snippets.md`)는 1행 제목의 `<트랙명>`만 치환되어 있다.)*

| 경로 (`<track>/...`) | 권한 / 일치성 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :---: | :--- | :--- | :--- | :--- |
| [`contents/`](file:///Users/coralstay/githubs/freeride/handcrafted-ts/contents) | dir | 원본 PDF 보관 디렉터리 | `doctree pull`로 가져온 원본 PDF를 보관 (현재 7개 트랙 모두 파일 0건; `research` 제외 6개 트랙은 도메인별 빈 서브디렉터리 보유) | `doctree pull` 다운로드 PDF | `doctree parse`/`ocr`/`sync` 입력 소스 |
| [`content_data/`](file:///Users/coralstay/githubs/freeride/handcrafted-ts/content_data) | dir | PDF 파싱 중간 결과물 디렉터리 | `contents/` 하위를 1:1 미러링해 페이지별 중간 결과물·`index.json`·`assets/`를 저장할 빈 공간 (현재 파일 0건) | `doctree parse` 출력 | `doctree practice` 입력 중간 산출물 |
| [`practice/`](file:///Users/coralstay/githubs/freeride/handcrafted-ts/practice) | dir | 최종 실습(Kata) 루트 디렉터리 | 장·절별 수련 과제(`01_starter/01_fundamentals/01_intro/`) 보관 | `doctree practice` 생성물 | 학습자 실행·테스트·스니펫 추출 대상 |
| [`scripts/`](file:///Users/coralstay/githubs/freeride/handcrafted-ts/scripts) | dir | 실습 실행·검증·리셋·추적 도구 모음 | 6개 Bash 스크립트(`run`, `test`, `reset`, `locate`, `snippets`, `help`) 보관 | 사용자 CLI 호출 | 고속 실행·채점·복원·검색 결과 |
| [`tips/`](file:///Users/coralstay/githubs/freeride/handcrafted-ts/tips) | dir | 스니펫 지식 자산 보관 디렉터리 | `doctree snippet`이 생성하는 검증 레지스트리 JSON과 마크다운 대시보드 보관 | `doctree snippet` 동기화 | `snippets_registry.json`, `snippets.md` |
| [`.gitignore`](file:///Users/coralstay/githubs/freeride/handcrafted-ts/.gitignore) | `644` / 7종 동일 | 저작권·생성물 Git 추적 차단 규칙 | `/contents/`, `/content_data/`, `practice/**/README.md`, `practice/**/assets/`, `practice/**/.skeleton/` 5개 경로 무시 규칙 정의 (향후 Git 초기화 대비) | Git 추적 검사 | 원문 PDF·중간 산출물·읽기전용 가이드 추적 제외 |
| [`README.md`](file:///Users/coralstay/githubs/freeride/handcrafted-ts/README.md) | `644` / 제목만 치환 | 트랙 개요 및 1:1 미러링 규격서 | `handcrafted` 프로필 3대 핵심 폴더(`contents/`, `content_data/`, `practice/`) 역할 요약 *(2026-10-30 구버전 스캐폴드 템플릿)* | 개발자·학습자 열람 | 트랙 기본 구조 안내 |
| [`PROJECT_STRUCTURE.md`](file:///Users/coralstay/githubs/freeride/handcrafted-ts/PROJECT_STRUCTURE.md) | `644` / 제목만 치환 | 디렉터리·아키텍처 상세 규격서 | `doctree scaffold handcrafted`로 강제되는 `contents/`→`content_data/`→`practice/` 3계층 미러링 규격 서술 *(구버전 템플릿; `.opensource/`·`tips/` 미반영)* | 개발자 열람 | 프로젝트 폴더 계약 문서 |
| [`PRACTICE_GUIDE.md`](file:///Users/coralstay/githubs/freeride/handcrafted-ts/PRACTICE_GUIDE.md) | `644` / 제목만 치환 | 수련(Kata) 실습 절차 안내서 | `./scripts/{run,test,locate,snippets}.sh` 및 `PITFALLS.md` 활용 5단계 수련 워크플로 안내 *(구버전 템플릿; `reset.sh` 미기재)* | 학습자 열람 | 실습 실행·검증 매뉴얼 |
| [`practice/01_starter/01_fundamentals/01_intro/README.md`](file:///Users/coralstay/githubs/freeride/handcrafted-ts/practice/01_starter/01_fundamentals/01_intro/README.md) | `444` / 7종 동일 | 스타터 실습 읽기 전용 안내서 | `01_starter/01_fundamentals/01_intro` 목표 코드(`solve_kata() -> 42`, Python) 및 예상 출력(`PASS: 01_intro`) 제시 | 학습자 참조 | 목표 구현 명세 |
| [`practice/01_starter/01_fundamentals/01_intro/PITFALLS.md`](file:///Users/coralstay/githubs/freeride/handcrafted-ts/practice/01_starter/01_fundamentals/01_intro/PITFALLS.md) | `444` / 7종 동일 | 스타터 실습 읽기 전용 함정 체크리스트 | 4개 섹션(실패 조건·경계값, 자주 하는 실수, `.py` 성능·환경 유의사항, 디버깅 체크리스트) 제공 | 학습자 자가 점검 | 오답·경계값 누락 예방 가이드 |
| [`practice/01_starter/01_fundamentals/01_intro/main.py`](file:///Users/coralstay/githubs/freeride/handcrafted-ts/practice/01_starter/01_fundamentals/01_intro/main.py) | `644` / 7종 동일 | 스타터 실습 본문 코드 (`@snippet 01_intro`) | `solve_kata() -> int`가 `42`를 반환하고 `__main__`에서 출력; 첫 줄 `@snippet 01_intro` 마커로 `tips/` 레지스트리에 자동 등록 | `./scripts/run.sh` 실행 | 표준 출력 `42` |
| [`practice/01_starter/01_fundamentals/01_intro/test.py`](file:///Users/coralstay/githubs/freeride/handcrafted-ts/practice/01_starter/01_fundamentals/01_intro/test.py) | `644` / 7종 동일 | 스타터 실습 단위 테스트 코드 | 같은 폴더 `main.py` 파일 존재를 `assert`한 뒤 `PASS: 01_intro` 출력 | `./scripts/test.sh` 실행 | 표준 출력 `PASS: 01_intro`, 종료 코드 `0` |
| [`practice/01_starter/01_fundamentals/01_intro/.skeleton/main.py`](file:///Users/coralstay/githubs/freeride/handcrafted-ts/practice/01_starter/01_fundamentals/01_intro/.skeleton/main.py) | `444` / 7종 동일 | `main.py` 초기 상태 읽기 전용 백업 | `scripts/reset.sh` 호출 시 `../main.py`로 복사되어 실습을 초기 상태로 복원 | `scripts/reset.sh` 복사 소스 | 복원된 `main.py` (`644`) |
| [`practice/01_starter/01_fundamentals/01_intro/.skeleton/test.py`](file:///Users/coralstay/githubs/freeride/handcrafted-ts/practice/01_starter/01_fundamentals/01_intro/.skeleton/test.py) | `444` / 7종 동일 | `test.py` 초기 상태 읽기 전용 백업 | `scripts/reset.sh` 호출 시 `../test.py`로 복사되어 테스트를 초기 상태로 복원 | `scripts/reset.sh` 복사 소스 | 복원된 `test.py` (`644`) |
| [`scripts/run.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-ts/scripts/run.sh) | `755` / 7종 동일 | 실습 과제 고속 실행기 | 대상 폴더(생략 시 `practice/` 접두어 자동 보완)에서 `main.py`(`python3`), `main.cpp`(`clang++ -std=c++20 -O2`), `main.java`(`java`), `main.sql`(`cat`) 순으로 탐지 실행 *(주의: `main.ts` 분기 미구현)* | `<실습_폴더> [인자...]` | 대상 프로그램 실행 stdout/stderr 및 종료 코드 |
| [`scripts/test.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-ts/scripts/test.sh) | `755` / 7종 동일 | 실습 과제 고속 단위 채점기 | 대상 폴더에서 `test.py`, `test.cpp`, `test.java`, `test.sql`(SQL 키워드 `grep`) 순으로 탐지 실행 *(주의: `test.ts` 분기 미구현)* | `<실습_폴더>` | 테스트 채점 stdout 및 종료 코드 |
| [`scripts/reset.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-ts/scripts/reset.sh) | `755` / 7종 동일 | 실습 과제 스켈레톤 리셋 도구 | 대상 또는 하위 모든 `.skeleton/`을 찾아 내부 파일을 상위 폴더로 덮어쓰고 권한을 `644`로 복원 | `<실습_폴더_또는_상위_디렉터리>` | 초기화된 `main.*`/`test.*` 및 `초기화 완료:` 메시지 |
| [`scripts/locate.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-ts/scripts/locate.sh) | `755` / 7종 동일 | 실습·원문 역추적 네비게이터 | 인자 없음/`--tree` 시 `find practice content_data -maxdepth 4` 정렬 출력, 그 외 키워드 지정 시 `grep -rn` 재귀 검색 | `[--tree \| <키워드>]` | 트리 목록 또는 일치 파일·줄 번호 목록 |
| [`scripts/snippets.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-ts/scripts/snippets.sh) | `755` / 7종 동일 | 코드 스니펫 검색·검증 래퍼 | PATH에 `doctree`가 있으면 `exec doctree snippet "$@"`로 위임, 없으면 `grep -rn`으로 `practice/`·`tips/` 검색 폴백 | `[키워드 \| doctree snippet 옵션]` | 스니펫 상태·검증·내보내기 출력 |
| [`scripts/help.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-ts/scripts/help.sh) | `755` / 7종 동일 | 실습 명령어 치트시트 출력기 | `run.sh`, `test.sh`, `locate.sh`, `snippets.sh` 4줄 사용법 안내 출력 *(구버전 템플릿: `reset.sh` 미포함)* | 없음 | 터미널 치트시트 텍스트 |
| [`tips/snippets_registry.json`](file:///Users/coralstay/githubs/freeride/handcrafted-ts/tips/snippets_registry.json) | `644` / 7종 동일 | 스니펫 SHA-256 검증 레지스트리 | `schema_version: 1`, `practice/01_starter/01_fundamentals/01_intro/main.py::solve_kata` 1건을 `PENDING_REVIEW`(SHA-256 `523764912fce...`) 상태로 기록 | `doctree snippet` 동기화/검증 | 인간 검토 상태 영속 JSON |
| [`tips/snippets.md`](file:///Users/coralstay/githubs/freeride/handcrafted-ts/tips/snippets.md) | `644` / 제목만 치환 | 스니펫 마크다운 대시보드 | `tips/snippets_registry.json`의 `solve_kata` 1건(`PENDING_REVIEW`)을 코드 블록과 메타데이터로 렌더링한 대시보드 | `doctree snippet --export` | 사람이 열람하는 스니펫 요약 문서 |

### 6.3 7개 스캐폴딩 트랙 차이점 · 할당 도메인 · 도서 수 비교 매트릭스

*(할당 도서 수는 [`freeride/layout.yaml`](file:///Users/coralstay/githubs/freeride/layout.yaml) 표기치와 [`doctree/config/content_category_map.yaml`](file:///Users/coralstay/githubs/freeride/doctree/config/content_category_map.yaml) 실측 집계치를 모두 병기한다.)*

| 트랙 디렉터리 | Git 여부 | `contents/` ↔ `content_data/` 하위 분류 폴더 (모두 비어 있음) | 매핑 `category_tree.yaml` 세부분야 및 실측 도서 수 | `layout.yaml` 표기 도서 수 | 실측 로컬 PDF | 트랙별 고유 차이점 및 특이사항 |
| :--- | :---: | :--- | :--- | :---: | :---: | :--- |
| [`handcrafted-ts`](file:///Users/coralstay/githubs/freeride/handcrafted-ts) | 일반 디렉터리 (No `.git`) | **3쌍**: `javascript/`, `react-nextjs/`, `typescript/` | `languages.javascript-typescript` (**4권**) | 미명시 | 0 | TS/JS 트랙임에도 스타터 실습이 `main.py`/`test.py`로 생성되었고 `scripts/{run,test}.sh`에도 `.ts` 실행 분기가 없음 |
| [`architecture`](file:///Users/coralstay/githubs/freeride/architecture) | 일반 디렉터리 (No `.git`) | **2쌍**: `certifications/`, `construction-management/` | `architecture.certifications`(2) + `architecture.construction-management`(4) = **6권** | 6권 (일치) | 0 | 2개 세부분야와 하위 디렉터리가 1:1 정확히 대응 |
| [`business`](file:///Users/coralstay/githubs/freeride/business) | 일반 디렉터리 (No `.git`) | **5쌍**: `accounting/`, `health-informatics/`, `hotel-management/`, `insurance-finance/`, `management-risk/` | `business.accounting`(4) + `health-informatics`(1) + `hotel-management`(3) + `insurance-finance`(5) + `management-risk`(2) = **15권** | 13권 *(실측 +2권 드리프트)* | 0 | `layout.yaml` 표기(13권)보다 실제 배정표에 2권 더 많음 |
| [`learning`](file:///Users/coralstay/githubs/freeride/learning) | 일반 디렉터리 (No `.git`) | **5쌍**: `english-vocabulary/`, `knowledge-management/`, `popular-science/`, `project-management/`, `writing/` | `languages-human.english-vocabulary`(3) + `learning.knowledge-management`(3) + `learning.popular-science`(1) + `software.project-management`(2) + `learning.writing`(5) = **14권** | 14권 (일치) | 0 | `category_tree.yaml`의 3개 대분야(`learning`, `languages-human`, `software.project-management`)를 단일 학습 트랙에 통합 수용 |
| [`math`](file:///Users/coralstay/githubs/freeride/math) | 일반 디렉터리 (No `.git`) | **5쌍**: `analysis-topology/`, `discrete-logic/`, `engineering-numerical/`, `linear-algebra/`, `statistics/` | `mathematics.analysis-topology`(3) + `discrete-logic`(4) + `engineering-numerical`(4) + `linear-algebra`(2) + `statistics`(1) = **14권** | 13권 *(실측 +1권 드리프트)* | 0 | `layout.yaml` 표기(13권)보다 실제 배정표에 1권 더 많음 |
| [`real-estate`](file:///Users/coralstay/githubs/freeride/real-estate) | 일반 디렉터리 (No `.git`) | **3쌍**: `appraisal/`, `development-compensation/`, `law/` | `real-estate.appraisal`(9) + `development-compensation`(5) + `law`(3) = **17권** | 17권 (일치) | 0 | 7개 스캐폴딩 트랙 중 배정 도서 수 최다(17권) |
| [`research`](file:///Users/coralstay/githubs/freeride/research) | 일반 디렉터리 (No `.git`) | **0쌍** (`contents/`, `content_data/` 빈 루트만 존재) | `papers.ai-ml`(7) + `distributed-security`(3) + `numerical-algorithms`(1) + `unidentified-arxiv`(2) = **13권** | 미명시 | 0 | 7개 중 유일하게 하위 분류 폴더가 없으며, `freeride/README.md`에는 별도 `research` 프로필(`notes/`, `experiments/`)로 적혀 있으나 실제로는 `handcrafted` 프로필로 스캐폴딩됨 |

---

## 7. 실측으로 확인된 구조적 특이사항 및 문서-코드 드리프트 요약

1. **7개 스캐폴딩 트랙의 최신 `handcrafted` 프로필 충족 확인 (`2026-11-26` 해소)**: `2026-11-22` 시점에는 `.opensource/` 누락이 있었으나 `2026-11-26` 검증 기준 7개 트랙 모두 `.opensource/` 보유 및 `doctree scaffold handcrafted <path> --check` 7/7 통과를 확인했다.
2. **`research` 프로필 폐기·통합 및 `freeride/README.md` 드리프트 → ✅ 해소 완료 (`2026-11-29`, 커밋 `605a781` 푸시)**: `freeride/README.md`의 구 "로컬 8개 프로젝트"·`drive_ledger/`·폐기된 `research` 프로필 표기를 `layout.yaml` 15개 컴포넌트·`handcrafted` 통합 프로필(`.opensource/` 포함)·`doctree` 6대 도메인(`drive_sync/`·`pipeline/` 포함) 구조로 일치시켰다. *(참고: `doctree/README.md`의 구 문구는 추후 필요 시 정리 가능)*
3. **`doctree`의 신·구 파이프라인 공존 상태**: [`backlog/decisions/decision-1`](file:///Users/coralstay/githubs/freeride/doctree/backlog/decisions/decision-1%20-%20PDF%E2%86%92Markdown-%ED%8C%8C%EC%9D%B4%ED%94%84%EB%9D%BC%EC%9D%B8-%ED%8F%90%EA%B8%B0-%EB%93%9C%EB%9D%BC%EC%9D%B4%EB%B8%8C-%EB%8F%84%EC%84%9C-%EB%AA%A9%EB%A1%9D-%EB%8C%80%EC%9E%A5%EC%9C%BC%EB%A1%9C-%EC%A0%84%ED%99%98.md)은 과거 PDF→MD 파이프라인 폐기를 선언했고 일부 주석에 잔재 메모가 남아 있으나, 커밋 `74407e7` 이후 최신 Stage 0~3 파이프라인(`src/doctree/pipeline/` 8개 파일, `contents_organizer.py`, `track_manifest.py`, 신규 CLI 5종)이 정식 통합·커밋되었다.
4. **`doctree/tests/pipeline/__init__.py` 및 `doctree_cli/__init__.py` 누락 항목 → ✅ 해소 완료 (`2026-11-29`, 커밋 `b867fc7` 푸시)**: `tests/pipeline/__init__.py`를 추가하고 `doctree_cli/__init__.py`의 `_EXPORTS`에 신규 핸들러 5종(`cmd_organize`, `cmd_ocr`, `cmd_vlm`, `cmd_validate`, `cmd_migrate`)을 등록했으며 `pytest --cov`(318 passed, 100.00% 분기 커버리지)·`ruff`·`vulture`·`source-header lint` 전 게이트를 통과했다.
5. **`layout.yaml` 메타데이터 드리프트 → ✅ 해소 완료 (`2026-11-29`, 커밋 `d6c82fc` 푸시)**: `handcrafted-python`의 `repository`를 `git@github.com:coralstay/handcrafted-python.git`으로 교정하고 `business`(15권)·`math`(14권) 도서 수 표기를 실측치와 일치시켰다.
6. **전역 CLI `~/githubs/bin/doctree` 런타임 `google-genai` → ✅ 설치 완료 (`2026-11-29`)**: `doctree/.venv`에 `google-genai 3.6.1`(`[pipeline]` 선택 의존성)을 설치해 `doctree vlm` 실행 준비를 마쳤다.
