# ---
# title: garden-badges
# description: 실측 기반으로 badges/repos.svg·badges/archive.svg를 렌더링하는 순수 SVG 생성기
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] badges/repos.svg·archive.svg가 수동 정적 파일이면 저장소·CLI·프롬프트 수 변동 시 어긋난다.
# [동작] 입력: GardenCatalog + WorkspaceSnapshot → 처리: XML 정화·이스케이프·결정론적 폭 계산으로
#   SVG 생성(수동 배지 runtime.svg·languages.svg는 미수정) → 출력: {rel_path: svg_text}.
# [확인] tests/test_garden.py·test_properties.py XML 파싱·폭 단조성·badges.drift 게이트로 확인.
# [한계] 문자 폭은 고정 휴리스틱으로 계산하며, 수동 디자인 배지(runtime·languages)는 자동 제외한다.
"""Deterministic, dependency-free SVG badge renderer for github-gardenning."""

from __future__ import annotations

import re
from xml.sax.saxutils import escape as xml_escape

from garden.catalog.models import GardenCatalog
from metrics.models import WorkspaceSnapshot

_HEX_COLOR_RE = re.compile(r"^#[0-9a-fA-F]{6}$")
_XML_ILLEGAL_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]")
_FONT_FAMILY = (
    "-apple-system,BlinkMacSystemFont,'Segoe UI','Apple SD Gothic Neo','Noto Sans KR',sans-serif"
)

AUTO_MANAGED_BADGES: tuple[str, ...] = (
    "badges/repos.svg",
    "badges/archive.svg",
)


def _sanitize_xml_text(text: str) -> str:
    """Strip XML 1.0 illegal control characters so generated SVG is always well-formed."""
    return _XML_ILLEGAL_RE.sub("", text)


def estimate_badge_segment_width(text: str) -> int:
    """Estimate deterministic pixel width for a badge label/value segment."""
    clean = _sanitize_xml_text(text)
    units = 0.0
    for ch in clean:
        if ord(ch) > 0x7F:
            units += 11.2
        elif ch in " ilI1.,:;!'|":
            units += 4.2
        elif ch in "MW@#%&":
            units += 8.5
        else:
            units += 6.8
    return max(44, round(units) + 18)


def render_badge_svg(label: str, value: str, color: str = "#0969da") -> str:
    """Render a clean, XML-valid, deterministic flat SVG badge matching existing badges/*.svg."""
    clean_label = _sanitize_xml_text(label)
    clean_value = _sanitize_xml_text(value)
    safe_color = color if _HEX_COLOR_RE.match(color) else "#0969da"
    left_w = estimate_badge_segment_width(clean_label)
    right_w = estimate_badge_segment_width(clean_value)
    total_w = left_w + right_w
    left_cx = left_w / 2.0
    right_cx = left_w + (right_w / 2.0)

    aria = xml_escape(f"{clean_label}: {clean_value}", {'"': "&quot;"})
    title = xml_escape(f"{clean_label}: {clean_value}")
    esc_label = xml_escape(clean_label)
    esc_value = xml_escape(clean_value)

    lines = [
        (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{total_w}" height="22" '
            f'role="img" aria-label="{aria}">'
        ),
        f"  <title>{title}</title>",
        '  <clipPath id="r">',
        f'    <rect width="{total_w}" height="22" rx="4" fill="#fff"/>',
        "  </clipPath>",
        '  <g clip-path="url(#r)">',
        f'    <rect width="{left_w}" height="22" fill="#24292f"/>',
        f'    <rect x="{left_w}" width="{right_w}" height="22" fill="{safe_color}"/>',
        "  </g>",
        (
            f'  <g fill="#ffffff" text-anchor="middle" font-family="{_FONT_FAMILY}" '
            'font-size="11" font-weight="600">'
        ),
        f'    <text x="{left_cx:.1f}" y="15">{esc_label}</text>',
        f'    <text x="{right_cx:.1f}" y="15">{esc_value}</text>',
        "  </g>",
        "</svg>",
    ]
    return "\n".join(lines) + "\n"


def build_managed_badges(catalog: GardenCatalog, snapshot: WorkspaceSnapshot) -> dict[str, str]:
    """Build deterministic SVG payloads for live-backed managed badges only."""
    badges: dict[str, str] = {}
    if catalog.workspace_status == "live":
        badges["badges/repos.svg"] = render_badge_svg(
            label="저장소",
            value=f"{catalog.repos_total} Repos · {catalog.bin_symlink_count} CLI",
            color="#0969da",
        )
    cd = snapshot.central_docs
    if cd is not None and cd.status in ("live", "warn"):
        badges["badges/archive.svg"] = render_badge_svg(
            label="추적 기록",
            value=f"{cd.extracted_prompt_count:,} Prompts · {cd.clean_files:,} Docs",
            color="#6e56cf",
        )
    return badges
