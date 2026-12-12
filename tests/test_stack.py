# ---
# title: test-stack
# description: stack 헥사고날·프로토콜 OOP·불변 함수형 코어(10종 파서·PURL 조인·CycloneDX 1.6·L2 카드·L3 캐시) 테스트
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-12'
# updated_date: '2026-12-12'
# ---
# [왜] 10대 생태계 파서·PURL 정규화·L1/L2/L3 결정론적 조인·버전 드리프트 감지·CycloneDX 1.6 SBOM·
#   garden stack CLI가 외부 네트워크 없이도 100% 결정론적으로 동작함을 보장한다.
# [동작] 입력: 10종 합성 매니페스트·L2 마크다운 카드·L3 캐시 픽스처 → 처리: 파서·순수 코어·어댑터·렌더러·CLI 검증 →
#   출력: unittest PASS/FAIL.
# [확인] python3 -m unittest tests.test_stack -v 및 Python 3.9/3.14·mypy 통과로 확인.
# [한계] 실제 deps.dev/PyPI 라이브 HTTP 호출은 결정론을 위해 단위 테스트에서는 오프라인 캐시/모의로 대체한다.
"""Unit, hexagonal port-contract, CycloneDX SBOM, and CLI tests for the stack package."""

from __future__ import annotations

import io
import json
import pathlib
import tempfile
import unittest
from contextlib import redirect_stdout

from garden.cli import main as garden_main
from garden.markdown_schema import validate_markdown_document
from stack.adapters import (
    GitWorkspaceScanner,
    MarkdownRationaleRepository,
    OfflineCacheEnricher,
    load_enrichment_cache,
    save_enrichment_cache,
)
from stack.core import canonical_package_id, join_stack_report, parse_manifests
from stack.domain import CuratedRationale, DependencyFact, EnrichmentRecord, RawManifestFile
from stack.parsers import build_default_registry
from stack.renderer import CycloneDxRenderer, JsonStackRenderer, MarkdownCatalogRenderer

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent


class TestStackHexagonalCoreAndParsers(unittest.TestCase):
    """Verify all 10 OCP parsers, PURL normalization, functional core join, and renderers."""

    def test_canonical_package_id_handles_scoped_npm_and_plain_purls(self) -> None:
        self.assertEqual(canonical_package_id("pkg:pypi/Ruff@0.16.5"), "pkg:pypi/ruff")
        self.assertEqual(canonical_package_id("pkg:pypi/ruff"), "pkg:pypi/ruff")
        self.assertEqual(canonical_package_id("pkg:npm/@types/node@22.0.0"), "pkg:npm/@types/node")
        self.assertEqual(canonical_package_id("pkg:npm/@types/node"), "pkg:npm/@types/node")
        self.assertEqual(canonical_package_id("pkg:github/Astral-Sh/Ruff@v0.16.5"), "pkg:github/astral-sh/ruff")

    def test_all_ten_ecosystem_parsers_extract_expected_purls(self) -> None:
        registry = build_default_registry()
        manifests = (
            RawManifestFile(
                "dev-toolchain",
                "dev-tools/dev-toolchain",
                ".tool-versions",
                "python 3.14.11\n# @oss python ruff 0.16.5 https://github.com/astral-sh/ruff.git\n",
            ),
            RawManifestFile(
                "dev-toolchain",
                "dev-tools/dev-toolchain",
                "workspace/tools.tsv",
                "rg\tbrew\tripgrep\ntflint\tcask\ttflint\nvulture\tuv-tool\tvulture\n",
            ),
            RawManifestFile(
                "github-gardenning",
                "github-gardenning",
                "pyproject.toml",
                '[build-system]\nrequires = ["setuptools>=61.0"]\n[project]\nrequires-python = ">=3.9"\n'
                'dependencies = ["rich>=13.0"]\n[tool.ruff]\nline-length = 120\n[tool.mypy]\npython_version = "3.10"\n',
            ),
            RawManifestFile("doctree", "freeride/doctree", "requirements.txt", "pymupdf>=1.24.0\n# comment\n"),
            RawManifestFile(
                "web-app",
                "toy-project/web-app",
                "frontend/package.json",
                json.dumps(
                    {
                        "engines": {"node": ">=22"},
                        "dependencies": {"next": "16.4.3", "zod": "3.24.0"},
                        "devDependencies": {"typescript": "5.8.0"},
                    }
                ),
            ),
            RawManifestFile(
                "backend",
                "toy-project/backend",
                "backend/build.gradle.kts",
                'plugins { id("org.springframework.boot") version "4.1.1" }\n'
                'dependencies { implementation("org.flywaydb:flyway-core:11.0.0") }\n',
            ),
            RawManifestFile(
                "cpp-repo",
                "freeride/cpp",
                "CMakeLists.txt",
                "find_package(GTest 1.15 REQUIRED)\nFetchContent_Declare(fmt)\n",
            ),
            RawManifestFile("ebpf", "dev-tools/ebpf", "Makefile", "LDFLAGS += -lbpf -lelf\n"),
            RawManifestFile("ebpf", "dev-tools/ebpf", "Dockerfile", "FROM rockylinux:9 AS build\nFROM build\nFROM scratch\n"),
            RawManifestFile("db", "freeride/db", "compose.yaml", "services:\n  pg:\n    image: postgres:17-alpine\n"),
            RawManifestFile(
                "infra",
                "toy-project/infra",
                "infra/versions.tf",
                'terraform {\n  required_version = ">= 1.16.0"\n  required_providers {\n'
                '    aws = { source = "hashicorp/aws", version = "~> 5.90" }\n  }\n}\n',
            ),
            RawManifestFile(
                "github-gardenning",
                "github-gardenning",
                ".github/workflows/ci.yml",
                "steps:\n  - uses: actions/checkout@11d5960a326750d5838078e36cf38b85af677262 # v4\n"
                "  - run: python3 -m pip install --quiet ruff mypy\n",
            ),
        )
        facts = parse_manifests(manifests, registry)
        cids = {canonical_package_id(f.purl) for f in facts}
        for expected in (
            "pkg:asdf/python",
            "pkg:github/astral-sh/ruff",
            "pkg:brew/ripgrep",
            "pkg:cask/tflint",
            "pkg:pypi/vulture",
            "pkg:pypi/setuptools",
            "pkg:pypi/rich",
            "pkg:pypi/mypy",
            "pkg:pypi/pymupdf",
            "pkg:npm/next",
            "pkg:npm/typescript",
            "pkg:maven/org.springframework.boot/org.springframework.boot",
            "pkg:maven/org.flywaydb/flyway-core",
            "pkg:cpp/gtest",
            "pkg:cpp/fmt",
            "pkg:cpp/libbpf",
            "pkg:oci/rockylinux",
            "pkg:oci/postgres",
            "pkg:terraform/hashicorp/terraform",
            "pkg:terraform/hashicorp/aws",
            "pkg:github/actions/checkout",
        ):
            self.assertIn(expected, cids, msg=f"missing parsed canonical ID: {expected}")

    def test_red_team_pyproject_pep508_extras_and_workflow_parser_obfuscations(self) -> None:
        registry = build_default_registry()
        manifests = (
            RawManifestFile(
                "demo",
                "demo",
                "pyproject.toml",
                '[project]\ndependencies = [\n  "httpx[http2]>=0.27.0",\n  "pydantic>=2.0",\n]\n',
            ),
            RawManifestFile(
                "demo",
                "demo",
                ".github/workflows/hardened.yaml",
                "jobs:\n  j:\n    steps:\n"
                "      - {uses: 'actions/checkout@aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'}\n"
                "      - run: |\n"
                "          pip3 install \\\n"
                "            --quiet ruff==0.17.7 \\\n"
                "            mypy==2.4.1\n"
                "          uvx zizmor==1.33.1 .github/workflows\n",
            ),
        )
        facts = parse_manifests(manifests, registry)
        purls = {f.purl for f in facts}
        cids = {canonical_package_id(f.purl) for f in facts}
        self.assertIn("pkg:pypi/httpx", cids)
        self.assertIn("pkg:pypi/pydantic", cids)
        self.assertIn("pkg:github/actions/checkout", cids)
        self.assertIn("pkg:pypi/ruff@0.17.7", purls)
        self.assertIn("pkg:pypi/mypy@2.4.1", purls)
        self.assertIn("pkg:pypi/zizmor@1.33.1", purls)

    def test_functional_core_join_detects_drift_curates_and_renders_cyclonedx(self) -> None:
        facts = (
            DependencyFact("pkg:pypi/ruff@0.16.5", "ruff", "pypi", "ci-tool", "0.16.5", "github-gardenning", "pyproject.toml"),
            DependencyFact("pkg:pypi/ruff@0.15.0", "ruff", "pypi", "ci-tool", "0.15.0", "other-repo", "pyproject.toml"),
            DependencyFact("pkg:pypi/untracked@1.0.0", "untracked", "pypi", "library", "1.0.0", "other-repo", "requirements.txt"),
        )
        rationales = (
            CuratedRationale(
                rel_path="catalog/tech-stack/ruff.md",
                purls=("pkg:pypi/ruff",),
                name="Ruff",
                category="ci-tool",
                radar_ring="adopt",
                status="active",
                docs_url="https://docs.astral.sh/ruff/",
                github_url="https://github.com/astral-sh/ruff",
                summary_features="Fast Rust linter",
                summary_why="Single fast PEP tool",
                summary_tradeoffs="No cross-file type check",
                update_policy="Pin in dev-toolchain",
                updated_date="2026-12-12",
            ),
        )
        enrichments = {
            "pkg:pypi/ruff": EnrichmentRecord(
                canonical_id="pkg:pypi/ruff",
                latest_version="0.16.5",
                docs_url="https://docs.astral.sh/ruff/",
                github_url="https://github.com/astral-sh/ruff",
                license_id="MIT",
                source="deps.dev",
                fetched_at="2026-12-12",
            )
        }
        report = join_stack_report(
            repos_scanned=("github-gardenning", "other-repo"),
            manifests_parsed=2,
            facts=facts,
            rationales=rationales,
            enrichments=enrichments,
            generated_at="2026-12-12 03:00 +0900",
        )
        self.assertEqual(report.total_entries, 2)
        self.assertEqual(report.curated_count, 1)
        self.assertEqual(report.uncurated_count, 1)
        self.assertEqual(report.drift_count, 1)
        self.assertEqual(report.uncurated_ids, ("pkg:pypi/untracked",))

        ruff_entry = next(e for e in report.entries if e.canonical_id == "pkg:pypi/ruff")
        self.assertTrue(ruff_entry.curated)
        self.assertTrue(ruff_entry.version_drift)
        self.assertEqual(ruff_entry.latest_version, "0.16.5")
        self.assertEqual(ruff_entry.license_id, "MIT")

        # CycloneDX 1.6 SBOM output
        cdx = json.loads(CycloneDxRenderer().render(report))
        self.assertEqual(cdx["bomFormat"], "CycloneDX")
        self.assertEqual(cdx["specVersion"], "1.6")
        self.assertEqual(len(cdx["components"]), 2)

        # JSON and Markdown render cleanly
        jdata = json.loads(JsonStackRenderer().render(report))
        self.assertEqual(jdata["summary"]["curated"], 1)
        md_out = MarkdownCatalogRenderer().render(report)
        self.assertIn("https://docs.astral.sh/ruff/", md_out)
        self.assertIn("https://github.com/astral-sh/ruff", md_out)

    def test_enrichment_cache_roundtrip_and_cli_stack_local_only_and_sync(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            garden = root / "garden"
            garden.mkdir()
            (garden / ".tool-versions").write_text("python 3.14.11\n", encoding="utf-8")
            (garden / "pyproject.toml").write_text('[project]\nrequires-python = ">=3.9"\n[tool.mypy]\n', encoding="utf-8")
            (garden / "TECH_STACK_CATALOG.md").write_text(
                "# Stack\n\n## Index\n\n<!-- AUTO:BEGIN TECH_STACK_INDEX -->\nstale\n<!-- AUTO:END TECH_STACK_INDEX -->\n",
                encoding="utf-8",
            )

            # Create a curated tech-stack card via `garden new tech-stack`
            out_new = io.StringIO()
            with redirect_stdout(out_new):
                rc_new = garden_main(
                    [
                        "new",
                        "tech-stack",
                        "mypy",
                        "--garden-dir",
                        str(garden),
                        "--purl",
                        "pkg:pypi/mypy",
                        "--category",
                        "ci-tool",
                        "--radar-ring",
                        "adopt",
                        "--docs-url",
                        "https://mypy.readthedocs.io/",
                        "--github-url",
                        "https://github.com/python/mypy",
                        "--date",
                        "2026-12-12",
                        "--json",
                    ]
                )
            self.assertEqual(rc_new, 0)
            card_path = garden / "catalog" / "tech-stack" / "mypy.md"
            self.assertTrue(card_path.is_file())
            self.assertEqual(validate_markdown_document("catalog/tech-stack/mypy.md", card_path.read_text(encoding="utf-8")), [])

            # Cache roundtrip
            cache_file = garden / "snapshots" / "deps-enrichment.json"
            rec = EnrichmentRecord("pkg:pypi/mypy", "1.19.0", "https://mypy.readthedocs.io/", "https://github.com/python/mypy", "MIT", "deps.dev", "2026-12-12")
            save_enrichment_cache(cache_file, {"pkg:pypi/mypy": rec})
            loaded = load_enrichment_cache(cache_file)
            self.assertEqual(loaded["pkg:pypi/mypy"], rec)
            self.assertEqual(OfflineCacheEnricher().enrich({}, loaded), loaded)

            # Verify MarkdownRationaleRepository + GitWorkspaceScanner + `garden stack --local-only --sync`
            rats = MarkdownRationaleRepository(garden).load_all()
            self.assertEqual(len(rats), 1)
            repos, manifests = GitWorkspaceScanner(garden, None, build_default_registry()).scan()
            self.assertEqual(repos, ("github-gardenning",))
            self.assertEqual(len(manifests), 2)

            out_st = io.StringIO()
            with redirect_stdout(out_st):
                rc_st = garden_main(
                    ["stack", "--garden-dir", str(garden), "--local-only", "--sync", "--as-of", "2026-12-12T03:00:00+09:00", "--json"]
                )
            self.assertEqual(rc_st, 0)
            st_data = json.loads(out_st.getvalue())
            self.assertEqual(st_data["summary"]["curated"], 1)
            self.assertTrue((garden / "snapshots" / "deps-sbom.json").is_file())
            self.assertIn("https://github.com/python/mypy", (garden / "TECH_STACK_CATALOG.md").read_text(encoding="utf-8"))

            # --check-uncurated fails when python lacks a card
            with redirect_stdout(io.StringIO()):
                rc_unc = garden_main(
                    ["stack", "--garden-dir", str(garden), "--local-only", "--as-of", "2026-12-12T03:00:00+09:00", "--check-uncurated"]
                )
            self.assertEqual(rc_unc, 1)

    def test_live_garden_repo_stack_is_fully_curated_and_sbom_valid(self) -> None:
        out = io.StringIO()
        with redirect_stdout(out):
            rc = garden_main(["stack", "--garden-dir", str(REPO_ROOT), "--local-only", "--check-uncurated", "--json"])
        self.assertEqual(rc, 0, msg=out.getvalue())
        data = json.loads(out.getvalue())
        self.assertGreaterEqual(data["summary"]["curated"], 12)
        self.assertEqual(data["summary"]["uncurated"], 0)
        sbom_file = REPO_ROOT / "snapshots" / "deps-sbom.json"
        if sbom_file.is_file():
            sbom = json.loads(sbom_file.read_text(encoding="utf-8"))
            self.assertEqual(sbom["bomFormat"], "CycloneDX")
            self.assertEqual(sbom["specVersion"], "1.6")
            self.assertNotIn("/Users/", sbom_file.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
