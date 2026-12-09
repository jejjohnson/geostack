---
title: "From archive to analysis-ready data: the tutorial map"
subtitle: "GeoStack · library tutorials · 8 December 2026"
short_title: "Archive to analysis-ready data"
description: "The tutorials that take data from an archive to an analysis-ready field, built on one idea, a pipeline of operators along the data levels L0 to L5: 115 notebooks from pipekit-ops and pipekit-array (the operator and arrays by dim name), a raster track (geotoolz-array, -ops, -patcher, -products, -catalog, -cloud) and an xarray track (xrtoolz-ops, xrtoolz-products), with the level transition each part teaches, what is owned elsewhere and what is missing."
label: "tutorials-data"
date: "2026-12-08"
keywords: ["tutorials", "curriculum", "master list", "data levels", "pipekit", "geotoolz", "xrtoolz", "GeoArray", "operators", "named arrays", "raster", "xarray", "catalogue", "patching", "overlap-add", "satellite products", "cloud storage", "remote sensing"]
---

+++ {"part": "abstract"}

This page teaches how data gets from an archive to a field that is ready to analyse, and it is organised by the data levels L0 to L5: each transition (calibrate and geolocate, retrieve, grid, map, derive) is one composition of operators, and the page orders its parts so that a reader meets the operator first, the raster track next and the xarray track last.
pipekit-ops and pipekit-array are the base: the operator and its composition, and arrays by dim name.
geotoolz and xrtoolz build every step of the path (find, fetch, read, tile, operate, stitch, write, score) on them.
pipekit-ops owns 15 notebooks, pipekit-array 9, geotoolz-array 8, geotoolz-ops 25, geotoolz-patcher 15, geotoolz-products 7, geotoolz-catalog 7, geotoolz-cloud 3, xrtoolz-ops 23 and xrtoolz-products 3, 115 in all.
Training, evaluation, the model registry and the JAX bridge of pipekit are on [the experiments page](#tutorials-exp), and the assimilation cycles of pipekit-cycle are on [the variational page](#tutorials-var-pipekit-cycle).
The retrievals, the formulas behind the operators and the applied case studies are owned elsewhere, and the features the docs list as proposed are listed as missing.

+++

The curriculum was checked against geotoolz's `origin/main` at `d66f306` and pipekit's `origin/main` at `974bcf6` (both 6 December 2026): the `__all__` of each package's `__init__.py` and of its submodules, the class and function docstrings, the READMEs, `docs/capabilities.md` of geotoolz (the generated index of the six raster-side packages), the concepts pages, the how-tos, the recipes, the quickstarts, the tutorials and the notebooks.
Neither workspace has a master list in the research notebook, so the IDs column is `—` throughout.

Status marks (port, new, exists, missing; `(part)` means a source covers only part of the row) are defined on [the map](#library-tutorials).
The source codes on this page are by folder of each workspace's docs.
For geotoolz they are A for `docs/array/`, O for `docs/operators/`, P for `docs/patcher/`, D for `docs/products/`, C for `docs/catalog/`, S for `docs/cloud/`, X for `docs/xarray/`, and R for the research notebook's `projects/geostack/notebooks/` at `c0eff9f`.
For pipekit they are T for `docs/tutorials/`, Q for `docs/quickstart/`, and the Parts of pipekit-ops and pipekit-array also cite guide pages.
G is the guide pages of either workspace (for pipekit `docs/guides/` and the top-level `concepts.md`, `core-tour.md`, `tour-array.md`, `patterns.md` and `guards.md`; for geotoolz `geostack.md`, `index.md`, `capabilities.md` and `agents.md`), and the row names the file.
The R notebooks predate `GeoArray` and wrap scenes as georeader's `GeoTensor`, and they use names that have since been renamed or removed (`SpatialJitteredStride`, now `JitteredStride`, and `MaskFromSCL`), so every port from R is a rewrite on the current names.

Ownership notes.

- The pipekit workspace has seven packages and an umbrella: the `pipekit` distribution installs them and holds no code. Since 0.2.0 the core is `pipekit_ops`, so the `pipekit.Sequential` named on the variational and filtering pages is `pipekit_ops.Sequential`.
- The geotoolz workspace has ten distributions and eight import names: geotoolz-array is `geoarray`, geotoolz-ops is `geoops`, geotoolz-patcher is `geopatcher`, geotoolz-products is `geoproducts`, geotoolz-catalog is `geocatalog`, geotoolz-cloud is `geocloud`, xrtoolz-ops is `xrops` and xrtoolz-products is `xrproducts`. The `geotoolz` and `xrtoolz` distributions are umbrellas that install a family and hold no code, so they have no series.
- Every operator of `geoops` and `xrops` is a `pipekit_ops.Operator`, and `geoops` re-exports pipekit's composition (`Sequential`, `Graph`, `Branch`, `Fanout`, `Switch`, `Tap`, `Snapshot`, `ShapeTrace`). Composition, plumbing, maps, configuration and state are taught once, by pipekit-ops, and linked from the geotoolz series, never retaught.
- geotoolz owns the carrier, the reading and the engineering, not the formulas. Geometry and SAR physics come from radiomax, interpolation plans and filters from functax, skill scores, spectra and budgets from diagnostix, and grid operators from gridax; a tutorial here shows the operator and links the library that derives the formula.
- The plume and matched-filter operators that once lived in `geoops` moved out: the matched filter and SBMP are `radtrax.geo`, and the plume operators are `plumax.geo`. They are not taught here.
- pipekit owns the loops and the seams, not the algorithms; a pipekit tutorial uses a few lines of toy code in place of a filterax analysis step, a plumax forward model or a sampler.
- Older xarray notebooks that the xrtoolz-ops rows draw on import `xrtoolz` paths that have since been removed: the notes under xrtoolz-ops Parts 4, 6, 8 and 10 name ten of them (the geotoolz draft counted eleven), and each is rewritten on the current names and on synthetic fields. The CMEMS product tours stay in the research notebook.
- Applied case studies of one dataset (a CMEMS product tour, GLORYS against DUACS, a Gulf Stream validation, the deployment shapes of R `07_deployment_shapes`) belong to the research notebook. The notebooks here use toy, synthetic or subsampled data.

(tutorials-data-frame)=
## From a search to a written product, level by level

Raw telemetry becomes an analysis-ready field in a chain of transitions between data levels, and each transition is a composition of operators,

$$
y_{n+1} = \mathcal{T}_{n \to n+1}(y_n) \text{ with } \mathcal{T}_{n \to n+1} = o_K \circ \ldots \circ o_2 \circ o_1
$$ (eq-data-levels)

where $y_n$ is the data at level $n$ of L0 to L5 (counts, calibrated radiances, retrieved variables on the sensor's grid, a gridded field, a complete field with its uncertainty, derived events and totals), $\mathcal{T}_{n \to n+1}$ the transition, and $o_k: \mathcal{X}_{k-1} \to \mathcal{X}_k$ the $k$-th of $K$ steps, an operator on a carrier $\mathcal{X}_k$.
The composition is the whole pipekit idea.
An operator is a step with one method, `_apply(carrier) -> carrier`, and a pipeline is their composition,

$$
p = o_K \circ \ldots \circ o_2 \circ o_1
$$ (eq-data-composition)

where $p: \mathcal{X}_0 \to \mathcal{X}_K$ is an operator too.
A step that remembers where it is between calls (a time step, a patch counter, a resumable run) takes a second form,

$$
(x_t, s_t) = o(x_{t-1}, s_{t-1})
$$ (eq-data-stateful)

where $x_t$ is the carrier after call $t$ and $s_t$ a `CarryState`.
Every step records its class and its arguments, so a pipeline has a content hash $h(p) = \mathrm{SHA256}(\mathrm{json}(s_p))$ over its state $s_p$ written with sorted keys, and two pipelines share $h$ exactly when they are configured the same.
pipekit-ops teaches that contract on toy carriers, and pipekit-array changes only the carrier, to arrays whose dims have names, on any backend.

A geotoolz pipeline answers one request, a region on a grid over a time interval, and its steps run in a fixed order,

$$
p_g = \mathcal{W} \circ \mathcal{M} \circ \mathrm{map}(o) \circ \mathcal{S} \circ \mathcal{L}_g \circ \mathcal{Q}_g
$$ (eq-data-pipeline)

where $g$ is a `GeoSlice` (bounds, time interval, resolution and CRS), $\mathcal{Q}_g$ the catalogue query that returns the files meeting $g$, $\mathcal{L}_g$ the read that loads them onto $g$'s grid as a `GeoArray`, $\mathcal{S}$ the patcher's split of the scene $x$ into patches $P_k x$, $\mathrm{map}(o)$ an operator applied to every patch, $\mathcal{M}$ the merge back onto the scene's grid, and $\mathcal{W}$ the write to a file or a store.
Every factor is a pipekit operator, so $p_g$ is one `Sequential` of {eq}`eq-data-composition`, and its content hash names the whole request.
The merge is a weighted overlap-add,

$$
\hat{y}(\vect{s}) = \frac{\sum_{k=1}^{K} w_k(\vect{s}) y_k(\vect{s})}{\sum_{k=1}^{K} w_k(\vect{s})}
$$ (eq-data-overlap-add)

where $\vect{s}$ is a pixel of the scene, $y_k = o(P_k x)$ the output of patch $k$ of $K$, and $w_k$ its window (a boxcar, a Hann or a Tukey taper), zero outside the patch.
The patched pipeline equals the whole-scene pipeline only if the overlap of neighbouring patches covers what the operator reads beyond each output pixel,

$$
\ell - t \ge 2 r(o)
$$ (eq-data-reach)

where $\ell$ is the patch size and $t$ the stride along one axis, so $\ell - t$ is the overlap, and $r(o)$ the reach of $o$ in pixels.
Reaches add along a chain, $r(o_2 \circ o_1) = r(o_1) + r(o_2)$, a step fitted over the whole scene has no finite reach, and `ApplyToChips` warns with `PatchReachWarning` when {eq}`eq-data-reach` fails; the check is necessary, not sufficient.
Each package supplies the operators of one factor of {eq}`eq-data-pipeline`, so each series changes one thing in it.

| Step | What changes | Examples | Owner |
| --- | --- | --- | --- |
| A step is an operator | one `_apply`, any carrier | `Operator`, `Sequential`, `Graph`, `Map` | pipekit-ops Parts 0–3 |
| A step carries state | (x, s) in, (x, s) out | `StatefulOperator`, `CarryState`, `EveryN`, `Stop` | pipekit-ops Part 4 |
| The carrier has named dims | arrays by dim name, any backend | `DimArray`, `Reduce`, `KernelOp`, `Estimator` | pipekit-array Parts 0–3 |
| Find | the rows that meet $g$ | `GeoSlice`, `query`, `from_stac_search`, `matchup` | geotoolz-catalog Parts 0–2 |
| Fetch | bytes from any store | `get_obstore`, `CogSource`, `localize` | geotoolz-cloud Part 0 |
| Read | a product onto a grid | `ProductReader`, `goes.Reader`, `sentinel1.read_grd` | geotoolz-products Parts 0–2 |
| Carry | values with their grid | `GeoArray`, `GeoSwath`, `GeoPoints` | geotoolz-array Parts 0–2 |
| Operate | one step on a scene | `NDVI`, `MaskClouds`, `Reproject` | geotoolz-ops Parts 0–10 |
| Split and stitch | patches and their merge | `SpatialPatcher`, `OverlapAdd`, `ApplyToChips` | geotoolz-patcher Parts 0–6, geotoolz-ops Part 11 |
| Write | a file or a store | `WriteCOG`, `WriteZarr`, `write_cog` | geotoolz-ops Part 0, geotoolz-cloud Part 0 |
| Cross | raster to xarray and back | `to_xarray`, `from_xarray`, `lift` | geotoolz-array Part 3, xrtoolz-ops Part 10 |
| Operate on fields | anomalies, calculus, regridding | `RemoveClimatology`, `GeostrophicVelocities` | xrtoolz-ops Parts 0–7 |
| Score | a field against a reference | `RMSE`, `PSDScore`, `CRPS` | xrtoolz-ops Parts 8–9 |
| Read archives | gridded products by name | `load_cmems`, `open_tropomi_ch4_l2` | xrtoolz-products Part 0 |

The carrier splits the geotoolz packages into two tracks, and the switch sits where the data levels say it does.

| | Raster track | xarray track |
| --- | --- | --- |
| Carrier | `GeoArray`, `GeoSwath`, `GeoPoints` | `xr.DataArray`, `xr.Dataset`, `xr.DataTree` |
| Grid | a `Grid`: transform and CRS | coordinates by name |
| Levels | L0 to L2 | L3 to L5 |
| Typical job | calibrate, mask, reproject, tile | anomalies, budgets, spectra, scores |
| Packages | geotoolz-array, -ops, -patcher, -products, -catalog, -cloud | xrtoolz-ops, xrtoolz-products |

**Why the switch is at L2 to L3.** The data-levels convention puts a retrieved variable on the sensor's own grid, with gaps, at L2, and the gridding or gap filling that puts it on a regular grid at the step from L2 to L3. Up to L2 a scene is one image with one transform and one CRS, and the work is per pixel and per patch, which a `GeoArray` carries; from L3 a field is a cube with named time, depth and ensemble dims, which xarray carries. geotoolz-array Part 3 and xrtoolz-ops Part 10 are the crossings, and geotoolz-patcher Part 1.02, geotoolz-catalog Part 2.01 and xrtoolz-ops Part 4.01 are the other hybrids, each read after both tracks' foundations.

**Which parts teach which transition.** The levels are those of the course hub's table of transitions ([the course hub's table of transitions](#tbl-course-hub-levels)), and the table below says where this page teaches each, from the kind of operation to the parts that carry it and the part of it that is owned elsewhere.

| Transition | Parts that teach it | Owned elsewhere |
| --- | --- | --- |
| L0 → L1, calibrate and geolocate | geotoolz-array Parts 0–1 (a scene's grid, a swath's own geolocation), geotoolz-ops Part 1 (counts to radiance, reflectance and brightness temperature) and Part 4 (sensor geometry before the scene is on a map), geotoolz-products Parts 0–2 (readers that calibrate) | the geometry and SAR physics, radiomax |
| L1 → L2, retrieve | geotoolz-ops Part 2 (indices), Part 3 (quality flags and masks) and Part 8 (learning on pixels) | the inversions: linear retrievals in [gaussx Part 17](#tutorials-optim-gaussx-17) and nonlinear ones on [the optimisation page](#tutorials-optim), with the forward models in `radtrax.geo` and `plumax.geo` |
| L2 → L3, grid | geotoolz-ops Part 4 (reproject, resample, mosaic) and Part 7 (composites over time), xrtoolz-ops Part 4.01 (gridding along-track data), the crossings geotoolz-array Part 3 and xrtoolz-ops Part 10 | the interpolation plans and conservative weights, functax |
| L3 → L4, map | geotoolz-ops Part 6 (restoration, filling gaps), xrtoolz-ops Part 4 (gaps and regridding) | optimal interpolation and learned mapping, vardax |
| L4 → L5, derive | xrtoolz-ops Part 2 (anomalies and extremes), Parts 5–7 (spectra, ocean and atmosphere, budgets), geotoolz-ops Part 9 (objects) | skill scores, spectra and budgets, diagnostix; extreme-value fits, xtremax |
| Around every transition | pipekit-ops and pipekit-array Parts 0–5 (the operator), geotoolz-catalog and geotoolz-cloud (find and fetch, before L0 is a file in memory), geotoolz-patcher (scale), geotoolz-ops Part 10 (display), xrtoolz-ops Part 8 (scores) and Part 9, xrtoolz-products (gridded archives by name) | |

The table follows the part descriptions of the draft lists and the hub's wording; a part teaches the operators of a transition, not the science that justifies it.

**Why the base comes first.** Every tutorial of the two tracks writes a pipeline with `|` and reads its content hash, so a reader who has written one operator, chained it, wired a graph and read the shapes before any data arrives (pipekit-ops Part 0) can follow any of them, and a reader who has met a cube by dim name (pipekit-array Part 0) meets a `GeoArray` as its georeferenced case.

**Why one series per package.** The docs have one folder per area, the subject pages and the issues name the packages (geotoolz-patcher, xrtoolz-ops), and each package changes one factor of {eq}`eq-data-pipeline`, so a series per package keeps each anchor where a reader looks for it. The geotoolz series read concept first: the carrier, the operator and the split–apply–combine before the ends of the path (reading, finding and storing), because a reader can write a pipeline on a synthetic `GeoArray` before touching a real archive.

**Where the loops went.** pipekit-train, pipekit-evaluate, pipekit-experiment and pipekit-jax are on [the experiments page](#tutorials-exp), and pipekit-cycle Parts 1–3 on [the variational page](#tutorials-var-pipekit-cycle), because they are the stateful half of {eq}`eq-data-stateful` and answer a different question: how a model is fitted, scored and stored, not how data reaches it.


(tutorials-data-pipekit-ops)=
## pipekit-ops: operators and their composition (15 notebooks)

(tutorials-data-pipekit-ops-0)=
### Part 0 · An operator and its composition (pipekit-ops)

A pipeline is built from one contract, so the part writes one step, chains steps, wires them into a graph and reads the shape of every step before any data arrives, all on toy carriers (a float, a list of scene records, an array).

**Key equations**
- One step: `_apply(self, carrier) -> carrier`, the map $o_k: \mathcal{X}_{k-1} \to \mathcal{X}_k$ of {eq}`eq-data-composition`
- A chain: `o_1 | o_2 | o_3` is the `Sequential` $o_3 \circ o_2 \circ o_1$, and is itself an operator
- A graph: calling an operator on an `Input` builds a `Node`, and `Graph(inputs=..., outputs=...)` returns a dict of named outputs
- Shapes without data: $\sigma_K(\ldots \sigma_2(\sigma_1(\sigma_0)))$, with $\sigma_k$ the `compute_output_signature` of step $k$ and $\sigma_0$ the input `Signature`

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | One step: an `Operator` and its config | — | exists G `concepts.md` | `_apply`, `get_config`, a carrier the framework never inspects |
| 01 | Chains: the pipe, `Sequential` and the toolz functions | — | exists (part) G `core-tour.md` | `Sequential`, `pipe`, `compose`, `compose_left`, `juxt` |
| 02 | Graphs: named inputs, fan-out and fan-in | — | exists (part) T `anomaly-graph.md` | `Graph`, `Input`, `Node`, `Fanout` |
| 03 | Shapes before data | — | exists G `concepts.md`, Q `quickstart-ops.md` | `Signature`, `compute_output_signature`, `AssertSignature`, `summary` |

**Note on 01.** The toolz functions are there for readers who think in toolz; G `background/toolz.md` says why operators are classes, and the notebook links to it rather than repeating it.

(tutorials-data-pipekit-ops-1)=
### Part 1 · Plumbing, control, checks and observers (pipekit-ops)

Most of a real pipeline is not the science step but what surrounds it: reshaping the dicts between steps, deciding, recovering from a failure, checking an input and looking at what flows, and each of these is an operator that round-trips, so none needs a `Lambda`.

**Key equations**
- Plumbing: `Get`, `Pick`, `Merge`, `Filter`, `GroupBy` and the rest each replace a `Lambda` with an operator whose config is JSON
- A loop with a bound: `Until(op, pred, max_iter)` applies $x \leftarrow o(x)$ until $\mathrm{pred}(x)$ holds, at most $m$ times
- A fallback chain: `Coalesce` returns the first source output $o_j(x)$ that satisfies `is_ok`, and `Try` runs the fallback on a caught exception
- Checks: an `Assert*` operator raises `QCError` on failure, and `Quarantine` logs and returns a sentinel instead

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Dict and list plumbing without a `Lambda` | — | exists (part) G `core-tour.md` | `Get`, `GetIn`, `Pick`, `Merge`, `Filter`, `GroupBy`, `SortBy` |
| 01 | Decisions and failures inside a pipeline | — | exists (part) T `etl-regions.md`, T `anomaly-graph.md` | `Branch`, `Switch`, `When`, `Try`, `Coalesce`, `Retry`, `Timeout`, `RateLimit`, `Until` |
| 02 | Checks that fail loudly, or set inputs aside | — | exists (part) T `etl-regions.md` | `AssertThat`, `AssertShape`, `AssertDType`, `Quarantine`, `QCError` |
| 03 | Looking without changing the flow | — | exists (part) G `core-tour.md` | `Tap`, `Snapshot`, `ShapeTrace`, `Profile`, `Histogram`, `Log` |

(tutorials-data-pipekit-ops-2)=
### Part 2 · Many inputs: maps, executors and caches (pipekit-ops)

One operator over many items is a map, and the executor that runs it (threads, processes, an event loop, a Dask or Ray client) is chosen per deployment, not written into the operator; an expensive step called twice on the same input is a cache hit.

**Key equations**
- Map: $[o(x_1), \ldots, o(x_N)]$ in input order, on any executor, with a bounded window of items in flight
- Fold: an associative $\oplus$ over chunks, $o(x_1) \oplus \ldots \oplus o(x_N)$, reduced in parallel through `Map`
- Cache key: a hash of the input and of the inner pipeline, so a hit needs both to match

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | One operator over many items: `Map`, its executors, `Prefetch` and `Fold` | — | exists (part) T `etl-regions.md` | `Map`, `ThreadMap`, `ProcessMap`, `AsyncMap`, `BatchedMap`, `executor_scope`, `MapError`, `Failed` |
| 01 | Caches and stores | — | exists (part) T `anomaly-graph.md`, T `etl-regions.md` | `Cache`, `Memoize`, `Store`, `MemoryStore`, `DirectoryStore`, `store_scope` |

(tutorials-data-pipekit-ops-3)=
### Part 3 · Configuration is data (pipekit-ops)

Every operator records its class and arguments, so a pipeline is written as JSON, rebuilt from it and named by its hash, which is the key of a cache, an orchestrator task and a registered model; a pipeline from someone else is rebuilt from registered classes only.

**Key equations**
- Content hash: $h(p) = \mathrm{SHA256}(\mathrm{json}(s_p))$, with $s_p$ each step's class, module and arguments, nested operators as their own records
- Round trip: `loads(dumps(p))` rebuilds $p$ with the same $h(p)$, and an operator holding a closure sets `forbid_in_yaml` and refuses the rebuild
- Sandboxed load: `loads_sandboxed` builds only classes registered with `register`, and checks every class before building any

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | A pipeline as JSON, and its content hash | — | exists G `concepts.md`, Q `quickstart-ops.md` | `dumps`, `loads`, `pipeline_hash`, `forbid_in_yaml`, `assert_round_trip` |
| 01 | Pipelines from users, and pipelines from older versions | — | exists (part) G `patterns.md` (pattern 9) | `loads_sandboxed`, `register`, `allowed`, `from_state_sandboxed`, `upgrade_state` |

**Note on 00.** `assert_round_trip` lives in `pipekit_ops.testing`, imported on its own; the notebook ends with it as the check a library runs on every operator it ships.

(tutorials-data-pipekit-ops-4)=
### Part 4 · State carried across calls (pipekit-ops)

A step that remembers where it is takes and returns a carry state, which is what lets a run that stops resume where it stopped; the schedules and stop signals of the same module decide when a loop acts and when it ends, and every loop of the workspace (cycles, training, sweeps) reads them.

**Key equations**
- Stateful step: $(x_t, s_t) = o(x_{t-1}, s_{t-1})$, {eq}`eq-data-stateful`, with $s_t$ a `CarryState`
- Schedules: `EveryN(n)` is due on every $n$-th call, `EveryInterval` when `key(x)` passes a multiple of an interval, and `AnyOf`, `AllOf` combine them
- Early end: an operator that raises `Stop` ends the loop around it, and `Deadline` and `StopOnSignal` raise it after a time or a signal

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | State across calls: carry states, schedules and stops | — | new | `StatefulOperator`, `CarryState`, `EveryN`, `EveryInterval`, `EveryWallSeconds`, `AnyOf`, `AllOf`, `Deadline`, `StopOnSignal`, `Stop` |

(tutorials-data-pipekit-ops-5)=
### Part 5 · Carriers, backends and jit (pipekit-ops)

pipekit-ops reaches a carrier's named dims and its array backend without importing its library, through an adapter registered once, and it can report, on request, every step that moves data between NumPy and JAX and every step that cannot run under `jax.jit`.

**Key equations**
- Adapter contract: a `NamedArrayAdapter` gives a carrier's dims, raw data, labels, `isel`, `rewrap` and `Signature`
- Guard: `guard("warn")` gives a `BackendWarning` for each move between NumPy and JAX, naming the step, and `guard("raise")` a `BackendError` at the first
- Jit report: `jit_report(p)` lists each step of $p$ in the order it runs and whether it runs under `jax.jit`

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | A carrier of your own: named-array adapters | — | new | `NamedArrayAdapter`, `LabelledAdapter`, `register_adapter`, `register_lazy_adapter`, `get_adapter`, `signature_of` |
| 01 | Where data moves: backends, guards and the jit report | — | exists G `guards.md` | `backend_of`, `to_backend`, `guard`, `report_move`, `jit_report`, `is_traced` |

**Note on 00.** The two model protocols of the core, `Predictor` and `FittableTransformer`, close the notebook: they are how a pipeline accepts a scikit-learn-style model without importing its library, the same structural idea as the adapters.

**Links out (pipekit-ops)**
- pipekit-array Part 0 ([below](#tutorials-data-pipekit-array-0)), for operators on arrays by dim name, the most common carrier.
- geotoolz-ops Part 0 ([below](#tutorials-data-geotoolz-ops-0)), for the geospatial operators (readers, patchers, band maths) written on this contract.

(tutorials-data-pipekit-array)=
## pipekit-array: arrays by dim name, on any backend (9 notebooks)

(tutorials-data-pipekit-array-0)=
### Part 0 · Arrays by dim name (pipekit-array)

An Earth-observation cube has axes with meanings (time, band, row, column), and naming them makes a formula independent of their order; each dim function has an operator twin with a JSON config, so a formula on a cube is also a pipeline step, and the same chain runs on NumPy, JAX, xarray and under `jit`.

**Key equations**
- A formula by label: $v_{t,i,j} = (x_{t,\mathrm{B08},i,j} - x_{t,\mathrm{B04},i,j}) / (x_{t,\mathrm{B08},i,j} + x_{t,\mathrm{B04},i,j} + \epsilon)$, the NDVI, the same for any order of the dims
- Reduce over named dims: $m_{t,b} = \frac{1}{Y X} \sum_{i} \sum_{j} x_{t,b,i,j}$
- Coarsen by $K$: $s_{q,b,i,j} = \frac{1}{K} \sum_{k=0}^{K-1} x_{Kq+k,b,i,j}$, and a difference along a dim, $\Delta s_{q} = s_{q+1} - s_{q}$
- Contraction over a named dim: `dot` gives $\sum_{d} a_{\ldots d} b_{\ldots d}$, the dim $d$ named rather than placed

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | A cube by dim name: `DimArray` and the core functions | — | exists Q `quickstart-array.md` | `DimArray`, `isel`, `sel`, `reduce`, `transpose`, `rename`, a band by its label |
| 01 | Windows, shifts and algebra along a dim | — | exists (part) G `tour-array.md` | `window`, `coarsen`, `diff`, `shift`, `roll`, `cumreduce`, `quantile`, `dot`, `where` |
| 02 | The operator twins: one chain on NumPy, JAX, xarray and under `jit` | — | exists Q `quickstart-array.md` | `Coarsen`, `Diff`, `Reduce`, `from_xarray`, `summary` before data |

**Note on 02.** `pipekit_array.Reduce` reduces over named dims and `pipekit_ops.Reduce` is a left fold over a list; the notebook imports both packages under their own names, as the quickstart does.

(tutorials-data-pipekit-array-1)=
### Part 1 · Formulas on plain arrays (pipekit-array)

A formula library (geophysix, radiomax, diagnostix) has no dims to name but wants one function for every array library, so the `arrays` area finds the namespace of a call, puts numbers on the inputs' device and fills the gaps of the standard: indexed updates, loops, and safe versions of functions whose gradient is infinite somewhere.

**Key equations**
- Dispatch: `xp = array_namespace(x)`, then `xp.mean`, `xp.stack` and the rest, so the result stays on the input's backend
- Scan: $(c_k, y_k) = f(c_{k-1}, r_k)$, as `jax.lax.scan` on JAX data and a Python loop elsewhere
- Weighted mean with a validity mask: $\bar{r} = \sum_n m_n w_n r_n / \sum_n m_n w_n$
- Safe square root: $\sqrt{0} = 0$ with a zero gradient where the plain function's gradient is infinite

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | One formula for every array library | — | exists G `tour-array.md` | `floating_inputs`, `like`, `set_at`, `add_at`, `scan`, `vmap`, `safe_sqrt`, `divide_or_nan`, `weighted_mean`, `Groups` |

(tutorials-data-pipekit-array-2)=
### Part 2 · Kernels, chunks and estimators (pipekit-array)

A plain array function is wrapped once and runs on every carrier, a carrier too large for a device is cut into padded chunks along a dim so a jitted model compiles once, and a scikit-learn model sees a cube as a table of samples and gives it back as a cube.

**Key equations**
- Generalised-ufunc signature: `"(),()->()"` is element-wise and `"(c)->()"` consumes one core dim, with `core` mapping each letter to a carrier dim
- Padded batches: $N$ items in batches of $B$ give $\lceil N / B \rceil$ batches, the last padded to $B$ with a mask of the real items
- An estimator over named dims: each combination of the sample dims is a row $\vect{x} \in \mathbb{R}^{B}$, as in a PCA, $\vect{z} = \mat{W}^\top (\vect{x} - \gvect{\mu})$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | One kernel on every carrier: `KernelOp` and `elementwise` | — | exists (part) Q `quickstart-array.md` | `KernelSpec`, `KernelOp`, `elementwise`, `run_kernel` |
| 01 | Along a dim and in padded chunks | — | exists T `padded-batches.md` | `batch`, `Padded`, `ApplyAlong`, `BatchAlong`, `MapOver` |
| 02 | A scikit-learn model over named dims | — | exists T `sklearn-named-dims.md` | `Estimator`, `to_rows`, `from_rows`, the five NaN policies |

**Note on 02.** The einx bridge (`pipekit_array.bridges.einx`: `rearrange`, `reduce`, `einsum`, `repeat`, `Einx`) ends the notebook as the other way to write a table from a cube, by a pattern over dim names.

(tutorials-data-pipekit-array-3)=
### Part 3 · A library on pipekit-array (pipekit-array)

A library built on pipekit-array has to know what happens when backends meet and what its own tests should check, so this part reads the join rules and then the test kit, whose checks are the numerical tests of any operator: an adjoint, a Taylor remainder, an oracle.

**Key equations**
- Dot-product test of an adjoint: $\langle \mat{H} \vect{x}, \vect{r} \rangle = \langle \vect{x}, \mat{G} \vect{r} \rangle$ on random $\vect{x}$ and $\vect{r}$, with $\mat{G}$ the claimed adjoint
- Taylor test: $\Vert f(\vect{x} + \epsilon \vect{v}) - f(\vect{x}) - \epsilon \mat{J} \vect{v} \Vert$ falls as $\epsilon^2$ along a direction $\vect{v}$
- Oracle check: $\vert a - e \vert \le \mathrm{atol} + \mathrm{rtol} \vert e \vert$ for the actual $a$ and the expected $e$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Carriers and backends: what joins, what moves, what stays lazy | — | exists G `guides/carriers-and-backends.md` | NumPy joins JAX, NaN as the caller's choice, dask stays lazy, PyTorch needs `compat` |
| 01 | The test kit of a library on pipekit-array | — | exists G `guides/library-on-pipekit-array.md` | `assert_backends_agree`, `assert_traces`, `check_kernel_op`, `check_adapter`, `assert_adjoint`, `assert_taylor`, `assert_matches_oracle` |

**Links out (pipekit-array)**
- pipekit-ops Part 5.00 (above), for the adapter a carrier of your own registers.
- pipekit-jax Part 0.01 ([the experiments page](#tutorials-exp-pipekit-jax-0)), for `to_jax`, which turns a `KernelOp` holding arrays into one whose arrays are pytree leaves.
- geotoolz-patcher Part 0 ([below](#tutorials-data-geotoolz-patcher-0)), for cutting a georeferenced scene into patches before Part 2.01.
- gridax ([the PDE page](#tutorials-pde)), geophysix and radiomax (no numbered series yet), formula libraries built on the `arrays` area of Part 1.

(tutorials-data-geotoolz-array)=
## geotoolz-array: values carried with their grid (8 notebooks)

(tutorials-data-geotoolz-array-0)=
### Part 0 · A scene is an array on a grid (geotoolz-array)

A `GeoArray` is an array whose last two dims are `y` and `x` together with a `Grid` that maps a pixel index to a map coordinate in a CRS, so the geolocation travels with the values through every operator that reads one and returns one.
Extra leading dims are named (bands with wavelengths, times, levels, variables), selected by label rather than by position, and a window of a scene is a smaller scene with its own grid.

**Key equations**
- Pixel to map: $(x, y)^\top = \mat{A} (c, r)^\top + \vect{b}$, with $\mat{A}$ the linear part and $\vect{b}$ the origin of the affine transform, and pixel centres at $c + 1/2$ and $r + 1/2$
- Window: rows $r_0$ to $r_0 + h$ and columns $c_0$ to $c_0 + w$ keep $\mat{A}$ and move the origin to $\vect{b} + \mat{A} (c_0, r_0)^\top$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | A scene and its grid | — | exists (part) A `concepts.md` | `GeoArray`, `Grid`, `pixel_coords`, `footprint`, CRS and transform |
| 01 | Named dims and their coordinates | — | exists A `concepts.md` | `SpectralAxis`, `TimeAxis`, `VerticalAxis`, `VariableAxis`, `sel`, `isel`, `LabelError` |
| 02 | Windows, padding and joins | — | exists (part) A `concepts.md` | `crop`, `pad`, `read_window`, `write_window`, `PixelWindow`, `stack`, `concat`, `combine`, `map_over`, `valid_mask` |

(tutorials-data-geotoolz-array-1)=
### Part 1 · Swaths and points (geotoolz-array)

A swath from a polar orbiter has no single transform: each pixel carries its own latitude and longitude, and an in-situ network or a set of soundings is a list of points with no grid at all.
Both are carriers of their own, so an operator can say which geometry it accepts instead of silently resampling.

**Key equations**
- Swath: a pixel $(i, j)$ sits at $(\phi_{ij}, \lambda_{ij})$, two arrays of the swath's shape
- Points: $N$ values at $N$ locations, padded to a common length when batched

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | A swath on its own geolocation | — | exists A `notebooks/swath_averaging_kernels.ipynb` | `GeoSwath`, `SwathGrid`, `CurvilinearGrid`, `to_geoswath` |
| 01 | Scattered points | — | new | `GeoPoints`, `PointAxis`, `pad_points`, `GeoPointsAdapter` |

(tutorials-data-geotoolz-array-2)=
### Part 2 · Types that name their dims, and JAX (geotoolz-array)

The readable types (`GeoImage`, `GeoImageSeries`, `GeoPatches`) are `GeoArray`s whose dims are checked, so a signature says what a function takes and a wrong cube fails at the call.
The same carrier goes into JAX and back, and the cost of doing so is precision: a projected coordinate needs 64-bit floats.

**Key equations**
- Precision: a float32 holds about seven significant digits, so a UTM northing in metres loses sub-metre detail, which is why `to_jax` raises `X64Error` without `jax_enable_x64`

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Types that name their dims | — | exists A `concepts.md` | `GeoMap`, `GeoImage`, `GeoImageSeries`, `GeoPatches`, `GeoTracks`, `check_dims`, `DimsError`, `kind_of`, `matches` |
| 01 | Into JAX and back | — | exists A `how-to/when-to-jit.md` | `to_jax`, `to_numpy`, `X64Error`, `GeoArrayTraceError`, jit at the edge |

(tutorials-data-geotoolz-array-3)=
### Part 3 · Crossings: xarray, georeader and functax (geotoolz-array)

The first hybrid: a `GeoArray` becomes an `xr.DataArray` with a CF `spatial_ref`, a `Dataset` or a `DataTree`, a georeader object, or a functax grid, and comes back without losing its transform.
Read it after xrtoolz-ops Part 0.

**Key equations**
- Round trip: `GeoArray.from_xarray(g.to_xarray())` keeps the values, the transform and the CRS

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Crossings | — | exists (part) A `how-to/xarray.md` | `to_xarray`, `from_xarray`, `to_dataset`, `from_dataset`, `to_datatree`, `from_datatree`, `from_georeader`, `to_georeader`, `source_from_georeader`, `Grid.to_functax` |

**Links out (geotoolz-array)**
- pipekit-array Part 0 Arrays by dim name ([this page](#tutorials-data-pipekit-array-0)), for dims by name in general, of which a `GeoArray` is the georeferenced case.
- pipekit-ops Part 5 Carriers, backends and jit ([this page](#tutorials-data-pipekit-ops-5)), for the adapters that let an operator accept a carrier.
- functax Part 3 Geometry ([the discretisation page](#tutorials-disc-functax-3)), for the grids that `Grid.to_functax` returns.

(tutorials-data-geotoolz-ops)=
## geotoolz-ops: operators on a scene (25 notebooks)

(tutorials-data-geotoolz-ops-0)=
### Part 0 · An operator on a scene (geotoolz-ops)

A `geoops` operator takes a `GeoArray` and returns one, so a chain of them is a pipekit `Sequential` whose carrier keeps its grid at every step.
Sources and sinks are operators too, a pipeline can join scenes only if their grids match, and an operator of your own needs one `_apply` and a fill-value policy.

**Key equations**
- Normalised difference: $\mathrm{ND}(a, b) = (a - b) / (a + b + \epsilon)$, and NDVI is $\mathrm{ND}(\mathrm{NIR}, \mathrm{red})$
- Grid match: two carriers join only if their transforms, CRS and shapes agree, else `GridMismatchError`

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | One step on a scene | — | exists (part) O `concepts.md`, O `notebooks/operators_lake_tahoe.ipynb`; port R `03_operators_lake_tahoe` | `DNToReflectance`, `NDVI`, `wrap_like`, `resolve_band` |
| 01 | Several carriers in one graph | — | exists (part) O `how-to/branching-pipelines.md` | `ApplyMask`, `CombineMasks`, `dNBR`, `require_grid_match`, `GridMismatchError` |
| 02 | Sources and sinks | — | exists (part) O `io.md` | `ReadWindow`, `ReadBounds`, `ReadToCRS`, `LoadFromSTAC`, `ReadNetCDF`, `WriteCOG`, `WriteGeoTIFF`, `WriteZarr`, `SourceOperator`, `SinkOperator` |
| 03 | An operator of your own | — | exists O `how-to/define-an-operator.md` | `Operator`, `wrap_filled`, `restore_fill`, `forbid_in_yaml`, `check_operator` |

**Note on 01.** R `01_composition_core` and `02_pipeline_idioms` teach pipekit's names (`Sequential`, `Graph`, `Branch`) on scenes; they port to pipekit-ops, and this notebook keeps only the grid checks that a multi-input graph needs.

(tutorials-data-geotoolz-ops-1)=
### Part 1 · Radiometry (geotoolz-ops)

A sensor records counts; calibration turns them into radiance, the Sun's geometry and distance turn radiance into reflectance, and the thermal bands give brightness temperature.
A dark-object subtraction is the simplest atmospheric correction and the first a reader should distrust.

**Key equations**
- Reflectance: $\rho = \pi L d^2 / (E_{\mathrm{sun}} \cos\theta_z)$, with $L$ the radiance, $d$ the Earth–Sun distance in AU, $E_{\mathrm{sun}}$ the band's solar irradiance and $\theta_z$ the solar zenith angle
- Brightness temperature: $T = K_2 / \ln(K_1 / L + 1)$, with the band constants $K_1$ and $K_2$
- DOS1: subtract the dark object, the 1st percentile of each band by default, and clip at zero

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | From counts to reflectance | — | new | `DNToRadiance`, `RadianceToDN`, `RadianceToReflectance`, `ReflectanceToRadiance`, `EarthSunDistanceCorrection`, `ComputeSZA`, `IntegratedIrradiance` |
| 01 | Brightness temperature and a first atmospheric correction | — | new | `BTFromRadiance`, `DOS1`, `SimpleAtmosphericCorrection`, `ToFloat32` |

(tutorials-data-geotoolz-ops-2)=
### Part 2 · Bands and spectral indices (geotoolz-ops)

A spectral index is a formula on named bands, and the band names resolve per sensor, so one `NDVI` runs on Sentinel-2 and Landsat alike.
For an imaging spectrometer the spectrum itself is the object: its continuum is removed, its bands are binned or smoothed, and it is convolved to a multispectral sensor's response functions.

**Key equations**
- Burn severity: $\mathrm{dNBR} = \mathrm{NBR}_{\mathrm{pre}} - \mathrm{NBR}_{\mathrm{post}}$, with $\mathrm{NBR} = \mathrm{ND}(\mathrm{NIR}, \mathrm{SWIR})$
- Kernel NDVI: $\mathrm{kNDVI} = \tanh(\mathrm{NDVI}^2)$
- Band from a spectrum: $L_k = \int L(\lambda) R_k(\lambda) \mathrm{d}\lambda / \int R_k(\lambda) \mathrm{d}\lambda$, with $R_k$ a Gaussian response of band $k$'s centre and width

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Bands and normalised differences | — | exists (part) O `notebooks/operators_lake_tahoe.ipynb`; port R `04_image_processing_caldor` | `SelectBands`, `StackBands`, `SplitBands`, `BandMath`, `NormalizedDifference`, `NBR`, `dNBR`, `kNDVI`, `AppendIndex` |
| 01 | Spectra: continuum, binning and response functions | — | new | `ContinuumRemoval`, `SpectralBinning`, `SpectralSmoothing`, `ApplySRF`, `BandRatio` |

(tutorials-data-geotoolz-ops-3)=
### Part 3 · Quality flags and masks (geotoolz-ops)

Every product ships a quality layer whose bits say cloud, shadow, water or saturated, and a mask is the first operator of almost every pipeline.
Masks also come from geometry (a polygon, a box, the land) and from terrain, and they combine, grow and clean like any other raster.

**Key equations**
- A flag at bit $b$ of the quality word $q$ is set when `(q >> b) & 1` is one; a multi-bit field reads its bits as an integer class
- Combination: a pixel is kept when no mask in the union flags it

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Decoding quality bits | — | exists (part) O `notebooks/operators_lake_tahoe.ipynb` | `DecodeBitmask`, `mask_from_qa_bits`, `S2SCL`, `SCL`, `S2QA60`, `LandsatQA_PIXEL`, `MaskClouds`, `MaskNoData`, `SENSOR_QA_REGISTRY` |
| 01 | Masks from geometry and terrain | — | exists (part) O `concepts.md` | `PolygonMask`, `BBoxMask`, `LandMask`, `SlopeMask`, `InvertMask`, `DilateMask`, `BufferMask`, `CleanMask`, `CombineMasks` |

(tutorials-data-geotoolz-ops-4)=
### Part 4 · Geometry: onto a new grid (geotoolz-ops)

Two scenes compare only on one grid, so reprojection and resampling come before any joint analysis, and a mosaic is many scenes onto one grid.
The same plans move values between rasters, swaths and points, and sensor geometry (bow-tie, parallax, the antimeridian, a radar's slant range) is corrected before the scene is on a map at all.

**Key equations**
- A move onto a grid is a sparse plan $\vect{y} = \mat{H} \vect{x}$ from source pixels to target cells, built once by `coordinate_plan` and applied to every band
- Radar terrain flattening: $\gamma^0_T = \mat{H}(\beta^0 \odot \mat{H}^\top \vect{n} \oslash \mat{H}^\top \vect{w})$ with $\vect{w} = \vect{a} \odot \cos\theta_{\mathrm{loc}} \oslash A_\beta$, where $\mat{H}$ maps the radar grid to the DEM cells, $\vect{n}$ is each facet's footprint in radar pixels, $\vect{a}$ the facet areas, $\theta_{\mathrm{loc}}$ the local incidence angle and $A_\beta$ the radar pixel's area
- Heights: ellipsoidal $h = H + N$, the orthometric height plus the geoid undulation

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Reproject and resample | — | new | `Reproject`, `ReprojectLike`, `Resample`, `ResampleLike`, `Resize`, `CropToBounds`, `CropTo`, `PadTo` |
| 01 | Mosaics, rasters and vectors | — | new | `Mosaic`, `Rasterize`, `RasterizeLike`, `Vectorize`, `Tile`, `Stitch`, `SlidingWindow` |
| 02 | Between rasters, swaths and points | — | new | `InterpAt`, `interp_at`, `coordinate_plan`, `RasterToPoints`, `PointsToRaster`, `SwathToGrid`, `RasterToRasterLike` |
| 03 | Sensor geometry and radar terrain correction | — | exists (part) O `how-to/sar-terrain-correction.md` | `Georeference`, `BowtieCorrection`, `GeostationaryParallaxCorrect`, `AntimeridianSplit`, `TerrainCorrect`, `ToEllipsoidal` |

**Note on 03.** The radar geometry (zero-Doppler coordinates, facet areas, shadow and layover profiles) is radiomax's; the notebook calls `TerrainCorrect` on a small synthetic DEM and links radiomax for the derivation.

(tutorials-data-geotoolz-ops-5)=
### Part 5 · Derivatives that respect masks (geotoolz-ops)

A gradient next to a coast or a cloud reads a masked cell and is lost, so the mask-aware difference keeps, per pixel, the widest stencil that fits on valid data and falls back to one-sided and lower-order stencils at the edge.

**Key equations**
- Centred difference: $\partial_x f \approx (f_{i+1} - f_{i-1}) / (2 \Delta x)$ in the interior, forward or backward where a neighbour is masked, one order less accurate there
- NaN is the support detector: a stencil that reads a masked cell returns NaN, and the first finite stencil wins

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Gradients next to gaps | — | new | `Gradient2D`, `Laplacian2D`, `Divergence2D`, `Curl2D`, `Gradient3D`, `adaptive_difference`, `difference_coeffs`, `nonuniform_coeffs` |

(tutorials-data-geotoolz-ops-6)=
### Part 6 · Restoration: denoise and fill (geotoolz-ops)

Radar speckle, detector stripes and sensor noise are removed before any index is trusted, and gaps from clouds or bad lines are filled before a gradient or a spectrum is taken.

**Key equations**
- Lee filter: $\hat{x} = \bar{z} + k (z - \bar{z})$ with $k = \sigma_x^2 / (\sigma_x^2 + C_u^2 \bar{z}^2)$ and $\sigma_x^2 = \max((\sigma_z^2 - C_u^2 \bar{z}^2) / (1 + C_u^2), 0)$, from the local mean $\bar{z}$, the local variance $\sigma_z^2$ and the speckle's coefficient of variation $C_u$
- Inverse-distance fill: $\hat{p} = \sum_i w_i x_i / \sum_i w_i$ with $w_i = 1 / \max(d_i, \epsilon)^{q}$ over the finite neighbours within a radius, $q = 2$ and a radius of 5 pixels by default

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Denoise, despeckle and destripe | — | new | `GaussianDenoise`, `MedianDenoise`, `BilateralDenoise`, `NLMeans`, `DespeckleLee`, `DespeckleFrost`, `DestripeColumn`, `MomentMatching`, `MNF`, `DenoisePCA` |
| 01 | Fill gaps and replace outliers | — | new | `GapFillNearest`, `GapFillIDW`, `GapFillLaplacian`, `GapFillInpaintBiharmonic`, `OutlierMask`, `ReplaceOutliers` |

(tutorials-data-geotoolz-ops-7)=
### Part 7 · Composites over time (geotoolz-ops)

A cloud-free view of a region is assembled from many dates by choosing, per pixel, the best observation, and the best-available-pixel composite makes "best" a weighted sum of criteria (day of year, distance to cloud, view angle).

**Key equations**
- Score: $S_t(\vect{s}) = \sum_k w_k s_{t,k}(\vect{s})$, criteria $s_{t,k}$ in $[0, 1]$ and weights $w_k$
- Composite: $y(\vect{s}) = x_{t^\star}(\vect{s})$ with $t^\star = \arg\max_t S_t(\vect{s})$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Best-available-pixel composites | — | new | `MedianComposite`, `CloudFreeComposite`, `MaxNDVIComposite`, `MinCloudComposite`, `BAPComposite`, `bap_scores`, `doy_score`, `reduce`, `argreduce`, `StackMatched`, `BlendMatched` |

(tutorials-data-geotoolz-ops-8)=
### Part 8 · Learning on pixels (geotoolz-ops)

A scene is a table of samples once its pixels are rows and its bands are columns, so scalers, clustering, anomaly detection and any scikit-learn estimator run on it and the result goes back onto the grid.
Training patches are augmented with flips, rotations and simulated clouds, haze and speckle.

**Key equations**
- Per-band scaling: $z_b = (x_b - \mu_b) / \sigma_b$, with $\mu_b$ and $\sigma_b$ fitted on one scene and applied to others
- Samples: a $(C, H, W)$ cube is a $(HW, C)$ table, and a fitted map goes back to $(C', H, W)$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Scalers fitted on a scene | — | exists O `normalization.md` | `StandardScaler`, `RobustScaler`, `MinMaxScaler`, `PerBandStats`, `fit`, `transform`, `inverse`, `HistogramMatch` |
| 01 | Estimators over pixels | — | new | `SklearnOp`, `GeoArrayEstimator`, `PixelwisePCA`, `PixelwiseKMeans`, `PixelwiseIsolationForest`, `ModelOp`, `cube_to_samples`, `CHWtoHWC` |
| 02 | Augmentation for training patches | — | port R `06_ml_patches_augment` | `augment.Compose`, `RandomFlip`, `RandomRotate90`, `RandomCrop`, `SimulatedClouds`, `AtmosphericHaze`, `SpeckleNoise`, `CutMix` |

(tutorials-data-geotoolz-ops-9)=
### Part 9 · Image analysis: edges, segments and objects (geotoolz-ops)

A burn scar, a field or a plume is an object, found by edges, thresholds or segmentation and then measured in map units rather than pixels.

**Key equations**
- Otsu's threshold maximises the between-class variance $\omega_0 \omega_1 (\mu_0 - \mu_1)^2$ over the threshold
- Area in map units: the pixel count times the area of one pixel of the grid

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Edges, blobs, thresholds and segments | — | new | `Canny`, `StructureTensor`, `BlobLoG`, `PeakLocalMax`, `Threshold`, `otsu_threshold`, `SLIC`, `Felzenszwalb`, `Watershed` |
| 01 | Objects and their measures | — | new | `LabelConnectedComponents`, `RegionProps`, `regionprops_to_crs_units`, `FindContours`, `SkeletonLength`, `MaskNMS`, `MergeNearbyInstances` |

(tutorials-data-geotoolz-ops-10)=
### Part 10 · Display (geotoolz-ops)

A picture of a scene is a choice of bands, a stretch and a colour map, and the choices are operators so a figure is reproducible from the pipeline's hash.

**Key equations**
- Percentile stretch: $(x - p_{\mathrm{lo}}) / (p_{\mathrm{hi}} - p_{\mathrm{lo}})$, clipped to $[0, 1]$
- Gamma: $\mathrm{clip}(x, 0, 1)^{1/\gamma}$ on values normalised to $[0, 1]$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Colour composites and hillshades | — | new | `TrueColor`, `FalseColor`, `SWIRComposite`, `RGBRecipe`, `PercentileClip`, `StretchToUint8`, `ApplyColormap`, `Hillshade`, `Overlay` |

(tutorials-data-geotoolz-ops-11)=
### Part 11 · Coupling and reach (geotoolz-ops)

Whether a pipeline can be patched at all depends on how far each operator looks: a per-pixel step has reach zero, a filter its half-width, and a step fitted over the whole scene couples every pixel.
This part measures the reach that {eq}`eq-data-reach` needs and ends where geotoolz-patcher begins.

**Key equations**
- Reach along a chain: $r(o_2 \circ o_1) = r(o_1) + r(o_2)$, and no finite reach for a global step
- Measured coupling: perturb one pixel and record which outputs change

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | How far does an operator look? | — | exists O `concepts.md` | `Coupling`, `reach_of`, `measure_coupling`, `measure_frames`, `assert_coupling`, `Measured` |

**Links out (geotoolz-ops)**
- pipekit-ops Parts 0 to 3 ([this page](#tutorials-data-pipekit-ops-0)), for `Sequential`, `Graph`, `Branch`, `Tap`, the JSON state and the hash that every notebook here uses without teaching.
- pipekit-array Part 2 Kernels, chunks and estimators ([this page](#tutorials-data-pipekit-array-2)), for `Estimator`, the stack's one scikit-learn bridge, which `GeoArrayEstimator` wraps.
- functax Part 4 Interpolation plans ([the discretisation page](#tutorials-disc-functax-4)) and Part 5 Scattered data ([the discretisation page](#tutorials-disc-functax-5)), for the plans behind `interp_at`, `coordinate_plan` and `GapFillIDW`.
- functax Part 10 Filters ([the discretisation page](#tutorials-disc-functax-10)), for masked smoothing as normalised convolution.
- radiomax (no numbered series yet), for the Sun, Earth–Sun and SAR geometry that Parts 1 and 4.03 call; radtrax (`radtrax.geo`) and plumax (`plumax.geo`), for the matched filter, SBMP and plume operators that left `geoops`.

(tutorials-data-geotoolz-patcher)=
## geotoolz-patcher: split, apply, combine (15 notebooks)

(tutorials-data-geotoolz-patcher-0)=
### Part 0 · Split, apply, combine (geotoolz-patcher)

A scene too large for memory, or a model trained on small chips, is cut into patches by a geometry and a sampler, processed patch by patch, and merged back by {eq}`eq-data-overlap-add`.
The window decides how seams are hidden, and `ApplyToChips` turns any `geoops` operator into a patched one and checks its reach.

**Key equations**
- Merge: {eq}`eq-data-overlap-add`, with the weight sum stored beside the output so a streaming merge normalises at the end
- Reach check: {eq}`eq-data-reach`, warned per axis by `PatchReachWarning`

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Patches and their merge | — | exists P `concepts.md`, P `quickstart.md` | `SpatialPatcher`, `RasterField`, `Patch`, `Rectangular`, `RegularStride`, `OverlapAdd`, `split`, `merge`, `merge_to_field`, `with_data` |
| 01 | Windows that hide the seams | — | exists (part) P `notebooks/patcher_lake_tahoe.ipynb`; port R `patching/01_intro` | `Boxcar`, `Hann`, `Tukey`, `Gaussian`, `TriangularWindow`, `Custom` |
| 02 | An operator over every patch | — | exists O `patch_ops.md`; port R `05_patching_grids` | `GridSampler`, `ApplyToChips`, `MergePatches`, `PatchReachWarning`, `axis_envelope`, `from_config` |

(tutorials-data-geotoolz-patcher-1)=
### Part 1 · Samplers, geometries and fields (geotoolz-patcher)

A patch need not be a rectangle on a regular stride: it can be a jittered or random anchor, a disk of neighbours on a graph, a cap on the sphere or a polygon, and the field it is cut from can be an xarray cube, a dask array, a vector table or a raster reprojected on the fly.
Notebook 02 is a hybrid with the xarray track.

**Key equations**
- Anchors: a regular stride $t$ gives $\lfloor (N - \ell) / t \rfloor + 1$ patches along an axis of length $N$, a jittered stride perturbs each anchor, and Poisson-disk sampling keeps anchors at least a radius apart

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Samplers | — | port R `patching/03_sampling` | `RegularStride`, `JitteredStride`, `Random`, `PoissonDisk`, `Explicit`, `ExplicitCoords`, `AlongTrack` |
| 01 | Geometries beyond the rectangle | — | port R `patching/02_geometries` | `KNNGraph`, `RadiusGraph`, `SphericalCap`, `PolygonIntersection`, `ByIndex`, `PointDomain`, `VectorDomain` |
| 02 | Fields: xarray, dask, vectors and reprojection | — | port R `patching/04_backends`; exists (part) P `recipes/mixed-crs.md`, P `recipes/xarray-nd-patching.md` | `XarrayField`, `RioXarrayField`, `DaskField`, `GeoPandasField`, `XvecField`, `ReprojectingRasterField`, `GridDomain`, `RasterDomain` |

(tutorials-data-geotoolz-patcher-2)=
### Part 2 · Aggregations (geotoolz-patcher)

The merge is a choice: a mean for regression, a vote for classes, an inverse-variance mean when each patch reports its uncertainty, and a one-pass statistic when the whole scene is only ever seen patch by patch.

**Key equations**
- Inverse-variance mean: $\mu = \sum_i w_i \mu_i \sigma_i^{-2} / \sum_i w_i \sigma_i^{-2}$ and $\sigma^2 = 1 / \sum_i w_i \sigma_i^{-2}$
- One pass: a mean and a variance updated per patch, so the scene's statistics need no second read

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Merging overlaps | — | new | `Mean`, `Sum`, `Variance`, `Max`, `HardVote`, `SoftVote`, `InvVarWeightedMean`, `Median`, `Mode`, `Learned` |
| 01 | Statistics over a whole scene in one pass | — | exists P `recipes/global-statistics.md` | `MeanStd`, `MinMax`, `ApproxQuantile`, `Reservoir`, `StreamingHistogram` |

(tutorials-data-geotoolz-patcher-3)=
### Part 3 · Time (geotoolz-patcher)

A forecast or a change detector needs patches in time: a lookback of past frames, a horizon of future ones, several scales at once, and a stencil of offsets that must land on the time coordinate exactly.

**Key equations**
- Exponential decay window: $w[k] = \exp(-k / \tau)$ for the frame $k$ steps back
- A stencil fits when every offset divided by the coordinate's step is an integer

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Temporal and spatio-temporal patchers | — | exists P `recipes/temporal-patching.md`; port R `patching/05_time` | `TemporalPatcher`, `FixedLookback`, `LookbackHorizon`, `MultiScale`, `PhaseWindow`, `ExponentialDecay`, `Fold`, `Forecast`, `SpatioTemporalPatcher` |
| 01 | Stencils in time | — | exists P `recipes/temporal-stencils.md` | `TimeStencil`, `Stencil`, `StencilGeometry`, `StencilSampler`, `valid_origin_points`, `coord_step`, `exact_quotient` |

(tutorials-data-geotoolz-patcher-4)=
### Part 4 · Several sources at one anchor (geotoolz-patcher)

A model that reads a satellite image, a DEM and a reanalysis field needs one patch from each at the same place and time, on their own grids.

**Key equations**
- One anchor, many fields: each source is cut at the same map location, so the patches cover the same ground at different resolutions

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Matched patches | — | new | `MatchedField`, `MatchedSpatialPatcher`, `MatchedPatch`, `MatchedTemporalPatcher` |

(tutorials-data-geotoolz-patcher-5)=
### Part 5 · Long runs (geotoolz-patcher)

An output larger than memory is merged into a zarr store or a COG one patch at a time, and a run over a continent prefetches, caches, survives a failed patch and resumes from a journal.

**Key equations**
- Streaming merge: the numerator and the weight sum of {eq}`eq-data-overlap-add` are accumulated on disk and divided once at the end, so only one patch and one store block are in memory

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Streaming overlap-add | — | exists P `recipes/streaming-overlap-add.md`; port R `patching/06_streaming` | `OverlapAdd(streaming=True)`, a zarr target, `writer="cog"`, hierarchical patching |
| 01 | Prefetch, cache, errors and resume | — | exists (part) P `patching/async-prefetch.md`, P `recipes/patch-cache.md`, P `recipes/on-error-policies.md`, P `recipes/journal-and-resume.md` | `asplit`, `AsyncSpatialPatcher`, `prefetch_iterable`, `CogField`, `PatchCache`, `OnErrorPolicy`, `PatchErrorRecord`, `PatchJournal`, `PatcherHook`, `parallel_map`, `to_dask_bag` |

(tutorials-data-geotoolz-patcher-6)=
### Part 6 · Patches for learning (geotoolz-patcher)

Patches become batches for a vectorised model and datasets for a training loop, with stratified or balanced sampling when the classes are rare.

**Key equations**
- Batch: $B$ patches of one shape stack to $(B, C, \ell, \ell)$ and unstack to patches with their anchors

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Batches of patches for vmap | — | exists P `recipes/xarray-nd-patching.md`; port R `patching/recipes/jax_vmap` | `IndexedPatchView`, `batch_split`, `PatchBatch`, `unbatch`, `stack_patches` |
| 01 | Datasets for training | — | exists (part) O `patch_ops.md`; port R `patching/recipes/torch_dataset` | `StratifiedSample`, `BalancedSampler`, `XarrayWindowDataset`, `BlockBatches` |

**Note on 01.** R `patching/recipes/grain` belongs to pipekit-train Part 1, which teaches Grain as a data source; this notebook stops at the dataset object.

**Links out (geotoolz-patcher)**
- pipekit-ops Part 2 Maps, executors and caches ([this page](#tutorials-data-pipekit-ops-2)), for the executors behind `parallel_map` and for caching in general.
- pipekit-array Part 2 Kernels, chunks and estimators ([this page](#tutorials-data-pipekit-array-2)), for padded batches of ragged inputs.
- pipekit-train Part 1 Training data and its hash ([the experiments page](#tutorials-exp-pipekit-train-1)), for the training loop that consumes `XarrayWindowDataset`.
- gauss_flows Part 12 ([the Gaussianisation page](#tutorials-gauss-gauss_flows-12)), whose patch-wise rows use this overlap-add.

(tutorials-data-geotoolz-products)=
## geotoolz-products: product readers (7 notebooks)

(tutorials-data-geotoolz-products-0)=
### Part 0 · A reader is a raster source (geotoolz-products)

A product reader knows a product's file layout, bands and calibration, and returns a `GeoArray` for a window or for bounds, so every reader plugs into the same pipelines.
Recipes (a true-colour composite, an NDVI) are operators shipped with the reader, and writing a reader for a new sensor is a small class on a protocol.

**Key equations**
- Read: a window in pixels or bounds in a CRS gives a `GeoArray` on the product's own grid

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Reading a window | — | exists D `concepts.md` | `RasterSource`, `AsyncRasterSource`, `ProductReader`, `toy_sensor.Reader`, `read_window`, `read_from_bounds`, `load`, `track` |
| 01 | Recipes on a product | — | exists D `concepts.md` | `stack`, `goes.recipes.TRUE_COLOR`, `goes.TrueColor`, `goes.NDVI` |
| 02 | Writing a reader | — | exists D `product-readers.md` | `toy_sensor.SwathReader`, the reader protocol |

(tutorials-data-geotoolz-products-1)=
### Part 1 · Geostationary imagers (geotoolz-products)

GOES and Himawari image a full disc every few minutes from 35 786 km, and neither has a green band, so a true-colour image needs a synthetic green.

**Key equations**
- GOES synthetic green: $0.45 C_{02} + 0.10 C_{03} + 0.45 C_{01}$
- Himawari hybrid green: $(1 - f) B_{02} + f B_{04}$ with $f = 0.07$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | GOES | — | exists D `notebooks/goes_mesoscale.ipynb`, D `goes.md` | `goes.Reader`, `goes.Calibration`, `goes.SyntheticGreen`, `goes.ParallaxCorrect`, `goes.L2Reader`, `goes.MaskClouds` |
| 01 | Himawari | — | exists D `notebooks/himawari_japan.ipynb`, D `himawari.md` | `himawari.Reader`, `himawari.HybridGreen`, `himawari.read_header`, `himawari.ParallaxCorrect`, `himawari.NaturalColor` |

(tutorials-data-geotoolz-products-2)=
### Part 2 · A plume catalogue and a radar product (geotoolz-products)

Carbon Mapper publishes methane and carbon dioxide plumes with their images, and a Sentinel-1 GRD scene is calibrated from look-up tables in its annotation.

**Key equations**
- Sentinel-1 calibration: $x = (\mathrm{DN} / A)^2$, with $A$ the table of $\beta^0$, $\sigma^0$ or $\gamma^0$ interpolated to each pixel

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Carbon Mapper plumes | — | exists D `carbonmapper.md` | `CarbonMapperConfig`, `list_plumes`, `list_sources`, `get_plume_context`, `CMPlumeImage`, `CMImageRaster`, `rasterize_sources_like` |
| 01 | Sentinel-1 GRD | — | exists D `sentinel1.md` | `sentinel1.read_grd`, `S1Annotation`, `S1Calibration`, `POLARISATIONS` |

**Note on 00.** The Carbon Mapper API needs an account; the notebook reads a few plumes and caches them, and the plume analysis itself is plumax's.

**Links out (geotoolz-products)**
- radiomax (no numbered series yet), for the geostationary view geometry behind `ParallaxCorrect` and the SAR geometry that geotoolz-ops Part 4.03 continues.

(tutorials-data-geotoolz-catalog)=
## geotoolz-catalog: an index of files (7 notebooks)

(tutorials-data-geotoolz-catalog-0)=
### Part 0 · A catalogue is an index of files (geotoolz-catalog)

A catalogue is a GeoParquet table with one row per file (footprint, time interval, CRS, path), a query is a `GeoSlice`, and a load reads the matching files onto the slice's grid.
Catalogues combine by set algebra, and vector files are catalogued like rasters.

**Key equations**
- Query: the rows $i$ whose footprint $F_i$ meets the bounds $B$ and whose interval $[t_i^0, t_i^1]$ overlaps the requested $[t^0, t^1]$
- Grid alignment: a slice is aligned when its extent divided by its resolution is an integer number of steps

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | A query is a slice on a grid | — | exists C `concepts.md`, C `how-to/grid-alignment.md` | `GeoSlice`, `grid`, `shape`, `align=`, `count_steps`, `is_grid_aligned`, `GridAlignmentWarning` |
| 01 | Build, query and load | — | exists C `quickstart.md`; port R `catalog/01_intro` | `build_raster_catalog`, `query`, `load_raster`, `load_raster_timeseries`, `to_geoparquet`, `open_catalog` |
| 02 | Set algebra and vector catalogues | — | exists (part) C `concepts.md`; port R `catalog/03_set_algebra` | `intersect`, `union`, `where`, `build_vector_catalog`, `load_vector` |

(tutorials-data-geotoolz-catalog-1)=
### Part 1 · Remote archives (geotoolz-catalog)

A catalogue is built from a STAC search, NASA's CMR or Earthdata without downloading the files, staged locally when needed, and handed to the patcher as a field; an archive too large for memory lives in DuckDB.

**Key equations**
- Staging: a remote row is fetched once and its local path replaces the URL in the catalogue

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | STAC, CMR and the patcher | — | exists C `how-to/stac-ingestion.md`, C `how-to/staging.md`, C `how-to/catalog-to-patcher.md`, C `notebooks/end_to_end_lake_tahoe.ipynb`; port R `catalog/05_patching_bridge` | `from_stac_search`, `STACSource`, `CMRSource`, `EarthAccessSource`, `CatalogBundle`, `stage`, `field_for`, `CatalogDomain` |
| 01 | Archives larger than memory | — | exists C `how-to/large-archives.md`; port R `catalog/02_backends`, R `catalog/04_duckdb` | `DuckDBGeoCatalog`, `StreamingParquetWriter`, `append_files`, `sort_geoparquet`, `sql`, `materialize`, the `geocatalog` CLI |

(tutorials-data-geotoolz-catalog-2)=
### Part 2 · Matchups and model states (geotoolz-catalog)

A validation pairs observations from two sensors, or a sensor and a model, that overlap in space and time, and a model archive is a catalogue of analyses, forecasts and ensemble members indexed by initial time and lead.
Notebook 01 is a hybrid: it loads model states as xarray.

**Key equations**
- Overlap: $\mathrm{IoU} = \lvert A \cap B \rvert / \lvert A \cup B \rvert$ for two footprints, with a time tolerance on top
- Valid time: the initial time plus the lead

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Matchups between sensors | — | exists C `how-to/matchup.md` | `matchup`, `Intersects`, `IouAtLeast`, `CentroidWithin`, `NearestInTime`, `WithinWindow`, `MatchupRow` |
| 01 | Analyses, forecasts and ensembles | — | exists C `how-to/model-states.md` | `build_state_catalog`, `build_xarray_catalog`, `load_xarray`, `forecasts`, `ensemble_at`, `latest_analysis`, `lead_window`, `load_states` |

**Links out (geotoolz-catalog)**
- pipekit-ops Part 3 Configuration is data ([this page](#tutorials-data-pipekit-ops-3)), for the hash that names a query and its pipeline.
- pipekit-cycle Part 1 Assimilation cycles ([the variational page](#tutorials-var-pipekit-cycle-1)), for the cycle that reads the model states of 2.01.

(tutorials-data-geotoolz-cloud)=
## geotoolz-cloud: one client pool for every store (3 notebooks)

(tutorials-data-geotoolz-cloud-0)=
### Part 0 · One client pool for every store (geotoolz-cloud)

S3, Google Cloud Storage, Azure and HTTP are one object-store API with credentials resolved once, cloud-optimised GeoTIFFs are read by window without downloading the file, and NetCDF and HDF are read through a local cache.

**Key equations**
- CF unpacking: $x = s q + o$ for a stored integer $q$, with the `scale_factor` $s$ and the `add_offset` $o$, and NaN where $q$ is the fill value
- A COG window reads only the tiles it intersects, at the overview level nearest the requested resolution

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Stores, keys and credentials | — | exists S `concepts.md`, S `how-to/move-files.md`, S `how-to/credentials.md`, S `notebooks/geocloud_tour.ipynb` | `get_obstore`, `object_key`, `mount`, `download`, `sync`, `sign`, `set_credentials`, `load_credentials`, `gdal_access`, `redact` |
| 01 | Cloud-optimised GeoTIFFs | — | exists S `how-to/read-cogs.md`, S `how-to/write-cogs.md` | `CogSource`, `AsyncCogReader`, `read_from_window`, `read_from_bounds`, `write_cog` |
| 02 | Caches, fsspec, NetCDF and HDF | — | exists S `how-to/cache.md`, S `how-to/fsspec.md`, S `how-to/hdf.md` | `localize`, `LocalCache`, `filesystem`, `GeoCloudFileSystem`, `read_netcdf`, `read_hdf`, `PackedVariable` |

**Links out (geotoolz-cloud)**
- pipekit-ops Part 2 Maps, executors and caches ([this page](#tutorials-data-pipekit-ops-2)), for `Store` and caches of operator outputs, which `LocalCache` complements for files.

(tutorials-data-xrtoolz-ops)=
## xrtoolz-ops: operators on xarray fields (23 notebooks)

(tutorials-data-xrtoolz-ops-0)=
### Part 0 · Operators on xarray (xrtoolz-ops)

An `xrops` operator takes a `Dataset` or a `DataArray` and returns one, dispatches over the nodes of a `DataTree`, and runs lazily on dask; it is a pipekit operator, so the same composition applies.

**Key equations**
- Tree dispatch: an operator on a `DataTree` applies to each node's dataset and keeps the tree's shape

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | An operator on a Dataset | — | exists X `notebooks/operators_pipeline_demo.ipynb`, X `notebooks/sequential_summary_demo.ipynb` | `xrops.Operator`, `RemoveMean`, `remove_mean`, `Signature`, `summary` |
| 01 | Trees, dask and packing | — | exists (part) X `dask.md` | `Augment`, `ApplyToEach`, `pack_dataset`, `unpack_dataset`, `ReduceDims`, `DataTree` dispatch |

**Note on 01.** The configurations of `Augment` and `ApplyToEach` can be read but not replayed into a constructor; the notebook says so and leaves the gap to Missing.

(tutorials-data-xrtoolz-ops-1)=
### Part 1 · Conventions, regions and masks (xrtoolz-ops)

Gridded products disagree on coordinate names, longitude ranges and time encodings, so a pipeline starts by validating and renaming to CF conventions, then subsets to a region and masks land or ocean.

**Key equations**
- Longitude wrap: add 180, take the remainder on division by 360 and subtract 180, which moves $[0, 360)$ to $[-180, 180)$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Coordinates by convention | — | new | `ValidateCoords`, `ValidateLongitude`, `ValidateTime`, `DecodeCFTime`, `RenameToCFStandardNames`, `RenameCoords`, `lon_360_to_180` |
| 01 | Regions, subsets and masks | — | new | `SubsetBBox`, `SubsetTime`, `SubsetToRegion`, `RegionSpec`, `REGIONS`, `Footprint`, `ReprojectMatch`, `utm_crs_for`, `AddLandMask`, `AddOceanMask`, `ApplyMask` |

(tutorials-data-xrtoolz-ops-2)=
### Part 2 · Climatologies, anomalies and extremes (xrtoolz-ops)

A sea-surface temperature anomaly is the field minus its climatology for that day of the year, and a heatwave is an anomaly above a threshold, so climatologies come before any extreme.

**Key equations**
- Anomaly: $x'(t) = x(t) - \bar{x}_{d(t)}$, with $\bar{x}_d$ the mean over years of group $d$ (day of year, month or season)
- Extremes: block maxima over a period, and exceedances over a threshold $u$, the samples $x - u$ for $x > u$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Climatology and anomaly | — | new | `CalculateClimatology`, `CalculateClimatologySmoothed`, `RemoveClimatology`, `AddClimatology`, `calculate_anomaly` |
| 01 | Block maxima and threshold exceedances | — | new | `block_maxima`, `block_minima`, `pot_threshold`, `pot_exceedances`, `pp_counts` |

**Note on 01.** The notebook extracts the samples; fitting a GEV or a GPD to them is xtremax's.

(tutorials-data-xrtoolz-ops-3)=
### Part 3 · Calculus on coordinates (xrtoolz-ops)

Derivatives of a gridded field take their metrics from its coordinates, metres on a projected grid and the sphere's metric on latitude and longitude, and keep NaN where the ocean meets the land.

**Key equations**
- Sphere: $\partial_x = (R \cos\phi)^{-1} \partial_\lambda$ and $\partial_y = R^{-1} \partial_\phi$, with $R$ the Earth's radius and angles in radians
- Divergence and curl: $\partial_x u + \partial_y v$ and $\partial_x v - \partial_y u$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Derivatives on coordinates | — | exists X `notebooks/xrgrad_quickstart.ipynb`, X `packages/grad.md` | `partial`, `gradient`, `divergence`, `curl`, `laplacian`, `Gradient`, `Difference`, `grid_metrics_from_coords` |

(tutorials-data-xrtoolz-ops-4)=
### Part 4 · Gaps, gridding and regridding (xrtoolz-ops)

Satellite fields have gaps, along-track altimetry is a set of points, and two products sit on different grids, so this part fills, grids and regrids.
Notebook 01 is the step from L2 to L3, the second crossing of the tracks.

**Key equations**
- Masked smoothing: $(G * (m \odot x)) / (G * m)$ for a Gaussian $G$ and a validity mask $m$, left missing where the weight is below a floor
- Conservative regridding: $y_j = \sum_i w_{ij} x_i / \sum_i w_{ij}$ with $w_{ij} = \lvert c_i \cap c_j \rvert$, the overlap of source cell $c_i$ and target cell $c_j$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Filling gaps and smoothing with masks | — | exists (part) X `notebooks/nan_aware_smoothing.ipynb` | `FillNaNLaplacian`, `FillNaNBiharmonic`, `FillNaNIDW`, `FillNaNRBF`, `FillNaNClimatology`, `FillNaNTemporal`, `GaussianSmoothMasked`, `LowpassFilter`, `fir_filter` |
| 01 | Points and tracks onto grids, grids onto tracks | — | exists (part) X `notebooks/cmems_ssh_products.ipynb`, X `notebooks/ocean_alongtrack_ssh.ipynb` | `Bin2D`, `PointsToGrid`, `IDWToGrid`, `KDEToGrid`, `GriddataToGrid`, `SampleAtPoints`, `AlongTrack`, `SpaceTimeGrid` |
| 02 | Regridding and vertical remapping | — | new | `RegridConservative`, `RegridLike`, `Coarsen`, `Refine`, `ToPressureLevels`, `ToSigma`, `ToIsopycnal`, `RemapAxis`, `ResampleTime` |

**Note on 00 and 01.** Their sources import removed `xrtoolz` paths. Notebook 00 is rewritten on the current names, and 01, whose sources read CMEMS products, on synthetic along-track samples of a known field; the product tours stay in the research notebook.

(tutorials-data-xrtoolz-ops-5)=
### Part 5 · Spectra and modes (xrtoolz-ops)

A field's power spectrum says which scales carry its energy and its slope names the cascade, a wavelet scalogram says when a period was active, and empirical orthogonal functions split a space–time field into modes.

**Key equations**
- Spectral slope: the least-squares slope $s$ of $\log P$ against $\log k$ over a band, so $P \propto k^s$
- Modes: $\mat{X} = \mat{U} \gmat{\Sigma} \mat{V}^\top$ for the anomaly matrix $\mat{X}$ of times by points, with the EOFs in $\mat{V}$ and the principal components in $\mat{U} \gmat{\Sigma}$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Spectra and wavelets | — | new | `PowerSpectrum`, `isotropic_power_spectrum`, `CrossSpectrum`, `Coherence`, `RotarySpectrum`, `fit_spectral_slope`, `WaveletScalogram`, `WaveletSignificance`, `dominant_period_map` |
| 01 | Modes: EOF, PCA, ICA, NMF and k-means | — | new | `eof`, `eof_project`, `eof_reconstruct`, `pca`, `ica`, `nmf`, `kmeans` |

(tutorials-data-xrtoolz-ops-6)=
### Part 6 · Ocean and atmosphere (xrtoolz-ops)

Sea-surface height gives geostrophic currents and eddies, temperature and salinity profiles give density and stratification, and winds and columns describe the atmosphere a retrieval looks through.

**Key equations**
- Geostrophy: $u = -(g / f) \partial_y \eta$ and $v = (g / f) \partial_x \eta$, with $f = 2 \Omega \sin\phi$
- Okubo–Weiss: $W = S_n^2 + S_s^2 - \zeta^2$, from the normal and shear strains and the relative vorticity
- Buoyancy frequency: $N^2 = -(g / \rho_0) \partial_z \rho$ with $z$ positive upward
- Column with averaging kernel: $\hat{y} = \vect{h}^\top \vect{x}_a + \sum_l h_l A_l (x_l - x_{a,l})$ over layers $l$, with the pressure weights $\vect{h}$, the kernel $A_l$ and the prior $\vect{x}_a$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Geostrophy and eddies | — | exists (part) X `notebooks/ocean_kinematics_glorys_duacs.ipynb` | `coriolis_parameter`, `Streamfunction`, `GeostrophicVelocities`, `RelativeVorticity`, `OkuboWeiss`, `StrainMagnitude`, `EddyKineticEnergy`, `CalculateSSHAlongtrack` |
| 01 | Density and stratification | — | exists (part) X `notebooks/ocean_stratification_glorys.ipynb` | `density_from_ts`, `BruntVaisalaFrequency`, `MixedLayerDepth`, `LapseRate`, `Advection`, `PotentialVorticityBarotropic` |
| 02 | Winds and columns | — | new | `WindSpeed`, `WindDirection`, `WindComponents`, `ColumnIntegral`, `PBLHeightBulkRichardson`, `DryAirColumn`, `MixingRatioToColumn`, `ApplyColumnAveragingKernel` |

**Note on 00 and 01.** Both sources import removed `xrtoolz` paths and compare GLORYS with DUACS; the notebooks are rewritten on a synthetic Gaussian eddy and a synthetic profile, and the comparison stays in the research notebook.

(tutorials-data-xrtoolz-ops-7)=
### Part 7 · Budgets (xrtoolz-ops)

A budget closes when the tendency of a quantity in a control volume equals what crosses its faces plus its sources and sinks, and the residual measures what a model or a product fails to conserve.

**Key equations**
- Residual: the tendency plus the flux divergence minus the source plus the sink, each integrated over the control volume, which is zero when the budget closes

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Control-volume budgets | — | new | `ControlVolumeIntegral`, `BoundaryFlux`, `BudgetResidual`, `VolumeBudgetResidual`, `HeatBudgetResidual`, `SaltBudgetResidual` |

(tutorials-data-xrtoolz-ops-8)=
### Part 8 · Scoring a field (xrtoolz-ops)

A reconstruction is scored by its error by region and lead time, by the scales it resolves, by its structure and its ensemble spread, and by whether it keeps the physics (geostrophic balance, no density inversions).

**Key equations**
- PSD score: $1 - \mathrm{PSD}(e) / \mathrm{PSD}(y)$ for the error $e$ against the reference $y$, and the resolved scale is the wavelength where it crosses 0.5
- Spread–skill ratio: the ensemble's standard deviation over the RMSE of its mean, one for a calibrated ensemble

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Errors by region and by lead time | — | exists (part) X `notebooks/validation_v1_scales.ipynb` | `RMSE`, `Bias`, `Correlation`, `R2Score`, `MaskedMetric`, `EvaluateByRegion`, `SkillByLeadTime`, `RegionScores` |
| 01 | Scores by scale | — | exists (part) X `notebooks/validation_v1_psd_plots.ipynb` | `PSDScore`, `psd_score`, `resolved_scale`, `FrequencyBandSkill`, `WaveletPSDScore`, `SegmentedPSDScore`, `BandLimitedRMSE` |
| 02 | Structure, ensembles and distributions | — | exists (part) X `notebooks/validation_v2_data_representation.ipynb` | `SSIM`, `GradientDifference`, `PhaseShiftError`, `CRPS`, `RankHistogram`, `SpreadSkillRatio`, `EnsembleCoverage`, `EnergyDistance`, `Wasserstein1` |
| 03 | Physical consistency and events | — | exists (part) X `notebooks/validation_v4_process.ipynb` | `GeostrophicBalanceError`, `DivergenceError`, `DensityInversionFraction`, `PVConservationError`, `MaskIoU`, `InstanceF1AtIoU`, `CentroidDisplacement`, `DieboldMariano` |

**Note on Part 8.** All four sources import removed `xrtoolz` paths; each is rewritten on a synthetic truth and a perturbed reconstruction, as the current capstone (`validation_v6_capstone.ipynb`) already is.

(tutorials-data-xrtoolz-ops-9)=
### Part 9 · Models, features and panels (xrtoolz-ops)

A trained model is an operator on a dataset, patch-wise when the domain is large, with time and position encoded as features; a validation report is a set of panels built from the scores of Part 8.

**Key equations**
- Cyclical time: each datetime component becomes a sine and a cosine, so the last day of a year sits next to the first

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Models and features on xarray | — | exists X `notebooks/inference_modelop_demo.ipynb`, X `notebooks/sklearn_patchwise_recipe.ipynb` | `ModelOp`, `SklearnModelOp`, `JaxModelOp`, `XarrayEstimator`, `TreeMode`, `FourierFeatures`, `CyclicalEncode`, `EncodeTimeCyclical` |
| 01 | Panels for a validation report | — | exists X `notebooks/validation_v6_capstone.ipynb` | `SpatialMapPanel`, `LeadTimeSkillPanel`, `PSDIsotropicScorePanel`, `HovmollerPanel`, `FacetPanel`, `EventVerificationPanel` |

**Note on 00.** Both sources import removed `xrtoolz` paths and are rewritten on the current names.

(tutorials-data-xrtoolz-ops-10)=
### Part 10 · Lifting raster operators onto a cube (xrtoolz-ops)

The last hybrid: `lift` applies a `geoops` geometry operator (`Reproject`, `Resample`, `Gradient2D`) to each item of an xarray cube along one dim, through the crossing of geotoolz-array Part 3, lazily on dask with one task per chunk.

**Key equations**
- Lift: for each item $X_t$ along the lifted dim, the output is `to_xarray` of $o$ applied to `GeoArray.from_xarray` of $X_t$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Lifting a geoops operator onto xarray | — | new | `lift`, `Lift`, `GeoArray.from_xarray`, `to_xarray` |

**Links out (xrtoolz-ops)**
- pipekit-ops Parts 0 and 5 ([this page](#tutorials-data-pipekit-ops-0), [Part 5](#tutorials-data-pipekit-ops-5)), for the operator that `xrops.Operator` extends and for backends.
- pipekit-evaluate Part 0 A score is a tagged value ([the experiments page](#tutorials-exp-pipekit-evaluate-0)), for collecting the scores of Part 8 in a report.
- diagnostix Part 0 ([the filtering page](#tutorials-filter-diagnostix-0)), for rank histograms, spread–skill and CRPS derived, which Part 8.02 calls.
- functax Part 10 Filters ([the discretisation page](#tutorials-disc-functax-10)) and Part 11 Transfer between grids ([the discretisation page](#tutorials-disc-functax-11)), for the masked filters and the conservative weights behind Part 4.
- vardax Part 4 Optimal interpolation ([the variational page](#tutorials-var-vardax-4)) and functax Part 5 ([the discretisation page](#tutorials-disc-functax-5)), for gridding along-track data by OI and kriging rather than binning.
- geonnax Part 1 ([the fields page](#tutorials-nf-geonnax-1)), for the coordinate encodings that `FourierFeatures` and `CyclicalEncode` feed.
- xtremax and gridax (no numbered series yet), for fitting the extremes of Part 2.01 and for the staggered-grid operators behind the calculus of Part 3.

(tutorials-data-xrtoolz-products)=
## xrtoolz-products: gridded archives by name (3 notebooks)

(tutorials-data-xrtoolz-products-0)=
### Part 0 · Archives and the variable registry (xrtoolz-products)

A request names a variable, a box and a time range; a registry maps the variable to each archive's own name and CF attributes, and a source (Copernicus Marine, the Climate Data Store, AEMET, a local methane L2 file) returns a validated dataset.

**Key equations**
- Quality screen: a TROPOMI pixel with `qa_value` below 0.5 is set to NaN before averaging

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | A request and the variable registry | — | exists X `packages/reader.md` | `Request`, `BBox`, `TimeRange`, `Variable`, `REGISTRY`, `resolve`, `apply_cf_attrs`, `validate_dataset`, `ValidationReport` |
| 01 | Copernicus Marine, CDS and AEMET | — | exists (part) X `packages/reader.md` | `CMEMSSource`, `load_cmems`, `CDSSource`, `load_cds`, `AemetSource`, `CATALOG`, `describe`, `CMEMSCredentials` |
| 02 | Methane L2 products | — | exists X `recipes/tropomi_ch4_screen.md`, X `recipes/methane_plume_products.md` | `open_tropomi_ch4_l2`, `LocalL2Source`, `open_emit_ch4_l2b`, `open_ghgsat_ch4_l2`, `open_av3_ch4_l2b`, `plume_outline` |

**Note on 01.** The archives need accounts; the notebook requests a small box over a few days and caches it, and the product tours of X `notebooks/cmems_oc_products.ipynb`, `cmems_sss_products.ipynb` and `cmems_sst_products.ipynb` stay in the research notebook.

**Links out (xrtoolz-products)**
- geotoolz-catalog Part 2.01 (above), for model archives indexed as catalogues rather than requested by name.
- radtrax and plumax (no numbered series yet), for retrieving and quantifying the methane that 02 only reads.

(tutorials-data-elsewhere)=
## Owned elsewhere

- **Training, evaluation, the registry and the JAX bridge** (pipekit-train, pipekit-evaluate, pipekit-experiment, pipekit-jax): on [the experiments page](#tutorials-exp). Training loops and Grain data sources are pipekit-train, and R `patching/recipes/grain` ports there.
- **Assimilation cycles and adjoint specs** (pipekit-cycle): on [the variational page](#tutorials-var-pipekit-cycle).
- **Analysis algorithms** (EnKF, ETKF, OI, 3D-Var and 4D-Var) that plug into pipekit's cycles: filterax and vardax, on [the filtering page](#tutorials-filter) and [the variational page](#tutorials-var).
- **Metrics and scores**: diagnostix and `xrops.metrics`. pipekit-evaluate wraps them in `MetricScorer` and collects them in a report.
- **Formulas behind the operators**: radiomax (solar, geostationary and SAR geometry), functax (interpolation plans, filters, conservative weights), diagnostix (skill scores, spectra, budgets, columns) and gridax (grid operators).
- **Retrievals and plume operators**: the matched filter and SBMP in `radtrax.geo`, the plume operators in `plumax.geo`.
- **Extreme-value fits**: xtremax. **Optimal interpolation**: vardax Part 4, on [the variational page](#tutorials-var-vardax-4). **Kriging**: functax Part 5, on [the discretisation page](#tutorials-disc-functax-5).
- **Window datasets of xarray cubes**: `XarrayWindowDataset` moved to geotoolz-patcher, as `geopatcher.integrations.train.XarrayWindowDataset`, and is taught there (Part 6.01).
- **Applied case studies**: the CMEMS product tours (`cmems_oc_products`, `cmems_sss_products`, `cmems_sst_products`), GLORYS against DUACS, the Gulf Stream validations and R `07_deployment_shapes` go to the research notebook.
- **Dropped**: X `notebooks/example_demo.ipynb` is a template leftover with no content of its own.
- **Guides that stay guides**: of pipekit, `getting-started.md`, `patterns.md`, `background/toolz.md` and `background/array-api.md`; of geotoolz, G `geostack.md`, `capabilities.md` and `agents.md`, P `patching.md`, `decisions.md` and `observability.md`, C `cli.md`, `vocabulary.md`, `schema-versions.md` and `logging.md`, the API pages, and the design pages, which the notebooks cite rather than repeat.

(tutorials-data-missing)=
## Missing

Reported, not written. Each is listed as proposed or not built in the workspaces' own docs.

- pipekit-ops: no automatic parallelism inside a `Sequential` or a `Graph`, and no scheduler of whole pipelines across machines (left to Dask, Ray, Beam and orchestrators by design).
- pipekit-array: the numeric QC operators (`AssertClose`, `AssertValueRange`, `AssertNoNaN`, `AssertValidFraction`), the array-aware `Histogram`, and `ModelOp`, the framework-agnostic trained-model wrapper.
- geotoolz-catalog: Icechunk collections (an `IcechunkGeoCatalog`, transactions, a product catalogue with publishing and virtual ingest), designed in C `design/icechunk-collections.md` (proposed, 5 December 2026) and tracked by geotoolz#664 to geotoolz#675; with them the commit and publish stages that the README draws dashed.
- geotoolz-patcher: no field adapter for unstructured meshes (uxarray), and hierarchical patching is a recipe in P `recipes/streaming-overlap-add.md`, not a class.
- geotoolz-ops: the learned cloud masks (CloudSEN12, OmniCloudMask, s2cloudless) are placeholders that do not run a model.
- geotoolz-products: no reader in sensor geometry for a real sensor; `toy_sensor.SwathReader` is the only swath reader.
- xrtoolz-ops: the configurations of `Augment` and `ApplyToEach` are for introspection only and cannot be replayed into a constructor.
