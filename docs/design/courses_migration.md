---
title: "Migrating the courses into the docs"
subtitle: "Design · working page · the GeoStack courses, campaigns and their design pages, moved from artifacts into MyST the way the lenses were"
short_title: "Courses migration"
description: "The plan for moving the GeoStack courses hub, the thirteen courses, the capstone bank, the three campaigns, the tech stack page and the two geoapps design docs from claude.ai artifacts into native MyST pages. Where each page goes, the page format the lenses set, how each kind of source element converts, the order of the pull requests, and a status table every pull request updates, so that any agent can pick the work up."
date: 2026-12-07
---

+++ {"part": "abstract"}

The GeoStack courses, their campaigns and two geoapps design docs exist today as HTML artifacts and Claude Docs on claude.ai.
This page plans moving 21 of them into native MyST pages on this site, in the format the five lenses set when they were moved.
It fixes where each page goes, the page format, how each kind of source element converts, the order of the pull requests, and what counts as done.
The status table at the end is the single record of progress: every pull request in the migration updates it.

+++

:::{important} TL;DR
- **21 pages:** the courses hub, 13 courses, the capstone bank, 3 campaigns, the tech stack, and 2 geoapps design docs. Nothing else from the hub's "Docs and notes" list moves in this round.
- **Native MyST, like the lenses:** frontmatter, an abstract, figures rebuilt from `docs/assets/geostack.css`, dollar maths, code sketches, and a "Sources and status" dropdown. No embedded original HTML.
- **One page per course**, its chapters as sections of that page.
- **Campaigns live under Applications**, as children of the application they work through; the capstone bank stays under Courses and links to them.
- **Six pull requests:** the hub and one course first as the pattern check, then one per course layer, then the campaigns, then the design pages.
- **Any agent can continue** from the status table in [](#cm-status) and the checklist in [](#cm-per-page).
:::

(cm-scope)=
## Scope

### What moves

| Group | Pages |
| --- | --- |
| Courses | the hub, 13 courses, the capstone bank |
| Applications | the methane, land extremes and ocean surface campaigns |
| Design | the tech stack page, "geoapps: what to own, what to borrow", "Methane campaign: PostgreSQL schema" |

### What does not move in this round

The hub's "Docs and notes" section lists about thirty further design docs, notes and explainers.
Some are already on this site (the geo pipeline, object storage, databases and catalogs, backends and APIs, the JVP and VJP explainer, kinds and roles, the product catalog, missing operators, probabilistic numerics).
The rest (the knowledge base, meshax, the interpolation package, the filterax and vardax realignment, the maths curriculum notes, the notation guide, kernels to attention, Navier–Stokes nine ways, dimensionality reduction, the persistency point process, and the superseded application drafts) stay as artifacts for now.
A migrated page may link to the first group; it does not link to the second (see [](#cm-links)).

(cm-toc)=
## Where each page goes

The new pages slot into the existing contents as below; everything not marked is unchanged.

```text
Home · Why · Overview · Examples
Lenses                                  unchanged
Courses                                 new section, after Lenses
├─ GeoStack courses                     course_hub.md
├─ Foundations
│   ├─ 1 · Maths for Earth scientists   course_maths.md
│   └─ 2 · Geospatial foundations       course_geospatial.md
├─ Theory
│   ├─ 3 · Operators                    course_operators.md
│   ├─ 4 · Numerical methods            course_numerical_methods.md
│   ├─ 5 · Mathematical modelling       course_modelling.md
│   └─ 6 · Scientific ML                course_scientific_ml.md
├─ Computing
│   ├─ 7 · Data structures              course_data_structures.md
│   ├─ 8 · Algorithms                   course_algorithms.md
│   ├─ 9 · Databases                    course_databases.md
│   ├─ 10 · Orchestration               course_orchestration.md
│   └─ 11 · Engineering                 course_engineering.md
├─ Delivery
│   ├─ 12 · Visualisation and communication   course_visualisation.md
│   └─ 13 · Geo-apps and serving        course_geo_apps.md
└─ Capstone bank                        course_capstone_bank.md
Applications
├─ Application stack
│   ├─ Sources
│   │   └─ Methane campaign             campaign_methane.md
│   ├─ Ocean surface
│   │   └─ Ocean surface campaign       campaign_ocean_surface.md
│   ├─ Sensor fusion
│   ├─ Land extremes
│   │   └─ Land extremes campaign       campaign_land_extremes.md
│   └─ Calibration
└─ GeoBench
GeoModels                               unchanged
Design
├─ Tech stack                           tech_stack.md, first in Design
├─ … the existing pages
├─ geoapps                              new group
│   ├─ What to own, what to borrow      geoapps_own_or_borrow.md
│   └─ Methane campaign: PostgreSQL schema   geoapps_methane_schema.md
├─ Courses migration                    this page
└─ Decisions
```

Course pages live in `docs/courses/`, campaigns in `docs/applications/`, and the three design pages in `docs/design/`.

**Every file name is unique across the whole site.**
MyST builds a page's address from its file name alone, not its folder, so `docs/courses/numerical_methods.md` would collide with the numerical-methods lens.
That is why course files start `course_` and campaign files `campaign_`.

(cm-inventory)=
## The sources

Each row is one page: its source, its file and its label.
The source column gives each artifact's id, the last part of its claude.ai address; only the owner's sessions can open it.
A Claude session reads an HTML artifact with the artifact tools (`read_artifact` with that id) and a Claude Doc with the docs tools; any other agent asks the owner for an export.
The sources keep changing until their page is merged; read the source again when you start a page, not from an old copy.

| # | Page | Source | File | Label |
| --- | --- | --- | --- | --- |
| — | GeoStack courses (hub) | artifact `PmWFxg1fYgtjp4h7TF7k3j` | `docs/courses/course_hub.md` | `course-hub` |
| 1 | Maths for Earth scientists | artifact `V3KUdgGNXBDWM4bCJzo5rw` | `docs/courses/course_maths.md` | `course-maths` |
| 2 | Geospatial foundations | artifact `RFu4cmgeY7MGtozHDMZTnq` | `docs/courses/course_geospatial.md` | `course-geospatial` |
| 3 | Operators | artifact `7u4nRj88Fex5CsQcXfcH5Q` | `docs/courses/course_operators.md` | `course-operators` |
| 4 | Numerical methods | artifact `4baQ7qLFadxRG24uP6yrTX` | `docs/courses/course_numerical_methods.md` | `course-numerical-methods` |
| 5 | Mathematical modelling | artifact `4efaj53LEDS1j92HRQfC9z` | `docs/courses/course_modelling.md` | `course-modelling` |
| 6 | Scientific ML | artifact `YYDSBLdR3yuAcmpZdDkPxQ` | `docs/courses/course_scientific_ml.md` | `course-scientific-ml` |
| 7 | Data structures | artifact `VewkRkqo6HDYwNLYnD7mMC` | `docs/courses/course_data_structures.md` | `course-data-structures` |
| 8 | Algorithms | artifact `EXGawGw882oJEVJFxX2qC1` | `docs/courses/course_algorithms.md` | `course-algorithms` |
| 9 | Databases | artifact `BsK3TV9DExTvuL6RmXyPtW` | `docs/courses/course_databases.md` | `course-databases` |
| 10 | Orchestration | artifact `AsmkdTBNwVDKtQGyK18z7L` | `docs/courses/course_orchestration.md` | `course-orchestration` |
| 11 | Engineering | artifact `9wkjDrbNjsTK7ES6ESMgLw` | `docs/courses/course_engineering.md` | `course-engineering` |
| 12 | Visualisation and communication | artifact `6HJqJizAZgpWomedYbrArN` | `docs/courses/course_visualisation.md` | `course-visualisation` |
| 13 | Geo-apps and serving | artifact `78BD42Eq4TcYrrrT78QC2R` | `docs/courses/course_geo_apps.md` | `course-geo-apps` |
| — | Capstone bank | artifact `KQ1oZ1ZKCgSDbh3tLroZ8B` | `docs/courses/course_capstone_bank.md` | `course-capstone-bank` |
| — | Methane campaign | artifact `YVpp6tH2WbDbnQir5bd5Vr` | `docs/applications/campaign_methane.md` | `campaign-methane` |
| — | Land extremes campaign | artifact `MXTxPvKRU2TUWL1AZ3JyTy` | `docs/applications/campaign_land_extremes.md` | `campaign-land-extremes` |
| — | Ocean surface campaign | artifact `Xc9hQkHF1QobbkYKBiuxbX` | `docs/applications/campaign_ocean_surface.md` | `campaign-ocean-surface` |
| — | Tech stack | artifact `5q3419A1urWEh2VvZPF64C` | `docs/design/tech_stack.md` | `design-tech-stack` |
| — | geoapps: what to own, what to borrow | Claude Doc `EUEBjMSh2PVn9dys6JYKhX` | `docs/design/geoapps_own_or_borrow.md` | `design-geoapps` |
| — | Methane campaign: PostgreSQL schema | Claude Doc `ead6bd49-471e-4122-8c9b-fac939add8db` | `docs/design/geoapps_methane_schema.md` | `design-geoapps-schema` |

The ids are written as code, not as links, for the reason in [](#cm-links).

(cm-format)=
## The page format

The format is the one the lenses set; [Data levels](#lens-data-levels) and [Storage formats](#bg-storage-formats) are the models to copy.

### Frontmatter

```yaml
---
title: "Operators"
subtitle: "GeoStack · course 3 of 13 · 4 December 2026"
short_title: "3 · Operators"
description: "<the source's one-paragraph lead, as plain text>"
label: "course-operators"
date: "2026-12-04"
---
```

| Kind | `subtitle` | `short_title` |
| --- | --- | --- |
| Course | `GeoStack · course n of 13 · <date>` | `n · <name>` |
| Hub, capstone bank | `GeoStack · courses · <date>` | `GeoStack courses`, `Capstone bank` |
| Campaign | `GeoStack · campaign · <date>` | `<application> campaign` |
| Design page | `Design · working page · <one-line gloss>` | its short name |

The date is the date the source was last changed, as the source shows it; the numbering of the courses is the hub's, foundations first.

### Body

1. **Abstract:** a `+++ {"part": "abstract"}` block that repeats the description, with links where it names another page.
2. **TL;DR:** an `{important}` admonition of three to six bullets, if the source has a summary box.
3. **Running example:** a `{admonition}` of class `seealso` with the example's table of quantities, if the source has one.
4. **Sections:** one `##` per section of the source, in the source's order, each preceded by a label `(<page-label>-<slug>)=`.
5. **Sources and status:** a closing `{admonition}` of class `dropdown`, saying which artifact the page came from and its date, what was checked and against what, and what was left out in conversion.

### Writing rules

- One sentence per line; no hard wrapping.
- Maths in dollar maths, display equations one per block; the role colours use the site macros (`\rIn`, `\rExt`, `\rPar`, `\rCon`, `\rSta`, `\rEst`, `\rOut` in `myst.yml`).
- None of the macros that break on a phone: `\!`, `\,`, `\;`, `\quad`, `\qquad`, `\boxed`, `\big`, `\tfrac`, `\cdots`.
- No Unicode maths in prose or figures; Unicode equations belong only in the comments of code sketches.
- Code follows the `style-code-sketch` standard, with the status markers and shape comments it asks for.
- Never mark a name `today` without finding it in the capability indexes at the current pins; a name that was not checked is `not pinned`.
- Citations go into `references.bib` and are cited with `[@key]`.

(cm-convert)=
## Converting each kind of source element

The sources share a small set of building blocks; each converts the same way on every page.

| Source element | Becomes |
| --- | --- |
| A section heading | a `##` with a label |
| A chapter card (courses) | a `###` per chapter, labelled `<page-label>-ch<n>`, with the card's fields in a fixed order: the question, the topics, the maths, the code, the GeoStack link, the capstone row |
| A long card body | the first two fields in the open, the rest in a `{dropdown}` |
| A diagram drawn in HTML or SVG | a live figure: a `{div}` of class `gs-figure`, labelled `(fig-<page-label>-n)=`, built from the classes in `geostack.css` |
| A diagram that holds maths | the same, with the maths in nested MyST `{div}` blocks, because raw HTML cannot hold maths |
| A table | a Markdown table; a table wider than a phone is split, or its last columns go into a dropdown |
| A phase switcher (campaigns) | a `{tab-set}` with one `{tab-item}` per phase |
| A filter or toggle (course lists) | dropped; everything is shown |
| The ocean campaign's "Build an experiment" card | a static table of its axes (variables, retrievals, sensors, physics) and its preset experiments |
| A link to another migrated page | a cross-reference by label, `[text](#label)` |
| A link to this site (`jejjohnson.github.io/geostack/…`) | a cross-reference by label |
| A link to an artifact not migrated | removed from the text; named in the Sources dropdown |
| SQL (the schema doc) | copied verbatim from the tested version, in `sql` code blocks |

### Styles

- Reuse the shared kit first: `gs-flow`, `gs-step`, `gs-arrow`, `gs-join`, `gs-split`, `gs-pair`, `gs-badge`, `gs-chip`, the legend and the shelf colours.
- New classes get one prefix per family, in their own commented section of `geostack.css`: `gs-co-` for the courses (hub layers, chapter lists, ownership tables), `gs-cp-` for the campaigns (phase grid, course rows), `gs-ts-` for the tech stack, `gs-ga-` for the geoapps pages.
- Colours come from the theme's tokens, so every figure reads in both light and dark.
- Nothing may be wider than the page on a 390 px phone.

(cm-links)=
### Links

A link on a published page must work for every reader.
So a page links to other pages of this site, to public URLs and to GitHub, and never to a claude.ai artifact: those open only for their owner.
An artifact the source links to but that has not moved is named, without a link, in the Sources dropdown.
When it moves later, its new page gets the cross-references.

(cm-per-page)=
## Doing one page

1. Read this page and the status table; take the next page in the current pull request.
2. Read the source in full, and note its sections, figures, interactive parts and outgoing links.
3. Write the frontmatter, the abstract and the section headings with their labels, mirroring the source's order.
4. Convert the prose, then the tables, then the maths, then the code sketches.
5. Rebuild the figures, adding CSS only under the page family's prefix.
6. Turn the links into cross-references by label, by the rules in [](#cm-links).
7. Add the page to the `toc` in `myst.yml` at its place in [](#cm-toc).
8. Write the Sources and status dropdown.
9. Run the checks below and fix every finding.
10. Update the status table on this page in the same pull request.

### Checks

```bash
# the site builds; read the warnings for the new pages and fix each one
uv run --group docs myst build --html

# no banned macros on the new pages
grep -nE '\\(!|,|;|quad|qquad|boxed|big|tfrac|cdots)' docs/courses/*.md docs/applications/campaign_*.md

# no claude.ai links on the new pages
grep -n 'claude\.ai' docs/courses/*.md docs/applications/campaign_*.md
```

Then look at each new page in `make docs-serve`, light and dark, at desktop width and at 390 px, against the source side by side: every section, figure and table of the source is there or is listed as left out in the Sources dropdown.

(cm-prs)=
## Pull requests

Each pull request has its own branch from `main`, a title that passes the Conventional Commits check, and a description that lists its pages as a checklist.
The first is a pattern check: review it before the rest start, since every later page copies its decisions.

| PR | Branch | Pages | Title |
| --- | --- | --- | --- |
| 0 | `docs/courses-migration-plan` | this page | `docs(design): plan the courses migration` |
| 1 | `docs/courses-hub` | hub, 2 · Geospatial foundations, the Courses section in the toc | `docs(courses): add the courses hub and the geospatial course` |
| 2 | `docs/courses-foundations-theory` | 1 · Maths, 3 · Operators, 4 · Numerical methods, 5 · Mathematical modelling, 6 · Scientific ML | `docs(courses): add the foundations and theory courses` |
| 3 | `docs/courses-computing` | 7 to 11 | `docs(courses): add the computing courses` |
| 4 | `docs/courses-delivery` | 12, 13, the capstone bank | `docs(courses): add the delivery courses and the capstone bank` |
| 5 | `docs/campaigns` | the three campaigns | `docs(applications): add the methane, land extremes and ocean campaigns` |
| 6 | `docs/design-tech-stack-geoapps` | tech stack, the two geoapps pages | `docs(design): add the tech stack and the geoapps pages` |

Pull requests 2 to 6 depend only on 1, so they can run in parallel once it is merged.
A cross-reference to a page that lands in a later pull request is written as plain text with a `TODO(cm)` comment, and that later pull request turns it into a link.

(cm-decisions)=
## Decisions

| ID | Decision | Status |
| --- | --- | --- |
| CM-D1 | One page per course; chapters are sections of it, not pages, since a chapter is a card, not a text | decided 7 Dec 2026 |
| CM-D2 | Campaigns live under Applications, each a child of the application it works through; the capstone bank stays under Courses | decided 7 Dec 2026 |
| CM-D3 | The existing Sources, Land extremes and Ocean surface pages stay as they are in this round, beside their campaigns | decided 7 Dec 2026 |
| CM-D4 | Interactive parts become static, or a `{tab-set}` where they switch between views; the original HTML is not kept beside the page | decided 7 Dec 2026 |
| CM-D5 | Lenses and courses that share a subject are cross-linked, not merged: numerical methods, mathematical modelling and scientific ML each have both, and the data-engineering lens is split across the five computing courses | decided 7 Dec 2026 |
| CM-D6 | Only the 21 pages in [](#cm-inventory) move in this round | decided 7 Dec 2026 |
| CM-D7 | No page links to a claude.ai artifact | decided 7 Dec 2026 |
| CM-D8 | Course and campaign files carry a `course_` or `campaign_` prefix so that no address collides | forced: MyST addresses come from file names |

(cm-open)=
## Open questions

| ID | Question | Recommendation |
| --- | --- | --- |
| CM-Q1 | Merge the Sources, Land extremes and Ocean surface pages into their campaigns, or trim them to the parts the campaigns do not cover | trim, after pull request 5: the application pages keep the method ladders, the campaigns the phases |
| CM-Q2 | Generate the tech stack page from the submodules, as the capability indexes are, rather than converting it by hand | yes, once the page format is settled: its table of libraries, versions and imports goes stale with every pin |
| CM-Q3 | Commit the methane schema's SQL files and test that they load, so the design page cannot drift from working SQL | yes, but in the repository that will own geoapps, not here: geostack has no package |
| CM-Q4 | Keep an "Open the full page" link to the original HTML for the interactive parts, as some design pages do | no, unless the static version of the ocean experiment card loses something a reader needs |

(cm-status)=
## Status

Update this table in every pull request of the migration: the pull request number when it opens, and the status when it merges.

| Page | PR | Status |
| --- | --- | --- |
| This plan | #385 | in review |
| GeoStack courses (hub) | 1 | not started |
| 2 · Geospatial foundations | 1 | not started |
| 1 · Maths for Earth scientists | 2 | not started |
| 3 · Operators | 2 | not started |
| 4 · Numerical methods | 2 | not started |
| 5 · Mathematical modelling | 2 | not started |
| 6 · Scientific ML | 2 | not started |
| 7 · Data structures | 3 | not started |
| 8 · Algorithms | 3 | not started |
| 9 · Databases | 3 | not started |
| 10 · Orchestration | 3 | not started |
| 11 · Engineering | 3 | not started |
| 12 · Visualisation and communication | 4 | not started |
| 13 · Geo-apps and serving | 4 | not started |
| Capstone bank | 4 | not started |
| Methane campaign | 5 | not started |
| Land extremes campaign | 5 | not started |
| Ocean surface campaign | 5 | not started |
| Tech stack | 6 | not started |
| geoapps: what to own, what to borrow | 6 | not started |
| Methane campaign: PostgreSQL schema | 6 | not started |
