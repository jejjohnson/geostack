---
title: "Numerical methods: the forward model, built and run backwards"
subtitle: "GeoStack · course 4 of 13 · 5 December 2026"
short_title: "4 · Numerical methods"
description: "Thirty chapters read as primitives, then the forward model, then the forward model run backwards. The starting point is X.-S. Yang's Mathematical Modelling for Earth Sciences, resplit for this stack: inverse problems become a part of their own, random fields join the foundations, and discretisation splits into the equation and its geometry, space and the other coordinates, time, and solve-and-verify. Six chapters carry a probabilistic-numerics counterpart (marked P), after Hennig, Osborne and Kersting. The operators course says what each operator is; this one says how to discretise, step and solve it. The running example is a quasi-geostrophic model of the Gulf Stream: built, verified against exact Rossby waves, stepped, and run backwards by 4D-Var and an ensemble filter against altimetry. The methane story that began the set is told at the top of the methane campaign."
label: "course-numerical-methods"
date: "2026-12-05"
keywords: ["numerical methods", "discretisation", "time stepping", "inverse problems", "QG model"]
numbering:
  figure: true
  table: true
  equation: true
---

+++ {"part": "abstract"}

Thirty chapters read as primitives, then the forward model, then the forward model run backwards. The starting point is X.-S. Yang's *Mathematical Modelling for Earth Sciences*, resplit for this stack: inverse problems become a part of their own, random fields join the foundations, and discretisation splits into the equation and its geometry, space and the other coordinates, time, and solve-and-verify. Six chapters carry a probabilistic-numerics counterpart (marked P), after Hennig, Osborne and Kersting. The [operators](#course-operators) course says what each operator is; this one says how to discretise, step and solve it. The running example is a quasi-geostrophic model of the Gulf Stream: built, verified against exact Rossby waves, stepped, and run backwards by 4D-Var and an ensemble filter against altimetry. The methane story that began the set is told at the top of the [methane campaign](#campaign-methane).

+++

(course-numerical-methods-running-example)=
## The running example: a QG model of the Gulf Stream

Off Cape Hatteras the Gulf Stream leaves the coast, meanders and sheds rings a hundred kilometres across. Satellite altimeters see them as bumps in sea-surface height a few tens of centimetres high, along narrow tracks days apart. Quasi-geostrophic potential vorticity is the simplest equation that makes those eddies: advect it, invert it to a streamfunction, and the streamfunction is the sea-surface height. This course builds that model on a $\beta$-plane box, steps and verifies it, and runs it backwards against the tracks. The same box is the region of the 2020a SSH mapping data challenge, so every result can be scored against its nature run.

:::{figure} ../images/course_numerical_methods/scene.svg
:label: fig-course-numerical-methods-scene
:alt: Plan view of the running example: the Gulf Stream leaving Cape Hatteras, warm and cold rings, the model box, altimeter tracks and SWOT swath, forecast frames and the adjoint
:width: 100%

Plan view of the running example: the Gulf Stream leaving Cape Hatteras, warm and cold rings, the model box, altimeter tracks and SWOT swath, forecast frames and the adjoint.
The numbered markers are the six {term}`stages <stage>` of the running example, listed below.
:::

:::{table} The six stages of the running example, and the chapters that serve each.
:label: tbl-course-numerical-methods-stages
| Stage | What has to be right | Chapters |
| --- | --- | --- |
| 1 · Ocean | The Gulf Stream sheds eddies 100 km across | [3](#course-numerical-methods-ch3), [4](#course-numerical-methods-ch4), [5](#course-numerical-methods-ch5), [16](#course-numerical-methods-ch16) |
| 2 · Equations | Quasi-geostrophic potential vorticity: advected, inverted, forced | [1](#course-numerical-methods-ch1), [2](#course-numerical-methods-ch2), [8](#course-numerical-methods-ch8), [9](#course-numerical-methods-ch9), [17](#course-numerical-methods-ch17) |
| 3 · Grid | A $\beta$-plane box at half the deformation radius | [2](#course-numerical-methods-ch2), [10](#course-numerical-methods-ch10), [11](#course-numerical-methods-ch11), [12](#course-numerical-methods-ch12), [13](#course-numerical-methods-ch13), [14](#course-numerical-methods-ch14), [15](#course-numerical-methods-ch15), [23](#course-numerical-methods-ch23) |
| 4 · Step | Forecast within the stability limit, verified against exact waves | [16](#course-numerical-methods-ch16), [20](#course-numerical-methods-ch20), [21](#course-numerical-methods-ch21), [22](#course-numerical-methods-ch22), [23](#course-numerical-methods-ch23), [24](#course-numerical-methods-ch24) |
| 5 · Observe | Altimeter tracks and the SWOT swath sample it sparsely | [1](#course-numerical-methods-ch1), [3](#course-numerical-methods-ch3), [10](#course-numerical-methods-ch10), [18](#course-numerical-methods-ch18), [19](#course-numerical-methods-ch19) |
| 6 · Invert | 4D-Var, filters and calibration run the model backwards | [6](#course-numerical-methods-ch6), [7](#course-numerical-methods-ch7), [25](#course-numerical-methods-ch25), [26](#course-numerical-methods-ch26), [27](#course-numerical-methods-ch27), [28](#course-numerical-methods-ch28), [29](#course-numerical-methods-ch29), [30](#course-numerical-methods-ch30) |
:::

Running-example data: CMEMS DUACS gridded SSH and along-track L3 altimetry; SWOT; the [2020a SSH mapping data challenge](https://github.com/ocean-data-challenges/2020a_SSH_mapping_NATL60) (NATL60 nature run over the Gulf Stream); Argo and surface drifters. GeoBench cards: ocn.ssh.forecast, ocn.ssh.map, ocn.qg.emulate.

(course-numerical-methods-contents)=
## Thirty chapters and a capstone

Read top to bottom: each chapter builds on the ones above it; choose a row to go to its chapter.

(fig-course-numerical-methods-contents)=
::::{div}
:class: gs-figure

<div class="gs-co-strata" aria-label="Chapters in order">
<a class="gs-co-layer gs-co-lin" href="#course-numerical-methods-ch1"><span class="gs-co-n">1</span><span class="gs-co-lt"><span class="gs-co-lname">Calculus, autodiff, changes of variables</span><span class="gs-co-lshort">Jacobians for derivatives, integrals, densities and vectors</span></span><span class="gs-co-lneeds">start here</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-numerical-methods-ch2"><span class="gs-co-n">2</span><span class="gs-co-lt"><span class="gs-co-lname">Linear algebra</span><span class="gs-co-lshort">solves and log-determinants from matrix–vector products</span></span><span class="gs-co-lneeds">builds on 1</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-numerical-methods-ch3"><span class="gs-co-n">3</span><span class="gs-co-lt"><span class="gs-co-lname">Approximation and interpolation</span><span class="gs-co-lshort">a function from finite data: a basis, an interpolant or a kernel</span></span><span class="gs-co-lneeds">builds on 1, 2</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-numerical-methods-ch4"><span class="gs-co-n">4</span><span class="gs-co-lt"><span class="gs-co-lname">Quadrature</span><span class="gs-co-lshort">an integral as a weighted sum</span></span><span class="gs-co-lneeds">builds on 1</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-numerical-methods-ch5"><span class="gs-co-n">5</span><span class="gs-co-lt"><span class="gs-co-lname">Transforms</span><span class="gs-co-lshort">coefficients in a global basis</span></span><span class="gs-co-lneeds">builds on 3, 4</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-numerical-methods-ch6"><span class="gs-co-n">6</span><span class="gs-co-lt"><span class="gs-co-lname">Probability</span><span class="gs-co-lshort">densities on linear operators, and how a density changes with its variables</span></span><span class="gs-co-lneeds">builds on 2</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-numerical-methods-ch7"><span class="gs-co-n">7</span><span class="gs-co-lt"><span class="gs-co-lname">Random fields and covariance modelling</span><span class="gs-co-lshort">a random function over any index set</span></span><span class="gs-co-lneeds">builds on 3, 6</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-numerical-methods-ch8"><span class="gs-co-n">8</span><span class="gs-co-lt"><span class="gs-co-lname">Equations and terms</span><span class="gs-co-lshort">advection, diffusion, waves, sources, boundary conditions</span></span><span class="gs-co-lneeds">builds on 1</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-numerical-methods-ch9"><span class="gs-co-n">9</span><span class="gs-co-lt"><span class="gs-co-lname">Variables, scales and constraints</span><span class="gs-co-lshort">which terms matter, which variables, what to keep</span></span><span class="gs-co-lneeds">builds on 8</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-numerical-methods-ch10"><span class="gs-co-n">10</span><span class="gs-co-lt"><span class="gs-co-lname">Points, structure and groups</span><span class="gs-co-lshort">points, meshes, structured grids, groupings</span></span><span class="gs-co-lneeds">builds on 8</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-numerical-methods-ch11"><span class="gs-co-n">11</span><span class="gs-co-lt"><span class="gs-co-lname">Fields on a geometry</span><span class="gs-co-lshort">what lives on nodes, edges, faces and cells</span></span><span class="gs-co-lneeds">builds on 10</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-numerical-methods-ch12"><span class="gs-co-n">12</span><span class="gs-co-lt"><span class="gs-co-lname">Finite differences</span><span class="gs-co-lshort">point values and stencils from Taylor series</span></span><span class="gs-co-lneeds">builds on 1, 11</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-numerical-methods-ch13"><span class="gs-co-n">13</span><span class="gs-co-lt"><span class="gs-co-lname">Finite volumes</span><span class="gs-co-lshort">cell averages and face fluxes</span></span><span class="gs-co-lneeds">builds on 11, 12</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-numerical-methods-ch14"><span class="gs-co-n">14</span><span class="gs-co-lt"><span class="gs-co-lname">Spectral methods</span><span class="gs-co-lshort">mode coefficients, so a derivative is a multiplication</span></span><span class="gs-co-lneeds">builds on 5, 11</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-numerical-methods-ch15"><span class="gs-co-n">15</span><span class="gs-co-lt"><span class="gs-co-lname">Finite elements</span><span class="gs-co-lshort">the weak form on a mesh</span></span><span class="gs-co-lneeds">builds on 3, 4, 11</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-numerical-methods-ch16"><span class="gs-co-n">16</span><span class="gs-co-lt"><span class="gs-co-lname">Particles</span><span class="gs-co-lshort">moving points, with a random walk for diffusion</span></span><span class="gs-co-lneeds">builds on 6, 10</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-numerical-methods-ch17"><span class="gs-co-n">17</span><span class="gs-co-lt"><span class="gs-co-lname">Spectral, angular and size coordinates</span><span class="gs-co-lshort">wavenumber, direction, particle size</span></span><span class="gs-co-lneeds">builds on 4, 5</span></a>
<a class="gs-co-layer gs-co-tra" href="#course-numerical-methods-ch18"><span class="gs-co-n">18</span><span class="gs-co-lt"><span class="gs-co-lname">Sampling, calendars and windows</span><span class="gs-co-lshort">events, regular steps, calendars, blocks, time's arrow</span></span><span class="gs-co-lneeds">builds on 10</span></a>
<a class="gs-co-layer gs-co-tra" href="#course-numerical-methods-ch19"><span class="gs-co-n">19</span><span class="gs-co-lt"><span class="gs-co-lname">Frequency</span><span class="gs-co-lshort">cycles, spectra and aliasing on the time axis</span></span><span class="gs-co-lneeds">builds on 5, 18</span></a>
<a class="gs-co-layer gs-co-tra" href="#course-numerical-methods-ch20"><span class="gs-co-n">20</span><span class="gs-co-lt"><span class="gs-co-lname">Steppers and stability</span><span class="gs-co-lshort">advancing in time within a stability limit</span></span><span class="gs-co-lneeds">builds on 12, 13</span></a>
<a class="gs-co-layer gs-co-tra" href="#course-numerical-methods-ch21"><span class="gs-co-n">21</span><span class="gs-co-lt"><span class="gs-co-lname">Splitting, multirate and semi-Lagrangian</span><span class="gs-co-lshort">different speeds, different steps</span></span><span class="gs-co-lneeds">builds on 20</span></a>
<a class="gs-co-layer gs-co-tra" href="#course-numerical-methods-ch22"><span class="gs-co-n">22</span><span class="gs-co-lt"><span class="gs-co-lname">Stochastic stepping</span><span class="gs-co-lshort">steps with a random increment</span></span><span class="gs-co-lneeds">builds on 6, 20</span></a>
<a class="gs-co-layer gs-co-int" href="#course-numerical-methods-ch23"><span class="gs-co-n">23</span><span class="gs-co-lt"><span class="gs-co-lname">Elliptic and implicit solves</span><span class="gs-co-lshort">the operator the discretisation produces</span></span><span class="gs-co-lneeds">builds on 2, 12, 13</span></a>
<a class="gs-co-layer gs-co-int" href="#course-numerical-methods-ch24"><span class="gs-co-n">24</span><span class="gs-co-lt"><span class="gs-co-lname">Verification</span><span class="gs-co-lshort">observed order, conservation, manufactured solutions</span></span><span class="gs-co-lneeds">builds on 12, 13, 20</span></a>
<a class="gs-co-layer gs-co-inv" href="#course-numerical-methods-ch25"><span class="gs-co-n">25</span><span class="gs-co-lt"><span class="gs-co-lname">Optimisation</span><span class="gs-co-lshort">minimisers, Gauss–Newton, Laplace at a minimum</span></span><span class="gs-co-lneeds">builds on 1, 2</span></a>
<a class="gs-co-layer gs-co-inv" href="#course-numerical-methods-ch26"><span class="gs-co-n">26</span><span class="gs-co-lt"><span class="gs-co-lname">Adjoints and calculus of variations</span><span class="gs-co-lshort">gradients by running the model backwards</span></span><span class="gs-co-lneeds">builds on 1, 20, 25</span></a>
<a class="gs-co-layer gs-co-inv" href="#course-numerical-methods-ch27"><span class="gs-co-n">27</span><span class="gs-co-lt"><span class="gs-co-lname">Variational data assimilation</span><span class="gs-co-lshort">the state as the minimiser of a cost</span></span><span class="gs-co-lneeds">builds on 7, 25, 26</span></a>
<a class="gs-co-layer gs-co-inv" href="#course-numerical-methods-ch28"><span class="gs-co-n">28</span><span class="gs-co-lt"><span class="gs-co-lname">Sequential data assimilation</span><span class="gs-co-lshort">the state step by step</span></span><span class="gs-co-lneeds">builds on 7, 22</span></a>
<a class="gs-co-layer gs-co-inv" href="#course-numerical-methods-ch29"><span class="gs-co-n">29</span><span class="gs-co-lt"><span class="gs-co-lname">Forward UQ and sensitivity</span><span class="gs-co-lshort">propagate \theta's uncertainty, rank what matters</span></span><span class="gs-co-lneeds">builds on 4, 6</span></a>
<a class="gs-co-layer gs-co-inv" href="#course-numerical-methods-ch30"><span class="gs-co-n">30</span><span class="gs-co-lt"><span class="gs-co-lname">Calibration</span><span class="gs-co-lshort">invert for \theta: point estimates and posteriors</span></span><span class="gs-co-lneeds">builds on 25, 29</span></a>
<a class="gs-co-layer gs-co-cap" href="#course-numerical-methods-capstone"><span class="gs-co-n">C</span><span class="gs-co-lt"><span class="gs-co-lname">a verified QG model, run backwards</span><span class="gs-co-lshort">The capstone</span></span><span class="gs-co-lneeds">builds on every chapter</span></a>
</div>

<div class="gs-legend" aria-label="Parts">
<div><span class="gs-chip gs-co-lin"></span><span class="gs-who">Part I · Foundations</span></div>
<div><span class="gs-chip gs-co-dif"></span><span class="gs-who">Part II · The equation and its geometry</span></div>
<div><span class="gs-chip gs-co-cov"></span><span class="gs-who">Part III · Discretising space and other coordinates</span></div>
<div><span class="gs-chip gs-co-tra"></span><span class="gs-who">Part IV · Time</span></div>
<div><span class="gs-chip gs-co-int"></span><span class="gs-who">Part V · Solve and verify</span></div>
<div><span class="gs-chip gs-co-inv"></span><span class="gs-who">Part VI · Inverse problems</span></div>
<div><span class="gs-chip gs-co-cap"></span><span class="gs-who">Capstone</span></div>
</div>

:::{div}
:class: gs-figcap
The chapters and the capstone in reading order, coloured by part; the right-hand column names the chapters each one builds on.
:::
::::

(course-numerical-methods-chain)=
## The chain

(fig-course-numerical-methods-chain)=
:::::{div}
:class: gs-figure

::::{div}
:class: gs-flow gs-co-chain

:::{div}
:class: gs-step gs-co-step gs-co-lin
{span .gs-name}`Foundations` {span .gs-lvl}`ch. 1–7` {span .gs-q}`solves, quadrature, spectra, random fields`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`The QG equation` {span .gs-lvl}`ch. 8, 9` {span .gs-q}`$\partial_t q + J(\psi, q) = F - D$`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`A $\beta$-plane box` {span .gs-lvl}`ch. 10, 11` {span .gs-q}`C grid at $L_R/2$`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-cov
{span .gs-name}`Space discretised` {span .gs-lvl}`ch. 12–17` {span .gs-q}`Arakawa Jacobian, flux form, spectral`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-tra
{span .gs-name}`Time` {span .gs-lvl}`ch. 18–22` {span .gs-q}`RK3 within CFL, IMEX, stochastic forcing`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-int
{span .gs-name}`PV inverted, model verified` {span .gs-lvl}`ch. 23, 24` {span .gs-q}`Helmholtz solves; exact Rossby waves`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-inv
{span .gs-name}`Run backwards` {span .gs-lvl}`ch. 25–28` {span .gs-q}`adjoint, 4D-Var, EnKF`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-inv
{span .gs-name}`Parameters` {span .gs-lvl}`ch. 29, 30` {span .gs-q}`$L_R$ and drag: sensitivity, calibration`
:::

<div class="gs-arrow"></div>
<div class="gs-co-handover">and then learned, refereed and run at scale</div>
<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-comp gs-step-dashed
{span .gs-name}`Then emulated and learned` {span .gs-lvl}`ocn.qg.emulate` {span .gs-q}`ocn.qg.emulate: FNO and SFNO emulators of QG`
:::
::::

:::{div}
:class: gs-figcap
Each box is one stage of building the QG model and running it backwards, coloured by its part and labelled with the chapters that teach it.
The dashed box is where this course hands over.
:::
:::::

(course-numerical-methods-how-to-read)=
## How to read a chapter

The chain above goes from the foundations through the QG equation, its grid, space and time, to a verified model run backwards against altimetry. Chapters are numbered 1–30 as in the lens. "P" in a card\'s GeoStack line marks a probabilistic-numerics counterpart.

Every chapter below has the same parts.

Heading line
: Whether the chapter is **core** or *elective*, its one-line gist, and the {term}`stages <stage>` of the running example it serves.

Lead
: One plain paragraph on what the chapter is for.

Builds on
: The chapters to read first.

Concepts, trade-offs, geoscience, ML
: What the chapter teaches, what each choice costs, and where it is used on real data and in machine learning.

Toolbox, GeoStack, the other courses and scales
: Folded: the libraries to use, where the topic stands in GeoStack today, the chapters of the other courses it touches, and how it changes across scales.

Pitfall
: What goes wrong on real data.

Build and sketch
: The {term}`build step` that adds the chapter's piece to the running example, and its {term}`sketch` in code, folded until you open it: a sentence defining the symbols, then a shapes header and, above each line, its equation in Unicode with its units in brackets, then its shape.
This is where the maths lives.

**core** chapters form the course; finite elements, other coordinates, frequency, stochastic stepping and forward UQ are electives.

Every card says where its topic stands in GeoStack today, and links the maths modules, operator, scientific-ML and algorithms chapters it touches.

(course-numerical-methods-settles)=
## What the structure settles

Kept from the numerical-methods lens.

- **Optimisation belongs with inverse problems.** argminax and optimistix sit beside assimilation and calibration (Part VI), where a reader looks for them.
- **Random fields, not spatial statistics.** One object, a random function with a covariance, indexes space, time, the sphere, graphs, parameters and features; geostatistics is its spatial case.
- **Time gets as much room as space.** Steppers, splitting and stochastic stepping are three chapters, and integrix has a name for each.
- **The quantity gets its own chapters.** Chapter 9 is the values, 17 the other coordinates (spectral, angle, size), 29 the parameters as a coordinate.
- **Solvers split at the grid.** A solver that needs only products and tags is linear algebra (2, gaussx); one that needs the grid is discretisation (23). Duplicate multigrid and capacitance solvers belong in gaussx.
- **Space is ordered by the unknown.** Point values, cell averages, mode or basis coefficients, moving points. gridax is mostly finite volumes that look like finite differences, as C-grid ocean models are.
- **Analytic solutions are verification.** sympy's exact and manufactured solutions close the forward model (24).
- **Structure decides the method.** Kernels, meshfree stencils and particles need only points; FV and FE need cells; fixed stencils a structured grid; the FFT a uniform periodic one. Forgetting structure is free; adding it costs error.
- **Probabilistic numerics is a column, not a chapter.** Solving (2), interpolating (3), integrating (4), differentiating (12), stepping (20) and optimising (25) each get a counterpart beside the classical method.

(course-numerical-methods-quadrivium)=
## Quadrivium: what a quantity is indexed by

The medieval arts of number as a map of the chapters: a quantity alone, then with space, with time, and with both. The trivium half of the picture groups the courses on the [course overview](#course-hub).

| Index | Classical | Chapters | Gulf Stream example |
| --- | --- | --- | --- |
| **Quantity alone** | Arithmetic | 1, 2, 4, 6, 9 | a deformation radius, a drag coefficient, a basin-mean energy |
| **× space** | Geometry | 7, 10–16, 23 | an SSH map, a PV field at one time |
| **× time** | Music | 5, 7, 17–22 | a tide gauge record, one crossover's altimetry |
| **× space × time** | Astronomy | Parts II–V joined by the method of lines; Part VI | the Gulf Stream through a 10-day assimilation window |

Astronomy is where Part VI began: least squares was invented to fit the orbit of Ceres in 1801, the first inverse problem.

(course-numerical-methods-toolbox)=
## The reference toolbox

The libraries the sketches use, by shelf.

:::{table} The reference toolbox.
:label: tbl-course-numerical-methods-toolbox
| Tool | Role | Use |
| --- | --- | --- |
| **JAX** | Autodiff and arrays | Every derivative and adjoint. |
| **lineax and gaussx** | Solves and log-determinants | Chapters 2 and 23. |
| **functax and integrix** | Bases, quadrature, transforms, time marching | Chapters 3–5, 20–22. |
| **gridax and spectraldiffx** | Grids, stencils, finite volumes, spectral derivatives | Chapters 10–14. |
| **vardax, filterax and argminax** | Assimilation and optimisation | Chapters 25–28. |
| **sympy** | Exact and manufactured solutions | Chapter 24. |
:::

(course-numerical-methods-steps)=
## Where GeoStack meets this course

The lens\'s shelves (describe, fit, physics) and the chapters on each.

:::{table} Where GeoStack meets this course.
:label: tbl-course-numerical-methods-steps
| Part of the stack | Where | Chapters | What this course adds |
| --- | --- | --- | --- |
| describe | **functax, kernellib, gaussx, integrix** | [1](#course-numerical-methods-ch1), [5](#course-numerical-methods-ch5), [18](#course-numerical-methods-ch18), [22](#course-numerical-methods-ch22) | Foundations and time. |
| fit | **pyrox, gaussx, vardax, filterax, argminax** | [6](#course-numerical-methods-ch6), [7](#course-numerical-methods-ch7), [25](#course-numerical-methods-ch25), [30](#course-numerical-methods-ch30) | Probability and inverse problems. |
| physics | **gridax, geophysix, spectraldiffx, tracerax, radtrax** | [8](#course-numerical-methods-ch8), [17](#course-numerical-methods-ch17), [23](#course-numerical-methods-ch23) | Discretisation. |
| test | **sympy, sympy2jax** | [24](#course-numerical-methods-ch24) | Verification. |
| No home yet | **finite elements, correlated-k and scattering, spectral analysis, Sobol indices, most probabilistic numerics** | 15, 17, 19, 29, P | See "Where it doesn't fit". |
:::

(course-numerical-methods-trad)=
## From a traditional course to our chapters

Where each topic of a standard numerical-analysis, numerical-PDE or data-assimilation course lands here, with a resource to read alongside (not all free).

:::{table} From a traditional course to our chapters.
:label: tbl-course-numerical-methods-trad
| Traditional topic | Here | Free resource |
| --- | --- | --- |
| Mathematical modelling for Earth sciences | [1](#course-numerical-methods-ch1), [8](#course-numerical-methods-ch8), [9](#course-numerical-methods-ch9), [15](#course-numerical-methods-ch15) | [Yang, Mathematical Modelling for Earth Sciences (Dunedin, 2008)](https://www.dunedinacademicpress.co.uk/) |
| Approximation and quadrature | [3](#course-numerical-methods-ch3), [4](#course-numerical-methods-ch4) | [Trefethen, Approximation Theory and Approximation Practice](https://people.maths.ox.ac.uk/trefethen/ATAP/) |
| Spectral methods | [5](#course-numerical-methods-ch5), [14](#course-numerical-methods-ch14) | [Boyd, Chebyshev and Fourier Spectral Methods](https://depts.washington.edu/ph506/Boyd.pdf) |
| Finite differences and volumes | [12](#course-numerical-methods-ch12), [13](#course-numerical-methods-ch13) | [LeVeque, Finite Volume Methods for Hyperbolic Problems](https://www.clawpack.org/) |
| Time stepping and stability for fluids | [20](#course-numerical-methods-ch20), [21](#course-numerical-methods-ch21) | [Durran, Numerical Methods for Fluid Dynamics (Springer)](https://link.springer.com/book/10.1007/978-1-4419-6412-0) |
| Probabilistic numerics | [2](#course-numerical-methods-ch2), [3](#course-numerical-methods-ch3), [4](#course-numerical-methods-ch4), [12](#course-numerical-methods-ch12), [20](#course-numerical-methods-ch20), [25](#course-numerical-methods-ch25) | [Hennig, Osborne and Kersting, Probabilistic Numerics](https://www.probabilistic-numerics.org/textbooks/) |
| Filtering and smoothing | [22](#course-numerical-methods-ch22), [28](#course-numerical-methods-ch28) | [Särkkä and Svensson, Bayesian Filtering and Smoothing](https://users.aalto.fi/~ssarkka/) |
| Data assimilation | [26](#course-numerical-methods-ch26), [27](#course-numerical-methods-ch27) | [Asch, Bocquet and Nodet, Data Assimilation (SIAM)](https://epubs.siam.org/doi/book/10.1137/1.9781611974546) |
| Optimisation | [25](#course-numerical-methods-ch25) | [Nocedal and Wright, Numerical Optimization (Springer)](https://link.springer.com/book/10.1007/978-0-387-40065-5) |
| Sensitivity analysis | [29](#course-numerical-methods-ch29) | [Saltelli et al., Global Sensitivity Analysis: The Primer](https://onlinelibrary.wiley.com/doi/book/10.1002/9780470725184) |
| Geometry, fields, other coordinates, time sampling, verification, calibration | [6](#course-numerical-methods-ch6), [7](#course-numerical-methods-ch7), [10](#course-numerical-methods-ch10), [11](#course-numerical-methods-ch11), [16](#course-numerical-methods-ch16), [17](#course-numerical-methods-ch17), [18](#course-numerical-methods-ch18), [19](#course-numerical-methods-ch19), [23](#course-numerical-methods-ch23), [24](#course-numerical-methods-ch24), [30](#course-numerical-methods-ch30) |  |
:::

(course-numerical-methods-code-conventions)=
## Code conventions

Each card's sketch is its build step on the QG model: a paragraph defining every symbol, a shapes header, then above each line the equation it computes in Unicode with its units in brackets, as in `# η = f₀ ψ / g [m]`, and the shape it produces. `qg_run`, `qg_trajectory`, `laplacian` and `observe_tracks` are the course's own model functions, built up through the chapters; `gridax`, `fx` (functax) and `gx` (gaussx) calls are sketched against their documented shape and not checked against a version; other helpers are left for the student. Nothing has been run.

```{code-block} python
:caption: The imports every sketch assumes.
import einx
import jax
import jax.numpy as jnp
import lineax as lx
import numpy as np
import numpyro
import numpyro.distributions as dist
import optimistix as optx
import pandas as pd
import SALib.analyze.sobol
import SALib.sample.saltelli
import scipy.fft
import scipy.interpolate
from numpyro.distributions.transforms import ExpTransform
from numpyro.infer import MCMC, NUTS
from sklearn.gaussian_process import GaussianProcessRegressor
from sklearn.gaussian_process.kernels import Matern, WhiteKernel

import functax as fx
import gaussx as gx
import gridax
import sympy2jax
```

(course-numerical-methods-part-1)=
## Part I · Foundations

The operations every later chapter calls: differentiate and change variables, solve, approximate, integrate, transform, and describe uncertainty, each with one library that does it. After Part I no later chapter needs a new primitive.

(course-numerical-methods-ch1)=
### 1 · Calculus, autodiff, changes of variables

**Core** · Jacobians for derivatives, integrals, densities and vectors · stages 2 · Equations, 5 · Observe

Change the ruler and every measurement changes in a predictable way. The Jacobian is that rule, and autodiff applies it without ever writing it down.

Builds on
: nothing: start here

Concepts
: derivatives and the chain rule; forward and reverse mode; JVPs and VJPs without forming the Jacobian; changes of variables for derivatives, integrals ($|\det \mathbf{J}|$), densities and vectors; higher derivatives; when autodiff fails (non-smooth maps, iterative solvers).

Trade-offs
: Forward mode is cheap for few inputs, reverse mode for few outputs; reverse mode costs memory.

Geoscience
: SSH and the streamfunction are one change of variables, $\eta = f_0\psi/g$; geostrophic velocity is $u = -\partial_y\psi$, $v = \partial_x\psi$; a forecast's sensitivity to its initial $\psi$ is one JVP.

ML
: Backpropagation is reverse-mode autodiff; normalising flows are changes of variables of densities.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: JAX.

In GeoStack
: jax; functax diffops and geometry.

Maths for Earth Scientists
: [6 · Rates of Change](#course-maths-m6); [7 · Accumulation and Subsurface](#course-maths-m7)

Operators
: [6 · Nonlinear operators](#course-operators-ch6)

Scientific ML
: [1 · Probability as a language](#course-scientific-ml-ch1)

Algorithms
: [20 · Optimisation](#course-algorithms-ch20)

Across scales
: Autodiff cost is a small multiple of the model's.
:::

:::{caution} Pitfall
Forgetting the Jacobian when changing variables of a density; autodiff through a non-smooth threshold.
:::

::::{exercise} Build
:label: course-numerical-methods-build-1
:nonumber:
Map SSH to streamfunction and velocities, and get a 10-day forecast's sensitivity to the initial state by one JVP.
::::

::::{solution} course-numerical-methods-build-1
:class: dropdown
SSH, streamfunction and velocity. $\eta$ is sea-surface height, $\psi$ the streamfunction, $f_0$ the Coriolis parameter at 38°N, $g$ gravity, $u$ and $v$ the geostrophic velocities.

```python
# Shapes: N_y × N_x grid; Δx = 5 km

# η = f₀ ψ / g   [m] = [s⁻¹] [m² s⁻¹] / [m s⁻²]
# (N_y, N_x) → (N_y, N_x)
streamfunction = 9.81 / f0 * ssh

# geostrophic velocity: u = −∂ψ/∂y, v = ∂ψ/∂x   [m s⁻¹]
# (N_y, N_x) → (N_y, N_x) each
u = -jnp.gradient(streamfunction, dx, axis=0)
v = jnp.gradient(streamfunction, dx, axis=1)

# sensitivity of a 10-day forecast to the initial ψ along δψ₀, by one JVP   [m]
# (N_y, N_x) → (N_y, N_x)
forecast_ssh = lambda psi0: f0 / 9.81 * qg_forecast(psi0, days=10)
_, sensitivity = jax.jvp(forecast_ssh, (streamfunction,), (perturbation,))
```
::::

(course-numerical-methods-ch2)=
### 2 · Linear algebra

**Core** · solves and log-determinants from matrix–vector products · stages 2 · Equations, 3 · Grid

Most numerical work ends in "solve this system". Done well, you never write the matrix: you only say how to multiply by it, and what shape it has.

Builds on
: [1 · Calculus, autodiff, changes of variables](#course-numerical-methods-ch1)

Concepts
: operators and their tags (symmetric, positive definite, banded, Kronecker); direct (Cholesky, LU) and Krylov (CG, GMRES) solves; preconditioning; log-determinants and stochastic trace estimation; the probabilistic counterpart, BayesCG.

Trade-offs
: Direct solves are exact and $\mathcal{O}(N^3)$; Krylov solves need only products and a good preconditioner.

Geoscience
: Every QG step inverts potential vorticity, $(\nabla^2 - 1/L_R^2)\psi = q - \beta y$: a Helmholtz solve, by Cholesky on a small box or CG on a large one.

ML
: GP training is log-determinants and solves; second-order optimisers solve with Hessian products.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: lineax, gaussx.

In GeoStack
: gaussx on lineax (inh.). P: BayesCG is a proposed gap (geostack#353).

Maths for Earth Scientists
: [11 · Systems and Vibrations](#course-maths-m11); [12 · Networks, Grids and Meshes](#course-maths-m12)

Operators
: [1 · Linear structure](#course-operators-ch1)

Scientific ML
: [5 · One Gaussian, four forms](#course-scientific-ml-ch5); [13 · Probabilistic numerics](#course-scientific-ml-ch13)

Algorithms
: [19 · Iterative solvers](#course-algorithms-ch19)

Across scales
: Structure is what makes solves scale.
:::

:::{caution} Pitfall
Forming an inverse; Krylov without a preconditioner.
:::

::::{exercise} Build
:label: course-numerical-methods-build-2
:nonumber:
Invert PV to streamfunction by Cholesky and CG on the box, and compare cost.
::::

::::{solution} course-numerical-methods-build-2
:class: dropdown
PV inversion as a linear solve. $q$ is potential vorticity, $L_R$ the deformation radius, $\beta$ the gradient of the Coriolis parameter and $y$ the northward coordinate.

```python
# Shapes: N = N_y · N_x unknowns

# PV inversion: (∇² − 1/L_R²) ψ = q − β y   [s⁻¹]
# (N,) → (N,)
helmholtz = lx.FunctionLinearOperator(
    lambda p: laplacian(p, dx) - p / rossby_radius**2, pv, lx.negative_semidefinite_tag
)
rhs = pv - beta * y_grid

# CG on the operator; Cholesky on its dense matrix for a small box
psi_cg = lx.linear_solve(helmholtz, rhs, solver=lx.CG(rtol=1e-8, atol=1e-8)).value
dense = -lx.materialise(helmholtz).as_matrix()
psi_chol = -jax.scipy.linalg.cho_solve(jax.scipy.linalg.cho_factor(dense), rhs.ravel())
```
::::

(course-numerical-methods-ch3)=
### 3 · Approximation and interpolation

**Core** · a function from finite data: a basis, an interpolant or a kernel · stages 1 · Ocean, 5 · Observe

Join the dots, but choose how: a straight ruler, a flexible spline, or a rule that says how alike near points are. Each choice is a guess about what lies between.

Builds on
: [1 · Calculus, autodiff, changes of variables](#course-numerical-methods-ch1); [2 · Linear algebra](#course-numerical-methods-ch2)

Concepts
: polynomial and spline interpolation; Chebyshev and Runge; radial basis functions and kernels; least-squares fits; error bounds; GP interpolation as the probabilistic counterpart.

Trade-offs
: Global polynomials converge fast for smooth functions and oscillate otherwise; local splines and kernels are robust and cost more.

Geoscience
: The initial streamfunction is approximated from a coarse DUACS map, by spline, RBF or GP.

ML
: Every regression model is an approximation; kernel methods and GPs are this chapter's probabilistic side.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: functax, kernellib.

In GeoStack
: functax approximation and interpolation; kernellib. P: GP interpolation today (pyrox-gp).

Maths for Earth Scientists
: [3 · Earth's Scales](#course-maths-m3); [4 · Navigation and Crustal Geometry](#course-maths-m4)

Operators
: [4 · Transforms](#course-operators-ch4); [5 · Change of domain](#course-operators-ch5)

Scientific ML
: [2 · Bases](#course-scientific-ml-ch2); [3 · Kernels and GPs](#course-scientific-ml-ch3)

Algorithms
: [21 · Interpolation](#course-algorithms-ch21)

Across scales
: Kernel interpolation needs features or sparsity beyond thousands of points.
:::

:::{caution} Pitfall
High-degree polynomials on equispaced points (Runge); extrapolating an interpolant.
:::

::::{exercise} Build
:label: course-numerical-methods-build-3
:nonumber:
Approximate an initial streamfunction from a coarse DUACS map by spline, RBF and GP, and score each at held-out cells.
::::

::::{solution} course-numerical-methods-build-3
:class: dropdown
An initial streamfunction from a coarse DUACS map, by three interpolants scored on held-out cells.

```python
# Shapes: N_c coarse DUACS cells (0.25°); M held-out cells

# three interpolants of ψ from the coarse map   [m² s⁻¹]
# (N_c, 2) → (M,)
spline = scipy.interpolate.RectBivariateSpline(lat_c, lon_c, psi_coarse)
psi_spline = spline.ev(test_lat, test_lon)
rbf = scipy.interpolate.RBFInterpolator(train_xy, train_psi, kernel="thin_plate_spline")
psi_rbf = rbf(test_xy)
gp = GaussianProcessRegressor(Matern(length_scale=1e5, nu=1.5) + WhiteKernel())
psi_gp, psi_gp_sd = gp.fit(train_xy, train_psi).predict(test_xy, return_std=True)
```
::::

(course-numerical-methods-ch4)=
### 4 · Quadrature

**Core** · an integral as a weighted sum · stages 1 · Ocean

To find the area of a field, measure a few strips and add them with the right weights. Quadrature is choosing where to measure and how much each counts.

Builds on
: [1 · Calculus, autodiff, changes of variables](#course-numerical-methods-ch1)

Concepts
: Newton–Cotes and Gauss rules; adaptive quadrature; on a mapped domain each weight takes $|\det\mathbf{J}|$; quadrature on the sphere; Monte Carlo and quasi-Monte Carlo; Bayesian quadrature as the probabilistic counterpart.

Trade-offs
: Gauss rules are exact for polynomials and need smooth integrands; Monte Carlo is dimension-free and slow.

Geoscience
: Kinetic energy $\frac12\int|\nabla\psi|^2$ and enstrophy $\frac12\int q^2$ over the Gulf Stream box, by quadrature on the grid.

ML
: Expectations in a loss are integrals; ELBOs are estimated by Monte Carlo quadrature.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: `functax.quad`, integrix.

In GeoStack
: `functax.quad`; integrix (rule, scan, adapt, expect). P: Bayesian quadrature proposed.

Maths for Earth Scientists
: [7 · Accumulation and Subsurface](#course-maths-m7)

Operators
: [3 · Integral operators](#course-operators-ch3)

Scientific ML
: [13 · Probabilistic numerics](#course-scientific-ml-ch13)

Algorithms
: [22 · Monte Carlo](#course-algorithms-ch22)

Across scales
: Dimension decides between quadrature and Monte Carlo.
:::

:::{caution} Pitfall
A rule that misses a sharp layer; Monte Carlo error bars ignored.
:::

::::{exercise} Build
:label: course-numerical-methods-build-4
:nonumber:
Compute kinetic energy and enstrophy over the box, and check them against spectral sums.
::::

::::{solution} course-numerical-methods-build-4
:class: dropdown
Energy and enstrophy by quadrature on the grid, checked by Parseval against the Fourier sum. k is the wavenumber vector.

```python
# Shapes: N_y × N_x; cells of area Δx²

# kinetic energy E = ½ ∫ |∇ψ|² dA   [m⁴ s⁻²]
# (N_y, N_x) → ()
grad_y, grad_x = jnp.gradient(streamfunction, dx)
energy = 0.5 * jnp.sum(grad_x**2 + grad_y**2) * dx**2

# enstrophy Z = ½ ∫ q² dA   [m² s⁻²]
# → ()
enstrophy = 0.5 * jnp.sum(pv**2) * dx**2

# check against the spectral sum ½ Σ_k |k|² |ψ̂_k|² (Parseval)
psi_hat = jnp.fft.fft2(streamfunction)
energy_spec = 0.5 * jnp.sum(k_squared * jnp.abs(psi_hat) ** 2) * dx**2 / psi_hat.size
```
::::

(course-numerical-methods-ch5)=
### 5 · Transforms

**Core** · coefficients in a global basis · stages 1 · Ocean

Describe a wave by its notes instead of its shape. A transform rewrites a function in a basis where hard operations are easy.

Builds on
: [3 · Approximation and interpolation](#course-numerical-methods-ch3); [4 · Quadrature](#course-numerical-methods-ch4)

Concepts
: the FFT and non-uniform FFT; Chebyshev transforms; spherical harmonic transforms; wavelets; aliasing and truncation; cost.

Trade-offs
: Global bases are spectrally accurate and global in cost; wavelets are local and messier.

Geoscience
: The SSH wavenumber spectrum by FFT, with its slope between $k^{-5}$ and $k^{-11/3}$ telling which QG regime the model is in.

ML
: Spectral neural operators and positional encodings live in these bases.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: `jnp.fft`, `functax.transform`.

In GeoStack
: `functax.transform` (Chebyshev, SHT, wavelets, NUFFT).

Maths for Earth Scientists
: [5 · Waves and Oscillations](#course-maths-m5); [9 · Cyclicity and Climate](#course-maths-m9)

Operators
: [4 · Transforms](#course-operators-ch4)

Scientific ML
: [2 · Bases](#course-scientific-ml-ch2)

Algorithms
: [13 · Spectral algorithms](#course-algorithms-ch13)

Across scales
: FFTs are O(N log N); spherical transforms cost more with degree.
:::

:::{caution} Pitfall
Aliasing from too few modes; Gibbs ringing read as signal.
:::

::::{exercise} Build
:label: course-numerical-methods-build-5
:nonumber:
Compute the SSH wavenumber spectrum and fit its slope.
::::

::::{solution} course-numerical-methods-build-5
:class: dropdown
The SSH wavenumber spectrum. $\hat{\eta}$ is the windowed FFT of SSH, binned by $|k|$.

```python
# Shapes: N × N periodic box; radial bins K

# isotropic SSH spectrum E(k) = Σ_{|k|∈bin} |η̂_k|²   [m² (cycles km⁻¹)⁻¹]
# (N, N) → (K,)
ssh_hat = jnp.fft.fft2(ssh * hann_2d)
power = jnp.abs(ssh_hat) ** 2
spectrum = jnp.bincount(radial_bin.ravel(), weights=power.ravel(), length=K)

# slope between 70 and 250 km: k⁻⁵ (interior QG) or k⁻¹¹/³ (surface QG)   [–]
# → ()
band = (wavenumber > 1 / 250) & (wavenumber < 1 / 70)
slope = jnp.polyfit(jnp.log(wavenumber[band]), jnp.log(spectrum[band]), 1)[0]
```
::::

(course-numerical-methods-ch6)=
### 6 · Probability

**Core** · densities on linear operators, and how a density changes with its variables · stages 6 · Invert

Uncertainty is a quantity too, with its own arithmetic. Probability gives the rules: how it adds, how it changes when you change variables, and how data sharpen it.

Builds on
: [2 · Linear algebra](#course-numerical-methods-ch2)

Concepts
: Gaussians as operators (mean, covariance, precision); conditioning and marginalising; densities under a change of variables; mixtures and heavy tails; sampling.

Trade-offs
: Gaussian arithmetic is exact and cheap; anything else needs approximation or sampling.

Geoscience
: The initial state as a Gaussian on $\psi$, carried to SSH by $\eta = f_0\psi/g$.

ML
: Every probabilistic model; flows are changes of variables of densities.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: NumPyro, gaussx.

In GeoStack
: pyrox-gauss, gaussx; `gauss_flows` for changes of variables.

Maths for Earth Scientists
: [15 · Randomness, Hazard and Space](#course-maths-m15); [8 · Measurement and Error](#course-maths-m8)

Operators
: [8 · Covariance and point processes](#course-operators-ch8)

Scientific ML
: [1 · Probability as a language](#course-scientific-ml-ch1); [5 · One Gaussian, four forms](#course-scientific-ml-ch5)

Algorithms
: [22 · Monte Carlo](#course-algorithms-ch22)

Across scales
: Gaussian arithmetic scales through structure.
:::

:::{caution} Pitfall
A density changed without its Jacobian; Gaussian assumed for heavy tails.
:::

::::{exercise} Build
:label: course-numerical-methods-build-6
:nonumber:
Sample initial streamfunctions from a Gaussian and carry them to SSH.
::::

::::{solution} course-numerical-methods-build-6
:class: dropdown
A Gaussian initial state. $\psi_b$ is the background, $B = L L^\top$ its covariance and $\xi$ standard normal draws.

```python
# Shapes: S = 50 samples on the N_y × N_x grid

# ψ₀ ~ 𝒩(ψ_b, B), sampled as ψ_b + L ξ with B = L Lᵀ   [m² s⁻¹]
# (S, N_y, N_x)
noise = jax.random.normal(key, (50, ny * nx))
samples = psi_background.ravel() + noise @ chol_b.T

# carried to SSH: η = f₀ ψ / g, a linear change of variables, so
# η ~ 𝒩(f₀ψ_b/g, (f₀/g)² B)   [m]
ssh_samples = (f0 / 9.81) * samples.reshape(50, ny, nx)
```
::::

(course-numerical-methods-ch7)=
### 7 · Random fields and covariance modelling

**Core** · a random function over any index set · stages 6 · Invert

Wind at one place tells you something about wind nearby, and less about wind far away. A random field writes that down as a covariance over space, time or anything else.

Builds on
: [3 · Approximation and interpolation](#course-numerical-methods-ch3); [6 · Probability](#course-numerical-methods-ch6)

Concepts
: covariance functions over space, time, the sphere, graphs, parameters and features; variograms and kriging as the spatial case; Matérn and its SPDE; state-space forms for time; latent Gaussian models.

Trade-offs
: Rich covariances fit better and cost $\mathcal{O}(N^3)$ unless a sparse, spectral or state-space form is used.

Geoscience
: A Matérn prior for SSH anomalies, about 100 km and 10 days: the background covariance $\mathbf{B}$ of assimilation.

ML
: Gaussian processes; the prior of data assimilation is a random field in space and time.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: kernellib, NumPyro.

In GeoStack
: kernellib, pyrox-gp, pyrox-lgm.

Maths for Earth Scientists
: [15 · Randomness, Hazard and Space](#course-maths-m15)

Operators
: [8 · Covariance and point processes](#course-operators-ch8)

Scientific ML
: [3 · Kernels and GPs](#course-scientific-ml-ch3); [5 · One Gaussian, four forms](#course-scientific-ml-ch5); [7 · Model families](#course-scientific-ml-ch7)

Algorithms
: [21 · Interpolation](#course-algorithms-ch21)

Across scales
: Sparse, spectral and state-space forms take random fields to millions.
:::

:::{caution} Pitfall
A covariance fitted to one scene used everywhere; an invalid covariance after editing.
:::

::::{exercise} Build
:label: course-numerical-methods-build-7
:nonumber:
Fit a Matérn covariance to DUACS anomalies, and use it as the background covariance.
::::

::::{solution} course-numerical-methods-build-7
:class: dropdown
A space–time Matérn prior. $d$ is distance, $\tau$ time lag, $\ell$ the length scale and $T$ the time scale.

```python
# Shapes: N anomaly cells × T days

# Matérn-3/2 in space × exponential in time:
# c(d, τ) = σ² (1 + √3 d/ℓ) e^{−√3 d/ℓ} e^{−|τ|/T}
# fitted to DUACS anomalies: ℓ ≈ 100 km, T ≈ 10 days   [m²]
space = 1.0 * Matern(length_scale=100e3, nu=1.5)
gp = GaussianProcessRegressor(space + WhiteKernel()).fit(cell_xy, ssh_anom_day0)

# the background covariance B on the model grid   [m²]
# (N, N)
background_cov = gp.kernel_(grid_xy)
```
::::

(course-numerical-methods-part-2)=
## Part II · The equation and its geometry

The equation and its variables decide the method; the geometry decides what structure the method can use and where each value lives.

(course-numerical-methods-ch8)=
### 8 · Equations and terms

**Core** · advection, diffusion, waves, sources, boundary conditions · stages 2 · Equations

Each term in an equation is a process: carry it, spread it, ripple it, add some. Knowing which terms are there decides which method can handle them.

Builds on
: [1 · Calculus, autodiff, changes of variables](#course-numerical-methods-ch1)

Concepts
: advection, diffusion, waves and sources; hyperbolic, parabolic and elliptic character; boundary and initial conditions each needs; well-posedness.

Trade-offs
: An equation with every term is faithful and hard to solve; dropping a term needs a scale argument (chapter 9).

Geoscience
: The QG potential-vorticity equation, $\partial_t q + J(\psi, q) = F - r\nabla^2\psi - \nu\nabla^6\psi$: advection, the $\beta$-effect, wind forcing, bottom drag and hyperviscosity, with free-slip or periodic walls.

ML
: Physics-informed losses use these terms; learned closures replace one of them.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: gridax, geophysix.

In GeoStack
: gridax operators; geophysix.

Maths for Earth Scientists
: [2 · Fluid Dynamics](#course-maths-m2); [14 · Heat and Diffusion](#course-maths-m14)

Operators
: [2 · Differential operators](#course-operators-ch2)

Scientific ML
: [14 · Differentiable physics](#course-scientific-ml-ch14)

Algorithms
: [14 · Collocation](#course-algorithms-ch14)

Across scales
: The dominant term changes with scale.
:::

:::{caution} Pitfall
Boundary conditions that make the problem ill-posed.
:::

::::{exercise} Build
:label: course-numerical-methods-build-8
:nonumber:
Write the QG PV equation with forcing, drag, hyperviscosity and walls, and classify each term.
::::

::::{solution} course-numerical-methods-build-8
:class: dropdown
The QG potential-vorticity equation. $J$ is the Jacobian (advection), $F$ the wind-stress curl, $r$ bottom drag and $\nu$ hyperviscosity.

```python
# Shapes: N_y × N_x

# ∂q/∂t = −J(ψ, q) + F − r ∇²ψ − ν ∇⁶ψ,  q = ∇²ψ − ψ/L_R² + β y   [s⁻²]
def tendency(pv, psi):
    advection = -arakawa_jacobian(psi, pv, dx)
    drag = -bottom_drag * laplacian(psi, dx)
    hyperviscosity = -viscosity * laplacian(laplacian(laplacian(psi, dx), dx), dx)
    return advection + wind_curl + drag + hyperviscosity


# free-slip walls: ψ = 0 and ∇²ψ = 0 on the boundary
```
::::

(course-numerical-methods-ch9)=
### 9 · Variables, scales and constraints

**Core** · which terms matter, which variables, what to keep · stages 2 · Equations

The same physics written in different variables can be easy or impossible to compute. Scales say what to keep, and constraints say what the answer must never break.

Builds on
: [8 · Equations and terms](#course-numerical-methods-ch8)

Concepts
: nondimensionalisation and scale analysis; the choice of variables (log, conserved, primitive); positivity, mass balance and other constraints a scheme keeps; units.

Trade-offs
: Conserved variables keep budgets and complicate the physics; primitive ones are natural and drift.

Geoscience
: The Rossby number $Ro = U/(f_0 L) \ll 1$ is why QG holds; the deformation radius $L_R \approx 30$ km in the Gulf Stream sets the eddy scale; PV is the conserved variable.

ML
: Normalised inputs are scaled variables; constraint layers keep positivity.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: pint, JAX.

In GeoStack
: geophysix EOS; `gauss_flows` warping. Gap: units and dimensional analysis.

Maths for Earth Scientists
: [1 · Planetary Conditions](#course-maths-m1); [3 · Earth's Scales](#course-maths-m3)

Operators
: [0 · Operator properties](#course-operators-ch0)

Scientific ML
: [14 · Differentiable physics](#course-scientific-ml-ch14)

Algorithms
: [1 · Quantities](#course-algorithms-ch1); [2 · Scale and resolution](#course-algorithms-ch2)

Across scales
: Dimensionless numbers say what matters at each scale.
:::

:::{caution} Pitfall
Units dropped; a term dropped at one scale kept dropped at another.
:::

::::{exercise} Build
:label: course-numerical-methods-build-9
:nonumber:
Nondimensionalise QG, compute $Ro$ and $L_R$ for the Gulf Stream, and check QG holds.
::::

::::{solution} course-numerical-methods-build-9
:class: dropdown
Why QG holds. U is a velocity scale, L a length scale, N the buoyancy frequency, H the depth.

```python
# Shapes: scalars

# Rossby number Ro = U / (f₀ L)   [–]; QG needs Ro ≪ 1
# → ()
f0 = 2 * 7.29e-5 * jnp.sin(jnp.deg2rad(38.0))
rossby_number = 1.0 / (f0 * 100e3)

# first baroclinic deformation radius L_R = N H / f₀   [m]
# → ()
rossby_radius = 3e-3 * 1_000.0 / f0

# Burger number Bu = (L_R / L)²   [–]
burger = (rossby_radius / 100e3) ** 2
```
::::

(course-numerical-methods-ch10)=
### 10 · Points, structure and groups

**Core** · points, meshes, structured grids, groupings · stages 3 · Grid, 5 · Observe

A cloud of dots, a net of triangles, a neat chessboard: each says more about who neighbours whom. The more structure, the more methods you can use.

Builds on
: [8 · Equations and terms](#course-numerical-methods-ch8)

Concepts
: point sets, unstructured meshes and structured grids; neighbour information each carries; levels and groupings (basins, tiles); vertical coordinates; curvilinear grids.

Trade-offs
: Forgetting structure is free; adding it is regridding and costs error.

Geoscience
: A 10° $\beta$-plane box over the Gulf Stream (33–43°N, 65–55°W), resolved at $\Delta x \le L_R/2$; altimeter tracks and Argo floats as point sets on it.

ML
: Graph networks work on meshes and points; CNNs need a grid.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: geoarray, gridax.

In GeoStack
: GeoPoints, GeoSwath, graphs, gridax. Gaps: the mesh level, curvilinear metrics, vertical coordinates.

Maths for Earth Scientists
: [12 · Networks, Grids and Meshes](#course-maths-m12); [4 · Navigation and Crustal Geometry](#course-maths-m4)

Operators
: [5 · Change of domain](#course-operators-ch5)

Scientific ML
: [16 · Validation without leakage](#course-scientific-ml-ch16)

Algorithms
: [5 · Spatial search](#course-algorithms-ch5); [7 · Graphs](#course-algorithms-ch7)

Across scales
: Each grid level is a scale.
:::

:::{caution} Pitfall
Regridding without counting what it loses.
:::

::::{exercise} Build
:label: course-numerical-methods-build-10
:nonumber:
Build the $\beta$-plane box at $L_R/2$ resolution and put along-track SSH and Argo floats on it.
::::

::::{solution} course-numerical-methods-build-10
:class: dropdown
The model box and its observations as point sets.

```python
# Shapes: N_y × N_x box; N_t track points; N_a Argo floats

# β-plane box 33–43°N, 65–55°W at Δx ≤ L_R / 2   [m]
# → (N_y, N_x, 2)
dx = min(5e3, rossby_radius / 2)
x = jnp.arange(0, 880e3, dx)
y = jnp.arange(0, 1110e3, dx)
grid_xy = jnp.stack(jnp.meshgrid(x, y), axis=-1)

# tracks and floats as point sets in box coordinates   [m]
# (N_t, 2), (N_a, 2)
track_xy = lonlat_to_box(track_lonlat, origin=(-65.0, 33.0))
argo_xy = lonlat_to_box(argo_lonlat, origin=(-65.0, 33.0))
```
::::

(course-numerical-methods-ch11)=
### 11 · Fields on a geometry

**Core** · what lives on nodes, edges, faces and cells · stages 3 · Grid

Some quantities belong at points, some along edges, some in boxes. Staggered grids put each where its physics wants it.

Builds on
: [10 · Points, structure and groups](#course-numerical-methods-ch10)

Concepts
: node, edge, face and cell locations; staggered C and A grids; tangent bases on the sphere; why staggering avoids checkerboard modes.

Trade-offs
: Staggering is accurate and complicates bookkeeping; colocated grids are simple and admit spurious modes.

Geoscience
: An Arakawa C grid: $\psi$ at corners, $q$ and $u, v$ where their differences are centred.

ML
: Mesh networks must decide where features live too.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: gridax, functax.

In GeoStack
: gridax C and A grids; functax tangent bases. Gap: field locations on a mesh.

Maths for Earth Scientists
: [12 · Networks, Grids and Meshes](#course-maths-m12)

Operators
: [2 · Differential operators](#course-operators-ch2); [5 · Change of domain](#course-operators-ch5)

Scientific ML
: none

Algorithms
: [6 · Rasters](#course-algorithms-ch6)

Across scales
: Staggering is per cell, so it scales with the grid.
:::

:::{caution} Pitfall
Colocated grids with checkerboard modes.
:::

::::{exercise} Build
:label: course-numerical-methods-build-11
:nonumber:
Place $\psi$, $q$, $u$ and $v$ on a C grid and show the checkerboard a colocated grid admits.
::::

::::{solution} course-numerical-methods-build-11
:class: dropdown
A C grid. $\psi$ sits on corners, $u$ and $v$ on faces.

```python
# Shapes: ψ on (N_y + 1, N_x + 1) corners; q on (N_y, N_x) centres

# C grid: u = −∂ψ/∂y on x-faces, v = ∂ψ/∂x on y-faces   [m s⁻¹]
# (N_y + 1, N_x + 1) → (N_y, N_x + 1), (N_y + 1, N_x)
u = -(psi_corner[1:, :] - psi_corner[:-1, :]) / dx
v = (psi_corner[:, 1:] - psi_corner[:, :-1]) / dx

# colocated: a ±1 checkerboard has zero centred gradient, so nothing damps it
checker = (-1.0) ** (jnp.arange(64)[:, None] + jnp.arange(64)[None, :])
centred = (jnp.roll(checker, -1, 0) - jnp.roll(checker, 1, 0)) / (2 * dx)
```
::::

(course-numerical-methods-part-3)=
## Part III · Discretising space and other coordinates

Point values, cell averages, modes, weak forms and moving points; then the coordinates that are neither space nor time: wavenumber, angle and particle size.

(course-numerical-methods-ch12)=
### 12 · Finite differences

**Core** · point values and stencils from Taylor series · stages 3 · Grid

Estimate a slope from your neighbours' heights. Finite differences turn derivatives into weighted sums of nearby values.

Builds on
: [1 · Calculus, autodiff, changes of variables](#course-numerical-methods-ch1); [11 · Fields on a geometry](#course-numerical-methods-ch11)

Concepts
: stencils from Taylor series; order of accuracy; upwinding; meshfree stencils; boundaries; probabilistic stencils as the counterpart.

Trade-offs
: Higher order is more accurate and wider; upwinding is stable and diffusive.

Geoscience
: The Arakawa Jacobian by finite differences, conserving energy and enstrophy; the five-point Laplacian.

ML
: Convolutions are finite-difference stencils with learned weights.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: JAX.

In GeoStack
: gridax Difference. P: probabilistic stencils proposed.

Maths for Earth Scientists
: [6 · Rates of Change](#course-maths-m6); [12 · Networks, Grids and Meshes](#course-maths-m12)

Operators
: [2 · Differential operators](#course-operators-ch2)

Scientific ML
: [14 · Differentiable physics](#course-scientific-ml-ch14)

Algorithms
: [14 · Collocation](#course-algorithms-ch14)

Across scales
: Stencils parallelise by domain with halos.
:::

:::{caution} Pitfall
Centred advection oscillating at the Gulf Stream front; upwind diffusing the eddies away.
:::

::::{exercise} Build
:label: course-numerical-methods-build-12
:nonumber:
Write the Arakawa Jacobian and show it conserves energy and enstrophy to round-off.
::::

::::{solution} course-numerical-methods-build-12
:class: dropdown
The Arakawa Jacobian. sh shifts a field by (i, j) cells; the third term follows the same pattern.

```python
# Shapes: N_y × N_x periodic

# Arakawa Jacobian J = (J⁺⁺ + J⁺ˣ + Jˣ⁺) / 3, conserving energy and enstrophy   [s⁻²]
def arakawa_jacobian(psi, q, dx):
    sh = lambda f, i, j: jnp.roll(jnp.roll(f, -i, 0), -j, 1)
    jpp = (sh(psi, 0, 1) - sh(psi, 0, -1)) * (sh(q, 1, 0) - sh(q, -1, 0))
    jpp -= (sh(psi, 1, 0) - sh(psi, -1, 0)) * (sh(q, 0, 1) - sh(q, 0, -1))
    jpx = (
        sh(psi, 0, 1) * (sh(q, 1, 1) - sh(q, -1, 1))
        - sh(psi, 0, -1) * (sh(q, 1, -1) - sh(q, -1, -1))
        - sh(psi, 1, 0) * (sh(q, 1, 1) - sh(q, 1, -1))
        + sh(psi, -1, 0) * (sh(q, -1, 1) - sh(q, -1, -1))
    )
    jxp = arakawa_third_term(psi, q)
    return (jpp + jpx + jxp) / (12 * dx**2)


# conservation: Σ ψ J = 0 and Σ q J = 0 to round-off   [–]
energy_gap = jnp.sum(psi * arakawa_jacobian(psi, q, dx))
```
::::

(course-numerical-methods-ch13)=
### 13 · Finite volumes

**Core** · cell averages and face fluxes · stages 3 · Grid

Track what goes in and out of each box, and nothing is ever lost. Finite volumes are conservative by construction.

Builds on
: [11 · Fields on a geometry](#course-numerical-methods-ch11); [12 · Finite differences](#course-numerical-methods-ch12)

Concepts
: cell averages; numerical fluxes; reconstruction and limiters; conservation; FV as discontinuous Galerkin of order zero; most of gridax.

Trade-offs
: Conservation is exact; high-order reconstruction needs limiters to avoid oscillation.

Geoscience
: PV advected in flux form with a limiter, conserving total PV to round-off.

ML
: Conservation layers in learned models copy this idea.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: JAX.

In GeoStack
: `gridax.schemes`.

Maths for Earth Scientists
: [7 · Accumulation and Subsurface](#course-maths-m7); [12 · Networks, Grids and Meshes](#course-maths-m12)

Operators
: [2 · Differential operators](#course-operators-ch2)

Scientific ML
: [14 · Differentiable physics](#course-scientific-ml-ch14)

Algorithms
: [14 · Collocation](#course-algorithms-ch14)

Across scales
: Fluxes are local, so FV parallelises well.
:::

:::{caution} Pitfall
A limiter that clips real peaks.
:::

::::{exercise} Build
:label: course-numerical-methods-build-13
:nonumber:
Advect PV in flux form with a limiter and close the PV budget.
::::

::::{solution} course-numerical-methods-build-13
:class: dropdown
PV in flux form, with a minmod limiter.

```python
# Shapes: N_y × N_x cells; faces (N_y, N_x + 1)

# flux form: ∂q/∂t + ∇·(u q) = 0, since ∇·u = 0 for geostrophic flow
# limited face values, upwind by the sign of u   [s⁻¹]
slope = minmod(pv - jnp.roll(pv, 1, 1), jnp.roll(pv, -1, 1) - pv)
face_left = pv + 0.5 * slope
flux_x = u_face * jnp.where(u_face > 0, jnp.roll(face_left, 1, 1), pv)

# update and the PV budget: Σ q changes only by boundary fluxes   [s⁻¹ m²]
pv_next = pv - dt / dx * (jnp.roll(flux_x, -1, 1) - flux_x)
budget_gap = (pv_next.sum() - pv.sum()) * dx**2
```
::::

(course-numerical-methods-ch14)=
### 14 · Spectral methods

**Core** · mode coefficients, so a derivative is a multiplication · stages 3 · Grid

Write the field as a sum of waves, and differentiating each wave is just multiplying by its frequency. Fast and exact, if the field is smooth and the domain fits.

Builds on
: [5 · Transforms](#course-numerical-methods-ch5); [11 · Fields on a geometry](#course-numerical-methods-ch11)

Concepts
: Fourier and Chebyshev collocation and Galerkin; dealiasing; spectral accuracy; spherical spectral models.

Trade-offs
: Spectral accuracy for smooth periodic fields; Gibbs oscillations at fronts and edges.

Geoscience
: A doubly periodic QG solver in Fourier space, dealiased by the 2/3 rule: the reference the grid model is checked against.

ML
: Fourier neural operators are learned spectral methods.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: `jnp.fft`.

In GeoStack
: spectraldiffx.

Maths for Earth Scientists
: [5 · Waves and Oscillations](#course-maths-m5); [9 · Cyclicity and Climate](#course-maths-m9)

Operators
: [4 · Transforms](#course-operators-ch4)

Scientific ML
: none

Algorithms
: [13 · Spectral algorithms](#course-algorithms-ch13)

Across scales
: Spectral methods need global communication.
:::

:::{caution} Pitfall
Spectral methods at sharp fronts.
:::

::::{exercise} Build
:label: course-numerical-methods-build-14
:nonumber:
Run the doubly periodic spectral QG model as a reference.
::::

::::{solution} course-numerical-methods-build-14
:class: dropdown
A doubly periodic spectral QG tendency. $\hat{q}$ and $\hat{\psi}$ are Fourier coefficients, $k_x$ and $k_y$ wavenumbers.

```python
# Shapes: N × N doubly periodic, dealiased

# q̂ = −(|k|² + L_R⁻²) ψ̂  ⇒  ψ̂ = −q̂ / (|k|² + L_R⁻²)   [m² s⁻¹]
def spectral_tendency(q_hat):
    psi_hat = -q_hat / (k_squared + rossby_radius**-2)
    u = jnp.fft.ifft2(-1j * ky * psi_hat).real
    v = jnp.fft.ifft2(1j * kx * psi_hat).real
    q = jnp.fft.ifft2(q_hat).real
    advection = jnp.fft.fft2(
        u * jnp.fft.ifft2(1j * kx * q_hat).real
        + v * jnp.fft.ifft2(1j * ky * q_hat).real
    )
    # 2/3 rule: zero the top third of wavenumbers before the product returns
    return -dealias_mask * advection - beta * 1j * kx * psi_hat
```
::::

(course-numerical-methods-ch15)=
### 15 · Finite elements

*Elective* · the weak form on a mesh · stages 3 · Grid

Ask the equation to hold on average against every test shape, not at every point. That weak form works on any mesh.

Builds on
: [3 · Approximation and interpolation](#course-numerical-methods-ch3); [4 · Quadrature](#course-numerical-methods-ch4); [11 · Fields on a geometry](#course-numerical-methods-ch11)

Concepts
: weak forms and Galerkin; basis functions on elements; assembly; error estimates; where FE is needed (elasticity, porous flow, ice).

Trade-offs
: Flexible geometry and rigorous error estimates, for more complex assembly.

Geoscience
: PV inversion on a mesh fitted to the US coastline would need FE; the box avoids it.

ML
: Graph networks on meshes resemble FE assembly.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: external (FEniCS, Firedrake).

In GeoStack
: No home: out of scope until a solid-earth or ice model joins GeoModels.

Maths for Earth Scientists
: [12 · Networks, Grids and Meshes](#course-maths-m12); [14 · Heat and Diffusion](#course-maths-m14)

Operators
: [1 · Linear structure](#course-operators-ch1); [2 · Differential operators](#course-operators-ch2)

Scientific ML
: none

Algorithms
: [14 · Collocation](#course-algorithms-ch14)

Across scales
: FE scales with mesh partitioning.
:::

:::{caution} Pitfall
Building an FE solver before a model needs one.
:::

::::{exercise} Build
:label: course-numerical-methods-build-15
:nonumber:
Write the weak form of PV inversion and list what an FE solver would need.
::::

::::{solution} course-numerical-methods-build-15
:class: dropdown
The weak form of PV inversion on a coastline-fitted domain $\Omega$, and what an FE solver would need.

```python
# Shapes: none built; the weak form written down

# PV inversion on Ω with ψ = 0 on the coastline ∂Ω:
# find ψ ∈ H¹₀ with ∫ (∇ψ·∇φ + ψ φ / L_R²) dΩ = −∫ (q − β y) φ dΩ for all φ ∈ H¹₀
# an FE solver needs: a coastline-fitted mesh, element bases, assembly into
# A_ij = ∫ ∇φ_i·∇φ_j + φ_i φ_j / L_R², then a solve (gaussx, chapter 2)
weak_form = "∫ (∇ψ·∇φ + ψφ/L_R²) dΩ = −∫ (q − βy) φ dΩ"
missing = ["mesh level", "element bases", "assembly"]
```
::::

(course-numerical-methods-ch16)=
### 16 · Particles

**Core** · moving points, with a random walk for diffusion · stages 1 · Ocean, 4 · Step

Follow the water itself: drop virtual drifters and let the currents carry them.

Builds on
: [6 · Probability](#course-numerical-methods-ch6); [10 · Points, structure and groups](#course-numerical-methods-ch10)

Concepts
: Lagrangian particles; random-walk diffusion; kernel density estimation back to a field; backward trajectories and footprints.

Trade-offs
: Particles need only points and keep sharp fronts; statistics converge as one over the square root of their number.

Geoscience
: Virtual drifters advected by QG velocities, compared with real surface drifters in the Gulf Stream.

ML
: Particle footprints train emulators.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: JAX.

In GeoStack
: tracerax.

Maths for Earth Scientists
: [13 · Dynamic Processes](#course-maths-m13); [15 · Randomness, Hazard and Space](#course-maths-m15)

Operators
: [7 · Solution operators](#course-operators-ch7)

Scientific ML
: [15 · Hybrid models](#course-scientific-ml-ch15)

Algorithms
: [22 · Monte Carlo](#course-algorithms-ch22); [15 · Tracking](#course-algorithms-ch15)

Across scales
: Drifter statistics converge as $N^{-1/2}$.
:::

:::{caution} Pitfall
Too few drifters for the statistics claimed.
:::

::::{exercise} Build
:label: course-numerical-methods-build-16
:nonumber:
Advect drifters through the QG velocities and compare their spreading with observed drifters.
::::

::::{solution} course-numerical-methods-build-16
:class: dropdown
Virtual drifters. X are drifter positions advected by the model velocities; pairs (i, j) start close.

```python
# Shapes: N_p = 2,000 drifters; T hourly steps

# dX/dt = u(X, t), with velocities interpolated from the C grid   [m]
# (N_p, 2) → (N_p, 2)
def drifter_step(positions, fields):
    u_t, v_t = fields
    vel = jnp.stack([bilinear(u_t, positions), bilinear(v_t, positions)], axis=-1)
    return positions + 3_600.0 * vel, positions


_, paths = jax.lax.scan(drifter_step, release_xy, (u_series, v_series))

# relative dispersion ⟨|Xᵢ − Xⱼ|²⟩ for initially close pairs   [m²]
# (T,)
dispersion = jnp.mean(jnp.sum((paths[:, pair_i] - paths[:, pair_j]) ** 2, -1), -1)
```
::::

(course-numerical-methods-ch17)=
### 17 · Spectral, angular and size coordinates

*Elective* · wavenumber, direction, particle size · stages 2 · Equations

Depth is a coordinate too, and the ocean prefers a few vertical shapes. Writing the state in those modes turns a 3D problem into a few 2D ones.

Builds on
: [4 · Quadrature](#course-numerical-methods-ch4); [5 · Transforms](#course-numerical-methods-ch5)

Concepts
: quadrature on wavenumber; line-by-line and correlated-k; angular quadrature for radiance; size distributions; changes of variable along each.

Trade-offs
: Line-by-line is exact and slow; correlated-k is fast and approximate.

Geoscience
: The vertical as a modal coordinate: baroclinic modes from a stratification eigenproblem, each with its own $L_R$.

ML
: Spectral emulators learn along the wavenumber axis.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: JAX.

In GeoStack
: radtrax tables; radiomax response. Gaps: correlated-k, scattering, size.

Maths for Earth Scientists
: [5 · Waves and Oscillations](#course-maths-m5); [8 · Measurement and Error](#course-maths-m8)

Operators
: [3 · Integral operators](#course-operators-ch3); [5 · Change of domain](#course-operators-ch5)

Scientific ML
: [14 · Differentiable physics](#course-scientific-ml-ch14)

Algorithms
: [13 · Spectral algorithms](#course-algorithms-ch13)

Across scales
: Each vertical mode has its own deformation radius.
:::

:::{caution} Pitfall
Using the barotropic $L_R$ for a baroclinic mode.
:::

::::{exercise} Build
:label: course-numerical-methods-build-17
:nonumber:
Solve the vertical-mode eigenproblem for a Gulf Stream stratification and get each mode's $L_R$.
::::

::::{solution} course-numerical-methods-build-17
:class: dropdown
Vertical modes. $N^2$ is the buoyancy frequency squared, $\phi_m$ the mode shapes, $L_{R,m}$ each mode's deformation radius.

```python
# Shapes: N_z levels; M modes

# vertical modes: d/dz (f₀²/N² dφ/dz) = −λ φ, φ′ = 0 at top and bottom
# eigenvalues λ_m = 1 / L_R,m²   [m⁻²]
# (N_z, N_z) → (M,), (N_z, M)
stretching = vertical_operator(buoyancy_freq_sq, f0, dz)
eigenvalues, modes = jnp.linalg.eigh(-stretching)
rossby_radii = 1 / jnp.sqrt(eigenvalues[1:4])

# project a density profile onto the first baroclinic mode   [–]
amplitude = modes[:, 1] @ (profile * dz)
```
::::

(course-numerical-methods-part-4)=
## Part IV · Time

Sampling and frequency on the time axis, then stepping: stability, splitting, and steps with a random increment.

(course-numerical-methods-ch18)=
### 18 · Sampling, calendars and windows

**Core** · events, regular steps, calendars, blocks, time's arrow · stages 5 · Observe

Time comes as ticks, as calendar days, and as events that happen whenever they like. Each needs its own carrier, and time only runs one way.

Builds on
: [10 · Points, structure and groups](#course-numerical-methods-ch10)

Concepts
: regular and irregular sampling; calendars; blocks and windows; event times; causality and time's arrow.

Trade-offs
: Regular steps make algorithms simple; irregular events are honest and need event-time methods.

Geoscience
: Altimeter sampling: nadir tracks on a 10-day repeat, SWOT's wide swath on 21 days; assimilation windows over them.

ML
: Sequence models assume regular steps; event models do not.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: pandas, JAX.

In GeoStack
: pyrox-xtreme, pyrox-ssm, geopatcher TemporalPatcher.

Maths for Earth Scientists
: [9 · Cyclicity and Climate](#course-maths-m9)

Operators
: [5 · Change of domain](#course-operators-ch5)

Scientific ML
: [7 · Model families](#course-scientific-ml-ch7)

Algorithms
: [10 · Irregular time](#course-algorithms-ch10); [11 · Sequences](#course-algorithms-ch11)

Across scales
: Windows set the time scale of every summary.
:::

:::{caution} Pitfall
Treating irregular overpasses as regular steps.
:::

::::{exercise} Build
:label: course-numerical-methods-build-18
:nonumber:
Build a year of nadir and SWOT sampling over the box as an irregular record, with 10-day windows.
::::

::::{solution} course-numerical-methods-build-18
:class: dropdown
A year of altimeter sampling as an irregular record, grouped into 10-day windows.

```python
# Shapes: N_t along-track points in a year

# irregular record: time, position, SSH, mission   [m]
tracks = pd.DataFrame(
    {"time": t_obs, "x": x_obs, "y": y_obs, "ssh": ssh_obs, "mission": mission}
).set_index("time")

# 10-day assimilation windows, and points per window per mission
windows = tracks.groupby([pd.Grouper(freq="10D"), "mission"]).size().unstack()
```
::::

(course-numerical-methods-ch19)=
### 19 · Frequency

*Elective* · cycles, spectra and aliasing on the time axis · stages 5 · Observe

Tides, days and seasons repeat. Frequency analysis finds the repeats, and aliasing is what happens when you sample too rarely to see them.

Builds on
: [5 · Transforms](#course-numerical-methods-ch5); [18 · Sampling, calendars and windows](#course-numerical-methods-ch18)

Concepts
: periodograms and spectral estimation; harmonic analysis; aliasing from sparse sampling; climatologies; cyclic encodings.

Trade-offs
: Long records resolve frequencies finely and blur change; short windows track change and blur frequency.

Geoscience
: A 10-day repeat orbit aliases tides and fast signals into slow ones; the frequency–wavenumber spectrum shows where QG energy lives.

ML
: Cyclic encodings feed time into networks.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: `scipy.signal`.

In GeoStack
: geonnax CyclicEncoder; pyrox-ssm. Gap: spectral and tidal analysis, climatology.

Maths for Earth Scientists
: [9 · Cyclicity and Climate](#course-maths-m9); [5 · Waves and Oscillations](#course-maths-m5)

Operators
: [4 · Transforms](#course-operators-ch4)

Scientific ML
: none

Algorithms
: [13 · Spectral algorithms](#course-algorithms-ch13)

Across scales
: The record length sets the lowest frequency.
:::

:::{caution} Pitfall
A daily cycle aliased into an annual mean.
:::

::::{exercise} Build
:label: course-numerical-methods-build-19
:nonumber:
Show a 10-day repeat aliasing a tidal signal, and plot the frequency–wavenumber spectrum.
::::

::::{solution} course-numerical-methods-build-19
:class: dropdown
Tidal aliasing and the frequency–wavenumber spectrum. a is the M2 amplitude.

```python
# Shapes: N_d days; one sample per 10-day repeat at each crossover

# M2 tide: η(t) = a cos(2π t / 12.42 h)   [m]
# sampled every 9.9156 days (Jason repeat): the alias period is about 62 days
hours = jnp.arange(0, 365 * 24, 1.0)
tide = 0.3 * jnp.cos(2 * jnp.pi * hours / 12.42)
sampled = tide[(jnp.arange(0, 365, 9.9156) * 24).astype(int)]

# frequency–wavenumber spectrum of model SSH along x   [m² (cpd · cpkm)⁻¹]
# (T, N_x) → (T, N_x)
fk_spectrum = jnp.abs(jnp.fft.fft2(ssh_x_t * window_2d)) ** 2
```
::::

(course-numerical-methods-ch20)=
### 20 · Steppers and stability

**Core** · advancing in time within a stability limit · stages 4 · Step

Take steps too big and the simulation explodes. Stability says how big a step a method can take, and the CFL number measures it.

Builds on
: [12 · Finite differences](#course-numerical-methods-ch12); [13 · Finite volumes](#course-numerical-methods-ch13)

Concepts
: explicit and implicit schemes; Runge–Kutta, multistep and SSP; stability regions; the CFL condition; ODE filters as the probabilistic counterpart.

Trade-offs
: Explicit steps are cheap and limited by CFL; implicit steps are stable and need a solve.

Geoscience
: RK3 at $\Delta x = 5$ km with eddy speeds near $1\ \text{m s}^{-1}$: CFL caps the step at about an hour.

ML
: Neural ODEs and learned steppers inherit these stability limits.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: diffrax, JAX.

In GeoStack
: `integrix.march`; diffrax (inh.). P: ODE filter in pieces, proposed.

Maths for Earth Scientists
: [13 · Dynamic Processes](#course-maths-m13)

Operators
: [7 · Solution operators](#course-operators-ch7)

Scientific ML
: [14 · Differentiable physics](#course-scientific-ml-ch14)

Algorithms
: [12 · Recursions over time](#course-algorithms-ch12)

Across scales
: CFL ties the time step to the grid scale.
:::

:::{caution} Pitfall
Steps beyond CFL; implicit steps too long for accuracy.
:::

::::{exercise} Build
:label: course-numerical-methods-build-20
:nonumber:
Step QG by RK3 at and past CFL, and implicitly past it.
::::

::::{solution} course-numerical-methods-build-20
:class: dropdown
Stability of RK3. C is the Courant number and `qg_rhs` the QG tendency.

```python
# Shapes: N_y × N_x; Δx = 5 km

# CFL: C = |u|_max Δt / Δx ≤ C_max (≈ 1.7 for RK3 with centred advection)   [–]
# → ()
dt_max = 1.7 * dx / jnp.abs(jnp.stack([u, v])).max()


# RK3 (SSP): three stages of the QG tendency
def rk3(q, dt):
    q1 = q + dt * qg_rhs(q)
    q2 = 0.75 * q + 0.25 * (q1 + dt * qg_rhs(q1))
    return q / 3 + 2 / 3 * (q2 + dt * qg_rhs(q2))


stable = run(rk3, q0, dt=0.9 * dt_max, days=30)
unstable = run(rk3, q0, dt=1.3 * dt_max, days=30)
```
::::

(course-numerical-methods-ch21)=
### 21 · Splitting, multirate and semi-Lagrangian

**Core** · different speeds, different steps · stages 4 · Step

Fast and slow processes need different steps. Splitting lets each move at its own pace, and semi-Lagrangian steps follow the flow to escape CFL.

Builds on
: [20 · Steppers and stability](#course-numerical-methods-ch20)

Concepts
: operator splitting; IMEX; split-explicit and multirate; semi-Lagrangian advection.

Trade-offs
: Splitting is flexible with a splitting error; semi-Lagrangian takes long steps and does not conserve unless corrected.

Geoscience
: PV advection explicit, drag and hyperviscosity implicit (IMEX); a semi-Lagrangian PV step for longer forecasts.

ML
: Hybrid models split physics and learned terms.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: JAX.

In GeoStack
: `integrix.march` (IMEX, split-explicit, semi-Lagrangian).

Maths for Earth Scientists
: [13 · Dynamic Processes](#course-maths-m13)

Operators
: [9 · Composition and splitting](#course-operators-ch9)

Scientific ML
: [15 · Hybrid models](#course-scientific-ml-ch15)

Algorithms
: [12 · Recursions over time](#course-algorithms-ch12)

Across scales
: Multirate gives each scale its own step.
:::

:::{caution} Pitfall
Splitting error larger than the physics.
:::

::::{exercise} Build
:label: course-numerical-methods-build-21
:nonumber:
Step PV advection explicitly and drag and hyperviscosity implicitly, and compare with fully explicit.
::::

::::{solution} course-numerical-methods-build-21
:class: dropdown
An IMEX step. $\mathcal{A}$ is advection, $\mathcal{D}$ drag plus hyperviscosity.

```python
# Shapes: N_y × N_x

# IMEX: advection explicit, drag and hyperviscosity implicit   [s⁻¹]
# (I − Δt 𝒟) qⁿ⁺¹ = qⁿ + Δt 𝒜(qⁿ)
def imex_step(q, dt):
    explicit = q + dt * advection_only(q)
    implicit = lx.FunctionLinearOperator(lambda x: x - dt * dissipation(x), q)
    solver = lx.CG(rtol=1e-8, atol=1e-8)
    return lx.linear_solve(implicit, explicit, solver=solver).value


# cost and error against fully explicit RK3 at its own CFL
error = jnp.abs(run(imex_step, q0, dt=3 * dt_max) - reference).max()
```
::::

(course-numerical-methods-ch22)=
### 22 · Stochastic stepping

*Elective* · steps with a random increment · stages 4 · Step

Add a random kick at every step and you get a path that wanders. Stochastic stepping is the bridge from simulation to filtering.

Builds on
: [6 · Probability](#course-numerical-methods-ch6); [20 · Steppers and stability](#course-numerical-methods-ch20)

Concepts
: SDEs; Euler–Maruyama and Milstein; weak and strong convergence; linear SDEs in closed form; the bridge to Kalman filters.

Trade-offs
: Strong schemes match paths; weak schemes match statistics more cheaply.

Geoscience
: A stochastic wind stress as an Ornstein–Uhlenbeck process, giving an ensemble of QG forecasts.

ML
: Diffusion models are SDEs stepped backwards.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: diffrax, gaussx.

In GeoStack
: diffrax SDEs (inh.); gaussx linear SDEs.

Maths for Earth Scientists
: [15 · Randomness, Hazard and Space](#course-maths-m15)

Operators
: [7 · Solution operators](#course-operators-ch7); [8 · Covariance and point processes](#course-operators-ch8)

Scientific ML
: [5 · One Gaussian, four forms](#course-scientific-ml-ch5); [6 · Beyond the Gaussian](#course-scientific-ml-ch6)

Algorithms
: [12 · Recursions over time](#course-algorithms-ch12); [22 · Monte Carlo](#course-algorithms-ch22)

Across scales
: Ensembles of SDE paths scale with the number of members.
:::

:::{caution} Pitfall
Strong convergence claimed for a weak scheme.
:::

::::{exercise} Build
:label: course-numerical-methods-build-22
:nonumber:
Force QG with an OU wind stress and run a 20-member ensemble.
::::

::::{solution} course-numerical-methods-build-22
:class: dropdown
Stochastic wind forcing. $\tau = 10$ days is the decorrelation time and $\sigma_F$ the noise strength.

```python
# Shapes: M = 20 members; T daily steps

# wind-stress curl as OU: dF = −F/τ dt + σ_F dW   [s⁻²]
def wind_step(curl, key):
    noise = jax.random.normal(key, curl.shape) * jnp.sqrt(86_400.0)
    return curl - curl * 86_400.0 / (10 * 86_400.0) + sigma_f * noise


# an ensemble of QG forecasts, one wind path each
# (M, T, N_y, N_x)
keys = jax.random.split(key, 20)
ensemble = jax.vmap(lambda k: qg_run_stochastic(q0, wind_step, k, days=60))(keys)
```
::::

(course-numerical-methods-part-5)=
## Part V · Solve and verify

The operator the discretisation produces, the structure a solver uses, and the checks that the code computes what the equation says.

(course-numerical-methods-ch23)=
### 23 · Elliptic and implicit solves

**Core** · the operator the discretisation produces · stages 3 · Grid, 4 · Step

Implicit steps and steady states end in one big system. Its structure (banded, separable, multigrid-friendly) decides how fast it can be solved.

Builds on
: [2 · Linear algebra](#course-numerical-methods-ch2); [12 · Finite differences](#course-numerical-methods-ch12); [13 · Finite volumes](#course-numerical-methods-ch13)

Concepts
: the discrete Laplacian and its kin; multigrid; FFT solvers; capacitance matrices; preconditioning with the grid's structure; the split between operator (grid) and algorithm (gaussx).

Trade-offs
: Structure-aware solvers are fast and specific; generic Krylov solvers are slower and general.

Geoscience
: PV inversion every step, by a sine transform in a box and by multigrid-preconditioned CG.

ML
: Implicit layers solve such systems in a forward pass.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: lineax, `jnp.fft`.

In GeoStack
: gaussx (algorithm), gridax (operator), spectraldiffx (FFT). Duplicate multigrid and capacitance solvers should move to gaussx.

Maths for Earth Scientists
: [14 · Heat and Diffusion](#course-maths-m14); [12 · Networks, Grids and Meshes](#course-maths-m12)

Operators
: [1 · Linear structure](#course-operators-ch1); [7 · Solution operators](#course-operators-ch7)

Scientific ML
: none

Algorithms
: [19 · Iterative solvers](#course-algorithms-ch19)

Across scales
: Multigrid solves in O(N).
:::

:::{caution} Pitfall
A generic solver where structure gives a fast one.
:::

::::{exercise} Build
:label: course-numerical-methods-build-23
:nonumber:
Invert PV by sine transform and by multigrid-preconditioned CG.
::::

::::{solution} course-numerical-methods-build-23
:class: dropdown
PV inversion by a discrete sine transform and by multigrid-preconditioned CG.

```python
# Shapes: N_y × N_x interior, Dirichlet walls

# sine transform diagonalises (∇² − 1/L_R²) with ψ = 0 on the walls   [m² s⁻¹]
# ψ̂_mn = r̂_mn / (−(πm/L_x)² − (πn/L_y)² − 1/L_R²)
rhs_hat = scipy.fft.dstn(pv - beta * y_grid, type=1)
psi = scipy.fft.idstn(rhs_hat / helmholtz_eigenvalues, type=1)

# the same by CG on the stencil, preconditioned by a multigrid V-cycle
psi_mg = lx.linear_solve(helmholtz_op, rhs, solver=gx.PCG(gridax.multigrid_pc)).value
```
::::

(course-numerical-methods-ch24)=
### 24 · Verification

**Core** · observed order, conservation, manufactured solutions · stages 4 · Step

A test that the code solves the equation you wrote, not one you did not. Make up the answer, compute the forcing it needs, and see if the code gets the answer back.

Builds on
: [12 · Finite differences](#course-numerical-methods-ch12); [13 · Finite volumes](#course-numerical-methods-ch13); [20 · Steppers and stability](#course-numerical-methods-ch20)

Concepts
: the method of manufactured solutions; observed order of convergence; conservation and symmetry checks; exact solutions as tests; regression tests in CI.

Trade-offs
: Manufactured solutions test everything and take setup; a conservation check is cheap and partial.

Geoscience
: Rossby waves are exact solutions, $\omega = -\beta k/(k^2 + l^2 + L_R^{-2})$; unforced runs must conserve energy and enstrophy.

ML
: Verification of an emulator is its error against the simulator.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: sympy, sympy2jax, pytest.

In GeoStack
: sympy and sympy2jax as test dependencies.

Maths for Earth Scientists
: [8 · Measurement and Error](#course-maths-m8); [14 · Heat and Diffusion](#course-maths-m14)

Operators
: [0 · Operator properties](#course-operators-ch0)

Scientific ML
: [19 · Scores and benchmarks](#course-scientific-ml-ch19)

Algorithms
: none

Across scales
: Order is measured across a ladder of resolutions.
:::

:::{caution} Pitfall
Verifying against the same simplification the code made; a test that passes only on a periodic box.
:::

::::{exercise} Build
:label: course-numerical-methods-build-24
:nonumber:
Verify QG against an exact Rossby wave at its observed order, and check conservation.
::::

::::{solution} course-numerical-methods-build-24
:class: dropdown
Verification by an exact Rossby wave. $A$ is its amplitude, $(k, l)$ its wavenumber and $\omega$ its frequency.

```python
# Shapes: grids at Δx = 20, 10, 5, 2.5 km

# exact Rossby wave: ψ = A cos(kx + ly − ωt), ω = −βk / (k² + l² + L_R⁻²)   [s⁻¹]
omega = -beta * k_wave / (k_wave**2 + l_wave**2 + rossby_radius**-2)

# max error after 30 days, per resolution, and observed order p = log₂(e_2h / e_h)
errors = jnp.array(
    [
        jnp.abs(qg_run(wave(dx), days=30) - wave_exact(dx, 30)).max()
        for dx in (20e3, 10e3, 5e3, 2.5e3)
    ]
)
observed_order = jnp.log2(errors[:-1] / errors[1:])

# unforced, inviscid: energy and enstrophy drift over a year   [–]
drift = jnp.abs(energy(qg_run(q0, days=365)) / energy(q0) - 1)
```
::::

(course-numerical-methods-part-6)=
## Part VI · Inverse problems

Run the forward model backwards: optimisation and adjoints, then the state (variational and sequential assimilation), then the parameters (forward UQ, then calibration). It stops at classical estimation; learning is the scientific-ML course.

(course-numerical-methods-ch25)=
### 25 · Optimisation

**Core** · minimisers, Gauss–Newton, Laplace at a minimum · stages 6 · Invert

Find the bottom of a valley in fog, using the slope under your feet and, if you can, the curvature. That is optimisation.

Builds on
: [1 · Calculus, autodiff, changes of variables](#course-numerical-methods-ch1); [2 · Linear algebra](#course-numerical-methods-ch2)

Concepts
: gradient descent, Newton and quasi-Newton; Gauss–Newton and Levenberg–Marquardt for least squares; line searches and trust regions; constraints; the Laplace posterior at a minimum; Bayesian optimisation as the counterpart.

Trade-offs
: Newton converges fast near a minimum and costs Hessians; first-order methods are cheap and slow.

Geoscience
: Fit a Rossby wave's amplitude and phase, or the bottom drag, to along-track SSH by Gauss–Newton.

ML
: Training is optimisation; Laplace approximations put error bars on networks.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: optimistix, optax.

In GeoStack
: argminax; optimistix (inh.). P: Laplace today; Bayesian optimisation proposed.

Maths for Earth Scientists
: [6 · Rates of Change](#course-maths-m6); [15 · Randomness, Hazard and Space](#course-maths-m15)

Operators
: [15 · Optimisation as an operator](#course-operators-ch15)

Scientific ML
: [11 · Inference](#course-scientific-ml-ch11)

Algorithms
: [20 · Optimisation](#course-algorithms-ch20)

Across scales
: Optimisation scales with gradient cost.
:::

:::{caution} Pitfall
A local minimum reported as the answer.
:::

::::{exercise} Build
:label: course-numerical-methods-build-25
:nonumber:
Fit bottom drag to along-track SSH by Gauss–Newton with a Laplace interval.
::::

::::{solution} course-numerical-methods-build-25
:class: dropdown
Gauss–Newton for the bottom drag r against along-track SSH with 3 cm noise.

```python
# Shapes: θ = (log r,); N_t along-track points

# Gauss–Newton on r(θ) = (y − H M(θ)) / σ   [–]
solution = optx.least_squares(
    lambda th, _: (track_ssh - observe(qg_run(q0, drag=jnp.exp(th[0])))) / 0.03,
    optx.GaussNewton(rtol=1e-6, atol=1e-6),
    y0=jnp.array([jnp.log(1e-7)]),
)

# Laplace: Var(log r) ≈ (JᵀJ)⁻¹ at the minimum   [–]
jacobian = jax.jacfwd(lambda th: observe(qg_run(q0, drag=jnp.exp(th[0]))) / 0.03)
posterior_var = jnp.linalg.inv(jacobian(solution.value).T @ jacobian(solution.value))
```
::::

(course-numerical-methods-ch26)=
### 26 · Adjoints and calculus of variations

**Core** · gradients by running the model backwards · stages 6 · Invert

To know how every input affects one output, run the model backwards once instead of forwards a thousand times.

Builds on
: [1 · Calculus, autodiff, changes of variables](#course-numerical-methods-ch1); [20 · Steppers and stability](#course-numerical-methods-ch20); [25 · Optimisation](#course-numerical-methods-ch25)

Concepts
: the adjoint method; discrete versus continuous adjoints; checkpointing; implicit differentiation; calculus of variations and Euler–Lagrange.

Trade-offs
: Adjoints give all gradients for one backward run; memory is the cost, traded by checkpointing.

Geoscience
: The gradient of the misfit to along-track SSH with respect to the initial $\psi$, by one adjoint run of the stepped model.

ML
: Backpropagation through time is a discrete adjoint.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: JAX, diffrax.

In GeoStack
: `integrix.adjoint`; diffrax; vardax; pipekit-cycle.

Maths for Earth Scientists
: [6 · Rates of Change](#course-maths-m6); [13 · Dynamic Processes](#course-maths-m13)

Operators
: [6 · Nonlinear operators](#course-operators-ch6); [14 · Inverse operators](#course-operators-ch14)

Scientific ML
: [14 · Differentiable physics](#course-scientific-ml-ch14)

Algorithms
: [20 · Optimisation](#course-algorithms-ch20)

Across scales
: One adjoint run regardless of the number of parameters.
:::

:::{caution} Pitfall
An adjoint never checked by a dot-product test.
:::

::::{exercise} Build
:label: course-numerical-methods-build-26
:nonumber:
Get the gradient of the along-track misfit in the initial $\psi$ by one adjoint run, checked by a dot-product test.
::::

::::{solution} course-numerical-methods-build-26
:class: dropdown
The adjoint. $M_{0\to t}$ is the QG model from day 0 to $t$ and $H_t$ samples it on that day's tracks.

```python
# Shapes: N_y × N_x initial ψ; N_t track points over 10 days

# 𝒥(ψ₀) = ½ Σ_t ‖y_t − H_t M_{0→t}(ψ₀)‖² / σ²; ∇𝒥 by one VJP   [m⁻² s]
def misfit(psi0):
    states = qg_trajectory(psi0, days=10)
    return 0.5 * jnp.sum((track_ssh - observe_tracks(states)) ** 2) / 0.03**2


gradient = jax.grad(misfit)(psi_background)

# dot-product test of the tangent and adjoint models   [–]
_, tangent = jax.jvp(observe_traj, (psi_background,), (probe_psi,))
_, adjoint = jax.vjp(observe_traj, psi_background)
gap = jnp.vdot(tangent, probe_obs) - jnp.vdot(probe_psi, adjoint(probe_obs)[0])
```
::::

(course-numerical-methods-ch27)=
### 27 · Variational data assimilation

**Core** · the state as the minimiser of a cost · stages 6 · Invert

Blend a forecast and observations by finding the state that disagrees least with both, each weighted by how much you trust it.

Builds on
: [7 · Random fields and covariance modelling](#course-numerical-methods-ch7); [25 · Optimisation](#course-numerical-methods-ch25); [26 · Adjoints and calculus of variations](#course-numerical-methods-ch26)

Concepts
: optimal interpolation; 3D-Var; strong- and weak-constraint 4D-Var; background and observation covariances; incremental minimisation.

Trade-offs
: 4D-Var uses the dynamics and needs an adjoint; 3D-Var is cheaper and ignores time in the window.

Geoscience
: 4D-Var of SSH over a 10-day window from nadir tracks, against the 2020a SSH mapping data challenge's nature run.

ML
: Learned DA (4DVarNet) amortizes this minimisation.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: JAX, optax.

In GeoStack
: vardax (OI, 3D-Var, 4D-Var, FourDVarNet).

Maths for Earth Scientists
: [15 · Randomness, Hazard and Space](#course-maths-m15)

Operators
: [14 · Inverse operators](#course-operators-ch14); [15 · Optimisation as an operator](#course-operators-ch15)

Scientific ML
: [8 · Estimation](#course-scientific-ml-ch8); [10 · Bilevel](#course-scientific-ml-ch10)

Algorithms
: [20 · Optimisation](#course-algorithms-ch20)

Across scales
: Incremental 4D-Var at coarse resolution scales to the basin.
:::

:::{caution} Pitfall
Background covariances that are wrong and never tuned.
:::

::::{exercise} Build
:label: course-numerical-methods-build-27
:nonumber:
Map SSH by 4D-Var over a 10-day window, scored against the nature run.
::::

::::{solution} course-numerical-methods-build-27
:class: dropdown
4D-Var in a square-root (control-variable) form: $\psi_0 = \psi_b + B^{1/2}\chi$.

```python
# Shapes: N_y × N_x control; 10-day window of nadir tracks

# 𝒥(ψ₀) = ½ ‖ψ₀ − ψ_b‖²_{B⁻¹} + ½ Σ_t ‖y_t − H_t M_{0→t}(ψ₀)‖²_{R⁻¹}   [–]
def cost(control):
    psi0 = psi_background + sqrt_b(control)
    states = qg_trajectory(psi0, days=10)
    obs_term = jnp.sum((track_ssh - observe_tracks(states)) ** 2) / 0.03**2
    return 0.5 * jnp.sum(control**2) + 0.5 * obs_term


control = optx.minimise(cost, optx.BFGS(rtol=1e-5, atol=1e-5), y0=jnp.zeros(n)).value

# score against the nature run: RMSE of SSH   [m]
rmse = jnp.sqrt(jnp.mean((analysis_ssh(control) - nature_ssh) ** 2))
```
::::

(course-numerical-methods-ch28)=
### 28 · Sequential data assimilation

**Core** · the state step by step · stages 6 · Invert

Update your guess every time a new observation arrives, carrying the uncertainty forward between them.

Builds on
: [7 · Random fields and covariance modelling](#course-numerical-methods-ch7); [22 · Stochastic stepping](#course-numerical-methods-ch22)

Concepts
: the Kalman filter and smoother; extended and unscented filters; the ensemble Kalman filter, localisation and inflation; particle filters.

Trade-offs
: Kalman is exact for linear Gaussian models; ensembles handle nonlinearity with sampling error.

Geoscience
: An ensemble Kalman filter of QG members, localised, assimilating each day's tracks.

ML
: Deep state-space models are learned filters.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: gaussx, JAX.

In GeoStack
: filterax; pyrox-ssm; gaussx Kalman filters.

Maths for Earth Scientists
: [15 · Randomness, Hazard and Space](#course-maths-m15)

Operators
: [8 · Covariance and point processes](#course-operators-ch8); [14 · Inverse operators](#course-operators-ch14)

Scientific ML
: [5 · One Gaussian, four forms](#course-scientific-ml-ch5); [8 · Estimation](#course-scientific-ml-ch8); [11 · Inference](#course-scientific-ml-ch11)

Algorithms
: [12 · Recursions over time](#course-algorithms-ch12)

Across scales
: Ensemble filters scale with members, not state size.
:::

:::{caution} Pitfall
An ensemble too small without localisation.
:::

::::{exercise} Build
:label: course-numerical-methods-build-28
:nonumber:
Run a localised EnKF of QG members through a month of tracks.
::::

::::{solution} course-numerical-methods-build-28
:class: dropdown
A localised ensemble Kalman filter. $X_f$ are forecast members, $\varepsilon$ perturbed observation noise.

```python
# Shapes: M = 30 members; N state cells; N_o tracks per day

# EnKF update: X_a = X_f + K (y + ε − H X_f), K = P_f Hᵀ (H P_f Hᵀ + R)⁻¹, localised
def enkf_update(members, obs, key):
    anomalies = members - members.mean(0)
    hx = jax.vmap(observe_day)(members)
    hx_anom = hx - hx.mean(0)
    cov_xy = localisation * (anomalies.T @ hx_anom) / (members.shape[0] - 1)
    cov_yy = hx_anom.T @ hx_anom / (members.shape[0] - 1) + 0.03**2 * jnp.eye(obs.size)
    perturbed = obs + 0.03 * jax.random.normal(key, hx.shape)
    return members + jnp.linalg.solve(cov_yy, (perturbed - hx).T).T @ cov_xy.T
```
::::

(course-numerical-methods-ch29)=
### 29 · Forward UQ and sensitivity

*Elective* · propagate $\theta$'s uncertainty, rank what matters · stages 6 · Invert

Before inverting for a parameter, ask how much it matters. Push its uncertainty through the model and see which outputs move.

Builds on
: [4 · Quadrature](#course-numerical-methods-ch4); [6 · Probability](#course-numerical-methods-ch6)

Concepts
: Monte Carlo propagation; polynomial chaos; local and global sensitivity; Sobol indices; HSIC; emulators for UQ.

Trade-offs
: Monte Carlo is general and slow; polynomial chaos is fast for smooth models and few parameters.

Geoscience
: How much of the forecast error comes from $L_R$, drag and viscosity.

ML
: Sensitivity analysis is feature importance with a model behind it.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: SALib, `integrix.expect`.

In GeoStack
: `integrix.expect`; kernellib HSIC. Gap: Sobol indices, polynomial chaos.

Maths for Earth Scientists
: [15 · Randomness, Hazard and Space](#course-maths-m15)

Operators
: [8 · Covariance and point processes](#course-operators-ch8)

Scientific ML
: [13 · Probabilistic numerics](#course-scientific-ml-ch13)

Algorithms
: [22 · Monte Carlo](#course-algorithms-ch22)

Across scales
: Emulators make UQ affordable for expensive models.
:::

:::{caution} Pitfall
Local sensitivity used for a nonlinear model.
:::

::::{exercise} Build
:label: course-numerical-methods-build-29
:nonumber:
Rank $L_R$, drag and viscosity by their share of forecast error.
::::

::::{solution} course-numerical-methods-build-29
:class: dropdown
Forward UQ by Sobol indices over $L_R$, drag $r$ and viscosity $\nu$.

```python
# Shapes: S = 2,000 Saltelli samples of θ = (L_R, r, ν)

# forecast error e(θ) = RMSE(η_forecast(θ), η_nature) at 10 days   [m]
# (S, 3) → (S,)
problem = {"num_vars": 3, "names": ["L_R", "drag", "viscosity"], "bounds": bounds}
theta = SALib.sample.saltelli.sample(problem, 256)
errors = np.array([forecast_rmse(*th) for th in theta])

# first-order Sobol indices Sᵢ = Var(𝔼[e | θᵢ]) / Var(e)   [–]
sobol = SALib.analyze.sobol.analyze(problem, errors)["S1"]
```
::::

(course-numerical-methods-ch30)=
### 30 · Calibration

**Core** · invert for $\theta$: point estimates and posteriors · stages 6 · Invert

Tune the model's knobs so it matches what was seen, and say how sure you are of each setting.

Builds on
: [25 · Optimisation](#course-numerical-methods-ch25); [29 · Forward UQ and sensitivity](#course-numerical-methods-ch29)

Concepts
: least-squares and likelihood calibration; Bayesian calibration with MCMC; model discrepancy; emulator-based calibration; identifiability.

Trade-offs
: Point estimates are cheap and hide uncertainty; posteriors are honest and cost samples.

Geoscience
: $L_R$ and bottom drag calibrated against along-track SSH by MCMC, with a discrepancy term.

ML
: Hyperparameter fitting is calibration; simulation-based inference calibrates simulators.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: NumPyro, optimistix.

In GeoStack
: argminax; pyrox; `gauss_flows`.

Maths for Earth Scientists
: [15 · Randomness, Hazard and Space](#course-maths-m15); [8 · Measurement and Error](#course-maths-m8)

Operators
: [14 · Inverse operators](#course-operators-ch14); [15 · Optimisation as an operator](#course-operators-ch15)

Scientific ML
: [9 · Learning](#course-scientific-ml-ch9); [11 · Inference](#course-scientific-ml-ch11); [12 · Amortized inference](#course-scientific-ml-ch12)

Algorithms
: [20 · Optimisation](#course-algorithms-ch20); [22 · Monte Carlo](#course-algorithms-ch22)

Across scales
: Calibration scales with simulator cost.
:::

:::{caution} Pitfall
A calibration that absorbs model error into the parameter.
:::

::::{exercise} Build
:label: course-numerical-methods-build-30
:nonumber:
Calibrate $L_R$ and drag against along-track SSH by MCMC, with a discrepancy term.
::::

::::{solution} course-numerical-methods-build-30
:class: dropdown
Bayesian calibration with a discrepancy $\delta$.

```python
# Shapes: N_t along-track points; θ = (L_R, r, σ_δ)

# y = H M(θ) + δ + ε,  δ ~ 𝒩(0, σ_δ²)   [m]
def calibration_model(track_ssh):
    radius = numpyro.sample("L_R", dist.LogNormal(jnp.log(30e3), 0.3))
    drag = numpyro.sample("r", dist.LogNormal(jnp.log(1e-7), 0.5))
    disc_sd = numpyro.sample("sigma_delta", dist.HalfNormal(0.05))
    predicted = observe_tracks(qg_trajectory(psi0, radius=radius, drag=drag))
    scale = jnp.sqrt(0.03**2 + disc_sd**2)
    numpyro.sample("y", dist.Normal(predicted, scale), obs=track_ssh)


mcmc = MCMC(NUTS(calibration_model), num_warmup=300, num_samples=600)
mcmc.run(key, track_ssh)
```
::::

(course-numerical-methods-nofit)=
## Where it doesn't fit

- **Finite elements have no home (chapter 15).** meshax as drawn is an unstructured finite-volume cell (ICON, MPAS), not FE. None of the five applications needs FE; ice-sheet and solid-earth models would. Proposed: say on the layer map that FE is out of scope, and revisit if such a model joins GeoModels.
- **Probabilistic numerics is mostly missing.** Of the six chapters with a counterpart, two have one today: GP interpolation (pyrox-gp) and the Laplace posterior (argminax). ODE filters have every piece in gaussx but no solver; BayesCG, Bayesian quadrature, probabilistic stencils and Bayesian optimisation have no home. Proposed in [geostack#353](https://github.com/jejjohnson/geostack/pull/353), each beside its classical method.

The equations, code and placement of every piece, with each gap and its proposal, are in the doc [*GeoStack numerical methods*](#lens-numerical-methods); the applications have [their own page](#app-application-stack).

(course-numerical-methods-paths)=
## Connections and paths

What each chapter builds on; nothing depends on a later chapter. The first route is the core course; the others serve particular readers.

Core course
: The core chapters in order. [1](#course-numerical-methods-ch1) → [2](#course-numerical-methods-ch2) → [3](#course-numerical-methods-ch3) → [4](#course-numerical-methods-ch4) → [5](#course-numerical-methods-ch5) → [6](#course-numerical-methods-ch6) → [7](#course-numerical-methods-ch7) → [8](#course-numerical-methods-ch8) → [9](#course-numerical-methods-ch9) → [10](#course-numerical-methods-ch10) → [11](#course-numerical-methods-ch11) → [12](#course-numerical-methods-ch12) → [13](#course-numerical-methods-ch13) → [14](#course-numerical-methods-ch14) → [16](#course-numerical-methods-ch16) → [18](#course-numerical-methods-ch18) → [20](#course-numerical-methods-ch20) → [21](#course-numerical-methods-ch21) → [23](#course-numerical-methods-ch23) → [24](#course-numerical-methods-ch24) → [25](#course-numerical-methods-ch25) → [26](#course-numerical-methods-ch26) → [27](#course-numerical-methods-ch27) → [28](#course-numerical-methods-ch28) → [30](#course-numerical-methods-ch30)

Ocean and atmosphere modelling
: From the equation to a verified model. [1](#course-numerical-methods-ch1) → [2](#course-numerical-methods-ch2) → [8](#course-numerical-methods-ch8) → [9](#course-numerical-methods-ch9) → [10](#course-numerical-methods-ch10) → [11](#course-numerical-methods-ch11) → [12](#course-numerical-methods-ch12) → [13](#course-numerical-methods-ch13) → [20](#course-numerical-methods-ch20) → [21](#course-numerical-methods-ch21) → [23](#course-numerical-methods-ch23) → [24](#course-numerical-methods-ch24)

Data assimilation
: Foundations, stepping and Part VI. [2](#course-numerical-methods-ch2) → [6](#course-numerical-methods-ch6) → [7](#course-numerical-methods-ch7) → [20](#course-numerical-methods-ch20) → [22](#course-numerical-methods-ch22) → [25](#course-numerical-methods-ch25) → [26](#course-numerical-methods-ch26) → [27](#course-numerical-methods-ch27) → [28](#course-numerical-methods-ch28)

Remote-sensing retrievals
: The spectral axis and the inverse. [1](#course-numerical-methods-ch1) → [2](#course-numerical-methods-ch2) → [4](#course-numerical-methods-ch4) → [5](#course-numerical-methods-ch5) → [6](#course-numerical-methods-ch6) → [17](#course-numerical-methods-ch17) → [25](#course-numerical-methods-ch25) → [26](#course-numerical-methods-ch26) → [30](#course-numerical-methods-ch30)

:::{table} What each chapter builds on and what builds on it.
:label: tbl-course-numerical-methods-dependencies
| Chapter | Builds on | Feeds |
| --- | --- | --- |
| [1 · Calculus, autodiff, changes of variables](#course-numerical-methods-ch1) | — | 2, 3, 4, 8, 12, 25, 26 |
| [2 · Linear algebra](#course-numerical-methods-ch2) | 1 | 3, 6, 23, 25 |
| [3 · Approximation and interpolation](#course-numerical-methods-ch3) | 1, 2 | 5, 7, 15 |
| [4 · Quadrature](#course-numerical-methods-ch4) | 1 | 5, 15, 17, 29 |
| [5 · Transforms](#course-numerical-methods-ch5) | 3, 4 | 14, 17, 19 |
| [6 · Probability](#course-numerical-methods-ch6) | 2 | 7, 16, 22, 29 |
| [7 · Random fields and covariance modelling](#course-numerical-methods-ch7) | 3, 6 | 27, 28 |
| [8 · Equations and terms](#course-numerical-methods-ch8) | 1 | 9, 10 |
| [9 · Variables, scales and constraints](#course-numerical-methods-ch9) | 8 | — |
| [10 · Points, structure and groups](#course-numerical-methods-ch10) | 8 | 11, 16, 18 |
| [11 · Fields on a geometry](#course-numerical-methods-ch11) | 10 | 12, 13, 14, 15 |
| [12 · Finite differences](#course-numerical-methods-ch12) | 1, 11 | 13, 20, 23, 24 |
| [13 · Finite volumes](#course-numerical-methods-ch13) | 11, 12 | 20, 23, 24 |
| [14 · Spectral methods](#course-numerical-methods-ch14) | 5, 11 | — |
| [15 · Finite elements](#course-numerical-methods-ch15) | 3, 4, 11 | — |
| [16 · Particles](#course-numerical-methods-ch16) | 6, 10 | — |
| [17 · Spectral, angular and size coordinates](#course-numerical-methods-ch17) | 4, 5 | — |
| [18 · Sampling, calendars and windows](#course-numerical-methods-ch18) | 10 | 19 |
| [19 · Frequency](#course-numerical-methods-ch19) | 5, 18 | — |
| [20 · Steppers and stability](#course-numerical-methods-ch20) | 12, 13 | 21, 22, 24, 26 |
| [21 · Splitting, multirate and semi-Lagrangian](#course-numerical-methods-ch21) | 20 | — |
| [22 · Stochastic stepping](#course-numerical-methods-ch22) | 6, 20 | 28 |
| [23 · Elliptic and implicit solves](#course-numerical-methods-ch23) | 2, 12, 13 | — |
| [24 · Verification](#course-numerical-methods-ch24) | 12, 13, 20 | — |
| [25 · Optimisation](#course-numerical-methods-ch25) | 1, 2 | 26, 27, 30 |
| [26 · Adjoints and calculus of variations](#course-numerical-methods-ch26) | 1, 20, 25 | 27 |
| [27 · Variational data assimilation](#course-numerical-methods-ch27) | 7, 25, 26 | — |
| [28 · Sequential data assimilation](#course-numerical-methods-ch28) | 7, 22 | — |
| [29 · Forward UQ and sensitivity](#course-numerical-methods-ch29) | 4, 6 | 30 |
| [30 · Calibration](#course-numerical-methods-ch30) | 25, 29 | — |
:::

(course-numerical-methods-boundary)=
## Where this course stops and the others start

This course owns discretisation, stepping, solving and classical estimation. The operators course owns the objects; scientific ML owns learning.

:::{table} Where this course stops and the others start.
:label: tbl-course-numerical-methods-boundary
| Course | It covers | This course covers |
| --- | --- | --- |
| **Maths for Earth Scientists** | calculus, linear algebra, ODEs and PDEs as mathematics | their discretisation and solution |
| **Operators** | what each operator is: properties, adjoints, composition | how it is discretised, stepped and solved |
| **Mathematical modelling** | which model to build and how to referee it | how to compute it |
| **Scientific ML** | learning, amortized inference, validation and calibration | classical estimation (Part VI) |
| **Algorithms** | cost and data structures of each method | the method and its accuracy |
:::

(course-numerical-methods-capstone)=
## Capstone: a verified QG model, run backwards

Your {term}`capstone` is this course's row in the [ocean-surface campaign](#campaign-ocean-surface): six pieces, one per phase, from what each sensor sees to a reanalysis, region by region, each built on the phase before. The project below is where the row ends up. The course also has a row in the methane {term}`campaign`(#campaign-methane) and the [land-extremes campaign](#campaign-land-extremes).

::::{exercise} a verified QG model, run backwards
:label: course-numerical-methods-capstone-project
:nonumber:
Build a QG model of the Gulf Stream you can trust, then run it backwards against altimetry and calibrate its two free parameters. It is this course's cell in the [capstone bank](#course-capstone-bank) (card ocn.ssh.forecast); the bank has a project in each other application too.

- **The equation.** QG potential vorticity with forcing, drag and hyperviscosity, scaled for the Gulf Stream (8, 9), on a C grid at half the deformation radius (10, 11).
- **Discretised.** The Arakawa Jacobian and a flux-form PV scheme, checked against a spectral model (12–14), with vertical modes for the deformation radius (17).
- **Stepped and verified.** RK3 within CFL and IMEX past it (20, 21); PV inverted every step (23); verified against exact Rossby waves at its observed order, conserving energy and enstrophy (24).
- **Backwards.** SSH mapped by 4D-Var through the adjoint (26, 27) and by a localised EnKF (28), scored against the 2020a nature run.
- **Calibrated.** The deformation radius and bottom drag calibrated against along-track SSH with a discrepancy term (30).

Deliverable: a convergence plot at the scheme's order, energy and enstrophy conserved to round-off, a 4D-Var SSH map scored against the nature run, and calibrated $L_R$ and drag. Data: the 2020a SSH mapping data challenge, CMEMS DUACS and along-track altimetry.
::::

(course-numerical-methods-further-reading)=
## Further reading in GeoStack

- **The docs:** the [data-engineering lens](#lens-data-engineering), the [five lenses](#lens-five-lenses) and the [application stack](#app-application-stack).
- **The whole set:** [Maths for Earth Scientists](#course-maths), [geospatial foundations](#course-geospatial), [operators](#course-operators), **numerical methods**, [mathematical modelling](#course-modelling), [scientific ML](#course-scientific-ml), [data structures](#course-data-structures), [algorithms](#course-algorithms), [databases](#course-databases), [orchestration](#course-orchestration), [engineering](#course-engineering), [visualisation & communication](#course-visualisation) and [geo-apps & serving](#course-geo-apps); all of them on the [course overview](#course-hub).

:::{admonition} Sources and status
:class: dropdown
From the artifact "Numerical methods: the forward model, built and run backwards", draft of 5 December 2026, converted on 8 December 2026.
Every section, chapter, table and sketch of the artifact is here, in the artifact's order; the chapter cards' fields keep their wording.
Changed in conversion: the stage track and chapter chips became text and cross-references; the running-example scene became an SVG file with its own light and dark colours, its maths labels set as SVG text; "How to read a chapter card" describes this page's layout; the build steps became exercises and their sketches folded solutions.
Not linked, because their pages are not on this site yet: nothing.
The sketches' library calls are unchecked against any version and nothing in them was run, as the artifact says.
:::
