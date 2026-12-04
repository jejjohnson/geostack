---
title: "Sensor and observation fusion"
subtitle: "GeoStack · application · 3 December 2026"
short_title: "Sensor fusion"
description: "No sensor is fine in space, time and wavelength at once. Fusion asks whether one latent field can be recovered at the finest sampling of all its inputs, and the suite asks it once for each kind of scale."
label: "app-sensor-fusion"
date: "2026-12-03"
---

+++ {"part": "abstract"}

No sensor is fine in space, time and wavelength at once. Fusion asks whether one latent field can be recovered at the finest sampling of all its inputs, and the suite asks it once for each kind of scale.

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

(app-sensor-fusion-question)=
## The multiscale problem

Every sensor samples the same Earth on four axes at once: **space** (pixel size and PSF), **time** (revisit and overpass), **wavelength** (channels and their responses) and **geometry** (a grid, a swath, a track, a station). No sensor is fine on all four, and fusing two of them means reconciling all four plus a fifth, **fidelity**: what a digital number means and how noisy it is. The figures below are the mental model; the table says what the stack has for each axis.

(fig-app-sensor-fusion-2)=
::::{div}
:class: gs-figure

<div class="gs-scroll"><div class="gs-app-sf" aria-label="Four scales: pixel size, revisit, spectral channels and geometry of seven sensor classes">
<div class="gs-app-sf-row gs-app-sf-head"><span></span><span class="gs-app-sf-title"><span class="gs-name">Pixel size</span><span class="gs-q">finer ← → coarser</span></span><span class="gs-app-sf-title"><span class="gs-name">Revisit</span><span class="gs-q">finer ← → coarser</span></span><span class="gs-app-sf-title"><span class="gs-name">Spectral channels</span><span class="gs-q">finer ← → coarser</span></span><span class="gs-app-sf-title"><span class="gs-name">Geometry</span><span class="gs-q">how it samples</span></span></div>
<div class="gs-app-sf-row gs-app-sf-ticks"><span></span><span class="gs-app-sf-track gs-app-sf-px"><span class="gs-app-sf-tick" style="left:9.9%">1 m</span><span class="gs-app-sf-tick" style="left:50%">100 m</span><span class="gs-app-sf-tick" style="left:90.1%">10 km</span></span><span class="gs-app-sf-track gs-app-sf-rv"><span class="gs-app-sf-tick" style="left:7%">1 min</span><span class="gs-app-sf-tick" style="left:40.2%">1 h</span><span class="gs-app-sf-tick" style="left:65.7%">1 d</span><span class="gs-app-sf-tick" style="left:93.3%">1 mo</span></span><span class="gs-app-sf-track gs-app-sf-sp"><span class="gs-app-sf-tick" style="left:21.5%">1000</span><span class="gs-app-sf-tick" style="left:45.2%">100</span><span class="gs-app-sf-tick" style="left:68.5%">10</span><span class="gs-app-sf-tick" style="left:92.1%">1</span></span><span></span></div>
<div class="gs-app-sf-row"><span class="gs-app-sf-name"><span class="gs-name">Geostationary imager</span><span class="gs-q">GOES ABI, Himawari AHI</span></span><span class="gs-app-sf-track gs-app-sf-px"><span class="gs-app-sf-bar" style="left:64.1%;width:11.5%"></span></span><span class="gs-app-sf-track gs-app-sf-rv"><span class="gs-app-sf-bar" style="left:7.3%;width:18%"></span></span><span class="gs-app-sf-track gs-app-sf-sp"><span class="gs-app-sf-dot" style="left:63.6%"></span></span><span class="gs-app-sf-geo"><span class="gs-app-sf-glyph gs-app-sf-g-grid"></span>fixed grid</span></div>
<div class="gs-app-sf-row"><span class="gs-app-sf-name"><span class="gs-name">LEO multispectral</span><span class="gs-q">Sentinel-2, Landsat 8/9</span></span><span class="gs-app-sf-track gs-app-sf-px"><span class="gs-app-sf-bar" style="left:30.1%;width:15.1%"></span></span><span class="gs-app-sf-track gs-app-sf-rv"><span class="gs-app-sf-dot" style="left:80.6%"></span></span><span class="gs-app-sf-track gs-app-sf-sp"><span class="gs-app-sf-dot" style="left:66.7%"></span></span><span class="gs-app-sf-geo"><span class="gs-app-sf-glyph gs-app-sf-g-swath"></span>swath</span></div>
<div class="gs-app-sf-row"><span class="gs-app-sf-name"><span class="gs-name">Imaging spectrometer</span><span class="gs-q">EMIT, EnMAP, PRISMA</span></span><span class="gs-app-sf-track gs-app-sf-px"><span class="gs-app-sf-dot" style="left:42.5%"></span></span><span class="gs-app-sf-track gs-app-sf-rv"><span class="gs-app-sf-bar" style="left:77.2%;width:15.2%"></span></span><span class="gs-app-sf-track gs-app-sf-sp"><span class="gs-app-sf-dot" style="left:35.8%"></span></span><span class="gs-app-sf-geo"><span class="gs-app-sf-glyph gs-app-sf-g-swath"></span>swath</span></div>
<div class="gs-app-sf-row"><span class="gs-app-sf-name"><span class="gs-name">Atmospheric spectrometer</span><span class="gs-q">TROPOMI</span></span><span class="gs-app-sf-track gs-app-sf-px"><span class="gs-app-sf-dot" style="left:83.8%"></span></span><span class="gs-app-sf-track gs-app-sf-rv"><span class="gs-app-sf-dot" style="left:65.7%"></span></span><span class="gs-app-sf-track gs-app-sf-sp"><span class="gs-app-sf-bar" style="left:7.3%;width:13.6%"></span></span><span class="gs-app-sf-geo"><span class="gs-app-sf-glyph gs-app-sf-g-swath"></span>swath</span></div>
<div class="gs-app-sf-row"><span class="gs-app-sf-name"><span class="gs-name">Nadir altimeter</span><span class="gs-q">Sentinel-6, Jason-3</span></span><span class="gs-app-sf-track gs-app-sf-px"><span class="gs-app-sf-bar" style="left:59.6%;width:26.9%"></span></span><span class="gs-app-sf-track gs-app-sf-rv"><span class="gs-app-sf-dot" style="left:84.3%"></span></span><span class="gs-app-sf-track gs-app-sf-sp"><span class="gs-app-sf-dot" style="left:88.5%"></span></span><span class="gs-app-sf-geo"><span class="gs-app-sf-glyph gs-app-sf-g-track"></span>track points</span></div>
<div class="gs-app-sf-row"><span class="gs-app-sf-name"><span class="gs-name">Wide-swath altimeter</span><span class="gs-q">SWOT KaRIn</span></span><span class="gs-app-sf-track gs-app-sf-px"><span class="gs-app-sf-bar" style="left:58%;width:17.6%"></span></span><span class="gs-app-sf-track gs-app-sf-rv"><span class="gs-app-sf-dot" style="left:90.4%"></span></span><span class="gs-app-sf-track gs-app-sf-sp"><span class="gs-app-sf-dot" style="left:92.1%"></span></span><span class="gs-app-sf-geo"><span class="gs-app-sf-glyph gs-app-sf-g-swath"></span>swath</span></div>
<div class="gs-app-sf-row"><span class="gs-app-sf-name"><span class="gs-name">In situ</span><span class="gs-q">tide gauges, Argo floats</span></span><span class="gs-app-sf-track gs-app-sf-px"><span class="gs-app-sf-dot" style="left:9.9%"></span><span class="gs-app-sf-note" style="left:14.9%">a point</span></span><span class="gs-app-sf-track gs-app-sf-rv"><span class="gs-app-sf-bar" style="left:7.3%;width:76.7%"></span></span><span class="gs-app-sf-track gs-app-sf-sp"><span class="gs-app-sf-dot" style="left:92.1%"></span></span><span class="gs-app-sf-geo"><span class="gs-app-sf-glyph gs-app-sf-g-pins"></span>stations, floats</span></div>
</div></div>

:::{div}
:class: gs-figcap
**Four scales.** Each row is a sensor class, each bar its range on one axis, finer to the left. The fine end of one axis is paid for at another: the geostationary imager revisits every few minutes with kilometre pixels, the multispectral imagers resolve 10 m every few days with a dozen bands, the spectrometers trade pixels or revisit for hundreds of channels, and in situ is exact at a point with no coverage at all. Orders of magnitude, approximate. Revisit is per sensor class; constellations and pointing shorten it.
:::
::::

(fig-app-sensor-fusion-3)=
:::::{div}
:class: gs-figure

::::{div}
:class: gs-app-sf-bal

:::{div}
:class: gs-app-sf-card
<span class="gs-name">Finer pixels</span> {span .gs-app-sf-sym}`$\Delta s$` {span .gs-app-sf-body}`$\propto \Delta s^2$ photons per pixel; in low orbit the dwell $t_\text{int} \le \Delta s / v_\text{g}$, so $\propto \Delta s^3$ in all`
:::

:::{div}
:class: gs-app-sf-card
<span class="gs-name">Narrower channels</span> {span .gs-app-sf-sym}`$\Delta\lambda$` {span .gs-app-sf-body}`$\propto \Delta\lambda$ photons per channel; resolves absorption lines, cancels smooth clutter`
:::

:::{div}
:class: gs-app-sf-mid
<span class="gs-app-sf-link gs-app-sf-link-l"><span class="gs-app-sf-hu"></span><span class="gs-app-sf-hd"></span><span class="gs-app-sf-hr"></span></span><span class="gs-app-sf-pill"><span class="gs-name">Photons per sample</span><span class="gs-q">set the signal-to-noise ratio</span></span><span class="gs-app-sf-link gs-app-sf-link-r"><span class="gs-app-sf-hu"></span><span class="gs-app-sf-hd"></span><span class="gs-app-sf-hl"></span></span>
:::

:::{div}
:class: gs-app-sf-card
<span class="gs-name">Shorter, more frequent looks</span> {span .gs-app-sf-sym}`$t_\text{int}$` {span .gs-app-sf-body}`$\propto t_\text{int}$ photons per look; GEO stares for minutes from 36 000 km, LEO crosses a pixel in ms`
:::

:::{div}
:class: gs-app-sf-card
<span class="gs-name">Wider coverage</span> <span class="gs-app-sf-sym">swath</span> <span class="gs-app-sf-body">more pixels per second to read out and downlink; the orbit fixes the geometry</span>
:::

:::{div}
:class: gs-app-sf-foot
Past the structured-noise floor, more photons stop helping: then a projection or a difference does.
:::
::::

:::{div}
:class: gs-figcap
**The balance.** In the shot-noise limit the number of electrons per sample is $N_\text{e} \propto L \Delta s^2 \Delta\lambda t_\text{int}$ and the SNR is $\sqrt{N_\text{e}}$, where $L$ is the radiance, $\Delta s$ the pixel size, $\Delta\lambda$ the channel width and $t_\text{int}$ the integration time; a pushbroom in low orbit has $t_\text{int} \le \Delta s / v_\text{g}$ with ground speed $v_\text{g}$ about 7 km s⁻¹. From the Retrieval SNR Budget.
:::
:::::

(app-sensor-fusion-each-axis-in-the-stack)=
### Each axis in the stack

| Axis | What makes it hard | In the stack | Missing |
|---|---|---|---|
| **Spatial** | pixels from 10 m to 10 km; the PSF blurs; a pixel, a point and a model cell are different supports | `geoops` `Reproject`, `Resample`, `Mosaic`; `interp_at` reads a grid at points; `pyrox-gp` and `kernellib` for kriging and downscaling | an observation operator that integrates over a pixel's footprint and PSF ① |
| **Temporal** | revisit from minutes to weeks; fixed overpass times; irregular passes | `geocatalog` time queries and `geocatalog.matchup`; `pipekit-array` `window`, `coarsen`; `WindowedCycle` and DA windows | — |
| **Spectral** | one broad band against hundreds of narrow ones; every sensor its own response functions | `radiomax` `response_matrix`, `apply_response` and its adjoint, `band_average`; `radtrax` `BandInstrument` with a spectral shift | — |
| **Geometry** | grids, swaths, along-track points and stations need different carriers and operators | `GeoArray`, `GeoSwath`, `GeoPoints`; `Rasterize`; the GeoArray ↔ CField bridge | — |
| **Fidelity** | digital numbers, calibration and three noise tracks: random, structured, bias | `radiomax` `counts_to_radiance`, `reflectance`; `radtrax` `NoiseModel`, `DiagonalNoise`, `SNRNoise` | models of structured noise: stripes, PRNU, smile (Sources, note 5) |

(app-sensor-fusion-levels)=
## One field, many operators

Every sensor is a linear or near-linear operator on one latent field. Sensor $j$ sees the field $\vect{x}$ through an operator $\mat{H}_j$, with bias $\vect{b}_j$ and noise covariance $\gmat{\Sigma}_{\varepsilon,j}$:

$$
\vect{y}_j = \mat{H}_j \vect{x} + \vect{b}_j + \gvect{\varepsilon}_j, \ \ \ \  \gvect{\varepsilon}_j \sim \mathcal{N}(\vect{0}, \gmat{\Sigma}_{\varepsilon,j})
$$

With a Gaussian prior $\vect{x} \sim \mathcal{N}(\gvect{\mu}_x, \gmat{\Sigma}_x)$ and known biases, the fused posterior has precision $\gmat{\Lambda}_{x \mid y}$ and mean $\hat{\vect{x}}$, and every sensor adds one term. This closed form is the Tier I oracle for every fusion card:

$$
\gmat{\Lambda}_{x \mid y} = \gmat{\Sigma}_x^{-1} + \sum_j \mat{H}_j^\top \gmat{\Sigma}_{\varepsilon,j}^{-1} \mat{H}_j, \ \ \ \  \hat{\vect{x}} = \gmat{\Lambda}_{x \mid y}^{-1} \left( \gmat{\Sigma}_x^{-1} \gvect{\mu}_x + \sum_j \mat{H}_j^\top \gmat{\Sigma}_{\varepsilon,j}^{-1} (\vect{y}_j - \vect{b}_j) \right)
$$

The question is whether a fused product inherits the finest spatial, temporal and spectral sampling of its inputs at once. One card per kind of scale:

| Scale | Example pair | What differs | Forward operator | Card |
|---|---|---|---|---|
| Spatial | TROPOMI (km pixels) ↔ EMIT (60 m), for methane | footprint and point-spread function | blur, then downsample | `obs.fusion.spatial` |
| Temporal | geostationary ABI or FCI (10 minutes) ↔ polar VIIRS or SLSTR (one or two passes a day), for SST | sampling times, the diurnal cycle | sample the state at each sensor's times | **`obs.fusion.temporal`** |
| Spectral | Sentinel-2 MSI (13 bands) ↔ EMIT (285 bands) | spectral response | band integration | `obs.fusion.spectral` |
| Spatio-spectral | EMIT (60 m, many bands) + MSI (20 m SWIR, few bands) → a 20 m hyperspectral cube | both | blur and downsample; band integration | `obs.fusion.spatiospectral` |
| Support | Argo floats and drifters (points) ↔ satellite pixels (areas) | a point against an area | change of support | `obs.fusion.support` |

(app-sensor-fusion-stack)=
## The stack

| Step | Libraries | Shelf |
|---|---|---|
| Operators: PSF, sampling, response | `radtrax.instrument` `PointSpreadFunction`, `GroundSamplingDistance`, `SpectralResponseFunction`; `radiomax` `response_matrix`, `apply_response` | physics |
| Regrid, read at points | `geoops` `Reproject`, `Resample`, `Mosaic`; `functax.interp` `Binning` | data |
| Match-ups in time | `geocatalog` time queries; `pipekit-array` `window` | data |
| Fuse | `gaussx` solves and `kalman_filter`, `rts_smoother`; `vardax` `MultiInstrumentFusion`; `plumax.coupled` `fuse_observations` for methane | fit |
| Fast fusers | `geonnax` networks; `pyrox-gp` and `kernellib` for kriging and downscaling | fit |

The pieces exist; an operator that composes them into $\mat{H}_j$ for a given sensor does not (note 1).

(app-sensor-fusion-ladder)=
## The sensor ladder

Climbing the tiers changes only the operators.

| Tier | Relaxes | Rung |
|---|---|---|
| Linear operators | the reference: the closed form above | — |
| Measured operators | box PSF and linear response become measured ones | process forms $H_\text{PP}$ |
| Biased sensors | sensors agree up to noise becomes a bias and drift per sensor | process forms $H_\text{PP}$ |
| Radiance space | fuse products becomes fuse radiances through the atmosphere | architecture $H_\text{SA}$ |

(app-sensor-fusion-the-cycle-on-every-tier)=
### The cycle on every tier

| Tier | Forward model | 1 · Model | 2 · Inference | 3 · Emulator | 4 · Emulator inference | 5 · Amortized |
|---|---|---|---|---|---|---|
| I · Linear | box PSF, linear response, exact sampling, Gaussian noise | open | exact Bayesian fusion, in closed form | skipped | none | a super-resolution network, a neural process |
| II · Realistic | measured PSF and MTF, real responses (`SpectralResponseFunction`), heteroscedastic noise | open | a GP or BLUE with the true operators | operator emulator | open | open |
| III · Biased | plus inter-sensor bias, drift and viewing geometry | open | the field and the biases, jointly | open | open | open |
| IV · Radiance space | plus the atmosphere through `radtrax`: fuse radiances, not products | open | joint optimal estimation | neural RTM | open | open |

Every cell is open: fusion is the least built of the five.

(app-sensor-fusion-suite)=
## The suite: five cards

(app-sensor-fusion-spatio-spectral-obsfusionspatiospectral)=
### Spatio-spectral: `obs.fusion.spatiospectral`

The latent cube $\mat{X}$ holds $N_{\mathcal{S}_\text{h}}$ bands on a fine grid of $N_{\Omega_x}$ pixels. The hyperspectral sensor sees every band coarsely, through a spatial blur $\mat{B}$ then a downsampling $\mat{S}$; the multispectral sensor sees the fine grid through a spectral response $\mat{R}$ with $N_{\mathcal{S}_\text{m}} \ll N_{\mathcal{S}_\text{h}}$ rows:

$$
\mat{Y}_\text{h} = \mat{X} \mat{B} \mat{S} + \mat{E}_\text{h}, \ \ \ \  \mat{Y}_\text{m} = \mat{R} \mat{X} + \mat{E}_\text{m}
$$

With a Gaussian prior in a low-dimensional spectral subspace, the posterior mean solves a Sylvester equation in closed form: an exact oracle for super-resolution networks and neural processes. Scores are the spectral angle per pixel, the error in the methane bands, and a transfer score: the matched filter's detection limit on the fused 20 m cube against the 60 m original.

(app-sensor-fusion-temporal-obsfusiontemporal-the-first-card)=
### Temporal: `obs.fusion.temporal`, the first card

The SST field $\vect{x}_t$ evolves on a 10-minute clock with linear dynamics $\mat{F}$ (advection and a diurnal forcing) and process noise $\gvect{\eta}_t$. The geostationary sensor sees every step coarsely; the polar sensor sees only its overpass times $\mathcal{T}_\text{leo}$, finely:

$$
\vect{x}_{t+1} = \mat{F} \vect{x}_t + \gvect{\eta}_t, \ \ \ \  \vect{y}_{\text{geo},t} = \mat{H}_\text{geo} \vect{x}_t + \gvect{\varepsilon}_{\text{geo},t}, \ \ \ \  \vect{y}_{\text{leo},t} = \mat{H}_\text{leo} \vect{x}_t + \gvect{\varepsilon}_{\text{leo},t} \text{ for } t \in \mathcal{T}_\text{leo}
$$

This is a linear-Gaussian state space, so a Kalman smoother is the exact oracle, the same one [Calibration](#app-calibration)'s `cal.lgss` tests. Scores are the error in diurnal amplitude and phase, the resolution gained in space and time (spectra against each input alone), coverage in the gaps, and bias against drifters, where `obs.fusion.support` takes over. The floor is the better input alone; the bar is the operational blend (OSTIA).

(app-sensor-fusion-sketch)=
## Sketch

A code sketch of the first card, `obs.fusion.temporal`: the names marked today exist; the arguments are sketched. Nothing here runs yet.

```python
import gaussx

# Shapes: N cells; T 10-minute steps; S posterior draws

# user
# x_{t+1} = F x_t + η_t; y_geo every step, y_leo only at overpasses (masked elsewhere)
ssm = build_sst_ssm(transition, process_cov, h_geo, h_leo, overpass_mask)

# today* (gaussx)
# p(x_t | y_{1:t}): the forward pass
filtered = gaussx.kalman_filter(ssm, observations)                # (T, M) → (T, N)

# today* (gaussx)
# p(x_t | y_{1:T}): the exact oracle for every faster fuser
smoothed = gaussx.rts_smoother(ssm, filtered)                      # → (T, N)

# user
# diurnal amplitude and phase error; space and time spectra against each input
scores = fusion_scores(smoothed, truth, inputs)
```

(app-sensor-fusion-gaps)=
## Gaps

(app-sensor-fusion-where-it-doesnt-fit)=
### Where it doesn't fit

- **[1]** **No footprint-aware observation operator.** Regridding and point reads exist (Reproject, Resample, interp_at), but nothing in the indexes integrates a field over a sensor's footprint and PSF, which is what fusing a 20 m band with a 7 km column needs. **Proposed:** An issue on where it lives: geoarray beside interp_at for the geometry, radtrax for the PSF.
- **[2]** **No sensor-operator library.** PSF, sampling and response objects exist (`radtrax.instrument`), but nothing composes them into the operator $\mat{H}_j$ of a named sensor, with its adjoint, on a carrier. Every fusion card needs one. **Proposed:** An operator per sensor class in geoops or radtrax, built from radtrax.instrument and radiomax, with its adjoint for the closed form
- **[3]** **No closed-form spatio-spectral fusion.** The Sylvester-equation posterior is the oracle of the spatio-spectral card and is in no library. **Proposed:** Write it for the card first; move it to gaussx if a second user appears

:::{admonition} Sources and status
:class: dropdown
Cards, transitions, tiers and the worked chains from the GeoBench catalogue (7 October 2026), with library names moved to today's and checked against geostack's capability indexes on 2 December 2026. How a card is run and scored is [GeoBench](#lens-geobench); what the applications share is the [Application stack](#app-application-stack). Sensor figures are orders of magnitude; the photon budget is from the Retrieval SNR Budget.
:::
