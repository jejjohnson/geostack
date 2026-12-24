---
title: "Design decisions and open questions"
subtitle: "Design · one register, one ID per decision, linked to the page that argues it"
short_title: Decisions
description: "Every decision and open question across the GeoStack design pages, with a unique page-prefixed ID, its status and a link to the page that sets out the options."
date: 2026-10-23
keywords:
  - decisions
  - open questions
  - design
  - register
numbering:
  heading_1: true
  heading_2: true
  figure: true
  table: true
  code: true
---

Each design page argues its own decisions, with the options and the recommendation; this page only lists them, so one ID means one question everywhere.
An ID is the page code, a hyphen and the page's own label: `OP-O8` is open question O8 on the operators page.
When a status changes, change it on the page first, then here.

| Code | Page |
| --- | --- |
| VI | [Vision](./vision.md) |
| CS | [Case studies](./case_studies.md) |
| GA | [geoarray](./geoarray.md) |
| BE | [Backends](./backends.md) |
| LL | [Labeled lane](./labeled_lane.md) |
| PK | [pipekit kernels](./pipekit_kernels.md) |
| OP | [Operators](./operators.md) |
| OC | [Operator coupling](./operator_coupling.md) |
| PL | [Package layout](./package_layout.md) |
| PD | [Products](./products.md) |
| XR | [xrops layer](./xrops_layer.md) |
| SL | [Levels across the stack](./stack_levels.md) |
| ES | [esmax](./esmax.md) |
| NF | [Neural fields](./neural_fields.md) |
| GC | [gauss_flows conditioning](./gauss_flows_conditioning.md) |
| GG | [gauss_flows Gaussians](./gauss_flows_gaussians.md) |
| GM | [gauss_flows monotone maps](./gauss_flows_monotone_maps.md) |
| GR | [gauss_flows reparametrisation](./gauss_flows_reparametrisation.md) |
| GL | [gauss_flows layout](./gauss_flows_layout.md) |
| GX | [gaussx layout](./gaussx_layout.md) |
| CM | [Courses migration](xref:geoknowledge#cm-scope) |

Statuses: **decided** (with the date), **forced** (follows from the dependency rules, no real choice), **open** (not yet decided; the page gives the recommendation and the alternative), **superseded** (replaced; the page says by what), **deferred**.
Testing gates are not listed here; each page keeps its own.

## Decide first

These change a principle or block other work.

| ID | Question | Why first |
| --- | --- | --- |
| [CS-F1](./case_studies.md) | A readable type becomes a dim signature that any carrier can match | **decided 23 Oct 2026** (geostack #74): principle 5 changed; `GeoImageSeries` is `time band y x`, `GeoMapSeries` is `time y x` |
| [CS-F2](./case_studies.md) | One L3 algorithm may take carriers from two families | changes vision principle 4 |
| [CS-F11](./case_studies.md) | Packaged pipelines are versioned and record provenance | a new principle; most of the missing pipelines page |
| [OP-O8](./operators.md) | May an L3 algorithm call another L3 algorithm inside a differentiated cost | **decided 14 Dec 2026** (geostack #79): yes; the `ForwardModel` contract stays L3 |
| [GA-Q2](./geoarray.md) / [LL-F1](./labeled_lane.md) | The CRS encoding on the xarray side | **decided 23 Oct 2026** (geostack #77): a hand-written CF `spatial_ref` with `crs_wkt`, `CRS.to_cf()` attributes and `GeoTransform`; no rioxarray |
| [GA-Q5](./geoarray.md) | Do geoops kernel operators accept a `DataArray` directly | **decided 23 Oct 2026** (geostack #78): yes, lazily through `apply_ufunc`; geometry operators raise and name `xrops.lift` |

## Vision (VI)

| ID | Question | Status |
| --- | --- | --- |
| VI-V1 | Where packaged pipelines live: each in the package that owns its domain (`plumax.pipelines`, `esmax_ocean.pipelines`) | open |
| VI-V2 | Which run modes are first-class at first: eager and compiled, lazy through `apply_ufunc` | open |
| VI-V3 | Which pipelines to package first: methane plume detection, SLA mapping | open |
| VI-V4 | How a pipeline runs concurrently: the pipekit runner schedules synchronous operators; I/O stages are concurrent | open |
| VI-V5 | Whether pipeline checks can be switched off: entry checks always on; per-stage dim checks may be turned off | open |

## Case studies (CS)

Findings from running thirteen workflows through the vision; each proposes an edit.

| ID | Finding | Status |
| --- | --- | --- |
| CS-F1 | Readable types stop at `GeoArray`, so lazy inputs have none | decided 23 Oct 2026: a readable type is a name, a dims pattern and a kind that any carrier matches (GA-T5) |
| CS-F2 | One L3 algorithm takes carriers from two families | open (decide first) |
| CS-F3 | Fixed shapes before `jit`: padding is part of the named crossing (`to_jax(pad_to=...)`) | open |
| CS-F4 | The runner fans out I/O and carries state between cycles | open; for the pipelines page |
| CS-F5 | Derived geometry is more than spacing: time and viewing geometry, unit vectors | applied to [the three levels](#design-levels) |
| CS-F6 | Results can be records: a `Detections` type on `GeoPoints["variable obs"]` | open |
| CS-F7 | xrops wraps the native xarray operations pipelines need (`Climatology`, `Anomaly`, `Resample`) | open |
| CS-F8 | Operators declare `backends`; eager-only ones are listed | open (see OP-O6) |
| CS-F9 | A pipeline slot says whether it expects a fitted operator; `replace` checks | open |
| CS-F10 | `geoops.geom.interp_at` held equal to `scipy.ndimage.map_coordinates` (what `xr.interp` uses); `GeoPoints` to and from data frames | open |
| CS-F11 | Packaged pipelines are versioned, record provenance and re-run idempotently | open (decide first) |
| CS-F12 | Carrier-free geometry helpers, and one documented path L1 → `KernelOp` → pipeline | open |
| CS-F13 | Runners own splits and hold back truth | open; for the pipelines page |
| CS-F14 | `pipelines.register(...)` promotes a graph to a pipeline | open; for the pipelines page |
| CS-F15 | A dim convention for distribution summaries (`moment` or `stat`) beside `member` | open |
| CS-F16 | Every L3 algorithm exposes its L1 loop; seeds come from the run | open |
| CS-F17 | Ahead-of-time compile for apps; the slim geoops base is required | partly decided (the slim base, with [the tiers](#design-tiers)) |

## geoarray (GA)

| ID | Decision or question | Status |
| --- | --- | --- |
| GA-A1 | Compose a frozen dataclass; do not subclass `ndarray` | open |
| GA-A2 | Float64 transform leaf; `to_jax` requires x64 | open |
| GA-A3 | `FrozenAttrs` keeps whole-carrier metadata; per-band metadata lives on a `SpectralAxis` | open (narrowed 21 Oct 2026) |
| GA-A4 | No fill value by default | open |
| GA-B1 | `map` and `combine` instead of arithmetic dunders | open |
| GA-B2 | Per-band attrs follow a band selection | superseded 21 Oct 2026 by coordinates |
| GA-B3 | geoarray reads only the georeference (re-index, join, re-describe, read at); everything that computes is geoops; H(x) is `interp_at` | decided 24 Oct 2026; amended 4 Nov 2026 by GA-B6 |
| GA-B4 | The positional band guard stays until geoops takes `dim=` (geotoolz #531); removed in geotoolz-array 0.4 | decided 24 Oct 2026 |
| GA-B5 | `geoarray.stack` is a 0.3 deprecation shim; `pipekit_array.stack` from 0.4 | decided 24 Oct 2026 |
| GA-B6 | `interp_at` and the named reductions move to geoops: `geoops.geom.interp_at` plus an `InterpAt` operator, and nodata-aware `geoops.compositing.reduce` / `argreduce`; geoarray stops re-exporting `reduce` / `argreduce` (they stay in pipekit-array, GA-Q3). geoarray's documented computing exceptions are `valid_mask` (the nodata model) and `astype` (a cast) | decided 4 Nov 2026 |
| GA-C1 | Eager `np.asarray` copies to host and raises under transforms; mixed NumPy and JAX inputs refuse (0.3 warns, 0.4 raises) | decided 17 Oct 2026, partly superseded 21 Oct 2026; migration decided 24 Oct 2026 |
| GA-D1 | One coordinated breaking release from `GeoTensor` to `GeoArray` | decided 17 Oct 2026 |
| GA-E1 | JAX kernels in `geoops.functional` | superseded 22 Oct 2026 by the kernel model on [operators](./operators.md) |
| GA-T1 | `GeoImageSeries` and `GeoTimeSeries` as the series names | decided 21 Oct 2026 |
| GA-T2 | `band` and `variable` are separate dims | decided 21 Oct 2026 |
| GA-T3 | `level` is allowed on observations | decided 21 Oct 2026 |
| GA-T4 | coordax is an optional converter, not the JAX lane's foundation | decided 21 Oct 2026 |
| GA-T5 | Readable types are dims signatures any carrier matches; a `DataArray`'s horizontal dims read as `y x`; `GeoMapSeries` is `time y x` beside `GeoImageSeries` (`time band y x`) | decided 23 Oct 2026 (CS-F1) |
| GA-Q1 | What esmax and vardax take at their boundary | open |
| GA-Q2 | The georeference in xarray: CF `grid_mapping` plus `GeoTransform` (same as LL-F1) | decided 23 Oct 2026 |
| GA-Q3 | Shared dim-level functions live in pipekit-array | decided 21 Oct 2026 |
| GA-Q4 | What happens to geoops compositing | open |
| GA-Q5 | Do geoops operators accept a `DataArray` | decided 23 Oct 2026: kernel operators yes, lazily; geometry operators no |
| GA-Q6 | `map_over` on xarray | open |
| GA-Q7 | Dim-name conventions | open |
| GA-Q8 | The name of the curvilinear carrier | open |
| GA-Q9 | `check_dims` on `pipekit_ops.Signature` | decided 21 Oct 2026 |
| GA-Q10 | Edit geotoolz issues #511–#534 in place | open |

## Labeled lane (LL)

| ID | Decision or question | Status |
| --- | --- | --- |
| LL-F1 | CRS as a `spatial_ref` coordinate with `crs_wkt`, `CRS.to_cf()` attributes and `GeoTransform` | decided 23 Oct 2026 (with GA-Q2) |
| LL-F2 | Per-band metadata: `band` holds names; `wavelength` and FWHM are non-index coordinates | open |
| LL-F3 | Multi-resolution products as a `DataTree`, one node per grid | open |
| LL-G1 | Where a coordax grid coordinate lives | deferred until esmax or vardax asks |
| LL-G2 | Accept coordax's static grid; batching and gradients stay on carriers | decided 21 Oct 2026 (with GA-T4) |
| LL-H1 | Operators on labeled data: geometry operators through `xrops.lift`; kernel operators on `DataArray` | decided: lifting 22 Oct 2026 (OP-O4), kernel operators 23 Oct 2026 (GA-Q5) |
| LL-H2 | geoarray owns the converters, behind extras | decided |

## pipekit kernels (PK)

| ID | Decision or question | Status |
| --- | --- | --- |
| PK-P1 | Adapter interface and registry in pipekit core; adapters and dim-level functions in pipekit-array | forced |
| PK-P2 | A kernel's spec is declared at the operator layer, not by a decorator | open |
| PK-P3 | Abstract core-dim letters plus a `core=` mapping | open |
| PK-P4 | The xarray adapter lives in pipekit-array `[xarray]` | open |
| PK-P5 | `DataArray` only at first; `Dataset` and `DataTree` dispatch stays in xrops | open |
| PK-P6 | `pipekit_jax.to_jax` lives in pipekit-jax | forced |
| PK-P7 | The carrier for outputs that drop a spatial dim: `pipekit_array.DimArray` (data, dims, labels; no georeference, alignment or arithmetic) | decided 23 Oct 2026 |

## Operators (OP)

| ID | Decision or question | Status |
| --- | --- | --- |
| OP-O1 | Observation and sensor kernels in geoops; state-domain kernels (MLD, budgets) in xrops, which never re-implements a geoops kernel | decided 22 Oct 2026; its state-domain half **superseded** 21 Dec 2026 by PL-Q12: those kernels live in the numerics libraries |
| OP-O2 | One named-dims einx bridge in pipekit-array `[einx]`; geoops keeps only `SpatialPool` | decided 29 Oct 2026 |
| OP-O3 | `to_rows` / `from_rows` plus one scikit-learn `Estimator` in pipekit-array `[sklearn]` | decided 29 Oct 2026 |
| OP-O4 | Lifting is `xrops.lift(op, dim=...)`; geoops has no `[xarray]` extra | decided 22 Oct 2026 |
| OP-O5 | Operators use `KernelOp` by composition, not subclassing | decided 29 Oct 2026 |
| OP-O6 | The `backends` vocabulary: `"numpy"`, `"jax"`, `"dask"`; a `DataArray` reports its data's backend | decided 29 Oct 2026 |
| OP-O7 | The diagnostic gradient kernel lives in geoops; model-grade calculus stays in finitevolX | decided 22 Oct 2026 |
| OP-O8 | Whether an L3 algorithm calls another L3 algorithm inside a differentiated cost | decided 14 Dec 2026 (geostack #79) |
| OP-O9 | GeoStack may import GeoNumerics, and GeoNumerics never imports GeoStack | decided 23 Nov 2026 |

## Operator coupling (OC)

| ID | Decision or question | Status |
| --- | --- | --- |
| OC-Q1 | The name: "coupling class", not "family" (taken for carrier families and namespaces) | decided 4 Nov 2026 |
| OC-Q2 | Where the class lives: a `coupling` class attribute holding a frozen `Coupling` record, public in `geoops.carrier` | decided 4 Nov 2026 |
| OC-Q3 | The dim vocabulary: geoarray's dims, with `y x` as one `space` | decided 4 Nov 2026 |
| OC-Q4 | The contract test requires measured ⊆ declared, and equality where the probe is exact (`indices`, `spectral`, `radiometry`) | built as recommended (geotoolz #616), open for review |
| OC-Q5 | The axis of the N-ary reducers: `time` for compositing, `source` for different sensors | open |
| OC-Q6 | Where the probe lives: `geoops.testing.measure_coupling` / `assert_coupling`, with a report script | built as recommended (geotoolz #615), open for review |

## Package layout (PL)

| ID | Decision or question | Status |
| --- | --- | --- |
| PL-Q1 | The xarray bridges | superseded by OP-O2, OP-O3 and OP-O7 |
| PL-Q2 | The xarray `Operator` base in `xrops._src` | decided 29 Oct 2026 (its `Signature` part with GA-Q9) |
| PL-Q3 | The reader's name: `xrproducts` | decided 29 Oct 2026; **superseded** 21 Dec 2026 by PL-Q11 |
| PL-Q4 | How to split `xrtoolz.geo` | decided 29 Oct 2026 |
| PL-Q5 | No shims: old import paths are removed outright | decided 29 Oct 2026 |
| PL-Q6 | State-physics families stay in xrops | decided 22 Oct 2026 (OP-O1), narrowed 21 Dec 2026 by PL-Q12: they stay as operators, without kernels |
| PL-Q7 | geoproducts or xrproducts, by what one read returns | decided 29 Oct 2026; **superseded** 21 Dec 2026 by PL-Q11 |
| PL-Q8 | `load_states` stays in geocatalog | decided 29 Oct 2026 |
| PL-Q9 | Points: a CF DSG `Dataset` on the labeled side, `GeoPoints` on the array side | `GeoPoints` decided; DSG open |
| PL-Q10 | One workspace: xrtoolz's packages join geotoolz | decided 13 Nov 2026 |
| PL-Q11 | One products package for both lanes (see PD) | decided 21 Dec 2026 (geostack #158) |
| PL-Q12 | xrops as the xarray layer (see XR): new maths goes straight into the numerics libraries | decided 21 Dec 2026 (geostack #159) |

## Products (PD)

| ID | Decision or question | Status |
| --- | --- | --- |
| PD-D1 | One package: xrproducts folds into geoproducts | decided 21 Dec 2026 (geostack #158); built in geotoolz #956 |
| PD-D2 | The geometry of a read picks its carrier | decided 21 Dec 2026 (geostack #158) |
| PD-D3 | A carrier-free base install | xarray is out of the base (geotoolz #956); geoarray, georeader and rasterio are still in it (geotoolz #954) |
| PD-D4 | One request vocabulary, in `geocontracts` | decided 21 Dec 2026 (geostack #158, geotoolz #926); the archive readers use it, the others are geotoolz #955 |
| PD-Q1 | The merged package's name: `geotoolz-products` (import `geoproducts`) | built as recommended (geotoolz #956) |
| PD-Q2 | What EMIT and GHGSat scenes return | open |
| PD-Q3 | Where the CF `Variable` registry lives: `geotoolz-contracts` (import `geocontracts`) | decided 21 Dec 2026 (geostack #158, geotoolz #926) |
| PD-Q4 | The cache: `GEOPRODUCTS_CACHE` and `~/.cache/geoproducts` | built as recommended (geotoolz #956) |
| PD-Q5 | A carrier constructor in the adapter protocol | open |

## xrops layer (XR)

| ID | Decision or question | Status |
| --- | --- | --- |
| XR-D1 | Duplicates of geoops and functax go first | decided 21 Dec 2026 (geostack #159) |
| XR-D2 | Kernels split into array modules inside xrops, run through `KernelOp` | dropped 21 Dec 2026 (geostack #159): the libraries exist, so there is no stage inside xrops |
| XR-D3 | Kernels live in the numerics library that owns them | decided 21 Dec 2026 (geostack #159) |
| XR-D4 | xrops keeps the work that needs labels | decided 21 Dec 2026 (geostack #159) |
| XR-Q1 | An xrops operator only when it adds label work | open |
| XR-Q2 | The morphology backend | open |
| XR-Q3 | Where the spherical metric lives | open |
| XR-Q4 | Whether `xrops.lift` stays | open |

## Levels across the stack (SL)

| ID | Decision or question | Status |
| --- | --- | --- |
| SL-O1 | Ocean and atmosphere diagnostics: option D (xrops L1 and L2; model closure to esmax; products to xrproducts) | decided 29 Oct 2026; the xrops L1 part **superseded** 21 Dec 2026 by PL-Q12 |
| SL-O2 | Carrier code behind `[geo]` and `[xarray]` extras (`esmax-core[geo]`) | open |
| SL-O3 | CH₄ column physics: L1 in radtrax, xarray operators behind `radtrax[xarray]` | open |
| SL-O4 | A `plumax.runs` module per model for L3 runs | open |
| SL-O5 | Fix filterax and optax_bayes missing from the capability index before classifying them; the optax_bayes half lapsed when it was retired into `argminax.blr` (18 Nov 2026) | open |
| SL-O6 | What `pyrox_xtreme.simulations` is for | open |
| SL-O7 | somax's future is the esmax workspace | open (see ES-N1) |

## esmax (ES)

| ID | Decision or question | Status |
| --- | --- | --- |
| ES-N1 | The umbrella name: `esmax` | open |
| ES-N2 | One distribution per component, like pyrox | open |
| ES-N3 | Land and ice start only with real code (phase P4) | open |
| ES-N4 | `les_fvm` stays in plumax; the workspace, radtrax and plumax stay separate repositories | decided 26 Nov 2026 (geostack #255) |
| ES-N5 | Synthetic climates are not in esmax | open |

## Neural fields (NF)

| ID | Decision or question | Status |
| --- | --- | --- |
| NF-D1 | Deterministic neural-field parts in geonnax, probabilistic in pyrox-nn, assimilation in vardax; case 9, case 11 and methane stage 3 are the acceptance tests | open (proposed; Wave 6) |
| NF-O1 | Averaging kernels: field on pressure levels or one collapsed weight per pixel | open |
| NF-O2 | pyrox `Parameterized` registry under `eqx.tree_at` rebuilds | open |
| NF-O3 | geonnax field names pyrox-nn swaps are added to, never renamed | open |
| NF-O4 | Error bars for neural-field 4D-Var: ensemble spread from the start | open |
| NF-O5 | SWOT wave-correlated noise in case 9 | open |
| NF-O6 | Ownership of field derivatives (`geonnax.diffops` vs `xrgrad` vs spectraldiffx) | open |
| NF-O7 | Whether compression is worth building | open (research, geostack#86) |

## gauss_flows conditioning (GC)

| ID | Decision or question | Status |
| --- | --- | --- |
| GC-D1 | Positive maps and conditioners live in geonnax; gauss_flows moves to GeoML tier 1 and keeps only flowjax adapters | open (proposed) |
| GC-O1 | `HyperSIREN`'s default `init_scale` becomes 1 | **decided 1 Dec 2026**: yes |
| GC-O2 | Flows start from an exact zero readout or from 1e-2 | **decided 1 Dec 2026**: exact zero |
| GC-O3 | geonnax renames the condition argument from `z` to `c` | **decided 1 Dec 2026**: yes |
| GC-O4 | Elementwise bijections from the maps package's maps or from flowjax's | **decided 1 Dec 2026**: the maps package's maps |

## gauss_flows Gaussians (GG)

| ID | Decision or question | Status |
| --- | --- | --- |
| GG-D1 | gauss_flows declares gaussx and takes every non-diagonal Gaussian computation from it; diagonal Gaussians with a known log-scale keep the change-of-variables form; `GaussianPCA` becomes `LowRankGaussian` (isotropic or diagonal noise) | open (proposed) |
| GG-O1 | `info_theory` takes lineax operators as well as arrays | **decided 1 Dec 2026**: yes |
| GG-O2 | `LinearGaussianSSM` takes time-varying matrices | **decided 1 Dec 2026**: yes |

## gauss_flows monotone maps (GM)

| ID | Decision or question | Status |
| --- | --- | --- |
| GM-D1 | functax's monotone 1-D interpolants gain an exact `inverse` and a `RationalQuadratic` scheme; gauss_flows's histogram and spline bijections become flowjax shells over them; mixture-CDF inverses use argminax | open (proposed) |
| GM-O1 | Safeguarded Newton or the closed-form cubic root for the Hermite inverse | **decided 1 Dec 2026**: safeguarded Newton |
| GM-O2 | `inverse` on a flat cell: refuse, or the left end of the flat run | **decided 1 Dec 2026**: refuse flat cells |
| GM-O3 | gauss_flows drops flowjax's spline everywhere | **decided 1 Dec 2026**: yes |
| GM-O4 | Where the epic lives | **decided 1 Dec 2026**: gauss_flows |

## gauss_flows reparametrisation (GR)

| ID | Decision or question | Status |
| --- | --- | --- |
| GR-D1 | argminax owns one reparametrisation contract (elementwise, structured, learned); paramax stores unconditional parameters through `parameter()` behind an `argminax[paramax]` extra | open (proposed) |
| GR-O1 | geonnax imports argminax, or takes a duck-typed map | decided 1 Dec 2026 (yes), **superseded** by GL-D1: geonnax imports `gauss-flows-maps` |
| GR-O2 | Reparametrisation moves to its own module, `argminax.reparam` | decided 1 Dec 2026, **superseded** by GL-D1: the maps live in `gauss-flows-maps` |
| GR-O3 | Where the epic lives | decided 1 Dec 2026 (argminax), **superseded** by GL-D1: filed with the layout's issues |

## gauss_flows layout (GL)

| ID | Decision or question | Status |
| --- | --- | --- |
| GL-D1 | gauss_flows splits into `gauss-flows-maps` (Core 1) and `gauss-flows-models` (GeoML 0) along the role ladder | **decided 1 Dec 2026** |
| GL-D2 | Names `gauss-flows-maps` and `gauss-flows-models` | **decided 1 Dec 2026** |
| GL-D3 | geostack's graph gains per-package layers | **decided 1 Dec 2026** |
| GL-D4 | Continuous-time flows go to the models package, with a reuse audit (L9) | **decided 1 Dec 2026** |

## gaussx layout (GX)

| ID | Decision or question | Status |
| --- | --- | --- |
| GX-D1 | gaussx becomes a uv workspace of three packages: sketch, linear algebra and Gaussian inference | **decided 2 Dec 2026** |
| GX-D2 | Names `gaussx-sketch`, `gaussx-linalg` and `gaussx-infer` | **decided 2 Dec 2026** |
| GX-D3 | functax does not import gaussx; `eof_basis` takes the truncated SVD as an argument | **decided 2 Dec 2026** |
| GX-D4 | `gaussx-linalg` is not cut further | **decided 3 Dec 2026** |
| GX-D5 | A module is placed by what it computes (a probability law, or not), not by its folder | **decided 3 Dec 2026** |
| GX-D6 | The bracketed inverse of a CDF and its root finder are `gauss-flows-maps`'s; gaussx removes its copies | **decided 3 Dec 2026** |
| GX-D7 | Great-circle distance is geophysix's; kernellib calls it and gaussx removes its own | **decided 3 Dec 2026** |
| GX-D8 | The localisation tapers are kernellib's; `localized_kalman_gain` stays in gaussx | **decided 3 Dec 2026** |
| GX-D9 | The name `gaussx` is kept as a thin package that re-exports the three | **decided 3 Dec 2026** |
| GX-D10 | functax assembles the P1 finite-element matrices and returns their entries; kernellib wraps them; gaussx removes `fem_matrices` and `fem_projector` | **decided 3 Dec 2026** |
| GX-O2 | functax imports `gaussx-sketch` behind an extra, with Core's tiers moved | deferred |
| GX-O3 | A finer cut of the Gaussian package | deferred |

## Backends (BE)

Which operators run on JAX, SciPy or a Rust-backed package.

| ID | Question | Status |
| --- | --- | --- |
| [BE-D1](./backends.md) | JAX for an operator inside a compiled loop, or one a gradient must pass through | **decided 24 Dec 2026** |
| BE-D2 | Plain array maths is written once against the array API | **decided 24 Dec 2026** |
| BE-D3 | SciPy for work done once per field, or with irregular shapes | **decided 24 Dec 2026** |
| BE-D4 | An existing Rust-backed package may replace SciPy or GDAL as an optional engine; no Rust of our own; first trial: terrio in `fillnan_spatial` | **decided 24 Dec 2026**; the trial waits for a terrio release |
| BE-D5 | One named crossing into JAX: batches by default, weights, or a wrapped call | **decided 24 Dec 2026** |
| BE-D6 | A change of backend costs at most 1.2 times the time and 2 times the memory | **decided 24 Dec 2026** |
| BE-D7 | The library owns the maths, whatever it runs on | **decided 24 Dec 2026**; #159 stands |

## Courses migration (CM)

Moving the courses, the campaigns and two geoapps pages from artifacts into the docs.

| ID | Question | Status |
| --- | --- | --- |
| CM-D1 | One page per course; chapters are sections of it | decided 7 Dec 2026 |
| CM-D2 | Campaigns live under Applications, each under its application; the capstone bank stays under Courses | decided 7 Dec 2026 |
| CM-D3 | The Sources, Land extremes and Ocean surface pages stay beside their campaigns in this round | decided 7 Dec 2026 |
| CM-D4 | Interactive parts become static; view switches become tab sets; list filters are dropped | decided 7 Dec 2026 |
| CM-D5 | Lenses and courses that share a subject are cross-linked, not merged | decided 7 Dec 2026 |
| CM-D6 | Only the 21 listed pages move in this round, plus a glossary page | decided 7 Dec 2026 |
| CM-D7 | No page links to a claude.ai artifact | decided 7 Dec 2026 |
| CM-D8 | Course and campaign files carry a `course_` or `campaign_` prefix | forced: MyST addresses come from file names |
| CM-D9 | Figures are live figures in the page, as the lenses have, at the artifact's level of detail | decided 7 Dec 2026 |
| CM-D10 | A figure is drawn once, on its home page, and linked or embedded elsewhere | decided 7 Dec 2026 |
| CM-D11 | Raw HTML only inside live figures; MyST elements everywhere else | decided 7 Dec 2026 |
| CM-D12 | A scene two sources drew is drawn once, in the first course in reading order, and embedded by the others | decided 8 Dec 2026 |
| CM-Q1 | Merge or trim the application pages the campaigns overlap | open: trim after the campaigns land |
| CM-Q2 | Generate the tech stack page from the submodules | open: yes, once the format is settled |
| CM-Q3 | Commit and test the methane schema's SQL | open: yes, in the repository that will own geoapps |
| CM-Q4 | Keep a link to the original HTML for interactive parts | resolved 8 Dec 2026: no; the experiment card is written out as its rules |
| CM-Q5 | Number live figures by a caption convention or a build step | open: not yet |
