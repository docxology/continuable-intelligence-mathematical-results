# API reference — continuable-intelligence-mathematical-results

This repository is a catalogue of standalone Lean 4 projects, not an
installable Python package. Its public executable/API surface is:

- **[index.md](index.md)** — generated index of every problem entry, its Lake
  project root(s), package/libraries declared by the Lakefile, pinned Lean
  toolchain, and Lean file count. Regenerate with
  `python3 scripts/build_api_docs.py --write`; verify with `--check`.
- **Lean projects** — each `problems/<slug>/lean/` Lake root builds with
  `lake build` using Elan and the project's pinned `lean-toolchain` and
  `lake-manifest.json`; see [docs/verification.md](../verification.md).
- **Python repository tooling** — `scripts/validate_repository.py` (structural
  catalogue validation), `scripts/build_api_docs.py` (this index),
  `scripts/check_versioning.py` (metadata version alignment), and
  `scripts/render_manuscript.py` (manuscript validation).

The generated index is the canonical machine-readable catalogue map; hand
mathematical statements remain in each problem's `README.md` and PDFs.
