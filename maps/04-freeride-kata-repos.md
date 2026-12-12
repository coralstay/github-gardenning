# 04. freeride 수련 저장소 6종 (Kata Repositories) 구조 및 파일 역할 맵

- **작성일**: `2026-11-22`
- **상위 인덱스**: [`../README.md`](../README.md)
- **대상 경로 (100% Read-Only)**: [`~/githubs/freeride/`](file:///Users/coralstay/githubs/freeride)
  1. [`handcrafted-cpp`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp)
  2. [`handcrafted-python`](file:///Users/coralstay/githubs/freeride/handcrafted-python)
  3. [`handcrafted-java`](file:///Users/coralstay/githubs/freeride/handcrafted-java)
  4. [`databases`](file:///Users/coralstay/githubs/freeride/databases)
  5. [`devOps-LifeCycle`](file:///Users/coralstay/githubs/freeride/devOps-LifeCycle)
  6. [`coding-style-refactoring-principles`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles)
- **조사 원칙**: `git ls-files`로 확인한 **① Git 추적(Tracked) 파일**과 `.gitignore`로 분리된 **② 로컬 콘텐츠·생성물·빌드·가상환경 파일**을 엄격히 구분하고, 모든 인프라·엔진·스크립트·설정·정책 파일은 **최하단 말단 파일까지 전수** 조사해 **역할 · 동작 · 입력(In) · 출력(Out)** 4요소로 매핑함.

---

## 0. 6개 수련 저장소 종합 비교 요약

### 0.1 저장소별 규모·도메인·실행기·현황 비교

| # | 저장소 | 언어 / 런타임 | 도메인 | Git 추적 파일 | 디스크 총 파일 (`.git` 제외) | 실측 카타 / 모듈 규모 | 핵심 실행기 | Git 브랜치 · 최신 커밋 · 상태 |
| :-: | :--- | :--- | :--- | --: | --: | :--- | :--- | :--- |
| 1 | [`handcrafted-cpp`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp) | C / C++17·20·23, Shell, Python, Swift | C/C++ 명저·알고리즘·Linux TLPI/CLI/BPF/ARM | **56** | **84,506** | **2,590 카타** *(BPF/ARM 미러 제외 2,548)* · CMake 빌드 50,096 파일 | `run.sh`, `test.sh` (Fast-path GTest), `linux_run.sh`, `CMakeLists.txt` | `main` @ `e09e2ac` (`2026-11-17`) · clean (0) |
| 2 | [`handcrafted-python`](file:///Users/coralstay/githubs/freeride/handcrafted-python) | Python 3.10+, Swift, uv, pytest, ruff | 파이썬/알고리즘/데이터/DL/LLM 13권 + 자체 집필 2트랙 + VLM/OCR 2단 파이프라인 | **340** | **302,574** | **18,179 카타** *(OCR 13권 18,140 + 자체 집필 2트랙 39)* · `audit_report` 0오류 | `scripts/hc` (`handcrafted.cli`), `run.py`, `test.py`, `ocr.py` | `main` @ `691f561` (`2026-11-18`) · **dirty (11)** *(`doctree` 위임 리팩터링 중)* |
| 3 | [`handcrafted-java`](file:///Users/coralstay/githubs/freeride/handcrafted-java) | Java 25 (`--enable-preview`), Gradle 9.4/9.6, JUnit 6.0 | JLS 25 스펙 1~19장 데모·테스트 + 스타터 카타 1개 | **102** | **105** | JLS **19장** (38 main + 38 test) + `practice` **1카타** *(5대 도메인 폴더 비어 있음)* | `./gradlew test`, `scripts/run.sh`, `scripts/test.sh` | `main` @ `6277600` (`2026-11-12`) · clean (0) |
| 4 | [`databases`](file:///Users/coralstay/githubs/freeride/databases) | SQL (MySQL 8.4, PG 17, Oracle 23ai, SQLite, DuckDB), MQL (Mongo 7), Python, Shell | 6트랙 18권 DB·SQL 튜닝·자격증 + 7대 DBMS 오프라인 문서 | **323** | **1,646** | **57 카타** *(1~15권 54 추적, 16~18권 기출 3 로컬)* + `SQL-docs` 1,057 파일 | `db.sh`, `run.sh`, `test.sh`, `runner_core.py`, `compose.yaml` | `main` @ `24fe74e` (`2026-11-17`) · clean (0) |
| 5 | [`devOps-LifeCycle`](file:///Users/coralstay/githubs/freeride/devOps-LifeCycle) | Terraform 1.16+, AWS Provider 5.x, TLA+, OPA/Rego, k6 JS, Shell | AWS IaC 3계층(`modules`→`scenarios`→`live`) + TLA+ 정형 명세 + 보안/정책 CI | **1,064** | **1,232** | **36 모듈** · **30 시나리오** · **66쌍 TLA+ 명세** · **401 Backlog 태스크** · 1 Podman 카타 | `terraform`, `conftest`, `tla2tools.jar`, `k6`, `scripts/*.sh` | `main` @ `22e359b` (`2026-11-12`) · clean (0) |
| 6 | [`coding-style-refactoring-principles`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles) | TypeScript 7.x, Java 25, Python 3.14+, C++17/20, Shell | 9대 SW공학 명저 + 4대 도메인 카타 뱅크 + AI 코딩 컨텍스트 지침 | **1,617** | **3,543** | **509 카타** *(9대 명저 501 + 4-File Formula 8)* · 1,301 트리 노드 메타 | `scripts/run.sh` (4언어 통합), `scripts/test.sh`, `sync_all.sh` | `main` @ `0e124f0` (`2026-11-12`) · clean (0) |

### 0.2 6개 저장소 공통 아키텍처 패턴 (Shared `freeride` Blueprint)

```text
[원서 PDF / 공식문서] ──(macOS Vision OCR / VLM 2단)──▶ [content_data/ 메타·IR]
   (contents/, gitignore)                                  (gitignore 또는 로컬 데이터)
                                                                    │
                                                     (generate_*.py / hc generate)
                                                                    ▼
[학습자 폐쇄 루프] ◀── locate.sh/py · run.sh/py · test.sh/py · reset.sh/py ──▶ [practice/<도서>/<장>/<절>/]
       │                                                                         ├── README.md (읽기 전용 가이드, gitignore)
       │ (@snippet / [[snippet]] 태깅)                                           ├── PITFALLS.md (함정·경계조건)
       ▼                                                                         ├── main.* (학습자 타이핑 파일)
[tips/snippets.md + snippets_registry.json + posts/*.md]                         ├── test.* (단위 테스트)
  (SHA-256 코드 해시 기반 VERIFIED / PENDING_REVIEW / OUTDATED 검증)              └── .skeleton/ (초기 스켈레톤 사본, gitignore)
```

- **저작권·용량 경계 (`.gitignore`)**: 모든 저장소가 상용 도서 PDF(`contents/`), 도서 기반 중간 데이터(`content_data/`, `scripts/*_data/`), 생성된 학습 가이드(`practice/**/README.md`), 스켈레톤 백업(`practice/**/.skeleton/`), 빌드/가상환경(`cmake-build-*/`, `.venv/`, `.terraform/`)을 Git에서 배제하고 **엔진·규약·자체 집필 코드**만 버전 관리합니다.
- **표준 메타 헤더 (`.source-header.json`)**: `handcrafted-python`을 제외한 5개 저장소 루트에 동일한 `.source-header.json`이 배치되어 `dev-tools/source-header` 린트 대상과 제외 경로(`README.md`, `practice/**/main.*`, `.skeleton/**` 등)를 통일하고 있습니다.
- **`doctree` 연동**: 6개 저장소 모두 `scripts/snippets.sh`(또는 `doctree_bridge.py`)와 `PROJECT_STRUCTURE.md`를 통해 상위 오케스트레이터 [`../doctree`](file:///Users/coralstay/githubs/freeride/doctree) CLI 규약과 연동됩니다.

---

## 1. [`handcrafted-cpp`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp)

### 1.1 개요 및 Git 추적 vs 로컬 파일 분포

- **원격 저장소**: `git@github.com:coralstay/handcrafted-cpp.git` (`main` @ `e09e2ac`, `2026-11-17`, 워킹 트리 clean)
- **핵심 성격**: C/C++17·20·23, Linux 시스템 프로그래밍(TLPI·CLI·eBPF·ARM 커널), 알고리즘(큰돌 강의·종만북·Knuth TAOCP 4A) **2,590개 카타**를 선언적 메타데이터와 생성기 스크립트로 로컬에 물질화하는 C++ 수련 저장소.
- **실제 파일 분포 (Git 추적 56개 vs 디스크 84,506개)**:

| 구분 | 최상위 경로 | Git 추적 파일 | 디스크 총 파일 | 비고 |
| :--- | :--- | --: | --: | :--- |
| **① Git 추적** | `(root)` | 11 | 12 | 추적 11 + `.DS_Store` 1 |
| **① Git 추적** | `scripts/` | 41 | 52 | 추적 41 + 로컬 `generate_practice-01..03.py` 3 + `__pycache__` 8 |
| **① Git 추적** | `tips/` | 4 | 4 | 스니펫 레지스트리·해설·블로그 포스트 |
| **② 로컬 전용** | `practice/` | 0 | 17,790 | 7개 최상위 트랙 · **2,590 카타** *(미러 제외 2,548)* |
| **② 로컬 전용** | `contents/` | 0 | 16,308 | `.ocr-cache/` 5,560 · `cpp-reference/` 6,756 · `linux/` 3,951 · `googletest/` 24 · 도서 PDF 17 |
| **② 로컬 전용** | `content_data/` | 0 | 237 | 13개 Python 도서 데이터 패키지 + `__init__.py` + `__pycache__` |
| **② 로컬 전용** | `cmake-build-practice/` | 0 | 45,001 | CMake 실습 타깃 빌드 산출물(`.make`, `.cmake`, `.json`, `.ts` 등) |
| **② 로컬 전용** | `cmake-build-debug/` | 0 | 5,095 | CLion 디버그 CMake 빌드 산출물 |
| **② 로컬 전용** | `.idea/` · `external_libs/` | 0 | 10 | CLion IDE 설정 9 + `external_libs/README.md` 1 |
| **합계** | — | **56** | **84,506** | `.git/` 제외 실측치 |

### 1.2 최하단 말단 파일 포함 `tree` 구조

```text
handcrafted-cpp/                                   # [Git 추적 56개 | 디스크 84,506개]
├── .gitignore                                     # [TR] 원문·실습·데이터·빌드 제외 규칙
├── .mailmap                                       # [TR] 전역 Git 저자 매핑 안내
├── .source-header.json                            # [TR] source-header 린트 포함/제외 규칙
├── .tool-versions                                 # [TR] 의존 오픈소스(googletest v1.15.2) 명세
├── CMakeLists.txt                                 # [TR] 루트 CMake 4.3 · C++17 · GTest · 전 트랙 타깃 자동 등록
├── EXTERNAL_LIBRARIES.md                          # [TR] libc++/POSIX/GTest 심볼 3,686개 소스 줄번호 색인 (310 KB)
├── LICENSE                                        # [TR] AGPL-3.0 전문
├── PRACTICE_GUIDE.md                              # [TR] 폐쇄 루프 수련 가이드
├── PROJECT_STRUCTURE.md                           # [TR] 5대 아키텍처 원칙 및 구조 설계서
├── README.md                                      # [TR] 저장소 개요 및 퀵스타트
├── main.cpp                                       # [TR] 루트 handcrafted-cpp 실행 타깃 Hello World 진입점
├── .idea/                                         # [UN] CLion IDE 프로젝트 설정 (9파일)
├── .opensource/                                   # [UN] 오픈소스 캐시 디렉터리 (비어 있음)
├── cmake-build-debug/                             # [UN] CLion 디버그 빌드 트리 (5,095파일)
├── cmake-build-practice/                          # [UN] 전 실습 타깃 CMake 빌드 트리 (45,001파일)
├── external_libs/                                 # [UN] 외부 라이브러리 소스 심볼릭 링크 영역
│   └── README.md                                  # [UN] 외부 헤더 링크 안내
├── tips/                                          # [TR] 스니펫 레지스트리·해설·블로그 포스트 (4파일)
│   ├── snippets.md                                # [TR] @snippet 추출·검증 상태 대시보드
│   ├── snippets_registry.json                     # [TR] 스니펫별 SHA-256·검증자 영구 레지스트리
│   ├── string_split_해설.md                        # [TR] C++ 코딩테스트 string split 상세 해설
│   └── posts/
│       └── 2026-10-24-split.md                    # [TR] Jekyll/GitHub Pages 발행 스니펫 포스트
├── scripts/                                       # [TR 41 + UN 3 소스 + UN 8 pyc = 52파일]
│   ├── _init_paths.py                             # [TR] content_data·루트를 sys.path 맨 앞에 등록
│   ├── apply_file_frontmatter.py                  # [TR] practice/ 말단 파일 source-header 멱등 주입기
│   ├── audit_and_verify_all.py                    # [TR] 전 트랙 항목 전수 감사 + main.cpp 병렬 컴파일·실행 검증
│   ├── build_all.sh                               # [TR] CMake 전체 실습/테스트 타깃 일괄 빌드 검증
│   ├── cxx_wrapper.sh                             # [TR] @snippet/[[snippet]] 공백 치환 투명 컴파일러 래퍼
│   ├── generate_arm_kernel_full.py                # [TR] ARM 리눅스 커널(04_arm_kernel) 전수 생성기
│   ├── generate_bpf_full.py                       # [TR] BPF 성능 분석 도구(03_bpf_performance_tools) 전수 생성기
│   ├── generate_content_01.py                     # [TR] C언어 300제(01_c_300) 스캐폴드 생성·컴파일 검증기
│   ├── generate_content_02.py                     # [TR] 실무자 C언어 100제(02_c_100) 스캐폴드 생성기
│   ├── generate_content_03.py                     # [TR] A Tour of C++(03_tour_of_cpp) 스캐폴드 생성기
│   ├── generate_content_04.py                     # [TR] C++ STL 프로그래밍(04_cpp_stl) 스캐폴드 생성기
│   ├── generate_content_05.py                     # [TR] 고성능 C++(05_high_perf_cpp) 스캐폴드 생성기
│   ├── generate_content_06.py                     # [TR] 알고리즘 산책(06_algo_generic) 스캐폴드 생성기
│   ├── generate_content_07.py                     # [TR] Extreme C 구(stone/) 경로 생성기
│   ├── generate_content_07_full.py                # [TR] Extreme C 23장(07_extreme_c) 전수 생성기
│   ├── generate_content_08.py                     # [TR] Professional C++ 구(stone/) 경로 생성기
│   ├── generate_content_08_full.py                # [TR] Professional C++ 34장 499항목(08_prof_cpp) 전수 생성기
│   ├── generate_external_libs_index.py            # [TR] libc++·POSIX·GTest 심볼 역추적 → EXTERNAL_LIBRARIES.md
│   ├── generate_jongmanbook_full.py               # [TR] 종만북 32장 + .in/.out 케이스 전수 생성기
│   ├── generate_knuth.py                          # [TR] Knuth TAOCP 4A 7.1·7.2절(knuth) 생성기
│   ├── generate_linux_cli.py                      # [TR] Linux CLI 구(stone/) 경로 생성기
│   ├── generate_linux_cli_full.py                 # [TR] Efficient/Adventures Linux CLI 24장 전수 생성기
│   ├── generate_linux_tlpi.py                     # [TR] TLPI 구(stone/) 경로 생성기
│   ├── generate_linux_tlpi_full.py                # [TR] TLPI 1·2권 68장 전수 생성기
│   ├── generate_practice-01.py                    # [UN] 큰돌 01_문법_STL 교안 생성기 (로컬 전용)
│   ├── generate_practice-02.py                    # [UN] 큰돌 02_알고리즘_개념 교안 생성기 (로컬 전용)
│   ├── generate_practice-03.py                    # [UN] 큰돌 03_실전_문제풀이 교안 생성기 (로컬 전용)
│   ├── header_keep.py                             # [TR] 재생성 시 기존 source-header 보존 헬퍼(keep_header)
│   ├── help.sh                                    # [TR] CLI 명령어 치트시트 출력
│   ├── linux_run.sh                               # [TR] 리눅스 C/C++17·Shell 로컬/Docker 실행 래퍼
│   ├── locate.py                                  # [TR] 도서·장·절·페이지 카드/트리/JSON 위치 네비게이터
│   ├── locate.sh                                  # [TR] locate.py 셸 진입점
│   ├── man.sh                                     # [TR] 로컬 man7 리눅스 매뉴얼 오프라인 뷰어
│   ├── new_content.py                             # [TR] 신규 도서 content_data 패키지 스캐폴더 + 즉시 검증
│   ├── ocr_pdf.swift                              # [TR] macOS Apple Vision PDF→page_%04d.ocr.txt 고속 OCR
│   ├── reset.sh                                   # [TR] main.*/test.* → .skeleton/ 초기 복원
│   ├── run.sh                                     # [TR] 단일 main.cpp CMake 없이 0.1초 직접 빌드·실행
│   ├── snippets.py                                # [TR] @snippet/[[snippet]] 추출·검증·tips/블로그 발행기
│   ├── snippets.sh                                # [TR] doctree snippet 위임 또는 grep 폴백 래퍼
│   ├── sync_all.sh                                # [TR] 프론트매터·색인 일괄 동기화 마스터 파이프라인
│   ├── test.sh                                    # [TR] 단일 항목 GoogleTest(test.cpp) Fast-path 실행기
│   ├── test_apply_file_frontmatter.py             # [TR] apply_file_frontmatter.py unittest
│   ├── test_header_keep.py                        # [TR] header_keep + locate.clean_frontmatter unittest
│   ├── validate_content_data.py                   # [TR] content_data ITEMS 스키마·(선택)C++ 구문 검증기
│   └── __pycache__/                               # [UN] Python 바이트코드 캐시 (8파일)
├── content_data/                                  # [UN] 선언적 도서 데이터 패키지 (237파일)
│   ├── __init__.py                                # 패키지 표지
│   ├── content01_data/ ~ content08_data/          # C/C++ 8권별 ITEMS 데이터 모듈 (*.py + __pycache__)
│   ├── linux_data/                                # TLPI(tlpi_*.py) · CLI(cli_*.py) 데이터 모듈
│   ├── bpf_data/ & BPF-tooling/                   # BPF 성능 분석 도구 챕터 데이터 모듈 (동일 구조 미러)
│   ├── arm_kernel_data/ & arm-with-code/          # ARM 리눅스 커널 챕터 데이터 모듈 (동일 구조 미러)
│   └── c-and-cpp/ · linux/                        # 8권·4트랙 빈 미러 폴더
├── contents/                                      # [UN] 저작권 원서 PDF · 오프라인 레퍼런스 · OCR 캐시 (16,308파일)
│   ├── .ocr-cache/                                # 12개 도서/목차 OCR 캐시 + bin/ocr_pdf (5,560파일)
│   │   ├── bin/ocr_pdf                            # 컴파일된 Swift Vision OCR 바이너리
│   │   └── 01_c_300/                              # 대표 말단: page_0001.ocr.txt ~ page_0666.ocr.txt (666파일)
│   ├── c-and-cpp/01_c_300/초보자를-위한-C언어-300제.pdf  # 등 8권 PDF (8파일)
│   ├── cpp-reference/cpp-ref-book-20250209-/      # 오프라인 cppreference HTML/XML (6,756파일)
│   ├── googletest/                                # GoogleTest/GoogleMock 공식 문서 (24파일)
│   ├── linux/01_tlpi_system_programming/          # TLPI-1/2.pdf + man-pages/(3,393) + tlpi-dist/(553)
│   ├── linux/02_cli_and_shell_automation/         # Efficient/Adventures Linux CLI PDF (2파일)
│   ├── stone-lecture/{01_문법_STL,02_알고리즘_개념,03_실전_문제풀이}/*.pdf (3파일)
│   ├── jongmanbook/{종만북-1권.pdf,종만북-2권.pdf} · knuth/the-art-of-programming-4a.pdf
│   └── BPF-tooling/*.pdf · arm-with-code/{index.yaml,*.pdf} · test-ref-doc/(빈 폴더)
└── practice/                                      # [UN] 생성된 2,590 카타 작업 공간 (17,790파일)
    ├── c-and-cpp/01_c_300/                        # [대표 실물 말단 트리 ①: 표준 4파일 카타]
    │   ├── README.md                              # 도서 목차 인덱스
    │   └── 01_PART1_입문/
    │       ├── README.md                          # 섹션 목차 인덱스
    │       └── 001_C_프로그램_시작하기/
    │           ├── PITFALLS.md                    # 경계값·오답 패턴·주의사항
    │           ├── README.md                      # 개념 설명·목표 코드·실행법
    │           ├── main.cpp                       # 학습자 직접 타이핑용 구현 파일
    │           ├── test.cpp                       # GoogleTest 기반 자동 검증 파일
    │           └── .skeleton/{main.cpp,test.cpp}  # reset.sh 복원용 초기 스켈레톤 사본
    ├── c-and-cpp/07_extreme_c/01_essential_features/01_example_01/   # [대표 ②: 원서 C 공식예제 포함]
    │   └── {ExtremeC_examples_chapter1_1.c, PITFALLS.md, README.md, main.cpp, test.cpp, .skeleton/}
    ├── linux/02_cli_and_shell_automation/01_combine_commands/01_pipes_and_tee/  # [대표 ③: Shell 포함]
    │   └── {PITFALLS.md, README.md, main.cpp, script.sh, test.cpp, .skeleton/}
    ├── jongmanbook/01_problem_solving_and_contests/01_festival/      # [대표 ④: 알고스팟 공식문제]
    │   └── {Makefile, PITFALLS.md, README.md, inp, main.cpp, rockfestival.cpp, test.cpp, .skeleton/}
    └── {stone-lecture/, linux/, knuth/, BPF-tooling/, arm-with-code/}
```

### 1.3 핵심·스크립트 개별 파일 역할·동작·입출력 표

#### (1) 루트 설정·빌드·`tips/` 개별 파일 (16개 + 로컬 2종)

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`CMakeLists.txt`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/CMakeLists.txt) | CMake 4.3 루트 빌드 명세 | `stonecpp_add_practice_dir()`로 `practice/` 하위 모든 `main.cpp`·`test.cpp`를 독립 실행·GTest 타깃으로 등록, `cxx_wrapper.sh`를 전역 `RULE_LAUNCH_COMPILE`로 연결 | `main.cpp`, `practice/**/main.cpp`, `test.cpp`, `-DACTIVE_BOOK`, `.opensource/googletest` | `cmake-build-*/bin/<target>`, `<target>_test`, CTest 등록 |
| [`main.cpp`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/main.cpp) | 루트 진입점 | CLion 기본 타깃 `handcrafted-cpp`의 Hello World 출력 | 없음 | 표준출력(`Hello and welcome to C++!`, `i = 1..5`) |
| [`.tool-versions`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/.tool-versions) | 툴체인 버전 명세 | 오픈소스 의존성(`googletest v1.15.2`) 선언 | 버전 관리 툴 / 사람 | 도구 설치 기준 |
| [`.source-header.json`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/.source-header.json) | 헤더 린트 설정 | `source-header`가 검사할 포함(`**`)·제외(`README.md`, `practice/**/main.*`, `.skeleton/**` 등) 경로 정의 | `source-header` CLI | 파일 헤더 검증 범위 결정 |
| [`.gitignore`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/.gitignore) | Git 제외 정책 | 저작권 원서(`/contents/`, `/practice/`, `/content_data/`), 빌드 산출물(`cmake-build-*/`), `/external_libs/` 배제 | Git 워킹 트리 | 초경량 56파일 추적 상태 유지 |
| [`.mailmap`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/.mailmap) | 저자 신원 매핑 | Git 전역 mailmap 안내 주석 보관 | `git log` | 커밋 저자 표시 정규화 |
| [`EXTERNAL_LIBRARIES.md`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/EXTERNAL_LIBRARIES.md) | 외부 심볼 색인 | C++17 표준 헤더 110종·libc++·POSIX·GoogleTest 3,686개 심볼의 로컬 SDK 파일·줄번호 링크 보관 | `generate_external_libs_index.py` 생성물 | 개발자·에이전트 소스 역추적 참조 |
| [`README.md`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/README.md) · [`PRACTICE_GUIDE.md`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/PRACTICE_GUIDE.md) · [`PROJECT_STRUCTURE.md`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/PROJECT_STRUCTURE.md) | 저장소 가이드·설계서 | 퀵스타트, 5단계 폐쇄 루프 실습법, 5대 아키텍처 원칙 명세 | 학습자·에이전트 열람 | 워크플로·구조 이해 |
| [`LICENSE`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/LICENSE) | 라이선스 전문 | GNU AGPL-3.0 전문 명시 | 법적 고지 참조 | 라이선스 준수 기준 |
| [`tips/snippets.md`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/tips/snippets.md) | 스니펫 대시보드 | `snippets.py --export`로 추출된 C++ 스니펫 코드와 검증 상태(`VERIFIED`/`PENDING_REVIEW`/`OUTDATED`) 표시 | `snippets.py` 실행 | 마크다운 스니펫 색인 |
| [`tips/snippets_registry.json`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/tips/snippets_registry.json) | 스니펫 검증 Record | 스니펫 키별 `code_sha256`, `verified_sha256`, `reviewer`, `verified_at`, `status` JSON 저장 | `snippets.py --verify` / `--export` | 무결성 해시 비교 기준 |
| [`tips/string_split_해설.md`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/tips/string_split_해설.md) | 알고리즘 팁 노트 | C++ `std::string` split 구현 방식 및 코딩테스트 실전 주의점 해설 | 학습자 열람 | 패턴 참조 |
| [`tips/posts/2026-10-24-split.md`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/tips/posts/2026-10-24-split.md) | 블로그 발행 포스트 | `snippets.py --export-blog`가 생성한 GitHub Pages/Jekyll 호환 독립 포스트 | `tips/snippets_registry.json` + 원본 코드 | 블로그 게시용 마크다운 |
| [`external_libs/README.md`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/external_libs/README.md) *(UN)* | 외부 링크 디렉터리 안내 | 로컬 SDK·오픈소스 심볼릭 링크 생성 위치 설명 | `generate_external_libs_index.py` | 로컬 소스 탐색 보조 |

#### (2) `scripts/` 전체 개별 파일 (Git 추적 41개 + 로컬 3개 = 44개 전수)

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`scripts/run.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/run.sh) | 초고속 단일 실행기 | CMake 재구성 없이 `cxx_wrapper.sh` + `clang++/g++`로 `main.cpp` 단일 파일을 0.1초 컴파일 후 실행 | `<실습_폴더_또는_main.cpp> [인자]` | 바이너리 실행 stdout/stderr 및 종료코드 |
| [`scripts/test.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/test.sh) | 초고속 GTest 채점기 | 사전 빌드된 `libgtest_main.a` 직접 링크 Fast-path 또는 CMake 타깃 빌드로 `test.cpp` 실행 | `<실습_폴더_경로>` | GoogleTest 통과/실패 리포트 및 종료코드 |
| [`scripts/build_all.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/build_all.sh) | 전 타깃 CMake 빌드기 | `cmake -S . -B cmake-build-practice` 구성 후 모든 `main.cpp`·`test.cpp` 타깃 일괄 빌드 | `CMakeLists.txt`, `practice/**` | `cmake-build-practice/` 빌드 산출물 및 컴파일 성공/실패 |
| [`scripts/cxx_wrapper.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/cxx_wrapper.sh) | 투명 컴파일러 인터셉터 | 컴파일 대상 소스에서 `@snippet(...)` / `[[snippet]]` 태그를 동일 길이 공백으로 치환한 임시 파일로 컴파일러 호출 | `<compiler> <flags...> <src.cpp>` | 컴파일러 진단(줄번호 유지) 및 `.o`/실행파일 |
| [`scripts/linux_run.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/linux_run.sh) | 리눅스 트랙 실행 래퍼 | macOS 환경에서 Linux 전용 시스템콜/셸 예제를 로컬 또는 Linux Docker 컨테이너로 라우팅해 빌드·실행 | `practice/linux/<트랙>/<장>/<절>` | 리눅스 바이너리/셸 실행 출력 |
| [`scripts/man.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/man.sh) | 오프라인 man7 뷰어 | `contents/linux/01_tlpi_system_programming/man-pages/`에서 함수명·섹션 번호로 매뉴얼 파일 검색·표시 | `<시스템콜/함수명> [섹션 2\|3\|7]` | 터미널 페이저(`man`/`groff`) 출력 |
| [`scripts/help.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/help.sh) | CLI 치트시트 출력기 | `run.sh`, `test.sh`, `locate.sh`, `snippets.sh`, `man.sh`, `reset.sh` 사용 예제를 화면 출력 | 없음 | 터미널 도움말 텍스트 |
| [`scripts/locate.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/locate.sh) | 위치 추적 셸 진입점 | 시스템 `python3`로 `scripts/locate.py`에 인자를 그대로 전달 | `[경로\|키워드\|--tree\|--json]` | `locate.py` 출력 전달 |
| [`scripts/locate.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/locate.py) | 위치 색인 네비게이터 | 실습 경로·README 메타·트랙 매핑을 파싱해 도서·장·절·페이지 카드 박스·목차 트리·JSON 출력 (`clean_frontmatter` 포함) | 파일 경로 또는 검색 키워드, `--tree`, `--json` | 카드 박스 / 트리 / JSON stdout |
| [`scripts/reset.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/reset.sh) | 카타 초기화 도구 | 실습 폴더의 `.skeleton/main.*`·`.skeleton/test.*`를 작업 디렉터리로 덮어써 초기 스켈레톤 복원 | `<실습_폴더_경로>` | 초기화된 `main.*`, `test.*` |
| [`scripts/snippets.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/snippets.sh) | 스니펫 검색 진입점 | `doctree` 바이너리가 있으면 `doctree snippet`에 위임, 없으면 `grep` 폴백 실행 | `[키워드\|옵션]` | 스니펫 목록/상태 stdout |
| [`scripts/snippets.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/snippets.py) | 스니펫 관리자 (1,263L) | `practice/` 내 `@snippet`/`[[snippet]]` 함수·클래스를 파싱·해싱해 검색, 사람 검증(`--verify`), 마크다운/블로그 내보내기 수행 | `practice/**`, `tips/snippets_registry.json`, CLI 플래그 | `tips/snippets.md`, `tips/snippets_registry.json`, `tips/posts/*.md` |
| [`scripts/sync_all.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/sync_all.sh) | 마스터 동기화 파이프라인 | `apply_file_frontmatter.py` 등 프론트매터·색인 갱신 단계를 멱등하게 일괄 실행 | `practice/**` | 갱신된 헤더·색인 및 요약 로그 |
| [`scripts/_init_paths.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/_init_paths.py) | 임포트 경로 부트스트랩 | 저장소 루트와 `content_data/`를 `sys.path[0]`에 삽입 | 생성기 스크립트 `import _init_paths` | `content*_data` 모듈 임포트 가능 상태 |
| [`scripts/header_keep.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/header_keep.py) | 헤더 보존 도우미 | 파일 덮어쓰기 전 기존 최상단 `source-header` YAML 블록을 추출해 새 내용 앞에 무손실 재부착(`keep_header`) | 기존 파일 경로, 새 문자열 내용 | 헤더가 보존된 최종 파일 텍스트 |
| [`scripts/apply_file_frontmatter.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/apply_file_frontmatter.py) | 프론트매터 정규화기 | `practice/` 말단 파일(C/C++, Sh, Py, Md)의 구 `@file/@path/@book` 배너 제거 후 표준 `source-header` 멱등 주입 | `practice/**` | 정규화된 헤더를 가진 소스/문서 파일 |
| [`scripts/audit_and_verify_all.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/audit_and_verify_all.py) | 전 트랙 감사·검증기 | 전 도서·트랙의 필수 파일 존재 감사 + `main.cpp` 병렬 컴파일·실행 검증 | `practice/**`, 워커 수 옵션 | 트랙별 통과/실패 집계표 및 종료코드 |
| [`scripts/validate_content_data.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/validate_content_data.py) | 데이터 스키마 검증기 | `content_data/`의 `ITEMS` 필수 필드(`section_dir`, `num`, `slug`, `title`, `page`, `concept`, `target_code`) 검사 + `--compile` 시 C++ 구문 컴파일 검증 | `[도서명]`, `--compile`, `content_data/**` | 위반 리포트 및 종료코드(0/1) |
| [`scripts/new_content.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/new_content.py) | 신규 도서 스캐폴더 | 새 도서용 `content_data/<pkg>/` 표준 스키마 패키지 생성 후 `validate_content_data.py` 즉시 실행 | 도서 ID·슬러그·메타 CLI 인자 | `content_data/<pkg>/__init__.py` 등 템플릿 + 검증 결과 |
| [`scripts/generate_external_libs_index.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/generate_external_libs_index.py) | 외부 심볼 색인 생성기 | 로컬 macOS SDK·libc++·POSIX·GoogleTest 헤더를 파싱해 심볼 정의 줄번호 추출 및 `external_libs/` 심볼릭 링크 구성 | 시스템 SDK 헤더, `.opensource/googletest` | `EXTERNAL_LIBRARIES.md` (3,686 심볼), `external_libs/` |
| `scripts/ocr_pdf.swift` *(이후 [`doctree/src/doctree/pipeline/ocr_pdf.swift`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/pipeline/ocr_pdf.swift)로 통합 이관)* | macOS Vision OCR 도구 | PDFKit으로 각 페이지를 래스터화하고 Apple Vision(`VNRecognizeTextRequest`, ko/en)으로 고속 텍스트 추출 | `<pdf_path> <out_dir> [start_p] [end_p]` | `<out_dir>/page_%04d.ocr.txt` |
| [`scripts/generate_content_01.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/generate_content_01.py) ~ [`06.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/generate_content_06.py) *(6개)* | C/C++ 1~6권 생성기 | `content01_data`~`content06_data`의 `ITEMS`를 읽어 `practice/c-and-cpp/01_c_300`~`06_algo_generic`의 `README.md`·`main.cpp`·`test.cpp` 생성 및 선택적 컴파일 검증 | `content_data/content0{1..6}_data/*.py`, CLI 옵션 | `practice/c-and-cpp/0{1..6}_*/<장>/<절>/*` |
| [`scripts/generate_content_07.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/generate_content_07.py) · [`08.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/generate_content_08.py) · [`generate_linux_cli.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/generate_linux_cli.py) · [`generate_linux_tlpi.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/generate_linux_tlpi.py) *(4개)* | 구(`stone/`) 경로 생성기 | 리팩터링 전 `stone/` 경로를 대상으로 하던 초기 생성기 버전 (하위 호환·이력 보관) | `content_data/{content07,content08,linux}_data/*.py` | 구 `stone/` 계층 스캐폴드 |
| [`scripts/generate_content_07_full.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/generate_content_07_full.py) | Extreme C 전수 생성기 | Extreme C 23장 및 원서 C 공식 예제까지 `practice/c-and-cpp/07_extreme_c/`로 123카타 전수 생성 | `content_data/content07_data/*.py` + 공식 C 소스 | `practice/c-and-cpp/07_extreme_c/**` (1,287파일) |
| [`scripts/generate_content_08_full.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/generate_content_08_full.py) | Prof C++ 전수 생성기 | Professional C++ 6th 34장 공식 예제·연습문제 499카타를 `practice/c-and-cpp/08_prof_cpp/`로 생성 | `content_data/content08_data/*.py` + 공식 예제 | `practice/c-and-cpp/08_prof_cpp/**` (4,252파일) |
| [`scripts/generate_linux_tlpi_full.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/generate_linux_tlpi_full.py) | TLPI 68장 전수 생성기 | TLPI 1·2권 68장(공식 예제+연습문제 510카타)을 `practice/linux/01_tlpi_system_programming/`으로 생성 | `content_data/linux_data/tlpi_*.py`, `contents/linux/.../tlpi-dist/` | `practice/linux/01_tlpi_system_programming/**` (3,125파일) |
| [`scripts/generate_linux_cli_full.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/generate_linux_cli_full.py) | Linux CLI 24장 전수 생성기 | Efficient/Adventures Linux CLI 24장 46카타(`main.cpp`+`script.sh`+`test.cpp`) 생성 | `content_data/linux_data/cli_*.py` | `practice/linux/02_cli_and_shell_automation/**` (347파일) |
| [`scripts/generate_bpf_full.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/generate_bpf_full.py) | BPF 트랙 전수 생성기 | BPF 성능 분석 도구 18장 26카타 생성 | `content_data/bpf_data/*.py` | `practice/linux/03_bpf_performance_tools/**` (157파일) |
| [`scripts/generate_arm_kernel_full.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/generate_arm_kernel_full.py) | ARM 커널 전수 생성기 | 코드로 알아보는 ARM 리눅스 커널 9장 16카타 생성 | `content_data/arm_kernel_data/*.py` | `practice/linux/04_arm_kernel/**` (97파일) |
| [`scripts/generate_jongmanbook_full.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/generate_jongmanbook_full.py) | 종만북 32장 전수 생성기 | 종만북 32장 94문제 + 알고스팟 공식 소스·`Makefile`·`.in`/`.out`/`inp` 테스트베드 생성 | 종만북 메타데이터 + 공식 소스/입출력 | `practice/jongmanbook/**` (1,007파일) |
| [`scripts/generate_knuth.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/generate_knuth.py) | Knuth TAOCP 4A 생성기 | TAOCP Vol 4A 7.1·7.2절 조합 알고리즘 13카타 및 타 트랙 교차 참조 생성 | 내장 13개 조합 알고리즘 명세 | `practice/knuth/**` (79파일) |
| [`scripts/generate_practice-01.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/generate_practice-01.py) ~ [`03.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/generate_practice-03.py) *(UN, 3개)* | 큰돌 강의 교안 생성기 | 01 문법/STL(182), 02 알고리즘 개념(67), 03 실전 문제풀이(160) 타이핑 스켈레톤 생성 *(교안 원문 포함으로 gitignore)* | 내장 교안 절/문제 데이터 | `practice/stone-lecture/{01,02,03}_*/**` (2,498파일) |
| [`scripts/test_apply_file_frontmatter.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/test_apply_file_frontmatter.py) | 프론트매터 단위 테스트 | `apply_file_frontmatter.py`의 옛 배너 제거·`source-header` 변환·멱등성·린트 통과 검증 (`unittest`) | 임시 파일 픽스처 | 테스트 통과/실패 결과 |
| [`scripts/test_header_keep.py`](file:///Users/coralstay/githubs/freeride/handcrafted-cpp/scripts/test_header_keep.py) | 헤더 보존 단위 테스트 | `header_keep.keep_header`의 바이트 단위 보존·멱등성 및 `locate.clean_frontmatter` 검증 (`unittest`) | 임시 마크다운/코드 픽스처 | 테스트 통과/실패 결과 |

#### (3) 로컬 대량 말단 파일 유형별 역할·동작·입출력

| 경로 패턴 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| `practice/<트랙>/<도서>/<장>/<절>/main.cpp` | 학습자 타이핑 구현 파일 | 학습자가 README 목표를 보고 직접 타이핑; `run.sh` 또는 CMake 타깃으로 컴파일·실행 | stdin / 인자 | 콘솔 stdout / 종료코드 |
| `practice/<트랙>/<도서>/<장>/<절>/test.cpp` | GoogleTest 단위 테스트 | `TEST(...)` 매크로로 구현 동작·경계값 검증; `test.sh` 또는 `ctest`로 실행 | `main.cpp` 또는 독립 테스트 대상 | GTest PASS/FAIL 리포트 |
| `practice/<트랙>/<도서>/<장>/<절>/README.md` | 항목별 학습 가이드 | 책 출처·페이지·핵심 개념·목표 코드·실행 명령 제공 (`locate.py` 파싱 소스) | `generate_*.py` 출력 | 학습자 안내 및 `locate.py` 색인 |
| `practice/<트랙>/<도서>/<장>/<절>/PITFALLS.md` | 함정·경계조건 체크리스트 | 오답 패턴·UB(Undefined Behavior)·메모리/성능 함정 정리 | `doctree practice` 또는 생성기 | 디버깅·복습 체크리스트 |
| `practice/**/.skeleton/{main.cpp,test.cpp}` | 초기 스켈레톤 백업 | `reset.sh` 실행 시 학습자 수정본을 초기 상태로 되돌리는 원본 사본 | 생성기 초기 출력 | `reset.sh` 복원 소스 |
| `practice/jongmanbook/**/{Makefile,inp,*.in,*.out,*.cpp}` | 알고스팟 문제 테스트베드 | 종만북 원서 공식 풀이 코드와 입출력 케이스 파일 제공 | `make` / `run.sh` | 공식 정답 대조 결과 |
| `practice/linux/02_cli_and_shell_automation/**/script.sh` | 리눅스 CLI 셸 실습 파일 | 파이프라인·필터·프로세스 자동화 셸 스크립트 실습 | `linux_run.sh` / bash | 셸 명령 실행 출력 |
| `contents/.ocr-cache/<도서>/page_%04d.ocr.txt` | 페이지별 OCR 텍스트 캐시 | `ocr_pdf.swift`가 추출한 원서 페이지 텍스트(총 5,559쪽) | `contents/**/*.pdf` | 목차·예제 추출 입력 |
| `content_data/<pkg>/*.py` | 선언적 도서 `ITEMS` 데이터 | 장/절/번호/페이지/개념/`target_code` 딕셔너리 리스트 정의 | 수작업/OCR 정제 | `generate_*.py` · `validate_content_data.py` 입력 |

### 1.4 트랙·도서 전수 목록 및 카타/파일 분포 (`practice/`)

| 트랙 | 도서/하위 디렉터리 | 카타 수 (`.skeleton` 제외) | 디스크 파일 수 | CMake 타깃 접두사 |
| :--- | :--- | --: | --: | :--- |
| **큰돌 강의** (`stone-lecture`) | `01_문법_STL` | 182 | 1,106 | `stone_lec01` |
| **큰돌 강의** (`stone-lecture`) | `02_알고리즘_개념` | 67 | 424 | `stone_lec02` |
| **큰돌 강의** (`stone-lecture`) | `03_실전_문제풀이` | 160 | 968 | `stone_lec03` |
| **C/C++ 8대 명저** (`c-and-cpp`) | `01_c_300` (초보자를 위한 C언어 300제) | 315 | 1,897 | `book01` |
| **C/C++ 8대 명저** (`c-and-cpp`) | `02_c_100` (실무자를 위한 C언어 100제) | 100 | 606 | `book02` |
| **C/C++ 8대 명저** (`c-and-cpp`) | `03_tour_of_cpp` (A Tour of C++ 3rd) | 113 | 695 | `book03` |
| **C/C++ 8대 명저** (`c-and-cpp`) | `04_cpp_stl` (C++ STL 프로그래밍) | 100 | 611 | `book04` |
| **C/C++ 8대 명저** (`c-and-cpp`) | `05_high_perf_cpp` (고성능을 위한 C++) | 80 | 492 | `book05` |
| **C/C++ 8대 명저** (`c-and-cpp`) | `06_algo_generic` (알고리즘 산책) | 104 | 640 | `book06` |
| **C/C++ 8대 명저** (`c-and-cpp`) | `07_extreme_c` (Extreme C) | 123 | 1,287 | `book07` |
| **C/C++ 8대 명저** (`c-and-cpp`) | `08_prof_cpp` (Professional C++ 6th) | 499 | 4,252 | `book08` |
| **Linux** (`linux`) | `01_tlpi_system_programming` (TLPI 1·2권) | 510 | 3,125 | `linux_tlpi` |
| **Linux** (`linux`) | `02_cli_and_shell_automation` (Linux CLI 2권) | 46 | 347 | `linux_cli` |
| **Linux** (`linux`) | `03_bpf_performance_tools` (BPF 성능 분석 도구) | 26 | 157 | *(직접 실행)* |
| **Linux** (`linux`) | `04_arm_kernel` (코드로 알아보는 ARM 리눅스 커널) | 16 | 97 | *(직접 실행)* |
| **알고리즘 고전** | `jongmanbook` (종만북 1·2권, 32장) | 94 | 1,007 | `jongman` |
| **알고리즘 고전** | `knuth` (TAOCP Vol 4A 7.1~7.2) | 13 | 79 | `knuth` |
| **상위 미러** | `BPF-tooling` · `arm-with-code` | 26 + 16 | 157 + 97 | `linux/03`, `04`와 동일 |
| **합계** | **17개 디렉터리 (미러 2 포함)** | **2,590 *(순수 2,548)*** | **17,790** | — |

---

## 2. [`handcrafted-python`](file:///Users/coralstay/githubs/freeride/handcrafted-python)

### 2.1 개요 및 Git 추적 vs 로컬 파일 분포

- **원격 저장소**: `git@github.com:coralstay/handcrafted-python.git` (`main` @ `691f561`, `2026-11-18`)
- **현재 워킹 트리 상태 (Dirty 11건)**: `doctree` 파이프라인 공통화 리팩터링이 진행 중임.
  - 수정(`M`, 8개): `scripts/handcrafted/{catalog,ingest,loader,schema,structurer,two_stage_vlm,verify_rules,vlm_prompts}.py` (`doctree.pipeline.*` 위임 어댑터화)
  - 삭제(`D`, 2개): `scripts/ocr_pdf`, `scripts/ocr_pdf.swift` (`doctree`로 이관)
  - 미추적(`??`, 1개): `.doctree-track.yaml`
- **302,574개 디스크 파일의 실제 정체**: 단순 도서 파일이 아니라 **① 13권 원서 PDF의 2단 VLM 전사 아티팩트(7,344쪽 × 4종 = 29,232+)** + **② 15권 18,179개 문항의 섹션 IR(`.txt`) 및 바이트코드 캐시(36,421)** + **③ 문항별 1:1 생성기 스크립트(18,179)** + **④ 생성된 18,179개 카타(163,906)** + <strong>⑤ `.venv`(33,071) & `.ruff_cache`(18,773)</strong>가 합쳐진 대규모 로컬 파이프라인 결과물입니다.

| 구분 | 최상위 경로 | Git 추적 파일 | 디스크 총 파일 | 실측 구성 |
| :--- | :--- | --: | --: | :--- |
| **① Git 추적** | `(root)` | 6 | 9 | 추적 6 + 로컬 `.doctree-track.yaml`, `.env`, `audit_report.txt` |
| **① Git 추적** | `scripts/` | 100 | 18,314 | 추적: 최상위 CLI 20 + `handcrafted/` 39 + `tests/` 2 + 자체 집필 2트랙 39; 로컬: 13권 개별 생성기 18,140 + `.build`/`.egg-info`/`__pycache__` |
| **① Git 추적** | `practice/` | 156 | 163,906 | 추적: 자체 집필 2트랙(72+84=156); 로컬: OCR 13권 18,140카타 + `README.md`/`.skeleton/`/`__pycache__` |
| **① Git 추적** | `sample/` | 76 | 2,808 | 추적: 9개 라운드 리포트/매니페스트/결과 JSON + `FINAL_EXPERIMENT_REPORT.md` 2종; 로컬: 라운드별 `pages/` PNG/PDF/중간산출물 |
| **① Git 추적** | `tips/` | 2 | 2 | `snippets.md`, `snippets_registry.json` |
| **② 로컬 전용** | `content_data/` | 0 | 36,421 | 15권 섹션 IR `.txt` **18,179** + 도서 `.py` 15 + `__pycache__/*.pyc` **18,227** |
| **② 로컬 전용** | `contents/` | 0 | 29,265 | PDF 13 + `.ocr.txt` 7,344 + `.vlm.txt` 7,344 + `.md` 7,344 + `.eval.json` 7,200 + CPython/PyTorch/NumPy C헤더 19 + `_audit_20_passes_report.json` 1 |
| **② 로컬 전용** | `.venv/` · `.ruff_cache/` · `.pytest_cache/` | 0 | 51,849 | `.venv/` 33,071 + `.ruff_cache/` 18,773 + `.pytest_cache/` 5 |
| **합계** | — | **340** | **302,574** | `.git/` 제외 실측치 |

### 2.2 최하단 말단 파일 포함 `tree` 구조

```text
handcrafted-python/                                # [Git 추적 340개 | 디스크 302,574개]
├── .doctree-track.yaml                            # [UN] doctree 트랙 매니페스트(schema v1, runner/gitignore 규약)
├── .env                                           # [UN] Gemini/vLLM API 키 등 로컬 환경변수
├── .gitignore                                     # [TR] 상용 원서 13권 제외 · 자체 집필 *-핸드크래프티드만 허용
├── LICENSE                                        # [TR] AGPL-3.0 전문
├── README.md                                      # [TR] 전체 파이프라인·SOTA 검증 방법론·CLI 가이드 (193 KB)
├── audit_report.txt                               # [UN] 15권 18,179항목 전수 감사 성적표 (전 항목 0오류)
├── pyproject.toml                                 # [TR] setuptools 패키지 · hc 엔트리포인트 · pytest/ruff 설정
├── uv.lock                                        # [TR] uv 의존성 잠금 파일 (785 KB)
├── 실험방법참고.md                                  # [TR] CVPR/ACL/SOTA 82편 논문 ↔ 코드 3중 추적 매핑서 (77 KB)
├── .venv/ · .ruff_cache/ · .pytest_cache/         # [UN] 가상환경(33,071) · 린트캐시(18,773) · pytest캐시(5)
├── tips/                                          # [TR] 스니펫 레지스트리 (2파일)
│   ├── snippets.md                                # [TR] 스니펫 목록 문서
│   └── snippets_registry.json                     # [TR] 스니펫 해시 레지스트리
├── scripts/                                       # [TR 100 + UN 18,214 = 18,314파일]
│   ├── hc                                         # [TR] 통합 CLI 셸 진입점 (`handcrafted.cli:main`)
│   ├── apply_file_frontmatter.py                  # [TR] 프론트매터 배너 동기화 CLI 래퍼
│   ├── audit_and_verify_all.py                    # [TR] practice/ 전수 감사·ruff·pytest CLI 래퍼
│   ├── generate.py                                # [TR] 실습 패키지 생성 CLI 래퍼 (`generate_all.py`와 동형)
│   ├── generate_all.py                            # [TR] 전 도서 실습 패키지 및 개별 scripts 생성 CLI 래퍼
│   ├── generate_external_libs_index.py            # [TR] import 모듈 소스 색인 CLI 래퍼
│   ├── help.py                                    # [TR] `hc help` 치트시트 래퍼
│   ├── locate.py                                  # [TR] `hc locate` 위치 색인·검색 래퍼
│   ├── new_content.py                             # [TR] `hc new` 신규 도서/예제 스캐폴딩 래퍼
│   ├── ocr.py                                     # [TR] PDF OCR·VLM·검색·내보내기·목차 전용 CLI
│   ├── ocr_pdf · ocr_pdf.swift                    # [TR→D] 워킹트리에서 삭제됨(doctree로 이관)
│   ├── reset.py                                   # [TR] `hc reset` .skeleton 복원 래퍼
│   ├── run.py                                     # [TR] `hc run` 단일 main.py 실행 래퍼
│   ├── sample.py.legacy                           # [TR] 구형 단일패스 표본 실험 CLI (비활성 보관)
│   ├── sample_render.swift                        # [TR] PDFKit+CoreGraphics 표본 페이지 PDF/PNG 일괄 렌더러
│   ├── snippets.py                                # [TR] `hc snippets` doctree 스니펫 연동 래퍼
│   ├── sync_all.py                                # [TR] 5단계 파이프라인 원자적·멱등 동기화 (`hc sync`)
│   ├── test.py                                    # [TR] `hc test` pytest 실행 래퍼
│   ├── validate_content_data.py                   # [TR] `content_data` 스키마·실행 검증 CLI 래퍼
│   ├── handcrafted/                               # [TR 39개 전체 모듈 | 5개 도메인 계층 + legacy 4종]
│   │   ├── __init__.py                            # [TR] 5계층 패키지 구조 문서화 표지
│   │   ├── __main__.py                            # [TR] `python3 -m handcrafted` 진입점
│   │   ├── paths.py                               # [TR] [계층1] 프로젝트 루트 Layout 및 표준 경로 해석
│   │   ├── atomic.py                              # [TR] [계층1] 표준 종료코드(0/1/2/3/130) · tmp+fsync+replace 원자 쓰기
│   │   ├── ingest.py                              # [TR,M] [계층2] Vision OCR·노이즈 정제·검색 어댑터(`doctree` 위임)
│   │   ├── vlm_prompts.py                         # [TR,M] [계층2] VLM 프롬프트·OCR 불일치 구간 추출(`doctree` 위임)
│   │   ├── vlm.py                                 # [TR] [계층2] Gemini/vLLM HTTP·지수백오프·Logprobs 클라이언트
│   │   ├── vlm_pipeline.py                        # [TR] [계층2] 프로덕션 2단 전사·9규칙·자기교정·격리 파이프라인
│   │   ├── benchmark.py                           # [TR] [계층3] CVPR/ICDAR 문서 채점(CER, NED, BLEU-4, TEDS, GriTS)
│   │   ├── verify_rules.py                        # [TR,M] [계층3] 9대 무인 자동 판정 규칙(R1~R9, DePlot RNSS) 어댑터
│   │   ├── stats.py                               # [TR] [계층3] 집단순차검정·마팅게일 CS·PPI++·복합표본 추론(무의존)
│   │   ├── sampling.py                            # [TR] [계층3] 층화 비례배분·SHA-256 결정론적 순열 비복원 표본추출
│   │   ├── copyrisk.py                            # [TR] [계층3] 5대 합성 오류 주입·모달리티 충돌(Copy-Risk) 측정
│   │   ├── evaluate.py                            # [TR] [계층3] GT 대비 다중 엔진 통계 집계 및 보고서 렌더러
│   │   ├── two_stage_vlm.py                       # [TR,M] [계층4] Stage 1-B(.vlm.txt)→Stage 2(.md) 단일페이지 오케스트레이터
│   │   ├── exp_two_stage.py                       # [TR] [계층4] 2단 분리 대응표본 실험기(run|score) · 최종보고서 생성
│   │   ├── exp_round0.py.legacy                   # [TR] [계층4-비활성] 구 0라운드 Copy-Risk 파일럿 실험기
│   │   ├── exp_round0_flash.py.legacy             # [TR] [계층4-비활성] 구 0라운드 Flash 전용 복사본
│   │   ├── exp_round0_pro.py.legacy               # [TR] [계층4-비활성] 구 0라운드 Pro 전용 복사본
│   │   ├── exp_rounds.py.legacy                   # [TR] [계층4-비활성] 구 1~30라운드 집단순차 실험 오케스트레이터
│   │   ├── sample_cli.py.legacy                   # [TR] [계층4-비활성] 구 표본 실험 CLI 파서
│   │   ├── catalog.py                             # [TR,M] [계층5] contents·content_data·practice 도서 카탈로그 탐색
│   │   ├── loader.py                              # [TR,M] [계층5] `.txt` IR / 레거시 `.py` 동적 로더(`doctree` 위임)
│   │   ├── schema.py                              # [TR,M] [계층5] ITEMS 스키마 검증·정규화·구문 검사
│   │   ├── structurer.py                          # [TR,M] [계층5] Stage 3 문서 구조화 파서·R→Python 합성(`doctree` 위임)
│   │   ├── context_exercises.py                   # [TR] [계층5] 도서 문맥·수식·표 맞춤형 실습 코드 합성 라이브러리
│   │   ├── courseware_audit_20.py                 # [TR] [계층5] 전 도서(15권·18,179문항) 20회 맥락 정합성 감사·교정 엔진
│   │   ├── newbook.py                             # [TR] [계층5] 새 도서/예제 스캐폴더 + 24대 R→Python 결정론적 변환기
│   │   ├── masters.py                             # [TR] [계층5] 파이썬 대가·PEP 원문 링크 기반 맥락별 조언 매칭 엔진
│   │   ├── render.py                              # [TR] [계층5] README.md·main.py·test_main.py 마크다운/코드 렌더러
│   │   ├── generator.py                           # [TR] [계층5] practice/ 원자적 패키지 생성기(기존 학습자 코드 보존)
│   │   ├── frontmatter.py                         # [TR] [계층5] @file/@path/@book 배너 주입·정규화
│   │   ├── extlibs.py                             # [TR] [계층5] import 모듈 실제 소스 경로 역추적 → EXTERNAL_LIBRARIES.md
│   │   ├── runner.py                              # [TR] [계층5] main.py 실행·pytest 채점·.skeleton 복원 실행기
│   │   ├── locate.py                              # [TR] [계층5] 원천 ITEMS 기반 실습 위치 검색·목차 트리
│   │   ├── audit.py                               # [TR] [계층5] practice/ 구문·ruff·pytest 전수 감사 엔진
│   │   ├── docs.py                                # [TR] [계층5] 오프라인 pydoc 문서 조회(`hc doc`)
│   │   ├── doctree_bridge.py                      # [TR] [계층5] 외부 `doctree` CLI 호출 브리지(practice/snippet)
│   │   └── cli.py                                 # [TR] [계층5] 최상위 통합 `hc` 서브커맨드 라우터(19개 명령)
│   ├── tests/                                     # [TR] 패키지 단위·E2E 테스트 (2파일 + __pycache__)
│   │   ├── test_handcrafted.py                    # [TR] handcrafted 패키지 단위·통합 unittest (1,036L)
│   │   └── test_scenarios.py                      # [TR] 13대 실행 시나리오 E2E 검증 unittest (460L)
│   ├── CPython-앤-AI-툴콜링-핸드크래프티드/          # [TR] 자체 집필 트랙 개별 생성기 18개 (`*_NNN_01.py`)
│   ├── 파이토치-넘파이-판다스-사이킷런-핸드크래프티드/ # [TR] 자체 집필 트랙 개별 생성기 21개 (`*_NNN_01.py`)
│   └── <OCR 원서 13권 각 폴더>/                    # [UN] 문항별 1:1 개별 생성기 18,140개 (예: flunt-python_001_01.py)
├── sample/                                        # [TR 76 + UN 2,732 = 2,808파일] VLM 2단 대응표본 실험실
│   ├── FINAL_EXPERIMENT_REPORT.md                 # [TR] 100쪽(flash_round1~5) 2단 분리 대응표본 최종 성적표
│   ├── FINAL_EXPERIMENT_REPORT.md.legacy          # [TR] 구 단일패스 실험 보고서 보존본
│   ├── reports/{two_stage_eval_20p.json,two_stage_eval_100p.json}  # [TR] 20쪽·100쪽 2단 평가 집계 JSON
│   ├── flash_round1/ ~ flash_round5/              # [TR 각 8파일 + UN pages/ 360파일] 5라운드(각 20쪽, 총 100쪽)
│   │   ├── {manifest.json, report_B.md, report_ab.md, report_strict.md}  # [TR]
│   │   ├── {results_B.json, results_ab.json, results_strict.json, run_strict.json}  # [TR]
│   │   └── pages/F01-001_95가지-파이썬-알고리즘-인터뷰_p0082/             # [UN 대표 말단 18파일]
│   │       └── {page.pdf, page.png, ocr_vision.txt, hint_clean.txt, hint_corrupt.txt,
│   │            injections.json, diffs_B_clean.json, diffs_B_corrupt.json,
│   │            stage1b_clean.vlm.txt, stage1b_corrupt.vlm.txt, ...}
│   └── {round0/, pro_round0/, pro_round1/, pro_round2/}  # [TR 각 8파일 + UN pages/]
├── contents/                                      # [UN] 원서 PDF · 2단 전사 캐시 · 네이티브 C/C++ 헤더 (29,265파일)
│   ├── _audit_20_passes_report.json               # 20회 맥락 정합성 전수 감사 리포트
│   ├── CPython-앤-AI-툴콜링-핸드크래프티드/cpython_src/Include/{Python.h,object.h,...,cpython/*.h} (15파일)
│   ├── 파이토치-넘파이-판다스-사이킷런-핸드크래프티드/native_src/{numpy/ndarraytypes.h,torch/c10/core/{StorageImpl,TensorImpl}.h,torch/csrc/autograd/variable.h} (4파일)
│   └── flunt-python/                              # [대표 말단: 13권 공통 OCR/VLM 캐시 구조]
│       ├── flunt-python.pdf                       # 원서 PDF
│       └── .ocr/flunt-python/                     # 쪽별 4종 파일 × 페이지수 (총 4,235파일)
│           └── {page_0001.ocr.txt, page_0001.vlm.txt, page_0001.md, page_0001.eval.json, ...}
├── content_data/                                  # [UN] 15권 섹션 IR `.txt` 18,179 + `.py` 15 + `.pyc` 18,227 (36,421파일)
│   └── CPython-앤-AI-툴콜링-핸드크래프티드/         # [대표 말단]
│       ├── CPython-앤-AI-툴콜링-핸드크래프티드_010_01.txt  # 섹션형 IR 데이터 (18파일 + 메타)
│       └── __pycache__/*.cpython-313.pyc          # 바이트코드 캐시
└── practice/                                      # [TR 156 + UN 163,750 = 163,906파일 | 15권 18,179카타]
    ├── CPython-앤-AI-툴콜링-핸드크래프티드/          # [TR 72 + UN 79 = 151파일 | 6장 18카타]
    │   ├── README.md                              # [UN] 도서 목차
    │   └── 01_CPython_객체모델과_메모리/
    │       ├── README.md                          # [UN] 장 목차
    │       └── 001_pyobject_refcnt_and_type_pointer/
    │           ├── PITFALLS.md                    # [TR] 함정·경계조건
    │           ├── README.md                      # [UN] 학습 가이드 + 대가의 조언
    │           ├── main.py                        # [TR] 학습자 구현 파일
    │           ├── test.py                        # [TR] 호환 테스트 래퍼
    │           ├── test_main.py                   # [TR] pytest 단위 테스트
    │           ├── .skeleton/{main.py,test_main.py} # [UN] 초기 스켈레톤 사본
    │           └── __pycache__/                   # [UN] 실행 캐시
    ├── 파이토치-넘파이-판다스-사이킷런-핸드크래프티드/ # [TR 84 + UN 92 = 176파일 | 7장 21카타]
    └── <OCR 원서 13권 각 폴더>/                    # [UN] 18,140카타 (동일한 5파일 + .skeleton/ 구조)
```

### 2.3 핵심·스크립트·`scripts/handcrafted/` 39개 모듈 전체 역할·동작·입출력 표

#### (1) 루트 설정·`tips/` 및 `scripts/` 최상위 CLI·테스트 파일 (29개)

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`pyproject.toml`](file:///Users/coralstay/githubs/freeride/handcrafted-python/pyproject.toml) | 패키지·도구 통합 명세 | `setuptools` 패키징(`scripts/handcrafted`), `hc = handcrafted.cli:main` 콘솔 스크립트, extras(`ocr`,`data`,`ml`,`web`,`dev`,`all`), `pytest`/`ruff` 설정 정의 | `uv sync` / `pip` / `pytest` / `ruff` | `.venv/` 설치 및 린트/테스트 규약 |
| [`uv.lock`](file:///Users/coralstay/githubs/freeride/handcrafted-python/uv.lock) | 의존성 잠금 파일 | 전이적 의존성 정확 버전·해시 고정 | `pyproject.toml` | 재현 가능한 `.venv/` 환경 |
| [`.doctree-track.yaml`](file:///Users/coralstay/githubs/freeride/handcrafted-python/.doctree-track.yaml) *(UN)* | `doctree` 트랙 선언 | 트랙 언어(`python`/`sql`), `cli_entrypoint(scripts/hc)`, gitignore 패턴, `compile_check`/`run`/`test` 커맨드 템플릿 선언 | `doctree` 오케스트레이터 | 트랙 통합 실행·검증 규칙 |
| [`.gitignore`](file:///Users/coralstay/githubs/freeride/handcrafted-python/.gitignore) | 저작권·캐시 제외 규칙 | `/contents/`, `/content_data/`, 상용 13권 `/practice/*/`·`/scripts/*/` 제외, `*-핸드크래프티드/`와 `scripts/{handcrafted,tests}/`만 예외 추적 | Git 워킹 트리 | 340파일 추적 유지 |
| [`.env`](file:///Users/coralstay/githubs/freeride/handcrafted-python/.env) *(UN)* | 로컬 API 시크릿 | Gemini/vLLM API 키 등 런타임 환경변수 보관 | `handcrafted.vlm` | 외부 VLM API 인증 |
| [`audit_report.txt`](file:///Users/coralstay/githubs/freeride/handcrafted-python/audit_report.txt) *(UN)* | 전수 감사 성적표 | `hc audit --report`가 저장한 15권 18,179항목 무결성 마크다운 표 (전 항목 0오류) | `audit.py` | 감사 증적 리포트 |
| [`README.md`](file:///Users/coralstay/githubs/freeride/handcrafted-python/README.md) · [`실험방법참고.md`](file:///Users/coralstay/githubs/freeride/handcrafted-python/실험방법참고.md) | 총괄 가이드 · 학술 추적서 | 파이프라인 설명, 11대 분야 82편 CVPR/ACL/통계 논문과 코드 라인 3중 추적 링크 제공 | 연구자·개발자 열람 | 이론·구현 추적 근거 |
| [`tips/snippets.md`](file:///Users/coralstay/githubs/freeride/handcrafted-python/tips/snippets.md) · [`tips/snippets_registry.json`](file:///Users/coralstay/githubs/freeride/handcrafted-python/tips/snippets_registry.json) | 스니펫 레지스트리 | `@snippet` 추출 스니펫 문서와 SHA-256 검증 상태 Record | `doctree snippet` / `hc snippets` | 스니펫 색인 및 상태 |
| [`scripts/hc`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/hc) | 최상위 통합 CLI 실행 파일 | `scripts/`를 `PYTHONPATH`에 추가하고 `handcrafted.cli:main` 실행 | `hc <subcommand> [args]` | 각 서브커맨드 결과 및 표준 종료코드 |
| [`scripts/apply_file_frontmatter.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/apply_file_frontmatter.py) | 프론트매터 CLI 래퍼 | `handcrafted.frontmatter.apply_all()` 호출 | 없음 (`--root`) | `practice/**/*.py,.md` 배너 정규화 |
| [`scripts/audit_and_verify_all.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/audit_and_verify_all.py) | 전수 감사 CLI 래퍼 | `handcrafted.audit` 호출해 4대 파일·구문·ruff·(선택)pytest 전수 검사 | `[도서명]`, `--run-tests`, `--report` | 감사 표 stdout / `audit_report.txt` |
| [`scripts/generate.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/generate.py) · [`scripts/generate_all.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/generate_all.py) | 실습 생성 CLI 래퍼 | `handcrafted.generator` 호출해 도서별 `practice/` 및 `scripts/<도서>/` 생성 *(두 파일 내용 동일)* | `[도서명]`, `--all`, `--force` | `practice/<도서>/**`, `scripts/<도서>/*.py` |
| [`scripts/generate_external_libs_index.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/generate_external_libs_index.py) | 외부 색인 CLI 래퍼 | `handcrafted.extlibs` 호출해 import 모듈 실제 소스 경로 수집 | `practice/**`, `content_data/**` | `EXTERNAL_LIBRARIES.md` |
| [`scripts/help.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/help.py) · [`locate.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/locate.py) · [`reset.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/reset.py) · [`run.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/run.py) · [`snippets.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/snippets.py) · [`test.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/test.py) *(6개)* | 얇은 `hc` 단축 래퍼 | 각각 `hc help/locate/reset/run/snippets/test`에 인자를 위임하는 15줄 실행 진입점 | 대상 경로/키워드/옵션 | 각 `handcrafted.*` 실행 결과 |
| [`scripts/new_content.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/new_content.py) | 신규 도서/예제 CLI 래퍼 | `handcrafted.newbook` 호출해 도서·페이지·줄 기반 `content_data`·`scripts` 스캐폴드 생성 | `<도서명> [페이지] [줄] [--title ...]` | `content_data/<도서>/*`, `scripts/<도서>/*` |
| [`scripts/ocr.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/ocr.py) | OCR/VLM 전용 CLI (207L) | `extract`, `vlm`, `search`, `status`, `export`, `toc` 6개 서브커맨드로 원서 OCR·VLM 전사 및 텍스트 검색 수행 | `<도서명>`, `--start`, `--end`, `--mode`, `--method` | `contents/<도서>/.ocr/**`, 검색 결과, 마크다운 내보내기 |
| [`scripts/sample_render.swift`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/sample_render.swift) | 표본 페이지 렌더러 | stdin의 `<pdf_path>\t<page>\t<out_dir>` 목록을 받아 PDFKit+CoreGraphics로 단일 페이지 PDF·PNG 렌더링 | stdin 탭 구분 페이지 목록 | `<out_dir>/page.pdf`, `<out_dir>/page.png` |
| [`scripts/sample.py.legacy`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/sample.py.legacy) | 구 표본 실험 CLI *(비활성)* | 구 단일패스 실험 진입점(`.legacy` 확장자로 오실행 차단) | *(비활성)* | 없음 |
| [`scripts/sync_all.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/sync_all.py) | 5단계 마스터 동기화 CLI | `hc sync` 호출: `[1/5] validate --run → [2/5] generate --all → [3/5] frontmatter → [4/5] extlibs → [5/5] audit --run-tests` | `--no-run`, `--no-tests`, `--no-doctree` | 동기화된 전 트랙 + 감사 결과 |
| [`scripts/validate_content_data.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/validate_content_data.py) | 데이터 검증 CLI 래퍼 | `handcrafted.schema`로 ITEMS 스키마 검증 및 `--run` 시 목표 코드 실행 대조 | `[도서명]`, `--run` | 검증 이슈 리포트 및 종료코드 |
| [`scripts/tests/test_handcrafted.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/tests/test_handcrafted.py) | 패키지 단위·통합 테스트 | `paths`, `catalog`, `schema`, `generator`, `runner`, `locate`, `audit` 등 핵심 모듈 전수 unittest (1,036L) | `python3 -m unittest discover -s scripts/tests` | 단위/통합 테스트 리포트 |
| [`scripts/tests/test_scenarios.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/tests/test_scenarios.py) | 13대 E2E 시나리오 테스트 | 정상·멱등성·사전조건·일시적오류·게이트격리·자기교정·학습자루프 13개 종단 시나리오 검증 (460L) | 가짜 라운드 픽스처 | E2E 검증 PASS/FAIL |

#### (2) `scripts/handcrafted/` 39개 전체 Python 모듈 개별 역할·동작·입출력 (5계층 전수)

| 계층 | 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 표지 | [`__init__.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/__init__.py) · [`__main__.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/__main__.py) | 패키지 명세 · 모듈 진입점 | 5계층 아키텍처 문서화 및 `python3 -m handcrafted` → `cli.main()` 실행 | CLI 인자 | `cli.main()` 종료코드 |
| **1. 인프라** | [`paths.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/paths.py) | 프로젝트 경로 해석기 | `Layout.resolve()`로 루트·`contents`·`content_data`·`practice`·`sample`·`.venv` 바이너리 경로 표준화 | 선택적 `--root` 경로 | `Layout` 데이터클래스 |
| **1. 인프라** | [`atomic.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/atomic.py) | 원자적 I/O · 종료코드 규약 | `EXIT_OK(0)`/`GATE_FAIL(1)`/`PRECONDITION(2)`/`TRANSIENT(3)`/`INTERRUPTED(130)` 정의, `.tmp`+`fsync`+`os.replace` 원자 쓰기 | 대상 `Path`, 텍스트/JSON 데이터 | 부분 쓰기 없는 안전한 파일 + 변경 여부 bool |
| **2. 수집·VLM** | [`ingest.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/ingest.py) *(M)* | OCR·정제·검색 어댑터 | `doctree.pipeline.vision_ocr` 위임: Vision OCR 호출, 워터마크·헤더 노이즈 제거, 도서별 원문/골드코드 검색 | PDF 경로, 도서명, 검색어 | `page_NNNN.ocr.txt`, `OcrSearchResult`, `OcrBookStatus` |
| **2. 수집·VLM** | [`vlm_prompts.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/vlm_prompts.py) *(M)* | VLM 프롬프트·대조 어댑터 | `doctree.pipeline.vlm_prompts` 위임: 방식 A/B/단독/자기교정 프롬프트 생성 및 VLM vs OCR 불일치 구간 토큰화 추출 | 1차 전사 마크다운, OCR 텍스트 | 프롬프트 문자열, 불일치 구간 목록 |
| **2. 수집·VLM** | [`vlm.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/vlm.py) | VLM API HTTP 클라이언트 | Google Gemini API 및 vLLM OpenAI 호환 API 호출, 지수 백오프(2s→4s→8s) 재시도, Logprobs/Perplexity 추출 및 오류 분류 | 프롬프트, 페이지 이미지(선택), 모델명, `.env` 키 | `VlmResult` / `ContrastiveResult` / `VlmTransientError` |
| **2. 수집·VLM** | [`vlm_pipeline.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/vlm_pipeline.py) | 프로덕션 2단 전사 파이프라인 | `hc vlm` 실행: `ocr.txt`→Stage 1-B(`.vlm.txt`)→Stage 2(`.md`)→9규칙 검증→1회 자기교정→불합격 격리(Quarantine) 및 시각 재참조 감사 로그 기록 | 도서 PDF/OCR, 페이지 범위, 모델·방식 옵션 | `page_NNNN.{vlm.txt,md,eval.json}`, `visual_consult_manifest` |
| **3. 검증·통계** | [`benchmark.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/benchmark.py) | SOTA 문서 파싱 채점기 (1,668L) | 후보 출력과 GT 마크다운을 텍스트·표·수식·코드·도해로 분해(`split_parts`)해 CER, NED, BLEU-4, Kuhn-Munkres 이분매칭, TEDS/GriTS 계산 | 후보 텍스트/MD, GT 마크다운 | `AutoPageVerdict` 및 요소별 정량 점수 dict |
| **3. 검증·통계** | [`verify_rules.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/verify_rules.py) *(M)* | 9대 무인 자동 판정 어댑터 | `doctree.pipeline.verify_rules` 위임: `R1_gold_text`~`R9_figure_schema`, Python/LaTeX 구문, DePlot RNSS/RMS, 읽기 순서, R→Python 정합성 검증 | 페이지 텍스트/MD, OCR/골드코드 | 규칙별 합격 여부·사유 및 종합 판정 |
| **3. 검증·통계** | [`stats.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/stats.py) | 무의존 SOTA 통계 엔진 (1,674L) | scipy 없이 표준 라이브러리만으로 표본크기, 정확이항·McNemar·Cochran 검정, Lan-DeMets O'Brien-Fleming 순차경계, 마팅게일 CS, PPI++, 복합표본 추론 계산 | 표본 비율·횟수·유의수준(`α=0.0005`) | 검정통계량, p-value, 신뢰구간/수열, 조기종료 판정 |
| **3. 검증·통계** | [`sampling.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/sampling.py) | 결정론적 표본 추출 엔진 (859L) | 13권 코퍼스 전수 조사, 해밀턴 최대 나머지 비례 배분, SHA-256 결정론적 순열, 라운드 간 비복원 추출 및 `manifest.json` 사전 등록 | `contents/` 13권 PDF, 시드, 표본 크기 | `sample/<round>/manifest.json`, `SamplePage` 목록 |
| **3. 검증·통계** | [`copyrisk.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/copyrisk.py) | 모달리티 충돌(Copy-Risk) 측정기 | 5대 합성 오류(한글 종성 변형 등) 주입, 실제 OCR 오타 탐지, 힌트형 vs 2단계 대조형(방식 B)의 베낌률(CR)·유효교정률(VGR)·외란율(EAR) 채점 | OCR 힌트 텍스트, VLM 전사 출력 | `injections.json`, CR/VGR/EAR 지표, 우승 방식 선정 |
| **3. 검증·통계** | [`evaluate.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/evaluate.py) | 다중 엔진 통계 리포터 | 사람 검증 GT 대비 여러 OCR/VLM 엔진의 채점 결과를 집계해 비교 표와 통계 검정 보고서 렌더링 | `sample/` 엔진별 출력·GT | `sample/reports/report.md`, `results.json` |
| **4. 실험** | [`two_stage_vlm.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/two_stage_vlm.py) *(M)* | 2단 분리 단일페이지 엔진 | `doctree.pipeline.two_stage_vlm` 위임: Stage 1-B 지각(Gate 1)→Stage 2 구조 조립(Gate 2 + Lexical Diff)→실패 원인 분류 시 1회 역추적(Escalation) | 페이지 PNG, `ocr.txt`, `Vlm` 클라이언트 | `.vlm.txt`, `.md`, `visual_consult_log`, `escalation_log` |
| **4. 실험** | [`exp_two_stage.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/exp_two_stage.py) | 대응표본 실험 오케스트레이터 | `hc sample run\|score` 실행: 동일 층화 표본(`flash_round1~5`, 100쪽)에 대해 2단 분리 파이프라인을 병렬 실행·채점하고 최종 보고서 작성 | `--rounds`, `--workers`, `sample/<round>/manifest.json` | `two_stage_eval_*.json`, `sample/FINAL_EXPERIMENT_REPORT.md` |
| **4. 실험(구)** | `exp_round0.py.legacy` · `exp_round0_flash.py.legacy` · `exp_round0_pro.py.legacy` · `exp_rounds.py.legacy` · `sample_cli.py.legacy` *(5개)* | 구 단일패스 실험 코드 *(비활성)* | 2단 분리 전환 이전의 0라운드 Copy-Risk·1~30라운드 집단순차 실험 및 CLI 구현 (`.legacy`로 영구 비활성화) | *(비활성)* | 이력 참조 전용 |
| **5. 실습생성** | [`catalog.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/catalog.py) *(M)* | 도서 카탈로그 탐색기 | `contents/<rel>/*.pdf ↔ content_data/<rel>/*.txt ↔ practice/<rel>/` 3대 경로를 `Book` 객체로 통합 매핑 | `Layout`, 도서 질의 문자열 | `list[Book]`, `Book` |
| **5. 실습생성** | [`loader.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/loader.py) *(M)* | 항목 IR/모듈 로더 | `doctree.pipeline.section_ir` 위임: 섹션형 `.txt` IR과 레거시 `.py`(`ITEMS`)를 통합 파싱·직렬화 | `content_data/<도서>/*.txt` 또는 `.py` | `list[dict]` 항목 데이터 |
| **5. 실습생성** | [`schema.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/schema.py) *(M)* | ITEMS 스키마 검증·정규화기 | 필수 필드(`section_dir`, `num`, `slug`, `title`, `target_code` 등) 검증, 슬러그 생성, Python AST 구문 검사 | raw item dict 목록 | `list[Item]`, `ValidationReport` |
| **5. 실습생성** | [`structurer.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/structurer.py) *(M)* | Stage 3 문서 구조화 파서 | `doctree.pipeline.book_structurer` 위임: 전사된 페이지(`.md`/`.vlm.txt`)를 장·절·문단으로 분할, 교차 페이지 문장 스티칭, 무손실 포함 감사, `.txt` IR 직렬화 | `contents/<도서>/.ocr/**` | `content_data/<도서>/*.txt`, `ContentInclusionReport` |
| **5. 실습생성** | [`context_exercises.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/context_exercises.py) | 문맥 맞춤형 실습 합성기 (1,286L) | 기계적 플레이스홀더를 제거하고 도서·수식·표·원문 코드 맥락에 맞는 실행 가능한 파이썬 실습 코드·테스트·함정 합성 | 페이지 문맥, 수식/마크다운 표, 도서 도메인 | `ContextualExerciseSpec`(코드·해설·테스트) |
| **5. 실습생성** | [`courseware_audit_20.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/courseware_audit_20.py) | 20회 맥락 정합성 감사·교정기 | 15권 18,179문항의 개수를 절대 보존하면서 원서 페이지 전후 맥락과 대조해 최대 20회 자동 감사·교정 | `contents/` 원문, `content_data/`, `practice/` | 교정된 문항 파일 + `contents/_audit_20_passes_report.json` |
| **5. 실습생성** | [`newbook.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/newbook.py) | 도서 스캐폴더 + R→Python 변환기 | `<도서명>_<페이지:3>_<줄:2>` 명명 규칙으로 데이터·생성기 템플릿 생성 + 24대 통계/ML R 코드를 결정론적 Python 코드로 변환 | 도서명, 페이지, 줄, (선택)원서 R 코드 | `content_data/<도서>/*`, `scripts/<도서>/*`, `RTranslationResult` |
| **5. 실습생성** | [`masters.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/masters.py) | 파이썬 대가 조언 레지스트리 | 항목의 개념·코드 키워드를 분석해 검증 가능한 원문 URL(PEP·공식문서·코어 개발자 발언) 기반 조언 자동 매칭 | `Item` 메타·코드 | `list[MasterAdvice]` (`README.md` 주입) |
| **5. 실습생성** | [`render.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/render.py) | 실습 파일 템플릿 렌더러 | `Item`과 `masters` 조언으로 `README.md`, `main.py` 스텁, `test_main.py` pytest 파일, 장/도서 목차 마크다운 생성 | `Book`, `Item`, `practice_rel` | 각 파일 렌더링 문자열 |
| **5. 실습생성** | [`generator.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/generator.py) | 원자적 실습 패키지 생성기 | `content_data`를 읽어 `practice/`에 4대 파일과 `scripts/<도서>/*.py` 생성; 기존 학습자 작성 `main.py`/`test_main.py`는 `--force` 없으면 보존 | `Layout`, `Book`, `--force`, `--no-doctree` | `practice/<도서>/**`, `scripts/<도서>/*.py`, `GenerateStats` |
| **5. 실습생성** | [`frontmatter.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/frontmatter.py) | 배너 프론트매터 정규화기 | `practice/` 전 `.py`·`.md` 상단에 `@file`/`@path`/`@book` 표준 배너 주입·정규화 | `Layout`, 파일 텍스트 | 정규화된 파일 및 `(updated, total)` 통계 |
| **5. 실습생성** | [`extlibs.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/extlibs.py) | 외부 라이브러리 소스 색인기 | `practice/**/*.py`·`content_data`의 AST import 모듈을 수집해 실제 로컬 `.venv`/표준라이브러리 파일 경로를 `EXTERNAL_LIBRARIES.md`로 생성 | `Layout`, AST import 목록 | `EXTERNAL_LIBRARIES.md` |
| **5. 실습생성** | [`runner.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/runner.py) | 실습 실행·채점·리셋 엔진 | 도서별 환경 확인 후 `main.py` 실행(`run`), `pytest` 단건/하위일괄 검증(`test`), `.skeleton/` 복원(`reset`) | `Layout`, 대상 경로, 실행 인자 | stdout/stderr 및 종료코드 |
| **5. 실습생성** | [`locate.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/locate.py) | 원천 데이터 기반 위치 색인기 | 경로·키워드로 카탈로그와 `content_data` ITEMS를 직접 조회해 정확한 도서·장·절·페이지 반환 | `Layout`, 경로 또는 키워드 | `Location` 카드 / 목차 트리 / JSON |
| **5. 실습생성** | [`audit.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/audit.py) | 전수 품질 감사 엔진 | 도서별로 `content_data` 대 `practice/` 누락·고아항목·구문오류·`ruff` 경고·(선택)`pytest` 실패를 전수 점검 | `Layout`, `Book`, `--run-tests` | `BookAudit` 집계표 |
| **5. 실습생성** | [`docs.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/docs.py) | 오프라인 파이썬 문서 뷰어 | 표준 `python3 -m pydoc <이름>` 및 `pydoc -k <키워드>` 래핑 | 모듈/심볼명 또는 `--list 키워드` | 오프라인 pydoc 출력 |
| **5. 실습생성** | [`doctree_bridge.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/doctree_bridge.py) | 외부 `doctree` CLI 브리지 | `doctree practice` 보강/점검(`PITFALLS.md`, `.skeleton/`) 및 `doctree snippet` 호출 래핑 | 대상 경로, snippet 인자 | `DoctreeResult`(returncode, stdout, stderr) |
| **5. 실습생성** | [`cli.py`](file:///Users/coralstay/githubs/freeride/handcrafted-python/scripts/handcrafted/cli.py) | 최상위 통합 CLI 라우터 (565L) | 19개 서브커맨드(`books`, `new`, `validate`, `generate`, `run`, `test`, `reset`, `locate`, `audit`, `frontmatter`, `sync`, `ocr`, `vlm`, `parse`, `sample`, `doc`, `extlibs`, `snippets`, `help`) 파싱·디스패치 | `argv`, `--root` | 하위 모듈 실행 및 표준 종료코드 반환 |

### 2.4 15권 트랙 전수 목록 및 카타·데이터·전사 파일 분포

| 구분 | 도서 / 트랙 디렉터리 | Git 추적 | 카타 수 (`audit_report` 일치) | `practice/` 파일 | `content_data/` 파일 | `contents/` 파일 | `scripts/<도서>/` 파일 |
| :--- | :--- | :---: | --: | --: | --: | --: | --: |
| **자체 집필** | `CPython-앤-AI-툴콜링-핸드크래프티드` *(6장)* | **추적** (72+18) | **18** | 151 | 38 | 15 *(CPython `.h`)* | 18 |
| **자체 집필** | `파이토치-넘파이-판다스-사이킷런-핸드크래프티드` *(7장)* | **추적** (84+21) | **21** | 176 | 44 | 4 *(PyTorch/NumPy `.h`)* | 21 |
| **OCR 원서** | `ADP-필기-데이터-분석-전문가` | 로컬 | 3,032 | 27,321 | 6,066 | 4,369 | 3,032 |
| **OCR 원서** | `flunt-python` (전문가를 위한 파이썬) | 로컬 | 2,632 | 23,737 | 5,266 | 4,236 | 2,632 |
| **OCR 원서** | `95가지-파이썬-알고리즘-인터뷰` | 로컬 | 1,831 | 16,510 | 3,667 | 2,898 | 1,831 |
| **OCR 원서** | `파이썬-머신러닝-완벽가이드` | 로컬 | 1,648 | 14,838 | 3,302 | 2,579 | 1,648 |
| **OCR 원서** | `파이썬-한권으로-끝내기-ADP-빅분기-실기대비` | 로컬 | 1,287 | 11,596 | 2,576 | 2,030 | 1,287 |
| **OCR 원서** | `Deep-Learning-from-Scratch-3` | 로컬 | 1,234 | 11,168 | 2,470 | 2,200 | 1,234 |
| **OCR 원서** | `LLM을-활용한-실전-AI-애플리케이션-개발` | 로컬 | 1,222 | 11,022 | 2,451 | 2,207 | 1,222 |
| **OCR 원서** | `빅데이터분석기사-실기-파이썬` | 로컬 | 944 | 8,508 | 1,890 | 1,170 | 944 |
| **OCR 원서** | `쓰면서-익히는-알고리즘과-자료구조` | 로컬 | 944 | 8,508 | 1,890 | 1,546 | 944 |
| **OCR 원서** | `Doing-Data-Science` | 로컬 | 901 | 8,132 | 1,804 | 1,578 | 901 |
| **OCR 원서** | `통계와-머신러닝-파이썬-코드북` | 로컬 | 878 | 7,933 | 1,758 | 1,682 | 878 |
| **OCR 원서** | `초보자를-위한-파이썬-200제` | 로컬 | 817 | 7,365 | 1,640 | 1,508 | 817 |
| **OCR 원서** | `Deep-Learning-from-scratch` | 로컬 | 770 | 6,941 | 1,559 | 1,242 | 770 |
| **합계** | **15개 도서/트랙** | **2트랙 추적** | **18,179** | **163,906** | **36,421** | **29,264** *(+리포트1)* | **18,179** |

> [!NOTE]
> `handcrafted-python/contents/`의 일부 한글 디렉터리(`95가지-...`, `LLM을-...`, `초보자를-...`, `파이썬-머신러닝-...`)는 macOS 파일시스템 특성상 NFD(분해형)로 저장되어 있으며, `sampling.py` 및 `catalog.py` 내부에서 `_nfc()` 정규화로 안전하게 매칭합니다.

---

## 3. [`handcrafted-java`](file:///Users/coralstay/githubs/freeride/handcrafted-java)

### 3.1 개요 및 실제 파일 분포 (깊이 제한 없는 전수 확인 결과)

- **원격 저장소**: `git@github.com:coralstay/handcrafted-java.git` (`main` @ `6277600`, `2026-11-12`, 워킹 트리 clean)
- **핵심 특이사항**:
  - 디스크 전체 파일이 단 <strong>105개(Git 추적 102개 + 로컬 미추적 3개)</strong>에 불과한 **초기 골격 + JLS 25 전 챕터 스텁 상태**입니다.
  - `contents/`와 `content_data/` 아래 5대 도메인 폴더(`interviews`, `java-core`, `java-web`, `kotlin`, `spring-jpa`) 및 `.opensource/Pro-Spring-7/`은 **모두 비어 있는 빈 디렉터리**입니다(JVM/Spring 도서 PDF·카타 미실체화).
  - 반면 `src/main/java/com/coralstay/jls/`와 `src/test/java/com/coralstay/jls/`에는 **Java Language Specification(JLS) 25의 Chapter 01 ~ Chapter 19 전체 19개 패키지**가 `*Demo.java` + `package-info.java` + `*DemoTest.java` + `package-info.java` 세트로 빠짐없이 배치되어 있으며, 테스트 메서드는 구현 대기(`@Disabled`) 스텁입니다.
  - `README.md`가 언급하는 `docs/java/jls-notes/` 및 `docs/jls-spec/` 디렉터리는 현재 저장소에 존재하지 않습니다.

| 구분 | 최상위 경로 | Git 추적 파일 | 디스크 총 파일 | 비고 |
| :--- | :--- | --: | --: | :--- |
| **① Git 추적** | `(root)` | 12 | 12 | Gradle Kotlin DSL, Wrapper, 가이드, `.tool-versions` |
| **① Git 추적** | `gradle/wrapper/` | 2 | 2 | `gradle-wrapper.jar`, `gradle-wrapper.properties` (9.6.0) |
| **① Git 추적** | `scripts/` | 6 | 6 | `doctree scaffold handcrafted` 표준 6종 셸 스크립트 |
| **① Git 추적** | `src/main/` · `src/test/` | 39 + 38 = 77 | 77 | `Main.java` + JLS Ch01~Ch19 데모(38) · 테스트(38) |
| **① Git 추적** | `tips/` | 2 | 2 | `snippets.md`, `snippets_registry.json` (`solveKata` 1건) |
| **①+② 혼합** | `practice/` | 3 | 6 | `01_starter/01_fundamentals/01_intro/`: 추적 3 + 로컬 `README.md`·`.skeleton/{main,test}.java` 3 |
| **② 로컬(빈 폴더)** | `contents/` · `content_data/` · `.opensource/` | 0 | 0 | 5대 도메인 빈 폴더 × 2 + `.opensource/Pro-Spring-7/` 빈 폴더 |
| **합계** | — | **102** | **105** | `.git/` 제외 100% 전수 실측치 |

### 3.2 디스크 전체 105개 파일 + 빈 디렉터리 100% 전수 `tree`

```text
handcrafted-java/                                  # [Git 추적 102개 | 디스크 105개 | 빈 폴더 11개]
├── .gitignore                                     # [TR] .gradle, build/, IDE, 로컬 콘텐츠 제외 규칙
├── .mailmap                                       # [TR] 전역 Git 저자 매핑 안내
├── .source-header.json                            # [TR] source-header 린트 포함/제외 설정
├── .tool-versions                                 # [TR] java temurin-25.0.2+10.0.LTS, gradle 9.4.1, @oss Pro-Spring-7
├── LICENSE                                        # [TR] AGPL-3.0 전문
├── PRACTICE_GUIDE.md                              # [TR] 5단계 수련 가이드
├── PROJECT_STRUCTURE.md                           # [TR] doctree handcrafted 규격 설명
├── README.md                                      # [TR] JLS 25 챕터별 학습 레포 개요 (`java-study`)
├── build.gradle.kts                               # [TR] Java 25 toolchain, --enable-preview, JUnit BOM 6.0.0
├── gradlew                                        # [TR] Unix Gradle Wrapper 실행 스크립트
├── gradlew.bat                                    # [TR] Windows Gradle Wrapper 배치 파일
├── settings.gradle.kts                            # [TR] rootProject.name = "jls"
├── gradle/wrapper/
│   ├── gradle-wrapper.jar                         # [TR] Gradle 부트스트랩 JAR
│   └── gradle-wrapper.properties                  # [TR] gradle-9.6.0-bin.zip 배포 URL 설정
├── scripts/                                       # [TR] doctree 표준 실습 툴체인 6종
│   ├── help.sh                                    # [TR] CLI 치트시트 출력
│   ├── locate.sh                                  # [TR] practice·content_data 트리(--tree)/키워드 grep 역추적
│   ├── reset.sh                                   # [TR] main.*/test.* → .skeleton/ 복원
│   ├── run.sh                                     # [TR] 다국어(py/cpp/java/sql) 0.1초 단일 실행기
│   ├── snippets.sh                                # [TR] doctree snippet 위임 또는 grep 폴백
│   └── test.sh                                    # [TR] 다국어(py/cpp/java/sql) 단일 테스트 실행기
├── tips/                                          # [TR] 스니펫 레지스트리 (2파일)
│   ├── snippets.md                                # [TR] 1건(PENDING_REVIEW: solveKata) 스니펫 대시보드
│   └── snippets_registry.json                     # [TR] solveKata SHA-256 검증 상태 Record
├── practice/01_starter/01_fundamentals/01_intro/  # [TR 3 + UN 3 = 6파일] 유일한 실체화 스타터 카타
│   ├── PITFALLS.md                                # [TR] 경계값·함정 체크리스트
│   ├── README.md                                  # [UN] 카타 설명 가이드
│   ├── main.java                                  # [TR] @snippet 01_intro · Main.solveKata() -> 42
│   ├── test.java                                  # [TR] PASS: 01_intro 자리표시자 테스트
│   └── .skeleton/                                 # [UN] reset.sh 초기 스켈레톤 백업
│       ├── main.java                              # [UN]
│       └── test.java                              # [UN]
├── src/main/java/com/coralstay/                   # [TR 39파일] 루트 Main + JLS 25 Ch01~Ch19 데모
│   ├── Main.java                                  # [TR] Java 25 IO.println 기본 Hello World 진입점
│   └── jls/
│       ├── chapter01/introduction/{IntroductionDemo.java, package-info.java}
│       ├── chapter02/grammars/{GrammarsDemo.java, package-info.java}
│       ├── chapter03/lexicalstructure/{LexicalStructureDemo.java, package-info.java}
│       ├── chapter04/typesvaluesandvariables/{TypesValuesAndVariablesDemo.java, package-info.java}
│       ├── chapter05/conversionsandcontexts/{ConversionsAndContextsDemo.java, package-info.java}
│       ├── chapter06/names/{NamesDemo.java, package-info.java}
│       ├── chapter07/packagesandmodules/{PackagesAndModulesDemo.java, package-info.java}
│       ├── chapter08/classes/{ClassesDemo.java, package-info.java}
│       ├── chapter09/interfaces/{InterfacesDemo.java, package-info.java}
│       ├── chapter10/arrays/{ArraysDemo.java, package-info.java}
│       ├── chapter11/exceptions/{ExceptionsDemo.java, package-info.java}
│       ├── chapter12/execution/{ExecutionDemo.java, package-info.java}
│       ├── chapter13/binarycompatibility/{BinaryCompatibilityDemo.java, package-info.java}
│       ├── chapter14/blocksstatementsandpatterns/{BlocksStatementsAndPatternsDemo.java, package-info.java}
│       ├── chapter15/expressions/{ExpressionsDemo.java, package-info.java}
│       ├── chapter16/definiteassignment/{DefiniteAssignmentDemo.java, package-info.java}
│       ├── chapter17/threadsandlocks/{ThreadsAndLocksDemo.java, package-info.java}
│       ├── chapter18/typeinference/{TypeInferenceDemo.java, package-info.java}
│       └── chapter19/syntax/{SyntaxDemo.java, package-info.java}
├── src/test/java/com/coralstay/jls/               # [TR 38파일] JLS Ch01~Ch19 1:1 JUnit 테스트 스텁
│   ├── chapter01/introduction/{IntroductionDemoTest.java, package-info.java}
│   ├── ... (chapter02 ~ chapter18 동일 1:1 패키지·파일 구조)
│   └── chapter19/syntax/{SyntaxDemoTest.java, package-info.java}
├── contents/{interviews/, java-core/, java-web/, kotlin/, spring-jpa/}      # [UN] 5개 빈 폴더 (PDF 미배치)
├── content_data/{interviews/, java-core/, java-web/, kotlin/, spring-jpa/}  # [UN] 5개 빈 폴더 (IR 미생성)
└── .opensource/Pro-Spring-7/                      # [UN] 빈 폴더 (외부 오픈소스 클론 자리)
```

### 3.3 전체 파일·디렉터리 역할·동작·입출력 표

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`build.gradle.kts`](file:///Users/coralstay/githubs/freeride/handcrafted-java/build.gradle.kts) | Gradle 빌드 명세 | Java 25 툴체인 고정, `JavaCompile`/`Test`에 `--enable-preview` 주입, `junit-bom:6.0.0` + JUnit Jupiter 플랫폼 구성 | `src/main/**`, `src/test/**`, Maven Central | `build/classes/`, JUnit 테스트 리포트 |
| [`settings.gradle.kts`](file:///Users/coralstay/githubs/freeride/handcrafted-java/settings.gradle.kts) | Gradle 루트 프로젝트 정의 | `rootProject.name = "jls"` 선언 | Gradle 초기화 | 단일 모듈 프로젝트 식별 |
| [`gradlew`](file:///Users/coralstay/githubs/freeride/handcrafted-java/gradlew) · [`gradlew.bat`](file:///Users/coralstay/githubs/freeride/handcrafted-java/gradlew.bat) · [`gradle/wrapper/*`](file:///Users/coralstay/githubs/freeride/handcrafted-java/gradle/wrapper/gradle-wrapper.properties) | Gradle Wrapper | 로컬 설치 없이 Gradle 9.6.0 배포판을 자동 내려받아 빌드·테스트 실행 | Gradle 태스크 인자(`test`, `compileJava`) | 빌드 산출물 및 종료코드 |
| [`.tool-versions`](file:///Users/coralstay/githubs/freeride/handcrafted-java/.tool-versions) | 런타임·OSS 버전 명세 | `java temurin-25.0.2+10.0.LTS`, `gradle 9.4.1`, `@oss study Pro-Spring-7 main` 선언 | asdf/mise/도구 설치기 | 개발 환경 버전 기준 |
| [`.gitignore`](file:///Users/coralstay/githubs/freeride/handcrafted-java/.gitignore) · [`.source-header.json`](file:///Users/coralstay/githubs/freeride/handcrafted-java/.source-header.json) · [`.mailmap`](file:///Users/coralstay/githubs/freeride/handcrafted-java/.mailmap) | Git·헤더 정책 | `.gradle`, `build/`, IDE 파일 및 로컬 콘텐츠 제외; `source-header` 규칙 적용 | Git / `source-header` | 추적 범위 및 파일 헤더 일관성 |
| [`README.md`](file:///Users/coralstay/githubs/freeride/handcrafted-java/README.md) · [`PRACTICE_GUIDE.md`](file:///Users/coralstay/githubs/freeride/handcrafted-java/PRACTICE_GUIDE.md) · [`PROJECT_STRUCTURE.md`](file:///Users/coralstay/githubs/freeride/handcrafted-java/PROJECT_STRUCTURE.md) | 문서·가이드 | JLS 25 1~19장 학습 구조, 5단계 수련법, `doctree scaffold handcrafted` 규격 안내 | 학습자 열람 | 워크플로 안내 |
| [`scripts/help.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-java/scripts/help.sh) | 치트시트 출력기 | `run.sh`, `test.sh`, `locate.sh`, `snippets.sh` 4대 명령 사용법 출력 | 없음 | 터미널 가이드 텍스트 |
| [`scripts/locate.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-java/scripts/locate.sh) | 원문·실습 역추적기 | 인자가 없거나 `--tree`면 `find practice content_data -maxdepth 4` 정렬 출력, 키워드면 `grep -rn` 검색 | `[--tree\|키워드]` | 경로 트리 또는 매칭 행 stdout |
| [`scripts/reset.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-java/scripts/reset.sh) | 스켈레톤 복원기 | 대상 카타 폴더의 `.skeleton/` 사본으로 `main.*`·`test.*` 덮어쓰기 | `<실습_폴더_경로>` | 초기화된 `main.java`, `test.java` |
| [`scripts/run.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-java/scripts/run.sh) | 단일 카타 고속 실행기 | 폴더 내 `main.{py,cpp,java,sql}`를 감지해 해당 런타임으로 즉시 컴파일·실행 | `<실습_폴더_또는_파일> [인자]` | 프로그램 실행 stdout/stderr |
| [`scripts/test.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-java/scripts/test.sh) | 단일 카타 고속 채점기 | 폴더 내 `test.{py,cpp,java,sql}`를 언어별로 실행해 통과 여부 채점 | `<실습_폴더_경로>` | 채점 stdout(`PASS: ...`) 및 종료코드 |
| [`scripts/snippets.sh`](file:///Users/coralstay/githubs/freeride/handcrafted-java/scripts/snippets.sh) | 스니펫 검색기 | `doctree` 존재 시 `doctree snippet` 위임, 없으면 `practice`·`tips`에서 `@snippet` grep | `[키워드\|옵션]` | 스니펫 검색 결과 |
| [`tips/snippets.md`](file:///Users/coralstay/githubs/freeride/handcrafted-java/tips/snippets.md) · [`tips/snippets_registry.json`](file:///Users/coralstay/githubs/freeride/handcrafted-java/tips/snippets_registry.json) | 스니펫 레지스트리 | `practice/01_starter/.../main.java::solveKata` 1건(`PENDING_REVIEW`)의 해시·코드·검증 상태 기록 | `doctree snippet` | 스니펫 대시보드 및 JSON Record |
| [`src/main/java/com/coralstay/Main.java`](file:///Users/coralstay/githubs/freeride/handcrafted-java/src/main/java/com/coralstay/Main.java) | 루트 데모 진입점 | Java 25 `IO.println`으로 1~5 루프 출력 | 없음 | 콘솔 출력 |
| `src/main/java/com/coralstay/jls/chapter01..19/<주제>/*Demo.java` *(19개)* | JLS 25 절별 단독 데모 | 각 장의 절마다 `private static` 메서드 스텁과 JLS Example 번호 Javadoc을 두고 `main()`에서 순차 호출 | `java --enable-preview -cp ... <Demo>` | 챕터별 스펙 동작 확인 stdout |
| `src/main/java/com/coralstay/jls/chapter01..19/<주제>/package-info.java` *(19개)* | JLS 챕터 학습 노트 | 각 JLS 장의 목차·핵심 섹션 요약을 Javadoc으로 보관 | Javadoc / 학습자 열람 | 챕터 스펙 요약 참조 |
| `src/test/java/com/coralstay/jls/chapter01..19/<주제>/*DemoTest.java` *(19개)* + `package-info.java` *(19개)* | JLS 25 절별 JUnit 6 테스트 | 대응 `*Demo`의 절별 경계값·예외 검증 메서드 스텁(`@Disabled("TODO: JLS §...")` 상태) | `./gradlew test` | JUnit 실행/스킵/통과 리포트 |
| [`practice/01_starter/01_fundamentals/01_intro/{main.java,test.java,PITFALLS.md,README.md,.skeleton/*}`](file:///Users/coralstay/githubs/freeride/handcrafted-java/practice/01_starter/01_fundamentals/01_intro) | 스타터 카타 1종 | `doctree` 4대 표준 실습 파일 구조를 시연하는 최소 입문 카타(`solveKata() -> 42`) | `./scripts/run.sh`, `./scripts/test.sh` | `42`, `PASS: 01_intro` |

---

## 4. [`databases`](file:///Users/coralstay/githubs/freeride/databases)

### 4.1 개요 및 Git 추적 vs 로컬 파일 분포

- **원격 저장소**: `git@github.com:coralstay/databases.git` (`main` @ `24fe74e`, `2026-11-17`, 워킹 트리 clean)
- **핵심 성격**: 7대 DBMS(MySQL 8.4, PostgreSQL 17, Oracle 23ai Free, MongoDB 7.0, SQLite 3.54, DuckDB, MS SQL Server) 환경에서 **6개 트랙 · 18권 DB 도서 · 57개 실습 카타**를 스키마 자동 주입으로 0.1초 실행·검증하고, `SQL-docs/` 오프라인 공식 매뉴얼(1,057파일)을 병행하는 DB 엔지니어링 수련 저장소.
- **공개 제외 정책(`.gitignore`)**: `contents/`(18권 PDF), `SQL-docs/`, `content_data/`, `scripts/content*_data/`, 기출문제 트랙 3종(`practice/16_sqld_500`, `17_sqlp_1`, `18_sqlp_2`), `practice/**/README.md`, `practice/**/.skeleton/`을 로컬 전용으로 분리.

| 구분 | 최상위 경로 | Git 추적 파일 | 디스크 총 파일 | 비고 |
| :--- | :--- | --: | --: | :--- |
| **① Git 추적** | `(root)` | 13 | 15 | 추적 13 + 로컬 `.env`, `.DS_Store` |
| **① Git 추적** | `scripts/` | 35 | 95 | 추적 35 + 로컬 `ocr_pdf` 1 + `content01..18_data/` 52 `.py` + `__pycache__` 7 |
| **① Git 추적** | `tips/` | 5 | 5 | 스니펫 2 + 치트시트·SQL 스니펫·튜닝 실무 노트 3 |
| **①+② 혼합** | `practice/` | 270 | 456 | 추적: 1~15권 54카타 × 5파일(270); 로컬: 16~18권 기출 3카타 + 전 57카타 `README.md`·`.skeleton/*` |
| **② 로컬 전용** | `SQL-docs/` | 0 | 1,057 | 7대 DBMS 오프라인 공식 레퍼런스 (SQLite HTML 1,037 + PDF/MD 20) |
| **② 로컬 전용** | `contents/` | 0 | 18 | 18권 DB/SQL 원서 PDF (수 GB 로컬 보관) |
| **② 로컬 전용** | `content_data/` · `.idea/` | 0 | 55 + 5 | `content01..18_data/` 미러 + IDE 설정 *(task-8 집계 시 `content_data/` 포함/별도)* |
| **합계** | — | **323** | **1,646** | `.git/` 제외 실측치 |

### 4.2 최하단 말단 파일 포함 `tree` 구조

```text
databases/                                         # [Git 추적 323개 | 디스크 1,646개]
├── .env                                           # [UN] 로컬 DB 포트·비밀번호 환경변수 (`env.example` 사본)
├── .gitignore                                     # [TR] 원서·SQL-docs·기출 16~18권·content*_data·볼륨 제외
├── .mailmap                                       # [TR] 전역 Git 저자 매핑 안내
├── .source-header.json                            # [TR] source-header 린트 포함/제외 설정
├── .tool-versions                                 # [TR] python 3.12.13, sqlfluff 4.3.0, podman v6.1.4, docker-compose v5.6.1
├── AGENTS.md                                      # [TR] AI 페어 프로그래밍 폐쇄 루프 대응 지침
├── DATABASE_SYSTEMS.md                            # [TR] 7대 DBMS 접속 정보·포트·SQL 표준 호환 매트릭스 SSOT
├── LICENSE                                        # [TR] AGPL-3.0 전문
├── PRACTICE_GUIDE.md                              # [TR] 5단계 DB 수련 가이드
├── PROJECT_STRUCTURE.md                           # [TR] 저장소 구조 및 아키텍처 설계서
├── README.md                                      # [TR] 18권 트랙 개요 및 퀵스타트
├── compose.yaml                                   # [TR] OCI 표준 Compose (MySQL 8.4, PG 17, Mongo 7, Oracle Free)
├── docker-compose.yml                             # [TR] compose.yaml 동일 내용 구 파일명 호환본
├── env.example                                    # [TR] 5대 컨테이너 DB 포트·계정 템플릿
├── tips/                                          # [TR 5파일]
│   ├── cheatsheet.md                              # [TR] DBMS별 CLI·EXPLAIN·실습 명령 치트시트
│   ├── snippets.md                                # [TR] @snippet 자동 추출 대시보드 (`main_L1` 1건)
│   ├── snippets_registry.json                     # [TR] @snippet SHA-256 검증 상태 Record
│   ├── sql_snippets.md                            # [TR] 실무 핵심 SQL 패턴 스니펫 모음
│   └── sql_tuning_pragmatic.md                    # [TR] 실용 SQL 튜닝 핵심 가이드
├── scripts/                                       # [TR 35 + UN 53 소스/바이너리 + UN 7 pyc = 95파일]
│   ├── content_registry.py                        # [TR] 18권 도서·PDF·엔진·컨테이너 매핑 SSOT
│   ├── db.sh                                      # [TR] OrbStack/Podman/Docker 자동감지 컨테이너 관리·CLI 접속기
│   ├── runner_core.py                             # [TR] @engine 파싱 → DBMS 컨테이너/SQLite 실행·검증 코어 엔진
│   ├── scaffold_engine.py                         # [TR] ITEMS → README/schema/main/test/expected_output 공통 생성 엔진
│   ├── generate_all.py                            # [TR] generate_content_01~18 순차 일괄 생성/검증 마스터
│   ├── generate_content_01.py ~ 18.py             # [TR 18개] 01~18권 개별 스캐폴드 생성·검증기
│   ├── header_keep.py                             # [TR] 재생성 시 source-header 보존 헬퍼
│   ├── help.sh                                    # [TR] 컨테이너·실습·검증·스니펫 통합 치트시트
│   ├── locate.py                                  # [TR] 도서·장·절·페이지·타겟 DBMS 카드/JSON/트리 네비게이터
│   ├── locate.sh                                  # [TR] locate.py 셸 래퍼
│   ├── ocr_pdf.swift                              # [TR] macOS Vision PDF 목차 OCR 도구
│   ├── ocr_pdf                                    # [UN] 컴파일된 Swift OCR 바이너리
│   ├── reset.sh                                   # [TR] main.*/test.* → .skeleton/ 복원
│   ├── run.sh                                     # [TR] runner_core.py 단일 쿼리 실행 래퍼
│   ├── snippets.py                                # [TR] @snippet 쿼리 추출·해시 검증·블로그 발행기
│   ├── snippets.sh                                # [TR] doctree snippet 위임 또는 grep 폴백 래퍼
│   ├── test.sh                                    # [TR] runner_core.py --test 단언 검증 래퍼
│   ├── test_all.sh                                # [TR] practice/ 전체 test.sql·test.js 일괄 검증기
│   ├── test_header_keep.py                        # [TR] header_keep.py unittest
│   └── content01_data/ ~ content18_data/          # [UN 52 .py] 18권별 챕터 ITEMS 데이터 모듈 (`__init__.py`, `ch*.py`, `part*.py`)
├── SQL-docs/                                      # [UN 1,057파일] 7대 DBMS 오프라인 공식 레퍼런스
│   ├── README.md                                  # 7대 DBMS 문서 인덱스
│   ├── duckdb/ (6파일: llms.txt, *.md)            # DuckDB 개요·Friendly SQL
│   ├── mongodb/ (3파일: *.txt)                    # MongoDB 개요·SQL↔MQL·Aggregation 비교
│   ├── mssql/ (5파일: *.md)                       # T-SQL 레퍼런스·쿼리·함수
│   ├── mysql/mysql-8.4-refman-a4.pdf              # MySQL 8.4 공식 매뉴얼 PDF
│   ├── oracle/{oracle-19c-database-concepts.pdf, oracle-sql-language-reference.pdf}
│   ├── postgresql/postgresql-17-A4.pdf            # PostgreSQL 17 공식 매뉴얼 PDF
│   ├── sqlite/{sqlite-doc-3540100.zip, sqlite-doc-3540100/*.html,...} (1,037파일)
│   └── standard-comparison/SQL-Standard-and-7DB-Comparison.md
├── contents/                                      # [UN 18파일] 18권 원서 PDF (`mysql8.0-1.pdf` ~ `sqlp2.pdf`)
├── content_data/content01_data/ ~ content18_data/ # [UN] 18권 도서 데이터 미러 패키지
└── practice/                                      # [TR 270 + UN 186 = 456파일 | 18권 57카타]
    ├── 01_real_mysql_1/01_소개/01_01_01_mysql_version_and_features/  # [대표 ①: SQL 5+3파일 카타]
    │   ├── PITFALLS.md                            # [TR] 함정·실행계획 주의점
    │   ├── README.md                              # [UN] 개념·목표 쿼리·실행법
    │   ├── expected_output.txt                    # [TR] 기대 출력 스냅샷
    │   ├── main.sql                               # [TR] `@engine: mysql` 학습자 타이핑 쿼리
    │   ├── schema.sql                             # [TR] 자동 사전 주입 DDL/시드 데이터
    │   ├── test.sql                               # [TR] `test_passed: 1` 자동 채점 단언 쿼리
    │   └── .skeleton/{main.sql, test.sql}         # [UN] 초기 스켈레톤 백업
    ├── 15_real_mongodb/03_aggregation/03_01_01_aggregation_group_and_sort/  # [대표 ②: MongoDB MQL 카타]
    │   ├── {PITFALLS.md, expected_output.txt, main.js, schema.js, test.js}  # [TR]
    │   └── {README.md, .skeleton/{main.js, test.js}}                        # [UN]
    ├── 02_real_mysql_2/ ~ 14_sql_antipatterns/    # [TR+UN] SQL 카타 동일 템플릿
    └── 16_sqld_500/ · 17_sqlp_1/ · 18_sqlp_2/     # [UN] 기출문제 3트랙 (로컬 전용)
```

### 4.3 루트·Compose·`scripts/`·`tips/`·말단 파일 역할·동작·입출력 표

#### (1) 루트·컨테이너 Compose·`tips/` 개별 파일

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`compose.yaml`](file:///Users/coralstay/githubs/freeride/databases/compose.yaml) · [`docker-compose.yml`](file:///Users/coralstay/githubs/freeride/databases/docker-compose.yml) | 4대 DBMS OCI Compose 명세 | `mysql:8.4` (`13306`, 512M), `postgres:17-alpine` (`15432`, 512M), `mongo:7.0` (`27017`, 512M), `gvenzl/oracle-free` (`11521`, 2G) 컨테이너·헬스체크·영속 볼륨 4개 정의 *(두 파일 동일)* | `.env` 포트·비밀번호, `db.sh` | 실행 중인 4개 DB 컨테이너 (`db_practice_*`) |
| [`env.example`](file:///Users/coralstay/githubs/freeride/databases/env.example) · `.env` *(UN)* | DB 접속 환경변수 | MySQL·PostgreSQL·Oracle·MongoDB·MSSQL 포트·계정·비밀번호 정의 | Compose / `runner_core.py` | 컨테이너 포트 바인딩 및 인증값 |
| [`DATABASE_SYSTEMS.md`](file:///Users/coralstay/githubs/freeride/databases/DATABASE_SYSTEMS.md) | 7대 DBMS SSOT 색인 | 7대 DBMS 접속 정보, `SQL-docs/` 경로 매핑, SQL 방언 호환 매트릭스 정의 | 학습자·에이전트 참조 | DBMS별 실행·방언 기준 |
| [`AGENTS.md`](file:///Users/coralstay/githubs/freeride/databases/AGENTS.md) · [`README.md`](file:///Users/coralstay/githubs/freeride/databases/README.md) · [`PRACTICE_GUIDE.md`](file:///Users/coralstay/githubs/freeride/databases/PRACTICE_GUIDE.md) · [`PROJECT_STRUCTURE.md`](file:///Users/coralstay/githubs/freeride/databases/PROJECT_STRUCTURE.md) | 가이드·에이전트 지침 | 5단계 DB 폐쇄 루프, EXPLAIN 디버깅, 스니펫 검증 흐름 안내 | 학습자·AI 에이전트 | 일관된 수련 안내 |
| [`.tool-versions`](file:///Users/coralstay/githubs/freeride/databases/.tool-versions) · [`.gitignore`](file:///Users/coralstay/githubs/freeride/databases/.gitignore) · [`.source-header.json`](file:///Users/coralstay/githubs/freeride/databases/.source-header.json) | 환경·Git·헤더 규칙 | Python 3.12.13, sqlfluff, podman, compose 버전 및 기출/원서 gitignore 선언 | 개발 툴·Git | 추적 경계(323파일) 유지 |
| [`tips/cheatsheet.md`](file:///Users/coralstay/githubs/freeride/databases/tips/cheatsheet.md) · [`tips/sql_snippets.md`](file:///Users/coralstay/githubs/freeride/databases/tips/sql_snippets.md) · [`tips/sql_tuning_pragmatic.md`](file:///Users/coralstay/githubs/freeride/databases/tips/sql_tuning_pragmatic.md) | DB 실무 팁·치트시트 | DBMS CLI·EXPLAIN 치트시트, 핵심 SQL 패턴, 인덱스·조인·소트 실전 튜닝 요약 | 학습자 참조 | 빠른 쿼리/튜닝 참고 |
| [`tips/snippets.md`](file:///Users/coralstay/githubs/freeride/databases/tips/snippets.md) · [`tips/snippets_registry.json`](file:///Users/coralstay/githubs/freeride/databases/tips/snippets_registry.json) | `@snippet` 검증 Record | `practice/`에서 추출한 SQL 스니펫의 위치·SHA-256·검증 상태 기록 | `scripts/snippets.py` | 스니펫 문서 및 JSON Record |

#### (2) `scripts/` 전체 개별 파일 (추적 35개 + 로컬 데이터·바이너리)

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`scripts/content_registry.py`](file:///Users/coralstay/githubs/freeride/databases/scripts/content_registry.py) | 18권 콘텐츠 레지스트리 SSOT | `ContentInfo` 18건(`id`, `slug`, `title`, `pdf_file`, `engine`, `track`, `container_service`) 정의 및 ID/슬러그/경로 조회 API 제공 | `content_id`, `slug`, 파일 경로 | `ContentInfo` 메타데이터 |
| [`scripts/db.sh`](file:///Users/coralstay/githubs/freeride/databases/scripts/db.sh) | 멀티-런타임 DB 컨테이너 관리자 | OrbStack·Podman·Docker를 자동 감지해 `up`/`down`/`status`/`logs`/`cli <엔진>`으로 4대 DB 컨테이너 기동·대화형 CLI 접속 | `up\|down\|status\|cli <mysql\|postgres\|mongo\|oracle>` | 컨테이너 제어 및 대화형 SQL/mongosh 세션 |
| [`scripts/runner_core.py`](file:///Users/coralstay/githubs/freeride/databases/scripts/runner_core.py) | 멀티-DBMS 쿼리 실행·채점 엔진 | 파일 상단 `-- @engine:` 주석(또는 레지스트리)을 파싱해 `schema.sql/js` 자동 적재 후 해당 컨테이너(MySQL/PG/Oracle/Mongo) 또는 로컬 SQLite/DuckDB에서 `main`/`test` 실행 | `<폴더_또는_파일>`, `[--test]` | ASCII 표 결과, `test_passed: 1` 판정 및 종료코드 |
| [`scripts/scaffold_engine.py`](file:///Users/coralstay/githubs/freeride/databases/scripts/scaffold_engine.py) | 공통 DB 카타 생성 엔진 | 각 도서 `ITEMS` 데이터에서 `README.md`, `schema.{sql,js}`, `main.{sql,js}`, `test.{sql,js}`, `expected_output.txt`를 일괄 생성하고 `target_code` 검증 | `ContentInfo`, `ITEMS` 리스트, CLI 옵션 | `practice/<slug>/<장>/<절>/*` |
| [`scripts/generate_all.py`](file:///Users/coralstay/githubs/freeride/databases/scripts/generate_all.py) | 18권 마스터 생성·검증기 | `generate_content_01.py`~`18.py`를 순차 실행해 전 도서 스캐폴드 일괄 생성 또는 검증 | CLI 옵션 (`--verify` 등) | 18권 전체 `practice/` 및 요약 로그 |
| [`scripts/generate_content_01.py`](file:///Users/coralstay/githubs/freeride/databases/scripts/generate_content_01.py) ~ [`18.py`](file:///Users/coralstay/githubs/freeride/databases/scripts/generate_content_18.py) *(18개)* | 도서별 스캐폴드 생성기 | 대응 `contentNN_data`를 로드해 `scaffold_engine.py`로 해당 도서의 `practice/<slug>/` 생성 및 검증 | `scripts/contentNN_data/*.py` | `practice/NN_<slug>/**` |
| [`scripts/run.sh`](file:///Users/coralstay/githubs/freeride/databases/scripts/run.sh) · [`scripts/test.sh`](file:///Users/coralstay/githubs/freeride/databases/scripts/test.sh) | 단건 실행·채점 셸 래퍼 | 인자를 `runner_core.py` (실행 / `--test` 모드)로 전달 | `<실습_폴더_또는_main.sql>` | 쿼리 실행 표 / 테스트 PASS·FAIL |
| [`scripts/test_all.sh`](file:///Users/coralstay/githubs/freeride/databases/scripts/test_all.sh) | 전체 카타 일괄 검증기 | `practice/` 하위 모든 `test.sql`·`test.js`를 순회 실행해 통과/점검 필요 건수 요약 | `practice/**` | 전체 PASS/점검 집계 리포트 |
| [`scripts/locate.sh`](file:///Users/coralstay/githubs/freeride/databases/scripts/locate.sh) · [`scripts/locate.py`](file:///Users/coralstay/githubs/freeride/databases/scripts/locate.py) | 위치·목차 네비게이터 | 경로·키워드·`--tree`로 도서·장·절·페이지·타겟 DBMS를 카드/JSON/트리로 출력 | `[경로\|키워드\|--tree\|--json]` | 카드 박스 / 18권 목차 트리 / JSON |
| [`scripts/reset.sh`](file:///Users/coralstay/githubs/freeride/databases/scripts/reset.sh) · [`scripts/help.sh`](file:///Users/coralstay/githubs/freeride/databases/scripts/help.sh) | 리셋 · 치트시트 | `.skeleton/` 사본 복원 / 컨테이너·실습 명령어 치트시트 출력 | `<실습_폴더>` / 없음 | 복원된 파일 / 도움말 stdout |
| [`scripts/snippets.sh`](file:///Users/coralstay/githubs/freeride/databases/scripts/snippets.sh) · [`scripts/snippets.py`](file:///Users/coralstay/githubs/freeride/databases/scripts/snippets.py) | SQL 스니펫 관리자 | `-- @snippet("설명")` 쿼리 추출·검색·SHA-256 검증(`--verify`)·마크다운/블로그 발행 | `practice/**`, `tips/snippets_registry.json` | `tips/snippets.md`, `snippets_registry.json`, `tips/posts/*.md` |
| [`scripts/header_keep.py`](file:///Users/coralstay/githubs/freeride/databases/scripts/header_keep.py) · [`scripts/test_header_keep.py`](file:///Users/coralstay/githubs/freeride/databases/scripts/test_header_keep.py) | 헤더 보존 도우미 · 테스트 | 생성기 재실행 시 접두사(`--`, `#`, `//`)별 `source-header` 무손실 보존 및 unittest 검증 | 기존 파일 + 새 텍스트 | 헤더 보존 텍스트 / unittest 결과 |
| `scripts/ocr_pdf.swift` · `scripts/ocr_pdf` *(UN — 이후 [`doctree/src/doctree/pipeline/ocr_pdf.swift`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/pipeline/ocr_pdf.swift)로 통합 이관)* | macOS Vision OCR 도구 | DB 원서 PDF 목차·본문 페이지를 한/영 OCR 텍스트로 추출 | `<pdf_path> <out_dir> [start] [end]` | `<out_dir>/page_%04d.ocr.txt` |
| `scripts/content01_data/` ~ `content18_data/` *(UN, 52 `.py`)* | 도서별 `ITEMS` 데이터 | 18권별 스키마·개념·목표 쿼리·테스트 단언 정의 모듈 | 수작업/OCR 정리 | `generate_content_01~18.py` 입력 |

### 4.4 6대 트랙 · 18권 DB 도서 전수 목록 및 카타/추적 현황

| 트랙 | ID | `practice/` 슬러그 | 도서명 | 타겟 엔진 / 컨테이너 | 원서 PDF (`contents/`) | Git 추적 | 카타 수 |
| :--- | :-: | :--- | :--- | :--- | :--- | :-: | --: |
| **Track 1: MySQL Core** | 01 | `01_real_mysql_1` | Real MySQL 8.0 (1권) | `mysql` / `mysql` | `mysql8.0-1.pdf` | 추적 | 11 |
| **Track 1: MySQL Core** | 02 | `02_real_mysql_2` | Real MySQL 8.0 (2권) | `mysql` / `mysql` | `mysql8.0-2.pdf` | 추적 | 5 |
| **Track 2: Oracle SQL & Tuning** | 03 | `03_friendly_sql_tuning` | 친절한 SQL 튜닝 | `oracle` / `oracle` | `친절한-SQL-튜닝.pdf` | 추적 | 15 |
| **Track 2: Oracle SQL & Tuning** | 04 | `04_oracle_adv_arch_concurrency` | 오라클 성능 고도화: 아키텍처·동시성 | `oracle` / `oracle` | `오라클-성능-고도화-...아키텍처...pdf` | 추적 | 1 |
| **Track 2: Oracle SQL & Tuning** | 05 | `05_oracle_adv_index_join` | 오라클 성능 고도화: 인덱스와 조인 | `oracle` / `oracle` | `오라클-성능-고도화-...인덱스와-조인.pdf` | 추적 | 1 |
| **Track 2: Oracle SQL & Tuning** | 06 | `06_oracle_adv_sort_partition` | 오라클 성능 고도화: 소트·파티션·병렬 | `oracle` / `oracle` | `오라클-성능-고도화-...소트튜닝...pdf` | 추적 | 1 |
| **Track 2: Oracle SQL & Tuning** | 07 | `07_oracle_adv_optimizer_rewrite` | 오라클 성능 고도화: 옵티마이저·쿼리변환 | `oracle` / `oracle` | `오라클-성능-고도화-...옵티마이저...pdf` | 추적 | 1 |
| **Track 2: Oracle SQL & Tuning** | 08 | `08_oracle_adv_3_tuning_factors` | 오라클 성능 고도화: DB 3대 튜닝요소 | `oracle` / `oracle` | `오라클-성능-고도화-...3대-튜닝요소.pdf` | 추적 | 1 |
| **Track 2: Oracle SQL & Tuning** | 09 | `09_sql_expert_guide` | SQL 전문가 가이드 (K-Data) | `oracle` / `oracle` | `SQL-전문가-가이드.pdf` | 추적 | 3 |
| **Track 3: PostgreSQL & Analytics** | 10 | `10_practical_sql` | 실용 SQL (Practical SQL) | `postgres` / `postgres` | `실용-SQL.pdf` | 추적 | 3 |
| **Track 3: PostgreSQL & Analytics** | 11 | `11_sql_recipes_data_analysis` | 데이터 분석을 위한 SQL 레시피 | `postgres` / `postgres` | `데이터-분석을-위한-SQL-레시피.pdf` | 추적 | 2 |
| **Track 4: Foundation & Multi-DB** | 12 | `12_learning_sql` | 러닝 SQL (Learning SQL) | `mysql` / `mysql` | `러닝-SQL.pdf` | 추적 | 3 |
| **Track 4: Foundation & Multi-DB** | 13 | `13_sql_cookbook` | SQL Cookbook (2nd Ed) | `multi` / `postgres` | `sql-cookbook.pdf` | 추적 | 1 |
| **Track 4: Foundation & Multi-DB** | 14 | `14_sql_antipatterns` | SQL 안티패턴 | `postgres` / `postgres` | `SQL-안티패턴.pdf` | 추적 | 3 |
| **Track 5: NoSQL Document** | 15 | `15_real_mongodb` | Real MongoDB | `mongo` / `mongo` | `real-mongoDB.pdf` | 추적 | 3 |
| **Track 6: Certification** | 16 | `16_sqld_500` | SQLD 기출문제 핵심 500제 | `oracle` / `oracle` | `SQL-개발자-기출문제-핵심-500제.pdf` | **로컬** | 1 |
| **Track 6: Certification** | 17 | `17_sqlp_1` | SQLP 자격검정 실전문제 1 | `oracle` / `oracle` | `sqlp1.pdf` | **로컬** | 1 |
| **Track 6: Certification** | 18 | `18_sqlp_2` | SQLP 자격검정 실전문제 2 | `oracle` / `oracle` | `sqlp2.pdf` | **로컬** | 1 |
| **합계** | — | **18개 도서 트랙** | — | **7대 DBMS 지원** | **18권 PDF** | **15추적/3로컬** | **57** |

---

## 5. [`devOps-LifeCycle`](file:///Users/coralstay/githubs/freeride/devOps-LifeCycle)

### 5.1 개요 및 Git 추적 vs 로컬 파일 분포

- **원격 저장소**: `git@github.com:coralstay/devOps-LifeCycle.git` (`main` @ `22e359b`, `2026-11-12`, 워킹 트리 clean)
- **핵심 성격**: AWS 인프라를 **`modules/`(36개 부품) → `scenarios/`(30개 조합 레시피) → `live/`(실배포 스택)** 3계층 Terraform 코드로 설계·학습하면서, **66쌍의 TLA+ 정형 명세(`specs/`)**, **OPA/Conftest 정책(`policy/`)**, **7중 IaC 보안·품질·비용 게이트(Checkov, Trivy, Gitleaks, TFLint, terraform-docs, Infracost, pre-commit)**, **k6 부하테스트(`tools/loadtest/`)**, <strong>Backlog.md 401개 학습 태스크(`backlog/`)</strong>까지 결합한 풀-라이프사이클 DevOps/IaC 저장소 *(README 프로젝트명: `aws-launcher`)*.
- **5대 아키텍처 결정(ADR, `backlog/decisions/`)**:
  1. `decision-1`: DynamoDB 락 대신 S3 네이티브 락(`use_lockfile = true`, Terraform >= 1.11) 채택
  2. `decision-2`: 모듈 정적 불변식은 TLA+ 대신 Terraform `precondition`/`postcondition` 사용
  3. `decision-3`: 시나리오 레벨 런타임 상태 머신 명세에 TLA+ 채택 (`specs/<scenario>/`)
  4. `decision-4`: 모듈 스코프 동작 명세에 입력→연산→출력 함수형 TLA+ 적용 (`specs/modules/<module>/`)
  5. `decision-5`: Terraform `apply`/배포 자동화 전체 제거 — CI는 `plan`·보안·정책·비용 검증만 유지

| 구분 | 최상위 경로 | Git 추적 파일 | 디스크 총 파일 | 비고 |
| :--- | :--- | --: | --: | :--- |
| **① Git 추적** | `(root)` | 17 | 18 | 보안·품질·IaC 설정 12 + 가이드 5 (+ 로컬 `.DS_Store` 1) |
| **① Git 추적** | `.github/` · `bootstrap/` · `live/` | 3 + 7 + 8 = 18 | 3 + 10 + 11 = 24 | 로컬 `.terraform/` 프로바이더 캐시(각 3파일) 제외 |
| **① Git 추적** | `policy/` · `scripts/` · `tools/` · `tips/` | 3 + 6 + 2 + 2 = 13 | 13 | OPA/Rego 2, 셸 6, k6 부하테스트 2, 스니펫 2 |
| **① Git 추적** | `modules/` (36개) | 219 | 255 | 표준 6파일×36 + `.tftest.hcl` 3 (+ 로컬 `.terraform.lock.hcl` 36) |
| **① Git 추적** | `scenarios/` (30개) | 184 | 281 | 표준 6파일×30 + `src/handler.py` 3 + `providers.tf` 1 (+ 로컬 `.terraform/`·`.lock.hcl` 97) |
| **① Git 추적** | `specs/` (66쌍) | 134 | 134 | `specs/README.md` + 30 시나리오×2 + `specs/modules/README.md` + 36 모듈×2 |
| **① Git 추적** | `backlog/` | 476 | 476 | 태스크 401 + 아카이브 45 + 마일스톤 22 + ADR 5 + `doc-1` + `config.yml` + `work-order.md` |
| **①+② 혼합** | `practice/` | 3 | 7 | `docs-podman-io-en-stable/01_기본_개념/01_페이지_핵심/`: 추적 3 + 로컬 4(SVG 포함) |
| **② 로컬 전용** | `contents/` · `content_data/` · `.tla-tools/` | 0 | 21 + 2 + 1 = 24 | 인프라·아키텍처·K8s/Docker/AWS 원서 PDF/MD 21 + Podman IR 2 + `tla2tools.jar` 1 |
| **합계** | — | **1,064** | **1,232** | `.git/` 제외 실측치 |

### 5.2 최하단 말단 파일 포함 `tree` 구조

```text
devOps-LifeCycle/                                  # [Git 추적 1,064개 | 디스크 1,232개]
├── .checkov.yaml                                  # [TR] Checkov IaC 보안 스캔 설정 (modules/bootstrap/live, soft-fail)
├── .claude-code-agile-hooks.json                  # [TR] humanSigners: ["human"] 훅 서명 설정
├── .gitignore                                     # [TR] .terraform/, *.tfstate, *.tfvars, modules·scenarios lockfile, .tla-tools/ 제외
├── .gitleaks.toml                                 # [TR] gitleaks 기본 규칙 + .terraform* allowlist
├── .mailmap                                       # [TR] 전역 Git 저자 매핑 안내
├── .pre-commit-config.yaml                        # [TR] terraform fmt/validate/tflint/docs + trivy/checkov/gitleaks 훅
├── .source-header.json                            # [TR] source-header 린트 포함/제외 규칙
├── .terraform-docs.yml                            # [TR] 모듈 README BEGIN_TF_DOCS 자동 표 주입 설정
├── .tflint.hcl                                    # [TR] TFLint terraform recommended + AWS 0.35.0 룰셋
├── .tool-versions                                 # [TR] nodejs, terraform 1.16, tflint, trivy, checkov, gitleaks, infracost, conftest, k6, actionlint, shellcheck
├── .trivy.yaml                                    # [TR] Trivy misconfig/secret 스캔(CRITICAL~MEDIUM, scenarios 제외)
├── AGENTS.md                                      # [TR] Backlog.md CLI 전용 태스크 운영 강제 지침
├── LICENSE                                        # [TR] AGPL-3.0 전문
├── PRACTICE_GUIDE.md                              # [TR] doctree 수련 가이드
├── PROJECT_STRUCTURE.md                           # [TR] doctree handcrafted 규격 설명
├── README.md                                      # [TR] aws-launcher 3계층(modules→scenarios→live) 소개
├── infracost.yml                                  # [TR] live/example-dev 비용 추정 설정
├── .tla-tools/tla2tools.jar                       # [UN] TLC 모델 체커 + SANY 파서 Java 실행 JAR
├── .github/                                       # [TR 3파일] CI/CD 및 코드 소유권
│   ├── CODEOWNERS                                 # [TR] 전역 및 workflows/policy/iam-github-oidc 소유권(@coralstay)
│   └── workflows/
│       ├── terraform-ci.yml                       # [TR] PR 게이트: gitleaks→fmt/validate/tflint/docs→trivy/checkov→tf test→conftest→infracost→plan 코멘트
│       └── loadtest.yml                           # [TR] 수동(workflow_dispatch) k6 부하테스트 (AWS 자격증명 0)
├── bootstrap/                                     # [TR 7 + UN 3] S3 원격 상태 버킷(네이티브 락) 1회 부트스트랩 스택
│   └── {.terraform.lock.hcl, README.md, main.tf, outputs.tf, providers.tf, variables.tf, versions.tf}
├── live/example-dev/                              # [TR 8 + UN 3] 실배포 예제 스택 (vpc + s3-bucket + SLO)
│   └── {.terraform.lock.hcl, SLO.md, backend.tf, main.tf, outputs.tf, providers.tf, variables.tf, versions.tf}
├── policy/                                        # [TR 3파일] OPA/Rego v1 + Conftest 가드레일 정책
│   ├── README.md                                  # [TR] conftest 실행법 및 deny vs warn 운영 원칙
│   ├── required_tags.rego                         # [TR] [warn] 7대 AWS 리소스 Project 태그 누락 경고
│   └── s3_public_access.rego                      # [TR] [deny] S3 퍼블릭 액세스 차단 4플래그 false 시 CI 차단
├── scripts/                                       # [TR 6파일] doctree 표준 실습 툴체인 6종
│   └── {help.sh, locate.sh, reset.sh, run.sh, snippets.sh, test.sh}
├── tools/loadtest/                                # [TR 2파일] k6 부하테스트 템플릿
│   ├── README.md                                  # [TR] 로컬/CI k6 실행 및 SLO 대조 가이드
│   └── basic-load.js                              # [TR] steady_state(20 VU) + spike(500 VU/10s) SLO 임계값 테스트
├── tips/{snippets.md, snippets_registry.json}     # [TR 2파일] 스니펫 레지스트리
├── modules/                                       # [TR 219 + UN 36 = 255파일 | 36개 AWS Terraform 모듈]
│   ├── vpc/                                       # [대표 ①: tests/*.tftest.hcl 포함 3개 모듈 중 1개]
│   │   ├── {Lesson-and-learn.md, README.md, main.tf, outputs.tf, variables.tf, versions.tf}  # [TR]
│   │   ├── tests/vpc.tftest.hcl                   # [TR] Terraform 네이티브 단위 테스트 (s3-bucket, iam-github-oidc에도 존재)
│   │   └── .terraform.lock.hcl                    # [UN] 로컬 검증 잠금 파일
│   └── <나머지 35개 모듈>/                          # [대표 ②: 표준 6파일 세트]
│       └── {Lesson-and-learn.md, README.md, main.tf, outputs.tf, variables.tf, versions.tf}
├── scenarios/                                     # [TR 184 + UN 97 = 281파일 | 30개 AWS 아키텍처 조합 레시피]
│   ├── serverless-api/                            # [대표 ①: Lambda 핸들러 포함 3개 시나리오 중 1개]
│   │   ├── {Lesson-and-learn.md, README.md, main.tf, outputs.tf, variables.tf, versions.tf}  # [TR]
│   │   ├── src/handler.py                         # [TR] Lambda 런타임 핸들러 (event-driven-microservices, scheduled-batch-jobs에도 존재)
│   │   └── {.terraform/, .terraform.lock.hcl}     # [UN] 로컬 init 캐시
│   ├── multi-region-active-active/                # [대표 ②: 멀티리전 providers.tf 추가]
│   │   └── {..., providers.tf}                    # [TR 7파일]
│   └── <나머지 26개 시나리오>/                      # [대표 ③: 표준 6파일 세트]
├── specs/                                         # [TR 134파일 | 66쌍 TLA+ 정형 명세]
│   ├── README.md                                  # [TR] 시나리오 런타임 TLA+ 실행·검증 가이드
│   ├── standard-web/                              # [대표 ①: 30개 시나리오 런타임 상태 머신 명세]
│   │   ├── spec.tla                               # [TR] 상태 전이·안전/활성 불변식 (예: NoResurrection)
│   │   └── spec.cfg                               # [TR] TLC CONSTANTS·INVARIANT·CHECK_DEADLOCK 설정
│   └── modules/                                   # [TR 73파일] 36개 모듈 입력→연산→출력 계약 명세
│       ├── README.md                              # [TR] 모듈 함수형 TLA+ 계약 설명
│       └── <36개 모듈 각 폴더>/{spec.tla, spec.cfg}
├── backlog/                                       # [TR 476파일] Backlog.md 학습·엔지니어링 관리 시스템
│   ├── config.yml · work-order.md · docs/doc-1 - 학습-노트-vpc-모듈.md
│   ├── decisions/ (5개 ADR: decision-1 ~ decision-5)
│   ├── milestones/ (22개 마일스톤: m-0 ~ m-21)
│   ├── tasks/ (401개 학습·실습 태스크) · archive/ (45개) · completed/(빈) · .locks/(빈)
├── practice/docs-podman-io-en-stable/01_기본_개념/01_페이지_핵심/  # [TR 3 + UN 4] Podman 공식문서 카타 1종
│   ├── {PITFALLS.md, main.py, test.py}            # [TR]
│   └── {README.md, .skeleton/{main.py, test.py}, assets/01_페이지_핵심-diag1.svg}  # [UN]
├── contents/                                      # [UN 21파일] K8s/Docker/Podman/AWS/아키텍처/HTTP/관찰가능성 PDF 19 + 공식문서 MD 2
└── content_data/docs-podman-io-en-stable/         # [UN 2파일] docs-podman-io-en-stable-1page.md, index.json
```

### 5.3 핵심·보안·정책·CI·TLA+·스크립트 개별 파일 역할·동작·입출력 표

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`.checkov.yaml`](file:///Users/coralstay/githubs/freeride/devOps-LifeCycle/.checkov.yaml) | Checkov IaC 보안 정책 | `modules/`, `bootstrap/`, `live/` 대상 Terraform 그래프 보안 점검 (`scenarios/` 제외, soft-fail 리포트) | `*.tf` 파일 | 보안 취약점 진단 리포트 |
| [`.trivy.yaml`](file:///Users/coralstay/githubs/freeride/devOps-LifeCycle/.trivy.yaml) | Trivy IaC·시크릿 스캔 | `misconfig`·`secret` 스캐너 활성화(`CRITICAL`/`HIGH`/`MEDIUM`, `scenarios/` 제외, CI 비차단 가시화) | 저장소 파일 트리 | 오설정·시크릿 탐지 결과 |
| [`.gitleaks.toml`](file:///Users/coralstay/githubs/freeride/devOps-LifeCycle/.gitleaks.toml) | 시크릿 유출 차단 설정 | gitleaks 기본 규칙 상속 + `.terraform/**`·`.terraform.lock.hcl` 오탐 허용 목록 지정 | Git 커밋·파일 diff | 유출 시크릿 탐지 및 CI 차단 |
| [`.tflint.hcl`](file:///Users/coralstay/githubs/freeride/devOps-LifeCycle/.tflint.hcl) | TFLint AWS 규칙 | `terraform recommended` + `tflint-ruleset-aws 0.35.0` 활성화, 네이밍·변수/출력 문서화·타입 강제 | `*.tf` | HCL 린트 경고/오류 |
| [`.terraform-docs.yml`](file:///Users/coralstay/githubs/freeride/devOps-LifeCycle/.terraform-docs.yml) | IaC 문서 자동 주입 설정 | `variables.tf`·`outputs.tf`를 파싱해 `README.md`의 `BEGIN_TF_DOCS` 마커 사이를 마크다운 표로 갱신 | `main.tf`, `variables.tf`, `outputs.tf` | 갱신된 모듈 `README.md` |
| [`.pre-commit-config.yaml`](file:///Users/coralstay/githubs/freeride/devOps-LifeCycle/.pre-commit-config.yaml) | 커밋 전 품질 훅 | `terraform_fmt`, `terraform_validate`, `terraform_tflint`, `terraform_docs`, `trivy`, `checkov`, `gitleaks` 순차 실행 | 스테이징된 변경 파일 | 포맷·문서 갱신 및 커밋 허용/차단 |
| [`infracost.yml`](file:///Users/coralstay/githubs/freeride/devOps-LifeCycle/infracost.yml) | 클라우드 비용 추정 설정 | `live/example-dev` 실배포 스택의 월간 AWS 비용 산출·PR diff 기준 정의 (`scenarios/` 의도적 제외) | `live/example-dev/*.tf` | 비용 분석 표 / `infracost.json` |
| [`.tool-versions`](file:///Users/coralstay/githubs/freeride/devOps-LifeCycle/.tool-versions) · [`.claude-code-agile-hooks.json`](file:///Users/coralstay/githubs/freeride/devOps-LifeCycle/.claude-code-agile-hooks.json) · [`AGENTS.md`](file:///Users/coralstay/githubs/freeride/devOps-LifeCycle/AGENTS.md) | 툴 버전 · 에이전트 거버넌스 | 11종 DevOps CLI 버전 선언, 인간 서명자 지정, `backlog` CLI 강제 지침 | 도구 설치기 · AI 에이전트 | 일관된 도구 버전·태스크 운영 |
| [`.github/workflows/terraform-ci.yml`](file:///Users/coralstay/githubs/freeride/devOps-LifeCycle/.github/workflows/terraform-ci.yml) | Terraform PR 품질 CI (167L) | `modules/`·`scenarios/`·`live/`·`policy/` PR마다 9단계 게이트(gitleaks~conftest~infracost~plan 코멘트) 실행; `apply` 절대 미수행 | Pull Request diff, AWS OIDC(plan 전용) | PR 코멘트(plan·비용 diff) 및 상태 체크 |
| [`.github/workflows/loadtest.yml`](file:///Users/coralstay/githubs/freeride/devOps-LifeCycle/.github/workflows/loadtest.yml) · [`.github/CODEOWNERS`](file:///Users/coralstay/githubs/freeride/devOps-LifeCycle/.github/CODEOWNERS) | 수동 k6 워크플로 · 코드 소유권 | 권한 있는 사용자가 수동 입력한 `target_url`에 AWS 자격증명 없이 k6 스모크/부하 테스트 실행 | `workflow_dispatch` 입력(`target_url`, `smoke_test`) | k6 지연/에러율 SLO 통과 여부 |
| [`policy/s3_public_access.rego`](file:///Users/coralstay/githubs/freeride/devOps-LifeCycle/policy/s3_public_access.rego) | OPA 하드 가드레일 (`deny`) | `aws_s3_bucket_public_access_block` 4개 플래그(`block_public_acls` 등) 중 하나라도 `false`면 CI 실패 | `terraform show -json` (`plan.json`) | `deny` 위반 메시지 + 비-0 종료코드 |
| [`policy/required_tags.rego`](file:///Users/coralstay/githubs/freeride/devOps-LifeCycle/policy/required_tags.rego) | OPA 태깅 거버넌스 (`warn`) | 7대 AWS 리소스(`vpc`, `s3`, `db`, `ecs`, `eks`, `lambda`, `dynamodb`)에 `Project` 태그 누락 시 경고 출력 | `plan.json` | `warn` 안내 메시지 (CI 비차단) |
| [`bootstrap/{main,variables,outputs,providers,versions}.tf`](file:///Users/coralstay/githubs/freeride/devOps-LifeCycle/bootstrap/main.tf) | 원격 상태 부트스트랩 | `modules/s3-bucket`을 호출해 버전관리 활성·`force_destroy=false` S3 상태 버킷(네이티브 락) 1회 생성 | `state_bucket_name` 변수 | 원격 State S3 버킷 ARN/이름 |
| [`live/example-dev/{main,backend,variables,outputs,providers,versions}.tf`](file:///Users/coralstay/githubs/freeride/devOps-LifeCycle/live/example-dev/main.tf) · [`SLO.md`](file:///Users/coralstay/githubs/freeride/devOps-LifeCycle/live/example-dev/SLO.md) | 실배포 예제 스택 · SLO 명세 | `modules/vpc` + `modules/s3-bucket` 최소 배포 스택 및 가용성 99.9%·p99 300ms·에러버짓 43분 동결 정책 정의 | `name`, `availability_zones`, S3 백엔드 | 배포된 AWS VPC/S3 및 SLO 기준 |
| [`tools/loadtest/basic-load.js`](file:///Users/coralstay/githubs/freeride/devOps-LifeCycle/tools/loadtest/basic-load.js) | k6 부하 테스트 스크립트 | `steady_state`(20 VU) + `spike`(10초 내 500 VU 급증) 시나리오로 `SLO.md` p99·에러율 임계값 검증 | `TARGET_URL` 환경변수 | k6 메트릭 요약 및 SLO 위반 시 비-0 종료 |
| [`scripts/{help,locate,reset,run,snippets,test}.sh`](file:///Users/coralstay/githubs/freeride/devOps-LifeCycle/scripts) *(6개)* | `doctree` 표준 실습 툴체인 | `handcrafted-java`와 동일한 6종 셸 스크립트(`practice/docs-podman-io-en-stable/` 실행·채점·리셋·추적·스니펫 검색) | 실습 폴더/키워드/옵션 | 실행 출력·채점 결과·경로 목록 |
| `modules/<name>/{main,variables,outputs,versions}.tf` · `README.md` · `Lesson-and-learn.md` · `tests/*.tftest.hcl` | AWS 단일 리소스 모듈 (36종) | 최소 기본값 + `precondition`/`postcondition` 불변식 포함 AWS 리소스 선언 및 학습 회고·네이티브 테스트 | 모듈 입력 변수 | AWS 리소스 및 출력값(ID/ARN 등) |
| `scenarios/<name>/{main,variables,outputs,versions}.tf` · `README.md` · `Lesson-and-learn.md` · (`src/handler.py`, `providers.tf`) | AWS 아키텍처 레시피 (30종) | 여러 `modules/*`를 조합해 실전 클라우드 아키텍처 패턴을 선언(단독 배포용이 아닌 복사·참조 레시피) | 필수 변수(일부 무기본값) | 조합 아키텍처 그래프 및 출력 |
| `specs/<scenario>/spec.{tla,cfg}` *(30쌍)* · `specs/modules/<module>/spec.{tla,cfg}` *(36쌍)* | TLA+ 정형 명세 (66쌍) | 시나리오 런타임 상태 전이·안전/활성 속성(예: `NoResurrection`) 및 모듈 입력→API연산→후행조건을 TLC로 모델 체킹 | `.tla-tools/tla2tools.jar -config spec.cfg spec.tla` | 상태 공간 탐색 결과 (`No error` 또는 반례 트레이스) |

### 5.4 36개 AWS Terraform 모듈 · 30개 AWS 시나리오 전수 목록

- **36개 AWS Terraform 모듈 (`modules/` ↔ `specs/modules/` 1:1 36쌍 완비)**:
  - **네트워크·엣지 (6)**: `vpc` *(+`.tftest.hcl`)*, `vpc-endpoints`, `alb`, `cloudfront`, `route53`, `waf-shield`
  - **보안·ID·거버넌스 (6)**: `acm`, `iam`, `iam-github-oidc` *(+`.tftest.hcl`)*, `kms`, `organizations-landing-zone`, `secrets-manager`
  - **컴퓨트·컨테이너·서버리스 (7)**: `api-gateway`, `codedeploy`, `ec2`, `ecr`, `ecs-service`, `eks`, `lambda`
  - **스토리지·DB·캐시 (6)**: `aws-backup`, `dynamodb`, `elasticache-redis`, `rds-postgres`, `redshift`, `s3-bucket` *(+`.tftest.hcl`)*
  - **메시징·이벤트·워크플로 (5)**: `amazon-mq`, `eventbridge`, `msk-kafka`, `sns-sqs`, `step-functions`
  - **데이터·분석·AI/ML·관찰가능성 (6)**: `athena`, `bedrock-opensearch`, `dms`, `glue`, `observability`, `sagemaker`
- **30개 AWS 아키텍처 시나리오 (`scenarios/` ↔ `specs/<scenario>/` 1:1 30쌍 완비)**:
  - **웹·컨테이너·트래픽·배포 (9)**: `standard-web`, `static-site-cdn`, `ecs-fargate-microservices`, `eks-multi-tenant-cluster`, `blue-green-deployment`, `canary-deployment`, `high-traffic-spike`, `cost-optimized-spot-fleet`, `multi-tenant-saas`
  - **서버리스·이벤트·배치·캐싱 (7)**: `serverless-api` *(+`src/handler.py`)*, `event-driven-microservices` *(+`src/handler.py`)*, `scheduled-batch-jobs` *(+`src/handler.py`)*, `pub-sub-fanout`, `read-heavy-caching`, `session-store`, `real-time-streaming`
  - **데이터·분석·ML/AI (7)**: `cdc-pipeline`, `data-lake`, `data-warehouse`, `etl-batch`, `llm-rag-service`, `ml-realtime-inference`, `ml-training-pipeline`
  - **보안·랜딩존·재해복구·관찰가능성 (7)**: `zero-trust-edge`, `private-vpc-only`, `multi-account-landing-zone`, `multi-region-active-active` *(+`providers.tf`)*, `disaster-recovery-pilot-light`, `backup-restore-baseline`, `observability-only-baseline`

---

## 6. [`coding-style-refactoring-principles`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles)

### 6.1 개요 및 Git 추적 vs 로컬 파일 분포

- **원격 저장소**: `git@github.com:coralstay/coding-style-refactoring-principles.git` (`main` @ `0e124f0`, `2026-11-12`, 워킹 트리 clean)
- **핵심 성격**: 소프트웨어 엔지니어링 **9대 고전 명저(501 카타)** + **4대 도메인 실전 리팩터링 카타 뱅크(8 카타)** = <strong>총 509개 다국어 카타(TypeScript 7.x, Java 25, Python 3.14+, C++17/20)</strong>를 `scripts/run.sh` 단일 통합 실행기로 0.1초 실행·채점하고, `context/`에 Claude·Cursor·Copilot·Gemini 주입용 범용 코딩 규율을 자산화한 저장소.
- **디렉터리 구조 특이점**: `tracks/01_code_complete` ~ `tracks/10_refactoring_katas` 10개 항목은 모두 `../practice/<slug>`를 가리키는 **상대 경로 심볼릭 링크**입니다(`tracks/` 경로와 `practice/` 경로 모두 동일 실물을 가리킴).

| 구분 | 최상위 경로 | Git 추적 파일 | 디스크 총 파일 | 비고 |
| :--- | :--- | --: | --: | :--- |
| **① Git 추적** | `(root)` | 10 | 11 | 추적 10 + 로컬 `contents-overview-tocs.md` (82 KB 무축약 목차) |
| **① Git 추적** | `context/` | 7 | 7 | `.cursorrules`, `copilot-instructions.md`, `UNIVERSAL_CODING_RULES.md`, 4대 도메인 심화 모듈 |
| **① Git 추적** | `scripts/` | 25 | 65 | 추적 25(`data/` 5 포함) + 로컬 26(`contents_data/` 11, `katas_expansion/` 11, OCR/TOC/패치 4) + `__pycache__` 14 |
| **① Git 추적** | `tips/` | 6 | 6 | `snippets.md`, `snippets_registry.json`, 블로그 포스트 4편 |
| **① Git 추적** | `tracks/` | 11 | 1 *(+심볼릭링크 10)* | `tracks/README.md` 1 + `../practice/*` 심볼릭 링크 10 |
| **①+② 혼합** | `practice/` | 1,558 | 3,210 | 추적: 509카타의 `main.*`·`test.*`·`PITFALLS.md`·`bad/good_code.cpp`; 로컬: `README.md`·`.skeleton/*`·Java `.class`(118) |
| **② 로컬 전용** | `docs/` · `contents/` · `.vscode/` | 0 | 239 + 9 + 1 = 249 | `docs/`(메타 JSON/MD 5 + `.ocr-cache/` 234) + 9권 PDF + `.vscode/tasks.json` |
| **합계** | — | **1,617** | **3,543** | `.git/` 제외 실측치 |

### 6.2 최하단 말단 파일 포함 `tree` 구조

```text
coding-style-refactoring-principles/               # [Git 추적 1,617개 | 디스크 3,543개]
├── .gitignore                                     # [TR] 빌드산출물(*.class,*.out), contents/, docs/, README/skeleton 제외
├── .mailmap                                       # [TR] 전역 Git 저자 매핑 안내
├── .source-header.json                            # [TR] source-header 린트 포함/제외 규칙
├── AGENTS.md                                      # [TR] AI 페어 프로그래밍 폐쇄 루프 지침
├── CHEATSHEET.md                                  # [TR] CLI·테스트 스타일·리팩터링 트레이드오프·런타임 1장 치트시트
├── GEMINI.md                                      # [TR] Gemini 어시스턴트 전용 언어버전·테스트·리팩터링 지침
├── LICENSE                                        # [TR] AGPL-3.0 전문
├── PRACTICE_GUIDE.md                              # [TR] 다국어 수련 폐쇄 루프 가이드
├── PROJECT_STRUCTURE.md                           # [TR] 저장소 아키텍처·디렉터리 트리 상세 설계서
├── README.md                                      # [TR] 9대 명저 501카타 + 4대 도메인 카타 뱅크 개요
├── contents-overview-tocs.md                      # [UN] 9대 명저 원서/OCR 대조 무축약 마스터 목차 (82 KB)
├── .vscode/tasks.json                             # [UN] VS Code 현재 카타 Run/Test 태스크 단축 연결
├── context/                                       # [TR 7파일] AI 코딩 어시스턴트 주입용 9대 명저 원칙 팩
│   ├── .cursorrules                               # [TR] Cursor IDE 주입용 핵심 원칙
│   ├── UNIVERSAL_CODING_RULES.md                  # [TR] Claude/ChatGPT/Windsurf 범용 시스템 프롬프트 지침
│   ├── .github/copilot-instructions.md            # [TR] GitHub Copilot 저장소 지침
│   └── modules/
│       ├── module_01_code_quality_and_contracts.md       # [TR] 코드 품질·계약·마이크로 설계
│       ├── module_02_unit_testing_and_tdd.md             # [TR] 단위 테스트·TDD·검증 (Khorikov/Beck/Langr)
│       ├── module_03_refactoring_mechanics_and_smells.md # [TR] 리팩터링 절차·24대 코드 악취 (Fowler)
│       └── module_04_evolutionary_patterns_and_legacy.md # [TR] 패턴 진화·레거시 Seam/Sprout (Kerievsky/Feathers)
├── tips/                                          # [TR 6파일] 스니펫 Record + 8대 얼개 블로그 포스트 4편
│   ├── snippets.md                                # [TR] 8건(PENDING_REVIEW) 스니펫 대시보드
│   ├── snippets_registry.json                     # [TR] 8건 SHA-256 검증 상태 Record
│   └── posts/
│       ├── 2026-10-25-encapsulate_collection.md          # [TR] Encapsulate Collection 리팩터링 포스트
│       ├── 2026-10-25-humble_object_pure_calculation.md  # [TR] Humble Object 순수 계산 분리 포스트
│       ├── 2026-10-25-legacy_seam_interface.md           # [TR] 레거시 Seam 인터페이스 분리 포스트
│       └── 2026-10-25-money_value_object.md              # [TR] TDD 삼각측량 Money 값 객체 포스트
├── scripts/                                       # [TR 25 + UN 26 소스 + UN 14 pyc = 65파일]
│   ├── apply_file_frontmatter.py                  # [TR] practice/ 말단 파일 source-header 멱등 주입기
│   ├── cxx_wrapper.sh                             # [TR] C++ [[snippet]]/@snippet 공백 치환 g++ 래퍼
│   ├── generate_all_contents.py                   # [TR] contents_data → tracks/ 스캐폴드 생성 + 4언어 구문 검증
│   ├── generate_katas.py                          # [TR] scripts/data → practice/10_refactoring_katas 생성 + C++17 검증
│   ├── generate_missing_content_katas.py          # [TR] katas_expansion 확장 카타 일괄 기록 생성기
│   ├── generate_testing_and_refactoring_metadata.py # [TR] 테스트/리팩터링 트레이드오프 메타 JSON·MD 생성기
│   ├── generate_tree_metadata.py                  # [TR] 무축약 목차 ↔ 카타 대조 → docs/TREE_METADATA.{json,md}
│   ├── generate_unabbreviated_tocs.py             # [UN] docs/.ocr-cache → contents-overview-tocs.md 생성기 (1,439L)
│   ├── header_keep.py                             # [TR] 재생성 시 source-header 보존 도우미
│   ├── help.sh                                    # [TR] CLI 치트시트 출력
│   ├── locate.py · locate.sh                      # [TR] 도서·파트·챕터·카타·원서페이지 카드/트리 네비게이터
│   ├── ocr_cache.py · ocr_pdf.swift               # [UN] docs/.ocr-cache 목차 OCR 파이프라인
│   ├── patch_missing_chapters.py                  # [UN] 누락 챕터 카타 일괄 보충 패치 스크립트 (779L)
│   ├── reset.sh                                   # [TR] main.*/test.* → .skeleton/ 복원
│   ├── run.sh                                     # [TR] C++/TS/Java/Python 자동감지 통합 실행·테스트기 (--test)
│   ├── snippets.py · snippets.sh                  # [TR] @snippet 추출·검증·블로그 발행·린트 CLI 및 래퍼
│   ├── sync_all.sh                                # [TR] 4단계(프론트매터→트리검증→메타검증→스니펫) 마스터 동기화
│   ├── test.sh                                    # [TR] run.sh --test 전용 채점 진입점
│   ├── test_apply_file_frontmatter.py             # [TR] apply_file_frontmatter.py unittest
│   ├── test_header_keep.py                        # [TR] header_keep.py unittest
│   ├── validate_content_data.py                   # [TR] docs/ 3대 JSON 메타(1,301노드) + tracks/ 카타 무결성 검증기
│   ├── data/                                      # [TR 5파일] 10_refactoring_katas 4대 도메인 카타 데이터
│   │   └── {__init__.py, cat01_code_quality.py, cat02_unit_testing.py, cat03_refactoring_smells.py, cat04_legacy_and_patterns.py}
│   └── contents_data/                             # [UN 22파일] 9대 명저 ITEMS + 레지스트리 + 확장 카타 데이터
│       ├── {__init__.py, content01_code_complete.py ~ content09_junit_action.py, content_metadata_registry.py}
│       └── katas_expansion/{__init__.py, batch2_expansion.py, batch3_expansion.py, content01~03·05~09_expansion.py}
├── tracks/                                        # [TR 11항목] README.md + 10개 심볼릭 링크(`../practice/01..10_*`)
├── docs/                                          # [UN 239파일]
│   ├── {CONTENT_METADATA_AND_TOC.json, TESTING_AND_REFACTORING_METADATA.{json,md}, TREE_METADATA.{json,md}}
│   └── .ocr-cache/{bin/ocr_pdf, 01_code_complete_toc/ ~ 09_junit_in_action_toc/} (234파일)
├── contents/                                      # [UN 9파일] 9대 명저 원서 PDF
├── content_data/                                  # [UN] 빈 디렉터리
└── practice/                                      # [TR 1,558 + UN 1,652 = 3,210파일 | 10트랙 509카타]
    ├── 01_code_complete/01_welcome_to_construction/01_core_example/  # [대표 ①: 9대 명저 표준 카타 (C++/TS/Java/Py)]
    │   ├── {PITFALLS.md, main.cpp, test.cpp}      # [TR] (언어별 main.ts/test.ts, Main.java/Test.java, main.py/test.py)
    │   └── {README.md, .skeleton/{main.cpp, test.cpp}}  # [UN]
    └── 10_refactoring_katas/01_code_quality/01_make_code_hard_to_misuse/  # [대표 ②: 4-File Formula 리팩터링 카타]
        ├── {PITFALLS.md, bad_code.cpp, good_code.cpp, main.cpp, test.cpp} # [TR 5파일]
        └── {README.md, .skeleton/{main.cpp, test.cpp}}                    # [UN]
```

### 6.3 루트·`context/`·`scripts/`·`tips/`·말단 파일 역할·동작·입출력 표

#### (1) 루트·`context/`·`tips/`·`tracks/` 개별 파일

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`AGENTS.md`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/AGENTS.md) · [`GEMINI.md`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/GEMINI.md) · [`CHEATSHEET.md`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/CHEATSHEET.md) | AI 지침 · 1장 치트시트 | 9대 명저 501카타 폐쇄 루프, 테스트 스타일, 리팩터링 트레이드오프, 4언어 런타임 표준 요약 | AI 에이전트 · 학습자 | 일관된 코드·테스트·리팩터링 가이드 |
| [`README.md`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/README.md) · [`PRACTICE_GUIDE.md`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/PRACTICE_GUIDE.md) · [`PROJECT_STRUCTURE.md`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/PROJECT_STRUCTURE.md) | 개요·실습·설계서 | 저장소 비전, 실행/채점 워크플로, 디렉터리 설계 의도 명세 | 학습자·기여자 열람 | 온보딩 및 아키텍처 기준 |
| [`contents-overview-tocs.md`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/contents-overview-tocs.md) *(UN)* | 9대 명저 무축약 마스터 목차 | 9권 원서 PDF·OCR 캐시를 전수 대조한 173장·1,072절 무축약 목차 | `generate_unabbreviated_tocs.py` | `generate_tree_metadata.py` 파싱 입력 |
| [`context/.cursorrules`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/context/.cursorrules) · [`context/.github/copilot-instructions.md`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/context/.github/copilot-instructions.md) · [`context/UNIVERSAL_CODING_RULES.md`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/context/UNIVERSAL_CODING_RULES.md) | AI 도구별 코딩 규율 팩 | Cursor·Copilot·Claude/ChatGPT에 주입해 테스트 선행, 리팩터링 내성, Fail-Fast, 불변성, 24대 악취, Seam 원칙 강제 | IDE/LLM 시스템 컨텍스트 | 규율 준수 코드 생성·리뷰 |
| [`context/modules/module_01..04_*.md`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/context/modules) *(4개)* | 4대 도메인 심화 컨텍스트 | ① 코드 품질·계약, ② 단위 테스트·TDD, ③ 리팩터링·악취, ④ 진화적 패턴·레거시 심화 원칙 제공 | 도메인별 작업 컨텍스트 | 심화 설계·리팩터링 기준 |
| [`tips/snippets.md`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/tips/snippets.md) · [`tips/snippets_registry.json`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/tips/snippets_registry.json) · [`tips/posts/*.md`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/tips/posts) *(6개)* | 스니펫 Record · 블로그 4편 | `10_refactoring_katas`에서 추출한 8건 스니펫 SHA-256 레지스트리 + 8대 얼개 기술 블로그 포스트 4편 | `scripts/snippets.py` | 스니펫 검증 대시보드 · 블로그 포스트 |
| [`tracks/README.md`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/tracks/README.md) · `tracks/01..10_*` *(심볼릭 링크 10개)* | 트랙 진입점 별칭 | 10개 트랙 경로를 `../practice/<slug>`로 연결해 구 `tracks/` 명령어와 `practice/` 표준 구조 양립 | `run.sh`, `test.sh`, `locate.sh` | 동일 카타 실물 경로 해석 |
| [`.vscode/tasks.json`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/.vscode/tasks.json) *(UN)* | VS Code 실행/테스트 태스크 | 현재 열린 카타 폴더(`${fileDirname}`)에 `./scripts/run.sh`·`./scripts/test.sh`를 기본 빌드/테스트 단축키로 바인딩 | VS Code 빌드/테스트 실행 | 터미널 즉시 실행·채점 |

#### (2) `scripts/` 전체 개별 파일 (추적 25개 + 로컬 26개 소스)

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`scripts/run.sh`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/run.sh) | 4개 언어 통합 고속 실행기 | 폴더 내 파일 확장자(`main.cpp`, `main.ts`, `Main.java`, `main.py`)를 자동 감지해 `cxx_wrapper.sh`+`g++`/`clang++`, Node/TS, `javac`/`java`, `python3`로 실행 또는 `--test` 채점 | `<카타_폴더_경로> [--test]` | 프로그램 stdout 또는 `[ PASS ]`/`[ FAIL ]` |
| [`scripts/test.sh`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/test.sh) | 단위 테스트 전용 래퍼 | 대상 카타 폴더를 `scripts/run.sh <dir> --test`로 위임 실행 | `<예제_폴더_경로>` | 테스트 PASS/FAIL 및 종료코드 |
| [`scripts/cxx_wrapper.sh`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/cxx_wrapper.sh) | C++ 스니펫 투명 래퍼 | `[[snippet]]`/`@snippet` 태그를 동일 길이 공백으로 치환한 임시 소스를 컴파일러에 전달 | `<compiler> <args> <src.cpp>` | 컴파일 산출물 (줄번호 보존) |
| [`scripts/locate.sh`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/locate.sh) · [`scripts/locate.py`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/locate.py) | 위치·목차 네비게이터 | 경로나 키워드로 도서·파트·챕터·카타·원서 페이지·실행 명령을 카드 박스나 목차 트리로 출력 | `[경로\|키워드\|--tree]` | 카드 박스 / 9대 명저 트리 stdout |
| [`scripts/reset.sh`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/reset.sh) · [`scripts/help.sh`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/help.sh) | 스켈레톤 리셋 · 치트시트 | `.skeleton/` 사본으로 `main.*`/`test.*` 복원 / 전체 CLI 명령어 요약 출력 | `<폴더>` / 없음 | 초기화된 카타 / 도움말 stdout |
| [`scripts/snippets.sh`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/snippets.sh) · [`scripts/snippets.py`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/snippets.py) | 스니펫·블로그 관리자 | `@snippet` 코드 추출, 레지스트리 등록, 사람 검증(`--verify`), 마크다운/블로그 포스트 발행, 린트 수행 | `practice/**`, `tips/snippets_registry.json` | `tips/snippets.md`, `snippets_registry.json`, `tips/posts/*.md` |
| [`scripts/sync_all.sh`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/sync_all.sh) | 4단계 마스터 동기화기 | ① 프론트매터 동기화 → ② 목차 트리 검증 → ③ 메타데이터 검증 → ④ `tips/` 스니펫·블로그 갱신 일괄 실행 | 저장소 전체 | 동기화된 헤더·메타·팁 + 감사 로그 |
| [`scripts/apply_file_frontmatter.py`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/apply_file_frontmatter.py) · [`scripts/header_keep.py`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/header_keep.py) | 프론트매터 주입 · 헤더 보존 | `practice/` 말단 파일(C++/TS/Java/Py/Sh/Md)에 `source-header` 멱등 주입(`tracks/` 심볼릭링크 중복 제외) 및 재생성 시 헤더 보존 | `practice/**` | 정규화·보존된 헤더 |
| [`scripts/test_apply_file_frontmatter.py`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/test_apply_file_frontmatter.py) · [`scripts/test_header_keep.py`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/test_header_keep.py) | 생성기 자체 unittest | 프론트매터 변환·제외 규칙(`practice/**/main.*`, `README.md`)·`keep_header` 멱등성 검증 | 임시 파일 픽스처 | unittest PASS/FAIL |
| [`scripts/generate_all_contents.py`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/generate_all_contents.py) | 9대 명저 기본 생성기 | `scripts/contents_data/`의 `ITEMS`로 `tracks/` 아래 `README`·`main`·`test` 스캐폴드 생성 및 4개 언어 구문 전수 검증 | `scripts/contents_data/content01..09_*.py` | `practice/01..09_*/**` |
| [`scripts/generate_missing_content_katas.py`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/generate_missing_content_katas.py) | 확장 카타 생성기 | `katas_expansion/` 확장 카타 데이터를 `tracks/` 아래 `main`·`test`·`README`로 일괄 기록 | `scripts/contents_data/katas_expansion/*.py` | 추가 확장 카타 파일 |
| [`scripts/generate_katas.py`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/generate_katas.py) + [`scripts/data/{__init__,cat01..04}.py`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/data) *(6개)* | 4-File Formula 카타 생성기 | 4대 도메인(`cat01`~`cat04`) 데이터로 `practice/10_refactoring_katas/`의 `bad_code.cpp`, `good_code.cpp`, `main.cpp`, `test.cpp`, `README.md` 생성 + C++17 검증 | `scripts/data/cat01..04_*.py` | `practice/10_refactoring_katas/**` (8카타) |
| [`scripts/generate_tree_metadata.py`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/generate_tree_metadata.py) | 트리 메타데이터 생성기 | `contents-overview-tocs.md` 파싱 + `tracks/` 카타 대조 → 1,301개 계층 노드 JSON/MD 내보내기 | `contents-overview-tocs.md`, `tracks/**` | `docs/TREE_METADATA.{json,md}` |
| [`scripts/generate_testing_and_refactoring_metadata.py`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/generate_testing_and_refactoring_metadata.py) | 테스트·리팩터링 메타 생성기 | 테스트 적용 원리·리팩터링 트레이드오프 상수 테이블을 구조화 JSON/MD로 직렬화 | 내장 공학 메타 상수 | `docs/TESTING_AND_REFACTORING_METADATA.{json,md}` |
| [`scripts/validate_content_data.py`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles/scripts/validate_content_data.py) | 메타·카타 무결성 검증기 | `docs/` 3종 JSON(9대 명저 173장·1,072절·1,301노드) 스키마 및 `tracks/` 카타 파일 존재 전수 검증 | `docs/*.json`, `tracks/**` | 검증 리포트 및 종료코드 |
| `scripts/generate_unabbreviated_tocs.py` · `ocr_cache.py` · `ocr_pdf.swift` · `patch_missing_chapters.py` *(UN, 4개)* | 로컬 OCR·목차·보충 도구 | PDF 목차 OCR(`docs/.ocr-cache/`), 무축약 목차 생성(`contents-overview-tocs.md`), 누락 챕터 패치 | `contents/*.pdf`, `docs/.ocr-cache/` | `contents-overview-tocs.md`, 보충 카타 |
| `scripts/contents_data/{content01..09_*.py, content_metadata_registry.py, katas_expansion/*}` *(UN, 22개)* | 도서별 `ITEMS`·확장 데이터 | 9대 명저별 챕터·절·페이지·다국어 예제 데이터 및 레지스트리(`docs/CONTENT_METADATA_AND_TOC.json` 익스포트) | 원서/OCR 정제 | `generate_*` 입력 · 메타 JSON |

### 6.4 9대 명저 + 4대 도메인 카타 뱅크 전수 목록 및 다국어 분포 (`practice/` ↔ `tracks/`)

| 트랙 (`practice/` · `tracks/`) | 원서 / 도메인 | 주 실습 언어 | 카타 수 (`.skeleton` 제외) | Git 추적 파일 | 디스크 총 파일 | 카타 파일 템플릿 |
| :--- | :--- | :--- | --: | --: | --: | :--- |
| `01_code_complete` | Code Complete 2 (`Code-Complete-2.pdf`) | **C++** (`.cpp`) | 87 | 261 | 522 | `main.cpp`, `test.cpp`, `PITFALLS.md` (+로컬 `README.md`, `.skeleton/`) |
| `02_good_code_bad_code` | 굿 코드, 배드 코드 (`굳코드-배드코드.pdf`) | **TypeScript** (`.ts`) | 69 | 207 | 414 | `main.ts`, `test.ts`, `PITFALLS.md` (+로컬 `README.md`, `.skeleton/`) |
| `03_refactoring_2nd` | 리팩터링 2판 (`리팩터링-2판.pdf`) | **TypeScript** (`.ts`) | 72 | 216 | 432 | `main.ts`, `test.ts`, `PITFALLS.md` (+로컬 `README.md`, `.skeleton/`) |
| `04_refactoring_to_patterns` | 패턴을 활용한 리팩토링 (`패턴을-활용한-리팩토링.pdf`) | **Java** (`.java`) | 29 | 87 | 174 | `Main.java`, `Test.java`, `PITFALLS.md` (+로컬 `README.md`, `.skeleton/`) |
| `05_legacy_code` | 레거시 코드 활용 전략 (`레거시코드활용전략.pdf`) | **C++** (`.cpp`) | 70 | 210 | 420 | `main.cpp`, `test.cpp`, `PITFALLS.md` (+로컬 `README.md`, `.skeleton/`) |
| `06_tdd` | 테스트 주도 개발 (`테스트-주도-개발.pdf`) | **Java + Python** (1부 Java 54, 2부 Py 55) | 47 | 156 | 342 | `Main.java`/`Test.java` 또는 `main.py`/`test.py` + `PITFALLS.md` |
| `07_unit_testing` | 단위 테스트 (`유닛-테스팅-단위-테스트.pdf`) | **TypeScript** (`.ts`) | 32 | 96 | 192 | `main.ts`, `test.ts`, `PITFALLS.md` (+로컬 `README.md`, `.skeleton/`) |
| `08_pragmatic_unit_testing` | 자바와 JUnit을 활용한 실용주의 단위 테스트 | **Java** (`.java`) | 48 | 144 | 367 | `Main.java`, `Test.java`, `PITFALLS.md` *(+로컬 컴파일 `.class`)* |
| `09_junit_in_action` | JUnit in Action 3rd (`Junit-In-Action-3th.pdf`) | **Java** (`.java`) | 47 | 141 | 282 | `Main.java`, `Test.java`, `PITFALLS.md` (+로컬 `README.md`, `.skeleton/`) |
| `10_refactoring_katas` | 4대 도메인 실전 카타 뱅크 (`01_code_quality`~`04_legacy_and_patterns`) | **C++** (`.cpp`) | 8 | 40 | 65 | **4-File Formula**: `bad_code.cpp`, `good_code.cpp`, `main.cpp`, `test.cpp`, `PITFALLS.md` (+로컬 `README.md`, `.skeleton/`) |
| **합계** | **9대 명저 (501) + 4대 도메인 카타 뱅크 (8)** | **4개 언어 (C++·TS·Java·Py)** | **509** | **1,558** | **3,210** | — |

---

## 7. 6개 저장소 횡단 관찰 및 구조적 특이사항 요약

1. **Git 추적 경계와 로컬 물질화 규모의 극명한 대비**:
   - `handcrafted-cpp`(추적 56 vs 디스크 84,506)와 `handcrafted-python`(추적 340 vs 디스크 302,574)은 Git 저장소를 경량 엔진·규약 중심으로 유지하면서 로컬에 수만~수십만 개 카타·OCR/VLM 캐시·빌드 산출물을 재생성하는 **생성기-중심(Scaffold Engine) 극단형**입니다.
   - 반대로 `coding-style-refactoring-principles`(추적 1,617 / 디스크 3,543)와 `devOps-LifeCycle`(추적 1,064 / 디스크 1,232)은 실습 코드·IaC·TLA+·Backlog 자체가 Git에 직접 버전 관리되는 **아티팩트-추적형**입니다.
2. **성숙도 격차**:
   - **최고 성숙(파이프라인·자동검증 완비)**: `handcrafted-python`(39개 5계층 엔진 모듈 + 82편 학술 추적 + 15권 18,179카타 0오류 감사 + `doctree` 위임 진행 중), `devOps-LifeCycle`(36모듈·30시나리오·66쌍 TLA+·OPA·9단계 PR CI), `coding-style-refactoring-principles`(509 다국어 카타 + AI 컨텍스트 팩), `handcrafted-cpp`(2,590 카타 + Fast-path GTest + 3,686 심볼 색인).
   - **중간 성숙(멀티 DBMS 컨테이너 완비, 일부 도서 1카타 시드)**: `databases`(4대 OCI DB 컨테이너·7대 DBMS 문서 완비, 1~3권에 31카타 집중, 4~8·13·16~18권은 각 1카타 시드).
   - **초기 골격 단계**: `handcrafted-java`(총 105파일; JLS 25 Ch01~Ch19 스텁과 스타터 카타 1개만 존재하며 `contents/`·`content_data/` 5대 도메인 폴더와 `.opensource/Pro-Spring-7/`은 빈 상태).
3. **`doctree` 통합 수렴 중**:
   - `handcrafted-python`의 워킹 트리 변경 11건(`scripts/handcrafted/` 8개 모듈의 `doctree.pipeline.*` 위임, `ocr_pdf*` 삭제, `.doctree-track.yaml` 신설)은 개별 저장소에 중복 존재하던 OCR/VLM/구조화/스니펫 도구를 형제 저장소 [`../doctree`](file:///Users/coralstay/githubs/freeride/doctree)로 수렴시키는 현재 진행형 리팩터링의 직접 증거입니다.
