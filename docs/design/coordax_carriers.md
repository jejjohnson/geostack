---
title: "Carriers on coordax: DimArray, GeoArray and CField"
subtitle: "Design · pipekit-array, geotoolz-array and gridax, and what depending on coordax would change"
short_title: Carriers on coordax
description: "Three ways for pipekit-array's DimArray, geotoolz-array's GeoArray and gridax's CField to depend on coordax: as their base class, as their storage, or as a peer carrier behind optional extras. A prototype on coordax 0.2.9 measured each against the invariants the three packages hold today (no JAX at import, NumPy and dask backends, one compile for every scene, the stagger check). It recommends the peer form: coordax's Field joins pipekit's adapter registry, and geoarray and gridax each own a coordinate type that carries their metadata across."
date: 2026-12-04
keywords:
  - coordax
  - DimArray
  - GeoArray
  - CField
  - carriers
  - pipekit-array
  - geotoolz-array
  - gridax
  - design
numbering:
  heading_1: true
  heading_2: true
  figure: true
  table: true
  code: true
---

4 Dec 2026 · proposed, nothing decided

- **Status:** proposed. It reopens GA-T4 and LL-G2 (21 Oct 2026, [geoarray](./geoarray.md) and [labeled lane](./labeled_lane.md)), which made coordax an optional converter for `GeoArray`, and extends the question to `DimArray` and `CField`. Decisions CX-D1 to CX-D5 and questions CX-O1 to CX-O6 are the owner's.
- **Repositories:** pipekit (pipekit-array, pipekit-ops), geotoolz (geotoolz-array), gridax, and geostack for this page.
- **Surveyed:** `origin/main` of pipekit at `7568691` (pipekit-array 0.3.3), geotoolz at `ba3bd0c6` (geotoolz-array 0.6.1) and gridax at `83c8b27` (gridax 0.4.4), fetched on 4 Dec 2026, with coordax 0.2.9 from PyPI read in full.
- **Prototype:** every number on this page comes from `p1_imports_backends.py` to `p5_field_adapter.py` in `scratch/geostack/coordax-port/`, with each script's printed output beside it. They ran on CPU with JAX 0.12.1, NumPy 2.4, xarray 2026.12.0 and Python 3.13, against the three packages installed from the commits above. The prototype section lists what each script measured.

## TL;DR

- **coordax would give the stack** a named array that keeps coordinate values inside `jit`, maps by name with `cmap`, checks coordinates on every operator, and lets a package define its own coordinate types with their own xarray round trip. Inside `jit` it costs nothing: its compiled programs had the same flops and bytes as bare arrays.
- **A full port breaks three things the packages promise today**, and the prototype measured each:
  - **No JAX at import.** pipekit-array, geoarray and gridax all import without JAX (0.12 s to 0.49 s), and gridax tests that it never loads JAX. `import coordax` loads JAX (0.84 s).
  - **NumPy and dask backends.** A `Field` refuses dask data, turns NumPy data into JAX arrays on the first operator, and `cmap` cannot run a NumPy function. `DimArray` and `CField` keep NumPy as NumPy and dask as dask.
  - **One compile for every scene.** coordax coordinates are static. A grid coordinate that holds the transform compiled once per origin (20 compiles for 20 origins), and patches with different origins could not be stacked for `vmap` at all. `GeoArray`'s leaf transform compiled once and stacked.
- **Two smaller costs come with any port.** Run eagerly, a `Field` operator took about 1.2 ms on a 122 × 162 grid, against 40 µs for the bare array and for each carrier. And a plain `(x,)` array added to a `(y, x)` `Field` becomes a new positional axis, a `(162, 122, 162)` result with no error, where gridax broadcasts it.
- **Recommended: coordax as a peer, behind optional extras (CX-D1).** coordax's `Field` joins pipekit's adapter registry as a fifth carrier, so every pipekit dim function works on it (CX-D2; the prototype adapter is about 25 lines). geoarray and gridax each own one coordinate type, `AffineGrid` and `StaggeredAxis`, that carries their metadata into a `Field` and back exactly (CX-D3). No package needs coordax to import, and no carrier changes for existing users.
- **The hard dependency stays possible** as the storage form (option B), if the owner drops NumPy-only installs and the dask backend (CX-O1). The base-class form (option A) is not recommended for `GeoArray` on any answer, because a static transform recompiles per scene and cannot be batched.

## Motivation

The stack has four carriers ([carrier arrays](../background/carrier_arrays.md)): `DimArray` says which axis is which, `GeoArray` where on Earth each pixel is, `CField` where in the cell each value sits, and `xr.DataArray` which value sits at which coordinate. The first three are pytrees with the array as the only leaf, or with the transform as a second leaf, so they cost nothing inside `jit`. The fourth is the only one that holds coordinate values, and it lives outside the trace.

coordax ([`neuralgcm/coordax`](https://github.com/neuralgcm/coordax), Apache-2.0, describing itself as an experiment) fills the gap between them: a `Field` holds coordinate objects inside the trace. Four things in it would be new to the stack.

- **Coordinate values inside `jit`.** A `LabeledAxis` holds latitude ticks or time stamps as static NumPy values, so model code can select or weight by them without leaving the trace.
- **Mapping by name.** `cmap(fn)` maps `fn` over the named axes and hands it the positional ones, which replaces `vmap` with `in_axes` bookkeeping.
- **Checked operators.** `+`, `*` and the rest align by name and raise when coordinates differ. A stagger written as a coordinate gets its check from coordax for free.
- **Custom coordinate types.** A package subclasses `Coordinate`, and `cx.from_xarray(da, coord_types=…)` and `Field.to_xarray()` call its `from_xarray` and `to_xarray`, so the package decides what survives the round trip.

So the question is whether the three carriers should be rebuilt on it, to share one named-array core with the wider JAX community instead of keeping three. The question was asked once for `GeoArray` and answered no (GA-T4, LL-G2, 21 Oct 2026), because static coordinates recompile per scene. This page asks it again for all three carriers, with a prototype, and separates the parts of coordax the stack can take from the part it cannot.

## User stories

1. **A model developer in sesmax** writes the right-hand side of a shallow-water model. They want arithmetic by name with the stagger checked on every term, inside `jit`, instead of `gridax.combine` around each line.
2. **An ocean analyst** has GLORYS as a `DataArray` and wants a zonal mean inside a jitted pipeline that keeps the latitude values, then the result back in xarray with the CRS intact.
3. **A geotoolz user** tiles a 10 000 × 10 000 scene into patches, each with its own origin, and runs one jitted operator over a batch of patches. They need one compile and a stacked batch, whatever the origins.
4. **A NumPy-only user of gridax** describes the grid a model ran on and computes diagnostics on a laptop without JAX installed, as gridax's package docstring promises.
5. **A dask user of pipekit-array** reduces a 50 GB cube by name with `pa.reduce` and needs the result to stay lazy.
6. **A coordax user from outside the stack** has model output as `Field`s and wants pipekit's dim functions and geoarray's georeference without converting by hand.

Stories 1, 2 and 6 are what coordax adds. Stories 3, 4 and 5 are what the stack does today and a port must not break.

## Scope

**In scope**

- How each carrier's storage, metadata and named mechanics would sit on coordax, in three depths: base class (A), storage (B) and peer (C).
- The coordinate types the stack would own: an `AffineGrid` for a georeferenced pixel grid and a `StaggeredAxis` for a C-grid position.
- coordax's `Field` in pipekit's adapter registry, and the xarray round trip through custom coordinate types.

**Out of scope**

- `GeoSwath` and `GeoPoints`. Their geometry is per-pixel and per-point leaves (`lat`, `lon`, `xy`), which a static coordinate cannot hold at all. They follow whatever `GeoArray` does.
- The maths of any operator. No stencil, reduction or regridding changes.
- Changes to coordax itself. Nothing here waits on an upstream release.
- The xarray lane. `DataArray` stays the carrier for lazy, by-value and many-file work ([labeled lane](./labeled_lane.md)).

## Background

### What a carrier is to `jit`

A carrier is flattened into leaves and static data. `jit` compiles once for each distinct pair of static data and leaf shapes, so the number of compiles over a set of carriers $\mathcal{C}$ is

```math
N_{\mathrm{compile}} = \left| \{ (s(c), \mathrm{shape}(\ell(c))) : c \in \mathcal{C} \} \right|
```

where $\ell(c)$ are the leaves of carrier $c$ and $s(c)$ its static data. Whatever sits in $s$ fixes the compiled program. Today the three carriers put the names, labels, CRS and stagger in $s$, and the array (plus `GeoArray`'s transform) in $\ell$:

:::{table} The three carriers on `origin/main`, read from their source.
:label: tbl-coordax-carriers-today

| | `DimArray` | `GeoArray` | `CField` |
|---|---|---|---|
| Package, version | pipekit-array 0.3.3 | geotoolz-array 0.6.1 (`geoarray`) | gridax 0.4.4 |
| Leaves | `data` | `data`, `transform` `(*batch, 6)` float64 | `data` |
| Static | `dims`, `labels` | `crs`, `fill_value`, `attrs`, `dims`, `coords` | `dims`, `labels`, `stagger` |
| Backends | NumPy, JAX, dask | NumPy, JAX | NumPy, JAX |
| Imports JAX | no, registers when JAX is imported | no, the same hook | no, and a test checks it |
| Operators | none; `pa.combine` | none; `combine` (GA-B1) | none; `gridax.combine` |
| Users on `main` | geotoolz (11 source files), gridax (8) | geotoolz (86), plumax (5), radtrax (3) | sesmax (30 import it), gridax (10) |
:::

All three register as pytrees through pipekit-ops's `on_import("jax", …)` hook, so their packages never import JAX themselves. All three plug into pipekit-ops's adapter registry, which is how one `pa.reduce` or `pa.isel` works on each.

### What coordax holds

A `Field` is a named array plus a dict of one-dimensional coordinates. Its pytree flattening puts the array in the leaves and the coordinates in the static data, and the `Coordinate` docstring requires every subclass to be registered as a static pytree node with `__eq__` and `__hash__`. A coordinate with more than one dim, such as a pixel grid on `(y, x)`, is split into a `SelectedAxis` per dim.

A custom coordinate implements `dims`, `shape` and `_isel`, and optionally `fields`, `to_xarray` and a `from_xarray` class method. `_isel` is called on every coordinate of a `Field` for any selection, even one on another dim, so a coordinate without it breaks `isel` on the whole `Field` (the prototype hit this).

`Field` has no `attrs` and no `name`. Its data must be a NumPy array, a JAX array or a type registered through `coordax.experimental.register_ndarray`.

### Where each carrier's metadata would land

:::{table} Each piece of metadata, where it lives today and where it would live in a `Field`.
:label: tbl-coordax-carriers-mapping

| Metadata | Today | In a `Field` | Survives? |
|---|---|---|---|
| dim names | static `dims` | named axes | yes |
| band, level or member labels | static `labels` | `LabeledAxis` ticks | yes |
| C-grid position | static `stagger` | a `StaggeredAxis` coordinate per grid dim | yes, and checked by every operator |
| affine transform | float64 leaf, `(*batch, 6)` | static `AffineGrid`, or a leaf beside the `Field` | only beside it, if it is to stay a leaf |
| CRS | static `pyproj.CRS` | inside `AffineGrid` | yes |
| fill value, attrs, name | static | nowhere | no: a `Field` has none |
:::

The transform is the one piece that does not fit. It is a leaf so that `jax.grad` reaches the georeference, `vmap` batches patches with different origins, and `jit` reuses one program across scenes ([geoarray](./geoarray.md)). It is float64 because a northing of 3.55 × 10⁶ m has a float32 spacing of 0.25 m. A pixel centre maps to

```math
x = c + a \left( j + \frac{1}{2} \right) + b \left( i + \frac{1}{2} \right)
```

```math
y = f + d \left( j + \frac{1}{2} \right) + e \left( i + \frac{1}{2} \right)
```

where $(a, b, c, d, e, f)$ is the transform, $i$ the row and $j$ the column. In coordax the six numbers would be static, so every new origin $(c, f)$ is a new $s(c)$ and a new compile.

### Notation crosswalk

:::{table} The same ideas under each library's names.
:label: tbl-coordax-carriers-crosswalk

| This page | coordax | pipekit-array | geoarray | gridax |
|---|---|---|---|---|
| carrier | `Field` | `DimArray` | `GeoArray` | `CField` |
| dim names | `dims` | `dims` | `dims` | `dims` |
| labels | `LabeledAxis.ticks` | `labels` | `coords` | `labels` |
| coordinate | `Coordinate` | (adapter metadata) | `Coordinate` | (none) |
| position on the cell | (custom coordinate) | — | — | `stagger`, `loc` |
| map over named dims | `cmap` | `map_over` | — | — |
| element-wise join | operators | `combine` | `combine` | `combine` |
:::

geoarray has its own `Coordinate` class for its labelled dims; it is not coordax's.

## Background numerics

**What the prototype measured.** One grid of 122 × 162 float32 values, the size of the background pages' running ocean window with its ghost ring. Timings are the minimum over five repeats of 200 calls on a shared CPU VM, so they are good to about ±20 %. Imports are the median of five fresh interpreters.

:::{table} The prototype's measurements.
:label: tbl-coordax-carriers-numbers

| Script | Measurement | Result |
|---|---|---|
| P1 | `import` time; is JAX loaded? | pipekit_array 0.12 s, geoarray 0.34 s, gridax 0.49 s, none loads JAX; coordax 0.84 s and loads JAX (JAX alone 0.74 s) |
| P1 | NumPy data through one `+` | `DimArray` and `CField` stay NumPy; a `Field` returns a JAX array |
| P1 | `cmap(np.nanmean)` | `TracerArrayConversionError`: `cmap` is `vmap`, so it runs JAX functions only |
| P1 | dask data | `DimArray` keeps it lazy; `Field` raises `TypeError` |
| P2 | `jit` over 20 scenes with different origins | `GeoArray` 1 compile; `Field` with a static `AffineGrid` 20; `Field` with the transform as a leaf beside it 1 |
| P2 | compile of a 100-step diffusion `scan` | 138 ms, paid once per origin with a static `AffineGrid` |
| P2 | `vmap` over 4 stacked patches with different origins | `GeoArray` and leaf-beside work; static `AffineGrid` raises `ValueError` (different pytree metadata) |
| P2 | `GeoArray` → `DataArray` → `Field` → `DataArray` → `GeoArray` | default coordinate types: CRS lost (comes back `None`), transform rebuilt from the centres; with `AffineGrid`: transform and CRS exact; fill value, attrs and name lost either way |
| P3 | U field times T field | `gridax.combine` raises `StaggerMismatchError`; coordax raises `ValueError` (coordinates differ) |
| P3 | `(y, x)` field plus a plain `(x,)` array | gridax: `(122, 162)`; coordax: `(162, 122, 162)`, dims `(None, 'y', 'x')`, no error |
| P3 | `jit` over points T, T, U, U, V | 3 compiles, as `CField`'s static stagger gives |
| P4 | eager `add` with JAX data | bare 40 µs, `DimArray` 45 µs, `CField` 43 µs, `Field` 1 181 µs |
| P4 | eager `nanmean` over x | bare 57 µs, `DimArray` 76 µs, `CField` 49 µs, `Field` 762 µs |
| P4 | eager `add` with NumPy data | bare 3.4 µs, `DimArray` 11.6 µs, `CField` 12.3 µs, `Field` 1 204 µs (and the result is JAX) |
| P4 | jitted programs | `add`: identical ops for all four; `nanmean`: `Field` has one extra `broadcast_in_dim`, and the compiled flops (157 990) and bytes (476 784) are identical |
| P5 | `Field` registered as a pipekit carrier | `pa.reduce`, `pa.isel`, `pa.combine`, `pa.window` all work; U × T raises; `jit(pa.reduce)` traces once over 3 calls |
:::

**What follows from it.**

- **Inside the trace coordax is free.** Every compiled program matched the bare one in cost. Any cost is at import, eagerly, and in what it refuses.
- **The import and backend costs are not overhead but loss of function.** A gridax that depends on coordax can no longer be installed without JAX, which is the point of its NumPy-only test, and a pipekit-array that stores data in a `Field` loses dask. Neither is a number to optimise; both are a decision (CX-O1).
- **Eager use is about 25 times slower.** That matters for notebook and NumPy users of `DimArray` and `CField`, and not for model code under `jit`.
- **A static transform is a compile per scene and no batches.** At 138 ms for a small program, the 10 000 × 10 000 scene of user story 3, cut into about 1 500 patches of 256 × 256, would spend about 3.5 minutes compiling. The failure to stack is worse than the cost: the patcher's batched path cannot exist on it. This confirms GA-T4 with measured numbers.
- **The leaf-beside form works.** A `Field` for the names with the transform as a separate leaf compiled once and stacked. LL-G2 rejected it because it "breaks coordax's rule that coordinates are static". It does not break the rule, because the transform is not a coordinate. The cost is that coordax does not see the georeference, so `Field` operators cannot check that two grids match. That check stays geoarray's.
- **The stagger fits coordax well.** Written as a `StaggeredAxis`, a wrong-point product raises from coordax's own operators, and a new point recompiles exactly as it does today.
- **The plain-array rule differs, silently.** Every place in sesmax that adds a plain array to a located field would change meaning under coordax's operators. A port must keep pipekit's broadcasting at the boundary, or audit every such site.

**Numerics that are design constraints.**

- **Float64 transform.** Whatever carries the transform keeps it float64, which a static coordinate does (as Python floats) and a leaf does with `jax_enable_x64`.
- **Coordinates must be exact.** coordax compares coordinates with `==`. Two grids built from the same transform by different arithmetic paths could differ in the last bit and refuse to combine; geoarray compares with a tolerance of 10⁻⁹ pixel. An `AffineGrid` must normalise its numbers when it is built, or compare with the same tolerance.
- **`_isel` on every coordinate.** A coordinate type that forgets it breaks selection on the whole `Field`.

## Prior art

Read on 4 Dec 2026.

| Library | What it has | What to take | What to avoid |
|---|---|---|---|
| coordax 0.2.9 | `Field`, static 1-D coordinates, `cmap`, checked operators, custom coordinate types with their own xarray round trip | the coordinate-type protocol as the place for a georeference or a stagger; `cmap` for model code | static data for anything that varies per scene; its operators' plain-array rule at the stack's boundary |
| `xarray.namedarray` (xarray 2026.12.0) | `NamedArray` with `dims`, `attrs` and `reduce`; no coordinates and no arithmetic operators | nothing new; it confirms that a named array without coordinates is a separate layer from one with them | — |
| the stack's own carriers | a static/leaf split per carrier; JAX registered on import; one adapter registry | the registry as the way a new carrier joins | three copies of the named mechanics, which is what a port would remove |

## What it builds on

| Need | Upstream name | State |
|---|---|---|
| a carrier joins the dim functions | `pipekit_ops.carriers.register_adapter`, `register_lazy_adapter`, `NamedArrayAdapter` | today (pipekit-ops) |
| the dim functions themselves | `pipekit_array.reduce`, `isel`, `combine`, `window` and the rest of `pipekit_array.named` | today (pipekit-array 0.3.3) |
| a named array with coordinates in the trace | `coordax.Field`, `coordax.Coordinate`, `coordax.LabeledAxis`, `coordax.cmap` | not pinned (coordax 0.2.9) |
| xarray round trip by coordinate type | `coordax.from_xarray(da, coord_types=…)`, `Coordinate.to_xarray()` | not pinned (coordax) |
| the CF georeference on the xarray side | `GeoArray.to_xarray()` writes `spatial_ref` with `crs_wkt` and `GeoTransform` (LL-F1) | today (geoarray) |
| the C-grid positions on the xarray side | `CField.to_xarray(grid, name)` writes xgcm `axis` and `c_grid_axis_shift` | today (gridax) |
| the converter's home in geoarray | `geoarray.interop.coordax`, planned by LL-G1 | not started |

**Gaps, each sent to the package that owns the concept.**

| Gap | Owner | Why there |
|---|---|---|
| `FieldAdapter`, the adapter that makes a `Field` a carrier, behind a `coordax` extra | pipekit-array, in `pipekit_array.bridges.coordax` | pipekit-array already holds the xarray and sklearn bridges and registers xarray's adapter lazily the same way |
| `AffineGrid`, a coordax coordinate for a georeferenced pixel grid, and `to_coordax` / `from_coordax` | geoarray, in `geoarray.interop.coordax` | geoarray owns the georeference and its xarray convention (LL-F1) |
| `StaggeredAxis`, a coordax coordinate for a C-grid position, and `to_coordax` / `from_coordax` | gridax, beside `to_xarray` in its fields module | gridax owns the stagger and its xgcm convention |

**What stays where it is:** every carrier, its storage, its pytree registration and its operators. Nothing goes upstream into coordax.

## Architecture

### Three depths

:::{table} The three ways to depend on coordax, against the invariants of today.
:label: tbl-coordax-carriers-options

| | A. Base class | B. Storage | C. Peer (recommended) |
|---|---|---|---|
| What changes | each carrier is a `Field` subclass, its metadata in coordinates | each carrier holds a `Field` for its names and labels, and keeps its own leaves (the transform) and static data | nothing in the carriers; a `Field` becomes a fifth carrier, with converters |
| coordax dependency | hard, all three | hard, all three | optional extra, all three |
| No JAX at import | broken | broken | kept |
| NumPy stays NumPy, dask works | broken | broken | kept |
| `GeoArray`: one compile per scene, batches | broken (20 compiles, no `vmap`) | kept (transform beside) | kept |
| Stagger check | from coordax operators | from coordax operators | gridax's today; coordax's inside a `Field` |
| Plain-array broadcasting | coordax's, silently different | coordax's unless the carrier wraps the operators | pipekit's on carriers, coordax's on `Field`s |
| Eager cost per op | about 1.2 ms | about 1.2 ms | unchanged for carriers |
| Named mechanics in the stack | one copy (coordax's) | one copy (coordax's) | three copies plus coordax's |
| Work | rewrite three packages and about 150 consuming files | rewrite the three carriers' internals | three small modules |
:::

Option A fails for `GeoArray` on any answer to CX-O1, because the transform cannot be static. Option B is the only hard-dependency form that keeps the batched transform, and it costs the NumPy-only and dask paths. Option C keeps everything and adds a carrier, at the price of keeping three named-array cores.

### Pieces of option C

:::{table} The pieces of the peer form, by rung.
:label: tbl-coordax-carriers-rungs

| Piece | Rung | Kind | Package | Used by |
|---|---|---|---|---|
| `coordax.Field` | ⓪ structure | class | coordax (not pinned) | model code, analyses |
| `AffineGrid` | ⓪ structure | static coordinate | geoarray | `to_coordax`, `from_coordax`, `cx.from_xarray` |
| `StaggeredAxis` | ⓪ structure | static coordinate | gridax | the same, in gridax |
| `FieldAdapter` | ① primitive | adapter | pipekit-array | every pipekit dim function |
| `GeoArray.to_coordax`, `geoarray.from_coordax` | ① primitive | function | geoarray | users at the lane edge |
| `CField.to_coordax`, `gridax.from_coordax` | ① primitive | function | gridax | model code |
:::

```mermaid
flowchart LR
  DA["xr.DataArray"] -->|"cx.from_xarray(coord_types)"| F["coordax.Field<br/>AffineGrid · StaggeredAxis · LabeledAxis"]
  F -->|"to_xarray()"| DA
  G["GeoArray<br/>leaf transform"] -->|"to_coordax()"| F
  F -->|"from_coordax()"| G
  C["CField<br/>static stagger"] -->|"to_coordax()"| F
  F -->|"from_coordax()"| C
  R["pipekit adapter registry"] --- G
  R --- C
  R --- D["DimArray"]
  R ---|"FieldAdapter, lazy"| F
```

### Protocols

**`FieldAdapter`** implements pipekit-ops's `NamedArrayAdapter` for a fully named `Field`. `dims` refuses a `Field` with positional axes, because pipekit's functions name every axis. `labels` reads `LabeledAxis` ticks. `isel` calls `Field.isel`. `rewrap` keeps the coordinates of the dims that kept their size. `check_compatible` compares the coordinates of shared dims and raises on any difference, which is how a U and a T field refuse to combine. It is registered with `register_lazy_adapter("coordax", …)`: the prefix has no trailing dot, because coordax sets `Field.__module__` to `"coordax"`.

**`AffineGrid(Coordinate)`** is frozen and registered static. It holds the six transform numbers as Python floats, the CRS as WKT, and the grid's size, on dims `(y, x)`. `to_xarray` writes `x` and `y` centres and a scalar `spatial_ref` with `crs_wkt`, `spatial_ref` and `GeoTransform`, exactly as `GeoArray.to_xarray` does (LL-F1). `from_xarray` matches `(y, x)` with a `spatial_ref` and reads them back. It normalises the transform when built, so equal grids compare equal.

**`StaggeredAxis(Coordinate)`** is frozen and registered static: a dim name, a size and an xgcm position (`center`, `left`, `right`, `outer`, `inner`). Its `_isel` keeps the position. Its `to_xarray` and `from_xarray` use the `axis` and `c_grid_axis_shift` attributes that `CField.to_xarray` writes.

**Converters.** `to_coordax` builds a `Field` whose coordinates carry the carrier's static metadata. `from_coordax` reads them back and takes as keyword arguments what a `Field` cannot hold (`fill_value`, `attrs` for a `GeoArray`). A `GeoArray` with a batched transform has no `AffineGrid`, so `to_coordax` raises for it and names `isel` on the batch dims.

### Layout

```
pipekit/packages/pipekit-array/src/pipekit_array/bridges/coordax.py   # FieldAdapter, registered lazily
geotoolz/packages/geotoolz-array/src/geoarray/interop/coordax.py      # AffineGrid, to_coordax, from_coordax
gridax/packages/gridax/src/gridax/_src/fields/coordax.py              # StaggeredAxis, to_coordax, from_coordax
```

Each module imports coordax at its top and is imported only when a `Field` reaches it, or when the user imports it. Each package gains a `coordax` extra pinned to `coordax>=0.2.9,<0.3`.

## API proposal

The sketches follow the house code-sketch form: a shapes header, then above each line its status, its equation and its shape.

### pipekit-array: a `Field` is a carrier

```python
import coordax as cx
import jax.numpy as jnp
import pipekit_array as pa

# Shapes: (member, latitude, longitude) = (3, 360, 480); GLORYS at 1/12°
# Units:  η m

# not pinned (coordax)
eta = cx.from_xarray(glorys_ensemble.zos)            # DataArray → Field (member, latitude, longitude)  m

# proposed (CX-D2)
# η̄(φ) = mean over λ of η(φ, λ)
# (member, latitude, longitude) → (member, latitude)  m
eta_zonal = pa.reduce(eta, jnp.nanmean, "longitude")

# proposed (CX-D2)
# (member, latitude, longitude) → (2, latitude, longitude), member ticks kept
first_two = pa.isel(eta, member=[0, 1])
```

Nothing is imported until `eta` reaches `pa.reduce`, which loads `pipekit_array.bridges.coordax` through the lazy registration.

### geoarray: a georeferenced grid as a coordax coordinate

```python
import geoarray
from geoarray.interop.coordax import AffineGrid

# Shapes: (band, y, x) = (4, 1000, 1000); Sentinel-2 at 20 m
# Units:  ρ reflectance (1)

# proposed (CX-D3)
# τ = (a, b, c, d, e, f) and the CRS become one static coordinate on (y, x)
# GeoArray (band, y, x) → Field (band, y, x)
field = scene.to_coordax()

# proposed (CX-D3)
# the same τ and CRS, read back exactly; fill and attrs passed in, as a Field has neither
# Field (band, y, x) → GeoArray (band, y, x)
scene_again = geoarray.from_coordax(field, fill_value=scene.fill_value, attrs=scene.attrs)

# proposed (CX-D3)
# xarray's spatial_ref and GeoTransform read into an AffineGrid
# DataArray (band, y, x) → Field (band, y, x)
field = cx.from_xarray(da, coord_types=(AffineGrid, cx.LabeledAxis, cx.DummyAxis))
```

### gridax: a C-grid position as a coordax coordinate

```python
import gridax
from gridax.fields import StaggeredAxis

# Shapes: (y, x) = (122, 162) with the ghost ring
# Units:  u m s⁻¹, h m

# proposed (CX-D3)
# u at U: x is StaggeredAxis("x", 162, "right"), y is StaggeredAxis("y", 122, "center")
# CField (y, x) at U → Field (y, x)
u_field = u.to_coordax()

# not pinned (coordax)
# raises ValueError: x at "right" is not x at "center"
uh = u_field * h.to_coordax()

# proposed (CX-D3)
# Field (y, x) → CField (y, x) at U
u_again = gridax.from_coordax(u_field)
```

### What option B would look like, for comparison

```python
# proposed (option B, only if CX-O1 is answered no)
# import geoarray imports JAX; NumPy data becomes JAX on the first operator
@dataclasses.dataclass(frozen=True)
class GeoArray:
    field: cx.Field           # names and band labels; a leaf
    transform: Float[Array, "*batch 6"]   # float64 leaf, beside the Field
    crs: pyproj.CRS            # static
    fill_value: float | None   # static
```

`DimArray` would be a `Field` with `LabeledAxis` coordinates, and `CField` a `Field` with `StaggeredAxis` coordinates. Every consumer would keep its imports, but would get coordax's operators and plain-array rule.

## Usage examples

These are sketches of how the API composes; none of them runs until the steps below land.

**A thickness flux in model code, checked by position.**

```python
import jax

# Shapes: (y, x) = (122, 162) with the ghost ring
# Units:  h m, u m s⁻¹, h u m² s⁻¹


@jax.jit
def thickness_flux_x(h, u, grid):
    # today (gridax)
    # h at U: (hᵢ + hᵢ₊₁) / 2 along x
    # CField (y, x) at T → CField (y, x) at U
    h_u = gridax.interpolate(h, grid, dst="U")

    # proposed (CX-D3)
    # F = h u at U; h at T times u at U would raise
    # Field (y, x) at U
    flux = h_u.to_coordax() * u.to_coordax()

    # proposed (CX-D3)
    # Field (y, x) → CField (y, x) at U
    return gridax.from_coordax(flux)
```

`gridax.combine(jnp.multiply, h_u, u)` does the same today with the same check. What coordax adds is the operator syntax and `cmap`, so the gain grows with the number of terms in a function. gridax's operators keep taking `CField`s; model code converts at its edges (CX-O3). Inside the function, a plain array added to a `Field` gains a positional axis rather than broadcasting, so model code passes plain arrays through `cx.field` with their names first.

**Patches stay on `GeoArray`; coordax sees one scene.**

```python
# today (geopatcher)
# one compile for the batch: the transforms are a (patch, 6) leaf
# GeoArray (band, y, x) → GeoArray (patch, band, y_p, x_p)
patches = patcher.split(scene)

# today (geoops)
cloud_mask = jax.jit(jax.vmap(detect_clouds))(patches)

# proposed (CX-D3)
# one scene, one static grid, for model code that wants coordinate values in the trace
# GeoArray (band, y, x) → Field (band, y, x)
field = scene.to_coordax()
```

**A coordax user hands a `Field` to the stack.**

```python
# proposed (CX-D2)
# pipekit's dim functions on a Field that never was a carrier
# (time, latitude, longitude) → (time, latitude, longitude, window)
windows = pa.window(neuralgcm_output, longitude=5)
```

## Decisions

All proposed on 4 Dec 2026; none is decided.

| ID | Decision | Main reason |
|---|---|---|
| CX-D1 | coordax is a peer of the three carriers behind optional extras (option C), not their base class or storage | the prototype measured that A and B break no-JAX imports and the NumPy and dask backends, and A also breaks batched georeferences |
| CX-D2 | coordax's `Field` joins pipekit's adapter registry as a fifth carrier, in `pipekit_array.bridges.coordax`, registered lazily | every dim function then works on a `Field` for about 25 lines, and pipekit imports nothing until a `Field` arrives |
| CX-D3 | geoarray owns `AffineGrid` and gridax owns `StaggeredAxis`, each with `to_coordax` and `from_coordax`, behind a `coordax` extra | the package that owns the metadata owns its coordinate and its xarray convention; the round trip of the transform and CRS was exact |
| CX-D4 | `from_coordax` takes what a `Field` cannot hold (fill value, attrs) as arguments, and `to_coordax` raises on a batched transform | a `Field` has no attrs, and a static grid cannot hold a batch |
| CX-D5 | GA-T4 and LL-G2 stand for `GeoArray`, with the leaf-beside form recorded as working | P2 confirmed a compile per origin and no batching for a static grid; the reason LL-G2 gave for rejecting the leaf-beside form does not hold |

## Open questions

| ID | Question | Recommended |
|---|---|---|
| CX-O1 | Do the three carriers keep NumPy-only installs and the dask backend? | Yes. gridax's package docstring promises that "a NumPy-only install can describe the grid a model ran on", and `tests/test_numpy_only.py` checks it; pipekit-array's dask path serves lazy cubes. If the answer is no, option B becomes viable, and this page's steps change to the B list below. |
| CX-O2 | Should coordax wait for a user, as LL-G said ("only when somax or vardax ask")? | Ship CX-D2 now, because it is small and makes `Field`s from outside the stack usable; ship CX-D3 when sesmax's first model function on `Field`s is written. |
| CX-O3 | Where do operators on `Field`s live: does gridax grow `Field` overloads, or does model code convert at its edge? | Convert at the edge. Overloads double gridax's surface for one user. |
| CX-O4 | How is coordax pinned, given that it calls itself an experiment and deprecated `cx.wrap` within 0.2? | `coordax>=0.2.9,<0.3` in each extra, and a weekly CI job against the latest release. |
| CX-O5 | Does `AffineGrid` compare with geoarray's 10⁻⁹ pixel tolerance, or normalise and compare exactly? | Normalise on construction (round the origin to a fixed fraction of the pixel) and compare exactly, as coordax expects of a hashable coordinate. |
| CX-O6 | Should the background page on carriers present coordax as the fifth carrier once CX-D2 ships? | Yes, with the measured limits of this page. |

## Steps

Each step is one issue, with its oracle and its gate. S1 and S2 can run in parallel after S0.

| Step | Repo | Work | Oracle | Gate |
|---|---|---|---|---|
| S0 | pipekit | `pipekit_array.bridges.coordax.FieldAdapter`, its lazy registration and the `coordax` extra | every dim function gives the same data on a `Field` as on a `DimArray` of the same values (`pipekit_array.testing.assert_matches_oracle`); `import pipekit_array` still loads neither JAX nor coordax | CX-D1, CX-D2 |
| S1 | gridax | `StaggeredAxis`, `CField.to_coordax`, `gridax.from_coordax`, the `coordax` extra | `from_coordax(to_coordax(f))` equals `f` for every point; U × T raises; `tests/test_numpy_only.py` stays green | S0 released, CX-D3 |
| S2 | geotoolz | `geoarray.interop.coordax`: `AffineGrid`, `to_coordax`, `from_coordax` | GG1 of the labeled lane: `from_coordax(to_coordax(g))` equals `g` given its fill and attrs; transform and CRS exact through `cx.from_xarray` with `AffineGrid`; a batched transform raises | S0 released, CX-D3, CX-D4 |
| S3 | geostack | the carrier pages show coordax as the fifth carrier; GA-T4 and LL-G2 point here | the docs build | S0, CX-O6 |
| S4 | sesmax | one model function written on `Field`s, behind the extra | equal to the `CField` version to float32 round-off | S1, CX-O2 |

**If CX-O1 is answered no (option B):** B0 pipekit-array stores a `Field` in `DimArray` and drops dask; B1 gridax makes `CField` a `Field` with `StaggeredAxis` coordinates and deletes `test_numpy_only.py`; B2 geoarray stores a `Field` beside its transform leaf; B3 sesmax audits every plain-array operand of a located field. Each consumer's tests are the oracle.

## What it does not do

| Not here | Where instead |
|---|---|
| lazy, by-value and many-file work | xarray and xrops ([labeled lane](./labeled_lane.md)) |
| per-pixel and per-point geometry in a `Field` | `GeoSwath` and `GeoPoints`, which stay geoarray's |
| changes to coordax | none needed |
| operators on `Field`s in gridax or geoops | model code converts at its edge (CX-O3) |

## References

- coordax: [repository](https://github.com/neuralgcm/coordax) and [documentation](https://coordax.readthedocs.io/), read at 0.2.9.
- xgcm's grid positions: [documentation](https://xgcm.readthedocs.io/), the convention gridax's `to_xarray` writes.
- [geoarray](./geoarray.md), decisions GA-A2, GA-B1 and GA-T4; [labeled lane](./labeled_lane.md), LL-F1, LL-G1 and LL-G2.
- pipekit-array's decision A9 (`packages/pipekit-array/docs/design/decisions.md` in pipekit), which keeps `DimArray` free of coordinate values.
- gridax's `docs/fields.md`, on why `CField` has no operators and no grid.
- [Carrier arrays](../background/carrier_arrays.md), which introduces coordax's `Field` as a candidate carrier.
