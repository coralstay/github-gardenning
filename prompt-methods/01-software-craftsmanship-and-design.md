# 관점 01. 고전 소프트웨어 설계 · 구현 4대 정전 기준

- **공인 기준 출처**:
  - Andrew Hunt & David Thomas, *The Pragmatic Programmer* (실용주의 프로그래머)
  - Steve McConnell, *Code Complete, 2nd Edition*
  - Martin Fowler, *Refactoring: Improving the Design of Existing Code, 2nd Edition*
  - Kent Beck, *Test-Driven Development: By Example*
- **상위 목차**: [`README.md`](./README.md) · **실제 코드 구현 결정 및 라인(`#L`) 매핑**: [`07-code-decisions-and-implementation-evidence.md#1`](./07-code-decisions-and-implementation-evidence.md#1-고전-소프트웨어-설계--구현-4대-정전-기준-01-대응)

---

## 기준 1-1. 우연에 맡기는 프로그래밍 금지 · 원전 명세 확인 (*Don't Program by Coincidence*)
> AI가 생성한 요약이나 동작 불명의 코드 조각에 기대지 않고, 공식 문서·RFC·커널 원문·맨페이지 C 코드를 직접 대조해 왜 동작하는지 확인한 뒤 반영하는 습관입니다.

| 시기 | 시기별 프롬프트 사용 변화 | 실제 프롬프트 원문 증거 ([ALL_PROMPTS_DATASET.jsonl](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl)) | 디스크 실물 증거물 |
| :--- | :--- | :--- | :--- |
| **1기**<br>(`08.17~09.03`) | 코드 작성 전 공식 문서 원문(번역본 배제)을 레포에 먼저 받아 인간과 AI의 공통 기준선으로 설정 | • [#L5](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L5) (`08-18`): *"스프링 공식문서도 가져와. 스프링 공식문서의 경우 깃허브에 있어."*<br>• [#L644](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L644) (`08-27`): *"pure-bash-bible, google shellguide 두곳의 원문들을 다운로드하고 이를 적용해서 코드를 모두 리팩토링해."* | • 오픈소스 원문 고정 체계: [`opensource/`](file:///Users/coralstay/githubs/opensource) |
| **2기**<br>(`09.03~10.22`) | 답변의 근거가 된 공식 문서의 정확한 위치(줄 번호)를 요구하고, 기존 코드와 문서 동작 차이를 추궁 | • [#L1090](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L1090) (`09-05`): *"내가 원하는건 네가 어디에 어느 문서에 있는 몇째줄을 긁어서 가져왔는지 보고 일했는지 알고싶어."*<br>• [#L1093](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L1093) (`09-05`): *"컨텍스트허브 코드를 다시한번봐봐 어떻게 구현되어있나... 내가 본 프로젝트랑 동작이랑 다른데?"* | • 공식 사양 기반 JLS 실습: [`handcrafted-java`](file:///Users/coralstay/githubs/freeride/handcrafted-java) |
| **3기**<br>(`10.22~11.12`) | 서명 간헐 실패 시 AI가 준 패치를 그대로 쓰지 않고, Unix 소켓 맨페이지 C 코드를 줄 단위로 독해해 NUL/프레이밍 원인을 직접 포착 | • [#L3823](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L3823) (`11-06`): *"read 인자랑 strncmp 인자들 의미, 그리고 down_flag 의미. 정의. 라인바이라인 나랑 읽고 넘어가자. 서버쪽부터."*<br>• [#L3836](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L3836)·[#L3840](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L3840) (`11-06`): *"아... 널...."* / *"ai가 주는 코드를 보고 이렇게 수정하는게 맞아? 이게 개발자인가?"* | • 재현 스크립트 및 POSIX C 재조립기: [`troubleshooting-1.md`](file:///Users/coralstay/githubs/troubleshooting/troubleshooting-1.md) |
| **4기 · 진행 중**<br>(`11.12~현재`) | 수집된 법령·학술 논문의 실재 여부를 원문 링크로 직접 확인하고 영구 레퍼런스 색인으로 관리 | • [#L4495](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L4495) (`11-29`): *"가져온 법령들 실제로 맞는지 직접 들어가서 확인하고"*<br>• [#L4500](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L4500) (`11-29`): *"어떤 페이퍼인지 아카이브 뒤져오고 원문 가져와... 내가 의도한 논문이 맞는지 링크로 확인시켜줘."* | • 문헌 서지 및 노트 정본: [`references/`](file:///Users/coralstay/central-docs/references) |

---

## 기준 1-2. 외부 통신 경계면 방어 · 일관된 예외 처리 계약 (*Design by Contract & Barricades*)
> 추상적인 내부 구조보다 프로그램이 외부 세계(파일·네트워크·서브프로세스·API)와 맞닿는 경계면을 먼저 식별하고, 경계에서의 입력 검증과 일관된 오류 처리를 강제하는 습관입니다.

| 시기 | 시기별 프롬프트 사용 변화 | 실제 프롬프트 원문 증거 ([ALL_PROMPTS_DATASET.jsonl](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl)) | 디스크 실물 증거물 |
| :--- | :--- | :--- | :--- |
| **1기**<br>(`08.17~09.03`) | 각 모듈을 입력(`In`)·연산·출력(`Out`)과 통신 규약으로 기술하도록 지시 | • [#L622](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L622) (`08-27`): *"각 모듈이 하는일과 인풋 아웃풋으로 정의할 수 있고 어떠한 데이터형식인지 등등 어떠한 연결방식인지 api가 뭔지 통신방식이 뭔지 정의가능하다."* | • 모듈별 입출력 명세: [`devOps-LifeCycle`](file:///Users/coralstay/githubs/freeride/devOps-LifeCycle) |
| **2기**<br>(`09.03~10.22`) | 전체 코드베이스에서 예외 누락·에러 삼킴 구간을 전수 추출해 백로그 카드로 등록하고 인터페이스 계약 문서 분리 | • [#L2183](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L2183) (`10-12`): *"코드베이스들 에러처리나거나 예외상황 발생하는 것들 모두 리스트업해서 드래프트로 넣어."* | • 컴포넌트 인터페이스 계약서: [`04-인터페이스-계약.md`](file:///Users/coralstay/githubs/coralstay-software-factory/design/3-아키텍처-설계서/04-인터페이스-계약.md) |
| **3기**<br>(`10.22~11.12`) | AI의 모호한 경계 개념을 '외부 I/O 통신 경계면'으로 명확히 교정하고, 경로 탈출·데이터 오염 방어 및 일관된 에러 메시지 체계를 확립 | • [#L2761](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L2761)·[#L2763](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L2763) (`10-27`): *"발생할 수 있는 경계면들에 대해 예외처리가 필요하겠지. 이를 통합관리하고 일관된 에러메시지를 만들어야해."* / *"내가 이야기하는 경계는 이 프로그램 외부와 통신하거나 데이터를 주고받는 경계면을 이야기한단다."* | • 11대 외부 경계면 분석 노트: [`2026-10-30-boundary-hooks-and-review-visualization.md`](../2026-10-30-boundary-hooks-and-review-visualization.md)<br>• 경계 방어 적용 CLI: [`doctree`](file:///Users/coralstay/githubs/freeride/doctree) |
| **4기 · 진행 중**<br>(`11.12~현재`) | 언어 혼용 경계를 정리해 진입점(`sh`)과 내부 로직(`py`)의 인터페이스를 단순화하는 전 저장소 전환(`decision-26`) 실험 착수 | • [#L4473](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L4473) (`11-29`): *"우선 경계부터 정하자. 모든 레포지토리의 처음 진입점만 sh로 하고 모든 파일을 py로 하고싶어"* | • 전 저장소 경계 결정: [`decision-26`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/backlog/decisions/decision-26%20-%20%EB%AA%A8%EB%93%A0-%EC%A0%80%EC%9E%A5%EC%86%8C%EB%8A%94-%EC%B2%98%EC%9D%8C-%EC%A7%84%EC%9E%85%EC%A0%90%EB%A7%8C-sh-%EB%82%98%EB%A8%B8%EC%A7%80%EB%8A%94-py-decision-24-%EC%9D%98-%EB%B2%94%EC%9C%84%EB%A5%BC-%EC%A0%84-%EC%A0%80%EC%9E%A5%EC%86%8C%EB%A1%9C-%EB%84%93%ED%9E%98.md#L16-L33)<br>• 전 파일 역할·입출력 지도: [`WORKSPACE_TREE_MAP.md`](../WORKSPACE_TREE_MAP.md) |

---

## 기준 1-3. 낮은 결합도 · 단방향 흐름 · 과잉 설계(YAGNI) 절단 (*Orthogonality & Low Coupling*)
> 컴포넌트 간 양방향 참조와 불필요한 기능 팽창을 경계하며, 데이터 흐름을 확인해 강결합이나 과잉 작업('토끼굴')이 보이면 매몰비용에 연연하지 않고 즉시 덜어내는 습관입니다.

| 시기 | 시기별 프롬프트 사용 변화 | 실제 프롬프트 원문 증거 ([ALL_PROMPTS_DATASET.jsonl](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl)) | 디스크 실물 증거물 |
| :--- | :--- | :--- | :--- |
| **1기**<br>(`08.17~09.03`) | 파일별 역할 독립성과 교체 가능성을 리팩터링 목표로 명시하고, 미구현 기능 나열을 제거 | • [#L32-L35](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L32-L35) (`08-18`): 미구현 기능 서술 삭제 후 목적만 유지<br>• [#L625](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L625) (`08-27`): *"역할의 독립이 이루어져야하고, 독립적으로 실행되어야해. (이것의 목적은 버그 수정하기 쉽게 하기 위함이야. 또 특정 쉘을 갈아끼울수 있게하기 위함이고.)"* | • 독립 실행형 CLI 모듈 구조: [`dev-toolchain`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain) |
| **2기**<br>(`09.03~10.22`) | 클라이언트 훅과 서버 CI의 책임을 가르고, 2주간 공들인 토큰 계측도 Git 커밋과 양방향 강결합을 유발하자 단칼에 분리 | • [#L904](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L904) (`09-03`): *"여기서부터는 깃헙액션으로 만드는게맞고 이 프로젝트는 클라이언트측 프로그래밍만 한다."*<br>• [#L2225](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L2225) (`10-12`): *"한방향으로 흐르는게 나아. 그리고 토큰측정을 깃에서 뭐 받아적고 뭐하고 이러면 오히려 강결합이야. 이건안되... coding-agent-git-commit-tool은 깃 포맷만 맞춘다."* | • 포맷 단일 책임 훅: [`prepare-commit-msg`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/hooks/prepare-commit-msg)<br>• 외부 무의존 39종 단일파일 훅: [`claude-code-agile-hooks/hooks/`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks) |
| **3기**<br>(`10.22~11.12`) | 공개 전환 과정에서 별도 조직 생성·복제 파이프라인이 불어나자 '토끼굴'로 규정해 즉시 철회 | • [#L4047](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L4047) (`11-12`): *"자 봐봐 작업이 지금 토끼굴파는거처럼되는데, 주석을 모두 달고, 그 레포를 복사해서 퍼블릭에 공개하는거자나"* | • 공개 전환 범위 절제 기록: [`agent__claude__projects__githubs__memory__public-release-2026-11-12.md`](file:///Users/coralstay/central-docs/agent__claude__projects__githubs__memory__public-release-2026-11-12.md) |
| **4기 · 진행 중**<br>(`11.12~현재`) | 비대해진 전역 지시문(`CLAUDE.md`)을 아카이브 후 삭제해 무마찰 운용을 시험한 뒤, 최소 4단 의사결정 규칙만 다시 넣어 비교 실험 중 | • [#L4299](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L4299) (`11-21`): *"이번카드에 넣어 수정하고 마무리하자. 그리고 클로드 md 지워."* | • 전역 설정 정리 아카이브: [`upkeep/claude-config/README.md`](file:///Users/coralstay/githubs/upkeep/claude-config/README.md) |

---

## 기준 1-4. 기능 동결 리팩터링 · 순환 복잡도 상한 · 선(先) 테스트 (*Refactoring & TDD*)
> 새 기능 추가와 구조 개선을 한꺼번에 섞지 않고(기능 동결), 테스트를 먼저 세운 뒤 순환 복잡도와 전역 상태 같은 정량 불변식 안에서 리팩터링하는 습관입니다.

| 시기 | 시기별 프롬프트 사용 변화 | 실제 프롬프트 원문 증거 ([ALL_PROMPTS_DATASET.jsonl](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl)) | 디스크 실물 증거물 |
| :--- | :--- | :--- | :--- |
| **1기**<br>(`08.17~09.03`) | 테스트 작성 → 구현 → 리팩터링 소단위 루프를 작업 표준으로 정의 | • [#L646](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L646) (`08-27`): *"리팩토링들 하고 난 이후에 버그 수정과 함께 코드베이스 다시 읽어"* | • 카타 수련 저장소: [`coding-style-refactoring-principles`](file:///Users/coralstay/githubs/freeride/coding-style-refactoring-principles) |
| **2기**<br>(`09.03~10.22`) | Red-Green-Refactor(RGR)를 백로그·훅으로 기계적 강제(테스트 미작성 시 프로덕션 코드 수정 차단) | • [#L2181](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L2181)·[#L2184](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L2184) (`10-12`): *"태스크 카드의 AC/DoD 기반의 테스트를 작성해야하고"* / *"RGR과 PRG 그리고 Plan review go 모두 적용해야하니 문서에 반영."* | • TDD 선행 강제 훅: [`require_test_first.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/require_test_first.py) |
| **3기**<br>(`10.22~11.12`) | 외부 스키마·CLI 계약 변경을 금지한 기능 동결(Feature Freeze) 상태에서 `McCabe <= 7`·가변 전역 상태 0건·무경고 리팩터링 수행 | • [#L2935](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L2935) (`10-29`): *"기능 동결(Feature Freeze) 상태에서 다음 불변 조건을 모두 만족할 때까지 《Code Complete 2》, 《Refactoring 2판》, 《Good Code, Bad Code》 근거로 그릴링 및 리팩터링을 반복 수행해: 1. 외부 CLI 계약 및 config/*.yaml 스키마 변경 금지 2. 전 모듈 가변 전역 상태 0건... 3. 모든 함수 순환 복잡도(McCabe C901) <= 7 유지"* | • 리팩터링 완료 코드 및 테스트(34종): [`doctree/`](file:///Users/coralstay/githubs/freeride/doctree) |
| **4기 · 진행 중**<br>(`11.12~현재`) | 중복된 커널 C 본문(2,962줄)을 단일 정본(`progs/*.bpf.c`)으로 일원화하고 `-Wall -Werror` 무경고 빌드를 유지한 채 시나리오 확장 중 | • [#L4109](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L4109) (`11-12`): *"tracer_kernel.c의 중복 본문(2,962줄)을 전부 제거하고... progs/*.bpf.c 6개 모듈을 유일한 커널 C 정본으로 확정하라... -Wall -Werror 무경고 빌드를 달성하라."* | • 일원화된 eBPF 모듈: [`ebpf-wire-to-code-tracer/progs/`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/progs) |
