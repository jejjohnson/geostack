---
title: "Optimisation and inverse problems: the tutorial map"
subtitle: "GeoStack · library tutorials · 8 December 2026"
short_title: "Optimisation and inverse problems"
description: "The optimisation and inverse-problem tutorials of gaussx and argminax in teaching order: a linear retrieval in closed form, then the nonlinear case as one minimum and the Hessian there, solved to a tolerance or trained, with latent Gaussian models and Bayesian optimisation: 39 notebooks, with what is owned elsewhere and what is missing."
label: "tutorials-optim"
date: "2026-12-08"
keywords: ["tutorials", "optimisation", "inverse problems", "retrievals", "Laplace approximation", "Gauss–Newton", "averaging kernel", "latent Gaussian models", "Bayesian learning rule", "Bayesian optimisation", "gaussx", "argminax"]
---

+++ {"part": "abstract"}

An inverse problem asks for the state that a measurement came from, and its answer is a Gaussian around a minimum: closed form when the forward model is linear, and the Hessian of a cost at the minimum when it is not.
This page teaches that in order, from a linear retrieval in closed form to the nonlinear solvers, the curvature, the retrieval diagnostics, the derivatives of a minimiser, latent Gaussian models, a Gaussian carried through training, and Bayesian optimisation for costs without a gradient.
gaussx owns 5 notebooks (a linear retrieval, and the mechanics of latent Gaussian models) and argminax owns 34 here, in two tracks (a minimum solved to a tolerance, and a Gaussian trained), which makes 39 notebooks.
Two more argminax parts are taught on other pages and linked from here: the adjoint variants (2 notebooks) and the Gaussian posteriors of Bayesian networks (3 notebooks).
Four features are missing, all from argminax.

+++

The gaussx parts were checked against gaussx's `origin/main` at `3936379` (5 December 2026): its three package `__init__.py` exports, its README, `docs/vision.md`, `docs/architecture.md`, and the R-INLA fixtures under `scripts/golden/inla/`.
The argminax parts were written from argminax's `origin/main` at `d4f410a` (6 December 2026, version 0.1.2): its README, the `docs/guide`, `docs/math`, `docs/design` and `docs/notebooks` pages, the public modules `argminax.solve`, `argminax.curvature`, `argminax.diagnose`, `argminax.adjoint`, `argminax.blr` and `argminax.bayesopt`, and the geostack design pages `docs/design/libraries/argminax.md` and `argminax_details.md`.
Every gaussx name on this page is exported by `gaussx_linalg` or `gaussx_infer`, and every argminax name by the `__all__` of its public module on that commit; the GeoNumerics capability index lists argminax at 0.1.1 and agrees with it.

Status marks (port, new, exists, missing) are defined on [the map](#library-tutorials).
The source codes are G for the argminax guides (`docs/guide/`), M for its mathematical reference (`docs/math/`) and N for its notebooks (`docs/notebooks/`); the gaussx rows on this page are all new and carry no source letter.
argminax has one notebook today, `blr_walkthrough`, so most rows are new and are written from the guides, the maths page, the design pages and the docstrings.
No master list covers these parts as a whole, so rows written for this page have no ID; IDs quoted from a subject list carry its prefix, such as `[BNN B.10]` and `[var 12.3]`.

Ownership notes.

- argminax owns what happens at and around a minimum: the solvers optimistix lacks, the Laplace posterior as an operator, the retrieval diagnostics, the adjoints of a minimiser stopped early, the Newton loops of latent Gaussian models, the Bayesian learning rule as optax transforms, and the Bayesian-optimisation loop.
- One step's algebra is gaussx's (a Newton step, a learning-rule step, the structured solves and log-determinants); argminax iterates it to a tolerance and reads the curvature at the end. Those steps are taught on [the GP page](#tutorials-gp-gaussx-6) and linked from here.
- gaussx owns the linear retrieval (Part 17: the observation operator, matrix-free conditioning and the information diagnostics) and the pieces of a latent Gaussian model's approximation (Part 16: likelihoods, the Laplace model at a mode, Gaussian sites, the hyperparameter design and the variational mean correction); argminax runs the Newton loop to the mode (Part 6).
- gaussx is three packages in a chain, and the parts here teach gaussx-linalg and gaussx-infer; the NumPyro distributions moved to pyrox-gauss, and no part teaches them.
- argminax extends optimistix and optax instead of wrapping them, so `optx.minimise`, `optx.least_squares`, `optx.ImplicitAdjoint` and `optax.chain` appear in the notebooks as the floor they stand on, not as tutorials of their own.
- The costs come from the libraries that call argminax (vardax, radtrax, plumax, pyrox-gp, pyrox-lgm, pyrox-nn). The notebooks use small hand-written forward models, and the applied retrievals stay with those libraries and the research notebook.

(tutorials-optim-before)=
## Before this page

The Gaussian, its precision form and Cholesky factors are gaussx [Part 0](#tutorials-gp-gaussx-0), the operators and Woodbury identity are [Part 1](#tutorials-gp-gaussx-1) and [Part 2](#tutorials-gp-gaussx-2), the iterative solvers behind every matrix-free step are [Part 5](#tutorials-gp-gaussx-5), and one step of Newton, Gauss–Newton or EP is [Part 6](#tutorials-gp-gaussx-6), all on the GP page.
The linear-Gaussian update as a regression is gaussx [Part 7](#tutorials-bnn-gaussx-7) on the Bayesian-NN page.
Each part below links the exact notebook it leans on.

(tutorials-optim-frame)=
## One minimum, one Hessian

An observation $\vect{y}$ is the state $\vect{x}$ seen through a forward model $h$ with noise, and the Bayesian answer is the posterior over the state.
Read as a cost $\mathcal{J}$, the negative log posterior has a minimiser, and the minimiser is a function of everything the cost was built from:

$$
\hat{\vect{x}}(\vect{y}, \gvect{\theta}) = \mathrm{argmin}_{\vect{x}} \mathcal{J}(\vect{x}; \vect{y}, \gvect{\theta})
$$ (eq-optim-argmin)

$$
\gmat{\Sigma}_{x \mid y}^{-1} = \nabla^2_{\vect{x}} \mathcal{J}(\hat{\vect{x}}; \vect{y}, \gvect{\theta})
$$ (eq-optim-one-hessian)

where $\vect{x} \in \mathbb{R}^{D_x}$ is the state, $\vect{y} \in \mathbb{R}^{D_y}$ the measurement, $\gvect{\theta} \in \mathbb{R}^{D_\theta}$ the parameters (the prior, the covariances, the parameters of the forward model) and $\mathcal{J}$ a scalar cost read as a negative log posterior.
When $h$ is linear the cost is quadratic, the minimiser is one solve and the Gaussian is exact, which is the first part of this page; when it is not, a solver gives one value of $\hat{\vect{x}}$ and argminax asks five questions about the whole function.
The same Hessian answers all of them: a Gauss–Newton step solves with it, the Laplace posterior factors it, the averaging kernel compares it with the prior, the implicit adjoint solves with it once per direction, and the Bayesian learning rule ends on it.
Each step of the curriculum changes one thing about how that Hessian is reached or read.

| Step | What changes | Examples | Part |
| --- | --- | --- | --- |
| A linear retrieval | the forward model is linear, so the Gaussian is exact | interpolation as an operator, matrix-free conditioning, averaging kernel, information content | gaussx Part 17 |
| A minimum and the Gaussian there | the cost read as a negative log posterior | a quadratic cost, the five questions on one retrieval | argminax Part 0 |
| Where is the minimum? | the solver | Gauss–Newton with an inner CG, Levenberg–Marquardt, the dual solve, reparametrisation | argminax Part 1 |
| How sharp is it? | the Hessian held as an operator | the Laplace posterior, marginal variances, a low-rank form, perturbation draws | argminax Part 2 |
| How much came from the measurement? | the Hessian set against the prior | averaging kernel, degrees of freedom, information content, evidence | argminax Part 3 |
| How does it move? | one more solve with the Hessian | the gain, a minimiser as a layer, an implicit adjoint inside a sampler | argminax Part 4 |
| Stopped early | the iterations the gradient sees | `KStep`, `OneStep`, checkpointed unrolls | argminax Part 5 (variational page) |
| Latent Gaussian models | the form of the prior: precision, covariance or sites | damped Newton to the mode, fixed points over sites, Gaussian sites, INLA designs | argminax Part 6, gaussx Part 16 |
| Trained, not solved | a Gaussian carried in an optimiser's state | the Bayesian learning rule as optax transforms | argminax Part 7 |
| Both at once | the two tracks on one problem | Laplace, the learning rule and continual learning on Bayesian-NN problems | argminax Part 8 (Bayesian-NN page) |
| No gradient | a surrogate of the cost in place of its gradient | Bayesian optimisation over a box | argminax Part 9 |

The nonlinear case has two tracks that answer the same question, what Gaussian describes the state, from opposite ends.

| | Solved to a tolerance (argminax Parts 1–6) | Trained, not solved (argminax Part 7) |
| --- | --- | --- |
| What runs | an optimistix solver, until a tolerance | an optax transform, one minibatch at a time |
| What reports convergence | optimistix `RESULTS` | nothing: it never runs to a tolerance |
| Where the Gaussian comes from | the Hessian at $\hat{\vect{x}}$ (`gauss_newton`, `laplace_mode`) | the optimiser state (`blr_posterior`) |
| Typical geoscience job | a retrieval, a 3D-Var or 4D-Var analysis | a Bayesian network or an emulator trained on many batches |

The tracks meet because the fixed point of the learning rule with the exact curvature is the Laplace posterior at the minimum, and `blr_posterior` returns the same `Laplace` object that `gauss_newton` builds, so the diagnostics of Part 3 read a training state unchanged (Part 7.02 shows it on one problem, and Part 8 uses both tracks on Bayesian-NN problems).
Part 9 is for the case neither track covers: a cost that takes minutes per run or has no gradient.

**A retrieval as the running example.** Most parts use the retrieval cost of Rodgers (2000), a measurement misfit plus a prior, because the quantities of retrieval theory (the gain, the averaging kernel, the degrees of freedom for signal) are readings of its Gauss–Newton Hessian. A methane column, an ocean state in 3D-Var or an emission field in 4D-Var all have this cost with a different forward model $h$.

(tutorials-optim-gaussx-linear)=
## gaussx: a linear retrieval in closed form (2 notebooks)

(tutorials-optim-gaussx-17)=
### Part 17 · Observation operators and linear retrievals (gaussx-linalg, gaussx-infer)

A satellite or a station network sees the state through an observation operator, and a linear retrieval is the Gaussian conditioning of Part 0 with that operator.
This part builds the operator from interpolation weights, conditions on it without forming a matrix, and reads off how much the observations said: the averaging kernel, the degrees of freedom for signal and the information content.

**Key equations**
- Interpolation as an operator: $(\mat{W}\vect{f})_n = \sum_k w_{n,k} f_{j_{n,k}}$, with $\mat{W}^\top$ the matching scatter-add
- Structured kernel interpolation: $\mat{K}_{XX} \approx \mat{W}\mat{K}_{UU}\mat{W}^\top$, the same form as $\mat{H}\mat{B}\mat{H}^\top$ in assimilation
- Retrieval posterior: $\hat{\gmat{\Sigma}}^{-1} = \mat{H}^\top \gmat{\Sigma}_\varepsilon^{-1} \mat{H} + \gmat{\Sigma}_a^{-1}$
- Averaging kernel and degrees of freedom for signal: $\mat{A} = \hat{\gmat{\Sigma}} \mat{H}^\top \gmat{\Sigma}_\varepsilon^{-1} \mat{H}$ and $d_s = \mathrm{tr}(\mat{A})$
- Information content: $H = \frac{1}{2} (\log \det \gmat{\Sigma}_a + \log \det \hat{\gmat{\Sigma}}^{-1})$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Observation operators from interpolation weights, and structured kernel interpolation | — | new, on `interpolation_operator`, `create_grid`, `grid_data`, `row_kron`, `InterpolatedOperator` | a gather and a scatter-add as H and Hᵀ, an adjoint test, W K Wᵀ read as H B Hᵀ |
| 01 | A linear retrieval and its information content | — | new, on `condition_linear`, `GaussianState`, `information_diagnostics`, `InformationDiagnostics` | matrix-free conditioning on H x = y, averaging kernel, DOFS, mutual information, on a toy column retrieval |

**Note on 00.** `interpolation_operator` takes any `(indices, weights)` stencil in row layout, such as functax's `Plan.to_gaussx()` (its docstring), so a functax interpolation plan becomes the observation operator directly.

**Note on 01.** `information_diagnostics` whitens with structured factors and factors the stacked system by QR, so neither covariance is materialised beyond the state-sized outputs (its docstring); the formulas are those of Rodgers' *Inverse Methods for Atmospheric Sounding*, chapters 2 and 3, which the docstring cites.

**Links out**
- functax Part 0.02 Reading a field anywhere ([the fields page](#tutorials-nf-functax-0)): the interpolation plans and their adjoints.
- vardax Part 1 Observation operators and Part 4 Optimal interpolation ([the variational DA page](#tutorials-var-vardax-1)): the operators and the analysis in a variational setting.
- pyrox Part 4.02 KISS-GP on grids ([the GP page](#tutorials-gp-pyrox-4)): structured kernel interpolation as a GP model.
- gaussx Part 7.00 Bayesian linear regression ([the Bayesian-NN page](#tutorials-bnn-gaussx-7)): `linear_gaussian_update`, the dense-operator form of the same update.

(tutorials-optim-argminax-foundations)=
## argminax: a minimum and the Gaussian there (3 notebooks)

(tutorials-optim-argminax-0)=
### Part 0 · A minimum and the Gaussian there (argminax)

Before any solver, the part sets up the cost as a negative log posterior, the condition a minimum satisfies, and the Gaussian that the Hessian defines there, first on a quadratic cost where everything is exact and then on the quickstart's nonlinear retrieval, where the five questions are asked in order.

**Key equations**
- The problem: $\hat{\vect{x}}(\vect{y}, \gvect{\theta}) = \mathrm{argmin}_{\vect{x}} \mathcal{J}(\vect{x}; \vect{y}, \gvect{\theta})$, with $\vect{y}$ and $\gvect{\theta}$ fixed during the solve
- The optimality condition: $\nabla_{\vect{x}} \mathcal{J}(\hat{\vect{x}}; \vect{y}, \gvect{\theta}) = \vect{0}$
- The Laplace posterior: $p(\vect{x} \mid \vect{y}) \approx \mathcal{N}(\hat{\vect{x}}, \gmat{\Sigma}_{x \mid y})$ with $\gmat{\Sigma}_{x \mid y}^{-1} = \nabla^2_{\vect{x}} \mathcal{J}(\hat{\vect{x}})$, exact for a quadratic cost
- The retrieval cost: $\mathcal{J}(\vect{x}) = \frac{1}{2} \Vert \vect{y} - h(\vect{x}) \Vert^2_{\gmat{\Sigma}_\varepsilon^{-1}} + \frac{1}{2} \Vert \vect{x} - \gvect{\mu}_x \Vert^2_{\gmat{\Sigma}_x^{-1}}$
- Whitened residuals: $\vect{r}(\vect{x}) = (\gmat{\Sigma}_\varepsilon^{-1/2} (\vect{y} - h(\vect{x})), \gmat{\Sigma}_x^{-1/2} (\vect{x} - \gvect{\mu}_x))$, so that $\mathcal{J} = \frac{1}{2} \Vert \vect{r} \Vert^2$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | A minimum and the Gaussian there: the quadratic case | — | new, on `GaussNewtonCG`, `gauss_newton`, `Laplace` | gradient zero at the minimum, Hessian as inverse covariance, one Gauss–Newton step is exact |
| 01 | Costs as `fn(x, args)`: objectives, residuals and whitening | — | exists (part) G `quickstart`, on `Objective`, `Residuals` | the optimistix calling convention, `args` as (y, θ), whitened residuals, double precision |
| 02 | Five questions about one retrieval | — | exists G `quickstart` | solve, posterior standard deviations, degrees of freedom, gain and ∂x̂/∂θ on h(x) = W tanh(x) |

**Note on 01.** `Objective` and `Residuals` are type aliases in `argminax._typing`, a private module that the quickstart names; the notebook teaches the convention they describe, and the guide's section on double precision (turning on `jax_enable_x64` before any array is made) moves here.

**Note on 02.** This is the quickstart's "A first retrieval", which prints `[0.667 -0.238 0.271] [0.427 0.344 0.34] 2.58` for the retrieval, its standard deviations and its degrees of freedom; Parts 1 to 4 each take one of its lines further.

**Links out**
- [gaussx Part 0.00](#tutorials-gp-gaussx-0) The multivariate Gaussian, and Part 0.02 Parameterisations, for the Gaussian and its precision form.
- [vardax Part 0](#tutorials-var-vardax-0) Foundations, for the same equivalence between a Gaussian posterior and the minimiser of a cost, told from data assimilation.

(tutorials-optim-argminax-solved)=
## argminax Track A: solved to a tolerance (Parts 1–4 and 6, 22 notebooks)

(tutorials-optim-argminax-1)=
### Part 1 · Where is the minimum: solvers (argminax.solve)

argminax's solvers are the ones optimistix lacks for retrievals and data assimilation: Gauss–Newton and Levenberg–Marquardt from Jacobian products only, the observation-space solve that is cheaper when there are fewer measurements than unknowns, and a map that keeps a state positive or bounded.

**Key equations**
- Gauss–Newton and Levenberg–Marquardt step: $(\mat{J}_r^\top \mat{J}_r + \beta \mat{I}) \gvect{\delta} = -\mat{J}_r^\top \vect{r}(\vect{x}^{(i)})$, solved by CG from JVPs and VJPs, with $\beta = 0$ for Gauss–Newton
- Dual (PSAS) increment: $(\mat{H} \gmat{\Sigma}_x \mat{H}^\top + \gmat{\Sigma}_\varepsilon) \vect{w} = \vect{d}$, then $\delta \hat{\vect{x}} = \gmat{\Sigma}_x \mat{H}^\top \vect{w}$, a $D_y \times D_y$ system in place of a $D_x \times D_x$ one
- Reparametrisation: $\vect{x} = g(\vect{u})$, solved in $\vect{u}$, with the linear push-forward $\gmat{\Sigma}_{x \mid y} \approx \mat{J}_g \gmat{\Sigma}_{u \mid y} \mat{J}_g^\top$ and $\mat{J}_g = \partial g / \partial \vect{u}$ at $\hat{\vect{u}}$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Gauss–Newton with a matrix-free inner CG | — | new, on `GaussNewtonCG` | normal equations from JVP and VJP, `max_cg_steps`, inexact Gauss–Newton |
| 01 | Levenberg–Marquardt: a fixed damping or a trust region | — | new, on `GaussNewtonCG` with `damping` and `trust_region` | damping weight β, actual against predicted decrease, a SciPy reference |
| 02 | When a solve fails: results instead of exceptions | — | new, on `GaussNewtonCG` with `throw=False`, `TolerantLinearSolver` | optimistix `RESULTS`, capped and non-finite linear solves, check before differentiating |
| 03 | The observation-space (dual) solve | — | new, on `dual_solve`, `DualSolution` | PSAS, D_y ≪ D_x, dual against primal increment |
| 04 | Incremental dual solves for a nonlinear forward model | — | new, on `incremental_dual_solve` | outer relinearisation, `num_outer`, 3D-Var with a nonlinear h |
| 05 | Positive and bounded states by reparametrisation | — | new, on `Reparametrisation`, `push_forward`, `sample` from `argminax.solve` | solve in u, linear push-forward against mapped draws, the bound where it matters |

**Note on 00.** A forward model behind diffrax's `custom_vjp` refuses the forward-mode products this solver needs (the `GaussNewtonCG` docstring); the notebook says so and points to a forward-capable diffrax adjoint.

**Note on 05.** argminax has two functions called `push_forward`: this one maps a posterior in $\vect{u}$ through $g$, and the one in `argminax.curvature` (Part 2.01) maps a whitened posterior back to physical coordinates. The design page's pitfalls go in the notebook: the linear push-forward fails where $g'$ varies across the posterior width, which is near a bound, so the mapped draws are preferred there, and the averaging kernel in $\vect{u}$ is not the one in $\vect{x}$.

**Links out**
- [gaussx Part 5.00](#tutorials-gp-gaussx-5) Solver strategies, and Part 5.01 Preconditioned CG and BBMM, for the inner CG.
- [gaussx Part 1.04](#tutorials-gp-gaussx-1) Woodbury, for why the dual and primal increments agree.
- [vardax Part 4.04](#tutorials-var-vardax-4) `ThreeDVar` and the choice of minimiser, and [vardax Part 7](#tutorials-var-vardax-7) Incremental 4DVar, for the same solvers inside an assimilation method.
- gauss_flows' `Reparametrised` map (named in the `argminax.solve` docstring; no numbered tutorial yet), for a positive or bounded $g$ ready-made.

(tutorials-optim-argminax-2)=
### Part 2 · How sharp is it: the Laplace posterior as an operator (argminax.curvature)

The Gaussian at a minimum is held by its precision, a positive-semidefinite lineax operator, so the covariance is never formed; this part reads everything a user wants from it (variances, a low-rank form, draws) with products and solves alone, which is what makes a posterior over a large state possible.

**Key equations**
- Gauss–Newton precision from whitened residuals: $\gmat{\Lambda}_{x \mid y} = \mat{J}_r^\top \mat{J}_r = \mat{H}^\top \gmat{\Sigma}_\varepsilon^{-1} \mat{H} + \gmat{\Sigma}_x^{-1}$, positive definite whatever the residual
- Back from whitened coordinates: $\vect{x} = \gvect{\mu}_x + \mat{L}_x \gvect{\xi}$ with $\gmat{\Sigma}_x = \mat{L}_x \mat{L}_x^\top$, so $\gmat{\Sigma}_{x \mid y} = \mat{L}_x \gmat{\Sigma}_{\xi \mid y} \mat{L}_x^\top$
- Probed variances: $\mathrm{diag}(\gmat{\Sigma}_{x \mid y}) \approx \frac{1}{N_e} \sum_e \vect{v}^{(e)} \odot \gmat{\Lambda}_{x \mid y}^{-1} \vect{v}^{(e)}$ with Rademacher probes $\vect{v}^{(e)}$
- Low rank: $\gmat{\Sigma}_{x \mid y} \approx \mat{I} - \gmat{\Phi} \mathrm{diag}((\gamma_d - 1) / \gamma_d) \gmat{\Phi}^\top$ from the $R$ largest eigenpairs $(\gamma_d, \gvect{\phi}_d)$ of a whitened $\gmat{\Lambda}_{x \mid y}$
- Perturbation draws: $\gmat{\Lambda}_{x \mid y} \gvect{\delta}^{(e)} = \mat{J}_r^\top \vect{v}^{(e)}$ with $\vect{v}^{(e)} \sim \mathcal{N}(\vect{0}, \mat{I})$, so $\mathrm{Cov}(\gvect{\delta}^{(e)}) = \gmat{\Lambda}_{x \mid y}^{-1}$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | The Laplace posterior as an operator | — | new, on `Laplace`, `gauss_newton` | mode and tagged precision, `covariance`, `logdet_precision`, `sample`, dense against matrix-free |
| 01 | Whitened and physical coordinates | — | new, on `push_forward` from `argminax.curvature` | prior N(0, I) in ξ, the prior square root back to x |
| 02 | Marginal variances without the covariance | — | new, on `marginal_variance`, `VarianceEstimate` | exact diagonal against Rademacher probes with a standard error |
| 03 | A low-rank posterior: what the measurements taught | — | new, on `low_rank` | leading eigenpairs, the prior less the variance removed, exact when the data's rank is at most R |
| 04 | Sampling by perturbing the residuals | — | new, on `sample_by_perturbation` | no square root, one pullback and one solve per draw, against `Laplace.sample` |

**Note on 00.** The Gauss–Newton precision drops the second derivatives of the residuals, so it is optimistic when the residuals at the minimum are large (the `evidence` docstring says the same of the evidence); the notebook compares it with `jax.hessian` of the cost on the Part 0 retrieval.

**Note on 03.** The form needs a posterior in whitened coordinates, whose precision has every eigenvalue at least one, which is why Part 2.01 comes first.

**Links out**
- [gaussx Part 1.00](#tutorials-gp-gaussx-1) Operators, tags and dispatch, and Part 1.07 Randomised linear algebra, for the precision operator and the randomised eigendecomposition behind `low_rank`.
- [gaussx Part 0.07](#tutorials-gp-gaussx-0) Cholesky, log-determinant and trace, and Part 0.05 Sampling structured Gaussians.
- [gaussx Part 6.02](#tutorials-gp-gaussx-6) Newton, Gauss–Newton and GGN diagonals, for the curvature one step at a time.
- [vardax Part 10.00](#tutorials-var-vardax-10) `LaplaceCovariance`, for the posterior of a variational analysis.

(tutorials-optim-argminax-3)=
### Part 3 · How much came from the measurement: retrieval diagnostics (argminax.diagnose)

Comparing the posterior with the prior says how much of a retrieval the measurement decided: the averaging kernel per direction, the degrees of freedom for signal in total, the information content in nats, and the evidence as one number for comparing priors and forward models; each is exact for a small state and stochastic with a standard error for a large one, so a swath of pixels is one `vmap`.

**Key equations**
- Gain and averaging kernel: $\mat{G} = \gmat{\Sigma}_{x \mid y} \mat{H}^\top \gmat{\Sigma}_\varepsilon^{-1}$ and $\mat{J}_{\hat{x}} = \mat{G} \mat{H} = \mat{I} - \gmat{\Sigma}_{x \mid y} \gmat{\Sigma}_x^{-1}$, Rodgers' $\mat{A}$
- Degrees of freedom for signal: $d_s = \mathrm{tr} \mat{J}_{\hat{x}}$, or by Hutchinson, $d_s \approx \frac{1}{K} \sum_k \vect{z}_k^\top \mat{J}_{\hat{x}} \vect{z}_k$
- Information content: $\mathbb{I}[\vect{x}; \vect{y}] = \frac{1}{2} \log \det (\gmat{\Sigma}_x \gmat{\Lambda}_{x \mid y})$, in nats
- Laplace evidence: $\log p(\vect{y}) \approx -\mathcal{J}(\hat{\vect{x}}) - \frac{1}{2} \log \det \gmat{\Lambda}_{x \mid y} - \frac{1}{2} \log \det \gmat{\Sigma}_x - \frac{1}{2} \log \det (2 \pi \gmat{\Sigma}_\varepsilon)$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | The averaging kernel: how a retrieval sees the truth | — | new, on `averaging_kernel` | rows as smoothing functions, prior against measurement, `prior_cov` |
| 01 | Degrees of freedom for signal, from one pixel to a swath | — | new, on `degrees_of_freedom`, `TraceEstimate` | exact trace against Hutchinson, standard error, `vmap` over pixels with split keys |
| 02 | Information content in nats | — | new, on `information_content` | exact log-determinant against stochastic Lanczos quadrature (the `matfree` extra) |
| 03 | The evidence at a minimum: comparing priors and forward models | — | new, on `evidence` | Laplace evidence, exact for a linear h, the prior width the data support |

**Note on 01.** The swath is a toy methane-column retrieval over a line of pixels, so a map of $d_s$ shows where the measurement decided the column and where the prior did.

**Note on 03.** `optimize_prior_precision`, which searches the prior precision that maximises the evidence, is taught in Part 8.00; this notebook checks `evidence` against the linear-Gaussian closed form and compares two forward models by it.

**Links out**
- [gaussx Part 0.07](#tutorials-gp-gaussx-0) Cholesky, log-determinant and trace, for Hutchinson's estimator, and [gaussx Part 5.03](#tutorials-gp-gaussx-5) Stochastic log-determinants, for Lanczos quadrature.
- [vardax Part 4.05](#tutorials-var-vardax-4) 3DVar with a nonlinear H, which uses vardax's `AveragingKernel` in an assimilation.

(tutorials-optim-argminax-4)=
### Part 4 · How does it move: the implicit adjoint (argminax.adjoint)

At a converged minimum the gradient vanishes for every $\vect{y}$ and $\gvect{\theta}$, so differentiating that identity gives the derivative of the minimiser as one more solve with the same Hessian, whatever the solver did to get there; that derivative is the gain of retrieval theory, makes a minimiser a layer under an outer loss, and has to be made safe before it runs inside a sampler.

**Key equations**
- Implicit function theorem at a minimum: $\gmat{\Sigma}_{x \mid y}^{-1} \partial_{\gvect{\theta}} \hat{\vect{x}} = -\nabla^2_{\vect{x}\gvect{\theta}} \mathcal{J}$, one linear solve per direction
- The gain as a derivative: $\mat{G} = \partial_{\vect{y}} \hat{\vect{x}} = \gmat{\Sigma}_{x \mid y} \mat{H}^\top \gmat{\Sigma}_\varepsilon^{-1}$ for a linear forward model
- Hypergradient: $\frac{\mathrm{d}\mathcal{L}}{\mathrm{d}\gvect{\theta}} = (\partial_{\gvect{\theta}} \hat{\vect{x}})^\top \nabla_{\vect{x}} \mathcal{L}$ for an outer loss $\mathcal{L}(\hat{\vect{x}}(\vect{y}, \gvect{\theta}))$
- At a fixed point $\vect{s}^\star = T(\vect{s}^\star, \gvect{\theta})$: $(\mat{I} - \partial_{\vect{s}} T)^\top \vect{v} = \nabla_{\vect{s}} L$ and $\nabla_{\gvect{\theta}} L = (\partial_{\gvect{\theta}} T)^\top \vect{v}$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | The gain and ∂x̂/∂θ by the implicit function theorem | — | exists (part) G `quickstart`, on `GaussNewtonCG` under `jax.jacobian`, and `averaging_kernel` | one solve per direction, against finite differences, G H is the averaging kernel |
| 01 | A minimiser as a layer: bilevel problems | — | new, on `hypergradient`, `BilevelSolution` | an outer loss through an inner argmin, learning the prior width, the inner solve's status |
| 02 | An implicit adjoint that never raises, inside a sampler | — | new, on `safe_implicit_adjoint`, `TolerantLinearSolver` | a fixed point under NUTS, a failed solve becomes a rejected proposal |

**Note on 00.** The quickstart's "Implicit differentiation" section derives the identity, and its retrieval reports that the Jacobian agrees with the hand-computed $-\gmat{\Sigma}_{x \mid y} \nabla^2_{\vect{x}\gvect{\theta}} \mathcal{J}$ to $10^{-16}$; the notebook keeps that check and adds the link between the gain and the averaging kernel of Part 3.00.

**Links out**
- [gaussx Part 0.08](#tutorials-gp-gaussx-0) Differentiating through a solve, for the implicit-function step of a linear solve.
- [pyrox Part 1.05](#tutorials-gp-pyrox-1) MAP and NUTS over hyperparameters, for the sampler that Part 4.02 runs inside.
- [vardax Part 11.02](#tutorials-var-vardax-11) `assert_adjoint_calibrated`, a probe of ∂x*/∂y for a learned solver.

**Part 5 · Adjoint variants (argminax), on another page.** A solver stopped after a fixed number of iterations, as in learned 4D-Var, is not at a stationary point, so the implicit adjoint of Part 4 does not apply; this part compares the implicit adjoint with a checkpointed unroll and shows `OneStep` and `KStep`, which differentiate the last iterate updates only, as the template for writing another adjoint.
It has 2 notebooks, both from the variational master list `[var 12.3, 12.4]`, and its table is on [the variational page](#tutorials-var-argminax-5).

(tutorials-optim-argminax-6)=
### Part 6 · Latent Gaussian models: Newton to the mode (argminax.solve)

A latent Gaussian field with a non-Gaussian likelihood (counts, presence, extremes) has no closed-form posterior, and its Laplace approximation needs a damped Newton loop to the mode; argminax owns that loop in three forms, for a prior given by its precision, by its covariance or by a posterior-mean map over sites, and a fourth entry point that iterates any Gaussian-site update to a differentiable fixed point.

**Key equations**
- Damped Newton in precision form: $\gmat{\Lambda}_{x \mid y}^{(i)} \vect{x}_{\mathrm{N}} = \gmat{\Lambda}_x \gvect{\mu}_x + \mat{H}^\top (\vect{g}^{(i)} + \gmat{\Lambda}_{\mathrm{site}}^{(i)} \mat{H} \vect{x}^{(i)})$ and $\vect{x}^{(i+1)} = \vect{x}^{(i)} + \alpha (\vect{x}_{\mathrm{N}} - \vect{x}^{(i)})$
- Covariance form: the posterior precision is $\mat{K}_{XX}^{-1} + \gmat{\Lambda}_{\mathrm{site}}$, and every solve is against $\mat{K}_{XX} + \gmat{\Lambda}_{\mathrm{site}}^{-1}$
- The mode as an implicit function: one solve with the factor of $\gmat{\Lambda}_{x \mid y}$ at the mode per vector-Jacobian product
- Site fixed point: $\vect{s}^\star = T(\vect{s}^\star, \mathrm{args})$, differentiated by the identity at the end of Part 4

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Damped Newton to the mode of a GMRF model | — | new, on `laplace_mode`, `LaplaceModeResult` | precision form, site likelihood, damping, the mode differentiated implicitly |
| 01 | The covariance form: a GP with a non-Gaussian likelihood | — | new, on `laplace_mode_covariance`, `CovarianceLaplaceResult` | solves against K + Λ_site⁻¹, an iterative gaussx strategy, no N × N matrix |
| 02 | The site form: Laplace for a Markov GP | — | new, on `laplace_mode_sites`, `SiteLaplaceResult` | a posterior-mean map, damped site naturals, a precision floor |
| 03 | A differentiable fixed point over Gaussian sites | — | new, on `site_fixed_point`, `SiteFixedPoint` | expectation propagation and posterior-linearisation loops, one solve for the gradient |

**Note on 00.** The prior is a gaussx `GaussianMRF` or `IntrinsicGMRF` and the likelihood a site-factorising gaussx likelihood, as the `laplace_mode` docstring names them; the notebook builds the smallest such model (counts on a lattice) and teaches the loop, and the model classes stay with gaussx and pyrox.

**Note on 01.** Its default adjoint is `safe_implicit_adjoint` with GMRES (the `argminax.solve` docstring), so it follows Part 4.02.

**Links out**
- [gaussx Part 2](#tutorials-gp-gaussx-2) Operators of the precision form, and [gaussx Part 6.02 and 6.03](#tutorials-gp-gaussx-6) Newton steps and EP from the cavity up, for one step's algebra.
- [gaussx Part 16](#tutorials-optim-gaussx-16) Latent Gaussian models, the pieces beside this loop: the likelihoods, the Laplace model at a mode, Gaussian sites and the INLA designs.
- [pyrox Part 5](#tutorials-gp-pyrox-5) The precision form, for GMRF and SPDE priors as models.
- [pyrox Part 10.02, 10.08 and 10.09](#tutorials-gp-pyrox-10) Laplace, INLA and non-Gaussian Markov GPs, for the models that call these loops.

(tutorials-optim-gaussx-lgm)=
## gaussx: latent Gaussian models, the mechanics beside Part 6 (3 notebooks)

(tutorials-optim-gaussx-16)=
### Part 16 · Latent Gaussian models: Laplace, sites and INLA mechanics (gaussx-infer)

A latent Gaussian model puts a Gaussian field, often an intrinsic one from Part 10, under a factorising non-Gaussian likelihood, such as counts of cases per region or detections along a transect.
gaussx holds the pieces of its approximation (the likelihood objects, the Laplace model at a mode, Gaussian sites, the design over hyperparameters and the variational mean correction) and argminax runs the Newton loop, so this part teaches the pieces and checks them against R-INLA.

**Key equations**
- Latent Gaussian model: $\vect{x} \sim \mathcal{N}(\gvect{\mu}, \gmat{\Lambda}^{-1})$, $\gvect{\eta} = \mat{A}\vect{x} + \vect{o}$, $p(\vect{y} \mid \gvect{\eta}) = \prod_i p(y_i \mid \eta_i)$
- Laplace at the mode: $\gmat{\Lambda}_{x \mid y} = \gmat{\Lambda} - \mat{A}^\top \nabla_{\eta}^2 \log p(\vect{y} \mid \hat{\gvect{\eta}}) \mat{A}$
- Laplace marginal: $\log p(\vect{y}) \approx \log p(\vect{y} \mid \hat{\vect{x}}) + \log p(\hat{\vect{x}}) - \log \mathcal{N}(\hat{\vect{x}}; \hat{\vect{x}}, \gmat{\Lambda}_{x \mid y}^{-1})$
- Hyperparameter design: $\gvect{\theta}(\vect{z}) = \gvect{\theta}^\star + \mat{S}\vect{z}$ with $\mat{S} = \mat{Q} \mathrm{diag}(\gvect{\gamma})^{-1/2}$, and $\pi(x_i \mid \vect{y}) \approx \sum_k w_k \pi(x_i \mid \gvect{\theta}_k, \vect{y})$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | The Laplace approximation of a latent Gaussian model | — | new, on `laplace_model`, `LaplaceModel`, `laplace_result`, `LaplaceResult`, `newton_update`, `BernoulliLikelihood`, `PoissonLikelihood` | mode, posterior precision and Laplace marginal, against the R-INLA fixture `bernoulli_rw2_vb` |
| 01 | Gaussian sites under a covariance prior | — | new, on `site_posterior`, `SitePosterior`, `site_log_evidence`, `site_evidence_correction`, `split_diagonal` | pseudo-observations, the system K + diag(d), the evidence and its correction |
| 02 | Over the hyperparameters: θ designs and the VB mean correction | — | new, on `theta_design`, `vb_mean_correction` | empirical Bayes, grid and CCD designs, a low-rank correction of the Laplace mean |

**Note on 00.** `laplace_model` collects and checks the prior (a `GaussianMRF` or `IntrinsicGMRF`), the likelihood, the projector and the offset, and `LaplaceModel.newton` is one Newton step; the loop is argminax's `laplace_mode` (the docstring of `laplace_model`).

**Note on 02.** The `"ccd"` design is the central composite design R-INLA uses, and the VB correction is checked against the same `bernoulli_rw2_vb` fixture, whose four fits differ only in the correction's subspace.

**Links out**
- [argminax Part 6.00](#tutorials-optim-argminax-6) Damped Newton to the mode of a GMRF model: `laplace_mode`, the Newton loop that 00 runs one step of.
- pyrox Part 10.08 INLA and 10.02 Laplace ([the GP page](#tutorials-gp-pyrox-10)): the same approximations as pyrox-lgm models.
- gaussx Part 6.02 Newton, Gauss–Newton and GGN diagonals, and 6.03 EP ([the GP page](#tutorials-gp-gaussx-6)): the curvature and the sites in their general form.

(tutorials-optim-argminax-trained)=
## argminax Track B: trained, not solved (Part 7, 6 notebooks)

(tutorials-optim-argminax-7)=
### Part 7 · The Bayesian learning rule: a Gaussian in the optimiser (argminax.blr)

A model in training never reaches the minimum, so the transforms of `argminax.blr` carry a Gaussian over the parameters in their optax state and move it with every minibatch; all of them come from one update, natural-gradient descent on the variational objective, and with the exact curvature its fixed point is the Laplace posterior of Track A.

**Key equations**
- Variational objective: $\mathcal{L}(\gvect{\nu}) = \mathbb{E}_q[\mathcal{J}(\gvect{\theta})] + \mathrm{KL}[q(\gvect{\theta}; \gvect{\nu}) \Vert p(\gvect{\theta})]$ over the natural parameters $\gvect{\nu}$ of $q$
- The rule: $\gvect{\nu}^{(i+1)} = (1 - \alpha) \gvect{\nu}^{(i)} + \alpha (\gvect{\nu}_0 - \nabla_{\gvect{\mu}_T} \mathbb{E}_q[\mathcal{J}])$, with $\alpha \in (0, 1]$
- Gaussian precision: $\gmat{\Lambda}_\theta^{(i+1)} = (1 - \alpha) \gmat{\Lambda}_\theta^{(i)} + \alpha (\delta \mat{I} + \mat{C})$
- Mean form: $\gvect{\mu}_\theta^{(i+1)} = \gvect{\mu}_\theta^{(i)} - \alpha (\gmat{\Lambda}_\theta^{(i+1)})^{-1} (\vect{g} + \delta (\gvect{\mu}_\theta^{(i)} - \gvect{\mu}_0))$
- Fixed point with the exact curvature: $\gmat{\Lambda}_\theta = \delta \mat{I} + \nabla^2_{\gvect{\theta}} \mathcal{J}(\gvect{\mu}_\theta)$, the Laplace approximation
- Damping shift: the full-rank transform settles at $\delta \mat{I} + \mat{C} + (\beta / \alpha) \mat{I}$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | From a point to a distribution: the rule, with gradient descent as its simplest case | — | new, from M `bayesian_learning_rule`, on `blr_diagonal` | variational objective, natural gradients, zero curvature is weight decay |
| 01 | A drop-in for Adam: the diagonal rule | — | exists (part) N `blr_walkthrough`, on `blr_diagonal` | minibatch gradient, the squared gradient as an adaptive step, not a posterior width |
| 02 | The exact curvature: one step to the Kalman measurement update | — | exists (part) N `blr_walkthrough`, M `bayesian_learning_rule`, on `blr_full_rank`, `blr_posterior` | α = 1 is the measurement update, the fixed point is the Laplace of `gauss_newton` |
| 03 | IVON for deep networks | — | new, on `ivon`, `IVONState` | momentum, a running curvature, weight decay as the prior, a clipped step, effective sample size |
| 04 | Newton's method and a fixed preconditioner as limits of the rule | — | new, on `newton`, `preconditioned_sgd`, `scale_by_preconditioner` | α = 1 and an indefinite Hessian, a fixed P in an optax chain |
| 05 | What the variance means: curvature estimates, damping and diagnostics in training | — | exists (part) G `blr`, on `blr_posterior`, `averaging_kernel`, `degrees_of_freedom` | squared gradient against exact curvature, the β/α shift, Monte Carlo at a draw, d_s of a training state |

**Note on 00.** The maths page's table "The same rule, other names" supplies the rows of this notebook (gradient descent with weight decay, RMSprop-like scaling, Vprop, Newton, the Laplace approximation, the Kalman step), and its code block `code-blr-gradient-descent` checks the first of them against `blr_diagonal(curvature="identity")`.

**Note on 02.** The maths page's code block `code-blr-kalman` checks one full-rank step against the Kalman update written with the gain, and the architecture page's "One posterior" gate checks that the precision read by `blr_posterior` equals that of `gauss_newton` at the same point; both checks go in the notebook, which is where the two tracks meet on one problem.

**Note on the low-rank family.** `blr_low_rank` (SLANG) is taught in Part 8.01 with the full-rank transform on a Bayesian-NN problem, so it has no row here.

**Links out**
- [gaussx Part 0.02](#tutorials-gp-gaussx-0) Parameterisations: mean–covariance, natural, expectation, for the natural and expectation parameters the rule moves between.
- [gaussx Part 6.04](#tutorials-gp-gaussx-6) Natural-gradient VI, for the same natural gradient without an optimiser.
- [gaussx Part 7.01](#tutorials-bnn-gaussx-7) Sequential and online linear models with natural-parameter steps, for the single steps (`blr_diag_update`, `blr_full_update`) that these transforms iterate.
- [pipekit-train Part 0](#tutorials-var-pipekit-train-5), for the training loop the transforms run in.

**Part 8 · Gaussian posteriors at and around a minimum (argminax), on another page.** This part applies both tracks to problems from the Bayesian-NN master list: the Laplace approximation and its evidence for logistic regression (Parts 2, 3 and 6), low-rank and full-rank posteriors by the Bayesian learning rule (Part 7), and continual learning with one task's posterior as the next prior.
It has 3 notebooks `[BNN B.10, D.17, D.47]`, and its table is on [the Bayesian-NN page](#tutorials-bnn-argminax-8).
Its continual-learning notebook waits on a prior that is not isotropic, which the transforms do not take yet (see [Missing](#tutorials-optim-missing)).

(tutorials-optim-argminax-gradient-free)=
## argminax: without a gradient (Part 9, 3 notebooks)

(tutorials-optim-argminax-9)=
### Part 9 · Bayesian optimisation of a costly cost (argminax.bayesopt)

When one run of a model takes minutes, has no gradient or returns a noisy number, the solvers above cannot be used well, so Bayesian optimisation fits a surrogate with a predictive variance to the runs so far and runs next where an acquisition says improvement is most likely; the loop needs only the surrogate's mean and variance, so any model that gives them will do.

**Key equations**
- The next run: $\gvect{\theta}_{n+1} = \mathrm{argmax}_{\gvect{\theta}} a(\mu_c(\gvect{\theta}), \sigma_c^2(\gvect{\theta}), c^\star)$ over the box $[\gvect{\theta}_{\mathrm{lo}}, \gvect{\theta}_{\mathrm{hi}}]$
- Expected improvement: $\mathrm{EI} = (c^\star - \mu_c) \Phi(\gamma) + \sigma_c \varphi(\gamma)$ with $\gamma = (c^\star - \mu_c) / \sigma_c$
- Probability of improvement and the lower confidence bound: $\mathrm{PI} = \Phi(\gamma)$, and $\mu_c - \sqrt{\beta} \sigma_c$, returned negated so that all three are maximised
- The inner maximisation in unconstrained coordinates: $\gvect{\theta} = \gvect{\theta}_{\mathrm{lo}} + (\gvect{\theta}_{\mathrm{hi}} - \gvect{\theta}_{\mathrm{lo}}) \odot \mathrm{sigmoid}(\vect{u})$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Acquisitions as closed forms | — | new, on `expected_improvement`, `probability_of_improvement`, `lower_confidence_bound`, `Acquisition` | exploration against exploitation, the σ_c = 0 limits with finite gradients |
| 01 | The ask/tell loop: calibrating one parameter of a costly model | — | exists G `bayesopt`, on `BayesOpt`, `BayesOptState`, `BayesOptResult` | uniform first runs, multistart BFGS on the acquisition, `run` against `ask` and `tell` |
| 02 | Any surrogate with a mean and a variance | — | new, on `Surrogate` | the `predict(X) → (mean, variance)` protocol, a GP against another surrogate |

**Note on 01.** The guide's surrogate is pyrox-gp's `surrogate_fit`, since argminax holds no GP; the notebook uses it and links to pyrox for the GP itself.

**Links out**
- [pyrox Part 14.02](#tutorials-gp-pyrox-14) Bayesian optimisation: EI, UCB and Thompson sampling, for the GP surrogate and the acquisitions argminax does not have.

(tutorials-optim-elsewhere)=
## Owned elsewhere

- **optimistix and optax** (outside the stack): `optx.minimise`, `optx.least_squares`, BFGS, `optx.ImplicitAdjoint`, `optx.RecursiveCheckpointAdjoint` and `optax.chain` are used throughout and taught only where argminax extends them (Parts 1, 4, 5 and 7).
- **gaussx, on the GP and Bayesian-NN pages**: one step's algebra (a Newton step, a learning-rule step, the Gauss–Newton operator), structured solves, log-determinants and randomised eigendecompositions are gaussx Parts 0, 1, 5 and 6 on [the GP page](#tutorials-gp-gaussx-0) and Part 7 on [the Bayesian-NN page](#tutorials-bnn-gaussx-7).
- **filterax**: the ensemble Kalman analyses of gaussx-infer are taught through filterax's wrappers of the same names, in filterax [Parts 1 to 5](#tutorials-filter-filterax-1).
- **integrix**: adjoints through time, the checkpointed backward sweeps of a forward run, are [integrix Part 14](#tutorials-var-integrix-14).
- **pipekit-cycle**: the adjoint specs that `to_optimistix_adjoint` maps are [pipekit-cycle Part 0.04](#tutorials-var-pipekit-cycle-0).
- **pyrox**: the GP and latent Gaussian models that call Part 6's loops ([pyrox Part 10](#tutorials-gp-pyrox-10)), the GP surrogate for Part 9 ([pyrox Part 14.02](#tutorials-gp-pyrox-14)), structured kernel interpolation as a GP model ([pyrox Part 4.02](#tutorials-gp-pyrox-4)) and last-layer Laplace ([pyrox Part 19](#tutorials-bnn-pyrox-19)).
- **vardax**: its observation operators and optimal interpolation ([vardax Parts 1 and 4](#tutorials-var-vardax-1)), its posterior covariances ([vardax Part 10](#tutorials-var-vardax-10)) and the `solver_adjoint` dispatch of a learned solver ([vardax Part 8.03](#tutorials-var-vardax-8)).
- **functax**: the interpolation plans whose `Plan.to_gaussx()` feeds Part 17 are [functax Part 0](#tutorials-nf-functax-0) on the fields page.
- **radtrax, plumax and the research notebook**: applied retrievals and assimilations, such as the methane single-overpass retrieval `[var 20.3]`, which the variational page keeps in the research notebook.

(tutorials-optim-missing)=
## Missing

Reported, not written. Each is named as a gap in argminax's own docs or design page.

- A prior that is not isotropic for the transforms of `argminax.blr`: every transform takes $\mathcal{N}(\gvect{\mu}_0, \delta^{-1} \mat{I})$, so a posterior cannot be handed on as the next prior, and the maths page lists online and continual learning and chained Kalman steps as "not expressible yet". Part 8's continual-learning notebook `[BNN D.47]` waits on it.
- Fisher and quasi-Newton curvature in `argminax.curvature`: the design page lists them beside Gauss–Newton, but only `gauss_newton` is on `origin/main`.
- A learning-rule update that stays positive definite without damping (Lin, Schmidt and Khan, 2020), which the maths page says is not implemented.
- Acquisitions beyond expected improvement, probability of improvement and the lower confidence bound in `argminax.bayesopt` (Thompson sampling, information-based and batch acquisitions); the Bayesian-NN page reports the BALD and max-entropy half of this gap among `[BNN B.20, F.4, F.5, F.6]`.
