# 관점 02. 빅테크 팀 엔지니어링 · 코드 품질 표준 (*Google SWE*)

- **공인 기준 출처**:
  - Titus Winters, Tom Manshreck, Hyrum Wright, *Software Engineering at Google* (O'Reilly, 2020)
  - Tom Long, *Good Code, Bad Code* (Manning, 2021)
  - *Google Engineering Practices Documentation* (*How to Do a Code Review*, *Google Style Guides*)
- **상위 목차**: [`README.md`](./README.md) · **실제 코드 구현 결정 및 라인(`#L`) 매핑**: [`07-code-decisions-and-implementation-evidence.md#2`](./07-code-decisions-and-implementation-evidence.md#2-빅테크-팀-엔지니어링--코드-품질-표준-02-대응)

---

## 기준 2-1. 시간과 환경 변화에 견디는 표준 이식성 (*Time, Change & Portability*)
> 특정 로컬 셸이나 일시적 환경에만 돌아가는 비표준 문법을 피하고, Google 스타일 가이드·POSIX 표준·PEP 규약을 적용해 다른 머신과 미래 시점에도 깨지지 않게 만드는 습관입니다.

| 시기 | 시기별 프롬프트 사용 변화 | 실제 프롬프트 원문 증거 ([ALL_PROMPTS_DATASET.jsonl](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl)) | 디스크 실물 증거물 |
| :--- | :--- | :--- | :--- |
| **1기**<br>(`08.17~09.03`) | 시각적 규칙은 Google Shell Style Guide를 따르되, Bash 전용 문법(Bashism)을 전면 배제하고 순수 POSIX `sh`로 통일 | • [#L647](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L647)·[#L651](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L651) (`08-27`): *"기본 포맷은 Google을 벤치마킹... Bash 전용 문법 부분만 POSIX 표준 규칙으로 대체"* / *"모든 sh에 posix만 사용해라. 호환성을 최대한 높인다."*<br>• [#L662](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L662) (`08-28`): *"dash야? sh 야? posix 만 써야하는데?"* | • POSIX `sh` + `ShellCheck` 통과 스크립트: [`dev-toolchain`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain) |
| **2기**<br>(`09.03~10.22`) | 특정 AI 벤더 전용 포맷에 종속되지 않도록 범용 마크다운·표준 Git 트레일러 규약을 채택 | • [#L2251](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L2251) (`10-21`): 특정 도구 전용 통로 배제 지시 | • 표준 Git 트레일러 기반 커밋 훅: [`coding-agent-git-commit-tool`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool) |
| **3기**<br>(`10.22~11.12`) | 에디터·IDE가 바뀌어도 동일한 작업 환경을 쓰도록 Vim/JetBrains/VSCode 통합 설정과 PEP/유니코드 NFC 정규화 적용 | • [#L2503](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L2503) (`10-24`): *"어디든 가서 스크립트나 설치를 실행하면 지금 설정하는 설정들 그대로 적용되게"* | • 크로스 IDE 단축키 SSOT: [`omnivim`](file:///Users/coralstay/githubs/dev-tools/omnivim)<br>• macOS NFD/NFC 정규화 처리: [`central-docs-collector.py`](file:///Users/coralstay/githubs/dev-tools/central-docs-collector/central-docs-collector.py#L845-L856) |
| **4기 · 진행 중**<br>(`11.12~현재`) | macOS(Mach-O) 호스트와 Linux(ELF) 타깃 VM 양쪽 동시 무경고 컴파일·심볼 정합성 확보 및 전 저장소 `진입점 sh + 내부 py` 이식성 전환(`decision-26`) 실험 중 | • [#L4109](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L4109) (`11-12`): *"원격 라이브 실행 시 macOS Mach-O 바이너리 오프셋이 Linux ELF 주소에 섞이지 않도록 분리하라."* | • 멀티 플랫폼 빌드·원격 실행기: [`kray/remote_target.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/kray/remote_target.py) |

---

## 기준 2-2. 작은 변경 단위(*Small CLs*)와 원자적 1파일 태스크 분해
> 리뷰와 롤백이 불가능한 거대 일괄 수정을 막고, 한 번에 한 가지 논리적 변경(말단 태스크 1파일 수정, 작은 커밋 분리)만 담도록 통제하는 습관입니다.

| 시기 | 시기별 프롬프트 사용 변화 | 실제 프롬프트 원문 증거 ([ALL_PROMPTS_DATASET.jsonl](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl)) | 디스크 실물 증거물 |
| :--- | :--- | :--- | :--- |
| **1기**<br>(`08.17~09.03`) | 스테이징된 변경을 논리 단위로 쪼개어 커밋하게 하고, 과도한 diff는 커밋을 막도록 설계 | • [#L75](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L75) (`08-19`): *"두 개로 나눠서 커밋해야지. 지금 스테이지에 올라온거 내리고"*<br>• [#L318](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L318) (`08-21`): *"작은 커밋을 강제하려는게 목적이고. 실패시 커밋을 막아."* | • 커밋 범위 검사 설계 기점 |
| **2기**<br>(`09.03~10.22`) | `Epic → Story → Task` 분해 시 말단 리프 태스크는 **1파일만 수정**한다는 원자화 규칙과 스코프 검사 훅 도입 | • [#L1355](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L1355) (`09-10`): *"항상 리프노드(마지막 단말 노드는 1파일만 수정한다) 라는 규칙을 명시해."*<br>• [#L1942](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L1942) (`09-26`): *"태스크는 파일단위이고, 그 태스크 아래에 함수단위 까지 설계한다. 커밋단위는 함수단위이고."* | • 태스크 스코프 이탈 차단 훅: [`backlog_commit_scope.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/backlog_commit_scope.py) |
| **3기**<br>(`10.22~11.12`) | 대량 실행 전 반드시 **1사이클·단일 샘플**부터 작게 돌려 눈으로 확인한 뒤 확장 | • [#L3606](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L3606) (`11-06`): *"일단 작게 하나 돌려보자."* | • 샘플 검증 우선 파이프라인: [`handcrafted-python`](file:///Users/coralstay/githubs/freeride/handcrafted-python) |
| **4기 · 진행 중**<br>(`11.12~현재`) | 오케스트레이터도 단일 에이전트 최소 실행부터 검증하고, `chmod`·문서 1줄까지 저장소별 독립 카드로 쪼개는 실험 진행 중 | • [#L4200](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L4200) (`11-17`): *"그 오케스트레이터 런 작게 하나의 에이전트만 만들어서 실행해보자."* | • 최소 실행 검증 계획서: [`agent__claude__plans__agent-orchestrator-min-run.md`](file:///Users/coralstay/central-docs/agent__claude__plans__agent-orchestrator-min-run.md) |

---

## 기준 2-3. 엄격한 메인테이너 코드 리뷰 · 가짜 커버리지 배격 (*Code Review & Behavior Testing*)
> 숫자만 채운 빈 테스트(`EXPECT_TRUE(true)`)나 시뮬레이터 폴백 눈속임을 배격하고, 정확성·보안·성능·계약 위험 순으로 실제 코드(`file:line`)를 대조하는 습관입니다.

| 시기 | 시기별 프롬프트 사용 변화 | 실제 프롬프트 원문 증거 ([ALL_PROMPTS_DATASET.jsonl](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl)) | 디스크 실물 증거물 |
| :--- | :--- | :--- | :--- |
| **1기**<br>(`08.17~09.03`) | 정적 코드 생성 직후 실제 런타임 기동과 `ShellCheck` 정적 분석을 필수 통과 조건으로 요구 | • [#L14](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L14) (`08-18`): *"실제 스프링 부트 기동해봐. 에러 뜰꺼야."* | • CI 정적분석·테스트 워크플로 |
| **2기**<br>(`09.03~10.22`) | 린터가 잡는 스타일은 건너뛰고 **1.정확성 → 2.보안 → 3.신뢰성/성능 → 4.계약 파괴** 순으로 `file:line` 근거를 요구하는 메인테이너 리뷰 정립 + 테스트 파일 변조 방지 훅 구축 | • [#L1817](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L1817) (`09-24`): *"Flag issues a careful maintainer would block on before merge, in roughly this order: 1. Correctness... 2. Security... 3. Reliability & performance... 4. Contract risk... cite `file:line`, explain *why* it is wrong... Verify claims against the actual code rather than inferring from names."*<br>• [#L1088](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L1088) (`09-05`): SonarCloud 외부 정적분석 연동 | • 테스트 임의 삭제·완화 차단 훅: [`protect_tests.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/protect_tests.py) · [`require_coverage_on_done.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/require_coverage_on_done.py) |
| **3기**<br>(`10.22~11.12`) | 커버리지 숫자용 가짜 테스트('가짜 그린')와 시뮬레이터 폴백 치팅을 적발·제거하고 실커널 라이브 통과 강제 | • [#L4109](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L4109) (`11-12`): *"tracer_daemon이 실패하거나 이벤트가 0건일 때 조용히 시뮬레이터로 폴백해 [PASS]를 주는 치팅 로직을 제거하라"* | • 시뮬레이터 폴백 제거 검증 스위트: [`ebpf-wire-to-code-tracer/kray/`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/kray) |
| **4기 · 진행 중**<br>(`11.12~현재`) | 고부하 병렬 실행 시 간헐 지연(1.6s)과 비루트 권한 오류(`HTTP 500`)까지 잔여 결함으로 투명하게 분리·재검증 진행 중 | • [#L4329](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L4329) (`11-22`): 7대 실커널 통과 확인 후 잔여 마감 이슈 4건(`P6`, `P7`, `P8b`, `.eh_frame`) 정밀 재검증 | • 다중 패스 감사 보고서: [`agent__gemini__antigravity-cli__brain__d7d7085d__audit_20_passes_report.md`](file:///Users/coralstay/central-docs/agent__gemini__antigravity-cli__brain__d7d7085d__audit_20_passes_report.md) |

---

## 기준 2-4. 코드로서의 문서화(*Docs-as-Code*) · 의사결정 근거(ADR) 추적
> 코드 본문 가독성을 해치지 않으면서도 파일 헤더·하단 각주·ADR 문서로 **"왜 이렇게 짰고 어떤 대안을 버렸는지"**를 코드와 함께 버전 관리하는 습관입니다.

| 시기 | 시기별 프롬프트 사용 변화 | 실제 프롬프트 원문 증거 ([ALL_PROMPTS_DATASET.jsonl](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl)) | 디스크 실물 증거물 |
| :--- | :--- | :--- | :--- |
| **1기**<br>(`08.17~09.03`) | 처음 보는 개발자도 프로젝트 목적·구조·제외 기술과 그 이유를 바로 읽을 수 있도록 문서 구조화 | • [#L97](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L97) (`08-19`): *"1. 목표 2. 사용방법 3. 관련파일 4. 동작 다이어그램 5. 소스코드 6. 이것으로 검토하지 않는 기술목록과 그 이유. 이렇게 정리"* | • 초기 회고·구조화 문서 템플릿 |
| **2기**<br>(`09.03~10.22`) | 파일 상단 구조화 헤더와 `backlog/decisions/` ADR 기록을 도입하고, 미결 사항조차 숨기지 않고 문서에 명시 | • [#L950](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L950) (`09-04`): *"구조화된 헤더를 적용... llm이 어떤 의도로 코드를 썼는지 알 수 있게 해주니까."*<br>• [#L1935](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L1935) (`09-26`): *"이건 아직 결정 못하고있다고 문서에 반영해서 커밋 푸쉬해."* | • 미결 사항 명세: [`03-미결-사항.md`](file:///Users/coralstay/githubs/coralstay-software-factory/design/4-구현-계획서/03-미결-사항.md)<br>• 107건 고유 ADR 색인: [`DECISIONS_INDEX.md`](file:///Users/coralstay/central-docs/DECISIONS_INDEX.md) |
| **3기**<br>(`10.22~11.12`) | 코드 줄 사이가 주석으로 지저분해지지 않도록 `# ---- 1` 번호만 매핑하고 설명은 파일 하단 노트로 분리하는 규격 창안 | • `11-06` (`source-header` 설계): 코드 인라인에는 번호 표식만 두고 하단에 상세 배경·관련 결정을 분리 기록 | • 헤더·하단 노트 검증 CLI: [`source-header`](file:///Users/coralstay/githubs/dev-tools/source-header) |
| **4기 · 진행 중**<br>(`11.12~현재`) | 기술 선택과 소스 파일 헤더 직하단에 `1. 왜(Why) · 2. 동작(How) · 3. 확인(Verify) · 4. 한계(Limit)` 4절(`Q001`)을 도입해 실험 중 | • [#L4550-L4552](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L4550-L4552) (`11-30`): 4단 프레임워크 전역 규칙 및 소스 파일 4절 주석 실험 착수 | • 전역 규칙 & 4절 린터(`TASK-44`): [`technical-decision-framework.md`](file:///Users/coralstay/.gemini/config/rules/technical-decision-framework.md) · [`CLAUDE.md`](file:///Users/coralstay/.claude/CLAUDE.md) · [`source-header.py#L81-L90`](file:///Users/coralstay/githubs/dev-tools/source-header/source-header.py#L81-L90) |
