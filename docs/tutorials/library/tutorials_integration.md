---
title: "Integration and sampling: the tutorial map"
subtitle: "GeoStack · library tutorials · 22 December 2026"
short_title: "Integration and sampling"
description: "One integral as a weighted sum, taken once (quadrature) or step by step (an ODE is an integral): integrix's own list of 50 notebooks in 19 chapters, each with its level, its role and what you call in it."
label: "tutorials-integ"
date: "2026-12-22"
keywords: ["tutorials", "integration", "quadrature", "running integrals", "adaptive quadrature", "Monte Carlo", "Bayesian quadrature", "Runge–Kutta", "ODE", "integral equations", "adjoints", "integrix", "functax"]
---

+++ {"part": "abstract"}

Every integral the stack computes, a column amount, a band radiance, the mass of a plume, an expectation or the state of a model after ten days of stepping, is one object: an integral against a measure, replaced by a weighted sum over nodes.
This page follows that one sum, taken once and then step by step.
Then it lists integrix's 50 notebooks, from a weighted sum to applications in the atmosphere, the ocean and on land.

+++

Each library's list was copied from its own contents page on 22 December 2026, so its chapters, numbers and tags are the ones you find there.
[Levels, roles and what you call](#library-tutorials-tags) says what the tags mean, and most of the text around the lists is from 8 December.
The list this page had before, with the key equations and the sources, is [in the history](https://github.com/jejjohnson/geostack/blob/e27578d/docs/tutorials/library/tutorials_integration.md).

Ownership notes.

- integrix owns every procedure that sums, scans, adapts, marches or samples with a rule. The rules themselves, nodes and weights on intervals, cells, curves and the sphere, are functax's (`functax.quad`), so every notebook builds its rule with functax and links to [functax chapter 10](#tutorials-disc-functax-10).
- functax owns the rules as data and the adjoint of a rule (it is Core tier 0 and imports no other stack library); summing a rule inside a model, scans and adaptive quadrature are integrix's.
- The single-step steppers of `integrix.march` subclass diffrax's solvers, and the Gaussian filter of `ODEFilter` comes from gaussx-infer. diffrax, optimistix and lineax are not stack libraries, so they are named in the notebooks and never linked as tutorials.
- Gaussian expectations with a closed rule (Gauss–Hermite, unscented, sigma points) are gaussx-infer's; integrix's `kernel_expectations` takes one of its integrators. The GP page lists integrix as the owner of Ψ-statistics and kernel expectations [GP 10.6, 10.8] and of Bayesian quadrature [GP 10.14], which are [integrix chapter 6](#tutorials-integ-integrix-6).
- Stencils, spatial derivatives and the right-hand sides of ocean and atmosphere models are gridax's, finitevolX's and spectraldiffx's. The ODE track writes its tendencies by hand on small grids, so that what is taught is the stepping. PDE time stepping (stiff terms, split-explicit, semi-Lagrangian) is in integrix chapters [11](#tutorials-integ-integrix-11) and [12](#tutorials-integ-integrix-12).

(tutorials-integ-one-integral)=
## One integral, taken once or step by step

An integrand $f$ over a domain $\Omega$ (a height, a wavelength, a time, a pixel or a draw from a distribution), integrated against a measure $\mu$, is replaced by a rule,

$$
I[f] = \int_\Omega f(\vect{s}) \mathrm{d}\mu(\vect{s}) \approx \sum_{n=1}^{N} w_n f(\vect{s}_n)
$$ (eq-integ-one-integral)

where $\vect{s}_n \in \Omega$ are the nodes, $w_n$ the weights and $f: \Omega \to \mathbb{R}^{D_f}$ is batched over $D_f$ entries.
The measure goes into the weights: a length, a cell area, a spectral response or a probability.
Each step of the curriculum changes one thing in this sum.

| Step | What changes | Examples | Owner |
| --- | --- | --- | --- |
| A sum | the whole sum, one number | trapezoid, Gauss–Legendre, global against local | [integrix chapter 1](#tutorials-integ-integrix-1) |
| Where the weights come from | the rule is data: nodes and weights | moment equations, cell areas, curves and transects | [functax chapter 10](#tutorials-disc-functax-10) |
| Rules in practice | the axes, masks and precision of the sum | tensor rules, band means, plume mass, log space | [integrix chapter 2](#tutorials-integ-integrix-2) |
| A scan | the sum kept up to every node | optical depth, cumulative mass | [integrix chapter 3](#tutorials-integ-integrix-3) |
| Adapt | the nodes chosen by an error estimate | Gauss–Kronrod, tanh–sinh, Romberg | [integrix chapter 4](#tutorials-integ-integrix-4) |
| Expect | μ a probability; nodes drawn or kernel-weighted | Monte Carlo, QMC, importance, resampling, Bayesian quadrature | integrix chapters [5](#tutorials-integ-integrix-5) and [6](#tutorials-integ-integrix-6) and [vardax chapter 17](#tutorials-var-vardax-17) |
| A march | f depends on the solution, one step at a time | Runge–Kutta, Adams–Bashforth, leapfrog | integrix chapters [8](#tutorials-integ-integrix-8) to [10](#tutorials-integ-integrix-10) |
| A probabilistic march | the step returns a Gaussian, not a point | Taylor mode, the ODE filter | [integrix chapter 16](#tutorials-integ-integrix-16) |
| An operator | a free variable outside, the unknown inside | Green's functions, Fredholm, Volterra | integrix chapters [3](#tutorials-integ-integrix-3) and [7](#tutorials-integ-integrix-7) |
| Differentiate | gradients back through any of the above | weights, reversed scans, checkpointed marches | [integrix chapter 14](#tutorials-integ-integrix-14) |
| One scene | every step in one chain | radiance, column, plume, emission rate | [integrix chapter 17](#tutorials-integ-integrix-17) |

After [integrix chapter 2](#tutorials-integ-integrix-2) the curriculum splits into two tracks that answer different questions, and the hybrids combine them.

| | Quadrature track | ODE track |
| --- | --- | --- |
| The integrand | known, evaluated at any node | depends on the unknown solution |
| The nodes | all at once, in any order | one step at a time, in order |
| The output | one number, or the integral to every node | the state at every step |
| The error | of the rule, by refinement or a second rule | local per step, accumulated, and stability |
| Typical geoscience job | column amounts, band radiances, plume mass, expectations | an ocean column warmed, a heat budget |

The quadrature track (integrix chapters [1](#tutorials-integ-integrix-1) to [6](#tutorials-integ-integrix-6) and [vardax chapter 17](#tutorials-var-vardax-17), with [functax chapter 10](#tutorials-disc-functax-10) after [integrix chapter 1](#tutorials-integ-integrix-1)) sums an integrand it can evaluate, and refines, scans or samples that sum.
The ODE track (integrix chapters [8](#tutorials-integ-integrix-8) to [10](#tutorials-integ-integrix-10) and [16](#tutorials-integ-integrix-16)) integrates an ODE, whose integrand is the right-hand side at a state the earlier stages built: a Runge–Kutta step is a rule on $[t_k, t_k + h]$ with the nodes $t_k + c_i h$ and the weights $h b_i$ of its Butcher tableau, stepped one node at a time where a rule is summed in one pass.
The hybrids (integrix chapters [3](#tutorials-integ-integrix-3), [7](#tutorials-integ-integrix-7), [14](#tutorials-integ-integrix-14) and [17](#tutorials-integ-integrix-17)) are where the tracks meet: an integral equation has the unknown inside a rule, a causal one (Volterra) is a march written as an integral, and a gradient runs backwards through a rule, a scan or a march as their adjoint.

**Why one sum.** A band radiance, the mass of a plume and the state after a forecast look like three numerical subjects, and each library of the stack used to write its own. Written as [](#eq-integ-one-integral), they share their weights, their error analysis and their adjoint: the gradient of a rule with respect to its samples is its weights, the adjoint of a running integral is a reversed running integral, and the adjoint of a march is a backward march.

**Global and local.** A global rule (Gauss–Legendre, Clenshaw–Curtis) converges spectrally on a field smooth on the whole domain, and a local rule (composite trapezoid or Simpson) converges algebraically everywhere and keeps its error near a kink. The same split returns in the ODE track (one high-order step against many low-order ones) and in many dimensions (quasi-Monte Carlo against Monte Carlo), so [integrix chapter 1](#tutorials-integ-integrix-1) teaches it once.

(tutorials-integ-integrix)=
## integrix: Add it up (50 notebooks)

These are integrix's own chapters and notebooks, with integrix's numbers, so 1.1 is the same notebook here and there.
[integrix's page](https://jejjohnson.github.io/integrix/tutorials/) is the source: it also gives each chapter's objectives and equations, and lists what has to be built first.
★ marks its core path, and ⚒ a notebook that needs code we don't have yet.

:::{dropdown} The contents as a tree
```text
L1    sentence                Add it up (50)        ★ = core path, ⚒ = needs new code
                              ├── I · One sum (7): what is an integral, to a computer?
L2    noun                    │   ├── 1  A weighted sum
L3  ◐ noun         primitive  │   │   ├── ★ 1.1  A column, a band, a plume, a map: five integrals, one form  [column of air]
L3  ◐ noun         primitive  │   │   ├── ★ 1.2  Where the weights come from, and why a negative one hurts  [column of air]
L3  ◐ adjective    primitive  │   │   ├── ★ 1.3  Smooth, round or kinked: how fast does the error fall?  [ice edge]
L3  ◐ noun         primitive  │   │   └──   1.4  What if you have coefficients, not samples? Hats, waves, and moving weights between grids  [global map]
L2    noun                    │   └── 2  Sums over the Earth
L3  ◐ noun         primitive  │       ├── ★ 2.1  The mean temperature of a round planet: several axes, missing data  [global map]
L3  ◐ noun         primitive  │       ├── ★ 2.2  Every slice of a plume carries the same gas: line integrals, strips, and fluxes that cancel  [methane plume]
L3  ◐ adjective    primitive  │       └──   2.3  A budget that won't close: single precision and cancellation  [global map]
                              ├── II · A running total (3): how much so far?
L2    verb                    │   └── 3  Scans
L3  ◐ verb         primitive  │       ├── ★ 3.1  How much light is left? Running integrals from either end  [column of air]
L3  ○ verb         primitive  │       ├──   3.2  How far has the puff gone? Drift, distance, and small errors that pile up  [methane puff]
L3  ○ adjective    structure  │       └── ★ 3.3  Yesterday's rain is still in the river: integrals with a memory  [river]
                              ├── III · How many points? (6): and where do they go?
L2    adverb                  │   ├── 4  Let the error decide
L3  ◐ adverb       strategy   │   │   ├── ★ 4.1  Two rules, one error estimate: a narrow line, under jit  [methane line]
L3  ◐ adjective    strategy   │   │   ├──   4.2  When is the next plume? An integral that never ends  [methane plumes]
L3  ◐ adverb       primitive  │   │   └──   4.3  What the satellite missed: heavy tails, added up in logs  [methane plumes]
L2    adverb                  │   ├── 5  Too many dimensions for a grid
L3  ◐ adverb       primitive  │   │   ├── ★ 5.1  Random points, better-spread points, and an honest error bar  [methane plume]
L3  ◐ adverb       primitive  │   │   └──   5.2  Draw from the wrong place, then correct: importance weights and when they lie  [river floods]
L2    noun phrase             │   └── 6  A belief about the sum
L3  ○ noun phrase  primitive  │       └──   6.1  Each point is expensive: Bayesian quadrature, and when its error bar lies  [band of light]
                              ├── IV · An integral at every point (3): what if the answer is a field?
L2    noun                    │   └── 7  Integral operators
L3  ○ noun         setup      │       ├── ★ 7.1  Blur: an operator you never write down, and its FFT  [satellite image]
L3  ○ noun         setup      │       ├──   7.2  One well, then many: Green's functions, and the same trick for plumes  [groundwater]
L3  ○ verb         primitive  │       └──   7.3  The unknown is inside the integral: light between snow and cloud  [snow and cloud]
                              ├── V · One step at a time (9): what if the slope depends on the answer?
L2    verb                    │   ├── 8  One step
L3  ◐ verb         primitive  │   │   ├── ★ 8.1  An ODE is an integral you can't see all of yet: Euler to RK4  [plankton]
L3  ◐ adverb       primitive  │   │   ├── ★ 8.2  Halve the step, then what? Order, and any scheme from its table  [plankton]
L3  ○ adverb       primitive  │   │   └──   8.3  Look back instead of ahead: Adams–Bashforth, leapfrog, and their first steps  [lake waves]
L2    adverb                  │   ├── 9  How big a step?
L3  ◐ adjective    primitive  │   │   ├── ★ 9.1  The step that blows up: stability, wiggles and the CFL limit  [ocean column]
L3  ○ adverb       strategy   │   │   └── ★ 9.2  Let the error choose the step: tolerances, controllers, and units that fool them  [plankton]
L2    mixed                   │   └── 10 Diffrax: small parts that snap together
L3  ○ mixed        algorithm  │       ├── ★ 10.1 One solve, five parts: term, solver, controller, saving, adjoint  [plankton]
L3  ○ noun                    │       ├── ★ 10.2 What the solver remembers: its state, and the loop written by hand  [lake waves]
L3  ◐ noun         structure  │       ├──   10.3 Daily weather into an ODE: samples that cost you an order, and stopping when the snow is gone  [snowmelt]
L3  ○ adverb                  │       └──   10.4 Write your own solver, and test it  [plankton]
                              ├── VI · Fast and slow (11): what if one part is in a hurry?
L2    adjective               │   ├── 11 Stiff problems
L3  ○ adverb       strategy   │   │   ├── ★ 11.1 A thousand tiny steps for nothing: what stiff means, and implicit steps  [carbon pools]
L3  ○ adverb       setup      │   │   ├── ★ 11.2 Explicit where you can, implicit where you must: IMEX, matrix-free  [ocean column]
L3  ○ adverb                  │   │   ├──   11.3 Solve the linear part exactly: a closed form inside the step  ⚒  [lake waves]
L3  ○ adverb       primitive  │   │   └──   11.4 Fast waves, slow currents: small steps inside a big one  [lake waves]
L2    adverb                  │   ├── 12 Go with the flow
L3  ◐ adverb       primitive  │   │   ├── ★ 12.1 Ask where the air came from: semi-Lagrangian steps  [ash cloud]
L3  ○ adverb       primitive  │   │   ├──   12.2 Follow the buoys, even over the pole: steps on a curved surface  [drifting buoys]
L3  ○ adverb                  │   │   └──   12.3 Round the pole, with waves and forcing  ⚒  [ash cloud]
L2    adjective               │   └── 13 Keep what nature keeps
L3  ○ adjective    strategy   │       ├── ★ 13.1 No new highs, no new lows: steps that keep a sharp edge clean  [ash cloud]
L3  ○ adjective               │       ├──   13.2 Never below zero, never lose a gram: positive, conservative steps  ⚒  [carbon pools]
L3  ○ adjective    strategy   │       ├──   13.3 A million years without drifting off: energy and symplectic steps  [comet]
L3  ○ verb                    │       └──   13.4 A quiet start: filter out the waves you didn't ask for  ⚒  [lake waves]
                              ├── VII · Run it backwards (5): what made the answer change?
L2    verb                    │   └── 14 Gradients through time
L3  ◐ verb         primitive  │       ├── ★ 14.1 The gradient of a sum is its weights, and of a running sum a sum from the other end  [column of air]
L3  ◐ adverb       strategy   │       ├── ★ 14.2 The backward march: differentiate the steps, or step the derivative?  [plankton]
L3  ◐ adverb       strategy   │       ├── ★ 14.3 Ten thousand steps won't fit in memory: checkpoints, truncation, reversible steps  [lake waves]
L3  ○ adverb                  │       ├──   14.4 Through an implicit step, without the matrix  ⚒  [ocean column]
L3  ○ verb         algorithm  │       └──   14.5 Learn the term you left out: a small network inside the ODE  [plankton]
                              ├── VIII · Not quite sure (3): what if the push is random, or the solver is wrong?
L2    noun                    │   ├── 15 Random pushes
L3  ○ noun         structure  │   │   ├── ★ 15.1 Weather shakes the sea: Brownian motion, SDEs, and two kinds of right  [sea temperature]
L3  ○ noun                    │   │   └──   15.2 One particle or the whole cloud: from paths to a density, and the drift you forgot  [ash cloud]
L2    noun phrase             │   └── 16 A belief about the solution
L3  ◐ noun phrase  strategy   │       └──   16.1 An ODE solver with error bars, and what a filter does with them  [plankton]
                              └── IX · Put it to work (3): does it hold up on a real problem?
L1    sentence                    ├── 17 Atmosphere
L1  ◐ sentence     algorithm      │   └──   17.1 From a spectrum to an emission rate, and how sure we are  [methane plume]
L1    sentence                    ├── 18 Ocean
L1  ○ sentence     setup          │   └──   18.1 A year in the upper ocean, and which forcing mattered  [ocean column]
L1    sentence                    └── 19 Land
L1  ○ sentence     structure          └──   19.1 From rain and snow to a river, tuned on its gauge  [river]
```
:::

### Part I · One sum

*What is an integral, to a computer?*

(tutorials-integ-integrix-1)=
#### 1 · A weighted sum

**Level 2 · noun.** The weighted sum, which is what an integral is to a computer. [The chapter in integrix](https://jejjohnson.github.io/integrix/tutorials/#int-ch1).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 1.1 ★ | A column, a band, a plume, a map: five integrals, one form | noun | `integrate` (primitive) | column of air | nodes and weights, one form for an average, a flux and a mass | rework, theory 1 |
| 1.2 ★ | Where the weights come from, and why a negative one hurts | noun | `integrate` (primitive) | column of air | matching powers, positive and negative weights, noise | rework, theory 2 |
| 1.3 ★ | Smooth, round or kinked: how fast does the error fall? | adjective | `integrate` (primitive) | ice edge | rates you can measure, a circle, a corner, splitting at the kink | rework, global and local convergence |
| 1.4 | What if you have coefficients, not samples? Hats, waves, and moving weights between grids | noun | `integrate` (primitive) | global map | weights of a basis, the transpose moves a rule, zonal means from harmonics | rework, theory 4 |

(tutorials-integ-integrix-2)=
#### 2 · Sums over the Earth

**Level 2 · noun.** Sums over cells, slices and masks of the Earth. [The chapter in integrix](https://jejjohnson.github.io/integrix/tutorials/#int-ch2).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 2.1 ★ | The mean temperature of a round planet: several axes, missing data | noun | `weighted_mean` (primitive) | global map | areas of cells, several axes, masks, NaN as a choice of domain | rework, theory 5, spatial integrals |
| 2.2 ★ | Every slice of a plume carries the same gas: line integrals, strips, and fluxes that cancel | noun | `integrate` (primitive) | methane plume | mass in a patch, flow across a line, the divergence theorem in cells | rework, theory 12, spatial integrals |
| 2.3 | A budget that won't close: single precision and cancellation | adjective | `integrate` (primitive) | global map | rounding, the order of a sum, subtract first and add later | rework, theory 11 |

### Part II · A running total

*How much so far?*

(tutorials-integ-integrix-3)=
#### 3 · Scans

**Level 2 · verb.** Keep a running total. [The chapter in integrix](https://jejjohnson.github.io/integrix/tutorials/#int-ch3).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 3.1 ★ | How much light is left? Running integrals from either end | verb | `cumulative` (primitive) | column of air | optical depth, from the top or the bottom, a scan as a tree | rework, theory 6 |
| 3.2 | How far has the puff gone? Drift, distance, and small errors that pile up | verb | `cumulative_adaptive` (primitive) | methane puff | path against distance, a corner in calm air, bias against noise | new |
| 3.3 ★ | Yesterday's rain is still in the river: integrals with a memory | adjective | `VolterraOperator` (structure) | river | a fading memory, one number in place of all the past, events that set off events | new |

### Part III · How many points?

*And where do they go?*

(tutorials-integ-integrix-4)=
#### 4 · Let the error decide

**Level 2 · adverb.** With samples placed where the error is. [The chapter in integrix](https://jejjohnson.github.io/integrix/tutorials/#int-ch4).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 4.1 ★ | Two rules, one error estimate: a narrow line, under `jit` | adverb | `GaussKronrod` (strategy) | methane line | Gauss and Kronrod, splitting, a fixed buffer, the gradient of the last rule | rework, theory 8 |
| 4.2 | When is the next plume? An integral that never ends | adjective | `TanhSinh` (strategy) | methane plumes | an endless range, a spike at the end, halving and extrapolating | rework, theory 10 |
| 4.3 | What the satellite missed: heavy tails, added up in logs | adverb | `log_integrate` (primitive) | methane plumes | detection, a heavy tail, adding in logs, the mass you miss | rework, theory 10 |

(tutorials-integ-integrix-5)=
#### 5 · Too many dimensions for a grid

**Level 2 · adverb.** With random samples, when a grid can't hold them. [The chapter in integrix](https://jejjohnson.github.io/integrix/tutorials/#int-ch5).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 5.1 ★ | Random points, better-spread points, and an honest error bar | adverb | `qmc` (primitive) | methane plume | Monte Carlo, Sobol points, random shifts, the standard error | rework, theory 10 |
| 5.2 | Draw from the wrong place, then correct: importance weights and when they lie | adverb | `importance` (primitive) | river floods | proposals, the effective sample size, a heavy tail in the weights | rework, theory 10 |

(tutorials-integ-integrix-6)=
#### 6 · A belief about the sum

**Level 2 · noun phrase.** A belief about the sum, with its error bar. [The chapter in integrix](https://jejjohnson.github.io/integrix/tutorials/#int-ch6).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 6.1 | Each point is expensive: Bayesian quadrature, and when its error bar lies | noun phrase | `bayes_quad` (primitive) | band of light | a belief about smoothness, weights from a kernel, the next sample, coverage | new |

### Part IV · An integral at every point

*What if the answer is a field?*

(tutorials-integ-integrix-7)=
#### 7 · Integral operators

**Level 2 · noun.** An integral at every point, as one operator. [The chapter in integrix](https://jejjohnson.github.io/integrix/tutorials/#int-ch7).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 7.1 ★ | Blur: an operator you never write down, and its FFT | noun | `convolution` (setup) | satellite image | an average around every pixel, padding, the transpose of a blur | new |
| 7.2 | One well, then many: Green's functions, and the same trick for plumes | noun | `green_operator` (setup) | groundwater | one answer and many copies, the cell around the well, the same for leaks | new |
| 7.3 | The unknown is inside the integral: light between snow and cloud | verb | `solve_second_kind` (primitive) | snow and cloud | unknown on both sides, bounces, a solve in place of a loop | new |

### Part V · One step at a time

*What if the slope depends on the answer?*

(tutorials-integ-integrix-8)=
#### 8 · One step

**Level 2 · verb.** Take one step in time. [The chapter in integrix](https://jejjohnson.github.io/integrix/tutorials/#int-ch8).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 8.1 ★ | An ODE is an integral you can't see all of yet: Euler to RK4 | verb | `rk4_step` (primitive) | plankton | from a rule to a step, stages, the same weights as chapter 1 | rework, theory 7 |
| 8.2 ★ | Halve the step, then what? Order, and any scheme from its table | adverb | `erk_step` (primitive) | plankton | local and global error, order without the answer, the table of a scheme | rework, theory 7 |
| 8.3 | Look back instead of ahead: Adams–Bashforth, leapfrog, and their first steps | adverb | `leapfrog_raf_step` (primitive) | lake waves | a history, the first steps, the false wave and its filter | new |

(tutorials-integ-integrix-9)=
#### 9 · How big a step?

**Level 2 · adverb.** With a step as long as accuracy and stability allow. [The chapter in integrix](https://jejjohnson.github.io/integrix/tutorials/#int-ch9).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 9.1 ★ | The step that blows up: stability, wiggles and the CFL limit | adjective | `stable_step` (primitive) | ocean column | growth per step, thin layers, the longest safe step | rework, theory 7 |
| 9.2 ★ | Let the error choose the step: tolerances, controllers, and units that fool them | adverb | `diffrax.PIDController` (strategy) | plankton | two schemes in one, accept or reject, tolerances with units | new |

(tutorials-integ-integrix-10)=
#### 10 · Diffrax: small parts that snap together

**Level 2 · mixed.** One solve, taken apart: what moves, how, how far, and what you keep. [The chapter in integrix](https://jejjohnson.github.io/integrix/tutorials/#int-ch10).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 10.1 ★ | One solve, five parts: term, solver, controller, saving, adjoint | mixed | `diffrax.diffeqsolve` (algorithm) | plankton | swap one part at a time, saving, what a solve returns | new |
| 10.2 ★ | What the solver remembers: its state, and the loop written by hand | noun | — | lake waves | solver state, stepping by hand, stop and carry on, a run in legs | new |
| 10.3 | Daily weather into an ODE: samples that cost you an order, and stopping when the snow is gone | noun | `SampledPath` (structure) | snowmelt | drawing a curve through samples, landing on them, the day the snow is gone | rework, theory 7 |
| 10.4 | Write your own solver, and test it | adverb | — | plankton | `init` and `step`, an error estimate, an order test | new |

### Part VI · Fast and slow

*What if one part is in a hurry?*

(tutorials-integ-integrix-11)=
#### 11 · Stiff problems

**Level 2 · adjective.** Stiff: fast and slow at once. [The chapter in integrix](https://jejjohnson.github.io/integrix/tutorials/#int-ch11).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 11.1 ★ | A thousand tiny steps for nothing: what stiff means, and implicit steps | adverb | `diffrax.Kvaerno5` (strategy) | carbon pools | decay that has already happened, Newton inside a step, counting steps | new |
| 11.2 ★ | Explicit where you can, implicit where you must: IMEX, matrix-free | adverb | `imex_solver` (setup) | ocean column | two terms, GMRES, products with the Jacobian | new |
| 11.3 | Solve the linear part exactly: a closed form inside the step | adverb | — | lake waves | a closed-form solve, no iteration, waves that stay the right size | new ⚒ |
| 11.4 | Fast waves, slow currents: small steps inside a big one | adverb | `split_explicit_step` (primitive) | lake waves | averaging the fast part, how many small steps, keeping the volume | new |

(tutorials-integ-integrix-12)=
#### 12 · Go with the flow

**Level 2 · adverb.** By following the flow. [The chapter in integrix](https://jejjohnson.github.io/integrix/tutorials/#int-ch12).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 12.1 ★ | Ask where the air came from: semi-Lagrangian steps | adverb | `semi_lagrangian_step` (primitive) | ash cloud | departure points, reading between cells, long steps | rework, theory 7 |
| 12.2 | Follow the buoys, even over the pole: steps on a curved surface | adverb | `erk_step` (primitive) | drifting buoys | unit vectors, particles in a batch, running backwards in time | new |
| 12.3 | Round the pole, with waves and forcing | adverb | — | ash cloud | paths on a sphere, waves along the path, forcing halfway | new ⚒ |

(tutorials-integ-integrix-13)=
#### 13 · Keep what nature keeps

**Level 2 · adjective.** Bounded, conservative, energy-keeping: what the step must keep. [The chapter in integrix](https://jejjohnson.github.io/integrix/tutorials/#int-ch13).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 13.1 ★ | No new highs, no new lows: steps that keep a sharp edge clean | adjective | `RK3SSP` (strategy) | ash cloud | averages of Euler steps, limiters, how long the step may be | new |
| 13.2 | Never below zero, never lose a gram: positive, conservative steps | adjective | — | carbon pools | who gives and who receives, a small solve, why clipping adds mass | new ⚒ |
| 13.3 | A million years without drifting off: energy and symplectic steps | adjective | `diffrax.SemiImplicitEuler` (strategy) | comet | a kick and a drift, energy that wobbles, RK4 over a long time | new |
| 13.4 | A quiet start: filter out the waves you didn't ask for | verb | — | lake waves | backwards and forwards, a low-pass filter, the waves that stay away | new ⚒ |

### Part VII · Run it backwards

*What made the answer change?*

(tutorials-integ-integrix-14)=
#### 14 · Gradients through time

**Level 2 · verb.** Differentiate the run. [The chapter in integrix](https://jejjohnson.github.io/integrix/tutorials/#int-ch14).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 14.1 ★ | The gradient of a sum is its weights, and of a running sum a sum from the other end | verb | `integrate` (primitive) | column of air | weights as a gradient, a reversed scan, a check by hand | rework, theory 9 |
| 14.2 ★ | The backward march: differentiate the steps, or step the derivative? | adverb | `diffrax.BacksolveAdjoint` (strategy) | plankton | two orders of the same idea, what each one stores, heat that can't be unmixed | rework, theory 9 |
| 14.3 ★ | Ten thousand steps won't fit in memory: checkpoints, truncation, reversible steps | adverb | `Checkpointed` (strategy) | lake waves | counting stored states, the square root rule, cutting the past on purpose | rework, theory 9 |
| 14.4 | Through an implicit step, without the matrix | adverb | — | ocean column | one transposed solve, memory against grid size | new ⚒ |
| 14.5 | Learn the term you left out: a small network inside the ODE | verb | `diffrax.diffeqsolve` (algorithm) | plankton | known physics plus a network, training through the solver, what it learned | new |

### Part VIII · Not quite sure

*What if the push is random, or the solver is wrong?*

(tutorials-integ-integrix-15)=
#### 15 · Random pushes

**Level 2 · noun.** A random push added to the equation. [The chapter in integrix](https://jejjohnson.github.io/integrix/tutorials/#int-ch15).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 15.1 ★ | Weather shakes the sea: Brownian motion, SDEs, and two kinds of right | noun | `diffrax.VirtualBrownianTree` (structure) | sea temperature | steps of random size, the right path or the right averages, slow swings from fast weather | new |
| 15.2 | One particle or the whole cloud: from paths to a density, and the drift you forgot | noun | — | ash cloud | a histogram against an equation, the well-mixed test, shared noise | new |

(tutorials-integ-integrix-16)=
#### 16 · A belief about the solution

**Level 2 · noun phrase.** A belief about the solution, step by step. [The chapter in integrix](https://jejjohnson.github.io/integrix/tutorials/#int-ch16).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 16.1 | An ODE solver with error bars, and what a filter does with them | noun phrase | `ODEFilter` (strategy) | plankton | smoothness as a prior, the equation as data, adding two kinds of doubt | rework, theory 7 |

### Part IX · Put it to work

*Does it hold up on a real problem?*

(tutorials-integ-integrix-17)=
#### 17 · Atmosphere

**Level 1 · sentence.** From a methane spectrum to an emission rate, with its error bar. [The chapter in integrix](https://jejjohnson.github.io/integrix/tutorials/#int-ch17).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 17.1 | From a spectrum to an emission rate, and how sure we are | sentence | `run` (algorithm) | methane plume | every module once, two estimates of one leak, the wind and the noise | rework, theory 13 |

(tutorials-integ-integrix-18)=
#### 18 · Ocean

**Level 1 · sentence.** A year in the upper ocean, and which forcing mattered. [The chapter in integrix](https://jejjohnson.github.io/integrix/tutorials/#int-ch18).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 18.1 | A year in the upper ocean, and which forcing mattered | sentence | `imex_solver` (setup) | ocean column | a year of forcing, a closed heat budget, a ranking of days | new |

(tutorials-integ-integrix-19)=
#### 19 · Land

**Level 1 · sentence.** From rain and snow to a river, tuned on its gauge. [The chapter in integrix](https://jejjohnson.github.io/integrix/tutorials/#int-ch19).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 19.1 | From rain and snow to a river, tuned on its gauge | sentence | `SampledPath` (structure) | river | waiting snow, a draining store, training years and test years | new |

(tutorials-integ-others)=
## Taught in the lists of other subjects

These belong to this subject too, and each one is taught in the list of the library that owns it.

| Topic | Chapters |
| --- | --- |
| Integrate: quadrature rules as data | [functax 10 · Weights as data](#tutorials-disc-functax-10) |
| Resampling | [vardax 17 · Particles](#tutorials-var-vardax-17) |

(tutorials-integ-elsewhere)=
## Owned elsewhere

- **A field as a function, and the first look at its quadrature**: functax chapters [1](#tutorials-disc-functax-1) and [5](#tutorials-disc-functax-5), on [the discretisation page](#tutorials-disc-functax-1).
- **Rules on the sphere** (Gauss–Legendre in latitude, HEALPix, Fibonacci and lon-lat point sets): [functax chapter 11](#tutorials-disc-functax-11).
- **Gaussian expectations with a closed rule** (Gauss–Hermite, unscented, sigma points, Taylor), and the cost and gradient expectations of [GP 10.8]: gaussx-infer, taught in [gaussx chapter 12](#tutorials-linalg-gaussx-12) on [the linear-algebra page](#tutorials-linalg-gaussx-12). functax holds domain quadrature only.
- **Particle filters** that use the resamplers and the effective sample size: filterax Part 10 on [the filter page](#tutorials-filter-filterax-10).
- **4D-Var as a method**, with its `forward_adjoint` choices: [vardax chapter 9](#tutorials-var-vardax-9) on [the variational page](#tutorials-var-vardax-9).
- **Uncertain-input GPs and the GP-LVM** that the Ψ-statistics serve: pyrox GP chapter 14 on [the GP page](#tutorials-gp-pyrox-14).
- **Continuous-time flows** (FFJORD, the Hutchinson trace): gauss_flows `06_continuous_time`, on [the Gaussianization page](#tutorials-gauss).
- **Stencils and right-hand sides** of ocean and atmosphere models, and derivatives of gridded fields: gridax and spectraldiffx, on [the PDE page](#tutorials-pde).
- **diffrax, optimistix and lineax** own `diffeqsolve`, the step-size controllers, the SDE solvers, the Newton solve and GMRES; they are not stack libraries and get no tutorials here.

(tutorials-integ-missing)=
## Missing

Reported, not written. None of these is on integrix's `origin/main`.

- A neural ODE or neural CDE model class ([integrix chapter 14](#tutorials-integ-integrix-14) composes an Equinox network with `DiffraxForwardModel` and `SampledPath`), as the fields page already reports.
- A biharmonic diffusivity in `stable_step` (open as integrix#113), for the hyperdiffusion of ocean models in integrix chapters [8](#tutorials-integ-integrix-8) and [9](#tutorials-integ-integrix-9).
- Exponential integrators for a stiff linear part, which [integrix chapter 11](#tutorials-integ-integrix-11) now plans as a notebook marked ⚒; IMEX is the only stiff route in the code.
- Symplectic integrators (Störmer–Verlet) for Hamiltonian dynamics, which [integrix chapter 13](#tutorials-integ-integrix-13) now plans; the leapfrog of [integrix chapter 10](#tutorials-integ-integrix-10) carries a Robert–Asselin filter, which damps.
- Variance reduction for Monte Carlo: control variates, antithetic draws and multilevel Monte Carlo.
- Sparse-grid (Smolyak) cubature for integrals in a moderate number of dimensions, between the tensor rules of [integrix chapter 2](#tutorials-integ-integrix-2) and the sampling of [integrix chapter 5](#tutorials-integ-integrix-5).
