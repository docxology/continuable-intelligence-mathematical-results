#!/usr/bin/env python3
"""Lightweight deterministic validation of the mathematical-results catalogue.

Checks the tracked catalogue structure, README publication log and links,
per-problem guide/research-note/Lean project layout, pinned Lean toolchains,
valid Lake manifests, and freshness of the generated API index. It does not
build Lean projects or check mathematical proofs; the repository's
``.github/workflows/lean.yml`` builds changed Lean projects with Lake/Elan.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_api_docs  # noqa: E402

PINNED_TOOLCHAIN = "leanprover/lean4:v4.33.1"


def validate(root: Path = ROOT) -> tuple[list[str], dict[str, int]]:
    errors: list[str] = []
    problems_dir = root / "problems"
    if not problems_dir.is_dir():
        return [f"missing problems directory: {problems_dir}"], {}
    problems = sorted(path for path in problems_dir.iterdir() if path.is_dir())
    readme_path = root / "README.md"
    if not readme_path.is_file():
        return ["missing README.md"], {}
    readme = readme_path.read_text(encoding="utf-8")
    slugs = [path.name for path in problems]

    linked: set[str] = set()
    for match in re.finditer(r"\]\((problems/[^)\s]+)\)", readme):
        target = match.group(1).split("#", 1)[0].rstrip("/")
        parts = Path(target).parts
        if len(parts) >= 2 and parts[0] == "problems":
            linked.add(parts[1])
    for slug in sorted(set(slugs) - linked):
        errors.append(f"README catalogue does not link problem: {slug}")
    for slug in sorted(linked - set(slugs)):
        errors.append(f"README catalogue links unknown problem: {slug}")

    rows = re.findall(r"^\|\s*([^|]+?)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|", readme, re.M)
    if not rows:
        errors.append("README publication log table not found")
    else:
        cumulative = 0
        for _date, published, collection in rows:
            cumulative += int(published)
            if int(collection) != cumulative:
                errors.append(
                    f"README publication log cumulative mismatch: {published} -> {collection}, expected {cumulative}"
                )
        if int(rows[-1][2]) != len(problems):
            errors.append(
                f"README publication log collection total {rows[-1][2]} != problem directories {len(problems)}"
            )

    lake_roots = 0
    lean_files = 0
    for slug in slugs:
        problem = problems_dir / slug
        for required in ("README.md", "GUIDE.pdf"):
            path = problem / required
            if not path.is_file() or path.stat().st_size == 0:
                errors.append(f"{slug}: missing or empty {required}")
        pdfs = sorted(problem.glob("*.pdf"))
        if len(pdfs) < 2:
            errors.append(f"{slug}: expected guide and research-note PDFs, found {len(pdfs)} PDF file(s)")
        lean_dir = problem / "lean"
        if not lean_dir.is_dir():
            errors.append(f"{slug}: missing lean/ directory")
            continue
        lean_readme = lean_dir / "README.md"
        if not lean_readme.is_file() or lean_readme.stat().st_size == 0:
            errors.append(f"{slug}: missing or empty lean/README.md")
        roots = sorted(build_api_docs._lake_roots(problem))
        if not roots:
            errors.append(f"{slug}: no Lakefile (lakefile.toml or lakefile.lean) under lean/")
        lake_roots += len(roots)
        for lake_root in roots:
            rel = lake_root.relative_to(root).as_posix()
            manifest = lake_root / "lake-manifest.json"
            if not manifest.is_file():
                errors.append(f"{rel}: missing lake-manifest.json")
            else:
                try:
                    payload = json.loads(manifest.read_text(encoding="utf-8"))
                except (OSError, json.JSONDecodeError) as exc:
                    errors.append(f"{rel}: invalid lake-manifest.json: {exc}")
                else:
                    if not isinstance(payload, dict):
                        errors.append(f"{rel}: lake-manifest.json is not a JSON object")
            toolchain = lake_root / "lean-toolchain"
            if not toolchain.is_file():
                errors.append(f"{rel}: missing lean-toolchain")
            else:
                actual = toolchain.read_text(encoding="utf-8", errors="replace").strip()
                if actual != PINNED_TOOLCHAIN:
                    errors.append(f"{rel}: toolchain {actual!r} != pinned {PINNED_TOOLCHAIN!r}")
        problem_lean_files = sorted(problem.rglob("*.lean"))
        lean_files += len(problem_lean_files)
        if not problem_lean_files:
            errors.append(f"{slug}: no .lean source files")
        for source in problem_lean_files:
            if source.stat().st_size == 0:
                errors.append(f"{source.relative_to(root).as_posix()}: empty Lean source")

    expected_api = build_api_docs.generate(root)
    api_index = root / "docs" / "api" / "index.md"
    if not api_index.is_file() or api_index.read_text(encoding="utf-8") != expected_api:
        errors.append("docs/api/index.md is stale; run python3 scripts/build_api_docs.py --write")

    summary = {
        "problems": len(problems),
        "lake_roots": lake_roots,
        "lean_files": lean_files,
        "readme_problem_links": len(linked),
    }
    return errors, summary


def main() -> int:
    errors, summary = validate(ROOT)
    if errors:
        for error in errors:
            print(f"FAIL: {error}", file=sys.stderr)
        return 1
    print(
        "Repository validation passed: "
        f"{summary['problems']} problems, {summary['lake_roots']} Lake projects, "
        f"{summary['lean_files']} Lean files, README links {summary['readme_problem_links']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
