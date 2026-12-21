---
paths:
  - "docs/**"
  - "myst.yml"
  - "references.bib"
  - "CITATION.cff"
---

# Docs and citation

MyST Markdown, built by `mystmd` from `myst.yml` at the repo root and deployed to GitHub Pages on every push to `main`. The `write-up-results` skill is the step-by-step for a results or methods page.

- No workflow builds the docs on a pull request, so run `pixi run docs` yourself and read its ⛔️ and ⚠️ lines: the build finishes even with them.
- A page that is not in the `toc` of `myst.yml` is not built into the site.
- Cite with `[@key]`, from an entry in `references.bib`. An unknown key is only a ⚠️.
- Link to the lenses, courses and applications with `[text](xref:geoknowledge#label)`; never copy a page from geoknowledge.
- A number or figure comes from a committed pipeline output, or from a notebook that makes it, never from a one-off session.
- `docs/api/capabilities*.md`, `docs/api/dependency_graph.md` and the measured tables of `docs/design/skill_tree_*.md` are generated. Change the script or the library, then run `pixi run capabilities`, `dependency-graph` or `skill-shelves`.
- A design page records a decision, often about code that has since merged upstream. Its prototype and its numbers change together: `pixi run test-prototypes`.
- `CITATION.cff` is not bumped by release-please; update it by hand for a release.
