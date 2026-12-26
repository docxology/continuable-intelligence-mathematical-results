# Lean verification

Lean projects use the pinned toolchain `leanprover/lean4:v4.33.1` and pin
Mathlib in their Lake configuration and `lake-manifest.json`. The
[Lean checked workflow](../../.github/workflows/lean.yml) discovers proof
projects, groups packages with identical pinned dependencies, and builds new
and changed projects with Lake. The workflow reuses a successful check when a
project's sources, build configuration, toolchain, and lock file match a
previously verified project, and its run log lists the selected projects.

To build a project locally, install Git and Elan (Lean's version manager), then
from the project's Lake root directory run:

```sh
lake exe cache get   # optional: download precompiled Mathlib files
lake build
```

For a problem whose `lean/` directory contains multiple Lake roots, run these
commands in each child directory that contains a `lean-toolchain` file. The
root README's [Verify a result](../../README.md#verify-a-result) section gives
the same instructions. First-time setup requires network access for Git
dependencies and Mathlib cache files; the committed `lake-manifest.json` files
and toolchain pins make the dependency resolution explicit.

The repository-standard checks described in the next section are deliberately
lighter than the Lean workflow: they verify file structure, pins, manifests,
links, and generated indexes with the Python standard library and do not claim
to prove any Lean theorem.
