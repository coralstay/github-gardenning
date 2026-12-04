# 관점 03. 전달 파이프라인 · 신뢰성(SRE) · 장애 대응 표준 (*DORA & Google SRE*)

- **공인 기준 출처**:
  - Nicole Forsgren, Jez Humble, Gene Kim, *Accelerate* (Google DORA 연구 정전, 2018~2025)
  - Betsy Beyer et al., *Site Reliability Engineering: How Google Runs Production Systems* (O'Reilly, 2016)
- **상위 목차**: [`README.md`](./README.md) · **실제 코드 구현 결정 및 라인(`#L`) 매핑**: [`07-code-decisions-and-implementation-evidence.md#3`](./07-code-decisions-and-implementation-evidence.md#3-전달-파이프라인--신뢰성sre--장애-대응-표준-03-대응)

---

## 기준 3-1. 선언적 개발 환경 재현성 · 버전 고정 코드화 (*Declarative Reproducible Environments*)
> "내 컴퓨터에서는 되는데요" 문제를 없애기 위해 언어 런타임·CLI 도구·가상환경·터미널 기동 절차를 선언적 파일(`.tool-versions`, `repos.tsv`, 부트스트랩 스크립트)로 코드화하는 습관입니다.

| 시기 | 시기별 프롬프트 사용 변화 | 실제 프롬프트 원문 증거 ([ALL_PROMPTS_DATASET.jsonl](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl)) | 디스크 실물 증거물 |
| :--- | :--- | :--- | :--- |
| **1기**<br>(`08.17~09.03`) | 파편화된 로컬 언어·빌드 도구를 단일 매니페스트로 설치·검증하는 CLI 구축 및 옆 터미널 클린 설치 실측 | • `08-24~29` (`EasyEnv` → `langtoolchain`): `curl` 다운로드부터 클린 설치 전 과정 실측 점검 | • 2계층 버전 고정 매니페스트: [`.tool-versions`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/.tool-versions) |
| **2기**<br>(`09.03~10.22`) | PC를 재부팅해도 스크립트 하나로 모든 작업 환경과 세션이 동일하게 복원되도록 런북·스크립트화 | • [#L1486](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L1486) (`09-12`): *"컴퓨터를 끄고 다시 오더라도 그냥 리드미 보고 쉘 하나 띄우면 터미널들 모두 열리고 작업하게."* | • 워크스페이스 상태 캡처·동기화 도구: [`dev-toolchain`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain) |
| **3기**<br>(`10.22~11.12`) | 사람이 잊기 쉬운 메모리·배포 절차를 문서 메모 대신 배포 스크립트 강제 절차로 전환 | • [#L2517](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L2517) (`10-24`): *"메모리 문제 때문에 생긴 절차는 까먹을 수 있으니 이를 강제해야해. 배포 스크립트나 뭐 그런 방식으로"* | • 로컬 VM/k3s 인프라 코드: [`toy-project/terraform/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws) |
| **4기 · 진행 중**<br>(`11.12~현재`) | `workspace/*.tsv` 3종 매니페스트 및 macOS `launchd` 3시간 주기 자동 스냅샷을 운용하며 `freeride` 17개 트랙 재구성 실험 중 | • [#L4497](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L4497) (`11-29`): *"런치d를 쓰자... 남기는 모든 흔적들 빠짐없이 검증하려면 어떻게 해야할까?"* | • `launchd` 자동화 내장 수집기: [`central-docs-collector.py`](file:///Users/coralstay/githubs/dev-tools/central-docs-collector/central-docs-collector.py#L228-L230) |

---

## 기준 3-2. 명령 멱등성(*Idempotency*) · 실패 시 복구 계약 정의
> 같은 명령을 여러 번 다시 실행해도 상태가 깨지지 않게(멱등성) 만들고, 중간 실패 시 어떻게 멈추고 복구할지 계약을 구현 전에 먼저 못 박는 SRE 습관입니다.

| 시기 | 시기별 프롬프트 사용 변화 | 실제 프롬프트 원문 증거 ([ALL_PROMPTS_DATASET.jsonl](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl)) | 디스크 실물 증거물 |
| :--- | :--- | :--- | :--- |
| **1기**<br>(`08.17~09.03`) | 상태 파일 덮어쓰기 전후 동작 차이와 세션 중단 시 안전한 원복 경로를 먼저 확인 | • [#L59](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L59) (`08-19`): *"상태파일 덮어쓰기 전 후 동작이 어떤데"* | • 원자적 상태 갱신 스크립트 패턴 |
| **2기**<br>(`09.03~10.22`) | 설치 스크립트가 기존 사용자 설정 파일을 임의로 덮어쓰지 않고 차이를 보존하도록 불변 규칙(B4) 지정 | • [`agent-repo-split-record.md`](file:///Users/coralstay/central-docs/agent__claude__plans__agent-repo-split-record.md): 기존 지시문 덮어쓰기 금지 및 보존 규칙 | • 안전한 심링크·훅 설치기: [`coding-agent-git-commit-tool`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool) |
| **3기**<br>(`10.22~11.12`) | 파이프라인 코딩 착수 전 **개별 명령 합성성 + 멱등성 + 실패 시 동작 정의**를 선결 게이트로 고정 | • [#L3482](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L3482) (`11-04`): *"개별 명령어들을 정의하고, 멱등성을 보장해야하며, 각 개별명령어를 한번에 수행하는 하나의 명령어가 필요해... 명령어가 제대로 수행되지 않았을때의 동작도 정의해야해. 여기에 대해서 논의를 끝낸다음 결정하고 구현한다음 실험 설계를 다시 검증하고 실험을 수행하자."* | • `SIGKILL` 복구 및 멱등 검증 하네스: [`kray/remote_target.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/kray/remote_target.py) (`test-sigkill-recovery`) |
| **4기 · 진행 중**<br>(`11.12~현재`) | 원본 AI 로그 TTL 삭제에 대비한 Append-only 합집합 병합 및 `doctree scaffold --reset` 멱등 초기화(`2026-11-30`) 실험 중 | • [#L3655](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L3655)·[#L4497](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L4497): 원본 증발 대비 합집합 병합 및 감소 탐지 감사 | • 단조 증가 감사 리포트: [`COVERAGE_AUDIT.md`](file:///Users/coralstay/central-docs/COVERAGE_AUDIT.md)<br>• 안전 스켈레톤 리셋기: [`project_resetter.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/runtime_env/project_resetter.py#L66-L74) |

---

## 기준 3-3. 반복 수작업(*Toil*) 제거 자동화 및 운영 마찰 조율
> 반복되는 수동 점검(링크 깨짐, 시크릿 유출, 커밋 양식, 문서 수집)은 도구로 자동화하되, 자동화가 오히려 개발 속도를 과도하게 늦추면 즉시 경량화(`pre-commit → pre-push` 이동 등)하는 균형 감각입니다.

| 시기 | 시기별 프롬프트 사용 변화 | 실제 프롬프트 원문 증거 ([ALL_PROMPTS_DATASET.jsonl](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl)) | 디스크 실물 증거물 |
| :--- | :--- | :--- | :--- |
| **1기**<br>(`08.17~09.03`) | 쉘 코드 변경 시 수동 문서 동기화 누락을 막기 위해 CI 자동 검증 전환 판단 | • [#L77-L78](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L77-L78) (`08-19`): *"쉘 코드 변경되면 자동으로 업데이트하는건?"* → *"CI 첵이 맞는거같아."* | • 자체 CLI 도구 심링크 16종(`bin/` 총 55종): [`06-cli-tools-reference.md`](../maps/06-cli-tools-reference.md) |
| **2기**<br>(`09.03~10.22`) | 커밋 훅에 무거운 린트·테스트를 걸었다가 속도 저하를 실측하고, 로컬 커밋은 포맷만 검사·무거운 검증은 `pre-push`/CI로 분리 | • [`feedback_commit_hooks_slow_and_strict.md`](file:///Users/coralstay/central-docs/agent__claude__projects__simple-react-spring-web__memory__feedback_commit_hooks_slow_and_strict.md): 커밋 지연 마찰 확인 후 `pre-commit` 경량화 및 `pre-push` 분리 | • 분리된 푸시 검증 훅: [`pre_push_check.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/pre_push_check.py) · [`pre_push_coverage_check.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/pre_push_coverage_check.py) |
| **3기**<br>(`10.22~11.12`) | 일반 프로젝트와 `backlog` 프로젝트를 자동 판별(`backlog/config.yml` 유무)해 불필요한 절차 훅이 일반 작업에 개입하지 않게 분기 | • [`session_start.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/session_start.py#L55-L63): `is_backlog_project(cwd)` 조건부 활성화 | • 조건부 활성화 훅 설정: [`claude-code-agile-hooks`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks) |
| **4기 · 진행 중**<br>(`11.12~현재`) | 링크·수치·금기어 자동 검사기를 가동하는 한편, 실사용 중 드러난 3-훅 상호 교착(`DRAFT-12`) 등 운영 마찰을 계속 조율 중 | • [#L4326](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L4326) (`11-22`): 문서 간 수치·링크 정합성 전수 점검 자동화 | • 링크·금기어 자동 검사기: [`check_links.py`](file:///Users/coralstay/resume/verification/scripts/check_links.py) |

---

## 기준 3-4. 재현 실험 기반 근본 원인 분석(*RCA*) 및 무비난 장애 기록 (*Postmortem*)
> 간헐적 장애나 에이전트 사고를 "운 나쁜 일시 오류"로 넘기지 않고, 100% 재현되는 최소 코드로 원인을 증명한 뒤 재발 방지 자산(`troubleshooting`, `dead-end-registry`)으로 남기는 습관입니다.

| 시기 | 시기별 프롬프트 사용 변화 | 실제 프롬프트 원문 증거 ([ALL_PROMPTS_DATASET.jsonl](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl)) | 디스크 실물 증거물 |
| :--- | :--- | :--- | :--- |
| **1기**<br>(`08.17~09.03`) | 작업 과정의 명령어·로그·실패 경위를 빠짐없이 회고 문서로 아카이빙 | • [#L41](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L41) (`08-18`): *"검증 과정에서 쓰인 gh 명령어라든지 각종 명령어 로그들 모두 빠짐없이 기록해서 문서화해."* | • 초기 작업 회고 기록 체계 |
| **2기**<br>(`09.03~10.22`) | 에이전트가 이미 실패한 막다른 길(Dead-end)을 반복 시도하지 못하도록 실패 레지스트리 훅 구축 | • [#L1343](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L1343) (`09-10`): *"이 과정 중에 클로드를 사용하면서 만난 삽질기록들을 모두 기록하는 레포지토리야."* | • 실패 경로 재진입 차단 훅: [`dead_end_registry.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/dead_end_registry.py) |
| **3기**<br>(`10.22~11.12`) | `Secretive` SSH 에이전트 간헐 서명 실패를 결정론적 재현 코드로 고정하고 업스트림 이슈 제출용 기술 문서로 정리 | • [#L3716](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L3716)·[#L3842](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L3842) (`11-06`): *"실제 시크리티브 코드를 링크와 함께 명시하고, 유닉스 소켓 코드를 보여주고, 해결책을 C로 만들고, 이 내용을 이슈 정도로 보내는 걸로 하자. 어딘가 저장해둬야해."* | • 실전 장애 근본원인·재현 아카이브: [`troubleshooting-1.md`](file:///Users/coralstay/githubs/troubleshooting/troubleshooting-1.md) |
| **4기 · 진행 중**<br>(`11.12~현재`) | 데몬 어태치 레이스(`time.sleep(1.5)`), `except Exception: pass` 에러 삼킴, VM SSH 키체인 실패(`TASK-70`) 등 실전 근본원인 추적·개선 지속 중 | • [#L4109](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L4109) (`11-12`): *"맹목적인 time.sleep(1.5) 후 단발 소켓 전송 때문에... 0건이 수집된다. 어태치 완료를 확인한 뒤 트래픽을 발생시키고, except Exception: pass로 에러를 삼키지 마라."* | • 레이스 제거 및 에러 투명화 코드: [`ebpf-wire-to-code-tracer`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer) |
