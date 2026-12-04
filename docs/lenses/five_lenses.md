---
title: "Five lenses on the stack"
subtitle: "GeoStack · design note · 1 December 2026"
short_title: "Five lenses"
description: "Five lenses read the same stack: the data levels say what a dataset is, numerical methods how to compute on it, mathematical modelling how a model is built and improved, scientific ML how to learn parts of it, and data engineering how all of it runs at scale. Each lens has its own page; this one maps them and gives the order to read them in."
label: "lens-five-lenses"
date: "2026-12-01"
---

+++ {"part": "abstract"}

Five lenses read the same stack: the data levels say what a dataset is, numerical methods how to compute on it, mathematical modelling how a model is built and improved, scientific ML how to learn parts of it, and data engineering how all of it runs at scale. Each lens has its own page; this one maps them and gives the order to read them in. The five applications the stack exists for have [pages of their own](#app-application-stack). In every lens each step is coloured by the shelf it lands on, the colours fall in the same order, and that order is the seam the layers follow.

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

::::::{grid} 1 1 2 2

:::::{div}
:class: gs-shelf gs-shelf-describe
::::{card} Numerical methods
:link: numerical_methods.md
<span class="gs-art">Logic</span>
Thirty chapters: foundations, then the forward model (the equation, geometry, space, other coordinates, time, stepping), then inverse problems. With the quadrivium.
::::
:::::

:::::{div}
:class: gs-shelf gs-shelf-fit
::::{card} Scientific ML
:link: scientific_ml.md
<span class="gs-art">Logic</span>
Goulet's arc in five parts: representation; the model, how uncertainty is held; the problem, a target solved exactly, approximately or amortized; physics in the loop; evaluate and decide.
::::
:::::

:::::{div}
:class: gs-shelf gs-shelf-physics
::::{card} Mathematical modelling
:link: mathematical_modelling.md
<span class="gs-art">Logic</span>
The modelling loop from system to decision, and the six-step cycle from simple model to amortized inference.
::::
:::::

:::::{div}
:class: gs-shelf gs-shelf-data
::::{card} Data levels
:link: data_levels.md
<span class="gs-art">Grammar</span>
L0 telemetry to L5 derived products: each arrow a named step, and the carrier switch between L2 and L3.
::::
:::::

:::::{div}
:class: gs-shelf gs-shelf-orch
::::{card} Data engineering
:link: data_engineering.md
<span class="gs-art">Grammar</span>
Find, process, deliver: geotoolz from search to publish, and the carriers that flow between the steps.
::::
:::::

:::::{div}
:class: gs-shelf gs-shelf-assemble
::::{card} Application stack
:link: ../applications/application_stack.md
<span class="gs-art">Rhetoric</span>
Five applications, each with its own page and benchmark suite: sources from retrieval to persistence, the ocean surface, sensor fusion, land extremes and calibration.
::::
:::::

:::::{div}
:class: gs-shelf gs-shelf-orch gs-wide
::::{card} GeoBench
:link: geobench.md
<span class="gs-art">Rhetoric · where the lenses become evidence</span>
A benchmark as an experiment on methods: four primitives (interpolation, state estimation, forecasting, learning a map) for four activities, honest references and what a score can see, the cell and the card, then 41 cards, the workspace and the build order.
::::
:::::

::::::

(lens-five-lenses-reading-path)=
## Reading path

The lenses are not independent: each one leans on the ones before it. Read in this order, every page uses ideas an earlier page has already set up, with three exceptions marked below.

(fig-lens-five-lenses-reading-path)=
::::{div}
:class: gs-figure

<div class="gs-flow gs-flow-path" aria-label="Reading path">
<div class="gs-step gs-step-none"><span class="gs-num">0</span><a class="gs-name" href="#why">Why</a><span class="gs-q">the problems the stack exists for</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-data"><span class="gs-num">1</span><a class="gs-name" href="#lens-data-levels">Data levels</a><span class="gs-q">what the data is</span><span class="gs-ahead">looks ahead to 5</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-num">2</span><a class="gs-name" href="#lens-numerical-methods">Numerical methods</a><span class="gs-q">how to compute on it</span><span class="gs-ahead">looks ahead to 5</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-physics"><span class="gs-num">3</span><a class="gs-name" href="#lens-mathematical-modelling">Mathematical modelling</a><span class="gs-q">how a model is built and improved</span><span class="gs-ahead">looks ahead to 4</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-fit"><span class="gs-num">4</span><a class="gs-name" href="#lens-scientific-ml">Scientific ML</a><span class="gs-q">how to learn parts of a model</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-orch"><span class="gs-num">5</span><a class="gs-name" href="#lens-data-engineering">Data engineering</a><span class="gs-q">how all of it runs at scale</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-assemble"><span class="gs-num"></span><span class="gs-name"><a href="#app-application-stack">Applications</a> and <a href="#lens-geobench">GeoBench</a></span><span class="gs-q">where the lenses meet</span></div>
</div>

:::{div}
:class: gs-figcap
Read top to bottom. Each stop is coloured by the shelf its lens lands on, as on the cards above; the tags mark the three places a page looks ahead, listed below the table.
:::
::::

| Stop | Question it answers | Start with | Then | You can now |
|---|---|---|---|---|
| **0 · Why** | What problems is this for, and why are they hard? | [What the stack is for](#why) | the [application stack](#app-application-stack) | say what a methane plume, an ocean state or a heat extreme asks of the data, without any method |
| **1 · Data levels** | How far has a dataset come from the instrument? | [Data levels](#lens-data-levels) | [Processing levels](#bg-processing-levels) | place any dataset on L0–L5 and name the operator on each arrow |
| **2 · Numerical methods** | How do we compute on a field? | [Numerical methods](#lens-numerical-methods) | | read a forward model as primitives, then run it backwards |
| **3 · Mathematical modelling** | How does a model improve? | [Mathematical modelling](#lens-mathematical-modelling) | [The modeling cycle](#bg-modeling-cycle), then its three examples: [retrieval](#bg-cycle-retrieval), [quantification](#bg-cycle-quantification), [persistency](#bg-cycle-persistency) | tell a random misfit from a systematic one, and say which loop it sends you round |
| **4 · Scientific ML** | Which parts of a model can be learned, and how do we check them? | [Scientific ML](#lens-scientific-ml) | | place an emulator, an amortised estimator or a learned closure in the six-step cycle |
| **5 · Data engineering** | How does any of this run on real archives? | [Data engineering](#lens-data-engineering) | data structures (carrier arrays, carrier trees, to come); code organisation ([role ladder](#bg-role-ladder), rung by rung and roles to come); storage ([object storage](#bg-object-storage), [formats](#bg-storage-formats), [databases and catalogs](#bg-databases-catalogs), [versions](#bg-versions-identity)); compute ([pipeline](#bg-geo-pipeline), [parallelism](#bg-parallelism), [backends](#bg-backends-apis)) | take a method from a notebook to a versioned product someone else can find |
| **Then** | Where do the lenses meet? | [Application stack](#app-application-stack) and its five applications | [GeoBench](#lens-geobench) | read an application, or a benchmark card, as a path through all five lenses |

Why this order:

- **Why comes before anything.** The lenses are answers; stop 0 states the questions. It shows the applications and what a benchmark would have to test, without methods, so every later page has a reason to exist.
- **Data levels come first among the lenses** because every other lens acts on a level: a method takes data at one level and returns it at the next.
- **Numerical methods before modelling.** The modelling cycle runs forward models and solves inverse problems; numerical methods is where both are built.
- **Modelling before scientific ML.** The cycle says *why* you need an emulator or an amortised estimator (steps 3 to 5); scientific ML says *how* to build one.
- **Data engineering last.** It is the floor the others stand on, but most readers arrive for the science; by stop 5 they know what has to be stored, versioned and scaled.

Three places look ahead, and that is deliberate:

1. Part 2 of [Processing levels](#bg-processing-levels) shows the engineering under every level. Read it as a preview; stop 5 covers each piece.
2. The [modeling cycle](#bg-modeling-cycle)'s emulator steps name tools that [scientific ML](#lens-scientific-ml) builds.
3. [Numerical methods](#lens-numerical-methods) names the carriers (DimArray, CField, GeoArray) that stop 5 defines.

Shortcuts: an engineer can read stop 0, then 1, then 5. A scientist can stop after 4 and come back to 5 when the method has to scale.

(lens-five-lenses-trivium)=
## Trivium: what the lenses ask

The medieval arts of language as a map of the lenses, not a set of new names: grammar names things, logic reasons from them, rhetoric convinces someone else. The cards above carry the art each lens serves. Its other half, the quadrivium, maps the numerical-methods chapters and lives [on that page](#lens-numerical-methods).

(fig-lens-five-lenses-3)=
::::{div}
:class: gs-figure

<div class="gs-flow gs-flow-trivium" aria-label="The trivium as a map of the lenses">
<div class="gs-flow-title">Trivium · the arts of language</div>
<div class="gs-step gs-step-none"><span class="gs-name">Grammar</span><span class="gs-q">naming, so nothing is misread</span><span class="gs-libs">data levels · data engineering · carriers · notation</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">Logic</span><span class="gs-q">what follows from what</span><span class="gs-libs">numerical methods · scientific ML · modelling cycle</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none gs-step-dashed"><span class="gs-name">Rhetoric</span><span class="gs-q">convincing someone else</span><span class="gs-libs">evaluation · decisions · publishing · mostly gaps</span></div>
</div>

:::{div}
:class: gs-figcap
Read top to bottom, as the curriculum was taught. Rhetoric is dashed because it is mostly gaps.
:::
::::

| Art | Asks | Here | State |
|---|---|---|---|
| **Grammar** | What is this, and where? | data levels, carriers, data engineering; the notation standard | strong every value carries its level, grid and stagger |
| **Logic** | What follows from it? | numerical methods, scientific ML, mathematical modelling | strong forward models, inference, the six-step cycle |
| **Rhetoric** | Why should anyone believe it? | evaluation and benchmarks, decisions, publishing; the applications | thin evaluation is split ([scientific-ML note 3](#lens-scientific-ml)), decisions have no home ([scientific-ML note 5](#lens-scientific-ml)), commit and publish are proposals ([data engineering](#lens-data-engineering), steps 9 and 10) |

- **Grammar comes first because information is relational.** "3.14" is not information until it is streamflow in m³/s; data says something only about a named quantity in a context (H. V. Gupta, 2017 Horton Lecture). Carriers, units and data levels are that context.
- **Rhetoric is the stack's weakest third.** It names things well and reasons about them well; showing others the result is where the open notes cluster.

(lens-five-lenses-across-the-lenses)=
## Across the lenses

The colours fall in the same order in every method lens: describe, fit, physics, assemble, orchestrate, with data entering from GeoStack. Under the three method lenses, nothing in GeoNumerics, GeoStack or GeoModels sits on the wrong shelf. Each page numbers its own notes. Numerical methods has two, both gaps (finite elements, probabilistic numerics), and marks smaller gaps on its rows. Scientific ML has seven: four on how the Core repos split, and three gaps (decisions, probabilistic solvers, and SMC and simulation-based inference). The modelling cycle's one note is the evaluation split, scientific-ML note 3 seen from the loop. The data levels place every dataset and every step on one scientific axis from L0 to L5, and data engineering is the floor the others stand on: the steps marked D are its steps, and only commit and publish are still proposals. The applications, with their own notes, are on [the application pages](#app-application-stack).

:::{admonition} Sources and status
:class: dropdown
Shelves as on the [Layer Map](../design/stack_layer_map.md) (geostack PR #331). "Inherited" marks libraries the stack uses but does not contribute to. meshax is a placeholder with no code yet. The numerical-methods curriculum takes X.-S. Yang, *Mathematical Modelling for Earth Sciences* (Dunedin Academic Press, 2008), as its starting point, with P. Hennig, M. A. Osborne and H. P. Kersting, *Probabilistic Numerics* (Cambridge University Press, 2022) for its probabilistic counterparts. The scientific-ML curriculum follows the arc of J.-A. Goulet, *Probabilistic Machine Learning for Civil Engineers* (MIT Press, 2020), the six-step cycle and the data levels from geostack's `six-step-cycle` and `data-levels` skills, and part III after O. Simeone, *Machine Learning for Engineers* (Cambridge University Press, 2022).
:::
