---
title: "The methane campaign: six phases, one row per course"
subtitle: "GeoStack · capstone bank · 5 December 2026"
short_title: "Sources campaign"
description: "A methane monitoring system is not built once. It starts with a first look at the archive, builds a reference set of labels, learns a better detector, watches known sites with every satellite that can see methane, links plumes to the people who can fix them, and finally reprocesses everything to say how much was emitted and how often. At each phase the data, the model, the pipeline and the app cha"
label: "campaign-methane"
date: "2026-12-05"
keywords: ['methane', 'campaign', 'capstone', 'Permian', 'monitoring']
numbering:
  figure: true
  table: true
---

+++ {"part": "abstract"}

A methane monitoring system is not built once. It starts with a first look at the archive, builds a reference set of labels, learns a better detector, watches known sites with every satellite that can see methane, links plumes to the people who can fix them, and finally reprocesses everything to say how much was emitted and how often. At each phase the data, the model, the pipeline and the app change, and each phase hands something on to the next. This page lays the campaign out phase by phase, and gives every course a row across it: that row is the course's capstone on this application. The entry point to all the campaigns is the [capstone bank](#course-capstone-bank).

+++

(campaign-methane-physics)=
## The physics: follow the methane

Before the campaign, the thing it watches. Somewhere under West Texas, gas that has sat in rock for millions of years finds a crack, a loose valve, a tank hatch left open. It slips into the wind, invisible. Hundreds of kilometres up, a satellite catches the faint shadow it casts in sunlight. The [maths course](#course-maths) turns that shadow into a rate with an error bar, and a year of overpasses into a total; this is the anchor example of the whole course set, and six courses take it as their running example (maths, operators, modelling, data structures, orchestration and geo-apps).

```{embed} #fig-course-maths-scene
```

The numbered markers are the six stages of the running example of Maths for Earth Scientists, listed in [its stages table](#tbl-course-maths-stages).

Running-example data: [UNEP Eye on Methane (MARS)](https://methanedata.unep.org) plumes, sources and persistence; the [Carbon Mapper data portal](https://data.carbonmapper.org/); [NASA EMIT](https://earth.jpl.nasa.gov/emit/); Sentinel-2 and TROPOMI on [Copernicus](https://sentinels.copernicus.eu/).

(campaign-methane-runex)=
## The campaign at a glance

Six phases from left to right. Discovery takes three of them, because a detector has to be bootstrapped from labels it does not have yet. Monitoring adds the multispectral (MSI) and hyperspectral (HSI) satellites. A reference loop (labels) and a referee (cases with known answers) run under all six, and two loops send work back: new candidates to the reference phase, and findings from the analysis back to learning.

:::{figure} ../images/campaign_methane/runex.svg
:label: fig-campaign-methane-runex
:alt: The methane campaign in six phases: explore the archive, label candidates, learn a detector, monitor sites with MSI and HSI satellites, attribute plumes to operators, analyse persistence. A labelling loop runs under every phase, each phase has its own geoapps app, and two loops send work back: new candidates to labelling, and findings back to learning.
:width: 100%

The methane campaign in six phases: explore the archive, label candidates, learn a detector, monitor sites with MSI and HSI satellites, attribute plumes to operators, analyse persistence. A labelling loop runs under every phase, each phase has its own geoapps app, and two loops send work back: new candidates to labelling, and findings back to learning.
:::

:::{table} The numbered markers of the figure above.
:label: tbl-campaign-methane-runex
| Stage | What it is | Where |
| --- | --- | --- |
| 0 · **Explore** | Explorer → candidate plumes | Discovery, first look · [phase 0](#campaign-methane-ph0) |
| 1 · **Reference** | Labeller → labelled set v1 | Discovery, ground truth · [phase 1](#campaign-methane-ph1) |
| 2 · **Learn** | Model lab → detector v2 | Discovery, improved · [phase 2](#campaign-methane-ph2) |
| 3 · **Monitor** | Watchlist → events per site | Monitoring · [phase 3](#campaign-methane-ph3) |
| 4 · **Attribute** | Attribution workbench → attributions | Attribution · [phase 4](#campaign-methane-ph4) |
| 5 · **Analyse** | Research → budgets with intervals | Analysis · [phase 5](#campaign-methane-ph5) |
:::

Data: [UNEP Eye on Methane (MARS)](https://methanedata.unep.org) plumes, sources and persistence; the [Carbon Mapper data portal](https://data.carbonmapper.org/); [NASA EMIT](https://earth.jpl.nasa.gov/emit/); Sentinel-2 and TROPOMI on Copernicus; Landsat 8/9; EnMAP and PRISMA. GeoBench cards: atm.ch4.\*.

(campaign-methane-read)=
## How to read it

1. **Each phase section** says what the phase needs, its data, model, pipeline and app, what it hands on, its reference (the labels it collects), its referee (the test with a known answer it must pass first) and, where sensors are combined, the fusion step. Below that, one line per course.
2. **A row** in the table further down is one course across all six phases. A course's capstone is its row on its home campaign, built in order, each cell on the output of the phase before.
3. **The ladder** on the [capstone bank](#course-capstone-bank) applies inside each phase: pass the referee, then climb to real data.

The seven computing and delivery courses carry the build. The foundations and theory courses feed it: their cells are the maths, the operators and the models each phase stands on.

(campaign-methane-ph0)=
## Phase 0 · Explore

*Discovery, first look*

Needs
: Open archives only

Data
: EMIT, Sentinel-2 and TROPOMI archives; MARS and Carbon Mapper plumes as a first reference

Model
: Matched filter and a physics retrieval; no training data yet

Pipeline
: Batch backfill over the archive: search, split, apply, combine

App
: Explorer: browse scenes, enhancement maps and candidates

Hands on
: Candidate plumes, noisy, each with the retrieval version that made it

Reference
: Quick flags on candidates: worth a look, artefact, unsure

Referee
: Gaussian plumes of known rate planted in real scenes: what the matched filter finds and misses

### What this phase asks of each course

:::{table} Phase 0 · Explore: what each course builds.
:label: tbl-campaign-methane-ph0
| Course | In this phase |
| --- | --- |
| **Computing and delivery** |  |
| [Data structures](#course-data-structures) | Scene and retrieval records, each retrieval keyed by model version; the candidate. |
| [Algorithms](#course-algorithms) | Matched filter, thresholding, connected components. |
| [Databases](#course-databases) | A scene catalogue (STAC) with a spatial index. |
| [Orchestration](#course-orchestration) | The backfill: search, split, apply, combine over years of scenes. |
| [Scientific ML](#course-scientific-ml) | A baseline and its first false-alarm rate. |
| [Geo-Apps & Serving](#course-geo-apps) | Explorer: the browser reads COGs and tiles straight from storage. |
| [Visualisation & Communication](#course-visualisation) | Quicklooks with one honest colour scale for enhancement. |
| [Engineering](#course-engineering) | A data-access package with tests against real scenes. |
| **Foundations and theory** |  |
| [Geospatial foundations](#course-geospatial) | Scene footprints, CRSs and the UTM tiling. |
| [Operators](#course-operators) | The forward chain from emission to radiance; the matched filter as a linearised inverse. |
| [Numerical methods](#course-numerical-methods) | Estimating the background covariance; a regularised solve. |
| [Mathematical modelling](#course-modelling) | The question, and the first model: a simple plume and its assumptions. |
| [Maths for Earth Scientists](#course-maths) | Beer–Lambert, logarithms, least squares. |
:::

Hands on to phase 1, Reference.

(campaign-methane-ph1)=
## Phase 1 · Reference

*Discovery, ground truth*

Worked answer: [training and release](#campaign-methane-training) keeps every label with its reviewer and guideline version, so a training set can be rebuilt from its snapshot.

Needs
: Candidates (0)

Data
: Candidates with wind, land cover and the infrastructure layer as context

Model
: Rank candidates by uncertainty so reviewers see the informative ones first

Pipeline
: A review queue that writes to a label store

App
: Labeller: accept, reject, draw or correct the mask

Hands on
: Labelled set v1, with the guideline version every label followed

Reference
: Plume masks and yes/no decisions, two reviewers on a sample

Referee
: synthetic plumes hidden in the review queue: how often reviewers catch them

### What this phase asks of each course

:::{table} Phase 1 · Reference: what each course builds.
:label: tbl-campaign-methane-ph1
| Course | In this phase |
| --- | --- |
| **Computing and delivery** |  |
| [Data structures](#course-data-structures) | The label: who, when, which guideline; masks held as raster and as polygon. |
| [Algorithms](#course-algorithms) | Uncertainty sampling; raster to polygon and back. |
| [Databases](#course-databases) | The label store with an audit log and safe concurrent edits. |
| [Orchestration](#course-orchestration) | The active-learning loop: rank, queue, ingest. |
| [Scientific ML](#course-scientific-ml) | Agreement between annotators; how noisy the labels are. |
| [Geo-Apps & Serving](#course-geo-apps) | Labeller: roles, optimistic locking, audit. |
| [Visualisation & Communication](#course-visualisation) | The same stretch for every reviewer, so labels are comparable. |
| [Engineering](#course-engineering) | The label schema as a versioned package, with migrations. |
| **Foundations and theory** |  |
| [Geospatial foundations](#course-geospatial) | Mask and polygon in the right CRS; area on the ellipsoid. |
| [Operators](#course-operators) | The mask as a restriction operator on images. |
| [Numerical methods](#course-numerical-methods) | Rasterising polygons; mask area by quadrature. |
| [Mathematical modelling](#course-modelling) | What counts as a plume: the label is a model too. |
| [Maths for Earth Scientists](#course-maths) | Sets and Boolean masks; area. |
:::

Hands on to phase 2, Learn.

(campaign-methane-ph2)=
## Phase 2 · Learn

*Discovery, improved*

Worked answer: [training and release](#campaign-methane-training) trains a detector on real and simulated plumes, evaluates and promotes it, and publishes it.

Needs
: Labels (1); loops back to 0 and 1

Data
: The labelled set, split in blocks of space and time

Model
: Detector v2, scored on atm.ch4.grid against the matched filter

Pipeline
: Train, evaluate, register, then reprocess the archive with the new version

App
: Model lab: compare detector versions, browse errors by surface type

Hands on
: Detector v2; a new batch of candidates that goes back to labelling

Reference
: Hard negatives from the error browser

Referee
: Gaussian puff and Lagrangian twins with exact masks: the detector scored where truth is known

Fusion
: co-located Sentinel-2 and EMIT scenes as training pairs

:::{figure} ../images/campaign_methane/ph2.svg
:label: fig-campaign-methane-ph2
:alt: Version lineage: retrieval r1 and a matched filter make candidates, labelled as L1, which train detector d2; d2 makes new candidates, labelled as L2, which with retrieval r2 train d3; snapshot A1 freezes r2, L2 and d3, and the 2026 budget cites A1.
:width: 100%

How versions pile up as the loops run: each detector is trained on named labels and a named retrieval, and the snapshot that phase 5 reports from names all three.
:::

### What this phase asks of each course

:::{table} Phase 2 · Learn: what each course builds.
:label: tbl-campaign-methane-ph2
| Course | In this phase |
| --- | --- |
| **Computing and delivery** |  |
| [Data structures](#course-data-structures) | Dataset and split manifests; model versions as records, not file names. |
| [Algorithms](#course-algorithms) | Patching with halos; tiling the archive for reprocessing. |
| [Databases](#course-databases) | A model registry and a results store for scores. |
| [Orchestration](#course-orchestration) | Sweeps and cached reprocessing after every new version. |
| [Scientific ML](#course-scientific-ml) | Blocked validation, calibration, detection and false-alarm rates. |
| [Geo-Apps & Serving](#course-geo-apps) | Model lab: two detector versions side by side, errors on a map. |
| [Visualisation & Communication](#course-visualisation) | Reliability diagrams; errors by surface type. |
| [Engineering](#course-engineering) | A reproducible training environment; models packaged with their contract. |
| **Foundations and theory** |  |
| [Geospatial foundations](#course-geospatial) | Splits blocked by region; resampling training chips. |
| [Operators](#course-operators) | The detector as a learned operator, and its Jacobian for saliency. |
| [Numerical methods](#course-numerical-methods) | Optimisers and their schedules; mixed precision. |
| [Mathematical modelling](#course-modelling) | The hypothesis ladder: when the detector's misfit says revise. |
| [Maths for Earth Scientists](#course-maths) | Gradients and optimisation. |
:::

Hands on to phase 3, Monitor.

(campaign-methane-ph3)=
## Phase 3 · Monitor

*Monitoring*

Worked answer: [the monitoring flow](#campaign-methane-monitoring), a daily flow whose every record leads back to its data, chain, model and settings, and which records every overpass of a known site.

Needs
: Detector v2 (2); the list of sites found in 0–2

Data
: MSI: Sentinel-2 and Landsat 8/9, frequent revisit, broad SWIR bands. HSI: EMIT, EnMAP, PRISMA and Tanager, fine bands, tasked. TROPOMI for regional context; geostationary imagers for the largest emitters

Model
: A detector per sensor, and quantification: emission rate Q from integrated mass enhancement and wind, with its uncertainty

Pipeline
: Event-driven ingest, one route per sensor, with a latency target per route

App
: Watchlist: sites, subscriptions, alert rules

Hands on
: Events per site, non-detections included, each with the sensor's detection limit

Reference
: Alert confirmations: real, false alarm, unsure

Referee
: planted plumes swept in rate, per sensor: each sensor’s detection-limit curve

Fusion
: MSI with HSI for rates; polar with geostationary for timing

:::{figure} ../images/campaign_methane/ph3.svg
:label: fig-campaign-methane-ph3
:alt: Indicative detection limit against revisit time for methane-sensing satellites: geostationary imagers every few minutes but only very large leaks; TROPOMI daily above about 10 t/h; Sentinel-2 and Landsat every few days above about 1 to 5 t/h; hyperspectral imagers on request down to about 100 kg/h.
:width: 100%

Who sees what. Positions are indicative orders of magnitude from published blind tests and surveys; real limits depend on surface brightness, wind and season.
:::

:::{figure} ../images/campaign_methane/ph3-2.svg
:label: fig-campaign-methane-ph3-2
:alt: One site over a year: the true emission switches on and off at different rates; dashed lines mark indicative MSI and HSI detection limits; rows of overpasses from Sentinel-2, Landsat, tasked hyperspectral and TROPOMI show detections, clear-sky non-detections and cloudy passes.
:width: 100%

One site over a year, drawn to show the logic rather than real data: a clear-sky non-detection is information, a cloudy pass is not, and each sensor misses what sits below its limit.
:::

### What this phase asks of each course

:::{table} Phase 3 · Monitor: what each course builds.
:label: tbl-campaign-methane-ph3
| Course | In this phase |
| --- | --- |
| **Computing and delivery** |  |
| [Data structures](#course-data-structures) | One carrier per sensor; an event is a detection or a miss, with its detection limit. |
| [Algorithms](#course-algorithms) | Band ratios for MSI against a matched filter for HSI; integrated mass enhancement; revisit scheduling. |
| [Databases](#course-databases) | An event store and a time series per site. |
| [Orchestration](#course-orchestration) | Streaming with retries and a latency target per sensor. |
| [Scientific ML](#course-scientific-ml) | Detection limits per sensor; uncertainty on Q; fusing sensors. |
| [Geo-Apps & Serving](#course-geo-apps) | Watchlist: subscriptions, alert rules, push. |
| [Visualisation & Communication](#course-visualisation) | A site timeline: hits, misses and the detection-limit band. |
| [Engineering](#course-engineering) | Per-sensor services deployed and monitored. |
| **Foundations and theory** |  |
| [Geospatial foundations](#course-geospatial) | Co-registering MSI and HSI; viewing geometry per sensor. |
| [Operators](#course-operators) | Observation operators per sensor (spectral response, PSF) with adjoints. |
| [Numerical methods](#course-numerical-methods) | Interpolating wind; the mass-enhancement integral by quadrature. |
| [Mathematical modelling](#course-modelling) | A detection-limit model per sensor, checked against a referee. |
| [Maths for Earth Scientists](#course-maths) | The Gaussian plume; integrals for the mass enhancement. |
:::

Hands on to phase 4, Attribute.

(campaign-methane-ph4)=
## Phase 4 · Attribute

*Attribution*

Needs
: Events (3) and the infrastructure data

Data
: The infrastructure graph: source, facility, asset, operator, owner, company, each link with dates of validity

Model
: Rank candidate assets by distance, wind back-trajectory and asset type; calibrated confidence

Pipeline
: Propose, review, notify, track the reply, verify the mitigation

App
: Attribution workbench: map with infrastructure, ranked candidates, evidence and audit

Hands on
: Attributions, notifications, operator replies and mitigation records

Reference
: Links confirmed or rejected; operator replies coded

Referee
: a Lagrangian twin with one true source among decoys: does the ranking pick it, with honest confidence

:::{figure} ../images/campaign_methane/ph4.svg
:label: fig-campaign-methane-ph4
:alt: Attribution: on a map, a plume blows downwind from a compressor station; an upwind cone holds three candidate assets ranked by probability. The chosen asset links to facility, operator and owner; the notification moves from proposed to reviewed, notified, replied, mitigated and verified, and a re-detection sends it back.
:width: 100%

From plume to people: candidates upwind are ranked, the winner is linked through facility and operator to its owner, and the notification is tracked until the next clear overpass verifies the fix. Names are illustrative.
:::

### What this phase asks of each course

:::{table} Phase 4 · Attribute: what each course builds.
:label: tbl-campaign-methane-ph4
| Course | In this phase |
| --- | --- |
| **Computing and delivery** |  |
| [Data structures](#course-data-structures) | A graph whose links carry validity dates; the notification as a state machine. |
| [Algorithms](#course-algorithms) | Back-trajectories, spatial joins, matching events to assets. |
| [Databases](#course-databases) | The infrastructure graph, ownership over time, the notification log. |
| [Orchestration](#course-orchestration) | A workflow with human steps and timeouts. |
| [Scientific ML](#course-scientific-ml) | Calibrating the link classifier. |
| [Geo-Apps & Serving](#course-geo-apps) | Attribution workbench: infrastructure layers, ranked candidates, evidence. |
| [Visualisation & Communication](#course-visualisation) | An evidence pack an operator can read. |
| [Engineering](#course-engineering) | Permissions and audit tested end to end. |
| **Foundations and theory** |  |
| [Geospatial foundations](#course-geospatial) | Facility geometries, datums, snapping points to assets. |
| [Operators](#course-operators) | The transport operator run backwards for back-trajectories. |
| [Numerical methods](#course-numerical-methods) | Lagrangian particles stepped backwards in time. |
| [Mathematical modelling](#course-modelling) | Attribution as competing hypotheses. |
| [Maths for Earth Scientists](#course-maths) | Vectors, wind and graphs. |
:::

Hands on to phase 5, Analyse.

(campaign-methane-ph5)=
## Phase 5 · Analyse

*Analysis*

Worked answer: the weekly persistence fit of [the monitoring flow](#campaign-methane-monitoring) estimates how often each source emits from its overpasses, detected or not.

Needs
: Everything above, at frozen versions; findings loop back to 2

Data
: The versioned archive of events and attributions

Model
: Persistence as a marked thinned point process; inventories and basin totals; persistence forecasts

Pipeline
: A full reprocessing campaign at frozen versions, with provenance

App
: Research: query, compare versions, hand off to notebooks; the budget report

Hands on
: Budgets with intervals, persistence per source; findings that send a model back to 2

Reference
: Checks against controlled releases and independent inventories

Referee
: a simulated thinned point process with known rate and duration: coverage and simulation-based calibration of the persistence model

Fusion
: sensors with different limits combined in one thinning model

### What this phase asks of each course

:::{table} Phase 5 · Analyse: what each course builds.
:label: tbl-campaign-methane-ph5
| Course | In this phase |
| --- | --- |
| **Computing and delivery** |  |
| [Data structures](#course-data-structures) | Bitemporal records; the persistence record per source. |
| [Algorithms](#course-algorithms) | The point-process likelihood; aggregation to basin totals. |
| [Databases](#course-databases) | As-of queries and materialised views for the report. |
| [Orchestration](#course-orchestration) | A reprocessing campaign with provenance on every output. |
| [Scientific ML](#course-scientific-ml) | Bayesian persistence, simulation-based calibration, coverage. |
| [Geo-Apps & Serving](#course-geo-apps) | Research: query and compare versions; hand-off to notebooks. |
| [Visualisation & Communication](#course-visualisation) | The Permian budget report: totals with intervals. |
| [Engineering](#course-engineering) | A frozen release with golden outputs. |
| **Foundations and theory** |  |
| [Geospatial foundations](#course-geospatial) | Equal-area aggregation for basin totals. |
| [Operators](#course-operators) | Thinning by detection probability as the observation operator of persistence. |
| [Numerical methods](#course-numerical-methods) | HMC for persistence; quadrature of the intensity integral. |
| [Mathematical modelling](#course-modelling) | Choosing the persistence model and checking it on a twin. |
| [Maths for Earth Scientists](#course-maths) | Probability, Poisson processes, Bayes. |
:::

Findings send a model back to phase 2, and the archive is reprocessed.

(campaign-methane-pipeline)=
## The pipeline behind the phases

Once the campaign is running, phases 0, 3, 4 and 5 run side by side as lanes of one pipeline: new scenes, frames and registry updates trigger the scheduler, and each lane loads, applies, combines and commits. This is the running example of the [orchestration](#course-orchestration) course; the numbers are its stages.

```{embed} #fig-course-orchestration-scene
```

From the orchestration course.

(campaign-methane-rows)=
## Rows: one capstone per course

Each row is a course across the methane campaign. Scroll sideways on a small screen.

:::{table} Rows: one capstone per course.
:label: tbl-campaign-methane-rows
| Course | **0 · Explore** · Discovery, first look | **1 · Reference** · Discovery, ground truth | **2 · Learn** · Discovery, improved | **3 · Monitor** · Monitoring | **4 · Attribute** · Attribution | **5 · Analyse** · Analysis |
| --- | --- | --- | --- | --- | --- | --- |
| **Computing and delivery** |  |  |  |  |  |  |
| [Data structures](#course-data-structures) | Scene and retrieval records, each retrieval keyed by model version; the candidate. | The label: who, when, which guideline; masks held as raster and as polygon. | Dataset and split manifests; model versions as records, not file names. | One carrier per sensor; an event is a detection or a miss, with its detection limit. | A graph whose links carry validity dates; the notification as a state machine. | Bitemporal records; the persistence record per source. |
| [Algorithms](#course-algorithms) | Matched filter, thresholding, connected components. | Uncertainty sampling; raster to polygon and back. | Patching with halos; tiling the archive for reprocessing. | Band ratios for MSI against a matched filter for HSI; integrated mass enhancement; revisit scheduling. | Back-trajectories, spatial joins, matching events to assets. | The point-process likelihood; aggregation to basin totals. |
| [Databases](#course-databases) | A scene catalogue (STAC) with a spatial index. | The label store with an audit log and safe concurrent edits. | A model registry and a results store for scores. | An event store and a time series per site. | The infrastructure graph, ownership over time, the notification log. | As-of queries and materialised views for the report. |
| [Orchestration](#course-orchestration) | The backfill: search, split, apply, combine over years of scenes. | The active-learning loop: rank, queue, ingest. | Sweeps and cached reprocessing after every new version. | Streaming with retries and a latency target per sensor. | A workflow with human steps and timeouts. | A reprocessing campaign with provenance on every output. |
| [Scientific ML](#course-scientific-ml) | A baseline and its first false-alarm rate. | Agreement between annotators; how noisy the labels are. | Blocked validation, calibration, detection and false-alarm rates. | Detection limits per sensor; uncertainty on Q; fusing sensors. | Calibrating the link classifier. | Bayesian persistence, simulation-based calibration, coverage. |
| [Geo-Apps & Serving](#course-geo-apps) | Explorer: the browser reads COGs and tiles straight from storage. | Labeller: roles, optimistic locking, audit. | Model lab: two detector versions side by side, errors on a map. | Watchlist: subscriptions, alert rules, push. | Attribution workbench: infrastructure layers, ranked candidates, evidence. | Research: query and compare versions; hand-off to notebooks. |
| [Visualisation & Communication](#course-visualisation) | Quicklooks with one honest colour scale for enhancement. | The same stretch for every reviewer, so labels are comparable. | Reliability diagrams; errors by surface type. | A site timeline: hits, misses and the detection-limit band. | An evidence pack an operator can read. | The Permian budget report: totals with intervals. |
| [Engineering](#course-engineering) | A data-access package with tests against real scenes. | The label schema as a versioned package, with migrations. | A reproducible training environment; models packaged with their contract. | Per-sensor services deployed and monitored. | Permissions and audit tested end to end. | A frozen release with golden outputs. |
| **Foundations and theory** |  |  |  |  |  |  |
| [Geospatial foundations](#course-geospatial) | Scene footprints, CRSs and the UTM tiling. | Mask and polygon in the right CRS; area on the ellipsoid. | Splits blocked by region; resampling training chips. | Co-registering MSI and HSI; viewing geometry per sensor. | Facility geometries, datums, snapping points to assets. | Equal-area aggregation for basin totals. |
| [Operators](#course-operators) | The forward chain from emission to radiance; the matched filter as a linearised inverse. | The mask as a restriction operator on images. | The detector as a learned operator, and its Jacobian for saliency. | Observation operators per sensor (spectral response, PSF) with adjoints. | The transport operator run backwards for back-trajectories. | Thinning by detection probability as the observation operator of persistence. |
| [Numerical methods](#course-numerical-methods) | Estimating the background covariance; a regularised solve. | Rasterising polygons; mask area by quadrature. | Optimisers and their schedules; mixed precision. | Interpolating wind; the mass-enhancement integral by quadrature. | Lagrangian particles stepped backwards in time. | HMC for persistence; quadrature of the intensity integral. |
| [Mathematical modelling](#course-modelling) | The question, and the first model: a simple plume and its assumptions. | What counts as a plume: the label is a model too. | The hypothesis ladder: when the detector's misfit says revise. | A detection-limit model per sensor, checked against a referee. | Attribution as competing hypotheses. | Choosing the persistence model and checking it on a twin. |
| [Maths for Earth Scientists](#course-maths) | Beer–Lambert, logarithms, least squares. | Sets and Boolean masks; area. | Gradients and optimisation. | The Gaussian plume; integrals for the mass enhancement. | Vectors, wind and graphs. | Probability, Poisson processes, Bayes. |
:::

(campaign-methane-refs)=
## Reference and referee

Two things run under every phase. The **reference** loop collects labels: phase 1 makes the first set, and every later phase adds its own kind through the same Labeller and label store. The **referee** is a case where the answer is known, built from a simplified model rather than a toy: Gaussian plumes and puffs for the gas, Lagrangian particles for transport, and simulated point processes for persistence; never Lorenz. A phase runs on real data only after it passes its referee.

:::{table} Reference and referee.
:label: tbl-campaign-methane-refs
| Phase | Reference: what is labelled | Referee: what must pass first |
| --- | --- | --- |
| **0 · Explore** | Quick flags on candidates: worth a look, artefact, unsure | Gaussian plumes of known rate planted in real scenes: what the matched filter finds and misses |
| **1 · Reference** | Plume masks and yes/no decisions, two reviewers on a sample | synthetic plumes hidden in the review queue: how often reviewers catch them |
| **2 · Learn** | Hard negatives from the error browser | Gaussian puff and Lagrangian twins with exact masks: the detector scored where truth is known |
| **3 · Monitor** | Alert confirmations: real, false alarm, unsure | planted plumes swept in rate, per sensor: each sensor’s detection-limit curve |
| **4 · Attribute** | Links confirmed or rejected; operator replies coded | a Lagrangian twin with one true source among decoys: does the ranking pick it, with honest confidence |
| **5 · Analyse** | Checks against controlled releases and independent inventories | a simulated thinned point process with known rate and duration: coverage and simulation-based calibration of the persistence model |
:::

(campaign-methane-apps)=
## One app per phase

The app changes with the task. All six are apps of [geoapps](https://github.com/jejjohnson/geoapps), built in the [Geo-Apps & Serving](#course-geo-apps) course.

```{embed} #fig-course-geo-apps-scene
```

How the six apps are served, from the [Geo-Apps & Serving](#course-geo-apps) course: the browser reads from storage, a thin API writes through identity to PostGIS, and vetted labels go back down the stack. The numbers are that course's stages.

:::{figure} ../images/campaign_methane/apps-2.svg
:label: fig-campaign-methane-apps-2
:alt: A mock-up of the PlumeViewer app: tabs for discovery, monitoring, attribution and analysis; a map of tiles, plume outlines and facilities with a wind arrow; a detail panel with a quicklook, the rate and its interval, the operator and notification status, the persistency record and a chart of basin totals
:width: 100%

What a screen looks like: PlumeViewer, the methane viewer the apps grow from, with a tab per activity over tiles, plume outlines, infrastructure and persistence.
:::

:::{table} One app per phase.
:label: tbl-campaign-methane-apps
| App | Phase | What it does here | Geo-Apps chapters |
| --- | --- | --- | --- |
| **Explorer** | Explore (0) | browse scenes, enhancement maps and candidates | [ch. 2–5](#course-geo-apps) |
| **Labeller** | Reference (1) | accept, reject, draw or correct plume masks | [ch. 9, 12, 13](#course-geo-apps) |
| **Model lab** | Learn (2) | compare detector versions; errors by surface type | [ch. 6, 7, 15](#course-geo-apps) |
| **Watchlist** | Monitor (3) | sites, subscriptions, alert rules | [ch. 16](#course-geo-apps) |
| **Attribution workbench** | Attribute (4) | ranked candidate assets, evidence, notifications | [ch. 12–14](#course-geo-apps) |
| **Research** | Analyse (5) | query and compare versions; the budget report | [ch. 15, 17](#course-geo-apps) |
:::

(campaign-methane-pass)=
## What passes between phases

The thread through the campaign is versioning. Without it, a basin total in phase 5 cannot say which detector, which labels and which retrieval it came from.

```{embed} #fig-course-data-structures-scene
```

The entities these artefacts live in, from the [data-structures](#course-data-structures) course: scenes to mitigation, every entity with its versions. The numbers are that course's stages.

:::{table} What passes between phases.
:label: tbl-campaign-methane-pass
| Artefact | Made in | Used in | Versioned by |
| --- | --- | --- | --- |
| **Retrieval version** | 0 | 2, 5 | every enhancement map names the retrieval that made it |
| **Candidate** | 0, 2 | 1 | which detector version proposed it |
| **Label** | 1, and every phase after | 2, 3, 4, 5 | reviewer, time, guideline version |
| **Detector** | 2 | 0, 3, 5 | model registry: version, training set, scores |
| **Site list** | 0–2 | 3 | when a site was added, and why |
| **Event (hit or miss)** | 3 | 4, 5 | sensor, detection limit, detector version |
| **Attribution** | 4 | 5 | confidence, reviewer, links valid from and to |
| **Notification and reply** | 4 | 5 | state, dates, mitigation verified or not |
| **Archive snapshot** | 5 | 2, report | frozen versions of everything above |
:::

:::{admonition} Sources and status
:class: dropdown
From the artifact "The methane campaign: six phases, one row per course", 5 December 2026, converted on 8 December 2026. Methane campaign for the GeoStack capstone bank, 5 December 2026. Satellite lists are examples, not a complete inventory; cells are capstone briefs, not finished exercises.
Every section, figure and table of the artifact is here, in its order; the section links at its top became this page's contents.
Changed in conversion: scenes drawn first by a course are embedded from that course's page (data structures, geo apps, maths, orchestration), as the plan's figure rule asks; the others became SVG files with their own light and dark colours; course names in the phase tables link to the course pages.
Not linked, because their pages are not on this site yet: nothing.
:::
