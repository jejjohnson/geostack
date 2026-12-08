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
Part numbers continue the series of the GP page and the map: pyrox Parts 15–23, gaussx Part 7, kernellib Part 4.04, geonnax Part 7 and diagnostix Part 0.04.
A pointer such as `pyrox Part 10.02` means that part of the merged series.

(tutorials-bnn-pyrox)=
## pyrox: Bayesian neural networks and parametric Bayes (60 notebooks)

These parts assume [pyrox Part 1](#tutorials-gp-pyrox-1) on the GP page, which writes a model as a NumPyro program and runs MAP and NUTS on it; every network below is written the same way.

(tutorials-bnn-pyrox-15)=
### Part 15 · Bayesian regression on features (pyrox-gauss, pyrox-nn)

Bayesian linear regression in precision form is the model that fixed, random and spectral feature maps all plug into, so the part moves from the exact posterior to features that stand in for a kernel.

**Key equations**
- Precision form: $\gmat{\Lambda} = \gmat{\Phi}^\top \mat{R}^{-1} \gmat{\Phi} + \mat{S}_0^{-1}$, $\gvect{\eta} = \gmat{\Phi}^\top \mat{R}^{-1} \vect{y} + \mat{S}_0^{-1} \gvect{\mu}_0$
- Linear model: $f(\vect{x}) = \gvect{\phi}(\vect{x})^\top \vect{w}$ with fixed $\gvect{\phi}: \mathbb{R}^d \to \mathbb{R}^D$
- Random Fourier features: $\gvect{\phi}(\vect{x}) = \sqrt{2/D} \cos(\gmat{\Omega}^\top \vect{x} + \vect{b})$, $\gvect{\omega} \sim S(\gvect{\omega})$, $k(\vect{x}, \vect{x}') \approx \gvect{\phi}(\vect{x})^\top \gvect{\phi}(\vect{x}')$
- Arc-cosine kernel: $k_n(\vect{x}, \vect{x}') = \frac{1}{\pi} \Vert \vect{x} \Vert^n \Vert \vect{x}' \Vert^n J_n(\theta)$
- Hilbert-space GP: $k(\vect{x}, \vect{x}') \approx \sum_{j=1}^{M} S(\sqrt{\lambda_j}) \phi_j(\vect{x}) \phi_j(\vect{x}')$, with $(\lambda_j, \phi_j)$ Laplacian eigenpairs
- Empirical Bayes: $\hat{\alpha} = \arg\max_\alpha \log p(\vect{y} \mid \alpha)$ for the prior scale

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Bayesian linear regression in precision form with `MultivariateNormalPrecision` | A.2 | port R `gaussian_processes/notebooks/10_ppl/numpyro_precision` | precision form, natural parameters, NumPyro model |
| 01 | Empirical Bayes for linear models: type-II ML for the prior scale and the evidence | A.5 | new, on `last_layer_laplace`, `LastLayerLaplace.optimize_prior_precision` | type-II ML, evidence, prior scale; noise scale unverified |
| 02 | Random Fourier features as a shallow network: fixed, learned and ensembled | A.9 | exists P `rff_as_neural_networks` | fixed, learned and ensembled frequencies |
| 03 | Heteroscedastic RFF with a mean and log-noise head | A.11 | new, on `RBFFourierFeatures`, `GaussianRegressionHead` | mean head, log-noise head |
| 04 | The arc-cosine kernel and its random features | C.3 | new, on `ArcCosineFourierFeatures` | infinite-width link, feature map of the kernel |
| 05 | Shared spectral bases: Laplacian eigenfunctions behind VFF and HSGP | C.9 | new, on `HSGPFeatures`, `pyrox_gp._basis` | Laplacian eigenfunctions, spectral density, shared code |
| 06 | Prior predictive checks for BNNs | C.7 | new | sample the prior, look at the functions |

**Note on 00.** The GP list calls it G `numpyro_precision` [GP 11.2], but the notebook is in the research notebook and the class now lives in pyrox-gauss.

**Note on 01.** `last_layer_laplace` is exact for a linear head, and learning the noise scale is unverified.

**Note on 04.** The kernel itself is missing in kernellib, see [the GP page](#tutorials-gp).

**Note on 05.** A design-level item; the tutorial shows the shared code.

(tutorials-bnn-pyrox-16)=
### Part 16 · Likelihoods and classification (pyrox core, pyrox-gp)

The Gaussian head is one likelihood among many, and swapping it for a robust, count, warped or Bernoulli likelihood turns the same latent model into regression, point-process or classification models.

**Key equations**
- Gaussian noise: $y = f(\vect{x}) + \varepsilon$, $\varepsilon \sim \mathcal{N}(0, \sigma^2)$; Student-t with $\nu$ and Laplace noise for heavy tails
- Log-Gaussian Cox process: $\lambda(\vect{x}) = \exp f(\vect{x})$, counts $y \sim \mathrm{Poisson}(\lambda)$
- Warped regression: $g(y) = f(\vect{x})$ with $g$ a monotone bijection (Box–Cox, normalizing flow)
- Logistic: $y_i \sim \mathrm{Bernoulli}(\sigma(\gvect{\phi}(\vect{x}_i)^\top \vect{w}))$; probit uses $\Phi$ in place of $\sigma$
- Softmax: $y \sim \mathrm{Cat}(\mathrm{softmax}(\mat{W}^\top \gvect{\phi}(\vect{x})))$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Gaussian, Student-t and Laplace likelihoods: robust regression | A.18 | new, on `DistLikelihood`, `pyrox_gp.StudentTLikelihood` | heavy tails, robustness, ν |
| 01 | Log-Gaussian Cox process: spatial point-process intensity | A.23 | new, on `pyrox_gp.PoissonLikelihood` or `pyrox_lgm.Poisson` | λ = exp f, Poisson counts, spatial intensity |
| 02 | Warped regression with a Box–Cox transform | A.24 | new, on `WarpedGaussianLikelihood` | monotone bijection, Box–Cox |
| 03 | Warped regression with a normalizing-flow bijection | A.25 | new, on `WarpedGaussianLikelihood` and gauss_flows bijections | flow bijection, change of variables |
| 04 | Bayesian logistic regression, Bishop §4.5 | B.1 | new, on `DistLikelihood` | Bernoulli likelihood, Bishop §4.5 |
| 05 | Probit against logit | B.2 | new | link function, Φ against σ |
| 06 | Bayesian softmax regression | B.6 | new | categorical likelihood, softmax weights |
| 07 | Ordinal regression with a cumulative link | B.8 | new | cumulative link, ordered thresholds (NumPyro distributions only) |
| 08 | Multi-label classification: independent against structured priors | B.9 | new | independent labels against shared prior (NumPyro distributions only) |
| 09 | Variational logistic and softmax regression | B.11 | new | mean-field and full-rank guides, ELBO |
| 10 | HMC and NUTS for small Bayesian classifiers | B.12 | new | gradient-based sampling, small classifiers |
| 11 | Random features with Bayesian logistic regression | B.14 | new | kernel classification, RFF features |

**Note on 03.** Whether `WarpedGaussianLikelihood` accepts a flow bijection is unverified.

**Note on 05.** NumPyro distributions only, no pyrox name beyond `DistLikelihood`.

(tutorials-bnn-pyrox-17)=
### Part 17 · Point estimates, priors and tempering (pyrox core, pyrox-nn)

A point estimate is the posterior with its mass thrown away, so the part reads regularisers as priors and then adds temperature, annealing and checks that ask whether the prior was any good.

**Key equations**
- MLE: $\hat{\gvect{\theta}} = \arg\max_{\gvect{\theta}} \prod_i p(y_i \mid \vect{x}_i, \gvect{\theta})$
- MAP: $\hat{\gvect{\theta}} = \arg\max_{\gvect{\theta}} p(\gvect{\theta}) \prod_i p(y_i \mid \vect{x}_i, \gvect{\theta})$; L2 ridge is a Gaussian prior, L1 lasso a Laplace prior, elastic net their sum
- Tempered ELBO: $\mathcal{L}_\beta = \mathbb{E}_q[\log p(\vect{y} \mid \gvect{\theta})] - \beta \mathrm{KL}(q(\gvect{\theta}) \Vert p(\gvect{\theta}))$
- Cold posterior: $p_T(\gvect{\theta} \mid \mathcal{D}) \propto p(\gvect{\theta} \mid \mathcal{D})^{1/T}$ with $T < 1$
- Model averaging: $p(y_* \mid \vect{x}_*, \mathcal{D}) = \int p(y_* \mid \vect{x}_*, \gvect{\theta}) p(\gvect{\theta} \mid \mathcal{D}) \mathrm{d}\gvect{\theta}$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | MLE against MAP on one architecture | D.1 | new, on `ensemble_map` | same architecture, prior-tuning sweep |
| 01 | Regularisation as a prior: L2, L1 and elastic net | D.2 | new | L2 ↔ Gaussian, L1 ↔ Laplace, elastic net |
| 02 | Prior elicitation: Gaussian, Laplace, horseshoe, mixture | D.44 | new, on `DenseVariational` | Gaussian, Laplace, horseshoe, mixture priors (user prior factory) |
| 03 | Cold posteriors | D.42 | new | tempering the posterior, prior weight |
| 04 | KL annealing and the β-tempered ELBO | A.32, D.43 | new | β on the KL term, annealing schedule |
| 05 | Posterior predictive checks and residual diagnostics | D.45 | new | replicated data, residuals |
| 06 | Bayesian model averaging, marginal likelihood, WAIC and LOO | D.46 | new | evidence, WAIC, LOO; BNN case unverified |

**Note on 03.** The tempering weight is `prior_weight` in the estimators.

**Note on 06.** `pyrox_lgm.diagnostics` has WAIC and CPO for LGMs; PSIS is in integrix; for a BNN this is unverified.

(tutorials-bnn-pyrox-18)=
### Part 18 · The regression masterclass in nine models (pyrox, pyrox-nn)

Nine models fit the same regression data, from exact Bayesian linear regression to mean-field VI, so each method is read against the others on one dataset.

**Key equations**
- Polynomial features: $\gvect{\phi}(x) = (1, x, \ldots, x^{D-1})$, linear model as in Part 15
- ELBO: $\log p(\vect{y}) \geq \mathbb{E}_q[\log p(\vect{y}, \gvect{\theta})] - \mathbb{E}_q[\log q(\gvect{\theta})]$
- Mean-field family and reparameterisation: $q(\gvect{\theta}) = \prod_j \mathcal{N}(\theta_j; m_j, s_j^2)$, $\theta_j = m_j + s_j \epsilon_j$
- MC dropout: $p(y_* \mid \vect{x}_*) \approx \frac{1}{S} \sum_{s=1}^{S} p(y_* \mid \vect{x}_*, \hat{\gvect{\theta}} \odot \vect{z}_s)$ with masks $\vect{z}_s$
- Stacked random features: $\vect{h}_{\ell+1} = \sqrt{2/D} \cos(\gmat{\Omega}_\ell \vect{h}_\ell + \vect{b}_\ell)$
- Last-layer Bayes: $f(\vect{x}) = \vect{w}^\top \vect{h}(\vect{x})$ with a Gaussian posterior on $\vect{w}$ only

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Model 1: Bayesian linear regression with polynomial features, exact and by NUTS | A.4, A.33 | new | exact against NUTS, polynomial basis |
| 01 | Model 2: a MAP network by SVI with `AutoDelta` | A.34, A.43 | new | point estimate, AutoDelta, deterministic baseline |
| 02 | Model 3: MC dropout as approximate Bayes | A.35, D.30 | new | dropout masks at test time |
| 03 | Model 4: a small BNN by NUTS | A.36, D.21 | new | weight-space sampling, small network |
| 04 | Model 5: SVR through random Fourier features | A.37 | new | BLR on random features |
| 05 | Model 6: an RFF GP with a hierarchical prior on the signal variance | A.38, A.12 | new | hierarchical prior, signal variance |
| 06 | Model 7: a deep GP by stacked random Fourier layers | A.39, C.5 | exists P `deep_random_fourier_features` | stacked random Fourier layers |
| 07 | Model 8: last-layer Bayes, a linear head on penultimate features | A.40, D.27 | new | BLR on penultimate features |
| 08 | Model 9: mean-field VI over all weights, Bayes by backprop | A.41, D.16 | new, on `DenseReparameterization` | Bayes by backprop, reparameterisation |
| 09 | Calibration and predictive shootout across the nine models | A.42, H.9 | new | calibration, predictive scores across nine models |
| 10 | The same nine models for classification | H.10 | new | same models, Bernoulli head |
| 11 | The `EstimatorBase` facade | A.45 | new | estimator facade; code only, no notebook |

**Note on 02.** Pyrox dropped `MCDropout`; use `equinox.nn.Dropout` with `inference=False`.

(tutorials-bnn-pyrox-19)=
### Part 19 · Posteriors of a trained network (pyrox-nn, pyrox-flows)

A Gaussian fitted at the MAP of a trained network is the cheapest posterior, and the choices are which weights it covers and how the predictive is formed from it.

**Key equations**
- Laplace: $q(\gvect{\theta}) = \mathcal{N}(\hat{\gvect{\theta}}, -\mat{H}^{-1})$, $\mat{H} = \nabla^2 \log p(\gvect{\theta} \mid \mathcal{D})$
- Generalised Gauss–Newton: $\mat{H} \approx \mat{J}^\top \mat{R} \mat{J}$
- Linearised predictive: $f_{\gvect{\theta}}(\vect{x}) \approx f_{\hat{\gvect{\theta}}}(\vect{x}) + \mat{J}_{\hat{\gvect{\theta}}}(\vect{x}) (\gvect{\theta} - \hat{\gvect{\theta}})$
- Flow posterior: $\gvect{\theta} = T_\psi(\vect{z})$, $\vect{z} \sim p_0$, $\log q(\gvect{\theta}) = \log p_0(\vect{z}) - \log |\det \partial T_\psi / \partial \vect{z}|$
- Local reparameterisation: $b_{nj} \sim \mathcal{N}(\sum_i x_{ni} \mu_{ij}, \sum_i x_{ni}^2 \sigma_{ij}^2)$ for each pre-activation

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Last-layer Laplace | D.26 | new, on `last_layer_laplace` | Laplace on the head, Gaussian noise only (Gaussian noise only) |
| 01 | Linearised Laplace predictive on a small network | D.10 | new, on `last_layer_laplace` with a filter selecting every weight | Jacobian of the network, dense for small nets |
| 02 | Subnetwork inference | D.29 | new, on the `param_filter` of `last_layer_laplace` | Gaussian on a subset of weights |
| 03 | Normalizing-flow posteriors over weights | D.18 | new, on `pyrox_flows.FlowGuide` | flexible q over weights, change of variables |
| 04 | Reparameterisation tricks: local reparameterisation, flipout, weight norm | D.19 | new, on `DenseFlipout`, `DenseReparameterization` | local reparameterisation, flipout, weight norm |

**Note on 01.** The Jacobian is dense: small networks only.

**Note on 04.** Local reparameterisation and weight norm are unverified.

(tutorials-bnn-pyrox-20)=
### Part 20 · Bayesian layers (pyrox-nn, edward2-style)

Edward2-style layers put the uncertainty inside the architecture, each with its own prior or noise structure and a cheap way to propagate it.

**Key equations**
- Variational dropout: weight $w_{ij} \sim \mathcal{N}(\mu_{ij}, \alpha_{ij} \mu_{ij}^2)$ with learned rate $\alpha_{ij}$
- Rank-1 perturbation: $\mat{W}_m = \mat{W} \circ (\vect{r}_m \vect{s}_m^\top)$ for ensemble member $m$
- Heteroscedastic noise: $\gmat{\Sigma}(\vect{x}) = \mat{V}(\vect{x}) \mat{V}(\vect{x})^\top + \mathrm{diag}(\vect{d}(\vect{x}))$, low rank plus diagonal
- Horseshoe: $w_j \sim \mathcal{N}(0, \tau^2 \lambda_j^2)$, $\lambda_j, \tau \sim \mathrm{Cauchy}^+(0, 1)$
- Attention: $\mathrm{softmax}(\mat{Q} \mat{K}^\top / \sqrt{d}) \mat{V}$ with random projections
- Deterministic VI: propagate the mean and variance of each activation analytically instead of sampling

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Variational dropout with learned rates | D.31 | new, on `DenseVariationalDropout` | learned per-weight rates |
| 01 | Deterministic variational inference: analytic moment propagation | D.32 | new, on `DenseDVI` | analytic moments, no sampling |
| 02 | Rank-1 layers and BatchEnsemble | D.33 | new, on `DenseRank1` | shared W, rank-1 members, BatchEnsemble |
| 03 | Heteroscedastic output layers: low-rank plus diagonal noise | D.34 | new, on `MCSoftmaxDenseFA`, `MCSigmoidDenseFA` | factor-analysis noise, MC softmax and sigmoid |
| 04 | Horseshoe shrinkage and ARD | D.35 | new, on `DenseHierarchical` | local and global shrinkage, ARD |
| 05 | Noise contrastive priors | D.36 | new, on `NCPNormalOutput`, `DenseNCP` | prior on the outputs, noise contrastive |
| 06 | Bayesian attention | D.41 | new, on `MultiHeadAttentionBE` | random attention weights; variational layer missing |

(tutorials-bnn-pyrox-21)=
### Part 21 · Distance-aware uncertainty (pyrox-nn on geonnax)

A distance-aware output layer replaces the softmax head by a GP in feature space, so that uncertainty grows away from the training data.

**Key equations**
- Random-feature GP head: $f(\vect{x}) = \gvect{\beta}^\top \gvect{\phi}(\vect{h}(\vect{x}))$, $\gvect{\phi}(\vect{h}) = \sqrt{2/D} \cos(\gmat{\Omega} \vect{h} + \vect{b})$
- Laplace covariance (binary case): $\gmat{\Sigma} = (\mat{I} + \sum_i p_i (1 - p_i) \gvect{\phi}_i \gvect{\phi}_i^\top)^{-1}$
- Spectral normalisation: $\mat{W} \leftarrow \mat{W} \cdot \min(1, c / \Vert \mat{W} \Vert_2)$ keeps the feature map distance-preserving
- Inducing-point head: a sparse GP on the network features, as in DUE

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | The random-feature GP output layer and its Laplace covariance | D.28, B.17 | new, on `RandomFeatureGaussianProcess`, `LaplaceRandomFeatureCovariance` | random features, Laplace covariance |
| 01 | SNGP: spectral normalisation and the GP head, for classification | D.48, B.16 | new, on geonnax `SpectralNormalization` | bi-Lipschitz features, GP head, classification |
| 02 | DUE: spectral normalisation and an inducing-point GP head | D.49 | new | spectral norm plus inducing-point GP |

**Note on 02.** That pyrox-gp's `SparseGPPrior` can sit on a network feature extractor is unverified.

(tutorials-bnn-pyrox-22)=
### Part 22 · Ensembles (pyrox core)

An ensemble of independently trained networks approximates the posterior by its modes, and the part asks what extra diversity and which rival methods change.

**Key equations**
- Ensemble predictive mean: $\mu_*(\vect{x}) = \frac{1}{M} \sum_{m=1}^{M} \mu_m(\vect{x})$
- Ensemble predictive variance: $\sigma_*^2(\vect{x}) = \frac{1}{M} \sum_{m=1}^{M} (\sigma_m^2(\vect{x}) + \mu_m^2(\vect{x})) - \mu_*^2(\vect{x})$
- Rank-1 members: shared $\mat{W}$ with per-member $\vect{r}_m \vect{s}_m^\top$ as in Part 20
- Calibration comparison: the same scores for ensembles, mean-field VI and Laplace

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Deep ensembles | E.1 | new, on `ensemble_map`, `ensemble_predict` | independent MAP fits, mixture of Gaussians |
| 01 | Hyper-deep ensembles on rank-1 layers | E.6 | new | rank-1 members, hyperparameter sweep |
| 02 | Deep ensembles against mean-field VI and Laplace: a calibration shootout | E.7 | new | ensembles, MFVI and Laplace on one scoreboard |

**Note on 01.** The substrate is `DenseRank1`; pipekit-train's `HyperSweep` is the sweep half.

(tutorials-bnn-pyrox-23)=
### Part 23 · Bayesian neural fields (pyrox-nn)

A neural field is a network from coordinates to values, and putting a posterior on its weights gives an image or surface with an uncertainty map.

**Key equations**
- SIREN layer: $\vect{h}_{\ell+1} = \sin(\omega_0 (\mat{W}_\ell \vect{h}_\ell + \vect{b}_\ell))$, $f(\vect{x}) = \mat{W}_L \vect{h}_L + \vect{b}_L$
- Mean-field weights: $q(\gvect{\theta}) = \prod_j \mathcal{N}(\theta_j; m_j, s_j^2)$ as in Part 18
- Last-layer Laplace on the SIREN features: $\vect{w} \sim \mathcal{N}(\hat{\vect{w}}, -\mat{H}_{\vect{w}}^{-1})$ as in Part 19

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | A Bayesian SIREN | G.1 | exists P `siren_inr` | sine activations, mean-field weights unverified (the mean-field-weights part is unverified) |
| 01 | A Bayesian INR by last-layer Laplace on a SIREN | G.2 | new | last-layer Laplace, uncertainty over an image |
| 02 | The BNF layer family and the `BNFEstimator` runners | G.5 | new | BNF layers, estimator runners; code only, no notebook |
| 03 | The Bayesian neural fields flagship demo | G.6 | new | flagship demo |

**Links out**
- pyrox Part 10.02 Laplace, Part 10.03 Gauss–Newton: the mechanics behind Part 19.
- pyrox Part 8.04 Guide families: the variational families used in Part 16.09 and Part 18.08.
- pyrox Part 1.01 Three ways to write the moment form: the three model-writing patterns the masterclass reuses.
- pyrox Part 13.01 Ensemble primitives and Part 13.02 Ensemble MAP and VI runners: the substrate of Part 22.
- pyrox Part 9.00 Random-feature GPs, Part 9.01 Hilbert-space GPs, Part 9.02 Variational Fourier features: the GP side of Part 15 and Part 18.
- pyrox Part 2.03 Deep kernels: the NN-warped alternative to Model 7.
- pyrox Part 14.00 Scoring a GP's predictions: the scores used in Part 18.09 and Part 22.02.
- gaussx Part 6.02 Newton, Gauss–Newton and GGN diagonals: the curvature objects behind Part 19.
- gaussx Part 6.04 Natural-gradient VI: the natural-gradient step for Part 18.08.
- gaussx Part 7.00 Bayesian linear regression as a linear-Gaussian update: the closed form that Part 15 and Model 1 compare against.
- kernellib Part 3.00 Random Fourier and orthogonal random features: the feature maps Part 15 builds on.
- argminax Part 0.00 Laplace and the evidence of a Gaussian model: the evidence behind Part 15.01 and Part 19.00.
- diagnostix Part 0.04 Reliability diagrams and calibration error for regression and classification: how Part 18.09 and Part 22.02 are scored.
- geonnax Part 7.00 Heteroscedastic regression heads: the deterministic heads under the Bayesian ones in Part 15.03 and Part 20.03.
- pipekit docs notebooks `pipekit_train_numpyro_svi`, `pipekit_train_numpyro_mcmc`, `pipekit_train_blackjax` (no numbered series): fitting the same Bayesian regression with three engines, for Part 18.00 and Part 18.03.
- gauss_flows `gauss_flows_maps.bijections` (no numbered series): the bijections for Part 16.03 and Part 19.03.
- integrix `pareto_smoothed_log_weights` (no numbered series): PSIS for Part 17.06.

(tutorials-bnn-gaussx)=
## gaussx: the Gaussian and structured linear algebra (3 notebooks)

(tutorials-bnn-gaussx-7)=
### Part 7 · Bayesian linear models (gaussx-infer)

A linear model with Gaussian noise and a Gaussian prior is a linear-Gaussian update, and sequential data are the same update applied one batch at a time.

**Key equations**
- Posterior: $\gmat{\Sigma} = (\gmat{\Phi}^\top \mat{R}^{-1} \gmat{\Phi} + \mat{S}_0^{-1})^{-1}$, $\gvect{\mu} = \gmat{\Sigma} \gmat{\Phi}^\top \mat{R}^{-1} \vect{y}$
- Predictive: $p(y_* \mid \vect{x}_*, \mathcal{D}) = \mathcal{N}(\gvect{\phi}(\vect{x}_*)^\top \gvect{\mu}, \gvect{\phi}(\vect{x}_*)^\top \gmat{\Sigma} \gvect{\phi}(\vect{x}_*) + \sigma^2)$
- Rank-1 covariance update: $\mat{S}_n = \mat{S}_{n-1} - \frac{\mat{S}_{n-1} \gvect{\phi} \gvect{\phi}^\top \mat{S}_{n-1}}{\sigma^2 + \gvect{\phi}^\top \mat{S}_{n-1} \gvect{\phi}}$ (Sherman–Morrison)
- Logistic Laplace step: $\hat{\vect{w}}$ from one Newton step on the new point, then a rank-1 covariance update

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Bayesian linear regression as a linear-Gaussian update | A.1 | new, on `linear_gaussian_update`, `conditional` | linear-Gaussian update, conditional |
| 01 | Sequential and online linear models with natural-parameter steps | A.3 | new, on `blr_diag_update`, `blr_full_update` | natural-parameter steps, damped learning rule |
| 02 | Online logistic regression: a Laplace step with a rank-1 covariance update | B.5 | new | Laplace step, rank-1 covariance |

**Note on 01.** These are damped Bayesian-learning-rule steps; the Sherman–Morrison rank-1 form named in the master list is unverified, and gaussx Part 0.03 already covers sequential Bayesian updates.

**Links out**
- gaussx Part 0.03 Bayesian updates, sequential and batch: the Gaussian update this part builds on.
- gaussx Part 0.02 Parameterisations: the natural form used in 4.01.
- pyrox Part 15.00 Bayesian linear regression in precision form: the NumPyro version of the same model.
- pyrox Part 16.04 Bayesian logistic regression: the likelihood side of 4.02.

(tutorials-bnn-kernellib)=
## kernellib: kernels and kernel methods (1 notebook)

(tutorials-bnn-kernellib-4)=
### Part 4 · Kernel regression at scale (kernellib)

Kernel ridge regression, MAP linear regression and the GP posterior mean are one estimator written three ways.

**Key equations**
- Kernel ridge: $\hat{f}(\vect{x}) = \vect{k}_*^\top (\mat{K}_{XX} + \lambda \mat{I})^{-1} \vect{y}$
- Equivalence map: kernel ridge with $\lambda = \sigma^2$ equals the GP posterior mean and the MAP linear model in the matching features

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 04 | Kernel ridge regression, MAP linear regression and the GP mean: three views of one estimator | A.17 | new, on `KRR`, `Falkon` | KRR, MAP-BLR, GP mean; Falkon for scale |

**Links out**
- kernellib Part 4.00 Kernel ridge regression: the estimator itself.
- pyrox Part 3.00 Conditioning and the posterior: the GP view.
- gaussx Part 7.00 Bayesian linear regression as a linear-Gaussian update: the MAP linear model view.

(tutorials-bnn-functax)=
## functax: bases, grids and interpolation (1 notebook)

(tutorials-bnn-functax-0)=
### Part 0 · Basis expansions

A fixed feature map turns a nonlinear regression into a linear one, and the choice of family is the modelling decision.

**Key equations**
- Generic linear model: $f(\vect{x}) = \gvect{\phi}(\vect{x})^\top \vect{w}$ with fixed $\gvect{\phi}: \mathbb{R}^d \to \mathbb{R}^D$
- Basis families: polynomial, Legendre, Fourier, wavelet and Gaussian-bump features

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Fixed feature maps: polynomial, Fourier, wavelet and Gaussian-bump bases | A.6 | new, on `functax.basis` | polynomial, Fourier, wavelet, Gaussian-bump bases; Vandermonde unverified |

**Note on 00.** The bases are `rff_forward`, `fourier_features`, `gaussian_window_features`, Legendre, Gabor, wavelet and RBF bases; a Vandermonde polynomial basis is unverified, Legendre is the polynomial family.

**Links out**
- pyrox Part 15.02 Random Fourier features as a shallow network: where a fixed map becomes a layer.
- gaussx Part 7.00 Bayesian linear regression as a linear-Gaussian update: fitting the coefficients with uncertainty.

(tutorials-bnn-geonnax)=
## geonnax: deterministic network cores and encoders (3 notebooks)

(tutorials-bnn-geonnax-7)=
### Part 7 · Output heads and constraints

The deterministic output heads are the point-estimate side of the Bayesian ones: each is a likelihood or a regulariser that a prior can be read from.

**Key equations**
- Heteroscedastic Gaussian NLL: $\frac{1}{2} \log \sigma^2(\vect{x}) + \frac{(y - \mu(\vect{x}))^2}{2 \sigma^2(\vect{x})}$
- Mixture density: $p(y \mid \vect{x}) = \sum_k \pi_k(\vect{x}) \mathcal{N}(y; \mu_k(\vect{x}), \sigma_k^2(\vect{x}))$
- Regulariser as prior: weight decay and spectral norm correspond to a Gaussian prior and a Lipschitz constraint

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Heteroscedastic regression heads with the Gaussian NLL | A.19 | new, on `GaussianRegressionHead`, `HeteroscedasticHead` | mean and variance heads, Gaussian NLL |
| 01 | Mixture density networks | A.20 | new, on `MixtureOfGaussiansDenseHead` | mixture of Gaussians, multimodal outputs |
| 02 | Spectral normalisation and other regularisers read as priors | D.3 | new, on `SpectralNormalization` | spectral norm; Jacobian penalty missing |

**Links out**
- pyrox Part 15.03 Heteroscedastic RFF with a mean and log-noise head: the Bayesian head.
- pyrox Part 3.05 Heteroscedastic noise: the GP version of 7.00.
- pyrox Part 21.01 SNGP: the use of spectral normalisation in a distance-aware model.

(tutorials-bnn-argminax)=
## argminax: optimisation with uncertainty at the minimum (3 notebooks)

argminax owns the Laplace, evidence and Bayesian-learning-rule names (`argminax.curvature`, `argminax.diagnose`, `argminax.blr`), so three rows go there.

(tutorials-bnn-argminax-0)=
### Part 0 · Gaussian posteriors at and around a minimum

A Gaussian at a minimum, its evidence and its natural-gradient refinements are one family, and a posterior that is carried forward becomes the next prior.

**Key equations**
- Laplace evidence: $\log p(\mathcal{D}) \approx \log p(\mathcal{D} \mid \hat{\gvect{\theta}}) + \log p(\hat{\gvect{\theta}}) + \frac{d}{2} \log 2\pi - \frac{1}{2} \log |\mat{H}|$
- Low-rank plus diagonal posterior: $\mat{S} = \mat{V} \mat{V}^\top + \mathrm{diag}(\vect{d})$
- Natural gradient: $\tilde{\nabla} \mathcal{L} = \mat{F}^{-1} \nabla \mathcal{L}$
- Continual learning: $p(\gvect{\theta} \mid \mathcal{D}_{1:t}) \propto p(\mathcal{D}_t \mid \gvect{\theta}) p(\gvect{\theta} \mid \mathcal{D}_{1:t-1})$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Laplace approximation of logistic regression | B.10 | new, on `laplace_mode`, `Laplace`, `evidence`, `optimize_prior_precision` | mode, Hessian, evidence, prior precision |
| 01 | Low-rank and full-rank Gaussian posteriors by the Bayesian learning rule | D.17 | new, on `blr_low_rank`, `blr_full_rank`, `blr_posterior` | Bayesian learning rule, structured covariance |
| 02 | Continual learning: the posterior of one task as the prior of the next | D.47 | new, on `argminax.blr` with `blr_posterior` | posterior as next prior; non-isotropic carry unverified |

**Note on 01.** Existing notebook `blr_walkthrough` is the starting point.

**Note on 02.** The prior is isotropic around a given mean, which is what carrying a posterior forward needs; whether a non-isotropic carry works is unverified.

**Links out**
- gaussx Part 6.02 Newton, Gauss–Newton and GGN diagonals: the curvature that Laplace uses.
- gaussx Part 6.04 Natural-gradient VI: the same natural-gradient idea without an optimiser.
- pyrox Part 10.02 Laplace: the GP use of the same machinery.
- pyrox Part 19.00 Last-layer Laplace: the network use.

(tutorials-bnn-diagnostix)=
## diagnostix: scores and metrics (1 notebook)

(tutorials-bnn-diagnostix-0)=
### Part 0 · Probabilistic skill scores

A probabilistic prediction is calibrated when the stated confidence matches the observed frequency, and reliability diagrams and calibration error measure the gap.

**Key equations**
- Expected calibration error: $\mathrm{ECE} = \sum_{b=1}^{B} \frac{|B_b|}{N} |\mathrm{acc}(B_b) - \mathrm{conf}(B_b)|$
- Brier score: $\frac{1}{N} \sum_i (p_i - y_i)^2$
- Coverage: the fraction of observations inside the central $1 - \alpha$ interval, to be compared with $1 - \alpha$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 04 | Reliability diagrams and calibration error for regression and classification | F.1, B.18 | new, on `reliability`, `coverage`, `calibration_ranks`, `brier_score` | reliability, coverage, rank histogram, Brier; ECE unverified |

**Note on 04.** An ECE number is not a named score in diagnostix; unverified whether `reliability` returns it.

**Links out**
- pyrox Part 14.00 Scoring a GP's predictions: the CRPS and coverage side.
- pyrox Part 18.09 Calibration and predictive shootout across the nine models: the use of these scores.

(tutorials-bnn-elsewhere)=
## Owned elsewhere (listed, not scoped)

Items [the GP page](#tutorials-gp) already places (flagged 🔁 in the master list unless stated):

- [A.7] Spectral kernel models, visual guide → pyrox Part 6.00 [GP 7.5]
- [A.8] Random Fourier features to SSGP to VSSGP → pyrox Part 9.00 [GP 7.8]
- [A.10] SSGP, the sparse spectrum GP (not flagged, but pyrox Part 9.00's title names SSGP and [GP 7.7] is the same item) → pyrox Part 9.00
- [A.13] VSSGP, a variational posterior over RFF frequencies (not flagged, same as [GP 7.17]) → pyrox Part 9.00
- [A.14] Orthogonal random features (not flagged, same as [GP 7.11]) → kernellib Part 3.00
- [A.15] HSGP → pyrox Part 9.01 [GP 7.12]
- [A.16] Whitened SVGP as Bayesian linear regression → gaussx Part 6.05 (port G `whitened_svgp`), with pyrox Part 8.01
- [A.44] Three-pattern regression masterclass → pyrox Part 1.01
- [B.13] Expectation propagation for classification → pyrox Part 10.06
- [C.4] Deep kernels → pyrox Part 2.03
- [C.8] Pathwise sampling for BNNs → pyrox Part 11.00 and gaussx Part 6.06 (the BNN case, sampling from `LastLayerLaplace`, has no sampler yet; `predict` returns moments)
- [D.4] Laplace mechanics → pyrox Part 10.02
- [D.5] Gauss–Newton → pyrox Part 10.03
- [D.6] Quasi-Newton site updates → pyrox Part 10.04
- [D.7] Posterior linearisation → pyrox Part 10.05
- [D.8] Hutchinson Hessian and GGN diagonals → gaussx Part 6.02
- [D.13] Moment-matching predictive, unscented → gaussx Part 6.01
- [D.14] Variational guides → pyrox Part 8.04
- [D.15] Natural-gradient VI → gaussx Part 6.04
- [E.2] Ensemble primitives → pyrox Part 13.01
- [E.3] EnsembleMAP and EnsembleVI runners → pyrox Part 13.02
- [E.4] Ensemble runner by vmap over PRNG keys (not flagged; it is the same code as the runners, shipped as `EnsembleMAP` and `EnsembleVI`) → pyrox Part 13.02
- [F.3] NLPD, CRPS and coverage diagnostics → pyrox Part 14.00

Applied case studies, which stay in the research notebook (`projects/bayesian_nns`):

- [H.1] Last-layer Bayesian NN on the UCI regression suite (needs data downloads)
- [H.2] Deep RFF on geophysical and climate data (port and extend P `deep_random_fourier_features`)
- [H.3] The scalable spectral GP demo, 5k points, dense GP against VFF (a benchmark of pyrox Part 9.02)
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

