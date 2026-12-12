# ---
# title: garden-markdown-scaffold
# description: 10종 마크다운 스키마의 8개 생성 가능 유형(garden new) 표준 템플릿 생성기
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] 247줄 단일 분기 함수(scaffold_markdown_document)를 문서 유형별 소형 빌더로 분리해
#   새 유형 추가·문구 수정 시 가독성과 유지보수성을 높인다.
# [동작] 입력: doc_type·slug·메타데이터 옵션 → 처리: 슬러그/날짜/우선순위 검증 후 유형별 빌더 호출 →
#   출력: (상대 경로, YAML 프론트매터+필수 H2 마크다운 본문).
# [확인] tests/test_markdown_schema.py·test_properties.py 생성↔검증 라운드트립 테스트로 확인.
# [한계] 디스크에 직접 파일을 쓰지 않고 문자열 쌍만 반환하며, 파일 생성은 garden/cli.py가 담당한다.
"""Deterministic document scaffolder for all creatable 10-type Markdown schema documents."""

from __future__ import annotations

import datetime
import pathlib
import re

_TODO_CARD_RE = re.compile(r"^todo/(\d{3})-([a-z0-9][a-z0-9-]*)\.md$")
_ISO_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
_SLUG_CLEAN_RE = re.compile(r"[^a-z0-9-]+")

CREATABLE_DOC_TYPES: tuple[str, ...] = (
    "decision",
    "note",
    "prompt",
    "retrospective",
    "runbook",
    "todo",
    "reference",
    "tech-stack",
)

TODO_PRIORITIES: frozenset[str] = frozenset({"high", "medium", "low"})
TECH_STACK_RADAR_RINGS: frozenset[str] = frozenset({"adopt", "trial", "assess", "hold"})
TECH_STACK_CATEGORIES: frozenset[str] = frozenset(
    {"runtime", "language", "framework", "library", "cli", "infra", "container", "ci-tool"}
)


def normalize_slug(raw: str) -> str:
    """Normalize a user-supplied document slug to lowercase kebab-case."""
    cleaned = _SLUG_CLEAN_RE.sub("-", raw.strip().lower()).strip("-")
    cleaned = re.sub(r"-{2,}", "-", cleaned)
    if not cleaned:
        raise ValueError(f"slug cannot be empty after normalization: {raw!r}")
    return cleaned


def validate_iso_date(raw: str) -> bool:
    """Return True if raw is a valid calendar YYYY-MM-DD date string."""
    if not _ISO_DATE_RE.match(raw):
        return False
    try:
        datetime.date.fromisoformat(raw)
        return True
    except ValueError:
        return False


def next_todo_number(garden_dir: pathlib.Path) -> int:
    """Compute next sequential 1-based todo card number from existing todo/NNN-*.md files."""
    todo_dir = garden_dir / "todo"
    max_num = 0
    if todo_dir.is_dir():
        for p in todo_dir.iterdir():
            if not p.is_file() or p.name.lower().endswith(".bak"):
                continue
            m = _TODO_CARD_RE.match(f"todo/{p.name}")
            if m:
                max_num = max(max_num, int(m.group(1)))
    return max_num + 1


def _scaffold_decision(norm_slug: str, date_str: str, title: str, repos: tuple[str, ...]) -> tuple[str, str]:
    stem = norm_slug if norm_slug.endswith("-decision") else f"{norm_slug}-decision"
    repos_yaml = "[" + ", ".join(repos) + "]"
    content = (
        "---\n"
        "doc_type: decision\n"
        f"title: {title}\n"
        "status: proposed\n"
        f"created_date: '{date_str}'\n"
        f"updated_date: '{date_str}'\n"
        f"target_repos: {repos_yaml}\n"
        "---\n\n"
        f"# {title}\n\n"
        f"- **작성일**: `{date_str}` · **상태**: `proposed` · **대상**: `{', '.join(repos)}`\n\n"
        "## 1. 왜 필요한가 (Why · 문제와 배경)\n\n"
        "- 해결하려는 실제 문제와 기존 방식의 한계를 기록합니다.\n\n"
        "## 2. 어떻게 동작하는가 (How · 원리와 입출력)\n\n"
        "- 입력(`In`) -> 처리(`Process`) -> 출력(`Out`) 구조와 후보 비교를 기록합니다.\n\n"
        "## 3. 무엇으로 확인하는가 (Verify · 판정 기준)\n\n"
        "- 통과 판정 명령과 정량 지표를 기록합니다.\n\n"
        "## 4. 어디까지이고 대가·한계는 무엇인가 (Limit & Trade-off)\n\n"
        "- 의도적 비목표(Non-Goal)와 감수하는 복잡도·한계를 기록합니다.\n"
    )
    return f"{date_str}-{stem}.md", content


def _scaffold_note(norm_slug: str, date_str: str, title: str, repos: tuple[str, ...]) -> tuple[str, str]:
    for reserved in ("-decision", "-retrospective", "-prompt"):
        if norm_slug.endswith(reserved):
            raise ValueError(f"`note` slug cannot end with `{reserved}`; use the dedicated doc_type instead")
    repos_yaml = "[" + ", ".join(repos) + "]"
    content = (
        "---\n"
        "doc_type: note\n"
        f"title: {title}\n"
        "status: draft\n"
        f"created_date: '{date_str}'\n"
        f"updated_date: '{date_str}'\n"
        f"target_repos: {repos_yaml}\n"
        "---\n\n"
        f"# {title}\n\n"
        f"- **작성일**: `{date_str}` · **대상**: `{', '.join(repos)}`\n\n"
        "## 1. 배경 및 목적 (Context)\n\n"
        "- 탐구 주제와 질문을 기록합니다.\n\n"
        "## 2. 조사 근거 및 관측 (Evidence)\n\n"
        "- 참조 파일·CLI 출력·문헌 근거를 기록합니다.\n\n"
        "## 3. 분석 및 결론 (Analysis & Conclusion)\n\n"
        "- 핵심 통찰과 후속 과제를 정리합니다.\n"
    )
    return f"{date_str}-{norm_slug}.md", content


def _scaffold_prompt(norm_slug: str, date_str: str, title: str, repos: tuple[str, ...]) -> tuple[str, str]:
    stem = norm_slug if norm_slug.endswith("-prompt") else f"{norm_slug}-prompt"
    repos_yaml = "[" + ", ".join(repos) + "]"
    content = (
        "---\n"
        "doc_type: prompt\n"
        f"title: {title}\n"
        "status: draft\n"
        f"created_date: '{date_str}'\n"
        f"updated_date: '{date_str}'\n"
        f"target_repos: {repos_yaml}\n"
        "---\n\n"
        f"# {title}\n\n"
        "## 1. 목적 및 역할 (Role & Purpose)\n\n"
        "- 이 프롬프트가 수행하는 역할과 달성 목표를 명시합니다.\n\n"
        "## 2. 입력 변수 (Input)\n\n"
        "- 호출 시 주입하는 컨텍스트와 파라미터를 명시합니다.\n\n"
        "## 3. 제약 및 금지 규칙 (Constraints)\n\n"
        "- 절대 위반해서는 안 되는 경계·금지 사항을 명시합니다.\n\n"
        "## 4. 기대 출력 형식 (Output)\n\n"
        "- 반환 형식(JSON/Markdown/diff)과 필수 필드를 명시합니다.\n\n"
        "## 5. 검증 예시 (Examples & Verify)\n\n"
        "```text\n"
        "입력 예시 -> 기대 출력 요약\n"
        "```\n"
    )
    return f"{date_str}-{stem}.md", content


def _scaffold_retrospective(norm_slug: str, date_str: str, title: str, repos: tuple[str, ...]) -> tuple[str, str]:
    stem = norm_slug if norm_slug.endswith("-retrospective") else f"{norm_slug}-retrospective"
    repos_yaml = "[" + ", ".join(repos) + "]"
    content = (
        "---\n"
        "doc_type: retrospective\n"
        f"title: {title}\n"
        "status: draft\n"
        f"created_date: '{date_str}'\n"
        f"updated_date: '{date_str}'\n"
        f"target_repos: {repos_yaml}\n"
        "---\n\n"
        f"# {title}\n\n"
        "## 1. 사실 타임라인 (Timeline & Facts)\n\n"
        "- 커밋·실측·장애 발생 경과를 사실 위주로 기록합니다.\n\n"
        "## 2. 잘된 점 (Keep)\n\n"
        "- 유지·확장할 효과적인 관행을 기록합니다.\n\n"
        "## 3. 문제 및 근본 원인 (Problem & RCA)\n\n"
        "- 증상(Failure)과 근본 결함(Fault)을 분리해 기록합니다.\n\n"
        "## 4. 재발 방지 액션 및 게이트 (Try & Action)\n\n"
        "- 말로 남기는 규칙 대신 결정론적 검사·테스트로 고정할 조치를 기록합니다.\n"
    )
    return f"{date_str}-{stem}.md", content


def _scaffold_runbook(norm_slug: str, date_str: str, title: str, owner: str) -> tuple[str, str]:
    content = (
        "---\n"
        "doc_type: runbook\n"
        f"title: {title}\n"
        "status: active\n"
        f"created_date: '{date_str}'\n"
        f"updated_date: '{date_str}'\n"
        f"owner: {owner}\n"
        "---\n\n"
        f"# {title}\n\n"
        "## 1. 사전 조건 (Prerequisites)\n\n"
        "- 실행 전 필요한 도구·권한·상태 확인 명령을 명시합니다.\n\n"
        "## 2. 단계별 실행 절차 (Procedure)\n\n"
        "```sh\n"
        "garden verify --check-only --with-linters\n"
        "```\n\n"
        "## 3. 성공 판정 기준 (Verify)\n\n"
        "- 기대 종료 코드(`exit 0`)와 검증 출력을 명시합니다.\n\n"
        "## 4. 장애 대응 및 롤백 (Triage & Rollback)\n\n"
        "- 실패 유형별 즉시 복구 절차와 롤백 명령을 명시합니다.\n"
    )
    return f"runbooks/{norm_slug}.md", content


def _scaffold_todo(
    norm_slug: str,
    date_str: str,
    title: str,
    repos: tuple[str, ...],
    owner: str,
    priority: str,
    garden_dir: pathlib.Path | None,
) -> tuple[str, str]:
    seq = next_todo_number(garden_dir) if garden_dir is not None else 1
    todo_id = f"TODO-{seq:03d}"
    primary_repo = repos[0]
    content = (
        "---\n"
        "doc_type: todo\n"
        f"id: {todo_id}\n"
        f"title: {title}\n"
        "status: open\n"
        f"priority: {priority}\n"
        f"owner: {owner}\n"
        f"target_repo: {primary_repo}\n"
        f"created_date: '{date_str}'\n"
        f"updated_date: '{date_str}'\n"
        "---\n\n"
        f"# {todo_id}. {title}\n\n"
        f"- **상태**: `open` · **우선순위**: `{priority}` · **담당**: `{owner}` · **대상**: `{primary_repo}`\n\n"
        "## 1. 왜 필요한가 (`Why`)\n\n"
        "- 이 후속 과제가 해결하려는 문제와 배경을 기록합니다.\n\n"
        "## 2. 어떻게 동작하는가 (`How`)\n\n"
        "- 구현 방법과 입출력 계약을 기록합니다.\n\n"
        "## 3. 무엇으로 확인하는가 (`Verify`)\n\n"
        "- 완료 판정 테스트와 검증 명령을 기록합니다.\n\n"
        "## 4. 경계 및 한계 (`Limit`)\n\n"
        "- 의도적 비목표와 감수하는 한계를 기록합니다.\n"
    )
    return f"todo/{seq:03d}-{norm_slug}.md", content


def _scaffold_tech_stack(
    norm_slug: str,
    date_str: str,
    title: str,
    purls: tuple[str, ...],
    category: str,
    radar_ring: str,
    docs_url: str,
    github_url: str,
) -> tuple[str, str]:
    if category not in TECH_STACK_CATEGORIES:
        allowed_cats = ", ".join(sorted(TECH_STACK_CATEGORIES))
        raise ValueError(f"invalid category `{category}` (allowed: {allowed_cats})")
    if radar_ring not in TECH_STACK_RADAR_RINGS:
        raise ValueError(f"invalid radar_ring `{radar_ring}` (allowed: adopt, trial, assess, hold)")
    eff_purls = purls or (f"pkg:pypi/{norm_slug}",)
    purls_yaml = "[" + ", ".join(eff_purls) + "]"
    gh_line = f"github_url: {github_url}\n" if github_url else ""
    links_md = f"[공식 문서]({docs_url})" + (f" · [GitHub 원본]({github_url})" if github_url else "")
    content = (
        "---\n"
        "doc_type: tech-stack\n"
        f"purls: {purls_yaml}\n"
        f"name: {title}\n"
        f"title: {title}\n"
        f"category: {category}\n"
        f"radar_ring: {radar_ring}\n"
        "status: active\n"
        f"docs_url: {docs_url}\n"
        f"{gh_line}"
        f"created_date: '{date_str}'\n"
        f"updated_date: '{date_str}'\n"
        "---\n\n"
        f"# {title}\n\n"
        f"- **카테고리**: `{category}` · **레이더**: `{radar_ring}` · **공식 링크**: {links_md}\n\n"
        "## 1. 핵심 기능 및 특징 (Features)\n\n"
        "- 이 런타임/라이브러리가 제공하는 핵심 기능과 기술적 특징을 요약합니다.\n\n"
        "## 2. 선택 이유 및 대안 비교 (Why)\n\n"
        "- 어떤 대안과 비교했고 왜 이 도구를 채택했는지 기록합니다.\n\n"
        "## 3. 트레이드오프 및 한계 (Trade-offs & Limits)\n\n"
        "- 도입으로 감수하는 제약·복잡도·한계를 명시합니다.\n\n"
        "## 4. 업데이트 · 버전 정책 (Update Policy)\n\n"
        "- 버전 고정 위치(`.tool-versions` / `pyproject.toml` / `Dependabot`)와 갱신 주기를 기록합니다.\n"
    )
    return f"catalog/tech-stack/{norm_slug}.md", content


def _scaffold_reference(norm_slug: str, date_str: str, title: str) -> tuple[str, str]:
    ref_file = norm_slug.upper().replace("-", "_") + ".md"
    content = (
        "---\n"
        "doc_type: reference\n"
        f"title: {title}\n"
        "status: active\n"
        f"created_date: '{date_str}'\n"
        f"updated_date: '{date_str}'\n"
        "---\n\n"
        f"# {title}\n\n"
        "## 1. 원문 격리 원칙 및 적용 기준\n\n"
        "- 유료 원서·PDF 원문은 `.gitignore`로 격리하고, 이 기준서에 검증된 식별자와 적용 규칙만 기록합니다.\n\n"
        "## 2. 검증된 출처 색인\n\n"
        "| ID | 출처 · 제목 | 식별자 (`ISBN` / `DOI` / `arXiv` / `PEP`) | 적용 규칙 |\n"
        "| :---: | :--- | :--- | :--- |\n"
        "| `REF-01` | 출처 제목 | 식별자 기입 | 적용 규칙 요약 |\n"
    )
    return f"ref/{ref_file}", content


def scaffold_markdown_document(
    doc_type: str,
    slug: str,
    *,
    title: str | None = None,
    target_repos: tuple[str, ...] = ("github-gardenning",),
    owner: str = "antigravity",
    priority: str = "medium",
    created_date: str | None = None,
    garden_dir: pathlib.Path | None = None,
    purls: tuple[str, ...] = (),
    category: str = "library",
    radar_ring: str = "adopt",
    docs_url: str = "https://example.org/docs",
    github_url: str = "",
) -> tuple[str, str]:
    """Generate a schema-compliant `(rel_path, content)` pair for `garden new <type> <slug>`."""
    if doc_type not in CREATABLE_DOC_TYPES:
        allowed = ", ".join(CREATABLE_DOC_TYPES)
        raise ValueError(f"unsupported doc_type `{doc_type}` (allowed: {allowed})")

    norm_slug = normalize_slug(slug)
    date_str = created_date or datetime.date.today().isoformat()
    if not validate_iso_date(date_str):
        raise ValueError(f"invalid date `{date_str}` (expected YYYY-MM-DD)")
    if priority not in TODO_PRIORITIES:
        raise ValueError(f"invalid priority `{priority}` (allowed: high, medium, low)")

    eff_title = (title or norm_slug.replace("-", " ").title()).strip()
    repos = tuple(r.strip() for r in target_repos if r.strip()) or ("github-gardenning",)

    dated_builders = {
        "decision": _scaffold_decision,
        "note": _scaffold_note,
        "prompt": _scaffold_prompt,
        "retrospective": _scaffold_retrospective,
    }
    if doc_type in dated_builders:
        return dated_builders[doc_type](norm_slug, date_str, eff_title, repos)
    if doc_type == "runbook":
        return _scaffold_runbook(norm_slug, date_str, eff_title, owner)
    if doc_type == "todo":
        return _scaffold_todo(norm_slug, date_str, eff_title, repos, owner, priority, garden_dir)
    if doc_type == "tech-stack":
        return _scaffold_tech_stack(
            norm_slug, date_str, eff_title, purls, category, radar_ring, docs_url, github_url
        )
    return _scaffold_reference(norm_slug, date_str, eff_title)
