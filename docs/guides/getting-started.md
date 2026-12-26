# Getting started — continuable-intelligence-mathematical-results

This repository is a catalogue of Continuable Intelligence mathematical
results. Each entry under `problems/<slug>/` includes a guide, a research note
PDF, a README, and one or more standalone Lean 4 projects with pinned
toolchains and Lake manifests. The root [README](../../README.md) is the
authored catalogue and publication log.

## Run the lightweight local checks

```bash
python3 scripts/validate_repository.py
python3 scripts/build_api_docs.py --check
python3 scripts/check_versioning.py --root .
python3 -m unittest discover -s tests -v
```

With `pyyaml` installed (for example `python3 -m pip install pyyaml`), also run
`python3 scripts/render_manuscript.py --root . --validate-only`.

Inspect [../verification.md](../verification.md) for what each check proves and
[../repository-standard.md](../repository-standard.md) for the repository
contract. For proof builds, install Git and Elan and follow
[../verification.md](../verification.md) or
[../../README.md#verify-a-result](../../README.md#verify-a-result).
