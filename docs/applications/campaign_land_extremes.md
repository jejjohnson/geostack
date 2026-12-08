---
title: "The land-extremes campaign: Spanish heat, six phases, one row per course"
subtitle: "GeoStack · capstone bank · 5 December 2026"
short_title: "Land extremes campaign"
description: "A heat service is not built once either. It starts with seventy-five years of station records, builds a reference set of quality flags and moved stations, learns extreme-value models with warming as a covariate, watches the coming week through forecasts and alerts each municipality, says after each event how much warming made it likelier, and finally maps how return levels change with every degree"
label: "campaign-land-extremes"
date: "2026-12-05"
keywords: ['heat extremes', 'campaign', 'capstone', 'Spain', 'extreme values']
numbering:
  figure: true
  table: true
---

+++ {"part": "abstract"}

A heat service is not built once either. It starts with seventy-five years of station records, builds a reference set of quality flags and moved stations, learns extreme-value models with warming as a covariate, watches the coming week through forecasts and alerts each municipality, says after each event how much warming made it likelier, and finally maps how return levels change with every degree. At each phase the data, the model, the pipeline and the app change. This page lays the campaign out phase by phase and gives every course a row across it; for the databases and visualisation courses, that row is the capstone. The entry point to all the campaigns is the [capstone bank](#course-capstone-bank).

+++

(campaign-land-extremes-physics)=
## The physics: how a heatwave forms

Before the campaign, the thing it watches. A high-pressure system parks over Iberia for days; the air under it sinks and warms, the sky clears, and hot air drifts up from the south. Dry soil has little water left to cool it, and cities hold the heat through the night. A station records one number a day, and a warmer climate shifts all those numbers up together, so a temperature that was a once-in-fifty-years record becomes one that comes back much sooner. This is the running example of the visualisation and databases courses.

:::{figure} ../images/campaign_land_extremes/physics.svg
:label: fig-campaign-land-extremes-physics
:alt: How a Spanish heatwave forms: a blocking high pressure sits for days, sinking air warms and clears the sky, hot air arrives from the south, dry soil heats faster, a city holds the heat at night, a station records it, and a warmer climate shifts the whole distribution of summer maxima.
:width: 100%

How a Spanish heatwave forms: a blocking high pressure sits for days, sinking air warms and clears the sky, hot air arrives from the south, dry soil heats faster, a city holds the heat at night, a station records it, and a warmer climate shifts the whole distribution of summer maxima.
:::

:::{table} The numbered markers of the figure above.
:label: tbl-campaign-land-extremes-physics
| Stage | What has to be right |
| --- | --- |
| 1 · **High pressure** | A blocking high that sits for days |
| 2 · **Sinking air** | Warms as it falls and clears the sky |
| 3 · **Dry soil** | Less water to evaporate, so more heating |
| 4 · **City** | Concrete keeps the heat through the night |
| 5 · **Station** | A daily maximum, with its own history |
| 6 · **Warmer climate** | The whole distribution shifts, so records come more often |
:::

Data: [ECA&D](https://www.ecad.eu/) station series and the E-OBS grid; ERA5-Land on the Copernicus Climate Data Store.

(campaign-land-extremes-runex)=
## The campaign at a glance

Six phases from left to right. Discovery is mostly about trust here: before any model, every station's history has to be checked. Attribution is the strongest phase of any campaign, because event attribution is a field of its own. A reference loop and a referee run under all six.

:::{figure} ../images/campaign_land_extremes/runex.svg
:label: fig-campaign-land-extremes-runex
:alt: The land-extremes campaign in six phases: explore the station archive, build a reference set of quality flags and breakpoints, learn extreme-value models, monitor with forecasts and municipal alerts, attribute events to warming, analyse return-level change per degree.
:width: 100%

The land-extremes campaign in six phases: explore the station archive, build a reference set of quality flags and breakpoints, learn extreme-value models, monitor with forecasts and municipal alerts, attribute events to warming, analyse return-level change per degree.
:::

:::{table} The numbered markers of the figure above.
:label: tbl-campaign-land-extremes-runex
| Stage | What it is | Where |
| --- | --- | --- |
| 0 · **Explore** | Explorer → candidate heatwaves | Discovery, first look · [phase 0](#campaign-land-extremes-ph0) |
| 1 · **Reference** | Labeller → reference set v1: controlled series with full history | Discovery, ground truth · [phase 1](#campaign-land-extremes-ph1) |
| 2 · **Learn** | Model lab → model v2 | Discovery, improved · [phase 2](#campaign-land-extremes-ph2) |
| 3 · **Monitor** | Watchlist → events with onset | Monitoring · [phase 3](#campaign-land-extremes-ph3) |
| 4 · **Attribute** | Attribution workbench → an attribution statement per event | Attribution · [phase 4](#campaign-land-extremes-ph4) |
| 5 · **Analyse** | Research → return-level maps with intervals | Analysis · [phase 5](#campaign-land-extremes-ph5) |
:::

Data: [ECA&D](https://www.ecad.eu/) blended station series and the E-OBS grid; ERA5-Land on the Copernicus Climate Data Store; ensemble forecasts; satellite land-surface temperature. GeoBench cards: lnd.tx.extremes, lnd.tx.derive.

(campaign-land-extremes-read)=
## How to read it

1. **Each phase section** says what the phase needs, its data, model, pipeline and app, what it hands on, its reference (the labels it collects), its referee (the test with a known answer it must pass first) and, where sensors are combined, the fusion step. Below that, one line per course.
2. **A row** in the table further down is one course across all six phases. A course's capstone is its row on its home campaign, built in order, each cell on the output of the phase before.
3. **The ladder** on the [capstone bank](#course-capstone-bank) applies inside each phase: pass the referee, then climb to real data.

The seven computing and delivery courses carry the build. The foundations and theory courses feed it: their cells are the maths, the operators and the models each phase stands on.

(campaign-land-extremes-ph0)=
## Phase 0 · Explore

*Discovery, first look*

Needs
: Open archives only

Data
: Station series of daily maximum temperature (ECA&D blended series), the E-OBS grid, ERA5-Land

Model
: A climatology: the 90th and 95th percentiles of each calendar day, from a moving window

Pipeline
: Batch ingest of every station since 1950; metadata gathered and checked

App
: Explorer: stations on a map, each with its series and percentiles

Hands on
: Candidate heatwaves, and suspect values flagged for review

Reference
: Quick flags on suspect values: spike, stuck sensor, wrong units

Referee
: synthetic series with planted spikes, shifts and stuck values: what the first pass flags and misses

```{embed} #fig-course-databases-scene
```

The archive this campaign starts from, from the [databases](#course-databases) course: stations on a grid, one summer at one station, corrections kept, return levels served. The numbers are that course's stages.

### What this phase asks of each course

:::{table} Phase 0 · Explore: what each course builds.
:label: tbl-campaign-land-extremes-ph0
| Course | In this phase |
| --- | --- |
| **Computing and delivery** |  |
| [Data structures](#course-data-structures) | Station series as ragged time series with metadata. |
| [Algorithms](#course-algorithms) | Day-of-year percentiles with a moving window. |
| [Databases](#course-databases) | The station archive: schema and ingest. |
| [Orchestration](#course-orchestration) | Backfill of seventy-five years of stations. |
| [Scientific ML](#course-scientific-ml) | A climatology baseline. |
| [Geo-Apps & Serving](#course-geo-apps) | Explorer: station series read from Parquet in the browser. |
| [Visualisation & Communication](#course-visualisation) | Quicklooks of anomalies with an honest diverging scale. |
| [Engineering](#course-engineering) | An ingest package tested on real station files. |
| **Foundations and theory** |  |
| [Geospatial foundations](#course-geospatial) | Station coordinates, datums and elevation. |
| [Operators](#course-operators) | The threshold as an operator on a series. |
| [Numerical methods](#course-numerical-methods) | Rolling quantiles, computed cheaply. |
| [Mathematical modelling](#course-modelling) | The question: which definition of a heatwave, and why. |
| [Maths for Earth Scientists](#course-maths) | Percentiles; functions of time. |
:::

Hands on to phase 1, Reference.

(campaign-land-extremes-ph1)=
## Phase 1 · Reference

*Discovery, ground truth*

Needs
: Candidates and suspect values (0)

Data
: Station metadata: moves, instrument changes, screens; neighbours within a radius; the weather service's own list of past heatwaves

Model
: Quality-control tests (range, step, comparison with neighbours) and a breakpoint search for moved stations

Pipeline
: A review queue that writes flags and corrections without overwriting the original value

App
: Labeller: accept or correct a value, confirm a breakpoint, draw an event's start and end

Hands on
: Reference set v1: controlled series with full history, and a catalogue of past heatwaves

Reference
: Quality flags, breakpoints, event boundaries

Referee
: breakpoints of known size and date planted in clean series: what share the search recovers

### What this phase asks of each course

:::{table} Phase 1 · Reference: what each course builds.
:label: tbl-campaign-land-extremes-ph1
| Course | In this phase |
| --- | --- |
| **Computing and delivery** |  |
| [Data structures](#course-data-structures) | Bitemporal records: value, flag, when it applies, when it was recorded. |
| [Algorithms](#course-algorithms) | Spike and step tests; nearest neighbours; breakpoint search. |
| [Databases](#course-databases) | Corrections with full history, never overwritten. |
| [Orchestration](#course-orchestration) | The review queue; reruns when a value is corrected. |
| [Scientific ML](#course-scientific-ml) | How reliable the quality flags are. |
| [Geo-Apps & Serving](#course-geo-apps) | Labeller: quality review with roles and audit. |
| [Visualisation & Communication](#course-visualisation) | A series beside its neighbours, so a bad value shows. |
| [Engineering](#course-engineering) | Quality rules as versioned code. |
| **Foundations and theory** |  |
| [Geospatial foundations](#course-geospatial) | Moved stations; correcting for elevation. |
| [Operators](#course-operators) | Quality control as a projection. |
| [Numerical methods](#course-numerical-methods) | The cost of a breakpoint search. |
| [Mathematical modelling](#course-modelling) | Instrument error against climate signal. |
| [Maths for Earth Scientists](#course-maths) | Differences and outliers. |
:::

Hands on to phase 2, Learn.

(campaign-land-extremes-ph2)=
## Phase 2 · Learn

*Discovery, improved*

Needs
: The reference set (1); loops back to 0 and 1

Data
: Controlled series, 1950 to now, split by station and by decade

Model
: GEV on summer maxima: stationary, then with global warming as a covariate, then spatial; a downscaling of ERA5-Land to stations

Pipeline
: Fit every station and variant, score on held-out station-years (lnd.tx.extremes), register the winner

App
: Model lab: return levels by version, station by station

Hands on
: Model v2, and stations where versions disagree, sent back for review

Reference
: Hard cases: stations where model versions disagree

Referee
: series drawn from a known non-stationary GEV: are the shape and the trend recovered, with honest intervals

Fusion
: stations with the ERA5-Land grid for downscaling

### What this phase asks of each course

:::{table} Phase 2 · Learn: what each course builds.
:label: tbl-campaign-land-extremes-ph2
| Course | In this phase |
| --- | --- |
| **Computing and delivery** |  |
| [Data structures](#course-data-structures) | Block maxima and exceedance tables per station. |
| [Algorithms](#course-algorithms) | Declustering exceedances; block maxima. |
| [Databases](#course-databases) | A results store per model version. |
| [Orchestration](#course-orchestration) | A sweep of GEV variants across every station. |
| [Scientific ML](#course-scientific-ml) | Bayesian GEV: priors, coverage, validation blocked by station. |
| [Geo-Apps & Serving](#course-geo-apps) | Model lab: return levels by version per station. |
| [Visualisation & Communication](#course-visualisation) | Return-level plots with intervals. |
| [Engineering](#course-engineering) | Reproducible fits with golden outputs. |
| **Foundations and theory** |  |
| [Geospatial foundations](#course-geospatial) | Point against grid: change of support. |
| [Operators](#course-operators) | The link from covariates to GEV parameters. |
| [Numerical methods](#course-numerical-methods) | Maximum likelihood and profile likelihood. |
| [Mathematical modelling](#course-modelling) | The ladder: stationary, non-stationary, spatial. |
| [Maths for Earth Scientists](#course-maths) | Distributions; extreme values. |
:::

Hands on to phase 3, Monitor.

(campaign-land-extremes-ph3)=
## Phase 3 · Monitor

*Monitoring*

Needs
: Model v2 (2); thresholds per station and municipality

Data
: Daily station feeds, ensemble forecasts out to ten days, satellite land-surface temperature for cities

Model
: Probability of exceeding each threshold, from the forecast ensemble, calibrated against past forecasts

Pipeline
: Scheduled every morning, and again when a forecast crosses a threshold

App
: Watchlist: heat alerts per municipality

Hands on
: Events with onset, peak, duration and area; each alert with the forecast that raised it

Reference
: Alert outcomes: the heat came, or it did not

Referee
: hindcasts: past forecasts scored against what happened, before any alert goes out

Fusion
: satellite land-surface temperature with stations, for heat inside cities

:::{figure} ../images/campaign_land_extremes/ph3.svg
:label: fig-campaign-land-extremes-ph3
:alt: Monitoring: on the left, the observed daily maximum so far and a forecast ensemble for the next week against a local threshold of 41 °C; on the right, municipalities coloured by the probability that each crosses its own threshold.
:width: 100%

From forecast to alert, drawn to show the logic: the ensemble gives a probability of crossing a local threshold, and each municipality is alerted when that probability passes the level it chose. Values are illustrative.
:::

### What this phase asks of each course

:::{table} Phase 3 · Monitor: what each course builds.
:label: tbl-campaign-land-extremes-ph3
| Course | In this phase |
| --- | --- |
| **Computing and delivery** |  |
| [Data structures](#course-data-structures) | The event object: onset, peak, duration, a polygon per day. |
| [Algorithms](#course-algorithms) | Run detection over days; connected regions over space. |
| [Databases](#course-databases) | An event store and alert subscriptions. |
| [Orchestration](#course-orchestration) | A morning schedule plus a forecast trigger. |
| [Scientific ML](#course-scientific-ml) | Forecast calibration: reliability, CRPS. |
| [Geo-Apps & Serving](#course-geo-apps) | Watchlist: municipal heat alerts. |
| [Visualisation & Communication](#course-visualisation) | An alert map that shows forecast uncertainty. |
| [Engineering](#course-engineering) | The daily service deployed and monitored. |
| **Foundations and theory** |  |
| [Geospatial foundations](#course-geospatial) | Municipal polygons; a satellite pixel against a station. |
| [Operators](#course-operators) | The forecast as a map from today to tomorrow. |
| [Numerical methods](#course-numerical-methods) | Interpolating forecasts to stations. |
| [Mathematical modelling](#course-modelling) | Forecast skill against persistence as the referee. |
| [Maths for Earth Scientists](#course-maths) | Conditional probability. |
:::

Hands on to phase 4, Attribute.

(campaign-land-extremes-ph4)=
## Phase 4 · Attribute

*Attribution*

Needs
: An event (3) and the model with warming as a covariate (2)

Data
: The event's observed value; global mean temperature now and before industrial warming; climate model runs where available

Model
: Probability ratio and change in intensity: the same event under today's climate and a cooler one

Pipeline
: A rapid protocol: define the event, fit, compare, review, publish within days

App
: Attribution workbench: event definition, fits, the ratio with its interval, review

Hands on
: An attribution statement per event, with its protocol version

Reference
: Reviewer sign-off on the event definition: region, days, statistic

Referee
: synthetic events from a GEV with a known warming shift: is the ratio recovered, with an honest interval

:::{figure} ../images/campaign_land_extremes/ph4.svg
:label: fig-campaign-land-extremes-ph4
:alt: Attribution: two distributions of the hottest summer day, for a cooler pre-industrial climate and for today. The event threshold cuts off a small tail p0 in the cooler climate and a larger tail p1 today; the probability ratio is p1 over p0, and the change in intensity is the shift at the same rarity.
:width: 100%

The same event in two climates. The probability ratio compares the tails beyond the event; the change in intensity compares temperatures at the same rarity. Both come with intervals, and both depend on how the event is defined.
:::

### What this phase asks of each course

:::{table} Phase 4 · Attribute: what each course builds.
:label: tbl-campaign-land-extremes-ph4
| Course | In this phase |
| --- | --- |
| **Computing and delivery** |  |
| [Data structures](#course-data-structures) | The event definition as a record: region, days, statistic. |
| [Algorithms](#course-algorithms) | Bootstrap resampling for the ratio's interval. |
| [Databases](#course-databases) | Attribution records with their protocol version. |
| [Orchestration](#course-orchestration) | A rapid-attribution workflow with a deadline. |
| [Scientific ML](#course-scientific-ml) | The ratio with honest uncertainty; sensitivity to the event definition. |
| [Geo-Apps & Serving](#course-geo-apps) | Attribution workbench: event definition and review. |
| [Visualisation & Communication](#course-visualisation) | The ratio and the change in intensity, said plainly. |
| [Engineering](#course-engineering) | The attribution protocol as reviewed code. |
| **Foundations and theory** |  |
| [Geospatial foundations](#course-geospatial) | Defining the event's region; area weights. |
| [Operators](#course-operators) | The counterfactual: shifting the distribution by the warming covariate. |
| [Numerical methods](#course-numerical-methods) | Bootstrap at scale. |
| [Mathematical modelling](#course-modelling) | Attribution as comparing two worlds. |
| [Maths for Earth Scientists](#course-maths) | Ratios of probabilities; logarithms. |
:::

Hands on to phase 5, Analyse.

(campaign-land-extremes-ph5)=
## Phase 5 · Analyse

*Analysis*

Needs
: Everything above, at frozen versions; findings loop back to 2

Data
: The frozen archive of controlled series, events and attributions

Model
: Return-level change per °C of warming; trends in heatwave days; a spatial model for maps

Pipeline
: Reprocess every station at frozen versions, with provenance

App
: Research: maps and notebooks; the report for three readers

Hands on
: Return-level maps with intervals, the heat report; findings that send a model back to 2

Reference
: Checks against an independent grid and a second station network

Referee
: simulation-based calibration of the spatial model, and leave-one-station-out return levels

Fusion
: stations with the E-OBS grid for maps between stations

```{embed} #fig-course-visualisation-scene
```

The report this campaign ends in, from the [visualisation](#course-visualisation) course: a return-level map, a station's return levels with and without one degree of warming, heatwave days since 1950, and one plate per reader. The numbers are that course's stages.

### What this phase asks of each course

:::{table} Phase 5 · Analyse: what each course builds.
:label: tbl-campaign-land-extremes-ph5
| Course | In this phase |
| --- | --- |
| **Computing and delivery** |  |
| [Data structures](#course-data-structures) | Return-level cubes: station × level × warming, with intervals. |
| [Algorithms](#course-algorithms) | Aggregation to regions; robust trends. |
| [Databases](#course-databases) | Return levels served as materialised views. |
| [Orchestration](#course-orchestration) | Reprocessing at frozen versions. |
| [Scientific ML](#course-scientific-ml) | A hierarchical spatial model; simulation-based calibration. |
| [Geo-Apps & Serving](#course-geo-apps) | Research: return-level maps and notebooks. |
| [Visualisation & Communication](#course-visualisation) | The heat report for a reviewer, a planner and the public. |
| [Engineering](#course-engineering) | A frozen release. |
| **Foundations and theory** |  |
| [Geospatial foundations](#course-geospatial) | Equal-area aggregation for maps. |
| [Operators](#course-operators) | The spatial covariance operator. |
| [Numerical methods](#course-numerical-methods) | HMC for the spatial model. |
| [Mathematical modelling](#course-modelling) | Choosing the model per °C and checking it on a twin. |
| [Maths for Earth Scientists](#course-maths) | Linear trends; Bayes. |
:::

Findings send a model back to phase 2, and every station is refitted at the new version.

(campaign-land-extremes-rows)=
## Rows: one capstone per course

Each row is a course across the land extremes campaign. Scroll sideways on a small screen.

:::{table} Rows: one capstone per course.
:label: tbl-campaign-land-extremes-rows
| Course | **0 · Explore** · Discovery, first look | **1 · Reference** · Discovery, ground truth | **2 · Learn** · Discovery, improved | **3 · Monitor** · Monitoring | **4 · Attribute** · Attribution | **5 · Analyse** · Analysis |
| --- | --- | --- | --- | --- | --- | --- |
| **Computing and delivery** |  |  |  |  |  |  |
| [Data structures](#course-data-structures) | Station series as ragged time series with metadata. | Bitemporal records: value, flag, when it applies, when it was recorded. | Block maxima and exceedance tables per station. | The event object: onset, peak, duration, a polygon per day. | The event definition as a record: region, days, statistic. | Return-level cubes: station × level × warming, with intervals. |
| [Algorithms](#course-algorithms) | Day-of-year percentiles with a moving window. | Spike and step tests; nearest neighbours; breakpoint search. | Declustering exceedances; block maxima. | Run detection over days; connected regions over space. | Bootstrap resampling for the ratio's interval. | Aggregation to regions; robust trends. |
| [Databases](#course-databases) | The station archive: schema and ingest. | Corrections with full history, never overwritten. | A results store per model version. | An event store and alert subscriptions. | Attribution records with their protocol version. | Return levels served as materialised views. |
| [Orchestration](#course-orchestration) | Backfill of seventy-five years of stations. | The review queue; reruns when a value is corrected. | A sweep of GEV variants across every station. | A morning schedule plus a forecast trigger. | A rapid-attribution workflow with a deadline. | Reprocessing at frozen versions. |
| [Scientific ML](#course-scientific-ml) | A climatology baseline. | How reliable the quality flags are. | Bayesian GEV: priors, coverage, validation blocked by station. | Forecast calibration: reliability, CRPS. | The ratio with honest uncertainty; sensitivity to the event definition. | A hierarchical spatial model; simulation-based calibration. |
| [Geo-Apps & Serving](#course-geo-apps) | Explorer: station series read from Parquet in the browser. | Labeller: quality review with roles and audit. | Model lab: return levels by version per station. | Watchlist: municipal heat alerts. | Attribution workbench: event definition and review. | Research: return-level maps and notebooks. |
| [Visualisation & Communication](#course-visualisation) | Quicklooks of anomalies with an honest diverging scale. | A series beside its neighbours, so a bad value shows. | Return-level plots with intervals. | An alert map that shows forecast uncertainty. | The ratio and the change in intensity, said plainly. | The heat report for a reviewer, a planner and the public. |
| [Engineering](#course-engineering) | An ingest package tested on real station files. | Quality rules as versioned code. | Reproducible fits with golden outputs. | The daily service deployed and monitored. | The attribution protocol as reviewed code. | A frozen release. |
| **Foundations and theory** |  |  |  |  |  |  |
| [Geospatial foundations](#course-geospatial) | Station coordinates, datums and elevation. | Moved stations; correcting for elevation. | Point against grid: change of support. | Municipal polygons; a satellite pixel against a station. | Defining the event's region; area weights. | Equal-area aggregation for maps. |
| [Operators](#course-operators) | The threshold as an operator on a series. | Quality control as a projection. | The link from covariates to GEV parameters. | The forecast as a map from today to tomorrow. | The counterfactual: shifting the distribution by the warming covariate. | The spatial covariance operator. |
| [Numerical methods](#course-numerical-methods) | Rolling quantiles, computed cheaply. | The cost of a breakpoint search. | Maximum likelihood and profile likelihood. | Interpolating forecasts to stations. | Bootstrap at scale. | HMC for the spatial model. |
| [Mathematical modelling](#course-modelling) | The question: which definition of a heatwave, and why. | Instrument error against climate signal. | The ladder: stationary, non-stationary, spatial. | Forecast skill against persistence as the referee. | Attribution as comparing two worlds. | Choosing the model per °C and checking it on a twin. |
| [Maths for Earth Scientists](#course-maths) | Percentiles; functions of time. | Differences and outliers. | Distributions; extreme values. | Conditional probability. | Ratios of probabilities; logarithms. | Linear trends; Bayes. |
:::

(campaign-land-extremes-refs)=
## Reference and referee

Two things run under every phase. The **reference** loop collects labels: phase 1 makes the first set, and every later phase adds its own kind through the same Labeller and label store. The **referee** is a case where the answer is known, built from a simplified model rather than a toy: series drawn from known extreme-value distributions with a known warming trend, planted errors and breakpoints, and hindcasts of past forecasts. A phase runs on real data only after it passes its referee.

:::{table} Reference and referee.
:label: tbl-campaign-land-extremes-refs
| Phase | Reference: what is labelled | Referee: what must pass first |
| --- | --- | --- |
| **0 · Explore** | Quick flags on suspect values: spike, stuck sensor, wrong units | synthetic series with planted spikes, shifts and stuck values: what the first pass flags and misses |
| **1 · Reference** | Quality flags, breakpoints, event boundaries | breakpoints of known size and date planted in clean series: what share the search recovers |
| **2 · Learn** | Hard cases: stations where model versions disagree | series drawn from a known non-stationary GEV: are the shape and the trend recovered, with honest intervals |
| **3 · Monitor** | Alert outcomes: the heat came, or it did not | hindcasts: past forecasts scored against what happened, before any alert goes out |
| **4 · Attribute** | Reviewer sign-off on the event definition: region, days, statistic | synthetic events from a GEV with a known warming shift: is the ratio recovered, with an honest interval |
| **5 · Analyse** | Checks against an independent grid and a second station network | simulation-based calibration of the spatial model, and leave-one-station-out return levels |
:::

(campaign-land-extremes-apps)=
## One app per phase

The app changes with the task. All six are apps of [geoapps](https://github.com/jejjohnson/geoapps), built in the [Geo-Apps & Serving](#course-geo-apps) course.

```{embed} #fig-course-geo-apps-scene
```

The same six geoapps apps as in the [methane campaign](#campaign-methane), over station data instead of scenes.

:::{table} One app per phase.
:label: tbl-campaign-land-extremes-apps
| App | Phase | What it does here | Geo-Apps chapters |
| --- | --- | --- | --- |
| **Explorer** | Explore (0) | stations, series and percentiles on a map | [ch. 2–5](#course-geo-apps) |
| **Labeller** | Reference (1) | accept or correct values; confirm breakpoints; mark event boundaries | [ch. 9, 12, 13](#course-geo-apps) |
| **Model lab** | Learn (2) | return levels by model version, station by station | [ch. 6, 7, 15](#course-geo-apps) |
| **Watchlist** | Monitor (3) | municipal heat alerts with their forecasts | [ch. 16](#course-geo-apps) |
| **Attribution workbench** | Attribute (4) | event definition, fits, the ratio with its interval, review | [ch. 12–14](#course-geo-apps) |
| **Research** | Analyse (5) | return-level maps, notebooks, the heat report | [ch. 15, 17](#course-geo-apps) |
:::

(campaign-land-extremes-pass)=
## What passes between phases

The thread is history. A station value is never overwritten: a correction is a new record with the date it was made, so a return level in phase 5 can say which corrections, which model and which thresholds it used.

:::{table} What passes between phases.
:label: tbl-campaign-land-extremes-pass
| Artefact | Made in | Used in | Versioned by |
| --- | --- | --- | --- |
| **Station record** | 0 | every phase | value, when it applies, when it was recorded |
| **Quality flag and correction** | 1, and every phase after | 2, 3, 5 | reviewer, rule version, date |
| **Breakpoint** | 1 | 2, 5 | station, date, evidence, reviewer |
| **Thresholds** | 0, 2 | 3 | the climatology period and percentile they came from |
| **Model** | 2 | 3, 4, 5 | model registry: version, training years, scores |
| **Event** | 3 | 4, 5 | definition, forecast that raised it, observed outcome |
| **Attribution statement** | 4 | 5, report | protocol version, model version, reviewer |
| **Archive snapshot** | 5 | 2, report | frozen versions of everything above |
:::

:::{admonition} Sources and status
:class: dropdown
From the artifact "The land-extremes campaign: Spanish heat, six phases, one row per course", 5 December 2026, converted on 8 December 2026. Land-extremes campaign for the GeoStack capstone bank, 5 December 2026. Figures marked illustrative show the logic, not real values; cells are capstone briefs, not finished exercises.
Every section, figure and table of the artifact is here, in its order; the section links at its top became this page's contents.
Changed in conversion: scenes drawn first by a course are embedded from that course's page (databases, geo apps, visualisation), as the plan's figure rule asks; the others became SVG files with their own light and dark colours; course names in the phase tables link to the course pages.
Not linked, because their pages are not on this site yet: nothing.
:::
