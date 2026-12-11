# ---
# title: stack-renderer
# description: StackReport를 TECH_STACK_CATALOG.md(AUTO 블록)·JSON·CycloneDX 1.6 SBOM으로 렌더링하는 어댑터
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] L1(기계 수집)·L2(선택 이유·트레이드오프 카드)·L3(공식문서·GitHub·최신버전) 조인 결과를
#   사람용 마크다운 카탈로그, 에이전트용 JSON, 국제 표준 CycloneDX 1.6 SBOM 3종으로 일관 출력한다.
# [동작] 입력: StackReport → 처리: 카테고리별 그룹화·링크/파이프 이스케이프·키 정렬 직렬화 → 출력: UTF-8 문자열.
# [확인] tests/test_stack.py 마크다운 표 열 일관성·CycloneDX 1.6 필드·JSON 라운드트립 테스트로 확인.
# [한계] 마크다운 요약 셀은 가독성을 위해 각 카드의 첫 핵심 문장만 발췌하며 전체 맥락은 카드 링크로 연결한다.
"""Deterministic Markdown, JSON, and CycloneDX 1.6 SBOM renderers for StackReport."""

from __future__ import annotations

import json

from stack.domain import STACK_CATEGORIES, StackEntry, StackReport

_CATEGORY_LABELS: dict[str, str] = {
    "runtime": "런타임 · 언어 실행기 (`runtime`)",
    "language": "언어 (`language`)",
    "framework": "프레임워크 (`framework`)",
    "library": "라이브러리 (`library`)",
    "cli": "CLI · 개발 도구 (`cli`)",
    "infra": "인프라 · IaC (`infra`)",
    "container": "컨테이너 이미지 (`container`)",
    "ci-tool": "CI/CD · 정적 분석 · 품질 도구 (`ci-tool`)",
}


def _esc(text: object) -> str:
    return str(text).replace("\r\n", " ").replace("\n", " ").replace("\r", " ").replace("|", "\\|").strip()


def _safe_truncate(text: str, limit: int = 130) -> str:
    """Truncate text cleanly without leaving unclosed inline backtick spans."""
    cleaned = _esc(text)
    if len(cleaned) <= limit:
        return cleaned
    cut = cleaned[: limit - 1].rsplit(" ", 1)[0] or cleaned[: limit - 1]
    if cut.count("`") % 2 == 1:
        cut = cut.rsplit("`", 1)[0].rstrip(" ·,/(")
    return cut.rstrip(" ·,/(") + "…"


def _format_links(entry: StackEntry) -> str:
    parts: list[str] = []
    if entry.rationale_path:
        parts.append(f"[카드](./{entry.rationale_path})")
    if entry.docs_url:
        parts.append(f"[공식문서]({entry.docs_url})")
    if entry.github_url:
        parts.append(f"[GitHub]({entry.github_url})")
    return " · ".join(parts) if parts else "—"


def _format_repos(repos: tuple[str, ...], limit: int = 4) -> str:
    if len(repos) <= limit:
        return ", ".join(f"`{_esc(r)}`" for r in repos)
    head = ", ".join(f"`{_esc(r)}`" for r in repos[:limit])
    return f"{head} 외 `{len(repos) - limit}`"


class MarkdownCatalogRenderer:
    """Render StackReport into the `AUTO:TECH_STACK_INDEX` Markdown block."""

    def render(self, report: StackReport) -> str:
        """Render deterministic grouped Markdown tables with rationale, docs, and GitHub links."""
        lines: list[str] = []
        garden_entries = [e for e in report.entries if "github-gardenning" in e.repos]
        lines.append(
            f"> **자동 수집 기술 스택 스냅샷 (`{_esc(report.generated_at)}`)** — "
            f"스캔 `{len(report.repos_scanned)}개` 저장소 (`github-gardenning` 포함) · "
            f"매니페스트 `{report.manifests_parsed}건` · "
            f"고유 컴포넌트 **`{report.total_entries}종`** "
            f"(큐레이션 완료 `{report.curated_count}` · 미작성 `{report.uncurated_count}` · "
            f"버전 편차 `{report.drift_count}`)"
        )
        lines.append("")
        lines.append("### `github-gardenning` 자체 사용 런타임 · 도구 요약")
        lines.append("")
        lines.append("| 구분 | 이름 | 고정/선언 버전 | 최신(캐시) | 레이더 | 링크 |")
        lines.append("| :---: | :--- | :--- | :---: | :---: | :--- |")
        if garden_entries:
            for e in garden_entries:
                ver_str = ", ".join(f"`{_esc(v)}`" for v in e.versions[:3]) or "—"
                latest_str = f"`{_esc(e.latest_version)}`" if e.latest_version else "—"
                ring_str = f"`{_esc(e.radar_ring)}`" if e.radar_ring else "`uncurated`"
                lines.append(
                    f"| `{_esc(e.category)}` | **{_esc(e.name)}** | {ver_str} | {latest_str} | "
                    f"{ring_str} | {_format_links(e)} |"
                )
        else:
            lines.append("| — | *(감지된 항목 없음)* | — | — | — | — |")

        lines.append("")
        lines.append("### 큐레이션 완료 컴포넌트 (`catalog/tech-stack/*.md` · 선택 이유 · 트레이드오프)")
        lines.append("")
        curated = [e for e in report.entries if e.curated]
        lines.append("| 레이더 | 이름 | 버전 (최신) | 사용 저장소 | 선택 이유 · 트레이드오프 요약 | 링크 |")
        lines.append("| :---: | :--- | :--- | :--- | :--- | :--- |")
        if curated:
            for e in curated:
                ver_s = ", ".join(f"`{_esc(v)}`" for v in e.versions[:2])
                if e.latest_version:
                    ver_s = f"{ver_s} *(최신 `{_esc(e.latest_version)}`)*"
                drift_mark = " ⚠️" if e.version_drift else ""
                note_parts = [p for p in (e.summary_why, e.summary_tradeoffs) if p]
                note = _safe_truncate(" / ".join(note_parts), 130) if note_parts else "—"
                lines.append(
                    f"| `{_esc(e.radar_ring)}` | **{_esc(e.name)}**{drift_mark} | {ver_s} | "
                    f"{_format_repos(e.repos)} | {note} | {_format_links(e)} |"
                )
        else:
            lines.append("| — | *(아직 작성된 카드 없음 — `garden new tech-stack <slug>`)* | — | — | — | — |")

        for cat in STACK_CATEGORIES:
            cat_entries = [e for e in report.entries if e.category == cat]
            if not cat_entries:
                continue
            lines.append("")
            lines.append(f"### {_CATEGORY_LABELS.get(cat, cat)} (`{len(cat_entries)}종`)")
            lines.append("")
            lines.append("| PURL (정규화 키) | 이름 | 버전 | 사용 저장소 | 상태 | 링크 |")
            lines.append("| :--- | :--- | :--- | :--- | :---: | :--- |")
            for e in cat_entries:
                ver_s = ", ".join(f"`{_esc(v)}`" for v in e.versions[:3])
                if len(e.versions) > 3:
                    ver_s += f" 외 `{len(e.versions) - 3}`"
                state = f"`{_esc(e.radar_ring)}`" if e.curated else "`uncurated`"
                if e.version_drift:
                    state += " · `drift`"
                lines.append(
                    f"| `{_esc(e.canonical_id)}` | {_esc(e.name)} | {ver_s} | "
                    f"{_format_repos(e.repos)} | {state} | {_format_links(e)} |"
                )

        return "\n".join(lines)


class JsonStackRenderer:
    """Render StackReport as canonical key-sorted JSON."""

    def render(self, report: StackReport) -> str:
        """Return pretty canonical JSON string."""
        return json.dumps(report.to_dict(), ensure_ascii=False, indent=2, sort_keys=True) + "\n"


class CycloneDxRenderer:
    """Render StackReport as standard CycloneDX 1.6 JSON SBOM."""

    def render(self, report: StackReport) -> str:
        """Return pretty canonical CycloneDX 1.6 JSON string."""
        return json.dumps(report.to_cyclonedx_dict(), ensure_ascii=False, indent=2, sort_keys=True) + "\n"
