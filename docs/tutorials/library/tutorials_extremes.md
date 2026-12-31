---
title: "Extremes and events: the tutorial map"
subtitle: "GeoStack · library tutorials · 22 December 2026"
short_title: "Extremes and events"
description: "How big a rare event can get and how often it happens: pyrox-xtreme's own list of 105 notebooks in 24 chapters, each with its level, its role and what you call in it."
label: "tutorials-xtreme"
date: "2026-12-22"
keywords: ["tutorials", "extreme values", "GEV", "return levels", "point processes", "Hawkes", "Cox", "pyrox-xtreme"]
---

+++ {"part": "abstract"}

People ask two kinds of question about rare things: how big can it get, and how often does it happen.
The first is answered with the limit laws of extreme values, the second with point processes, and both get better when the parameters move with covariates, in time or over a map.
This page lists pyrox-xtreme's 105 notebooks on both, from the hottest day at one station to events in space and time.

+++

The list was copied from the library's own contents page on 22 December 2026, so its chapters, numbers and tags are the ones you find there.
[Levels, roles and what you call](#library-tutorials-tags) says what the tags mean.

Ownership notes.

- pyrox-xtreme owns the extreme-value distributions, the extraction of maxima and exceedances from xarray, the return levels, and the temporal, spatial and space-time point processes.
- The Gaussian processes, state-space models and networks that move the parameters come from the other pyrox packages, and a notebook here uses them without teaching them.

(tutorials-xtreme-pyrox-xtreme)=
## pyrox-xtreme: Extremes and events (105 notebooks)

These are pyrox-xtreme's own chapters and notebooks, with pyrox-xtreme's numbers, so 1.1 is the same notebook here and there.
[pyrox-xtreme's page](https://jejjohnson.github.io/pyrox/extremes-and-events/) is the source: it also gives each chapter's objectives and equations.
★ marks its core path.

:::{dropdown} The contents as a tree
```text
L1    sentence                Extremes and events (105)   ★ core path (32)

                              I · The whole path (2)
L1    sentence                └── 1 One extreme, start to finish
L1  ✓ sentence     model          ├── ★ 1.1 Seville's hottest day: maxima, GEV, return level  [Seville]
L2  ✓ noun                        └── ★ 1.2 Why the mean and the normal fail in the tail  [Valencia]

                              II · Getting the extremes out (7)
L2    verb                    ├── 2 Block maxima
L3  ✓ verb         primitive  │   ├── ★ 2.1 Annual, seasonal and r-largest maxima  [Seville]
L3  ✓ verb         primitive  │   ├──   2.2 Maxima in space: spatial and sliding blocks  [Iberia]
L3  ✓ verb         primitive  │   └──   2.3 Minima: cold nights and low river flows  [Ebro]
L2    verb                    └── 3 Thresholds and clusters
L3  ✓ verb         primitive      ├── ★ 3.1 Thresholds: constant, quantile, seasonal, rolling  [Valencia]
L3  ✓ verb         primitive      ├── ★ 3.2 Declustering by runs and by separation  [Valencia]
L3  ✓ verb         primitive      ├──   3.3 The extremal index: how much extremes clump  [Valencia]
L3  ✓ adverb       primitive      └──   3.4 Quantile-regression thresholds  [Iberia]

                              III · The limit laws (13)
L2    noun                    ├── 4 Maxima and the GEV
L3  ✓ noun         model      │   ├── ★ 4.1 The GEV: location, scale, shape, three types  [Seville]
L3  ✓ noun         model      │   ├──   4.2 Gumbel: the light tail (ξ = 0)  [Seville]
L3  ✓ noun         model      │   ├──   4.3 Fréchet: heavy tails, missing moments (ξ > 0)  [Valencia]
L3  ✓ noun         model      │   ├──   4.4 Weibull: a tail with an end point (ξ < 0)  [Seville]
L3  ✓ verb         primitive  │   └── ★ 4.5 Return levels and periods, with error bars  [Seville]
L2    noun                    ├── 5 Exceedances and the GPD
L3  ✓ noun         model      │   ├── ★ 5.1 The GPD on peaks over a threshold  [Valencia]
L3  ✓ verb         model      │   ├── ★ 5.2 Picking the threshold: mean residual life  [Valencia]
L3  ✓ verb         primitive  │   ├──   5.3 Return levels from a rate and a tail  [Valencia]
L3  ✓ noun         primitive  │   └──   5.4 One model for both: the Poisson–GEV  [Valencia]
L2    verb                    └── 6 Fitting and checking
L3  ✓ adverb       primitive      ├── ★ 6.1 Maximum likelihood with JAX  [Seville]
L3  ✓ adverb       model          ├── ★ 6.2 A Bayesian GEV in NumPyro: priors on ξ  [Seville]
L3  ✓ verb         primitive      ├──   6.3 QQ, PP and return-level plots  [Seville]
L3  ✓ adverb       primitive      └──   6.4 L-moments for short records  [Seville]

                              IV · Covariates and trends (14)
L2    noun                    ├── 7 Covariates
L3  ✓ noun         model      │   ├── ★ 7.1 Global warming (GMST) as a covariate  [Iberia]
L3  ✓ noun         setup      │   ├── ★ 7.2 Circulation: the NAO and winter rain  [Iberia]
L3  ✓ noun         setup      │   ├──   7.3 ENSO and the AMO: far-away drivers  [Iberia]
L3  ✓ noun         setup      │   ├──   7.4 Seasons as harmonics in the parameters  [Valencia]
L3  ✓ verb                    │   ├──   7.5 Which covariates? LOO, WAIC and leakage  [Iberia]
L3  ✓ noun         primitive  │   └──   7.6 The sea next door: a local driver  [Valencia]
L2    noun                    ├── 8 Priors on the trend
L3  ✓ noun         model      │   ├── ★ 8.1 A linear trend in the location  [Seville]
L3  ✓ noun         model      │   ├──   8.2 P-splines  [Seville]
L3  ✓ noun         model      │   ├── ★ 8.3 A GP in time on the location  [Seville]
L3  ✓ noun         setup      │   ├──   8.4 Location, scale and shape all moving  [Iberia]
L3  ✓ verb         primitive  │   └──   8.5 Return levels that change year by year  [Iberia]
L2    verb                    └── 9 Attribution and records
L3  ✓ verb         primitive      ├── ★ 9.1 How much more likely? The probability ratio  [Iberia]
L3  ✓ verb         primitive      ├──   9.2 How much more intense? Return-level change  [Iberia]
L3  ✓ verb                        └──   9.3 Records: how often a record should fall  [Seville]

                              V · Dynamical extremes (7)
L2    noun                    ├── 10 State-space extremes
L3  ✓ noun         structure  │   ├── ★ 10.1 A random walk in the GEV location  [Seville]
L3  ✓ noun         model      │   ├──   10.2 A Markov GP with a GEV likelihood  [Seville]
L3  ✓ verb                    │   ├──   10.3 Filtering return levels as years arrive  [Seville]
L3  ✓ noun         model      │   └──   10.4 A regional signal plus local departures  [Iberia]
L2    noun                    └── 11 ODE-driven extremes
L3  ✓ noun         model          ├──   11.1 A trend from a neural ODE  [Iberia]
L3  ✓ noun         setup          ├──   11.2 An energy-balance ODE drives the location  [Iberia]
L3  ✓ noun         setup          └──   11.3 One latent ODE shared by many stations  [Iberia]

                              VI · Extremes in space (15)
L2    noun                    ├── 12 Many stations
L3  ✓ noun         model      │   ├── ★ 12.1 One station at a time, and the noise  [Iberia]
L3  ✓ noun         model      │   └── ★ 12.2 Pooling: a hierarchical GEV  [Iberia]
L2    noun                    ├── 13 Spatial GPs on the parameters
L3  ✓ noun         model      │   ├── ★ 13.1 A GP on the location  [Iberia]
L3  ✓ noun         model      │   ├──   13.2 GPs on location, scale and shape  [Iberia]
L3  ✓ noun                    │   ├──   13.3 Covariates in space: height, coast, land  [Alps]
L3  ✓ verb         primitive  │   ├──   13.4 Return-level maps with uncertainty  [Iberia]
L3  ✓ noun         model      │   ├──   13.5 Space and time: a spatial GP with a trend  [Iberia]
L3  ✓ noun         structure  │   ├──   13.6 Many stations: random features, sparse GPs  [Iberia]
L3  ✓ noun                    │   └──   13.7 Slope and facing: which side gets the rain  [Iberia]
L2    noun                    └── 14 Extremes that happen together
L3  ✓ noun                        ├──   14.1 Tail dependence: χ and χ̄  [Iberia]
L3  ✓ noun         primitive      ├──   14.2 A Gaussian copula, and where it fails  [Iberia]
L3  ✓ noun                        ├──   14.3 Max-stable processes  [Iberia]
L3  ✓ noun                        ├──   14.4 Compound events: hot and dry at once  [Iberia]
L3  ✓ noun         setup          ├──   14.5 A normalising flow for joint maxima  [Iberia]
L3  ✓ noun         structure      └──   14.6 Flows with heavy-tailed bases  [Valencia]

                              VII · Events in time (18)
L2    noun                    ├── 15 Poisson processes
L3  ✓ noun         model      │   ├── ★ 15.1 Homogeneous Poisson: counts and gaps  [Atlantic hurricanes]
L3  ✓ noun         model      │   ├── ★ 15.2 Inhomogeneous Poisson: a seasonal rate  [Valencia]
L3  ✓ noun         model      │   ├──   15.3 A rate with covariates: NAO and storms  [North Atlantic storms]
L3  ✓ verb         primitive  │   ├──   15.4 Sampling by inversion and by thinning  [Valencia]
L3  ✓ noun         model      │   └──   15.5 Renewal: gaps that are not exponential  [Old Faithful]
L2    noun                    ├── 16 Self-exciting events (Hawkes)
L3  ✓ noun         model      │   ├── ★ 16.1 Hawkes: events that trigger events  [Central Italy 2016]
L3  ✓ noun         model      │   ├──   16.2 Kernels: exponential, power law, general  [Central Italy 2016]
L3  ✓ adverb       primitive  │   ├──   16.3 A Bayesian Hawkes and its branching ratio  [Central Italy 2016]
L3  ✓ noun                    │   └──   16.4 A background that moves with covariates  [Valencia]
L2    noun                    ├── 17 Latent intensities
L3  ✓ noun         structure  │   ├── ★ 17.1 A GP intensity in time (a Cox process)  [Valencia]
L3  ✓ adverb       model      │   ├──   17.2 A Markov GP intensity: Kalman for counts  [Valencia]
L3  ✓ noun         model      │   ├──   17.3 Regimes: a Markov-modulated Poisson  [Valencia]
L3  ✓ noun         primitive  │   ├──   17.4 A latent ODE intensity  [Valencia]
L3  ✓ noun                    │   └──   17.5 An intensity read from the history  [Central Italy 2016]
L2    verb                    └── 18 Is the model right?
L3  ✓ verb         primitive      ├── ★ 18.1 Time rescaling: compensators, KS, QQ  [Central Italy 2016]
L3  ✓ verb         primitive      ├──   18.2 The next event and the count to come  [Atlantic hurricanes]
L3  ✓ verb                        ├──   18.3 Mean residual life of a varying rate  [Valencia]
L3  ✓ verb                        └──   18.4 Event-level skill: hits, misses, false alarms  [Valencia]

                              VIII · Marks, thinning and persistence (8)
L2    noun                    ├── 19 Marks
L3  ✓ noun         model      │   ├── ★ 19.1 Marked events: sizes that come with times  [Permian basin]
L3  ✓ noun         setup      │   ├──   19.2 Marks that change with time  [Permian basin]
L3  ✓ noun         setup      │   └──   19.3 A normalising flow for the marks  [Permian basin]
L2    noun                    └── 20 Seen and unseen: thinned sources
L3  ✓ noun         model          ├── ★ 20.1 Detection as thinning: small events vanish  [Permian basin]
L3  ✓ noun         model          ├── ★ 20.2 An on–off source: persistence as a CT-HMM  [Permian basin]
L3  ✓ noun         structure      ├──   20.3 Revisits: overpass schedules as retention  [Permian basin]
L3  ✓ verb         algorithm      ├──   20.4 Many sources: a panel filter  [Permian basin]
L3  ✓ verb                        └──   20.5 Persistence from the history of detections  [Permian basin]

                              IX · Events in space and space-time (10)
L2    noun                    ├── 21 Point patterns
L3  ✓ verb         primitive  │   ├── ★ 21.1 Randomness: Ripley's K, L and g  [Portugal fires]
L3  ✓ noun         model      │   ├──   21.2 An intensity driven by covariates  [Portugal fires]
L3  ✓ noun         algorithm  │   ├──   21.3 A spatial GP intensity (LGCP, pyrox-lgm)  [Portugal fires]
L3  ✓ noun         model      │   └──   21.4 Marked patterns: burned area  [Portugal fires]
L2    noun                    └── 22 Space-time events
L3  ✓ noun         model          ├── ★ 22.1 A rate that moves in space and time  [Portugal fires]
L3  ✓ noun         model          ├──   22.2 Marked space-time events  [Portugal fires]
L3  ✓ noun         model          ├── ★ 22.3 ETAS: space-time Hawkes for aftershocks  [Central Italy 2016]
L3  ✓ verb         primitive      ├──   22.4 Residuals in space and time  [Central Italy 2016]
L3  ✓ noun                        ├──   22.5 A latent ODE intensity in space and time  [Portugal fires]
L3  ✓ noun                        └──   22.6 A space-time GP intensity  [Portugal fires]

                              X · At scale (4)
L2    adverb                  └── 23 Extremes on cubes
L3  ✓ verb         primitive      ├── ★ 23.1 Maxima and thresholds on an ERA5 cube  [Iberia]
L3  ✓ adverb       primitive      ├──   23.2 A GEV at every cell with vmap  [Iberia]
L3  ✓ verb         primitive      ├──   23.3 Return-level maps from a reanalysis  [Iberia]
L3  ✓ noun                        └──   23.4 Station or cell? Representativeness  [Valencia]

                              XI · Put it to work (7)
L1    sentence                └── 24 Capstones
L1  ✓ sentence     primitive      ├──   24.1 Iberia, July 2022: how rare, how much likelier  [Iberia]
L1  ✓ sentence     model          ├──   24.2 Valencia, October 2024: the rain's return level  [Valencia]
L1  ✓ sentence                    ├──   24.3 Mediterranean marine heatwaves under warming  [Mediterranean]
L1  ✓ sentence     model          ├──   24.4 Winter storms and the NAO  [North Atlantic storms]
L1  ✓ sentence     model          ├──   24.5 An aftershock forecast with ETAS  [Central Italy 2016]
L1  ✓ sentence     model          ├──   24.6 A methane source: on, off, and seen or not  [Permian basin]
L1  ✓ sentence     model          └──   24.7 Portugal's fire season: ignitions in space  [Portugal fires]
```
:::

### Part I · The whole path

*How rare is the hottest day, and how do you know?*

(tutorials-xtreme-pyrox-xtreme-1)=
#### 1 · One extreme, start to finish

**Level 1 · sentence.** The whole method on one station: the maxima, the fit and the return level. [The chapter in pyrox-xtreme](https://jejjohnson.github.io/pyrox/extremes-and-events/#xev-ch1).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 1.1 ★ | Seville's hottest day: maxima, GEV, return level | sentence | `GeneralizedExtremeValueDistribution` (model) | Seville | annual maxima, a GEV fit, a 100-year return level | exists, [Seville's hottest day](https://jejjohnson.github.io/pyrox/xev-hottest-day/) |
| 1.2 ★ | Why the mean and the normal fail in the tail | noun | — | Valencia | tails, the normal distribution, extrapolation | exists, [the mean, the normal and the tail](https://jejjohnson.github.io/pyrox/xev-normal-tail/) |

### Part II · Getting the extremes out

*Which values count as extreme?*

(tutorials-xtreme-pyrox-xtreme-2)=
#### 2 · Block maxima

**Level 2 · verb.** Take the extremes out of a record, one per block. [The chapter in pyrox-xtreme](https://jejjohnson.github.io/pyrox/extremes-and-events/#xev-ch2).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 2.1 ★ | Annual, seasonal and r-largest maxima | verb | `temporal_block_maxima` (primitive) | Seville | blocks, seasons, r-largest, missing days | exists, [annual, seasonal and r-largest maxima](https://jejjohnson.github.io/pyrox/xev-block-maxima/) |
| 2.2 | Maxima in space: spatial and sliding blocks | verb | `spatial_block_maxima` (primitive) | Iberia | spatial blocks, sliding windows, dependence | exists, [maxima in space](https://jejjohnson.github.io/pyrox/xev-space-maxima/) |
| 2.3 | Minima: cold nights and low river flows | verb | `temporal_block_minima` (primitive) | Ebro | minima as maxima of the negative, low flows | exists, [minima](https://jejjohnson.github.io/pyrox/xev-minima/) |

(tutorials-xtreme-pyrox-xtreme-3)=
#### 3 · Thresholds and clusters

**Level 2 · verb.** Take the extremes out of a record, everything above a threshold. [The chapter in pyrox-xtreme](https://jejjohnson.github.io/pyrox/extremes-and-events/#xev-ch3).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 3.1 ★ | Thresholds: constant, quantile, seasonal, rolling | verb | `quantile_threshold` (primitive) | Valencia | thresholds, quantiles, seasonal and rolling windows | exists, [thresholds](https://jejjohnson.github.io/pyrox/xev-thresholds/) |
| 3.2 ★ | Declustering by runs and by separation | verb | `decluster_runs` (primitive) | Valencia | clusters, runs, separation, independent peaks | exists, [declustering](https://jejjohnson.github.io/pyrox/xev-declustering/) |
| 3.3 | The extremal index: how much extremes clump | verb | `estimate_extremal_index` (primitive) | Valencia | the extremal index, cluster sizes | exists, [the extremal index](https://jejjohnson.github.io/pyrox/xev-extremal-index/) |
| 3.4 | Quantile-regression thresholds | adverb | `quantile_regression_threshold` (primitive) | Iberia | quantile regression, covariate-dependent thresholds | exists, [quantile-regression thresholds](https://jejjohnson.github.io/pyrox/xev-quantile-regression/) |

### Part III · The limit laws

*What shape does the tail have?*

(tutorials-xtreme-pyrox-xtreme-4)=
#### 4 · Maxima and the GEV

**Level 2 · noun.** The law that maxima follow. [The chapter in pyrox-xtreme](https://jejjohnson.github.io/pyrox/extremes-and-events/#xev-ch4).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 4.1 ★ | The GEV: location, scale, shape, three types | noun | `GeneralizedExtremeValueDistribution` (model) | Seville | the GEV, location, scale, shape, the three types | exists, [three types](https://jejjohnson.github.io/pyrox/xev-three-types/) |
| 4.2 | Gumbel: the light tail (ξ = 0) | noun | `GumbelType1GEVD` (model) | Seville | the Gumbel distribution, exponential tails | exists, [Gumbel](https://jejjohnson.github.io/pyrox/xev-gumbel/) |
| 4.3 | Fréchet: heavy tails, missing moments (ξ > 0) | noun | `FrechetType2GEVD` (model) | Valencia | heavy tails, infinite moments, rain | exists, [Fréchet](https://jejjohnson.github.io/pyrox/xev-frechet/) |
| 4.4 | Weibull: a tail with an end point (ξ < 0) | noun | `WeibullType3GEVD` (model) | Seville | bounded tails, the upper end point | exists, [Weibull](https://jejjohnson.github.io/pyrox/xev-weibull/) |
| 4.5 ★ | Return levels and periods, with error bars | verb | `gev_return_level` (primitive) | Seville | return levels, return periods, the delta method, posteriors | exists, [return levels](https://jejjohnson.github.io/pyrox/xev-return-levels/) |

(tutorials-xtreme-pyrox-xtreme-5)=
#### 5 · Exceedances and the GPD

**Level 2 · noun.** The law that exceedances follow. [The chapter in pyrox-xtreme](https://jejjohnson.github.io/pyrox/extremes-and-events/#xev-ch5).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 5.1 ★ | The GPD on peaks over a threshold | noun | `GeneralizedParetoDistribution` (model) | Valencia | exceedances, the GPD, its shape and scale | exists, [the GPD](https://jejjohnson.github.io/pyrox/xev-gpd/) |
| 5.2 ★ | Picking the threshold: mean residual life | verb | `GeneralizedParetoDistribution` (model) | Valencia | mean residual life, parameter stability, the bias–variance trade | exists, [picking the threshold](https://jejjohnson.github.io/pyrox/xev-picking-threshold/) |
| 5.3 | Return levels from a rate and a tail | verb | `gpd_return_level` (primitive) | Valencia | exceedance rates, tails, N-year levels | exists, [a rate and a tail](https://jejjohnson.github.io/pyrox/xev-rate-and-tail/) |
| 5.4 | One model for both: the Poisson–GEV | noun | `gev_point_process_log_prob` (primitive) | Valencia | the point-process view of extremes, one likelihood | exists, [the Poisson–GEV](https://jejjohnson.github.io/pyrox/xev-poisson-gev/) |

(tutorials-xtreme-pyrox-xtreme-6)=
#### 6 · Fitting and checking

**Level 2 · verb.** Fit the law to a record, and check the fit. [The chapter in pyrox-xtreme](https://jejjohnson.github.io/pyrox/extremes-and-events/#xev-ch6).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 6.1 ★ | Maximum likelihood with JAX | adverb | `gev_log_prob` (primitive) | Seville | likelihoods, gradients, the Hessian, standard errors | exists, [maximum likelihood](https://jejjohnson.github.io/pyrox/xev-likelihood/) |
| 6.2 ★ | A Bayesian GEV in NumPyro: priors on ξ | adverb | `GeneralizedExtremeValueDistribution` (model) | Seville | priors on the shape, MCMC, posterior return levels | exists, [priors on the shape](https://jejjohnson.github.io/pyrox/xev-shape-prior/) |
| 6.3 | QQ, PP and return-level plots | verb | `gev_icdf` (primitive) | Seville | diagnostic plots, what a bad fit looks like | exists, [diagnostic plots](https://jejjohnson.github.io/pyrox/xev-diagnostic-plots/) |
| 6.4 | L-moments for short records | adverb | `gev_fit_l_moments` (primitive) | Seville | L-moments, probability-weighted moments, short records | exists, [L-moments](https://jejjohnson.github.io/pyrox/xev-l-moments/) |

### Part IV · Covariates and trends

*How do the odds change with the climate?*

(tutorials-xtreme-pyrox-xtreme-7)=
#### 7 · Covariates

**Level 2 · noun.** The covariates that move the parameters. [The chapter in pyrox-xtreme](https://jejjohnson.github.io/pyrox/extremes-and-events/#xev-ch7).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 7.1 ★ | Global warming (GMST) as a covariate | noun | `GeneralizedExtremeValueDistribution` (model) | Iberia | GMST, a linear link, scaling with warming | exists, [the globe in the location](https://jejjohnson.github.io/pyrox/xev-warming/) |
| 7.2 ★ | Circulation: the NAO and winter rain | noun | `design_matrix` (setup) | Iberia | the NAO, winter rain, a covariate in the location | exists, [a design matrix](https://jejjohnson.github.io/pyrox/xev-nao-rain/) |
| 7.3 | ENSO and the AMO: far-away drivers | noun | `design_matrix` (setup) | Iberia | teleconnections, lags, ENSO, the AMO | exists, [far-away drivers](https://jejjohnson.github.io/pyrox/xev-far-drivers/) |
| 7.4 | Seasons as harmonics in the parameters | noun | `design_matrix` (setup) | Valencia | harmonics, seasonal parameters, monthly maxima | exists, [seasons as waves](https://jejjohnson.github.io/pyrox/xev-harmonics/) |
| 7.5 | Which covariates? LOO, WAIC and leakage | verb | — | Iberia | model comparison, LOO, WAIC, fishing for covariates | exists, [LOO, WAIC and two leaks](https://jejjohnson.github.io/pyrox/xev-which-covariates/) |
| 7.6 | The sea next door: a local driver | noun | `gev_log_prob` (primitive) | Valencia | sea surface temperature, what one gauge can see, borrowing an effect, one storm counted twice | exists, [the sea next door](https://jejjohnson.github.io/pyrox/xev-local-sea/) |

(tutorials-xtreme-pyrox-xtreme-8)=
#### 8 · Priors on the trend

**Level 2 · noun.** The trend in the parameters, and the prior you put on it. [The chapter in pyrox-xtreme](https://jejjohnson.github.io/pyrox/extremes-and-events/#xev-ch8).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 8.1 ★ | A linear trend in the location | noun | `GeneralizedExtremeValueDistribution` (model) | Seville | a linear trend, its prior, its posterior | exists, [a linear trend](https://jejjohnson.github.io/pyrox/xev-linear-trend/) |
| 8.2 | P-splines | noun | `GeneralizedExtremeValueDistribution` (model) | Seville | B-splines, difference penalties, smooth trends | exists, [P-splines](https://jejjohnson.github.io/pyrox/xev-splines/) |
| 8.3 ★ | A GP in time on the location | noun | `GPPrior` (model) | Seville | a GP prior on the trend, lengthscales, extrapolation | exists, [a GP trend](https://jejjohnson.github.io/pyrox/xev-gp-trend/) |
| 8.4 | Location, scale and shape all moving | noun | `assemble_nonstationary_gev_fields` (setup) | Iberia | non-stationary parameters, link functions | exists, [all three moving](https://jejjohnson.github.io/pyrox/xev-all-moving/) |
| 8.5 | Return levels that change year by year | verb | `nonstationary_return_level` (primitive) | Iberia | effective return levels, design life levels | exists, [moving return levels](https://jejjohnson.github.io/pyrox/xev-moving-levels/) |

(tutorials-xtreme-pyrox-xtreme-9)=
#### 9 · Attribution and records

**Level 2 · verb.** Compare two climates, and count records. [The chapter in pyrox-xtreme](https://jejjohnson.github.io/pyrox/extremes-and-events/#xev-ch9).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 9.1 ★ | How much more likely? The probability ratio | verb | `nonstationary_return_period` (primitive) | Iberia | probability ratio, the fraction of attributable risk, counterfactual climates | exists, [the probability ratio](https://jejjohnson.github.io/pyrox/xev-probability-ratio/) |
| 9.2 | How much more intense? Return-level change | verb | `nonstationary_return_level` (primitive) | Iberia | changes in return levels, intensity | exists, [the change in intensity](https://jejjohnson.github.io/pyrox/xev-intensity/) |
| 9.3 | Records: how often a record should fall | verb | — | Seville | record counts, records under a trend | exists, [records](https://jejjohnson.github.io/pyrox/xev-records/) |

### Part V · Dynamical extremes

*What if the extremes follow a state that evolves?*

(tutorials-xtreme-pyrox-xtreme-10)=
#### 10 · State-space extremes

**Level 2 · noun.** The trend as a hidden state that moves in time. [The chapter in pyrox-xtreme](https://jejjohnson.github.io/pyrox/extremes-and-events/#xev-ch10).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 10.1 ★ | A random walk in the GEV location | noun | `RW1` (structure) | Seville | random walks, state-space priors, smoothing | exists, [a random walk in the location](https://jejjohnson.github.io/pyrox/xev-random-walk/) |
| 10.2 | A Markov GP with a GEV likelihood | noun | `MarkovGPPrior` (model) | Seville | SDE kernels, Kalman smoothing, non-Gaussian sites | exists, [every month, with two states](https://jejjohnson.github.io/pyrox/xev-markov-gp/) |
| 10.3 | Filtering return levels as years arrive | verb | — | Seville | filtering, forecasts, updating return levels | exists, [a bank of filters](https://jejjohnson.github.io/pyrox/xev-filtering/) |
| 10.4 | A regional signal plus local departures | noun | `SharedPlusSiteMarkovGPPrior` (model) | Iberia | a shared process, site departures | exists, [36 stations with one climate](https://jejjohnson.github.io/pyrox/xev-region/) |

(tutorials-xtreme-pyrox-xtreme-11)=
#### 11 · ODE-driven extremes

**Level 2 · noun.** The trend as the solution of an equation. [The chapter in pyrox-xtreme](https://jejjohnson.github.io/pyrox/extremes-and-events/#xev-ch11).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 11.1 | A trend from a neural ODE | noun | `GeneralizedExtremeValueDistribution` (model) | Iberia | neural ODEs, smooth trends | exists, [a neural ODE](https://jejjohnson.github.io/pyrox/xev-neural-ode/) |
| 11.2 | An energy-balance ODE drives the location | noun | `assemble_nonstationary_gev_fields` (setup) | Iberia | energy balance, forcing, response time | exists, [an energy balance](https://jejjohnson.github.io/pyrox/xev-energy-balance/) |
| 11.3 | One latent ODE shared by many stations | noun | `assemble_nonstationary_gev_fields` (setup) | Iberia | a shared latent ODE, station loadings | exists, [one ODE for many stations](https://jejjohnson.github.io/pyrox/xev-shared-ode/) |

### Part VI · Extremes in space

*How do extremes vary from place to place, and do they happen together?*

(tutorials-xtreme-pyrox-xtreme-12)=
#### 12 · Many stations

**Level 2 · noun.** The parameters of many stations, and what they share. [The chapter in pyrox-xtreme](https://jejjohnson.github.io/pyrox/extremes-and-events/#xev-ch12).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 12.1 ★ | One station at a time, and the noise | noun | `GeneralizedExtremeValueDistribution` (model) | Iberia | independent fits, noisy shapes | exists, [one by one](https://jejjohnson.github.io/pyrox/xev-one-by-one/) |
| 12.2 ★ | Pooling: a hierarchical GEV | noun | `GeneralizedExtremeValueDistribution` (model) | Iberia | partial pooling, shared shape, Laplace | exists, [110 stations in a group](https://jejjohnson.github.io/pyrox/xev-pooling/) |

(tutorials-xtreme-pyrox-xtreme-13)=
#### 13 · Spatial GPs on the parameters

**Level 2 · noun.** The parameters as fields in space. [The chapter in pyrox-xtreme](https://jejjohnson.github.io/pyrox/extremes-and-events/#xev-ch13).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 13.1 ★ | A GP on the location | noun | `GPPrior` (model) | Iberia | a GP over stations, kriging, lengthscales | exists, [a map between 110 stations](https://jejjohnson.github.io/pyrox/xev-gp-location/) |
| 13.2 | GPs on location, scale and shape | noun | `GPPrior` (model) | Iberia | three latent fields, identifiability | exists, [which numbers earn a map](https://jejjohnson.github.io/pyrox/xev-three-fields/) |
| 13.3 | Covariates in space: height, coast, land | noun | — | Alps | elevation, distance to coast, a mean function | exists, [the Alps, with their height](https://jejjohnson.github.io/pyrox/xev-space-covariates/) |
| 13.4 | Return-level maps with uncertainty | verb | `gev_return_level` (primitive) | Iberia | return-level maps, posterior bands | exists, [return-level maps with their ranges](https://jejjohnson.github.io/pyrox/xev-level-maps/) |
| 13.5 | Space and time: a spatial GP with a trend | noun | `GPPrior` (model) | Iberia | space-time fields, a trend in each place | exists, [a trend at each place](https://jejjohnson.github.io/pyrox/xev-space-time/) |
| 13.6 | Many stations: random features, sparse GPs | noun | `RBFFourierFeatures` (structure) | Iberia | random Fourier features, inducing points | exists, [706 gauges, short records too](https://jejjohnson.github.io/pyrox/xev-many-places/) |
| 13.7 | Slope and facing: which side gets the rain | noun | — | Iberia | slope and aspect, a coefficient that is a field, the lift of the wind | exists, [the wet side and the dry side of a mountain](https://jejjohnson.github.io/pyrox/xev-hillsides/) |

(tutorials-xtreme-pyrox-xtreme-14)=
#### 14 · Extremes that happen together

**Level 2 · noun.** The dependence between extremes, apart from each one's own law. [The chapter in pyrox-xtreme](https://jejjohnson.github.io/pyrox/extremes-and-events/#xev-ch14).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 14.1 | Tail dependence: χ and χ̄ | noun | `tail_dependence` (primitive) | Iberia | joint exceedances, asymptotic dependence | exists, [hot days and wet days](https://jejjohnson.github.io/pyrox/xev-tail-dependence/) |
| 14.2 | A Gaussian copula, and where it fails | noun | `two_range_correlation` (primitive) | Iberia | Gaussian copulas, asymptotic independence | exists, [67 stations at once](https://jejjohnson.github.io/pyrox/xev-gaussian-copula/) |
| 14.3 | Max-stable processes | noun | `max_stable_pairwise_log_prob` (primitive) | Iberia | max-stable processes, spatial extremes together | exists, [the highest storm wins](https://jejjohnson.github.io/pyrox/xev-max-stable/) |
| 14.4 | Compound events: hot and dry at once | noun | — | Iberia | bivariate extremes, joint return periods | exists, [Madrid, 2022](https://jejjohnson.github.io/pyrox/xev-hot-and-dry/) |
| 14.5 | A normalising flow for joint maxima | noun | `flow_to_numpyro` (setup) | Iberia | normalising flows, joint distributions of maxima | exists, [a flow against a formula](https://jejjohnson.github.io/pyrox/xev-joint-flow/) |
| 14.6 | Flows with heavy-tailed bases | noun | `NumpyroBase` (structure) | Valencia | heavy-tailed bases, tail behaviour of flows | exists, [four bases, one record](https://jejjohnson.github.io/pyrox/xev-heavy-base/) |

### Part VII · Events in time

*How often does it happen, and does one event make the next more likely?*

(tutorials-xtreme-pyrox-xtreme-15)=
#### 15 · Poisson processes

**Level 2 · noun.** The rate of events that don't remember. [The chapter in pyrox-xtreme](https://jejjohnson.github.io/pyrox/extremes-and-events/#xev-ch15).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 15.1 ★ | Homogeneous Poisson: counts and gaps | noun | `HomogeneousPoissonProcess` (model) | Atlantic hurricanes | counts, gaps, the exponential, return periods | exists, [counts and gaps](https://jejjohnson.github.io/pyrox/xev-homogeneous-poisson/) |
| 15.2 ★ | Inhomogeneous Poisson: a seasonal rate | noun | `InhomogeneousPoissonProcess` (model) | Valencia | a seasonal rate, the cumulative intensity | exists, [a seasonal rate](https://jejjohnson.github.io/pyrox/xev-seasonal-poisson/) |
| 15.3 | A rate with covariates: NAO and storms | noun | `InhomogeneousPoissonProcess` (model) | North Atlantic storms | a log-linear rate, the NAO | exists, [a rate with covariates](https://jejjohnson.github.io/pyrox/xev-covariate-poisson/) |
| 15.4 | Sampling by inversion and by thinning | verb | `ipp_sample_thinning` (primitive) | Valencia | inversion, thinning, simulation | exists, [inversion and thinning](https://jejjohnson.github.io/pyrox/xev-poisson-sampling/) |
| 15.5 | Renewal: gaps that are not exponential | noun | `RenewalProcess` (model) | Old Faithful | renewal processes, gamma and Weibull gaps | exists, [gaps with their own law](https://jejjohnson.github.io/pyrox/xev-renewal/) |

(tutorials-xtreme-pyrox-xtreme-16)=
#### 16 · Self-exciting events (Hawkes)

**Level 2 · noun.** The rate of events that trigger more events. [The chapter in pyrox-xtreme](https://jejjohnson.github.io/pyrox/extremes-and-events/#xev-ch16).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 16.1 ★ | Hawkes: events that trigger events | noun | `ExponentialHawkes` (model) | Central Italy 2016 | self-excitation, the exponential kernel, clusters | exists, [Hawkes](https://jejjohnson.github.io/pyrox/xev-hawkes/) |
| 16.2 | Kernels: exponential, power law, general | noun | `GeneralHawkesProcess` (model) | Central Italy 2016 | kernels, Omori's law, general Hawkes | exists, [kernels](https://jejjohnson.github.io/pyrox/xev-kernels/) |
| 16.3 | A Bayesian Hawkes and its branching ratio | adverb | `exp_hawkes_log_prob` (primitive) | Central Italy 2016 | priors, the branching ratio, stability | exists, [branching ratio](https://jejjohnson.github.io/pyrox/xev-branching/) |
| 16.4 | A background that moves with covariates | noun | — | Valencia | a covariate-driven background, triggering | exists, [moving background](https://jejjohnson.github.io/pyrox/xev-drivers/) |

(tutorials-xtreme-pyrox-xtreme-17)=
#### 17 · Latent intensities

**Level 2 · noun.** A rate that is itself random. [The chapter in pyrox-xtreme](https://jejjohnson.github.io/pyrox/extremes-and-events/#xev-ch17).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 17.1 ★ | A GP intensity in time (a Cox process) | noun | `PoissonLikelihood` (structure) | Valencia | log-Gaussian Cox processes, overdispersion | exists, [Cox process](https://jejjohnson.github.io/pyrox/xev-cox-process/) |
| 17.2 | A Markov GP intensity: Kalman for counts | adverb | `ConditionedNonGaussMarkovGP` (model) | Valencia | a Markov GP log-rate, non-Gaussian smoothing | exists, [Markov GP intensity](https://jejjohnson.github.io/pyrox/xev-markov-intensity/) |
| 17.3 | Regimes: a Markov-modulated Poisson | noun | `MarkovModulatedPoisson` (model) | Valencia | hidden regimes, the forward filter | exists, [regimes](https://jejjohnson.github.io/pyrox/xev-regimes/) |
| 17.4 | A latent ODE intensity | noun | `ipp_log_prob` (primitive) | Valencia | latent ODEs, intensities | exists, [latent ODE intensity](https://jejjohnson.github.io/pyrox/xev-latent-ode/) |
| 17.5 | An intensity read from the history | noun | `HistoryIntensityProcess` | Central Italy 2016 | history encoders, neural intensities | exists, [read from the history](https://jejjohnson.github.io/pyrox/xev-history/) |

(tutorials-xtreme-pyrox-xtreme-18)=
#### 18 · Is the model right?

**Level 2 · verb.** Check a fitted rate, and predict with it. [The chapter in pyrox-xtreme](https://jejjohnson.github.io/pyrox/extremes-and-events/#xev-ch18).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 18.1 ★ | Time rescaling: compensators, KS, QQ | verb | `ks_statistic_exp1` (primitive) | Central Italy 2016 | the compensator, time rescaling, KS and QQ plots | exists, [a clock for a rate](https://jejjohnson.github.io/pyrox/xev-rescaling/) |
| 18.2 | The next event and the count to come | verb | `hpp_predict_count` (primitive) | Atlantic hurricanes | predictive counts, the next event | exists, [the hurricanes still to come](https://jejjohnson.github.io/pyrox/xev-next-event/) |
| 18.3 | Mean residual life of a varying rate | verb | `ipp_mean_residual_life` (primitive) | Valencia | waiting time to the next event under a varying rate | exists, [how long until the next storm](https://jejjohnson.github.io/pyrox/xev-waiting/) |
| 18.4 | Event-level skill: hits, misses, false alarms | verb | `contingency_table` (diagnostix) | Valencia | contingency tables, event matching | exists, [hits, misses and false alarms](https://jejjohnson.github.io/pyrox/xev-event-skill/) |

### Part VIII · Marks, thinning and persistence

*How big was each event, and which ones did we see?*

(tutorials-xtreme-pyrox-xtreme-19)=
#### 19 · Marks

**Level 2 · noun.** The sizes that come with the events. [The chapter in pyrox-xtreme](https://jejjohnson.github.io/pyrox/extremes-and-events/#xev-ch19).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 19.1 ★ | Marked events: sizes that come with times | noun | `MarkedTemporalPointProcess` (model) | Permian basin | marks, emission rates, the joint likelihood | exists, [events with a size](https://jejjohnson.github.io/pyrox/xev-marks/) |
| 19.2 | Marks that change with time | noun | `time_varying_marks` (setup) | Permian basin | time-varying mark distributions, sizes that hide | exists, [when the sizes move](https://jejjohnson.github.io/pyrox/xev-moving-marks/) |
| 19.3 | A normalising flow for the marks | noun | `flow_to_numpyro` (setup) | Permian basin | flows as mark distributions | exists, [a flow for the sizes](https://jejjohnson.github.io/pyrox/xev-flow-marks/) |

(tutorials-xtreme-pyrox-xtreme-20)=
#### 20 · Seen and unseen: thinned sources

**Level 2 · noun.** The events you see, as part of the ones that happened. [The chapter in pyrox-xtreme](https://jejjohnson.github.io/pyrox/extremes-and-events/#xev-ch20).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 20.1 ★ | Detection as thinning: small events vanish | noun | `ThinningProcess` (model) | Permian basin | detection probability, mark-dependent thinning | exists, [small leaks go unseen](https://jejjohnson.github.io/pyrox/xev-detection/) |
| 20.2 ★ | An on–off source: persistence as a CT-HMM | noun | `OnOffRateSource` (model) | Permian basin | on–off sources, held rates, switching rates | exists, [a source that switches on and off](https://jejjohnson.github.io/pyrox/xev-on-off/) |
| 20.3 | Revisits: overpass schedules as retention | noun | `ScheduleRetention` (structure) | Permian basin | overpass schedules, clouds, retention | exists, [what the overpasses let through](https://jejjohnson.github.io/pyrox/xev-overpasses/) |
| 20.4 | Many sources: a panel filter | verb | `panel_forward_filter` (algorithm) | Permian basin | many sources, the panel forward filter | exists, [many sources at once](https://jejjohnson.github.io/pyrox/xev-panel-filter/) |
| 20.5 | Persistence from the history of detections | verb | — | Permian basin | filtering a source's state from its detections | exists, [is it on now?](https://jejjohnson.github.io/pyrox/xev-is-it-on/) |

### Part IX · Events in space and space-time

*Where do events happen, and do they spread?*

(tutorials-xtreme-pyrox-xtreme-21)=
#### 21 · Point patterns

**Level 2 · noun.** The rate of events over a map. [The chapter in pyrox-xtreme](https://jejjohnson.github.io/pyrox/extremes-and-events/#xev-ch21).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 21.1 ★ | Randomness: Ripley's K, L and g | verb | `ripleys_k` (primitive) | Portugal fires | complete spatial randomness, K, L, pair correlation | exists, [neighbours in the summer of 2015](https://jejjohnson.github.io/pyrox/xev-randomness/) |
| 21.2 | An intensity driven by covariates | noun | `InhomogeneousSpatialPP` (model) | Portugal fires | log-linear spatial intensity, covariates | exists, [people, trees, terrain and crops](https://jejjohnson.github.io/pyrox/xev-covariates/) |
| 21.3 | A spatial GP intensity (LGCP, pyrox-lgm) | noun | `inla` (algorithm) | Portugal fires | log-Gaussian Cox processes, INLA | exists, [what the land leaves out](https://jejjohnson.github.io/pyrox/xev-lgcp/) |
| 21.4 | Marked patterns: burned area | noun | `MarkedSpatialPP` (model) | Portugal fires | marked spatial patterns, burned area | exists, [count and size are two questions](https://jejjohnson.github.io/pyrox/xev-burned/) |

(tutorials-xtreme-pyrox-xtreme-22)=
#### 22 · Space-time events

**Level 2 · noun.** The rate of events over a map and in time. [The chapter in pyrox-xtreme](https://jejjohnson.github.io/pyrox/extremes-and-events/#xev-ch22).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 22.1 ★ | A rate that moves in space and time | noun | `InhomogeneousSpatioTemporalPP` (model) | Portugal fires | space-time intensity, separable and not | exists, [a map, a clock and the weather](https://jejjohnson.github.io/pyrox/xev-space-time-rate/) |
| 22.2 | Marked space-time events | noun | `MarkedSpatioTemporalPP` (model) | Portugal fires | marks in space and time | exists, [where, when, and how large](https://jejjohnson.github.io/pyrox/xev-space-time-marks/) |
| 22.3 ★ | ETAS: space-time Hawkes for aftershocks | noun | `SpatioTemporalHawkes` (model) | Central Italy 2016 | ETAS, Omori–Utsu, Gutenberg–Richter, productivity | exists, [when and where the next quakes come](https://jejjohnson.github.io/pyrox/xev-etas/) |
| 22.4 | Residuals in space and time | verb | `ipp_spatiotemporal_pearson_residuals` (primitive) | Central Italy 2016 | Pearson residuals, χ² goodness of fit | exists, [residuals in space and time](https://jejjohnson.github.io/pyrox/xev-space-residuals/) |
| 22.5 | A latent ODE intensity in space and time | noun | — | Portugal fires | latent ODEs in space and time | exists, [what the ground remembers](https://jejjohnson.github.io/pyrox/xev-space-time-ode/) |
| 22.6 | A space-time GP intensity | noun | — | Portugal fires | space-time Cox processes | exists, [a field that remembers](https://jejjohnson.github.io/pyrox/xev-space-time-gp/) |

### Part X · At scale

*What changes on a reanalysis grid?*

(tutorials-xtreme-pyrox-xtreme-23)=
#### 23 · Extremes on cubes

**Level 2 · adverb.** How the same steps are run on every cell of a cube. [The chapter in pyrox-xtreme](https://jejjohnson.github.io/pyrox/extremes-and-events/#xev-ch23).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 23.1 ★ | Maxima and thresholds on an ERA5 cube | verb | `temporal_block_maxima` (primitive) | Iberia | block maxima and thresholds on xarray | exists, [four choices on a cube](https://jejjohnson.github.io/pyrox/xev-cube-maxima/) |
| 23.2 | A GEV at every cell with vmap | adverb | `gev_log_prob` (primitive) | Iberia | vmap, per-cell fits, shared shape | exists, [995 cells at once](https://jejjohnson.github.io/pyrox/xev-every-cell/) |
| 23.3 | Return-level maps from a reanalysis | verb | `gev_return_level` (primitive) | Iberia | reanalysis maps, uncertainty | exists, [a map that is too sure](https://jejjohnson.github.io/pyrox/xev-reanalysis-maps/) |
| 23.4 | Station or cell? Representativeness | noun | — | Valencia | areal reduction, points against cells | exists, [València and its cell](https://jejjohnson.github.io/pyrox/xev-station-or-cell/) |

### Part XI · Put it to work

*Can you answer a real question from start to finish?*

(tutorials-xtreme-pyrox-xtreme-24)=
#### 24 · Capstones

**Level 1 · sentence.** The whole method on seven real events. [The chapter in pyrox-xtreme](https://jejjohnson.github.io/pyrox/extremes-and-events/#xev-ch24).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 24.1 | Iberia, July 2022: how rare, how much likelier | sentence | `nonstationary_return_period` (primitive) | Iberia | a non-stationary GEV, the probability ratio | exists, [fifty ways to define it](https://jejjohnson.github.io/pyrox/xev-july-2022/) |
| 24.2 | Valencia, October 2024: the rain's return level | sentence | `GeneralizedParetoDistribution` (model) | Valencia | GPD, seasonal thresholds, selection bias | exists, [the storm in or out](https://jejjohnson.github.io/pyrox/xev-valencia-rain/) |
| 24.3 | Mediterranean marine heatwaves under warming | sentence | — | Mediterranean | thresholds, spells, a covariate in the rate | exists, [heatwaves that grow together](https://jejjohnson.github.io/pyrox/xev-marine-heatwaves/) |
| 24.4 | Winter storms and the NAO | sentence | `MarkedTemporalPointProcess` (model) | North Atlantic storms | a covariate-driven Poisson rate, marks | exists, [more gales, not more lows](https://jejjohnson.github.io/pyrox/xev-winter-storms/) |
| 24.5 | An aftershock forecast with ETAS | sentence | `SpatioTemporalHawkes` (model) | Central Italy 2016 | ETAS, forecasts, time rescaling | exists, [the first hours after a shock](https://jejjohnson.github.io/pyrox/xev-aftershock-forecast/) |
| 24.6 | A methane source: on, off, and seen or not | sentence | `OnOffRateSource` (model) | Permian basin | on–off sources, thinning, revisits | exists, [ten looks at one source](https://jejjohnson.github.io/pyrox/xev-methane-source/) |
| 24.7 | Portugal's fire season: ignitions in space | sentence | `InhomogeneousSpatioTemporalPP` (model) | Portugal fires | space-time intensity, covariates, LGCP | exists, [a season forecast, and teams that are called](https://jejjohnson.github.io/pyrox/xev-fire-season/) |

(tutorials-xtreme-elsewhere)=
## Owned elsewhere

- **Extremes as a GP application**: [pyrox GP chapter 20](#tutorials-gp-pyrox-20) maps return levels in space and time in one sitting.
- **Heavy tails in a flow**: gauss_flows chapters [2](#tutorials-gauss-gauss_flows-2) and [22](#tutorials-gauss-gauss_flows-22), on [the Gaussianization page](#tutorials-gauss).
- **Leaks as events**: plumax applies point processes to methane sources, on [the methane page](#tutorials-methane).
