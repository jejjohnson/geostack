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
- **21 pages and a glossary:** the courses hub, 13 courses, the capstone bank, 3 campaigns, the tech stack, and 2 geoapps design docs, plus one glossary page for their shared vocabulary. Nothing else from the hub's "Docs and notes" list moves in this round.
- **Native MyST, like the lenses:** frontmatter, an abstract, dollar maths, code sketches, and a "Sources and status" dropdown. No embedded original HTML page.
- **Figures at artifact quality, drawn once:** live figures in HTML, as the lenses have, as detailed as the artifact's. A figure has one home page; every other page links to it or embeds it, and never redraws it ([](#cm-figures)).
- **As much MyST as the content allows:** a MyST element wherever one carries the meaning (definitions, algorithms, exercises, glossary terms, labelled equations, tabs, cards, includes), and raw HTML only inside live figures ([](#cm-myst)).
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
├─ Capstone bank                        course_capstone_bank.md
└─ Glossary                             course_glossary.md, new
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
Text that several course pages share word for word lives in `docs/courses/shared/`, which is not in the toc.
The glossary is the one page with no artifact behind it: it holds the course vocabulary, defined once (see [](#cm-myst)).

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

The format is the one the lenses set, with one change: MyST elements replace raw HTML everywhere but inside figures ([](#cm-myst)).
[Data levels](#lens-data-levels) and [Storage formats](#bg-storage-formats) are the models for everything else.

### Frontmatter

```yaml
---
title: "Operators"
subtitle: "GeoStack · course 3 of 13 · 4 December 2026"
short_title: "3 · Operators"
description: "<the source's one-paragraph lead, as plain text>"
label: "course-operators"
date: "2026-12-04"
keywords: ["operators", "composition", "methane"]
numbering:
  figure: true
  table: true
  equation: true
  code: true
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
- No Unicode maths in prose or figures: both use dollar maths, and Unicode equations belong only in the comments of code sketches.
- Code follows the `style-code-sketch` standard, with the status markers and shape comments it asks for.
- Never mark a name `today` without finding it in the capability indexes at the current pins; a name that was not checked is `not pinned`.
- Citations go into `references.bib` and are cited with `[@key]`.

(cm-figures)=
## Figures

The artifacts' figures are their strongest part, and the migration must not lose them.
They are rebuilt the way the lenses rebuilt theirs: as live figures in the page, written in HTML and styled by `docs/assets/geostack.css`, so they are part of the page itself and readable by search, print and readers without JavaScript.
Five rules hold for every figure on a migrated page.

1. **Artifact quality.** A figure keeps the artifact's layout, colours and detail; a figure that comes out simpler than its source is not finished.
2. **Labelled and captioned.** Every figure is a `{div}` of class `gs-figure` with a label `fig-<page label>-<name>`, named rather than numbered so that it survives reordering, and a caption in a nested `{div}` of class `gs-figcap` that says what to look at.
   Live figures are not numbered, so a cross-reference to one writes its own text: `[the six phases](#fig-campaign-methane-phases)`.
3. **Drawn once.** A figure has one home: the page that owns its idea.
   Every other page links to it, or shows it inline with `{embed}`, which copies the figure from its home at build time; no page redraws a figure.
   A figure already on the site, such as the data-levels ladder of the [data levels lens](#lens-data-levels), is embedded as it is.
4. **Registered.** The figure register in [](#cm-figure-register) lists each shared figure, its home and the pages that use it; a pull request that adds a figure checks the register first and adds its row.
5. **Static.** A live figure has no script; what the artifact made interactive becomes static, by the rules in [](#cm-convert).

Raw HTML in a page keeps only `div`, `span`, `a` and `img` with their classes (and a few plain tags such as `table`, lists and `details`); `svg`, `math` and `foreignObject` are dropped without a warning.
So a figure the artifact drew in SVG, such as a running-example scene, is not a live figure: it becomes an SVG file in `docs/images/<page file name>/`, shown with a numbered `{figure}`.
The file is standalone (its own fonts and colours, light and dark under `prefers-color-scheme`), its maths labels are SVG text with `tspan` sub- and superscripts, and it is home to itself like any other figure.
The first example is the [altimetry scene](#fig-course-geospatial-scene).

### How a figure is built

```markdown
(fig-campaign-methane-phases)=
::::{div}
:class: gs-figure

<div class="gs-flow gs-cp-phases" aria-label="The six phases of the methane campaign">
<div class="gs-step gs-step-data"><span class="gs-name">Explore</span> …</div>
<div class="gs-arrow"><span class="gs-arrow-label">labelled scenes</span></div>
…
</div>

:::{div}
:class: gs-figcap
The six phases of the methane campaign, each with its data, model, pipeline and app.
:::
::::
```

```markdown
:::{embed} #fig-campaign-methane-phases
:::
```

- **Raw HTML cannot hold maths**, so a figure with maths is written as nested `{div}`s whose text sits in paragraphs of `{span}` roles, as the lens figures do; `display: contents` on `.gs-figure p` lets those spans lay out as if the paragraph were not there.
- **Reuse the shared kit first:** `gs-flow`, `gs-step`, `gs-arrow`, `gs-join`, `gs-split`, `gs-pair`, `gs-badge`, `gs-chip`, the legend and the shelf colours.
- **New classes** get one prefix per family, in their own commented section of `geostack.css`: `gs-co-` for the courses (hub layers, chapter lists, ownership tables), `gs-cp-` for the campaigns (phase grid, course rows), `gs-ts-` for the tech stack, `gs-ga-` for the geoapps pages.
- **Colours** are the tokens of `geostack.css`, which are redefined under `html.dark`, so every figure reads in both themes.
- **Width:** a figure fits a 390 px phone; one that cannot scrolls sideways inside a `gs-scroll` wrapper, never the page.

Checked with mystmd 1.15: a labelled live figure resolves as a cross-reference and `{embed}` copies it onto another page with its HTML and maths intact.

(cm-figure-register)=
### Figure register

Shared figures expected from a first reading of the sources; each pull request confirms its rows against the sources and adds the ones it finds.

| Figure | Home | Used by |
| --- | --- | --- |
| The data levels, L0 to L5 | [Data levels](#lens-data-levels) (exists) | the hub (embeds `fig-lens-data-levels-3`), every course's "where it acts" section |
| The role ladder | [The role ladder](#bg-role-ladder) (exists) | the hub; Engineering links it, and its table adds a Permian example per rung |
| The ten GeoStack steps, each owned by a course | the hub | the computing courses |
| The course map: four layers, thirteen courses | the hub, [`fig-course-hub-set`](#fig-course-hub-set) (exists) | the capstone bank |
| The altimetry scene: orbit, range, heights, swath, time, grid | Geospatial foundations, [`fig-course-geospatial-scene`](#fig-course-geospatial-scene) (exists) | the ocean surface campaign, if its own scene does not cover altimetry |
| The six campaign phases, one row per course | the capstone bank, [`tbl-course-capstone-bank-format`](#tbl-course-capstone-bank-format) (exists, a table) | the three campaigns, every course's capstone section |
| A heat report: return-level map, return-level plot, fan chart, three readers | Visualisation, [`fig-course-visualisation-scene`](#fig-course-visualisation-scene) (exists) | the land extremes campaign (embedded) |
| The methane scene in cross-section: reservoir, well, plume, sunlight, satellite, overpasses | Maths for Earth scientists, [`fig-course-maths-scene`](#fig-course-maths-scene) (exists) | Operators and Mathematical modelling (embedded: their sources drew the same scene); Data structures, Orchestration, the methane campaign (embedded) |
| The Gulf Stream in plan view: rings, model box, tracks and swath, forecast, adjoint | Numerical methods, [`fig-course-numerical-methods-scene`](#fig-course-numerical-methods-scene) (exists) | the ocean surface campaign, if its own scene does not cover the model |
| SSH mapping in panels: tracks, three methods, the map, its uncertainty, scores | Scientific ML, [`fig-course-scientific-ml-scene`](#fig-course-scientific-ml-scene) (exists) | GeoBench pages, the ocean surface campaign |
| The seam: what geoapps owns and what it borrows | geoapps: what to own, what to borrow, [`fig-design-geoapps-seam`](#fig-design-geoapps-seam) (exists) | none yet |
| The eight Postgres schemas of the methane campaign | the methane schema page, [`fig-design-geoapps-schema-schemas`](#fig-design-geoapps-schema-schemas) (exists) | none yet |
| The stack's six layers, each library coloured by status | the tech stack, [`fig-design-tech-stack-layers`](#fig-design-tech-stack-layers) (exists, a live figure) | none yet |
| The methane data model: scenes to retrievals, plumes, sources, facilities, owners | Data structures, [`fig-course-data-structures-scene`](#fig-course-data-structures-scene) (exists) | Databases, the PostgreSQL schema page |
| Heat extremes across Spain: stations on a gridded field, a moved station, a summer of maxima | Databases, [`fig-course-databases-scene`](#fig-course-databases-scene) (exists) | the land extremes campaign (embedded); Visualisation |
| Mediterranean marine heatwaves: SST with clouds, one cell against its climatology, tracked events | Algorithms, [`fig-course-algorithms-scene`](#fig-course-algorithms-scene) (exists) | the ocean surface campaign |
| The methane pipeline: triggers, a scheduler, four lanes | Orchestration, [`fig-course-orchestration-scene`](#fig-course-orchestration-scene) (exists) | the methane campaign (embedded) |
| A sensor-fusion library: EMIT and Sentinel-2, operators with adjoints, the package | Engineering, [`fig-course-engineering-scene`](#fig-course-engineering-scene) (exists) | none yet |
| The ocean surface state: mixed layer, fronts, eddies, the sensors above | the ocean surface campaign, [`fig-campaign-ocean-surface-physics`](#fig-campaign-ocean-surface-physics) (exists) | none yet; the campaign embeds the Geospatial, Numerical methods, Scientific ML, Algorithms and Engineering scenes |
| Each campaign at a glance: six phases left to right | each campaign, `fig-campaign-<name>-runex` (exists) | the capstone bank links them |
| How a Spanish heatwave forms | the land extremes campaign, [`fig-campaign-land-extremes-physics`](#fig-campaign-land-extremes-physics) (exists) | none yet |
| The geoapps platform: a browser reading storage directly, a thin API, identity, PostGIS, six apps | Geo-apps and serving, [`fig-course-geo-apps-scene`](#fig-course-geo-apps-scene) (exists) | the three campaigns (embedded); not the geoapps design page, whose figure is a different one: the seam between what we own and what we borrow |

(cm-myst)=
## Using MyST to the full

Each page uses the MyST element that carries its meaning, and raw HTML appears only inside live figures.
Every element below was checked to build with mystmd 1.15.

| Element | Used for |
| --- | --- |
| Frontmatter `numbering` | figures, tables, equations and code blocks numbered on every page |
| Frontmatter `keywords` | the page's subjects, for search |
| `abbreviations` in `myst.yml` | acronyms used across pages (IME, CSF, STAC, COG, GSD, SSH), expanded on hover; a page's own go in its frontmatter |
| `+++ {"part": "abstract"}` | the abstract |
| Cross-references `[](#label)` | every link inside the site, with numbered text and a hover preview |
| `{embed}` | showing a figure, table or block from its home page |
| `{include}` | text several pages share word for word, kept in `docs/courses/shared/`; text that differs per course is written per page |
| Labelled equations, `$$ … $$ (eq-…)` | every display equation another sentence refers to |
| `{prf:definition}`, `{prf:theorem}`, `{prf:algorithm}`, `{prf:example}` | definitions, results, algorithms and worked examples, labelled and numbered |
| `{exercise}` with `{solution}` (class `dropdown`) | a course's exercises and capstone tasks, numbered and referable |
| `{glossary}` and `{term}` | the course vocabulary, defined once on the glossary page and linked wherever it is used |
| `{list-table}`, `{csv-table}`, `{table}` | tables with a caption and a label; a long generated table can be a CSV file |
| `{code-block}` with `:caption:`, `:label:`, `:emphasize-lines:` | code sketches that the text refers to |
| `{tab-set}` with `{tab-item}` | one thing in several forms: pandas, DuckDB and SQL side by side; a synthetic twin and the real data |
| `{grid}` with `{card}` and `:link:` | a few short tiles, such as a course's companions; a list of courses or of anything with more than a line to say is a run of `###` sections instead, each heading linking to its page, as on the [hub](#course-hub-courses) |
| `{toc}` | the hub's lists of pages, drawn from the toc instead of written by hand |
| `{button}` | a call to action, such as "start the course" |
| Admonitions: `important`, `seealso`, `note`, `warning`, `{dropdown}` | the TL;DR, the running example, side notes, pitfalls, long detail |
| `{aside}` | a margin note that the main text does not depend on |
| `{div}` of class `gs-figure` | every figure drawn in HTML ([](#cm-figures)) |
| `{figure}` | an image or a plot saved as a file, numbered and captioned |
| `{mermaid}` | a small flow nobody would style, inside a `{figure}` |
| Roles `{abbr}`, `{kbd}`, `{sub}`, `{sup}`, `{si}`, `{cite:t}`, `{cite:p}` | inline abbreviations, keys, sub- and superscripts, units, citations |

Not used: `{anywidget}`, since figures stay in the page and need no script; `{iframe}`, since nothing is embedded from another site; `{code-cell}` and execution, since notebooks are not rendered into the site; and PDF or Typst exports, whose templates come from a server this build cannot always reach.

(cm-convert)=
## Converting each kind of source element

| Source element | Becomes |
| --- | --- |
| A section heading | a `##` with a label |
| A chapter card (courses) | a `###` per chapter, labelled `<page label>-ch<n>`, in the order the [geospatial course](#course-geospatial-how-to-read) set: a heading line (core or elective, the gist, the stages it serves), the lead, a definition list (builds on, concepts, trade-offs, geoscience, ML), a `{dropdown}` (toolbox, GeoStack, the other courses' chapters, across scales), the pitfall as a `{caution}`, and the build step as an `{exercise}` with its sketch as a folded `{solution}` |
| A definition, result or algorithm in a card | a `{prf:…}` block |
| A chapter's exercises and its capstone task | `{exercise}` blocks, solutions in `{solution}` dropdowns |
| A long card body | the first two fields in the open, the rest in a `{dropdown}` |
| A term used across courses | a `{term}` that links to the glossary |
| "How to read a chapter card", code conventions and other sections every course repeats | one `{include}` from `docs/courses/shared/`, if the text is the same in every course |
| A diagram drawn in HTML or SVG | a figure ([](#cm-figures)) |
| A diagram another page already draws | an `{embed}` of that page's figure |
| A table | a `{list-table}` or `{table}` with a caption and a label; one wider than a phone is split, or its last columns go into a dropdown |
| A tile grid of links | a `###` section per tile, its heading linking to the page; a `{grid}` of `{card}`s only for a few one-line tiles |
| A phase switcher (campaigns) | a `{tab-set}` with one `{tab-item}` per phase; a diagram that changed with the switch is drawn once per phase or once with every phase in it |
| The same operation in several tools | a `{tab-set}`, one tab per tool |
| A filter or toggle on a list of courses | dropped; the list is a grid and shows everything |
| The ocean campaign's "Build an experiment" card | a static table of its axes (variables, retrievals, sensors, physics) and its preset experiments, one `{tab-item}` per preset |
| A link to another migrated page | a cross-reference by label, `[text](#label)` |
| A link to this site (`jejjohnson.github.io/geostack/…`) | a cross-reference by label |
| A link to an artifact not migrated | removed from the text; named in the Sources dropdown |
| SQL (the schema doc) | copied verbatim from the tested version, in `{code-block}`s with captions and labels |

(cm-links)=
### Links

A link on a published page must work for every reader.
So a page links to other pages of this site, to public URLs and to GitHub, and never to a claude.ai artifact: those open only for their owner.
An artifact the source links to but that has not moved is named, without a link, in the Sources dropdown.
When it moves later, its new page gets the cross-references.

(cm-per-page)=
## Doing one page

1. Read this page and the status table; take the next page in the current pull request.
2. Read the source in full, and note its sections, figures, interactive parts, definitions, exercises, terms and outgoing links.
3. Check the figure register: which of the source's figures already have a home, and which this page will be home to.
4. Write the frontmatter, the abstract and the section headings with their labels, mirroring the source's order.
5. Convert the prose, then the tables, then the maths, then the code sketches, using the MyST elements in [](#cm-myst).
6. Build the figures this page is home to, adding CSS only under the family's prefix, and embed or link the rest; add their rows to the register.
7. Add new terms to the glossary and mark their uses with `{term}`.
8. Turn the links into cross-references by label, by the rules in [](#cm-links).
9. Add the page to the `toc` in `myst.yml` at its place in [](#cm-toc).
10. Write the Sources and status dropdown.
11. Run the checks below and fix every finding.
12. Update the status table on this page in the same pull request.

### Checks

```bash
# the site builds; read the warnings for the new pages and fix each one
uv run --group docs myst build --html

# no banned macros on the new pages
grep -nE '\\(!|,|;|quad|qquad|boxed|big|tfrac|cdots)' docs/courses/*.md docs/applications/campaign_*.md

# no claude.ai links on the new pages
grep -n 'claude\.ai' docs/courses/*.md docs/applications/campaign_*.md

# raw HTML lines: each must sit inside a gs-figure div
grep -nE '^\s*<(div|span|svg|table)' docs/courses/*.md docs/applications/campaign_*.md
```

Then look at each new page in `make docs-serve`, light and dark, at desktop width and at 390 px, against the source side by side: every section, figure and table of the source is there or is listed as left out in the Sources dropdown, every figure is as detailed as its source and reads in both themes, and nothing is wider than the phone.

Where the theme cannot be downloaded (`myst build --html` fetches it from `api.mystmd.org`), clone `myst-templates/book-theme` next to the repository, point `site.template` in `myst.yml` at it for the build only (`template: ../book-theme`, never committed), run `uv run --group docs myst build --html`, and serve `_build/html` with `python -m http.server`.
The theme loads KaTeX's stylesheet from a CDN; a headless browser without network shows every formula twice unless that request is served from a local copy of `katex@0.15.2`.

(cm-prs)=
## Pull requests

Each pull request has its own branch from `main`, a title that passes the Conventional Commits check, and a description that lists its pages as a checklist.
The first is a pattern check: review it before the rest start, since every later page copies its decisions, its styles and its first figures.

| PR | Branch | Pages | Title |
| --- | --- | --- | --- |
| 0 | `docs/courses-migration-plan` | this page | `docs(design): plan the courses migration` |
| 1 | `docs/courses-hub` | hub, 2 · Geospatial foundations, the glossary, the `gs-co-` styles, the Courses section in the toc | `docs(courses): add the courses hub and the geospatial course` |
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
| CM-D4 | Interactive parts become static; a switch between views becomes a `{tab-set}`; filters on lists are dropped; the original HTML page is not kept | decided 7 Dec 2026 |
| CM-D5 | Lenses and courses that share a subject are cross-linked, not merged: numerical methods, mathematical modelling and scientific ML each have both, and the data-engineering lens is split across the five computing courses | decided 7 Dec 2026 |
| CM-D6 | Only the 21 pages in [](#cm-inventory) move in this round, plus a glossary page for their vocabulary | decided 7 Dec 2026 |
| CM-D7 | No page links to a claude.ai artifact | decided 7 Dec 2026 |
| CM-D8 | Course and campaign files carry a `course_` or `campaign_` prefix so that no address collides | forced: MyST addresses come from file names |
| CM-D9 | Figures are live figures in the page, as the lenses have, at the artifact's level of detail; not widgets, which search, print and readers without JavaScript would miss | decided 7 Dec 2026 |
| CM-D10 | A figure is drawn once, on its home page; other pages link to it or embed it | decided 7 Dec 2026 |
| CM-D11 | Pages use the MyST element that carries the meaning; raw HTML appears only inside live figures | decided 7 Dec 2026 |
| CM-D12 | Where two sources drew the same scene, the first course in reading order is its home and the others embed it: Operators and Mathematical modelling embed the methane scene of Maths for Earth scientists | decided 8 Dec 2026 |

(cm-open)=
## Open questions

| ID | Question | Recommendation |
| --- | --- | --- |
| CM-Q1 | Merge the Sources, Land extremes and Ocean surface pages into their campaigns, or trim them to the parts the campaigns do not cover | trim, after pull request 5: the application pages keep the method ladders, the campaigns the phases |
| CM-Q2 | Generate the tech stack page from the submodules, as the capability indexes are, rather than converting it by hand | yes, once the page format is settled: its table of libraries, versions and imports goes stale with every pin |
| CM-Q3 | Commit the methane schema's SQL files and test that they load, so the design page cannot drift from working SQL | yes, but in the repository that will own geoapps, not here: geostack has no package |
| CM-Q4 | Keep an "Open the full page" link to the original HTML for the interactive parts, as some design pages do | resolved 8 Dec 2026: no; the ocean campaign's experiment card is written out as the rules it applies, with the card for its starting choices |
| CM-Q5 | Number live figures, which MyST numbers only inside `{figure}`, by a caption convention or a build step | not yet: named labels and written link text are enough until a page needs "Figure n" |

(cm-status)=
## Status

Update this table in every pull request of the migration: the pull request number when it opens, and the status when it merges.

| Page | PR | Status |
| --- | --- | --- |
| This plan | #385 | merged |
| GeoStack courses (hub) | #386 | merged |
| Glossary | #386 | merged |
| 2 · Geospatial foundations | #386 | merged |
| 1 · Maths for Earth scientists | #387 | merged |
| 3 · Operators | #387 | merged |
| 4 · Numerical methods | #387 | merged |
| 5 · Mathematical modelling | #387 | merged |
| 6 · Scientific ML | #387 | merged |
| 7 · Data structures | #389 | in review |
| 8 · Algorithms | #389 | in review |
| 9 · Databases | #389 | in review |
| 10 · Orchestration | #389 | in review |
| 11 · Engineering | #389 | in review |
| 12 · Visualisation and communication | #390 | in review |
| 13 · Geo-apps and serving | #390 | in review |
| Capstone bank | #390 | in review |
| Methane campaign | #392 | in review |
| Land extremes campaign | #392 | in review |
| Ocean surface campaign | #392 | in review |
| Tech stack | #393 | in review |
| geoapps: what to own, what to borrow | #393 | in review |
| Methane campaign: PostgreSQL schema | #393 | in review |
