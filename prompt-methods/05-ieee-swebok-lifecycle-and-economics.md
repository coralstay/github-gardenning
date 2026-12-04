# 관점 05. 국제 소프트웨어공학 생명주기 · 공학 경제성 표준 (*IEEE SWEBOK v4.0*)

- **공인 기준 출처**:
  - IEEE Computer Society, *Guide to the Software Engineering Body of Knowledge (SWEBOK) v4.0* (2024 — Requirements, Architecture, SCM, Engineering Economics)
  - Melissa Perri, *Escaping the Build Trap* (O'Reilly, 2018 — 비용 대비 실익 기반 개발 여부 판단)
- **상위 목차**: [`README.md`](./README.md) · **실제 코드 구현 결정 및 라인(`#L`) 매핑**: [`07-code-decisions-and-implementation-evidence.md#5`](./07-code-decisions-and-implementation-evidence.md#5-국제-소프트웨어공학-생명주기--공학-경제성-표준-05-대응)

---

## 기준 5-1. 수용 기준(*AC/DoD*) 명세화 및 코딩 전 설계 결함 감사 (*Requirements & Design Review*)
> 요구사항을 검증 가능한 수용 기준(Acceptance Criteria)과 완료 정의(DoD)로 먼저 못 박고, 구현 착수 전에 명세서 자체의 논리·설계 결함을 먼저 걸러내는 생명주기 습관입니다.

| 시기 | 시기별 프롬프트 사용 변화 | 실제 프롬프트 원문 증거 ([ALL_PROMPTS_DATASET.jsonl](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl)) | 디스크 실물 증거물 |
| :--- | :--- | :--- | :--- |
| **1기**<br>(`08.17~09.03`) | Critical Path(임계 경로) 식별 및 모든 태스크의 수용 기준(AC) 사전 정의 요구 | • `08-24` (`#L480`): 작업 순서상 Critical Path 순차 실행 및 전 과정 AC 필수화 | • 백로그 태스크 명세 규약 |
| **2기**<br>(`09.03~10.22`) | 구현 계획(`implementation plan`)·AC·DoD가 비어 있으면 착수를 차단하고, 테스트 상단에 AC/DoD 행위 검증을 배치하도록 규격화 | • [#L1779](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L1779)·[#L1782](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L1782) (`09-24`): *"AC 뿐만아니라 DoD와... 모든 드래프트 태스크에 채워."*<br>• [#L2181](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L2181) (`10-12`): *"테스트 코드 각 파일은 태스크 카드의 AC/DoD 기반의 테스트를 작성해야하고 AC/DoD는 파일의 상단에 배치"* | • 구현계획·테스트 레이아웃 강제 훅: [`require_implementation_plan.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/require_implementation_plan.py) · [`require_test_layout.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/require_test_layout.py) |
| **3기**<br>(`10.22~11.12`) | 코드 한 줄 짜기 전에 **명세서(`PROMPT_SPEC.md`)의 설계 결함을 먼저 찾아 고치는 사전 설계 감사 공정** 분리 | • [#L2980-L2982](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L2980-L2982) (`10-29`): *"PROMPT_SPEC.md 의 설계 결함 찾고 수정하라."* / *"구현전 설계결함을 찾는 행위다."* | • 5단계 SDD 문서 체계(제안서→요구사항→아키텍처→계획→결과): [`design/README.md`](file:///Users/coralstay/githubs/coralstay-software-factory/design/README.md) |
| **4기 · 진행 중**<br>(`11.12~현재`) | 상위 설계 변경의 컴포넌트 전파 게이트를 운용하며 정성적 AC 채점 기준(`Q-1`) 등 20개 미결 항목을 실측 실험 중 | • 설계 전파 게이트 및 실시간 저장소 `Done / In Progress / To Do` 엄격 구분 | • 설계 전파 검사 훅: [`require_design_propagation.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/require_design_propagation.py) |

---

## 기준 5-2. 상위-하위 아키텍처 정합성 · 구조 시각화 (*Architectural Modeling*)
> 글로만 적힌 복잡한 흐름에서 생기는 오해를 줄이기 위해 Graphviz DOT·다이어그램·전체 트리 지도로 시스템 토폴로지와 데이터 흐름을 시각화해 점검하는 습관입니다.

| 시기 | 시기별 프롬프트 사용 변화 | 실제 프롬프트 원문 증거 ([ALL_PROMPTS_DATASET.jsonl](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl)) | 디스크 실물 증거물 |
| :--- | :--- | :--- | :--- |
| **1기**<br>(`08.17~09.03`) | 작업 관련 파일들의 실행 흐름을 도식화해 검토 가독성 확보 | • [#L80](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L80) (`08-19`): *"작업의 관련파일들의 작업흐름을 도식화 해줘"* | • 워크플로 흐름도 작성 관행 |
| **2기**<br>(`09.03~10.22`) | 글만으로 파악하기 어려운 다중 훅·태스크 의존 그래프를 다이어그램(Graphviz DOT 우선)으로 표준화 | • [#L1357](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L1357) (`09-10`): *"무엇을 만드는가 에서 워크플로 그림 한번 그리자."*<br>• [#L1954](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L1954) (`10-03`): *"각각의 훅들의 동작을 자세히 설명해주고 다이어그램으로 그려봐. 글로만 봐서는 잘 모르겠어"* | • Graphviz DOT 기반 아키텍처 다이어그램 21종 및 빌드기: [`coralstay-software-factory/design/`](file:///Users/coralstay/githubs/coralstay-software-factory/design) |
| **3기**<br>(`10.22~11.12`) | 커널 7계층 패킷~코드 추적 결과를 인터랙티브 SVG 토폴로지·타임라인 대시보드로 시각화 | • `ebpf-wire-to-code-tracer` 계층별 추적 시각화 설계 | • 인터랙티브 7계층 대시보드: [`trace_dashboard.html`](../trace_dashboard.html) |
| **4기 · 진행 중**<br>(`11.12~현재`) | 21개 저장소 전체 말단 파일·입출력·CLI 55종을 7개 도메인 맵으로 지도화하고 구조 재설계 때마다 갱신 중 | • `11-26`: 워크스페이스 전수 트리·역할·입출력 통합 지도 구축 | • 도메인별 상세 맵 7종: [`maps/`](../maps) · [`WORKSPACE_TREE_MAP.md`](../WORKSPACE_TREE_MAP.md) |

---

## 기준 5-3. 형상관리 격리 · 개인 포크 CI 게이트 ↔ 인간 운영 병합 경계 (*SCM & Release Governance*)
> 에이전트의 실험·검증 반경을 개인 포크와 태스크 브랜치 안으로 가두고, 실제 운영 브랜치(`main`) PR 제출과 병합은 반드시 사람이 통제하는 형상관리 원칙입니다.

| 시기 | 시기별 프롬프트 사용 변화 | 실제 프롬프트 원문 증거 ([ALL_PROMPTS_DATASET.jsonl](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl)) | 디스크 실물 증거물 |
| :--- | :--- | :--- | :--- |
| **1기**<br>(`08.17~09.03`) | 에이전트는 커밋 메시지·명령어만 제안하고 실제 커밋·푸시는 사람이 터미널에서 직접 수행 | • [#L72](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L72) (`08-19`): *"커밋은 내가해 적당한 메시지 작성해봐"* | • 초기 수동 형상관리 통제 |
| **2기**<br>(`09.03~10.22`) | **'개인 포크 내 CI 게이트 통과 → 운영 레포 PR·머지는 사람 직접 수행'** 워크플로와 원격 브랜치 보호 규칙 확립 | • [#L1343](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L1343) (`09-10`): *"실제 업무 프로세스는 이렇게 되는 거야. 운영레포를 포크한 후, 개인레포에서 작업한 후 (CI 게이트까지 모두 통과) 그 이후 운영 레포에 풀리퀘스트는 사람이 한다."*<br>• [#L1473](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L1473)·[#L1943](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L1943): 마일스톤 인간 머지 승인 및 `main` 브랜치 프로텍션 활성화 | • 작업 순서·워킹트리 청결 강제 훅: [`require_work_order.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/require_work_order.py) · [`block_stop_if_dirty.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/block_stop_if_dirty.py) |
| **3기**<br>(`10.22~11.12`) | 분석·회고 중 실수로 원본 레포 Git 상태를 더럽히지 않도록 물리적으로 분리된 Read-Only 공간(`github-gardenning`) 신설 | • [#L3143](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L3143) (`10-30`): *"githubs를 항상 read-only로 하고 gardenning은 대화를 기록하는 것만 하지."* | • Read-Only 운영 헌장: [`../README.md`](../README.md#L11-L14) |
| **4기 · 진행 중**<br>(`11.12~현재`) | 최종 PR 병합을 사용자가 직접 실행(`! gh pr merge`)하고 타 에이전트 담당 레포는 핸드오프 문서로 인계하며 운용 실험 중 | • [#L4535](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L4535) (`11-30`): `<bash-input> gh pr merge 5 -R coralstay/agent-orchestrator --merge</bash-input>` | • 에이전트 간 무충돌 인계서: [`../CLAUDE_HANDOFF.md`](../CLAUDE_HANDOFF.md) |

---

## 기준 5-4. 공학 경제성 (*Engineering Economics — TCO · 자원 추산 · 매몰비용 절단*)
> 기술을 위한 기술 개발(Build Trap)을 피하고, 하드웨어 한계·클라우드 패킷 비용·오픈소스 대안·유지보수 총비용(TCO)을 먼저 계산해 실익 없는 개발은 과감히 하지 않는 습관입니다.

| 시기 | 시기별 프롬프트 사용 변화 | 실제 프롬프트 원문 증거 ([ALL_PROMPTS_DATASET.jsonl](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl)) | 디스크 실물 증거물 |
| :--- | :--- | :--- | :--- |
| **1기**<br>(`08.17~09.03`) | 클라우드 인프라 학습 시 `Infracost` 비용 산출을 함께 붙이고, 기존 도구(Renovate/Dependabot) 대비 자체 도구의 실익부터 따짐 | • [#L111-L113](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L111-L113) (`08-19`): *"리노베잇 디펜다봇 설명해봐."* → *"두가지 도구보다 이 도구가 좋은점은?"* | • 비용 분석 포함 인프라 설계: [`devOps-LifeCycle`](file:///Users/coralstay/githubs/freeride/devOps-LifeCycle) |
| **2기**<br>(`09.03~10.22`) | 불필요한 실 클라우드 과금을 막기 위해 `terraform apply` 절차를 걷어내고 로컬 검증 우선 원칙 수립; 성숙한 오픈소스 확인 시 자체 제작 즉시 중단 | • [#L973-L975](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L973-L975) (`09-04`): 비용·성숙도 다관점 비교 후 선택 | • 로컬 우선 검증 메모리: [`run-all-todos-local-first.md`](file:///Users/coralstay/central-docs/agent__claude__projects__githubs-toy-project-react-next-spring-postgresql-terraform-aws__memory__run-all-todos-local-first.md) |
| **3기**<br>(`10.22~11.12`) | 피크·스루풋 용량과 프로덕션 패킷 과금을 추산해 시나리오 부하 테스트를 로컬 VM으로 돌리고, `Infracost` Spot 단가 오계산(온디맨드 착각)까지 보정 | • [#L2533-L2535](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L2533-L2535) (`10-24`): *"피크도 그렇고 스로풋도 그렇고 수치로 추산해봐"* / *"실제 프로덕션에서 패킷을 만들면 비용이 드니까 로컬에서 테스팅하는 걸로 해야겠지"* | • Infracost Spot 단가 보정 테스트 68건: [`toy-project`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws)<br>• 숙박업 자체 PMS 개발 배제·과세표준 `+68.1%` 실증: [`grounding-resume-2p.html`](file:///Users/coralstay/resume/grounding-resume-2p.html#L155) |
| **4기 · 진행 중**<br>(`11.12~현재`) | 기술 결정과 소스 주석 모두에서 감수해야 할 비용·복잡도·한계(`4. Limit & Trade-off`)를 명시하는 실험 진행 중 | • [#L4551-L4552](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L4551-L4552) (`11-30`): 대가·트레이드오프 명시 실험 착수 | • 4단 의사결정 프레임워크: [`technical-decision-framework.md`](file:///Users/coralstay/.gemini/config/rules/technical-decision-framework.md) |
