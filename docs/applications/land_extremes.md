---
title: "Land extremes: the tail and how warming moves it"
subtitle: "GeoStack · application · 3 December 2026"
short_title: "Land extremes"
description: "Heat and rain extremes at stations: their return levels as fields over space, how those move with warming, and how much warming made one event more likely. The running example is daily maximum temperature at Spanish stations, 1896 to 2026."
label: "app-land-extremes"
date: "2026-12-03"
---

+++ {"part": "abstract"}

Heat and rain extremes at stations: their return levels as fields over space, how those move with warming, and how much warming made one event more likely. The running example is daily maximum temperature at Spanish stations, 1896 to 2026.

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

(app-land-extremes-question)=
## The question and the data

How hot can a summer day get at a place, how sure are we, and how has that moved as the climate warmed? The mean is useless here: the tail is the product.

(fig-app-land-extremes-2)=
:::::::{div}
:class: gs-figure

::::::{div}
:class: gs-flow gs-app-le-tail

:::{div}
:class: gs-flow-title
One station · daily Tx · illustrative
:::

:::::{div}
:class: gs-app-le-panel

::::{div}
:class: gs-app-le-plot

```{image} ../images/applications/land_extremes/fig02_series.png
:alt: An illustrative six-year record of daily maximum temperature: a seasonal cycle with noise, a dashed threshold, each year's maximum in purple and every day above the threshold in green.
```

:::{div}
:class: gs-app-le-thr
threshold $u$
:::
::::

<div class="gs-app-le-years"><span>year 1</span><span>year 6</span></div>
:::::

:::{div}
:class: gs-split
<span class="gs-split-l"></span><span class="gs-split-r"></span>
:::

:::::{div}
:class: gs-pair

:::{div}
:class: gs-app-le-box
<span class="gs-app-le-name"><span class="gs-app-le-dot gs-app-le-dot-max"></span>Block maxima</span><span class="gs-app-le-q">one per year</span>{span .gs-app-le-q}`→ $\mathrm{GEV}(\mu, \sigma, \xi)$`<span class="gs-libs">temporal_block_maxima</span>
:::

:::{div}
:class: gs-app-le-box
<span class="gs-app-le-name"><span class="gs-app-le-dot gs-app-le-dot-exc"></span>Exceedances</span>{span .gs-app-le-q}`every day above $u$`{span .gs-app-le-q}`→ rate $\rho_u$, $\mathrm{GPD}(\sigma_u, \xi)$`<span class="gs-libs">decluster_runs</span>
:::
:::::

:::{div}
:class: gs-join
<span class="gs-app-le-head"></span>
:::

:::{div}
:class: gs-app-le-box
{span .gs-app-le-name}`One tail, one $\xi$`<span class="gs-lvl">L4</span><span class="gs-app-le-q">a point process in (time, value)</span>{span .gs-app-le-q}`→ return level $y_R$`
:::
::::::

:::{div}
:class: gs-figcap
Two ways to keep the tail of a record: six maxima, or every day over a threshold. Both estimate the same shape $\xi$, because both are views of one point process.
:::
:::::::

The data are daily maximum temperatures (Tx) at land stations. The [curriculum in pyrox-xtreme](https://github.com/jejjohnson/pyrox/blob/main/docs/xtreme/tutorials/spatial_extremes.md) runs on the real Copernicus record over Spain, and so does every number on this page:

|  |  |
|---|---|
| Source | Copernicus CDS, in-situ surface land observations, through `xrproducts` `CDSInsituArchive` |
| Record | 198 Spanish stations, 6.8 million daily values, 1896 to 2026 |
| Used | 107 stations with long records: 23 to 120 years each, 49% of the 107 × 125 station-years observed |
| Covariates | elevation, distance to the coast and slope per station, built once |
| Running example | Albacete (1.86° W, 38.95° N): 115 annual maxima from 1901 to 2025, 35.0 to 45.0 °C |

A daily record says almost nothing about its tail directly. The first step is to keep only the part that does: one maximum per year, or every day above a high threshold. The figure shows both on an illustrative record, and the next section shows why they estimate the same thing.

- **Real data, offline fallback.** The tutorial loader serves the cached CDS record when present and a deterministic synthetic one otherwise, so the whole ladder runs without credentials, and every result says which it ran on.
- **Stations are points.** There is no grid until the model makes one, which is why this application has no L3.

(app-land-extremes-levels)=
## Three arrows, no L3

Stations are points, and the spatial GEV maps them straight to a field, so the grid step is part of the L4 model.

| Transition | Card | What is estimated | In the stack |
|---|---|---|---|
| L1 → L2 extract | part of `lnd.tx.extremes` | annual maxima, or declustered exceedances, per station | `pyrox_xtreme.extraction` (`temporal_block_maxima`, `decluster_runs`, `estimate_extremal_index`) |
| L2 → L4 map | **`lnd.tx.extremes`**, `lnd.precip.pot` | GEV parameters as fields over space, shifting with time or warming | `pyrox_xtreme` (`GeneralizedExtremeValueDistribution`, `assemble_nonstationary_gev_fields`); GP fields from `pyrox-gp`; NUTS |
| L4 → L5 derive | `lnd.tx.derive` | return-level change per °C; the probability ratio of an observed event | `pyrox_xtreme` (`nonstationary_return_level`, `nonstationary_return_period`) |

(app-land-extremes-model)=
## One tail, three views

Extreme-value theory gives the tail a fixed form whatever the parent distribution. Block maxima, threshold exceedances and the point process are three ways to fit it, and they share their parameters.

(app-land-extremes-block-maxima-the-gev)=
### Block maxima: the GEV

Let $y_{\text{max},b,j}$ be the maximum at station $j$ in year $b$. For long enough blocks it follows a generalised extreme value distribution with location $\mu$, scale $\sigma > 0$ and shape $\xi$; $\xi < 0$ bounds the tail (heat), $\xi > 0$ makes it heavy (rain):

$$
F(y; \mu, \sigma, \xi) = \exp\left\{ -\left[ 1 + \xi \frac{y - \mu}{\sigma} \right]_+^{-1/\xi} \right\}
$$

The $R$-year return level $y_R$ is the value exceeded with probability $1/R$ in a year:

$$
y_R = \mu - \frac{\sigma}{\xi} \left[ 1 - \left( -\log\left(1 - \frac{1}{R}\right) \right)^{-\xi} \right]
$$

(app-land-extremes-threshold-exceedances-a-rate-and-a-gpd)=
### Threshold exceedances: a rate and a GPD

Keeping every day above a high threshold $u$ uses more of the record. Exceedances arrive at a rate $\rho_u$ per year, and their excesses $y - u$ follow a generalised Pareto distribution with scale $\sigma_u = \sigma + \xi (u - \mu)$ and the same $\xi$:

$$
\mathbb{P}(y - u > v \mid y > u) = \left[ 1 + \frac{\xi v}{\sigma_u} \right]_+^{-1/\xi}, \text{ } y_R = u + \frac{\sigma_u}{\xi} \left[ (R \rho_u)^{\xi} - 1 \right]
$$

Here $y$, $\mu$, $u$, $v$ and $y_R$ are real numbers in °C, $\sigma, \sigma_u > 0$ are in °C too, $\xi \in \mathbb{R}$ has no units, $R$ is in years and $\rho_u$ is in $\mathrm{yr^{-1}}$.

Hot days come in spells, so exceedances are declustered first (`decluster_runs`) or counted with the extremal index (`estimate_extremal_index`); otherwise the rate counts one heatwave several times.

(app-land-extremes-the-point-process-that-holds-both)=
### The point process that holds both

The points $(t_i, y_i)$ with $y_i > u$ form a Poisson process on time × value. Its expected count in a box, $t$ in years, is

$$
\Lambda\left([t_1, t_2] \times [y, \infty)\right) = (t_2 - t_1) \left[ 1 + \xi \frac{y - \mu}{\sigma} \right]_+^{-1/\xi}
$$

The chance of no point above $y$ in one year is $\exp(-\Lambda)$, which is the GEV above; the conditional law of a point's excess over $u$ is the GPD. This is the same object as the [persistence model of Trace Sources](#app-sources): a ground rate in time, a size for each event, and a sieve that keeps only some. There the sieve is a satellite's detection curve; here it is the threshold, $P_d(y) = \mathbf{1}[y > u]$.

(app-land-extremes-letting-the-tail-move)=
### Letting the tail move

Non-stationarity puts a covariate $x(t)$ in the location, with $t$ the year: the calendar year itself in the tutorials, or the global-mean temperature anomaly $G(t)$ for attribution. With $\sigma$ and $\xi$ fixed, every return level shifts one for one with $\mu$:

$$
\mu(t) = \mu_0 + \mu_1 x(t), \text{ } \frac{\partial y_R}{\partial x} = \mu_1 \text{ for every } R
$$

Attribution compares two worlds. For an observed maximum $y_\text{obs}$, the probability ratio is its exceedance probability under today's covariate $x_\text{now}$ over that under a reference one, $x_\text{ref}$:

$$
\mathrm{PR} = \frac{1 - F(y_\text{obs}; x_\text{now})}{1 - F(y_\text{obs}; x_\text{ref})}
$$

(app-land-extremes-example)=
## Albacete, 1901 to 2025

The running example: the longest record in the set, fitted with a linear trend in the location by NUTS (tutorial 10).

:::{figure} ../images/applications/land_extremes/fig03.png
:label: fig-app-land-extremes-3
:alt: Posterior medians from the linear-trend GEV of tutorial 10 on the real record. The curve moves up by about 1.4 °C at every return period, so the same heat is roughly four times as likely.
:width: 100%

Posterior medians from the linear-trend GEV of tutorial 10 on the real record. The curve moves up by about 1.4 °C at every return period, so the same heat is roughly four times as likely.
:::

| Quantity | Posterior [95% interval unless noted] |
|---|---|
| Warming of the location $\mu$ | +0.115 °C per decade [+0.026, +0.202]; +1.43 °C over 1901–2025 [+0.32, +2.50] |
| $\mathbb{P}(\mu_1 > 0 \mid \text{data})$ | 0.994 |
| Shape $\xi$ | −0.09, 90% interval [−0.16, −0.01]: a bounded upper tail, as expected for temperature |
| Model choice | WAIC 443.2 against 447.9 for the stationary fit; a trend in $\sigma$ as well does not help (its slope straddles 0) |
| 100-year level | 43.0 °C under the 1901 climate, 44.4 °C under 2025's: +1.4 °C, the same shift at $R = 10$ and $R = 200$ |
| 1901's 100-year day today | about once in 26 years |

The shift is the same at every return period, as the model says it must be when only $\mu$ moves. The probability ratio between the two climates for 1901's 100-year day is about $100 / 26 \approx 4$. It is a trend in the calendar, not yet an attribution: the covariate is the year, not the warming, and the attribution card swaps one for the other.

(app-land-extremes-stack)=
## The stack

Land extremes owns no assemble library: the model is short enough to live in the fit shelf.

| Step | Libraries | Shelf |
|---|---|---|
| Station data | `xrproducts` (`CDSInsituArchive`, `StationCollection`) | data |
| Extraction | `pyrox_xtreme.extraction`: block maxima, r-largest, thresholds, declustering, extremal index | fit |
| Distributions | `pyrox_xtreme`: GEV and its three types, GPD, their return levels and periods, stationary or not | fit |
| Spatial fields | `pyrox-gp`, `kernellib`; a two-range Gaussian copula, `two_range_correlation` | fit |
| Trends in time | `assemble_nonstationary_gev_fields`; diffrax for the energy-balance trend; Markov GPs from `pyrox-gp` | fit |
| Point processes | `pyrox_xtreme.point_processes` (`TemporalDomain`, `EventHistory`, `integrate_log_intensity`) | fit |
| Synthetic truth | `pyrox_xtreme.simulations` (`simulate_temp_extremes`, `simulate_precip_extremes`, `generate_physical_gmst`) | fit |
| Benchmark | `pipekit-evaluate` | orch |

(app-land-extremes-ladder)=
## The ladder of complexity

Each axis climbs on its own, and the rung below is the reference for the one above. The space axis is already climbed on real data.

(fig-app-land-extremes-4)=
:::::{div}
:class: gs-figure

::::{div}
:class: gs-flow gs-flow-levels gs-le-ladder

:::{div}
:class: gs-flow-title
The space axis · 107 Spanish stations
:::

:::{div}
:class: gs-step gs-step-data
<span class="gs-name">One station</span><span class="gs-tags"><span class="gs-lvl">nb 02</span></span><span class="gs-q">120 maxima near Zaragoza</span>{span .gs-le-res}`$y_{100}$ 43.4 °C [42.1, 46.0]`
:::

:::{div}
:class: gs-arrow
<span class="gs-arrow-label">pool nothing</span>
:::

:::{div}
:class: gs-step gs-step-fit
<span class="gs-name">Every station, alone</span><span class="gs-tags"><span class="gs-lvl">nb 04</span></span><span class="gs-q">107 stations, NUTS or Laplace</span>{span .gs-le-res}`$y_{100}$ interval 3.9 °C wide on average`
:::

:::{div}
:class: gs-arrow
<span class="gs-arrow-label">pool partly</span>
:::

:::{div}
:class: gs-step gs-step-fit
<span class="gs-name">Hierarchical pooling</span><span class="gs-tags"><span class="gs-lvl">nb 05</span></span><span class="gs-q">stations share hyperpriors</span><span class="gs-le-res">interval 2.3 °C wide: 40% narrower</span>
:::

:::{div}
:class: gs-arrow
<span class="gs-arrow-label">pool by distance</span>
:::

:::{div}
:class: gs-step gs-step-fit
{span .gs-name}`A GP field for $\mu(\vect{s})$`<span class="gs-tags"><span class="gs-lvl">nb 07</span></span><span class="gs-q">neighbours share a location</span><span class="gs-le-res">a smooth map of the typical maximum</span>
:::

:::{div}
:class: gs-arrow
<span class="gs-arrow-label">add a covariate</span>
:::

:::{div}
:class: gs-step gs-step-fit
{span .gs-name}`GP fields for $\mu$, $\sigma$`<span class="gs-tags"><span class="gs-lvl">nb 08</span></span>{span .gs-q}`$\log \sigma$ on elevation and coast`{span .gs-le-res}`$\sigma$ smaller high up and inland`
:::

:::{div}
:class: gs-arrow
<span class="gs-arrow-label">free the tail</span>
:::

:::{div}
:class: gs-step gs-step-fit
{span .gs-name}`GP fields for $\mu$, $\sigma$, $\xi$`<span class="gs-tags"><span class="gs-lvl">nb 09</span></span><span class="gs-q">the shape set free too</span>{span .gs-le-res}`$\xi(\vect{s})$ signal to noise 0.14: no map`
:::
::::

:::{div}
:class: gs-figcap
Each rung adds one idea and is checked against the one below. Pooling buys the most; the last rung shows where the data stops.
:::
:::::

(app-land-extremes-the-space-axis-on-real-data)=
### The space axis, on real data

- **Pooling buys the most.** Going from 107 separate fits to a hierarchical one narrows the 100-year interval by 40% on average and its worst case from 18 °C to 6 °C. Spatial fields refine the map; they add less certainty than sharing does.
- **The data says where to stop.** With the shape free in space, the spread of $\xi(\vect{s})$ across stations is 0.14 of its per-station uncertainty: the record cannot map the tail's shape, and a global $\xi$ is the honest choice.
- **The point process changes the data, not only the model.** It uses every exceedance instead of one maximum a year, so its gain is part information and part hypothesis; a fair comparison holds the threshold fixed.

(app-land-extremes-every-axis)=
### Every axis

| Axis | Simplest | Rungs above | In the stack | Status |
|---|---|---|---|---|
| What is kept of the record | annual maxima | the r largest per year; declustered exceedances over a threshold; every exceedance as a point process | `temporal_block_maxima`, `r_largest_block_maxima`, `quantile_threshold`, `decluster_runs`, `estimate_extremal_index` | landed; open a point-process likelihood in GEV parameters |
| Time | stationary | a linear trend in the year (Coles); a forced energy-balance ODE inside NUTS; a state-space GP trend; the trend on global-mean warming instead of the calendar | `assemble_nonstationary_gev_fields`; diffrax; Markov GPs; `generate_physical_gmst` | landed tutorials 10–12, one station; open an observed $G(t)$ series |
| Space: the margins | one station | every station alone; hierarchical pooling; GP fields for $\mu$, then $\sigma$ with covariates, then $\xi$ | `pyrox-gp`, `kernellib` | landed tutorials 04–09 |
| Space: the dependence | stations independent given the fields | a Gaussian copula with two ranges; max-stable or r-Pareto processes for extremes that happen together | `two_range_correlation` | partial the copula; open max-stable |
| Space and time together | trend at one station, fields with no trend | $\mu_0(\vect{s}) + \mu_1(\vect{s}) x(t)$: fields that move, the model of the first card | `assemble_nonstationary_gev_fields` | partial the primitive; open a tutorial on real data |
| The variable | daily maximum temperature, $\xi < 0$ | precipitation, $\xi > 0$ and scaled by Clausius–Clapeyron; wind gusts; compound heat and drought | `simulate_precip_extremes`, `simulate_wind_extremes`, `FrechetType2GEVD` | partial synthetic only; open compound events |
| Inference | NUTS | Laplace; mean-field VI; an amortized set encoder from station maxima to fields | numpyro; pyrox | landed NUTS, Laplace, VI; open the encoder |

(app-land-extremes-the-cycle-on-every-tier)=
### The cycle on every tier

| Tier | Forward model | 1 · Model | 2 · Inference | 3 · Emulator | 4 · Emulator inference | 5 · Amortized |
|---|---|---|---|---|---|---|
| I · Stationary GEV | iid block maxima | exists | NUTS; Laplace | skipped | none | open |
| II · Non-stationary GEV | $\mu$ shifts with $x(t)$ | exists | NUTS, with linear, ODE and state-space trends | skipped | none | open |
| III · Spatial GEV | $\mu_0(\vect{s})$, $\mu_1(\vect{s})$ as GP fields | exists | NUTS and mean-field VI with GP fields | intensity-integral emulator | open | set encoder |
| IV · Point process | a marked spatio-temporal process | generic | NUTS | open | open | open |

(app-land-extremes-suite)=
## The suite: three cards

| Card | Transition | Synthetic truth → oracle | Real-data track | Headline scores | Status |
|---|---|---|---|---|---|
| **`lnd.tx.extremes`** | L2 → L4 | `simulate_temp_extremes` → NUTS over the spatial GEV | CDS in-situ stations over Spain, years held out in blocks | return-level coverage, threshold-weighted CRPS | 4b |
| `lnd.tx.derive` | L4 → L5 | return-level change at a known warming shift | held-out recent decades | error at $x + \Delta x$; coverage of the change per °C | card |
| `lnd.precip.pot` | L2 → L4 | a point process → NUTS | station networks, one network held out at a time | time-rescaling KS; POD and FAR; Clausius–Clapeyron scaling | card |

(app-land-extremes-the-first-card-lndtxextremes)=
### The first card: `lnd.tx.extremes`

With a synthetic truth the maxima are drawn from known $\mu_0$, $\mu_1$, $\sigma$ and $\xi$, so the oracle is NUTS on the true model and the fast rungs (quantile regression, Laplace, an amortized set encoder) are scored against it. With real data there is no truth: years are held out in blocks, and the scores are the threshold-weighted CRPS and the coverage of withheld maxima by the predicted return-level interval. The floor is a stationary GEV per station; the bar is the hierarchical fit, which the tutorials show is already 40% sharper.

- **The headline test is extrapolation.** Fit on years with the covariate below a cut-off, then score the return levels predicted for the warmest held-out years. A model that fits the past and fails there has learned the climatology, not the trend.
- **Attribution is a counterfactual.** The probability ratio needs the world at the reference covariate, which only a model can give, so its card can climb the twin ladder only to the hybrid rung: there is no observed intervention on the climate.

(app-land-extremes-sketch)=
## Sketch

A code sketch of the first card, `lnd.tx.extremes`, on the real record: the names marked today exist; the arguments are sketched. Nothing here runs yet.

```python
import numpyro
from pyrox_xtreme import (
    GeneralizedExtremeValueDistribution,
    assemble_nonstationary_gev_fields,
    nonstationary_return_level,
)
from pyrox_xtreme.extraction import temporal_block_maxima
from xrproducts import CDSInsituArchive

# Shapes: J = 107 stations; Y = 125 years; S = 1,000 posterior draws

# today* (xrproducts)
# daily maximum temperature at every station
archive = CDSInsituArchive(root, preset="cds_insitu_land", time_aggregation="daily")
daily = archive.load()                                             # → (time, J)

# today* (pyrox_xtreme.extraction)
# y_max,b,j = max over year b of Tx_j(t)
maxima = temporal_block_maxima(daily, freq="YS")                   # (time, J) → (Y, J)

# user
def model(maxima, year):
    # μ₀(𝐬), μ₁(𝐬) ~ GP over the stations; log σ, ξ pooled
    mu0, mu1, log_sigma, xi = priors(stations)                     # (J,), (J,), (), ()
    # today* (pyrox_xtreme)
    # μ(𝐬, t) = μ₀(𝐬) + x(t) μ₁(𝐬), t the year of each block
    loc, scale, shape = assemble_nonstationary_gev_fields(
        mu0, mu1, log_sigma, xi, year
    )                                                              # → (Y, J) each
    # today (pyrox_xtreme)
    # y_max,b,j ~ GEV(μ(𝐬_j, t), σ, ξ), missing years masked
    gev = GeneralizedExtremeValueDistribution(loc, scale, shape)
    with numpyro.handlers.mask(mask=observed):
        numpyro.sample("z", gev, obs=maxima)

# today* (pyrox_xtreme)
# y_100(𝐬) under the 2025 covariate, draw by draw
levels = nonstationary_return_level(100.0, loc_2025, scale, shape)  # → (S, J)
```

(app-land-extremes-gaps)=
## Gaps

(app-land-extremes-where-it-doesnt-fit)=
### Where it doesn't fit

- **[1]** **No tail scores and no amortized rung.** The threshold-weighted CRPS is in no library, and neither is a set encoder from station maxima to GEV fields, so the card's fast rungs and its tail score are missing. **Proposed:** The score in pipekit-evaluate; the encoder in geonnax
- **[2]** **No attribution card.** `lnd.tx.derive` scores the change per degree, but the probability ratio of an observed event, the question people ask after a heatwave, has no card; the tutorials' trend is on the calendar year, and no observed $G(t)$ series is in the stack. **Proposed:** A counterfactual card, lnd.tx.attribute, scored on the hybrid rung, with an observed GMST series staged by a GeoBench data recipe
- **[3]** **The point process stops at generic machinery.** pyrox-xtreme has the processes and the GEV, but no likelihood that writes the exceedance intensity in $(\mu, \sigma, \xi)$, so the point-process rung is hand-written and the threshold choice is untested. **Proposed:** A GEV-parametrised exceedance process in pyrox_xtreme, sharing the thinning API that plumax.population uses
- **[4]** **No joint extremes.** Stations are independent given the fields. A heatwave is one event over many stations, and its area, the question for impacts, needs spatial dependence in the tail: the Gaussian copula is a start, max-stable processes are absent. **Proposed:** Max-stable or r-Pareto processes in pyrox_xtreme, with the extremal coefficient as a score

:::{admonition} Sources and status
:class: dropdown
Cards, transitions, tiers and the worked chains from the GeoBench catalogue (7 October 2026), with library names moved to today's and checked against geostack's capability indexes on 2 December 2026. How a card is run and scored is [GeoBench](#lens-geobench); what the applications share is the [Application stack](#app-application-stack). Data and every number from the pyrox-xtreme spatial-extremes tutorials (tutorials 00–12), executed on the real CDS record. The record in the first figure is illustrative, a seeded synthetic series; the return-level plot is redrawn from the posterior medians that tutorial 10 prints (`xtremax/docs/tutorials/spatial_extremes/04_nonstationary/10_nonstationary_parametric.ipynb`, cells 21 and 23), with no new fit.
:::
