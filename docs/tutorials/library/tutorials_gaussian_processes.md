---
title: "Gaussian processes: the tutorial map"
subtitle: "GeoStack · library tutorials · 8 December 2026"
short_title: "Gaussian processes"
description: "The tutorial map of the Gaussian-process master list: 138 notebooks owned by pyrox, kernellib and gaussx, with the sections owned elsewhere and the features still missing."
label: "tutorials-gp"
date: "2026-12-08"
keywords: ["tutorials", "Gaussian processes", "pyrox", "kernellib", "gaussx"]
---

+++ {"part": "abstract"}

This page maps the Gaussian-process tutorial master list onto the libraries that will teach it.
pyrox owns 66 notebooks on GP models, kernellib owns 32 on kernels and kernel methods, and gaussx owns 40 on the Gaussian and structured linear algebra underneath.
Other sections belong to pyrox-gauss, integrix, filterax, pyrox-xtreme, the research notebook and the Bayesian linear models list, and a few are dropped.
Six features of pyrox and two of kernellib are missing and are reported, not written.

+++

The master list is `research_notebook/projects/gaussian_processes/TUTORIAL_MASTER_LIST.md`, and its owners were checked against the stack's capability indexes and each repo's `origin/main` on 8 December 2026.
The status marks (port, new, exists, missing) and the source codes (R research notebook, G gaussx docs, P pyrox docs, K kernellib docs) are defined on [the map](#library-tutorials).

(tutorials-gp-pyrox)=
## pyrox: Gaussian processes (66 notebooks)

**Part 0 · GP priors and kernels** (pyrox-gp on kernellib)
- 00 Kernel cookbook as priors [2.1] new, drafted on a local branch (`docs/tutorials-part2-kernels`); it will be trimmed to the GP-specific parts and link to kernellib's catalogue (kernellib Part 0.01)
- 01 Composing priors: sums, products, warps, pytree composition [2.2, 2.13] new
- 02 ARD, lengthscales and hyperparameter priors [2.3] new
- 03 Deep kernels [2.6] port R `pyroxgp/04_svgp_rff_nn`
- 04 Multi-output: LMC, ICM, OILMM, with project and back-project [2.8, 2.9] exists P `multioutput_gp`
- 05 GPs on graphs, meshes and spheres [2.16, 2.17] new

**Part 1 · Exact GP regression** (pyrox-gp)
- 00 Conditioning and the posterior [3.2] exists P `exact_gp_regression`, P `conditioning`
- 01 The marginal likelihood, type-II ML and empirical Bayes [3.3, 3.9] new
- 02 Mean functions [3.8] new
- 03 Anatomy of the predictive, leave-one-out (LOVE) and calibration [3.13, 3.4, 3.5] new, port G `love_crossval`
- 04 Model selection: evidence and Bayes factors [3.12] new
- 05 Heteroscedastic noise [3.6] new
- 06 Batch GPs with `vmap` [3.10] new
- 07 Choosing the solver at scale [3.11, 5.15] exists P `gp_solver_choices`
- 08 Derivative observations and monotone GPs [3.14] exists P `gp_derivatives`
- 09 Linear-operator observations (PDE constraints) [3.17] new (operator support unverified)

**Part 2 · Structured GPs** (pyrox-gp, pyrox-lgm)
- 00 Kronecker GPs on grids and their marginal likelihood [4.1, 4.5] port G `gp_2d_grid`
- 01 Kronecker plus low-rank, sums of Kroneckers, separable and additive space-time [4.2, 4.3, 4.4] port G `structured_gp`
- 02 KISS-GP on grids [4.6] new (P explainer `averaging_kernel_kiss_gp` exists)
- 03 Toeplitz GPs in 1-D [4.7] new
- 04 SPDE Matérn on a mesh, as a GMRF [4.8] exists P `lgm_mcmc_inla` (pyrox-lgm)

**Part 3 · Sparse GPs** (pyrox-gp)
- 00 Inducing points: DTC, FITC and VFE [5.4] new
- 01 SVGP and whitening [5.5, 5.6, 5.7] port R `pyroxgp/01_svgp_standard`
- 02 Collapsed against uncollapsed bounds [5.8, 5.19] new
- 03 Mini-batch stochastic VI [5.9] port R `pyroxgp/02_svgp_batched`
- 04 Guide families: full-rank, mean-field, whitened, natural, delta [5.10, 6.14] new
- 05 Inter-domain and decoupled features [5.14] new

**Part 4 · Spectral GPs** (pyrox-gp on kernellib's spectral tools)
- 00 Spectral mixture kernels, fitted to data [7.5, 7.6] exists P `spectral_kernel_models`
- 01 Random-feature GPs: RFF, sparse spectrum (SSGP) and VSSGP [7.7, 7.8, 7.17] exists P `random_fourier_features`
- 02 Hilbert-space GPs and their convergence [7.12, 7.14] new
- 03 Variational Fourier and Laplacian-eigenfunction features [7.15, 7.16] new
- 04 Spherical-harmonic and Slepian inducing features [7.18, 7.19] port R `pyroxgp/03_svgp_spherical_harmonics`

**Part 5 · Non-Gaussian likelihoods** (pyrox-gp, pyrox-lgm)
- 00 The likelihood zoo [6.1] new
- 01 Classification [6.6] exists P `latent_gp_classification`
- 02 Laplace [6.7] exists P `advanced_gp_laplace`
- 03 Gauss–Newton [6.8] exists P `advanced_gp_gauss_newton`
- 04 Quasi-Newton [6.9] exists P `advanced_gp_qn`
- 05 Posterior linearisation [6.10] exists P `advanced_gp_pl`
- 06 Expectation propagation [6.17] exists P `advanced_gp_ep`
- 07 Variational GPs: the full VGP, natural-gradient and conjugate VI [6.23, 6.15, 6.16] new
- 08 INLA [6.22] exists P `lgm_mcmc_inla` (pyrox-lgm; shared with Part 2.04)

**Part 6 · Markov GPs** (pyrox-ssm)
- 00 Matérn and the SDE kernel zoo [8.6, 8.7] exists P `ssm/markov_gp_sde_kernels`
- 01 Markov GPs with Kalman filtering [8.9] exists P `ssm/markov_gp_kalman`
- 02 Hyperparameter training [8.10] exists P `ssm/markov_gp_training`
- 03 Non-Gaussian Markov GPs [8.11, 8.29, 8.30] exists P `ssm/markov_gp_nongauss`
- 04 Sparse variational Markov GPs [8.12] exists P `ssm/sparse_markov_gp`
- 05 Spatio-temporal SDE GPs [8.28] new
- 06 Changepoints, streaming, latent temporal GPs and non-LTI models [8.31–8.34] new
- 07 State-space models beyond GPs: one site, shared-plus-site, hierarchical, nonlinear, ensembles exists P `ssm/ssm_*` (7 notebooks)

**Part 7 · Sampling** (pyrox-gp)
- 00 Pathwise posterior sampling [9.1] exists P `gp_pathwise`
- 01 Pathwise sampling in NumPyro [9.2] exists P `gp_pathwise_numpyro`
- 02 Decoupled sampling for sparse GPs [9.3] new

**Part 8 · Uncertain inputs and latent variables** (pyrox-gp)
- 00 GP predictions at uncertain inputs [10.3, 10.4] port G `uncertainty_propagation`, R `uncertain_gp_inputs`
- 01 Uncertain inputs for sparse and variational GPs [10.7] new
- 02 GP-LVM and Bayesian GP-LVM [10.9, 10.12] new

**Part 9 · Probabilistic programming and ensembles** (pyrox, pyrox-gp)
- 00 Three ways to write a GP model [11.3, 11.1] exists P `regression_masterclass_*` (3 notebooks)
- 01 Hierarchical and multi-task GPs [11.4] new
- 02 NUTS over hyperparameters [11.5] new
- 03 Ensemble primitives [12.1] exists P `ensemble_primitives_tutorial`
- 04 Ensemble MAP and VI runners [12.2] exists P `ensemble_runner_tutorial`

**Part 10 · Applications** (pyrox, with diagnostix for scores)

Kept in pyrox for now (owner decision, 8 December 2026) and a candidate to move. The candidates, once the stack-wide map exists, are scoring to diagnostix's tutorials, Bayesian optimisation and sensor placement to a decision-making series, emulators and multi-fidelity to the research notebook or a GeoModels repo.

- 00 Scoring a GP's predictions: CRPS, coverage, calibration [15.1–15.4] new, on diagnostix's `crps_gaussian`, `coverage`, `rank_histogram`
- 01 Spatio-temporal preprocessing [13.1] exists P `spatiotemporal_preprocessing`
- 02 Bayesian optimisation: EI, UCB and Thompson sampling [14.12, 14.18–14.20] new
- 03 A GP emulator of a numerical model, and multi-fidelity [14.9, 14.16] new
- 04 Sensor placement by mutual information [14.23] new
- 05 Missing data with a masked likelihood [14.15] new

(tutorials-gp-kernellib)=
## kernellib: kernels and kernel methods (32 notebooks)

**Part 0 · Kernels as functions**
- 00 Kernels in JAX exists K `kernels_and_jax`
- 01 The kernel catalogue: stationary families and positive definiteness [2.1, maths side] new
- 02 Composition: sums, products, scaling, warps and active dimensions as pytrees [2.2, 2.13] new
- 03 Non-stationary kernels: Gibbs, Paciorek–Schervish, modulated [2.4] new
- 04 Lengthscale heuristics [new] new, on `estimate_lengthscale`, `lengthscale_grid`

**Part 1 · Kernel matrices and operators**
- 00 Kernel operators: implicit, batched and mixed-precision matvecs exists K `matrix_free_gp`

**Part 2 · Feature maps**
- 00 Random Fourier and orthogonal random features [7.11] new
- 01 FastFood [7.10] new
- 02 Nyström and landmark selection [7.9] exists K `kernel_approximations` (dups G `kernel_approximations`, P `kernel_approximation`)

**Part 3 · The spectral view**
- 00 Bochner's theorem and spectral densities [7.1] new
- 01 Wiener–Khinchin, the periodogram and aliasing [7.2, 7.4] new
- 02 Mercer and Karhunen–Loève, Laplace eigenfunctions and the periodic Fourier basis [7.3, 7.13] new
- 03 Kernels on the sphere: spherical harmonics, Funk–Hecke and Slepian features [7.19–7.21] new

**Part 4 · Kernel regression at scale**
- 00 Kernel ridge regression [3.1] port G `kernel_regression`
- 01 Falkon [5.17] exists K `regression_at_scale` (part)
- 02 EigenPro [5.16] exists K `regression_at_scale` (part)
- 03 scikit-learn workflows exists K `sklearn_workflows`

**Part 5 · Kernel statistics**
- 00 Centring, HSIC and independence tests [2.11, 2.12] new
- 01 MMD and two-sample tests with permutations [2.12] new
- 02 Distance covariance and energy distance exists K `similarity_measures`
- 03 CKA and representation similarity exists K `representation_similarity`
- 04 Dependence penalties exists K `dependence_penalties`

**Part 6 · Embeddings**
- 00 Kernel PCA [2.11] new
- 01 Laplacian and Schrödinger eigenmaps, locality-preserving projections exists K `graph_embeddings`, K `spatial_spectral_eigenmaps`

**Part 7 · Graphs and meshes**
- 00 Building graphs: k-NN, radius, Gabriel, Delaunay new
- 01 Graph Laplacians and graph kernels: heat, Matérn, diffusion, random walk [2.16, kernel side] new
- 02 Mesh kernels from finite elements exists K `graphs_and_spatial`

**Part 8 · Geostatistics**
- 00 Variograms, fitted and empirical new
- 01 Great-circle and sphere kernels, anisotropy, tapering and localisation exists K `geo_kernels`

**Part 9 · Derivatives and vector fields**
- 00 Derivative kernels and sensitivity new
- 01 Curl-free, divergence-free and Helmholtz kernels [2.15] new

**Part 10 · Density**
- 00 Kernel density estimation new

(tutorials-gp-gaussx)=
## gaussx: the Gaussian and structured linear algebra (40 notebooks)

**Part 0 · Gaussian foundations** (gaussx-infer, gaussx-linalg)
- 00 The multivariate Gaussian: density, sampling, conditioning [0.1] port R `multivariate_gaussian`
- 01 Quadratic forms, entropy and KL [0.3] port R `gaussian_quantities`
- 02 Parameterisations: mean–covariance, natural, expectation [0.4] port R `natural_parameters`, G `exponential_family`
- 03 Bayesian updates, sequential and batch [0.6] port R/G `bayesian_updates`
- 04 Conditionals and the Schur complement [0.7] port R/G `conditional_distributions`, G `sugar_ops`
- 05 Sampling structured Gaussians [0.8] port R `structured_sampling`
- 06 Covariance updates and the Joseph form [0.5] port R `joseph_form_update`
- 07 Cholesky, log-determinant and trace [0.9] port R `cholesky_logdet_trace`
- 08 Differentiating through a solve [0.10] port R/G `differentiating_solve`
- 09 Jitter, safe Cholesky and conditioning [0.11] port R `numerical_stability`
- 10 Stable squared distances [0.12] port R `stable_rbf_distances`

**Part 1 · Structured linear operators** (gaussx-linalg, gaussx-sketch)
- 00 Operators, tags and dispatch [1.1] port G `operator_zoo`, G `basics`
- 01 Lazy algebra [1.2] port R `lazy_algebra`
- 02 Kronecker sums against sums of Kroneckers [1.3] port R
- 03 Toeplitz [1.4] port R `toeplitz`
- 04 Block-tridiagonal operators and the UDL decomposition [1.5, 1.11] port R `block_tridiag`
- 05 Masked operators for missing data [1.6] port R `masked_operator`
- 06 Kronecker eigendecompositions [1.8] port G `kronecker_eigen`
- 07 Woodbury [1.9] port G `woodbury_solve`
- 08 Sandwiches and the discrete Lyapunov solve [1.10, 1.12] new
- 09 Matrix-free operators [1.13] port R `implicit_kernel`
- 10 Solver strategies: dense, CG, Lanczos, auto [1.14, 1.18] port G `solver_strategies`, G `solver_comparison`
- 11 Preconditioned CG and BBMM [1.15, 1.16] new
- 12 Indefinite systems: MINRES and LSMR [1.17] new
- 13 Stochastic log-determinants [1.19, 1.23] new
- 14 Randomised linear algebra [1.20] new (gaussx-sketch)
- 15 Roots, inverse roots and their matmuls [1.21, 1.22] new

**Part 2 · Inference mechanics** (gaussx-infer)
- 00 Integrators: Gauss–Hermite, Monte Carlo, unscented, Taylor, cubature [6.2–6.4] new
- 01 Statistical linear regression and moment matching [6.5, 10.1, 10.2] new
- 02 Newton, Gauss–Newton and GGN diagonals [6.11–6.13] new
- 03 EP from the cavity up [6.18] port G `expectation_propagation`
- 04 Natural-gradient VI [6.15] port G `natural_gradient_vi`
- 05 SVGP as linear algebra: whitening and the collapsed bound [5.6, 5.8] port G `sparse_variational_gp`, G `whitened_svgp`
- 06 Matheron's rule and joint conditional sampling [9.4, 9.5] new

**Part 3 · Kalman machinery** (gaussx-infer)
- 00 Kalman filter and RTS smoother [8.1] port G `kalman_filter`
- 01 State-space parameterisations, pairwise marginals and sites [8.2, 8.3] new
- 02 SDE autocovariance, process noise and linearised SDEs [8.4, 8.5, 8.8] new
- 03 Parallel and square-root filters, SpInGP and mean-field filters [8.14–8.17] port G `parallel_kalman`
- 04 Nonlinear filters and smoothers: extended, unscented, cubature [8.18–8.22] new
- 05 Steady state: infinite-horizon filters and the DARE [8.25–8.27] new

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
