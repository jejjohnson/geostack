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
gauss_flows owns most of the sections and keeps its own curriculum numbering, rbig owns 11 notebooks, pyrox-flows 4 (pyrox Part 20), kernellib 2 and diagnostix 1.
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

**Part 0 · Foundations** (merged)
- 0.A Change of variables from scratch [0.1] exists `00_foundations/00_change_of_variables`
- 0.A Composition and the additive log-determinant [0.2] exists `00_foundations/01_composition_logdet`
- 0.A Forward against inverse [0.3] exists `00_foundations/02_forward_vs_inverse`
- 0.B Why a standard Gaussian [0.4] exists `00_foundations/03_why_standard_gaussian`
- 0.C Density destructors [0.5, 0.6] exists `00_foundations/04_density_destructors`
- 0.D Numerical mechanics of bijectors [0.7, 0.8, 0.9] exists `00_foundations/05_numerical_mechanics`
- 0.E Gaussianity diagnostics [0.10, 0.11, 0.12] exists `00_foundations/06_gaussianity_diagnostics` (energy distance is there; Henze–Zirkler is not, unverified)

**Part 1 · Marginal transforms** (merged)
- 1.A ECDF and histograms [1.1, 1.2, 1.3] exists `01_marginal_transforms/00_ecdf_histograms`
- 1.B KDE and Gaussian-mixture CDFs [1.4, 1.5, 1.6] exists `01_marginal_transforms/01_kde_mixture_cdf`
- 1.C Monotone-spline CDFs [1.7, 1.8] exists `01_marginal_transforms/02_spline_cdf`
- 1.D The mixture CDF as a learnable bijection [1.9] exists `01_marginal_transforms/03_learnable_mixture_cdf`
- 1.E Inversion strategies [1.10, 1.11, 1.12] exists `01_marginal_transforms/04_inversion_strategies`

**Part 2 · Rotations** (merged)
- 2.A The rotation zoo [2.1, 2.2] exists `02_rotations/00_rotation_zoo`
- 2.B Householder products and trainable orthogonals [2.3, 2.4] exists `02_rotations/01_householder_orthogonal`
- 2.C Fixed rotations and PCA warm starts [2.5, 2.6] exists `02_rotations/02_fixed_pca_warmstart`
- 2.D The invertible 1×1 convolution [2.7] exists `02_rotations/03_conv1x1_actnorm`
- 2.E ActNorm [2.8] exists `02_rotations/03_conv1x1_actnorm`

**Part 3 · Iterative Gaussianization (RBIG)** (merged)
- 3.A The canonical RBIG loop [3.1, 3.2] exists `03_iterative_rbig/00_rbig_loop`
- 3.B Convergence and stopping [3.3, 3.4] exists `03_iterative_rbig/01_convergence_stopping`
- 3.C Rotation choices, with ICA and Picard [3.5, 3.6] exists `03_iterative_rbig/02_rotation_choices`
- 3.D RBIG as a warm start for a diagonal flow [3.7] exists `04_parametric_flows/01_rbig_as_warm_start` (flat `03_rbig_warmstart` is the older version)
- 3.D RBIG warm start for coupling flows [3.8] exists `05_coupling/05_coupling_warm_start`
- 3.E Boundaries, support extension and discrete data [3.9, 3.10] exists `03_iterative_rbig/03_boundary_support`

**Part 4 · Parametric Gaussianization flows** (merged, with two flat notebooks)
- 4.A NLL training of a Gaussianization flow [4.1, 4.3, 4.5] exists `04_parametric_flows/00_nll_training`
- 4.A Gaussianization flow on two moons, FlowJax variant [4.2] exists, flat F `01_gaussianization_flow_2d` (on main, not linked from the page)
- 4.B Diagonal against coupling flows [4.4, 4.6] exists `05_coupling/04_diagonal_vs_coupling` (filed under Part 5 by the page)
- 4.D Layer-wise inspection [4.7] exists `04_parametric_flows/02_layerwise_inspection`

**Part 5 · Coupling-based Gaussianization** (merged)
- 5.A The coupling pattern [5.1, 5.3] exists `05_coupling/00_coupling_pattern`
- 5.A Coupling flow on two moons, FlowJax variant [5.2] exists, flat F `02_coupling_flow_2d` (on main, not linked from the page)
- 5.B The transformer menu for couplings [5.4, 5.5, 5.6, 5.7] exists `05_coupling/01_bijector_menu`
- 5.C Conditioner architectures: size and log-scale bounds [5.8, 5.9, 5.16] exists `05_coupling/02_conditioner_architectures`
- 5.C The three-pattern conditional flow [5.17] exists `07_conditional/00_three_ways_to_condition` (also flat F `08_conditional_flow_three_ways`)
- 5.D Mask design and stacking [5.18, 5.19] exists `05_coupling/03_mask_design`
- 5.F Coupling and diagonal equivalence [5.20] exists `05_coupling/06_coupling_diagonal_equivalence` (flat F `04_coupling_equivalence` is the older version)
- 5.G Depth, gradients and residual maps [5.21, 5.22] exists `05_coupling/07_depth_residual_stability`

**Part 6 · Continuous-time Gaussianization** (merged)
- 6.A FFJORD on two moons [6.1] exists `06_continuous_time/00_ffjord_two_moons` (flat F `05_ffjord_2d` is the older version)
- 6.B Hutchinson's trace estimator [6.2] exists `06_continuous_time/01_hutchinson_trace`
- 6.C The matrix-exponential flow [6.3] exists `06_continuous_time/02_matrix_exponential_flow` (flat F `06_matrix_exponential_neural_flow` is the older version)
- 6.D Latent ODEs and the Gaussian they ask for [6.4] exists `06_continuous_time/03_latent_ode_gaussianization`
- 11.E Latent ODE Gaussianization for irregular series [11.7] exists, the same notebook as 6.D (spirals observed at irregular times); the page's 11.E has no separate link yet

**Part 7 · Conditional Gaussianization** (merged)
- 7.A Three ways to condition a flow [7.1, 7.4] exists `07_conditional/00_three_ways_to_condition`
- 7.B Conditional density estimation [7.2, 7.3] exists `07_conditional/01_conditional_density`
- 7.D A conditional flow as an amortised posterior [7.5] exists `07_conditional/02_amortised_posterior`

**Part 8 · SurVAE: surjections and stochastic transforms** (merged)
- 8.A The bijection, surjection and stochastic taxonomy [8.1, 8.2] exists `08_survae/00_survae_taxonomy` (the formal bound of 8.2 is its section 5)
- 8.B Slicing and augmentation surjections [8.3, 8.4] exists `08_survae/01_slicing_and_augmentation` (dequantisation of 8.3 may sit in 3.E instead, unverified)
- 8.C Stochastic transforms and the ELBO [8.5] exists `08_survae/02_stochastic_transforms`

**Part 9 · Relaxed bijectivity and non-invertible flows** (planned)
- 9.B Augmented Gaussianization through an auxiliary lift [9.2] new, on `Augment` and `SurVAEFlow`
- 9.H When non-invertibility helps: which downstream uses survive [9.11] new, a recap on the surjection and flow names

**Part 10 · Non-Euclidean Gaussianization** (planned, with two flat notebooks)
- 10.A Circular Gaussianization on the torus [10.1] port F `torus_circular_flow` (on `CircularRQSplineCoupling`, `PeriodicShift`, `PeriodicWrap`)
- 10.B Spherical Gaussianization [10.2] port F `07_global_flow_sphere` (on `gauss_flows_maps.sphere`, `VonMisesFisher`)

**Part 11 · Time-series Gaussianization** (planned)
- 11.A Per-timestep marginal Gaussianization [11.1] new, on the marginal bijections
- 11.D AR(p) on a Gaussianized series, with closed-form forecasting [11.6] new, on `LinearGaussianSSM` and `normalizing_kalman_filter`
- 11.G Dyadic time-squeeze and Haar-in-time [11.9] new, on `HaarWavelet` (the 1-D Haar acts on the last axis; a time-squeeze through `Squeeze` is unverified)
- 11.H Anomaly detection by log-probability under the Gaussianized AR model [11.10] new, on 11.6
- 11.H Changepoint detection in latent space [11.11] new, on 11.6

**Part 12 · Spatial and image Gaussianization** (planned)
- 12.A Squeeze and unsqueeze as a multiscale step [12.1] new, on `Squeeze`
- 12.B The invertible 1×1 convolution in image flows [12.2] new, on `Invertible1x1Conv`
- 12.B The Haar wavelet bijector [12.3] new, on `HaarWavelet`
- 12.C Patch-based Gaussianization flow [12.4] new, a flow on flattened patches, with geotoolz-patcher for the tiling
- 12.C Patch stationarity diagnostics and overlap-add inference [12.5] new, on geotoolz-patcher's overlap-add recipe
- 12.E Spatial random-field Gaussianization [12.8] new, on `GMRFBase` over a gaussx Gaussian field

**Part 15 · Fair learning with frozen Gaussianization flows** (planned; the Gaussianized losses themselves are missing)
- 15.A Why Gaussianization makes independence easy [15.1] new
- 15.C The pretrain-and-freeze workflow [15.2] port K `05_fair_gauss_pretrain`, on `fit_gaussianization_flow`
- 15.C Diagnostics of a frozen flow: NLL curve, QQ, skew and kurtosis, invertibility [15.6] port K `05_fair_gauss_pretrain`

**Part 16 · Plug-and-play priors with Gaussianization** (planned; the solvers are missing)
- 16.B The closed-form prox in the Gaussianized latent space [16.2] new, on a flow's forward and inverse
- 16.B The score of a Gaussianization prior [16.3] new, on the flow's log-density and `jax.grad`

**Part 17 · Filtering and data assimilation** (planned)
- 17.A The normalizing Kalman filter in closed form [17.1] new, on `normalizing_kalman_filter`
- 17.B Observation Gaussianization for non-Gaussian likelihoods [17.3] new, on the per-timestep observation warp of `normalizing_kalman_filter`
- 17.B Quantity-of-interest Gaussianization for posterior summaries [17.4] new
- 17.B State, observation or quantity of interest: when each wins [17.5] new, a decision recap
- 17.C The Gaussianized ensemble Kalman filter [17.6] new, on `ConjugateTransformFilter` and `rbig_conjugate_filter`
- 17.D Gaussianization for non-Gaussian observation likelihoods in assimilation [17.7] new, on `TransformFilter`
- 17.E Sequential Bayesian updates in latent space [17.8] new
- 17.F Gaussianized filter against the EKF, the UKF and the particle filter [17.9] new, a benchmark across gauss_flows, gaussx-infer and filterax

**Part 20 · Metrics, calibration and diagnostics** (planned)
- 20.A NLL and bits per dimension [20.1] new, on `negative_log_likelihood`
- 20.D Round-trip invertibility tests for deep stacks [20.4] new (overlaps 0.9, which is merged)

**Links out** (background a reader needs from other repositories)
- gaussx Part 0.00 The multivariate Gaussian, and 0.01 Quadratic forms, entropy and KL: the Gaussian target and its entropy behind Parts 0 and 14.
- gaussx Part 0.09 Jitter, safe Cholesky and conditioning: the same numerical care as 0.D.
- gaussx Part 1.13 Stochastic log-determinants: Hutchinson and SLQ, the other side of 6.B.
- gaussx Part 1.03 Toeplitz: the FFT view behind the Haar bijector in 12.B.
- gaussx Part 0.03 Bayesian updates: the natural-parameter update that 17.E carries into latent space.
- gaussx Part 3.00 Kalman filter and RTS smoother, and 3.04 Nonlinear filters: the filters that Part 17 wraps in a warp and compares against.
- pyrox Part 4.04 Spherical-harmonic and Slepian inducing features: the GP side of 10.B.
- pyrox Part 2.00 Kronecker GPs on grids: the Gaussian random field that 12.E Gaussianizes towards.
- pyrox Part 6.01 Markov GPs with Kalman filtering and 6.06 Changepoints, streaming and latent temporal GPs: the GP counterparts of 11.D and 11.H.
- pyrox Part 20 (below, pyrox-flows): the NumPyro bridges that gauss_flows no longer carries.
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

- 00 Image rotations in RBIG [12.9] exists B `12_image_rotations`
- 01 RBIG on climate tensors, latitude × longitude × time [13.3] new, on `XarrayRBIG`, `xr_st_to_matrix`, `xr_rbig_fit_transform`

**Part 1 · Information-theoretic estimation** (rbig)
- 00 Entropy and negentropy [14.1] exists B `06_information_theory`
- 01 Mutual information and total correlation [14.2] new, on `mutual_information_rbig`, `total_correlation_rbig`
- 02 Empirical KL divergence [14.3] new, on `kl_divergence_rbig`
- 03 One-dimensional dependence, RBIG-MI against HSIC and MMD [14.4] exists B `09_dependence_1d`
- 04 Two-dimensional dependence [14.5] exists B `10_dependence_2d`
- 05 Real-world information-theoretic pipelines [14.6] exists B `11_real_world_it`
- 06 Dimensionality reduction by Gaussianization [14.7] exists B `13_dimensionality_reduction`
- 07 Bias and variance of RBIG-based estimators [14.8] new
- 08 Cross-validation and bootstrap for estimator confidence intervals [20.5] new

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
The GP list's pyrox series stops at Part 10 and the Bayesian-NN list takes Parts 11 to 19, so this is Part 20.

**Part 20 · Flows in NumPyro** (pyrox-flows)
- 00 A Gaussianization flow as a NumPyro distribution [19.1] new, on `flow_to_numpyro`
- 01 Flow priors in Bayesian hierarchical models [19.2] new, on `flow_to_numpyro` and `NumpyroBase`
- 02 Flow guides for SVI, beyond mean-field [19.3] new, on `FlowGuide`
- 03 The three bridges together, with pyrox [19.4] new

**Links out**
- gauss_flows Part 4.A NLL training, and 5.A The coupling pattern: the flow that is being wrapped.
- gauss_flows Part 7.A Three ways to condition a flow: the conditional flows that the bridges take as priors.
- pyrox Part 3.04 Guide families: the other SVI guides that `FlowGuide` is compared with.
- pyrox Part 9.00 Three ways to write a GP model, and 9.01 Hierarchical and multi-task GPs: the model patterns that the flow priors plug into.

(tutorials-gauss-kernellib)=
## kernellib: additions to Part 5 · Kernel statistics (2 notebooks)

The GP list's kernellib Part 5 has 00 to 04.
Its 5.03 takes one more ID here and 5.05 is new; only these two lines are on this page.

- 5.03 CKA and representation similarity [15.5] exists K `representation_similarity` and K `dependence_penalties` (CKA as the fairness baseline; the CKA side only, the comparison with a Gaussianized loss is unverified)
- 5.05 MMD and energy distance as sample-quality metrics [20.3] new, on `mmd_squared` and `energy_distance` (shares Part 5.01)

**Links out**
- gauss_flows Part 0.E Gaussianity diagnostics: the energy distance used as a joint Gaussianity test.
- rbig Part 1.03 One-dimensional dependence: RBIG-MI against HSIC and MMD.

(tutorials-gauss-diagnostix)=
## diagnostix: scores and metrics (1 notebook)

**Part 0 · Probabilistic skill scores** (diagnostix, proposed)
- 0.03 PIT, coverage and QQ diagnostics for flows [20.2] new, on `coverage`, `rank_histogram`, `calibration_ranks`, `rank_uniformity` (the QQ side exists in gauss_flows 0.E; a PIT function by that name is not in `diagnostix.skill`)

The GP list's pyrox Part 10.00 (scoring a GP's predictions) is a candidate to join this part.
The other diagnostix lines of Part 0 are on other pages.

**Links out**
- gauss_flows Part 0.E Gaussianity diagnostics and 7.B Conditional density estimation (its calibration test): the flow-side checks.
- pyrox Part 10.00 Scoring a GP's predictions: the same scores for a GP.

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
