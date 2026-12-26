# Contributing to continuable-intelligence-mathematical-results

1. Read [AGENTS.md](AGENTS.md) and [docs/repository-standard.md](docs/repository-standard.md).
2. Create a focused branch from `main`.
3. Keep `problems/`, docs, manuscript, tests, and `CHANGELOG.md` in sync. Do not
   hand-edit the generated `docs/api/index.md`; run
   `python3 scripts/build_api_docs.py --write`.
4. Run the lightweight local checks in [docs/verification.md](docs/verification.md).
   For changes to a Lean project, also build that project from its Lake root
   directory with the pinned Elan toolchain (`lake exe cache get` is optional
   for precompiled Mathlib; then `lake build`).
5. Open a pull request with problem, change, and validation evidence. Required
   CI checks must pass; do not bypass gates.
