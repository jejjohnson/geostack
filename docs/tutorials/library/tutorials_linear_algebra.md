---
title: "Numerical linear algebra: the tutorial map"
subtitle: "GeoStack · library tutorials · 8 December 2026"
short_title: "Linear algebra"
description: "The numerical linear algebra of the stack rebuilt around one Gaussian log-density whose two costly terms are a solve and a log-determinant: 19 gaussx notebooks on sparse and intrinsic precisions, state space beyond the filter, sketching, spectra and stochastic estimates, BayesCG and GP predictions at scale, with what is owned elsewhere and what is missing."
label: "tutorials-linalg"
date: "2026-12-08"
keywords: ["tutorials", "linear algebra", "gaussx", "sparse Cholesky", "GMRF", "sketching", "randomised SVD", "Lanczos", "Hutch++", "BayesCG", "state space"]
---

+++ {"part": "abstract"}

Almost everything numerical in the stack comes down to one Gaussian log-density, whose two costly terms are a solve and a log-determinant with one covariance.
This page follows that density through two tracks, the exact track that keeps the covariance as an operator whose structure gives a cheap solve, and the products-only track that sees it through matrix-vector products, by random sketches, Lanczos and probe estimates and a probabilistic solver.
gaussx owns all 19 notebooks, in six parts: sparse and intrinsic precisions (3), state space beyond the filter (4), sketching and randomised factorisations (5), spectra, matrix functions and stochastic estimates (4), BayesCG (1) and GP predictions at scale (2).
The foundations (gaussx Parts 0 to 5) are on the Gaussian-process page, and the elliptic solves, the latent Gaussian models and the retrievals are on the PDE and optimisation pages.
Four items are owned elsewhere and four are missing.

+++

The parts were checked against gaussx's `origin/main` at `3936379` (5 December 2026), its three package `__init__.py` exports, its README, `docs/vision.md`, `docs/architecture.md`, `docs/design/unified-solvers.md`, its 23 notebooks under `docs/notebooks/`, and the R-INLA fixtures under `scripts/golden/inla/`.
Every gaussx name on this page is exported by `gaussx_sketch`, `gaussx_linalg` or `gaussx_infer`, and so by the thin `gaussx` that re-exports all three.

Status marks (port, new, exists, missing) are defined on [the map](#library-tutorials).
The source codes are G for the gaussx docs notebooks and P for the pyrox docs.
IDs quoted from a subject list carry that list's name, such as `GP 1.20`; the new rows have no ID, because no master list names them.

Ownership notes.

- gaussx is three packages in a chain: gaussx-sketch (random sketches and randomised factorisations) imports neither of the others, gaussx-linalg (operators, primitives, solver strategies, preconditioners, sparse Cholesky) imports gaussx-sketch, and gaussx-infer (Gaussians, GP and state-space recipes, quadrature, ensembles, Laplace) imports gaussx-linalg. Each part names the packages it teaches.
- The NumPyro distributions (`MultivariateNormal`, `MultivariateNormalPrecision`, `MarkovGaussian`, the `LGSSM` family) moved to pyrox-gauss; `gaussx` raises an error that says so, and no part teaches them.
- filterax's ensemble primitives are thin wrappers of gaussx-infer's functions of the same names, so the ensemble Kalman analyses are taught in filterax and listed under [Owned elsewhere](#tutorials-linalg-elsewhere); the algebra they rest on (low rank and Woodbury) is gaussx Part 1 on the GP page.
- Several GP recipes of gaussx-infer are taught as models in pyrox, one rung up (LOVE and leave-one-out, Kronecker GPs, OILMM, uncertain inputs); this page adds only what pyrox does not teach, the prediction caches and the stochastic predictive variances (Part 14).

(tutorials-linalg-before)=
## Before this page

The foundations are not repeated here.
gaussx Parts 0 to 5 are the "before this page" of every part below: [Part 0](#tutorials-gp-gaussx-0) the Gaussian and its conditioning, [Part 1](#tutorials-gp-gaussx-1) the dense, Kronecker and low-rank operators, [Part 2](#tutorials-gp-gaussx-2) the banded and SPDE precisions, [Part 3](#tutorials-gp-gaussx-3) Toeplitz and circulant operators, [Part 4](#tutorials-gp-gaussx-4) the Kalman machinery and [Part 5](#tutorials-gp-gaussx-5) iterative solvers and stochastic log-determinants, all on the Gaussian-process page.
The parts that sit on the other pages and continue this one are [Part 6](#tutorials-gp-gaussx-6) inference mechanics, [Part 7](#tutorials-bnn-gaussx-7) Bayesian linear models, [Part 8](#tutorials-var-gaussx-8) covariances for assimilation, [Part 11](#tutorials-pde-gaussx-11) elliptic solves on grids (the PDE page), and [Part 16](#tutorials-optim-gaussx-16) latent Gaussian models and [Part 17](#tutorials-optim-gaussx-17) observation operators and linear retrievals (the optimisation page).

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
| Structure, exactly | Σ is an operator whose type gives its solve and log-det | general sparse, intrinsic and constrained precisions | gaussx Part 10 |
| Structure in time | Σ is a Markov chain unrolled | path draws, interpolation, exact discretisation | gaussx Part 15 |
| Products, compressed | a random low-rank stand-in for Σ | sketches, range finder, Nyström, CUR | gaussx Part 9 |
| Products only | Σ is seen through v ↦ Σv | eigenpairs, f(A)v, traces and diagonals with error bars | gaussx Part 12 |
| The solver's own error | the solve returns a Gaussian | BayesCG | gaussx Part 13 |
| A recipe at scale | what is built on the density | prediction caches, stochastic predictive variances | gaussx Part 14 |

After the foundations the page splits into two tracks that answer different questions, and most real problems use both.

| | Exact structure | Products only |
| --- | --- | --- |
| What it needs | the operator's type | a matvec v ↦ Σv |
| Cost set by | the structure (factor sizes, bandwidth, fill-in) | iterations times the cost of a matvec |
| What it returns | the answer, to round-off | an iterate or an estimate, with its error |
| Package | gaussx-linalg operators and primitives | gaussx-linalg strategies, gaussx-sketch |
| Typical geoscience job | a GP on a regular grid, a Markov chain in time, a GMRF on a mesh | EOFs of a long record, a Hessian's leading modes, a posterior variance map |

The exact track here is Parts 10 and 15; the products-only track is Parts 9, 12 and 13; Part 14 takes either.
The parts are taught in that order, exact first, and each builds only on the parts before it and on gaussx Parts 0 to 5: sketching (Part 9) needs Parts 0 and 1, sparse and intrinsic precisions (Part 10) need Part 2, and state space beyond the filter (Part 15) needs Part 4.
Part numbers are the library's own, so the order on the page is not the numeric order.

**Why the two tracks meet.** A preconditioner is the exact track serving the matrix-free one: a Nyström factor from a sketch, a pivoted Cholesky, a fast diagonalisation of a nearby operator or a V-cycle stands in for $\gmat{\Sigma}^{-1}$ inside CG. A structured operator is the matrix-free track's best friend for the same reason: its matvec is cheap, so an iterative solve on a sum of structured pieces costs little even when the sum itself has no exact path.

**Geoscience reading.** A background covariance in data assimilation is the same object as a GP prior, a streamfunction inversion is the same solve as the posterior mean of an SPDE field, and a satellite retrieval's averaging kernel is the same Schur complement as a GP's posterior covariance, which is why one library serves all three.

(tutorials-linalg-gaussx)=
## gaussx: exact structure, then products only (19 notebooks)

(tutorials-linalg-gaussx-10)=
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
- gaussx Part 16 ([the optimisation page](#tutorials-optim-gaussx-16)): the latent Gaussian models that put a likelihood on these fields.

(tutorials-linalg-gaussx-15)=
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

(tutorials-linalg-gaussx-9)=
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

(tutorials-linalg-gaussx-12)=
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

(tutorials-linalg-gaussx-13)=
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
- integrix (no numbered series yet): `ODEFilter`, the probabilistic ODE solver on the prior of [Part 15.03](#tutorials-linalg-gaussx-15).

(tutorials-linalg-gaussx-14)=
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
- gaussx Part 12.02 (below): the probe estimators these variances specialise.

(tutorials-linalg-elsewhere)=
## Owned elsewhere

- **filterax**: the ensemble Kalman analyses of gaussx-infer (`ensemble_covariance`, `ensemble_cross_covariance`, `ensemble_kalman_gain`, `localized_kalman_gain`, `ledoit_wolf_shrinkage`, `enkf_analysis`, `etkf_analysis`, `etkf_transform`, `ensemble_rts_step`, `inflate_multiplicative`, `inflate_rtps`, `inflate_rtpp`, `eki_step`, `tikhonov_augment`, `discrepancy_step_size`) are taught through filterax's wrappers of the same names, in filterax [Parts 1 to 5](#tutorials-filter-filterax-1); G `ensemble_kalman` is ported to filterax Part 12.00.
- **pyrox, as GP models**: LOVE and leave-one-out (`love_cache`, `love_variance`, `leave_one_out_cv`) in pyrox Part 3.03 (port G `love_crossval`); Kronecker GPs (`kronecker_mll`, `kronecker_posterior_predictive`) in pyrox Parts 4.00 and 4.01 (port G `gp_2d_grid`, G `structured_gp`); OILMM (`oilmm_project`, `oilmm_back_project`) in pyrox Part 2.04; uncertain inputs in pyrox Part 12.00 (port G `uncertainty_propagation`). All on [the GP page](#tutorials-gp-pyrox).
- **pyrox, the SDE kernel algebra**: `SumSDE`, `ProductSDE`, `PeriodicSDE`, `QuasiPeriodicSDE`, `CosineSDE` and `ConstantSDE` in pyrox Part 7.00 Matérn and the SDE kernel zoo (exists P `ssm/markov_gp_sde_kernels`).
- **pyrox-gauss**: the NumPyro distributions that moved out of gaussx.

(tutorials-linalg-missing)=
## Missing

Reported, not written; nothing exported by the three packages at `3936379` implements these.

- Hierarchical-matrix operators (HODLR or H-matrices) for kernel matrices of scattered points in two and three dimensions, the exact-track route for irregular station networks.
- A fill-reducing ordering sparser than RCM without `scikit-sparse`: AMD needs CHOLMOD, and nested dissection, which the `symbolic_cholesky` docstring names as much sparser on 2-D meshes, is not offered.
- A Vecchia or nearest-neighbour precision for irregular points, already listed as missing on [the GP page](#tutorials-gp-missing); the `_predictive_variance` module docstring names a Vecchia precision as a case for `selected_inverse`, but gaussx does not build one.
- Algebraic multigrid is listed on [the PDE page](#tutorials-pde-gaussx-11) with the elliptic solves, where `galerkin_levels` needs the caller's prolongations.
