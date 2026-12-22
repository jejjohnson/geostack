---
title: "Variational data assimilation: the tutorial map"
subtitle: "GeoStack · library tutorials · 22 December 2026"
short_title: "Variational DA"
description: "Data assimilation, variational and ensemble: vardax's own list of 63 notebooks in 26 chapters, each with its level, its role and what you call in it, with the topics other libraries teach and what is missing."
label: "tutorials-var"
date: "2026-12-22"
keywords: ["tutorials", "variational data assimilation", "4DVar", "vardax", "pipekit-cycle", "argminax", "integrix", "gaussx", "sesmax", "plumax", "pipekit-train"]
---

+++ {"part": "abstract"}

A model drifts and an instrument sees only part of the picture, and data assimilation puts the two together.
This page lists vardax's 63 notebooks, which teach the variational methods and filterax's ensemble filters as one subject, from one measurement to applications in the ocean, the atmosphere and on land.
Under it are the topics of the variational master list that other libraries teach, and four items that are missing.

+++

Each library's list was copied from its own contents page on 22 December 2026, so its chapters, numbers and tags are the ones you find there.
[Levels, roles and what you call](#library-tutorials-tags) says what the tags mean, and most of the text around the lists is from 8 December.
The list this page had before, with the master-list IDs, the key equations and the sources, is [in the history](https://github.com/jejjohnson/geostack/blob/e27578d/docs/tutorials/library/tutorials_variational_da.md).

(tutorials-var-vardax)=
## vardax: Correct the forecast (63 notebooks)

These are vardax's own chapters and notebooks, with vardax's numbers, so 1.1 is the same notebook here and there.
[vardax's page](https://jejjohnson.github.io/vardax/notebooks/tutorials/) is the source: it also gives each chapter's objectives and equations, and lists what has to be built first.
★ marks its core path, and ⚒ a notebook that needs code we don't have yet.

:::{dropdown} The contents as a tree
```text
L1    sentence                Correct the forecast (63)        ★ = core path, ⚒ = needs new code
                              ├── I · One moment (13): how do you mix a guess with a measurement?
L2    noun                    │   ├── 1  The question
L3  ○ noun phrase             │   │   ├── ★ 1.1  A forecast, some data, one best guess  [El Niño]
L3  ○ adjective               │   │   ├──   1.2  Small errors grow: chaos, and the simplest fix, nudging  [eddies]
L3  ○ verb                    │   │   └── ★ 1.3  A fair test: twin experiments and the inverse crime  [eddies]
L2    noun                    │   ├── 2  What the instrument sees
L3  ◐ noun         structure  │   │   ├── ★ 2.1  Where it looks: gaps, points, tracks and footprints  [shallow water]
L3  ○ noun         structure  │   │   ├──   2.2  Which colours it adds up: spectral bands, after the physics  [methane spectrum]
L3  ◐ noun         structure  │   │   └──   2.3  What someone already did to it: averaging kernels, mixing instruments  [methane column]
L2    noun                    │   ├── 3  What you believed before
L3  ○ noun                    │   │   ├── ★ 3.1  One observation, spread out: in space, and to what you can't see  [shallow water]
L3  ◐ verb         primitive  │   │   ├──   3.2  How wrong is each? Both errors from forecast-minus-data  [QG]
L3  ○ adjective               │   │   └──   3.3  Errors that come in groups: correlation, scale and thinning  [QG]
L2    verb                    │   └── 4  One answer, three routes, and their limit
L3  ○ adverb       model      │       ├── ★ 4.1  Solve for it: optimal interpolation  [QG]
L3  ○ adverb       model      │       ├── ★ 4.2  Minimise for it: 3DVar, and instruments that aren't linear  [QG]
L3  ○ adverb       strategy   │       ├── ★ 4.3  Carry it in members: the ensemble update  [QG]
L3  ○ adjective               │       └──   4.4  When a Gaussian is the wrong shape: two answers, and limits  [boxes, plankton]
                              ├── II · Step by step: the filter (7): what if data keep arriving?
L2    verb                    │   ├── 5  The cycle
L3  ◐ verb         strategy   │   │   └── ★ 5.1  Forecast, correct, repeat, checked against the exact Kalman filter  [El Niño]
L2    adverb                  │   ├── 6  Move the members
L3  ○ adverb       strategy   │   │   ├── ★ 6.1  Perturb the data or take a square root: EnKF, ETKF, ESTKF  [eddies]
L3  ○ adverb       strategy   │   │   └──   6.2  One observation at a time: the serial EnSRF  [eddies]
L2    adverb                  │   ├── 7  Keep it alive
L3  ○ adverb       strategy   │   │   ├── ★ 7.1  Too sure of itself: inflation and model error  ⚒  [eddies]
L3  ○ adverb       primitive  │   │   ├── ★ 7.2  Links that aren't there: localisation, and the balance it breaks  [QG, shallow water]
L3  ○ adverb       strategy   │   │   └── ★ 7.3  A small problem at every grid point: LETKF  [QG]
L2    verb                    │   └── 8  Look back
L3  ○ verb         strategy   │       └──   8.1  Yesterday, given today: ensemble smoothers, and how far back to go  [eddies]
                              ├── III · All at once: the window (8): what if you fit the whole trajectory?
L2    verb                    │   ├── 9  One trajectory
L3  ◐ verb         model      │   │   ├── ★ 9.1  Fit the start: strong-constraint 4DVar, from many starting points  [eddies]
L3  ◐ adverb       strategy   │   │   ├── ★ 9.2  The gradient through time: adjoints, memory, and how to test one  [eddies, QG]
L3  ◐ noun         model      │   │   └── ★ 9.3  The model is wrong too: weak-constraint 4DVar  [QG]
L2    adverb                  │   ├── 10 Make it affordable
L3  ○ adverb       model      │   │   ├──   10.1 Easier coordinates: the control-variable transform  [QG]
L3  ○ adverb       model      │   │   ├── ★ 10.2 Linearise, solve, repeat: incremental 4DVar  [QG]
L3  ○ noun         model      │   │   ├──   10.3 Fewer unknowns: reduced bases  [QG]
L3  ○ noun         structure  │   │   └──   10.4 A field with no grid: neural-field 4DVar  [QG]
L2    verb                    │   └── 11 Window after window
L3  ◐ verb         setup      │       └──   11.1 Cycle it: forwards for a forecast, backwards for a record  [QG, shallow water]
                              ├── IV · Where they meet (6): which one, or both?
L2    verb                    │   ├── 12 Filter or window
L3  ○ verb                    │   │   └── ★ 12.1 The same window, two ways: when they agree, and what each costs  [El Niño, eddies]
L2    adverb                  │   ├── 13 Hybrids: take the best of both
L3  ○ noun         model      │   │   ├── ★ 13.1 Mix the covariances: the ensemble's and the fixed one  [QG]
L3  ○ adverb       model      │   │   ├──   13.2 A window without an adjoint: 4DEnVar  [QG]
L3  ○ adverb       model      │   │   ├──   13.3 Hybrid 4DVar, and who supplies the ensemble  ⚒  [QG]
L3  ○ adverb       strategy   │   │   └──   13.4 Gauss–Newton without an adjoint: the iterative ensemble smoother  [eddies]
L2    verb                    │   └── 14 Choose
L3  ○ verb                    │       └── ★ 14.1 Every method on one problem  [QG]
                              ├── V · Can you trust it? (6): are the error bars honest?
L2    verb                    │   ├── 15 How sure are you?
L3  ◐ noun phrase  model      │   │   ├──   15.1 Error bars from a minimum: Laplace, Gauss–Newton, ensembles  [eddies]
L3  ○ verb         primitive  │   │   ├──   15.2 When you know the truth: spread, rank histograms, CRPS  [QG]
L3  ○ verb         primitive  │   │   ├── ★ 15.3 When you don't: innovations, and how likely the data were  [QG]
L3  ○ verb         primitive  │   │   └──   15.4 Which observations helped?  [QG]
L2    adjective               │   └── 16 Bad data
L3  ○ adjective    structure  │       ├──   16.1 Outliers and quality control  [QG]
L3  ○ adjective               │       └──   16.2 An instrument with a bias  ⚒  [QG]
                              ├── VI · Not Gaussian (6): what if there are two likely answers?
L2    noun phrase             │   └── 17 Particles
L3  ○ verb         algorithm  │       ├──   17.1 Weight, then resample  [boxes]
L3  ○ adverb       setup      │       ├──   17.2 Look before you move: guided and auxiliary filters  [boxes]
L3  ◐ adverb       algorithm  │       ├──   17.3 Too many dimensions: the local particle filter  [QG]
L3  ○ adverb                  │       ├──   17.4 Move the particles: transport  ⚒  [boxes]
L3  ○ verb         primitive  │       ├──   17.5 Look back: particle smoothers  [boxes]
L3  ○ verb         algorithm  │       └──   17.6 Fit the model too: particle MCMC  [boxes]
                              ├── VII · The model has unknowns (6): what if the state isn't all you're missing?
L2    noun                    │   ├── 18 Parameters
L3  ◐ adjective               │   │   ├──   18.1 Can the data tell? Joint estimation and identifiability  [plankton]
L3  ○ adverb       strategy   │   │   ├──   18.2 No gradient: ensemble Kalman inversion, and when to stop  [plankton]
L3  ○ adverb       strategy   │   │   ├──   18.3 The family, and ES-MDA: which get the error bars right?  [plankton]
L3  ◐ adverb       strategy   │   │   └──   18.4 Sample, don't collapse: EKS and tempered SMC  [plankton]
L2    noun                    │   └── 19 Settings
L3  ◐ verb         strategy   │       ├──   19.1 Learn the weights in the cost: bilevel  [QG]
L3  ○ verb         algorithm  │       └──   19.2 Train through a filter  [eddies]
                              ├── VIII · Learn the parts (8): which piece should a network replace?
L2    noun                    │   ├── 20 The model
L3  ◐ noun                    │   │   ├──   20.1 Missing physics: neural closures  [QG]
L3  ○ noun         model      │   │   └──   20.2 A fast stand-in: for the model, or for the instrument  [QG, methane plume]
L2    noun                    │   ├── 21 The prior
L3  ◐ noun         strategy   │   │   ├──   21.1 States that look right: autoencoders and latent assimilation  [QG]
L3  ○ noun                    │   │   └──   21.2 A generative prior: diffusion and scores  ⚒  [QG]
L2    adverb                  │   ├── 22 The solver
L3  ◐ adverb       model      │   │   ├──   22.1 Unroll it and train it: 4DVarNet  [QG]
L3  ◐ adverb       algorithm  │   │   └──   22.2 Learn only the step: learned descent  [QG]
L2    adverb                  │   └── 23 All of it
L3  ◐ adverb       model      │       ├──   23.1 Skip the solver: amortised posteriors  [plankton]
L3  ○ verb         primitive  │       └──   23.2 Test before you trust: gates for anything learned  [QG]
                              └── IX · Put it to work (3): does it hold up on a real problem?
L1    sentence                    ├── 24 Ocean
L1  ○ sentence                    │   └──   24.1 Sea-level maps from satellite tracks  [QG, finer grid]
L1    sentence                    ├── 25 Atmosphere
L1  ○ sentence                    │   └──   25.1 One leak, several satellites: a methane rate over time  [methane plume]
L1    sentence                    └── 26 Land
L1  ○ sentence                        └──   26.1 Soil moisture between the rains  [soil bucket]
```
:::

### Part I · One moment

*How do you mix a guess with a measurement?*

(tutorials-var-vardax-1)=
#### 1 · The question

**Level 2 · noun.** The question: a forecast, some data, and what is true. [The chapter in vardax](https://jejjohnson.github.io/vardax/notebooks/tutorials/#da-ch1).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 1.1 ★ | A forecast, some data, one best guess | noun phrase | — | El Niño | Bayes with two numbers, the gain, error bars that shrink | new |
| 1.2 | Small errors grow: chaos, and the simplest fix, nudging | adjective | — | eddies | doubling time, how far ahead you can see, nudging too little and too much | new |
| 1.3 ★ | A fair test: twin experiments and the inverse crime | verb | — | eddies | truth, data and model; the same model twice; making the twin honest | new |

(tutorials-var-vardax-2)=
#### 2 · What the instrument sees

**Level 2 · noun.** What the instrument sees, as an operator on the model's state. [The chapter in vardax](https://jejjohnson.github.io/vardax/notebooks/tutorials/#da-ch2).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 2.1 ★ | Where it looks: gaps, points, tracks and footprints | noun | `InterpObs` (structure) | shallow water | masks, interpolation, footprints, the gradient test | rework, observation operators |
| 2.2 | Which colours it adds up: spectral bands, after the physics | noun | `CallableObs` (structure) | methane spectrum | response functions, saturated lines, averaging too early | new, on `CallableObs`, [radtrax](https://jejjohnson.github.io/radtrax/), [radiomax](https://jejjohnson.github.io/radiomax/) |
| 2.3 | What someone already did to it: averaging kernels, mixing instruments | noun | `AveragingKernel` (structure) | methane column | the retrieval's own prior, what skipping the kernel costs, two sensors at once | rework, observation operators, on `AveragingKernel`, `MultiInstrumentFusion` |

(tutorials-var-vardax-3)=
#### 3 · What you believed before

**Level 2 · noun.** What you believed before, as a covariance. [The chapter in vardax](https://jejjohnson.github.io/vardax/notebooks/tutorials/#da-ch3).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 3.1 ★ | One observation, spread out: in space, and to what you can't see | noun | — | shallow water | length scales, balance, gravity waves from a bad correction | new |
| 3.2 | How wrong is each? Both errors from forecast-minus-data | verb | `desroziers_R_estimate` (primitive) | QG | innovations, Desroziers' estimates, likelihood | rework, cycled assimilation, on `desroziers_R_estimate` |
| 3.3 | Errors that come in groups: correlation, scale and thinning | adjective | — | QG | correlated errors, what the grid can't see, thin, inflate or model | new |

(tutorials-var-vardax-4)=
#### 4 · One answer, three routes, and their limit

**Level 2 · verb.** Find the answer at one moment. [The chapter in vardax](https://jejjohnson.github.io/vardax/notebooks/tutorials/#da-ch4).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 4.1 ★ | Solve for it: optimal interpolation | adverb | `OptimalInterpolation` (model) | QG | the gain, operators instead of matrices, the analysis error | new, on `OptimalInterpolation` |
| 4.2 ★ | Minimise for it: 3DVar, and instruments that aren't linear | adverb | `ThreeDVar` (model) | QG | the cost, its gradient, agreement with 4.1, a nonlinear instrument | new, on `ThreeDVar` |
| 4.3 ★ | Carry it in members: the ensemble update | adverb | `ETKF` (strategy) | QG | anomalies, sampling noise, agreement as the ensemble grows | new, on `ETKF`, `StochasticEnKF` |
| 4.4 | When a Gaussian is the wrong shape: two answers, and limits | adjective | — | boxes, plankton | two peaks, a mean nobody believes, logs and negative plankton | new |

### Part II · Step by step: the filter

*What if data keep arriving?*

(tutorials-var-vardax-5)=
#### 5 · The cycle

**Level 2 · verb.** Forecast, correct, repeat. [The chapter in vardax](https://jejjohnson.github.io/vardax/notebooks/tutorials/#da-ch5).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 5.1 ★ | Forecast, correct, repeat, checked against the exact Kalman filter | verb | `SquareRootKF` (strategy) | El Niño | the cycle, where the spread settles, ensemble against exact, a filter that stops listening | rework, [ensemble filtering](https://jejjohnson.github.io/sesmax/data-assimilation-etkf/) in sesmax, on `SquareRootKF`, `ETKF` |

(tutorials-var-vardax-6)=
#### 6 · Move the members

**Level 2 · adverb.** By moving the members, one way or another. [The chapter in vardax](https://jejjohnson.github.io/vardax/notebooks/tutorials/#da-ch6).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 6.1 ★ | Perturb the data or take a square root: EnKF, ETKF, ESTKF | adverb | `StochasticEnKF` (strategy) | eddies | extra sampling noise, the symmetric root, small ensembles | new, on `StochasticEnKF`, `ETKF`, `ESTKF` |
| 6.2 | One observation at a time: the serial EnSRF | adverb | `EnSRF_Serial` (strategy) | eddies | scalar updates, order, whitening correlated errors | new, on `EnSRF_Serial` |

(tutorials-var-vardax-7)=
#### 7 · Keep it alive

**Level 2 · adverb.** With a filter that keeps listening. [The chapter in vardax](https://jejjohnson.github.io/vardax/notebooks/tutorials/#da-ch7).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 7.1 ★ ⚒ | Too sure of itself: inflation and model error | adverb | `MultiplicativeInflator` (strategy) | eddies | spread against error, multiplicative, relaxation, adaptive, real model noise | new, on `MultiplicativeInflator`, `RTPS`, `inflate_adaptive` |
| 7.2 ★ | Links that aren't there: localisation, and the balance it breaks | adverb | `localize` (primitive) | QG, shallow water | sampling noise on a map, tapers, radius, what to localise | new, on `gaspari_cohn`, `localize` |
| 7.3 ★ | A small problem at every grid point: LETKF | adverb | `LETKF` (strategy) | QG | local analyses, few members, smooth joins | new, on `LETKF` |

(tutorials-var-vardax-8)=
#### 8 · Look back

**Level 2 · verb.** Look back, and correct yesterday. [The chapter in vardax](https://jejjohnson.github.io/vardax/notebooks/tutorials/#da-ch8).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 8.1 | Yesterday, given today: ensemble smoothers, and how far back to go | verb | `EnKS` (strategy) | eddies | reused weights, lag, false links through time, the exact smoother | new, on `EnKS`, `FixedLagSmoother`, `EnsembleRTS` |

### Part III · All at once: the window

*What if you fit the whole trajectory?*

(tutorials-var-vardax-9)=
#### 9 · One trajectory

**Level 2 · verb.** Fit one trajectory to a whole window. [The chapter in vardax](https://jejjohnson.github.io/vardax/notebooks/tutorials/#da-ch9).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 9.1 ★ | Fit the start: strong-constraint 4DVar, from many starting points | verb | `StrongFourDVar` (model) | eddies | the cost along a window, wrong minima, many starts, growing the window | rework, model-based 4DVar, on `StrongFourDVar` |
| 9.2 ★ | The gradient through time: adjoints, memory, and how to test one | adverb | `RecursiveCheckpointAdjoint` (strategy) | eddies, QG | reverse mode by hand, checkpoints, two tests, how far back a gradient means anything | rework, [gradient horizon](https://jejjohnson.github.io/sesmax/window-horizon-table/) in sesmax, on `RecursiveCheckpointAdjoint` |
| 9.3 ★ | The model is wrong too: weak-constraint 4DVar | noun | `WeakFourDVar` (model) | QG | model error as an unknown, the dial between model and data, bias in the model | rework, weak-constraint 4DVar, on `WeakFourDVar` |

(tutorials-var-vardax-10)=
#### 10 · Make it affordable

**Level 2 · adverb.** With fewer runs of the model. [The chapter in vardax](https://jejjohnson.github.io/vardax/notebooks/tutorials/#da-ch10).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 10.1 | Easier coordinates: the control-variable transform | adverb | `IncrementalFourDVar` (model) | QG | whitening the prior, the condition number, steps before and after | new, on `IncrementalFourDVar` |
| 10.2 ★ | Linearise, solve, repeat: incremental 4DVar | adverb | `IncrementalFourDVar` (model) | QG | inner and outer loops, a coarse inner model, when it fails | new, on `IncrementalFourDVar` |
| 10.3 | Fewer unknowns: reduced bases | noun | `ReducedBasisFourDVar` (model) | QG | patterns from a long run, waves, wavelets, what falls outside | new, on `ReducedBasisFourDVar`, `eof_basis` |
| 10.4 | A field with no grid: neural-field 4DVar | noun | `NeuralFieldParameterization` (structure) | QG | coordinates in, state out; the equation as a penalty; point data | new, on `NeuralFieldParameterization`, [#88](https://github.com/jejjohnson/vardax/issues/88) |

(tutorials-var-vardax-11)=
#### 11 · Window after window

**Level 2 · verb.** Go from one window to the next. [The chapter in vardax](https://jejjohnson.github.io/vardax/notebooks/tutorials/#da-ch11).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 11.1 | Cycle it: forwards for a forecast, backwards for a record | verb | `VarDACycle` (setup) | QG, shallow water | overlap, the covariance between windows, the shock at the start | rework, cycled assimilation, on `VarDACycle`, `VarSmootherCycle` |

### Part IV · Where they meet

*Which one, or both?*

(tutorials-var-vardax-12)=
#### 12 · Filter or window

**Level 2 · verb.** Compare the filter with the window. [The chapter in vardax](https://jejjohnson.github.io/vardax/notebooks/tutorials/#da-ch12).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 12.1 ★ | The same window, two ways: when they agree, and what each costs | verb | — | El Niño, eddies | one prior and one data set, agreement, two different ways to fail, cost | new |

(tutorials-var-vardax-13)=
#### 13 · Hybrids: take the best of both

**Level 2 · adverb.** By mixing the two families. [The chapter in vardax](https://jejjohnson.github.io/vardax/notebooks/tutorials/#da-ch13).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 13.1 ★ | Mix the covariances: the ensemble's and the fixed one | noun | `OptimalInterpolation` (model) | QG | old knowledge and today's, the weight, small ensembles | new, on `OptimalInterpolation`, `ThreeDVar` |
| 13.2 | A window without an adjoint: 4DEnVar | adverb | `OptimalInterpolation` (model) | QG | weights on members, localising in time, what is lost | new, on `OptimalInterpolation` |
| 13.3 ⚒ | Hybrid 4DVar, and who supplies the ensemble | adverb | `IncrementalFourDVar` (model) | QG | the mixture inside a window, two systems side by side, recentring | new, on `IncrementalFourDVar`, `LETKF` |
| 13.4 | Gauss–Newton without an adjoint: the iterative ensemble smoother | adverb | `IES` (strategy) | eddies | regression in place of a Jacobian, repeated steps, long windows | new, on `IES` |

(tutorials-var-vardax-14)=
#### 14 · Choose

**Level 2 · verb.** Choose a method, on one budget. [The chapter in vardax](https://jejjohnson.github.io/vardax/notebooks/tutorials/#da-ch14).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 14.1 ★ | Every method on one problem | verb | — | QG | one budget, tuning and test years, error, spread and cost | new |

### Part V · Can you trust it?

*Are the error bars honest?*

(tutorials-var-vardax-15)=
#### 15 · How sure are you?

**Level 2 · verb.** Check the error bars. [The chapter in vardax](https://jejjohnson.github.io/vardax/notebooks/tutorials/#da-ch15).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 15.1 | Error bars from a minimum: Laplace, Gauss–Newton, ensembles | noun phrase | `LaplaceCovariance` (model) | eddies | curvature, what it can't see, error bars along the window | rework, posterior uncertainty, on `LaplaceCovariance`, `GaussNewtonHessian` |
| 15.2 | When you know the truth: spread, rank histograms, CRPS | verb | `crps_ensemble` (primitive) | QG | spread against error, ranks, one score for both | new, on `rank_histogram`, `crps_ensemble` |
| 15.3 ★ | When you don't: innovations, and how likely the data were | verb | `innovation_statistics` (primitive) | QG | the innovation test, likelihood, comparing models and settings | new, on `innovation_statistics`, `log_likelihood` |
| 15.4 | Which observations helped? | verb | `dfs_from_gain` (primitive) | QG | information per observation, leaving a group out, where to look next | new, on `dfs_from_gain` |

(tutorials-var-vardax-16)=
#### 16 · Bad data

**Level 2 · adjective.** Wrong or biased: data that shouldn't be trusted as they are. [The chapter in vardax](https://jejjohnson.github.io/vardax/notebooks/tutorials/#da-ch16).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 16.1 | Outliers and quality control | adjective | `StudentTObs` (structure) | QG | the background check, robust errors, a check that rejects the truth | new, on `normalized_innovation`, `StudentTObs` |
| 16.2 ⚒ | An instrument with a bias | adjective | — | QG | a bias in the state, anchors, telling it from model error | new |

### Part VI · Not Gaussian

*What if there are two likely answers?*

(tutorials-var-vardax-17)=
#### 17 · Particles

**Level 2 · noun phrase.** An answer of any shape, held by weighted particles. [The chapter in vardax](https://jejjohnson.github.io/vardax/notebooks/tutorials/#da-ch17).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 17.1 | Weight, then resample | verb | `particle_filter` (algorithm) | boxes | weights, the effective number, when to resample, two peaks kept | new, on `particle_filter`, `bootstrap` |
| 17.2 | Look before you move: guided and auxiliary filters | adverb | `guided` (setup) | boxes | proposals that see the data, an ensemble filter as a proposal | new, on `guided`, `auxiliary`, `EnKFProposal` |
| 17.3 | Too many dimensions: the local particle filter | adverb | `localized_particle_filter` (algorithm) | QG | collapse on a map, local weights, joining the pieces | rework, [localised SMC](https://jejjohnson.github.io/filterax/notebooks/smc-lorenz96-localized/) in filterax, on `localized_particle_filter` |
| 17.4 ⚒ | Move the particles: transport | adverb | — | boxes | optimal transport in place of resampling, what it keeps and what it costs | new |
| 17.5 | Look back: particle smoothers | verb | `backward_sample` (primitive) | boxes | ancestors that run out, backward sampling, when did it switch off? | new, on `genealogy`, `backward_sample` |
| 17.6 | Fit the model too: particle MCMC | verb | `pmmh` (algorithm) | boxes | a noisy likelihood that is still exact, tuning, Gibbs | new, on `pmmh`, `particle_gibbs` |

### Part VII · The model has unknowns

*What if the state isn't all you're missing?*

(tutorials-var-vardax-18)=
#### 18 · Parameters

**Level 2 · noun.** The unknown numbers inside the model. [The chapter in vardax](https://jejjohnson.github.io/vardax/notebooks/tutorials/#da-ch18).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 18.1 | Can the data tell? Joint estimation and identifiability | adjective | — | plankton | sensitivities, combinations that hide, which measurement to add | rework, parameter estimation |
| 18.2 | No gradient: ensemble Kalman inversion, and when to stop | adverb | `EKI` (strategy) | plankton | derivative-free steps, staying in the ensemble's span, fitting the noise | new, on `EKI`, `TEKI`, `DataMisfitController` |
| 18.3 | The family, and ES-MDA: which get the error bars right? | adverb | `UKI` (strategy) | plankton | inversion, sigma points, fresh noise on the data, spread against the exact one | new, on `EKI`, `UKI`, `ETKI` |
| 18.4 | Sample, don't collapse: EKS and tempered SMC | adverb | `EKS` (strategy) | plankton | a sampler with no gradient, tempering, weights that stay alive | rework, [tempered SMC against EKI](https://jejjohnson.github.io/filterax/notebooks/smc-tempered-vs-eki/) in filterax, on `EKS`, `TemperedSMC` |

(tutorials-var-vardax-19)=
#### 19 · Settings

**Level 2 · noun.** The settings of the method itself. [The chapter in vardax](https://jejjohnson.github.io/vardax/notebooks/tutorials/#da-ch19).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 19.1 | Learn the weights in the cost: bilevel | verb | `ImplicitAdjoint` (strategy) | QG | the inner and outer problem, implicit gradients, training and test data | rework, bilevel optimisation, on `ImplicitAdjoint` |
| 19.2 | Train through a filter | verb | `differentiable_assimilate` (algorithm) | eddies | likelihood as a loss, gradients that explode, cutting them short | new, on `differentiable_assimilate`, `TruncatedAdjoint` |

### Part VIII · Learn the parts

*Which piece should a network replace?*

(tutorials-var-vardax-20)=
#### 20 · The model

**Level 2 · noun.** The model, with a learned part. [The chapter in vardax](https://jejjohnson.github.io/vardax/notebooks/tutorials/#da-ch20).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 20.1 | Missing physics: neural closures | noun | — | QG | what a coarse grid drops, offline and online training, long-run stability | rework, neural closures |
| 20.2 | A fast stand-in: for the model, or for the instrument | noun | `plumax.lagrangian.FootprintEmulator` (model) | QG, methane plume | values and slopes, states it has never seen, when it pays | new, on `FootprintEmulator` in [plumax](https://jejjohnson.github.io/plumax/) |

(tutorials-var-vardax-21)=
#### 21 · The prior

**Level 2 · noun.** The prior, learned from past states. [The chapter in vardax](https://jejjohnson.github.io/vardax/notebooks/tutorials/#da-ch21).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 21.1 | States that look right: autoencoders and latent assimilation | noun | `LatentETKF` (strategy) | QG | the small space, latent 3DVar and filters, what it can't represent | rework, prior pre-training, on `LatentETKF` |
| 21.2 ⚒ | A generative prior: diffusion and scores | noun | — | QG | learning a score, guidance by data, samples in place of one map | new |

(tutorials-var-vardax-22)=
#### 22 · The solver

**Level 2 · adverb.** By a solver that has learned how to walk. [The chapter in vardax](https://jejjohnson.github.io/vardax/notebooks/tutorials/#da-ch22).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 22.1 | Unroll it and train it: 4DVarNet | adverb | `FourDVarNet2D` (model) | QG | steps as layers, gradients through the solver, a fair baseline | rework, notebooks 02 to 06 and 08, on `FourDVarNet2D` |
| 22.2 | Learn only the step: learned descent | adverb | `learned_descent` (algorithm) | QG | your cost, a learned walk, speed against a guarantee | rework, learning the gradient update, on `learned_descent` |

(tutorials-var-vardax-23)=
#### 23 · All of it

**Level 2 · adverb.** In one pass, with no solver at all. [The chapter in vardax](https://jejjohnson.github.io/vardax/notebooks/tutorials/#da-ch23).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 23.1 | Skip the solver: amortised posteriors | adverb | `AmortizedPosterior` (model) | plankton | simulated pairs, one pass, what happens off the training data | rework, amortized posterior, on `AmortizedPosterior` |
| 23.2 | Test before you trust: gates for anything learned | verb | `simulation_based_calibration` (primitive) | QG | values, slopes, agreement, calibration, in that order | new, on `assert_adjoint_calibrated`, `assert_posterior_agreement`, `simulation_based_calibration` |

### Part IX · Put it to work

*Does it hold up on a real problem?*

(tutorials-var-vardax-24)=
#### 24 · Ocean

**Level 1 · sentence.** Sea-level maps from satellite tracks. [The chapter in vardax](https://jejjohnson.github.io/vardax/notebooks/tutorials/#da-ch24).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 24.1 | Sea-level maps from satellite tracks | sentence | — | QG, finer grid | tracks, held-back data, interpolation against physics against learning | new |

(tutorials-var-vardax-25)=
#### 25 · Atmosphere

**Level 1 · sentence.** A methane rate over time, from several satellites. [The chapter in vardax](https://jejjohnson.github.io/vardax/notebooks/tutorials/#da-ch25).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 25.1 | One leak, several satellites: a methane rate over time | sentence | — | methane plume | one operator per sensor, wind errors, biases, the total | new, with [plumax](https://jejjohnson.github.io/plumax/) |

(tutorials-var-vardax-26)=
#### 26 · Land

**Level 1 · sentence.** Soil moisture between the rains. [The chapter in vardax](https://jejjohnson.github.io/vardax/notebooks/tutorials/#da-ch26).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 26.1 | Soil moisture between the rains | sentence | — | soil bucket | surface to roots, uncertain rain, limits, a drainage rate | new |

(tutorials-var-others)=
## Taught in the lists of other subjects

These belong to this subject too, and each one is taught in the list of the library that owns it.

| Topic | Chapters |
| --- | --- |
| Training with pipekit-train | [vardax 22 · The solver](#tutorials-var-vardax-22), [pipekit 16 · A fit is an operator](#tutorials-exp-pipekit-16) |
| Protocols and adjoints | [pipekit 6 · A simulation is a cycle](#tutorials-exp-pipekit-6), [pipekit 13 · Forecast, then analysis](#tutorials-exp-pipekit-13) |
| Assimilation cycles | [pipekit 13 · Forecast, then analysis](#tutorials-exp-pipekit-13) |
| Other shapes of a cycle | [pipekit 14 · A reanalysis production run](#tutorials-exp-pipekit-14) |
| The seams beyond the three | [pipekit 13 · Forecast, then analysis](#tutorials-exp-pipekit-13) |
| Adjoint variants | [argminax 10 · Differentiate the answer](#tutorials-optim-argminax-10) |
| Scans and checkpoints | [integrix 14 · Gradients through time](#tutorials-integ-integrix-14) |
| Covariances for assimilation | [gaussx 6 · It only knows its neighbours](#tutorials-linalg-gaussx-6) |
| Assimilation into plume models | [plumax 33 · Invert the planet](#tutorials-methane-plumax-33) |
| Variational models in a TrainingLoop | [pipekit 16 · A fit is an operator](#tutorials-exp-pipekit-16) |

(tutorials-var-elsewhere)=
## Owned elsewhere

- **gaussx**: the Bayesian update in prior, likelihood and posterior form [0.1] is [gaussx chapter 3](#tutorials-linalg-gaussx-3) (filter 0.2 duplicates it).
- **gaussx**: the Gaussian–Gaussian closure in covariance and information form [0.2] is [gaussx chapter 3](#tutorials-linalg-gaussx-3) Parameterisations (filter 0.9 duplicates it).
- **gaussx and filterax**: the Kalman update derived from scratch [0.3] is [gaussx chapter 13](#tutorials-linalg-gaussx-13) Kalman filter and RTS smoother, with [filter 0.3]. vardax keeps its own derivation of BLUE for OI (5.1).
- **research notebook**: SSH satellite interpolation with `FourDVarNet2D` [20.2], methane single-overpass retrieval [20.3] (the model side is plumax's `solve_coupled`), and multi-instrument fusion of TROPOMI, EMIT and GHGSat [20.4]. They are applied case studies.

(tutorials-var-missing)=
## Missing

Missing in vardax (reported, not written):
- `ConditionalFlowHead` [11.3]: a stub that raises `NotImplementedError` until `gauss_flows` is a dependency.
- `ScoreDiffusionHead` [11.4]: a stub that raises until a diffrax reverse-SDE pipeline lands.
- A plugin or entry-point mechanism for third-party methods [19.3]: nothing in `src/` or `pyproject.toml` defines one, so the tutorial has nothing to teach.
- A two-level Lorenz-96 class: the master list's 2.2 covers it, but vardax has only `Lorenz63` and `Lorenz96`; the two-level right-hand side is written by hand in V notebook `13_neural_closure_L96`.
