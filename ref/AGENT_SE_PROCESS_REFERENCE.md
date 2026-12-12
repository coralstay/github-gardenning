---
doc_type: reference
title: agent-scaling-and-se-process-reference
description: 에이전트 스케일링 법칙(Kim et al. arXiv:2512.08296)과 ACM·ICSE 소프트웨어 공학 프로세스 모델(Waterfall·Agile·Scrum·TDD·UP 탐구) 근거 문헌 기준서 및 3×3 + C 상수 탐색 연결
authors: [coralstay]
license: AGPL-3.0-only
status: active
created_date: '2026-12-12'
updated_date: '2026-12-12'
---

# 에이전트 스케일링 및 소프트웨어 공학 프로세스 모델 근거 문헌 (`GM-07`~`GM-10`)

> **격리 원칙**: `.gitignore`의 `ref/*` · `!ref/AGENT_SE_PROCESS_REFERENCE.md` · `*.pdf` 규칙으로 원문 PDF는 로컬 `ref/`에만 격리 보관하고, 이 기준 문서와 [`ref/README.md`](./README.md) 색인만 Git으로 추적합니다.

- 상위 문헌 보관함: [`ref/README.md`](./README.md) · 지표 설계 메모: [`METRICS_DESIGN.md`](../METRICS_DESIGN.md) · 프로젝트 루트: [`README.md`](../README.md)

---

## 1. 정리 목적 (`Why · How · Verify · Limit`)

| 항목 | 내용 |
| :--- | :--- |
| **1. 왜 필요한가 (`Why`)** | 더 나은 소프트웨어를 만들기 위한 취미 실험으로 `github-gardenning`의 **`3×3 + C` 매트릭스** 상수 `C`를 탐색하고, `Agent OS`(`coralstay-software-factory`)에 어떤 소프트웨어 공학 프로세스 모델(Waterfall · V-Model · Agile/Scrum · TDD · UP 등)과 에이전트 조율 구조를 적용할지 실험할 때, 감각이 아니라 통제 실험·문헌 조사 근거가 필요합니다. |
| **2. 어떻게 동작하는가 (`How`)** | ① Google Research · DeepMind · MIT의 에이전트 스케일링 논문(`GM-07`, Kim et al.)과 ACM/IEEE-ACM 소프트웨어 공학 프로세스 문헌(`GM-08`~`GM-10`) 원문 PDF 4종을 로컬 `ref/`에 확보하고 `SHA-256`으로 고정합니다.<br>② 각 논문이 **무엇을 쟀는지(종속변수)** 와 **어디까지 닿는지(적용 경계)** 를 분리해 [`METRICS_DESIGN.md`](../METRICS_DESIGN.md)의 `3×3 + C` 상수 `C` 후보·다양한 지표 실험과 연결합니다. |
| **3. 무엇으로 확인하는가 (`Verify`)** | • 로컬 PDF 4종 `SHA-256`·페이지 수 대조 및 `git ls-files` `.pdf` 추적 `0건`<br>• `garden verify --check-only --with-linters` (`lint.markdown_schema` · `lint.relative_links` · `lint.no_local_paths` 전원 PASS) |
| **4. 경계 및 한계 (`Limit`)** | • 외부 논문의 벤치마크 수치를 이 워크스페이스의 직접 근거처럼 옮기지 않으며, 종속변수가 다른 결론(예: 과제 정확도 결과를 판정 독립성 근거로 사용)은 의도적으로 차단합니다.<br>• **열린 확인 항목 (UP · XP)**: `2026-12-12` 기준 확인된 ACM/arXiv 문헌은 Waterfall · V-Model · Agile/Scrum · TDD · Dynamic Process 비교를 다루며, **Unified Process(UP/RUP)와 XP를 함께 에이전트 오케스트레이션에 적용해 직접 비교한 단일 ACM 실험 논문은 아직 특정하지 못했습니다**(3절 열린 슬롯으로 유지). |

---

## 2. 로컬 확보 완료 원문 (`GM-07` ~ `GM-10` · `4종` · 총 `117쪽` · 오픈 액세스)

| ID | 로컬 파일명 (`ref/`) | 저자 (연도) · 공식 제목 · 게재처 | 분량 · 크기 | `SHA-256` (앞 16자) | 공식 출처 및 핵심 실측 결과 |
| :---: | :--- | :--- | :---: | :---: | :--- |
| `GM-07` | `07-kim-2026-towards-a-science-of-scaling-agent-systems-arxiv-2512.08296v3.pdf` | Yubin Kim 외 19인 (`2025`/`2026`, Google Research · DeepMind · MIT), *Towards a Science of Scaling Agent Systems* (`arXiv:2512.08296` v3, `2026-04-08`) | `44p` · `3.4 MB` | `028f329010d95143` | [`arXiv:2512.08296`](https://arxiv.org/abs/2512.08296) — 단일(SAS) vs 다중 4구조(Independent · Centralized · Decentralized · Hybrid) `260` 구성 × `6` 벤치마크 × `3` 모델 계열 통제 실험. 분해 가능 작업(`+80.8%`)과 순차 작업(`-70.0%`)의 양극화, 역량 포화(단일 기준선 `~45%` 초과 시 다중화 손해, `β=-0.236`, `p=0.004`), 오류 증폭(독립 `17.2×` vs 중앙 검증 병목 `4.4×`), SWE-bench Verified 4종 모두 단일 대비 하락(`-2.1%` ~ `-14.9%`). |
| `GM-08` | `08-he-2025-llm-multi-agent-se-literature-review-acm-tosem-arxiv-2404.04834.pdf` | Junda He, Christoph Treude, & David Lo (`2025`, SMU), *LLM-Based Multi-Agent Systems for Software Engineering: Literature Review, Vision and the Road Ahead* (**ACM TOSEM** Vol. 34, No. 5, `arXiv:2404.04834v4`) | `30p` · `1.5 MB` | `df742fea7776a7c0` | [`DOI: 10.1145/3712003`](https://doi.org/10.1145/3712003) · [`arXiv:2404.04834`](https://arxiv.org/abs/2404.04834) — **ACM TOSEM** 체계적 문헌 조사. Fig. 1에서 LLM 다중 에이전트(LMA) 시스템이 채택한 소프트웨어 프로세스 모델을 **Waterfall** · **Agile/Scrum**(`AgileCoder` · `AgileGen`) · **동적 프로세스**(`Think-on-Process`)로 분류하고, SDLC 전 단계(요구사항·설계·코딩·테스트·리뷰)의 한계와 연구 로드맵을 정리. |
| `GM-09` | `09-lin-kim-chen-2025-soen101-software-process-models-llm-icse-arxiv-2403.15852.pdf` | Feng Lin, Dong Jae Kim, & Tse-Hsun (Peter) Chen (`2025`, Concordia · DePaul), *SOEN-101: Code Generation by Emulating Software Process Models Using Large Language Model Agents* (**IEEE/ACM ICSE 2025**, `arXiv:2403.15852v2`) | `14p` · `392 KB` | `079b54f6d1a86e33` | [`arXiv:2403.15852`](https://arxiv.org/abs/2403.15852) — 에이전트 팀(`FlowGen`)에 **Waterfall** · **TDD** · **Scrum(Agile)** 3종 프로세스 모델을 구현해 4개 벤치마크(HumanEval · HumanEval-ET · MBPP · MBPP-ET) 비교. `FlowGenScrum`이 최고 `Pass@1`(평균 `+15%`)을 기록했고, 설계·테스트·리뷰 단계가 예외 처리 개선과 코드 스멜 감소에 기여함을 실증. |
| `GM-10` | `10-ha-2025-classical-software-process-models-llm-coordination-arxiv-2509.13942.pdf` | Duc Minh Ha, Phu Trac Kien, Tho Quan, & Anh Nguyen-Duc (`2025`), *Evaluating Classical Software Process Models as Coordination Mechanisms for LLM-Based Software Generation* (`arXiv:2509.13942v1`, CC BY 4.0) | `29p` · `4.0 MB` | `d29899353dc1e076` | [`arXiv:2509.13942`](https://arxiv.org/abs/2509.13942) — **Waterfall** · **V-Model** · **Agile** 3종 고전 SE 프로세스 모델을 조율 틀(scaffold)로 적용해 `11` 프로젝트 × `4` GPT 모델(`132` runs) 비교. Waterfall은 비용·토큰 최저, V-Model은 코드량 최다, Agile은 토큰·시간 비용이 높지만 코드 품질 최고라는 트레이드오프를 실측. |

---

## 3. 연관 문헌 및 미확정 열린 슬롯 (링크 추적)

| 구분 | 저자 (연도) · 공식 제목 | 식별자 · 링크 | 다루는 SE 프로세스 / 상태 |
| :---: | :--- | :--- | :--- |
| 연관 실증 | Wasique Islam Shafin 외 (`2025`), *Evaluating Software Process Models for Multi-Agent Class-Level Code Generation* | [`arXiv:2511.09794`](https://arxiv.org/abs/2511.09794) | ClassEval `100` 과제에서 Waterfall 4단계(요구·설계·구현·테스트) 절제 실험 — 구조적 깔끔함 향상 vs 일부 모델의 기능 정확도 하락 |
| 연관 실증 | Minh Huynh Nguyen 외 (`2025`, *IEEE/ACM Forge@ICSE 2025*), *AgileCoder: Dynamic Collaborative Agents for Software Development based on Agile Methodology* | [`arXiv:2406.11912`](https://arxiv.org/abs/2406.11912) | Agile/Scrum 스프린트·백로그·동적 역할 할당을 멀티에이전트 코드 생성에 적용 |
| **열린 슬롯** | **ACM 등재 논문 — Unified Process(UP/RUP) · XP · Agile 직접 비교 실험 (미특정)** | *(저자 · DOI 확인 대기)* | `2026-12-12` 기준 ACM DL · arXiv 교차 검색에서 **UP(Unified Process)와 XP까지 함께 실험 비교한 단일 ACM 논문**은 미확정. 정확한 제목·저자·DOI(`10.1145/...`) 확인 시 `GM-11`로 즉시 추가 예정 |

---

## 4. 더 나은 SW를 위한 `3×3 + C` 상수 `C` 탐색 및 지표 실험 연결

| 실험 질문 (`github-gardenning` · `Agent OS`) | 참조 문헌 | 설계·지표 실험에 쓰는 방식 (`How`) | 쓰지 않는 범위 (`Limit`) |
| :--- | :---: | :--- | :--- |
| **1. 더 나은 SW를 위해 `3×3 + C`의 상수 `C`에 무엇을 둘 것인가?** | `GM-07` · `GM-08` · `GM-09` · `GM-10` | `3×3`(파급 범위 × 실질 빈도) 위에 더할 상수/보정 축 `C`의 후보로 **코드 성숙도**뿐 아니라 **작업 구조(순차 vs 분해 가능) · 조율 오버헤드 · 적용 SE 프로세스(Waterfall/Agile/TDD)별 품질-비용 트레이드오프**를 함께 후보로 올려 비교 실험 | `C`의 정의·단위·가중치를 성급히 고정하거나 단일 종합 점수로 뭉개지 않고 관측 후보로 대조 |
| **2. 에이전트를 몇 개·어떤 구조로 붙일 것인가?** | `GM-07` | 단일 에이전트 역량이 이미 높은 순차 코딩 과제에서는 무리한 다중화가 오히려 손해일 수 있고, 독립형보다 중앙 검증 병목이 오류 증폭을 억제(`17.2× → 4.4×`)한다는 실측을 **조율 구조 비교 기준선**으로 참고 | `GM-07`의 종속변수는 벤치마크 과제 성공률이므로 판정 독립성(`G-1`)이나 리뷰 품질의 직접 근거로 쓰지 않음 |
| **3. 어떤 소프트웨어 공학 프로세스 이론을 에이전트 파이프라인에 적용할 것인가?** | `GM-08` · `GM-09` · `GM-10` | 만능 프로세스는 없으며 **Waterfall(저비용·고정 명세) ↔ V-Model(검증 중시) ↔ Agile/Scrum·TDD(고품질·고토큰 비용)** 간 트레이드오프가 존재함을 전제로, 저장소 성격(`3×3` 셀 위치)과 결합해 어떤 프로세스·게이트가 맞는지 실험으로 검증 | 소규모 벤치마크(HumanEval/MBPP·신규 소형 프로젝트) 수치를 기존 대규모 저장소 유지보수 효과로 과대 일반화하지 않음 |
