---
title: "Migrating the remaining artifacts into the docs"
subtitle: "Design · working page · the sequel to the courses migration: the GeoStack artifacts still on claude.ai, in groups, with where each goes"
short_title: "Artifacts migration"
description: "The plan for moving the GeoStack design docs, explainers and notes still kept as claude.ai artifacts into native MyST pages, after the courses migration. The groups, where each page goes, what is left behind and why, the order of the pull requests, and a status table every pull request updates, so that any agent can pick the work up."
date: 2026-12-08
---

+++ {"part": "abstract"}

The courses migration ([](xref:geoknowledge#cm-scope)) moved 21 pages and left the rest of the GeoStack artifacts on claude.ai.
This page plans the next rounds: it sorts the remaining artifacts into groups, says where each group goes and in which order, and records what stays behind.
Everything about how a page is converted (frontmatter, figures, MyST elements, links, checks) is as in the courses plan; this page adds only what differs.
The status table at the end is the single record of progress.

+++

:::{important} TL;DR
- **Same rules as the courses migration:** the page format, the figure rule (drawn once, embedded elsewhere), the MyST elements and the checks of [](xref:geoknowledge#cm-per-page) hold for every page here.
- **Eight groups, in this order:** the two pages the courses already link to; the extreme events framework; the knowledge base; the methane explainers; the maths explainers; the design docs; the pipekit rollouts; the records and provenance docs ([](#am-group-h)), which fold into course chapters, the methane campaign and the geoapps repository rather than becoming pages of their own.
- **Two pull requests now:** this plan with the problem bank and the operator gap list, then the extreme events framework. The other groups wait for a go-ahead.
- **Left behind on purpose:** drafts that a site page already replaces, and anything that is not about GeoStack ([](#am-left)).
- **Any agent can continue** from the status table in [](#am-status).
:::

(am-groups)=
## The groups

Each artifact below is on claude.ai, owned by the stack's author, and not yet a page of this site.
Ids are artifact ids (`claude.ai/artifact/<id>`), kept as code so that nothing links to claude.ai.

### A. Pages the courses already link to

| Page | Source | Goes to | Label |
| --- | --- | --- | --- |
| Earth Maths Problem Bank | `PdWSm3W1Vi5sJuTYdZHESV` (HTML) | `docs/courses/course_problem_bank.md`, under Courses after the capstone bank | `course-problem-bank` |
| Operator curriculum: what GeoStack is missing | `Dp2AZdoTL11D3ccUanXe6d` (Doc) | `docs/design/operator_gaps.md`, in Design after missing operators | `design-operator-gaps` |

Maths for Earth scientists, Operators and the capstone bank name both today without a link; their generators gain the two artifact ids, and the pages link.

### B. The extreme events framework

Six pages of one design doc, written in October 2026 as "page 1" to "page 6".
They become a Design group, "Extreme events framework", in the source's own order:

| Page | Source | File | Label |
| --- | --- | --- | --- |
| The point | `5F1YdY2UY15PxQKheGyDuq` | `docs/design/extremes/extremes_point.md` | `design-extremes` |
| Problem classes | `SfzZ5iuz4c4wYh3Yehq5CY` | `docs/design/extremes/extremes_classes.md` | `design-extremes-classes` |
| Discovery | `XKDHMGFdx4JpBk1saxQA8K` | `docs/design/extremes/extremes_discovery.md` | `design-extremes-discovery` |
| Monitoring | `94zY91f9FANKea2JYKVwQs` | `docs/design/extremes/extremes_monitoring.md` | `design-extremes-monitoring` |
| Attribution | `DAXUSeCKd4LCz1Q7mMsGt3` | `docs/design/extremes/extremes_attribution.md` | `design-extremes-attribution` |
| Analysis | `K8rqhxJchqf9Y7BBXPFJPY` | `docs/design/extremes/extremes_analysis.md` | `design-extremes-analysis` |

The file names carry the `extremes_` prefix because MyST derives a page's address from its file name alone, so a bare `point.md` could clash with another page.
The seven chapters the first page lists after these six (data model, storage, catalog, database, compute, serving, reanalysis) were never written; the page keeps the list as plain text.

### C. The knowledge base

The knowledge-base doc (`P1RWVTf9RAvkvRjGkevkX7`), the four theory pages (semantic layer `TnEG2MK7W2y6uLHRyGzCVe`, knowledge graph `1nBj6Sh2baCehWksf6uaUk`, taxonomy `MBkeWkFNaDnJZpLYyG1Ybk`, ontology `5PAnTkB5Wj7z1S7GLYqvaK`) and the four Role Ladder docs that apply them (`XFKGGCmcq9QBgmCkzLFLRe`, `Q8g5oUHXafaJRBbgZ3VCy8`, `M7q5zgVdu9DozyFDZVxf6Z`, `L3tuxK9TActSe7a78WNqkZ`), with Reading the notation (`QBaBJZCftnATT2QEmsKo2i`), page 0 of the theory series.
The Dynamic Pedagogical Architecture docs (DPA 0 to 5, the specification, and R2, R3 and R8) may join it; [](#am-open) AM-Q1 decides.

### D. Methane explainers

Each explainer goes to the section it explains ([](#am-decisions) AM-D5): a derivation that a GeoModels library implements becomes a page of that library, and a primer on a method becomes a child of the lens it belongs to.

| Page | Source | File | Label |
| --- | --- | --- | --- |
| Beer–Lambert | `7DTyZtY5vNNhA7MTrTXzUH` | `docs/geomodels/radtrax/00_beer_lambert.md` | `radtrax-beer-lambert` |
| AutoMCU | `7jYJ2RDaufFXtEEnpKuj6X` | `docs/geomodels/radtrax/04_automcu.md` | `radtrax-automcu` |
| Retrieval SNR budget | `MTLUQdicRVfbhuX1c6UJG2` | `docs/geomodels/radtrax/05_snr_budget.md` | `radtrax-snr-budget` |
| Persistency as a marked, thinned point process | `9xP5LjkrrhxRANsuWthq5B` | `docs/geomodels/plumax/02_persistency.md` | `plumax-persistency` |
| Quadratic forms | `SwtktBxqFg21yAyVpZZ9Gi` | `docs/background/quadratic_forms.md`, under the numerical-methods lens | `bg-quadratic-forms` |
| Averaging kernel vs KISS-GP | `TZ8e1GTC22y16hUuUt7kp6` | `docs/background/ak_kissgp.md`, under the scientific ML lens | `bg-ak-kissgp` |

The Beer–Lambert derivation moved: [the column retrieval page](../geomodels/radtrax/01_column_retrieval.md) starts from its result but does not derive it, so it is radtrax page 0.
The persistency derivation, listed under the maths explainers before, is a plumax page; [the modeling cycle's persistency example](xref:geoknowledge#bg-cycle-persistency) is its short version.
Two items of the group stay behind ([](#am-left)): the non-detection case study and the learned-background whiteboard.

### E. Maths explainers

| Page | Source | File | Label |
| --- | --- | --- | --- |
| Kernels to attention | `NGq4ut3hKDXdxQEaSwxvpt` | `docs/background/kernels_attention.md`, under the scientific ML lens | `bg-kernels-attention` |
| Dimensionality reduction via regression | `NvDjVH9P4oFQK5ys4iUDhx` | `docs/background/drr.md`, under the scientific ML lens | `bg-drr` |
| Manifold learning | `Kq8DxFDzfHpNXQZHqzzufj` | `docs/background/manifold_learning.md`, under the scientific ML lens | `bg-manifold-learning` |
| Navier–Stokes, nine ways | `22aDXBVUSNYirdxJCBq3gr` | `docs/background/navier_stokes.md`, under the mathematical modelling lens | `bg-navier-stokes` |

Reading the notation (`QBaBJZCftnATT2QEmsKo2i`) moved to group C: it is page 0 of the knowledge base's theory series, and every example on it points at the four theory pages, so it goes with them.

(am-explainers)=
### How an explainer converts

The explainer and derivation kits map onto MyST one element at a time, so any agent converting another explainer gets the same page:

| Source element | MyST |
| --- | --- |
| TL;DR | `{important}` |
| ELI5 | `{tip}` |
| Running example, worked example, "try it" | `{note}` |
| "Watch out" | `{caution}` |
| Concept | `{prf:definition}`, with a "Where" table of symbol, meaning, space and unit |
| Model, with its numbered steps | `{admonition}` of class `tip`; its assumptions are labelled `{prf:assumption}` blocks |
| Derivation part, step | a section; a step is a labelled heading that links the assumptions it uses |
| Result | `{important}` |
| Units or numbers check | `{admonition}` with a table of expression and check |
| Operator box | the box's equations, numbered within the box with `\tag`, then a signature table of role, symbol, shape, unit and note, with the role badges and the role colour macros |
| Two cases side by side | `{tab-set}` |
| A static SVG figure | an SVG file under `docs/images/<label>/`, with the page's colours for light and dark |
| A figure drawn by the page's scripts | the same, taken from the page after its scripts ran, at the default settings, with the readout in the caption |
| A canvas lab | a screenshot at its first preset, its controls left out and its numbers in the caption |

Pages made this way set `numbering: equation: false`, so the only equation numbers are the boxes' own.

### F. Design docs

meshax design (`UE3KojsXC4V3ne7MmXxquU`), Interpolation Package Design (`UZgm9MPQU8dPzj4uzj2PS7`), filterax and vardax realignment (`T2codRWxDc9zGjNn1rWFHj`), GeoStack contracts (`YEn9S7qjKXfeLFRs9iG3Ef`), GeoBench catalogue (`JTGMfZaafTGNkr76cRm5fg`), Multiscale pipelines (`WS1jrfjZHpPJJE7FP4bL95`), Pluggable cell bases (`FTmLwr2fTrfA67myRBV3Nx`), ferreus_rbf vs gaussx and kernellib (`JQs5AUYfAmiCJbJEaf1pqg`), gridax: one canonical public form per operation (`VsnzuybQXkgRmynLy3Jtkf`), and the strategy "NumPy for setup, JAX for apply, dask for chunks" (`6hFbLrZ2HcQMfNLZme7S53`).
The same reading decides GeoStack: vision and synthesis (`C5cgvY7437dWJ9RN3g3FjR`), the layer-map change brief (`Xn54RH7KC6eR3V3HQvX4DW`), the processing-levels pitch (`M7MXDTY5p4s6WcTf6JQLkJ`) and "L1 → L2: open, differentiable forward models" (`W8abHDG3W3fooWi1N9S6oB`), which may already be covered by the vision, layer-map and processing-levels pages.
Each is read against the library design pages first: where a library page already says the same, the doc stays behind and the library page gains a line in its Sources note.

### G. The pipekit rollouts

The six docs of "pipekit × trainax × picardax: rollouts and autoregression" (`Ag8s3jugdLWNE7GW4m2mM3`, `YNbmtJhJiFc8LB4TZd7zi1`, `Jc2aDYmBg2KsFcpArWtMsA`, `J7WgXQYRtcQwhE7Cg4mRwu`, `MPAiBm7CT29pV6VfpSiEY9`, `Mr3wTUM1QwP1n9xrQLWEaU`), as one Design group.

(am-group-h)=
### H. Records, provenance and the MARS workflows

Seven docs written on 9–11 Dec 2026 about records, versioning and provenance, three of them concepts and four of them about the MARS methane workflow.
None becomes a page of its own: the concepts repeat chapters the courses already have ([](#am-decisions) AM-D4, AM-D6), the two MARS workflows become campaign pages once MARS's internal details are removed (AM-D7), and the schema and data layer belong to the geoapps repository (AM-D8).

**Concept docs → course chapters.** The mapping below is the one carried out, chapter by chapter of each doc; it moved a few chapters from the first plan to the card whose gist fits best. What a chapter gains is the doc's running example, its exercises, the ownership rule (one writer per value; everyone else keeps ids; derived values are queried) and the five ingredients of a reproducible product (data, code, config, environment, seed).

| Doc | Source | Goes to | Label of the target |
| --- | --- | --- | --- |
| Relational records | `VPqGGPbUN6eUsVTizK13Mc` | databases ch 2 (chapters 1–2), 8 (5), 13 (8), 18 (4) and 19 (3); geo-apps ch 9 (7) and 13 (6) | `course-databases`, `course-geo-apps` |
| Versioning, provenance and observability | `NZoeEKq2HWV8Q2t8TPxnVm` | orchestration ch 13 (chapter 3), 15 (7), 16 (1, 2, 9), 17 (8) and 19 (5); databases ch 21 (4); engineering ch 11 (6) | `course-orchestration`, `course-databases`, `course-engineering` |
| Versioning, ch 10: pipelines that read their own records | `NZoeEKq2HWV8Q2t8TPxnVm` | orchestration ch 21, a new elective: non-detections as measurements, and feedback loops in which a detection creates the next target | `course-orchestration-ch21` |
| ORMs and the data layer | `JCBngkqHfm8px9ztrPNDPY` | databases ch 1 (chapter 2), 2 (3), 13 (8), 17 (6), 19 (4, 5) and 25 (1); geo-apps ch 13 (7); engineering ch 9 (9) | `course-databases`, `course-geo-apps`, `course-engineering` |

**MARS workflows → children of the methane campaign.** Both are GeoStack code (geotoolz, pipekit, radtrax, plumax) on a methane example; they become pages under Sources, after `campaign_methane.md`, once generalised: no MARS notification flow, watchlist contents, promotion process, table names or figures from the production database ([](#am-left)).
The campaign's phases link to them as worked answers: training answers the reference-labels and better-detector phases, monitoring the watch-known-sites phase, and the persistence sketch the reprocessing phase.

| Doc | Source | File | Label |
| --- | --- | --- | --- |
| MARS daily monitoring | `5WrGBjV8c63cwqdcCtFQHa` | `docs/applications/campaign_methane_monitoring.md` | `campaign-methane-monitoring` |
| MARS training | `U6h8ZKjm2gbRALezyjP4zm` | `docs/applications/campaign_methane_training.md` | `campaign-methane-training` |

Each sketch keeps its status markers and its pin list, re-checked at the commit the page is written from; the gaps it lists link the issues under the records-and-provenance epic (#426) rather than repeating them.

**Schema and data layer → the geoapps repository.** geoapps#1 decided that geoapps-db is the base, and geoapps keeps its tables in `docs/design/03-data-model.md`.
The two docs go there, not here; what is already in geoapps-db's code and in geoapps#2–#9 is dropped. The two pieces first meant to be kept were already there in another form (the migration acceptance test is geoapps' gate A1; labels are append-only and a verdict locks its detection), so geoapps' data model instead gains a section that maps the drafts to what it has and lists three planned additions: a source's discovery detection, why a look was invalid, and the notification state machine.
`docs/design/geoapps_methane_schema.md`, a copy of 7 Dec 2026 that lacks the overpass and watch-area tables, is cut to a short page that points to the geoapps data model, so that one copy of the schema exists.

| Doc | Source | Goes to |
| --- | --- | --- |
| PostgreSQL schema | `VzwJFpquPrwpcGjAz7rjTg` | geoapps, `docs/design/03-data-model.md` |
| Data layer (ORM) | `WgpCMKmJwKM3vEwB6n6JqX` | geoapps, its design docs, next to the data model |

(am-left)=
### What stays behind, and why

- **Already on this site in another form:** Threads, Processes, Async (the parallelism page), the carrier docs (the carrier background pages), the neural-fields research (the neural fields design page), the geo data stack and pipekit reports (the reports), and the radtrax, pipekit and benchmarks drafts (their pages under GeoModels and Reports).
- **Superseded:** the October geo-apps design plan (replaced by "geoapps: what to own, what to borrow").
- **Not about GeoStack:** recipes, household projects, and hiring documents. They are never migrated.
- **Internal data:** the non-detection case study (`FoS6g8RkdiMwC9w8Yobczh`) is built on a snapshot of the MARS production database, with its table names and queries; it does not go on a public site.
  The same holds for the MARS workflow docs of group H as they stand: they go on the site only in the generalised form AM-D7 describes, and their MARS-specific versions stay as artifacts.
- **A whiteboard:** the learned-background whiteboard (`A6rgrgvXcoVSo4RWLmbBMJ`) keeps its notes in the artifact's database, not on a page; it stays where it is.

(am-differs)=
## What differs from the courses migration

- **Interactive lists become static, grouped lists.** The problem bank filters 96 problems by module, subfield, kind and level in the browser; its page lists them by module, each with its level, subfield and kind, and its coverage matrix becomes a live figure ([](#am-decisions) AM-D2).
- **Docs convert from their Markdown export,** as the geoapps pages did: export the tab as Markdown, add frontmatter, a label per section and the Sources note, and turn claude.ai links into site links.
- **The generators are not in the repository.** The converters used so far are one-off scripts; the rules they follow are in the courses plan ([](xref:geoknowledge#cm-convert)), and a new page may be converted by hand or by a new script, as long as the checks of [](xref:geoknowledge#cm-per-page) pass.

(am-prs)=
## Pull requests

| PR | Contents | Base |
| --- | --- | --- |
| 1 | this plan, the problem bank, the operator gap list | `main` |
| 2 | the extreme events framework (six pages) | PR 1 |
| 3 onwards | one per group C to G, each after a go-ahead | the previous one, or `main` |
| H | one per target: the course chapters, the two campaign pages, and a geoapps PR for the schema and data layer, each after a go-ahead | `main` (the geoapps PR on geoapps' `main`) |

(am-decisions)=
## Decisions

| Id | Decision | Status |
| --- | --- | --- |
| AM-D1 | Every rule of the courses migration holds here; this page records only what differs | decided 8 Dec 2026 |
| AM-D2 | An interactive filter over a list becomes the list, grouped by its first filter, with the other filters as labels on each item | decided 8 Dec 2026 |
| AM-D3 | The extreme events framework is a Design group in its own folder, in the source's page order | decided 8 Dec 2026 |
| AM-D4 | An artifact is left behind when a site page already says what it says; the site page's Sources note names it | decided 8 Dec 2026 |
| AM-D5 | An explainer goes to the section it explains: a derivation a GeoModels library implements becomes that library's page, a primer becomes a child of its lens | decided 8 Dec 2026, closes AM-Q2 |
| AM-D6 | A concept doc whose subject a course chapter already covers folds into that chapter (its running example, exercises and framing), and becomes a new elective only where no chapter covers it | decided 11 Dec 2026 |
| AM-D7 | A workflow doc written for MARS becomes a child of the methane campaign only once generalised: GeoStack code on a methane example, without MARS's operational flow, watchlist, table names or production figures | decided 11 Dec 2026 |
| AM-D8 | Design that belongs to one application (geoapps' schema and data layer) lives in that application's repository; this site keeps a pointer, not a copy | decided 11 Dec 2026 |

(am-open)=
## Open questions

| Id | Question | Recommendation |
| --- | --- | --- |
| AM-Q1 | Do the DPA and R-series docs join the knowledge base, or stay behind? | decide when group C starts |

(am-status)=
## Status

| Page | PR | Status |
| --- | --- | --- |
| This plan | #396 | in review |
| Problem bank | #396 | in review |
| Operator gap list | #396 | in review |
| Extreme events framework (6 pages) | #397 | in review |
| Knowledge base | | waiting for a go-ahead |
| Methane explainers (6 pages) | #398 | in review |
| Maths explainers (4 pages) | #399 | in review |
| Design docs | | waiting for a go-ahead |
| pipekit rollouts | | waiting for a go-ahead |
| Records and provenance concepts → databases, orchestration, geo-apps and engineering chapters | #435 | in review |
| Orchestration elective: pipelines that read their own records | #435 | in review |
| Methane campaign: the monitoring flow | #436 | in review |
| Methane campaign: training and release | #436 | in review |
| Schema and data layer → geoapps (and the pointer here) | #436, geoapps#10 | in review |
