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

(fig-lens-scientific-ml-2)=
::::::{div}
:class: gs-figure

:::::{div}
:class: gs-flow gs-sml-flow

:::{div}
:class: gs-flow-title
I · Representation
:::

::::{div}
:class: gs-sml-grid

:::{div}
:class: gs-step gs-step-describe
<span class="gs-name">Bases</span>{span .gs-q}`$f = \sum_d z_d \phi_d$, fixed $\phi_d$`<span class="gs-libs">functax</span>
:::

:::{div}
:class: gs-step gs-step-describe
<span class="gs-name">Kernels</span><span class="gs-tags"><span class="gs-badge gs-sml-flag">1</span></span>{span .gs-q}`$f = \sum_n \alpha_n k(\cdot, \vect{x}_n)$`<span class="gs-libs">kernellib</span>
:::

:::{div}
:class: gs-step gs-step-describe gs-wide
<span class="gs-name">Networks</span>{span .gs-q}`$f = g_\text{net}(\vect{x}; \gvect{\theta})$, a learned basis`<span class="gs-libs">geonnax</span>
:::
::::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-flow-title
II · The model · what you believe
:::

::::{div}
:class: gs-sml-grid

:::{div}
:class: gs-step gs-step-describe
<span class="gs-name">Gaussian forms</span><span class="gs-q">four forms of one field</span><span class="gs-libs">moment · precision</span><span class="gs-libs">spectral · SDE</span>
:::

:::{div}
:class: gs-step gs-step-fit
<span class="gs-name">Beyond Gaussian</span><span class="gs-q">samples · transport</span><span class="gs-libs">implicit simulators</span><span class="gs-libs">EnKF · gauss_flows</span>
:::

:::{div}
:class: gs-step gs-step-fit gs-wide
<span class="gs-name">Families on NumPyro</span><span class="gs-tags"><span class="gs-badge gs-sml-flag">2</span></span><span class="gs-q">GP, LGM, state space, BNN, extremes</span><span class="gs-libs">pyrox-gp · -lgm · -ssm · -nn</span><span class="gs-libs">pyrox-xtreme · pyrox-gauss</span>
:::
::::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-flow-title
III · The problem · what you compute
:::

:::{div}
:class: gs-flow-title gs-sml-sub
Target · what is unknown
:::

::::{div}
:class: gs-sml-grid

:::{div}
:class: gs-step gs-step-fit
<span class="gs-name">Estimation</span>{span .gs-q}`$\vect{x}$ per instance, $\gvect{\theta}$ fixed`<span class="gs-libs">vardax · filterax</span><span class="gs-libs">argminax · plumax</span>
:::

:::{div}
:class: gs-step gs-step-fit
<span class="gs-name">Learning</span><span class="gs-tags"><span class="gs-badge gs-badge-d">D</span></span>{span .gs-q}`$\gvect{\theta}$ once, over a dataset`<span class="gs-libs">pipekit-train</span><span class="gs-libs">pyrox · geonnax</span>
:::

:::{div}
:class: gs-step gs-step-fit
<span class="gs-name">Bilevel</span>{span .gs-q}`$\gvect{\theta}$ through $\vect{x}^\star(\gvect{\theta})$`<span class="gs-libs">argminax.adjoint</span><span class="gs-libs">pipekit-cycle</span>
:::

:::{div}
:class: gs-step gs-step-plain gs-step-dashed
<span class="gs-name">The computation</span><span class="gs-tags"><span class="gs-badge gs-sml-flag">6</span></span><span class="gs-q">probabilistic numerics</span><span class="gs-libs">no home</span>
:::
::::

:::{div}
:class: gs-flow-title gs-sml-sub
Method · exact → approximate → amortized
:::

:::{div}
:class: gs-step gs-step-fit
<span class="gs-name">Exact</span><span class="gs-q">closed form: conditioning, Kalman, one solve</span><span class="gs-libs">gaussx · kernellib KRR</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-step gs-step-fit
<span class="gs-name">Approximate</span><span class="gs-tags"><span class="gs-badge gs-sml-flag">7</span></span><span class="gs-q">MAP, Laplace · moment matching · VI · sampling</span><span class="gs-libs">argminax · vardax · pyrox · NUTS</span><span class="gs-libs">SMC and ABC missing</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-step gs-step-fit
<span class="gs-name">Amortized</span><span class="gs-tags"><span class="gs-badge gs-sml-flag">4</span></span><span class="gs-q">a family learned once, one pass per instance</span><span class="gs-libs">vardax AmortizedPosterior · FourDVarNet</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-flow-title
IV · Physics in the loop
:::

::::{div}
:class: gs-sml-grid

:::{div}
:class: gs-step gs-step-physics
<span class="gs-name">Differentiable ops</span><span class="gs-libs">gridax</span><span class="gs-libs">spectraldiffx</span>
:::

:::{div}
:class: gs-step gs-step-assemble
<span class="gs-name">Hybrid models</span><span class="gs-libs">plumax · radtrax</span><span class="gs-libs">sesmax</span>
:::
::::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-flow-title
V · Evaluate, decide
:::

::::{div}
:class: gs-sml-grid

:::{div}
:class: gs-step gs-step-orch
<span class="gs-name">Scorers</span><span class="gs-q">the framework</span><span class="gs-libs">pipekit-evaluate</span><span class="gs-libs">kernellib MMD · HSIC</span>
:::

:::{div}
:class: gs-step gs-step-physics gs-step-dashed
<span class="gs-name">Skill scores</span><span class="gs-tags"><span class="gs-badge gs-sml-flag">3</span></span><span class="gs-q">the scores</span><span class="gs-libs">diagnostix</span>
:::

:::{div}
:class: gs-step gs-step-plain gs-step-dashed gs-wide
<span class="gs-name">Decisions</span><span class="gs-tags"><span class="gs-badge gs-sml-flag">5</span></span><span class="gs-q">value of information, where to look next</span><span class="gs-libs">no home</span>
:::
::::
:::::

:::{div}
:class: gs-figcap
Part II is the model, which could be sampled before any data; Part III is the problem: a target, and a method that is exact, approximate or amortized. Decisions, probabilistic solvers and two rungs of the ladder have no library.
:::
::::::

(lens-scientific-ml-part-representation)=
### I · Representation

(lens-scientific-ml-step-bases)=
#### Bases

A fixed basis, linear in its coefficients: $f(\vect{x}) = \sum_{d=1}^{D_z} z_d \phi_d(\vect{x})$. `functax` holds Chebyshev, B-spline and Fourier bases, spherical harmonics and wavelets, with projection by least squares, Galerkin or a variational fit. Shelf: <span class="gs-k gs-describe">describe</span>.

(lens-scientific-ml-step-kernels)=
#### Kernels

A basis anchored at the data: $f(\vect{x}) = \sum_{n=1}^{N} \alpha_n k(\vect{x}, \vect{x}_n)$. `kernellib` holds the kernels and the random Fourier and Nyström features, and its `KernelPCA` learns a basis from the data. Shelf: <span class="gs-k gs-describe">describe</span> <span class="gs-badge gs-sml-flag">1</span>.

(lens-scientific-ml-step-networks)=
#### Networks

A learned basis, nonlinear in its parameters: $f(\vect{x}) = g_\text{net}(\vect{x}; \gvect{\theta})$. `geonnax` holds the layers, positional encoders and neural operators. Shelf: <span class="gs-k gs-describe">describe</span>.

(lens-scientific-ml-part-model)=
### II · The model: what you believe

(lens-scientific-ml-group-gaussian-forms)=
#### A · How uncertainty is held: one Gaussian, four forms

(lens-scientific-ml-step-moment)=
##### Moment

A mean and a dense covariance, $\gmat{\Sigma}_x = \mat{K}_{XX} \in \mathbb{R}^{N \times N}$, which costs $\mathcal{O}(N^3)$ to condition. In the stack: `gaussx` operators and `conditional`, and `kernellib` kernels. Shelf: <span class="gs-k gs-describe">describe</span>.

(lens-scientific-ml-step-precision)=
##### Precision

A sparse inverse covariance from a local operator: $(\ell^{-2} - \nabla^2)^{\alpha/2} x(\vect{s}) = w(\vect{s})$. In the stack: `gaussx` `spde_precision` and `matern_spde_params`, `pyrox-gauss` `GMRFDistribution`, and `pyrox-lgm`. Shelf: <span class="gs-k gs-describe">describe</span>.

(lens-scientific-ml-step-spectral)=
##### Spectral

Weights in a basis drawn from the spectral density, $\gmat{\Sigma}_x \approx \gmat{\Phi} \gmat{\Phi}^\top$, at $\mathcal{O}(N D_z^2)$. In the stack: `kernellib` `RandomFourierFeatures`, `LaplaceEigenfunctionFeatures` (HSGP), `SphericalHarmonicFeatures` and `NystromFeatures`, and `pyrox-nn` `HSGPFeatures`. Shelf: <span class="gs-k gs-describe">describe</span>.

(lens-scientific-ml-step-state-space)=
##### State space

A Markov recursion from a linear SDE, $\mathrm{d}\vect{x}(t) = \mat{F}_\text{c} \vect{x}(t)\, \mathrm{d}t + \mat{L}_\text{c}\, \mathrm{d}\vect{b}(t)$, at $\mathcal{O}(T)$ in time. In the stack: `gaussx` `MaternSDE`, `sde_autocovariance`, `kalman_filter` and `parallel_kalman_filter`, and `pyrox-ssm` `MarkovGPPrior`. Shelf: <span class="gs-k gs-describe">describe</span>.

(lens-scientific-ml-group-beyond-gaussian)=
#### A · Beyond the Gaussian

(lens-scientific-ml-step-samples)=
##### Samples

An ensemble $\{\vect{x}^{(e)}\}_{e \in \mathcal{E}}$: any nonlinearity, with rank at most $N_\mathcal{E} - 1$. In the stack: `gaussx` `ensemble_covariance` and `ensemble_kalman_gain`, and `pipekit-cycle` `EnKF`; `kernellib` `KernelDensity` smooths samples into a density. Shelf: <span class="gs-k gs-describe">describe</span>.

(lens-scientific-ml-step-transport)=
##### Transport

A map that pushes a simple distribution onto the one wanted: $\vect{x} = T(\vect{z}; \gvect{\theta})$ with $\vect{z} \sim \mathcal{N}(\vect{0}, \mat{I})$. In the stack: `gauss_flows` `fit_gaussianization_flow` and `FlowGuide`. Shelf: <span class="gs-k gs-fit">fit</span>.

(lens-scientific-ml-step-implicit)=
##### Implicit

Only a simulator: draws of $\vect{y}$ given $\gvect{\theta}$, and no density to evaluate. In the stack: `plumax`, `sesmax` and `radtrax` as simulators. Shelf: <span class="gs-k gs-assemble">assemble</span>.

(lens-scientific-ml-group-what-is-modelled)=
#### B · What is modelled

(lens-scientific-ml-step-families)=
##### Families

A family is a model, and A is how it is held: a Matérn GP is one family in all four Gaussian forms. In the stack, on NumPyro: `pyrox-gp` GPs, `pyrox-lgm` latent Gaussian models, `pyrox-ssm` state-space models, `pyrox-nn` Bayesian networks and `pyrox-xtreme` extremes; `pyrox-gauss` puts the distributions on `gaussx`. Shelf: <span class="gs-k gs-fit">fit</span> <span class="gs-badge gs-sml-flag">2</span>.

(lens-scientific-ml-part-problem)=
### III · The problem: what you compute from data

(lens-scientific-ml-group-target)=
#### Target: what is unknown

(lens-scientific-ml-step-estimation)=
##### Estimation

$\vect{x}$ per instance, with the model fixed: $p(\vect{x} \mid \vect{y}; \gvect{\theta})$, or its mode $\hat{\vect{x}} = \mathrm{argmin}_{\vect{x}}\, \mathcal{J}(\vect{x}; \gvect{\theta})$. In the stack: `vardax`, `filterax`, `argminax`, and `plumax` per-plume inversions. In the ocean example it is the state, by 4D-Var; in the sources example it is $Q$ for one plume. Shelf: <span class="gs-k gs-fit">fit</span>.

(lens-scientific-ml-step-learning)=
##### Learning

$\gvect{\theta}$ once, over a dataset: $p(\gvect{\theta} \mid \mathcal{D})$, or $\hat{\gvect{\theta}} = \mathrm{argmin}_{\gvect{\theta}}\, \mathcal{L}(\gvect{\theta}; \mathcal{D})$. In the stack: `pipekit-train` with `geonnax`, `pyrox` models and `gauss_flows`. In the ocean example it is an emulator; in the sources example, a detector. Shelf: <span class="gs-k gs-fit">fit</span>.

(lens-scientific-ml-step-bilevel)=
##### Bilevel

$\gvect{\theta}$ through the estimates: $\gvect{\theta}^\star = \mathrm{argmin}_{\gvect{\theta}}\, \mathcal{L}(\gvect{\theta}; \vect{x}^\star(\gvect{\theta}))$. In the stack: `argminax.adjoint`, `pipekit-cycle` `ImplicitAdjoint`, `diffrax` adjoints and `vardax` `FourDVarNet`. In the ocean example it is the background covariance or the model error, learned through the DA cycle; in the sources example, the dispersion parameters shared across plumes. Shelf: <span class="gs-k gs-fit">fit</span>.

(lens-scientific-ml-step-computation)=
##### The computation

The result of a numerical method, inferred from the evaluations it made: a solve from matrix–vector products, an integral from function values, a derivative from nearby values, an ODE trajectory from vector-field evaluations. There is no probabilistic solver yet; the probabilistic-numerics counterparts are marked P on the numerical-methods page. Shelf: gap <span class="gs-badge gs-sml-flag">6</span>.

(lens-scientific-ml-group-method)=
#### Method: how, under any target

(lens-scientific-ml-step-exact)=
##### Exact

The posterior in closed form: Gaussian conditioning, the Kalman filter, one linear solve. Shelf: <span class="gs-k gs-fit">fit</span>.

(lens-scientific-ml-step-approximate)=
##### Approximate

A cheaper stand-in for the posterior, per instance: a point and its curvature (MAP, Laplace, INLA), a projection (moment matching: EKF, UKF, EP, the EnKF), the best member of a family (variational), or draws (MCMC, SMC, ABC). Shelf: <span class="gs-k gs-fit">fit</span>.

(lens-scientific-ml-step-amortized)=
##### Amortized

One of those families, learned once over simulations and run in one pass per instance: $q(\vect{x} \mid \vect{y}; \gvect{\nu}) \approx p(\vect{x} \mid \vect{y}; \gvect{\theta})$. It is the six-step cycle's step 5. In the stack: `vardax` `AmortizedPosterior` and `FourDVarNet`, and `pipekit-train`. In the ocean example it is learned DA; in the sources example, a network from image to $Q$. Shelf: <span class="gs-k gs-fit">fit</span> <span class="gs-badge gs-sml-flag">4</span>.

(lens-scientific-ml-part-physics)=
### IV · Physics in the loop

(lens-scientific-ml-step-operators)=
#### Differentiable operators

`gridax`, `spectraldiffx` and `radiomax`. Shelf: <span class="gs-k gs-physics">physics</span>.

(lens-scientific-ml-step-hybrid)=
#### Hybrid models

`plumax`, `radtrax` and `sesmax` (`sesmax_core.train`). Shelf: <span class="gs-k gs-assemble">assemble</span>.

(lens-scientific-ml-part-evaluate)=
### V · Evaluate, decide

(lens-scientific-ml-step-scorers)=
#### Scorers, skill scores

`pipekit-evaluate` is the framework and `diagnostix` holds the scores; `kernellib` `mmd_squared`, `hsic` and `cka` compare distributions. MMD compares an emulator's outputs with the simulator's, or a synthetic world with the real one. Shelf: <span class="gs-k gs-orch">orchestrate</span> <span class="gs-badge gs-sml-flag">3</span>.

(lens-scientific-ml-step-decisions)=
#### Decisions

No home yet: expected utility, value of information, where to observe next, sequential decisions. See [Decisions, after Goulet](#lens-scientific-ml-decisions-after-goulet) below. Shelf: gap <span class="gs-badge gs-sml-flag">5</span>.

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

(fig-lens-scientific-ml-3)=
::::::{div}
:class: gs-figure

:::::{div}
:class: gs-flow gs-sml-flow

:::{div}
:class: gs-step gs-step-plain
<span class="gs-name">One Matérn field</span>{span .gs-q}`length scale $\ell$, smoothness $\alpha$`<span class="gs-libs">the same Gaussian, held four ways</span>
:::

:::{div}
:class: gs-split
<span class="gs-split-l"></span><span class="gs-split-r"></span>
:::

::::{div}
:class: gs-pair

:::{div}
:class: gs-step gs-step-describe
<span class="gs-name">Moment</span>{span .gs-q}`$\gmat{\Sigma}_x = \mat{K}_{XX}$, dense`{span .gs-libs}`condition: $\mathcal{O}(N^3)$`<span class="gs-libs">gaussx · kernellib</span>
:::

:::{div}
:class: gs-step gs-step-describe
<span class="gs-name">Precision</span>{span .gs-q}`$(\ell^{-2} - \nabla^2)^{\alpha/2}\, x = w$`{span .gs-libs}`sparse $\gmat{\Lambda}_x$`<span class="gs-libs">spde_precision</span>
:::

:::{div}
:class: gs-step gs-step-describe
<span class="gs-name">Spectral</span>{span .gs-q}`$\gmat{\Sigma}_x \approx \gmat{\Phi} \gmat{\Phi}^\top$`{span .gs-libs}`$\mathcal{O}(N D_z^2)$`<span class="gs-libs">RFF · HSGP</span>
:::

:::{div}
:class: gs-step gs-step-describe
<span class="gs-name">State space</span>{span .gs-q}`$\mathrm{d}\vect{x} = \mat{F}_c \vect{x}\, \mathrm{d}t + \mat{L}_c\, \mathrm{d}\vect{b}$`{span .gs-libs}`$\mathcal{O}(T)$, in time`<span class="gs-libs">MaternSDE · kalman</span>
:::
::::

:::{div}
:class: gs-join
<span class="gs-sml-head"></span>
:::

:::{div}
:class: gs-step gs-step-fit
<span class="gs-name">Cheapest method per form</span><span class="gs-q">spectral, state space: exact</span><span class="gs-libs">precision: Laplace (INLA)</span><span class="gs-libs">moment: variational (SVGP)</span>
:::
:::::

:::{div}
:class: gs-figcap
One Matérn field, with length scale ℓ and smoothness α, in the four Gaussian forms. Each makes a different computation cheap.
:::
::::::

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
