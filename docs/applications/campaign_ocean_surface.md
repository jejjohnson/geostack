---
title: "The ocean-surface campaign: the surface state, region by region, then global"
subtitle: "GeoStack · capstone bank · 5 December 2026"
short_title: "Ocean surface campaign"
description: "The target here is not one variable but the state of the top of the ocean: its height, temperature, currents, and, when you want them, its salinity and colour. The campaign starts by asking what each sensor sees, freezes honest reference sets, learns estimators with more or less physics, runs them daily to watch for eddies, fronts, upwelling and heatwaves, explains each event with a heat budget, a"
label: "campaign-ocean-surface"
date: "2026-12-05"
keywords: ['ocean surface', 'campaign', 'capstone', 'SSH', 'SST']
numbering:
  figure: true
  table: true
---

+++ {"part": "abstract"}

The target here is not one variable but the state of the top of the ocean: its height, temperature, currents, and, when you want them, its salinity and colour. The campaign starts by asking what each sensor sees, freezes honest reference sets, learns estimators with more or less physics, runs them daily to watch for eddies, fronts, upwelling and heatwaves, explains each event with a heat budget, and ends in a reanalysis. It does this region by region, because dynamics, coasts and observation density change everything, and then globally. An interactive card lets you build your own experiment. For the geospatial, numerical-methods, scientific-ML and algorithms courses, their row here is the capstone. The entry point to all the campaigns is the [capstone bank](#course-capstone-bank).

+++

(campaign-ocean-surface-physics)=
## The physics: the ocean surface state

Before the campaign, the thing it estimates. The top of the ocean is one state: its height above the geoid, its temperature, its salinity, its currents, the life in it. The sun heats it and the wind stirs it; eddies are bumps in its height with currents running round them; fronts are where warm meets cold; along some coasts the wind lifts cold, green water to the surface. Every satellite sees one part of that state, some only when the sky is clear, and floats and drifters sample it from inside. This campaign estimates the whole state, region by region and then globally. It is the running example of the geospatial, numerical-methods, scientific-ML and algorithms courses.

:::{figure} ../images/campaign_ocean_surface/physics.svg
:label: fig-campaign-ocean-surface-physics
:alt: The ocean surface state: sun and wind heat and stir the mixed layer; an eddy is a bump in sea-surface height with a ring of current; a front separates warm and cold water; at the coast, upwelling brings cold, nutrient-rich water up; nadir altimeters, SWOT, infrared and microwave SST radiometers see different parts of it, infrared blocked by cloud; Argo floats and drifters measure in the water.
:width: 100%

The ocean surface state: sun and wind heat and stir the mixed layer; an eddy is a bump in sea-surface height with a ring of current; a front separates warm and cold water; at the coast, upwelling brings cold, nutrient-rich water up; nadir altimeters, SWOT, infrared and microwave SST radiometers see different parts of it, infrared blocked by cloud; Argo floats and drifters measure in the water.
:::

:::{table} The numbered markers of the figure above.
:label: tbl-campaign-ocean-surface-physics
| Stage | What has to be right |
| --- | --- |
| 1 · **Heat and wind** | The sun warms the top, the wind stirs and pushes it |
| 2 · **Eddy** | A bump in sea level, with a ring of current around it |
| 3 · **Front** | Warm meets cold; sharp in SST, sharp in currents |
| 4 · **Upwelling** | Wind along a coast lifts cold, nutrient-rich water |
| 5 · **Satellites** | Each sees one part of the state, and some not through cloud |
| 6 · **In situ** | Floats and drifters: few, but inside the water |
:::

Data: CMEMS along-track SSH and DUACS maps; SWOT on AVISO and PO.DAAC; GHRSST L3 SST; SMOS and SMAP salinity; ocean colour; Argo; the Global Drifter Program; ERA5 fluxes.

(campaign-ocean-surface-runex)=
## The campaign at a glance

Six phases from left to right, each shown across regions where they differ. The referee is always a twin: QG or shallow water first, then a high-resolution run sampled like the satellites. Fusion is everywhere, because no sensor sees the whole state.

:::{figure} ../images/campaign_ocean_surface/runex.svg
:label: fig-campaign-ocean-surface-runex
:alt: The ocean-surface campaign in six phases: explore what each sensor sees, freeze reference sets, learn a state estimator, monitor daily with forecasts and events, attribute events to their drivers with a heat budget, analyse a reanalysis region by region and then globally.
:width: 100%

The ocean-surface campaign in six phases: explore what each sensor sees, freeze reference sets, learn a state estimator, monitor daily with forecasts and events, attribute events to their drivers with a heat budget, analyse a reanalysis region by region and then globally.
:::

:::{table} The numbered markers of the figure above.
:label: tbl-campaign-ocean-surface-runex
| Stage | What it is | Where |
| --- | --- | --- |
| 0 · **Explore** | Explorer → coverage of each part of the state | Discovery, first look · [phase 0](#campaign-ocean-surface-ph0) |
| 1 · **Reference** | Labeller → reference set v1 per region | Discovery, ground truth · [phase 1](#campaign-ocean-surface-ph1) |
| 2 · **Learn** | Model lab → a state estimator per region | Discovery, improved · [phase 2](#campaign-ocean-surface-ph2) |
| 3 · **Monitor** | Watchlist → events with onset | Monitoring · [phase 3](#campaign-ocean-surface-ph3) |
| 4 · **Attribute** | Attribution workbench → each event with its drivers and their uncertainty | Attribution · [phase 4](#campaign-ocean-surface-ph4) |
| 5 · **Analyse** | Research → trends with intervals | Analysis · [phase 5](#campaign-ocean-surface-ph5) |
:::

Data: CMEMS along-track SSH and DUACS; SWOT L2 on AVISO and PO.DAAC; GHRSST L3 SST; SMOS and SMAP; ocean colour; Argo; Global Drifter Program; ERA5 fluxes; NATL60 for the Gulf Stream twin. GeoBench cards: ocn.ssh.\*, ocn.sst.\*, ocn.sss.map, ocn.oc.\*, ocn.qg.emulate.

(campaign-ocean-surface-read)=
## How to read it

1. **Each phase section** says what the phase needs, its data, model, pipeline and app, what it hands on, its reference (the labels it collects), its referee (the test with a known answer it must pass first) and, where sensors are combined, the fusion step. Below that, one line per course.
2. **A row** in the table further down is one course across all six phases. A course's capstone is its row on its home campaign, built in order, each cell on the output of the phase before.
3. **The ladder** on the [capstone bank](#course-capstone-bank) applies inside each phase: pass the referee, then climb to real data.

The seven computing and delivery courses carry the build. The foundations and theory courses feed it: their cells are the maths, the operators and the models each phase stands on.

(campaign-ocean-surface-card)=
## Build an experiment

An experiment card is six choices: the region, the parts of the state, the sensors you trust, the input level, the physics and the method.
From them follow what is observed, what will go wrong, which referee to pass first, and which GeoBench cards and course rows the experiment touches; the rules are below, so a card can be written by hand before anything is run.

:::{table} The regions: what each is, and what it breaks first.
:label: tbl-campaign-ocean-surface-card-regions
| Region | Kind | Breaks first | In one line |
| --- | --- | --- | --- |
| **Gulf Stream** | boundary current | little: start here | a western boundary current; a sharp jet that sheds rings; QG describes it well |
| **Mediterranean** | semi-enclosed sea | scale | eddies about 10 km across in radius, coasts and islands everywhere, marine heatwaves, dense Argo |
| **California Current** | upwelling | the coast | wind-driven upwelling; cold filaments that couple SST, colour and SSH; summer low cloud |
| **Canary Current** | upwelling | the coast, and dust | upwelling off Iberia and north-west Africa; Saharan dust biases infrared SST |
| **Humboldt Current** | upwelling | the coast, and ENSO | the most productive upwelling system; persistent low cloud; switched by El Niño |
| **Benguela** | upwelling | the coast | upwelling that meets warm Agulhas water at its southern end |
| **Agulhas and Southern Ocean** | energetic, sparse | data density | the most energetic eddies; rings shed into the Atlantic; few floats, much cloud, sea ice to the south |
| **Equatorial Pacific** | equatorial | geostrophy | the Coriolis parameter goes to zero, so currents from SSH gradients fail; Kelvin and tropical instability waves; ENSO |
| **Global** | global | everything at once | one estimate for the whole ocean, scored region by region |
:::

:::{table} What each sensor observes: ✓ directly, ~ in part.
:label: tbl-campaign-ocean-surface-card-sensors
| Sensor | SSH | SST | Currents | SSS | Chlorophyll |
| --- | --- | --- | --- | --- | --- |
| Nadir altimeters | ✓ |  | ~ |  |  |
| SWOT | ✓ |  | ~ |  |  |
| Infrared SST |  | ✓ |  |  |  |
| Microwave SST |  | ✓ |  |  |  |
| SMOS / SMAP |  |  |  | ✓ |  |
| Ocean colour |  |  |  |  | ✓ |
| Argo |  | ✓ |  | ✓ |  |
| Drifters |  | ~ | ✓ |  |  |
:::

**What will go wrong.** The card warns when:

- the region is the Equatorial Pacific and the physics is QG: geostrophy fails as the Coriolis parameter goes to zero, so use shallow water or an emulator;
- the region is the Equatorial Pacific, currents are in the state and there are no drifters: currents from SSH gradients fail there;
- the region is global and the physics is QG: QG is regional and breaks at the equator, so shallow water or an emulator is the global floor;
- SST is in the state from infrared alone in a cloudy region (Gulf Stream, California, Humboldt, Agulhas, global): add microwave SST or expect long gaps;
- the region is the Canary Current with infrared SST: Saharan dust biases it low, so flag dusty pixels first;
- the region is the Mediterranean, SSH is in the state and SWOT is not: eddies about 10 km across are smaller than the gaps between nadir tracks, so the map comes out too smooth;
- the region has a coast (Mediterranean and the four upwelling systems) and SSH is in the state: altimetry is worst in the coastal band;
- a part of the state has no sensor that sees it: currents need an altimeter or drifters, salinity SMOS/SMAP or Argo, chlorophyll ocean colour;
- chlorophyll comes from ocean colour in a cloudy region: it needs clear sky and daylight;
- the region is Agulhas and the Southern Ocean with no physics: with sparse data the map is mostly the prior;
- the method is 4D-Var with no physics: it needs a dynamical model, and without one it is a static analysis;
- the input is L4: scoring a map against a map hides the interpolation error, so start from L2 or L3 and withhold tracks;
- SST is asked to guide SSH but is not observed;
- an upwelling region has SST but not chlorophyll (a second view of the same filaments), or uses QG (wind along the coast drives upwelling; shallow water with wind stress is the floor).

**Referee first**, by physics:

None
: Sample a QG or shallow-water twin with the real orbits and cloud: what does interpolation alone recover?

QG
: A QG jet in a channel, sampled like the satellites; then a high-resolution run of the region.

Shallow water
: A shallow-water twin with the region's coastline and wind; then a high-resolution run.

Emulator
: Check the emulator against the model it copies on held-out runs before trusting its forecasts.

**GeoBench cards** follow from the choices: SSH gives `ocn.ssh.map`, and `ocn.ssh.forecast` with any physics; SST gives `ocn.sst.map` and `ocn.sst.derive`; SSS `ocn.sss.map`; chlorophyll `ocn.oc.map` and `ocn.oc.derive`; an emulator `ocn.qg.emulate`; infrared with microwave SST `obs.fusion.temporal`; Argo or drifters `obs.fusion.support`.

**Course rows** it touches: always [Geospatial foundations](#course-geospatial); QG or shallow water adds [Numerical methods](#course-numerical-methods) and [Operators](#course-operators); neural mapping or an emulator adds [Scientific ML](#course-scientific-ml); 4D-Var adds Scientific ML and Operators; SST adds [Algorithms](#course-algorithms); more than two sensors add [Engineering](#course-engineering).

```{code-block} text
:caption: The card for the artifact's starting choices.
region:   Gulf Stream
state:    SSH, SST, Currents
sensors:  Nadir, IR SST, Argo
input:    L3
physics:  QG
method:   4D-Var
```

With those choices the card warns that infrared SST is blind under cloud, which storms and fronts bring often here, sets the QG channel jet as the referee, and names `ocn.ssh.map`, `ocn.ssh.forecast`, `ocn.sst.map`, `ocn.sst.derive` and `obs.fusion.support`.

(campaign-ocean-surface-ph0)=
## Phase 0 · Explore

*Discovery, first look*

Needs
: Open archives only

Data
: Along-track SSH from every altimeter and SWOT swaths; infrared and microwave SST; SMOS and SMAP salinity; ocean colour; Argo floats; drifters

Model
: None yet: what each sensor sees of the state, region by region

Pipeline
: A backfill per region and per sensor, into one catalogue

App
: Explorer: tracks, swaths, floats and drifters over a region, day by day

Hands on
: Coverage of each part of the state, per sensor and region

Reference
: Quick flags: bad tracks, cloud-contaminated SST, stuck floats

Referee
: QG and shallow-water twins sampled with the real orbits and the real cloud: what the sampling alone loses

:::{table} Phase 0 · Explore across the regions.
:label: tbl-campaign-ocean-surface-ph0-regions
| Region | What it changes here |
| --- | --- |
| **Gulf Stream** | dense tracks; winter cloud over the jet |
| **Mediterranean** | coasts and islands cut every track short |
| **California Current** | summer low cloud sits on the upwelling |
| **Agulhas and Southern Ocean** | few floats; cloud most of the year |
| **Equatorial Pacific** | wide features, but waves cross a track spacing in days |
:::

:::{figure} ../images/campaign_ocean_surface/ph0.svg
:label: fig-campaign-ocean-surface-ph0
:alt: A world map with the eight regions of the ocean campaign, coloured by family: the Gulf Stream (boundary current), the Mediterranean (semi-enclosed sea), the California, Canary, Humboldt and Benguela upwelling systems, the Agulhas and Southern Ocean (energetic and sparse), and the Equatorial Pacific; each labelled with the assumption it breaks.
:width: 100%

Eight regions, each chosen because it breaks a different assumption. Boxes are approximate; the upwelling systems are a family to compare with each other.
:::

```{embed} #fig-course-geospatial-scene
```

From orbit to map, from the [geospatial foundations](#course-geospatial) course: heights, the geoid, tracks and a grid. The numbers are that course's stages.

### What this phase asks of each course

:::{table} Phase 0 · Explore: what each course builds.
:label: tbl-campaign-ocean-surface-ph0-2
| Course | In this phase |
| --- | --- |
| **Computing and delivery** |  |
| [Data structures](#course-data-structures) | Ragged along-track data, swaths, gridded L3 and float profiles side by side. |
| [Algorithms](#course-algorithms) | Binning tracks onto grids; along-track filtering. |
| [Databases](#course-databases) | A catalogue of granules per sensor and region. |
| [Orchestration](#course-orchestration) | A backfill per region. |
| [Scientific ML](#course-scientific-ml) | A baseline OI and the error the sampling alone causes. |
| [Geo-Apps & Serving](#course-geo-apps) | Explorer: tracks and swaths over a region, in the browser. |
| [Visualisation & Communication](#course-visualisation) | Coverage maps honest about gaps. |
| [Engineering](#course-engineering) | A reader per sensor, tested on real files. |
| **Foundations and theory** |  |
| [Geospatial foundations](#course-geospatial) | Orbits, the geoid and the mean dynamic topography; tracks onto a grid. |
| [Operators](#course-operators) | The observation operator of each sensor. |
| [Numerical methods](#course-numerical-methods) | Interpolation along tracks. |
| [Mathematical modelling](#course-modelling) | The question: which part of the state, for whom. |
| [Maths for Earth Scientists](#course-maths) | Geometry on the sphere; Fourier series. |
:::

Hands on to phase 1, Reference.

(campaign-ocean-surface-ph1)=
## Phase 1 · Reference

*Discovery, ground truth*

Needs
: The catalogue (0)

Data
: One altimeter withheld at a time; drifters for currents; Argo for SST and SSS; tide gauges at the coast

Model
: Rules for what may be withheld: blocked in space and time, never seen by a model

Pipeline
: Freeze each reference set before any model runs; version it

App
: Labeller: flag bad data; draw eddy outlines, fronts and upwelling filaments

Hands on
: Reference set v1 per region

Reference
: Eddy outlines, front positions, upwelling events, quality flags

Referee
: twins where the truth is known everywhere: is the score on a withheld satellite a fair stand-in for the error over the whole field

:::{table} Phase 1 · Reference across the regions.
:label: tbl-campaign-ocean-surface-ph1-regions
| Region | What it changes here |
| --- | --- |
| **Mediterranean** | Argo is dense enough to withhold floats too |
| **Agulhas and Southern Ocean** | too few floats to spare; the withheld altimeter carries the load |
| **California Current** | coastal moorings and gliders as extra reference |
:::

:::{figure} ../images/campaign_ocean_surface/ph1.svg
:label: fig-campaign-ocean-surface-ph1
:alt: A matrix of sensors against parts of the ocean surface state: altimeters see SSH and, partly, currents; infrared and microwave radiometers see SST; SMOS and SMAP see salinity; ocean colour sees chlorophyll; Argo sees SST and salinity; drifters see currents and partly SST. Notes give what limits each variable.
:width: 100%

Which sensor sees which part of the state. Resolutions are typical orders of magnitude, not specifications.
:::

### What this phase asks of each course

:::{table} Phase 1 · Reference: what each course builds.
:label: tbl-campaign-ocean-surface-ph1-2
| Course | In this phase |
| --- | --- |
| **Computing and delivery** |  |
| [Data structures](#course-data-structures) | Reference splits as manifests that no model may read. |
| [Algorithms](#course-algorithms) | Blocked sampling in space and time. |
| [Databases](#course-databases) | Reference sets frozen with versions. |
| [Orchestration](#course-orchestration) | Freezing splits as a pipeline step. |
| [Scientific ML](#course-scientific-ml) | Is the withheld-satellite score honest? |
| [Geo-Apps & Serving](#course-geo-apps) | Labeller: eddy outlines and quality flags. |
| [Visualisation & Communication](#course-visualisation) | A track against the map that should match it. |
| [Engineering](#course-engineering) | The splitting logic, versioned. |
| **Foundations and theory** |  |
| [Geospatial foundations](#course-geospatial) | Coastal masks; distance to the coast. |
| [Operators](#course-operators) | Withholding as a masking operator. |
| [Numerical methods](#course-numerical-methods) | Designing the samples. |
| [Mathematical modelling](#course-modelling) | What counts as truth when there is none. |
| [Maths for Earth Scientists](#course-maths) | Sampling and aliasing. |
:::

Hands on to phase 2, Learn.

(campaign-ocean-surface-ph2)=
## Phase 2 · Learn

*Discovery, improved*

Needs
: Reference set (1); loops back to 0 and 1

Data
: The reference splits; winds and air–sea fluxes as forcing

Model
: Optimal interpolation, then 4D-Var with QG or shallow water, then neural mapping; one variable, then several together

Pipeline
: Train per region, score leave one satellite out (ocn.ssh.map), register

App
: Model lab: maps, spectra and error maps by version and region

Hands on
: A state estimator per region, and the regions where it fails

Reference
: Hard cases: where versions disagree most

Referee
: QG and shallow-water twins first, then a high-resolution model run (NATL60 for the Gulf Stream) sampled like the satellites

Fusion
: SST fronts guiding SSH; nadir altimeters with SWOT

:::{table} Phase 2 · Learn across the regions.
:label: tbl-campaign-ocean-surface-ph2-regions
| Region | What it changes here |
| --- | --- |
| **Gulf Stream** | QG fits, so 4D-Var earns its cost |
| **Mediterranean** | resolution matters more than physics |
| **California Current** | wind forcing has to enter the model |
| **Equatorial Pacific** | QG fails; shallow water or a learned model |
:::

:::{figure} ../images/campaign_ocean_surface/ph2.svg
:label: fig-campaign-ocean-surface-ph2
:alt: A twin experiment: run a model (QG, shallow water or a high-resolution run), sample it with the real orbits, swaths and cloud, map it back with the method under test, and score it against the truth everywhere. Underneath, the ladder from a QG twin to shallow water, a high-resolution run and real data.
:width: 100%

The twin loop behind every referee. Its bottom rung is QG or shallow water, not Lorenz: the simplest model that is still the ocean.
:::

```{embed} #fig-course-numerical-methods-scene
```

The QG model, from the [numerical methods](#course-numerical-methods) course. The numbers are that course's stages.

```{embed} #fig-course-scientific-ml-scene
```

SSH mapping compared, from the [scientific ML](#course-scientific-ml) course: OI, 4D-Var with QG and a neural mapper, scored on a withheld satellite. The numbers are that course's stages.

### What this phase asks of each course

:::{table} Phase 2 · Learn: what each course builds.
:label: tbl-campaign-ocean-surface-ph2-2
| Course | In this phase |
| --- | --- |
| **Computing and delivery** |  |
| [Data structures](#course-data-structures) | The state as a pytree of fields with masks, one per variable. |
| [Algorithms](#course-algorithms) | Optimal interpolation as a solve; patches with halos. |
| [Databases](#course-databases) | A matchup database: maps against withheld tracks. |
| [Orchestration](#course-orchestration) | Sweeps across regions and methods. |
| [Scientific ML](#course-scientific-ml) | 4D-Var against neural mapping; several variables together; calibration. |
| [Geo-Apps & Serving](#course-geo-apps) | Model lab: maps and spectra by version. |
| [Visualisation & Communication](#course-visualisation) | Spectra and error maps. |
| [Engineering](#course-engineering) | The estimator packaged with a config per region. |
| **Foundations and theory** |  |
| [Geospatial foundations](#course-geospatial) | A grid per region: projection, and resolution against the Rossby radius. |
| [Operators](#course-operators) | The QG and shallow-water solution operators, with their adjoints. |
| [Numerical methods](#course-numerical-methods) | QG and shallow-water solvers; time stepping; minimising the 4D-Var cost. |
| [Mathematical modelling](#course-modelling) | The ladder: no physics, QG, shallow water, emulator. |
| [Maths for Earth Scientists](#course-maths) | PDEs and linear algebra. |
:::

Hands on to phase 3, Monitor.

(campaign-ocean-surface-ph3)=
## Phase 3 · Monitor

*Monitoring*

Needs
: An estimator per region (2)

Data
: Near-real-time tracks and swaths, infrared and microwave SST, winds

Model
: A daily state and a seven-day forecast; events read off the state: eddies, fronts, upwelling, marine heatwaves

Pipeline
: A daily cycle per region, with a latency target

App
: Watchlist: alerts per marine region

Hands on
: Events with onset, duration and intensity, each with the state that showed it

Reference
: Event outcomes: confirmed or not

Referee
: hindcasts scored against persistence and climatology before any alert goes out

Fusion
: geostationary SST every hour with polar SST; microwave under cloud

:::{table} Phase 3 · Monitor across the regions.
:label: tbl-campaign-ocean-surface-ph3-regions
| Region | What it changes here |
| --- | --- |
| **Mediterranean** | marine heatwaves |
| **California Current** | upwelling events from the wind |
| **Canary Current** | upwelling, with dust flags on SST |
| **Gulf Stream** | rings detaching from the jet |
| **Equatorial Pacific** | tropical instability waves |
| **Agulhas and Southern Ocean** | Agulhas rings shed |
:::

```{embed} #fig-course-algorithms-scene
```

Marine heatwaves from SST, from the [algorithms](#course-algorithms) course: gaps filled, events detected and tracked. The numbers are that course's stages.

```{embed} #fig-course-engineering-scene
```

Sensor fusion as a band inside Monitor, from the [engineering](#course-engineering) course: sensors with different footprints, bands and times combined into one field. The numbers are that course's stages.

### What this phase asks of each course

:::{table} Phase 3 · Monitor: what each course builds.
:label: tbl-campaign-ocean-surface-ph3-2
| Course | In this phase |
| --- | --- |
| **Computing and delivery** |  |
| [Data structures](#course-data-structures) | Events from the state: eddy contours, front lines, upwelling polygons. |
| [Algorithms](#course-algorithms) | Eddy detection and tracking; heatwave runs; fronts. |
| [Databases](#course-databases) | An event store per region. |
| [Orchestration](#course-orchestration) | The daily cycle with its forecast. |
| [Scientific ML](#course-scientific-ml) | Forecast skill against persistence. |
| [Geo-Apps & Serving](#course-geo-apps) | Watchlist: marine-region alerts. |
| [Visualisation & Communication](#course-visualisation) | Alert maps with uncertainty. |
| [Engineering](#course-engineering) | The daily service, deployed and monitored. |
| **Foundations and theory** |  |
| [Geospatial foundations](#course-geospatial) | Co-locating swaths, geostationary and polar pixels. |
| [Operators](#course-operators) | The forecast operator, and an emulator of it. |
| [Numerical methods](#course-numerical-methods) | Stable forecasts; the CFL limit. |
| [Mathematical modelling](#course-modelling) | Persistence as the forecast to beat. |
| [Maths for Earth Scientists](#course-maths) | Time stepping ODEs. |
:::

Hands on to phase 4, Attribute.

(campaign-ocean-surface-ph4)=
## Phase 4 · Attribute

*Attribution*

Needs
: Events (3) and the state that showed them

Data
: Currents, SST and mixed-layer depth from the state and Argo; air–sea heat fluxes from a reanalysis

Model
: A mixed-layer heat budget: surface flux, advection, mixing at the base; warming's share from a baseline

Pipeline
: One protocol per event: define it, close the budget, review

App
: Attribution workbench: budget terms with intervals, review

Hands on
: Each event with its drivers and their uncertainty

Reference
: Reviewer sign-off on the event and the budget

Referee
: a twin where every budget term is known: does the budget close

:::{table} Phase 4 · Attribute across the regions.
:label: tbl-campaign-ocean-surface-ph4-regions
| Region | What it changes here |
| --- | --- |
| **Mediterranean** | expect the surface flux to dominate; test it |
| **Gulf Stream** | expect advection by the jet and rings |
| **California Current** | expect the wind, through upwelling |
| **Equatorial Pacific** | expect the phase of ENSO |
:::

:::{figure} ../images/campaign_ocean_surface/ph4.svg
:label: fig-campaign-ocean-surface-ph4
:alt: Three mixed-layer heat budgets, illustrative: a Mediterranean heatwave driven mostly by surface flux, a Gulf Stream warm event driven mostly by advection, and an upwelling cooling driven mostly by mixing at the base; each term with an interval and a small residual.
:width: 100%

What attribution means for the ocean: closing a heat budget and asking which term made the event.
:::

### What this phase asks of each course

:::{table} Phase 4 · Attribute: what each course builds.
:label: tbl-campaign-ocean-surface-ph4-2
| Course | In this phase |
| --- | --- |
| **Computing and delivery** |  |
| [Data structures](#course-data-structures) | Budget terms as aligned fields on one grid. |
| [Algorithms](#course-algorithms) | Integrating the budget over the mixed layer. |
| [Databases](#course-databases) | Attribution records with their protocol. |
| [Orchestration](#course-orchestration) | A workflow per event. |
| [Scientific ML](#course-scientific-ml) | Uncertainty on each budget term. |
| [Geo-Apps & Serving](#course-geo-apps) | Attribution workbench: budget terms and review. |
| [Visualisation & Communication](#course-visualisation) | Budget bars with intervals. |
| [Engineering](#course-engineering) | Budget code, reviewed. |
| **Foundations and theory** |  |
| [Geospatial foundations](#course-geospatial) | Mixed-layer depth and area weights. |
| [Operators](#course-operators) | The budget as a sum of operators on the state. |
| [Numerical methods](#course-numerical-methods) | Integrating the budget in depth. |
| [Mathematical modelling](#course-modelling) | Competing drivers as hypotheses. |
| [Maths for Earth Scientists](#course-maths) | Conservation of heat; integrals. |
:::

Hands on to phase 5, Analyse.

(campaign-ocean-surface-ph5)=
## Phase 5 · Analyse

*Analysis*

Needs
: Everything above, at frozen versions; findings loop back to 2

Data
: The frozen archive of states, events and budgets

Model
: A reanalysis of the surface state; eddy energy, heatwave trends, upwelling indices; regions joined into one global estimate

Pipeline
: Reprocess region by region, then globally, with provenance

App
: Research: compare regions and versions; an atlas

Hands on
: Trends with intervals; one global state scored region by region

Reference
: Checks against independent products and held-out years

Referee
: coverage and simulation-based calibration on a global twin

Fusion
: every sensor in one state

### What this phase asks of each course

:::{table} Phase 5 · Analyse: what each course builds.
:label: tbl-campaign-ocean-surface-ph5
| Course | In this phase |
| --- | --- |
| **Computing and delivery** |  |
| [Data structures](#course-data-structures) | A multi-region, multi-version state archive. |
| [Algorithms](#course-algorithms) | Spectra, eddy energy, trends. |
| [Databases](#course-databases) | The reanalysis served as tiles and time series. |
| [Orchestration](#course-orchestration) | Regional, then global, reprocessing. |
| [Scientific ML](#course-scientific-ml) | Coverage, simulation-based calibration, transfer between regions. |
| [Geo-Apps & Serving](#course-geo-apps) | Research: regions compared side by side. |
| [Visualisation & Communication](#course-visualisation) | A regional atlas. |
| [Engineering](#course-engineering) | A frozen release per region. |
| **Foundations and theory** |  |
| [Geospatial foundations](#course-geospatial) | Regional to global: equal-area grids and the poles. |
| [Operators](#course-operators) | The reanalysis as one large inverse. |
| [Numerical methods](#course-numerical-methods) | Ensembles and long runs. |
| [Mathematical modelling](#course-modelling) | Choosing a model per region and checking it on a twin. |
| [Maths for Earth Scientists](#course-maths) | Statistics, trends, Bayes. |
:::

Findings send an estimator back to phase 2, and the regions are reprocessed.

(campaign-ocean-surface-rows)=
## Rows: one capstone per course

Each row is a course across the ocean surface campaign. Scroll sideways on a small screen.

:::{table} Rows: one capstone per course.
:label: tbl-campaign-ocean-surface-rows
| Course | **0 · Explore** · Discovery, first look | **1 · Reference** · Discovery, ground truth | **2 · Learn** · Discovery, improved | **3 · Monitor** · Monitoring | **4 · Attribute** · Attribution | **5 · Analyse** · Analysis |
| --- | --- | --- | --- | --- | --- | --- |
| **Computing and delivery** |  |  |  |  |  |  |
| [Data structures](#course-data-structures) | Ragged along-track data, swaths, gridded L3 and float profiles side by side. | Reference splits as manifests that no model may read. | The state as a pytree of fields with masks, one per variable. | Events from the state: eddy contours, front lines, upwelling polygons. | Budget terms as aligned fields on one grid. | A multi-region, multi-version state archive. |
| [Algorithms](#course-algorithms) | Binning tracks onto grids; along-track filtering. | Blocked sampling in space and time. | Optimal interpolation as a solve; patches with halos. | Eddy detection and tracking; heatwave runs; fronts. | Integrating the budget over the mixed layer. | Spectra, eddy energy, trends. |
| [Databases](#course-databases) | A catalogue of granules per sensor and region. | Reference sets frozen with versions. | A matchup database: maps against withheld tracks. | An event store per region. | Attribution records with their protocol. | The reanalysis served as tiles and time series. |
| [Orchestration](#course-orchestration) | A backfill per region. | Freezing splits as a pipeline step. | Sweeps across regions and methods. | The daily cycle with its forecast. | A workflow per event. | Regional, then global, reprocessing. |
| [Scientific ML](#course-scientific-ml) | A baseline OI and the error the sampling alone causes. | Is the withheld-satellite score honest? | 4D-Var against neural mapping; several variables together; calibration. | Forecast skill against persistence. | Uncertainty on each budget term. | Coverage, simulation-based calibration, transfer between regions. |
| [Geo-Apps & Serving](#course-geo-apps) | Explorer: tracks and swaths over a region, in the browser. | Labeller: eddy outlines and quality flags. | Model lab: maps and spectra by version. | Watchlist: marine-region alerts. | Attribution workbench: budget terms and review. | Research: regions compared side by side. |
| [Visualisation & Communication](#course-visualisation) | Coverage maps honest about gaps. | A track against the map that should match it. | Spectra and error maps. | Alert maps with uncertainty. | Budget bars with intervals. | A regional atlas. |
| [Engineering](#course-engineering) | A reader per sensor, tested on real files. | The splitting logic, versioned. | The estimator packaged with a config per region. | The daily service, deployed and monitored. | Budget code, reviewed. | A frozen release per region. |
| **Foundations and theory** |  |  |  |  |  |  |
| [Geospatial foundations](#course-geospatial) | Orbits, the geoid and the mean dynamic topography; tracks onto a grid. | Coastal masks; distance to the coast. | A grid per region: projection, and resolution against the Rossby radius. | Co-locating swaths, geostationary and polar pixels. | Mixed-layer depth and area weights. | Regional to global: equal-area grids and the poles. |
| [Operators](#course-operators) | The observation operator of each sensor. | Withholding as a masking operator. | The QG and shallow-water solution operators, with their adjoints. | The forecast operator, and an emulator of it. | The budget as a sum of operators on the state. | The reanalysis as one large inverse. |
| [Numerical methods](#course-numerical-methods) | Interpolation along tracks. | Designing the samples. | QG and shallow-water solvers; time stepping; minimising the 4D-Var cost. | Stable forecasts; the CFL limit. | Integrating the budget in depth. | Ensembles and long runs. |
| [Mathematical modelling](#course-modelling) | The question: which part of the state, for whom. | What counts as truth when there is none. | The ladder: no physics, QG, shallow water, emulator. | Persistence as the forecast to beat. | Competing drivers as hypotheses. | Choosing a model per region and checking it on a twin. |
| [Maths for Earth Scientists](#course-maths) | Geometry on the sphere; Fourier series. | Sampling and aliasing. | PDEs and linear algebra. | Time stepping ODEs. | Conservation of heat; integrals. | Statistics, trends, Bayes. |
:::

(campaign-ocean-surface-refs)=
## Reference and referee

Two things run under every phase. The **reference** loop collects labels: phase 1 makes the first set, and every later phase adds its own kind through the same Labeller and label store. The **referee** is a case where the answer is known, built from a simplified model rather than a toy: QG and shallow-water twins sampled with the real orbits and cloud, then high-resolution model runs such as NATL60; never Lorenz. A phase runs on real data only after it passes its referee.

:::{table} Reference and referee.
:label: tbl-campaign-ocean-surface-refs
| Phase | Reference: what is labelled | Referee: what must pass first |
| --- | --- | --- |
| **0 · Explore** | Quick flags: bad tracks, cloud-contaminated SST, stuck floats | QG and shallow-water twins sampled with the real orbits and the real cloud: what the sampling alone loses |
| **1 · Reference** | Eddy outlines, front positions, upwelling events, quality flags | twins where the truth is known everywhere: is the score on a withheld satellite a fair stand-in for the error over the whole field |
| **2 · Learn** | Hard cases: where versions disagree most | QG and shallow-water twins first, then a high-resolution model run (NATL60 for the Gulf Stream) sampled like the satellites |
| **3 · Monitor** | Event outcomes: confirmed or not | hindcasts scored against persistence and climatology before any alert goes out |
| **4 · Attribute** | Reviewer sign-off on the event and the budget | a twin where every budget term is known: does the budget close |
| **5 · Analyse** | Checks against independent products and held-out years | coverage and simulation-based calibration on a global twin |
:::

(campaign-ocean-surface-apps)=
## One app per phase

The app changes with the task. All six are apps of [geoapps](https://github.com/jejjohnson/geoapps), built in the [Geo-Apps & Serving](#course-geo-apps) course.

```{embed} #fig-course-geo-apps-scene
```

The same six geoapps apps as in the other campaigns, over gridded states and tracks.

:::{table} One app per phase.
:label: tbl-campaign-ocean-surface-apps
| App | Phase | What it does here | Geo-Apps chapters |
| --- | --- | --- | --- |
| **Explorer** | Explore (0) | tracks, swaths, floats and drifters over a region | [ch. 2–5](#course-geo-apps) |
| **Labeller** | Reference (1) | flag bad data; draw eddies, fronts and filaments | [ch. 9, 12, 13](#course-geo-apps) |
| **Model lab** | Learn (2) | maps, spectra and error maps by version and region | [ch. 6, 7, 15](#course-geo-apps) |
| **Watchlist** | Monitor (3) | alerts per marine region | [ch. 16](#course-geo-apps) |
| **Attribution workbench** | Attribute (4) | budget terms with intervals; review | [ch. 12–14](#course-geo-apps) |
| **Research** | Analyse (5) | compare regions and versions; the atlas | [ch. 15, 17](#course-geo-apps) |
:::

(campaign-ocean-surface-pass)=
## What passes between phases

The thread is the twin as much as the version: every estimate says which twin it passed, at which resolution, before it touched real data.

:::{table} What passes between phases.
:label: tbl-campaign-ocean-surface-pass
| Artefact | Made in | Used in | Versioned by |
| --- | --- | --- | --- |
| **Granule (track, swath, profile)** | 0 | 1, 2, 3 | sensor, processing version, region |
| **Reference split** | 1 | 2, 5 | what was withheld, when it was frozen |
| **Twin run** | every phase | every referee | model, resolution, forcing, seed |
| **State estimator** | 2 | 3, 5 | method, physics, variables, region, scores |
| **Daily state** | 3 | 4, 5 | estimator version, inputs used, latency |
| **Event** | 3 | 4, 5 | type, region, the state version that showed it |
| **Budget** | 4 | 5 | flux product, mixed-layer source, protocol version |
| **Reanalysis snapshot** | 5 | 2, atlas | frozen versions of everything above |
:::

:::{admonition} Sources and status
:class: dropdown
From the artifact "The ocean-surface campaign: the surface state, region by region, then global", 5 December 2026, converted on 8 December 2026. Ocean-surface campaign for the GeoStack capstone bank, 5 December 2026. Region boxes, resolutions and budget values are indicative or illustrative; cells are capstone briefs, not finished exercises.
Every section, figure and table of the artifact is here, in its order; the section links at its top became this page's contents.
Changed in conversion: scenes drawn first by a course are embedded from that course's page (algorithms, engineering, geo apps, geospatial, numerical methods, scientific ml), as the plan's figure rule asks; the others became SVG files with their own light and dark colours; course names in the phase tables link to the course pages; the interactive experiment builder is written out as the rules it applies, with the card for its starting choices.
Not linked, because their pages are not on this site yet: nothing.
:::
