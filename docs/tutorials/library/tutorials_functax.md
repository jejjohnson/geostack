---
title: "functax: the tutorial master list"
subtitle: "GeoStack · library tutorials · 8 December 2026"
short_title: "functax"
description: "The whole functax curriculum, from a field as a function to the five operations on its expansion, each read as a linear map with an adjoint: 61 notebooks in 14 parts, with Parts 0 to 2 placed on the fields page, what is owned elsewhere and what is missing."
label: "tutorials-functax"
date: "2026-12-08"
keywords: ["tutorials", "functax", "interpolation", "adjoints", "quadrature", "transforms", "filters", "regridding", "the sphere", "operators"]
---

+++ {"part": "abstract"}

functax treats a field as a function and writes it as one expansion, and almost everything it does is one of five operations on that expansion: interpolate, differentiate, integrate, project and transform.
Each operation is a linear map with an adjoint, built once and applied many times, and this page teaches the library in that light.
Parts 0 to 2 (13 notebooks: a field as a function, fixed bases, parametrised bases) are placed on [the fields page](#tutorials-nf-functax) and only stubbed here.
Parts 3 to 13 (48 notebooks) take the geometry first, then each operation in depth, then filters, grid transfer and the sphere, and close on one methane overpass that uses all five.
Of the 48 rows in Parts 3 to 13, one exists in functax's guides (F `methane`) and 47 are new; nine items are owned elsewhere and six are missing.

+++

functax has no master list in the research notebook, so its rows carry no master-list ID, apart from the Bayesian-NN list's A.6, which sits in Part 1.
Every name below was checked against functax's `origin/main` at `7b6e0f6` (6 December 2026): the `__all__` of each public module, the README, the guides under `docs/guide`, the skill shelves and contract cards under `plugins/functax`, and the GeoStack design page `docs/design/libraries/functax.md`.
A method is written on its object, such as `plan.derivative`, and was checked in the source.

Status marks (port, new, exists, missing) are defined on [the map](#library-tutorials).
The one source code is F, for the functax guides in `docs/guide`; functax has no notebooks yet.
IDs quoted from another list carry that list's prefix, such as `[BNN A.6]`.

Ownership notes.

- functax owns the expansion and the operations on it, the CRS-free geometry, quadrature rules as data, the transforms, the filters and grid transfer. It is Core tier 0 and imports no other stack library, so a kernel comes in as a callable, a solver as a lineax solver and a difference operator as a lineax operator.
- Building a plan, a rule or a transform may run on the host, but applying it is pure JAX, so every row's maths runs under `jit`, `vmap` and `grad`.
- The guides F `quickstart`, `interpolation`, `gridding`, `regridding` and `quadrature` are claimed by Part 0 on the fields page. Parts 3 to 12 go deeper into the same modules and are new; F `methane` is the capstone, Part 13.00.
- integrix sums rules and owns adaptive quadrature, gridax, finitevolX and spectraldiffx own derivatives on grids, vardax owns assimilation with a prior covariance, and geonnax owns learned operators built on functax's bases.

(tutorials-functax-frame)=
## Five operations, each a linear map with an adjoint

A field $x(\vect{s}) \approx \sum_{d} z_d \phi_d(\vect{s})$ is held either as samples $\vect{x}$ on a geometry or as coefficients $\vect{z}$ in a basis.
Every operation functax offers takes one of these to another by a linear map $\vect{y} = \mat{A} \vect{x}$, and each map comes with its adjoint $\mat{A}^\dagger$, defined by

$$
\langle \mat{A} \vect{x}, \vect{r} \rangle_{\mat{M}_y} = \langle \vect{x}, \mat{A}^\dagger \vect{r} \rangle_{\mat{M}_x}
$$ (eq-functax-adjoint)

$$
\mat{A}^\dagger = \mat{M}_x^{-1} \mat{A}^\top \mat{M}_y
$$ (eq-functax-adjoint-matrix)

where $\mat{M}_x$ and $\mat{M}_y$ are the mass matrices of the two inner products (cell areas or a rule's weights on a diagonal, the identity for plain vectors), so $\mat{A}^\dagger = \mat{A}^\top$ when both are plain dot products.
The forward map answers the question a user asks (what does the field read at these pixels, what is its integral, what are its coefficients), and the adjoint is what gradients, assimilation and coarse-grid corrections need.
Each step of the curriculum adds one operation, or one place to apply them.

| Step | What changes | Examples | Part |
| --- | --- | --- | --- |
| A field is a function | samples against the function behind them | grids, point sets, the sphere | 0 (fields page) |
| Bases | Φ fixed or parametrised, fit z | harmonics, Slepian, EOFs, random features | 1–2 (fields page) |
| Geometry | where the samples live, what each cell weighs | axes, rasters, swaths, point sets, meshes | 3 |
| Interpolate | y = H𝒮x, residuals back by 𝒮ᵀHᵀ | plans, binning, RBF, kriging | 4–5 |
| Differentiate | H′ from the same stencil, or ∇ of a callable | derivative plans, surface calculus | 6 |
| Integrate | wᵀx, and a number spread back as r w | rules, cell areas, curves | 7 |
| Project | z = (ΦᵀWΦ)⁻¹ΦᵀWy, or a smoothing fit | projectors, variational fits, gap fills | 8 |
| Transform | x = Φz and z = ΦᵀWx | Chebyshev, harmonics, NUFFT, wavelets | 9 |
| Filter | Bx = K(m⊙x)/(Km), its adjoint by hand | Gaussian, box, FFT, FIR | 10 |
| Transfer | P up a grid, R = M_H⁻¹PᵀM_h down | conservative remap, nested grids | 11 |
| The sphere | every operation on unit vectors | point sets, chord kernels, regions | 12 |
| All five | one overpass end to end | a methane map and an emission rate | 13 |

**Two representations, one bridge.** Samples and coefficients are two coordinate systems for the same field, and the transform is the map between them.
Most operations have a form on each side: a plan reads samples, a basis expansion is read from its coefficients, and a derivative is a stencil on samples or autodiff of a callable.
Part 9 shows that an operator diagonal in a basis (a smoother, a Laplacian) is a multiplier on coefficients, which is the idea geonnax's spectral operators learn.

**Why the weights matter.** Several of functax's adjoints live in weighted inner products, and [](#eq-functax-adjoint) says which.
Spherical-harmonic analysis $\vect{z} = \gmat{\Phi}^\top \mat{W} \vect{x}$ is the adjoint of synthesis $\gmat{\Phi}$ with $\mat{M}_x = \mat{I}$ on the coefficients and $\mat{M}_y = \mat{W}$ on the grid.
A restriction $\mat{R} = \mat{M}_H^{-1} \mat{P}^\top \mat{M}_h$ is the adjoint of a prolongation in the two grids' cell volumes.
A conservative remap's adjoint in area-weighted inner products is the conservative remap the other way.

**Where the adjoint stops.** `Pchip`, `Akima` and `Steffen` choose their slopes from the data, and the median, percentile and bilateral filters are nonlinear, so none has a fixed adjoint.
The nonlinear plans give the tangent map at the data with `linearize`, and the nonlinear filters have no plan at all.

(tutorials-functax-fields)=
## Parts 0 to 2: a field is a function (13 notebooks, on the fields page)

These three parts open the curriculum and are taught as the first steps of one expansion on [the fields page](#tutorials-nf-one-expansion), where geonnax takes over after them.
Their tables stay there.

(tutorials-functax-0)=
### Part 0 · A field is a function (functax)

A field arrives as samples but is used as a function, so the part separates the two, sets up coordinates for scalar and vector fields, and walks once through reading, differentiating, integrating and regridding a field.
It has 5 notebooks, four of them restyled from the guides F `quickstart`, `interpolation`, `quadrature`, `gridding` and `regridding`; the table is on [the fields page](#tutorials-nf-functax-0).

(tutorials-functax-1)=
### Part 1 · Fixed bases: fit the coefficients (functax)

With the basis fixed the field is linear in its coefficients, so fitting is least squares or a Galerkin projection, and the coefficients are a compact representation of the field: harmonics, needlets, Slepian functions, EOFs, Laplacian eigenpairs, divergence-free atoms and transforms with truncation.
It has 6 notebooks, one of them the Bayesian-NN list's fixed feature maps `[BNN A.6]`; the table is on [the fields page](#tutorials-nf-functax-1).

(tutorials-functax-2)=
### Part 2 · Parametrised bases (functax)

Giving the basis functions parameters turns them into features, and drawn at random their inner product is a kernel, which is where kernellib and pyrox take over.
It has 2 notebooks, random and seasonal features and local atoms; the table is on [the fields page](#tutorials-nf-functax-2).

(tutorials-functax-depth)=
## Parts 3 to 13: the operations in depth (48 notebooks)

(tutorials-functax-3)=
### Part 3 · Geometry: where the samples live (functax.geometry)

Every operation starts from a geometry, which fixes the points, the order in which a field is flattened and the measure of each cell, and that measure becomes the mass matrix of [](#eq-functax-adjoint).
functax's geometry carries no CRS, so a reader reprojects first and then builds the grid in the coordinates they will interpolate in.

**Key equations**
- Affine raster, pixel centre of row $i$ and column $j$: $(x, y) = (a (j + \frac{1}{2}) + b (i + \frac{1}{2}) + c, d (j + \frac{1}{2}) + e (i + \frac{1}{2}) + f)$ for the six numbers $(a, b, c, d, e, f)$
- Row-major flattening: the sample at row $i$ and column $j$ of an $N_y \times N_x$ grid is entry $n = i N_x + j$ of $\vect{x} \in \mathbb{R}^{N}$
- Cell measure as a mass matrix: $\mat{M} = \mathrm{diag}(\lvert c_1 \rvert, \ldots, \lvert c_N \rvert)$ from the cell edges of each axis
- Distances between unit vectors: geodesic $\gamma = \arccos(\vect{s}^\top \vect{s}')$ and chord $\Vert \vect{s} - \vect{s}' \Vert = 2 \sin(\gamma / 2)$
- P1 element on a triangle: $x(\vect{s}) = \sum_{k=1}^{3} \lambda_k(\vect{s}) x_{v_k}$ with barycentric weights $\lambda_k$, and the lumped mass and stiffness matrices of the mesh

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Axes: periodic, closed, uneven and in time | — | new, on `Axis` | `period=`, `closed=`, `edges=`, `epoch=`; strictly monotone axes |
| 01 | Rasters without a CRS: the affine kernels | — | new, on `AffineGrid`, `to_pixel`, `from_pixel`, `pixel_centres`, `window`, `slice_transform` | pixel centres at integers, the NumPy-only install, x64 for metres |
| 02 | From a model grid to a satellite swath: rectilinear and curvilinear grids | — | new, on `RectilinearGrid`, `CurvilinearGrid`, `locate_curvilinear` | tensor grids, a coordinate per node, nearest cell then Newton steps |
| 03 | Point sets, padding and metrics | — | new, on `Points`, `Metric`, `pairwise_distance`, `geodesic_distance`, `chord_distance` | Euclidean, chord and geodesic; `valid` padding to trace a fixed size |
| 04 | Triangle meshes: P1 elements, vertex areas and interpolation | — | new, on `icosphere`, `p1_matrices`, `p1_interpolation`, `mesh_vertex_areas` | barycentric weights, lumped mass, stiffness entries |

**Note on 01.** The affine kernels live in `functax.geometry.affine`, which runs on NumPy alone; the notebook shows the same calls on NumPy and JAX arrays and the `MissingExtraError` a NumPy-only install raises for the rest of `functax.geometry`.

**Links out.** kernellib Part 7.02 Mesh kernels from finite elements ([the GP page](#tutorials-gp-kernellib-7)) and pyrox Part 5.01 SPDE Matérn on a mesh ([the GP page](#tutorials-gp-pyrox-5)) use the mesh matrices of 04; geotoolz (no numbered series yet) owns the CRS, reprojection and the raster carriers that hold an `AffineGrid`.

(tutorials-functax-4)=
### Part 4 · Interpolation plans: a read-out and its adjoint (functax.interp)

A plan is a scheme frozen for one source and one target, a fit followed by a sparse read-out, built once on the host and applied under `jit` to many fields.
Its adjoint is written by hand and exact, which is what an observation operator in data assimilation needs to send residuals back to the grid.

**Key equations**
- A plan: $\vect{y}_* = \mat{H} \mathcal{S}(\vect{x})$, and $\mathcal{S}^\top \mat{H}^\top \vect{r}$ back when the fit $\mathcal{S}$ is linear
- Dot-product test: $\langle \mat{H} \vect{x}, \vect{r} \rangle = \langle \vect{x}, \mat{H}^\top \vect{r} \rangle$ for random $\vect{x}$ and $\vect{r}$
- Tensor stencil: $\mat{H} = \mat{H}_1 \otimes \ldots \otimes \mat{H}_D$, with $S = \prod_d S_d$ taps per target
- B-spline prefilter as the fit: $\vect{c} = \mat{B}^{-1} \vect{x}$, read with the centred B-spline $\beta^k$, so the adjoint is $\mat{B}^{-\top} \mat{H}^\top \vect{r}$
- A nonlinear fit and its tangent map: $\mathcal{S}(\vect{x})$ with slopes chosen from the data, linearised at $\vect{x}$ as $\mathrm{d}\mathcal{S}(\vect{x})$
- Composition: $(\mat{H}_2 \mat{H}_1)^\top = \mat{H}_1^\top \mat{H}_2^\top$, one product stencil

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | A scheme frozen into a plan: H, Hᵀ and the dot-product test | — | new, on `Plan`, `Nearest`, `Linear`, `plan.operator()` | build once on the host, flat row-major fields, the lineax view |
| 01 | Local schemes: nearest, linear, Keys cubic and B-splines | — | new, on `Cubic`, `BSpline`, `Tensor`, `BandedPrefilter`, `spline_poles` | taps per axis, the prefilter as the fit, one scheme per axis |
| 02 | Policies: off the domain, missing data, edges and extents | — | new, on `Policies`, `plan.valid`, `OutsideDomainError` | nan, clamp, extrapolate, raise; renormalise; cells against nodes |
| 03 | One axis: splines, monotone cubics and nonlinear plans | — | new, on `CubicSpline`, `Pchip`, `Akima`, `Steffen`, `NonlinearPlan` | overshoot, slopes from the data, `linearize` for the tangent map |
| 04 | Composing, windowing, caching and exporting plans | — | new, on `compose`, `ComposedPlan`, `WindowedPlan`, `plan_key`, `plan.serialize()`, `plan.to_gaussx()` | product stencils, a window of the target, content keys |
| 05 | Targets that move: an `Interpolant` for particles in a scan | — | new, on `Interpolant`, `scheme.fit` | locate inside the trace, Lagrangian particles, the same stencil as a plan |
| 06 | Writing a scheme: stencils, bases, fits and read-outs | — | new, on `Stencil`, `LocalScheme`, `Basis`, `tensor_stencil`, `Fit`, `Readout` | the extension points, a hand-written adjoint checked by the dot-product test |

**Note on 00.** Part 0.02 on the fields page introduces plans from F `interpolation`; this part takes each piece in turn.

**Note on 01.** `Cubic` and `BSpline` plans from an `AffineGrid` source raise `IndexError` (functax#178), so the notebook builds its raster as a `RectilinearGrid` and links the issue where it does.

**Links out.** vardax Part 1 Observation operators ([the variational page](#tutorials-var-vardax-1)), where a plan is the H of every method and the adjoint test is 1.04; pipekit-cycle Part 0 Protocols and adjoints ([the variational page](#tutorials-var-pipekit-cycle-0)); pyrox Part 4.02 KISS-GP on grids ([the GP page](#tutorials-gp-pyrox-4)), which uses interpolation weights like those `plan.to_gaussx()` exports.

(tutorials-functax-5)=
### Part 5 · Scattered data: gridding, kernels and kriging (functax.interp)

When the sources are scattered (stations, drifters, cloud-free pixels) a plan first has to find neighbours or solve a kernel system.
Binning turns out to be the adjoint of sampling, and kriging reads a plan as a Gaussian posterior, with a variance and samples.

**Key equations**
- Inverse distance: $\hat{x}(\vect{s}_*) = \sum_j w_j x_j / \sum_j w_j$ with $w_j = d_j^{-p}$ over the $k$ nearest sources
- Binning as an adjoint: a sum over cells is $\mat{H}_{\mathrm{nn}}^\top \vect{y}$ for the nearest-neighbour sampling plan $\mat{H}_{\mathrm{nn}}$, and the mean divides by the counts $\mat{H}_{\mathrm{nn}}^\top \vect{1}$
- RBF with a polynomial tail: $\mat{K} \vect{c} + \mat{P} \vect{b} = \vect{y}$ and $\mat{P}^\top \vect{c} = \vect{0}$, then $\hat{x}(\vect{s}_*) = \mat{K}_* \vect{c} + \mat{P}_* \vect{b}$
- Kriging variance: $\sigma_*^2(\vect{s}) = k(\vect{s}, \vect{s}) - \vect{h}(\vect{s})^\top \mat{A}^{-1} \vect{h}(\vect{s})$ for the kriging system $\mat{A}$
- Linear interpolation as a Brownian bridge: between knots $s_0 < s < s_1$ the variance is $\sigma^2 (s - s_0)(s_1 - s) / (s_1 - s_0)$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Triangulation and inverse distance | — | new, on `Delaunay`, `InverseDistance` | barycentric weights, the k nearest sources, the scipy extra |
| 01 | Binning and cloud-in-cell: binning is the adjoint of sampling | — | new, on `Binning`, `BinningPlan`, `TransposedStencil` | mean, sum and count; linear weights; empty cells against zeros |
| 02 | RBF interpolation: thin-plate splines, compact kernels and local solves | — | new, on `RBF`, `Polyharmonic`, `Wendland`, `KernelSolve`, `KernelReadout` | polynomial tail, smoothing, `neighbors=` for local systems |
| 03 | Kriging, and the Gaussian reading of a plan | — | new, on `Kriging`, `GaussianPlan`, `KernelCovariance`, `BrownianBridge` | simple, ordinary and universal; nugget; variance and samples; linear interpolation as a bridge |

**Note on 00 to 03.** F `gridding`, which Part 0.04 restyles, has one section per scheme; these notebooks take each scheme as an operator, with its adjoint or its variance.

**Links out.** kernellib Part 8 Geostatistics ([the GP page](#tutorials-gp-kernellib-8)), for variograms and the kernels kriging takes; vardax Part 4 Optimal interpolation and 3DVar ([the variational page](#tutorials-var-vardax-4)), where the same kernel solve is the BLUE; pyrox Part 3 exact GP regression ([the GP page](#tutorials-gp-pyrox-3)), for the model behind 03.

(tutorials-functax-6)=
### Part 6 · Differentiate: derivative read-outs and derivatives of functions (functax.interp, functax.diffops)

functax differentiates in two places: a plan reads the derivative of its own interpolant as another stencil, linear in the data, and `functax.diffops` differentiates a callable field at one point by autodiff.
Finite differences on grids belong to gridax, finitevolX and spectraldiffx.

**Key equations**
- Derivative read-out: $\partial_c^m \hat{x}(\vect{s}_*) = \mat{H}_c^{(m)} \mathcal{S}(\vect{x})$, with $[\mat{H}'_c]_{kj} = \partial_c \phi_j(\vect{s}_{*k})$ on the same taps
- Its adjoint: $\mathcal{S}^\top \mat{H}_c'^\top \vect{r}$, so an observed slope sends its residual back to the grid
- Vector calculus on a callable: $\nabla x$, $\nabla \cdot \vect{u}$, $\partial_1 u_2 - \partial_2 u_1$ and $J_{kd} = \partial u_k / \partial s_d$
- Surface gradient on the unit sphere: $\nabla_S x = (\mat{I} - \vect{s} \vect{s}^\top) \nabla x$
- Harmonics as eigenfunctions: $\Delta_S Y_\ell^m = -\ell (\ell + 1) Y_\ell^m$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Derivative plans: H′ from the same stencil | — | new, on `plan.derivative`, `DerivativePlan`, `NonlinearDerivativePlan` | slopes at targets, the order, gradient observations with an adjoint |
| 01 | Vector calculus on a callable field | — | new, on `gradient`, `divergence`, `curl2d`, `jacobian_field`, `laplacian` | one point in, `jax.vmap` over points, Helmholtz identities as checks |
| 02 | Calculus on the sphere: surface gradient, east and north, Laplace–Beltrami | — | new, on `surface_grad`, `surface_grad_enu`, `laplace_beltrami`, `real_spherical_harmonics`, `harmonic_degrees` | tangent projection, −ℓ(ℓ+1) checked on each harmonic |

**Links out.** geonnax Part 2.03 Derivative supervision ([the fields page](#tutorials-nf-geonnax-2)) and vardax Part 17 Physics penalties ([the fields page](#tutorials-nf-vardax-17)) use 01 on networks; kernellib Part 9 Derivatives and vector fields ([the GP page](#tutorials-gp-kernellib-9)) for the kernel view; gridax and spectraldiffx (no numbered series yet) for derivatives on grids.

(tutorials-functax-7)=
### Part 7 · Integrate: quadrature rules as data (functax.quad, functax.transfer)

A rule is nodes and weights, so an integral is a dot product, a linear functional whose adjoint spreads one number back onto the nodes, and the same weights become the mass matrix of every inner product the later parts use.
Summing a rule in a model, scanning and adaptive quadrature belong to integrix.

**Key equations**
- A rule: $\int_\Omega x(\vect{s}) \mathrm{d}\vect{s} \approx \vect{w}^\top \vect{x} = \sum_n w_n x(\vect{s}_n)$, with adjoint $r \mapsto r \vect{w}$
- Moment equations for interpolatory weights: $\sum_{n=1}^{N} w_n s_n^m = \int_\Omega s^m \mathrm{d}s$ for $m = 0, \ldots, N - 1$
- Noise amplification: $\vert \sum_n w_n \varepsilon_n \vert \le \varepsilon_{\max} \sum_n \vert w_n \vert$, smallest when every weight is positive
- Exactness: the $n$-point Gauss–Legendre rule integrates every polynomial of degree up to $2n - 1$
- Weighted inner product: $\langle \vect{u}, \vect{v} \rangle_{\mat{W}} = \vect{u}^\top \mat{W} \vect{v}$ with $\mat{W} = \mathrm{diag}(\vect{w})$
- A lon-lat cell on a sphere of radius $a$: $\lvert c \rvert = a^2 \Delta\lambda (\sin\varphi_+ - \sin\varphi_-)$
- Flux through a curve: $\Phi = \sum_q \Delta s_q u_q (\vect{v}_q \cdot \vect{n}_q)$ with the trace $u_q = [\gamma_h \vect{x}]_q$ of the grid onto the curve's nodes

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Rules on an interval: where the weights come from and what they integrate exactly | — | port, from integrix T `02_weighted_summation`, on `Rule`, `gauss_legendre`, `clenshaw_curtis`, `trapezoid`, `simpson` | moment equations, degree 2n − 1, positive weights against noise, chosen against given nodes |
| 01 | Cell areas: integrals and area-weighted means on grids | — | new, on `cell_area`, `spherical_polygon_area` | planar and lon-lat cells, no cos φ by hand, the mass matrix |
| 02 | Curves, normals and the trace of a grid onto a transect | — | new, on `polyline`, `CurveRule`, `trace_plan`, `boundary_curve` | arc-length weights, left normals, a line source as the trace's adjoint, the divergence theorem as a check |

**Note on 02.** The divergence theorem is the check: the flux of a smooth wind through `boundary_curve(grid)` against the integral of its divergence over `cell_area(grid)`.
The rules on the sphere are in Part 12.

**Links out.** [integrix Part 0](#tutorials-integrix-0) An integral is a weighted sum, for how the error of these rules falls with the number of nodes, and integrix's `integrate`, which sums the same rules inside a model.

(tutorials-functax-8)=
### Part 8 · Project: fits from data to coefficients (functax.project)

Part 1 fits coefficients by least squares and Galerkin projection; this part treats a fit as an operator.
The Galerkin projector is self-adjoint in the rule's inner product, the variational fit combines a plan with a roughness penalty and solves matrix-free, and gap filling keeps the observed cells and lets the roughness alone decide the rest.

**Key equations**
- Galerkin projector: $\mat{P} = \gmat{\Phi} (\gmat{\Phi}^\top \mat{W} \gmat{\Phi})^{-1} \gmat{\Phi}^\top \mat{W}$, with $\mat{P}^2 = \mat{P}$ and $\mat{P}$ self-adjoint in $\langle \cdot, \cdot \rangle_{\mat{W}}$
- Variational fit: $\hat{\vect{x}} = \mathrm{argmin}_{\vect{x}} (\mat{H}\vect{x} - \vect{y})^\top \mat{R}^{-1} (\mat{H}\vect{x} - \vect{y}) + \lambda \Vert \mat{L} \vect{x} \Vert^2$
- Normal equations by CG: $(\mat{H}^\top \mat{R}^{-1} \mat{H} + \lambda \mat{L}^\top \mat{L}) \hat{\vect{x}} = \mat{H}^\top \mat{R}^{-1} \vect{y}$, which needs only $\mat{H}$, $\mat{H}^\top$, $\mat{L}$ and $\mat{L}^\top$
- Implicit derivative in the weight: $\partial \hat{\vect{x}} / \partial \lambda = -\mat{A}^{-1} \mat{L}^\top \mat{L} \hat{\vect{x}}$ for the normal matrix $\mat{A}$, one more solve
- Gap filling: $\Delta \vect{x} = 0$, or $\Delta^2 \vect{x} = 0$, on the missing cells, with the observed cells held fixed

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Projection as an operator | — | new, on `galerkin`, `least_squares`, `gauss_legendre` | P² = P, self-adjoint in the rule's inner product, residual orthogonal to the basis, batched fits |
| 01 | The variational fit: a plan, a roughness and a matrix-free solve | — | new, on `Variational`, `plan.operator()` | H and L as lineax operators, CG, nothing densified |
| 02 | Choosing the smoothing weight, and differentiating through the fit | — | new, on `Variational` with `jax.grad` | implicit differentiation by lineax, held-out pixels |
| 03 | Gap filling: Laplace and biharmonic inpainting | — | new, on `fill_gaps`, `Binning` | harmonic against biharmonic fills, periodic edges, bin then fill |

**Note on 01.** The roughness L is the caller's lineax operator; F `methane` writes first differences by hand, and a library difference operator comes from gridax or finitevolX.

**Links out.** vardax Part 4 Optimal interpolation and 3DVar ([the variational page](#tutorials-var-vardax-4)), where the same normal equations carry a prior covariance in place of $\lambda \mat{L}^\top \mat{L}$; pyrox Part 5 The precision form ([the GP page](#tutorials-gp-pyrox-5)), which reads $\lambda \mat{L}^\top \mat{L}$ as a GMRF precision; gaussx Part 5 Iterative solvers ([the GP page](#tutorials-gp-gaussx-5)).

(tutorials-functax-9)=
### Part 9 · Transform: between values and coefficients (functax.transform, functax.interp)

A transform is a pair of operators, synthesis from coefficients to values and analysis back, built once for a grid.
In the right basis many operators become diagonal, so smoothing and fractional Laplacians are multipliers on coefficients, and wavelets keep the analysis local in space and scale.

**Key equations**
- Synthesis and analysis: $\vect{x} = \gmat{\Phi} \vect{z}$ and $\vect{z} = \gmat{\Phi}^\top \mat{W} \vect{x}$, the adjoint of synthesis in the rule's inner product
- Chebyshev series: $x(t) = \sum_{k=0}^{K} z_k T_k(t)$ with $T_k(\cos\theta) = \cos k\theta$, read anywhere by Clenshaw's recurrence
- An operator diagonal in an eigenbasis: $f(-\Delta) x = \sum_d f(\lambda_d) z_d \phi_d$, such as the smoother $f(\lambda) = (1 + \ell^2 \lambda)^{-1}$
- Spherical power spectrum: $C_\ell = \frac{1}{2\ell + 1} \sum_{m=-\ell}^{\ell} z_{\ell m}^2$
- Nonuniform Fourier coefficients: $\hat{c}_{\gvect{\kappa}} = \sum_n w_n u_n \exp(-2\pi i \gvect{\kappa}^\top \gvect{\xi}_n)$ on the unit torus
- Needlet bands: windows $h_j(\ell)$ with $\sum_j h_j(\ell)^2 = 1$, so synthesis after analysis is exact
- Continuous wavelet transform: $W_n(s) = \sum_{n'} x_{n'} \sqrt{\Delta t / s} \overline{\psi}((n' - n) \Delta t / s)$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Analysis and synthesis as a pair: Chebyshev in one and two dimensions | — | new, on `ChebyshevTransform1D`, `ChebyshevTransform2D`, `chebyshev_nodes` | Lobatto against Gauss nodes, node order, spectral convergence |
| 01 | Coefficients read anywhere: Fourier resampling and Chebyshev series as plans | — | new, on `Fourier`, `FourierReadout`, `Chebyshev`, `ChebyshevInterpolant`, `clenshaw` | band-limited resampling, a series as an interpolant with an adjoint |
| 02 | The spherical-harmonic transform: band limits, aliasing and the power spectrum | — | new, on `SphericalHarmonicTransform`, `gauss_legendre_grid`, `harmonic_degrees` | analysis as ΦᵀW, ℓ_max against the grid, C_ℓ by degree |
| 03 | Operators diagonal in a basis: smoothers and fractional Laplacians as multipliers | — | new, on `fourier_basis`, `fourier_eigenvalues`, `SphericalHarmonicTransform`, `harmonic_degrees` | eigenpairs, f(λ) multipliers, heat smoothing on the sphere |
| 04 | Scattered samples to a spectrum: the nonuniform Fourier transform | — | new, on `nonuniform_rfft`, `nonuniform_irfft` | quadrature weights at the samples, truncation, gaps |
| 05 | Multiscale on the sphere: the needlet wavelet transform | — | new, on `SphericalWaveletTransform`, `needlet_window` | squared windows partition unity, scale bands, a tight frame |
| 06 | Wavelets in time: the continuous wavelet transform of a series | — | new, on `cwt`, `icwt`, `Mother`, `wavelet_scales`, `cone_of_influence` | Morlet, Paul and DoG; scale against period; detrend first; reconstructed bands |
| 07 | Directional wavelets on a field: local wavenumber spectra and cross-spectra | — | new, on `cwt_2d`, `wavelet_cross_spectrum_2d`, `cone_of_influence_2d`, `scale_to_wavenumber` | scale and angle, masks and edges, local coherence of two fields |

**Note on 02.** Part 1.05 on the fields page introduces the transforms as compression; this part treats them as operators, and the scattered-point case stays a least-squares fit, because no fast transform at scattered points exists.

**Note on 03.** This is the idea geonnax's spectral operators learn: geonnax Part 7.00 starts from a filter as a multiplier and Part 7.01 learns the multiplier.

**Links out.** geonnax Part 7 Spectral operators ([the fields page](#tutorials-nf-geonnax-7)) and Part 8 Local and multiscale operators ([the fields page](#tutorials-nf-geonnax-8)); kernellib Part 1 The spectral view ([the GP page](#tutorials-gp-kernellib-1)), for Laplace eigenfunctions and kernels on the sphere; pyrox Part 6 The spectral form ([the GP page](#tutorials-gp-pyrox-6)); gaussx Part 3 Toeplitz and circulant ([the GP page](#tutorials-gp-gaussx-3)); spectraldiffx (no numbered series yet) for spectral derivatives on grids.

(tutorials-functax-10)=
### Part 10 · Filters: smoothing as an operator with an exact adjoint (functax.filter)

A linear filter is a correlation, and on a grid with edges and masks it stops being symmetric, so functax gives each filter twice: as a function on NumPy or JAX that matches SciPy, and as a plan with a hand-written adjoint for use inside a differentiated model, such as a point-spread function in a retrieval.
Nonlinear filters have no plan.

**Key equations**
- Correlation along an axis: $y_p = \sum_j w_j x_{p + j}$, whose adjoint in the interior is the correlation with the reversed taps $w_{-j}$
- Normalised convolution under a mask: $\vect{y} = (k \star (\vect{m} \odot \vect{x})) / (k \star \vect{m})$
- Masked filter plan and its adjoint: $\mat{B}_m \vect{x} = \mat{K}(\vect{m} \odot \vect{x}) / (\mat{K} \vect{m})$ and $\mat{B}_m^\top \vect{g} = \vect{m} \odot \mat{K}^\top (\vect{g} / (\mat{K} \vect{m}))$
- Fourier multiplier: $\vect{y} = \mathcal{F}^{-1}(H(\vect{k}) \mathcal{F} \vect{x})$, and a band-pass keeps $k_{\mathrm{lo}} \le \Vert \vect{k} \Vert < k_{\mathrm{hi}}$
- Zero phase: filtering forward then backward has the response $\lvert H(\omega) \rvert^2$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Separable smoothing on a grid: Gaussian, box and any taps | — | new, on `gaussian_filter`, `box_filter`, `correlate1d`, `gaussian_kernel`, `BOUNDARIES` | widths in cells, a boundary per axis, wrap in longitude, SciPy parity |
| 01 | Gaps and coasts: masks as normalised convolution, and local moments | — | new, on `gaussian_filter` with `mask=`, `local_moments` | the gap rule, `min_weight`, windowed mean and variance |
| 02 | Filter plans and their adjoints: a point-spread function in a retrieval | — | new, on `GaussianFilter`, `BoxFilter`, `Correlation`, `FilterPlan`, `SeparableFilterPlan` | `self_adjoint`, edges and masks break symmetry, `jax.grad` through the adjoint |
| 03 | Fourier filters: wide kernels, multipliers and band-pass | — | new, on `fft_filter`, `band_pass`, `FFTFilter`, `FourierFilterPlan` | O(N log N) for any kernel, periodic multipliers, wavenumber bands |
| 04 | Filters in time: windowed sinc, Butterworth and zero phase | — | new, on `fir_taps`, `fir_filtfilt`, `butterworth_sos`, `sos_filtfilt` | cutoff as a fraction of Nyquist, forward and backward, the scipy extra |
| 05 | Nonlinear filters: median, percentile, bilateral and any window reduction | — | new, on `median_filter`, `percentile_filter`, `bilateral_filter`, `window_map`, `sliding_windows` | no adjoint, edges kept, the memory of the window stack and `chunk=` |

**Links out.** gaussx Part 3.01 Circulant operators ([the GP page](#tutorials-gp-gaussx-3)), for why an FFT filter is diagonal on a periodic grid; geonnax Part 7.00 ([the fields page](#tutorials-nf-geonnax-7)), which uses `fft_filter` as the first multiplier before learning one.

(tutorials-functax-11)=
### Part 11 · Transfer: between grids and resolutions (functax.interp, functax.transfer)

Moving a field between grids is interpolation when it is a point value and conservative remapping when it is a density or a flux.
Between a fine grid and a coarse one nested in it, the restriction must be the adjoint of the prolongation in the two grids' mass-weighted inner products, which is what keeps a multigrid solve or a multi-resolution retrieval consistent.

**Key equations**
- Conservative weights: $\hat{y}_i = \sum_j w_{ij} y_j$ with $w_{ij} = \lvert c_j \cap C_i \rvert / \lvert C_i \rvert$, so $\sum_i \lvert C_i \rvert \hat{y}_i = \sum_j \lvert c_j \rvert y_j$ when the target cells cover the source cells
- Per-axis overlaps on a tensor grid: $\lvert c_j \cap C_i \rvert = \max(0, \min(e_{j+1}, E_{i+1}) - \max(e_j, E_i))$
- The adjoint of a conservative remap in area-weighted inner products has weights $\lvert c_j \cap C_i \rvert / \lvert c_j \rvert$, the conservative remap the other way
- Restriction as an adjoint: $\mat{R} = \mat{M}_H^{-1} \mat{P}^\top \mat{M}_h$, so $\langle \mat{R} \vect{u}_h, \vect{v}_H \rangle_{\mat{M}_H} = \langle \vect{u}_h, \mat{P} \vect{v}_H \rangle_{\mat{M}_h}$
- Galerkin coarse operator and a two-grid correction: $\mat{A}_H = \mat{R} \mat{A}_h \mat{P}$, then $\vect{u}_h \leftarrow \vect{u}_h + \mat{P} \mat{A}_H^{-1} \mat{R} (\vect{b}_h - \mat{A}_h \vect{u}_h)$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Conservative remapping on rectilinear, curvilinear and spherical cells | — | new, on `Conservative`, `overlap_weights_1d`, `overlap_band`, `OverlapBand` | totals kept, per-axis overlaps, clipped quadrilaterals, renormalise under a mask |
| 01 | Nested grids: prolongation, restriction and the mass-weighted adjoint | — | new, on `coarsen_grid`, `NESTINGS`, `Transfer`, `interpolating_transfer`, `conservative_transfer` | vertex and cell nesting, `scale="mass"` against `scale=1.0`, integrals kept |
| 02 | The Galerkin coarse operator and a two-grid solve | — | new, on `Transfer.galerkin`, `galerkin_product` | R A P, symmetric only on uniform masses, a coarse-grid correction for a Poisson problem |

**Note on 00.** `Conservative(sphere=True)` builds its cells in float32 when x64 is off (functax#177), so the notebook turns x64 on before any import, as every functax notebook does.

**Note on 02.** The fine operator is passed in as a lineax operator; the notebook writes a five-point Laplacian for it, and the multigrid solvers themselves belong to gridax and finitevolX.

**Links out.** gridax and finitevolX (no numbered series yet), for multigrid solvers and Arakawa-staggered transfers; geotoolz (no numbered series yet), for regridding xarray data on these plans.

(tutorials-functax-12)=
### Part 12 · The sphere: point sets, rules, scattered data and regions (functax.geometry, functax.quad, functax.basis)

Most earlier parts work on the sphere once its coordinates are unit vectors; this part gathers what is particular to it.
Each point set comes with weights and an exactness degree, a kernel read through chord distance stays positive definite, and a region given by a polygon has an area, a mask and a band-limited basis concentrated in it.

**Key equations**
- A sphere rule: $\int_{S^2} x \mathrm{d}\Omega \approx \sum_q w_q x(\vect{s}_q)$, with $\sum_q w_q = 4 \pi a^2$ on a sphere of radius $a$
- Exactness: Gauss–Legendre in latitude with $n$ nodes integrates every $Y_\ell^m$ with $\ell \le 2n - 1$
- A kernel through chord distance: $k(\vect{s}, \vect{s}') = \kappa(\Vert \vect{s} - \vect{s}' \Vert)$ is positive definite on $S^2$ whenever it is positive definite in $\mathbb{R}^3$
- Area of a polygon with great-circle edges: $a^2 (\sum_k \alpha_k - (n - 2) \pi)$ for interior angles $\alpha_k$
- Shannon number: $N = (L + 1)^2 A / (4 \pi)$ well-concentrated modes for a region of area $A$ at band limit $L$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Point sets on the sphere and what each integrates exactly | — | new, on `fibonacci_sphere`, `gauss_legendre_grid`, `healpix_grid`, `latlon_grid`, `icosphere`, `sphere_gauss_legendre`, `sphere_latlon`, `sphere_healpix`, `sphere_fibonacci` | equal weights against exactness, the radius as an argument |
| 01 | Scattered data on the sphere: neighbours, kernels and kriging by chord distance | — | new, on `Points`, `RBF`, `Kriging`, `Wendland`, `spherical_rbf_basis` | unit vectors in, chord against geodesic, positive definiteness kept |
| 02 | Regions: polygons, masks, areas and Slepian bases of a region | — | new, on `spherical_polygon_mask`, `spherical_polygon_area`, `slepian_region_basis`, `slepian_polar_gap_basis`, `shannon_number` | a basin or a footprint as a region, concentration, the polar gap |

**Note on 01.** A `RadialKernel` measures Euclidean distance in the coordinates as given, so on unit vectors it is a chord-distance kernel; `Points(metric="chord")` makes the neighbour search agree.

**Links out.** kernellib Part 1.03 Kernels on the sphere ([the GP page](#tutorials-gp-kernellib-1)) and Part 8.01 Great-circle and sphere kernels ([the GP page](#tutorials-gp-kernellib-8)); pyrox Part 9.03 Spherical-harmonic and Slepian inducing features ([the GP page](#tutorials-gp-pyrox-9)); geophysix (no numbered series yet), for the ellipsoid and Earth constants that functax takes as arguments.

(tutorials-functax-13)=
### Part 13 · One overpass, five operations: mapping methane (functax)

The capstone takes one methane overpass through the operations of the earlier parts: read the grid at the cloud-free pixels with a plan and check its adjoint, map the field back with a variational fit, integrate the map over cell areas, and take the flux across transects at any angle to the grid to estimate an emission rate.

**Key equations**
- Read-out with noise: $\vect{y} = \mat{H} \vect{x} + \gvect{\varepsilon}$, $\gvect{\varepsilon} \sim \mathcal{N}(\vect{0}, \sigma_\varepsilon^2 \mat{I})$
- The map: $\hat{\tilde{\vect{x}}} = \mathrm{argmin}_{\tilde{\vect{x}}} \Vert \mat{H} \tilde{\vect{x}} - \tilde{\vect{y}} \Vert^2_{\gmat{\Sigma}_\varepsilon^{-1}} + \beta \Vert \mat{L} \tilde{\vect{x}} \Vert^2$ for the enhancement $\tilde{\vect{x}}$ over the background
- The plume's integral: $\sum_n \lvert c_n \rvert \tilde{x}_n$ over the cells
- Flux across a transect: $\sum_q \Delta s_q \tilde{x}_q (\vect{v}_q \cdot \vect{n}_q)$ for a wind $\vect{v}$, up to the conversion from column enhancement to mass per area

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Map methane from one overpass: plan, adjoint, variational fit and integral | — | exists F `methane` | cloud-free pixels, the adjoint test, the map and its integral |
| 01 | An emission rate from fluxes across transects at any angle | — | new, on `trace_plan`, `polyline`, `cell_area`, with integrix `integrate` | cross-sectional flux, normals downwind, a one-pixel strip against the trace |

**Note on 01.** A strip of pixels is exact only when the wind runs along a grid axis; on the design page's plume the trace came within 0.04 % of the emission rate at 0° and at 30°.

**Links out.** vardax Part 4 ([the variational page](#tutorials-var-vardax-4)), for the same map with a prior covariance in place of the roughness penalty; plumax Part 0 Assimilation into plume models ([the variational page](#tutorials-var-plumax-0)), for the plume model behind the field.

(tutorials-functax-elsewhere)=
## Owned elsewhere

- **A field as a function, fixed bases and parametrised bases**: functax Parts 0 to 2, on [the fields page](#tutorials-nf-functax), stubbed above.
- **Derivatives of gridded fields** by finite differences, finite volumes or spectral methods: gridax, finitevolX and spectraldiffx (no numbered series yet). functax differentiates its own interpolants and callables only.
- **Summing a rule, scans and adaptive quadrature**: integrix, through `integrate` and its Part 0 on [the variational page](#tutorials-var-integrix-14).
- **Gaussian expectations** (Gauss–Hermite, unscented, sigma points): gaussx; functax holds domain quadrature only.
- **Kernels, spectral densities and variograms**: kernellib Parts 0, 1 and 8 on [the GP page](#tutorials-gp-kernellib); functax takes a kernel as a callable.
- **Optimal interpolation, 3DVar and GP regression** with a prior covariance: vardax Part 4 on [the variational page](#tutorials-var-vardax-4) and pyrox Part 3 on [the GP page](#tutorials-gp-pyrox-3).
- **The CRS, reprojection and the carriers** (rasters, xarray): geotoolz (no numbered series yet); functax's geometry has no CRS.
- **Earth constants and ellipsoids**: geophysix; functax takes the radius, the semi-major axis and the flattening as arguments.
- **Learned operators and networks on functax's bases**: geonnax Parts 0 to 9 on [the fields page](#tutorials-nf-geonnax).

(tutorials-functax-missing)=
## Missing

Reported, not written.
Nothing on functax's `origin/main` implements these.

- An inverse of the monotone 1-D interpolants (`Linear`, `Pchip`, `Steffen`), functax#190, and a monotone rational-quadratic scheme with a closed-form inverse, functax#191.
- Piecewise-linear hat features on knots in time, functax#179.
- Second-order conservative remapping: `Conservative` is first order, so a remapped field is piecewise constant within each target cell.
- Conservative remapping between unstructured cells (triangle meshes, HEALPix pixels): `Conservative` takes axes and affine, rectilinear and curvilinear grids only.
- A fast spherical-harmonic transform on grids other than Gauss–Legendre (equiangular lon-lat, HEALPix): `SphericalHarmonicTransform` is built for a Gauss–Legendre grid, and other point sets need a least-squares fit.
- A vector spherical-harmonic transform: `vector_spherical_harmonics` is a basis with no transform built on it.
