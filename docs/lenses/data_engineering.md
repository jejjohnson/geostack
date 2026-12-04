---
title: "Data engineering"
subtitle: "GeoStack · lens 5 of 5 · 1 December 2026"
short_title: "5 · Data engineering"
description: "The geoscience software and data engineering view: the pipeline geotoolz solves, in ten steps from search to publish. It is xarray's split, apply and combine, with the steps a geospatial pipeline needs before it (search, catalog, save, stream) and after it (write, commit, publish). The other lenses stand on it: every box marked D hands its data work to one of these steps."
label: "lens-data-engineering"
date: "2026-12-01"
---

+++ {"part": "abstract"}

The geoscience software and data engineering view: the pipeline geotoolz solves, in ten steps from search to publish. It is xarray's split, apply and combine, with the steps a geospatial pipeline needs before it (search, catalog, save, stream) and after it (write, commit, publish). The other lenses stand on it: every box marked D hands its data work to one of these steps. Under the steps sit the carriers, which every lens holds.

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

(fig-lens-data-engineering-2)=
::::{div}
:class: gs-figure

<div class="gs-flow gs-flow-levels" aria-label="The ten data-engineering steps from search to publish">
<div class="gs-flow-title">I · Find</div>
<div class="gs-step gs-step-data"><span class="gs-name">Search</span><span class="gs-tags"><span class="gs-lvl">1</span></span><span class="gs-q">STAC, CMR, earthaccess, Earth Engine</span><span class="gs-libs">geocatalog.sources</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-data"><span class="gs-name">Catalog</span><span class="gs-tags"><span class="gs-lvl">2</span></span><span class="gs-q">index once, query fast; matchups</span><span class="gs-libs">geocatalog: build, query, matchup</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-data"><span class="gs-name">Save</span><span class="gs-tags"><span class="gs-lvl">3</span></span><span class="gs-q">stage what you need</span><span class="gs-libs">geocatalog.staging · geocloud</span></div>
<div class="gs-arrow"></div>
<div class="gs-flow-title">II · Process</div>
<div class="gs-step gs-step-data"><span class="gs-name">Stream</span><span class="gs-tags"><span class="gs-lvl">4</span></span><span class="gs-q">a field to cut: readers, COG range reads</span><span class="gs-libs">geopatcher.fields · geoproducts</span><span class="gs-libs">geocloud.cog</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-data"><span class="gs-name">Split</span><span class="gs-tags"><span class="gs-lvl">5</span></span><span class="gs-q">geometry × sampler × window</span><span class="gs-libs">geopatcher SpatialPatcher</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-data"><span class="gs-name">Apply</span><span class="gs-tags"><span class="gs-lvl">6</span></span><span class="gs-q">an operator per patch</span><span class="gs-libs">geoops · pipekit maps</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-data"><span class="gs-name">Combine</span><span class="gs-tags"><span class="gs-lvl">7</span></span><span class="gs-q">window-weighted merge</span><span class="gs-libs">geopatcher OverlapAdd, Mean</span></div>
<div class="gs-arrow"></div>
<div class="gs-flow-title">III · Deliver</div>
<div class="gs-step gs-step-data"><span class="gs-name">Write</span><span class="gs-tags"><span class="gs-lvl">8</span></span><span class="gs-q">CRS, transform, fill kept</span><span class="gs-libs">geocloud write_cog · geoops WriteCOG</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-plain gs-step-dashed"><span class="gs-name">Commit</span><span class="gs-tags"><span class="gs-lvl">9</span></span><span class="gs-q">a version, all at once</span><span class="gs-libs">Icechunk · proposed</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-plain gs-step-dashed"><span class="gs-name">Publish</span><span class="gs-tags"><span class="gs-lvl">10</span></span><span class="gs-q">a record others can find</span><span class="gs-libs">product catalog · proposed</span></div>
</div>

:::{div}
:class: gs-figcap
One carrier, `geoarray.GeoArray`, flows through every step; `pipekit` composes them. From L3 on, the same steps run on xarray through `xrtoolz` and `load_xarray`.
:::
::::

| Step | # | Libraries | State |
|---|---|---|---|
| I · FIND |  |  |  |
| Search | 1 | `geocatalog.sources`: `STACSource`, `CMRSource`, `EarthAccessSource`, `GEESource`; `xrproducts` for CMEMS, CDS, AEMET | today |
| Catalog | 2 | `geocatalog`: `build_raster_catalog`, `build_state_catalog`, `query` by `GeoSlice`, GeoParquet; `geocatalog.matchup`; `geocatalog.states` for model states | today |
| Save | 3 | `geocatalog.staging` `stage`; `geocloud.files` `download`, `sync` | today |
| II · PROCESS |  |  |  |
| Stream | 4 | `geocatalog.patch` `field_for`, `geopatcher.fields` `CogField`; `geoproducts` readers as `geoarray.RasterSource`; `geocloud.cog` `CogSource` | today |
| Split | 5 | `geopatcher` `SpatialPatcher`, `TemporalPatcher`: geometry × sampler × window | today |
| Apply | 6 | `geoops` operators per patch; `geopatcher.run` `parallel_map`, `pipekit` `Map`, `ThreadMap` | today |
| Combine | 7 | `geopatcher.spatial.aggregation` `OverlapAdd`, `Mean` | today |
| III · DELIVER |  |  |  |
| Write | 8 | `geocloud.cog` `write_cog`, `geoops` `WriteCOG`; Zarr through `geocloud.fs` `filesystem` | today |
| Commit | 9 | Icechunk: a version of many files, written in one transaction | proposed |
| Publish | 10 | a product catalog others can search; the next search starts there | proposed |

(lens-data-engineering-data)=
### Where the other lenses hand off

| Lens | Step there | Steps here | Through |
|---|---|---|---|
| [Scientific ML](#lens-scientific-ml) | D Learning | split, stream | `geopatcher.integrations.train` turns patches into training batches |
| [Mathematical modelling](#lens-mathematical-modelling) | D Measurements | search, catalog, save, stream | the observing track starts here |
| [Mathematical modelling](#lens-mathematical-modelling) | D Regridded | apply, write | `geoops` reproject and resample |
| [Mathematical modelling](#lens-mathematical-modelling) | D Compare | catalog | `geocatalog.matchup` pairs model and observation |
| [Ocean surface](#app-ocean-surface) | D Products | search, save | `xrproducts`: the xarray lane |
| [Application stack](#app-application-stack) · levels | D Find, stage | search, catalog, save |  |
| [Application stack](#app-application-stack) · levels | D Read, calibrate; one grid | stream | `geoproducts.stack` |
| [Application stack](#app-application-stack) · levels | D Grid | apply |  |
| [Application stack](#app-application-stack) · levels | D Run at scale, store | split, apply, combine, write, commit, publish | the whole process and deliver parts |
| [Sources](#app-sources) | D Find, read | search, catalog, save, stream |  |

(lens-data-engineering-carriers-what-flows-between-the-steps)=
### Carriers: what flows between the steps

A carrier is an array plus the names that stop it being misread. The stack has three of its own and meets xarray's at its edges; each answers one question about where a value is, and refuses the others. All three stack carriers keep one contract: hold the array (don't subclass it), keep the array as the traced leaf, add no arithmetic operators, and do element-wise maths through `combine`, which checks the one rule (same dims, same grid, same stagger). A carrier refuses a mismatch and never repairs one; regridding and staggering are explicit, named conversions. The data levels split the carriers too: the raster carriers hold L0 to L2, xarray holds L3 to L5.

(fig-lens-data-engineering-3)=
::::{div}
:class: gs-figure

<div class="gs-flow gs-flow-levels gs-de-carriers" aria-label="The carrier ladder from a plain array to xarray">
<div class="gs-step gs-step-plain"><span class="gs-name">Plain array</span><span class="gs-q">shape only</span><span class="gs-libs">numpy · jax</span></div>
<div class="gs-arrow"><span class="gs-arrow-label">+ dim names, labels</span></div>
<div class="gs-step gs-step-orch"><span class="gs-name">DimArray</span><span class="gs-q">which axis is which</span><span class="gs-libs">pipekit-array</span></div>
<div class="gs-split gs-de-split"><span class="gs-split-l"></span><span class="gs-split-r"></span><span class="gs-de-split-label gs-de-split-label-l">+ transform, CRS</span><span class="gs-de-split-label gs-de-split-label-r">+ stagger</span></div>
<div class="gs-pair">
<div class="gs-step gs-step-data"><span class="gs-name">GeoArray</span><span class="gs-q">where on Earth</span><span class="gs-libs">+ GeoSwath, GeoPoints</span><span class="gs-libs">geotoolz-array</span></div>
<div class="gs-step gs-step-physics"><span class="gs-name">CField</span><span class="gs-q">where in the cell</span><span class="gs-libs">T, U, V, X</span><span class="gs-libs">gridax</span></div>
</div>
<div class="gs-switch gs-de-jit"><span class="gs-switch-above">GeoArray ↔ A-grid CField: the one geo–grid bridge</span><span class="gs-switch-above">all pytrees, with states and the DA vector: inside jit, grad and vmap</span><span class="gs-switch-line"></span><span class="gs-switch-below">jit boundary · to_xarray ↓ · from_xarray ↑</span></div>
<div class="gs-step gs-step-plain"><span class="gs-name">xr.DataArray, Dataset, DataTree</span><span class="gs-q">which value at which coordinate; lazy, on disk</span><span class="gs-libs">xarray · xrtoolz</span></div>
</div>

:::{div}
:class: gs-figcap
Colours follow the shelves: DimArray in pipekit, the geo carriers in GeoStack, CField in GeoNumerics, xarray outside the stack. After the [carrier arrays](#bg-carrier-arrays) page and the [carrier trees](#bg-carrier-trees) page.
:::
::::

| Carrier | Answers | Library | Held in |
|---|---|---|---|
| Plain array | shape only | NumPy, JAX | every kernel, once it unwraps |
| DimArray | which axis is which | `pipekit-array` | scientific ML and inverse problems: ensembles, innovation statistics, anything off the grid |
| GeoArray, GeoSwath, GeoPoints | where on Earth each pixel is | `geotoolz-array` (`geoarray`) | data engineering steps 4 to 8; remote sensing and sources; the observing track |
| CField | where in the cell each value sits | `gridax` | discretisation chapters 8, 10 to 13 and 23; the modelling track; sesmax states |
| pytree | what the solver sees | Equinox modules | model states, the DA control vector, parameters: everything `grad` reaches |
| xr.DataArray, Dataset, DataTree | which value at which coordinate, lazily and on disk | xarray, `xrtoolz` | L3 to L5 products, ocean products, files in and out; never inside `jit` |

(lens-data-engineering-conversions)=
### Conversions

| Conversion | Does | In |
|---|---|---|
| `to_xarray`, `from_xarray` | a carrier to and from a `DataArray` (grids, swaths) or `Dataset` (points) | `geoarray.interop.xarray` |
| `to_dataset`, `from_dataset`, `to_datatree`, `from_datatree` | carriers on one grid as one `Dataset`; several grids as one `DataTree` | `geoarray.interop.xarray` |
| `from_georeader`, `to_georeader` | georeader's `GeoTensor` in and out, zero-copy; a `GeoTensor` is refused everywhere else | `geoarray.interop.georeader` |
| GeoArray ↔ A-grid CField | the one bridge between where on Earth and where in the cell | `geoarray`, `gridax` |
| `load_xarray`, `load_raster` | catalog rows to an `xr.Dataset` or a mosaicked `GeoArray` | `geocatalog.load` |

:::{admonition} Sources and status
:class: dropdown
Shelves as on the [Layer Map](../design/stack_layer_map.md) (geostack PR #331). "Inherited" marks libraries the stack uses but does not contribute to. The steps are geotoolz's search · catalog · save · stream · split · apply · combine · write · commit · publish.
:::
