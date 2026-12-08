---
title: "Bayesian neural networks: the tutorial map"
subtitle: "GeoStack · library tutorials · 8 December 2026"
short_title: "Bayesian neural networks"
description: "The tutorial map of the Bayesian linear models, basis functions, random features and Bayesian-NN master list: 72 notebooks owned by pyrox, gaussx, kernellib, functax, geonnax, argminax and diagnostix."
label: "tutorials-bnn"
date: "2026-12-08"
keywords: ["tutorials", "Bayesian neural networks", "pyrox", "gaussx", "kernellib", "functax", "geonnax", "argminax", "diagnostix"]
---

+++ {"part": "abstract"}

This page maps the master list on Bayesian linear models, basis functions, random features and Bayesian neural networks (152 IDs) onto the libraries that will teach it.
pyrox owns 60 notebooks, gaussx 3, geonnax 3, argminax 3, and kernellib, functax and diagnostix one each.
Many IDs are already placed on [the GP page](#tutorials-gp) and appear here only as pointers, and the applied case studies stay in the research notebook.
Most of the missing features are Bayesian layers, samplers, post-hoc calibration and physics constraints.

+++

The master list is `research_notebook/projects/bayesian_nns/TUTORIAL_MASTER_LIST.md`, and its owners were checked against the stack's capability indexes and each repo's `origin/main` on 8 December 2026.
The status marks (port, new, exists, missing) and the source codes (R research notebook, P pyrox docs) are defined on [the map](#library-tutorials).
Part numbers continue the series of the GP page and the map: pyrox Parts 11–19, gaussx Part 4, kernellib Part 4.04, geonnax Part 7 and diagnostix Part 0.04.
A pointer such as `pyrox Part 5.02` means that part of the merged series.

(tutorials-bnn-pyrox)=
## pyrox: Bayesian neural networks and parametric Bayes (60 notebooks)

**Part 11 · Bayesian regression on features** (pyrox-gauss, pyrox-nn)
- 00 Bayesian linear regression in precision form with `MultivariateNormalPrecision` [A.2] port R `gaussian_processes/notebooks/10_ppl/numpyro_precision` (the GP list calls it G `numpyro_precision` [GP 11.2], but the notebook is in the research notebook and the class now lives in pyrox-gauss)
- 01 Empirical Bayes for linear models: type-II ML for the prior scale and the evidence [A.5] new, on `last_layer_laplace` (exact for a linear head), `LastLayerLaplace.optimize_prior_precision` (learning the noise scale is unverified)
- 02 Random Fourier features as a shallow network: fixed, learned and ensembled [A.9] exists P `rff_as_neural_networks`
- 03 Heteroscedastic RFF with a mean and log-noise head [A.11] new, on `RBFFourierFeatures`, `GaussianRegressionHead`
- 04 The arc-cosine kernel and its random features [C.3] new, on `ArcCosineFourierFeatures` (the kernel itself is missing in kernellib, see [the GP page](#tutorials-gp))
- 05 Shared spectral bases: Laplacian eigenfunctions behind VFF and HSGP [C.9] new, on `HSGPFeatures`, `pyrox_gp._basis` (a design-level item; the tutorial shows the shared code)
- 06 Prior predictive checks for BNNs [C.7] new

**Part 12 · Likelihoods and classification** (pyrox core, pyrox-gp)
- 00 Gaussian, Student-t and Laplace likelihoods: robust regression [A.18] new, on `DistLikelihood`, `pyrox_gp.StudentTLikelihood`
- 01 Log-Gaussian Cox process: spatial point-process intensity [A.23] new, on `pyrox_gp.PoissonLikelihood` or `pyrox_lgm.Poisson`
- 02 Warped regression with a Box–Cox transform [A.24] new, on `WarpedGaussianLikelihood`
- 03 Warped regression with a normalizing-flow bijection [A.25] new, on `WarpedGaussianLikelihood` and gauss_flows bijections (whether it accepts a flow bijection is unverified)
- 04 Bayesian logistic regression, Bishop §4.5 [B.1] new, on `DistLikelihood`
- 05 Probit against logit [B.2] new (NumPyro distributions only, no pyrox name beyond `DistLikelihood`)
- 06 Bayesian softmax regression [B.6] new
- 07 Ordinal regression with a cumulative link [B.8] new (NumPyro distributions only)
- 08 Multi-label classification: independent against structured priors [B.9] new (NumPyro distributions only)
- 09 Variational logistic and softmax regression [B.11] new
- 10 HMC and NUTS for small Bayesian classifiers [B.12] new
- 11 Random features with Bayesian logistic regression [B.14] new

**Part 13 · Point estimates, priors and tempering** (pyrox core, pyrox-nn)
- 00 MLE against MAP on one architecture [D.1] new, on `ensemble_map`
- 01 Regularisation as a prior: L2, L1 and elastic net [D.2] new
- 02 Prior elicitation: Gaussian, Laplace, horseshoe, mixture [D.44] new, on `DenseVariational` (user prior factory)
- 03 Cold posteriors [D.42] new (the tempering weight is `prior_weight` in the estimators)
- 04 KL annealing and the β-tempered ELBO [A.32, D.43] new
- 05 Posterior predictive checks and residual diagnostics [D.45] new
- 06 Bayesian model averaging, marginal likelihood, WAIC and LOO [D.46] new (`pyrox_lgm.diagnostics` has WAIC and CPO for LGMs; PSIS is in integrix; for a BNN this is unverified)

**Part 14 · The regression masterclass in nine models** (pyrox, pyrox-nn; one dataset throughout)
- 00 Model 1: Bayesian linear regression with polynomial features, exact and by NUTS [A.4, A.33] new
- 01 Model 2: a MAP network by SVI with `AutoDelta` [A.34, A.43] new
- 02 Model 3: MC dropout as approximate Bayes [A.35, D.30] new (pyrox dropped `MCDropout`; use `equinox.nn.Dropout` with `inference=False`)
- 03 Model 4: a small BNN by NUTS [A.36, D.21] new
- 04 Model 5: SVR through random Fourier features [A.37] new
- 05 Model 6: an RFF GP with a hierarchical prior on the signal variance [A.38, A.12] new
- 06 Model 7: a deep GP by stacked random Fourier layers [A.39, C.5] exists P `deep_random_fourier_features`
- 07 Model 8: last-layer Bayes, a linear head on penultimate features [A.40, D.27] new
- 08 Model 9: mean-field VI over all weights, Bayes by backprop [A.41, D.16] new, on `DenseReparameterization`
- 09 Calibration and predictive shootout across the nine models [A.42, H.9] new
- 10 The same nine models for classification [H.10] new
- 11 The `EstimatorBase` facade [A.45] new (code exists in `pyrox_nn.api`; no notebook)

**Part 15 · Posteriors of a trained network** (pyrox-nn, pyrox-flows)
- 00 Last-layer Laplace [D.26] new, on `last_layer_laplace` (Gaussian noise only)
- 01 Linearised Laplace predictive on a small network [D.10] new, on `last_layer_laplace` with a filter selecting every weight (the Jacobian is dense: small networks only)
- 02 Subnetwork inference [D.29] new, on the `param_filter` of `last_layer_laplace`
- 03 Normalizing-flow posteriors over weights [D.18] new, on `pyrox_flows.FlowGuide`
- 04 Reparameterisation tricks: local reparameterisation, flipout, weight norm [D.19] new, on `DenseFlipout`, `DenseReparameterization` (local reparameterisation and weight norm are unverified)

**Part 16 · Bayesian layers** (pyrox-nn, edward2-style)
- 00 Variational dropout with learned rates [D.31] new, on `DenseVariationalDropout`
- 01 Deterministic variational inference: analytic moment propagation [D.32] new, on `DenseDVI`
- 02 Rank-1 layers and BatchEnsemble [D.33] new, on `DenseRank1`
- 03 Heteroscedastic output layers: low-rank plus diagonal noise [D.34] new, on `MCSoftmaxDenseFA`, `MCSigmoidDenseFA`
- 04 Horseshoe shrinkage and ARD [D.35] new, on `DenseHierarchical`
- 05 Noise contrastive priors [D.36] new, on `NCPNormalOutput`, `DenseNCP`
- 06 Bayesian attention [D.41] new, on `MultiHeadAttentionBE` (a variational attention layer is missing)

**Part 17 · Distance-aware uncertainty** (pyrox-nn on geonnax)
- 00 The random-feature GP output layer and its Laplace covariance [D.28, B.17] new, on `RandomFeatureGaussianProcess`, `LaplaceRandomFeatureCovariance`
- 01 SNGP: spectral normalisation and the GP head, for classification [D.48, B.16] new, on geonnax `SpectralNormalization`
- 02 DUE: spectral normalisation and an inducing-point GP head [D.49] new (that pyrox-gp's `SparseGPPrior` can sit on a network feature extractor is unverified)

**Part 18 · Ensembles** (pyrox core)
- 00 Deep ensembles [E.1] new, on `ensemble_map`, `ensemble_predict`
- 01 Hyper-deep ensembles on rank-1 layers [E.6] new (`DenseRank1`; pipekit-train's `HyperSweep` is the sweep half)
- 02 Deep ensembles against mean-field VI and Laplace: a calibration shootout [E.7] new

**Part 19 · Bayesian neural fields** (pyrox-nn)
- 00 A Bayesian SIREN [G.1] exists P `siren_inr` (the mean-field-weights part is unverified)
- 01 A Bayesian INR by last-layer Laplace on a SIREN [G.2] new
- 02 The BNF layer family and the `BNFEstimator` runners [G.5] new (code in `pyrox_nn.api`; no notebook)
- 03 The Bayesian neural fields flagship demo [G.6] new

**Links out**
- pyrox Part 5.02 Laplace, Part 5.03 Gauss–Newton: the mechanics behind Part 15.
- pyrox Part 3.04 Guide families: the variational families used in Part 12.09 and Part 14.08.
- pyrox Part 9.00 Three ways to write a GP model: the three model-writing patterns the masterclass reuses.
- pyrox Part 9.03 Ensemble primitives and Part 9.04 Ensemble MAP and VI runners: the substrate of Part 18.
- pyrox Part 4.01 Random-feature GPs, Part 4.02 Hilbert-space GPs, Part 4.03 Variational Fourier features: the GP side of Part 11 and Part 14.
- pyrox Part 0.03 Deep kernels: the NN-warped alternative to Model 7.
- pyrox Part 10.00 Scoring a GP's predictions: the scores used in Part 14.09 and Part 18.02.
- gaussx Part 2.02 Newton, Gauss–Newton and GGN diagonals: the curvature objects behind Part 15.
- gaussx Part 2.04 Natural-gradient VI: the natural-gradient step for Part 14.08.
- gaussx Part 4.00 Bayesian linear regression as a linear-Gaussian update: the closed form that Part 11 and Model 1 compare against.
- kernellib Part 2.00 Random Fourier and orthogonal random features: the feature maps Part 11 builds on.
- argminax Part 0.00 Laplace and the evidence of a Gaussian model: the evidence behind Part 11.01 and Part 15.00.
- diagnostix Part 0.04 Reliability diagrams and calibration error for regression and classification: how Part 14.09 and Part 18.02 are scored.
- geonnax Part 7.00 Heteroscedastic regression heads: the deterministic heads under the Bayesian ones in Part 11.03 and Part 16.03.
- pipekit docs notebooks `pipekit_train_numpyro_svi`, `pipekit_train_numpyro_mcmc`, `pipekit_train_blackjax` (no numbered series): fitting the same Bayesian regression with three engines, for Part 14.00 and Part 14.03.
- gauss_flows `gauss_flows_maps.bijections` (no numbered series): the bijections for Part 12.03 and Part 15.03.
- integrix `pareto_smoothed_log_weights` (no numbered series): PSIS for Part 13.06.

(tutorials-bnn-gaussx)=
## gaussx: the Gaussian and structured linear algebra (3 notebooks)

**Part 4 · Bayesian linear models** (gaussx-infer)
- 00 Bayesian linear regression as a linear-Gaussian update [A.1] new, on `linear_gaussian_update`, `conditional`
- 01 Sequential and online linear models with natural-parameter steps [A.3] new, on `blr_diag_update`, `blr_full_update` (these are damped Bayesian-learning-rule steps; the Sherman–Morrison rank-1 form named in the master list is unverified, and gaussx Part 0.03 already covers sequential Bayesian updates)
- 02 Online logistic regression: a Laplace step with a rank-1 covariance update [B.5] new

**Links out**
- gaussx Part 0.03 Bayesian updates, sequential and batch: the Gaussian update this part builds on.
- gaussx Part 0.02 Parameterisations: the natural form used in 4.01.
- pyrox Part 11.00 Bayesian linear regression in precision form: the NumPyro version of the same model.
- pyrox Part 12.04 Bayesian logistic regression: the likelihood side of 4.02.

(tutorials-bnn-kernellib)=
## kernellib: kernels and kernel methods (1 notebook)

**Part 4 · Kernel regression at scale** (kernellib)
- 04 Kernel ridge regression, MAP linear regression and the GP mean: three views of one estimator [A.17] new, on `KRR`, `Falkon`

**Links out**
- kernellib Part 4.00 Kernel ridge regression: the estimator itself.
- pyrox Part 1.00 Conditioning and the posterior: the GP view.
- gaussx Part 4.00 Bayesian linear regression as a linear-Gaussian update: the MAP linear model view.

(tutorials-bnn-functax)=
## functax: bases, grids and interpolation (1 notebook)

**Part 0 · Basis expansions**
- 00 Fixed feature maps: polynomial, Fourier, wavelet and Gaussian-bump bases [A.6] new, on `functax.basis` (`rff_forward`, `fourier_features`, `gaussian_window_features`, Legendre, Gabor, wavelet and RBF bases; a Vandermonde polynomial basis is unverified, Legendre is the polynomial family)

**Links out**
- pyrox Part 11.02 Random Fourier features as a shallow network: where a fixed map becomes a layer.
- gaussx Part 4.00 Bayesian linear regression as a linear-Gaussian update: fitting the coefficients with uncertainty.

(tutorials-bnn-geonnax)=
## geonnax: deterministic network cores and encoders (3 notebooks)

**Part 7 · Output heads and constraints**
- 00 Heteroscedastic regression heads with the Gaussian NLL [A.19] new, on `GaussianRegressionHead`, `HeteroscedasticHead`
- 01 Mixture density networks [A.20] new, on `MixtureOfGaussiansDenseHead`
- 02 Spectral normalisation and other regularisers read as priors [D.3] new, on `SpectralNormalization` (a Jacobian penalty is missing)

**Links out**
- pyrox Part 11.03 Heteroscedastic RFF with a mean and log-noise head: the Bayesian head.
- pyrox Part 1.05 Heteroscedastic noise: the GP version of 7.00.
- pyrox Part 17.01 SNGP: the use of spectral normalisation in a distance-aware model.

(tutorials-bnn-argminax)=
## argminax: optimisation with uncertainty at the minimum (3 notebooks)

argminax owns the Laplace, evidence and Bayesian-learning-rule names (`argminax.curvature`, `argminax.diagnose`, `argminax.blr`), so three rows go there.

**Part 0 · Gaussian posteriors at and around a minimum**
- 00 Laplace approximation of logistic regression [B.10] new, on `laplace_mode`, `Laplace`, `evidence`, `optimize_prior_precision`
- 01 Low-rank and full-rank Gaussian posteriors by the Bayesian learning rule [D.17] new, on `blr_low_rank`, `blr_full_rank`, `blr_posterior` (existing notebook `blr_walkthrough` is the starting point)
- 02 Continual learning: the posterior of one task as the prior of the next [D.47] new, on `argminax.blr` with `blr_posterior` (the prior is isotropic around a given mean, which is what carrying a posterior forward needs; whether a non-isotropic carry works is unverified)

**Links out**
- gaussx Part 2.02 Newton, Gauss–Newton and GGN diagonals: the curvature that Laplace uses.
- gaussx Part 2.04 Natural-gradient VI: the same natural-gradient idea without an optimiser.
- pyrox Part 5.02 Laplace: the GP use of the same machinery.
- pyrox Part 15.00 Last-layer Laplace: the network use.

(tutorials-bnn-diagnostix)=
## diagnostix: scores and metrics (1 notebook)

**Part 0 · Probabilistic skill scores**
- 04 Reliability diagrams and calibration error for regression and classification [F.1, B.18] new, on `reliability`, `coverage`, `calibration_ranks`, `brier_score` (an ECE number is not a named score in diagnostix; unverified whether `reliability` returns it)

**Links out**
- pyrox Part 10.00 Scoring a GP's predictions: the CRPS and coverage side.
- pyrox Part 14.09 Calibration and predictive shootout across the nine models: the use of these scores.

(tutorials-bnn-elsewhere)=
## Owned elsewhere (listed, not scoped)

Items [the GP page](#tutorials-gp) already places (flagged 🔁 in the master list unless stated):

- [A.7] Spectral kernel models, visual guide → pyrox Part 4.00 [GP 7.5]
- [A.8] Random Fourier features to SSGP to VSSGP → pyrox Part 4.01 [GP 7.8]
- [A.10] SSGP, the sparse spectrum GP (not flagged, but pyrox Part 4.01's title names SSGP and [GP 7.7] is the same item) → pyrox Part 4.01
- [A.13] VSSGP, a variational posterior over RFF frequencies (not flagged, same as [GP 7.17]) → pyrox Part 4.01
- [A.14] Orthogonal random features (not flagged, same as [GP 7.11]) → kernellib Part 2.00
- [A.15] HSGP → pyrox Part 4.02 [GP 7.12]
- [A.16] Whitened SVGP as Bayesian linear regression → gaussx Part 2.05 (port G `whitened_svgp`), with pyrox Part 3.01
- [A.44] Three-pattern regression masterclass → pyrox Part 9.00
- [B.13] Expectation propagation for classification → pyrox Part 5.06
- [C.4] Deep kernels → pyrox Part 0.03
- [C.8] Pathwise sampling for BNNs → pyrox Part 7.00 and gaussx Part 2.06 (the BNN case, sampling from `LastLayerLaplace`, has no sampler yet; `predict` returns moments)
- [D.4] Laplace mechanics → pyrox Part 5.02
- [D.5] Gauss–Newton → pyrox Part 5.03
- [D.6] Quasi-Newton site updates → pyrox Part 5.04
- [D.7] Posterior linearisation → pyrox Part 5.05
- [D.8] Hutchinson Hessian and GGN diagonals → gaussx Part 2.02
- [D.13] Moment-matching predictive, unscented → gaussx Part 2.01
- [D.14] Variational guides → pyrox Part 3.04
- [D.15] Natural-gradient VI → gaussx Part 2.04
- [E.2] Ensemble primitives → pyrox Part 9.03
- [E.3] EnsembleMAP and EnsembleVI runners → pyrox Part 9.04
- [E.4] Ensemble runner by vmap over PRNG keys (not flagged; it is the same code as the runners, shipped as `EnsembleMAP` and `EnsembleVI`) → pyrox Part 9.04
- [F.3] NLPD, CRPS and coverage diagnostics → pyrox Part 10.00

Applied case studies, which stay in the research notebook (`projects/bayesian_nns`):

- [H.1] Last-layer Bayesian NN on the UCI regression suite (needs data downloads)
- [H.2] Deep RFF on geophysical and climate data (port and extend P `deep_random_fourier_features`)
- [H.3] The scalable spectral GP demo, 5k points, dense GP against VFF (a benchmark of pyrox Part 4.03)
- [H.4] BNN emulator for a numerical simulator
- [H.5] Bayesian PINN for Burgers, heat and shallow water (waits on the missing PINN losses)
- [H.6] Bayesian operator learning with DeepONet or FNO (geonnax has deterministic `FNO`, `SFNO`; a Bayesian spectral layer and a DeepONet are missing)
- [H.7] BNN for image regression and denoising (waits on the missing Bayesian convolution)
- [H.8] Probabilistic super-resolution via RFF or INR

(tutorials-bnn-missing)=
## Missing (reported, not written)

- [B.3, B.4, B.7] Pólya–Gamma augmentation (conjugate Gibbs for logistic regression, stick-breaking for multinomial) and the Jaakkola–Jordan bound: no code in the stack.
- [B.15] A last-layer Bayesian classifier: `last_layer_laplace` takes a Gaussian noise `sigma` only, so a Bernoulli or softmax GGN is absent.
- [C.1, C.2] Infinite-width limits, NNGP and the neural tangent kernel. The arc-cosine kernel itself is also missing in kernellib [GP 2.7].
- [C.6, G.4] Prior matching: BNN and INR functional priors that match a target GP.
- [D.9, D.11, D.12, D.20] KFAC GGN, SWAG, subspace inference by PCA of the SGD trajectory, and functional VI.
- [D.22, D.23, D.24, D.25] SGLD and SG-HMC (named as planned and currently raising in `pipekit_train.backends.blackjax`), SVGD, multi-chain pooling, and R-hat and MCMC diagnostics (`diagnostix.effective_sample_size` is a lag-one climate estimate, not a chain ESS).
- [D.37, D.38, D.39, D.40] Bayesian convolution and recurrent layers: Conv2DReparameterization, Conv2DFlipout, Bayesian LSTM and GRU. geonnax has deterministic `ConvLSTMCell`, `ConvGRUCell` and `scan_cell`; pyrox-nn has no Bayesian versions.
- [A.21, A.22] Quantile, pinball and expectile regression, and censored, Tobit and survival likelihoods.
- [A.26, A.27, A.28, A.29, A.30, A.31] Constraints and physics: monotone and convex output heads (softplus covers positivity only), augmented Lagrangian, Bayesian PINN and its residual losses, boundary and initial-condition penalties, conservation and symmetry penalties, smoothness and TV priors on outputs (functax `project.Variational` is a Gaussian smoothness fit, not an output prior).
- [B.19, F.2] Post-hoc calibration: temperature scaling on a Bayesian posterior.
- [B.20, F.4, F.5, F.6] Uncertainty decomposition and decisions: predictive entropy and mutual information, OOD detection (`diagnostix.roc` covers only the scoring half), BALD and max-entropy acquisition (`argminax.bayesopt` has EI, PI and LCB only), selective prediction.
- [E.5] Snapshot and cyclical-LR ensembles: nothing collects snapshots from one run.
- [G.3] Bayesian NeRF: no NeRF code in the stack.
