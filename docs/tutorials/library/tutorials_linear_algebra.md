---
title: "Numerical linear algebra: the tutorial map"
subtitle: "GeoStack · library tutorials · 22 December 2026"
short_title: "Linear algebra"
description: "The numerical linear algebra of the stack around one Gaussian log-density, whose two costly terms are a solve and a log-determinant: gaussx's own list of 48 notebooks in 17 chapters, each with its level, its role and what you call in it."
label: "tutorials-linalg"
date: "2026-12-22"
keywords: ["tutorials", "linear algebra", "gaussx", "sparse Cholesky", "GMRF", "sketching", "randomised SVD", "Lanczos", "Hutch++", "BayesCG", "state space"]
---

+++ {"part": "abstract"}

Almost everything numerical in the stack comes down to one Gaussian log-density, whose two costly terms are a solve and a log-determinant with one covariance.
This page follows that density through two tracks: the exact track keeps the covariance as an operator whose structure gives a cheap solve, and the products-only track sees it through matrix-vector products.
Then it lists gaussx's 48 notebooks, from the matrix inside a Gaussian to three geoscience applications.

+++

Each library's list was copied from its own contents page on 22 December 2026, so its chapters, numbers and tags are the ones you find there.
[Levels, roles and what you call](#library-tutorials-tags) says what the tags mean, and most of the text around the lists is from 8 December.
The list this page had before, with the key equations and the sources, is [in the history](https://github.com/jejjohnson/geostack/blob/e27578d/docs/tutorials/library/tutorials_linear_algebra.md).

Ownership notes.

- gaussx is three packages in a chain: gaussx-sketch (random sketches and randomised factorisations) imports neither of the others, gaussx-linalg (operators, primitives, solver strategies, preconditioners, sparse Cholesky) imports gaussx-sketch, and gaussx-infer (Gaussians, GP and state-space recipes, quadrature, ensembles, Laplace) imports gaussx-linalg.
- The NumPyro distributions (`MultivariateNormal`, `MultivariateNormalPrecision`, `MarkovGaussian`, the `LGSSM` family) moved to pyrox-gauss; `gaussx` raises an error that says so, and no chapter teaches them.
- filterax's ensemble primitives are thin wrappers of gaussx-infer's functions of the same names, so the ensemble Kalman analyses are taught in filterax and listed under [Owned elsewhere](#tutorials-linalg-elsewhere); the algebra they rest on (low rank and Woodbury) is gaussx chapters [2](#tutorials-linalg-gaussx-2) and [5](#tutorials-linalg-gaussx-5).

(tutorials-linalg-frame)=
## One density, two costly terms

A Gaussian process likelihood, a Kalman update, a 4D-Var analysis, a Laplace approximation and a retrieval all evaluate, or differentiate, one log-density,

$$
\log \mathcal{N}(\vect{y}; \gvect{\mu}, \gmat{\Sigma}) = -\frac{1}{2} (\vect{y} - \gvect{\mu})^\top \gmat{\Sigma}^{-1} (\vect{y} - \gvect{\mu}) - \frac{1}{2} \log \det \gmat{\Sigma} - \frac{N}{2} \log 2\pi
$$ (eq-linalg-one-density)

where $\vect{y} \in \mathbb{R}^{N}$ is the observation, $\gvect{\mu} \in \mathbb{R}^{N}$ the mean and $\gmat{\Sigma} \in \mathbb{R}^{N \times N}$ the covariance.
Its two costly terms are a solve, $\gmat{\Sigma}^{-1} (\vect{y} - \gvect{\mu})$, and a log-determinant, $\log \det \gmat{\Sigma}$; written densely each costs $O(N^3)$.
gaussx keeps $\gmat{\Sigma}$ as a lineax operator whose type carries its structure, dispatches both terms on that type, and builds conditioning, KL divergences, filters, quadrature and the other recipes on top, so they inherit whatever path the structure allows.
Each step of this page changes one thing about how $\gmat{\Sigma}$ is known.

| Step | What changes | Examples | Owner |
| --- | --- | --- | --- |
| Structure, exactly | Σ is an operator whose type gives its solve and log-det | general sparse, intrinsic and constrained precisions | [gaussx chapter 6](#tutorials-linalg-gaussx-6) |
| Structure in time | Σ is a Markov chain unrolled | path draws, interpolation, exact discretisation | [gaussx chapter 13](#tutorials-linalg-gaussx-13) |
| Products, compressed | a random low-rank stand-in for Σ | sketches, range finder, Nyström, CUR | gaussx chapters [10](#tutorials-linalg-gaussx-10) and [11](#tutorials-linalg-gaussx-11) |
| Products only | Σ is seen through v ↦ Σv | eigenpairs, f(A)v, traces and diagonals with error bars | [gaussx chapter 9](#tutorials-linalg-gaussx-9) |
| The solver's own error | the solve returns a Gaussian | BayesCG | [gaussx chapter 8](#tutorials-linalg-gaussx-8) |
| A recipe at scale | what is built on the density | prediction caches, stochastic predictive variances | [gaussx chapter 9](#tutorials-linalg-gaussx-9) |

After the foundations the page splits into two tracks that answer different questions, and most real problems use both.

| | Exact structure | Products only |
| --- | --- | --- |
| What it needs | the operator's type | a matvec v ↦ Σv |
| Cost set by | the structure (factor sizes, bandwidth, fill-in) | iterations times the cost of a matvec |
| What it returns | the answer, to round-off | an iterate or an estimate, with its error |
| Package | gaussx-linalg operators and primitives | gaussx-linalg strategies, gaussx-sketch |
| Typical geoscience job | a GP on a regular grid, a Markov chain in time, a GMRF on a mesh | EOFs of a long record, a Hessian's leading modes, a posterior variance map |

The exact track here is gaussx chapters [6](#tutorials-linalg-gaussx-6) and [13](#tutorials-linalg-gaussx-13); the products-only track is gaussx chapters [8](#tutorials-linalg-gaussx-8) to [11](#tutorials-linalg-gaussx-11); [gaussx chapter 9](#tutorials-linalg-gaussx-9) takes either.
The parts are taught in that order, exact first, and each builds only on the parts before it and on gaussx chapters [2](#tutorials-linalg-gaussx-2), [3](#tutorials-linalg-gaussx-3), [5](#tutorials-linalg-gaussx-5) to [9](#tutorials-linalg-gaussx-9) and [13](#tutorials-linalg-gaussx-13): sketching (gaussx chapters [10](#tutorials-linalg-gaussx-10) and [11](#tutorials-linalg-gaussx-11)) needs gaussx chapters [2](#tutorials-linalg-gaussx-2), [3](#tutorials-linalg-gaussx-3) and [5](#tutorials-linalg-gaussx-5), sparse and intrinsic precisions ([gaussx chapter 6](#tutorials-linalg-gaussx-6)) need [gaussx chapter 6](#tutorials-linalg-gaussx-6), and state space beyond the filter ([gaussx chapter 13](#tutorials-linalg-gaussx-13)) needs [gaussx chapter 13](#tutorials-linalg-gaussx-13).

**Why the two tracks meet.** A preconditioner is the exact track serving the matrix-free one: a Nyström factor from a sketch, a pivoted Cholesky, a fast diagonalisation of a nearby operator or a V-cycle stands in for $\gmat{\Sigma}^{-1}$ inside CG. A structured operator is the matrix-free track's best friend for the same reason: its matvec is cheap, so an iterative solve on a sum of structured pieces costs little even when the sum itself has no exact path.

**Geoscience reading.** A background covariance in data assimilation is the same object as a GP prior, a streamfunction inversion is the same solve as the posterior mean of an SPDE field, and a satellite retrieval's averaging kernel is the same Schur complement as a GP's posterior covariance, which is why one library serves all three.

(tutorials-linalg-gaussx)=
## gaussx: Linear algebra tutorials (48 notebooks)

These are gaussx's own chapters and notebooks, with gaussx's numbers, so 1.1 is the same notebook here and there.
[gaussx's page](https://jejjohnson.github.io/gaussx/tutorials/) is the source: it also gives each chapter's objectives and equations, and lists what has to be built first.

:::{dropdown} The contents as a tree
```text
L1    sentence                Gaussians and their matrices (48)
                              ├── I · One Gaussian, five questions (11): what do you need from a covariance?
L1    sentence                │   ├── 1  The matrix inside
L2  ◐ verb         primitive  │   │   ├── 1.1  One log-density, and where the time goes
L2  ○ noun         primitive  │   │   └── 1.2  Five questions, and why none of them is "invert it"
L2    noun                    │   ├── 2  A matrix is something you multiply by: lineax
L3  ◐ noun         setup      │   │   ├── 2.1  An operator, not an array: diagonals, blocks, Jacobians, functions
L3  ◐ adjective    primitive  │   │   ├── 2.2  Say what you know: tags, and one solve that picks the algorithm
L3  ◐ verb         primitive  │   │   ├── 2.3  Differentiate the answer, not the algorithm
L3  ○ noun                    │   │   └── 2.4  Write your own operator, and what gaussx adds
L2    verb                    │   ├── 3  The Gaussian as algebra
L3  ◐ verb         primitive  │   │   ├── 3.1  Marginalise and condition: the Schur complement
L3  ✓ verb         model      │   │   ├── 3.2  Fuse evidence: natural parameters simply add
L3  ◐ verb         primitive  │   │   └── 3.3  What did you learn? Entropy, KL, degrees of freedom
L2    adverb                  │   └── 4  On a real computer
L3  ○ adverb       primitive  │       ├── 4.1  When Cholesky fails: conditioning and jitter
L3  ○ adverb       primitive  │       └── 4.2  Half the digits: what float32 breaks, and how to keep it
                              ├── II · Exact (11): what does the matrix know about itself?
L2    adjective               │   ├── 5  It is made of small pieces
L3  ✓ noun         structure  │   │   ├── 5.1  Products: Kronecker
L3  ○ noun         structure  │   │   ├── 5.2  Sums of products: noise, grid Laplacians, two terms at once
L3  ✓ noun         setup      │   │   └── 5.3  Simple plus a few directions: Woodbury
L2    adjective               │   ├── 6  It only knows its neighbours
L3  ○ noun         structure  │   │   ├── 6.1  A chain: tridiagonal and block-tridiagonal
L3  ○ verb         primitive  │   │   ├── 6.2  Any graph: sparse Cholesky, analyse once and factor often
L3  ○ verb         primitive  │   │   ├── 6.3  Variances without the inverse: selected inversion
L3  ○ adjective    model      │   │   ├── 6.4  Singular on purpose: grounding, and counting trees
L3  ○ verb         primitive  │   │   └── 6.5  Fix part of the answer: known values and constraints
L2    adjective               │   └── 7  It is the same everywhere
L3  ○ noun         structure  │       ├── 7.1  Toeplitz and circulant: solve and draw by FFT
L3  ○ verb         structure  │       ├── 7.2  Diagonalise once, then take any function of it
L3  ○ noun         structure  │       └── 7.3  Almost regular: masks, holes and interpolation
                              ├── III · Products only: the black box (9): what if all you can do is multiply?
L2    adverb                  │   ├── 8  Solve
L3  ◐ adverb       strategy   │   │   ├── 8.1  Conjugate gradients: how many steps, and many right-hand sides at once
L3  ◐ adverb       strategy   │   │   ├── 8.2  Preconditioners: solve an easier problem first
L3  ○ adverb       strategy   │   │   ├── 8.3  Not positive, not square: MINRES and LSMR
L3  ○ adverb       strategy   │   │   ├── 8.4  Coarse to fine: multigrid
L3  ○ adverb       strategy   │   │   └── 8.5  How wrong is the answer? BayesCG
L2    adverb                  │   └── 9  The other four questions
L3  ○ verb         primitive  │       ├── 9.1  Traces and diagonals from random probes, with error bars
L3  ◐ adverb       strategy   │       ├── 9.2  BBMM: solve, log-determinant and gradient from one run of CG
L3  ○ verb         primitive  │       ├── 9.3  Draws without a square root
L3  ○ verb         primitive  │       └── 9.4  A few eigenvectors: the directions that matter
                              ├── IV · Sketches (5): what if it is too big to keep?
L2    adverb                  │   ├── 10 Shrink the problem
L3  ○ noun         structure  │   │   ├── 10.1 A random matrix that keeps lengths
L3  ○ adverb       strategy   │   │   └── 10.2 Tall least squares: sketch and solve, or sketch and precondition
L2    noun                    │   └── 11 Shrink the matrix
L3  ○ verb         primitive  │       ├── 11.1 Randomised SVD: the patterns in a long record
L3  ○ noun         primitive  │       ├── 11.2 Nyström and pivoted Cholesky: a covariance from a few columns
L3  ○ verb         primitive  │       └── 11.3 Keep real columns: which stations tell you the rest?
                              ├── V · Move it (9): where does the covariance go next?
L2    verb                    │   ├── 12 Through a function
L3  ✓ adverb       strategy   │   │   ├── 12.1 Forward: linearise, sigma points, quadrature, Monte Carlo
L3  ○ verb         setup      │   │   └── 12.2 Backward: Gauss–Newton, and the posterior it leaves
L2    verb                    │   ├── 13 Through time
L3  ✓ verb         algorithm  │   │   ├── 13.1 Push, fuse, repeat: the Kalman filter and smoother
L3  ◐ noun         structure  │   │   ├── 13.2 The whole chain as one sparse matrix
L3  ○ adverb       primitive  │   │   ├── 13.3 Keep it positive: square-root filters
L3  ✓ adverb       algorithm  │   │   ├── 13.4 All times at once: the parallel filter
L3  ○ adverb       algorithm  │   │   ├── 13.5 When the gain settles: the steady state, by doubling
L3  ○ verb         primitive  │   │   └── 13.6 Between observations: discretise, interpolate, draw paths
L2    noun                    │   └── 14 From samples
L3  ◐ noun         setup      │       └── 14.1 A covariance from a few members: low rank and shrinkage
                              └── VI · Put it to work (3)
L1  ○ sentence     model          ├── 15 Land:       15.1 Filling the gaps in a gridded record
L1  ○ sentence     algorithm      ├── 16 Atmosphere: 16.1 An analysis with a million unknowns
L1  ○ sentence     primitive      └── 17 Ocean:      17.1 Patterns in a record too big for memory
```
:::

### Part I · One Gaussian, five questions

*What do you need from a covariance?*

(tutorials-linalg-gaussx-1)=
#### 1 · The matrix inside

**Level 1 · sentence.** The whole question on one Gaussian: what you ask of its matrix, and what each answer costs. [The chapter in gaussx](https://jejjohnson.github.io/gaussx/tutorials/#gx-ch1).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 1.1 | One log-density, and where the time goes | verb | `gaussian_log_prob` (primitive) | a joint score against one score per town, the solve and the log-determinant, time and memory against $N$ | exists in part, quickstart, sugar operations + new |
| 1.2 | Five questions, and why none of them is "invert it" | noun | `solve` (primitive) | solve, log-determinant, square root, diagonal and eigenvectors, each with and without the inverse | new, on `solve`, `logdet`, `cholesky`, `diag_inv`, `eig` |

(tutorials-linalg-gaussx-2)=
#### 2 · A matrix is something you multiply by

**Level 2 · noun.** The operator, which is what every later chapter acts on. [The chapter in gaussx](https://jejjohnson.github.io/gaussx/tutorials/#gx-ch2).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 2.1 | An operator, not an array: diagonals, blocks, Jacobians, functions | noun | `as_linear_operator` (setup) | one interface for a table, a rule and a derivative, lazy sums and products, memory against a dense array | exists in part, basics, operator zoo + new, on `as_linear_operator`, `BlockDiag` |
| 2.2 | Say what you know: tags, and one solve that picks the algorithm | adjective | `linear_solve` (primitive) | a tag as a promise, what a false one does, the solver as an argument | exists in part, solver strategies + new, on `linear_solve`, `AutoSolver`, `LineaxSolver` |
| 2.3 | Differentiate the answer, not the algorithm | verb | `logdet` (primitive) | implicit gradients, the log-determinant and its inverse, repeated eigenvalues, memory against unrolling | exists in part, differentiating through solve + new, on `logdet`, `matrix_function` |
| 2.4 | Write your own operator, and what gaussx adds | noun | — | the methods lineax asks for, telling it which properties hold, checking against a dense copy, where a fast path goes | new, on `lineax.AbstractLinearOperator` |

(tutorials-linalg-gaussx-3)=
#### 3 · The Gaussian as algebra

**Level 2 · verb.** What you do with Gaussians: condition, fuse and compare. [The chapter in gaussx](https://jejjohnson.github.io/gaussx/tutorials/#gx-ch3).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 3.1 | Marginalise and condition: the Schur complement | verb | `conditional` (primitive) | blocks of a joint Gaussian, prediction as conditioning, cheap and expensive directions in each form | exists in part, conditional distributions + new, on `conditional`, `condition_linear`, `schur_complement` |
| 3.2 | Fuse evidence: natural parameters simply add | verb | `GaussianExpFam` (model) | one observation at a time against all at once, the same answer in any order, moments against natural parameters | exists, Bayesian updates, exponential family |
| 3.3 | What did you learn? Entropy, KL, degrees of freedom | verb | `gaussian_kl` (primitive) | entropy before and after, the averaging kernel of a satellite retrieval, where to put the next instrument | exists in part, sugar operations + new, on `gaussian_kl`, `information_diagnostics` |

(tutorials-linalg-gaussx-4)=
#### 4 · On a real computer

**Level 2 · adverb.** How exactly any of it is carried out, in the digits a computer has. [The chapter in gaussx](https://jejjohnson.github.io/gaussx/tutorials/#gx-ch4).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 4.1 | When Cholesky fails: conditioning and jitter | adverb | `safe_cholesky` (primitive) | smooth kernels and close points, where the negative pivot comes from, jitter against noise, what it costs the fit | new, on `safe_cholesky`, `add_jitter`, `symmetrize` |
| 4.2 | Half the digits: what float32 breaks, and how to keep it | adverb | `stable_squared_distances` (primitive) | distances, log-determinants and subtractions in float32, reachable tolerances, mixed precision | new, on `stable_squared_distances`, `joseph_update`, `linear_solve_with_info` |

### Part II · Exact

*What does the matrix know about itself?*

(tutorials-linalg-gaussx-5)=
#### 5 · It is made of small pieces

**Level 2 · adjective.** A property of the matrix: it splits into small factors, or is something simple plus a few directions. [The chapter in gaussx](https://jejjohnson.github.io/gaussx/tutorials/#gx-ch5).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 5.1 | Products: Kronecker | noun | `Kronecker` (structure) | rows then columns, factors of factors, eigenvectors per axis, what one missing cell does | exists, Kronecker eigendecomposition |
| 5.2 | Sums of products: noise, grid Laplacians, two terms at once | noun | `KroneckerSum` (structure) | noise on a grid, a heat equation on a map, whitening by one term and diagonalising the other, why a third term is harder | new, on `KroneckerSum`, `SumOfKroneckers`, `is_eigen_reducible` |
| 5.3 | Simple plus a few directions: Woodbury | noun | `low_rank_plus_diag` (setup) | a small matrix that does the work, few observations against few unknowns, when the formula loses digits | exists, Woodbury solve |

(tutorials-linalg-gaussx-6)=
#### 6 · It only knows its neighbours

**Level 2 · adjective.** A property of the precision: it is sparse, because each unknown is linked only to its neighbours. [The chapter in gaussx](https://jejjohnson.github.io/gaussx/tutorials/#gx-ch6).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 6.1 | A chain: tridiagonal and block-tridiagonal | noun | `BlockTriDiag` (structure) | a random walk as a matrix, the factor as a loop in time, the Thomas algorithm, blocks for a state with several parts | new, on `BlockTriDiag`, `tridiagonal_solve`, `rw1_structure` |
| 6.2 | Any graph: sparse Cholesky, analyse once and factor often | verb | `sparse_cholesky` (primitive) | fill-in, good and bad orderings, one symbolic step for many parameter values, gradients | new, on `SparseOperator`, `symbolic_cholesky`, `sparse_cholesky` |
| 6.3 | Variances without the inverse: selected inversion | verb | `selected_inverse` (primitive) | error bars on a whole map, one sweep against $N$ solves, the same sweep as a gradient | new, on `diag_inv`, `selected_inverse`, `SparseCholeskyFactor` |
| 6.4 | Singular on purpose: grounding, and counting trees | adjective | `IntrinsicGMRF` (model) | a field with a free level, pinning one node per island, the pseudo-determinant and the number of spanning trees | new, on `pseudo_logdet`, `besag_structure`, `IntrinsicGMRF` |
| 6.5 | Fix part of the answer: known values and constraints | verb | `solve_with_known_values` (primitive) | a coastline with given values, a mask that can change inside a compiled function, a sum that must be zero | new, on `solve_with_known_values`, `CapacitanceSolver`, `ConstrainedGMRF` |

(tutorials-linalg-gaussx-7)=
#### 7 · It is the same everywhere

**Level 2 · adjective.** A property of the matrix: it is stationary, the same from every point. [The chapter in gaussx](https://jejjohnson.github.io/gaussx/tutorials/#gx-ch7).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 7.1 | Toeplitz and circulant: solve and draw by FFT | noun | `Toeplitz` (structure) | a circle against a line, embedding one in the other, exact draws, a circulant preconditioner | new, on `circulant`, `Toeplitz`, `toeplitz_sample` |
| 7.2 | Diagonalise once, then take any function of it | verb | `DiagonalizedOperator` (structure) | roots, inverses and heat flow from one eigenbasis, fractional powers, boundary conditions as a choice of wave | new, on `DiagonalizedOperator`, `SpectralFunction`, `spde_precision_grid` |
| 7.3 | Almost regular: masks, holes and interpolation | noun | `MaskedOperator` (structure) | a land mask, an orbit between the grid lines, what stays exact and what becomes iterative | new, on `MaskedOperator`, `InterpolatedOperator`, `create_grid` |

### Part III · Products only: the black box

*What if all you can do is multiply?*

(tutorials-linalg-gaussx-8)=
#### 8 · Solve

**Level 2 · adverb.** How a solve is done when you can only multiply. [The chapter in gaussx](https://jejjohnson.github.io/gaussx/tutorials/#gx-ch8).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 8.1 | Conjugate gradients: how many steps, and many right-hand sides at once | adverb | `CGSolver` (strategy) | a bowl and its directions, clusters of eigenvalues, tolerances, blocks of vectors on a graphics card | exists in part, solver comparison + new, on `CGSolver`, `linear_solve_with_info` |
| 8.2 | Preconditioners: solve an easier problem first | adverb | `NystromPreconditioner` (strategy) | diagonal, partial Cholesky and Nyström, noise that differs per point, the cost of building one against the steps it saves | exists in part, solver strategies + new, on `PartialCholeskyPreconditioner`, `NystromPreconditioner` |
| 8.3 | Not positive, not square: MINRES and LSMR | adverb | `MINRESSolver` (strategy) | a constrained problem with a negative side, a tall regression, damping as a prior | new, on `MINRESSolver`, `LSMRSolver` |
| 8.4 | Coarse to fine: multigrid | adverb | `MultigridSolver` (strategy) | rough and smooth errors, a hierarchy of grids, steps that stop growing with the grid, as a preconditioner | new, on `MultigridSolver`, `galerkin_levels` |
| 8.5 | How wrong is the answer? BayesCG | adverb | `BayesCGSolver` (strategy) | a prior over the solution, the posterior after a few steps, whether its error bars can be trusted | new, on `bayes_cg`, `BayesCGSolver` |

(tutorials-linalg-gaussx-9)=
#### 9 · The other four questions

**Level 2 · adverb.** How the other four questions are answered when you can only multiply. [The chapter in gaussx](https://jejjohnson.github.io/gaussx/tutorials/#gx-ch9).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 9.1 | Traces and diagonals from random probes, with error bars | verb | `trace_with_info` (primitive) | random signs against Gaussians, the standard error, probing until it is small enough, Hutch++ | new, on `trace_with_info`, `diag_with_info`, `trace_and_diag` |
| 9.2 | BBMM: solve, log-determinant and gradient from one run of CG | adverb | `BBMMSolver` (strategy) | the steps of a solve as a Lanczos matrix, a preconditioner for both terms, a control variate for the gradient, when sharing pays | exists in part, solver strategies + new, on `inv_quad_logdet`, `BBMMSolver`, `SLQLogdet` |
| 9.3 | Draws without a square root | verb | `sqrt_matmul` (primitive) | Lanczos, a contour integral, perturb and solve, which one suits a covariance and which a precision | new, on `matrix_function`, `sqrt_matmul`, `GaussianMRF` |
| 9.4 | A few eigenvectors: the directions that matter | verb | `eig_with_info` (primitive) | Lanczos and its residuals, repeated eigenvalues on a square map, starting again after a breakdown, a second matrix in the problem | new, on `eig_with_info`, `eigh_generalized` |

### Part IV · Sketches

*What if it is too big to keep?*

(tutorials-linalg-gaussx-10)=
#### 10 · Shrink the problem

**Level 2 · adverb.** How a large problem is solved through a small random copy of it. [The chapter in gaussx](https://jejjohnson.github.io/gaussx/tutorials/#gx-ch10).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 10.1 | A random matrix that keeps lengths | noun | `GaussianSketch` (structure) | how many rows, Gaussian, sparse and Hadamard sketches, why picking rows at random can fail | new, on `GaussianSketch`, `SparseSignSketch`, `SRHTSketch`, `RowSamplingSketch` |
| 10.2 | Tall least squares: sketch and solve, or sketch and precondition | adverb | `SketchAndPrecondLSMR` (strategy) | a quick answer and its error, a few steps to full accuracy, a trend fitted at every station | new, on `sketch_and_solve`, `SketchAndPrecondLSMR` |

(tutorials-linalg-gaussx-11)=
#### 11 · Shrink the matrix

**Level 2 · noun.** A smaller matrix that stands in for the one you have. [The chapter in gaussx](https://jejjohnson.github.io/gaussx/tutorials/#gx-ch11).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 11.1 | Randomised SVD: the patterns in a long record | verb | `randomized_svd` (primitive) | a few extra columns, power iterations when the patterns fade slowly, passes over the data, error against rank | new, on `range_finder`, `randomized_svd`, `randomized_eigh` |
| 11.2 | Nyström and pivoted Cholesky: a covariance from a few columns | noun | `randomized_nystrom` (primitive) | random mixtures against chosen columns, the error as a covariance itself, adding the diagonal back | new, on `randomized_nystrom`, `rp_cholesky` |
| 11.3 | Keep real columns: which stations tell you the rest? | verb | `column_id` (primitive) | a network thinned to its useful members, weights to rebuild the others, columns and rows together | new, on `column_id`, `cur` |

### Part V · Move it

*Where does the covariance go next?*

(tutorials-linalg-gaussx-12)=
#### 12 · Through a function

**Level 2 · verb.** Push a Gaussian through a function, and pull an observation back. [The chapter in gaussx](https://jejjohnson.github.io/gaussx/tutorials/#gx-ch12).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 12.1 | Forward: linearise, sigma points, quadrature, Monte Carlo | adverb | `TaylorIntegrator` (strategy) | one curve and four rules, points against dimension, skewed outputs | exists, uncertainty propagation |
| 12.2 | Backward: Gauss–Newton, and the posterior it leaves | verb | `gauss_newton_operator` (setup) | Jacobian products both ways, conjugate gradients inside a Newton step, the curvature that was dropped, error bars by probing | new, on `gauss_newton_operator`, `hessian_operator`, `diag_inv_with_info` |

(tutorials-linalg-gaussx-13)=
#### 13 · Through time

**Level 2 · verb.** Push and fuse a Gaussian again and again along a chain. [The chapter in gaussx](https://jejjohnson.github.io/gaussx/tutorials/#gx-ch13).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 13.1 | Push, fuse, repeat: the Kalman filter and smoother | verb | `kalman_filter` (algorithm) | predict and update as two rules from chapter 3, missing observations, the likelihood on the way | exists, Kalman filter |
| 13.2 | The whole chain as one sparse matrix | noun | `BlockTriDiag` (structure) | the precision of a whole path, the filter as a block Cholesky, the smoother as the way back | exists in part, parallel Kalman filter + new, on `spingp_posterior`, `ssm_to_naturals`, `BlockTriDiag` |
| 13.3 | Keep it positive: square-root filters | adverb | `sqrt_kalman_update` (primitive) | where a covariance turns negative, stacking factors and one QR, float32 over a long record | new, on `sqrt_kalman_predict`, `sqrt_kalman_update`, `sqrt_rts_step` |
| 13.4 | All times at once: the parallel filter | adverb | `parallel_kalman_filter` (algorithm) | an associative rule, a tree instead of a chain, total work against waiting time | exists, parallel Kalman filter |
| 13.5 | When the gain settles: the steady state, by doubling | adverb | `infinite_horizon_filter` (algorithm) | a gain that stops changing, reaching it in a few doublings, filtering with a constant gain, gradients through a fixed point | new, on `dare`, `infinite_horizon_filter` |
| 13.6 | Between observations: discretise, interpolate, draw paths | verb | `rts_interpolate` (primitive) | uneven time steps, a stiff equation, the state at any time, whole paths and not only error bars | new, on `discretize_mfd`, `rts_interpolate`, `rts_sample` |

(tutorials-linalg-gaussx-14)=
#### 14 · From samples

**Level 2 · noun.** A covariance that comes from a few samples. [The chapter in gaussx](https://jejjohnson.github.io/gaussx/tutorials/#gx-ch14).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 14.1 | A covariance from a few members: low rank and shrinkage | noun | `ensemble_covariance` (setup) | rank and null space, accidental links, the best amount of shrinking, a solve that never forms the matrix | exists in part, ensemble Kalman filter + new, on `ensemble_covariance`, `ledoit_wolf_shrinkage` |

### Part VI · Put it to work

*Which of the five questions does your problem ask?*

(tutorials-linalg-gaussx-15)=
#### 15 · Land

**Level 1 · sentence.** The whole method on one land record, with the structure in the precision. [The chapter in gaussx](https://jejjohnson.github.io/gaussx/tutorials/#gx-ch15).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 15.1 | Filling the gaps in a gridded record | sentence | `GaussianMRF` (model) | a precision from a grid, clouds as missing rows, exact gradients, an error bar per cell, a check on hidden cells | new, on `spde_precision`, `sparse_cholesky`, `GaussianMRF` |

(tutorials-linalg-gaussx-16)=
#### 16 · Atmosphere

**Level 1 · sentence.** The whole method on one atmospheric analysis, with only products. [The chapter in gaussx](https://jejjohnson.github.io/gaussx/tutorials/#gx-ch16).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 16.1 | An analysis with a million unknowns | sentence | `linear_gaussian_update` (algorithm) | a covariance as a smoother, a solve among the observations, steps with and without a preconditioner, draws of the analysis | new, on `linear_gaussian_update`, `CGSolver`, `Kronecker` |

(tutorials-linalg-gaussx-17)=
#### 17 · Ocean

**Level 1 · sentence.** The whole method on one ocean record, with a random summary of it. [The chapter in gaussx](https://jejjohnson.github.io/gaussx/tutorials/#gx-ch17).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 17.1 | Patterns in a record too big for memory | sentence | `randomized_svd` (primitive) | an operator over files, passes over the data, variance explained, real stations that stand for the rest | new, on `as_linear_operator`, `randomized_svd`, `column_id` |

(tutorials-linalg-elsewhere)=
## Owned elsewhere

- **filterax**: the ensemble Kalman analyses of gaussx-infer (`ensemble_covariance`, `ensemble_cross_covariance`, `ensemble_kalman_gain`, `localized_kalman_gain`, `ledoit_wolf_shrinkage`, `enkf_analysis`, `etkf_analysis`, `etkf_transform`, `ensemble_rts_step`, `inflate_multiplicative`, `inflate_rtps`, `inflate_rtpp`, `eki_step`, `tikhonov_augment`, `discrepancy_step_size`) are taught through filterax's wrappers of the same names, in filterax [Parts 1 to 5](#tutorials-filter-filterax-1); G `ensemble_kalman` is ported to filterax Part 12.00.
- **pyrox, as GP models**: LOVE and leave-one-out (`love_cache`, `love_variance`, `leave_one_out_cv`) in pyrox GP 8.3 and 17.1 (port G `love_crossval`); Kronecker GPs (`kronecker_mll`, `kronecker_posterior_predictive`) in pyrox GP 3.3 and 3.4 (port G `gp_2d_grid`, G `structured_gp`); OILMM (`oilmm_project`, `oilmm_back_project`) in pyrox GP 15.2; uncertain inputs in pyrox GP 14.1 (port G `uncertainty_propagation`). All on [the GP page](#tutorials-gp-pyrox).
- **pyrox, the SDE kernel algebra**: `SumSDE`, `ProductSDE`, `PeriodicSDE`, `QuasiPeriodicSDE`, `CosineSDE` and `ConstantSDE` in pyrox GP 6.1 Matérn and the SDE kernel zoo (exists P `ssm/markov_gp_sde_kernels`).
- **pyrox-gauss**: the NumPyro distributions that moved out of gaussx.

(tutorials-linalg-missing)=
## Missing

Reported, not written; nothing exported by the three packages at `3936379` implements these, and [gaussx's build list](https://jejjohnson.github.io/gaussx/tutorials/) is newer.

- Hierarchical-matrix operators (HODLR or H-matrices) for kernel matrices of scattered points in two and three dimensions, the exact-track route for irregular station networks.
- A fill-reducing ordering sparser than RCM without `scikit-sparse`: AMD needs CHOLMOD, and nested dissection, which the `symbolic_cholesky` docstring names as much sparser on 2-D meshes, is not offered.
- A Vecchia or nearest-neighbour precision for irregular points, already listed as missing on [the GP page](#tutorials-gp-missing); the `_predictive_variance` module docstring names a Vecchia precision as a case for `selected_inverse`, but gaussx does not build one.
- Algebraic multigrid from an operator alone: `galerkin_levels` needs the caller's prolongations, so it is listed on [the PDE page](#tutorials-pde-missing) with the elliptic solves.
