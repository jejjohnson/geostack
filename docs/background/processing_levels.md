---
title: "What has to happen between detector counts and a heatwave warning?"
subtitle: "GeoStack · background · L0 → L5"
short_title: "Processing levels"
description: "Earth-observation data are sorted into levels, from raw instrument output to finished indicators. This page is about the arrows between the levels: what each transition does to the data, what kind of operator performs it, and what software that operator needs underneath."
label: "bg-processing-levels"
date: "2026-11-14"
---

+++ {"part": "abstract"}

Earth-observation data are sorted into **levels**, from raw instrument output to finished indicators. This page is about the arrows between the levels: what each transition does to the data, what kind of operator performs it, and what software that operator needs underneath. One variable, sea surface temperature, is simulated from counts to heatwave events and scored against a known truth at every level.

+++

:::{important} TL;DR: Five transitions, five kinds of operator
- **Each transition changes one thing:** units (L0→L1), meaning (L1→L2), geometry and completeness (L2→L3), time (L3→L4), and the question being answered (L4→L5).
- **Each is a different kind of operator.** Calibration is a lookup per detector; retrieval is an inversion per pixel; gap-filling is one global solve per map; assimilation is a cycle that needs yesterday's result; derivation is a reduction over years that ends in a table.
- **The data change shape once.** Up to L2 they keep the sensor's geometry (a swath: every pixel has its own position). From L3 they sit on a shared grid (a cube). Reading, indexing, carrying and transforming all differ on the two sides.
- **Accuracy and completeness trade.** Here L2 is right to 0.19 K but covers 31% of the map on a given day; L3 covers everything at 0.47 K; L4, with dynamics, 0.27 K.
- **Every level must carry its uncertainty forward**, since the next operator needs it: the L3 variance is the L4 observation error.
- **The test:** the heatwave found from L4 matches 68% of the true heatwave cell-days (97% of what it flags is real); from L3 alone, 34%.
:::

(bg-processing-levels-levels)=
## The levels

(fig-bg-processing-levels-1)=
:::::{div}
:class: gs-figure gs-pl-fig

::::{div}
:class: gs-pl-lv-grid

:::{div}
:class: gs-pl-box gs-pl-ex

<span class="gs-pl-lv">L0</span><span class="gs-pl-b">Unstructured observations</span><span class="gs-pl-s">raw instrument output</span>
:::

:::{div}
:class: gs-pl-eg

<span class="gs-pl-s">SST example</span><span class="gs-pl-t">detector counts, 2 channels</span>
:::

:::{div}
:class: gs-pl-tr

<span class="gs-pl-dn"></span><span class="gs-pl-v">read + calibrate</span>{span .gs-pl-d}`units change: counts $\to$ physics`
:::

:::{div}
:class: gs-pl-box gs-pl-ex

<span class="gs-pl-lv">L1</span><span class="gs-pl-b">Structured observations</span><span class="gs-pl-s">calibrated, located</span>
:::

:::{div}
:class: gs-pl-eg

<span class="gs-pl-s">SST example</span><span class="gs-pl-t">brightness temperature, with positions</span>
:::

:::{div}
:class: gs-pl-tr

<span class="gs-pl-dn"></span><span class="gs-pl-v">retrieve</span>{span .gs-pl-d}`meaning changes: what was seen $\to$ what is there`
:::

:::{div}
:class: gs-pl-box gs-pl-ex

<span class="gs-pl-lv">L2</span><span class="gs-pl-b">Retrieved observations</span><span class="gs-pl-s">a geophysical variable per pixel, with gaps</span>
:::

:::{div}
:class: gs-pl-eg

<span class="gs-pl-s">SST example</span><span class="gs-pl-t">SST on the swath, cloud-masked</span>
:::

:::{div}
:class: gs-pl-tr

<span class="gs-pl-dn"></span><span class="gs-pl-v">grid + gap-fill</span><span class="gs-pl-d">geometry and completeness change</span>
:::

:::{div}
:class: gs-pl-sw

{span .gs-pl-swl}`the carrier changes here: swath $\to$ cube`
:::

:::{div}
:class: gs-pl-box gs-pl-sea

<span class="gs-pl-lv">L3</span><span class="gs-pl-b">Analysis</span><span class="gs-pl-s">a regular, gap-filled grid</span>
:::

:::{div}
:class: gs-pl-eg

<span class="gs-pl-s">SST example</span><span class="gs-pl-t">daily SST map with its variance</span>
:::

:::{div}
:class: gs-pl-tr

<span class="gs-pl-dn"></span><span class="gs-pl-v">model + assimilate</span><span class="gs-pl-d">time is connected: dynamics enter</span>
:::

:::{div}
:class: gs-pl-box gs-pl-sea

<span class="gs-pl-lv">L4</span><span class="gs-pl-b">Reanalysis and forecast</span><span class="gs-pl-s">a model constrained by data</span>
:::

:::{div}
:class: gs-pl-eg

<span class="gs-pl-s">SST example</span><span class="gs-pl-t">SST carried by the flow, day after day</span>
:::

:::{div}
:class: gs-pl-tr

<span class="gs-pl-dn"></span><span class="gs-pl-v">derive</span><span class="gs-pl-d">a question is answered</span>
:::

:::{div}
:class: gs-pl-box gs-pl-or

<span class="gs-pl-lv">L5</span><span class="gs-pl-b">Derived products</span><span class="gs-pl-s">indicators, extremes, impacts</span>
:::

:::{div}
:class: gs-pl-eg

<span class="gs-pl-s">SST example</span><span class="gs-pl-t">marine heatwave events</span>
:::
::::

:::{div}
:class: gs-figcap

Six levels and five transitions. Blue levels are observations in the sensor's own geometry; green are fields on a regular grid; orange is whatever answers the question. Each arrow changes one thing about the data, named beside it.
:::
:::::

The names and numbers are those of the stack's [overview](https://jejjohnson.github.io/geostack/overview/). They follow the agencies' convention up to L2 and differ above it, so check which scheme a product uses before comparing labels.

:::{table} The levels on this page against two agency conventions.
:label: tbl-pl-conventions
|  | This page (GeoStack overview) | NASA / CEOS convention | GHRSST, for sea surface temperature |
|---|---|---|---|
| L0 | raw instrument output | raw data at full resolution | — |
| L1 | calibrated and located | L1A: annotated with calibration; L1B: calibrated to sensor units | — |
| L2 | geophysical variable per pixel, gaps where retrieval fails | geophysical variables at the L1 resolution and location | L2P: SST on the swath with per-pixel error statistics |
| L3 | regular grid, **gap-filled** | variables on a uniform space-time grid; gaps may remain | L3U, L3C, L3S: gridded, gaps remain |
| L4 | **dynamical model** constrained by data: reanalysis, forecast | model output, or analyses of lower-level data | L4: gap-free analysis |
| L5 | indicators, extremes, impacts | not defined | — |
:::

So a product called “L4” by GHRSST, a gap-free SST analysis, is L3 on this page; L4 here means a dynamical model is involved. The middle and right columns are from the agencies' definitions as I know them.

(bg-processing-levels-the-running-example)=
## The running example

::::{admonition} Running example: **Sea surface temperature, 60 days, from counts to heatwaves**
:class: seealso
A synthetic ocean: a 1 600 km box on a 25 km grid, with a temperature that drifts east one cell a day, decays, and is stirred by new variability; a warm blob is added from day 20 to day 46. A simulated infrared sensor with two channels (11 and 12 µm) passes once a day on a tilted, shifting swath, sees through a wet atmosphere, and is blocked by cloud. Everything downstream is computed from its counts. Because the ocean is synthetic, every level can be scored against the truth.

:::{table} The running example's quantities.
:label: tbl-pl-running-example
| Quantity | Symbol | Value | Unit |
|---|---|---|---|
| Days, grid | — | 60; 64 × 64 cells of 25 km | — |
| Swath | — | 70 lines × 50 pixels of 20 km, tilted 12° | — |
| Cloud cover | — | 42% of pixels | — |
| Radiance unit | [L] | W m⁻² sr⁻¹ µm⁻¹ | — |
| Persistence per one-day step, anomaly spread | $\rho, \sigma$ | 0.95; 0.8 | —; K |
| Retrieval coefficients, fitted on 500 matchups | $\theta_0, \theta_1, \theta_2$ | 3.90; 0.987; 1.629 | K; —; — |
| Residual of the fit against the buoys, which carry 0.2 K of simulated noise | — | 0.25 | K |
| Heatwave definition | $\vect{q}, D_\text{min}$ | above the 90th percentile for ≥ 5 days | K; days |
:::

The fit's residual is larger than the retrieval's own error (0.19 K against the truth, [](#tbl-pl-levels-numbers)) because it also contains the buoys' noise. That 0.25 K is what the gap-fill uses for $\gmat{\Sigma}_\varepsilon$, so L3 slightly underweights the observations.
::::

(fig-bg-processing-levels-2)=
::::::{div}
:class: gs-figure

:::::{div}
:class: gs-panels

::::{div}
:class: gs-panel

```{image} ../images/background/processing_levels/fig02.png
:alt: Truth: what the ocean did; black line: true heatwave
```

**Truth** · what the ocean did; black line: true heatwave
::::

::::{div}
:class: gs-panel

```{image} ../images/background/processing_levels/fig03.png
:alt: L2 swath: clear pixels only; white: cloud. 0.19 K
```

**L2 · swath** · clear pixels only; white: cloud. Right to $0.19\ \mathrm{K}$
::::

::::{div}
:class: gs-panel

```{image} ../images/background/processing_levels/fig04.png
:alt: L3 binned: swath averaged into cells; 31% filled
```

**L3 · binned** · swath averaged into cells; 31% filled
::::

::::{div}
:class: gs-panel

```{image} ../images/background/processing_levels/fig05.png
:alt: L3 gap-filled: every cell, from this day alone. 0.47 K
```

**L3 · gap-filled** · every cell, from this day alone. Right to $0.47\ \mathrm{K}$
::::

::::{div}
:class: gs-panel

```{image} ../images/background/processing_levels/fig06.png
:alt: L4 assimilated: every cell, with earlier days carried in. 0.27 K
```

**L4 · assimilated** · every cell, with earlier days carried in. Right to $0.27\ \mathrm{K}$
::::

::::{div}
:class: gs-panel

```{image} ../images/background/processing_levels/fig07.png
:alt: L5 heatwave: black line: heatwave found from L4
```

**L5 · heatwave** · black line: heatwave found from L4
::::

:::::

:::{div}
:class: gs-figcap
Day 32 at every level, as the difference from climatology: blue is $2.5\ \mathrm{K}$ colder, red $2.5\ \mathrm{K}$ warmer. The domain is $1\ 600\ \mathrm{km}$ across.
:::
::::::

(bg-processing-levels-operators)=
## Part 1 · Every transition is an operator

Each transition below is written as an operator. The rows of its table sort what it needs: the <span class="gs-role gs-role-in">input</span> is the data from the level below; an <span class="gs-role gs-role-ext">external input</span> is information from outside, given per scene; a <span class="gs-role gs-role-par">parameter</span> was fitted or tuned and then held fixed; a <span class="gs-role gs-role-con">constant</span> is known physics and geometry; the <span class="gs-role gs-role-sta">state</span> is the operator's own output from the last call; an <span class="gs-role gs-role-est">estimated</span> quantity is computed inside the call; the <span class="gs-role gs-role-out">output</span> is the next level. Each symbol in the equations takes the colour of its role. Indices: $n$ a swath pixel, $j$ a channel, $i$ a grid cell, $t$ a day. Shapes name the grid axes `row` and `col`, so that $x$ and $y$ keep their roles as the state and the observation. A map of the 64 × 64 grid is a vector over the cells $i$ in the equations, of shape `(cell,)`, and is stored as `(row, col)`. The data-assimilation symbols are the standard ones: $\gvect{\mu}_x$ and $\gmat{\Sigma}_x$ for the background mean and covariance, $\gmat{\Sigma}_\varepsilon$ for the observation error, $t \mid t-1$ for a forecast and $t \mid t$ for an analysis (papers write $\vect{x}_b$, $\mat{B}$, $\mat{R}$, $\vect{x}^f$ and $\vect{x}^a$).

**L1 · Read and calibrate**

Turn the detector's counts into physical units and put each pixel on the ground. A linear calibration gives radiance, the inverse Planck function gives brightness temperature, and the orbit and attitude locate the pixel.

$$
\rEst{L_{n,j}} = \rPar{\theta_{\text{gain},j}} \rIn{\mathrm{DN}_{n,j}} + \rPar{\theta_{\text{off},j}}
$$ (eq-pl-calibrate)

$$
\rOut{T_{n,j}} = \frac{\rCon{c_2}}{\rCon{\lambda_j} \ln(1 + \rCon{c_1} / (\rCon{\lambda_j}^5 \rEst{L_{n,j}}))}
$$ (eq-pl-planck)

$$
\rOut{\vect{s}_n} = \rExt{\vect{s}_0(t)} + \rCon{\Delta s} \mat{R}(\rExt{\varphi}) \vect{a}_n
$$ (eq-pl-geolocate)

where $\mat{R}(\varphi)$, of shape `(2, 2)`, rotates by the attitude angle and $\vect{a}_n$, of shape `(2,)`, is the (line, pixel) position of pixel $n$ in the swath. The other symbols are in the table.

| Role | Symbol | Name | Shape | Unit | Note |
|---|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\mathrm{DN}}$ | digital numbers | `(day, channel, line, pixel)` | counts |  |
| <span class="gs-role gs-role-ext">External input</span> | $\rExt{\vect{s}_0(t)}$ | satellite position | `(day, 2)` | km | |
| | $\rExt{\varphi}$ | attitude angle | `()` | rad | |
| <span class="gs-role gs-role-par">Parameter</span> | $\rPar{\gvect{\theta}_\text{gain}}$ | calibration gain | `(channel,)` | [L] count⁻¹ | |
| | $\rPar{\gvect{\theta}_\text{off}}$ | calibration offset | `(channel,)` | [L] | |
| <span class="gs-role gs-role-con">Constant</span> | $\rCon{c_1}$ | first radiation constant | `()` | W m⁻² sr⁻¹ µm⁴ | |
| | $\rCon{c_2}$ | second radiation constant | `()` | µm K | |
| | $\rCon{\lambda_c}$ | channel wavelength | `(channel,)` | µm | |
| | $\rCon{\Delta s}$ | pixel spacing | `()` | km | |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{L}$ | radiance | `(day, channel, line, pixel)` | [L] | [](#eq-pl-calibrate) |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{T}$ | brightness temperature | `(day, channel, line, pixel)` | K | [](#eq-pl-planck) |
|  | $\rOut{\vect{s}}$ | pixel location | `(day, line, pixel, 2)` | km | [](#eq-pl-geolocate) |

**L2 · Retrieve**

Mask the clouds, then remove the atmosphere. A pixel warmer than $T_\text{cloud}$ in channel 1 counts as clear, and a split-window regression on the two channels turns each clear pixel into SST.

$$
\rOut{m_n} = \mathbf{1}[\rIn{T_{n,1}} > \rPar{T_\text{cloud}}]
$$ (eq-pl-cloud)

$$
\rOut{y_n} = \rPar{\theta_0} + \rPar{\theta_1} \rIn{T_{n,1}} + \rPar{\theta_2} (\rIn{T_{n,1}} - \rIn{T_{n,2}})
$$ (eq-pl-split-window)

where $\mathbf{1}[\cdot]$ is 1 when its argument holds and 0 otherwise. The retrieved SST is written $y_n$ because every level above treats it as an observation.

| Role | Symbol | Name | Shape | Unit | Note |
|---|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{T}$ | brightness temperature | `(day, channel, line, pixel)` | K |  |
| <span class="gs-role gs-role-ext">External input</span> | none | | `—` |  | full-physics retrievals take weather fields here |
| <span class="gs-role gs-role-par">Parameter</span> | $\rPar{\theta_0}$ | retrieval intercept | `()` | K | fitted on matchups |
| | $\rPar{\theta_1}$ | retrieval slope | `()` | — | fitted on matchups |
| | $\rPar{\theta_2}$ | split-window coefficient | `()` | — | fitted on matchups |
|  | $\rPar{T_\text{cloud}}$ | cloud threshold | `()` | K | tuned |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{m}$ | clear-sky mask | `(day, line, pixel)` | bool | [](#eq-pl-cloud) |
|  | $\rOut{y}$ | sea surface temperature | `(day, line, pixel)` | K | [](#eq-pl-split-window), where $m_n = 1$ |

**L3 · Grid and gap-fill**

Average the clear pixels into grid cells, then fill the cells nothing saw. Optimal interpolation blends the cell averages with climatology through the background covariance $\gmat{\Sigma}_x$ and returns a variance for every cell.

$$
\rEst{\bar{y}_i} = \frac{1}{\vert \rCon{\mathcal{N}_i} \vert} \sum_{n \in \rCon{\mathcal{N}_i}} \rIn{y_n}
$$ (eq-pl-bin)

$$
\rOut{\hat{\vect{x}}} = \rCon{\gvect{\mu}_x} + \rPar{\gmat{\Sigma}_x} \rEst{\mat{H}}^\top (\rEst{\mat{H}} \rPar{\gmat{\Sigma}_x} \rEst{\mat{H}}^\top + \rPar{\gmat{\Sigma}_\varepsilon})^{-1} (\rEst{\bar{\vect{y}}} - \rEst{\mat{H}} \rCon{\gvect{\mu}_x})
$$ (eq-pl-oi-mean)

$$
\rOut{\hat{\vect{v}}} = \mathrm{diag}(\rPar{\gmat{\Sigma}_x} - \rPar{\gmat{\Sigma}_x} \rEst{\mat{H}}^\top (\rEst{\mat{H}} \rPar{\gmat{\Sigma}_x} \rEst{\mat{H}}^\top + \rPar{\gmat{\Sigma}_\varepsilon})^{-1} \rEst{\mat{H}} \rPar{\gmat{\Sigma}_x})
$$ (eq-pl-oi-variance)

where $\bar{\vect{y}}$ stacks the $M$ observed cell averages $\bar{y}_i$, so $\mat{H}$ picks those $M$ cells out of all $N$, and $\mathrm{diag}$ keeps the diagonal.

| Role | Symbol | Name | Shape | Unit | Note |
|---|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{y}$ | pixel SST | `(line, pixel)` | K | one day |
| | $\rIn{\vect{s}}$ | pixel location | `(line, pixel, 2)` | km | one day |
| <span class="gs-role gs-role-par">Parameter</span> | $\rPar{\gmat{\Sigma}_x}$ | background error covariance | `(cell, cell)` | K² | length 150 km, std 0.8 K |
|  | $\rPar{\gmat{\Sigma}_\varepsilon}$ | observation error covariance | `(obs, obs)` | K² | diagonal, from the L2 error |
| <span class="gs-role gs-role-con">Constant</span> | $\rCon{\gvect{\mu}_x}$ | background | `(cell,)` | K | |
|  | $\rCon{\mathcal{N}_i}$ | pixels in cell $i$ | `—` | — | the grid definition |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{\bar{\vect{y}}}$ | cell averages | `(obs,)` | K | [](#eq-pl-bin) |
| | $\rEst{\mat{H}}$ | observation operator | `(obs, cell)` | — | which cells were seen |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\hat{\vect{x}}}$ | analysis | `(day, row, col)` | K | [](#eq-pl-oi-mean) |
|  | $\rOut{\hat{\vect{v}}}$ | analysis variance | `(day, row, col)` | K² | [](#eq-pl-oi-variance) |

**L4 · Model and assimilate**

Carry yesterday's analysis forward and correct it with today's map. A damped advection model makes the forecast, and a gain in each cell weighs it against the L3 map by their variances.

$$
\rEst{\vect{x}_{t \mid t-1}} = \rCon{\gvect{\mu}_x} + \rPar{\rho} \rCon{\mat{F}} (\rSta{\vect{x}_{t-1 \mid t-1}} - \rCon{\gvect{\mu}_x})
$$ (eq-pl-forecast)

$$
\rEst{\vect{p}_{t \mid t-1}} = \rPar{\rho}^2 \rCon{\mat{F}} \rSta{\vect{p}_{t-1 \mid t-1}} + (1 - \rPar{\rho}^2) \rPar{\sigma}^2
$$ (eq-pl-forecast-variance)

$$
\rEst{\vect{g}_t} = \rEst{\vect{p}_{t \mid t-1}} \oslash (\rEst{\vect{p}_{t \mid t-1}} + \rIn{\hat{\vect{v}}_t})
$$ (eq-pl-gain)

$$
\rOut{\vect{x}_{t \mid t}} = \rEst{\vect{x}_{t \mid t-1}} + \rEst{\vect{g}_t} \odot (\rIn{\hat{\vect{x}}_t} - \rEst{\vect{x}_{t \mid t-1}})
$$ (eq-pl-analysis)

$$
\rOut{\vect{p}_{t \mid t}} = (1 - \rEst{\vect{g}_t}) \odot \rEst{\vect{p}_{t \mid t-1}}
$$ (eq-pl-analysis-variance)

where $\odot$ and $\oslash$ multiply and divide cell by cell. Applying $\mat{F}$ to the variance $\vect{p}_{t-1 \mid t-1}$ is exact here only because $\mat{F}$ is a permutation (it moves each cell one step east); a general model would need $\mathrm{diag}(\mat{F} \gmat{\Sigma}_{x,t-1 \mid t-1} \mat{F}^\top)$ with the full covariance.

| Role | Symbol | Name | Shape | Unit | Note |
|---|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\hat{\vect{x}}_t}$ | today's L3 map | `(row, col)` | K | |
| | $\rIn{\hat{\vect{v}}_t}$ | today's L3 variance | `(row, col)` | K² | |
| <span class="gs-role gs-role-sta">State</span> | $\rSta{\vect{x}_{t-1 \mid t-1}}$ | yesterday's analysis | `(row, col)` | K | |
| | $\rSta{\vect{p}_{t-1 \mid t-1}}$ | its variance | `(row, col)` | K² | |
| <span class="gs-role gs-role-par">Parameter</span> | $\rPar{\rho}$ | day-to-day persistence | `()` | — | |
| | $\rPar{\sigma}$ | anomaly spread | `()` | K | |
| <span class="gs-role gs-role-con">Constant</span> | $\rCon{\mat{F}}$ | advection operator | `(cell, cell)` | — | moves the field by one cell |
| | $\rCon{\gvect{\mu}_x}$ | climatology | `(cell,)` | K | used as the background |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{\vect{x}_{t \mid t-1}}$ | forecast | `(row, col)` | K | [](#eq-pl-forecast) |
| | $\rEst{\vect{p}_{t \mid t-1}}$ | forecast variance | `(row, col)` | K² | [](#eq-pl-forecast-variance) |
| | $\rEst{\vect{g}_t}$ | gain | `(row, col)` | — | [](#eq-pl-gain) |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\vect{x}_{t \mid t}}$ | analysis | `(day, row, col)` | K | [](#eq-pl-analysis) |
|  | $\rOut{\vect{p}_{t \mid t}}$ | analysis variance | `(day, row, col)` | K² | [](#eq-pl-analysis-variance) |

**L5 · Derive**

Compare each day with a long baseline and keep what lasts. A cell is hot when it is above its 90th percentile, it is in a heatwave when that holds for at least $D_\text{min}$ days, and connected hot regions become events.

$$
\rEst{h_{t,i}} = \mathbf{1}[\rIn{x_{t \mid t, i}} > \rCon{q_i}]
$$ (eq-pl-hot)

$$
\rOut{w_{t,i}} = \rEst{h_{t,i}} \cdot \mathbf{1}[\text{run of } \rEst{h} \text{ through } t \text{ lasts} \ge \rPar{D_\text{min}}]
$$ (eq-pl-heatwave)

$$
\rOut{\mathcal{E}} = \text{connected regions of } \rOut{w} \text{ in } (t, \text{row}, \text{col})
$$ (eq-pl-events)

where a run is a stretch of consecutive days on which $h_{t,i} = 1$ in the same cell, and two cell-days are connected when they share a face in (day, row, col).

| Role | Symbol | Name | Shape | Unit | Note |
|---|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\vect{x}_a}$ | L4 analysis | `(day, row, col)` | K |  |
| <span class="gs-role gs-role-par">Parameter</span> | $\rPar{D_\text{min}}$ | minimum duration | `()` | days | 5, by convention |
| <span class="gs-role gs-role-con">Constant</span> | $\rCon{\vect{q}}$ | heatwave threshold | `(row, col)` | K | 90th percentile of a long baseline |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{h}$ | hot-cell indicator | `(day, row, col)` | bool | [](#eq-pl-hot) |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{w}$ | heatwave indicator | `(day, row, col)` | bool | [](#eq-pl-heatwave) |
|  | $\rOut{\mathcal{E}}$ | heatwave events | `(event, 5)` | days, K, km² | [](#eq-pl-events): a table |

(bg-processing-levels-t01)=
### L0 → L1 · read and calibrate: undo the instrument

The detector reports integers. Calibration turns them into a physical radiance with a gain and an offset per channel, and geolocation works out where each pixel was looking from where the satellite was and how it was pointed. No science choice is made here; the operator is fixed by the instrument.

```{code-block} python
:caption: Calibration and the inverse Planck function, from the example's notebook.
:label: code-pl-calibrate
def calibrate(counts, calibration):
    """L0 → L1: counts to brightness temperature, per channel."""
    # L = g · DN + o
    radiance = einx.add(                                        # (D, C, S, P) → (D, C, S, P)
        "d c s p, c -> d c s p",
        einx.multiply("d c s p, c -> d c s p", counts.astype(np.float64), calibration.gain),
        calibration.offset,
    )
    # T_b = c₂ / (λ ln(1 + c₁ / (λ⁵ L)))
    wavelength = einx.rearrange("c -> 1 c 1 1", WAVELENGTH_UM)
    brightness = inverse_planck(radiance, wavelength)           # (D, C, S, P) K
    return brightness
```

:::{tip} What the software has to solve
- **Parameters that change with time.** Detectors drift, so gain and offset are a table indexed by date, not two numbers. When the table is revised, the whole archive is reprocessed and reissued under a new version (a “collection” or “baseline”). The operator must record which table it used.
- **Joining by time.** Geolocation needs orbit, attitude and a terrain model, each a separate file found by timestamp. That join is most of the work.
- **Granules.** Data arrive as a stream and are cut into files by time. The file is the unit of work, and neighbouring files overlap or abut.
- **Native geometry is kept.** The output is a swath with per-pixel positions, never a map. Resampling this early would smear what later steps need.

*In the wider world this is the space agencies' ground-segment software, one processor per instrument. Users rarely write it; they need readers that apply the stored coefficients correctly (GDAL and rasterio drivers, SatPy readers, h5py and netCDF4). In the stack: georeader and geoproducts readers, and operators such as `DNToReflectance`.*
:::

(bg-processing-levels-t12)=
### L1 → L2 · retrieve: from what was seen to what is there

The sensor saw the sea through an atmosphere that absorbed part of the signal: the 11 µm brightness temperature is 1.46 K away from the true SST. Water vapour absorbs more at 12 µm than at 11 µm, so the difference between the two channels measures the atmosphere, and a three-coefficient formula removes it. The coefficients are **fitted**, on pixels matched to buoys; the fit gives 1.63 for the channel-difference weight where the simulated physics says 1.67.

```{code-block} python
:caption: Fitting the split-window coefficients on matchups, then retrieving SST with a cloud flag.
:label: code-pl-retrieve
def fit_split_window(brightness, reference):
    """Fit θ on matchups: SST ≈ θ₀ + θ₁ T₁₁ + θ₂ (T₁₁ − T₁₂)."""
    t11, t12 = brightness
    design = np.column_stack([np.ones_like(t11), t11, t11 - t12])         # (M, 3)
    # θ = argmin ‖Aθ − y‖²
    theta, *_ = np.linalg.lstsq(design, reference, rcond=None)         # (3,)
    residual = reference - design @ theta                              # (M,) K
    return theta, float(residual.std())

def retrieve(brightness, theta, cloud_limit=270.0):
    """L1 → L2: brightness temperatures to SST, with a cloud flag."""
    t11 = brightness[:, 0]                                      # (D, S, P) K
    t12 = brightness[:, 1]
    # cloud test: a sea surface is never this cold
    clear = t11 > cloud_limit                                   # (D, S, P) bool
    # SST = θ₀ + θ₁ T₁₁ + θ₂ (T₁₁ − T₁₂)
    sst = theta[0] + theta[1] * t11 + theta[2] * (t11 - t12)    # (D, S, P) K
    return np.where(clear, sst, np.nan), clear
```

:::{tip} What the software has to solve
- **A forward model, or a regression that stands in for one.** A full retrieval simulates the radiance for a guessed state and adjusts the guess (optimal estimation). The formula here is the cheap end of the same idea.
- **Per-pixel and independent.** Each pixel is its own small inverse problem, so the work splits freely over pixels and granules. The cost is in the forward model, which is why lookup tables and learned emulators exist.
- **Outside information per scene.** Angles, pressure, water vapour, a prior: the **u** row. Empty here; in a real retrieval it is a weather analysis joined in space and time.
- **Two phases.** Fitting θ needs matchups with independent measurements and is done rarely; applying θ is done on every granule. They are different operators with different inputs.
- **Flags and error bars per pixel.** A retrieval that fails must say so; a retrieval that succeeds must say how well.

*In the wider world: operational algorithms are specified in algorithm theoretical basis documents; examples are split-window SST, Sen2Cor for Sentinel-2 surface reflectance, and the full-physics methane retrievals for TROPOMI. Radiative-transfer codes such as libRadtran, VLIDORT and MODTRAN supply the forward model. In the stack: radtrax, with geoops for the per-pixel operators.*
:::

(bg-processing-levels-t23)=
### L2 → L3 · grid and gap-fill: change the geometry, fill the holes

Two different jobs share this arrow. **Binning** moves swath pixels onto the grid by averaging those that fall in each cell: local and cheap. **Gap-filling** estimates the cells nothing saw from the ones something did, using how strongly nearby cells vary together: one linear solve over the whole map. The result is complete, and comes with a variance that is small where there were observations and large where there were not.

```{code-block} python
:caption: Binning the swath onto the grid, then optimal interpolation of the anomalies.
:label: code-pl-grid-fill
def bin_to_grid(sst, x, y):
    """L2 → L3, step 1: average the clear pixels that fall in each grid cell."""
    row = np.floor(y / CELL_KM).astype(int)
    col = np.floor(x / CELL_KM).astype(int)
    inside = np.isfinite(sst) & (row >= 0) & (row < GRID) & (col >= 0) & (col < GRID)
    index = row[inside] * GRID + col[inside]
    total = np.bincount(index, weights=sst[inside], minlength=GRID * GRID)
    count = np.bincount(index, minlength=GRID * GRID)
    mean = np.where(count > 0, total / np.maximum(count, 1), np.nan)
    return einx.rearrange("(y x) -> y x", mean, y=GRID), einx.rearrange("(y x) -> y x", count, y=GRID)

def gap_fill(binned, count, climatology, covariance, obs_std):
    """L2 → L3, step 2: optimal interpolation of the anomalies onto every cell."""
    observed = np.flatnonzero(count.ravel() > 0)                # (M,)
    innovation = (binned - climatology).ravel()[observed]       # ȳ − H μ_x      (M,)
    obs_variance = obs_std**2 / count.ravel()[observed]         # R diagonal     (M,)
    cross = covariance[:, observed]                             # Σ_x Hᵀ         (N, M)
    system = covariance[np.ix_(observed, observed)] + np.diag(obs_variance)   # H Σ_x Hᵀ + Σ_ε
    # x̂ = μ_x + Σ_x Hᵀ (H Σ_x Hᵀ + Σ_ε)⁻¹ (ȳ − H μ_x)
    weights = np.linalg.solve(system, innovation)               # (M,)
    mean = climatology.ravel() + cross @ weights                # (N,) K
    # v̂ = diag(Σ_x − Σ_x Hᵀ (H Σ_x Hᵀ + Σ_ε)⁻¹ H Σ_x)
    solved = np.linalg.solve(system, einx.rearrange("n m -> m n", cross))   # (M, N)
    reduction = einx.dot("n m, m n -> n", cross, solved)                    # (N,)
    variance = np.diag(covariance) - reduction                  # (N,) K²
    return einx.rearrange("(y x) -> y x", mean, y=GRID), einx.rearrange("(y x) -> y x", variance, y=GRID)
```

Measured over days 6 to 60, after the first five days that the L4 filter needs to spin up (every L3 and L4 error on this page uses the same days): on cells that were observed, L3 is right to 0.07 K (averaging several pixels beats one); on cells that were not, 0.57 K, against 0.85 K for climatology alone.

:::{tip} What the software has to solve
- **The grid is an object.** Projection, origin, spacing and extent are an explicit input, shared by every product that should line up.
- **The resampling rule depends on the variable.** Average a temperature, conserve a flux, take the nearest value of a flag. One kernel for everything is a bug.
- **A global solve that does not fit.** Gap-filling couples every cell to every observation: here a 4 096 × 4 096 covariance. Real maps need tiles with overlap, a limited radius of influence, or an iterative solver.
- **Variance out, not only a mean.** A filled cell is a guess, and the next level needs to know how good.
- **Several sources meet here.** Other satellites and in-situ measurements enter at this step, matched in space and time.

*In the wider world: pyresample, GDAL's warp and ESMF/xESMF do the geometry; optimal interpolation produces the operational SST and sea-level maps (OSTIA, DUACS); DINEOF and kriging are alternatives, and neural gap-fillers are judged against them. In the stack: geoops for reprojection and compositing, the GeoML layer (kernellib, pyrox, the optimal interpolation of vardax) for the fill, geopatcher for the tiling.*
:::

(bg-processing-levels-t34)=
### L3 → L4 · model and assimilate: connect the days

Each L3 map uses one day's data. But the ocean has memory: yesterday's warm water is still there today, a little further east. A **model** carries yesterday's estimate forward; **assimilation** corrects that forecast with today's L3, trusting each in proportion to its variance. Cells under cloud today keep what was learned when they were clear.

```{code-block} python
:caption: A forecast-analysis cycle with one Kalman gain per cell.
:label: code-pl-assimilate
def assimilate(analysis_l3, variance_l3, climatology):
    """L3 → L4: a forecast-analysis cycle with a per-cell Kalman filter."""
    state = np.zeros((GRID, GRID))                              # anomaly, K
    spread = np.full((GRID, GRID), ANOMALY_STD**2)              # its variance, K²
    states, spreads = [], []
    for day in range(DAYS):
        # forecast: x_{t|t−1} = ρ F x_{t−1|t−1};  p_{t|t−1} = ρ² F p_{t−1|t−1} + (1 − ρ²) σ²
        state = PERSISTENCE * np.roll(state, 1, axis=-1)
        spread = PERSISTENCE**2 * np.roll(spread, 1, axis=-1) + (1 - PERSISTENCE**2) * ANOMALY_STD**2
        # analysis: g = p_{t|t−1} ⊘ (p_{t|t−1} + v̂_t);  x_{t|t} = x_{t|t−1} + g ⊙ (x̂_t − x_{t|t−1});  p_{t|t} = (1 − g) ⊙ p_{t|t−1}
        gain = spread / (spread + variance_l3[day])
        state = state + gain * (analysis_l3[day] - climatology - state)
        spread = (1 - gain) * spread
        states.append(climatology + state)
        spreads.append(spread)
    return np.stack(states), np.stack(spreads)                  # (D, Y, X) K, K²
```

Measured: error over all cells drops from 0.47 K to 0.27 K, and on unobserved cells from 0.57 K to 0.32 K. Running the model on without data gives a forecast: 0.39 K after one day and 0.52 K after five, against 0.90 K and 0.78 K for climatology on the same two days.

:::{warning} Watch out
This example assimilates the L3 analysis, with its variance as the observation error. The errors of an analysis are correlated from cell to cell, and treating them as independent counts some information twice. Operational systems assimilate L2 or L1 directly for that reason, through an observation operator.
:::

:::{tip} What the software has to solve
- **State.** The operator needs its own previous output. Days cannot be processed independently or out of order; a run is restarted from a saved state, and a failure on day 30 blocks day 31.
- **A model that is a program of its own.** Often a large simulation code on a supercomputer, with its own grid, restart files and time step. The surrounding software feeds it and reads it.
- **The observation operator.** A function from model state to what an instrument would have seen. It is the retrieval's forward model again, which is why the two should share code.
- **Error covariances.** How wrong is the forecast, and where? Estimated from an ensemble of runs or fixed in advance; here one variance per cell.
- **Reanalysis is this, frozen.** The same system run over decades without changing it, so that changes in the output are changes in the world.

*In the wider world: variational methods (3D-Var, 4D-Var) and ensemble Kalman filters, in frameworks such as JEDI, DART and PDAF; products such as ERA5, GLORYS and the CAMS reanalysis; cycling workflow managers such as ecFlow and Cylc. In the stack: somax and plumax for models, filterax and vardax for assimilation, pipekit's cycles to run them.*
:::

(bg-processing-levels-t45)=
### L4 → L5 · derive: answer a question

Nobody asks for a temperature field; they ask whether there is a heatwave. A derived product applies a definition: here, warmer than the local 90th percentile for at least five days in a row. The output is first a mask, then a list of events with a start, a duration, a peak and an area.

```{code-block} python
:caption: The heatwave mask, then connected regions turned into a table of events.
:label: code-pl-derive
def heatwave_mask(sst, threshold, min_days=5):
    """L4 → L5, step 1: above the 90th percentile for at least five days running."""
    hot = sst > threshold                                       # (D, Y, X) bool
    run = np.zeros(hot.shape, dtype=int)
    for day in range(hot.shape[0]):
        previous = run[day - 1] if day else 0
        run[day] = np.where(hot[day], previous + 1, 0)
    # a day belongs to a heatwave if its run reaches min_days at some point
    longest = run.copy()
    for day in range(hot.shape[0] - 2, -1, -1):
        longest[day] = np.where(hot[day] & hot[day + 1], np.maximum(longest[day], longest[day + 1]), longest[day])
    return hot & (longest >= min_days)

def heatwave_events(mask, sst, climatology):
    """L4 → L5, step 2: connected regions in (day, y, x) become rows of a table."""
    labels, count = scipy.ndimage.label(mask)
    events = []
    for event in range(1, count + 1):
        days, rows, cols = np.nonzero(labels == event)
        intensity = (sst - climatology)[days, rows, cols]
        area = np.bincount(days).max() * CELL_KM**2
        events.append({
            "start_day": int(days.min()), "end_day": int(days.max()),
            "duration_days": int(days.max() - days.min() + 1),
            "peak_intensity_K": round(float(intensity.max()), 2),
            "max_area_km2": int(area),
        })
    return sorted(events, key=lambda e: -e["max_area_km2"])
```

:::{table} The largest event found in the truth and in L4.
:label: tbl-pl-largest-event
| Largest event | Start day | Duration | Peak above climatology | Largest area |
|---|---|---|---|---|
| From the truth | 0 | 60 days | 3.52 K | 273 750 km² |
| From L4 | 4 | 56 days | 3.31 K | 251 875 km² |
:::

The largest "event" runs for the whole record although the warm blob exists only from day 20 to day 46. The threshold is the 90th percentile of the undisturbed ocean, so about one cell in ten is hot on an ordinary day, and those cells touch the blob in (day, row, col): connected-region labelling merges them into one region. A real heatwave product guards against this with a minimum area or a gap rule, and the table measures merged regions, not the blob alone.

Over all 60 days the truth has 22 626 heatwave cell-days. L4 flags 15 845, of which 15 313 are true: it misses the edges and the first days, and raises few false alarms. From L3 alone, only 7 989 are flagged, since a gap-filled cell relaxes to climatology and breaks the five-day run.

:::{tip} What the software has to solve
- **A long baseline.** The threshold is a statistic over decades. Computing it is a reduction along time over the whole archive, done once and stored as a product of its own.
- **Definitions are parameters.** The percentile, the minimum duration and the allowed gap are conventions that differ between communities. They belong in the configuration, and on the product's record.
- **The output stops being a field.** Events are rows in a table or polygons on a map. The carrier changes a second time, from arrays to tables.
- **Small errors flip decisions.** A threshold turns 0.3 K of error into a missed day, and a missed day ends a heatwave. Uncertainty has to reach this step too.

*In the wider world: xclim and the ETCCDI climate indices; the marine heatwave definition of {cite:t}`hobday2016`, used here; extreme-value statistics for return levels; impact and risk models downstream. In the stack: xtremax, with xrtoolz for the reductions.*
:::

(bg-processing-levels-numbers)=
## The numbers, level by level

(fig-bg-processing-levels-8)=
:::::{div}
:class: gs-figure gs-pl-fig

::::{div}
:class: gs-pl-bars

<span class="gs-pl-bl">Climatology (no data at all)</span>

:::{div}
:class: gs-pl-tk

<span class="gs-pl-bar gs-pl-bar-or" style="width:36.1%"></span>{span .gs-pl-bv}`$0.85\ \mathrm{K}$`<span class="gs-pl-bn">reference</span>
:::

{span .gs-pl-bl}`L1 · $11\ \mathrm{\mu m}$ brightness temperature`

:::{div}
:class: gs-pl-tk

<span class="gs-pl-bar gs-pl-bar-or" style="width:62.0%"></span>{span .gs-pl-bv}`$1.46\ \mathrm{K}$`<span class="gs-pl-bn">clear pixels</span>
:::

<span class="gs-pl-bl">L2 · retrieved SST</span>

:::{div}
:class: gs-pl-tk

<span class="gs-pl-bar" style="width:8.1%"></span>{span .gs-pl-bv}`$0.19\ \mathrm{K}$`<span class="gs-pl-bn">clear pixels</span>
:::

<span class="gs-pl-bl">L3 · gap-filled analysis</span>

:::{div}
:class: gs-pl-tk

<span class="gs-pl-bar" style="width:20.0%"></span>{span .gs-pl-bv}`$0.47\ \mathrm{K}$`<span class="gs-pl-bn">every cell</span>
:::

<span class="gs-pl-bl">L4 · model + assimilation</span>

:::{div}
:class: gs-pl-tk

<span class="gs-pl-bar" style="width:11.5%"></span>{span .gs-pl-bv}`$0.27\ \mathrm{K}$`<span class="gs-pl-bn">every cell</span>
:::
::::

:::{div}
:class: gs-figcap

Error against the known truth. L2 is the most accurate and the least complete (58% of the swath, 31% of the grid on a given day). L3 and L4 cover every cell, so their error includes the cells nothing observed.
:::
:::::

:::{table} Each level's shape, size, coverage and error against the truth.
:label: tbl-pl-levels-numbers
| Level | Shape | Stored as | Size | Covers | Error vs truth |
|---|---|---|---|---|---|
| L0 | (60, 2, 70, 50) | uint16 counts | 0.84 MB | the swath | — |
| L1 | (60, 2, 70, 50) | float32, plus a position per pixel | 3.36 MB | the swath | 1.46 K (not yet SST) |
| L2 | (60, 70, 50) | float32, flag, positions | 2.73 MB | 58% of the swath | 0.19 K |
| L3 | (60, 64, 64) | mean and variance, float32 | 1.97 MB | every cell | 0.47 K |
| L4 | (60, 64, 64) | mean and variance, float32 | 1.97 MB | every cell | 0.27 K |
| L5 | 20 events × 5 | a table | 2.0 kB | — | 68% of true cell-days found |
:::

:::{admonition} Units check: **One pixel on day 30, then one cell, then one event**
:class: tip
| Equation | Units and value |
|---|---|
| $L = \theta_\text{gain} \mathrm{DN} + \theta_\text{off}$ | [L] count⁻¹ × counts + [L] → 0.0029563 × 1178 + 0.51694 = 3.999 [L] |
| $T = c_2 / (\lambda \ln(1 + c_1 / \lambda^5 L))$ | µm K / µm → 250.32 K at 11 µm, 250.11 K at 12 µm |
| $m = \mathbf{1}[T_1 > 270\ \mathrm{K}]$ | K against K → 250 K is cloud: no SST for this pixel (the sea below is at 293.1 K) |
| $y = \theta_0 + \theta_1 T_1 + \theta_2 (T_1 - T_2)$ | K + (—)(K) + (—)(K) → K, error 0.19 K over clear pixels |
| $\hat{\vect{x}} = \gvect{\mu}_x + \gmat{\Sigma}_x \mat{H}^\top(\cdot)^{-1}(\bar{\vect{y}} - \mat{H}\gvect{\mu}_x)$ | K + K² × K⁻² × K → K, error 0.47 K over all cells |
| $\vect{x}_{t \mid t} = \vect{x}_{t \mid t-1} + \vect{g}_t \odot (\hat{\vect{x}}_t - \vect{x}_{t \mid t-1})$ | K + (K² / K²)(K) → K, error 0.27 K over all cells |
| $\mathcal{E}$: duration, peak, area | ✓ largest event: 56 days, 3.31 K, 251 875 km² |
:::

(bg-processing-levels-kinds)=
## Five kinds of operator

Put side by side, the transitions differ in the properties that decide how software is built around them.

:::{table} The five transitions side by side.
:label: tbl-pl-five-kinds
|  | L0→L1 calibrate | L1→L2 retrieve | L2→L3 grid + fill | L3→L4 assimilate | L4→L5 derive |
|---|---|---|---|---|---|
| Looks at | one detector sample | one pixel, all channels | the whole map | the whole map, and yesterday | all of time at one place (the mask); neighbouring cells too (the events) |
| Geometry | unchanged (adds positions) | unchanged | swath → grid | unchanged | field → table |
| Outside inputs | orbit, attitude | weather, angles, priors | other sensors, in-situ | forcing, boundary conditions | a long baseline |
| Fitted parameters | from the laboratory and in flight | from matchups, or none | covariance model | model and error parameters | none: conventions |
| Keeps state between calls | no | no | no | **yes** | no (but needs the whole record) |
| Splits freely over | granules | pixels and granules | tiles with overlap | ensemble members, not time | grid cells for the mask; the events need the whole cube |
| Typical failure | wrong table version | cloud leaking through | smearing, false confidence in gaps | drift, double counting | a threshold crossed by noise |
:::

This is why one pipeline framework has to offer more than “map a function over files”: a per-pixel map, a tiled solve, a stateful cycle and a reduction over time are four different shapes of computation.

(bg-processing-levels-engineering)=
## Part 2 · The engineering under every level

Whatever the level, the same eight jobs sit under the computation. The [overview](https://jejjohnson.github.io/geostack/overview/)'s engineering figure names the stack's package for each; this section says what each job is, with examples from outside the stack.

(fig-bg-processing-levels-9)=
::::::{div}
:class: gs-figure gs-pl-fig

:::::{div}
:class: gs-scroll

::::{div}
:class: gs-pl-eng

<span class="gs-pl-head gs-pl-head-l">observations · L0 to L2</span><span class="gs-pl-head gs-pl-head-r">fields and products · L3 to L5</span>

:::{div}
:class: gs-pl-job

<span class="gs-pl-b">compute</span><span class="gs-pl-s">one transition's science</span>
:::

:::{div}
:class: gs-pl-op gs-pl-op1

calibrate
:::

:::{div}
:class: gs-pl-op gs-pl-op2

retrieve
:::

:::{div}
:class: gs-pl-op gs-pl-op3

grid + fill
:::

:::{div}
:class: gs-pl-op gs-pl-op4

model + DA
:::

:::{div}
:class: gs-pl-op gs-pl-op5

derive
:::

:::{div}
:class: gs-pl-job

<span class="gs-pl-b">compose</span><span class="gs-pl-s">wire operators together</span>
:::

:::{div}
:class: gs-pl-cell gs-pl-plain gs-pl-cf

one layer for every level
:::

:::{div}
:class: gs-pl-job

<span class="gs-pl-b">transform</span>{span .gs-pl-s}`carrier $\to$ carrier, no model`
:::

:::{div}
:class: gs-pl-cell gs-pl-ex gs-pl-cl

reproject, mask, resample
:::

:::{div}
:class: gs-pl-cell gs-pl-sea gs-pl-cr

regrid, aggregate, verify
:::

:::{div}
:class: gs-pl-job

<span class="gs-pl-b">patch</span><span class="gs-pl-s">cut into pieces, process, stitch</span>
:::

:::{div}
:class: gs-pl-cell gs-pl-plain gs-pl-cf

one layer for every level
:::

:::{div}
:class: gs-pl-job

<span class="gs-pl-b">carry</span><span class="gs-pl-s">what operators exchange</span>
:::

:::{div}
:class: gs-pl-cell gs-pl-ex gs-pl-cl

array + georeference
:::

:::{div}
:class: gs-pl-cell gs-pl-sea gs-pl-cr

labelled cube
:::

:::{div}
:class: gs-pl-job

<span class="gs-pl-b">read</span>{span .gs-pl-s}`bytes $\to$ a labelled array`
:::

:::{div}
:class: gs-pl-cell gs-pl-ex gs-pl-cl

a reader per sensor product
:::

:::{div}
:class: gs-pl-cell gs-pl-sea gs-pl-cr

a backend per file format
:::

:::{div}
:class: gs-pl-job

<span class="gs-pl-b">index</span><span class="gs-pl-s">what covers here and then</span>
:::

:::{div}
:class: gs-pl-cell gs-pl-ex gs-pl-cl

scenes: footprint $\times$ time
:::

:::{div}
:class: gs-pl-cell gs-pl-sea gs-pl-cr

runs: time $\times$ member $\times$ lead
:::

:::{div}
:class: gs-pl-job

<span class="gs-pl-b">store</span><span class="gs-pl-s">where the bytes live</span>
:::

:::{div}
:class: gs-pl-cell gs-pl-ex gs-pl-cl

granules and scenes
:::

:::{div}
:class: gs-pl-cell gs-pl-sea gs-pl-cr

chunked cubes
:::
::::
:::::

:::{div}
:class: gs-figcap

The engineering axis, read from the bottom up: bytes are stored, found, read into a carrier, cut into pieces, transformed, and composed into the computation of a level. Rows that split do so because the data change shape at the dashed line.
:::
::::::

| Job | The idea | Observations side | Fields side | In the stack |
|---|---|---|---|---|
| Store | bytes at rest, readable in part | one file per granule or scene: HDF5, NetCDF swaths, COG | chunked arrays: Zarr, NetCDF, GRIB; versioned with Icechunk | geocloud |
| Index | answer “what covers here and then?” without opening files | scene catalogs: STAC, NASA's CMR | model-run catalogs: ESGF, the Copernicus data stores, intake; rows need run, member and lead time | geocatalog; its state profile |
| Read | turn bytes into an array that knows its units, grid and nodata | per-product readers: GDAL and rasterio, SatPy, h5py | per-format backends: xarray with netCDF4, zarr, cfgrib | georeader, geoproducts; xrreader |
| Carry | the one object every operator takes and returns | array + georeference + nodata: rioxarray, a SatPy scene, a swath definition | labelled cube: xarray, Iris | GeoArray (GeoTensor in the overview figure); xarray |
| Patch | cut what does not fit, process pieces, stitch | windows and tiles: rasterio windows, torchgeo samplers | chunks and batches: Dask chunks, xbatcher | geopatcher, for both |
| Transform | carrier to carrier, no science model inside | reproject, resample, mask: GDAL warp, pyresample | regrid, aggregate, verify: xESMF, xarray | geoops; xrtoolz |
| Compose | wire operators into pipelines, graphs and cycles, and save the wiring | task graphs and workflow managers: Dask, Airflow, Prefect | the same, plus cycling managers: ecFlow, Cylc | pipekit, for both |
| Compute | the transition itself | instrument processors, retrieval codes | interpolation, models, assimilation, indicator libraries | radtrax; GeoML; GeoModels with filterax and vardax; xtremax |

One naming note: the overview figure labels the observation carrier GeoTensor, which is georeader's; geotoolz at `640670c` carries its own `GeoArray`.

(bg-processing-levels-carrier)=
### Why the data change shape between L2 and L3

(fig-bg-processing-levels-10)=
:::::::{div}
:class: gs-figure gs-pl-fig

::::::{div}
:class: gs-pl-two

:::::{div}
:class: gs-pl-side

<span class="gs-pl-side-t">Before: a swath</span>

::::{div}
:class: gs-pl-frame

:::{div}
:class: gs-pl-fld

<span class="gs-pl-fn">values</span><span class="gs-pl-sh gs-pl-mono">(line, pixel)</span>
:::

:::{div}
:class: gs-pl-fld

{span .gs-pl-fn}`$x$, $y$ of every pixel`{span .gs-pl-sh}`$2 \times$`<span class="gs-pl-sh gs-pl-mono">(line, pixel)</span>
:::

:::{div}
:class: gs-pl-fld

<span class="gs-pl-fn">quality flag</span><span class="gs-pl-sh gs-pl-mono">(line, pixel)</span>
:::

:::{div}
:class: gs-pl-fld

<span class="gs-pl-fn">time of every line</span><span class="gs-pl-sh gs-pl-mono">(line,)</span>
:::
::::

<span class="gs-pl-note">Positions are data: every pixel has its own.</span>

<span class="gs-pl-note">Stacking two passes makes no sense.</span>
:::::

:::::{div}
:class: gs-pl-side

<span class="gs-pl-side-t">After: a cube</span>

::::{div}
:class: gs-pl-frame gs-pl-sea

:::{div}
:class: gs-pl-fld

<span class="gs-pl-fn">values</span><span class="gs-pl-sh gs-pl-mono">(time, y, x)</span>
:::

:::{div}
:class: gs-pl-fld

<span class="gs-pl-fn">variance</span><span class="gs-pl-sh gs-pl-mono">(time, y, x)</span>
:::

:::{div}
:class: gs-pl-fld

<span class="gs-pl-fn">coordinates</span>{span .gs-pl-sh}`time, $y$, $x$: one vector each`
:::

:::{div}
:class: gs-pl-fld

<span class="gs-pl-fn">grid definition</span><span class="gs-pl-sh">CRS + origin + spacing</span>
:::
::::

<span class="gs-pl-note">Positions are implied by the index.</span>

<span class="gs-pl-note">Stacking days is one more axis.</span>
:::::
::::::

:::{div}
:class: gs-figcap

Why the carrier changes between L2 and L3. Up to L2 the data keep the sensor's geometry, and each pixel needs its own coordinates. From L3 on, every array shares one grid, so coordinates shrink to three vectors and arrays can be stacked, sliced by label and compared.
:::
:::::::

Three jobs stay whole across the dashed line because they do not depend on the shape: storage (bytes are bytes), patching (cut and stitch works on any field) and composition (an operator is an operator). The other four split, and a stack that pretends otherwise ends up resampling too early or carrying per-pixel coordinates it no longer needs.

(bg-processing-levels-ideas)=
## Six design ideas that recur

- **Type operators by level.** “L1 in, L2 out” is a signature. It says which operators may follow which, and lets a catalog record what a product is.
- **Make outside information an explicit input.** Orbit files, weather fields, baselines: if an operator fetches them itself, the result cannot be reproduced. Pass them in, and record which were used.
- **Separate fitting from applying.** Calibration tables, retrieval coefficients, covariance models and thresholds are produced rarely by one operator and used constantly by another. Version them like data.
- **Carry uncertainty and flags with the values.** Every level here hands the next an error estimate; without the L3 variance the L4 update has nothing to weigh.
- **Name the unit of independent work.** Granule, pixel, tile, ensemble member, grid cell: it differs per transition, and it decides how the computation is spread over machines.
- **Publish every level, not only the last.** Each level is someone's input, and reprocessing restarts from the lowest level that changed. This is the loop of [the geo pipeline](#bg-geo-pipeline), once per level.

(bg-processing-levels-where-this-goes-next)=
## Where this goes next

| Idea here | Shows up as |
|---|---|
| The six levels and the eight jobs | the lifecycle figures of the [overview](https://jejjohnson.github.io/geostack/overview/), with the stack's package for each cell |
| An operator's rows: in, u, θ, const, state, out | the kinds of [kinds and roles](../design/kinds_and_roles.md), and the rungs of [the role ladder](#bg-role-ladder) |
| One job from search to publish | [the geo pipeline](#bg-geo-pipeline): the ten stages run once per transition |
| Stores and catalogs on both sides of the carrier switch | [storage formats](#bg-storage-formats), [databases and catalogs](#bg-databases-catalogs), [Level 2 collections](../design/l2_collections.md) |
| Versioned parameters and baselines | [versions and identity](#bg-versions-identity), [recipe registries](../design/recipe_registries.md) |

:::{admonition} Sources and status
:class: dropdown
Sources: the level names and the engineering rows are those of the GeoStack overview's lifecycle figures (science and engineering axes). Agency level definitions, the named operational systems and libraries, and the heatwave definition {cite:p}`hobday2016` are given as I know them and were not re-checked online for this page. The example is one file of 445 lines of NumPy and SciPy, run as shown; its ocean, atmosphere, sensor and model are deliberately simple, the model knows the true dynamics, and its numbers illustrate the transitions and say nothing about any real product. No GeoStack package is used in the example. Every number and listing on the page comes from `notebooks/background/processing_levels.py`; its recorded output is `docs/images/background_processing_levels/` (results.json and the six panels).
:::
