---
title: "integrix: the tutorial master list"
subtitle: "GeoStack · library tutorials · 8 December 2026"
short_title: "integrix"
description: "integrix's whole tutorial series, from an integral as a weighted sum to time stepping, integral equations and gradients through long marches: 55 notebooks in 17 parts, in a quadrature track, a march track and the hybrids where they meet, with what is owned elsewhere and what is missing."
label: "tutorials-integrix"
date: "2026-12-08"
keywords: ["tutorials", "integrix", "quadrature", "running integrals", "adaptive quadrature", "Monte Carlo", "Bayesian quadrature", "time stepping", "Runge–Kutta", "integral equations", "adjoints"]
---

+++ {"part": "abstract"}

Every integral the stack computes, a column amount, a band radiance, the mass of a plume, an expectation or the state of a model after ten days of stepping, is one object, an integral against a measure, replaced by a weighted sum over nodes.
This page is integrix's whole curriculum, built on that one sum.
It runs in two tracks: a quadrature track (Parts 0 to 6, 27 notebooks), where the integrand can be evaluated anywhere and the sum is taken once, and a march track (Parts 7 to 11, 15 notebooks), where the integrand depends on the solution and the sum is taken one step at a time.
The hybrids (Parts 12 to 16, 13 notebooks) are integral equations, gradients through both tracks, neural differential equations and one scene that uses every module.
Two parts were placed earlier by the variational and fields pages; they keep their content and appear here as stubs.

+++

The source is the library itself: integrix `origin/main` at `9617237` (6 December 2026, version 0.0.18), its README, the public names of its nine modules (`rule`, `scan`, `march`, `adapt`, `adjoint`, `expect`, `operator`, `green` and the top level), the guide, the thirteen chapters of the mathematical reference and the one docs notebook.
No master list covers integrix as a whole, so most rows have no ID; the ones that do carry the prefix of the list they come from, such as `[GP 10.14]`.

Status marks (port, new, exists, missing) are defined on [the map](#library-tutorials).
The source codes are Q for the guide (`docs/guide/`), T for the mathematical reference (`docs/theory/`) and N for the docs notebooks (`docs/notebooks/`).
A new row names the chapter of the mathematical reference it is drawn from: the chapter derives the result, and the notebook runs it, checks it against a closed form and extends it.

Ownership notes.

- integrix owns every procedure that sums, scans, adapts, marches or samples with a rule. The rules themselves, nodes and weights on intervals, cells, curves and the sphere, are functax's (`functax.quad`), so every notebook builds its rule with functax and links to [functax Part 7](#tutorials-functax-7).
- The single-step steppers of `integrix.march` subclass diffrax's solvers, the implicit stage of an IMEX step is an optimistix Newton solve with a lineax GMRES inside, and the Gaussian filter of `ODEFilter` comes from gaussx-infer. diffrax, optimistix and lineax are not stack libraries, so they are named in the notebooks and never linked as tutorials.
- Gaussian expectations with a closed rule (Gauss–Hermite, unscented, sigma points) are gaussx-infer's; integrix's `kernel_expectations` takes one of its integrators. The GP page lists integrix as the owner of Ψ-statistics and kernel expectations [GP 10.6, 10.8] and of Bayesian quadrature [GP 10.14], which are Part 6 here.
- Stencils, spatial derivatives and the right-hand sides of ocean and atmosphere models are gridax's, finitevolX's and spectraldiffx's. The march track writes its tendencies by hand on small grids, so that what is taught is the stepping.
- Parts 14 and 15 were placed by [the variational page](#tutorials-var-integrix-14) and [the fields page](#tutorials-nf-integrix-15); their tables stay there.

(tutorials-integrix-frame)=
## One integral, three operations

An integrand $f$ over a domain $\Omega$ (a height, a wavelength, a time, a pixel or a draw from a distribution), integrated against a measure $\mu$, is replaced by a rule,

$$
I[f] = \int_\Omega f(\vect{s}) \mathrm{d}\mu(\vect{s}) \approx \sum_{n=1}^{N} w_n f(\vect{s}_n)
$$ (eq-integrix-one-integral)

where $\vect{s}_n \in \Omega$ are the nodes, $w_n$ the weights and $f: \Omega \to \mathbb{R}^{D_f}$ is batched over $D_f$ entries.
The measure goes into the weights: a length, a cell area, a spectral response or a probability.
Each step of the curriculum changes one thing in this sum.

| Step | What changes | Examples | Part |
| --- | --- | --- | --- |
| A sum | the whole sum, one number | trapezoid, Gauss–Legendre, cell areas | Parts 0–1 |
| A scan | the sum kept up to every node | optical depth, cumulative mass | Part 2 |
| Adapt | the nodes chosen by an error estimate | Gauss–Kronrod, tanh–sinh, Romberg | Part 3 |
| Expect | μ a probability; nodes drawn or kernel-weighted | Monte Carlo, QMC, importance, Bayesian quadrature | Parts 4–6 |
| A march | f depends on the solution, one step at a time | Runge–Kutta, Adams–Bashforth, IMEX, semi-Lagrangian | Parts 7–11 |
| An operator | a free variable outside, the unknown inside | Green's functions, Fredholm, Volterra | Part 12 |
| Differentiate | gradients back through any of the above | weights, reversed scans, checkpointed marches | Parts 13–14 |

After Part 1 the curriculum splits into two tracks that answer different questions, and the hybrids combine them.

| | Quadrature track | March track |
| --- | --- | --- |
| The integrand | known, evaluated at any node | depends on the unknown solution |
| The nodes | all at once, in any order | one step at a time, in order |
| The output | one number, or the integral to every node | the state at every step |
| The error | of the rule, by refinement or a second rule | local per step, accumulated, and stability |
| Typical geoscience job | column amounts, band radiances, plume mass, expectations | an ocean column warmed, a plume advected |

The quadrature track (Parts 0 to 6) sums an integrand it can evaluate, and refines, scans or samples that sum.
The march track (Parts 7 to 11) integrates an ODE, whose integrand is the right-hand side at a state the earlier stages built: a Runge–Kutta step is a rule on $[t_k, t_k + h]$ with the nodes $t_k + c_i h$ and the weights $h b_i$ of its Butcher tableau, stepped one node at a time where a rule is summed in one pass.
The hybrids (Parts 12 to 16) are where the tracks meet: an integral equation has the unknown inside a rule, a causal one (Volterra) is a march written as an integral, and a gradient runs backwards through a rule, a scan or a march as their adjoint.

**Why one sum.** A band radiance, the mass of a plume and the state after a forecast look like three numerical subjects, and each library of the stack used to write its own. Written as [](#eq-integrix-one-integral), they share their weights, their error analysis and their adjoint: the gradient of a rule with respect to its samples is its weights, the adjoint of a running integral is a reversed running integral, and the adjoint of a march is a backward march.

**Global and local.** A global rule (Gauss–Legendre, Clenshaw–Curtis) converges spectrally on a field smooth on the whole domain, and a local rule (composite trapezoid or Simpson) converges algebraically everywhere and keeps its error near a kink. The same split returns in the march track (one high-order step against many low-order ones) and in many dimensions (quasi-Monte Carlo against Monte Carlo), so Part 0 teaches it once.

(tutorials-integrix-quadrature)=
## Track A · Quadrature: an integrand you can evaluate (27 notebooks)

(tutorials-integrix-0)=
### Part 0 · An integral is a weighted sum (integrix)

A column amount, a band radiance and the mass of a plume are integrals against different measures, and each becomes a dot product of weights with samples; the part builds that sum from the definition, shows where the weights come from and what they get exactly right, and why a global rule and a local one converge so differently.

**Key equations**
- An integral against a measure: $I[f] = \int_\Omega f(\vect{s}) \mathrm{d}\mu(\vect{s})$, with $\mu$ a length, an area, a spectral response or a probability
- A rule as a dot product: $\hat{I}_N[f] = \sum_{n=1}^{N} w_n f(\vect{s}_n) = \vect{w}^\top \vect{f}$, with error $E_N[f] = I[f] - \hat{I}_N[f]$
- Global against local: $\vert E_N[f] \vert = O(\rho^{-2N})$ for an $N$-point Gauss rule on an analytic integrand, and $E_N[f] = -\frac{(b - a) h^2}{12} f''(\xi)$ for the composite trapezoid rule
- A read-out's rule: $\vect{w}_{\mathrm{source}} = \mat{H}^\top \vect{w}_{\mathrm{target}}$, so a target rule integrates the source samples

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | One integral, five forms: columns, bands, plumes, depths and draws | — | new, from T `01_integral`, on `rule.integrate`, `Integral` | a measure μ, samples of a function, five geoscience integrals as one form |
| 01 | Global and local rules on a smooth field and a kinked one | — | exists N `theory_convergence` | spectral against algebraic convergence, a node on the kink |
| 02 | Integrating a basis expansion and a read-out | — | new, from T `04_bases_and_stencils`, on `rule.integrate` | integrals of basis functions, Hᵀ carries a rule between grids |

**Note on 01.** Where the weights come from (the moment equations, the degree of exactness and positive weights against noise) is functax's, in [functax Part 7.00](#tutorials-functax-7), which takes T `02_weighted_summation` as its source; this notebook takes the rules as given and measures how their error falls. It also holds the trapezoid rule on a circle of longitude from T `03_global_and_local`, where a local rule is spectral because the integrand is periodic.

**Links out.**
- functax Part 0.03 Differentiating and integrating a field, on [the fields page](#tutorials-nf-functax-0), for the rules as data.
- functax Part 1.01 Least squares, Galerkin projection and how many basis functions, on [the fields page](#tutorials-nf-functax-1), for the coefficients whose integrals 02 takes.
- [functax Part 7](#tutorials-functax-7) Integrate: quadrature rules as data, for the nodes and weights and their degree of exactness.

(tutorials-integrix-1)=
### Part 1 · Rules in practice: axes, masks, means and precision (integrix)

Real integrals run over several axes at once, over a domain cut by land, clouds or a plume mask, against a spectral response, and in the precision a model file is stored in; the part teaches the calling convention of `rule.integrate` and the choices behind each argument.

**Key equations**
- A tensor rule: $\hat{I} = \sum_{i,j} w^{(\varphi)}_i w^{(\vartheta)}_j f(\varphi_i, \vartheta_j)$, batched over every other axis
- A mask is a choice of domain: $\hat{I}_{\mathcal{B}} = \sum_n m_n w_n f_n$ with $m_n \in \{0, 1\}$
- Weighted mean of a band: $\bar{L}_b = \sum_n w_n R_b(\lambda_n) L(\lambda_n) / \sum_n w_n R_b(\lambda_n)$ for a spectral response $R_b$
- Cell areas on the sphere: $w_{jk} = R^2 (\sin\varphi_{j+1/2} - \sin\varphi_{j-1/2}) \Delta\vartheta$
- Integrated mass enhancement: $\mathrm{IME} = \sum_{n \in P} \Omega_n \Delta A_n$ over the plume mask $P$
- Log-space sum: $\log \hat{I} = \mathrm{logsumexp}_n (\log w_n + \log f_n)$, finite when every $f_n$ underflows

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | The calling convention: axes, batches, masks and NaNs | — | exists Q `quickstart` (part) | `axis=`, `where=`, `nan_policy=`, an integrand evaluated at the nodes |
| 01 | Rules over several axes: a global mean on a latitude–longitude grid | — | new, from T `05_rules`, on `integrate` with a tuple of rules | tensor rules, unweighted against area-weighted against Gauss |
| 02 | Weighted means: band radiances through a spectral response | — | new, from T `05_rules`, on `weighted_mean` | one rule for both sums, three bands over one line |
| 03 | Spatial integrals: plume mass, cross-sectional flux and a column | — | exists Q `spatial_integrals` | IME with clouds, strip and sampled flux, a column that propagates NaN |
| 04 | Volumes on a model grid and budgets that close | — | new, from T `12_spatial`, on `integrate` with `where=` | ocean heat content in a basin, local conservation against a global budget, areas on the sphere |
| 05 | Summing in single precision and in log space | — | new, from T `11_precision`, on `integrate`, `log_integrate` | pairwise summation, cancellation, a condition number, log-sum-exp |

**Note on 04.** The cell areas and the polyline of the flux are functax's (`quad.cell_area`, `quad.sphere_latlon`, `quad.polyline`).

**Links out.**
- functax Part 0.03 Differentiating and integrating a field, on [the fields page](#tutorials-nf-functax-0), for cell-area and spherical rules.
- functax Part 0.04 Moving a field between grids, on [the fields page](#tutorials-nf-functax-0), for conservative regridding, which is a rule per target cell.
- gridax and finitevolX (no numbered series yet), for the stencils whose tendencies 04 integrates.

(tutorials-integrix-2)=
### Part 2 · Running integrals (integrix)

Optical depth to every level and cumulative mass along a transect need the integral up to every node, not only the total; a running integral is a prefix sum of strips, taken from either end, and an associative scan computes it in logarithmic depth.

**Key equations**
- Running trapezoid integral: $F_k = F_{k-1} + \frac{1}{2} (s_k - s_{k-1}) (f_{k-1} + f_k)$ with $F_1 = 0$
- From the far end: $\tau(z_n) = \int_{z_n}^{z_{\mathrm{top}}} \beta(z) \mathrm{d}z$, and the transmittance $\mathcal{T}(z_n) = e^{-\tau(z_n)}$
- Associative scan: the prefix sums of $N$ increments in depth $O(\log N)$ instead of $N$ sequential additions

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Optical depth from the top of the atmosphere | — | new, from T `06_scans`, on `scan.cumulative` | forward and reversed running integrals, transmittance, the total as the last entry |
| 01 | Associative scans: a running integral in logarithmic depth | — | new, from T `06_scans`, on `scan.cumulative` | prefix sums, `jax.lax.associative_scan` against a loop, round-off of a long scan |

**Note on 00.** The running integral to a tolerance, `cumulative_adaptive`, is Part 3.04; the adjoint of a scan is Part 13.00.

(tutorials-integrix-3)=
### Part 3 · Adaptive quadrature (integrix)

A narrow absorption line, an endpoint singularity and an infinite limit defeat a fixed rule; an adaptive rule pairs two rules to estimate its own error and refines until a tolerance is met, and under `jit` it reports whether it got there instead of raising.

**Key equations**
- Tolerance: $\vert E_N[f] \vert \le \max(\epsilon_{\mathrm{abs}}, \epsilon_{\mathrm{rel}} \vert \hat{I}_N[f] \vert)$
- Gauss–Kronrod error estimate: $\hat{E} \approx \vert K_{15}[f] - G_7[f] \vert$ on each subinterval, the worst one split first
- Tanh–sinh map: $s = \tanh(\frac{\pi}{2} \sinh u)$, which sends the ends of $[-1, 1]$ to $u = \pm\infty$ with doubly exponential decay
- Romberg: $R_{k,j} = R_{k,j-1} + (R_{k,j-1} - R_{k-1,j-1}) / (4^j - 1)$, Richardson extrapolation of the trapezoid rule
- Running integral to a tolerance: $F_k = \sum_{j \le k} \int_{s_{j-1}}^{s_j} f(s) \mathrm{d}s$, each interval adaptive, then prefix-summed

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Two rules, one error estimate: Gauss–Kronrod on a narrow line | — | new, from T `08_adaptivity`, on `GaussKronrod`, `Integral` | embedded rules, local estimates against a global tolerance, `error` and `converged` |
| 01 | Endpoint singularities and infinite limits: tanh–sinh | — | new, from T `08_adaptivity`, T `10_expectations`, on `TanhSinh` | the double-exponential map, ∫ s^(−1/2), an integral to infinity |
| 02 | Romberg: Richardson extrapolation and when it stalls | — | new, from T `08_adaptivity`, on `Romberg` | the Euler–Maclaurin series, smooth integrands only, `converged=False` |
| 03 | Adaptivity under `jit`, and its gradient | — | new, from T `08_adaptivity`, on `GaussKronrod` | fixed shapes, no exceptions, autodiff through the final rule against finite differences |
| 04 | Running integrals to a tolerance | — | new, on `cumulative_adaptive` | one adaptive integral per interval, prefix-summed |

**Note on 02.** The README's gallery (`docs/assets/readme/figures.py`) measures the three rules on a singularity and a peak over 72 runs; 02 reproduces it at a smaller size.

(tutorials-integrix-4)=
### Part 4 · Expectations by sampling (integrix)

When the measure is a probability and the domain has many dimensions, the nodes are drawn instead of placed; Monte Carlo, randomised quasi-Monte Carlo and importance sampling each return an estimate with its standard error, and the weights of importance sampling come with diagnostics that say when not to trust it.

**Key equations**
- An expectation: $\mathbb{E}_p[f] = \int_\Omega f(\vect{s}) p(\vect{s}) \mathrm{d}\vect{s}$
- Monte Carlo: $\hat{I}_S = \frac{1}{S} \sum_{j=1}^{S} f(\vect{s}_j)$ with $\vect{s}_j \sim p$ and standard error $\hat{\sigma} / \sqrt{S}$
- Randomised quasi-Monte Carlo: low-discrepancy points under independent random shifts, the spread across shifts giving the standard error
- Self-normalised importance sampling: $\hat{I} = \sum_j w_j f(\vect{s}_j) / \sum_j w_j$ with $w_j = \tilde{p}(\vect{s}_j) / q(\vect{s}_j)$ and $\vect{s}_j \sim q$
- Effective sample size: $\mathrm{ESS} = (\sum_j w_j)^2 / \sum_j w_j^2$
- Pareto tail of the weights with shape $\hat{k}$: their variance is finite only for $k < 1/2$
- Lognormal expectation by Gauss–Hermite: $\mathbb{E}[f(Q)] \approx \frac{1}{\sqrt{\pi}} \sum_i w_i f(e^{\mu + \sqrt{2} \sigma \xi_i})$ for $\log Q \sim \mathcal{N}(\mu, \sigma^2)$, summed in log space

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Monte Carlo: random nodes, equal weights | — | new, from T `10_expectations`, on `monte_carlo`, `Expectation` | an emission rate as a distribution, S^(−1/2), a standard error that tracks the real one |
| 01 | Quasi-Monte Carlo: Sobol and Halton points with random shifts | — | new, from T `10_expectations`, on `qmc` | global and local in many dimensions, the fitted slopes of MC and QMC |
| 02 | Importance sampling: updating a prior on an emission rate | — | new, from T `10_expectations`, on `importance` | self-normalised weights, p known up to a constant, the delta-method error |
| 03 | When importance weights lie: ESS and Pareto k̂ | — | new, from T `10_expectations`, on `effective_sample_size`, `pareto_smoothed_log_weights` | a healthy-looking ESS on a heavy tail, k̂ against the known k = 1 − s² |
| 04 | Heavy tails in log space | — | new, from T `10_expectations`, on `log_gauss_hermite`, `log_simpson` | a lognormal emission rate, a likelihood that underflows in linear space |

**Note on 01.** The README's gallery measures QMC 66 times more accurate than MC on a two-dimensional Gaussian expectation at 65,536 evaluations; 01 reproduces the comparison at a smaller size.

**Links out.**
- gaussx Part 6.00 Integrators: Gauss–Hermite, Monte Carlo, unscented, Taylor, cubature, on [the GP page](#tutorials-gp-gaussx-6), for Gaussian expectations with a closed rule.
- pyrox Part 17.06 Bayesian model averaging, marginal likelihood, WAIC and LOO, on [the Bayesian-NN page](#tutorials-bnn-pyrox-17), where Pareto-smoothed weights serve leave-one-out.
- diagnostix Part 0 Probabilistic skill scores, on [the filter page](#tutorials-filter-diagnostix-0), for scoring the distributions these expectations summarise.

(tutorials-integrix-5)=
### Part 5 · Resampling (integrix)

A weighted cloud of draws becomes an equally weighted one by resampling, which is the step a particle filter repeats every cycle; the schemes differ in the variance they add, and a conditional one keeps one ancestor fixed for particle Gibbs.

**Key equations**
- Normalised weights from log weights: $W_k = \mathrm{softmax}(\log \vect{w})_k$
- Multinomial: $M$ independent draws $a^m \sim \mathrm{Cat}(\vect{W})$
- Stratified and systematic: $a^m = F^{-1}((m - 1 + U^m) / M)$, one uniform $U^m$ per stratum or one $U$ shared by all
- Residual: $\lfloor M W_k \rfloor$ copies of each $k$, the rest drawn by multinomial resampling

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Four resamplers and the variance they add | — | new, on `resample_multinomial`, `resample_stratified`, `resample_systematic`, `resample_residual` | ancestor indices from log weights, the variance of the copy counts |
| 01 | Conditional resampling: keeping one ancestor | — | new, on `resample_conditional` | a reference trajectory held fixed, the step of particle Gibbs |

**Links out.**
- filterax Part 10.00 Bootstrap particle filter, on [the filter page](#tutorials-filter-filterax-10), where these resamplers and `effective_sample_size` run inside a filter.

(tutorials-integrix-6)=
### Part 6 · Kernel means and Bayesian quadrature (integrix)

Putting a Gaussian-process prior on the integrand turns quadrature into inference: the weights become the posterior mean of the integral, the rule comes with a variance, and the worst-case error of any rule is a distance between the measure and the rule's nodes; the same kernel integrals, taken against a Gaussian input, are the Ψ-statistics of uncertain-input GPs.

**Key equations**
- Kernel mean: $z_n = \int k(\vect{s}, \vect{s}_n) \mathrm{d}\Pi(\vect{s})$, in closed form when the kernel has one
- Bayesian quadrature: $\mathbb{E}[I \mid \vect{g}] = \vect{z}^\top \mat{K}^{-1} \vect{g}$ and $\mathbb{V}[I \mid \vect{g}] = \iint k \mathrm{d}\Pi \mathrm{d}\Pi - \vect{z}^\top \mat{K}^{-1} \vect{z}$ for $g \sim \mathcal{GP}(0, k)$
- Worst-case error of a rule: $e(\vect{w})^2 = \iint k \mathrm{d}\Pi \mathrm{d}\Pi - 2 \vect{w}^\top \vect{z} + \vect{w}^\top \mat{K} \vect{w}$, the maximum mean discrepancy between $\Pi$ and $\sum_n w_n \delta_{\vect{s}_n}$
- Ψ-statistics: $\Psi_0 = \mathbb{E}[k(\vect{x}, \vect{x})]$, $[\gvect{\Psi}_1]_i = \mathbb{E}[k(\vect{x}, \vect{x}_i)]$ and $[\gmat{\Psi}_2]_{ij} = \mathbb{E}[k(\vect{x}, \vect{x}_i) k(\vect{x}, \vect{x}_j)]$ for $\vect{x} \sim \mathcal{N}(\gvect{\mu}_x, \gmat{\Sigma}_x)$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Kernel means on boxes, spheres and samples | — | new, on `kernel_mean`, `initial_error`, `Box`, `WeightedBox`, `Sphere`, `Empirical`, `KernelLike` | a kernel integrated against a measure, closed forms against a rule |
| 01 | Bayesian quadrature: an integral with an uncertainty | GP 10.14 | new, on `bayes_quad` | the posterior of I, weights K⁻¹z, a variance before any node |
| 02 | The worst-case error of a rule | — | new, on `rule_error` | MMD between Π and a rule; trapezoid, QMC and Bayesian-quadrature weights compared |
| 03 | Ψ-statistics for uncertain inputs | GP 10.6, 10.8 | new, on `kernel_expectations`, `compute_psi_statistics`, `AnalyticalPsiStatistics` | Ψ₀, Ψ₁, Ψ₂ by a rule or in closed form |

**Note on 03.** `kernel_expectations` takes a gaussx-infer integrator and calls `gaussx_infer.mean_expectation`; the cost and gradient expectations of GP 10.8 are gaussx-infer's (`cost_expectation`, `gradient_expectation`), so 03 covers only the kernel half of that ID.

**Links out.**
- pyrox Part 12 Uncertain inputs and latent variables, on [the GP page](#tutorials-gp-pyrox-12), for the GP-LVM that the Ψ-statistics serve.
- gaussx Part 6.00 Integrators, on [the GP page](#tutorials-gp-gaussx-6), for the integrators `kernel_expectations` takes.
- kernellib Part 5.05 MMD and energy distance as sample-quality metrics, on [the Gaussianization page](#tutorials-gauss-kernellib-5), for the discrepancy that `rule_error` computes.

(tutorials-integrix-march)=
## Track B · Marches: an integrand that depends on the solution (15 notebooks)

(tutorials-integrix-7)=
### Part 7 · An ODE is an integral: one step as a rule (integrix)

An ODE is an integral equation whose integrand is evaluated at the solution, so each step of a march is a quadrature rule on one interval; the part writes the classical steps as rules, measures their order, and finds the largest step each survives.

**Key equations**
- One step as an integral: $\vect{x}_{k+1} = \vect{x}_k + \int_{t_k}^{t_{k+1}} f(\vect{x}(t), t) \mathrm{d}t$
- A Runge–Kutta step as a rule: $\int_{t_k}^{t_k + h} f \mathrm{d}t \approx h \sum_{i=1}^{N_{\mathrm{stage}}} b_i f(t_k + c_i h)$
- Stages from a tableau: $\vect{k}_i = f(t_k + c_i h, \vect{x}_k + h \sum_{j < i} a_{ij} \vect{k}_j)$ and $\vect{x}_{k+1} = \vect{x}_k + h \sum_i b_i \vect{k}_i$
- Order: a local error of $O(h^{p+1})$ adds up to a global error of $O(h^p)$ over $T / h$ steps
- Largest stable forward-Euler step for advection and diffusion: $h_{\max} = 1 / (\sum_i \vert u_i \vert / \Delta s_i + 2 \sum_i K_i / \Delta s_i^2)$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | One step as quadrature: Euler, Heun, SSP-RK3 and RK4 | — | new, from T `07_marches`, on `euler_step`, `heun_step`, `rk3_ssp_step`, `rk4_step` | an ODE as an integral equation, the rule hidden in each step |
| 01 | Local and global error: the order of a stepper | — | new, from T `07_marches` | fitted slopes 1 to 4 on dy/dt = −y |
| 02 | Stability: the step a scheme survives | — | new, from T `07_marches`, on `stable_step` | amplification factors, the CFL and diffusion limits |
| 03 | Any explicit Runge–Kutta from its Butcher tableau | — | new, on `erk_step` | a, b and c; a diffrax tableau unrolled into one step |

**Note on 01.** The README's gallery measures slopes of 1.03, 2.05, 3.05 and 4.07 for the four step functions; 01 reproduces them.

(tutorials-integrix-8)=
### Part 8 · Steppers and the run loop (integrix)

A model is stepped by one loop and a choice of scheme: the single-step schemes are diffrax solvers, multistep and three-level schemes carry their history in the loop, and one diffrax solve wrapped as a forward model is what an assimilation cycle steps.

**Key equations**
- The run loop: $\vect{x}_{k+1} = \Phi(\vect{x}_k, t_k, h)$ for $k = 0, \ldots, K - 1$ with $t_k = t_0 + k h$, and $K = \lceil T / h \rceil$
- Adams–Bashforth 2: $\vect{x}_{k+1} = \vect{x}_k + \frac{h}{2} (3 \vect{f}_k - \vect{f}_{k-1})$, a rule on the interpolant of past tendencies
- Adams–Bashforth 3: $\vect{x}_{k+1} = \vect{x}_k + \frac{h}{12} (23 \vect{f}_k - 16 \vect{f}_{k-1} + 5 \vect{f}_{k-2})$
- Leapfrog with a Robert–Asselin filter: $\tilde{\vect{x}}_{k+1} = \bar{\vect{x}}_{k-1} + 2 h f(\vect{x}_k)$ and $\bar{\vect{x}}_k = \vect{x}_k + \alpha (\bar{\vect{x}}_{k-1} - 2 \vect{x}_k + \tilde{\vect{x}}_{k+1})$
- A forward model: $M: \vect{x}(t_0) \mapsto \vect{x}(t_1)$ by one solve of $\dot{\vect{x}} = f(t, \vect{x})$, or of $\mathrm{d}\vect{x} = f(t, \vect{x}) \mathrm{d}t + g(t, \vect{x}) \mathrm{d}\vect{W}$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Warming an ocean column: `run` and the diffrax steppers | — | exists Q `quickstart` (part), on `run`, `RK3SSP`, `RK4Classic`, `SSP_RK104`, `count_steps` | a heat budget that closes, swapping schemes, diffrax's `diffeqsolve` with the same solvers |
| 01 | Adams–Bashforth: integrating the past | — | new, from T `07_marches`, on `AB2Solver`, `AB3Solver`, `ab2_step`, `ab3_step`, `AbstractStepper` | one tendency per step, history in the carry, a Runge–Kutta start |
| 02 | Leapfrog and the Robert–Asselin filter | — | new, on `LeapfrogRAFSolver`, `leapfrog_raf_step` | three time levels, the computational mode, first order for α > 0 |
| 03 | One solve as a forward model, deterministic and stochastic | — | new, on `DiffraxForwardModel` | a model for a cycle, `step` against `as_dynamics`, a diffusion term |

**Note on 00.** The quickstart and the README run the same ocean column; 00 adds the diffrax solvers with step-size control (`RK2Heun`, `RK3SSP` have embedded estimates) and `step_lengths` for a span that is not a whole number of steps.

**Note on 03.** `DiffraxForwardModel` satisfies pipekit-cycle's `ForwardModel` and `SupportsAdjoint` structurally, and filterax's dynamics slots take its `as_dynamics` (its docstring).

**Links out.**
- pipekit-cycle Part 0.01 What a `ForwardModel` is and Part 0.02 Writing a custom `ForwardModel`, on [the variational page](#tutorials-var-pipekit-cycle-0), for the protocol 03 satisfies.
- vardax Part 2.00 Lorenz-63 and Lorenz-96 as forward models, on [the variational page](#tutorials-var-vardax-2), for models stepped with these schemes.
- gridax and finitevolX (no numbered series yet), for the right-hand sides of real ocean and atmosphere models.

(tutorials-integrix-9)=
### Part 9 · Stiff and fast terms (integrix)

Diffusion and fast gravity waves force a step far smaller than the slow dynamics need; an IMEX scheme treats the stiff term implicitly with a matrix-free Newton solve, and a split-explicit scheme subcycles the fast mode inside each slow step.

**Key equations**
- A split right-hand side: $\dot{\vect{x}} = f_E(\vect{x}) + f_I(\vect{x})$, explicit and implicit
- IMEX-SSP2(2,2,2): $\vect{Y}_1 = \vect{x}_k + \gamma h f_I(\vect{Y}_1)$, $\vect{Y}_2 = \vect{x}_k + h f_E(\vect{Y}_1) + (1 - 2\gamma) h f_I(\vect{Y}_1) + \gamma h f_I(\vect{Y}_2)$, $\vect{x}_{k+1} = \vect{x}_k + \frac{h}{2} \sum_{i=1}^{2} (f_E(\vect{Y}_i) + f_I(\vect{Y}_i))$
- Implicit stage by Newton: $(\mat{I} - \gamma h \mat{J}_I) \gvect{\delta} = -\vect{r}$, solved by GMRES with Jacobian–vector products, so $\mat{J}_I$ is never formed
- Split-explicit: $M$ fast substeps of $h / M$ for the barotropic mode inside one slow step $h$ of the baroclinic one

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | IMEX: explicit advection, implicit diffusion | — | new, on `IMEX_SSP2`, `imex_ssp2_step` | stiffness, a step set by advection alone, second order in the coupled split |
| 01 | Matrix-free implicit stages and adaptive steps | — | new, on `imex_solver`, `imex_stepsize_controller` | Newton–GMRES on a large field, a PID controller |
| 02 | Split-explicit: fast barotropic, slow baroclinic | — | new, on `SplitExplicitRKSolver`, `SplitExplicitTerms`, `split_explicit_step` | subcycling, the time-mean of the fast mode, neutral stability of the substeps |

**Note on 01.** `imex_solver` is a `KenCarp3` diffrax solver whose implicit stage is matrix-free (its index entry), so 01 is diffrax's scheme with integrix's solve.

**Links out.**
- sesmax Part 0 Assimilation into ocean models, on [the variational page](#tutorials-var-sesmax-0), for an ocean model built on these steppers.

(tutorials-integrix-10)=
### Part 10 · Along the flow and through samples (integrix)

Advection can be integrated along the flow instead of across the grid, which removes the CFL limit, and a forcing known only at samples (a reanalysis wind every six hours) must be read as a path between them; both are integrals along a trajectory.

**Key equations**
- Departure points by the midpoint rule: $\vect{s}_d = \vect{s} - \Delta t \vect{u}(t + \Delta t / 2, (\vect{s} + \vect{s}_d) / 2)$, solved by fixed-point iteration
- A semi-Lagrangian step: $x^{k+1}(\vect{s}) = x^k(\vect{s}_d)$, the old field read at the departure points
- A sampled forcing as a path: $\hat{u}(t) = (1 - \tau) u_j + \tau u_{j+1}$ for $t = t_j + \tau (t_{j+1} - t_j)$, for a linear fit

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Semi-Lagrangian advection: integrate along the flow | — | new, from T `07_marches`, on `departure_points`, `semi_lagrangian_step`, `SemiLagrangianSolver`, `SemiLagrangianTerm` | characteristics, a CFL above one, interpolation as the source of error |
| 01 | Forcing known at samples: a path through the data | — | new, from T `07_marches`, on `SampledPath` | a functax fit read as a diffrax path, exact integrals of the interpolant |

**Links out.**
- functax Part 0.02 Reading a field anywhere: interpolation plans and their adjoints, on [the fields page](#tutorials-nf-functax-0), for the read at the departure points and the fit of the samples.

(tutorials-integrix-11)=
### Part 11 · Probabilistic ODE solvers (integrix)

A probabilistic solver returns a Gaussian over the solution instead of a point, by filtering the state and its derivatives under a smooth prior and conditioning on the ODE at each step; its covariance estimates the solver's own error once calibrated.

**Key equations**
- The state and its derivatives: $\gvect{\xi} = [\vect{x}; \dot{\vect{x}}; \ldots; \vect{x}^{(q)}]$ under a $q$-times integrated Wiener prior
- The ODE as an observation: $\vect{r}_k = \mat{E}_1 \gvect{\xi}_k - f(t_k, \mat{E}_0 \gvect{\xi}_k) = \vect{0}$, linearised at the predicted mean
- Initial derivatives by Taylor mode: $\dot{\vect{x}}_0 = f(\vect{x}_0)$, $\ddot{\vect{x}}_0 = \partial_{\vect{x}} f(\vect{x}_0) f(\vect{x}_0)$, and so on to order $q$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Taylor mode: the derivatives of a solution at t₀ | — | new, on `taylor_coefficients` | `jet` against nested forward mode, the initial ξ₀ |
| 01 | The ODE filter: a Gaussian over the solution | — | new, from T `07_marches`, on `ODEFilter`, `ODEFilterState` | order q, a calibrated σ̂, the error bar against an RK4 reference on Lorenz-63 |

**Links out.**
- filterax Part 2 Sequential filters, on [the filter page](#tutorials-filter-filterax-2), for the Kalman filter the ODE filter runs.
- gaussx Part 6 Inference mechanics, on [the GP page](#tutorials-gp-gaussx-6), for the conditioning step.

(tutorials-integrix-hybrids)=
## Hybrids: equations, gradients and one scene (13 notebooks)

(tutorials-integrix-12)=
### Part 12 · Integral operators and integral equations (integrix)

An integral with a free variable outside it is an operator, applied as a rule without forming its matrix; with the unknown inside it, it is an integral equation, global (Fredholm) or causal (Volterra), and a causal one with an exponential kernel is a march in disguise.

**Key equations**
- A discretised integral operator: $(\mathcal{K} f)(\vect{x}_i) \approx \sum_j k(\vect{x}_i, \vect{s}_j) w_j f(\vect{s}_j)$, and the kernel mean is $\mathcal{K} 1$
- A Green's operator: $u(\vect{x}_i) = \sum_j G(\vect{x}_i, \vect{s}_j) w_j f_j$ solves $-\nabla^2 u = f$ for $G(r) = -\frac{1}{2\pi} \log r$ in two dimensions and $G(r) = \frac{1}{4\pi r}$ in three
- Heat kernel: $G(\vect{x}, t) = (4\pi K t)^{-D/2} e^{-\Vert \vect{x} \Vert^2 / (4 K t)}$ for $\partial_t - K \nabla^2$
- Fredholm equation of the second kind: $u - \lambda \mathcal{K} u = f$, solved at the nodes, with the Nyström interpolant $u(\vect{x}) = f(\vect{x}) + \lambda \sum_j k(\vect{x}, \vect{s}_j) w_j u_j$
- Volterra operator: $(\mathcal{V} f)(t) = \int_{t_0}^{t} \alpha e^{-\beta (t - s)} f(s) \mathrm{d}s$, which obeys $\dot{v} = -\beta v + \alpha f$, so one state carried by a scan

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | An integral with a free variable: the integral operator | — | new, on `IntegralOperator` | applied in blocks, its adjoint, a lineax view, low-rank kernels |
| 01 | Convolution on a grid by FFT | — | new, on `convolution` | a translation-invariant kernel, O(N log N) against the blocked sum |
| 02 | Green's functions: Poisson, screened Poisson and heat | — | new, on `PoissonGreen`, `ScreenedPoissonGreen`, `HeatGreen`, `green_operator` | free-space solutions, cell averages on the diagonal |
| 03 | Fredholm equations by the Nyström method | — | new, on `solve_second_kind`, `SecondKindSolution` | the quadrature method, CG or GMRES, an interpolant from the rule |
| 04 | Volterra operators: memory as a one-state scan | — | new, on `VolterraOperator`, `causal_quadrature` | a causal kernel, the exponential case as an ODE, the dense fallback |

**Note on 02.** Kernels with physics parameters, such as the Gaussian plume, live with their physics in plumax (the `integrix.green` docstring), so 02 stops at the free-space kernels.

**Links out.**
- kernellib Part 2 Kernel matrices and operators, on [the GP page](#tutorials-gp-kernellib-2), for the kernels that `IntegralOperator` takes through `KernelLike`.
- gaussx Part 5 When no form is cheap: iterative solvers and stochastic log-determinants, on [the GP page](#tutorials-gp-gaussx-5), for the Krylov solves of 03.
- geonnax Part 7.00 Operators in a basis, on [the fields page](#tutorials-nf-geonnax-7), for operators that are diagonal in a basis.

(tutorials-integrix-13)=
### Part 13 · Gradients through integrals (integrix)

A gradient runs backwards through each operation, and each adjoint is the same operation again: a rule's adjoint is its weights, a scan's is a reversed scan, and a march's is a backward march, whose memory is what checkpointing and truncation control.

**Key equations**
- A rule's adjoint: $\partial \hat{I} / \partial f_n = w_n$
- A scan's adjoint: the gradient of $\sum_k g_k F_k$ with respect to the increment $\Delta_j$ is $\sum_{k \ge j} g_k$, a running sum from the far end
- A march's adjoint: $\vect{x}^\dagger_k = \mat{J}_{\Phi,k}^\top \vect{x}^\dagger_{k+1} + \nabla_{\vect{x}_k} \mathcal{J}_k$, run backwards from the last step to $\nabla_{\vect{x}_0} \mathcal{J}$
- Checkpointing: store one state in every $B$ steps and recompute the rest, so memory falls from $K$ states to about $K / B + B$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | A rule's adjoint is its weights; a scan's is a reversed scan | — | new, from T `09_adjoints`, on `integrate`, `cumulative`, `GaussKronrod` | the XCH₄ weighting function as a gradient, dI/db through an adaptive rule |
| 01 | A march's adjoint is a backward march | — | new, from T `09_adjoints`, on `run` with `Checkpointed`, `Truncated` | the backward recursion, memory against recomputation, a biased truncated gradient |
| 02 | 4D-Var on an inertial oscillation | — | new, from T `09_adjoints`, on `AB2Solver`, `Checkpointed` | a misfit at every step, the first guess pulled to the truth |
| 03 | Adjoint specs on a diffrax solve | — | new, on `to_diffrax_adjoint`, `DiffraxForwardModel` | recursive checkpoint, direct, backsolve and implicit; why truncation is refused there |

**Note on 03.** `to_diffrax_adjoint` raises on a truncated spec, because truncation belongs to an outer rollout (`Truncated` with `run`, or `truncated_scan`), not to one solve (its docstring).

**Links out.**
- vardax Part 5 Strong-constraint 4DVar, on [the variational page](#tutorials-var-vardax-5), for 4D-Var as a library method.
- pipekit-cycle Part 0.03 What is an adjoint? and Part 0.04 Adjoint specs, on [the variational page](#tutorials-var-pipekit-cycle-0), for the specs 03 maps.
- argminax Part 1 Adjoint variants, on [the variational page](#tutorials-var-argminax-5), for the implicit adjoint at a fixed point.

(tutorials-integrix-14)=
### Part 14 · Scans and checkpoints (integrix)

The memory trade of Part 13.01, taken outside the march: an unrolled loop, a `lax.scan` and a checkpointed or truncated scan trade compile time, memory and recomputation around any loop, which sets the cost of a variational rollout.
It has 1 notebook, on `checkpointed_scan`, `truncated_scan` and `scan_for` [VAR 17.4], and its table is on [the variational page](#tutorials-var-integrix-14).

(tutorials-integrix-15)=
### Part 15 · Neural differential equations (integrix)

A network can be the vector field of an ODE, trained through the solver with the adjoints of Part 13, and a path through irregular samples (Part 10.01) in place of the state turns it into a neural controlled differential equation.
It has 2 notebooks, on `DiffraxForwardModel`, `to_diffrax_adjoint` and `SampledPath` [NF F.1, F.2, F.3], and its table is on [the fields page](#tutorials-nf-integrix-15).

(tutorials-integrix-16)=
### Part 16 · End to end: a methane plume (integrix)

One synthetic scene uses every module: rules turn a spectrum and a column into a band radiance, a reversed scan gives the optical depth, a march advects the plume, rules give its mass and emission rate, a checkpointed adjoint gives the sensitivity to the wind, and Monte Carlo gives the uncertainty of the emission rate.

**Key equations**
- Band radiance through a response: $L_b = \sum_n w_n R_b(\lambda_n) L(\lambda_n) / \sum_n w_n R_b(\lambda_n)$
- Integrated mass enhancement and emission rate: $\mathrm{IME} = \sum_{n \in P} \hat{\Omega}_n \Delta x^2$ and $\hat{Q} = \mathrm{IME} U / L_P$
- Sensitivity to the wind: $\partial M / \partial U$ by a checkpointed adjoint, against central differences
- Uncertainty: $\sigma_Q^2 = \mathbb{E}[\hat{Q}^2] - \mathbb{E}[\hat{Q}]^2$ over draws of the wind and the noise

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | One scene, every module: spectrum, column, plume, emission rate | — | new, from T `13_methane_example`, on `integrate`, `cumulative`, `run`, `stable_step`, `Checkpointed`, `monte_carlo` | the whole chain from radiance to kg h⁻¹ with its sensitivity and its uncertainty |

**Note on 00.** The scene is synthetic and teaches integrix's names, so it is a library tutorial; retrievals on real scenes stay in the research notebook.

**Links out.**
- plumax Part 0 Assimilation into plume models, on [the variational page](#tutorials-var-plumax-0), for a plume model fitted to observations.
- radtrax (no numbered series yet), for the forward radiative transfer that 00 replaces with three lines.

(tutorials-integrix-elsewhere)=
## Owned elsewhere

- **Rules as data** (nodes and weights on intervals, cells, curves and the sphere): functax `quad`, taught in functax Part 0.03 on [the fields page](#tutorials-nf-functax-0).
- **Gaussian expectations with a closed rule** (Gauss–Hermite, unscented, sigma points, Taylor), and the cost and gradient expectations of [GP 10.8]: gaussx-infer, taught in gaussx Part 6.00 on [the GP page](#tutorials-gp-gaussx-6).
- **Particle filters** that use the resamplers and the effective sample size: filterax Part 10 on [the filter page](#tutorials-filter-filterax-10).
- **4D-Var as a method**, with its `forward_adjoint` choices: vardax Part 5 on [the variational page](#tutorials-var-vardax-5).
- **Uncertain-input GPs and the GP-LVM** that the Ψ-statistics serve: pyrox Part 12 on [the GP page](#tutorials-gp-pyrox-12).
- **Continuous-time flows** (FFJORD, the Hutchinson trace): gauss_flows `06_continuous_time`, on [the Gaussianization page](#tutorials-gauss).
- **Stencils and right-hand sides** of ocean and atmosphere models: gridax, finitevolX and spectraldiffx, which have no numbered series yet.
- **diffrax, optimistix and lineax** own `diffeqsolve`, the step-size controllers, the SDE solvers, the Newton solve and GMRES; they are not stack libraries and get no tutorials here.

(tutorials-integrix-missing)=
## Missing

Reported, not written. None of these is on integrix's `origin/main`.

- A neural ODE or neural CDE model class (Part 15 composes an Equinox network with `DiffraxForwardModel` and `SampledPath`), as the fields page already reports.
- A biharmonic diffusivity in `stable_step` (open as integrix#113), for the hyperdiffusion of ocean models in Part 7.02.
- Exponential integrators for a stiff linear part; IMEX (Part 9) is the only stiff route.
- Symplectic integrators (Störmer–Verlet) for Hamiltonian dynamics; the leapfrog of Part 8.02 carries a Robert–Asselin filter, which damps.
- Variance reduction for Monte Carlo: control variates, antithetic draws and multilevel Monte Carlo.
- Sparse-grid (Smolyak) cubature for integrals in a moderate number of dimensions, between the tensor rules of Part 1 and the sampling of Part 4.
