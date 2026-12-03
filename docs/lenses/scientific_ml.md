---
title: "Scientific machine learning"
subtitle: "GeoStack · lens 4 of 5 · 1 December 2026"
short_title: "4 · Scientific ML"
description: "A curriculum in five parts on the arc of James-A. Goulet's Probabilistic Machine Learning for Civil Engineers: representation, the model, the problem, physics in the loop, and evaluation and decisions. Part II is what you believe before any data: how the uncertainty is held and which family holds it."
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
<span class="gs-name">Kernels</span><span class="gs-tags"><span class="gs-badge gs-sml-flag">1</span></span>{span .gs-q}`$f = \sum_n \theta_n k(\cdot, \vect{x}_n)$`<span class="gs-libs">kernellib</span>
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

Before any probability, a function has to be written down with finitely many numbers: a field over space, a forward model, a closure. The representation decides which numbers those are and whether the function is linear in them, which in turn decides what is cheap to fit and what the uncertainty is placed on later. The three representations run from fixed to learned: a basis chosen in advance, a basis anchored at the data, and a basis that is itself learned.

(lens-scientific-ml-step-bases)=
#### Bases

A fixed set of functions, chosen before seeing the data, so the function is linear in its coefficients.

$$
f(\vect{x}) = \sum_{d=1}^{D_z} z_d \phi_d(\vect{x})
$$

The $D_z$ basis functions $\phi_d$ are fixed, and only the coefficients $z_d$ are fitted. `functax` holds Chebyshev, B-spline and Fourier bases, spherical harmonics and wavelets, with projection by least squares, Galerkin or a variational fit. Shelf: <span class="gs-k gs-describe">describe</span>.

(lens-scientific-ml-step-kernels)=
#### Kernels

A basis anchored at the data: one function per observation, centred on it by a kernel.

$$
f(\vect{x}) = \sum_{n=1}^{N} \theta_n k(\vect{x}, \vect{x}_n)
$$

The kernel $k$ places one function at each of the $N$ data points $\vect{x}_n$, and the weights $\theta_n$ are fitted. `kernellib` holds the kernels and the random Fourier and Nyström features, and its `KernelPCA` learns a basis from the data. Shelf: <span class="gs-k gs-describe">describe</span> <span class="gs-badge gs-sml-flag">1</span>.

(lens-scientific-ml-step-networks)=
#### Networks

A basis that is itself learned, so the function is nonlinear in its parameters.

$$
f(\vect{x}) = g_\text{net}(\vect{x}; \gvect{\theta})
$$

The network $g_\text{net}$ has weights $\gvect{\theta}$, and both the features and their combination are fitted. `geonnax` holds the layers, positional encoders and neural operators. Shelf: <span class="gs-k gs-describe">describe</span>.

(lens-scientific-ml-part-model)=
### II · The model: what you believe

The model is what you believe before any data arrive: a distribution you could sample from. It has two halves. A is how the uncertainty is held, which decides what Part III can compute cheaply; B is which family of models holds it. Expect the same belief to take several forms: a Matérn field is one model, held four ways.

Throughout, $\vect{x} \in \mathbb{R}^{D_x}$ is the state or the input, $\vect{y} \in \mathbb{R}^{D_y}$ the observations, $\vect{z} \in \mathbb{R}^{D_z}$ a latent or the coefficients of a basis, $\gvect{\theta} \in \mathbb{R}^{D_\theta}$ the parameters, $\gvect{\nu} \in \mathbb{R}^{D_\nu}$ the variational parameters, $N$ the number of data points, $T$ the number of time steps and $N_{\mathcal{E}}$ the number of ensemble members.

(lens-scientific-ml-group-gaussian-forms)=
#### A · How uncertainty is held: one Gaussian, four forms

One Gaussian can be stored by its covariance, its precision, its spectral weights or a Markov recursion; the distribution is the same in each, but each makes a different operation cheap.

(lens-scientific-ml-step-moment)=
##### Moment

The Gaussian held directly, by its mean and a dense covariance.

$$
\gmat{\Sigma}_x = \mat{K}_{XX} \in \mathbb{R}^{N \times N}
$$

The covariance is the kernel matrix $\mat{K}_{XX}$ over the $N$ stacked points $\mat{X} \in \mathbb{R}^{N \times D_x}$, and conditioning on data costs $\mathcal{O}(N^3)$. In the stack: `gaussx` operators and `conditional`, and `kernellib` kernels. Shelf: <span class="gs-k gs-describe">describe</span>.

(lens-scientific-ml-step-precision)=
##### Precision

The Gaussian held by a sparse inverse covariance, built from a local differential operator.

$$
(\ell^{-2} - \nabla^2_{\vect{s}})^{\alpha/2} x(\vect{s}) = w(\vect{s})
$$

The field $x$ at location $\vect{s}$ is driven by white noise $w$, with length scale $\ell$ and smoothness $\alpha$; the operator is local, so the precision $\gmat{\Lambda}_x$ is sparse. In the stack: `gaussx` `spde_precision` and `matern_spde_params`, `pyrox-gauss` `GMRFDistribution`, and `pyrox-lgm`. Shelf: <span class="gs-k gs-describe">describe</span>.

(lens-scientific-ml-step-spectral)=
##### Spectral

The Gaussian held as weights on a basis drawn from its spectral density.

$$
\gmat{\Sigma}_x \approx \gmat{\Phi} \gmat{\Phi}^\top
$$

The $N \times D_z$ feature matrix $\gmat{\Phi}$ has one column per spectral feature, so working with the covariance costs $\mathcal{O}(N D_z^2)$. In the stack: `kernellib` `RandomFourierFeatures`, `LaplaceEigenfunctionFeatures` (HSGP), `SphericalHarmonicFeatures` and `NystromFeatures`, and `pyrox-nn` `HSGPFeatures`. Shelf: <span class="gs-k gs-describe">describe</span>.

(lens-scientific-ml-step-state-space)=
##### State space

The Gaussian held as a Markov recursion in time, from a linear SDE.

$$
\mathrm{d}\vect{x}(t) = \mat{F}_\text{c} \vect{x}(t) \mathrm{d}t + \mat{L}_\text{c} \mathrm{d}\vect{b}(t)
$$

The drift $\mat{F}_\text{c} \in \mathbb{R}^{D_x \times D_x}$ and the noise gain $\mat{L}_\text{c} \in \mathbb{R}^{D_x \times D_b}$ act on a Brownian motion $\vect{b} \in \mathbb{R}^{D_b}$, and a filter steps through $T$ times at $\mathcal{O}(T)$. In the stack: `gaussx` `MaternSDE`, `sde_autocovariance`, `kalman_filter` and `parallel_kalman_filter`, and `pyrox-ssm` `MarkovGPPrior`. Shelf: <span class="gs-k gs-describe">describe</span>.

(lens-scientific-ml-group-beyond-gaussian)=
#### A · Beyond the Gaussian

When the belief is not Gaussian it is held by draws, by a map from a simple distribution, or only by a simulator that produces draws.

(lens-scientific-ml-step-samples)=
##### Samples

The distribution held by an ensemble of draws, which allows any nonlinearity but has limited rank.

$$
\{\vect{x}^{(e)}\}_{e \in \mathcal{E}}
$$

$$
\mathrm{rank}(\hat{\gmat{\Sigma}}_x) \le N_{\mathcal{E}} - 1
$$

The $N_{\mathcal{E}}$ members carry any nonlinearity, but their covariance $\hat{\gmat{\Sigma}}_x$ spans at most $N_{\mathcal{E}} - 1$ directions. In the stack: `gaussx` `ensemble_covariance` and `ensemble_kalman_gain`, and `pipekit-cycle` `EnKF`; `kernellib` `KernelDensity` smooths samples into a density. Shelf: <span class="gs-k gs-describe">describe</span>.

(lens-scientific-ml-step-transport)=
##### Transport

The distribution held by a map that pushes a simple distribution onto the one wanted.

$$
\vect{x} = g_\text{flow}(\vect{z}; \gvect{\theta})
$$

$$
\vect{z} \sim \mathcal{N}(\vect{0}, \mat{I})
$$

The map $g_\text{flow}$, with parameters $\gvect{\theta}$, turns standard normal draws $\vect{z}$ into draws of $\vect{x}$. In the stack: `gauss_flows` `fit_gaussianization_flow` and `FlowGuide`. Shelf: <span class="gs-k gs-fit">fit</span>.

(lens-scientific-ml-step-implicit)=
##### Implicit

Only a simulator: it draws data given parameters, but there is no density to evaluate.

$$
\vect{y} \sim p(\vect{y} \mid \gvect{\theta})
$$

Draws of $\vect{y}$ given $\gvect{\theta}$ are available; $p(\vect{y} \mid \gvect{\theta})$ itself is not. In the stack: `plumax`, `sesmax` and `radtrax` as simulators. Shelf: <span class="gs-k gs-assemble">assemble</span>.

(lens-scientific-ml-group-what-is-modelled)=
#### B · What is modelled

The family is the model itself, and A is how it is held.

(lens-scientific-ml-step-families)=
##### Families

The model families the stack offers, each of which can be held in more than one of the forms above: a Matérn GP is one family in all four Gaussian forms. In the stack, on NumPyro: `pyrox-gp` GPs, `pyrox-lgm` latent Gaussian models, `pyrox-ssm` state-space models, `pyrox-nn` Bayesian networks and `pyrox-xtreme` extremes; `pyrox-gauss` puts the distributions on `gaussx`. Shelf: <span class="gs-k gs-fit">fit</span> <span class="gs-badge gs-sml-flag">2</span>.

(lens-scientific-ml-part-problem)=
### III · The problem: what you compute from data

Once data arrive, the problem is two choices: the target, which unknown the data inform, and the method, how its posterior is computed. The targets follow Simeone's split between estimation and learning, plus bilevel problems and the computation itself; the methods run from exact to approximate to amortized. Every target can be solved by every method, as [Targets against methods](#lens-scientific-ml-sciml) shows.

(lens-scientific-ml-group-target)=
#### Target: what is unknown

The target is a state per instance, parameters shared across a dataset, parameters learned through the estimates, or the result of a computation.

(lens-scientific-ml-step-estimation)=
##### Estimation

The state of one instance, with the model fixed.

$$
p(\vect{x} \mid \vect{y}; \gvect{\theta})
$$

$$
\vect{x}^\star = \mathrm{argmin}_{\vect{x}} \ \mathcal{J}(\vect{x}; \gvect{\theta})
$$

The posterior over $\vect{x}$ given the data $\vect{y}$, or its mode, the minimiser of the cost $\mathcal{J}$; the parameters $\gvect{\theta}$ sit behind the semicolon, fixed. In the stack: `vardax`, `filterax`, `argminax`, and `plumax` per-plume inversions. In the ocean example it is the state, by 4D-Var; in the sources example it is $Q$ for one plume. Shelf: <span class="gs-k gs-fit">fit</span>.

(lens-scientific-ml-step-learning)=
##### Learning

The parameters, learned once over a dataset.

$$
p(\gvect{\theta} \mid \mathcal{D})
$$

$$
\gvect{\theta}^\star = \mathrm{argmin}_{\gvect{\theta}} \ \mathcal{L}(\gvect{\theta}; \mathcal{D})
$$

The posterior over $\gvect{\theta}$ given the dataset $\mathcal{D}$, or the minimiser of the loss $\mathcal{L}$. In the stack: `pipekit-train` with `geonnax`, `pyrox` models and `gauss_flows`. In the ocean example it is an emulator; in the sources example, a detector. Shelf: <span class="gs-k gs-fit">fit</span> <span class="gs-badge gs-badge-d">D</span>.

(lens-scientific-ml-step-bilevel)=
##### Bilevel

The parameters, learned through the estimates they produce.

$$
\gvect{\theta}^\star = \mathrm{argmin}_{\gvect{\theta}} \ \mathcal{L}(\gvect{\theta}; \vect{x}^\star(\gvect{\theta}))
$$

The inner problem gives the estimate $\vect{x}^\star(\gvect{\theta})$, and the outer loss $\mathcal{L}$ scores it, so the gradient runs through the inner solve. In the stack: `argminax.adjoint`, `pipekit-cycle` `ImplicitAdjoint`, `diffrax` adjoints and `vardax` `FourDVarNet`. In the ocean example it is the background covariance or the model error, learned through the DA cycle; in the sources example, the dispersion parameters shared across plumes. Shelf: <span class="gs-k gs-fit">fit</span>.

(lens-scientific-ml-step-computation)=
##### The computation

The result of a numerical method, inferred from the evaluations it made: a solve from matrix–vector products, an integral from function values, a derivative from nearby values, an ODE trajectory from vector-field evaluations. There is no probabilistic solver yet; the probabilistic-numerics counterparts are marked P on the numerical-methods page. Shelf: gap <span class="gs-badge gs-sml-flag">6</span>.

(lens-scientific-ml-group-method)=
#### Method: how, under any target

The method computes the posterior over the target: in closed form, by a cheaper stand-in per instance, or by a stand-in learned once.

(lens-scientific-ml-step-exact)=
##### Exact

The posterior in closed form: Gaussian conditioning, the Kalman filter, one linear solve.

$$
\gvect{\mu}_{x \mid y} = \gvect{\mu}_x + \gmat{\Sigma}_{xy} \gmat{\Sigma}_y^{-1} (\vect{y} - \gvect{\mu}_y)
$$

$$
\gmat{\Sigma}_{x \mid y} = \gmat{\Sigma}_x - \gmat{\Sigma}_{xy} \gmat{\Sigma}_y^{-1} \gmat{\Sigma}_{xy}^\top
$$

Conditioning a joint Gaussian on $\vect{y}$ needs one solve against $\gmat{\Sigma}_{yy}$; the Kalman filter does the same one time step at a time. Shelf: <span class="gs-k gs-fit">fit</span>.

(lens-scientific-ml-step-approximate)=
##### Approximate

A cheaper stand-in for the posterior, fitted for each instance.

$$
q(\vect{x}) \approx p(\vect{x} \mid \vect{y}; \gvect{\theta})
$$

The stand-in $q$ is a point and its curvature (MAP, Laplace, INLA), a projection (moment matching: EKF, UKF, EP, the EnKF), the best member of a family (variational), or draws (MCMC, SMC, ABC). Shelf: <span class="gs-k gs-fit">fit</span> <span class="gs-badge gs-sml-flag">7</span>.

(lens-scientific-ml-step-amortized)=
##### Amortized

One of those stand-ins, learned once over simulations and run in one pass per instance.

$$
q(\vect{x} \mid \vect{y}; \gvect{\nu}) \approx p(\vect{x} \mid \vect{y}; \gvect{\theta})
$$

The map from $\vect{y}$ to $q$, with parameters $\gvect{\nu}$, is trained once and then costs one pass for each new $\vect{y}$; it is the six-step cycle's step 5. In the stack: `vardax` `AmortizedPosterior` and `FourDVarNet`, and `pipekit-train`. In the ocean example it is learned DA; in the sources example, a network from image to $Q$. Shelf: <span class="gs-k gs-fit">fit</span> <span class="gs-badge gs-sml-flag">4</span>.

(lens-scientific-ml-part-physics)=
### IV · Physics in the loop

Physics enters as code that can be differentiated, so that gradients from Part III flow through it. Operators discretise the equations; hybrid models assemble those operators, learned parts and the observation model into one model that can be simulated, fitted and inverted.

(lens-scientific-ml-step-operators)=
#### Differentiable operators

The discretised pieces of the physics, all differentiable: stencils and spectral derivatives for the dynamics, and observation geometry and radiometry for the sensor. In the stack: `gridax`, `spectraldiffx` and `radiomax`. Shelf: <span class="gs-k gs-physics">physics</span>.

(lens-scientific-ml-step-hybrid)=
#### Hybrid models

Whole models assembled from those operators, such as plume transport, radiative transfer and ocean dynamics, where learned parts can sit beside the physics and be trained through it. In the stack: `plumax`, `radtrax` and `sesmax` (`sesmax_core.train`). Shelf: <span class="gs-k gs-assemble">assemble</span>.

(lens-scientific-ml-part-evaluate)=
### V · Evaluate, decide

The last part asks whether the result is good enough and what to do with it: scores against a reference, and decisions made under the posterior. Expect the scoring to exist and the deciding not to.

(lens-scientific-ml-step-scorers)=
#### Scorers, skill scores

Scores that compare a result with a reference, from point errors to distances between whole distributions.

$$
\mathrm{MMD}^2(p, q) = \mathbb{E}_{\vect{x}_p, \vect{x}_p' \sim p}[k(\vect{x}_p, \vect{x}_p')] - 2 \mathbb{E}_{\vect{x}_p \sim p, \vect{x}_q \sim q}[k(\vect{x}_p, \vect{x}_q)] + \mathbb{E}_{\vect{x}_q, \vect{x}_q' \sim q}[k(\vect{x}_q, \vect{x}_q')]
$$

The maximum mean discrepancy is zero only when $p$ and $q$ agree, for a characteristic kernel $k$; it compares an emulator's outputs with the simulator's, or a synthetic world with the real one. `pipekit-evaluate` is the framework and `diagnostix` holds the scores; `kernellib` `mmd_squared`, `hsic` and `cka` compare distributions. Shelf: <span class="gs-k gs-orch">orchestrate</span> <span class="gs-badge gs-sml-flag">3</span>.

(lens-scientific-ml-step-decisions)=
#### Decisions

The action that is best under the posterior, and whether an extra observation is worth making.

$$
a^\star = \mathrm{argmax}_{a \in \mathcal{A}}\ \mathbb{E}_{p(\vect{x} \mid \vect{y})}\left[U(a, \vect{x})\right]
$$

Expected utility, the value of information, where to observe next and sequential decisions have no home in the stack yet; [Decisions, after Goulet](#lens-scientific-ml-decisions-after-goulet) works them through below. Shelf: gap <span class="gs-badge gs-sml-flag">5</span>.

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
<span class="gs-name">Precision</span>{span .gs-q}`$(\ell^{-2} - \nabla^2_{\vect{s}})^{\alpha/2} x = w$`{span .gs-libs}`sparse $\gmat{\Lambda}_x$`<span class="gs-libs">spde_precision</span>
:::

:::{div}
:class: gs-step gs-step-describe
<span class="gs-name">Spectral</span>{span .gs-q}`$\gmat{\Sigma}_x \approx \gmat{\Phi} \gmat{\Phi}^\top$`{span .gs-libs}`$\mathcal{O}(N D_z^2)$`<span class="gs-libs">RFF · HSGP</span>
:::

:::{div}
:class: gs-step gs-step-describe
<span class="gs-name">State space</span>{span .gs-q}`$\mathrm{d}\vect{x} = \mat{F}_\text{c} \vect{x} \mathrm{d}t + \mat{L}_\text{c} \mathrm{d}\vect{b}$`{span .gs-libs}`$\mathcal{O}(T)$, in time`<span class="gs-libs">MaternSDE · kalman</span>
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
One Matérn field, with length scale $\ell$ and smoothness $\alpha$, in the four Gaussian forms. Each makes a different computation cheap.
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

With $a$ an action from the set $\mathcal{A}$, $U(a, \vect{x})$ its utility, $\vect{y}$ the data so far and $\vect{y}_\text{new}$ a candidate observation, the best action and the value of making the observation are

$$
a^\star = \mathrm{argmax}_{a \in \mathcal{A}} \ \mathbb{E}_{p(\vect{x} \mid \vect{y})}\left[U(a, \vect{x})\right]
$$

$$
\mathrm{VoI}(\vect{y}_\text{new}) = \mathbb{E}_{p(\vect{y}_\text{new} \mid \vect{y})}\left[\max_{a} \mathbb{E}_{p(\vect{x} \mid \vect{y}, \vect{y}_\text{new})}\left[U(a, \vect{x})\right]\right] - \max_{a} \mathbb{E}_{p(\vect{x} \mid \vect{y})}\left[U(a, \vect{x})\right]
$$

VoI is never negative, so an observation is worth making when its value exceeds its cost. For methane: the action is to flag a site or not, the state includes the emission rate $Q$ (kg h⁻¹), and the candidate observation is a revisit; task the revisit when its value exceeds the cost of tasking. Over several steps the same question is a Markov decision process, which is where Goulet ends. Nothing in the stack computes either (note ⑤).

(lens-scientific-ml-where-it-doesnt-fit)=
### Where it doesn't fit

- **[1]** **kernellib's estimators span four parts.** KRR is the exact rung of learning, and Falkon and EigenPro solve it on a Nyström form or iteratively; `KernelPCA` learns a basis (Part I); `KernelDensity` holds a distribution from samples (Part II); MMD, HSIC and CKA score one distribution against another (Part V). They live in mathax with the kernels, and moving them would put kernellib's primitives on the wrong shelf. **Proposed:** Keep them in kernellib and name each in its part; give MMD and HSIC a scorer adapter in pipekit-evaluate, so GeoBench can compare an emulator with its simulator.
- **[2]** **pyrox is split from inferax by framework.** pyrox-gp and pyrox-lgm infer too (Laplace, INLA). What sets pyrox apart is NumPyro, a dependency boundary rather than a concept. **Proposed:** Say so on the layer map.
- **[3]** **Evaluation is split.** diagnostix's generic skill scores are the evaluate step, while pipekit-evaluate has the scorer framework and no scores. **Proposed:** An issue on diagnostix to move its generic scores into pipekit-evaluate.
- **[4]** **inferax's test is too narrow.** "An estimate with its uncertainty" fits argminax, filterax and vardax, but not manipy or much of gauss_flows. Part III suggests a sharper test: inferax holds estimation and learning through estimation (bilevel), while pure learning sits in pipekit-train, pyrox and geonnax. manipy and gauss_flows are then the cases to decide, being closer to pure learning. **Proposed:** Restate the test as "estimation, and learning through estimation", and decide where manipy and gauss_flows belong under it.
- **[5]** **Decisions have no home.** Goulet's arc ends with expected utility, the value of information and sequential decisions. For your applications that means which site to revisit, which sensor to task, and where an extra observation most reduces the uncertainty in an emission rate or a state. Nothing in the stack computes VoI or solves a decision process. **Proposed:** A design issue on where decision analysis lives: the expected-utility and VoI maths beside the inference in inferax, the tasking in the app layer.
- **[6]** **Probabilistic numerics has no home.** The computation row is empty: no probabilistic linear solver, Bayesian quadrature, probabilistic finite differences or ODE filter. The pieces exist: gaussx's `IntegratedWienerSDE` is an ODE filter's prior, and its `kalman_filter` and `nonlinear_kalman_filter` are the filter. **Proposed:** [geostack#353](https://github.com/jejjohnson/geostack/pull/353) puts each beside its classical method: BayesCG in gaussx, Bayesian quadrature in integrix.expect, the ODE filter in integrix.march on gaussx's SDE priors and filters, probabilistic stencils in gridax.stencils.
- **[7]** **Two families are thin: SMC and simulation-based inference.** Approximate: there is no particle filter, SMC sampler or ABC. Amortized: neural posterior estimation exists only in pieces (gauss_flows conditioners; vardax's `ConditionalFlowHead` is a stub). Implicit models, the simulators themselves, have no method that uses them as they are. **Proposed:** SMC in filterax beside its filters; neural posterior estimation in vardax on gauss_flows conditioners.

:::{admonition} Sources and status
:class: dropdown
Shelves as on the [Layer Map](../design/stack_layer_map.md) (geostack PR #331). "Inherited" marks libraries the stack uses but does not contribute to. The curriculum follows the arc of J.-A. Goulet, *Probabilistic Machine Learning for Civil Engineers* (MIT Press, 2020), with part III after O. Simeone, *Machine Learning for Engineers* (Cambridge University Press, 2022).
:::
