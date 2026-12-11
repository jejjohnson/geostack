---
title: "MethaneBench"
subtitle: "GeoStack · application · design · revised 10 December 2026"
short_title: "MethaneBench"
description: "MethaneBench (a working name) is the Sources suite of GeoBench made concrete for methane: a benchmark that scores the whole chain from radiance to a facility's persistence and annual total, against truth known at every level. It builds on the datasets, models and controlled releases the community already has, adds the observing system, false alarms and identifiability to the evaluation, and sizes itself so that differences between methods can be resolved."
label: "app-methanebench"
date: "2026-12-10"
---

+++ {"part": "abstract"}

MethaneBench (a working name) is the [Sources](#app-sources) suite of [GeoBench](#lens-geobench) made concrete for methane: a benchmark that scores the whole chain from radiance to a facility's persistence and annual total, against truth known at every level. It builds on the datasets, models and controlled releases the community already has, adds the observing system, false alarms and identifiability to the evaluation, and sizes itself so that differences between methods can be resolved. This revision folds in an external critical review of the first version.

+++

(app-methanebench-problem)=
## The problem: the pieces exist, but nobody scores the chain

Satellite methane monitoring is a chain. An imaging spectrometer or a multispectral imager records radiance, a retrieval turns it into a column enhancement, a detector finds the plume, a mass balance or a learned model turns the plume into an emission rate, the plume is linked to a facility, and repeated looks at the same facility say how often it emits and how much it emits over a year. Operational systems such as UNEP's MARS run this whole chain, and the decisions they serve (notify an operator, close a leak, update an inventory) sit at the end of it, not at the start.

Every stage of that chain now has strong work behind it, but each is evaluated on its own terms. Detection has labelled datasets and operational models: STARCOP [@ruzicka2023starcop], CH4Net on Sentinel-2 [@vaughan2024ch4net], MARS-S2L on Sentinel-2 and Landsat [@mateogarcia2025marss2l], MARS-Hyperspectral on EMIT, PRISMA and EnMAP [@ruzicka2025marshyperspectral], and MethaneSET [@contreras2026methaneset], which adds a WRF-LES plume bank and dual IMEO and Carbon Mapper masks on EMIT. Quantification has controlled releases, from single-blind tests of nine satellite systems [@sherwin2024singleblind] to a year-long blind test with hundreds of releases [@reuland2026blind], and learned estimators such as MetFluxNet that need neither a mask nor a wind [@ouerghi2025metfluxnet]. Persistence and annual totals have their own studies: detection-aware persistence from coincident aircraft and EMIT [@ayasse2024persistence], the duration of super-emitting events [@cusworth2026duration] and a global facility-level annualisation from GHGSat [@jervis2025global].

However, nothing connects these pieces into one evaluation. The detection labels come from matched filters and human review, so they are conditioned on a detector and a reviewer, and the true probability of detection cannot be measured on them alone. The controlled releases test a few sites under known conditions, not a basin. The persistence studies each use their own detection model and none is scored against a known truth. So nobody can say how an error at the retrieval carries into a facility's annual total, which stage is to blame, or whether an end-to-end model beats a staged pipeline.

We think the main problem is not a missing dataset but a missing objective and scope: a benchmark has to say which question it asks, of which transition, against which truth, for which decision. MethaneBench answers that for the whole chain, reusing what exists wherever it can.

**Running example.** A basin of 50 to 200 oil and gas facilities over one year. Each emits in episodes that start at random, last from hours to days, and carry rates from a heavy-tailed distribution between about 100 and 10,000 kg h⁻¹. An EMIT-like imaging spectrometer (60 m) and a Sentinel-2-like multispectral imager (20 m) look at the basin on their own schedules, under cloud part of the time. They see different parts of the distribution: the spectrometer the body of hundreds of kg h⁻¹, the multispectral imager only the tail above roughly a tonne per hour [@gorrono2023sentinel2], but far more often. The questions are the ones MARS is asked: is there a plume in this scene, how much is it emitting, which facility is it, how often does it emit, and what does each facility and the basin's point sources emit over the year.

(app-methanebench-landscape)=
## What exists, by stage

| Work | Retrieve | Detect | Quantify | Attribute | Persist, annual | Truth it rests on |
|---|---|---|---|---|---|---|
| MAG1C [@foote2020mag1c] | ● | | | | | spectrometer physics |
| STARCOP [@ruzicka2023starcop] | | ● | | | | human labels |
| CH4Net [@vaughan2024ch4net] | | ● | | | | human labels |
| MARS-S2L [@mateogarcia2025marss2l] | ○ | ● | ○ | ● | | operational labels, controlled releases |
| MARS-Hyperspectral [@ruzicka2025marshyperspectral] | | ● | | | | operational archive, full-granule false alarms |
| MethaneSET [@contreras2026methaneset] | ○ | ● | | | | WRF-LES plumes, dual-rater masks |
| Sentinel-2 potential [@gorrono2023sentinel2] | ● | ● | ● | | | simulated plumes in real scenes |
| MetFluxNet [@ouerghi2025metfluxnet] | | | ● | | | LES plumes, releases |
| Single-blind tests [@sherwin2024singleblind; @reuland2026blind] | | ● | ● | | | metered releases |
| OGIM [@omara2023ogim] | | | | ● | | infrastructure records |
| Ayasse et al. [@ayasse2024persistence] | | | | | ● | coincident aircraft |
| Cusworth et al. [@cusworth2026duration] | | | | | ● | repeated aerial surveys |
| Jervis et al. [@jervis2025global] | | | ○ | ● | ● | constellation statistics |
| **MethaneBench** | ● | ● | ● | (follow-up) | ● | known truth at every level, plus all of the above as anchors |

● primary, ○ partial. No row scores the transitions together, and none has a truth for persistence. Two benchmarks in neighbouring communities matter for naming and framing: GEO-Bench, a NeurIPS 2023 benchmark for Earth-monitoring foundation models [@lacoste2023geobench], and the MethaneBench plume labeller of the FETCH₄ project at the University of Washington ([alexjturner/MethaneBench_Labeler](https://github.com/alexjturner/MethaneBench_Labeler)). Both collide with names we use (see [Open decisions](#app-methanebench-gaps)).

(app-methanebench-reuse)=
## What we reuse instead of building

Most of the truth MethaneBench needs already exists somewhere. The benchmark's job is to put it on one ladder and score against it.

| Need | Existing asset | How it enters | Licence |
|---|---|---|---|
| A source process with realistic episodes | duration statistics [@cusworth2026duration]; persistence by sector [@jervis2025global] | calibrates $\mathcal{G}$ (episode length, on-fraction) | published results |
| An observing system with real cloud and coverage | MARS-S2L's per-image `observability` (clear, cloudy, bad retrieval, smoke, shadow, snow, out of swath) and cloud fraction | the empirical rung of $\mathcal{O}$; tests whether masking is independent of emission | CC BY-NC-SA 4.0 |
| Turbulent plumes above our own tiers | MethaneSET's WRF-LES bank (238,545 projected enhancements, 1,647 3D tracer cubes) | the top transport rung of the fraternal twin, ray-traced along real view geometry | CC BY-NC-SA 4.0 (dataset-level) |
| Real backgrounds | public EMIT L1B and Sentinel-2 L1C scenes; MethaneSET's confirmed plume-free EMIT granules | the hybrid rung (plumes injected into real scenes) | open |
| Metered truth | controlled releases [@sherwin2024singleblind; @reuland2026blind]; MARS-S2L's control-release split | the observed-intervention rung for detection and quantification | per release |
| Labels with more than one rater | MethaneSET's dual IMEO and Carbon Mapper masks on 721 EMIT granules | label error models need at least two raters | CC BY-NC-SA 4.0 |
| Infrastructure for attribution | OGIM [@omara2023ogim] | the reference for `atm.ch4.attribute` (a follow-up by scope, not by data) | CC BY 4.0 |

The licences split the archive in two. A **core** under CC BY 4.0 holds everything we generate (the nature run, the twins, the hybrid scenes built on open backgrounds), the scorer and OGIM-based references; **add-ons** under CC BY-NC-SA 4.0 hold whatever touches MethaneSET or MARS labels, shipped as adapters that rebuild them from the source datasets. Mixing them into one archive would make all of it share-alike and non-commercial.

(app-methanebench-position)=
## What MethaneBench adds

GeoBench owns the theory and the protocol (the cell, the card, the twin ladder, reference error models, the score families and the error budget); the Sources page owns the science. This page adds seven things:

1. **Two ladders, not one.** Point sources travel as objects (plumes, events, sources); basin methane travels as fields ([](#app-methanebench-ladders)).
2. **A forward model per level.** Four operators, each with its own noise, make the truth on the lower rungs ([](#app-methanebench-forward)).
3. **Detection with false alarms.** The persistence likelihood includes both misses and false alarms, and the benchmark makes static confounders part of the truth ([](#app-methanebench-detection)).
4. **Identifiability as a check, by direction.** Each card states which combinations of its unknowns the data can and cannot fix ([](#app-methanebench-identifiability)).
5. **Scores that match the rung.** Calibration checks where the model is right by construction, proper scores where it is not ([](#app-methanebench-scoring)).
6. **Contracts between cards, and shortcuts across them.** Staged pipelines and end-to-end models compete on the same test sets ([](#app-methanebench-cascade)).
7. **Resolving power.** The benchmark says how big a difference between two methods it can detect, and is sized to detect the ones that matter ([](#app-methanebench-power)).

(app-methanebench-ladders)=
## Two ladders

The [data levels](#lens-data-levels) were written for fields: L3 is a gap-free analysis, L4 a reanalysis from a dynamical model, L5 a derived product. That reading fits basin methane (TROPOMI-like columns gridded, then inverted for a flux field), but not a point source. A plume mask is not an analysis and an emission rate is not a reanalysis, which is why the Sources page currently labels the mask L2 → L3 and the emission rate L3 → L4, against the lens's own definitions.

So we propose two ladders that share their ends. Below L2 the data are the same radiances and the same retrieved enhancement. Above L2 the object chain is named by its objects, and the field chain keeps the level numbers. Both end at L5, the derived products a decision uses.

```{mermaid}
flowchart TB
  L1[L1 radiance] --> L2[L2 enhancement ± σ]
  L2 --> P[plume: mask, IME]
  P --> E[event: Q ± σ, one overpass]
  E --> S[source: episodes and events, attributed]
  S --> L5[L5 derived: persistence, wait time, annual total]
  L2 -. shortcut .-> E
  L1 -. shortcut .-> E
  L2 --> L3[L3 XCH₄ analysis]
  L3 --> L4[L4 flux field, reanalysis]
  L4 --> L5
```

| Level or object | Holds | Chain | Card into it |
|---|---|---|---|
| L1 | calibrated radiance, in sensor geometry | both | (read and calibrate) |
| L2 | per-pixel enhancement $\Delta\vect{y}$ with its error, with gaps | both | `atm.ch4.retrieve` |
| plume | a mask and its integrated mass enhancement (IME), one scene | object | `atm.ch4.grid` |
| event | an emission rate $Q$ and its uncertainty, one overpass | object | `atm.ch4.emission`, or a shortcut from L1 or L2 |
| source | events grouped into episodes and attributed to one place | object | `atm.ch4.attribute` (follow-up) |
| L3 | a gap-free $\mathrm{XCH_4}$ analysis on a grid | field | `atm.ch4.map` (follow-up) |
| L4 | a flux field constrained by the data through a transport model | field | `atm.ch4.flux` (follow-up) |
| L5 | persistence, wait time, annual totals, basin budgets | both | `atm.ch4.persistency`, `atm.ch4.inventory` |

- **The object names keep the data-levels lens intact.** The object chain is a side chain off L2 that rejoins at L5.
- **The chains meet twice.** At L5, where a basin budget adds the point sources and the diffuse field, and inside the field inversion, where attributed point sources can enter as known sources.
- **Reanalysis lives on the field chain.** As an L4 product it needs cards; GeoBench's loop, where reanalysis means rerunning the archive under a fixed version, is a different use of the word.

(app-methanebench-forward)=
## The forward side: one truth generator per level

Every card scores an inverse problem, and every inverse problem has a forward model behind it. We make that forward model explicit at each level, because it is what makes the synthetic truth on the lower rungs of the twin ladder.

Symbols: facilities are indexed by $j = 1, \dots, N_\text{src}$ and usable overpasses by $k = 1, \dots, N_\text{obs}$, at times $t_k$ within an accounting window of $T_\text{win}$ days. $Q_j(t) \in \mathbb{R}_{\ge 0}$ is the emission rate of facility $j$ at time $t$ (kg h⁻¹), zero when it is off. $\vect{u}_k \in \mathbb{R}^{D_u}$ are the scene inputs at overpass $k$ (wind, stability, surface, illumination and view geometry). $\Delta\vect{y}_k \in \mathbb{R}^{N_\Omega}$ is the enhancement on the $N_\Omega$ pixels of the scene, $\mat{J}_h(\vect{u}_k) \in \mathbb{R}^{N_\Omega \times 1}$ the footprint (the column enhancement per unit rate in each pixel), and $\gvect{\varepsilon}_k \in \mathbb{R}^{N_\Omega}$ the noise, with covariance $\gmat{\Sigma}_{\varepsilon} \in \mathbb{R}^{N_\Omega \times N_\Omega}$.

| Operator | Maps | Owns it today | Its noise | Status |
|---|---|---|---|---|
| $\mathcal{G}$, source process | a population to facilities with series $Q_j(t)$: a marked point process of episodes lasting hours to days | `plumax.population` (Tier V), calibrated on published durations and on-fractions | episodes are random and intermittent; $Q$ is heavy-tailed | landed |
| $\mathcal{O}$, observing system | orbit, swath, revisit, cloud, solar zenith, glint and tasking to the overpasses $t_k$ and their quality | pieces: `radiomax` `orbit_state`, `geoops` cloud masks; real per-image observability in MARS-S2L | cloud-mask errors, geolocation, partial cloud | **missing as an operator** |
| $\mathcal{F}$, transport | $Q_j(t_k)$ and $\vect{u}_k$ to a concentration field and its column enhancement | `plumax` Tiers I to IV; above them, the MethaneSET WRF-LES bank | turbulence, error in the wind product, overlapping plumes | landed; WRF-LES to ingest |
| $\mathcal{H}$, observation | the column enhancement plus the background to radiance, along the slant path | `radtrax`, `radiomax` | random (shot, read) and structured (stripes, PRNU, smile) | single slab, random noise only |

At Tier I the transport and the observation collapse into the linear model of the GeoBench running example, for every overpass that $\mathcal{O}$ lets through:

$$
\Delta\vect{y}_k = \mat{J}_h(\vect{u}_k) Q_j(t_k) + \gvect{\varepsilon}_k, \ \ \ \  \gvect{\varepsilon}_k \sim \mathcal{N}(\vect{0}, \gmat{\Sigma}_{\varepsilon}), \ \ \ \  t_k \in \mathcal{O}
$$

Intuitively, $\mathcal{G}$ decides when a facility is on and how strongly, $\mathcal{O}$ decides when anyone is looking and how well, and $\mathcal{F}$ and $\mathcal{H}$ decide what the looking returns. The higher tiers replace $\mat{J}_h$ with particles, an Eulerian solver, WRF-LES plumes or the coupled radiance model, and the fraternal twin replaces $\gvect{\varepsilon}_k$ with real residuals and structured noise.

- **Noise is everywhere, characterized or not.** What a method models becomes its stated uncertainty and is scored by coverage; what it does not model shows up as the gap between the identical and the fraternal twin. That gap is only honest if the truth comes from a higher tier than any method may use.
- **Name the tiers for what they are.** plumax's Tier III module is called `les_fvm`, but it is a finite-volume Eulerian solver driven by a prescribed wind, not a large-eddy simulation. The benchmark calls it Eulerian, and keeps "LES" for the WRF-LES bank.
- **The observation operator needs layers and a slant path.** radtrax's design notes measure a single slab at the surface's pressure misstating a band's optical depth by up to 19%, and a plume aloft seen off nadir lands on shifted pixels. The fraternal twin uses the layered model along the real view geometry; Sentinel-2's band 11, which also absorbs methane, is modelled rather than treated as a clean reference.
- **The observing system is more than a cloud mask.** Three mechanisms make looks depend on emissions or on time of day, and each is a variant of $\mathcal{O}$: tasked sensors are pointed where something was seen before, so looks are not independent of emission; sun-synchronous orbits sample the same hour every day, which aliases daytime venting and the daily wind cycle; and partial cloud degrades a scene rather than only removing it (dedicated sensors detected 92 to 100% of releases on clear days in the year-long blind test [@reuland2026blind]). MARS-S2L's observability labels give the empirical rung.
- **Episodes, not one-hour clusters.** Super-emitting events generally last at least two hours, and some persist for days [@cusworth2026duration]. Sightings belong to episodes, and the source process makes episodes; the persistence card sees the episode structure, not a deduplication window.
- **More than one source per scene.** Overlapping plumes from neighbouring facilities are a stress variant of $\mathcal{F}$, because an integrated mass enhancement over an unseparated mask attributes their sum to one source.

(app-methanebench-detection)=
## Observability, detection and false alarms

Four words get mixed up in methane monitoring, and we keep them apart because each belongs to a different part of the chain.

| Quantity | What it is | Depends on | Where it lives |
|---|---|---|---|
| **Noise** | the error each forward operator adds | each operator | all four operators |
| **Observability** | the probability $p_\text{obs}(t) \in [0, 1]$ that a usable overpass exists at time $t$ | the observing system only | $\mathcal{O}$ |
| **Detection** | $p_d(Q, \vect{u}) \in [0, 1]$, the probability that a plume of rate $Q$ in a scene $\vect{u}$ is detected, and $\alpha_j \in [0, 1]$, the probability that a usable scene of facility $j$ raises a detection when nothing is emitting | the observing system, the forward model, the detector and the site | measured on `atm.ch4.detect` and `atm.ch4.grid`, used by `atm.ch4.persistency` |
| **Identifiability** | whether the estimand is determined by the data at all, under this design | the whole design | a check on every card ([](#app-methanebench-identifiability)) |

False alarms are the main failure mode of operational detectors, so the persistence likelihood has to carry them. Let $z_{j,k} \in \{0, 1\}$ say whether facility $j$ is emitting at overpass $k$, $d_{j,k} \in \{0, 1\}$ whether a detection was recorded there, and $\psi_j \in [0, 1]$ the fraction of time it emits. Then, for every usable overpass,

$$
\mathbb{P}(d_{j,k} = 1 \mid z_{j,k} = 1, Q, \vect{u}_k) = p_d(Q, \vect{u}_k), \ \ \ \  \mathbb{P}(d_{j,k} = 1 \mid z_{j,k} = 0) = \alpha_j,
$$

so that, averaged over the rates and scenes, $\mathbb{P}(d_{j,k} = 1) = \psi_j \bar{p}_{d,j} + (1 - \psi_j) \alpha_j$, with $\bar{p}_{d,j} \in [0, 1]$ the facility's mean detection probability. This is the false-positive occupancy model of ecology [@royle2006occupancy; @miller2011occupancy], and the EMIT persistence model of Ayasse et al. already uses a true-negative rate for the same reason [@ayasse2024persistence]. An estimator that drops $\alpha_j$ converges to $\psi_j + (1 - \psi_j) \alpha_j / \bar{p}_{d,j}$, a bias that more overpasses never remove. Our sizing sketch puts it at +202.7% for a facility that emits 5% of the time, seen with $\bar{p}_d = 0.75$ by a detector with an 8% false-alarm rate, and at +12% for one that emits 10% of the time with a 1% false-alarm rate (`notebooks/background/methanebench_sizing.py`).

- **Static confounders are part of the truth.** Bright roofs, solar arrays and carbonate surfaces fire at the same coordinates on every look, so $\alpha_j$ is site-specific and impersonates a persistent emitter. The fraternal twin plants confounders at a subset of clean facilities.
- **Non-detections are data.** The persistence cards need every usable overpass, detected or not, which is why $\mathcal{O}$ feeds them directly.
- **Observability and detection are tested separately.** plumax's persistence model assumes masking is independent of emission (its assumption 4); with $\mathcal{O}$ explicit, the tasked variant breaks that assumption on purpose and a card can measure the damage.

(app-methanebench-identifiability)=
## Identifiability, by direction

A method will still return a confident answer when the data cannot pin the estimand down, so every card states which combinations of its unknowns are identifiable under its design. A single scalar is not enough: a prior-to-posterior divergence adds information over all directions and can be large while one direction is not constrained at all. So the check works by direction.

For a card with unknowns $\vect{x} \in \mathbb{R}^{D_x}$, a forward Jacobian $\mat{J}_h \in \mathbb{R}^{D_y \times D_x}$ at the truth, a prior covariance $\gmat{\Sigma}_x \in \mathbb{R}^{D_x \times D_x}$ and the noise covariance $\gmat{\Sigma}_{\varepsilon} \in \mathbb{R}^{D_y \times D_y}$, the prior-whitened Fisher information is

$$
\tilde{\mat{F}} = \gmat{\Sigma}_x^{1/2} \mat{J}_h^\top \gmat{\Sigma}_{\varepsilon}^{-1} \mat{J}_h \gmat{\Sigma}_x^{1/2} \in \mathbb{R}^{D_x \times D_x},
$$

symmetric, with eigenvalues $\lambda_i \ge 0$ and eigenvectors $\vect{v}_i \in \mathbb{R}^{D_x}$. The degrees of freedom for signal are $\sum_i \lambda_i / (1 + \lambda_i)$, and each $\vect{v}_i$ with $\lambda_i$ near zero names a combination the data cannot fix. The stack already computes the averaging kernel and the degrees of freedom (`argminax.diagnose`, `gaussx_infer.information_diagnostics`). For nonlinear cards the local check is followed by a global one: refit along a ladder of more information (higher signal-to-noise, more overpasses, a faster cadence) and watch each posterior variance. Identifiable directions contract towards zero; partly identifiable ones stall at a floor set by the prior.

The stack already knows three such directions, and each card that meets one states it:

- **Rate and wind.** From a single column map only $Q / U$ is identifiable, with $U$ the wind speed (m s⁻¹) ([cycle_quantification](#bg-cycle-quantification)).
- **Episode rate and duration.** From snapshots, the episode rate $\rho$ (day⁻¹) and the mean duration $\mu_\ell$ (day) enter only through $\Lambda_\text{on} = \rho \mu_\ell$ ([plumax persistency](#plumax-persistency)). A faster cadence is the rung that breaks the tie, which makes a geostationary-like observing system a useful counterfactual variant of $\mathcal{O}$.
- **On-fraction and false alarms.** From detection counts alone, $\psi_j$ and a site-specific $\alpha_j$ are fixed only through $\psi_j \bar{p}_{d,j} + (1 - \psi_j) \alpha_j$. The marks break the tie (false alarms carry rates from a nuisance distribution and are not aligned with the wind), and so does a subset of verified detections [@miller2011occupancy].

In the retrieval, the column and the path length enter as their product, and surface reflectance trades against the background transmittance; `atm.ch4.retrieve` states both.

(app-methanebench-scoring)=
## How each rung is scored

The twin ladder changes what a score can mean, so the score changes with the rung.

| Rung | The model is right by construction? | Scored with |
|---|---|---|
| Identical twin | yes | simulation-based calibration checking [@talts2018sbc], with data-dependent test quantities such as the joint likelihood and derived quantities such as annual totals [@modrak2025sbc]; randomized ranks for discrete unknowns and point masses (a detection, a source id, a rate of exactly zero) |
| Fraternal twin, hybrid | no, on purpose | proper scores (CRPS, log score, energy score), empirical coverage and sharpness; rank uniformity is expected to fail and is not the target |
| Observed intervention | no | the same proper scores on metered releases and blanks |
| Independent data | no | agreement within the reference's own error model |

Human labels are references with their own error model. A confusion matrix per rater needs at least two raters per scene [@dawid1979observer], which MethaneSET's dual IMEO and Carbon Mapper masks provide on EMIT; pixel masks call for a spatial consensus such as STAPLE [@warfield2004staple]. Neither can undo the selection that matched-filter screening applies before anyone labels a scene, so the probability of detection is measured on the twin ladder and the controlled releases, never on labels alone.

(app-methanebench-cascade)=
## The cascade, its contracts and its shortcuts

GeoBench scores a cascade by substituting the oracle at one stage at a time and reporting each stage's share of the end-to-end error. That only works if each card hands the next one something it can use, and the same thing whether it came from a method or from the oracle.

| From | To | What passes | Why |
|---|---|---|---|
| `atm.ch4.retrieve` | `atm.ch4.grid` | $\Delta\vect{y}_k$ with its error covariance (or a factor of it), in sensor geometry | the error must travel with the data |
| `atm.ch4.grid` | `atm.ch4.emission` | the mask and the IME, with the scene inputs $\vect{u}_k$ | the staged route |
| `atm.ch4.detect`, `atm.ch4.grid` | `atm.ch4.persistency` | per sensor, a detection curve $p_d(Q, \vect{u})$, a false-alarm rate $\alpha$ (per site where it is known) and the distribution of rates assigned to false alarms | both channels of the persistence likelihood |
| `atm.ch4.emission`, or a shortcut | `atm.ch4.persistency` | per event, either $N_{\mathcal{E}}$ posterior draws of $Q$ with the log prior they were drawn under and their effective sample size, or a log-likelihood on a standard grid of $\log Q$ | Bayesian and non-Bayesian methods both plug in |
| observing system ($\mathcal{O}$) | `atm.ch4.persistency` | every usable overpass per facility, with its quality, detected or not | non-detections are data |

- **Shortcuts compete with stages.** A model that goes straight from L2 (MetFluxNet [@ouerghi2025metfluxnet]) or from L1 (plumax's coupled Tier IV inversion) to an event is scored on the same test sets as the staged route, so the benchmark can say whether end-to-end learning beats modularity, and under which shift.
- **Two contracts for one quantity.** Importance reweighting of posterior draws collapses when an upstream prior is much lighter-tailed than the population's; the effective sample size is reported, and the likelihood grid is the fallback that works for any method.
- **Draws, not point estimates.** Every contract that carries an estimate carries a distribution over it, because the persistence and budget cards are only as calibrated as what they are fed.

(app-methanebench-cards)=
## The cards and their baselines

We keep the eleven Sources cards and add four; the observing system becomes a truth generator rather than a card. Each v1 card has at least one external baseline, so the benchmark does not only measure the stack against itself.

| Card | Transition | Physics baseline | External baselines | Amortized |
|---|---|---|---|---|
| `atm.ch4.retrieve` | L1 → L2 | matched filter; optimal estimation with the true model (oracle) | MAG1C [@foote2020mag1c]; the multi-band multi-pass retrieval for Sentinel-2 | a network from radiance to enhancement |
| **`atm.ch4.detect`** (new) | L1 or L2 → yes/no per scene | a likelihood-ratio test on the known footprint (oracle) | CH4Net [@vaughan2024ch4net], MARS-S2L [@mateogarcia2025marss2l], MARS-Hyperspectral [@ruzicka2025marshyperspectral] | the MARS detectors, ported |
| `atm.ch4.grid` | L2 → plume | thresholded matched filter | the same detectors' masks | learned masks |
| `atm.ch4.emission` | plume → event | IME; NUTS on the tier (oracle) | MetFluxNet as a shortcut [@ouerghi2025metfluxnet] | a regressor or a flow from the mask to $Q$ |
| `atm.ch4.persistency` | source → L5 | the thinned marked point process with false alarms, by NUTS (oracle) | naive snapshot averaging; the detection-aware model of Ayasse et al. [@ayasse2024persistence]; GHGSat-style annualisation [@jervis2025global] | simulation-based inference from the event record (open) |

- **Detection is scored on whole granules.** Chips cropped around plumes hide the class imbalance that dominates operations; `atm.ch4.detect` counts false alarms per area over full granules, as MARS-Hyperspectral does in operation, at a fixed reviewing budget.
- **The other new cards are follow-ups.** `atm.ch4.attribute` (event → source, against OGIM [@omara2023ogim]), `atm.ch4.map` (L2 → L3) and `atm.ch4.flux` (L3 → L4) are defined but not in v1.

The tracks a methane benchmark is usually asked for map onto GeoBench as follows: discovery (`atm.ch4.detect`, `atm.ch4.grid`), monitoring (`atm.ch4.persistency`), attribution (`atm.ch4.attribute`), quantification (`atm.ch4.emission`), persistency (`atm.ch4.persistency`, `atm.ch4.inventory`), reanalysis (the field chain), and labeling, which belongs to GeoBench's loop: it makes references and is not scored.

(app-methanebench-power)=
## Resolving power

A benchmark that cannot tell two methods apart is not measuring them. So every card reports the smallest difference between two methods it can resolve at its test-set size (a paired, block-bootstrapped interval on the contrast), and the test sets are sized before data is frozen so that the differences that matter are resolvable.

Annual totals are where this bites. Our sizing sketch simulates facilities that emit in episodes (0.05 per day, mean duration 1.5 days, median rate 300 kg h⁻¹) and estimates each facility's annual total from snapshots, with the emission rate known exactly and the detection curve known (`notebooks/background/methanebench_sizing.py`). With 15 usable EMIT-like looks a year, 54.6% of facility-years have no detection at all, and the relative error of the total is 154.6% for one facility, 51.4% for ten, 24.2% for fifty and 12.0% for two hundred. A Sentinel-2-like imager with 50 looks but a detection threshold near 1.8 t h⁻¹ does worse at these rates (328.1% for one facility, 23.5% for two hundred).

Two design rules for the benchmark follow from these numbers. First, a single facility's annual total is scored only by calibration (coverage and proper scores), never by its error, because the sampling floor alone exceeds any difference between retrievals. Second, the population totals that discriminate between methods need tens to hundreds of facilities, which is why the running example is a basin.

(app-methanebench-paper)=
## The first paper: NeurIPS Evaluations & Datasets

The target is the NeurIPS Evaluations & Datasets (E&D) track, which replaced Datasets & Benchmarks in 2026 and now treats evaluation itself as an object of study. MethaneBench is an evaluation methodology first: truth at every level, scores matched to the rung, cascade attribution, identifiability by direction and resolving power. The dataset is what lets other people run it. So the paper is framed as an end-to-end evaluation of methane monitoring, not as another plume-segmentation dataset.

**The claim.** Methane methods are evaluated one stage at a time against references made by the pipelines they are supposed to test. MethaneBench gives the first end-to-end evaluation from radiance to persistence and annual totals, with known truth at every level and the community's controlled releases and labels as anchors, so one can say how an error at the retrieval carries into a facility's annual total, which stage is to blame, and whether an end-to-end model beats a staged pipeline.

### What we deliver

| Deliverable | Priority | In v1 |
|---|---|---|
| Dataset | must | the nature run (sources, overpasses, plumes, radiances) on the identical, fraternal and hybrid rungs, with controlled releases and dual-rater labels as anchors; a CC BY 4.0 core and CC BY-NC-SA add-ons; Croissant with Responsible AI fields |
| Scorer | must | a standalone package (NumPy, xarray, Parquet or Zarr) that scores prediction files on disk, with no dependency on the rest of the stack |
| Results | must | the baselines above on every v1 card; twin-ladder gaps; cascade attribution; staged against shortcut; the accuracy and cost frontier |
| Open weights | should | the amortized baselines and the ported MARS detectors |
| App | nice | a leaderboard page and a data browser only |

### The figures that make the case

1. **False alarms bias persistence** (the occupancy bias, by on-fraction and false-alarm rate, and its correction).
2. **Sensors see different parts of the distribution** (detection curves of the two sensors against the population of rates).
3. **Resolving power** (error of annual totals against the number of facilities).
4. **Where the error comes from** (cascade attribution by oracle substitution, staged and shortcut).
5. **What the twin ladder reveals** (identical, fraternal, hybrid and releases for the same methods).

### Scope of v1

- **Cards.** `atm.ch4.retrieve` → `atm.ch4.detect` and `atm.ch4.grid` → `atm.ch4.emission` (plus shortcuts) → `atm.ch4.persistency` on a basin population.
- **Truth generators.** $\mathcal{G}$ (plumax Tier V, calibrated on published durations), $\mathcal{O}$ (new, with the empirical MARS-S2L rung), $\mathcal{F}$ at Tiers I and III with the WRF-LES bank on top, and $\mathcal{H}$ layered, along the slant path, with structured noise.
- **Sensors.** One imaging spectrometer and one multispectral imager (EMIT-like and Sentinel-2-like), so both detection regimes are in.

### Follow-ups

Each of these is a paper of its own, and none blocks v1.

1. The field chain: `atm.ch4.map`, `atm.ch4.flux` and basin budgets that add the field and the point sources.
2. Attribution, scored against OGIM; the data exists, and it is out of v1 by scope alone.
3. The forcing and emulation cards (wind, stability, dispersion, RTM emulators).
4. Tiers II and IV, and new LES beyond the WRF-LES bank.
5. More observing systems: tasked sensors, and a geostationary-like cadence as the rung that separates episode rate from duration.
6. The app beyond a leaderboard, and other gases (NO₂, SO₂) on the same Sources suite.
7. A theory paper on GeoBench once a second domain (sea surface height, as in OceanBench [@johnson2023oceanbench]) runs on the same evaluation code.

### What the track asks for, and how we meet it

- **Data and code are final at submission.** In 2026 they were not supplementary material, so the data freeze is a hard milestone.
- **Croissant with Responsible AI metadata.** Written as the archive is built, not after.
- **Double-blind by default.** The stack's repositories are public, so the submission needs an anonymized repository and dataset with no stack-specific names or issue references. Until then MethaneBench lives in [geobench](https://github.com/jejjohnson/geobench) (decided 11 Dec 2026): its cards under `suites/sources/` and its scorer under `scorer/`, which imports nothing from the stack, so the anonymized repository is a copy of the scorer, the card files and the frozen data.
- **A team.** In 2026, 25.8% of E&D submissions were accepted and single-author papers had the lowest acceptance rate (7%). Each v1 card gets an owner: the WRF-LES and controlled-release anchors, the external detection and quantification baselines, the persistence baselines, and the dataset and its metadata.
- **Our own prose and checked references.** The manuscript is written by its authors, and every reference is checked against its publisher's record before submission.

### Plan

The 2027 call is not out, so the dates assume a deadline in early May, as in 2026.

| Milestone | By | Holds |
|---|---|---|
| M0 framework frozen | 31 Dec 2026 | the name; the v1 cards, contracts and shortcuts; the false-alarm likelihood and the identifiability check; the licence split; co-authors and card owners |
| (schema frozen) | 15 Jan 2027 | the card schema and the prediction-file format; data generation starts on it |
| M1 scorer | 31 Jan 2027 | the standalone scorer: detection (POD, false alarms per area), proper scores, coverage, SBC with randomized ranks, contrasts and resolving power |
| M2 data v1 frozen | 28 Feb 2027 | the nature run with $\mathcal{O}$, structured noise and the WRF-LES rung, the hybrid scenes, the anchors, Croissant; sized by the resolving-power check |
| M3 baselines | 31 Mar 2027 | every baseline in the table above; open weights |
| M4 results frozen | 15 Apr 2027 | the five figures; contrasts, twin-ladder gaps, cascade attribution |
| Submission | early May 2027 | the paper, final data and code, the leaderboard page; the anonymized repository, copied from geobench |

The data is generated once, from pinned commits of plumax and radtrax, and the scorer reads files, so the stack's ongoing reorganisation does not sit on the critical path. If anything slips, we cut the emulator rungs first, then `atm.ch4.detect`, and keep `atm.ch4.persistency`, the hybrid scenes and the controlled releases. If February slips badly, the fallback is to publish the full physics study in a geoscience journal (AMT or ESSD) and bring a smaller, fully anchored benchmark to NeurIPS.

### Risks

- **Licensing.** The core must stay CC BY 4.0; anything built from MethaneSET or MARS labels goes in share-alike add-ons rebuilt by adapters. UNEP's data policy has to confirm this by M0.
- **Realism.** Reviewers will distrust synthetic-only results. The hybrid scenes, the WRF-LES rung and the controlled releases are the defence.
- **Schedule.** M0 falls over the holidays and the observing-system operator does not exist yet. The scorer is decoupled from the stack for this reason.

(app-methanebench-gaps)=
## Gaps

### Where it doesn't fit

- **[1]** **The level labels contradict the lens.** **Proposed:** The two ladders above; relabel the object cards by their objects and keep L3 and L4 for the field chain.
- **[2]** **No operator for the observing system.** `radiomax` has orbits, `geoops` has cloud masks and MARS-S2L has real per-image observability, but nothing turns them into a schedule of usable overpasses. **Proposed:** An observing-system operator in `radiomax`, with tasked, sun-synchronous and partial-cloud variants and an empirical rung from MARS-S2L.
- **[3]** **The persistence model has no false-alarm channel.** plumax's persistence note thins by detection only. **Proposed:** The false-positive occupancy likelihood above, in `plumax.population`, with site-specific false-alarm rates and marks.
- **[4]** **Detection has no scene-level card and no scorers.** **Proposed:** `atm.ch4.detect` on full granules, with POD and false alarms per area in the scorer.
- **[5]** **Tier III is called LES.** **Proposed:** Rename `les_fvm` for what it is (an Eulerian solver with a prescribed wind) and keep LES for real large-eddy simulations.
- **[6]** **One slab, nadir only, random noise.** **Proposed:** radtrax's layered v0 along the slant path, with structured noise (Sources gap 5).
- **[7]** **Identifiability is a scalar.** **Proposed:** The whitened Fisher eigen-analysis and the contraction ladder as a field on every card.
- **[8]** **The contracts lock out end-to-end methods.** **Proposed:** Shortcut tracks from L1 and L2 to the event, and a likelihood-grid contract beside posterior draws.
- **[9]** **No LES truth and no real catalogue.** **Proposed:** Ingest the MethaneSET WRF-LES bank and the MARS-S2L and MARS-Hyperspectral archives; new LES is a follow-up.
- **[10]** **No episode model.** **Proposed:** Episodes in the source process and the contract, replacing the one-hour clustering of the first version.
- **[11]** **No multi-source scenes.** **Proposed:** An overlapping-plume variant of $\mathcal{F}$.
- **[12]** **Two designs of the bench.** **Proposed:** Cards are the unit of the framework and a scenario becomes the cases of a card; the scorer the paper ships is standalone.

### Open decisions

- **The name.** "MethaneBench" is already the name of the FETCH₄ plume labeller at the University of Washington. Either rename (the benchmark's identity is the chain from radiance to annual totals) or coordinate with that group.
- **GeoBench in the paper.** GEO-Bench is an established NeurIPS benchmark [@lacoste2023geobench], so the paper does not use the GeoBench name or its general framework; it uses only what methane needs (the twin ladder, contracts, scores by rung). GeoBench stays the internal name until a second domain runs on it.
- **The fallback.** Whether to split the full physics study into a journal paper if February slips.

:::{admonition} Sources and status
:class: dropdown
The first version (10 December 2026) followed [GeoBench](#lens-geobench) and the [Sources](#app-sources) page. This revision, the same day, integrates an external critical review of it: the false-alarm channel, the population running example, identifiability by direction, scores by rung, shortcut tracks and the likelihood-grid contract, the observing-system variants, episodes, the reuse of existing datasets, the licence split, external baselines, the standalone scorer and the naming collisions. The review's two numerical claims (the false-alarm bias and the power floor for annual totals) were reproduced independently in `notebooks/background/methanebench_sizing.py`, whose output is `docs/images/background_methanebench_sizing/results.json`. Every reference was checked against its publisher's record or arXiv on 10 December 2026; the volume and pages of the Nature blind test were not available and are left out. Items the review raised that were not verified here, and are therefore not cited: ESA's MEDUSA validation protocol, a 2026 study of three-dimensional parallax in Sentinel-2 plumes, and a 2025 study of overlapping plumes; they are worth checking. The MARS-S2L observability labels, the MethaneSET contents and the licences were read from the datasets' Hugging Face pages, and the OGIM licence from its Earth Engine catalogue entry. Track requirements from the [NeurIPS 2026 E&D call](https://neurips.cc/Conferences/2026/CallForEvaluationsDatasets), its [FAQ](https://neurips.cc/Conferences/2026/EvaluationsDatasetsFAQ), the [RAI metadata post](https://blog.neurips.cc/2026/05/04/responsible-ai-metadata-requirements-for-the-evaluations-and-datasets-track-neurips-2026/) and the [2026 reflections post](https://blog.neurips.cc/2026/12/04/reflections-on-the-neurips-2026-evaluations-datasets-track/).
:::
