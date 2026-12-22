---
title: "Bayesian neural networks: the tutorial map"
subtitle: "GeoStack · library tutorials · 22 December 2026"
short_title: "Bayesian neural networks"
description: "Uncertainty for neural networks: pyrox-nn's own list of 46 notebooks in 11 chapters, each with its level, its role and what you call in it, with the topics other libraries teach and what is missing."
label: "tutorials-bnn"
date: "2026-12-22"
keywords: ["tutorials", "Bayesian neural networks", "pyrox", "gaussx", "kernellib", "geonnax", "argminax", "diagnostix"]
---

+++ {"part": "abstract"}

A network has two reasons to be unsure: the data are noisy, and the weights were fitted to a finite sample.
This page lists pyrox-nn's 46 notebooks on telling the two apart and using them, from a network that is sure and wrong to error bars on a map of ocean CO₂.
Under it are the topics of the Bayesian-NN master list (152 IDs) that other libraries teach, many of them on [the GP page](#tutorials-gp), and the features that are missing.

+++

Each library's list was copied from its own contents page on 22 December 2026, so its chapters, numbers and tags are the ones you find there.
[Levels, roles and what you call](#library-tutorials-tags) says what the tags mean, and most of the text around the lists is from 8 December.
The list this page had before, with the master-list IDs, the key equations and the sources, is [in the history](https://github.com/jejjohnson/geostack/blob/e27578d/docs/tutorials/library/tutorials_bayesian_nns.md).

(tutorials-bnn-pyrox-nn)=
## pyrox-nn: Know when you're guessing (46 notebooks)

These are pyrox-nn's own chapters and notebooks, with pyrox-nn's numbers, so 1.1 is the same notebook here and there.
[pyrox-nn's page](https://jejjohnson.github.io/pyrox/neural-network-uncertainty/) is the source: it also gives each chapter's objectives and equations, and lists what has to be built first.
★ marks its core path, and ⚒ a notebook that needs code we don't have yet.

:::{dropdown} The contents as a tree
```text
L1    sentence                Know when you're guessing (46)        ★ = core path, ⚒ = needs new code
                              ├── I · One network, many answers (7): what doesn't a network know?
L1    sentence                │   ├── 1  Two kinds of doubt
L2  ○ verb                    │   │   ├── ★ 1.1  Sure and wrong: a chlorophyll network inside and outside the waters it was trained on  [ocean colour]
L2  ○ noun         algorithm  │   │   ├── ★ 1.2  Noise in the data, doubt in the weights: two spreads from one picture  [ocean colour]
L2  ○ verb         primitive  │   │   └──   1.3  How to score a guess with a spread: likelihood, CRPS, coverage, reliability  [ocean colour]
L2    noun                    │   └── 2  From a fit to a belief
L3  ◐ noun                    │       ├── ★ 2.1  Weight decay is a prior: MAP, and what L2 and L1 believe  [river flow]
L3  ○ verb         model      │       ├── ★ 2.2  Before any data: draw networks from the prior and look at them  [river flow]
L3  ○ noun         model      │       ├──   2.3  Priors that switch weights off: the horseshoe  [river flow]
L3  ○ noun         model      │       └──   2.4  A prior on the function, not the weights: noise-contrastive priors  [river flow]
                              ├── II · Noise you can't remove (4): what if the data themselves are noisy?
L2    noun                    │   └── 3  Heads that predict their own spread
L3  ○ noun         model      │       ├── ★ 3.1  A network that predicts its noise, and how it cheats  [wave height]
L3  ○ noun                    │       ├──   3.2  Heavy tails and quantiles: Student-t and pinball heads  [wave height]
L3  ○ noun         model      │       ├──   3.3  More than one answer: mixture-density heads  [wave height in crossing seas]
L3  ○ noun         model      │       └── ★ 3.4  Labels you can't trust: the heteroscedastic softmax  [cloud mask over snow]
                              ├── III · A Gaussian at the bottom (5): how sharp is the minimum?
L2    noun phrase             │   └── 4  Laplace for a network
L3  ○ noun         setup      │       ├── ★ 4.1  Gauss–Newton, not the Hessian: the curvature of a network  [river flow]
L3  ○ noun phrase  algorithm  │       ├── ★ 4.2  Only the last layer: last-layer Laplace, its prior chosen by the evidence  [river flow]
L3  ○ verb         model      │       ├── ★ 4.3  Predict by linearising: the linearised Laplace predictive  [river flow]
L3  ○ noun                    │       ├──   4.4  The whole network, cheaply: diagonal and Kronecker-factored curvature  ⚒  [ocean colour]
L3  ○ noun phrase             │       └──   4.5  When the minimum isn't a bowl: what Laplace misses  [river flow]
                              ├── IV · Fit a distribution (6): what if you train the uncertainty too?
L2    noun phrase             │   └── 5  Variational networks
L3  ○ noun phrase  model      │       ├── ★ 5.1  Bayes by backprop: mean-field weights and the ELBO  [river flow]
L3  ○ adverb       model      │       ├──   5.2  Quieter gradients: Flipout and the local reparameterisation  [river flow]
L3  ○ adverb       model      │       ├──   5.3  No sampling at all: deterministic VI that carries moments  [river flow]
L3  ○ noun phrase  model      │       ├──   5.4  Weights that learn to drop out: variational dropout  [ocean colour]
L3  ○ adverb       strategy   │       ├── ★ 5.5  Train once, get a posterior: IVON on a network  [river flow]
L3  ○ noun phrase             │       └──   5.6  Cold posteriors and tempered ELBOs: is the prior wrong?  [river flow]
                              ├── V · Draw samples (4): what does the exact answer look like?
L2    adverb                  │   └── 6  Sampling the weights
L3  ○ adverb                  │       ├── ★ 6.1  The gold standard on a small network: NUTS, and what it costs  [river flow]
L3  ○ adverb                  │       ├──   6.2  Langevin with minibatches: SGLD and SG-HMC  ⚒  [river flow]
L3  ○ noun phrase             │       ├──   6.3  A Gaussian from the training path: SWAG  ⚒  [ocean colour]
L3  ○ adverb                  │       └──   6.4  Dropout left on: MC dropout, and what it isn't  [cloud mask over snow]
                              ├── VI · Many networks (4): what if you train several?
L2    noun phrase             │   └── 7  Ensembles
L3  ◐ noun phrase  algorithm  │       ├── ★ 7.1  Five seeds, one spread: deep ensembles  [ocean colour]
L3  ◐ noun phrase  algorithm  │       ├──   7.2  Ensembles of posteriors: a VI fit per member  [river flow]
L3  ○ noun phrase  model      │       ├──   7.3  Cheap members: BatchEnsemble with rank-1 weights  [cloud mask over snow]
L3  ○ mixed                   │       └── ★ 7.4  One problem, five methods: Laplace, VI, samples, dropout and ensembles  [ocean colour]
                              ├── VII · Far from the data (4): does the network know it has never been here?
L2    adjective               │   └── 8  Distance-aware networks
L3  ○ adjective    structure  │       ├── ★ 8.1  Why a network forgets distance, and how spectral normalisation keeps it  [cloud mask over snow]
L3  ○ noun         model      │       ├── ★ 8.2  SNGP: a random-feature GP on top  [cloud mask over snow]
L3  ○ noun         model      │       ├──   8.3  An inducing-point GP on top: DUE  [cloud mask over snow]
L3  ◐ noun         structure  │       └──   8.4  A network that is a GP: random features, deep random features, infinite width  [river flow]
                              ├── VIII · Use the doubt (5): what will you do with it?
L2    verb                    │   └── 9  Calibrate, alarm, ask
L3  ○ verb         primitive  │       ├── ★ 9.1  Does 90% mean 90%? Reliability and coverage  [cloud mask over snow]
L3  ○ verb                    │       ├──   9.2  Fix it afterwards: temperature scaling and conformal intervals  ⚒  [wave height]
L3  ○ verb                    │       ├── ★ 9.3  A new region: entropy, mutual information and distance as alarms  [cloud mask, a new mountain range]
L3  ○ verb                    │       ├──   9.4  Where to measure next: active learning with BALD  [river gauges]
L3  ○ verb                    │       └──   9.5  Say "I don't know": selective prediction  [cloud mask over snow]
                              ├── IX · Fields (4): what if the output is a map?
L2    noun                    │   └── 10 Bayesian neural fields
L3  ◐ noun         model      │       ├── ★ 10.1 A field you can call, with error bars: a Bayesian SIREN  [sea surface temperature]
L3  ◐ noun         model      │       ├── ★ 10.2 Features, seasons, and an ensemble of fits: the Bayesian neural field  [air quality stations]
L3  ◐ noun         model      │       ├──   10.3 One network, many days: Bayesian conditioners and hypernetworks  [sea surface temperature]
L3  ○ noun                    │       └──   10.4 Seen through an instrument: a field fitted to footprints  ⚒  [satellite columns]
                              └── X · Put it to work (3): does it hold up on a real problem?
L1    sentence                    └── 11 Capstones
L1  ○ sentence     algorithm          ├──   11.1 A closure that knows when it's guessing: a learned eddy closure in a QG ocean  [QG]
L1  ○ sentence     model              ├──   11.2 The ocean's CO₂ uptake from ship tracks, with honest error bars  [surface-ocean CO₂]
L1  ○ sentence     algorithm          └──   11.3 An emulator of radiative transfer, and when to call the real model  [radiative transfer]
```
:::

### Part I · One network, many answers

*What doesn't a network know?*

(tutorials-bnn-pyrox-nn-1)=
#### 1 · Two kinds of doubt

**Level 1 · sentence.** The whole method on one small problem: fit, predict with a spread, and score it. [The chapter in pyrox-nn](https://jejjohnson.github.io/pyrox/neural-network-uncertainty/#bnn-ch1).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 1.1 ★ | Sure and wrong: a chlorophyll network inside and outside its training waters | verb | — | ocean colour | the predictive distribution, extrapolation | new |
| 1.2 ★ | Noise in the data, doubt in the weights | noun | `ensemble_map` (algorithm) | ocean colour | aleatoric and epistemic variance, the law of total variance | new |
| 1.3 | How to score a guess with a spread | verb | `crps_gaussian` (primitive) | ocean colour | log likelihood, CRPS, coverage, reliability | new |

(tutorials-bnn-pyrox-nn-2)=
#### 2 · From a fit to a belief

**Level 2 · noun.** The prior on the weights, which is what every later chapter conditions. [The chapter in pyrox-nn](https://jejjohnson.github.io/pyrox/neural-network-uncertainty/#bnn-ch2).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 2.1 ★ | Weight decay is a prior | noun | — | river flow | MAP, L2 and Gaussian, L1 and Laplace | rework, three ways to write a model |
| 2.2 ★ | Before any data: draw networks from the prior | verb | `DenseReparameterization` (model) | river flow | prior predictive, the scale $1/H$ | new |
| 2.3 | Priors that switch weights off | noun | `DenseHierarchical` (model) | river flow | the horseshoe, shrinkage, relevant inputs | new |
| 2.4 | A prior on the function, not the weights | noun | `DenseNCP` (model) | river flow | noise-contrastive priors | new |

### Part II · Noise you can't remove

*What if the data themselves are noisy?*

(tutorials-bnn-pyrox-nn-3)=
#### 3 · Heads that predict their own spread

**Level 2 · noun.** The likelihood, which is where the noise in the data belongs. [The chapter in pyrox-nn](https://jejjohnson.github.io/pyrox/neural-network-uncertainty/#bnn-ch3).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 3.1 ★ | A network that predicts its noise, and how it cheats | noun | `GaussianRegressionHead` (model) | wave height | heteroscedastic Gaussian, the variance that hides a bad mean | new |
| 3.2 | Heavy tails and quantiles | noun | — | wave height | Student-t, pinball loss, quantile crossing | new |
| 3.3 | More than one answer: mixture-density heads | noun | `MixtureOfGaussiansDenseHead` (model) | wave height in crossing seas | mixtures, multimodal predictions | new |
| 3.4 ★ | Labels you can't trust: the heteroscedastic softmax | noun | `MCSoftmaxDenseFA` (model) | cloud mask over snow | noisy logits, a low-rank noise covariance | new |

### Part III · A Gaussian at the bottom

*How sharp is the minimum?*

(tutorials-bnn-pyrox-nn-4)=
#### 4 · Laplace for a network

**Level 2 · noun phrase.** An approximate posterior: a Gaussian placed at the minimum after training. [The chapter in pyrox-nn](https://jejjohnson.github.io/pyrox/neural-network-uncertainty/#bnn-ch4).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 4.1 ★ | Gauss–Newton, not the Hessian | noun | `gauss_newton` (setup) | river flow | the curvature of a network, $\mat{J}^\top \mat{R}^{-1} \mat{J}$ | new |
| 4.2 ★ | Only the last layer | noun phrase | `last_layer_laplace` (algorithm) | river flow | last-layer Laplace, the evidence, the prior precision | new |
| 4.3 ★ | Predict by linearising | verb | `LastLayerLaplace` (model) | river flow | the linearised predictive, samples pushed through the network | new |
| 4.4 | The whole network, cheaply ⚒ | noun | — | ocean colour | diagonal and Kronecker-factored curvature | new ⚒ |
| 4.5 | When the minimum isn't a bowl | noun phrase | — | river flow | skewed posteriors, what a Gaussian misses | new |

### Part IV · Fit a distribution

*What if you train the uncertainty too?*

(tutorials-bnn-pyrox-nn-5)=
#### 5 · Variational networks

**Level 2 · noun phrase.** An approximate posterior: a distribution over weights that is trained. [The chapter in pyrox-nn](https://jejjohnson.github.io/pyrox/neural-network-uncertainty/#bnn-ch5).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 5.1 ★ | Bayes by backprop | noun phrase | `DenseReparameterization` (model) | river flow | the ELBO, mean field, reparameterisation | new |
| 5.2 | Quieter gradients | adverb | `DenseFlipout` (model) | river flow | Flipout, the local reparameterisation | new |
| 5.3 | No sampling at all | adverb | `DenseDVI` (model) | river flow | deterministic VI, moment propagation | new |
| 5.4 | Weights that learn to drop out | noun phrase | `DenseVariationalDropout` (model) | ocean colour | variational dropout, pruning | new |
| 5.5 ★ | Train once, get a posterior: IVON on a network | adverb | `ivon` (strategy) | river flow | the Bayesian learning rule, IVON | new |
| 5.6 | Cold posteriors and tempered ELBOs | noun phrase | — | river flow | temperature, $\beta$, misspecified priors | new |

### Part V · Draw samples

*What does the exact answer look like?*

(tutorials-bnn-pyrox-nn-6)=
#### 6 · Sampling the weights

**Level 2 · adverb.** How the posterior is reached: by drawing samples from it. [The chapter in pyrox-nn](https://jejjohnson.github.io/pyrox/neural-network-uncertainty/#bnn-ch6).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 6.1 ★ | The gold standard on a small network | adverb | — | river flow | NUTS, R-hat in weights and functions, cost | new |
| 6.2 | Langevin with minibatches ⚒ | adverb | — | river flow | SGLD, SG-HMC, step-size schedules | new ⚒ |
| 6.3 | A Gaussian from the training path ⚒ | noun phrase | — | ocean colour | SWAG, low rank plus diagonal | new ⚒ |
| 6.4 | Dropout left on | adverb | — | cloud mask over snow | MC dropout, what it approximates | new |

### Part VI · Many networks

*What if you train several?*

(tutorials-bnn-pyrox-nn-7)=
#### 7 · Ensembles

**Level 2 · noun phrase.** A stand-in for the posterior: several networks, and the spread between them. [The chapter in pyrox-nn](https://jejjohnson.github.io/pyrox/neural-network-uncertainty/#bnn-ch7).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 7.1 ★ | Five seeds, one spread: deep ensembles | noun phrase | `ensemble_map` (algorithm) | ocean colour | deep ensembles, spread against error | rework, ensemble primitives |
| 7.2 | Ensembles of posteriors | noun phrase | `ensemble_vi` (algorithm) | river flow | a VI fit per member, several modes | rework, EnsembleMAP and EnsembleVI |
| 7.3 | Cheap members: BatchEnsemble with rank-1 weights | noun phrase | `DenseRank1` (model) | cloud mask over snow | rank-1 factors, shared weights | new |
| 7.4 ★ | One problem, five methods | mixed | — | ocean colour | a fair comparison, CRPS, coverage, cost | new |

### Part VII · Far from the data

*Does the network know it has never been here?*

(tutorials-bnn-pyrox-nn-8)=
#### 8 · Distance-aware networks

**Level 2 · adjective.** A property of the network: its features keep the distances between inputs. [The chapter in pyrox-nn](https://jejjohnson.github.io/pyrox/neural-network-uncertainty/#bnn-ch8).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 8.1 ★ | Why a network forgets distance | adjective | `SpectralNormalization` (structure) | cloud mask over snow | feature collapse, spectral normalisation | new |
| 8.2 ★ | SNGP: a random-feature GP on top | noun | `RandomFeatureGaussianProcess` (model) | cloud mask over snow | random features, a Laplace covariance, mean-field logits | new |
| 8.3 | An inducing-point GP on top: DUE | noun | `SparseGPPrior` (model) | cloud mask over snow | inducing points, a sparse GP head | new |
| 8.4 | A network that is a GP | noun | `RBFFourierFeatures` (structure) | river flow | random features, deep random features, infinite width | rework, random features as networks, deep random features |

### Part VIII · Use the doubt

*What will you do with it?*

(tutorials-bnn-pyrox-nn-9)=
#### 9 · Calibrate, alarm, ask

**Level 2 · verb.** What you do with the spread: check it, raise an alarm, choose. [The chapter in pyrox-nn](https://jejjohnson.github.io/pyrox/neural-network-uncertainty/#bnn-ch9).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 9.1 ★ | Does 90% mean 90%? | verb | `reliability` (primitive) | cloud mask over snow | reliability curves, ECE, coverage | new |
| 9.2 | Fix it afterwards ⚒ | verb | — | wave height | temperature scaling, split conformal, marginal against conditional coverage | new ⚒ |
| 9.3 ★ | A new region | verb | — | cloud mask over a new mountain range | entropy, mutual information, feature distance | new |
| 9.4 | Where to measure next | verb | — | river gauges | BALD, active learning | new |
| 9.5 | Say "I don't know" | verb | — | cloud mask over snow | selective prediction, accuracy against coverage | new |

### Part IX · Fields

*What if the output is a map?*

(tutorials-bnn-pyrox-nn-10)=
#### 10 · Bayesian neural fields

**Level 2 · noun.** The network, when it is a function of space and time. [The chapter in pyrox-nn](https://jejjohnson.github.io/pyrox/neural-network-uncertainty/#bnn-ch10).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 10.1 ★ | A field you can call, with error bars: a Bayesian SIREN | noun | `BayesianSIREN` (model) | sea surface temperature | SIREN, $\omega_0$, spread between samples | rework, SIREN |
| 10.2 ★ | Features, seasons, and an ensemble of fits | noun | `BayesianNeuralField` (model) | air quality stations | Fourier and seasonal features, ensemble MAP and VI | rework, spatiotemporal preprocessing |
| 10.3 | One network, many days | noun | `BayesianAffineModulation` (model) | sea surface temperature | Bayesian FiLM, hypernetworks | rework, conditional neural fields |
| 10.4 | Seen through an instrument ⚒ | noun | — | satellite columns | footprints, averaging kernels in the likelihood | new ⚒ |

### Part X · Put it to work

*Does it hold up on a real problem?*

(tutorials-bnn-pyrox-nn-11)=
#### 11 · Capstones

**Level 1 · sentence.** The whole method on three real problems. [The chapter in pyrox-nn](https://jejjohnson.github.io/pyrox/neural-network-uncertainty/#bnn-ch11).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 11.1 | A closure that knows when it's guessing | sentence | `ensemble_map` (algorithm) | QG | ensemble closures, spread in a running model | new |
| 11.2 | The ocean's CO₂ uptake from ship tracks | sentence | `BayesianNeuralField` (model) | surface-ocean CO₂ | a Bayesian neural field, uncertainty in a derived flux | new |
| 11.3 | An emulator of radiative transfer, and when to call the real model | sentence | `ensemble_map` (algorithm) | radiative transfer | spread against error, a threshold, cost saved | new |

(tutorials-bnn-others)=
## Taught in the lists of other subjects

These belong to this subject too, and each one is taught in the list of the library that owns it.

| Topic | Chapters |
| --- | --- |
| Bayesian linear models | [gaussx 3 · The Gaussian as algebra](#tutorials-linalg-gaussx-3) |
| Kernel regression at scale | [kernellib 4 · The recipe](#tutorials-gp-kernellib-4), [kernellib 5 · Predict](#tutorials-gp-kernellib-5) |
| Output heads and constraints | [pyrox-nn 3 · Heads that predict their own spread](#tutorials-bnn-pyrox-nn-3), [geonnax 15 · Uncertainty heads](#tutorials-nf-geonnax-15) |
| Gaussian posteriors at and around a minimum | [argminax 7 · A Gaussian at the bottom](#tutorials-optim-argminax-7), [argminax 14 · A Gaussian in the memory](#tutorials-optim-argminax-14) |
| Probabilistic skill scores | [diagnostix 9 · Calibration](#tutorials-eval-diagnostix-9) |

(tutorials-bnn-elsewhere)=
## Owned elsewhere (listed, not scoped)

Items [the GP page](#tutorials-gp) already places (flagged 🔁 in the master list unless stated):

- [A.7] Spectral kernel models, visual guide → pyrox GP 5.2 [GP 7.5]
- [A.8] Random Fourier features to SSGP to VSSGP → pyrox GP 9.4 [GP 7.8]
- [A.10] SSGP, the sparse spectrum GP (not flagged, but pyrox GP 9.4 covers [GP 7.7], which is the same item) → pyrox GP 9.4
- [A.13] VSSGP, a variational posterior over RFF frequencies (not flagged, same as [GP 7.17], which pyrox's contents do not name yet) → pyrox GP 9.4
- [A.14] Orthogonal random features (not flagged, same as [GP 7.11]) → [kernellib chapter 17](#tutorials-gp-kernellib-17)
- [A.15] HSGP → pyrox GP 9.4 [GP 7.12]
- [A.16] Whitened SVGP as Bayesian linear regression → [gaussx chapter 12](#tutorials-linalg-gaussx-12) (port G `whitened_svgp`), with pyrox GP 10.4
- [A.44] Three-pattern regression masterclass → pyrox GP 13.1
- [B.13] Expectation propagation for classification → pyrox GP 11.4
- [C.4] Deep kernels → pyrox GP 12.2
- [C.8] Pathwise sampling for BNNs → pyrox GP 8.2 and [gaussx chapter 9](#tutorials-linalg-gaussx-9) (the BNN case, sampling from `LastLayerLaplace`, has no sampler yet; `predict` returns moments)
- [D.4] Laplace mechanics → pyrox GP 11.3
- [D.5] Gauss–Newton → pyrox GP 11.3
- [D.6] Quasi-Newton site updates → pyrox GP 11.3
- [D.7] Posterior linearisation → pyrox GP 11.3
- [D.8] Hutchinson Hessian and GGN diagonals → [gaussx chapter 12](#tutorials-linalg-gaussx-12)
- [D.13] Moment-matching predictive, unscented → [gaussx chapter 12](#tutorials-linalg-gaussx-12)
- [D.14] Variational guides → pyrox GP 10.3
- [D.15] Natural-gradient VI → [gaussx chapter 12](#tutorials-linalg-gaussx-12)
- [E.2] Ensemble primitives → pyrox GP 13.4
- [E.3] EnsembleMAP and EnsembleVI runners → pyrox GP 13.4
- [E.4] Ensemble runner by vmap over PRNG keys (not flagged; it is the same code as the runners, shipped as `EnsembleMAP` and `EnsembleVI`) → pyrox GP 13.4
- [F.3] NLPD, CRPS and coverage diagnostics → pyrox GP 17.2

Items [the fields page](#tutorials-nf) places:

- [A.6] Fixed feature maps: polynomial, Fourier, wavelet and Gaussian-bump bases → [functax chapter 5](#tutorials-disc-functax-5) on [the discretisation page](#tutorials-disc-functax-5), where the bases are taught as fields before they are features.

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

