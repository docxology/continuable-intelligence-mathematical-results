# Repository standard and lightweight checks

The repository follows the [docxology public-repository standard](../repository-standard.md).
Because the mathematical content is a large Lean catalogue, repository-standard
verification is split into two honest layers:

1. **Lean proof builds** — `.github/workflows/lean.yml` runs Lake builds for
   changed/new Lean projects on GitHub runners with Elan and network access for
   pinned dependencies. Full builds are intentionally not part of the
   lightweight Python workflow.
2. **Lightweight deterministic validation** — `scripts/validate_repository.py`
   checks that every problem directory has its README, guide and research-note
   PDFs, Lean README, at least one Lakefile root, valid JSON manifest, pinned
   toolchain, and non-empty Lean sources; that README catalogue links cover
   every problem and none are unknown; that the publication log cumulative
   arithmetic matches the problem count; and that the generated API index is
   current. `scripts/build_api_docs.py --check` verifies the index separately,
   `scripts/check_versioning.py` checks metadata version alignment,
   `scripts/render_manuscript.py --validate-only` checks this manuscript's
   listed files and placeholders, and `tests/` runs the standard unittest
   suite.

`.github/workflows/standard.yml` runs the lightweight checks and unittest
suite on pushes and pull requests. This split keeps CI fast and deterministic
while preserving the existing Lean proof verification workflow as the authority
for Lean builds.
