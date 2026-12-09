---
title: "PDEs and simulation: the tutorial map"
subtitle: "GeoStack · library tutorials · 8 December 2026"
short_title: "PDEs and simulation"
description: "The PDE curriculum built around the method of lines, one PDE discretised in space into a tendency and stepped in time: 99 notebooks across gridax, spectraldiffx, gaussx, integrix and sesmax, in a track of local stencils on a grid and a track of global modes that meet in the elliptic solves, then models built on both and a learned closure, with what is owned elsewhere and what is missing."
label: "tutorials-pde"
date: "2026-12-08"
keywords: ["tutorials", "PDEs", "method of lines", "Arakawa C-grid", "finite differences", "finite volumes", "advection", "spectral methods", "elliptic solvers", "time stepping", "ocean models", "quasi-geostrophy", "gridax", "spectraldiffx", "gaussx", "integrix", "sesmax"]
---

+++ {"part": "abstract"}

A PDE $\partial_t u = \mathcal{F}(u)$ is simulated by discretising its right-hand side in space into a tendency of finitely many unknowns and stepping that tendency in time, which is the method of lines.
This page follows that route and places each step in the library that owns it.
Space is discretised in two tracks: by local stencils on a grid, which gridax owns with 28 notebooks (the C-grid and its masks, finite differences and finite volumes, boundary conditions, the terms of a rotating model, diagnostics, elliptic operators on the C-grid and models assembled by hand), and by global modes, which spectraldiffx owns with 17 (Fourier, Chebyshev and spherical-harmonic derivatives, dealiasing and filters, fast elliptic solves and pseudospectral models).
The tracks meet in the elliptic solves, where gaussx owns 4 notebooks on the solver algebra, and integrix owns 5 on stepping stiff, fast and advective terms.
sesmax owns 45 notebooks of models built on both tracks, from a tendency as a sum of terms to layered ocean models, long runs and the checks that the code keeps its equations, with a closure learnt from trajectories as the hybrid.
That is 99 notebooks; the gridax and spectraldiffx rows are new to the map, and the rest are taken from the gaussx, integrix and sesmax lists.

+++

The sources are the libraries' `origin/main`, read on 8 December 2026.
gridax at `9d18742` (6 December 2026, gridax 0.4.6): the repository `jejjohnson/gridax`, which was finitevolX, a uv workspace with the package under `packages/gridax`; the `__all__` of `gridax` and of its public modules (`stencils`, `schemes`, `advection`, `advection.kernels`, `fields`, `analysis`, `solvers`, `pipekit`, `pipekit.testing`), the README, the docs pages and the nine docs notebooks.
spectraldiffx at `defdb73` (6 December 2026, version 0.1.3): the `__all__` of `spectraldiffx`, the README, the theory and guide pages and the fourteen notebooks.
sesmax at `5eb38fd` (6 December 2026; sesmax-core 0.3.1, the other packages 0.0.0): the README of the workspace and of each package, the `__all__` of every public module of the six packages, the five guide pages, the thirteen design pages and the 31 docs notebooks.
gaussx at `3936379` (5 December 2026): its three package exports and `docs/design/unified-solvers.md`.
integrix at `9617237` (6 December 2026, version 0.0.18): the public names of `integrix.march` and the chapter `07_marches` of its mathematical reference.
No master list covers PDEs, so no row has a master-list ID.

Status marks (port, new, exists, missing; `(part)` means a source covers only part of the row) are defined on [the map](#library-tutorials).
The source codes are X for the gridax docs notebooks (`docs/notebooks/`) and Y for its docs pages (`docs/*.md`); S for the spectraldiffx notebooks (`notebooks/`) and Z for its theory and guide pages (`docs/theory/`, `docs/*.md`); N for the sesmax docs notebooks (`docs/notebooks/`), G for its guide pages (`docs/guide/`), D for its design pages (`docs/design/`) and Q for the quickstarts of its READMEs; and T for the integrix mathematical reference (`docs/theory/`).
A new row drawn from a theory, design or guide page names the page and its section; the page derives the result, and the notebook runs it at a small size.

Ownership notes.

- gridax owns the grid a model steps on: the Arakawa C-grids (Cartesian, spherical and stretched, one to three dimensions, with one ghost ring), the masks derived from one T-point mask, the stencil coefficients and the raw stencils, one canonical function per operation (`difference`, `divergence`, `advect`, `diffuse`, `coriolis`, `kinetic_energy` and the rest) and `GridOps`, which binds them to a grid and a mask, the boundary conditions, the diagnostics and reductions, the C-grid elliptic operators of `gridax.solvers` and the pipekit operators of `gridax.pipekit`.
- gridax ships no time stepper of its own. `gridax.pipekit.ExplicitStep` takes its schemes from integrix (`euler_step`, `heun_step`, `rk3_ssp_step`, `rk4_step`; its module docstring), its docs page on time integration says the schemes live in `integrix.march`, and its notebooks step with `integrix.march`.
- spectraldiffx owns the spectral grids, derivatives, filters and solvers in Fourier, Chebyshev and spherical-harmonic bases, the DST, DCT and FFT transforms with the eigenvalues of the discrete Laplacian, the rectangular Poisson and Helmholtz solvers, and the capacitance solver; `gridax.solvers` re-exports the rectangular solvers, the transforms and the capacitance solver. It ships no stepper either: its notebooks call diffrax or write their own Runge–Kutta loop.
- Spectra of a field for analysis (isotropic, energy and enstrophy spectra, spectral fluxes) are not spectraldiffx's but `diagnostix.spectra`'s, by the scope statement of spectraldiffx's README.
- gaussx-linalg owns the solver algebra under both tracks (Part 11): the front door for a raw stencil, fast diagonalisation, multigrid, the capacitance correction and known values.
- integrix owns time stepping. Its Parts 7 and 8 (one step as a rule, steppers and the run loop) are ODE stepping and sit on [the integration page](#tutorials-integ-integrix-7); Parts 9 and 10 (stiff and fast terms, advection along the flow and forcing read as a path) are here.
- sesmax owns the models and their contract and no method: the C-grid stencils, masks and ghost fills it calls are gridax's, the elliptic solvers behind `sesmax_core.gfd` are gaussx-linalg's and spectraldiffx's (through `gridax.solvers`), and `stable_step`, `imex_solver` and `imex_stepsize_controller` are integrix's, re-exported by `sesmax_core.solvers` (its module docstring). The constrained leaves (`Reparametrised`) are gauss_flows_maps', and `ModelStep` is a pipekit-jax `JaxOperator`.
- The sesmax notebook `cgrid_and_boundaries` imports only gridax, so it is gridax's: it is ported into gridax Parts 0.01 and 4.00.
- sesmax's estimation track (Parts 13 to 17) and its Part 19 (prior scales by bilevel) are on [the variational page](#tutorials-var); this page holds its foundations, its simulation track and Part 18, the learned closure.
- functax differentiates its own interpolants and callables and maps values to coefficients; gridax and spectraldiffx differentiate fields on grids. functax also exports a `SphericalHarmonicTransform` and a `ChebyshevTransform1D`, as maps between values and coefficients; the spectraldiffx classes of the same names are the ones its derivatives and solvers use.

(tutorials-pde-frame)=
## One PDE, discretised in space, stepped in time

A field $u(\vect{s}, t)$ on a domain $\Omega$ solves $\partial_t u = \mathcal{F}(u)$, where $\mathcal{F}$ holds the spatial derivatives (advection, diffusion, pressure, rotation) and the boundary conditions.
Discretising $\mathcal{F}$ in space turns the PDE into a system of ODEs, and a time stepper advances it,

$$
\frac{\mathrm{d}\vect{u}}{\mathrm{d}t} = \vect{F}_h(\vect{u}, t), \text{ then } \vect{u}_{k+1} = \Phi_{\Delta t}(\vect{u}_k, t_k)
$$ (eq-pde-method-of-lines)

where $\vect{u} \in \mathbb{R}^{D_u}$ holds the $D_u$ unknowns (point values on a grid, cell averages or mode coefficients), $\vect{F}_h$ is the discrete tendency built from stencils or modes and the boundary conditions, and $\Phi_{\Delta t}$ is one step of length $\Delta t$ of a time stepper.
Some unknowns carry no time derivative: a streamfunction recovered from vorticity or a pressure from a divergence is an elliptic solve inside $\vect{F}_h$, at every evaluation.
Each step of the curriculum changes one thing in [](#eq-pde-method-of-lines).

| Step | What changes | Examples | Owner |
| --- | --- | --- | --- |
| Where the unknowns live | the points of u: staggering, ghost ring, mask | Arakawa C-grid, `Mask2D`, `CField` | gridax Parts 0–1 |
| Stencils | F_h as weighted sums of neighbours | Taylor weights, the Laplacian, the Arakawa Jacobian | gridax Part 2 |
| Fluxes | F_h as a difference of face fluxes | upwind, TVD, WENO, advection at a coast | gridax Part 3 |
| Boundaries | the ghost ring filled by a rule | Dirichlet, periodic, slip walls, sponges | gridax Part 4 |
| The terms of a model | diffusion, rotation and momentum in F_h | `diffuse`, `coriolis`, `advect_momentum` | gridax Part 5 |
| Diagnostics | integrals and invariants of u | energy, enstrophy, PV, `area_sum` | gridax Part 6 |
| Global modes | F_h as multipliers on coefficients | Fourier, dealiasing, Chebyshev, spherical harmonics | spectraldiffx Parts 0–3 |
| Elliptic solves | an unknown with no time derivative | DST, DCT and FFT solves, capacitance, multigrid | spectraldiffx Part 4, gaussx Part 11, gridax Part 7 |
| Stepping | Φ for stiff, fast and advective terms | IMEX, split-explicit, semi-Lagrangian | integrix Parts 9–10 |
| A model by hand | a whole F_h written and stepped | shallow water, 1.5-layer QG, KdV, Navier–Stokes | gridax Parts 8–9, spectraldiffx Part 5 |
| A model as terms | F_h as a sum of terms, run long and checked | `Model`, `Sum`, `BarotropicQG`, `run_chunks`, `checks_for` | sesmax Parts 0–12 |
| Learning a closure | one term of F_h learnt from trajectories | `rollout_loss`, `NeuralTendency`, `LearnedViscosity` | sesmax Part 18 |

Space is discretised in two tracks that answer the question differently, and the models use both.

| | Local stencils on a grid (gridax) | Global modes (spectraldiffx) |
| --- | --- | --- |
| The unknowns | point values or cell averages | coefficients of Fourier, Chebyshev or spherical modes |
| A derivative | a weighted sum of neighbours | a multiplication, between two transforms |
| Accuracy for a smooth field | algebraic, the order of the stencil | spectral, faster than any power of 1/N |
| Geometry | any mask: coasts, islands, channels | a periodic box, walls by Chebyshev, the sphere |
| Nonlinear terms | face fluxes, limiters, WENO | products dealiased by the two-thirds rule |
| An elliptic solve | iterative, multigrid or capacitance | a division by eigenvalues |
| Typical geoscience job | an ocean basin with a coastline | turbulence in a periodic box, a global atmosphere |

The stencil track (gridax Parts 0 to 6) builds the tendency from neighbours: where each variable sits, the weights of a difference, the fluxes through faces, the rules for the ghost ring and the terms of a rotating model, then the integrals that say what a run did.
The mode track (spectraldiffx Parts 0 to 3) builds it from global modes: a derivative is a multiplier, aliasing is removed before a product, and walls and the sphere change the modes.
The tracks meet in the elliptic solves, where a rectangle is diagonalised by a transform (spectraldiffx Part 4), the solver algebra is gaussx's (Part 11) and a masked C-grid hands its operator to that algebra (gridax Part 7).
Stepping comes next (integrix Parts 9 and 10), then simulation: models written by hand from each track (gridax Parts 8 and 9, spectraldiffx Part 5) and models as sums of terms (sesmax Parts 0 to 12).
The hybrid (sesmax Part 18) learns a term of $\vect{F}_h$ from trajectories.

**Why the method of lines.** Writing the tendency first separates two questions that each have their own errors: the spatial error of $\vect{F}_h$, set by the stencil or the number of modes, and the temporal error and stability of $\Phi_{\Delta t}$, set by the stepper and the step. The same tendency can then be stepped by any scheme, checked on its own (conservation, order, adjoint), and differentiated through by the same autodiff.

**The course and its running example.** The [numerical-methods course](#course-numerical-methods) has the same arc: chapters 10 and 11 (points and fields on a geometry) are gridax Parts 0 and 1, chapters 12 and 13 (finite differences and finite volumes) are gridax Parts 2 and 3, chapter 14 (spectral methods) is spectraldiffx Parts 0 to 3, chapters 20 and 21 (steppers, splitting and semi-Lagrangian) are integrix Parts 7 to 10, chapter 23 (elliptic and implicit solves) is the elliptic section, and chapter 24 (verification) is sesmax Part 12. Its running example, a quasi-geostrophic model of the Gulf Stream, appears here three times: built from stencils (gridax Part 8.01), as a model class in a double gyre (sesmax Part 6.03) and with layers (sesmax Part 7.00), which is the capstone; sesmax Part 12 checks it, and sesmax Part 17 runs it backwards on [the variational page](#tutorials-var-sesmax-17).

(tutorials-pde-before)=
## Before this page

The PDE series assume a few parts of other pages and do not repeat them.

- **A field and its derivatives.** functax Part 0.03 Differentiating and integrating a field, on [the fields page](#tutorials-nf-functax-0), and functax Part 6 Differentiate, on [the discretisation page](#tutorials-disc-functax-6), for derivatives of interpolants and functions off a grid; functax Part 9 Transform, on [the discretisation page](#tutorials-disc-functax-9), for transforms as maps between values and coefficients.
- **One step as a rule.** integrix Part 7 An ODE is an integral and Part 8 Steppers and the run loop, on [the integration page](#tutorials-integ-integrix-7), for the explicit steppers, their order and their stability limits, with which every model here is stepped.
- **Solvers and precisions.** gaussx Part 2.02 The SPDE precision and Part 5 When no form is cheap: iterative solvers, on [the GP page](#tutorials-gp-gaussx-5), for the strategies the elliptic solves plug into.
- **Learned operators and physics penalties.** geonnax Parts 7 and 8, on [the fields page](#tutorials-nf-geonnax-7), learn the operator that this page discretises, and vardax Part 17, on [the fields page](#tutorials-nf-vardax-17), fits a continuous field to a PDE residual instead of stepping it.

(tutorials-pde-gridax)=
## Track A · Local stencils on a grid: gridax (22 notebooks)

gridax Parts 7 to 9 (elliptic operators on the C-grid, a model from the stencils, operators in a pipeline) come later on this page, in the elliptic and simulation sections.

(tutorials-pde-gridax-0)=
### Part 0 · The C-grid: where the unknowns live (gridax)

A model on a structured grid spends much of its code on bookkeeping, so gridax holds it as data: the part places each variable on its point of an Arakawa C-grid (tracers at the cell centres, velocities on the faces, vorticity at the corners), frames the interior with one ghost ring, and moves fields between points.

**Key equations**
- The finite-volume form gridax computes: $\frac{\mathrm{d}\bar{q}_{j,i}}{\mathrm{d}t} = -\frac{F^x_{j,i+1/2} - F^x_{j,i-1/2}}{\Delta x} - \frac{F^y_{j+1/2,i} - F^y_{j-1/2,i}}{\Delta y}$
- Same-index staggering: $\bar{q}_{j,i}$ at T, $u_{j,i+1/2}$ at U, $v_{j+1/2,i}$ at V and $\zeta_{j+1/2,i+1/2}$ at X, each in an array of shape $(N_y, N_x)$ that includes the ghost ring
- Why stagger: on a colocated grid the centred difference of $q_i = (-1)^i$ is zero, so a checkerboard is invisible to the gradient
- A move between points: $\bar{h}_{j,i+1/2} = \frac{1}{2}(h_{j,i} + h_{j,i+1})$, from T to U
- The metric on the sphere: $\Delta x = R \cos\varphi \Delta\lambda$ and $\Delta y = R \Delta\varphi$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | A tracer round an island: gridax in one example | — | exists Y `quickstart`, on `CartesianCGrid2D.from_interior`, `Mask2D.from_mask`, `GridOps`, `advect`, `area_sum` | a closed basin with an island, a total kept to the last bit |
| 01 | Why stagger: four points and a ghost ring | — | exists Y `cgrid_discretization`, port N `cgrid_and_boundaries` (part), on `CartesianCGrid2D`, `ArakawaCGrid2D` | T, U, V and X points, `spacing`, the colocated checkerboard |
| 02 | Located fields and moves between points | — | exists Y `fields`, Y `interpolation`, on `CField`, `combine`, `interpolate`, `stagger`, `collocate` | a field that knows its point, `StaggerMismatchError`, A-grid against C-grid |
| 03 | Spherical, stretched and layered grids | — | exists (part) Y `multilayer_vs_3d`, on `SphericalCGrid2D`, `StretchedCGrid2D`, `CartesianCGrid3D` | the metric on the sphere, irregular axes, layers by `jax.vmap` against a 3-D grid |

**Note on 01.** N `cgrid_and_boundaries` is a sesmax docs notebook that imports only gridax; its sections on the four positions and on the ghost ring go to 01, and its sections on boundary rules and periodic channels to Part 4.00.

**Note on 03.** A stretched grid takes only the moves, the first-order vector calculus and the reductions (the module docstring of `StretchedCGrid2D`), and a `CurvilinearGrid2D` has a uniform metric (its docstring).

**Links out.**
- functax Part 3 Geometry: where the samples live, on [the discretisation page](#tutorials-disc-functax-3), for point sets and coordinates off a grid.

(tutorials-pde-gridax-1)=
### Part 1 · Masks: land, sea and the coast (gridax)

A coastline is one boolean array at the cell centres, and the mask of every other point follows from it; the part derives the staggered masks, then counts how far a stencil can reach from each cell before it meets land, which is what keeps a wide stencil safe at the coast.

**Key equations**
- Face masks from the T mask: a face is wet when both its cells are, $m^U_{j,i+1/2} = m^T_{j,i} m^T_{j,i+1}$; a strict corner needs all four cells and a lenient one any of them
- A mask from bathymetry: $m^T_{j,i} = 1$ where the depth exceeds a minimum, $d_{j,i} > d_{\min}$
- Stencil capability: $c^{x+}_{j,i}$, the number of consecutive wet cells from $(j, i)$ in the $+x$ direction, itself included, before land or the edge, and $c^{x-}$, $c^{y+}$, $c^{y-}$ alike
- A sponge ramp: a weight that rises linearly from 0 at every wall to 1 in the interior over a width of $n$ cells

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Staggered masks from one T-point mask | — | exists X `demo_masks`, Y `masks`, on `Mask2D.from_mask`, `Mask2D.from_bathymetry`, `Mask2D.from_dimensions` | wet T, U, V and X points, `mask.wet(at="U")`, land and coast classes |
| 01 | How far a stencil reaches: capability, coast ghosts and sponges | — | new, on `StencilCapability2D`, `count_contiguous`, `CoastGhosts`, `dilate_mask`, `make_sponge` | contiguous wet cells per direction, the dry side of a coast, a ramp to the walls |

(tutorials-pde-gridax-2)=
### Part 2 · Finite differences: stencils from Taylor series (gridax)

A derivative on a grid is a weighted sum of neighbouring values whose weights make it exact on polynomials, so the part derives the weights first, then applies them as raw stencils, as canonical operators that add the metric, and as the Arakawa Jacobian, whose weights are chosen to keep energy and enstrophy.

**Key equations**
- Taylor conditions for the weights $c_k$ at offsets $s_k$: $\sum_{k=1}^{K} c_k \mu_m(s_k) = n! \delta_{mn}$ for $m = 0, \ldots, K - 1$, with $\mu_m(s) = s^m$ for point values and the average of $x^m$ over the unit cell centred on $s$ for cell averages
- Fourth-order staggered first derivative: $\partial_x h_{i+1/2} \approx (h_{i-1} - 27 h_i + 27 h_{i+1} - h_{i+2}) / (24 \Delta x)$
- Divergence at T and vorticity at X: $\delta_x u / \Delta x + \delta_y v / \Delta y$ and $\zeta = \delta_x v / \Delta x - \delta_y u / \Delta y$
- Five-point Laplacian: $(h_{j,i+1} - 2 h_{j,i} + h_{j,i-1}) / \Delta x^2 + (h_{j+1,i} - 2 h_{j,i} + h_{j-1,i}) / \Delta y^2$
- Arakawa Jacobian: $J = (J^{++} + J^{+\times} + J^{\times+}) / 3$, with $\sum_{j,i} \psi J(\psi, q) = 0$ and $\sum_{j,i} q J(\psi, q) = 0$ in a periodic box

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Stencil weights from the Taylor conditions | — | new, from Y `stencils` (The derivative stack), on `difference_offsets`, `difference_coeffs`, `nonuniform_coeffs` | exact rational weights, point values against cell averages, collocated against staggered |
| 01 | Raw stencils and the canonical differences | — | exists Y `stencils`, Y `difference`, on `diff_x_fwd_2d`, `avg_xfwd_yfwd_2d`, `staggered_difference`, `staggered_average`, `difference` | index arithmetic first, then the metric; forward and backward; fourth and sixth order |
| 02 | Vector calculus on the C-grid | — | exists Y `spatial_operators`, on `gradient`, `divergence`, `curl`, `grad_perp`, `laplacian` | divergence at T, vorticity at X, velocities from a streamfunction |
| 03 | The Arakawa Jacobian: energy and enstrophy to round-off | — | new, on `arakawa_jacobian` | three Jacobians averaged, Σ ψ J = 0 and Σ q J = 0 |

**Note on 03.** This is the build step of the course's chapter 12 (finite differences), with the library function in place of the hand-written one.

**Links out.**
- functax Part 6 Differentiate, on [the discretisation page](#tutorials-disc-functax-6), for derivatives of interpolants and functions off a grid.

(tutorials-pde-gridax-3)=
### Part 3 · Finite volumes: fluxes, limiters and WENO (gridax)

In flux form a cell changes only by what crosses its faces, so the total is kept by construction and the whole question is the value of the tracer on a face; the part goes from first-order upwinding, which smears, through limiters to WENO, in one and two dimensions and next to land.

**Key equations**
- Flux form: $\frac{\mathrm{d}\bar{q}_i}{\mathrm{d}t} = -(F_{i+1/2} - F_{i-1/2}) / \Delta x$, with $F_{i+1/2} = u_{i+1/2} q_{i+1/2}$
- Upwind face value: $q_{i+1/2} = \bar{q}_i$ when $u_{i+1/2} > 0$ and $\bar{q}_{i+1}$ otherwise, first order and diffusive
- A limited face value: $q_{i+1/2} = \bar{q}_i + \frac{1}{2} \phi(r_i) (\bar{q}_{i+1} - \bar{q}_i)$ with $r_i = (\bar{q}_i - \bar{q}_{i-1}) / (\bar{q}_{i+1} - \bar{q}_i)$, and minmod $\phi(r) = \max(0, \min(1, r))$
- WENO: $q_{i+1/2} = \sum_k \omega_k q^{(k)}_{i+1/2}$ over candidate stencils, with $\omega_k \propto d_k / (\epsilon + \beta_k)^2$ from the optimal weights $d_k$ and the smoothness indicators $\beta_k$
- Rusanov flux: $F_{i+1/2} = \frac{1}{2} a (q_L + q_R) - \frac{1}{2} \vert a \vert (q_R - q_L)$
- A smooth absolute value: $\vert x \vert \approx \sqrt{x^2 + \epsilon^2}$, with a nonzero gradient at the origin

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Flux form and upwinding in one dimension | — | exists (part) X `advection_1d_schemes`, Y `advection`, on `advect`, `reconstruct`, `Upwind`, `upwind_flux` | a square wave, conservation by construction, numerical diffusion |
| 01 | Limiters and WENO: between smearing and ringing | — | exists (part) X `advection_1d_schemes`, Y `schemes`, on `TVD`, `WENO`, `minmod`, `van_leer`, `superbee`, `mc`, `weno_stencils`, `optimal_weights`, `smoothness_matrix` | monotone face values, nonlinear weights from linear parts |
| 02 | Two dimensions: a cosine bell in solid-body rotation | — | exists X `advection_2d_rotation` | one revolution, peak erosion and shape for each scheme |
| 03 | Advection next to land | — | exists X `advection_2d_masked`, on `Adaptive`, `Mask2D` | each face falls back to the widest stencil that fits |
| 04 | Nonlinear and vertical fluxes, and limiters with a gradient | — | new, on `rusanov_flux`, `advect_vertical`, `diffuse_vertical`, `smooth_abs`, `smooth_max`, `smooth_clamp` | local Lax–Friedrichs, transport between levels, surrogates for `jax.grad` |

**Note on 00 and 01.** X `advection_1d_schemes` compares upwind, TVD and WENO on one square wave; its upwind half is 00 and the rest is 01. The three advection notebooks step with integrix's `rk3_ssp_step` (their imports).

**Links out.**
- integrix Part 7.02 Stability: the step a scheme survives, on [the integration page](#tutorials-integ-integrix-7), for the CFL limit of each scheme.
- integrix Part 10.00 Semi-Lagrangian advection, [below](#tutorials-pde-integrix-10), for advection along the flow instead of across the grid.

(tutorials-pde-gridax-4)=
### Part 4 · Boundary conditions: rules for the ghost ring (gridax)

A stencil next to a wall reads the ghost ring, so a boundary condition is a rule that fills it, chosen so that the condition holds on the face; the part fills the ghosts for one condition at a time, then composes them per face into channels, closed basins and walls for a vector.

**Key equations**
- Dirichlet at a cell-centred wall: $\phi_{-k} = 2 g - \phi_k$, so the mean across the face is $g$
- Robin: $a \phi + b \partial_n \phi = c$ on the wall, which is Dirichlet for $b = 0$ and Neumann for $a = 0$
- Periodic: the ghosts on one side copy the interior cells next to the other side
- Slip: the tangential wall value is $a$ times the interior one, with $a = 1$ free slip and $a = 0$ no slip
- Sponge: $\phi_{-k} = (1 - w) \phi_k + w b$, which relaxes the ghosts towards a background $b$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | A boundary condition is a rule for the ghosts | — | port N `cgrid_and_boundaries` (part), exists Y `boundary_conditions`, on `BC`, `fill_ghosts`, `Dirichlet`, `Neumann`, `Periodic`, `Reflective`, `Outflow` | one rule per face, periodic boxes and channels, `interior` and `embed` |
| 01 | Walls for a vector, slip and sponges | — | new, from Y `boundary_conditions` (Composing boundary conditions), on `Wall`, `Slip`, `Robin`, `Extrapolation`, `Sponge`, `BC.wall_normal`, `BC.wall_tangential` | normal and tangential components, free against no slip, an open boundary relaxed |

(tutorials-pde-gridax-5)=
### Part 5 · The terms of a rotating model: diffusion, Coriolis and momentum (gridax)

The right-hand side of an ocean or atmosphere model is a sum of a few terms, and on the C-grid each has a form that keeps a budget: diffusion as a divergence of fluxes that vanish through dry faces, Coriolis in a form that does no work, and momentum advection in vector-invariant form.

**Key equations**
- Diffusion in flux form: $\partial_t q = \nabla \cdot (\kappa \nabla q)$, with no flux through a dry face, and biharmonic diffusion $-\kappa_4 \nabla^2 (\nabla^2 q)$
- Viscous stress: $\nabla \cdot (2 \nu \mat{E})$ from the tension $D_T = \delta_x u - \delta_y v$ at T and the shear $D_S = \delta_x v + \delta_y u$ at X, which removes energy for $\nu \ge 0$
- Coriolis in the energy-conserving form of Sadourny (1975): $(+f v, -f u)$ with $f$ at the corners, so $\sum u \partial_t u + \sum v \partial_t v = 0$ for any $f$
- Vector-invariant momentum advection: $\partial_t u = \zeta \bar{v} - \delta_x K$ and $\partial_t v = -\zeta \bar{u} - \delta_y K$, with $\zeta$ at X and $K = \frac{1}{2}(\bar{u}^2 + \bar{v}^2)$ at T
- Vortex force: $(+q V, -q U)$ with $q = (\zeta + f) / h$ and the mass fluxes $U = h u$, $V = h v$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Diffusion: harmonic, biharmonic and the viscous stress | — | exists (part) Y `spatial_operators`, on `diffuse`, `diffusive_fluxes`, `biharmonic`, `stress_divergence`, `biharmonic_stress_divergence` | masked fluxes, scale-selective damping, a stress with no trace |
| 01 | Coriolis that does no work | — | new, on `coriolis` | f at the corners, the four-point mean, energy kept to rounding |
| 02 | Momentum advection in vector-invariant form | — | new, on `advect_momentum`, `vortex_force`, `pv_flux`, `vorticity_flux_upwind`, `bernoulli_potential` | the energy, enstrophy and Arakawa–Lamb forms |

**Links out.**
- sesmax Part 9.02 Diffusion, hyperviscosity and Smagorinsky, [below](#tutorials-pde-sesmax-9), for these terms as parameterizations that a model swaps.

(tutorials-pde-gridax-6)=
### Part 6 · Diagnostics: integrals, energy and vorticity (gridax)

A run is read through a few integrals over the wet cells (a tracer total, the kinetic energy, the enstrophy) and a few fields (potential vorticity, strain, the Okubo–Weiss parameter); the part computes them on Cartesian and spherical grids, so that a budget that should close can be seen to close.

**Key equations**
- An area integral over the wet cells: $\sum_{j,i} m_{j,i} A_{j,i} q_{j,i}$, with $A_{j,i}$ the cell areas and $m_{j,i}$ the mask
- Kinetic energy at T: $K = \frac{1}{2}(\bar{u}^2 + \bar{v}^2)$, and enstrophy $Z = \frac{1}{2} \zeta^2$
- Available potential energy $\frac{1}{2} g' (h - H)^2$ and potential enstrophy $\frac{1}{2} q^2 h$
- Quasi-geostrophic potential vorticity: $q = \nabla^2 \psi / f_0 + \beta (y - y_0) / f_0$, with a stretching term for a stack of layers
- Okubo–Weiss: $W = S_n^2 + S_s^2 - \omega^2$, negative in the cores of vortices

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Integrals over the wet cells | — | new, on `area_sum`, `area_mean`, `area_weights`, `masked_mean`, `masked_moments`, `volume_sum` | a tracer budget closed to rounding, statistics that skip land |
| 01 | Energy, enstrophy, potential vorticity and eddies | — | new, on `kinetic_energy`, `enstrophy`, `available_potential_energy`, `potential_enstrophy`, `qg_potential_vorticity`, `sw_potential_vorticity`, `okubo_weiss` | the invariants of a run, eddies picked out, `streamfn_to_ssh` and `geostrophic_velocity` |

**Note on the part.** Spectra of these quantities belong to `diagnostix.spectra`, and the checks that a model keeps them (conservation, translation, convergence) are sesmax Part 12, [below](#tutorials-pde-sesmax-12).

(tutorials-pde-spectraldiffx)=
## Track B · Global modes: spectraldiffx (8 notebooks)

spectraldiffx Parts 4 (fast elliptic solves) and 5 (pseudospectral PDEs) come later on this page, in the elliptic and simulation sections.

(tutorials-pde-spectraldiffx-0)=
### Part 0 · A derivative is a multiplication (spectraldiffx)

In a periodic box a smooth field is a sum of Fourier modes, and each mode is differentiated by multiplying it by $ik$, so a derivative costs two transforms and is exact to the resolution; the part differentiates in one dimension, compares the error with that of a stencil, and builds the vector calculus of two and three dimensions.

**Key equations**
- Fourier derivative: $\widehat{\partial_x u}(k) = i k \hat{u}(k)$, with $k = 2\pi m / L$ for $m = -N/2, \ldots, N/2 - 1$
- Spectral accuracy: for a smooth periodic $u$ the error falls faster than any power of $1/N$, where a stencil of order $p$ falls as $\Delta x^p$
- Laplacian and its inverse: $\widehat{\nabla^2 u} = -\vert \vect{k} \vert^2 \hat{u}$, and $\nabla^{-2}$ divides by $-\vert \vect{k} \vert^2$ with the mean set to zero
- Velocity from a streamfunction: $(u, v) = (-\partial_y \psi, \partial_x \psi)$
- Leray projection onto the divergence-free part: $\hat{\vect{v}}_s = \hat{\vect{v}} - \vect{k} (\vect{k} \cdot \hat{\vect{v}}) / \vert \vect{k} \vert^2$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Differentiating in Fourier space in one dimension | — | exists S `demo_1d`, on `FourierGrid1D.from_N_L`, `SpectralDerivative1D` | ik as a multiplier, spectral against algebraic convergence |
| 01 | Gradient, divergence, curl and Laplacian in two and three dimensions | — | exists S `demo_2d`, on `FourierGrid2D`, `SpectralDerivative2D`, `SpectralDerivative3D` | `inverse_laplacian`, `velocity_from_streamfunction`, `project_vector` |

**Links out.**
- functax Part 9 Transform: between values and coefficients, on [the discretisation page](#tutorials-disc-functax-9), for transforms as maps with adjoints.
- geonnax Part 7.00 Operators in a basis, on [the fields page](#tutorials-nf-geonnax-7), where the multiplier is learnt instead of fixed.

(tutorials-pde-spectraldiffx-1)=
### Part 1 · Aliasing, dealiasing and filters (spectraldiffx)

A product of two fields has modes up to the sum of theirs, and on $N$ points the excess folds back onto the resolved modes as aliasing; the part shows it, removes it with the two-thirds rule inside the Jacobian and the advection term, and damps the smallest scales with filters and hyperviscosity.

**Key equations**
- Aliasing: on $N$ points the modes $k$ and $k + N$ coincide, so a quadratic product of fields resolved to $K$ puts energy at $2K$ that folds back
- Two-thirds rule: the modes with $\vert k \vert > \frac{2}{3} k_{\max}$ are zeroed before a quadratic product
- Jacobian: $J(\psi, q) = \partial_x \psi \partial_y q - \partial_y \psi \partial_x q$, with the derivatives in Fourier space and the products in physical space
- Exponential filter: $\sigma(k) = \exp(-\alpha (\vert k \vert / k_{\max})^{p})$
- Hyperviscosity: $\partial_t u = (-1)^{n+1} \nu \nabla^{2n} u$, a multiplier $-\nu \vert \vect{k} \vert^{2n}$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Aliasing and the two-thirds rule | — | new, from Z `fourier` (Aliasing, Dealiasing), on `dealias_filter`, `apply_dealias`, `jacobian`, `advection_scalar` | modes that fold back, a dealiased product |
| 01 | Filters and hyperviscosity | — | exists (part) S `demo_1d`, from Z `fourier` (Spectral filters), on `SpectralFilter1D`, `SpectralFilter2D`, `exponential_filter`, `hyperviscosity` | damping by scale, the order of a filter |

(tutorials-pde-spectraldiffx-2)=
### Part 2 · Chebyshev: walls without periodicity (spectraldiffx)

A box with walls is not periodic, and a Fourier series of it rings at the edges; Chebyshev polynomials on nodes clustered at the walls keep spectral accuracy there, and boundary values enter a solve directly.

**Key equations**
- Gauss–Lobatto nodes: $x_j = \cos(\pi j / N)$ for $j = 0, \ldots, N$
- Chebyshev expansion: $u(x) = \sum_{n=0}^{N} a_n T_n(x)$ with $T_n(\cos\theta) = \cos(n\theta)$, so the transform is a cosine transform
- Derivative of the coefficients: $c_{n-1} a'_{n-1} = a'_{n+1} + 2 n a_n$, with $c_0 = 2$ and $c_n = 1$ otherwise
- Clenshaw–Curtis quadrature: $\int_{-1}^{1} u(x) \mathrm{d}x \approx \sum_j w_j u(x_j)$
- A boundary-value problem: $u'' - \alpha u = f$ on $[-L, L]$, with Dirichlet or Neumann values at $\pm L$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Nodes, transform and derivative | — | new, from Z `chebyshev`, on `ChebyshevGrid1D`, `ChebyshevTransform1D`, `ChebyshevDerivative1D`, `chebyshev_derivative_coeffs`, `clenshaw_curtis_weights` | clustering at the walls, the recurrence, integrals by `chebyshev_integral_coeffs` |
| 01 | Boundary-value problems, and two dimensions | — | new, from Z `chebyshev` (The Chebyshev Helmholtz solver), on `ChebyshevHelmholtzSolver1D`, `ChebyshevPoissonSolver2D`, `ChebyshevDerivative2D`, `ChebyshevFilter1D`, `cheb_dealias_product` | boundary elimination, tensor products, a dealiased product |

**Links out.**
- functax Part 7 Integrate: quadrature rules as data, on [the integration page](#tutorials-integ-functax-7), for Clenshaw–Curtis as a rule.

(tutorials-pde-spectraldiffx-3)=
### Part 3 · The sphere: spherical harmonics (spectraldiffx)

On the sphere the modes are spherical harmonics, the eigenfunctions of the Laplace–Beltrami operator, so a Poisson solve is a division by $-\ell(\ell+1)/R^2$, and a wind splits into a streamfunction and a velocity potential by two such solves.

**Key equations**
- Expansion: $u(\lambda, \varphi) = \sum_{\ell} \sum_{m=-\ell}^{\ell} \hat{u}_\ell^m Y_\ell^m(\lambda, \varphi)$, by an FFT in longitude and Gauss–Legendre quadrature in latitude
- Eigenfunctions: $\Delta_S Y_\ell^m = -\frac{\ell(\ell+1)}{R^2} Y_\ell^m$
- Vorticity inversion: $\Delta_S \psi = \zeta$, so $\hat{\psi}_\ell^m = -R^2 \hat{\zeta}_\ell^m / (\ell(\ell+1))$ for $\ell > 0$
- Helmholtz decomposition: a wind as a rotational part from a streamfunction $\psi$ and a divergent part from a velocity potential $\chi$, with $\Delta_S \psi = \zeta$ and $\Delta_S \chi = \delta$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | The spherical-harmonic transform and derivatives on the sphere | — | new, from Z `spherical`, on `SphericalGrid2D`, `SphericalHarmonicTransform`, `SphericalDerivative2D`, `SphericalFilter2D` | Gauss–Legendre latitudes, `laplacian_eigenvalues`, `advection_scalar` |
| 01 | Inversions on the sphere | — | new, from Z `spherical` (Helmholtz/Poisson equations on the sphere), on `SphericalPoissonSolver`, `SphericalHelmholtzSolver`, `SphericalVorticityInversionSolver`, `SphericalDivergenceInversionSolver`, `SphericalHelmholtzDecomposition` | ψ from ζ, χ from δ, a wind split in two |

**Note on the part.** spectraldiffx has no docs notebook on Chebyshev or spherical methods, so Parts 2 and 3 are new.

**Links out.**
- functax Part 12 The sphere, on [the discretisation page](#tutorials-disc-functax-12), for rules and point sets on the sphere.
- functax Part 1.02 Fields on the sphere, on [the fields page](#tutorials-nf-functax-1), for spherical harmonics as a fixed basis.

(tutorials-pde-elliptic)=
## Where the tracks meet: elliptic solves (12 notebooks)

A streamfunction recovered from vorticity, a pressure that keeps a flow divergence-free and the inversion of potential vorticity are elliptic solves, $(\nabla^2 - \lambda) \psi = f$, taken inside the tendency at every evaluation.
Four libraries hold one solve at four rungs: spectraldiffx the transforms that diagonalise it in a rectangle (Part 4), gaussx-linalg the solver algebra (Part 11), gridax the operator of a masked C-grid handed to that algebra (Part 7), and sesmax the functions a model calls (Part 5, [below](#tutorials-pde-sesmax-5)).
The section follows that order, from the exact fast solve to the iterative and corrected ones.

**Note on two solvers of each kind.** gaussx-linalg exports a `CapacitanceSolver` and a `MultigridSolver`, and so do spectraldiffx (`CapacitanceSolver`, re-exported by `gridax.solvers`) and gridax (`MultigridSolver`); the course's chapter 23 says the duplicates should move to gaussx. Until they do, spectraldiffx Part 4.04 teaches its capacitance solver, gaussx Part 11 its own and the algebra, and gridax Part 7.01 its multigrid.

(tutorials-pde-spectraldiffx-4)=
### Part 4 · Fast elliptic solves: transforms that diagonalise the Laplacian (spectraldiffx)

In a rectangle the five-point Laplacian is diagonalised by a sine, cosine or Fourier transform chosen by the boundary condition, so a Poisson or Helmholtz solve is a transform, a division by known eigenvalues and an inverse transform; the part chooses the transform, compares the discrete eigenvalues with the continuous ones, solves with mixed and inhomogeneous boundaries, and corrects the rectangle for a coastline with a capacitance matrix.

**Key equations**
- Helmholtz: $(\nabla^2 - \lambda) \psi = f$, and Poisson for $\lambda = 0$
- One axis with Dirichlet walls on a regular grid (DST-I): $\lambda_k = -\frac{4}{\Delta x^2} \sin^2(\frac{\pi (k+1)}{2(N+1)})$ for $k = 0, \ldots, N - 1$
- The solve: $\hat{\psi}_{kl} = \hat{f}_{kl} / (\lambda^x_k + \lambda^y_l - \lambda)$, then the inverse transform
- The transform by boundary: DST-I for Dirichlet on nodes, DST-II for Dirichlet on cell centres, DCT-II for Neumann on cell centres and the FFT for periodic; the Neumann and periodic Poisson problems have a null mode, $\lambda_0 = 0$, fixed by a zero-mean gauge
- Capacitance: the rectangular solve corrected by $N_b$ precomputed Green's functions at the inner boundary points, so that the solution vanishes on the coast

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Which transform for which boundary | — | exists Z `transforms_guide`, Z `spectral_transforms`, on `dst`, `dct`, `dstn`, `dctn`, `idstn`, `idctn` | DST and DCT of types I to IV, `norm="ortho"` and Parseval |
| 01 | Eigenvalues of the discrete Laplacian | — | exists S `eigenfunction_gallery`, S `ps_vs_fd2_eigenvalues`, on `dst1_eigenvalues`, `dct2_eigenvalues`, `fft_eigenvalues`, `dst1_eigenvalues_ps` | finite-difference against pseudospectral eigenvalues, regular against staggered grids |
| 02 | Poisson and Helmholtz in a box | — | exists S `demo_elliptic_solvers`, S `solver_comparison`, on `solve_poisson_dst`, `solve_helmholtz_dct`, `solve_poisson_fft`, `DirichletHelmholtzSolver2D`, `StaggeredDirichletHelmholtzSolver2D`, `SpectralHelmholtzSolver2D` | the three boundary families, the null mode, regular against staggered grids |
| 03 | Mixed and inhomogeneous boundaries | — | exists S `mixed_bc_solvers`, S `inhomogeneous_bcs`, on `MixedBCHelmholtzSolver2D`, `solve_helmholtz_2d`, `solve_poisson_2d`, `modify_rhs_2d` | one condition per side of each axis, boundary values moved into the right-hand side |
| 04 | Irregular domains: the capacitance matrix | — | exists S `demo_capacitance`, Z `capacitance_guide`, on `build_capacitance_solver`, `CapacitanceSolver` | Green's functions offline, fast solves online, a circular basin |

**Note on 03.** S `inhomogeneous_bcs` imports eigenvalue functions from `spectraldiffx._src`; the rewrite uses the public names.

**Links out.**
- gaussx Part 3 Operators of the spectral form: Toeplitz and circulant, on [the GP page](#tutorials-gp-gaussx-3), for the circulant reading of the periodic solve.
- gaussx Part 11.01 Fast diagonalisation, [below](#tutorials-pde-gaussx-11), for the same solve written as a Kronecker sum.

(tutorials-pde-gaussx-11)=
### Part 11 · Elliptic solves on grids: Poisson and Helmholtz (gaussx-linalg)

Inverting a streamfunction from vorticity, or a pressure from a divergence, is a Poisson or Helmholtz solve on a grid, and it is the same solve as the posterior mean of a field with an SPDE precision.
gaussx holds the solvers a grid library calls (a front door for a raw stencil, fast diagonalisation, multigrid, and a capacitance correction for a coastline), and gridax and spectraldiffx supply the stencils and transforms.

**Key equations**
- Helmholtz on a grid: $(\nabla^2 - \lambda) \psi = q$, discretised as $(\mat{L}_x \oplus \mat{L}_y - \lambda \mat{I}) \gvect{\psi} = \vect{q}$
- Fast diagonalisation: $\mat{L}_x \oplus \mat{L}_y = (\mat{Q}_x \otimes \mat{Q}_y)(\gmat{\Gamma}_x \oplus \gmat{\Gamma}_y)(\mat{Q}_x \otimes \mat{Q}_y)^\top$, so a solve is two changes of basis and a division
- Jacobi preconditioner: $\mat{M}^{-1} = \mathrm{diag}(1 / \vert \mathrm{diag}(\mat{A}) \vert)$
- Galerkin coarse operators: $\mat{A}_{\ell+1} = c \mat{P}_\ell^\top \mat{A}_\ell \mat{P}_\ell$, with one V-cycle as $\mat{M}^{-1} \approx \mat{A}^{-1}$
- Capacitance correction: $\vect{x} = \vect{u} - \mat{A}_0^{-1} \sum_k \alpha_k \vect{e}_{b_k}$ with $\vect{u} = \mat{A}_0^{-1} \vect{f}$, $\gvect{\alpha} = \mat{C}^{-1} \vect{u}_b$ and $C_{kl} = [\mat{A}_0^{-1} \vect{e}_{b_l}]_{b_k}$
- Known values: $\tilde{\vect{g}} = \vect{g}$ on the known set, and the lifted right-hand side $\vect{b} - \mat{A}\tilde{\vect{g}}$ on the rest

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | A Poisson solve from a raw stencil | — | new, on `as_linear_operator`, `linear_solve`, `linear_solve_with_info`, `SolveInfo`, `JacobiPreconditioner` | a matvec as an operator, the sign of a negative-definite Laplacian, iterations and residual |
| 01 | Fast diagonalisation: the grid Laplacian as a Kronecker sum | — | new, on `KroneckerSum`, `kronecker_sum_solve`, `tridiagonal_solve`, `DiagonalizedOperator`, `as_diagonalized` | an exact solve from each axis's eigenpairs, the check for 00 |
| 02 | Multigrid: a V-cycle as a preconditioner | — | new, on `galerkin_levels`, `MultigridLevel`, `WeightedJacobi`, `MultigridPreconditioner`, `MultigridSolver` | CG iterations against grid size, with and without the V-cycle |
| 03 | Coastlines and boundary values: capacitance and known values | — | new, on `CapacitanceSolver`, `lift_known_values`, `solve_with_known_values`, `OperatorPreconditioner` | a rectangular fast solve corrected at land points, Dirichlet values lifted |

**Note on 02.** `galerkin_levels` materialises the coarse operators from the caller's prolongations, for small or moderate hierarchies; a grid library with stencils builds its own `MultigridLevel`s (its docstring).

**Note on 03.** With a singular base operator (periodic or Neumann Poisson) `CapacitanceSolver` takes the null vector and solves a bordered system, which the notebook shows on a closed basin.

**Links out**
- gaussx Part 5.00 Solver strategies and 5.01 Preconditioned CG ([the GP page](#tutorials-gp-gaussx-5)): the strategies these solvers plug into.
- gaussx Part 2.02 The SPDE precision ([the GP page](#tutorials-gp-gaussx-2)): the same elliptic operator read as a precision.
- gridax Part 7, [below](#tutorials-pde-gridax-7), and spectraldiffx Part 4, [above](#tutorials-pde-spectraldiffx-4): `gridax.solvers` builds `helmholtz_operator` as a gaussx operator, and spectraldiffx holds the DCT and DST solvers used as base solves.
- sesmax Part 5 Elliptic inversions, [below](#tutorials-pde-sesmax-5): ocean models whose streamfunction inversion is this solve.

(tutorials-pde-gridax-7)=
### Part 7 · Elliptic operators on the C-grid (gridax)

Where the rectangular fast solve of spectraldiffx does not fit (a coastline, a Neumann wall on T points), gridax hands gaussx the Helmholtz operator of the C-grid with its mask, a spectral preconditioner and a multigrid hierarchy built from the grid; the same operator, read as a precision, is a prior on the model's own grid.

**Key equations**
- The Helmholtz operator of the grid: $(\nabla_h^2 - \lambda) \psi$ by the five-point stencil, zero on dry points, as an operator that gaussx's CG can solve
- A spectral preconditioner: $\mat{M}^{-1}$ the fast rectangular solve of the unmasked operator, so CG only corrects for the coast
- The null space: with Neumann walls the Laplacian maps a constant on each wet component to zero, so the right-hand side and the solution are projected to zero mean there
- A V-cycle: smooth, restrict the residual to a coarser C-grid, solve there, prolong the correction and smooth again
- An SPDE prior: $\mat{Q} = \tau^2 (\kappa^2 - \nabla_h^2)^{\alpha}$ and $\mat{B} = \mat{Q}^{-1}$, with $\kappa$ an inverse correlation length and $\alpha$ the smoothness order

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | The Helmholtz operator of a masked C-grid, and a preconditioner | — | new, from Y `elliptic_solvers` (Iterative Solver), Y `solver_comparison`, on `helmholtz_operator`, `masked_helmholtz_operator`, `masked_laplacian`, `masked_neumann_laplacian`, `make_spectral_preconditioner` | CG from gaussx, `wet_components`, `project_zero_mean` |
| 01 | Multigrid on the C-grid | — | exists Y `multigrid_solver_usage`, Y `multigrid_solver`, on `build_multigrid_solver`, `MultigridSolver`, `multigrid_levels` | a V-cycle as a solver and as a preconditioner, a gradient through the solve |
| 02 | An SPDE prior on the model's grid | — | exists X `spde_prior`, on `helmholtz_operator`, `masked_helmholtz_operator` with gaussx-linalg | a Matérn precision, its log-determinant and square root, correlations that follow the coast |

**Note on the part.** Known boundary values (`SolveDomain`, `KnownValueLifting`, `coast_ring`, `boundary_ring`) are taught where a model uses them, in sesmax Part 5.03 [below](#tutorials-pde-sesmax-5), whose N `inhomogeneous_bcs_tutorial` imports `gridax.solvers`, with their algebra in gaussx Part 11.03 above; the capacitance solver of `gridax.solvers` is spectraldiffx's, Part 4.04 above.

**Links out.**
- gaussx Part 2.02 The SPDE precision, on [the GP page](#tutorials-gp-gaussx-2), and gaussx Part 8 Covariances for assimilation, on [the variational page](#tutorials-var-gaussx-8), for 02 read as a prior and as a background covariance.

(tutorials-pde-integrix)=
## Stepping in time: integrix (5 notebooks)

These two are Parts 9 and 10 of integrix's series; its Parts 7 and 8 (one step as a rule, its order and stability, and the steppers with the run loop) come first and are on [the integration page](#tutorials-integ-integrix-7).
Neither gridax nor spectraldiffx ships a stepper of its own: gridax's notebooks and `gridax.pipekit.ExplicitStep` use `integrix.march`, and spectraldiffx's notebooks use diffrax or a Runge–Kutta loop of their own.

(tutorials-pde-integrix-9)=
### Part 9 · Stiff and fast terms (integrix)

Diffusion and fast gravity waves force a step far smaller than the slow dynamics need; an IMEX scheme treats the stiff term implicitly with a matrix-free Newton solve, and a split-explicit scheme subcycles the fast mode inside each slow step.

**Key equations**
- A split right-hand side: $\dot{\vect{x}} = f_E(\vect{x}) + f_I(\vect{x})$, explicit and implicit
- IMEX-SSP2(2,2,2): $\vect{Y}_1 = \vect{x}_k + \gamma h f_I(\vect{Y}_1)$, $\vect{Y}_2 = \vect{x}_k + h f_E(\vect{Y}_1) + (1 - 2\gamma) h f_I(\vect{Y}_1) + \gamma h f_I(\vect{Y}_2)$, $\vect{x}_{k+1} = \vect{x}_k + \frac{h}{2} \sum_{i=1}^{2} (f_E(\vect{Y}_i) + f_I(\vect{Y}_i))$
- Implicit stage by Newton: $(\mat{I} - \gamma h \mat{J}_I) \gvect{\delta} = -\vect{r}$, solved by GMRES with Jacobian–vector products, so $\mat{J}_I$ is never formed
- Split-explicit: $M$ fast substeps of $h / M$ for the barotropic mode inside one slow step $h$ of the baroclinic one

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | IMEX: explicit advection, implicit diffusion | — | new, on `IMEX_SSP2`, `imex_ssp2_step` | stiffness, a step set by advection alone, second order in the coupled split |
| 01 | Matrix-free implicit stages and adaptive steps | — | new, on `imex_solver`, `imex_stepsize_controller` | Newton–GMRES on a large field, a PID controller |
| 02 | Split-explicit: fast barotropic, slow baroclinic | — | new, on `SplitExplicitRKSolver`, `SplitExplicitTerms`, `split_explicit_step` | subcycling, the time-mean of the fast mode, neutral stability of the substeps |

**Note on 01.** `imex_solver` is a `KenCarp3` diffrax solver whose implicit stage is matrix-free (its index entry), so 01 is diffrax's scheme with integrix's solve.

**Links out.**
- sesmax Part 1.02 Stiff terms in the implicit stage, [below](#tutorials-pde-sesmax-1), and sesmax Part 17 Assimilation into ocean models, on [the variational page](#tutorials-var-sesmax-17), for ocean models built on these steppers.

(tutorials-pde-integrix-10)=
### Part 10 · Along the flow and through samples (integrix)

Advection can be integrated along the flow instead of across the grid, which removes the CFL limit, and a forcing known only at samples (a reanalysis wind every six hours) must be read as a path between them; both are integrals along a trajectory.

**Key equations**
- Departure points by the midpoint rule: $\vect{s}_d = \vect{s} - \Delta t \vect{u}(t + \Delta t / 2, (\vect{s} + \vect{s}_d) / 2)$, solved by fixed-point iteration
- A semi-Lagrangian step: $x^{k+1}(\vect{s}) = x^k(\vect{s}_d)$, the old field read at the departure points
- A sampled forcing as a path: $\hat{u}(t) = (1 - \tau) u_j + \tau u_{j+1}$ for $t = t_j + \tau (t_{j+1} - t_j)$, for a linear fit

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Semi-Lagrangian advection: integrate along the flow | — | new, from T `07_marches`, on `departure_points`, `semi_lagrangian_step`, `SemiLagrangianSolver`, `SemiLagrangianTerm` | characteristics, a CFL above one, interpolation as the source of error |
| 01 | Forcing known at samples: a path through the data | — | new, from T `07_marches`, on `SampledPath` | a functax fit read as a diffrax path, exact integrals of the interpolant |

**Links out.**
- functax Part 0.02 Reading a field anywhere: interpolation plans and their adjoints, on [the fields page](#tutorials-nf-functax-0), for the read at the departure points and the fit of the samples.

(tutorials-pde-models)=
## Simulation I: a model by hand from each track (7 notebooks)

With a tendency from one track and a stepper from integrix or diffrax, a model is a few lines; these parts write whole models by hand, before sesmax writes them as sums of terms.

(tutorials-pde-gridax-8)=
### Part 8 · A model from the stencils: shallow water and quasi-geostrophy (gridax)

With the operators of Parts 2 to 7 the tendency of a model is a few lines, and stepping it with integrix gives a model by hand; the part builds shallow water and 1.5-layer quasi-geostrophy in a closed basin under a double-gyre wind, which is the running example of the numerical-methods course built from its stencils.

**Key equations**
- Linear shallow water: $\partial_t \eta = -H \nabla \cdot \vect{u} + \nu \nabla^2 \eta$ and $\partial_t u = -g \partial_x \eta + f v - r u + \nu \nabla^2 u + F_x$, with $v$ alike
- Nonlinear shallow water: the continuity equation with the full depth, $\partial_t \eta = -\nabla \cdot ((H + \eta) \vect{u})$, and momentum advection added
- 1.5-layer quasi-geostrophy: the potential-vorticity anomaly $q_a = \nabla^2 \psi - \psi / L_d^2$ advected, and $(\nabla^2 - 1 / L_d^2) \psi = q_a$ inverted at every step, with $L_d$ set by the reduced gravity $g'$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Shallow water in a closed basin, linear and nonlinear | — | exists X `swm_linear`, X `shallow_water`, on `GridOps`, `interior`, `embed` | the tendency term by term, a double gyre on a β-plane, integrix's `heun_step` |
| 01 | The 1.5-layer QG double gyre | — | exists X `qg_1p5_layer`, on `GridOps`, `solve_helmholtz_dst` | PV anomaly advected with `Upwind`, one DST inversion per step, western intensification |

**Note on 00.** X `shallow_water` adds the nonlinear terms to the model of X `swm_linear`, so the two become one notebook. The physics of the double gyre (geostrophic adjustment, western boundary layers) is sesmax Part 6, which runs the same models as classes; this part stays with how the tendency is written.

**Links out.**
- integrix Part 8 Steppers and the run loop, on [the integration page](#tutorials-integ-integrix-8), for `heun_step` and the other steppers.
- sesmax Part 6 Rotating flows, [below](#tutorials-pde-sesmax-6), for the same flows as model classes.

(tutorials-pde-gridax-9)=
### Part 9 · Operators in a pipeline (gridax)

Every canonical function has a twin in `gridax.pipekit`, an operator with a saved configuration and leaves that `jax.grad` reaches, for what goes around a model: diagnostics over a trajectory, ghost fills, and one explicit step that a rollout repeats.

**Key equations**
- An explicit step as an operator: $s \mapsto s + \Delta t \Phi(s)$ for $\partial_t s = F(s)$, with $\Phi$ the increment of Euler, Heun, SSP-RK3 or RK4 from integrix
- A rollout: $s_{k+1} = \mathrm{step}(s_k)$ for $k = 0, \ldots, N - 1$, under one scan

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Composing gridax with pipekit | — | exists X `pipekit_composition`, on `gridax.pipekit` (`Difference`, `Coriolis`, `FillGhosts`, `KineticEnergy`, `TotalEnergy`, `LinComb`, `ExplicitStep`) | an operator graph as a tendency, a rollout, a configuration as JSON, `check_operator` |

**Note on 00.** `ExplicitStep` adds no arithmetic: its `SCHEMES` are integrix's step functions (its module docstring), and it is the only stepper gridax ships.

**Links out.**
- pipekit-jax Part 1 A rollout under one scan, on [the experiments page](#tutorials-exp-pipekit-jax-1), and pipekit-ops Part 3 Configuration is data, on [the data page](#tutorials-data-pipekit-ops-3).

(tutorials-pde-spectraldiffx-5)=
### Part 5 · Pseudospectral PDEs: solitons, Navier–Stokes and quasi-geostrophic turbulence (spectraldiffx)

With derivatives, dealiased products and an inversion, a periodic PDE is a tendency of a few lines in Fourier space; the part runs solitons, two-dimensional turbulence, and quasi-geostrophic turbulence without and with a deformation radius.

**Key equations**
- Korteweg–de Vries: $\partial_t u + 6 u \partial_x u + \partial_x^3 u = 0$, with a stiff dispersive term
- Navier–Stokes in vorticity form: $\partial_t \omega + J(\psi, \omega) = \nu \nabla^{2n} \omega + F$, with $\nabla^2 \psi = \omega$
- Barotropic QG turbulence: $\partial_t q + J(\psi, q) = \nu \nabla^{2n} q - \mu q$, with $q = \nabla^2 \psi$
- 1.5-layer QG: $\partial_t q' + J(\psi, q') = -\beta v + \nu \nabla^{2n} q' + F$, with $(\nabla^2 - 1 / R^2) \psi = q'$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Solitons: the Korteweg–de Vries equation | — | exists S `kdv`, on `FourierGrid1D`, `SpectralDerivative1D` | a third derivative as a multiplier, two solitons passing, diffrax |
| 01 | Two-dimensional Navier–Stokes in vorticity form | — | exists S `navier_stokes_2d`, on `SpectralDerivative2D`, `SpectralHelmholtzSolver2D` | forced turbulence, hyperviscosity, an inversion per stage |
| 02 | Decaying QG turbulence, with fixed and adaptive steps | — | exists S `demo_qg`, S `pseudospectral_part2`, on `advection_scalar`, `SpectralFilter2D` | RK4 by hand against a step-size controller |
| 03 | The 1.5-layer QG model | — | exists S `qg_model`, on `FourierGrid2D`, `SpectralHelmholtzSolver2D` | a deformation radius, β, PV inversion as a Helmholtz solve |

**Note on the part.** spectraldiffx ships no stepper: S `demo_qg` writes an RK4 loop, and S `kdv`, `pseudospectral_part2`, `navier_stokes_2d` and `qg_model` call diffrax. S `kdv`, `navier_stokes_2d` and `qg_model` are also command-line scripts (`scripts/`), and the notebooks keep only the model.

**Links out.**
- integrix Part 9 Stiff and fast terms, [above](#tutorials-pde-integrix-9), for an implicit stage on the stiff dispersive and viscous terms.

(tutorials-pde-sesmax)=
## Simulation II: sesmax, a model as a sum of terms (42 notebooks)

sesmax writes the tendency of [](#eq-pde-method-of-lines) as one right-hand side split by who chooses its form,

$$
\frac{\mathrm{d}\vect{x}}{\mathrm{d}t} = f(\vect{x}, t; \gvect{\theta}_f) + p(\vect{x}; \gvect{\theta}) + u(t; \vect{w}) + \gvect{\eta}(t)
$$ (eq-pde-one-tendency)

where $\vect{x} \in \mathbb{R}^{D_x}$ is the state (a pytree of fields on a grid, or a ring of variables), $f$ is the resolved dynamics (advection, pressure, Coriolis) with physical parameters $\gvect{\theta}_f$, $p$ a parameterization that reads the state with parameters $\gvect{\theta}$, $u$ a forcing that does not read it with coefficients $\vect{w}$, and $\gvect{\eta}(t)$ the model error.
Each part is a `Term`, so the tendency is a `Sum` of terms and `jax.grad` reaches every coefficient.
sesmax calls the state $\vect{x}$, the $\vect{u}$ of [](#eq-pde-method-of-lines), and keeps $u$ for the forcing.
Parts 0 to 2 are the foundations (a model, its terms and its runs, 9 notebooks), and Parts 3 to 12 the simulation track (33 notebooks), from toy PDEs to layered ocean models on the sphere, the terms of $p$ and $u$ with known values, long runs and the checks that the code keeps its equations.
The estimation track that makes some leaves unknown (Parts 13 to 17) and Part 19 are on [the variational page](#tutorials-var).

(tutorials-pde-sesmax-0)=
### Part 0 · A model is a state, a tendency and a step (sesmax-core, sesmax-testing)

Before any grid, a model is a vector field on a pytree with a step that integrates it; the part writes the smallest model there is, runs Lorenz-63 as the first real one, and shows how a parameter is kept physical, frozen or open to an optimiser.

**Key equations**
- A model is a vector field: $\frac{\mathrm{d}\vect{x}}{\mathrm{d}t} = f(\vect{x}, t; \gvect{\theta})$, with boundary conditions applied before every evaluation
- One step as an integral: $\vect{x}_{k+1} = \mathcal{M}(\vect{x}_k) = \vect{x}_k + \int_{t_k}^{t_k + \Delta t} f(\vect{x}(t), t; \gvect{\theta}) \mathrm{d}t$
- Lorenz-63: $\dot{x} = \sigma (y - x)$, $\dot{y} = x (\rho - z) - y$, $\dot{z} = x y - \beta z$
- Sensitive dependence: $\delta(t) \sim \delta_0 e^{\lambda t}$, with $\lambda$ the leading Lyapunov exponent
- A positive leaf: $\theta = \log(1 + e^{\varrho})$, and one in an interval $\theta = a + (b - a) \mathrm{sigmoid}(\varrho)$, with $\varrho$ the stored value an optimiser moves

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | A model in ten lines: a state, a tendency and a step | — | new, from D `sesmax_core` (A model in ten lines), on `Model`, `State`, `Params`, `PhysConsts`, `Diagnostics` | `vector_field`, `apply_boundary_conditions`, `integrate` against `step`, dx/dt = −r x |
| 01 | Lorenz-63: the first simulation, its diagnostics and its gradient | — | exists N `lorenz63_simulation`, G `chaos_and_predictability` | `Lorenz63`, `L63State`, `L63Params`, `diagnose`, gradients by three adjoints, a Lyapunov exponent |
| 02 | Parameters that stay physical, stay put or stay trainable | — | new, from D `sesmax_core` (Constrained parameters), on `as_parameter`, `frozen`, `trainable_mask` | softplus and interval leaves, a leaf no gradient reaches, a mask for an optimiser |

**Note on 01.** The notebook calls itself the first sesmax simulation; its sections on ensembles under `jax.vmap` and on the Lyapunov exponent lead into Part 4.

**Note on 02.** The constrained leaves are built with `gauss_flows_maps.reparam`'s `Reparametrised`, which `Model` unwraps on every call so that gradients reach the stored value (the `Model` docstring); the notebook uses it and names gauss_flows_maps as its owner.

**Links out.**
- integrix Part 7 An ODE is an integral: one step as a rule, on [the integration page](#tutorials-integ-integrix-7), for the step as quadrature.

(tutorials-pde-sesmax-1)=
### Part 1 · A tendency is a sum of terms (sesmax-core, sesmax-testing)

The four parts of [](#eq-pde-one-tendency) are only useful if they can be swapped one at a time, so a right-hand side is a tree of terms: added, scaled, composed, and tagged for the implicit stage when one of them is stiff.

**Key equations**
- A sum of terms: $f(\vect{x}, t) = \sum_{j} c_j f_j(\vect{x}, t; \gvect{\theta}_j)$, by `Sum` and `Scaled`
- Composition: $(f_1 \circ f_2)(\vect{x}) = f_1(f_2(\vect{x}))$, by `Compose`
- A tendency of named fields: the field's tendency where a term writes, zero on every other field of the state
- An IMEX split: $f = f_E + f_I$, with $f_I$ tagged implicit and advanced by the implicit stage of the solver
- Linear shallow water as four terms: gravity wave, Coriolis $(f v, -f u)$, lateral diffusion and linear drag

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | A model as a sum of terms | — | new, from D `sesmax_core` (A model as a sum of terms), on `Term`, `TermFn`, `Sum`, `Scaled`, `Compose`, `TermModel`, `tendency_of` | f = 1 − 2 · 0.5 x, a term swapped without touching the model |
| 01 | Shallow water and Burgers assembled from their terms | — | exists (part) N `composable_models` | `LinearSWM2DTermModel`, `LinearSWMGravityWave`, `LinearSWMCoriolis`, `LinearSWMDiffusion`, `LinearSWMDrag`, `Burgers2DTermModel`, a gradient through the term tree |
| 02 | Stiff terms in the implicit stage | — | exists (part) N `composable_models` | `implicit`, `explicit`, `partition`, `build_diffrax_terms`, `imex_solver`, `imex_stepsize_controller` |

**Note on 00.** The helpers for located fields (`each`, `values`, `placed`, `map_fields`, `is_field`) are what a term on a C-grid uses to keep each field at its point; the notebook introduces them beside `tendency_of`, and Part 9 uses them for forcings.

**Note on 01 and 02.** N `composable_models` covers four questions; its sections 1 and 8 are 01, section 2 is 02, and sections 3 to 7 (the model as a pipekit operator) are Part 2.02.

**Links out.**
- integrix Part 9 Stiff and fast terms, [above](#tutorials-pde-integrix-9), for the IMEX scheme and its matrix-free implicit stage.

(tutorials-pde-sesmax-2)=
### Part 2 · Running a model (sesmax-core)

A model can be run as one diffrax solve, a step at a time, a scan of steps or an operator inside someone else's loop; the part shows which to use when, finds the largest step that survives, and makes a run fail at the first NaN instead of at the end.

**Key equations**
- One solve: $\vect{x}(t_1) = \vect{x}(t_0) + \int_{t_0}^{t_1} f(\vect{x}, t; \gvect{\theta}) \mathrm{d}t$, saved where asked
- A rollout: $\vect{x}_k = \mathcal{M}^k(\vect{x}_0)$ for $k = 1, \ldots, T$ in one `jax.lax.scan`, saved every `save_every` steps
- A corrected solve: $\frac{\mathrm{d}\vect{y}}{\mathrm{d}t} = P(f(t, B(\vect{y})))$, with $B$ the boundary fill and $P$ a projection of the tendency, at every stage
- One step as an operator: $(t, \vect{x}) \mapsto (t + \Delta t, \mathcal{M}(\vect{x}))$
- A guard: $x$ returned unchanged, or an error raised inside `jit` when $x$ is not finite, not positive or above a ceiling

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Four ways to run a model | — | new, on `Model.integrate`, `Model.step`, `rollout`, `solve_pde`, `Model.as_forward_model` | a solution with a time axis against a bare state, one scan, one compile for many parameter values |
| 01 | The step a scheme survives, and guards that fail fast | — | new, on `stable_step`, `guard_finite`, `guard_positive`, `guard_ceiling` | the advective and diffusive limits, a NaN caught inside `jit` |
| 02 | A model as a pipekit operator: a step in a cycle and a pipeline | — | exists (part) N `composable_models` | `ModelOp`, `ModelStep`, `Burgers2DOp`, a `Cycle` that drives it, a config that round-trips as JSON |

**Note on 00.** `as_forward_model` returns integrix's `DiffraxForwardModel` and refuses a model whose terms are an IMEX split or an SDE (its docstring); 00 shows the refusal.

**Note on 01.** `stable_step` is integrix's; the notebook applies it to a sesmax model and links out for where the limits come from.

**Links out.**
- integrix Part 7.02 Stability: the step a scheme survives, on [the integration page](#tutorials-integ-integrix-7), and Part 8 Steppers and the run loop, on [the integration page](#tutorials-integ-integrix-8).
- pipekit-cycle Part 0.01 What a `ForwardModel` is, on [the variational page](#tutorials-var-pipekit-cycle-0), and Part 1 Assimilation cycles, on [the variational page](#tutorials-var-pipekit-cycle-1), for the protocol `ModelOp` fills.
- pipekit-jax Part 1 A rollout under one scan, on [the experiments page](#tutorials-exp-pipekit-jax-1), for `ModelStep` as a `JaxOperator`.
- pipekit-ops Part 3 Configuration is data, on [the data page](#tutorials-data-pipekit-ops-3), for the JSON round trip.
- pipekit-train Part 1.01 From a forward model to training pairs, on [the experiments page](#tutorials-exp-pipekit-train-1), for an emulator trained on these runs (step 3 of the six-step cycle).

(tutorials-pde-sesmax-3)=
### Part 3 · Steps to Navier–Stokes (sesmax-testing)

Each process of a fluid model brings its own numerical lesson, so the part takes them one at a time on toy models, in one and two dimensions together: advection limits the step by the speed, diffusion by the square of the spacing, Burgers by both, an elliptic equation has no step at all, and Navier–Stokes combines them.

**Key equations**
- Linear convection: $\partial_t u + c \partial_x u = 0$, stable for $c \Delta t / \Delta x$ of order one
- Diffusion: $\partial_t u = \nu \partial_x^2 u$, stable for $\nu \Delta t / \Delta x^2 \le 1/2$
- Burgers: $\partial_t u + u \partial_x u = \nu \partial_x^2 u$, with a front resolved when the grid Péclet number $\mathrm{Pe}_\Delta = U \Delta x / \nu$ is below about 2
- Poisson and Helmholtz: $\nabla^2 \phi = f$ and $(\nabla^2 - \lambda) \phi = f$
- Vorticity and streamfunction: $\partial_t \omega + u \partial_x \omega + v \partial_y \omega = \nu \nabla^2 \omega$, with $\nabla^2 \psi = -\omega$, $u = \partial_y \psi$ and $v = -\partial_x \psi$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Linear convection in 1D and 2D | — | exists N `step01_linear_convection_1d`, N `step05_linear_convection_2d` | `LinearConvection1D`, `LinearConvection2D`, the CFL number, numerical diffusion of upwinding |
| 01 | Nonlinear convection in 1D and 2D | — | exists N `step02_nonlinear_convection_1d`, N `step06_nonlinear_convection_2d` | `NonlinearConvection1D`, `NonlinearConvection2D`, steepening into a shock |
| 02 | Diffusion in 1D and 2D | — | exists N `step03_diffusion_1d`, N `step07_diffusion_2d` | `Diffusion1D`, `Diffusion2D`, the parabolic limit |
| 03 | Burgers in 1D and 2D | — | exists N `step04_burgers_1d`, N `step08_burgers_2d` | `Burgers1D`, `Burgers2D`, the grid Péclet number |
| 04 | Laplace, Poisson and Helmholtz | — | exists N `step09_laplace_2d`, `step10_poisson_2d`, `step11_helmholtz_2d` | `PoissonSolver2D`, `LaplaceSolver2D`, `HelmholtzSolver2D`, a solve with no time step |
| 05 | Navier–Stokes: a cavity, a channel and Taylor–Green vortices | — | exists N `step12_cavity_flow`, N `step13_channel_flow` | `IncompressibleNS2D`, `NSVorticityState`, three problems and their walls |

**Note on the part.** The thirteen step notebooks become six, each answering one question in both dimensions, as the guide G `steps_to_navier_stokes` already groups them. N `step12_cavity_flow` imports from `sesmax_testing._src`; the rewrite uses the public names only.

**Links out.**
- gridax Parts 0 and 4, [above](#tutorials-pde-gridax-0), for the C-grid, the ghost ring and the boundary rules, which docs notebook N `cgrid_and_boundaries` teaches with gridax alone and which move there, and gridax Part 3, [above](#tutorials-pde-gridax-3), for the advection schemes (`gridax.schemes.Upwind` in step 13).

(tutorials-pde-sesmax-4)=
### Part 4 · Chaos and predictability (sesmax-testing)

A perfectly known model still loses its forecast, because small differences grow; the Lorenz rings show it in many variables and in two time scales, and the same growth sets how long a window can be before its gradient stops being trustworthy.

**Key equations**
- Lorenz-96: $\dot{x}_i = (x_{i+1} - x_{i-2}) x_{i-1} - x_i + F$ on a ring of $D_x$ variables, chaotic at $F = 8$
- Two-tier Lorenz-96: $\dot{X}_k = X_{k-1} (X_{k+1} - X_{k-2}) - X_k + F - \frac{h c}{b} \sum_j Y_{j,k}$, each slow $X_k$ driving $J$ fast $Y_{j,k}$
- The horizon of the gradient: $t_\epsilon = \max \lbrace t : \vert \nabla \mathcal{L}_t^\top \vect{v} - d_\epsilon(t) \vert / \vert \nabla \mathcal{L}_t^\top \vect{v} \vert \le \tau \rbrace$, with $d_\epsilon$ a central difference of size $\epsilon$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Lorenz-96: chaos on a ring | — | exists N `lorenz96_simulation` | `Lorenz96`, `L96State.init_state`, forcing regimes, ensemble spread |
| 01 | Two-tier Lorenz-96: slow and fast variables | — | exists N `lorenz96t_simulation` | `Lorenz96t`, `L96TState`, `lorenz96_two_tier`, the energy of each tier, coupling strength |
| 02 | How long a window can be: the horizon of the gradient | — | exists N `window_horizon_table`, G `choosing_a_window` | `horizon`, `Case`, `rollout`, the gradient against central differences window by window |

**Note on 02.** G `choosing_a_window` tabulates the gradient on Lorenz-96 growing from 5.7e+01 at a window of 1 to 1.1e+10 at a window of 12; the notebook reproduces the table, and Part 12.01 tests the gradient of one window.

**Links out.**
- vardax Part 2 Forward models and priors, on [the variational page](#tutorials-var-vardax-2), for vardax's own Lorenz models as forward models.

(tutorials-pde-sesmax-5)=
### Part 5 · Elliptic inversions (sesmax-core)

A balanced flow is recovered from its vorticity, and a pressure from a divergence, by an elliptic solve at every step; the part places each unknown on the C-grid, compares the four methods on four geometries, and handles a coastline and known boundary values.

**Key equations**
- Streamfunction: $(\nabla^2 - \lambda) \psi = \zeta$ at X points, with $\lambda = 0$ for Poisson
- Pressure of a projection: $\nabla^2 p = \nabla \cdot \vect{u}$ at T points
- Potential-vorticity inversion per layer or mode: $(\nabla^2 - \lambda_k) \psi_k = q_k$, with $\lambda_k = 1 / R_{d,k}^2$
- The walls as transforms: DST for $\psi = 0$, DCT for $\partial_n \psi = 0$, FFT for a periodic box
- A known value on the boundary: the lifted right-hand side $\vect{b} - \mat{A} \tilde{\vect{g}}$, with $\tilde{\vect{g}}$ the known values extended by zero

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | One inversion, four methods, four geometries | — | exists N `inversion_methods`, G `elliptic_inversions` | `streamfunction_from_vorticity`, `method=` spectral, CG, capacitance and multigrid, a mask |
| 01 | Streamfunction at X points, pressure at T points | — | exists N `streamfunction_inversion`, N `pressure_poisson` | `streamfunction_from_vorticity`, `pressure_from_divergence`, where each unknown lives, the `bc` choices |
| 02 | Potential-vorticity inversion and Helmholtz screening | — | exists N `helmholtz_screening` | `pv_inversion`, λ = 1/R², screening of the far field |
| 03 | Known boundary values | — | exists N `inhomogeneous_bcs_tutorial` | a throughflow on the walls, sparse interior values pinned like the coast |

**Links out.**
- gaussx Part 11 Elliptic solves on grids: Poisson and Helmholtz, [above](#tutorials-pde-gaussx-11), for the solvers (fast diagonalisation, multigrid, capacitance, known values) under these functions.
- gridax Part 7, [above](#tutorials-pde-gridax-7), for `gridax.solvers`, and spectraldiffx Part 4, [above](#tutorials-pde-spectraldiffx-4), for the DST and DCT transforms.

(tutorials-pde-sesmax-6)=
### Part 6 · Rotating flows: shallow water and quasi-geostrophy (sesmax-testing, sesmax-ocean)

Rotation changes what a fluid does with a disturbance: it adjusts to balance instead of spreading as waves, and a wind over a basin on a β-plane spins up two gyres with a current on the western wall; the part runs the same double gyre with gravity waves (shallow water) and without them (quasi-geostrophy).

**Key equations**
- Shallow water: $\partial_t h + \nabla \cdot (h \vect{u}) = 0$ and $\partial_t \vect{u} + (\vect{u} \cdot \nabla) \vect{u} + f \hat{\vect{z}} \times \vect{u} = -g \nabla h$
- Gravity-wave speed and deformation radius: $c = \sqrt{g H_0}$ and $L_d = \sqrt{g H_0} / f$
- Barotropic QG: $\partial_t q + J(\psi, q + \beta y) = \tau_0 F(y) - \kappa \nabla^2 \psi + \nu \nabla^2 q$, with $\nabla^2 \psi = q$
- Western boundary layers: $\delta_M = (\nu / \beta)^{1/3}$ (Munk) and $\delta_S = \kappa / \beta$ (Stommel), whichever is wider, resolved by the grid

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Gravity waves, linear and nonlinear | — | exists N `step14_gravity_waves_1d`, N `step15_shallow_water_1d` | `LinearShallowWater1D`, `NonlinearShallowWater1D`, `gravity_wave_1d`, `inertial_oscillation_1d`, steepening |
| 01 | Geostrophic adjustment | — | exists N `step16_geostrophic_adjustment`, G `rotating_flows` | `LinearShallowWater2D`, `geostrophic_adjustment_2d`, a step in height adjusting over L_d |
| 02 | The double gyre with gravity waves | — | exists N `step17_shallow_water_2d` | `NonlinearShallowWater2D`, `NonlinearSW2DState`, `check_munk_width` |
| 03 | The double gyre without them: barotropic QG | — | exists N `step18_barotropic_qg`, Q `sesmax-ocean` | `BarotropicQG`, `BarotropicQGState`, `qg_balance_residual`, one Poisson solve per step |

**Note on 03.** The design page of sesmax-ocean runs the gyre with $\delta_M = 31.5$ km on 15.6 km cells (A double gyre, from rest); the notebook uses the same regime, and Part 8.00 writes it again by its dimensionless numbers.

(tutorials-pde-sesmax-7)=
### Part 7 · The ocean models: layers, projections and the sphere (sesmax-ocean, sesmax-core)

Seven ocean models share one contract and differ in what they keep: the part adds the vertical (layers and their modes), quasi-geostrophy written as a projection of shallow water, and the sphere, and ends with the budgets and metrics that say what a run did without a truth to compare with.

**Key equations**
- Vertical modes: the coupling matrix $\mat{A} \in \mathbb{R}^{N_l \times N_l}$ of the layers, diagonalised through $\mat{D}^{1/2} \mat{A} \mat{D}^{-1/2}$, with deformation radii $R_m = 1 / (f_0 \sqrt{\lambda_m})$
- Layered QG: the potential vorticity $q_k$ of each layer advected by its own streamfunction $\psi_k$, which the modal inversion of Part 5.02 recovers from all the layers
- QG as a projection: $\mathcal{P} = \mathcal{G} (\mathcal{Q} \mathcal{G})^{-1} \mathcal{Q}$, idempotent, with $\mathcal{Q}$ the potential vorticity $\nabla \times \vect{u} - f_0 \eta / H$ of a shallow-water state and $\mathcal{G}$ the geostrophic state of a pressure
- A spectral energy budget: the change of energy per ring of wavenumbers as a sum of transfers, forcing and dissipation, with its residual
- Reference-free metrics: $E = \frac{1}{2} \int (u^2 + v^2) \mathrm{d}A$, $Z = \frac{1}{2} \int \zeta^2 \mathrm{d}A$ and $\sqrt{\langle (\nabla \cdot \vect{u})^2 \rangle}$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Layers, vertical modes and baroclinic instability | — | new, from D `sesmax_ocean` (Layered quasi-geostrophy), on `StratificationProfile`, `decompose_vertical_modes`, `layer_to_mode`, `mode_to_layer`, `BaroclinicQG` | Rossby radii, `check_static_stability`, `check_deformation_radius`, a `zonal_jet` that breaks |
| 01 | Many layers of shallow water, and QG as its projection | — | new, from D `sesmax_ocean` (Quasi-geostrophy as a projection), on `MultilayerShallowWater2D`, `ReparameterizedQG` | fronts and large thickness changes, one operator between two models |
| 02 | On the sphere | — | new, from D `sesmax_ocean` (On the sphere), on `SphericalQG`, `SphericalSWM` | the full Coriolis parameter on a band, walls at the poles, `check_equatorial_deformation_radius` |
| 03 | Reading a run: energy budgets and metrics without a truth | — | new, on `spectral_energy_budget`, `EnergyBudget`, `compute_eval_metrics` | `kinetic_energy`, `total_enstrophy`, `rms_divergence`, `geostrophic_imbalance` |

**Note on 00.** The initial conditions of the ocean models (`at_rest`, `gaussian_blob`, `step_function`, `zonal_jet`, `random_vorticity`, `uniform_westerly`, `geostrophic_balance`, `add_random_noise`, and the bottoms `flat` and `gaussian_mountain`) are introduced where they are first needed, in 00 and 01, rather than in a notebook of their own.

**Note on 01.** `barotropic_filter` and `multilayer` (which lifts a horizontal operator to many layers) are the vertical pieces of `sesmax_core.vertical` that the multilayer shallow-water model uses; the notebook names them, and `build_coupling_matrix` and `burger_to_g_prime` build the stratification of 00.

**Links out.**
- functax Part 12 The sphere, on [the discretisation page](#tutorials-disc-functax-12), for rules and point sets on the sphere.

(tutorials-pde-sesmax-8)=
### Part 8 · Scales and coordinates (sesmax-core)

The same ocean can be written in metres and seconds or in its dimensionless numbers, and the same model can be run in standardised or reduced coordinates; the part rescales a model without changing its trajectory, and then encodes it into fewer coordinates and measures what the truncation loses.

**Key equations**
- Dimensionless numbers: $\mathrm{Ro} = U / (f_0 L)$, with the advective, inertial, planetary and diffusive sets of scales
- A rescaled model: $\frac{\mathrm{d}\tilde{\vect{x}}}{\mathrm{d}\tilde{t}} = \tau \gvect{\sigma}^{-1} \odot f(\gvect{\mu} + \gvect{\sigma} \odot \tilde{\vect{x}}, \tau \tilde{t}; \gvect{\theta})$
- A per-leaf affine map: $\tilde{\vect{x}} = (\vect{x} - \gvect{\mu}) / \gvect{\sigma}$, from scales or from samples
- A model in other coordinates: $\frac{\mathrm{d}\vect{z}}{\mathrm{d}t} = \mat{J}_{\mathrm{enc}}(\vect{x}) f(\vect{x})$ with $\vect{x} = g_{\mathrm{dec}}(\vect{z})$, exact for an invertible pair and a truncation otherwise

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | One regime, two sets of units, and standardised states | — | new, from D `sesmax_ocean` (The same regime, by its numbers), on `Scales`, `ScaledModel`, `StateAffine` | `Scales.advective`, `rossby`, `dt_from_cfl`, `ScaledModel.from_scales`, `ScaledModel.standardised`, `StateAffine.from_samples` |
| 01 | A model in other coordinates | — | new, from D `sesmax_core` (A model in other coordinates) and D `sesmax_multiscale` (Face 3), on `TransformedModel` | an invertible map that changes nothing, a basis from a long run, `truncation_residual` |

**Note on 00.** The scale metadata that travels with a stored run (`scales_attrs`, `transform_attrs`, `apply_scale_metadata`) is shown with the run on disk in Part 11.00.

**Note on 01.** A `TransformedModel` in the coordinates of a basis is also how the estimation track runs a filter in a few modes (Part 14.04).

(tutorials-pde-sesmax-9)=
### Part 9 · Forcing and parameterizations: the terms ours to choose (sesmax-param, sesmax-core, sesmax-ocean)

The two middle terms of [](#eq-pde-one-tendency) are the ones whose form is ours: a forcing that does not read the state (a wind, a field known in time) and a parameterization that does (drag, relaxation, diffusion, a closure); the part adds each to a model as a term with a known value, so that a law can be swapped and the rest kept.

**Key equations**
- Wind stress as a momentum tendency of the top layer: $\partial_t \vect{u} = \gvect{\tau} / (\rho_0 \Delta z_{\mathrm{top}})$, and its curl as a vorticity tendency
- A forcing known at samples: $u(t)$ read between $(t_k, u_k)$ as a path
- Linear and quadratic drag: $\partial_t \vect{u} = -r \vect{u}$ and $\partial_t \vect{u} = -C_d \Vert \vect{u} \Vert \vect{u} / h$
- Rayleigh relaxation: $\partial_t q = -r (q - q_{\mathrm{ref}})$
- Diffusion of growing order: $\nabla \cdot (\kappa \nabla q)$, $-\kappa_4 \nabla^4 q$ and $(-1)^{n+1} \nu_n \nabla^{2n} q$
- Smagorinsky: $\nabla \cdot (2 \nu_S \mat{E})$ with $\nu_S = (C_S \Delta)^2 \Vert \mat{S} \Vert$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Known forcing: wind, fields in time and covariates | — | new, on `ForcingTerm`, `add_to`, `add_vector_to`, `ConstantForcing`, `InterpolatedForcing`, `NoForcing`, `Covariates`, `WindStress2D`, `WindCurl2D`, `SeasonalWindForcing` | a field lifted into a tendency, a forcing read between samples, known fields kept out of the gradient |
| 01 | Drag and relaxation: swap the law, keep the rest | — | new, from D `sesmax_param` (Swap the law, keep the rest), on `Parameterization`, `LinearDrag`, `QuadraticDrag`, `RayleighRelaxation`, `BottomDrag`, `VorticityDrag` | a term that reads the state, one term replaced in a `Sum` |
| 02 | Diffusion, hyperviscosity and Smagorinsky | — | new, on `HarmonicDiffusion`, `BiharmonicDiffusion`, `Hyperviscosity`, `Smagorinsky`, `LateralViscosity` | scale-selective damping, a closure that depends on the strain |

**Note on 00.** `wind_stress_tendency` converts a dynamic stress in N m⁻² (not the kinematic stress $\gvect{\tau} / \rho_0$) into the acceleration of the top layer (its docstring); 00 shows the difference.

**Note on the part.** The priors these leaves can carry (`with_prior`, `lognormal`) are Part 13.01, and the learned parameterizations (`NeuralTendency`, `LearnedViscosity`) are Part 18.

**Links out.**
- integrix Part 10.01 Forcing known at samples, [above](#tutorials-pde-integrix-10), for the path behind `InterpolatedForcing`.
- gridax Part 5, [above](#tutorials-pde-gridax-5), for the diffusion stencils these terms call.

(tutorials-pde-sesmax-10)=
### Part 10 · Long runs in chunks (sesmax-experiment)

A run of months is cut into chunks, and between chunks the host looks at the state: a monitor can record a number, stop the run for good or stop it so that it resumes, and the same loop runs an ensemble of members and carries the time means of any quantity.

**Key equations**
- A timeline: the chunk edges $\lbrace t_k \rbrace = \lbrace t_0 + j \tau_c \rbrace \cup \lbrace t_0 + j \tau_s \rbrace \cup \lbrace t_N \rbrace$, with $\tau_c$ the chunk length and $\tau_s$ the snapshot interval
- One chunk: $\vect{x}_k = \Psi_h^n(\vect{x}_{k-1})$ with $n = \lceil (t_k - t_{k-1}) / \Delta t - \epsilon \rceil$ steps of the stepper $\Psi_h$
- A steady state: $\vert E_k - E_{k-1} \vert / \vert E_k \vert < \mathrm{rtol}$ for `patience` chunks in a row
- A mean carried by the solve: $\partial_t a = g(\vect{x})$, and $\bar{g} = a(t_b) / (t_b - t_a)$ over a window
- A survival fraction: the share of $B$ members whose state is still healthy at each chunk edge

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | A run in chunks, watched by monitors | — | new, from D `sesmax_experiment_run` (Run in chunks and watch), on `run_chunks`, `Timeline`, `ChunkFrame`, `ChunkedRun`, `default_monitors` | `NonFiniteMonitor`, `ConservationDriftMonitor`, `EnergyGrowthMonitor`, `TendencyMonitor`, `SpectralTailMonitor`, `ThroughputMonitor`, `every_chunks`, `every_sim_seconds` |
| 01 | Stopping, resuming and checkpoints | — | new, from D `sesmax_experiment_run` (Stop, and take the rest), on `SteadyStateMonitor`, `WatchdogMonitor`, `SignalMonitor`, `RunStopped`, `SimulationCheckpointer` | a resumable stop whose rest equals the uninterrupted run, a monitor of one's own on `BaseMonitor` |
| 02 | Means and ensembles over a run | — | new, on `Accumulated`, `AccumulatedState`, `survival_fraction`, `Survival`, `is_finite` | time means in the solve, `run_chunks` with `members=` and a device mesh, a guard under `vmap` |

**Note on 02.** Under `vmap` a guard ends every member at once, so `survival_fraction` asks for `EQX_ON_ERROR=nan` (its docstring); the notebook shows the difference.

**Links out.**
- pipekit-ops Part 4 State carried across calls, on [the data page](#tutorials-data-pipekit-ops-4), for the schedules (`AnyOf`, `AllOf`) that combine when a stage is due.

(tutorials-pde-sesmax-11)=
### Part 11 · Runs from a file (sesmax-experiment, sesmax-ocean, sesmax-core)

A run that others should repeat is a YAML file: a scenario says what is simulated, a model block how, and a timestepping block for how long; the part runs one from the command line's functions, continues it, reads its snapshots back as one dataset, and shows how a package of models registers what it offers.

**Key equations**
- A run spec: scenario $\times$ model $\times$ timestepping $\times$ output, one file whose hash names the run
- The step against its limit: $\Delta t \le C \Delta x / c$ for a wave speed $c$, checked before the run
- A run continued: the snapshots of a run and of the runs it continues, opened as one time axis

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | A double gyre from a YAML file, and its snapshots on disk | — | exists (part) Q `sesmax-ocean`, from D `sesmax_experiment_run` (A run from a file, stopped and continued), on `RunSpec`, `load_yaml`, `simulate`, `spinup`, `restart`, `open_run` | `CheckpointStore`, `check_cfl`, `check_bounded_metric`, `snapshots_to_dataset`, `save_dataset`, `load_dataset` |
| 01 | Scenarios, components and basins | — | new, on `get_scenario`, `build_scenario`, `compatible_models`, `check_compatible`, `build_ocean_run`, `Component`, `find_model`, `components` | which models go with a scenario, an entry-point registry, `Basin`, `placeholder_bundle`, `bundle_covariates` |

**Note on 00.** The run writes its snapshots through `sesmax_core.io` (`save_dataset` in the runner), so the core's I/O functions (`state_to_dataset`, `dataset_to_state`, `append_to_dataset`) are taught here, where a run produces them. The configs in `packages/sesmax-ocean/configs/` (such as `doublegyre_bt_qg.yaml`) are the files the notebook runs, at a smaller size.

**Note on 01.** A real basin needs the `[data]` extra and a bundle on disk; the notebook uses `placeholder_bundle`, which has the layout of a real one.

(tutorials-pde-sesmax-12)=
### Part 12 · Is the code right? (sesmax-testing)

Before a model is used as a prior, its code has to keep its own equations: an invariant that the tendency conserves, a shift that commutes with it, a fixed point of its boundary fill, an order of convergence, a stored run it still reproduces, and an adjoint and a gradient that agree with their definitions.

**Key equations**
- Conservation of an invariant $\mathcal{C}$: $\rho = \vert \sum_i g_i f_i \vert / \sum_i \vert g_i f_i \vert$ with $\vect{g} = \nabla \mathcal{C}$
- Translation: $\max \vert f(\mat{S} \vect{x}) - \mat{S} f(\vect{x}) \vert / \max \vert f(\vect{x}) \vert$, with $\mat{S}$ a periodic roll
- Order of convergence: $p = \log_2 (e(\Delta) / e(\Delta / 2))$, against a fine run or an exact solution
- The dot-product test: $\vert \langle \mat{M} \vect{v}, \vect{w} \rangle - \langle \vect{v}, \mat{M}^\top \vect{w} \rangle \vert / \vert \langle \mat{M} \vect{v}, \vect{w} \rangle \vert$, with $\mat{M}$ the tangent-linear model over a window
- The Taylor test: the slope of $\log r(\varepsilon)$ over a sweep of $\varepsilon$, with $r$ the remainder of the first-order expansion

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Checks while writing a model | — | exists (part) Q `sesmax-testing`, from D `sesmax_testing` (Check one model while writing it), on `Case`, `checks_for`, `check_all`, `Report` | `conservation`, `translation`, `boundary`, `contract`, `convergence`, `reference`, `store_reference`, `run_id` |
| 01 | The adjoint and the gradient, before any estimate | — | new, from D `sesmax_testing` (Gradient, Adjoint), on `adjoint`, `gradient` | the dot-product test through a window, a Taylor slope of 2, a gradient that fails past the horizon of Part 4.02 |

**Note on 00.** The checks are the ones the design page says found defects in the move of the ocean models from somax (conservation and translation); the notebook runs them on a toy and on `NonlinearShallowWater2D` in a periodic box.

**Links out.**
- pipekit-array Part 3.01 The test kit of a library on pipekit-array, on [the data page](#tutorials-data-pipekit-array-3), for `assert_adjoint` and `assert_matches_oracle`, on which `adjoint` and `reference` are built (the design page of sesmax-testing).

(tutorials-pde-hybrids)=
## Hybrids: learning a closure (3 notebooks)

When a model's misfit has a pattern, the form of a term of $\vect{F}_h$ is wrong, and a better one can be learnt from trajectories through the stepper; this is the one hybrid of simulation and learning on this page, and the other hybrids of the stack (operators learnt from data, fields fitted to a PDE residual) are on [the fields page](#tutorials-nf-geonnax-7).

(tutorials-pde-sesmax-18)=
### Part 18 · Learning a closure from trajectories (sesmax-core, sesmax-param, sesmax-testing)

When estimation leaves a misfit with a pattern, the form of $p$ is wrong, and a better one can be learnt: a loss over a reference trajectory reaches every leaf of the model, the residual of a coarse model against a fine one is the tendency a closure must supply, and a network can supply it.

**Key equations**
- A rollout loss: $\mathcal{L}(\gvect{\theta}) = \frac{1}{T} \sum_{t \le T} \ell(\vect{x}_t(\gvect{\theta}), \vect{x}_t^{\mathrm{ref}})$, with $\ell$ the mean squared error over the fields
- The subgrid residual: $s(\vect{x}) = R f(\vect{x}) - f_c(R \vect{x})$, with $R$ the map from the fine state to the coarse one and $f_c$ the coarse tendency
- A learned tendency: $p(\vect{x}; \gvect{\theta}) = g(\vect{x}; \gvect{\theta})$, a network of the named fields
- A learned eddy viscosity: $\nabla \cdot (2 \nu \mat{E})$ with $\nu = \mathrm{softplus}(g(u, v; \gvect{\theta}))$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | The gradient of a trajectory with respect to the physics | — | new, from D `sesmax_core` (The gradient of a trajectory with respect to a parameter) and D `sesmax_ocean` (The gradient of a trajectory with respect to the physics), on `rollout_loss`, `state_mse`, `ModelStep`, `trainable_mask` | dℒ/dF = −0.0247 at F = 7 on Lorenz-96, a wrong viscosity in the double gyre, checkpointed rollouts |
| 01 | The residual of a coarse model, and a closure fitted to it | — | new, from D `sesmax_multiscale` (Face 1), on `residual`, `lorenz96_two_tier`, `NeuralTendency` | one-tier against two-tier Lorenz-96, a polynomial closure, then a network |
| 02 | A learned eddy viscosity against Smagorinsky | — | new, on `LearnedViscosity`, `Smagorinsky`, `OperatorTerm` | ν ≥ 0 by construction, a learned closure trained through a rollout |

**Note on 00.** The design page of sesmax-core measures dℒ/dF = −0.0247 at F = 7 on a window of 20 steps of 0.01 (its example section); the notebook reproduces it before the ocean case.

**Note on 01.** The design page of sesmax-multiscale says no closure there was learnt by a network; 01 fits the polynomial closure it measured and then puts a `NeuralTendency` in its place, which is new.

**Links out.**
- geonnax Part 0 Composed bases: a network as a basis, on [the fields page](#tutorials-nf-geonnax-0), for the network inside `NeuralTendency`.
- integrix Part 15 Neural differential equations, on [the fields page](#tutorials-nf-integrix-15), for a network as the whole vector field.
- pipekit-train Part 0 A fit as an operator, on [the experiments page](#tutorials-exp-pipekit-train-0), for training a closure in a `TrainingLoop`.

(tutorials-pde-elsewhere)=
## Owned elsewhere

- **ODE time stepping** (one step as a rule, order and stability, explicit Runge–Kutta, Adams–Bashforth, leapfrog, `DiffraxForwardModel`): integrix Parts 7 and 8, on [the integration page](#tutorials-integ-integrix-7).
- **diffrax, optimistix and lineax** own `diffeqsolve`, the step-size controllers, the Newton solve and GMRES of the implicit stages; they are not stack libraries and get no tutorials.
- **Derivatives of interpolants and functions, and transforms as maps with adjoints**: functax Parts 6 and 9, on [the discretisation page](#tutorials-disc-functax-6).
- **Spectra of a field** (isotropic, energy and enstrophy spectra, spectral fluxes): `diagnostix.spectra`, by the scope statement of spectraldiffx's README; diagnostix's series has no part on them yet.
- **Learned operators and physics penalties**: geonnax Parts 7 to 9 and vardax Part 17, on [the fields page](#tutorials-nf).
- **Estimation with these models** (states, forcings, parameters and model error over a window, and prior scales by bilevel): sesmax Parts 13 to 17 and 19, with vardax, filterax and argminax as the methods, on [the variational page](#tutorials-var).
- **Constrained leaves** (`Reparametrised`, used by sesmax Part 0.02): gauss_flows_maps.
- **Cycles, operators and training loops** (sesmax Parts 2.02, 10 and 18, gridax Part 9): pipekit-cycle on [the variational page](#tutorials-var-pipekit-cycle-0), pipekit-ops on [the data page](#tutorials-data), and pipekit-jax and pipekit-train on [the experiments page](#tutorials-exp), where an emulator of a sesmax model (step 3 of the six-step cycle) is trained as a `NeuralForward`.
- **Benchmarks that say whether a model is good** (against data and other methods, such as sea-surface height against DUACS): geobench, by the sesmax workspace design page; sesmax-testing only says whether the code is right.
- **vardax's own Lorenz-63 and Lorenz-96**: vardax, which cannot import sesmax-testing.

(tutorials-pde-missing)=
## Missing

Reported, not written.

- Algebraic multigrid: gaussx's `galerkin_levels` needs the caller's prolongations, so a hierarchy cannot be built from an operator alone (gaussx Part 11).
- Exponential integrators for a stiff linear part, which the pseudospectral models of spectraldiffx Part 5 would use; IMEX (integrix Part 9) is the only stiff route.
- A biharmonic diffusivity in `stable_step` (open as integrix#113), for the hyperdiffusion of the ocean models whose step sesmax Part 2.01 finds.
- Grids with a general curvilinear metric, unstructured meshes and finite elements: `CurvilinearGrid2D` has a uniform metric (its docstring), and the course's chapters 10, 11 and 15 list the mesh level as a gap, with finite elements out of scope until a solid-earth or ice model joins GeoModels.
- Probabilistic stencils, which the course's chapter 12 lists as proposed.
- The other components and the coupler: `sesmax-atmos`, `sesmax-land`, `sesmax-ice` and `sesmax-couple` have design pages but no package, so the series stops at the ocean.
- Observations that are statistics of a run, and a climate fitted to them (M4 and M5 of the sesmax multiscale design page); `Accumulated` carries the means, but no observation or problem takes them.
- The splits of the sesmax scaling design page beyond running members over devices: many windows as one problem (S7), a grid in patches with halos (S2 to S5), and the splits of the parameters and of the model.
- A coarse-graining pair on the C-grid for the residual of sesmax Part 18.01 (M3, proposed in gridax), so `residual` is shown on Lorenz-96 only.
- Benchmarks of the steppers for each configuration (NW-5 of the sesmax numerics wishlist, sesmax#107).
