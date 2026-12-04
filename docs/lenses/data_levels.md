---
title: "Data levels"
subtitle: "GeoStack · lens 1 of 5 · 1 December 2026"
short_title: "1 · Data levels"
description: "The scientific axis of the data: how far a dataset has come from the instrument, from L0 telemetry to L5 derived products. Each arrow between two levels is a named step, ML can enter at every one, and a benchmark's task is named by its transition. The data-engineering lens is the same data read on the engineering axis: which tool moves and stores it."
label: "lens-data-levels"
date: "2026-12-01"
---

+++ {"part": "abstract"}

The scientific axis of the data: how far a dataset has come from the instrument, from L0 telemetry to L5 derived products. Each arrow between two levels is a named step, ML can enter at every one, and a benchmark's task is named by its transition. The [data-engineering lens](#lens-data-engineering) is the same data read on the engineering axis: which tool moves and stores it.

+++

<div class="gs-legend" aria-label="Shelves">
<div><span class="gs-chip gs-describe"></span><span class="gs-k gs-describe">describe</span><span class="gs-who">mathax</span></div>
<div><span class="gs-chip gs-fit"></span><span class="gs-k gs-fit">fit</span><span class="gs-who">inferax, pyrox</span></div>
<div><span class="gs-chip gs-physics"></span><span class="gs-k gs-physics">physics</span><span class="gs-who">GeoNumerics</span></div>
<div><span class="gs-chip gs-data"></span><span class="gs-k gs-data">data</span><span class="gs-who">GeoStack (geotoolz)</span></div>
<div><span class="gs-chip gs-assemble"></span><span class="gs-k gs-assemble">assemble</span><span class="gs-who">GeoModels</span></div>
<div><span class="gs-chip gs-orch"></span><span class="gs-k gs-orch">orchestrate</span><span class="gs-who">pipekit</span></div>
<div><span class="gs-chip gs-chip-dash"></span><span class="gs-who">dashed, numbered: off the shelf the lens expects, or no library yet</span></div>
<div><span class="gs-badge gs-badge-d">D</span><span class="gs-who">handed to the data-engineering lens</span></div>
<div><span class="gs-badge gs-badge-p">P</span><span class="gs-who">has a probabilistic-numerics counterpart</span></div>
</div>

(fig-lens-data-levels-2)=
::::{div}
:class: gs-figure

<div class="gs-flow gs-flow-levels" aria-label="The data levels L0 to L5">
<div class="gs-step gs-step-data"><span class="gs-name">Unstructured observations</span><span class="gs-tags"><span class="gs-badge gs-badge-d">D</span><span class="gs-lvl">L0</span></span><span class="gs-q">counts, packets, telemetry</span><span class="gs-libs">raw files</span><span class="gs-io"><span class="gs-io-k">index</span><span class="gs-mono">geocatalog</span> · <span class="gs-io-k">stage</span><span class="gs-mono">geocloud</span></span></div>
<div class="gs-arrow"><span class="gs-arrow-label">read, calibrate</span></div>
<div class="gs-step gs-step-data"><span class="gs-name">Structured observations</span><span class="gs-tags"><span class="gs-badge gs-badge-d">D</span><span class="gs-lvl">L1</span></span><span class="gs-q">calibrated, georeferenced radiances</span><span class="gs-libs">GeoArray · GeoSwath</span><span class="gs-io"><span class="gs-io-k">read</span><span class="gs-mono">geoproducts, georeader</span> · <span class="gs-io-k">index</span><span class="gs-mono">GeoSlice</span> · <span class="gs-io-k">store</span>COG via <span class="gs-mono">geocloud</span></span></div>
<div class="gs-arrow gs-arrow-l"><span class="gs-arrow-label">retrieve</span></div>
<div class="gs-pair">
<div class="gs-step gs-step-physics"><span class="gs-name">Retrieved observations</span><span class="gs-tags"><span class="gs-lvl">L2</span></span><span class="gs-q">retrieved per pixel, with gaps; fans out by domain</span><span class="gs-libs">GeoArray</span><span class="gs-io"><span class="gs-io-k">read</span><span class="gs-mono">geoproducts</span> · <span class="gs-io-k">index</span><span class="gs-mono">GeoSlice</span> · <span class="gs-io-k">store</span>COG via <span class="gs-mono">geocloud</span></span></div>
<div class="gs-step gs-step-plain"><span class="gs-name">In-situ observations</span><span class="gs-tags"><span class="gs-lvl">L2</span></span><span class="gs-q">profiles, stations, drifters; no L0 or L1</span><span class="gs-libs">GeoPoints</span><span class="gs-io"><span class="gs-io-k">pair</span><span class="gs-mono">geocatalog.matchup</span></span></div>
</div>
<div class="gs-join gs-join-lab"><span class="gs-arrow-label">grid, gap-fill, matchup</span></div>
<div class="gs-switch"><span class="gs-switch-above">above: observation carriers (GeoArray, GeoPoints) and tools</span><span class="gs-switch-line"></span><span class="gs-switch-below">carrier switch · below: xarray, state tools</span></div>
<div class="gs-step gs-step-fit"><span class="gs-name">Analysis</span><span class="gs-tags"><span class="gs-lvl">L3</span></span><span class="gs-q">a regular, gap-free grid: the world right now</span><span class="gs-libs">xarray</span><span class="gs-io"><span class="gs-io-k">read</span><span class="gs-mono">xrproducts</span> · <span class="gs-io-k">index</span><span class="gs-mono">geocatalog.states</span> · <span class="gs-io-k">store</span>Zarr, NetCDF</span></div>
<div class="gs-arrow"><span class="gs-arrow-label">model, assimilate</span></div>
<div class="gs-step gs-step-assemble"><span class="gs-name">Reanalysis, forecast</span><span class="gs-tags"><span class="gs-lvl">L4</span></span><span class="gs-q">output of a dynamical model</span><span class="gs-libs">xarray</span><span class="gs-io"><span class="gs-io-k">read</span><span class="gs-mono">xrproducts</span> · <span class="gs-io-k">index</span><span class="gs-mono">geocatalog.states</span> · <span class="gs-io-k">store</span>Zarr, NetCDF</span></div>
<div class="gs-arrow"><span class="gs-arrow-label">derive</span></div>
<div class="gs-step gs-step-fit gs-step-dashed"><span class="gs-name">Derived products</span><span class="gs-tags"><span class="gs-lvl">L5</span></span><span class="gs-q">extremes, indicators, impacts; still open</span><span class="gs-libs">xarray</span><span class="gs-io"><span class="gs-io-k">read</span><span class="gs-mono">xrproducts</span> · <span class="gs-io-k">index</span><span class="gs-mono">geocatalog.states</span> · <span class="gs-io-k">store</span>Zarr, NetCDF</span></div>
</div>

:::{div}
:class: gs-figcap
Each level is coloured by the shelf that computes the step into it. The dashed line is the carrier switch between L2 and L3: gappy per-pixel data belongs with the observation tools, a regular grid in time with the state tools. In-situ networks have no L0 or L1: their observations enter at L2 on `GeoPoints`, beside the retrievals, and join them by matchup.
:::
::::

| Level | Name | Holds | Carrier | Step into it | Computed by |  |
|---|---|---|---|---|---|---|
| L0 | Unstructured observations | raw instrument output: telemetry, counts, packets | raster carrier | — | — |  |
| L1 | Structured observations | calibrated, georeferenced radiances | `GeoArray`, `GeoSwath` | read and calibrate | `geoproducts` readers, `radiomax` radiometry | today |
| L2 | Retrieved observations | per-pixel geophysical variables, with gaps; one stream fans out by domain here; in-situ profiles and stations sit beside them | raster carrier; `GeoPoints` for in-situ | retrieve | `radtrax` (physical), `radiomax` (empirical), `geoops` (matched filter, indices) | today |
| L3 | Analysis | a regular, gap-free grid: the world right now | xarray | grid and gap-fill, with matchup | `geoops` regridding; `pyrox-gp`, `kernellib`, `vardax` optimal interpolation; `geocatalog.matchup` | today |
| L4 | Reanalysis and forecast | dynamical model output: data-constrained, fused or projected | xarray | model and assimilate | `sesmax`, `plumax` with `filterax`, `vardax`, `pipekit-cycle` | today |
| L5 | Derived products | extremes, indicators and impacts computed from L4 | xarray | derive | `pyrox-xtreme` (the skill's `xtremax`), `diagnostix` | open |

(fig-lens-data-levels-3)=
::::{div}
:class: gs-figure

<div class="gs-flow gs-flow-levels gs-flow-ops" aria-label="The operations between the data levels, with the levels on the arrows">
<div class="gs-arrow"><span class="gs-arrow-label"><span class="gs-lvl-code">L0</span>unstructured observations</span></div>
<div class="gs-step gs-step-data"><span class="gs-name">Read, calibrate</span><span class="gs-tags"><span class="gs-badge gs-badge-d">D</span><span class="gs-lvl">L0 → L1</span></span><span class="gs-q">raw telemetry to calibrated, georeferenced radiances</span><span class="gs-libs">geoproducts readers · radiomax radiometry</span></div>
<div class="gs-arrow"><span class="gs-arrow-label"><span class="gs-lvl-code">L1</span>structured observations</span></div>
<div class="gs-step gs-step-physics"><span class="gs-name">Retrieve</span><span class="gs-tags"><span class="gs-lvl">L1 → L2</span></span><span class="gs-q">radiances to per-pixel variables; fans out by domain</span><span class="gs-libs">radtrax · radiomax · geoops</span></div>
<div class="gs-arrow"><span class="gs-arrow-label"><span class="gs-lvl-code">L2</span>retrieved and in-situ observations</span></div>
<div class="gs-step gs-step-fit"><span class="gs-name">Grid, gap-fill</span><span class="gs-tags"><span class="gs-lvl">L2 → L3</span></span><span class="gs-q">the carrier switches here, from raster carrier to xarray; in-situ joins by matchup</span><span class="gs-libs">geoops · pyrox-gp · kernellib · vardax OI · geocatalog.matchup</span></div>
<div class="gs-arrow"><span class="gs-arrow-label"><span class="gs-lvl-code">L3</span>analysis</span></div>
<div class="gs-step gs-step-assemble"><span class="gs-name">Model, assimilate</span><span class="gs-tags"><span class="gs-lvl">L3 → L4</span></span><span class="gs-q">a dynamical model constrained by the data; in-situ joins by assimilation</span><span class="gs-libs">sesmax · plumax + filterax · vardax · pipekit-cycle</span></div>
<div class="gs-arrow"><span class="gs-arrow-label"><span class="gs-lvl-code">L4</span>reanalysis, forecast</span></div>
<div class="gs-step gs-step-fit gs-step-dashed"><span class="gs-name">Derive</span><span class="gs-tags"><span class="gs-lvl">L4 → L5</span></span><span class="gs-q">extremes, indicators, impacts; still open</span><span class="gs-libs">pyrox-xtreme · diagnostix</span></div>
<div class="gs-arrow"><span class="gs-arrow-label"><span class="gs-lvl-code">L5</span>derived products</span></div>
</div>

:::{div}
:class: gs-figcap
The same chain read the other way: each box is an operation and each arrow is the data level it hands on, so a step is named by the levels on its two arrows. Each operation is coloured by the shelf that computes it. In-situ networks have no L0 or L1; they join at two operations, by matchup when gridding and by assimilation when modelling.
:::
::::

(lens-data-levels-levels)=
### Three layers on the way into a model

| Layer | What it is | Who owns the step into it |
|---|---|---|
| Scientific data | observations on the raster carrier, states on xarray | the readers: `geoproducts`, `xrproducts` |
| ML-ready data | cached, CF-compliant tensors with provenance and content-addressed splits | GeoStack: harmonisation and patching, `geopatcher` (`PatchCache`, `geopatcher.integrations.train`) |
| Embeddings | latent representations; a decoder maps them back to fields | GeoML: `geonnax` encoders |

(lens-data-levels-conventions-to-keep)=
### Conventions to keep

- **Place by the stack's definitions, not a product's label.** A gridded, gap-free map made by interpolation is often sold as "L4"; here it is L3, because no dynamical model produced it. Give the provider's label beside it.
- **L2 has two names.** The overview's L2 is retrieved observations with gaps, so gap filling is L2 → L3; pipekit-evaluate's `LEVEL_NAMES` call L2 "gap-filled observations". Say which convention a page follows.
- **"L" means a data level.** One older page uses it for code; describe code by its kind and rung instead.
- **Levels sit between packages.** Inside a model or an analysis step the data is plain arrays; a plan names where labels are dropped and put back, and the carrier switch.

:::{admonition} Sources and status
:class: dropdown
Shelves as on the [Layer Map](../design/stack_layer_map.md) (geostack PR #331). "Inherited" marks libraries the stack uses but does not contribute to. The levels are from geostack's `data-levels` skill.
:::
