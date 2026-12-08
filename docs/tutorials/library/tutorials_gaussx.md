---
title: "gaussx: the tutorial master list"
subtitle: "GeoStack · library tutorials · 8 December 2026"
short_title: "gaussx"
description: "The whole gaussx curriculum, organised around one Gaussian log-density whose two costly terms are a solve and a log-determinant: the 48 notebooks already placed by the GP, Bayesian-NN and variational DA pages, and 28 new ones on sketching, sparse and intrinsic precisions, elliptic solves, matrix functions and estimates, BayesCG, GP predictions, state space, latent Gaussian models and retrievals."
label: "tutorials-gaussx"
date: "2026-12-08"
keywords: ["tutorials", "gaussx", "gaussx-sketch", "gaussx-linalg", "gaussx-infer", "structured linear algebra", "sketching", "GMRF", "multigrid", "BayesCG", "Laplace", "retrieval"]
---

+++ {"part": "abstract"}

Almost everything gaussx does serves one Gaussian log-density, whose two costly terms are a solve and a log-determinant with one covariance.
This page is the full gaussx curriculum, from that density to the recipes built on it, in two tracks: the exact track keeps the covariance as an operator whose structure gives a cheap solve, and the matrix-free track sees it only through products, by iteration, random sketches and stochastic estimates.
Parts 0 to 8 (48 notebooks) were placed by the Gaussian-process, Bayesian-NN and variational DA pages and appear here as stubs that link to their tables.
Parts 9 to 17 (28 notebooks) are new: they teach the public names that no subject list reached, chiefly all of gaussx-sketch, the sparse and elliptic solvers of gaussx-linalg, and the probabilistic-numerics, state-space, latent-Gaussian and retrieval pieces of gaussx-infer.
The ensemble Kalman analyses are taught through filterax, several GP recipes through pyrox, and four features are missing.

+++

The parts were checked against gaussx's `origin/main` at `3936379` (5 December 2026), its three package `__init__.py` exports, its README, `docs/vision.md`, `docs/architecture.md`, `docs/design/unified-solvers.md`, its 23 notebooks under `docs/notebooks/`, and the R-INLA fixtures under `scripts/golden/inla/`.
Every gaussx name on this page is exported by `gaussx_sketch`, `gaussx_linalg` or `gaussx_infer`, and so by the thin `gaussx` that re-exports all three.

Status marks (port, new, exists, missing) are defined on [the map](#library-tutorials).
The source codes are G for the gaussx docs notebooks, R for the research notebook, P for the pyrox docs and K for the kernellib docs.
IDs quoted from a subject list carry that list's name, such as `GP 1.20`; the new rows have no ID, because no master list names them.

Ownership notes.

- gaussx is three packages in a chain: gaussx-sketch (random sketches and randomised factorisations) imports neither of the others, gaussx-linalg (operators, primitives, solver strategies, preconditioners, sparse Cholesky) imports gaussx-sketch, and gaussx-infer (Gaussians, GP and state-space recipes, quadrature, ensembles, Laplace) imports gaussx-linalg. Each part names the packages it teaches.
- The NumPyro distributions (`MultivariateNormal`, `MultivariateNormalPrecision`, `MarkovGaussian`, the `LGSSM` family) moved to pyrox-gauss; `gaussx` raises an error that says so, and no part teaches them.
- filterax's ensemble primitives are thin wrappers of gaussx-infer's functions of the same names, so the ensemble Kalman analyses are taught in filterax and listed under [Owned elsewhere](#tutorials-gaussx-elsewhere); the algebra they rest on (low rank and Woodbury) is Part 1.
- Several GP recipes of gaussx-infer are taught as models in pyrox, one rung up (LOVE and leave-one-out, Kronecker GPs, OILMM, uncertain inputs); this page adds only what pyrox does not teach, the prediction caches and the stochastic predictive variances (Part 14).
- The [Gaussianization page](#tutorials-gauss-gaussx) gives gaussx no notebooks; its tutorials link to Parts 0, 3, 4 and 5 here.
- The PDE solvers (Part 11) are gaussx's half of the unified-solvers design: gaussx holds the front door, the preconditioners, multigrid and the capacitance correction, and gridax and spectraldiffx supply the stencils and the fast transforms.

(tutorials-gaussx-frame)=
## One density, two costly terms

A Gaussian process likelihood, a Kalman update, a 4D-Var analysis, a Laplace approximation and a retrieval all evaluate, or differentiate, one log-density,

$$
\log \mathcal{N}(\vect{y}; \gvect{\mu}, \gmat{\Sigma}) = -\frac{1}{2} (\vect{y} - \gvect{\mu})^\top \gmat{\Sigma}^{-1} (\vect{y} - \gvect{\mu}) - \frac{1}{2} \log \det \gmat{\Sigma} - \frac{N}{2} \log 2\pi
$$ (eq-gaussx-one-density)

where $\vect{y} \in \mathbb{R}^{N}$ is the observation, $\gvect{\mu} \in \mathbb{R}^{N}$ the mean and $\gmat{\Sigma} \in \mathbb{R}^{N \times N}$ the covariance.
Its two costly terms are a solve, $\gmat{\Sigma}^{-1} (\vect{y} - \gvect{\mu})$, and a log-determinant, $\log \det \gmat{\Sigma}$; written densely each costs $O(N^3)$.
gaussx keeps $\gmat{\Sigma}$ as a lineax operator whose type carries its structure, dispatches both terms on that type, and builds conditioning, KL divergences, filters, quadrature and the other recipes on top, so they inherit whatever path the structure allows.
Each step of the curriculum changes one thing about how $\gmat{\Sigma}$ is known.

| Step | What changes | Examples | Parts |
| --- | --- | --- | --- |
| The Gaussian | Σ is a matrix | density, conditioning, KL, Joseph form, Cholesky | 0 |
| Structure, exactly | Σ is an operator whose type gives its solve and log-det | Kronecker, low rank, banded, Toeplitz, circulant, sparse, intrinsic | 1, 2, 3, 10 |
| Structure in time | Σ is a Markov chain unrolled | Kalman, RTS, path draws, exact discretisation | 4, 15 |
| Products only | Σ is seen through v ↦ Σv | CG, SLQ, multigrid, f(A)v, probe estimates | 5, 11, 12 |
| Products, compressed | a random low-rank stand-in for Σ | sketches, range finder, Nyström, CUR | 9 |
| The solver's own error | the solve returns a Gaussian | BayesCG | 13 |
| The recipes | what is built on the density | inference mechanics, linear models, assimilation, GP predictions, latent Gaussian models, retrievals | 6, 7, 8, 14, 16, 17 |

After Part 0 the curriculum splits into two tracks that answer different questions, and most real problems use both.

| | Exact structure | Products only |
| --- | --- | --- |
| What it needs | the operator's type | a matvec v ↦ Σv |
| Cost set by | the structure (factor sizes, bandwidth, fill-in) | iterations times the cost of a matvec |
| What it returns | the answer, to round-off | an iterate or an estimate, with its error |
| Package | gaussx-linalg operators and primitives | gaussx-linalg strategies, gaussx-sketch |
| Typical geoscience job | a GP on a regular grid, a Markov chain in time, a GMRF on a mesh | a Poisson solve on an ocean basin, a 4D-Var Hessian, EOFs of a long record |

The exact track is Parts 1 to 4, 10 and 15; the matrix-free track is Parts 5, 9, 11, 12 and 13; the recipes (Parts 6 to 8, 14, 16 and 17) take either.
Parts 0 to 4 keep the order of the GP page, the Gaussian and then its four forms, and Parts 9 to 17 build only on lower-numbered parts, so the series reads in number order.
A reader on one track can jump ahead: sketching (Part 9) needs Parts 0 and 1, sparse and intrinsic precisions (Part 10) need Part 2, and state space beyond the filter (Part 15) needs Part 4.

**Why the two tracks meet.** A preconditioner is the exact track serving the matrix-free one: a Nyström factor from a sketch, a pivoted Cholesky, a fast diagonalisation of a nearby operator or a V-cycle stands in for $\gmat{\Sigma}^{-1}$ inside CG. A structured operator is the matrix-free track's best friend for the same reason: its matvec is cheap, so an iterative solve on a sum of structured pieces costs little even when the sum itself has no exact path.

**Geoscience reading.** A background covariance in data assimilation is the same object as a GP prior, a streamfunction inversion is the same solve as the posterior mean of an SPDE field, and a satellite retrieval's averaging kernel is the same Schur complement as a GP's posterior covariance, which is why one library serves all three.

(tutorials-gaussx-placed)=
## Parts already placed (48 notebooks)

(tutorials-gaussx-0)=
### Part 0 · Gaussian foundations: moment and precision (gaussx-infer, gaussx-linalg)

The multivariate Gaussian in its two dual parameterisations, with conditioning, KL, Bayesian updates, the Joseph form, Cholesky, differentiating a solve and the numerical care around them.
11 notebooks, mostly ports from the research notebook and the gaussx docs; the table is on [the GP page](#tutorials-gp-gaussx-0).

(tutorials-gaussx-1)=
### Part 1 · Operators of the moment form: dense, Kronecker and low rank (gaussx-linalg, gaussx-sketch)

Operators, tags and dispatch, lazy algebra, Kronecker sums and sums of Kroneckers, Kronecker eigendecompositions, Woodbury, masked and matrix-free operators, and an overview of randomised linear algebra.
8 notebooks; the table is on [the GP page](#tutorials-gp-gaussx-1).
Its 07 (randomised linear algebra) is the overview that Part 9 expands.

(tutorials-gaussx-2)=
### Part 2 · Operators of the precision form: banded and sparse (gaussx-linalg)

Block-tridiagonal operators and the UDL decomposition, selected inversion, and the SPDE precision of a Matérn field.
3 notebooks; the table is on [the GP page](#tutorials-gp-gaussx-2).
Part 10 continues it with general sparsity and intrinsic fields.

(tutorials-gaussx-3)=
### Part 3 · Operators of the spectral form: Toeplitz and circulant (gaussx-linalg)

Toeplitz operators with FFT matvecs, circulant operators and circulant embedding.
2 notebooks; the table is on [the GP page](#tutorials-gp-gaussx-3).

(tutorials-gaussx-4)=
### Part 4 · The state-space form: Kalman machinery (gaussx-infer)

The Kalman filter and RTS smoother, state-space parameterisations and sites, SDE autocovariances, the Lyapunov solve, parallel and square-root filters, smoothing as banded Cholesky, nonlinear filters and the DARE.
8 notebooks; the table is on [the GP page](#tutorials-gp-gaussx-4).
Part 15 continues it past the filter.

(tutorials-gaussx-5)=
### Part 5 · When no form is cheap: iterative solvers and stochastic log-determinants (gaussx-linalg)

Solver strategies, preconditioned CG and BBMM, MINRES and LSMR, stochastic log-determinants, and roots and inverse roots.
5 notebooks; the table is on [the GP page](#tutorials-gp-gaussx-5).
Parts 11 and 12 continue the matrix-free track from here.

(tutorials-gaussx-6)=
### Part 6 · Inference mechanics (gaussx-infer)

Integrators, statistical linear regression, Newton and Gauss–Newton, EP from the cavity, natural-gradient VI, SVGP as linear algebra, and Matheron's rule.
7 notebooks; the table is on [the GP page](#tutorials-gp-gaussx-6).

**Note on 6.00.** gaussx-infer also exports `FifthOrderCubatureIntegrator` and `AssumedDensityFilter` (a moment-matching integrator) beside the five integrators the GP page lists; they belong in 6.00 when it is written.

(tutorials-gaussx-7)=
### Part 7 · Bayesian linear models (gaussx-infer)

Bayesian linear regression as a linear-Gaussian update, sequential natural-parameter steps, and online logistic regression by a Laplace step.
3 notebooks; the table is on [the Bayesian-NN page](#tutorials-bnn-gaussx-7).

(tutorials-gaussx-8)=
### Part 8 · Covariances for assimilation (gaussx-linalg)

A structured background covariance, Matérn through the SPDE precision or Kronecker in space and time, with the square root that preconditions the variational problem.
1 notebook; the table is on [the variational DA page](#tutorials-var-gaussx-8).

(tutorials-gaussx-new)=
## New parts (28 notebooks)

(tutorials-gaussx-9)=
### Part 9 · Sketching and randomised factorisations (gaussx-sketch, gaussx-linalg)

A sketch is a short random matrix that keeps the geometry of a subspace, so a tall least-squares problem or a large low-rank matrix can be handled through the small product $\mat{S}\mat{A}$ or $\mat{A}\gmat{\Omega}$ instead of $\mat{A}$ itself.
gaussx-sketch builds the sketches and every factorisation from products or single columns, which is how a covariance that is never stored, such as the sample covariance of a long satellite record, gets a low-rank stand-in, and how Part 5's Nyström preconditioner is made.

**Key equations**
- Subspace embedding: $(1 - \varepsilon) \Vert \mat{A}\vect{x} \Vert_2 \le \Vert \mat{S}\mat{A}\vect{x} \Vert_2 \le (1 + \varepsilon) \Vert \mat{A}\vect{x} \Vert_2$ for every $\vect{x}$, with $\mat{S} \in \mathbb{R}^{d \times M}$
- Subsampled randomised Hadamard transform: $\mat{S} = \sqrt{M_2 / d} \mat{R} (\mat{H} / \sqrt{M_2}) \mat{D} \mat{P}$, applied to an $M \times N$ matrix in $O(M N \log M)$
- Sketch-and-solve: $\hat{\vect{x}} = \arg\min_{\vect{x}} \Vert \mat{S}(\mat{A}\vect{x} - \vect{b}) \Vert_2^2$, with $\Vert \mat{A}\hat{\vect{x}} - \vect{b} \Vert_2 \le \frac{1 + \varepsilon}{1 - \varepsilon} \Vert \mat{A}\vect{x}^\star - \vect{b} \Vert_2$
- Range finder and QB: $\mat{Q} = \mathrm{orth}((\mat{A}\mat{A}^\top)^q \mat{A}\gmat{\Omega})$ with $\gmat{\Omega} \in \mathbb{R}^{N \times (k + p)}$, then $\mat{A} \approx \mat{Q}\mat{B}$ with $\mat{B} = \mat{Q}^\top \mat{A}$
- Nyström: $\hat{\mat{A}} = (\mat{A}\gmat{\Omega}) (\gmat{\Omega}^\top \mat{A}\gmat{\Omega})^{+} (\mat{A}\gmat{\Omega})^\top$, with $\mat{0} \preceq \hat{\mat{A}} \preceq \mat{A}$
- Randomly pivoted Cholesky: $\mathbb{E} \mathrm{tr}(\mat{A} - \mat{L}_k \mat{L}_k^\top) \le (1 + \varepsilon) \mathrm{tr}(\mat{A} - \mat{A}_r)$ from the diagonal and $k$ columns, with $\mat{A}_r$ the best rank-$r$ approximation
- Interpolative and CUR decompositions: $\mat{A} \approx \mat{A}_{:,J} \mat{X}$ and $\mat{A} \approx \mat{C}\mat{U}\mat{R}$ with $\mat{C} = \mat{A}_{:,J}$, $\mat{R} = \mat{A}_{I,:}$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Sketching matrices: what a sketch keeps and what it costs | — | new, on `GaussianSketch`, `OrthonormalSketch`, `SRHTSketch`, `hadamard_transform`, `SparseSignSketch`, `RowSamplingSketch` | distortion against sketch size, cost of applying S, flattening the leverage |
| 01 | Tall least squares: sketch-and-solve and sketch-and-precondition | — | new, on `sketch_and_solve`, `SketchAndPrecondLSMR`, `LSMRSolver` | a residual within a factor, an O(ε) solution, a sketch as a preconditioner |
| 02 | The range finder, QB and the randomised SVD: EOFs of a long record | — | new, on `range_finder`, `qb`, `randomized_svd`, `randomized_eigh` | oversampling, power iterations, error against the dense SVD |
| 03 | PSD matrices from products and from columns: Nyström and pivoted Cholesky | — | new, on `nystrom_factors`, `randomized_nystrom`, `rp_cholesky` | one pass of products against k columns, the trace error, landmarks |
| 04 | Keeping real columns and rows: interpolative and CUR decompositions | — | new, on `column_id`, `ColumnID`, `cur`, `CUR` | a low rank made of chosen stations or time steps |

**Note on 01.** The tall problem is a long series fitted with many regressors (a trend, seasonal harmonics and covariates), where $M \gg N$; `sketch_and_solve` is a function with an $O(\varepsilon)$ solution, and `SketchAndPrecondLSMR` uses it as a warm start and solves to tolerance (its docstring).

**Note on 03.** The pivots of `rp_cholesky` make $\mat{L}_k \mat{L}_k^\top$ the column Nyström approximation on those columns, so they double as inducing points; `randomized_nystrom` returns the same approximation as a gaussx-linalg operator.

**Links out**
- gaussx Part 1.07 Randomised linear algebra ([the GP page](#tutorials-gp-gaussx-1)): the overview this part expands.
- gaussx Part 5.01 Preconditioned CG and BBMM ([the GP page](#tutorials-gp-gaussx-5)): the Nyström and pivoted-Cholesky preconditioners built from 03.
- kernellib Part 3.02 Nyström and landmark selection ([the GP page](#tutorials-gp-kernellib-3)): the kernel-side reading of 03.
- functax Part 1.03 Bases from data ([the fields page](#tutorials-nf-functax-1)): `eof_basis`, the EOFs that 02 computes at scale.

(tutorials-gaussx-10)=
### Part 10 · Sparse and intrinsic precisions (gaussx-linalg, gaussx-infer)

A precision built from neighbours (a random walk in time, adjacent regions, a mesh) is sparse and often singular, so it needs a sparse Cholesky that is analysed once and refactored under `jit`, a pseudo-determinant over the part of the space where the field is proper, and constraints that pin down its null space.
Part 2 covered the banded case and the SPDE precision; this part covers general sparsity and the intrinsic fields of disease mapping and small-area statistics.

**Key equations**
- Sparse Cholesky with a fill-reducing permutation: $\mat{P}\gmat{\Lambda}\mat{P}^\top = \mat{L}\mat{L}^\top$, with the pattern of $\mat{L}$ fixed by the pattern of $\gmat{\Lambda}$
- Random-walk structure matrices: $\mat{R}_1 = \mat{D}_1^\top \mat{W} \mat{D}_1$ and $\mat{R}_2 = \mat{D}_2^\top \mat{D}_2$ for first and second differences $\mat{D}_1$, $\mat{D}_2$
- Intrinsic density: $\log p(\vect{x}) = \frac{N - k}{2} \log \tau + \frac{1}{2} \log \mathrm{pdet}(\mat{R}) - \frac{N - k}{2} \log 2\pi - \frac{\tau}{2} \vect{x}^\top \mat{R} \vect{x}$ with $k = \dim \ker \mat{R}$
- Generalised variance: $s = \exp(\frac{1}{N} \sum_i \log [\mat{R}^{+}]_{ii})$, so that $s \mat{R}$ has generalised variance one
- Conditioning by kriging: $\vect{x} \mapsto \vect{x} - \mat{W}_c \mat{S}_c^{-1} (\mat{A}_c \vect{x} - \vect{e})$ with $\mat{W}_c = \gmat{\Lambda}^{-1} \mat{A}_c^\top$ and $\mat{S}_c = \mat{A}_c \mat{W}_c$
- BYM2: $\vect{b} = \frac{1}{\sqrt{\tau}} (\sqrt{1 - \phi} \vect{v} + \sqrt{\phi} \vect{u}^\star)$, with $\vect{v}$ unstructured and $\vect{u}^\star$ a scaled Besag field

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Sparse Cholesky: analyse once, factor under jit | — | new, on `SparsityPattern`, `SparseOperator`, `symbolic_cholesky`, `sparse_cholesky`, `SparseCholeskySolver` | fill-in, RCM and AMD orderings, solve, log-det and diag(Λ⁻¹) through one factor |
| 01 | Structure matrices in time and space, and intrinsic fields | — | new, on `iid_precision`, `ar1_precision`, `rw1_structure`, `rw2_structure`, `besag_structure`, `generalized_variance_scale`, `pseudo_logdet`, `IntrinsicGMRF` | rank deficiency, scaling to unit generalised variance, an improper density |
| 02 | Hard constraints and the BYM2 model | — | new, on `ConstrainedGMRF`, `bym2_precision`, `BYM2GMRF` | sum-to-zero by kriging, structured and unstructured area effects |

**Note on 00.** `symbolic_cholesky` runs once on the host and is cached per pattern; the numeric factorisation runs under `jit`, `grad` and `vmap`, and `"amd"` ordering or the `"cholmod"` backend need `scikit-sparse` (its docstring).

**Note on 02.** The checks are the R-INLA fixtures `scripts/golden/inla/scotland_bym2.json` and `scotland_scale.json`, which the gaussx tests already compare against.

**Links out**
- gaussx Part 2.01 Selected inversion and 2.02 The SPDE precision ([the GP page](#tutorials-gp-gaussx-2)): the banded case this part generalises.
- pyrox Part 5.02 Areal GMRFs ([the GP page](#tutorials-gp-pyrox-5)): CAR, ICAR, Leroux and BYM2 as pyrox-lgm models.
- kernellib Part 7.01 Graph Laplacians ([the GP page](#tutorials-gp-kernellib-7)): the graph whose Laplacian is a Besag structure matrix.
- gaussx Part 16: the latent Gaussian models that put a likelihood on these fields.

(tutorials-gaussx-11)=
### Part 11 · Elliptic solves on grids: Poisson and Helmholtz (gaussx-linalg)

Inverting a streamfunction from vorticity, or a pressure from a divergence, is a Poisson or Helmholtz solve on a grid, and it is the same solve as the posterior mean of a field with an SPDE precision.
gaussx holds the solvers a grid library calls (a front door for a raw stencil, fast diagonalisation, multigrid, and a capacitance correction for a coastline), and gridax and spectraldiffx supply the stencils and transforms.

**Key equations**
- Helmholtz on a grid: $(\nabla^2 - \lambda) \psi = q$, discretised as $(\mat{L}_x \oplus \mat{L}_y - \lambda \mat{I}) \gvect{\psi} = \vect{q}$
- Fast diagonalisation: $\mat{L}_x \oplus \mat{L}_y = (\mat{Q}_x \otimes \mat{Q}_y)(\gmat{\Gamma}_x \oplus \gmat{\Gamma}_y)(\mat{Q}_x \otimes \mat{Q}_y)^\top$, so a solve is two changes of basis and a division
- Jacobi preconditioner: $\mat{M}^{-1} = \mathrm{diag}(1 / \vert \mathrm{diag}(\mat{A}) \vert)$
- Galerkin coarse operators: $\mat{A}_{\ell+1} = c \mat{P}_\ell^\top \mat{A}_\ell \mat{P}_\ell$, with one V-cycle as $\mat{M}^{-1} \approx \mat{A}^{-1}$
- Capacitance correction: $\vect{x} = \vect{u} - \mat{A}_0^{-1} \sum_k \alpha_k \vect{e}_{b_k}$ with $\vect{u} = \mat{A}_0^{-1} \vect{f}$, $\gvect{\alpha} = \mat{C}^{-1} \vect{u}_b$ and $C_{kl} = [\mat{A}_0^{-1} \vect{e}_{b_l}]_{b_k}$
- Known values: $\tilde{\vect{g}} = \vect{g}$ on the known set, and the lifted right-hand side $\vect{b} - \mat{A}\tilde{\vect{g}}$ on the rest

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | A Poisson solve from a raw stencil | — | new, on `as_linear_operator`, `linear_solve`, `linear_solve_with_info`, `SolveInfo`, `JacobiPreconditioner` | a matvec as an operator, the sign of a negative-definite Laplacian, iterations and residual |
| 01 | Fast diagonalisation: the grid Laplacian as a Kronecker sum | — | new, on `KroneckerSum`, `kronecker_sum_solve`, `tridiagonal_solve`, `DiagonalizedOperator`, `as_diagonalized` | an exact solve from each axis's eigenpairs, the check for 00 |
| 02 | Multigrid: a V-cycle as a preconditioner | — | new, on `galerkin_levels`, `MultigridLevel`, `WeightedJacobi`, `MultigridPreconditioner`, `MultigridSolver` | CG iterations against grid size, with and without the V-cycle |
| 03 | Coastlines and boundary values: capacitance and known values | — | new, on `CapacitanceSolver`, `lift_known_values`, `solve_with_known_values`, `OperatorPreconditioner` | a rectangular fast solve corrected at land points, Dirichlet values lifted |

**Note on 02.** `galerkin_levels` materialises the coarse operators from the caller's prolongations, for small or moderate hierarchies; a grid library with stencils builds its own `MultigridLevel`s (its docstring).

**Note on 03.** With a singular base operator (periodic or Neumann Poisson) `CapacitanceSolver` takes the null vector and solves a bordered system, which the notebook shows on a closed basin.

**Links out**
- gaussx Part 5.00 Solver strategies and 5.01 Preconditioned CG ([the GP page](#tutorials-gp-gaussx-5)): the strategies these solvers plug into.
- gaussx Part 2.02 The SPDE precision ([the GP page](#tutorials-gp-gaussx-2)): the same elliptic operator read as a precision.
- gridax and spectraldiffx (no numbered series yet): `gridax.solvers` builds `helmholtz_operator` as a gaussx operator, and spectraldiffx holds the DCT and DST solvers used as base solves.
- sesmax (variational DA page, [Part 0](#tutorials-var-sesmax-0)): ocean models whose streamfunction inversion is this solve.

(tutorials-gaussx-12)=
### Part 12 · Spectra, matrix functions and stochastic estimates (gaussx-linalg)

Beyond the solve and the log-determinant, a model needs eigenpairs (the modes of a basin, the leading directions of a Hessian), functions of an operator (a diffusion operator as a covariance, a square root for sampling), and diagonals and traces (posterior variance maps, the degrees of freedom of a smoother).
With products only, each is a Lanczos or probe estimate, and gaussx returns the estimate's error with it.

**Key equations**
- Generalised eigenproblem: $\mat{A}\vect{v} = \gamma \mat{B}\vect{v}$ with $\mat{Q}^\top \mat{B}\mat{Q} = \mat{I}$
- A function of a matrix by Lanczos: $f(\mat{A})\vect{v} \approx \Vert \vect{v} \Vert_2 \mat{V}_m f(\mat{T}_m) \vect{e}_1$ after $m$ steps
- A function in a factored eigenbasis: $f(\mat{A}) = \mat{W}^{-1} \mathrm{diag}(f(\gvect{\gamma})) \mat{W}$
- Hutch++: $\mathrm{tr}(\mat{A}) \approx \mathrm{tr}(\mat{Q}^\top \mat{A}\mat{Q}) + \frac{1}{m} \sum_i \vect{z}_i^\top (\mat{I} - \mat{Q}\mat{Q}^\top) \mat{A} (\mat{I} - \mat{Q}\mat{Q}^\top) \vect{z}_i$
- Diagonal estimators: $\mathrm{diag}(\mat{A}) \approx \frac{1}{m} \sum_i \vect{z}_i \odot \mat{A}\vect{z}_i$, and $\mathrm{diag}(\mat{A}^{-1})$ with one solve per probe
- Standard error of a probe mean: $s / \sqrt{m}$ for the sample standard deviation $s$ of the $m$ probe terms

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Eigenpairs at scale and spectral bounds | — | new, on `eig`, `eig_with_info`, `EigInfo`, `eigvals`, `eigh_generalized`, `estimate_spectral_bounds` | smallest and largest pairs by Lanczos, a generalised problem, how the iteration ended |
| 01 | Functions of an operator: f(A)v by Lanczos and in a known eigenbasis | — | new, on `matrix_function`, `KrylovFunction`, `SpectralFunction` | a diffusion operator exp(−tL) as a covariance, against a dense eigendecomposition |
| 02 | Traces and diagonals with error bars | — | new, on `trace`, `trace_with_info`, `diag`, `diag_with_info`, `trace_and_diag`, `EstimateInfo`, `KeyedSolver` | Hutchinson, Hutch++ and XTrace, a standard error per estimate, a fixed key |
| 03 | Posterior variance maps: the diagonal of an inverse | — | new, on `diag_inv`, `diag_inv_with_info`, `diag_inv_structured`, `gauss_newton_operator` | exact from structure, estimated from probes otherwise, an analysis-error map |

**Note on 01.** `matrix_function` dispatches on structure: a diagonal or block-diagonal operator gives f of its entries or blocks, an operator with a factored eigenbasis (`KroneckerSum`, `Kronecker`, `DiagonalizedOperator`) gives a `SpectralFunction`, and any other symmetric operator a `KrylovFunction` (its docstring).

**Note on 02.** `trace` takes `algorithm="hutchinson"`, `"hutchpp"` or `"xtrace"`; the notebook compares their errors at an equal number of products.

**Links out**
- gaussx Part 0.07 Cholesky, log-determinant and trace, Part 5.03 Stochastic log-determinants and Part 5.04 Roots ([the GP page](#tutorials-gp-gaussx-5)): the estimates and the square root this part continues.
- kernellib Part 6.01 Laplacian eigenmaps ([the GP page](#tutorials-gp-kernellib-6)): a generalised eigenproblem as an embedding.
- vardax Part 10 Posterior uncertainty ([the variational DA page](#tutorials-var-vardax-10)): the analysis-error variances that 03 computes.

(tutorials-gaussx-13)=
### Part 13 · Probabilistic linear solvers: BayesCG (gaussx-infer)

A solve stopped after a few iterations is not wrong but uncertain, and BayesCG says how uncertain: it treats the solution as a Gaussian and each search direction as a noiseless linear observation of it, which is the conditioning of Part 0 applied to the solver.

**Key equations**
- Prior and observations: $\vect{x} \sim \mathcal{N}(\vect{0}, \gmat{\Sigma}_0)$, observed through $\vect{s}_j^\top \mat{A}\vect{x} = \vect{s}_j^\top \vect{b}$ for $j = 1, \ldots, m$
- Posterior covariance: $\gmat{\Sigma}_m = \gmat{\Sigma}_0 - \gmat{\Sigma}_0 \mat{A}\mat{S}_m \gmat{\Lambda}_m^{-1} \mat{S}_m^\top \mat{A}\gmat{\Sigma}_0$ with $\gmat{\Lambda}_m = \mat{S}_m^\top \mat{A}\gmat{\Sigma}_0 \mat{A}\mat{S}_m$
- Krylov prior: $\gmat{\Sigma}_0 \mat{A} = \mat{I}$, so the mean is the CG iterate and $\gmat{\Sigma}_m \approx \sum_{i=m+1}^{m+\delta} \alpha_i^2 \vect{s}_i \vect{s}_i^\top$ over $\delta$ further steps

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | BayesCG: a Gaussian over the solution of a capped solve | — | new, on `bayes_cg`, `BayesCGSolver`, `condition_linear` | the given and the Krylov prior, coverage of the true error, BayesCG as the solver of `gaussian_log_prob` |

**Note on 00.** `BayesCGSolver` is a solver strategy whose `solve` returns the posterior mean and whose log-determinant is SLQ, so it can be passed as `solver=` wherever gaussx takes one; it does not raise when it runs out of steps, because the unconverged iterate is the point (its docstring).

**Links out**
- gaussx Part 0.04 Conditionals and the Schur complement ([the GP page](#tutorials-gp-gaussx-0)): the update BayesCG applies one direction at a time.
- vardax Part 10 Posterior uncertainty ([the variational DA page](#tutorials-var-vardax-10)): `LaplaceCovariance` with a `BayesCGSolver`, and `bayes_cg_marginals`.
- integrix (no numbered series yet): `ODEFilter`, the probabilistic ODE solver on the prior of Part 15.03.

(tutorials-gaussx-14)=
### Part 14 · GP predictions at scale: caches and stochastic variances (gaussx-infer)

A GP prediction reuses one training solve for every test point, so what matters at scale is the cache: the solve once, the mean as a product, and the variance as one quadratic form per test point, made cheap by a Lanczos cache or estimated with probes when even that is too much.

**Key equations**
- Cached mean: $\gvect{\alpha} = \gmat{\Sigma}_y^{-1} \vect{y}$ and $\mu_* = \vect{k}_{X*}^\top \gvect{\alpha}$
- Predictive variance: $\sigma_*^2 = k_{**} - \vect{k}_{X*}^\top \gmat{\Sigma}_y^{-1} \vect{k}_{X*}$
- LOVE: $\gmat{\Sigma}_y^{-1} \approx \mat{Q} \mathrm{diag}(\gvect{\theta})^{-1} \mat{Q}^\top$ from $k$ Lanczos steps
- Stochastic predictive variance: $\mathrm{diag}(\mat{C}^\top \mat{M}\mat{C}) \approx \frac{1}{\ell} \sum_i \vect{z}^{(i)} \odot \mat{C}^\top \mat{M}\mat{C}\vect{z}^{(i)}$ with Rademacher $\vect{z}^{(i)}$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Factor once, predict many: prediction caches and LOVE's error bound | — | new, on `build_prediction_cache`, `PredictionCache`, `predict_mean`, `predict_variance`, `love_cache`, `love_residual`, `love_variance_error_bound` | the cached solve, Lanczos order against the variance over-estimate |
| 01 | Predictive variances by probes: SPV and SBPV | — | new, on `predictive_variance_spv`, `predictive_variance_sbpv`, `selected_inverse` | unbiased variances with an error per test point, against the exact sparse route |

**Note on 00.** pyrox Part 3.03 teaches LOVE and leave-one-out as part of a GP model (port of G `love_crossval`); this notebook teaches the cache and the bound that says when the Lanczos order is too small.

**Links out**
- pyrox Part 3.03 Anatomy of the predictive ([the GP page](#tutorials-gp-pyrox-3)): LOVE, `leave_one_out_cv` and calibration in a model.
- gaussx Part 2.01 Selected inversion ([the GP page](#tutorials-gp-gaussx-2)): the exact route 01 is checked against.
- gaussx Part 12.02: the probe estimators these variances specialise.

(tutorials-gaussx-15)=
### Part 15 · State space beyond the filter: path draws, interpolation and discretisation (gaussx-infer)

The filter and smoother of Part 4 give marginals at the observation times.
A question about a whole path (the longest exceedance of a threshold, a maximum over a window) needs joint draws, an answer between or before the observation times needs interpolation or a fixed-point smoother, irregular sampling needs an exact discretisation at every step, and an ODE filter needs an integrated Wiener prior.

**Key equations**
- Forward filtering, backward sampling: $\vect{x}_T \sim \mathcal{N}(\gvect{\mu}_{T \mid T}, \gmat{\Sigma}_{T \mid T})$, then $\vect{x}_t \mid \vect{x}_{t+1} \sim \mathcal{N}(\gvect{\mu}_{t \mid t} + \mat{G}_t (\vect{x}_{t+1} - \gvect{\mu}_{t+1 \mid t}), \gmat{\Sigma}_{t \mid t} - \mat{G}_t \gmat{\Sigma}_{t+1 \mid t} \mat{G}_t^\top)$
- Fixed-point smoothing: $p(\vect{x}_s \mid \vect{y}_{1:t})$ for one save time $s$, refreshed as $t$ grows
- Matrix-fraction discretisation: $\exp(\mat{M} \Delta t) = \begin{bmatrix} \mat{F}_t & \mat{C} \\ \mat{0} & \mat{D} \end{bmatrix}$ for $\mat{M} = \begin{bmatrix} \mat{F}_c & \mat{B}_c \\ \mat{0} & -\mat{F}_c^\top \end{bmatrix}$, so $\gmat{\Sigma}_{\eta,t} = \mat{C}\mat{D}^{-1}$
- Integrated Wiener prior: $\mathrm{d}x^{(q)}(t) = \sigma \mathrm{d}w(t)$ on the state $[x, \dot{x}, \ldots, x^{(q)}]$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Joint path draws: forward filtering, backward sampling | — | new, on `rts_sample` | path statistics such as an exceedance length, the draws' moments against `rts_smoother` |
| 01 | Between and before the observations: interpolation and fixed-point smoothing | — | new, on `rts_interpolate`, `conditional_interpolate`, `fixed_point_init`, `fixed_point_step`, `FixedPointState` | a marginal at an unobserved time, an initial state refined as data arrive |
| 02 | Irregular time steps: discretising a linear SDE exactly | — | new, on `discretize_mfd`, `discretize_mfd_sequence`, `SDEParams`, `MaternSDE` | one matrix exponential per step, an undamped oscillator where the stationary route fails |
| 03 | Integrated Wiener priors, the prior of an ODE filter | — | new, on `IntegratedWienerSDE`, `preconditioned_transition` | the q-times integrated Wiener process, a step-independent preconditioned transition |

**Note on 02.** `discretize_mfd` needs no stationary covariance, so it is defined for every $\mat{F}_c$, including one with an eigenvalue pair $\pm i\omega$ where the Lyapunov route of `SDEKernel.discretise` has no unique solution (its docstring); the check is `sde_autocovariance` on a stationary kernel.

**Links out**
- gaussx Part 4 ([the GP page](#tutorials-gp-gaussx-4)): the filter, smoother and square-root steps this part builds on.
- pyrox Part 7.00 Matérn and the SDE kernel zoo, and 7.01 Markov GPs ([the GP page](#tutorials-gp-pyrox-7)): the SDE kernels as GP priors.
- integrix (no numbered series yet): `ODEFilter`, the probabilistic ODE solver built on 03.
- filterax Part 4 Smoothers ([the filtering page](#tutorials-filter-filterax-4)): the ensemble smoothers, whose members are path draws like those of 00.

(tutorials-gaussx-16)=
### Part 16 · Latent Gaussian models: Laplace, sites and INLA mechanics (gaussx-infer)

A latent Gaussian model puts a Gaussian field, often an intrinsic one from Part 10, under a factorising non-Gaussian likelihood, such as counts of cases per region or detections along a transect.
gaussx holds the pieces of its approximation (the likelihood objects, the Laplace model at a mode, Gaussian sites, the design over hyperparameters and the variational mean correction) and argminax runs the Newton loop, so this part teaches the pieces and checks them against R-INLA.

**Key equations**
- Latent Gaussian model: $\vect{x} \sim \mathcal{N}(\gvect{\mu}, \gmat{\Lambda}^{-1})$, $\gvect{\eta} = \mat{A}\vect{x} + \vect{o}$, $p(\vect{y} \mid \gvect{\eta}) = \prod_i p(y_i \mid \eta_i)$
- Laplace at the mode: $\gmat{\Lambda}_{x \mid y} = \gmat{\Lambda} - \mat{A}^\top \nabla_{\eta}^2 \log p(\vect{y} \mid \hat{\gvect{\eta}}) \mat{A}$
- Laplace marginal: $\log p(\vect{y}) \approx \log p(\vect{y} \mid \hat{\vect{x}}) + \log p(\hat{\vect{x}}) - \log \mathcal{N}(\hat{\vect{x}}; \hat{\vect{x}}, \gmat{\Lambda}_{x \mid y}^{-1})$
- Hyperparameter design: $\gvect{\theta}(\vect{z}) = \gvect{\theta}^\star + \mat{S}\vect{z}$ with $\mat{S} = \mat{Q} \mathrm{diag}(\gvect{\gamma})^{-1/2}$, and $\pi(x_i \mid \vect{y}) \approx \sum_k w_k \pi(x_i \mid \gvect{\theta}_k, \vect{y})$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | The Laplace approximation of a latent Gaussian model | — | new, on `laplace_model`, `LaplaceModel`, `laplace_result`, `LaplaceResult`, `newton_update`, `BernoulliLikelihood`, `PoissonLikelihood` | mode, posterior precision and Laplace marginal, against the R-INLA fixture `bernoulli_rw2_vb` |
| 01 | Gaussian sites under a covariance prior | — | new, on `site_posterior`, `SitePosterior`, `site_log_evidence`, `site_evidence_correction`, `split_diagonal` | pseudo-observations, the system K + diag(d), the evidence and its correction |
| 02 | Over the hyperparameters: θ designs and the VB mean correction | — | new, on `theta_design`, `vb_mean_correction` | empirical Bayes, grid and CCD designs, a low-rank correction of the Laplace mean |

**Note on 00.** `laplace_model` collects and checks the prior (a `GaussianMRF` or `IntrinsicGMRF`), the likelihood, the projector and the offset, and `LaplaceModel.newton` is one Newton step; the loop is argminax's `laplace_mode` (the docstring of `laplace_model`).

**Note on 02.** The `"ccd"` design is the central composite design R-INLA uses, and the VB correction is checked against the same `bernoulli_rw2_vb` fixture, whose four fits differ only in the correction's subspace.

**Links out**
- argminax (no numbered part for this yet): `laplace_mode`, the Newton loop that 00 runs one step of.
- pyrox Part 10.08 INLA and 10.02 Laplace ([the GP page](#tutorials-gp-pyrox-10)): the same approximations as pyrox-lgm models.
- gaussx Part 6.02 Newton, Gauss–Newton and GGN diagonals, and 6.03 EP ([the GP page](#tutorials-gp-gaussx-6)): the curvature and the sites in their general form.

(tutorials-gaussx-17)=
### Part 17 · Observation operators and linear retrievals (gaussx-linalg, gaussx-infer)

A satellite or a station network sees the state through an observation operator, and a linear retrieval is the Gaussian conditioning of Part 0 with that operator.
This part builds the operator from interpolation weights, conditions on it without forming a matrix, and reads off how much the observations said: the averaging kernel, the degrees of freedom for signal and the information content.

**Key equations**
- Interpolation as an operator: $(\mat{W}\vect{f})_n = \sum_k w_{n,k} f_{j_{n,k}}$, with $\mat{W}^\top$ the matching scatter-add
- Structured kernel interpolation: $\mat{K}_{XX} \approx \mat{W}\mat{K}_{UU}\mat{W}^\top$, the same form as $\mat{H}\mat{B}\mat{H}^\top$ in assimilation
- Retrieval posterior: $\hat{\gmat{\Sigma}}^{-1} = \mat{H}^\top \gmat{\Sigma}_\varepsilon^{-1} \mat{H} + \gmat{\Sigma}_a^{-1}$
- Averaging kernel and degrees of freedom for signal: $\mat{A} = \hat{\gmat{\Sigma}} \mat{H}^\top \gmat{\Sigma}_\varepsilon^{-1} \mat{H}$ and $d_s = \mathrm{tr}(\mat{A})$
- Information content: $H = \frac{1}{2} (\log \det \gmat{\Sigma}_a + \log \det \hat{\gmat{\Sigma}}^{-1})$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Observation operators from interpolation weights, and structured kernel interpolation | — | new, on `interpolation_operator`, `create_grid`, `grid_data`, `row_kron`, `InterpolatedOperator` | a gather and a scatter-add as H and Hᵀ, an adjoint test, W K Wᵀ read as H B Hᵀ |
| 01 | A linear retrieval and its information content | — | new, on `condition_linear`, `GaussianState`, `information_diagnostics`, `InformationDiagnostics` | matrix-free conditioning on H x = y, averaging kernel, DOFS, mutual information, on a toy column retrieval |

**Note on 00.** `interpolation_operator` takes any `(indices, weights)` stencil in row layout, such as functax's `Plan.to_gaussx()` (its docstring), so a functax interpolation plan becomes the observation operator directly.

**Note on 01.** `information_diagnostics` whitens with structured factors and factors the stacked system by QR, so neither covariance is materialised beyond the state-sized outputs (its docstring); the formulas are those of Rodgers' *Inverse Methods for Atmospheric Sounding*, chapters 2 and 3, which the docstring cites.

**Links out**
- functax Part 0.02 Reading a field anywhere ([the fields page](#tutorials-nf-functax-0)): the interpolation plans and their adjoints.
- vardax Part 1 Observation operators and Part 4 Optimal interpolation ([the variational DA page](#tutorials-var-vardax-1)): the operators and the analysis in a variational setting.
- pyrox Part 4.02 KISS-GP on grids ([the GP page](#tutorials-gp-pyrox-4)): structured kernel interpolation as a GP model.
- gaussx Part 7.00 Bayesian linear regression ([the Bayesian-NN page](#tutorials-bnn-gaussx-7)): `linear_gaussian_update`, the dense-operator form of the same update.

(tutorials-gaussx-elsewhere)=
## Owned elsewhere

- **filterax**: the ensemble Kalman analyses of gaussx-infer (`ensemble_covariance`, `ensemble_cross_covariance`, `ensemble_kalman_gain`, `localized_kalman_gain`, `ledoit_wolf_shrinkage`, `enkf_analysis`, `etkf_analysis`, `etkf_transform`, `ensemble_rts_step`, `inflate_multiplicative`, `inflate_rtps`, `inflate_rtpp`, `eki_step`, `tikhonov_augment`, `discrepancy_step_size`) are taught through filterax's wrappers of the same names, in filterax [Parts 1 to 5](#tutorials-filter-filterax-1); G `ensemble_kalman` is ported to filterax Part 12.00.
- **pyrox, as GP models**: LOVE and leave-one-out (`love_cache`, `love_variance`, `leave_one_out_cv`) in pyrox Part 3.03 (port G `love_crossval`); Kronecker GPs (`kronecker_mll`, `kronecker_posterior_predictive`) in pyrox Parts 4.00 and 4.01 (port G `gp_2d_grid`, G `structured_gp`); OILMM (`oilmm_project`, `oilmm_back_project`) in pyrox Part 2.04; uncertain inputs in pyrox Part 12.00 (port G `uncertainty_propagation`). All on [the GP page](#tutorials-gp-pyrox).
- **pyrox, the SDE kernel algebra**: `SumSDE`, `ProductSDE`, `PeriodicSDE`, `QuasiPeriodicSDE`, `CosineSDE` and `ConstantSDE` in pyrox Part 7.00 Matérn and the SDE kernel zoo (exists P `ssm/markov_gp_sde_kernels`).
- **kernellib**: G `kernel_regression` is ported to kernellib Part 4.00 Kernel ridge regression.
- **pyrox-gauss**: the NumPyro distributions that moved out of gaussx.
- **argminax**: the Newton loop of a Laplace fit (`laplace_mode`), which Part 16 calls.
- **Dropped**: `mixture_quantile_gaussian_approx`, with the GP list's mixture-quantile section [GP 10.10].

(tutorials-gaussx-missing)=
## Missing

Reported, not written; nothing exported by the three packages at `3936379` implements these.

- Hierarchical-matrix operators (HODLR or H-matrices) for kernel matrices of scattered points in two and three dimensions, the exact-track route for irregular station networks.
- Algebraic multigrid: `galerkin_levels` needs the caller's prolongations, so a hierarchy cannot be built from an operator alone.
- A fill-reducing ordering sparser than RCM without `scikit-sparse`: AMD needs CHOLMOD, and nested dissection, which the `symbolic_cholesky` docstring names as much sparser on 2-D meshes, is not offered.
- A Vecchia or nearest-neighbour precision for irregular points, already listed as missing on [the GP page](#tutorials-gp-missing); the `_predictive_variance` module docstring names a Vecchia precision as a case for `selected_inverse`, but gaussx does not build one.
