---
title: "Capstone bank: one campaign per application"
subtitle: "GeoStack · courses · 5 December 2026"
short_title: "Capstone bank"
description: "Every course ends in a capstone, and every capstone is a row in a campaign: the format the three campaigns share, how projects are scored, and each course's home campaign."
label: "course-capstone-bank"
date: "2026-12-05"
keywords: ["capstone", "campaigns", "GeoBench", "twin experiments", "scoring"]
numbering:
  table: true
---

+++ {"part": "abstract"}

Every course ends in a capstone, and every capstone is a row in a campaign. A campaign is one GeoStack application worked from a first look at the archive to a published answer, in six phases; at each phase the data, the model, the pipeline and the app change, and each course has one piece to build. This page is the entry point: the format every campaign shares, the theory behind how projects are scored, and a link to each application's campaign. All three campaigns are written out, each opening with its physics: methane, land extremes, and the ocean surface region by region. Sensor fusion and calibration are not campaigns of their own: fusion is a band inside the others, and calibration is the referee under every phase. All the courses are on the [course overview](#course-hub), and the libraries each campaign phase runs on are on the [tech stack](#design-tech-stack) page.

+++

(course-capstone-bank-apps)=
## The campaigns

One page per application, so none of them clutters the others.

:::{table} The three campaigns, one per application.
:label: tbl-course-capstone-bank-apps
| Application | What it is | Campaign |
| --- | --- | --- |
| **[Sources](#app-sources)** | the Permian methane: explore the archive, build a reference, learn a detector, monitor, attribute to operators, analyse persistence | [Methane campaign](#campaign-methane) |
| **[Land extremes](#app-land-extremes)** | Spanish summer heat: station archive, quality reference, extreme-value models, municipal alerts, event attribution, return-level change per °C | [Land extremes campaign](#campaign-land-extremes) |
| **[Ocean surface](#app-ocean-surface)** | the surface state (SSH, SST, currents; salinity and colour optional) in eight regions, from the Gulf Stream to the Equatorial Pacific and four upwelling systems, then global; QG and shallow-water twins; an interactive experiment card | [Ocean surface campaign](#campaign-ocean-surface) |
| **[Sensor fusion](#app-sensor-fusion)** | not a campaign: a band inside the others (MSI with HSI for methane, geostationary with polar SST for the ocean, satellite land-surface temperature with stations) | a band, not a page |
| **[Calibration](#app-calibration)** | not a campaign: the referee under every phase, built from the simplest model that is still the real physics | the referee, not a page |
:::

(course-capstone-bank-format)=
## The format: six phases, one row per course

Every campaign has the same six phases. Discovery takes three of them, because a detector has to be bootstrapped from labels that do not exist yet; then monitoring, attribution and analysis. An application leaves a phase empty when it has no use for it: the ocean surface has nothing to attribute.

:::{table} The six phases every campaign shares.
:label: tbl-course-capstone-bank-format
| Phase | Activity | Question | What changes |
| --- | --- | --- | --- |
| **0 · Explore** | discovery | What is in the archive? | batch over years of scenes; no labels yet; an explorer app |
| **1 · Reference** | discovery | What is real? | people decide; a label store with an audit log; a labelling app |
| **2 · Learn** | discovery | Can a model find it? | training, a model registry, reprocessing; loops back to 0 and 1 |
| **3 · Monitor** | monitoring | What is happening at known places? | streaming from every sensor that can see it; misses count; alerts |
| **4 · Attribute** | attribution | Who or what caused it? | outside data (who owns what), a human workflow, notifications |
| **5 · Analyse** | analysis | How much, how often, is it changing? | frozen versions, full reprocessing, reports; findings loop back to 2 |
:::

- **Each phase is a section** giving what the phase needs, its data, model, pipeline and app, what it hands on, and which labels it collects; then one line per course.
- **A row** is one course across the six phases. Your capstone is your course's row on its home application, built in order, each cell on the output of the one before.
- **Reference** is a phase of its own and a loop under every phase: one labelling app and one label store, a different kind of label each time (plume masks, quality flags, alert outcomes).
- **Referee**: before a phase runs on real data, it passes a case where the answer is known. The referee is the simplest model that is still the real physics: quasi-geostrophic or shallow-water runs for the ocean, Gaussian plumes and puffs for trace gases, known extreme-value distributions for heat. Not Lorenz: it is too easy to pass.
- **Fusion** is a band inside a phase, not a campaign: wherever two sensors meet, the phase says how they are combined.
- **One app per phase**, all of them apps of geoapps: explorer, labeller, model lab, watchlist, attribution workbench, research.
- **Versions are the thread.** Every artefact a phase hands on says which retrieval, labels and model made it, so a final total can be traced back.

(course-capstone-bank-examples)=
## Your course: running example and home campaign

Each course follows one example of its own; its capstone is its row in the campaign of the application that example comes from.

:::{table} Each course's running example and home campaign.
:label: tbl-course-capstone-bank-examples
| Layer | Course | Running example | Home campaign |
| --- | --- | --- | --- |
| Foundations | [Maths for Earth Scientists](#course-maths) | Permian methane: the anchor example, told at the top of the methane campaign | [Methane: your row](#campaign-methane) |
| Foundations | [Geospatial foundations](#course-geospatial) | Ocean altimetry: sea-surface height above the ellipsoid and the geoid, along satellite tracks | [Ocean surface: your row](#campaign-ocean-surface) |
| Theory | [Operators](#course-operators) | The Permian plume retrieval as a chain of operators | [Methane: your row](#campaign-methane) |
| Theory | [Numerical methods](#course-numerical-methods) | A quasi-geostrophic ocean model forecasting sea-surface height | [Ocean surface: your row](#campaign-ocean-surface) |
| Theory | [Mathematical modelling](#course-modelling) | Methane retrieval, quantification and persistency, round both cycles | [Methane: your row](#campaign-methane) |
| Theory | [Scientific ML](#course-scientific-ml) | Sea-surface height mapping: OI, 4D-Var and neural mapping, validated and calibrated | [Ocean surface: your row](#campaign-ocean-surface) |
| Computing | [Data structures](#course-data-structures) | The whole methane data model: polar and geostationary scenes, retrievals, plumes, sources, facilities and assets, persistency, model versions, attribution to operators and owners, mitigation and notifications | [Methane: your row](#campaign-methane) |
| Computing | [Algorithms](#course-algorithms) | Sea-surface temperature and marine heatwaves: cloud gaps, spectra, event detection and tracking | [Ocean surface: your row](#campaign-ocean-surface) |
| Computing | [Databases](#course-databases) | A Spanish weather-station archive for heat extremes, corrected with full history and served as return levels | [Land extremes: your row](#campaign-land-extremes) |
| Computing | [Orchestration](#course-orchestration) | The methane pipeline end to end: discovery, monitoring, attribution, analysis | [Methane: your row](#campaign-methane) |
| Computing | [Engineering](#course-engineering) | A sensor-fusion operator library: point-spread, spectral-response and sampling operators with adjoints, tested and shipped | [Methane: your row](#campaign-methane) |
| Delivery | [Visualisation & Communication](#course-visualisation) | Spanish heat extremes: return levels, heatwave days and their uncertainty, for a reviewer, a planner and the public | [Land extremes: your row](#campaign-land-extremes) |
| Delivery | [Geo-Apps & Serving](#course-geo-apps) | geoapps on PlumeViewer's data: validation, attribution, analysis and watchlists, with the loop back to GeoBench | [Methane: your row](#campaign-methane) |
:::

(course-capstone-bank-ladder)=
## Ladder of difficulty

From GeoBench's twin design: each rung adds one source of realism. It applies inside every phase: start on the referee, climb to real data. The bottom rung is the simplest model that is still the real physics (QG or shallow water, Gaussian plume and puff), not Lorenz.

:::{table} The ladder of difficulty: each rung adds one source of realism.
:label: tbl-course-capstone-bank-ladder
| Rung | Where the truth comes from | So that |
| --- | --- | --- |
| **I · Identical twin** | Truth simulated with the same model used to invert it. | error is the method's alone |
| **II · Fraternal twin** | Truth from a richer model (higher resolution, other physics). | model error appears |
| **III · Hybrid** | Simulated signal in real noise, real masks or real scenes. | real data's quirks appear |
| **IV · Real, with a reference** | Controlled releases, withheld observations, held-out years. | scored against the world |
| **V · Independent** | Inventories, other networks, a third sensor. | scored by someone else's measurement |
:::

Sources adds its own transport tiers (I Gaussian plume and puff, II Lagrangian particles, III Eulerian finite volumes, IV coupled transport and radiative transfer, V population), and the [six-step cycle](#bg-modeling-cycle) adds a second axis: simple model, oracle, emulator, emulator-based inference, amortized inference, improve.

[Scientific ML](#course-scientific-ml-bench) teaches the same ladder in chapters 16 and 19, with the chapters that use each rung.

(course-capstone-bank-kinds)=
## Four primitives, four activities

GeoBench's two axes. A primitive is the kind of question, set by where the unknown sits relative to the data; an activity is why it is asked, and decides what a good score measures. The campaign phases are the activities in order, with discovery split into explore, label and learn.

:::{table} The four primitives: where the unknown sits relative to the data.
:label: tbl-course-capstone-bank-kinds
| Primitive | The unknown | Reference | Failure mode |
| --- | --- | --- | --- |
| Interpolation | an observable where it was not observed | withheld observations | smooth where it should be sharp |
| State estimation | a hidden state or parameter behind the data | a simulated truth, an oracle, rare ground truth | a confident answer from a wrong model |
| Forecasting | the state after the data end | the future, once it arrives | skill that collapses after a predictability time |
| Learning a map | an emulator, a missing law, or a code | the simulator; online scores; downstream probes | a map that is right only where it was trained |
:::

:::{table} The four activities: why the question is asked.
:label: tbl-course-capstone-bank-kinds-2
| Activity | Question | Scored by | Reference |
| --- | --- | --- | --- |
| Discovery | is something there that nobody is watching? | probability of detection, false alarms per area | labels on scenes |
| Monitoring | what is happening at known places? | event timing, wait-time coverage | records, including non-detections |
| Attribution | who or what caused it? | link classification, confidence calibration | reviewed links |
| Analysis | how much, how often, how is it changing? | coverage, SBC, budget totals | controlled releases, inventories |
:::

[Scientific ML](#course-scientific-ml-bench) lists the same axes with the chapters that teach each; the columns here are what a campaign needs: the failure mode of each primitive and the reference of each activity.

(course-capstone-bank-cards)=
## GeoBench cards

::::{dropdown} The 32 cards named on the application pages (GeoBench counts 41 in all)
:::{table} The GeoBench cards named on the application pages.
:label: tbl-course-capstone-bank-cards
| Application | Card | Transition | What it scores |
| --- | --- | --- | --- |
| Sources | `atm.met.wind` | Forcing | Effective wind |
| Sources | `atm.met.stability` | Forcing | Atmospheric stability |
| Sources | `atm.turb.dispersion` | Forcing | Turbulence and Lagrangian timescale |
| Sources | `atm.rtm.forward` | Forward RT | Radiance and its Jacobian from a state |
| Sources | `atm.rtm.emulate` | Forward RT | Emulated radiance and Jacobian |
| Sources | `atm.ch4.retrieve` | L1 → L2 | Enhancement per pixel |
| Sources | `atm.ch4.grid` | L2 → L3 | Plume mask |
| Sources | `atm.ch4.emission` | L3 → L4 | Emission rate Q per event (first card to build) |
| Sources | `atm.disp.emulate` | L3 → L4 | Dispersion emulation |
| Sources | `atm.ch4.persistency` | L4 → L5 | Rate, size distribution, wait time, yearly total |
| Sources | `atm.ch4.inventory` | L4 → L5 | Inventory |
| Ocean surface | `ocn.ssh.map` | L3 → L4 | SSH mapping against DUACS, GLORYS12 and withheld along-track data (first card) |
| Ocean surface | `ocn.ssh.forecast` | L4 → L4 | SSH forecast against persistence |
| Ocean surface | `ocn.ssh.derive` | L4 → L5 | Eddy detection: POD, FAR, EKE bias |
| Ocean surface | `ocn.sst.map` | L3 → L4 | SST under real cloud masks |
| Ocean surface | `ocn.sst.forecast` | L4 → L4 | SST forecast |
| Ocean surface | `ocn.sst.derive` | L4 → L5 | Marine heatwaves: POD, FAR, onset error |
| Ocean surface | `ocn.sss.map` | L3 → L4 | SSS mapping |
| Ocean surface | `ocn.oc.map` | L3 → L4 | Ocean-colour mapping |
| Ocean surface | `ocn.oc.derive` | L4 → L5 | BGC-Argo, one float held out at a time |
| Ocean surface | `ocn.qg.emulate` | emulator | FNO and SFNO emulators of QG runs |
| Sensor fusion | `obs.fusion.spatial` | fusion | TROPOMI with EMIT: footprint and PSF differ |
| Sensor fusion | `obs.fusion.temporal` | fusion | Geostationary with polar SST: sampling times differ (first card) |
| Sensor fusion | `obs.fusion.spectral` | fusion | Sentinel-2 with EMIT: spectral response differs |
| Sensor fusion | `obs.fusion.spatiospectral` | fusion | EMIT and 20 m SWIR into a 20 m hyperspectral cube |
| Sensor fusion | `obs.fusion.support` | fusion | Argo and drifters with satellite pixels: change of support |
| Land extremes | `lnd.tx.extremes` | L2 → L4 | Spatial GEV of daily maxima (first card) |
| Land extremes | `lnd.tx.derive` | L4 → L5 | Return-level change per °C of warming |
| Land extremes | `lnd.precip.pot` | L2 → L4 | Point process of precipitation exceedances |
| Calibration | `cal.lgss` | oracle | Linear-Gaussian state space; Kalman smoother is exact (first card) |
| Calibration | `cal.l63` | oracle | Lorenz-63; 4D-Var oracle over about nine Lyapunov times |
| Calibration | `cal.l96` | oracle | Lorenz-96 at 40-D and 72-D |
:::
::::

(course-capstone-bank-interim)=
## Projects until a campaign exists

The earlier grid, one project per course and application. It stays until each application has its campaign page; the Sources column is superseded by the methane campaign.

::::{dropdown} Show the grid
:::{table} One project per course and application, until each application has its campaign.
:label: tbl-course-capstone-bank-interim
| Course | [Sources](#app-sources) · the Permian methane: retrieval to persistence | [Ocean surface](#app-ocean-surface) · SSH, SST, colour: mapping between tracks and forecasting | [Sensor fusion](#app-sensor-fusion) · one sharp field from sensors at different scales | [Land extremes](#app-land-extremes) · Spanish heat extremes and how warming shifts them | [Calibration](#app-calibration) · LGSS, Lorenz-63, Lorenz-96: exact answers |
| --- | --- | --- | --- | --- | --- |
| **Foundations** |  |  |  |  |  |
| [Maths for Earth Scientists](#course-maths) | The Permian Methane Budget (the course capstone) `atm.ch4.emission` | Geostrophic currents from SSH gradients; the Rossby radius sets the eddy scale `ocn.ssh.map` | A sensor as blur then downsample: convolution and its Fourier form `obs.fusion.spatial` | Return periods of Spanish daily maxima from a GEV fitted by hand and in code `lnd.tx.extremes` | A Kalman filter by hand on a linear-Gaussian state space `cal.lgss` |
| [Geospatial foundations](#course-geospatial) | Where, exactly? Positions, times and error budgets for a year of plumes `atm.ch4.grid` | Along-track altimetry: heights, geoid, orbits and time onto a grid (the course capstone) `ocn.ssh.map` | Co-register EMIT and Sentinel-2; change of support between pixels `obs.fusion.spatiospectral` | Station metadata: datums, moved stations, local versus UTC days `lnd.tx.extremes` | Lorenz-96 on a ring: a periodic domain as the simplest grid `cal.l96` |
| **Theory** |  |  |  |  |  |
| [Operators](#course-operators) | The plume forward chain as a composition, with its adjoint run backwards (the course capstone) `atm.ch4.retrieve` | The QG solution operator, and an FNO emulator of it `ocn.qg.emulate` | Sensor operators (PSF, spectral response, sampling) with adjoints `obs.fusion.spectral` | A point-process intensity and its compensator for precipitation exceedances `lnd.precip.pot` | The linear propagator and its Koopman view on the LGSS `cal.lgss` |
| [Numerical methods](#course-numerical-methods) | Transport tiers I–III: Gaussian plume, Lagrangian particles, Eulerian finite volumes `atm.disp.emulate` | A verified QG model forecasting SSH, run backwards by 4D-Var (the course capstone) `ocn.ssh.forecast` | Deconvolution as a regularised solve `obs.fusion.spatial` | Quadrature of the intensity integral `lnd.precip.pot` | 4D-Var with an adjoint on Lorenz-63 `cal.l63` |
| [Mathematical modelling](#course-modelling) | Retrieval → quantification → persistency through the six-step cycle (the course capstone) `atm.ch4.persistency` | Diagnose an SSH misfit with the hypothesis ladder: which rung to revise `ocn.ssh.map` | Oracle, emulator of the sensor operators, amortized fusion `obs.fusion.temporal` | Stationary → non-stationary → spatial GEV: climbing the model ladder `lnd.tx.derive` | The six-step cycle on Lorenz-96, with an exact referee at every step `cal.l96` |
| [Scientific ML](#course-scientific-ml) | A Permian rate you can defend `atm.ch4.emission` | OI, 4D-Var and neural mapping of SSH under blocked validation (the course capstone) `ocn.ssh.map` | A neural process for temporal fusion, checked for calibration `obs.fusion.temporal` | NUTS on a spatial GEV; coverage on held-out station years `lnd.tx.extremes` | Simulation-based calibration of an amortized posterior `cal.lgss` |
| **Computing** |  |  |  |  |  |
| [Data structures](#course-data-structures) | The whole methane data model, scene to notification (the course capstone) `atm.ch4.persistency` | Ragged along-track data, a gridded cube and Argo profiles side by side `ocn.oc.derive` | Carriers for a multi-resolution, multi-band stack `obs.fusion.spatiospectral` | Station series as event tables; block maxima and exceedances `lnd.tx.extremes` | Ensembles and states as pytrees `cal.l96` |
| [Algorithms](#course-algorithms) | The Permian pipeline, end to end `atm.ch4.grid` | Marine heatwaves: gap-filled SST, events detected and tracked (the course capstone) `ocn.sst.derive` | FFT blur and pyramid fusion `obs.fusion.spatial` | Declustering exceedances; detecting heatwave runs `lnd.precip.pot` | Kalman and RTS in O(T) against the dense solve `cal.lgss` |
| [Databases](#course-databases) | The Permian methane database `atm.ch4.inventory` | A matchup database: along-track against gridded products `ocn.ssh.map` | A catalogue of co-located granules from two sensors `obs.fusion.temporal` | A versioned station archive with bitemporal corrections, served as return levels (the course capstone) `lnd.tx.extremes` | A results store: cards, runs, scores and their versions `cal.lgss` |
| [Orchestration](#course-orchestration) | Discovery, monitoring, attribution and analysis, end to end (the course capstone) `atm.ch4.emission` | A year-long assimilation cycle with checkpoints `ocn.ssh.forecast` | Streaming geostationary and polar granules into one fusion run `obs.fusion.temporal` | A sweep of GEV variants across every station `lnd.tx.derive` | The GeoBench engine running the calibration suite nightly `cal.l96` |
| [Engineering](#course-engineering) | permian-detector 1.0 `atm.ch4.retrieve` | A QG model package with conservation tests `ocn.qg.emulate` | The sensor-fusion operator library, tested and released (the course capstone) `obs.fusion.spectral` | A reproducible extremes package with golden outputs `lnd.tx.extremes` | The calibration suite as regression tests in CI `cal.l63` |
| **Delivery** |  |  |  |  |  |
| [Visualisation & Communication](#course-visualisation) | The Permian Methane Budget as a visual report: rate maps, intervals, totals `atm.ch4.inventory` | Eddy and marine-heatwave maps with their uncertainty `ocn.sst.derive` | Before-and-after plates of fused imagery `obs.fusion.spatiospectral` | A Spanish heat report for three readers (the course capstone) `lnd.tx.derive` | Posterior-against-truth plates for the calibration cards `cal.lgss` |
| [Geo-Apps & Serving](#course-geo-apps) | The validation and watchlist apps of geoapps (the course capstone) `atm.ch4.grid` | An SSH map viewer with private SWOT data behind signed URLs `ocn.ssh.map` | A side-by-side viewer for fused and source imagery, tiled on demand `obs.fusion.spatiospectral` | A heat-alert watchlist for municipalities over the station archive `lnd.tx.extremes` | A leaderboard app that rescores the calibration cards on submission `cal.lgss` |
:::
::::

:::{admonition} Sources and status
:class: dropdown
From the artifact "Capstone bank: one campaign per application", 5 December 2026, converted on 8 December 2026. Capstone bank for the GeoStack courses, 5 December 2026. Campaigns and card descriptions follow the application and GeoBench pages of the GeoStack docs as read on this date.
Every section and table of the artifact is here, in its order; the section links at its top became this page's contents.
Not linked, because their pages are not on this site yet: nothing.
:::
