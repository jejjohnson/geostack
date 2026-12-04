---
title: "Mathematical modelling"
subtitle: "GeoStack · lens 3 of 5 · 1 December 2026"
short_title: "3 · Mathematical modelling"
description: "The modelling cycle: two tracks meet at compare. A random misfit runs the inner loop, which re-estimates the state and the parameters. A systematic one runs the outer loop, which revises the model's hypotheses one rung at a time, or the observing system."
label: "lens-mathematical-modelling"
date: "2026-12-01"
---

+++ {"part": "abstract"}

The modelling cycle: two tracks meet at compare. A random misfit runs the inner loop, which re-estimates the state and the parameters. A systematic one runs the outer loop, which revises the model's hypotheses one rung at a time, or the observing system. Below it, the six-step cycle takes a model from simple to fast, and the hypothesis ladder, after Hoshin Gupta, says what the outer loop revises and how to tell which rung a misfit points at.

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

(fig-lens-mathematical-modelling-2)=
::::{div}
:class: gs-figure

<div style="overflow-x:auto">
<div class="gs-flow gs-flow-levels gs-railed gs-mm-cycle">
<div><div class="gs-step gs-step-plain"><span class="gs-name">Real-world system</span></div></div>
<div class="gs-split gs-split-arms"><span class="gs-split-l"></span><span class="gs-split-r"></span><span class="gs-arm-lab gs-arm-lab-l">modelling</span><span class="gs-arm-lab gs-arm-lab-r">observing</span><span class="gs-rail gs-rail-dash" style="right:-22px;top:12px;bottom:0"></span><span class="gs-stub gs-stub-dash gs-stub-hl" style="left:calc(75% + 4px);right:-22px;top:12px"></span></div>
<div class="gs-pair"><div class="gs-step gs-step-physics"><span class="gs-name">Equations</span><span class="gs-q">physical terms</span><span class="gs-libs">geophysix</span></div><div class="gs-step gs-step-data"><span class="gs-name">Measurements</span><span class="gs-tags"><span class="gs-badge gs-badge-d">D</span></span><span class="gs-q">read products</span><span class="gs-libs">geoproducts</span><span class="gs-libs">geocatalog</span></div><span class="gs-rail gs-rail-dash" style="right:-22px;top:0;bottom:0"></span></div>
<div class="gs-pair"><div class="gs-arrow"></div><div class="gs-arrow"></div><span class="gs-rail gs-rail-dash" style="right:-22px;top:0;bottom:0"></span></div>
<div class="gs-pair"><div class="gs-step gs-step-physics"><span class="gs-name">Discretised</span><span class="gs-q">operators</span><span class="gs-libs">gridax</span><span class="gs-libs">spectraldiffx</span></div><div class="gs-step gs-step-physics"><span class="gs-name">Retrievals</span><span class="gs-q">radiometry</span><span class="gs-libs">radiomax</span></div><span class="gs-rail gs-rail-dash" style="right:-22px;top:0;bottom:0"></span></div>
<div class="gs-pair"><div class="gs-arrow"></div><div class="gs-arrow"></div><span class="gs-rail gs-rail-dash" style="right:-22px;top:0;bottom:0"></span></div>
<div class="gs-pair"><div class="gs-step gs-step-assemble"><span class="gs-name">Model</span><span class="gs-q">predictions</span><span class="gs-libs">sesmax · radtrax</span><span class="gs-libs">plumax</span></div><div class="gs-step gs-step-data"><span class="gs-name">Regridded</span><span class="gs-tags"><span class="gs-badge gs-badge-d">D</span></span><span class="gs-q">observations</span><span class="gs-libs">geoops</span></div><span class="gs-rail" style="left:-22px;top:50%;bottom:0"></span><span class="gs-stub gs-stub-hr" style="left:-22px;right:100%;top:50%"></span><span class="gs-rail gs-rail-dash" style="right:-22px;top:0;bottom:0"></span><span class="gs-rail-lab" style="left:calc(100% + 27px)">outer loop: the ladder</span></div>
<div class="gs-join gs-join-arms"><span class="gs-join-head"></span><span class="gs-arm-lab gs-arm-lab-l">predictions</span><span class="gs-arm-lab gs-arm-lab-r">observations</span><span class="gs-rail" style="left:-22px;top:0;bottom:0"></span><span class="gs-rail gs-rail-dash" style="right:-22px;top:0;bottom:0"></span></div>
<div><div class="gs-step gs-step-orch"><span class="gs-name">Compare</span><span class="gs-tags"><span class="gs-badge gs-badge-d">D</span><span class="gs-badge gs-mm-flag">1</span></span><span class="gs-q">matchup, misfit, scores</span><span class="gs-libs">geocatalog.matchup</span><span class="gs-libs">pipekit-evaluate · diagnostix</span></div><span class="gs-rail" style="left:-22px;top:0;bottom:0"></span><span class="gs-rail gs-rail-dash" style="right:-22px;top:0;bottom:0"></span><span class="gs-rail-lab gs-rail-lab-up" style="right:calc(100% + 27px)">pipekit-cycle</span></div>
<div class="gs-split gs-split-arms"><span class="gs-split-l"></span><span class="gs-split-r"></span><span class="gs-arm-lab gs-arm-lab-l">random</span><span class="gs-arm-lab gs-arm-lab-r">systematic</span><span class="gs-rail" style="left:-22px;top:0;bottom:0"></span><span class="gs-rail gs-rail-dash" style="right:-22px;top:0;bottom:0"></span></div>
<div class="gs-pair"><div class="gs-step gs-step-fit"><span class="gs-name">Inner loop</span><span class="gs-q">state, parameters</span><span class="gs-libs">filterax · vardax</span><span class="gs-libs">pyrox-ssm</span><span class="gs-libs">argminax · pyrox</span></div><div class="gs-step gs-step-plain"><span class="gs-name">Outer loop</span><span class="gs-q">climb the ladder</span><span class="gs-libs">noise, closures,</span><span class="gs-libs">architecture, laws</span></div><span class="gs-rail" style="left:-22px;top:0;height:50%"></span><span class="gs-stub" style="left:-22px;right:100%;top:50%"></span><span class="gs-rail gs-rail-dash" style="right:-22px;top:0;height:50%"></span><span class="gs-stub gs-stub-dash" style="left:100%;right:-22px;top:50%"></span></div>
</div>
</div>

:::{div}
:class: gs-figcap
Data assimilation spans three repos (the model in pyrox-ssm, the algorithms in filterax and vardax, the loop in pipekit-cycle) because each piece sits on its own rung.
:::
::::

| Step | Libraries | Shelf |
|---|---|---|
| Equations | `geophysix` for the physical terms | physics |
| Discretised | `gridax`, `spectraldiffx` | physics |
| Model → predictions | `sesmax`, `radtrax`, `plumax` | assemble |
| Measurements | `geoproducts` reads them, `geocatalog` indexes them | data |
| Retrievals | `radiomax`: radiometry, spectral response, empirical retrievals | physics |
| Regridded → observations | `geoops` (reproject, resample) | data |
| Compare | `geocatalog.matchup` pairs predictions with observations in space and time; `pipekit-evaluate`, `diagnostix` score them | orchestrate ① |
| Inner loop | state: `filterax`, `vardax`, `pyrox-ssm`; parameters: `argminax`, `pyrox`; run by `pipekit-cycle` | fit |
| Outer loop | you climb the [hypothesis ladder](#lens-mathematical-modelling-ladder): the uncertainty, the process forms, the architecture or the conservation laws, or the observing system; no library compares structures yet ④ | people |

(lens-mathematical-modelling-modelling)=
### Where it doesn't fit

- **[1]** **Evaluation is split.** Compare uses both pipekit-evaluate and diagnostix; see [note 3 on the scientific-ML page](#lens-scientific-ml).
- **[?]** **One placement is my reading.** geoops as the regridding step on the observing track. The matchup under compare is confirmed: it is `geocatalog.matchup`, in the [data-engineering lens](#lens-data-engineering).

(lens-mathematical-modelling-six)=
### The six-step cycle: from a simple model to a fast one

The modelling cycle says which loop to run; the six-step cycle says how to make running it cheap, one step of model complexity at a time. Let $\gvect{\theta}$ be what is inferred (the state included), $f$ the forward model, $h$ the observation operator and $\gvect{\varepsilon}$ the observation error.

$$
\vect{y} = h(f(\gvect{\theta})) + \gvect{\varepsilon}
$$

Each learned step is scored against the earlier step that computes the same thing: the emulator against the simulator, both fast inversions against step 2, the oracle. Moving down, a query falls from hours to milliseconds, because training is paid once, up front.

(fig-lens-mathematical-modelling-3)=
:::::::{div}
:class: gs-figure

::::::{div}
:class: gs-scroll

:::::{div}
:class: gs-flow gs-flow-levels gs-railed gs-mm-six

::::{div}

:::{div}
:class: gs-step gs-step-assemble
<span class="gs-name">1 · Simple model</span><span class="gs-tags"><span class="gs-lvl">–</span></span>{span .gs-q}`$f$ and $h$; simulate $(\gvect{\theta}, \vect{y})$ pairs`<span class="gs-libs">sesmax · plumax · radtrax</span>
:::

<span class="gs-rail" style="left:-12px;top:50%;bottom:0"></span><span class="gs-stub" style="left:-12px;right:100%;top:50%"></span><span class="gs-rail" style="left:-24px;top:50%;bottom:0"></span><span class="gs-stub" style="left:-24px;right:100%;top:50%"></span><span class="gs-rail gs-rail-dash gs-rail-fit" style="right:-10px;top:50%;bottom:0"></span><span class="gs-stub gs-stub-dash gs-stub-fit gs-stub-hl" style="left:100%;right:-10px;top:50%"></span>
::::

:::{div}
:class: gs-arrow
<span class="gs-rail" style="left:-12px;top:0;bottom:0"></span><span class="gs-rail" style="left:-24px;top:0;bottom:0"></span><span class="gs-rail gs-rail-dash gs-rail-fit" style="right:-10px;top:0;bottom:0"></span>
:::

::::{div}

:::{div}
:class: gs-step gs-step-fit
<span class="gs-name">2 · Model-based inference</span><span class="gs-tags"><span class="gs-lvl">hours</span></span>{span .gs-q}`the oracle: $p(\gvect{\theta} \mid \vect{y}) \propto p(\vect{y} \mid \gvect{\theta}) p(\gvect{\theta})$`<span class="gs-libs">DACycle + filterax · vardax · pyrox</span>
:::

<span class="gs-rail" style="left:-12px;top:0;bottom:0"></span><span class="gs-rail" style="left:-24px;top:0;bottom:0"></span><span class="gs-rail gs-rail-dash gs-rail-fit" style="right:-10px;top:0;bottom:0"></span><span class="gs-rail gs-rail-dash gs-rail-fit" style="right:-22px;top:calc(50% - 6px);bottom:0"></span><span class="gs-stub gs-stub-dash gs-stub-fit gs-stub-hl" style="left:100%;right:-22px;top:calc(50% - 6px)"></span><span class="gs-rail gs-rail-dash gs-rail-fit" style="right:-34px;top:calc(50% + 6px);bottom:0"></span><span class="gs-stub gs-stub-dash gs-stub-fit gs-stub-hl" style="left:100%;right:-34px;top:calc(50% + 6px)"></span>
::::

:::{div}
:class: gs-arrow
<span class="gs-rail" style="left:-12px;top:0;bottom:0"></span><span class="gs-rail" style="left:-24px;top:0;bottom:0"></span><span class="gs-rail gs-rail-dash gs-rail-fit" style="right:-10px;top:0;bottom:0"></span><span class="gs-rail gs-rail-dash gs-rail-fit" style="right:-22px;top:0;bottom:0"></span><span class="gs-rail gs-rail-dash gs-rail-fit" style="right:-34px;top:0;bottom:0"></span>
:::

::::{div}

:::{div}
:class: gs-step gs-step-orch
<span class="gs-name">3 · Emulator</span><span class="gs-tags"><span class="gs-lvl">train once</span></span>{span .gs-q}`$\hat{f}(\cdot; \gvect{\theta}_\text{emu})$ fitted to $f$`<span class="gs-libs">SimulationDataset · geonnax</span><span class="gs-libs">ModelRegistry</span>
:::

<span class="gs-rail" style="left:-12px;top:0;height:50%"></span><span class="gs-stub gs-stub-hr" style="left:-12px;right:100%;top:50%"></span><span class="gs-rail" style="left:-24px;top:0;bottom:0"></span><span class="gs-rail gs-rail-dash gs-rail-fit" style="right:-10px;top:0;height:50%"></span><span class="gs-stub gs-stub-dash gs-stub-fit" style="left:100%;right:-10px;top:50%"></span><span class="gs-rail gs-rail-dash gs-rail-fit" style="right:-22px;top:0;bottom:0"></span><span class="gs-rail gs-rail-dash gs-rail-fit" style="right:-34px;top:0;bottom:0"></span>
::::

:::{div}
:class: gs-arrow
<span class="gs-rail" style="left:-24px;top:0;bottom:0"></span><span class="gs-rail gs-rail-dash gs-rail-fit" style="right:-22px;top:0;bottom:0"></span><span class="gs-rail gs-rail-dash gs-rail-fit" style="right:-34px;top:0;bottom:0"></span>
:::

::::{div}

:::{div}
:class: gs-step gs-step-fit
<span class="gs-name">4 · Emulator-based inference</span><span class="gs-tags"><span class="gs-lvl">minutes</span></span>{span .gs-q}`step 2 with $\hat{f}$ in place of $f$`<span class="gs-libs">DACycle + NeuralForward</span>
:::

<span class="gs-rail" style="left:-24px;top:0;bottom:0"></span><span class="gs-rail gs-rail-dash gs-rail-fit" style="right:-22px;top:0;height:50%"></span><span class="gs-stub gs-stub-dash gs-stub-fit" style="left:100%;right:-22px;top:50%"></span><span class="gs-rail gs-rail-dash gs-rail-fit" style="right:-34px;top:0;bottom:0"></span>
::::

:::{div}
:class: gs-arrow
<span class="gs-rail" style="left:-24px;top:0;bottom:0"></span><span class="gs-rail gs-rail-dash gs-rail-fit" style="right:-34px;top:0;bottom:0"></span>
:::

::::{div}

:::{div}
:class: gs-step gs-step-fit
<span class="gs-name">5 · Amortized inference</span><span class="gs-tags"><span class="gs-lvl">ms</span></span>{span .gs-q}`$q(\gvect{\theta} \mid \vect{y}; \gvect{\nu})$, one pass`<span class="gs-libs">pipekit-train · gauss_flows · pyrox</span><span class="gs-libs">vardax AmortizedPosterior</span>
:::

<span class="gs-rail" style="left:-24px;top:0;height:50%"></span><span class="gs-stub gs-stub-hr" style="left:-24px;right:100%;top:50%"></span><span class="gs-rail gs-rail-dash gs-rail-fit" style="right:-34px;top:0;height:50%"></span><span class="gs-stub gs-stub-dash gs-stub-fit" style="left:100%;right:-34px;top:50%"></span>
::::

:::{div}
:class: gs-arrow
:::

::::{div}

:::{div}
:class: gs-step gs-step-orch
<span class="gs-name">6 · Improve</span><span class="gs-tags"><span class="gs-lvl">–</span></span><span class="gs-q">rerun, compare row by row, change one step</span><span class="gs-libs">pipekit-evaluate Benchmark · ReferenceRule</span>
:::
::::
:::::
::::::

:::{div}
:class: gs-figcap
Solid arrows on the left: trained on step-1 simulations. Dashed arrows on the right: scored against. The tag on each box is the cost of one query. Steps 3 and 4 may be skipped where the forward model is already cheap, as in plumax's Gaussian plume; step 2 may not.
:::
:::::::

| Step | What it is | Trained on | Reference | Lives in | Mode in scientific ML |
|---|---|---|---|---|---|
| 1 · Simple model | $f$ and $h$, run forward to draw pairs $(\gvect{\theta}, \vect{y})$ | nothing | — | `sesmax`, `plumax`, `radtrax` | — |
| 2 · Model-based inference | the posterior $p(\gvect{\theta} \mid \vect{y})$ by a classical method | nothing | none: it is the **oracle** | `DACycle` with `filterax`, `vardax`, `pyrox` | estimation |
| 3 · Emulator | $\hat{f}(\cdot; \gvect{\theta}_\text{emu})$ fitted to $f$ | step-1 simulations | step 1, on inputs and Jacobians | `SimulationDataset`, `geonnax`, `ModelRegistry` | learning |
| 4 · Emulator-based inference | step 2 with $\hat{f}$ in place of $f$ | nothing new | step 2, case by case | `DACycle` with `NeuralForward` | estimation |
| 5 · Amortized inference | $q(\gvect{\theta} \mid \vect{y}; \gvect{\nu})$, observations straight to a posterior | step-1 simulations | step 2, and the truth | `pipekit-train` with `gauss_flows` or `pyrox`; `vardax` `AmortizedPosterior` | amortized |
| 6 · Improve | rerun, compare row by row, change one step | — | the step before | `pipekit-evaluate` `Benchmark`, `ReferenceRule`; lineage in `pipekit-experiment` | bilevel, when a step's parameters are learned through it |

**The usual faults.** An emulator scored against observations instead of the simulator; an amortized map trained on step 4's outputs, which distils that inversion and its errors; a learned step compared only with the step that taught it; only the mean compared, never the spread; a classical method that no longer runs, so nothing can be scored again.

(lens-mathematical-modelling-ladder)=
## The hypothesis ladder: what the outer loop revises

After Hoshin Gupta's 2017 Horton Lecture. A model is not one hypothesis but a stack of them, each adding information by restricting the trajectories the model can make: the conservation laws, the system architecture, the process forms, and the uncertainty. They are built from the top down, and a misfit is revised from the bottom up: change the lowest rung that can explain it, and climb only when it cannot. The rungs are where the other lenses meet: the top two are [numerical-methods](#lens-numerical-methods) chapters 8 to 10, the next two are parts I and II of [scientific ML](#lens-scientific-ml), and the solution procedure is numerical methods again.

(fig-lens-mathematical-modelling-4)=
::::::{div}
:class: gs-figure

:::::{div}
:class: gs-flow gs-flow-levels gs-mm-ladder

:::{div}
:class: gs-flow-title
Built top down · revised bottom up
:::

::::{div}
:class: gs-mm-rungs

:::{div}
:class: gs-step gs-step-physics
<span class="gs-name">Conservation laws</span>{span .gs-tags .gs-lvl}`$H_\text{CL}$`<span class="gs-q">control volume, what is conserved</span><span class="gs-libs">geophysix · gridax terms</span><span class="gs-libs">sesmax · radtrax · plumax models</span>
:::

:::{div}
:class: gs-arrow
<span class="gs-arrow-label">restricts trajectories</span>
:::

:::{div}
:class: gs-step gs-step-physics
<span class="gs-name">System architecture</span>{span .gs-tags .gs-lvl}`$H_\text{SA}$<span class="gs-badge gs-mm-flag">4</span>`<span class="gs-q">scale, dimension, structure, classes</span><span class="gs-libs">gridax grids · layers, modes</span><span class="gs-libs">source and stability classes</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-step gs-step-describe
<span class="gs-name">Process forms</span>{span .gs-tags .gs-lvl}`$H_\text{PP}$<span class="gs-badge gs-mm-flag">3</span>`<span class="gs-q">closures at the architecture's scale</span><span class="gs-libs">drag, diffusivity, plume rise</span><span class="gs-libs">geonnax · pyrox-gp functions</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-step gs-step-fit
<span class="gs-name">Uncertainty</span>{span .gs-tags .gs-lvl}`$H_\text{UN}$`<span class="gs-q">inputs, structure, the data's errors</span><span class="gs-libs">radtrax NoiseModel · priors</span><span class="gs-libs">filterax model error</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-step gs-step-plain gs-step-dashed
<span class="gs-name">Solution procedure</span><span class="gs-tags"><span class="gs-lvl">solve</span></span><span class="gs-q">verify it; it is not a hypothesis</span><span class="gs-libs">integrix · NM ch. 20–24</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-step gs-step-fit
<span class="gs-name">Parameters and state</span>{span .gs-tags .gs-lvl}`$\gvect{\theta}, \vect{x}$`<span class="gs-q">the inner loop</span><span class="gs-libs">filterax · vardax · argminax</span>
:::

<span class="gs-mm-loop"><span class="gs-mm-loop-lab">revise upward, one rung at a time</span></span>
::::
:::::

:::{div}
:class: gs-figcap
Each rung holds the ones above it fixed. Inference gets harder going up: parameters and state are a search over values, process forms a search over equations, architecture a search over structures that the wrong closures confound. The [four steps](#lens-mathematical-modelling-revise) below write each search as an equation. The solution procedure is dashed because it is verified, not inferred; unverified numerics look like structural error.
:::
::::::

(lens-mathematical-modelling-each-rung-in-three-of-the-applications)=
### Each rung in three of the applications

| Rung | Ocean and DA | Remote sensing | Sources |
|---|---|---|---|
| **Conservation laws** $H_\text{CL}$ | which equations: barotropic or baroclinic QG, shallow water, plane or sphere (`BarotropicQG`, `BaroclinicQG`, `NonlinearShallowWater2D`, `SphericalSWM`) | absorption only (`BeerLambert`), or scattering, or emission; what the column conserves | a steady plume, transient puffs or Eulerian transport (`GaussianPlume`, `GaussianPuff`, `EulerianDispersion`); mass balance for the IME (`IMEEstimate`) |
| **Architecture** $H_\text{SA}$ | resolution, eddy-permitting or resolving; how many layers (`StratificationProfile`), layers or modes (`ModalTransform`); closed basin or open boundaries | the column's layers (`layers_from_levels`, `afgl_us_standard`); the band set and spectral sampling; the footprint; per pixel or per scene; surface classes | point or area source (`GaussianSource`, `SurfaceFluxSource`); one source or many; stack height; a prescribed wind (`to_prescribed_wind`) or a coupled one |
| **Process forms** $H_\text{PP}$ | bottom drag linear or quadratic (`LinearDrag2D`, `QuadraticDrag2D`); harmonic or biharmonic viscosity (`gridax` `diffuse`, `biharmonic`); forcing as a field or a reduced basis (`BasisForcing`); a learned closure (`geonnax`) | the surface, Lambertian or a Legendre series in wavenumber (`Lambertian`, `PolynomialAlbedo`); the band form (`BandInstrument`); the line shape in the cross-section tables | the dispersion widths σ by Pasquill–Gifford or Briggs (`calculate_pg_dispersion`, `get_dispersion_params`); plume rise (`BriggsPlumeRise`); eddy diffusivity (`EddyDiffusivity`) |
| **Uncertainty** $H_\text{UN}$ | background and model error ($\gmat{\Sigma}_x$, $\gmat{\Sigma}_\eta$), observation and representativeness error ($\gmat{\Sigma}_\varepsilon$); ensembles in `filterax` | instrument noise (`NoiseModel`: `DiagonalNoise`, `SNRNoise`); the matched filter's background covariance; structured noise is a gap ([applications](#app-application-stack) note 6) | the wind's error; turbulence as a stochastic process (`OUTurbulence`); emission and population priors (`LognormalMark`, `LognormalParetoMark`); detection probability (`LogLogisticPOD`) |
| **Solution** `solve` | steppers and the elliptic solve (`integrix.march`, `gridax.solvers`) | spectral quadrature through the response matrix (`response_matrix`); Jacobians by autodiff | Eulerian resolution against the analytic plume; quadrature over a population (`integrix.expect`) |
| **Parameters, state** $\gvect{\theta}, \vect{x}$ | the initial state; drag, viscosity and wind amplitude (`SeasonalWindForcing`) | the column enhancement; albedo coefficients; the spectral shift δ (`BandInstrument`) | the emission rate $Q$ in kg h⁻¹ (`infer_emission_rate`); the source location; a wind scaling |

(lens-mathematical-modelling-architecture-is-more-than-resolution)=
### Architecture is more than resolution

Gupta names scale, dimension and spatial structure, lumped against distributed. The applications add more decisions on the same rung:

- **Dimension and vertical structure.** 2-D or 3-D; levels, layers or modes; how the column is cut.
- **Time structure.** Steady or transient: one plume, a train of puffs, or a run through time; a snapshot retrieval or a time series.
- **Coupling.** Which subsystems talk, and one way or both: a wind prescribed to the plume, or a plume fed back to the wind.
- **Domain and boundaries.** Closed or open; nested; plane or sphere.
- **Which variables are prognostic.** What the state is, and what is diagnosed from it.
- **How heterogeneity is represented.** The table below: resolve it, classify it, or integrate over it.

(lens-mathematical-modelling-heterogeneity-resolve-classify-or-integrate)=
### Heterogeneity: resolve, classify or integrate

| Strategy | It assumes | Examples | It fails when |
|---|---|---|---|
| **Resolve** | heterogeneity is explicit down to the grid spacing; below it is a closure's job | an eddy-resolving ocean; 30 m pixels; an Eulerian plume (`EulerianDispersion`) | it costs too much, or the data cannot constrain each cell: under-constrained |
| **Classify** | members of a class share parameters; classes are the units of the model | hydrologic response units; plant functional types; land-cover and surface classes; water masses; Pasquill–Gifford stability classes A to F (`get_pg_params`); source sectors (`LandfillIntensity`) | the class boundaries are wrong, or variance within a class matters: over-constrained |
| **Integrate** | heterogeneity is a distribution over sub-grid states or functions | Gupta's conductivity, a distribution $p(K)$ over sub-grid values; stochastic turbulence (`OUTurbulence`); emission populations (`LognormalMark`, `MixtureLognormalMark`); stochastic parameterisations | the distribution's shape is itself a strong hypothesis |

Classes are architecture, not parameters. Choosing six stability classes, or one surface class per land-cover type, decides what the model can distinguish before any parameter is fitted, and a misfit that follows the classes says the classes are wrong.

(lens-mathematical-modelling-revise)=
## Try to improve the hypothesis: four steps

Gupta's loop is: make a hypothesis, collect data, assess the likelihood, fix the hypothesis. Fixing it is four inferences, each harder than the last, and each moves one more hypothesis from "assumed correct" to "inferred". Read each equation by where its semicolon sits: what is left of it is searched, what is right of it is held fixed.

Symbols: $\mathcal{D}$ = {$\vect{u}_\text{obs}$, $\vect{y}_\text{obs}$} the data, inputs and observations; $\vect{x}$ the state and $\gvect{\mu}_x$ its prior (background) mean; $\gvect{\theta}$ the parameters; $h$ the observation operator and $\mat{J}_h$ its Jacobian; $\gmat{\Sigma}_x$ and $\gmat{\Sigma}_\varepsilon$ the prior and data-error covariances, and $\gmat{\Sigma}_y$ the covariance of the observations; $\vect{r}$ the residual (innovation); $H_\text{CL}$, $H_\text{SA}$, $H_\text{PP}$ and $H_\text{UN}$ the four hypotheses; $\mathcal{C}_\text{PP}$ a set of candidate process forms; $g$ a random process function. Gupta writes $L(\text{model} \mid \text{data})$ for the likelihood; here it is the density $p(\mathcal{D} \mid \text{model})$, and the semicolon carries his brace: everything after it is assumed correct. Shapes: $\vect{x}, \gvect{\mu}_x \in \mathbb{R}^{D_x}$, $\gvect{\theta} \in \mathbb{R}^{D_\theta}$, $\vect{y}_\text{obs}, \vect{r} \in \mathbb{R}^{D_y}$, $\mat{J}_h \in \mathbb{R}^{D_y \times D_x}$, $\gmat{\Sigma}_x \in \mathbb{R}^{D_x \times D_x}$ and $\gmat{\Sigma}_\varepsilon, \gmat{\Sigma}_y \in \mathbb{R}^{D_y \times D_y}$.

(lens-mathematical-modelling-revise-data)=
### 1 · Check the assumptions about the data

**Basic.** Does the likelihood reflect the stochastic nature of the information the data provides?


$$
p(\vect{y}_\text{obs} \mid \vect{x}, \gvect{\theta};\ H_\text{UN}) = \mathcal{N}(\vect{y}_\text{obs};\ h(\vect{x}; \gvect{\theta}),\ \gmat{\Sigma}_\varepsilon)
$$

$$
\vect{r} = \vect{y}_\text{obs} - h(\gvect{\mu}_x)
$$

$$
\mathbb{E}_{p(\vect{y}_\text{obs})}[\vect{r}\vect{r}^\top] = \gmat{\Sigma}_y = \mat{J}_h \gmat{\Sigma}_x \mat{J}_h^\top + \gmat{\Sigma}_\varepsilon
$$

The likelihood is itself a hypothesis, the data's half of the uncertainty rung: Gaussian or not, which covariance, independent or correlated, with or without representativeness error. Check it before any search: the innovations $\vect{r}$ should be exactly as spread as the prior and the data errors together say, and the whitened residuals should look like white noise.

- **Search over:** the data's error model, nothing else.
- **Gupta's step:** maximise the likelihood $p(\mathcal{D} \mid \text{model})$, but only once it is honest.
- **In the stack:** `radtrax` `NoiseModel` (`DiagonalNoise`, `SNRNoise`); innovation statistics on the inner loop's outputs; structured noise is a gap (Sources, note 5).

(lens-mathematical-modelling-revise-values)=
### 2 · Estimate the parameters and the state

**Easiest.** Is there a state and a set of parameter values for which this model explains the data?


$$
\vect{x}^\star, \gvect{\theta}^\star = \mathrm{argmax}_{\vect{x}, \gvect{\theta}}\ p(\mathcal{D} \mid \vect{x}, \gvect{\theta};\ \underbrace{H_\text{UN}, H_\text{PP}, H_\text{SA}, H_\text{CL}}_{\text{assumed correct}}) p(\vect{x}, \gvect{\theta})
$$

Hold every hypothesis fixed, behind the semicolon, and search over all feasible values of the state and the parameters. This is the inner loop: a posterior over values, cheap because the space is a vector space and the gradient exists.

- **Search over:** the values of $\vect{x}$ and $\gvect{\theta}$.
- **Gupta's step:** search over all feasible values.
- **In the stack:** `filterax`, `vardax`, `pyrox-ssm` for the state; `argminax`, `pyrox` for the parameters; run by `pipekit-cycle`.

(lens-mathematical-modelling-revise-process)=
### 3 · Estimate the process forms

**Harder.** Which equation form, at this architecture's scale, explains the data once its parameters are integrated out?


$$
H_\text{PP}^\star = \mathrm{argmax}_{H_\text{PP} \in \mathcal{C}_\text{PP}}\ p(\mathcal{D} \mid H_\text{PP};\ H_\text{UN}, H_\text{SA}, H_\text{CL})
$$

$$
p(\mathcal{D} \mid H_\text{PP};\ \cdot) = \int p(\mathcal{D} \mid \vect{x}, \gvect{\theta}, H_\text{PP};\ \cdot) p(\vect{x}, \gvect{\theta} \mid H_\text{PP})\ \mathrm{d}\vect{x} \mathrm{d}\gvect{\theta}
$$

The process form moves to the left of the semicolon. Its parameters are integrated out rather than fitted, because parameters are artifacts of the equation chosen: comparing forms at their best-fit parameters rewards the one with the most knobs. The evidence of each candidate form is its score.

- **Search over:** equations, from a candidate set $\mathcal{C}_\text{PP}$.
- **Gupta's step:** re-read the literature, do more field work, try other guesses.
- **In the stack:** candidate forms from the ladder's table; the evidence from `argminax.diagnose` `evidence` (Laplace) or `pyrox-gp` `log_marginal_likelihood`; a learned closure in `geonnax` as one more candidate.

(lens-mathematical-modelling-revise-architecture)=
### 4 · Estimate the system architecture

**Harder still.** How do we tell the effects of the architecture from the effects of the parameterisation?


$$
H_\text{SA}^\star, H_\text{PP}^\star = \mathrm{argmax}\ p(\mathcal{D} \mid H_\text{SA}, H_\text{PP};\ H_\text{UN}, H_\text{CL})
$$

$$
p(\mathcal{D} \mid H_\text{SA};\ \cdot) = \mathbb{E}_{g \sim p_\text{ME}(g \mid H_\text{SA}, H_\text{CL})}[ p(\mathcal{D} \mid g, H_\text{SA};\ \cdot)]
$$

Architecture and process forms move left together, because a wrong closure can make a right architecture look wrong. Gupta's answer is the maximum-entropy route: average over random process functions $g$, drawn from the least informative distribution that still obeys the physics, so the closure no longer confounds the architecture. Each candidate then becomes a point on the performance–uncertainty plane.

- **Search over:** structures, that is candidate architectures with the closures averaged out.
- **Gupta's step:** Monte Carlo over functions, 10,000 cases or more.
- **In the stack:** no prior over constrained functions yet ③ and no tool that compares structures ④; emulators and amortized inference (the [six-step cycle](#lens-mathematical-modelling-six), steps 3 and 5) make the runs affordable.

(lens-mathematical-modelling-the-pattern)=
### The pattern

| Step | Inferred, left of the semicolon | Assumed correct, right of it | Searched over | Cost of one candidate |
|---|---|---|---|---|
| **1 · Basic** | the data's error model | the model | likelihood families and covariances | residual statistics |
| **2 · Easiest** | $\vect{x}, \gvect{\theta}$ | $H_\text{UN}$, $H_\text{PP}$, $H_\text{SA}$, $H_\text{CL}$ | a vector space, with gradients | one inversion |
| **3 · Harder** | $H_\text{PP}$ | $H_\text{UN}$, $H_\text{SA}$, $H_\text{CL}$ | a set of equations | one evidence: an inversion with its curvature, or an integral |
| **4 · Harder still** | $H_\text{SA}$, $H_\text{PP}$ | $H_\text{UN}$, $H_\text{CL}$ | a set of structures | an ensemble over random closures |
| **(5)** | $H_\text{CL}$ | $H_\text{UN}$ | conservation laws | Gupta notes that the same route could test them; it is rarely done |

(lens-mathematical-modelling-diagnose)=
## Diagnose, then revise: what a misfit says

Compare decides which rung to revise. Gupta's two failures frame it: a model is over-constrained when a hypothesis is stronger than the evidence (a tight band that misses the data) and under-constrained when knowledge is missing (a band so wide it says little); usually it is some of both. Learning is a change in uncertainty, not only a reduction: a posterior can narrow, widen or move, and each says something different about the hypotheses.

(fig-lens-mathematical-modelling-5)=
::::::{div}
:class: gs-figure

:::::{div}
:class: gs-pp

::::{div}
:class: gs-pp-panel gs-pp-reduced

:::{div}
:class: gs-pp-title
Reduced
:::

:::{div}
:class: gs-pp-sub
the posterior is narrower
:::

:::{div}
:class: gs-pp-plot
<span class="gs-pp-layer gs-pp-fill"></span><span class="gs-pp-layer gs-pp-prior"></span><span class="gs-pp-layer gs-pp-post"></span>
:::
::::

::::{div}
:class: gs-pp-panel gs-pp-increased

:::{div}
:class: gs-pp-title
Increased
:::

:::{div}
:class: gs-pp-sub
the prior was overconfident
:::

:::{div}
:class: gs-pp-plot
<span class="gs-pp-layer gs-pp-fill"></span><span class="gs-pp-layer gs-pp-prior"></span><span class="gs-pp-layer gs-pp-post"></span>
:::
::::

::::{div}
:class: gs-pp-panel gs-pp-shifted

:::{div}
:class: gs-pp-title
Shifted
:::

:::{div}
:class: gs-pp-sub
same width, moved
:::

:::{div}
:class: gs-pp-plot
<span class="gs-pp-layer gs-pp-fill"></span><span class="gs-pp-layer gs-pp-prior"></span><span class="gs-pp-layer gs-pp-post"></span>
:::
::::

:::{div}
:class: gs-pp-legend
{span}`<span class="gs-pp-sw-prior"></span>prior $p(\gvect{\theta})$`{span}`<span class="gs-pp-sw-post"></span>posterior $p(\gvect{\theta} \mid \mathcal{D})$`
:::
:::::

:::{div}
:class: gs-figcap
Score the change, not only the misfit: the KL divergence from prior to posterior, the change in entropy, and whether the posterior lies inside the prior. A widening is learning too: the prior was overconfident. The measures exist in `gauss_flows` (`kl_divergence`, `entropy`, `mutual_information`, and their Gaussianization estimators) and `gaussx` (`gaussian_kl_divergence`, `gaussian_entropy`); none is a scorer yet ②.
:::
::::::

| The misfit looks like | It says | Revise first | With |
|---|---|---|---|
| random and unbiased; the spread covers the observations | nothing structural is wrong | parameters and state: the inner loop | `filterax`, `vardax`, `argminax` |
| narrow and wrong: observations outside a tight spread | over-constrained: a hypothesis is too strong | uncertainty first (is the spread honest?), then process forms (a deterministic closure?), then architecture (missing heterogeneity) | spread–skill, rank histograms; a posterior shifted outside its prior |
| wide and right: the spread covers everything | under-constrained: knowledge is missing | more informative data, or a constraint the evidence justifies | expected information gain (`gauss_flows` `mutual_information`) |
| wrong in time: lagged peaks, the wrong recession or decay | a process form | process forms | compare forms by evidence (`argminax.diagnose` `evidence`, `pyrox-gp` `log_marginal_likelihood`) |
| wrong in some places or classes: one surface type, one stability class | heterogeneity unresolved or wrongly classified | architecture | residuals stratified by class |
| changes with the grid spacing $\Delta s$ or the time step $\Delta t$ | the solution, not a hypothesis | verify first | [numerical methods](#lens-numerical-methods) chapter 24 |
| a budget that does not close | a conservation law, or a non-conservative scheme | conservation laws, or finite volumes instead of differences | numerical methods chapters 8 and 13 |

(lens-mathematical-modelling-maxent)=
## Comparing hypotheses: the maximum-entropy route

Gupta's recipe for climbing the ladder without confounding the rungs: at each rung, add only as much information as the evidence justifies at the model's scale.

(fig-lens-mathematical-modelling-6)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-mm-plane
<span class="gs-mm-pl-axis gs-mm-pl-yaxis" style="left:16.875%;top:13.571%;height:74.286%"></span><span class="gs-mm-pl-axis gs-mm-pl-xaxis" style="left:16.875%;top:87.857%;width:75.000%"></span><span class="gs-mm-pl-wh" style="left:62.125%;top:25.429%;width:15.750%"></span><span class="gs-mm-pl-wv" style="left:70.000%;top:19.000%;height:12.714%"></span><span class="gs-mm-pl-box" style="left:64.250%;top:21.429%;width:11.500%;height:7.857%"></span><span class="gs-mm-pl-name" style="left:79.250%;top:25.429%">A1</span><span class="gs-mm-pl-wh" style="left:44.375%;top:44.286%;width:13.375%"></span><span class="gs-mm-pl-wv" style="left:51.125%;top:37.143%;height:14.286%"></span><span class="gs-mm-pl-box" style="left:46.500%;top:39.714%;width:9.125%;height:9.286%"></span><span class="gs-mm-pl-name" style="left:59.250%;top:44.286%">A2</span><span class="gs-mm-pl-wh" style="left:26.625%;top:60.714%;width:12.500%"></span><span class="gs-mm-pl-wv" style="left:32.875%;top:48.286%;height:24.714%"></span><span class="gs-mm-pl-box" style="left:28.875%;top:50.857%;width:8.000%;height:19.571%"></span><span class="gs-mm-pl-name" style="left:40.375%;top:60.714%">A3</span><span class="gs-mm-pl-arrow" style="left:63.125%;top:30.714%;width:9.291%;transform:rotate(132.3deg)"></span><span class="gs-mm-pl-arrow" style="left:45.250%;top:50.000%;width:7.427%;transform:rotate(-173.2deg)"></span><span class="gs-mm-pl-target" style="left:16.875%;top:87.857%"></span><span class="gs-mm-pl-note" style="left:19.750%;top:14.571%">vague<br>under-constrained</span><span class="gs-mm-pl-note" style="right:10%;top:14.571%;text-align:right">vague and wrong</span><span class="gs-mm-pl-note" style="right:10%;bottom:12.571%;text-align:right">confident and wrong<br>over-constrained</span><span class="gs-mm-pl-note" style="left:20.625%;top:82.571%">target</span>{span .gs-mm-pl-lab .gs-mm-pl-xlab}`$-\log p(\mathcal{D})$, worse →`{span .gs-mm-pl-lab .gs-mm-pl-ylab}`ensemble entropy $\mathbb{H}$, vaguer →`
:::

:::{div}
:class: gs-figcap
Each candidate architecture is run with random process forms, then placed by its fit ($-\log p(\mathcal{D} \mid H_\text{SA})$) and the entropy of its ensemble, each with a bootstrap box. Rank with a proper score (the log score or CRPS penalises both bias and overdispersion); read the plane to see why one candidate wins. After Gupta's slide on inferring system architecture.
:::
::::

1. **Fix the conservation laws.** They are the rung we are most sure of.
2. **Replace every process form with random functions constrained by physics:** bounded by mass balance, monotone where a larger gradient must give a larger flux, stochastic because sub-element conditions differ ③.
3. **Compare architectures on the plane** by Monte Carlo over those functions: the closures no longer confound the architecture ④.
4. **Choose process forms by Bayes**, given the architecture.
5. **Estimate parameters and state**, given both: the inner loop.

**Three questions, three figures.** The modelling loop says which loop to run next. The ladder says what that loop revises. The [six-step cycle](#lens-mathematical-modelling-six) says how cheaply each candidate can be evaluated, and this is where it pays: Gupta ran 10,000 cases on a lumped model, and for an ocean or a radiance model that many runs needs step 3's emulator or step 5's amortized inference.

(lens-mathematical-modelling-where-the-slides-need-care)=
### Where the slides need care

- **"Information cannot be bad" holds only with the data's error model on the uncertainty rung.** Gupta adds it ("a hypothesis on data uncertainty"); the usable form is that there is no bad data, only a bad likelihood.
- **The maximum-entropy prior is not unique.** It depends on the base measure and on how the function is parameterised, so the minimal prior is itself a hypothesis.
- **A learned closure merges two rungs.** It picks the process form and its parameters together; the ladder is cleanest for physics-based models.

(lens-mathematical-modelling-where-it-doesnt-fit)=
### Where it doesn't fit

- **[2]** **Information measures are not scorers.** gauss_flows and gaussx compute entropy, KL divergence and mutual information, and pipekit-evaluate has a `Lens` for what kind of failure a score can see, but no scorer measures learning as a change in uncertainty. **Proposed:** Scorers for the KL divergence from prior to posterior, ensemble entropy and expected information gain; the last is also the value of information that [scientific-ML note 5](#lens-scientific-ml) finds missing.
- **[3]** **No priors over physics-constrained functions.** Random functions exist (GPs in pyrox-gp, kernels in kernellib), and so do monotone interpolants (functax `Pchip`, `Steffen`) and monotone couplings (gauss_flows), but nothing draws functions that are bounded, monotone and stochastic together. **Proposed:** A shape-constrained random-function prior in pyrox-gp, on kernellib's kernels.
- **[4]** **Nothing compares structures.** Evidence exists model by model (`argminax.diagnose` `evidence`, pyrox's marginal likelihoods), but no tool runs candidates side by side and places them on the plane. **Proposed:** Candidate structures as an axis of pipekit-evaluate's Benchmark, with lineage in pipekit-experiment.

:::{admonition} Sources and status
:class: dropdown
Shelves as on the [Layer Map](../design/stack_layer_map.md) (geostack PR #331). "Inherited" marks libraries the stack uses but does not contribute to. The six-step cycle is from geostack's `six-step-cycle` skill. The hypothesis ladder, the kinds of learning and the maximum-entropy route follow H. V. Gupta, *Towards a General Theory of Learning with Models & Data*, the 2017 Robert E. Horton Lecture (Annual Meeting of the American Meteorological Society, Seattle).
:::
