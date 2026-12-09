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

(tutorials-var-vardax-0)=
### Part 0 · Foundations (vardax)

A prior and a likelihood give a posterior, the Gaussian case has a closed form, and the same answer is the minimiser of a cost, which is why vardax minimises.

**Key equations**
- Bayes: $p(\vect{x} \mid \vect{y}) \propto p(\vect{y} \mid \vect{x}) p(\vect{x})$
- Gaussian closure: $p(\vect{x}) = \mathcal{N}(\vect{x}_b, \mat{B})$, $p(\vect{y} \mid \vect{x}) = \mathcal{N}(\mat{H}\vect{x}, \mat{R})$
- Information form: $\gmat{\Lambda}^a = \mat{B}^{-1} + \mat{H}^\top \mat{R}^{-1} \mat{H}$, $\gvect{\eta}^a = \mat{B}^{-1} \vect{x}_b + \mat{H}^\top \mat{R}^{-1} \vect{y}$
- Kalman gain and update: $\mat{K} = \mat{B} \mat{H}^\top (\mat{H} \mat{B} \mat{H}^\top + \mat{R})^{-1}$, $\vect{x}^a = \vect{x}_b + \mat{K}(\vect{y} - \mat{H} \vect{x}_b)$
- 3DVar cost: $J(\vect{x}) = \frac{1}{2}\Vert \vect{x} - \vect{x}_b\Vert^2_{\mat{B}^{-1}} + \frac{1}{2}\Vert \vect{y} - \mat{H}\vect{x}\Vert^2_{\mat{R}^{-1}}$
- Argmin equals the posterior mean in the linear-Gaussian case; minimising is needed for nonlinear H, structured B and large state dimension

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | The variational reformulation: the argmin is the posterior mean | 0.4 | new | cost against posterior, 3DVar reduces to BLUE for linear H |
| 01 | Your first assimilation: BLUE in five lines with `OptimalInterpolation` | 0.6 | new | minimal 1-D toy, bridge to Part 4 |

(tutorials-var-vardax-1)=
### Part 1 · Observation operators (vardax)

Every vardax method takes an `ObservationOperator`, and this part walks the shipped catalogue and the protocol, ending with a custom operator and its adjoint test.

**Key equations**
- Masked identity: $H(\vect{x}) = \vect{m} \odot \vect{x}$, $\mat{H}' = \mathrm{diag}(\vect{m})$
- Symmetric masking: $\vect{r} = \vect{m} \odot (\vect{y} - H(\vect{x}))$, masked on both sides, since $\vect{m} \odot \vect{y} - H(\vect{x})$ biases the analysis
- Explicit linear operator: $\mat{H} \in \mathbb{R}^{N_y \times N_x}$ as a lineax operator, structured through gaussx (Toeplitz, block-diagonal)
- Averaging kernel: $H(\vect{x}) = \mat{A}(\vect{h} \odot \vect{x} + (1 - \vect{h}) \odot \vect{x}_a)$, with a structured Jacobian from `linearize`
- Several instruments: one $\mat{H}_i$ and $\mat{R}_i$ each, output a dict of arrays by instrument name
- Adjoint test: $\langle \mat{H}' \delta\vect{x}, \vect{w} \rangle = \langle \delta\vect{x}, \mat{H}'^\top \vect{w} \rangle$ for random $\delta\vect{x}$ and $\vect{w}$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | `MaskedIdentity` and the symmetric-masking invariant | 1.1 | exists V `15_observation_operators` (part) | dense state, sparse observations, symmetric masking |
| 01 | `LinearObs`: explicit and structured H | 1.2 | new | explicit H, structured H, computational dispatch |
| 02 | `AveragingKernel`: satellite footprints and the prior contribution | 1.3 | exists V `15_observation_operators` (part) | smoothing kernel plus prior (Rodgers), adjoint sanity check |
| 03 | `MultiInstrumentFusion`: heterogeneous instruments | 1.4 | exists V `15_observation_operators` (part) | `InstrumentRegistry`, `InstrumentSpec`, per-instrument R |
| 04 | Writing a custom `ObservationOperator`, with an adjoint test | 1.5 | new, on V `tests/test_pipekit_protocols.py` | protocol conformance, adjoint test |

(tutorials-var-vardax-2)=
### Part 2 · Forward models and priors (vardax)

A forward model is a one-step map that a rollout composes, and a prior is either a covariance B or the forward model itself used as a regulariser.

**Key equations**
- Lorenz-63: $\dot{x} = \sigma(y - x)$, $\dot{y} = x(\rho - z) - y$, $\dot{z} = xy - \beta z$
- Lorenz-96: $\dot{x}_i = (x_{i+1} - x_{i-2}) x_{i-1} - x_i + F$
- Rollout: $\vect{x}_{t+1} = M(\vect{x}_t)$, one RK4 step per call, composed with `lax.scan`
- Diagonal B: $\mat{B} = \sigma_b^2 \mat{I}$, which a CG consumer needs wrapped in a tagged operator
- Dynamical prior: $\varphi(\vect{x}) = M^{n}(\vect{x})$, the forward model applied $n$ times with a chosen adjoint

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Lorenz-63 and Lorenz-96 as forward models | 2.2 | port R `src/assimilation/lorenz63.py`, `lorenz96.py` | RK4 step, `ForwardModel` interface, two-level system has no class (see Missing) |
| 01 | Diagonal B and the tagged-operator gotcha | 3.1 | new | σ_b² I, PSD tag for lineax CG |
| 02 | Dynamical priors: the forward model as φ | 3.3 | exists V `09_param_estimation_L63` (part) | `DynamicalPrior`, gradient flow, forward adjoint choice |

**Note on 00.** `Lorenz63`, `Lorenz96` and `simulate_lorenz*` exist in vardax; the two-level system has no class, see Missing.

(tutorials-var-vardax-3)=
### Part 3 · Autoencoder priors and latent assimilation (vardax)

An autoencoder trained on simulated states becomes a learned prior, and assimilating in its latent space turns an ill-posed problem into a better-posed one.

**Key equations**
- Encode then decode: $\varphi_\theta(\vect{x}) = D_\theta(E_\theta(\vect{x}))$, with a bottleneck dimension far below $N_x$ that imposes a manifold prior
- Reconstruction loss: $\mathcal{L}(\theta) = \mathbb{E}_{\vect{x}} \Vert \vect{x} - \varphi_\theta(\vect{x})\Vert^2$, pretrained on simulated trajectories
- Latent posterior: $q(\vect{z} \mid \vect{y}) \propto p(\vect{y} \mid D(\vect{z})) p(\vect{z})$
- Effective observation operator: $\mat{H} \circ D$, decode then observe
- Observation encoder: a context vector $\vect{c} = c_\psi(\vect{y}, \vect{m})$, which maps observations rather than states

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | AE prior architectures: `BilinAEPrior`, `ConvAEPrior`, `MLPAEPrior` | 4.1 | new | bilinear, conv and MLP priors, bottleneck as manifold |
| 01 | Pretraining an AE prior on simulated trajectories | 4.2 | exists V `07_prior_pretraining_L63` | reconstruction loss, simulation-based pretraining, `train_step` |
| 02 | Latent-space DA: assimilate in z, decode to x | 4.3 | new | decode then observe, conditioning of the latent problem |
| 03 | Observation encoders for `AmortizedPosterior` | 4.4 | new | `IdentityObsEncoder`, `MLPObsEncoder`, bridge to Part 9 |

**Note on 02.** V docs chapter `18_latent_da` and design page `latent_da.md` exist.

(tutorials-var-vardax-4)=
### Part 4 · Optimal interpolation and 3DVar (vardax)

OI is the closed-form linear-Gaussian update, 3DVar is the same problem as a cost that an optimiser can also solve when H is nonlinear.

**Key equations**
- Posterior covariance: $\mat{P}^a = (\mat{I} - \mat{K}\mat{H})\mat{B}$, or in Joseph form
- Observation-space solve: $(\mat{H}\mat{B}\mat{H}^\top + \mat{R}) \vect{w} = \vect{y} - \mat{H}\vect{x}_b$, then $\vect{x}^a = \vect{x}_b + \mat{B}\mat{H}^\top \vect{w}$, by CG or Woodbury
- Matérn background covariance: $k_\nu(r) = \sigma^2 \frac{2^{1-\nu}}{\Gamma(\nu)} (\sqrt{2\nu} r / \ell)^\nu K_\nu(\sqrt{2\nu} r / \ell)$, which couples observed to unobserved cells through $\mat{B}$
- 3DVar gradient: $\nabla J = \mat{B}^{-1}(\vect{x} - \vect{x}_b) - \mat{H}'^\top \mat{R}^{-1} (\vect{y} - H(\vect{x}))$, zero at the BLUE for linear H
- Kalman as sequential 3DVar: the Kalman analysis is the 3DVar minimiser with $\mat{B} = \mat{P}^f$
- Nonlinear H: a Gauss–Newton step $\delta\vect{x} = (\mat{B}^{-1} + \mat{H}'^\top \mat{R}^{-1} \mat{H}')^{-1} \nabla J$, with the minimiser chosen from BFGS, nonlinear CG or Gauss–Newton

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | BLUE: the closed-form update, derived | 5.1 | new | Kalman update derivation, covariance ellipses |
| 01 | The `OptimalInterpolation` API | 5.2 | port R `01_optimal_interpolation` | `lineax.CG` inner solve, `mask_aware` dispatch |
| 02 | OI with a Matérn B | 5.3 | new | observed to unobserved coupling, needs gaussx Part 8.00 |
| 03 | The 3DVar cost and its equivalence with BLUE | 6.1, filter 0.7 | new | cost against BLUE, Kalman as sequential 3DVar with B = Pᶠ |
| 04 | `ThreeDVar` and the choice of minimiser | 6.2 | port R `02_threedvar` | BFGS, nonlinear CG, Gauss–Newton via optimistix |
| 05 | 3DVar with a nonlinear H | 6.3 | new | `AveragingKernel`, when iterating pays off |

(tutorials-var-vardax-5)=
### Part 5 · Strong-constraint 4DVar (vardax)

With a perfect model the control is the initial state, and the cost is minimised through the adjoint of a rollout.

**Key equations**
- 4DVar cost: $J(\vect{x}_0) = \frac{1}{2}\Vert \vect{x}_0 - \vect{x}_b\Vert^2_{\mat{B}^{-1}} + \sum_t \frac{1}{2}\Vert \vect{y}_t - \mat{H}_t M_{1:t}(\vect{x}_0)\Vert^2_{\mat{R}_t^{-1}}$
- Gradient by the adjoint: $\nabla J = \mat{B}^{-1}(\vect{x}_0 - \vect{x}_b) - \sum_t (\mat{H}_t \mat{M}_{1:t})^\top \mat{R}_t^{-1} \vect{d}_t$ with innovation $\vect{d}_t = \vect{y}_t - \mat{H}_t M_{1:t}(\vect{x}_0)$
- Adjoint choice: checkpointed recursion, backsolve or forward mode, trading memory against time
- Against the ensemble: the adjoint cost, memory and Jacobian needs of 4DVar set beside differentiable EnKF

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | The 4DVar cost: control is x₀, the model is perfect | 7.1 | new | perfect-model assumption, control x₀ |
| 01 | `StrongFourDVar` end to end on Lorenz-63 | 7.2 | exists V `01_model_based_4dvar_L63` | long-window forecast, R `03_strong_4dvar` is the older version |
| 02 | `forward_adjoint` choices and their memory and time | 7.3 | new | recursive checkpoint, backsolve, forward mode, memory and time table |
| 03 | Lorenz-96 with partial observations | 7.4 | port R `10_lorenz96_benchmark` | what dynamics buy, partial observations |
| 04 | 4D-Var against differentiable EnKF | filter 0.8 | port R `assimilation/03_strong_4dvar` | cost, memory and Jacobian comparison table is new |

(tutorials-var-vardax-6)=
### Part 6 · Weak-constraint 4DVar (vardax)

Letting the model be wrong adds a model-error term and enlarges the control, which brings the imbalance failure modes that the strong form avoids.

**Key equations**
- Imperfect model: $\vect{x}_t = M(\vect{x}_{t-1}) + \gvect{\eta}_t$, $\gvect{\eta}_t \sim \mathcal{N}(0, \mat{Q})$
- Augmented control: $(\vect{x}_0, \gvect{\eta}_1, \dots, \gvect{\eta}_T) \in \mathbb{R}^{N + TN}$
- Weak cost: $J = \frac{1}{2}\Vert \vect{x}_0 - \vect{x}_b\Vert^2_{\mat{B}^{-1}} + \frac{1}{2}\sum_t \Vert \gvect{\eta}_t\Vert^2_{\mat{Q}^{-1}} + \frac{1}{2}\sum_t \Vert \vect{y}_t - \mat{H}_t \vect{x}_t\Vert^2_{\mat{R}_t^{-1}}$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | The model-error term: Q against B and R | 8.1 | new | model-error term, three covariances compared |
| 01 | `WeakFourDVar`: running it, and where it stalls on long windows | 8.2 | exists V `12_weak_constraint_4dvar_L63` (R `04_weak_4dvar`) | convergence pitfalls on long windows |
| 02 | Imbalance failure modes | 8.3 | new | augmented control diverges, when to lower Q |

(tutorials-var-vardax-7)=
### Part 7 · Incremental 4DVar (vardax)

Linearising the model and observation operator turns each outer step into a quadratic that conjugate gradients solves, and a square-root transform conditions it.

**Key equations**
- Linearisation: $M$ and $H$ linearised at the outer iterate $\vect{x}_b^{(k)}$
- Gauss–Newton Hessian: $\mat{J}''_{GN} = \mat{B}^{-1} + \sum_t (\mat{H}'_t \mat{M}'_t)^\top \mat{R}^{-1} (\mat{H}'_t \mat{M}'_t)$
- Inner solve: $\mat{J}''_{GN} \delta\vect{x}^\star = -\nabla J$ by `lineax.CG`
- Control-variable transform: $\gvect{\chi} = \mat{B}^{-1/2} \delta\vect{x}$, which makes the background term $\frac{1}{2}\Vert \gvect{\chi}\Vert^2$ and the Hessian $\mat{I} + \mat{B}^{\top/2} \mat{H}^\top \mat{R}^{-1} \mat{H} \mat{B}^{1/2}$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | The incremental idea: Gauss–Newton outer, CG inner | 9.1 | new | linearised quadratic, outer and inner loops |
| 01 | `IncrementalFourDVar`: tuning outer and inner iterations | 9.2 | port R `05_incremental_4dvar` | `IncrementalConfig`, n_outer, n_inner, cg_tol |
| 02 | The control-variable transform χ = B^(−½) δx | 9.3 | new | `gaussx.sqrt(B)` preconditioning |

(tutorials-var-vardax-8)=
### Part 8 · FourDVarNet (vardax)

A learned solver unrolls a fixed number of descent steps in which a network modulates the gradient, and the whole thing trains end to end.

**Key equations**
- Unrolled step: $\vect{x}^{(k+1)} = \vect{x}^{(k)} - \alpha \Phi_\phi(\nabla J(\vect{x}^{(k)}), \vect{x}^{(k)}, \vect{h}^{(k)})$
- Modulator: $\Phi_\phi$ is a learned ConvLSTM with hidden state $\vect{h}^{(k)}$
- Learned prior inside the cost: $\varphi_\theta$ in $J$
- Adjoint of the solver: checkpoint, one-step or implicit differentiation of the $K$ steps

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Unrolled-iteration maths: a learned solver as a K-step network | 10.1 | exists V `02_unrolling_vs_fixedpoint_L63` (part) | K-step network, unrolling against fixed point |
| 01 | `FourDVarNet1D` and `FourDVarNet2D` | 10.2 | exists V `03_4dvarnet_L63`, `04_4dvarnet_2d_demo` (R `06_fourdvarnet`) | 1-D and 2-D walkthrough |
| 02 | Training a FourDVarNet: simulation-based and reconstruction losses | 10.3 | exists V `05_end_to_end_L63`, `06_end_to_end_L96` (part) | `train_step`, `reconstruction_loss`, bridge to Part 13 |
| 03 | `solver_adjoint` dispatch: checkpoint, one-step, implicit | 10.4 | new | recursive checkpoint, `OneStep`, implicit |

(tutorials-var-vardax-9)=
### Part 9 · Amortized posterior (vardax)

An amortized head maps observations straight to a posterior, and it wins when the same inversion is needed many times.

**Key equations**
- Amortized posterior: $q_\phi(\vect{x} \mid \vect{y})$ trained on simulated pairs $(\vect{x}, \vect{y})$
- Diagonal-Gaussian head: $q_\phi(\vect{x} \mid \vect{y}) = \mathcal{N}(\gvect{\mu}_\phi(\vect{y}), \mathrm{diag} \gvect{\sigma}_\phi^2(\vect{y}))$, trained by the negative log-likelihood $-\log q_\phi(\vect{x} \mid \vect{y})$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Simulation-based inference: when amortization wins | 11.1 | new | SBI framing, cost per query |
| 01 | `RegressionHead`: a diagonal-Gaussian head trained by NLL | 11.2 | exists V `17_amortized_posterior_L63` (R `07_amortized_posterior`) | `AmortizedPosterior`, `amortized_train_step` |

(tutorials-var-vardax-10)=
### Part 10 · Posterior uncertainty (vardax)

The Hessian at the optimum, an ensemble of analyses or a serialised mark likelihood each turn a point estimate into a posterior that downstream models can use.

**Key equations**
- Laplace covariance: $\mat{P}^\star \approx (\mat{H}'^\top \mat{R}^{-1} \mat{H}' + \mat{B}^{-1})^{-1}$, returned as a lazy CG-backed inverse operator
- Gauss–Newton reuse: the incremental Hessian of Part 7 is the posterior precision at the MAP
- Ensemble covariance: $\mat{P}_e = (M - 1)^{-1} \sum_m (\vect{x}^{(m)} - \bar{\vect{x}})(\vect{x}^{(m)} - \bar{\vect{x}})^\top$ over $M$ analyses
- Mark likelihood: a `Posterior` stored as a dict of mean and covariance for a population model

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | `LaplaceCovariance`: the Gauss–Newton Hessian at the MAP | 13.1 | exists V `14_posterior_uncertainty_L63` (part) | lazy inverse, Hessian at the MAP |
| 01 | `GaussNewtonHessian`: reusing the incremental Hessian | 13.2 | exists V `14_posterior_uncertainty_L63` (part) | Hessian from Part 7 as posterior covariance |
| 02 | `EnsembleCovariance`: the sample covariance of M analyses | 13.3 | exists V `14_posterior_uncertainty_L63` (part) | sample covariance of perturbed analyses |
| 03 | `GaussianMarkLikelihood`: a `Posterior` as a dict for downstream models | 13.4 | new | serialisation for population models |

(tutorials-var-vardax-11)=
### Part 11 · Validation gates (vardax)

An amortized head is trusted only after it matches an oracle, its adjoint is calibrated and its ranks are uniform, which is the six-step cycle read as three tests.

**Key equations**
- Agreement with an oracle: a marginal z-score $z_i = (\mu_i^{\mathrm{amort}} - \mu_i^{\mathrm{oracle}}) / \sigma_i^{\mathrm{oracle}}$
- Adjoint probe: a random-vector derivative check of $\partial \vect{x}^\star / \partial \vect{y}$, Hutchinson style
- Simulation-based calibration: the rank of a prior draw among posterior samples is uniform (Talts et al. 2018)

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | The six-step cycle: why amortized heads need calibration gates | 14.1 | new | six-step cycle, oracle |
| 01 | `assert_posterior_agreement` against an oracle | 14.2 | exists V `17_amortized_posterior_L63` (part) | marginal z-score, strong-4DVar oracle |
| 02 | `assert_adjoint_calibrated`: a random-vector probe | 14.3 | exists V `17_amortized_posterior_L63` (part) | JVP probe of ∂x*/∂y |
| 03 | `simulation_based_calibration` and rank histograms | 14.4 | exists V `17_amortized_posterior_L63`, `14_posterior_uncertainty_L63` (part) | rank histograms (Talts 2018) |

(tutorials-var-vardax-12)=
### Part 12 · Cycles (vardax)

A cycle chains analysis windows, forecasting from one analysis to the next window, and a smoother revisits a window after the fact.

**Key equations**
- Cycle: forecast, analysis, next window
- Smoother: a windowed retrospective analysis over past observations
- Observation source: observations loaded per cycle from a stream or catalogue

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | `VarDACycle`: chaining forecast and analysis windows | 15.1 | exists V `16_cycled_assimilation_L63` | forecast then analyse, many windows |
| 01 | `VarSmootherCycle`: windowed retrospective analysis | 15.2 | new | retrospective windows |
| 02 | `obs_source`: loading observations per cycle | 15.3 | exists V `16_cycled_assimilation_L63` (part) | stream or catalogue, xarray and georeader recipes |

(tutorials-var-vardax-13)=
### Part 13 · Training with pipekit-train (vardax)

A training step is a value-and-gradient of the loss followed by an optax update, and the pipekit-train tasks wrap that step for a loop.

**Key equations**
- Training step: $\theta \leftarrow \theta - \eta \nabla_\theta \mathcal{L}(\theta)$ as an optax update, with the gradient from `eqx.filter_value_and_grad`
- Losses: reconstruction, prior and amortized negative log-likelihood, one task each

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | The `train_step` primitive: `filter_value_and_grad` and optax | 16.1 | new | `train_step`, `amortized_train_step` |
| 01 | The `vardax.adapters.pipekit_train` tasks: `ReconTask`, `PriorTask`, `AmortizedNLLTask` | 16.2 | new | one task per loss |

**Note on 01.** The master list's `VardaxReconLoss` is not a shipped name.

(tutorials-var-vardax-14)=
### Part 14 · Performance and debugging (vardax)

Compiling, batching and memory decide what is affordable, and splitting the cost and reading the innovation say whether a window is healthy.

**Key equations**
- Cost split: $J = J_b + J_o$, a prior part and an observation part inspected separately
- Innovation: $\vect{d} = \vect{y} - H(\vect{x}^\star)$, with masked and unmasked statistics
- Tracing: what `eqx.filter_jit` traces and what stays static, with shape-stable batches

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | `eqx.filter_jit`: what is traced and what stays static | 17.1 | new | static fields, shape stability |
| 01 | `eqx.filter_vmap` over batches and over methods | 17.2 | new, on R `src/assimilation/benchmark.py` | batching over problems and methods |
| 02 | Memory profiling of the adjoint variants on long windows | 17.3 | new | `jax.profiler`, long L96 windows |
| 03 | `decomposed_loss`: splitting the prior and observation costs | 18.1 | new | `obs_cost_1d`, `prior_cost`, sanity checks |
| 04 | Residual diagnostics: what a healthy window looks like | 18.2 | new | innovation, masked against unmasked |
| 05 | Common failure modes | 18.3 | new | weak divergence, Gauss–Newton NaN, untagged operators |

(tutorials-var-vardax-15)=
### Part 15 · Extending vardax (vardax)

A new method is an `AnalysisStep` that conforms to the protocol, and a test checks the conformance.

**Key equations**
- Protocol: `AnalysisStep.__call__(forecast, obs, *, obs_op, obs_err_cov) → analysis`
- Conformance: an `isinstance` check against the runtime protocol, plus an adjoint test for any operator

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Writing your own `AnalysisStep` | 19.1 | new | `.as_analysis_step()`, Equinox module template |
| 01 | Protocol-conformance tests | 19.2 | port V `tests/test_pipekit_protocols.py` | isinstance-check pattern |

(tutorials-var-vardax-16)=
### Part 16 · Benchmarks (vardax)

One benchmark runs all seven methods on the Lorenz systems and reads each as an analysis followed by a forecast.

**Key equations**
- Concept: analysis then forecast, scored on the same data for every method

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Lorenz-63 and Lorenz-96 benchmarks across the seven methods | 20.1 | port R `08_benchmark_comparison`, `10_lorenz96_benchmark`, `12_lorenz96_2l_benchmark` | seven methods, L63, L96 one- and two-level |

Already in vardax's docs with no master-list entry (not scoped here, for the owner to place): notebooks `08_classical_4dvar_vs_4dvarnet_L63`, `10_bilevel_opt_L63`, `11_gradient_learning_L63`, `13_neural_closure_L96`, and the library names `DualThreeDVar`, `ReducedBasisFourDVar`, `SpaceTimeFieldVar`, `learned_descent`, `optimal_estimation`, `bayes_cg_marginals`, which have chapters 21–24 or design pages but no tutorial in the master list.

**Links out**

- pipekit-cycle Part 0.00 The cycle protocols: what `ForwardModel`, `ObservationOperator` and `AnalysisStep` are, needed from Part 0 on.
- gaussx Part 0.03 Bayesian updates, sequential and batch: the update that Part 0 and OI specialise.
- gaussx Part 0.04 Conditionals and the Schur complement: the Kalman gain in BLUE (Part 4.00).
- gaussx Part 0.06 Covariance updates and the Joseph form: the posterior covariance of the analysis.
- gaussx Part 1.00 Operators, tags and dispatch: why a diagonal B must be tagged (Part 2.01).
- gaussx Part 1.04 Woodbury: the observation-space solve behind OI and the dual 3DVar.
- gaussx Part 5.00 Solver strategies, and Part 5.01 Preconditioned CG and BBMM: the inner CG of incremental 4DVar (Part 7).
- gaussx Part 8.00 Structured covariances for assimilation (new, below): Matérn and Kronecker B and its square root, for Parts 4.02 and 7.02.
- gaussx Part 0.08 Differentiating through a solve: gradients through the inner solve (Parts 5.02 and 8.03).
- vardax Part 4.03 3D-Var against Kalman [filter 0.7] and Part 5.04 4D-Var against differentiable EnKF [filter 0.8]: the contrast for Parts 4 and 5, with the filterax side on [the filter page](#tutorials-filter).
- pipekit-cycle Part 0.03 The adjoint of a forward model (new, below): VJP against a hand-coded adjoint, for Part 5.02.
- argminax Part 5.00 Adjoint variants of a minimiser (new, below): the background for Part 8.03.
- pipekit-train Part 5.00 Training a vardax model in a `TrainingLoop` (new, below): the loop around Part 13.
- diagnostix (existing docs, unnumbered): rank histograms and calibration scores behind Part 11.03; pyrox Part 14.00 Scoring a GP's predictions covers the same scores.
- geonnax (existing docs, unnumbered): the ConvLSTM and encoder layers under `RecurrentRule` and the AE priors in Part 3.
- gauss_flows (existing docs, unnumbered): the flow primitives the conditional-flow head would need (Part 9, Missing).
- sesmax Part 0.00 and 0.01 (new, below) and plumax Part 0.00 (new, below): the models to assimilate into, for Parts 5 to 7 and Part 16.

(tutorials-var-pipekit-cycle)=
## pipekit-cycle: the cycle protocols (13 notebooks)

pipekit's existing `docs/tutorials/da-cycle.md` runs a forecast-only `Cycle` and an `EnsembleDACycle`; these tutorials sit beside it.
Parts 1 to 3 come from pipekit's own list: assimilation cycles, the other shapes of a cycle, and the seams beyond the three protocols.
Its numbers are those of the merged series on [the map](#library-tutorials).

(tutorials-var-pipekit-cycle-0)=
### Part 0 · Protocols and adjoints (pipekit-cycle)

A cycle is built from three protocols, and the adjoint of a forward model can be a VJP, a hand-coded model or a chosen adjoint spec.

**Key equations**
- Forward model: `step(state, dt) → state`, with a `dt` property and a state signature; rollouts are one step under `lax.scan`
- Observation operator: `__call__(state, mask=...) → obs`, `linearize(x)`
- Analysis step: `__call__(forecast, obs, *, obs_op, obs_err_cov) → analysis`
- Adjoint as a VJP: $\mat{M}'^\top \vect{w} = \mathrm{vjp}(M, \vect{x})(\vect{w})$, against a hand-coded adjoint model
- Adjoint specs: direct, recursive checkpoint, backsolve, implicit, truncated

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | The cycle protocols: `ForwardModel`, `ObservationOperator`, `AnalysisStep` | 0.5 | new | protocol family, conformance examples |
| 01 | What a `ForwardModel` is and how a cycle steps it | 2.1 | new | one step, state signature, scan rollout |
| 02 | Writing a custom `ForwardModel`: 1-D advection–diffusion | 2.6 | new | diffrax integration recipes |
| 03 | What is an adjoint? VJP against a hand-coded adjoint model | 12.1 | new | `TangentLinearModel`, `SupportsAdjoint` |
| 04 | Adjoint specs: direct, recursive-checkpoint, backsolve, implicit, truncated | 12.2 | new | `AdjointSpec` |
| 05 | Composing a cycle in a `pipekit_ops.Sequential` pipeline | 15.4, filter 11.4 | exists (part) K `docs/tutorials/ensemble-da.md`, K `docs/tutorials/da-cycle.md` | `pipekit_ops.Sequential`, cycle as a step |

**Links out**

- vardax Part 5.02 `forward_adjoint` choices: where the adjoint specs are used on a real cost.
- vardax Part 12.00 `VarDACycle`: a cycle built from a variational method.
- integrix (existing docs, unnumbered): `DiffraxForwardModel` and the steppers for Part 0.02.
- filterax Part 3.00 The protocol family and Part 3.01 Plugging in a JAX dynamics model [filter 3.1, filter 3.2]: the ensemble counterpart, on [the filter page](#tutorials-filter).

(tutorials-var-pipekit-cycle-1)=
### Part 1 · Assimilation cycles (pipekit-cycle)

The package is one equation applied once per cycle, the analysis of the forecast given the cycle's observations, and pipekit-cycle owns only the loop: it reads the observations on a clock, hands the forecast to the analysis and returns an advanced copy of the state, so a run can stop and resume.

**Key equations**
- The cycle: $\vect{x}_{t \mid t} = a(f(\vect{x}_{t-1 \mid t-1}), \vect{y}_t; h, \gmat{\Sigma}_\varepsilon)$, with forward model $f$, observation operator $h$ and analysis $a$
- The state-space model behind it: $\vect{x}_t = f(\vect{x}_{t-1}) + \gvect{\eta}_t$ and $\vect{y}_t = h(\vect{x}_t) + \gvect{\varepsilon}_t$, with $\gvect{\varepsilon}_t \sim \mathcal{N}(\vect{0}, \gmat{\Sigma}_\varepsilon)$
- A perturbed-observation analysis (the notebook's own): $\vect{x}^{(e)} \leftarrow \vect{x}^{(e)} + \mat{G}(\vect{y}_t + \gvect{\varepsilon}^{(e)} - h(\vect{x}^{(e)}))$ with $\mat{G} = \gmat{\Sigma}_{xy} \gmat{\Sigma}_y^{-1}$
- A composite observation operator: $h = h_k \circ \ldots \circ h_1$, with tangent linear $\mat{H} = \mat{H}_k \ldots \mat{H}_1$ by the chain rule

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | The cycle as one equation: a `DACycle` around a linear analysis | — | exists (part) Q `quickstart-cycle.md`, T `da-cycle.md` | `DACycle`, `DAState`, `obs_source`, forecast–analysis history |
| 01 | An ensemble cycle, resumed on the state's clock | — | exists (part) Q `quickstart-cycle.md`, T `ensemble-da.md` | `EnsembleDACycle`, `obs_clock="state"`, `obs_err_source`, a run in two calls equal to one |
| 02 | Observation and forward operators, and their tangent linears | — | new | `IdentityObs`, `LinearObs`, `CallableObs`, `CompositeObs`, `CompositeForward` |

**Note on 01.** The analysis is a toy perturbed-observation EnKF written in the notebook and never imports pipekit-cycle, which is the point: it is an `AnalysisStep` because the protocol is structural. The real filters are filterax's.

(tutorials-var-pipekit-cycle-2)=
### Part 2 · Other shapes of a cycle (pipekit-cycle)

Not every assimilation is one analysis per step: a smoother assimilates a window at once, an iterative method repeats a step until it converges, and back-and-forth nudging needs neither an adjoint nor an analysis step, so the part runs each shape on the same toy channel model.

**Key equations**
- Windows: a window of $W$ steps, with `SmootherCycle` handing the window's observations and covariances to one analysis
- Recurrence: $x \leftarrow o(x)$ until a condition operator holds, with the count in an `IterationState`
- Back-and-forth nudging: $\vect{x} \leftarrow \vect{x} + \mat{K}(\vect{y}_t - h(\vect{x}))$ on a forward pass with $\Delta t$ and a backward pass with $-\Delta t$, repeated until successive backward initial states agree
- Ensemble stepping: `EnsembleCycle` runs one `Cycle` on each of $N_{\mathcal{E}}$ member carriers

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Windows, smoothers and ensembles | — | new | `WindowedCycle`, `SmootherCycle`, `WindowState`, `EnsembleCycle` |
| 01 | Iterating to convergence: `Recurrence` | — | new | `Recurrence`, `IterationState`, an early `Stop`; `IterativeProcess` and `StepScheduler` as seams only |
| 02 | Back-and-forth nudging | — | exists (part) Q `quickstart-cycle.md` | `BFNCycle`, the gain as a function of the innovation, a model that takes a negative `dt` |

**Note on 01.** `IterativeProcess` and `StepScheduler` are protocols that no cycle drives yet; the notebook names them as the seam an ensemble Kalman inversion fills and leaves the loop to Missing.

(tutorials-var-pipekit-cycle-3)=
### Part 3 · The seams beyond the three (pipekit-cycle)

Eleven more protocols name the pieces that ensemble and reduced-space methods share, so a library such as filterax or vardax can supply one without importing pipekit; the part writes a toy object for each family and checks it with `isinstance`, as Part 0 does for the three main seams.

**Key equations**
- Error subspace: $\mat{B} \approx \mat{L} \mat{L}^\top$, with a low-rank factor $\mat{L}$ that `propagate` steps with the model
- Latent map: `encode(state)` and `decode(coords)`, with $\vect{x} \approx \mathrm{decode}(\mathrm{encode}(\vect{x}))$; a `ReducedOrderModel` adds `step(coords, dt)` in the latent space
- Reduced basis: `operg(t, X, state)` maps a reduced control to a state increment, and `prior_inv(X)` gives its prior
- Ensemble seams: `ObservationNoise` gives a covariance and samples, and `EnsembleInflator` and `CovarianceLocalizer` are applied by the analysis step itself

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | The ensemble and reduced-space seams | — | new | `ObservationNoise`, `EnsembleInflator`, `CovarianceLocalizer`, `ErrorSubspace`, `ReducedBasis`, `ReducedOrderModel`, `LatentMap` |

**Links out (pipekit-cycle)**
- filterax Part 3 Forecast–analysis loops and Part 11 Integration, on [the filtering page](#tutorials-filter-filterax-3), for the analysis steps that the cycles of Part 1 run.
- filterax Part 6 Localisation and inflation, on [the filtering page](#tutorials-filter-filterax-6), for what the seams of Part 3 do inside a real filter.
- vardax Part 12 `VarDACycle`, on [the variational page](#tutorials-var-vardax-12), for a cycle built from a variational method, the counterpart of `SmootherCycle`.
- integrix Part 0 Scans and checkpoints, on [the variational page](#tutorials-var-integrix-14), for the execution of the adjoint specs of Part 0.
- pipekit-train Part 1.01 (below), for a trained emulator dropped into a cycle as a `NeuralForward`.
- pipekit-jax Part 1 (below), for the same cycle under `jax.jit` as one `jax.lax.scan`.

(tutorials-var-argminax)=
## argminax: differentiating through a minimiser (2 notebooks)

argminax has one docs notebook (`blr_walkthrough`); these two are Part 5 of [its series](#tutorials-optim), and Part 8 (Gaussian posteriors at and around a minimum) is on [the Bayesian-NN page](#tutorials-bnn).

(tutorials-var-argminax-5)=
### Part 5 · Adjoint variants (argminax)

Differentiating through a minimiser can use the implicit function theorem or a checkpointed unroll, and a one-step adjoint is the template for writing another.

**Key equations**
- Implicit adjoint: $\frac{\partial \vect{x}^\star}{\partial \vect{y}} = -(\nabla^2_{\vect{x}\vect{x}} J)^{-1} \nabla^2_{\vect{x}\vect{y}} J$ at a stationary point
- Recursive checkpoint: differentiate the unrolled solver steps, trading recomputation for memory
- One-step adjoint: differentiate only the last solver step, as in the `OneStep` template

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | `ImplicitAdjoint` and `RecursiveCheckpointAdjoint` for the inner solver | 12.3 | new | `safe_implicit_adjoint`, `to_optimistix_adjoint`, `hypergradient` |
| 01 | Writing your own adjoint: `OneStep` as the template | 12.4 | new | `OneStep`, `KStep`, vardax's `OneStepAdjoint` is a deprecated alias of the first |

**Links out**

- gaussx Part 0.08 Differentiating through a solve: the implicit-function step for linear solves.
- vardax Part 8.03 `solver_adjoint` dispatch: the use of these adjoints on a learned solver.
- pipekit-cycle Part 0.04 Adjoint specs: the sibling choice for the forward model rather than the solver.

(tutorials-var-integrix)=
## integrix: steppers and scans (1 notebook)

integrix has one docs notebook (`theory_convergence`); this tutorial is Part 14 of [its series](#tutorials-integ).

(tutorials-var-integrix-14)=
### Part 14 · Scans and checkpoints (integrix)

An unrolled loop, a `lax.scan` and a checkpointed scan trade compile time, memory and recomputation, and the choice sets the cost of a variational rollout.

**Key equations**
- Rollout: $\vect{x}_{t+1} = M(\vect{x}_t)$ unrolled, scanned or checkpointed
- Memory trade: a checkpointed scan stores a few states and recomputes the rest on the backward pass

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Unrolled loops against `lax.scan`, and checkpointed scans | 17.4 | new | `integrix.adjoint.checkpointed_scan`, `scan_for`, `truncated_scan`, vardax's rollout already uses `checkpointed_scan` |

**Links out**

- vardax Part 8.00 Unrolled-iteration maths: the `n_solver_steps` choice this tutorial serves.
- pipekit-cycle Part 0.04 Adjoint specs: the same memory trade-off at the cycle level.

(tutorials-var-gaussx)=
## gaussx: covariances for assimilation (1 notebook)

(tutorials-var-gaussx-8)=
### Part 8 · Covariances for assimilation (gaussx-linalg)

A background covariance with structure, Matérn through a sparse SPDE precision or Kronecker in space and time, comes with a square root that preconditions the variational problem.

Parts 0 to 6 are on [the GP page](#tutorials-gp) and Part 7 on [the Bayesian-NN page](#tutorials-bnn).

**Key equations**
- Matérn-ν covariance with length-scale ℓ: $k_\nu(r) = \sigma^2 \frac{2^{1-\nu}}{\Gamma(\nu)} (\sqrt{2\nu} r / \ell)^\nu K_\nu(\sqrt{2\nu} r / \ell)$, taken through the SPDE precision on a grid
- Kronecker structure for space and time: $\mat{B} = \mat{B}_s \otimes \mat{B}_t$
- Half operator for the control-variable transform: $\mat{B}^{1/2}$ with $\mat{B} = \mat{B}^{1/2} \mat{B}^{\top/2}$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Structured B: Matérn through the SPDE precision, Kronecker space × time, and B^(½) | 3.2 | new | `spde_precision_grid`, `KroneckerSumSqrt`, `sqrt` |

**Note on 00.** The master list names an unspecified G notebook, and `kronecker_eigen` is the nearest, unverified.

**Links out**

- gaussx Part 1.03 Kronecker eigendecompositions, and Part 3.00 Toeplitz: the factors under the structured B.
- pyrox Part 5.01 SPDE Matérn on a mesh, as a GMRF: the same precision used as a GP prior.
- kernellib Part 2.00 Kernel operators: the dense and implicit covariance the SPDE form replaces.
- vardax Part 4.02 OI with a Matérn B, and Part 7.02 the control-variable transform: the users of this part.

(tutorials-var-sesmax)=
## sesmax: models to assimilate into (17 notebooks)

sesmax-core provides `sesmax_core.da.VardaxForwardModel` and `WindowOperator`; sesmax-ocean the shallow-water and QG models.
The master list calls them `somax`.
Parts 13 to 16 and 19 come from sesmax's own list and teach estimation with its problem objects (a control, its prior and its observations), Part 17 is this list's, and the simulation parts (0 to 12 and 18) are on [the PDE page](#tutorials-pde).

Every estimate in sesmax minimises one cost over a window, with $\vect{z}$ the control (an initial state, a parameter or a forcing) and $\vect{x}_t(\vect{z})$ the model state it produces at time $t$:

$$
\mathcal{J}(\vect{z}) = \frac{1}{2} \Vert \vect{z} - \gvect{\mu}_z \Vert^2_{\gmat{\Sigma}_z^{-1}} + \frac{1}{2} \sum_{t \le T} \Vert \vect{y}_t - h_t(\vect{x}_t(\vect{z})) \Vert^2_{\gmat{\Sigma}_\varepsilon^{-1}}
$$ (eq-var-sesmax-window-cost)

where $\gvect{\mu}_z$ and $\gmat{\Sigma}_z$ are the prior mean and covariance of the control, $h_t$ the observation operators and $\gmat{\Sigma}_\varepsilon \in \mathbb{R}^{D_y \times D_y}$ the observation error covariance.

(tutorials-var-sesmax-13)=
### Part 13 · A problem: one control, its prior and its observations (sesmax-experiment, sesmax-param, sesmax-ocean)

Estimation of a state, a parameter or a forcing is one cost, [](#eq-var-sesmax-window-cost), over different unknowns, so the part builds the object that says what is known, what is unknown and how well: a window, the unknowns with their priors, read from the leaves that carry them, and observations at grid steps or at scattered places and times.

**Key equations**
- The whitened control: $\vect{z} = \gvect{\mu}_z + \gmat{\Sigma}_z^{1/2} \vect{w}$, so the prior term of $\mathcal{J}$ is $\frac{1}{2} \Vert \vect{w} \Vert^2$
- A prior on a leaf: $\mathcal{N}(\mu, \sigma^2)$, a log-normal $\log z \sim \mathcal{N}(\log m, \sigma^2)$ for a positive leaf, or $\mathcal{N}(\gvect{\mu}, \mat{L} \mat{L}^\top)$ with a scale operator $\mat{L}$
- A masked prior: one control per active cell of a field, zero on the others
- The observation operator: $h = m \circ L \circ o$, an observable $o$ of the state, a read-out $L$ at the observed places and times, and a mask $m$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | The cost of a window, and its whitened control | — | new, from D `sesmax_experiment` (One control, Whitening, Simulate), on `Problem`, `Window`, `Observations`, `Gaussian`, `simulate` | unknowns by path, `"state"` and `"params.F"`, the trajectory at the prior mean |
| 01 | Priors on the leaves of a model | — | exists (part) Q `sesmax-param`, on `with_prior`, `WithPrior`, `lognormal`, `priors`, `path_name`, `MaskedGaussian`, `OperatorGaussian`, `ocean_priors` | a leaf with a prior is estimated, one without is fixed; the defaults a problem reads |
| 02 | Observations at places and times | — | new, from D `sesmax_experiment` (Read a field along a track), on `PointObservations`, `observation_operator`, `Observable`, `ocean_observables` | sea-surface height where an altimeter saw it, a read-out and its adjoint, NaN on land |

**Note on 01.** `sesmax_param.priors` returns the prior of every leaf that carries one, by path, and `sesmax_experiment.priors` collects those of all the packages below for a model and a background; the notebook shows both and how an entry of `unknowns` replaces a default.

**Links out.**
- gaussx Part 8 Covariances for assimilation, on [the variational page](#tutorials-var-gaussx-8), for the operators an `OperatorGaussian` takes.
- functax Part 4 Interpolation plans: a read-out and its adjoint, on [the functax page](#tutorials-disc-functax-4), for the $L$ of $h$.
- vardax Part 1 Observation operators, on [the variational page](#tutorials-var-vardax-1), for observation operators as a library of their own.

(tutorials-var-sesmax-14)=
### Part 14 · Estimating a state (sesmax-core, sesmax-experiment)

The same model goes to a variational method and to an ensemble filter through two small adapters that flatten its state; the part runs both on one Lorenz-96 window, takes each further, then hands the same problem to one verb with four methods, and finally estimates a state in a few modes.

**Key equations**
- Strong-constraint 4D-Var: $\hat{\vect{x}}_0 = \mathrm{argmin}_{\vect{x}_0} \mathcal{J}(\vect{x}_0)$, with $\vect{x}_t = \mathcal{M}(\vect{x}_{t-1})$ on flat vectors
- An ensemble around a background: $\vect{x}_0^{(e)} = \gvect{\mu}_x + \sigma_x \gvect{\xi}^{(e)}$ for $e = 1, \ldots, N_E$
- The ETKF analysis: each member moved towards $\vect{y}_t$ in the space of the ensemble, one analysis per step
- A state in a basis: $\vect{x}_0 = \gvect{\mu}_x + \gmat{\Phi} \gvect{\omega}$ with $D_\omega \ll D_x$, and the prior term $\frac{1}{2} \gvect{\omega}^\top \gmat{\Sigma}_\omega^{-1} \gvect{\omega}$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | One window, two methods | — | exists Q root `README.md` | `VardaxForwardModel`, `FilteraxDynamics`, `make_ensemble`, `state_to_vector`, RMSE 1.99, 0.17 and 0.23 |
| 01 | Strong-constraint 4D-Var with a structured background | — | exists (part) N `data_assimilation_4dvar` | the adapter, a background covariance from gaussx-linalg, how reliable the analysis is |
| 02 | The ETKF through the same model | — | exists N `data_assimilation_etkf` | `FilteraxDynamics`, `make_ensemble`, a filter that never sees the model's equations |
| 03 | One verb, four methods | — | new, from D `sesmax_experiment` (The methods, Compare methods on the same problem), on `estimate`, `Minimise`, `LeastSquares`, `Variational`, `Ensemble`, `Result` | one problem, optimistix, vardax and filterax behind it, a result with its record |
| 04 | A state in a few modes | — | new, from D `sesmax_experiment` (Estimate a state in a few modes), on `ControlMap`, `Ensemble`, `TransformedModel` | 20 modes of a long run, a latent ETKF on a Galerkin projection |

**Note on 00.** The README prints `[1.99 0.17 0.23]`, the RMSE at the end of the window of the background, 4D-Var and the ETKF, with half of the variables never seen; the notebook reproduces it.

**Note on 01.** Section 7 of N `data_assimilation_4dvar` (a forcing that changes in time) is Part 15.00.

**Note on 04.** `Ensemble` runs `filterax.LatentETKF` on a problem whose one unknown is the state in a `ControlMap`, with the model in the latent coordinates as a `TransformedModel` (its docstring).

**Links out.**
- vardax Part 5 Strong-constraint 4DVar, on [the variational page](#tutorials-var-vardax-5), for 4D-Var as a method.
- filterax Part 2 Sequential filters, on [the filtering page](#tutorials-filter-filterax-2), for the ETKF.
- vardax Part 3 Autoencoder priors and latent assimilation, on [the variational page](#tutorials-var-vardax-3), for latent and reduced controls, of which `vardax.LinearParameterization` is the one a `ControlMap` takes.
- argminax Part 1 Where is the minimum: solvers, on [the argminax page](#tutorials-optim-argminax-1), for minimisers of a cost such as 𝒥 (`Minimise` itself takes an optimistix minimiser, its docstring).
- vardax Part 9 Amortized posterior, on [the variational page](#tutorials-var-vardax-9), for step 5 of the six-step cycle, trained on these simulations and scored against these estimates.

(tutorials-var-sesmax-15)=
### Part 15 · Estimating forcing and model error (sesmax-param, sesmax-core, sesmax-ocean)

A cheap model is wrong, so its error is part of the problem: an unknown forcing is written as a few coefficients times fixed patterns in space and time, each with a prior, and inverted with the window, and a model error is the same form in tendency units, constant (a bias) or correlated in time.

**Key equations**
- A forcing in a basis: $u(\vect{s}, t) = \sum_a w_a b_a(t) \phi_a(\vect{s})$, with $w_a \sim \mathcal{N}(0, \sigma_a^2)$
- A prior per mode from a spectrum: $\sigma_a^2 = S(\sqrt{\lambda_a})$, with $S$ a Matérn spectral density and $\lambda_a$ the eigenvalues of the box Laplacian
- A divergence-free vector forcing: $\nabla \cdot \vect{g} = 0$ by construction of each atom
- Model error: $\gvect{\eta}(\vect{s}, t) = \sum_c \sum_d \chi_c(t) A_{cd} \phi_d(\vect{s})$, in tendency units
- Handed to vardax: $\chi_{kc} = \int \chi_c(t) \mathrm{d}t$ over step $k$, so $\mat{A}$ keeps its tendency units

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Which sources raised the sea surface? A forcing in a basis | — | exists Q `sesmax-core`, N `data_assimilation_4dvar` (part) | `BasisForcing`, `SpatialBasis`, `HatInTime`, `WindowOperator`, `control_filter` |
| 01 | Spatial bases, and the ocean presets built from them | — | new, on `spatial_from_fourier`, `spatial_from_rbf`, `spatial_from_gabor`, `spatial_from_eof`, `spatial_from_wavelet`, `spatial_from_graph_laplacian`, `spatial_from_spherical_rbf`, `matern_spectral_density` | `ssh_geostrophic`, `sst_frontal`, `sss_coastal`, a prior per mode |
| 02 | Gates in time, and vector forcing | — | new, on `TemporalBasis`, `ConstantInTime`, `FourierInTime`, `GaussianWindowsInTime`, `PiecewiseConstantInTime`, `tile_in_time`, `VectorBasisForcing`, `VectorSpatialBasis`, `spatial_from_divfree` | `geostrophic_currents`, `TransformedForcing` for a log-space forcing |
| 03 | Model error: a bias, a coloured error and weak-constraint 4D-Var | — | new, from D `sesmax_param` (Estimate a model bias), on `ModelError`, `bias`, `coloured`, `to_vardax`, `Variational` | the same slot as a forcing, AR(1) in time, `vardax.WeakFourDVar` |

**Note on 00.** The quickstart of the sesmax-core README inverts four Gaussian sources of a linear shallow-water model from 4 × 4 observed cells over 36 steps; the notebook runs it and then section 7 of N `data_assimilation_4dvar`, a forcing that changes in time.

**Note on 03.** `Variational` returns the model errors of `WeakFourDVar` as `Result.estimate["model_error"]` and needs `model_err_cov_op` in its settings (its docstring).

**Links out.**
- functax Part 1 Fixed bases: fit the coefficients, on [the functax page](#tutorials-nf-functax-1), and Part 2 Parametrised bases, on [the functax page](#tutorials-nf-functax-2), for the radial, Gabor and Laplacian bases behind the builders.
- vardax Part 6 Weak-constraint 4DVar, on [the variational page](#tutorials-var-vardax-6), for the method that takes `to_vardax`'s model error.
- filterax Part 5 Ensemble Kalman processes, on [the filtering page](#tutorials-filter-filterax-5), for the ensemble route to the same coefficients through `Ensemble`.

(tutorials-var-sesmax-16)=
### Part 16 · Is the estimate any good? (sesmax-experiment)

An estimate is judged twice: against a truth it was made from, in a twin experiment, and against its own statistics while it is computed, since a cost at its minimum should be about half the number of observations and the innovations should have the size the error model predicts.

**Key equations**
- A twin: $\vect{y} = h(\vect{x}(\vect{z}_{\mathrm{true}})) + \gvect{\varepsilon}$, then $\hat{\vect{z}}$, and its error $\Vert \hat{\vect{z}} - \vect{z}_{\mathrm{true}} \Vert$
- The expected cost at the minimum: $\mathbb{E}[\mathcal{J}(\hat{\vect{z}})] \approx N_y / 2$ for $N_y$ observations
- The innovation statistic: $\chi^2 = \bar{\vect{r}}^\top \hat{\gmat{\Sigma}}_y^{-1} \bar{\vect{r}}$, whose normalised value averages to 1 when the error model is right

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | A twin: a state and a parameter against a known truth | — | exists Q `sesmax-experiment` | `twin`, `TwinResult`, `Problem` with `"state"` and `"params.F"`, truth at F = 8 assimilated with F = 7 |
| 01 | Watching a fit, an iteration at a time | — | new, from D `sesmax_experiment_run` (A fit, an iteration at a time), on `CostMonitor`, `InnovationMonitor`, `ExpectedCostMonitor`, `Iterate`, `FitCheckpointing` | the cost and gradient norm per iteration, a fit that resumes, `misfit` on held-out observations |

**Links out.**
- filterax Part 7 Diagnostics of a filter, on [the filtering page](#tutorials-filter-filterax-7), for the innovation statistics of a filter.
- vardax Part 11 Validation gates, on [the variational page](#tutorials-var-vardax-11), for the gates of a variational method.
- diagnostix Part 0 Probabilistic skill scores, on [the filtering page](#tutorials-filter-diagnostix-0), for scoring an ensemble estimate.

(tutorials-var-sesmax-17)=
### Part 17 · Assimilation into ocean models (sesmax-core, sesmax-ocean)

Shallow-water and quasi-geostrophic models are the classic oceanographic testbeds, and each becomes a `ForwardModel` that a variational method can drive.

**Key equations**
- Shallow water: $\partial_t h + \nabla \cdot (h \vect{v}) = 0$, $\partial_t \vect{v} + \vect{v} \cdot \nabla \vect{v} + g \nabla h = -f \hat{\vect{k}} \times \vect{v} + \nu \Delta \vect{v}$
- Arakawa C-grid discretisation through finitevolX
- QG potential vorticity: $q = \nabla^2 \psi + \beta y - F \psi$
- Layered QG for ocean or atmosphere

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Shallow water on the sphere as a `ForwardModel`, with strong 4DVar | 2.3 | new | `SphericalSWM`, pairs with Part 5 of vardax |
| 01 | Quasi-geostrophic flow as a `ForwardModel`, with incremental 4DVar | 2.4 | new | `BarotropicQG`, `BaroclinicQG`, `SphericalQG` |

**Links out**

- vardax Part 5.01 `StrongFourDVar` end to end, and Part 7.01 `IncrementalFourDVar`: the methods used.
- pipekit-cycle Part 0.02 Writing a custom `ForwardModel`: the protocol the adapter fills.

(tutorials-var-sesmax-19)=
### Part 19 · Learning the cost: prior scales by bilevel (sesmax-experiment)

The scales of [](#eq-var-sesmax-window-cost) (a prior standard deviation, an error variance) are themselves unknown, and they can be learnt through the estimate they produce: the inner problem estimates the state, the outer one scores it on held-out observations, and the gradient passes through the inner minimum by the implicit function theorem.

**Key equations**
- The bilevel problem: $\hat{\gvect{\nu}} = \mathrm{argmin}_{\gvect{\nu}} \mathcal{L}(\hat{\vect{z}}(\gvect{\nu}))$ with $\hat{\vect{z}}(\gvect{\nu}) = \mathrm{argmin}_{\vect{z}} \mathcal{J}(\vect{z}; \gvect{\nu})$
- The implicit gradient: $\frac{\mathrm{d}\mathcal{L}}{\mathrm{d}\gvect{\nu}} = \partial_{\gvect{\nu}} \mathcal{L} - (\partial^2_{\vect{z} \gvect{\nu}} \mathcal{J})^\top (\partial^2_{\vect{z} \vect{z}} \mathcal{J})^{-1} \partial_{\vect{z}} \mathcal{L}$, one linear solve with the inner Hessian per outer step

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | A prior scale learnt from held-out observations | — | new, from D `sesmax_experiment` (Learn a prior scale), on `bilevel`, `with_prior_std`, `misfit`, `BilevelResult` | a σ of one unknown replaced, Hessian-vector products, `diffrax.DirectAdjoint` in the window |

**Note on 00.** `bilevel` needs forward mode through the window, so the problem takes `adjoint=diffrax.DirectAdjoint()`, and argminax raises a `ValidationError` before any solve with the default adjoint (its docstring); the notebook shows both.

**Links out.**
- argminax Part 4 How does it move: the implicit adjoint, on [the argminax page](#tutorials-optim-argminax-4), for `hypergradient`, which `bilevel` calls.

(tutorials-var-plumax)=
## plumax: a plume model to assimilate into (1 notebook)

`plumax.solve_coupled` already runs a MAP and Laplace solve on vardax.

(tutorials-var-plumax-0)=
### Part 0 · Assimilation into plume models (plumax.gauss_puff)

A Gaussian puff is the time-resolved form of a Gaussian plume, and a sum of puffs is a forward model for a methane release.

**Key equations**
- Gaussian plume: $C(x, y, z) = \frac{Q}{2\pi u \sigma_y \sigma_z} \exp(\dots)$
- Gaussian puff: superposed instantaneous releases, which makes the plume time-resolved

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | A Gaussian-puff dispersion model as a `ForwardModel` | 2.5 | new | `plumax.gauss_puff`, plumax has no `ForwardModel` adapter in the index, so `pipekit_cycle.CallableForward` is the likely route, unverified |

**Links out**

- vardax Part 1.02 `AveragingKernel`: the retrieval operator on the observation side.
- vardax Part 9.01 `RegressionHead`: the amortized head the master list pairs with this model.
- pipekit-cycle Part 0.02 Writing a custom `ForwardModel`.

(tutorials-var-pipekit-train)=
## pipekit-train: training a variational model (2 notebooks)

pipekit's `docs/notebooks/pipekit_train_quickstart` and `pipekit_train_cycle_handoff` exist; these two sit beside them, as Part 5 of the pipekit-train series on [the pipekit page](#tutorials-data).

(tutorials-var-pipekit-train-5)=
### Part 5 · Variational models in a TrainingLoop (pipekit-train)

The vardax training tasks run under a `TrainingLoop` that adds checkpoints and early stopping, and a sweep varies the solver depth and width.

**Key equations**
- Loop: train step, validation, checkpoint, early stopping on a monitored metric
- Sweep: a grid over $(n_{\mathrm{steps}}, d_{\mathrm{hidden}})$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | `TrainingLoop` end to end for FourDVarNet: checkpoints and early stopping | 16.3 | new, on `vardax.adapters.pipekit_train` | checkpoints, early stopping |
| 01 | `HyperSweep` over solver steps and hidden width | 16.4 | new | grid sweep, that the vardax tasks run under `HyperSweep` is unverified |

**Links out**

- vardax Part 13.01 The pipekit-train tasks: the task that a loop runs.
- vardax Part 8.02 Training a FourDVarNet: the loss and data the loop wraps.
- pipekit-train existing notebook `pipekit_train_cycle_handoff`: the cycle side of the same hand-off.

(tutorials-var-elsewhere)=
## Owned elsewhere

- **gaussx (GP list)**: the Bayesian update in prior, likelihood and posterior form [0.1] is gaussx Part 0.03 (filter 0.2 duplicates it).
- **gaussx (GP list)**: the Gaussian–Gaussian closure in covariance and information form [0.2] is gaussx Part 0.02 Parameterisations (filter 0.9 duplicates it).
- **gaussx (GP list) and filterax**: the Kalman update derived from scratch [0.3] is gaussx Part 4.00 Kalman filter and RTS smoother, with [filter 0.3]. vardax keeps its own derivation of BLUE for OI (5.1).
- **research notebook**: SSH satellite interpolation with `FourDVarNet2D` [20.2], methane single-overpass retrieval [20.3] (the model side is plumax's `solve_coupled`), and multi-instrument fusion of TROPOMI, EMIT and GHGSat [20.4]. They are applied case studies.

(tutorials-var-missing)=
## Missing

Missing in vardax (reported, not written):
- `ConditionalFlowHead` [11.3]: a stub that raises `NotImplementedError` until `gauss_flows` is a dependency.
- `ScoreDiffusionHead` [11.4]: a stub that raises until a diffrax reverse-SDE pipeline lands.
- A plugin or entry-point mechanism for third-party methods [19.3]: nothing in `src/` or `pyproject.toml` defines one, so the tutorial has nothing to teach.
- A two-level Lorenz-96 class: the master list's 2.2 covers it, but vardax has only `Lorenz63` and `Lorenz96`; the two-level right-hand side is written by hand in V notebook `13_neural_closure_L96`. The tutorial 2.2 itself is scoped above.
