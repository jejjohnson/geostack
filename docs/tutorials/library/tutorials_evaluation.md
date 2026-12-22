---
title: "Scoring forecasts, maps and emulators: the tutorial map"
subtitle: "GeoStack · library tutorials · 22 December 2026"
short_title: "Scoring"
description: "Scoring a prediction so that each kind of failure shows: diagnostix's own list of 53 notebooks in 22 chapters, each with its level, its role and what you call in it."
label: "tutorials-eval"
date: "2026-12-22"
keywords: ["tutorials", "evaluation", "skill scores", "spectra", "calibration", "CRPS", "budgets", "benchmarks", "diagnostix"]
---

+++ {"part": "abstract"}

A model of the ocean can have a small error and still blur the eddies, put them in the wrong place or break geostrophic balance.
Scoring is about making those failures show, one lens at a time: point by point, scale by scale, as a probability, against the laws of physics, event by event and against the observations.
This page lists diagnostix's 53 notebooks, from a test set that is really unseen to a learned emulator judged over a long rollout.

+++

The list was copied from the library's own contents page on 22 December 2026, so its chapters, numbers and tags are the ones you find there.
[Levels, roles and what you call](#library-tutorials-tags) says what the tags mean.

Ownership notes.

- diagnostix owns the scores and the diagnostics as functions of arrays, and `xrops.metrics` wraps them for xarray.
- Running a benchmark, and storing its scores beside the model, is pipekit's: chapters [11](#tutorials-exp-pipekit-11) and [12](#tutorials-exp-pipekit-12) on [the experiments page](#tutorials-exp).

(tutorials-eval-diagnostix)=
## diagnostix: More than one number (53 notebooks)

These are diagnostix's own chapters and notebooks, with diagnostix's numbers, so 1.1 is the same notebook here and there.
[diagnostix's page](https://jejjohnson.github.io/diagnostix/tutorials/) is the source: it also gives each chapter's objectives and equations, and lists what has to be built first.
★ marks its core path, and ⚒ a notebook that needs code we don't have yet.

:::{dropdown} The contents as a tree
```text
L1    sentence                More than one number (53)        ★ = core path, ⚒ = needs new code

                              I · Before the first score                                   paper §3.1, §3.3, §8.2
L2    noun                      1  Test data that is really unseen
L3  ○ adjective                    1.1 ★ A random split leaks: neighbouring days land in train and test
L3  ○ verb                         1.2 ★ Blocked splits by year and by region                               ⚒
L3  ○ noun         primitive       1.3   Climatologies and normalisers fitted on training years only
L2    noun                      2  Baselines worth beating                                 paper §7 intro
L3  ○ noun         primitive       2.1 ★ Persistence, climatology and damped persistence
L3  ○ verb         primitive       2.2 ★ Skill scores against a baseline
L3  ○ noun                         2.3   A strong baseline: optimal interpolation

                              II · Point by point                                          paper §7.2
L2    verb                      3  Point-wise scores done right
L3  ○ verb         primitive       3.1 ★ RMSE, MAE, bias and correlation with area weights and a land mask
L3  ○ verb         primitive       3.2   Normalised scores, R² and what a variance ratio hides
L2    verb                      4  The double penalty
L3  ○ verb         primitive       4.1 ★ A displaced eddy scores worse than no eddy at all
L3  ○ verb         primitive       4.2   Scores that see structure: SSIM, gradient difference, phase shift

                              III · Scale by scale                                         paper §7.1, §7.2
L2    noun                      5  Spectra
L3  ○ noun         primitive       5.1 ★ Power spectra in 1-D and isotropic 2-D: windows and detrending
L3  ○ verb         primitive       5.2   Welch segments, confidence and the spectral slope
L3  ○ verb         primitive       5.3   Cross-spectra and coherence between forecast and truth
L2    noun                      6  Resolved scale
L3  ○ noun         primitive       6.1 ★ PSD score and the effective resolution of an SSH map
L3  ○ adverb                       6.2   Along-track PSD score against altimetry
L3  ○ noun         primitive       6.3   Wavelet PSD score: where in the map the resolution drops
L2    adverb                    7  Errors by region, band and lead time
L3  ○ adverb       primitive       7.1 ★ Scores by region: open ocean, shelf and boundary current
L3  ○ adverb       primitive       7.2   Band-limited RMSE: which scales carry the error
L3  ○ adverb       strategy        7.3 ★ Skill by lead time and the predictive horizon

                              IV · Probabilistic forecasts                                 paper §7.2, §4.2
L2    verb                      8  Proper scores
L3  ○ verb         primitive       8.1 ★ CRPS for ensembles and Gaussians, and why RMSE rewards the blurred mean
L3  ○ verb         primitive       8.2   The energy score for whole fields
L3  ○ verb         primitive       8.3   Threshold-weighted CRPS and Brier scores for the tails
L2    adjective                 9  Calibration
L3  ○ verb         primitive       9.1 ★ Rank histograms and rank uniformity
L3  ○ verb         primitive       9.2 ★ Spread against skill, and coverage
L3  ○ verb         primitive       9.3   Reliability diagrams and ROC curves for exceedances
L2    noun                      10 Seeds and ensembles
L3  ○ noun         primitive       10.1 ★ How far a score moves between training seeds
L3  ○ noun phrase  primitive       10.2   A deep ensemble scored as a forecast

                              V · Physics                                                  paper §7.3, §7.4
L2    adjective                 11 Gradients at a controlled resolution
L3  ○ noun         primitive       11.1 ★ Vorticity, divergence and strain of a predicted field
L3  ○ adjective    primitive       11.2 ★ Geostrophic imbalance and the QG balance residual
L3  ○ verb         primitive       11.3   Filter first: the same checks after coarse-graining
L2    adjective                 12 Density and stratification
L3  ○ adjective    primitive       12.1 ★ Density inversions with TEOS-10
L3  ○ noun         primitive       12.2   Buoyancy frequency and mixed-layer depth as checks
L2    adjective                 13 Budgets and drift
L3  ○ adjective    primitive       13.1 ★ Control-volume budgets of heat and volume, with boundary fluxes
L3  ○ adjective    primitive       13.2   Drift of energy and potential vorticity over a long rollout
L2    adverb                    14 Lagrangian checks
L3  ○ adverb       primitive       14.1 ★ Virtual drifters in predicted currents: separation and trajectory skill
L3  ○ noun         primitive       14.2   Absolute and pair dispersion
L3  ○ noun         primitive       14.3   FTLE ridges and connectivity between regions

                              VI · Events                                                  paper §7.5
L2    noun                      15 Defining an event
L3  ○ noun                         15.1 ★ Marine heatwaves: a percentile climatology and a minimum duration ⚒
L3  ○ noun         primitive       15.2   Eddies: Okubo–Weiss cores labelled as objects
L2    verb                      16 Detection scores
L3  ○ verb         setup           16.1 ★ The contingency table: POD, FAR, CSI, ETS and frequency bias
L3  ○ verb         primitive       16.2   Why accuracy lies for rare events, and the scores that don't
L2    verb                      17 Object properties
L3  ○ verb         primitive       17.1 ★ Matching objects by intersection over union
L3  ○ verb                         17.2   Centroid, intensity, duration and onset errors                    ⚒

                              VII · Is the difference real?                                paper §4.2, §8.3
L2    verb                      18 Significance
L3  ○ noun         primitive       18.1 ★ Effective sample size under autocorrelation
L3  ○ verb         primitive       18.2 ★ Diebold–Mariano and sign tests between two models
L3  ○ verb         primitive       18.3   Many regions, many tests: adjusting p-values
L2    adverb                    19 Scoring against observations                            paper §8.4
L3  ○ adverb       primitive       19.1 ★ The observation operator: a gridded forecast at along-track and Argo points
L3  ○ adverb       primitive       19.2   Triple collocation: the error of each source without a truth

                              VIII · Benchmarks                                            paper §8
L2    noun phrase               20 A benchmark is a protocol
L3  ○ noun phrase  model           20.1 ★ Task, references and scorers on pipekit-evaluate's ladder
L3  ○ noun         structure       20.2   Reports with provenance: content hash, diff and rank
L3  ○ verb                         20.3   Metric hacking: optimise one score and watch the others

                              IX · Capstones
L1    sentence                  21 Score an SSH map, OceanBench-style
L1  ○ sentence     primitive       21.1 ★ OI against a neural field: point-wise, spectral and physical
L1    sentence                  22 Score an emulator
L1  ○ sentence     primitive       22.1 ★ A QG emulator over a long rollout: horizon, spectra, budgets and eddies
```
:::

### Part I · Before the first score

*Is the test data really unseen, and what must a new method beat?*

(tutorials-eval-diagnostix-1)=
#### 1 · Test data that is really unseen

**Level 2 · noun.** The test data, kept out of reach. [The chapter in diagnostix](https://jejjohnson.github.io/diagnostix/tutorials/#ev-ch1).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 1.1 ★ | A random split leaks | adjective | — | sea surface temperature forecasts | autocorrelation, leakage between neighbouring days | new |
| 1.2 ★ | Split by year and by region | verb | — | sea surface temperature forecasts | blocked splits, a gap as long as the memory | new ⚒ |
| 1.3 | Statistics from the training years only | noun | `climatology` (primitive) | sea surface temperature forecasts | climatology, anomalies, normalisers fitted on $\mathcal{T}_{\text{train}}$ | new |

(tutorials-eval-diagnostix-2)=
#### 2 · Baselines worth beating

**Level 2 · noun.** The baseline, which should be hard to beat. [The chapter in diagnostix](https://jejjohnson.github.io/diagnostix/tutorials/#ev-ch2).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 2.1 ★ | Forecasts that need no training | noun | `climatology` (primitive) | sea surface temperature forecasts | persistence, climatology, damped persistence | new |
| 2.2 ★ | Skill against a baseline | verb | `rmse_skill` (primitive) | sea surface temperature forecasts | $S = 1 - \mathrm{MSE} / \mathrm{MSE}_{\text{ref}}$, choosing the reference | new |
| 2.3 | A strong baseline for a map | noun | — | sea surface height maps | optimal interpolation of altimeter tracks | new |

### Part II · Point by point

*What does an error at each cell tell you, and what does it hide?*

(tutorials-eval-diagnostix-3)=
#### 3 · Point-wise scores done right

**Level 2 · verb.** Score cell by cell. [The chapter in diagnostix](https://jejjohnson.github.io/diagnostix/tutorials/#ev-ch3).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 3.1 ★ | Weight by area, mask the land | verb | `rmse` (primitive) | sea surface temperature forecasts | area weights, masks, RMSE, MAE, bias, correlation | new |
| 3.2 | What one number hides | verb | `r2_score` (primitive) | sea surface temperature forecasts | bias, amplitude and pattern, $R^2$, normalised scores | new |

(tutorials-eval-diagnostix-4)=
#### 4 · The double penalty

**Level 2 · verb.** Score a feature that is sharp but displaced. [The chapter in diagnostix](https://jejjohnson.github.io/diagnostix/tutorials/#ev-ch4).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 4.1 ★ | A displaced eddy scores worse than none | verb | `rmse` (primitive) | ocean eddies | the double penalty, RMSE of a shifted feature | new |
| 4.2 | Scores that see structure | verb | `gradient_difference` (primitive) | ocean eddies | SSIM, gradient difference, phase shift | new |

### Part III · Scale by scale

*At which scales is the prediction right, where, and for how long?*

(tutorials-eval-diagnostix-5)=
#### 5 · Spectra

**Level 2 · noun.** The error, spread over scales. [The chapter in diagnostix](https://jejjohnson.github.io/diagnostix/tutorials/#ev-ch5).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 5.1 ★ | How loud is each scale | noun | `isotropic_spectrum` (primitive) | ocean eddies | 1-D and isotropic 2-D spectra, windows, detrending | new |
| 5.2 | Error bars and slopes | verb | `segmented_psd` (primitive) | ocean eddies | Welch segments, spectral slope | new |
| 5.3 | Do they vary together | verb | `coherence` (primitive) | sea surface height maps | cross-spectrum, coherence | new |

(tutorials-eval-diagnostix-6)=
#### 6 · Resolved scale

**Level 2 · noun.** The smallest feature a map gets right. [The chapter in diagnostix](https://jejjohnson.github.io/diagnostix/tutorials/#ev-ch6).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 6.1 ★ | How small a swirl the map gets right | noun | `psd_score` (primitive) | sea surface height maps | PSD score, effective resolution | new |
| 6.2 | Against the tracks | adverb | — | sea surface height maps | along-track PSD score, held-out tracks | new |
| 6.3 | Where the resolution drops | noun | `wavelet_resolved_scale` (primitive) | sea surface height maps | wavelet PSD score, a map of $\lambda_r$ | new |

(tutorials-eval-diagnostix-7)=
#### 7 · Errors by region, band and lead time

**Level 2 · adverb.** By region, by band and by lead time. [The chapter in diagnostix](https://jejjohnson.github.io/diagnostix/tutorials/#ev-ch7).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 7.1 ★ | Open ocean, shelf, boundary current | adverb | `rmse` (primitive) | sea surface temperature forecasts | regional masks, regional scores | new |
| 7.2 | Which scales carry the error | adverb | `band_rmse` (primitive) | sea surface height maps | band-limited RMSE | new |
| 7.3 ★ | How far ahead to trust it | adverb | `xrops.metrics.SkillByLeadTime` (strategy) | sea surface temperature forecasts | skill by lead time, the predictive horizon | new |

### Part IV · Probabilistic forecasts

*Is the spread right as well as the mean?*

(tutorials-eval-diagnostix-8)=
#### 8 · Proper scores

**Level 2 · verb.** Score a whole forecast distribution. [The chapter in diagnostix](https://jejjohnson.github.io/diagnostix/tutorials/#ev-ch8).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 8.1 ★ | Score the whole forecast | verb | `crps` (primitive) | ensemble temperature forecasts | CRPS of an ensemble and a Gaussian, why the blurred mean wins under RMSE | new |
| 8.2 | Whole fields at once | verb | `energy_score` (primitive) | ensemble temperature forecasts | the energy score, spatial structure of members | new |
| 8.3 | The warm tail | verb | `threshold_weighted_crps` (primitive) | ensemble temperature forecasts | threshold-weighted CRPS, Brier scores | new |

(tutorials-eval-diagnostix-9)=
#### 9 · Calibration

**Level 2 · adjective.** Calibrated: what a forecast says comes true as often as it says. [The chapter in diagnostix](https://jejjohnson.github.io/diagnostix/tutorials/#ev-ch9).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 9.1 ★ | Where the truth falls | verb | `rank_histogram` (primitive) | ensemble temperature forecasts | rank histograms, uniformity | new |
| 9.2 ★ | Spread against error | verb | `spread_skill` (primitive) | ensemble temperature forecasts | spread–skill, coverage | new |
| 9.3 | Probabilities that come true | verb | `reliability` (primitive) | ensemble temperature forecasts | reliability diagrams, ROC | new |

(tutorials-eval-diagnostix-10)=
#### 10 · Seeds and ensembles

**Level 2 · noun.** The seeds, and the noise they put under every comparison. [The chapter in diagnostix](https://jejjohnson.github.io/diagnostix/tutorials/#ev-ch10).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 10.1 ★ | How far a score moves between seeds | noun | `sign_test` (primitive) | sea surface temperature forecasts | seed-to-seed spread, judging a change of hyperparameter | new |
| 10.2 | A deep ensemble as a forecast | noun phrase | `crps` (primitive) | ensemble temperature forecasts | the seed ensemble, its CRPS and calibration | new |

### Part V · Physics

*Does the prediction obey the laws the real ocean does?*

(tutorials-eval-diagnostix-11)=
#### 11 · Gradients at a controlled resolution

**Level 2 · adjective.** Balanced, at a scale where the slope can be trusted. [The chapter in diagnostix](https://jejjohnson.github.io/diagnostix/tutorials/#ev-ch11).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 11.1 ★ | The spin of a predicted current | noun | `shear_vorticity` (primitive) | ocean eddies | vorticity, divergence, strain, Okubo–Weiss, noise under differentiation | new |
| 11.2 ★ | Is it balanced | adjective | `geostrophic_imbalance` (primitive) | ocean eddies | geostrophic imbalance, QG balance residual | new |
| 11.3 | Filter first | verb | `functax.filter.gaussian_filter` (primitive) | ocean eddies | a common filter width, which imbalances are real | new |

(tutorials-eval-diagnostix-12)=
#### 12 · Density and stratification

**Level 2 · adjective.** Stably stratified, with light water on top. [The chapter in diagnostix](https://jejjohnson.github.io/diagnostix/tutorials/#ev-ch12).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 12.1 ★ | Which way up is the water | adjective | `density_inversion_fraction` (primitive) | ocean profiles | TEOS-10 density, density inversions | new |
| 12.2 | Stratification and the mixed layer | noun | `mixed_layer_depth` (primitive) | ocean profiles | $N^2$, mixed-layer depth | new |

(tutorials-eval-diagnostix-13)=
#### 13 · Budgets and drift

**Level 2 · adjective.** Conserving: what goes in is what comes out. [The chapter in diagnostix](https://jejjohnson.github.io/diagnostix/tutorials/#ev-ch13).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 13.1 ★ | Does the heat add up | adjective | `budget` (primitive) | wind-driven gyre | control volumes, boundary fluxes, the residual of each cell | new |
| 13.2 | A leak over a long run | adjective | `pv_drift` (primitive) | ocean eddies | energy drift, PV drift along trajectories | new |

(tutorials-eval-diagnostix-14)=
#### 14 · Lagrangian checks

**Level 2 · adverb.** By following the water. [The chapter in diagnostix](https://jejjohnson.github.io/diagnostix/tutorials/#ev-ch14).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 14.1 ★ | Follow the water | adverb | `trajectory_skill` (primitive) | surface drifters | virtual drifters, separation, trajectory skill | new |
| 14.2 | How fast a patch spreads | noun | `pair_dispersion` (primitive) | surface drifters | absolute and pair dispersion | new |
| 14.3 | Barriers and pathways | noun | `tracerax.analysis.ftle` (primitive) | ocean eddies | FTLE ridges, connectivity between regions | new |

### Part VI · Events

*Did the forecast see the heatwave, and how well did it draw it?*

(tutorials-eval-diagnostix-15)=
#### 15 · Defining an event

**Level 2 · noun.** An event, as a rule applied to a field. [The chapter in diagnostix](https://jejjohnson.github.io/diagnostix/tutorials/#ev-ch15).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 15.1 ★ | What counts as a heatwave | noun | — | marine heatwaves | percentile climatology, minimum duration, merged gaps | new ⚒ |
| 15.2 | Eddies as objects | noun | `xrops.ocn.okubo_weiss` (primitive) | ocean eddies | Okubo–Weiss cores, connected components, region properties | new |

(tutorials-eval-diagnostix-16)=
#### 16 · Detection scores

**Level 2 · verb.** Count hits, misses and false alarms. [The chapter in diagnostix](https://jejjohnson.github.io/diagnostix/tutorials/#ev-ch16).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 16.1 ★ | Four boxes | verb | `contingency_table` (setup) | marine heatwaves | contingency table, POD, FAR, CSI, ETS, frequency bias | new |
| 16.2 | Why accuracy lies for rare events | verb | `heidke_skill_score` (primitive) | marine heatwaves | Heidke, Peirce, odds ratio | new |

(tutorials-eval-diagnostix-17)=
#### 17 · Object properties

**Level 2 · verb.** Match the events, then score each property. [The chapter in diagnostix](https://jejjohnson.github.io/diagnostix/tutorials/#ev-ch17).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 17.1 ★ | Pair them up | verb | `xrops.metrics.match_instances` (primitive) | ocean eddies | matching by IoU, matched, missed and invented objects | new |
| 17.2 | Right place, right strength, right time | verb | — | marine heatwaves | centroid, intensity, onset and duration errors | new ⚒ |

### Part VII · Is the difference real?

*Is one model really better, and better against what?*

(tutorials-eval-diagnostix-18)=
#### 18 · Significance

**Level 2 · verb.** Test whether a difference is real. [The chapter in diagnostix](https://jejjohnson.github.io/diagnostix/tutorials/#ev-ch18).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 18.1 ★ | How many separate chances | noun | `effective_sample_size` (primitive) | sea surface temperature forecasts | autocorrelation, effective sample size | new |
| 18.2 ★ | Better, or lucky? | verb | `diebold_mariano` (primitive) | sea surface temperature forecasts | Diebold–Mariano, sign test as a random walk | new |
| 18.3 | Many regions, many tests | verb | `adjust_pvalues` (primitive) | sea surface temperature forecasts | false discovery rate, adjusted p-values | new |

(tutorials-eval-diagnostix-19)=
#### 19 · Scoring against observations

**Level 2 · adverb.** Against observations, read where they were taken. [The chapter in diagnostix](https://jejjohnson.github.io/diagnostix/tutorials/#ev-ch19).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 19.1 ★ | Read the forecast where it was measured | adverb | `xrops.ocn.calculate_ssh_alongtrack` (primitive) | sea surface height maps | the observation operator, along-track and Argo collocation, held-out data | new |
| 19.2 | Three sources, no truth | adverb | `triple_collocation` (primitive) | wind speed from three sources | triple collocation, error variance without a reference | new |

### Part VIII · Benchmarks

*How do you compare methods so that the comparison means something?*

(tutorials-eval-diagnostix-20)=
#### 20 · A benchmark is a protocol

**Level 2 · noun phrase.** The benchmark: data, splits, scores and a record, all fixed. [The chapter in diagnostix](https://jejjohnson.github.io/diagnostix/tutorials/#ev-ch20).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 20.1 ★ | Task, references and scorers | noun phrase | `pipekit_evaluate.Benchmark` (model) | sea surface height maps | pipekit-evaluate's ladder, tagged scorers | new |
| 20.2 | Reports you can trace | noun | `pipekit_evaluate.EvaluationReport` (structure) | sea surface height maps | content hash, diff, rank | new |
| 20.3 | Optimise one score, watch the rest | verb | — | sea surface height maps | metric hacking, a set of scores that covers every lens | new |

### Part IX · Capstones

*Put it all together on two real products.*

(tutorials-eval-diagnostix-21)=
#### 21 · Score an SSH map, OceanBench-style

**Level 1 · sentence.** Two sea-level maps, graded properly. [The chapter in diagnostix](https://jejjohnson.github.io/diagnostix/tutorials/#ev-ch21).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 21.1 ★ | Two maps, graded properly | sentence | `diebold_mariano` (primitive) | sea surface height maps | RMSE score, effective resolution, balance, eddies, significance | new |

(tutorials-eval-diagnostix-22)=
#### 22 · Score an emulator

**Level 1 · sentence.** An emulator, graded over a season on its own. [The chapter in diagnostix](https://jejjohnson.github.io/diagnostix/tutorials/#ev-ch22).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 22.1 ★ | A season on its own | sentence | `pv_drift` (primitive) | ocean eddies | horizon, spectra over time, energy and PV drift, eddies, dispersion | new |

(tutorials-eval-elsewhere)=
## Owned elsewhere

- **Scoring a GP**: [pyrox GP chapter 17](#tutorials-gp-pyrox-17).
- **Scores as operators on xarray fields**: xrtoolz-ops Parts [8](#tutorials-data-xrtoolz-ops-8) and [9](#tutorials-data-xrtoolz-ops-9), on [the data page](#tutorials-data).
- **Checking an assimilation** (innovations, spread and reliability inside a cycle): [vardax's list](#tutorials-var-vardax).
