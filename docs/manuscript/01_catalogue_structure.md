# Catalogue structure and publication log

The catalogue is rooted at `problems/`, with one directory per result. Every
problem directory contains:

- `README.md` — the result statement, proof idea, formal-verification links,
  build instructions, and links to the guide and research note;
- `GUIDE.pdf` — the guide to the source question and proof strategy;
- a research-note PDF — the written mathematical note for the result;
- `lean/` — one or more standalone Lake projects, each with `lean/README.md`,
  a Lakefile (`lakefile.toml` or `lakefile.lean`), a pinned `lean-toolchain`,
  a `lake-manifest.json`, and Lean source files.

Most entries contain one Lake project directly under `lean/`; a small number
declare multiple projects in child directories, each with its own Lakefile and
toolchain. The root [README](../../README.md) contains the catalogue grouped by
subject, with one bullet and link per problem, followed by the publication log
table. The log rows are cumulative: published counts sum to the "In the
collection" total, which at this revision matches the number of directories
under `problems/`.

The existing `problems/` content is preserved as the repository's source of
truth. Repository-standard documentation and checks are additive and live
outside the problem directories, except that generated API references link back
to each problem's tracked README and Lakefile.
