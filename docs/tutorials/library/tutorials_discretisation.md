---
title: "Discretising fields: the tutorial map"
subtitle: "GeoStack · library tutorials · 22 December 2026"
short_title: "Discretising fields"
description: "How a field is held as samples on a geometry or as coefficients in a basis, and each operation on it as a linear map with an adjoint: functax's own list of 36 notebooks in 14 chapters, each with its level, its role and what you call in it."
label: "tutorials-disc"
date: "2026-12-22"
keywords: ["tutorials", "discretisation", "interpolation", "regridding", "adjoints", "transforms", "filters", "the sphere", "functax"]
---

+++ {"part": "abstract"}

A continuous field is stored as numbers in one of two ways: as samples on a geometry, or as coefficients in a basis.
This page reads the operations that move a field between those forms and between grids as linear maps with an adjoint, built once and applied many times.
Then it lists functax's 36 notebooks, from the function behind the samples to applications in the atmosphere, the ocean and on land.

+++

Each library's list was copied from its own contents page on 22 December 2026, so its chapters, numbers and tags are the ones you find there.
[Levels, roles and what you call](#library-tutorials-tags) says what the tags mean, and most of the text around the lists is from 8 December.
The list this page had before, with the key equations and the sources, is [in the history](https://github.com/jejjohnson/geostack/blob/e27578d/docs/tutorials/library/tutorials_discretisation.md).

Ownership notes.

- functax owns the expansion and the operations on it, the CRS-free geometry, the transforms, the filters and grid transfer. It is Core tier 0 and imports no other stack library, so a kernel comes in as a callable, a solver as a lineax solver and a difference operator as a lineax operator.
- Building a plan, a rule or a transform may run on the host, but applying it is pure JAX, so every row's maths runs under `jit`, `vmap` and `grad`.
- gridax, finitevolX and spectraldiffx own derivatives on grids and are taught on [the PDE page](#tutorials-pde). integrix sums rules and owns adaptive quadrature, and vardax owns assimilation with a prior covariance.

(tutorials-disc-frame)=
## Samples or coefficients, one linear map with an adjoint

A field $x(\vect{s}) \approx \sum_{d} z_d \phi_d(\vect{s})$ is held either as samples $\vect{x}$ on a geometry or as coefficients $\vect{z}$ in a basis.
Every operation functax offers takes one of these to another by a linear map $\vect{y} = \mat{A} \vect{x}$, and each map comes with its adjoint $\mat{A}^\dagger$, defined by

$$
\langle \mat{A} \vect{x}, \vect{r} \rangle_{\mat{M}_y} = \langle \vect{x}, \mat{A}^\dagger \vect{r} \rangle_{\mat{M}_x}
$$ (eq-disc-adjoint)

$$
\mat{A}^\dagger = \mat{M}_x^{-1} \mat{A}^\top \mat{M}_y
$$ (eq-disc-adjoint-matrix)

where $\mat{M}_x$ and $\mat{M}_y$ are the mass matrices of the two inner products (cell areas or a rule's weights on a diagonal, the identity for plain vectors), so $\mat{A}^\dagger = \mat{A}^\top$ when both are plain dot products.
The forward map answers the question a user asks (what does the field read at these pixels, what are its coefficients), and the adjoint is what gradients, assimilation and coarse-grid corrections need.
Each step of the curriculum adds one operation, or one place to apply them.

| Step | What changes | Examples | Owner |
| --- | --- | --- | --- |
| Geometry | where the samples live, what each cell weighs | axes, rasters, swaths, point sets, meshes | [functax chapter 1](#tutorials-disc-functax-1) |
| Interpolate | y = H𝒮x, residuals back by 𝒮ᵀHᵀ | plans, binning, RBF, kriging | functax chapters [2](#tutorials-disc-functax-2) and [3](#tutorials-disc-functax-3) |
| Differentiate | H′ from the same stencil, or ∇ of a callable | derivative plans, surface calculus | [functax chapter 4](#tutorials-disc-functax-4) |
| Filter | Bx = K(m⊙x)/(Km), its adjoint by hand | Gaussian, box, FFT, FIR | [functax chapter 8](#tutorials-disc-functax-8) |
| Transfer | P up a grid, R = M_H⁻¹PᵀM_h down | conservative remap, nested grids | [functax chapter 9](#tutorials-disc-functax-9) |
| Project | z = (ΦᵀWΦ)⁻¹ΦᵀWy, or a smoothing fit | projectors, variational fits, gap fills | [functax chapter 6](#tutorials-disc-functax-6) |
| Transform | x = Φz and z = ΦᵀWx | Chebyshev, harmonics, NUFFT, wavelets | [functax chapter 7](#tutorials-disc-functax-7) |
| The sphere | every operation on unit vectors | point sets, chord kernels, regions | [functax chapter 11](#tutorials-disc-functax-11) |
| All together | one overpass end to end | a methane map and an emission rate | [functax chapter 12](#tutorials-disc-functax-12) |

The two representations answer different questions, and most real jobs use both.

| | Samples on a geometry | Coefficients in a basis |
| --- | --- | --- |
| What is held | values $\vect{x}$ at points or cells | weights $\vect{z}$ of basis functions |
| Operations | plans, stencils, filters, conservative remaps | projection, analysis and synthesis, multipliers |
| Adjoint | a hand-written stencil or its transpose | analysis as $\gmat{\Phi}^\top \mat{W}$ of synthesis $\gmat{\Phi}$ |
| Strength | any geometry, masks and gaps, local control | operators become diagonal, truncation is compression |
| Typical geoscience job | reading a swath, gridding stations, regridding a model | band limits, spectra, smoothing on the sphere |

The samples track (functax chapters [1](#tutorials-disc-functax-1) to [4](#tutorials-disc-functax-4), [8](#tutorials-disc-functax-8) and [9](#tutorials-disc-functax-9)) builds the geometry and then each grid operation.
The coefficients track (functax chapters [6](#tutorials-disc-functax-6) and [7](#tutorials-disc-functax-7)) fits and transforms to coefficients, where many operators are multipliers.
The sphere ([functax chapter 11](#tutorials-disc-functax-11)) and the methane capstone ([functax chapter 12](#tutorials-disc-functax-12)) are where the tracks meet.

**Two representations, one bridge.** Samples and coefficients are two coordinate systems for the same field, and the transform is the map between them.
Most operations have a form on each side: a plan reads samples, a basis expansion is read from its coefficients, and a derivative is a stencil on samples or autodiff of a callable.
[functax chapter 7](#tutorials-disc-functax-7) shows that an operator diagonal in a basis (a smoother, a Laplacian) is a multiplier on coefficients, which is the idea geonnax's spectral operators learn.

**Why the weights matter.** Several of functax's adjoints live in weighted inner products, and [](#eq-disc-adjoint) says which.
Spherical-harmonic analysis $\vect{z} = \gmat{\Phi}^\top \mat{W} \vect{x}$ is the adjoint of synthesis $\gmat{\Phi}$ with $\mat{M}_x = \mat{I}$ on the coefficients and $\mat{M}_y = \mat{W}$ on the grid.
A restriction $\mat{R} = \mat{M}_H^{-1} \mat{P}^\top \mat{M}_h$ is the adjoint of a prolongation in the two grids' cell volumes.
A conservative remap's adjoint in area-weighted inner products is the conservative remap the other way.

**Where the adjoint stops.** `Pchip`, `Akima` and `Steffen` choose their slopes from the data, and the median, percentile and bilateral filters are nonlinear, so none has a fixed adjoint.
The nonlinear plans give the tangent map at the data with `linearize`, and the nonlinear filters have no plan at all.

(tutorials-disc-functax)=
## functax: Between the samples (36 notebooks)

These are functax's own chapters and notebooks, with functax's numbers, so 1.1 is the same notebook here and there.
[functax's page](https://jejjohnson.github.io/functax/tutorials/) is the source: it also gives each chapter's objectives and equations, and lists what has to be built first.
★ marks its core path, and ⚒ a notebook that needs code we don't have yet.

:::{dropdown} The contents as a tree
```text
L1    sentence                Between the samples (36)        ★ = core path, ⚒ = needs new code
                              ├── I · A field is a function (4): what do the numbers stand for?
L2    noun                    │   └── 1  Samples and coefficients
L3  ◐ noun         structure  │       ├── ★ 1.1  The ocean has a temperature everywhere, the satellite saw 10,000 pixels: samples, the function behind them, and two ways to store it  [sea surface temperature]
L3  ○ noun         structure  │       ├── ★ 1.2  Where do the pixels sit? Axes, rasters, and a weather model's curved grid, with no CRS  [WRF winds]
L3  ○ noun         structure  │       ├──   1.3  Floats that drift, stations that don't: point sets, distances, padding and triangle meshes  [Argo floats]
L3  ○ noun         primitive  │       └──   1.4  A current has a direction: east-north-up frames and tangent vectors on a round planet  [ocean drifters]
                              ├── II · Read it anywhere (9): what is the field between the samples?
L2    verb                    │   ├── 2  Plans
L3  ◐ noun         strategy   │   │   ├── ★ 2.1  Read once, apply a thousand times: a plan, its adjoint, and the dot-product test  [sea-surface height beside a coast]
L3  ◐ adverb       strategy   │   │   ├── ★ 2.2  Off the edge and over the gap: policies, splines, and cubics that overshoot  [humidity profile]
L3  ◐ adverb       structure  │   │   ├──   2.3  Targets that move: an interpolant inside the time loop, composed and windowed plans, and your own scheme  [ocean drifters]
L3  ○ verb                    │   │   ├──   2.4  Read it backwards: which water level gives this discharge?  ⚒  [river rating curve]
L3  ○ adjective               │   │   └──   2.5  Over the pole, and no new highs: reads that cross the pole and a limiter  ⚒  [Arctic sea ice]
L2    verb                    │   ├── 3  Scattered data
L3  ◐ adverb       strategy   │   │   ├── ★ 3.1  Particles to a map: triangles, inverse distance, and binning as the adjoint of sampling  [particles to a concentration]
L3  ◐ noun phrase  strategy   │   │   └── ★ 3.2  A map with error bars: radial bases, kriging, and a plan read as a Gaussian  [rain gauges]
L2    verb                    │   └── 4  Slopes
L3  ○ noun         structure  │       ├──   4.1  The slope of the sea surface is the current: derivative plans and their adjoints  [sea-surface height]
L3  ○ verb         primitive  │       └── ★ 4.2  Gradient, divergence and curl of a field you can call, and an exact Laplacian against a stencil  [winds]
                              ├── III · Fit it (6): what are the coefficients?
L2    noun                    │   ├── 5  Bases
L3  ○ verb         primitive  │   │   ├── ★ 5.1  How many basis functions? Least squares, Galerkin projection and ringing  [CO₂ seasonal cycle]
L3  ○ noun         setup      │   │   ├──   5.2  Bases for a round planet and from the data: harmonics, needlets, Slepian, EOFs, graph and mesh modes  [sea surface temperature]
L3  ○ adjective    setup      │   │   ├──   5.3  A current that cannot pile up water: divergence-free and curl-free bases  [ocean currents]
L3  ○ noun         setup      │   │   └──   5.4  Bases with knobs: random Fourier, seasonal, radial and Gabor features  [wind forcing an ocean model]
L2    verb                    │   └── 6  A fit is an operator
L3  ◐ adverb       strategy   │       ├── ★ 6.1  Tracks to a map: a plan, a roughness penalty, and a solve that never builds a matrix  [along-track sea level]
L3  ○ verb         primitive  │       └──   6.2  How smooth? Choosing the weight by its gradient, and filling the gaps a cloud left, round the globe  [sea surface temperature]
                              ├── IV · Change the coordinates (4): what does the field look like as coefficients?
L2    verb                    │   └── 7  Transforms
L3  ○ verb         structure  │       ├── ★ 7.1  Analysis and synthesis: Chebyshev and Fourier transforms, and a series read as a plan  [temperature profile]
L3  ○ noun         structure  │       ├── ★ 7.2  A spectrum of the whole planet: spherical harmonics, band limits, and operators that turn diagonal  [surface temperature]
L3  ○ adjective    primitive  │       ├──   7.3  A tide gauge with gaps: the Fourier transform of scattered samples  [tide gauge]
L3  ○ noun         primitive  │       └──   7.4  When does El Niño ring? Wavelets in time and on a field  [Niño 3.4]
                              ├── V · Smooth it (3): how do you blur without bleeding onto land?
L2    verb                    │   └── 8  Filters
L3  ○ verb         primitive  │       ├── ★ 8.1  Smoothing up to a coast: Gaussian and box filters as normalised convolution  [sea surface temperature]
L3  ○ noun         structure  │       ├── ★ 8.2  The instrument blurs the scene: a filter plan, its adjoint, and a gradient through both  [methane point-spread function]
L3  ○ adverb       primitive  │       └──   8.3  Wide, banded, zero-phase or robust: Fourier, time and nonlinear filters  [sea level]
                              ├── VI · Move it (2): how do you change grids without losing water?
L2    verb                    │   └── 9  Transfer
L3  ◐ adjective    strategy   │       ├── ★ 9.1  Emissions live in cells, not at points: conservative remapping, up to a coast and off a swath  [methane emission inventory]
L3  ○ verb         setup      │       └──   9.2  Coarse and fine together: prolongation, restriction, and a two-grid solve  [streamfunction from vorticity]
                              ├── VII · Add it up (2): how much is in there?
L2    noun                    │   └── 10 Weights as data
L3  ◐ noun         setup      │       ├──   10.1 functax builds the weights, others sum them: rules on an interval and a sensor's band  [a sensor's spectral band]
L3  ◐ noun         primitive  │       └── ★ 10.2 Cells, transects and boundaries: areas no one should work out by hand, and the flux through a strait  [ocean strait]
                              ├── VIII · On a round planet (2): what changes on the sphere?
L2    noun                    │   └── 11 The sphere
L3  ◐ noun         primitive  │       ├── ★ 11.1 Which points, which weights? Point sets on the sphere, and kernels by chord distance  [Argo floats]
L3  ○ noun         setup      │       └──   11.2 A region, not the globe: polygons, masks, areas and Slepian bases  [Greenland ice]
                              └── IX · Put it to work (4): does it hold up on a real problem?
L1    sentence                    ├── 12 Atmosphere
L1  ◐ sentence     strategy       │   ├── ★ 12.1 Map the methane from one overpass: plan, adjoint, variational fit and integral  [methane plume]
L1  ○ sentence     setup          │   └── ★ 12.2 An emission rate from transects at any angle to the grid  [methane plume]
L1    sentence                    ├── 13 Ocean
L1  ○ sentence     strategy       │   └──   13.1 From altimeter tracks to a map of sea level, and on to the currents  [along-track sea level]
L1    sentence                    └── 14 Land
L1  ○ sentence     strategy           └──   14.1 From rain gauges to a catchment's total: kriging, a model grid, and a basin mask  [rain gauges]
```
:::

### Part I · A field is a function

*What do the numbers stand for?*

(tutorials-disc-functax-1)=
#### 1 · Samples and coefficients

**Level 2 · noun.** The samples, and the grid or points they sit on. [The chapter in functax](https://jejjohnson.github.io/functax/tutorials/#fx-ch1).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 1.1 ★ | The ocean has a temperature everywhere, the satellite saw 10,000 pixels: samples, the function behind them, and two ways to store it | noun | `RectilinearGrid` (structure) | sea surface temperature | samples against coefficients, one field two ways, what each costs | rework, quickstart |
| 1.2 ★ | Where do the pixels sit? Axes, rasters, and a weather model's curved grid, with no CRS | noun | `CurvilinearGrid` (structure) | WRF winds | axes that wrap, a raster in six numbers, a curved grid found by search and Newton steps, no CRS | new |
| 1.3 | Floats that drift, stations that don't: point sets, distances, padding and triangle meshes | noun | `Points` (structure) | Argo floats | points with padding, distances in the plane and on the sphere, a triangle mesh | new |
| 1.4 | A current has a direction: east-north-up frames and tangent vectors on a round planet | noun | `enu_basis` (primitive) | ocean drifters | east, north and up, vectors in space, a current on the globe | new |

### Part II · Read it anywhere

*What is the field between the samples?*

(tutorials-disc-functax-2)=
#### 2 · Plans

**Level 2 · verb.** Read the field anywhere, and send the misfit home. [The chapter in functax](https://jejjohnson.github.io/functax/tutorials/#fx-ch2).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 2.1 ★ | Read once, apply a thousand times: a plan, its adjoint, and the dot-product test | noun | `Linear` (strategy) | sea-surface height beside a coast | build once and apply many times, H and its transpose, the dot-product test, land by renormalising | rework, interpolation |
| 2.2 ★ | Off the edge and over the gap: policies, splines, and cubics that overshoot | adverb | `Policies` (strategy) | humidity profile | off the edge, over a gap, splines that overshoot, monotone cubics | rework, interpolation |
| 2.3 | Targets that move: an interpolant inside the time loop, composed and windowed plans, and your own scheme | adverb | `Interpolant` (structure) | ocean drifters | an interpolant inside the loop, plans in a row, a window, a scheme of your own | rework, interpolation |
| 2.4 | Read it backwards: which water level gives this discharge? | verb | — | river rating curve | a monotone curve read backwards, from flow to level | new ⚒ |
| 2.5 | Over the pole, and no new highs: reads that cross the pole and a limiter | adjective | — | Arctic sea ice | across the pole of a lon-lat grid, a limiter, no new extremes | new ⚒ |

(tutorials-disc-functax-3)=
#### 3 · Scattered data

**Level 2 · verb.** Grid scattered data, and say how far to trust the map. [The chapter in functax](https://jejjohnson.github.io/functax/tutorials/#fx-ch3).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 3.1 ★ | Particles to a map: triangles, inverse distance, and binning as the adjoint of sampling | adverb | `Binning` (strategy) | particles to a concentration | triangles, inverse distance, bins, gridding as the transpose of sampling | rework, gridding |
| 3.2 ★ | A map with error bars: radial bases, kriging, and a plan read as a Gaussian | noun phrase | `Kriging` (strategy) | rain gauges | radial bases, kriging, the nugget, a variance and samples from the map | rework, gridding |

(tutorials-disc-functax-4)=
#### 4 · Slopes

**Level 2 · verb.** Take the slope of a field. [The chapter in functax](https://jejjohnson.github.io/functax/tutorials/#fx-ch4).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 4.1 | The slope of the sea surface is the current: derivative plans and their adjoints | noun | `DerivativePlan` (structure) | sea-surface height | the slope as a plan, its adjoint, currents from sea level | new |
| 4.2 ★ | Gradient, divergence and curl of a field you can call, and an exact Laplacian against a stencil | verb | `laplacian` (primitive) | winds | gradient, divergence, curl and Laplacian of a callable, on the plane and the sphere, a stencil checked | new |

### Part III · Fit it

*What are the coefficients?*

(tutorials-disc-functax-5)=
#### 5 · Bases

**Level 2 · noun.** The functions a field is made of. [The chapter in functax](https://jejjohnson.github.io/functax/tutorials/#fx-ch5).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 5.1 ★ | How many basis functions? Least squares, Galerkin projection and ringing | verb | `least_squares` (primitive) | CO₂ seasonal cycle | least squares, Galerkin projection, how many functions, ringing at the ends | new |
| 5.2 | Bases for a round planet and from the data: harmonics, needlets, Slepian, EOFs, graph and mesh modes | noun | `real_spherical_harmonics` (setup) | sea surface temperature | harmonics, needlets, Slepian functions, EOFs, the modes of a graph or a mesh | new |
| 5.3 | A current that cannot pile up water: divergence-free and curl-free bases | adjective | `divfree_basis` (setup) | ocean currents | a streamfunction basis, currents with no divergence, a constraint built in | new |
| 5.4 | Bases with knobs: random Fourier, seasonal, radial and Gabor features | noun | `rff_forward` (setup) | wind forcing an ocean model | random Fourier features, seasonal harmonics, bumps and Gabor atoms with knobs | new |

(tutorials-disc-functax-6)=
#### 6 · A fit is an operator

**Level 2 · verb.** Fit the smoothest field that agrees with the data. [The chapter in functax](https://jejjohnson.github.io/functax/tutorials/#fx-ch6).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 6.1 ★ | Tracks to a map: a plan, a roughness penalty, and a solve that never builds a matrix | adverb | `Variational` (strategy) | along-track sea level | a plan and a roughness, conjugate gradients, nothing built as a matrix | rework, methane, stage 2 |
| 6.2 | How smooth? Choosing the weight by its gradient, and filling the gaps a cloud left, round the globe | verb | `fill_gaps` (primitive) | sea surface temperature | the weight chosen by its gradient, harmonic and biharmonic fills, a grid that wraps | new |

### Part IV · Change the coordinates

*What does the field look like as coefficients?*

(tutorials-disc-functax-7)=
#### 7 · Transforms

**Level 2 · verb.** Change to the coordinates where the operator is simple. [The chapter in functax](https://jejjohnson.github.io/functax/tutorials/#fx-ch7).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 7.1 ★ | Analysis and synthesis: Chebyshev and Fourier transforms, and a series read as a plan | verb | `ChebyshevTransform1D` (structure) | temperature profile | synthesis and analysis, Lobatto and Gauss nodes, a series as a plan | new |
| 7.2 ★ | A spectrum of the whole planet: spherical harmonics, band limits, and operators that turn diagonal | noun | `SphericalHarmonicTransform` (structure) | surface temperature | analysis as a weighted transpose, the band limit, power by degree, smoothing as a multiplier, needlets | new |
| 7.3 | A tide gauge with gaps: the Fourier transform of scattered samples | adjective | `nonuniform_rfft` (primitive) | tide gauge | weights at irregular samples, gaps, truncation | new |
| 7.4 | When does El Niño ring? Wavelets in time and on a field | noun | `cwt` (primitive) | Niño 3.4 | mother wavelets, scale against period, the cone of influence, a field in scale and angle | new |

### Part V · Smooth it

*How do you blur without bleeding onto land?*

(tutorials-disc-functax-8)=
#### 8 · Filters

**Level 2 · verb.** Smooth, with weights that know about the coast. [The chapter in functax](https://jejjohnson.github.io/functax/tutorials/#fx-ch8).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 8.1 ★ | Smoothing up to a coast: Gaussian and box filters as normalised convolution | verb | `gaussian_filter` (primitive) | sea surface temperature | Gaussian and box filters, SciPy parity, normalised convolution, a coast kept sharp | new |
| 8.2 ★ | The instrument blurs the scene: a filter plan, its adjoint, and a gradient through both | noun | `GaussianFilter` (structure) | methane point-spread function | a filter as a plan, edges and masks break symmetry, a gradient through the adjoint | new |
| 8.3 | Wide, banded, zero-phase or robust: Fourier, time and nonlinear filters | adverb | `band_pass` (primitive) | sea level | FFT filters, band-pass by wavenumber, zero phase in time, median and bilateral | new |

### Part VI · Move it

*How do you change grids without losing water?*

(tutorials-disc-functax-9)=
#### 9 · Transfer

**Level 2 · verb.** Move a density from one set of cells to another. [The chapter in functax](https://jejjohnson.github.io/functax/tutorials/#fx-ch9).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 9.1 ★ | Emissions live in cells, not at points: conservative remapping, up to a coast and off a swath | adjective | `Conservative` (strategy) | methane emission inventory | overlaps of cells, totals kept, a coastal mean, a swath onto a lon-lat grid | rework, regridding |
| 9.2 | Coarse and fine together: prolongation, restriction, and a two-grid solve | verb | `conservative_transfer` (setup) | streamfunction from vorticity | nested grids, restriction as the adjoint of prolongation, a coarse-grid correction | new |

### Part VII · Add it up

*How much is in there?*

(tutorials-disc-functax-10)=
#### 10 · Weights as data

**Level 2 · noun.** The weights that turn samples into a total. [The chapter in functax](https://jejjohnson.github.io/functax/tutorials/#fx-ch10).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 10.1 | functax builds the weights, others sum them: rules on an interval and a sensor's band | noun | `gauss_legendre` (setup) | a sensor's spectral band | Gauss–Legendre, Clenshaw–Curtis, trapezoid and Simpson, what each gets exactly right, weights handed on | rework, quadrature |
| 10.2 ★ | Cells, transects and boundaries: areas no one should work out by hand, and the flux through a strait | noun | `cell_area` (primitive) | ocean strait | cell areas in the plane and on the sphere, axes in the right order, lengths and normals on a curve | rework, quadrature |

### Part VIII · On a round planet

*What changes on the sphere?*

(tutorials-disc-functax-11)=
#### 11 · The sphere

**Level 2 · noun.** A round planet, or a region of it. [The chapter in functax](https://jejjohnson.github.io/functax/tutorials/#fx-ch11).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 11.1 ★ | Which points, which weights? Point sets on the sphere, and kernels by chord distance | noun | `chord_distance` (primitive) | Argo floats | Gauss–Legendre, HEALPix, Fibonacci and the icosphere, chord against great circle, kriging on the sphere | rework, quadrature |
| 11.2 | A region, not the globe: polygons, masks, areas and Slepian bases | noun | `slepian_region_basis` (setup) | Greenland ice | an outline as a mask and an area, concentration in a region, the Shannon number | new |

### Part IX · Put it to work

*Does it hold up on a real problem?*

(tutorials-disc-functax-12)=
#### 12 · Atmosphere

**Level 1 · sentence.** From one methane overpass to a mass and an emission rate. [The chapter in functax](https://jejjohnson.github.io/functax/tutorials/#fx-ch12).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 12.1 ★ | Map the methane from one overpass: plan, adjoint, variational fit and integral | sentence | `Variational` (strategy) | methane plume | cloud-free pixels, the adjoint test, the map and its mass | rework, methane |
| 12.2 ★ | An emission rate from transects at any angle to the grid | sentence | `trace_plan` (setup) | methane plume | transects at any angle, normals downwind, which way the trace walks | new |

(tutorials-disc-functax-13)=
#### 13 · Ocean

**Level 1 · sentence.** From altimeter tracks to a map of sea level, and on to the currents. [The chapter in functax](https://jejjohnson.github.io/functax/tutorials/#fx-ch13).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 13.1 | From altimeter tracks to a map of sea level, and on to the currents | sentence | `Variational` (strategy) | along-track sea level | tracks to a map, slopes to currents, smoothing for the derivative | new |

(tutorials-disc-functax-14)=
#### 14 · Land

**Level 1 · sentence.** From rain gauges to a catchment's total. [The chapter in functax](https://jejjohnson.github.io/functax/tutorials/#fx-ch14).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 14.1 | From rain gauges to a catchment's total: kriging, a model grid, and a basin mask | sentence | `Kriging` (strategy) | rain gauges | gauges to a map with an error bar, a model grid, a catchment by its outline | new |

(tutorials-disc-elsewhere)=
## Owned elsewhere

- **Summing a rule, scans and adaptive quadrature**: integrix, from its [chapter 1](#tutorials-integ-integrix-1) on [the integration page](#tutorials-integ). The rules themselves are functax's, in [chapter 10](#tutorials-disc-functax-10).
- **Derivatives of gridded fields** by finite differences, finite volumes or spectral methods: gridax, finitevolX and spectraldiffx, on [the PDE page](#tutorials-pde). functax differentiates its own interpolants and callables only.
- **Kernels, spectral densities and variograms**: kernellib chapters [2](#tutorials-gp-kernellib-2), [12](#tutorials-gp-kernellib-12) and [13](#tutorials-gp-kernellib-13) on [the GP page](#tutorials-gp-kernellib); functax takes a kernel as a callable.
- **Optimal interpolation, 3DVar and GP regression** with a prior covariance: [vardax chapter 4](#tutorials-var-vardax-4) on [the variational page](#tutorials-var-vardax-4) and pyrox GP chapter 3 on [the GP page](#tutorials-gp-pyrox-3).
- **The CRS, reprojection and the carriers** (rasters, xarray): geotoolz, on [the data page](#tutorials-data); functax's geometry has no CRS.
- **Earth constants and ellipsoids**: geophysix, chapters [1](#tutorials-earth-geophysix-1) and [2](#tutorials-earth-geophysix-2); functax takes the radius, the semi-major axis and the flattening as arguments.
- **Learned operators and networks on functax's bases**: geonnax chapters [1](#tutorials-nf-geonnax-1) to [14](#tutorials-nf-geonnax-14) on [the fields page](#tutorials-nf-geonnax).

(tutorials-disc-missing)=
## Missing

Reported, not written.
Nothing on functax's `origin/main` implements these.

- An inverse of the monotone 1-D interpolants (`Linear`, `Pchip`, `Steffen`), functax#190, and a monotone rational-quadratic scheme with a closed-form inverse, functax#191.
- Second-order conservative remapping: `Conservative` is first order, so a remapped field is piecewise constant within each target cell.
- Conservative remapping between unstructured cells (triangle meshes, HEALPix pixels): `Conservative` takes axes and affine, rectilinear and curvilinear grids only.
- A fast spherical-harmonic transform on grids other than Gauss–Legendre (equiangular lon-lat, HEALPix): `SphericalHarmonicTransform` is built for a Gauss–Legendre grid, and other point sets need a least-squares fit.
- A vector spherical-harmonic transform: `vector_spherical_harmonics` is a basis with no transform built on it.
