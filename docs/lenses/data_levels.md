---
title: "Data levels"
subtitle: "GeoStack · lens 4 of 5 · 1 December 2026"
short_title: "4 · Data levels"
description: "The scientific axis of the data: how far a dataset has come from the instrument, from L0 telemetry to L5 derived products. Each arrow between two levels is a named step, ML can enter at every one, and a benchmark's task is named by its transition. The data-engineering lens is the same data read on the engineering axis: which tool moves and stores it."
label: "lens-data-levels"
date: "2026-12-01"
---

+++ {"part": "abstract"}

The scientific axis of the data: how far a dataset has come from the instrument, from L0 telemetry to L5 derived products. Each arrow between two levels is a named step, ML can enter at every one, and a benchmark's task is named by its transition. The [data-engineering lens](#lens-data-engineering) is the same data read on the engineering axis: which tool moves and stores it.

+++

:::{figure} ../images/lenses/data_levels/fig01.png
:label: fig-lens-data-levels-1
:alt: Shelves
:width: 100%

Key to the colours and markers in this page's figures: the shelf each library sits on, and the badges that point to the notes.
:::

:::{figure} ../images/lenses/data_levels/fig02.png
:label: fig-lens-data-levels-2
:alt: Each level is coloured by the shelf that computes the step into it. The dashed line is the carrier switch between L2 and L3: gappy per-pixel data belongs with the observation tools, a regular grid in time with the state tools. In-situ networks have no L0 or L1; they join by matchup before L3 and by assimilation at L4.
:width: 100%

Each level is coloured by the shelf that computes the step into it. The dashed line is the carrier switch between L2 and L3: gappy per-pixel data belongs with the observation tools, a regular grid in time with the state tools. In-situ networks have no L0 or L1; they join by matchup before L3 and by assimilation at L4.
:::

| Level | Name | Holds | Carrier | Step into it | Computed by |  |
|---|---|---|---|---|---|---|
| L0 | Unstructured observations | raw instrument output: telemetry, counts, packets | raster carrier | — | — |  |
| L1 | Structured observations | calibrated, georeferenced radiances | `GeoArray`, `GeoSwath` | read and calibrate | `geoproducts` readers, `radiomax` radiometry | today |
| L2 | Retrieved observations | per-pixel geophysical variables, with gaps; one stream fans out by domain here | raster carrier | retrieve | `radtrax` (physical), `radiomax` (empirical), `geoops` (matched filter, indices) | today |
| L3 | Analysis | a regular, gap-free grid: the world right now | xarray | grid and gap-fill, with matchup | `geoops` regridding; `pyrox-gp`, `kernellib`, `vardax` optimal interpolation; `geocatalog.matchup` | today |
| L4 | Reanalysis and forecast | dynamical model output: data-constrained, fused or projected | xarray | model and assimilate | `sesmax`, `plumax` with `filterax`, `vardax`, `pipekit-cycle` | today |
| L5 | Derived products | extremes, indicators and impacts computed from L4 | xarray | derive | `pyrox-xtreme` (the skill's `xtremax`), `diagnostix` | open |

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
