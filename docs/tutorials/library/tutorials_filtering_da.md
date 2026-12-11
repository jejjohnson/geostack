---
title: "Filtering and data assimilation: the tutorial map"
subtitle: "GeoStack · library tutorials · 8 December 2026"
short_title: "Filtering"
description: "The tutorial map of the filtering master list: 86 sections placed in filterax, vardax, pipekit-cycle and diagnostix, with the notebook number each has in its library's series."
label: "tutorials-filter"
date: "2026-12-08"
keywords: ["tutorials", "filtering", "data assimilation", "filterax", "vardax", "pipekit-cycle", "diagnostix"]
---

+++ {"part": "abstract"}

This page maps the filtering master list onto the libraries that will teach it.
filterax owns 40 notebooks, vardax 2, pipekit-cycle 1 and diagnostix 2.
Several sections are owned elsewhere (gaussx and the research notebook), and nine groups of sections are missing.
The ownership rule and the merged series of every library are on [the map](#library-tutorials).

+++

The master list is `research_notebook/projects/assimilation/docs/TUTORIAL_MASTER_LIST_FILTER.md`, and its IDs stay in brackets for tracing.
Owners were checked against the capability indexes and each repo's `origin/main` on 8 December 2026.

Status marks (**port**, **new**, **exists**, **missing**) and source codes are defined on [the map](#library-tutorials); on this page R is the research notebook, G gaussx docs, F filterax docs and K pipekit docs.
The master list marks every tutorial as a gap, but several now exist as code or notebooks: filterax ships a particle filter and tempered SMC (`filterax.smc`), ROAD-EnKF (`filterax.differentiable.road_enkf_loss_and_grad`) and its diagnostics (`filterax.utils`).

(tutorials-filter-filterax)=
## filterax: ensemble Kalman filters, smoothers, processes and SMC (40 notebooks)

filterax's primitives (`kalman_gain`, `inflate_rtps`, `ledoit_wolf_shrinkage`, `ensemble_covariance`, and so on) are thin wrappers that import `gaussx_infer` and `gaussx_linalg`, which export functions of the same names.
The filterax tutorials teach the filterax names, and each links to the gaussx part for the algebra underneath.
The GP page already places the gaussx Kalman machinery (gaussx Part 4) and names filterax as owner of the ensemble Kalman filters [8.23, 8.24] and the existing G `ensemble_kalman` notebook; master-list items that repeat gaussx's parts sit under [owned elsewhere](#tutorials-filter-elsewhere).

(tutorials-filter-filterax-0)=
### Part 0 · The filtering problem and the cycle (filterax)

A filter is the recursive Bayes update of a state-space model, and the forecast, analysis, inflate cycle is how an ensemble carries it out.

**Key equations**
- Factorisation: $p(\vect{x}_{0:T}, \vect{y}_{1:T}) = p(\vect{x}_0) \prod_t p(\vect{x}_t \mid \vect{x}_{t-1}) p(\vect{y}_t \mid \vect{x}_t)$
- Targets: filtering $p(\vect{x}_t \mid \vect{y}_{1:t})$, smoothing $p(\vect{x}_t \mid \vect{y}_{1:T})$ with $T > t$, forecasting $p(\vect{x}_{t+h} \mid \vect{y}_{1:t})$
- Chapman–Kolmogorov: $p(\vect{x}_t \mid \vect{y}_{1:t-1}) = \int p(\vect{x}_t \mid \vect{x}_{t-1}) p(\vect{x}_{t-1} \mid \vect{y}_{1:t-1}) \mathrm{d}\vect{x}_{t-1}$
- Cycle: forecast (apply dynamics), analysis (assimilate observations), inflate (counteract sample collapse)
- Sample covariance: $\mat{P}_e = (N_e - 1)^{-1} (\mat{X} - \bar{\mat{X}})^\top (\mat{X} - \bar{\mat{X}})$ with rank at most $N_e - 1$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | The filtering problem from scratch: filtering, smoothing, forecasting | 0.1 | new | filtering, smoothing, forecasting; Bayes recursion |
| 01 | Anatomy of one DA cycle, and why ensembles | 0.5, 0.6 | new | forecast, analysis, inflate; sample collapse; rank of the sample covariance; ensemble against parametric |

(tutorials-filter-filterax-1)=
### Part 1 · Layer 0 primitives (filterax, gaussx)

The ensemble filters are assembled from a few primitives: anomalies, a gain, perturbed observations, tapers and inflators.

**Key equations**
- Anomalies: $\bar{\vect{x}} = N_e^{-1} \sum_j \vect{x}^{(j)}$, $\mat{X}' = \mat{X} - \mathbf{1} \bar{\vect{x}}^\top$
- Cross-covariance: $\mat{C}^{xH} = (N_e - 1)^{-1} \mat{X}'^\top (\mat{H}\mat{X})'$
- Ensemble Kalman gain: $\mat{K} = \mat{C}^{xH} (\mat{C}^{HH} + \mat{R})^{-1}$, innovation covariance $\mat{S} = \mat{C}^{HH} + \mat{R}$
- Predictive log-likelihood: $\log p(\vect{y}) = -\frac{1}{2} [N_y \log 2\pi + \log |\mat{S}| + \vect{v}^\top \mat{S}^{-1} \vect{v}]$ with $\vect{v} = \vect{y} - \bar{H}\mat{X}$
- Perturbed observations: $\varepsilon^{(j)} \sim \mathcal{N}(0, \mat{R})$; localisation tapers Gaspari–Cohn, $\exp(-d^2 / 2r^2)$, SOAR $(1 + d/r) \exp(-d/r)$
- Inflation: multiplicative $\mat{X}'_a \leftarrow \lambda \mat{X}'_a$, RTPS $\mat{X}'_a \leftarrow \mat{X}'_a [\alpha \sigma^f / \sigma^a + (1 - \alpha)]$, RTPP $\mat{X}'_a \leftarrow \alpha \mat{X}'_f + (1 - \alpha) \mat{X}'_a$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Ensemble anomalies, cross-covariance and the Kalman gain | 1.1, 1.2, 1.4 | new, G `ensemble_kalman` covers the gaussx side | anomalies, Bessel-corrected covariance, low-rank form; cross-covariance without a linearised H; gain from anomalies |
| 01 | Innovation covariance with structured R, and the predictive log-likelihood | 1.5, 11.2, 1.6, 7.9 | new | S = CHH + R; diagonal, low-rank, Toeplitz, Kronecker R; log p(y) from the innovation; training signal |
| 02 | Perturbed observations and localisation | 1.7, 1.8, 1.9, 1.10, 6.5 | new | draws from R; diagonal fast path; fixed key; Gaspari–Cohn, Gaussian, SOAR tapers; hard cutoff; adaptive radius |
| 03 | Inflation: multiplicative, additive, relaxation and adaptive | 1.11, 1.12, 1.13, 6.6, 6.7 | new | multiplicative against additive; posterior covariance λ²P; RTPS, RTPP; adaptive λ; Ledoit–Wolf shrinkage |

(tutorials-filter-filterax-2)=
### Part 2 · Sequential filters (filterax)

Every sequential filter is one analysis step of the same cycle; they differ in how they treat the observation noise and the ensemble transform.

**Key equations**
- Stochastic EnKF: $\vect{x}^a_j = \vect{x}^f_j + \mat{K} (\vect{y} + \varepsilon^{(j)} - \mat{H}\vect{x}^f_j)$, $\varepsilon^{(j)} \sim \mathcal{N}(0, \mat{R})$
- ETKF transform precision: $\tilde{\mat{C}} = (N_e - 1) \mat{I} + \mat{Y}'\mat{R}^{-1}\mat{Y}'^\top$
- Anomaly transform: $\mat{W}_a = \sqrt{(N_e - 1) \tilde{\mat{C}}^{-1}}$ applied through the rank-$N_y$ spectrum
- R-localisation: inflate the local $\mat{R}^{-1}$ by a per-observation taper $\rho$, one local ETKF per grid point
- Mean-preserving rotation: $\mat{W}_a^{\mathrm{rot}} = \mat{W}_a \gmat{\Theta}$, $\gmat{\Theta} \in O(N_e)$, $\gmat{\Theta}\mathbf{1} = \mathbf{1}$
- Parametric reference: Cholesky-form mean and covariance propagation with the marginal likelihood from the innovations

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Stochastic EnKF and ETKF | 2.1, 2.2 | new | perturbed observations; Monte Carlo gain noise; deterministic square root in ensemble space |
| 01 | EnSRF in batch and serial form | 2.3, 2.4 | new | batch EnSRF; no observation perturbation; observations one at a time |
| 02 | ESTKF and LETKF: local analyses, hard cutoff against taper | 2.5, 2.6, 2.7 | new | ESTKF in the reduced ensemble space; local analyses vmapped over grid points; hard cutoff against taper; Gaspari–Cohn reaches 2r |
| 03 | Rotation, the parametric reference and choosing a filter | 2.8, 2.9, 2.10 | new | mean-preserving rotation; SquareRootKF, PSD by construction; Kalman reference; selection guide: cost, rank, nonlinearity |

(tutorials-filter-filterax-3)=
### Part 3 · Forecast–analysis loops (filterax)

The loops wrap a filter in four protocols so that a JAX model, an observation operator, an inflator and a localiser plug in without changing the analysis.

**Key equations**
- Dynamics: `AbstractDynamics(state, t0, t1) -> state`, vmapped over members
- Observation operator: `AbstractObsOperator(state) -> obs`
- Inflator: `AbstractInflator(particles, forecast, **kwargs) -> particles`; localiser: `AbstractLocalizer(cov, coords) -> cov`
- Per-window key: `jr.fold_in(base_key, step)` gives independent draws for each window

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | The protocol family and plugging in a JAX dynamics model | 3.1, 3.2 | new | protocol family; vmap over members; user JAX model as dynamics |
| 01 | Nonlinear observation operators and the ETKF loop end to end | 3.3, 3.4 | new | nonlinear H; cross-covariance by ensemble; forecast, analyse, log likelihood |
| 02 | EnSRF against StochasticEnKF, and LETKF with coordinates, in the loop | 3.5, 3.6 | new | perturbed against square-root in the loop; state and observation coordinates |
| 03 | Inflators, additive noise and independent keys per window | 3.7, 3.8, 3.9 | new | inflator hook; additive noise key per cycle; independent keys per window |

(tutorials-filter-filterax-4)=
### Part 4 · Smoothers (filterax)

A smoother runs a backward pass over the filter output so that earlier states use later observations.

**Key equations**
- Smoother gain: $\mat{G}_t = \mat{C}^{af}_{t,t+1} (\mat{C}^{ff}_{t+1})^{-1}$
- Recursion: $\mat{X}^s_t = \mat{X}^a_t + \mat{G}_t (\mat{X}^s_{t+1} - \mat{X}^f_{t+1})$, in the dual ensemble-space form without the $(N_x, N_x)$ covariance
- Square-root smoother: $\gmat{\Lambda} = \mat{I} + \mat{K}_e (\mat{D}^\top \mat{D} - \mat{F}^\top \mat{F}) \mat{K}_e^\top$, smoothed perturbations $\gmat{\Lambda}^{1/2} \mat{A}_t$
- IES update: $\theta^j_{i+1} = (1 - \alpha) \theta^j_i + \alpha [\theta^j_0 + \mat{K}_i (\vect{y} + \varepsilon^{(j)} - G(\theta^j_i))]$ with $\mat{K}_i$ recomputed each iteration

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | EnKS, EnsembleRTS and the square-root smoother | 4.1, 4.2, 4.4 | new | backward recursion; smoother gain; Rauch–Tung–Striebel in ensemble form; symmetric root applied to anomalies |
| 01 | Fixed-lag smoothing, offline and online | 4.3, 12.8 | new | lag window; bounded memory; rolling buffer; online fixed lag |
| 02 | IES and choosing a smoother | 4.5, 4.6 | new | prior-anchored iteration; Chen–Oliver; offline against online; memory budget |

(tutorials-filter-filterax-5)=
### Part 5 · Ensemble Kalman processes (filterax, optax)

Ensemble Kalman processes use the same covariances to invert or sample a parameter posterior, with the step size as an algorithmic time.

**Key equations**
- EKI: $\theta^j_{n+1} = \theta^j_n + \Delta t_n \mat{C}^{\theta G}_n (\mat{C}^{GG}_n + \Delta t_n^{-1} \gmat{\Gamma})^{-1} (\vect{y} - G(\theta^j_n))$
- EKS (interacting Langevin): the EKI drift plus $\sqrt{2 \Delta t  \mat{C}^{\theta\theta}_n}  \xi^j_n$, ergodic so the spread does not collapse
- UKI sigma points: $\{\theta_k\} = \mu \pm [\sqrt{(N_p + \kappa) \gmat{\Sigma}}]_i$, closed-form mean and covariance update
- Schedulers: fixed $\Delta t_n$, data-misfit controller (Iglesias 2016) frozen past algo-time 1, EKS-stable $\Delta t = h / (\mathrm{tr}(\mat{C}^{GG}) + \delta)$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | EKI and its variants: TEKI, GNKI, ETKI, SparseInversion | 5.1, 5.2, 5.3, 5.4, 5.5 | new | ensemble inversion; tempered noise; Tikhonov-regularised EKI; Gauss–Newton form; transform form; sparsity-promoting inversion |
| 01 | EKS as an ergodic sampler and as ensemble VI | 5.6, 10.8 | new | ergodic sampler; ensemble VI |
| 02 | UKI and its sigma points | 5.7, 5.8 | new | sigma points; second-moment match |
| 03 | Schedulers: fixed, data-misfit, EKS-stable, and past `algo_time` 1 | 5.9, 5.10 | new | fixed, data-misfit, EKS-stable steps; algo-time 1 |

**Note on 02.** `filterax.processes.sigma_points` verified; gaussx also exports `sigma_points`, see Links out.

(tutorials-filter-filterax-6)=
### Part 6 · Localisation and inflation: why (filterax)

The two repairs of an ensemble filter, localisation and inflation, are each a response to a failure that the notebooks reproduce.

**Key equations**
- Spurious correlations: $|C_{ij}| \sim 1 / \sqrt{N_e}$ for unrelated state pairs
- Rank: the sample covariance has rank at most $N_e - 1$, so its inverse is undefined without regularisation
- Filter divergence: the posterior covariance collapses, observations are rejected and the estimate drifts; recovery by $\lambda > 1$ or additive $\mat{Q}_{\mathrm{add}}$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Spurious correlations, sample-covariance rank, and R- against B-localisation | 6.1, 6.2 | new | spurious correlations; rank; R-localisation against B-localisation |
| 01 | Filter divergence, and multiplicative against RTPS against RTPP | 6.3, 6.4 | new | collapse, rejection, drift; three inflation methods compared |

(tutorials-filter-filterax-7)=
### Part 7 · Diagnostics of a filter (filterax, diagnostix)

Diagnostics say whether a filter is alive and consistent using only its innovations and its ensemble.

**Key equations**
- Spread: $\sigma_t = \sqrt{(N_e - 1)^{-1} \sum_j \Vert \vect{x}^{(j)}_t - \bar{\vect{x}}_t \Vert^2 / N_x}$
- Consistency: $\vect{v}^\top \mat{S}^{-1} \vect{v} \sim \chi^2_{N_y}$ if the filter is consistent
- Desroziers: $\mathbb{E}[(\vect{y} - \mat{H}\bar{\vect{x}}^a)(\vect{y} - \mat{H}\bar{\vect{x}}^f)^\top] = \mat{R}$
- Degrees of freedom for signal: $\mathrm{tr}(\mat{I} - \mat{P}^a (\mat{P}^f)^{-1})$
- Effective sample size: $N_{\mathrm{eff}} = (\sum_j w^{(j)})^2 / \sum_j (w^{(j)})^2$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Ensemble spread, RMSE and innovation chi-squared: is the filter alive and consistent | 7.1, 7.3 | new, on `ensemble_spread`, `rmse_vs_truth` | spread against RMSE; alive or collapsed; χ² test of normalised innovations |
| 01 | The Desroziers diagnostic and degrees of freedom for signal | 7.4, 7.7 | new, on `dfs_from_ensemble`, `dfs_from_gain` | observation error check from innovations; information the observations carry |
| 02 | Effective sample size and weight degeneracy | 7.8 | new, on `effective_ensemble_size`, `weight_entropy` | weight degeneracy; weight entropy |

(tutorials-filter-filterax-8)=
### Part 8 · Differentiable data assimilation (filterax, optax)

A filter written as a pure function can be unrolled as a scan and differentiated, so dynamics, observation operator and tuning knobs can be learned through it.

**Key equations**
- Unrolled cycle: $\mat{X}^a_t = \mathrm{EnKF}(\mat{X}^f_t = f_\theta(\mat{X}^a_{t-1}), \vect{y}_t)$ as a `jax.lax.scan`
- Gradient trap: the $(N_e, N_e)$ transform precision has $N_e - N_y$ repeated eigenvalues, so the `eigh` gradient is NaN; the rank-$N_y$ fix is stable at any $N_e$
- Memory: $O(T N_e N_x)$ under reverse mode, $O(\sqrt{T} N_e N_x)$ with checkpointing; ROAD-EnKF is $O(1)$ with an approximate gradient
- Pattern A: $\nabla_{\theta_f} (-\sum_t \log p(\vect{y}_t \mid \text{forecast}_t))$, pattern B the same through $\theta_H$, pattern C over inflation, radius and $\mat{R}$
- Losses: NLL $\sum_t -\log p(\vect{y}_t \mid \bar{\vect{x}}^f_t)$, MSE $\sum_t \Vert \vect{v}_t \Vert^2$, CRPS, spread–skill $\sum_t (\sigma_t - \mathrm{err}_t)^2$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Why differentiable, and the eigh degeneracy of the deterministic filters | 8.1, 8.2 | new | gradients through a pure filter; stochastic against deterministic; eigh degeneracy |
| 01 | The scan, vmap and remat idiom of `differentiable_assimilate`, with carry dtypes | 8.3, 8.4 | new | scan, vmap, remat; dtype of carry; extension arguments |
| 02 | Learning patterns A, B and C: dynamics, observation operator, inflation, radius and R | 8.5, 12.9, 8.6, 8.7 | new | learn the dynamics; long end-to-end run; learn H through the likelihood; meta-learn inflation, radius, R |
| 03 | Checkpointing, ROAD-EnKF and the training losses | 8.8, 8.9, 8.10 | new, on `RecursiveCheckpointAdjoint`, `TruncatedAdjoint` | binomial checkpointing; truncated adjoint; O(1) memory, approximate gradient; NLL, MSE, CRPS, spread–skill |

**Note on 03.** The master list says ROAD-EnKF is not implemented; `road_enkf_grad_step` and `road_enkf_loss_and_grad` are exported.

(tutorials-filter-filterax-9)=
### Part 9 · optax integration (filterax, optax)

Each ensemble Kalman process is exposed as an optax gradient transformation, so it composes with chains and optimisers.

**Key equations**
- Transform: `init(params) -> state`, `update(grad, state, params) -> (updates, state)`
- The gradient slot is unused; the updates come from the ensemble Kalman process internally
- `optax.apply_updates(params, updates)` advances the parameter mean

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | `filterax.optax.eki`, `eks` and `uki` as gradient transforms | 9.1, 9.2, 9.3 | new | EKI, ergodic sampler and UKI as transforms |
| 01 | Composing with `optax.chain`, and hybrid SGD and EKI with `multi_transform` | 9.4, 9.5 | new | chain with schedules and clipping; SGD and EKI by parameter group |

(tutorials-filter-filterax-10)=
### Part 10 · Particle filters and sequential Monte Carlo (filterax, integrix)

Particle filters weight and resample instead of linearising, and the variational versions learn the proposal from the evidence bound.

**Key equations**
- Importance weights: $w^{(j)} \propto p(\vect{y}_t \mid \vect{x}^{(j)}_t)$ then resampling (multinomial, stratified, systematic)
- Recursive ELBO: $\mathcal{L}_t = \mathbb{E}_{q_t} [\log p(\vect{y}_t \mid \vect{x}_t)] - \mathrm{KL}(q_t \Vert q_{t-1}^{\mathrm{forecast}})$
- Variational SMC (Naesseth 2018): an ELBO tighter than IWAE through the SMC structure; filtering variational objectives (Maddison 2017) give a per-step bound

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Bootstrap, auxiliary and guided particle filters | 10.3, 10.4 | new, on `smc.particle_filter`, `smc.bootstrap`, `smc.auxiliary`, `smc.guided` | weights, resampling, ESS; auxiliary and guided proposals |
| 01 | Tempered SMC against EKI, and a localised particle filter on Lorenz-96 | 10.5, no master ID | exists F `smc_tempered_vs_eki`, F `smc_lorenz96_localized` | likelihood tempering; compared with EKI; local weights; Lorenz-96 |
| 02 | Variational SMC and filtering variational objectives | 10.6, 10.7 | new | learned proposal; log-evidence gradient; per-step bound on Lorenz |
| 03 | An amortised filter trained through `differentiable_assimilate` | 10.10 | new | encoder from observations; amortised |

**Note on 00.** The master list says not in core; it is.

**Note on 02.** The pieces are `AbstractProposal` and the gradient policies of `smc._gradients`; a learned-proposal example is not in the code, unverified. The same caveat applies to the filtering variational objectives.

**Note on 03.** Needs an encoder from geonnax; no filterax code for the encoder, unverified.

(tutorials-filter-filterax-11)=
### Part 11 · Integration (filterax, pipekit)

The filter joins a larger workflow as one analysis step behind a wrapper, without changing its code.

**Key equations**
- Wrapper pattern: `FilterAnalysisStep` and `DynamicsForwardModel`
- Composition of analysis steps: sequential, graph and cycle
- Structured $\mat{R}$: $\mat{S} = \mat{C}^{HH} + \mat{R}$ as a low-rank update, Woodbury solve in $O(N_e^2 N_y + N_e^3)$ against $O(N_y^3)$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | A filterax filter as a `pipekit` analysis step | 11.3 | new, on `filterax.pipekit.FilterAnalysisStep`, `DynamicsForwardModel` | filter as a pipekit analysis step |

(tutorials-filter-filterax-12)=
### Part 12 · Benchmarks (filterax)

The standard benchmarks show where each filter wins on a chaotic system and on a PDE-derived state-space model.

**Key equations**
- Lorenz-63 and Lorenz-96 as the test models; filters compared by RMSE and spread over cycles
- Adaptive inflation: $\lambda$ estimated from the innovation statistics each cycle
- Heat equation: $\partial_t u = \kappa  \partial_{xx} u$ discretised into a linear state-space model with $\vect{x}_{t+1} = \mat{M}\vect{x}_t + \vect{w}_t$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Lorenz-63: ETKF, EnSRF and LETKF on the standard benchmark | 12.1 | port G `ensemble_kalman` | ETKF, EnSRF, LETKF on Lorenz-63 |
| 01 | Lorenz-96: LETKF with adaptive inflation | 12.2 | new | LETKF; adaptive inflation on Lorenz-96 |
| 02 | One-dimensional heat equation as a state-space model | 12.3 | new | toy PDE as state-space model |

**Note on 00.** The GP file already places that notebook with filterax.

**Note on 02.** A toy PDE written in the notebook; no PDE library needed, unverified whether finitevolX should supply it.

**Links out**
- gaussx Part 0.02 Covariance updates and the Joseph form: the update every filter here uses, and why the symmetric form is not enough.
- gaussx Part 0.01 Bayesian updates, sequential and batch: the conjugate update that Part 0 and Part 1 build on.
- gaussx Part 0.01 Parameterisations: information against covariance form, for the filters that carry a precision.
- gaussx Part 1.02 Woodbury: the solve behind the ensemble gain with a diagonal R.
- gaussx Part 3.00 Toeplitz and Part 1.01 Kronecker sums: structured R in Part 1.01.
- gaussx Part 6.00 Integrators: the unscented transform behind UKI and its sigma points.
- gaussx Part 4.00 Kalman filter and RTS smoother, Part 4.02 Parallel and square-root filters, Part 4.03 Nonlinear filters and smoothers: the parametric references that the ensemble filters are checked against.
- kernellib Part 8.01 Great-circle and sphere kernels, tapering and localisation: the taper functions that filterax's localisation imports from `kernellib`.
- diagnostix Part 0 Probabilistic skill scores: rank histograms, spread–skill and CRPS, used with Part 7 and Part 8.03.
- vardax Part 4.01 3DVar and Part 5.02 4D-Var against differentiable EnKF: 3D-Var as a Kalman update and 4D-Var against differentiable EnKF.
- pipekit-cycle Part 0.02 Composing a cycle: the cycle that runs a filterax filter in Part 11.
- pyrox Part 7.00 Markov GPs with Kalman filtering and Part 7.03 State-space models beyond GPs (the ensemble Kalman likelihood as a NumPyro factor): where a filter's likelihood goes into a probabilistic model.
- pyrox Part 13.01 Ensemble primitives: the other, unrelated meaning of "ensemble" (MAP and VI ensembles), to keep apart from these.
- integrix (no numbered series yet): `effective_sample_size` and the `resample_*` functions, the same quantities as `smc.ESSTrigger` and the resamplers in Part 10.
- pipekit-train (no numbered series for this yet): the training loops that Part 8's learning patterns plug into.
- geonnax (no numbered series for this yet): the encoders and MLP decoders used in Part 3.01, Part 8.02 and Part 10.03.

(tutorials-filter-vardax)=
## vardax: variational data assimilation (2 notebooks)

These two come from the filter master list; the rest of vardax's series is on [the variational page](#tutorials-var).

(tutorials-filter-vardax-4)=
### Part 4 · Optimal interpolation and 3DVar (vardax)

3D-Var minimises one quadratic cost, and with the background covariance set to the forecast covariance it returns the Kalman analysis.

**Key equations**
- 3D-Var cost: $J(\vect{x}) = \frac{1}{2} (\vect{x} - \vect{x}^b)^\top \mat{B}^{-1} (\vect{x} - \vect{x}^b) + \frac{1}{2} (\vect{y} - \mat{H}\vect{x})^\top \mat{R}^{-1} (\vect{y} - \mat{H}\vect{x})$
- Kalman analysis: $\vect{x}^a = \vect{x}^f + \mat{K} (\vect{y} - \mat{H}\vect{x}^f)$, $\mat{K} = \mat{P}^f \mat{H}^\top (\mat{H} \mat{P}^f \mat{H}^\top + \mat{R})^{-1}$
- Equivalence: the minimum of $J$ with $\mat{B} = \mat{P}^f$ equals the Kalman analysis mean

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 01 | 3D-Var and the Kalman filter: the same analysis with B = P^f | 0.7 | port R `assimilation/02_threedvar`, R `plume_simulation/notebooks/assimilation/00_3dvar_derivation.md` | same analysis with B = P^f |

(tutorials-filter-vardax-5)=
### Part 5 · Strong-constraint 4DVar (vardax)

4D-Var fits an initial state to a window of observations through the model, and the filter comparison shows what each approach costs.

**Key equations**
- 4D-Var window: $J(\vect{x}_0) = \frac{1}{2} \Vert \vect{x}_0 - \vect{x}^b_0\Vert^2_{\mat{B}^{-1}} + \sum_t \frac{1}{2} \Vert \vect{y}_t - \mat{H}_t \mat{M}_{1:t} \vect{x}_0 \Vert^2_{\mat{R}_t^{-1}}$
- Gradient: by the adjoint of $\mat{M}_{1:t}$ or by autodiff, as in Part 8 of filterax

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 02 | 4D-Var with adjoints, and how differentiable EnKF compares | 0.8 | port R `assimilation/03_strong_4dvar` | adjoint gradient; comparison with differentiable EnKF |

**Note on 02.** The vardax `StrongFourDVar`; the comparison table is new.

**Links out**
- filterax Part 2.00 Stochastic EnKF and ETKF and Part 8.00 Why differentiable, and the eigh degeneracy of the deterministic filters: the ensemble side of the comparison.
- gaussx Part 0.01 Bayesian updates: why the Kalman update and the 3D-Var minimum are the same number.
- gaussx Part 4.00 Kalman filter and RTS smoother: the sequential form that 3D-Var reproduces.

(tutorials-filter-pipekit-cycle)=
## pipekit-cycle: assimilation cycles (1 notebook)

(tutorials-filter-pipekit-cycle-0)=
### Part 0 · Protocols and adjoints (pipekit-cycle)

An assimilation cycle is a composition of analysis steps, and the cycle package supplies the sequential, graph and cycle forms.

**Key equations**
- Composition: sequential, graph and cycle composition of analysis steps
- Cycle: forecast, analysis, inflate repeated over windows, with `EnsembleDACycle`, `CallableForward` and `EnsembleInflator` as the parts

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 02 | Sequential, graph and cycle composition of analysis steps | 11.4 | exists (part) K `docs/tutorials/ensemble-da.md`, K `docs/tutorials/da-cycle.md` | sequential, graph, cycle composition |

**Note on 02.** Written as docs tutorials, not notebooks; they use `EnsembleDACycle`, `CallableForward`, `EnsembleInflator`.

**Links out**
- filterax Part 3.01 Nonlinear observation operators and the ETKF loop end to end and Part 11.00 A filterax filter as a pipekit analysis step: the analysis step that the cycle runs.
- filterax Part 5.00 EKI and its variants: the `IterativeProcess` family of the cycle package.
- vardax Part 4.01 3DVar and Part 5.02 4D-Var against differentiable EnKF: `DACycle` and `SmootherCycle` as the variational counterparts.

(tutorials-filter-diagnostix)=
## diagnostix: ensemble skill scores (2 notebooks)

(tutorials-filter-diagnostix-0)=
### Part 0 · Probabilistic skill scores (diagnostix)

Ensemble forecasts are scored on reliability, sharpness and distribution, and these scores are also used as losses.

**Key equations**
- Rank histogram: the rank of the observation within the ensemble is uniform for a reliable ensemble (Talagrand)
- Spread–skill: $\sigma_t \approx \mathrm{RMSE}_t$ when the filter is calibrated
- CRPS: $\int_{-\infty}^{\infty} (F(z) - \mathbf{1}\{y \le z\})^2 \mathrm{d}z$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Rank histograms, reliability and spread–skill | 7.2, 7.5 | new, on `rank_histogram`, `reliability`, `spread_skill` | rank histogram; reliability diagram; spread against error |
| 01 | CRPS and calibration beyond Gaussianity | 7.6 | new, on `crps`, `crps_gaussian`, `coverage` | CRPS; coverage; non-Gaussian calibration |

**Links out**
- filterax Part 7.00 Ensemble spread, RMSE and innovation chi-squared and Part 7.01 The Desroziers diagnostic and degrees of freedom for signal: the filter-side diagnostics (innovations, Desroziers) that diagnostix does not hold.
- filterax Part 8.03 Checkpointing, ROAD-EnKF and the training losses: the same scores used as training signals.
- pyrox Part 14.00 Scoring a GP's predictions: the GP list's own use of these scores, a candidate to move here.

(tutorials-filter-elsewhere)=
## Owned elsewhere

- **gaussx** (placed by the GP list, not placed again): sequential Bayesian inference as natural-form addition [0.2] is gaussx Part 0.01; Kalman filter from scratch [0.3] is gaussx Part 4.00; Joseph-form update [0.4] is gaussx Part 0.02; information against covariance form [0.9] is gaussx Part 0.01; low-rank covariance as a structured operator [1.3] and diagonal R to a Woodbury gain [11.1] are gaussx Part 1.04.
- **Research notebook** (applied case studies): plume dispersion DA with a matched filter feeding an EnKF [12.4], TROPOMI/EMIT/GHGSat-style multi-instrument retrieval [12.5], inverse heat conduction by EKI [12.6], subsurface history matching with IES [12.7].

(tutorials-filter-missing)=
## Missing

- Domain decomposition into patches [1.14]: `create_patches`, `assign_obs_to_patches` and `blend_patches` are not exported by filterax.
- Sequential variational inference from scratch [10.1], the variational view of the EnKF [10.2], Reich-style coupling ensemble VI [10.9], streaming amortised inference [10.11] and sequential variational Bayes [10.12]: no code for any of them in filterax, gaussx or pyrox-ssm (searched the exported names; unverified beyond that).
- `somax` stochastic dynamics as a filter model [11.5]: the somax repo shows no SDE or stochastic-dynamics code, and the ocean-model code now lives in sesmax (not checked).
- xarray-aware, coordinate-driven assimilation [11.6]: filterax has no xarray API.
- The multi-instrument retrieval operators [11.7]: `JointObsOperator`, `SequentialAssimilation` and `GeoLocalizer` are in the filterax design docs but in no source tree searched (filterax, plumax, vardax). vardax has `MultiInstrumentFusion` and `InstrumentSpec`, which are a different, variational design.
- Continuous-time EnKF [13.1] and 4D-EnKF [13.2]: the filterax boundaries page defers nonlinear continuous-time filters until a consumer needs them; only `KalmanSmoother.from_sde` exists.
- A toy-systems zoo [13.3]: the planned `zoo/` is not in filterax. vardax has `Lorenz63`, `Lorenz96` and simulators, so Lorenz tutorials can use those.
- Hybrid ensemble–variational DA, EnVar [13.4]: vardax has `EnsembleCovariance` as a posterior estimate only, not an ensemble background covariance in the cost.
