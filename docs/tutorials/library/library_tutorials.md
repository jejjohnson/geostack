---
title: "Library tutorials: one map for the stack"
subtitle: "GeoStack · library tutorials · 8 December 2026"
short_title: "Library tutorials"
description: "The six tutorial master lists of the research notebook (Gaussian processes, Bayesian neural networks, neural fields, filtering and variational data assimilation, Gaussianization), with every section placed in the library that will teach it, and a master list of its own for each core library (gaussx, functax, argminax, integrix, pipekit). This page gives the rule that places a section, the merged tutorial series of each library, and how one library's tutorials link to another's instead of repeating them."
label: "library-tutorials"
date: "2026-12-08"
keywords: ["tutorials", "curriculum", "master list", "GeoStack", "cross-links"]
---

+++ {"part": "abstract"}

The research notebook holds six tutorial master lists, one per subject.
Each of their sections now has an owner: the library whose public names it teaches, which writes it into its own tutorial series under the [`repo-tutorials`](#library-tutorials-skill) standard.
The five core libraries (gaussx, functax, argminax, integrix and pipekit) also have a master list of their own, which takes the parts the subjects gave them and adds the rest of the library.
Sixteen libraries and five more pipekit packages own about 740 tutorials between them, from pyrox with 140 to plumax with one.
Applied case studies stay in the research notebook, and sections that need a feature the stack lacks are listed as missing and reported to the library's owner, not written.
A tutorial that needs background from another library links to that library's tutorial instead of repeating it.

+++

(library-tutorials-subjects)=
## The six subjects

Each subject has its own page, which lists every section of its master list under the library that owns it, with the part and notebook number it has there.

| Subject | Master list | Main owners | Page |
| --- | --- | --- | --- |
| Gaussian processes | `projects/gaussian_processes` | pyrox, kernellib, gaussx | [Gaussian processes](#tutorials-gp) |
| Bayesian neural networks | `projects/bayesian_nns` | pyrox, argminax, geonnax | [Bayesian NNs](#tutorials-bnn) |
| Fields, bases and operators | `projects/neural_fields` | functax, geonnax, vardax, integrix | [Fields and operators](#tutorials-nf) |
| Filtering DA | `projects/assimilation` (filter) | filterax, diagnostix | [Filtering DA](#tutorials-filter) |
| Variational DA | `projects/assimilation` (variational) | vardax, pipekit-cycle | [Variational DA](#tutorials-var) |
| Gaussianization | `projects/gaussianization` | gauss_flows, rbig | [Gaussianization](#tutorials-gauss) |

Every master-list path is under `research_notebook/projects/` and ends in `TUTORIAL_MASTER_LIST.md` (the two assimilation lists end in `_FILTER.md` and `_VARIATIONAL.md`).
Master-list IDs stay in brackets on every line, so a section can be traced back to its list.

(library-tutorials-core)=
## The core libraries

The core libraries sit under every subject, so the subject lists reach only part of each.
Each has its own page, which is the library's whole curriculum from Part 0: it keeps the parts a subject page placed, as short entries that link to their tables, and adds new parts for the public names no subject list reached.
Each page is organised around one idea, given as a labelled equation at its top, and splits into tracks where the library has two families of methods.

| Library | Organising idea | Notebooks | Page |
| --- | --- | --- | --- |
| gaussx | one density, two costly terms (a solve and a log-determinant) | 76 | [gaussx](#tutorials-gaussx) |
| functax | five operations on a field, each a linear map with an adjoint | 61 | [functax](#tutorials-functax) |
| integrix | one integral as a weighted sum, taken once or step by step | 55 | [integrix](#tutorials-integrix) |
| argminax | one minimum and the Hessian there | 39 | [argminax](#tutorials-argminax) |
| pipekit | a pipeline as a composition of operators | 65 | [pipekit](#tutorials-pipekit) |

The pages were checked against each library's `origin/main` of 5 and 6 December 2026, and every name on them is in the library's exports.
Where two pages taught the same thing, one kept it: where quadrature weights come from is functax Part 7.00, and integrix Part 0 measures how the error of those rules falls.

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

Each library numbers its own series from Part 0.
Where two subject lists gave a library parts with the same number, the merged numbers below win, and the subject pages already use them.
Part numbers are provisional until the order of work is decided; a library's `docs/notebooks/tutorials.md` takes its parts from here when its first chapter is written.

| Library | Parts | Notebooks | From |
| --- | --- | --- | --- |
| pyrox | 0–24 | 140 | GP, BNN, Gaussianization |
| filterax | 0–12 | 82 | filtering DA |
| gaussx | 0–17 | 76 | core list, GP, BNN, variational DA |
| gauss_flows | 0–20 | 76 | Gaussianization |
| vardax | 0–17 | 62 | variational DA, filtering DA, fields |
| functax | 0–13 | 61 | core list, fields, BNN |
| integrix | 0–16 | 55 | core list, variational DA, fields |
| argminax | 0–9 | 39 | core list, BNN, variational DA |
| kernellib | 0–10 | 34 | GP, BNN, Gaussianization |
| geonnax | 0–10 | 29 | fields, BNN |
| pipekit-ops | 0–5 | 15 | core list |
| pipekit-train | 0–5 | 15 | core list, variational DA |
| pipekit-cycle | 0–3 | 13 | core list, variational DA, filtering DA |
| rbig | 0–1 | 11 | Gaussianization |
| pipekit-array | 0–3 | 9 | core list |
| diagnostix | 0 | 5 | filtering DA, Gaussianization, BNN |
| pipekit-jax | 0–2 | 5 | core list |
| pipekit-evaluate | 0–1 | 4 | core list |
| pipekit-experiment | 0–1 | 4 | core list |
| sesmax | 0 | 2 | variational DA |
| plumax | 0 | 1 | variational DA |

gauss_flows keeps the part and section codes of its curriculum page, whose Parts 0 to 8 are merged; its count is of master-list lines, and one merged notebook can cover two.

**pyrox.** Parts 0 to 14 are the GP list ([one Gaussian in four forms to applications](#tutorials-gp-pyrox)). Part 0 sets out the [four forms of the Gaussian](#tutorials-gp-four-forms) (moment, precision, spectral and state space), and Part 1 writes each form as a NumPyro program, in pyrox's three styles, and runs MAP and NUTS on it, because every later part, GP or Bayesian-NN, is written that way: the maths and the code are learnt together, as in the [scientific-ML course](#course-scientific-ml), whose [chapter 1](#course-scientific-ml-ch1) is probability as a modelling language. Parts 2 to 14 follow the four forms, then the approximations and the axes that cut across them. Parts 15 to 23 are the Bayesian-NN list ([Bayesian regression on features to Bayesian neural fields](#tutorials-bnn-pyrox)), and Part 24 is Flows in NumPyro from the [Gaussianization list](#tutorials-gauss-pyrox).

**gaussx.** Parts 0 to 6 are the GP list: foundations, then the operators of each of the four forms (Parts 1 to 4), iterative solvers and inference mechanics. Part 7 is Bayesian linear models from the Bayesian-NN list, and Part 8 is Covariances for assimilation from the variational list. Parts 9 to 17 come from [its own list](#tutorials-gaussx): sketching, sparse and intrinsic precisions, elliptic solves, matrix functions and stochastic estimates, BayesCG, GP predictions at scale, state space beyond the filter, latent Gaussian models and linear retrievals.

**kernellib.** Parts 0 to 10 are the GP list, with the spectral view (Part 1) ahead of operators (Part 2) and feature maps (Part 3). The Bayesian-NN list adds 4.04 (KRR, MAP linear regression and the GP mean), and the Gaussianization list adds 5.05 (MMD and energy distance as sample-quality metrics) and merges its CKA baseline into 5.03.

**vardax.** Parts 0 to 16 are the variational list and Part 17 (physics penalties on a continuous field) is the neural-field list. The filter list's 3D-Var-against-Kalman section merges into 4.03, and its 4D-Var-against-differentiable-EnKF section is 5.04.

**functax and geonnax.** The [fields page](#tutorials-nf) reads the neural-field list as one expansion of a field, [from fixed bases to learned ones and to operators](#tutorials-nf-one-expansion). functax Parts 0 to 2 come first: a field as a function of its coordinates, fixed bases with their coefficients, and parametrised bases; they are new, apart from the Bayesian-NN list's fixed feature maps, which move into Part 1. geonnax follows in two tracks and their hybrids: the coordinate track (Parts 0 to 6: the MLP as a composed basis, encodings, SIREN, multiplicative filter networks, factorised fields, conditioning, and space-time and vector fields), the operator track (Parts 7 and 8: spectral operators, then local, multiscale and time-stepping operators), and the hybrids where they meet (Part 9: functa, operators queried at any coordinate, GeoFNO). The operator track and the hybrids are new, because the master list has no operators. Part 10 (output heads and constraints) is the Bayesian-NN list. functax Parts 3 to 13 come from [its own list](#tutorials-functax) and take each operation in depth: geometry, interpolation, scattered data, differentiation, integration, projection, transforms, filters, transfer between grids, the sphere, and a methane capstone.

**argminax.** [Its own list](#tutorials-argminax) starts from a minimum and the Gaussian there (Part 0), then follows the solved track (Parts 1 to 6: solvers, the Laplace posterior, retrieval diagnostics, the implicit adjoint, adjoint variants, latent Gaussian models), the trained track (Part 7, the Bayesian learning rule), both at once (Part 8) and Bayesian optimisation (Part 9). Part 5 (adjoint variants) is the variational list and Part 8 (Gaussian posteriors at and around a minimum) the Bayesian-NN list; they were Parts 1 and 0 before the list was drawn.

**integrix.** [Its own list](#tutorials-integrix) follows one integral in two tracks: quadrature, where the integrand can be evaluated anywhere (Parts 0 to 6), and marches, where it depends on the solution (Parts 7 to 11), then the hybrids (Parts 12 to 16). Part 14 (scans and checkpoints) is the variational list and Part 15 (neural differential equations) the neural-field list; they were Parts 0 and 1 before the list was drawn.

**diagnostix.** One Part 0 of probabilistic skill scores: 00 to 02 from the filter list (rank histograms, spread–skill, CRPS), 03 from the Gaussianization list (PIT and coverage for flows), 04 from the Bayesian-NN list (reliability diagrams and calibration error). pyrox's Part 14.00 on scoring a GP is a candidate to join it.

**pipekit.** [Its own list](#tutorials-pipekit) gives each of its seven packages a series, around one pipeline of operators: pipekit-ops, pipekit-array, pipekit-cycle, pipekit-train, pipekit-evaluate, pipekit-experiment and pipekit-jax. pipekit-cycle Part 0 (protocols and adjoints) is the variational and filter lists; the filter list's cycle-composition section merges into 0.05, which the existing pipekit docs tutorials partly cover. pipekit-train Part 5 (variational models in a `TrainingLoop`) is the variational list; it was Part 0 before the list was drawn, so the series can start from a plain `TrainingLoop`.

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
