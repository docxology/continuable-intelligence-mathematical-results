# AGENTS.md — continuable-intelligence-mathematical-results

Working rules for human and AI contributors to this Lean 4 mathematical-results
catalogue.

- Follow [docs/repository-standard.md](docs/repository-standard.md) and keep
  `docs/`, `docs/manuscript/`, `docs/api/`, `tests/`, CI, and version metadata in sync.
- Treat `problems/` as the source of truth for the catalogue: each problem keeps
  its guide, research note, Lean project(s), pinned toolchain, and Lake manifest.
- Never hand-edit generated artifacts such as `docs/api/index.md`; regenerate with
  `python3 scripts/build_api_docs.py --write` and verify with `--check`.
- Do not weaken Lean projects or remove pinned toolchain/dependency metadata to
  make a check pass. Full proof builds run in `.github/workflows/lean.yml` with
  Elan/Lake; lightweight Python checks do not verify mathematical proofs.
- Keep version `0.1.0` consistent across `pyproject.toml`, `CITATION.cff`,
  `CHANGELOG.md`, `docs/manuscript/config.yaml`, and `docs/releases/v0.1.0.md`.
- Follow `LICENSE` (Apache-2.0) and cite via `CITATION.cff`.
- No force-push, no moving tags, no secrets in tracked files, no bypassing
  failing gates.
- Verify with the commands in [docs/verification.md](docs/verification.md).
