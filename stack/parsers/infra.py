# ---
# title: stack-parsers-infra
# description: Container(Dockerfile/Compose)·Terraform·GitHub Actions 워크플로 정적 파서
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] 컨테이너 이미지, Terraform 프로바이더, GitHub Actions 및 CI 도구 설치 선언을
#   외부 YAML/HCL 파서 없이 stdlib만으로 결정론적 추출한다.
# [동작] 입력: RawManifestFile → 처리: Dockerfile/Compose·TF·Actions uses/pip 스니펫 파싱 →
#   출력: tuple[DependencyFact, ...].
# [확인] tests/test_stack.py 인프라 파서 및 난독화 워크플로 회귀 테스트로 확인.
# [한계] 동적 환경변수 이미지 태그(${TAG})나 실행 시점 조건부 설치 스크립트는 정적 분석 제외.
"""Container (Dockerfile/Compose), Terraform, and GitHub Actions workflow parsers."""

from __future__ import annotations

import re
import shlex
from collections.abc import Sequence

from stack.domain import DependencyFact, RawManifestFile
from stack.parsers.common import PEP508_RE, filename, norm_pypi

_DOCKER_FROM_RE = re.compile(
    r"^\s*FROM\s+(?:--platform=\S+\s+)?([^\s]+)(?:\s+AS\s+([^\s]+))?",
    re.IGNORECASE,
)
_COMPOSE_IMAGE_RE = re.compile(r"^\s*image:\s*[\"']?([^\"'\s#]+)[\"']?")
_TF_REQ_VER_RE = re.compile(r'required_version\s*=\s*"([^"]+)"')
_TF_PROVIDER_BLOCK_RE = re.compile(
    r'([A-Za-z0-9_-]+)\s*=\s*\{[^}]*?source\s*=\s*"([^"]+)"'
    r'[^}]*?(?:version\s*=\s*"([^"]+)")?[^}]*\}',
    re.DOTALL,
)
_GHA_USES_RE = re.compile(
    r"""(?:^|\{|,)\s*-?\s*["']?uses["']?\s*:\s*["']?"""
    r"""([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)(?:/[^\s@,"'}]+)?"""
    r"""@([^\s#,"'}]+)["']?(?:\s*#\s*(\S+))?"""
)
_GHA_PIP_INSTALL_RE = re.compile(
    r"\b(?:pip3?(?:\.\d+)?(?:\s+-[^\s]+)*\s+install|"
    r"uv\s+pip\s+install|uv\s+tool\s+(?:install|run)|"
    r"uvx|pipx\s+(?:install|run))\b[^\n]*"
)
_GHA_SHELL_STOP: frozenset[str] = frozenset({"&&", "||", ";", "|"})
_GHA_TOOL_PREFIX: frozenset[str] = frozenset(
    {"pip", "pip3", "uv", "uvx", "pipx", "tool", "install", "run"}
)
_GHA_OPT_WITH_ARG: frozenset[str] = frozenset(
    {
        "-r",
        "-c",
        "-t",
        "-e",
        "-i",
        "-f",
        "--requirement",
        "--constraint",
        "--target",
        "--index-url",
        "--extra-index-url",
        "--python",
        "--from",
    }
)
_CONTAINER_FILES: frozenset[str] = frozenset(
    {"Dockerfile", "docker-compose.yml", "docker-compose.yaml", "compose.yml", "compose.yaml"}
)


def _oci_fact_if_new(
    img_ref: str,
    manifest: RawManifestFile,
    seen: set[str],
) -> DependencyFact | None:
    name, _, tag = img_ref.partition(":")
    tag = tag or "latest"
    key = f"{name}:{tag}"
    if key in seen:
        return None
    seen.add(key)
    return DependencyFact(
        purl=f"pkg:oci/{name.lower()}@{tag}",
        name=name,
        ecosystem="oci",
        category="container",
        version_spec=tag,
        repo_name=manifest.repo_name,
        source_file=manifest.file_rel_path,
    )


def _parse_dockerfile(manifest: RawManifestFile, seen: set[str]) -> list[DependencyFact]:
    out: list[DependencyFact] = []
    stage_aliases: set[str] = set()
    for raw_line in manifest.content.splitlines():
        m = _DOCKER_FROM_RE.match(raw_line)
        if not m:
            continue
        img_ref = m.group(1).strip()
        if m.group(2):
            stage_aliases.add(m.group(2).strip().lower())
        low = img_ref.lower()
        if low == "scratch" or low in stage_aliases or "$" in img_ref:
            continue
        fact = _oci_fact_if_new(img_ref, manifest, seen)
        if fact is not None:
            out.append(fact)
    return out


def _parse_compose(manifest: RawManifestFile, seen: set[str]) -> list[DependencyFact]:
    out: list[DependencyFact] = []
    for raw_line in manifest.content.splitlines():
        m = _COMPOSE_IMAGE_RE.match(raw_line)
        if not m:
            continue
        img_ref = m.group(1).strip()
        if "$" in img_ref:
            continue
        fact = _oci_fact_if_new(img_ref, manifest, seen)
        if fact is not None:
            out.append(fact)
    return out


class ContainerParser:
    """Parse `Dockerfile` and `docker-compose.yml` / `compose.yaml` OCI container images."""

    @property
    def parser_id(self) -> str:
        """Return parser identifier."""
        return "container"

    def can_parse(self, file_rel_path: str) -> bool:
        """Match Dockerfile and Compose files."""
        return filename(file_rel_path) in _CONTAINER_FILES

    def parse(self, manifest: RawManifestFile) -> tuple[DependencyFact, ...]:
        """Extract base images and service images into `pkg:oci/<image>@<tag>` facts."""
        seen: set[str] = set()
        if filename(manifest.file_rel_path) == "Dockerfile":
            return tuple(_parse_dockerfile(manifest, seen))
        return tuple(_parse_compose(manifest, seen))


class TerraformParser:
    """Parse Terraform `versions.tf` and `providers.tf` runtime and provider constraints."""

    @property
    def parser_id(self) -> str:
        """Return parser identifier."""
        return "terraform"

    def can_parse(self, file_rel_path: str) -> bool:
        """Match `versions.tf` or `providers.tf`."""
        return filename(file_rel_path) in ("versions.tf", "providers.tf")

    def parse(self, manifest: RawManifestFile) -> tuple[DependencyFact, ...]:
        """Extract Terraform required_version and required_providers sources."""
        facts: list[DependencyFact] = []
        m_tf = _TF_REQ_VER_RE.search(manifest.content)
        if m_tf:
            ver = m_tf.group(1).strip()
            facts.append(
                DependencyFact(
                    purl=f"pkg:terraform/hashicorp/terraform@{ver}",
                    name="terraform",
                    ecosystem="terraform",
                    category="infra",
                    version_spec=ver,
                    repo_name=manifest.repo_name,
                    source_file=manifest.file_rel_path,
                )
            )
        for m in _TF_PROVIDER_BLOCK_RE.finditer(manifest.content):
            source = m.group(2).strip().lower()
            ver = (m.group(3) or "unspecified").strip()
            purl = (
                f"pkg:terraform/{source}@{ver}"
                if ver != "unspecified"
                else f"pkg:terraform/{source}"
            )
            facts.append(
                DependencyFact(
                    purl=purl,
                    name=source,
                    ecosystem="terraform",
                    category="infra",
                    version_spec=ver,
                    repo_name=manifest.repo_name,
                    source_file=manifest.file_rel_path,
                )
            )
        return tuple(facts)


def _tokenize_shell_snippet(snippet: str) -> list[str]:
    try:
        lexer = shlex.shlex(snippet, posix=True, punctuation_chars=";&|")
        lexer.whitespace_split = True
        lexer.commenters = "#"
        return list(lexer)
    except ValueError:
        return snippet.split()


def _extract_uses_facts(
    raw_line: str,
    manifest: RawManifestFile,
    seen: set[str],
) -> list[DependencyFact]:
    out: list[DependencyFact] = []
    for m in _GHA_USES_RE.finditer(raw_line):
        owner, repo, ref, tag_comment = m.group(1), m.group(2), m.group(3), m.group(4)
        ver = f"{tag_comment} ({ref[:7]})" if (tag_comment and len(ref) == 40) else ref
        key = f"gha:{owner.lower()}/{repo.lower()}:{ver}"
        if key in seen:
            continue
        seen.add(key)
        out.append(
            DependencyFact(
                purl=f"pkg:github/{owner.lower()}/{repo.lower()}@{ver}",
                name=f"{owner}/{repo}",
                ecosystem="github",
                category="ci-tool",
                version_spec=ver,
                repo_name=manifest.repo_name,
                source_file=manifest.file_rel_path,
                source_url=f"https://github.com/{owner}/{repo}",
            )
        )
    return out


def _parse_pip_token(
    tok: str,
    manifest: RawManifestFile,
    seen: set[str],
) -> DependencyFact | None:
    if tok.startswith(("-", ".")) or "/" in tok or tok.endswith((".whl", ".tar.gz")):
        return None
    m_spec = PEP508_RE.match(tok)
    if not m_spec:
        return None
    norm = norm_pypi(m_spec.group(1))
    ver = (m_spec.group(2) or "ci-latest").strip().lstrip("=") or "ci-latest"
    if not norm or norm in seen:
        return None
    seen.add(norm)
    purl = f"pkg:pypi/{norm}@{ver}" if ver != "ci-latest" else f"pkg:pypi/{norm}"
    return DependencyFact(
        purl=purl,
        name=norm,
        ecosystem="pypi",
        category="ci-tool",
        version_spec=ver,
        repo_name=manifest.repo_name,
        source_file=manifest.file_rel_path,
    )


def _consume_pip_tokens(
    tokens: Sequence[str],
    manifest: RawManifestFile,
    facts: list[DependencyFact],
    seen: set[str],
) -> None:
    idx = 0
    while idx < len(tokens) and tokens[idx] in _GHA_TOOL_PREFIX:
        idx += 1
    skip_next = False
    for tok in tokens[idx:]:
        if tok in _GHA_SHELL_STOP:
            break
        if skip_next:
            skip_next = False
            continue
        if tok in _GHA_OPT_WITH_ARG:
            skip_next = True
            continue
        fact = _parse_pip_token(tok, manifest, seen)
        if fact is not None:
            facts.append(fact)


class GitHubWorkflowParser:
    """Parse `.github/workflows/*.yml` for pinned Actions and CI Python tool installs."""

    @property
    def parser_id(self) -> str:
        """Return parser identifier."""
        return "github-workflows"

    def can_parse(self, file_rel_path: str) -> bool:
        """Match `.github/workflows/*.yml` and `.yaml`."""
        norm = file_rel_path.replace("\\", "/")
        return norm.startswith(".github/workflows/") and norm.endswith((".yml", ".yaml"))

    def parse(self, manifest: RawManifestFile) -> tuple[DependencyFact, ...]:
        """Extract GitHub Actions `uses:` references and pip/uv/uvx/pipx CI tool installs."""
        facts: list[DependencyFact] = []
        seen: set[str] = set()
        joined_content = re.sub(r"\\\r?\n[ \t]*", " ", manifest.content)
        for raw_line in joined_content.splitlines():
            if raw_line.lstrip().startswith("#"):
                continue
            facts.extend(_extract_uses_facts(raw_line, manifest, seen))
            for m_pip in _GHA_PIP_INSTALL_RE.finditer(raw_line):
                tokens = _tokenize_shell_snippet(m_pip.group(0))
                _consume_pip_tokens(tokens, manifest, facts, seen)
        return tuple(facts)
