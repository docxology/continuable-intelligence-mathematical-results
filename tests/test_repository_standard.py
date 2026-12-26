"""Repository-standard and catalogue tests (stdlib unittest)."""

from __future__ import annotations

import re
import sys
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_api_docs  # noqa: E402
import validate_repository  # noqa: E402

PLACEHOLDER = re.compile(r"\{\{[^{}]+\}\}|<<[A-Z][A-Z0-9_]+>>")


def _read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


class RepositoryStandardTests(unittest.TestCase):
    def test_required_files_exist(self) -> None:
        for rel in (
            "README.md",
            "LICENSE",
            "CITATION.cff",
            "CHANGELOG.md",
            "AGENTS.md",
            "CONTRIBUTING.md",
            "pyproject.toml",
            "docs/README.md",
            "docs/documentation-index.md",
            "docs/repository-standard.md",
            "docs/verification.md",
            "docs/manuscript/README.md",
            "docs/manuscript/config.yaml",
            "docs/manuscript/references.bib",
            "docs/api/README.md",
            "docs/api/index.md",
            "scripts/validate_repository.py",
            "scripts/build_api_docs.py",
        ):
            path = ROOT / rel
            self.assertTrue(path.is_file() and path.stat().st_size > 0, rel)

    def test_docs_layout_and_guides(self) -> None:
        for rel in ("docs", "docs/manuscript", "docs/api", "docs/guides", "tests", ".github/workflows"):
            self.assertTrue((ROOT / rel).is_dir(), rel)
        self.assertGreaterEqual(len(list((ROOT / "docs" / "guides").glob("*.md"))), 2)

    def test_readme_mentions_standard_surfaces(self) -> None:
        text = _read("README.md").lower()
        for token in ("docs/", "test", "license", "citation"):
            self.assertIn(token, text)

    def test_version_consistency(self) -> None:
        version = tomllib.loads(_read("pyproject.toml"))["project"]["version"]
        citation = re.search(r'^version:\s*["\']?([^"\'\s#]+)', _read("CITATION.cff"), re.MULTILINE)
        self.assertIsNotNone(citation)
        assert citation is not None
        self.assertEqual(citation.group(1), version)
        headings = [
            m.group(1)
            for m in re.finditer(r"^##\s+\[?([^\]\s]+)\]?", _read("CHANGELOG.md"), re.MULTILINE)
        ]
        released = [h for h in headings if h.lower() != "unreleased"]
        self.assertEqual(released[0], version)
        self.assertTrue((ROOT / "docs" / "releases" / f"v{version}.md").is_file())
        self.assertRegex(_read("docs/manuscript/config.yaml"), rf'version:\s*["\']?{re.escape(version)}')

    def test_manuscript_contract(self) -> None:
        config = _read("docs/manuscript/config.yaml")
        self.assertIn("files:", config)
        files: list[str] = []
        in_files = False
        for line in config.splitlines():
            if re.match(r"^files:\s*$", line):
                in_files = True
                continue
            if in_files:
                if line.startswith((" ", "\t", "-")):
                    match = re.match(r"^\s*-\s*[\"']?([^\"'\s#]+)[\"']?", line)
                    if match:
                        files.append(match.group(1))
                    continue
                if line.strip() and not line.lstrip().startswith("#"):
                    break
        self.assertTrue(files)
        base = (ROOT / "docs" / "manuscript").resolve()
        for name in files:
            path = (base / name).resolve()
            self.assertTrue(path.is_relative_to(base), name)
            self.assertTrue(path.is_file() and path.stat().st_size > 0, name)
            self.assertIsNone(PLACEHOLDER.search(path.read_text(encoding="utf-8")), name)

    def test_repository_validation(self) -> None:
        errors, summary = validate_repository.validate(ROOT)
        self.assertEqual(errors, [])
        self.assertGreater(summary.get("problems", 0), 0)
        self.assertGreater(summary.get("lake_roots", 0), 0)
        self.assertGreater(summary.get("lean_files", 0), 0)

    def test_api_index_is_current(self) -> None:
        self.assertEqual(_read("docs/api/index.md"), build_api_docs.generate(ROOT))

    def test_lean_toolchain_and_workflow_layout(self) -> None:
        toolchains = {
            path.read_text(encoding="utf-8").strip()
            for path in (ROOT / "problems").rglob("lean-toolchain")
        }
        self.assertEqual(toolchains, {validate_repository.PINNED_TOOLCHAIN})
        self.assertTrue((ROOT / ".github" / "workflows" / "lean.yml").is_file())
        self.assertTrue((ROOT / ".github" / "workflows" / "standard.yml").is_file())


if __name__ == "__main__":
    unittest.main()
