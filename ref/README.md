---
doc_type: reference
title: ref-evidence-index
status: active
created_date: '2026-12-10'
updated_date: '2026-12-12'
---

# `ref/` — `3×3 + C` 매트릭스 · 에이전트 스케일링 · SE 프로세스 · 품질 지표 근거 문헌 보관함

> **격리 원칙**: `.gitignore`의 `ref/*` · `!ref/README.md` · `!ref/PEP_REFERENCE.md` · `!ref/CI_CD_GATE_REFERENCE.md` · `!ref/AGENT_SE_PROCESS_REFERENCE.md` · `*.pdf` 규칙으로 실제 PDF 원문은 로컬에만 격리 보관하고, 색인·기준 문서(`.md`)만 Git으로 추적합니다.

---

## 1. 로컬 확보 완료 원문 (`10종` · 총 `316쪽` · 공식 오픈 액세스)

| ID | 로컬 파일명 (`ref/`) | 저자 (연도) · 공식 제목 | 분량 · 크기 | `SHA-256` (앞 16자) | 공식 출처 및 핵심 근거 |
| :---: | :--- | :--- | :---: | :---: | :--- |
| `GM-01` | `01-krisper-2021-problems-with-risk-matrices-ordinal-scales-arxiv-2103.05440.pdf` | Michael Krisper (`2021`), *Problems with Risk Matrices Using Ordinal Scales* | `11p` · `855 KB` | `24332003770f4777` | [`arXiv:2103.05440`](https://arxiv.org/abs/2103.05440) — **Fig. 9 (p.8)**: Cox 3대 공리(약한 일관성·중간성·일관 채색)를 만족하는 최소 3등급 격자가 **`3×3`** 임을 제시; 서열 척도 임의 산술 금지(p.7) 및 비율 척도 정량 식 결합 근거 |
| `GM-02` | `02-taggart-wilke-2025-warnings-based-on-risk-matrices-arxiv-2502.08891.pdf` | Robert J. Taggart & David J. Wilke (`2025`), *Warnings based on risk matrices: a coherent framework with consistent evaluation* | `34p` · `1.6 MB` | `c568b7b48a224297` | [`arXiv:2502.08891`](https://arxiv.org/abs/2502.08891) — 리스크 매트릭스 기반 다단계 경보(`③`·`⑥`)의 **단조성(monotonicity)** 및 객관적 사후 평가(consistent scoring) 프레임워크 |
| `GM-03` | `03-le-2021-architectural-decay-issue-change-proneness-arxiv-2102.09835.pdf` | Duc Minh Le, Suhrid Karthik, Marcelo Schmitt Laser, & Nenad Medvidovic (`2021`), *Architectural Decay as Predictor of Issue- and Change-Proneness* | `12p` · `714 KB` | `46bd0fdc0776b33b` | [`arXiv:2102.09835`](https://arxiv.org/abs/2102.09835) — 아키텍처 부식(스멜)과 **변경 빈발성(Change-Proneness) · 결함 유발성(Issue-Proneness)** 간 실증 상관관계 |
| `GM-04` | `04-hrishikesh-2025-co-change-graph-entropy-defect-prediction-arxiv-2504.18511.pdf` | Ethari Hrishikesh, Amit Kumar, Meher Bhardwaj, & Sonali Agarwal (`2025`), *Co-Change Graph Entropy: A New Process Metric for Defect Prediction* | `6p` · `593 KB` | `0b2158ba83b06921` | [`arXiv:2504.18511`](https://arxiv.org/abs/2504.18511) — **동시 변경(Co-Change) 프로세스 지표**가 언어 독립적이며 정적 제품 지표보다 결함 예측력이 우수함을 실증 |
| `GM-05` | `05-dora-2024-accelerate-state-of-devops-report.pdf` | Google Cloud DORA (`2024`), *Accelerate State of DevOps Report 2024* | `120p` · `39.0 MB` | `45a1b62564c603e0` | [DORA 2024 공식 PDF](https://dora.dev/research/2024/dora-report/2024-dora-accelerate-state-of-devops-report.pdf) — **p.11**: `Change Failure Rate`와 **`Rework Rate`** 가 함께 **Software Delivery Stability** 단일 요인을 형성함을 통계 검증 |
| `GM-06` | `06-aliabadi-2026-lessons-outlive-failures-ai-coding-agents-arxiv-2610.32578.pdf` | Hassan Hassanzadeh Aliabadi (`2026`), *Lessons Outlive Their Failures: A Case Study of Rules for AI Coding Agents* | `16p` · `533 KB` | `4162e8c8e88c0cfa` | [`arXiv:2610.32578`](https://arxiv.org/abs/2610.32578) — AI 코딩 에이전트 하네스(규칙 파일·런타임 훅·자동 검사) 6주 118건 실패 실증: 문서 드리프트(`48/118`) 최다, 결정론적 검사만 재발 100% 차단 |
| `GM-07` | `07-kim-2026-towards-a-science-of-scaling-agent-systems-arxiv-2512.08296v3.pdf` | Yubin Kim 외 19인 (`2025`/`2026`), *Towards a Science of Scaling Agent Systems* (v3) | `44p` · `3.4 MB` | `028f329010d95143` | [`arXiv:2512.08296`](https://arxiv.org/abs/2512.08296) — Google Research · DeepMind · MIT `260` 구성 통제 실험: 단일 vs 다중 4구조(`+80.8%` ~ `-70.0%`), 역량 포화(`~45%`), 오류 증폭(독립 `17.2×` vs 중앙 `4.4×`), SWE-bench 다중화 하락 |
| `GM-08` | `08-he-2025-llm-multi-agent-se-literature-review-acm-tosem-arxiv-2404.04834.pdf` | Junda He, Christoph Treude, & David Lo (`2025`, *ACM TOSEM*), *LLM-Based Multi-Agent Systems for Software Engineering: Literature Review, Vision and the Road Ahead* | `30p` · `1.5 MB` | `df742fea7776a7c0` | [`DOI: 10.1145/3712003`](https://doi.org/10.1145/3712003) · [`arXiv:2404.04834`](https://arxiv.org/abs/2404.04834) — **ACM TOSEM** 문헌 조사: Waterfall · Agile/Scrum · 동적 SE 프로세스 모델의 LLM 멀티에이전트 적용 지도 및 연구 과제 |
| `GM-09` | `09-lin-kim-chen-2025-soen101-software-process-models-llm-icse-arxiv-2403.15852.pdf` | Feng Lin, Dong Jae Kim, & Tse-Hsun (Peter) Chen (`2025`, *IEEE/ACM ICSE 2025*), *SOEN-101: Code Generation by Emulating Software Process Models Using Large Language Model Agents* | `14p` · `392 KB` | `079b54f6d1a86e33` | [`arXiv:2403.15852`](https://arxiv.org/abs/2403.15852) — 에이전트 팀(`FlowGen`)에 Waterfall · TDD · Scrum(Agile) 프로세스 모델을 구현·비교(`FlowGenScrum` 평균 `+15%`, 코드 스멜 감소) |
| `GM-10` | `10-ha-2025-classical-software-process-models-llm-coordination-arxiv-2509.13942.pdf` | Duc Minh Ha, Phu Trac Kien, Tho Quan, & Anh Nguyen-Duc (`2025`), *Evaluating Classical Software Process Models as Coordination Mechanisms for LLM-Based Software Generation* | `29p` · `4.0 MB` | `d29899353dc1e076` | [`arXiv:2509.13942`](https://arxiv.org/abs/2509.13942) — Waterfall · V-Model · Agile 3종 고전 SE 프로세스 조율 비교(`132` runs): 비용 효율(Waterfall) vs 코드 품질(Agile) 트레이드오프 실측 |

---

## 2. 인용 원전 중 자동 다운로드 제외 문헌 (유료 저널·접근 제한)

아래 고전 원전은 저널 페이월·서버 접근 제한으로 자동 수집하지 않았으며, 검증된 식별자(`DOI` / `PMC`)만 기록합니다. 핵심 정리는 위 로컬 확보 논문(`GM-01`~`GM-05`)에 직접 인용·확장되어 있습니다.

| 저자 (연도) | 공식 제목 | 검증 식별자 | 핵심 근거 |
| :--- | :--- | :--- | :--- |
| Louis Anthony Cox, Jr. (`2008`) | *What's Wrong with Risk Matrices?* (*Risk Analysis*, 28(2):497–512) | [`DOI: 10.1111/j.1539-6924.2008.01030.x`](https://doi.org/10.1111/j.1539-6924.2008.01030.x) | 리스크 매트릭스의 범위 압축·순위 역전 증명 및 3대 일관성 공리 정의 (`GM-01`에 상세 인용) |
| Nelson Cowan (`2001` / `2010`) | *The Magical Number 4 in Short-Term Memory* (*BBS* 2001) / *The Magical Mystery Four* (*CDPS* 2010) | [`DOI: 10.1017/S0140525X01003922`](https://doi.org/10.1017/S0140525X01003922) · [`PMC2864034`](https://pmc.ncbi.nlm.nih.gov/articles/PMC2864034/) | 인간 순수 작업 기억 용량 한계 `~4` 청크(축당 3단계 `저·중·고` 인지 상한 근거) |
| David L. Parnas (`1972`) | *On the Criteria To Be Used in Decomposing Systems into Modules* (*CACM*, 15(12):1053–1058) | [`DOI: 10.1145/361598.361623`](https://doi.org/10.1145/361598.361623) · [`CMU-CS-71-101`](https://doi.org/10.1184/R1/6607958) | 변경 가능성(Axis of Change) 기준 모듈 분리 원리 |
| Nachiappan Nagappan & Thomas Ball (`2005`) | *Use of Relative Code Churn Measures to Predict System Defect Density* (*ICSE '05*, pp. 284–292) | [`DOI: 10.1145/1062455.1062514`](https://doi.org/10.1145/1062455.1062514) | 절대 변경량이 아닌 **상대 코드 변경량(Relative Churn)** 이 결함 밀도를 `89%` 정확도로 예측 |
| Harald Gall, Karin Hajek, & Mehdi Jazayeri (`1998`) | *Detection of Logical Coupling Based on Product Release History* (*ICSM '98*, pp. 190–198) | [`DOI: 10.1109/ICSM.1998.738508`](https://doi.org/10.1109/ICSM.1998.738508) | 릴리스 이력 기반 **논리적·시간적 동시 변경 결합(Logical Coupling)** 최초 정식화 |

---

## 3. Python 공식 PEP 레퍼런스 (`ref/peps/` `14종` · Public Domain / CC0)

`github-gardenning`의 Python 3.9+ 표준 라이브러리 패키지·CLI가 준수하는 공식 PEP 14종 원문(`.rst`, 출처 [`python/peps`](https://github.com/python/peps))을 로컬 `ref/peps/`에 확보했고, 상세 규칙과 [`pyproject.toml`](../pyproject.toml) 강제 매핑은 **[`ref/PEP_REFERENCE.md`](./PEP_REFERENCE.md)** 에 정리했습니다.

- **로컬 확보 목록**: `PEP 8` · `PEP 20` · `PEP 257` · `PEP 440` · `PEP 484` · `PEP 517` · `PEP 518` · `PEP 557` · `PEP 563` · `PEP 585` · `PEP 604` · `PEP 621` · `PEP 649` · `PEP 723` (전수 `SHA-256` 검증 완료, `.gitignore`의 `ref/*` 규칙으로 원문 `.rst`는 로컬 격리하고 [`ref/PEP_REFERENCE.md`](./PEP_REFERENCE.md)만 Git 추적)

---

## 4. CI/CD 게이트(`G1`~`G12`) · 누출 계측(`E1`~`E8`) 출처 및 측정 기준서

`github-gardenning`의 `G1`~`G12` 방어 게이트와 "게이트가 언제 뚫렸는가?"를 정량 측정하는 `E1`~`E8` 누출·돌파 지표의 전체 출처(보유 도서 · 국제 표준 · 외부 핵심 서적 · Udacity/Udemy 커리큘럼 · GitHub/OWASP/OpenSSF/SLSA 공식 문서)와 `garden gate-audit` 측정 매핑은 **[`ref/CI_CD_GATE_REFERENCE.md`](./CI_CD_GATE_REFERENCE.md)** 에 통합 기록했습니다.

---

## 5. 에이전트 스케일링 · SE 프로세스 모델 기준서 (`GM-07`~`GM-10`)

김유빈님 외(*Towards a Science of Scaling Agent Systems*, `arXiv:2512.08296`)와 ACM/IEEE-ACM 소프트웨어 공학 프로세스 모델 문헌(*ACM TOSEM* He et al. · *ICSE 2025* SOEN-101 · Ha et al.)의 상세 서지·적용 경계·열린 UP/XP 슬롯 및 `3×3 + C` 미정 상수 `C` 탐색 연결은 **[`ref/AGENT_SE_PROCESS_REFERENCE.md`](./AGENT_SE_PROCESS_REFERENCE.md)** 에 정리했습니다.
