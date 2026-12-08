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

(tutorials-gp-pyrox-0)=
### Part 0 · GP priors and kernels (pyrox-gp on kernellib)

A GP prior is chosen through its kernel, and this part shows how to build, compose and fit kernels as priors before any data is seen.

**Key equations**
- RBF: $k(\vect{x}, \vect{x}\prime) = \sigma^2 \exp(-\frac{1}{2\ell^2} {\Vert \vect{x} - \vect{x}\prime \Vert}^2)$
- Matérn: $k_\nu(r) = \sigma^2 \frac{2^{1-\nu}}{\Gamma(\nu)} (\sqrt{2\nu} r/\ell)^\nu K_\nu(\sqrt{2\nu} r/\ell)$ with $\nu \in \{1/2, 3/2, 5/2\}$
- ARD distance: ${\Vert \vect{x} - \vect{x}\prime \Vert}^2_{\Lambda} = \sum_d (x_d - x\prime_d)^2 / \ell_d^2$
- Deep kernel: $k_\theta(\vect{x}, \vect{x}\prime) = k_{\mathrm{base}}(\phi_\theta(\vect{x}), \phi_\theta(\vect{x}\prime))$
- Linear model of coregionalisation: $f_p(\vect{x}) = \sum_q a_{pq} g_q(\vect{x})$, with ICM as the rank-one case $\mat{K} = \mat{B} \otimes \mat{K}_{XX}$
- Graph heat kernel: $k(u, v) = [\exp(-t \mat{L})]_{uv}$ with $\mat{L} = \mat{D} - \mat{A}$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Kernel cookbook as priors | 2.1 | new | RBF, Matérn, periodic, linear, polynomial as priors |
| 01 | Composing priors: sums, products, warps, pytree composition | 2.2, 2.13 | new | sums, products, warps, kernels as pytrees |
| 02 | ARD, lengthscales and hyperparameter priors | 2.3 | new | ARD, lengthscale reading, priors on ℓ and σ² |
| 03 | Deep kernels | 2.6 | port R `pyroxgp/04_svgp_rff_nn` | neural-warped inputs, base kernel on features |
| 04 | Multi-output: LMC, ICM, OILMM, with project and back-project | 2.8, 2.9 | exists P `multioutput_gp` | LMC, ICM, OILMM, orthogonal project and back-project |
| 05 | GPs on graphs, meshes and spheres | 2.16, 2.17 | new | heat kernel, geodesic-distance kernels, Laplacian |

**Note on 00.** The notebook is drafted on a local branch (`docs/tutorials-part2-kernels`); it will be trimmed to the GP-specific parts and link to kernellib's catalogue (kernellib Part 0.01).

(tutorials-gp-pyrox-1)=
### Part 1 · Exact GP regression (pyrox-gp)

A GP prior conditioned on noisy observations gives a closed-form posterior, and the same Gram matrix gives the evidence that fits the hyperparameters.

**Key equations**
- Prior and noise: $f \sim \mathcal{GP}(0, k)$, $y = f(\vect{x}) + \varepsilon$, $\varepsilon \sim \mathcal{N}(0, \sigma^2)$
- Posterior mean: $m_*(\vect{x}_*) = \vect{k}_*^\top (\mat{K}_{XX} + \sigma^2 \mat{I})^{-1} \vect{y}$
- Posterior variance: $v_*(\vect{x}_*) = k(\vect{x}_*, \vect{x}_*) - \vect{k}_*^\top (\mat{K}_{XX} + \sigma^2 \mat{I})^{-1} \vect{k}_*$
- Log marginal likelihood: $\log p(\vect{y}) = -\frac{1}{2} \vect{y}^\top (\mat{K}_{XX} + \sigma^2 \mat{I})^{-1} \vect{y} - \frac{1}{2} \log |\mat{K}_{XX} + \sigma^2 \mat{I}| - \frac{N}{2} \log 2\pi$
- Leave-one-out mean: $\mu_{-i} = y_i - [\mat{A}^{-1} \vect{y}]_i / [\mat{A}^{-1}]_{ii}$ with $\mat{A} = \mat{K}_{XX} + \sigma^2 \mat{I}$
- Heteroscedastic noise: $y = f(\vect{x}) + g(\vect{x}) \varepsilon$, $\log g \sim \mathcal{GP}(0, k_g)$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Conditioning and the posterior | 3.2 | exists P `exact_gp_regression`, P `conditioning` | Schur conditioning, posterior mean and variance |
| 01 | The marginal likelihood, type-II ML and empirical Bayes | 3.3, 3.9 | new | data fit against complexity, priors on ℓ and σ² |
| 02 | Mean functions | 3.8 | new | constant, linear and NN means; posterior shift |
| 03 | Anatomy of the predictive, leave-one-out (LOVE) and calibration | 3.13, 3.4, 3.5 | new, port G `love_crossval` | anatomy of the predictive, LOO, PIT, coverage |
| 04 | Model selection: evidence and Bayes factors | 3.12 | new | evidence, Bayes factors, WAIC |
| 05 | Heteroscedastic noise | 3.6 | new | two coupled latent GPs, log-noise GP |
| 06 | Batch GPs with `vmap` | 3.10 | new | vmap over B independent GPs |
| 07 | Choosing the solver at scale | 3.11, 5.15 | exists P `gp_solver_choices` | dense, CG or SLQ solver by size; tile Cholesky, CGLB |
| 08 | Derivative observations and monotone GPs | 3.14 | exists P `gp_derivatives` | f′ ≥ 0 observations, monotone GPs |
| 09 | Linear-operator observations (PDE constraints) | 3.17 | new | observing 𝓛f; operator support unverified; operator support unverified |

(tutorials-gp-pyrox-2)=
### Part 2 · Structured GPs (pyrox-gp, pyrox-lgm)

When the covariance has algebraic structure on a grid or a mesh, Kronecker, Toeplitz and sparse-precision algebra make exact inference cheap.

**Key equations**
- Grid GP: $\mat{K} = \mat{K}_x \otimes \mat{K}_t$, solved in $O(n_x^3 + n_t^3)$ through Roth's lemma
- Kronecker plus low rank: $\mat{K} = \mat{K}_0 + \mat{U}\mat{U}^\top$, with the posterior by Woodbury
- Sum of Kroneckers: $\mat{K} = \sum_i \mat{K}_i^x \otimes \mat{K}_i^t$, and additive $f(\vect{x}, t) = f_{\mathrm{trend}}(t) + f_{\mathrm{seasonal}}(t) + f_{\mathrm{spatial}}(\vect{x}, t)$
- KISS-GP: $\mat{K} \approx \mat{W} \mat{K}_{UU} \mat{W}^\top$ with local interpolation weights $\mat{W}$ onto grid points $U$
- Toeplitz matvec: $\mat{T}\vect{v} = \mathrm{IFFT}(\hat{\vect{t}} \odot \mathrm{FFT}(\vect{v}))$ in $O(N \log N)$
- SPDE Matérn: $(\kappa^2 - \Delta)^{\alpha/2} f(\vect{x}) = \mathcal{W}(\vect{x})$, with FEM precision $\mat{Q} = \kappa^4 \mat{C} + 2\kappa^2 \mat{G} + \mat{G}\mat{C}^{-1}\mat{G}$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Kronecker GPs on grids and their marginal likelihood | 4.1, 4.5 | port G `gp_2d_grid` | K_x ⊗ K_t, Roth's lemma, Kronecker marginal likelihood |
| 01 | Kronecker plus low-rank, sums of Kroneckers, separable and additive space-time | 4.2, 4.3, 4.4 | port G `structured_gp` | Kronecker + low rank, sums of Kroneckers, trend + seasonal |
| 02 | KISS-GP on grids | 4.6 | new | interpolation weights onto a grid, structured matvec; P explainer `averaging_kernel_kiss_gp` exists |
| 03 | Toeplitz GPs in 1-D | 4.7 | new | FFT matvec, stationary 1-D lattice |
| 04 | SPDE Matérn on a mesh, as a GMRF | 4.8 | exists P `lgm_mcmc_inla` | SPDE to Matérn, FEM precision, sparse GMRF; pyrox-lgm |

(tutorials-gp-pyrox-3)=
### Part 3 · Sparse GPs (pyrox-gp)

Inducing variables replace the full Gram matrix with an m-point summary, and the notebooks move from the collapsed bound to stochastic variational inference.

**Key equations**
- Inducing variables: $\vect{u} = f(\mat{Z})$, FITC $\mat{K} \approx \mat{Q}_{XX} + \mathrm{diag}(\mat{K}_{XX} - \mat{Q}_{XX})$, $\mat{Q}_{XX} = \mat{K}_{XZ} \mat{K}_{ZZ}^{-1} \mat{K}_{ZX}$
- SVGP bound: $\mathcal{L} = \sum_i \mathbb{E}_{q(f_i)}[\log p(y_i \mid f_i)] - \mathrm{KL}(q(\vect{u}) \Vert p(\vect{u}))$
- Whitening: $\vect{u} = \mat{L}_{ZZ} \tilde{\vect{u}}$, $\tilde{\vect{u}} \sim \mathcal{N}(\vect{0}, \mat{I})$
- Collapsed bound: $\mathcal{L} = \log \mathcal{N}(\vect{y}; \vect{0}, \mat{Q}_{XX} + \sigma^2 \mat{I}) - \frac{1}{2\sigma^2} \mathrm{tr}(\mat{K}_{XX} - \mat{Q}_{XX})$
- Mini-batch bound: $\hat{\mathcal{L}} = \frac{N}{B} \sum_{i \in \mathcal{B}} \mathbb{E}_{q(f_i)}[\log p(y_i \mid f_i)] - \mathrm{KL}(q(\vect{u}) \Vert p(\vect{u}))$
- Inter-domain features: $u_j = \langle f, g_j \rangle_{\mathcal{H}}$, with separate bases for the mean and the covariance in the decoupled form

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Inducing points: DTC, FITC and VFE | 5.4 | new | DTC, FITC, VFE, Q_XX against K_XX |
| 01 | SVGP and whitening | 5.5, 5.6, 5.7 | port R `pyroxgp/01_svgp_standard` | Hensman bound, whitening, BLR view |
| 02 | Collapsed against uncollapsed bounds | 5.8, 5.19 | new | Titsias against Hensman, bias and variance |
| 03 | Mini-batch stochastic VI | 5.9 | port R `pyroxgp/02_svgp_batched` | minibatch gradients, N/B scaling |
| 04 | Guide families: full-rank, mean-field, whitened, natural, delta | 5.10, 6.14 | new | full-rank, mean-field, whitened, natural, delta, decoupled |
| 05 | Inter-domain and decoupled features | 5.14 | new | inducing variables as projections, decoupled mean and covariance |

(tutorials-gp-pyrox-4)=
### Part 4 · Spectral GPs (pyrox-gp on kernellib's spectral tools)

A stationary kernel is a spectral density, so the same object gives spectral mixtures, random features, Hilbert-space bases and variational Fourier features.

**Key equations**
- Spectral mixture: $S(\omega) = \sum_q w_q \mathcal{N}(\omega; \mu_q, \Sigma_q)$, with a closed-form $k(\tau)$ by inverse Fourier transform
- Random Fourier features: $\phi(\vect{x}) = \sqrt{2/D} \cos(\mat{W}\vect{x} + \vect{b})$, $\omega \sim S(\omega)$, $k(\vect{x}, \vect{x}\prime) \approx \phi(\vect{x})^\top \phi(\vect{x}\prime)$
- Hilbert-space GP: $k(\vect{x}, \vect{x}\prime) \approx \sum_{j=1}^M S(\sqrt{\lambda_j}) \phi_j(\vect{x}) \phi_j(\vect{x}\prime)$ with Laplacian eigenpairs $(\lambda_j, \phi_j)$
- Variational Fourier features: $u_j = \int f(x) \cos(j\pi x / L) \mathrm{d}x$ on $[-L, L]$, giving a diagonal $\mat{K}_{UU}$
- Spherical harmonics: zonal kernel $k(\vect{x}, \vect{x}\prime) = \sum_\ell a_\ell P_\ell(\vect{x}^\top \vect{x}\prime)$, diagonal in $\ell$ by Funk–Hecke

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Spectral mixture kernels, fitted to data | 7.5, 7.6 | exists P `spectral_kernel_models` | S(ω) as a Gaussian mixture, fitting to data |
| 01 | Random-feature GPs: RFF, sparse spectrum (SSGP) and VSSGP | 7.7, 7.8, 7.17 | exists P `random_fourier_features` | RFF, sparse spectrum, variational frequencies |
| 02 | Hilbert-space GPs and their convergence | 7.12, 7.14 | new | Laplacian eigenpairs, O(NM + M³), convergence in M |
| 03 | Variational Fourier and Laplacian-eigenfunction features | 7.15, 7.16 | new | VFF, eigenfunction inducing variables, diagonal K_UU |
| 04 | Spherical-harmonic and Slepian inducing features | 7.18, 7.19 | port R `pyroxgp/03_svgp_spherical_harmonics` | VISH, Slepian concentration on a region, zonal kernels |

(tutorials-gp-pyrox-5)=
### Part 5 · Non-Gaussian likelihoods (pyrox-gp, pyrox-lgm)

Once the likelihood is not Gaussian the posterior has no closed form, and each notebook is one way of approximating it with a Gaussian.

**Key equations**
- Factorised likelihood: $p(\vect{y} \mid \vect{f}) = \prod_i p(y_i \mid f_i)$, with Bernoulli $\sigma(f)$, Poisson $\exp(f)$, Student-t, softmax
- Laplace: $q(\vect{f}) = \mathcal{N}(\hat{\vect{f}}, -\mat{H}^{-1})$, $\hat{\vect{f}} = \arg\max p(\vect{f} \mid \vect{y})$, $\mat{H} = \nabla^2 \log p(\vect{f} \mid \vect{y})$
- Gauss–Newton: $\mat{H} \approx \mat{J}^\top \mat{R} \mat{J}$, and posterior linearisation $p(\vect{y} \mid \vect{f}) \approx \mathcal{N}(\vect{y}; \mat{A}\vect{f} + \vect{b}, \Omega)$
- Expectation propagation: cavity $q^{-i}(f_i) \propto q(f_i) / t_i(f_i)$, tilted $\hat{q}(f_i) \propto q^{-i}(f_i) p(y_i \mid f_i)$, moment-matched site
- Natural gradient: $\tilde{\nabla} \mathcal{L} = \mat{F}^{-1} \nabla \mathcal{L}$ with $\mat{F}$ the Fisher matrix
- INLA: $p(\theta \mid \vect{y}) \approx p(\vect{y} \mid \vect{x}^\star, \theta) p(\vect{x}^\star \mid \theta) p(\theta) / q(\vect{x}^\star \mid \vect{y}, \theta)$ at the Laplace mode $\vect{x}^\star$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | The likelihood zoo | 6.1 | new | Bernoulli, Poisson, Student-t, Beta, Gamma, softmax; ELL integrators |
| 01 | Classification | 6.6 | exists P `latent_gp_classification` | latent GP, Bernoulli link, multi-class softmax |
| 02 | Laplace | 6.7 | exists P `advanced_gp_laplace` | mode, Hessian, Newton with damping |
| 03 | Gauss–Newton | 6.8 | exists P `advanced_gp_gauss_newton` | GGN Hessian, J′RJ |
| 04 | Quasi-Newton | 6.9 | exists P `advanced_gp_qn` | quasi-Newton Hessian updates |
| 05 | Posterior linearisation | 6.10 | exists P `advanced_gp_pl` | statistical linear regression, sigma points |
| 06 | Expectation propagation | 6.17 | exists P `advanced_gp_ep` | cavity, tilted, moment matching |
| 07 | Variational GPs: the full VGP, natural-gradient and conjugate VI | 6.23, 6.15, 6.16 | new | full VGP, natural-gradient and CVI sites |
| 08 | INLA | 6.22 | exists P `lgm_mcmc_inla` | Laplace mode, grid over θ, latent marginals; pyrox-lgm; shared with Part 2.04 |

(tutorials-gp-pyrox-6)=
### Part 6 · Markov GPs (pyrox-ssm)

A Matérn GP in one dimension is the output of a linear SDE, so Kalman filtering gives exact inference in linear time.

**Key equations**
- Linear SDE: $d\vect{x} = \mat{F}\vect{x} \mathrm{d}t + \mat{L} \mathrm{d}\mat{W}$, $f(t) = \mat{H}\vect{x}(t)$
- Discretisation: $\mat{A}_k = \exp(\mat{F} \Delta t_k)$, $\mat{Q}_k = \mat{P}_\infty - \mat{A}_k \mat{P}_\infty \mat{A}_k^\top$
- Kalman update: $\mat{S} = \mat{H}\bar{\mat{P}}\mat{H}^\top + \mat{R}$, $\mat{K} = \bar{\mat{P}} \mat{H}^\top \mat{S}^{-1}$, $\vect{x}^+ = \bar{\vect{x}} + \mat{K}(\vect{y} - \mat{H}\bar{\vect{x}})$
- Marginal likelihood from the filter: $\log p(\vect{y}) = \sum_k \log \mathcal{N}(\vect{y}_k; \mat{H}\bar{\vect{x}}_k, \mat{S}_k)$
- Laplace plus Kalman: Newton on each site $p(y_k \mid f_k)$ for moments $(\mu_k, \tau_k)$, then a filter and smoother pass
- Streaming and changepoints: additive $f(t) = f_{\mathrm{trend}}(t) + f_{\mathrm{fast}}(t)$, and a fixed window $W$ of retained states

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Matérn and the SDE kernel zoo | 8.6, 8.7 | exists P `ssm/markov_gp_sde_kernels` | Matérn-3/2 and 5/2 as 2-D and 3-D SDEs, periodic, quasi-periodic |
| 01 | Markov GPs with Kalman filtering | 8.9 | exists P `ssm/markov_gp_kalman` | filter, RTS smoother, O(N) inference |
| 02 | Hyperparameter training | 8.10 | exists P `ssm/markov_gp_training` | gradient through the Kalman filter |
| 03 | Non-Gaussian Markov GPs | 8.11, 8.29, 8.30 | exists P `ssm/markov_gp_nongauss` | Laplace and EP sites, Kalman loop, case studies |
| 04 | Sparse variational Markov GPs | 8.12 | exists P `ssm/sparse_markov_gp` | ELBO over inducing time points |
| 05 | Spatio-temporal SDE GPs | 8.28 | new | space-time SDE kernels |
| 06 | Changepoints, streaming, latent temporal GPs and non-LTI models | 8.31–8.34 | new | additive Matérn, window of states, ℓ(t) as random walk |
| 07 | State-space models beyond GPs: one site, shared-plus-site, hierarchical, nonlinear, ensembles | — | exists P `ssm/ssm_*` (7 notebooks) | seven ssm_* notebooks: site, shared-plus-site, hierarchical, nonlinear, ensembles |

(tutorials-gp-pyrox-7)=
### Part 7 · Sampling (pyrox-gp)

Posterior sample paths are built from a prior sample plus a pathwise update, which scales better than drawing from the joint.

**Key equations**
- Pathwise update: $f_*(\vect{x}) = \sum_i w_i \phi_i(\vect{x}) + k(\vect{x}, \mat{X}) \gvect{\beta}$, $\gvect{\beta} = (\mat{K}_{XX} + \sigma^2 \mat{I})^{-1} (\vect{y} - \gmat{\Phi}\vect{w} - \gvect{\varepsilon})$
- Decoupled SVGP sampling: a parametric prior part and a non-parametric update from the inducing variables only

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Pathwise posterior sampling | 9.1 | exists P `gp_pathwise` | prior basis plus pathwise update |
| 01 | Pathwise sampling in NumPyro | 9.2 | exists P `gp_pathwise_numpyro` | pathwise draws as NumPyro sites |
| 02 | Decoupled sampling for sparse GPs | 9.3 | new | prior part and inducing-variable update |

(tutorials-gp-pyrox-8)=
### Part 8 · Uncertain inputs and latent variables (pyrox-gp)

A GP queried at a random input needs moments of the kernel, and the same moments make the latent-variable models tractable.

**Key equations**
- Uncertain test input: $\mathbb{E}[f_*] = \mathbb{E}_{\vect{x}_*}[m(\vect{x}_*)]$, $\mathrm{Var}[f_*] = \mathbb{E}[v(\vect{x}_*)] + \mathrm{Var}[m(\vect{x}_*)]$ for $\vect{x}_* \sim \mathcal{N}(\mu_*, \Sigma_*)$
- Moment chain: iterate moment-matched predictions $h$ steps ahead, tracking $(\mu_h, \Sigma_h)$
- Bayesian GP-LVM: $\mat{X} \sim q(\mat{X})$, $\mat{Y} = f(\mat{X}) + \varepsilon$, marginalised through $\Psi_0, \Psi_1, \Psi_2$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | GP predictions at uncertain inputs | 10.3, 10.4 | port G `uncertainty_propagation`, R `uncertain_gp_inputs` | mean and variance at x* ~ N(μ*, Σ*), moment matching |
| 01 | Uncertain inputs for sparse and variational GPs | 10.7 | new | uncertain inputs with inducing points |
| 02 | GP-LVM and Bayesian GP-LVM | 10.9, 10.12 | new | latent X, Ψ-statistics, ELBO |

(tutorials-gp-pyrox-9)=
### Part 9 · Probabilistic programming and ensembles (pyrox, pyrox-gp)

A GP is written three ways in NumPyro, hyperparameters get hierarchical priors and NUTS, and ensembles run many fits at once.

**Key equations**
- Marginal likelihood as a factor: `numpyro.factor("gp", log_p)` with `log_p` the GP evidence
- Hierarchical model: $\theta_g \sim p(\theta_g)$, $\theta_l \sim p(\theta_l \mid \theta_g)$, $y \sim p(y \mid \theta_l)$
- Ensemble predictive: $\hat{p}(y \mid \vect{x}) = \frac{1}{E} \sum_e p(y \mid \vect{x}, \theta_e)$
- Ensemble fits: $\theta_e = \mathrm{fit}(D, \mathrm{key}_e)$ for $e = 1, \dots, E$, by vmap over PRNG keys

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Three ways to write a GP model | 11.3, 11.1 | exists P `regression_masterclass_*` (3 notebooks) | tree_at, pyrox_sample, Parameterized; three styles |
| 01 | Hierarchical and multi-task GPs | 11.4 | new | global and local parameters, shared task structure |
| 02 | NUTS over hyperparameters | 11.5 | new | HMC, tree termination, hyperparameter posteriors |
| 03 | Ensemble primitives | 12.1 | exists P `ensemble_primitives_tutorial` | vmap over keys, ensemble predictive |
| 04 | Ensemble MAP and VI runners | 12.2 | exists P `ensemble_runner_tutorial` | MAP and VI runners over members |

(tutorials-gp-pyrox-10)=
### Part 10 · Applications (pyrox, with diagnostix for scores)

The earlier parts are put to work on scoring, optimisation, emulation and missing data.

Kept in pyrox for now (owner decision, 8 December 2026) and a candidate to move. The candidates, once the stack-wide map exists, are scoring to diagnostix's tutorials, Bayesian optimisation and sensor placement to a decision-making series, emulators and multi-fidelity to the research notebook or a GeoModels repo.

**Key equations**
- CRPS: $\int (F(z) - \mathbf{1}\{y \le z\})^2 \mathrm{d}z$, in closed form for a Gaussian $F$
- Coverage at $1 - \alpha$: $\frac{1}{N} \sum_i \mathbf{1}\{y_i \in [\mu_i \pm z_{\alpha/2} \sigma_i]\}$
- Expected improvement: $\alpha_{\mathrm{EI}}(\vect{x}) = (f^\star - \mu)\Phi(z) + \sigma\phi(z)$, $z = (f^\star - \mu)/\sigma$
- Emulator: $f_{\mathrm{sim}}(\theta) \approx \mathcal{GP}$ trained on simulator outputs
- Masked likelihood: $\log p(\vect{y}_{\mathrm{obs}} \mid \vect{f}_{\mathrm{obs}})$, with $\vect{f}_{\mathrm{miss}}$ imputed from the posterior

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Scoring a GP's predictions: CRPS, coverage, calibration | 15.1–15.4 | new, on diagnostix's `crps_gaussian`, `coverage`, `rank_histogram` | CRPS, coverage, rank histogram, calibration |
| 01 | Spatio-temporal preprocessing | 13.1 | exists P `spatiotemporal_preprocessing` | lat/lon to unit vector, cyclic time, standardisation |
| 02 | Bayesian optimisation: EI, UCB and Thompson sampling | 14.12, 14.18–14.20 | new | EI, UCB, Thompson sampling by pathwise draws |
| 03 | A GP emulator of a numerical model, and multi-fidelity | 14.9, 14.16 | new | simulator surrogate, multi-fidelity |
| 04 | Sensor placement by mutual information | 14.23 | new | mutual information, greedy design |
| 05 | Missing data with a masked likelihood | 14.15 | new | masked likelihood, imputation by posterior |

(tutorials-gp-kernellib)=
## kernellib: kernels and kernel methods (32 notebooks)

(tutorials-gp-kernellib-0)=
### Part 0 · Kernels as functions

A kernel is a positive-definite function, and these notebooks cover the catalogue, how kernels compose, and how to set their lengthscales.

**Key equations**
- RBF: $k(\vect{x}, \vect{x}\prime) = \sigma^2 \exp(-\frac{1}{2\ell^2} {\Vert \vect{x} - \vect{x}\prime \Vert}^2)$
- Matérn: $k_\nu(r) = \sigma^2 \frac{2^{1-\nu}}{\Gamma(\nu)} (\sqrt{2\nu} r/\ell)^\nu K_\nu(\sqrt{2\nu} r/\ell)$
- Periodic: $k(x, x\prime) = \sigma^2 \exp(-2 \sin^2(\pi |x - x\prime| / p) / \ell^2)$
- Polynomial: $k(\vect{x}, \vect{x}\prime) = (\sigma^2 \vect{x}^\top \vect{x}\prime + c)^d$
- Median heuristic: $\ell = \mathrm{median}_{i < j} \Vert \vect{x}_i - \vect{x}_j \Vert $

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Kernels in JAX | — | exists K `kernels_and_jax` | kernels as JAX functions, vmap Gram matrices |
| 01 | The kernel catalogue: stationary families and positive definiteness | 2.1, maths side | new | RBF, Matérn, periodic, linear, polynomial; positive definiteness |
| 02 | Composition: sums, products, scaling, warps and active dimensions as pytrees | 2.2, 2.13 | new | sum, product, scale, warp, active dims as pytrees |
| 03 | Non-stationary kernels: Gibbs, Paciorek–Schervish, modulated | 2.4 | new | Gibbs, Paciorek–Schervish, input-dependent ℓ |
| 04 | Lengthscale heuristics | — | new, on `estimate_lengthscale`, `lengthscale_grid` | median heuristic, grid search over ℓ |

(tutorials-gp-kernellib-1)=
### Part 1 · Kernel matrices and operators

Large kernel matrices are never formed, and a matvec is computed by mapping the kernel over blocks of rows.

**Key equations**
- Matrix-free matvec: $\vect{y} = \mat{K}(\mat{X}, \mat{X}\prime) \vect{v}$ by nested vmap over rows, never forming $\mat{K}$
- Cross-kernel matvec: $\vect{y} = \mat{K}(\mat{X}, \mat{Z}) \vect{v}$, for prediction without an $|X| \times |Z|$ allocation

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Kernel operators: implicit, batched and mixed-precision matvecs | — | exists K `matrix_free_gp` | implicit, batched and mixed-precision matvecs |

(tutorials-gp-kernellib-2)=
### Part 2 · Feature maps

A kernel matrix is approximated by an explicit feature map, either random from the spectral density or built from landmark points.

**Key equations**
- Random Fourier features: $\phi(\vect{x}) = \sqrt{2/D} \cos(\mat{W}\vect{x} + \vect{b})$, $k(\vect{x}, \vect{x}\prime) \approx \phi(\vect{x})^\top \phi(\vect{x}\prime)$
- Orthogonal random features: frequency directions drawn orthogonal, for variance reduction
- FastFood: $\mat{W} = \mat{S}\mat{H}\mat{G}\gmat{\Pi}\mat{H}\mat{B}$, a structured frequency matrix with $O(D \log d)$ matvec
- Nyström: $\mat{K} \approx \mat{K}_{XZ} \mat{K}_{ZZ}^{-1} \mat{K}_{ZX}$, a rank-$m$ approximation

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Random Fourier and orthogonal random features | 7.11 | new | RFF, orthogonal features, variance reduction |
| 01 | FastFood | 7.10 | new | S H G Π H B, O(D log d) matvec |
| 02 | Nyström and landmark selection | 7.9 | exists K `kernel_approximations` (dups G `kernel_approximations`, P `kernel_approximation`) | landmark selection, rank-m approximation |

(tutorials-gp-kernellib-3)=
### Part 3 · The spectral view

Stationary kernels are Fourier transforms of positive measures, and each notebook uses that view to read a kernel by its spectrum or its eigenfunctions.

**Key equations**
- Bochner: $k(\tau) = \int e^{i \omega^\top \tau} S(\omega) \mathrm{d}\omega$ with $S \ge 0$ a finite measure
- Wiener–Khinchin: covariance and spectral density are a Fourier pair, with a Toeplitz–circulant duality on a grid
- Mercer: $k(\vect{x}, \vect{x}\prime) = \sum_j \lambda_j \phi_j(\vect{x}) \phi_j(\vect{x}\prime)$
- Karhunen–Loève: $f(\vect{x}) = \sum_j \sqrt{\lambda_j} \xi_j \phi_j(\vect{x})$, $\xi_j \sim \mathcal{N}(0, 1)$
- Spherical zonal kernel: $k(\vect{x}, \vect{x}\prime) = \sum_\ell a_\ell P_\ell(\vect{x}^\top \vect{x}\prime)$, diagonal in $\ell$ by Funk–Hecke

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Bochner's theorem and spectral densities | 7.1 | new | k(τ) from S(ω), positive measures |
| 01 | Wiener–Khinchin, the periodogram and aliasing | 7.2, 7.4 | new | covariance–spectrum pair, periodogram, grid spacing against aliasing |
| 02 | Mercer and Karhunen–Loève, Laplace eigenfunctions and the periodic Fourier basis | 7.3, 7.13 | new | eigenpairs, Laplace eigenfunctions, periodic Fourier basis |
| 03 | Kernels on the sphere: spherical harmonics, Funk–Hecke and Slepian features | 7.19–7.21 | new | Y_ℓm, Funk–Hecke, Slepian concentration |

(tutorials-gp-kernellib-4)=
### Part 4 · Kernel regression at scale

Kernel ridge regression is the same solve as GP regression, and the notebooks scale it with Nyström and spectral preconditioning.

**Key equations**
- Kernel ridge regression: $\gvect{\alpha} = (\mat{K}_{XX} + \lambda \mat{I})^{-1} \vect{y}$, $\hat{f}(\vect{x}) = \sum_i \alpha_i k(\vect{x}, \vect{x}_i)$
- Falkon: Newton iteration on the Nyström-reduced system, in $O(N\sqrt{N} \log(1/\epsilon))$
- EigenPro: SGD with the eigen-spectrum preconditioner $\Lambda^{-1}$
- Preconditioned CG: solve $\mat{M}^{-1} \mat{A} \vect{x} = \mat{M}^{-1} \vect{b}$ with $\mat{M} \approx \mat{A}$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Kernel ridge regression | 3.1 | port G `kernel_regression` | ridge, dual coefficients, GP hello world |
| 01 | Falkon | 5.17 | exists K `regression_at_scale` (part) | Nyström preconditioner, solve recipe |
| 02 | EigenPro | 5.16 | exists K `regression_at_scale` (part) | eigen-spectrum preconditioned SGD |
| 03 | scikit-learn workflows | — | exists K `sklearn_workflows` | estimator API, pipelines, cross-validation |

(tutorials-gp-kernellib-5)=
### Part 5 · Kernel statistics

Kernels give distances and dependence measures between distributions and between representations, all from Gram matrices.

**Key equations**
- Centred kernel: $\tilde{\mat{K}} = \mat{H}\mat{K}\mat{H}$, $\mat{H} = \mat{I} - \frac{1}{N} \vect{1}\vect{1}^\top$
- HSIC: $\frac{1}{N^2} \mathrm{tr}(\mat{K}_x \mat{H} \mat{K}_y \mat{H})$
- MMD²: $\mathbb{E}[k(x, x\prime)] + \mathbb{E}[k(y, y\prime)] - 2 \mathbb{E}[k(x, y)]$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Centring, HSIC and independence tests | 2.11, 2.12 | new | centring, HSIC, permutation independence tests |
| 01 | MMD and two-sample tests with permutations | 2.12 | new | MMD², permutation two-sample tests |
| 02 | Distance covariance and energy distance | — | exists K `similarity_measures` | distance covariance, energy distance |
| 03 | CKA and representation similarity | — | exists K `representation_similarity` | CKA, representation similarity |
| 04 | Dependence penalties | — | exists K `dependence_penalties` | HSIC-style penalties in training |

(tutorials-gp-kernellib-6)=
### Part 6 · Embeddings

The eigenvectors of a centred kernel or a graph Laplacian give low-dimensional coordinates.

**Key equations**
- Kernel PCA: eigenpairs of the centred Gram matrix, $\tilde{\mat{K}} \vect{v} = \lambda \vect{v}$
- Laplacian eigenmaps: smallest eigenpairs of $\mat{L}\vect{v} = \lambda \mat{D}\vect{v}$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Kernel PCA | 2.11 | new | centred Gram eigenpairs, projections |
| 01 | Laplacian and Schrödinger eigenmaps, locality-preserving projections | — | exists K `graph_embeddings`, K `spatial_spectral_eigenmaps` | smallest eigenpairs, Schrödinger terms, locality-preserving projections |

(tutorials-gp-kernellib-7)=
### Part 7 · Graphs and meshes

Kernels on graphs and meshes replace Euclidean distance by the graph Laplacian.

**Key equations**
- Graph Laplacian: $\mat{L} = \mat{D} - \mat{A}$
- Heat kernel: $k(u, v) = [\exp(-t \mat{L})]_{uv}$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Building graphs: k-NN, radius, Gabriel, Delaunay | — | new | k-NN, radius, Gabriel, Delaunay graphs |
| 01 | Graph Laplacians and graph kernels: heat, Matérn, diffusion, random walk | 2.16, kernel side | new | heat, Matérn, diffusion, random-walk kernels |
| 02 | Mesh kernels from finite elements | — | exists K `graphs_and_spatial` | finite-element mass and stiffness matrices |

(tutorials-gp-kernellib-8)=
### Part 8 · Geostatistics

Geostatistical practice describes spatial dependence by a variogram, and its kernels respect the sphere and anisotropy.

**Key equations**
- Variogram: $\gamma(\vect{h}) = \frac{1}{2} \mathbb{E}[(Z(\vect{x} + \vect{h}) - Z(\vect{x}))^2]$
- Geodesic RBF: $k(\vect{x}, \vect{x}\prime) = \sigma^2 \exp(-d_g(\vect{x}, \vect{x}\prime)^2 / 2\ell^2)$ with $d_g$ the geodesic distance

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Variograms, fitted and empirical | — | new | empirical and fitted variograms |
| 01 | Great-circle and sphere kernels, anisotropy, tapering and localisation | — | exists K `geo_kernels` | great-circle distance, anisotropy, tapering, localisation |

(tutorials-gp-kernellib-9)=
### Part 9 · Derivatives and vector fields

Differentiating a kernel gives priors over derivatives and over vector fields with a built-in constraint.

**Key equations**
- Derivative kernel: $\mathrm{cov}(\partial f / \partial x_i, f(\vect{x}\prime)) = \partial k(\vect{x}, \vect{x}\prime) / \partial x_i$
- Operator-valued kernel: $\mat{K}(\vect{x}, \vect{x}\prime)$ takes values in $\mathcal{L}(\mathcal{Y}, \mathcal{Y})$, for function-valued outputs

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Derivative kernels and sensitivity | — | new | cross-covariances of f and ∇f, sensitivity |
| 01 | Curl-free, divergence-free and Helmholtz kernels | 2.15 | new | curl-free, divergence-free, Helmholtz decomposition |

(tutorials-gp-kernellib-10)=
### Part 10 · Density

A kernel also defines a density estimate that smooths the data.

**Key equations**
- Kernel density estimate: $\hat{p}(\vect{x}) = \frac{1}{N h^d} \sum_i k((\vect{x} - \vect{x}_i)/h)$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Kernel density estimation | — | new | bandwidth, kernel choice, density on a grid |

(tutorials-gp-gaussx)=
## gaussx: the Gaussian and structured linear algebra (40 notebooks)

(tutorials-gp-gaussx-0)=
### Part 0 · Gaussian foundations (gaussx-infer, gaussx-linalg)

Everything in the stack rests on the multivariate Gaussian, its parameterisations, its conditionals and the numerical care they need.

**Key equations**
- Density: $\mathcal{N}(\vect{x}; \mu, \Sigma) = (2\pi)^{-d/2} |\Sigma|^{-1/2} \exp(-\frac{1}{2} (\vect{x} - \mu)^\top \Sigma^{-1} (\vect{x} - \mu))$
- Reparameterised sample: $\vect{x} = \mu + \mat{L}\varepsilon$, $\mat{L}\mat{L}^\top = \Sigma$, $\varepsilon \sim \mathcal{N}(\vect{0}, \mat{I})$
- KL: $\mathrm{KL}(p \Vert q) = \frac{1}{2} [\mathrm{tr}(\Sigma_q^{-1} \Sigma_p) + \Delta\mu^\top \Sigma_q^{-1} \Delta\mu - d + \log \frac{|\Sigma_q|}{|\Sigma_p|}]$
- Natural parameters: $\eta_1 = \Sigma^{-1}\mu$, $\eta_2 = -\frac{1}{2}\Sigma^{-1}$
- Schur conditional: $\mu_{a \mid b} = \mu_a + \Sigma_{ab} \Sigma_{bb}^{-1} (\vect{x}_b - \mu_b)$, $\Sigma_{a \mid b} = \Sigma_{aa} - \Sigma_{ab} \Sigma_{bb}^{-1} \Sigma_{ba}$
- Joseph form: $\mat{P}^+ = (\mat{I} - \mat{K}\mat{H}) \mat{P} (\mat{I} - \mat{K}\mat{H})^\top + \mat{K}\mat{R}\mat{K}^\top$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | The multivariate Gaussian: density, sampling, conditioning | 0.1 | port R `multivariate_gaussian` | density, three sampling routes, marginals, Schur conditioning |
| 01 | Quadratic forms, entropy and KL | 0.3 | port R `gaussian_quantities` | quadratic form, entropy, KL, expected log-likelihood |
| 02 | Parameterisations: mean–covariance, natural, expectation | 0.4 | port R `natural_parameters`, G `exponential_family` | mean–covariance, natural, expectation; damped update |
| 03 | Bayesian updates, sequential and batch | 0.6 | port R/G `bayesian_updates` | sequential equals batch, any order |
| 04 | Conditionals and the Schur complement | 0.7 | port R/G `conditional_distributions`, G `sugar_ops` | Schur complement, conditional variance, cov_transform |
| 05 | Sampling structured Gaussians | 0.8 | port R `structured_sampling` | root dispatch on Diagonal, Kronecker, BlockDiag |
| 06 | Covariance updates and the Joseph form | 0.5 | port R `joseph_form_update` | four equivalent updates, float32 stress, PSD preservation |
| 07 | Cholesky, log-determinant and trace | 0.9 | port R `cholesky_logdet_trace` | logdet A = 2 Σ log L_ii, trace, Hutchinson |
| 08 | Differentiating through a solve | 0.10 | port R/G `differentiating_solve` | implicit-function JVP, Jacobi's formula for log-det |
| 09 | Jitter, safe Cholesky and conditioning | 0.11 | port R `numerical_stability` | jitter doubling, condition number, bias–stability |
| 10 | Stable squared distances | 0.12 | port R `stable_rbf_distances` | mixed precision, catastrophic cancellation |

(tutorials-gp-gaussx-1)=
### Part 1 · Structured linear operators (gaussx-linalg, gaussx-sketch)

Structure in a matrix, Kronecker, Toeplitz, low rank or banded, is kept as an operator so that solves, determinants and roots stay cheap.

**Key equations**
- Kronecker: Roth's lemma $(\mat{A} \otimes \mat{B}) \mathrm{vec}(\mat{X}) = \mathrm{vec}(\mat{B}\mat{X}\mat{A}^\top)$, and $\mat{A} \oplus \mat{B} = \mat{A} \otimes \mat{I} + \mat{I} \otimes \mat{B}$
- Kronecker eigendecomposition: $\mat{A} \otimes \mat{B} = (\mat{Q}_A \otimes \mat{Q}_B)(\Lambda_A \otimes \Lambda_B)(\mat{Q}_A \otimes \mat{Q}_B)^\top$
- Woodbury: $(\mat{A} + \mat{U}\mat{C}\mat{V})^{-1} = \mat{A}^{-1} - \mat{A}^{-1} \mat{U} (\mat{C}^{-1} + \mat{V}\mat{A}^{-1}\mat{U})^{-1} \mat{V}\mat{A}^{-1}$, and $|\mat{A} + \mat{U}\mat{C}\mat{V}| = |\mat{C}^{-1} + \mat{V}\mat{A}^{-1}\mat{U}| |\mat{C}| |\mat{A}|$
- Discrete Lyapunov: $\mat{P}_\infty = \mat{A}\mat{P}_\infty\mat{A}^\top + \mat{Q}$
- Preconditioned CG: solve $\mat{M}^{-1} \mat{A}\vect{x} = \mat{M}^{-1}\vect{b}$ with $\mat{M} \approx \mat{A}$
- Hutchinson trace: $\mathrm{tr}(\mat{A}) \approx \frac{1}{m} \sum_{i=1}^m \vect{z}_i^\top \mat{A} \vect{z}_i$, $\vect{z}_i$ Rademacher, and stochastic Lanczos quadrature for $\log|\mat{A}|$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Operators, tags and dispatch | 1.1 | port G `operator_zoo`, G `basics` | tags, isinstance dispatch, bring-your-own operator |
| 01 | Lazy algebra | 1.2 | port R `lazy_algebra` | Sum, Scaled, Product operators |
| 02 | Kronecker sums against sums of Kroneckers | 1.3 | port R | additive against superposed structure |
| 03 | Toeplitz | 1.4 | port R `toeplitz` | T_ij = t_{i−j}, FFT matvec |
| 04 | Block-tridiagonal operators and the UDL decomposition | 1.5, 1.11 | port R `block_tridiag` | Markov precision, UDL of Λ |
| 05 | Masked operators for missing data | 1.6 | port R `masked_operator` | missing data on structured grids |
| 06 | Kronecker eigendecompositions | 1.8 | port G `kronecker_eigen` | Q_A ⊗ Q_B, Λ_A ⊗ Λ_B |
| 07 | Woodbury | 1.9 | port G `woodbury_solve` | SMW identity, determinant lemma |
| 08 | Sandwiches and the discrete Lyapunov solve | 1.10, 1.12 | new | A P Aᵀ lazily, stationary covariance of an LTI system |
| 09 | Matrix-free operators | 1.13 | port R `implicit_kernel` | nested vmap matvec, cross-kernel operator |
| 10 | Solver strategies: dense, CG, Lanczos, auto | 1.14, 1.18 | port G `solver_strategies`, G `solver_comparison` | dense, CG, Lanczos, AutoSolver, ComposedSolver |
| 11 | Preconditioned CG and BBMM | 1.15, 1.16 | new | Nyström or pivoted-Cholesky preconditioner, batched matvecs |
| 12 | Indefinite systems: MINRES and LSMR | 1.17 | new | indefinite symmetric systems, rectangular least squares |
| 13 | Stochastic log-determinants | 1.19, 1.23 | new | SLQ, joint inverse-quadratic and log-det |
| 14 | Randomised linear algebra | 1.20 | new | randomised range finders, sketching; gaussx-sketch; gaussx-sketch |
| 15 | Roots, inverse roots and their matmuls | 1.21, 1.22 | new | contour-integral roots, inverse roots |

(tutorials-gp-gaussx-2)=
### Part 2 · Inference mechanics (gaussx-infer)

Non-Gaussian and sparse GP inference is built from a handful of Gaussian operations: integrate, linearise, take a Newton or natural step, and condition.

**Key equations**
- Gauss–Hermite: $\int g(z) \mathcal{N}(z; \mu, \sigma^2) \mathrm{d}z \approx \sum_i w_i g(\mu + \sqrt{2}\sigma \xi_i)$
- Statistical linear regression: moment matching of $\mathbb{E}[g(\vect{x})]$ and $\mathrm{Var}[g(\vect{x})]$ for $\vect{x} \sim \mathcal{N}(\mu, \Sigma)$, with Taylor-1 $g(\vect{x}) \approx g(\mu) + \nabla g(\mu)(\vect{x} - \mu)$
- Gauss–Newton: $\mat{H} \approx \mat{J}^\top \mat{R} \mat{J}$
- EP: cavity $q^{-i}(f_i) \propto q(f_i)/t_i(f_i)$ and a moment-matched site
- Natural-gradient VI: $\tilde{\nabla} \mathcal{L} = \mat{F}^{-1} \nabla \mathcal{L}$, with site update $\eta^{(t+1)} = (1 - \rho) \eta^{(t)} + \rho \hat{\eta}_{\mathrm{tilted}}$
- Matheron's rule: $f \mid \vect{y} \stackrel{d}{=} f + \mat{K}_* (\mat{K}_{XX} + \sigma^2 \mat{I})^{-1} (\vect{y} - f(\mat{X}) - \varepsilon)$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Integrators: Gauss–Hermite, Monte Carlo, unscented, Taylor, cubature | 6.2–6.4 | new | Gauss–Hermite, Monte Carlo, unscented, Taylor, cubature |
| 01 | Statistical linear regression and moment matching | 6.5, 10.1, 10.2 | new | SLR, moment matching, uncertain inputs |
| 02 | Newton, Gauss–Newton and GGN diagonals | 6.11–6.13 | new | Newton, GGN, Hutchinson Hessian diagonal |
| 03 | EP from the cavity up | 6.18 | port G `expectation_propagation` | cavity, tilted, site update |
| 04 | Natural-gradient VI | 6.15 | port G `natural_gradient_vi` | Fisher preconditioning, CVI sites |
| 05 | SVGP as linear algebra: whitening and the collapsed bound | 5.6, 5.8 | port G `sparse_variational_gp`, G `whitened_svgp` | whitening, collapsed bound, Q_XX |
| 06 | Matheron's rule and joint conditional sampling | 9.4, 9.5 | new | prior draw plus update, shared Cholesky |

(tutorials-gp-gaussx-3)=
### Part 3 · Kalman machinery (gaussx-infer)

State-space models make temporal inference linear in time, and these notebooks build the filters and smoothers from the operators of Part 1.

**Key equations**
- State-space model: $\vect{x}_{k+1} = \mat{A}_k \vect{x}_k + \vect{w}_k$, $\vect{y}_k = \mat{H}_k \vect{x}_k + \vect{v}_k$, $\vect{w}_k \sim \mathcal{N}(\vect{0}, \mat{Q}_k)$, $\vect{v}_k \sim \mathcal{N}(\vect{0}, \mat{R}_k)$
- Kalman predict: $\bar{\vect{x}} = \mat{A}\vect{x}$, $\bar{\mat{P}} = \mat{A}\mat{P}\mat{A}^\top + \mat{Q}$
- RTS smoother gain: $\mat{G}_k = \mat{P}_k \mat{A}_k^\top \bar{\mat{P}}_{k+1}^{-1}$
- Parallel scan: an associative operator on $(\mat{A}_k, \vect{b}_k)$ pairs, $O(\log N)$ depth
- Unscented transform: $2d + 1$ sigma points $\mu \pm [\sqrt{(d + \kappa) \Sigma}]_i$ propagated through $f$
- DARE: $\mat{P} = \mat{A}\mat{P}\mat{A}^\top + \mat{Q} - \mat{A}\mat{P}\mat{H}^\top (\mat{H}\mat{P}\mat{H}^\top + \mat{R})^{-1} \mat{H}\mat{P}\mat{A}^\top$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Kalman filter and RTS smoother | 8.1 | port G `kalman_filter` | predict, update, RTS smoother |
| 01 | State-space parameterisations, pairwise marginals and sites | 8.2, 8.3 | new | pairwise marginals, sites, parameterisations |
| 02 | SDE autocovariance, process noise and linearised SDEs | 8.4, 8.5, 8.8 | new | LTI SDE autocovariance, process noise, linearised SDEs |
| 03 | Parallel and square-root filters, SpInGP and mean-field filters | 8.14–8.17 | port G `parallel_kalman` | parallel scan, square-root, SpInGP, mean-field filters |
| 04 | Nonlinear filters and smoothers: extended, unscented, cubature | 8.18–8.22 | new | EKF, UKF, CKF; sigma points |
| 05 | Steady state: infinite-horizon filters and the DARE | 8.25–8.27 | new | infinite-horizon filter, DARE, K_∞ |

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
