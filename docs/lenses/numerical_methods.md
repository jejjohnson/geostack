---
title: "Numerical methods"
subtitle: "GeoStack · lens 2 of 5 · 1 December 2026"
short_title: "2 · Numerical methods"
description: "A curriculum in three parts and thirty chapters, read as primitives, then the forward model, then the forward model run backwards. Its starting point is Xin-She Yang's Mathematical Modelling for Earth Sciences, resplit for this stack: inverse problems become a part of their own, random fields join the foundations, and discretisation splits into the equation, geometry, space, other coordinates, tim"
label: "lens-numerical-methods"
date: "2026-12-01"
---

+++ {"part": "abstract"}

A curriculum in three parts and thirty chapters, read as primitives, then the forward model, then the forward model run backwards. Its starting point is Xin-She Yang's *Mathematical Modelling for Earth Sciences*, resplit for this stack: inverse problems become a part of their own, random fields join the foundations, and discretisation splits into the equation, geometry, space, other coordinates, time, stepping, and solve-and-verify. The applications have [their own page](#app-application-stack).

+++

<div class="gs-legend" aria-label="Shelves">
<div><span class="gs-chip gs-describe"></span><span class="gs-k gs-describe">describe</span><span class="gs-who">mathax</span></div>
<div><span class="gs-chip gs-fit"></span><span class="gs-k gs-fit">fit</span><span class="gs-who">inferax, pyrox</span></div>
<div><span class="gs-chip gs-physics"></span><span class="gs-k gs-physics">physics</span><span class="gs-who">GeoNumerics</span></div>
<div><span class="gs-chip gs-data"></span><span class="gs-k gs-data">data</span><span class="gs-who">GeoStack (geotoolz)</span></div>
<div><span class="gs-chip gs-assemble"></span><span class="gs-k gs-assemble">assemble</span><span class="gs-who">GeoModels</span></div>
<div><span class="gs-chip gs-orch"></span><span class="gs-k gs-orch">orchestrate</span><span class="gs-who">pipekit</span></div>
<div><span class="gs-chip gs-chip-dash"></span><span class="gs-who">dashed, numbered: off the shelf the lens expects, or no library yet</span></div>
<div><span class="gs-badge gs-badge-d">D</span><span class="gs-who">handed to the data-engineering lens</span></div>
<div><span class="gs-badge gs-badge-p">P</span><span class="gs-who">has a probabilistic-numerics counterpart</span></div>
</div>

(fig-lens-numerical-methods-2)=
::::::{div}
:class: gs-figure

:::::{div}
:class: gs-flow gs-nm-flow

:::{div}
:class: gs-flow-title
I · Foundations
:::

::::{div}
:class: gs-nm-grid

:::{div}
:class: gs-step gs-step-describe
<span class="gs-name">Calculus, autodiff</span><span class="gs-tags"><span class="gs-lvl">1</span></span><span class="gs-q">changes of variables</span><span class="gs-libs">jax · functax</span><span class="gs-libs">diffops · geometry</span>
:::

:::{div}
:class: gs-step gs-step-describe
<span class="gs-name">Linear algebra</span><span class="gs-tags"><span class="gs-badge gs-badge-p">P</span><span class="gs-lvl">2</span></span><span class="gs-libs">gaussx</span><span class="gs-libs">lineax (inh.)</span>
:::

:::{div}
:class: gs-step gs-step-describe
<span class="gs-name">Approximation</span><span class="gs-tags"><span class="gs-badge gs-badge-p">P</span><span class="gs-lvl">3</span></span><span class="gs-libs">functax</span><span class="gs-libs">kernellib</span>
:::

:::{div}
:class: gs-step gs-step-describe
<span class="gs-name">Quadrature</span><span class="gs-tags"><span class="gs-badge gs-badge-p">P</span><span class="gs-lvl">4</span></span><span class="gs-libs">functax</span><span class="gs-libs">integrix</span>
:::

:::{div}
:class: gs-step gs-step-describe
<span class="gs-name">Transforms</span><span class="gs-tags"><span class="gs-lvl">5</span></span><span class="gs-libs">functax</span><span class="gs-libs">Chebyshev, SHT</span>
:::

:::{div}
:class: gs-step gs-step-fit
<span class="gs-name">Probability</span><span class="gs-tags"><span class="gs-lvl">6</span></span><span class="gs-libs">pyrox-gauss</span><span class="gs-libs">gaussx</span>
:::

:::{div}
:class: gs-step gs-step-fit gs-wide
<span class="gs-name">Random fields</span><span class="gs-tags"><span class="gs-lvl">7</span></span><span class="gs-q">over space, time, parameters, features</span><span class="gs-libs">kernellib · pyrox-gp · pyrox-lgm</span>
:::
::::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-flow-title
II · Discretisation
:::

:::{div}
:class: gs-flow-title gs-nm-sub
A · The equation
:::

::::{div}
:class: gs-nm-grid

:::{div}
:class: gs-step gs-step-physics gs-wide
<span class="gs-name">Equations and terms</span><span class="gs-tags"><span class="gs-lvl">8</span></span><span class="gs-q">advection, diffusion, waves, sources</span><span class="gs-libs">gridax operators · geophysix</span>
:::

:::{div}
:class: gs-step gs-step-physics gs-wide
<span class="gs-name">Variables, scales, constraints</span><span class="gs-tags"><span class="gs-lvl">9</span></span><span class="gs-q">units, positivity, balance, change of variables</span><span class="gs-libs">geophysix EOS · gauss_flows warping</span>
:::
::::

:::{div}
:class: gs-flow-title gs-nm-sub
B · Geometry
:::

::::{div}
:class: gs-nm-grid

:::{div}
:class: gs-step gs-step-physics
<span class="gs-name">Points, structure</span><span class="gs-tags"><span class="gs-lvl">10</span></span><span class="gs-q">levels and groups</span><span class="gs-libs">GeoPoints · GeoSwath</span><span class="gs-libs">graphs · gridax</span>
:::

:::{div}
:class: gs-step gs-step-physics
<span class="gs-name">Fields</span><span class="gs-tags"><span class="gs-lvl">11</span></span><span class="gs-q">where values live</span><span class="gs-libs">gridax C, A grids</span><span class="gs-libs">tangent bases</span>
:::
::::

:::{div}
:class: gs-flow-title gs-nm-sub
C · Space
:::

::::{div}
:class: gs-nm-grid

:::{div}
:class: gs-step gs-step-physics
<span class="gs-name">Finite diff.</span><span class="gs-tags"><span class="gs-badge gs-badge-p">P</span><span class="gs-lvl">12</span></span><span class="gs-q">point values</span><span class="gs-libs">gridax Difference</span>
:::

:::{div}
:class: gs-step gs-step-physics
<span class="gs-name">Finite volumes</span><span class="gs-tags"><span class="gs-lvl">13</span></span><span class="gs-q">cell averages, fluxes</span><span class="gs-libs">gridax.schemes</span>
:::

:::{div}
:class: gs-step gs-step-physics
<span class="gs-name">Spectral</span><span class="gs-tags"><span class="gs-lvl">14</span></span><span class="gs-q">modes</span><span class="gs-libs">spectraldiffx</span>
:::

:::{div}
:class: gs-step gs-step-plain gs-step-dashed
<span class="gs-name">FE</span><span class="gs-tags"><span class="gs-lvl">15</span><span class="gs-badge gs-nm-flag">1</span></span><span class="gs-q">weak form</span><span class="gs-libs">no home</span>
:::

:::{div}
:class: gs-step gs-step-physics gs-wide
<span class="gs-name">Particles</span><span class="gs-tags"><span class="gs-lvl">16</span></span><span class="gs-q">moving points, Lagrangian</span><span class="gs-libs">tracerax</span>
:::
::::

:::{div}
:class: gs-flow-title gs-nm-sub
D · Other coordinates
:::

::::{div}
:class: gs-nm-grid

:::{div}
:class: gs-step gs-step-physics gs-wide
<span class="gs-name">Spectral, angular, size</span><span class="gs-tags"><span class="gs-lvl">17</span></span>{span .gs-q}`wavenumber $\nu$, direction $\gvect{\Omega}$, particle size`<span class="gs-libs">radtrax tables · radiomax response</span><span class="gs-libs">angle and size: no home</span>
:::
::::

:::{div}
:class: gs-flow-title gs-nm-sub
E · Time
:::

::::{div}
:class: gs-nm-grid

:::{div}
:class: gs-step gs-step-describe
<span class="gs-name">Sampling</span><span class="gs-tags"><span class="gs-lvl">18</span></span><span class="gs-q">events, calendars</span><span class="gs-libs">pyrox_xtreme</span><span class="gs-libs">TemporalPatcher</span>
:::

:::{div}
:class: gs-step gs-step-describe
<span class="gs-name">Frequency</span><span class="gs-tags"><span class="gs-lvl">19</span></span><span class="gs-q">cycles, spectra, aliasing</span><span class="gs-libs">CyclicEncoder</span><span class="gs-libs">spectra: no home</span>
:::
::::

:::{div}
:class: gs-flow-title gs-nm-sub
F · Stepping
:::

::::{div}
:class: gs-nm-grid

:::{div}
:class: gs-step gs-step-describe
<span class="gs-name">Steppers</span><span class="gs-tags"><span class="gs-badge gs-badge-p">P</span><span class="gs-lvl">20</span></span><span class="gs-q">stability, CFL</span><span class="gs-libs">integrix.march</span><span class="gs-libs">diffrax (inh.)</span>
:::

:::{div}
:class: gs-step gs-step-describe
<span class="gs-name">Splitting</span><span class="gs-tags"><span class="gs-lvl">21</span></span><span class="gs-q">IMEX, split-explicit</span><span class="gs-libs">integrix.march</span>
:::

:::{div}
:class: gs-step gs-step-describe gs-wide
<span class="gs-name">Stochastic stepping</span><span class="gs-tags"><span class="gs-lvl">22</span></span><span class="gs-libs">diffrax SDEs (inh.) · gaussx linear SDEs</span>
:::
::::

:::{div}
:class: gs-flow-title gs-nm-sub
G · Solve and verify
:::

::::{div}
:class: gs-nm-grid

:::{div}
:class: gs-step gs-step-physics
<span class="gs-name">Elliptic solves</span><span class="gs-tags"><span class="gs-lvl">23</span></span><span class="gs-libs">gaussx: algorithm</span><span class="gs-libs">gridax: operator</span><span class="gs-libs">spectraldiffx: FFT</span>
:::

:::{div}
:class: gs-step gs-step-plain
<span class="gs-name">Verification</span><span class="gs-tags"><span class="gs-lvl">24</span></span><span class="gs-libs">sympy</span><span class="gs-libs">sympy2jax · test</span>
:::
::::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-flow-title
III · Inverse problems
:::

:::{div}
:class: gs-flow-title gs-nm-sub
A · Tools
:::

::::{div}
:class: gs-nm-grid

:::{div}
:class: gs-step gs-step-fit
<span class="gs-name">Optimisation</span><span class="gs-tags"><span class="gs-badge gs-badge-p">P</span><span class="gs-lvl">25</span></span><span class="gs-libs">argminax</span><span class="gs-libs">optimistix (inh.)</span>
:::

:::{div}
:class: gs-step gs-step-fit
<span class="gs-name">Adjoints</span><span class="gs-tags"><span class="gs-lvl">26</span></span><span class="gs-libs">integrix.adjoint</span><span class="gs-libs">diffrax · vardax</span>
:::
::::

:::{div}
:class: gs-flow-title gs-nm-sub
B · The state
:::

::::{div}
:class: gs-nm-grid

:::{div}
:class: gs-step gs-step-fit
<span class="gs-name">Variational DA</span><span class="gs-tags"><span class="gs-lvl">27</span></span><span class="gs-libs">vardax</span>
:::

:::{div}
:class: gs-step gs-step-fit
<span class="gs-name">Sequential DA</span><span class="gs-tags"><span class="gs-lvl">28</span></span><span class="gs-libs">filterax</span><span class="gs-libs">pyrox-ssm</span>
:::
::::

:::{div}
:class: gs-flow-title gs-nm-sub
C · The parameters
:::

::::{div}
:class: gs-nm-grid

:::{div}
:class: gs-step gs-step-fit
<span class="gs-name">Forward UQ</span><span class="gs-tags"><span class="gs-lvl">29</span></span><span class="gs-q">propagate, sensitivity</span><span class="gs-libs">integrix.expect</span><span class="gs-libs">kernellib hsic</span>
:::

:::{div}
:class: gs-step gs-step-fit
<span class="gs-name">Calibration</span><span class="gs-tags"><span class="gs-lvl">30</span></span>{span .gs-q}`invert for $\gvect{\theta}$`<span class="gs-libs">argminax · pyrox</span><span class="gs-libs">gauss_flows</span>
:::
::::
:::::

:::{div}
:class: gs-figcap
P marks a chapter with a probabilistic-numerics counterpart, after Hennig, Osborne and Kersting. Read top to bottom, the parts are the layers: foundations in mathax and the fit shelf, discretisation in GeoNumerics with integrix for time, inverse problems in inferax and pyrox. Letters mark the sub-parts.
:::
::::::

Each chapter in one line. The equations, the code and where each piece lives in the stack are in the doc *GeoStack numerical methods*, which also lists every gap with its proposal.

| Chapter | # | In short | Shelf |
|---|---|---|---|
| I · FOUNDATIONS |  |  |  |
| The operations every later chapter calls: differentiate and change variables, solve, approximate, integrate, transform, and describe uncertainty, each with one library that does it. After Part I no later chapter needs a new primitive. |  |  |  |
| Calculus, autodiff, changes of variables | 1 | The Jacobian of a change of variables, for derivatives, integrals, densities and vectors, applied by JVP and VJP without forming it. `jax`, `functax` | describe |
| Linear algebra | 2 | Solves and log-determinants from matrix–vector products and operator tags, never a grid. `gaussx`, `lineax`P gap BayesCG, proposed | describe |
| Approximation, interpolation | 3 | A function from finite data: a basis, an interpolant or a kernel. `functax`, `kernellib`P today GP interpolation | describe |
| Quadrature | 4 | An integral as a weighted sum; on a mapped domain each weight takes \|det 𝐉\|. `functax`, `integrix`P gap Bayesian quadrature, proposed | describe |
| Transforms | 5 | Coefficients in a global basis: Chebyshev, spherical harmonics, wavelets, the non-uniform FFT. `functax` | describe |
| Probability | 6 | Densities on linear operators, and how a density changes with its variables. `pyrox-gauss`, `gauss_flows` | fit |
| Random fields, covariance modelling | 7 | A random function over any index set: space, time, the sphere, graphs, parameters, features. `kernellib`, `pyrox-gp`, `pyrox-lgm` | fit |
| II · DISCRETISATION |  |  |  |
| Build the forward model: turn continuous physics into a finite computation that is stable, converges, and conserves what the physics conserves. The equation and its variables decide the method; space, the other coordinates (spectral, angle, size) and time are discretised separately (the method of lines); a solve and a check close the part. |  |  |  |
| A · The equation |  |  |  |
| Equations and terms | 8 | Advection, diffusion, waves and sources, and the boundary conditions each needs. `gridax`, `geophysix` | physics |
| Variables, scales, constraints | 9 | Scales that say which terms matter, the choice of variables, and the constraints a scheme keeps. `geophysix`gap units and dimensional analysis | physics |
| B · Geometry |  |  |  |
| Points, structure, groups | 10 | Points, meshes and structured grids, how much each says about neighbours, and how places are grouped. `geoarray`, `kernellib`, `gridax`gap the mesh level, curvilinear metrics, vertical coordinates | physics |
| Fields on a geometry | 11 | What lives on nodes, edges, faces and cells, and why grids are staggered. `gridax`, `functax`gap field locations on a mesh | physics |
| C · Space |  |  |  |
| Finite differences | 12 | Point values and stencils from Taylor series; needs a structured grid, or points for meshfree stencils. `gridax`P gap probabilistic stencils, proposed | physics |
| Finite volumes | 13 | Cell averages and face fluxes, conservative by construction; needs cells. `gridax` | physics |
| Spectral methods | 14 | Mode coefficients, so a derivative is a multiplication; needs a uniform or a special grid. `spectraldiffx` | physics |
| Finite elements | 15 | The weak form on a mesh. no home | gap ① |
| Particles | 16 | Moving points, with a random walk for diffusion; needs points only. `tracerax` | physics |
| D · Other coordinates |  |  |  |
| Spectral, angular, size | 17 | Quadrature and changes of variable along wavenumber, angle and particle size. `radtrax`, `radiomax`gap correlated-k, scattering, size | physics |
| E · Time |  |  |  |
| Sampling, calendars, windows | 18 | Events, regular steps and calendars, blocks and windows, and time's arrow. `pyrox-xtreme`, `pyrox-ssm`, `geopatcher` | describe |
| Frequency | 19 | Cycles, spectra and aliasing on the time axis. `geonnax`, `pyrox-ssm`gap spectral and tidal analysis, climatology | describe |
| F · Stepping |  |  |  |
| Steppers and stability | 20 | Advancing in time within a stability limit. `integrix.march`P pieces ODE filter, proposed | describe |
| Splitting, multirate, semi-Lagrangian | 21 | Different speeds, different steps: IMEX, split-explicit, semi-Lagrangian. `integrix.march` | describe |
| Stochastic stepping | 22 | Steps with a random increment; the bridge to Part III's filters. `gaussx`, `diffrax` | describe |
| G · Solve and verify |  |  |  |
| Elliptic and implicit solves | 23 | The operator the discretisation produces, and the structure a solver uses. `gaussx`, `gridax`, `spectraldiffx` | physics |
| Verification | 24 | Observed order, conservation and manufactured solutions. `sympy`, `sympy2jax` | test dep. |
| III · INVERSE PROBLEMS |  |  |  |
| Run the forward model backwards: from observations to the state and the parameters, with their uncertainty. The tools come first, then what is unknown; the parameters are propagated forward before they are inverted for. This part stops at classical estimation; learning is the [scientific-ML lens](#lens-scientific-ml). |  |  |  |
| A · Tools |  |  |  |
| Optimisation | 25 | Minimisers, Gauss–Newton, and the Laplace posterior at a minimum. `argminax`, `optimistix`P today Laplace; gap Bayesian optimisation, proposed | fit |
| Adjoints, calculus of variations | 26 | Gradients by running the model backwards, with checkpointing and implicit differentiation. `integrix.adjoint`, `pipekit-cycle` | fit |
| B · The state |  |  |  |
| Variational DA | 27 | The state as the minimiser of a cost: OI, 3D-Var, 4D-Var. `vardax` | fit |
| Sequential DA | 28 | The state step by step: Kalman and ensemble filters. `filterax`, `pyrox-ssm` | fit |
| C · The parameters |  |  |  |
| Forward UQ, sensitivity | 29 | Propagate θ's uncertainty through the model and rank which parameters matter. `integrix.expect`, `kernellib`gap Sobol indices, polynomial chaos | fit |
| Calibration | 30 | Invert for θ: point estimates and posteriors. `argminax`, `pyrox`, `gauss_flows` | fit |

(lens-numerical-methods-numerical)=
### What the structure settles

- **Optimisation belongs in inferax.** With an inverse-problems part, argminax and optimistix sit beside data assimilation and calibration, where a reader of this lens looks for them.
- **Random fields, not spatial statistics.** Geostatistics is the spatial case (variograms, kriging), but the same object, a random function with a covariance, indexes time (state-space GPs), the sphere and graphs, parameters (emulators) and learned features. Naming the chapter by the object keeps one chapter for all of them, and is why the fit shelf appears in this lens as well as in scientific ML.
- **Time gets as much room as space.** Steppers, splitting and stochastic stepping are three chapters, and integrix already has a name for each: SSP and multistep schemes, IMEX and split-explicit, semi-Lagrangian. Only nonlinear SDE stepping is inherited from diffrax.
- **The quantity gets its own chapters.** Space and time are only two of a field's index sets, and its values have structure of their own: chapter 9 is the values (scales, variables, constraints), chapter 17 the other coordinates (spectral, angle, size), chapter 29 the parameters as a coordinate. Spectral and the quantity matter today, since the remote-sensing app runs on the spectral axis; angle and size arrive with scattering.
- **Solvers split at the grid.** A solver that needs only matrix–vector products and operator tags is linear algebra (chapter 2, gaussx); one that needs the grid or the boundary conditions belongs to the discretisation (chapter 23, gridax and spectraldiffx), which hands its operators to gaussx. The duplicate multigrid and capacitance solvers break this rule: the algorithm belongs in gaussx, and gridax should keep only the hierarchy it builds.
- **Space is ordered by the unknown.** Point values (finite differences), cell averages (finite volumes, which are discontinuous Galerkin of order zero), mode or basis coefficients (spectral, finite elements), moving points (particles). FD and FV share stencils on a uniform grid at second order, which is why they are often taught as one, but FV is the conservative, integral form. gridax is mostly FV that looks like FD, as C-grid ocean models are.
- **Analytic solutions are verification.** sympy's exact and manufactured solutions exist to check a discretisation, so they close Part II instead of sitting in the foundations.
- **Structure decides the method.** Each method in space needs a minimum structure: kernels, meshfree stencils and particles need only points; finite volumes and finite elements need cells; fixed stencils need a structured grid, and the FFT a uniform periodic one. Forgetting structure is free; adding it is regridding, and costs error. Time has the same levels, plus an arrow (chapter 18).
- **Probabilistic numerics is a column, not a chapter.** Each method marked P is its chapter's classical method with a prior: the same evaluations, conditioned rather than combined with fixed weights, so the answer carries its own error. Solving (2), integrating (4), differentiating (12), stepping (20) and optimising (25) each get one beside the classical method, and integration and differentiation are one conditioning with a different operator, an integral or a derivative.
- **The parts are the layers.** Foundations are Core, discretisation GeoNumerics, inverse problems inferax and pyrox. The applications that compose them are on [their own page](#app-application-stack).

(lens-numerical-methods-where-it-doesnt-fit)=
### Where it doesn't fit

- **[1]** **Finite elements have no home.** meshax as drawn is an unstructured finite-volume cell (ICON, MPAS), not FE. Yang needs FE for elasticity and porous flow; none of your five applications does. Ice-sheet models (ISSM, Elmer/Ice) would. **Proposed:** Say on the layer map that FE is out of scope, and revisit if a solid-earth or ice model joins GeoModels.
- **[2]** **Probabilistic numerics is mostly missing.** Of the six chapters with a probabilistic counterpart, two have one today: GP interpolation (pyrox-gp) and the Laplace posterior at a minimum (argminax). ODE filters have every piece in gaussx but nothing that joins them into a solver. Probabilistic linear solvers, Bayesian quadrature, probabilistic finite differences and Bayesian optimisation have no home. **Proposed:** [geostack#353](https://github.com/jejjohnson/geostack/pull/353) puts each beside its classical method, with no tier change: BayesCG in gaussx, Bayesian quadrature in integrix.expect, the ODE filter in integrix.march, Bayesian optimisation in argminax, probabilistic stencils in gridax.stencils. Quadrature and finite differences share one conditioning, through gaussx's `conditional`. Probabilistic PDE solvers and the method of lines (probabilistic stencils in space under the ODE filter in time) wait for a model that needs them.

(lens-numerical-methods-quadrivium)=
## Quadrivium: what a quantity is indexed by

The quadrivium, the medieval arts of number, as a mental model for the chapters rather than new names: a quantity alone, then with space, with time, and with both. The trivium half of the same picture, which groups the lenses, is on the [hub](#lens-five-lenses).

(fig-lens-numerical-methods-3)=
::::{div}
:class: gs-figure

<div class="gs-flow gs-nm-flow" aria-label="The quadrivium as a map of the chapters">
<div class="gs-flow-title">Quadrivium · the arts of number</div>
<div class="gs-step gs-step-describe"><span class="gs-name">Arithmetic</span><span class="gs-q">quantity alone</span><span class="gs-libs">ch. 1, 2, 4, 6, 9</span></div>
<div class="gs-split"><span class="gs-split-l"></span><span class="gs-split-r"></span></div>
<div class="gs-pair">
<div class="gs-step gs-step-physics"><span class="gs-name">Geometry</span><span class="gs-q">× space</span><span class="gs-libs">ch. 7, 10–16, 23</span></div>
<div class="gs-step gs-step-physics"><span class="gs-name">Music</span><span class="gs-q">× time</span><span class="gs-libs">ch. 5, 7, 17–22</span></div>
</div>
<div class="gs-join"><span class="gs-nm-head"></span></div>
<div class="gs-step gs-step-fit"><span class="gs-name">Astronomy</span><span class="gs-q">× space × time</span><span class="gs-libs">Part II joined · Part III, 25–30</span></div>
</div>

:::{div}
:class: gs-figcap
The fork and merge are the dimensional reading: geometry and music each add one axis to arithmetic, and astronomy needs both. Boethius cut it another way, discrete or continuous by at rest or in motion; the two readings agree on geometry and astronomy, and he placed music as number in ratio rather than in time. Frequency (chapter 19) is both readings at once: the tidal constituents are ratios of astronomical periods, which is where music hands over to astronomy.
:::
::::

| Index | Classical | Carrier | Chapters | Example |
|---|---|---|---|---|
| **Quantity alone** | **Arithmetic**: number in itself | a plain array, or a `DimArray` with no georeference | 1 Calculus · 2 Linear algebra · 4 Quadrature · 6 Probability · 9 Variables, scales, constraints | a constant (`geophysix`), a parameter θ, an emission rate, a column total |
| **× space** | **Geometry**: number at rest in space | `GeoArray`, `GeoSwath`; a `CField` at one time | 7 Random fields over space · 10 Grids · 11–15 space discretisation · 20 Elliptic solves | bathymetry, a methane enhancement map, a steady streamfunction |
| **× time** | **Music**: number in time | a time series: `GeoPoints`, a `DimArray` with a time dim | 5 Transforms · 7 Random fields over time · 16 the spectral axis, frequency in the literal sense · 17–19 time stepping | tidal constituents (harmonic analysis, music in the literal sense), a flux-tower record, an ENSO index |
| **× space × time** | **Astronomy**: number in motion | a `CField` state that evolves; an xarray cube at L3 and L4 | Part II joined by the method of lines · Part III, 22–27 | an ocean state through an assimilation window; Gauss recovering the orbit of Ceres in 1801, the problem least squares was invented for |

(lens-numerical-methods-reading-it)=
### Reading it

- **The examples are datasets, not disciplines.** A discipline spans axes: seismology is waves in space and time, stratigraphy reads depth as time. A dataset has one index set, so it sits in one row.
- **Random fields sit in two rows.** Chapter 7 is one object over any index set, so it is geometry over space and music over time; over space and time together it is the prior of data assimilation.
- **Astronomy is where Part III began.** Least squares was invented to fit an orbit to a few observations, the first inverse problem; data assimilation is its descendant.

:::{admonition} Sources and status
:class: dropdown
Shelves as on the [Layer Map](../design/stack_layer_map.md) (geostack PR #331). "Inherited" marks libraries the stack uses but does not contribute to. meshax is a placeholder with no code yet. The curriculum takes X.-S. Yang, *Mathematical Modelling for Earth Sciences* (Dunedin Academic Press, 2008), as its starting point, with P. Hennig, M. A. Osborne and H. P. Kersting, *Probabilistic Numerics* (Cambridge University Press, 2022) for its probabilistic counterparts.
:::
