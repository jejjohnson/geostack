---
title: "The system map"
subtitle: "One source, one gate, one engine, and the apps people use"
short_title: "System map"
description: "How geoknowledge, geobench, GeoStack and geoapps fit together. geoknowledge says what a method is and why it works, GeoStack is the code that does it, geobench runs that code against a known truth and decides whether the knowledge base may claim it works, and geoapps puts it in front of people. The page draws the whole tree, follows two methods through it, zooms into each part, and marks what is built and what is not."
label: system-map
date: "2026-12-20"
keywords: [system map, geoknowledge, geobench, geoapps, overview, entry page]
---

+++ {"part": "abstract"}

This is the shared entry page of four repositories. geoknowledge says **what** a method is and **why** it works. GeoStack is the code that does it. geobench runs that code against a known truth and decides whether the knowledge base may claim it works. geoapps puts the result in front of people. Five uses read the knowledge base, and only one of them, research, writes back, through the bench. Everything below is grounded in the repositories as they were on 20 Dec 2026; parts not built yet are marked.

+++

| Repository | Its job | Start here |
|---|---|---|
| [geoknowledge](https://github.com/jejjohnson/geoknowledge) | the what and the why: methods, notation, questions, courses | [its site](https://jejjohnson.github.io/geoknowledge/) |
| [geobench](https://github.com/jejjohnson/geobench) | the gate: does a method work on a known truth? | [its README](https://github.com/jejjohnson/geobench#readme) |
| [geostack](https://github.com/jejjohnson/geostack) | the how: twenty-four libraries in four layers | the [overview](overview.md) |
| [geoapps](https://github.com/jejjohnson/geoapps) | the apps people use: review detections, watch sites, attribute sources | [its README](https://github.com/jejjohnson/geoapps#readme) |

(system-map-tree)=
## Level 0: the whole tree

Think of an ocean observing system. The archive is the knowledge base: everyone queries it. Quality control is the bench: no profile enters the archive until it passes, and the whole archive is reprocessed when the QC improves. The floats and the processing code are GeoStack. Research decides where the next float goes.

(fig-system-map-tree)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-scroll

```{image} images/system_map/tree-light.svg
:class: gs-only-light
:alt: Research proposes to geobench; geobench lets what passes into geoknowledge and sends failures back to research as gaps. geoknowledge gives GeoStack a spec and code sketch, GeoStack gives geobench code to run, and the entry links back to the code. Four uses (library, consulting, teaching, agents) read geoknowledge, and every question they cannot answer goes to research as a gap.
```

```{image} images/system_map/tree-dark.svg
:class: gs-only-dark
:alt: Research proposes to geobench; geobench lets what passes into geoknowledge and sends failures back to research as gaps. geoknowledge gives GeoStack a spec and code sketch, GeoStack gives geobench code to run, and the entry links back to the code. Four uses (library, consulting, teaching, agents) read geoknowledge, and every question they cannot answer goes to research as a gap.
```
:::

:::{div}
:class: gs-figcap
Five uses and one gate. The four outlets at the bottom only read. Research is the fifth use and the only one that writes, and what it writes must pass the bench first. GeoStack is not a sixth use: it is the executable half of every method entry. `make_svgs.py` in `docs/images/system_map/` writes the light and dark versions.
:::
::::

::::{grid} 1 1 2 2

:::{card} geoknowledge · the what and the why
A grammar of geoscience problems in YAML: questions in the field's words, the methods that answer them, what each method quietly assumes, its maths in house notation, its cost, and a pointer to the code. Plus the lenses, courses and applications built on it.
:::

:::{card} geobench · does it actually work?
Worlds with a known truth (a plume of known rate, a random sea-surface field), simulated instruments, the knowledge base's plans run on them, and scores. Its metrics files are copied back into geoknowledge as evidence.
:::

:::{card} GeoStack · how it is done
Twenty-four JAX libraries in four layers over a Core, where imports only point down. A method is written once, in the library that owns its concept, then wrapped so it composes with the others into a pipeline.
:::

:::{card} The chicken and the egg
They grow together, one method at a time, like a theory and its numerical model. The spec comes first on paper, the code makes it real, and running the code on a known truth shows where the spec or the code was wrong. A gap shows up either way: a method with no code, or code with no entry.
:::
::::

(system-map-trip)=
## One method's trip through all three

Two real methods, traced through the repositories. The methane one has made the whole trip; the sea-level one is halfway.

| Step | Methane: integrated mass enhancement flux | Sea level: the Kalman update |
|---|---|---|
| 1 · Spec in geoknowledge | **built.** The `ime_flux` entry: $Q = U_\text{eff}\,\mathrm{IME}/L$, what it hides (a steady wind, a mask that catches the plume), its cost, a JAX sketch. It answers `estimate_methane_flux`, planned as matched filter → scale to mass → threshold mask → `ime_flux`. | **built.** `kalman_update`: $\mat{G} = \mat{P}\mat{H}^\top(\mat{H}\mat{P}\mat{H}^\top + \sigma_\varepsilon^2\mat{I})^{-1}$, $\gvect{\mu}^+ = \gvect{\mu} + \mat{G}(\vect{y} - \mat{H}\gvect{\mu})$, written in TeX, NumPy, JAX and Rust. |
| 2 · Code in GeoStack | **built.** `plumax.ime_flux`, and radtrax's matched filter for the step before it, as pure functions plus a pipekit operator. | **built.** `gaussx_infer`'s `kalman_gain` and `etkf_analysis`; the link is `read`, checked by eye. |
| 3 · Run on the bench | **built.** `permian_point_source_v1`: a 500 kg/h source at 3 m/s, seen by a 50-channel simulated spectrometer; the baseline is 18 % low, inside the 25 % tolerance. | **partial.** Its memory cost was measured in the third cost batch, but no scenario runs it against a truth; its sibling, optimal interpolation, runs on `gulf_stream_like_field_v1`. |
| 4 · Linked back | **built.** `status: run`, and `exercised_in` names the copied metrics file and its geobench commit. | **not built.** There is no verified status; the strongest claim a link can make today is `run`. |

(system-map-geoknowledge)=
## Zoom 1 · What geoknowledge is

It is a dictionary, a grammar and an encyclopedia of geoscience problems in one, written as YAML entries that a tool, `geokb`, checks, joins and renders. A **sentence** is a question in the field's words. The **grammar** says which **strategies** (methods) can answer it, in which order. Each strategy says what it assumes, what it costs, how to write it, and where GeoStack implements it. On 20 Dec 2026 it held 245 strategies, 500 nouns, 190 clauses, 143 sentences, 260 notation symbols and 273 links to GeoStack code.

| Layer | Holds | Like |
|---|---|---|
| core | closed lists: verbs, kinds of question, properties, criteria | the parts of speech |
| general | nouns, strategies, principles and the house notation any scientific computing uses | the Kalman update, a matched filter, a Matérn kernel |
| domain / geoscience | the field's shared nouns, then one folder per application (methane, ocean, extremes, floods, catalogue, geoapps) | “column enhancement”, “sea-level anomaly” |
| platforms | the machines a plan must fit on | a 16 GB workstation, a 32-node cluster |
| implementation | where GeoStack implements each strategy: repository, commit, file, name, line, and how the code differs | `gaussx.kalman_update` |

Each layer builds only on those above it, and the validator enforces it, so what two applications share moves up into the general layer, just as a shared helper moves upstream in code.

Every method entry carries the same fields, so each use reads the part it needs: *summary* is what the library shows first; *hides* is what a consultant must warn about (for the Kalman update, that both covariances are known, which they rarely are); *math* and *notations* are what teaching and agents read, and the JAX notation is the sketch GeoStack implements from; *contract* gives named dimensions and units, so the grammar can check that one step's output fits the next step's input; *satisfies* says which kind of question it answers, on which conditions; *costs* are illustrative or measured, and a measured one names the bench file it was fitted to.

| Use | Reads or writes | What serves it today | Status |
|---|---|---|---|
| My library | reads | the Lexicon (four books: dictionary, grammar, literature, encyclopedia), the strategy pages, `geokb lookup` and `geokb symbol` | built |
| Research | writes | the `fill-gap` and `paper-to-case` skills, the intake cases in `tests/intake/`, 88 code searches recorded as `not_found` | partial |
| Consulting | reads | the `decipher` skill turns a loose request into a checked sentence; selection gives a plan and its costs | partial |
| Teaching | reads | the course hub, chapter cards and built chapters; tutoring (a paper's equation back in house notation) is not built | partial |
| Agents | reads | the skills still hold their own copies of the notation; the agent lookup index they would point to is not built | not built |

(system-map-geobench)=
## Zoom 2 · What geobench is

It is a bench for experiments on methods: the twin experiment you would run before trusting an assimilation system with real floats. It builds a world whose truth it knows, simulates what an instrument sees of it, runs a plan from the knowledge base on those observations, and scores the answer against the truth. On 20 Dec 2026 it had 11 scenarios, 10 runners (one per kind of question), 3 scenarios also run with GeoStack code, and 4 cost batches.

| Stage | Does | Example |
|---|---|---|
| Referee | makes the truth | a Gaussian plume, a Matérn random field, a GEV with a moving location |
| Observer | says what the instrument sees | a spectrometer, altimeter ground tracks, soundings |
| Backend | runs the plan's steps | NumPy as the notation states them, or the GeoStack libraries |
| Score | against the truth, per variant, with whether each passed as expected | `results/metrics/kb/<scenario>.json`, committed |
| Evidence | copied into geoknowledge with its commit | `evidence/geobench/`, read by `exercised_in` |

The referee is written independently of the code under test: the bench's plume is not plumax's, on purpose, because a truth made by the method being scored is the inverse crime.

A scenario is a set of stress tests, each with a verdict fixed in advance. In `permian_point_source_v1` every verdict came out as expected:

| Variant | Expected | Relative flux error |
|---|---|---|
| baseline | pass | −17.7 % |
| wind estimate 10 % high | pass | −9.5 % |
| wind estimate 30 % low | fail | −42.4 % |
| wind estimate 30 % high | pass | +7.0 % (two errors cancelling: the mask biases low, the wind pushes back up) |
| air colder by 15 K | pass | −12.9 % |
| cloud over downwind half | pass | −5.3 % |
| cloud over one side | fail | −64.5 % |

The ocean version shows why the verdict needs more than the map. In `gulf_stream_like_field_v1`, sea-surface height is a random field with a 100 km length scale, sampled along the tracks of four simulated altimeters and mapped by optimal interpolation through gaussx. With the right length scale the skill is 0.80 and the calibration (mean squared error over claimed variance, 1 when the error bars are honest) is 1.09. Assume a length scale twice too long and the skill barely moves, to 0.78, but the calibration is 4.25: the real errors are about twice the stated ones, and the bench fails it.

| Realism | Means | Today |
|---|---|---|
| toy | the method is given the true covariance: statistics, no physics | 2 scenarios |
| referee | identical twin: the world the method assumes, made by independent code | 9 scenarios |
| independent model | fraternal twin: another model makes the truth, or a simulated plume in a real scene | none yet |
| real truth | controlled releases with a metered rate, or independent data such as tide gauges | none yet |

As the gate it has two jobs. **Admission** is partial: a method with a scenario gets a `run` link and an `exercised_in` record (8 links today), but no rule yet says an entry may not be called reliable without one. **Regression** is built: geobench pins geoknowledge and geostack as submodules, each DVC stage depends on those pins and on the lock file, so moving a pin re-runs what it touches.

(system-map-geostack)=
## Zoom 3 · How GeoStack works

GeoStack is not a package. It is a set of rules for where code lives and how pieces connect, applied to twenty-four libraries; this repository holds no package, pins every library as a submodule, holds the design and runs the experiments.

1. **One concept, one home.** Structured linear algebra lives in gaussx and nowhere else, kernels in kernellib, discretisations in gridax and spectraldiffx; a model composes them ([ownership rules](overview.md#sec-ownership)).
2. **Imports point down.** A library imports the layers below it, never above; `tests/test_dependency_graph.py` checks it, with a list of known violations that only shrinks.
3. **Primitives first.** Pure, typed functions that run under `jit`, `vmap` and `grad`, written for the next person to build on.
4. **Every arrow is an operator.** Each step between data levels (radiance → column → flux) is a named operator with the same interface, so steps can be swapped and chained.
5. **Code lives upstream.** Anything a script or notebook needs twice moves into the library that owns it; search the [capability indexes](api/capabilities.md) first.

| Layer | Its job | Examples |
|---|---|---|
| GeoModels | physics you simulate or invert | plumax, radtrax, sesmax |
| GeoML | learning and inference | pyrox, kernellib, filterax, vardax, gauss_flows, geonnax |
| GeoStack | data in and out, on two carriers (GeoTensor for observations, xarray for states) | pipekit, geotoolz, georeader |
| GeoNumerics | structured numerics with no geography | gridax, meshax, spectraldiffx, geophysix, radiomax, diagnostix, tracerax |
| Core | maths and plumbing every layer may use | gaussx, functax, argminax, integrix, pipekit's `Operator` |

Every method is written three times over, each wrapping the one before, and the maths lives only in the innermost ring:

| Ring | Rule | Methane | Sea level |
|---|---|---|---|
| 1 · Pure function | arrays in, arrays out; no files, no config; docstrings in the knowledge base's letters | `estimate_mean`, `estimate_cov_shrunk` and the score in `radtrax.retrieval.matched_filter` | `kalman_gain` in `gaussx_infer` |
| 2 · Operator | a pipekit `Operator`: a carrier in, a carrier out, keeping grid, CRS and nodata; holds fitted state; `get_config()` | `MatchedFilter(Operator)` in `radtrax.geo` | filterax's analysis step, through its `pipekit` adapter |
| 3 · Pipeline | operators chained with `Sequential` or the pipe, wired as a `Graph`, or plugged into a protocol | matched filter, scale to mass, threshold mask, IME flux | a `DACycle` in pipekit-cycle: forecast, observe, analyse |

Because every ring has the same interface, a step can be swapped (an emulator for the radiative transfer, a shrunk covariance for the empirical one, 3D-Var for the ensemble filter) and the pipeline does not change.

Each of the 273 implementation entries in geoknowledge records how far the knowledge base trusts its link to GeoStack: **not_found** (88: searched, no code, a gap for research), **read** (177: read at a fixed commit, never executed), **run** (8: the bench executes it). A **verified** status, a run that passed at the realism the entry claims and is re-checked when a pin moves, is not built. The other direction shows in the *differs* field: radtrax offers shrunk and low-rank covariances that the knowledge base has no strategies for yet.

(system-map-geoapps)=
## Zoom 4 · Where geoapps fits

geoapps is already a human-in-the-loop system, but its people are looking at the **world**, not at the knowledge system. It is a platform for events that satellites see now and then (methane plumes first, then oil spills, floods, storms): six apps, one per phase of the [methane campaign](https://jejjohnson.github.io/geoknowledge/campaign-methane), as views over one PostgreSQL database. In the tree it is an application: GeoStack running for people, every day, on real scenes.

(fig-system-map-geoapps)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-scroll

```{image} images/system_map/geoapps-light.svg
:class: gs-only-light
:alt: geoknowledge's methane campaign defines geoapps' six apps; GeoStack runs inside geoapps only through steps; people give verdicts in the Labeller; frozen label sets could become real-truth scenarios for geobench, which is not built; rejected detections and dismissed alerts are gaps for research.
```

```{image} images/system_map/geoapps-dark.svg
:class: gs-only-dark
:alt: geoknowledge's methane campaign defines geoapps' six apps; GeoStack runs inside geoapps only through steps; people give verdicts in the Labeller; frozen label sets could become real-truth scenarios for geobench, which is not built; rejected detections and dismissed alerts are gaps for research.
```
:::

:::{div}
:class: gs-figcap
geoapps beside the tree. Model lab and Research are designed but not built (dashed). Its own gate, “every detection is born predicted and only a person's verdict validates it”, is the bench's idea applied to plumes instead of methods.
:::
::::

Built: Explorer, Labeller, Watchlist and Attribution work end to end (detections arrive predicted, an analyst confirms or rejects each, confirmed ones chain into events at their source, a source is attributed through a facility to an operator and a government, a watched area raises alerts). Not built: Model lab, most of Research, the daily EMIT discovery step. [geoapps-mars](https://github.com/jejjohnson/geoapps-mars), the methane team's outreach plug-in, is still the template's scaffold.

| What it is | Where it goes | Today |
|---|---|---|
| A view of one repository | stays in that repository, generated with its docs: the Lexicon, the Notation page, a bench results page, this map | as today |
| Work on the world, with people | geoapps, as a core app or an event kind: labelling plumes, watching sites, attributing sources | as today |
| A team's own workflow | a geoapps plug-in, like geoapps-mars | scaffold |
| Sign-off on the knowledge system | pull requests, until the verified status exists and the queue outgrows GitHub | open |

The link worth building first runs from geoapps into the bench: the Labeller's frozen label sets are the *real truth* rung geobench has nothing on yet, and would let it score the methane plan on real EMIT scenes.

(system-map-status)=
## Built, partial, and not built yet

| Status | What |
|---|---|
| **Built** | the knowledge base with its layers, validator and generated pages; the Lexicon and Notation page; implementation links with read, run and not_found; geobench's worlds, runners and NumPy and GeoStack backends; evidence copied back with its commit; measured costs; regression through pinned submodules and DVC; the four-layer stack, its dependency test and capability indexes; four of geoapps' six apps |
| **Partial** | research (gap-filling skills and intake cases, no board of what the uses could not answer); consulting (`decipher` as a skill, no client-facing route); teaching (courses, no tutoring); GeoStack backends on 3 of 11 scenarios; geoapps-mars (a scaffold) |
| **Not built** | an entry status of proposed, benched, verified, and the rule that consulting and teaching lean only on verified entries; the agent lookup index; realism above referee; geobench's cards, suites and scorer; a Kalman-update scenario; geoapps' Model lab and Research; label sets feeding geobench |
