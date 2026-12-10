# 23개 저장소별 하지 못한 한계 · 아이디어 · 해야 할 일 갈무리 노트

> 대문(`coralstay/README.md`)을 검토하며 떠오르는 프로젝트별 **하지 못한 한계**, **아이디어**, **해야 할 일(TODO)**을 흐름 끊김 없이 한곳에 먼저 받아적는 단일 인박스입니다.
> 정리가 끝난 항목 중 외부 독자에게 정직하게 공개할 한계와 설계 분기점(`? 여기에 꽂을까 말까?`)은 대문에 요약 반영하고, 실제 착수할 작업만 대상 저장소의 `Backlog.md`(`backlog draft create`)로 승격합니다.

---

## [횡단 아키텍처 분기점] CLI·웹 프로토콜 선택 및 Agent OS 파이프라인 LLM 배치 경계

- **CLI ↔ CLI 파이프라인 통신 프로토콜 선택 문제**: 16종 자체 CLI(`doctree`, `work-order`, `agent-orchestrator`, `source-header`, `krayctl`, `central-docs` 등) 간 결합에서 ① 감사 추적이 남는 파일 원장(`Markdown`·`TSV`·`Git`) ② 무데몬 저지연 `stdio JSONL/NDJSON` 파이프 ③ 강타입 양방향 `Unix Domain Socket / JSON-RPC(MCP) / gRPC` 중 어느 경계에 무엇을 쓸지 실측 기준 정립 필요.
- **CLI·커널 데몬 ↔ 웹페이지 간 프로토콜 선택 문제**: `krayctl`/`tracer_daemon` 커널 텔레메트리와 `agent-orchestrator` 격리 실행 상태를 웹 화면(`trace_dashboard.html`, `Next.js` 대시보드)과 연결할 때 ① 정적 `JSON/SVG` 스냅샷 ② 단방향 실시간 `REST + SSE` ③ 양방향 제어 `WebSocket` / `gRPC-Web` 중 관측 전용 vs 제어 허용 경계에 따른 프로토콜 확정 필요.
- **파이프라인 구간별 LLM 에이전트 배치 결정 (`? 여기에 LLM 에이전트를 꽂을까 말까?`)**:
  - **원칙**: 바이트 채점(`omnivim`), 하드웨어 서명·순서 강제(`claude-code-agile-hooks`), 헤더 린트(`source-header`), `ISBN-13` 체크섬·구문 컴파일처럼 결정론적으로 100% 판정 가능한 하드 게이트에는 LLM을 꽂지 않는다.
  - **검증이 필요한 3대 후보 경계**: ① `STEP 1` 비정형 기술 문헌·법령·표준 규격에서 코드 스켈레톤 및 도메인 검증 규칙을 구조화할 때 ② `STEP 2` 태스크 카드 초안 분해, 도메인 규칙 정합성 검토, 격리된 의미론적 코드 리뷰 심판 단계 ③ `STEP 3` `krayctl` 나노초 병목 판정(`[VERDICT]`)에서 장애 RCA 요약 및 재현 태스크 초안으로 환류할 때 — 무-LLM 베이스라인 대비 결함 포착 증가분·환각률·비용(`$1` 상한)을 대조해 투입 여부 확정.

---

## [기반 플랫폼] 런타임 고정 · 하드웨어 서명 분리 · 엔트리포인트 (`01 ~ 03`)

### 01. `dev-toolchain` (`backlog/` 있음)
- **하지 못한 한계**: `~/githubs` 외부 형제 저장소(`~/github-gardenning`, `~/central-docs`)는 아직 `workspace/repos.tsv` 담당 테이블 범위 밖에 있어 `dev-toolchain workspace owner` 조회 시 `unknown`으로 반환됨.
- **아이디어**: 형제 아카이브·설계 저장소까지 포함한 워크스페이스 소유권·심링크 감사 범위 확장 여부 검토.
- **해야 할 일**: 

### 02. `upkeep` (`backlog/` 있음)
- **하지 못한 한계**: 
- **아이디어**: 
- **해야 할 일**: 

### 03. `coralstay` (`.github-profile`)
- **하지 못한 한계**: `.github-profile` 저장소 자체에는 `backlog/`가 없어 초안·아이디어는 `github-gardenning/PROJECT_LIMITS_AND_IDEAS.md`에서 먼저 갈무리함 (`owner: antigravity`).
- **아이디어**: 외부 직무용 포장 없이 **텍스트로 이루어진 모든 파일을 실행 코드와 단위 테스트로 가져와 Agent OS 위에서 소프트웨어를 만드는 시스템 엔지니어링 작업장** 정체성을 담백하게 유지하고, 저장소별 CLI 진입점과 미결 설계 분기점(`? 여기에 꽂을까 말까?`)을 투명하게 노출.
- **해야 할 일**: 

---

## [지식 인제스천 · 검증 샌드박스] 텍스트 기반 파일의 코드화 및 다언어 실행 검증 (`04 ~ 12`)

### 04. `freeride`
- **하지 못한 한계**: 9개 확장 스캐폴딩 트랙(`handcrafted-ts`·`math`·`it-certifications`·`law`·`business`·`real-estate`·`architecture`·`learning`·`research`)에 텍스트 원문 파일·PDF 코퍼스는 적재되어 있으나, 이를 실행·단위 테스트 코드(`practice/`)로 변환하는 작업은 아직 초기 스캐폴딩 단계임.
- **아이디어**: 분야와 무관하게 텍스트로 이루어진 원문 파일의 개념·산식·제약 조건을 `main.*` + `test.*` 검증 코드 패키지로 변환해 축적하고, 하류 태스크 실행 시 역색인 검색(`Apache Lucene`)으로 필요한 코드만 선별 주입.
- **해야 할 일**: 확장 스캐폴딩 트랙 원문을 `practice/` 표준 단위 테스트 패키지로 순차 코드화하기.

### 05. `doctree` (`backlog/` 있음)
- **하지 못한 한계**: 2단 VLM 전사 품질 검증에서 근거로 삼았던 `EAR 0%`(외란율 0%) 실험 설계가 잘못되어 전사 무왜곡이 타당하게 입증되지 않은 상태.
- **아이디어**: 텍스트 기반 파일·PDF 전사 시 결정론적 파서(OCR·정규식)만 둘 경계와 2단 VLM·LLM 구조화를 거칠 경계를 오류율·비용 실측치로 분리 (`doctree` `DRAFT-1`).
- **해야 할 일**: `handcrafted-python`과 연결된 OCR·VLM 전사 검증 실험 설계를 다시 잡고 재실험·재측정하기.

### 06. `handcrafted-python`
- **하지 못한 한계**: 기존 100쪽 통제 실험의 `EAR 0%`(외란율 0.00%) 결과는 실험 설계 자체가 잘못되어 유효한 실증 근거로 쓸 수 없음.
- **아이디어**: 
- **해야 할 일**: 잘못 설계된 `EAR 0%` 전사 검증 실험을 처음부터 다시 설계하고 재수행하기.

### 07. `handcrafted-cpp`
- **하지 못한 한계**: 
- **아이디어**: 
- **해야 할 일**: 

### 08. `handcrafted-java`
- **하지 못한 한계**: 
- **아이디어**: 
- **해야 할 일**: 

### 09. `databases`
- **하지 못한 한계**: 
- **아이디어**: 
- **해야 할 일**: 

### 10. `devOps-LifeCycle`
- **하지 못한 한계**: 
- **아이디어**: 
- **해야 할 일**: 

### 11. `coding-style-refactoring-principles`
- **하지 못한 한계**: 
- **아이디어**: 
- **해야 할 일**: 

### 12. `omnivim`
- **하지 못한 한계**: 
- **아이디어**: 
- **해야 할 일**: 

---

## [Agent OS 오케스트레이션 · 정책 게이트] 백로그 오케스트레이션 · 실행 훅 게이트 · 커밋 프로비넌스 (`13 ~ 17`)

### 13. `coralstay-software-factory` (`backlog/` 있음)
- **하지 못한 한계**: 파이프라인 내 CLI 도구 간 결합 프로토콜(파일 원장 vs `stdio JSONL` vs `Unix Socket`/`JSON-RPC(MCP)`/`gRPC`)과 CLI·데몬 ↔ 웹 대시보드 간 프로토콜(정적 스냅샷 vs `REST+SSE` vs `WebSocket`), 그리고 각 파이프라인 경계별 LLM 에이전트 투입 기준(`? 여기에 꽂을까 말까?`)이 단일 ADR로 확정되지 않음.
- **아이디어**: 무-LLM 결정론적 하드 게이트로 고정할 경계와 격리 LLM 에이전트를 심을 경계를 비용(`$1` 상한)·지연·환각 위험 실측치로 판별하는 아키텍처 의사결정 매트릭스 수립 (`coralstay-software-factory` `DRAFT-1`).
- **해야 할 일**: CLI 간 · 웹페이지 간 프로토콜 선택 및 파이프라인 구간별 LLM 에이전트 배치 트레이드오프 SDD/ADR 작성 및 프로토타입 벤치마크 수행.

### 14. `agent-orchestrator` (`backlog/` 있음)
- **하지 못한 한계**:
  - 상류(`freeride` · `doctree`)에서 텍스트 기반 파일을 변환해 축적한 수많은 검증 코드·주의사항(`PITFALLS`) 중 현재 태스크에 어떤 코드만 골라 문맥 오염 없이 프롬프트에 넣을지(`STEP 1 PICK ➔ STEP 2 ORCH`) 결정론적 검색·선별기가 아직 연결되지 않음.
  - 현재 격리 워크트리 프로세스 실행 상태와 `Verdict` 판정 결과를 외부 CLI나 웹 대시보드에 실시간 스트리밍하는 표준 IPC/웹 프로토콜 인터페이스가 없음.
- **아이디어**:
  - 단일 JVM(Java 25) 내부에 별도 서버 데몬 없이 임베디드 **Apache Lucene**(역색인·`BM25`·코드 식별자 토큰 검색)을 두어 태스크 카드 요구사항에 맞는 상위 참고 코드만 선별 주입 (`agent-orchestrator` `DRAFT-9`).
  - `stdio JSONL` 이벤트 스트림 또는 `SSE` 읽기 전용 상태 엔드포인트 경량 노출 검토.
- **해야 할 일**: `DRAFT-9` 기준으로 임베디드 Apache Lucene 색인·조회 포트 설계 및 목표 스니펫 `Recall@K`·토큰 절감률 실측.

### 15. `claude-code-agile-hooks` (`backlog/` 있음)
- **하지 못한 한계**: 
- **아이디어**: 
- **해야 할 일**: 

### 16. `coding-agent-git-commit-tool` (`backlog/` 있음)
- **하지 못한 한계**: 
- **아이디어**: 
- **해야 할 일**: 

### 17. `source-header` (`backlog/` 있음)
- **하지 못한 한계**: 
- **아이디어**: 
- **해야 할 일**: 

---

## [타겟 워크로드 · 커널 관측 · 감사 원장] 풀스택 런타임 · eBPF 실측 · 아카이브 역추적 (`18 ~ 23`)

### 18. `react-next-spring-postgresql-terraform-aws` (`backlog/` 있음)
- **하지 못한 한계**: 
- **아이디어**: `Next.js ↔ Spring Boot` 실시간 상태 스트림 전달 구간에서 `REST + SSE` vs `WebSocket` 프로토콜 선택 실험 타겟으로 활용.
- **해야 할 일**: 

### 19. `ebpf-wire-to-code-tracer` (`backlog/` 있음)
- **하지 못한 한계**:
  - `BPF_RINGBUF_OUTPUT(events, 1 << 16)`이 `256 MB` 고정 커널 메모리를 점유하나 `s_cgroup_low_headroom`(`< 64 MB`) 가드가 LRU 해시맵만 축소해 소형 컨테이너(`128~256 MB`)에서 `ENOMEM`/OOM 위험이 남으며, `-m`(`--min-latency-us`) 필터가 유저 공간 사후 드롭 방식이라 고부하 RingBuf 대역폭을 줄이지 못함.
  - 단일 TCP 소켓 위 HTTP/2·gRPC 동시 스트림 멀티플렉싱(`sock_req_map` 1소켓=1`req_id`)과 M:N 유저 공간 코루틴(Go `goid`, Rust `Tokio`, JVM Virtual Thread — `active_ctx_map` OS `TID` 키)은 런타임 ABI 파편화 및 Verifier 복잡도 억제를 위해 현 단계 명시적 비목표(Non-Goals)로 선을 그음 (`decision-1`).
  - `trace_dashboard.html` 갱신이 정적 파일 방식이며 `tracer_agent.py`(LLM 병목 해석기)의 실시간 vs 사후 오프라인 RCA 경계가 미확정됨.
- **아이디어**:
  - **트랙 C 채택 (`decision-1`)**: 언어 비종속적 프로덕션 SLA 하드닝(`DRAFT-1`·`DRAFT-2`)과 커널 내 계층별(L2~L7) `BPF_PERCPU_ARRAY` `log2` 지연 히스토그램 상시 집계(`0 B` 전송) + 꼬리 지연 스파이크(Tail Exemplar) 선별 방출 2단 엔진(`DRAFT-3`) 결합.
  - 커널 데몬 ➔ 웹 대시보드 구간 `SSE` vs `WebSocket` 지연·부하 실측 및 무-LLM `[VERDICT]` 규칙 판정 대비 LLM RCA 에이전트 효용 검증.
- **해야 할 일**:
  - `DRAFT-1`: `256 MB` 고정 RingBuf의 `s_cgroup_low_headroom` 동적 축소 연동 및 `--ringbuf-mb` 옵션 추가.
  - `DRAFT-2`: 리눅스 표준 커널 프로파일링(`bpf_stats_enabled`, `veristat`, `kretprobe nmissed`) 및 개방 루프 Zero-Drop RPS / `Δp99.9` SLA 성적표 수립.
  - `DRAFT-3`: 커널 내 L2~L7 상시 `log2` 지연 히스토그램 + 꼬리 지연 Exemplar 선별 방출 2단 엔진 구현.

### 20. `troubleshooting` (`backlog/` 있음)
- **하지 못한 한계**: 
- **아이디어**: 
- **해야 할 일**: 

### 21. `central-docs-collector` (`backlog/` 있음)
- **하지 못한 한계**: 
- **아이디어**: 
- **해야 할 일**: 

### 22. `central-docs`
- **하지 못한 한계**: 서점 결제 영수증 원본이 없는 종이책 스캔본은 정확한 결제일 대신 `[판권지 최신 쇄 발행일 ~ PDF 스캔 생성일/Drive 입고일]` 상·하한 구간으로만 구매·소장 시점을 추정할 수 있음.
- **아이디어**: 로컬 234권 전수 PDF의 앞·뒤 판권지 Apple Vision OCR 및 PDF 메타데이터(`/CreationDate`, 페이지 수)를 전수 재추출해 구판 스캔본-신판 ISBN 역전과 서명 오매칭을 교정하고 도서별 소장 추정 구간을 명세.
- **해야 할 일**: 추후 온라인 서점(알라딘·예스24·교보문고 등) 주문내역 CSV 확보 시 결제일 단위로 소장 시점 상·하한 폭 좁히기.

### 23. `github-gardenning`
- **하지 못한 한계**: 
- **아이디어**: 
- **해야 할 일**: 
