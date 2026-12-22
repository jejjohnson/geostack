---
title: "Optimisation and inverse problems: the tutorial map"
subtitle: "GeoStack · library tutorials · 22 December 2026"
short_title: "Optimisation and inverse problems"
description: "One minimum and the Hessian there, solved to a tolerance or trained: argminax's own list of 47 notebooks in 18 chapters, each with its level, its role and what you call in it."
label: "tutorials-optim"
date: "2026-12-22"
keywords: ["tutorials", "optimisation", "inverse problems", "retrievals", "Laplace approximation", "Gauss–Newton", "averaging kernel", "latent Gaussian models", "Bayesian learning rule", "Bayesian optimisation", "gaussx", "argminax"]
---

+++ {"part": "abstract"}

An inverse problem asks for the state that a measurement came from, and its answer is a Gaussian around a minimum: closed form when the forward model is linear, and the Hessian of a cost at the minimum when it is not.
This page shows how that one Hessian answers every question about the minimum.
Then it lists argminax's 47 notebooks, from the cost to applications in the atmosphere, on ice and in the ocean.

+++

Each library's list was copied from its own contents page on 22 December 2026, so its chapters, numbers and tags are the ones you find there.
[Levels, roles and what you call](#library-tutorials-tags) says what the tags mean, and most of the text around the lists is from 8 December.
The list this page had before, with the key equations and the sources, is [in the history](https://github.com/jejjohnson/geostack/blob/e27578d/docs/tutorials/library/tutorials_optimisation.md).

Ownership notes.

- argminax owns what happens at and around a minimum: the solvers optimistix lacks, the Laplace posterior as an operator, the retrieval diagnostics, the adjoints of a minimiser stopped early, the Newton loops of latent Gaussian models, the Bayesian learning rule as optax transforms, and the Bayesian-optimisation loop.
- argminax extends optimistix and optax instead of wrapping them, so `optx.minimise`, `optx.least_squares`, `optx.ImplicitAdjoint` and `optax.chain` appear in the notebooks as the floor they stand on, not as tutorials of their own.
- The costs come from the libraries that call argminax (vardax, radtrax, plumax, pyrox-gp, pyrox-lgm, pyrox-nn). The notebooks use small hand-written forward models, and the applied retrievals stay with those libraries and the research notebook.

(tutorials-optim-frame)=
## One minimum, one Hessian

An observation $\vect{y}$ is the state $\vect{x}$ seen through a forward model $h$ with noise, and the Bayesian answer is the posterior over the state.
Read as a cost $\mathcal{J}$, the negative log posterior has a minimiser, and the minimiser is a function of everything the cost was built from:

$$
\hat{\vect{x}}(\vect{y}, \gvect{\theta}) = \mathrm{argmin}_{\vect{x}} \mathcal{J}(\vect{x}; \vect{y}, \gvect{\theta})
$$ (eq-optim-argmin)

$$
\gmat{\Sigma}_{x \mid y}^{-1} = \nabla^2_{\vect{x}} \mathcal{J}(\hat{\vect{x}}; \vect{y}, \gvect{\theta})
$$ (eq-optim-one-hessian)

where $\vect{x} \in \mathbb{R}^{D_x}$ is the state, $\vect{y} \in \mathbb{R}^{D_y}$ the measurement, $\gvect{\theta} \in \mathbb{R}^{D_\theta}$ the parameters (the prior, the covariances, the parameters of the forward model) and $\mathcal{J}$ a scalar cost read as a negative log posterior.
When $h$ is linear the cost is quadratic, the minimiser is one solve and the Gaussian is exact, which is the first row of the table below; when it is not, a solver gives one value of $\hat{\vect{x}}$ and argminax asks five questions about the whole function.
The same Hessian answers all of them: a Gauss–Newton step solves with it, the Laplace posterior factors it, the averaging kernel compares it with the prior, the implicit adjoint solves with it once per direction, and the Bayesian learning rule ends on it.
Each step of the curriculum changes one thing about how that Hessian is reached or read.

| Step | What changes | Examples | Chapters |
| --- | --- | --- | --- |
| A linear retrieval | the forward model is linear, so the Gaussian is exact | interpolation as an operator, matrix-free conditioning, averaging kernel, information content | [gaussx chapter 12](#tutorials-linalg-gaussx-12) |
| A minimum and the Gaussian there | the cost read as a negative log posterior | a quadratic cost, the five questions on one retrieval | [argminax chapter 1](#tutorials-optim-argminax-1) |
| Where is the minimum? | the solver | Gauss–Newton with an inner CG, Levenberg–Marquardt, the dual solve, reparametrisation | argminax chapters [4](#tutorials-optim-argminax-4) to [6](#tutorials-optim-argminax-6) |
| How sharp is it? | the Hessian held as an operator | the Laplace posterior, marginal variances, a low-rank form, perturbation draws | [argminax chapter 7](#tutorials-optim-argminax-7) |
| How much came from the measurement? | the Hessian set against the prior | averaging kernel, degrees of freedom, information content, evidence | [argminax chapter 9](#tutorials-optim-argminax-9) |
| How does it move? | one more solve with the Hessian | the gain, a minimiser as a layer, an implicit adjoint inside a sampler | [argminax chapter 10](#tutorials-optim-argminax-10) |
| Stopped early | the iterations the gradient sees | `KStep`, `OneStep`, checkpointed unrolls | [argminax chapter 10](#tutorials-optim-argminax-10) |
| Latent Gaussian models | the form of the prior: precision, covariance or sites | damped Newton to the mode, fixed points over sites, Gaussian sites, INLA designs | [argminax chapter 8](#tutorials-optim-argminax-8), [gaussx chapter 12](#tutorials-linalg-gaussx-12) |
| Trained, not solved | a Gaussian carried in an optimiser's state | the Bayesian learning rule as optax transforms | [argminax chapter 14](#tutorials-optim-argminax-14) |
| Both at once | the two tracks on one problem | Laplace, the learning rule and continual learning on Bayesian-NN problems | argminax chapters [7](#tutorials-optim-argminax-7) and [14](#tutorials-optim-argminax-14) |
| No gradient | a surrogate of the cost in place of its gradient | Bayesian optimisation over a box | [argminax chapter 15](#tutorials-optim-argminax-15) |

The nonlinear case has two tracks that answer the same question, what Gaussian describes the state, from opposite ends.

| | Solved to a tolerance (argminax chapters [4](#tutorials-optim-argminax-4) to [10](#tutorials-optim-argminax-10)) | Trained, not solved ([argminax chapter 14](#tutorials-optim-argminax-14)) |
| --- | --- | --- |
| What runs | an optimistix solver, until a tolerance | an optax transform, one minibatch at a time |
| What reports convergence | optimistix `RESULTS` | nothing: it never runs to a tolerance |
| Where the Gaussian comes from | the Hessian at $\hat{\vect{x}}$ (`gauss_newton`, `laplace_mode`) | the optimiser state (`blr_posterior`) |
| Typical geoscience job | a retrieval, a 3D-Var or 4D-Var analysis | a Bayesian network or an emulator trained on many batches |

The tracks meet because the fixed point of the learning rule with the exact curvature is the Laplace posterior at the minimum, and `blr_posterior` returns the same `Laplace` object that `gauss_newton` builds, so the diagnostics of [argminax chapter 9](#tutorials-optim-argminax-9) read a training state unchanged ([argminax chapter 14](#tutorials-optim-argminax-14) shows it on one problem, and the Bayesian-NN problems of chapters [7](#tutorials-optim-argminax-7) and [14](#tutorials-optim-argminax-14) use both tracks).
[argminax chapter 15](#tutorials-optim-argminax-15) is for the case neither track covers: a cost that takes minutes per run or has no gradient.

**A retrieval as the running example.** Many chapters use the retrieval cost of Rodgers (2000), a measurement misfit plus a prior, because the quantities of retrieval theory (the gain, the averaging kernel, the degrees of freedom for signal) are readings of its Gauss–Newton Hessian. A methane column, an ocean state in 3D-Var or an emission field in 4D-Var all have this cost with a different forward model $h$.

(tutorials-optim-argminax)=
## argminax: The bottom of the valley (47 notebooks)

These are argminax's own chapters and notebooks, with argminax's numbers, so 1.1 is the same notebook here and there.
[argminax's page](https://jejjohnson.github.io/argminax/tutorials/) is the source: it also gives each chapter's objectives and equations, and lists what has to be built first.
★ marks its core path, and ⚒ a notebook that needs code we don't have yet.

:::{dropdown} The contents as a tree
```text
L1    sentence                The bottom of the valley (47)        ★ = core path, ⚒ = needs new code
                              ├── I · One valley (3): what are you minimising, and why?
L2    noun                    │   └── 1  The cost
L3  ○ noun                    │       ├── ★ 1.1  Where was the earthquake? Four unknowns, one cost, one lowest point  [earthquake]
L3  ◐ noun                    │       ├── ★ 1.2  Where the cost comes from: what you measured, what you believed  [methane column]
L3  ○ noun                    │       └── ★ 1.3  Four problems, one family: minimise, least squares, root, fixed point  [glacier bed]
                              ├── II · The machinery (7): how does a computer feel the slope?
L2    noun                    │   ├── 2  First derivatives
L3  ○ noun                    │   │   ├── ★ 2.1  Gradient, Jacobian, Hessian: what each one is, its shape, and how to check it  [earthquake]
L3  ○ verb         primitive  │   │   ├── ★ 2.2  Push forward, pull back: JVP, VJP, and what JAX does with your code  [methane column]
L3  ○ noun         primitive  │   │   ├── ★ 2.3  The adjoint: the transpose you never write down, and the test that proves it  [emission map]
L3  ○ verb         setup      │   │   ├── ★ 2.4  Write the push yourself: custom_jvp  [earthquake]
L3  ○ verb         setup      │   │   └──   2.5  Write the pull yourself: custom_vjp  [glacier bed]
L2    noun                    │   └── 3  Second derivatives
L3  ○ adverb                  │       ├── ★ 3.1  Curvature without a matrix: the Hessian times a vector  [glacier bed]
L3  ○ noun                    │       └── ★ 3.2  Five cheap Hessians: Gauss–Newton, Fisher, secant, low-rank, diagonal  [methane column]
                              ├── III · Where is the bottom? (12): how do you get there, and what gets in the way?
L2    adverb                  │   ├── 4  Every solver answers three questions: which way, how far, and what do you remember?
L3  ○ adverb                  │   │   ├── ★ 4.1  Follow the slope: step size, line search, and long thin valleys  [earthquake]
L3  ○ adverb                  │   │   ├──   4.2  Feel the curve: Newton, BFGS, L-BFGS, and mixing your own  [earthquake]
L3  ○ adverb       strategy   │   │   ├── ★ 4.3  Use the sum of squares: Gauss–Newton, Levenberg–Marquardt, trust regions  [methane column]
L3  ○ verb                    │   │   └── ★ 4.4  Inside the loop: step it yourself, watch it, stop it, pick it up again  [earthquake]
L2    adverb                  │   ├── 5  Make it work
L3  ○ adverb       strategy   │   │   ├── ★ 5.1  One push, one pull, repeat: conjugate gradients inside Gauss–Newton  [glacier bed]
L3  ○ adverb       primitive  │   │   ├──   5.2  Few data, many unknowns: solve on the small side  [emission map]
L3  ○ adverb                  │   │   ├──   5.3  Loops that settle: Picard, and learning from past steps (Anderson)  ⚒  [glacier bed]
L3  ○ verb                    │   │   └── ★ 5.4  Did it work? Which solver, when to stop, and what to try when it fails  [methane column]
L2    adjective               │   └── 6  Awkward valleys
L3  ○ adjective    structure  │       ├── ★ 6.1  Stay inside the walls: change the variable, or step and project back  [glacier bed, emission map]
L3  ○ adjective               │       ├──   6.2  Rules that tie unknowns together: multipliers and quadratic programs  ⚒  [emission map]
L3  ○ adjective               │       ├──   6.3  Corners in the cost: outliers, mostly-zero answers, proximal steps  ⚒  [earthquake, emission map]
L3  ○ adjective               │       └──   6.4  More than one valley: many starts  ⚒  [earthquake]
                              ├── IV · How sharp is it? (4): how sure can you be?
L2    noun phrase             │   ├── 7  A Gaussian at the bottom
L3  ◐ noun phrase  model      │   │   ├── ★ 7.1  Curvature is certainty: the Laplace approximation  [methane column]
L3  ○ verb         primitive  │   │   ├──   7.2  Too big to invert: variances, leading directions, draws  [glacier bed]
L3  ○ adjective    primitive  │   │   └── ★ 7.3  When the valley isn't a bowl: what Laplace gets wrong  [earthquake]
L2    noun                    │   └── 8  Counts, not measurements
L3  ○ noun phrase  algorithm  │       └──   8.1  A smooth field under counts: Newton to the mode, and Gaussian sites  [lightning]
                              ├── V · What did the data tell you? (2): and what did you already believe?
L2    verb                    │   └── 9  Data or prior?
L3  ◐ verb         primitive  │       ├── ★ 9.1  Averaging kernels and degrees of freedom  [methane column]
L3  ○ verb         primitive  │       └──   9.2  Information, evidence, and how strong the prior should be  [methane column]
                              ├── VI · How does the bottom move? (5): what if the problem changes a little?
L2    verb                    │   ├── 10 Differentiate the answer
L3  ◐ adverb       strategy   │   │   ├── ★ 10.1 One more solve: the implicit function theorem, for any solver with an optimality condition  [methane column]
L3  ○ adverb       strategy   │   │   └── ★ 10.2 Four ways back through a loop: unroll, checkpoint, last few steps, implicit  [glacier bed]
L2    verb                    │   └── 11 A valley inside a valley: bilevel optimisation
L3  ○ verb         primitive  │       ├── ★ 11.1 Two costs, two sets of unknowns: let held-out data set the prior  [glacier bed]
L3  ○ adverb       setup      │       ├──   11.2 When the inner solve isn't finished: warm starts, cheap gradients, and samplers  [glacier bed]
L3  ○ noun         primitive  │       └──   11.3 Many inner problems, one outer: learn a prior shared by every pixel  [methane column]
                              ├── VII · Never reaching the bottom (9): what if you train instead of solve?
L2    adverb                  │   ├── 12 Noisy slopes
L3  ○ adverb                  │   │   └── ★ 12.1 A handful of data at a time: why the slope is noisy, and what that changes  [ocean mixing]
L2    adverb                  │   ├── 13 Optax: small parts that snap together
L3  ○ noun                    │   │   ├── ★ 13.1 Two functions and a memory: init, update, and what is in the state  [ocean mixing]
L3  ○ adverb       setup      │   │   ├── ★ 13.2 Build Adam from parts: chains, and why the order matters  [ocean mixing]
L3  ○ adverb       setup      │   │   ├──   13.3 Settings that move: schedules, warm-up, and changing them mid-run  [ocean mixing]
L3  ○ adverb       setup      │   │   ├──   13.4 Different rules for different parameters: groups, masks, freezing  [ocean mixing]
L3  ○ adverb       strategy   │   │   ├──   13.5 Guard rails: clipping, bad steps, adding up small batches, averaged weights  [ocean mixing]
L3  ○ adverb       strategy   │   │   └── ★ 13.6 Write your own part: preconditioning and natural gradients as a transform  [ocean mixing]
L2    noun phrase             │   └── 14 A Gaussian in the memory
L3  ◐ noun phrase  strategy   │       ├── ★ 14.1 The Bayesian learning rule: full, low-rank, diagonal, and IVON for a network  [ocean mixing]
L3  ○ adverb       primitive  │       └──   14.2 Solved or trained? One problem, both ways  [ocean mixing]
                              ├── VIII · No slope (2): what if you can only run the model and look?
L2    adverb                  │   └── 15 Ask, then choose
L3  ○ adverb       strategy   │       ├──   15.1 Search without gradients, or smooth the steps with noise  [earthquake]
L3  ◐ adverb       model      │       └── ★ 15.2 Twelve runs and no more: Bayesian optimisation  [ocean mixing]
                              └── IX · Put it to work (3): does it hold up on a real problem?
L1    sentence                    ├── 16 Atmosphere
L1  ○ sentence                    │   └──   16.1 Methane over a whole swath, with error bars you can check  [methane column]
L1    sentence                    ├── 17 Ice
L1  ○ sentence                    │   └──   17.1 The bed under a glacier, from its surface  [glacier bed]
L1    sentence                    └── 18 Ocean
L1  ○ sentence                        └──   18.1 Tuning a mixing scheme: three ways to spend the same budget  [ocean mixing]
```
:::

### Part I · One valley

*What are you minimising, and why?*

(tutorials-optim-argminax-1)=
#### 1 · The cost

**Level 2 · noun.** The cost, which says how wrong you are. [The chapter in argminax](https://jejjohnson.github.io/argminax/tutorials/#opt-ch1).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 1.1 ★ | Where was the earthquake? Four unknowns, one cost, one lowest point | noun | — | earthquake | residuals, a cost you can draw, depth against start time | new |
| 1.2 ★ | Where the cost comes from: what you measured, what you believed | noun | — | methane column | noise, prior, the most probable state, units of surprise | rework, quickstart |
| 1.3 ★ | Four problems, one family: minimise, least squares, root, fixed point | noun | — | glacier bed | changing view, the four calls in optimistix, when a view helps | new |

### Part II · The machinery

*How does a computer feel the slope?*

(tutorials-optim-argminax-2)=
#### 2 · First derivatives

**Level 2 · noun.** The slope, pushed forward or pulled back. [The chapter in argminax](https://jejjohnson.github.io/argminax/tutorials/#opt-ch2).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 2.1 ★ | Gradient, Jacobian, Hessian: what each one is, its shape, and how to check it | noun | — | earthquake | shapes, by hand against JAX, the best small step | new |
| 2.2 ★ | Push forward, pull back: JVP, VJP, and what JAX does with your code | verb | `jax.vjp` (primitive) | methane column | tracing, the chain rule in two orders, time and memory | new |
| 2.3 ★ | The adjoint: the transpose you never write down, and the test that proves it | noun | `jax.linear_transpose` (primitive) | emission map | a plume backwards, the dot-product test, `linear_transpose` | new |
| 2.4 ★ | Write the push yourself: `custom_jvp` | verb | `jax.custom_jvp` (setup) | earthquake | NaN at a corner, a closed form, JAX transposes it for you | new |
| 2.5 | Write the pull yourself: `custom_vjp` | verb | `jax.custom_vjp` (setup) | glacier bed | a model from outside JAX, its own adjoint, the solvers you lose | new |

(tutorials-optim-argminax-3)=
#### 3 · Second derivatives

**Level 2 · noun.** The curvature, one direction at a time. [The chapter in argminax](https://jejjohnson.github.io/argminax/tutorials/#opt-ch3).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 3.1 ★ | Curvature without a matrix: the Hessian times a vector | adverb | — | glacier bed | a push through a pull, three orders, curvature as an operator | new |
| 3.2 ★ | Five cheap Hessians: Gauss–Newton, Fisher, secant, low-rank, diagonal | noun | — | methane column | what each one keeps, near and far from the bottom, three things called Fisher | new |

### Part III · Where is the bottom?

*How do you get there, and what gets in the way?*

(tutorials-optim-argminax-4)=
#### 4 · Which way, how far, and what do you remember?

**Level 2 · adverb.** By a direction, a distance and a memory. [The chapter in argminax](https://jejjohnson.github.io/argminax/tutorials/#opt-ch4).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 4.1 ★ | Follow the slope: step size, line search, and long thin valleys | adverb | — | earthquake | zigzag, condition number, changing units, momentum | new |
| 4.2 | Feel the curve: Newton, BFGS, L-BFGS, and mixing your own | adverb | — | earthquake | secant pairs, saddles, a direction and a search, a solver of your own | new |
| 4.3 ★ | Use the sum of squares: Gauss–Newton, Levenberg–Marquardt, trust regions | adverb | `optimistix.LevenbergMarquardt` (strategy) | methane column | damping, promised against real drop, when the dropped term matters | new, on optimistix's `LevenbergMarquardt` |
| 4.4 ★ | Inside the loop: step it yourself, watch it, stop it, pick it up again | verb | — | earthquake | the state, one step by hand, the best point so far, warm starts | new |

(tutorials-optim-argminax-5)=
#### 5 · Make it work

**Level 2 · adverb.** By rough steps, taken cheaply and checked. [The chapter in argminax](https://jejjohnson.github.io/argminax/tutorials/#opt-ch5).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 5.1 ★ | One push, one pull, repeat: conjugate gradients inside Gauss–Newton | adverb | `GaussNewtonCG` (strategy) | glacier bed | inexact steps, a budget, whitened unknowns | new, on `GaussNewtonCG`, `TolerantLinearSolver` |
| 5.2 | Few data, many unknowns: solve on the small side | adverb | `dual_solve` (primitive) | emission map | the dual system, when it pays, linearise again | new, on `dual_solve`, `incremental_dual_solve` |
| 5.3 ⚒ | Loops that settle: Picard, and learning from past steps (Anderson) | adverb | — | glacier bed | contraction, Picard against Newton, mixing past rounds | new, needs code |
| 5.4 ★ | Did it work? Which solver, when to stop, and what to try when it fails | verb | — | methane column | a table to choose from, tolerances, `RESULTS`, one bad pixel in a thousand | new |

(tutorials-optim-argminax-6)=
#### 6 · Awkward valleys

**Level 2 · adjective.** Bounded, tied together, cornered or many-valleyed: what a cost can be like. [The chapter in argminax](https://jejjohnson.github.io/argminax/tutorials/#opt-ch6).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 6.1 ★ | Stay inside the walls: change the variable, or step and project back | adjective | `Reparametrisation` (structure) | glacier bed, emission map | log thickness, projections, what clipping does to a total | new, on `Reparametrisation`, optax's projections |
| 6.2 ⚒ | Rules that tie unknowns together: multipliers and quadratic programs | adjective | — | emission map | a known total, prices, limits that bind | new, needs code |
| 6.3 ⚒ | Corners in the cost: outliers, mostly-zero answers, proximal steps | adjective | — | earthquake, emission map | a bad clock, a few real sources, shrinking | new, needs code |
| 6.4 ⚒ | More than one valley: many starts | adjective | — | earthquake | basins, starts in a batch, how many are enough | new, needs code |

### Part IV · How sharp is it?

*How sure can you be?*

(tutorials-optim-argminax-7)=
#### 7 · A Gaussian at the bottom

**Level 2 · noun phrase.** The answer with its certainty: a Gaussian at the bottom. [The chapter in argminax](https://jejjohnson.github.io/argminax/tutorials/#opt-ch7).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 7.1 ★ | Curvature is certainty: the Laplace approximation | noun phrase | `Laplace` (model) | methane column | a bowl, error bars, checked on a grid | rework, quickstart, on `gauss_newton`, `Laplace` |
| 7.2 | Too big to invert: variances, leading directions, draws | verb | `marginal_variance` (primitive) | glacier bed | probes with error bars, low rank, shaking the residuals | new, on `marginal_variance`, `low_rank`, `sample_by_perturbation` |
| 7.3 ★ | When the valley isn't a bowl: what Laplace gets wrong | adjective | `push_forward` (primitive) | earthquake | lopsided depth, a better variable, against the exact answer | new, on `push_forward`, `sample` |

(tutorials-optim-argminax-8)=
#### 8 · Counts, not measurements

**Level 2 · noun.** Another cost, for data that are counts. [The chapter in argminax](https://jejjohnson.github.io/argminax/tutorials/#opt-ch8).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 8.1 | A smooth field under counts: Newton to the mode, and Gaussian sites | noun phrase | `laplace_mode` (algorithm) | lightning | zeros that carry information, damped Newton, stand-ins that settle | new, on `laplace_mode`, `laplace_mode_sites`, `site_fixed_point` |

### Part V · What did the data tell you?

*And what did you already believe?*

(tutorials-optim-argminax-9)=
#### 9 · Data or prior?

**Level 2 · verb.** Ask what the data told you, and what the prior did. [The chapter in argminax](https://jejjohnson.github.io/argminax/tutorials/#opt-ch9).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 9.1 ★ | Averaging kernels and degrees of freedom | verb | `averaging_kernel` (primitive) | methane column | rows as blurs, counting what the data gave, a whole swath with probes | rework, quickstart, on `averaging_kernel`, `degrees_of_freedom` |
| 9.2 | Information, evidence, and how strong the prior should be | verb | `information_content` (primitive) | methane column | nats, a prior too tight and too loose, comparing models | new, on `information_content`, `evidence`, `optimize_prior_precision` |

### Part VI · How does the bottom move?

*What if the problem changes a little?*

(tutorials-optim-argminax-10)=
#### 10 · Differentiate the answer

**Level 2 · verb.** Differentiate the answer. [The chapter in argminax](https://jejjohnson.github.io/argminax/tutorials/#opt-ch10).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 10.1 ★ | One more solve: the implicit function theorem, for any solver with an optimality condition | adverb | `optimistix.ImplicitAdjoint` (strategy) | methane column | zero slope, by hand with `custom_jvp`, the gain | rework, quickstart, on optimistix's `ImplicitAdjoint` |
| 10.2 ★ | Four ways back through a loop: unroll, checkpoint, last few steps, implicit | adverb | `KStep` (strategy) | glacier bed | memory against steps, stopped early, one table to choose from | new, on `KStep`, `OneStep`, `to_optimistix_adjoint` |

(tutorials-optim-argminax-11)=
#### 11 · A valley inside a valley

**Level 2 · verb.** Tune the question, by data the inner problem never saw. [The chapter in argminax](https://jejjohnson.github.io/argminax/tutorials/#opt-ch11).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 11.1 ★ | Two costs, two sets of unknowns: let held-out data set the prior | verb | `hypergradient` (primitive) | glacier bed | inner and outer, the outer gradient, against the evidence of 9.2 | new, on `hypergradient` |
| 11.2 | When the inner solve isn't finished: warm starts, cheap gradients, and samplers | adverb | `safe_implicit_adjoint` (setup) | glacier bed | the last few steps, one step each in turn, a failed solve inside a sampler | new, on `KStep`, `OneStep`, `safe_implicit_adjoint` |
| 11.3 | Many inner problems, one outer: learn a prior shared by every pixel | noun | `hypergradient` (primitive) | methane column | a scene as a training set, batched inner solves, a pixel it never saw | new, on `hypergradient` |

### Part VII · Never reaching the bottom

*What if you train instead of solve?*

(tutorials-optim-argminax-12)=
#### 12 · Noisy slopes

**Level 2 · adverb.** From noisy slopes, a handful of data at a time. [The chapter in argminax](https://jejjohnson.github.io/argminax/tutorials/#opt-ch12).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 12.1 ★ | A handful of data at a time: why the slope is noisy, and what that changes | adverb | — | ocean mixing | two stages, the floor, batch size against step size | new |

(tutorials-optim-argminax-13)=
#### 13 · Optax: small parts that snap together

**Level 2 · adverb.** With an optimiser built from small parts. [The chapter in argminax](https://jejjohnson.github.io/argminax/tutorials/#opt-ch13).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 13.1 ★ | Two functions and a memory: init, update, and what is in the state | noun | — | ocean mixing | reading a state, the table above, stop and carry on | new |
| 13.2 ★ | Build Adam from parts: chains, and why the order matters | adverb | `optax.chain` (setup) | ocean mixing | `chain`, weight decay before and after the scaling | new |
| 13.3 | Settings that move: schedules, warm-up, and changing them mid-run | adverb | `optax.inject_hyperparams` (setup) | ocean mixing | schedules, `inject_hyperparams`, reading a setting from the state | new |
| 13.4 | Different rules for different parameters: groups, masks, freezing | adverb | `optax.partition` (setup) | ocean mixing | `partition`, `masked`, physics and network side by side | new |
| 13.5 | Guard rails: clipping, bad steps, adding up small batches, averaged weights | adverb | `optax.clip_by_global_norm` (strategy) | ocean mixing | `clip_by_global_norm`, `apply_if_finite`, `MultiSteps`, `ema` | new |
| 13.6 ★ | Write your own part: preconditioning and natural gradients as a transform | adverb | `scale_by_preconditioner` (strategy) | ocean mixing | an operator in the chain, extra arguments, against Adam | new, on `scale_by_preconditioner`, `preconditioned_sgd` |

(tutorials-optim-argminax-14)=
#### 14 · A Gaussian in the memory

**Level 2 · noun phrase.** The answer held in the optimiser's memory. [The chapter in argminax](https://jejjohnson.github.io/argminax/tutorials/#opt-ch14).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 14.1 ★ | The Bayesian learning rule: full, low-rank, diagonal, and IVON for a network | noun phrase | `blr_full_rank` (strategy) | ocean mixing | one update in four sizes, the curvature you feed it, reading the Gaussian | rework, the walkthrough, on `blr_full_rank`, `blr_low_rank`, `blr_diagonal`, `ivon` |
| 14.2 | Solved or trained? One problem, both ways | adverb | `blr_posterior` (primitive) | ocean mixing | the same budget, the same error bars, when each one wins | new, on `blr_posterior`, `gauss_newton` |

### Part VIII · No slope

*What if you can only run the model and look?*

(tutorials-optim-argminax-15)=
#### 15 · Ask, then choose

**Level 2 · adverb.** Without a slope, by well-chosen runs. [The chapter in argminax](https://jejjohnson.github.io/argminax/tutorials/#opt-ch15).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 15.1 | Search without gradients, or smooth the steps with noise | adverb | `optimistix.NelderMead` (strategy) | earthquake | Nelder–Mead, small differences, smoothing, counting runs | new, on optimistix's `NelderMead` |
| 15.2 ★ | Twelve runs and no more: Bayesian optimisation | adverb | `BayesOpt` (model) | ocean mixing | a model of the cost, where to look next, against blind guessing | rework, the guide, on `BayesOpt`, `expected_improvement` |

### Part IX · Put it to work

*Does it hold up on a real problem?*

(tutorials-optim-argminax-16)=
#### 16 · Atmosphere

**Level 1 · sentence.** Methane over a whole swath, one small valley per pixel. [The chapter in argminax](https://jejjohnson.github.io/argminax/tutorials/#opt-ch16).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 16.1 | Methane over a whole swath, with error bars you can check | sentence | — | methane column | a batch of solves, failed pixels, coverage | new |

(tutorials-optim-argminax-17)=
#### 17 · Ice

**Level 1 · sentence.** The bed under a glacier, from its surface. [The chapter in argminax](https://jejjohnson.github.io/argminax/tutorials/#opt-ch17).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 17.1 | The bed under a glacier, from its surface | sentence | — | glacier bed | an inverse problem from start to finish, what the surface can't see | new |

(tutorials-optim-argminax-18)=
#### 18 · Ocean

**Level 1 · sentence.** A mixing scheme tuned three ways, on one budget. [The chapter in argminax](https://jejjohnson.github.io/argminax/tutorials/#opt-ch18).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 18.1 | Tuning a mixing scheme: three ways to spend the same budget | sentence | — | ocean mixing | solve, train or ask, one table at the end | new |

(tutorials-optim-others)=
## Taught in the lists of other subjects

These belong to this subject too, and each one is taught in the list of the library that owns it.

| Topic | Chapters |
| --- | --- |
| Observation operators and linear retrievals | [gaussx 12 · Through a function](#tutorials-linalg-gaussx-12) |
| Latent Gaussian models: Laplace, sites and INLA mechanics | [gaussx 12 · Through a function](#tutorials-linalg-gaussx-12) |

(tutorials-optim-elsewhere)=
## Owned elsewhere

- **gaussx**: one step's algebra (a Newton step, a learning-rule step, the Gauss–Newton operator), structured solves, log-determinants and randomised eigendecompositions are gaussx chapters [2](#tutorials-linalg-gaussx-2), [3](#tutorials-linalg-gaussx-3), [5](#tutorials-linalg-gaussx-5), [8](#tutorials-linalg-gaussx-8), [9](#tutorials-linalg-gaussx-9) and [12](#tutorials-linalg-gaussx-12) on [the linear-algebra page](#tutorials-linalg).
- **filterax**: the ensemble Kalman analyses of gaussx-infer are taught through filterax's wrappers of the same names, in filterax [Parts 1 to 5](#tutorials-filter-filterax-1).
- **integrix**: adjoints through time, the checkpointed backward sweeps of a forward run, are [integrix chapter 14](#tutorials-integ-integrix-14).
- **pipekit-cycle**: the adjoint specs that `to_optimistix_adjoint` maps are pipekit chapters [6](#tutorials-exp-pipekit-6) and [13](#tutorials-exp-pipekit-13).
- **pyrox**: the GP and latent Gaussian models that call [argminax chapter 8](#tutorials-optim-argminax-8)'s loops ([pyrox GP chapter 11](#tutorials-gp-pyrox-11)), the GP surrogate for [argminax chapter 15](#tutorials-optim-argminax-15) ([pyrox GP 18.1](#tutorials-gp-pyrox-18)), structured kernel interpolation as a GP model ([pyrox GP 9.1](#tutorials-gp-pyrox-9)) and last-layer Laplace ([pyrox-nn chapter 4](#tutorials-bnn-pyrox-nn-4)).
- **vardax**: its observation operators and optimal interpolation (vardax chapters [2](#tutorials-var-vardax-2) and [4](#tutorials-var-vardax-4)), its posterior covariances ([vardax chapter 15](#tutorials-var-vardax-15)) and the `solver_adjoint` dispatch of a learned solver ([vardax chapter 22](#tutorials-var-vardax-22)).
- **functax**: the interpolation plans whose `Plan.to_gaussx()` feeds the linear retrievals of [gaussx chapter 12](#tutorials-linalg-gaussx-12) are functax chapters [2](#tutorials-disc-functax-2) and [3](#tutorials-disc-functax-3), on [the discretisation page](#tutorials-disc).
- **radtrax, plumax and the research notebook**: applied retrievals and assimilations, such as the methane single-overpass retrieval `[var 20.3]`, which [the variational page](#tutorials-var-elsewhere) keeps in the research notebook.

(tutorials-optim-missing)=
## Missing

Reported, not written. Each is named as a gap in argminax's own docs or design page.

- A prior that is not isotropic for the transforms of `argminax.blr`: every transform takes $\mathcal{N}(\gvect{\mu}_0, \delta^{-1} \mat{I})$, so a posterior cannot be handed on as the next prior, and the maths page lists online and continual learning and chained Kalman steps as "not expressible yet". The continual-learning notebook of the Bayesian-NN list `[BNN D.47]` waits on it.
- Fisher and quasi-Newton curvature in `argminax.curvature`: the design page lists them beside Gauss–Newton, but only `gauss_newton` is on `origin/main`.
- A learning-rule update that stays positive definite without damping (Lin, Schmidt and Khan, 2020), which the maths page says is not implemented.
- Acquisitions beyond expected improvement, probability of improvement and the lower confidence bound in `argminax.bayesopt` (Thompson sampling, information-based and batch acquisitions); the Bayesian-NN page reports the BALD and max-entropy half of this gap among `[BNN B.20, F.4, F.5, F.6]`.
