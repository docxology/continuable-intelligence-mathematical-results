# Scope, limitations, and evidence boundary

This repository-standard manuscript is a methodological description of the
catalogue and its checks. It does not restate or independently verify the 202
mathematical results, their source-paper attributions, or the correctness of
their Lean proofs. The structural Python validator cannot establish that a
Lean project compiles or that a theorem statement matches a source paper;
those claims depend on the pinned Lean/Lake builds in
`.github/workflows/lean.yml` and on mathematical review.

Lean builds are resource-intensive: each project pins Mathlib, first-time
dependency or cache acquisition requires network access, and a complete
all-project build is not run by the lightweight repository-standard workflow.
The README publication log is the authoritative publication history for this
catalogue; the structural validator checks its arithmetic against the number
of problem directories without asserting any external publication metadata.
External links in problem README files and PDFs are historical references and
are not fetched by offline validation. Repository-standard documentation,
version metadata, and checks are additive and do not alter the mathematical
content under `problems/`.
