---
title: "Gaussianization: the tutorial map"
subtitle: "GeoStack · library tutorials · 8 December 2026"
short_title: "Gaussianization"
description: "The Gaussianization master list placed in the libraries that teach it: gauss_flows on its own curriculum, plus 11 rbig, 4 pyrox-flows, 2 kernellib and 1 diagnostix notebooks, with what is owned elsewhere and what is missing."
label: "tutorials-gauss"
date: "2026-12-08"
keywords: ["tutorials", "gaussianization", "gauss_flows", "rbig", "pyrox-flows", "kernellib", "diagnostix"]
---

+++ {"part": "abstract"}

This page maps the Gaussianization master list onto the libraries that will teach it.
gauss_flows owns most of the sections and keeps its own curriculum numbering, rbig owns 11 notebooks, pyrox-flows 4 (pyrox Part 24), kernellib 2 and diagnostix 1.
gaussx owns none, and its Gaussian and Kalman tutorials are linked out from the sections below.
The fairness and geoscience case studies and one Keras repo are owned elsewhere, and eight groups of features are missing, so their tutorials are reported and not written.

+++

The master list is `research_notebook/projects/gaussianization/TUTORIAL_MASTER_LIST.md`, with IDs in brackets.
Owners were checked against the capability indexes and each repo's `origin/main` on 8 December 2026.

Status marks (port, new, exists, missing) and the source codes are defined on [the map](#library-tutorials); here F is a gauss_flows flat notebook on main, K the research notebook `gauss_keras`, B the rbig docs and R the research notebook elsewhere.
IDs quoted from another list carry that list's prefix, such as `[GAUSS 20.2]`.
Which master IDs a merged notebook covers follows the curriculum page and the notebook's own headings (read for Parts 0 to 8); where a sub-ID was not checked against the notebook body it is marked `(unverified)`.

(tutorials-gauss-gauss_flows)=
## gauss_flows: Gaussianization flows (series Parts 0 to 20, as on the curriculum page)

gauss_flows already has a numbered series, the curriculum page `docs/notebooks/tutorials.md` on origin/main (Parts 0 to 20, Parts 0 to 8 merged), so its part, section and notebook numbers are kept.
A line starts with the page's section code (for example `3.D`), a merged notebook is named by its path under `docs/notebooks/`, and planned sections have no notebook yet.

Packages: gauss-flows-maps (bijections, surjections, conditioning, sphere) and gauss-flows-models (flows, filters, distributions, inference, info_theory).

(tutorials-gauss-gauss_flows-0)=
### Part 0 · Foundations (gauss_flows)

Gaussianization is a change of variables, and the standard Gaussian is the target because every primitive on it is trivial. This part is merged.

**Key equations**
- Change of variables: $p_X(\vect{x}) = p_Z(T(\vect{x})) |\det \mat{J}_T(\vect{x})|$ with $T$ a $C^1$ diffeomorphism
- Log-density: $\log p_X(\vect{x}) = \log p_Z(T(\vect{x})) + \log |\det \mat{J}_T(\vect{x})|$
- Composition: $T = T_K \circ \ldots \circ T_1$ gives $\log |\det \mat{J}_T(\vect{x})| = \sum_{k=1}^{K} \log |\det \mat{J}_{T_k}(\vect{x}_{k-1})|$
- Density destructor: an invertible $T$ with $T_\# p_X = \mathcal{N}(\vect{0}, \mat{I})$, sampled through $T^{-1}(\vect{z})$ with $\vect{z} \sim \mathcal{N}(\vect{0}, \mat{I})$
- Why a standard Gaussian: the maximum-entropy law for fixed mean and covariance, $\mathcal{N}(\vect{0}, \mat{I}) = \prod_i \mathcal{N}(0, 1)$, score $\nabla \log \mathcal{N}(\vect{z}; \vect{0}, \mat{I}) = -\vect{z}$
- Negentropy: $J(p) = H(\mathcal{N}(\vect{0}, \gmat{\Sigma}_p)) - H(p) \geq 0$, with skewness $\gamma_1$ and excess kurtosis $\gamma_2$ both 0 under a Gaussian

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 0.A | Change of variables from scratch | 0.1 | exists `00_foundations/00_change_of_variables` | density transform, Jacobian, 1-D to d-D, both directions |
| 0.A | Composition and the additive log-determinant | 0.2 | exists `00_foundations/01_composition_logdet` | composition of bijectors, additive log-determinant, free rotations |
| 0.A | Forward against inverse | 0.3 | exists `00_foundations/02_forward_vs_inverse` | forward against inverse parameterisation, density estimation against generation |
| 0.B | Why a standard Gaussian | 0.4 | exists `00_foundations/03_why_standard_gaussian` | max entropy, separability, trivial sampler, score and prox |
| 0.C | Density destructors | 0.5, 0.6 | exists `00_foundations/04_density_destructors` | density destructor, flow and Gaussianization unified |
| 0.D | Numerical mechanics of bijectors | 0.7, 0.8, 0.9 | exists `00_foundations/05_numerical_mechanics` | jitter, mixed precision, tail expansions |
| 0.E | Gaussianity diagnostics | 0.10, 0.11, 0.12 | exists `00_foundations/06_gaussianity_diagnostics` | QQ plots, skewness and kurtosis before and after; energy distance is there; Henze–Zirkler is not, unverified |

(tutorials-gauss-gauss_flows-1)=
### Part 1 · Marginal transforms (gauss_flows)

Every Gaussianization starts from one-dimensional monotone CDF estimators, $z_i = \Phi^{-1}(F_i(x_i))$, and this part builds and inverts them. This part is merged.

**Key equations**
- Empirical CDF: $\hat{F}_n(x) = \frac{1}{n} \sum_{i=1}^{n} \mathbf{1}\{x_i \leq x\}$, with $\sup_x |\hat{F}_n(x) - F(x)| \to 0$ almost surely
- Kernel density estimate: $\hat{f}_h(x) = \frac{1}{nh} \sum_i K\left(\frac{x - x_i}{h}\right)$
- Mixture CDF: $F_\theta(x) = \sum_k \pi_k \Phi(x; \mu_k, \sigma_k^2)$, $z = \Phi^{-1}(F_\theta(x))$, $\log |\det| = \log f_\theta(x) - \log \phi(z)$
- Rational-quadratic spline: $F(x) = \frac{\alpha y^2 + \beta y + \gamma}{a y^2 + b y + c}$ with exact inverse, log-det from the knot-interval derivatives
- Inversion: bisection in $O(\log(1/\epsilon))$ steps, Newton with quadratic convergence near the root, hybrid bracket then refine

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 1.A | ECDF and histograms | 1.1, 1.2, 1.3 | exists `01_marginal_transforms/00_ecdf_histograms` | rank to uniform to normal, ECDF, histogram CDF |
| 1.B | KDE and Gaussian-mixture CDFs | 1.4, 1.5, 1.6 | exists `01_marginal_transforms/01_kde_mixture_cdf` | KDE CDF, bandwidth, Gaussianization of one coordinate |
| 1.C | Monotone-spline CDFs | 1.7, 1.8 | exists `01_marginal_transforms/02_spline_cdf` | monotone cubic Hermite (PCHIP), Fritsch–Carlson slopes |
| 1.D | The mixture CDF as a learnable bijection | 1.9 | exists `01_marginal_transforms/03_learnable_mixture_cdf` | mixture-CDF layer, maximum likelihood with optax |
| 1.E | Inversion strategies | 1.10, 1.11, 1.12 | exists `01_marginal_transforms/04_inversion_strategies` | bisection, Newton, hybrid inversion, implicit-function gradient, batched root-find |

(tutorials-gauss-gauss_flows-2)=
### Part 2 · Rotations (gauss_flows)

Rotations are the between-coordinate half of Gaussianization, mixing information so the next marginal pass has something to do. This part is merged.

**Key equations**
- PCA: $\mat{W} = \mat{Q}^\top$ with $\mat{Q}$ from the eigendecomposition of $\mathrm{Cov}(\vect{x})$; random orthogonal: $\mat{Q} \sim \mathrm{Haar}(O(d))$ by QR of a Gaussian matrix
- Householder reflection: $\mat{H} = \mat{I} - 2 \vect{v} \vect{v}^\top / \Vert \vect{v} \Vert^2$, product $\mat{Q} = \mat{H}_1 \mat{H}_2 \ldots \mat{H}_K$ exactly orthogonal
- Cayley parameterisation: $\mat{Q} = (\mat{I} - \mat{A})(\mat{I} + \mat{A})^{-1}$ with $\mat{A}$ skew-symmetric
- Invertible 1×1 convolution: $\vect{z}_{ij} = \mat{W} \vect{x}_{ij}$, $\mat{W} = \mat{P} \mat{L} (\mat{U} + \mathrm{diag}(\vect{s}))$, $\log |\det \mat{W}| = \sum \log |s|$
- ActNorm: $\vect{z} = \vect{s} \odot \vect{x} + \vect{b}$ initialised from data to zero mean and unit variance, $\log |\det| = \sum \log |s|$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 2.A | The rotation zoo | 2.1, 2.2 | exists `02_rotations/00_rotation_zoo` | PCA, ICA, random and Picard rotations, why rotation matters |
| 2.B | Householder products and trainable orthogonals | 2.3, 2.4 | exists `02_rotations/01_householder_orthogonal` | Householder products, Cayley parameterisation, log-det zero |
| 2.C | Fixed rotations and PCA warm starts | 2.5, 2.6 | exists `02_rotations/02_fixed_pca_warmstart` | fixed PCA rotation, Householder warm start from a target Q |
| 2.D | The invertible 1×1 convolution | 2.7 | exists `02_rotations/03_conv1x1_actnorm` | per-pixel orthogonal mixer, LU parameterisation, log-det from the diagonal |
| 2.E | ActNorm | 2.8 | exists `02_rotations/03_conv1x1_actnorm` | data-dependent affine initialisation, log-det Σ log of s |

(tutorials-gauss-gauss_flows-3)=
### Part 3 · Iterative Gaussianization (RBIG) (gauss_flows)

RBIG alternates the marginal CDFs of Part 1 with a rotation of Part 2 until the joint reaches a standard Gaussian. This part is merged.

**Key equations**
- Iteration: $\vect{x}^{(k+1)} = \mat{Q}_k T_k(\vect{x}^{(k)})$ with $T_k$ per-coordinate Gaussianization and $\mat{Q}_k$ a rotation
- Convergence: $\mathrm{KL}(p_k \Vert \mathcal{N}(\vect{0}, \mat{I})) \to 0$ for generic $\mat{Q}_k$
- Monotone information reduction: $J(p_{k+1}) < J(p_k)$, stop when $|J(p_k) - J(p_{k+1})| < \tau$ or at a fixed depth $K$
- Warm start: fit each block greedily, then fine-tune the whole flow by NLL
- Boundaries: clip $u \in [\epsilon, 1 - \epsilon]$ before $\Phi^{-1}$, extend tails by a GPD, dequantise discrete data with uniform noise

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 3.A | The canonical RBIG loop | 3.1, 3.2 | exists `03_iterative_rbig/00_rbig_loop` | marginal then rotate loop, two-moons morph |
| 3.B | Convergence and stopping | 3.3, 3.4 | exists `03_iterative_rbig/01_convergence_stopping` | negentropy and total correlation as stopping signals, fixed K against early stop |
| 3.C | Rotation choices, with ICA and Picard | 3.5, 3.6 | exists `03_iterative_rbig/02_rotation_choices` | rotation families compared, Picard as fast ICA |
| 3.D | RBIG as a warm start for a diagonal flow | 3.7 | exists `04_parametric_flows/01_rbig_as_warm_start` | greedy fit seeds a trainable flow, equal-budget optimum; flat `03_rbig_warmstart` is the older version |
| 3.D | RBIG warm start for coupling flows | 3.8 | exists `05_coupling/05_coupling_warm_start` | warm start for coupling flows, zero-kernel contract |
| 3.E | Boundaries, support extension and discrete data | 3.9, 3.10 | exists `03_iterative_rbig/03_boundary_support` | tail clipping, support extension, dequantisation with uniform noise |

(tutorials-gauss-gauss_flows-4)=
### Part 4 · Parametric Gaussianization flows (gauss_flows)

A parametric flow stacks rotation and marginal blocks into one differentiable graph and trains it by maximum likelihood. This part is merged, with two flat notebooks.

**Key equations**
- Loss: $\mathcal{L}(\theta) = -\frac{1}{n} \sum_i [\log p_Z(T_\theta(\vect{x}_i)) + \log |\det \mat{J}_{T_\theta}(\vect{x}_i)|]$
- Gaussian base: $-\log p_Z(\vect{z}) = \frac{1}{2} \Vert \vect{z} \Vert^2 + \frac{d}{2} \log 2\pi$
- Diagonal flow: an independent one-dimensional CDF per coordinate; coupling flow: a bijector on one half conditioned on the other
- Layer trajectory: $(\vect{x}, T_1(\vect{x}), T_2 T_1(\vect{x}), \dots)$, inspected per layer by QQ, skew and negentropy

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 4.A | NLL training of a Gaussianization flow | 4.1, 4.3, 4.5 | exists `04_parametric_flows/00_nll_training` | NLL training on two moons, base term plus log-det, factory walkthrough |
| 4.A | Gaussianization flow on two moons, FlowJax variant | 4.2 | exists, flat F `01_gaussianization_flow_2d` | two moons with FlowJax; on main, not linked from the page |
| 4.B | Diagonal against coupling flows | 4.4, 4.6 | exists `05_coupling/04_diagonal_vs_coupling` | parameter-fair comparison, coupling more efficient, factory walkthrough; filed under Part 5 by the page |
| 4.D | Layer-wise inspection | 4.7 | exists `04_parametric_flows/02_layerwise_inspection` | per-layer pushforward, rotation and marginal push-pull |

(tutorials-gauss-gauss_flows-5)=
### Part 5 · Coupling-based Gaussianization (gauss_flows)

Coupling splits the coordinates and lets a conditioner on one half set the bijector on the other, so the log-determinant is free. This part is merged.

**Key equations**
- Split and forward: $\vect{x} = (\vect{x}_A, \vect{x}_B)$, $\vect{z}_A = \vect{x}_A$, $\vect{z}_B = T_{\theta(\vect{x}_A)}(\vect{x}_B)$
- Triangular log-det: $\sum_i \log \partial_{x_{B,i}} T_{\theta(\vect{x}_A)}(x_{B,i})$, and inverse $\vect{x}_B = T^{-1}_{\theta(\vect{z}_A)}(\vect{z}_B)$
- Conditioner: $\theta = c_\phi(\vect{x}_A)$, $c_\phi: \mathbb{R}^{|A|} \to \mathbb{R}^{n_{\mathrm{params}}(B)}$
- Mixture-CDF coupling: $T(\vect{x}_B; \theta) = \Phi^{-1}(\sum_k \pi_k(\theta) \Phi(\vect{x}_B; \mu_k(\theta), \sigma_k(\theta)))$
- Residual map: $T(\vect{x}) = \vect{x} + g_\theta(\vect{x})$ with a Lipschitz $g_\theta$
- Zero-kernel equivalence: a constant conditioner collapses the coupling to a diagonal-marginal flow

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 5.A | The coupling pattern | 5.1, 5.3 | exists `05_coupling/00_coupling_pattern` | split, condition, transform, triangular Jacobian |
| 5.A | Coupling flow on two moons, FlowJax variant | 5.2 | exists, flat F `02_coupling_flow_2d` | two moons with FlowJax; on main, not linked from the page |
| 5.B | The transformer menu for couplings | 5.4, 5.5, 5.6, 5.7 | exists `05_coupling/01_bijector_menu` | affine, mixture-CDF, deep-sigmoid and spline couplings |
| 5.C | Conditioner architectures: size and log-scale bounds | 5.8, 5.9, 5.16 | exists `05_coupling/02_conditioner_architectures` | conditioner width and depth, log-scale bounds |
| 5.C | The three-pattern conditional flow | 5.17 | exists `07_conditional/00_three_ways_to_condition` | three ways to condition a coupling flow; also flat F `08_conditional_flow_three_ways` |
| 5.D | Mask design and stacking | 5.18, 5.19 | exists `05_coupling/03_mask_design` | checkerboard, channel and learned masks, stacking |
| 5.F | Coupling and diagonal equivalence | 5.20 | exists `05_coupling/06_coupling_diagonal_equivalence` | zero-kernel equivalence at init, training breaks it; flat F `04_coupling_equivalence` is the older version |
| 5.G | Depth, gradients and residual maps | 5.21, 5.22 | exists `05_coupling/07_depth_residual_stability` | depth, gradient pathology, residual maps, stability |

(tutorials-gauss-gauss_flows-6)=
### Part 6 · Continuous-time Gaussianization (gauss_flows)

A continuous-time Gaussianization is a flow ODE whose pushforward at the end time is a standard Gaussian, the infinite-depth limit of coupling. This part is merged.

**Key equations**
- Flow ODE: $\dot{\vect{x}} = v_\theta(\vect{x}, t)$ with $\partial_t \log p_t(\vect{x}) = -\mathrm{tr}(\nabla_{\vect{x}} v_\theta(\vect{x}, t))$
- Log-det as a line integral: $\log |\det \mat{J}_T(\vect{x})| = -\int_0^{t_1} \mathrm{tr}(\nabla_{\vect{x}} v_\theta(\vect{x}_t, t)) \mathrm{d}t$
- Hutchinson estimate: $\mathrm{tr}(\mat{A}) \approx \mathbb{E}_{\vect{z} \sim \mathrm{Rademacher}}[\vect{z}^\top \mat{A} \vect{z}]$, with $\mathrm{Var} = 2 \Vert \mat{A} \Vert_F^2 - 2 \sum_i A_{ii}^2$
- Linear neural flow: $\dot{\vect{x}} = \mat{A} \vect{x}$ gives $\vect{x}(t_1) = \exp(\mat{A} t_1) \vect{x}(0)$ with $\log |\det| = t_1 \mathrm{tr}(\mat{A})$
- Latent ODE: encode, integrate in latent space, decode

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 6.A | FFJORD on two moons | 6.1 | exists `06_continuous_time/00_ffjord_two_moons` | flow ODE, instantaneous change of variables, log-det as an integral; flat F `05_ffjord_2d` is the older version |
| 6.B | Hutchinson's trace estimator | 6.2 | exists `06_continuous_time/01_hutchinson_trace` | Rademacher trace estimator, variance |
| 6.C | The matrix-exponential flow | 6.3 | exists `06_continuous_time/02_matrix_exponential_flow` | linear neural flow, closed-form log-det from tr(A); flat F `06_matrix_exponential_neural_flow` is the older version |
| 6.D | Latent ODEs and the Gaussian they ask for | 6.4 | exists `06_continuous_time/03_latent_ode_gaussianization` | encode, latent ODE, decode, Gaussian latent state |
| 11.E | Latent ODE Gaussianization for irregular series | 11.7 | exists, the same notebook as 6.D | latent ODE for irregular series |

**Note on 11.7.** Spirals observed at irregular times; the page's 11.E has no separate link yet.

(tutorials-gauss-gauss_flows-7)=
### Part 7 · Conditional Gaussianization (gauss_flows)

Making every parameter of the flow depend on a context $y$ gives a tractable conditional density $p(x \mid y)$. This part is merged.

**Key equations**
- Conditional marginal: $z_i = \Phi^{-1}(F_{\theta(\vect{y})}(x_i))$; conditional coupling: parameters depend on $\vect{x}_A$ and $\vect{y}$
- Conditional density: $\log p(\vect{x} \mid \vect{y}) = \log p_Z(T_\theta(\vect{x} \mid \vect{y})) + \log |\det \mat{J}_{T_\theta}(\vect{x} \mid \vect{y})|$
- Inverse problem: $\vect{y} = \mat{A} \vect{x} + \gvect{\eta}$ with the flow as posterior $p(\vect{x} \mid \vect{y})$, trained once and sampled for any $\vect{y}$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 7.A | Three ways to condition a flow | 7.1, 7.4 | exists `07_conditional/00_three_ways_to_condition` | conditional marginals, couplings and rotations |
| 7.B | Conditional density estimation | 7.2, 7.3 | exists `07_conditional/01_conditional_density` | conditional log-density, calibration test |
| 7.D | A conditional flow as an amortised posterior | 7.5 | exists `07_conditional/02_amortised_posterior` | amortised posterior for y = Ax + η |

(tutorials-gauss-gauss_flows-8)=
### Part 8 · SurVAE: surjections and stochastic transforms (gauss_flows)

SurVAE generalises bijections to surjections and stochastic transforms while keeping a tractable density bound. This part is merged.

**Key equations**
- Bijection: a Jacobian determinant in both directions; surjection: deterministic forward, stochastic inverse with an ELBO term $\log q(\vect{x} \mid \vect{z})$
- Slicing: $\vect{z} = \vect{x}_A$, drop $\vect{x}_B$; augmentation: $\vect{z} = (\vect{x}, \vect{u})$ with $\vect{u} \sim q(\vect{u} \mid \vect{x})$
- Dequantisation: integer $x \to x + u$ with $u \sim \mathrm{Uniform}[0, 1)$
- ELBO: $\log p(\vect{x}) \geq \mathbb{E}_{q(\vect{z} \mid \vect{x})}[\log p(\vect{z}) + \log p(\vect{x} \mid \vect{z})] + H[q(\vect{z} \mid \vect{x})]$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 8.A | The bijection, surjection and stochastic taxonomy | 8.1, 8.2 | exists `08_survae/00_survae_taxonomy` | bijection, surjection, stochastic transform, ELBO term; the formal bound of 8.2 is its section 5 |
| 8.B | Slicing and augmentation surjections | 8.3, 8.4 | exists `08_survae/01_slicing_and_augmentation` | slicing, augmentation, dequantisation; dequantisation of 8.3 may sit in 3.E instead, unverified |
| 8.C | Stochastic transforms and the ELBO | 8.5 | exists `08_survae/02_stochastic_transforms` | ELBO, VAE as a one-step stochastic flow |

(tutorials-gauss-gauss_flows-9)=
### Part 9 · Relaxed bijectivity and non-invertible flows (gauss_flows)

Relaxing strict invertibility trades exactness for reach, and this part covers the lift and when the trade is worth it. This part is planned.

**Key equations**
- Augmented flow: lift $\vect{x} \to (\vect{x}, \vect{u})$ with $\vect{u} \sim q$, Gaussianize the joint, recover the marginal by a stochastic inverse
- Which downstream uses survive: density, sampling, score and prox when the map is no longer a bijection

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 9.B | Augmented Gaussianization through an auxiliary lift | 9.2 | new, on `Augment` and `SurVAEFlow` | lift x to (x, u), Gaussianize the joint, stochastic inverse |
| 9.H | When non-invertibility helps: which downstream uses survive | 9.11 | new, a recap on the surjection and flow names | which downstream uses survive non-invertibility |

(tutorials-gauss-gauss_flows-10)=
### Part 10 · Non-Euclidean Gaussianization (gauss_flows)

When the data lives on a circle or a sphere, Gaussianization needs a periodic or charted base. This part is planned, with two flat notebooks.

**Key equations**
- Circle: the von Mises CDF as periodic Gaussianization in one dimension
- Torus: $(S^1)^d$, one circular flow per axis plus an orthogonal mixer
- Sphere: a Lambert or stereographic chart for $S^2$, Euclidean Gaussianization in the chart

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 10.A | Circular Gaussianization on the torus | 10.1 | port F `torus_circular_flow` (on `CircularRQSplineCoupling`, `PeriodicShift`, `PeriodicWrap`) | von Mises CDF, circular spline coupling, periodic maps |
| 10.B | Spherical Gaussianization | 10.2 | port F `07_global_flow_sphere` (on `gauss_flows_maps.sphere`, `VonMisesFisher`) | sphere charts, von Mises–Fisher base |

(tutorials-gauss-gauss_flows-11)=
### Part 11 · Time-series Gaussianization (gauss_flows)

A series is Gaussianized one timestep at a time, then modelled by a linear process in the latent space. This part is planned.

**Key equations**
- Per-timestep marginal: independent $F_t$ for a stationary series, a sliding-window CDF otherwise
- AR(p) in latent space: $z_t = \sum_{k=1}^{p} \phi_k z_{t-k} + \epsilon_t$, with closed-form likelihood and forecast
- Dyadic time-squeeze: $T \to T/2$ with channel doubling, Haar in time
- Anomaly score: $-\log p(x_t \mid x_{<t})$ from the conditional model
- Changepoint: drift of the running mean of $\Vert \vect{z}_t \Vert^2$ in Gaussianized space

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 11.A | Per-timestep marginal Gaussianization | 11.1 | new, on the marginal bijections | per-timestep CDF, stationarity |
| 11.D | AR(p) on a Gaussianized series, with closed-form forecasting | 11.6 | new, on `LinearGaussianSSM` and `normalizing_kalman_filter` | Gaussianize, fit AR(p) in latent space, closed-form likelihood and forecast |
| 11.G | Dyadic time-squeeze and Haar-in-time | 11.9 | new, on `HaarWavelet` | dyadic time-squeeze, Haar in time |
| 11.H | Anomaly detection by log-probability under the Gaussianized AR model | 11.10 | new, on 11.6 | anomaly score negative log conditional density of x_t |
| 11.H | Changepoint detection in latent space | 11.11 | new, on 11.6 | drift of the running mean of ‖z_t‖² |

**Note on 11.9.** The 1-D Haar acts on the last axis; a time-squeeze through `Squeeze` is unverified.

(tutorials-gauss-gauss_flows-12)=
### Part 12 · Spatial and image Gaussianization (gauss_flows)

Images and fields add locality and translation symmetry, and multiscale rearrangements carry the Gaussianization to scale. This part is planned.

**Key equations**
- Squeeze: $(H, W, C) \to (H/2, W/2, 4C)$, a locality-preserving rearrangement
- Haar wavelet: orthogonal multiresolution analysis of averages and differences, a Part 2 mixer applied across image structure
- Patch flow: train on $p \times p$ patches, tile over the image, assume stationarity
- Spatial random field: treat a field $f(\vect{s})$ on a grid as one observation and Gaussianize towards a Gaussian-process-like latent

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 12.A | Squeeze and unsqueeze as a multiscale step | 12.1 | new, on `Squeeze` | (H, W, C) to (H/2, W/2, 4C), multiscale step |
| 12.B | The invertible 1×1 convolution in image flows | 12.2 | new, on `Invertible1x1Conv` | per-pixel channel mixing in image flows |
| 12.B | The Haar wavelet bijector | 12.3 | new, on `HaarWavelet` | averages and differences, orthogonal multiresolution |
| 12.C | Patch-based Gaussianization flow | 12.4 | new, a flow on flattened patches, with geotoolz-patcher for the tiling | flow on p × p patches, tiling |
| 12.C | Patch stationarity diagnostics and overlap-add inference | 12.5 | new, on geotoolz-patcher's overlap-add recipe | stationarity, receptive field, overlap-add aggregation |
| 12.E | Spatial random-field Gaussianization | 12.8 | new, on `GMRFBase` over a gaussx Gaussian field | field on a grid as one observation, Gaussian-process-like latent |

(tutorials-gauss-gauss_flows-15)=
### Part 15 · Fair learning with frozen Gaussianization flows (gauss_flows)

A flow pretrained and frozen on a dataset becomes a differentiable independence loss for any predictor. This part is planned; the Gaussianized losses themselves are missing.

**Key equations**
- Frozen flow: pretrain $T_\theta$ so that $T_\theta(\vect{x}) \sim \mathcal{N}(\vect{0}, \mat{I})$, then freeze the weights
- Proxy: zero covariance of $(T(\vect{x}), q)$ implies independence only if the joint is Gaussian, which marginal Gaussianization alone does not guarantee
- G-XCOV: $\Vert \mathrm{Cov}(T(\vect{x}), q)\Vert_F^2$; G-HSIC: kernel HSIC computed on $T(\vect{x})$ in place of $\vect{x}$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 15.A | Why Gaussianization makes independence easy | 15.1 | new | independence by zero covariance, joint Gaussian caveat |
| 15.C | The pretrain-and-freeze workflow | 15.2 | port K `05_fair_gauss_pretrain`, on `fit_gaussianization_flow` | pretrain a flow, freeze it, use as a loss |
| 15.C | Diagnostics of a frozen flow: NLL curve, QQ, skew and kurtosis, invertibility | 15.6 | port K `05_fair_gauss_pretrain` | NLL curve, QQ, skew and kurtosis, invertibility |

(tutorials-gauss-gauss_flows-16)=
### Part 16 · Plug-and-play priors with Gaussianization (gauss_flows)

In the Gaussianized latent space the prior's proximal operator is closed form, so plug-and-play schemes need no inner solver. This part is planned; the solvers are missing.

**Key equations**
- Gaussianized prior: $\log p_R(\vect{x}) = \log \mathcal{N}(T(\vect{x}); \vect{0}, \mat{I}) + \log |\det \mat{J}_T(\vect{x})|$
- Score: $\nabla \log p_R(\vect{x}) = -\mat{J}_T(\vect{x})^\top T(\vect{x}) + \nabla \log |\det \mat{J}_T(\vect{x})|$
- Latent prox: $\mathrm{prox}_{\Vert \vect{z} \Vert^2 / (2\tau)}(\vect{z}) = \vect{z} / (1 + 1/\tau)$, with pull-back $\vect{x}_+ = T^{-1}(\vect{z}_+ / (1 + 1/\tau))$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 16.B | The closed-form prox in the Gaussianized latent space | 16.2 | new, on a flow's forward and inverse | latent-space prox z/(1 + 1/τ), pull-back update |
| 16.B | The score of a Gaussianization prior | 16.3 | new, on the flow's log-density and `jax.grad` | score of a Gaussianized prior, log-density gradient |

(tutorials-gauss-gauss_flows-17)=
### Part 17 · Filtering and data assimilation (gauss_flows)

Gaussianize the state, the observation or a quantity of interest, run a closed-form Kalman recursion in latent space, then invert. This part is planned.

**Key equations**
- Latent model: $\vect{z}_{t+1} = \mat{A} \vect{z}_t + \vect{w}_t$, $\tilde{\vect{y}}_t = \mat{H} \vect{z}_t + \vect{v}_t$ with $\vect{z}_t = T(\vect{x}_t)$
- Estimate and density: $\hat{\vect{x}}_{t \mid t} = T^{-1}(\hat{\vect{z}}_{t \mid t})$, $\log p(\vect{x}_t \mid \vect{y}_{1:t}) = \log \mathcal{N}(T(\vect{x}_t); \hat{\vect{z}}_{t \mid t}, \mat{P}_{t \mid t}) + \log |\det \mat{J}_T(\vect{x}_t)|$
- Ensemble analysis: $\vect{z}^a = \vect{z}^f + \mat{P}_e^z \mat{H}^\top (\mat{H} \mat{P}_e^z \mat{H}^\top + \mat{R})^{-1} (\tilde{\vect{y}} - \mat{H} \vect{z}^f)$
- Observation Gaussianization: $\tilde{\vect{y}}_t = T_y(\vect{y}_t)$ makes a Poisson, Bernoulli or heavy-tailed likelihood Gaussian

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 17.A | The normalizing Kalman filter in closed form | 17.1 | new, on `normalizing_kalman_filter` | Kalman in z-space, invert, posterior log-density |
| 17.B | Observation Gaussianization for non-Gaussian likelihoods | 17.3 | new, on the per-timestep observation warp of `normalizing_kalman_filter` | observation warp T_y, linearised observation operator |
| 17.B | Quantity-of-interest Gaussianization for posterior summaries | 17.4 | new | quantity-of-interest warp, trivially invertible |
| 17.B | State, observation or quantity of interest: when each wins | 17.5 | new, a decision recap | state, observation or QoI, decision recap |
| 17.C | The Gaussianized ensemble Kalman filter | 17.6 | new, on `ConjugateTransformFilter` and `rbig_conjugate_filter` | EnKF analysis in z-space, push back by T⁻¹ |
| 17.D | Gaussianization for non-Gaussian observation likelihoods in assimilation | 17.7 | new, on `TransformFilter` | Poisson, Bernoulli or heavy-tailed likelihood made Gaussian |
| 17.E | Sequential Bayesian updates in latent space | 17.8 | new | sequential Bayes in latent space |
| 17.F | Gaussianized filter against the EKF, the UKF and the particle filter | 17.9 | new, a benchmark across gauss_flows, gaussx-infer and filterax | benchmark against EKF, UKF and particle filter |

(tutorials-gauss-gauss_flows-20)=
### Part 20 · Metrics, calibration and diagnostics (gauss_flows)

Flow quality is read from likelihood, calibration and round-trip error. This part is planned.

**Key equations**
- Negative log-likelihood: $-\frac{1}{n} \sum_i \log p_X(\vect{x}_i)$; bits per dimension: $\mathrm{NLL} / (d \log 2)$
- Round-trip error: $\Vert T^{-1}(T(\vect{x})) - \vect{x} \Vert_\infty < \tau$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 20.A | NLL and bits per dimension | 20.1 | new, on `negative_log_likelihood` | NLL, bits per dimension |
| 20.D | Round-trip invertibility tests for deep stacks | 20.4 | new | round-trip tolerance in deep stacks; overlaps 0.9, which is merged |

**Links out** (background a reader needs from other repositories)
- gaussx Part 0.00 The multivariate Gaussian, and 0.01 Quadratic forms, entropy and KL: the Gaussian target and its entropy behind Parts 0 and 14.
- gaussx Part 0.09 Jitter, safe Cholesky and conditioning: the same numerical care as 0.D.
- gaussx Part 5.03 Stochastic log-determinants: Hutchinson and SLQ, the other side of 6.B.
- gaussx Part 3.00 Toeplitz: the FFT view behind the Haar bijector in 12.B.
- gaussx Part 0.03 Bayesian updates: the natural-parameter update that 17.E carries into latent space.
- gaussx Part 4.00 Kalman filter and RTS smoother, and 4.06 Nonlinear filters: the filters that Part 17 wraps in a warp and compares against.
- pyrox Part 9.03 Spherical-harmonic and Slepian inducing features: the GP side of 10.B.
- pyrox Part 4.00 Kronecker GPs on grids: the Gaussian random field that 12.E Gaussianizes towards.
- pyrox Part 7.01 Markov GPs with Kalman filtering and 7.05 Changepoints, streaming and latent temporal GPs: the GP counterparts of 11.D and 11.H.
- pyrox Part 24 (below, pyrox-flows): the NumPyro bridges that gauss_flows no longer carries.
- rbig Part 1 Information-theoretic estimation: the RBIG-way estimators that 0.E and the `info_theory` module point to.
- kernellib Part 5 Kernel statistics (00 HSIC, 01 MMD): the independence and two-sample tools next to 0.E and Part 15.
- diagnostix Part 0 Probabilistic skill scores: PIT, coverage and ranks for the flows of Part 7.
- filterax (no numbered series yet): ensemble Kalman filters and SMC, the baselines of 17.F.
- geotoolz-patcher, docs `patcher/recipes/streaming-overlap-add`: the tiling and blending behind 12.C.
- pipekit-train (no numbered series checked): the training loop that the merged notebooks already use.

(tutorials-gauss-rbig)=
## rbig: rotation-based iterative Gaussianization and its information measures (11 notebooks)

rbig's docs are 25 flat notebooks (`01_marginal_transforms` to `25_residual_diagnostics`).
Only the ones the master list names carry an ID here, and part and notebook numbers below are the new series.

(tutorials-gauss-rbig-0)=
### Part 0 · Images and climate tensors (rbig)

The two rbig notebooks outside the information-theory series apply RBIG to images and to climate tensors.

**Key equations**
- Image RBIG: the same marginal-then-rotate loop on pixels, with PCA, random, patch-PCA or learned rotations and a look at the modes recovered after each
- Tensor RBIG: a latitude × longitude × time array flattened, with a rotation per axis or one joint rotation

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Image rotations in RBIG | 12.9 | exists B `12_image_rotations` | PCA, random, patch-PCA and learned rotations on images |
| 01 | RBIG on climate tensors, latitude × longitude × time | 13.3 | new, on `XarrayRBIG`, `xr_st_to_matrix`, `xr_rbig_fit_transform` | lat × lon × time tensor, structured rotations, per-axis or joint |

(tutorials-gauss-rbig-1)=
### Part 1 · Information-theoretic estimation (rbig)

Once the Gaussianization has run, entropy, mutual information and KL decompose into per-coordinate terms and a residual that RBIG measures directly.

**Key equations**
- Differential entropy: $H(p) = H(\mathcal{N}(\vect{0}, \gmat{\Sigma}_p)) - J(p)$, with the Gaussian entropy $\frac{1}{2} \log |2\pi e \gmat{\Sigma}|$
- Negentropy as a sum over iterations: $J(p) \approx \sum_k \Delta J_k$
- Mutual information: $I(X; Y) = H(X) + H(Y) - H(X, Y)$
- Total correlation: $\mathrm{TC}(X) = \sum_i H(X_i) - H(X)$, read directly from the RBIG residual
- Empirical KL: build $T_p$ and $T_q$ from samples, then $\mathrm{KL}(p \Vert q) = \mathbb{E}_p[\log p - \log q]$ by change of variables
- Estimator quality: plug-in bias, jackknife or bootstrap intervals, effective sample size of RBIG-MI in high $d$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Entropy and negentropy | 14.1 | exists B `06_information_theory` | entropy and negentropy from the Gaussianized residual |
| 01 | Mutual information and total correlation | 14.2 | new, on `mutual_information_rbig`, `total_correlation_rbig` | mutual information and total correlation from the residual |
| 02 | Empirical KL divergence | 14.3 | new, on `kl_divergence_rbig` | KL between empirical distributions by change of variables |
| 03 | One-dimensional dependence, RBIG-MI against HSIC and MMD | 14.4 | exists B `09_dependence_1d` | RBIG-MI against HSIC and MMD in 1-D |
| 04 | Two-dimensional dependence | 14.5 | exists B `10_dependence_2d` | two-dimensional dependence cases |
| 05 | Real-world information-theoretic pipelines | 14.6 | exists B `11_real_world_it` | real-data information-theoretic pipelines |
| 06 | Dimensionality reduction by Gaussianization | 14.7 | exists B `13_dimensionality_reduction` | dimensionality reduction by Gaussianization |
| 07 | Bias and variance of RBIG-based estimators | 14.8 | new | plug-in bias, effective sample size in high d |
| 08 | Cross-validation and bootstrap for estimator confidence intervals | 20.5 | new | jackknife and bootstrap intervals for estimators |

rbig notebooks that have no master-list ID and are not scoped here: `01_marginal_transforms`, `03_rbig_walkthrough`, `04_rbig_demo`, `05_rbig_loss`, `07_boundary_issues`, `08_rotation_choices` (these overlap gauss_flows Parts 1 to 3), the sliced-Gaussianization set `14` to `18`, and the applications `19` to `25` (outliers, negentropy reduction, MI feature selection, clustering, Bayes classifier, `24_fairness_transform`, residual diagnostics).

**Links out**
- gauss_flows Part 3.A The canonical RBIG loop, and 3.C Rotation choices: the algorithm and the rotations that every rbig notebook assumes.
- gauss_flows Part 0.E Gaussianity diagnostics: negentropy and the QQ checks that 14.1 builds on.
- gauss_flows `info_theory` module and flat F `10_information_theory`: the flow-based Monte-Carlo estimators, the alternative to the RBIG-way ones in Part 1.
- gaussx Part 0.01 Quadratic forms, entropy and KL: the Gaussian closed forms that the estimators are checked against.
- kernellib Part 5 Kernel statistics (00 HSIC, 01 MMD): the competitors in 03.
- geotoolz-patcher: patch extraction for the image and climate-tensor notebooks.

(tutorials-gauss-pyrox)=
## pyrox: normalizing flows in NumPyro (4 notebooks)

pyrox-flows (`packages/pyrox-flows`, 0.0.1) holds the NumPyro bridges that left gauss_flows: `flow_to_numpyro`, `FlowGuide`, `NumpyroBase`.
The GP list's pyrox series stops at Part 14 and the Bayesian-NN list takes Parts 15 to 23, so this is Part 24.

(tutorials-gauss-pyrox-24)=
### Part 24 · Flows in NumPyro (pyrox-flows)

A Gaussianization flow becomes a NumPyro distribution, and through it a likelihood, a prior or an SVI guide.

**Key equations**
- Flow as a distribution: `numpyro.sample("x", flow_to_numpyro(flow))`, with density $\log p_X(\vect{x}) = \log p_Z(T(\vect{x})) + \log |\det \mat{J}_T(\vect{x})|$
- Flow prior: a hierarchical model whose latent $\theta$ has a flow density in place of a fixed family
- Flow guide: $q_\phi(\theta) = p_Z(T_\phi^{-1}(\theta)) |\det \mat{J}_{T_\phi^{-1}}(\theta)|$ trained on the ELBO $\mathbb{E}_{q_\phi}[\log p(\vect{y}, \theta) - \log q_\phi(\theta)]$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | A Gaussianization flow as a NumPyro distribution | 19.1 | new, on `flow_to_numpyro` | flow as a NumPyro distribution, likelihood, prior or guide |
| 01 | Flow priors in Bayesian hierarchical models | 19.2 | new, on `flow_to_numpyro` and `NumpyroBase` | flow priors in hierarchical models |
| 02 | Flow guides for SVI, beyond mean-field | 19.3 | new, on `FlowGuide` | flow guides, beyond mean-field |
| 03 | The three bridges together, with pyrox | 19.4 | new | likelihood, prior and guide bridges together |

**Links out**
- gauss_flows Part 4.A NLL training, and 5.A The coupling pattern: the flow that is being wrapped.
- gauss_flows Part 7.A Three ways to condition a flow: the conditional flows that the bridges take as priors.
- pyrox Part 8.04 Guide families: the other SVI guides that `FlowGuide` is compared with.
- pyrox Part 1.01 Three ways to write the moment form, and 13.00 Hierarchical and multi-task GPs: the model patterns that the flow priors plug into.

(tutorials-gauss-kernellib)=
## kernellib: additions to Part 5 · Kernel statistics (2 notebooks)

The GP list's kernellib Part 5 has 00 to 04.
Its 5.03 takes one more ID here and 5.05 is new; only these two lines are on this page.

(tutorials-gauss-kernellib-5)=
### Part 5 · Kernel statistics, additions (kernellib)

Two further kernel statistics sit next to HSIC and MMD, one that compares representations and one that scores generated samples.

**Key equations**
- Centred kernel alignment: $\mathrm{CKA}(\mat{K}, \mat{L}) = \mathrm{HSIC}(\mat{K}, \mat{L}) / \sqrt{\mathrm{HSIC}(\mat{K}, \mat{K}) \mathrm{HSIC}(\mat{L}, \mat{L})}$
- Squared MMD: $\mathrm{MMD}^2(P, Q) = \mathbb{E} k(x, x') - 2 \mathbb{E} k(x, y) + \mathbb{E} k(y, y')$
- Energy distance: $D^2(P, Q) = 2 \mathbb{E} \Vert x - y \Vert - \mathbb{E} \Vert x - x' \Vert - \mathbb{E} \Vert y - y' \Vert $

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 5.03 | CKA and representation similarity | 15.5 | exists K `representation_similarity` and K `dependence_penalties` | cosine-normalised cross-covariance, representation similarity, fairness baseline |
| 5.05 | MMD and energy distance as sample-quality metrics | 20.3 | new, on `mmd_squared` and `energy_distance` | MMD and energy distance on samples; shares Part 5.01 |

**Note on 15.5.** CKA as the fairness baseline; the CKA side only, the comparison with a Gaussianized loss is unverified.

**Links out**
- gauss_flows Part 0.E Gaussianity diagnostics: the energy distance used as a joint Gaussianity test.
- rbig Part 1.03 One-dimensional dependence: RBIG-MI against HSIC and MMD.

(tutorials-gauss-diagnostix)=
## diagnostix: scores and metrics (1 notebook)

(tutorials-gauss-diagnostix-0)=
### Part 0 · Probabilistic skill scores (diagnostix)

A flow is checked by whether its predicted distribution is calibrated, which PIT, coverage and QQ plots each read from a different angle. This part is proposed.

**Key equations**
- PIT: $u_i = F(x_i)$ is uniform when $F$ is correctly specified
- Coverage at level $1 - \alpha$: the empirical fraction of $x_i$ inside the predicted central interval
- QQ in Gaussianized space: the per-axis quantiles of $T(\vect{x})$ against $\mathcal{N}(0, 1)$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 0.03 | PIT, coverage and QQ diagnostics for flows | 20.2 | new, on `coverage`, `rank_histogram`, `calibration_ranks`, `rank_uniformity` | PIT, coverage, rank histograms, QQ in latent space |

**Note on 20.2.** The QQ side exists in gauss_flows 0.E; a PIT function by that name is not in `diagnostix.skill`.

The GP list's pyrox Part 14.00 (scoring a GP's predictions) is a candidate to join this part.
The other diagnostix lines of Part 0 are on other pages.

**Links out**
- gauss_flows Part 0.E Gaussianity diagnostics and 7.B Conditional density estimation (its calibration test): the flow-side checks.
- pyrox Part 14.00 Scoring a GP's predictions: the same scores for a GP.

(tutorials-gauss-gaussx)=
## gaussx: no notebooks

No master-list tutorial is owned by gaussx.
Its Gaussian and Kalman tutorials are linked out from the sections above.

(tutorials-gauss-elsewhere)=
## Owned elsewhere

- **research notebook (applied case studies)**: fair-learning sweeps and the Adult case study [15.7, 15.8], the follow-up experiment design [15.10], and every geoscience case study of Part 18: quantile mapping [18.1], downscaling [18.2], climate anomaly detection [18.3], GEV-margin and Gumbel-margin Gaussianization [18.4, 18.5], SST [18.6], sea-level tails [18.7], precipitation with zero-inflation [18.8], wind [18.9], tracers [18.10], satellite-image emulation [18.11], climate assimilation [18.12] and the Gaussianized EnKF for ocean reanalysis [18.13].
- **keras-fairkl** (a Keras repo outside the JAX stack): integrating G-XCOV and G-HSIC with `FairModelWrapper` [15.9].

(tutorials-gauss-missing)=
## Missing

Features the stack lacks, so these tutorials are reported, not written.

- Coupling conditioners other than the MLP (`AffineCoupling` builds an MLP from `nn_width` and `nn_depth`; geonnax has CNN, attention and ConvGRU blocks but there is no hook for them): ResNet and deep conditioners [5.10], CNN [5.11], RNN, Mamba and Transformer [5.12], GNN [5.13], equivariant [5.14], hypernetwork as a coupling conditioner [5.15] (`HyperLinear` conditions on the context only, unverified for `x_A`).
- Relaxed-bijectivity flows: an injective decoder with a lossy encoder [9.1], continuously indexed flows [9.3], stochastic normalizing flows with MCMC kernels [9.4], diffusion as stochastic transport [9.5], the probability-flow ODE [9.6], flow matching and rectified flow [9.7], the sigma-to-zero limit and distillation [9.8], residual flows with a Banach inverse and log-det series [9.9], one-shot Trumpet-style Gaussianizers [9.10]. vardax has a `ScoreDiffusionHead` stub only.
- Riemannian and Lie-group Gaussianization [10.3]: only the sphere has `expmap_sphere` and `logmap_sphere`.
- Temporal flows: sliding-window CDFs [11.2], autoregressive flows (MAF, IAF) [11.3], the choice of temporal conditioner [11.4], causal conditioner mechanics [11.5], long-range coupling masks [11.8], and an RTS smoother in Gaussianized space [17.2] (`TransformFilter` and `normalizing_kalman_filter` have no smoother).
- Image and field flows: translation-equivariant and rotation-equivariant flows [12.6, 12.7], Glow end to end [12.10] (needs a CNN conditioner), separable space-time coupling [13.1], frame-conditioned video flows [13.2], latent ODEs for fields [13.4] (`FFJORD` supports 1-D events only), equivariant spatiotemporal flows [13.5], sharded scaling to global fields [13.6], 3-D Haar wavelets [13.7], video Glow [13.8].
- Gaussianized fairness losses in JAX: G-XCOV [15.3] and G-HSIC [15.4] exist only as `GaussianizedXCovLoss` and `GaussianizedHSICLoss` in the Keras `fairkl`.
- Plug-and-play solvers: no PnP, HQS or ADMM names exist in the stack. This blocks the PnP recap [16.1], Gaussianization HQS and ADMM [16.4, 16.5], patch-based PnP and overlap-add aggregation [16.6, 16.7], deblurring, super-resolution, inpainting and compressed sensing [16.8, 16.9, 16.10, 16.11] (no forward operators either) and the comparison with score and diffusion PnP [16.12].
- Also absent, without a tutorial ID: FID-style sample scores (kernellib has MMD and energy distance only), and a zero-inflated or censored marginal for precipitation.
