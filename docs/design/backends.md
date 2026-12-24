---
title: "Backends: which operators run on JAX, SciPy or Rust"
subtitle: "Design · seven rules that place an operator by where it sits in the run, not by which library owns it"
short_title: Backends
description: "The rules for choosing an operator's backend across the GeoStack: JAX inside the compiled loop or where a gradient must pass, one array-API version for plain array maths, SciPy for work done once per field or with irregular shapes, and an existing Rust-backed package as an optional engine. Includes the three ways to cross into JAX, the rules on the role ladder and the six-step cycle, and every class of operator sorted."
date: 2026-12-24
keywords:
  - backends
  - JAX
  - SciPy
  - Rust
  - gap filling
  - data loading
numbering:
  heading_1: true
  heading_2: true
  figure: true
  table: true
  code: true
---

(design-backends)=
## Decision

**An operator's backend follows from where it sits in the run, not from which library owns it.**
It belongs in JAX when it repeats inside a compiled loop, or when a gradient must pass through it.
Everything before and after that loop stays on NumPy, SciPy or a Rust-backed package.

Take a sea-surface temperature (SST) emulator.
Filling the cloud gaps happens once per image and nothing learns through it, so the fill runs on SciPy.
The network step happens thousands of times and needs a gradient, so it runs on JAX.

```text
BEFORE · once per field          COMPILED LOOP · many times         AFTER · once per result
NumPy, SciPy, Rust-backed        JAX, jit + grad                    NumPy, SciPy
read · mask · fill · patch  ──▶  model step · H(x) · loss · ∇  ──▶  stitch · score · plot
                             │
                  one named crossing: a batch,
                  a set of weights, or a wrapped call
```

This page widens the test in [geoarray, "When to jit"](./geoarray.md) from geoops operators to the whole stack, and amends decision 1 of [functax](./libraries/functax.md).

(design-backends-rules)=
## The rules

Apply BE-D1 to BE-D3 in order and stop at the first that fits.
BE-D4 can then replace SciPy or GDAL inside BE-D3.
BE-D5 to BE-D7 always hold.

| ID | Rule | What it means |
| --- | --- | --- |
| BE-D1 | JAX, if it is in the loop | The operator repeats inside a compiled solve (a time step, a sampler, a training step), or a gradient must pass through it to something learned or estimated |
| BE-D2 | Both, if it is plain array maths | Formulas, stencils and reductions are written once against the array API: NumPy in gives NumPy out, JAX in gives JAX out. gridax, geophysix, radiomax and diagnostix work this way |
| BE-D3 | SciPy, if it runs once per field or its work is irregular | Neighbour searches, labelling, sorting, sparse factorisations and file reading, whose shapes depend on the data |
| BE-D4 | An existing Rust-backed Python package, when it wins on a BE-D3 job | It gives the same answer as SciPy or GDAL within a stated tolerance, and runs at least 2 times faster or removes a heavy dependency. It is an optional engine behind our operator. We write no Rust of our own |
| BE-D5 | Cross into JAX at one named place | A batch, a set of weights or a wrapped call (next section), never a silent conversion in the middle of an operator |
| BE-D6 | A change of backend passes a speed gate | On a realistic size it costs at most 1.2 times the old time and 2 times the old memory, with well-written code on both sides: JAX code is compiled as one function with fixed shapes. A gradient somebody needs is the only exception, and then the old path stays available |
| BE-D7 | The library owns the maths, whatever it runs on | A gap fill can live in functax and still be SciPy. A second backend is added only when it has a user, and the SciPy version is the reference it is tested against |

BE-D7 leaves the decision of 21 December 2026 ([#159](https://github.com/jejjohnson/geostack/issues/159)) as it is: new maths goes into the numerics libraries, and xrops adds only labels, coordinates and units.
The factors 1.2, 2 and 2 are judgement, not derived from data.

(design-backends-crossing)=
## Three ways to cross into JAX

| Crossing | How it works | Gradient | Use it for |
| --- | --- | --- | --- |
| **Batches** (default) | CPU workers read, mask, fill and patch; JAX receives finished arrays of one fixed shape | stops at the batch | training an emulator or an amortized map; any preparation with nothing to learn |
| **Weights** | SciPy or a Rust-backed package finds the neighbours and computes a sparse matrix H once; JAX only multiplies by H | flows to the field, through Hᵀ | observation operators, regridding, fills with a fixed geometry |
| **Wrapped call** (last resort) | JAX calls the host function in mid-computation, with a hand-written derivative | only what we write by hand | a trusted external solver with no JAX version |

- **Weights keep the useful gradient.** In along-track altimetry, H reads the model's sea-surface height at each satellite point. The points do not move during the assimilation, so H is built once and 4D-Var gets its gradient through Hᵀ. JAX builds the weights itself only when their settings are learned, such as a kriging length scale, or when the points move.
- **A batch removes one option.** Nothing before the crossing can be trained. A fill that later needs learning moves into the compiled part and becomes a model.
- **Most of the parts exist.** pipekit has `Prefetch`, `ThreadMap` and `ProcessMap`, and pipekit-train accepts a Grain pipeline. One documented recipe that joins them to geopatcher's patches is missing.

(design-backends-ladder)=
## On the role ladder and the six-step cycle

The backend is a strategy, rung ② of the [role ladder](./kinds_and_roles.md): it says how something is computed, not what.
So it is a setting on an operator and not a reason to split a library.

| Rung | Runs on | Example |
| --- | --- | --- |
| ⓪ Structure | either; holds arrays of both kinds | an SST field with its grid |
| ① Primitive | both, written once; SciPy if irregular | vorticity from currents; labelling eddies |
| ② Strategy | names the backend | nearest 32 points, weights built by SciPy |
| ③ Model | fitted on either; its state is plain arrays | altimeter weights; a background covariance |
| ④ Algorithm | JAX if it iterates, otherwise SciPy | 4D-Var is JAX; a one-pass gap fill is SciPy |
| ⑤ Step | declares its backends and refuses others | `Reproject`, `MatchedFilter` |
| ⑥ Recipe | holds the one crossing into JAX | read, fill, patch, then train |
| Above | never JAX | a year of granules overnight |

In the six-step cycle, the model, both inference steps and both training steps (1 to 5) run on JAX.
What feeds them does not: forcing and bathymetry are prepared by SciPy, observations arrive as batches, and the observation operator arrives as weights.
Scores follow BE-D2, because the same score is a report in step 6 and a loss in steps 3 and 5.

(design-backends-classes)=
## Every class of operator, sorted

Sorted by reading code, imports and declared backends.

### SciPy or a Rust-backed package

| Class | Lives in | Change |
| --- | --- | --- |
| Reading, cloud access, catalogs | geoproducts, geocloud, geocatalog | none; obstore and Icechunk are already Rust underneath |
| Reprojection, rasterising, vectorising | geoops.geom, geoarray | none; rasterio stays |
| Masks, morphology, labelling, segmentation | geoops, xrops | none |
| Patching, mosaics, stitching | geopatcher, geoops.compositing | none |
| Neighbour search, triangulation, cell overlaps | functax, meshax, kernellib | none for the search; keep the results reusable |
| Gap fills: scattered linear and cubic, Laplace, biharmonic, RBF, inverse distance | functax, geoops, xrops.interpolate | back to SciPy, one shared version; terrio on trial for the scattered fill |
| Climatologies, anomalies, trends, EOFs on long records | diagnostix, xrops | none; dask handles size |
| Extremes: block maxima, declustering | pyrox-xtreme | none |
| Plots, pipelines, scheduling, apps | xrops.viz, pipekit, geoapps | none |

### Both, written once

| Class | Lives in | Change |
| --- | --- | --- |
| Physics facts, constants, thermodynamics | geophysix | none |
| Radiometry, angles, calibration, spectral indices | radiomax, geoops | radiometry operators declare NumPy only; add JAX when a model needs them |
| Derivatives, fluxes, vertical remap | gridax, meshax | none |
| Ocean and atmosphere diagnostics, budgets | diagnostix | none |
| Scores and losses | diagnostix.skill | none |
| Smoothing, band-pass, wavelets, spectra | functax, diagnostix | none |
| Normalising and augmenting | geoops | none; NumPy-only augmentation is right in a loader |

### JAX

| Class | Lives in | Change |
| --- | --- | --- |
| Time stepping, quadrature inside models | integrix | none |
| Elliptic and spectral solvers inside models | gridax, spectraldiffx | none; their setup may use SciPy |
| Forward models: ocean, plume, radiative transfer | sesmax, plumax, radtrax | none; lookup tables are built outside |
| Structured linear algebra, kernels | gaussx, kernellib | none |
| Assimilation, filters, optimisers, samplers | vardax, filterax, argminax, pyrox | none |
| Networks, flows, emulators, amortized maps | geonnax, gauss_flows, pyrox | feed them from the batch recipe |
| Kriging and optimal interpolation with learned length scales | functax, pyrox, vardax | none |
| Particle tracking | tracerax | none; not compared with SciPy |

### Split: weights built outside, applied on either side

| Class | Lives in | Change |
| --- | --- | --- |
| Regridding and sampling at points | functax.interp, xrops.interpolate | a plan exports its weights, and they apply in NumPy too |
| Observation operators | vardax, functax, geoops.geom | build once, outside the solve |
| Matched filters and linear retrievals | radtrax, geoops | fit the background outside; apply on either side |

(design-backends-terrio)=
## The first Rust-backed engine: terrio, on one fill

[terrio](https://github.com/opengeos/terrio) reads, warps and grids rasters in Rust, with Python bindings and no GDAL.
Its `interpolate_na` does what `xrops.interpolate.fillnan_spatial` does through SciPy's `griddata`: it triangulates the valid pixels and interpolates inside the triangles.

- **The trial** is an optional `engine="terrio"` on `fillnan_spatial`. SciPy stays the default and the reference in the tests.
- **It waits for a release.** On 24 December 2026 the compiled fill is in terrio's source but not in version 0.15.0.
- **The version is pinned.** terrio's README says "early development" and that the API may change before 1.0.
- **The two do not match exactly.** Pixels on a regular grid can be triangulated in more than one valid way, so the tolerance is stated in the test.
- **It does not cover the other fills.** terrio has no RBF, Laplace, biharmonic or kriging fill, so those stay on SciPy. Reading and warping stay on rasterio.

:::{admonition} Sources and status
:class: dropdown
Adopted by the owner on 24 December 2026.
The timings behind the rules came from one session on four CPU cores without a GPU, so they are in the pull request that added this page and not here.
A GPU would favour JAX on large repeated array work.
:::
