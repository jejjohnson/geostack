---
title: "PDEs and simulation: the tutorial map"
subtitle: "GeoStack · library tutorials · 22 December 2026"
short_title: "PDEs and simulation"
description: "One PDE discretised in space into a tendency and stepped in time: gridax's own list of 39 notebooks on boxes, triangles and waves, sesmax's of 47 on models, each with its level, its role and what you call in it, and 9 spectraldiffx notebooks."
label: "tutorials-pde"
date: "2026-12-22"
keywords: ["tutorials", "PDEs", "method of lines", "Arakawa C-grid", "finite differences", "finite volumes", "advection", "spectral methods", "elliptic solvers", "time stepping", "ocean models", "quasi-geostrophy", "gridax", "spectraldiffx", "gaussx", "integrix", "sesmax"]
---

+++ {"part": "abstract"}

A PDE $\partial_t u = \mathcal{F}(u)$ is simulated by discretising its right-hand side in space into a tendency of finitely many unknowns and stepping that tendency in time, which is the method of lines.
This page follows that route and lists the notebooks of the libraries that own it.
gridax's 39 put one sea in a computer three ways (boxes, triangles and waves), and sesmax's 47 build models of the ocean and the atmosphere on them.
spectraldiffx has no contents page of its own yet, so its 9 notebooks keep the parts and numbers this page gave them.

+++

Each library's list was copied from its own contents page on 22 December 2026, so its chapters, numbers and tags are the ones you find there.
[Levels, roles and what you call](#library-tutorials-tags) says what the tags mean, and most of the text around the lists is from 8 December.
The list this page had before, with the key equations and the sources, is [in the history](https://github.com/jejjohnson/geostack/blob/e27578d/docs/tutorials/library/tutorials_pdes.md).

Ownership notes.

- gridax owns the grid a model steps on: the Arakawa C-grids (Cartesian, spherical and stretched, one to three dimensions, with one ghost ring), the masks derived from one T-point mask, the stencil coefficients and the raw stencils, one canonical function per operation (`difference`, `divergence`, `advect`, `diffuse`, `coriolis`, `kinetic_energy` and the rest) and `GridOps`, which binds them to a grid and a mask, the boundary conditions, the diagnostics and reductions, the C-grid elliptic operators of `gridax.solvers` and the pipekit operators of `gridax.pipekit`.
- spectraldiffx owns the spectral grids, derivatives, filters and solvers in Fourier, Chebyshev and spherical-harmonic bases, the DST, DCT and FFT transforms with the eigenvalues of the discrete Laplacian, the rectangular Poisson and Helmholtz solvers, and the capacitance solver; `gridax.solvers` re-exports the rectangular solvers, the transforms and the capacitance solver. It ships no stepper either: its notebooks call diffrax or write their own Runge–Kutta loop.
- Spectra of a field for analysis (isotropic, energy and enstrophy spectra, spectral fluxes) are not spectraldiffx's but `diagnostix.spectra`'s, by the scope statement of spectraldiffx's README.
- gaussx-linalg owns the solver algebra under both tracks ([gaussx chapter 8](#tutorials-linalg-gaussx-8)): the front door for a raw stencil, fast diagonalisation, multigrid, the capacitance correction and known values.
- integrix owns time stepping, and all of its list is on [the integration page](#tutorials-integ): chapters [8](#tutorials-integ-integrix-8) to [10](#tutorials-integ-integrix-10) step ODEs, and chapters [11](#tutorials-integ-integrix-11) and [12](#tutorials-integ-integrix-12) (stiff and fast terms, advection along the flow) step PDEs.
- sesmax owns the models and their contract and no method: the C-grid stencils, masks and ghost fills it calls are gridax's, the elliptic solvers behind `sesmax_core.gfd` are gaussx-linalg's and spectraldiffx's (through `gridax.solvers`), and `stable_step`, `imex_solver` and `imex_stepsize_controller` are integrix's, re-exported by `sesmax_core.solvers` (its module docstring). The constrained leaves (`Reparametrised`) are gauss_flows_maps', and `ModelStep` is a pipekit-jax `JaxOperator`.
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
| Where the unknowns live | the points of u: staggering, ghost ring, mask | Arakawa C-grid, `Mask2D`, `CField` | [gridax chapter 2](#tutorials-pde-gridax-2) |
| Stencils | F_h as weighted sums of neighbours | Taylor weights, the Laplacian, the Arakawa Jacobian | [gridax chapter 3](#tutorials-pde-gridax-3) |
| Fluxes | F_h as a difference of face fluxes | upwind, TVD, WENO, advection at a coast | [gridax chapter 7](#tutorials-pde-gridax-7) |
| Boundaries | the ghost ring filled by a rule | Dirichlet, periodic, slip walls, sponges | [gridax chapter 2](#tutorials-pde-gridax-2) |
| The terms of a model | diffusion, rotation and momentum in F_h | `diffuse`, `coriolis`, `advect_momentum` | [gridax chapter 7](#tutorials-pde-gridax-7) |
| Diagnostics | integrals and invariants of u | energy, enstrophy, PV, `area_sum` | [gridax chapter 3](#tutorials-pde-gridax-3) |
| Global modes | F_h as multipliers on coefficients | Fourier, dealiasing, Chebyshev, spherical harmonics | spectraldiffx Parts 0–3 |
| Elliptic solves | an unknown with no time derivative | DST, DCT and FFT solves, capacitance, multigrid | spectraldiffx Part 4, [gaussx chapter 8](#tutorials-linalg-gaussx-8), [gridax chapter 9](#tutorials-pde-gridax-9) |
| Stepping | Φ for stiff, fast and advective terms | IMEX, split-explicit, semi-Lagrangian | integrix chapters [11](#tutorials-integ-integrix-11) and [12](#tutorials-integ-integrix-12) |
| A model by hand | a whole F_h written and stepped | shallow water, 1.5-layer QG, KdV, Navier–Stokes | sesmax chapters [5](#tutorials-pde-sesmax-5) and [6](#tutorials-pde-sesmax-6) and [pipekit chapter 6](#tutorials-exp-pipekit-6), spectraldiffx Part 5 |
| A model as terms | F_h as a sum of terms, run long and checked | `Model`, `Sum`, `BarotropicQG`, `run_chunks`, `checks_for` | sesmax chapters [1](#tutorials-pde-sesmax-1) and [3](#tutorials-pde-sesmax-3) to [13](#tutorials-pde-sesmax-13) and [vardax chapter 1](#tutorials-var-vardax-1) |
| Learning a closure | one term of F_h learnt from trajectories | `rollout_loss`, `NeuralTendency`, `LearnedViscosity` | [sesmax chapter 14](#tutorials-pde-sesmax-14) |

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

The stencil track (gridax chapters [2](#tutorials-pde-gridax-2), [3](#tutorials-pde-gridax-3) and [7](#tutorials-pde-gridax-7)) builds the tendency from neighbours: where each variable sits, the weights of a difference, the fluxes through faces, the rules for the ghost ring and the terms of a rotating model, then the integrals that say what a run did.
The mode track (spectraldiffx Parts 0 to 3) builds it from global modes: a derivative is a multiplier, aliasing is removed before a product, and walls and the sphere change the modes.
The tracks meet in the elliptic solves, where a rectangle is diagonalised by a transform (spectraldiffx Part 4), the solver algebra is gaussx's ([chapter 8](#tutorials-linalg-gaussx-8)) and a masked C-grid hands its operator to that algebra ([gridax chapter 9](#tutorials-pde-gridax-9)).
Stepping comes next (integrix chapters [11](#tutorials-integ-integrix-11) and [12](#tutorials-integ-integrix-12)), then simulation: models written by hand from each track (sesmax chapters [5](#tutorials-pde-sesmax-5) and [6](#tutorials-pde-sesmax-6) and [pipekit chapter 6](#tutorials-exp-pipekit-6), spectraldiffx Part 5) and models as sums of terms (sesmax chapters [1](#tutorials-pde-sesmax-1) and [3](#tutorials-pde-sesmax-3) to [13](#tutorials-pde-sesmax-13) and [vardax chapter 1](#tutorials-var-vardax-1)).
The hybrid ([sesmax chapter 14](#tutorials-pde-sesmax-14)) learns a term of $\vect{F}_h$ from trajectories.

**Why the method of lines.** Writing the tendency first separates two questions that each have their own errors: the spatial error of $\vect{F}_h$, set by the stencil or the number of modes, and the temporal error and stability of $\Phi_{\Delta t}$, set by the stepper and the step. The same tendency can then be stepped by any scheme, checked on its own (conservation, order, adjoint), and differentiated through by the same autodiff.

**The course and its running example.** The [numerical-methods course](xref:geoknowledge#course-numerical-methods) has the same arc: chapters 10 and 11 (points and fields on a geometry) are [gridax chapter 2](#tutorials-pde-gridax-2), chapters 12 and 13 (finite differences and finite volumes) are gridax chapters [3](#tutorials-pde-gridax-3) and [7](#tutorials-pde-gridax-7), chapter 14 (spectral methods) is spectraldiffx Parts 0 to 3, chapters 20 and 21 (steppers, splitting and semi-Lagrangian) are integrix chapters [8](#tutorials-integ-integrix-8) to [12](#tutorials-integ-integrix-12), chapter 23 (elliptic and implicit solves) is the elliptic section, and chapter 24 (verification) is [sesmax chapter 10](#tutorials-pde-sesmax-10). Its running example, a quasi-geostrophic model of the Gulf Stream, appears here in two places: built from stencils and as a model class in a double gyre (sesmax chapters [5](#tutorials-pde-sesmax-5) and [6](#tutorials-pde-sesmax-6)) and with layers (sesmax chapters [7](#tutorials-pde-sesmax-7) and [8](#tutorials-pde-sesmax-8)), which is the capstone; [sesmax chapter 10](#tutorials-pde-sesmax-10) checks it, and [vardax chapter 24](#tutorials-var-vardax-24) runs it backwards on [the variational page](#tutorials-var-vardax-24).

(tutorials-pde-gridax)=
## gridax: Boxes, triangles and waves (39 notebooks)

These are gridax's own chapters and notebooks, with gridax's numbers, so 1.1 is the same notebook here and there.
[gridax's page](https://jejjohnson.github.io/gridax/tutorials/) is the source: it also gives each chapter's objectives and equations, and lists what has to be built first.
★ marks its core path, and ⚒ a notebook that needs code we don't have yet.

:::{dropdown} The contents as a tree
```text
L1    sentence                Boxes, triangles and waves (39)        ★ = core path, ⚒ = needs new code
                              ├── I · One equation, three ways to write it down (3): what does a computer keep of a smooth sea?
L1    sentence                │   └── 1  The same sea three times
L2  ○ noun         primitive  │       ├── ★ 1.1  A sea becomes a list of numbers: box averages, corner values, wave heights  [island sea · all three]
L2  ○ adverb                  │       ├── ★ 1.2  One warm patch, carried three ways  [warm eddy · all three]
L2  ○ verb                    │       └── ★ 1.3  How wrong is it, and how fast does it get better? Error, order, and a made-up answer to check against  [warm eddy · all three]
                              ├── II · Boxes (6): where does each number live?
L2    noun                    │   ├── 2  Boxes and walls
L3  ○ noun         structure  │   │   ├── ★ 2.1  What comes in, minus what goes out: the budget of one box  [river plume · boxes]
L3  ◐ adjective    structure  │   │   ├── ★ 2.2  Why the current sits on the walls: staggering, and the pattern a plain grid can't see  [lake · boxes]
L3  ◐ noun         structure  │   │   ├── ★ 2.3  Land, sea and the line between: one mask and a ring of ghost boxes  [island sea · boxes]
L3  ○ adjective    structure  │   │   └──   2.4  Round planets, uneven boxes: spheres, stretched levels, layers  [globe · stretched boxes]
L2    verb                    │   └── 3  Reading the neighbours
L3  ◐ verb         primitive  │       ├── ★ 3.1  A slope from a few boxes: weights, order, and waves that run slow on a grid  [ocean swell · boxes]
L3  ○ verb         primitive  │       └── ★ 3.2  Spin and squeeze: vorticity, divergence, and sums that cancel to the last digit  [ocean eddies · boxes]
                              ├── III · Triangles (7): what if the boxes followed the coast?
L2    noun                    │   ├── 4  From a coast to a mesh
L3  ◐ noun         strategy   │   │   ├── ★ 4.1  A coast is not a staircase: points that crowd at the shore, and the triangles between them  [island sea · triangles]
L3  ◐ verb         primitive  │   │   ├── ★ 4.2  Cut out the land: puddles, pinched corners, and a name for every open edge  [river plume · triangles]
L3  ○ adjective    primitive  │   │   └── ★ 4.3  Is this mesh any good? Thin triangles, small ones, and the step they force  [island sea · triangles]
L2    noun                    │   └── 5  What touches what
L3  ○ noun         structure  │       ├── ★ 5.1  Who shares this edge, and which way does it point? The budget of one triangle  [river plume · triangles]
L3  ○ noun         strategy   │       ├── ★ 5.2  Corner or middle? Two homes for a field, and the cell each one owns  [island sea · triangles]
L3  ○ adverb       strategy   │       ├──   5.3  A slope with no rows or columns: two recipes, and where each goes wrong  [temperature front · triangles]
L3  ○ noun         setup      │       └──   5.4  No poles, no seams: a globe made of triangles  [globe · triangles]
                              ├── IV · Waves (3): what if every number covers the whole domain?
L2    noun                    │   └── 6  Spectral methods
L3  ◐ verb         structure  │       ├── ★ 6.1  A slope is a multiplication: Fourier, and the false waves a product makes  [solitons inside the sea · waves]
L3  ○ noun         structure  │       ├──   6.2  Crowd the points at the wall: Chebyshev  [wind on the sea surface · waves]
L3  ○ noun                    │       └──   6.3  All the way round, poles included: spherical harmonics  ⚒  [planetary waves · waves]
                              ├── V · Move it, mix it (6): what carries a thing from cell to cell?
L2    verb                    │   ├── 7  Through the walls of a box
L3  ◐ adverb       strategy   │   │   ├── ★ 7.1  Smear or wiggle: the choice every transport scheme makes  [ash cloud · boxes]
L3  ◐ adverb       strategy   │   │   ├── ★ 7.2  Sharp edges that stay sharp: limiters and WENO, in two dimensions  [ash cloud · boxes]
L3  ◐ adjective    primitive  │   │   ├──   7.3  Up against the coast, and up through the water: narrower stencils, vertical fluxes  [river plume · boxes]
L3  ◐ verb         primitive  │   │   └── ★ 7.4  Smooth only what the grid can't hold: diffusion, fourth-order diffusion, stress  [temperature front · boxes]
L2    verb                    │   └── 8  Through the edges of a triangle
L3  ◐ adverb       strategy   │       ├── ★ 8.1  Upwind when there is no row: MUSCL, and limiters that look all the way round  [island sea · triangles]
L3  ○ verb         primitive  │       └──   8.2  Mixing across crooked edges: when two neighbours are enough, and when they lie  [temperature front · triangles]
                              ├── VI · The answer everyone must agree on (7): what if one cell depends on all of them?
L2    verb                    │   ├── 9  Elliptic solves on boxes
L3  ◐ verb         strategy   │   │   ├── ★ 9.1  One eddy is felt everywhere: from spin to flow, and how far the pull reaches  [ocean eddies · boxes]
L3  ◐ adverb       strategy   │   │   ├── ★ 9.2  Turn a solve into a division: sines, cosines, and the wall each one fits  [double gyre · boxes]
L3  ◐ adverb       setup      │   │   ├── ★ 9.3  A coastline breaks the trick, and a small matrix mends it: capacitance  [island sea · boxes]
L3  ◐ adverb       setup      │   │   ├──   9.4  Or guess and improve: conjugate gradients and multigrid, with the easy solve as a helper  [island sea · boxes]
L3  ◐ adjective    strategy   │   │   └──   9.5  Water you can't squeeze: the pressure that keeps it so, and flow through a strait  [strait · boxes]
L2    verb                    │   └── 10 Elliptic solves on triangles
L3  ◐ noun         primitive  │       ├── ★ 10.1 The coast comes for free: the cotangent Laplacian, and the finite elements hiding in it  [island sea · triangles]
L3  ◐ adverb       strategy   │       └──   10.2 Factor once or guess every time: two solvers, and a gradient for the price of one more solve  [island sea · triangles]
                              └── VII · Which one? (7): how do you choose, and how do you defend it?
L2    verb                        ├── 11 Side by side
L3  ○ verb         primitive      │   ├── ★ 11.1 An eddy meets an island, three times: staircase, triangles, mended waves, and error against cost  [island sea · all three]
L3  ○ verb                        │   ├──   11.2 Fine here, coarse there: what the smallest cell costs everybody else  [strait · stretched boxes, triangles]
L3  ○ verb         primitive      │   ├── ★ 11.3 A field or a cloud of particles? The same release, carried both ways  [ash cloud · boxes, particles]
L3  ○ verb         primitive      │   ├──   11.4 Does the gradient survive? Limiters, solves and masks under a backward run  [ash cloud · boxes, triangles]
L3  ○ verb                        │   └──   11.5 From boxes to triangles and back, without losing a gram  ⚒  [river plume · boxes, triangles]
L1    sentence                    └── 12 On a real coast
L1  ○ sentence     primitive          ├──   12.1 Your own coast: from a shoreline to a choice you would defend  [Mediterranean 📍 · boxes, triangles]
L1  ○ sentence                        └──   12.2 A tsunami on triangles: one mesh from the open ocean to the harbour  ⚒  [tsunami · triangles]
```
:::

### Part I · One equation, three ways to write it down

*What does a computer keep of a smooth sea?*

(tutorials-pde-gridax-1)=
#### 1 · The same sea three times

**Level 1 · sentence.** One equation, solved three ways on the same sea. [The chapter in gridax](https://jejjohnson.github.io/gridax/tutorials/#btw-ch1).

| # | Tutorial | Role | You call | Scenario | Method | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1.1 ★ | A sea becomes a list of numbers: box averages, corner values, wave heights | noun | `area_mean` (primitive) | island sea | all three | averages, values, coefficients, what each one loses | new |
| 1.2 ★ | One warm patch, carried three ways | adverb | — | warm eddy | all three | one equation, three short codes, the same picture | new |
| 1.3 ★ | How wrong is it, and how fast does it get better? Error, order, and a made-up answer to check against | verb | — | warm eddy | all three | norms, order, manufactured solutions | new |

### Part II · Boxes

*Where does each number live?*

(tutorials-pde-gridax-2)=
#### 2 · Boxes and walls

**Level 2 · noun.** The boxes, and the walls between them. [The chapter in gridax](https://jejjohnson.github.io/gridax/tutorials/#btw-ch2).

| # | Tutorial | Role | You call | Scenario | Method | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2.1 ★ | What comes in, minus what goes out: the budget of one box | noun | `CartesianCGrid2D` (structure) | river plume | boxes | cell means, fluxes through walls, a total that closes | new |
| 2.2 ★ | Why the current sits on the walls: staggering, and the pattern a plain grid can't see | adjective | `CartesianCGrid2D` (structure) | lake | boxes | collocated and staggered grids, the checkerboard, the four kinds of points | rework, [sesmax, the C-grid and boundaries](https://jejjohnson.github.io/sesmax/cgrid-and-boundaries/) |
| 2.3 ★ | Land, sea and the line between: one mask and a ring of ghost boxes | noun | `Mask2D` (structure) | island sea | boxes | one mask for centres, walls and corners, ghost boxes, dry boxes | rework, gridax, masks |
| 2.4 | Round planets, uneven boxes: spheres, stretched levels, layers | adjective | `SphericalCGrid2D` (structure) | globe | stretched boxes | widths and areas, longitude and latitude, stretched levels, moving layers | new |

(tutorials-pde-gridax-3)=
#### 3 · Reading the neighbours

**Level 2 · verb.** Take a slope from the neighbours. [The chapter in gridax](https://jejjohnson.github.io/gridax/tutorials/#btw-ch3).

| # | Tutorial | Role | You call | Scenario | Method | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 3.1 ★ | A slope from a few boxes: weights, order, and waves that run slow on a grid | verb | `difference` (primitive) | ocean swell | boxes | weights from a Taylor series, order, waves that run late | rework, [spectraldiffx, grid against waves](https://jejjohnson.github.io/spectraldiffx/ps-vs-fd2-eigenvalues/) |
| 3.2 ★ | Spin and squeeze: vorticity, divergence, and sums that cancel to the last digit | verb | `curl` (primitive) | ocean eddies | boxes | curl, divergence, identities that hold to rounding | new |

### Part III · Triangles

*What if the boxes followed the coast?*

(tutorials-pde-gridax-4)=
#### 4 · From a coast to a mesh

**Level 2 · noun.** The mesh, cut to fit the coast. [The chapter in gridax](https://jejjohnson.github.io/gridax/tutorials/#btw-ch4).

| # | Tutorial | Role | You call | Scenario | Method | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 4.1 ★ | A coast is not a staircase: points that crowd at the shore, and the triangles between them | noun | `meshax.build.Graded` (strategy) | island sea | triangles | a spacing that follows the coast, nested points, Delaunay triangles | rework, [meshax, quickstart](https://jejjohnson.github.io/meshax/quickstart/) |
| 4.2 ★ | Cut out the land: puddles, pinched corners, and a name for every open edge | verb | `meshax.clean` (primitive) | river plume | triangles | keeping the sea, cleaning, coastlines, tags for open edges | rework, [meshax, quickstart](https://jejjohnson.github.io/meshax/quickstart/) |
| 4.3 ★ | Is this mesh any good? Thin triangles, small ones, and the step they force | adjective | `meshax.quality` (primitive) | island sea | triangles | angles, smoothing, the Courant number of the worst triangle | new |

(tutorials-pde-gridax-5)=
#### 5 · What touches what

**Level 2 · noun.** The tables that say which triangle touches which. [The chapter in gridax](https://jejjohnson.github.io/gridax/tutorials/#btw-ch5).

| # | Tutorial | Role | You call | Scenario | Method | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 5.1 ★ | Who shares this edge, and which way does it point? The budget of one triangle | noun | `meshax.TriMesh` (structure) | river plume | triangles | tables of neighbours, signs, a total that closes, open edges | new |
| 5.2 ★ | Corner or middle? Two homes for a field, and the cell each one owns | noun | `meshax.MedianDual` (strategy) | island sea | triangles | the dual cell, a flux that matches its home, what each home is good for | new |
| 5.3 | A slope with no rows or columns: two recipes, and where each goes wrong | adverb | `meshax.LeastSquares` (strategy) | temperature front | triangles | a slope from the edges, a slope from a fit, the worst triangle against the average | new |
| 5.4 | No poles, no seams: a globe made of triangles | noun | `meshax.icosphere` (setup) | globe | triangles | the icosphere, areas on a sphere, no small cells at the poles | new |

### Part IV · Waves

*What if every number covers the whole domain?*

(tutorials-pde-gridax-6)=
#### 6 · Spectral methods

**Level 2 · noun.** The waves, where a slope is a multiplication. [The chapter in gridax](https://jejjohnson.github.io/gridax/tutorials/#btw-ch6).

| # | Tutorial | Role | You call | Scenario | Method | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 6.1 ★ | A slope is a multiplication: Fourier, and the false waves a product makes | verb | `spectraldiffx.SpectralDerivative2D` (structure) | solitons inside the sea | waves | derivatives by multiplying, false waves, the two-thirds rule | rework, [spectraldiffx, solitons](https://jejjohnson.github.io/spectraldiffx/kdv/), [spectraldiffx, products](https://jejjohnson.github.io/spectraldiffx/pseudospectral-part2/) |
| 6.2 | Crowd the points at the wall: Chebyshev | noun | `spectraldiffx.ChebyshevGrid1D` (structure) | wind on the sea surface | waves | points at the wall, boundary layers, solves with walls | new |
| 6.3 | All the way round, poles included: spherical harmonics | noun | — | planetary waves | waves | harmonics, planetary waves, no trouble at the pole | new ⚒ |

### Part V · Move it, mix it

*What carries a thing from cell to cell?*

(tutorials-pde-gridax-7)=
#### 7 · Through the walls of a box

**Level 2 · verb.** Move and mix a field through the walls of a box. [The chapter in gridax](https://jejjohnson.github.io/gridax/tutorials/#btw-ch7).

| # | Tutorial | Role | You call | Scenario | Method | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 7.1 ★ | Smear or wiggle: the choice every transport scheme makes | adverb | `Upwind` (strategy) | ash cloud | boxes | upwind, centred, false mixing, over- and undershoots | rework, gridax, 1-D schemes, [sesmax, step 2](https://jejjohnson.github.io/sesmax/step02-nonlinear-convection-1d/), [sesmax, step 5](https://jejjohnson.github.io/sesmax/step05-linear-convection-2d/) |
| 7.2 ★ | Sharp edges that stay sharp: limiters and WENO, in two dimensions | adverb | `WENO` (strategy) | ash cloud | boxes | limiters, WENO, one turn of a cloud | rework, gridax, rotation, [sesmax, step 6](https://jejjohnson.github.io/sesmax/step06-nonlinear-convection-2d/) |
| 7.3 | Up against the coast, and up through the water: narrower stencils, vertical fluxes | adjective | `advect_vertical` (primitive) | river plume | boxes | stencils beside land, vertical carrying, mixing up and down | rework, gridax, with a coast |
| 7.4 ★ | Smooth only what the grid can't hold: diffusion, fourth-order diffusion, stress | verb | `diffuse` (primitive) | temperature front | boxes | second and fourth order, noise at the size of a box, stress | rework, [sesmax, step 7](https://jejjohnson.github.io/sesmax/step07-diffusion-2d/) |

(tutorials-pde-gridax-8)=
#### 8 · Through the edges of a triangle

**Level 2 · verb.** Move and mix a field through the edges of a triangle. [The chapter in gridax](https://jejjohnson.github.io/gridax/tutorials/#btw-ch8).

| # | Tutorial | Role | You call | Scenario | Method | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 8.1 ★ | Upwind when there is no row: MUSCL, and limiters that look all the way round | adverb | `meshax.Muscl` (strategy) | island sea | triangles | upwind, a limited slope, bounds, the longest step | rework, [meshax, quickstart](https://jejjohnson.github.io/meshax/quickstart/) |
| 8.2 | Mixing across crooked edges: when two neighbours are enough, and when they lie | verb | `meshax.diffuse` (primitive) | temperature front | triangles | right angles, Voronoi cells, the sign of a cotangent | new |

### Part VI · The answer everyone must agree on

*What if one cell depends on all of them?*

(tutorials-pde-gridax-9)=
#### 9 · Elliptic solves on boxes

**Level 2 · verb.** Solve for the field that every box must agree on. [The chapter in gridax](https://jejjohnson.github.io/gridax/tutorials/#btw-ch9).

| # | Tutorial | Role | You call | Scenario | Method | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 9.1 ★ | One eddy is felt everywhere: from spin to flow, and how far the pull reaches | verb | `DirichletHelmholtzSolver2D` (strategy) | ocean eddies | boxes | vorticity to streamfunction, screening, the reach of one eddy | rework, [sesmax, streamfunction](https://jejjohnson.github.io/sesmax/streamfunction-inversion/), [sesmax, screening](https://jejjohnson.github.io/sesmax/helmholtz-screening/), [sesmax, step 9](https://jejjohnson.github.io/sesmax/step09-laplace-2d/), [sesmax, step 11](https://jejjohnson.github.io/sesmax/step11-helmholtz-2d/) |
| 9.2 ★ | Turn a solve into a division: sines, cosines, and the wall each one fits | adverb | `DirichletHelmholtzSolver2D` (strategy) | double gyre | boxes | eigenfunctions of a box, sine and cosine transforms, which wall needs which | rework, [sesmax, step 10](https://jejjohnson.github.io/sesmax/step10-poisson-2d/), [spectraldiffx, elliptic solvers](https://jejjohnson.github.io/spectraldiffx/demo-elliptic-solvers/), [spectraldiffx, walls and waves](https://jejjohnson.github.io/spectraldiffx/eigenfunction-gallery/), [spectraldiffx, mixed walls](https://jejjohnson.github.io/spectraldiffx/mixed-bc-solvers/) |
| 9.3 ★ | A coastline breaks the trick, and a small matrix mends it: capacitance | adverb | `build_capacitance_solver` (setup) | island sea | boxes | a correction on the coast, a small matrix made once | rework, [spectraldiffx, capacitance](https://jejjohnson.github.io/spectraldiffx/demo-capacitance/) |
| 9.4 | Or guess and improve: conjugate gradients and multigrid, with the easy solve as a helper | adverb | `make_spectral_preconditioner` (setup) | island sea | boxes | conjugate gradients, multigrid, a good helper | rework, [sesmax, inversion methods](https://jejjohnson.github.io/sesmax/inversion-methods/), [spectraldiffx, comparison](https://jejjohnson.github.io/spectraldiffx/solver-comparison/) |
| 9.5 | Water you can't squeeze: the pressure that keeps it so, and flow through a strait | adjective | `MixedBCHelmholtzSolver2D` (strategy) | strait | boxes | projection, a pressure with the right walls, water through a gap | rework, [sesmax, pressure Poisson](https://jejjohnson.github.io/sesmax/pressure-poisson/), [sesmax, uneven walls](https://jejjohnson.github.io/sesmax/inhomogeneous-bcs-tutorial/), [sesmax, step 12](https://jejjohnson.github.io/sesmax/step12-cavity-flow/), [sesmax, step 13](https://jejjohnson.github.io/sesmax/step13-channel-flow/) |

(tutorials-pde-gridax-10)=
#### 10 · Elliptic solves on triangles

**Level 2 · verb.** Solve for the field that every triangle must agree on. [The chapter in gridax](https://jejjohnson.github.io/gridax/tutorials/#btw-ch10).

| # | Tutorial | Role | You call | Scenario | Method | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 10.1 ★ | The coast comes for free: the cotangent Laplacian, and the finite elements hiding in it | noun | `meshax.solvers.solve_helmholtz` (primitive) | island sea | triangles | weights from angles, given values on a coast, the value on an island | rework, [meshax, quasi-geostrophy](https://jejjohnson.github.io/meshax/quasi-geostrophic/) |
| 10.2 | Factor once or guess every time: two solvers, and a gradient for the price of one more solve | adverb | `meshax.HostLU` (strategy) | island sea | triangles | a stored factor, conjugate gradients, the adjoint of a solve | rework, [meshax, quasi-geostrophy](https://jejjohnson.github.io/meshax/quasi-geostrophic/) |

### Part VII · Which one?

*How do you choose, and how do you defend it?*

(tutorials-pde-gridax-11)=
#### 11 · Side by side

**Level 2 · verb.** Compare the methods, at equal cost. [The chapter in gridax](https://jejjohnson.github.io/gridax/tutorials/#btw-ch11).

| # | Tutorial | Role | You call | Scenario | Domain | Method | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 11.1 ★ | An eddy meets an island, three times: staircase, triangles, mended waves, and error against cost | verb | `advect` (primitive) | island sea | basin with an island | boxes, triangles, waves | one reference, three methods, error against cost | new |
| 11.2 | Fine here, coarse there: what the smallest cell costs everybody else | verb | — | strait | open box | stretched boxes, triangles | detail in one place, the step it forces on all | new |
| 11.3 ★ | A field or a cloud of particles? The same release, carried both ways | verb | `advect` (primitive) | ash cloud | periodic box | boxes, particles | false mixing against sampling noise, sharp edges, far tails | new |
| 11.4 | Does the gradient survive? Limiters, solves and masks under a backward run | verb | `advect` (primitive) | ash cloud | periodic box | boxes, triangles | kinks in a limiter, smooth limiters, a gradient test | new |
| 11.5 | From boxes to triangles and back, without losing a gram | verb | — | river plume | open box | boxes, triangles | shared areas, a total that is kept, wet parts of a box | new ⚒ |

(tutorials-pde-gridax-12)=
#### 12 · On a real coast

**Level 1 · sentence.** A real coast, from its shoreline to a choice you would defend. [The chapter in gridax](https://jejjohnson.github.io/gridax/tutorials/#btw-ch12).

| # | Tutorial | Role | You call | Scenario | Method | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 12.1 | Your own coast: from a shoreline to a choice you would defend | sentence | `distance_to_coast` (primitive) | Mediterranean 📍 | boxes, triangles | straits, connected basins, a one-page defence | new |
| 12.2 | A tsunami on triangles: one mesh from the open ocean to the harbour | sentence | — | tsunami | triangles | triangles that follow the wave, a lake at rest, an arrival height | new ⚒ |

(tutorials-pde-sesmax)=
## sesmax: A planet in boxes (47 notebooks)

These are sesmax's own chapters and notebooks, with sesmax's numbers, so 1.1 is the same notebook here and there.
[sesmax's page](https://jejjohnson.github.io/sesmax/tutorials/) is the source: it also gives each chapter's objectives and equations, and lists what has to be built first.
★ marks its core path, and ⚒ a notebook that needs code we don't have yet.

:::{dropdown} The contents as a tree
```text
L1    sentence                A planet in boxes (47)        ★ = core path, ⚒ = needs new code
                              ├── I · The anatomy of a PDE (8): what is every simulation made of?
L1    sentence                │   ├── 1  The slope
L2  ○ sentence                │   │   ├── ★ 1.1  The whole animal: a state, a slope, a start, an edge, a step  [warm eddy · periodic box]
L2  ◐ noun         structure  │   │   ├── ★ 1.2  Cut it by physics: run each term alone, and see how far each one reaches  [warm eddy · periodic box]
L2  ○ noun         structure  │   │   ├── ★ 1.3  Cut it by what we know: resolved, approximated, given, missing  [double gyre · closed basin]
L2  ○ adjective               │   │   └── ★ 1.4  Which term wins? A few numbers that say what a run is  [double gyre · closed basin]
L2    noun                    │   ├── 2  The start and the edge
L3  ○ noun         setup      │   │   ├── ★ 2.1  Where does it begin? Balanced, random and spun-up starts, and how long a model remembers  [ocean jet · channel]
L3  ◐ noun         structure  │   │   └── ★ 2.2  What happens at the edge? How many conditions each term wants, and letting waves leave  [ocean swell · open box]
L2    adverb                  │   └── 3  The step
L3  ◐ adverb       primitive  │       ├── ★ 3.1  From a slope to a step: what a scheme does, and which term sets its limit  [warm eddy · periodic box]
L3  ○ adverb       setup      │       └── ★ 3.2  Cut it by speed: fast terms, slow terms, and a scheme for each  [lake waves · closed basin]
                              ├── II · Where the numbers live (3): how much must you know about the grid?
L2    noun                    │   └── 4  Just enough grid
L3  ○ noun                    │       ├── ★ 4.1  Boxes, triangles or waves? What each is good at, and what this series uses  [island sea · basin with an island]
L3  ◐ noun         structure  │       ├── ★ 4.2  The sea in boxes: walls, corners, a coast, and fluxes that cancel  [island sea · basin with an island]
L3  ◐ verb         primitive  │       └── ★ 4.3  From spin to flow in one line: the solve inside every balanced model  [ocean eddies · periodic box]
                              ├── III · Water on a turning planet (13): which motions do you keep?
L2    noun                    │   ├── 5  Shallow water
L3  ◐ noun         structure  │   │   ├── ★ 5.1  A wave crosses an ocean: gravity waves, a seabed, and the step they force  [tsunami · open box]
L3  ◐ verb         model      │   │   ├── ★ 5.2  Drop a bump of water and spin it: adjustment, and the radius that decides who wins  [warm eddy · periodic box]
L3  ◐ adjective    model      │   │   ├── ★ 5.3  Steep and swirling: potential vorticity, and what each scheme keeps  [ocean jet · channel]
L3  ○ noun         model      │   │   ├──   5.4  How El Niño travels: waves trapped at the equator  [equatorial ocean · closed basin]
L3  ○ noun                    │   │   └──   5.5  The Moon pulls on a bay: tides  ⚒  [tidal bay · open box]
L2    adjective               │   ├── 6  Quasi-geostrophy
L3  ◐ adjective    structure  │   │   ├── ★ 6.1  Small eddies merge, thin threads tear: turbulence, with waves and then with boxes  [ocean eddies · periodic box]
L3  ◐ adjective    primitive  │   │   ├── ★ 6.2  Leave the fast waves out: one equation, one solve, longer steps  [ocean eddies · periodic box]
L3  ◐ noun         model      │   │   └── ★ 6.3  Why the Gulf Stream hugs the west  [double gyre · closed basin]
L2    adjective               │   ├── 7  Layers
L3  ○ noun         structure  │   │   ├── ★ 7.1  Stack the layers: vertical modes, one radius each  [double gyre · closed basin]
L3  ○ verb         primitive  │   │   ├── ★ 7.2  Where eddies get their energy: an unstable jet, and a budget for every scale  [ocean jet · channel]
L3  ○ adjective    model      │   │   └──   7.3  Layers that move freely: the fast surface wave, what balance threw away, and layers that vanish  ⚒  [ocean jet · channel]
L2    noun                    │   └── 8  The sphere
L3  ○ noun         model      │       ├──   8.1  A jet around the planet: shallow water on a band of latitudes  [mid-latitude jet · band of latitudes]
L3  ○ noun                    │       └──   8.2  The whole planet, poles included: the same jet in harmonics  ⚒  [mid-latitude jet · whole globe]
                              ├── IV · A model you can take apart (2): how do you change one thing and nothing else?
L2    noun phrase             │   └── 9  Small parts that add up
L3  ◐ noun phrase  model      │       ├── ★ 9.1  Write your own model: every part of the anatomy as an object, then swap one  [lake · closed basin]
L3  ○ noun         structure  │       └── ★ 9.2  Wind, seasons and everything that comes from outside  [double gyre · closed basin]
                              ├── V · Can you trust it? (6): is the code right, is the run right, will it last?
L2    verb                    │   ├── 10 Checks
L3  ○ verb         primitive  │   │   ├── ★ 10.1 Catch the bug before the run: budgets, symmetry, walls, order, adjoints  [lake · closed basin]
L3  ○ verb         primitive  │   │   └── ★ 10.2 Looks right, is wrong: a current too thin for the grid, and an energy that won't add up  [double gyre · closed basin]
L2    verb                    │   └── 11 Long runs
L3  ○ verb         algorithm  │       ├── ★ 11.1 Ten years in chunks: watch it, stop it, pick it up again  [double gyre · closed basin]
L3  ○ noun                    │       ├──   11.2 A run from a file, and a basin with a real coast and seabed  ⚒  [Mediterranean 📍 · real coast]
L3  ◐ noun         primitive  │       ├──   11.3 Sixty-four oceans at once: random starts that know the coast, who survives, what the average hides  [ocean eddies · closed basin]
L3  ○ adverb                  │       └──   11.4 Why is it slow? Stencils, their gradients, and cutting the sea into pieces  ⚒  [ocean eddies · periodic box]
                              ├── VI · What the model leaves out (9): what stands in for the rest?
L2    noun                    │   ├── 12 Many scales
L3  ○ noun         primitive  │   │   ├── ★ 12.1 Keep, drop, stand in: the exact term a coarse sea is missing  [ocean eddies · periodic box]
L3  ○ adverb                  │   │   ├── ★ 12.2 Two clocks: drop the fast part, average it, or let it shake the slow one  [weather over the sea · one point]
L3  ○ noun                    │   │   └──   12.3 A few patterns instead of a million boxes: reduced models, and what they lose  [ocean eddies · periodic box]
L2    noun                    │   ├── 13 Stand-ins
L3  ○ noun         structure  │   │   ├── ★ 13.1 Too small for the grid: friction laws, and what they must never create  [ocean eddies · periodic box]
L3  ○ noun         structure  │   │   ├── ★ 13.2 Not in the equations at all: missing physics, and how to tell it from a coarse grid  [double gyre · closed basin]
L3  ○ noun                    │   │   └──   13.3 Eddies slide along the layers, and spend energy doing it  ⚒  [ocean jet · channel]
L2    verb                    │   └── 14 Learn it
L3  ◐ verb         primitive  │       ├── ★ 14.1 Which drag made this flow? Gradients through a model, and how far back they hold  [ocean eddies · periodic box]
L3  ○ verb         structure  │       ├── ★ 14.2 Learn the missing term, let it run, and race it against the fine model  [ocean eddies · periodic box]
L3  ○ verb                    │       └──   14.3 Match the climate, not the weather  ⚒  [ocean eddies · periodic box]
                              ├── VII · The rest of the planet (3): what else is a sum of terms?
L2    noun                    │   └── 15 Air, ice and sea
L3  ○ noun         structure  │       ├──   15.1 A planet's temperature in one equation, and how it freezes over  [energy balance · one point]
L3  ○ noun                    │       ├──   15.2 Storms on a jet: a two-layer atmosphere  ⚒  [mid-latitude jet · channel]
L3  ○ adjective               │       └──   15.3 A slab of sea, a skin of ice, the air above: coupling that loses nothing  ⚒  [polar sea · one point]
                              └── VIII · Put it to work (3): does it hold up on a real problem?
L1    sentence                    ├── 16 Ocean
L1  ○ sentence     model          │   └──   16.1 A Gulf Stream from scratch: from an empty grid to a run you would defend  [double gyre · closed basin]
L1    sentence                    ├── 17 Atmosphere
L1  ○ sentence     model          │   └──   17.1 Ash over a continent: where a jet takes an eruption  [ash cloud, mid-latitude jet · band of latitudes]
L1    sentence                    └── 18 Coast
L1  ○ sentence                        └──   18.1 How high at the harbour? A tsunami, and the gradient that finds its source  [tsunami · open box]
```
:::

### Part I · The anatomy of a PDE

*What is every simulation made of?*

(tutorials-pde-sesmax-1)=
#### 1 · The slope

**Level 1 · sentence.** One whole run, then the same run cut into its terms. [The chapter in sesmax](https://jejjohnson.github.io/sesmax/tutorials/#pib-ch1).

| # | Tutorial | Role | You call | Scenario | Domain | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1.1 ★ | The whole animal: a state, a slope, a start, an edge, a step | sentence | — | warm eddy | periodic box | state, slope, start, edge, step; an experiment as a map from the control to a run | new |
| 1.2 ★ | Cut it by physics: run each term alone, and see how far each one reaches | noun | `Term` (structure) | warm eddy | periodic box | operators one by one, slopes that add, runs that do not | rework, composable models, step 4, step 8 |
| 1.3 ★ | Cut it by what we know: resolved, approximated, given, missing | noun | `Covariates` (structure) | double gyre | closed basin | resolved, approximated, given, missing; covariates and controls | new |
| 1.4 ★ | Which term wins? A few numbers that say what a run is | adjective | — | double gyre | closed basin | sizes and speeds, ratios of terms, a forecast of the run before the run | new |

(tutorials-pde-sesmax-2)=
#### 2 · The start and the edge

**Level 2 · noun.** Where the run begins, and what happens at its edge. [The chapter in sesmax](https://jejjohnson.github.io/sesmax/tutorials/#pib-ch2).

| # | Tutorial | Role | You call | Scenario | Domain | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2.1 ★ | Where does it begin? Balanced, random and spun-up starts, and how long a model remembers | noun | `geostrophic_balance` (setup) | ocean jet | channel | balance, random starts, spin-up, how long a start is remembered | new |
| 2.2 ★ | What happens at the edge? How many conditions each term wants, and letting waves leave | noun | `gridax.BC` (structure) | ocean swell | open box | conditions per term, walls, open edges, sponges | rework, the C-grid and boundaries, [gridax, boundary conditions](https://jejjohnson.github.io/gridax/boundary-conditions/) |

(tutorials-pde-sesmax-3)=
#### 3 · The step

**Level 2 · adverb.** By a step that the grid and the fastest term choose. [The chapter in sesmax](https://jejjohnson.github.io/sesmax/tutorials/#pib-ch3).

| # | Tutorial | Role | You call | Scenario | Domain | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 3.1 ★ | From a slope to a step: what a scheme does, and which term sets its limit | adverb | `stable_step` (primitive) | warm eddy | periodic box | a step as a map, the limit of each term, halving the boxes | rework, step 1, step 3 |
| 3.2 ★ | Cut it by speed: fast terms, slow terms, and a scheme for each | adverb | `implicit` (setup) | lake waves | closed basin | fast and slow terms, implicit and explicit, small steps inside large ones | new |

### Part II · Where the numbers live

*How much must you know about the grid?*

(tutorials-pde-sesmax-4)=
#### 4 · Just enough grid

**Level 2 · noun.** The grid, with heat in the boxes and currents on the walls. [The chapter in sesmax](https://jejjohnson.github.io/sesmax/tutorials/#pib-ch4).

| # | Tutorial | Role | You call | Scenario | Domain | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 4.1 ★ | Boxes, triangles or waves? What each is good at, and what this series uses | noun | — | island sea | basin with an island | three ways to cut a sea, a domain and the methods that fit it | new |
| 4.2 ★ | The sea in boxes: walls, corners, a coast, and fluxes that cancel | noun | `gridax.CartesianCGrid2D` (structure) | island sea | basin with an island | the staggered grid, one mask, a total that closes | rework, the C-grid and boundaries |
| 4.3 ★ | From spin to flow in one line: the solve inside every balanced model | verb | `streamfunction_from_vorticity` (primitive) | ocean eddies | periodic box | vorticity to streamfunction, screening, the reach of one eddy | rework, streamfunction, screening |

### Part III · Water on a turning planet

*Which motions do you keep?*

(tutorials-pde-sesmax-5)=
#### 5 · Shallow water

**Level 2 · noun.** A thin layer of water on a turning planet. [The chapter in sesmax](https://jejjohnson.github.io/sesmax/tutorials/#pib-ch5).

| # | Tutorial | Role | You call | Scenario | Domain | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 5.1 ★ | A wave crosses an ocean: gravity waves, a seabed, and the step they force | noun | `gridax.GridOps` (structure) | tsunami | open box | long waves, a sloping seabed, arrival times | rework, step 14, step 15, [gridax, linear shallow water](https://jejjohnson.github.io/gridax/swm-linear/) |
| 5.2 ★ | Drop a bump of water and spin it: adjustment, and the radius that decides who wins | verb | `NonlinearShallowWater2D` (model) | warm eddy | periodic box | adjustment, the deformation radius, what stays and what leaves | rework, step 16 |
| 5.3 ★ | Steep and swirling: potential vorticity, and what each scheme keeps | adjective | `NonlinearShallowWater2D` (model) | ocean jet | channel | potential vorticity, schemes that keep energy or enstrophy | rework, step 17, [gridax, shallow water](https://jejjohnson.github.io/gridax/shallow-water/) |
| 5.4 | How El Niño travels: waves trapped at the equator | noun | `NonlinearShallowWater2D` (model) | equatorial ocean | closed basin | Kelvin and Rossby waves, a changing sign of the turning | new |
| 5.5 | The Moon pulls on a bay: tides | noun | — | tidal bay | open box | tidal forcing, resonance in a bay, exact periods | new ⚒ |

(tutorials-pde-sesmax-6)=
#### 6 · Quasi-geostrophy

**Level 2 · adjective.** Balanced, so that the fast waves drop out. [The chapter in sesmax](https://jejjohnson.github.io/sesmax/tutorials/#pib-ch6).

| # | Tutorial | Role | You call | Scenario | Domain | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 6.1 ★ | Small eddies merge, thin threads tear: turbulence, with waves and then with boxes | adjective | `spectraldiffx.FourierGrid2D` (structure) | ocean eddies | periodic box | energy to large scales, enstrophy to small ones, waves against boxes | rework, [spectraldiffx, turbulence](https://jejjohnson.github.io/spectraldiffx/navier-stokes-2d/) |
| 6.2 ★ | Leave the fast waves out: one equation, one solve, longer steps | adjective | `gridax.arakawa_jacobian` (primitive) | ocean eddies | periodic box | balance, carrying potential vorticity, the Arakawa Jacobian | rework, [spectraldiffx, quasi-geostrophy](https://jejjohnson.github.io/spectraldiffx/qg-model/), [gridax, one layer and a half](https://jejjohnson.github.io/gridax/qg-1p5-layer/) |
| 6.3 ★ | Why the Gulf Stream hugs the west | noun | `BarotropicQG` (model) | double gyre | closed basin | wind, the return flow, friction and the width of a current | rework, step 18 |

(tutorials-pde-sesmax-7)=
#### 7 · Layers

**Level 2 · adjective.** Stratified: seas stacked on seas. [The chapter in sesmax](https://jejjohnson.github.io/sesmax/tutorials/#pib-ch7).

| # | Tutorial | Role | You call | Scenario | Domain | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 7.1 ★ | Stack the layers: vertical modes, one radius each | noun | `StratificationProfile` (structure) | double gyre | closed basin | coupling matrix, modes, one radius per mode | new |
| 7.2 ★ | Where eddies get their energy: an unstable jet, and a budget for every scale | verb | `spectral_energy_budget` (primitive) | ocean jet | channel | a tilted jet, growth rates, energy from scale to scale | new |
| 7.3 | Layers that move freely: the fast surface wave, what balance threw away, and layers that vanish | adjective | `MultilayerShallowWater2D` (model) | ocean jet | channel | free layers, the surface wave, layers with no water | new ⚒ |

(tutorials-pde-sesmax-8)=
#### 8 · The sphere

**Level 2 · noun.** The sea on a globe. [The chapter in sesmax](https://jejjohnson.github.io/sesmax/tutorials/#pib-ch8).

| # | Tutorial | Role | You call | Scenario | Domain | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 8.1 | A jet around the planet: shallow water on a band of latitudes | noun | `SphericalSWM` (model) | mid-latitude jet | band of latitudes | metric terms, a steady test flow, a jet that buckles | new |
| 8.2 | The whole planet, poles included: the same jet in harmonics | noun | — | mid-latitude jet | whole globe | harmonics, no trouble at the pole, waves against boxes | new ⚒ |

### Part IV · A model you can take apart

*How do you change one thing and nothing else?*

(tutorials-pde-sesmax-9)=
#### 9 · Small parts that add up

**Level 2 · noun phrase.** The model as an object you can take apart. [The chapter in sesmax](https://jejjohnson.github.io/sesmax/tutorials/#pib-ch9).

| # | Tutorial | Role | You call | Scenario | Domain | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 9.1 ★ | Write your own model: every part of the anatomy as an object, then swap one | noun phrase | `TermModel` (model) | lake | closed basin | terms, states, parameters, swapping one piece | rework, composable models, [gridax, operators](https://jejjohnson.github.io/gridax/pipekit-composition/) |
| 9.2 ★ | Wind, seasons and everything that comes from outside | noun | `InterpolatedForcing` (structure) | double gyre | closed basin | wind stress, seasons, records read between their times | new |

### Part V · Can you trust it?

*Is the code right, is the run right, and will it last?*

(tutorials-pde-sesmax-10)=
#### 10 · Checks

**Level 2 · verb.** Check the model before you believe it. [The chapter in sesmax](https://jejjohnson.github.io/sesmax/tutorials/#pib-ch10).

| # | Tutorial | Role | You call | Scenario | Domain | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 10.1 ★ | Catch the bug before the run: budgets, symmetry, walls, order, adjoints | verb | `check_all` (primitive) | lake | closed basin | planted bugs, five checks, what each one misses | new |
| 10.2 ★ | Looks right, is wrong: a current too thin for the grid, and an energy that won't add up | verb | `check_munk_width` (primitive) | double gyre | closed basin | a current against a box, a wrong energy, runs that pass by eye | new |

(tutorials-pde-sesmax-11)=
#### 11 · Long runs

**Level 2 · verb.** Run it for years, and for many oceans at once. [The chapter in sesmax](https://jejjohnson.github.io/sesmax/tutorials/#pib-ch11).

| # | Tutorial | Role | You call | Scenario | Domain | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 11.1 ★ | Ten years in chunks: watch it, stop it, pick it up again | verb | `run_chunks` (algorithm) | double gyre | closed basin | chunks, monitors, checkpoints, a restart without a jump | new |
| 11.2 | A run from a file, and a basin with a real coast and seabed | noun | — | Mediterranean 📍 | real coast | a run as a file, a real coast, a real seabed | new ⚒ |
| 11.3 | Sixty-four oceans at once: random starts that know the coast, who survives, what the average hides | noun | `survival_fraction` (primitive) | ocean eddies | closed basin | random fields that stop at the coast, survivors, averages | rework, [gridax, random fields](https://jejjohnson.github.io/gridax/spde-prior/) |
| 11.4 | Why is it slow? Stencils, their gradients, and cutting the sea into pieces | adverb | — | ocean eddies | periodic box | memory traffic, the cost of a gradient, edges sent between devices | new ⚒ |

### Part VI · What the model leaves out

*What stands in for the rest?*

(tutorials-pde-sesmax-12)=
#### 12 · Many scales

**Level 2 · noun.** The exact term that a coarse sea is missing. [The chapter in sesmax](https://jejjohnson.github.io/sesmax/tutorials/#pib-ch12).

| # | Tutorial | Role | You call | Scenario | Domain | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 12.1 ★ | Keep, drop, stand in: the exact term a coarse sea is missing | noun | `residual` (primitive) | ocean eddies | periodic box | averaging over blocks, the exact missing term, what a coarse sea still holds | new |
| 12.2 ★ | Two clocks: drop the fast part, average it, or let it shake the slow one | adverb | — | weather over the sea | one point | separate clocks, averaging, noise in place of weather | new |
| 12.3 | A few patterns instead of a million boxes: reduced models, and what they lose | noun | — | ocean eddies | periodic box | patterns from data, projection, drift outside the data | new |

(tutorials-pde-sesmax-13)=
#### 13 · Stand-ins

**Level 2 · noun.** A stand-in for what the grid can't see. [The chapter in sesmax](https://jejjohnson.github.io/sesmax/tutorials/#pib-ch13).

| # | Tutorial | Role | You call | Scenario | Domain | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 13.1 ★ | Too small for the grid: friction laws, and what they must never create | noun | `Smagorinsky` (structure) | ocean eddies | periodic box | eddy viscosity, higher orders, momentum and energy rules | new |
| 13.2 ★ | Not in the equations at all: missing physics, and how to tell it from a coarse grid | noun | `ModelError` (structure) | double gyre | closed basin | error against box size, model error, a bias that stays | new |
| 13.3 | Eddies slide along the layers, and spend energy doing it | noun | — | ocean jet | channel | flattening layers, the energy it releases, when to switch it off | new ⚒ |

(tutorials-pde-sesmax-14)=
#### 14 · Learn it

**Level 2 · verb.** Learn the missing term from data, inside the model. [The chapter in sesmax](https://jejjohnson.github.io/sesmax/tutorials/#pib-ch14).

| # | Tutorial | Role | You call | Scenario | Domain | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 14.1 ★ | Which drag made this flow? Gradients through a model, and how far back they hold | verb | `rollout` (primitive) | ocean eddies | periodic box | a gradient through a run, Taylor test, the horizon | rework, choosing a window |
| 14.2 ★ | Learn the missing term, let it run, and race it against the fine model | verb | `NeuralTendency` (structure) | ocean eddies | periodic box | training on slopes and on runs, stability, a race | new |
| 14.3 | Match the climate, not the weather | verb | — | ocean eddies | periodic box | averages as data, an ensemble in place of a gradient | new ⚒ |

### Part VII · The rest of the planet

*What else is a sum of terms?*

(tutorials-pde-sesmax-15)=
#### 15 · Air, ice and sea

**Level 2 · noun.** The rest of the planet: air, ice and their exchange. [The chapter in sesmax](https://jejjohnson.github.io/sesmax/tutorials/#pib-ch15).

| # | Tutorial | Role | You call | Scenario | Domain | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 15.1 | A planet's temperature in one equation, and how it freezes over | noun | `Model` (structure) | energy balance | one point | ice and sunlight, two climates, no easy way back | new |
| 15.2 | Storms on a jet: a two-layer atmosphere | noun | — | mid-latitude jet | channel | heating that tilts, storms that flatten, storm tracks | new ⚒ |
| 15.3 | A slab of sea, a skin of ice, the air above: coupling that loses nothing | adjective | — | polar sea | one point | ice growth, heat through a skin, fair exchange | new ⚒ |

### Part VIII · Put it to work

*Does it hold up on a real problem?*

(tutorials-pde-sesmax-16)=
#### 16 · Ocean

**Level 1 · sentence.** A Gulf Stream from an empty grid. [The chapter in sesmax](https://jejjohnson.github.io/sesmax/tutorials/#pib-ch16).

| # | Tutorial | Role | You call | Scenario | Domain | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 16.1 | A Gulf Stream from scratch: from an empty grid to a run you would defend | sentence | `BaroclinicQG` (model) | double gyre | closed basin | resolution from widths and radii, spin-up, a defended result | new |

(tutorials-pde-sesmax-17)=
#### 17 · Atmosphere

**Level 1 · sentence.** Ash from an eruption, carried by a jet. [The chapter in sesmax](https://jejjohnson.github.io/sesmax/tutorials/#pib-ch17).

| # | Tutorial | Role | You call | Scenario | Domain | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 17.1 | Ash over a continent: where a jet takes an eruption | sentence | `SphericalSWM` (model) | ash cloud, mid-latitude jet | band of latitudes | carrying on a globe, a thin ribbon, the chance of passing a limit | new |

(tutorials-pde-sesmax-18)=
#### 18 · Coast

**Level 1 · sentence.** A tsunami, and the gradient that finds its source. [The chapter in sesmax](https://jejjohnson.github.io/sesmax/tutorials/#pib-ch18).

| # | Tutorial | Role | You call | Scenario | Domain | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 18.1 | How high at the harbour? A tsunami, and the gradient that finds its source | sentence | — | tsunami | open box | height against box size, one backward run, gauges | new |

(tutorials-pde-spectraldiffx)=
## spectraldiffx: global modes (4 notebooks)

spectraldiffx has no contents page of its own yet, so these parts keep the numbers this page gave them and carry no level or role.
Parts 4 (fast elliptic solves) and 5 (pseudospectral PDEs) come later on this page, in the elliptic and simulation sections.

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
| 00 | Differentiating in Fourier space, in one dimension and in two and three | — | exists, S `demo_1d`, S `demo_2d`, on `FourierGrid1D.from_N_L`, `SpectralDerivative1D`, `FourierGrid2D`, `SpectralDerivative2D`, `SpectralDerivative3D` | ik as a multiplier, spectral against algebraic convergence, `inverse_laplacian`, `velocity_from_streamfunction`, `project_vector` |

**Links out.**
- [functax chapter 7](#tutorials-disc-functax-7) Transform: between values and coefficients, on [the discretisation page](#tutorials-disc-functax-7), for transforms as maps with adjoints.
- geonnax chapters [9](#tutorials-nf-geonnax-9), [10](#tutorials-nf-geonnax-10) and [12](#tutorials-nf-geonnax-12) Operators in a basis, on [the fields page](#tutorials-nf-geonnax-9), where the multiplier is learnt instead of fixed.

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
| 00 | Aliasing, the two-thirds rule, filters and hyperviscosity | — | exists + new, S `demo_1d` (part), from Z `fourier` (Aliasing, Dealiasing, Spectral filters), on `dealias_filter`, `apply_dealias`, `jacobian`, `advection_scalar`, `SpectralFilter1D`, `SpectralFilter2D`, `exponential_filter`, `hyperviscosity` | modes that fold back, a dealiased product, damping by scale, the order of a filter |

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
| 00 | Chebyshev: nodes, derivatives, boundary-value problems and two dimensions | — | new, from Z `chebyshev` (The Chebyshev Helmholtz solver), on `ChebyshevGrid1D`, `ChebyshevTransform1D`, `ChebyshevDerivative1D`, `chebyshev_derivative_coeffs`, `clenshaw_curtis_weights`, `ChebyshevHelmholtzSolver1D`, `ChebyshevPoissonSolver2D`, `ChebyshevDerivative2D`, `ChebyshevFilter1D`, `cheb_dealias_product` | clustering at the walls, the recurrence, integrals by `chebyshev_integral_coeffs`, boundary elimination, tensor products, a dealiased product |

**Links out.**
- [functax chapter 10](#tutorials-disc-functax-10) Integrate: quadrature rules as data, on [the discretisation page](#tutorials-disc-functax-10), for Clenshaw–Curtis as a rule.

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
| 00 | The sphere: spherical-harmonic transforms, derivatives and inversions | — | new, from Z `spherical` (Helmholtz/Poisson equations on the sphere), on `SphericalGrid2D`, `SphericalHarmonicTransform`, `SphericalDerivative2D`, `SphericalFilter2D`, `SphericalPoissonSolver`, `SphericalHelmholtzSolver`, `SphericalVorticityInversionSolver`, `SphericalDivergenceInversionSolver`, `SphericalHelmholtzDecomposition` | Gauss–Legendre latitudes, `laplacian_eigenvalues`, `advection_scalar`, ψ from ζ, χ from δ, a wind split in two |

**Note on the part.** spectraldiffx has no docs notebook on Chebyshev or spherical methods, so Parts 2 and 3 are new.

**Links out.**
- [functax chapter 11](#tutorials-disc-functax-11) The sphere, on [the discretisation page](#tutorials-disc-functax-11), for rules and point sets on the sphere.
- [functax chapter 5](#tutorials-disc-functax-5) Fields on the sphere, on [the discretisation page](#tutorials-disc-functax-5), for spherical harmonics as a fixed basis.

(tutorials-pde-elliptic)=
## spectraldiffx: elliptic solves (3 notebooks)

A streamfunction recovered from vorticity, a pressure that keeps a flow divergence-free and the inversion of potential vorticity are elliptic solves, $(\nabla^2 - \lambda) \psi = f$, taken inside the tendency at every evaluation.
Four libraries hold one solve at four rungs: spectraldiffx the transforms that diagonalise it in a rectangle (Part 4), gaussx-linalg the solver algebra ([gaussx chapter 8](#tutorials-linalg-gaussx-8)), gridax the operator of a masked C-grid handed to that algebra ([gridax chapter 9](#tutorials-pde-gridax-9)), and sesmax the functions a model calls ([sesmax chapter 4](#tutorials-pde-sesmax-4)).
This section is the first of the four.

**Note on two solvers of each kind.** gaussx-linalg exports a `CapacitanceSolver` and a `MultigridSolver`, and so do spectraldiffx (`CapacitanceSolver`, re-exported by `gridax.solvers`) and gridax (`MultigridSolver`); the course's chapter 23 says the duplicates should move to gaussx. Until they do, spectraldiffx Part 4.02 teaches its capacitance solver, [gaussx chapter 8](#tutorials-linalg-gaussx-8) its own and the algebra, and [gridax chapter 9](#tutorials-pde-gridax-9) its multigrid.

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
| 00 | Which transform for which boundary, and the eigenvalues of the discrete Laplacian | — | exists, Z `transforms_guide`, Z `spectral_transforms`, S `eigenfunction_gallery`, S `ps_vs_fd2_eigenvalues`, on `dst`, `dct`, `dstn`, `dctn`, `idstn`, `idctn`, `dst1_eigenvalues`, `dct2_eigenvalues`, `fft_eigenvalues`, `dst1_eigenvalues_ps` | DST and DCT of types I to IV, `norm="ortho"` and Parseval, finite-difference against pseudospectral eigenvalues, regular against staggered grids |
| 01 | Poisson and Helmholtz in a box, with mixed and inhomogeneous boundaries | — | exists, S `demo_elliptic_solvers`, S `solver_comparison`, S `mixed_bc_solvers`, S `inhomogeneous_bcs`, on `solve_poisson_dst`, `solve_helmholtz_dct`, `solve_poisson_fft`, `DirichletHelmholtzSolver2D`, `StaggeredDirichletHelmholtzSolver2D`, `SpectralHelmholtzSolver2D`, `MixedBCHelmholtzSolver2D`, `solve_helmholtz_2d`, `solve_poisson_2d`, `modify_rhs_2d` | the three boundary families, the null mode, regular against staggered grids, one condition per side of each axis, boundary values moved into the right-hand side |
| 02 | Irregular domains: the capacitance matrix | — | exists, S `demo_capacitance`, Z `capacitance_guide`, on `build_capacitance_solver`, `CapacitanceSolver` | Green's functions offline, fast solves online, a circular basin |

**Note on 01.** S `inhomogeneous_bcs` imports eigenvalue functions from `spectraldiffx._src`; the rewrite uses the public names.

**Links out.**
- [gaussx chapter 7](#tutorials-linalg-gaussx-7) Operators of the spectral form: Toeplitz and circulant, on [the linear-algebra page](#tutorials-linalg-gaussx-7), for the circulant reading of the periodic solve.
- [gaussx chapter 8](#tutorials-linalg-gaussx-8) Fast diagonalisation, [the linear-algebra page](#tutorials-linalg-gaussx-8), for the same solve written as a Kronecker sum.

(tutorials-pde-models)=
## spectraldiffx: a model by hand (2 notebooks)

With a tendency from global modes and a stepper from integrix or diffrax, a model is a few lines; this part writes whole models by hand, where sesmax writes them as sums of terms.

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
| 00 | Solitons: the Korteweg–de Vries equation | — | exists, S `kdv`, on `FourierGrid1D`, `SpectralDerivative1D` | a third derivative as a multiplier, two solitons passing, diffrax |
| 01 | Two-dimensional turbulence: Navier–Stokes and quasi-geostrophy | — | exists, S `navier_stokes_2d`, S `demo_qg`, S `pseudospectral_part2`, S `qg_model`, on `SpectralDerivative2D`, `SpectralHelmholtzSolver2D`, `advection_scalar`, `SpectralFilter2D`, `FourierGrid2D` | forced turbulence, hyperviscosity, an inversion per stage, RK4 by hand against a step-size controller, a deformation radius, β, PV inversion as a Helmholtz solve |

**Note on the part.** spectraldiffx ships no stepper: S `demo_qg` writes an RK4 loop, and S `kdv`, `pseudospectral_part2`, `navier_stokes_2d` and `qg_model` call diffrax. S `kdv`, `navier_stokes_2d` and `qg_model` are also command-line scripts (`scripts/`), and the notebooks keep only the model.

**Links out.**
- [integrix chapter 11](#tutorials-integ-integrix-11) Stiff and fast terms, [the integration page](#tutorials-integ-integrix-11), for an implicit stage on the stiff dispersive and viscous terms.

(tutorials-pde-others)=
## Taught in the lists of other subjects

These belong to this subject too, and each one is taught in the list of the library that owns it.

| Topic | Chapters |
| --- | --- |
| Elliptic solves on grids: Poisson and Helmholtz | [gaussx 8 · Solve](#tutorials-linalg-gaussx-8) |
| Stiff and fast terms | [integrix 11 · Stiff problems](#tutorials-integ-integrix-11) |
| Along the flow and through samples | [integrix 12 · Go with the flow](#tutorials-integ-integrix-12) |
| Operators in a pipeline | [pipekit 6 · A simulation is a cycle](#tutorials-exp-pipekit-6) |
| Chaos and predictability | [vardax 1 · The question](#tutorials-var-vardax-1), [sesmax 12 · Many scales](#tutorials-pde-sesmax-12) |

(tutorials-pde-elsewhere)=
## Owned elsewhere

- **ODE time stepping** (one step as a rule, order and stability, explicit Runge–Kutta, Adams–Bashforth, leapfrog, `DiffraxForwardModel`): integrix chapters [8](#tutorials-integ-integrix-8) to [10](#tutorials-integ-integrix-10), on [the integration page](#tutorials-integ-integrix-8).
- **diffrax, optimistix and lineax** own `diffeqsolve`, the step-size controllers, the Newton solve and GMRES of the implicit stages; they are not stack libraries and get no tutorials.
- **Derivatives of interpolants and functions, and transforms as maps with adjoints**: functax chapters [4](#tutorials-disc-functax-4) and [7](#tutorials-disc-functax-7), on [the discretisation page](#tutorials-disc-functax-4).
- **Spectra of a field** (isotropic, energy and enstrophy spectra, spectral fluxes): `diagnostix.spectra`, by the scope statement of spectraldiffx's README; they are [diagnostix chapter 5](#tutorials-eval-diagnostix-5).
- **Learned operators and physics penalties**: geonnax chapters [7](#tutorials-nf-geonnax-7) to [14](#tutorials-nf-geonnax-14), on [the fields page](#tutorials-nf), and [vardax chapter 10](#tutorials-var-vardax-10).
- **Estimation with these models** (states, forcings, parameters and model error over a window, and prior scales by bilevel): vardax chapters [1](#tutorials-var-vardax-1), [3](#tutorials-var-vardax-3), [9](#tutorials-var-vardax-9), [10](#tutorials-var-vardax-10), [15](#tutorials-var-vardax-15), [18](#tutorials-var-vardax-18), [19](#tutorials-var-vardax-19) and [24](#tutorials-var-vardax-24), with vardax, filterax and argminax as the methods, on [the variational page](#tutorials-var).
- **Cycles, operators and training loops** (sesmax chapters [3](#tutorials-pde-sesmax-3), [11](#tutorials-pde-sesmax-11) and [14](#tutorials-pde-sesmax-14), [pipekit chapter 6](#tutorials-exp-pipekit-6)): [pipekit's list](#tutorials-exp-pipekit), where an emulator of a sesmax model (step 3 of the six-step cycle) is trained as a `NeuralForward`.
- **Benchmarks that say whether a model is good** (against data and other methods, such as sea-surface height against DUACS): geobench, by the sesmax workspace design page; sesmax-testing only says whether the code is right.
- **vardax's own Lorenz-63 and Lorenz-96**: vardax, which cannot import sesmax-testing.

(tutorials-pde-missing)=
## Missing

Reported, not written.

- Algebraic multigrid: gaussx's `galerkin_levels` needs the caller's prolongations, so a hierarchy cannot be built from an operator alone ([gaussx chapter 8](#tutorials-linalg-gaussx-8)).
- Exponential integrators for a stiff linear part, which the pseudospectral models of spectraldiffx Part 5 would use; IMEX is the only stiff route in the code, and [integrix chapter 11](#tutorials-integ-integrix-11) now plans the notebook.
- A biharmonic diffusivity in `stable_step` (open as integrix#113), for the hyperdiffusion of the ocean models whose step [sesmax chapter 3](#tutorials-pde-sesmax-3) finds.
- Grids with a general curvilinear metric, unstructured meshes and finite elements: `CurvilinearGrid2D` has a uniform metric (its docstring), and the course's chapters 10, 11 and 15 list the mesh level as a gap, with finite elements out of scope until a solid-earth or ice model joins GeoModels.
- Probabilistic stencils, which the course's chapter 12 lists as proposed.
- The other components and the coupler: `sesmax-atmos`, `sesmax-land`, `sesmax-ice` and `sesmax-couple` have design pages but no package, so the series stops at the ocean.
- Observations that are statistics of a run, and a climate fitted to them (M4 and M5 of the sesmax multiscale design page); `Accumulated` carries the means, but no observation or problem takes them.
- The splits of the sesmax scaling design page beyond running members over devices: many windows as one problem (S7), a grid in patches with halos (S2 to S5), and the splits of the parameters and of the model.
- A coarse-graining pair on the C-grid for the residual of [sesmax chapter 14](#tutorials-pde-sesmax-14) (M3, proposed in gridax), so `residual` is shown on Lorenz-96 only.
- Benchmarks of the steppers for each configuration (NW-5 of the sesmax numerics wishlist, sesmax#107).
