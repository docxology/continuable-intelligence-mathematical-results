# Manuscript — continuable-intelligence-mathematical-results

The numbered Markdown files are the repository-standard methods manuscript
describing the catalogue structure, publication log, Lean verification workflow,
and lightweight checks.

- `config.yaml` — metadata, ordered `files`, and publication declaration
- `references.bib` — bibliography
- files listed in `files` — manuscript sections
- `figures/` — note on where generated figures would live (none are static here)

Validate the listed sources offline with
`python3 scripts/render_manuscript.py --root . --validate-only` (requires
`pyyaml`); render output, if desired, belongs under ignored `output/` and is
never hand-edited.
