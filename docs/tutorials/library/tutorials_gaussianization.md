---
title: "Gaussianization: the tutorial map"
subtitle: "GeoStack · library tutorials · 22 December 2026"
short_title: "Gaussianization"
description: "Gaussianization flows: gauss_flows' own list of 80 notebooks in 23 chapters, each with its level, its role and what you call in it, plus 6 rbig and 2 pyrox-flows notebooks, with what is owned elsewhere and what is missing."
label: "tutorials-gauss"
date: "2026-12-22"
keywords: ["tutorials", "gaussianization", "gauss_flows", "rbig", "pyrox-flows", "kernellib", "diagnostix"]
---

+++ {"part": "abstract"}

This page lists the tutorials on turning data into a Gaussian and back.
gauss_flows has 80 notebooks, from the change of variables to applications on the Earth and in society.
rbig and pyrox-flows have no contents page of their own for this subject yet, so their 6 and 2 notebooks keep the parts and numbers this page gave them.

+++

Each library's list was copied from its own contents page on 22 December 2026, so its chapters, numbers and tags are the ones you find there.
[Levels, roles and what you call](#library-tutorials-tags) says what the tags mean, and most of the text around the lists is from 8 December.
The list this page had before, with the master-list IDs, the key equations and the sources, is [in the history](https://github.com/jejjohnson/geostack/blob/e27578d/docs/tutorials/library/tutorials_gaussianization.md).

(tutorials-gauss-gauss_flows)=
## gauss_flows: Make it Gaussian (80 notebooks)

These are gauss_flows's own chapters and notebooks, with gauss_flows's numbers, so 1.1 is the same notebook here and there.
[gauss_flows's page](https://jejjohnson.github.io/gauss_flows/tutorials/) is the source: it also gives each chapter's objectives and equations, and lists what has to be built first.
⚒ marks a notebook that needs code we don't have yet.

:::{dropdown} The contents as a tree
```text
L1    sentence                Make it Gaussian (80)
                              ├── I · One idea: change the variable (15): how do you make one thing Gaussian?
L2    verb                    │   ├── 1  Change of variables
L3  ✓ verb         structure  │   │   ├── 1.1  Stretch the line, keep the probability
L3  ✓ adjective    primitive  │   │   ├── 1.2  Which way is cheap? Density against samples
L3  ✓ noun         algorithm  │   │   ├── 1.3  Why a Gaussian at the end? Destroying a density
L3  ✓ verb                    │   │   └── 1.4  Is it Gaussian yet?
L2    noun                    │   ├── 2  One variable: the CDF
L3  ✓ noun         structure  │   │   ├── 2.1  Ranks to normal scores: ECDF and histograms
L3  ✓ noun         structure  │   │   ├── 2.2  Smooth it: KDE and mixtures
L3  ✓ noun         structure  │   │   ├── 2.3  Bend it: monotone splines
L3  ✓ adjective    structure  │   │   ├── 2.4  Learn it: a trainable mixture CDF
L3  ✓ verb         primitive  │   │   ├── 2.5  Going back: inverting a CDF
L3  ✓ adjective    structure  │   │   └── 2.6  Edges, tails, counts and floating point
L2    noun                    │   └── 3  Many variables: the mixing
L3  ○ noun phrase  model      │       ├── 3.1  One pass only: the Gaussian copula, and what it misses
L3  ✓ noun                    │       ├── 3.2  The rotation zoo: PCA, ICA, random
L3  ✓ adjective    structure  │       ├── 3.3  Rotations you can train, and where to start them
L3  ✓ noun         structure  │       ├── 3.4  Almost rotations: 1×1 convolution, LU, ActNorm
L3  ○ noun         structure  │       └── 3.5  No rotation: radial Gaussianization and divisive normalisation
                              ├── II · Fit it layer by layer: RBIG (4): how far can you get without training?
L2    adverb                  │   └── 4  The loop
L3  ✓ verb         algorithm  │       ├── 4.1  Marginal, rotate, repeat
L3  ✓ verb         algorithm  │       ├── 4.2  When to stop
L3  ✓ noun         algorithm  │       ├── 4.3  Which rotation?
L3  ◐ adverb                  │       └── 4.4  Look for the worst direction: sliced Gaussianization
                              ├── III · Train it end to end (12): what does training buy?
L2    adverb                  │   ├── 5  Parametric flows
L3  ✓ verb         primitive  │   │   ├── 5.1  Maximum likelihood for a stack of layers
L3  ✓ adverb       algorithm  │   │   ├── 5.2  RBIG as the warm start
L3  ✓ verb         primitive  │   │   └── 5.3  Open it up: what each layer did
L2    adjective               │   ├── 6  Let one variable steer another
L3  ○ adjective    setup      │   │   ├── 6.1  One at a time: triangular maps and autoregressive flows
L3  ✓ adjective    structure  │   │   ├── 6.2  Half at a time: coupling
L3  ✓ noun         structure  │   │   ├── 6.3  The transformer menu: affine, spline, mixture, sigmoid
L3  ✓ noun         structure  │   │   ├── 6.4  Conditioners and masks
L3  ✓ adjective    setup      │   │   ├── 6.5  Diagonal or coupling? When they are the same flow
L3  ✓ adjective    setup      │   │   └── 6.6  Depth, gradients and residual maps
L2    adjective               │   └── 7  Conditional flows
L3  ✓ adverb       structure  │       ├── 7.1  Three ways to condition
L3  ✓ adjective    structure  │       ├── 7.2  Conditional densities
L3  ✓ noun phrase  structure  │       └── 7.3  One flow for every observation: amortised posteriors
                              ├── IV · Make it continuous (7): what if there were infinitely many layers?
L2    adjective               │   ├── 8  Follow an ODE
L3  ✓ adjective    structure  │   │   ├── 8.1  Infinitely many layers: FFJORD
L3  ✓ adverb       structure  │   │   ├── 8.2  Guess the trace: Hutchinson's estimator
L3  ✓ adjective    structure  │   │   ├── 8.3  The linear case: the matrix exponential
L3  ○ adverb       structure  │   │   ├── 8.4  Skip the solver: neural flows
L3  ✓ noun phrase  structure  │   │   └── 8.5  Latent ODEs
L2    adverb                  │   └── 9  Add noise until it is Gaussian
L3  ○ adverb       structure  │       ├── 9.1  Diffusion, and the flow hidden inside it
L3  ○ adverb       structure  │       └── 9.2  Flow matching: learn the path without simulating it
                              ├── V · Drop the invertibility (12): what if the map can't be undone?
L2    noun                    │   ├── 10 Fewer dimensions
L3  ✓ noun         model      │   │   ├── 10.1 One rule for every layer: the SurVAE family
L3  ✓ noun         structure  │   │   ├── 10.2 Drop coordinates, keep an exact density: slicing
L3  ○ noun                    │   │   ├── 10.3 Data on a thin surface: the rectangular change of variables
L3  ○ noun                    │   │   ├── 10.4 Injective flows: learn the surface and the density
L3  ◐ adjective               │   │   └── 10.5 Lossy RBIG: drop what is already Gaussian
L2    noun                    │   ├── 11 More dimensions
L3  ✓ noun         structure  │   │   ├── 11.1 Give a coordinate a partner: augment and dequantise
L3  ✓ noun         structure  │   │   ├── 11.2 Random both ways: the VAE as a layer
L3  ○ noun                    │   │   └── 11.3 Many maps at once: indexed and stochastic flows
L2    adjective               │   └── 12 Learn the inverse
L3  ○ adjective               │       ├── 12.1 Invertible, but with no formula: residual flows
L3  ○ adjective               │       ├── 12.2 Any network: free-form flows
L3  ○ verb                    │       ├── 12.3 Can you trust it? Round trips and true likelihoods
L3  ○ adjective               │       └── 12.4 A narrow middle: free-form flows with fewer dimensions
                              ├── VI · Data as they come (13): what if it isn't a clean table?
L2    noun                    │   ├── 13 Circles and spheres
L3  ◐ noun         structure  │   │   ├── 13.1 Angles: the circle and the torus
L3  ◐ noun         structure  │   │   ├── 13.2 The globe: flows on the sphere
L3  ○ adjective               │   │   └── 13.3 Any surface you can project onto: free-form again
L2    noun                    │   ├── 14 Time series
L3  ○ noun         algorithm  │   │   ├── 14.1 What must be Gaussian? Each value, or the whole window
L3  ○ verb         model      │   │   └── 14.2 Forecast in the Gaussian space
L2    noun                    │   ├── 15 Events in time
L3  ○ noun                    │   │   ├── 15.1 Make it Poisson: the time to the next event
L3  ○ noun                    │   │   └── 15.2 Between events: a state that flows and jumps, and where the next one lands
L2    noun                    │   ├── 16 Images and fields
L3  ◐ noun         structure  │   │   ├── 16.1 Rotations for images: DCT, wavelets, channels
L3  ○ noun         algorithm  │   │   ├── 16.2 Patches: a prior from a handful of images
L3  ○ adjective    structure  │   │   ├── 16.3 Coarse to fine: a multiscale flow
L3  ○ noun                    │   │   └── 16.4 Space-time cubes
L2    adjective               │   └── 17 Data with holes
L3  ○ adjective    setup      │       ├── 17.1 Learn from incomplete rows
L3  ○ verb         setup      │       └── 17.2 Fill the holes, many ways
                              ├── VII · Now use it (13): what can you do once it is Gaussian?
L2    verb                    │   ├── 18 Measure information
L3  ◐ verb         primitive  │   │   ├── 18.1 Entropy and total correlation: add up what each layer removed
L3  ◐ verb                    │   │   ├── 18.2 Mutual information, where correlation sees nothing
L3  ◐ verb         primitive  │   │   ├── 18.3 How different are two datasets? KL and JSD
L3  ○ verb                    │   │   ├── 18.4 More than two: conditional information, synergy, redundancy
L3  ○ verb                    │   │   ├── 18.5 How wrong is the estimate? Bias, variance, sample size
L3  ◐ verb                    │   │   └── 18.6 Dependence as a loss: a frozen flow as the penalty
L2    verb                    │   ├── 19 Use the density
L3  ◐ verb                    │   │   ├── 19.1 Anomaly detection
L3  ○ verb         algorithm  │   │   ├── 19.2 When likelihood lies: out-of-distribution and typicality
L3  ◐ verb                    │   │   └── 19.3 Everyday jobs with a fitted RBIG: classify, cluster, select, reduce
L2    adverb                  │   ├── 20 Work in the Gaussian space
L3  ○ adverb       setup      │   │   ├── 20.1 A Kalman filter for non-Gaussian data
L3  ○ noun                    │   │   └── 20.2 A flow as the prior of a Bayesian model
L2    verb                    │   └── 21 Simulation-based inference
L3  ○ verb         structure  │       ├── 21.1 From a simulator to a posterior: learn the posterior or the likelihood
L3  ○ verb                    │       └── 21.2 Can you trust it? Calibration, and a simulator that is wrong
                              └── VIII · Put it to work (4)
L1    sentence                    ├── 22 Earth
L1  ○ sentence     algorithm      │   ├── 22.1 Bias correction: from quantile mapping to a joint map
L1  ○ sentence                    │   ├── 22.2 Information in Earth data cubes
L1  ○ sentence     setup          │   └── 22.3 Rain: zeros, skew and extremes
L1    sentence                    └── 23 Society
L1  ◐ sentence                        └── 23.1 Fair predictions on census data
```
:::

### Part I · One idea: change the variable

*How do you make one thing Gaussian?*

(tutorials-gauss-gauss_flows-1)=
#### 1 · Change of variables

**Level 2 · verb.** Change the variable, and keep the probability. [The chapter in gauss_flows](https://jejjohnson.github.io/gauss_flows/tutorials/#gz-ch1).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 1.1 | Stretch the line, keep the probability | verb | `MixtureGaussianCDF` (structure) | the formula on a line and in many dimensions, logs, why log-determinants add | exists, change of variables, composition |
| 1.2 | Which way is cheap? Density against samples | adjective | `monotone_inverse` (primitive) | an easy direction and a hard one, the round trip, which one training needs | exists, forward and inverse |
| 1.3 | Why a Gaussian at the end? Destroying a density | noun | `fit_rbig` (algorithm) | maximum entropy, independent coordinates, removing structure step by step | exists, why a standard Gaussian, density destructors |
| 1.4 | Is it Gaussian yet? | verb | — | QQ-plots, skewness and kurtosis, negentropy, the energy distance | exists, diagnostics |

(tutorials-gauss-gauss_flows-2)=
#### 2 · One variable: the CDF

**Level 2 · noun.** The one-variable map, which straightens each axis. [The chapter in gauss_flows](https://jejjohnson.github.io/gauss_flows/tutorials/#gz-ch2).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 2.1 | Ranks to normal scores: ECDF and histograms | noun | `HistogramCDF` (structure) | rank, uniform, normal; how fast the estimate improves; the edges | exists, ECDF and histograms |
| 2.2 | Smooth it: KDE and mixtures | noun | `MixtureGaussianCDF` (structure) | bandwidth, number of components, held-out scores | exists, KDE and mixture CDFs |
| 2.3 | Bend it: monotone splines | noun | `RQSplineMarginal` (structure) | never going down, knots and slopes, a formula for the inverse | exists, spline CDFs |
| 2.4 | Learn it: a trainable mixture CDF | adjective | `MixtureGaussianCDF` (structure) | maximum likelihood, parameters without constraints | exists, learnable mixture CDF |
| 2.5 | Going back: inverting a CDF | verb | `monotone_inverse` (primitive) | bisection, Newton, a safe mix of both, gradients of the answer | exists, inversion strategies |
| 2.6 | Edges, tails, counts and floating point | adjective | `MixtureLogisticCDF` (structure) | values beyond the data, saturated CDFs, ties and integers, what the round trip loses | exists, numerical mechanics, boundaries and support |

(tutorials-gauss-gauss_flows-3)=
#### 3 · Many variables: the mixing

**Level 2 · noun.** The mixing, which turns the axes. [The chapter in gauss_flows](https://jejjohnson.github.io/gauss_flows/tutorials/#gz-ch3).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 3.1 | One pass only: the Gaussian copula, and what it misses | noun phrase | `StructuredGaussian` (model) | normal scores and one correlation matrix, links without correlation, joint extremes | new, on `HistogramCDF`, `StructuredGaussian` |
| 3.2 | The rotation zoo: PCA, ICA, random | noun | — | what each looks for, why margins alone stall | exists, the rotation zoo |
| 3.3 | Rotations you can train, and where to start them | adjective | `HouseholderRotation` (structure) | Householder reflections, the Cayley map, frozen frames and warm starts | exists, trainable orthogonals, warm starts |
| 3.4 | Almost rotations: 1×1 convolution, LU, ActNorm | noun | `Invertible1x1Conv` (structure) | mixing channels, a cheap determinant, scales learned from the first batch | exists, 1×1 convolution and ActNorm |
| 3.5 | No rotation: radial Gaussianization and divisive normalisation | noun | `GeneralizedDivisiveNormalization1D` (structure) | distance from the centre, each value divided by its neighbourhood, images against tangled data | new, on `GeneralizedDivisiveNormalization1D` |

### Part II · Fit it layer by layer: RBIG

*How far can you get without training?*

(tutorials-gauss-gauss_flows-4)=
#### 4 · The loop

**Level 2 · adverb.** Layer by layer, with nothing trained. [The chapter in gauss_flows](https://jejjohnson.github.io/gauss_flows/tutorials/#gz-ch4).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 4.1 | Marginal, rotate, repeat | verb | `fit_rbig` (algorithm) | one layer, the stack, running it backwards, the density | exists, the RBIG loop |
| 4.2 | When to stop | verb | `fit_rbig` (algorithm) | dependence removed per layer, the noise floor, a stopping rule | exists, convergence and stopping |
| 4.3 | Which rotation? | noun | `fit_rbig` (algorithm) | PCA, ICA and random on three datasets, time against layers | exists, rotation choices |
| 4.4 | Look for the worst direction: sliced Gaussianization | adverb | — | a search over directions, high dimensions with few samples, sample quality | port, rbig [core demo](https://jejjohnson.github.io/rbig/sliced-gaussianization/), [convergence](https://jejjohnson.github.io/rbig/sig-vs-rbig-convergence/), [density](https://jejjohnson.github.io/rbig/gis-density-estimation/), [samples](https://jejjohnson.github.io/rbig/sig-sampling-quality/) |

### Part III · Train it end to end

*What does training buy?*

(tutorials-gauss-gauss_flows-5)=
#### 5 · Parametric flows

**Level 2 · adverb.** All layers at once, by maximum likelihood. [The chapter in gauss_flows](https://jejjohnson.github.io/gauss_flows/tutorials/#gz-ch5).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 5.1 | Maximum likelihood for a stack of layers | verb | `negative_log_likelihood` (primitive) | the two terms of the loss, early stopping, trained against greedy | exists, NLL training |
| 5.2 | RBIG as the warm start | adverb | `fit_rbig` (algorithm) | what is handed over, the same budget, learning rates, diagonal and coupling flows | exists, warm start, for coupling flows |
| 5.3 | Open it up: what each layer did | verb | `negative_log_likelihood` (primitive) | block by block, training rows against held-out rows | exists, layer-wise inspection |

(tutorials-gauss-gauss_flows-6)=
#### 6 · Let one variable steer another

**Level 2 · adjective.** Triangular: some variables steer the map of the others. [The chapter in gauss_flows](https://jejjohnson.github.io/gauss_flows/tutorials/#gz-ch6).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 6.1 | One at a time: triangular maps and autoregressive flows | adjective | `flowjax.flows.masked_autoregressive_flow` (setup) | the chain rule as a flow, conditional CDFs, fast to score or fast to sample | new, on flowjax's `masked_autoregressive_flow` |
| 6.2 | Half at a time: coupling | adjective | `AffineCoupling` (structure) | the triangular Jacobian, the inverse that skips the network | exists, the coupling pattern |
| 6.3 | The transformer menu: affine, spline, mixture, sigmoid | noun | `RQSplineCoupling` (structure) | what one layer can bend, cost, accuracy of the inverse | exists, the transformer menu |
| 6.4 | Conditioners and masks | noun | `MixtureGaussianCDFCoupling` (structure) | width and depth, bounded scales, who steers whom | exists, conditioners, masks |
| 6.5 | Diagonal or coupling? When they are the same flow | adjective | `coupling_gaussianization_flow` (setup) | likelihood per parameter, a conditioner that starts at zero, where they part | exists, diagonal against coupling, equivalence |
| 6.6 | Depth, gradients and residual maps | adjective | `coupling_gaussianization_flow` (setup) | what depth buys, gradients at the start, small steps | exists, depth and residual maps |

(tutorials-gauss-gauss_flows-7)=
#### 7 · Conditional flows

**Level 2 · adjective.** Conditional: another map for every context. [The chapter in gauss_flows](https://jejjohnson.github.io/gauss_flows/tutorials/#gz-ch7).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 7.1 | Three ways to condition | adverb | `Conditioner` (structure) | in the base, in the coupling, around a layer | exists, three ways to condition |
| 7.2 | Conditional densities | adjective | `RQSplineCoupling` (structure) | a shape that changes with the context, calibration per slice | exists, conditional density |
| 7.3 | One flow for every observation: amortised posteriors | noun phrase | `RQSplineCoupling` (structure) | an exact case to check against, several modes, the price of sharing one network | exists, amortised posterior |

### Part IV · Make it continuous

*What if there were infinitely many layers?*

(tutorials-gauss-gauss_flows-8)=
#### 8 · Follow an ODE

**Level 2 · adjective.** Continuous: many tiny layers, or one differential equation. [The chapter in gauss_flows](https://jejjohnson.github.io/gauss_flows/tutorials/#gz-ch8).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 8.1 | Infinitely many layers: FFJORD | adjective | `FFJORD` (structure) | a vector field, the density along the path, solver accuracy | exists, FFJORD |
| 8.2 | Guess the trace: Hutchinson's estimator | adverb | `FFJORD` (structure) | random probes, their variance, fixed probes while training | exists, Hutchinson's trace |
| 8.3 | The linear case: the matrix exponential | adjective | `MatrixExponential` (structure) | a closed form, any time after training, the ceiling of an affine map | exists, matrix exponential |
| 8.4 | Skip the solver: neural flows | adverb | `ContinuousAffineCoupling` (structure) | a map that starts as the identity, any time in one pass, stopping and starting again | new, on `ContinuousAffineCoupling`, `MatrixExponential` |
| 8.5 | Latent ODEs | noun phrase | `DiffeqMLP` (structure) | irregular times, a code and its prior, closing the gap with a flow | exists, latent ODEs |

(tutorials-gauss-gauss_flows-9)=
#### 9 · Add noise until it is Gaussian

**Level 2 · adverb.** By adding noise until the data are Gaussian. [The chapter in gauss_flows](https://jejjohnson.github.io/gauss_flows/tutorials/#gz-ch9).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 9.1 | Diffusion, and the flow hidden inside it | adverb | `FFJORD` (structure) | a known score in one dimension, the probability-flow ODE, a likelihood from it | new, on `FFJORD`, `DiffeqMLP` |
| 9.2 | Flow matching: learn the path without simulating it | adverb | `DiffeqMLP` (structure) | a regression on velocities, crossing paths and why they average out, steps against quality | new, on `DiffeqMLP` |

### Part V · Drop the invertibility

*What if the map can't be undone?*

(tutorials-gauss-gauss_flows-10)=
#### 10 · Fewer dimensions

**Level 2 · noun.** A map that loses dimensions, and what it costs. [The chapter in gauss_flows](https://jejjohnson.github.io/gauss_flows/tutorials/#gz-ch10).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 10.1 | One rule for every layer: the SurVAE family | noun | `SurVAEFlow` (model) | bijection, surjection, random; the absolute value and sorting | exists, the SurVAE taxonomy |
| 10.2 | Drop coordinates, keep an exact density: slicing | noun | `Slice` (structure) | a model for what was dropped, the price of a poor one | exists, slicing, first half |
| 10.3 | Data on a thin surface: the rectangular change of variables | noun | — | length, area and volume, the term that doesn't add up, a circle checked by hand | new |
| 10.4 ⚒ | Injective flows: learn the surface and the density | noun | — | projection error first, density second, noise around the surface | new, on `InjectiveFlow` |
| 10.5 | Lossy RBIG: drop what is already Gaussian | adjective | — | structure against variance, what a reconstruction loses | port, rbig [reducer](https://jejjohnson.github.io/rbig/negentropy-reduction/), [dimension-reducing rotations](https://jejjohnson.github.io/rbig/dimensionality-reduction/) |

(tutorials-gauss-gauss_flows-11)=
#### 11 · More dimensions

**Level 2 · noun.** A map that gains dimensions, and the bound you pay with. [The chapter in gauss_flows](https://jejjohnson.github.io/gauss_flows/tutorials/#gz-ch11).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 11.1 | Give a coordinate a partner: augment and dequantise | noun | `Augment` (structure) | a partner for coupling, importance weights that close the gap, decimals for counts | exists, augmentation and dequantisation, second half |
| 11.2 | Random both ways: the VAE as a layer | noun | `VAE` (structure) | an encoder and a decoder, a gap in closed form, stacked layers | exists, stochastic transforms |
| 11.3 ⚒ | Many maps at once: indexed and stochastic flows | noun | — | shapes one map can't reach, a random index, steps on a known energy | new, on `IndexedBijection`, `LangevinStep` |

(tutorials-gauss-gauss_flows-12)=
#### 12 · Learn the inverse

**Level 2 · adjective.** Free-form: any network, with a learned inverse. [The chapter in gauss_flows](https://jejjohnson.github.io/gauss_flows/tutorials/#gz-ch12).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 12.1 ⚒ | Invertible, but with no formula: residual flows | adjective | — | a bounded slope, an inverse by repetition, a series for the determinant | new, on `IResBlock` |
| 12.2 ⚒ | Any network: free-form flows | adjective | — | two networks and one loss, what the probe estimates, the weight of the round trip | new, on `free_form_loss`, `FreeFormFlow` |
| 12.3 ⚒ | Can you trust it? Round trips and true likelihoods | verb | — | a loss that isn't a likelihood, the full Jacobian on a few points, a score that lies | new, on `FreeFormFlow` |
| 12.4 ⚒ | A narrow middle: free-form flows with fewer dimensions | adjective | — | an autoencoder with a density, choosing the width | new, on `InjectiveFlow`, `free_form_loss` |

### Part VI · Data as they come

*What if it isn't a clean table?*

(tutorials-gauss-gauss_flows-13)=
#### 13 · Circles and spheres

**Level 2 · noun.** Data on circles, spheres and other surfaces. [The chapter in gauss_flows](https://jejjohnson.github.io/gauss_flows/tutorials/#gz-ch13).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 13.1 | Angles: the circle and the torus | noun | `CircularRQSplineCoupling` (structure) | periodic splines, shifts and wraps, wind direction with time of day | port, torus |
| 13.2 | The globe: flows on the sphere | noun | `RQSplineCoupling` (structure) | a chart and its blind spot, density per area, von Mises–Fisher | port, flow on the sphere |
| 13.3 ⚒ | Any surface you can project onto: free-form again | adjective | — | a projection instead of a chart, probes along the surface, sphere and torus with one class | new, on `free_form_loss` |

(tutorials-gauss-gauss_flows-14)=
#### 14 · Time series

**Level 2 · noun.** Data in time. [The chapter in gauss_flows](https://jejjohnson.github.io/gauss_flows/tutorials/#gz-ch14).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 14.1 | What must be Gaussian? Each value, or the whole window | noun | `fit_rbig` (algorithm) | margins, windows as vectors, a test that shuffles time | new, on `fit_rbig` |
| 14.2 | Forecast in the Gaussian space | verb | `LinearGaussianSSM` (model) | a warped linear model, a flow on the past, full forecasts and their scores | new, on `RQSplineMarginal`, `Conditioner`, `LinearGaussianSSM` |

(tutorials-gauss-gauss_flows-15)=
#### 15 · Events in time

**Level 2 · noun.** Data that are events. [The chapter in gauss_flows](https://jejjohnson.github.io/gauss_flows/tutorials/#gz-ch15).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 15.1 ⚒ | Make it Poisson: the time to the next event | noun | — | a clock from the running rate, waits learned with a flow, the wait that never ended | new, on xtremax's `ExponentialHawkes`, `RenewalProcess`, pyrox's `flow_to_numpyro` |
| 15.2 ⚒ | Between events: a state that flows and jumps, and where the next one lands | noun | — | a memory with a clock, aftershocks in time and space, no solver and no grid | new, on `GRUFlow`, `ContinuousAffineCoupling`, xtremax's `SpatioTemporalHawkes` |

(tutorials-gauss-gauss_flows-16)=
#### 16 · Images and fields

**Level 2 · noun.** Data that are images and fields. [The chapter in gauss_flows](https://jejjohnson.github.io/gauss_flows/tutorials/#gz-ch16).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 16.1 | Rotations for images: DCT, wavelets, channels | noun | `HaarWavelet` (structure) | orthogonal and fast, what each makes independent | port, rbig [image rotations](https://jejjohnson.github.io/rbig/image-rotations/) + new, on `HaarWavelet`, `Orthogonal1x1Conv` |
| 16.2 | Patches: a prior from a handful of images | noun | `fit_rbig` (algorithm) | cut, Gaussianize, merge; deblur, sharpen and fill; what patches can't know | new, on `fit_rbig`, `coupling_gaussianization_flow` |
| 16.3 | Coarse to fine: a multiscale flow | adjective | `Squeeze` (structure) | squeeze and split, small steps, samples at every scale | new, on `Squeeze`, `ActNorm`, `Invertible1x1Conv` |
| 16.4 | Space-time cubes | noun | — | which piece is one sample, neighbours in space against neighbours in time | new, on rbig's `XarrayRBIG` |

(tutorials-gauss-gauss_flows-17)=
#### 17 · Data with holes

**Level 2 · adjective.** Data with holes. [The chapter in gauss_flows](https://jejjohnson.github.io/gauss_flows/tutorials/#gz-ch17).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 17.1 | Learn from incomplete rows | adjective | `coupling_gaussianization_flow` (setup) | deleted rows and filled means, guess and refit, gaps for a reason | new, on `coupling_gaussianization_flow`, `negative_log_likelihood` |
| 17.2 | Fill the holes, many ways | verb | `coupling_gaussianization_flow` (setup) | sampling what is missing given what is there, moves in the Gaussian space, one best guess against many | new, on `coupling_gaussianization_flow` |

### Part VII · Now use it

*What can you do once it is Gaussian?*

(tutorials-gauss-gauss_flows-18)=
#### 18 · Measure information

**Level 2 · verb.** Measure how much the variables share. [The chapter in gauss_flows](https://jejjohnson.github.io/gauss_flows/tutorials/#gz-ch18).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 18.1 | Entropy and total correlation: add up what each layer removed | verb | `total_correlation_reduction` (primitive) | one-variable entropies, the sum over layers, three estimators against the truth | port, information theory, rbig [measures](https://jejjohnson.github.io/rbig/information-theory/) |
| 18.2 | Mutual information, where correlation sees nothing | verb | — | curves, circles and groups of variables, units | port, rbig [one dimension](https://jejjohnson.github.io/rbig/dependence-1d/), [two dimensions](https://jejjohnson.github.io/rbig/dependence-2d/) |
| 18.3 | How different are two datasets? KL and JSD | verb | `kl_divergence_reduction` (primitive) | a map fitted on one and applied to the other, a symmetric version | port, information theory, rbig [market data](https://jejjohnson.github.io/rbig/real-world-it/) |
| 18.4 | More than two: conditional information, synergy, redundancy | verb | — | a common cause, a pair that only works together, the sign of the answer | new, on rbig's `estimate_cmi`, `estimate_interaction_information`, `estimate_o_information` |
| 18.5 | How wrong is the estimate? Bias, variance, sample size | verb | — | a known truth, dimension against sample size, shuffling as a zero | new, on rbig's `estimate_tc`, `estimate_mi` |
| 18.6 | Dependence as a loss: a frozen flow as the penalty | verb | — | fit the map once, freeze it, gradients through a measure, against HSIC | port, rbig [fairness](https://jejjohnson.github.io/rbig/fairness-transform/) + new |

(tutorials-gauss-gauss_flows-19)=
#### 19 · Use the density

**Level 2 · verb.** Use the density: flag, score, classify. [The chapter in gauss_flows](https://jejjohnson.github.io/gauss_flows/tutorials/#gz-ch19).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 19.1 | Anomaly detection | verb | — | a threshold from false alarms, what a copula or a covariance would miss | port, rbig [outlier detection](https://jejjohnson.github.io/rbig/outlier-detection/) |
| 19.2 | When likelihood lies: out-of-distribution and typicality | verb | `fit_gaussianization_flow` (algorithm) | the empty middle of a Gaussian, simple images that score high, a ratio to a background model | new, on `fit_gaussianization_flow` |
| 19.3 | Everyday jobs with a fitted RBIG: classify, cluster, select, reduce | verb | — | one map and several scikit-learn estimators, where each beats the linear version | port, rbig [classifier](https://jejjohnson.github.io/rbig/bayes-classifier/), [clusters](https://jejjohnson.github.io/rbig/gaussianize-then-cluster/), [features](https://jejjohnson.github.io/rbig/mi-feature-selection/), [residuals](https://jejjohnson.github.io/rbig/residual-diagnostics/) |

(tutorials-gauss-gauss_flows-20)=
#### 20 · Work in the Gaussian space

**Level 2 · adverb.** In the Gaussian space, with the algorithm unchanged. [The chapter in gauss_flows](https://jejjohnson.github.io/gauss_flows/tutorials/#gz-ch20).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 20.1 | A Kalman filter for non-Gaussian data | adverb | `normalizing_kalman_filter` (setup) | an exact case, positive states, better error bars against better averages, ensembles | new, on `normalizing_kalman_filter`, `TransformFilter`, `ConjugateTransformFilter` |
| 20.2 | A flow as the prior of a Bayesian model | noun | — | a prior learned from old cases, what it rules out, when there are too few old cases | new, on pyrox's `flow_to_numpyro` |

(tutorials-gauss-gauss_flows-21)=
#### 21 · Simulation-based inference

**Level 2 · verb.** Infer from a simulator, then check it. [The chapter in gauss_flows](https://jejjohnson.github.io/gauss_flows/tutorials/#gz-ch21).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 21.1 | From a simulator to a posterior: learn the posterior or the likelihood | verb | `RQSplineCoupling` (structure) | a budget of runs, one network for all observations against rounds for one, summaries of long data | new, on `Conditioner`, `RQSplineCoupling`, pipekit's `SimulationDataset` |
| 21.2 | Can you trust it? Calibration, and a simulator that is wrong | verb | — | rank histograms, coverage, too narrow and too wide, an observation the simulator can't make | new, on diagnostix's `rank_histogram`, `coverage` |

### Part VIII · Put it to work

(tutorials-gauss-gauss_flows-22)=
#### 22 · Earth

**Level 1 · sentence.** Bias, information and rain, from raw records to an answer. [The chapter in gauss_flows](https://jejjohnson.github.io/gauss_flows/tutorials/#gz-ch22).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 22.1 | Bias correction: from quantile mapping to a joint map | sentence | `fit_rbig` (algorithm) | one variable, several together, a change of climate between training and use | new, on `fit_rbig` |
| 22.2 | Information in Earth data cubes | sentence | — | what one variable tells about another, space against time, redundancy | new, on rbig's `XarrayRBIG`, `estimate_mi` |
| 22.3 | Rain: zeros, skew and extremes | sentence | `coupling_gaussianization_flow` (setup) | a point mass at zero, a heavy tail, joint extremes at several stations | new, on `HistogramCDF`, `coupling_gaussianization_flow` |

(tutorials-gauss-gauss_flows-23)=
#### 23 · Society

**Level 1 · sentence.** Fair predictions on census data, with the trade-off drawn. [The chapter in gauss_flows](https://jejjohnson.github.io/gauss_flows/tutorials/#gz-ch23).

| # | Tutorial | Role | You call | Key concepts | Status |
| --- | --- | --- | --- | --- | --- |
| 23.1 | Fair predictions on census data | sentence | — | a leaky form, clean the inputs or penalise the output, the curve, rates per group | port, rbig [fairness](https://jejjohnson.github.io/rbig/fairness-transform/) + new |

(tutorials-gauss-rbig)=
## rbig: rotation-based iterative Gaussianization and its information measures (6 notebooks)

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
| 00 | Entropy, negentropy, mutual information, total correlation and KL | 14.1, 14.2, 14.3 | exists B `06_information_theory` + new, on `mutual_information_rbig`, `total_correlation_rbig`, `kl_divergence_rbig` | entropy and negentropy from the Gaussianized residual, mutual information and total correlation, KL between empirical distributions by change of variables |
| 01 | Dependence in one and two dimensions, RBIG-MI against HSIC and MMD | 14.4, 14.5 | exists B `09_dependence_1d` and `10_dependence_2d` | RBIG-MI against HSIC and MMD in 1-D, two-dimensional dependence cases |
| 02 | Real-world information-theoretic pipelines and dimensionality reduction | 14.6, 14.7 | exists B `11_real_world_it` and `13_dimensionality_reduction` | real-data information-theoretic pipelines, dimensionality reduction by Gaussianization |
| 03 | Bias, variance and confidence intervals of RBIG-based estimators | 14.8, 20.5 | new | plug-in bias, effective sample size in high d, jackknife and bootstrap intervals |

rbig notebooks that have no master-list ID and are not scoped here: `01_marginal_transforms`, `03_rbig_walkthrough`, `04_rbig_demo`, `05_rbig_loss`, `07_boundary_issues`, `08_rotation_choices` (these overlap gauss_flows chapters [2](#tutorials-gauss-gauss_flows-2) to [4](#tutorials-gauss-gauss_flows-4)), the sliced-Gaussianization set `14` to `18`, and the applications `19` to `25` (outliers, negentropy reduction, MI feature selection, clustering, Bayes classifier, `24_fairness_transform`, residual diagnostics).

**Links out**
- [gauss_flows chapter 4](#tutorials-gauss-gauss_flows-4).A The canonical RBIG loop, and 3.C Rotation choices: the algorithm and the rotations that every rbig notebook assumes.
- [gauss_flows chapter 1](#tutorials-gauss-gauss_flows-1).E Gaussianity diagnostics: negentropy and the QQ checks that 14.1 builds on.
- gauss_flows `info_theory` module and flat F `10_information_theory`: the flow-based Monte-Carlo estimators, the alternative to the RBIG-way ones in Part 1.
- gaussx chapters [1](#tutorials-linalg-gaussx-1) and [3](#tutorials-linalg-gaussx-3) Quadratic forms, entropy and KL: the Gaussian closed forms that the estimators are checked against.
- kernellib chapters [8](#tutorials-gp-kernellib-8) and [10](#tutorials-gp-kernellib-10) Kernel statistics (00 HSIC, 01 MMD): the competitors in 01.
- geotoolz-patcher: patch extraction for the image and climate-tensor notebooks.

(tutorials-gauss-pyrox)=
## pyrox: normalizing flows in NumPyro (2 notebooks)

pyrox-flows (`packages/pyrox-flows`, 0.0.1) holds the NumPyro bridges that left gauss_flows: `flow_to_numpyro`, `FlowGuide`, `NumpyroBase`.
It has no contents page of its own yet, so this part keeps the number 24 it had here and carries no level or role.

(tutorials-gauss-pyrox-24)=
### Part 24 · Flows in NumPyro (pyrox-flows)

A Gaussianization flow becomes a NumPyro distribution, and through it a likelihood, a prior or an SVI guide.

**Key equations**
- Flow as a distribution: `numpyro.sample("x", flow_to_numpyro(flow))`, with density $\log p_X(\vect{x}) = \log p_Z(T(\vect{x})) + \log |\det \mat{J}_T(\vect{x})|$
- Flow prior: a hierarchical model whose latent $\theta$ has a flow density in place of a fixed family
- Flow guide: $q_\phi(\theta) = p_Z(T_\phi^{-1}(\theta)) |\det \mat{J}_{T_\phi^{-1}}(\theta)|$ trained on the ELBO $\mathbb{E}_{q_\phi}[\log p(\vect{y}, \theta) - \log q_\phi(\theta)]$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | A Gaussianization flow as a NumPyro distribution, likelihood and prior | 19.1, 19.2 | new, on `flow_to_numpyro` and `NumpyroBase` | flow as a NumPyro distribution, likelihood, prior or guide, flow priors in hierarchical models |
| 01 | Flow guides for SVI, and the three bridges together with pyrox | 19.3, 19.4 | new, on `FlowGuide` | flow guides, beyond mean-field, likelihood, prior and guide bridges together |

**Links out**
- [gauss_flows chapter 5](#tutorials-gauss-gauss_flows-5) Training, and the coupling pattern: the flow that is being wrapped.
- [gauss_flows chapter 7](#tutorials-gauss-gauss_flows-7) Three ways to condition a flow: the conditional flows that the bridges take as priors.
- pyrox GP 10.3 Guide families: the other SVI guides that `FlowGuide` is compared with.
- pyrox GP 13.1 Three ways to write the moment form, and pyrox GP 13.5 Hierarchical and multi-task GPs: the model patterns that the flow priors plug into.

(tutorials-gauss-others)=
## Taught in the lists of other subjects

These belong to this subject too, and each one is taught in the list of the library that owns it.

| Topic | Chapters |
| --- | --- |
| Kernel statistics, additions | [kernellib 10 · Average](#tutorials-gp-kernellib-10) |
| Probabilistic skill scores | [diagnostix 9 · Calibration](#tutorials-eval-diagnostix-9) |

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
