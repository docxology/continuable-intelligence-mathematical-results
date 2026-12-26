# Testing — continuable-intelligence-mathematical-results

Two test layers exist:

1. **Lightweight Python validation** (fast, offline, stdlib only):
   ```bash
   python3 scripts/validate_repository.py
   python3 scripts/build_api_docs.py --check
   python3 scripts/check_versioning.py --root .
   python3 -m unittest discover -s tests -v
   ```
   `tests/test_repository_standard.py` verifies standard files, metadata/version
   alignment, manuscript sections, README signals, generated API index, and the
   catalogue validator. `.github/workflows/standard.yml` runs these checks on
   pushes and pull requests.
2. **Lean proof builds** (heavy, Elan/Lake + pinned Mathlib):
   `.github/workflows/lean.yml` builds changed/new Lean projects and reuses
   successful verified project configurations. Local proof checking is
   `cd problems/<slug>/lean && lake build` (run in each Lake root for
   multi-project problems). First-time dependency/cache setup needs network
   access; see [../verification.md](../verification.md).

Python checks do not verify Lean proofs; pass/fail of Lean builds is reported by
the Lean workflow.
