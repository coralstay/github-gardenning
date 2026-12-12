# 외부 경계면 방어·훅 규칙 묶음·인지부하 절감 리뷰 시각화 아키텍처 기록

- **작성일**: 2026-10-30
- **대상 워크스페이스 (Read-Only)**: [`~/githubs`](file:///Users/coralstay/githubs)
  - [`coralstay-software-factory`](file:///Users/coralstay/githubs/coralstay-software-factory/README.md) ([`design`](file:///Users/coralstay/githubs/coralstay-software-factory/design/README.md), [`claude-code-agile-hooks`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/README.md), [`coding-agent-git-commit-tool`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/README.md), [`agent-orchestrator`](file:///Users/coralstay/githubs/coralstay-software-factory/components/agent-orchestrator/README.md))
  - [`freeride/doctree`](file:///Users/coralstay/githubs/freeride/doctree/README.md)
  - [`dev-tools/dev-toolchain`](file:///Users/coralstay/githubs/dev-tools/dev-toolchain/README.md), [`dev-tools/ebpf-wire-to-code-tracer`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/PROMPT_SPEC.md)

---

## 1. 왜 '100% 커버리지 + 빈 슬롯 제로 + 추적 표식'인가 (다층적 이점과 트레이드오프)

이 구조는 단순히 추적가능성이나 보안 중 어느 하나의 이유 때문에 존재하는 것이 아니라, 하나의 규율이 아래의 다층적 이점을 동시에 맞물려 돌아가게 만드는 <strong>기하학적 잠금장치(Software Vise)</strong>이다.

1. **AI 비결정성 및 임의 수정 탐지 (Tripwire)**: 모든 줄과 분기가 100% 단언에 물려 있고 죽은 코드(`vulture`)가 0이므로, AI가 기존 로직을 임의로 건드리거나 우회 분기를 추가하는 순간 테스트 또는 커버리지 게이트가 즉시 터진다.
2. **메모리·런타임 빈 슬롯 제거를 통한 인젝션 표면 차단**:
   - Python `@dataclass(frozen=True, slots=True)` 및 `MappingProxyType`: 런타임 `__dict__` 동적 속성 주입(Prototype/Attribute Pollution)과 상태 변조 차단.
   - C/eBPF `ctypes.Structure`의 `_pack_ = 1` ([`tracer_agent.py`](file:///Users/coralstay/githubs/dev-tools/ebpf-wire-to-code-tracer/tracer_agent.py#L96-L152)): 컴파일러 암묵적 패딩(Uninitialized Kernel Stack/Ringbuf Padding)을 통한 커널 메모리 유출(Info Leak) 및 오프셋 오염 차단.
3. **추적가능성을 통한 디버깅 타겟 축소**: `요구사항 ID` ↔ `태스크 카드(AC/규칙)` ↔ `테스트 표식(<ID>#<n>, <ID>#B<k>, <ID>#D<n>)` ↔ `커밋 트레일러(Task-Id)`가 1:1로 묶여 있어 장애나 회귀 발생 시 탐색 범위를 단일 함수와 단일 규칙으로 즉시 좁힌다.

### 실제 코드에 기록된 트레이드오프(관성·호환성 비용)의 흔적
- **대화형 에디터 커밋 및 DRY 포기**: [`prepare-commit-msg` (L2-L31, L71-L85)](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/hooks/prepare-commit-msg#L2-L31)에서 `--no-verify` 우회를 원천 차단하기 위해 `commit-msg`와 `post-commit`을 `prepare-commit-msg`로 통합하면서 에디터 경로를 포기(decision-18)했고, 단일 훅 파일의 독립 감사를 위해 설정 해석 블록을 바이트 단위로 복제(`byte-identical`, decision-16)했다. 또한 [`is_replay_commit()` (L129-L148)](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/hooks/prepare-commit-msg#L129-L148)에서 Git 2.54.0의 재생·병합 예외를 막기 위해 `$2` 인자와 4개 상태 파일(`MERGE_HEAD`, `CHERRY_PICK_HEAD`, `REBASE_HEAD`, `REVERT_HEAD`)을 OR 조건으로 방어하고 있다.
- **명칭·경로 변경 시의 마이그레이션 비용**: [`merge_settings.py` (L19-L29, L46-L94)](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/scripts/merge_settings.py#L46-L94)에서 `claude-rails` → `claude-code-agile-hooks` 개명 시 `~`, `${HOME}`, `$HOME` 변종 경로를 정규화·치환하는 마이그레이션 로직이 필요했으며, [`prepare-commit-msg` (L81-L85)](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/hooks/prepare-commit-msg#L81-L85)에서도 레거시 `gitformat.conf` / `gitformat.*` 키 호환(GF-133)을 유지하고 있다.

---

## 2. 외부 경계면(External Boundaries) 4대 → 11대 확장 및 '가짜 그린' 패치 명세

### 2.1 11대 외부 경계면 분류표

| 번호 | 경계면 식별자 (`ExternalBoundary`) | 세부 채널 (`BoundaryKind`) | 방어 대상 (외부에서 유입되는 가짜 그린·오염·인젝션) |
| :--- | :--- | :--- | :--- |
| **1** | `PROCESS_TERMINAL` | `PROCESS_IO` | CLI 인자, 환경변수, 시그널(`SIGINT`/`SIGTERM`), 터미널 폭·비대화형 파이프 |
| **2** | `NETWORK_API` | `DRIVE_NETWORK` | 외부 HTTP/API 타임아웃, 비정상 스킴(`file://` 등 SSRF), 응답 크기 한도(10MiB) |
| **3** | `FILESYSTEM` | `LOCAL_FS`, `SQLITE_STORE` | VFS 원자적 교체(`fsync`+`replace`), 경로 탈출(`..`), 손상된 스냅샷·SQLite DB |
| **4** | `SYSTEM_CLOCK` | `SYSTEM_CLOCK` | Wall-clock 타임존(UTC↔KST) 자정 경계 및 날짜 스냅샷 결정론 |
| **5** | `SUBPROCESS_EXEC` | `CHILD_PROCESS` | 자식 프로세스(`dot`, `git`, `sed`) 타임아웃 시 가짜 그린 반환, `PATH` 섀도잉, BSD/GNU 옵션 차이 |
| **6** | `MEMORY_BUFFER` | `NATIVE_MEMORY` | C 구조체 패딩(`_pack_=1`), 슬롯 고정(`slots=True`), 불변 매핑(`MappingProxyType`) |
| **7** | `KERNEL_RESOURCE_QUOTA` | `RESOURCE_QUOTA` | `zlib` 압축 해제 폭탄(Zip Bomb) 조용한 절삭(`unconsumed_tail`), OOM, FD 고갈, 링버퍼 드롭 |
| **8** | `IPC_CONCURRENCY` | `CONCURRENCY_LOCK` | 다중 프로세스 동시 원자적 쓰기 시 고정 임시 파일명(`.tmp`) 충돌(TOCTOU), Stale Lock |
| **9** | `DESERIALIZATION_PARSER` | `UNTYPED_PAYLOAD` | YAML 중복 키 무음 덮어쓰기(`_UniqueKeySafeLoader`), 비객체 JSON 루트, 동적 로더 모호성 |
| **10** | `LOCALE_ENCODING` | `TEXT_CODEC` | macOS HFS+/APFS NFD↔NFC 정규화 불일치, `LC_ALL=C` 환경의 `UnicodeEncodeError` |
| **11** | `CRYPTO_ENTROPY` | `CSPRNG_ENTROPY` | SHA-256 무결성 불일치, 서명 주체(`humanSigners`) 위조, 플로팅 브랜치/체크섬 미검증 실행 |

### 2.2 `doctree` 실제 코드에서 발견된 4대 가짜 그린·경계 구멍 및 패치 코드

#### ① [`boundary_errors.py`](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/runtime_env/boundary_errors.py#L22-L120) — 11대 외부 경계 확장 정의
```python
class ExternalBoundary(enum.Enum):
    """Doctree-wide enumeration of the 11 external boundaries."""

    PROCESS_TERMINAL = "PROCESS_TERMINAL"
    NETWORK_API = "NETWORK_API"
    FILESYSTEM = "FILESYSTEM"
    SYSTEM_CLOCK = "SYSTEM_CLOCK"
    SUBPROCESS_EXEC = "SUBPROCESS_EXEC"
    MEMORY_BUFFER = "MEMORY_BUFFER"
    KERNEL_RESOURCE_QUOTA = "KERNEL_RESOURCE_QUOTA"
    IPC_CONCURRENCY = "IPC_CONCURRENCY"
    DESERIALIZATION_PARSER = "DESERIALIZATION_PARSER"
    LOCALE_ENCODING = "LOCALE_ENCODING"
    CRYPTO_ENTROPY = "CRYPTO_ENTROPY"


class BoundaryKind(enum.Enum):
    """Specific operational channel bound to one of the 11 ExternalBoundary values."""

    DRIVE_NETWORK = "DRIVE_NETWORK"
    LOCAL_FS = "LOCAL_FS"
    SQLITE_STORE = "SQLITE_STORE"
    PROCESS_IO = "PROCESS_IO"
    SYSTEM_CLOCK = "SYSTEM_CLOCK"
    CHILD_PROCESS = "CHILD_PROCESS"
    NATIVE_MEMORY = "NATIVE_MEMORY"
    RESOURCE_QUOTA = "RESOURCE_QUOTA"
    CONCURRENCY_LOCK = "CONCURRENCY_LOCK"
    UNTYPED_PAYLOAD = "UNTYPED_PAYLOAD"
    TEXT_CODEC = "TEXT_CODEC"
    CSPRNG_ENTROPY = "CSPRNG_ENTROPY"
```

#### ② [`pdf_page_ingestor.py` (L325-L339)](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/pdf_threat_audit/pdf_page_ingestor.py#L325-L339) — `dot` 타임아웃 가짜 그린 차단 (`SUBPROCESS_EXEC`)
```python
def _validate_dot_block(dot_source: str, *, dot_bin: str = "dot") -> bool:
    """Validate DOT syntax via `dot -Tsvg` if Graphviz is installed, else structural check."""
    stripped = dot_source.strip()
    if not stripped or "{" not in stripped or "}" not in stripped:
        return False
    if stripped.count("{") != stripped.count("}"):
        return False
    try:
        proc = subprocess.run(
            [dot_bin, "-Tsvg"],
            input=stripped.encode("utf-8"),
            capture_output=True,
            timeout=10,
            check=False,
        )
    except FileNotFoundError:
        return True
    except (OSError, subprocess.SubprocessError):
        # TimeoutExpired 등 서브프로세스 실패 시 가짜 그린(True) 반환 금지
        return False
    return proc.returncode == 0
```

#### ③ [`pdf_page_ingestor.py` (L187-L192)](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/pdf_threat_audit/pdf_page_ingestor.py#L187-L192) — `zlib` 압축 폭탄 조용한 절삭 차단 (`KERNEL_RESOURCE_QUOTA`)
```python
    try:
        decomp = zlib.decompressobj()
        out = decomp.decompress(stream_bytes, _MAX_DECOMPRESSED_STREAM_BYTES)
        if decomp.unconsumed_tail:
            # 16MiB 한도를 초과한 스트림이 조용히 잘린 채 정상 반환되는 현상 차단
            return b""
        return out
    except zlib.error:
        return b""
```

#### ④ [`workspace_settings.py` (L110-L124, L166-L184)](file:///Users/coralstay/githubs/freeride/doctree/src/doctree/runtime_env/workspace_settings.py#L110-L184) — 원자적 쓰기 임시 파일 격리(`IPC_CONCURRENCY`) 및 폴백 SVG 가짜 그린 차단(`SUBPROCESS_EXEC`)
```python
def atomic_write_bytes(path: Path, payload: bytes) -> None:
    """Write payload to a process/thread-isolated sibling temp file, fsync, and replace target."""
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp_path = path.parent / f".{path.name}.{os.getpid()}.{threading.get_ident()}.tmp"
        try:
            with tmp_path.open("wb") as handle:
                handle.write(payload)
                handle.flush()
                os.fsync(handle.fileno())
            os.replace(tmp_path, path)
        except BaseException:
            tmp_path.unlink(missing_ok=True)
            raise
    except OSError as exc:
        raise LocalFilesystemBoundaryError(
            f"Atomic file write failed for '{path}': {exc}",
            operation="atomic_write_bytes",
            target=str(path),
            cause=exc,
        ) from exc


def render_dot_to_svg(dot_source: str, output_svg_path: Path) -> bool:
    """Render DOT source to SVG via Graphviz dot, writing fallback SVG and returning False on failure."""
    dot_bin = shutil.which("dot")
    if dot_bin is not None:
        try:
            completed = subprocess.run(
                [dot_bin, "-Tsvg"],
                input=dot_source.encode("utf-8"),
                capture_output=True,
                timeout=15,
                check=False,
            )
            if completed.returncode == 0 and completed.stdout.strip().startswith(b"<"):
                atomic_write_bytes(output_svg_path, completed.stdout)
                return True
        except (OSError, subprocess.SubprocessError):
            pass
    atomic_write_bytes(output_svg_path, _FALLBACK_SVG.encode("utf-8"))
    return False
```

---

## 3. '훅 하강 + 규칙 묶음(Rule Bundle) 선택'을 통한 기동성(Throwaway) 확보

모든 규칙을 훅(코드)으로 내리고 프로젝트·단계별로 <strong>규칙 묶음(Rule Bundle)</strong>을 선택할 수 있게 구성하면, 초기 탐색 시의 날렵한 기동성(Throwaway)과 프로덕션 단계의 엄격한 무결성을 동시에 확보할 수 있다.

| 단계 | 규칙 묶음 이름 | 활성화되는 훅 / 게이트 | 용도 |
| :--- | :--- | :--- | :--- |
| **Bundle 1** | **생존·보안 바닥 묶음**<br>*(Sandbox / Throwaway)* | [`protect_secrets.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/protect_secrets.py), [`block_dangerous_commands.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/block_dangerous_commands.py), [`instructions_audit.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/instructions_audit.py), [`config_guard.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/config_guard.py), [`case_insensitive_guard.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/case_insensitive_guard.py) | 절차 마찰 0. 빠른 프로토타이핑 및 실험 중에도 시크릿 유출·파괴적 명령·프롬프트 인젝션만 바닥에서 차단 |
| **Bundle 2** | **코드·메모리 바이스 묶음**<br>*(Kata / Standalone Lib)* | Bundle 1 + [`protect_tests.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/protect_tests.py), [`pre_push_coverage_check.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/pre_push_coverage_check.py), [`dedup_drift_guard.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/dedup_drift_guard.py) | 백로그 티켓 절차 없이 코드/테스트 100% 커버리지·빈 슬롯 0·가짜 그린 차단만 강제 (`freeride/handcrafted-*` 등) |
| **Bundle 3** | **애자일·SDD 절차 묶음**<br>*(Product Agile)* | Bundle 2 + `🔒 backlog` 훅 전체 ([`require_active_task.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/require_active_task.py), [`require_implementation_plan.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/require_implementation_plan.py), [`require_test_first.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/require_test_first.py), [`require_test_layout.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/require_test_layout.py) 등) | SOAP 계획 → 사람 서명 승인(`humanSigners`) → AC/규칙 단위 TDD 표식 → 100% 커버리지 강제 |
| **Bundle 4** | **팩토리·설계 전파 묶음**<br>*(Software Factory)* | Bundle 3 + [`require_design_propagation.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/require_design_propagation.py) + [`prepare-commit-msg`](file:///Users/coralstay/githubs/coralstay-software-factory/components/coding-agent-git-commit-tool/hooks/prepare-commit-msg) 트레일러 체인 | 상위 설계서(`design/`) 변경의 하위 컴포넌트 전파 및 커밋 트레일러 무결성까지 전수 강제 |

> **번들 다운그레이드 공격(Bundle Downgrade Attack) 차단 필수**
> 규칙 묶음을 설정 파일([`.claude-code-agile-hooks.json`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/.claude-code-agile-hooks.json))에서 선택할 수 있게 만들면, 에이전트가 게이트를 통과하기 위해 설정 파일의 묶음을 `Bundle 3`에서 `Bundle 1`로 낮추는 우회를 시도할 수 있다. 반드시 [`config_guard.py` (L39-L45)](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/config_guard.py#L39-L45)의 `PROTECTED_PATH_PATTERNS`에 `.claude-code-agile-hooks.json`, `.claude-rails.json`, `allowed_signers`를 추가하여 **번들 선택/변경은 오직 사람만 수행**할 수 있도록 잠가야 한다.

---

## 4. 구축 비용 손익분기점과 최종 퍼즐: '리뷰 타겟 축소 & 인지부하 절감 시각화'

### 4.1 시간축 3단 방어와 '기계 vs 사람'의 손익분기점
에이전트가 저지르는 꼼수(`--no-verify`, `skip`, 단언 수정, 복붙 누락)는 결국 인간 개발자가 마감 압박이나 피로 속에서 저지르는 '최소 저항 경로 찾기'와 100% 동일하다. 하지만 이를 완전 무인으로 막겠다고 워킹 트리를 강제로 되돌리는(`git stash`/`checkout`) 상태 머신이나 무거운 뮤테이션 엔진을 짜면 **구축 비용과 부작용이 사람이 직접 보는 비용보다 커진다.**

따라서 **훅은 끝까지 '읽기 전용 검사 + 차단(`exit 2`)'만 수행**하고, 기계와 사람의 역할을 손익분기점에 맞춰 분담한다:

| 구분 | 시점 및 주체 | 담당 영역 |
| :--- | :--- | :--- |
| **① 비가역적 사고 차단 & 조기 방향타** | `PreToolUse` (읽기 전용 훅) | 시크릿 유출([`protect_secrets.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/protect_secrets.py)), 파괴 명령([`block_dangerous_commands.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/block_dangerous_commands.py)), 프롬프트 인젝션([`instructions_audit.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/instructions_audit.py)) 차단 및 계획 승인·AC 순서 확인 |
| **② 누락·범위 침범·커버리지 전수 검사** | `Commit / Push / Done` 게이트 (읽기 전용 `git diff` + 테스트 훅) | **사람이 피곤하면 놓치는 기계적 검수 전담**: 100% 줄/분기 커버리지 빈틈, 복붙 함수 드리프트([`dedup_drift_guard.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/dedup_drift_guard.py)), 보호 파일 및 기존 테스트 `assert` 훼손 여부(`git diff HEAD -- tests/`) 차단 |
| **③ 엔지니어링 트레이드오프 결단 & 최종 검증** | **사람 (아키텍처·상황 판단 & Push 전 리뷰)** | **"의도만 던지면 끝"이 절대 아님**: 상황에 따라 `kprobe`/`uprobe`를 쓸지 `tracepoint`/`XDP`를 쓸지, 커널/하드웨어 제약(`ip_rcv`의 미초기화 헤더, `uretprobe` 트램펄린 오염, 인라인 심볼 등)을 어떻게 돌파할지 결정하는 **원천 엔지니어링 실력과 도메인 판단** |

### 4.2 사람의 실수를 막는 마지막 퍼즐: "어떤 코드를 리뷰할까?"를 좁혀주는 시각화 도구

사람에게 마지막 리뷰를 맡길 때 발생하는 유일한 문제는 **원시 `git diff` 수백 줄을 그대로 읽으면 인지부하(Cognitive Load)가 폭발해 사람도 눈이 미끄러져 실수한다**는 점이다.

워크스페이스 전반에 걸어둔 엄격한 구조 규약들은 결국 **시각화 도구가 "사람이 꼭 봐야 할 코드"만 정확히 도려내어 보여주기 위한 밑바탕**으로 하나로 맞물린다:

```mermaid
flowchart LR
    subgraph RULES["사전에 강제된 구조적 불변식"]
        P7["원칙 P7 (02-원칙.md)<br/>태스크 = 1 파일<br/>AC = 1 함수 = 1 커밋"]
        LAYOUT["테스트 레이아웃 (require_test_layout.py)<br/>① == AC/DoD == (<ID>#n, <ID>#Bk)<br/>② == Coverage == (단순 커버리지용)"]
        AST["정적 분석 (CodeGraphAnalyzer)<br/>Git 이력 갱신 시 AST 호출 그래프 추출"]
    end

    subgraph VIZ["시각화 대시보드 (Javalin + Vis.js / Graphviz)"]
        FOLD["기계가 검증 끝낸 영역 자동 접기(Fold)<br/>- == Coverage == 섹션 테스트<br/>- 보일러플레이트 / 포맷팅"]
        FOCUS["사람이 리뷰할 타겟만 1:1:1 매핑 하이라이트<br/>[AC #n 문장] ⟷ [<ID>#n 테스트 assert] ⟷ [변경된 함수 1개 노드]"]
    end

    RULES --> VIZ
    VIZ --> HUMAN["👤 개발자 리뷰<br/>인지부하 최소화 · 5초 내 의미 검증"]
```

1. **[`1-제안서/02-원칙.md` (P7, L13)](file:///Users/coralstay/githubs/coralstay-software-factory/design/1-제안서/02-원칙.md#L13) — `태스크 = 파일, AC = 함수, 커밋 = 함수` 고정**:
   - 여러 파일에 변경이 흩어지지 않고 AC 하나가 정확히 함수 하나·커밋 하나에 대응하므로, 리뷰어는 파일 전체가 아니라 **해당 AC에 묶인 단일 함수 노드**만 보면 된다.
2. **[`require_test_layout.py`](file:///Users/coralstay/githubs/coralstay-software-factory/components/claude-code-agile-hooks/hooks/require_test_layout.py) — `== AC/DoD ==`와 `== Coverage ==` 섹션 분리**:
   - `== Coverage ==` 아래의 테스트들은 100% 줄·분기 커버리지를 채우기 위한 방어막이므로 기계(`pytest-cov`)가 통과시켰다면 사람이 일일이 읽을 필요가 없다(시각화 도구에서 기본 접기 처리).
   - 사람은 오직 **`== AC/DoD ==` 섹션 안의 `<ID>#<n>`, `<ID>#B<k>` 표식이 붙은 `assert` 몇 줄**만 집중해서 보면 된다.
3. **[`3-아키텍처-설계서/01-시스템-구성.md` (계층 3·4, L37-L38)](file:///Users/coralstay/githubs/coralstay-software-factory/design/3-아키텍처-설계서/01-시스템-구성.md#L37-L38) — `CodeGraphAnalyzer` + 웹 대시보드(`Vis.js`)**:
   - 텍스트 diff만으로는 파악하기 힘든 호출 영향 범위를 AST 정적 분석 기반 콜 그래프(`http://localhost:8080/dashboard?task=<id>`)로 시각화하여, **이번 커밋이 건드린 함수 노드와 거기에 직결된 `[AC 문장 ↔ 테스트 단언 ↔ 호출 경계]`만 시각적으로 포커싱**해 줌으로써 리뷰어의 인지부하와 실수 확률을 최소로 낮춘다.
