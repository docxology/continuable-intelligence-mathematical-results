# Versioning and releases — continuable-intelligence-mathematical-results

This repository uses Semantic Versioning for its repository-standard metadata
at version `0.1.0`. The version must agree across `pyproject.toml`,
`CITATION.cff`, `CHANGELOG.md`, `docs/manuscript/config.yaml`, and the release
note `docs/releases/v0.1.0.md`.

```bash
python3 scripts/check_versioning.py --root .
```

Keep changes under `## [Unreleased]` in `CHANGELOG.md`, add release notes under
`docs/releases/`, and update metadata consistently. The mathematical catalogue
and its Lean projects have their own upstream refinement history and are not
renumbered by repository-standard releases.
