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
Two are foundations ([Maths for Earth Scientists](#course-maths) and [geospatial foundations](#course-geospatial)); four are theory (operators, numerical methods, scientific ML and mathematical modelling); five are computing, each looking at the same pipeline from one side: what it holds (data structures), computes (algorithms), keeps and finds (databases), runs (orchestration), and the code that does it (engineering); and two are delivery: how results are shown (visualisation and communication) and served to people who act on them (geo-apps and serving).
The first four computing courses map onto the ten steps of the [data-engineering lens](#lens-data-engineering); the orchestration course draws that map.
The [capstone bank](#course-capstone-bank) gives every course a project in each of the GeoStack applications.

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
<a class="gs-co-tile gs-co-dom" href="#course-maths"><span class="gs-co-tkind">course 1</span><span class="gs-co-tname">Maths for Earth Scientists</span><span class="gs-co-tgloss">undergraduate maths from real problems; source of the anchor methane example</span></a>
<a class="gs-co-tile gs-co-clo" href="#course-geospatial"><span class="gs-co-tkind">course 2</span><span class="gs-co-tname">Geospatial foundations</span><span class="gs-co-tgloss">the Earth's shape, datums, CRSs, georeferencing, sensor geometry, time</span></a>
</div></div>
<div class="gs-arrow"><span class="gs-arrow-label">feeds</span></div>
<div class="gs-co-row"><div class="gs-co-rowlabel"><span>Theory</span><span class="gs-co-rowsub">the objects and methods</span></div><div class="gs-co-tiles">
<a class="gs-co-tile gs-co-sol" href="#course-operators"><span class="gs-co-tkind">course 3</span><span class="gs-co-tname">Operators</span><span class="gs-co-tgloss">the parts every model and inversion is built from</span></a>
<a class="gs-co-tile gs-co-tra" href="#course-numerical-methods"><span class="gs-co-tkind">course 4</span><span class="gs-co-tname">Numerical methods</span><span class="gs-co-tgloss">discretising and stepping: uncertainty on the computation</span></a>
<a class="gs-co-tile gs-co-int" href="#course-modelling"><span class="gs-co-tkind">course 5</span><span class="gs-co-tname">Mathematical modelling</span><span class="gs-co-tgloss">the modelling cycle: from a question to a model you can defend, and when to revise it</span></a>
<a class="gs-co-tile gs-co-lrn" href="#course-scientific-ml"><span class="gs-co-tkind">course 6</span><span class="gs-co-tname">Scientific ML</span><span class="gs-co-tgloss">inference and learning, validated and calibrated: uncertainty on the world</span></a>
</div></div>
<div class="gs-arrow"><span class="gs-arrow-label">feeds</span></div>
<div class="gs-co-row"><div class="gs-co-rowlabel"><span>Computing</span><span class="gs-co-rowsub">the code and the data</span></div><div class="gs-co-tiles">
<a class="gs-co-tile gs-co-dif" href="#course-data-structures"><span class="gs-co-tkind">course 7</span><span class="gs-co-tname">Data structures</span><span class="gs-co-tgloss">what the pipeline holds</span></a>
<a class="gs-co-tile gs-co-lin" href="#course-algorithms"><span class="gs-co-tkind">course 8</span><span class="gs-co-tname">Algorithms</span><span class="gs-co-tgloss">what it computes and how fast</span></a>
<a class="gs-co-tile gs-co-cov" href="#course-databases"><span class="gs-co-tkind">course 9</span><span class="gs-co-tname">Databases</span><span class="gs-co-tgloss">where data is kept, found and served</span></a>
<a class="gs-co-tile gs-co-par" href="#course-orchestration"><span class="gs-co-tkind">course 10</span><span class="gs-co-tname">Orchestration</span><span class="gs-co-tgloss">running it many times, reliably</span></a>
<a class="gs-co-tile gs-co-int" href="#course-engineering"><span class="gs-co-tkind">course 11</span><span class="gs-co-tname">Engineering</span><span class="gs-co-tgloss">the code: tested, packaged, shipped</span></a>
</div></div>
<div class="gs-arrow"><span class="gs-arrow-label">feeds</span></div>
<div class="gs-co-row"><div class="gs-co-rowlabel"><span>Delivery</span><span class="gs-co-rowsub">to people</span></div><div class="gs-co-tiles">
<a class="gs-co-tile gs-co-comp" href="#course-visualisation"><span class="gs-co-tkind">course 12</span><span class="gs-co-tname">Visualisation and communication</span><span class="gs-co-tgloss">perception, colour, honest maps, uncertainty on display, figures as code, static reports</span></a>
<a class="gs-co-tile gs-co-per" href="#course-geo-apps"><span class="gs-co-tkind">course 13</span><span class="gs-co-tname">Geo-apps and serving</span><span class="gs-co-tgloss">the read/write web boundary: direct reads, thin APIs, identity, validation and the loop back</span></a>
</div></div>
</div>

:::{div}
:class: gs-figcap
The thirteen courses in their four layers, read top to bottom; each layer feeds the ones below it. Choose a course to read about it.
:::
::::

:::{table} What each course owns, and whom it hands on to.
:label: tbl-course-hub-owns
| Layer | Course | Owns | Hands on to |
| --- | --- | --- | --- |
| Foundations | [Maths for Earth Scientists](#course-maths) | algebra to PDEs, probability and inverse problems, each from a real problem | every course; the anchor methane example and the Permian Methane Budget capstone |
| Foundations | [Geospatial foundations](#course-geospatial) | the concepts and their traps: ellipsoid and geoid, datums and frames, CRSs and axis order, projections for computing, georeferencing, sensor geometry, resampling, time, metadata conventions | data structures (storing CRSs and grids), algorithms (reprojection, spatial search), databases (spatial indexes and queries) |
| Theory | [Operators](#course-operators) | what a forward model is made of; adjoints, solution operators, learned operators, inversion | numerical methods (how to apply them), algorithms (how fast), scientific ML (what to learn) |
| Theory | [Numerical methods](#course-numerical-methods) | discretisation, time stepping, adaptive refinement, optimisation algorithms | algorithms (cost), orchestration (running them) |
| Theory | [Mathematical modelling](#course-modelling) | the modelling cycle: question, hypothesis ladder, the six steps, twins and references, model choice | operators and numerical methods (what to build), scientific ML (how to fit it), GeoBench (how to score it) |
| Theory | [Scientific ML](#course-scientific-ml) | representation, models, inference, physics in the loop, evaluation, decisions, ML methodology | orchestration (training, serving, evaluation runs), GeoBench |
| Computing | Data structures, algorithms, databases, orchestration, engineering | held, computed, kept, run, and the code that does it | each other, by the boundaries tables on each page |
| Delivery | [Visualisation and communication](#course-visualisation) | perception and colour, honest maps, uncertainty on display, figures rebuilt by the pipeline, static web reports | geo-apps and serving (encodings), reviewers and decision-makers |
| Delivery | [Geo-apps and serving](#course-geo-apps) | the read/write web boundary: direct reads, browser compute, thin APIs, dynamic tiling, identity, signed URLs, licences, validation and concurrent writes, watchlists, the feedback loop | the geoapps platform; vetted labels back to databases, orchestration, scientific ML and GeoBench |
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
The [capstone bank](#course-capstone-bank) is the entry point; the [methane](#campaign-methane), [land-extremes](#campaign-land-extremes) and [ocean-surface](#campaign-ocean-surface) campaigns are written out, and the [tech stack](#design-tech-stack) page lists the libraries behind them and which course meets which.
Every project is scored against a [GeoBench](#lens-geobench) card, and can be climbed from an identical twin to real data with an independent reference.

(course-hub-courses)=
## All courses

In the order of the layers, foundations first: for each course, the question it answers, its size, each of its parts with the topics it covers, and where to start.

(course-hub-maths)=
### [1 · Maths for Earth Scientists](#course-maths)

::::{div}
:class: gs-co-course gs-co-dom

> Which mathematics does the Permian methane problem need, from algebra to PDEs and inverse problems?

{span .gs-co-meta}`16 modules · capstone · foundations`

**Algebra and functions.** Modules 1 to 3: the physics of planetary conditions, fluid dynamics and particle settling, and modelling Earth's scales. {span .gs-co-topics}`Algebra, functions, scales.`

**Geometry and waves.** Modules 4 and 5: navigation and crustal geometry, and waves and oscillations. {span .gs-co-topics}`Geometry, waves and map projections.`

**Calculus.** Modules 6, 7 and 9: rates of change, accumulation and the subsurface, and cyclicity and climate. {span .gs-co-topics}`Derivatives, integration, series, Fourier analysis.`

**Vectors, matrices and networks.** Modules 10 to 12: forces and fields, systems and vibrations, and networks, grids and meshes. {span .gs-co-topics}`Vectors, matrices and networks.`

**Differential equations.** Modules 13 and 14: dynamic processes, and heat and diffusion. {span .gs-co-topics}`Ordinary and partial differential equations.`

**Data and computation.** Modules 0, 8 and 15: the computational lab, measurement and error, and randomness, hazard and space. {span .gs-co-topics}`Probability, statistics and inverse problems.`

{span .gs-co-start}`Start here` Module 0, the computational lab.
::::

(course-hub-geospatial)=
### [2 · Geospatial foundations](#course-geospatial)

::::{div}
:class: gs-co-course gs-co-clo

> Where and when, exactly: the Earth's shape, coordinates, sensor geometry and time that every other course leans on.

{span .gs-co-meta}`17 chapters · 14 core · 5 parts · foundations`

**The Earth's shape.** What the Earth's surface is, mathematically: a sphere, an ellipsoid, a geoid, and the datums and frames that pin coordinates to it. {span .gs-co-topics}`Ellipsoid, geoid, heights, datums.`

**Coordinates.** How a position is written down and computed with: coordinate reference systems, projections, distances and local frames. {span .gs-co-topics}`CRSs and axis order, projections, geodesics, local frames.`

**Rasters and sensors.** How an image gets its place on the ground: georeferencing, viewing geometry, terrain, and moving pixels from one grid to another. {span .gs-co-topics}`Georeferencing, viewing geometry, terrain, resampling.`

**Time.** When, exactly: the time scales instruments use, and the Sun's position that every optical measurement depends on. {span .gs-co-topics}`UTC, TAI and GPS time, the Sun's position.`

**Describing and checking.** How a file says where and when its values are, the global grids that tile the Earth, and how wrong a position may be. {span .gs-co-topics}`CF metadata, global grids, position error.`

{span .gs-co-start}`Start here` [Chapter 4, coordinate reference systems in practice](#course-geospatial-ch4).
::::

(course-hub-operators)=
### [3 · Operators](#course-operators)

::::{div}
:class: gs-co-course gs-co-sol

> What are forward models, learned models and inversions made of?

{span .gs-co-meta}`16 chapters · 14 core · 4 parts · theory`

**Core operators.** The operators everything else is made of, sorted by what they do to a function: give it linear structure, act locally or non-locally, change its basis or its domain, or break linearity. {span .gs-co-topics}`Properties, linear, local, non-local, transforms, change of domain, nonlinear.`

**Composite operators.** The operators built from Part I that applications use, and what is lost when a model cannot resolve every scale. {span .gs-co-topics}`Solution operators, covariance and point processes, composition, closures.`

**Approximating and learning operators.** Cheaper stand-ins for the composites of Part II: compressed by projection, learned from data, or built as hybrids that keep the physics where it is trusted. {span .gs-co-topics}`Reduced-order, neural operators, emulators.`

**Inverting operators.** The forward model run backwards, from observations to states and parameters, and the argmin map that every estimate is. {span .gs-co-topics}`Inverse operators, optimisation as an operator.`

{span .gs-co-start}`Start here` Chapter 0, operator properties.
::::

(course-hub-numerical-methods)=
### [4 · Numerical methods](#course-numerical-methods)

::::{div}
:class: gs-co-course gs-co-tra

> How are operators discretised, stepped and solved, and how is the forward model run backwards?

{span .gs-co-meta}`30 chapters · 25 core · 6 parts · theory`

**Foundations.** The operations every later chapter calls: differentiate and change variables, solve, approximate, integrate, transform, and describe uncertainty, each with one library that does it. {span .gs-co-topics}`Autodiff, linear algebra, approximation, quadrature, transforms, probability, random fields.`

**The equation and its geometry.** The equation and its variables decide the method; the geometry decides what structure the method can use and where each value lives. {span .gs-co-topics}`Advection, diffusion, waves, sources, boundary conditions, which terms matter, which variables, what to keep, points, meshes, structured grids, groupings, what lives on nodes, edges, faces and cells.`

**Discretising space and other coordinates.** Point values, cell averages, modes, weak forms and moving points; then the coordinates that are neither space nor time: wavenumber, angle and particle size. {span .gs-co-topics}`FD, FV, spectral, FE, particles, spectral and angular axes.`

**Time.** Sampling and frequency on the time axis, then stepping: stability, splitting, and steps with a random increment. {span .gs-co-topics}`Sampling, frequency, steppers, splitting, stochastic stepping.`

**Solve and verify.** The operator the discretisation produces, the structure a solver uses, and the checks that the code computes what the equation says. {span .gs-co-topics}`The operator the discretisation produces, observed order, conservation, manufactured solutions.`

**Inverse problems.** Run the forward model backwards: optimisation and adjoints, then the state (variational and sequential assimilation), then the parameters (forward UQ, then calibration). {span .gs-co-topics}`Optimisation, adjoints, variational and sequential DA, UQ, calibration.`

{span .gs-co-start}`Start here` Chapter 1, calculus and changes of variables.
::::

(course-hub-modelling)=
### [5 · Mathematical modelling](#course-modelling)

::::{div}
:class: gs-co-course gs-co-int

> How do you go from a question to a model you can defend, and know which part to revise when it fails?

{span .gs-co-meta}`21 chapters · all core · 6 parts · theory`

**What a model is for.** A model answers a question; the question decides how big it must be, and dimensional analysis decides what it can leave out. {span .gs-co-topics}`The question, the cycle, scaling.`

**The first model.** Write the simplest model that could answer the question: a budget, a plume, the sensor that sees it, and the errors on what it sees. {span .gs-co-topics}`Budgets, a simple plume, the sensor, error models.`

**Comparing with data.** Is the misfit noise or structure? Estimate with the model fixed, or change the model; and know what the data can tell you at all. {span .gs-co-topics}`Random or systematic, inner and outer loops, the hypothesis ladder, identifiability.`

**Trust.** A result is trusted only against a reference: a twin whose truth is known, a slow method that referees, a test designed not to leak. {span .gs-co-topics}`Twins, the oracle, validation designs.`

**Fast without wrong.** The six-step cycle: from a trusted slow method to an emulator and an amortized network, each step scored against the one before. {span .gs-co-topics}`Emulator, emulator inference, amortized inference, improve.`

**Three worked cycles.** Retrieval, quantification and persistency, each taken round both cycles; the last is the capstone. {span .gs-co-topics}`Retrieval, quantification, persistency.`

{span .gs-co-start}`Start here` Chapter 1, the modelling cycle.
::::

(course-hub-scientific-ml)=
### [6 · Scientific ML](#course-scientific-ml)

::::{div}
:class: gs-co-course gs-co-lrn

> How do we learn from geoscience data honestly: which model, which inference, and how do we know it worked?

{span .gs-co-meta}`21 chapters · 19 core · 7 parts · theory`

**Foundations.** Why learning from geoscience data needs physics and uncertainty, and probability as the language for both. {span .gs-co-topics}`Data, physics, uncertainty; probability as a language.`

**Representation.** How a function is written down before anything is learned: fixed bases, kernels, networks. {span .gs-co-topics}`Bases, kernels, networks.`

**The model.** What you believe before the data arrive: how the uncertainty is held, and which family holds it. {span .gs-co-topics}`One Gaussian in four forms, beyond, families.`

**The problem.** What you compute once the data arrive: the target (a state, a parameter, both, or the computation itself) and the method, exact, approximate or amortized. {span .gs-co-topics}`Estimation, learning, bilevel; exact, approximate, amortized inference; probabilistic numerics.`

**Physics in the loop.** Differentiable physics as layers, and hybrids that learn only what the physics misses. {span .gs-co-topics}`Differentiable physics, hybrids.`

**Methodology.** How to know it worked on geoscience data: labels, validation without leakage, shift, calibration. {span .gs-co-topics}`Labels and validation without leakage, shift, calibration.`

**Evaluate and decide.** Scores against baselines, and turning a posterior into an action. {span .gs-co-topics}`Scores, value of information.`

{span .gs-co-start}`Start here` Chapter 16, validation without leakage, if you already train models.
::::

(course-hub-data-structures)=
### [7 · Data structures](#course-data-structures)

::::{div}
:class: gs-co-course gs-co-dif

> What does the pipeline hold, and what does each operation on it cost?

{span .gs-co-meta}`22 chapters · 18 core · 6 parts · computing`

**Foundations.** What geoscience data is for and how it moves through processing levels, then the bits and layouts that hold it, then the linear structures (dynamic arrays, stacks, queues, ring buffers) that every later chapter is built from. {span .gs-co-topics}`Data levels, memory, linear structures.`

**Arrays.** Most geoscience computation runs on arrays. {span .gs-co-topics}`Shape, strides, views, broadcasting, contractions, the six carriers, affine transforms, CRS, conversions, NaN, masked arrays, bit-packed flags, valid counts, offsets and values, segment ids, padding with masks, COO and CSR, matrix-free, Kronecker, low rank plus diagonal.`

**Geometry and discretisation.** How the Earth is cut into pieces a computer can hold: shapes as vertices, grids and swaths, meshes and global grids, and clouds of points with no grid at all. {span .gs-co-topics}`Simple features, rings and holes, columnar coordinate buffers, regular, curvilinear and staggered grids; swath geometry, connectivity tables, half-edges, H3, S2, HEALPix, struct-of-arrays points, alive masks, cell lists.`

**Lookup and order.** The classic structures of a data-structures course, each with its geoscience job: hash tables for identity, search trees for order and ranges, heaps for urgency, spatial trees for nearness, graphs and union-find for connection. {span .gs-co-topics}`Hashing, collisions, load factor, Bloom filters, sketches, balanced trees, B-trees, tries, interval, segment and Fenwick trees, binary heaps, decrease-key, bounded top-k, event queues, quadtrees, k-d and ball trees, R-trees, BVHs, Morton keys, adjacency, CSR, DAGs, disjoint sets.`

**Time and hierarchy.** Structures for the two axes that run through everything else: time, as indexes, intervals and event tables, and scale, as pyramids, trees of levels and hierarchical grids. {span .gs-co-topics}`Datetimes, sorted time indexes, intervals, track tables, pyramids, adaptive trees, level hierarchies, hierarchical grids.`

**On disk, across devices, inside solvers.** The same arrays once they no longer fit in one memory: chunked on disk, sharded across devices, and laid out for the solvers of a physical model. {span .gs-co-topics}`Chunk grids, codecs, shards, HDF5, NetCDF, Zarr, COG, sharding, device meshes, halos, lazy chunked arrays, stencils, staggered state, connectivity, assembly, matrix-free.`

{span .gs-co-start}`Start here` Chapter 0, the data levels, and chapter 4, the carriers.
::::

(course-hub-algorithms)=
### [8 · Algorithms](#course-algorithms)

::::{div}
:class: gs-co-course gs-co-lin

> What does the pipeline compute, and how fast?

{span .gs-co-meta}`25 chapters · 17 core · 7 parts · computing`

**Foundations.** What comes before any axis: cost on real hardware, the numbers themselves, scale, and the strings that name every granule. {span .gs-co-topics}`Cost, quantities, scale, strings.`

**Space.** Algorithms over where things are: ordering cells and keys, finding neighbours, working on rasters, connecting pixels into objects and measuring shapes. {span .gs-co-topics}`Sorting, quantiles, top-k, space-filling curves, cell lists, k-d and ball trees, R-trees, global grids, opening and closing, distance to features, rank filters, integral images, traversal, components, paths, flow, partition, hulls, triangulations, Voronoi, polygons, k-means, DBSCAN and HDBSCAN, hierarchical, spectral.`

**Time.** Algorithms over when things happen: irregular sampling, windows, joins and calendars first, then comparing whole sequences, then recursions that carry a state forward through time. {span .gs-co-topics}`Resampling, rolling windows, as-of joins, Lomb–Scargle, calendars, DTW, change points, motifs, codecs, Bellman, Viterbi, Kalman smoothing, memoised models.`

**Spectra and variables.** The third axis of remote-sensing data: bands and variables at one place and time. {span .gs-co-topics}`Spectral angle, NNLS unmixing, continuum removal, band reduction.`

**Couplings.** Algorithms that only exist on combined axes of space and time. {span .gs-co-topics}`Matchups, swath to grid, reprojection, point location, space–time labelling, linking, gated assignment, NMS, greedy tasking, submodular placement, set cover, batching, P and NP, reductions, LP and duality, branch and bound, local search.`

**Fields and distributions.** The bridge to continuous fields and probability, where the hierarchy itself becomes the algorithm. {span .gs-co-topics}`FFT, wavelets, multigrid, fast multipole, U-Nets, downscaling, fixed points, Krylov, preconditioning, Newton, gradient, quasi-Newton, Gauss–Newton, proximal, polynomials, splines, scattered data, least squares, sampling, importance, quasi-random, HMC, SMC, randomised SVD, random projections, Bloom filters, reservoirs.`

**Parallel and streaming.** What makes the other twenty-four chapters run on an archive instead of a scene. {span .gs-co-topics}`Reductions, scans, mergeable summaries, one-pass algorithms.`

{span .gs-co-start}`Start here` Chapter 2, scale and resolution, which every axis needs.
::::

(course-hub-databases)=
### [9 · Databases](#course-databases)

::::{div}
:class: gs-co-course gs-co-cov

> Where is data kept, how is it found, and how does it stay correct while it changes?

{span .gs-co-meta}`26 chapters · 20 core · 6 parts · computing`

**Foundations.** Why a database at all, the handful of table operations that answer almost every question (in SQL and in pandas side by side), and how to design tables so each fact lives once. {span .gs-co-topics}`Tables, operations, schemas.`

**Spatiotemporal data models.** One chapter per pattern of how space and time behave, each with one schema and one query: static reference data, fixed sites, gridded fields, moving platforms, events, hierarchies and networks. {span .gs-co-topics}`Static space, static time; exchange formats, static space, dynamic time; buckets and retention, gridded data, extraction, metadata plus arrays, runs, members, lead times, model–observation pairs, dynamic space, dynamic time; space–time boxes, append-only events, sources, provenance keys, nested regions, hierarchical keys, ROLLUP, node and edge tables, recursive queries.`

**Querying.** How an engine turns a declarative question into a plan, then the two kinds of query geoscience asks most: spatial and temporal joins, and analytical windows and roll-ups. {span .gs-co-topics}`Push-down, join algorithms, EXPLAIN, filter and refine, spatial joins, as-of joins, ranks, lags, roll-ups, approximate answers.`

**Storage and indexing.** What is underneath: row and column stores, the indexes that let a query jump, and the partitioning and sorting that decide which files a query never opens. {span .gs-co-topics}`Row vs column stores, WAL, LSM vs B-tree, B+-tree, hash, GiST, BRIN, composite, partial, time and space partitions, Hilbert sorting, file sizes.`

**Change and correctness.** Data that many jobs write and that gets reprocessed: transactions, versions in valid and transaction time, and the constraints that keep bad rows out. {span .gs-co-topics}`ACID, isolation levels, MVCC, idempotent writes, valid vs transaction time, snapshots, provenance, CHECK and keys, QC as rows, migrations.`

**Storage containers, catalogues and serving.** The containers geoscience data actually lives in, treated as the databases they are, and the catalogues that make them findable. {span .gs-co-topics}`The key–value store under everything, arrays as a database: commits, branches, time travel, Parquet and GeoParquet, table formats, metadata plus files, STAC, source and product catalogues, search, replication, sharding, consistency, query engines, what the database owes Geo-Apps & Serving.`

{span .gs-co-start}`Start here` Chapter 1, the operations side by side in SQL and pandas.
::::

(course-hub-orchestration)=
### [10 · Orchestration](#course-orchestration)

::::{div}
:class: gs-co-course gs-co-par

> How does the computation run many times, on many machines, reliably?

{span .gs-co-meta}`21 chapters · 15 core · 6 parts · computing`

**Foundations.** Why one run becomes many, what the machine underneath costs, and the boundary between host code and compiled code that every later chapter has to respect. {span .gs-co-topics}`Many runs, the machine, the jit boundary.`

**The Process steps.** The four steps of the Process group in the data-engineering lens, modelled on split, apply and combine. {span .gs-co-topics}`Range reads, concurrency, prefetch, back-pressure, patchers, samplers, halo overhead, map, executors, Amdahl, overlap-add, halos cropped, mergeable reductions.`

**Parallel runtimes.** The ways Apply actually runs in parallel: threads, processes and async on one machine, accelerators, task graphs across machines, and the places those machines live. {span .gs-co-topics}`The GIL, pools, event loops, batching, device meshes, collectives, futures, lazy graphs, schedulers, queues, containers, cost per node-hour.`

**Pipelines.** The orchestrate shelf: composing operators into pipelines, scheduling and backfilling them, caching what does not need to run again, and cycling models that feed their own output back in. {span .gs-co-topics}`One signature, configs, registries, partitions, triggers, backfills, content-addressed results, invalidation, cycles, late data, restarts.`

**Reliability.** What makes thousands of runs trustworthy: surviving failure without double counting, recording enough to rerun anything, and watching throughput, errors and cost. {span .gs-co-topics}`Backoff, dead letters, atomic outputs, run records, seeds, provenance, logs, metrics, traces, cost per product.`

**Evaluation and serving.** The runs that decide and deliver: scoring every method on the same benchmark cards, training at scale, and serving answers in batch or online. {span .gs-co-topics}`Methods × cards, floors and bars, loaders, checkpoints, data parallelism, latency budgets, APIs, endpoints.`

{span .gs-co-start}`Start here` Chapter 2, the jit boundary.
::::

(course-hub-engineering)=
### [11 · Engineering](#course-engineering)

::::{div}
:class: gs-co-course gs-co-int

> How is the code that does all this tested, packaged, shipped and kept working?

{span .gs-co-meta}`22 chapters · 17 core · 6 parts · computing`

**Foundations.** From a notebook to a package with a history and an environment that anyone can rebuild. {span .gs-co-topics}`Version control, packaging, environments.`

**Correctness.** How to know the code computes what it claims: tests for ordinary code, for floating point, for invariants, for randomness, and for shapes. {span .gs-co-topics}`Numerical, property and stochastic tests.`

**Design.** Code that others can call, change and read: interfaces, versions, errors, configuration and documentation. {span .gs-co-topics}`Interfaces, versions, docs.`

**Automation.** Let machines run the checks and the releases, so every change is tested the same way and every version is built the same way. {span .gs-co-topics}`CI, releases, benchmarks.`

**Deployment.** The DevOps part: images, infrastructure as code, promoting versions safely, and keeping the supply chain honest. {span .gs-co-topics}`Images, infrastructure, canaries, supply chain.`

**Many people, many packages.** What changes when the code is a stack of packages with many contributors. {span .gs-co-topics}`Monorepo or many repos, CI across repos, compatibility matrices, licences, contribution guides, triage, governance.`

{span .gs-co-start}`Start here` Chapter 5, testing numerical code.
::::

(course-hub-visualisation)=
### [12 · Visualisation and communication](#course-visualisation)

::::{div}
:class: gs-co-course gs-co-comp

> A figure is a measurement instrument: how do you show results, and how sure you are, honestly?

{span .gs-co-meta}`15 chapters · all core · 5 parts · for everyone`

**Seeing.** What the eye reads well and badly; colour as a measurement; maps that do not lie about area. {span .gs-co-topics}`Channels, colour, honest maps.`

**Uncertainty on display.** Two kinds of uncertainty, and how to show each on fields, series and extremes without hiding the signal. {span .gs-co-topics}`Two kinds; fields, series, extremes.`

**Figures as code.** Every figure regenerated from the pipeline's outputs, never edited by hand. {span .gs-co-topics}`Grammar of graphics, rasters inside crisp vectors, figures as build products.`

**Exploring without a backend.** Interaction only where it adds insight, shipped as static pages that read cloud files directly. {span .gs-co-topics}`Linked views, sliders, hover, no backend: COG, Zarr, PMTiles read directly.`

**Audience.** The same numbers drawn for a reviewer, a planner and the public, readable by everyone. {span .gs-co-topics}`A reviewer, a planner, the public, colour, contrast, text alternatives.`

{span .gs-co-start}`Start here` Chapter 2, colour.
::::

(course-hub-geo-apps)=
### [13 · Geo-apps and serving](#course-geo-apps)

::::{div}
:class: gs-co-course gs-co-per

> Where does the compute live, and how do people safely read, decide and write?

{span .gs-co-meta}`19 chapters · all core · 6 parts · for builders`

**Where does the compute live?.** The seam between what a browser can do alone and what needs a thin server, and the HTTP that both stand on. {span .gs-co-topics}`Browser or thin server; HTTP for geo.`

**Reading directly from storage.** Files laid out for browsers, spatial SQL and GPU rendering in the page, and measuring where the browser breaks. {span .gs-co-topics}`Browser layouts, DuckDB-Wasm, GPU maps.`

**A thin server.** Strict contracts, dynamic tiles and a STAC API, kept stateless and testable. {span .gs-co-topics}`Contracts, tiling, stateless.`

**Who may see and do what.** Identity, roles, signed URLs and licences, without rolling your own crypto. {span .gs-co-topics}`OIDC, JWT, roles, authorise on the server, read from storage, who may see, reuse and redistribute what.`

**State: the apps that write.** Labelling and validation, concurrent writes, attribution, analysis and research: where people change the data. {span .gs-co-topics}`Validation, concurrent writes, attribution, research.`

**Loops and operations.** Watchlists and alerts, the loop back to the rest of the stack, and running it for one person or a small team. {span .gs-co-topics}`Push: webhooks, email, websockets, vetted truth back down the stack, containers, logs, dashboards, smoke tests.`

{span .gs-co-start}`Start here` Chapter 0, the seam.
::::

(course-hub-shared)=
## What every course shares

A running example per course
: Each course follows one example from a GeoStack application, drawn as a scene at the top with six numbered {term}`stages <stage>`; every chapter names the stages it serves, every {term}`build step` works on that example's data, and the capstone is the course's cell in the capstone bank. The methane story from Maths for Earth Scientists is the anchor, told at the top of the [methane campaign](#campaign-methane).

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

- [Maths for Earth Scientists](#course-maths): the mathematics every course assumes, and the source of the anchor methane example and of the Permian Methane Budget.
- [Geospatial foundations](#course-geospatial): where and when, exactly; every computing course leans on it.
- [Operators](#course-operators): the objects every forward model, learned model and inversion is built from. Numerical methods applies them, algorithms costs them, scientific ML learns and fits them, orchestration runs them.
- [Numerical methods](#course-numerical-methods): discretisation, stepping, solving and classical inverse problems, with probabilistic-numerics counterparts; the course form of the [numerical methods lens](#lens-numerical-methods).
- [Mathematical modelling](#course-modelling): the course form of the [mathematical modelling lens](#lens-mathematical-modelling) and its [modelling cycle](#bg-modeling-cycle): which model, which loop, which referee.
- [Scientific ML](#course-scientific-ml): the course form of the [scientific ML lens](#lens-scientific-ml).
- The [five lenses](#lens-five-lenses) and the [data-engineering lens](#lens-data-engineering): the design these courses teach towards; [GeoBench](#lens-geobench) for the benchmark cards the courses score against.
- Background pages the chapters lean on: the [geo pipeline](#bg-geo-pipeline), [object storage](#bg-object-storage), [databases and catalogs](#bg-databases-catalogs), [backends and APIs](#bg-backends-apis), [one Jacobian, five ways to use it](#bg-jacobian-products), [kinds and roles](#bg-kinds-and-roles) and the [role ladder](#bg-role-ladder).
- Design pages: the [tech stack](#design-tech-stack), what [geoapps owns and borrows](#design-geoapps) and its [methane schema](#design-geoapps-schema), the [product catalog](../design/product_catalog.md), [missing operators](../design/missing_operators.md) and [probabilistic numerics](../design/probabilistic_numerics.md).
- The words the courses share: the [course glossary](#course-glossary).

:::{admonition} Sources and status
:class: dropdown
From the artifact "Computing for geoscience: thirteen courses, five applications", the course overview of 5 December 2026, converted on 7 December 2026.
Kept: the whole set as a figure and a table, the data-level transitions, the trivium, the capstones, every course card, what the courses share, who owns what, and the reading orders.
Changed in conversion: the course cards are in course order rather than the artifact's; the "Status" column of the layer table, which said "course" on every row, is dropped; the processing-levels section embeds the data levels lens's figure in place of a one-line ladder; and the "Docs and notes" list keeps only the pages that are on this site.
Left as artifacts, so not listed: the knowledge base, the skill tree audit, meshax, the interpolation package, the filterax and vardax realignment, the numerical methods design doc, the operator curriculum's gap list, the maths curriculum notes, the notation guide, kernels to attention, Navier–Stokes nine ways, dimensionality reduction, the persistency point process, and the drafts the campaigns replaced.
:::
