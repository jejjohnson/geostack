---
title: "MethaneBench"
subtitle: "GeoStack · application · design · 10 December 2026"
short_title: "MethaneBench"
description: "MethaneBench is the Sources suite of GeoBench, made concrete for methane: two ladders of data from radiance to persistence and basin budgets, a forward model at every level that makes the truth, one card per transition, and the contracts that pass between the cards. This page fixes the framework before anything is built and lists what the stack still lacks."
label: "app-methanebench"
date: "2026-12-10"
---

+++ {"part": "abstract"}

MethaneBench is the [Sources](#app-sources) suite of [GeoBench](#lens-geobench), made concrete for methane: two ladders of data from radiance to persistence and basin budgets, a forward model at every level that makes the truth, one card per transition, and the contracts that pass between the cards. This page fixes the framework before anything is built and lists what the stack still lacks.

+++

(app-methanebench-problem)=
## The problem: benchmarks that stop at detection

Satellite methane monitoring is a chain. An imaging spectrometer or a multispectral imager records radiance, a retrieval turns it into a column enhancement, a detector finds the plume, a mass balance or an inversion turns the plume into an emission rate, the plume is linked to a facility, and repeated looks at the same facility say how often it emits and how much it emits over a year. Operational systems such as UNEP's MARS run this whole chain, and the decisions they serve (notify an operator, close a leak, update an inventory) sit at the end of it, not at the start.

However, the methane benchmarks we have today stop at the start. STARCOP [@ruzicka2023starcop] and MethaneSET [@aybar2026methaneset] release scenes with plume masks, and the newer multi-sensor datasets do the same, so what gets scored is detection and segmentation. The masks come from matched filters and human review (MARS and Carbon Mapper), which means the labels are conditioned on a detector and a reviewer; a plume that neither of them saw is not in the data, so the true probability of detection cannot be measured on these labels alone. Quantification is validated separately, by single-blind controlled releases [@sherwin2024singleblind], and attribution, persistence and basin budgets have no benchmark at all. So each stage is tested, if at all, against a different reference, under different conditions, and nobody can say how an error at the retrieval carries into the yearly total of a facility.

We think the main problem is not a missing dataset but a missing objective and scope. A benchmark has to say which question it asks, of which transition, against which truth, for which decision. GeoBench already gives that structure for the whole stack; this page applies it to methane end to end.

**Running example.** One facility emits intermittently over a year: episodes start at random, last hours to days, and carry a rate $Q$ of a few hundred kg h⁻¹. An EMIT-like imager (60 m, SWIR) and a Sentinel-2-like imager (20 m, two SWIR bands) pass over it on their own schedules, under cloud part of the time. The questions are the ones MARS is asked: is there a plume in this scene, how much is it emitting, which facility is it, how often does it emit, and what does the basin emit in total.

(app-methanebench-position)=
## What MethaneBench adds to GeoBench

GeoBench owns the theory and the protocol, and this page does not repeat them: the four primitives and four activities, the cell (level × tier × rung × variant), the card as a frozen protocol, the twin ladder of truths, reference error models with their noise floors, the five families of scores and the error budget. The Sources page owns the science: the transport tiers, the retrieval front end, the persistence model and the eleven cards.

MethaneBench adds five things on top of them:

1. **Two ladders, not one.** Point sources travel as objects (plumes, events, sources); basin methane travels as fields. Both start at L2 and both end at L5 ([](#app-methanebench-ladders)).
2. **A forward model per level.** The truth generator, a single field on a GeoBench card, is broken into four operators, one per transition, each with its own noise ([](#app-methanebench-forward)).
3. **Four quantities kept apart.** Noise, observability, probability of detection and identifiability are four different things, and each has one home ([](#app-methanebench-four)).
4. **Contracts between cards.** What one card hands to the next (posterior draws, detection curves, the times a source was seen and not seen), so the cascade can be scored stage by stage ([](#app-methanebench-cascade)).
5. **The missing cards.** Scene-level detection, attribution, the field chain and the observing system itself ([](#app-methanebench-cards)).

(app-methanebench-ladders)=
## Two ladders

The [data levels](#lens-data-levels) were written for fields: L3 is a gap-free analysis, L4 a reanalysis from a dynamical model, L5 a derived product. That reading fits basin methane (TROPOMI-like columns gridded, then inverted for a flux field), but it does not fit a point source. A plume mask is not an analysis and an emission rate is not a reanalysis, which is why the Sources page currently labels the mask L2 → L3 and the emission rate L3 → L4, against the lens's own definitions.

So we propose two ladders that share their ends. Below L2 the data are the same radiances and the same retrieved enhancement. Above L2 the object chain is named by its objects rather than by a level number, and the field chain keeps the level numbers. Both end at L5, the derived products a decision uses.

```{mermaid}
flowchart TB
  L1[L1 radiance] --> L2[L2 enhancement ± σ]
  L2 --> P[plume: mask, IME]
  P --> E[event: Q ± σ, one overpass]
  E --> S[source: attributed series of events]
  S --> L5[L5 derived: persistence, wait time, budget]
  L2 --> L3[L3 XCH₄ analysis]
  L3 --> L4[L4 flux field, reanalysis]
  L4 --> L5
```

| Level or object | Holds | Chain | Card into it |
|---|---|---|---|
| L1 | calibrated radiance, in sensor geometry | both | (read and calibrate) |
| L2 | per-pixel enhancement $\Delta\vect{y}$ with its error, with gaps | both | `atm.ch4.retrieve` |
| plume | a mask and its integrated mass enhancement (IME), one scene | object | `atm.ch4.grid` |
| event | a plume with its emission rate $Q$ and uncertainty, one overpass | object | `atm.ch4.emission` |
| source | events attributed to one place (and facility), a series in time | object | `atm.ch4.attribute` (proposed) |
| L3 | a gap-free $\mathrm{XCH_4}$ analysis on a grid | field | `atm.ch4.map` (proposed) |
| L4 | a flux field constrained by the data through a transport model | field | `atm.ch4.flux` (proposed) |
| L5 | persistence, wait time, yearly totals, basin budgets | both | `atm.ch4.persistency`, `atm.ch4.inventory` |

- **The object names keep the data-levels lens intact.** Nothing in the lens changes; the object chain is a side chain off L2 that rejoins at L5.
- **The chains meet twice.** At L5, where a basin budget adds the point sources and the diffuse field, and inside the field inversion, where the attributed point sources can enter as known sources rather than as part of the field.
- **Reanalysis lives on the field chain.** As a product, an L4 flux field needs cards like any other transition. GeoBench's loop, where reanalysis means rerunning the archive under a fixed version, is a different use of the word and stays where it is.

(app-methanebench-forward)=
## The forward side: one truth generator per level

Every card scores an inverse problem, and every inverse problem has a forward model behind it. We make that forward model explicit at each level, because it is the same model that makes the synthetic truth on the lower rungs of the twin ladder. Four operators take the truth from a population of sources down to a radiance.

Symbols: sources are indexed by $j = 1, \dots, N_\text{src}$ and overpasses by $k = 1, \dots, N_\text{obs}$, at times $t_k$ within an accounting window of $T_\text{win}$ days. $Q_j(t) \in \mathbb{R}_{\ge 0}$ is the emission rate of source $j$ at time $t$ (kg h⁻¹), zero when it is off. $\vect{u}_k \in \mathbb{R}^{D_u}$ are the scene inputs at overpass $k$ (wind speed, stability, surface, illumination). $\Delta\vect{y}_k \in \mathbb{R}^{N_\Omega}$ is the enhancement on the $N_\Omega$ pixels of the scene, $\mat{J}_h(\vect{u}_k) \in \mathbb{R}^{N_\Omega \times 1}$ the footprint (the column enhancement per unit rate in each pixel), and $\gvect{\varepsilon}_k \in \mathbb{R}^{N_\Omega}$ the noise, with covariance $\gmat{\Sigma}_{\varepsilon} \in \mathbb{R}^{N_\Omega \times N_\Omega}$.

| Operator | Maps | Owns it today | Its noise | Status |
|---|---|---|---|---|
| $\mathcal{G}$, source process | a population (or an inventory) to sources $j$ with series $Q_j(t)$: a marked point process of episodes | `plumax.population` (Tier V), on `pyrox-xtreme` | episodes are random and intermittent; $Q$ is heavy-tailed | landed |
| $\mathcal{O}$, observing system | orbit, swath, revisit, cloud, solar zenith and glint to the overpass times $t_k$ that give a usable scene | pieces only: `radiomax` `orbit_state`, `geoops` cloud masks | cloud-mask errors, geolocation | **missing** |
| $\mathcal{F}$, transport | $Q_j(t_k)$ and $\vect{u}_k$ to a concentration field and its column enhancement | `plumax` Tiers I to IV, `tracerax` | turbulence, error in the wind product | landed |
| $\mathcal{H}$, observation | the column enhancement plus the background to radiance | `radtrax`, `radiomax` | random (shot, read) and structured (stripes, PRNU, smile) | random only |

At Tier I the transport and the observation collapse into the linear model of the GeoBench running example, for every overpass that $\mathcal{O}$ lets through:

$$
\Delta\vect{y}_k = \mat{J}_h(\vect{u}_k) Q_j(t_k) + \gvect{\varepsilon}_k, \ \ \ \  \gvect{\varepsilon}_k \sim \mathcal{N}(\vect{0}, \gmat{\Sigma}_{\varepsilon}), \ \ \ \  t_k \in \mathcal{O}
$$

Intuitively, $\mathcal{G}$ decides when a source is on and how strongly, $\mathcal{O}$ decides when anyone is looking, and $\mathcal{F}$ and $\mathcal{H}$ decide what the looking returns. The higher tiers replace $\mat{J}_h$ with particles, an Eulerian solver or the coupled radiance model, and the fraternal twin replaces $\gvect{\varepsilon}_k$ with a bank of real residuals.

- **Noise is everywhere, characterized or not.** Each of the four operators adds its own error. What a method models becomes its stated uncertainty and is scored by coverage; what it does not model shows up as the gap between the identical and the fraternal twin. That gap is only honest if the truth is made by a higher tier, with structured noise the method does not assume.
- **$\mathcal{O}$ is the missing operator.** Without it a nature run has no realistic schedule of looks, so the persistence cards have no synthetic truth that matches a real sensor, and the predicted persistence of each sensor (Sources gap 6) cannot be checked.

(app-methanebench-four)=
## Four quantities to keep apart

Four words get mixed up in methane monitoring, and we keep them apart because each belongs to a different part of the chain.

| Quantity | What it is | Depends on | Where it lives |
|---|---|---|---|
| **Noise** | the error each forward operator adds | each operator | all four operators; a method's $\gmat{\Sigma}_{\varepsilon}$ is its own model of it |
| **Observability** | the probability $p_\text{obs}(t) \in [0, 1]$ that a usable overpass exists at time $t$ | the observing system only | $\mathcal{O}$ |
| **Probability of detection** | $p_d(Q, \vect{u}) \in [0, 1]$, the probability that a plume of rate $Q$ in a scene $\vect{u}$ is detected, given that it was observed | the observing system, the forward model and the detector | measured on `atm.ch4.grid` and the proposed `atm.ch4.detect`, used by `atm.ch4.persistency` |
| **Identifiability** | whether the estimand is determined by the data at all, under this design | the whole design: forward model, observing system and question | a check on every card |

Observability and detection multiply into the thinning that the persistence model needs. A source that is on at time $t$ with rate $Q$ is recorded only if someone looks and the detector fires:

$$
\mathbb{P}(\text{recorded} \mid \text{on at } t, Q, \vect{u}) = p_\text{obs}(t) p_d(Q, \vect{u}), \ \ \ \  \mathbb{P}(\text{missed} \mid \text{on at } t, Q, \vect{u}) = 1 - p_\text{obs}(t) p_d(Q, \vect{u})
$$

This is what lets the persistence model tell "off" from "on but missed", and it is why the persistence cards need the non-detections (overpasses with a usable scene and no plume) as much as the detections. The plumax persistence model already assumes that masking is independent of emission (its assumption 4); making $\mathcal{O}$ explicit is what lets a card test that assumption instead of inheriting it.

Identifiability is the one that is easiest to forget, because a method will still return a confident answer when the data cannot pin the estimand down. The stack already knows two cases. From a single column map only the ratio $Q / U$ is identifiable, with $U$ the wind speed (m s⁻¹), so the wind's error passes straight into $Q$ ([cycle_quantification](#bg-cycle-quantification)). From snapshots the episode rate $\rho$ (day⁻¹) and the mean episode duration $\mu_\ell$ (day) enter only through their product $\Lambda_\text{on} = \rho \mu_\ell$, so frequent short episodes and rare long ones fit the same data ([plumax persistency](#plumax-persistency)). We propose adding identifiability to GeoBench's list of [when a question can be benchmarked](#lens-geobench-when-a-question-can-be-benchmarked), beside "resolvable at the data's scale": each card states whether its estimand is identifiable under its design, partly identifiable (and through which combination), or not, checked locally by the Fisher information through the differentiable chain (as the radtrax SNR budget does for the column) and globally by the divergence from prior to posterior, $\mathrm{KL}[p(\psi \mid \vect{y}) \Vert p(\psi)]$, which the GeoBench reports already plan to compute.

(app-methanebench-cascade)=
## The cascade and its contracts

GeoBench scores a cascade by substituting the oracle at one stage at a time and reporting each stage's share of the end-to-end error. That only works if each card hands the next one something it can actually use, and the same thing whether it came from a method or from the oracle. These are the contracts we fix for MethaneBench.

| From | To | What passes | Why |
|---|---|---|---|
| `atm.ch4.retrieve` | `atm.ch4.grid`, `atm.ch4.map` | $\Delta\vect{y}_k$ with its error covariance (or a factor of it), in sensor geometry | gridding before retrieving loses information; the error must travel with the data |
| `atm.ch4.grid` | `atm.ch4.emission` | the mask and the IME, with the scene inputs $\vect{u}_k$ | the emission card must not redo detection |
| `atm.ch4.grid`, `atm.ch4.detect` | `atm.ch4.persistency`, `atm.ch4.inventory` | a detection curve $p_d(Q, \vect{u})$ per sensor, calibrated on the twin ladder | the thinning in the persistence likelihood |
| `atm.ch4.emission` | `atm.ch4.attribute`, `atm.ch4.persistency` | $N_{\mathcal{E}}$ posterior draws of $Q$ per event, with the log prior they were drawn under | the persistence likelihood reweights the draws by its own prior |
| observing system ($\mathcal{O}$) | `atm.ch4.persistency` | every usable overpass time per source, detected or not | non-detections are data |
| `atm.ch4.attribute` | `atm.ch4.persistency`, `atm.ch4.flux` | a source id per event, with a calibrated confidence | events of one source share a state; attributed sources can enter the field inversion as known |
| `atm.ch4.flux` | `atm.ch4.inventory` | the posterior flux field on its grid | the basin budget adds the field and the point sources once each |

- **Draws, not point estimates.** Every contract that carries an estimate carries a distribution over it, because the persistence and budget cards are only as calibrated as what they are fed.
- **Repeat sightings break independence.** One leak seen twice in an hour is one event, not two. Until the shared per-source state lands (Sources gap 8), the contract clusters near-coincident sightings before they reach persistence.

(app-methanebench-cards)=
## The cards, by activity

We keep the eleven Sources cards as they are and add four, and the observing system becomes a truth generator rather than a card.

| Card | Transition | Primitive | Activity | Reference | Status |
|---|---|---|---|---|---|
| `atm.met.wind`, `atm.met.stability`, `atm.turb.dispersion` | forcing | state estimation | analysis | LES truth; anemometers at release sites | Sources cards |
| `atm.rtm.forward`, `atm.rtm.emulate`, `atm.disp.emulate` | state → L1; parameters → state | emulation | all four, as cheaper forward models | the simulator, on outputs and Jacobians | Sources cards |
| `atm.ch4.retrieve` | L1 → L2 | state estimation | all four | injected plumes; overlap with other L2 products | Sources card |
| **`atm.ch4.detect`** | L1 or L2 → yes/no per scene | state estimation (a discrete state) | discovery | empty and leaking scenes on the twin ladder; labels with a confusion matrix | **proposed** |
| `atm.ch4.grid` | L2 → plume | state estimation | discovery | a known footprint; controlled releases | Sources card |
| `atm.ch4.emission` | plume → event | state estimation | analysis | the simulated $Q$; metered releases | Sources card, the first to build |
| **`atm.ch4.attribute`** | event → source | state estimation of a link | attribution | simulated sources among real infrastructure; reviewed links | **proposed** |
| `atm.ch4.persistency` | source → L5 | forecasting | monitoring | a known $(\rho, p(Q), p_d)$, thinned by $\mathcal{O}$; repeat overpasses of monitored facilities | Sources card |
| `atm.ch4.inventory` | source, L4 → L5 | state estimation | analysis | synthetic basins with known totals; bottom-up inventories | Sources card |
| **`atm.ch4.map`** | L2 → L3 | interpolation | monitoring, analysis | withheld soundings | **proposed** |
| **`atm.ch4.flux`** | L3 → L4 | state estimation | analysis | a known flux field through a transport model; inventories | **proposed** |

Discovery is not the same question as segmentation. `atm.ch4.grid` asks for the mask of a plume we know is there; `atm.ch4.detect` asks whether there is a plume at all, over many scenes most of which are empty, and scores the probability of detection against the false alarms per area at a fixed reviewing budget. The geobench scenario `empty_and_leaking_scenes_v1` already measures both rates; it needs a card and scorers.

### The seven tracks, mapped

The tracks a methane benchmark is usually asked for (discovery, labeling, monitoring, attribution, quantification, persistency, reanalysis) are a mix of GeoBench activities, primitives and its loop. Mapped onto the framework:

| Track | In GeoBench | Cards |
|---|---|---|
| Discovery | activity | `atm.ch4.detect`, `atm.ch4.grid` |
| Labeling | the loop: makes references, is not scored | labels enter as references with an annotator confusion matrix [@dawid1979observer] |
| Monitoring | activity | `atm.ch4.persistency`, `atm.ch4.map` |
| Attribution | activity | `atm.ch4.attribute` |
| Quantification | analysis, state estimation | `atm.ch4.emission` |
| Persistency | monitoring (forecasting) and analysis (totals) | `atm.ch4.persistency`, `atm.ch4.inventory` |
| Reanalysis | the loop (a rerun under a contract) and, as an L4 product, the field chain | `atm.ch4.flux` |

(app-methanebench-cycle)=
## The modelling cycle on each card

We climb each card with the six steps of the cycle (model, inference as the oracle, emulator, inference on the emulator, amortized, improve), and not every rung makes sense everywhere. A cheap model skips the emulator rungs, as Tier I does for the emission card.

| Card | Rung 1 model | Rung 2 oracle | Rungs 3, 4 emulator | Rung 5 amortized |
|---|---|---|---|---|
| `atm.ch4.retrieve` | radtrax forward | optimal estimation with the true forward model | `atm.rtm.emulate` inside the retrieval | a network from radiance to enhancement |
| `atm.ch4.detect`, `atm.ch4.grid` | the forward chain | a likelihood-ratio test on the known footprint | none | learned detectors and masks (geonnax, the MARS detectors) |
| `atm.ch4.emission` | plumax Tiers I to IV | NUTS on the tier | `atm.disp.emulate` footprints | a regressor or a flow from the mask to $Q$ |
| `atm.ch4.persistency` | plumax Tier V | NUTS on the thinned marked point process | none yet | simulation-based inference from the event record (open) |
| `atm.ch4.flux` | a transport model with footprints | 4D-Var or an ensemble smoother (vardax, filterax) | a footprint emulator | a network from columns to flux (open) |

The scores follow GeoBench: the five families plus cost, reported as paired contrasts with block-bootstrap intervals, skill against a floor and a bar, and the accuracy and cost of each method placed on one frontier. An amortized method is only compared with the oracle once its coverage is scored, since a point error alone flatters it.

(app-methanebench-paper)=
## The first paper: NeurIPS Evaluations & Datasets

The target is the NeurIPS Evaluations & Datasets (E&D) track, which replaced Datasets & Benchmarks in 2026 and now treats evaluation itself as an object of study. That suits MethaneBench well, because its main contribution is a way of evaluating (truth at every level, the twin ladder, cascade attribution), and the dataset is what makes that evaluation something other people can run. So the paper leads with the evaluation and presents the data as the resource that carries it.

**The claim.** Methane methods are evaluated one stage at a time against references made by the pipelines they are supposed to test. MethaneBench gives the first end-to-end evaluation from radiance to persistence, with known truth at every level, so one can say how an error at the retrieval carries into a facility's yearly total, and which stage is to blame.

### What we deliver

| Deliverable | Priority | In v1 |
|---|---|---|
| Dataset | must | the nature run (sources, overpass schedules, plumes, radiances) on the identical, fraternal and hybrid rungs, with real anchors (controlled releases, labels with confusion matrices); Croissant metadata with Responsible AI fields |
| Framework | must | the cards of the object chain, their contracts and scorers, on the GeoBench engine |
| Results | must | rungs 1, 2 and 5 on every v1 card; twin-ladder gaps; cascade attribution; the accuracy and cost frontier |
| Open weights | should | the amortized baselines and the ported MARS detectors |
| App | nice | a leaderboard page and a data browser only |

### Scope of v1

- **Cards.** The object chain only: `atm.ch4.retrieve` → `atm.ch4.detect` and `atm.ch4.grid` → `atm.ch4.emission` → `atm.ch4.persistency`. This is the part no existing benchmark covers, and persistency with non-detections is something only this framework can score.
- **Truth generators.** $\mathcal{G}$ (plumax Tier V), $\mathcal{O}$ (new), $\mathcal{F}$ at Tiers I and III, and $\mathcal{H}$ with structured noise. Tier III against Tier I is the fraternal twin.
- **Sensors.** One imaging spectrometer and one multispectral imager (EMIT-like and Sentinel-2-like), so both detection regimes are in.
- **Rungs.** The physics baseline, the oracle and an amortized method on every card; the emulator rungs only where they feed an amortized baseline.

### Follow-ups

Each of these is a paper of its own, and none blocks v1.

1. The field chain: `atm.ch4.map`, `atm.ch4.flux` and basin budgets that add the field and the point sources.
2. Attribution, once an infrastructure layer can be released.
3. The forcing and emulation cards (wind, stability, dispersion, RTM emulators).
4. Tiers II and IV, with LES as the top of the twin ladder.
5. The app beyond a leaderboard.
6. Other gases (NO₂, SO₂) on the same Sources suite.

### What the track asks for

- **Data and code are final at submission.** In 2026 they were not supplementary material and had to be submitted in final form with the paper (6 May 2026), so the data freeze is a hard milestone, not a polish step.
- **Croissant with Responsible AI metadata.** Mandatory for dataset submissions since 2026.
- **Double-blind by default.** Public `jejjohnson` repositories and MARS data make anonymity awkward. We either submit anonymized mirrors of the code and data or argue for single-blind early, on the grounds the FAQ allows.
- **A team.** In 2026, 25.8% of E&D submissions were accepted and single-author papers had the lowest acceptance rate (7%). One owner per v1 card is a natural way to split the work.

### Plan

The 2027 call is not out, so the dates assume a deadline in early May, as in 2026, and should be moved once it is.

| Milestone | By | Holds |
|---|---|---|
| M0 framework frozen | 31 Dec 2026 | the v1 cards, their contracts, the cut above; licensing of the real anchors; co-authors; the anonymity plan |
| (schema frozen) | 15 Jan 2027 | the card schema; data generation starts on it |
| M1 engine | 31 Jan 2027 | tier and variant on the cell, contracts, POD, FAR, CSI, SBC and coverage scorers |
| M2 data v1 frozen | 28 Feb 2027 | the nature run with $\mathcal{O}$ and structured noise, the twins, the hybrid scenes, the anchors, Croissant |
| M3 baselines | 31 Mar 2027 | rungs 1, 2 and 5 on every card; open weights |
| M4 results frozen | 15 Apr 2027 | contrasts, twin-ladder gaps, cascade attribution, the frontier |
| Submission | early May 2027 | the paper, final data and code, the leaderboard page |

The critical path is framework → engine → data → baselines → results, with no slack between M1 and M3. If anything slips, we cut the emulator rungs before we cut a card, and we cut `atm.ch4.detect` before `atm.ch4.persistency`, since the persistency card is what no one else can offer.

### Risks

- **Licensing of the real anchors.** MARS and Carbon Mapper labels, Eye on Methane exports and controlled-release records each have their own terms, and UNEP's data policy decides what can be redistributed. This has to be settled by M0, because the hybrid rung and the anchors carry the paper's credibility.
- **Engine readiness.** Most of the GeoBench engine is still proposed (the cell has three coordinates today), and it sits on the critical path.
- **Realism.** Reviewers will distrust synthetic-only results. The hybrid scenes and the controlled releases are the defence, so they cannot be cut.

(app-methanebench-gaps)=
## Gaps

### Where it doesn't fit

- **[1]** **The level labels contradict the lens.** The Sources page labels the mask L2 → L3 and the emission L3 → L4, where the data-levels lens defines L3 as a gridded analysis and L4 as a reanalysis. **Proposed:** The two ladders above; relabel the object cards by their objects (plume, event, source) and keep L3 and L4 for the field chain.
- **[2]** **No operator for the observing system.** `radiomax` has orbits and `geoops` has cloud masks, and `plumax.population` takes coverage and detection curves as inputs, but nothing turns orbits, swaths, clouds, solar zenith and glint into the schedule of usable overpasses a nature run needs. **Proposed:** An observing-system operator in `radiomax` (geometry and schedule) with cloud statistics from `geoops`, used as a truth generator by the persistence cards; it also unblocks Sources gap 6.
- **[3]** **Detection has no scene-level card and no scorers.** POD, false-alarm rate and CSI are not in the capability indexes, and `atm.ch4.grid` scores masks, not discovery. **Proposed:** `atm.ch4.detect`, built from the `empty_and_leaking_scenes_v1` scenario, with detection scorers in `pipekit-evaluate`.
- **[4]** **No attribution card.** GeoBench lists attribution as a gap in its catalogue, and facilities live in the app layer. **Proposed:** `atm.ch4.attribute`, scored as a classification with a calibrated confidence, with an infrastructure layer staged as a GeoBench data recipe.
- **[5]** **No field chain.** The Sources suite has no card between a gridded column and a flux field, although `vardax` and `filterax` are planned for it and geobench has a basin column scenario (`basin_xch4_field_v1`). **Proposed:** `atm.ch4.map` and `atm.ch4.flux`, with the inventory card summing the field and the attributed sources.
- **[6]** **Structured noise is not modelled.** radtrax ships diagonal and SNR noise only (Sources gap 5), so the fraternal twin cannot add stripes, PRNU or smile. **Proposed:** As in Sources: a structured-noise model in radtrax, scored against the SNR budget's closed forms.
- **[7]** **Identifiability is not a field on the card.** The stack knows its unidentifiable combinations ($Q / U$, $\Lambda_\text{on}$) but no card states them. **Proposed:** An identifiability field on every card, checked by the Fisher information and the prior-to-posterior divergence.
- **[8]** **The contracts are not written down.** What passes between cards is implicit in the code sketches. **Proposed:** The contract table above as part of the card schema, so oracle substitution works on any stage.
- **[9]** **No LES truth and no real catalogue.** Sources gaps 8 and 9 stand: the forcing cards need LES runs as reference tracks, and the persistence cards need ingested IMEO, Carbon Mapper, GHGSat and Tanager detections.
- **[10]** **Two designs of the bench.** The GeoBench lens plans a four-package workspace of cards and contracts on `pipekit-evaluate`; the geobench repository is one package of scenarios driven by the knowledge base. **Proposed:** Cards are the unit of the framework; a scenario becomes the cases of a card.

### Open decisions

- **How much of GeoBench goes in the paper.** Proposed: GeoBench's theory (primitives, cell, twin ladder, error budget) as the framework section of the MethaneBench paper, since methane is the only domain with an observed intervention (controlled releases) and the stack owns its whole chain; a GeoBench paper across domains can follow.
- **Sensors for the first version.** One imaging spectrometer and one multispectral imager (EMIT-like and Sentinel-2-like) covers both detection regimes; TROPOMI-like columns would be the field chain's.
- **The nature run's transport.** Tier III plumes for the fraternal twin follow GeoBench; LES as the top of the twin ladder waits on gap 9.

:::{admonition} Sources and status
:class: dropdown
The framework follows [GeoBench](#lens-geobench) and the [Sources](#app-sources) page (3 December 2026), checked against geostack's capability indexes on 10 December 2026. The persistence identifiability result and assumption 4 are from the plumax persistency note; the $Q / U$ result from the quantification background page. Existing benchmarks: STARCOP [@ruzicka2023starcop] and MethaneSET [@aybar2026methaneset]; controlled releases [@sherwin2024singleblind]; label error models [@dawid1979observer]. Track requirements from the [NeurIPS 2026 E&D call](https://neurips.cc/Conferences/2026/CallForEvaluationsDatasets), its [FAQ](https://neurips.cc/Conferences/2026/EvaluationsDatasetsFAQ), the [RAI metadata post](https://blog.neurips.cc/2026/05/04/responsible-ai-metadata-requirements-for-the-evaluations-and-datasets-track-neurips-2026/) and the [2026 reflections post](https://blog.neurips.cc/2026/12/04/reflections-on-the-neurips-2026-evaluations-datasets-track/); the 2027 call was not out on 10 December 2026.
:::
