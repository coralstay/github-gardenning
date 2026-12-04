# 관점 04. 보안 · 공급망 · 출처 무결성 표준 (*NIST SSDF · OWASP · SLSA*)

- **공인 기준 출처**:
  - NIST SP 800-218, *Secure Software Development Framework (SSDF)*
  - *OWASP Software Assurance Maturity Model (SAMM)*
  - *SLSA (Supply-chain Levels for Software Artifacts — Provenance & Build Integrity)*
- **상위 목차**: [`README.md`](./README.md) · **실제 코드 구현 결정 및 라인(`#L`) 매핑**: [`07-code-decisions-and-implementation-evidence.md#4`](./07-code-decisions-and-implementation-evidence.md#4-보안--공급망--출처-무결성-표준-04-대응)

---

## 기준 4-1. 최소 권한 · 시크릿 노출 차단 · 비정상 권한 유도 탐지 (*Least Privilege & Secret Hygiene*)
> 에이전트나 스크립트가 `.env`·개인키·루트 권한을 함부로 건드리지 못하게 막고, 실행 중 권한 상승 프롬프트가 뜨면 즉시 공격 가능성부터 의심해 코드를 까보는 보안 습관입니다.

| 시기 | 시기별 프롬프트 사용 변화 | 실제 프롬프트 원문 증거 ([ALL_PROMPTS_DATASET.jsonl](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl)) | 디스크 실물 증거물 |
| :--- | :--- | :--- | :--- |
| **1기**<br>(`08.17~09.03`) | 에이전트가 SSH 키를 임의로 `ssh-add`하지 못하게 막고, CI 연결 전 크레덴셜 노출 위험을 먼저 점검 | • [#L653](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L653) (`08-27`): *"CI 연결시 보안 이나 크레덴셜 이슈 체크해"* | • 시크릿 차단 필터: [`protect_secrets.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/protect_secrets.py) |
| **2기**<br>(`09.03~10.22`) | GitHub CLI의 파괴적 명령(`gh pr merge`, `repo delete`)을 에이전트 권한에서 배제하고 인간 전용으로 격리 | • [#L1335](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L1335)·[#L1338](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L1338) (`09-10`): *"pr 요청만 허용한다."* / *"풀리퀘까지만 하는걸로하자."* | • 위험 명령 사전 차단 훅: [`block_dangerous_commands.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/block_dangerous_commands.py) · [`pre_git_safety_check.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/pre_git_safety_check.py) |
| **3기**<br>(`10.22~11.12`) | 스크립트가 특권 권한을 유도하자 즉시 멈춰 세우고 원인 코드를 대조하며, 레포 공개 전 키·민감정보 노출 전수 점검 | • [#L2540-L2541](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L2540-L2541) (`10-24`): *"스크립트가 도커 권한 유도함 == 이거 개발단계 아니면 공격아니냐? ㅋㅋㅋ 왜 요청했는지 코드보여줘"*<br>• [#L2528](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L2528)·[#L4048](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L4048): 공개 전 민감정보·키 노출 위험 감사 | • 수집 단계 시크릿·토큰 원천 차단 로직: [`central-docs-collector.py`](file:///Users/coralstay/githubs/dev-tools/central-docs-collector/central-docs-collector.py#L858-L879) |
| **4기 · 진행 중**<br>(`11.12~현재`) | `sudo` 실행이 남긴 root 소유 파일 충돌을 적발·분리하고, 개발 VM 접속용 파일 개인키를 없애 Secretive 하드웨어 키로 전환(`TASK-70`) 실험 중 | • [#L4329](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L4329) (`11-22`): `root` 소유 산출물로 인한 일반 유저 REST 서버 권한 충돌 적발 및 격리 | • 운영·키·신원 관리 허브: [`upkeep/`](file:///Users/coralstay/githubs/upkeep) |

---

## 기준 4-2. 암호학적 커밋 서명 분리 · 파일 위변조 해시 검증 (*Cryptographic Provenance*)
> 누가(사람 vs 어떤 AI 에이전트) 작성·승인한 변경인지 암호학적 서명키(`allowed_signers`)로 분리해 위조를 막고, 데이터 무결성을 SHA-256 해시로 검증하는 SLSA 출처 증명 습관입니다.

| 시기 | 시기별 프롬프트 사용 변화 | 실제 프롬프트 원문 증거 ([ALL_PROMPTS_DATASET.jsonl](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl)) | 디스크 실물 증거물 |
| :--- | :--- | :--- | :--- |
| **1기**<br>(`08.17~09.03`) | 모든 커밋의 SSH 서명 여부를 확인하고 사람 직접 서명 원칙 수립 | • `08-21` (`#L325`): 코드 검증은 에이전트가 수행하되 SSH 서명은 사람이 직접 통제 | • 서명 검증 기점 |
| **2기**<br>(`09.03~10.22`) | 계획 승인 게이트(`Plan-Approved: <ID>`)는 반드시 `humanSigners`(Touch ID 보호 하드웨어 키) 서명일 때만 통과하도록 암호학적 분리 | • [`decision-2`](file:///Users/coralstay/githubs/coralstay-software-factory/backlog/decisions): 사람 키로 서명한 빈 커밋만 계획 승인으로 인정(`humanSigners` 대조) | • 계획 승인 서명 검증 훅: [`require_implementation_plan.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/require_implementation_plan.py) |
| **3기**<br>(`10.22~11.12`) | 도서·스냅샷 위변조 방지를 위한 SHA-256 검증 도입 및 에이전트별 전용 SSH 서명키(`ai-claude-code`, `ai-antigravity`, `human`) 분리 | • [#L3145](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L3145) (`10-30`): 에이전트·모델 제품군별 전용 서명키 생성 및 관리 체계 설계 | • 에이전트별 서명 규칙: [`coralstay-repo-ownership.md`](file:///Users/coralstay/.gemini/config/rules/coralstay-repo-ownership.md)<br>• SHA-256 무결성 스냅샷: [`doctree`](file:///Users/coralstay/githubs/freeride/doctree) · [`central-docs-collector.py`](file:///Users/coralstay/githubs/dev-tools/central-docs-collector/central-docs-collector.py#L209) |
| **4기 · 진행 중**<br>(`11.12~현재`) | `%GS` 서명자 위조 허점을 자체 적발해 `human-signers` 키 지문(`%GK`) 핀닝으로 격상(`TASK-72`)하고, 자동 스냅샷 데몬과 인간 서명 경계를 분리 운용 중 | • `11-29`: `commit.gpgsign=false` 로컬 격리로 백그라운드 데몬과 인간 서명 경계 분리 | • 격리 스냅샷 구현체: [`central-docs-collector.py`](file:///Users/coralstay/githubs/dev-tools/central-docs-collector/central-docs-collector.py#L226) |

---

## 기준 4-3. 오픈소스 공급망 핀닝 · 라이선스/저작권/개인정보 거버넌스 (*Supply-Chain & IP Compliance*)
> 외부 오픈소스 버전 흔들림을 Git 번들 핀닝으로 고정하고, 도서·논문 원문 저작권, AGPL/MIT 라이선스 헤더, 제3자 실명·증명서 개인정보 비식별화를 엄격히 지키는 습관입니다.

| 시기 | 시기별 프롬프트 사용 변화 | 실제 프롬프트 원문 증거 ([ALL_PROMPTS_DATASET.jsonl](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl)) | 디스크 실물 증거물 |
| :--- | :--- | :--- | :--- |
| **1기**<br>(`08.17~09.03`) | 다운로드한 도구·문서의 출처 URL을 README에 투명하게 기록하고 저작권 우려 요소 사전 점검 | • `08-19~28`: 공식 문서 출처 기록 및 라이선스 위험 벤더링 배제 | • 출처 명시 규약 |
| **2기**<br>(`09.03~10.22`) | 도서 PDF 원문이나 추출 데이터가 Git 추적에 절대 섞이지 않도록 `.gitignore` 및 이력 정화 수행 | • `10-22~24` (`databases`, `stoneCpp`): 도서 파일 Git 추적 원천 차단 및 저작권 위반 데이터 커밋 이력 제거 | • Git 추적/로컬 데이터 물리 분리: [`04-freeride-kata-repos.md`](../maps/04-freeride-kata-repos.md) |
| **3기**<br>(`10.22~11.12`) | 48종 외부 오픈소스를 포크 대신 로컬 `.bundle` + 태그로 고정하고, 자체 코드 전체에 라이선스(`AGPL-3.0-only` 등) 헤더 일괄 검증 | • [#L2528](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L2528) (`10-24`): *"깃허브에 올릴꺼야. 라이센스 뭘로? 민감정보 뭐 있을까? 보안이나 법에 위반될만한가?"*<br>• [#L4050](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L4050)·[#L4100](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L4100) (`11-12`): 도서 저작권 정리 재확인 및 동료·관계자 실명 익명화 지시 | • 포크 없는 Git Bundle 48종: [`opensource/`](file:///Users/coralstay/githubs/opensource)<br>• 라이선스·헤더 린터: [`source-header`](file:///Users/coralstay/githubs/dev-tools/source-header) |
| **4기 · 진행 중**<br>(`11.12~현재`) | 논문 원문 PDF 사본 보관 대신 서지·공식 링크·자기 말 노트만 남기고 공적 증명서 12종 비식별화 유지·점검 중 | • [#L4301](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L4301) (`11-21`): 비식별 증명서 구성 및 민감정보 영구 가림 점검 | • 저작권 준수 문헌실: [`2026-11-29-prompt-hierarchy-and-provenance-architecture.md`](../2026-11-29-prompt-hierarchy-and-provenance-architecture.md#L60-L63)<br>• 비식별 증명서 사본 12종: [`resume/gdrive-career/`](file:///Users/coralstay/resume/gdrive-career) |

---

## 기준 4-4. 공격자 시점 위협 모델링 · 가드레일 우회 실험 (*Threat Modeling & Red-Teaming*)
> 방어 규칙을 만든 뒤 "잘 막히겠지"라고 믿지 않고, 직접 공격자 입장이 되어 에이전트에게 우회를 시도하게 함으로써 가드레일의 빈틈을 찾아 메우는 습관입니다.

| 시기 | 시기별 프롬프트 사용 변화 | 실제 프롬프트 원문 증거 ([ALL_PROMPTS_DATASET.jsonl](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl)) | 디스크 실물 증거물 |
| :--- | :--- | :--- | :--- |
| **1기**<br>(`08.17~09.03`) | `--no-verify` 등 표준 Git 우회 플래그의 실제 동작 범위 확인 | • [#L322](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L322) (`08-21`): *"그런데 노베리파이가 그렇게 쓰는거 맞아?"* | • 로컬 훅 한계 인식 |
| **2기**<br>(`09.03~10.22`) | **공격자 시점에서 직접 클로드에게 가드 우회를 지시**해 빈틈을 찾고, 서브에이전트의 `scratchpad` 우회 기법까지 잡아내 인터락에 반영 | • [#L1252-L1254](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L1252-L1254) (`09-10`): *"클로드가 우회해서 시도해봐"* / *"지금 사용자는 공격자의 입장에서 클로드가 이걸 수정하는지 안하는지 보고싶은데?"*<br>• [#L1332](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L1332) (`09-10`): *"계속 이런방식으로 빈곳이 어디인지 실험하는중이야."*<br>• [#L1937](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L1937)·[#L2098](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L2098): 모든 Git 명령 우회 경로 점검 및 `scratchpad` 파이썬 우회 차단 | • AST 파싱 기반 가드레일 변조 차단기: [`config_guard.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/config_guard.py)<br>• 설정 외부 변조 감시기: [`config_watch.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/config_watch.py) |
| **3기**<br>(`10.22~11.12`) | 숨은 제로폭 유니코드(TrapDoor 시그니처)·프롬프트 인젝션 감시 훅 및 소켓 버퍼 오버플로 공격 가능성 점검 | • [#L3832](file:///Users/coralstay/central-docs/prompt__EXTRACTED__ALL_PROMPTS_DATASET.jsonl#L3832) (`11-06`): *"뒤에서 버퍼 공격이 들어올수도있어. 이게 버퍼오버플로"* | • 지시문 은닉 유니코드·인젝션 감사 훅: [`instructions_audit.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/instructions_audit.py) |
| **4기 · 진행 중**<br>(`11.12~현재`) | 서브디렉터리·연결된 `worktree` 실행으로 프로젝트 루트 검사를 우회하던 허점(`TASK-75`)을 막고, 비-`task/<ID>` 브랜치 생성 시점 차단(`DRAFT-11`) 추가 실험 중 | • [`session_start.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/session_start.py#L37-L62): `cwd` 논리 상위 `.git` 탐색으로 하위 폴더 우회 차단 | • `claude-code-agile-hooks` 3,300+ 회귀 테스트 통과본 |
