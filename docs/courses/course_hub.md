---
title: "Computing for geoscience: thirteen courses, five applications"
subtitle: "GeoStack · courses · 5 December 2026"
short_title: "GeoStack courses"
description: "Thirteen courses in four layers (foundations, theory, computing, delivery), each with a running example of its own from one of the GeoStack applications: methane from the Permian Basin, the ocean surface over the Gulf Stream and the Mediterranean, land heat extremes in Spain, and sensor fusion. This page draws the whole set, places each course on the data levels and the trivium, says who owns which topic, and gives reading orders."
label: "course-hub"
date: "2026-12-05"
keywords: ["courses", "curriculum", "GeoStack", "data levels", "capstones"]
numbering:
  figure: true
  table: true
---

+++ {"part": "abstract"}

Thirteen courses, each with a {term}`running example` of its own from one of the GeoStack applications: methane from the Permian Basin (maths, operators, modelling, data structures, orchestration, geo-apps), the ocean surface over the Gulf Stream and the Mediterranean (geospatial, numerical methods, scientific ML, algorithms), land heat extremes in Spain (databases, visualisation and communication) and sensor fusion (engineering).
Two are foundations (Maths for Earth Scientists and [geospatial foundations](#course-geospatial)); four are theory (operators, numerical methods, scientific ML and mathematical modelling); five are computing, each looking at the same pipeline from one side: what it holds (data structures), computes (algorithms), keeps and finds (databases), runs (orchestration), and the code that does it (engineering); and two are delivery: how results are shown (visualisation and communication) and served to people who act on them (geo-apps and serving).
The first four computing courses map onto the ten steps of the [data-engineering lens](#lens-data-engineering); the orchestration course draws that map.
The {term}`capstone bank` gives every course a project in each of the GeoStack applications.

+++

(course-hub-set)=
## The whole set

Read top to bottom: each layer builds on the ones above it.
Every course has the same shape: a running example, a contents strata, chapters with folded sketches, and a {term}`capstone`.

(fig-course-hub-set)=
::::{div}
:class: gs-figure

<div class="gs-co-set" aria-label="The thirteen courses in four layers, foundations first">
<div class="gs-co-row"><div class="gs-co-rowlabel"><span>Foundations</span><span class="gs-co-rowsub">the maths</span></div><div class="gs-co-tiles">
<div class="gs-co-tile gs-co-dom"><span class="gs-co-tkind">course 1</span><span class="gs-co-tname">Maths for Earth Scientists</span><span class="gs-co-tgloss">undergraduate maths from real problems; source of the anchor methane example</span></div>
<a class="gs-co-tile gs-co-clo" href="#course-geospatial"><span class="gs-co-tkind">course 2</span><span class="gs-co-tname">Geospatial foundations</span><span class="gs-co-tgloss">the Earth's shape, datums, CRSs, georeferencing, sensor geometry, time</span></a>
</div></div>
<div class="gs-arrow"><span class="gs-arrow-label">feeds</span></div>
<div class="gs-co-row"><div class="gs-co-rowlabel"><span>Theory</span><span class="gs-co-rowsub">the objects and methods</span></div><div class="gs-co-tiles">
<div class="gs-co-tile gs-co-sol"><span class="gs-co-tkind">course 3</span><span class="gs-co-tname">Operators</span><span class="gs-co-tgloss">the parts every model and inversion is built from</span></div>
<div class="gs-co-tile gs-co-tra"><span class="gs-co-tkind">course 4</span><span class="gs-co-tname">Numerical methods</span><span class="gs-co-tgloss">discretising and stepping: uncertainty on the computation</span></div>
<div class="gs-co-tile gs-co-int"><span class="gs-co-tkind">course 5</span><span class="gs-co-tname">Mathematical modelling</span><span class="gs-co-tgloss">the modelling cycle: from a question to a model you can defend, and when to revise it</span></div>
<div class="gs-co-tile gs-co-lrn"><span class="gs-co-tkind">course 6</span><span class="gs-co-tname">Scientific ML</span><span class="gs-co-tgloss">inference and learning, validated and calibrated: uncertainty on the world</span></div>
</div></div>
<div class="gs-arrow"><span class="gs-arrow-label">feeds</span></div>
<div class="gs-co-row"><div class="gs-co-rowlabel"><span>Computing</span><span class="gs-co-rowsub">the code and the data</span></div><div class="gs-co-tiles">
<div class="gs-co-tile gs-co-dif"><span class="gs-co-tkind">course 7</span><span class="gs-co-tname">Data structures</span><span class="gs-co-tgloss">what the pipeline holds</span></div>
<div class="gs-co-tile gs-co-lin"><span class="gs-co-tkind">course 8</span><span class="gs-co-tname">Algorithms</span><span class="gs-co-tgloss">what it computes and how fast</span></div>
<div class="gs-co-tile gs-co-cov"><span class="gs-co-tkind">course 9</span><span class="gs-co-tname">Databases</span><span class="gs-co-tgloss">where data is kept, found and served</span></div>
<div class="gs-co-tile gs-co-par"><span class="gs-co-tkind">course 10</span><span class="gs-co-tname">Orchestration</span><span class="gs-co-tgloss">running it many times, reliably</span></div>
<div class="gs-co-tile gs-co-int"><span class="gs-co-tkind">course 11</span><span class="gs-co-tname">Engineering</span><span class="gs-co-tgloss">the code: tested, packaged, shipped</span></div>
</div></div>
<div class="gs-arrow"><span class="gs-arrow-label">feeds</span></div>
<div class="gs-co-row"><div class="gs-co-rowlabel"><span>Delivery</span><span class="gs-co-rowsub">to people</span></div><div class="gs-co-tiles">
<div class="gs-co-tile gs-co-comp"><span class="gs-co-tkind">course 12</span><span class="gs-co-tname">Visualisation and communication</span><span class="gs-co-tgloss">perception, colour, honest maps, uncertainty on display, figures as code, static reports</span></div>
<div class="gs-co-tile gs-co-per"><span class="gs-co-tkind">course 13</span><span class="gs-co-tname">Geo-apps and serving</span><span class="gs-co-tgloss">the read/write web boundary: direct reads, thin APIs, identity, validation and the loop back</span></div>
</div></div>
</div>

:::{div}
:class: gs-figcap
The thirteen courses in their four layers, read top to bottom; each layer feeds the ones below it.
:::
::::

:::{table} What each course owns, and whom it hands on to.
:label: tbl-course-hub-owns
| Layer | Course | Owns | Hands on to |
| --- | --- | --- | --- |
| Foundations | Maths for Earth Scientists | algebra to PDEs, probability and inverse problems, each from a real problem | every course; the anchor methane example and the Permian Methane Budget capstone |
| Foundations | [Geospatial foundations](#course-geospatial) | the concepts and their traps: ellipsoid and geoid, datums and frames, CRSs and axis order, projections for computing, georeferencing, sensor geometry, resampling, time, metadata conventions | data structures (storing CRSs and grids), algorithms (reprojection, spatial search), databases (spatial indexes and queries) |
| Theory | Operators | what a forward model is made of; adjoints, solution operators, learned operators, inversion | numerical methods (how to apply them), algorithms (how fast), scientific ML (what to learn) |
| Theory | Numerical methods | discretisation, time stepping, adaptive refinement, optimisation algorithms | algorithms (cost), orchestration (running them) |
| Theory | Mathematical modelling | the modelling cycle: question, hypothesis ladder, the six steps, twins and references, model choice | operators and numerical methods (what to build), scientific ML (how to fit it), GeoBench (how to score it) |
| Theory | Scientific ML | representation, models, inference, physics in the loop, evaluation, decisions, ML methodology | orchestration (training, serving, evaluation runs), GeoBench |
| Computing | Data structures, algorithms, databases, orchestration, engineering | held, computed, kept, run, and the code that does it | each other, by the boundaries tables on each page |
| Delivery | Visualisation and communication | perception and colour, honest maps, uncertainty on display, figures rebuilt by the pipeline, static web reports | geo-apps and serving (encodings), reviewers and decision-makers |
| Delivery | Geo-apps and serving | the read/write web boundary: direct reads, browser compute, thin APIs, dynamic tiling, identity, signed URLs, licences, validation and concurrent writes, watchlists, the feedback loop | the geoapps platform; vetted labels back to databases, orchestration, scientific ML and GeoBench |
:::

No gap stays open between layers: geospatial practice has its own course, and decisions (the value of information) are scientific-ML chapter 20.

(course-hub-levels)=
## Processing levels: where each course acts

The GeoStack lenses describe every product by its {term}`data level`, from L0 raw counts to L5 derived quantities, and every step by the operation that moves data up a level.
The carrier changes with it: swaths at the bottom, grids in the middle, tables at the top.
Each course teaches some of these transitions; the [data levels lens](#lens-data-levels) draws the chain:

:::{embed} #fig-lens-data-levels-3
:::

:::{table} Each transition between data levels, and the courses that teach it.
:label: tbl-course-hub-levels
| Transition | What changes | Kind of operation | Carrier | Taught in |
| --- | --- | --- | --- | --- |
| L0 → L1, calibrate and geolocate | counts become radiances on located pixels | pointwise calibration; viewing geometry | swath | [geospatial foundations](#course-geospatial) (georeferencing, sensor geometry); data structures (carriers); orchestration (ingest) |
| L1 → L2, retrieve | radiance becomes a geophysical quantity per pixel | inverse of a forward model, nonlinear, pixel by pixel | swath | operators (forward models, adjoints); maths (inverse problems); scientific ML (inference); algorithms (cost) |
| L2 → L3, grid | scattered pixels become cells on a fixed grid | resampling and aggregation; change of support | swath → grid | [geospatial foundations](#course-geospatial) (resampling); algorithms (space); data structures (grids, trees) |
| L3 → L4, map | gaps are filled into a complete field with an uncertainty | state estimation: OI, 4D-Var, learned mapping | grid | scientific ML; operators (covariance, solution operators); numerical methods (solvers) |
| L4 → L4, forecast | the field is stepped past the data | solution operator or its emulator | grid | numerical methods (stepping); operators (learned operators); orchestration (cycles) |
| L4 → L5, derive | fields become events, totals and statistics | detection, aggregation, point processes, extremes | grid → tables | algorithms (detection); databases (event tables); scientific ML (extremes, budgets); visualisation (showing them) |
:::

For the Permian: L1 EMIT radiances, L2 enhancement per pixel, L3 plume masks, L4 emission rates, L5 the persistence and the yearly total.

(course-hub-trivium)=
## Grammar, logic, rhetoric

The lenses' [trivium](#lens-five-lenses-trivium) is a second way to group the same courses: grammar is the vocabulary (the objects and how they are written down), logic is reasoning with them (models, methods and inference), and rhetoric is making a result stand up in front of others (served, run, shipped and shown).

:::{table} The courses grouped by the trivium.
:label: tbl-course-hub-trivium
| Part | Question | Courses |
| --- | --- | --- |
| Grammar | What are the objects, and how are they written down? | Maths for Earth Scientists, [geospatial foundations](#course-geospatial), data structures, operators |
| Logic | How do we reason with them: which model, which method, which inference? | mathematical modelling, numerical methods, algorithms, scientific ML |
| Rhetoric | How does the result reach others and hold up there? | databases (served), orchestration (rerun), engineering (shipped), visualisation and communication (shown), geo-apps and serving (served and acted on) |
:::

(course-hub-capstones)=
## Capstones and campaigns

Every course ends in a {term}`capstone`: its row in a {term}`campaign`.
A campaign works one GeoStack application through six {term}`phases <phase>` (explore, reference, learn, monitor, attribute, analyse), with its own data, model, pipeline and app at each phase.
The capstone bank is the entry point; the methane, land-extremes and ocean-surface campaigns are written out, and the tech stack page lists the libraries behind them and which course meets which.
Every project is scored against a [GeoBench](#lens-geobench) card, and can be climbed from an identical twin to real data with an independent reference.

(course-hub-courses)=
## All courses

In the order of the layers, foundations first.

::::::{grid} 1 1 2 2

:::::{div}
:class: gs-co-card gs-co-dom
::::{card} 1 · Maths for Earth Scientists
:footer: Start with Module 0, the computational lab.
**Which mathematics does the Permian methane problem need, from algebra to PDEs and inverse problems?**

<span class="gs-art">16 modules · capstone · foundations</span>

- Algebra, functions, scales
- Geometry, waves and map projections
- Calculus and error
- Vectors, matrices and networks
- Differential equations
- Probability, statistics and inverse problems
::::
:::::

:::::{div}
:class: gs-co-card gs-co-clo
::::{card} 2 · Geospatial foundations
:link: #course-geospatial
:footer: Start with chapter 4, coordinate reference systems in practice.
**Where and when, exactly: the Earth's shape, coordinates, sensor geometry and time that every other course leans on.**

<span class="gs-art">17 chapters · 14 core · 5 parts · foundations</span>

- The Earth's shape: ellipsoid, geoid, heights, datums
- Coordinates: CRSs and axis order, projections, geodesics, local frames
- Rasters and sensors: georeferencing, viewing geometry, terrain, resampling
- Time: UTC, TAI and GPS time, the Sun's position
- Describing and checking: CF metadata, global grids, position error
::::
:::::

:::::{div}
:class: gs-co-card gs-co-sol
::::{card} 3 · Operators
:footer: Start with chapter 0, operator properties.
**What are forward models, learned models and inversions made of?**

<span class="gs-art">16 chapters · 14 core · 4 parts · theory</span>

- Core operators: properties, linear, local, non-local, transforms, change of domain, nonlinear
- Composite operators: solution operators, covariance and point processes, composition, closures
- Approximating and learning: reduced-order, neural operators, emulators
- Inverting: inverse operators, optimisation as an operator
::::
:::::

:::::{div}
:class: gs-co-card gs-co-tra
::::{card} 4 · Numerical methods
:footer: Start with chapter 1, calculus and changes of variables.
**How are operators discretised, stepped and solved, and how is the forward model run backwards?**

<span class="gs-art">30 chapters · 25 core · 6 parts · theory</span>

- Foundations: autodiff, linear algebra, approximation, quadrature, transforms, probability, random fields
- The equation and its geometry
- Space and other coordinates: FD, FV, spectral, FE, particles, spectral and angular axes
- Time: sampling, frequency, steppers, splitting, stochastic stepping
- Solve and verify
- Inverse problems: optimisation, adjoints, variational and sequential DA, UQ, calibration
::::
:::::

:::::{div}
:class: gs-co-card gs-co-int
::::{card} 5 · Mathematical modelling
:footer: Start with chapter 1, the modelling cycle.
**How do you go from a question to a model you can defend, and know which part to revise when it fails?**

<span class="gs-art">21 chapters · all core · 6 parts · theory</span>

- What a model is for: the question, the cycle, scaling
- The first model: budgets, a simple plume, the sensor, error models
- Comparing with data: random or systematic, inner and outer loops, the hypothesis ladder, identifiability
- Trust: twins, the oracle, validation designs
- Fast without wrong: emulator, emulator inference, amortized inference, improve
- Three worked cycles: retrieval, quantification, persistency
::::
:::::

:::::{div}
:class: gs-co-card gs-co-lrn
::::{card} 6 · Scientific ML
:footer: Start with chapter 16, validation without leakage, if you already train models.
**How do we learn from geoscience data honestly: which model, which inference, and how do we know it worked?**

<span class="gs-art">21 chapters · 19 core · 7 parts · theory</span>

- Foundations: data, physics, uncertainty; probability as a language
- Representation: bases, kernels, networks
- The model: one Gaussian in four forms, beyond, families
- The problem: estimation, learning, bilevel; exact, approximate, amortized inference; probabilistic numerics
- Physics in the loop: differentiable physics, hybrids
- Methodology: labels and validation without leakage, shift, calibration
- Evaluate and decide: scores, value of information
::::
:::::

:::::{div}
:class: gs-co-card gs-co-dif
::::{card} 7 · Data structures
:footer: Start with chapter 0, the data levels, and chapter 4, the carriers.
**What does the pipeline hold, and what does each operation on it cost?**

<span class="gs-art">22 chapters · 18 core · 6 parts · computing</span>

- Foundations: data levels, memory, linear structures
- Arrays and the six carriers
- Geometry and discretisation
- Lookup and order
- Time and hierarchy
- On disk, across devices, inside solvers
::::
:::::

:::::{div}
:class: gs-co-card gs-co-lin
::::{card} 8 · Algorithms
:footer: Start with chapter 2, scale and resolution, which every axis needs.
**What does the pipeline compute, and how fast?**

<span class="gs-art">25 chapters · 17 core · 7 parts · computing</span>

- Foundations: cost, quantities, scale, strings
- Space
- Time
- Spectra and variables
- Couplings of space and time
- Fields and distributions
- Parallel and streaming algorithms
::::
:::::

:::::{div}
:class: gs-co-card gs-co-cov
::::{card} 9 · Databases
:footer: Start with chapter 1, the operations side by side in SQL and pandas.
**Where is data kept, how is it found, and how does it stay correct while it changes?**

<span class="gs-art">26 chapters · 20 core · 6 parts · computing</span>

- Foundations: tables, operations, schemas
- Spatiotemporal data models
- Querying
- Storage and indexing
- Change and correctness
- Storage containers, catalogues and serving
::::
:::::

:::::{div}
:class: gs-co-card gs-co-par
::::{card} 10 · Orchestration
:footer: Start with chapter 2, the jit boundary.
**How does the computation run many times, on many machines, reliably?**

<span class="gs-art">21 chapters · 15 core · 6 parts · computing</span>

- Foundations: many runs, the machine, the jit boundary
- The Process steps
- Parallel runtimes
- Pipelines
- Reliability
- Evaluation and serving
::::
:::::

:::::{div}
:class: gs-co-card gs-co-int
::::{card} 11 · Engineering
:footer: Start with chapter 5, testing numerical code.
**How is the code that does all this tested, packaged, shipped and kept working?**

<span class="gs-art">22 chapters · 17 core · 6 parts · computing</span>

- Foundations: version control, packaging, environments
- Correctness: numerical, property and stochastic tests
- Design: interfaces, versions, docs
- Automation: CI, releases, benchmarks
- Deployment: images, infrastructure, canaries, supply chain
- Many packages and open source
::::
:::::

:::::{div}
:class: gs-co-card gs-co-comp
::::{card} 12 · Visualisation and communication
:footer: Start with chapter 2, colour.
**A figure is a measurement instrument: how do you show results, and how sure you are, honestly?**

<span class="gs-art">15 chapters · all core · 5 parts · for everyone</span>

- Seeing: channels, colour, honest maps
- Uncertainty: two kinds; fields, series, extremes
- Figures as code, rebuilt by the pipeline
- Static web reports with no server
- Three readers; accessibility
::::
:::::

:::::{div}
:class: gs-co-card gs-co-per
::::{card} 13 · Geo-apps and serving
:footer: Start with chapter 0, the seam.
**Where does the compute live, and how do people safely read, decide and write?**

<span class="gs-art">19 chapters · all core · 6 parts · for builders</span>

- The seam: browser or thin server; HTTP for geo
- Direct reads: browser layouts, DuckDB-Wasm, GPU maps
- A thin server: contracts, tiling, stateless
- Identity, signed URLs, licences
- The apps that write: validation, concurrent writes, attribution, research
- Watchlists, the loop back down, running it
::::
:::::

::::::

(course-hub-shared)=
## What every course shares

A running example per course
: Each course follows one example from a GeoStack application, drawn as a scene at the top with six numbered {term}`stages <stage>`; every chapter names the stages it serves, every {term}`build step` works on that example's data, and the capstone is the course's cell in the capstone bank. The methane story from Maths for Earth Scientists is the anchor, told at the top of the methane campaign.

One data-level ladder
: Data levels are the first GeoStack lens; every chapter is tagged with the transitions it serves: retrieve, grid, map, forecast, derive. Raster carriers hold L0 to L2, and xarray holds L3 to L5.

One theme across every axis: scale
: Introduced early (algorithms chapter 2, data structures chapter 0), returned to as hierarchical and learned methods (algorithms chapter 18), and carried on every chapter as an "Across scales" or "Scaling out" line.

One page shape
: A contents strata, the chain the running example follows, a table from a traditional course to the chapters with free resources, and chapters with a lead, concepts, trade-offs, geoscience and ML uses, the chapters each builds on, links to the other courses, a pitfall and a build step.

One code style
: The maths lives in the {term}`sketches <sketch>`, folded under each chapter: a sentence defining every symbol, a shapes header, then above each line its Unicode equation with units in brackets and its shape. Nothing is claimed to run.

Core and elective
: The {term}`core chapters <core chapter>` of each course make up a standard course in that subject with a geoscience tinge; {term}`elective chapters <elective chapter>` serve geoscience data, modelling or platforms.

(course-hub-owners)=
## Who owns what

The same topic appears in several courses from different sides.
Each row says which side each computing course teaches, so nothing is taught twice.

:::{table} Topics shared by the computing courses, and which side each teaches.
:label: tbl-course-hub-owners
| Topic | Data structures | Algorithms | Databases | Orchestration | Engineering |
| --- | --- | --- | --- | --- | --- |
| Arrays | layout, carriers, conversions | operations on them and their cost | datacubes, array stores, Icechunk | streamed, patched, sharded | shape and dtype contracts, tests |
| Trees and indexes | B-trees, spatial trees as structures | searches that use them | indexes on pages, chosen by a planner | — | — |
| Time | time indexes, event tables | irregular series, recursions | time series, valid and transaction time | partitions, cycles, backfills | versions and deprecation timelines |
| Scale | pyramids, global grids | resolution, fast and learned methods | roll-ups, materialised levels | scaling out | from one author to many packages |
| Chunked data | formats and chunk layout | mergeable reductions, scans | object storage and stores | Stream, Split, Combine | — |
| Change | immutable arrays, pytrees | — | transactions, versions | retries, idempotence, provenance | version control, semantic versioning, releases |
| Parallelism | distributed and device arrays | work, span, scans | sharding and replication of data | runtimes, platforms, task graphs | CI matrices |
| Environments and images | — | — | — | recorded in run records, run on platforms | locked, built, tagged |
| Correctness | invariants of a structure | error analysis | constraints on data | retries and idempotence | tests on code |
:::

(course-hub-orders)=
## Reading orders

The standard computer-science sequence
: The core of data structures, then algorithms, then databases, then orchestration, with engineering Parts I and II alongside from the start.

Everyone, first
: [Geospatial foundations](#course-geospatial) chapters [0](#course-geospatial-ch0), [4](#course-geospatial-ch4) and [8](#course-geospatial-ch8) (positions, CRSs, georeferencing), before any computing course.

Research software engineer
: Engineering Parts I to IV; algorithms chapters 0 and 1; orchestration chapters 2 and 16.

Satellite data engineer
: Data structures Parts I and II; databases Parts I and VI; orchestration Parts II and IV.

Numerical modelling
: Maths and operators first; then algorithms chapter 2 and Parts IV and VI; then orchestration Parts I and VI.

Modeller
: Data structures chapters 9, 18 and 21; algorithms Part VI; databases chapter 6; orchestration chapters 14 and 18.

Scientific ML in practice
: Maths Modules 8 and 15, then scientific ML Parts III, IV and VI, with the operators course's Part III for what is learned; then orchestration Part VI.

Analyst and tool builder
: Visualisation and communication Parts I and II, then geo-apps and serving; scientific ML chapter 18 for what uncertainty means before drawing it.

(course-hub-docs)=
## The courses and the rest of the docs

- Maths for Earth Scientists: the mathematics every course assumes, and the source of the anchor methane example and of the Permian Methane Budget.
- [Geospatial foundations](#course-geospatial): where and when, exactly; every computing course leans on it.
- Operators: the objects every forward model, learned model and inversion is built from. Numerical methods applies them, algorithms costs them, scientific ML learns and fits them, orchestration runs them.
- Numerical methods: discretisation, stepping, solving and classical inverse problems, with probabilistic-numerics counterparts; the course form of the [numerical methods lens](#lens-numerical-methods).
- Mathematical modelling: the course form of the [mathematical modelling lens](#lens-mathematical-modelling) and its [modelling cycle](#bg-modeling-cycle): which model, which loop, which referee.
- Scientific ML: the course form of the [scientific ML lens](#lens-scientific-ml).
- The [five lenses](#lens-five-lenses) and the [data-engineering lens](#lens-data-engineering): the design these courses teach towards; [GeoBench](#lens-geobench) for the benchmark cards the courses score against.
- Background pages the chapters lean on: the [geo pipeline](#bg-geo-pipeline), [object storage](#bg-object-storage), [databases and catalogs](#bg-databases-catalogs), [backends and APIs](#bg-backends-apis), [one Jacobian, five ways to use it](#bg-jacobian-products), [kinds and roles](#bg-kinds-and-roles) and the [role ladder](#bg-role-ladder).
- Design pages: the [product catalog](../design/product_catalog.md), [missing operators](../design/missing_operators.md) and [probabilistic numerics](../design/probabilistic_numerics.md).
- The words the courses share: the [course glossary](#course-glossary).

:::{admonition} Sources and status
:class: dropdown
From the artifact "Computing for geoscience: thirteen courses, five applications", the course overview of 5 December 2026, converted on 7 December 2026.
Kept: the whole set as a figure and a table, the data-level transitions, the trivium, the capstones, every course card, what the courses share, who owns what, and the reading orders.
Changed in conversion: the course cards are in course order rather than the artifact's; the "Status" column of the layer table, which said "course" on every row, is dropped; the processing-levels section embeds the data levels lens's figure in place of a one-line ladder; and the "Docs and notes" list keeps only the pages that are on this site.
Not linked yet, because their pages have not moved: the other twelve courses, the capstone bank, the three campaigns and the tech stack.
Left as artifacts, so not listed: the geoapps design doc, the knowledge base, the skill tree audit, meshax, the interpolation package, the filterax and vardax realignment, the numerical methods design doc, the operator curriculum's gap list, the maths curriculum notes, the notation guide, kernels to attention, Navier–Stokes nine ways, dimensionality reduction, the persistency point process, and the drafts the campaigns replaced.
:::
