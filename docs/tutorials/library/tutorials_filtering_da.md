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
filterax owns 82 notebooks, vardax 2, pipekit-cycle 1 and diagnostix 3.
Several sections are owned elsewhere (gaussx and the research notebook), and nine groups of sections are missing.
The ownership rule and the merged series of every library are on [the map](#library-tutorials).

+++

The master list is `research_notebook/projects/assimilation/docs/TUTORIAL_MASTER_LIST_FILTER.md`, and its IDs stay in brackets for tracing.
Owners were checked against the capability indexes and each repo's `origin/main` on 8 December 2026.

Status marks (**port**, **new**, **exists**, **missing**) and source codes are defined on [the map](#library-tutorials); on this page R is the research notebook, G gaussx docs, F filterax docs and K pipekit docs.
The master list marks every tutorial as a gap, but several now exist as code or notebooks: filterax ships a particle filter and tempered SMC (`filterax.smc`), ROAD-EnKF (`filterax.differentiable.road_enkf_loss_and_grad`) and its diagnostics (`filterax.utils`).

(tutorials-filter-filterax)=
## filterax: ensemble Kalman filters, smoothers, processes and SMC (82 notebooks)

filterax's primitives (`kalman_gain`, `inflate_rtps`, `ledoit_wolf_shrinkage`, `ensemble_covariance`, and so on) are thin wrappers that import `gaussx_infer` and `gaussx_linalg`, which export functions of the same names.
The filterax tutorials teach the filterax names, and each links to the gaussx part for the algebra underneath.
The GP page already places the gaussx Kalman machinery (gaussx Part 3) and names filterax as owner of the ensemble Kalman filters [8.23, 8.24] and the existing G `ensemble_kalman` notebook; master-list items that repeat gaussx's parts sit under [owned elsewhere](#tutorials-filter-elsewhere).

**Part 0 · The filtering problem and the cycle**
- 00 The filtering problem from scratch: filtering, smoothing, forecasting [0.1] new
- 01 Anatomy of one DA cycle: forecast, analysis, inflate [0.5] new
- 02 Why ensembles: sample-covariance rank and when an ensemble beats a parametric filter [0.6] new

**Part 1 · Layer 0 primitives**
- 00 Ensemble mean, anomalies and sample covariance [1.1] new, G `ensemble_kalman` covers the gaussx side
- 01 Cross-covariance for a nonlinear observation operator [1.2] new
- 02 The ensemble Kalman gain [1.4] new
- 03 Innovation covariance with structured R: diagonal, low-rank, Toeplitz, Kronecker [1.5, 11.2] new
- 04 Predictive log-likelihood as the training signal [1.6, 7.9] new
- 05 Perturbed observations and R-aware sampling [1.7] new
- 06 Localisation tapers and `localize` [1.8, 1.9] new
- 07 Adaptive localisation [1.10, 6.5] new
- 08 Multiplicative and additive inflation [1.11] new
- 09 Relaxation: RTPS and RTPP [1.12] new
- 10 Adaptive inflation and Ledoit–Wolf shrinkage [1.13, 6.6, 6.7] new

**Part 2 · Sequential filters**
- 00 Stochastic EnKF [2.1] new
- 01 ETKF [2.2] new
- 02 EnSRF in batch form [2.3] new
- 03 Serial EnSRF [2.4] new
- 04 ESTKF [2.5] new
- 05 LETKF [2.6] new
- 06 LETKF: hard cutoff against taper only [2.7] new
- 07 ETKF with mean-preserving random rotation [2.8] new
- 08 SquareRootKF, the parametric reference [2.9] new
- 09 Choosing a filter [2.10] new

**Part 3 · Forecast–analysis loops**
- 00 The protocol family: dynamics, observation operator, inflator, localiser, scheduler [3.1] new
- 01 Plugging in a JAX dynamics model [3.2] new
- 02 Plugging in a nonlinear observation operator [3.3] new
- 03 The ETKF loop end to end, with likelihood logging [3.4] new
- 04 EnSRF against StochasticEnKF in the loop [3.5] new
- 05 LETKF with state and observation coordinates [3.6] new
- 06 Inflators in the loop, and additive noise with a key per cycle [3.7, 3.8] new
- 07 Independent keys per window [3.9] new

**Part 4 · Smoothers**
- 00 EnKS [4.1] new
- 01 EnsembleRTS [4.2] new
- 02 FixedLagSmoother [4.3] new
- 03 EnsembleSqrtSmoother [4.4] new
- 04 IES, the iterative ensemble smoother [4.5] new
- 05 Choosing a smoother: offline or online, memory budget [4.6] new
- 06 Online fixed-lag smoothing with a rolling buffer [12.8] new

**Part 5 · Ensemble Kalman processes**
- 00 EKI [5.1] new
- 01 TEKI [5.2] new
- 02 GNKI [5.3] new
- 03 ETKI [5.4] new
- 04 SparseInversion [5.5] new
- 05 EKS as an ergodic sampler and as ensemble VI [5.6, 10.8] new
- 06 UKI and its sigma points [5.7, 5.8] new (`filterax.processes.sigma_points` verified; gaussx also exports `sigma_points`, see Links out)
- 07 Schedulers: fixed, data-misfit, EKS-stable, and past `algo_time` 1 [5.9, 5.10] new

**Part 6 · Localisation and inflation: why**
- 00 Spurious correlations and sample-covariance rank [6.1] new
- 01 R-localisation against B-localisation [6.2] new
- 02 Filter divergence [6.3] new
- 03 Multiplicative against RTPS against RTPP [6.4] new

**Part 7 · Diagnostics of a filter**
- 00 Ensemble spread and RMSE: is the filter alive [7.1] new, on `ensemble_spread`, `rmse_vs_truth`
- 01 Innovation chi-squared and normalised innovations [7.3] new
- 02 The Desroziers diagnostic [7.4] new
- 03 Degrees of freedom for signal [7.7] new, on `dfs_from_ensemble`, `dfs_from_gain`
- 04 Effective sample size and weight degeneracy [7.8] new, on `effective_ensemble_size`, `weight_entropy`

**Part 8 · Differentiable data assimilation**
- 00 Why differentiable [8.1] new
- 01 Gradients through stochastic and deterministic filters: the eigh degeneracy [8.2] new
- 02 The scan, vmap and remat idiom of `differentiable_assimilate` [8.3] new
- 03 Carry dtypes and extension keyword arguments [8.4] new
- 04 Pattern A: learn the dynamics, including a 100-step end-to-end run [8.5, 12.9] new
- 05 Pattern B: learn the observation operator [8.6] new
- 06 Pattern C: meta-learn inflation, localisation radius and R [8.7] new
- 07 Checkpoint placement and adjoints [8.8] new, on `RecursiveCheckpointAdjoint`, `TruncatedAdjoint`
- 08 ROAD-EnKF [8.9] new (the master list says not implemented; `road_enkf_grad_step` and `road_enkf_loss_and_grad` are exported)
- 09 NLL, MSE, CRPS and spread–skill as losses [8.10] new

**Part 9 · optax integration**
- 00 `filterax.optax.eki` as a gradient transform [9.1] new
- 01 `filterax.optax.eks` [9.2] new
- 02 `filterax.optax.uki` [9.3] new
- 03 Composing with `optax.chain` [9.4] new
- 04 Hybrid SGD and EKI with `multi_transform` [9.5] new

**Part 10 · Particle filters and sequential Monte Carlo**
- 00 Bootstrap particle filter [10.3] new, on `smc.particle_filter`, `smc.bootstrap` (the master list says not in core; it is)
- 01 Auxiliary and guided particle filters [10.4] new, on `smc.auxiliary`, `smc.guided`
- 02 Tempered SMC against EKI [10.5] exists F `smc_tempered_vs_eki`
- 03 Variational SMC: a learned proposal trained on the log-evidence [10.6] new (the pieces are `AbstractProposal` and the gradient policies of `smc._gradients`; a learned-proposal example is not in the code, unverified)
- 04 Filtering variational objectives on Lorenz [10.7] new (same caveat as 03)
- 05 An amortised filter trained through `differentiable_assimilate` [10.10] new (needs an encoder from geonnax; no filterax code for the encoder, unverified)
- 06 Localised particle filter on Lorenz-96 [no master ID] exists F `smc_lorenz96_localized`

**Part 11 · Integration**
- 00 A filterax filter as a `pipekit` analysis step [11.3] new, on `filterax.pipekit.FilterAnalysisStep`, `DynamicsForwardModel`

**Part 12 · Benchmarks**
- 00 Lorenz-63: ETKF, EnSRF and LETKF on the standard benchmark [12.1] port G `ensemble_kalman` (the GP file already places that notebook with filterax)
- 01 Lorenz-96: LETKF with adaptive inflation [12.2] new
- 02 One-dimensional heat equation as a state-space model [12.3] new (a toy PDE written in the notebook; no PDE library needed, unverified whether finitevolX should supply it)

**Links out**
- gaussx Part 0.06 Covariance updates and the Joseph form: the update every filter here uses, and why the symmetric form is not enough.
- gaussx Part 0.03 Bayesian updates, sequential and batch: the conjugate update that Part 0 and Part 1 build on.
- gaussx Part 0.02 Parameterisations: information against covariance form, for the filters that carry a precision.
- gaussx Part 1.07 Woodbury: the solve behind the ensemble gain with a diagonal R.
- gaussx Part 1.03 Toeplitz and Part 1.02 Kronecker sums: structured R in Part 1.03.
- gaussx Part 2.00 Integrators: the unscented transform behind UKI and its sigma points.
- gaussx Part 3.00 Kalman filter and RTS smoother, Part 3.03 Parallel and square-root filters, Part 3.04 Nonlinear filters and smoothers: the parametric references that the ensemble filters are checked against.
- kernellib Part 8.01 Great-circle and sphere kernels, tapering and localisation: the taper functions that filterax's localisation imports from `kernellib`.
- diagnostix Part 0 Probabilistic skill scores: rank histograms, spread–skill and CRPS, used with Part 7 and Part 8.09.
- vardax Part 4.03 3D-Var and the Kalman filter and Part 5.04 4D-Var against differentiable EnKF: 3D-Var as a Kalman update and 4D-Var against differentiable EnKF.
- pipekit-cycle Part 0.05 Composing a cycle: the cycle that runs a filterax filter in Part 11.
- pyrox Part 6.01 Markov GPs with Kalman filtering and Part 6.07 State-space models beyond GPs (the ensemble Kalman likelihood as a NumPyro factor): where a filter's likelihood goes into a probabilistic model.
- pyrox Part 9.03 Ensemble primitives: the other, unrelated meaning of "ensemble" (MAP and VI ensembles), to keep apart from these.
- integrix (no numbered series yet): `effective_sample_size` and the `resample_*` functions, the same quantities as `smc.ESSTrigger` and the resamplers in Part 10.
- pipekit-train (no numbered series for this yet): the training loops that Part 8's learning patterns plug into.
- geonnax (no numbered series for this yet): the encoders and MLP decoders used in Part 3.02, Part 8.05 and Part 10.05.

(tutorials-filter-vardax)=
## vardax: variational data assimilation (2 notebooks)

These two come from the filter master list; the rest of vardax's series is on [the variational page](#tutorials-var).

**Part 4 · Optimal interpolation and 3DVar**
- 03 3D-Var and the Kalman filter: the same analysis with B = P^f [0.7] port R `assimilation/02_threedvar`, R `plume_simulation/notebooks/assimilation/00_3dvar_derivation.md`

**Part 5 · Strong-constraint 4DVar**
- 04 4D-Var with adjoints, and how differentiable EnKF compares [0.8] port R `assimilation/03_strong_4dvar` (vardax `StrongFourDVar`; the comparison table is new)

**Links out**
- filterax Part 2.01 ETKF and Part 8.00 Why differentiable: the ensemble side of the comparison.
- gaussx Part 0.03 Bayesian updates: why the Kalman update and the 3D-Var minimum are the same number.
- gaussx Part 3.00 Kalman filter and RTS smoother: the sequential form that 3D-Var reproduces.

(tutorials-filter-pipekit-cycle)=
## pipekit-cycle: assimilation cycles (1 notebook)

**Part 0 · Protocols and adjoints**
- 05 Sequential, graph and cycle composition of analysis steps [11.4] exists (part) K `docs/tutorials/ensemble-da.md`, K `docs/tutorials/da-cycle.md` (written as docs tutorials, not notebooks; they use `EnsembleDACycle`, `CallableForward`, `EnsembleInflator`)

**Links out**
- filterax Part 3.03 The ETKF loop end to end and Part 11.00 A filterax filter as a pipekit analysis step: the analysis step that the cycle runs.
- filterax Part 5.00 EKI: the `IterativeProcess` family of the cycle package.
- vardax Part 4.03 3D-Var and the Kalman filter and Part 5.04 4D-Var against differentiable EnKF: `DACycle` and `SmootherCycle` as the variational counterparts.

(tutorials-filter-diagnostix)=
## diagnostix: ensemble skill scores (3 notebooks)

**Part 0 · Probabilistic skill scores**
- 00 Rank histograms and reliability [7.2] new, on `rank_histogram`, `reliability`
- 01 Spread–skill [7.5] new, on `spread_skill`
- 02 CRPS and calibration beyond Gaussianity [7.6] new, on `crps`, `crps_gaussian`, `coverage`

**Links out**
- filterax Part 7.00 Ensemble spread and RMSE and Part 7.01 Innovation chi-squared: the filter-side diagnostics (innovations, Desroziers) that diagnostix does not hold.
- filterax Part 8.09 NLL, MSE, CRPS and spread–skill as losses: the same scores used as training signals.
- pyrox Part 10.00 Scoring a GP's predictions: the GP list's own use of these scores, a candidate to move here.

(tutorials-filter-elsewhere)=
## Owned elsewhere

- **gaussx** (placed by the GP list, not placed again): sequential Bayesian inference as natural-form addition [0.2] is gaussx Part 0.03; Kalman filter from scratch [0.3] is gaussx Part 3.00; Joseph-form update [0.4] is gaussx Part 0.06; information against covariance form [0.9] is gaussx Part 0.02; low-rank covariance as a structured operator [1.3] and diagonal R to a Woodbury gain [11.1] are gaussx Part 1.07.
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
