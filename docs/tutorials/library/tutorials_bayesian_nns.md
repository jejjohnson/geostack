---
title: "Bayesian neural networks: the tutorial map"
subtitle: "GeoStack · library tutorials · 8 December 2026"
short_title: "Bayesian neural networks"
description: "The tutorial map of the Bayesian linear models, basis functions, random features and Bayesian-NN master list: 36 notebooks owned by pyrox, gaussx, kernellib, geonnax, argminax and diagnostix."
label: "tutorials-bnn"
date: "2026-12-08"
keywords: ["tutorials", "Bayesian neural networks", "pyrox", "gaussx", "kernellib", "geonnax", "argminax", "diagnostix"]
---

+++ {"part": "abstract"}

This page maps the master list on Bayesian linear models, basis functions, random features and Bayesian neural networks (152 IDs) onto the libraries that will teach it.
pyrox owns 28 notebooks, gaussx 2, geonnax 2, argminax 2, and kernellib and diagnostix one each; the fixed feature maps of A.6 are functax's and sit on [the fields page](#tutorials-nf-functax-1).
Many IDs are already placed on [the GP page](#tutorials-gp) and appear here only as pointers, and the applied case studies stay in the research notebook.
Most of the missing features are Bayesian layers, samplers, post-hoc calibration and physics constraints.

+++

The master list is `research_notebook/projects/bayesian_nns/TUTORIAL_MASTER_LIST.md`, and its owners were checked against the stack's capability indexes and each repo's `origin/main` on 8 December 2026.
The status marks (port, new, exists, missing) and the source codes (R research notebook, P pyrox docs) are defined on [the map](#library-tutorials).
Part numbers continue the map's series: pyrox Parts 15–23, gaussx Part 7, kernellib Part 4.02, geonnax Part 10 and diagnostix Part 0.03.
A pointer such as `pyrox Part 16.01` means that part of the merged series, and `pyrox GP 11.3` means notebook 11.3 of pyrox's Gaussian-process contents, whose chapters 1 to 21 are numbered separately.

(tutorials-bnn-pyrox)=
## pyrox: Bayesian neural networks and parametric Bayes (28 notebooks)

These parts assume [pyrox GP chapter 13](#tutorials-gp-pyrox-13) on the GP page, which writes a model as a NumPyro program and runs MAP and NUTS on it; every network below is written the same way.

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
| 00 | Bayesian linear regression in precision form, with empirical Bayes for the prior scale | A.2, A.5 | port + new, R `gaussian_processes/notebooks/10_ppl/numpyro_precision`, on `MultivariateNormalPrecision`, `last_layer_laplace`, `LastLayerLaplace.optimize_prior_precision` | precision form, natural parameters, NumPyro model, type-II ML, evidence, prior scale; noise scale unverified |
| 01 | Random Fourier features as a shallow network: fixed, learned, ensembled and heteroscedastic | A.9, A.11 | exists + new, P `rff_as_neural_networks`, on `RBFFourierFeatures`, `GaussianRegressionHead` | fixed, learned and ensembled frequencies, mean head, log-noise head |
| 02 | Beyond Fourier features: the arc-cosine kernel and shared Laplacian eigenfunctions | C.3, C.9 | new, on `ArcCosineFourierFeatures`, `HSGPFeatures`, `pyrox_gp._basis` | infinite-width link, feature map of the kernel, Laplacian eigenfunctions, spectral density, shared code (VFF, HSGP) |
| 03 | Prior predictive checks for BNNs | C.7 | new | sample the prior, look at the functions |

**Note on 00.** The GP list calls the precision-form notebook G `numpyro_precision` [GP 11.2], but the notebook is in the research notebook and the class now lives in pyrox-gauss. `last_layer_laplace` is exact for a linear head, and learning the noise scale is unverified.

**Note on 02.** The arc-cosine kernel itself is missing in kernellib, see [the GP page](#tutorials-gp). The shared spectral bases are a design-level item; the tutorial shows the shared code.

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
| 00 | Beyond Gaussian noise: robust, count and warped likelihoods | A.18, A.23, A.24, A.25 | new, on `DistLikelihood`, `pyrox_gp.StudentTLikelihood`, `pyrox_gp.PoissonLikelihood` or `pyrox_lgm.Poisson`, `WarpedGaussianLikelihood` and gauss_flows bijections | heavy tails, robustness, ν, λ = exp f, Poisson counts, spatial intensity, monotone bijection, Box–Cox, flow bijection, change of variables |
| 01 | Bayesian logistic, probit and softmax regression | B.1, B.2, B.6 | new, on `DistLikelihood` | Bernoulli likelihood, Bishop §4.5, link function, Φ against σ, categorical likelihood, softmax weights |
| 02 | Ordinal and multi-label classification | B.8, B.9 | new | cumulative link, ordered thresholds, independent labels against shared prior (NumPyro distributions only) |
| 03 | Inference for small Bayesian classifiers: variational guides, NUTS and random features | B.11, B.12, B.14 | new | mean-field and full-rank guides, ELBO, gradient-based sampling, small classifiers, kernel classification, RFF features |

**Note on 00.** Whether `WarpedGaussianLikelihood` accepts a flow bijection is unverified.

**Note on 01.** The probit-against-logit comparison uses NumPyro distributions only, with no pyrox name beyond `DistLikelihood`.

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
| 00 | MLE, MAP and regularisation as a prior: L2, L1, elastic net and prior elicitation | D.1, D.2, D.44 | new, on `ensemble_map`, `DenseVariational` | same architecture, prior-tuning sweep, L2 ↔ Gaussian, L1 ↔ Laplace, elastic net, Gaussian, Laplace, horseshoe and mixture priors (user prior factory) |
| 01 | Tempering: cold posteriors and the KL-annealed β-ELBO | D.42, A.32, D.43 | new | tempering the posterior, prior weight, β on the KL term, annealing schedule |
| 02 | Checking the prior and the model: posterior predictive checks, model averaging, WAIC and LOO | D.45, D.46 | new | replicated data, residuals, evidence, WAIC, LOO; BNN case unverified |

**Note on 01.** The tempering weight is `prior_weight` in the estimators.

**Note on 02.** `pyrox_lgm.diagnostics` has WAIC and CPO for LGMs; PSIS is in integrix; for a BNN this is unverified.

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
| 00 | Fitting one regression four ways: exact, MAP, MC dropout and NUTS | A.4, A.33, A.34, A.43, A.35, D.30, A.36, D.21 | new | exact against NUTS, polynomial basis, point estimate, AutoDelta, deterministic baseline, dropout masks at test time, weight-space sampling, small network |
| 01 | Random-feature models: SVR, a hierarchical RFF GP and a deep GP of stacked layers | A.37, A.38, A.12, A.39, C.5 | exists + new, P `deep_random_fourier_features` | BLR on random features, hierarchical prior, signal variance, stacked random Fourier layers |
| 02 | Last-layer Bayes and Bayes by backprop | A.40, D.27, A.41, D.16 | new, on `DenseReparameterization` | BLR on penultimate features, Bayes by backprop, reparameterisation |
| 03 | Calibration and predictive shootout across the nine models, for regression and classification | A.42, H.9, H.10, A.45 | new | calibration, predictive scores across nine models, same models with a Bernoulli head, `EstimatorBase` facade (code only, no notebook) |

**Note on 00.** For the MC dropout model, pyrox dropped `MCDropout`; use `equinox.nn.Dropout` with `inference=False`.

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
| 00 | Laplace on a trained network: the last layer, the linearised predictive and subnetworks | D.26, D.10, D.29 | new, on `last_layer_laplace`, its `param_filter` | Laplace on the head, Gaussian noise only, Jacobian of the network, dense for small nets, a filter selecting every weight, Gaussian on a subset of weights |
| 01 | Normalizing-flow posteriors over weights | D.18 | new, on `pyrox_flows.FlowGuide` | flexible q over weights, change of variables |
| 02 | Reparameterisation tricks: local reparameterisation, flipout, weight norm | D.19 | new, on `DenseFlipout`, `DenseReparameterization` | local reparameterisation, flipout, weight norm |

**Note on 00.** The linearised Jacobian is dense: small networks only.

**Note on 02.** Local reparameterisation and weight norm are unverified.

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
| 00 | Variational dropout and deterministic variational inference | D.31, D.32 | new, on `DenseVariationalDropout`, `DenseDVI` | learned per-weight rates, analytic moments, no sampling |
| 01 | Cheap uncertainty in the output: rank-1 layers, BatchEnsemble and heteroscedastic noise | D.33, D.34 | new, on `DenseRank1`, `MCSoftmaxDenseFA`, `MCSigmoidDenseFA` | shared W, rank-1 members, BatchEnsemble, factor-analysis noise, MC softmax and sigmoid |
| 02 | Priors on weights and outputs: horseshoe shrinkage, ARD and noise contrastive priors | D.35, D.36 | new, on `DenseHierarchical`, `NCPNormalOutput`, `DenseNCP` | local and global shrinkage, ARD, prior on the outputs, noise contrastive |
| 03 | Bayesian attention | D.41 | new, on `MultiHeadAttentionBE` | random attention weights; variational layer missing |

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
| 00 | SNGP: the random-feature GP output layer, its Laplace covariance and spectral normalisation | D.28, B.17, D.48, B.16 | new, on `RandomFeatureGaussianProcess`, `LaplaceRandomFeatureCovariance`, geonnax `SpectralNormalization` | random features, Laplace covariance, bi-Lipschitz features, GP head, classification |
| 01 | DUE: spectral normalisation and an inducing-point GP head | D.49 | new | spectral norm plus inducing-point GP |

**Note on 01.** That pyrox-gp's `SparseGPPrior` can sit on a network feature extractor is unverified.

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
| 00 | Deep ensembles, and hyper-deep ensembles on rank-1 layers | E.1, E.6 | new, on `ensemble_map`, `ensemble_predict` | independent MAP fits, mixture of Gaussians, rank-1 members, hyperparameter sweep |
| 01 | Deep ensembles against mean-field VI and Laplace: a calibration shootout | E.7 | new | ensembles, MFVI and Laplace on one scoreboard |

**Note on 00.** The substrate of the hyper-deep ensembles is `DenseRank1`; pipekit-train's `HyperSweep` is the sweep half.

(tutorials-bnn-pyrox-23)=
### Part 23 · Bayesian neural fields (pyrox-nn)

A neural field is a network from coordinates to values, and putting a posterior on its weights gives an image or surface with an uncertainty map.

**Key equations**
- SIREN layer: $\vect{h}_{\ell+1} = \sin(\omega_0 (\mat{W}_\ell \vect{h}_\ell + \vect{b}_\ell))$, $f(\vect{x}) = \mat{W}_L \vect{h}_L + \vect{b}_L$
- Mean-field weights: $q(\gvect{\theta}) = \prod_j \mathcal{N}(\theta_j; m_j, s_j^2)$ as in Part 18
- Last-layer Laplace on the SIREN features: $\vect{w} \sim \mathcal{N}(\hat{\vect{w}}, -\mat{H}_{\vect{w}}^{-1})$ as in Part 19

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | A Bayesian SIREN, and a Bayesian INR by last-layer Laplace | G.1, G.2 | exists + new, P `siren_inr` | sine activations, mean-field weights unverified, last-layer Laplace, uncertainty over an image |
| 01 | The BNF layer family, the `BNFEstimator` runners and the flagship demo | G.5, G.6 | new | BNF layers, estimator runners (code only, no notebook), flagship demo |

**Links out**
- pyrox GP 11.3 Laplace and its relatives, Gauss–Newton among them: the mechanics behind Part 19.
- pyrox GP 10.3 Guide families: the variational families used in Part 16.03 and Part 18.02.
- pyrox GP 13.1 Three ways to write the moment form: the three model-writing patterns the masterclass reuses.
- pyrox GP 13.4 Ensemble primitives and runners: the substrate of Part 22.
- pyrox GP 9.4 Random-feature and Hilbert-space GPs, and pyrox GP 10.5 Variational Fourier features: the GP side of Part 15 and Part 18.
- pyrox GP 12.2 Deep kernels: the NN-warped alternative to the deep GP of Part 18.01.
- pyrox GP 17.2 Scoring a GP's predictions: the scores used in Part 18.03 and Part 22.01.
- gaussx Part 6.01 Newton, Gauss–Newton and GGN diagonals: the curvature objects behind Part 19.
- gaussx Part 6.02 Natural-gradient VI: the natural-gradient step for Part 18.02.
- gaussx Part 7.00 Bayesian linear regression as a linear-Gaussian update: the closed form that Part 15 and Part 18.00 compare against.
- kernellib Part 3.00 Random Fourier and orthogonal random features: the feature maps Part 15 builds on.
- argminax Part 8.00 Laplace and the evidence of a Gaussian model: the evidence behind Part 15.00 and Part 19.00.
- diagnostix Part 0.03 Reliability diagrams and calibration error for regression and classification: how Part 18.03 and Part 22.01 are scored.
- geonnax Part 10.00 Heteroscedastic regression heads: the deterministic heads under the Bayesian ones in Part 15.01 and Part 20.01.
- pipekit docs notebooks `pipekit_train_numpyro_svi`, `pipekit_train_numpyro_mcmc`, `pipekit_train_blackjax` (no numbered series): fitting the same Bayesian regression with three engines, for Part 18.00.
- gauss_flows `gauss_flows_maps.bijections` (no numbered series): the bijections for Part 16.00 and Part 19.01.
- integrix `pareto_smoothed_log_weights` (no numbered series): PSIS for Part 17.02.

(tutorials-bnn-gaussx)=
## gaussx: the Gaussian and structured linear algebra (2 notebooks)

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
| 01 | Sequential and online linear models: natural-parameter steps and a rank-1 logistic Laplace step | A.3, B.5 | new, on `blr_diag_update`, `blr_full_update` | natural-parameter steps, damped learning rule, Laplace step, rank-1 covariance |

**Note on 01.** These are damped Bayesian-learning-rule steps; the Sherman–Morrison rank-1 form named in the master list is unverified, and gaussx Part 0.01 already covers sequential Bayesian updates.

**Links out**
- gaussx Part 0.01 Bayesian updates, sequential and batch: the Gaussian update this part builds on.
- gaussx Part 0.01 Parameterisations: the natural form used in 7.01.
- pyrox Part 15.00 Bayesian linear regression in precision form: the NumPyro version of the same model.
- pyrox Part 16.01 Bayesian logistic regression: the likelihood side of 7.01.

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
| 02 | Kernel ridge regression, MAP linear regression and the GP mean: three views of one estimator | A.17 | new, on `KRR`, `Falkon` | KRR, MAP-BLR, GP mean; Falkon for scale |

**Links out**
- kernellib Part 4.00 Kernel ridge regression: the estimator itself.
- pyrox GP 3.1 Conditioning and the posterior: the GP view.
- gaussx Part 7.00 Bayesian linear regression as a linear-Gaussian update: the MAP linear model view.

(tutorials-bnn-geonnax)=
## geonnax: deterministic network cores and encoders (2 notebooks)

(tutorials-bnn-geonnax-10)=
### Part 10 · Output heads and constraints

The deterministic output heads are the point-estimate side of the Bayesian ones: each is a likelihood or a regulariser that a prior can be read from.

**Key equations**
- Heteroscedastic Gaussian NLL: $\frac{1}{2} \log \sigma^2(\vect{x}) + \frac{(y - \mu(\vect{x}))^2}{2 \sigma^2(\vect{x})}$
- Mixture density: $p(y \mid \vect{x}) = \sum_k \pi_k(\vect{x}) \mathcal{N}(y; \mu_k(\vect{x}), \sigma_k^2(\vect{x}))$
- Regulariser as prior: weight decay and spectral norm correspond to a Gaussian prior and a Lipschitz constraint

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Heteroscedastic and mixture-density output heads | A.19, A.20 | new, on `GaussianRegressionHead`, `HeteroscedasticHead`, `MixtureOfGaussiansDenseHead` | mean and variance heads, Gaussian NLL, mixture of Gaussians, multimodal outputs |
| 01 | Spectral normalisation and other regularisers read as priors | D.3 | new, on `SpectralNormalization` | spectral norm; Jacobian penalty missing |

**Links out**
- pyrox Part 15.01 Heteroscedastic RFF with a mean and log-noise head: the Bayesian head.
- pyrox GP 14.3 Heteroscedastic noise: the GP version of 10.00.
- pyrox Part 21.00 SNGP: the use of spectral normalisation in a distance-aware model.

(tutorials-bnn-argminax)=
## argminax: optimisation with uncertainty at the minimum (2 notebooks)

argminax owns the Laplace, evidence and Bayesian-learning-rule names (`argminax.curvature`, `argminax.diagnose`, `argminax.blr`), so two rows go there, as Part 8 of [its series](#tutorials-optim).

(tutorials-bnn-argminax-8)=
### Part 8 · Gaussian posteriors at and around a minimum

A Gaussian at a minimum, its evidence and its natural-gradient refinements are one family, and a posterior that is carried forward becomes the next prior.

**Key equations**
- Laplace evidence: $\log p(\mathcal{D}) \approx \log p(\mathcal{D} \mid \hat{\gvect{\theta}}) + \log p(\hat{\gvect{\theta}}) + \frac{d}{2} \log 2\pi - \frac{1}{2} \log |\mat{H}|$
- Low-rank plus diagonal posterior: $\mat{S} = \mat{V} \mat{V}^\top + \mathrm{diag}(\vect{d})$
- Natural gradient: $\tilde{\nabla} \mathcal{L} = \mat{F}^{-1} \nabla \mathcal{L}$
- Continual learning: $p(\gvect{\theta} \mid \mathcal{D}_{1:t}) \propto p(\mathcal{D}_t \mid \gvect{\theta}) p(\gvect{\theta} \mid \mathcal{D}_{1:t-1})$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Laplace approximation of logistic regression | B.10 | new, on `laplace_mode`, `Laplace`, `evidence`, `optimize_prior_precision` | mode, Hessian, evidence, prior precision |
| 01 | Low-rank and full-rank Gaussian posteriors by the Bayesian learning rule, and continual learning | D.17, D.47 | new, on `blr_low_rank`, `blr_full_rank`, `blr_posterior`, `argminax.blr` | Bayesian learning rule, structured covariance, posterior of one task as the prior of the next; non-isotropic carry unverified |

**Note on 01.** Existing notebook `blr_walkthrough` is the starting point for the low-rank and full-rank part. For continual learning, the prior is isotropic around a given mean, which is what carrying a posterior forward needs; whether a non-isotropic carry works is unverified.

**Links out**
- gaussx Part 6.01 Newton, Gauss–Newton and GGN diagonals: the curvature that Laplace uses.
- gaussx Part 6.02 Natural-gradient VI: the same natural-gradient idea without an optimiser.
- pyrox GP 11.3 Laplace: the GP use of the same machinery.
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
| 03 | Reliability diagrams and calibration error for regression and classification | F.1, B.18 | new, on `reliability`, `coverage`, `calibration_ranks`, `brier_score` | reliability, coverage, rank histogram, Brier; ECE unverified |

**Note on 03.** An ECE number is not a named score in diagnostix; unverified whether `reliability` returns it.

**Links out**
- pyrox GP 17.2 Scoring a GP's predictions: the CRPS and coverage side.
- pyrox Part 18.03 Calibration and predictive shootout across the nine models: the use of these scores.

(tutorials-bnn-elsewhere)=
## Owned elsewhere (listed, not scoped)

Items [the GP page](#tutorials-gp) already places (flagged 🔁 in the master list unless stated):

- [A.7] Spectral kernel models, visual guide → pyrox GP 5.2 [GP 7.5]
- [A.8] Random Fourier features to SSGP to VSSGP → pyrox GP 9.4 [GP 7.8]
- [A.10] SSGP, the sparse spectrum GP (not flagged, but pyrox GP 9.4 covers [GP 7.7], which is the same item) → pyrox GP 9.4
- [A.13] VSSGP, a variational posterior over RFF frequencies (not flagged, same as [GP 7.17], which pyrox's contents do not name yet) → pyrox GP 9.4
- [A.14] Orthogonal random features (not flagged, same as [GP 7.11]) → kernellib Part 3.00
- [A.15] HSGP → pyrox GP 9.4 [GP 7.12]
- [A.16] Whitened SVGP as Bayesian linear regression → gaussx Part 6.02 (port G `whitened_svgp`), with pyrox GP 10.4
- [A.44] Three-pattern regression masterclass → pyrox GP 13.1
- [B.13] Expectation propagation for classification → pyrox GP 11.4
- [C.4] Deep kernels → pyrox GP 12.2
- [C.8] Pathwise sampling for BNNs → pyrox GP 8.2 and gaussx Part 6.03 (the BNN case, sampling from `LastLayerLaplace`, has no sampler yet; `predict` returns moments)
- [D.4] Laplace mechanics → pyrox GP 11.3
- [D.5] Gauss–Newton → pyrox GP 11.3
- [D.6] Quasi-Newton site updates → pyrox GP 11.3
- [D.7] Posterior linearisation → pyrox GP 11.3
- [D.8] Hutchinson Hessian and GGN diagonals → gaussx Part 6.01
- [D.13] Moment-matching predictive, unscented → gaussx Part 6.00
- [D.14] Variational guides → pyrox GP 10.3
- [D.15] Natural-gradient VI → gaussx Part 6.02
- [E.2] Ensemble primitives → pyrox GP 13.4
- [E.3] EnsembleMAP and EnsembleVI runners → pyrox GP 13.4
- [E.4] Ensemble runner by vmap over PRNG keys (not flagged; it is the same code as the runners, shipped as `EnsembleMAP` and `EnsembleVI`) → pyrox GP 13.4
- [F.3] NLPD, CRPS and coverage diagnostics → pyrox GP 17.2

Items [the fields page](#tutorials-nf) places:

- [A.6] Fixed feature maps: polynomial, Fourier, wavelet and Gaussian-bump bases → functax Part 1.00 on [the fields page](#tutorials-nf-functax-1), where the bases are taught as fields before they are features.

Applied case studies, which stay in the research notebook (`projects/bayesian_nns`):

- [H.1] Last-layer Bayesian NN on the UCI regression suite (needs data downloads)
- [H.2] Deep RFF on geophysical and climate data (port and extend P `deep_random_fourier_features`)
- [H.3] The scalable spectral GP demo, 5k points, dense GP against VFF (a benchmark of pyrox GP 10.5)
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

