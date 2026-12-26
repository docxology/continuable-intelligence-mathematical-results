# Verification — continuable-intelligence-mathematical-results

Run lightweight deterministic checks from the repository root (Python >=3.11;
`render_manuscript.py` additionally needs `pyyaml`):

```bash
python3 scripts/validate_repository.py
python3 scripts/build_api_docs.py --check
python3 scripts/check_versioning.py --root .
python3 scripts/render_manuscript.py --root . --validate-only
python3 -m unittest discover -s tests -v
```

| Surface | Verified by |
| --- | --- |
| Catalogue integrity | `python3 scripts/validate_repository.py` — every `problems/<slug>/` has README, guide/research-note PDFs, Lean README, Lakefile root(s), valid `lake-manifest.json`, pinned `leanprover/lean4:v4.33.1` toolchain, and non-empty Lean sources; README links every problem; publication-log arithmetic matches the problem count |
| API index | `python3 scripts/build_api_docs.py --check` — `docs/api/index.md` matches the tracked `problems/` tree |
| Versioning | `python3 scripts/check_versioning.py --root .` — `0.1.0` matches `pyproject.toml`, `CITATION.cff`, `CHANGELOG.md` |
| Manuscript contract | `python3 scripts/render_manuscript.py --root . --validate-only` — listed sections exist, are non-empty, and contain no unresolved placeholders |
| Tests | `python3 -m unittest discover -s tests -v` — repository-standard files, metadata, manuscript, README signals, API index, and catalogue validation |
| Lean proofs | Existing `.github/workflows/lean.yml` builds changed/new Lean projects with Elan/Lake and pinned Mathlib; local command: `cd problems/<slug>/lean && lake build` (for multi-root problems run in each child directory containing `lean-toolchain`; `lake exe cache get` is optional/first-time and needs network) |
| CI | `.github/workflows/standard.yml` runs the lightweight checks/tests on pushes and PRs; `.github/workflows/lean.yml` remains the proof-build workflow |

## Expected results

`validate_repository.py` prints the problem, Lake project, Lean file, and README
link counts and exits 0; API index, versioning, manuscript validation, and
unittest suite pass. Full Lean proof builds require Elan/Git and network access
for pinned dependencies and are intentionally run by the Lean workflow rather
than the lightweight Python checks; these checks do not assert proof
correctness.
