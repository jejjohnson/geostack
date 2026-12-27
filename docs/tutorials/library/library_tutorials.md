---
title: "Library tutorials: one map for the stack"
subtitle: "GeoStack · library tutorials · 23 December 2026"
short_title: "Library tutorials"
description: "One map for the tutorials of the stack: about 1,220 notebooks in the lists of the libraries that teach them, on eighteen subject pages. This page gives the rule that places a section, what the levels, roles and status marks mean, the series of each library, and how one library's tutorials link to another's instead of repeating them."
label: "library-tutorials"
date: "2026-12-23"
keywords: ["tutorials", "curriculum", "master list", "GeoStack", "cross-links"]
---

+++ {"part": "abstract"}

This is the one map for the tutorials of the stack.
Each of its eighteen subjects has a page, and each page holds the lists of the libraries that teach that subject: about 1,220 notebooks, from plumax with 176 to geotoolz-cloud with one.
Sixteen libraries publish their own contents page, and their lists here are copies of it, with the library's own numbers and a level, a role and what you call for every notebook.
The rest (filterax, spectraldiffx, rbig, pyrox-flows and the geotoolz workspace) keep the parts this map gave them.
A tutorial that needs background from another library links to that library's tutorial instead of repeating it.

+++

(library-tutorials-subjects)=
## The subjects

Each subject has its own page, which lists every notebook under the library that owns it, with the number it has there.
Six subjects started from a master list in the research notebook, and seven from the libraries' public names and design docs on 8 December 2026.
The last five (extremes, methane, the Earth in formulas, particles and scoring) are lists that a library drew itself.

| Subject | Started from | Main owners | Page |
| --- | --- | --- | --- |
| Numerical linear algebra | the libraries | gaussx | [Linear algebra](#tutorials-linalg) |
| Discretising fields | the libraries | functax | [Discretising fields](#tutorials-disc) |
| Integration and sampling | the libraries | integrix | [Integration](#tutorials-integ) |
| PDEs and simulation | the libraries | gridax, sesmax, spectraldiffx | [PDEs and simulation](#tutorials-pde) |
| Optimisation and inverse problems | the libraries | argminax | [Optimisation](#tutorials-optim) |
| Gaussian processes | `projects/gaussian_processes` | pyrox, kernellib | [Gaussian processes](#tutorials-gp) |
| Bayesian neural networks | `projects/bayesian_nns` | pyrox-nn | [Bayesian NNs](#tutorials-bnn) |
| Fields, bases and operators | `projects/neural_fields` | geonnax | [Fields and operators](#tutorials-nf) |
| Gaussianization | `projects/gaussianization` | gauss_flows, rbig, pyrox-flows | [Gaussianization](#tutorials-gauss) |
| Extremes and events | the library | pyrox-xtreme | [Extremes](#tutorials-xtreme) |
| Filtering DA | `projects/assimilation` (filter) | filterax | [Filtering DA](#tutorials-filter) |
| Variational DA | `projects/assimilation` (variational) | vardax | [Variational DA](#tutorials-var) |
| Methane, from a valve to the planet | the library | plumax (with radtrax, radiomax, tracerax) | [Methane](#tutorials-methane) |
| The Earth in formulas | the library | geophysix | [The Earth in formulas](#tutorials-earth) |
| Particles in a flow | the library | tracerax | [Particles](#tutorials-particles) |
| Scoring forecasts, maps and emulators | the library | diagnostix | [Scoring](#tutorials-eval) |
| From archive to analysis-ready data | the libraries | geotoolz, xrtoolz | [Data](#tutorials-data) |
| Running experiments | the libraries | pipekit | [Experiments](#tutorials-exp) |

Every master-list path is under `research_notebook/projects/` and ends in `TUTORIAL_MASTER_LIST.md` (the two assimilation lists end in `_FILTER.md` and `_VARIATIONAL.md`).
Master-list IDs stay in brackets where a page still names a section of its master list.
The lists by library with every ID, key equation and source, as this map had them on 8 December, are [in the history](https://github.com/jejjohnson/geostack/tree/e27578d/docs/tutorials/library).
Where two pages would have taught the same thing, one keeps it: where quadrature weights come from is [functax chapter 10](#tutorials-disc-functax-10), and [integrix chapter 1](#tutorials-integ-integrix-1) measures how the error of those rules falls.

(library-tutorials-tags)=
## Levels, roles and what you call

A tutorial list tells you what there is, and the tags tell you where each piece fits.
The libraries with a contents page of their own tag every chapter and notebook in the same way.

**The level is how deep you have opened the method.**
Level 1 runs the whole of it on one problem, level 2 opens one piece, and level 3 opens one piece of that.
Each library counts from its own method.

**The role is the job a piece does for the entry above it**, named as a part of speech.

| Role | It answers | Example, on a map of sea level |
| --- | --- | --- |
| noun | what is it about? | the satellite tracks, the covariance |
| adjective | what is it like, and what does that allow? | separable in space and time, so two small solves are enough |
| verb | what is done? | condition on the tracks |
| adverb | how, and what could you swap? | by a Kalman filter instead of a dense solve |
| noun phrase | what holds the answer? | the posterior map with its error |
| sentence | what does the whole thing do? | tracks in, a gridded map out |

**Mixed** marks an entry that bundles several of these.

**What you call is the main object you import, with its rung** on the [role ladder](https://github.com/jejjohnson/geostack/blob/main/plugins/geostack/skills/role-ladder/SKILL.md): a structure, a primitive, a strategy, a model, an algorithm, or setup, which builds a structure or a model's state and sits beside the ladder.
A role looks up at the entry above it and a rung stays with the object, so the two can differ.
A dash means that the notebook names no object yet, needs new code or is a comparison.
[The GP page](#tutorials-gp-levels) explains all three at more length, with examples.

(library-tutorials-owner)=
## How a section gets its owner

A section goes to the library whose public names it teaches, one rung down the role ladder at most.
A tutorial on structured operators belongs to gaussx even when a GP needs it; the GP tutorial links to it.
The owner is decided from what the code imports and exports, never from folder names or from where an older notebook happens to live.

Three readings of the rule came up often enough to state:

- **pyrox, kernellib and gaussx split the GP material by rung.** pyrox teaches GPs as models (priors with hyperparameter sites, inference, sparse, spectral and Markov GPs), kernellib teaches kernels as functions and kernel methods, and gaussx teaches the Gaussian and the structured linear algebra underneath.
- **A thin wrapper still teaches its own name.** filterax's `kalman_gain` and `inflate_rtps` wrap gaussx-infer, but the filterax tutorials teach the filterax names and link to gaussx for the algebra.
- **Applied case studies stay in the research notebook.** A notebook whose subject is a dataset or a geophysical question (TROPOMI retrievals, SST reconstruction, UCI benchmarks) is research, not a library tutorial.

The applications part of the GP list stays in pyrox for now (owner decision, 8 December 2026), marked as a candidate to move: scoring to diagnostix, Bayesian optimisation and sensor placement to a decision-making series, emulators to the research notebook or a GeoModels repository.

(library-tutorials-marks)=
## Status marks

Each library's list uses its own words for its status, and its contents page defines them.

| In a library's own list | Meaning |
| --- | --- |
| **exists**, **draft** | the notebook is in the library's docs, finished or not |
| **rework** | a notebook in the docs does part of it and moves into the series |
| **new** | not written yet |
| ⚒ | needs code that no library has yet |

The trees show the same thing with one sign: ✓ a notebook covers it today, ◐ part of it exists, ○ it is still to be written.

The lists that this map still numbers itself use four marks.

| In this map's own parts | Meaning |
| --- | --- |
| **exists** | already in the owning library's docs; it moves into its part and is restyled when that part is written |
| **port** | a source notebook exists elsewhere (another library's docs or the research notebook) |
| **new** | written from the library, its design docs and the papers it cites |
| **missing** | the stack lacks the feature; listed on the subject page and reported, never written around |

A letter after a mark names where the source notebook lives, such as R for the research notebook, and each page defines the letters it uses.
`(unverified)` marks a claim the mapping did not check against the code.

(library-tutorials-series)=
## The series of each library

Sixteen libraries have a contents page of their own, with chapters numbered from 1, and pyrox has two more beside its GP list.
Their lists here are copies, so a library's page is where a list is changed, and the copy follows.
`gaussx 6.3` is the same notebook on both; `pyrox GP 6.1` names pyrox's GP list, because pyrox-nn and pyrox-xtreme have a chapter 6 too.

| Library | Chapters | Notebooks | Its own contents | Page here |
| --- | --- | --- | --- | --- |
| [plumax](#tutorials-methane-plumax) | 1–35 | 176 | [Follow the methane](https://jejjohnson.github.io/plumax/tutorials/) | methane |
| [pyrox-xtreme](#tutorials-xtreme-pyrox-xtreme) | 1–24 | 103 | [Extremes and events](https://jejjohnson.github.io/pyrox/extremes-and-events/) | extremes |
| [gauss_flows](#tutorials-gauss-gauss_flows) | 1–23 | 80 | [Tutorials](https://jejjohnson.github.io/gauss_flows/tutorials/) | Gaussianization |
| [kernellib](#tutorials-gp-kernellib) | 1–22, 3b | 75 | [Kernel tutorials](https://jejjohnson.github.io/kernellib/tutorials/) | GP |
| [pyrox GP](#tutorials-gp-pyrox) | 1–21 | 70 | [Gaussian processes](https://jejjohnson.github.io/pyrox/tutorials/) | GP |
| [pipekit](#tutorials-exp-pipekit) | 1–26 | 68 | [Run it again](https://jejjohnson.github.io/pipekit/tutorials/) | experiments |
| [vardax](#tutorials-var-vardax) | 1–26 | 63 | [Correct the forecast](https://jejjohnson.github.io/vardax/notebooks/tutorials/) | variational DA |
| [diagnostix](#tutorials-eval-diagnostix) | 1–22 | 53 | [More than one number](https://jejjohnson.github.io/diagnostix/tutorials/) | scoring |
| [integrix](#tutorials-integ-integrix) | 1–19 | 50 | [Add it up](https://jejjohnson.github.io/integrix/tutorials/) | integration |
| [geonnax](#tutorials-nf-geonnax) | 1–16 | 50 | [Functions in, functions out](https://jejjohnson.github.io/geonnax/tutorials/) | fields |
| [gaussx](#tutorials-linalg-gaussx) | 1–17 | 48 | [Linear algebra tutorials](https://jejjohnson.github.io/gaussx/tutorials/) | linear algebra |
| [sesmax](#tutorials-pde-sesmax) | 1–18 | 47 | [A planet in boxes](https://jejjohnson.github.io/sesmax/tutorials/) | PDEs |
| [argminax](#tutorials-optim-argminax) | 1–18 | 47 | [The bottom of the valley](https://jejjohnson.github.io/argminax/tutorials/) | optimisation |
| [pyrox-nn](#tutorials-bnn-pyrox-nn) | 1–11 | 46 | [Know when you're guessing](https://jejjohnson.github.io/pyrox/neural-network-uncertainty/) | BNN |
| [gridax](#tutorials-pde-gridax) | 1–12 | 39 | [Boxes, triangles and waves](https://jejjohnson.github.io/gridax/tutorials/) | PDEs |
| [tracerax](#tutorials-particles-tracerax) | 1–16 | 38 | [Go with the flow](https://jejjohnson.github.io/tracerax/tutorials/) | particles |
| [functax](#tutorials-disc-functax) | 1–14 | 36 | [Between the samples](https://jejjohnson.github.io/functax/tutorials/) | discretisation |
| [geophysix](#tutorials-earth-geophysix) | 1–12 | 28 | [A planet on an envelope](https://jejjohnson.github.io/geophysix/tutorials/) | the Earth in formulas |
| **Total** | | **1,117** | | |

These have no contents page of their own yet, so they keep the parts and numbers this map gave them, without a level or a role.

| Library | Parts | Notebooks | Page here |
| --- | --- | --- | --- |
| geotoolz workspace | 8 series | 54 | data |
| filterax | 0–12 | 40 | filtering DA |
| spectraldiffx | 0–5 | 9 | PDEs |
| rbig | 0–1 | 6 | Gaussianization |
| pyrox-flows | 24 | 2 | Gaussianization |
| **Total** | | **111** | |

A notebook is one executed story with one headline result, a figure or a check against a reference; variants of one object, API tours and set-up steps are sections of a notebook, not notebooks of their own.

What each list is about, in the order of the pages:

**gaussx** asks five questions of one Gaussian, answers them exactly when the matrix has structure (chapters [5](#tutorials-linalg-gaussx-5) to [7](#tutorials-linalg-gaussx-7)), and then with products alone ([8](#tutorials-linalg-gaussx-8) and [9](#tutorials-linalg-gaussx-9)) and with sketches ([10](#tutorials-linalg-gaussx-10) and [11](#tutorials-linalg-gaussx-11)).

**functax** holds a field as samples or as coefficients, and takes each operation on it in turn: read it anywhere, fit it, change its coordinates, smooth it, move it to another grid and integrate it.

**integrix** follows one weighted sum, taken once ([1](#tutorials-integ-integrix-1) to [7](#tutorials-integ-integrix-7)) and then step by step as an ODE ([8](#tutorials-integ-integrix-8) to [13](#tutorials-integ-integrix-13)), and runs it backwards for its gradient ([14](#tutorials-integ-integrix-14)).

**gridax, sesmax and spectraldiffx** follow the method of lines. gridax writes one sea down three ways (boxes, triangles and waves), sesmax builds models of the ocean and the atmosphere from terms and checks them, and spectraldiffx has the global modes.

**argminax** starts from a minimum and the Gaussian there, and asks where the bottom is, how sharp it is, what the data told you and how it moves. Then it covers training that never reaches the bottom ([14](#tutorials-optim-argminax-14)) and search without a gradient ([15](#tutorials-optim-argminax-15)).

**pyrox GP** sets out the [four forms of the Gaussian](#tutorials-gp-four-forms) and conditions exactly in each (chapters 1 to 7), approximates the solver, the model or the posterior (8 to 11), opens the unknowns and the case of several functions (12 to 16), and checks, decides and applies (17 to 21).

**kernellib** builds a kernel, makes a linear model non-linear with it, and compares, explains and scales; four of its chapters are on kernels for the Earth ([12](#tutorials-gp-kernellib-12) to [15](#tutorials-gp-kernellib-15)).

**pyrox-nn** tells the noise in the data from the doubt in the weights, and goes through the ways to get the second: a Gaussian at the bottom, a fitted distribution, samples and ensembles.

**geonnax** has two tracks: networks you can call at any coordinate ([1](#tutorials-nf-geonnax-1) to [8](#tutorials-nf-geonnax-8)) and operators from a field to a field (from [9](#tutorials-nf-geonnax-9)), with [the expansion they share](#tutorials-nf-one-expansion).

**gauss_flows** turns data into a Gaussian layer by layer or by training, and then uses the map for densities, samples, information and inference.

**pyrox-xtreme** asks how big a rare event can get and how often it happens.

**vardax** teaches the filter and the window as one subject, checks the answer, and then learns the parts that are unknown. filterax's own list, on [the filtering page](#tutorials-filter), goes deeper into the ensemble filters.

**plumax** follows methane from a leaking valve to a satellite's pixel and back, together with radtrax, radiomax and tracerax.

**geophysix** works out the shape of the Earth, its spin, its air and its sea with formulas at one place, and says how far to trust each.

**tracerax** puts particles in a flow, moves them, counts them, and asks which places the flow connects.

**diagnostix** scores a prediction one lens at a time, so that each kind of failure shows.

**geotoolz and xrtoolz** give each package of their workspace a series, along the data levels, in a raster track and an xarray track.

**pipekit** makes a simulation, an analysis, a reanalysis and a training run into the same kind of loop, one that can be run again and stored. Its seven packages share one list.

(library-tutorials-links)=
## Linking across libraries

A tutorial never repeats another library's material; it links to it.
Each library's curriculum page lists, after each part, the tutorials of other libraries that a reader needs first ("Links out"); in the parts this map still numbers, the subject pages hold those lists.

Inside a notebook the link is a MyST cross-reference into the other site.
Every stack docs site built by mystmd publishes `myst.xref.json`, so its equation, section and figure labels can be targets.
Add the library under `references:` in `docs/myst.yml`, beside the `api` entry that is already there:

```yaml
project:
  references:
    gaussx: https://jejjohnson.github.io/gaussx/
```

Then cite a label from that site in a notebook's Background cell, or wherever the borrowed idea is used: `[the Schur complement](xref:gaussx#eq-<topic>-<name>)` for an equation, `<xref:gaussx#sec-nb-<part>-NN>` for a notebook.
The strict build fails on a target that does not exist, so a link to a planned tutorial waits until that tutorial is merged; until then the curriculum page names it in plain text.
rbig's site does not publish `myst.xref.json` yet, so links into rbig are plain URLs.

(library-tutorials-skill)=
## The standard behind the series

The [`repo-tutorials`](https://github.com/jejjohnson/geostack/tree/main/plugins/geostack/skills/repo-tutorials/SKILL.md) skill sets how each series is written: the curriculum and its landing pages, the notebook anatomy, the maths and its equation bank, the code cells in the style-code-sketch form, reuse of the library's own pieces, compact figures, and one PR per chapter.
Its section on the curriculum points here, so a library that starts its series takes its parts from this map. Once it has published its own contents page, that page is the source and the map copies it.

(library-tutorials-elsewhere)=
## What stays outside the libraries

- **The research notebook** keeps the applied case studies of every list, and the sections each page lists under "Owned elsewhere".
- **Missing features** are listed at the end of each subject page with the master IDs that wait on them. They are reported to the owner of the library that would hold them; a tutorial is not written around a missing feature.
- **Dropped sections** are named on the subject page that drops them, with the reason.
