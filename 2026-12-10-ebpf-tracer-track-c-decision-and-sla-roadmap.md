# eBPF Wire-to-Code Tracer 차기 아키텍처 설계 결정: 트랙 C 채택 및 국제 표준 기반 SLA 아젠다

- **작성일**: `2026-12-10`
- **대상 워크스페이스 / 저장소**: [`~/githubs/dev-tools/ebpf-wire-to-code-tracer`](file:///Users/flynn_macpro/githubs/dev-tools/ebpf-wire-to-code-tracer) (`owner: antigravity`)
- **연결된 Backlog 결정 · 초안**:
  - [`decision-1`](file:///Users/flynn_macpro/githubs/dev-tools/ebpf-wire-to-code-tracer/backlog/decisions/decision-1%20-%20트랙-C-상시-커널-히스토그램·꼬리-지연-Exemplar-및-성능-SLA-하드닝-채택.md)
  - [`DRAFT-1`](file:///Users/flynn_macpro/githubs/dev-tools/ebpf-wire-to-code-tracer/backlog/drafts/draft-1%20-%20256MB-고정-RingBuf-cgroup-저메모리-동적-축소-및-ringbuf-mb-옵션-추가.md) · [`DRAFT-2`](file:///Users/flynn_macpro/githubs/dev-tools/ebpf-wire-to-code-tracer/backlog/drafts/draft-2%20-%20리눅스-표준-커널-BPF-프로파일링-및-개방-루프-Zero-Drop-SLA-벤치마크-수립.md) · [`DRAFT-3`](file:///Users/flynn_macpro/githubs/dev-tools/ebpf-wire-to-code-tracer/backlog/drafts/draft-3%20-%20커널-내-L2-L7-상시-log2-지연-히스토그램-및-꼬리-지연-Exemplar-선별-방출-엔진.md)
  - [`04_adr_track_c_always_on_roadmap_and_boundaries.md`](file:///Users/flynn_macpro/githubs/dev-tools/ebpf-wire-to-code-tracer/references/specifications/04_adr_track_c_always_on_roadmap_and_boundaries.md)
- **조사 근거**: [kray_common.h](file:///Users/flynn_macpro/githubs/dev-tools/ebpf-wire-to-code-tracer/progs/kray_common.h#L339-L355), [kray_bpf_core_compat.h](file:///Users/flynn_macpro/githubs/dev-tools/ebpf-wire-to-code-tracer/kray_bpf_core_compat.h#L77-L81), [tracer_daemon.c](file:///Users/flynn_macpro/githubs/dev-tools/ebpf-wire-to-code-tracer/tracer_daemon.c#L330-L340), [daemon_formatter.h](file:///Users/flynn_macpro/githubs/dev-tools/ebpf-wire-to-code-tracer/daemon/daemon_formatter.h#L230-L234) 및 리눅스 업스트림 BPF / IETF / CNCF 표준 대조

---

## 1. 왜 필요한가 (Why · 문제와 배경)

7계층(L2 XDP ~ L7 Uprobe & Egress) 기능 정합성과 문서·시맨틱 앵커 무결성(`test_scen_105` 및 7대 스위트)이 완료된 뒤, 프로젝트 본래 목적(*"실운영 서버에서 언어 런타임 시계 바깥의 유령 지연을 정밀 포착한다"*)에 비추어 다음 세 가지 선택지가 도출되었다.

- **트랙 A (내실·성능 SLA 하드닝)**: `256 MB` 고정 RingBuf의 소형 컨테이너 `ENOMEM` 위험 해소 + 공인 커널·부하 성능 SLA 성적표 확보 (단점: 단발성 전수 스트리밍 한계 유지).
- **트랙 B (HTTP/2 멀티플렉싱 · Go/Tokio 코루틴 전면 확장)**: 현대 비동기 마이크로서비스까지 추적 범위 확대 (단점: 컴파일러 버전마다 깨지는 런타임 내부 오프셋 의존성 및 Rocky 9.8 `5.14` Verifier 명령어 한계 충돌 위험).
- **트랙 C (채택 — 내실 하드닝 + 언어 비종속적 상시 커널 히스토그램 & 꼬리 지연 Exemplar 2단 엔진)**: 런타임 ABI 파편화 부채는 피하면서, 단발성 캡처 도구를 상시 운영(Always-On) 꼬리 지연 감시기로 격상.

---

## 2. 어떻게 동작하는가 (How · 트랙 C 3단계 아젠다)

| 순서 | Backlog 초안 | 입력(`In`) ➔ 처리(`Process`) ➔ 출력(`Out`) |
| :---: | :---: | :--- |
| **1** | `DRAFT-1`<br>(Agenda C-1) | `In`: cgroup 메모리 헤드룸(`< 64 MB`) 또는 `--ringbuf-mb` 플래그<br>`Process`: [tracer_daemon.c](file:///Users/flynn_macpro/githubs/dev-tools/ebpf-wire-to-code-tracer/tracer_daemon.c#L330-L340) `s_cgroup_low_headroom` 진입 시 7개 LRU 맵뿐 아니라 `skel->maps.__bpf_rb_events`(`256 MB` 기본)도 `bpf_map__set_max_entries()`로 동적 축소<br>`Out`: `128 MB` 소형 컨테이너 무중단 기동(`ENOMEM` 0건) |
| **2** | `DRAFT-2`<br>(Agenda C-2) | `In`: 48개 실부착 커널 훅 + 개방 루프 일정 도착률 부하(Coordinated Omission 교정) + 다중 블로킹 연결<br>`Process`: `kernel.bpf_stats_enabled=1`, `veristat`, `bpftool map show`(`bytes_memlock`), `kretprobe` `nmissed`, IETF RFC 8239/5481 마이크로버스트·지터 계측<br>`Out`: 훅별 `avg_run_ns`, CPU 점유율(`< 3%`), 최대 무손실(Zero-Drop) RPS 및 `Δp99.9` 공인 SLA 리포트 |
| **3** | `DRAFT-3`<br>(Agenda C-3) | `In`: 지속 운영 트래픽 및 `-m`(`min_latency_ns`) 임계치<br>`Process`: 평상시 커널 `BPF_PERCPU_ARRAY` 맵에서 L2~L7 `log2` 지연 히스토그램만 `O(1)` 갱신(링버퍼 전송 `0 B`) ➔ 지연 초과 또는 드롭(`0x08`)/재전송(`0x04`)/RST(`0x02`) 발생 `req_id`(Tail Exemplar)만 7계층 증거 방출<br>`Out`: 계층별 `p50/p95/p99/p99.9` 상시 분포표 + RingBuf 대역폭 `95%+` 절감 + 스파이크 요청 `100%` 인과 포착 |

---

## 3. 무엇으로 확인하는가 (Verify · 적용할 5대 외부 표준 및 판정 기준)

1. **Linux Upstream BPF Runtime & Verifier 표준**: `veristat`, `sysctl kernel.bpf_stats_enabled=1`, `bpftool prog profile` (전체 CPU `< 3%`), `/sys/kernel/debug/kprobes/list` (`kretprobe` `nmissed == 0`).
2. **컨테이너 에이전트 자원 SLA (USE Method)**: `bpftool map show` 고정 커널 메모리(`bytes_memlock`) + 유저 데몬 RSS 합계 상용 SLA 범위 확인 및 `128 MB` cgroup 로드 성공.
3. **네트워크 부하 지연 및 마이크로버스트 표준 (IETF RFC 8239 / RFC 5481 / RFC 6349)**: 유휴 상태가 아닌 부하 하 지연(Working Latency under Load)과 패킷 지연 변이(PDV), `drop_count == 0` 최대 RPS 임계치 실측.
4. **꼬리 지연 통계 무결성 (Coordinated Omission 교정 / HdrHistogram)**: 일정 도착률 개방 루프 부하 하 ABABAB 교차 실험으로 `Δp99.9` 및 상시 모드 이벤트 절감률(`>= 95%`) 검증.
5. **시각 정밀도 및 추적 상호운용성 경계 (SO_TIMESTAMPING / W3C Trace Context / OTel)**: 소프트웨어 `bpf_ktime_get_ns()`와 Pre-XDP SoftIRQ 큐잉(`/proc/net/softnet_stat` `time_squeeze`) 격차 및 드롭 발생 시 데이터 오염 경고(Data Tainting) 명시.

---

## 4. 어디까지이고 대가·한계는 무엇인가 (Limit & Explicit Non-Goals)

- **명시적 비목표 1 — 단일 소켓 HTTP/2 · gRPC 다중 스트림 분리 제외**: [`sock_req_map`](file:///Users/flynn_macpro/githubs/dev-tools/ebpf-wire-to-code-tracer/progs/kray_common.h#L352)(`1 소켓 = 1 req_id`) 구조를 유지하며, 커널 내 HTTP/2 프레임 파싱은 도입하지 않는다.
- **명시적 비목표 2 — M:N 유저 공간 코루틴(Go `goid`, Rust `Tokio`, JVM Virtual Thread) ABI 추적 제외**: [`active_ctx_map`](file:///Users/flynn_macpro/githubs/dev-tools/ebpf-wire-to-code-tracer/progs/kray_common.h#L339)(OS `TID` + 64-슬롯 핸드오프 링) 구조를 유지하며, 언어 버전별 내부 구조체 오프셋 결합은 도입하지 않는다.
- **감수하는 대가**: 단일 연결 동시 스트림 인터리빙(HTTP/2)이나 커널 스케줄링 개입 없는 동일 `TID` 코루틴 스위칭 환경에서는 `req_id` 덮어쓰기가 발생할 수 있음을 공식 한계로 투명하게 문서화한다.
