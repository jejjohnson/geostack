---
title: "Variational data assimilation: the tutorial map"
subtitle: "GeoStack · library tutorials · 8 December 2026"
short_title: "Variational DA"
description: "The tutorial map of the variational master list: 82 sections placed in vardax and the libraries it leans on, with the notebook number each has in its library's series."
label: "tutorials-var"
date: "2026-12-08"
keywords: ["tutorials", "variational data assimilation", "4DVar", "vardax", "pipekit-cycle", "argminax", "integrix", "gaussx", "sesmax", "plumax", "pipekit-train"]
---

+++ {"part": "abstract"}

This page maps the variational master list onto the libraries that will teach it.
vardax owns 59 notebooks, pipekit-cycle 6, argminax 2, sesmax 2, pipekit-train 2, integrix 1, gaussx 1 and plumax 1.
Case studies and some GP-list parts are owned elsewhere, and four items are missing from vardax.
The ownership rule and the merged series of every repo are on [the map](#library-tutorials).

+++

The master list is `research_notebook/projects/assimilation/docs/TUTORIAL_MASTER_LIST_VARIATIONAL.md` (IDs in brackets, 82 tutorials), and its IDs stay in brackets for tracing.
Owners were checked against the capability indexes, `vardax/src/vardax/__init__.py` and each repo's `origin/main` on 8 December 2026.
IDs quoted from the filtering list are prefixed `filter`, and that list's sections are on [the filter page](#tutorials-filter).

Status marks (**port**, **new**, **exists**, **missing**; `(part)` means one notebook covers several tutorials or only part of this one) and source codes are defined on [the map](#library-tutorials); on this page R is the research notebook, V vardax docs and `tests/` a test file.

(tutorials-var-vardax)=
## vardax: variational data assimilation (59 notebooks)

The master list was written before several vardax changes.
Names that no longer match the code are noted on the line: `somax` is now `sesmax-ocean`, the `pipekit_train.Loss` adapter is now a set of tasks, and `OneStepAdjoint` is a deprecated alias of `argminax.adjoint.OneStep`.

**Part 0 · Foundations**
- 00 The variational reformulation: the argmin is the posterior mean [0.4] new
- 01 Your first assimilation: BLUE in five lines with `OptimalInterpolation` [0.6] new

**Part 1 · Observation operators**
- 00 `MaskedIdentity` and the symmetric-masking invariant [1.1] exists V `15_observation_operators` (part)
- 01 `LinearObs`: explicit and structured H [1.2] new
- 02 `AveragingKernel`: satellite footprints and the prior contribution [1.3] exists V `15_observation_operators` (part)
- 03 `MultiInstrumentFusion`: heterogeneous instruments [1.4] exists V `15_observation_operators` (part)
- 04 Writing a custom `ObservationOperator`, with an adjoint test [1.5] new, on V `tests/test_pipekit_protocols.py`

**Part 2 · Forward models and priors**
- 00 Lorenz-63 and Lorenz-96 as forward models [2.2] port R `src/assimilation/lorenz63.py`, `lorenz96.py` (`Lorenz63`, `Lorenz96`, `simulate_lorenz*` exist in vardax; the two-level system has no class, see Missing)
- 01 Diagonal B and the tagged-operator gotcha [3.1] new
- 02 Dynamical priors: the forward model as φ [3.3] exists V `09_param_estimation_L63` (part)

**Part 3 · Autoencoder priors and latent assimilation**
- 00 AE prior architectures: `BilinAEPrior`, `ConvAEPrior`, `MLPAEPrior` [4.1] new
- 01 Pretraining an AE prior on simulated trajectories [4.2] exists V `07_prior_pretraining_L63`
- 02 Latent-space DA: assimilate in z, decode to x [4.3] new (V docs chapter `18_latent_da` and design page `latent_da.md` exist)
- 03 Observation encoders for `AmortizedPosterior` [4.4] new

**Part 4 · Optimal interpolation and 3DVar**
- 00 BLUE: the closed-form update, derived [5.1] new
- 01 The `OptimalInterpolation` API [5.2] port R `01_optimal_interpolation`
- 02 OI with a Matérn B [5.3] new (needs gaussx Part 5.00)
- 03 The 3DVar cost and its equivalence with BLUE [6.1, filter 0.7] new
- 04 `ThreeDVar` and the choice of minimiser [6.2] port R `02_threedvar`
- 05 3DVar with a nonlinear H [6.3] new

**Part 5 · Strong-constraint 4DVar**
- 00 The 4DVar cost: control is x₀, the model is perfect [7.1] new
- 01 `StrongFourDVar` end to end on Lorenz-63 [7.2] exists V `01_model_based_4dvar_L63` (R `03_strong_4dvar` is the older version)
- 02 `forward_adjoint` choices and their memory and time [7.3] new
- 03 Lorenz-96 with partial observations [7.4] port R `10_lorenz96_benchmark`
- 04 4D-Var against differentiable EnKF [filter 0.8] port R `assimilation/03_strong_4dvar` (the comparison table is new)

**Part 6 · Weak-constraint 4DVar**
- 00 The model-error term: Q against B and R [8.1] new
- 01 `WeakFourDVar`: running it, and where it stalls on long windows [8.2] exists V `12_weak_constraint_4dvar_L63` (R `04_weak_4dvar`)
- 02 Imbalance failure modes [8.3] new

**Part 7 · Incremental 4DVar**
- 00 The incremental idea: Gauss–Newton outer, CG inner [9.1] new
- 01 `IncrementalFourDVar`: tuning outer and inner iterations [9.2] port R `05_incremental_4dvar`
- 02 The control-variable transform χ = B^(−½) δx [9.3] new

**Part 8 · FourDVarNet**
- 00 Unrolled-iteration maths: a learned solver as a K-step network [10.1] exists V `02_unrolling_vs_fixedpoint_L63` (part)
- 01 `FourDVarNet1D` and `FourDVarNet2D` [10.2] exists V `03_4dvarnet_L63`, `04_4dvarnet_2d_demo` (R `06_fourdvarnet`)
- 02 Training a FourDVarNet: simulation-based and reconstruction losses [10.3] exists V `05_end_to_end_L63`, `06_end_to_end_L96` (part)
- 03 `solver_adjoint` dispatch: checkpoint, one-step, implicit [10.4] new

**Part 9 · Amortized posterior**
- 00 Simulation-based inference: when amortization wins [11.1] new
- 01 `RegressionHead`: a diagonal-Gaussian head trained by NLL [11.2] exists V `17_amortized_posterior_L63` (R `07_amortized_posterior`)

**Part 10 · Posterior uncertainty**
- 00 `LaplaceCovariance`: the Gauss–Newton Hessian at the MAP [13.1] exists V `14_posterior_uncertainty_L63` (part)
- 01 `GaussNewtonHessian`: reusing the incremental Hessian [13.2] exists V `14_posterior_uncertainty_L63` (part)
- 02 `EnsembleCovariance`: the sample covariance of M analyses [13.3] exists V `14_posterior_uncertainty_L63` (part)
- 03 `GaussianMarkLikelihood`: a `Posterior` as a dict for downstream models [13.4] new

**Part 11 · Validation gates**
- 00 The six-step cycle: why amortized heads need calibration gates [14.1] new
- 01 `assert_posterior_agreement` against an oracle [14.2] exists V `17_amortized_posterior_L63` (part)
- 02 `assert_adjoint_calibrated`: a random-vector probe [14.3] exists V `17_amortized_posterior_L63` (part)
- 03 `simulation_based_calibration` and rank histograms [14.4] exists V `17_amortized_posterior_L63`, `14_posterior_uncertainty_L63` (part)

**Part 12 · Cycles**
- 00 `VarDACycle`: chaining forecast and analysis windows [15.1] exists V `16_cycled_assimilation_L63`
- 01 `VarSmootherCycle`: windowed retrospective analysis [15.2] new
- 02 `obs_source`: loading observations per cycle [15.3] exists V `16_cycled_assimilation_L63` (part)

**Part 13 · Training with pipekit-train**
- 00 The `train_step` primitive: `filter_value_and_grad` and optax [16.1] new
- 01 The `vardax.adapters.pipekit_train` tasks: `ReconTask`, `PriorTask`, `AmortizedNLLTask` [16.2] new (the master list's `VardaxReconLoss` is not a shipped name)

**Part 14 · Performance and debugging**
- 00 `eqx.filter_jit`: what is traced and what stays static [17.1] new
- 01 `eqx.filter_vmap` over batches and over methods [17.2] new, on R `src/assimilation/benchmark.py`
- 02 Memory profiling of the adjoint variants on long windows [17.3] new
- 03 `decomposed_loss`: splitting the prior and observation costs [18.1] new
- 04 Residual diagnostics: what a healthy window looks like [18.2] new
- 05 Common failure modes [18.3] new

**Part 15 · Extending vardax**
- 00 Writing your own `AnalysisStep` [19.1] new
- 01 Protocol-conformance tests [19.2] port V `tests/test_pipekit_protocols.py`

**Part 16 · Benchmarks**
- 00 Lorenz-63 and Lorenz-96 benchmarks across the seven methods [20.1] port R `08_benchmark_comparison`, `10_lorenz96_benchmark`, `12_lorenz96_2l_benchmark`

Already in vardax's docs with no master-list entry (not scoped here, for the owner to place): notebooks `08_classical_4dvar_vs_4dvarnet_L63`, `10_bilevel_opt_L63`, `11_gradient_learning_L63`, `13_neural_closure_L96`, and the library names `DualThreeDVar`, `ReducedBasisFourDVar`, `SpaceTimeFieldVar`, `learned_descent`, `optimal_estimation`, `bayes_cg_marginals`, which have chapters 21–24 or design pages but no tutorial in the master list.

**Links out**

- pipekit-cycle Part 0.00 The cycle protocols: what `ForwardModel`, `ObservationOperator` and `AnalysisStep` are, needed from Part 0 on.
- gaussx Part 0.03 Bayesian updates, sequential and batch: the update that Part 0 and OI specialise.
- gaussx Part 0.04 Conditionals and the Schur complement: the Kalman gain in BLUE (Part 4.00).
- gaussx Part 0.06 Covariance updates and the Joseph form: the posterior covariance of the analysis.
- gaussx Part 1.00 Operators, tags and dispatch: why a diagonal B must be tagged (Part 2.01).
- gaussx Part 1.07 Woodbury: the observation-space solve behind OI and the dual 3DVar.
- gaussx Part 1.10 Solver strategies, and Part 1.11 Preconditioned CG and BBMM: the inner CG of incremental 4DVar (Part 7).
- gaussx Part 5.00 Structured covariances for assimilation (new, below): Matérn and Kronecker B and its square root, for Parts 4.02 and 7.02.
- gaussx Part 0.08 Differentiating through a solve: gradients through the inner solve (Parts 5.02 and 8.03).
- vardax Part 4.03 3D-Var against Kalman [filter 0.7] and Part 5.04 4D-Var against differentiable EnKF [filter 0.8]: the contrast for Parts 4 and 5, with the filterax side on [the filter page](#tutorials-filter).
- pipekit-cycle Part 0.03 The adjoint of a forward model (new, below): VJP against a hand-coded adjoint, for Part 5.02.
- argminax Part 1.00 Adjoint variants of a minimiser (new, below): the background for Part 8.03.
- pipekit-train Part 0.00 Training a vardax model in a `TrainingLoop` (new, below): the loop around Part 13.
- diagnostix (existing docs, unnumbered): rank histograms and calibration scores behind Part 11.03; pyrox Part 10.00 Scoring a GP's predictions covers the same scores.
- geonnax (existing docs, unnumbered): the ConvLSTM and encoder layers under `RecurrentRule` and the AE priors in Part 3.
- gauss_flows (existing docs, unnumbered): the flow primitives the conditional-flow head would need (Part 9, Missing).
- sesmax Part 0.00 and 0.01 (new, below) and plumax Part 0.00 (new, below): the models to assimilate into, for Parts 5 to 7 and Part 16.

(tutorials-var-pipekit-cycle)=
## pipekit-cycle: the cycle protocols (6 notebooks)

pipekit's existing `docs/tutorials/da-cycle.md` runs a forecast-only `Cycle` and an `EnsembleDACycle`; these tutorials sit beside it.
Its numbers are those of the merged series on [the map](#library-tutorials).

**Part 0 · Protocols and adjoints**
- 00 The cycle protocols: `ForwardModel`, `ObservationOperator`, `AnalysisStep` [0.5] new
- 01 What a `ForwardModel` is and how a cycle steps it [2.1] new
- 02 Writing a custom `ForwardModel`: 1-D advection–diffusion [2.6] new
- 03 What is an adjoint? VJP against a hand-coded adjoint model [12.1] new (`TangentLinearModel`, `SupportsAdjoint`)
- 04 Adjoint specs: direct, recursive-checkpoint, backsolve, implicit, truncated [12.2] new (`AdjointSpec`)
- 05 Composing a cycle in a `pipekit.Sequential` pipeline [15.4, filter 11.4] exists (part) K `docs/tutorials/ensemble-da.md`, K `docs/tutorials/da-cycle.md`

**Links out**

- vardax Part 5.02 `forward_adjoint` choices: where the adjoint specs are used on a real cost.
- vardax Part 12.00 `VarDACycle`: a cycle built from a variational method.
- integrix (existing docs, unnumbered): `DiffraxForwardModel` and the steppers for Part 0.02.
- filterax Part 3.00 The protocol family and Part 3.01 Plugging in a JAX dynamics model [filter 3.1, filter 3.2]: the ensemble counterpart, on [the filter page](#tutorials-filter).

(tutorials-var-argminax)=
## argminax: differentiating through a minimiser (2 notebooks)

argminax has one docs notebook (`blr_walkthrough`); these two are Part 1 of its merged series, and Part 0 (Gaussian posteriors at a minimum) is on [the Bayesian-NN page](#tutorials-bnn).

**Part 1 · Adjoint variants**
- 00 `ImplicitAdjoint` and `RecursiveCheckpointAdjoint` for the inner solver [12.3] new (`safe_implicit_adjoint`, `to_optimistix_adjoint`, `hypergradient`)
- 01 Writing your own adjoint: `OneStep` as the template [12.4] new (`OneStep`, `KStep`; vardax's `OneStepAdjoint` is a deprecated alias of the first)

**Links out**

- gaussx Part 0.08 Differentiating through a solve: the implicit-function step for linear solves.
- vardax Part 8.03 `solver_adjoint` dispatch: the use of these adjoints on a learned solver.
- pipekit-cycle Part 0.04 Adjoint specs: the sibling choice for the forward model rather than the solver.

(tutorials-var-integrix)=
## integrix: steppers and scans (1 notebook)

integrix has one docs notebook (`theory_convergence`); this tutorial stays Part 0 of its merged series.

**Part 0 · Scans and checkpoints**
- 00 Unrolled loops against `lax.scan`, and checkpointed scans [17.4] new (`integrix.adjoint.checkpointed_scan`, `scan_for`, `truncated_scan`; vardax's rollout already uses `checkpointed_scan`)

**Links out**

- vardax Part 8.00 Unrolled-iteration maths: the `n_solver_steps` choice this tutorial serves.
- pipekit-cycle Part 0.04 Adjoint specs: the same memory trade-off at the cycle level.

(tutorials-var-gaussx)=
## gaussx: covariances for assimilation (1 notebook)

**Part 5 · Covariances for assimilation** (gaussx-linalg; Parts 0 to 3 are on [the GP page](#tutorials-gp) and Part 4 on [the Bayesian-NN page](#tutorials-bnn))
- 00 Structured B: Matérn through the SPDE precision, Kronecker space × time, and B^(½) [3.2] new (`spde_precision_grid`, `KroneckerSumSqrt`, `sqrt`; the master list names an unspecified G notebook, and `kronecker_eigen` is the nearest, unverified)

**Links out**

- gaussx Part 1.06 Kronecker eigendecompositions, and Part 1.03 Toeplitz: the factors under the structured B.
- pyrox Part 2.04 SPDE Matérn on a mesh, as a GMRF: the same precision used as a GP prior.
- kernellib Part 1.00 Kernel operators: the dense and implicit covariance the SPDE form replaces.
- vardax Part 4.02 OI with a Matérn B, and Part 7.02 the control-variable transform: the users of this part.

(tutorials-var-sesmax)=
## sesmax: models to assimilate into (2 notebooks)

sesmax-core provides `sesmax_core.da.VardaxForwardModel` and `WindowOperator`; sesmax-ocean the shallow-water and QG models.
The master list calls them `somax`.

**Part 0 · Assimilation into ocean models** (sesmax-core, sesmax-ocean)
- 00 Shallow water on the sphere as a `ForwardModel`, with strong 4DVar [2.3] new (`SphericalSWM`)
- 01 Quasi-geostrophic flow as a `ForwardModel`, with incremental 4DVar [2.4] new (`BarotropicQG`, `BaroclinicQG`, `SphericalQG`)

**Links out**

- vardax Part 5.01 `StrongFourDVar` end to end, and Part 7.01 `IncrementalFourDVar`: the methods used.
- pipekit-cycle Part 0.02 Writing a custom `ForwardModel`: the protocol the adapter fills.

(tutorials-var-plumax)=
## plumax: a plume model to assimilate into (1 notebook)

`plumax.solve_coupled` already runs a MAP and Laplace solve on vardax.

**Part 0 · Assimilation into plume models** (plumax.gauss_puff)
- 00 A Gaussian-puff dispersion model as a `ForwardModel` [2.5] new (`plumax.gauss_puff`; plumax has no `ForwardModel` adapter in the index, so `pipekit_cycle.CallableForward` is the likely route, unverified)

**Links out**

- vardax Part 1.02 `AveragingKernel`: the retrieval operator on the observation side.
- vardax Part 9.01 `RegressionHead`: the amortized head the master list pairs with this model.
- pipekit-cycle Part 0.02 Writing a custom `ForwardModel`.

(tutorials-var-pipekit-train)=
## pipekit-train: training a variational model (2 notebooks)

pipekit's `docs/notebooks/pipekit_train_quickstart` and `pipekit_train_cycle_handoff` exist; these two sit beside them.

**Part 0 · Variational models in a TrainingLoop**
- 00 `TrainingLoop` end to end for FourDVarNet: checkpoints and early stopping [16.3] new, on `vardax.adapters.pipekit_train`
- 01 `HyperSweep` over solver steps and hidden width [16.4] new (that the vardax tasks run under `HyperSweep` is unverified)

**Links out**

- vardax Part 13.01 The pipekit-train tasks: the task that a loop runs.
- vardax Part 8.02 Training a FourDVarNet: the loss and data the loop wraps.
- pipekit-train existing notebook `pipekit_train_cycle_handoff`: the cycle side of the same hand-off.

(tutorials-var-elsewhere)=
## Owned elsewhere

- **gaussx (GP list)**: the Bayesian update in prior, likelihood and posterior form [0.1] is gaussx Part 0.03 (filter 0.2 duplicates it).
- **gaussx (GP list)**: the Gaussian–Gaussian closure in covariance and information form [0.2] is gaussx Part 0.02 Parameterisations (filter 0.9 duplicates it).
- **gaussx (GP list) and filterax**: the Kalman update derived from scratch [0.3] is gaussx Part 3.00 Kalman filter and RTS smoother, with [filter 0.3]. vardax keeps its own derivation of BLUE for OI (5.1).
- **research notebook**: SSH satellite interpolation with `FourDVarNet2D` [20.2], methane single-overpass retrieval [20.3] (the model side is plumax's `solve_coupled`), and multi-instrument fusion of TROPOMI, EMIT and GHGSat [20.4]. They are applied case studies.

(tutorials-var-missing)=
## Missing

Missing in vardax (reported, not written):
- `ConditionalFlowHead` [11.3]: a stub that raises `NotImplementedError` until `gauss_flows` is a dependency.
- `ScoreDiffusionHead` [11.4]: a stub that raises until a diffrax reverse-SDE pipeline lands.
- A plugin or entry-point mechanism for third-party methods [19.3]: nothing in `src/` or `pyproject.toml` defines one, so the tutorial has nothing to teach.
- A two-level Lorenz-96 class: the master list's 2.2 covers it, but vardax has only `Lorenz63` and `Lorenz96`; the two-level right-hand side is written by hand in V notebook `13_neural_closure_L96`. The tutorial 2.2 itself is scoped above.
