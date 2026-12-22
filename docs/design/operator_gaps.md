---
title: "Operator curriculum: what GeoStack is missing"
subtitle: "Design · what the Operators course teaches that the stack cannot yet run, in order of need"
short_title: "Operator gaps"
description: "GeoStack has a home for 47 of the 79 topics of the Operators course; 13 exist only in pieces and 19 have none. The 32 gaps, ordered by what the plume retrieval, the persistence step and the ocean models would gain."
label: "design-operator-gaps"
date: 2026-12-04
keywords: ['operators', 'gaps', 'functax', 'integrix', 'pyrox-xtreme', 'plumax', 'design']
numbering:
  figure: true
  table: true
---

GeoStack has a home for 47 of the 79 topics in the revised [Operator Curriculum](xref:geoknowledge#course-operators) (four parts, sixteen chapters); 13 exist only in pieces and 19 have no home. Those 32 are below, ordered by what the plume retrieval, the persistence step and the ocean models would gain. Coverage was checked in the functax, integrix, gaussx, geonnax, sesmax, argminax, pyrox and plumax repositories on 4 December 2026. Every proposed home is a proposal; the eight additions coded F1–F4 and I1–I4 and the persistence operators (X1 to X3) have their maths, API and steps in [GeoStack — missing operators](../design/missing_operators.md).

(design-operator-gaps-at-a-glance)=
## At a glance

Nine gaps block work in hand, sixteen round out the curriculum, and seven can wait. Half of the 32 sit in Part I, where most of the first priority is in two libraries, functax and integrix.

| Part | Priority 1 | Priority 2 | Priority 3 | All |
| --- | --- | --- | --- | --- |
| I · Core operators (ch. 0–6) | 6 | 6 | 4 | 16 |
| II · Composite operators (ch. 7–10) | 3 | 3 | 2 | 8 |
| III · Approximating and learning (ch. 11–13) | 0 | 4 | 1 | 5 |
| IV · Inverting operators (ch. 14–15) | 0 | 3 | 0 | 3 |
| All | 9 | 16 | 7 | 32 |

Of the 32, 13 exist in pieces (the parts are there, nothing names or joins them) and 19 have no home at all.

(design-operator-gaps-priority-1-what-the-plume-and-persistence-work-needs-next)=
## Priority 1: what the plume and persistence work needs next

These nine are links of the running example that exist only as code inside one application, or not at all. Six are in the functax and integrix design; three are in the persistence step, in pyrox-xtreme and plumax.

| # | Gap | Ch. | Today | Proposed home |
| --- | --- | --- | --- | --- |
| 1 | Filters as operators with adjoints | [3](xref:geoknowledge#course-operators-ch3) | functax.filter has Gaussian, box, FFT and band-pass filters as functions, with no adjoint | functax, `GaussianFilter(...).plan(grid)` and siblings (F1) |
| 2 | Kernel integral operators | [3](xref:geoknowledge#course-operators-ch3) | integrix's kernel means are the operator applied to a constant; no general operator | integrix.operator, `IntegralOperator` (I1) |
| 3 | Spectral response onto many bands | [3](xref:geoknowledge#course-operators-ch3) | integrix.rule.weighted\_mean, one band at a time | integrix.operator, `response_operator` as a sparse stencil (I2) |
| 4 | Restriction and prolongation | [5](xref:geoknowledge#course-operators-ch5) | private to gridax's multigrid solver | functax.transfer, `Transfer` with R = c Pᵀ and the Galerkin product; gridax adopts it (F2) |
| 5 | The trace onto a boundary or a transect | [5](xref:geoknowledge#course-operators-ch5) | functax's `polyline` and a plan can do it, unnamed | functax.transfer, `trace` and `boundary_curve`; plumax's transect flux adopts it (F3) |
| 6 | An overpass schedule as a thinning operator | [5](xref:geoknowledge#course-operators-ch5) | pyrox-xtreme's `ThinningProcess` takes any retention callable, so a schedule can be encoded, but no operator builds one from revisit times, swath and cloud masks | pyrox-xtreme, a schedule-and-mask retention beside `ThinningProcess`, composed with plumax's probability-of-detection models |
| 7 | Green's operators | [7](xref:geoknowledge#course-operators-ch7) | plumax writes its plume as a function | integrix.green with a `KernelLike` protocol; plumax supplies the Gaussian-plume kernel (I3) |
| 8 | Persistency for history-dependent sources | [8](xref:geoknowledge#course-operators-ch8) | plumax.population.persistency refuses Hawkes and Weibull-renewal intensities; their thinned likelihood is a pseudo-likelihood | plumax.population, persistency by forward simulation of the conditional intensity from pyrox-xtreme; an exact thinned likelihood for Hawkes is a research question |
| 9 | On–off duty-cycle models of a source | [8](xref:geoknowledge#course-operators-ch8) | not found | pyrox-xtreme, an alternating-renewal or Markov-modulated Poisson process, so a source's emitting fraction is a parameter rather than a by-product of λ(t) |

Rows 1 to 5 and 7 follow the phases of the design doc. Rows 6, 8 and 9 have no design yet; a short one in pyrox-xtreme would cover all three, since each is an operator on intensities.

(design-operator-gaps-priority-2-what-rounds-out-the-curriculum)=
## Priority 2: what rounds out the curriculum

Sixteen gaps that a chapter teaches and the stack cannot yet run. None blocks the plume work today; several (rows 15, 16, 20 and 25) are where it goes next.

| # | Gap | Ch. | Today | Proposed home |
| --- | --- | --- | --- | --- |
| 10 | Conditioning and singular-value estimates | [0](xref:geoknowledge#course-operators-ch0) | a dense SVD only | gaussx, matrix-free estimates of the extreme singular values and of κ beside its solvers |
| 11 | Leray projection of a given field | [1](xref:geoknowledge#course-operators-ch1) | functax has divergence- and curl-free bases, but nothing projects an arbitrary field | spectraldiffx for periodic domains (one FFT and a Poisson solve); gridax on the C-grid |
| 12 | Positivity and mass fixers | [1](xref:geoknowledge#course-operators-ch1) | no home | gridax, beside its advection schemes and limiters, so a methane tracer stays non-negative and conserved |
| 13 | Curvilinear metrics and vertical coordinates | [2](xref:geoknowledge#course-operators-ch2) | functax `CurvilinearGrid` holds the geometry, with no metric terms; meshax has the metrics of triangle meshes, not of curvilinear grids | gridax |
| 14 | Second-kind integral equations | [3](xref:geoknowledge#course-operators-ch3) | no home | integrix.operator, `solve_second_kind` (I4) |
| 15 | Volterra, memory and fractional operators | [3](xref:geoknowledge#course-operators-ch3) | no home | integrix, a causal `IntegralOperator` run as a scan; the Hawkes compensator in pyrox-xtreme is one already, so it is the first consumer |
| 16 | Koopman and Perron–Frobenius operators | [7](xref:geoknowledge#course-operators-ch7) | no home | functax.project, extended dynamic mode decomposition as a least-squares fit on a functax basis; shares its core with row 19 |
| 17 | Lie–Trotter and Strang splitting as a composer | [9](xref:geoknowledge#course-operators-ch9) | each splitting is written by hand; integrix has IMEX and split-explicit steppers | integrix.march, a composer that takes two steppers and a scheme |
| 18 | Coupling components across an interface | [9](xref:geoknowledge#course-operators-ch9) | sesmax components; no general coupler | sesmax-core |
| 19 | Dynamic mode decomposition | [11](xref:geoknowledge#course-operators-ch11) | no home | functax.project, beside the EOF bases that are its POD modes |
| 20 | Galerkin reduced models over POD modes | [11](xref:geoknowledge#course-operators-ch11) | functax has the EOF modes; nothing projects a model onto them | sesmax, a reduced component built from a full one and functax's modes |
| 21 | DeepONet | [12](xref:geoknowledge#course-operators-ch12) | no home | geonnax.operators |
| 22 | Kernel and graph neural operators, message passing | [12](xref:geoknowledge#course-operators-ch12) | no home | geonnax.operators, a layer on integrix's `IntegralOperator` with a learned kernel (needs I1) |
| 23 | SMC, particle filters and ABC | [14](xref:geoknowledge#course-operators-ch14) | no home | SMC and particle filters: designed and accepted in filterax's SMC design (4 Dec 2026), with resampling in integrix; ABC and neural posterior estimation still open, in vardax on gauss\_flows conditioners |
| 24 | Tomography and first-kind equations | [14](xref:geoknowledge#course-operators-ch14) | the operator would come from I1 and the regularised solve from argminax; nothing joins them | a worked recipe in argminax's docs, not a new module |
| 25 | Optimal experimental design, including revisit planning | [15](xref:geoknowledge#course-operators-ch15) | no home | argminax for the expected-utility maths; plumax.population for when to revisit a source to pin down its persistence |

(design-operator-gaps-priority-3-deferred-until-a-consumer-appears)=
## Priority 3: deferred until a consumer appears

Seven gaps with no application in the stack that needs them. Reserve the names, write nothing yet.

| # | Gap | Ch. | Today | Waits for |
| --- | --- | --- | --- | --- |
| 26 | Finite elements | [2](xref:geoknowledge#course-operators-ch2) | no home | an ice-sheet or solid-earth model in GeoModels |
| 27 | Z-transform frequency responses | [4](xref:geoknowledge#course-operators-ch4) | functax designs Butterworth and FIR filters but cannot evaluate their response | a filter-design consumer (F4) |
| 28 | Laplace transform and its numerical inverse | [4](xref:geoknowledge#course-operators-ch4) | no home | a consumer of transfer functions in continuous time (F4) |
| 29 | Radon transform | [4](xref:geoknowledge#course-operators-ch4) | no home | limb sounding or multi-angle plume tomography (F4) |
| 30 | Resolvents | [7](xref:geoknowledge#course-operators-ch7) | no home; a shifted solve in gaussx would compute one | a spectral analysis of a model's linear modes |
| 31 | Homogenisation and Mori–Zwanzig memory terms | [10](xref:geoknowledge#course-operators-ch10) | no home; sesmax's subgrid residual covers the memoryless closure | a closure that needs memory, which would build on row 15 |
| 32 | Tensor decompositions | [11](xref:geoknowledge#course-operators-ch11) | no home | a reduced model whose state is naturally a tensor |

(design-operator-gaps-corrections-to-the-first-version)=
## Corrections to the first version

The first version of this doc was built from the lens pages, which predate several libraries. Reading the repositories showed these exist:

| Listed as missing | What exists |
| --- | --- |
| Smoothing and convolution filters | functax.filter: Gaussian, box, FFT, band-pass, median, bilateral, and FIR and Butterworth design (only the adjoints are missing, row 1) |
| Conservative regridding | functax.interp `Conservative` |
| Composition of plans | functax.interp `compose` and `outer @ inner` |
| Bayesian quadrature | integrix.expect `bayes_quad` |
| An ODE filter | integrix.march `ODEFilter` |
| Fixed points and Newton–Krylov | integrix's IMEX stages use optimistix's Newton with a lineax GMRES inner solve; argminax.adjoint differentiates fixed points implicitly |
| Learned closures | sesmax\_param: the subgrid residual a closure is fitted to, Smagorinsky and learned eddy viscosities |
| Emulators | plumax's Lagrangian `FootprintEmulator` |
| Point processes and thinning | pyrox-xtreme: Poisson, renewal, Hawkes, marked and spatio-temporal processes, `ThinningProcess` |
| Persistence and total emissions | plumax.population: ten probability-of-detection models, persistency metrics, total emissions with the missing-mass correction |

Two items of the first version are now out of scope rather than missing: the boundary between functax and integrix (functax holds rules as data and integrix sums them, already settled) and fixed points as a chapter of their own (they are a topic of chapter 6).

:::{admonition} Sources and status
:class: dropdown
From the Claude Doc "Operator curriculum: what GeoStack is missing" of 2026-12-04, converted on 8 December 2026.
Every section, table and code block of the doc is here, in its order; its tables keep their rows and numbering, and each chapter number links to that chapter of the Operators course.
Not linked, because their pages are not on this site yet: nothing.
:::
