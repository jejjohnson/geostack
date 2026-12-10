---
title: "Persistency as a latent emission process seen through an observation operator"
subtitle: "GeoStack · paper proposal · version 3 · 10 December 2026"
short_title: "Persistency paper"
description: "A proposal for a methods paper: model a methane source as a latent on-off emission process seen through sensor-specific observation operators, and test on real multi-sensor records whether that predicts held-out overpasses better than treating overpasses as independent."
label: "paper-persistency"
date: "2026-12-10"
keywords: [persistency, methane, hidden Markov model, point process, probability of detection, MARS, paper proposal]
numbering:
  equation: false
---

+++ {"part": "abstract"}

A proposal for a methods paper: model a methane source as a latent on–off emission process seen through sensor-specific observation operators, and test on real multi-sensor records whether that predicts held-out overpasses better than treating overpasses as independent. This page holds the claim, the model, a first feasibility audit, the plan, the libraries that carry it and the work still missing. The derivation of the Poisson-episode limit is the [plumax persistency page](#plumax-persistency), and the campaign this paper belongs to is the [methane campaign](#campaign-methane).

+++

:::{important} TL;DR

**The claim.** Independent-overpass persistency is miscalibrated on real multi-sensor records, and a continuous-time hidden Markov model (CT-HMM) with rate states, false positives and selection predicts held-out overpasses better.

**Why the contribution is empirical.** The statistics are established: the closed form $1 - \exp(-\lambda r)$ is [@royle2003], and a single on–off source observed at irregular times with misclassification is a textbook panel CT-HMM [@kalbfleisch1985; @jackson2011]. Persistency adjusted for the probability of detection (POD), with independent overpasses, is already published for methane. What is not published is the dynamics applied to satellite methane and tested on data: correlated overpasses, forecasts, repair verification with false positives, and multi-sensor fusion at the level of shared dynamics.

**What the first audit says.** On nominal orbits, today's constellation can identify episode durations of three days or more to within about an order of magnitude, and cannot identify durations under a day. So the headline is what the constellation can and cannot identify, plus better-calibrated prediction and repair verification, which need only the stationary behaviour.

**Scope.** Paper 1 is the single-source model, multi-sensor fusion, a fast simulation study with one small end-to-end check, and four to six MARS sources scored on held-out overpasses. Multi-component facilities, the population layer and the spatial Cox process move to Paper 2.
:::

:::{warning} Status of the numbers and the references

This is a proposal, not a result. The numbers in the [feasibility audit](#paper-persistency-audit) come from the prototype `docs/papers/prototypes/nominal_orbits.py`, on assumed schedules; the running-example numbers were computed in the session that wrote the proposal and are illustrative. Literature details marked † come from an external review of version 2 and have not been checked against the papers themselves; those works are linked in [Sources](#paper-persistency-sources) and are not in `references.bib` yet.
:::

(paper-persistency-problem)=
## The problem

Persistency is reported as the number of valid overpasses with a detected plume divided by the number of valid overpasses. MARS uses it to prioritise notifications and to estimate annual emissions, and the literature reports it widely: a 0.33 mean across 564 California sources [@duren2019], 26% in the Permian [@cusworth2021], 42% for Gulf of Mexico hubs above 10 kg/h (Biener et al. 2024†) and 56% globally after POD adjustment (East et al. 2026†).

The raw number mixes how often a source emits, how long each episode lasts and how detectable it is in the scenes the satellite happened to get. That causes five failures:

1. **Detectability is ignored.** A weak source that is almost always on looks intermittent.
2. **Overpasses are treated as independent.** Overpasses inside one episode share its state and its rate, so the effective sample size is smaller than the count, and intervals are too narrow.
3. **Totals are biased low.** Persistency times mean detected rate misses every episode the detector does not see.
4. **False positives are ignored.** Operational pipelines run at a few percent false-positive rate (7% for MARS-S2L before review†), which inflates persistency for sparse sources and can block repair verification outright.
5. **Selection is ignored.** Sources enter MARS or an archive catalogue because they were detected at least once, which inflates persistency unless the likelihood accounts for it.

### Running examples

Two illustrative sources are used throughout. Both use lognormal rates with median 1,000 kg/h and log-standard deviation 1.0 (mean 1,649 kg/h), a POD that is logistic in $\log Q$ with its 50% point at 1,500 kg/h and width 0.4 (mean detectability $\mu_{p_d} = 0.37$), and a Sentinel-2-like sensor revisiting every 2.5 days with 60% valid overpasses.

| Quantity | Intermittent site | Near-continuous vent |
|---|---|---|
| Mean active episodes $\Lambda_\text{on}$ | 0.125 | 3.0 |
| Duty cycle $\pi_\text{on}$ | 11.75% | 95% |
| Detection probability per valid overpass | 4.5% | 67% |
| Time-averaged emission against the naive estimate | 206 against 138 kg/h | not computed |
| Clear overpasses to confirm a repair at 90% / 95% | 48 / 64 (200 / 267 days) | 2 / 3 (8 / 13 days) |

The intermittent site starts episodes at 0.5 per day and they last 6 hours on average. The near-continuous vent is the regime where a single-source model and an overlapping-episode model disagree most.

(paper-persistency-model)=
## The model

The model has two layers: a latent layer that says when and how strongly the source emits, and an observation layer that says what each satellite overpass records. The point process is the latent event model and the POD is part of the observation operator; the independent "coin-flip" estimators of prior work are the long-gap limit of the two together.

### Symbols

| Symbol | Meaning | Unit |
|---|---|---|
| $K$ | number of on–off components of a source | count |
| $a$, $b$ | rates at which a component switches on and off | 1/day |
| $\mu_\ell = 1/b$ | mean episode duration | day |
| $\rho$ | episode start rate in the Poisson limit | 1/day |
| $\Lambda_\text{on} = \rho \mu_\ell$ | mean number of active episodes | count |
| $\pi_\text{on}$ | duty cycle: probability that the source is on | 1 |
| $Q$, $Q_\text{tot}(t)$ | emission rate of an episode; summed rate of the active components | kg/h |
| $k$, $t_k$, $\Delta t_k$ | overpass index, its time, and the gap $t_k - t_{k-1}$ | –, day, day |
| $d_k \in \{0, 1\}$ | detection flag at overpass $k$ | 1 |
| $\hat{Q}_k$ | retrieved rate at a detection | kg/h |
| $p_{d,k}(Q, \vect{u}_k)$ | POD of the sensor at overpass $k$, given the scene $\vect{u}_k$ | 1 |
| $\alpha_k$ | false-positive rate of that sensor | 1 |
| $\mat{G}$ | generator of the hidden chain, $N_\text{state} \times N_\text{state}$ | 1/day |
| $\gvect{\phi}_k$ | filtered state probabilities after overpass $k$, length $N_\text{state}$ | 1 |

### Latent layer: $K$ on–off components

A source has $K$ independent components (valves, vents, tanks). Each switches on at rate $a$ and off at rate $b$, so an episode lasts $\mu_\ell = 1/b$ on average, and while on it emits at a rate $Q$ drawn from a set of rate states $Q_1, \dots, Q_S$ when the episode starts and held until it ends. With identical components, the hidden state is how many components are on at each rate level, and its total is a birth–death chain on $0, \dots, K$ with up rate $(K - n) a$ and down rate $n b$. The source emits the summed rate $Q_\text{tot}(t)$ of its active components.

The stationary number on is binomial, so the duty cycle is:

$$
\pi_\text{on} = 1 - \left(\frac{b}{a + b}\right)^{K}
$$

Two limits matter:

- **$K = 1$** is a single source that cannot overlap with itself: a CT-HMM. It is the on–off Markov source already in `pyrox-xtreme`, with rate states added. Non-exponential durations use phase-type sojourns.
- **$K \to \infty$ with $K a = \rho$ fixed** turns the number on into $\mathrm{Poisson}(\rho \mu_\ell)$ and recovers the marked Poisson episode process of the [derivation page](#plumax-persistency) (an M/G/∞ queue). The duty cycle above tends to $1 - \exp(-\rho \mu_\ell)$.

**Paper 1 uses $K = 1$.** With rates held for a whole episode, the hidden state is the count of components at each rate level, and the number of states is $\binom{K + S}{S}$: 7 for $K = 1$ with six rate levels, 84 for $K = 3$ and 43,758 for $K = 10$ with eight. So the exact likelihood is practical for a single source and for two or three components, and the Poisson-episode limit is theory that ties the family together, not something this likelihood reaches. A single-source model also removes the overestimation that the overlapping-episode model gives at high duty cycle.

### Observation layer

At each overpass $k$, the satellite sees the summed rate, not each component separately, so additive plumes are handled by construction. A valid overpass detects with probability:

$$
\mathbb{P}(d_k = 1 \mid Q_\text{tot}) = \alpha_k + (1 - \alpha_k) p_{d,k}(Q_\text{tot}, \vect{u}_k)
$$

where $\alpha_k$ is the sensor's false-positive rate, $p_{d,k}$ its POD and $\vect{u}_k$ the scene conditions (wind, albedo, partial cloud). A detection also reports a rate $\hat{Q}_k$ with multiplicative retrieval error around $Q_\text{tot}$. Invalid overpasses (cloud, quality flags) contribute nothing. Passive shortwave-infrared sensors sample only daylight, and sun-synchronous ones only in late morning, so totals are reported for the observed daytime window unless a diurnal profile is supplied.

Two limits of this layer are stated as results, not hidden as caveats. First, the duty cycle and the absolute scale of the POD are confounded: a record fits equally well with a source that is on more often and a weaker detector. Several sensors fix their PODs relative to each other, and detected rates help only through the assumed shape of the rate distribution, so absolute persistency is only as good as the absolute POD calibration. Second, MARS detections are confirmed by analysts who see a site's history, so the effective POD depends on earlier detections. Paper 1 tests for this by letting the POD shift after a first detection.

### Likelihood

The likelihood of a record at irregular overpass times is exact and cheap: propagate the state probabilities between overpasses with the generator $\mat{G}$, then weight by the observation term $\vect{e}_k$ of each overpass (the probability of what overpass $k$ recorded, for each hidden state):

$$
\gvect{\phi}_k \propto \gvect{\phi}_{k-1} \exp(\mat{G} \Delta t_k) \mathrm{diag}(\vect{e}_k)
$$

$$
\log p(\vect{d}, \hat{\vect{Q}}) = \sum_k \log c_k
$$

where $c_k$ is the normaliser at step $k$. The cost is linear in the number of overpasses and quadratic in the number of hidden states, and it is differentiable in JAX, so NUTS samples it directly. Because rates live in the hidden state, two overpasses in one episode see the same rate, which removes the shared-mark bias that would otherwise inflate inferred durations. Selection is handled in the same likelihood: for prospective monitoring, condition on the discovery detection through the propagator; for retrospective catalogues, divide by the probability of at least one detection.

### Totals and the invariance result

The time-averaged emission is the stationary mean of $Q_\text{tot}$; in the Poisson limit it is $\rho \mathbb{E}[Q \ell]$, with $\ell$ the duration of an episode. Snapshots sample active episodes in proportion to their duration, so the de-biased snapshot rate has mean $\mathbb{E}_\text{snap}[Q] = \mathbb{E}[Q \ell] / \mathbb{E}[\ell]$, and the duration cancels:

$$
\Lambda_\text{on} \mathbb{E}_\text{snap}[Q] = \rho \mathbb{E}[\ell] \frac{\mathbb{E}[Q \ell]}{\mathbb{E}[\ell]} = \rho \mathbb{E}[Q \ell]
$$

So annual totals are unbiased under any correlation between rate and duration, as long as the POD depends on the rate and the scene rather than on the duration. What such correlation does bias is per-episode quantities such as blowout risk. Rate de-biasing runs through hierarchical deconvolution of the per-plume quantification posteriors (`plumax.population.importance`), not inverse-POD weighting, which breaks under detection floors and retrieval noise.

### Identifiability

When overpass gaps are much longer than episodes, the record identifies only the stationary distribution: the duty cycle, the mean number active and the rate distribution. The switching rates $a$ and $b$, and so the episode duration, need gaps comparable to the episodes. The [feasibility audit](#paper-persistency-audit) measures how often today's constellation provides them.

### Foundations

The closed form $1 - \exp(-\Lambda_\text{on} \mu_{p_d})$ is the abundance–occupancy identity of [@royle2003], which builds on occupancy under imperfect detection [@mackenzie2002]. The $K = 1$ case is a panel-observed CT-HMM with misclassification [@kalbfleisch1985; @jackson2011]. The many-component limit is an M/G/∞ queue observed at binary epochs (Bingham and Pitts 1999†). The paper's contribution is the synthesis for satellite methane: a physical POD on the summed rate, false positives, heavy-tailed noisy rate marks, totals and MARS operations.

(paper-persistency-extensions)=
## Extensions

Two extensions go in Paper 1 and two in Paper 2. Each is a place where the latent model gives an answer that independent-overpass estimators cannot.

### Temporal dynamics (Paper 1)

Overpasses inside one episode share its on-state and its rate. Treating them as independent overstates the sample size; using the correlation separates how often episodes start from how long they last.

- **Forecasts.** The probability that a source seen now is still emitting after a lag comes from the same propagator as the likelihood. It falls to the duty cycle on the time scale of an episode.
- **Repair verification.** A start rate that drops after a reported repair gives a posterior probability that the repair worked. With a 50/50 prior and no false positives, confidence $p$ needs $N_\text{clear} \geq \ln(p / (1 - p)) / (\Lambda_\text{on} \mu_{p_d})$ consecutive clear non-detections. That is 2 to 3 Sentinel-2 overpasses for a near-continuous vent, but 48 to 64 (200 to 267 days) for the intermittent running example, which is the operational argument for tasking EMIT, Tanager or GHGSat after a notification. Sensor false-positive rates in the likelihood keep one spurious post-repair detection from overturning a real fix.
- **Identifiability map.** Where the episode duration can be recovered depends on the distribution of gaps between valid overpasses, not just the mean revisit.

### Multi-sensor observation fusion (Paper 1)

One latent process is seen through several sensor-specific observation operators, each with its own POD (physically, from retrieval signal-to-noise and spectral resolution), false-positive rate and retrieval error. Version 1 called this the "spectral" extension; the name changed because "spectral" means the frequency-domain spectrum of a point process to statistical readers.

- **A falsifiable prediction.** Detection frequencies of one source from Sentinel-2, EMIT and GHGSat differ, but they should collapse onto one latent process once each sensor's operator is applied.
- **Sensor growth.** Apparent persistency rises as EMIT and Tanager come online with no change in the source; sensor-specific operators explain the rise.
- **The MARS demonstration needs it anyway,** since real records mix Sentinel-2, Landsat, EMIT and Tanager overpasses.

### Population layer (Paper 2)

Sources differ from each other far more than any one source varies over time (Biener et al. 2024† found the chance of re-detecting a Gulf of Mexico source staying at 70–80% out to four years). A hierarchical prior over each source's switching rates, number of components and rate distribution, pooled by sector and facility type, captures that, and it lets sparse sources borrow strength from their class. The same layer can carry slow source births and deaths over years.

### Spatial (Paper 2)

Episodes become points in space as well as time, with a log-Gaussian Cox intensity. This handles attribution of overlapping or clustered plumes near facilities, regional pooling and spatial selection effects.

(paper-persistency-products)=
## What the fitted model predicts

Once the latent model is fitted, every operational product MARS needs is a calculation on one posterior. Products marked "$\Lambda_\text{on}$" need only the stationary occupancy, which snapshots identify; those marked "$\rho$ and $\mu_\ell$" need the switching rates, which need short gaps between valid overpasses or a prior on durations. When the prior dominates, the product is flagged rather than served as data-constrained.

| Product | Question it answers | Quantity | Needs |
|---|---|---|---|
| Emission status | Is it on now, given the record? | Filtered probability on at time $t$ | $\rho$ and $\mu_\ell$ for a nowcast; $\Lambda_\text{on}$ far from the last overpass |
| Still emitting | Will it still be on when the operator checks? | $\mathbb{P}(\text{on at } t + \Delta t_\text{lag} \mid \text{on at } t)$, decaying to $\pi_\text{on}$ on the time scale $\mu_\ell$ | $\rho$ and $\mu_\ell$ |
| Wait time | When is the next episode or detection expected? | Expected wait from the compensator | $\rho$ and $\mu_\ell$ for episodes; $\Lambda_\text{on}$ for detections at long gaps |
| Persistence | Is this source persistent? | $\mathbb{P}(\pi_\text{on} \geq \pi_\text{thr} \mid \vect{d})$ | $\Lambda_\text{on}$ |
| Long-range status | Will it be on at a future date? | $1 - \mathbb{E}[\exp(-\Lambda_\text{on}) \mid \vect{d}]$ | $\Lambda_\text{on}$ |
| Mitigation | Did the repair work? | $\mathbb{P}(\rho \text{ dropped after } t_\text{rep} \mid \vect{d})$; clear overpasses needed to claim it | change point in $\rho(t)$; $\mu_\ell$ sets how fast activity decays |
| Total emission | How much over a year or a reporting window? | $\mathbb{E}[E_\text{tot}]$, with variance split into source variability and parameter uncertainty | $\Lambda_\text{on}$ and the rate distribution for the mean; $\rho$ and $\mu_\ell$ for the variance |
| Missing mass | How much did the detector never see? | $\Lambda_\text{on} \mathbb{E}[Q (1 - p_d(Q))]$ | $\Lambda_\text{on}$ and the rate distribution |
| Blowout risk | Will an episode above a critical rate happen next month? | $1 - \exp(-\rho \vert \mathcal{T} \vert \mathbb{P}(Q > Q_\text{crit}))$ | $\rho$ and the rate distribution |
| Tasking | Is a planned overpass by one sensor worth it? | Probability of detection on that overpass and expected information gain | $\Lambda_\text{on}$, sensor POD |
| Sampling design | How many valid overpasses for a target precision? | Overpasses needed for a given interval width on $\pi_\text{on}$ or the total | $\Lambda_\text{on}$, revisit pattern |
| Anomaly alert | Is this detection, or this silence, surprising? | Posterior predictive probability of the observed record | $\Lambda_\text{on}$; $\mu_\ell$ for short gaps |
| Detector monitoring | Has a sensor's POD drifted? | Predicted against observed detection rates per sensor | $\Lambda_\text{on}$, sensor POD |
| Prioritisation | Which sources matter most next month? | Ranking by expected emission or an upper quantile | $\Lambda_\text{on}$ and the rate distribution |
| Reconciliation | Is an operator's reported figure plausible? | Posterior predictive probability of the reported total | $\Lambda_\text{on}$ and the rate distribution |

### Status labels from posteriors

Status labels (PERSISTENT, INTERMITTENT, MITIGATED, UNKNOWN) are usually assigned from point thresholds. Three changes make them consistent with the model:

1. **Mitigated needs a change point, not one clear non-detection.** A single non-detection multiplies the odds that the source is on by $\exp(-\Lambda_\text{on} \mu_{p_d})$, which is weak evidence for an intermittent source.
2. **Use the posterior, not a plug-in estimate.** Labels become probability bands with uncertainty, and UNKNOWN follows from a wide posterior rather than from the POD of one overpass.
3. **Label persistence by duty cycle, not by event count.** $\mathbb{P}(\pi_\text{on} \geq \pi_\text{thr} \mid \vect{d})$ is the quantity the label means.

| Label | Rule on the posterior |
|---|---|
| PERSISTENT | $\mathbb{P}(\pi_\text{on} \geq \pi_\text{thr} \mid \vect{d})$ above the chosen level |
| INTERMITTENT | Source active, $\mathbb{P}(\pi_\text{on} \geq \pi_\text{thr} \mid \vect{d})$ below the chosen level |
| MITIGATED | $\mathbb{P}(\rho \text{ dropped after } t_\text{rep} \mid \vect{d})$ above the chosen level, with sensor false-positive rates in the likelihood |
| UNKNOWN | 90% interval on $\pi_\text{on}$ wider than a set width, or a prior-dominance flag on duration for any product that needs it |

The levels and $\pi_\text{thr}$ are policy choices for MARS, not physics, so the paper reports the curves and lets operators pick the cut-offs.

(paper-persistency-prior-art)=
## Prior art and novelty

POD-adjusted persistency and annual totals are published, and the closest work (the Jervis et al. Permian preprint†) already has per-overpass POD, non-detection likelihoods, multi-state rates and hierarchical pooling. All of it assumes independent overpasses. The paper presents those estimators as the long-gap limit of its model and builds on East et al. (2026)† rather than competing with it.

| Work | What it does | What it lacks |
|---|---|---|
| East, Jacob et al. 2026† (preprint) | Data-inferred POD for six sensors; POD-adjusted persistency for 1,924 oil-and-gas sources; annual means | Independent overpasses; no dynamics, forecasting or repair verification |
| Jervis et al., Permian preprint† | Hierarchical Bayes over discrete rate states for GHGSat facilities; per-overpass POD, non-detection and retrieval likelihoods; annual flux | Independent overpasses |
| Jervis et al. 2026a† (preprint) | Joint lognormal rate and POD across five satellite pipelines | Shared rate distribution, not shared dynamics |
| Ayasse et al. 2024 (ES&T) | POD curve; Bayes rule for non-detections with a true-negative rate and a lag-based prior | Point rate instead of a rate distribution; discrete lags, not continuous time |
| Biener et al. 2024† (ES&T) | Gulf of Mexico persistence by rate threshold; chance of subsequent detection over years | No transition model; signals heterogeneity across sources |
| Cusworth et al. 2026 (Nat. Commun.) | Basin relation linking event frequency to duration | Basin mass balance, not a source-level likelihood |
| Manninen et al. 2026 (ACP); Ramier et al. 2026 (AMT) | Physics-based POD; GHGSat controlled-release POD | Observation operator only |
| Reuland et al. 2026† (preprint) | Year-long single-blind test of 12 satellites: true- and false-positive rates, quantification error | Benchmark, not a persistency model |
| He et al. 2026† (ES&T) | Two-state Markov model for a coal shaft, satellite plus UAV | Stationary, no irregular continuous-time sampling |
| Daniels et al. 2024 (ES&T Letters) | Event durations from continuous monitors with a Gaussian puff model | Heuristic event merging that ignores gap length |
| Wigle and Béliveau† (JRSS-A) | Aerial surveys as multi-stage sampling with inverse-probability weights | Survey design, no temporal process |
| [@royle2003; @mackenzie2002] | Occupancy under imperfect detection; $1 - \exp(-\lambda r)$ from Poisson abundance | No rate marks or physical POD |
| [@kalbfleisch1985; @jackson2011] | Panel-observed CT-HMMs with misclassification; phase-type sojourns | Not applied to satellite methane |
| Bingham and Pitts 1999† | Inference for M/G/∞ service times from sampled occupancy | Not applied to emissions |
| FEAST, LDAR-Sim, MEET | Forward simulators of leak detection and repair, parameterised by leak production rate and repair duration | Forward only; this model is their satellite inverse |

**What is new.** The continuous-time latent dynamics for satellite methane, and what follows from them:

- correlated overpasses from shared episode state and rate, with an exact likelihood at irregular times;
- duration identifiability as a function of the multi-sensor gap distribution;
- forecasts and repair verification with false positives in the likelihood;
- the length-bias invariance of annual totals to rate–duration correlation;
- multi-sensor fusion at the level of shared dynamics;
- in Paper 2, a $K$-component latent model spanning single sources and multi-component facilities, with the Poisson episode process as its limit, and a population layer over sources.

**What is not new.** The POD as an observation operator, POD-adjusted Bernoulli likelihoods, hierarchical rate states with independent overpasses, the Royle–Nichols closed form, CT-HMM and M/G/∞ inference in general, and the warning that raw persistency biases totals.

(paper-persistency-audit)=
## Feasibility audit

A first audit on nominal orbits says today's constellation can identify multi-day episode durations but not sub-day ones, and Sentinel-2 plus Landsat alone identify almost nothing below about ten days. This is a simulation on assumed schedules, not real calendars; the real-calendar audit is gap 1 below.

**Setup.** One year at a mid-latitude site, 60% of overpasses clear. Sentinel-2A/B/C each revisit every 10 days near 10:36 local time and Landsat 8/9 every 16 days near 10:12. The all-sensor case adds tasked EnMAP and PRISMA (about 12 a year each, late morning), Tanager (about 24 a year, assumed near midday) and EMIT (about 36 a year at varying daylight times from the ISS orbit). The tasking rates and Tanager's overpass time are assumptions.

**Gaps between consecutive valid overpasses.** Sun-synchronous sensors all cross in late morning, so gaps are either under an hour or about a day and longer. Nothing falls between 6 and 18 hours, and only EMIT and Tanager give gaps of 1 to 6 hours.

| Gap | Sentinel-2 + Landsat | All sensors |
|---|---|---|
| Valid overpasses per year | 93 | 144 |
| Under 1 h | 7.5% | 9.0% |
| 1–6 h | 0% | 5.8% |
| 6–18 h | 0% | 0% |
| 18–30 h | 7.0% | 21.3% |
| 30 h–3 d | 32.7% | 32.5% |
| 3–7 d | 38.7% | 26.9% |
| Over 7 d | 14.2% | 4.4% |

**What that identifies.** A single on–off source with a 30% duty cycle was simulated and fitted with the exact likelihood, with the duty cycle and the POD known (an optimistic case: POD 0.4 for Sentinel-2 and Landsat, 0.8 for the others, 1% false positives, 60 records per case). The table gives how often the 95% profile-likelihood interval on the mean episode duration is bounded on both sides, and the median ratio of its upper to its lower end.

| True mean duration | Sentinel-2 + Landsat: bounded | Ratio | All sensors: bounded | Ratio |
|---|---|---|---|---|
| 3 h | 5% | ~800× | 27% | ~150× |
| 12 h | 13% | ~1,100× | 30% | ~150× |
| 1 d | 3% | ~1,000× | 53% | ~120× |
| 3 d | 15% | ~1,200× | 78% | 19× |
| 10 d | 52% | ~200× | 92% | 7× |
| 30 d | 45% | 29× | 83% | 9× |

**What it means for the paper.** With one year of one source, durations of three days or more are recoverable to within about an order of magnitude from the full constellation, and durations under a day are not. Oil-and-gas events of a few hours sit in the unidentifiable range, so forecasts that need the duration (still emitting after a few hours, blowout risk) will be prior-driven for those sources. Pooling sources or years, and afternoon or geostationary sensors, are the routes to sub-day durations.

### Prototypes

Both scripts are in `docs/papers/prototypes/`.

| Script | What it does | Checked |
|---|---|---|
| `nominal_orbits.py` | Prints the two tables above (seeded; about half a minute) | Rerun on 10 December 2026; matches the tables |
| `gap_audit.py` | The same audit on real acquisitions: Sentinel-2, Landsat and EMIT overpass times and scene cloud cover from public STAC catalogues for each site, plus a CSV of tasked overpasses (EnMAP, PRISMA, Tanager, GHGSat) | Only its `--demo` path; the catalogue queries have not been run against the live endpoints |

```bash
uv run --with numpy python docs/papers/prototypes/nominal_orbits.py
uv run docs/papers/prototypes/gap_audit.py --sites sites.csv --start 2025-01-01 --end 2025-12-31
```

The site coordinates in `gap_audit.py` are placeholders for real MARS source locations, and it uses scene-level cloud cover, which should become a pixel-level mask over the site for the paper. Both are prototypes in the sense of `docs/design/prototypes/`: when the audit becomes experiment E0, its settings move to `configs/`, the catalogue queries to `geocatalog`, and the run to a stage in `dvc.yaml`.

(paper-persistency-plan)=
## Paper plan

Paper 1 makes one claim and tests it on real records: the single-source CT-HMM predicts held-out overpasses better than independent-overpass persistency. Everything else in the paper supports or bounds that claim.

### Structure

1. Introduction: persistency as used today and its failure modes.
2. Model: single-source CT-HMM with rate states, observation layer, exact likelihood, totals and invariance, what is and is not identifiable.
3. What the constellation can identify: the gap audit on real calendars and the identifiability map.
4. Simulation: calibration, coverage and misspecification.
5. MARS sources: held-out predictive scoring, forecasts and one repair case.
6. Discussion: POD-scale confounding, daytime-window totals, recommendations for reporting persistency.

### The real-data test

There is no ground truth for persistency, so the test is prediction. For each source, fit on the first part of the record and score the detection flags of the remaining overpasses with the log score and calibration curves, against 1) raw persistency, 2) POD-adjusted independent overpasses and 3) the CT-HMM. Where a ground or aircraft record exists, inferred durations are checked against it.

### Experiments

| ID | Question | Design | Output |
|---|---|---|---|
| E0 | What gaps does the constellation give, and what durations can they identify? | Real overpass calendars and cloud for the candidate sites; identifiability of episode duration against true duration | Gap histogram and identifiability map (decides the headline) |
| E1 | Is the fit calibrated? | Simulate from the model with real calendars; simulation-based calibration; 50% and 90% coverage against the two baselines | Coverage table |
| E2 | What if the model or the POD is wrong? | POD scale off by 30–100%; false positives 2–5%; two overlapping components; continuously varying rate; history-dependent POD | Failure map |
| E3 | How fast can a repair be confirmed? | Step change in start rate, by sensor mix, with false positives | Days to confirmation |
| E4 | Does it survive a real detection chain? | One small end-to-end check: puff plumes injected into real scenes for 3 to 5 sources, through a detector and an integrated-mass-enhancement retrieval [@varon2018] | Bias and coverage end to end |
| E5 | Does it predict real records better? | Held-out scoring on MARS sources | Log score and calibration by method (main result) |

### MARS sources

Four to six sources: one near-continuous Turkmenistan vent, two short-duration Permian emitters with multi-sensor and aircraft overlap, one documented mitigation case, and one high-revisit site rich in short-gap pairs. Coal shaft and landfill cases wait for Paper 2, since they need more than on–off.

### Venues

- **Atmospheric Measurement Techniques (first choice):** method, simulation and demonstration.
- **ES&T Letters:** if the audit result alone (what the constellation can and cannot identify) is strong enough to stand as a short paper.

### Timeline

1. **Week 1:** gap audit on real calendars; read the East and Jervis preprints in full; one-page delta table; ask IMEO for non-detection records and raise authorship.
2. **Weeks 2–4:** single-source CT-HMM with rate states, observation layer, selection; E1.
3. **Weeks 5–6:** E0 written up, E2 and E3.
4. **Weeks 7–8:** MARS sources and held-out scoring (E5); the small end-to-end check (E4).
5. **Weeks 9–10:** write-up, pinned releases, clearance, submission.

These are working weeks; at part-time pace that is four to five months.

(paper-persistency-stack)=
## The stack

Most of the paper's software already exists. `plumax.population` is close to a draft of the framework, built on the point processes of `pyrox-xtreme`, and the dispersion modules of `plumax` cover the simulator. The table maps each part of the paper to the modules that carry it, as read in the repositories on 10 December 2026 (code and docs read, tests and notebooks not run); the [GeoML](../api/capabilities_geoml.md) and [GeoModels](../api/capabilities_geomodels.md) capability indexes list the public names.

| Paper part | Module | What it provides |
|---|---|---|
| Plume simulation | `plumax.gauss_puff` | Gaussian puff with turbulent meander and time-varying wind |
| Meteorology | `plumax.met` | Reanalysis and mesoscale-model loaders onto one met field |
| Synthetic and real scenes | `radtrax`, `plumax.obs`, `plumax.coupled` | Matched filter, plume products, instrument and radiative-transfer forward models |
| Point processes | `pyrox-xtreme` | Poisson, renewal, Hawkes, on–off Markov-modulated Poisson, marked and thinned processes |
| Overpass and cloud thinning | `pyrox-xtreme` `ScheduleRetention`, `ProductRetention` | Retention from overpass times and cloud fraction, composed with the POD |
| Source intensities | `plumax.population.intensity` | Physically motivated start-rate kernels |
| POD models | `plumax.population.pod`, `pod_union` | POD models and their multi-instrument union with calibration priors |
| Rate distributions | `plumax.population.marks` | Power law, lognormal and mixtures; hierarchical fits |
| Persistency metrics | `plumax.population.persistency` | Wait time, occurrence probability and expected count, with posterior versions |
| Totals | `plumax.population.totals`, `paradox` | Total emission with missing mass split out |
| Inference | `plumax.population.fitting`, `importance`, `pyrox` | POD-modified NUTS fitters; importance-corrected per-event evidence |
| Validation | `plumax.population.validation` | Simulation-based calibration, prior-swap test, identifiability stress test |
| Data access | `geocatalog`, `geotoolz` | STAC catalogue queries and scene processing for acquisition metadata and cloud masks |
| Pipelines | `pipekit` | Operator composition for the simulation and the MARS demonstration |

**How the paper fits.** The latent model belongs in `pyrox-xtreme`, as the existing on–off Markov source with rate states and phase-type sojourns, so other point-process users get it too. The observation model (POD on the summed rate, false positives, retrieval error, selection) belongs in `plumax.population`, beside the existing POD registry, persistency metrics and totals. The end-to-end check reuses `plumax.gauss_puff`, `radtrax` and `plumax.obs` for scene injection. The experiments are configs and pipeline stages, and the libraries they depend on are released with pinned versions before submission.

(paper-persistency-gaps)=
## Gaps

Paper 1 needs six pieces of work, about six to eight working weeks in total; the first is two days and decides the headline.

| # | Gap | Needed for | Home | Estimate |
|---|---|---|---|---|
| 1 | Gap audit: overpass calendars and per-overpass cloud from STAC for Sentinel-2, Landsat, EMIT, EnMAP, PRISMA and Tanager at the candidate sites | E0, everything after | `gap_audit.py` now; an adapter from `geocatalog` after | 2 days for the audit, 1 week as a reusable adapter |
| 2 | Single-source CT-HMM observed at irregular overpasses: rate states, phase-type durations, exact forward filter, NUTS-ready | Model | `pyrox-xtreme` (extends the on–off Markov source) | 1–2 weeks |
| 3 | Observation model: POD on the summed rate, sensor false-positive rates, retrieval error, history-dependent POD shift, selection | Model, E2, E5 | `plumax.population` | 1–2 weeks |
| 4 | Held-out scoring and calibration harness with the two baselines; identifiability map | E0, E1, E5 | `plumax.population.validation` | 1 week |
| 5 | Small end-to-end check: puff plume into real scenes, detector, retrieval | E4 | `plumax.gauss_puff`, `radtrax`, `plumax.obs` | 1–2 weeks |
| 6 | Release: pinned `pyrox-xtreme` and `plumax` with DOIs | Submission | Release process | 1 week |

**Moved to Paper 2.** Multi-component facilities ($K$ above 1 and the Poisson-episode limit), the population layer, and the spatial Cox process.

**Not a code gap.** The held-out test needs scene-level MARS records of clear overpasses without a detection. Public STAC calendars intersected with public Eye on Methane plumes are a fallback, but an analyst rejection and a true non-detection look the same there.

(paper-persistency-risks)=
## Risks and open questions

The biggest risks are that the constellation's gaps cannot identify sub-day durations, that the Jervis et al. Permian preprint narrows the novelty further, and that MARS non-detection records are not released. The first is settled by the audit, the others by reading and conversations.

| Risk or reviewer concern | Response in the paper |
|---|---|
| Overlap with the Jervis et al. Permian preprint and East et al. 2026 | Read both in full first; present independent-overpass estimators as the long-gap limit; coordinate with the East and Jacob co-authors before submission |
| No MARS records of clear overpasses without a detection | Ask IMEO early; public STAC plus Eye on Methane as a labelled fallback, not a simulation-only paper |
| POD uncertainty and regime dependence (target against survey mode, controlled releases against operations) | Hierarchical POD priors in `pod_union`; E2 and E4 |
| Duty cycle and POD scale are confounded | Stated as a result; several sensors fix relative PODs; report sensitivity to the absolute scale |
| Analyst confirmation makes the POD depend on history | POD shift after a first detection, tested in E2 and E5 |
| Retrieval error in detected rates | Retrieval term in the observation model; hierarchical deconvolution through `plumax.population.importance` |
| Sources whose rate varies continuously rather than switching | Rate states approximate it; E2 tests it |
| Daylight-only, fixed-time sampling | Totals reported for the observed daytime window; EMIT's varying overpass time as a partial check |
| Clouds correlated in time and with season | Valid-overpass process from real calendars; cloud fraction as a POD covariate |
| Licence of public MARS data | Confirm with IMEO; keep code and data tables under their own licences |
| Literature details taken from the external review | Check every † entry against the paper before citing it |

**Open questions**

- Which MARS sources have enough multi-sensor overpasses, especially short-gap pairs?
- Should the East and Jacob group or Carbon Mapper be co-authors, or early readers?
- For Paper 2: is $K$ fixed by facility type, or inferred per source?

(paper-persistency-sources)=
## Sources

Links gathered by a literature search on 10 December 2026. Read the full texts before writing the related-work section; each one moves into `references.bib` once it has been read. Those marked † were supplied by the external review and have not been opened.

- [East, Jacob et al. 2026, EarthArXiv preprint](https://eartharxiv.org/repository/view/15279/)†
- [Jervis et al., Permian preprint, EarthArXiv](https://eartharxiv.org/repository/object/14725/download/25595/)†
- [Jervis et al. 2026a, multi-sensor POD, EarthArXiv](https://eartharxiv.org/repository/object/10961/download/20040/)†
- [Ayasse et al. 2024, ES&T](https://pubs.acs.org/esthag/article/58/49/21536/164611/Probability-of-Detection-and-Multi-Sensor)
- [Biener et al. 2024, ES&T](https://pubs.acs.org/esthag/article/58/11/4948/154240/Temporal-Variation-and-Persistence-of-Methane)†
- [Cusworth et al. 2026, Nature Communications](https://www.nature.com/articles/s41467-026-68804-7)
- [Manninen et al. 2026, ACP](https://acp.copernicus.org/articles/26/15915/2026/)
- [Ramier et al. 2026, AMT](https://amt.copernicus.org/articles/19/6643/2026/)
- [Reuland et al. 2026, single-blind satellite test, Research Square](https://assets-eu.researchsquare.com/files/rs-9110475/v1_covered_772f7937-a9eb-4eb7-a245-8065be535d6d.pdf)†
- [He et al. 2026, ES&T](https://pubs.acs.org/esthag/article/60/37/26319/5416183/UAV-Satellite-Integration-Reveals-Continuous)†
- [Daniels et al. 2024, ES&T Letters](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11562728/)
- [Wigle and Béliveau, JRSS-A](https://academic.oup.com/jrsssa/article/189/2/1204/8155828)†
- [Bingham and Pitts 1999, M/G/∞ service times](https://www.cambridge.org/core/journals/advances-in-applied-probability/article/nonparametric-estimation-of-the-service-time-distribution-in-the-mg-queue/90F5E99528CECCAAB1A303D4F9110073)†
- [Sherwin et al. 2024, AMT](https://amt.copernicus.org/articles/17/765/2024/)
- [Gorroño et al. 2023, AMT preprint](https://amt.copernicus.org/preprints/amt-2022-261/)
- [Vaughan et al. 2024, MARS-S2L, arXiv](https://arxiv.org/abs/2408.04745)
- [Růžička et al., MARS hyperspectral pipeline, arXiv](https://arxiv.org/pdf/2511.07719)
- [Eye on Methane data download](https://methanedata.unep.org/download-dataset) and [terms of use](https://methanedata.unep.org/terms-of-use)
