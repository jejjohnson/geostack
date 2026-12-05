---
title: "Which context, which stage, which map: where does each piece of code run?"
subtitle: "GeoStack · background · the role ladder · where code runs"
short_title: "Where code runs"
description: "The role ladder says how big a piece of code is. Three tiers say the rest: where it runs (its execution context), which job it does in the pipeline (its stage) and, for the pieces that compute, what kind of map it is (its map properties). One data-assimilation window over the North Atlantic carries every section."
label: bg-execution-roles
date: "2026-12-04"
keywords: [execution context, host I/O, setup, apply, parallelism, pipeline stage, map kind, locality, linearity, adjoint, data assimilation]
---

+++ {"part": "abstract"}

The [role ladder](#bg-role-ladder) says how big a piece is, from a structure to a recipe. Three tiers then say where it runs (its execution context), which job it does in the pipeline (its stage), and, for the pieces that compute, what kind of map it is (its map properties). One data-assimilation window over the North Atlantic carries every section.

+++

:::{important} TL;DR: one ladder, three tiers, one window
- **The role ladder** (⓪ structure, ① primitive, ② strategy, ③ model, ④ algorithm, ⑤ step, ⑥ recipe) says how big a piece is, and it is the only thing this page calls a role. Rungs ⓪ to ④ run inside one `jit`; ⑤ is where carriers unwrap; ⑥ is the pipeline.
- **An execution context** says where code runs: host I/O, setup, apply or parallelism. It fixes the library (Python, NumPy, JAX, a scheduler), the precision and whether the code may be traced.
- **A pipeline stage** says which pipeline step code is, from search to publish, and what that step optimises: bytes moved once for save, one compiled call for apply, bounded memory for combine.
- **Map properties**, for apply only, are three tags: the map kind (bijection, injection, surjection, lossy), the locality (pointwise to global) and the linearity. Each tag is a promise a test can check.
- **Locality is the sparsity of the Jacobian.** An output that depends only on inputs within reach $r$ can be split with a halo of $r$; the parallel tool follows from it.
- **Declaring rungs and tags pays for itself**: the orchestrator fuses consecutive apply steps into one `jit`, the parallel layer picks halos, and inverses and adjoints come with the declarations. The limit: the declarations describe code that already keeps the contracts; they don't fix code that doesn't.
:::

(bg-execution-roles-tiers)=
## Three tiers

The tiers nest. Every piece of code has an execution context. Every pipeline step is one stage, and its context follows from it. Only the apply stage computes values, so only what runs there carries map properties. The role ladder cuts across all three; it has its own [section](#bg-execution-roles-ladder).

(fig-execution-roles-tiers)=
::::{div}
:class: gs-figure

<div class="gs-exr-tiers">
<div class="gs-exr-tier"><div class="gs-exr-th">1 · Execution context: where it runs</div><div class="gs-exr-chips"><span class="gs-exr-chip gs-exr-io">Host I/O</span><span class="gs-exr-chip gs-exr-set">Setup</span><span class="gs-exr-chip gs-exr-app gs-exr-hl">Apply</span><span class="gs-exr-chip gs-exr-par">Parallelism</span></div></div>
<div class="gs-arrow"></div>
<div class="gs-exr-tier"><div class="gs-exr-th">2 · Pipeline stage: which job, what it optimises</div><div class="gs-exr-arow"><span class="gs-exr-alab">Find</span><span class="gs-exr-chips"><span class="gs-exr-chip gs-exr-io">Search</span><span class="gs-exr-chip gs-exr-io">Catalog</span><span class="gs-exr-chip gs-exr-io">Save</span></span></div><div class="gs-exr-arow"><span class="gs-exr-alab">Compute</span><span class="gs-exr-chips"><span class="gs-exr-chip gs-exr-io">Stream</span><span class="gs-exr-chip gs-exr-par">Split</span><span class="gs-exr-chip gs-exr-app gs-exr-ringed">Apply<span class="gs-exr-stag">setup: fit · plan</span></span><span class="gs-exr-chip gs-exr-par">Combine</span></span></div><div class="gs-exr-arow"><span class="gs-exr-alab">Keep</span><span class="gs-exr-chips"><span class="gs-exr-chip gs-exr-io">Write</span><span class="gs-exr-chip gs-exr-io">Commit</span><span class="gs-exr-chip gs-exr-io">Publish</span></span></div><div class="gs-exr-tnote">colour = context</div></div>
<div class="gs-arrow gs-exr-tall"><span class="gs-arrow-label">only the ringed Apply stage</span></div>
<div class="gs-exr-tier"><div class="gs-exr-th">3 · Map properties: apply only, three tags</div><div class="gs-exr-tags3"><div class="gs-exr-tagb"><span class="gs-exr-tagh">Map kind</span><span>bijection</span><span>injection</span><span>surjection</span><span>lossy</span><span class="gs-exr-tagq">what can be undone</span></div><div class="gs-exr-tagb"><span class="gs-exr-tagh">Locality</span><span>pointwise · along a dim</span><span>stencil · regrid</span><span>gather · scatter</span><span>global</span><span class="gs-exr-tagq">what parallelism needs</span></div><div class="gs-exr-tagb"><span class="gs-exr-tagh">Linearity</span><span>linear</span><span>affine</span><span>nonlinear</span><span class="gs-exr-tagq">what has an adjoint</span></div></div></div>
</div>

:::{div}
:class: gs-figcap
Each stage is coloured by its execution context, as in the [role ladder's figures](#bg-role-ladder-colours): blue is host I/O, amber setup, teal apply and violet parallelism, so Split and Combine are parallelism. Fit and plan are Apply's setup. Tier 3 applies only to the ringed Apply stage, where values are computed.
:::
::::

(bg-execution-roles-example)=
## The running example

::::{admonition} Running example: **One 10-day data-assimilation window over the North Atlantic**
:class: seealso
Sea-surface height and currents in a box from 25 to 55°N and 70 to 30°W, estimated by fitting a linear shallow-water model to altimetry. Five ingredients arrive in five geometries; only the state lives on the model grid. The same numbers appear in every section, and the window is the one of the [ocean ladder example](#bg-role-ladder-ocean) and the [carrier arrays page](#bg-carrier-arrays).

:::{table} The window's sizes and settings, with the role each plays.
:label: tbl-execution-roles-window
| Quantity | Symbol | Variable role | Value | Unit |
|---|---|---|---:|---|
| Model grid, interior | $N_\text{row} \times N_\text{col}$ | size | 120 × 160 | cells, 1/4° |
| State fields ($\eta$ at T, $u$ at U, $v$ at V) | $N_{\mathcal{V}_x}$ | size | 3 | — |
| Background grid (GLORYS12) | — | in | 360 × 480 | cells, 1/12° |
| Bathymetry grid (GEBCO) | — | in | 7 200 × 9 600 | cells, 15″ |
| Ensemble members | $N_{\mathcal{E}}$ | size | 32 | — |
| Localisation length; cutoff $2c$ | $c$ | $\gvect{\theta}$ | 150; 300 | km |
| Patch interior | — | $\gvect{\theta}$ | 8 × 8 | cells |
| Model step; steps in the window | $\Delta t$; $N_\text{step}$ | $\gvect{\theta}$ | 45; 19 200 | s; — |
| Saved frames (hourly) | $N_\text{frame}$ | size | 240 | — |
| Coarse level for multiscale | — | size | 30 × 40 | cells, 1° |
:::
::::

Indices: $i$ runs over output cells or entries, $j$ over input cells, $e = 1, \ldots, N_{\mathcal{E}}$ over members, $p$ over patches. Distances $d(i, j)$ are great-circle distances in km.

:::{table} The symbols used on this page.
:label: tbl-execution-roles-notation
| Symbol | Variable role | Shape | Unit |
|---|---|---|---|
| $\vect{x}$ | state · $\eta$, $u$, $v$ on the model grid | $\mathbb{R}^{D_x}$, `(field, y, x)` | m, m s⁻¹ |
| $\gvect{\mu}_x$ | in · background state, from GLORYS | $\mathbb{R}^{D_x}$ | m, m s⁻¹ |
| $\vect{y}$ | in · observations, nadir and SWOT | $\mathbb{R}^{D_y}$, `(obs,)` | m |
| $\mat{H}$ | const · observation operator, $\eta$ read at each observation | $\mathbb{R}^{D_y \times D_x}$ | — |
| $\gmat{\Sigma}_\varepsilon$ | $\gvect{\theta}$ · observation-error covariance | $\mathbb{R}^{D_y \times D_y}$ | m² |
| $f, g_\text{left}, g_\text{right}$ | a map, its left inverse, its right inverse | $\mathcal{X} \to \mathcal{Y}$, $\mathcal{Y} \to \mathcal{X}$ | — |
| $\mat{A}$ | a linear operator | $\mathcal{X} \to \mathcal{Y}$ | — |
| $\mat{P}_\downarrow, \mat{P}_\uparrow$ | const · restriction (fine to coarse), prolongation (coarse to fine) | $\mathbb{R}^{N_\text{coarse} \times N_\text{fine}}$, $\mathbb{R}^{N_\text{fine} \times N_\text{coarse}}$ | — |
| $r$ | $\gvect{\theta}$ · reach of an operator | $\mathbb{N}$ | cells |
| $\rho$ | const · Gaspari–Cohn taper, $\rho(0) = 1$, zero beyond $2c$ | $\mathbb{R}_{\ge 0} \to [0, 1]$ | km → — |
:::

Here $D_x = N_{\mathcal{V}_x} N_\text{row} N_\text{col}$ is the length of the state, $D_y$ the number of observations in the window, and $N_\text{fine}$, $N_\text{coarse}$ the cell counts of a fine and a coarse grid.

(bg-execution-roles-execution)=
## 1 · Execution contexts: where code runs

The first tier has four contexts. Each fixes a library, a precision and one rule about tracing, so it decides most of the engineering before a line is written. Host I/O and setup feed one compiled apply; the parallelism layer runs that apply many times.

(fig-execution-roles-contexts)=
::::{div}
:class: gs-figure

<div class="gs-exr-ctxs">
<div class="gs-exr-cb gs-exr-io"><span class="gs-exr-cn">Host I/O</span><span>bytes in and out: find, read, decode, write</span><span class="gs-exr-cq">Python, NumPy, async · never traced</span></div>
<div class="gs-arrow"></div>
<div class="gs-exr-cb gs-exr-set"><span class="gs-exr-cn">Setup</span><span>once per grid or per fit: plans, weights, masks, statistics</span><span class="gs-exr-cq">NumPy, SciPy, pyproj, GDAL · concrete values · float64</span></div>
<div class="gs-arrow"></div>
<div class="gs-exr-cb gs-exr-par"><span class="gs-exr-cn">Parallelism</span><span>runs one kernel many times, over pieces</span><span class="gs-exr-cq">vmap · sharding · threads · async · processes · dask · MPI</span><div class="gs-exr-cb gs-exr-app gs-exr-hl gs-exr-inner"><span class="gs-exr-cn">Apply</span><span>pure, jit-compiled, differentiable where needed</span><span class="gs-exr-cq">JAX through xp · the data's dtype · setup enters as constants</span></div></div>
</div>

:::{div}
:class: gs-figcap
The parallelism layer wraps the apply: it never needs a second implementation of the kernel.
:::
::::

:::{table} The four execution contexts: what goes in and out, in the window, and what each optimises.
:label: tbl-execution-roles-contexts
| Context | In → Out | In the window | Shape · unit | Optimises |
|---|---|---|---|---|
| **Host I/O** · bytes ↔ carriers, per file or request, often async | files, objects, API responses → carriers | GLORYS Zarr, GEBCO NetCDF, nadir and SWOT L3 files in the window | `(file,)` · bytes | latency and bandwidth: concurrency, retries, prefetch. Never traced; precision as stored on disk. Lives in geocatalog, geocloud, geoproducts, xrtoolz-products. |
| **Setup** · geometry and data → constants, once per grid, grid pair or fit | grids, positions, training data → weights, indices, masks, statistics | remap weights GLORYS → model, the land mask, each observation's four cells and hour | `(target, k)` · — | amortisation: built once, cached per grid, shipped to workers. Float64, concrete values only; a traced input raises. |
| **Apply** · carriers → carriers, every call, under `jit` | state, observations, setup constants → tendencies, $\mat{H}\vect{x}$, analyses | the model step, $\mat{H}\vect{x}$, the cost and its gradient, the local solves | `(member, field, y, x)` · m, m s⁻¹ | FLOPs fused into one compiled call, and a busy device. Written in `xp`, so it runs eagerly on NumPy and compiled on JAX; computes in the data's dtype. |
| **Parallelism** · one kernel → many pieces, over members, patches, chunks, files, devices | a kernel and its pieces → the pieces' results | 32 members, 300 patches, 240 frames, many files | `(piece, …)` · — | throughput: fixed shapes, one transfer per batch, no oversubscribed threads. The tool follows the scope and the communication ([section 4](#bg-execution-roles-parallel)). |
:::

::::{admonition} Units check: does the ensemble state fit one device?
:class: note
| Expression | Reading |
|---|---|
| $D_x = N_{\mathcal{V}_x} N_\text{row} N_\text{col}$ | fields · cells = entries → 3 × 120 × 160 = 57 600 |
| $D_x N_{\mathcal{E}}$ | entries · members = values → 57 600 × 32 = 1 843 200 |
| $4 D_x N_{\mathcal{E}}$ | B per float32 value · values = B → 7 372 800 B |
| $4 D_x N_{\mathcal{E}} / 10^6$ | ✓ 7.37 MB: one device, one `jit`, no chunking needed |
::::

:::{admonition} Running example
:class: seealso
The window's state is small; its inputs are not. GEBCO alone is 7 200 × 9 600 int16 cells, 138 MB, read once to build one 120 × 160 depth field. That asymmetry is why host I/O and setup are roles of their own.
:::

(bg-execution-roles-stage)=
## 2 · Pipeline stages: what a job is for

The second tier names the job a step does in the pipeline. There are ten stages in three acts, defined on [the geo pipeline page](#bg-geo-pipeline-stages), plus two that cut across all of them: **orchestrate** (decides what runs when, and resumes after a failure) and **observe** (logs, metrics, QC taps). Each stage optimises one thing, and its tools are chosen for that one thing. Fit and plan, which build Apply's constants from data and from grids, have no stage of their own among the ten: they are Apply's setup, run once before the first patch is applied, as the pipeline page [fits a scene-wide statistic first and then applies it per patch](#bg-geo-pipeline-compute).

(fig-execution-roles-stages)=
::::::{div}
:class: gs-figure

:::::{div}
:class: gs-exr-stages

::::{div}
:class: gs-exr-act

:::{div}
:class: gs-exr-acth
<span class="gs-exr-an">Find</span><span class="gs-exr-ad">no pixel is decoded</span>
:::

:::{div}
:class: gs-exr-srow gs-exr-io
<span class="gs-exr-sn">search</span><span class="gs-exr-sio">a question → file names</span><span class="gs-exr-so">names, not data</span>
:::

:::{div}
:class: gs-exr-srow gs-exr-io
<span class="gs-exr-sn">catalog</span><span class="gs-exr-sio">files → table of footprints; table, window → rows</span><span class="gs-exr-so">optimises: one scan, many queries; no bytes read</span>
:::

:::{div}
:class: gs-exr-srow gs-exr-io
<span class="gs-exr-sn">save</span><span class="gs-exr-sio">rows → local copies</span><span class="gs-exr-so">optimises: download once</span>
:::
::::

:::{div}
:class: gs-arrow
:::

::::{div}
:class: gs-exr-act

:::{div}
:class: gs-exr-acth
<span class="gs-exr-an">Compute</span><span class="gs-exr-ad">split → apply → combine, on a lazy field</span>
:::

:::{div}
:class: gs-exr-srow gs-exr-io
<span class="gs-exr-sn">stream</span><span class="gs-exr-sio">files, window → carrier</span><span class="gs-exr-so">optimises: only the window's bytes</span>
:::

:::{div}
:class: gs-exr-srow gs-exr-par
<span class="gs-exr-sn">split</span><span class="gs-exr-sio">carrier → patches with halos</span><span class="gs-exr-so">optimises: equal pieces, small halo</span>
:::

:::{div}
:class: gs-exr-sgrp
Apply's setup, once, before the first call
:::

:::{div}
:class: gs-exr-srow gs-exr-set gs-exr-sub
<span class="gs-exr-sn">fit</span>{span .gs-exr-sio}`data → statistics $\gvect{\theta}$`<span class="gs-exr-so">optimises: fit once, reuse</span>
:::

:::{div}
:class: gs-exr-srow gs-exr-set gs-exr-sub
<span class="gs-exr-sn">plan</span><span class="gs-exr-sio">grids → weights, indices</span><span class="gs-exr-so">optimises: geometry once per grid</span>
:::

:::{div}
:class: gs-exr-srow gs-exr-app gs-exr-hl
<span class="gs-exr-sn">apply</span>{span .gs-exr-sio}`batch, $\gvect{\theta}$, plan → outputs`<span class="gs-exr-so">optimises: fused FLOPs</span>
:::

:::{div}
:class: gs-exr-srow gs-exr-par
<span class="gs-exr-sn">combine</span><span class="gs-exr-sio">tiles, weights → field</span><span class="gs-exr-so">optimises: no seams</span>
:::
::::

:::{div}
:class: gs-arrow
:::

::::{div}
:class: gs-exr-act

:::{div}
:class: gs-exr-acth
<span class="gs-exr-an">Keep</span><span class="gs-exr-ad">a file, a version, a record</span>
:::

:::{div}
:class: gs-exr-srow gs-exr-io
<span class="gs-exr-sn">write</span><span class="gs-exr-sio">field → COG, Zarr chunks</span><span class="gs-exr-so">optimises: aligned chunks</span>
:::

:::{div}
:class: gs-exr-srow gs-exr-io
<span class="gs-exr-sn">commit</span><span class="gs-exr-sio">chunks → one version</span><span class="gs-exr-so">optimises: all or nothing</span>
:::

:::{div}
:class: gs-exr-srow gs-exr-io
<span class="gs-exr-sn">publish</span><span class="gs-exr-sio">version → catalog record</span><span class="gs-exr-so">optimises: findable by the next run</span>
:::
::::

:::{div}
:class: gs-exr-cross
orchestrate · observe — across every stage
:::
:::::

:::{div}
:class: gs-figcap
The ten stages in three acts, top to bottom. Colour is the execution context (blue host I/O, amber setup, teal apply, violet parallelism); fit and plan are drawn as Apply's setup. Each act has a figure of its own below.
:::
::::::

(bg-execution-roles-find)=
### 2.1 Act 1 · Find: search, catalog, save

Finding answers "which files touch my window and time?" without reading a pixel. **Search** asks the archive what it holds and gets names back, not data. **Catalog** scans the archive once into a table of footprints and times (its index), then intersects that table with the window (its query). For the North Atlantic box this turns a full archive into the handful of GLORYS days, one GEBCO tile and the altimetry passes that cross it.

(fig-execution-roles-find)=
::::{div}
:class: gs-figure

<div class="gs-exr-hrow">
<div class="gs-exr-item"><span class="gs-exr-stk gs-exr-stk-ex"><span style="left:0;top:0"></span><span style="left:10px;top:10px"></span><span style="left:20px;top:20px"></span><span style="left:30px;top:30px"></span></span><span class="gs-exr-cap">files</span></div>
<div class="gs-exr-har"><span class="gs-exr-al">index</span></div>
<div class="gs-exr-item"><span class="gs-exr-gtab"><span class="gs-exr-gth">time</span><span class="gs-exr-gth">footprint</span><span></span><span></span><span class="gs-exr-ghi"></span><span class="gs-exr-ghi"></span><span class="gs-exr-ghi"></span><span class="gs-exr-ghi"></span><span></span><span></span></span></div>
<div class="gs-exr-har"><span class="gs-exr-al">query</span></div>
<div class="gs-exr-item"><span class="gs-exr-res"><span>2 rows</span><span class="gs-exr-cap">0 bytes read</span></span></div>
</div>
<div class="gs-exr-fnote">GeoParquet table · one row per file</div>
::::

**Save** moves bytes, so its cost is latency and bandwidth, not FLOPs: it copies the rows' files into a local cache once, with many downloads in flight. All three stages of the act are host I/O: threads or async, never JAX.

:::{table} The Find stages: what each takes and gives, what it optimises, and the tool.
:label: tbl-execution-roles-find
| Stage | In → Out | Optimises | Tool |
|---|---|---|---|
| **search** | a question → file names | names, not data | a folder listing; STAC or CMR in production |
| **catalog**, its index | files → table `(file,)` | one scan amortised over every later query | `geocatalog.build` |
| **catalog**, its query | table, `GeoSlice` → rows | no bytes read; spatial index, not a loop | `geocatalog.query` |
| **save** | rows → local files | download once; parallel requests | `geocatalog.stage(LocalCache, parallel=8)` |
:::

(bg-execution-roles-compute)=
### 2.2 Act 2 · Compute: stream, split, apply, combine

The second act turns the saved files into one carrier, cuts it into pieces, computes on each piece and stitches the results back.

(bg-execution-roles-stream)=
#### Stream

**Stream** decodes only the window's byte ranges into a carrier. It is still host I/O, like save: threads or async, never JAX.

(fig-execution-roles-stream)=
::::{div}
:class: gs-figure

<div class="gs-exr-hrow">
<div class="gs-exr-item"><span class="gs-exr-cloud"></span><span class="gs-exr-cap">object store</span></div>
<div class="gs-exr-har"><span class="gs-exr-al">save ×8</span></div>
<div class="gs-exr-item"><span class="gs-exr-cyl"></span><span class="gs-exr-cap">local cache</span></div>
<div class="gs-exr-har"><span class="gs-exr-al">stream</span></div>
<div class="gs-exr-item"><span class="gs-exr-win"><span>window</span></span><span class="gs-exr-cap">byte ranges only</span></div>
</div>
::::

:::{table} The Stream stage.
:label: tbl-execution-roles-stream
| Stage | In → Out | Optimises | Tool |
|---|---|---|---|
| **stream** | files, window → `GeoArray["band y x"]` | bytes read $\propto$ window, not file | `CogField`, `prefetch_iterable`, product readers |
:::

(bg-execution-roles-split)=
#### Split

**Split** turns one big field into many equal pieces with a halo of reach $r$ around each, so a local operator can run on a piece alone. Equal shapes matter more than equal areas: one compiled kernel, no retracing. The halo is the price, and it is paid in every piece.

(fig-execution-roles-split)=
:::::{div}
:class: gs-figure

::::{div}
:class: gs-exr-hrow

:::{div}
:class: gs-exr-fwrap
<span class="gs-exr-field"><span class="gs-exr-halo"></span><span class="gs-exr-core">core</span></span>{span .gs-exr-halolab}`halo $r$`
:::

:::{div}
:class: gs-exr-har
<span class="gs-exr-al">split</span>
:::

:::{div}
:class: gs-exr-item
<span class="gs-exr-stk gs-exr-stk-par gs-exr-stk-big"><span style="left:0;top:0"></span><span style="left:10px;top:10px"></span><span style="left:20px;top:20px"></span><span style="left:30px;top:30px"></span></span><span class="gs-mono">(patch, y, x)</span><span class="gs-exr-cap">fixed shape</span>
:::
::::
:::::

:::{table} The Split stage.
:label: tbl-execution-roles-split
| Stage | In → Out | Optimises | Tool |
|---|---|---|---|
| **split** | field → `(patch, y, x)` + positions | equal shapes, smallest halo that covers $r$ | `SpatialPatcher`, `SphericalCap`, `batch_split` |
:::

:::{admonition} Running example
:class: seealso
Localisation cutoff 300 km gives the halo. 8 × 8-cell cores on the 120 × 160 grid give 15 × 20 = 300 patches.
:::

(bg-execution-roles-apply)=
#### Apply, and its setup

Apply reads constants many times, and building them is its setup. **Fit** learns statistics $\gvect{\theta}$ from data (a mean, a scale, a climatology, a background covariance) and stores them with a trailing underscore. **Plan** builds geometry from grids alone (remap weights, the four cells and hour of each observation, a mask). Both run once, on concrete values, in float64.

(fig-execution-roles-setup)=
::::::{div}
:class: gs-figure

:::::{div}
:class: gs-exr-two

::::{div}
:class: gs-exr-hrow

:::{div}
:class: gs-exr-item
<span class="gs-exr-stk gs-exr-stk-set gs-exr-stk-two"><span style="left:0;top:0"></span><span style="left:6px;top:6px"></span></span><span class="gs-exr-cap">data</span>
:::

:::{div}
:class: gs-exr-har
<span class="gs-exr-al">fit</span>
:::

:::{div}
:class: gs-exr-item
{span .gs-exr-strong}`$\gvect{\mu}, \gvect{\sigma}$`{span .gs-exr-cap}`$\gvect{\theta}$ (once)`
:::
::::

::::{div}
:class: gs-exr-hrow

:::{div}
:class: gs-exr-item
<span class="gs-exr-grid gs-exr-fine"></span><span class="gs-exr-cap">fine grid</span>
:::

:::{div}
:class: gs-exr-har
<span class="gs-exr-al">plan</span>
:::

:::{div}
:class: gs-exr-item
<span class="gs-exr-grid gs-exr-coarse"></span><span class="gs-exr-cap">coarse grid</span>
:::
::::
:::::

:::{div}
:class: gs-exr-fnote
weights (target, k) and indices (target, k): no field values needed
:::
::::::

**Apply** is the only stage that does the science. It takes a batch, $\gvect{\theta}$ and the plan, and is one jitted function vmapped over the batch axis. Everything before it exists so that this call has fixed shapes, constants already built and data already on the device.

(fig-execution-roles-apply)=
:::::{div}
:class: gs-figure

::::{div}
:class: gs-exr-hrow

:::{div}
:class: gs-exr-item
<span class="gs-exr-stk gs-exr-stk-par gs-exr-stk-three"><span style="left:0;top:0"></span><span style="left:8px;top:8px"></span><span style="left:16px;top:16px"></span></span><span class="gs-exr-cap">batch</span>
:::

:::{div}
:class: gs-exr-har
:::

:::{div}
:class: gs-exr-jitcol
{span .gs-exr-cap}`$\gvect{\theta}$, plan`<span class="gs-exr-dn"></span><span class="gs-exr-jit gs-mono">jit(vmap(f))</span>
:::

:::{div}
:class: gs-exr-har
:::

:::{div}
:class: gs-exr-item
<span class="gs-exr-stk gs-exr-stk-app gs-exr-stk-three"><span style="left:0;top:0"></span><span style="left:8px;top:8px"></span><span style="left:16px;top:16px"></span></span><span class="gs-exr-cap">outputs</span>
:::
::::
:::::

What an apply does to its input is the third tier, [map properties](#bg-execution-roles-operator); how big the pieces inside it are is the [role ladder](#bg-execution-roles-ladder), rungs ⓪ to ④.

:::{table} Apply's setup: fit and plan.
:label: tbl-execution-roles-setup
| Stage | In → Out | Optimises | Tool |
|---|---|---|---|
| **apply**, setup: fit | data → $\gvect{\theta}$, stored with a trailing underscore | fit once, without races | `fit_once`, `fit(x) -> self` |
| **apply**, setup: plan | source grid, target grid → `(target, k)` | geometry once per grid pair, cached | `Reproject(engine="interp")`, the interp plans |
:::

(bg-execution-roles-combine)=
#### Combine

**Combine** undoes split. Each pixel is covered by several patches, and its value is their weighted mean, so the seams vanish. With weights that taper to zero at a patch edge,

$$ x_i = \frac{\sum_p w_i^{(p)} x_i^{(p)}}{\sum_p w_i^{(p)}} $$ (eq-execution-roles-combine)

where $p$ runs over the patches that cover pixel $i$, $x_i^{(p)}$ is patch $p$'s value there, in the field's unit, and $w_i^{(p)}$ its weight, dimensionless. An inverse-variance weight $w = 1/\sigma^2$, with $\sigma^2$ the analysis-error variance of a patch at the pixel, makes [](#eq-execution-roles-combine) the minimum-variance merge of the analyses.

(fig-execution-roles-combine)=
:::::{div}
:class: gs-figure

::::{div}
:class: gs-exr-hrow

:::{div}
:class: gs-exr-item
<span class="gs-exr-ovl"><span class="gs-exr-ov1"></span><span class="gs-exr-ov2"></span><span class="gs-exr-ov3"></span></span>{span .gs-exr-cap}`overlap: $\sum w x / \sum w$`
:::

:::{div}
:class: gs-exr-har
<span class="gs-exr-al">combine</span>
:::

:::{div}
:class: gs-exr-item
<span class="gs-exr-one">one field, no seams</span>
:::
::::
:::::

:::{table} The Combine stage.
:label: tbl-execution-roles-combine
| Stage | In → Out | Optimises | Tool |
|---|---|---|---|
| **combine** | `(patch, y, x)`, weights → `(y, x)` | no seams; streaming, bounded memory | `OverlapAdd`, `InvVarWeightedMean`, `max_in_flight` |
:::

(bg-execution-roles-keep)=
### 2.3 Act 3 · Keep: write, commit, publish

Keeping is host I/O again. **Write** lays the field into chunks that match how it will be read; **commit** makes the chunks of one run a single version, visible all at once or not at all; **publish** adds a record to a catalog, so the next run's query finds it. That closes the loop back to Find.

(fig-execution-roles-keep)=
::::{div}
:class: gs-figure

<div class="gs-exr-hrow">
<div class="gs-exr-item"><span class="gs-exr-chunks"></span><span class="gs-exr-cap">Zarr / COG chunks</span></div>
<div class="gs-exr-har"><span class="gs-exr-al">commit</span></div>
<div class="gs-exr-item"><span class="gs-exr-vers"><span class="gs-exr-v"></span><span class="gs-exr-vl"></span><span class="gs-exr-v"></span><span class="gs-exr-vl"></span><span class="gs-exr-v gs-exr-vnow"></span></span><span class="gs-exr-cap">v1 · v2 · v3</span></div>
<div class="gs-exr-har"><span class="gs-exr-al">publish</span></div>
<div class="gs-exr-item"><span class="gs-exr-rec"><span class="gs-name">catalog record</span><span class="gs-exr-cap">footprint, time, version</span></span><span class="gs-exr-cap">→ the next run's query</span></div>
</div>
::::

:::{table} The Keep stages.
:label: tbl-execution-roles-keep
| Stage | In → Out | Optimises | Tool |
|---|---|---|---|
| **write** | field → chunks | chunks aligned with patches and reads | `write_cog`, `WriteCOG`, Zarr |
| **commit** | chunks → version | atomic: no half-written run is ever read | `PatchJournal`; Icechunk (proposed) |
| **publish** | version → record | findable by the next query | product catalog (proposed) |
:::

:::{note}
**Orchestrate and observe.** `PatchCache` and `PatchJournal` let a killed run resume at the first unfinished patch; pipekit's `Tap`, `Snapshot` and `AssertShape` observe without changing a value. Neither has a box of its own because neither transforms data.
:::

(bg-execution-roles-operator)=
## 3 · Map properties: what an apply does to its input

Inside **apply**, every operator $f : \mathcal{X} \to \mathcal{Y}$ sits at one point on three independent axes. **Map kind** says whether information is kept (can we invert it?). **Locality** says which inputs each output reads (how can we parallelise it?). **Linearity** says whether it has an adjoint (can we take its gradient cheaply and test it?). Here $\mathcal{X}$ is the input space, $\mathcal{Y}$ the output space, and $\vect{x} \in \mathcal{X}$, $\vect{y} \in \mathcal{Y}$.

(bg-execution-roles-mapkind)=
### 3.1 Map kind: what is kept

(fig-execution-roles-mapkind)=
:::::{div}
:class: gs-figure

::::{div}
:class: gs-exr-maps

:::{div}
:class: gs-exr-mp
<span class="gs-exr-mt">bijection</span><span class="gs-exr-el" style="left:24px"></span><span class="gs-exr-el" style="left:144px"></span><span class="gs-exr-dot" style="left:56px;top:66px"></span><span class="gs-exr-dot" style="left:56px;top:101px"></span><span class="gs-exr-dot" style="left:56px;top:136px"></span><span class="gs-exr-dot" style="left:176px;top:66px"></span><span class="gs-exr-dot" style="left:176px;top:101px"></span><span class="gs-exr-dot" style="left:176px;top:136px"></span><span class="gs-exr-ma" style="left:62px;top:66px;width:106px"></span><span class="gs-exr-ma" style="left:62px;top:101px;width:106px"></span><span class="gs-exr-ma" style="left:62px;top:136px;width:106px"></span>{span .gs-exr-mq}`one-to-one, onto · $f^{-1}$ exists`
:::

:::{div}
:class: gs-exr-mp
<span class="gs-exr-mt">injection</span><span class="gs-exr-el" style="left:24px"></span><span class="gs-exr-el" style="left:144px"></span><span class="gs-exr-dot" style="left:56px;top:71px"></span><span class="gs-exr-dot" style="left:56px;top:101px"></span><span class="gs-exr-dot" style="left:56px;top:131px"></span><span class="gs-exr-dot" style="left:176px;top:56px"></span><span class="gs-exr-dot" style="left:176px;top:78px"></span><span class="gs-exr-dot" style="left:176px;top:101px"></span><span class="gs-exr-dot" style="left:176px;top:124px"></span><span class="gs-exr-dot" style="left:176px;top:146px"></span><span class="gs-exr-ma" style="left:62px;top:71px;width:107px;transform:rotate(-7.5deg)"></span><span class="gs-exr-ma" style="left:62px;top:101px;width:106px"></span><span class="gs-exr-ma" style="left:62px;top:131px;width:107px;transform:rotate(7.5deg)"></span><span class="gs-exr-ring" style="left:176px;top:78px"></span><span class="gs-exr-ring" style="left:176px;top:124px"></span><span class="gs-exr-mq">nothing lost · some outputs unhit</span>
:::

:::{div}
:class: gs-exr-mp
<span class="gs-exr-mt">surjection</span><span class="gs-exr-el" style="left:24px"></span><span class="gs-exr-el" style="left:144px"></span><span class="gs-exr-dot" style="left:56px;top:56px"></span><span class="gs-exr-dot" style="left:56px;top:78px"></span><span class="gs-exr-dot" style="left:56px;top:101px"></span><span class="gs-exr-dot" style="left:56px;top:124px"></span><span class="gs-exr-dot" style="left:56px;top:146px"></span><span class="gs-exr-dot" style="left:176px;top:71px"></span><span class="gs-exr-dot" style="left:176px;top:101px"></span><span class="gs-exr-dot" style="left:176px;top:131px"></span><span class="gs-exr-ma" style="left:62px;top:56px;width:107px;transform:rotate(7.5deg)"></span><span class="gs-exr-ma" style="left:62px;top:78px;width:106px;transform:rotate(-3.2deg)"></span><span class="gs-exr-ma" style="left:62px;top:101px;width:106px"></span><span class="gs-exr-ma" style="left:62px;top:124px;width:106px;transform:rotate(3.2deg)"></span><span class="gs-exr-ma" style="left:62px;top:146px;width:107px;transform:rotate(-7.5deg)"></span><span class="gs-exr-mq">every output hit · inputs merge</span>
:::

:::{div}
:class: gs-exr-mp
<span class="gs-exr-mt">lossy (neither)</span><span class="gs-exr-el" style="left:24px"></span><span class="gs-exr-el" style="left:144px"></span><span class="gs-exr-dot" style="left:56px;top:61px"></span><span class="gs-exr-dot" style="left:56px;top:88px"></span><span class="gs-exr-dot" style="left:56px;top:114px"></span><span class="gs-exr-dot" style="left:56px;top:141px"></span><span class="gs-exr-dot" style="left:176px;top:61px"></span><span class="gs-exr-dot" style="left:176px;top:88px"></span><span class="gs-exr-dot" style="left:176px;top:114px"></span><span class="gs-exr-dot" style="left:176px;top:141px"></span><span class="gs-exr-ma" style="left:62px;top:61px;width:106px"></span><span class="gs-exr-ma" style="left:62px;top:88px;width:107px;transform:rotate(-7deg)"></span><span class="gs-exr-ma" style="left:62px;top:114px;width:112px;transform:rotate(-19.2deg)"></span><span class="gs-exr-ma" style="left:62px;top:141px;width:106px"></span><span class="gs-exr-ring" style="left:176px;top:88px"></span><span class="gs-exr-ring" style="left:176px;top:114px"></span><span class="gs-exr-mq">merges and misses · no inverse</span>
:::
::::

:::{div}
:class: gs-figcap
Hollow rings mark outputs no input reaches. A merge (two arrows into one dot) is information lost.
:::
:::::

::::{admonition} Concept: inverses on each side
:class: tip
An injection never sends two inputs to one output, so a left inverse $g_\text{left}$ recovers the input:

$$ f(\vect{x}_1) = f(\vect{x}_2) \Rightarrow \vect{x}_1 = \vect{x}_2 $$ (eq-execution-roles-injective)

$$ g_\text{left}(f(\vect{x})) = \vect{x} $$ (eq-execution-roles-left-inverse)

where $\vect{x}_1, \vect{x}_2 \in \mathcal{X}$ are two inputs, in the unit of $\vect{x}$, and $g_\text{left} : \mathcal{Y} \to \mathcal{X}$ is the left inverse.

A surjection reaches every output, so a right inverse $g_\text{right}$ gives one preimage:

$$ f(g_\text{right}(\vect{y})) = \vect{y} $$ (eq-execution-roles-right-inverse)

where $g_\text{right} : \mathcal{Y} \to \mathcal{X}$ is the right inverse.

A bijection has both, and they are the same map $f^{-1}$. That is what a normalising flow needs, because its log density carries the Jacobian of $f$:

$$ \log p_x(\vect{x}) = \log p_z(f(\vect{x})) + \log \vert \det \mat{J}_f(\vect{x}) \vert $$ (eq-execution-roles-flow)

where $p_x$ and $p_z$ are the densities of the data and of the latent $\vect{z} = f(\vect{x})$, a scalar per point in the inverse unit of $\vect{x}$, and $\mat{J}_f = \partial f / \partial \vect{x}$ is the Jacobian of $f$.

Stack operators come in pairs where one is the other's one-sided inverse. With restriction $\mat{P}_\downarrow$ (fine to coarse) and prolongation $\mat{P}_\uparrow$ (coarse to fine),

$$ \mat{P}_\downarrow \mat{P}_\uparrow = \mat{I} $$ (eq-execution-roles-restrict)

$$ \op{select} \circ \op{embed} = \op{id} $$ (eq-execution-roles-select)

where $\mat{P}_\downarrow$ has shape (coarse, fine) and $\mat{P}_\uparrow$ (fine, coarse), both dimensionless, $\mat{I}$ is the identity on the coarse grid and $\op{id}$ the identity map.
::::

:::{table} The four map kinds, with stack examples and what each buys.
:label: tbl-execution-roles-mapkind
| Kind | Stack examples | What it buys |
|---|---|---|
| bijection | standardise with fitted $\gvect{\mu}, \gvect{\sigma}$; a flow layer; a change of variables | exact inverse; density transform |
| injection | `embed`, `pad`, prolongation $\mat{P}_\uparrow$, `stack` | a left inverse (`select`, crop, $\mat{P}_\downarrow$) |
| surjection | `select`, `crop`, restriction $\mat{P}_\downarrow$, $\mat{H}\vect{x}$, a band mean | a right inverse; the reason DA is ill-posed |
| lossy | thresholds, masks with a fill, clipping, a quantiser | nothing to undo; keep it last or log what it drops |
:::

:::{admonition} Running example
:class: seealso
$\mat{H}\vect{x}$ sends 57 600 state entries to the window's few thousand altimetry values: a surjection. Many states give the same observations, which is exactly why a prior is needed.
:::

(bg-execution-roles-locality)=
### 3.2 Locality: which inputs each output reads

Locality is the sparsity of the Jacobian. Output $y_i$ depends on input $x_j$ only when the two are within reach $r$:

$$ \frac{\partial y_i}{\partial x_j} = 0 \text{ if } d(i, j) > r $$ (eq-execution-roles-locality)

where $d(i, j)$ is the distance between the output's and the input's positions, in cells or km. Small $r$ means small halos and free parallelism; $r$ as big as the domain means one piece, or communication.

(fig-execution-roles-locality)=
:::::{div}
:class: gs-figure

::::{div}
:class: gs-exr-tiles

:::{div}
:class: gs-exr-loc
<span class="gs-exr-tile"><span class="gs-exr-out" style="left:32px;top:32px"></span></span><span class="gs-exr-tn">pointwise</span>{span .gs-exr-tq}`$r = 0$`
:::

:::{div}
:class: gs-exr-loc
<span class="gs-exr-tile"><span class="gs-exr-rd" style="left:32px;top:0;width:16px;height:80px"></span><span class="gs-exr-out" style="left:32px;top:32px"></span></span><span class="gs-exr-tn">along a dim</span>{span .gs-exr-tq}`$r = 0$ across, $\infty$ along`
:::

:::{div}
:class: gs-exr-loc
<span class="gs-exr-tile"><span class="gs-exr-rd" style="left:16px;top:16px;width:48px;height:48px"></span><span class="gs-exr-out" style="left:32px;top:32px"></span></span><span class="gs-exr-tn">stencil</span>{span .gs-exr-tq}`$r = 1$ cell`
:::

:::{div}
:class: gs-exr-loc
<span class="gs-exr-tile"><span class="gs-exr-rd" style="left:0;top:0;width:32px;height:32px"></span><span class="gs-exr-rd" style="left:48px;top:48px;width:32px;height:32px"></span><span class="gs-exr-xl" style="left:0;top:39px;width:80px;height:2px"></span><span class="gs-exr-xl" style="left:39px;top:0;width:2px;height:80px"></span></span><span class="gs-exr-tn">regrid block</span>{span .gs-exr-tq}`$r$ = coarse cell`
:::

:::{div}
:class: gs-exr-loc
<span class="gs-exr-tile"><span class="gs-exr-rd" style="left:32px;top:32px;width:32px;height:32px"></span><span class="gs-exr-obs" style="left:44px;top:51px"></span></span><span class="gs-exr-tn">gather</span><span class="gs-exr-tq">point ← 4 cells</span>
:::

:::{div}
:class: gs-exr-loc
<span class="gs-exr-tile"><span class="gs-exr-out" style="left:32px;top:32px"></span><span class="gs-exr-obs gs-exr-obs-s" style="left:36px;top:38px"></span><span class="gs-exr-obs gs-exr-obs-s" style="left:44px;top:35px"></span><span class="gs-exr-obs gs-exr-obs-s" style="left:40px;top:44px"></span></span><span class="gs-exr-tn">scatter</span><span class="gs-exr-tq">points → a cell</span>
:::

:::{div}
:class: gs-exr-loc
<span class="gs-exr-tile gs-exr-tile-all"><span class="gs-exr-out" style="left:32px;top:32px"></span></span><span class="gs-exr-tn">global</span>{span .gs-exr-tq}`$r$ = domain`
:::

:::{div}
:class: gs-exr-loc gs-exr-legend
<span class="gs-exr-lg"><span class="gs-exr-sw gs-exr-sw-out"></span>output</span><span class="gs-exr-lg"><span class="gs-exr-sw gs-exr-sw-rd"></span>inputs read</span><span class="gs-exr-lg"><span class="gs-exr-sw gs-exr-sw-obs"></span>observation</span>
:::
::::

:::{div}
:class: gs-exr-reach
{span .gs-exr-rt}`reach $r$ grows → halo grows → parallelism costs more`<span class="gs-exr-bar"></span><span class="gs-exr-rl"><span>pointwise</span><span>stencil</span><span>regrid</span><span>local solve</span><span>global</span></span><span class="gs-exr-rl"><span>vmap anything</span><span>halo, then vmap patches</span><span>one device, or exchange</span></span>
:::

:::{div}
:class: gs-exr-fnote
Locality in time follows the same pattern: a step reads its predecessor ($r = 1$ step), so time is sequential unless the frames are independent (a pointwise climatology, a per-frame $\mat{H}$).
:::
:::::

:::{table} Locality classes, an example of each, the parallel tool it calls for, and what it does to the `Coupling`.
:label: tbl-execution-roles-locality
| Locality | Example | Parallel tool | `Coupling` effect |
|---|---|---|---|
| pointwise | standardise, index, threshold | `vmap`, any chunking | keep |
| along a dim | a band mean, a vertical mode, a time mean | chunk the other dims | reduce, mix |
| stencil | gradient, Laplacian, advection | halo of $r$, then patches | keep (+ halo) |
| regrid | $\mat{P}_\downarrow$, $\mat{P}_\uparrow$, reproject | chunk the target, read the footprint | regrid |
| gather | $\mat{H}\vect{x}$: obs ← 4 cells | vmap over observations | select |
| scatter | $\mat{H}^\top\vect{y}$, binning points to cells | `segment_sum`, not a loop | expand |
| global | a Poisson solve, a full-domain EOF | one device, or MPI exchange | mix |
:::

:::{note}
**Localisation makes global local.** A full EnKF analysis is global: every cell reads every observation. A taper of cutoff $2c = 300$ km sets $r = 300$ km, so each patch reads only its halo's observations and the 300 patches run independently under `vmap`. The algorithm stops managing parallelism; split and combine do it.
:::

(bg-execution-roles-linearity)=
### 3.3 Linearity: is there an adjoint?

A linear operator $\mat{A}$ satisfies $\mat{A}(\alpha \vect{x}_1 + \beta \vect{x}_2) = \alpha \mat{A}\vect{x}_1 + \beta \mat{A}\vect{x}_2$ for scalars $\alpha, \beta$. It has an adjoint $\mat{A}^\top : \mathcal{Y} \to \mathcal{X}$, defined by the dot-product identity:

$$ \langle \mat{A}\vect{x}, \vect{y} \rangle_{\mathcal{Y}} = \langle \vect{x}, \mat{A}^\top \vect{y} \rangle_{\mathcal{X}} $$ (eq-execution-roles-adjoint)

where $\langle \cdot, \cdot \rangle_{\mathcal{X}}$ and $\langle \cdot, \cdot \rangle_{\mathcal{Y}}$ are the inner products of the input and output spaces, each a scalar. The identity is also the test: draw random $\vect{x}$, $\vect{y}$, compare both sides of [](#eq-execution-roles-adjoint), and a hand-written adjoint either matches to rounding or is wrong.

(fig-execution-roles-adjoint)=
:::::{div}
:class: gs-figure

::::{div}
:class: gs-exr-adj

:::{div}
:class: gs-exr-sp gs-exr-spx
$\mathcal{X}$ state
:::

:::{div}
:class: gs-exr-adjmid
{span .gs-exr-fw}`$\mat{A}\vect{x}$ (forward)`{span .gs-exr-bw}`$\mat{A}^\top \vect{y}$ (adjoint)`
:::

:::{div}
:class: gs-exr-sp gs-exr-spy
$\mathcal{Y}$ obs
:::
::::

:::{div}
:class: gs-exr-fnote
$\langle \mat{A}\vect{x}, \vect{y} \rangle_{\mathcal{Y}} = \langle \vect{x}, \mat{A}^\top \vect{y} \rangle_{\mathcal{X}}$ to rounding
:::
:::::

The adjoint is what makes a gradient cheap. The observation part of the 3D-Var cost and its gradient are

$$ \mathcal{J}_\text{o}(\vect{x}) = \frac{1}{2} (h(\vect{x}) - \vect{y})^\top \gmat{\Sigma}_\varepsilon^{-1} (h(\vect{x}) - \vect{y}) $$ (eq-execution-roles-cost)

$$ \nabla_{\vect{x}} \mathcal{J}_\text{o}(\vect{x}) = \mat{H}^\top \gmat{\Sigma}_\varepsilon^{-1} (h(\vect{x}) - \vect{y}) $$ (eq-execution-roles-gradient)

where $h : \mathbb{R}^{D_x} \to \mathbb{R}^{D_y}$ is the observation operator, $\mat{H} \in \mathbb{R}^{D_y \times D_x}$ its Jacobian ($h(\vect{x}) = \mat{H}\vect{x}$ when $h$ is linear), $\gmat{\Sigma}_\varepsilon \in \mathbb{R}^{D_y \times D_y}$ the observation-error covariance in m², and $\mathcal{J}_\text{o}$ a dimensionless scalar. One forward and one adjoint call give the whole gradient [](#eq-execution-roles-gradient), whatever the size of $\vect{x}$.

:::{table} The three linearity classes, with examples and what each buys.
:label: tbl-execution-roles-linearity
| Linearity | Examples | What it buys |
|---|---|---|
| linear | $\mat{H}$ as interpolation, $\mat{P}_\downarrow$, $\mat{P}_\uparrow$, a stencil, a remap plan | an adjoint, the dot-product test, CG and lineax solves |
| affine | standardise $(\vect{x} - \gvect{\mu}) / \gvect{\sigma}$, a calibration with offset | linear after removing the offset; exact inverse if every entry of $\gvect{\sigma}$ is positive |
| nonlinear | the model step, advection with WENO, a neural term | tangent-linear and adjoint by `jax.jvp`, `jax.vjp` around a state |
:::

:::{warning}
**Adjoint consistency.** If $\mat{P}_\downarrow$ is an area-weighted mean, its adjoint is not $\mat{P}_\uparrow$ as nearest-neighbour copy unless the cell areas are equal. Derive $\mat{P}_\uparrow$ as $\mat{P}_\downarrow^\top$ scaled by areas, or the multiscale gradient is wrong by the area ratio.
:::

(bg-execution-roles-axes)=
### 3.4 Ten operators on all three axes

:::{table} Ten operators of the window, each placed on the three axes.
:label: tbl-execution-roles-axes
| Operator | Map kind | Locality | Linearity |
|---|---|---|---|
| standardise (fitted $\gvect{\mu}, \gvect{\sigma}$) | bijection | pointwise | affine |
| `select` / `crop` | surjection | pointwise | linear |
| `embed` / `pad` | injection | pointwise | linear |
| gradient, Laplacian | lossy (constants vanish) | stencil | linear |
| restriction $\mat{P}_\downarrow$ | surjection | regrid | linear |
| prolongation $\mat{P}_\uparrow$ | injection | regrid | linear |
| $\mat{H}\vect{x}$, bilinear in space and time | surjection | gather | linear |
| model step $\Delta t$ | bijection (smooth flow, in practice) | stencil, $r = 1$ step | nonlinear |
| local ETKF analysis | lossy | local solve, $r = 2c$ | nonlinear |
| Poisson solve | bijection on zero-mean fields | global | linear |
:::

(bg-execution-roles-setupapply)=
### 3.5 One regrid, two contexts

Most regrids split into a setup that needs only geometry and an apply that needs only values. Take block-averaging GLORYS onto the model grid, $\mat{P}_\downarrow$:

(fig-execution-roles-regrid)=
::::::{div}
:class: gs-figure

:::::{div}
:class: gs-exr-op

:::{div}
:class: gs-exr-oph
<span class="gs-exr-pchip gs-exr-set">Setup</span><span class="gs-exr-opn gs-mono">average_plan</span><span class="gs-exr-when">once per grid pair · NumPy, float64</span>
:::

:::{div}
:class: gs-exr-iol
In
:::

:::{div}
:class: gs-exr-iorow
{span .gs-exr-ionm}`$\mathcal{G}_\text{src}, \mathcal{G}_\text{tgt}$ source and target grids`<span class="gs-exr-iosm">GLORYS 360 × 480 and model 120 × 160; transforms and CRS only</span><span class="gs-exr-iosh"><span class="gs-mono">Grid, Grid</span> · —</span>
:::

:::{div}
:class: gs-exr-oparr
↓ $w_{ik} = a_{ik} / \sum_{k'} a_{ik'}$
:::

:::{div}
:class: gs-exr-iol gs-exr-iol-set
Out · constants for every apply
:::

:::{div}
:class: gs-exr-iorow gs-exr-iorow-set
{span .gs-exr-ionm}`$\mat{W}, \mat{V}$ weights and source indices`<span class="gs-exr-iosm">9 source cells per target cell</span><span class="gs-exr-iosh"><span class="gs-mono">(target, k), (target, k)</span> · —</span>
:::

:::{div}
:class: gs-exr-opfoot
Here $a_{ik}$ is the overlap area of target cell $i$ and its $k$-th source cell. Concrete values only; cached per grid pair.
:::
:::::

:::::{div}
:class: gs-exr-op

:::{div}
:class: gs-exr-oph
<span class="gs-exr-pchip gs-exr-app">Apply</span><span class="gs-exr-opn gs-mono">average_apply</span><span class="gs-exr-when">every field, every frame · jit, vmap over time</span>
:::

:::{div}
:class: gs-exr-iol
In
:::

:::{div}
:class: gs-exr-iorow
{span .gs-exr-ionm}`$\vect{x}_\text{src}$ GLORYS field`<span class="gs-exr-iosm">one frame of SSH, T or S</span><span class="gs-exr-iosh"><span class="gs-mono">(y_s, x_s)</span> · m, °C, psu</span>
:::

:::{div}
:class: gs-exr-iol
Constants · from the setup
:::

:::{div}
:class: gs-exr-iorow
{span .gs-exr-ionm}`$\mat{W}, \mat{V}$`<span class="gs-exr-iosm">enter the trace as constants</span><span class="gs-exr-iosh"><span class="gs-mono">(target, k)</span> · —</span>
:::

:::{div}
:class: gs-exr-oparr
↓ $x_{\text{tgt},i} = \sum_k w_{ik} x_{\text{src}, V_{ik}}$
:::

:::{div}
:class: gs-exr-iol
Out
:::

:::{div}
:class: gs-exr-iorow
{span .gs-exr-ionm}`$\vect{x}_\text{tgt}$ on the model grid`<span class="gs-exr-iosm">a gather and a weighted sum: linear, regrid-local</span><span class="gs-exr-iosh"><span class="gs-mono">(y, x)</span> · as input</span>
:::

:::{div}
:class: gs-exr-opfoot
Its adjoint is the same weights scattered back with `segment_sum`. The interp plans exist today; the "average" plan is missing.
:::
:::::
::::::

Here $\mathcal{G}_\text{src}$ and $\mathcal{G}_\text{tgt}$ are the source and target grids, $\mat{W}$ and $\mat{V}$ the plan's weights (dimensionless) and source-cell indices, both (target, $k$) with $k$ indexing a target cell's source cells, $\vect{x}_\text{src}$ one GLORYS frame and $\vect{x}_\text{tgt}$ the same frame on the model grid, in the input's unit.

(bg-execution-roles-parallel)=
## 4 · Parallel tools: which tool for which piece

The parallelism context splits further, by two questions. **Scope:** where do the pieces live (one kernel, one device, several devices, processes, machines)? **Communication:** are the pieces independent, or do they exchange a halo every step? Host I/O sits in a band of its own, because waiting on a network is concurrency, not compute.

(fig-execution-roles-parallel)=
::::{div}
:class: gs-figure

<div class="gs-exr-pfig">
<div class="gs-exr-prow gs-exr-phead"><span>scope</span><span>independent</span><span>exchange per step</span></div>
<div class="gs-exr-prow gs-exr-pbox gs-exr-pjit"><span class="gs-exr-pc"><b>one kernel</b><span class="gs-exr-cap">members, patches, obs</span></span><span class="gs-exr-pc"><span class="gs-mono">vmap</span><span class="gs-exr-cap">32 × 300 in one call</span></span><span class="gs-exr-pc"><span class="gs-mono">roll / pad</span><span class="gs-exr-cap">in the stencil</span></span></div>
<div class="gs-exr-prow gs-exr-pbox gs-exr-pjit"><span class="gs-exr-pc"><b>one device</b><span class="gs-exr-cap">too big for one call</span></span><span class="gs-exr-pc"><span class="gs-mono">lax.map / scan</span><span class="gs-exr-cap">batches in sequence</span></span><span class="gs-exr-pc"><span class="gs-mono">scan</span><span class="gs-exr-cap">time steps</span></span></div>
<div class="gs-exr-prow gs-exr-pbox"><span class="gs-exr-pc"><b>several devices</b><span class="gs-exr-cap">one host</span></span><span class="gs-exr-pc"><span class="gs-mono">sharding (jit)</span><span class="gs-exr-cap">split the batch axis</span></span><span class="gs-exr-pc"><span class="gs-mono">shard_map</span><span class="gs-exr-cap">+ ppermute halos</span></span></div>
<div class="gs-exr-prow gs-exr-pbox"><span class="gs-exr-pc"><b>several processes</b><span class="gs-exr-cap">CPU-bound setup</span></span><span class="gs-exr-pc"><span class="gs-mono">ProcessMap (spawn)</span><span class="gs-exr-cap">plans, GDAL, decoding</span></span><span class="gs-exr-pc"><span class="gs-mono">mpi4jax</span><span class="gs-exr-cap">rank per subdomain</span></span></div>
<div class="gs-exr-prow gs-exr-pbox"><span class="gs-exr-pc"><b>several machines</b><span class="gs-exr-cap">many windows, years</span></span><span class="gs-exr-pc"><span class="gs-mono">dask / map_blocks</span><span class="gs-exr-cap">one jitted apply per chunk</span></span><span class="gs-exr-pc"><span class="gs-mono">MPI</span><span class="gs-exr-cap">jax.distributed</span></span></div>
<div class="gs-exr-pio"><b>host I/O concurrency</b><span>ThreadMap · AsyncMap · obstore range reads · prefetch</span><span class="gs-exr-cap">waits on the network, so threads and async beat processes</span></div>
</div>

:::{div}
:class: gs-figcap
All rows are parallelism, so all are violet. The two outlined in bold run inside one `jit` and need no code beyond the apply; the rows below add workers or devices. The right column needs the halo exchange that locality $r$ implies. The blue band is host I/O.
:::
::::

:::{table} Five rules for running pieces in parallel.
:label: tbl-execution-roles-rules
| Rule | Why |
|---|---|
| Never fork after JAX starts | JAX's threads do not survive `fork`; use `spawn`, or start workers before importing JAX. |
| Budget threads | BLAS × workers × XLA threads oversubscribes the CPU; set one per worker. |
| One accelerator per process | two processes on one GPU fight over its memory. |
| Random keys by `fold_in` | `fold_in(key, patch_id)` gives each piece the same draw on every rerun and every layout. |
| Ship the setup, not the recipe | send workers the built plan; rebuilding it in each worker repeats the setup once per worker. |
:::

(bg-execution-roles-ladder)=
## 5 · The role ladder: how big a piece is

The three tiers say where code runs, which job it does and what map it is; they don't say how big a piece is. The [role ladder](#bg-role-ladder) does, from a ⓪ structure to a ⑥ recipe, and on this page "role" means a rung and nothing else. It meets the tiers at fixed places ([the ladder and the other axes](#bg-role-ladder-tiers)): rungs ⓪ to ④ are the compiled region, where functions and Modules trace under one `jit`; a ⑤ step is where a carrier is unwrapped and rewrapped; every pipeline stage is a ⑤ step, the stage chain is a ⑥ recipe, and setup, beside the ladder, builds the ③ models' state. The [ocean example's ladder](#fig-bg-role-ladder-ocean-ladder) draws this window's pieces on every rung, coloured by the context they run in.

(bg-execution-roles-together)=
## 6 · Everything in one pipeline

The running example, tagged by context and rung. The state $\vect{x}$ has $D_x$ entries, the ensemble $N_{\mathcal{E}}$ members, $\vect{y}$ holds the window's observations, $\mat{H}$ is the observation operator built from the plan $\mat{W}_H, \mat{V}_H$, $\gmat{\Sigma}_\varepsilon$ the observation-error covariance, $\rho$ the localisation taper and $\mat{P}_\downarrow$ the block average to the coarse grid.

```{code-block} python
:caption: The window tagged by execution context, stage and rung, from the catalog query to the committed analysis.
:label: code-execution-roles-window
# Shapes: N_row = 120, N_col = 160 cells; 3 fields; N_ℰ = 32 members;
#         D_y observations; N_patch = 300 patches; N_frame = 240 frames
# Units:  SSH m, T °C, S psu; distances km; time s

# ── host I/O · catalog, save · ① primitives, ② strategy ──
# today (geocatalog)
# rows = {files : footprint ∩ window ≠ ∅}
# → (file,) table
rows = geocatalog.query(index, window)
# today (geocatalog)
# → local paths
paths = geocatalog.stage(rows, LocalCache(root), parallel=8)

# ── setup · Apply's plans · builds ③ models (NumPy, float64)
# proposed (average plan)
# w_ik = a_ik / ∑_k' a_ik'
# (y_s, x_s) grid, (y, x) grid → (target, 9) weights, indices
glorys_plan = average_plan(glorys_grid, model_grid)
# today* (geoops)
# y_o ≈ ∑ w x at the 4 cells and 2 hours around each obs
# (obs, 2) positions → (obs, 8) weights, indices
obs_plan = interp_plan(model_grid, obs_lonlat, obs_time)

# ── parallelism · split · ② strategy SphericalCap ───────
# today (geopatcher)
# halo = 2c, the taper cutoff
# (member, field, y, x) → (patch, member, field, y_p, x_p)
patches = batch_split(background_ensemble, SphericalCap(cutoff_km=300))

# ── apply · apply · ④ algorithm under jit(vmap) ─────────
# user
# x̄_t|t = μ_x + X̃ Wₐ (y − H μ_x), with Σ_ε⁻¹ tapered by ρ
# map the patch axis only; every patch gets all D_y observations, and ρ zeroes
# those beyond the cutoff from its centre
# (patch, member, field, y_p, x_p), (obs, 8), (obs,) → (patch, member, field, y_p, x_p)
analysis = jax.jit(jax.vmap(local_etkf, in_axes=(0, None, None)))(
    patches, obs_plan, obs_values
)

# ── parallelism · combine ────────────────────────────────
# today (geopatcher)
# x_i = ∑ₚ w_i⁽ᵖ⁾ x_i⁽ᵖ⁾ / ∑ₚ w_i⁽ᵖ⁾
# (patch, member, field, y_p, x_p) → (member, field, y, x)
analysis_field = combine(analysis, OverlapAdd(taper="cosine"))

# ── apply · multiscale · ④ algorithm over a ③ plan ──────
# proposed (average plan)
# x_c = P↓ x
# (member, field, 120, 160) → (member, field, 30, 40)
coarse = jax.vmap(average_apply, in_axes=(0, None))(analysis_field, coarse_plan)

# ── host I/O · write, commit · ① primitive ──────────────
# today (geocloud)
# (field, y, x) → COG
geocloud.cog.write_cog(analysis_mean, out_uri)
# proposed (Icechunk)
# chunks → one version
session.commit("window 2026-11, local ETKF")
```

Read down the comments: the section headers name the execution context, the stage and the rung, the `today`/`proposed` markers are the status, and every line between them is one stage. The two lines that do science, `local_etkf` and `average_apply`, are the only ④ algorithms and the only ones under `jit`; wrapped in a ⑤ step each, and chained, they would make the ⑥ recipe `DACycle`.

:::{note}
**Named axes would make the mapping explicit.** `jax.vmap` maps by position, so the call above needs `in_axes=(0, None, None)` to keep the observations whole; the default would have zipped 300 patches with $D_y$ observations. With coordax `Field`s (a [candidate carrier](#bg-carrier-arrays-coordax), not pinned), the patch axis is named and the others are untagged: `cx.cmap(local_etkf)(patches.untag("member", "field", "y_p", "x_p"), obs_plan, obs_values)` maps over `patch` only, because plain arrays have no named axes and go to every call whole. Each call sees one patch and every observation, and `.tag("member", "field", "y_p", "x_p")` names the result's other axes again.
:::

:::{warning}
**Watch out: padding waste.** 300 patches of an 8 × 8 core with a 300 km halo read many more cells than they write. If the halo is wider than the core, most of each patch's FLOPs are spent on cells another patch owns; widen the core until the halo is less than about half the patch.
:::

:::{warning}
**Watch out: GEBCO is a nested grid.** GEBCO's 7 200 × 9 600 cells nest exactly 60 × 60 into each model cell, so a general plan would hold 3 600 taps per cell, 69.12 million weights. When grids nest exactly, restriction is a reshape and a mean, with no plan at all.
:::

:::{warning}
**Watch out: fork after JAX.** A `ProcessMap` started after the first `jax` import with the default `fork` hangs or crashes on the first device call. Build plans in `spawn` workers, or before JAX starts.
:::

(bg-execution-roles-numbers)=
## 7 · Numbers for the running example

::::{admonition} Units check: does the window's run close in time?
:class: note
With $N_\text{step}$ model steps of $\Delta t$ in the window, $T_\text{win}$ its length and one frame saved every 80 steps:

| Expression | Reading |
|---|---|
| $T_\text{win} = N_\text{step} \Delta t$ | steps · s = s → 19 200 × 45 = 864 000 s |
| $T_\text{win} / 86\ 400$ | s / (s d⁻¹) = d → 10 d |
| $N_\text{step} / 80$ | steps / (steps per frame) = frames → 240 |
| $80 \Delta t$ | ✓ 3 600 s: one frame per hour, 240 frames in 10 days |
::::

:::{table} The window's sizes, by execution context and stage.
:label: tbl-execution-roles-numbers
| Context · stage | Quantity | Value | Unit |
|---|---|---:|---|
| host I/O · stream | GLORYS, 3 fields × 360 × 480 float32, per frame | 2.07 | MB |
| host I/O · save | GEBCO, 7 200 × 9 600 int16, once | 138 | MB |
| setup · plan, for apply | GLORYS → model, taps per cell | 9 | — |
| setup · plan, for apply | GEBCO → model, taps per cell (avoid: reshape-mean) | 3 600 | — |
| apply · state | 3 × 122 × 162 entries with the ghost ring | 59 292 | values |
| apply · ensemble | 57 600 × 32 float32 (no ghosts) | 7.37 | MB |
| parallel · split | patches, each one 32 × 32 eigen-decomposition | 300 | solves |
| parallel · split | per-cell local analysis instead (one per cell) | 19 200 | solves |
| apply · multiscale | coarse grid 30 × 40 | 1 200 | cells |
:::

:::{admonition} Sources and status
:class: dropdown
From the artifact "Roles in the GeoStack" (updated 24 November 2026), which drew on GeoStack's execution-strategy design doc. Its facts cite no issues or pull requests. The artifact read its names in geotoolz at `a8b2f17` (geocatalog, geocloud, geopatcher, geoops `Coupling`, `Reproject`, the interp plans), gridax `main` and pipekit at `fdc9fd1` (`ThreadMap`, `ProcessMap`, `AsyncMap`, `Tap`); its `today` markers were checked by name in those repos, and they were not checked again against the pins for this page. The "average" plan and Icechunk commits are proposed. Two parts were changed on the way in: the artifact's role-ladder section is cut to one paragraph, since the [role ladder](#bg-role-ladder) and its [ocean example](#bg-role-ladder-ocean) hold it in full, and its twelve pipeline stages in seven phases are replaced by the ten stages in three acts of [the geo pipeline page](#bg-geo-pipeline), keeping what each stage optimises and its context. The North Atlantic numbers are illustrative but consistent: every value on this page is computed from the fact sheet at the top. The page has no notebook behind it.
:::
