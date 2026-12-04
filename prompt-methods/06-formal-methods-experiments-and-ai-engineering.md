# 관점 06. 정형 검증 · 통제 실험 · AI 컨텍스트 공학 표준

- **공인 기준 출처**:
  - Leslie Lamport, *Specifying Systems: The TLA+ Language and Tools* (Addison-Wesley, 2002)
  - Ron Kohavi, Diane Tang, Ya Xu, *Trustworthy Online Controlled Experiments* (Cambridge Univ. Press, 2020)
  - Chip Huyen, *AI Engineering* (O'Reilly, 2025) & Eric Wallace et al., *The Instruction Hierarchy* (`arXiv:2404.13208`, 2024)
  - Yubin Kim et al., *Towards a Science of Scaling Agent Systems* (Google Research, 2025)
- **상위 목차**: [`README.md`](./README.md) · **실제 코드 구현 결정 및 라인(`#L`) 매핑**: [`07-code-decisions-and-implementation-evidence.md#6`](./07-code-decisions-and-implementation-evidence.md#6-정형-검증--통제-실험--ai-컨텍스트-공학-표준-06-대응)

---

## 기준 6-1. 정형 불변식(*Invariant*) 명세 및 공허 참(*Vacuous Truth*) 검증
> 분산·커널·리팩터링 작업에서 절대 깨지면 안 되는 물리·상태 불변식(Invariant)을 먼저 세우고, 전제 조건이 한 번도 발동하지 않아 거짓으로 통과하는 '공허 참(Vacuous Property)'까지 의심해 점검하는 습관입니다.

| 시기 | 시기별 프롬프트 사용 변화 | 실제 프롬프트 원문 증거 ([ALL_PROMPTS_DATASET.jsonl](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl)) | 디스크 실물 증거물 |
| :--- | :--- | :--- | :--- |
| **1기**<br>(`08.17~09.03`) | TLA+ 시나리오에서 한 건의 공허 참 버그가 발견되자 **전체 시나리오에 동일한 `vacuous property` 결함이 없는지 전수 재검토** 지시 | • [#L622](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L622) (`08-27`): *"다른 시나리오에도 이런 vacuous property 버그 없는지 전부 재검토해줘."* | • 공허 참 교정 TLA+ 명세 아카이브: [`observability-only-baseline/spec.tla`](file:///Users/coralstay/central-docs/design__freeride__devOps-LifeCycle__specs__observability-only-baseline__spec.tla#L64-L85) |
| **2기**<br>(`09.03~10.22`) | 초기 설계 불변식(Plan v1 Invariants)을 별도 메모리로 고정해 에이전트 세션이 바뀌어도 계약이 흔들리지 않게 유지 | • [`plan-v1-invariants.md`](file:///Users/coralstay/central-docs/agent__claude__projects__simple-react-spring-web__memory__plan-v1-invariants.md): 아키텍처 불변식 고정 | • 백엔드·인프라 불변 조건 검증 스위트 |
| **3기**<br>(`10.22~11.12`) | 리팩터링 5대 정량 불변식(`#L2935`)과 리눅스 커널 네트워크 **4대 물리 불변식**(단조 증가 인과율, 연결/트랜잭션 분리, SoftIRQ PID 오염 방지, 바이트 디섹션)을 명문화 | • [#L3959](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L3959) (`11-11`): *"절대 위반 불가능한 4대 커널·네트워크 물리 법칙(Invariants): 1. 단조 증가 인과율... 2. 수명주기 3단계 엄격 분리... 3. SoftIRQ 문맥 PID 오염 방지... 4. 엄격한 L7 다계층 디섹션"* | • 커널 불변식 적용 BPF 프로브: [`ebpf-wire-to-code-tracer/progs/`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/progs) |
| **4기 · 진행 중**<br>(`11.12~현재`) | 중앙 문서·프롬프트 아카이브에 "직전 스냅샷 대비 프롬프트·결정 수가 감소하지 않는다"는 단조 증가 불변식을 걸어 상시 감시 중 | • `11-29`: `COVERAGE_AUDIT.md` 단조 증가 불변식 자동 검증 | • 무결성 감사 리포트: [`COVERAGE_AUDIT.md`](file:///Users/coralstay/central-docs/COVERAGE_AUDIT.md) |

---

## 기준 6-2. 통계적 표본 산출(*p-value*) · 변인 통제 · 단계 분리 실험 (*Controlled Experiments*)
> 대규모 데이터·문서에 AI 모델을 적용하기 전에 랜덤 표본 추출 크기(`p-value`)를 먼저 계산하고, 실험 중 폴백 모델을 금지해 변인을 통제하며, 전처리와 후처리를 분리해 오류 원인을 격리하는 실험 습관입니다.

| 시기 | 시기별 프롬프트 사용 변화 | 실제 프롬프트 원문 증거 ([ALL_PROMPTS_DATASET.jsonl](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl)) | 디스크 실물 증거물 |
| :--- | :--- | :--- | :--- |
| **1기~2기**<br>(`08.17~10.22`) | 통계·온라인 통제 실험 원서(`수리통계학`, `A/B 테스트 신뢰도 높은 온라인 통제 실험`)를 레퍼런스 기반으로 확보 | • [#L1258](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L1258) (`09-10`): 실험 설계·수리통계 원서 체계화 | • 도서 분류 대장: [`doctree`](file:///Users/coralstay/githubs/freeride/doctree) |
| **3기 전반**<br>(`10.31~11.06`) | 전체 수천 페이지 실행을 멈추고 **`p-value 0.0005` 보장 랜덤 샘플링 수식 도출** + **폴백 모델 금지(변인 통제)** + **실험 타당성 한계 최상단 고지** 강제 | • [#L3268-L3269](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L3268-L3269) (`10-31`): *"전체 페이지들 중 몇 페이지를 추출해야 p-value 0.0005 까지 보장할까? 계산식과 이 샘플링방법과 검증방법을 /sample 디렉토리를 만들고 진행하자."* / *"샘플을 랜덤하게 뽑아야 된다는 조건 추가해라."*<br>• [#L3651](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L3651) (`11-06`): *"폴백모델 사용하면 조건틀어져 안되"* | • 오프라인 리플레이·샘플 실험 결과: [`agent__gemini__antigravity-cli__brain__d7d7085d__scratch__offline_replay_result.json`](file:///Users/coralstay/central-docs/agent__gemini__antigravity-cli__brain__d7d7085d__scratch__offline_replay_result.json) |
| **3기 후반**<br>(`11.12`) | 단일 패스의 서식 간섭 문제를 발견하고 **`OCR+VLM 텍스트(txt IR)` 단계와 `구조화(md)` 단계를 2단 분리**해 어느 단계 오류인지 측정 가능하게 재설계 | • [#L4115](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L4115)·[#L4119](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L4119) (`11-12`): *"ocr 한다음 vlm 으로 txt 하고, 그다음 구조를 파악하는건 따로 md 로 만들고싶단말이지. 이래야 전처리가 제대로 되었다 라고 알 수 있고 어느 단계에서 어떤 피드백을 줄지 정할 수 있는거 아니야?"* | • 2단 분리 VLM 파이프라인 계획·실측(서식 외란율 `0.26%→0.00%`): [`plan_two_stage_vlm_pipeline.md`](file:///Users/coralstay/central-docs/agent__gemini__antigravity-cli__brain__d7d7085d__plan_two_stage_vlm_pipeline.md) |
| **4기 · 진행 중**<br>(`11.12~현재`) | 서로 다른 모델·표본 크기의 실험 숫자를 섞지 않는 규칙(`R-H21`) 아래 260문항 층화 파일럿(`llm-practice-pipeline.md`) 실험 진행 중 | • [`logical-framework.md`](file:///Users/coralstay/resume/verification/logical-framework.md#L113): `[모델 + 표본 크기 + 지표 정의]` 3요소 고정 규칙 | • 정량 검증 기준서 & 신규 파일럿 설계: [`logical-framework.md`](file:///Users/coralstay/resume/verification/logical-framework.md) · [`llm-practice-pipeline.md`](file:///Users/coralstay/githubs/freeride/handcrafted-python/prompts/llm-practice-pipeline.md#L101-L133) |

---

## 기준 6-3. 명령 권한 계층화(`L0~L4`) · 물리 소유권 격리 · 스웜 스케일링 한계 실측 (*AI Context & Multi-Agent Engineering*)
> 단일 프롬프트에 모든 지시를 구겨 넣지 않고 권한별로 `L0(헌장)~L4(실행 로그)` 5계층으로 분리하며, 다중 에이전트의 파일 충돌과 대량 스웜 부작용을 직접 스트레스 테스트해 `1레포 1담당`·독립 프로세스 구조를 실험·개선해 나가는 AI 공학 습관입니다.

| 시기 | 시기별 프롬프트 사용 변화 | 실제 프롬프트 원문 증거 ([ALL_PROMPTS_DATASET.jsonl](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl)) | 디스크 실물 증거물 |
| :--- | :--- | :--- | :--- |
| **1기**<br>(`08.17~09.03`) | 회의·설계용 메인 창과 구현용 서브에이전트 컨텍스트를 처음 분리 | • `09-03` (`#L885`): 구현은 서브에이전트로 위임하고 메인 대화창은 설계·점검에 집중 | • 초기 오케스트레이션 분담 패턴 |
| **2기**<br>(`09.03~10.22`) | 공유 디렉터리 충돌을 겪은 직후 `implementer / reviewer / verify / logger` **4개 독립 `git worktree` 격리** 및 요약 없는 원문 보존 `logger` 도입 | • [#L1473](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L1473) (`09-12`): *"로컬에서는 worktree 방식으로 에이전트들이 implementer, reviewer, verify, logger 를 분리해서 작업"* | • 격리 실행 오케스트레이터: [`agent-orchestrator`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator) |
| **3기**<br>(`10.22~11.12`) | 의도적으로 20~40기 병렬 서브에이전트와 100개 시나리오 과적을 시험해 **대량 스웜 시 발생하는 스텁·가짜 모킹 한계점을 실측** | • [#L3524](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L3524)·[#L3788](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L3788): 대량 병렬 투하 한계 테스트 및 도구별 결함 패턴 규명 | • Claude CLI vs Antigravity 특성·결함 비교 분석: [`2026-11-06-claude-cli-vs-antigravity-project-mapping.md`](../2026-11-06-claude-cli-vs-antigravity-project-mapping.md) |
| **4기 · 진행 중**<br>(`11.12~현재`) | 에이전트 스케일링 논문(`Kim et al.`) 대조 후 **`1레포 1담당` 소유권 분리**와 **`L0~L4` 5계층 프롬프트 구조**를 도입해 실전 운용·조율 실험 중 | • [#L4330](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L4330)·[#L4505](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L4505): *"저장소를 나눠갖는 방식으로하자."* / *"1레포 1주인으로 하자."*<br>• [#L4503](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L4503)·[#L4507](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L4507): 학술 논문 대조 및 `L0~L4` 프롬프트 5계층 구축 | • 저장소 담당 SSOT: [`repos.tsv`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/workspace/repos.tsv)<br>• 5계층 프롬프트 아카이브: [`PROMPT_HIERARCHY.md`](file:///Users/coralstay/central-docs/PROMPT_HIERARCHY.md) · [`prompt-hierarchy/README.md`](file:///Users/coralstay/central-docs/prompt-hierarchy/README.md) |

---

## 기준 6-4. 무맥락(*Zero-Context*) 교차 감사 · 반(反)과장 사실 대사 · 수동 체화 분리
> LLM의 아첨·자기합리화·성과 부풀리기를 막기 위해 문맥 없는 독립 세션으로 교차 검증하고, 타인 공로와 미완성 진척도를 스스로 깎아 제3자 증빙에 맞추며, 핵심 역량은 직접 손으로 타이핑해 체화하는 습관입니다.

| 시기 | 시기별 프롬프트 사용 변화 | 실제 프롬프트 원문 증거 ([ALL_PROMPTS_DATASET.jsonl](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl)) | 디스크 실물 증거물 |
| :--- | :--- | :--- | :--- |
| **1기**<br>(`08.17~09.03`) | AI가 코드를 대신 다 짜버리는 것을 멈추게 해 직접 타이핑 학습을 지키고, 검증 시 **기존 대화 문맥을 지운 제로 베이스 재스캔** 요구 | • [#L11-L12](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L11-L12) (`08-18`): *"작업을 멈추고, 이렇게 계속 진행하면 나는 무엇을 학습하나?"*<br>• [#L192](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L192) (`08-19`): *"지금까지의 문맥을 모두 지우고 처음부터 의도대로 매핑되었는지 누락은 없는지 다시 파일들을 스캔하고 확인해."* | • 직접 타이핑 체화 학습 트랙: [`freeride/`](file:///Users/coralstay/githubs/freeride) · [`omnivim/`](file:///Users/coralstay/githubs/dev-tools/omnivim) |
| **2기**<br>(`09.03~10.22`) | 효율보다 독립 검증을 우선해 별도 토큰을 지불하며 리뷰 서브에이전트를 돌리고, 문서 내 미검증 인용(`45%` 등)을 전수 삭제 | • [#L921](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L921) (`09-03`): *"일부러 토큰을 태워서 다른 문제점이 없는지 피드백 받아보자고. 문맥을 아는 사람조차도 실수할 수 있어."*<br>• `09-26` (`#L1902-1903`): 미검증 통계·문헌 인용 전수 제거 | • 독립 검증 우선 메모리: [`feedback_prefer_independent_verification_over_efficiency.md`](file:///Users/coralstay/central-docs/agent__claude__projects__githubs-langtoolchain__memory__feedback_prefer_independent_verification_over_efficiency.md) |
| **3기**<br>(`10.22~11.12`) | 감사 리포트조차 맹종하지 않고 타당성을 재확인하게 하며, AI가 부풀린 단독 성과에서 **선임·군무원의 몫을 분리하고 본인 진척도(`~2%`)를 하향 정정** | • `11-06` (`#L3594`): *"무조건 수정하지말고 타당한지 확인해보고 반영해봐."*<br>• [#L3960](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L3960)·[#L3967](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L3967) (`11-11`): *"처음 만든건 내가 아니야. [선임] 병장이 했지... 넷백업은 내가 구성하지 않았어 군무원분이 해결했지... 2퍼정도? 대략적인 얼개만 만들어놨어."* | • 반(反)과장·사실 대사 이력서 및 카드북: [`grounding-resume-2p.html`](file:///Users/coralstay/resume/grounding-resume-2p.html) · [`hr-management-cards.md`](file:///Users/coralstay/resume/hr-management-cards.md) |
| **4기 · 진행 중**<br>(`11.12~현재`) | 무맥락(`Context-free`) 교차 검증과 면접관 시점 역질문으로 계속 자기 점검하며, 5개 수련 트랙을 스켈레톤부터 재구축하는 실험 진행 중 | • [#L4326](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L4326) (`11-22`): *"어체가 hype 되진 않았는지 최대한 담백하고 명료하게"*<br>• [#L4538](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L4538) (`11-30`): 면접관 시점의 비판적 자기 객관화 점검 | • 31대 추론 통제 공리 정본: [`logical-framework.md`](file:///Users/coralstay/resume/verification/logical-framework.md) |
