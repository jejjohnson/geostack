---
title: "Scientific machine learning"
subtitle: "GeoStack · lens 4 of 5 · 1 December 2026"
short_title: "4 · Scientific ML"
description: "A curriculum in five parts on the arc of James-A. Goulet's Probabilistic Machine Learning for Civil Engineers: representation, the model, the problem, physics in the loop, and evaluation and decisions. Part II is what you believe before any data: how the uncertainty is held and which family holds it. Part III is what you compute once data arrive: the target (after Osvaldo Simeone's split between e"
label: "lens-scientific-ml"
date: "2026-12-01"
---

+++ {"part": "abstract"}

A curriculum in five parts on the arc of James-A. Goulet's *Probabilistic Machine Learning for Civil Engineers*: representation, the model, the problem, physics in the loop, and evaluation and decisions. Part II is what you believe before any data: how the uncertainty is held and which family holds it. Part III is what you compute once data arrive: the target (after Osvaldo Simeone's split between estimation and learning, plus bilevel, plus the computation itself, after Hennig, Osborne and Kersting's *Probabilistic Numerics*) and the method, from exact to approximate to amortized. Where the [numerical-methods lens](#lens-numerical-methods) puts uncertainty on the computation, this one puts it on the world. The pipeline view, from data to evaluation, lives on the [applications page](#app-application-stack).

+++

<div class="gs-legend" aria-label="Shelves">
<div><span class="gs-chip gs-describe"></span><span class="gs-k gs-describe">describe</span><span class="gs-who">mathax</span></div>
<div><span class="gs-chip gs-fit"></span><span class="gs-k gs-fit">fit</span><span class="gs-who">inferax, pyrox</span></div>
<div><span class="gs-chip gs-physics"></span><span class="gs-k gs-physics">physics</span><span class="gs-who">GeoNumerics</span></div>
<div><span class="gs-chip gs-data"></span><span class="gs-k gs-data">data</span><span class="gs-who">GeoStack (geotoolz)</span></div>
<div><span class="gs-chip gs-assemble"></span><span class="gs-k gs-assemble">assemble</span><span class="gs-who">GeoModels</span></div>
<div><span class="gs-chip gs-orch"></span><span class="gs-k gs-orch">orchestrate</span><span class="gs-who">pipekit</span></div>
<div><span class="gs-chip gs-chip-dash"></span><span class="gs-who">dashed, numbered: off the shelf the lens expects, or no library yet</span></div>
<div><span class="gs-badge gs-badge-d">D</span><span class="gs-who">handed to the data-engineering lens</span></div>
<div><span class="gs-badge gs-badge-p">P</span><span class="gs-who">has a probabilistic-numerics counterpart</span></div>
</div>

:::{figure} ../images/lenses/scientific_ml/fig02.png
:label: fig-lens-scientific-ml-2
:alt: Part II is the model, which could be sampled before any data; Part III is the problem: a target, and a method that is exact, approximate or amortized. Decisions, probabilistic solvers and two rungs of the ladder have no library.
:width: 100%

Part II is the model, which could be sampled before any data; Part III is the problem: a target, and a method that is exact, approximate or amortized. Decisions, probabilistic solvers and two rungs of the ladder have no library.
:::

| Step | Libraries | Shelf |
|---|---|---|
| I · REPRESENTATION |  |  |
| Bases | `functax`: Chebyshev, B-spline and Fourier bases, spherical harmonics and wavelets; projection by least squares, Galerkin or a variational fita fixed basis, linear in its coefficients: $f(\mathbf{x}) = \sum_{d=1}^{D_z} z_d \phi_d(\mathbf{x})$ | describe |
| Kernels | `kernellib` kernels, random Fourier and Nyström features; `KernelPCA` learns a basis from the dataa basis anchored at the data: $f(\mathbf{x}) = \sum_{n=1}^{N} \alpha_n k(\mathbf{x}, \mathbf{x}_n)$ | describe ① |
| Networks | `geonnax` layers, positional encoders, neural operatorsa learned basis, nonlinear in its parameters: $f(\mathbf{x}) = g_\text{net}(\mathbf{x}; \boldsymbol{\theta})$ | describe |
| II · THE MODEL: WHAT YOU BELIEVE |  |  |
| A · How uncertainty is held: one Gaussian, four forms |  |  |
| Moment | `gaussx` operators and `conditional`; `kernellib` kernelsa mean and a dense covariance: $\boldsymbol{\Sigma}_x = \mathbf{K}_{XX} \in \mathbb{R}^{N \times N}$, O(N³) to condition | describe |
| Precision | `gaussx` `spde_precision`, `matern_spde_params`; `pyrox-gauss` `GMRFDistribution`; `pyrox-lgm`a sparse inverse covariance from a local operator: $(\ell^{-2} - \nabla^2)^{\alpha/2} x(\mathbf{s}) = w(\mathbf{s})$ | describe |
| Spectral | `kernellib` `RandomFourierFeatures`, `LaplaceEigenfunctionFeatures` (HSGP), `SphericalHarmonicFeatures`, `NystromFeatures`; `pyrox-nn` `HSGPFeatures`weights in a basis drawn from the spectral density: $\boldsymbol{\Sigma}_x \approx \boldsymbol{\Phi} \boldsymbol{\Phi}^\top$, O(N D_z²) | describe |
| State space | `gaussx` `MaternSDE`, `sde_autocovariance`, `kalman_filter`, `parallel_kalman_filter`; `pyrox-ssm` `MarkovGPPrior`a Markov recursion from a linear SDE: $\mathrm{d}\mathbf{x}(t) = \mathbf{F}_\text{c} \mathbf{x}(t) \mathrm{d}t + \mathbf{L}_\text{c} \mathrm{d}\mathbf{b}(t)$, O(T) in time | describe |
| A · Beyond the Gaussian |  |  |
| Samples | `gaussx` `ensemble_covariance`, `ensemble_kalman_gain`; `pipekit-cycle` `EnKF`; `kernellib` `KernelDensity` smooths samples into a densityan ensemble $\{\mathbf{x}^{(e)}\}_{e \in \mathcal{E}}$: any nonlinearity, rank at most $N_\mathcal{E} - 1$ | describe |
| Transport | `gauss_flows` `fit_gaussianization_flow`, `FlowGuide`a map that pushes a simple distribution onto the one wanted: $\mathbf{x} = T(\mathbf{z}; \boldsymbol{\theta}), \ \mathbf{z} \sim \mathcal{N}(\mathbf{0}, \mathbf{I})$ | fit |
| Implicit | `plumax`, `sesmax`, `radtrax` as simulatorsonly a simulator: draws of y given θ, and no density to evaluate | assemble |
| B · What is modelled |  |  |
| Families | `pyrox-gp` GPs, `pyrox-lgm` latent Gaussian models, `pyrox-ssm` state-space models, `pyrox-nn` Bayesian networks, `pyrox-xtreme` extremes, on NumPyro; `pyrox-gauss` distributions on `gaussx`a family is a model and A is how it is held: a Matérn GP is one family in all four Gaussian forms | fit ② |
| III · THE PROBLEM: WHAT YOU COMPUTE FROM DATA |  |  |
| Target: what is unknown |  |  |
| Estimation | x per instance, the model fixed: $p(\mathbf{x} \mid \mathbf{y}; \boldsymbol{\theta})$, or its mode $\hat{\mathbf{x}} = \mathrm{argmin}_{\mathbf{x}} \mathcal{J}(\mathbf{x}; \boldsymbol{\theta})$. `vardax`, `filterax`, `argminax`, `plumax` per-plume inversionsocean: the state, by 4D-Var · sources: Q for one plume | fit |
| Learning | θ once, over a dataset: $p(\boldsymbol{\theta} \mid \mathcal{D})$, or $\hat{\boldsymbol{\theta}} = \mathrm{argmin}_{\boldsymbol{\theta}} \mathcal{L}(\boldsymbol{\theta}; \mathcal{D})$. `pipekit-train` with `geonnax`, `pyrox` models, `gauss_flows`ocean: an emulator · sources: a detector | fit |
| Bilevel | θ through the estimates: $\boldsymbol{\theta}^\star = \mathrm{argmin}_{\boldsymbol{\theta}} \mathcal{L}(\boldsymbol{\theta}; \mathbf{x}^\star(\boldsymbol{\theta}))$. `argminax.adjoint`, `pipekit-cycle` `ImplicitAdjoint`, `diffrax` adjoints, `vardax` `FourDVarNet`ocean: the background covariance or model error, through the DA cycle · sources: dispersion parameters shared across plumes | fit |
| The computation | the result of a numerical method, inferred from the evaluations it made: a solve from matrix–vector products, an integral from function values, a derivative from nearby values, an ODE trajectory from vector-field evaluations. No probabilistic solver yetthe probabilistic-numerics counterparts marked P on the numerical-methods page | gap ⑥ |
| Method: how, under any target |  |  |
| Exact | the posterior in closed form: Gaussian conditioning, the Kalman filter, one linear solve | fit |
| Approximate | a cheaper stand-in for the posterior, per instance: a point and its curvature (MAP, Laplace, INLA), a projection (moment matching: EKF, UKF, EP, the EnKF), the best member of a family (variational), or draws (MCMC, SMC, ABC) | fit |
| Amortized | one of those families, learned once over simulations and run in one pass per instance: $q(\mathbf{x} \mid \mathbf{y}; \boldsymbol{\nu}) \approx p(\mathbf{x} \mid \mathbf{y}; \boldsymbol{\theta})$. `vardax` `AmortizedPosterior`, `FourDVarNet`, `pipekit-train`the six-step cycle's step 5: ocean: learned DA · sources: a network from image to Q | fit ④ |
| IV · PHYSICS IN THE LOOP |  |  |
| Differentiable operators | `gridax`, `spectraldiffx`, `radiomax` | physics |
| Hybrid models | `plumax`, `radtrax`, `sesmax` (`sesmax_core.train`) | assemble |
| V · EVALUATE, DECIDE |  |  |
| Scorers, skill scores | `pipekit-evaluate` (the framework), `diagnostix` (the scores); `kernellib` `mmd_squared`, `hsic`, `cka` between distributionsMMD compares an emulator's outputs with the simulator's, or a synthetic world with the real one | orchestrate ③ |
| Decisions | no home: expected utility, value of information, where to observe next, sequential decisionsbelow, after Goulet | gap ⑤ |

(lens-scientific-ml-sciml)=
### Targets against methods

Every target can be solved on every rung: exact, approximate, amortized. A cell names what exists at the pinned commits; an approximate or amortized cell names its family. Amortized is not a new family: it learns one of the approximate families once, so that each instance costs one pass. It is the six-step cycle's step 5.

| Target | Exact | Approximate | Amortized |
|---|---|---|---|
| Estimation | today `gaussx` `conditional`, `kalman_filter`, `rts_smoother`; `vardax` `OptimalInterpolation` | **MAP, Laplace** today `argminax` `laplace_mode`; `vardax` 3D- and 4D-Var with `LaplaceCovariance` **Moment matching** today `gaussx` `nonlinear_kalman_filter`, `UnscentedIntegrator`, `sigma_point_kalman_update`; `ensemble_kalman_gain`, `EnKF`; `pyrox-ssm` `ExpectationPropagationMarkov` **Variational** pieces `gaussx` ELBO terms, NumPyro SVI; no per-instance example **Sampling** today `plumax` `infer_emission_rate`, NUTS per plume gap SMC, particle filters, ABC ⑦ | **MAP** today `geonnax` inverse maps, `FourDVarNet`'s learned solver **Variational** today `vardax` `AmortizedPosterior` **Posterior estimation** pieces `gauss_flows` conditioners; `ConditionalFlowHead` is a stub ⑦ **Filtering** gap learned filters |
| Learning | today the exact evidence, maximised: `gaussx` `log_marginal_likelihood`; `kernellib` `KRR`, with `Falkon` and `EigenPro` solving it on a Nyström form or iteratively | **MAP, Laplace, INLA** today `pipekit-train` + `geonnax`; `EnsembleMAP`; `fit_gaussianization_flow`; `pyrox-lgm` `inla`; `pyrox-nn` `last_layer_laplace` **Variational** today `pyrox-gp` `svgp_elbo`, `MeanFieldGuide`, `FullRankGuide`, `CVI`; `FlowGuide`; `EnsembleVI` **Sampling** today `pipekit-train` NumPyro and BlackJAX adapters over `pyrox-nn` gap ABC for θ ⑦ | gap θ for a new dataset in one pass: neural processes, neural likelihood estimation ⑦ |
| Bilevel | today hyperparameters through the Kalman evidence, `markov_gp_factor` | **MAP** today `argminax.adjoint`, `ImplicitAdjoint`, `optimize_prior_precision` **Variational** today hyperparameters through the collapsed ELBO, `svgp_elbo` **Sampling** gap nested or pseudo-marginal sampling | today `FourDVarNet` learns the solver and the prior together |
| The computation | gap BayesCG, Bayesian quadrature, probabilistic finite differences, linear ODE filters ⑥; `gaussx` `IntegratedWienerSDE` and `kalman_filter` are most of an ODE filter | **Point** today every classical solver: its answer is the point estimate, with no uncertainty **Moment matching** gap nonlinear ODE filters ⑥ | pieces `geonnax` neural operators amortize a solve, as point answers with no uncertainty |

**Sequential is not a method.** A Kalman filter is the exact rung on a state-space form; EKF, UKF and EP are approximate by moment matching; the EnKF is moment matching with samples; a particle filter is approximate by sampling (SMC); a learned filter is amortized. **Amortizing the inverse is not emulating the forward model.** plumax's `FootprintEmulator` and pipekit-cycle's `NeuralForward` replace the forward model and still need an estimation step after them; vardax's `AmortizedPosterior` replaces the estimation step itself.

(lens-scientific-ml-the-seam-which-form-makes-which-method-cheap)=
### The seam: which form makes which method cheap

Part II fixes the form, Part III picks the method, and some pairings are much cheaper than others. One Matérn field shows why: the same Gaussian is dense as a moment, sparse as a precision, diagonal in a spectral basis and Markov in time.

:::{figure} ../images/lenses/scientific_ml/fig03.png
:label: fig-lens-scientific-ml-3
:alt: One Matérn field, with length scale ℓ and smoothness α, in the four Gaussian forms. Each makes a different computation cheap.
:width: 100%

One Matérn field, with length scale ℓ and smoothness α, in the four Gaussian forms. Each makes a different computation cheap.
:::

| Form (II) | Method (III) | Gives | In the stack |
|---|---|---|---|
| State space | exact | Kalman filter and smoother, O(T) | `gaussx` `kalman_filter`, `rts_smoother` |
| State space | approximate: moment matching | EKF, UKF and EP; with samples, the EnKF | `nonlinear_kalman_filter`, `ExpectationPropagationMarkov`, `EnKF` |
| Precision | approximate: Laplace | INLA | `pyrox-lgm` `inla` |
| Moment | approximate: variational | SVGP | `pyrox-gp` `svgp_elbo` |
| Spectral | exact | Bayesian linear regression on features, O(N D_z²) | `kernellib` features + `gaussx` `conditional` |
| Moment | exact | kernel ridge regression, the GP posterior mean | `kernellib` `KRR`; `Falkon` on a Nyström form |
| Transport | approximate: variational | flow guides | `gauss_flows` `FlowGuide` |
| Implicit | approximate: sampling | ABC | gap ⑦ |
| Implicit | amortized | neural posterior estimation | pieces ⑦ |

**An approximation that changes the model belongs to Part II; one that changes the posterior belongs to Part III.** Inducing points, a truncated spectral basis and a coarser grid change the model; Laplace, VI and MCMC change how its posterior is computed. SVGP does both: its inducing points are a form, its ELBO an approximate method.

(lens-scientific-ml-decisions-after-goulet)=
### Decisions, after Goulet

With $a$ an action from the set $\mathcal{A}$, $U(a, \mathbf{x})$ its utility, $\mathbf{y}$ the data so far and $\mathbf{y}_\text{new}$ a candidate observation, the best action and the value of making the observation are

$$
a^\star = \mathrm{argmax}_{a \in \mathcal{A}} \ \mathbb{E}_{p(\mathbf{x} \mid \mathbf{y})}\left[U(a, \mathbf{x})\right]
$$

$$
\mathrm{VoI}(\mathbf{y}_\text{new}) = \mathbb{E}_{p(\mathbf{y}_\text{new} \mid \mathbf{y})}\left[\max_{a} \mathbb{E}_{p(\mathbf{x} \mid \mathbf{y}, \mathbf{y}_\text{new})}\left[U(a, \mathbf{x})\right]\right] - \max_{a} \mathbb{E}_{p(\mathbf{x} \mid \mathbf{y})}\left[U(a, \mathbf{x})\right]
$$

VoI is never negative, so an observation is worth making when its value exceeds its cost. For methane: the action is to flag a site or not, the state includes the emission rate Q, and the candidate observation is a revisit; task the revisit when its value exceeds the cost of tasking. Over several steps the same question is a Markov decision process, which is where Goulet ends. Nothing in the stack computes either (note ⑤).

(lens-scientific-ml-where-it-doesnt-fit)=
### Where it doesn't fit

- **[1]** **kernellib's estimators span four parts.** KRR is the exact rung of learning, and Falkon and EigenPro solve it on a Nyström form or iteratively; `KernelPCA` learns a basis (Part I); `KernelDensity` holds a distribution from samples (Part II); MMD, HSIC and CKA score one distribution against another (Part V). They live in mathax with the kernels, and moving them would put kernellib's primitives on the wrong shelf.Proposed · keep them in kernellib and name each in its part; give MMD and HSIC a scorer adapter in pipekit-evaluate, so GeoBench can compare an emulator with its simulator.
- **[2]** **pyrox is split from inferax by framework.** pyrox-gp and pyrox-lgm infer too (Laplace, INLA). What sets pyrox apart is NumPyro, a dependency boundary rather than a concept.Proposed · say so on the layer map.
- **[3]** **Evaluation is split.** diagnostix's generic skill scores are the evaluate step, while pipekit-evaluate has the scorer framework and no scores.Proposed · an issue on diagnostix to move its generic scores into pipekit-evaluate.
- **[4]** **inferax's test is too narrow.** "An estimate with its uncertainty" fits argminax, filterax and vardax, but not manipy or much of gauss_flows. Part III suggests a sharper test: inferax holds estimation and learning through estimation (bilevel), while pure learning sits in pipekit-train, pyrox and geonnax. manipy and gauss_flows are then the cases to decide, being closer to pure learning.Proposed · restate the test as "estimation, and learning through estimation", and decide where manipy and gauss_flows belong under it.
- **[5]** **Decisions have no home.** Goulet's arc ends with expected utility, the value of information and sequential decisions. For your applications that means which site to revisit, which sensor to task, and where an extra observation most reduces the uncertainty in an emission rate or a state. Nothing in the stack computes VoI or solves a decision process.Proposed · a design issue on where decision analysis lives: the expected-utility and VoI maths beside the inference in inferax, the tasking in the app layer.
- **[6]** **Probabilistic numerics has no home.** The computation row is empty: no probabilistic linear solver, Bayesian quadrature, probabilistic finite differences or ODE filter. The pieces exist: gaussx's `IntegratedWienerSDE` is an ODE filter's prior, and its `kalman_filter` and `nonlinear_kalman_filter` are the filter.Proposed · [geostack#353](https://github.com/jejjohnson/geostack/pull/353) puts each beside its classical method: BayesCG in gaussx, Bayesian quadrature in integrix.expect, the ODE filter in integrix.march on gaussx's SDE priors and filters, probabilistic stencils in gridax.stencils.
- **[7]** **Two families are thin: SMC and simulation-based inference.** Approximate: there is no particle filter, SMC sampler or ABC. Amortized: neural posterior estimation exists only in pieces (gauss_flows conditioners; vardax's `ConditionalFlowHead` is a stub). Implicit models, the simulators themselves, have no method that uses them as they are.Proposed · SMC in filterax beside its filters; neural posterior estimation in vardax on gauss_flows conditioners.

:::{admonition} Sources and status
:class: dropdown
Shelves as on the [Layer Map](../design/stack_layer_map.md) (geostack PR #331). "Inherited" marks libraries the stack uses but does not contribute to. The curriculum follows the arc of J.-A. Goulet, *Probabilistic Machine Learning for Civil Engineers* (MIT Press, 2020), with part III after O. Simeone, *Machine Learning for Engineers* (Cambridge University Press, 2022).
:::
