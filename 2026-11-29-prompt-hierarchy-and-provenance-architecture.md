# 프롬프트 · 컨텍스트 5계층 아키텍처 및 엔지니어링 프로비넌스 검증 설계

- **작성일**: `2026-11-29`
- **적용 대상**: [`central-docs-collector.py`](file:///Users/coralstay/githubs/dev-tools/central-docs-collector/central-docs-collector.py), [`~/central-docs`](file:///Users/coralstay/central-docs), macOS `launchd` (`com.coralstay.central-docs`)
- **목적**: Claude Code · Antigravity · Codex · Cursor 및 수동 Git/문서 작업 흔적을 빠짐없이 수집·영구 보존하고, Chip Huyen의 *AI Engineering*과 핵심 학술 논문에 근거한 **5계층 프롬프트·컨텍스트 구조(`L0`~`L4`)** 및 **완전성 검증 불변식**을 정립한다.

---

## 1. 프롬프트성 작업 기록의 표준 용어 체계

| 범위 | 업계 · 학술 표준 용어 | 핵심 의미 |
| :--- | :--- | :--- |
| 전체 아카이브 | **AI Provenance / Engineering Provenance** | 코드와 시스템이 *누구의 어떤 의도·결정·검증*을 거쳐 만들어졌는지 끝까지 역추적하는 계보 증거 |
| 프롬프트 원천 기록 | **Intent Log (의도 로그)** / **Prompt History** | *"코드는 재생성 가능한 산출물이고, 프롬프트·스펙·결정이 진짜 원천(SSOT)"* 관점의 사용자 지시 이력 |
| 에이전트 실행 경로 | **Agent Trajectory** / **Session Transcript** | Thought → Action(Tool Call) → Result(Observation)으로 이어지는 전체 상태 전이 궤적 |
| 설계·정책 근거 | **Decision Log / ADR / Design Rationale** | 채택한 결정(ADR)과 폐기한 시행착오(Dead-end)의 이유 |
| 규칙·메모리·스킬 | **Context Engineering Artifacts** / **Promptware** | 모델 추론 시 주입되는 시스템 규칙·장기 메모리·재사용 프롬프트 카탈로그 |
| 수동+AI 통합 감사 | **Engineering Audit Trail / Worklog** | 수동 커밋·서명 승인(`Go:`)·에이전트 작업 이력을 합친 사후 감사 기록 |

---

## 2. Chip Huyen (*AI Engineering*, 2025) 및 논문 근거 조사 결과

### 2-1. Chip Huyen의 저서에 프롬프트 계층구조가 있는가?

**예 — 핵심 뼈대가 직접 다뤄집니다.**
<strong>Chip Huyen, *AI Engineering: Building Applications with Foundation Models* (O'Reilly, 2025)</strong>의 **Chapter 5 (*Prompt Engineering*)** 및 <strong>Chapter 6 (*RAG and Agents*)</strong>에는 다음과 같은 계층·구조화 개념이 명시되어 있습니다.

1. **System Prompt vs. User Prompt 분리 (Ch.5)**
   - 전역 제약·역할·안전 가드레일을 담는 **System Prompt**와 런타임 동적 요청을 담는 **User Prompt**를 명시적으로 분리한다.
2. **Instruction Hierarchy (Ch.5 — Defensive Prompt Engineering)**
   - 프롬프트 인젝션·탈옥 방어 맥락에서 OpenAI의 **Instruction Hierarchy**(*Wallace et al., 2024*)를 인용하여, 신뢰도와 권한에 따른 우선순위 계층(`System Prompt > User Prompt > Model/Tool Output`)의 필요성을 다룬다.
3. **위치 편향(Position Bias)과 구조화 배치 (Ch.5)**
   - *Lost in the Middle*(*Liu et al., 2023*) 연구를 근거로, 평탄하게 긴 프롬프트의 중간 영역에 묻힌 정보는 모델이 놓치기 쉬우므로 핵심 지시·제약을 경계 위치에 구조적으로 배치해야 함을 강조한다.
4. **프롬프트와 코드 분리 · 프롬프트 카탈로그 & 버전 관리 (Ch.5 — Organizing and Versioning Prompts)**
   - 프롬프트를 소스 코드 내부 문자열로 방치하지 말고 별도 파일/카탈로그로 분리해 버전 관리·테스트·롤백이 가능하게 운영할 것을 권장한다.
5. **에이전트 메모리 계층과 컨텍스트 구성 (Ch.6 — RAG and Agents)**
   - 유한한 컨텍스트 윈도우 한계를 극복하기 위해 단기 작업 컨텍스트와 외부 장기 메모리/검색 저장소를 계층적으로 관리하는 아키텍처를 다룬다.

> **구분할 점**: Chip Huyen Ch.5는 주로 *런타임 API 호출 관점의 권한 계층(System > User > Tool)*과 *프롬프트 카탈로그·버전 관리*까지를 다루며, 이를 멀티-도구 코딩 워크스페이스의 파일·메모리·스킬·프롬프트·Git 커밋 아카이브 전체(`L0`~`L4`)로 확장한 것은 아래 최신 논문들과의 결합 설계입니다.

### 2-2. 핵심 논문 및 엔지니어링 문헌 근거표

| 저자 / 연도 | 논문 · 문헌 | 핵심 근거 및 아카이브 반영 지점 |
| :--- | :--- | :--- |
| **Chip Huyen (O'Reilly, 2025)** | [*AI Engineering: Building Applications with Foundation Models*](https://www.oreilly.com/library/view/ai-engineering/9781098166298/) (Ch.5–6) | System/User 분리, Instruction Hierarchy, 위치 편향, 프롬프트 카탈로그·버전 관리, 에이전트 메모리 계층 |
| **Wallace et al. (OpenAI, 2024)** | [*The Instruction Hierarchy: Training LLMs to Prioritize Privileged Instructions*](https://arxiv.org/abs/2404.13208) (`arXiv:2404.13208`) | `System(L0) > User(L3) > Tool Output(L4)` 권한 우선순위 정립 — 하위 관측값이 상위 규칙을 덮어쓰지 못하도록 계층 분리 |
| **Liu et al. (Stanford/UC Berkeley, 2023 / TACL 2024)** | [*Lost in the Middle: How Language Models Use Long Contexts*](https://arxiv.org/abs/2307.03172) (`arXiv:2307.03172`) | U자형 주의 곡선(초두/최신 편향, 중간 유실) 실증 — 평탄 파일 덤프 대신 계층 경계 분리 필요 |
| **Packer et al. (UC Berkeley, 2023)** | [*MemGPT: Towards LLMs as Operating Systems*](https://arxiv.org/abs/2310.08560) (`arXiv:2310.08560`) | OS 계층 메모리 비유: Core Memory(`L1`) / Working Context(`L3`) / Recall·Archival Storage(`L4`) |
| **Schulhoff et al. (2024)** | [*The Prompt Report: A Systematic Survey of Prompt Engineering Techniques*](https://arxiv.org/abs/2406.06608) (`arXiv:2406.06608`) | 1,565편 체계적 문헌 조사 기반 33개 표준 용어·58종 기법 Taxonomy 정립 |
| **Chen et al. (2025, ACM TOSEM)** | [*Promptware Engineering: Software Engineering for Prompt-Enabled Systems*](https://arxiv.org/abs/2503.02400) (`arXiv:2503.02400`) | 프롬프트를 일급 소프트웨어 산출물(*Promptware*)로 취급해 요구사항·설계·테스트·진화 수명주기 적용(`L2`) |
| **Bouzenia & Pradel (2025, ASE)** | [*Understanding Software Engineering Agents: A Study of Thought-Action-Result Trajectories*](https://arxiv.org/abs/2506.18824) (`arXiv:2506.18824`) | SWE 에이전트의 Thought-Action-Result 궤적 통합 형식 및 성공/실패 안티패턴 분석(`L4`) |
| **Mei et al. (2025)** | [*A Survey of Context Engineering for Large Language Models*](https://arxiv.org/abs/2507.13334) (`arXiv:2507.13334`) | 단일 프롬프트 작성에서 전체 컨텍스트 페이로드(규칙·도구·메모리·궤적) 공학으로의 패러다임 정식화 |
| **Anthropic Applied AI (2025)** | [*Effective Context Engineering for AI Agents*](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) | Context Rot 방지, 시스템 프롬프트 구획화(`L0`), 도구 큐레이션(`L2`), 구조화 노트(`L3`), 컴팩션·서브에이전트 패턴 |

---

## 3. `~/central-docs`에 구현된 5계층 구조 (`L0` → `L4`) 및 레퍼런스 라이브러리

- **레퍼런스 라이브러리 (저작권 원칙 준수)**: [`~/central-docs/references/`](file:///Users/coralstay/central-docs/references)
  - `coralstay-software-factory/design/참고-노트/README.md` 원칙에 따라 **원문 PDF · 원문 HTML · 초록 전문 사본은 보관하지 않고**, 공식 원문 링크·정확한 라이선스·서지 메타데이터([`BIBLIOGRAPHY.bib`](file:///Users/coralstay/central-docs/references/papers/BIBLIOGRAPHY.bib))·자기 말 한국어 읽기 노트 9편([`papers/notes/`](file:///Users/coralstay/central-docs/references/papers/notes))만 보관
  - [`chip-huyen-ai-engineering.md`](file:///Users/coralstay/central-docs/references/chip-huyen-ai-engineering.md) — Chip Huyen 공식 도서·GitHub(`aie-book`)·블로그·Ch.5 추천 도구 15종 링크 및 자기 말 요약
  - [`prompt-hierarchy-papers.md`](file:///Users/coralstay/central-docs/references/prompt-hierarchy-papers.md) — 9종 핵심 문헌 라이선스(`CC BY 4.0` / `arXiv nonexclusive-distrib 1.0` / `All Rights Reserved`)·원문 링크·읽기 노트 매핑
- **최상위 프롬프트 계층 디렉터리 (전 기록 실물 배치)**: [`~/central-docs/prompt-hierarchy/`](file:///Users/coralstay/central-docs/prompt-hierarchy) — 계층별 헌장(`README.md`), 규약·템플릿(`LAYER_SPEC.md`), 인덱스(`LAYER_INDEX.md`)와 함께 **전체 수집 문서·프롬프트 아카이브·저장소별 `PROMPTS.md`·`GIT_LOG.md`·`COVERAGE_AUDIT.md`를 `00-L0..04-L4` 실물 파일(하드링크)로 전수 배치**
- **저장소별 계층 폴더**: [`~/central-docs/by-repo/<저장소>/`](file:///Users/coralstay/central-docs/by-repo) — 각 저장소마다 `00-L0`~`04-L4` 순 정렬

| 계층 | 폴더 | 성격 · 우선순위 | 포함 자산 |
| :--- | :--- | :--- | :--- |
| **`L0`** | `00-L0-system-policy/` | 최상위 불변 정책 · 전역 규칙 | `~/.gemini/config/rules/`, 전역 Claude 설정, 보안 정책(`.rego`), CI/운영 가드레일 |
| **`L1`** | `01-L1-repo-context/` | 저장소 규범 · ADR · 장기 메모리 | `decisions/`(ADR, Claude 프로젝트 메모리, Codex 메모리) + `docs/`(`CLAUDE.md`, 설계서, README, `workspace/*.tsv`) |
| **`L2`** | `02-L2-skills-tools/` | 재사용 Promptware · 도구 스키마 | 스킬(`SKILL.md`), 슬래시 커맨드, Git/에이전트 훅, Cursor 에이전트 |
| **`L3`** | `03-L3-intent-prompts/` | 사용자 의도 · 실행 계획 · 태스크 | `PROMPTS.md`(4대 AI Append-only 영구 보존), `plans/`(플랜·브레인·초안), `tasks/`(백로그 태스크) |
| **`L4`** | `04-L4-execution-trace/` | 실행 궤적 · 커밋 · 시행착오 · 감사 | `GIT_LOG.md`(수동+AI 커밋·서명자·트레일러), `logs/`(Dead-end, 바운티, 스탠드업, 파이프라인 로그) |

---

## 4. 무결성 · 누락 제로 4단 검증 장치 & macOS `launchd`

1. **Append-only 영구 보존**: Claude Code(기본 30일 TTL)·Cursor가 오래된 원본 로그를 삭제해도 직전 `ALL_PROMPTS_DATASET.jsonl`을 선로드해 합집합 병합함으로써 과거 프롬프트 증발을 원천 차단.
2. **로컬 Git 스냅샷 (`--git-snapshot`)**: `~/central-docs` 자체를 로컬 Git 저장소로 두고 변경 시에만 비대화형 스냅샷 커밋(`commit.gpgsign=false`로 격리해 사람 Touch ID 오작동 차단)을 남겨 모든 과거 시점과 diff를 보존.
3. **완전성 감사 & 단조 증가 불변식 (`COVERAGE_AUDIT.md`)**: 매 실행마다 워크스페이스 미분류 `.md/.adoc/.rst/.org` 0건 여부와 직전 스냅샷 대비 프롬프트·결정사항 수 감소를 검증.
4. **macOS `launchd` (`com.coralstay.central-docs`)**: 3시간 간격(`StartInterval=10800`) + 로그인 시 1회(`RunAtLoad=true`), 잠자기 누락 자동 보정, 중복 실행 방지, 실패/경고 시 `--notify` macOS 알림 전송.
