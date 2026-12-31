---
title: "Gaussian processes: the tutorial map"
subtitle: "GeoStack · library tutorials · 22 December 2026"
short_title: "Gaussian processes"
description: "The tutorial map of the Gaussian-process master list, organised around one Gaussian in four forms (moment, precision, spectral, state space): pyrox's own list of 70 notebooks on GP models and kernellib's of 75 on kernels, each with its level, its role and what you call in it, with the topics other libraries teach and the features still missing."
label: "tutorials-gp"
date: "2026-12-22"
keywords: ["tutorials", "Gaussian processes", "pyrox", "kernellib", "gaussx", "four forms", "state space", "GMRF", "spectral"]
---

+++ {"part": "abstract"}

A Gaussian process is one Gaussian measure that can be written in four forms: moment, precision, spectral and state space.
This page sets out the four forms and the bridges between them, and then lists the two series that teach GPs: pyrox's 70 notebooks on GP models and kernellib's 75 on kernels and what can be built from them.
The linear algebra of each form is in [gaussx's list](#tutorials-linalg-gaussx), on the linear-algebra page.
Under the lists are the topics that other libraries teach, and the features that are missing.

+++

Each library's list was copied from its own contents page on 22 December 2026 (pyrox's again on 24 December), so its chapters, numbers and tags are the ones you find there.
[Levels, roles and what you call](#library-tutorials-tags) says what the tags mean, and most of the text around the lists is from 8 December.
The list this page had before, with the key equations and the sources, is [in the history](https://github.com/jejjohnson/geostack/blob/e27578d/docs/tutorials/library/tutorials_gaussian_processes.md).
The master list is `research_notebook/projects/gaussian_processes/TUTORIAL_MASTER_LIST.md`, and the numbers in brackets are its IDs.

(tutorials-gp-four-forms)=
## One Gaussian, four forms

The moment, precision, spectral and state-space forms are not four models but four coordinate systems for one Gaussian measure.
Changing form never changes the distribution; it changes which operations are cheap and which cost $O(N^3)$.

| Form | Core object | Cheap | Painful | Typical cost |
| --- | --- | --- | --- | --- |
| Moment | μ, Σ = k(x, x′) | marginalising (slice Σ) | conditioning, inverting | O(N³) dense |
| Precision | η = Λμ, Λ = Σ⁻¹ | conditioning, fusing (add Λ) | marginalising (needs diag Λ⁻¹) | O(N^{3/2}) sparse in 2-D |
| Spectral | S(ω), or eigenpairs | inverting, differentiating (1/S) | irregular grids, local features | O(N log N) by FFT |
| State space | A, L, H (or F, Q, H) | filtering and smoothing in time | more than one dimension | O(N d³) in 1-D |

**The bridges.** Inverting Σ gives Λ, and moment against precision is the duality of the exponential family: slicing Σ marginalises, slicing Λ conditions, and adding precisions fuses independent evidence. Bochner's theorem and the FFT turn a stationary kernel into its spectral density. A rational spectral density factorises as $S(\omega) = \vert G(i\omega) \vert^2$, which is a linear SDE. Unrolling that SDE over time gives a block-tridiagonal joint precision, so a Kalman filter and RTS smoother are a banded Cholesky factorisation and its back-substitution.

**The sweet spot and where it breaks.** All four forms are exact translates of one another for a 1-D stationary Matérn process with half-integer smoothness ν = p + ½: the kernel, the Whittle–Matérn SPDE, the rational spectrum and the companion-form SDE. Leaving rational spectra (the RBF kernel) breaks exact state space and local precision. Leaving stationarity or regular grids breaks exact spectral diagonalisation, which is where random Fourier features and Hilbert-space bases come from. Leaving 1-D breaks the causal ordering behind O(N) state space, which is why space–time models are state space in time and precision or spectral in space.

**Three cautions this curriculum keeps.**
The Fourier basis diagonalises Σ exactly only on a periodic grid, where Σ is circulant; on a finite non-periodic grid a Toeplitz Σ is diagonalised only asymptotically, and circulant embedding gives exact samples and matrix–vector products but not an exact inverse.
Low-rank structure, Σ ≈ UUᵀ + D made cheap by Woodbury, is what inducing points, Nyström, random features and Hilbert-space bases all compute; it is taught as the compressed moment form, not as a fifth vertex.
The four forms describe the prior and a Gaussian posterior; likelihoods, hyperparameter learning and inference engines are orthogonal to them, so they get their own parts after the forms.

**How the three libraries share it.** gaussx teaches each form as linear algebra, and holds most of the bridges as code: `MaternSDE` and the other SDE kernels, `spde_precision`, `circulant_from_symbol`, `udl_from_ssm_params` and `selected_inverse`. kernellib teaches kernels and the kernel-to-spectrum bridge (every stationary kernel has a `spectral_density`). pyrox teaches GP models in each form, the approximations when a bridge breaks, and everything built on top.

(tutorials-gp-levels)=
## Levels and roles

Every chapter and notebook in the libraries' lists carries a level and a role, and a notebook also says what you call in it.
The examples here are from the GP lists, and the tags mean the same on every page of [the map](#library-tutorials).

**The level is how deep you have opened the method.**
Level 1 is the whole of it, level 2 opens one piece, and level 3 opens one piece of that.
Each library counts from its own method, so level 1 in gaussx is a linear-algebra problem solved from end to end, although a GP in pyrox takes that whole solve as one step.

**The role is the job a piece does for the entry above it**, in the grammar of the role ladder: a noun is what the method acts on, an adjective is a property of that noun, a verb is what is done, an adverb is how, a noun phrase holds the answer, and a sentence is the whole method.
It is relative, so the spectral form is an adverb in pyrox (how the Gaussian is stored), whereas in gaussx, "stationary" is what a covariance is like ([chapter 7](#tutorials-linalg-gaussx-7)).

An adjective is an assumption that makes a method cheap or valid.
The covariance of sea-surface height on a full grid is the noun, and "separable in space and time" is the adjective that lets pyrox 3.3 solve it with two small eigendecompositions.
We use it only where the property is what the notebook teaches.

Some entries do not fit, and we left them that way.
**Mixed** marks an entry that bundles several roles, such as pyrox 10.1, which compares a changed prior (a noun) with an approximate posterior (a noun phrase).

**What you call is the main object you import, and its rung on the same ladder.**
The two can differ because a role looks up at the chapter above it, whereas a rung stays with the object wherever it is used.
[gaussx 7.2](#tutorials-linalg-gaussx-7) is a verb (diagonalise once), but what you import is `DiagonalizedOperator`, a structure.

| Rung | What it is | Same word as |
| --- | --- | --- |
| structure | what the calls act on, such as a kernel or a Kronecker product | noun |
| primitive | one call on it | verb |
| strategy | settings that say how to compute | adverb |
| model | an object that holds meaning and state | noun phrase |
| algorithm | a method over models, as one function | sentence |
| step | one transformation with its settings, ready to chain | sentence with its settings |
| recipe | steps chained into one job | paragraph |
| setup | builds a structure or a model's state once, beside the ladder | none |

No notebook is a recipe yet, because each one calls the pieces directly.
An adjective has no rung, because you import the object that has the property, not the property itself.
A dash means that the row names no code yet, or is a comparison.

The columns on the left are the level, the status, the role and the rung of what you call: ✓ a notebook covers it today, ◐ part of it exists here or in a sister library, ○ it is still to be written.
This tree is pyrox's; every other list has its own tree, folded under its title.

```text
L1    sentence                Gaussian processes (70)
                              ├── I · One Gaussian, four forms (19): which form is cheap?
                              │   ├── START HERE
L1    sentence                │   │   ├── 1  One process, four forms
L2  ✓ verb         model      │   │   │   ├── 1.1  One Matérn process, written four ways
L2  ✓ adverb                  │   │   │   └── 1.2  What each form makes cheap
L2    noun                    │   │   └── 2  From a kernel to a prior  (building kernels: the kernellib series)
L3  ✓ noun         model      │   │       └── 2.1  Draws, hyperparameters as random variables, and checking the prior
                              │   ├── THE FOUR FORMS, EXACTLY
L2    adverb                  │   │   ├── 3  Moment
L3  ✓ verb         model      │   │   │   ├── 3.1  The dense solve: posterior and evidence
L3  ✓ noun         model      │   │   │   ├── 3.2  Linear observations: derivatives, boundaries, footprints
L3  ✓ adjective    structure  │   │   │   ├── 3.3  Composed: Kronecker on a full grid
L3  ✓ noun         structure  │   │   │   └── 3.4  Composed: sums, trend + season + space
L2    adverb                  │   │   ├── 4  Precision
L3  ✓ verb         model      │   │   │   ├── 4.1  Conditioning by adding: a Markov chain
L3  ✓ noun         structure  │   │   │   ├── 4.2  Areal GMRFs: CAR, ICAR, BYM2
L3  ✓ noun         structure  │   │   │   └── 4.3  Composed: space ⊗ time, stacked fields  ★
L2    adverb                  │   │   ├── 5  Spectral
L3  ✓ verb         setup      │   │   │   ├── 5.1  The periodic grid: solve by FFT
L3  ✓ noun         structure  │   │   │   ├── 5.2  Spectral mixtures, fitted to data
L3  ✓ noun         setup      │   │   │   └── 5.3  Composed: 2-D grids, products, sums  ★
L2    adverb                  │   │   └── 6  State space
L3  ✓ verb         model      │   │       ├── 6.1  Matérn as an SDE: Kalman filter and streaming
L3  ✓ verb         model      │   │       ├── 6.2  Training through the filter
L3  ✓ noun         model      │   │       ├── 6.3  Composed: space–time, changepoints  ⚒
L3  ✓ noun         model      │   │       └── 6.4  Composed: many sites, shared and local
                              │   └── ACROSS THE FORMS
L2    mixed                   │       └── 7  What the forms share
L3  ✓ noun         structure  │           ├── 7.1  One graph, two ways: sparse precision and eigenvectors
L3  ✓ verb         algorithm  │           └── 7.2  Matheron's rule: condition a sample, not a covariance
                              ├── II · One posterior, three approximations (26): what do you give up when no form is cheap?
                              │   ├── APPROXIMATE THE SOLVER
L2    adverb                  │   │   └── 8  Products instead of factors
L3  ✓ verb         strategy   │   │       ├── 8.1  Preconditioned CG: mean and evidence
L3  ✓ verb         model      │   │       ├── 8.2  Pathwise samples: one solve per draw
L3  ✓ verb         setup      │   │       ├── 8.3  Predicting: caches and stochastic variances
L3  ✓ noun         model      │   │       ├── 8.4  A grid with holes: latent Kronecker  ★
L3  ✓ adverb       strategy   │   │       ├── 8.5  Beyond CG: stochastic dual descent  ★
L3  ✓ adverb       setup      │   │       └── 8.6  Stopping early: the solver's error as uncertainty  ★
                              │   ├── APPROXIMATE THE MODEL
L2    noun                    │   │   └── 9  A simpler prior
L3  ✓ noun         setup      │   │       ├── 9.1  Moment: low rank, from Woodbury to KISS-GP
L3  ✓ noun         structure  │   │       ├── 9.2  Precision: SPDE on a mesh
L3  ✓ noun         model      │   │       ├── 9.3  Precision: Vecchia, few neighbours  ★
L3  ✓ noun         structure  │   │       ├── 9.4  Spectral: random features, Hilbert space
L3  ✓ noun         structure  │   │       ├── 9.5  State space: truncated harmonics, RBF  ★
L3  ✓ mixed        setup      │   │       ├── 9.6  Any form: local GPs, neighbourhoods and experts  ★
L3  ✓ noun         model      │   │       └── 9.7  Two at once: low rank plus neighbours  ★
                              │   └── APPROXIMATE THE POSTERIOR
L2    noun phrase             │       ├── 10 Because there is too much data
L3  ✓ mixed                   │       │   ├── 10.1 Same inducing points, two meanings: FITC and VFE
L3  ✓ verb         model      │       │   ├── 10.2 SVGP and mini-batches
L3  ✓ noun phrase  model      │       │   ├── 10.3 Guide families and inter-domain features
L3  ✓ verb         algorithm  │       │   ├── 10.4 SVGP as linear algebra
L3  ✓ noun         structure  │       │   ├── 10.5 Variational Fourier and spherical harmonics
L3  ✓ noun phrase  model      │       │   ├── 10.6 Sparse Markov GPs
L3  ✓ verb         model      │       │   └── 10.7 Decoupled samples: Matheron with inducing points
L2    noun phrase             │       └── 11 Because the likelihood isn't Gaussian
L3  ✓ noun         structure  │           ├── 11.1 The zoo: classes, counts, limits, monotone, positive
L3  ✓ noun phrase  model      │           ├── 11.2 Gaussian sites, and expectations under a Gaussian
L3  ✓ adverb       strategy   │           ├── 11.3 From Newton to Laplace, and its relatives
L3  ✓ adverb       strategy   │           ├── 11.4 Expectation propagation
L3  ✓ adverb       algorithm  │           ├── 11.5 Variational inference
L3  ✓ adverb       algorithm  │           └── 11.6 Sites in the fast forms: INLA and Markov GPs
                              ├── III · One model, every unknown (11): what else don't you know?
L2    noun                    │   ├── 12 The prior: m and k
L3  ✓ noun                    │   │   ├── 12.1 Mean: trends, and physics plus a GP  ★ ⚒
L3  ✓ noun                    │   │   └── 12.2 Kernel: let a network find the inputs
L2    noun                    │   ├── 13 The hyperparameters: θ
L3  ✓ adverb       model      │   │   ├── 13.1 Moment form: marginal, centred, non-centred
L3  ✓ adverb       model      │   │   ├── 13.2 Priors in the other three forms
L3  ✓ adverb                  │   │   ├── 13.3 MAP and NUTS, and what the data can't identify
L3  ✓ adverb       algorithm  │   │   ├── 13.4 Ensembles of fits
L3  ✓ noun                    │   │   └── 13.5 Groups: hierarchical GPs
L2    noun                    │   └── 14 The data: x and y
L3  ✓ verb         algorithm  │       ├── 14.1 Predicting at uncertain inputs
L3  ✓ noun         algorithm  │       ├── 14.2 GP-LVM: when no input is known
L3  ✓ adjective    structure  │       ├── 14.3 Uneven noise: a heteroscedastic GP
L3  ✓ noun         model      │       └── 14.4 Gaps and limits: missing, censored, missing for a reason  ★
                              ├── IV · Many functions, one covariance (5): what if there is more than one function?
L2    noun                    │   ├── 15 Vectors of GPs
L3  ✓ adverb                  │   │   ├── 15.1 Side by side: many GPs at once
L3  ✓ noun         structure  │   │   ├── 15.2 Mixed: ICM, LMC, coarse and fine simulators
L3  ✓ adjective    structure  │   │   └── 15.3 Tied by physics: curl-free, divergence-free  ★
L2    noun                    │   └── 16 Stacked
L3  ✓ noun         model      │       ├── 16.1 The layers: inducing points or random features  ★
L3  ✓ verb                    │       └── 16.2 Between layers: random samples or sigma points  ★
                              └── V · Put it to work (9): can you trust it, and what will you do with it?
L2    verb                        ├── 17 Check
L3  ✓ verb         primitive      │   ├── 17.1 Evidence, leave-one-out, and why they disagree
L3  ✓ verb                        │   └── 17.2 Scores: CRPS, coverage, rank histograms
L2    verb                        ├── 18 Decide
L3  ✓ verb                        │   ├── 18.1 Bayesian optimisation and emulators
L3  ✓ verb                        │   └── 18.2 Sensor placement: where to measure next
                                  └── CAPSTONES: the same four decisions, different answers
L1  ○ sentence     structure          ├── 19 Ocean:    19.1 A sea-surface-height map from satellite tracks  ★
L1  ○ sentence                        ├── 20 Extremes: 20.1 Return levels in space and time  (pyrox-xtreme)  ★
L1    sentence                        └── 21 Methane: one chain, three questions  (plumax)
L1  ○ sentence                            ├── 21.1 Retrieval: how much gas is in each pixel?  ★
L1  ○ sentence                            ├── 21.2 Emission: how fast is the source leaking?  ★
L1  ○ sentence     model                  └── 21.3 Persistency: is it on, and when will it be on again?  ★ ⚒
```

(tutorials-gp-pyrox)=
## pyrox: Gaussian processes (70 notebooks)

These are pyrox's own chapters and notebooks, with pyrox's numbers, so 6.1 is the same notebook here and there.
[pyrox's page](https://jejjohnson.github.io/pyrox/tutorials/) is the source: it also explains each chapter, states its objectives and lists what has to be built first.
The three notebooks of chapter 21 will live in plumax and the one of chapter 20 in pyrox-xtreme.
In the equations, $\mat{A} = \mat{K}_{XX} + \sigma_\varepsilon^2 \mat{I}$ is the covariance of the noisy data.
★ marks material that the master list did not have, and ⚒ a notebook that needs something built in a library first.

### Part I · One Gaussian, four forms

*Which form is cheap?*

(tutorials-gp-pyrox-1)=
#### 1 · One process, four forms

**Level 1 · sentence.** The whole method on one small problem, before any piece of it is opened. [The chapter in pyrox](https://jejjohnson.github.io/pyrox/tutorials/#gp-ch1).

**Key equations**
- Moment form: $\vect{f} \sim \mathcal{N}(\gvect{\mu}, \gmat{\Sigma})$ with $\Sigma_{ij} = k(\vect{x}_i, \vect{x}_j)$
- Precision form: $\log p(\vect{f}) = -\frac{1}{2} \vect{f}^\top \gmat{\Lambda} \vect{f} + \gvect{\eta}^\top \vect{f} + c$ with $\gmat{\Lambda} = \gmat{\Sigma}^{-1}$ and $\gvect{\eta} = \gmat{\Lambda} \gvect{\mu}$; for this process it is sparse once $\vect{f}$ is replaced by the state $\vect{s} = (f, f')$ at every point
- Spectral form: $S(\omega) = \int k(\tau) e^{-i \omega \tau} \mathrm{d}\tau$, and on a periodic grid $\gmat{\Sigma} = \mathcal{F}^{-1} \mathrm{diag}(\vect{s}) \mathcal{F}$
- State-space form: $\mathrm{d}\vect{s}(t) = \mat{F} \vect{s}(t) \mathrm{d}t + \mat{L} \mathrm{d}\vect{w}(t)$ and $f(t) = \mat{H} \vect{s}(t)$
- The Matérn sweet spot in 1-D: $S(\omega) \propto (\kappa^2 + \omega^2)^{-(p + 1)}$ for $\nu = p + \frac{1}{2}$, and $(\kappa^2 - \Delta)^{\alpha/2} f = \mathcal{W}$ with $\alpha = \nu + \frac{1}{2}$

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 1.1 | One Matérn process, written four ways | verb | `GPPrior` (model) | — | exists, [one sea level, four forms](https://jejjohnson.github.io/pyrox/gp-start/) | one log-likelihood computed four ways, agreement to round-off, a precision that is sparse over values and slopes but dense over values alone, the bridges as code |
| 1.2 | What each form makes cheap | adverb | — | — | exists, [what each form makes cheap](https://jejjohnson.github.io/pyrox/gp-start-cheap/) | one score timed against $N$, the map and a draw at one size, then an irregular grid, a non-rational kernel and a second dimension |

(tutorials-gp-pyrox-2)=
#### 2 · From a kernel to a prior

**Level 2 · noun.** The prior, which is what every later chapter conditions. [The chapter in pyrox](https://jejjohnson.github.io/pyrox/tutorials/#gp-ch2).

**Key equations**
- A draw, with the hyperparameters fixed: $\vect{f} = \vect{m} + \mat{L}_{\gvect{\theta}} \vect{z}$ with $\mat{K}_{\gvect{\theta}} = \mat{L}_{\gvect{\theta}} \mat{L}_{\gvect{\theta}}^\top$ and $\vect{z} \sim \mathcal{N}(\vect{0}, \mat{I})$
- With random hyperparameters: $p(\vect{f}) = \int \mathcal{N}(\vect{f} \mid \vect{m}, \mat{K}_{\gvect{\theta}}) p(\gvect{\theta}) \mathrm{d}\gvect{\theta}$, which is no longer Gaussian; a random amplitude gives it heavier tails
- A prior from a range: choose $p(\ell)$ so that $P(\ell < \ell_{\mathrm{low}}) = P(\ell > \ell_{\mathrm{high}}) = 0.01$
- A check for the length, for a smooth stationary kernel with mean zero: $f$ crosses zero $\frac{1}{\pi} \sqrt{-k''(0) / k(0)}$ times per unit of distance on average, which is $\frac{1}{\pi \ell}$ for the RBF
- What the model expects to measure: $\tilde{\vect{y}} = \vect{f} + \gvect{\varepsilon}$ with $\vect{f}$ and the noise drawn from the prior

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 2.1 | Draws, hyperparameters as random variables, and checking the prior | noun | `GPPrior` (model) | — | exists, P `02_priors/00_kernel_to_prior` | kernels as NumPyro models, a range turned into a prior, a mixture with heavy tails, crossings and heights as checks, a prior that fails and its repair |

(tutorials-gp-pyrox-3)=
#### 3 · Moment

**Level 2 · adverb.** How the Gaussian is stored: as a covariance. [The chapter in pyrox](https://jejjohnson.github.io/pyrox/tutorials/#gp-ch3).

**Key equations**
- Posterior: $m_*(\vect{x}_*) = \vect{k}_*^\top \mat{A}^{-1} \vect{y}$ and $v_*(\vect{x}_*) = k(\vect{x}_*, \vect{x}_*) - \vect{k}_*^\top \mat{A}^{-1} \vect{k}_*$
- Evidence: $\log p(\vect{y}) = -\frac{1}{2} \vect{y}^\top \mat{A}^{-1} \vect{y} - \frac{1}{2} \log |\mat{A}| - \frac{N}{2} \log 2\pi$
- Linear observations: $\mathrm{cov}(\mathcal{L}f(\vect{x}), f(\vect{x}')) = \mathcal{L}_{\vect{x}} k(\vect{x}, \vect{x}')$ and $\mathrm{cov}(\mathcal{L}f(\vect{x}), \mathcal{L}f(\vect{x}')) = \mathcal{L}_{\vect{x}} \mathcal{L}_{\vect{x}'} k(\vect{x}, \vect{x}')$
- Full grid: $\mat{K} = \mat{K}_t \otimes \mat{K}_s$ and $(\mat{K} + \sigma_\varepsilon^2 \mat{I})^{-1} = (\mat{Q}_t \otimes \mat{Q}_s) (\gmat{\Lambda}_t \otimes \gmat{\Lambda}_s + \sigma_\varepsilon^2 \mat{I})^{-1} (\mat{Q}_t \otimes \mat{Q}_s)^\top$
- Parts of a sum: $f = \sum_i f_i$ and $\mathbb{E}[\vect{f}_i \mid \vect{y}] = \mat{K}_i (\sum_j \mat{K}_j + \sigma_\varepsilon^2 \mat{I})^{-1} \vect{y}$

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 3.1 | The dense solve: posterior and evidence | verb | `GPPrior` (model) | 3.2, 3.3, 3.9 | exists, P `exact_gp_regression` | conditioning by a Schur complement, data fit against complexity, known noise that differs per point; *numerics:* jitter and float32 |
| 3.2 | Linear observations: derivatives, boundaries, footprints | noun | `GPPrior` (model) | 3.16, 3.17 | exists, [linear observations](https://jejjohnson.github.io/pyrox/gp-linear/) and P `gp_derivatives` | any linear operator, for observing and for predicting; blurred satellite pixels; sensitivities with error bars |
| 3.3 | Composed: Kronecker on a full grid | adjective | `Kronecker` (structure) | 4.1, 4.5 | exists, [one big solve becomes two small ones](https://jejjohnson.github.io/pyrox/gp-grid/) | Roth's lemma, two small eigendecompositions, the evidence; what one missing reading breaks, and how to patch it |
| 3.4 | Composed: sums, trend + season + space | noun | `SumOfKroneckers` (structure) | 4.3, 4.4 | exists, [trend + season + space](https://jejjohnson.github.io/pyrox/gp-sums/) | additive models, reading one component, a sum of two Kronecker products |

(tutorials-gp-pyrox-4)=
#### 4 · Precision

**Level 2 · adverb.** How the Gaussian is stored: as an inverse covariance. [The chapter in pyrox](https://jejjohnson.github.io/pyrox/tutorials/#gp-ch4).

**Key equations**
- Conditioning by addition: $\gmat{\Lambda}_{\mathrm{post}} = \gmat{\Lambda} + \mat{H}^\top \mat{R}^{-1} \mat{H}$ and $\gvect{\eta}_{\mathrm{post}} = \gvect{\eta} + \mat{H}^\top \mat{R}^{-1} \vect{y}$
- Conditional of a subset: $\vect{f}_A \mid \vect{f}_B$ has precision $\gmat{\Lambda}_{AA}$ and mean $\gvect{\mu}_A - \gmat{\Lambda}_{AA}^{-1} \gmat{\Lambda}_{AB} (\vect{f}_B - \gvect{\mu}_B)$
- Proper CAR: $\gmat{\Lambda} = \tau (\mat{D} - \rho \mat{W})$ with $\rho \in [0, 1)$, and ICAR at $\rho = 1$
- BYM2: $\vect{f} = \sigma (\sqrt{1 - \phi} \vect{v} + \sqrt{\phi} \vect{u})$ with $\vect{v}$ independent noise and $\vect{u}$ a scaled ICAR field
- Multiply: $(\gmat{\Sigma}_t \otimes \gmat{\Sigma}_s)^{-1} = \gmat{\Lambda}_t \otimes \gmat{\Lambda}_s$
- Stack: for $\vect{y} = \mat{H}_1 \vect{f}_1 + \mat{H}_2 \vect{f}_2 + \gvect{\varepsilon}$ the joint precision is $\mathrm{blkdiag}(\gmat{\Lambda}_1, \gmat{\Lambda}_2) + [\mat{H}_1, \mat{H}_2]^\top \mat{R}^{-1} [\mat{H}_1, \mat{H}_2]$

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 4.1 | Conditioning by adding: a Markov chain | verb | `MultivariateNormalPrecision` (model) | — | exists, [a Markov chain](https://jejjohnson.github.io/pyrox/gp-chain/) | a tridiagonal $\gmat{\Lambda}$, fusing by addition, slicing $\gmat{\Lambda}$ to condition, marginal variances by selected inversion |
| 4.2 | Areal GMRFs: CAR, ICAR, BYM2 | noun | `CAR` (structure) | — | exists, [areas](https://jejjohnson.github.io/pyrox/gp-areas/) | neighbourhood precisions, smoothing between regions, intrinsic fields and their constraints |
| 4.3 ★ | Composed: space $\otimes$ time, stacked fields | noun | `pyrox_lgm.Kronecker` (structure) | — | exists, [space × time](https://jejjohnson.github.io/pyrox/gp-spacetime/) | a Kronecker product of sparse precisions, two fields observed as a sum, fill-in |

(tutorials-gp-pyrox-5)=
#### 5 · Spectral

**Level 2 · adverb.** How the Gaussian is stored: as a spectrum. [The chapter in pyrox](https://jejjohnson.github.io/pyrox/tutorials/#gp-ch5).

**Key equations**
- Bochner: $k(\tau) = \frac{1}{2\pi} \int S(\omega) e^{i \omega \tau} \mathrm{d}\omega$ with $S \ge 0$
- Periodic grid: $\gmat{\Sigma}^{-1} = \mathcal{F}^{-1} \mathrm{diag}(1/\vect{s}) \mathcal{F}$ and $\log |\gmat{\Sigma}| = \sum_j \log s_j$
- The posterior mean as a filter: $\hat{m}_j = \frac{s_j}{s_j + \sigma_\varepsilon^2} \hat{y}_j$
- Spectral mixture in 1-D: $k(\tau) = \sum_q w_q \exp(-\frac{1}{2} v_q \tau^2) \cos(\mu_q \tau)$
- Separable on two axes: $S(\omega_s, \omega_t) = S_s(\omega_s) S_t(\omega_t)$, and $S = S_1 + S_2$ for a sum of fields

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 5.1 | The periodic grid: solve by FFT | verb | `circulant_from_symbol` (setup) | 4.7 | exists, [solve by FFT](https://jejjohnson.github.io/pyrox/gp-fft/) | circulant covariance, solve and log-determinant by FFT, the posterior as a filter, the error on a non-periodic grid |
| 5.2 | Spectral mixtures, fitted to data | noun | `RBFFourierFeatures` (structure) | 7.5, 7.6 | exists, P `spectral_kernel_models` | a spectrum as a sum of Gaussians, initialising from a periodogram, extrapolation |
| 5.3 ★ | Composed: 2-D grids, products, sums | noun | `circulant_from_symbol` (setup) | — | exists, [2-D grids, products, sums](https://jejjohnson.github.io/pyrox/gp-waves/) | the 2-D FFT, separable and non-separable spectra, signal plus red noise |

(tutorials-gp-pyrox-6)=
#### 6 · State space

**Level 2 · adverb.** How the Gaussian is stored: as a short state that moves through time. [The chapter in pyrox](https://jejjohnson.github.io/pyrox/tutorials/#gp-ch6).

**Key equations**
- Discretisation: $\mat{A}_k = \exp(\mat{F} \Delta t_k)$ and $\mat{Q}_k = \mat{P}_\infty - \mat{A}_k \mat{P}_\infty \mat{A}_k^\top$
- Kalman update: $\mat{S}_k = \mat{H}\bar{\mat{P}}_k\mat{H}^\top + \mat{R}$, $\mat{G}_k = \bar{\mat{P}}_k \mat{H}^\top \mat{S}_k^{-1}$ and $\vect{s}_k = \bar{\vect{s}}_k + \mat{G}_k(\vect{y}_k - \mat{H}\bar{\vect{s}}_k)$
- Evidence from the filter: $\log p(\vect{y}) = \sum_k \log \mathcal{N}(\vect{y}_k; \mat{H}\bar{\vect{s}}_k, \mat{S}_k)$
- Add: $f = f_1 + f_2$ stacks the states, $\mat{F} = \mathrm{blkdiag}(\mat{F}_1, \mat{F}_2)$ and $\mat{H} = [\mat{H}_1, \mat{H}_2]$
- Space × time: one state per place, $\mat{F} = \mat{I} \otimes \mat{F}_t$ and $\mat{P}_\infty = \mat{K}_s \otimes \mat{P}_{\infty, t}$
- Changepoint at $c$: $k(t, t') = (1 - a(t)) k_1(t, t') (1 - a(t')) + a(t) k_2(t, t') a(t')$ with $a$ a step or a sigmoid at $c$

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 6.1 | Matérn as an SDE: Kalman filter and streaming | verb | `MarkovGPPrior` (model) | 8.6, 8.7, 8.9, 8.33 | exists, [Kalman, streaming](https://jejjohnson.github.io/pyrox/gp-stream/), P `ssm/markov_gp_sde_kernels`, P `ssm/markov_gp_kalman` | companion-form SDEs, the filter and the smoother, irregular times, filter-only updates as data arrive |
| 6.2 | Training through the filter | verb | `MarkovGPPrior` (model) | 8.10 | exists, P `ssm/markov_gp_training` | gradients of the evidence, one compiled pass; *numerics:* gradients through a long scan |
| 6.3 ⚒ | Composed: space–time, changepoints | noun | `LinearGaussianSSMPrior` (model) | 8.28, 8.31, 8.34 | exists, [space and time](https://jejjohnson.github.io/pyrox/gp-coast/) | one state per place, a field that travels, seas stacked in one state, the day of a jump from one walk back |
| 6.4 | Composed: many sites, shared and local | noun | `MarkovGPSitesPrior` (model) | 8.32 | exists, P `ssm/ssm_hierarchical_sites`, P `ssm/ssm_shared_plus_site`, P `ssm/ssm_spatial_hierarchical` | a regional state plus one per site, what sharing buys a short record |

(tutorials-gp-pyrox-7)=
#### 7 · What the forms share

**Level 2 · mixed.** One noun and one verb that belong to no single form. [The chapter in pyrox](https://jejjohnson.github.io/pyrox/tutorials/#gp-ch7).

**Key equations**
- Graph Matérn field: $\vect{f} \sim \mathcal{N}(\vect{0}, (\kappa^2 \mat{I} + \mat{L})^{-\alpha})$ with $\mat{L} = \mat{D} - \mat{W}$, sparse in precision form for a small integer $\alpha$
- The same field by eigenvectors: $\gmat{\Sigma} = \sum_j (\kappa^2 + \lambda_j)^{-\alpha} \vect{u}_j \vect{u}_j^\top$ with $\mat{L}\vect{u}_j = \lambda_j \vect{u}_j$
- Matheron's rule: $f \mid \vect{y} \stackrel{d}{=} f_0 + k(\cdot, \mat{X}) \mat{A}^{-1} (\vect{y} - f_0(\mat{X}) - \gvect{\varepsilon})$ with $f_0$ a prior draw and $\gvect{\varepsilon}$ a noise draw

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 7.1 | One graph, two ways: sparse precision and eigenvectors | noun | `GraphMatern` (structure) | 2.16, 7.16 | exists, [one graph, two ways](https://jejjohnson.github.io/pyrox/gp-graph/) | the graph Laplacian as a sparse precision and as an eigenbasis, cost against graph size, truncating the basis |
| 7.2 | Matheron's rule: condition a sample, not a covariance | verb | `matheron_update` (algorithm) | 9.4, 9.5 | exists, [Matheron's rule](https://jejjohnson.github.io/pyrox/gp-matheron/) | a prior draw plus an update, joint conditional samples, checks against the dense posterior |

### Part II · One posterior, three approximations

*What do you give up when no form is cheap?*

Start with [one posterior, three approximations](https://jejjohnson.github.io/pyrox/gp-approx/): one map of sea level, solved exactly and then with each of the three.

(tutorials-gp-pyrox-8)=
#### 8 · Products instead of factors

**Level 2 · adverb.** How the solve is done once a factor costs too much. [The chapter in pyrox](https://jejjohnson.github.io/pyrox/tutorials/#gp-ch8).

**Key equations**
- CG convergence: ${\Vert \vect{v}_j - \vect{v} \Vert}_{\mat{A}} \le 2 (\frac{\sqrt{\kappa} - 1}{\sqrt{\kappa} + 1})^j {\Vert \vect{v}_0 - \vect{v} \Vert}_{\mat{A}}$ with $\kappa$ the condition number of the (preconditioned) matrix
- Evidence gradient by probes: $\mathrm{tr}(\mat{A}^{-1} \partial_\theta \mat{A}) \approx \frac{1}{P} \sum_{p=1}^P \vect{z}_p^\top \mat{A}^{-1} (\partial_\theta \mat{A}) \vect{z}_p$
- Cached mean and LOVE: $\gvect{\alpha} = \mat{A}^{-1} \vect{y}$ once, and $\mat{A}^{-1} \approx \mat{Q} \mat{T}^{-1} \mat{Q}^\top$ from a few Lanczos steps
- Latent Kronecker: $\mat{K}_{XX} = \mat{P} (\mat{K}_t \otimes \mat{K}_s) \mat{P}^\top$ with $\mat{P}$ selecting the observed cells
- The dual problem: $\gvect{\alpha} = \arg\min_{\vect{a}} \frac{1}{2} \vect{a}^\top \mat{A} \vect{a} - \vect{a}^\top \vect{y}$, descended on random rows
- Computation-aware variance: $v_j(\vect{x}_*) = k(\vect{x}_*, \vect{x}_*) - \vect{k}_*^\top \mat{C}_j \vect{k}_*$ with $\mat{C}_j = \mat{S}_j (\mat{S}_j^\top \mat{A} \mat{S}_j)^{-1} \mat{S}_j^\top$ after $j$ solver steps

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 8.1 | Preconditioned CG: mean and evidence | verb | `PreconditionedCGSolver` (strategy) | 5.15, 3.11 | exists, [twenty years of CO₂ from ships](https://jejjohnson.github.io/pyrox/gp-cg/), P `gp_solver_choices` | one case per form, preconditioners, stochastic log-determinants; *numerics:* differentiating an iterative solve |
| 8.2 | Pathwise samples: one solve per draw | verb | `PathwiseSampler` (model) | 9.1, 9.2 | exists, [a lost buoy](https://jejjohnson.github.io/pyrox/gp-samples/), P `gp_pathwise` | Matheron's rule at scale, a random-feature prior draw, a function you can evaluate anywhere |
| 8.3 | Predicting: caches and stochastic variances | verb | `build_prediction_cache` (setup) | 3.4 | exists, [prediction caches](https://jejjohnson.github.io/pyrox/gp-caches/) | solve once and reuse it, LOVE and its error bound, variances by probes |
| 8.4 ★ | A grid with holes: latent Kronecker | noun | `KroneckerGPPrior` (model) | — | exists, [a grid with holes](https://jejjohnson.github.io/pyrox/gp-holes/) | a full grid in the prior and gaps in the data, products through the mask, the gap fraction where it stops paying |
| 8.5 ★ | Beyond CG: stochastic dual descent | adverb | `StochasticDualDescentSolver` (strategy) | 5.16 | exists, [stochastic dual descent](https://jejjohnson.github.io/pyrox/gp-sdd/) | random rows, a step length from a few batches, momentum and averaging, a good mean long before convergence |
| 8.6 ★ | Stopping early: the solver's error as uncertainty | adverb | `partial_inverse` (setup) | — | exists, [stopping early](https://jejjohnson.github.io/pyrox/gp-stopping/) | a variance that counts the solver's error, choosing a budget, and why fewer readings can beat an early stop |

(tutorials-gp-pyrox-9)=
#### 9 · A simpler prior

**Level 2 · noun.** A simpler prior in place of the one you wanted, conditioned exactly. [The chapter in pyrox](https://jejjohnson.github.io/pyrox/tutorials/#gp-ch9).

**Key equations**
- Low rank by Woodbury: $(\mat{U}\mat{U}^\top + \mat{D})^{-1} = \mat{D}^{-1} - \mat{D}^{-1} \mat{U} (\mat{I} + \mat{U}^\top \mat{D}^{-1} \mat{U})^{-1} \mat{U}^\top \mat{D}^{-1}$
- Nyström: $\mat{Q}_{XX} = \mat{K}_{XZ} \mat{K}_{ZZ}^{-1} \mat{K}_{ZX}$, and KISS-GP: $\mat{K}_{XX} \approx \mat{W} \mat{K}_{ZZ} \mat{W}^\top$ with $\mat{Z}$ a grid and $\mat{W}$ sparse interpolation weights
- SPDE on a mesh: $(\kappa^2 - \Delta)^{\alpha/2} f = \mathcal{W}$ gives $\gmat{\Lambda} \propto \kappa^4 \mat{C} + 2\kappa^2 \mat{G} + \mat{G}\mat{C}^{-1}\mat{G}$ for $\alpha = 2$
- Vecchia: $p(\vect{f}) \approx \prod_i p(f_i \mid \vect{f}_{c(i)})$, so $\tilde{\gmat{\Lambda}} = (\mat{I} - \mat{B})^\top \mat{D}^{-1} (\mat{I} - \mat{B})$ with at most $|c(i)|$ entries per row of $\mat{B}$
- Random Fourier features: $\phi(\vect{x}) = \sigma \sqrt{2/F} \cos(\mat{W}\vect{x} + \vect{b})$ with the rows of $\mat{W}$ drawn from the normalised $S$
- Hilbert-space GP: $k(\vect{x}, \vect{x}') \approx \sum_{j=1}^J S(\sqrt{\lambda_j}) \phi_j(\vect{x}) \phi_j(\vect{x}')$ with Laplacian eigenpairs on a box, the basis of the kernel series' [2.4](https://jejjohnson.github.io/kernellib/tutorials/#kern-ch2) cut short
- Truncated harmonics: $k(\tau) \approx \sum_{j=0}^J q_j^2 \cos(j \omega_0 \tau)$, with a two-dimensional rotation per harmonic as its state
- Low rank plus neighbours: $\gmat{\Sigma} \approx \mat{Q}_{XX} + \mathrm{Vecchia}(\gmat{\Sigma} - \mat{Q}_{XX})$

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 9.1 | Moment: low rank, from Woodbury to KISS-GP | noun | `low_rank_plus_diag` (setup) | 4.2, 4.6, 7.9 | exists, [the ozone hole](https://jejjohnson.github.io/pyrox/gp-lowrank/), the explainer P `explainers/averaging_kernel_kiss_gp` | kernels that are exactly low rank, Nyström, interpolation onto a grid |
| 9.2 | Precision: SPDE on a mesh | noun | `SPDE` (structure) | 4.8 | exists, [the salt of the Baltic Sea](https://jejjohnson.github.io/pyrox/gp-spde/), P `lgm_mcmc_inla` | from Matérn parameters to $(\kappa, \tau, \alpha)$, finite elements, mesh size and boundary effects |
| 9.3 ★ | Precision: Vecchia, few neighbours | noun | `VecchiaGPPrior` (model) | — | exists, [the water without oxygen](https://jejjohnson.github.io/pyrox/gp-vecchia/); first look, [neighbours](https://jejjohnson.github.io/pyrox/gp-approx-simpler/) | ordering, conditioning sets, irregular points without a mesh |
| 9.4 | Spectral: random features, Hilbert space | noun | `HSGPFeatures` (structure) | 7.7–7.9, 7.12, 7.14 | exists, [a prior made of waves](https://jejjohnson.github.io/pyrox/gp-features/), P `random_fourier_features` | random against fixed waves, how many are enough, the boundary factor, pairs against random phases |
| 9.5 ★ | State space: truncated harmonics, RBF | noun | `RBFSDE` (structure) | 8.7 | exists, [only the Sun of today](https://jejjohnson.github.io/pyrox/gp-harmonics/), P `ssm/markov_gp_sde_kernels` | a periodic kernel as a few oscillators, an RBF spectrum made rational, how many nats a cut costs, what a stationary kernel can't know |
| 9.6 ★ | Any form: local GPs, neighbourhoods and experts | mixed | `LocalGP` (setup) | — | exists, [how high the Arctic sea ice stands](https://jejjohnson.github.io/pyrox/gp-local/) | one GP per window, combining experts, seams, own settings per window, why there is no single consistent process |
| 9.7 ★ | Two at once: low rank plus neighbours | noun | `VIFGPPrior` (model) | — | exists, [a gap in the dust](https://jejjohnson.github.io/pyrox/gp-fullscale/) | inducing points for the large scale, Vecchia for what is left, hidden strips where the score sees nothing |

(tutorials-gp-pyrox-10)=
#### 10 · Because there is too much data

**Level 2 · noun phrase.** The approximate posterior, held by a few inducing points or states. [The chapter in pyrox](https://jejjohnson.github.io/pyrox/tutorials/#gp-ch10).

**Key equations**
- FITC: $\tilde{\mat{K}} = \mat{Q}_{XX} + \mathrm{diag}(\mat{K}_{XX} - \mat{Q}_{XX})$
- VFE (collapsed): $\mathcal{F} = \log \mathcal{N}(\vect{y}; \vect{0}, \mat{Q}_{XX} + \sigma_\varepsilon^2 \mat{I}) - \frac{1}{2\sigma_\varepsilon^2} \mathrm{tr}(\mat{K}_{XX} - \mat{Q}_{XX}) \le \log p(\vect{y})$
- SVGP on a batch of size $B$: $\hat{\mathcal{F}} = \frac{N}{B} \sum_{i \in \mathcal{B}} \mathbb{E}_{q(f_i)}[\log p(y_i \mid f_i)] - \mathrm{KL}(q(\vect{u}) \Vert p(\vect{u}))$
- Whitening: $\vect{u} = \mat{L}_{ZZ} \vect{w}$ with $\vect{w} \sim \mathcal{N}(\vect{0}, \mat{I})$ a priori
- Harmonic features: $u_j = {\langle f, \phi_j \rangle}_{\mathcal{H}}$ gives $\mathrm{cov}(u_j, f(\vect{x})) = \phi_j(\vect{x})$ and $\mathrm{cov}(u_i, u_j) = {\langle \phi_i, \phi_j \rangle}_{\mathcal{H}}$, diagonal for spherical harmonics
- Decoupled samples: $f \mid \vect{u} \stackrel{d}{=} f_0 + k(\cdot, \mat{Z}) \mat{K}_{ZZ}^{-1} (\vect{u} - f_0(\mat{Z}))$ with $\vect{u} \sim q$

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 10.1 | Same inducing points, two meanings: FITC and VFE | mixed | — | 5.4, 5.8 | exists, [the Amazon plume](https://jejjohnson.github.io/pyrox/gp-fitc-vfe/) and, shorter, [the same buoys](https://jejjohnson.github.io/pyrox/gp-approx-posterior/) | a changed model against a bound, what each does to the noise as inducing points are added |
| 10.2 | SVGP and mini-batches | verb | `SparseGPPrior` (model) | 5.5, 5.9, 5.19 | exists, [the wake of a hurricane](https://jejjohnson.github.io/pyrox/gp-svgp/) | an uncollapsed bound, $N/B$ scaling, collapsed against uncollapsed |
| 10.3 | Guide families and inter-domain features | noun phrase | `SparseGPPrior` (model) | 5.10, 5.14, 6.14 | exists, [a river in the sky](https://jejjohnson.github.io/pyrox/gp-guides/) | full-rank, mean-field, whitened, natural and decoupled guides; inducing variables as projections |
| 10.4 | SVGP as linear algebra | verb | `whitened_svgp_predict` (algorithm) | 5.6, 5.7 | exists, [the speed of a glacier](https://jejjohnson.github.io/pyrox/gp-whitened/) | whitening, the link to Bayesian linear regression, the bound as a few structured solves |
| 10.5 | Variational Fourier and spherical harmonics | noun | `SphericalHarmonicInducingFeatures` (structure) | 7.15, 7.18, 7.19 | exists, [the day the polar vortex broke](https://jejjohnson.github.io/pyrox/gp-harmonic-features/) | features that need no inducing locations, a nearly diagonal $\mat{K}_{ZZ}$, room at the ends of an interval, the same waves as a prior or as a summary, regional bases on the sphere |
| 10.6 | Sparse Markov GPs | noun phrase | `InducingStatesPrior` (model) | 8.12 | exists, [the silent buoy](https://jejjohnson.github.io/pyrox/gp-inducing-states/) | inducing states in time and inducing values, the spacing that a long record needs, when the plain filter is better |
| 10.7 | Decoupled samples: Matheron with inducing points | verb | `DecoupledPathwiseSampler` (model) | 9.3 | exists, [the warm layer under the Arctic ice](https://jejjohnson.github.io/pyrox/gp-decoupled/) | a prior draw by features and an update from the inducing points, where pure random features starve |

(tutorials-gp-pyrox-11)=
#### 11 · Because the likelihood isn't Gaussian

**Level 2 · noun phrase.** The approximate posterior again, needed here because of the likelihood. [The chapter in pyrox](https://jejjohnson.github.io/pyrox/tutorials/#gp-ch11).

**Key equations**
- A site: $p(y_n \mid f_n) \approx c_n \mathcal{N}(f_n; \tilde{y}_n, \tilde{v}_n)$, so the posterior is regression on $\tilde{\vect{y}}$ with noise $\mathrm{diag}(\tilde{\vect{v}})$
- Expectations: $\mathbb{E}_{\mathcal{N}(m, v)}[g(f)] \approx \sum_i w_i g(m + \sqrt{2v} \xi_i)$ by Gauss–Hermite
- Laplace sites at the mode: $\tilde{v}_n^{-1} = -\partial_f^2 \log p(y_n \mid \hat{f}_n)$ and $\tilde{y}_n = \hat{f}_n + \tilde{v}_n \partial_f \log p(y_n \mid \hat{f}_n)$
- EP: the cavity $q_{-n}(f_n) \propto q(f_n) / t_n(f_n)$, then match the moments of $q_{-n}(f_n) p(y_n \mid f_n)$
- Variational sites: $\tilde{\gvect{\lambda}}_n \leftarrow (1 - \rho) \tilde{\gvect{\lambda}}_n + \rho \nabla_{\gvect{\mu}_n} \mathbb{E}_{q}[\log p(y_n \mid f_n)]$, a natural-gradient step in the mean parameters $\gvect{\mu}_n$
- INLA: $\tilde{p}(\gvect{\theta} \mid \vect{y}) \propto p(\vect{y} \mid \hat{\vect{f}}, \gvect{\theta}) p(\hat{\vect{f}} \mid \gvect{\theta}) p(\gvect{\theta}) / q(\hat{\vect{f}} \mid \vect{y}, \gvect{\theta})$ with $q$ the Laplace approximation at its mode

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 11.1 | The zoo: classes, counts, limits, monotone, positive | noun | `DistLikelihood` (structure) | 6.1, 6.6, 3.14 | exists, [a red tide](https://jejjohnson.github.io/pyrox/gp-zoo/), P `latent_gp_classification` | Bernoulli, softmax, Poisson and Student-t; censored limits; events as counts on a grid; sign constraints on $f$ and its slope |
| 11.2 | Gaussian sites, and expectations under a Gaussian | noun phrase | `GaussianSites` (model) | 6.2–6.5, 10.1, 10.2 | exists, [a wind that has only a speed](https://jejjohnson.github.io/pyrox/gp-sites/) | pseudo-observations, Gauss–Hermite, sigma points and cubature, linearising by matching moments |
| 11.3 | From Newton to Laplace, and its relatives | adverb | `LaplaceInference` (strategy) | 6.7–6.11 | exists, [fulmars in January](https://jejjohnson.github.io/pyrox/gp-laplace/), and the older P `advanced_gp_laplace`, P `advanced_gp_gauss_newton`, P `advanced_gp_qn`, P `advanced_gp_pl` | the mode by damped Newton, then Gauss–Newton, quasi-Newton and posterior linearisation as cheaper curvatures |
| 11.4 | Expectation propagation | adverb | `ExpectationPropagation` (strategy) | 6.17, 6.18 | exists, [the smoke over New York](https://jejjohnson.github.io/pyrox/gp-ep/), and the older P `advanced_gp_ep` | cavity, tilted distribution, moment matching, damping and when it fails to settle |
| 11.5 | Variational inference | adverb | `cvi_update_sites` (algorithm) | 6.15, 6.16, 6.23 | exists, [will there be a cloud](https://jejjohnson.github.io/pyrox/gp-vi/), and the older gaussx `natural_gradient_vi` | the bound, natural gradients, conjugate-computation sites, what is underestimated |
| 11.6 | Sites in the fast forms: INLA and Markov GPs | adverb | `inla` (algorithm) | 6.22, 8.11, 8.29, 8.30 | exists, [lightning at the launch pads](https://jejjohnson.github.io/pyrox/gp-fast-sites/), and the older P `lgm_mcmc_inla`, P `ssm/markov_gp_nongauss`, P `ssm/ssm_nongauss` | sites with a sparse precision and a grid over $\gvect{\theta}$, sites inside a Kalman smoother, the step size, which evidence to trust, skewed error bars |

### Part III · One model, every unknown

*What else don't you know?*

Start with [one model, every unknown](https://jejjohnson.github.io/pyrox/gp-unknowns/): a map of the sea under the winter ice, from floats whose positions, settings and noise are all unknown.

(tutorials-gp-pyrox-12)=
#### 12 · The prior: m and k

**Level 2 · noun.** The mean and the kernel, now unknown. [The chapter in pyrox](https://jejjohnson.github.io/pyrox/tutorials/#gp-ch12).

**Key equations**
- Trend with unknown coefficients: $\vect{y} = \mat{B} \gvect{\beta} + \vect{f} + \gvect{\varepsilon}$ and $\hat{\gvect{\beta}} = (\mat{B}^\top \mat{A}^{-1} \mat{B})^{-1} \mat{B}^\top \mat{A}^{-1} \vect{y}$
- Physics plus a GP: $y = \mathcal{M}(\vect{x}; \gvect{\phi}) + \delta(\vect{x}) + \varepsilon$ with $\delta \sim \mathcal{GP}(0, k)$
- Deep kernel: $k_{\gvect{\theta}}(\vect{x}, \vect{x}') = k(g_{\gvect{\theta}}(\vect{x}), g_{\gvect{\theta}}(\vect{x}'))$ with $g_{\gvect{\theta}}$ a network

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 12.1 ★ ⚒ | Mean: trends, and physics plus a GP | noun | — | 3.8 | exists, [the layer that the sun warms](https://jejjohnson.github.io/pyrox/gp-mean/), and the first look, [a trend next to a GP](https://jejjohnson.github.io/pyrox/gp-unknowns-prior/) | constant and linear trends, universal kriging, settings next to a trend, model error as a GP, confounding, and what helps against it |
| 12.2 | Kernel: let a network find the inputs | noun | — | 2.6 | exists, [warm or cold, 400 m down?](https://jejjohnson.github.io/pyrox/gp-deep-kernel/) | learned features, a GP on the last layer, overfitting the evidence, limits on how far distances may be distorted |

(tutorials-gp-pyrox-13)=
#### 13 · The hyperparameters: θ

**Level 2 · noun.** The hyperparameters, now unknown. [The chapter in pyrox](https://jejjohnson.github.io/pyrox/tutorials/#gp-ch13).

**Key equations**
- Posterior: $p(\gvect{\theta} \mid \vect{y}) \propto p(\vect{y} \mid \gvect{\theta}) p(\gvect{\theta})$
- Marginal: $\vect{y} \mid \gvect{\theta} \sim \mathcal{N}(\vect{0}, \mat{K}_{\gvect{\theta}} + \sigma_\varepsilon^2 \mat{I})$; centred: $\vect{f} \mid \gvect{\theta} \sim \mathcal{N}(\vect{0}, \mat{K}_{\gvect{\theta}})$; non-centred: $\vect{f} = \mat{L}_{\gvect{\theta}} \vect{z}$ with $\vect{z} \sim \mathcal{N}(\vect{0}, \mat{I})$
- Precision: $\vect{f} \mid \gvect{\theta} \sim \mathcal{N}(\vect{0}, \gmat{\Lambda}_{\gvect{\theta}}^{-1})$ from a sparse factor of $\gmat{\Lambda}_{\gvect{\theta}}$
- Spectral: $\vect{f} = \mathcal{F}^{-1} (\sqrt{\vect{s}_{\gvect{\theta}}} \odot \mathcal{F} \vect{z})$, non-centred by construction
- State space: $\log p(\vect{y} \mid \gvect{\theta})$ from one filter pass, as a factor
- What a Matérn can identify on a fixed domain in up to three dimensions: $\sigma^2 / \ell^{2\nu}$, not $\sigma^2$ and $\ell$ separately
- Groups: $\gvect{\theta}_g \sim p(\gvect{\theta}_g \mid \gvect{\theta}_0)$ and $\vect{y}_g \sim p(\vect{y}_g \mid \gvect{\theta}_g)$

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 13.1 | Moment form: marginal, centred, non-centred | adverb | `GPPrior` (model) | 11.1, 11.3 | exists, [the same water, two thermometers](https://jejjohnson.github.io/pyrox/gp-three-ways/), and the regression masterclass (P `regression_masterclass_treeat`, P `regression_masterclass_pyrox_sample`, P `regression_masterclass_parameterized`) | sample sites, prior predictive draws, the evidence as a factor, funnels |
| 13.2 | Priors in the other three forms | adverb | `GMRFDistribution` (model) | — | exists, [how long the soil remembers the rain](https://jejjohnson.github.io/pyrox/gp-fast-priors/) | a sparse precision as a sample site, a field from white noise by FFT, the filter's likelihood as a factor |
| 13.3 | MAP and NUTS, and what the data can't identify | adverb | — | 3.9, 11.5 | exists, [one pass over the Mozambique Channel](https://jejjohnson.github.io/pyrox/gp-ridge/), and a first look at [the ridge](https://jejjohnson.github.io/pyrox/gp-unknowns-settings/) | one posterior from several forms and two engines, the ridge between $\sigma^2$ and $\ell$, priors that tame it |
| 13.4 | Ensembles of fits | adverb | `ensemble_map` (algorithm) | 12.1, 12.2 | exists, [the swings of Monterey Bay](https://jejjohnson.github.io/pyrox/gp-tops/), and the older P `ensemble_primitives_tutorial`, P `ensemble_runner_tutorial` | many starts at once, modes against spread, an ensemble as a mixture |
| 13.5 | Groups: hierarchical GPs | noun | — | 11.4 | exists, [a new wave buoy](https://jejjohnson.github.io/pyrox/gp-groups/) | shared and local hyperparameters, partial pooling, a new group with little data |

(tutorials-gp-pyrox-14)=
#### 14 · The data: x and y

**Level 2 · noun.** The inputs and the observations, now uncertain or missing. [The chapter in pyrox](https://jejjohnson.github.io/pyrox/tutorials/#gp-ch14).

**Key equations**
- Uncertain input: $\mathbb{E}[f_*] = \mathbb{E}_{\vect{x}_*}[m_*(\vect{x}_*)]$ and $\mathrm{Var}[f_*] = \mathbb{E}_{\vect{x}_*}[v_*(\vect{x}_*)] + \mathrm{Var}_{\vect{x}_*}[m_*(\vect{x}_*)]$
- Bayesian GP-LVM: $\log p(\mat{Y}) \ge \mathbb{E}_{q(\mat{X})}[\log p(\mat{Y} \mid \mat{X})] - \mathrm{KL}(q(\mat{X}) \Vert p(\mat{X}))$, itself bounded with inducing points
- Uneven noise: $y = f(\vect{x}) + e^{g(\vect{x})/2} \varepsilon$ with $\varepsilon \sim \mathcal{N}(0, 1)$ and $g \sim \mathcal{GP}(\mu_g, k_g)$
- Gaps that can be ignored: $p(\vect{y}_{\mathrm{obs}} \mid f)$ alone; gaps that cannot: $p(\vect{y}_{\mathrm{obs}}, \vect{r} \mid f)$ with $r_n \in \{0, 1\}$ saying whether $y_n$ was seen
- Below a limit $c$: $p(y_n < c \mid f_n) = \Phi((c - f_n)/\sigma_\varepsilon)$

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 14.1 | Predicting at uncertain inputs | verb | `uncertain_gp_predict` (algorithm) | 10.3–10.7 | exists, [a lost raft](https://jejjohnson.github.io/pyrox/gp-raft/), on `uncertain_gp_predict`, `uncertain_svgp_predict`; first look at uncertain training inputs, [lost floats](https://jejjohnson.github.io/pyrox/gp-unknowns-data/) | moment matching, sigma points and Monte Carlo, dense and sparse, errors growing over several steps ahead |
| 14.2 | GP-LVM: when no input is known | noun | `uncertain_bgplvm_predict` (algorithm) | 10.9, 10.12 | exists, [one number for a profile](https://jejjohnson.github.io/pyrox/gp-lvm/), on `uncertain_bgplvm_predict` | latent coordinates, point estimates against distributions, switching off spare dimensions |
| 14.3 | Uneven noise: a heteroscedastic GP | adjective | `HeteroscedasticGaussianLikelihood` (structure) | 3.6 | exists, [a year in the Arctic](https://jejjohnson.github.io/pyrox/gp-uneven/), on `HeteroscedasticGaussianLikelihood`; first look, [noise that varies](https://jejjohnson.github.io/pyrox/gp-unknowns-data/) | a second GP for the log-variance, telling signal from noise |
| 14.4 ★ | Gaps and limits: missing, censored, missing for a reason | noun | `MaskedLGSSM` (model) | 14.15 | exists, [colder than mercury](https://jejjohnson.github.io/pyrox/gp-gaps/), on `MaskedLGSSM`, `DistLikelihood`; first look, [a gap with a reason](https://jejjohnson.github.io/pyrox/gp-unknowns-data/) | what a gap does in each form, detection limits, gaps that depend on the value |

### Part IV · Many functions, one covariance

*What if there is more than one function?*

Start with [many functions, one covariance](https://jejjohnson.github.io/pyrox/gp-many/): sea level, current and temperature in the Kuroshio, from seven satellites and thirteen drifting buoys that help each other.

(tutorials-gp-pyrox-15)=
#### 15 · Vectors of GPs

**Level 2 · noun.** Several functions under one covariance. [The chapter in pyrox](https://jejjohnson.github.io/pyrox/tutorials/#gp-ch15).

**Key equations**
- One GP on a longer input: $\mathrm{cov}(f_p(\vect{x}), f_q(\vect{x}')) = k((p, \vect{x}), (q, \vect{x}'))$
- ICM: $\mat{K} = \mat{B} \otimes \mat{K}_{XX}$, and LMC: $\mat{K} = \sum_q \mat{B}_q \otimes \mat{K}_{XX}^{(q)}$
- Orthogonal mixing: $\vect{f} = \mat{H} \vect{g}$ with $\mat{H} = \mat{U} \mat{S}^{1/2}$ and orthonormal $\mat{U}$, which decouples the latent GPs
- Coarse to fine: $f_{\mathrm{fine}}(\vect{x}) = \rho f_{\mathrm{coarse}}(\vect{x}) + \delta(\vect{x})$
- Divergence-free in 2-D: $\vect{u} = (-\partial_y \psi, \partial_x \psi)$ with $\psi \sim \mathcal{GP}(0, k)$, and curl-free: $\vect{u} = \nabla \chi$

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 15.1 | Side by side: many GPs at once | adverb | — | 3.10 | exists, [green circles in Kansas](https://jejjohnson.github.io/pyrox/gp-batch/); first look, [each on its own](https://jejjohnson.github.io/pyrox/gp-many/) | batches with `vmap`, shared against separate hyperparameters |
| 15.2 | Mixed: ICM, LMC, coarse and fine simulators | noun | `LMCKernel` (structure) | 2.8, 2.9, 14.16 | exists, [a hurricane in two simulators](https://jejjohnson.github.io/pyrox/gp-mixed/), P `multioutput_gp`, on `LMCKernel`, `ICMKernel`, `OILMMKernel`; first look, [a shared map](https://jejjohnson.github.io/pyrox/gp-many-mixed/) | shared latent functions, orthogonal projections, autoregressive fidelity |
| 15.3 ★ | Tied by physics: curl-free, divergence-free | adjective | `CurlFree` (structure) | 2.15 | exists, [the wind between weather balloons](https://jejjohnson.github.io/pyrox/gp-winds/), on kernellib `CurlFree`, `DivergenceFree`, `Helmholtz`; first look, [the slope drives the current](https://jejjohnson.github.io/pyrox/gp-many-physics/) | potentials and streamfunctions, splitting a current into two parts, joint inference with height |

(tutorials-gp-pyrox-16)=
#### 16 · Stacked

**Level 2 · noun.** A function of a function, which is no longer Gaussian. [The chapter in pyrox](https://jejjohnson.github.io/pyrox/tutorials/#gp-ch16).

**Key equations**
- The stack: $f(\vect{x}) = f_L(f_{L-1}(\ldots f_1(\vect{x})))$ with $f_l \sim \mathcal{GP}(\mu_l, k_l)$
- Random samples between layers: $\mathcal{L} = \sum_n \mathbb{E}_{q(f_n^{L})}[\log p(y_n \mid f_n^{L})] - \sum_l \mathrm{KL}(q(\vect{u}_l) \Vert p(\vect{u}_l))$, with $f_n^{L}$ sampled through the layers
- Sigma points between layers: $p(y \mid \vect{x}) = \sum_s w_s \mathcal{N}(y; \mu(\gvect{\xi}_s), \sigma^2(\gvect{\xi}_s) + \sigma_\varepsilon^2)$ with $\gvect{\xi}_s$ the quadrature points of the layer below
- A layer by random features: $f_l(\vect{h}) = \mat{W}_l \phi_l(\vect{h})$ with Gaussian weights $\mat{W}_l$

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 16.1 ★ | The layers: inducing points or random features | noun | `DeepGP` (model) | 5.21 | exists, [the edge of the sea ice](https://jejjohnson.github.io/pyrox/gp-layers/), and P `deep_random_fourier_features` with `DeepVSSGP` | one layer written two ways, linear means that keep a deep prior from collapsing, weights as a Bayesian network |
| 16.2 ★ | Between layers: random samples or sigma points | verb | `deep_sigma_point_objective` (primitive) | — | exists, [the next hour of sunshine](https://jejjohnson.github.io/pyrox/gp-between/); first look, [a curve of the height](https://jejjohnson.github.io/pyrox/gp-many-stacked/) | a sampled bound against a finite mixture trained by maximum likelihood, calibration of the two |

### Part V · Put it to work

*Can you trust it, and what will you do with it?*

(tutorials-gp-pyrox-17)=
#### 17 · Check

**Level 2 · verb.** Check the predictions against data the model has not seen. [The chapter in pyrox](https://jejjohnson.github.io/pyrox/tutorials/#gp-ch17).

**Key equations**
- Leave-one-out: $\mu_{-i} = y_i - [\mat{A}^{-1} \vect{y}]_i / [\mat{A}^{-1}]_{ii}$ and $\sigma_{-i}^2 = 1 / [\mat{A}^{-1}]_{ii}$, for $y_i$ given the rest
- CRPS: $\int (F(z) - \mathbf{1}\{y \le z\})^2 \mathrm{d}z$, and for a Gaussian $\sigma [z (2\Phi(z) - 1) + 2\varphi(z) - \pi^{-1/2}]$ with $z = (y - \mu)/\sigma$
- Coverage at level $1 - a$: $\frac{1}{M} \sum_m \mathbf{1}\{y_m \in [\mu_m \pm z_{1 - a/2} \sigma_m]\}$

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 17.1 | Evidence, leave-one-out, and why they disagree | verb | `solve` (primitive) | 3.4, 3.5, 3.12, 3.13 | exists, [a clock in the Greenland ice](https://jejjohnson.github.io/pyrox/gp-evidence/), on `leave_one_out_cv`; gaussx `love_crossval` | prior against posterior prediction, comparing kernels, misspecified models |
| 17.2 | Scores: CRPS, coverage, rank histograms | verb | — | 15.1–15.4 | exists, [forecasts of El Niño](https://jejjohnson.github.io/pyrox/gp-scores/), on diagnostix | calibration and sharpness, blocked hold-outs, the integral transform |

(tutorials-gp-pyrox-18)=
#### 18 · Decide

**Level 2 · verb.** Decide where to look next. [The chapter in pyrox](https://jejjohnson.github.io/pyrox/tutorials/#gp-ch18).

**Key equations**
- Expected improvement when minimising: $\mathrm{EI}(\vect{x}) = (f^\star - m_*) \Phi(z) + \sqrt{v_*} \varphi(z)$ with $z = (f^\star - m_*)/\sqrt{v_*}$ and $f^\star$ the best value so far
- Information in a set of sensors $S$: $I(f; \vect{y}_S) = \frac{1}{2} \log |\mat{I} + \sigma_\varepsilon^{-2} \mat{K}_{SS}|$
- Greedy placement: $s_{j+1} = \arg\max_s v_*(s \mid S_j)$ for equal noise, and $I(f; \vect{y}_{S_J}) \ge (1 - 1/e) \max_{|S| = J} I(f; \vect{y}_S)$

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 18.1 | Bayesian optimisation and emulators | verb | — | 14.9, 14.12, 14.18–14.20 | exists, [the source of a tsunami](https://jejjohnson.github.io/pyrox/gp-bayes-opt/) | acquisition functions, Thompson samples from pathwise draws, a simulator's surrogate |
| 18.2 | Sensor placement: where to measure next | verb | — | 14.23 | exists, [thermometers on a reef](https://jejjohnson.github.io/pyrox/gp-sensors/) | mutual information, greedy design and its guarantee, design for the quantity you care about |

(tutorials-gp-pyrox-19)=
#### 19 · Ocean

**Level 1 · sentence.** The whole method, on sea-surface height. [The chapter in pyrox](https://jejjohnson.github.io/pyrox/tutorials/#gp-ch19).

**Key equations**
- Along-track data: $\vect{y} = \mat{H}(\gvect{\eta} + \gvect{\mu}_{\mathrm{MSS}}) + \gvect{\varepsilon}$ with $\mat{H}$ interpolating from the mesh to the track
- Geostrophic current: $u = -\frac{g}{f_0} \partial_y \eta$ and $v = \frac{g}{f_0} \partial_x \eta$, a linear observation as in [3.2](#tutorials-gp-pyrox-3)

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 19.1 ★ | A sea-surface-height map from satellite tracks | sentence | `SPDE` (structure) | 14.8 | new, on `SPDE` | mesh prior, mean surface, currents with uncertainty, blocked validation on a withheld track |

(tutorials-gp-pyrox-20)=
#### 20 · Extremes

**Level 1 · sentence.** The whole method, on extremes. [The chapter in pyrox](https://jejjohnson.github.io/pyrox/tutorials/#gp-ch20).

**Key equations**
- Likelihood: $y_{s,t} \sim \mathrm{GEV}(\mu_s + \beta_s t, \sigma_s, \xi_s)$ with $\mu_s$, $\log \sigma_s$ and $\xi_s$ from GPs in space
- Return level: $z_T = \mu + \frac{\sigma}{\xi} [(-\log(1 - \frac{1}{T}))^{-\xi} - 1]$ for $\xi \ne 0$

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 20.1 ★ | Return levels in space and time | sentence | — | 14.1, 14.3, 14.5, 14.6 | new, in pyrox-xtreme | a spatial GEV, station groups, a trend, marginal return levels |

(tutorials-gp-pyrox-21)=
#### 21 · Methane: one chain, three questions

**Level 1 · sentence.** The whole method three times, each answer feeding the next. [The chapter in pyrox](https://jejjohnson.github.io/pyrox/tutorials/#gp-ch21).

**Key equations**
- Retrieval: $\vect{y} = \vect{b} + \mat{J} \vect{x} + \gvect{\varepsilon}$, with a GP prior on the enhancement $\vect{x}$ and another on the background $\vect{b}$
- Emission: $q(t) = e^{f(t)}$ with $f$ a Markov GP, and $\vect{x}_k \approx q(t_k) \vect{h}(\vect{w}_k) + \gvect{\varepsilon}_k$ with $\vect{h}$ the plume of a unit source in wind $\vect{w}_k$
- Persistency: events at rate $\lambda(t) = e^{g(t)}$, and $P(\text{seen at } t_k) = P(\text{on at } t_k) P(\text{detected} \mid q(t_k))$
- The next one: $P(\text{an event in } [t, t + h]) = 1 - \mathbb{E}[\exp(-\int_t^{t+h} \lambda(s) \mathrm{d}s)]$

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 21.1 ★ | Retrieval: how much gas is in each pixel? | sentence | — | — | new, in plumax | a linear retrieval with spatial priors, a spectral solve over the image, gas against surface |
| 21.2 ★ | Emission: how fast is the source leaking? | sentence | — | — | new, in plumax | a positive rate in time, wind as an uncertain input, several sources |
| 21.3 ★ ⚒ | Persistency: is it on, and when will it be on again? | sentence | `OnOffRateSource` (model) | 14.14 | new, in plumax, on `OnOffRateSource` | on–off behaviour, a Cox process, overpasses that could not have seen it |

(tutorials-gp-kernellib)=
## kernellib: Kernel tutorials (75 notebooks)

These are kernellib's own chapters and notebooks, with kernellib's numbers, so 1.1 is the same notebook here and there.
[kernellib's page](https://jejjohnson.github.io/kernellib/tutorials/) is the source: it also gives each chapter's objectives and equations, and lists what has to be built first.
⚒ marks a notebook that needs code we don't have yet.

:::{dropdown} The contents as a tree
```text
L1    sentence                Kernels (75)
                              ├── I · What is a kernel? (15)
L1    sentence                │   ├── 1  One kernel, four readings
L2  ✓ noun         structure  │   │   ├── 1.1  One kernel, read four ways: similarity, features, covariance, penalty
L2  ✓ verb         model      │   │   └── 1.2  One matrix, four verbs: average, solve, decompose, differentiate
L2    noun                    │   ├── 2  Build one
L3  ✓ noun         structure  │   │   ├── 2.1  Base kernels: smoothness, length, variance
L3  ✓ verb         structure  │   │   ├── 2.2  Work on the function: add, multiply, scale, mix
L3  ✓ verb         structure  │   │   ├── 2.3  Work on the input: scale, ARD, tilt, coordinates, warp
L3  ✓ verb         structure  │   │   ├── 2.4  Work on the basis: any features, and the full kernel they equal
L3  ✓ verb         structure  │   │   ├── 2.5  Work on the spectrum: pick the frequencies, get the kernel
L3  ✓ verb         structure  │   │   └── 2.6  Work on the output: many outputs, one kernel
L2    adjective               │   ├── 3  Before you use it
L3  ✓ adjective    structure  │   │   ├── 3.1  Is it valid? Rules, traps, and writing your own
L3  ✓ adjective               │   │   ├── 3.2  How much does it hold? Eigenvalues and effective rank
L3  ✓ adjective    primitive  │   │   └── 3.3  How far does it reach? Choosing a lengthscale without a likelihood
L2    noun                    │   └── 3b  Distances
L3  ✓ noun         structure  │       ├── 3b.1  Differences and distances: what the direction is worth
L3  ✓ noun         primitive  │       ├── 3b.2  Which distance? Straight, scaled, round the globe, round the coast
L3  ✓ noun         primitive  │       ├── 3b.3  From distance to kernel and back
L3  ✓ adverb       primitive  │       └── 3b.4  Computing them well: rounding, batches, neighbours, slopes
                              ├── II · Kernelise a model (22): what if a straight line isn't enough?
L2    verb                    │   ├── 4  The recipe
L3  ✓ adverb       model      │   │   ├── 4.1  Two spaces, one answer: a weight per feature, or a weight per sample
L3  ✓ adverb       structure  │   │   └── 4.2  Two ways to kernelise anything: swap the inputs, or the dot product
L2    verb                    │   ├── 5  Predict
L3  ✓ noun phrase  model      │   │   ├── 5.1  Linear regression → kernel ridge
L3  ✓ noun phrase  model      │   │   ├── 5.2  Bayesian linear regression → Gaussian process
L3  ✓ noun phrase             │   │   ├── 5.3  Linear classifier → kernel classifier  ⚒
L3  ✓ noun phrase             │   │   ├── 5.4  Local average → kernel smoothing
L3  ✓ noun phrase             │   │   ├── 5.5  Kernel smoothing → attention
L3  ✓ noun         structure  │   │   └── 5.6  One output → many: when does sharing help?
L2    verb                    │   ├── 6  Find the structure
L3  ✓ noun phrase  model      │   │   ├── 6.1  PCA → kernel PCA, and the way back
L3  ✓ noun phrase             │   │   ├── 6.2  CCA → kernel CCA: what do two fields share?  ⚒
L3  ✓ noun phrase  model      │   │   └── 6.3  Manifold learning: kernel PCA with a kernel built from neighbours
L2    verb                    │   ├── 7  Groups and anomalies
L3  ✓ verb                    │   │   ├── 7.1  k-means → kernel k-means and spectral clustering  ⚒
L3  ✓ verb                    │   │   ├── 7.2  A boundary → anomaly detection: what looks unusual?  ⚒
L3  ✓ verb         model      │   │   └── 7.3  A difference → anomalous change detection: which change is unusual?
L2    verb                    │   ├── 8  Dependence: measure it, remove it, seek it
L3  ✓ verb         primitive  │   │   ├── 8.1  Correlation → HSIC: are two variables related?
L3  ✓ verb         model      │   │   ├── 8.2  Remove it from a regression: one more term in the solve
L3  ✓ verb         model      │   │   ├── 8.3  Remove it from a representation, or seek it: steered kernel PCA
L3  ✓ verb         primitive  │   │   └── 8.4  Remove it from any model: the penalty inside a training loop
L2    verb                    │   └── 9  Don't know the kernel? Learn it
L3  ✓ noun         model      │       ├── 9.1  Don't know the lengths? Learn them: gradients through a fit
L3  ✓ noun         structure  │       ├── 9.2  Don't know the frequencies? Learn them: spectral mixtures
L3  ✓ noun         structure  │       ├── 9.3  Don't know the inputs? Learn them: a network inside the kernel
L3  ✓ noun         structure  │       └── 9.4  Is a network already a kernel? Arc-cosine and the NTK  ⚒
                              ├── III · Compare and explain (8): what does the data say?
L2    verb                    │   ├── 10 Average
L3  ○ verb         model      │   │   ├── 10.1 Where is the data? Density and bandwidth
L3  ✓ verb         primitive  │   │   ├── 10.2 Are two samples the same? MMD and energy distance
L3  ○ noun         primitive  │   │   ├── 10.3 When each data point is a whole distribution  ⚒
L3  ○ verb         primitive  │   │   ├── 10.4 Can you trust the p-value? Permutations, power, sample size
L3  ✓ verb         primitive  │   │   └── 10.5 How alike are two models? CKA and Taylor diagrams
L2    verb                    │   └── 11 Differentiate
L3  ✓ noun         structure  │       ├── 11.1 The kernel: learning from values and slopes
L3  ◐ noun         primitive  │       ├── 11.2 The fit: gradients, curvature, which input matters
L3  ◐ noun         primitive  │       └── 11.3 The statistic: which points drive it, and moving them
                              ├── IV · Kernels for the Earth (13): where does your data live?
L2    noun                    │   ├── 12 Space and time
L3  ✓ verb         primitive  │   │   ├── 12.1 Variograms: how fast do neighbours stop agreeing?
L3  ○ adjective    structure  │   │   ├── 12.2 When the scale changes from place to place: ℓ(x)
L3  ◐ adjective    structure  │   │   ├── 12.3 Space and time together: non-separable, moving fields
L3  ○ noun                    │   │   ├── 12.4 Thin plates: kernels that need a trend  ⚒
L3  ○ verb         primitive  │   │   └── 12.5 Too few samples: tapering away agreement by chance
L2    noun                    │   ├── 13 On the sphere
L3  ✓ noun         structure  │   │   ├── 13.1 Distance on a globe, and the trap in it
L3  ◐ noun         structure  │   │   └── 13.2 Kernels by their spectrum: harmonics, heat, Matérn, regions
L2    noun                    │   ├── 14 Networks and surfaces
L3  ✓ noun         setup      │   │   ├── 14.1 Who is my neighbour? Building the graph
L3  ✓ noun         setup      │   │   ├── 14.2 One Laplacian, many kernels: heat, Matérn, random walk
L3  ✓ verb         setup      │   │   ├── 14.3 A few labels, a whole map: spreading labels over a graph
L3  ◐ noun         structure  │   │   ├── 14.4 Coastlines and surfaces: kernels on a mesh
L3  ○ noun         structure  │   │   └── 14.5 Rivers: upstream, downstream
L2    adjective               │   └── 15 Currents and winds
L3  ○ adjective    structure  │       └── 15.1 Curl-free, divergence-free, and splitting a flow in two  ⚒
                              ├── V · Too much data (13): what do you give up when the matrix won't fit?
L2    adverb                  │   ├── 16 Nothing: same kernel, never stored
L3  ✓ adverb       structure  │   │   ├── 16.1 Products in batches, at two precisions
L3  ○ adverb                  │   │   └── 16.2 Far away, in bulk: fast multipole  ⚒
L2    noun                    │   ├── 17 The kernel: a simpler one
L3  ◐ adjective    structure  │   │   ├── 17.1 Put in zeros: tapers and compact support
L3  ○ noun         model      │   │   ├── 17.2 Cut it into patches: split, solve, blend
L3  ◐ noun         structure  │   │   ├── 17.3 Few features: random, orthogonal, fixed
L3  ◐ noun         structure  │   │   ├── 17.4 Features beyond flat space: spheres, graphs, meshes, flows
L3  ✓ noun         setup      │   │   ├── 17.5 Few points: Nyström and choosing landmarks
L3  ○ noun         structure  │   │   └── 17.6 What did it miss? Low rank plus neighbours
L2    adverb                  │   └── 18 The exact solution: one solve, or many steps
L3  ○ adverb       model      │       ├── 18.1 One solve: Cholesky, and every ridge from one decomposition
L3  ✓ adverb       model      │       ├── 18.2 A few clever steps: conjugate gradients, preconditioners, Falkon
L3  ○ adverb                  │       ├── 18.3 Many simple steps: gradient descent, where stopping early is a ridge
L3  ◐ adverb       model      │       ├── 18.4 Small batches: SGD, EigenPro and dual descent  ⚒
L3  ◐ adverb       model      │       └── 18.5 The other verbs at scale: averages and eigenvectors
                              └── VI · Put it to work (4)
L1  ○ sentence     primitive      ├── 19 Climate:    19.1 Which models agree with the record, and did it shift?
L1  ✓ sentence     model          ├── 20 Land:       20.1 A land-cover map from a handful of labels
L1  ◐ sentence     structure      ├── 21 Atmosphere: 21.1 A global map from 100,000 satellite soundings
L1  ◐ sentence     model          └── 22 Society:    22.1 Who gets the loan? A fair model on census data
```
:::

### Part I · What is a kernel?

*What are you choosing when you choose one?*

(tutorials-gp-kernellib-1)=
#### 1 · One kernel, four readings

**Level 1 · sentence.** A few numbers and one kernel matrix, from data to answer. [The chapter in kernellib](https://jejjohnson.github.io/kernellib/tutorials/#kern-ch1).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 1.1 | One kernel, read four ways: similarity, features, covariance, penalty | noun | `RBF` (structure) | one prediction computed four ways, agreement to rounding error, what each reading makes obvious | exists, [across the Gulf Stream](https://jejjohnson.github.io/kernellib/kern-readings/) |
| 1.2 | One matrix, four verbs: average, solve, decompose, differentiate | verb | `KRR` (model) | one kernel matrix and four short methods, the map of the series | exists, [water bottles off California](https://jejjohnson.github.io/kernellib/kern-verbs/) |

(tutorials-gp-kernellib-2)=
#### 2 · Build one

**Level 2 · noun.** The kernel, and the ways to build a new one from a few base kernels. [The chapter in kernellib](https://jejjohnson.github.io/kernellib/tutorials/#kern-ch2).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 2.1 | Base kernels: smoothness, length, variance | noun | `Matern` (structure) | RBF, Matérn, rational quadratic, periodic, linear and polynomial, read from their curves, draws and fits | exists, [ten years off Nice](https://jejjohnson.github.io/kernellib/kern-base/) |
| 2.2 | Work on the function: add, multiply, scale, mix | verb | `Sum` (structure) | sums for "and", products for "while", an amplitude $a(\vect{x})$; why the result stays valid | exists, [a season with weather](https://jejjohnson.github.io/kernellib/kern-combine/) |
| 2.3 | Work on the input: scale, ARD, tilt, coordinates, warp | verb | `Warped` (structure) | choosing columns, a Cholesky tilt, cyclic time, longitude and latitude in 3-D, log axes; what each map keeps or breaks | exists, [the warm layer of the sea](https://jejjohnson.github.io/kernellib/kern-input/) |
| 2.4 | Work on the basis: any features, and the full kernel they equal | verb | `FeatureKernel` (structure) | features plus weights, finite rank, cosines that sum to the periodic kernel, sines on a box; projecting a kernel onto any basis, which representations are one-to-one | exists, [two thermometers and three patterns](https://jejjohnson.github.io/kernellib/kern-basis/) |
| 2.5 | Work on the spectrum: pick the frequencies, get the kernel | verb | `RandomFourierFeatures` (structure) | one spike, a few spikes, one bump, bumps anywhere, heavy tails; random draws from a spectrum; weights on pairs of frequencies | exists, [a day and a half without the buoy](https://jejjohnson.github.io/kernellib/kern-spectrum/) |
| 2.6 | Work on the output: many outputs, one kernel | verb | `Product` (structure) | the output's number as an input, shared patterns, coarse and fine versions | exists, [salt from heat in the deep sea](https://jejjohnson.github.io/kernellib/kern-output/) |

(tutorials-gp-kernellib-3)=
#### 3 · Before you use it

**Level 2 · adjective.** Valid, low-rank, far-reaching: what a kernel is like before you use it. [The chapter in kernellib](https://jejjohnson.github.io/kernellib/tutorials/#kern-ch3).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 3.1 | Is it valid? Rules, traps, and writing your own | adjective | `AbstractPointwiseKernel` (structure) | a negative eigenvalue as a counterexample; traps: an RBF of great-circle distance, `Tanh`, a cosine of distance in 2-D; the three base classes | exists, [a bell that breaks a world map](https://jejjohnson.github.io/kernellib/kern-valid/) |
| 3.2 | How much does it hold? Eigenvalues and effective rank | adjective | — | smoothness sets how fast eigenvalues fall, more data against more patterns, what can be compressed | exists, [one map from 260 or 909 patterns](https://jejjohnson.github.io/kernellib/kern-rank/) |
| 3.3 | How far does it reach? Choosing a lengthscale without a likelihood | adjective | `estimate_lengthscale` (primitive) | median and other rules of thumb, a length per column, a grid scored by alignment, when the rules fail | exists, [one length for the whole sea](https://jejjohnson.github.io/kernellib/kern-reach/) |

(tutorials-gp-kernellib-3b)=
#### 3b · Distances

**Level 2 · noun.** The distance that goes into the kernel. [The chapter in kernellib](https://jejjohnson.github.io/kernellib/tutorials/#kern-ch3b).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 3b.1 | Differences and distances: what the direction is worth | noun | `LinearTransform` (structure) | a table of arrows against a table of numbers, a pattern that moves, a tilt, columns that go round | exists, [cold waves between seven buoys](https://jejjohnson.github.io/kernellib/kern-difference/) |
| 3b.2 | Which distance? Straight, scaled, round the globe, round the coast | noun | `great_circle_distance` (primitive) | the two sides of Panama, degrees against kilometres, the shortest way by sea, which one predicts best | exists, [the sea on both sides of Panama](https://jejjohnson.github.io/kernellib/kern-panama/) |
| 3b.3 | From distance to kernel and back | noun | `empirical_variogram` (primitive) | which distances give a valid kernel, the distance inside a kernel, a map drawn from distances | exists, [the distance hidden in the sea](https://jejjohnson.github.io/kernellib/kern-hidden/) |
| 3b.4 | Computing them well: rounding, batches, neighbours, slopes | adverb | `nearest_neighbors` (primitive) | memory for all pairs, the expanded square and its rounding, batches, a tree, the slope at zero | exists, [six satellites over the Atlantic](https://jejjohnson.github.io/kernellib/kern-crowd/) |

### Part II · Kernelise a model

*What if a straight line isn't enough?*

(tutorials-gp-kernellib-4)=
#### 4 · The recipe

**Level 2 · verb.** Kernelise a linear model by writing it with similarities alone. [The chapter in kernellib](https://jejjohnson.github.io/kernellib/tutorials/#kern-ch4).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 4.1 | Two spaces, one answer: a weight per feature, or a weight per sample | adverb | `KRR` (model) | primal and dual ridge, the bridge between them, timing both as $N$ and $D$ change, reading $\gvect{\alpha}$ | exists, [rain in Florida, and the sea in November](https://jejjohnson.github.io/kernellib/kern-spaces/) |
| 4.2 | Two ways to kernelise anything: swap the inputs, or the dot product | adverb | `FeatureKernel` (structure) | the kernel trick and its representer theorem, explicit features, one algorithm done both ways, what resists | exists, [the temperature of the sea, seen from space](https://jejjohnson.github.io/kernellib/kern-routes/) |

(tutorials-gp-kernellib-5)=
#### 5 · Predict

**Level 2 · verb.** Predict, as a weighted sum of the training targets. [The chapter in kernellib](https://jejjohnson.github.io/kernellib/tutorials/#kern-ch5).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 5.1 | Linear regression → kernel ridge | noun phrase | `KRR` (model) | the dual solve, lengthscale against ridge, leave-one-out error from one solve, extrapolation falling back to the mean | exists, [two dials on a thousand pixels](https://jejjohnson.github.io/kernellib/kern-dials/) |
| 5.2 | Bayesian linear regression → Gaussian process | noun phrase | `KRR` (model) | one mean under two names, error bars, the evidence, where to go next | exists, [error bars for a satellite](https://jejjohnson.github.io/kernellib/kern-bars/) |
| 5.3 ⚒ | Linear classifier → kernel classifier | noun phrase | — | least squares on labels, the squared hinge, support vectors, one class against the rest | exists, [sea, low cloud or high cloud](https://jejjohnson.github.io/kernellib/kern-sky/); the estimator is still to be built ([kernellib#275](https://github.com/jejjohnson/kernellib/issues/275)) |
| 5.4 | Local average → kernel smoothing | noun phrase | — | averaging against solving, edges and clusters, the bandwidth, a local line in place of a local average | exists, [a map from the buoys of one hour](https://jejjohnson.github.io/kernellib/kern-smooth/) |
| 5.5 | Kernel smoothing → attention | noun phrase | — | softmax as a normalised kernel, learned queries and keys, several heads as several lengthscales, why the kernel need not be valid, efficient attention as an approximate kernel | exists, [slow waves in the Pacific](https://jejjohnson.github.io/kernellib/kern-attention/), and a guide, [kernels to attention](https://jejjohnson.github.io/kernellib/kernels-to-attention/) |
| 5.6 | One output → many: when does sharing help? | noun | `Product` (structure) | separate against shared fits, the same places against different places, noise that differs between outputs | exists, [expensive nitrate off California](https://jejjohnson.github.io/kernellib/kern-share/) |

(tutorials-gp-kernellib-6)=
#### 6 · Find the structure

**Level 2 · verb.** Decompose the matrix, and read the structure off its leading eigenvectors. [The chapter in kernellib](https://jejjohnson.github.io/kernellib/tutorials/#kern-ch6).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 6.1 | PCA → kernel PCA, and the way back | noun phrase | `KernelPCA` (model) | centring, components, new samples, pre-images and denoising, choosing the number of components | exists, [a warm layer that moves](https://jejjohnson.github.io/kernellib/kern-bend/) |
| 6.2 ⚒ | CCA → kernel CCA: what do two fields share? | noun phrase | — | shared modes of two data sets, why perfect correlation is a warning, the penalty, linear CCA as the special case | exists, [the sea and the rain over the Pacific](https://jejjohnson.github.io/kernellib/kern-pair/) |
| 6.3 | Manifold learning: kernel PCA with a kernel built from neighbours | noun phrase | `LaplacianEigenmaps` (model) | a neighbour graph, eigenmaps, locality-preserving projections for new samples, the graph as a kernel | exists, [sea level maps without dates](https://jejjohnson.github.io/kernellib/kern-order/) |

(tutorials-gp-kernellib-7)=
#### 7 · Groups and anomalies

**Level 2 · verb.** Group samples, and flag the ones that fit no group. [The chapter in kernellib](https://jejjohnson.github.io/kernellib/tutorials/#kern-ch7).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 7.1 ⚒ | k-means → kernel k-means and spectral clustering | verb | — | distances to a mean that is never formed, restarts, the relaxation, choosing the number of groups | exists, [water samples from three seas](https://jejjohnson.github.io/kernellib/kern-groups/); the estimators are still to be built ([manipy#45](https://github.com/jejjohnson/manipy/issues/45) for spectral clustering) |
| 7.2 ⚒ | A boundary → anomaly detection: what looks unusual? | verb | — | a one-class boundary from normal samples only, the share allowed outside, boundary against density | exists, [salinities from broken sensors](https://jejjohnson.github.io/kernellib/kern-salt/); the estimator is still to be built |
| 7.3 | A difference → anomalous change detection: which change is unusual? | verb | `KRR` (model) | change everywhere against change in one place, ordinary values in an unusual pair, scoring the pair against predicting one image from the other, planted changes as the truth, real pairs against shuffled ones | exists, [new lava on La Palma](https://jejjohnson.github.io/kernellib/kern-change/) |

(tutorials-gp-kernellib-8)=
#### 8 · Dependence: measure it, remove it, seek it

**Level 2 · verb.** Measure dependence, then remove it or seek it. [The chapter in kernellib](https://jejjohnson.github.io/kernellib/tutorials/#kern-ch8).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 8.1 | Correlation → HSIC: are two variables related? | verb | `hsic` (primitive) | dependence without correlation, centring, which kernel sees what, distance correlation as a special case | exists, [the edge of the track](https://jejjohnson.github.io/kernellib/kern-link/) |
| 8.2 | Remove it from a regression: one more term in the solve | verb | `KRR` (model) | the curve of accuracy against dependence, choosing $\mu$ on held-out data, averages made equal and spreads left alone | exists, [forget the angle](https://jejjohnson.github.io/kernellib/kern-forget/) |
| 8.3 | Remove it from a representation, or seek it: steered kernel PCA | verb | `KernelPCA` (model) | one eigenproblem and the sign of one number, supervised maps, what a classifier can still recover | exists, [steer the components](https://jejjohnson.github.io/kernellib/kern-steer/) |
| 8.4 | Remove it from any model: the penalty inside a training loop | verb | `cka` (primitive) | HSIC against CKA as a penalty, the two losses competing, batches and their bias | exists, [a network that must not know](https://jejjohnson.github.io/kernellib/kern-train/) |

(tutorials-gp-kernellib-9)=
#### 9 · Don't know the kernel? Learn it

**Level 2 · verb.** Learn the kernel from data, one unknown at a time. [The chapter in kernellib](https://jejjohnson.github.io/kernellib/tutorials/#kern-ch9).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 9.1 | Don't know the lengths? Learn them: gradients through a fit | noun | `KRR` (model) | a held-out error as a function of the dials, gradients through the solve, one length per input, many starts at once, rules of thumb as the first guess | exists, [how far the equator reaches](https://jejjohnson.github.io/kernellib/kern-lengths/) |
| 9.2 | Don't know the frequencies? Learn them: spectral mixtures | noun | `Cosine` (structure) | starting values from a periodogram, weights over several kernels as the warm-up, extrapolating a cycle, many local optima | exists, [the tide without the moon](https://jejjohnson.github.io/kernellib/kern-tides/) |
| 9.3 | Don't know the inputs? Learn them: a network inside the kernel | noun | `Warped` (structure) | learned features, held-out error against training error, how far distances get distorted | exists, [the depth of a reef](https://jejjohnson.github.io/kernellib/kern-reef/) |
| 9.4 ⚒ | Is a network already a kernel? Arc-cosine and the NTK | noun | `FeatureKernel` (structure) | random ReLU features and their limit, gradients as features, the kernel's drift during training against width | exists, [the kernel inside a network](https://jejjohnson.github.io/kernellib/kern-wide/); the closed forms are written out on the page and still to be built |

### Part III · Compare and explain

*What does the data say?*

(tutorials-gp-kernellib-10)=
#### 10 · Average

**Level 2 · verb.** Average the kernel, to compare one sample with another. [The chapter in kernellib](https://jejjohnson.github.io/kernellib/tutorials/#kern-ch10).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 10.1 | Where is the data? Density and bandwidth | verb | `KernelDensity` (model) | a bump on every sample, too wide against too narrow, choosing the bandwidth, why high dimensions hurt | new, on `KernelDensity` |
| 10.2 | Are two samples the same? MMD and energy distance | verb | `mmd_squared` (primitive) | within against between, what a kernel can and can't see, the energy distance, before against after as change detection | exists, similarity measures, kernel approximations |
| 10.3 ⚒ | When each data point is a whole distribution | noun | `mmd_squared` (primitive) | histograms, ensembles and pixels in a footprint as inputs, regression on distributions, a Wasserstein trap | new, on `mmd_squared` |
| 10.4 | Can you trust the p-value? Permutations, power, sample size | verb | `permutation_test` (primitive) | two samples and two variables, false alarms at the right rate, power against sample size and bandwidth, samples that are not independent | new, on `permutation_test` ([kernellib#86](https://github.com/jejjohnson/kernellib/issues/86)) |
| 10.5 | How alike are two models? CKA and Taylor diagrams | verb | `cka` (primitive) | comparing layers of a network, invariances, bias in small samples, a score added up over batches, a Taylor diagram with kernels | exists, representation similarity, similarity measures |

(tutorials-gp-kernellib-11)=
#### 11 · Differentiate

**Level 2 · verb.** Differentiate a kernel result, to explain it. [The chapter in kernellib](https://jejjohnson.github.io/kernellib/tutorials/#kern-ch11).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 11.1 | The kernel: learning from values and slopes | noun | `DerivativeIndexed` (structure) | a joint kernel for a function and its derivatives, how many slopes replace how many values | exists, kernels and JAX |
| 11.2 | The fit: gradients, curvature, which input matters | noun | `gradient` (primitive) | gradient, Hessian and Laplacian of a fit, sensitivity per input and per sample, sensitivities on correlated inputs | exists in part, kernels and JAX + new, on `gradient`, `hessian`, `sensitivity` |
| 11.3 | The statistic: which points drive it, and moving them | noun | `point_sensitivity` (primitive) | gradients of HSIC, moving samples towards or away from dependence, climbing a density | exists in part, kernels and JAX + new, on `point_sensitivity`, `KernelDensity` |

### Part IV · Kernels for the Earth

*Where does your data live?*

(tutorials-gp-kernellib-12)=
#### 12 · Space and time

**Level 2 · noun.** The kernel over space and time. [The chapter in kernellib](https://jejjohnson.github.io/kernellib/tutorials/#kern-ch12).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 12.1 | Variograms: how fast do neighbours stop agreeing? | verb | `empirical_variogram` (primitive) | binning pairs, nugget, sill and range, the classic models, direction and the ellipse, from a variogram to a map (kriging) | exists, kernels on the Earth |
| 12.2 | When the scale changes from place to place: $\ell(x)$ | adjective | `Gibbs` (structure) | a length that depends on the input, a local ellipse, why the square root in front is needed | moves here, on `Gibbs`, `PaciorekSchervish` |
| 12.3 | Space and time together: non-separable, moving fields | adjective | `Gneiting` (structure) | separable against not, a plume carried by the wind, an uncertain velocity | moves here; exists in part, kernels on the Earth, on `Gneiting`, `Advected`, `RandomAdvectionRBF` |
| 12.4 ⚒ | Thin plates: kernels that need a trend | noun | — | conditionally valid kernels, the trend and its condition, universal kriging | new ([kernellib#288](https://github.com/jejjohnson/kernellib/issues/288)) |
| 12.5 | Too few samples: tapering away agreement by chance | verb | `localization_matrix` (primitive) | chance correlations against ensemble size, why cutting at a distance fails and fading to zero works, a taper too short against too long, tapers on a globe | new, on `gaspari_cohn`, `localization_matrix`, `GreatCircleWendland` |

(tutorials-gp-kernellib-13)=
#### 13 · On the sphere

**Level 2 · noun.** The kernel on a globe. [The chapter in kernellib](https://jejjohnson.github.io/kernellib/tutorials/#kern-ch13).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 13.1 | Distance on a globe, and the trap in it | noun | `Chordal` (structure) | the dateline and the poles, a negative eigenvalue, straight-line and great-circle families, a scale that depends on latitude | moves here; exists, kernels on the Earth, with the guide, on `Chordal`, `LatitudeScaled`, `JunStein` |
| 13.2 | Kernels by their spectrum: harmonics, heat, Matérn, regions | noun | `SphereMatern` (structure) | from a spectrum to a kernel and back (Funk–Hecke), how many degrees are enough, functions concentrated on a region (Slepian) | exists in part, kernels on the Earth + new, on `SphereMatern`, `SphereHeat`, `funk_hecke_coefficients`, `SlepianFeatures` |

(tutorials-gp-kernellib-14)=
#### 14 · Networks and surfaces

**Level 2 · noun.** The kernel on a graph, a mesh or a river. [The chapter in kernellib](https://jejjohnson.github.io/kernellib/tutorials/#kern-ch14).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 14.1 | Who is my neighbour? Building the graph | noun | `knn_graph` (setup) | nearest neighbours, radius, grid, Delaunay and Gabriel graphs, edge weights, connected pieces | exists, graphs and spatial models |
| 14.2 | One Laplacian, many kernels: heat, Matérn, random walk | noun | `laplacian_eigpairs` (setup) | functions of one spectrum, what normalising the Laplacian does, keeping only the smooth eigenvectors | moves here; exists, graphs and spatial models |
| 14.3 | A few labels, a whole map: spreading labels over a graph | verb | `laplacian_penalty` (setup) | Laplacian-regularised least squares, graph kernels for classification, how few labels are enough | exists, [LapRLS and graph kernels](https://jejjohnson.github.io/kernellib/few-labels/) |
| 14.4 | Coastlines and surfaces: kernels on a mesh | noun | `MeshMatern` (structure) | finite elements in one page, a peninsula, interpolating from the corners | moves here; exists in part, kernels on the Earth, on `MeshMatern` |
| 14.5 | Rivers: upstream, downstream | noun | `TailUp` (structure) | distance along the stream, flow-connected sites, the two constructions and their mixture | moves here, on `RootedTree`, `TailUp`, `TailDown` |

(tutorials-gp-kernellib-15)=
#### 15 · Currents and winds

**Level 2 · adjective.** Curl-free or divergence-free, in every draw and every fit. [The chapter in kernellib](https://jejjohnson.github.io/kernellib/tutorials/#kern-ch15).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 15.1 ⚒ | Curl-free, divergence-free, and splitting a flow in two | adjective | `Helmholtz` (structure) | kernels from a potential and a streamfunction, checking the divergence of a fit, splitting a flow, winds on a globe | new, on `CurlFree`, `DivergenceFree`, `Helmholtz` |

### Part V · Too much data

*What do you give up when the matrix won't fit?*

(tutorials-gp-kernellib-16)=
#### 16 · Same kernel, never stored

**Level 2 · adverb.** By products alone, with the same kernel and nothing stored. [The chapter in kernellib](https://jejjohnson.github.io/kernellib/tutorials/#kern-ch16).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 16.1 | Products in batches, at two precisions | adverb | `ImplicitKernelOperator` (structure) | implicit operators, block size, mixed precision, a solve by conjugate gradients | exists, matrix-free GP regression |
| 16.2 ⚒ | Far away, in bulk: fast multipole | adverb | — | near against far, a tree of cells, accuracy against the number of interpolation points, when it loses | new ([kernellib#290](https://github.com/jejjohnson/kernellib/issues/290), if the benchmark in [kernellib#287](https://github.com/jejjohnson/kernellib/issues/287) favours it) |

(tutorials-gp-kernellib-17)=
#### 17 · A simpler kernel

**Level 2 · noun.** A simpler kernel, with the error it leaves behind. [The chapter in kernellib](https://jejjohnson.github.io/kernellib/tutorials/#kern-ch17).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 17.1 | Put in zeros: tapers and compact support | adjective | `Tapered` (structure) | Wendland tapers, sparse Cholesky, the taper's range as the dial, accuracy against the share of zeros | exists in part, kernels on the Earth + new, on `Tapered`, `tapered_operator` |
| 17.2 | Cut it into patches: split, solve, blend | noun | `KRR` (model) | a margin around each patch, seams and how blending hides them, one fit batched over patches of different sizes, a lengthscale per patch, the margin against the global solve | new, on `KRR` and geopatcher (in geotoolz) |
| 17.3 | Few features: random, orthogonal, fixed | noun | `RandomFourierFeatures` (structure) | random against orthogonal draws, FastFood, sines on a box, accuracy per feature as the dimension grows, back to the primal | exists in part, kernel approximations + new ([kernellib#84](https://github.com/jejjohnson/kernellib/issues/84)) |
| 17.4 | Features beyond flat space: spheres, graphs, meshes, flows | noun | `SphericalHarmonicFeatures` (structure) | one recipe for every domain, how many functions a scale needs, products for space and time, features that keep a flow divergence-free | exists in part, kernels on the Earth, graphs and spatial models + new, on the features below |
| 17.5 | Few points: Nyström and choosing landmarks | noun | `nystrom_operator` (setup) | uniform, leverage and pivoted choices, landmarks against features | exists, kernel approximations |
| 17.6 | What did it miss? Low rank plus neighbours | noun | `Residual` (structure) | the residual as a kernel, tapering it, large scales by landmarks and small ones by zeros | new, on `nystrom_kernel`, `Residual`, `Tapered` |

(tutorials-gp-kernellib-18)=
#### 18 · One solve, or many steps

**Level 2 · adverb.** In one solve or in many steps, and when to stop. [The chapter in kernellib](https://jejjohnson.github.io/kernellib/tutorials/#kern-ch18).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 18.1 | One solve: Cholesky, and every ridge from one decomposition | adverb | `KRR` (model) | cost and memory of a dense solve, a whole ridge path, leave-one-out error along it, when the matrix stops fitting | new, on `KRR` |
| 18.2 | A few clever steps: conjugate gradients, preconditioners, Falkon | adverb | `Falkon` (model) | why plain steps stall, Nyström and pivoted preconditioners, landmarks and iterations, accuracy against time | exists, regression at scale, matrix-free GP regression |
| 18.3 | Many simple steps: gradient descent, where stopping early is a ridge | adverb | — | strong directions first, the filter of a step count against the filter of a ridge, a safe step size, held-out error per step | new |
| 18.4 ⚒ | Small batches: SGD, EigenPro and dual descent | adverb | `EigenPro` (model) | noise from batches, epochs and damped directions, step size against batch size, the same problem in primal and dual | exists in part, regression at scale + new |
| 18.5 | The other verbs at scale: averages and eigenvectors | adverb | `CKAAccumulator` (model) | a statistic added up over batches, pairs sampled in linear time, randomised eigenvectors, what each one loses | exists in part, representation similarity + new, on `CKAAccumulator`, `mmd_squared`, `KernelPCA`, `laplacian_eigpairs` |

### Part VI · Put it to work

*Which choices fit your problem?*

(tutorials-gp-kernellib-19)=
#### 19 · Climate

**Level 1 · sentence.** Which climate models agree with the record, and did the climate shift? [The chapter in kernellib](https://jejjohnson.github.io/kernellib/tutorials/#kern-ch19).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 19.1 | Which models agree with the record, and did it shift? | sentence | `mmd_squared` (primitive) | ranking models, a Taylor diagram, a shift in the tails, shuffling blocks, which days drive the result | new, on `cka`, `taylor_statistics`, `mmd_squared`, `permutation_test` |

(tutorials-gp-kernellib-20)=
#### 20 · Land

**Level 1 · sentence.** A land-cover map from a handful of labels. [The chapter in kernellib](https://jejjohnson.github.io/kernellib/tutorials/#kern-ch20).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 20.1 | A land-cover map from a handful of labels | sentence | `SchrodingerEigenmaps` (model) | a spatial and spectral graph, the weight between the two, clustering the embedding, a few labels | exists, spatial-spectral eigenmaps |

(tutorials-gp-kernellib-21)=
#### 21 · Atmosphere

**Level 1 · sentence.** A global map from 100,000 satellite soundings. [The chapter in kernellib](https://jejjohnson.github.io/kernellib/tutorials/#kern-ch21).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 21.1 | A global map from 100,000 satellite soundings | sentence | `Tapered` (structure) | variogram, a valid kernel, harmonics against tapers and patches, a held-out orbit | exists in part, kernels on the Earth + new |

(tutorials-gp-kernellib-22)=
#### 22 · Society

**Level 1 · sentence.** A fair loan model, with the trade-off drawn. [The chapter in kernellib](https://jejjohnson.github.io/kernellib/tutorials/#kern-ch22).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 22.1 | Who gets the loan? A fair model on census data | sentence | `KRR` (model) | why deleting the column fails, three definitions, the trade-off on held-out people, rates per group | exists in part, fair regression on census data + port, keras-fairkl `fair_adult_census`, `tutorial_fair_krr_part1` + new, on the three definitions |

(tutorials-gp-others)=
## Taught in the lists of other subjects

These belong to this subject too, and each one is taught in the list of the library that owns it.

| Topic | Chapters |
| --- | --- |
| Gaussian foundations: moment and precision | [gaussx 3 · The Gaussian as algebra](#tutorials-linalg-gaussx-3) |
| Operators of the moment form: dense, Kronecker and low rank | [gaussx 2 · A matrix is something you multiply by](#tutorials-linalg-gaussx-2), [gaussx 5 · It is made of small pieces](#tutorials-linalg-gaussx-5) |
| Operators of the precision form: banded and sparse | [gaussx 6 · It only knows its neighbours](#tutorials-linalg-gaussx-6) |
| Operators of the spectral form: Toeplitz and circulant | [gaussx 7 · It is the same everywhere](#tutorials-linalg-gaussx-7) |
| The state-space form: Kalman machinery | [gaussx 13 · Through time](#tutorials-linalg-gaussx-13) |
| When no form is cheap: iterative solvers and stochastic log-determinants | [gaussx 8 · Solve](#tutorials-linalg-gaussx-8), [gaussx 9 · The other four questions](#tutorials-linalg-gaussx-9) |
| Inference mechanics | [gaussx 12 · Through a function](#tutorials-linalg-gaussx-12) |

(tutorials-gp-elsewhere)=
## Owned elsewhere (listed, not scoped)

- **pyrox-gauss** (in the pyrox repo): the `MultivariateNormal` distribution API [0.2], since those classes moved out of gaussx.
- **integrix**: Ψ-statistics and kernel expectations [10.6, 10.8] (pyrox 14.1 uses them), Bayesian quadrature [10.14].
- **filterax**: ensemble Kalman filters [8.23, 8.24], and the existing G `ensemble_kalman`.
- **pyrox-xtreme** (in the pyrox repo): spatial extremes [14.1–14.6], in chapter 13 of [its tutorials](https://jejjohnson.github.io/pyrox/extremes-and-events/); pyrox 20.1 is the one-sitting version.
- **research notebook**: convex GPs [3.15], climate data loading [13.2], and the case studies 14.7, 14.10, 14.11, 14.13, 14.17, 14.21, 14.22, 14.24.
- **Bayesian linear models master list**: Bayesian linear regression in precision form [11.2], G `numpyro_precision`.
- **Dropped**: mixture quantiles and rare-event integrators [10.10, 10.11], supervised GP-LVM [10.13].
- **In no row above**: ARD as priors [2.3], geodesic-distance kernels [2.17], variational random-feature frequencies [7.17] and spatio-temporal preprocessing [13.1, exists P `spatiotemporal_preprocessing`]. Neither are the example notebooks P `ssm/ssm_one_site`, P `ssm/ssm_nonlinear` and P `ssm/ssm_ensemble`. This page's earlier pyrox list had them all, and pyrox's contents do not name them.

(tutorials-gp-missing)=
## Missing (reported, not written)

- In pyrox: Student-t process [3.18], `GPEstimator` facade [3.7, pyrox#71 already open], online sparse GPs [5.20], convolutional GPs [5.22], `KalmanGuide` [8.13].
- In kernellib: the arc-cosine kernel [2.7], LogFalkon [5.18].
- What the other ⚒ notebooks wait for is in [pyrox's build list](https://jejjohnson.github.io/pyrox/tutorials/#gp-build-list).
