---
title: "Library tutorials: one map for the stack"
subtitle: "GeoStack · library tutorials · 8 December 2026"
short_title: "Library tutorials"
description: "The six tutorial master lists of the research notebook (Gaussian processes, Bayesian neural networks, neural fields, filtering and variational data assimilation, Gaussianization), with every section placed in the library that will teach it, and seven more subjects whose page is their own master list (numerical linear algebra, integration and sampling, discretising fields, PDEs and simulation, optimisation and inverse problems, data from archive to analysis-ready, running experiments). This page gives the rule that places a section, the merged tutorial series of each library, and how one library's tutorials link to another's instead of repeating them."
label: "library-tutorials"
date: "2026-12-08"
keywords: ["tutorials", "curriculum", "master list", "GeoStack", "cross-links"]
---

+++ {"part": "abstract"}

The research notebook holds six tutorial master lists, one per subject, and seven more subjects (the numerics under every model, and the data and experiment machinery around them) have their master list on their own page.
Each section of the thirteen subjects has an owner: the library whose public names it teaches, which writes it into its own tutorial series under the [`repo-tutorials`](#library-tutorials-skill) standard.
Seventeen libraries, the seven pipekit packages and the geotoolz workspace own about 530 tutorials between them, from pyrox with 70 to plumax with one.
Applied case studies stay in the research notebook, and sections that need a feature the stack lacks are listed as missing and reported to the library's owner, not written.
A tutorial that needs background from another library links to that library's tutorial instead of repeating it.

+++

(library-tutorials-subjects)=
## The subjects

Each subject has its own page, which lists every section under the library that owns it, with the part and notebook number it has there.
Six subjects come from a master list in the research notebook; the other seven were drawn from the libraries' public names and design docs on 8 December 2026, so their page is their master list.

| Subject | Master list | Main owners | Page |
| --- | --- | --- | --- |
| Numerical linear algebra | this page | gaussx | [Linear algebra](#tutorials-linalg) |
| Discretising fields | this page | functax | [Discretising fields](#tutorials-disc) |
| Integration and sampling | this page | integrix, functax | [Integration](#tutorials-integ) |
| PDEs and simulation | this page | gridax, spectraldiffx, sesmax, integrix, gaussx | [PDEs and simulation](#tutorials-pde) |
| Optimisation and inverse problems | this page | argminax, gaussx | [Optimisation](#tutorials-optim) |
| Gaussian processes | `projects/gaussian_processes` | pyrox, kernellib, gaussx | [Gaussian processes](#tutorials-gp) |
| Bayesian neural networks | `projects/bayesian_nns` | pyrox, argminax, geonnax | [Bayesian NNs](#tutorials-bnn) |
| Fields, bases and operators | `projects/neural_fields` | functax, geonnax, vardax, integrix | [Fields and operators](#tutorials-nf) |
| Gaussianization | `projects/gaussianization` | gauss_flows, rbig | [Gaussianization](#tutorials-gauss) |
| Filtering DA | `projects/assimilation` (filter) | filterax, diagnostix | [Filtering DA](#tutorials-filter) |
| Variational DA | `projects/assimilation` (variational) | vardax, sesmax, pipekit-cycle | [Variational DA](#tutorials-var) |
| From archive to analysis-ready data | this page | geotoolz, xrtoolz, pipekit-ops, pipekit-array | [Data](#tutorials-data) |
| Running experiments | this page | pipekit-train, -evaluate, -experiment, -jax | [Experiments](#tutorials-exp) |

Every master-list path is under `research_notebook/projects/` and ends in `TUTORIAL_MASTER_LIST.md` (the two assimilation lists end in `_FILTER.md` and `_VARIATIONAL.md`).
Master-list IDs stay in brackets on every line, so a section can be traced back to its list; rows of the seven new subjects have no ID.
Each new subject page opens with one organising equation and splits into tracks where the subject has two families of methods, and every name on it was checked against the owning library's `origin/main`.
Where two pages would have taught the same thing, one keeps it: where quadrature weights come from is functax Part 7.00 on the integration page, and integrix Part 0 there measures how the error of those rules falls.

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

Every line carries one mark.

| Mark | Meaning |
| --- | --- |
| **exists** | already in the owning library's docs; it moves into its part and is restyled when that part is written |
| **port** | a source notebook exists elsewhere (another library's docs or the research notebook) |
| **new** | written from the library, its design docs and the papers it cites |
| **missing** | the stack lacks the feature; listed on the subject page and reported, never written around |

A letter after a mark names where the source notebook lives, such as R for the research notebook; each subject page defines the letters it uses, because the lists were drawn separately.
`(unverified)` marks a claim the mapping did not check against the code.

(library-tutorials-series)=
## The series of each library

Each library numbers its own series from Part 0, except pyrox, whose Gaussian-process chapters 1 to 21 keep the numbers of [its own contents](https://jejjohnson.github.io/pyrox/tutorials/).
Pages here write those as `pyrox GP 6.1`, because pyrox's Bayesian-NN list also uses Parts 15 to 23.
Where two subject lists gave a library parts with the same number, the merged numbers below win, and the subject pages already use them.
A notebook is one executed story with one headline result, a figure or a check against a reference; variants of one object, API tours and set-up steps are sections of a notebook, not notebooks of their own, so a part rarely holds more than four.
Part numbers are provisional until the order of work is decided; a library's `docs/notebooks/tutorials.md` takes its parts from here when its first chapter is written.

| Library | Parts | Notebooks | From |
| --- | --- | --- | --- |
| pyrox | GP chapters 1–21, Parts 15–24 | 100 | GP, BNN, Gaussianization |
| gauss_flows | 0–20 | 61 | Gaussianization |
| geotoolz workspace | 8 series | 54 | data |
| filterax | 0–12 | 40 | filtering DA |
| gaussx | 0–17 | 40 | linear algebra, PDEs, optimisation, GP, BNN, variational DA |
| sesmax | 0–19 | 35 | PDEs, variational DA |
| vardax | 0–17 | 33 | variational DA, filtering DA, fields |
| functax | 0–13 | 32 | discretisation, integration, fields, BNN |
| integrix | 0–16 | 30 | integration, PDEs, variational DA, fields |
| argminax | 0–9 | 22 | optimisation, BNN, variational DA |
| kernellib | 0–10 | 22 | GP, BNN, Gaussianization |
| geonnax | 0–10 | 19 | fields, BNN |
| gridax | 0–9 | 16 | PDEs |
| spectraldiffx | 0–5 | 9 | PDEs |
| pipekit-train | 0–5 | 9 | experiments, variational DA |
| pipekit-ops | 0–5 | 8 | data |
| pipekit-cycle | 0–3 | 8 | variational DA, filtering DA |
| rbig | 0–1 | 6 | Gaussianization |
| pipekit-array | 0–3 | 6 | data |
| diagnostix | 0 | 4 | filtering DA, Gaussianization, BNN |
| pipekit-jax | 0–2 | 3 | experiments |
| pipekit-evaluate | 0–1 | 2 | experiments |
| pipekit-experiment | 0–1 | 2 | experiments |
| plumax | 0 | 1 | variational DA |

gauss_flows keeps the part and section codes of its curriculum page, whose Parts 0 to 8 are merged; a row that merges several sections lists all their codes, so its count is of rows, not codes.

**pyrox.** The Gaussian-process list has pyrox's own numbers, [chapters 1 to 21](#tutorials-gp-pyrox) in five parts. Chapters 1 to 7 set out the [four forms of the Gaussian](#tutorials-gp-four-forms) (moment, precision, spectral and state space) and condition exactly in each, chapters 8 to 11 approximate the solver, the model or the posterior, chapters 12 to 16 open the unknowns and the case of several functions, and chapters 17 to 21 check, decide and apply. [Chapter 13](#tutorials-gp-pyrox-13) writes each form as a NumPyro program and runs MAP and NUTS on it, which is how the Bayesian-NN parts write their models too; the [scientific-ML course](#course-scientific-ml) has probability as a modelling language in its [chapter 1](#course-scientific-ml-ch1). Parts 15 to 23 are the Bayesian-NN list ([Bayesian regression on features to Bayesian neural fields](#tutorials-bnn-pyrox)), and Part 24 is Flows in NumPyro from the [Gaussianization list](#tutorials-gauss-pyrox).

**gaussx.** Parts 0 to 6 are the GP list: foundations, then the operators of each of the four forms (Parts 1 to 4), iterative solvers and inference mechanics. Part 7 is Bayesian linear models from the Bayesian-NN list, and Part 8 is Covariances for assimilation from the variational list. Parts 9 to 17 are new: sketching, sparse and intrinsic precisions, matrix functions and stochastic estimates, BayesCG, GP predictions at scale and state space beyond the filter on [the linear-algebra page](#tutorials-linalg), elliptic solves (Part 11) on [the PDE page](#tutorials-pde), and latent Gaussian models (Part 16) and linear retrievals (Part 17) on [the optimisation page](#tutorials-optim).

**kernellib.** Parts 0 to 10 are the GP list, with the spectral view (Part 1) ahead of operators (Part 2) and feature maps (Part 3). The Bayesian-NN list adds 4.02 (KRR, MAP linear regression and the GP mean), and the Gaussianization list adds 5.02 (MMD and energy distance as sample-quality metrics) and merges its CKA baseline into 5.01.

**vardax.** Parts 0 to 16 are the variational list and Part 17 (physics penalties on a continuous field) is the neural-field list. The filter list's 3D-Var-against-Kalman section merges into 4.01, and its 4D-Var-against-differentiable-EnKF section is 5.02.

**functax and geonnax.** The [fields page](#tutorials-nf) reads the neural-field list as one expansion of a field, [from fixed bases to learned ones and to operators](#tutorials-nf-one-expansion). functax Parts 0 to 2 come first: a field as a function of its coordinates, fixed bases with their coefficients, and parametrised bases; they are new, apart from the Bayesian-NN list's fixed feature maps, which move into Part 1. geonnax follows in two tracks and their hybrids: the coordinate track (Parts 0 to 6: the MLP as a composed basis, encodings, SIREN, multiplicative filter networks, factorised fields, conditioning, and space-time and vector fields), the operator track (Parts 7 and 8: spectral operators, then local, multiscale and time-stepping operators), and the hybrids where they meet (Part 9: functa, operators queried at any coordinate, GeoFNO). The operator track and the hybrids are new, because the master list has no operators. Part 10 (output heads and constraints) is the Bayesian-NN list. functax Parts 3 to 13 take each operation in depth on [the discretisation page](#tutorials-disc) (geometry, interpolation, scattered data, differentiation, projection, transforms, filters, transfer between grids, the sphere and a methane capstone), except Part 7, the quadrature rules, which opens [the integration page](#tutorials-integ).

**argminax.** [The optimisation page](#tutorials-optim) starts it from a minimum and the Gaussian there (Part 0), then follows the solved track (Parts 1 to 6: solvers, the Laplace posterior, retrieval diagnostics, the implicit adjoint, adjoint variants, latent Gaussian models), the trained track (Part 7, the Bayesian learning rule), both at once (Part 8) and Bayesian optimisation (Part 9). Part 5 (adjoint variants) is the variational list and Part 8 (Gaussian posteriors at and around a minimum) the Bayesian-NN list; they were Parts 1 and 0 before the list was drawn.

**integrix.** [The integration page](#tutorials-integ) follows one integral in two tracks: quadrature, where the integrand can be evaluated anywhere (Parts 0 to 6), and ODEs, where it depends on the solution (Parts 7, 8 and 11), then the hybrids (Parts 12, 13 and 16). Parts 9 and 10 (stiff and fast terms, semi-Lagrangian departure points) step PDEs, so they are on [the PDE page](#tutorials-pde). Part 14 (scans and checkpoints) is the variational list and Part 15 (neural differential equations) the neural-field list; they were Parts 0 and 1 before the list was drawn.

**gridax, spectraldiffx and sesmax.** [The PDE page](#tutorials-pde) follows the method of lines: gridax's local stencils on a C-grid (Parts 0 to 7, with models written by hand in 8 and 9) and spectraldiffx's global modes (Parts 0 to 5) discretise space, integrix steps, and sesmax builds the models (Parts 0 to 12) and learns a closure (Part 18). sesmax's estimation parts (13 to 16 and 19) and its assimilation part (17, which was Part 0) are on [the variational page](#tutorials-var).

**geotoolz and xrtoolz.** [The data page](#tutorials-data) gives each package of the workspace a series, along the data levels from search and read to tile, operate, stitch and write, in a raster track (geotoolz) and an xarray track (xrtoolz).

**diagnostix.** One Part 0 of probabilistic skill scores: 00 and 01 from the filter list (rank histograms, spread–skill, CRPS), 02 from the Gaussianization list (PIT and coverage for flows), 03 from the Bayesian-NN list (reliability diagrams and calibration error). pyrox GP 17.2 on scoring a GP is a candidate to join it.

**pipekit.** Each of its seven packages has a series. pipekit-ops and pipekit-array open [the data page](#tutorials-data); pipekit-train, -evaluate, -experiment and -jax make up [the experiments page](#tutorials-exp); pipekit-cycle is on the two DA pages. pipekit-cycle Part 0 (protocols and adjoints) is the variational and filter lists, and Parts 1 to 3 are on the variational page; the filter list's cycle-composition section merges into 0.02, which the existing pipekit docs tutorials partly cover. pipekit-train Part 5 (variational models in a `TrainingLoop`) is the variational list; it was Part 0 before the list was drawn, so the series can start from a plain `TrainingLoop`.

(library-tutorials-links)=
## Linking across libraries

A tutorial never repeats another library's material; it links to it.
Each library's curriculum page lists, after each part, the tutorials of other libraries that a reader needs first ("Links out"); the subject pages hold those lists today.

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
Its section on the curriculum points here, so a library starting its series takes its parts from this map, and a section is written once, in one library.

(library-tutorials-elsewhere)=
## What stays outside the libraries

- **The research notebook** keeps the applied case studies of every list, and the sections each page lists under "Owned elsewhere".
- **Missing features** are listed at the end of each subject page with the master IDs that wait on them. They are reported to the owner of the library that would hold them; a tutorial is not written around a missing feature.
- **Dropped sections** are named on the subject page that drops them, with the reason.
