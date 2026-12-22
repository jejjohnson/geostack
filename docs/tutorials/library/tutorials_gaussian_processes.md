---
title: "Gaussian processes: the tutorial map"
subtitle: "GeoStack · library tutorials · 8 December 2026"
short_title: "Gaussian processes"
description: "The tutorial map of the Gaussian-process master list, organised around one Gaussian in four forms (moment, precision, spectral, state space): 81 notebooks owned by pyrox, kernellib and gaussx, with the sections owned elsewhere and the features still missing."
label: "tutorials-gp"
date: "2026-12-08"
keywords: ["tutorials", "Gaussian processes", "pyrox", "kernellib", "gaussx", "four forms", "state space", "GMRF", "spectral"]
---

+++ {"part": "abstract"}

This page maps the Gaussian-process tutorial master list onto the libraries that will teach it, ordered around one idea: a Gaussian process is one Gaussian measure that can be written in four forms (moment, precision, spectral and state space).
pyrox owns 40 notebooks on GP models, gaussx owns 21 on the Gaussian and each form's linear algebra, and kernellib owns 20 on kernels, the spectral view and kernel methods.
Approximations are grouped by the form they rescue when a bridge between forms breaks, and likelihoods, sampling and probabilistic programming come after the forms because they are orthogonal to them.
Other sections belong to pyrox-gauss, integrix, filterax, pyrox-xtreme, the research notebook and the Bayesian linear models list, and eight features are missing and reported, not written.

+++

The master list is `research_notebook/projects/gaussian_processes/TUTORIAL_MASTER_LIST.md`, and its owners were checked against the stack's capability indexes and each repo's `origin/main` on 8 December 2026.
The status marks (port, new, exists, missing) and the source codes (R research notebook, G gaussx docs, P pyrox docs, K kernellib docs) are defined on [the map](#library-tutorials).
Rows with `—` in the IDs column are tutorials the four-form order needs that the master list does not name.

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

Every part and notebook on this page carries a level and a role, and a notebook also says what you call in it, so the three libraries can be read as one method opened a piece at a time.

**The level is how deep you have opened the method.**
Level 1 is the whole of it, level 2 opens one piece, and level 3 opens one piece of that.
The levels cross the libraries: pyrox holds levels 1 to 3, and gaussx and kernellib start at level 3, because each of their parts opens something a pyrox notebook takes as given.

**The role is the job a piece does for the entry above it**, in the grammar of the role ladder: a noun is what the method acts on, an adjective is a property of that noun, a verb is what is done, an adverb is how, a noun phrase holds the answer, and a sentence is the whole method.
It is relative, so the spectral form is an adverb in pyrox (how the Gaussian is stored), whereas the circulant matrix behind it is a noun in gaussx.

An adjective is an assumption that makes a method cheap or valid.
The covariance of sea-surface height on a full grid is the noun, and "separable in space and time" is the adjective that lets pyrox 4.00 solve it with two small eigendecompositions.
We use it only where the property is what the notebook teaches.

Some entries do not fit, and we left them that way.
**Mixed** marks an entry that bundles several roles, such as pyrox 3.02, which pairs uneven noise (an adjective) with batching (an adverb), and gaussx 1.00, which pairs operators (nouns) with their tags (adjectives).
kernellib Parts 4, 5, 6 and 10 have no level here: kernel ridge, kernel statistics, embeddings and density estimation are methods of their own, each with its own level 1.

**What you call is the main object you import, and its rung on the same ladder.**
The two can differ because a role looks up at the part above it, whereas a rung stays with the object wherever it is used.
gaussx 2.00 is a noun (a block-tridiagonal precision), but what you import is `selected_inverse`, a primitive.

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
A dash means that the row names no code yet, or that its source is not in these libraries.

The numbers are this page's own, from 8 December.
[pyrox](https://jejjohnson.github.io/pyrox/tutorials/) and [kernellib](https://jejjohnson.github.io/kernellib/tutorials/) have since published their own contents with other chapter numbers, and pyrox's carries the same tags.

The columns on the left are the level, the status, the role and the rung of what you call: ✓ a notebook covers it today, ◐ part of it exists or has to be ported, ○ it is still to be written.

```text
L1    sentence                Gaussian processes (81)
                              ├── pyrox: Gaussian processes (40)
L1    sentence                │   ├── 0  One Gaussian, four forms
L2  ○ verb         model      │   │   ├── 0.00  One Matérn-3/2 process in four forms
L2  ○ adverb                  │   │   └── 0.01  What each form makes cheap, and where the symmetry breaks
L2    adverb                  │   ├── 1  Probabilistic programming: four forms, three ways
L3  ◐ adverb       model      │   │   ├── 1.00  A GP as a NumPyro model, three ways in the moment form
L3  ○ adverb       model      │   │   ├── 1.01  Three ways to write the precision, spectral and state-space forms
L3  ○ adverb                  │   │   └── 1.02  MAP and NUTS over hyperparameters, in all four forms
L2    noun                    │   ├── 2  Priors and kernels
L3  ○ noun                    │   │   ├── 2.00  Kernel cookbook, composition and ARD as priors
L3  ◐ noun         structure  │   │   ├── 2.01  Deep kernels and multi-output kernels
L3  ○ noun                    │   │   └── 2.02  GPs on graphs, meshes and spheres
L2    adverb                  │   ├── 3  The moment form: exact GP regression
L3  ◐ verb         model      │   │   ├── 3.00  Exact GP regression: posterior, evidence and mean functions
L3  ◐ verb         primitive  │   │   ├── 3.01  Predictive checks and model selection
L3  ○ mixed                   │   │   ├── 3.02  Heteroscedastic noise and batch GPs with vmap
L3  ◐ mixed        strategy   │   │   └── 3.03  Solvers at scale, derivative observations and operator observations
L2    adverb                  │   ├── 4  The moment form with structure: grids and Kronecker
L3  ◐ adjective    structure  │   │   ├── 4.00  Kronecker GPs on grids and their marginal likelihood
L3  ◐ noun         structure  │   │   └── 4.01  Kronecker plus low rank, additive space-time and KISS-GP
L2    adverb                  │   ├── 5  The precision form: GMRFs and SPDEs
L3  ◐ verb         model      │   │   ├── 5.00  A GP in precision form: conditioning by addition, and the SPDE Matérn on a mesh
L3  ○ noun         structure  │   │   └── 5.01  Areal GMRFs: CAR, ICAR, Leroux and BYM2
L2    adverb                  │   ├── 6  The spectral form: stationary GPs on grids
L3  ✓ noun         structure  │   │   ├── 6.00  Spectral mixture kernels, fitted to data
L3  ○ verb         setup      │   │   └── 6.01  Toeplitz and circulant GPs on regular grids
L2    adverb                  │   ├── 7  The state-space form: Markov GPs
L3  ✓ verb         model      │   │   ├── 7.00  Markov GPs: SDE kernels and Kalman filtering
L3  ✓ verb         model      │   │   ├── 7.01  Training and sparse variational Markov GPs
L3  ○ noun                    │   │   ├── 7.02  Spatio-temporal SDE GPs, changepoints and streaming
L3  ✓ noun         model      │   │   └── 7.03  State-space models beyond GPs: one site, shared-plus-site, hierarchical, nonlinear, ensembles
L2    mixed                   │   ├── 8  When a bridge breaks: low-rank approximations
L3  ○ mixed                   │   │   ├── 8.00  Inducing points: DTC, FITC and VFE
L3  ◐ noun phrase             │   │   ├── 8.01  SVGP, whitening, collapsed bounds and mini-batches
L3  ○ noun phrase             │   │   └── 8.02  Guide families, inter-domain and decoupled features
L2    mixed                   │   ├── 9  When a bridge breaks: truncated spectral approximations
L3  ◐ noun                    │   │   ├── 9.00  Random-feature and Hilbert-space GPs
L3  ◐ mixed                   │   │   └── 9.01  Variational Fourier, Laplacian-eigenfunction and spherical-harmonic features
L2    noun phrase             │   ├── 10 Non-Gaussian likelihoods
L3  ◐ noun         model      │   │   ├── 10.00  The likelihood zoo and classification
L3  ✓ adverb       strategy   │   │   ├── 10.01  Laplace and its relatives: Gauss–Newton, quasi-Newton, posterior linearisation
L3  ◐ adverb       strategy   │   │   ├── 10.02  Expectation propagation, variational GPs and INLA
L3  ✓ adverb       strategy   │   │   └── 10.03  Non-Gaussian Markov GPs
L2    verb                    │   ├── 11 Sampling
L3  ✓ verb         model      │   │   ├── 11.00  Pathwise posterior sampling, with NumPyro
L3  ○ verb                    │   │   └── 11.01  Decoupled sampling for sparse GPs
L2    noun                    │   ├── 12 Uncertain inputs and latent variables
L3  ◐ verb         strategy   │   │   ├── 12.00  GP predictions at uncertain inputs, dense and sparse
L3  ○ noun                    │   │   └── 12.01  GP-LVM and Bayesian GP-LVM
L2    noun                    │   ├── 13 Hierarchical models and ensembles
L3  ○ noun                    │   │   ├── 13.00  Hierarchical and multi-task GPs
L3  ✓ adverb       algorithm  │   │   └── 13.01  Ensemble primitives and runners
L2    verb                    │   └── 14 Applications
L3  ◐ verb         primitive  │       ├── 14.00  Scoring a GP and spatio-temporal preprocessing
L3  ○ verb                    │       ├── 14.01  Bayesian optimisation and GP emulators
L3  ○ mixed                   │       └── 14.02  Sensor placement and missing data
                              ├── kernellib: kernels and kernel methods (20)
L3    noun                    │   ├── 0  Kernels as functions
L4  ◐ noun         structure  │   │   ├── 0.00  Kernels in JAX: the catalogue and composition
L4  ○ noun         primitive  │   │   └── 0.01  Non-stationary kernels and lengthscale heuristics
L3    adverb                  │   ├── 1  The spectral view: from kernel to spectrum
L4  ○ adverb                  │   │   ├── 1.00  Bochner, Wiener–Khinchin and the periodogram
L4  ○ adverb                  │   │   └── 1.01  Mercer, Karhunen–Loève and kernels on the sphere
L3    noun                    │   ├── 2  Kernel matrices and operators
L4  ✓ noun         structure  │   │   └── 2.00  Kernel operators: implicit, batched and mixed-precision matvecs
L3    noun                    │   ├── 3  Feature maps
L4  ○ noun                    │   │   ├── 3.00  Random Fourier, orthogonal and FastFood features
L4  ✓ noun         setup      │   │   └── 3.01  Nyström and landmark selection
                              │   ├── 4  Kernel regression at scale
    ◐              model      │   │   ├── 4.00  Kernel ridge regression at scale: Falkon and EigenPro
    ✓              model      │   │   └── 4.01  scikit-learn workflows
                              │   ├── 5  Kernel statistics
    ○                         │   │   ├── 5.00  HSIC, MMD and permutation tests
    ✓              primitive  │   │   └── 5.01  Distance covariance, CKA and dependence penalties
                              │   ├── 6  Embeddings
    ○                         │   │   ├── 6.00  Kernel PCA
    ✓              model      │   │   └── 6.01  Laplacian and Schrödinger eigenmaps, locality-preserving projections
L3    noun                    │   ├── 7  Graphs and meshes
L4  ○ noun                    │   │   ├── 7.00  Building graphs and graph kernels
L4  ✓ noun         setup      │   │   └── 7.01  Mesh kernels from finite elements
L3    noun                    │   ├── 8  Geostatistics
L4  ○ verb                    │   │   ├── 8.00  Variograms, fitted and empirical
L4  ✓ noun         structure  │   │   └── 8.01  Great-circle and sphere kernels, anisotropy, tapering and localisation
L3    noun                    │   ├── 9  Derivatives and vector fields
L4  ○ noun                    │   │   ├── 9.00  Derivative kernels and sensitivity
L4  ○ adjective               │   │   └── 9.01  Curl-free, divergence-free and Helmholtz kernels
                              │   └── 10 Density
    ○                         │       └── 10.00  Kernel density estimation
                              └── gaussx: the Gaussian and its four forms as linear algebra (21)
L3    verb                        ├── 0  Gaussian foundations: moment and precision
L4  ◐ verb                        │   ├── 0.00  The multivariate Gaussian: density, sampling, conditioning, quadratic forms and KL
L4  ◐ verb         model          │   ├── 0.01  Parameterisations, Bayesian updates and the Schur complement
L4  ◐ verb                        │   ├── 0.02  Sampling structured Gaussians and covariance updates
L4  ◐ verb         primitive      │   └── 0.03  Numerics: Cholesky, differentiating a solve, jitter and stable distances
L3    noun                        ├── 1  Operators of the moment form: dense, Kronecker and low rank
L4  ◐ mixed        structure      │   ├── 1.00  Operators, tags and lazy algebra
L4  ◐ noun         structure      │   ├── 1.01  Kronecker sums and eigendecompositions
L4  ◐ noun         setup          │   ├── 1.02  Woodbury and masked operators
L4  ◐ noun                        │   └── 1.03  Matrix-free operators and randomised linear algebra
L3    noun                        ├── 2  Operators of the precision form: banded and sparse
L4  ◐ noun         primitive      │   ├── 2.00  Block-tridiagonal precisions, the UDL decomposition and selected inversion
L4  ○ noun         setup          │   └── 2.01  The SPDE precision of a Matérn field on grids and meshes
L3    noun                        ├── 3  Operators of the spectral form: Toeplitz and circulant
L4  ◐ noun         setup          │   └── 3.00  Toeplitz and circulant operators: the FFT diagonalisation and circulant embedding
L3    verb                        ├── 4  The state-space form: Kalman machinery
L4  ◐ verb         algorithm      │   ├── 4.00  Kalman filter, RTS smoother and state-space parameterisations
L4  ○ verb                        │   ├── 4.01  SDE autocovariance, process noise and the discrete Lyapunov solve
L4  ◐ adverb       algorithm      │   ├── 4.02  Parallel and square-root filters, and Kalman smoothing as banded Cholesky
L4  ○ adverb                      │   └── 4.03  Nonlinear filters and steady state
L3    adverb                      ├── 5  When no form is cheap: iterative solvers and stochastic log-determinants
L4  ◐ adverb       strategy       │   ├── 5.00  Solver strategies and preconditioned CG
L4  ○ adverb                      │   └── 5.01  MINRES, stochastic log-determinants and matrix roots
L3    verb                        └── 6  Inference mechanics
L4  ○ verb                            ├── 6.00  Integrators and statistical linear regression
L4  ◐ adverb       model              ├── 6.01  Newton, GGN diagonals and EP from the cavity up
L4  ◐ adverb       primitive          ├── 6.02  Natural-gradient VI and SVGP as linear algebra
L4  ○ verb                            └── 6.03  Matheron's rule and joint conditional sampling
```

(tutorials-gp-pyrox)=
## pyrox: Gaussian processes (40 notebooks)

(tutorials-gp-pyrox-0)=
### Part 0 · One Gaussian, four forms (pyrox-gp, pyrox-ssm, on gaussx)

**Level 1 · sentence.** One process in all four forms, checked to agree, then timed to show what each form makes cheap and where the symmetry breaks.

**Key equations**
- Moment form: $\vect{f} \sim \mathcal{N}(\gvect{\mu}, \gmat{\Sigma})$ with $\Sigma_{ij} = k(\vect{x}_i, \vect{x}_j)$
- Precision form: $\log p(\vect{f}) = -\frac{1}{2} \vect{f}^\top \gmat{\Lambda} \vect{f} + \gvect{\eta}^\top \vect{f} + c$ with $\gmat{\Lambda} = \gmat{\Sigma}^{-1}$, $\gvect{\eta} = \gmat{\Lambda} \gvect{\mu}$
- Spectral form: $S(\omega) = \int k(\tau) e^{-i \omega \tau} \mathrm{d}\tau$, and on a periodic grid $\gmat{\Sigma} = \mathcal{F}^{-1} \mathrm{diag}(\vect{s}) \mathcal{F}$
- State-space form: $\mathrm{d}\vect{s}(t) = \mat{F} \vect{s}(t) \mathrm{d}t + \mat{L} \mathrm{d}\vect{w}(t)$, $f(t) = \mat{H} \vect{s}(t)$
- The Matérn sweet spot in 1-D: $S(\omega) \propto (\kappa^2 + \omega^2)^{-(p + 1)}$ for $\nu = p + \frac{1}{2}$, and the SPDE $(\kappa^2 - \Delta)^{\alpha/2} f = \mathcal{W}$ with $\alpha = \nu + \frac{1}{2}$

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 00 | One Matérn-3/2 process in four forms | verb | `GPPrior` (model) | — | new, on pyrox-gp `GPPrior`, gaussx `MaternSDE`, `udl_from_ssm_params`, `circulant_from_symbol` | one log-likelihood computed four ways, agreement to round-off, the periodic-grid gap |
| 01 | What each form makes cheap, and where the symmetry breaks | adverb | — | — | new | marginalise, condition, invert and sample timed against N in each form; RBF has no rational spectrum, irregular grids, 2-D; the map of approximations |

(tutorials-gp-pyrox-1)=
### Part 1 · Probabilistic programming: four forms, three ways (pyrox, pyrox-gp, pyrox-gauss, pyrox-ssm)

**Level 2 · adverb.** Every later pyrox tutorial writes its model as a NumPyro program, so straight after the four forms each form is written as one, in each of pyrox's three styles, and its hyperparameters are then fitted by MAP and by NUTS.
The maths and the code are learnt together from here on, and the Bayesian-NN parts start from this part too.

**Key equations**
- Generative story: $\theta \sim p(\theta)$, $\vect{f} \mid \theta \sim \mathcal{N}(\vect{0}, \mat{K}_\theta)$, $\vect{y} \mid \vect{f} \sim \mathcal{N}(\vect{f}, \sigma^2 \mat{I})$
- Moment form: $\vect{y} \mid \theta \sim \mathcal{N}(\vect{0}, \mat{K}_\theta + \sigma^2 \mat{I})$, or the evidence as a factor, `numpyro.factor("gp", log_p)`
- Precision form: $\vect{f} \mid \theta \sim \mathcal{N}(\vect{0}, \gmat{\Lambda}_\theta^{-1})$ with a sparse $\gmat{\Lambda}_\theta$, so $\log p(\vect{f} \mid \theta)$ needs no Cholesky of $\gmat{\Sigma}$
- Spectral form on a periodic grid: $\vect{f} = \mathcal{F}^{-1} (\sqrt{\vect{s}_\theta} \odot \mathcal{F} \gvect{\varepsilon})$ with $\gvect{\varepsilon} \sim \mathcal{N}(\vect{0}, \mat{I})$ and $\vect{s}_\theta$ the kernel's spectral density on the grid
- State-space form: $\log p(\vect{y} \mid \theta) = \sum_k \log \mathcal{N}(y_k; \mat{H} \vect{m}_k^-, \mat{H} \mat{P}_k^- \mat{H}^\top + \sigma^2)$ from one Kalman pass, as a factor
- Hyperparameter posterior: $p(\theta \mid \vect{y}) \propto p(\vect{y} \mid \theta) p(\theta)$, summarised by its mode (MAP) or sampled by NUTS
- pyrox's three styles: `eqx.tree_at(model, replace, sampled_values)`, `PyroxModule.pyrox_sample(name, prior)`, and `Parameterized` with `register_param` and `set_prior`

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 00 | A GP as a NumPyro model, three ways in the moment form | adverb | `GPPrior` (model) | 11.1, 11.3 | exists P `regression_masterclass_*` (3 notebooks) + port G `numpyro_gp`, on pyrox-gp `GPPrior` | sample sites, prior predictive draws, the evidence as a factor; tree_at, pyrox_sample, Parameterized; a dense covariance as a sample site |
| 01 | Three ways to write the precision, spectral and state-space forms | adverb | `GMRFDistribution` (model) | — | new, on pyrox-gauss `GMRFDistribution`, `MultivariateNormalPrecision`, pyrox-lgm `SPDE`, gaussx `circulant_from_symbol`, pyrox-ssm `MarkovGPPrior` | a sparse precision as a sample site, no Cholesky of Σ; a non-centred FFT draw from white noise; the Kalman log-likelihood as a factor, linear in T |
| 02 | MAP and NUTS over hyperparameters, in all four forms | adverb | — | 11.5 | new | one posterior over θ from four likelihoods and two engines, the periodic-grid gap |

**Note on 01.** No NumPyro distribution wraps the spectral form, so the notebook writes the draw as a deterministic transform of a white-noise sample site; this is a choice of the notebook, not a missing feature.

(tutorials-gp-pyrox-2)=
### Part 2 · Priors and kernels (pyrox-gp on kernellib)

**Level 2 · noun.** A GP prior is chosen through its kernel, the moment form's object, and this part builds, composes and reads kernels as priors before any data is seen.

**Key equations**
- RBF: $k(\vect{x}, \vect{x}\prime) = \sigma^2 \exp(-\frac{1}{2\ell^2} {\Vert \vect{x} - \vect{x}\prime \Vert}^2)$
- Matérn: $k_\nu(r) = \sigma^2 \frac{2^{1-\nu}}{\Gamma(\nu)} (\sqrt{2\nu} r/\ell)^\nu K_\nu(\sqrt{2\nu} r/\ell)$ with $\nu \in \{1/2, 3/2, 5/2\}$
- ARD distance: ${\Vert \vect{x} - \vect{x}\prime \Vert}^2_{\Lambda} = \sum_d (x_d - x\prime_d)^2 / \ell_d^2$
- Deep kernel: $k_\theta(\vect{x}, \vect{x}\prime) = k_{\mathrm{base}}(\phi_\theta(\vect{x}), \phi_\theta(\vect{x}\prime))$
- Linear model of coregionalisation: $f_p(\vect{x}) = \sum_q a_{pq} g_q(\vect{x})$, with ICM as the rank-one case $\mat{K} = \mat{B} \otimes \mat{K}_{XX}$
- Graph heat kernel: $k(u, v) = [\exp(-t \mat{L})]_{uv}$ with $\mat{L} = \mat{D} - \mat{A}$

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 00 | Kernel cookbook, composition and ARD as priors | noun | — | 2.1, 2.2, 2.13, 2.3 | new | RBF, Matérn, periodic, linear, polynomial as priors; sums, products, warps, kernels as pytrees; ARD, lengthscale reading, priors on ℓ and σ² |
| 01 | Deep kernels and multi-output kernels | noun | `LMCKernel` (structure) | 2.6, 2.8, 2.9 | exists P `multioutput_gp` + port R `pyroxgp/04_svgp_rff_nn` | neural-warped inputs, base kernel on features; LMC, ICM, OILMM, orthogonal project and back-project |
| 02 | GPs on graphs, meshes and spheres | noun | — | 2.16, 2.17 | new | heat kernel, geodesic-distance kernels, Laplacian |

**Note on 00.** The notebook is drafted on a local branch (`docs/tutorials-part2-kernels`); it will be trimmed to the GP-specific parts and link to kernellib's catalogue (kernellib Part 0.00).

(tutorials-gp-pyrox-3)=
### Part 3 · The moment form: exact GP regression (pyrox-gp)

**Level 2 · adverb.** Conditioning in the moment form is one dense solve against the Gram matrix, which gives the posterior, the evidence and the leave-one-out checks.

**Key equations**
- Prior and noise: $f \sim \mathcal{GP}(0, k)$, $y = f(\vect{x}) + \varepsilon$, $\varepsilon \sim \mathcal{N}(0, \sigma^2)$
- Posterior mean: $m_*(\vect{x}_*) = \vect{k}_*^\top (\mat{K}_{XX} + \sigma^2 \mat{I})^{-1} \vect{y}$
- Posterior variance: $v_*(\vect{x}_*) = k(\vect{x}_*, \vect{x}_*) - \vect{k}_*^\top (\mat{K}_{XX} + \sigma^2 \mat{I})^{-1} \vect{k}_*$
- Log marginal likelihood: $\log p(\vect{y}) = -\frac{1}{2} \vect{y}^\top (\mat{K}_{XX} + \sigma^2 \mat{I})^{-1} \vect{y} - \frac{1}{2} \log |\mat{K}_{XX} + \sigma^2 \mat{I}| - \frac{N}{2} \log 2\pi$
- Leave-one-out mean: $\mu_{-i} = y_i - [\mat{A}^{-1} \vect{y}]_i / [\mat{A}^{-1}]_{ii}$ with $\mat{A} = \mat{K}_{XX} + \sigma^2 \mat{I}$
- Heteroscedastic noise: $y = f(\vect{x}) + g(\vect{x}) \varepsilon$, $\log g \sim \mathcal{GP}(0, k_g)$

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 00 | Exact GP regression: posterior, evidence and mean functions | verb | `GPPrior` (model) | 3.2, 3.3, 3.9, 3.8 | exists P `exact_gp_regression`, P `conditioning` + new | Schur conditioning, posterior mean and variance; data fit against complexity, priors on ℓ and σ²; constant, linear and NN means |
| 01 | Predictive checks and model selection | verb | `solve` (primitive) | 3.13, 3.4, 3.5, 3.12 | port G `love_crossval` + new | anatomy of the predictive, LOO, PIT, coverage; evidence, Bayes factors, WAIC |
| 02 | Heteroscedastic noise and batch GPs with `vmap` | mixed | — | 3.6, 3.10 | new | two coupled latent GPs, log-noise GP; vmap over B independent GPs |
| 03 | Solvers at scale, derivative observations and operator observations | mixed | `CGSolver` (strategy) | 3.11, 5.15, 3.14, 3.17 | exists P `gp_solver_choices`, P `gp_derivatives` + new | dense, CG or SLQ solver by size; tile Cholesky, CGLB; f′ ≥ 0 observations, monotone GPs; observing 𝓛f, operator support unverified |

(tutorials-gp-pyrox-4)=
### Part 4 · The moment form with structure: grids and Kronecker (pyrox-gp)

**Level 2 · adverb.** When the inputs lie on a product grid the Gram matrix factorises, and the moment form stays exact at sizes a dense solve cannot reach.

**Key equations**
- Grid GP: $\mat{K} = \mat{K}_x \otimes \mat{K}_t$, solved in $O(n_x^3 + n_t^3)$ through Roth's lemma
- Kronecker plus low rank: $\mat{K} = \mat{K}_0 + \mat{U}\mat{U}^\top$, with the posterior by Woodbury
- Sum of Kroneckers: $\mat{K} = \sum_i \mat{K}_i^x \otimes \mat{K}_i^t$, and additive $f(\vect{x}, t) = f_{\mathrm{trend}}(t) + f_{\mathrm{seasonal}}(t) + f_{\mathrm{spatial}}(\vect{x}, t)$
- KISS-GP: $\mat{K} \approx \mat{W} \mat{K}_{UU} \mat{W}^\top$ with local interpolation weights $\mat{W}$ onto grid points $U$

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 00 | Kronecker GPs on grids and their marginal likelihood | adjective | `Kronecker` (structure) | 4.1, 4.5 | port G `gp_2d_grid` | K_x ⊗ K_t, Roth's lemma, Kronecker marginal likelihood |
| 01 | Kronecker plus low rank, additive space-time and KISS-GP | noun | `Kronecker` (structure) | 4.2, 4.3, 4.4, 4.6 | port G `structured_gp` + new | Kronecker + low rank, sums of Kroneckers, trend + seasonal; interpolation weights onto a grid, structured matvec; P explainer `averaging_kernel_kiss_gp` exists |

(tutorials-gp-pyrox-5)=
### Part 5 · The precision form: GMRFs and SPDEs (pyrox-lgm, pyrox-gauss)

**Level 2 · adverb.** In the precision form, conditioning is addition and local dependence is a sparse matrix, which makes meshes and areal data cheap.

**Key equations**
- Conditioning by addition: $\gmat{\Lambda}_{\mathrm{post}} = \gmat{\Lambda} + \mat{H}^\top \mat{R}^{-1} \mat{H}$, $\gvect{\eta}_{\mathrm{post}} = \gvect{\eta} + \mat{H}^\top \mat{R}^{-1} \vect{y}$
- Conditional of a subset: $\vect{f}_A \mid \vect{f}_B$ has precision $\gmat{\Lambda}_{AA}$ and mean $\gvect{\mu}_A - \gmat{\Lambda}_{AA}^{-1} \gmat{\Lambda}_{AB} (\vect{f}_B - \gvect{\mu}_B)$
- SPDE Matérn: $(\kappa^2 - \Delta)^{\alpha/2} f(\vect{x}) = \mathcal{W}(\vect{x})$, with FEM precision $\mat{Q} = \kappa^4 \mat{C} + 2\kappa^2 \mat{G} + \mat{G}\mat{C}^{-1}\mat{G}$ for $\alpha = 2$
- Proper CAR: $\gmat{\Lambda} = \tau (\mat{D} - \rho \mat{W})$, $\rho \in [0, 1)$, with ICAR at $\rho = 1$

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 00 | A GP in precision form: conditioning by addition, and the SPDE Matérn on a mesh | verb | `MultivariateNormalPrecision` (model) | 4.8 | exists P `lgm_mcmc_inla` + new, on pyrox-gauss `MultivariateNormalPrecision`, gaussx `GaussianMRF`, pyrox-lgm | fusing evidence by adding Λ, slicing Λ to condition; SPDE to Matérn, FEM precision, sparse GMRF |
| 01 | Areal GMRFs: CAR, ICAR, Leroux and BYM2 | noun | `CAR` (structure) | — | new, on pyrox-lgm `CAR`, `Besag`, `Leroux` | neighbourhood precision, spatial smoothing of regions |

(tutorials-gp-pyrox-6)=
### Part 6 · The spectral form: stationary GPs on grids (pyrox-gp on kernellib)

**Level 2 · adverb.** A stationary kernel is a spectral density, and on a regular grid the FFT turns its solves and determinants into elementwise arithmetic.

**Key equations**
- Spectral mixture: $S(\omega) = \sum_q w_q \mathcal{N}(\omega; \mu_q, \Sigma_q)$, with a closed-form $k(\tau)$ by inverse Fourier transform
- Toeplitz matvec: $\mat{T}\vect{v} = \mathrm{IFFT}(\hat{\vect{t}} \odot \mathrm{FFT}(\vect{v}))$ in $O(N \log N)$
- Periodic grid: $\gmat{\Sigma}^{-1} = \mathcal{F}^{-1} \mathrm{diag}(1/\vect{s}) \mathcal{F}$ and $\log |\gmat{\Sigma}| = \sum_k \log s_k$

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 00 | Spectral mixture kernels, fitted to data | noun | `RBFFourierFeatures` (structure) | 7.5, 7.6 | exists P `spectral_kernel_models` | S(ω) as a Gaussian mixture, fitting to data |
| 01 | Toeplitz and circulant GPs on regular grids | verb | `circulant_from_symbol` (setup) | 4.7 | new, on gaussx `circulant_from_symbol` | FFT matvec, stationary 1-D lattice; exact FFT solve and log-determinant, the non-periodic gap |

(tutorials-gp-pyrox-7)=
### Part 7 · The state-space form: Markov GPs (pyrox-ssm)

**Level 2 · adverb.** A Matérn GP in one dimension is the output of a linear SDE, so Kalman filtering gives exact inference in linear time, and space–time models put the state space in time.

**Key equations**
- Linear SDE: $\mathrm{d}\vect{s} = \mat{F}\vect{s} \mathrm{d}t + \mat{L} \mathrm{d}\vect{w}$, $f(t) = \mat{H}\vect{s}(t)$
- Discretisation: $\mat{A}_k = \exp(\mat{F} \Delta t_k)$, $\mat{Q}_k = \mat{P}_\infty - \mat{A}_k \mat{P}_\infty \mat{A}_k^\top$
- Kalman update: $\mat{S} = \mat{H}\bar{\mat{P}}\mat{H}^\top + \mat{R}$, $\mat{K} = \bar{\mat{P}} \mat{H}^\top \mat{S}^{-1}$, $\vect{s}^+ = \bar{\vect{s}} + \mat{K}(\vect{y} - \mat{H}\bar{\vect{s}})$
- Marginal likelihood from the filter: $\log p(\vect{y}) = \sum_k \log \mathcal{N}(\vect{y}_k; \mat{H}\bar{\vect{s}}_k, \mat{S}_k)$
- Streaming and changepoints: additive $f(t) = f_{\mathrm{trend}}(t) + f_{\mathrm{fast}}(t)$, and a fixed window $W$ of retained states

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 00 | Markov GPs: SDE kernels and Kalman filtering | verb | `MarkovGPPrior` (model) | 8.6, 8.7, 8.9 | exists P `ssm/markov_gp_sde_kernels`, P `ssm/markov_gp_kalman` | Matérn-3/2 and 5/2 as 2-D and 3-D SDEs, periodic, quasi-periodic; filter, RTS smoother, O(N) inference |
| 01 | Training and sparse variational Markov GPs | verb | `MarkovGPPrior` (model) | 8.10, 8.12 | exists P `ssm/markov_gp_training`, P `ssm/sparse_markov_gp` | gradient through the Kalman filter; ELBO over inducing time points |
| 02 | Spatio-temporal SDE GPs, changepoints and streaming | noun | — | 8.28, 8.31–8.34 | new | state space in time, precision or spectral in space; additive Matérn, window of states, ℓ(t) as random walk |
| 03 | State-space models beyond GPs: one site, shared-plus-site, hierarchical, nonlinear, ensembles | noun | `MarkovGPPrior` (model) | — | exists P `ssm/ssm_*` (7 notebooks) | seven ssm_* notebooks: site, shared-plus-site, hierarchical, nonlinear, ensembles |

(tutorials-gp-pyrox-8)=
### Part 8 · When a bridge breaks: low-rank approximations (pyrox-gp)

**Level 2 · mixed.** Off the grid and outside 1-D no exact form is cheap, and inducing variables compress the moment form to an m-point summary.

**Key equations**
- Inducing variables: $\vect{u} = f(\mat{Z})$, FITC $\mat{K} \approx \mat{Q}_{XX} + \mathrm{diag}(\mat{K}_{XX} - \mat{Q}_{XX})$, $\mat{Q}_{XX} = \mat{K}_{XZ} \mat{K}_{ZZ}^{-1} \mat{K}_{ZX}$
- SVGP bound: $\mathcal{L} = \sum_i \mathbb{E}_{q(f_i)}[\log p(y_i \mid f_i)] - \mathrm{KL}(q(\vect{u}) \Vert p(\vect{u}))$
- Whitening: $\vect{u} = \mat{L}_{ZZ} \tilde{\vect{u}}$, $\tilde{\vect{u}} \sim \mathcal{N}(\vect{0}, \mat{I})$
- Collapsed bound: $\mathcal{L} = \log \mathcal{N}(\vect{y}; \vect{0}, \mat{Q}_{XX} + \sigma^2 \mat{I}) - \frac{1}{2\sigma^2} \mathrm{tr}(\mat{K}_{XX} - \mat{Q}_{XX})$
- Mini-batch bound: $\hat{\mathcal{L}} = \frac{N}{B} \sum_{i \in \mathcal{B}} \mathbb{E}_{q(f_i)}[\log p(y_i \mid f_i)] - \mathrm{KL}(q(\vect{u}) \Vert p(\vect{u}))$
- Inter-domain features: $u_j = \langle f, g_j \rangle_{\mathcal{H}}$, with separate bases for the mean and the covariance in the decoupled form

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 00 | Inducing points: DTC, FITC and VFE | mixed | — | 5.4 | new | DTC, FITC, VFE, Q_XX against K_XX |
| 01 | SVGP, whitening, collapsed bounds and mini-batches | noun phrase | — | 5.5, 5.6, 5.7, 5.8, 5.19, 5.9 | port R `pyroxgp/01_svgp_standard`, R `pyroxgp/02_svgp_batched` + new | Hensman bound, whitening, BLR view; Titsias against Hensman, bias and variance; minibatch gradients, N/B scaling |
| 02 | Guide families, inter-domain and decoupled features | noun phrase | — | 5.10, 6.14, 5.14 | new | full-rank, mean-field, whitened, natural, delta, decoupled; inducing variables as projections |

(tutorials-gp-pyrox-9)=
### Part 9 · When a bridge breaks: truncated spectral approximations (pyrox-gp, pyrox-nn)

**Level 2 · mixed.** When stationarity on a grid is lost the spectral form survives as a truncated basis, random or deterministic, which is also a low-rank moment form.

**Key equations**
- Random Fourier features: $\phi(\vect{x}) = \sqrt{2/D} \cos(\mat{W}\vect{x} + \vect{b})$, $\omega \sim S(\omega)$, $k(\vect{x}, \vect{x}\prime) \approx \phi(\vect{x})^\top \phi(\vect{x}\prime)$
- Hilbert-space GP: $k(\vect{x}, \vect{x}\prime) \approx \sum_{j=1}^M S(\sqrt{\lambda_j}) \phi_j(\vect{x}) \phi_j(\vect{x}\prime)$ with Laplacian eigenpairs $(\lambda_j, \phi_j)$
- Variational Fourier features: $u_j = \int f(x) \cos(j\pi x / L) \mathrm{d}x$ on $[-L, L]$, giving a diagonal $\mat{K}_{UU}$
- Spherical harmonics: zonal kernel $k(\vect{x}, \vect{x}\prime) = \sum_\ell a_\ell P_\ell(\vect{x}^\top \vect{x}\prime)$, diagonal in $\ell$ by Funk–Hecke

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 00 | Random-feature and Hilbert-space GPs | noun | — | 7.7, 7.8, 7.17, 7.12, 7.14 | exists P `random_fourier_features` + new | RFF, sparse spectrum, variational frequencies; Laplacian eigenpairs, O(NM + M³), convergence in M |
| 01 | Variational Fourier, Laplacian-eigenfunction and spherical-harmonic features | mixed | — | 7.15, 7.16, 7.18, 7.19 | port R `pyroxgp/03_svgp_spherical_harmonics` + new | VFF, eigenfunction inducing variables, diagonal K_UU; VISH, Slepian concentration on a region, zonal kernels |

Two bridges that would complete this part have no code in the stack and are listed under [Missing](#tutorials-gp-missing): a state-space approximation of non-rational kernels such as the RBF, and a Vecchia or nearest-neighbour precision approximation for irregular points.

(tutorials-gp-pyrox-10)=
### Part 10 · Non-Gaussian likelihoods (pyrox-gp, pyrox-lgm, pyrox-ssm)

**Level 2 · noun phrase.** Once the likelihood is not Gaussian the posterior has no closed form, and each engine is shown in the form that makes it cheap: Laplace and INLA in the precision form, sites and Kalman passes in the state-space form.

**Key equations**
- Factorised likelihood: $p(\vect{y} \mid \vect{f}) = \prod_i p(y_i \mid f_i)$, with Bernoulli $\sigma(f)$, Poisson $\exp(f)$, Student-t, softmax
- Laplace: $q(\vect{f}) = \mathcal{N}(\hat{\vect{f}}, -\mat{H}^{-1})$, $\hat{\vect{f}} = \arg\max p(\vect{f} \mid \vect{y})$, $\mat{H} = \nabla^2 \log p(\vect{f} \mid \vect{y})$
- Gauss–Newton: $\mat{H} \approx \mat{J}^\top \mat{R} \mat{J}$, and posterior linearisation $p(\vect{y} \mid \vect{f}) \approx \mathcal{N}(\vect{y}; \mat{A}\vect{f} + \vect{b}, \Omega)$
- Expectation propagation: cavity $q^{-i}(f_i) \propto q(f_i) / t_i(f_i)$, tilted $\hat{q}(f_i) \propto q^{-i}(f_i) p(y_i \mid f_i)$, moment-matched site
- Natural gradient: $\tilde{\nabla} \mathcal{L} = \mat{F}^{-1} \nabla \mathcal{L}$ with $\mat{F}$ the Fisher matrix
- INLA: $p(\theta \mid \vect{y}) \approx p(\vect{y} \mid \vect{x}^\star, \theta) p(\vect{x}^\star \mid \theta) p(\theta) / q(\vect{x}^\star \mid \vect{y}, \theta)$ at the Laplace mode $\vect{x}^\star$
- Laplace plus Kalman: Newton on each site $p(y_k \mid f_k)$ for moments $(\mu_k, \tau_k)$, then a filter and smoother pass

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 00 | The likelihood zoo and classification | noun | `GPPrior` (model) | 6.1, 6.6 | exists P `latent_gp_classification` + new | Bernoulli, Poisson, Student-t, Beta, Gamma, softmax; ELL integrators; latent GP, Bernoulli link, multi-class softmax |
| 01 | Laplace and its relatives: Gauss–Newton, quasi-Newton, posterior linearisation | adverb | `LaplaceInference` (strategy) | 6.7, 6.8, 6.9, 6.10 | exists P `advanced_gp_laplace`, P `advanced_gp_gauss_newton`, P `advanced_gp_qn`, P `advanced_gp_pl` | mode, Hessian, Newton with damping; GGN Hessian, J′RJ; quasi-Newton Hessian updates; statistical linear regression, sigma points |
| 02 | Expectation propagation, variational GPs and INLA | adverb | `ExpectationPropagation` (strategy) | 6.17, 6.23, 6.15, 6.16, 6.22 | exists P `advanced_gp_ep`, P `lgm_mcmc_inla` + new | cavity, tilted, moment matching; full VGP, natural-gradient and CVI sites; Laplace mode, grid over θ, latent marginals; pyrox-lgm; shared with Part 5.00 |
| 03 | Non-Gaussian Markov GPs | adverb | `LaplaceMarkovInference` (strategy) | 8.11, 8.29, 8.30 | exists P `ssm/markov_gp_nongauss` | Laplace and EP sites in the state-space form, case studies |

(tutorials-gp-pyrox-11)=
### Part 11 · Sampling (pyrox-gp)

**Level 2 · verb.** Posterior sample paths are built from a prior sample plus a pathwise update, which mixes a cheap form for the prior draw with a moment-form correction.

**Key equations**
- Pathwise update: $f_*(\vect{x}) = \sum_i w_i \phi_i(\vect{x}) + k(\vect{x}, \mat{X}) \gvect{\beta}$, $\gvect{\beta} = (\mat{K}_{XX} + \sigma^2 \mat{I})^{-1} (\vect{y} - \gmat{\Phi}\vect{w} - \gvect{\varepsilon})$
- Decoupled SVGP sampling: a parametric prior part and a non-parametric update from the inducing variables only

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 00 | Pathwise posterior sampling, with NumPyro | verb | `PathwiseSampler` (model) | 9.1, 9.2 | exists P `gp_pathwise`, P `gp_pathwise_numpyro` | prior basis plus pathwise update; pathwise draws as NumPyro sites |
| 01 | Decoupled sampling for sparse GPs | verb | — | 9.3 | new | prior part and inducing-variable update |

(tutorials-gp-pyrox-12)=
### Part 12 · Uncertain inputs and latent variables (pyrox-gp)

**Level 2 · noun.** A GP queried at a random input needs moments of the kernel, and the same moments make the latent-variable models tractable.

**Key equations**
- Uncertain test input: $\mathbb{E}[f_*] = \mathbb{E}_{\vect{x}_*}[m(\vect{x}_*)]$, $\mathrm{Var}[f_*] = \mathbb{E}[v(\vect{x}_*)] + \mathrm{Var}[m(\vect{x}_*)]$ for $\vect{x}_* \sim \mathcal{N}(\mu_*, \Sigma_*)$
- Moment chain: iterate moment-matched predictions $h$ steps ahead, tracking $(\mu_h, \Sigma_h)$
- Bayesian GP-LVM: $\mat{X} \sim q(\mat{X})$, $\mat{Y} = f(\mat{X}) + \varepsilon$, marginalised through $\Psi_0, \Psi_1, \Psi_2$

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 00 | GP predictions at uncertain inputs, dense and sparse | verb | `UnscentedIntegrator` (strategy) | 10.3, 10.4, 10.7 | port G `uncertainty_propagation`, R `uncertain_gp_inputs` + new | mean and variance at x* ~ N(μ*, Σ*), moment matching; uncertain inputs with inducing points |
| 01 | GP-LVM and Bayesian GP-LVM | noun | — | 10.9, 10.12 | new | latent X, Ψ-statistics, ELBO |

(tutorials-gp-pyrox-13)=
### Part 13 · Hierarchical models and ensembles (pyrox, pyrox-gp)

**Level 2 · noun.** With the model written as a program (Part 1), hyperparameters can share priors across tasks, and ensembles run many fits at once.

**Key equations**
- Hierarchical model: $\theta_g \sim p(\theta_g)$, $\theta_l \sim p(\theta_l \mid \theta_g)$, $y \sim p(y \mid \theta_l)$
- Ensemble predictive: $\hat{p}(y \mid \vect{x}) = \frac{1}{E} \sum_e p(y \mid \vect{x}, \theta_e)$
- Ensemble fits: $\theta_e = \mathrm{fit}(D, \mathrm{key}_e)$ for $e = 1, \dots, E$, by vmap over PRNG keys

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 00 | Hierarchical and multi-task GPs | noun | — | 11.4 | new | global and local parameters, shared task structure |
| 01 | Ensemble primitives and runners | adverb | `ensemble_map` (algorithm) | 12.1, 12.2 | exists P `ensemble_primitives_tutorial`, P `ensemble_runner_tutorial` | vmap over keys, ensemble predictive; MAP and VI runners over members |

(tutorials-gp-pyrox-14)=
### Part 14 · Applications (pyrox, with diagnostix for scores)

**Level 2 · verb.** The earlier parts are put to work on scoring, optimisation, emulation and missing data.

Kept in pyrox for now (owner decision, 8 December 2026) and a candidate to move. The candidates, once the stack-wide map exists, are scoring to diagnostix's tutorials, Bayesian optimisation and sensor placement to a decision-making series, emulators and multi-fidelity to the research notebook or a GeoModels repo.

**Key equations**
- CRPS: $\int (F(z) - \mathbf{1}\{y \le z\})^2 \mathrm{d}z$, in closed form for a Gaussian $F$
- Coverage at $1 - \alpha$: $\frac{1}{N} \sum_i \mathbf{1}\{y_i \in [\mu_i \pm z_{\alpha/2} \sigma_i]\}$
- Expected improvement: $\alpha_{\mathrm{EI}}(\vect{x}) = (f^\star - \mu)\Phi(z) + \sigma\phi(z)$, $z = (f^\star - \mu)/\sigma$
- Emulator: $f_{\mathrm{sim}}(\theta) \approx \mathcal{GP}$ trained on simulator outputs
- Masked likelihood: $\log p(\vect{y}_{\mathrm{obs}} \mid \vect{f}_{\mathrm{obs}})$, with $\vect{f}_{\mathrm{miss}}$ imputed from the posterior

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 00 | Scoring a GP and spatio-temporal preprocessing | verb | `crps_gaussian` (primitive) | 15.1–15.4, 13.1 | exists P `spatiotemporal_preprocessing` + new, on diagnostix's `crps_gaussian`, `coverage`, `rank_histogram` | CRPS, coverage, rank histogram, calibration; lat/lon to unit vector, cyclic time, standardisation |
| 01 | Bayesian optimisation and GP emulators | verb | — | 14.12, 14.18–14.20, 14.9, 14.16 | new | EI, UCB, Thompson sampling by pathwise draws; simulator surrogate, multi-fidelity |
| 02 | Sensor placement and missing data | mixed | — | 14.23, 14.15 | new | mutual information, greedy design; masked likelihood, imputation by posterior |

(tutorials-gp-kernellib)=
## kernellib: kernels and kernel methods (20 notebooks)

kernellib holds the moment form's object, the kernel, and the first bridge, from a stationary kernel to its spectral density; its later parts are kernel methods in their own right.

(tutorials-gp-kernellib-0)=
### Part 0 · Kernels as functions

**Level 3 · noun.** A kernel is a positive-definite function, and these notebooks cover the catalogue, how kernels compose, and how to set their lengthscales.

**Key equations**
- RBF: $k(\vect{x}, \vect{x}\prime) = \sigma^2 \exp(-\frac{1}{2\ell^2} {\Vert \vect{x} - \vect{x}\prime \Vert}^2)$
- Matérn: $k_\nu(r) = \sigma^2 \frac{2^{1-\nu}}{\Gamma(\nu)} (\sqrt{2\nu} r/\ell)^\nu K_\nu(\sqrt{2\nu} r/\ell)$
- Periodic: $k(x, x\prime) = \sigma^2 \exp(-2 \sin^2(\pi |x - x\prime| / p) / \ell^2)$
- Polynomial: $k(\vect{x}, \vect{x}\prime) = (\sigma^2 \vect{x}^\top \vect{x}\prime + c)^d$
- Median heuristic: $\ell = \mathrm{median}_{i < j} \Vert \vect{x}_i - \vect{x}_j \Vert$

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 00 | Kernels in JAX: the catalogue and composition | noun | `RBF` (structure) | 2.1, maths side, 2.2, 2.13 | exists K `kernels_and_jax` + new | kernels as JAX functions, vmap Gram matrices; RBF, Matérn, periodic, linear, polynomial, positive definiteness; sum, product, scale, warp, active dims as pytrees |
| 01 | Non-stationary kernels and lengthscale heuristics | noun | `estimate_lengthscale` (primitive) | 2.4 | new, on `estimate_lengthscale`, `lengthscale_grid` | Gibbs, Paciorek–Schervish, input-dependent ℓ; median heuristic, grid search over ℓ |

(tutorials-gp-kernellib-1)=
### Part 1 · The spectral view: from kernel to spectrum

**Level 3 · adverb.** Stationary kernels are Fourier transforms of positive measures, the bridge from the moment form to the spectral form, and each notebook reads a kernel by its spectrum or its eigenfunctions.

**Key equations**
- Bochner: $k(\tau) = \int e^{i \omega^\top \tau} S(\omega) \mathrm{d}\omega$ with $S \ge 0$ a finite measure
- Wiener–Khinchin: covariance and spectral density are a Fourier pair, with a Toeplitz–circulant duality on a grid
- Mercer: $k(\vect{x}, \vect{x}\prime) = \sum_j \lambda_j \phi_j(\vect{x}) \phi_j(\vect{x}\prime)$
- Karhunen–Loève: $f(\vect{x}) = \sum_j \sqrt{\lambda_j} \xi_j \phi_j(\vect{x})$, $\xi_j \sim \mathcal{N}(0, 1)$
- Spherical zonal kernel: $k(\vect{x}, \vect{x}\prime) = \sum_\ell a_\ell P_\ell(\vect{x}^\top \vect{x}\prime)$, diagonal in $\ell$ by Funk–Hecke

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 00 | Bochner, Wiener–Khinchin and the periodogram | adverb | — | 7.1, 7.2, 7.4 | new | k(τ) from S(ω), positive measures, rational spectra; covariance–spectrum pair, periodogram, aliasing |
| 01 | Mercer, Karhunen–Loève and kernels on the sphere | adverb | — | 7.3, 7.13, 7.19–7.21 | new | eigenpairs, Laplace eigenfunctions, periodic Fourier basis; Y_ℓm, Funk–Hecke, Slepian concentration |

(tutorials-gp-kernellib-2)=
### Part 2 · Kernel matrices and operators

**Level 3 · noun.** Large kernel matrices are never formed, and a matvec is computed by mapping the kernel over blocks of rows.

**Key equations**
- Matrix-free matvec: $\vect{y} = \mat{K}(\mat{X}, \mat{X}\prime) \vect{v}$ by nested vmap over rows, never forming $\mat{K}$
- Cross-kernel matvec: $\vect{y} = \mat{K}(\mat{X}, \mat{Z}) \vect{v}$, for prediction without an $N \times M$ allocation

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 00 | Kernel operators: implicit, batched and mixed-precision matvecs | noun | `ImplicitKernelOperator` (structure) | — | exists K `matrix_free_gp` | implicit, batched and mixed-precision matvecs |

(tutorials-gp-kernellib-3)=
### Part 3 · Feature maps

**Level 3 · noun.** A kernel matrix is approximated by an explicit feature map, either random from the spectral density or built from landmark points; both are the low-rank form behind pyrox Parts 8 and 9.

**Key equations**
- Random Fourier features: $\phi(\vect{x}) = \sqrt{2/D} \cos(\mat{W}\vect{x} + \vect{b})$, $k(\vect{x}, \vect{x}\prime) \approx \phi(\vect{x})^\top \phi(\vect{x}\prime)$
- Orthogonal random features: frequency directions drawn orthogonal, for variance reduction
- FastFood: $\mat{W} = \mat{S}\mat{H}\mat{G}\gmat{\Pi}\mat{H}\mat{B}$, a structured frequency matrix with $O(D \log d)$ matvec
- Nyström: $\mat{K} \approx \mat{K}_{XZ} \mat{K}_{ZZ}^{-1} \mat{K}_{ZX}$, a rank-$m$ approximation

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 00 | Random Fourier, orthogonal and FastFood features | noun | — | 7.11, 7.10 | new | RFF, orthogonal features, variance reduction; S H G Π H B, O(D log d) matvec |
| 01 | Nyström and landmark selection | noun | `nystrom_operator` (setup) | 7.9 | exists K `kernel_approximations` (dups G `kernel_approximations`, P `kernel_approximation`) | landmark selection, rank-m approximation |

(tutorials-gp-kernellib-4)=
### Part 4 · Kernel regression at scale

**Its own method, not a piece of a GP.** Kernel ridge regression is the same solve as GP regression, and the notebooks scale it with Nyström and spectral preconditioning.

**Key equations**
- Kernel ridge regression: $\gvect{\alpha} = (\mat{K}_{XX} + \lambda \mat{I})^{-1} \vect{y}$, $\hat{f}(\vect{x}) = \sum_i \alpha_i k(\vect{x}, \vect{x}_i)$
- Falkon: Newton iteration on the Nyström-reduced system, in $O(N\sqrt{N} \log(1/\epsilon))$
- EigenPro: SGD with the eigen-spectrum preconditioner $\Lambda^{-1}$
- Preconditioned CG: solve $\mat{M}^{-1} \mat{A} \vect{x} = \mat{M}^{-1} \vect{b}$ with $\mat{M} \approx \mat{A}$

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 00 | Kernel ridge regression at scale: Falkon and EigenPro | — | `KRR` (model) | 3.1, 5.17, 5.16 | exists K `regression_at_scale` (part) + port G `kernel_regression` | ridge, dual coefficients, GP hello world; Nyström preconditioner, solve recipe; eigen-spectrum preconditioned SGD |
| 01 | scikit-learn workflows | — | `KernelRidge` (model) | — | exists K `sklearn_workflows` | estimator API, pipelines, cross-validation |

(tutorials-gp-kernellib-5)=
### Part 5 · Kernel statistics

**Its own method, not a piece of a GP.** Kernels give distances and dependence measures between distributions and between representations, all from Gram matrices.

**Key equations**
- Centred kernel: $\tilde{\mat{K}} = \mat{H}\mat{K}\mat{H}$, $\mat{H} = \mat{I} - \frac{1}{N} \vect{1}\vect{1}^\top$
- HSIC: $\frac{1}{N^2} \mathrm{tr}(\mat{K}_x \mat{H} \mat{K}_y \mat{H})$
- MMD²: $\mathbb{E}[k(x, x\prime)] + \mathbb{E}[k(y, y\prime)] - 2 \mathbb{E}[k(x, y)]$

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 00 | HSIC, MMD and permutation tests | — | — | 2.11, 2.12 | new | centring, HSIC, MMD², permutation independence and two-sample tests |
| 01 | Distance covariance, CKA and dependence penalties | — | `cka` (primitive) | — | exists K `similarity_measures`, K `representation_similarity`, K `dependence_penalties` | distance covariance, energy distance, CKA, representation similarity, HSIC-style penalties in training |

(tutorials-gp-kernellib-6)=
### Part 6 · Embeddings

**Its own method, not a piece of a GP.** The eigenvectors of a centred kernel or a graph Laplacian give low-dimensional coordinates.

**Key equations**
- Kernel PCA: eigenpairs of the centred Gram matrix, $\tilde{\mat{K}} \vect{v} = \lambda \vect{v}$
- Laplacian eigenmaps: smallest eigenpairs of $\mat{L}\vect{v} = \lambda \mat{D}\vect{v}$

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 00 | Kernel PCA | — | — | 2.11 | new | centred Gram eigenpairs, projections |
| 01 | Laplacian and Schrödinger eigenmaps, locality-preserving projections | — | `LaplacianEigenmaps` (model) | — | exists K `graph_embeddings`, K `spatial_spectral_eigenmaps` | smallest eigenpairs, Schrödinger terms, locality-preserving projections |

(tutorials-gp-kernellib-7)=
### Part 7 · Graphs and meshes

**Level 3 · noun.** Kernels on graphs and meshes replace Euclidean distance by the graph Laplacian; the mesh matrices here are the same ones the SPDE precision is built from.

**Key equations**
- Graph Laplacian: $\mat{L} = \mat{D} - \mat{A}$
- Heat kernel: $k(u, v) = [\exp(-t \mat{L})]_{uv}$

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 00 | Building graphs and graph kernels | noun | — | 2.16, kernel side | new | k-NN, radius, Gabriel, Delaunay graphs; heat, Matérn, diffusion, random-walk kernels |
| 01 | Mesh kernels from finite elements | noun | `laplacian_eigpairs` (setup) | — | exists K `graphs_and_spatial` | finite-element mass and stiffness matrices |

(tutorials-gp-kernellib-8)=
### Part 8 · Geostatistics

**Level 3 · noun.** Geostatistical practice describes spatial dependence by a variogram, and its kernels respect the sphere and anisotropy.

**Key equations**
- Variogram: $\gamma(\vect{h}) = \frac{1}{2} \mathbb{E}[(Z(\vect{x} + \vect{h}) - Z(\vect{x}))^2]$
- Geodesic RBF: $k(\vect{x}, \vect{x}\prime) = \sigma^2 \exp(-d_g(\vect{x}, \vect{x}\prime)^2 / 2\ell^2)$ with $d_g$ the geodesic distance

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 00 | Variograms, fitted and empirical | verb | — | — | new | empirical and fitted variograms |
| 01 | Great-circle and sphere kernels, anisotropy, tapering and localisation | noun | `GreatCircleExponential` (structure) | — | exists K `geo_kernels` | great-circle distance, anisotropy, tapering, localisation |

(tutorials-gp-kernellib-9)=
### Part 9 · Derivatives and vector fields

**Level 3 · noun.** Differentiating a kernel gives priors over derivatives and over vector fields with a built-in constraint.

**Key equations**
- Derivative kernel: $\mathrm{cov}(\partial f / \partial x_i, f(\vect{x}\prime)) = \partial k(\vect{x}, \vect{x}\prime) / \partial x_i$
- Operator-valued kernel: $\mat{K}(\vect{x}, \vect{x}\prime)$ takes values in $\mathcal{L}(\mathcal{Y}, \mathcal{Y})$, for function-valued outputs

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 00 | Derivative kernels and sensitivity | noun | — | — | new | cross-covariances of f and ∇f, sensitivity |
| 01 | Curl-free, divergence-free and Helmholtz kernels | adjective | — | 2.15 | new | curl-free, divergence-free, Helmholtz decomposition |

(tutorials-gp-kernellib-10)=
### Part 10 · Density

**Its own method, not a piece of a GP.** A kernel also defines a density estimate that smooths the data.

**Key equations**
- Kernel density estimate: $\hat{p}(\vect{x}) = \frac{1}{N h^d} \sum_i k((\vect{x} - \vect{x}_i)/h)$

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 00 | Kernel density estimation | — | — | — | new | bandwidth, kernel choice, density on a grid |

(tutorials-gp-gaussx)=
## gaussx: the Gaussian and its four forms as linear algebra (21 notebooks)

gaussx teaches the Gaussian itself, then the operators of each form in the same order as pyrox (moment, precision, spectral, state space), then the solvers for when no form is cheap and the inference mechanics built on top.

(tutorials-gp-gaussx-0)=
### Part 0 · Gaussian foundations: moment and precision (gaussx-infer, gaussx-linalg)

**Level 3 · verb.** Everything in the stack rests on the multivariate Gaussian, and its two parameterisations are dual: marginalising is a slice of Σ, conditioning a slice of Λ, and fusing evidence an addition of precisions.

**Key equations**
- Density: $\mathcal{N}(\vect{x}; \mu, \Sigma) = (2\pi)^{-d/2} |\Sigma|^{-1/2} \exp(-\frac{1}{2} (\vect{x} - \mu)^\top \Sigma^{-1} (\vect{x} - \mu))$
- Reparameterised sample: $\vect{x} = \mu + \mat{L}\varepsilon$, $\mat{L}\mat{L}^\top = \Sigma$, $\varepsilon \sim \mathcal{N}(\vect{0}, \mat{I})$
- KL: $\mathrm{KL}(p \Vert q) = \frac{1}{2} [\mathrm{tr}(\Sigma_q^{-1} \Sigma_p) + \Delta\mu^\top \Sigma_q^{-1} \Delta\mu - d + \log \frac{|\Sigma_q|}{|\Sigma_p|}]$
- Natural parameters: $\eta_1 = \Sigma^{-1}\mu$, $\eta_2 = -\frac{1}{2}\Sigma^{-1}$
- Schur conditional: $\mu_{a \mid b} = \mu_a + \Sigma_{ab} \Sigma_{bb}^{-1} (\vect{x}_b - \mu_b)$, $\Sigma_{a \mid b} = \Sigma_{aa} - \Sigma_{ab} \Sigma_{bb}^{-1} \Sigma_{ba}$
- Joseph form: $\mat{P}^+ = (\mat{I} - \mat{K}\mat{H}) \mat{P} (\mat{I} - \mat{K}\mat{H})^\top + \mat{K}\mat{R}\mat{K}^\top$

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 00 | The multivariate Gaussian: density, sampling, conditioning, quadratic forms and KL | verb | — | 0.1, 0.3 | port R `multivariate_gaussian`, R `gaussian_quantities` | density, three sampling routes, marginals, Schur conditioning; quadratic form, entropy, KL, expected log-likelihood |
| 01 | Parameterisations, Bayesian updates and the Schur complement | verb | `GaussianExpFam` (model) | 0.4, 0.6, 0.7 | port R `natural_parameters`, G `exponential_family`, R/G `bayesian_updates`, R/G `conditional_distributions`, G `sugar_ops` | moment against precision duality, damped update; precisions add, sequential equals batch; Schur complement, conditional variance, cov_transform |
| 02 | Sampling structured Gaussians and covariance updates | verb | — | 0.8, 0.5 | port R `structured_sampling`, R `joseph_form_update` | root dispatch on Diagonal, Kronecker, BlockDiag; four equivalent updates, float32 stress, PSD preservation |
| 03 | Numerics: Cholesky, differentiating a solve, jitter and stable distances | verb | `solve` (primitive) | 0.9, 0.10, 0.11, 0.12 | port R `cholesky_logdet_trace`, R/G `differentiating_solve`, R `numerical_stability`, R `stable_rbf_distances` | logdet A = 2 Σ log L_ii, trace, Hutchinson; implicit-function JVP, Jacobi's formula; jitter doubling, condition number; mixed precision, catastrophic cancellation |

(tutorials-gp-gaussx-1)=
### Part 1 · Operators of the moment form: dense, Kronecker and low rank (gaussx-linalg, gaussx-sketch)

**Level 3 · noun.** Structure in a covariance, Kronecker, low rank or masked, is kept as an operator so that solves, determinants and roots stay cheap.

**Key equations**
- Kronecker: Roth's lemma $(\mat{A} \otimes \mat{B}) \mathrm{vec}(\mat{X}) = \mathrm{vec}(\mat{B}\mat{X}\mat{A}^\top)$, and $\mat{A} \oplus \mat{B} = \mat{A} \otimes \mat{I} + \mat{I} \otimes \mat{B}$
- Kronecker eigendecomposition: $\mat{A} \otimes \mat{B} = (\mat{Q}_A \otimes \mat{Q}_B)(\Lambda_A \otimes \Lambda_B)(\mat{Q}_A \otimes \mat{Q}_B)^\top$
- Woodbury: $(\mat{A} + \mat{U}\mat{C}\mat{V})^{-1} = \mat{A}^{-1} - \mat{A}^{-1} \mat{U} (\mat{C}^{-1} + \mat{V}\mat{A}^{-1}\mat{U})^{-1} \mat{V}\mat{A}^{-1}$, and $|\mat{A} + \mat{U}\mat{C}\mat{V}| = |\mat{C}^{-1} + \mat{V}\mat{A}^{-1}\mat{U}| |\mat{C}| |\mat{A}|$

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 00 | Operators, tags and lazy algebra | mixed | `Kronecker` (structure) | 1.1, 1.2 | port G `operator_zoo`, G `basics`, R `lazy_algebra` | tags, isinstance dispatch, bring-your-own operator; Sum, Scaled, Product operators |
| 01 | Kronecker sums and eigendecompositions | noun | `Kronecker` (structure) | 1.3, 1.8 | port R, G `kronecker_eigen` | additive against superposed structure; Q_A ⊗ Q_B, Λ_A ⊗ Λ_B |
| 02 | Woodbury and masked operators | noun | `low_rank_plus_diag` (setup) | 1.9, 1.6 | port G `woodbury_solve`, R `masked_operator` | SMW identity, determinant lemma, the low-rank form; missing data on structured grids |
| 03 | Matrix-free operators and randomised linear algebra | noun | — | 1.13, 1.20 | port R `implicit_kernel` + new, on gaussx-sketch | nested vmap matvec, cross-kernel operator; randomised range finders, sketching |

(tutorials-gp-gaussx-2)=
### Part 2 · Operators of the precision form: banded and sparse (gaussx-linalg)

**Level 3 · noun.** A precision with local structure is banded or sparse, so it factorises cheaply, and the marginal variances it hides come back by selected inversion.

**Key equations**
- Block-tridiagonal factorisation: $\gmat{\Lambda} = \mat{U} \mat{D} \mat{U}^\top$ with $\mat{U}$ upper block-bidiagonal
- Selected inversion: the band of $\gmat{\Sigma} = \gmat{\Lambda}^{-1}$, including $\mathrm{diag}(\gmat{\Lambda}^{-1})$, without the dense inverse
- SPDE precision: $\gmat{\Lambda}_\alpha = \tau^2 \mat{K} (\tilde{\mat{C}}^{-1} \mat{K})^{\alpha - 1}$ with $\mat{K} = \kappa^2 \tilde{\mat{C}} + \mat{G}$, and $\kappa = \sqrt{2\nu}/\ell$

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 00 | Block-tridiagonal precisions, the UDL decomposition and selected inversion | noun | `selected_inverse` (primitive) | 1.5, 1.11 | port R `block_tridiag` + new, on `selected_inverse` | Markov precision, UDL of Λ; diag(Λ⁻¹) without the dense inverse |
| 01 | The SPDE precision of a Matérn field on grids and meshes | noun | `spde_precision` (setup) | — | new, on `spde_precision`, `spde_precision_grid`, `matern_spde_params` | Matérn parameters to (κ, τ, α), sparse precision |

(tutorials-gp-gaussx-3)=
### Part 3 · Operators of the spectral form: Toeplitz and circulant (gaussx-linalg)

**Level 3 · noun.** A stationary covariance on a regular grid is Toeplitz, and embedding it in a circulant lets the FFT do matvecs and draws in O(N log N).

**Key equations**
- Toeplitz: $T_{ij} = t_{i - j}$, with matvec $\mathrm{IFFT}(\hat{\vect{t}} \odot \mathrm{FFT}(\vect{v}))$ after circulant embedding
- Circulant: $\mat{C} = \mathcal{F}^{-1} \mathrm{diag}(\gvect{\gamma}) \mathcal{F}$, so $\mat{C}^{-1} = \mathcal{F}^{-1} \mathrm{diag}(1/\gvect{\gamma}) \mathcal{F}$ and $\log|\mat{C}| = \sum_k \log \gamma_k$
- Circulant embedding: a draw from $\mathcal{N}(\vect{0}, \mat{T})$ is the first $N$ entries of a draw from a nonnegative-definite circulant of size at least $2N - 2$

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 00 | Toeplitz and circulant operators: the FFT diagonalisation and circulant embedding | noun | `circulant_from_symbol` (setup) | 1.4 | port R `toeplitz` + new, on `circulant`, `circulant_from_symbol`, `toeplitz_sample` | T_ij = t_{i−j}, FFT matvec; exact on a periodic grid, exact draws by embedding |

(tutorials-gp-gaussx-4)=
### Part 4 · The state-space form: Kalman machinery (gaussx-infer)

**Level 3 · verb.** State-space models make temporal inference linear in time, and the bridge to the precision form shows the Kalman smoother as a banded Cholesky factorisation.

**Key equations**
- State-space model: $\vect{x}_{k+1} = \mat{A}_k \vect{x}_k + \vect{w}_k$, $\vect{y}_k = \mat{H}_k \vect{x}_k + \vect{v}_k$, $\vect{w}_k \sim \mathcal{N}(\vect{0}, \mat{Q}_k)$, $\vect{v}_k \sim \mathcal{N}(\vect{0}, \mat{R}_k)$
- Kalman predict: $\bar{\vect{x}} = \mat{A}\vect{x}$, $\bar{\mat{P}} = \mat{A}\mat{P}\mat{A}^\top + \mat{Q}$
- RTS smoother gain: $\mat{G}_k = \mat{P}_k \mat{A}_k^\top \bar{\mat{P}}_{k+1}^{-1}$
- Discrete Lyapunov: $\mat{P}_\infty = \mat{A}\mat{P}_\infty\mat{A}^\top + \mat{Q}$
- Banded joint precision: unrolling the chain gives a block-tridiagonal $\gmat{\Lambda}_{1:T}$ with diagonal blocks $\mat{Q}_{k-1}^{-1} + \mat{A}_k^\top \mat{Q}_k^{-1} \mat{A}_k$ and off-diagonal blocks $-\mat{A}_k^\top \mat{Q}_k^{-1}$
- Parallel scan: an associative operator on $(\mat{A}_k, \vect{b}_k)$ pairs, $O(\log N)$ depth
- Unscented transform: $2d + 1$ sigma points $\mu \pm [\sqrt{(d + \kappa) \Sigma}]_i$ propagated through $f$
- DARE: $\mat{P} = \mat{A}\mat{P}\mat{A}^\top + \mat{Q} - \mat{A}\mat{P}\mat{H}^\top (\mat{H}\mat{P}\mat{H}^\top + \mat{R})^{-1} \mat{H}\mat{P}\mat{A}^\top$

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 00 | Kalman filter, RTS smoother and state-space parameterisations | verb | `kalman_filter` (algorithm) | 8.1, 8.2, 8.3 | port G `kalman_filter` + new | predict, update, RTS smoother; pairwise marginals, sites, parameterisations |
| 01 | SDE autocovariance, process noise and the discrete Lyapunov solve | verb | — | 8.4, 8.5, 8.8, 1.10, 1.12 | new | LTI SDE autocovariance, process noise, linearised SDEs; A P Aᵀ lazily, stationary covariance of an LTI system |
| 02 | Parallel and square-root filters, and Kalman smoothing as banded Cholesky | adverb | `parallel_kalman_filter` (algorithm) | 8.14, 8.15, 8.17, 8.16 | port G `parallel_kalman` + new, on `udl_from_ssm_params`, `spingp_posterior` | parallel scan, square-root, mean-field filters; the state-space to precision bridge, filter equals factorisation |
| 03 | Nonlinear filters and steady state | adverb | — | 8.18–8.22, 8.25–8.27 | new | EKF, UKF, CKF, sigma points; infinite-horizon filter, DARE, K_∞ |

(tutorials-gp-gaussx-5)=
### Part 5 · When no form is cheap: iterative solvers and stochastic log-determinants (gaussx-linalg)

**Level 3 · adverb.** Without exploitable structure the covariance is used only through matvecs, and Krylov solvers with randomised trace estimates replace the factorisation.

**Key equations**
- Preconditioned CG: solve $\mat{M}^{-1} \mat{A}\vect{x} = \mat{M}^{-1}\vect{b}$ with $\mat{M} \approx \mat{A}$
- Hutchinson trace: $\mathrm{tr}(\mat{A}) \approx \frac{1}{m} \sum_{i=1}^m \vect{z}_i^\top \mat{A} \vect{z}_i$, $\vect{z}_i$ Rademacher, and stochastic Lanczos quadrature for $\log|\mat{A}|$

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 00 | Solver strategies and preconditioned CG | adverb | `CGSolver` (strategy) | 1.14, 1.18, 1.15, 1.16 | port G `solver_strategies`, G `solver_comparison` + new | dense, CG, Lanczos, AutoSolver, ComposedSolver; Nyström or pivoted-Cholesky preconditioner, batched matvecs |
| 01 | MINRES, stochastic log-determinants and matrix roots | adverb | — | 1.17, 1.19, 1.23, 1.21, 1.22 | new | indefinite symmetric systems, rectangular least squares; SLQ, joint inverse-quadratic and log-det; contour-integral roots, inverse roots |

(tutorials-gp-gaussx-6)=
### Part 6 · Inference mechanics (gaussx-infer)

**Level 3 · verb.** Non-Gaussian and sparse GP inference is built from a handful of Gaussian operations: integrate, linearise, take a Newton or natural step, and condition.

**Key equations**
- Gauss–Hermite: $\int g(z) \mathcal{N}(z; \mu, \sigma^2) \mathrm{d}z \approx \sum_i w_i g(\mu + \sqrt{2}\sigma \xi_i)$
- Statistical linear regression: moment matching of $\mathbb{E}[g(\vect{x})]$ and $\mathrm{Var}[g(\vect{x})]$ for $\vect{x} \sim \mathcal{N}(\mu, \Sigma)$, with Taylor-1 $g(\vect{x}) \approx g(\mu) + \nabla g(\mu)(\vect{x} - \mu)$
- Gauss–Newton: $\mat{H} \approx \mat{J}^\top \mat{R} \mat{J}$
- EP: cavity $q^{-i}(f_i) \propto q(f_i)/t_i(f_i)$ and a moment-matched site
- Natural-gradient VI: $\tilde{\nabla} \mathcal{L} = \mat{F}^{-1} \nabla \mathcal{L}$, with site update $\eta^{(t+1)} = (1 - \rho) \eta^{(t)} + \rho \hat{\eta}_{\mathrm{tilted}}$
- Matheron's rule: $f \mid \vect{y} \stackrel{d}{=} f + \mat{K}_* (\mat{K}_{XX} + \sigma^2 \mat{I})^{-1} (\vect{y} - f(\mat{X}) - \varepsilon)$

| # | Tutorial | Role | You call | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- | --- | --- |
| 00 | Integrators and statistical linear regression | verb | — | 6.2–6.4, 6.5, 10.1, 10.2 | new | Gauss–Hermite, Monte Carlo, unscented, Taylor, cubature; SLR, moment matching, uncertain inputs |
| 01 | Newton, GGN diagonals and EP from the cavity up | adverb | `GaussianSites` (model) | 6.11–6.13, 6.18 | port G `expectation_propagation` + new | Newton, GGN, Hutchinson Hessian diagonal; cavity, tilted, site update |
| 02 | Natural-gradient VI and SVGP as linear algebra | adverb | `damped_natural_update` (primitive) | 6.15, 5.6, 5.8 | port G `natural_gradient_vi`, G `sparse_variational_gp`, G `whitened_svgp` | Fisher preconditioning, CVI sites; whitening, collapsed bound, Q_XX |
| 03 | Matheron's rule and joint conditional sampling | verb | — | 9.4, 9.5 | new | prior draw plus update, shared Cholesky |

gaussx Parts 7 (Bayesian linear models) and 8 (covariances for assimilation) come from other master lists and are on [the Bayesian-NN page](#tutorials-bnn) and [the variational DA page](#tutorials-var).

(tutorials-gp-elsewhere)=
## Owned elsewhere (listed, not scoped)

- **pyrox-gauss** (in the pyrox repo): the `MultivariateNormal` distribution API [0.2], since those classes moved out of gaussx.
- **integrix**: Ψ-statistics and kernel expectations [10.6, 10.8], Bayesian quadrature [10.14].
- **filterax**: ensemble Kalman filters [8.23, 8.24], and the existing G `ensemble_kalman`.
- **pyrox-xtreme** (in the pyrox repo): spatial extremes [14.1–14.6], already under `docs/xtreme/tutorials/spatial_extremes/`.
- **research notebook**: convex and boundary-condition GPs [3.15, 3.16], PILCO forecasting [10.5], climate data loading [13.2], and the case studies 14.7–14.11, 14.13, 14.14, 14.17, 14.21, 14.22, 14.24.
- **Bayesian linear models master list**: Bayesian linear regression in precision form [11.2], G `numpyro_precision`.
- **Dropped**: mixture quantiles and rare-event integrators [10.10, 10.11], supervised GP-LVM [10.13].

(tutorials-gp-missing)=
## Missing (reported, not written)

- In pyrox: Student-t process [3.18], `GPEstimator` facade [3.7, pyrox#71 already open], deep GPs [5.21], online sparse GPs [5.20], convolutional GPs [5.22], `KalmanGuide` [8.13].
- In kernellib: the arc-cosine kernel [2.7], LogFalkon [5.18].
- Bridges with no code in the stack: a state-space approximation of non-rational kernels such as the RBF (Padé or Taylor expansion of the spectrum), and a Vecchia or nearest-neighbour precision approximation for irregular points in 2-D. Both would join pyrox Part 9.
