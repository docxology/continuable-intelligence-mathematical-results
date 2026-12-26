# Manuscript validation and rendering — continuable-intelligence-mathematical-results

The repository-standard methods manuscript lives under `docs/manuscript/`:

- `config.yaml` — metadata, paper version `0.1.0`, ordered `files`, and a
  public manuscript publication declaration
- `references.bib` — bibliography
- sections listed in `files` — abstract, catalogue structure, Lean verification,
  repository checks, limitations, references
- `figures/` — note only; scientific figures remain in problem guide/note PDFs

Validate the sources offline (requires `pyyaml`):

```bash
python3 scripts/render_manuscript.py --root . --validate-only
```

Optional offline rendering to Markdown/HTML and a render manifest under ignored
`output/` is supported by the same script without `--validate-only` (PDF
requires Pandoc/XeLaTeX). Rendered outputs are not hand-edited.
