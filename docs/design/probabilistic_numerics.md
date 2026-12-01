---
title: "Probabilistic numerics: where solvers that report their own error belong"
subtitle: "Design · ODE filters, BayesCG, Bayesian quadrature and Bayesian optimisation, and the kernellib split they motivate"
short_title: Probabilistic numerics
description: "Where probabilistic numerical methods go in the stack: ODE filters and Bayesian quadrature in integrix, BayesCG in gaussx, Bayesian optimisation in pyrox-gp; integrix re-ranked above kernellib, and kernellib split into a Core package and a models package."
date: 2026-12-01
keywords:
  - probabilistic numerics
  - ODE filter
  - BayesCG
  - Bayesian quadrature
  - Bayesian optimisation
  - integrix
  - kernellib
  - gaussx
  - dependency tiers
numbering:
  heading_1: true
  heading_2: true
  figure: true
  table: true
  code: true
---

Every numerical method in the stack sees a finite set of evaluations and returns one number. A probabilistic method treats those evaluations as observations of the unknown answer and returns a posterior: the classical answer as its mean, plus what the evaluations could not pin down. This page says where each method goes, what it reuses, and what the stack's tiers must change to hold it. The pieces are checked against the [capability indexes](../api/capabilities_numerics.md) and the [dependency graph](../api/dependency_graph.md) at this commit.

(probnum-decision)=
## Decision

Probabilistic numerics belongs in Core, one tier below everything that would use it, and most of its machinery already ships: gaussx has Gaussian conditioning, integrated-Wiener priors and Kalman filters; integrix has the quadrature rules, the ODE steppers and an `Integral` result that already carries an error estimate. What is missing is the step that turns a computation's evaluations into a posterior over its answer, and hands that posterior to the inference downstream.

| Method | Home | Built from | First user |
| --- | --- | --- | --- |
| ODE filter | integrix, a new `ode_filter` module | probdiffeq behind an extra; gaussx priors and filters as the fallback | sesmax and plumax time steps, whose step-size error becomes part of $\gmat{\Sigma}_\eta$ |
| Probabilistic linear solver (BayesCG) | gaussx, as a solver strategy | gaussx `conditional`, `CGSolver` | argminax `GaussNewtonCG`, and through it vardax `IncrementalFourDVar` |
| Bayesian quadrature | integrix, taking kernellib's kernels through a `kernels` extra | gaussx `conditional`; integrix `Integral` | radtrax band integrals |
| Bayesian optimisation | pyrox-gp | pyrox-gp GPs; argminax optimisers | calibrating a sesmax or plumax parameter |

Build the ODE filter and BayesCG first: each feeds an uncertainty that the stack's inference already needs and currently fakes, the model-error covariance and the unfinished 4D-Var solve. Bayesian quadrature needs the [tier change](#probnum-tiers) first: integrix above kernellib, with kernellib split into a Core package and a models package.

```text
Home in the stack        New piece                 First user, and what it gains
─────────────────        ─────────                 ─────────────────────────────
integrix (Core 2)   ──▶  ODE filter           ──▶  sesmax, plumax, DA cycles
                         wraps probdiffeq          step error becomes part of Σ_η

gaussx (Core 0)     ──▶  BayesCG              ──▶  argminax, then vardax
                         a solver strategy         Σ_m enters the analysis covariance

integrix + kernellib──▶  Bayesian quadrature  ──▶  radtrax band integrals
(Core 2 and 1)           kernel means, a rule      a channel value with its error

pyrox-gp (GeoML 3)  ──▶  Bayesian optimisation──▶  sesmax, plumax calibration
                         acquisition functions     chooses the next expensive run
                                                          │
                                                          ▼
                         GeoBench: the computation term of the error budget,
                         measured instead of assumed
```

## The problem

Most numerical methods in the stack return a number with no error bar, though each saw only a finite set of evaluations; the few that report an error (integrix's Gauss–Kronrod and quasi-Monte Carlo rules, adaptive step-size control) keep it to themselves rather than hand a distribution downstream.

| Unknown | What the method evaluates | Where it bites | Probabilistic method |
| --- | --- | --- | --- |
| an integral $F = \int_{\mathcal{S}} R(\lambda) L(\lambda) \mathrm{d}\lambda$ over a channel | the radiance $L$ at a few wavelengths, each a line-by-line run | radtrax band integrals: too few wavelengths, no warning | Bayesian quadrature |
| a solve $\mat{A} \delta\vect{x} = \vect{b}$ | products $\mat{A} \vect{s}_i$ along $m$ search directions | vardax incremental 4D-Var: CG capped at `max_cg_steps`, the rest silently treated as solved | BayesCG |
| a trajectory $\mathrm{d}\vect{x} / \mathrm{d}t = f(\vect{x}, t)$ | the vector field $f$ at each step | sesmax and plumax steps: step-size error never reaches $\gmat{\Sigma}_\eta$ | an ODE filter |
| an optimum $\mathrm{argmin}_{\gvect{\theta}} c(\gvect{\theta})$ | the cost $c$, each a full simulation | calibrating a drag coefficient or a dispersion parameter | Bayesian optimisation |

Here $\lambda$ is wavelength, $R$ a channel's spectral response, $\mathcal{S}$ its band, $\mat{A} \in \mathbb{R}^{D_x \times D_x}$ the Gauss–Newton Hessian of the 4D-Var cost, $\vect{b} \in \mathbb{R}^{D_x}$ the negative gradient, $\delta\vect{x}$ the increment, and $c$ a scalar cost.

The cost of leaving it out is in three places:

- **Error budgets.** GeoBench's error budget has a computation term that is assumed zero; it is never measured.
- **Downstream inference.** An analysis covariance that ignores an unfinished solve, or a model-error covariance tuned by hand, is overconfident in a way nobody can trace.
- **Effort.** Without an estimate of what is still unknown, there is no rule for where to evaluate next or when to stop.

The classical rules do not go away. Many are the posterior mean under a particular prior: the trapezoid rule under Brownian motion, conjugate gradients under the prior covariance $\mat{A}^{-1}$, Runge–Kutta-like steps under an integrated Wiener process. The probabilistic version keeps that mean and adds the variance.

## Today

The parts each method needs already ship, mostly in gaussx and integrix; what is missing is the assembly and two small pieces.

| Piece | Where | Role |
| --- | --- | --- |
| `IntegratedWienerSDE`, `MaternSDE`, `sde_autocovariance` | gaussx | the ODE filter's prior and its discretised transition |
| `kalman_filter`, `nonlinear_kalman_filter`, `rts_smoother` | gaussx | the ODE filter's predict, linearised update and smoother |
| `conditional`, `gaussian_log_prob` | gaussx | the conditioning behind BayesCG and Bayesian quadrature |
| `AbstractSolverStrategy`, `CGSolver`, `PreconditionedCGSolver` | gaussx | the solver interface BayesCG joins |
| `Integral`, `integrate`, `GaussKronrod`, `qmc`, `monte_carlo` | integrix | the quadrature result type, which already carries an error estimate |
| `run`, `AbstractStepper`, `DiffraxForwardModel`, `imex_stepsize_controller` | integrix | the steppers and forward models an ODE filter sits beside |
| `GaussNewtonCG` | argminax.solve | incremental 4D-Var's inner CG, capped at `max_cg_steps` |
| `IncrementalFourDVar`, `LaplaceCovariance`, `GaussNewtonHessian` | vardax | the analysis and its covariance, which take BayesCG's covariance |
| `ForwardModel` | pipekit-cycle | the protocol an ODE-filter forward model satisfies |
| kernels | kernellib | priors for Bayesian quadrature and optimisation |
| GP models | pyrox-gp | the surrogate for Bayesian optimisation |

:::{important} Missing
No kernel mean embedding ($\int k(\vect{x}, \vect{x}_n) \mathrm{d}\mu(\vect{x})$ against a measure $\mu$) anywhere, which Bayesian quadrature needs. No acquisition function (expected improvement, an upper confidence bound), which Bayesian optimisation needs. No probabilistic solver of any kind.
:::

## The components

All four methods are one pattern: a Gaussian prior on the unknown answer, the method's evaluations as exact linear or linearised observations of it, and Gaussian conditioning. They differ only in what the unknown is and what an evaluation observes.

| Method | Unknown | Prior | Each evaluation observes | Supplied by |
| --- | --- | --- | --- | --- |
| Bayesian quadrature | the integral $F$ | a GP on the integrand $f$, kernel $k$ | $f$ at a point | gaussx `conditional`; kernel means (missing) |
| BayesCG | the solution $\delta\vect{x}$ | $\mathcal{N}(\gvect{\mu}_0, \gmat{\Sigma}_0)$ | one projection $\vect{s}_i^\top \mat{A} \delta\vect{x} = \vect{s}_i^\top \vect{b}$ | gaussx `conditional`, `CGSolver` |
| ODE filter | the trajectory $\vect{x}(t)$ | an integrated Wiener process on $\vect{x}$ and its derivatives | the ODE's residual at a step, observed as zero | gaussx `IntegratedWienerSDE`, `nonlinear_kalman_filter`; or probdiffeq |
| Bayesian optimisation | the minimiser of $c$ | a GP on $c$ | $c$ at a point | pyrox-gp; acquisition (missing) |

**Bayesian quadrature.** With $N$ evaluations $\vect{f} \in \mathbb{R}^{N}$ at points $\lambda_n$, the kernel matrix $\mat{K} \in \mathbb{R}^{N \times N}$ and kernel means $\vect{z} \in \mathbb{R}^{N}$ with $z_n = \int k(\lambda, \lambda_n) \mathrm{d}\lambda$, the integral is Gaussian with

$$
\mathbb{E}[F \mid \vect{f}] = \vect{z}^\top \mat{K}^{-1} \vect{f}, \ \ \ \ \mathbb{V}[F \mid \vect{f}] = \int \int k(\lambda, \lambda') \mathrm{d}\lambda \mathrm{d}\lambda' - \vect{z}^\top \mat{K}^{-1} \vect{z}.
$$

**BayesCG.** After $m$ iterations with search directions $\mat{S} \in \mathbb{R}^{D_x \times m}$, conditioning gives

$$
\gvect{\mu}_m = \gvect{\mu}_0 + \gmat{\Sigma}_0 \mat{A} \mat{S} (\mat{S}^\top \mat{A} \gmat{\Sigma}_0 \mat{A} \mat{S})^{-1} \mat{S}^\top (\vect{b} - \mat{A} \gvect{\mu}_0),
$$

$$
\gmat{\Sigma}_m = \gmat{\Sigma}_0 - \gmat{\Sigma}_0 \mat{A} \mat{S} (\mat{S}^\top \mat{A} \gmat{\Sigma}_0 \mat{A} \mat{S})^{-1} \mat{S}^\top \mat{A} \gmat{\Sigma}_0.
$$

With $\gmat{\Sigma}_0 = \mat{A}^{-1}$ the mean is exactly the CG iterate [@cockayne2019bayescg], but that $\gmat{\Sigma}_0$ cannot be formed; a usable covariance needs another prior ([risks](#probnum-risks)).

**ODE filter.** The state $\vect{X}(t) \in \mathbb{R}^{(q+1) D_x}$ stacks $\vect{x}$ and its first $q$ derivatives. A step predicts $\vect{X}_k$ from the prior, then conditions on the ODE's residual, observed as zero:

$$
\vect{r}_k = \dot{\vect{x}}(t_k) - f(\vect{x}(t_k), t_k), \ \ \ \ \vect{r}_k = \vect{0} \ \text{observed}.
$$

The mean tracks a Runge–Kutta-like solver; the covariance $\gmat{\Sigma}_{x,k}$ grows with the step size and the curvature of $f$, and is the solver's error as a distribution.

## Where each piece goes

Each method goes in the lowest repository that may hold all of its parts. Edges point down across layers, and within a layer a repository imports only lower tiers. In Core today gaussx, functax and pipekit are tier 0 and argminax and integrix tier 1; kernellib is GeoML tier 1, and pyrox and vardax GeoML tier 3. So nothing in Core may hold a GP, and integrix may not import kernellib until kernellib's kernels rank below it ([the tier change](#probnum-tiers)).

| Component | Options | Recommendation | Why |
| --- | --- | --- | --- |
| ODE filter | (a) integrix wraps probdiffeq behind an extra; (b) integrix builds it on gaussx; (c) a new package | (a) now, (b) when the filter needs gaussx's structured operators | probdiffeq is a maintained MIT JAX library with calibration, step-size adaptation and smoothers; (b) gives one Kalman implementation but rebuilds all of that; (c) adds a repository for one module |
| BayesCG | (a) gaussx, beside `CGSolver`; (b) argminax, inside `GaussNewtonCG` | (a) | it is linear algebra with a covariance; argminax and vardax take it through the solver-strategy interface they already use |
| Bayesian quadrature | (a) integrix imports kernellib's kernels, once they rank below it; (b) a rule in integrix that takes arrays, with kernel means in kernellib; (c) all in kernellib | (a) | integrix owns integration and kernellib owns kernels, so integration with a kernel is integrix's; (b) keeps them apart only by plumbing every caller repeats; (c) needs adaptive quadrature in kernellib, which may not import integrix |
| Bayesian optimisation | (a) pyrox-gp; (b) a module in kernellib; (c) argminax | (a) | it needs a GP posterior and an optimiser; pyrox may import both kernellib and argminax, while argminax may import neither GP |

Two smaller pieces land with them: kernel mean embeddings, with closed forms in kernellib for the stationary kernels against uniform and Gaussian measures and the numerical general case in integrix; and acquisition functions in pyrox-gp.

(probnum-tiers)=
### The tier change: integrix above kernellib

Put kernellib's kernels in Core tier 1 and move integrix to Core tier 2; then integrix may import the kernels, and the kernels may never import integrix. The reason is the one integrix already follows: it sits above the libraries that describe what it integrates, functax for functions and gaussx for Gaussians, and kernels are a third such object. kernellib's code already behaves like a Core library: it imports only functax and gaussx. Nothing in Core imports integrix, and every repository that imports either one sits higher (plumax, sesmax, vardax, pyrox, manipy, gridax, tracerax), so no edge breaks.

| Package | Today | Proposed | Imports in the stack |
| --- | --- | --- | --- |
| gaussx, functax, pipekit | Core 0 | Core 0 | — |
| argminax | Core 1 | Core 1 | gaussx |
| kernellib (the core) | GeoML 1 | Core 1 | functax, gaussx |
| integrix | Core 1 | Core 2 | functax, gaussx; kernellib behind a `kernels` extra |
| kernellib-models (new) | — | GeoML 1 | kernellib, integrix, argminax, gaussx |

- **One direction only.** Anything kernellib's core would need from integrix goes into integrix or into kernellib-models instead; `tests/test_dependency_graph.py` fails on the reverse edge.
- **An optional edge.** The import sits behind `integrix[kernels]`, lazily, so base integrix stays light and the GeoNumerics environment installs no kernellib unless asked.
- **A longer upgrade chain.** gaussx → kernellib → integrix → sesmax, plumax, vardax: a breaking change in kernellib's core now reaches the models through integrix, so kernellib's deprecation-first rule matters more.

### Splitting kernellib: a core and a models package

Split kernellib along a boundary its code already obeys, and the one-way rule binds only the part with no reason to break it. kernellib's own `AGENTS.md` layers its code $0 \to 1 \to 2$: layers 0 and 1 are the functional kernels, kernel classes, derivatives, operators, features, heuristics and graphs; layer 2 is the estimators, dependence measures, decompositions and density, plus the scikit-learn adapters, and imports layers 0 and 1 but never the reverse.

gauss_flows already works this way: its maps package sits in Core tier 1 through `PACKAGE_LAYERS` in `scripts/dependency_graph.py`, while gauss-flows-models keeps the repository's GeoML tier ([#350](https://github.com/jejjohnson/geostack/pull/350), [#351](https://github.com/jejjohnson/geostack/pull/351)). kernellib's core is one more entry there, `"kernellib": {"kernellib": ("core", 1)}`, with kernellib-models keeping GeoML tier 1, and integrix moves to tier 2 in `TIERS`.

| Package | Holds | Rank | May import |
| --- | --- | --- | --- |
| `kernellib` (the core) | layers 0 and 1: kernels, operators, features, derivatives, graphs, `kernellib.functional` | Core 1 | functax, gaussx |
| `kernellib-models`, imported as `kernellib_models` | layer 2 and `kernellib.sklearn`: KRR, Falkon, EigenPro, HSIC, CKA, MMD, kernel PCA, eigenmaps, kernel density | GeoML 1 | the core, integrix, argminax, gaussx, pipekit-train |

What it buys:

- **The core never needs integrix.** Its integrals use fixed functax rules; the integrals the estimators want (a kernel density estimate normalised numerically for any kernel, MMD against a distribution rather than samples, kernel-quadrature estimators) move with them into kernellib-models, which may import integrix.
- **Core stays small.** Estimator changes and scikit-learn stay out of Core, so integrix's dependents see only kernel changes.
- **Kernels and estimators sit on their own shelves.** Kernels describe; estimators learn.

Only one downstream library notices:

| Downstream | Imports | Needs |
| --- | --- | --- |
| pyrox (gp, lgm) | kernels, graphs, `structure_matrix`, `graph_null_space`, `funk_hecke_coefficients`, `derivative_inputs` | the core |
| plumax | `kernellib.functional.matern_kernel` | the core |
| manipy (GeoML tier 2) | kernels, graphs, `knn_graph`, `LaplacianEigenmaps`, `SchrodingerEigenmaps` | the core and kernellib-models |

:::{warning} A hard move, not a deprecation
A shim in `kernellib` that lazily imports `kernellib_models` and warns would be an upward edge: the dependency test counts lazy imports, and its `KNOWN` list may only shrink. So `kernellib.KRR` and the other moved names raise an error naming their new home, in one coordinated pair of PRs with manipy. That bends kernellib's deprecation-first rule, and its release notes should say so.
:::

### Which integrals go where

Kernels need integrals too, and kernellib already computes two: the Funk–Hecke spectrum of a kernel on the sphere, $a_l = 2\pi \int_{-1}^{1} k(t) P_l(t) \mathrm{d}t$ with $P_l$ the Legendre polynomial of degree $l$, by Gauss–Legendre with 256 nodes (its spherical-harmonic and Slepian features); and the Bessel function $K_\nu$ in the Matérn kernel, by the trapezoid rule in log space. Both take their nodes from `functax.quad`, which holds quadrature rules as data and sits below both libraries, so the split has three levels.

```text
integrix (Core 2)         integrals taken WITH a kernel
                          a tolerance, an error estimate, a choice of rule
                          Bayesian quadrature · footprints · Nyström · rule error as MMD
     │ imports (kernels extra)              │ rules
     ▼                                      │
kernellib (Core 1)        integrals that DEFINE a kernel
                          a fixed rule at a fixed accuracy, every call
                          Funk–Hecke spectra · Bessel K_ν · closed-form kernel means
     │ rules                                │
     ▼                                      ▼
functax.quad (Core 0)     rules as data: nodes and weights
                          Gauss–Legendre, Clenshaw–Curtis, trapezoid, Simpson, sphere rules

kernellib ──✗──▶ integrix   never: the dependency-graph test refuses it
```

The test for a new integral: if it is part of the kernel's own definition, needed every time the kernel is evaluated at an accuracy fixed in advance, it stays in kernellib with a functax rule; if something is integrated against a kernel and the answer needs a tolerance, an error estimate or a choice of rule, it goes in integrix.

Four cases at the line:

- **Kernels over regions.** The covariance of two footprint averages, $k(A, B) = \int_A \int_B k(\vect{s}, \vect{s}') \mathrm{d}\vect{s} \mathrm{d}\vect{s}' / (\vert A \vert \vert B \vert)$, is a kernel defined by an integral over arbitrary shapes. Closed forms (a squared-exponential kernel over boxes, through the error function) go in kernellib as a fast path; the general case goes in integrix as a subclass of kernellib's `AbstractKernel`. It is also the footprint-aware observation operator the stack lacks, so it is the case to settle first.
- **The spectral density of a product of kernels** is a convolution of their densities. kernellib does not need it, since random features draw a product's frequencies by adding draws; evaluating the density would go in integrix.
- **Kernel means:** closed forms in kernellib, numerical ones in integrix.
- **A kernel density estimate's normalising constant:** closed form for the standard kernels, so it stays in kernellib's core; a numerical one goes in kernellib-models.

## Proposed API

Each method returns the classical answer as its mean and adds a covariance. The names are proposals; the markers follow the [overview examples](../overview_examples.md#ex-markers), and `today*` marks a name that ships with an argument that is proposed.

**ODE filter**, in integrix, wrapping probdiffeq:

```python
import integrix as ix

# Shapes: D_x = state size; K = 400 steps; q = 2 derivatives in the prior

# proposed (step 1)
# X(t) = [x, ẋ, ẍ],  dX = F_c X dt + L_c db
solver = ix.ode_filter.ODEFilter(num_derivatives=2, backend="probdiffeq")

# proposed (step 1)
# r_k = ẋ(t_k) − f(x(t_k), t_k), observed as 0
solution = solver.solve(vector_field, x0, t0=0.0, t1=10.0, dt=0.025)
# solution.mean                                         # (K, D_x)
# solution.marginal_variance                            # (K, D_x)
```

**BayesCG**, in gaussx, consumed by argminax and vardax:

```python
import argminax
import gaussx as gx
import vardax as vdx

# Shapes: D_x = state size; m = 20 CG steps

# proposed (step 2)
# μ_m, Σ_m from the projections Sᵀ A δx = Sᵀ b
strategy = gx.BayesCGSolver(max_steps=20, prior="krylov")

# today* (argminax.solve)
solver = argminax.solve.GaussNewtonCG(linear_solver=strategy)

# today* (vardax)
# Σ_(x|y) ≈ (Gauss–Newton Hessian)⁻¹ + Σ_m
analysis = vdx.IncrementalFourDVar(prior, obs_op, obs_error, solver=solver)
```

**Bayesian quadrature**, in integrix, taking a kernellib kernel through the `kernels` extra:

```python
import integrix as ix
import kernellib as kl

# Shapes: N = 12 wavelengths

# today (kernellib)
kernel = kl.Matern(nu=2.5, lengthscale=8.0, variance=1.0)

# proposed (step 5)
# z_n = ∫ k(λ, λ_n) dμ(λ): kernellib's closed form, else quadrature
means = ix.kernels.kernel_mean(kernel, measure=ix.Uniform(lo, hi), points=wavelengths)

# proposed (step 5)
# 𝔼[F | f] = zᵀ K⁻¹ f,  𝕍[F | f] = ∫∫ k − zᵀ K⁻¹ z
band = ix.kernels.bayes_quad(kernel, values, points=wavelengths, means=means)
# band.value, band.variance                              # (), ()

# proposed (step 5)
# e(w) = ‖μ − Σ w_n δ_{λ_n}‖ in the kernel's space: the MMD of the rule
worst_case = ix.kernels.rule_error(kernel, ix.Uniform(lo, hi), rule)  # ()
```

**Bayesian optimisation**, in pyrox-gp:

```python
import pyrox_gp

# Shapes: D_θ = 1 parameter; 8 runs

# proposed (step 6)
# θ_next = argmax_θ EI(θ), the expected improvement under the GP on c
loop = pyrox_gp.bayesopt.Loop(
    kernel, acquisition="expected_improvement", bounds=(0.0, 1e-3)
)
result = loop.run(cost, n_runs=8, key=key)
```

## How the rest of the stack uses it

Five consumers take a covariance they now assume to be zero or tune by hand; each opts in, and the classical path stays the default until a method's calibration check passes.

| Consumer | Takes | What changes | Edge it uses |
| --- | --- | --- | --- |
| vardax `IncrementalFourDVar` | BayesCG's $\gmat{\Sigma}_m$ at each outer loop | the analysis covariance includes what the capped CG left unsolved | vardax → argminax → gaussx (exist) |
| pipekit-cycle DA cycles | an ODE-filter forward model with a covariance per step | the step-size part of $\gmat{\Sigma}_\eta$ is computed, not tuned | a structural `ForwardModel`; no new import |
| sesmax, plumax | the ODE filter as an integrator option | a run reports where its time stepping is unresolved | sesmax, plumax → integrix (both exist) |
| radtrax band integrals | Bayesian quadrature over wavelength | a channel value carries the error of its spectral sampling, and the next line-by-line run goes where it shrinks it most | radtrax → integrix (new, allowed) |
| GeoBench | all of the above | the computation term of the error budget is measured, so the remaining terms are not overstated | geobench-suites → the libraries, through extras |

## Build order

Six steps, each gated on a closed-form oracle or a calibration check; a step that fails its calibration gate ships nothing to a consumer. Calibration means the true error, measured against the posterior's spread, behaves like a draw from it: over many runs the normalised error $(\text{truth} - \text{mean}) / \text{std}$ is close to $\mathcal{N}(0, 1)$, and the 95% interval covers the truth within the bound its sampling distribution allows.

1. **ODE filter in integrix**, behind a `probdiffeq` extra.
    - Oracle: a linear ODE $\mathrm{d}\vect{x} / \mathrm{d}t = \mat{F} \vect{x}$, solved exactly by $\exp(\mat{F} t) \vect{x}_0$; the mean converges at the order of the prior.
    - Calibration: normalised errors over steps and seeds, on the linear ODE and on Lorenz-63 against a fine-step reference.
2. **BayesCG in gaussx**, as a solver strategy.
    - Oracle: with $\gmat{\Sigma}_0 = \mat{A}^{-1}$ on small dense systems, the mean equals the CG iterates to round-off; at $m = D_x$ the covariance is zero.
    - Calibration: with the usable prior, the error in the $\gmat{\Sigma}_m$ metric over random SPD systems follows a $\chi^2$ with $D_x$ degrees of freedom.
3. **Wiring, opt-in.** argminax `GaussNewtonCG` takes a strategy; vardax adds $\gmat{\Sigma}_m$ to its analysis covariance behind a flag; pipekit-cycle takes the ODE filter's covariance as part of $\gmat{\Sigma}_\eta$.
    - Gate: on GeoBench's exact-oracle cards (`cal.lgss`, `cal.l63`), analysis coverage holds or improves, and no default result changes.
4. **The split and the tier change, in one migration.** Make kernellib a uv workspace and move layer 2 and `kernellib.sklearn` into kernellib-models; put the core in Core tier 1 through `PACKAGE_LAYERS`, as gauss_flows does; move integrix to Core tier 2 in `TIERS`; move manipy's two imports; add the `integrix[kernels]` extra; regenerate the dependency-graph page, the README diagram and the capability indexes; update the layer lists in `AGENTS.md`.
    - Gate: `tests/test_dependency_graph.py` passes with no new entry in `KNOWN`; pyrox and plumax pass unchanged; every environment that installs integrix without the extra installs no kernellib.
5. **Integration with kernels in integrix**: kernel means, Bayesian quadrature, a rule's worst-case error; closed-form kernel means in kernellib.
    - Oracle: kernel means match adaptive quadrature to $10^{-10}$; under a Brownian-motion kernel the posterior mean equals the trapezoid rule; a rule's worst-case error matches kernellib's `mmd_squared` between samples of the measure and the weighted nodes, in the limit.
    - Calibration: coverage on integrals of random draws from the prior; then one radtrax band integral as a pilot.
6. **Bayesian optimisation in pyrox-gp.**
    - Oracle: the minimiser of a known test function within a fixed budget of runs.
    - Gate: lower regret than random search at the same budget, over seeds.

## Alternatives considered

| Alternative | Status | Verdict |
| --- | --- | --- |
| [probdiffeq](https://pypi.org/project/probdiffeq/) | JAX, MIT, version 0.9.2 (June 2026); integrated-Wiener and Ornstein–Uhlenbeck priors, filters and smoothers, calibration, step-size adaptation | **Adopt, wrapped.** integrix exposes it behind an extra and its own result type, so a later switch to gaussx changes no consumer; the cost is a second Kalman implementation in the environment |
| [ProbNum](https://pypi.org/project/probnum/) | linear solvers, quadrature, ODE solvers and filters; last release 0.1.25 (April 2023), beta | **Reject.** No release in over three years, and not built on JAX |
| A new package for all four methods | — | **Reject.** It would import gaussx, integrix, kernellib and pyrox, so it could only sit in GeoML, above the Core repositories that should own the solver and the quadrature |
| Do nothing | — | **Reject.** The model-error covariance stays tuned by hand, the capped 4D-Var solve stays invisible in the analysis covariance, and GeoBench's computation term stays assumed |

(probnum-risks)=
## Risks and open questions

The largest risk is an error bar that is confidently wrong: every method here is only as calibrated as its prior, which is why each step is gated on a calibration check before any consumer sees it.

- **BayesCG's prior.** $\gmat{\Sigma}_0 = \mat{A}^{-1}$ reproduces CG but cannot be formed. A Krylov-subspace prior estimated from a few extra iterations is the published route; the 4D-Var's own prior covariance $\gmat{\Sigma}_x$ is the alternative. Which one is calibrated on vardax's problems is the first experiment of step 2.
- **Scale.** A dense covariance over a sesmax state ($10^5$ to $10^6$ values) is impossible; the ODE filter needs a diagonal or isotropic covariance there. Whether probdiffeq's covariance forms fit sesmax's states is the first thing step 1 tests.
- **What the covariance covers.** The ODE filter's covariance is the time-stepping error only, not the model's structural error; $\gmat{\Sigma}_\eta$ must still carry the rest, and a consumer that replaces $\gmat{\Sigma}_\eta$ with it is overconfident.
- **When it pays.** Bayesian quadrature and optimisation pay off only when each evaluation is expensive. A radtrax band sampled on a dense line-by-line grid does not need them; the pilot in step 5 should pick a band where it is not.
- **Adaptive accuracy inside kernellib's core.** A later wish for, say, a Funk–Hecke spectrum to a tolerance is answered by a better fixed rule from functax, or by moving that feature into integrix or kernellib-models.

Decisions asked of the reader:

1. **ODE filters:** wrap probdiffeq, or build on gaussx so the stack has one Kalman implementation?
2. **Result type:** extend integrix's `Integral` with a variance, or add one shared "answer with a posterior" type in gaussx?
3. **Default:** does BayesCG's covariance enter vardax's analysis covariance by default once it passes its gates, or behind a flag?
4. **Tiers:** split kernellib into a core (Core tier 1) and kernellib-models (GeoML tier 1), and rank integrix Core tier 2, so integrix may import the kernels and the models may import integrix? Kernels over regions are the case to test it against first.

Sources: [probdiffeq](https://pypi.org/project/probdiffeq/) and [ProbNum](https://pypi.org/project/probnum/) on PyPI, read 1 December 2026; BayesCG after {cite:t}`cockayne2019bayescg`; the capability indexes, the dependency graph and the submodules at this commit.
