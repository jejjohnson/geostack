---
title: "Five applications of the stack"
subtitle: "GeoStack · design note · 3 December 2026"
short_title: "Application stack"
description: "Sources from retrieval to persistence, the ocean surface, sensor fusion, land extremes and calibration, each run end to end with its own suite of benchmark cards. This page holds what they share; each application has its own page, and how a score is made is GeoBench. The method lenses they stand on are on Five Lenses."
label: "app-application-stack"
date: "2026-12-03"
---

+++ {"part": "abstract"}

Sources from retrieval to persistence, the ocean surface, sensor fusion, land extremes and calibration, each run end to end with its own suite of benchmark cards. This page holds what they share; each application has its own page, and how a score is made is [GeoBench](#lens-geobench). The method lenses they stand on are on [Five Lenses](#lens-five-lenses).

+++

<div class="gs-legend" aria-label="Shelves">
<div><span class="gs-chip gs-describe"></span><span class="gs-k gs-describe">describe</span><span class="gs-who">mathax</span></div>
<div><span class="gs-chip gs-fit"></span><span class="gs-k gs-fit">fit</span><span class="gs-who">inferax, pyrox</span></div>
<div><span class="gs-chip gs-physics"></span><span class="gs-k gs-physics">physics</span><span class="gs-who">GeoNumerics</span></div>
<div><span class="gs-chip gs-data"></span><span class="gs-k gs-data">data</span><span class="gs-who">GeoStack (geotoolz)</span></div>
<div><span class="gs-chip gs-assemble"></span><span class="gs-k gs-assemble">assemble</span><span class="gs-who">GeoModels</span></div>
<div><span class="gs-chip gs-orch"></span><span class="gs-k gs-orch">orchestrate</span><span class="gs-who">pipekit</span></div>
<div><span class="gs-chip gs-chip-dash"></span><span class="gs-who">dashed, numbered: off the shelf the lens expects, or no library yet</span></div>
<div><span class="gs-badge gs-badge-d">D</span><span class="gs-who">handed to the <a href="#lens-data-engineering">data-engineering lens</a></span></div>
<div><span class="gs-badge gs-badge-p">P</span><span class="gs-who">has a probabilistic-numerics counterpart</span></div>
</div>

(fig-app-application-stack-2)=
::::{grid} 1 2 3 3

:::{card} Sources
:link: sources.md
a trace from a source: retrieval, plume, persistence · 11 cards
:::

:::{card} Ocean surface
:link: ocean_surface.md
SSH, SST, SSS and ocean colour from L1 to L5 · 19 cards
:::

:::{card} Sensor and observation fusion
:link: sensor_fusion.md
one field from sensors at different scales · 5 cards
:::

:::{card} Land extremes
:link: land_extremes.md
the tail of a field, and how warming moves it · 3 cards
:::

:::{card} Calibration
:link: calibration.md
exact oracles that test the engine · 3 cards
:::

::::

(app-application-stack-what)=
## An application is a set of questions

An application is not a library or a dataset: it is a set of questions that share data, a model ladder and a decision. GeoBench pins a question by four things, the estimand $\gvect{\psi}$, the evidence $\vect{y}$, the conditions $c$ and the decision $d$ it serves ([GeoBench](#lens-geobench)). Its **primitive** follows from where $\gvect{\psi}$ sits relative to $\vect{y}$, and its **activity** from $d$. The same estimand can make several questions: an emission rate asked for an inventory and asked for an alert are scored differently.

Every geoscience question asks for one of four things. Interpolation asks for an observable where it was not observed; state estimation for something hidden behind the data (a state, a parameter, a source); forecasting for what comes after the data ends; and the fourth for a map, learned from a simulator (emulation), from observations (identification) or from nothing (representation). Each application exercises a few of them:

| Application | Interpolation | State estimation | Forecasting | Emulation | Identification | Representation | Activities |
|---|---|---|---|---|---|---|---|
| [Sources](#app-sources) | ● | ● | ● | ● |  |  | discovery, monitoring, attribution, analysis |
| [Ocean surface](#app-ocean-surface) | ● | ● | ● | ● | ○ |  | analysis, monitoring |
| [Sensor fusion](#app-sensor-fusion) | ● |  |  |  |  | ○ | monitoring, analysis |
| [Land extremes](#app-land-extremes) | ● | ● |  |  |  |  | analysis, attribution |
| [Calibration](#app-calibration) |  | ● | ● |  |  |  | none: it tests the engine |

● a card tests it · ○ a question the theory asks that no card tests yet (see [the last section](#app-application-stack-untested)).

Calibration is the odd one out. Its questions belong to no domain: a linear-Gaussian state space and two Lorenz systems whose answers are known exactly, so any failure is the engine's. It is the proving ground the other four stand on, and it is built first.

(app-application-stack-levels)=
## Where each one runs on the level ladder

A benchmark scores one arrow between two levels, not a variable. The applications cover different stretches of the ladder, and the same five arrows recur in all of them.

(fig-app-application-stack-3)=
::::{div}
:class: gs-figure

<div class="gs-scroll"><div class="gs-app-lv" aria-label="Which level transitions each application scores">
<div class="gs-app-lv-row gs-app-lv-head"><span></span><span class="gs-app-lv-axis"><span>state</span><span>L0</span><span>L1</span><span>L2</span><span>L3</span><span>L4</span><span>L5</span></span></div>
<div class="gs-app-lv-row"><span class="gs-app-lv-name"><span class="gs-name">Sources</span><span class="gs-q">retrieve, mask, quantify, persist</span></span><span class="gs-app-lv-track"><span class="gs-app-lv-base"></span><span class="gs-app-lv-arc" style="left:7.14%;width:28.57%"></span><span class="gs-app-lv-seg" style="left:35.71%;width:57.15%"></span><span class="gs-app-lv-nodes"><span></span><span></span><span></span><span></span><span></span><span></span><span></span></span></span></div>
<div class="gs-app-lv-row"><span class="gs-app-lv-name"><span class="gs-name">Ocean surface</span><span class="gs-q">retrieve, grid, map, forecast, derive</span></span><span class="gs-app-lv-track"><span class="gs-app-lv-base"></span><span class="gs-app-lv-seg" style="left:35.71%;width:57.15%"></span><span class="gs-app-lv-loop" style="left:78.57%">↻</span><span class="gs-app-lv-nodes"><span></span><span></span><span></span><span></span><span></span><span></span><span></span></span></span></div>
<div class="gs-app-lv-row"><span class="gs-app-lv-name"><span class="gs-name">Sensor fusion</span><span class="gs-q">fuse radiances and products</span></span><span class="gs-app-lv-track"><span class="gs-app-lv-base"></span><span class="gs-app-lv-seg" style="left:35.71%;width:28.58%"></span><span class="gs-app-lv-nodes"><span></span><span></span><span></span><span></span><span></span><span></span><span></span></span></span></div>
<div class="gs-app-lv-row"><span class="gs-app-lv-name"><span class="gs-name">Land extremes</span><span class="gs-q">extract, fit the tail, attribute</span></span><span class="gs-app-lv-track"><span class="gs-app-lv-base"></span><span class="gs-app-lv-seg" style="left:35.71%;width:14.29%"></span><span class="gs-app-lv-arc" style="left:50%;width:28.57%"></span><span class="gs-app-lv-seg" style="left:78.57%;width:14.29%"></span><span class="gs-app-lv-nodes"><span></span><span></span><span></span><span></span><span></span><span></span><span></span></span></span></div>
<div class="gs-app-lv-row"><span class="gs-app-lv-name"><span class="gs-name">Calibration</span><span class="gs-q">state to state, no levels</span></span><span class="gs-app-lv-track"><span class="gs-app-lv-base"></span><span class="gs-app-lv-loop" style="left:7.14%">↻</span><span class="gs-app-lv-nodes"><span></span><span></span><span></span><span></span><span></span><span></span><span></span></span></span></div>
</div></div>

:::{div}
:class: gs-figcap
Purple segments are transitions some card scores; the loop at L4 is the ocean forecast, and the loop at the left is calibration's state-to-state problem. An arc skips a level: Sources starts at the state that makes the radiance, before L0, and land extremes skip L3, because stations map straight to a field.
:::
::::

| Transition | Task | What the estimator does | Oracle with a synthetic truth | How it usually fails |
|---|---|---|---|---|
| L1 → L2 | retrieve | inverts a radiative-transfer or emission model per pixel | optimal estimation with the true forward model | learns the training surface, not the physics |
| L2 → L3 | grid | bins scattered measurements onto a grid, with an uncertainty per cell | the exact block average of the truth | footprint and time-window mismatch |
| L3 → L4 | map | fills gaps and analyses the whole field, often with a dynamical prior | an exact GP, or strong-constraint 4D-Var | over-smoothing: low RMSE, wrong spectrum |
| L4 → L4 | forecast | advances the analysed state in time | a truth run of the same model | skill that collapses after a Lyapunov time |
| L4 → L5 | derive | extracts features, events or statistics, with their uncertainty | the same product computed on the truth | upstream errors compound; the uncertainty is dropped |

L0 → L1, calibration of the instrument, stays out of scope: it is instrument engineering, and no library owns it. The levels follow the data-levels skill; the arrows are from the GeoBench catalogue.

(app-application-stack-one-product-line-for-every-sensor)=
### One product line for every sensor

(fig-app-application-stack-4)=
::::{div}
:class: gs-figure

<div class="gs-flow gs-flow-levels gs-as-line" aria-label="One product line for every sensor, from finding the data to running at scale">
<div class="gs-step gs-step-data"><span class="gs-name">Find, stage</span><span class="gs-tags"><span class="gs-badge gs-badge-d">D</span><span class="gs-lvl">index</span></span><span class="gs-libs">geocatalog · geocloud</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-data"><span class="gs-name">Read, calibrate</span><span class="gs-tags"><span class="gs-badge gs-badge-d">D</span><span class="gs-lvl">L0 → L1</span></span><span class="gs-q">GOES, Himawari, …</span><span class="gs-libs">geoproducts · radiomax</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-data"><span class="gs-name">Put sensors on one grid</span><span class="gs-tags"><span class="gs-badge gs-badge-d">D</span><span class="gs-lvl">L1</span></span><span class="gs-q">the multimodal step</span><span class="gs-libs">geoproducts.stack · geoarray</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-physics"><span class="gs-name">Retrieve</span><span class="gs-tags"><span class="gs-lvl">L1 → L2</span></span><span class="gs-libs">radiomax (empirical)</span><span class="gs-libs">radtrax (physical) · geoops masks</span></div>
<div class="gs-split"><span class="gs-split-l"></span><span class="gs-split-r"></span></div>
<div class="gs-pair">
<div class="gs-step gs-step-data"><span class="gs-name">Grid</span><span class="gs-tags"><span class="gs-badge gs-badge-d">D</span><span class="gs-lvl">L2 → L3</span></span><span class="gs-libs">geoops: reproject, resample, mosaic</span></div>
<div class="gs-step gs-step-fit"><span class="gs-name">Gap-fill</span><span class="gs-tags"><span class="gs-lvl">L2 → L3</span></span><span class="gs-libs">pyrox-gp</span><span class="gs-libs">kernellib</span><span class="gs-libs">vardax (OI)</span></div>
</div>
<div class="gs-join gs-as-join"><span></span></div>
<div class="gs-step gs-step-assemble"><span class="gs-name">Model, assimilate</span><span class="gs-tags"><span class="gs-lvl">L3 → L4</span></span><span class="gs-libs">sesmax · plumax</span><span class="gs-libs">with filterax · vardax</span></div>
<div class="gs-split"><span class="gs-split-l"></span><span class="gs-split-r"></span></div>
<div class="gs-pair">
<div class="gs-step gs-step-fit"><span class="gs-name">Extremes</span><span class="gs-tags"><span class="gs-lvl">L4 → L5</span></span><span class="gs-libs">pyrox-xtreme</span></div>
<div class="gs-step gs-step-physics"><span class="gs-name">Indicators</span><span class="gs-tags"><span class="gs-lvl">L4 → L5</span></span><span class="gs-libs">diagnostix</span></div>
</div>
<div class="gs-join gs-as-join"><span></span></div>
<div class="gs-step gs-step-orch"><span class="gs-name">Run at scale, store</span><span class="gs-tags"><span class="gs-badge gs-badge-d">D</span></span><span class="gs-libs">geopatcher · pipekit</span><span class="gs-libs">geocloud: COG, Zarr</span></div>
</div>

:::{div}
:class: gs-figcap
Each box carries its level transition. The carrier switches from GeoArray to xarray between L2 and L3, and the tools split with it. ML can enter at every step.
:::
::::

| Step | Libraries | Shelf |
|---|---|---|
| Find, stage | `geocatalog` (GeoSlice queries, GeoParquet), `geocloud` | data |
| Read, calibrate · L0→L1 | `geoproducts` readers (GOES, Himawari, …), `radiomax` radiometry and spectral response | data |
| One grid · L1 | `geoproducts.stack` puts several readers on one grid; `geoarray` carries them | data |
| Retrieve · L1→L2 | `radiomax` empirical retrievals, `radtrax` physical retrievals, `geoops` indices and masks | physics |
| Grid · L2→L3 | `geoops`: reproject, resample, mosaic; `xrops` on the xarray side | data |
| Gap-fill · L2→L3 | `pyrox-gp`, `kernellib`, `vardax` optimal interpolation | fit |
| Model, assimilate · L3→L4 | `sesmax`, `plumax`, with `filterax` and `vardax` | assemble |
| Derive · L4→L5 | `pyrox-xtreme` extremes and return levels, `diagnostix` indicators | fit, physics |
| Run at scale, store | `geopatcher` tiling, `pipekit` maps and caches, `geocloud` COG and Zarr | orchestrate |

(app-application-stack-cycle)=
## The six-step cycle, five times

The same route from a simple model to a fast one, read across the five. Step 2 is the oracle in each; a model that is already cheap skips steps 3 and 4.

| Step | Sources | Ocean surface | Sensor fusion | Land extremes | Calibration |
|---|---|---|---|---|---|
| 1 · Simple model | `radtrax` forward model; `plumax` Gaussian plume and puff | `sesmax-ocean`: QG, shallow water | linear sensor operators: blur, sample, band-integrate (no library ①) | `pyrox_xtreme.simulations`: GEV block maxima | `Lorenz63`, `Lorenz96` in `vardax`; a linear-Gaussian state space |
| 2 · Model-based inference | optimal estimation; NUTS `infer_emission_rate` | 4D-Var (`vardax`), ensemble filters (`filterax`) | exact Bayesian fusion in closed form; a Kalman smoother (`gaussx`) | NUTS over the non-stationary spatial GEV | the Kalman smoother (`gaussx`), exact; 4D-Var (`IncrementalFourDVar`) |
| 3 · Emulator | a radiative-transfer emulator (open); `FootprintEmulator` for transport | `geonnax` dynamics, trained with `sesmax_core.train` | an emulator of the sensor operators | skipped for the GEV; an intensity-integral emulator for the point process | an emulator of the Lorenz step |
| 4 · Emulator-based inference | the retrieval on the emulator; the footprint-emulator inversion | `DACycle` with `NeuralForward` | fusion through the emulated operators | skipped with step 3 | `DACycle` with `NeuralForward` |
| 5 · Amortized inference | a network from radiance to column, and from image to $Q$ | `FourDVarNet2D`, `AmortizedPosterior` | a super-resolution network, a neural process | a set encoder from station maxima to GEV fields | `AmortizedPosterior`, tested on Lorenz |
| 6 · Improve | against controlled releases, coincident overpasses and plume complexes | `sesmax_ocean.eval`, `pipekit-evaluate` | measured PSFs, real responses, biases, radiance space | held-out warm years: extrapolation in global warming | simulation-based calibration (`simulation_based_calibration`) |

① Fusion has no library of sensor operators yet; its first page note says where one could live. The cycle is [the Modelling Cycle page](#lens-mathematical-modelling)'s; each application page grids it against its tiers.

(app-application-stack-ladders)=
## The hypothesis ladder, five times

Each application has a hierarchy of models. Read as Hoshin Gupta's hypothesis ladder, each step up relaxes one hypothesis, and comparing two neighbours on the same data isolates that hypothesis alone: Gupta's fourth step taken one rung at a time, and Isaac Held's case for model hierarchies.

| Rung | Sources | Ocean surface | Sensor fusion | Land extremes | Calibration |
|---|---|---|---|---|---|
| Conservation laws $H_\text{CL}$ | absorption only (scattering has no home); a closed-form Gaussian, particles or the transport PDE | linear, balanced (QG) or full shallow water | one latent field that every sensor sees through a linear operator | block maxima are GEV; exceedances a point process | linear-Gaussian, then chaotic and nonlinear |
| Architecture $H_\text{SA}$ | slab or layered column; steady or transient; coupled to radiance or not; one event or a population | one layer or $N$; plane or sphere | which sensors, and the grid of the fused field | stationary, then non-stationary in warming, then spatial fields, then a point process | dimension 3, then 40, then 72 |
| Process forms $H_\text{PP}$ | linearised or nonlinear radiance; the dispersion law, plume rise, eddy diffusivity | drag and damping; eddy closures missing | point-spread and spectral responses, sampling, inter-sensor bias | how the location shifts with warming; the kernels of its fields | none: the model is known exactly |
| Uncertainty $H_\text{UN}$ | noise models (structured noise missing); the wind's error, the priors, detection | background, model and observation error | noise per sensor, heteroscedastic noise, bias | declustering and the extremal index; parameter uncertainty | known noise, an exact posterior |

- **The tiers are the ladder.** In a benchmark the tier axis of a cell is this ladder, so moving one tier isolates one hypothesis, and the twin ladder below measures what the hypothesis costs.
- **Calibration's ladder is of difficulty, not of hypotheses.** Its model is always right, so climbing it tests only the inference: linear, then chaotic, then high-dimensional.
- **The process rung is thin everywhere.** Eddy closures, structured noise and inter-sensor bias are all missing or open, so a misfit there lands on the architecture rung instead. That is the confounding Gupta warns about.

(app-application-stack-bench)=
## How a benchmark attaches

Each application page carries its suite: the family of GeoBench cards that share its model ladder. How a card is run and scored is on [GeoBench](#lens-geobench); this section is what the five suites have in common.

A card scores one cell, and a cell fixes every factor of the experiment but the ones it names, so two cells that differ in one coordinate attribute the score difference to it. The coordinates are four:

| Axis | Isolates | Values |
|---|---|---|
| Level | the question's transition | L0 to L5, as above |
| Tier | model error | the application's model ladder |
| Rung | emulation, amortization | the six steps of the cycle |
| Variant | inference error | methods within a step, simplest first |

A synthetic truth made by the method's own model is the inverse crime. It is not banned: it is the bottom rung of a ladder of truths, each adding one source of error. With $S$ a score where lower is better, measured on one rung,

$$
\Delta_\text{model} = S_\text{fraternal} - S_\text{identical}, \ \ \ \  \Delta_\text{background} = S_\text{hybrid} - S_\text{fraternal}
$$

Each difference is the error the rung below could not see. The twin ladder reads differently in each application:

| Rung of truth | Adds | Sources | Ocean surface | Sensor fusion | Land extremes | Calibration |
|---|---|---|---|---|---|---|
| Identical twin | inference | Tier I plumes, inverted with Tier I | QG truth, assimilated with the same QG | known linear operators (Tier I) | maxima drawn from the fitted GEV | the only rung: the oracle is exact |
| Fraternal twin | model error | Tier III plumes and real noise residuals, inverted with Tier I | a high-resolution run (NATL60) or shallow water, assimilated with QG | measured PSFs and real responses, fused with box operators | a point process or a higher tier, fitted with the GEV | — |
| Hybrid | the real background | plumes added to real scenes that have none | model SST under real cloud masks and real track sampling | a simulated fine field degraded by a real sensor's operators | a known trend added to real station series | — |
| Observed intervention | the world, with a known answer | controlled releases with metered $Q$ | none: the ocean takes no interventions | none | none: a counterfactual comes only from a model | — |
| Independent data | everything | inventories; a second sensor | withheld along-track, drifters, Argo, DUACS L4 | drifters and in situ; a third sensor | held-out recent decades; neighbouring networks | — |

- **Only Sources has an observed intervention.** Controlled releases are the one place the world gives a known answer; everywhere else the top of the ladder is independent data with errors of its own.
- **Calibration stays on the bottom rung on purpose.** That is what makes it an engine test: with no model error, every score is the inference's.
- **Each card names a floor and a bar.** The floor is the cheapest method with no skill (the prior, persistence, nearest neighbour); the bar is the best method in use (IME for $Q$, DUACS for SSH). Only beating the bar is a result.

(app-application-stack-the-five-suites)=
### The five suites

| Application | Cards | First card to build |
|---|---|---|
| [Sources](#app-sources) | 11 | `atm.ch4.emission` |
| [Ocean surface](#app-ocean-surface) | 19 | `ocn.ssh.map` |
| [Sensor and observation fusion](#app-sensor-fusion) | 5 | `obs.fusion.temporal` |
| [Land extremes](#app-land-extremes) | 3 | `lnd.tx.extremes` |
| [Calibration](#app-calibration) | 3 | `cal.lgss` |

Forty-one cards in all, from the GeoBench catalogue. Calibration is built first: its oracles are exact.

(app-application-stack-stack)=
## What each application draws on

Every application is mostly composition: it draws on every shelf and owns little code of its own.

| Library | Shelf | Sources | Ocean | Fusion | Land | Calibration |
|---|---|---|---|---|---|---|
| `geocatalog, geoproducts` | data | ● | ● | ● |  |  |
| `geoarray, geoops` | data | ● | ● | ● |  |  |
| `geopatcher, geocloud` | data | ● | ● | ● |  |  |
| `radtrax` | physics | ● |  | ○ |  |  |
| `radiomax` | physics | ● | ● | ● |  |  |
| `gridax, geophysix` | physics | ● | ● |  |  |  |
| `tracerax` | physics | ● | ○ |  |  |  |
| `gaussx` | fit | ● | ● | ● | ● | ● |
| `vardax` | fit | ○ | ● | ○ |  | ● |
| `filterax` | fit |  | ● |  |  | ● |
| `kernellib, pyrox-gp` | fit |  | ● | ● | ● |  |
| `pyrox-xtreme` | fit | ● | ○ |  | ● |  |
| `geonnax` | fit | ○ | ● | ○ | ○ | ● |
| `gauss_flows` | fit | ○ |  | ○ |  |  |
| `plumax` | assemble | ● |  |  |  |  |
| `sesmax` | assemble | ○ | ● |  |  |  |
| `pipekit-cycle` | orch |  | ● |  |  | ● |
| `pipekit-evaluate` | orch | ● | ● | ● | ● | ● |

- **gaussx and pipekit-evaluate are in every column.** The linear algebra and the benchmark engine are the only two libraries all five need, which is why calibration, which needs little else, can test both before any science runs.
- **Each application owns one assemble library at most.** plumax for sources, sesmax for the ocean. Fusion, extremes and calibration have none: their models are short enough to live in the fit shelf.
- **Fusion's column is the thinnest.** It needs sensor operators that no library has, which is its first note.

● used today · ○ planned or proposed. Shelves as on the [Layer Map](../design/stack_layer_map.md).

(app-application-stack-untested)=
## What no card tests yet

Four kinds of question are in the theory and missing from the catalogue. Each has a natural home:

| Kind | Example question | Home | What its card would score |
|---|---|---|---|
| Attribution | Which facility does this plume come from? | [Sources](#app-sources) | a link from a plume to a facility, scored as a classification with a calibrated confidence |
| Counterfactual | Did warming make this heatwave more likely? How much did the repair cut this facility's emissions? | [Land extremes](#app-land-extremes), [Sources](#app-sources) | the probability ratio between two worlds; an emission rate under $\mathrm{do}(Q = Q_0)$ |
| Identification | Can a closure learned from altimetry keep a coarse QG model on track? | [Ocean surface](#app-ocean-surface) | a closure fitted to observations, scored against the standard closures (GM, Leith) |
| Representation | Does a pretrained code help find floods? | [Sensor fusion](#app-sensor-fusion) | a code learned from many sensors, judged by a downstream probe against PCA and a supervised model |

A counterfactual is not a fifth primitive: it is state estimation asked of a world that did not happen, so its reference can only come from a model, never from an observed intervention.

:::{admonition} Sources and status
:class: dropdown
The hypothesis ladder follows H. V. Gupta, the 2017 Robert E. Horton Lecture (AMS, Seattle); model hierarchies follow I. M. Held, *The gap between simulation and understanding in climate modeling* (BAMS 86, 2005). Questions, primitives, activities, the cell and the twin ladder are [GeoBench](#lens-geobench)'s; cards and transitions from the GeoBench catalogue. Shelves as on the [Layer Map](../design/stack_layer_map.md). Library names checked against geostack's capability indexes, 2 December 2026.
:::
