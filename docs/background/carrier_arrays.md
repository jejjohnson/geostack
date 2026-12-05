---
title: "Which axis, which pixel, which face: what does each carrier know?"
subtitle: "GeoStack · background · carriers · 1 of 2: one array"
short_title: "Carrier arrays"
description: "A carrier is an array plus the names that stop it being misread. The stack has three of its own, DimArray, GeoArray and CField, and meets a fourth, xarray's DataArray, at its edges. Each answers one question about where a value is and refuses the others. A candidate, coordax's Field, would ask the DataArray's question inside the trace, and every section says what it would change. One data-assimilation window over the North Atlantic carries every section."
label: bg-carrier-arrays
date: "2026-12-04"
keywords: [carriers, DimArray, GeoArray, GeoSwath, GeoPoints, CField, xarray, coordax, stagger, georeference, data assimilation]
---

+++ {"part": "abstract"}

A carrier is an array plus the names that stop it being misread. The stack has three of its own, `DimArray`, `GeoArray` and `CField`, and meets a fourth, xarray's `DataArray`, at its edges. Each answers one question about where a value is, and refuses the others. A candidate from outside the stack, coordax's `Field`, would ask the `DataArray`'s question inside the trace; it sits beside the three, not in place of any, and each section says where it would fit and where it would not. One data-assimilation window over the North Atlantic carries every section.

+++

:::{important} TL;DR: three stack carriers, one outside, one rule each
- **`DimArray`** (pipekit-array) answers *which axis is which*: data, dim names and static labels, no geography. Every carrier becomes one when its defining dims are consumed.
- **`GeoArray`** (geotoolz-array) answers *where on Earth each pixel is*: an affine transform, a CRS, a fill value and attrs. `GeoSwath` carries a swath's per-pixel geolocation; `GeoPoints` carries samples with no grid, in two modes: moving platforms with a time per sample, and fixed stations sharing a time axis.
- **`CField`** (gridax, on main since 23 Nov 2026) answers *where in the cell each value sits*: one stagger per grid axis. It never holds its grid; the operator does.
- **`xr.DataArray`** answers *which value sits at which coordinate*: coordinate arrays, alignment by value, lazy dask chunks. It is the carrier for files and for data bigger than memory, and it never crosses `jit`.
- **A candidate, `coordax.Field`** (not pinned) asks the `DataArray`'s question inside the trace: named axes with static coordinate objects, `cmap` over the names, and a round trip to xarray that keeps the index coordinates (not attrs or `spatial_ref`). It sits beside `DimArray`, not in its place.
- **One contract binds the three stack carriers**: hold the array (don't subclass it), the array is the traced leaf, no arithmetic operators, and element-wise maths through `combine`, which checks the carrier's one rule: same dims, same grid, same stagger. The limit: a carrier refuses a mismatch; it never repairs one. Regridding and staggering are explicit, named conversions.
:::

(bg-carrier-arrays-serve)=
## Who and what the carriers serve

A carrier exists for the people who will hold it and the packages that will take it. Each of the four is shaped around one group of users, and around the packages those users already work in. That is the real reason there are several: each carries only the names its own users read.

:::{table} Who holds each carrier, what they ask of it, and what they hold in the window.
:label: tbl-carrier-arrays-users
| Users | They ask | They hold | In the window |
|---|---|---|---|
| **Remote-sensing and EO researchers** | where on Earth is this pixel, and what does this sensor see there? | `GeoArray`, `GeoSwath`, `GeoPoints` | GLORYS, GEBCO, nadir tracks, the SWOT swath, tide gauges |
| **Model and numerics developers** | where in the cell is this value, and which stencil reads it? | `CField` | $\eta$, $u$, $v$ and the depth on the C-grid |
| **ML and DA researchers** | which axis is which, and what shape goes into the solver? | `DimArray`, plain arrays, the pytree | ensembles, innovation statistics, the DA vector |
| **Anyone crossing the `jit` boundary** (candidate) | which value sits at which coordinate, inside the trace? | `coordax.Field` | the GLORYS crossing, a named member axis |
| **Analysts and data engineers** | which value sits at which coordinate, on disk and lazily? | `xr.DataArray`, `Dataset`, `DataTree` | the GLORYS store, the window written to Zarr |
:::

(fig-bg-carrier-arrays-serve)=
::::{div}
:class: gs-figure

<div class="gs-car-serve" aria-label="For each carrier, the users who hold it and the packages that take it, stacked top to bottom">
<div class="gs-car-panel"><div class="gs-car-users">users · EO and remote-sensing researchers</div><div class="gs-arrow"></div><div class="gs-car-tb gs-car-in gs-car-em gs-car-mid"><span class="gs-name">GeoArray · GeoSwath · GeoPoints</span>geotoolz-array</div><div class="gs-arrow"></div><div class="gs-car-pk">packages · geoops, geopatcher, geocatalog, geoproducts, geocloud</div><div class="gs-car-hope">hoped for · rtmx and plumax (methane), xrtoolz-products</div></div>
<div class="gs-car-panel"><div class="gs-car-users">users · model and numerics developers</div><div class="gs-arrow"></div><div class="gs-car-tb gs-car-in gs-car-em gs-car-mid"><span class="gs-name">CField</span>gridax</div><div class="gs-arrow"></div><div class="gs-car-pk">packages · gridax operators and GridOps, sesmax-core terms and states</div><div class="gs-car-hope">hoped for · sesmax-ocean, sesmax-couple, spectraldiffx fields</div></div>
<div class="gs-car-panel"><div class="gs-car-users">users · ML and DA researchers; everyone, once the grid is gone</div><div class="gs-arrow"></div><div class="gs-car-tb gs-car-in gs-car-em gs-car-mid"><span class="gs-name">DimArray</span>pipekit-array</div><div class="gs-arrow"></div><div class="gs-car-pk">packages · pipekit's dim functions and operators, every adapter above</div><div class="gs-car-hope">hoped for · filterax and vardax diagnostics, ML feature pipelines</div></div>
<div class="gs-car-panel gs-car-panel-cand"><div class="gs-car-users">users · anyone who wants a DataArray's coordinates inside jit</div><div class="gs-arrow"></div><div class="gs-car-tb gs-car-cand gs-car-em gs-car-mid"><span class="gs-name">coordax.Field · candidate</span>coordax, not pinned</div><div class="gs-arrow"></div><div class="gs-car-pk">packages · none in the stack yet</div><div class="gs-car-hope">hoped for · filterax's CoordaxAdapter (its design D13), the GLORYS crossing</div></div>
<div class="gs-car-panel"><div class="gs-car-users">users · analysts and data engineers</div><div class="gs-arrow"></div><div class="gs-car-tb gs-car-ex gs-car-em gs-car-mid"><span class="gs-name">xr.DataArray</span>xarray, from outside the stack</div><div class="gs-arrow"></div><div class="gs-car-pk">packages · xrops, sesmax-core io, geoarray to_xarray, geocatalog load</div><div class="gs-car-hope">hoped for · xgcm on model output, Icechunk stores of each window</div></div>
</div>

:::{div}
:class: gs-figcap
Teal: pytrees that enter `jit`. Blue: outside the trace. Dashed: a candidate, not pinned. "Hoped for" names packages that should take the carrier as it is, with no wrapper of their own.
:::
::::

Two rules follow from serving several groups at once. A package takes the carrier its users already hold, and never asks them to learn another one to call it. And every carrier stays optional: a plain array works everywhere, so nobody pays for metadata they do not read.

(bg-carrier-arrays-glance)=
## At a glance

Every carrier starts from the same plain array and adds the least metadata its one question needs. The three stack carriers are pytrees and live inside the trace; the `DataArray` meets them at the `jit` boundary.

(fig-bg-carrier-arrays-glance)=
::::::{div}
:class: gs-figure

:::::{div}
:class: gs-flow gs-car-glance

:::{div}
:class: gs-car-tb gs-car-narrow
{span .gs-name}`plain array $\vect{x}$`shape only: (240, 122, 162)
:::

:::{div}
:class: gs-arrow
<span class="gs-arrow-label">+ dim names, labels</span>
:::

:::{div}
:class: gs-car-tb gs-car-in gs-car-em gs-car-narrow
<span class="gs-name">DimArray</span>which axis is which<span class="gs-car-line gs-mono">("time", "y", "x")</span>
:::

:::{div}
:class: gs-split gs-car-fork
<span class="gs-split-l"></span><span class="gs-split-r"></span><span class="gs-car-fork-lab gs-car-fork-l">+ transform, CRS, fill</span><span class="gs-car-fork-lab gs-car-fork-r">+ stagger per axis</span>
:::

::::{div}
:class: gs-car-pair

:::{div}
:class: gs-car-tb gs-car-in
<span class="gs-name">GeoArray</span>where on Earth each pixel is<span class="gs-car-line gs-car-sm">+ GeoSwath (lat, lon per pixel)</span><span class="gs-car-line gs-car-sm">+ GeoPoints (moving or stations)</span>
:::

:::{div}
:class: gs-car-tb gs-car-in
<span class="gs-name">CField</span>where in the cell each value sits<span class="gs-car-line gs-car-sm">T, U, V, X positions</span><span class="gs-car-line gs-car-sm">grid passed to the operator</span>
:::
::::

:::{div}
:class: gs-car-note
GeoArray ↔ A-grid CField: the only geo ↔ grid bridge
:::

:::{div}
:class: gs-car-straddle
<span class="gs-switch-above">pytrees above · jit, grad, vmap</span><span class="gs-car-tb gs-car-cand gs-car-wide"><span class="gs-name">coordax.Field · candidate</span>which value at which coordinate, inside the trace<span class="gs-car-line gs-car-sm">named axes, static coordinates, cmap</span></span><span class="gs-switch-below">jit boundary: to_xarray ↓ · from_xarray ↑</span>
:::

:::{div}
:class: gs-car-tb gs-car-ex gs-car-wide
<span class="gs-name">xr.DataArray</span>which value at which coordinate<span class="gs-car-line gs-car-sm">coords, align by value, lazy dask chunks</span><span class="gs-car-line gs-car-sm">files: netCDF, Zarr</span>
:::

:::{div}
:class: gs-car-tb gs-car-reg
pipekit adapter registry: all four reach the shared dim functions
:::
:::::

:::{div}
:class: gs-figcap
Teal: pytrees, inside the trace. Blue: outside it. Dashed: coordax's `Field`, a candidate that is not pinned; it sits on the `jit` boundary because it keeps a `DataArray`'s index coordinates on both sides of it, and it is not in the adapter registry. The registry under the other four is why one `reduce` or `isel` works on each.
:::
::::::

(bg-carrier-arrays-example)=
## The running example

::::{admonition} Running example: **One 10-day DA window over the North Atlantic**
:class: seealso
We fit a linear shallow-water model to altimetry and tide gauges in a box 25–55°N, 70–30°W, from 2026-01-01 to 2026-01-11. Six inputs arrive in five geometries, and only the state is on the model grid.

:::{table} The window's inputs, their geometry, size and carrier.
:label: tbl-carrier-arrays-window
| Input | Symbol | Geometry | Size | Carrier | As a coordax `Field` (candidate) |
|---|---|---|---:|---|---|
| model state $\eta$, $u$, $v$ | $\vect{x}$ | spherical C-grid, 1/4° | 120 × 160 (+2 ghost) | `CField` ×3 | would lose the stagger; stays `CField` |
| GLORYS12 background | $\gvect{\mu}_x$ | lat–lon A-grid, 1/12° | 360 × 480 | `DataArray` → `GeoArray` | latitude, longitude ticks |
| GEBCO depth | $H$ | lat–lon grid, 15″ | 7 200 × 9 600 | `GeoArray` | 16 800 ticks in place of a 6-number transform |
| nadir altimetry | $\vect{y}_\text{n}$ | moving points: lon, lat, time each | $N_\text{n}$ | `GeoPoints` (obs,) | no: positions are per-sample data |
| tide gauges (Halifax, Bermuda, …) | $\vect{y}_\text{g}$ | stations: fixed sites, hourly | 240 × $N_\text{g}$ | `GeoPoints` (time, obs) | time and station-name ticks |
| SWOT KaRIn swath | $\vect{y}_\text{s}$ | swath: lat, lon per pixel | lines × pixels | `GeoSwath` | only as a custom coordinate, one compile per granule |
| innovation statistics | $\vect{r}$ | none left | per hour | `DimArray` | time ticks |
:::

Time step $\Delta t = 45$ s, 19 200 steps, one frame saved per hour: 240 frames. The model's T cells follow the transform (0.25, 0, −70, 0, −0.25, 55): ¼° pixels, rows running south from 55°N.
::::

(bg-carrier-arrays-notation)=
## Notation

Indices: $j$ is the row (y), $i$ the column (x), $t$ the frame, $k$ the axis of an array.

:::{table} The symbols used on this page.
:label: tbl-carrier-arrays-notation
| Symbol | Meaning | Shape | Unit |
|---|---|---|---|
| $\vect{x}$ | the plain array a carrier holds | $\mathbb{R}^{N_1 \times \ldots \times N_K}$ | the field's |
| $\vect{d}$ | dim names, one per axis | $K$ strings | — |
| $\mathcal{C}$ | labels or coordinates per axis; in coordax, one `Coordinate` object per axis | per axis | per axis |
| $\Gamma$ | georeference: CRS, transform, fill, attrs | tuple | — |
| $\mat{A}$ | affine transform $(a, b, c, d, e, f)$ | (6,), float64 | ° or m per pixel |
| $\vect{s}$ | stagger: one position per grid axis | {y, x} → {center, right} | — |
| $\eta, u, v$ | sea-surface height, eastward and northward velocity | (y, x) | m, m s⁻¹ |
| $\mat{H}$ | observation operator: $\eta$ read at each observation | (y, x) → (obs,) | m → m |
:::

(bg-carrier-arrays-levels)=
## 1 · Three levels of data

The data axis of the stack has three values (from GeoStack's [kinds-and-roles page](../design/kinds_and_roles.md)). A carrier is the top one; the levels below it are what a kernel sees after it unwraps.

:::{admonition} Concept: array, named array, carrier
:class: tip
A plain array has a shape and nothing else:

$$ \vect{x} \in \mathbb{R}^{N_1 \times \ldots \times N_K} $$ (eq-carrier-arrays-array)

where $K$ is the number of axes and $N_k$ the size of axis $k$, both integers.

A named array adds a name and labels or coordinates per axis:

$$ \vect{x}_\text{named} = (\vect{x}, \vect{d}, \mathcal{C}) $$ (eq-carrier-arrays-named)

where $\vect{d}$ holds the $K$ dim names and $\mathcal{C}$ the labels or coordinates of each axis.

A carrier adds where the data sits on Earth or in a cell. For a geo carrier that is the georeference:

$$ \vect{x}_\text{geo} = (\vect{x}_\text{named}, \Gamma) $$ (eq-carrier-arrays-geo)

$$ \Gamma = (\op{crs}, \mat{A}, x_\text{fill}, \mathcal{M}) $$ (eq-carrier-arrays-georef)

where $\op{crs}$ is the coordinate reference system (static, for example EPSG:4326), $\mat{A}$ the affine transform (six float64 numbers, in ° or m per pixel), $x_\text{fill}$ the nodata value (static, in the field's unit) and $\mathcal{M}$ the other attrs (band names, units, …; static).

For a grid carrier it is the stagger $\vect{s}$, with the grid's metric left outside.

coordax draws the line between the last two levels differently. Its $\mathcal{C}$ are objects that may carry behaviour, so a georeference or a stagger would be a `Coordinate` subclass inside the named array, not a third level on top of it.
:::

(fig-bg-carrier-arrays-levels)=
:::::{div}
:class: gs-figure gs-scroll

::::{div}
:class: gs-car-three

:::{div}
:class: gs-car-lv
<span class="gs-car-sq"><span class="gs-car-sq-t">(122, 162)</span></span><span class="gs-name">array</span><span class="gs-car-sub">which axis is y?</span>
:::

:::{div}
:class: gs-car-lv
<span class="gs-car-sqw"><span class="gs-car-ax gs-car-ax-x">x →</span><span class="gs-car-ax gs-car-ax-y">y ↓</span></span>{span .gs-car-sq .gs-car-sq-in .gs-car-sq-named}`$\eta$`<span class="gs-name">named array</span><span class="gs-car-sub">where on Earth?</span>
:::

:::{div}
:class: gs-car-lv
<span class="gs-car-sqw gs-car-sqf"><span class="gs-car-cn gs-car-cn-nw">70°W, 55°N</span><span class="gs-car-cn gs-car-cn-se">30°W, 25°N</span></span>{span .gs-car-sq .gs-car-sq-in .gs-car-sq-geo}`$\eta$`<span class="gs-name">carrier</span><span class="gs-car-sub">answers both</span>
:::
::::

:::{div}
:class: gs-figcap
A kernel sees the left box; the carrier unwraps to it, and rewraps the result. In coordax the middle and right boxes are one class, a `Field`, and the right one differs only in the coordinate objects it holds.
:::
:::::

:::{warning}
**Watch out: names are not values.** A named array says which axis is y; it does not say what the values mean. Units, "velocity" versus "thickness" and the ghost ring's meaning belong to whoever interprets the data (a sesmax `State`, geophysix), never to the carrier.
:::

(bg-carrier-arrays-dimarray)=
## 2 · `DimArray`: which axis is which

`DimArray` is the plain carrier: data, a name per axis and static labels (band names, levels, members), and no geography. It is what a kernel's output becomes once the spatial dims are gone, and what any carrier becomes when its defining dims are consumed.

A coordax `Field` with `LabeledAxis` coordinates answers the same question at the same level, which is why it is not a replacement: `DimArray` stays the floor every stack carrier falls back to. The `Field` adds two things the floor does not need, `cx.cmap` over named axes and a round trip to xarray that keeps the index coordinates, and is not reached through pipekit's adapter registry.

(fig-bg-carrier-arrays-dimarray)=
::::{div}
:class: gs-figure

<div class="gs-car-dim" aria-label="A DimArray: a 3-D block with named axes and labels on the field axis">
<div class="gs-car-cube"><span class="gs-car-cube-f">field ↗</span><span class="gs-car-cube-y">y ↓</span><span class="gs-car-cube-s"><span></span><span></span><span></span></span><span class="gs-car-cube-t"><span class="gs-name">data</span><span class="gs-car-sub">(field, y, x)</span></span><span class="gs-car-cube-x">x →</span></div>
<div class="gs-car-spec"><span class="gs-name">dims (static)</span><span class="gs-mono gs-car-sm">("field", "y", "x")</span><span class="gs-name">labels (static)</span><span class="gs-car-chips"><span class="gs-car-chip gs-mono">eta</span><span class="gs-car-chip gs-mono">u</span><span class="gs-car-chip gs-mono">v</span></span><span class="gs-name">pytree leaf</span><span class="gs-car-sub">data only; a new label set recompiles</span><span class="gs-name">combine checks</span><span class="gs-car-sub">shared dims agree exactly</span></div>
</div>

:::{div}
:class: gs-figcap
A `DimArray`: a 3-D block with named axes and labels on the field axis.
:::
::::

| | |
|---|---|
| Package | pipekit-array; the reference adapter, `DimArrayAdapter` |
| Backends | NumPy, JAX, dask |
| Recompiles when | dims or labels change |
| In the window | the innovation statistics per hour, a basin-mean time series, any ensemble summary that has left the grid |
| Refuses | CRS, transform, stagger, fill values: those are another carrier's question |

:::{admonition} Running example
:class: seealso
The basin-mean $\eta$ over the 240 hourly frames is a `DimArray` of shape (240,): reducing over y and x left no cell and no pixel, so there is nothing to georeference or stagger. As a coordax `Field`, the same mean is `cx.cmap(jnp.mean)(eta.untag("y", "x"))`, and it keeps the 240 hourly times as a `LabeledAxis`.
:::

(bg-carrier-arrays-geoarray)=
## 3 · `GeoArray`: where on Earth each pixel is

`GeoArray` holds data whose last two dims are (y, x), plus the georeference $\Gamma$: a CRS, a six-number affine transform, a fill value and frozen attrs. The transform is the grid, so a `GeoArray` carries its own grid, cheaply.

(bg-carrier-arrays-affine)=
### 3.1 The affine transform is the grid

A pixel at column $i$, row $j$ has its centre at

$$ \lambda_{ji} = a (i + \frac{1}{2}) + b (j + \frac{1}{2}) + c $$ (eq-carrier-arrays-lon)

$$ \phi_{ji} = d (i + \frac{1}{2}) + e (j + \frac{1}{2}) + f $$ (eq-carrier-arrays-lat)

where $(a, b, c, d, e, f)$ is the transform in GDAL/affine order, $\lambda$ the longitude and $\phi$ the latitude, in degrees (or x and y in a projected CRS, in metres). For the model's T cells, $a = 0.25$, $e = -0.25$, $c = -70$, $f = 55$ and $b = d = 0$, so pixel (0, 0) is centred at 69.875°W, 54.875°N and rows run south.

This is where a coordax coordinate would differ most. A `GeoArray`'s transform is a pytree leaf of shape `(*batch, 6)`: a batch of granules with different transforms is one array, and a new transform never recompiles. A coordax coordinate is static, so a transform held in one would recompile for every new grid and could not be batched. In exchange the check would come for free: two `Field`s on different grid coordinates raise when added (measured with a two-axis `AffineGrid` coordinate on coordax 0.2.9).

(fig-bg-carrier-arrays-affine)=
::::::{div}
:class: gs-figure

:::::{div}
:class: gs-car-aff

::::{div}
:class: gs-car-aff-l

:::{div}
:class: gs-car-px
<span></span>{span .gs-car-q}`$i = 0$`<span class="gs-car-q">1</span><span class="gs-car-q">2</span>{span .gs-car-q}`$\ldots$`{span .gs-car-q .gs-car-rl}`$j = 0$`<span class="gs-car-pxc"><span class="gs-car-dot-k"></span><span class="gs-car-dot-s"></span></span><span class="gs-car-pxc"></span><span class="gs-car-pxc"></span><span class="gs-car-pxc"></span><span class="gs-car-q gs-car-rl">1</span><span class="gs-car-pxc"></span><span class="gs-car-pxc"></span><span class="gs-car-pxc"></span><span class="gs-car-pxc"></span>{span .gs-car-q .gs-car-rl}`$\vdots$`<span class="gs-car-pxc"></span><span class="gs-car-pxc"></span><span class="gs-car-pxc"></span><span class="gs-car-pxc"></span>
:::

:::{div}
:class: gs-car-aff-lab
{span .gs-car-sub}`corner $(c, f) = (-70^{\circ}, 55^{\circ})$`{span .gs-car-sub}`$a = 0.25^{\circ}$ east per column`{span .gs-car-sub}`$e = -0.25^{\circ}$ per row: rows run south`
:::
::::

<span class="gs-car-h"></span>

::::{div}
:class: gs-car-aff-r

:::{div}
:class: gs-car-tb
{span .gs-name}`transform $\mat{A}$, 6 numbers`<span class="gs-car-line gs-mono gs-car-ink">(0.25, 0, −70, 0, −0.25, 55)</span><span class="gs-car-line">float64, a pytree leaf: a new transform does not recompile</span>
:::

:::{div}
:class: gs-car-note
+ crs EPSG:4326, fill, attrs<span class="gs-car-line">(static: a change recompiles)</span>
:::
::::
:::::

:::{div}
:class: gs-figcap
Dark dot: the corner the transform names. Teal: the centre of pixel (0, 0), half a pixel in from it.
:::
::::::

(bg-carrier-arrays-geometries)=
### 3.2 Four geometries, three classes

What changes between geometries is how a value's position is found. On a regular grid it is a function of the index: six numbers. On a swath it is stored per pixel, and the index still says which pixels are neighbours. For points it is stored per sample, with no neighbours at all, and there are two ways to sample: platforms that move, each sample with its own time, and stations that stay put, sharing one time axis. geoarray keeps the last two in one class, `GeoPoints`, with two modes; the window uses all four.

(fig-bg-carrier-arrays-geometries)=
:::::{div}
:class: gs-figure

::::{div}
:class: gs-car-geoms

:::{div}
:class: gs-car-gp
<span class="gs-car-pic"><span class="gs-car-grid"></span></span><span class="gs-name">grid · GeoArray</span><span class="gs-car-line">(y, x); position = f(index)</span><span class="gs-car-line">6 numbers</span><span class="gs-car-line">GLORYS, GEBCO, $\eta$ frames</span>
:::

:::{div}
:class: gs-car-gp
<span class="gs-car-pic"><span class="gs-car-grid gs-car-swath"></span></span><span class="gs-name">swath · GeoSwath</span><span class="gs-car-line">(row, col); lat, lon per pixel</span><span class="gs-car-line">neighbours from the index</span><span class="gs-car-line">SWOT KaRIn swath</span>
:::

:::{div}
:class: gs-car-gp
<span class="gs-car-pic"><span class="gs-car-mv"><span class="gs-car-trk"></span><span class="gs-car-ob" style="left:13px;top:97px"></span><span class="gs-car-ob" style="left:27px;top:84px"></span><span class="gs-car-ob" style="left:41px;top:72px"></span><span class="gs-car-ob" style="left:55px;top:59px"></span><span class="gs-car-ob" style="left:69px;top:46px"></span><span class="gs-car-ob" style="left:83px;top:34px"></span><span class="gs-car-ob" style="left:97px;top:21px"></span></span></span>{span .gs-car-t1}`$t_1$`{span .gs-car-tn}`$t_n$`<span class="gs-name">moving points · GeoPoints</span><span class="gs-car-line">(obs,); xy and time per obs</span><span class="gs-car-line">no neighbours, no shared time</span><span class="gs-car-line">nadir tracks, Argo, drifters</span>
:::

:::{div}
:class: gs-car-gp
<span class="gs-car-pic"><span class="gs-car-st"><span class="gs-car-tri" style="left:30px;top:48px"></span><span class="gs-car-stl" style="left:37px;top:64px">Bermuda</span><span class="gs-car-tri" style="left:106px;top:6px"></span><span class="gs-car-stl" style="left:113px;top:22px">Halifax</span><span class="gs-car-base"></span><span class="gs-car-wig"></span></span></span><span class="gs-name">stations · GeoPoints</span><span class="gs-car-line">(time, obs); xy once per site</span><span class="gs-car-line">space fixed, time shared</span><span class="gs-car-line">tide gauges, weather stations</span>
:::
::::

:::{div}
:class: gs-figcap
Top: position from the grid. Bottom: position stored per sample. Blue: observations, as everywhere; triangles are fixed sites, each with a time series.
:::
:::::

These are CF's discrete sampling geometries: moving points are its `point` and `trajectory` types, stations its `timeSeries`. Its `profile` type (an Argo cast, a radiosonde) adds depth or height, which `GeoPoints` carries as `z` with a `vertical`; the SSH window has no vertical axis, so profiles stay out of it.

| | |
|---|---|
| Package | geotoolz-array, import `geoarray`; adapters `GeoArrayAdapter`, `GeoSwathAdapter`, `GeoPointsAdapter` |
| Pytree leaves | `data` and `transform` (float64, `(*batch, 6)`; x64 required) |
| Static | `crs`, `fill_value`, `attrs`, `dims`, `coords` |
| Dims | any, ending in (y, x); leading dims may index transform rows |
| combine checks | same grid (`GridMismatchError`) and same fill |
| Nodata | `fill_value` is nodata; a pixel is invalid when any band is non-finite or equals the fill |
| Refuses | a georeader `GeoTensor` (an ndarray subclass that `np.asarray` would silently strip); aligning two grids by value |

:::{warning}
**Watch out: rows run south.** A north-up `GeoArray` has $e < 0$, so row 0 is the northern edge, and a C-grid's $j$ must run north (a flux through a face is positive along its axis). `gridax.agrid_from` keeps the raster's order, with a signed spacing; `agrid.staggered()` then refuses the decreasing axis and says to flip the grid and its fields first. The silent case is a model grid built on its own (`SphericalCGrid2D.from_interior`) filled with unflipped rows: that puts Iceland's coast at the Azores without raising.
:::

(bg-carrier-arrays-points)=
### 3.3 Points: moving or static

One class, two modes, and the mode is fixed by where time lives. `GeoPoints` takes either a per-sample `time (obs,)` or a shared `time` dim, and raises if given both. Stations are not a fourth carrier: they differ from moving points only in which coordinates are indexed by `obs`, and a second class would repeat the adapter, `isel`, `interp_at` and the combine check.

The same split decides what coordax could carry. Stations fit static coordinates: their sites are fixed and their time axis is shared, and a `LabeledAxis` of station names and one of datetimes both round-trip through xarray exactly. Moving points do not: each sample's position and time are data, which is why `GeoPoints` keeps `xy` and `time` as leaves.

:::{table} The two modes of `GeoPoints`.
:label: tbl-carrier-arrays-points
| | Moving points | Stations |
|---|---|---|
| Data | `(obs,)`, or `(variable, obs)` | `(time, obs)` |
| Positions | `xy (obs, 2)`: one per sample | `xy (obs, 2)`: one per site, for every time |
| Time | leaf `time (obs,)` | a `time` dim with a `TimeAxis` |
| $\mat{H}\vect{x}$ | `interp_at(frames, pts, frame=hour)`: each sample reads its own frame | `interp_at(frames, gauges)`: `time` stays a leading dim |
| Mean over time | not defined: no time axis | still `GeoPoints`: one value per site |
| Mean over obs | `DimArray` | `DimArray (time,)` |
| combine checks | same xy, time, z, valid | same sites, same time axis |
| Gaps | none to fill: a missing sample is absent | a gauge down for a day: NaN or `valid=False` along time |
:::

The difference that matters most is the $\mat{H}\vect{x}$ plan. Write $w_{ol}$ for the bilinear weight of sample $o$ on its $l$-th neighbouring cell $V_{ol}$, and $t_o$ for the frame a moving sample reads. For stations the weights are a function of the site alone, so they are built once and reused for every frame:

$$ (\mat{H}\vect{x}_t)_o = \sum_{l=1}^{4} w_{ol} x_{t, V_{ol}} $$ (eq-carrier-arrays-h-stations)

where $\vect{x}_t$ is frame $t$ of $\eta$, shape (y, x) in m, the weights are dimensionless, and $l = 1, \ldots, 4$ runs over the four cells around the site. For moving points each sample has its own time, so the weights cover space and the two frames around it:

$$ (\mat{H}\vect{x})_o = \sum_{l=1}^{8} w_{ol} x_{t_{ol}, V_{ol}} $$ (eq-carrier-arrays-h-moving)

where $\vect{x}$ now holds every frame, shape (time, y, x) in m, $l = 1, \ldots, 8$ runs over four cells in each of two frames, and $t_{ol}$ is the frame of tap $l$.

(fig-bg-carrier-arrays-plans)=
::::::{div}
:class: gs-figure

:::::{div}
:class: gs-car-plans

:::{div}
:class: gs-car-ttl
stations: plan once, gather every frame
:::

::::{div}
:class: gs-car-row

:::{div}
:class: gs-car-tb gs-car-setup
<span class="gs-name">setup, once</span>(site, 4) weights
:::

<span class="gs-car-h"></span>

:::{div}
:class: gs-car-frames
<span class="gs-car-stk"><span></span><span></span><span></span></span><span class="gs-car-sub">240 frames</span>
:::

<span class="gs-car-h"></span>

:::{div}
:class: gs-car-tb gs-car-in gs-car-em
<span class="gs-name gs-mono">vmap(gather)</span>→ (time, obs)
:::
::::

:::{div}
:class: gs-car-note
the plan is a ③ model shared by $\mat{H}$ and its adjoint; one per gauge network
:::

<div class="gs-car-rule"></div>

:::{div}
:class: gs-car-ttl
moving points: a plan per sample, in space and time
:::

::::{div}
:class: gs-car-row gs-car-mvrow

:::{div}
:class: gs-car-fr-w
<span class="gs-car-fr"><span class="gs-car-fr-hl"></span><span class="gs-car-fr-ob"></span></span>{span .gs-car-sub}`frame $t$`
:::

:::{div}
:class: gs-car-fr-w
<span class="gs-car-fr"><span class="gs-car-fr-hl"></span><span class="gs-car-fr-ob gs-car-fr-ghost"></span></span>{span .gs-car-sub}`frame $t + 1$`
:::

:::{div}
:class: gs-car-taps
<span class="gs-car-ink">4 cells × 2 frames</span><span class="gs-car-sub">= 8 taps per sample</span><span class="gs-car-sub">rebuilt for every window's new set of tracks</span>
:::
::::
:::::

:::{div}
:class: gs-figcap
Both are linear gathers, so both have a scatter as their adjoint; what differs is how often the plan is built, and how many taps it has. Today `interp_at` reads one frame per sample (`frame=`), so the time half of the 8-tap plan is nearest-hour, not linear in time.
:::
::::::

:::{admonition} Running example
:class: seealso
The window gains tide gauges at Halifax (63.6°W, 44.7°N) and Bermuda (64.7°W, 32.4°N), hourly: a `GeoPoints` of shape (240, $N_\text{g}$) next to the nadir tracks' ($N_\text{n}$,). The gauge plan is $N_\text{g} \times 4$ weights, built once; the nadir plan is rebuilt for each window's tracks.
:::

:::{warning}
**Watch out: stations live at the coast.** A tide gauge sits in a harbour, so the model cell around it is often dry, and `interp_at` marks the sample invalid next to land: Halifax may drop out of the window silently. Snap each gauge to its nearest wet cell in setup and record the distance; a 1/4° cell is 16–28 km across here, so that distance belongs in $\gmat{\Sigma}_\varepsilon$ as representativeness error. Gauges also measure total sea level, tides and the atmosphere's pressure included; a linear shallow-water model has neither, so detide and correct first.
:::

(bg-carrier-arrays-cfield)=
## 4 · `CField`: where in the cell each value sits

On an Arakawa C-grid, $\eta$ sits at cell centres, $u$ on east faces and $v$ on north faces, all stored in arrays of the same shape. The index alone does not say which; the stagger does. `CField` adds one stagger per grid axis and nothing else.

(bg-carrier-arrays-stagger)=
### 4.1 Four positions, one index

gridax stores every field at the same index $(j, i)$ and records the position in the stagger: an axis left out is centred, and `right` means half a cell up that axis. The point's name is a shorthand, `CField(data, dims, loc="U")`:

:::{table} The four points of a C-grid cell and their stagger.
:label: tbl-carrier-arrays-stagger
| Point | Position of value $(j, i)$ | `stagger` as stored | In the window |
|---|---|---|---|
| T | $(j, i)$ | `()` | $\eta$, depth $H$ |
| U | $(j, i + \frac{1}{2})$ | `(("x", "right"),)` | $u$ |
| V | $(j + \frac{1}{2}, i)$ | `(("y", "right"),)` | $v$ |
| X | $(j + \frac{1}{2}, i + \frac{1}{2})$ | `(("x", "right"), ("y", "right"))` | relative vorticity |
:::

(fig-bg-carrier-arrays-cgrid)=
::::::{div}
:class: gs-figure

:::::{div}
:class: gs-scroll

::::{div}
:class: gs-car-cg

:::{div}
:class: gs-car-cell
<span class="gs-car-cellsq"></span><span class="gs-car-cl-tdot"></span><span class="gs-car-cl-k gs-car-cl-tk">T</span>{span .gs-car-cl-l .gs-car-cl-tl}`$\eta$, depth $H$`<span class="gs-car-cl-uar"></span><span class="gs-car-cl-k gs-car-cl-uk">U</span>{span .gs-car-cl-l .gs-car-cl-ul}`$u$, $(j, i + \frac{1}{2})$`<span class="gs-car-cl-var"></span><span class="gs-car-cl-k gs-car-cl-vk">V</span>{span .gs-car-cl-l .gs-car-cl-vl}`$v$, $(j + \frac{1}{2}, i)$`<span class="gs-car-cl-xsq"></span><span class="gs-car-cl-k gs-car-cl-xk">X</span>{span .gs-car-cl-l .gs-car-cl-xl}`vorticity, $(j + \frac{1}{2}, i + \frac{1}{2})$`{span .gs-car-cl-l .gs-car-cl-cap}`cell $(j, i)$: north is up, $j$ grows north`
:::

:::{div}
:class: gs-car-loc
<span class="gs-name">loc → stagger</span><span class="gs-mono gs-car-pre">T  ()</span><span class="gs-mono gs-car-pre">U  x: right</span><span class="gs-mono gs-car-pre">V  y: right</span><span class="gs-mono gs-car-pre">X  both right</span><span class="gs-car-sub">left out = centred</span>
:::
::::
:::::

:::{div}
:class: gs-figcap
All four live in arrays of total shape (122, 162): the interior plus one ghost ring. Only the stagger tells them apart.
:::
::::::

(bg-carrier-arrays-nogrid)=
### 4.2 Why a `CField` does not hold its grid

A `GeoArray` holds its grid because a transform is six numbers. A gridax spherical C-grid holds its metric as arrays: $\cos\phi$ at T and at V rows, each field-sized, plus the 1-D latitudes and longitudes and the scalars $\Delta\lambda$, $\Delta\phi$ and $R$ (the Earth's radius). Carrying them on every field would copy the grid into every term of every tendency, so the grid travels with the operator instead: an argument to a canonical function, or bound once in `GridOps`. The `CField` docstring says it outright: "It never holds the grid."

:::{admonition} Units check: what it costs to carry the grid
:class: note
| Expression | Reading |
|---|---|
| $\Delta y = R \Delta\phi$ | $\mathrm{km} \cdot \mathrm{rad} = \mathrm{km}$ → 6 371 × 0.004 363 = 27.80 km |
| $\Delta x = R \Delta\lambda \cos\phi$ | $\mathrm{km}$ → 15.94 km at 55°N, 25.19 km at 25°N |
| $(2 \times 122 \times 162 + 122 + 162) \times 8$ | values · B = B → 318 496 B of metric per field, in float64 |
| $6 \times 8$ | ✓ 48 B for a transform: a `GeoArray` can carry its grid; a `CField` cannot |
:::

(bg-carrier-arrays-combine-cfield)=
### 4.3 The stagger check catches a wrong term

A tendency adds terms. Every term of $\partial_t u$ must sit at U, and adding a T-point term to it is a physics bug that a plain array would accept. The canonical functions take `CField`s through `@located`, which checks each operand's point, calls the function on the arrays and puts the result on its declared point; `combine` does the same for element-wise maths. Both check at trace time:

```{code-block} python
:caption: The stagger check on one term of the u tendency: both operands sit at U, and adding a T-point field raises at trace time.
:label: code-carrier-arrays-stagger-check
# Shapes: (member, y, x) = (32, 122, 162); η at T, u at U, v at V
# Units:  η m; u, v m s⁻¹; f s⁻¹; g m s⁻²
# today (gridax)
ops = gridax.GridOps(grid, mask)
# today (gridax)
# v̄ = average of the four V points around each U point
# CField[V] → CField[U]
v_at_u = ops.interpolate(state.v, dst="U")
# today (gridax)
# δₓη at U = (η[j, i+1] − η[j, i]) / Δx
# CField[T] → CField[U]
deta_dx = ops.difference(state.eta, axis="x", dst="U")
# today (gridax)
# ∂ₜu = f v̄ − g δₓη: both operands at U, one check
# → CField[U], m s⁻²
du = gridax.combine(lambda vb, dx: f * vb - g * dx, v_at_u, deta_dx)
# today (gridax)
# U + T: raises at trace time, before any number is computed
gridax.combine(jnp.add, du, state.eta)
```

| | |
|---|---|
| Package | gridax: `gridax.CField`, `gridax.combine`, the element-wise `gridax.fields`; `CFieldAdapter`, registered by `import gridax`; shipped in gridax#522, #531, #532 and #545 (23 Nov 2026) |
| Constructor | `CField(data, dims, labels=None, stagger=(), *, loc=None)`; `loc` is a point name, `T`, `U`, `V`, `X` or `W` |
| Pytree leaf | `data` only; `dims`, `labels`, `stagger` static, so new values never recompile. Under a bare `jax.vmap` the mapped dim comes back named `"batch"` |
| Dims | unique names; the grid axes are called `x`, `y` and `z`; labels only on dims that are not staggered |
| Stagger | xgcm's vocabulary (`left`, `right`, `outer`, `inner`; an axis left out is centred), stored sorted with no centred axis: `()` at T, `(("x", "right"),)` at U. The operators compute on centred and right axes; `gridax.to_right` moves MITgcm-style left faces |
| combine checks | same point (`StaggerMismatchError`), dims, sizes and labels; a plain array joins only if it has size 1 along every staggered axis and at least one grid axis; a full array is asserted with `f.like(arr)`. `ndarray * CField` raises `TypeError` |
| Backends | any array-API array; NumPy and JAX tested; JAX is not imported by `import gridax` |

:::{note}
**`CField` and coordax.** A stagger is small and static, so it fits a coordax coordinate well, and the grid could ride along too: a grid coordinate holding the metric as static NumPy would be shared by reference, not copied into every term. The cost moves to the check, which compares coordinates at trace time (coordax recommends hashing their arrays with `cx.coords.ArrayKey`). Two things stop it today: coordax requires JAX, which gridax's base install does not import, and a bare `jax.vmap` maps only a `Field`'s unnamed axes, so ensembles go through `cx.cmap`, which keeps the name `member` where a `CField` gets `"batch"`.
:::

(bg-carrier-arrays-dataarray)=
## 5 · `xr.DataArray`: which value at which coordinate

The fourth carrier comes from outside the stack. A `DataArray` holds data with coordinate arrays, aligns two arrays by coordinate value, carries attrs and encoding, and can hold a lazy dask array chunked over a store far bigger than memory. It has arithmetic operators. It is not a pytree, so it never crosses `jit`.

(fig-bg-carrier-arrays-dataarray)=
::::::{div}
:class: gs-figure

:::::{div}
:class: gs-car-da

::::{div}
:class: gs-car-da-top

:::{div}
:class: gs-car-da-lazy
<span class="gs-car-ttl-l">lazy: chunked over a Zarr store</span><span class="gs-car-chunk gs-car-chunk-read"></span><span class="gs-car-chunk"></span><span class="gs-car-chunk"></span><span class="gs-car-chunk"></span>{span .gs-car-q .gs-car-c0}`$t = 0$`<span class="gs-car-q gs-car-cday">one chunk per day</span><span class="gs-car-q gs-car-sm gs-car-c0r">read</span>
:::

:::{div}
:class: gs-car-da-coords
<span class="gs-car-ttl-l">coordinates carry values</span><span class="gs-mono gs-car-sm gs-car-pre">latitude  [54.96 … 25.04]</span><span class="gs-mono gs-car-sm gs-car-pre">longitude [−69.96 … −30.04]</span><span class="gs-mono gs-car-sm gs-car-pre">time      [2026-01-01 …]</span><span class="gs-car-sub">attrs: units, standard_name</span><span class="gs-car-sub">encoding: _FillValue on disk only</span>
:::
::::

<div class="gs-car-ttl-l">alignment by value, and the adapter's exact join</div>

<div class="gs-car-da-join"><span class="gs-car-tb gs-car-in">lon 0.0000000</span><span class="gs-car-tb gs-car-in">lon 0.0000001</span><span class="gs-car-da-res"><span class="gs-car-ink">xarray <span class="gs-mono">a + b</span>:</span><span class="gs-car-sub">inner join, empty or NaN</span><span class="gs-car-ink gs-mono">combine(f, a, b):</span><span class="gs-car-ink gs-car-b">raises (join="exact")</span></span></div>
:::::

:::{div}
:class: gs-figcap
A lazy `DataArray`: chunks on disk, coordinates, and an exact join that raises on a 1e-7 offset.
:::
::::::

| | |
|---|---|
| Package | xarray; reaches the dim functions through `pipekit-array[xarray]` (`XarrayAdapter`, registered lazily, `DataArray` only) |
| Backends | NumPy and dask (lazy; a `KernelOp` runs as one `apply_ufunc`, one task per chunk); other duck arrays eagerly |
| combine checks | shared coordinates exactly equal: `xr.align(join="exact")`, so 1e-7 apart raises instead of inner-joining |
| Nodata | NaN in memory; `_FillValue` only as on-disk encoding |
| Positions | as xgcm axis attrs; xgcm, not gridax, computes on them |
| Many of them | several on one grid form a `Dataset`; several grids a `DataTree` ([carrier trees](#bg-carrier-trees)) |

:::{note}
**Why the stack carriers have no arithmetic.** The `DataArray`'s two defining features are operators and alignment by value. Together they turn a coordinate off by 1e-7 into a silently empty result. The three stack carriers have neither, so every element-wise operation goes through `combine` and its check; the adapter switches alignment off for `DataArray` too.
:::

(bg-carrier-arrays-coordax)=
### 5.1 A candidate inside the trace: coordax's `Field`

The `DataArray`'s question stops at the `jit` boundary. coordax (in the `neuralgcm` GitHub organisation) asks it inside the trace: its `Field` holds data, a name per axis and one `Coordinate` object per named axis, and it is a pytree, so `jit` and `grad` take it as it is. A coordinate is static: hashable, holding NumPy values and no JAX arrays, so the checks on it run at trace time, as the stack carriers' do. Subclasses of `Coordinate` may carry methods as well as tick values.

It does not replace `DimArray`, which stays the stack's plain carrier. It is a candidate for the one place the stack has no carrier of its own: a `DataArray`'s coordinates carried into the trace and back.

:::{table} `coordax.Field` beside the two carriers it sits between.
:label: tbl-carrier-arrays-coordax
| | `DimArray` | `coordax.Field` | `xr.DataArray` |
|---|---|---|---|
| Question | which axis is which | which value at which coordinate, inside the trace | which value at which coordinate, on disk |
| Enters `jit` | ✓ | ✓ | no |
| Per axis | a name and static labels | a `Coordinate` object: static, may carry methods | coordinate arrays, attrs, encoding |
| Maps over names | pipekit's dim functions | `cx.cmap`, a `vmap` over the named axes | `apply_ufunc` |
| Arithmetic | none; `combine` | operators; coordinates must match exactly | operators; aligns by value |
| xarray | through the adapter | `to_xarray`, `cx.from_xarray`; index coordinates kept, attrs and the name dropped | is xarray |
| Status | pipekit-array | coordax 0.2.9, "an experiment"; not pinned | outside the stack |
:::

Three things it would add to the window:

- **A crossing that keeps the coordinates.** `cx.from_xarray` turns each coordinate into a `LabeledAxis`, and `to_xarray` gives it back, so the GLORYS latitudes and longitudes survive a trip through a jitted function. The docs call the round trip lossless; on coordax 0.2.9 it keeps the index coordinates but drops the attrs, the variable's name and non-index coordinates such as `spatial_ref`, which holds the CRS.
- **Mapping by name.** `cx.cmap(fn)` applies `fn` to the unnamed (positional) axes and maps it over every named axis. To reduce over an axis, untag it first, so it becomes positional.
- **Coordinates with behaviour.** A `Coordinate` subclass can hold more than ticks. That is the open question below.

(fig-bg-carrier-arrays-coordax)=
::::::{div}
:class: gs-figure

:::::{div}
:class: gs-flow gs-car-glance

:::{div}
:class: gs-car-tb gs-car-ex gs-car-wide
<span class="gs-name">xr.DataArray</span>glorys.zos<span class="gs-car-line gs-mono gs-car-sm">(latitude, longitude) 360 × 480</span><span class="gs-car-line gs-car-sm">coordinate arrays, NaN on land</span>
:::

:::{div}
:class: gs-switch gs-car-jit
<span class="gs-switch-above">outside the trace</span><span class="gs-switch-line"></span><span class="gs-switch-below">cx.from_xarray ↓ · each coordinate becomes a static axis object</span>
:::

:::{div}
:class: gs-car-tb gs-car-cand gs-car-wide
<span class="gs-name">coordax.Field</span>data is the traced leaf<span class="gs-car-line gs-mono gs-car-sm">dims ("latitude", "longitude")</span><span class="gs-car-line gs-car-sm">axes: two LabeledAxis, static</span>
:::

:::{div}
:class: gs-arrow
<span class="gs-arrow-label">untag("longitude"): now positional</span>
:::

:::{div}
:class: gs-car-tb gs-car-cand gs-car-wide
<span class="gs-name">cx.cmap(jnp.nanmean), under jit</span>reduces the positional axis<span class="gs-car-line gs-car-sm">maps over latitude by name</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-car-tb gs-car-cand gs-car-wide
<span class="gs-name">coordax.Field</span>the zonal mean<span class="gs-car-line gs-mono gs-car-sm">dims ("latitude",), 360</span>
:::

:::{div}
:class: gs-switch gs-car-jit
<span class="gs-switch-above">inside the trace</span><span class="gs-switch-line"></span><span class="gs-switch-below">to_xarray ↓ · the latitudes come back unchanged</span>
:::

:::{div}
:class: gs-car-tb gs-car-ex gs-car-wide
<span class="gs-name">xr.DataArray</span>η̄ by latitude<span class="gs-car-line gs-mono gs-car-sm">(latitude,) 360, m</span>
:::
:::::

:::{div}
:class: gs-figcap
The crossing in [](#code-carrier-arrays-coordax), box by box. Dashed teal: coordax, a candidate. The coordinates cross the `jit` boundary twice and are never traced; only the data is.
:::
::::::

```{code-block} python
:caption: GLORYS sea-surface height as a Field, its zonal mean under jit, and back to xarray.
:label: code-carrier-arrays-coordax
# Shapes: (latitude, longitude) = (360, 480), GLORYS at 1/12°; NaN on land
# Units:  η m

# not pinned (coordax)
# latitude and longitude become LabeledAxis coordinates, static in the trace
eta = cx.from_xarray(glorys.zos)                     # DataArray → Field (latitude, longitude)  m

# not pinned (coordax)
# η̄(φ) = mean of η over the ocean cells at latitude φ: untag longitude so cmap
# reduces it, and map over latitude by name
eta_zonal = jax.jit(lambda f: cx.cmap(jnp.nanmean)(f.untag("longitude")))(eta)   # → Field (latitude,)  m

# not pinned (coordax)
eta_zonal.to_xarray()                                # Field → DataArray (latitude,)  m
```

**Open: coordinates under the stack carriers.** A `GeoArray`'s affine transform and CRS, or a `CField`'s stagger, could each be a `Coordinate` subclass, so the three carriers would share coordax's `Field` underneath and keep their own checks on top. The limit is that coordinates are static. Anything traced cannot be one: the positions of [moving points](#bg-carrier-arrays-points) stay data, as they do in `GeoPoints` today.

:::{warning}
**Watch out: a plain array adds as a new axis.** A `Field` has operators, and coordinates must match exactly: two longitudes 1e-7 apart raise, as `combine` does. A plain array, though, is not aligned with the named axes; it joins as a new positional axis. A `Field` of 5 longitudes plus `jnp.ones(5)` gives a 5 × 5 result, with no error (coordax 0.2.9). Wrap the array with `cx.field` and name its axes first.
:::

(bg-carrier-arrays-contract)=
## 6 · The shared contract

The three stack carriers differ only in their metadata and in the one check their `combine` runs. Everything else is one contract, so a dim function written once works on all of them. The candidate column shows where coordax's `Field` would keep the contract and where it would break it.

:::{table} The contract, rule by rule, for each carrier.
:label: tbl-carrier-arrays-contract
| Rule | `DimArray` | `GeoArray` | `CField` | `DataArray` | `coordax.Field` (candidate) |
|---|---|---|---|---|---|
| holds the array, never subclasses it | ✓ | ✓ | ✓ | ✓ | ✓ |
| the array is the traced leaf | ✓ | ✓ (+ transform) | ✓ | not a pytree | ✓; coordinates static |
| named dims | ✓ | ✓, ending (y, x) | ✓, the grid's names | ✓ | ✓, plus unnamed positional axes |
| reached through the adapter registry | ✓ | ✓ | ✓ | ✓, lazily | no adapter yet |
| no arithmetic operators | ✓ | ✓ | ✓ | has them, on purpose | has them |
| no alignment by value | ✓ | ✓ | ✓ | aligns; off in `combine` | ✓: coordinates must match exactly |
| `combine` checks | same dims | same grid, same fill | same stagger | exact coordinates | its operators: equal coordinates; a plain array joins as a new axis |
:::

(bg-carrier-arrays-combine)=
### 6.1 `combine`: check, unwrap, compute, rewrap

Element-wise maths on carriers has one form. With carriers $c_1, \ldots, c_m$ holding arrays $\vect{x}_1, \ldots, \vect{x}_m$ and an element-wise function $f$:

$$ \op{combine}(f, c_1, \ldots, c_m) = \iota(f(\vect{x}_1, \ldots, \vect{x}_m), c_1) $$ (eq-carrier-arrays-combine)

defined only when the carriers pass their check, where $\iota$ rewraps the result with $c_1$'s metadata. The check runs on static metadata, so under `jit` it costs nothing at run time: it either passes at trace time or the trace fails.

coordax builds this form into the carrier. Its operators run the check, equal coordinates on every shared axis, and `cx.cmap(f)` is the general form: it matches named axes by name, broadcasts the rest, maps $f$ over them with `vmap` and rewraps the result. The difference is the plain array: `combine` checks it against the carrier, while a `Field` takes it as a new positional axis ([5.1](#bg-carrier-arrays-coordax)).

(fig-bg-carrier-arrays-combine)=
::::::{div}
:class: gs-figure

:::::{div}
:class: gs-flow gs-car-comb

::::{div}
:class: gs-pair

:::{div}
:class: gs-car-tb gs-car-in
$c_1$: CField[U]
:::

:::{div}
:class: gs-car-tb gs-car-in
$c_2$: CField[U]
:::
::::

:::{div}
:class: gs-join
<span class="gs-car-head"></span>
:::

::::{div}
:class: gs-car-chk

<span></span>

:::{div}
:class: gs-car-tb gs-car-inkb
<span class="gs-name">1 · check (trace time)</span>dims · grid and fill · stagger · coords
:::

<span class="gs-car-fail"><span class="gs-car-b">fails:</span><span class="gs-car-b">raise</span></span>
::::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-car-tb gs-car-ink
2 · unwrap: $\vect{x}_1 = c_1$<span class="gs-mono">.data</span>, $\vect{x}_2 = c_2$<span class="gs-mono">.data</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-car-tb gs-car-in gs-car-em gs-car-ink
3 · $\vect{x}_\text{out} = f(\vect{x}_1, \vect{x}_2)$ (<span class="gs-mono">jit</span>)
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-car-tb gs-car-in gs-car-ink
4 · rewrap: CField[U] with $c_1$'s stagger
:::
:::::

:::{div}
:class: gs-figcap
`combine`: carriers in, a check, unwrap to arrays, $f$, rewrap.
:::
::::::

(bg-carrier-arrays-demotion)=
### 6.2 Consuming a defining dim demotes the carrier

A carrier's metadata describes its defining dims. When a reduction consumes them, the metadata has nothing left to describe, and the result drops to a `DimArray`. Each adapter's `rewrap` makes the choice, so pipekit's `reduce` follows it. A `CField` also drops when its values stop sitting on its point (gridax#567): pipekit's `diff` along a grid axis, and `coarsen` along a staggered one.

coordax has no demotion, because it has one class. Reducing an axis drops that axis's coordinate, and a coordinate that spans two axes keeps a record of where it came from: with a custom (y, x) grid coordinate, a mean over x leaves y as a `SelectedAxis` of that grid, where a stack carrier would fall to a `DimArray` with plain labels (measured on coordax 0.2.9).

(fig-bg-carrier-arrays-demotion)=
:::::{div}
:class: gs-figure

::::{div}
:class: gs-car-red

:::{div}
:class: gs-car-tb gs-car-in
<span class="gs-name">GeoArray</span>$\eta$ frames (time, y, x)
:::

<span class="gs-car-ha"><span>mean over (y, x)</span></span>

:::{div}
:class: gs-car-tb
<span class="gs-name">DimArray</span>(time,): no pixels left
:::

:::{div}
:class: gs-car-tb gs-car-in
<span class="gs-name">CField[V]</span>{y: right, x: center}
:::

<span class="gs-car-ha"><span>mean over x</span></span>

:::{div}
:class: gs-car-tb gs-car-in
<span class="gs-name">CField</span>{y: right}: still in a cell
:::

:::{div}
:class: gs-car-tb gs-car-in
<span class="gs-name">CField[T]</span>(time, y, x)
:::

<span class="gs-car-ha"><span>mean over time</span></span>

:::{div}
:class: gs-car-tb gs-car-in
<span class="gs-name">CField[T]</span>time is not a grid axis
:::

:::{div}
:class: gs-car-tb gs-car-in
<span class="gs-name">CField[T]</span>(time, y, x)
:::

<span class="gs-car-ha"><span>mean over (y, x), wet only</span></span>

:::{div}
:class: gs-car-tb
<span class="gs-name">DimArray</span>(time,): no cell left
:::

:::{div}
:class: gs-car-tb gs-car-in
<span class="gs-name">GeoPoints</span>gauges (time, obs)
:::

<span class="gs-car-ha"><span>mean over time</span></span>

:::{div}
:class: gs-car-tb gs-car-in
<span class="gs-name">GeoPoints</span>(obs,): a value per site
:::

:::{div}
:class: gs-car-tb gs-car-in
<span class="gs-name">GeoPoints</span>gauges (time, obs)
:::

<span class="gs-car-ha"><span>mean over obs</span></span>

:::{div}
:class: gs-car-tb
<span class="gs-name">DimArray</span>(time,): no site left
:::
::::

:::{div}
:class: gs-figcap
Teal: still a carrier with geography or a stagger. Grey: demoted to `DimArray`.
:::
:::::

(bg-carrier-arrays-boundaries)=
## 7 · Boundaries: each question has one owner

Each carrier refuses the questions the others own. A request that crosses a boundary converts the carrier rather than growing the one in hand.

:::{table} Each question, the carrier or package that owns it, and what the others do.
:label: tbl-carrier-arrays-boundaries
| Question | Owner | The others |
|---|---|---|
| dim names, selection by position, reductions, windows | pipekit-array's dim functions | reached through the adapter; never reimplemented |
| labels by value: `groupby`, `resample`, `interp` | `xr.DataArray` | cross with `to_xarray()`, come back with a `from_xarray` |
| files, CF encoding, data bigger than memory | `xr.DataArray` (and `Dataset`, `DataTree`) | stack carriers hold in-memory slices |
| `jit`, `grad`, `vmap` | the three pytrees; coordax's `Field` too (candidate) | a `DataArray` passes `.data` or converts |
| a `DataArray`'s coordinates inside `jit`, mapping by name | coordax's `Field` (candidate, not pinned) | the stack carriers hold static labels; `DataArray` stops at the boundary |
| CRS, transform, coordinates → pixels | geoarray holds; geoops computes (`geom`, `interp_at`) | `DimArray` and `CField` hold no CRS |
| nodata | geoarray's `fill_value` | `CField` uses gridax masks (wet = True = keep); `DataArray` uses NaN |
| stagger and C-grid stencils | gridax | `GeoArray` pixels are all cell-centred |
| grid metric: $\Delta x$, $\cos\phi$, areas | gridax grids, passed to operators | never stored on a field |
| physical meaning, units | the model (sesmax `State`), geophysix | no carrier; a `units` attr is documentation |
:::

Two rules keep the lines stable. A carrier's metadata is only what its own `combine` check needs. And consuming a carrier's defining dims demotes it to `DimArray` ([6.2](#bg-carrier-arrays-demotion)).

(bg-carrier-arrays-conversions)=
## 8 · Conversions: drop, assert, or lose

Every conversion does one of three things. It **drops** metadata, which is always safe. It **asserts** metadata, which the caller vouches for. Or it **interpolates** values to another position, which loses information and warns. A C-grid field reaches geography only through T points, so the lossy `collocate` sits on every path from U, V or X to a `GeoArray`.

(fig-bg-carrier-arrays-conversions)=
::::::{div}
:class: gs-figure

:::::{div}
:class: gs-scroll

:::{div}
:class: gs-car-cv
<span class="gs-car-tb gs-car-ex gs-car-cv-da"><span class="gs-name">xr.DataArray</span>GLORYS zos, lazy</span><span class="gs-split gs-car-cv-split"><span class="gs-split-l"></span><span class="gs-split-r"></span><span class="gs-car-cv-sl gs-mono">GeoArray.from_xarray</span><span class="gs-car-cv-sr gs-mono">from_xarray</span></span><span class="gs-car-tb gs-car-in gs-car-cv-c1 gs-car-cv-r3"><span class="gs-name">GeoArray</span>1/12°, 360 × 480</span><span class="gs-car-tb gs-car-cv-c3 gs-car-cv-r3"><span class="gs-name">DimArray</span>labels only</span><span class="gs-car-va gs-car-lossy gs-car-cv-c1 gs-car-cv-r4"><span class="gs-car-va-l"><span class="gs-mono gs-car-ink">ResampleLike(average)</span><span>regrid, lossy</span></span></span><span class="gs-car-va gs-car-up gs-car-dash gs-car-cv-up"><span class="gs-car-va-l"><span>to_dimarray:</span><span>drop stagger</span></span></span><span class="gs-car-tb gs-car-in gs-car-cv-c1 gs-car-cv-r5"><span class="gs-name">GeoArray</span>model T cells, 120 × 160</span><span class="gs-car-va gs-car-cv-c1 gs-car-cv-r6"><span class="gs-car-va-l"><span class="gs-mono gs-car-ink">agrid_from + CField</span><span>assert, flip rows</span></span></span>
:::

:::{div}
:class: gs-car-cv gs-car-cv-mid
{span .gs-car-tb .gs-car-in .gs-car-cv-c1}`<span class="gs-name">A-grid CField[T]</span>no CRS; spacing from $\mat{A}$`<span class="gs-car-cv-hh"><span class="gs-car-cv-hl">stagger</span><span class="gs-car-cv-hr"></span><span class="gs-car-cv-hr gs-car-cv-hrl"></span><span class="gs-car-cv-hl">collocate</span></span><span class="gs-car-tb gs-car-in gs-car-em gs-car-cv-c3"><span class="gs-name">C-grid CField</span>T, U, V, X; the model</span>
:::

::::{div}
:class: gs-car-cv gs-car-cv-bot
<span class="gs-car-va gs-car-cv-c1 gs-car-cv-r1"><span class="gs-car-va-l"><span class="gs-mono gs-car-ink">from_cfield (open)</span><span>or with_data on the source</span></span></span><span class="gs-car-va gs-car-cv-c3 gs-car-cv-r1"><span class="gs-car-va-l"><span class="gs-mono gs-car-ink">to_geoswath</span><span>T only (today)</span></span></span><span class="gs-car-tb gs-car-in gs-car-cv-c3 gs-car-cv-r2"><span class="gs-name">GeoSwath</span>lat, lon per cell</span><span class="gs-car-cv-join"><span class="gs-car-cv-stem"></span><span class="gs-car-head"></span></span>{span .gs-car-cv-jl}`<span class="gs-mono">interp_at</span> = $\mat{H}\vect{x}$`{span .gs-car-tb .gs-car-in .gs-car-cv-gp}`<span class="gs-name">GeoPoints</span>$\mat{H}\vect{x}$ at nadir and SWOT`

:::{div}
:class: gs-car-tb gs-car-in gs-car-cv-c1 gs-car-cv-r2
{span .gs-name}`GeoArray $\eta$ frames`(time, y, x)
:::
::::
:::::

::::{div}
:class: gs-car-cv-cand

:::{div}
:class: gs-car-ttl-l
The candidate's route, through xarray
:::

:::{div}
:class: gs-car-row
<span class="gs-car-tb gs-car-ex"><span class="gs-name">xr.DataArray</span>GLORYS zos</span><span class="gs-car-h"></span><span class="gs-car-tb gs-car-cand"><span class="gs-name">coordax.Field</span><span class="gs-mono">cx.from_xarray</span>, back with <span class="gs-mono">to_xarray</span>; drops attrs, the name, <span class="gs-mono">spatial_ref</span></span><span class="gs-car-h"></span><span class="gs-car-tb gs-car-in"><span class="gs-name">GeoArray</span><span class="gs-mono">to_xarray</span>, then <span class="gs-mono">GeoArray.from_xarray</span>; CRS attached again</span>
:::
::::

:::{div}
:class: gs-figcap
Solid grey: drop or assert, exact. Dotted: interpolate, lossy (≈). Faint dotted: `interp_at` does not read a `GeoSwath` today. Below, dashed: coordax's `Field`, a candidate that is not pinned; it reaches the other carriers only through xarray, and the index coordinates are the only metadata that cross.
:::
::::::

:::{table} Every conversion between the carriers, what it does to the metadata, and whether it ships.
:label: tbl-carrier-arrays-conversions
| From → to | Call | Kind | Status |
|---|---|---|---|
| `GeoArray` → `DimArray` | `geoarray.to_dimarray(g)`; automatic when y, x are consumed | drop | today |
| `CField` → `DimArray` | `gridax.to_dimarray(f)`; automatic when no grid axis is left | drop | today |
| `DimArray` → `CField` | `CField(d.data, d.dims, loc="U")` | assert | today |
| `GeoArray` → A-grid `CField` | `gridax.agrid_from(g.grid)`, then `CField(g.data, g.dims)` | assert; CRS stays on the `GeoArray` | today |
| A-grid `CField` → `GeoArray` | `g.with_data(f.data)` on the source | exact on the same grid | today |
| C-grid U, V, X → A-grid T | `gridax.collocate(f, cgrid, src=…)` | lossy: the $2\Delta x$ mode, warns | today |
| A-grid T → C-grid U, V | `gridax.stagger(f, agrid, dst=…, bc=…)` | exact for T, lossy for U, V | today |
| T `CField` → `GeoSwath` | `geoarray.to_geoswath(f, grid)`, duck-typed | assert; ghosts dropped; y x → row col; T only | today |
| `GeoArray` / `GeoSwath` → `GeoPoints` | `geoops.geom.interp_at` (GeoArray only today) | interpolate: $\mat{H}\vect{x}$ | today |
| any carrier → xarray | `to_xarray()`; a `CField` needs its grid, `f.to_xarray(grid, name)`, and gives a `Dataset` with xgcm coordinates `x_c`, `x_g`, `y_c`, `y_g` | drop nothing xarray can hold | today |
| `DataArray` → `DimArray` | `pipekit_array.xarray.from_xarray(da)` | drop non-index coords, attrs | today |
| `DataArray` → `GeoArray` | `GeoArray.from_xarray(da)` | assert; raises past $10^{-9}$ px | today |
| `DataArray` → `CField` | `CField.from_xarray(da)`: an `axis` attr makes a grid axis, `c_grid_axis_shift` 0.5 / −0.5 a right / left face | assert; no grid, so coordinates are not checked | today |
| `DataArray` ↔ `coordax.Field` | `cx.from_xarray(da)`, `field.to_xarray()` | index coordinates exact; drops attrs, the name and `spatial_ref` | candidate, not pinned |
| `coordax.Field` → `GeoArray` | `GeoArray.from_xarray(field.to_xarray())`, through xarray, with the CRS attached again | assert, as from a `DataArray`; the CRS does not survive the `Field` | candidate, not pinned |
| `coordax.Field` → `DimArray` | `DimArray(field.data, dims=field.dims)` on a fully named `Field` | drop the coordinate objects | user code |
:::

:::{warning}
**Watch out: the A-grid bridge drops x64.** A `GeoArray`'s transform is float64, and the A-grid takes its spacing from it in float64, then casts to the data's dtype (float32 for sesmax). The model never sees x64, so the only way back to the exact georeference is the `GeoArray` the field came from, through `with_data`. Keep it.
:::

(bg-carrier-arrays-window)=
## 9 · The window through all four carriers

The background enters as a lazy `DataArray`, becomes a `GeoArray` to be regridded, a `CField` to be run, a `GeoArray` again to be read at the observations, and leaves as `DimArray` statistics. Each hop is a named call from [section 8](#bg-carrier-arrays-conversions).

(fig-bg-carrier-arrays-window)=
:::::{div}
:class: gs-figure

::::{div}
:class: gs-flow gs-car-hops

:::{div}
:class: gs-car-hop gs-car-ex
<span class="gs-name">xr.DataArray</span><span class="gs-car-hop-d">zos (time, latitude, longitude), lazy</span><span class="gs-car-hop-s">read</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-car-hop gs-car-in
<span class="gs-name">GeoArray</span><span class="gs-car-hop-d">(360, 480), 1/12° → (120, 160), 1/4°</span><span class="gs-car-hop-s">regrid</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-car-hop gs-car-in gs-car-em
<span class="gs-name">CField × 3 in a State</span>{span .gs-car-hop-d}`(122, 162): $\eta$ at T, $u$ at U, $v$ at V`<span class="gs-car-hop-s">wrap, stagger</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-car-hop gs-car-in gs-car-em
<span class="gs-name">CField trajectory</span><span class="gs-car-hop-d">(240, 122, 162), one scan</span><span class="gs-car-hop-s">run</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-car-hop gs-car-in
{span .gs-name}`GeoArray $\eta$ frames`<span class="gs-car-hop-d">(240, 120, 160), ghosts trimmed, rows flipped</span><span class="gs-car-hop-s">unwrap</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-car-hop gs-car-in
<span class="gs-name">GeoPoints</span>{span .gs-car-hop-d}`$\mat{H}\vect{x}$: nadir (obs,), gauges (time, obs)`{span .gs-car-hop-s}`$\mat{H}\vect{x}$`
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-car-hop gs-car-last
<span class="gs-name">DimArray</span><span class="gs-car-hop-d">innovation RMS per hour (time,)</span>
:::
::::

:::{div}
:class: gs-figcap
The background's path: `DataArray`, `GeoArray`, `CField`, `GeoArray`, `GeoPoints`, `DimArray`.
:::
:::::

In the sketch, $\vect{r} = \vect{y} - \mat{H}\vect{x}$ is the innovation, $t_o$ an observation's hour and $\mathcal{O}_t$ the observations of hour $t$. The nadir samples are moving points and read one frame each; the gauges are stations, so `interp_at` keeps their `time` dim and needs no `frame=`. The gauge series must be detided before it is compared with this model.

```{code-block} python
:caption: The window through all four carriers, from the GLORYS store to the hourly innovation RMS.
:label: code-carrier-arrays-window
# Shapes: GLORYS 360 × 480; model N_row × N_col = 120 × 160 (+2 ghost); 240 frames;
#         N_n nadir samples; N_g tide gauges
# Units:  η m; u, v m s⁻¹; transform ° per pixel

# today (xarray)
# η_b(φ, λ) at the window start, read into memory
# → DataArray (360, 480), m
background_ssh = xr.open_zarr(glorys_store)["zos"].sel(time=window_start).load()

# today* (geoarray)
# transform from the coordinates, CRS from spatial_ref
# → GeoArray (360, 480), A = (1/12, 0, −70, 0, −1/12, 55)
background_geo = geoarray.GeoArray.from_xarray(background_ssh)

# today* (geoops)
# η̄ⱼᵢ = (1/9) ∑ η over the 3 × 3 GLORYS cells in T cell (j, i)
# (360, 480) → (120, 160) on model_t's grid, m
eta_t = geoops.geom.ResampleLike(like=model_t, resampling="average")(background_geo)

# today (gridax)
# flip rows to run north, wrap at T, add the ghost ring
# (120, 160) → CField (122, 162), T
eta_initial = gridax.embed(gridax.CField(eta_t.data[::-1], ("y", "x")), grid)

# today (sesmax-core)
# xₜ = M₀→ₜ(x₀; θ), one jax.lax.scan, saved hourly
# → State, leaves (240, 122, 162)
forecast = sesmax_core.train.rollout(model, x_initial, dt=45.0, n_steps=19_200, save_every=80)

# proposed (geoarray.from_cfield, open question)
# trim the ghosts, flip back to north-up, attach model_t's transform
# (240, 122, 162) → GeoArray (240, 120, 160)
eta_frames = geoarray.from_cfield(forecast.eta, grid)

# today (geoops)
# H x: η bilinearly at each obs position, in the frame of its hour tₒ
# GeoArray (240, 120, 160), GeoPoints (obs,) → GeoPoints (obs,), m
hx_nadir = geoops.geom.interp_at(eta_frames, nadir, frame=nadir_hour)

# today (geoops)
# (H xₜ)_g = ∑ₗ w_gl x_{t, V_gl}: one plan per gauge, the same for every frame
# GeoArray (240, 120, 160), GeoPoints (240, N_g) → GeoPoints (240, N_g), m
hx_gauges = geoops.geom.interp_at(eta_frames, gauges)

# user
# r = y − H x
# → (obs,), m
innovation = nadir.data - hx_nadir.data

# today* (pipekit-array)
# RMSₜ = √((1/|𝒪ₜ|) ∑_{o ∈ 𝒪ₜ} r_o²): no pixel, no cell, no obs left
# → DimArray (time,), m
rms = pipekit_array.DimArray(hourly_rms(innovation, nadir_hour), dims=("time",))
```

:::{admonition} Running example
:class: seealso
With coordax, the first hop could keep its coordinates inside the trace (`cx.from_xarray`), but `ResampleLike` takes a `GeoArray`, so the regrid would still cross to one through xarray, and the model still runs on `CField`s; the hourly RMS at the end could be a `Field` with its 240 time ticks. Five carriers in eight lines, and two of them are checks rather than conversions: `from_xarray` raises if GLORYS's centre coordinates disagree with its transform by more than $10^{-9}$ of a pixel, and `interp_at` marks an observation invalid outside the box or next to land.
:::

(bg-carrier-arrays-which)=
## 10 · Which carrier to use

Pick by the question the next operation needs answered, and convert when the question changes. Ask in order; the first yes wins.

(fig-bg-carrier-arrays-which)=
:::::{div}
:class: gs-figure

::::{div}
:class: gs-car-which

:::{div}
:class: gs-car-tb gs-car-wq
On disk, lazy, bigger than memory, or groupby and resample by value?
:::

<span class="gs-car-h"></span>

:::{div}
:class: gs-car-wa
<span class="gs-name gs-car-c-ex">xr.DataArray</span>
:::

<span class="gs-car-wd"></span>

:::{div}
:class: gs-car-tb gs-car-wq
Needs to know where on Earth?{span .gs-car-line .gs-car-sm}`reproject, matchup, $\mat{H}\vect{x}$, write a COG`
:::

<span class="gs-car-h"></span>

:::{div}
:class: gs-car-wa
<span class="gs-name gs-car-c-sea">GeoArray</span><span class="gs-car-sub">GeoSwath; GeoPoints for tracks and stations</span>
:::

<span class="gs-car-wd"></span>

:::{div}
:class: gs-car-tb gs-car-wq
Takes a stencil across grid cells?<span class="gs-car-line gs-car-sm">differences, fluxes, advection, a model RHS</span>
:::

<span class="gs-car-h"></span>

:::{div}
:class: gs-car-wa
<span class="gs-name gs-car-c-sea">CField</span><span class="gs-car-sub">+ the grid, to the operator</span>
:::

<span class="gs-car-wd"></span>

:::{div}
:class: gs-car-tb gs-car-wq gs-car-cand
Coordinate values inside `jit`, or mapping by name?<span class="gs-car-line gs-car-sm">select by latitude in the trace, `cmap` over the named axes</span>
:::

<span class="gs-car-h"></span>

:::{div}
:class: gs-car-wa
<span class="gs-name gs-car-c-sea">coordax.Field</span><span class="gs-car-sub">candidate, not pinned</span>
:::

<span class="gs-car-wd"></span>

:::{div}
:class: gs-car-tb gs-car-wq
Neither: statistics, features, anything that has left the grid?
:::

<span class="gs-car-h"></span>

:::{div}
:class: gs-car-wa
<span class="gs-name">DimArray</span>
:::
::::

:::{div}
:class: gs-figcap
Dashed: the coordax rung, a candidate that is not pinned; until it is, that question goes to `DimArray`, which keeps the names but not the values. Plain arrays stay valid everywhere: every carrier is optional.
:::
:::::

(bg-carrier-arrays-numbers)=
## 11 · Numbers for the window

:::{table} Sizes in the window, carrier by carrier.
:label: tbl-carrier-arrays-numbers
| Carrier | Quantity | Value | Unit |
|---|---|---:|---|
| `DataArray` | GLORYS zos, one daily field, float32, 360 × 480 | 0.69 | MB |
| `GeoArray` | GEBCO, 7 200 × 9 600 int16, read once | 138 | MB |
| `GeoArray` | its georeference: the transform | 48 | B |
| `coordax.Field` | GLORYS as ticks: 360 + 480 float64 coordinates, static | 6 720 | B |
| `coordax.Field` | GEBCO as ticks: 7 200 + 9 600 float64 coordinates, static | 134 400 | B |
| `CField` | one field with ghosts, 122 × 162 | 19 764 | values |
| `CField` | the spherical grid's metric, if a field carried it | 0.32 | MB |
| `CField` | $\Delta x$ at 55°N and 25°N | 15.9 · 25.2 | km |
| `CField` | trajectory of $\eta$, 240 × 122 × 162 | 4 743 360 | values |
| `GeoPoints` | gauge plan: weights per site, built once | $4 N_\text{g}$ | weights |
| `GeoPoints` | nadir plan today: one frame and 4 cells per sample | $4 N_\text{n}$ | weights |
| `GeoPoints` | gauge series, 240 hours | $240 N_\text{g}$ | values |
| `DimArray` | innovation RMS, one per hour | 240 | values |
:::

(bg-carrier-arrays-open)=
## 12 · Shipped and open

**Shipped.** What the carriers design doc of 2026-11-21 decided is now on main, in gridax (#522, #531, #532, #545, refined in #567 and #569) and geoarray (#759):

- `gridax.CField`, `combine` and `StaggerMismatchError`; the canonical functions take `CField`s through `@located`, with the array path underneath (`tests/test_located.py` holds them equal).
- `geoarray.to_geoswath(f, grid)`, duck-typed on both sides, for a field at T on a lat–lon grid: ghosts dropped, `y x` renamed `row col`, latitudes and longitudes from the grid.
- A-grids from geo grids: `CartesianAGrid2D.from_affine` and `SphericalAGrid2D.from_affine`, and `gridax.agrid_from(obj)` on top, duck-typed on `.transform`, `.shape` and `.crs.is_geographic`; `stagger` and `collocate` between collocated and C-grids.
- `to_dimarray`, `to_right`, `CField.to_xarray(grid, name)` and `CField.from_xarray(da)`.
- A `CField` becomes a `DimArray` when no grid axis is left, or when `diff` or `coarsen` moves its values off its point.

**Open**:

- **$\mat{H}\vect{x}$ on the model grid.** `to_geoswath` ships, but `interp_at` still reads a regular `GeoArray` only. On a regular lat–lon model grid, `geoarray.from_cfield(f, grid)` (trim, flip, transform) would give a `GeoArray` that `interp_at` reads today; the sketch in [section 9](#bg-carrier-arrays-window) uses it. Recommended: add `from_cfield` for regular grids, or a Tier-A `interp_at` that takes an array and a transform, and teach `interp_at` to read a `GeoSwath` for curvilinear ones.
- **coordax's `Field`.** A candidate, not pinned (coordax 0.2.9 calls itself "an experiment"). What would decide it: a `FieldAdapter` in pipekit-array so the dim functions reach it, a user in the stack that needs coordinates inside `jit`, and the GLORYS crossing of [5.1](#bg-carrier-arrays-coordax) run in a notebook against the pins.
- **Checking coordinates on the way in.** `CField.from_xarray(da)` takes no grid, so it reads positions from the xgcm attributes but cannot check that the coordinates match the model grid. A check with the grid (raise on a mismatch, never regrid) is still worth adding.

Where several carriers travel together (a state, a window of ingredients), the next deep dive takes over: [carrier trees](#bg-carrier-trees).

(bg-carrier-arrays-why)=
## 13 · Why three packages, not one

One carrier in one package, with optional slots for a georeference and a stagger, would be simpler to explain. We keep three because each carrier's package is the lowest one its users already depend on, and putting them together would force every user to install, and reason about, the other groups' concepts.

(bg-carrier-arrays-deps)=
### 13.1 The dependency graph forbids the merge

(fig-bg-carrier-arrays-deps)=
::::{div}
:class: gs-figure

<div class="gs-flow gs-car-deps" aria-label="pipekit-array at the bottom; geotoolz-array and gridax each depend on it and not on each other; a merged carrier would join them">
<div class="gs-car-deps-top"><div class="gs-car-tb gs-car-in"><span class="gs-name">geotoolz-array</span>GeoArray, GeoSwath, GeoPoints<span class="gs-car-line">+ pyproj, affine; x64</span></div><div class="gs-car-deps-x"><span class="gs-car-deps-dash"></span><span class="gs-car-deps-cross">×</span></div><div class="gs-car-tb gs-car-in"><span class="gs-name">gridax</span>CField<span class="gs-car-line">NumPy-only base; no CRS</span></div></div>
<div class="gs-join gs-car-deps-join"><span class="gs-car-deps-note">no import either way (both packages' rules)</span><span class="gs-car-head"></span></div>
<div class="gs-car-tb gs-car-in gs-car-em gs-car-narrow"><span class="gs-name">pipekit-array</span>DimArray, adapter registry</div>
<div class="gs-arrow"></div>
<div class="gs-car-tb gs-car-narrow gs-car-ink">NumPy · JAX · dask</div>
</div>

:::{div}
:class: gs-figcap
One merged carrier sits in one package, so that package needs pyproj for the EO side and staggers for the model side: gridax's NumPy-only base install ends, or geotoolz learns about C-grids.
:::
::::

(bg-carrier-arrays-alternatives)=
### 13.2 Three designs we considered

:::{table} The three designs, for and against.
:label: tbl-carrier-arrays-designs
| Design | For it | Against it |
|---|---|---|
| **One carrier, optional slots**: `Carrier(data, dims, labels, geo=None, stagger=None)` | One idea to learn. A lat–lon model field is georeferenced and staggered at once, and could say so. The bridge problems of section 8 vanish. | One package must hold pyproj, x64 and staggers. The combine check becomes combinatorial (every pair of filled and empty slots). Two nodata models (fill and mask) in one class. Every user meets every slot. |
| **Two carriers**: `DimArray` + a located array with geography or stagger | Keeps the floor separate. Still one class for "where". | Geography and stagger answer different questions with different checks; a located array that holds either is the one-carrier design with one slot fewer, and the same dependency problem. |
| **One container, behaviour in the coordinates** (coordax's design) | One class, as in the first row, but with no slots: a georeference or a stagger is a `Coordinate` subclass, and the check comes with it. `cmap` and an xarray round trip of the index coordinates for free. | Coordinates are static, so a `GeoArray`'s batched, traced transform has no home. coordax requires JAX, which gridax's base install does not import, and it is an external experiment at the floor of every package. |
| **Three carriers** (chosen) | One question and one check each. Each lives in the lowest package its users already install. Nodata stays one model per carrier. Shared behaviour is already shared, through pipekit's adapter registry and the fallback to `DimArray`. | Three names to learn. A seam between `GeoArray` and `CField` that costs code at every crossing. |
:::

(bg-carrier-arrays-cost)=
### 13.3 The cost we accept, and how to keep it small

The price of three is the seam between geography and the grid. A model field on a regular lat–lon grid is both georeferenced and staggered, and today it crosses the seam by hand: rows flip, the ghost ring is trimmed, the x64 transform is dropped on the way in and rebuilt on the way out, and $\mat{H}\vect{x}$ waits on a helper that does not exist yet. Three changes keep that seam narrow without merging the classes:

1. **`geoarray.from_cfield(f, grid)`** for regular grids, duck-typed so gridax never imports geoarray: the row flip and the half-pixel shift for U, V and X follow from the stagger.
2. **An optional, opaque georeference on `CField`**: a CRS as WKT and the T transform as a static tuple, carried but never interpreted by gridax. No pyproj, no x64, and no recompiles, since a model's grid is fixed. `from_cfield` becomes exact. (Open.)
3. **`interp_at` on a `GeoSwath`**, for curvilinear and spherical C-grids that no affine transform can describe.

:::{note}
**The test for a fourth carrier.** A new carrier earns its place only if it brings a new question with its own `combine` check and a group of users who already hold it. Stations failed that test ([section 3.3](#bg-carrier-arrays-points)): same question as moving points, same check, so they are a mode of `GeoPoints`. A spectral field (coefficients by wavenumber, from spectraldiffx) might pass it: "which wavenumber is this" is a question none of the four answers. coordax's `Field` passes the first two parts (a new question, inside the trace, with its own exact-coordinate check) but not yet the third: no group in the stack holds one today, which is why it is a candidate.
:::

:::{admonition} Sources and status
:class: dropdown
From the artifact "Carrier arrays: DimArray, GeoArray, CField and DataArray" (updated 1 December 2026), which explains the design doc "Carriers: DimArray, CField, GeoArray and xarray's DataArray" (2026-11-21). Its facts cite gridax#522, #531, #532 and #545 (23 Nov 2026), refined in gridax#567 and #569, and geoarray #759. The artifact read its names in geotoolz at `543ad57` (the `GeoArray` contract, `to_geoswath`, `interp_at`), gridax at `92415e7` (`_src/fields/`: `cfield.py`, `combine.py`, `located.py`, `convert.py`, `adapter.py`; the spherical grids) and GeoStack's `docs/design/kinds_and_roles.md` at `619f10f`; they were not checked again against the pins for this page. `today` and `proposed` follow the design doc's markers. The coordax subsection is not from the artifact: it follows coordax's README and documentation (github.com/neuralgcm/coordax, coordax.readthedocs.io), and its calls, the exact-coordinate check and the plain-array broadcast were run with coordax 0.2.9 and JAX 0.12.1 on 4 December 2026; coordax is not in any pixi environment. The window is the one on the [ocean ladder example](#bg-role-ladder-ocean); its numbers are illustrative but consistent with the [roles](#bg-execution-roles) and [carrier trees](#bg-carrier-trees) pages. Distances use the IUGG mean radius, 6 371 km. The page has no notebook behind it.
:::
