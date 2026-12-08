---
title: "Algorithms for scientific computing: what a geophysical pipeline actually does between reading the data and writing the answer"
subtitle: "GeoStack · course 8 of 13 · 5 December 2026"
short_title: "8 · Algorithms for scientific computing"
description: "Each chapter starts from a physical problem, names the data structure it needs, and says whether the algorithm survives on an accelerator. Chapters are organised by the axes of geoscience data, the same coupling classes geotoolz uses for its operators: quantities, space, time, spectra and variables, their couplings, then continuous fields and volume. Multiscale is a theme across every axis: it is introduced in chapter 2, before any axis, returns as hierarchical and learned methods in chapter 18, and every chapter says how scale shows up in it. Chapters marked core make up a standard algorithms course with a geoscience tinge; the electives are specific to geoscience data, and the classic paradigms (divide and conquer, dynamic programming, greedy, randomised, iterative) are tags every chapter carries, the way linearity became a property in the operator lens. The running example is marine heatwaves in the Mediterranean: forty-two years of satellite SST, cloudy, gap-filled, thresholded and tracked. Each chapter is tagged with the stages it serves and ends with a build step on that data, so by the capstone the student has run the whole pipeline."
label: "course-algorithms"
date: "2026-12-05"
keywords: ["algorithms", "cost", "accelerators", "multiscale", "climatology"]
numbering:
  figure: true
  table: true
  equation: true
---

+++ {"part": "abstract"}

Each chapter starts from a physical problem, names the data structure it needs, and says whether the algorithm survives on an accelerator. Chapters are organised by the axes of geoscience data, the same coupling classes geotoolz uses for its operators: quantities, space, time, spectra and variables, their couplings, then continuous fields and volume. Multiscale is a theme across every axis: it is introduced in chapter 2, before any axis, returns as hierarchical and learned methods in chapter 18, and every chapter says how scale shows up in it. Chapters marked core make up a standard algorithms course with a geoscience tinge; the electives are specific to geoscience data, and the classic paradigms (divide and conquer, dynamic programming, greedy, randomised, iterative) are tags every chapter carries, the way linearity became a property in the operator lens. The running example is marine heatwaves in the Mediterranean: forty-two years of satellite SST, cloudy, gap-filled, thresholded and tracked. Each chapter is tagged with the stages it serves and ends with a build step on that data, so by the capstone the student has run the whole pipeline.

+++

(course-algorithms-running-example)=
## The running example: marine heatwaves in the Mediterranean

In the summers of 2022 and 2023 the Mediterranean ran several degrees above normal for weeks. Satellites measure sea-surface temperature every day, but only where there are no clouds; the gaps are filled into daily maps at 0.05°, forty-two years of them. A marine heatwave is at least five days above the 90th percentile for that place and time of year. Finding them all, following them through space and time, finding the eddies beneath them and putting an error bar on their trend is a chain of algorithms: parsing, selection, search, labelling, graphs, recursions, solvers, sketches and streams. This course builds each one.

:::{figure} ../images/course_algorithms/scene.svg
:label: fig-course-algorithms-scene
:alt: The Mediterranean as satellite SST with clouds, a marine heatwave and an eddy, Argo floats, one cell's temperature against its climatology and 90th percentile, events tracked day to day, and heatwave days per year since 1982
:width: 100%

The Mediterranean as satellite SST with clouds, a marine heatwave and an eddy, Argo floats, one cell's temperature against its climatology and 90th percentile, events tracked day to day, and heatwave days per year since 1982.
The numbered markers are the six {term}`stages <stage>` of the running example, listed below.
:::

:::{table} The six stages of the running example, and the chapters that serve each.
:label: tbl-course-algorithms-stages
| Stage | What has to be right | Chapters |
| --- | --- | --- |
| 1 · Satellites | Infrared SST every day, under clouds | [3](#course-algorithms-ch3), [5](#course-algorithms-ch5), [10](#course-algorithms-ch10), [14](#course-algorithms-ch14), [16](#course-algorithms-ch16) |
| 2 · Gaps | Cloudy L3 pixels filled into a daily L4 map | [0](#course-algorithms-ch0), [2](#course-algorithms-ch2), [6](#course-algorithms-ch6), [14](#course-algorithms-ch14), [18](#course-algorithms-ch18), [19](#course-algorithms-ch19), [21](#course-algorithms-ch21) |
| 3 · Climatology | A seasonal baseline and its 90th percentile | [0](#course-algorithms-ch0), [1](#course-algorithms-ch1), [4](#course-algorithms-ch4), [12](#course-algorithms-ch12), [13](#course-algorithms-ch13), [20](#course-algorithms-ch20), [23](#course-algorithms-ch23), [24](#course-algorithms-ch24) |
| 4 · Events | Heatwaves found in space and time | [2](#course-algorithms-ch2), [4](#course-algorithms-ch4), [6](#course-algorithms-ch6), [7](#course-algorithms-ch7), [8](#course-algorithms-ch8), [9](#course-algorithms-ch9), [11](#course-algorithms-ch11), [24](#course-algorithms-ch24) |
| 5 · Tracks | Events and the eddies beneath them, day to day | [7](#course-algorithms-ch7), [15](#course-algorithms-ch15), [17](#course-algorithms-ch17) |
| 6 · Statistics | Frequency, intensity and trends, with uncertainty | [1](#course-algorithms-ch1), [20](#course-algorithms-ch20), [22](#course-algorithms-ch22) |
:::

Running-example data: Copernicus Marine (CMEMS) L3 and L4 SST, including the OSTIA analysis; Argo and surface drifters; CMEMS SSH for eddies. Heatwave definition after [Hobday et al. (2016)](https://doi.org/10.1016/j.pocean.2015.12.014). GeoBench cards: ocn.sst.map, ocn.sst.derive. The methane story that began the set is told at the top of the [methane campaign](#campaign-methane).

(course-algorithms-contents)=
## Twenty-five chapters and a capstone

Read top to bottom: each chapter builds on the ones above it; choose a row to go to its chapter.

(fig-course-algorithms-contents)=
::::{div}
:class: gs-figure

<div class="gs-co-strata" aria-label="Chapters in order">
<a class="gs-co-layer gs-co-pro" href="#course-algorithms-ch0"><span class="gs-co-n">0</span><span class="gs-co-lt"><span class="gs-co-lname">Cost models and paradigms</span><span class="gs-co-lshort">work, span, bandwidth, memory; the five paradigms</span></span><span class="gs-co-lneeds">start here</span></a>
<a class="gs-co-layer gs-co-pro" href="#course-algorithms-ch1"><span class="gs-co-n">1</span><span class="gs-co-lt"><span class="gs-co-lname">Quantities: numbers, precision, units and conservation</span><span class="gs-co-lshort">compensated sums, units, conservative remapping, GCD and modular arithmetic</span></span><span class="gs-co-lneeds">builds on 0</span></a>
<a class="gs-co-layer gs-co-pro" href="#course-algorithms-ch2"><span class="gs-co-n">2</span><span class="gs-co-lt"><span class="gs-co-lname">Scale and resolution: multiscale thinking</span><span class="gs-co-lshort">resolution, aliasing, aggregation, scale space, representativeness</span></span><span class="gs-co-lneeds">builds on 0, 1</span></a>
<a class="gs-co-layer gs-co-pro" href="#course-algorithms-ch3"><span class="gs-co-n">3</span><span class="gs-co-lt"><span class="gs-co-lname">Strings, hashing and identifiers</span><span class="gs-co-lshort">pattern matching, automata, rolling hashes, content addressing</span></span><span class="gs-co-lneeds">builds on 0</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-algorithms-ch4"><span class="gs-co-n">4</span><span class="gs-co-lt"><span class="gs-co-lname">Ordering and selection</span><span class="gs-co-lshort">sorting, quantiles, top-k, space-filling curves</span></span><span class="gs-co-lneeds">builds on 0</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-algorithms-ch5"><span class="gs-co-n">5</span><span class="gs-co-lt"><span class="gs-co-lname">Spatial search</span><span class="gs-co-lshort">cell lists, k-d and ball trees, R-trees, global grids</span></span><span class="gs-co-lneeds">builds on 4</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-algorithms-ch6"><span class="gs-co-n">6</span><span class="gs-co-lt"><span class="gs-co-lname">Rasters: morphology, distance transforms and filters</span><span class="gs-co-lshort">opening and closing, distance to features, rank filters, integral images</span></span><span class="gs-co-lneeds">builds on 2</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-algorithms-ch7"><span class="gs-co-n">7</span><span class="gs-co-lt"><span class="gs-co-lname">Graphs and networks</span><span class="gs-co-lshort">traversal, components, paths, flow, partition</span></span><span class="gs-co-lneeds">builds on 6</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-algorithms-ch8"><span class="gs-co-n">8</span><span class="gs-co-lt"><span class="gs-co-lname">Computational geometry</span><span class="gs-co-lshort">hulls, triangulations, Voronoi, polygons</span></span><span class="gs-co-lneeds">builds on 5</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-algorithms-ch9"><span class="gs-co-n">9</span><span class="gs-co-lt"><span class="gs-co-lname">Clustering</span><span class="gs-co-lshort">k-means, DBSCAN and HDBSCAN, hierarchical, spectral</span></span><span class="gs-co-lneeds">builds on 5, 7</span></a>
<a class="gs-co-layer gs-co-int" href="#course-algorithms-ch10"><span class="gs-co-n">10</span><span class="gs-co-lt"><span class="gs-co-lname">Irregular time: sampling, windows, joins and calendars</span><span class="gs-co-lshort">resampling, rolling windows, as-of joins, Lomb–Scargle, calendars</span></span><span class="gs-co-lneeds">builds on 2, 4</span></a>
<a class="gs-co-layer gs-co-int" href="#course-algorithms-ch11"><span class="gs-co-n">11</span><span class="gs-co-lt"><span class="gs-co-lname">Sequences: alignment, change points and compression</span><span class="gs-co-lshort">DTW, change points, motifs, codecs</span></span><span class="gs-co-lneeds">builds on 3, 10</span></a>
<a class="gs-co-layer gs-co-int" href="#course-algorithms-ch12"><span class="gs-co-n">12</span><span class="gs-co-lt"><span class="gs-co-lname">Recursions over time</span><span class="gs-co-lshort">Bellman, Viterbi, Kalman smoothing, memoised models</span></span><span class="gs-co-lneeds">builds on 11</span></a>
<a class="gs-co-layer gs-co-non" href="#course-algorithms-ch13"><span class="gs-co-n">13</span><span class="gs-co-lt"><span class="gs-co-lname">Spectral algorithms: matching, unmixing and continuum removal</span><span class="gs-co-lshort">spectral angle, NNLS unmixing, continuum removal, band reduction</span></span><span class="gs-co-lneeds">builds on 1, 2, 8</span></a>
<a class="gs-co-layer gs-co-comp" href="#course-algorithms-ch14"><span class="gs-co-n">14</span><span class="gs-co-lt"><span class="gs-co-lname">Collocation and resampling across geometries</span><span class="gs-co-lshort">matchups, swath to grid, reprojection, point location</span></span><span class="gs-co-lneeds">builds on 2, 5, 10</span></a>
<a class="gs-co-layer gs-co-comp" href="#course-algorithms-ch15"><span class="gs-co-n">15</span><span class="gs-co-lt"><span class="gs-co-lname">Tracking features through space and time</span><span class="gs-co-lshort">space–time labelling, linking, gated assignment, NMS</span></span><span class="gs-co-lneeds">builds on 7, 12</span></a>
<a class="gs-co-layer gs-co-comp" href="#course-algorithms-ch16"><span class="gs-co-n">16</span><span class="gs-co-lt"><span class="gs-co-lname">Choosing what to observe: scheduling and placement</span><span class="gs-co-lshort">greedy tasking, submodular placement, set cover, batching</span></span><span class="gs-co-lneeds">builds on 5, 15</span></a>
<a class="gs-co-layer gs-co-comp" href="#course-algorithms-ch17"><span class="gs-co-n">17</span><span class="gs-co-lt"><span class="gs-co-lname">Hard problems: linear and integer programs, search and intractability</span><span class="gs-co-lshort">P and NP, reductions, LP and duality, branch and bound, local search</span></span><span class="gs-co-lneeds">builds on 16</span></a>
<a class="gs-co-layer gs-co-inv" href="#course-algorithms-ch18"><span class="gs-co-n">18</span><span class="gs-co-lt"><span class="gs-co-lname">Multiscale II: hierarchical, fast and learned methods</span><span class="gs-co-lshort">FFT, wavelets, multigrid, fast multipole, U-Nets, downscaling</span></span><span class="gs-co-lneeds">builds on 2</span></a>
<a class="gs-co-layer gs-co-inv" href="#course-algorithms-ch19"><span class="gs-co-n">19</span><span class="gs-co-lt"><span class="gs-co-lname">Iterative solvers</span><span class="gs-co-lshort">fixed points, Krylov, preconditioning, Newton</span></span><span class="gs-co-lneeds">builds on 0</span></a>
<a class="gs-co-layer gs-co-inv" href="#course-algorithms-ch20"><span class="gs-co-n">20</span><span class="gs-co-lt"><span class="gs-co-lname">Optimisation algorithms</span><span class="gs-co-lshort">gradient, quasi-Newton, Gauss–Newton, proximal</span></span><span class="gs-co-lneeds">builds on 19</span></a>
<a class="gs-co-layer gs-co-inv" href="#course-algorithms-ch21"><span class="gs-co-n">21</span><span class="gs-co-lt"><span class="gs-co-lname">Interpolation and approximation</span><span class="gs-co-lshort">polynomials, splines, scattered data, least squares</span></span><span class="gs-co-lneeds">builds on 2, 5, 19</span></a>
<a class="gs-co-layer gs-co-inv" href="#course-algorithms-ch22"><span class="gs-co-n">22</span><span class="gs-co-lt"><span class="gs-co-lname">Monte Carlo and Markov chain Monte Carlo</span><span class="gs-co-lshort">sampling, importance, quasi-random, HMC, SMC</span></span><span class="gs-co-lneeds">builds on 0</span></a>
<a class="gs-co-layer gs-co-inv" href="#course-algorithms-ch23"><span class="gs-co-n">23</span><span class="gs-co-lt"><span class="gs-co-lname">Sketching and randomised structures</span><span class="gs-co-lshort">randomised SVD, random projections, Bloom filters, reservoirs</span></span><span class="gs-co-lneeds">builds on 19</span></a>
<a class="gs-co-layer gs-co-par" href="#course-algorithms-ch24"><span class="gs-co-n">24</span><span class="gs-co-lt"><span class="gs-co-lname">Parallel and streaming algorithms</span><span class="gs-co-lshort">reductions, scans, mergeable summaries, one-pass algorithms</span></span><span class="gs-co-lneeds">builds on 0, 1, 2, 4, 12, 18</span></a>
<a class="gs-co-layer gs-co-cap" href="#course-algorithms-capstone"><span class="gs-co-n">C</span><span class="gs-co-lt"><span class="gs-co-lname">Mediterranean marine heatwaves, found and followed</span><span class="gs-co-lshort">The capstone</span></span><span class="gs-co-lneeds">builds on every chapter</span></a>
</div>

<div class="gs-legend" aria-label="Parts">
<div><span class="gs-chip gs-co-pro"></span><span class="gs-who">Part I · Foundations</span></div>
<div><span class="gs-chip gs-co-dif"></span><span class="gs-who">Part II · Space</span></div>
<div><span class="gs-chip gs-co-int"></span><span class="gs-who">Part III · Time</span></div>
<div><span class="gs-chip gs-co-non"></span><span class="gs-who">Part IV · Spectra and variables</span></div>
<div><span class="gs-chip gs-co-comp"></span><span class="gs-who">Part V · Couplings</span></div>
<div><span class="gs-chip gs-co-inv"></span><span class="gs-who">Part VI · Fields and distributions</span></div>
<div><span class="gs-chip gs-co-par"></span><span class="gs-who">Part VII · Parallel and streaming</span></div>
<div><span class="gs-chip gs-co-cap"></span><span class="gs-who">Capstone</span></div>
</div>

:::{div}
:class: gs-figcap
The chapters and the capstone in reading order, coloured by part; the right-hand column names the chapters each one builds on.
:::
::::

(course-algorithms-chain)=
## The chain

(fig-course-algorithms-chain)=
:::::{div}
:class: gs-figure

::::{div}
:class: gs-flow gs-co-chain

:::{div}
:class: gs-step gs-co-step gs-co-pro
{span .gs-name}`Find and parse the archive` {span .gs-lvl}`ch. 3` {span .gs-q}`names, hashes, missing days`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-par
{span .gs-name}`Count the cost` {span .gs-lvl}`ch. 0, 1` {span .gs-q}`bytes and flops for 42 years`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-int
{span .gs-name}`Swaths onto the grid` {span .gs-lvl}`ch. 14` {span .gs-q}`binned, then coarsened`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-lin
{span .gs-name}`Clouds filled` {span .gs-lvl}`ch. 19, 21` {span .gs-q}`OI by CG; DINEOF by SVD`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-lin
{span .gs-name}`Climatology` {span .gs-lvl}`ch. 4, 12, 13, 23` {span .gs-q}`harmonics; $p_{90}$ by selection or a sketch`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-cov
{span .gs-name}`Heatwaves at each cell` {span .gs-lvl}`ch. 11` {span .gs-q}`runs $\geq 5$ days above $p_{90}$`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-cov
{span .gs-name}`Patches and events` {span .gs-lvl}`ch. 6, 7` {span .gs-q}`labels, overlap graph`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`Tracks` {span .gs-lvl}`ch. 15, 17` {span .gs-q}`overlap, Hungarian matching, eddies`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`Regimes and outlines` {span .gs-lvl}`ch. 8, 9` {span .gs-q}`clusters, polygons`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-par
{span .gs-name}`Trends with uncertainty` {span .gs-lvl}`ch. 20, 22` {span .gs-q}`block bootstrap`
:::

<div class="gs-arrow"></div>
<div class="gs-co-handover">↻ then, before the next overpass</div>
<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-comp gs-step-dashed
{span .gs-name}`Then streamed as new days arrive` {span .gs-lvl}`ch. 24` {span .gs-q}`map-reduce climatology, streaming detection`
:::
::::

:::{div}
:class: gs-figcap
Forty-two years of cloudy SST go in at the top and a catalogue of tracked heatwaves with trends comes out at the bottom. Every box is one algorithmic decision, and the chapter number on it is where that decision is taught. Boxes take the colour of their part.
The dashed box is where this course hands over.
:::
:::::

(course-algorithms-how-to-read)=
## How to read a chapter

The pipeline above is the marine-heatwave chain written as algorithms: cloudy SST goes in at the top and tracked events with trends come out at the bottom. Each box names the chapter that teaches it.

Every chapter below has the same parts.

Heading line
: Whether the chapter is **core** or *elective*, its one-line gist, its labels, whether it runs on the accelerator as written (**jit**), after a fixed-shape **rewrite**, or stays on the **host**, and the {term}`stages <stage>` of the running example it serves.

Lead
: One plain paragraph on what the chapter is for.

Builds on
: The chapters to read first.

Algorithms, data structures, geoscience, ML, cost
: What the chapter teaches, what each choice costs, and where it is used on real data and in machine learning.

Transitions and scales
: Folded: the data-level transitions it serves, and how it changes across scales.

Pitfall
: What goes wrong on real data.

Build and sketch
: The {term}`build step` that adds the chapter's piece to the running example, and its {term}`sketch` in code, folded until you open it: a sentence defining the symbols, then a shapes header and, above each line, its equation in Unicode with its units in brackets, then its shape.
This is where the maths lives.

Paradigm tags on every chapter: **D&C** divide and conquer · **DP** dynamic programming · **greedy** · **rand** randomised · **iter** iterative.

Chapter 0 teaches the five tags once; afterwards they are a lens, not a chapter.

**core** chapters form a standard algorithms course; the rest are electives. Data structures are a separate course.

(course-algorithms-trad)=
## From a traditional course to our chapters

Where each topic of a standard algorithms or numerical-methods course lands here, with a free resource to read alongside. Chapters 6, 10, 13, 14 and 15 have no counterpart in a traditional course: they are the geoscience electives.

:::{table} From a traditional course to our chapters.
:label: tbl-course-algorithms-trad
| Traditional topic | Here | Free resource |
| --- | --- | --- |
| Asymptotic analysis and cost models | [0](#course-algorithms-ch0) | [MIT 6.006 Introduction to Algorithms](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/) |
| Floating point and numerical error | [1](#course-algorithms-ch1) | [Goldberg, What every computer scientist should know about floating-point arithmetic](https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html) |
| Sampling, signals and the Fourier transform | [2](#course-algorithms-ch2), [18](#course-algorithms-ch18) | [Stanford EE261 The Fourier Transform and its Applications](https://see.stanford.edu/Course/EE261) |
| Strings, hashing and pattern matching | [3](#course-algorithms-ch3) | [Sedgewick and Wayne, Algorithms, 4th edition](https://algs4.cs.princeton.edu/) |
| Sorting and selection | [4](#course-algorithms-ch4) | [MIT 6.006 Introduction to Algorithms](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/) |
| Search trees and spatial search | [5](#course-algorithms-ch5) | [Sedgewick and Wayne, Algorithms, 4th edition](https://algs4.cs.princeton.edu/) |
| Graph algorithms | [7](#course-algorithms-ch7) | [Erickson, Algorithms](https://jeffe.cs.illinois.edu/teaching/algorithms/) |
| Computational geometry | [8](#course-algorithms-ch8) | [MIT 6.838 Computational Geometry](https://groups.csail.mit.edu/graphics/classes/6.838/F01/homepage.html) |
| Clustering | [9](#course-algorithms-ch9) | [Leskovec, Rajaraman and Ullman, Mining of Massive Datasets](http://www.mmds.org/) |
| Dynamic programming | [11](#course-algorithms-ch11), [12](#course-algorithms-ch12) | [Erickson, Algorithms](https://jeffe.cs.illinois.edu/teaching/algorithms/) |
| Greedy algorithms | [16](#course-algorithms-ch16) | [Erickson, Algorithms](https://jeffe.cs.illinois.edu/teaching/algorithms/) |
| Linear programming and NP-completeness | [17](#course-algorithms-ch17) | [MIT 6.046J Design and Analysis of Algorithms](https://ocw.mit.edu/courses/6-046j-design-and-analysis-of-algorithms-spring-2015/) |
| Divide and conquer, the FFT | [18](#course-algorithms-ch18) | [MIT 6.046J Design and Analysis of Algorithms](https://ocw.mit.edu/courses/6-046j-design-and-analysis-of-algorithms-spring-2015/) |
| Numerical linear algebra and iterative methods | [19](#course-algorithms-ch19) | [MIT 18.335J Introduction to Numerical Methods](https://ocw.mit.edu/courses/18-335j-introduction-to-numerical-methods-spring-2019/) |
| Optimisation | [20](#course-algorithms-ch20) | [MIT 18.335J Introduction to Numerical Methods](https://ocw.mit.edu/courses/18-335j-introduction-to-numerical-methods-spring-2019/) |
| Interpolation and approximation | [21](#course-algorithms-ch21) | [MIT 18.330 Introduction to Numerical Analysis](https://ocw.mit.edu/courses/18-330-introduction-to-numerical-analysis-spring-2012/) |
| Monte Carlo methods | [22](#course-algorithms-ch22) | [Owen, Monte Carlo theory, methods and examples](https://artowen.su.domains/mc/) |
| Sketching, streaming and parallel algorithms | [23](#course-algorithms-ch23), [24](#course-algorithms-ch24) | [Leskovec, Rajaraman and Ullman, Mining of Massive Datasets](http://www.mmds.org/) |
:::

(course-algorithms-code-conventions)=
## Code conventions

The maths lives in the sketches, not in display equations. Each card's sketch is its build step on Mediterranean SST, in the stack's sketch style: a short paragraph defining every symbol, a shapes header, then above each line the equation it computes in Unicode with its units in brackets, as in `# m_p = ΔΩ_p A_p [kg]`, and the shape it produces. `[–]` marks a dimensionless quantity. Library calls use the public APIs of NumPy, SciPy, JAX and the others below, unchecked against any version; helpers the sketches name but do not define, such as `alpha_shape` or `viterbi`, are left for the student to write. No GeoStack name is used and nothing has been run. The sketches share these imports.

```{code-block} python
:caption: The imports every sketch assumes.
import hashlib
import re
from itertools import pairwise

import einx
import jax
import jax.numpy as jnp
import numcodecs
import numpy as np
import numpyro
import ruptures as rpt
from numpy.linalg import norm
from scipy import interpolate, ndimage, optimize, signal, spatial
from scipy.cluster import hierarchy
from scipy.interpolate import RBFInterpolator
from scipy.optimize import linear_sum_assignment
from scipy.spatial import ConvexHull, cKDTree
from skimage import filters
from sklearn.cluster import DBSCAN
from sklearn.linear_model import RANSACRegressor
```

(course-algorithms-part-1)=
## Part I · Foundations

Before any axis: what an algorithm costs on real hardware, the five paradigms every later chapter is tagged with, the numbers themselves (precision, units, conservation), scale, which applies to every axis and so comes first, and the strings and hashes that name and identify every granule.

(course-algorithms-ch0)=
### 0 · Cost models and paradigms

**Core** · work, span, bandwidth, memory; the five paradigms · stages 2 · Gaps, 3 · Climatology · D&C, DP, greedy, rand, iter · accelerator: **jit**

A river delivers water at the rate of its narrowest reach, however wide the rest is. A satellite pipeline is the same: it runs at the speed of its slowest resource, and that is usually memory bandwidth or disk, not arithmetic.

Builds on
: nothing: start here

Algorithms
: asymptotic analysis and the master theorem; amortised cost; work and span; the roofline model; I/O complexity and the external-memory model; cache-oblivious layouts; the five paradigms (divide and conquer, dynamic programming, greedy, randomised, iterative) with one small example each.

Data structures
: none of its own: this chapter teaches how each later data structure is costed.

Geoscience
: A daily 0.05° climatology of Mediterranean SST over 42 years reads about 18 GB and does one add per value: memory-bound, so the layout decides the time.

ML
: Attention and convolutions are judged on the same roofline; a model that is fast in flops can be slow in bytes.

Cost
: Teaches the rule used on every card: count bytes moved as well as operations, and count span as well as work. The hardware itself is orchestration chapter 1.

:::{dropdown} Transitions and scales
Transitions
: all five

Across scales
: Cost changes regime with size: a scene fits in GPU memory, an archive does not, and the winning algorithm changes with it.
:::

:::{caution} Pitfall
The first call of a jitted function times compilation, and JAX returns before the work is done: warm up and block until ready before timing.
:::

::::{exercise} Build
:label: course-algorithms-build-0
:nonumber:
Count the bytes and flops of a daily SST climatology and place it on a roofline.
::::

::::{solution} course-algorithms-build-0
:class: dropdown
Counting bytes and flops for a daily climatology of 0.05° SST over the Mediterranean.

```python
# Shapes: T = 15,340 days (1982–2023); N = 340 × 860 cells at 0.05°

# bytes read for a daily climatology: T · N · 4   [B]
# → ()
bytes_read = 15_340 * 340 * 860 * 4

# flops per byte: one add per value read   [flop B⁻¹]
intensity = 1 / 4

# roofline: memory-bound if intensity < peak_flops / bandwidth   [–]
memory_bound = intensity < peak_flops / bandwidth
seconds_estimate = bytes_read / bandwidth
```
::::

(course-algorithms-ch1)=
### 1 · Quantities: numbers, precision, units and conservation

**Core** · compensated sums, units, conservative remapping, GCD and modular arithmetic · stages 3 · Climatology, 6 · Statistics · D&C, iter · accelerator: **jit**

A rain-gauge network that loses a drop at every hand-off ends up reporting a drought. Totals over millions of pixels lose mass the same way in floating point, and a regridding that does not conserve loses it again.

Builds on
: [0 · Cost models and paradigms](#course-algorithms-ch0)

Algorithms
: floating point, unit roundoff and catastrophic cancellation; pairwise, Kahan and Neumaier summation; mixed precision and accumulating in float64; dimensional analysis, unit checking and conversion; Buckingham $\pi$ groups; conservative remapping by overlap areas; mass fixers and positivity limiters (clipping with redistribution, flux-corrected transport); fill values, masks, and integers packed with a scale and offset; GCD and LCM; modular arithmetic; bit manipulation.

Data structures
: quantities with units, masks, packed integer arrays with scale and offset, sparse overlap matrices.

Geoscience
: SST in kelvin and degrees, area weights $\cos\varphi$, and a 42-year mean that drifts in float32 unless accumulated carefully.

ML
: Mixed-precision training keeps a float32 master copy of the weights for the same reason; dimensionless inputs built from $\pi$ groups help models transfer between regimes.

Cost
: A compensated sum does about four times the flops of a plain one, which is free on bandwidth-bound data; conservative remapping is a polygon-overlap problem (chapter 8) solved once, then a sparse matrix–vector product.

:::{dropdown} Transitions and scales
Transitions
: derive

Across scales
: Totals must agree across resolutions: a conservative remap guarantees it, an interpolation does not.
:::

:::{caution} Pitfall
Longitude in −180 to 180 mixed with 0 to 360; fill values such as −9999 summed as data; an integer packed with a scale and offset summed before unpacking; float32 accumulators on large regions; a units slip between $\text{ppb}\cdot\text{m}$ and $\text{kg m}^{-2}$.
:::

::::{exercise} Build
:label: course-algorithms-build-1
:nonumber:
Compute area-weighted basin means and show float32 drift over 42 years.
::::

::::{solution} course-algorithms-build-1
:class: dropdown
Area-weighted means and accumulation error. $w = \cos\varphi$ is the cell weight; $T$ is temperature.

```python
# Shapes: T days × N_lat × N_lon

# area-weighted mean SST: Σ wᵢ Tᵢ / Σ wᵢ, w = cos φ   [°C]
# (T, N_lat, N_lon) → (T,)
weights = np.cos(np.deg2rad(lat))[:, None] * ocean_mask
basin_mean = (sst_c * weights).sum((1, 2)) / weights.sum()

# a 40-year mean in float32 drifts; compensated (Kahan) or float64 does not   [°C]
naive = np.float32(0)
for day in basin_mean.astype(np.float32):
    naive += day
exact = math.fsum(basin_mean.astype(np.float64))
drift = naive / len(basin_mean) - exact / len(basin_mean)
```
::::

(course-algorithms-ch2)=
### 2 · Scale and resolution: multiscale thinking

**Core** · resolution, aliasing, aggregation, scale space, representativeness · stages 2 · Gaps, 4 · Events · D&C, iter · accelerator: **jit**

A coastline has no length until you say how long your ruler is. Every geophysical quantity is the same: a plume, a rate, a spectrum or a trend exists only at a resolution, and moving between resolutions is an algorithm with errors of its own.

Builds on
: [0 · Cost models and paradigms](#course-algorithms-ch0); [1 · Quantities: numbers, precision, units and conservation](#course-algorithms-ch1)

Algorithms
: the sampling theorem and aliasing on every axis; anti-alias filtering before decimation; block averaging and coarsening by integer factors; Gaussian pyramids and scale space; aggregation of time series (hour to day to month) and spectral binning; power spectra and spectral slopes; representativeness error and the modifiable areal unit problem; scale-dependent detection limits; finding the coarsest level at which an answer stops changing.

Data structures
: pyramids of arrays at factor-of-two resolutions, aggregation keys, scale-indexed stacks.

Geoscience
: Heatwave area depends on resolution: the 0.25° and 0.05° products disagree, and the SST spectrum shows why.

ML
: Every resolution choice in a model (patch size, pooling, receptive field) is a scale decision. Multiscale networks and learned downscaling come later, in chapter 18, once this vocabulary is in place.

Cost
: A full 2-D pyramid costs $1 + \frac{1}{4} + \frac{1}{16} + \dots = \frac{4}{3}$ of its base level; build it once and read the level each question needs. Filters and block means are fixed stencils that jit.

:::{dropdown} Transitions and scales
Transitions
: grid, map

Across scales
: The theme starts here; every later card carries this line.
:::

:::{caution} Pitfall
Decimating without a filter aliases; the mean of a ratio is not the ratio of means; averages over uneven times are biased; averaging densities of unequal cells does not conserve (chapter 1).
:::

::::{exercise} Build
:label: course-algorithms-build-2
:nonumber:
Compare heatwave area at 0.25° and 0.05°, and explain it with the SST spectrum.
::::

::::{solution} course-algorithms-build-2
:class: dropdown
Resolution changes the answer: heatwave area at 0.25° and 0.05°. $\mathrm{SST}'$ is the anomaly and $p_{90}$ the threshold.

```python
# Shapes: the same day at 0.25° and 0.05°

# heatwave area A = Σ (cell area where SST′ > p₉₀)   [km²]
# (N_lat, N_lon) → () at each resolution
area_fine = (cell_area_005 * (anom_005 > p90_005)).sum()
area_coarse = (cell_area_025 * (anom_025 > p90_025)).sum()

# spectrum of SST along a section shows what the coarse grid cannot hold
# (N_x,) → (N_x/2 + 1,)
power = np.abs(np.fft.rfft(section_005 - section_005.mean())) ** 2
```
::::

(course-algorithms-ch3)=
### 3 · Strings, hashing and identifiers

**Core** · pattern matching, automata, rolling hashes, content addressing · stages 1 · Satellites · rand, DP · accelerator: **host**

Every granule, tile and product has a name, and a pipeline spends a surprising share of its life finding, parsing and comparing names, or proving that two files are the same without reading them twice.

Builds on
: [0 · Cost models and paradigms](#course-algorithms-ch0)

Algorithms
: naive, Knuth–Morris–Pratt and Boyer–Moore matching; Rabin–Karp and rolling hashes; Aho–Corasick for many patterns at once; regular expressions as finite automata; tries and suffix arrays for prefix and substring queries; universal hashing; cryptographic hashes and content addressing; content-defined chunking for deduplication; symbolic aggregate approximation (SAX), which turns a series into a word. Edit distance, the DP behind fuzzy name matching, is in chapter 11.

Data structures
: strings, automaton tables, tries, suffix arrays, hash digests.

Geoscience
: Parsing a 42-year archive of daily file names, deduplicating re-downloads by content hash, and finding missing days.

ML
: Tokenisers are tries and automata; datasets are deduplicated by exact hashes and by MinHash (chapter 23); the hashing trick encodes categorical features.

Cost
: KMP and Rabin–Karp $\mathcal{O}(n + m)$; a regular expression compiled to a DFA $\mathcal{O}(n)$; content-defined chunking $\mathcal{O}(n)$ with one rolling hash. Text work, on the host.

:::{dropdown} Transitions and scales
Transitions
: all five

Across scales
: Geohash and H3 identifiers are multiscale: drop a character or a level and you have the parent cell.
:::

:::{caution} Pitfall
Naming conventions change between processing baselines; a loose pattern accepts the wrong product; hashing a path instead of the bytes; Python's built-in hash is salted per process and must never be stored.
:::

::::{exercise} Build
:label: course-algorithms-build-3
:nonumber:
Parse, deduplicate and find gaps in 42 years of daily SST files.
::::

::::{solution} course-algorithms-build-3
:class: dropdown
Parsing, deduplicating and finding gaps in a file archive.

```python
# Shapes: N_f files for 1982–2023

# parse "YYYYMMDD-PRODUCT-L4-…-vX.Y.nc" into fields
pattern = re.compile(
    r"(?P<date>\d{8})-(?P<product>[A-Z0-9_]+)-L4.*-v(?P<version>[\d.]+)\.nc"
)
files = pd.DataFrame([pattern.match(p.name).groupdict() | {"path": p} for p in paths])

# the same bytes count once: dedupe by content hash   [–]
files["sha256"] = [hashlib.sha256(p.read_bytes()).hexdigest() for p in files.path]
unique = files.drop_duplicates("sha256")

# missing days in the record
missing = pd.date_range("1982-01-01", "2023-12-31").difference(
    pd.to_datetime(unique.date)
)
```
::::

(course-algorithms-part-2)=
## Part II · Space

Algorithms over where things are: ordering cells and keys, finding neighbours, working on rasters, connecting pixels into objects and measuring shapes. Most of a detection pipeline lives here, and most of it fights the accelerator.

(course-algorithms-ch4)=
### 4 · Ordering and selection

**Core** · sorting, quantiles, top-k, space-filling curves · stages 3 · Climatology, 4 · Events · D&C, rand · accelerator: **jit**

Sorting is putting rocks in a sieve stack by size; selection is asking only which rock sits at the 99th percentile, which needs far less work. A space-filling curve is threading a single string through every cell of a map so that cells close on the string are close on the ground.

Builds on
: [0 · Cost models and paradigms](#course-algorithms-ch0)

Algorithms
: merge sort, quicksort and radix sort (the GPU sort); quickselect and median of medians; quantiles and order statistics; top-k; argsort for grouping and segment reductions; binary search and searchsorted; Morton (Z-order) and Hilbert curves.

Data structures
: arrays, permutations, sort keys, segment ids.

Geoscience
: The 90th-percentile threshold per day of year in an 11-day window, by selection; the ten hottest days by partial sort.

ML
: Top-k sampling and mixture-of-experts routing are selections; sorting by key groups ragged data into fixed-shape segments for batching.

Cost
: Sort $\mathcal{O}(n \log n)$; selection $\mathcal{O}(n)$ expected; radix $\mathcal{O}(n w)$ for $w$-bit keys. Choosing selection over sorting is often the whole win.

:::{dropdown} Transitions and scales
Transitions
: retrieve, derive

Across scales
: Morton and Hilbert keys are hierarchical: a key prefix is a coarser cell, so one sort serves every resolution.
:::

:::{caution} Pitfall
Cloud and no-data pixels are NaN or masked; a quantile over them is wrong or NaN. Mask first, then select.
:::

::::{exercise} Build
:label: course-algorithms-build-4
:nonumber:
Compute the day-of-year 90th percentile by selection, and the ten hottest days by partial sort.
::::

::::{solution} course-algorithms-build-4
:class: dropdown
Percentile thresholds by selection. d is day of year, x a cell.

```python
# Shapes: T years × 366 days × N cells

# p₉₀(d, x): 90th percentile over all years in an 11-day window around day d   [°C]
# (T, 366, N) → (366, N), by selection, not by sorting everything
padded = np.pad(sst_by_doy, ((0, 0), (5, 5), (0, 0)), mode="wrap")
window = sliding_window_view(padded, 11, axis=1)
# (T, 366, N, 11) → (366, N)
p90 = np.quantile(window.transpose(1, 2, 0, 3).reshape(366, n_cells, -1), 0.9, axis=-1)

# top 10 hottest days in the basin mean, by partial sort O(T)   [°C]
top10 = np.argpartition(basin_mean, -10)[-10:]
```
::::

(course-algorithms-ch5)=
### 5 · Spatial search

**Core** · cell lists, k-d and ball trees, R-trees, global grids · stages 1 · Satellites · D&C, rand · accelerator: **rewrite**

Finding the nearest well to a plume by measuring the distance to every well on Earth works, but a map divided into counties lets you check only the county you are in and its neighbours.

Builds on
: [4 · Ordering and selection](#course-algorithms-ch4)

Algorithms
: uniform grids and cell lists; k-d trees and ball trees; R-trees for bounding boxes; quadtrees and octrees; geohash; discrete global grids (H3, S2, HEALPix); range, radius and k-nearest queries; approximate neighbours (locality-sensitive hashing, HNSW graphs).

Data structures
: trees of bounding boxes, hash maps from cell to points, sorted cell keys.

Geoscience
: Argo floats and drifters matched to their nearest grid cell on the sphere, by a k-d tree.

ML
: Graph neural networks build their edges with radius queries; retrieval and kNN baselines are spatial search in feature space.

Cost
: Tree build $\mathcal{O}(n \log n)$, query $\mathcal{O}(\log n)$ in low dimension. Trees are pointer-chasing and stay on the host; on a GPU, brute force or a sorted cell list beats a tree below about $10^5$ points.

:::{dropdown} Transitions and scales
Transitions
: grid, derive

Across scales
: Trees and global grids are hierarchies of cells; a query descends from coarse to fine.
:::

:::{caution} Pitfall
Longitude–latitude boxes break at the antimeridian and the poles, and projected metres distort far from the projection centre: search on unit vectors.
:::

::::{exercise} Build
:label: course-algorithms-build-5
:nonumber:
Match Argo floats to grid cells with a k-d tree and compute their SST bias.
::::

::::{solution} course-algorithms-build-5
:class: dropdown
Matching Argo floats to grid cells on the sphere.

```python
# Shapes: N_a Argo surface points; N cells

# k-d tree over cell centres on the unit sphere
# (N, 3) → tree
tree = cKDTree(lonlat_to_unit(cell_lon, cell_lat))

# nearest cell to each float: chord distance → great-circle   [km]
# (N_a, 3) → (N_a,), (N_a,)
chord, cell_idx = tree.query(lonlat_to_unit(argo_lon, argo_lat))
dist_km = 2 * 6371 * np.arcsin(chord / 2)

# in-situ minus satellite at the matched cell and day   [°C]
bias = argo_sst - sst_l4[argo_day, cell_idx]
```
::::

(course-algorithms-ch6)=
### 6 · Rasters: morphology, distance transforms and filters

*Elective* · opening and closing, distance to features, rank filters, integral images · stages 2 · Gaps, 4 · Events · D&C, iter · accelerator: **jit**

A raster is a field on a chessboard. Morphology asks what survives when every shape is shaved or padded by one square; a distance transform writes on every square how far it is to the nearest coast.

Builds on
: [2 · Scale and resolution: multiscale thinking](#course-algorithms-ch2)

Algorithms
: binary and grey morphology (dilation, erosion, opening, closing, top-hat); structuring elements; exact Euclidean distance transforms in linear time, chamfer approximations; median and rank filters; box and separable filters by summed-area tables; hysteresis thresholding; hole filling; Sobel gradients and edges.

Data structures
: rasters, structuring elements, summed-area tables.

Geoscience
: Cloud masks grown by dilation, heatwave pixels labelled into patches, distance to the coast by a distance transform.

ML
: Convolutions are linear filters and max-pooling is grey dilation followed by subsampling; distance transforms weight segmentation losses towards boundaries.

Cost
: Opening, distance transforms and box filters $\mathcal{O}(n)$ whatever the window; a naive median filter $\mathcal{O}(n k^2)$. Fixed stencils and cumulative sums jit well; large median windows stay on the host.

:::{dropdown} Transitions and scales
Transitions
: retrieve

Across scales
: The structuring element sets the scale of what an opening removes; openings of growing size give a granulometry, the size distribution of shapes.
:::

:::{caution} Pitfall
Morphology assumes square pixels, which a latitude–longitude grid at high latitude does not have; a distance transform is in pixels until scaled by the pixel size.
:::

::::{exercise} Build
:label: course-algorithms-build-6
:nonumber:
Dilate cloud masks, label heatwave patches and compute distance to the coast.
::::

::::{solution} course-algorithms-build-6
:class: dropdown
Raster operations on one day's map: dilation, labelling, distance transform.

```python
# Shapes: N_lat × N_lon one day

# grow the cloud mask by 2 cells: binary dilation   [–]
# (N_lat, N_lon) → (N_lat, N_lon)
cloud_grown = ndimage.binary_dilation(cloud, iterations=2)

# heatwave pixels: SST′ > p₉₀; connected components with 8-connectivity
hot = (sst - p90_today) > 0
labels, n_patches = ndimage.label(hot, structure=np.ones((3, 3)))

# distance of each ocean cell to the coast   [km]
coast_km = ndimage.distance_transform_edt(ocean) * 5.5
```
::::

(course-algorithms-ch7)=
### 7 · Graphs and networks

**Core** · traversal, components, paths, flow, partition · stages 4 · Events, 5 · Tracks · greedy, DP, iter · accelerator: **rewrite**

Pour dye into one wet pixel and watch which pixels it reaches: that is a traversal, and every pixel the dye reaches is one plume. Water running downhill over a terrain model is a graph too, with each cell pointing to its lowest neighbour.

Builds on
: [6 · Rasters: morphology, distance transforms and filters](#course-algorithms-ch6)

Algorithms
: breadth- and depth-first search; connected-component labelling (two-pass, union-find); flood fill and watershed; topological sort of a directed acyclic graph; Dijkstra, A\* and Bellman–Ford; minimum spanning trees (Kruskal, Prim); max flow and graph cuts; graph partitioning (spectral, multilevel).

Data structures
: adjacency lists and CSR matrices, union-find with path compression, queues, binary heaps.

Geoscience
: Daily patches linked into space–time events through an overlap graph and its connected components.

ML
: Message passing is one step of a traversal; graph cuts were the segmentation method before CNNs and still clean up masks.

Cost
: Traversal and labelling $\mathcal{O}(V + E)$; Dijkstra $\mathcal{O}(E \log V)$. Queues have data-dependent length, so on a GPU labelling becomes iterated min-propagation of labels to a fixed point, $\mathcal{O}(\text{diameter})$ sweeps.

:::{dropdown} Transitions and scales
Transitions
: derive

Across scales
: Multilevel partitioning coarsens, partitions, then refines; labelling at two thresholds gives a plume's core and its tail.
:::

:::{caution} Pitfall
Connectivity decides whether one plume is one component or three; isolated noise pixels become spurious plumes without a minimum size.
:::

::::{exercise} Build
:label: course-algorithms-build-7
:nonumber:
Link daily patches into events through an overlap graph.
::::

::::{solution} course-algorithms-build-7
:class: dropdown
Linking daily patches into space–time events through an overlap graph.

```python
# Shapes: N_p daily patches over T days

# overlap graph: patch (t, i) — (t+1, j) if they share cells
graph = nx.Graph()
for t in range(n_days - 1):
    a, b = labels[t].ravel(), labels[t + 1].ravel()
    pairs = set(zip(a[(a > 0) & (b > 0)], b[(a > 0) & (b > 0)]))
    graph.add_edges_from(((t, i), (t + 1, j)) for i, j in pairs)

# space–time events are the connected components   [–]
events = list(nx.connected_components(graph))
```
::::

(course-algorithms-ch8)=
### 8 · Computational geometry

**Core** · hulls, triangulations, Voronoi, polygons · stages 4 · Events · D&C, rand, greedy · accelerator: **host**

Stretch a rubber band around the pixels of a plume and let go: the shape it snaps to is the convex hull. Draw the line halfway between every pair of facilities, and each facility owns the region of ground closer to it than to any other: the Voronoi diagram.

Builds on
: [5 · Spatial search](#course-algorithms-ch5)

Algorithms
: orientation and in-circle predicates, exact arithmetic; convex hull (Graham scan, Quickhull); point in polygon; polygon clipping and overlay; Delaunay triangulation (Bowyer–Watson) and its dual, the Voronoi diagram, on the plane and the sphere; alpha shapes; line simplification (Douglas–Peucker); line rasterisation (Bresenham, DDA); polygon rasterisation and fractional coverage.

Data structures
: polygons as vertex rings, triangle lists, half-edge meshes, bounding-box trees.

Geoscience
: Event outlines as polygons, with geodesic area, clipped to the sea.

ML
: Mesh-based models (graph networks on icosahedral meshes) are built from a triangulation; Voronoi cells give the neighbourhood of scattered observations.

Cost
: Hull and Delaunay $\mathcal{O}(n \log n)$. Robust predicates and irregular outputs keep this on the host (Qhull, GEOS through shapely).

:::{dropdown} Transitions and scales
Transitions
: derive

Across scales
: Douglas–Peucker at growing tolerances gives one outline per zoom level.
:::

:::{caution} Pitfall
Floating-point orientation tests produce self-intersecting polygons; polygons that cross the antimeridian need splitting; the alpha of an alpha shape changes the area.
:::

::::{exercise} Build
:label: course-algorithms-build-8
:nonumber:
Turn an event patch into a polygon and compute its sea area.
::::

::::{solution} course-algorithms-build-8
:class: dropdown
Event outlines as polygons with geodesic area.

```python
# Shapes: one event-day patch

# outline as a polygon from the label mask, then its area on the sphere   [km²]
outline = shapely.union_all([shapely.box(*cell_bounds(i, j)) for i, j in patch_cells])
area_km2 = abs(Geod(ellps="WGS84").geometry_area_perimeter(outline)[0]) / 1e6

# clipped to the sea: outline minus land   [km²]
sea_part = outline.difference(land)
centroid = sea_part.centroid
```
::::

(course-algorithms-ch9)=
### 9 · Clustering

**Core** · k-means, DBSCAN and HDBSCAN, hierarchical, spectral · stages 4 · Events · iter, greedy, rand · accelerator: **rewrite**

Fifty detections scattered around a well pad over a year are one source seen fifty times, blurred by wind and geolocation error. Clustering decides which detections belong together, and how many sources there are.

Builds on
: [5 · Spatial search](#course-algorithms-ch5); [7 · Graphs and networks](#course-algorithms-ch7)

Algorithms
: k-means (Lloyd's algorithm) and k-means++ seeding; k-medoids; DBSCAN and HDBSCAN; single, complete and average linkage, and the dendrogram; spectral clustering; Gaussian mixtures by expectation–maximisation; choosing the number of clusters (silhouette, stability).

Data structures
: neighbour graphs from chapter 5, dendrograms, assignment arrays.

Geoscience
: Events clustered into regimes by duration, intensity, area and latitude.

ML
: Clustering embeddings gives weak labels and curates datasets; vector quantisation in VQ-VAEs is k-means; mixture models are soft clustering.

Cost
: Lloyd $\mathcal{O}(n K d)$ per iteration, and it vmaps; DBSCAN $\mathcal{O}(n \log n)$ with a spatial index, on the host; agglomerative clustering $\mathcal{O}(n^2)$ memory.

:::{dropdown} Transitions and scales
Transitions
: derive

Across scales
: A hierarchical clustering is every clustering at once, one per height; HDBSCAN keeps the clusters that are stable across scales.
:::

:::{caution} Pitfall
k-means assumes round clusters of similar size in Euclidean space, wrong on degrees of longitude and latitude; DBSCAN's $\varepsilon$ is in radians for the haversine metric; geolocation error larger than $\varepsilon$ splits one source into several.
:::

::::{exercise} Build
:label: course-algorithms-build-9
:nonumber:
Cluster events into regimes and pick k by silhouette.
::::

::::{solution} course-algorithms-build-9
:class: dropdown
Clustering events into regimes.

```python
# Shapes: N_e events × 4 features

# features: duration, peak intensity, area, mean latitude   [–] after scaling
x = StandardScaler().fit_transform(event_table[["days", "imax", "area", "lat"]])

# k-means into regimes, k chosen by silhouette   [–]
scores = {
    k: silhouette_score(x, KMeans(k, n_init=10).fit_predict(x)) for k in range(2, 7)
}
regimes = KMeans(max(scores, key=scores.get), n_init=10).fit_predict(x)
```
::::

(course-algorithms-part-3)=
## Part III · Time

Algorithms over when things happen: irregular sampling, windows, joins and calendars first, then comparing whole sequences, then recursions that carry a state forward through time.

(course-algorithms-ch10)=
### 10 · Irregular time: sampling, windows, joins and calendars

*Elective* · resampling, rolling windows, as-of joins, Lomb–Scargle, calendars · stages 1 · Satellites · D&C, greedy · accelerator: **rewrite**

A satellite visits when its orbit and the clouds allow, not on the hour. Algorithms built for evenly spaced samples quietly assume what the archive does not have.

Builds on
: [2 · Scale and resolution: multiscale thinking](#course-algorithms-ch2); [4 · Ordering and selection](#course-algorithms-ch4)

Algorithms
: irregular sampling and gaps; resampling and aggregation into calendar bins, with counts kept; rolling windows by cumulative sums, rolling minimum and maximum with a monotone deque; exponentially weighted averages for uneven spacing; as-of joins, interval joins and interval trees; Lomb–Scargle periodograms; climatologies and anomalies; calendars (360-day, no-leap), time zones and local solar time.

Data structures
: sorted timestamp arrays, interval trees, deques, calendar keys.

Geoscience
: Irregular in-situ times joined to daily maps; a calendar that folds 29 February.

ML
: Irregular series need continuous-time models (Gaussian processes, neural ODEs) or explicit time-gap features; a window that reaches into the future leaks the label.

Cost
: Sorted joins $\mathcal{O}((n + m) \log m)$ by binary search; rolling sums $\mathcal{O}(n)$; Lomb–Scargle $\mathcal{O}(n N_\omega)$ directly, near $\mathcal{O}(n \log n)$ by the non-uniform FFT of chapter 18. Cumulative sums and searchsorted jit; ragged joins stay in pandas or xarray.

:::{dropdown} Transitions and scales
Transitions
: forecast, derive

Across scales
: Resampling hour to day to week is temporal coarsening, and the count behind each bin changes with it.
:::

:::{caution} Pitfall
Mixing UTC and local solar time; date arithmetic on 360-day model calendars; a resampled mean that hides how few samples are behind it; windows counted in samples that stretch across gaps.
:::

::::{exercise} Build
:label: course-algorithms-build-10
:nonumber:
Join Argo profiles to daily maps by as-of join, with a leap-day calendar.
::::

::::{solution} course-algorithms-build-10
:class: dropdown
Irregular in-situ times joined to daily maps, and a leap-day calendar.

```python
# Shapes: N_a irregular Argo times; T daily maps

# as-of join: each profile to the latest daily map at or before it   [–]
matched = pd.merge_asof(
    argo.sort_values("time"),
    maps.sort_values("time"),
    on="time",
    tolerance=pd.Timedelta("1D"),
)

# calendar: day-of-year with 29 February folded into 28 February
doy = time.dayofyear - ((time.is_leap_year) & (time.dayofyear > 59))
```
::::

(course-algorithms-ch11)=
### 11 · Sequences: alignment, change points and compression

**Core** · DTW, change points, motifs, codecs · stages 4 · Events · DP, greedy · accelerator: **rewrite**

Two seismograms of the same quake arrive stretched differently; dynamic time warping slides and stretches one along the other until the wiggles line up. Change-point detection asks where a series stopped behaving like its past.

Builds on
: [3 · Strings, hashing and identifiers](#course-algorithms-ch3); [10 · Irregular time: sampling, windows, joins and calendars](#course-algorithms-ch10)

Algorithms
: edit distance and dynamic time warping; cross-correlation by FFT; matrix profile and motif discovery; change points (binary segmentation, PELT); run detection with hysteresis thresholds; run-length and delta encoding; lossless codecs (shuffle plus LZ4 or zstd in Blosc); lossy bit rounding and quantisation.

Data structures
: 1-D arrays, DP tables, ring buffers, compressed chunks.

Geoscience
: Heatwave detection as runs: at least five days above the threshold, gaps of two days merged (Hobday et al., 2016).

ML
: Sequence alignment is attention with a monotone constraint; CTC loss is a DP over alignments; learned compressors are judged against these codecs.

Cost
: DTW $\mathcal{O}(nm)$ time and memory, or $\mathcal{O}(n)$ with a band; PELT $\mathcal{O}(n)$ expected. DTW vectorises along anti-diagonals in a scan; codecs run on the host inside the Zarr store.

:::{dropdown} Transitions and scales
Transitions
: derive

Across scales
: Multiscale DTW aligns coarse versions first, then refines; a change point found at weekly resolution may be noise at daily.
:::

:::{caution} Pitfall
Unbanded DTW warps pathologically; the PELT penalty $\beta$ sets how many changes are found; bit rounding before computing statistics biases them.
:::

::::{exercise} Build
:label: course-algorithms-build-11
:nonumber:
Detect marine heatwaves at one cell by run lengths, with gap merging.
::::

::::{solution} course-algorithms-build-11
:class: dropdown
Heatwave detection by run lengths, after Hobday et al. (2016).

```python
# Shapes: T days at one cell

# Hobday et al. (2016): SST′ > p₉₀ for ≥ 5 days; gaps ≤ 2 days merged
hot = sst > p90
runs = np.diff(np.concatenate([[0], hot.astype(int), [0]]))
starts, stops = np.where(runs == 1)[0], np.where(runs == -1)[0]

# merge short gaps, keep runs of ≥ 5 days
merged = merge_gaps(list(zip(starts, stops)), max_gap=2)
events = [(a, b) for a, b in merged if b - a >= 5]

# intensity: max of SST − climatology over each event   [°C]
intensity = [np.max(sst[a:b] - clim[a:b]) for a, b in events]
```
::::

(course-algorithms-ch12)=
### 12 · Recursions over time

**Core** · Bellman, Viterbi, Kalman smoothing, memoised models · stages 3 · Climatology · DP · accelerator: **jit**

The best route home from any junction does not depend on how you got to that junction. Solve each junction once, keep the answer, and the whole map follows. A Kalman filter keeps one answer per time step in the same way.

Builds on
: [11 · Sequences: alignment, change points and compression](#course-algorithms-ch11)

Algorithms
: Bellman's principle; memoisation and tabulation; Viterbi and forward–backward on hidden Markov models; Kalman filter and Rauch–Tung–Striebel smoother as DP on a chain; belief propagation on trees; LQR; least-cost paths over rasters; knapsack; lookup tables as memoised forward models.

Data structures
: DP tables (2-D arrays), chains and trees, lookup tables.

Geoscience
: A one-pass running mean and variance (Welford) for the climatology, as new days arrive.

ML
: State-space models (S4, Mamba) are linear recursions run as scans; reinforcement learning is approximate DP.

Cost
: $\mathcal{O}(T S^2)$ for Viterbi with $S$ states. A recursion is a `lax.scan`; for linear-Gaussian models an associative scan (chapter 24) makes it $\mathcal{O}(\log T)$ in span.

:::{dropdown} Transitions and scales
Transitions
: forecast

Across scales
: The process variance per unit time is the scale knob: it decides whether the smoother follows daily swings or a seasonal level.
:::

:::{caution} Pitfall
Wrong noise variances make the filter overconfident; a process variance that ignores the gap between overpasses treats a month like a day.
:::

::::{exercise} Build
:label: course-algorithms-build-12
:nonumber:
Compute the climatology with Welford's recursion in one pass.
::::

::::{solution} course-algorithms-build-12
:class: dropdown
Welford's one-pass recursion for mean and variance.

```python
# Shapes: T days × N cells

# Welford's recursion for a running mean and variance, one pass   [°C], [°C²]
# μₙ = μₙ₋₁ + (xₙ − μₙ₋₁)/n;  Mₙ = Mₙ₋₁ + (xₙ − μₙ₋₁)(xₙ − μₙ)
def welford(carry, x):
    n, mean, m2 = carry
    n = n + 1
    delta = x - mean
    mean = mean + delta / n
    return (n, mean, m2 + delta * (x - mean)), None


init = (0, jnp.zeros(n_cells), jnp.zeros(n_cells))
(n, mean, m2), _ = jax.lax.scan(welford, init, sst)
variance = m2 / (n - 1)
```
::::

(course-algorithms-part-4)=
## Part IV · Spectra and variables

The third axis of remote-sensing data: bands and variables at one place and time. Methane is a faint absorption inside a loud surface spectrum, and this axis is where it is told apart.

(course-algorithms-ch13)=
### 13 · Spectral algorithms: matching, unmixing and continuum removal

*Elective* · spectral angle, NNLS unmixing, continuum removal, band reduction · stages 3 · Climatology · greedy, iter · accelerator: **rewrite**

A pixel's spectrum is a chord; unmixing asks which notes, the surface materials, make it and how loud each is. Methane is one faint note in a loud chord, and some paints and carbonates play a note close to it.

Builds on
: [1 · Quantities: numbers, precision, units and conservation](#course-algorithms-ch1); [2 · Scale and resolution: multiscale thinking](#course-algorithms-ch2); [8 · Computational geometry](#course-algorithms-ch8)

Algorithms
: band ratios and indices; continuum removal by the upper convex hull; spectral angle mapping and matched-filter detection; linear unmixing, NNLS by the Lawson–Hanson active set, fully constrained unmixing; endmember extraction by convex geometry (N-FINDR, vertex component analysis); PCA, minimum noise fraction and band selection; spectral resampling between instruments through their response functions; absorption-band finding.

Data structures
: spectra as pixel-by-band matrices, endmember libraries, spectral-response matrices.

Geoscience
: A harmonic climatology (annual and semi-annual), and the spectrum of what it leaves.

ML
: 1-D convolutions and transformers along the band axis; PCA as preprocessing; unmixing as a non-negative autoencoder.

Cost
: Spectral angles are one pass over the cube. NNLS by active set is $\mathcal{O}(N_b N_e^2)$ per step with a data-dependent step count, so it stays on the host; projected gradient with a fixed step count vmaps over pixels.

:::{dropdown} Transitions and scales
Transitions
: retrieve

Across scales
: Spectral resolution is a scale: a 10 nm and a 200 nm instrument see the same absorption as a resolved band or as a dip in one channel.
:::

:::{caution} Pitfall
Water-vapour bands are noisy and must be masked; radiance and reflectance mixed; near-collinear endmembers make abundances unstable; band centres differ between instruments.
:::

::::{exercise} Build
:label: course-algorithms-build-13
:nonumber:
Fit a harmonic climatology and inspect the anomaly spectrum.
::::

::::{solution} course-algorithms-build-13
:class: dropdown
A harmonic climatology and the spectrum of what is left.

```python
# Shapes: T days at one cell

# climatology as harmonics, k = 1, 2:
# c(t) = a₀ + Σ_k aₖ cos(2πkt/365.25) + bₖ sin(2πkt/365.25)   [°C]
# (T,) → (T, 5)
phase = 2 * np.pi * day_of_record / 365.25
design = np.column_stack(
    [
        np.ones_like(phase),
        np.cos(phase),
        np.sin(phase),
        np.cos(2 * phase),
        np.sin(2 * phase),
    ]
)
coef, *_ = np.linalg.lstsq(design, sst, rcond=None)
anomaly = sst - design @ coef

# power spectrum of the anomaly: what the harmonics left behind   [°C² cpd⁻¹]
freq, power = scipy.signal.welch(anomaly, fs=1.0, nperseg=1024)
```
::::

(course-algorithms-part-5)=
## Part V · Couplings

Algorithms that only exist on combined axes: putting samples from different geometries side by side, following objects through space and time, choosing where and when to look next, and recognising when that choice is a provably hard problem.

(course-algorithms-ch14)=
### 14 · Collocation and resampling across geometries

*Elective* · matchups, swath to grid, reprojection, point location · stages 1 · Satellites, 2 · Gaps · D&C, greedy · accelerator: **rewrite**

Two instruments never sample the same place at the same moment. Collocation decides which samples count as the same, and resampling moves a field from one sampling geometry to another without inventing or losing anything.

Builds on
: [2 · Scale and resolution: multiscale thinking](#course-algorithms-ch2); [5 · Spatial search](#course-algorithms-ch5); [10 · Irregular time: sampling, windows, joins and calendars](#course-algorithms-ch10)

Algorithms
: space–time range joins and matchup windows; swath to grid by inverse mapping, nearest-neighbour or Gaussian-weighted over a k-d tree; bilinear interpolation on curvilinear grids by point location (walking search, cell inversion); reprojection between coordinate reference systems, forward versus inverse mapping; area-weighted resampling from footprint overlaps; level transitions L1 to L2 to L3.

Data structures
: k-d trees over swath pixels, sparse resampling-weight matrices built once and reused, curvilinear coordinate arrays.

Geoscience
: Cloudy L3 swath pixels binned onto the L4 grid, then coarsened conservatively.

ML
: Training pairs for any satellite model come from matchups, and the window decides the label noise; graph models on native swaths avoid resampling altogether.

Cost
: Weights are built once in $\mathcal{O}(n \log n)$ with a tree, then applied as a sparse product in $\mathcal{O}(\text{nnz})$, which jits and is reused for every scene with the same geometry.

:::{dropdown} Transitions and scales
Transitions
: grid

Across scales
: The matchup window and the radius of influence are scales; a mismatch between them is representativeness error.
:::

:::{caution} Pitfall
Forward mapping leaves holes; a missing neighbour comes back as an out-of-range index; a wide matchup window adds representativeness error, a narrow one leaves no pairs; swaths cross the antimeridian.
:::

::::{exercise} Build
:label: course-algorithms-build-14
:nonumber:
Bin a day of L3 swaths onto the L4 grid and coarsen it.
::::

::::{solution} course-algorithms-build-14
:class: dropdown
Binning swath pixels onto a grid, then coarsening conservatively.

```python
# Shapes: N_s L3 swath pixels; N_lat × N_lon L4 grid

# bin swath pixels into grid cells: mean of the pixels in each cell   [°C]
# (N_s,) → (N_lat, N_lon)
i = np.floor((lat_px - lat0) / 0.05).astype(int)
j = np.floor((lon_px - lon0) / 0.05).astype(int)
sums = np.bincount(i * n_lon + j, weights=sst_px, minlength=n_lat * n_lon)
counts = np.bincount(i * n_lon + j, minlength=n_lat * n_lon)
l3_on_grid = (sums / np.where(counts, counts, np.nan)).reshape(n_lat, n_lon)

# 0.05° → 0.25°: conservative block mean   [°C]
coarse = l3_on_grid.reshape(n_lat // 5, 5, n_lon // 5, 5).mean((1, 3))
```
::::

(course-algorithms-ch15)=
### 15 · Tracking features through space and time

*Elective* · space–time labelling, linking, gated assignment, NMS · stages 5 · Tracks · greedy, DP · accelerator: **host**

An eddy is a shape that moves; a plume is a shape that comes back. Tracking links the detections at one time to those at the next, so that each track tells the story of one object.

Builds on
: [7 · Graphs and networks](#course-algorithms-ch7); [12 · Recursions over time](#course-algorithms-ch12)

Algorithms
: connected components in space–time, labelling over (t, y, x); overlap-based linking; Hungarian assignment with gating and dummy rows for births and deaths; Kalman prediction to gate links; multiple-hypothesis tracking; splits and merges; non-maximum suppression within a scene; Lagrangian trajectories as tracks.

Data structures
: track tables (id, time, state), cost matrices, label volumes.

Geoscience
: Events tracked day to day by overlap, and the anticyclonic eddies beneath them found by closed SSH contours.

ML
: Multi-object tracking in vision (SORT, DeepSORT) is this chapter with learned appearance costs; DETR trains with a Hungarian matching loss.

Cost
: Hungarian $\mathcal{O}(n^3)$ per pair of time steps; space–time labelling $\mathcal{O}(n)$. Track bookkeeping is ragged and stays on the host.

:::{dropdown} Transitions and scales
Transitions
: derive

Across scales
: Coarse time steps need wider gates; fine ones split and merge more tracks.
:::

:::{caution} Pitfall
Hungarian assignment always matches something, so new and vanished sources need dummy rows; geolocation error between sensors can be larger than the plume.
:::

::::{exercise} Build
:label: course-algorithms-build-15
:nonumber:
Track events by overlap and find the eddies beneath them.
::::

::::{solution} course-algorithms-build-15
:class: dropdown
Tracking events by overlap, and the eddies beneath them.

```python
# Shapes: events on days t and t+1; eddies from SSH contours

# match events day to day by overlap ratio |A ∩ B| / |A ∪ B| ≥ 0.3   [–]
def iou(a, b):
    return len(a & b) / len(a | b)


links = [
    (i, j)
    for i, a in enumerate(today)
    for j, b in enumerate(tomorrow)
    if iou(a, b) >= 0.3
]

# anticyclonic eddies (closed SSH maxima) under each event   [–]
eddies = detect_closed_contours(ssh_today, step=0.002, kind="anticyclonic")
under = [e for e in eddies if any(e.contains(c) for c in event_centroids)]
```
::::

(course-algorithms-ch16)=
### 16 · Choosing what to observe: scheduling and placement

**Core** · greedy tasking, submodular placement, set cover, batching · stages 1 · Satellites · greedy, DP · accelerator: **host**

With one satellite and a budget of looks, take the site that adds the most new information, then the next best given what you already have, and so on. For many placement problems that simple habit is provably close to the best plan.

Builds on
: [5 · Spatial search](#course-algorithms-ch5); [15 · Tracking features through space and time](#course-algorithms-ch15)

Algorithms
: exchange arguments and when greedy is optimal; interval scheduling and earliest-deadline-first; set cover; submodular maximisation and lazy greedy with a priority queue; cost-benefit greedy for unequal costs; k-center and k-means++ seeding; bin packing for job batching; orbit-constrained scheduling as interval selection.

Data structures
: priority queues, sets, sorted intervals.

Geoscience
: Where to put five floats to cover the most heatwave days: greedy placement.

ML
: Active learning and Bayesian experimental design choose points greedily; k-means++ is greedy seeding with randomisation.

Cost
: Plain greedy $\mathcal{O}(k n)$ evaluations of $f$; lazy greedy far fewer in practice. Heaps and data-dependent loops keep it on the host.

:::{dropdown} Transitions and scales
Transitions
: derive

Across scales
: Plan coarse, which basins this month, then fine, which sites this week.
:::

:::{caution} Pitfall
The guarantee needs diminishing returns; sites with unequal costs need the cost-benefit variant; greedy never revisits a choice.
:::

::::{exercise} Build
:label: course-algorithms-build-16
:nonumber:
Place five floats greedily to cover the most heatwave days.
::::

::::{solution} course-algorithms-build-16
:class: dropdown
Greedy placement of floats to cover heatwave days.

```python
# Shapes: N_c candidate float sites; budget B = 5 floats

# greedy placement: each float covers cells within 50 km; maximise event-days covered
covered = np.zeros(n_cells, bool)
chosen = []
for _ in range(5):
    gains = [(event_days[cover[c] & ~covered]).sum() for c in candidates]
    best = candidates[int(np.argmax(gains))]
    chosen.append(best)
    covered |= cover[best]
```
::::

(course-algorithms-ch17)=
### 17 · Hard problems: linear and integer programs, search and intractability

**Core** · P and NP, reductions, LP and duality, branch and bound, local search · stages 5 · Tracks · iter, rand, greedy · accelerator: **host**

Some planning problems get only a little harder as they grow; others explode. Knowing which kind you face decides whether to solve exactly, solve a relaxation, or settle for a guaranteed approximation such as chapter 16's greedy plan.

Builds on
: [16 · Choosing what to observe: scheduling and placement](#course-algorithms-ch16)

Algorithms
: P, NP, NP-completeness and reductions; set cover, knapsack and graph partitioning as NP-hard; linear programming by simplex and interior points, duality and shadow prices; integer programs, LP relaxation and rounding; branch and bound and cutting planes; backtracking and constraint satisfaction; local search, simulated annealing and genetic algorithms; approximation ratios.

Data structures
: constraint matrices, search trees, incumbent solutions and bounds.

Geoscience
: Events matched between days optimally by the Hungarian algorithm.

ML
: Optimal-transport losses, structured prediction and differentiable combinatorial layers are linear programs; learned heuristics steer branch and bound.

Cost
: Linear programs are polynomial by interior points; integer programs are exponential in the worst case but often solved well by branch and bound under a time limit. Host-side solvers (HiGHS through SciPy, OR-Tools).

:::{dropdown} Transitions and scales
Transitions
: derive

Across scales
: Coarse-to-fine decomposition turns one intractable plan into many small tractable ones.
:::

:::{caution} Pitfall
A program that solves in seconds at 50 sites may not finish at 500; rounding a relaxation can break constraints; a time-limited solver returns a feasible plan, not an optimal one, so report its gap.
:::

::::{exercise} Build
:label: course-algorithms-build-17
:nonumber:
Match events between days with the Hungarian algorithm.
::::

::::{solution} course-algorithms-build-17
:class: dropdown
Optimal matching of events between days by the Hungarian algorithm.

```python
# Shapes: N_a events today, N_b tomorrow

# optimal one-to-one matching: minimise Σ cost, cost = 1 − IoU   [–]
# (N_a, N_b) → pairs
cost = 1 - np.array([[iou(a, b) for b in tomorrow] for a in today])
rows, cols = scipy.optimize.linear_sum_assignment(cost)
matches = [(r, c) for r, c in zip(rows, cols) if cost[r, c] < 0.7]
```
::::

(course-algorithms-part-6)=
## Part VI · Fields and distributions

The bridge to continuous fields and probability, opening with the second half of the multiscale theme, where the hierarchy itself becomes the algorithm and multiscale learning finally makes sense; then solving, optimising, interpolating, sampling and compressing. The maths is in the operator lens; these chapters are about the iteration, its convergence and its cost.

(course-algorithms-ch18)=
### 18 · Multiscale II: hierarchical, fast and learned methods

**Core** · FFT, wavelets, multigrid, fast multipole, U-Nets, downscaling · stages 2 · Gaps · D&C · accelerator: **jit**

To feel the pull of a distant galaxy you do not add up its stars one by one: from far enough away it is one mass. Fast methods split a problem into a hierarchy and treat everything far away as a summary.

Builds on
: [2 · Scale and resolution: multiscale thinking](#course-algorithms-ch2)

Algorithms
: the FFT and non-uniform FFT; fast convolution; wavelet transforms and multiresolution analysis; multigrid V- and W-cycles; Barnes–Hut and the fast multipole method; hierarchical (H-) matrices; image pyramids and overviews; recursive bisection; multiscale networks (U-Nets, multiresolution neural operators); learned downscaling and super-resolution.

Data structures
: butterflies over arrays, quadtrees and octrees, level hierarchies of grids, cloud-optimised overviews.

Geoscience
: A wavelet pyramid to denoise SST anomalies scale by scale.

ML
: Fourier neural operators are FFTs with learned weights; U-Nets are multigrid with learned smoothers; learned downscaling, from 0.1° fluxes towards facility scale, is only trustworthy once chapter 2's aliasing and representativeness are understood.

Cost
: $\mathcal{O}(n \log n)$ or $\mathcal{O}(n)$ in place of $\mathcal{O}(n^2)$. The FFT is native on accelerators; multigrid on structured grids jits well; tree codes need a fixed-depth rewrite.

:::{dropdown} Transitions and scales
Transitions
: grid, map

Across scales
: The second half of the theme: algorithms built on the hierarchy itself.
:::

:::{caution} Pitfall
FFT convolution is circular: without padding, the far edge of the image bleeds into the near one.
:::

::::{exercise} Build
:label: course-algorithms-build-18
:nonumber:
Denoise an SST anomaly with a wavelet pyramid.
::::

::::{solution} course-algorithms-build-18
:class: dropdown
A wavelet pyramid for multiscale denoising.

```python
# Shapes: N_lat × N_lon anomaly; L levels

# a wavelet pyramid: keep coarse structure, denoise fine scales   [°C]
coeffs = pywt.wavedec2(np.nan_to_num(anomaly), "db2", level=4)
thresh = [coeffs[0]] + [
    tuple(pywt.threshold(c, 0.1, "soft") for c in lvl) for lvl in coeffs[1:]
]
denoised = pywt.waverec2(thresh, "db2")
```
::::

(course-algorithms-ch19)=
### 19 · Iterative solvers

**Core** · fixed points, Krylov, preconditioning, Newton · stages 2 · Gaps · iter · accelerator: **jit**

Heat spreading through a plate settles towards equilibrium; an iterative solver lets an approximate answer relax the same way, and a preconditioner is a better first guess at how the heat will spread.

Builds on
: [0 · Cost models and paradigms](#course-algorithms-ch0)

Algorithms
: dense factorisations (LU, QR, Cholesky) and blocked matrix multiplication; fixed-point iteration and Banach's theorem; Jacobi, Gauss–Seidel and SOR; conjugate gradients, MINRES and GMRES; preconditioners (diagonal, incomplete Cholesky, multigrid); Newton and Newton–Krylov; Anderson acceleration; stopping criteria.

Data structures
: sparse matrices (CSR, stencils), matrix-free operators, Krylov bases.

Geoscience
: Gap filling by optimal interpolation as a conjugate-gradient solve.

ML
: Deep equilibrium models and implicit layers are fixed points; Hessian-free optimisation runs CG inside each step.

Cost
: CG: $\mathcal{O}(\sqrt{\kappa})$ iterations of one operator application each. Matrix-free solvers in a `while_loop` jit well; implicit differentiation avoids storing iterates.

:::{dropdown} Transitions and scales
Transitions
: retrieve, forecast

Across scales
: Multigrid preconditioners solve each scale on the grid that resolves it.
:::

:::{caution} Pitfall
Newton diverges far from the root without damping; a fixed step count under jit hides non-convergence, so return the final residual too.
:::

::::{exercise} Build
:label: course-algorithms-build-19
:nonumber:
Fill a cloudy day by OI as a CG solve.
::::

::::{solution} course-algorithms-build-19
:class: dropdown
Optimal interpolation as a CG solve. $B$ is the background covariance, $H$ the observation operator, $R = 0.3^2 I$.

```python
# Shapes: N_o observed cells; N grid cells

# OI as a solve: x̂ = B Hᵀ (H B Hᵀ + R)⁻¹ y, by CG on the innovation system   [°C]
innov_op = lx.FunctionLinearOperator(
    lambda w: observe(apply_b(observe_t(w))) + 0.3**2 * w,
    y_obs,
    lx.positive_semidefinite_tag,
)
weights = lx.linear_solve(innov_op, y_obs, solver=lx.CG(rtol=1e-6, atol=1e-6)).value
analysis = apply_b(observe_t(weights))
```
::::

(course-algorithms-ch20)=
### 20 · Optimisation algorithms

*Elective* · gradient, quasi-Newton, Gauss–Newton, proximal · stages 3 · Climatology, 6 · Statistics · iter, rand, greedy · accelerator: **jit**

Walking down a foggy valley: follow the slope (gradient descent), remember how the slope has been bending (quasi-Newton), or, when the valley is the misfit of a model, use the model's own shape to jump almost to the bottom (Gauss–Newton).

Builds on
: [19 · Iterative solvers](#course-algorithms-ch19)

Algorithms
: gradient descent, momentum and Adam; line search and trust regions; BFGS and L-BFGS; Gauss–Newton and Levenberg–Marquardt; proximal gradient (ISTA, FISTA) and ADMM; projected gradient for constraints; stochastic gradients; derivative-free methods (Nelder–Mead, CMA-ES).

Data structures
: parameter vectors and pytrees, low-rank Hessian approximations, optimiser state.

Geoscience
: A trend plus harmonics fitted by L-BFGS: degrees per decade at each cell.

ML
: All of training; Adam is a diagonal preconditioner learned on the fly.

Cost
: Each step is one or two forward and adjoint evaluations; the step count depends on conditioning, as in chapter 19.

:::{dropdown} Transitions and scales
Transitions
: retrieve

Across scales
: Fit a coarse model first and start the fine one from it, which avoids many local minima.
:::

:::{caution} Pitfall
Parameters in different units ($Q$ in $\text{kg s}^{-1}$, $\sigma_y$ in m) wreck conditioning: rescale them to order one before optimising.
:::

::::{exercise} Build
:label: course-algorithms-build-20
:nonumber:
Fit trend and harmonics by L-BFGS at every cell.
::::

::::{solution} course-algorithms-build-20
:class: dropdown
A trend plus harmonics fitted by L-BFGS with a small ridge $\lambda$.

```python
# Shapes: T days at one cell; trend + 2 harmonics

# minimise ½‖y − f(θ)‖² + ½λ‖θ‖² by L-BFGS   [–]
def loss(theta):
    pred = theta[0] + theta[1] * years + harmonics(theta[2:], phase)
    return 0.5 * jnp.sum((sst - pred) ** 2) + 0.5 * 1e-3 * jnp.sum(theta**2)


theta = optax_lbfgs(loss, jnp.zeros(6), steps=200)
trend_per_decade = 10 * theta[1]
```
::::

(course-algorithms-ch21)=
### 21 · Interpolation and approximation

*Elective* · polynomials, splines, scattered data, least squares · stages 2 · Gaps · D&C, iter · accelerator: **jit**

Weather stations are scattered; the wind at the plume is wherever there is no station. Interpolation is a principled guess from the neighbours, and the principle you choose (closest, smoothest, most probable) decides the answer.

Builds on
: [2 · Scale and resolution: multiscale thinking](#course-algorithms-ch2); [5 · Spatial search](#course-algorithms-ch5); [19 · Iterative solvers](#course-algorithms-ch19)

Algorithms
: Lagrange and Chebyshev interpolation, the Runge phenomenon; cubic and B-splines; nearest, bilinear and bicubic interpolation on grids; inverse-distance weighting, natural neighbour, radial basis functions, kriging; least squares by QR, weighted and robust (Huber, RANSAC).

Data structures
: coefficient arrays, Vandermonde and kernel matrices, neighbour lists from chapter 5.

Geoscience
: Cloudy days filled by DINEOF-style iterated truncated SVD.

ML
: Neural fields and implicit representations are learned interpolants; kriging is the Gaussian-process posterior mean.

Cost
: Dense RBF or kriging $\mathcal{O}(N_s^3)$; local versions over $k$ neighbours $\mathcal{O}(N_d k^3)$. The solves jit well; the neighbour lookup is chapter 5's problem.

:::{dropdown} Transitions and scales
Transitions
: grid, map

Across scales
: A kernel length scale is a choice of scale; nested variograms and multiscale bases combine several.
:::

:::{caution} Pitfall
Interpolants extrapolate silently outside the convex hull of the nodes; duplicate nodes make kriging and RBF systems singular.
:::

::::{exercise} Build
:label: course-algorithms-build-21
:nonumber:
Fill clouds by iterated truncated SVD and score on withheld clear pixels.
::::

::::{solution} course-algorithms-build-21
:class: dropdown
Gap filling by iterated truncated SVD (DINEOF-style).

```python
# Shapes: N lat × lon cells; one cloudy day

# DINEOF-style gap filling: iterate SVD reconstruction on the gaps   [°C]
filled = np.where(cloud, 0.0, anomaly_stack)
for _ in range(50):
    u, s, vt = randomized_svd(filled.reshape(n_days, -1), n_components=12)
    recon = (u * s) @ vt
    filled = np.where(cloud, recon.reshape(filled.shape), anomaly_stack)
```
::::

(course-algorithms-ch22)=
### 22 · Monte Carlo and Markov chain Monte Carlo

**Core** · sampling, importance, quasi-random, HMC, SMC · stages 6 · Statistics · rand, iter · accelerator: **jit**

To find the chance that a plume is detected, release many synthetic plumes into real scenes and count how many the pipeline finds. Every integral over uncertainty can be estimated by throwing darts and counting.

Builds on
: [0 · Cost models and paradigms](#course-algorithms-ch0)

Algorithms
: inverse-transform and rejection sampling; importance sampling and effective sample size; quasi-Monte Carlo (Sobol, Halton); control variates and antithetics; Metropolis–Hastings and Gibbs; Hamiltonian Monte Carlo and NUTS; sequential Monte Carlo and particle filters; diagnostics (R-hat, effective sample size).

Data structures
: chains of samples, particle arrays with weights, PRNG keys.

Geoscience
: Uncertainty of the trend in heatwave days by a block bootstrap.

ML
: Diffusion models sample by a learned Markov chain; dropout and deep ensembles are crude Monte Carlo.

Cost
: $\mathcal{O}(N)$ forward evaluations, embarrassingly parallel across chains and particles; vmap over chains on one device.

:::{dropdown} Transitions and scales
Transitions
: retrieve, derive

Across scales
: Multilevel Monte Carlo spends most samples on cheap coarse models and a few on fine corrections.
:::

:::{caution} Pitfall
Funnel-shaped posteriors cause NUTS divergences: reparameterise; injected plumes on unrealistic backgrounds overstate the detection probability.
:::

::::{exercise} Build
:label: course-algorithms-build-22
:nonumber:
Bootstrap the trend in annual heatwave days with blocks.
::::

::::{solution} course-algorithms-build-22
:class: dropdown
A block bootstrap for the trend in annual heatwave days.

```python
# Shapes: 42 years of annual MHW days; B = 2,000 resamples

# block bootstrap of the trend in annual heatwave days, 3-year blocks
# [days decade⁻¹]
def trend(x):
    return 10 * np.polyfit(np.arange(len(x)), x, 1)[0]


blocks = np.array([mhw_days[i : i + 3] for i in range(0, 42, 3)])
draws = [trend(np.concatenate(rng.choice(blocks, len(blocks)))) for _ in range(2_000)]
interval = np.percentile(draws, [5, 95])
```
::::

(course-algorithms-ch23)=
### 23 · Sketching and randomised structures

*Elective* · randomised SVD, random projections, Bloom filters, reservoirs · stages 3 · Climatology · rand · accelerator: **jit**

You can tell the shape of a mountain range from a few hundred random hikes across it. Sketches keep the shape of huge data in a small random summary, with an error you can state in advance.

Builds on
: [19 · Iterative solvers](#course-algorithms-ch19)

Algorithms
: random projections and the Johnson–Lindenstrauss lemma; randomised SVD and range finders; random Fourier features; Hutchinson and Hutch++ trace estimators; reservoir sampling; Bloom filters, count-min sketches, HyperLogLog; locality-sensitive hashing and MinHash.

Data structures
: random matrices, hash tables, bit arrays, fixed-size reservoirs.

Geoscience
: The 90th percentile over 42 years in one streaming pass with a t-digest; randomised SVD for gap filling.

ML
: Random features approximate kernels; Hutchinson's estimator gives log-determinants for Gaussian-process training; LSH speeds attention.

Cost
: Randomised SVD $\mathcal{O}(N_p N_b r)$ in place of $\mathcal{O}(N_p N_b^2)$. Matrix sketches jit well; hash-based structures stay on the host.

:::{dropdown} Transitions and scales
Transitions
: retrieve

Across scales
: A sketch is a coarse summary with a stated error, the randomised cousin of a pyramid level.
:::

:::{caution} Pitfall
A randomised SVD of a matrix whose singular values decay slowly needs power iterations, or the top modes are wrong.
:::

::::{exercise} Build
:label: course-algorithms-build-23
:nonumber:
Compute $p_{90}$ in one streaming pass and compare with the exact quantile.
::::

::::{solution} course-algorithms-build-23
:class: dropdown
Streaming quantiles with a t-digest.

```python
# Shapes: a stream of T · N values; one sketch per cell

# t-digest per cell: p₉₀ in one pass with bounded memory   [°C]
digests = [TDigest() for _ in range(n_cells)]
for day in stream_daily_maps():
    for cell, value in enumerate(day):
        digests[cell].update(value)
p90_stream = np.array([d.percentile(90) for d in digests])

# against the exact quantile on a sample of cells   [°C]
error = np.abs(p90_stream[sample] - p90_exact[sample]).max()
```
::::

(course-algorithms-part-7)=
## Part VII · Parallel and streaming

What makes the other twenty-four chapters run on an archive instead of a scene. Called volume rather than scale, because scale here means resolution.

(course-algorithms-ch24)=
### 24 · Parallel and streaming algorithms

**Core** · reductions, scans, mergeable summaries, one-pass algorithms · stages 3 · Climatology, 4 · Events · D&C, iter · accelerator: **jit**

A census is not counted by one person: each district counts its own, and the totals are added up the chain. Any statistic that can be merged this way runs on a whole archive one chunk at a time.

Builds on
: [0 · Cost models and paradigms](#course-algorithms-ch0); [1 · Quantities: numbers, precision, units and conservation](#course-algorithms-ch1); [2 · Scale and resolution: multiscale thinking](#course-algorithms-ch2); [4 · Ordering and selection](#course-algorithms-ch4); [12 · Recursions over time](#course-algorithms-ch12); [18 · Multiscale II: hierarchical, fast and learned methods](#course-algorithms-ch18)

Algorithms
: map and reduce; tree reductions and segment reductions; prefix sums and associative scans; mergeable summaries (Welford, Chan, t-digest); one-pass streaming and out-of-core algorithms; halo exchange as an algorithm on stencils. Chunking, scheduling, caches, critical paths and asynchronous I/O are taught as runtime in the orchestration course (chapters 1, 3 to 6 and 13).

Data structures
: chunked arrays (Zarr), tiles with halos, summary pytrees, sharded arrays.

Geoscience
: Climatology by map-reduce over chunks; heatwave detection streamed day by day as new maps arrive.

ML
: Data-parallel training is a tree reduction of gradients; state-space models train with associative scans.

Cost
: Span $\mathcal{O}(\log n)$ for reductions and scans; memory set by the chunk, not the archive. Scans are native in JAX; where and how the chunks run is orchestration.

:::{dropdown} Transitions and scales
Transitions
: all five

Across scales
: Chunk sizes and pyramid levels in the store decide which scales are cheap to read.
:::

:::{caution} Pitfall
A halo narrower than the widest stencil leaves seams at tile edges; a one-pass sum-of-squares variance loses precision on large counts.
:::

::::{exercise} Build
:label: course-algorithms-build-24
:nonumber:
Compute the climatology by map-reduce and stream detection over new days.
::::

::::{solution} course-algorithms-build-24
:class: dropdown
Map-reduce climatology and streaming detection over chunked data.

```python
# Shapes: T × N_lat × N_lon chunked as (365, 170, 430)

# map-reduce climatology: per-chunk sums, then combine   [°C]
sst = xr.open_zarr("sst_l4.zarr", chunks={"time": 365, "lat": 170, "lon": 430}).sst
clim = sst.groupby("time.dayofyear").mean().compute()


# streaming detection: each new day compared with p₉₀, state carried forward
def on_new_day(day_map, state):
    hot = day_map > p90[day_map.time.dt.dayofyear]
    state.run_length = np.where(hot, state.run_length + 1, 0)
    return state.run_length >= 5
```
::::

(course-algorithms-paths)=
## Connections and paths

The table lists what each chapter builds on; nothing depends on a later chapter, so reading in order always works. The first route is the core course; the other five serve particular readers, and most end at chapter 24 because work ends at an archive; where a route skips a chapter it builds on, read that chapter's ELI5 and pitfalls first.

Standard algorithms, geoscience tinge
: The core chapters in order: every topic of a usual algorithms course. [0](#course-algorithms-ch0) → [1](#course-algorithms-ch1) → [2](#course-algorithms-ch2) → [3](#course-algorithms-ch3) → [4](#course-algorithms-ch4) → [5](#course-algorithms-ch5) → [7](#course-algorithms-ch7) → [8](#course-algorithms-ch8) → [9](#course-algorithms-ch9) → [11](#course-algorithms-ch11) → [12](#course-algorithms-ch12) → [16](#course-algorithms-ch16) → [17](#course-algorithms-ch17) → [18](#course-algorithms-ch18) → [19](#course-algorithms-ch19) → [22](#course-algorithms-ch22) → [24](#course-algorithms-ch24)

Event-detection engineer
: From an archive of daily maps to clustered, tracked events at archive volume. [0](#course-algorithms-ch0) → [3](#course-algorithms-ch3) → [2](#course-algorithms-ch2) → [4](#course-algorithms-ch4) → [6](#course-algorithms-ch6) → [7](#course-algorithms-ch7) → [8](#course-algorithms-ch8) → [9](#course-algorithms-ch9) → [15](#course-algorithms-ch15) → [24](#course-algorithms-ch24)

Satellite data engineer
: Totals that add up, names that parse, joins that line up, grids that conserve. [0](#course-algorithms-ch0) → [1](#course-algorithms-ch1) → [2](#course-algorithms-ch2) → [3](#course-algorithms-ch3) → [5](#course-algorithms-ch5) → [10](#course-algorithms-ch10) → [14](#course-algorithms-ch14) → [24](#course-algorithms-ch24)

Inversion and assimilation
: From a forward model to rates, their uncertainty and their history. [0](#course-algorithms-ch0) → [2](#course-algorithms-ch2) → [19](#course-algorithms-ch19) → [20](#course-algorithms-ch20) → [10](#course-algorithms-ch10) → [11](#course-algorithms-ch11) → [12](#course-algorithms-ch12) → [22](#course-algorithms-ch22) → [24](#course-algorithms-ch24)

Scientific ML
: Scale first, then fast transforms, matchups, emulators, sketches and sampling. [0](#course-algorithms-ch0) → [2](#course-algorithms-ch2) → [18](#course-algorithms-ch18) → [19](#course-algorithms-ch19) → [14](#course-algorithms-ch14) → [21](#course-algorithms-ch21) → [23](#course-algorithms-ch23) → [22](#course-algorithms-ch22) → [24](#course-algorithms-ch24)

Multiscale
: The theme on its own: resolution first, hierarchy and learning last. [0](#course-algorithms-ch0) → [1](#course-algorithms-ch1) → [2](#course-algorithms-ch2) → [6](#course-algorithms-ch6) → [9](#course-algorithms-ch9) → [10](#course-algorithms-ch10) → [18](#course-algorithms-ch18) → [19](#course-algorithms-ch19) → [22](#course-algorithms-ch22)

:::{table} What each chapter builds on and what builds on it.
:label: tbl-course-algorithms-dependencies
| Chapter | Builds on | Feeds |
| --- | --- | --- |
| [0 · Cost models and paradigms](#course-algorithms-ch0) | — | 1, 2, 3, 4, 19, 22, 24 |
| [1 · Quantities: numbers, precision, units and conservation](#course-algorithms-ch1) | 0 | 2, 13, 24 |
| [2 · Scale and resolution: multiscale thinking](#course-algorithms-ch2) | 0, 1 | 6, 10, 13, 14, 18, 21, 24 |
| [3 · Strings, hashing and identifiers](#course-algorithms-ch3) | 0 | 11 |
| [4 · Ordering and selection](#course-algorithms-ch4) | 0 | 5, 10, 24 |
| [5 · Spatial search](#course-algorithms-ch5) | 4 | 8, 9, 14, 16, 21 |
| [6 · Rasters: morphology, distance transforms and filters](#course-algorithms-ch6) | 2 | 7 |
| [7 · Graphs and networks](#course-algorithms-ch7) | 6 | 9, 15 |
| [8 · Computational geometry](#course-algorithms-ch8) | 5 | 13 |
| [9 · Clustering](#course-algorithms-ch9) | 5, 7 | — |
| [10 · Irregular time: sampling, windows, joins and calendars](#course-algorithms-ch10) | 2, 4 | 11, 14 |
| [11 · Sequences: alignment, change points and compression](#course-algorithms-ch11) | 3, 10 | 12 |
| [12 · Recursions over time](#course-algorithms-ch12) | 11 | 15, 24 |
| [13 · Spectral algorithms: matching, unmixing and continuum removal](#course-algorithms-ch13) | 1, 2, 8 | — |
| [14 · Collocation and resampling across geometries](#course-algorithms-ch14) | 2, 5, 10 | — |
| [15 · Tracking features through space and time](#course-algorithms-ch15) | 7, 12 | 16 |
| [16 · Choosing what to observe: scheduling and placement](#course-algorithms-ch16) | 5, 15 | 17 |
| [17 · Hard problems: linear and integer programs, search and intractability](#course-algorithms-ch17) | 16 | — |
| [18 · Multiscale II: hierarchical, fast and learned methods](#course-algorithms-ch18) | 2 | 24 |
| [19 · Iterative solvers](#course-algorithms-ch19) | 0 | 20, 21, 23 |
| [20 · Optimisation algorithms](#course-algorithms-ch20) | 19 | — |
| [21 · Interpolation and approximation](#course-algorithms-ch21) | 2, 5, 19 | — |
| [22 · Monte Carlo and Markov chain Monte Carlo](#course-algorithms-ch22) | 0 | — |
| [23 · Sketching and randomised structures](#course-algorithms-ch23) | 19 | — |
| [24 · Parallel and streaming algorithms](#course-algorithms-ch24) | 0, 1, 2, 4, 12, 18 | — |
:::

(course-algorithms-theme)=
## The multiscale theme, chapter by chapter

Scale is not an axis of its own: it is a property of every axis. Chapter 2 gives the vocabulary (resolution, aliasing, aggregation, representativeness) before any axis is taught; every chapter then meets scale in its own form; chapter 18 turns the hierarchy itself into the algorithm, and only there does multiscale learning (U-Nets, multiresolution operators, learned downscaling) appear, once the first half is understood.

:::{table} The multiscale theme, chapter by chapter.
:label: tbl-course-algorithms-theme
| Chapter | How scale shows up |
| --- | --- |
| [0 · Cost models and paradigms](#course-algorithms-ch0) | Cost changes regime with size: a scene fits in GPU memory, an archive does not, and the winning algorithm changes with it. |
| [1 · Quantities: numbers, precision, units and conservation](#course-algorithms-ch1) | Totals must agree across resolutions: a conservative remap guarantees it, an interpolation does not. |
| [2 · Scale and resolution: multiscale thinking](#course-algorithms-ch2) | The theme starts here; every later card carries this line. |
| [3 · Strings, hashing and identifiers](#course-algorithms-ch3) | Geohash and H3 identifiers are multiscale: drop a character or a level and you have the parent cell. |
| [4 · Ordering and selection](#course-algorithms-ch4) | Morton and Hilbert keys are hierarchical: a key prefix is a coarser cell, so one sort serves every resolution. |
| [5 · Spatial search](#course-algorithms-ch5) | Trees and global grids are hierarchies of cells; a query descends from coarse to fine. |
| [6 · Rasters: morphology, distance transforms and filters](#course-algorithms-ch6) | The structuring element sets the scale of what an opening removes; openings of growing size give a granulometry, the size distribution of shapes. |
| [7 · Graphs and networks](#course-algorithms-ch7) | Multilevel partitioning coarsens, partitions, then refines; labelling at two thresholds gives a plume's core and its tail. |
| [8 · Computational geometry](#course-algorithms-ch8) | Douglas–Peucker at growing tolerances gives one outline per zoom level. |
| [9 · Clustering](#course-algorithms-ch9) | A hierarchical clustering is every clustering at once, one per height; HDBSCAN keeps the clusters that are stable across scales. |
| [10 · Irregular time: sampling, windows, joins and calendars](#course-algorithms-ch10) | Resampling hour to day to week is temporal coarsening, and the count behind each bin changes with it. |
| [11 · Sequences: alignment, change points and compression](#course-algorithms-ch11) | Multiscale DTW aligns coarse versions first, then refines; a change point found at weekly resolution may be noise at daily. |
| [12 · Recursions over time](#course-algorithms-ch12) | The process variance per unit time is the scale knob: it decides whether the smoother follows daily swings or a seasonal level. |
| [13 · Spectral algorithms: matching, unmixing and continuum removal](#course-algorithms-ch13) | Spectral resolution is a scale: a 10 nm and a 200 nm instrument see the same absorption as a resolved band or as a dip in one channel. |
| [14 · Collocation and resampling across geometries](#course-algorithms-ch14) | The matchup window and the radius of influence are scales; a mismatch between them is representativeness error. |
| [15 · Tracking features through space and time](#course-algorithms-ch15) | Coarse time steps need wider gates; fine ones split and merge more tracks. |
| [16 · Choosing what to observe: scheduling and placement](#course-algorithms-ch16) | Plan coarse, which basins this month, then fine, which sites this week. |
| [17 · Hard problems: linear and integer programs, search and intractability](#course-algorithms-ch17) | Coarse-to-fine decomposition turns one intractable plan into many small tractable ones. |
| [18 · Multiscale II: hierarchical, fast and learned methods](#course-algorithms-ch18) | The second half of the theme: algorithms built on the hierarchy itself. |
| [19 · Iterative solvers](#course-algorithms-ch19) | Multigrid preconditioners solve each scale on the grid that resolves it. |
| [20 · Optimisation algorithms](#course-algorithms-ch20) | Fit a coarse model first and start the fine one from it, which avoids many local minima. |
| [21 · Interpolation and approximation](#course-algorithms-ch21) | A kernel length scale is a choice of scale; nested variograms and multiscale bases combine several. |
| [22 · Monte Carlo and Markov chain Monte Carlo](#course-algorithms-ch22) | Multilevel Monte Carlo spends most samples on cheap coarse models and a few on fine corrections. |
| [23 · Sketching and randomised structures](#course-algorithms-ch23) | A sketch is a coarse summary with a stated error, the randomised cousin of a pyramid level. |
| [24 · Parallel and streaming algorithms](#course-algorithms-ch24) | Chunk sizes and pyramid levels in the store decide which scales are cheap to read. |
:::

(course-algorithms-map)=
## Data structures, and which algorithms survive the accelerator

The stack's rule is that JAX is the compiled step and pre- and post-processing stay NumPy. An algorithm's data structure mostly decides which side it lands on: fixed-shape arrays vectorise, pointer-chasing trees and queues with data-dependent lengths do not. jit compiles as is, rewrite needs a fixed-shape version (brute force, sorting, scans or fixed-point propagation in place of trees and queues), host stays on the CPU in NumPy, SciPy or GEOS. These are general judgements; which GeoStack library holds each algorithm has not been checked yet.

:::{table} Data structures, and which algorithms survive the accelerator.
:label: tbl-course-algorithms-map
| Chapter | Data structures | Accelerator | Why |
| --- | --- | --- | --- |
| [0 · Cost models and paradigms](#course-algorithms-ch0) | none of its own: this chapter teaches how each later data structure is costed. | jit | Costing rules, not an algorithm. |
| [1 · Quantities: numbers, precision, units and conservation](#course-algorithms-ch1) | quantities with units, masks, packed integer arrays with scale and offset, sparse overlap matrices. | jit | Compensated sums and sparse remap matrices jit; unit checks are static, outside jit. |
| [2 · Scale and resolution: multiscale thinking](#course-algorithms-ch2) | pyramids of arrays at factor-of-two resolutions, aggregation keys, scale-indexed stacks. | jit | Filters and block means are fixed stencils. |
| [3 · Strings, hashing and identifiers](#course-algorithms-ch3) | strings, automaton tables, tries, suffix arrays, hash digests. | host | Text parsing and hashing are host work. |
| [4 · Ordering and selection](#course-algorithms-ch4) | arrays, permutations, sort keys, segment ids. | jit | sort, argsort, `top_k`, quantile and searchsorted take fixed shapes. |
| [5 · Spatial search](#course-algorithms-ch5) | trees of bounding boxes, hash maps from cell to points, sorted cell keys. | rewrite | Trees chase pointers; use brute force or sorted cell lists on device. |
| [6 · Rasters: morphology, distance transforms and filters](#course-algorithms-ch6) | rasters, structuring elements, summed-area tables. | jit | Fixed stencils and cumulative sums jit; large median windows stay on the host. |
| [7 · Graphs and networks](#course-algorithms-ch7) | adjacency lists and CSR matrices, union-find with path compression, queues, binary heaps. | rewrite | Queues vary in length; label by iterated min-propagation instead. |
| [8 · Computational geometry](#course-algorithms-ch8) | polygons as vertex rings, triangle lists, half-edge meshes, bounding-box trees. | host | Robust predicates and ragged outputs; Qhull and GEOS on the host. |
| [9 · Clustering](#course-algorithms-ch9) | neighbour graphs from chapter 5, dendrograms, assignment arrays. | rewrite | Lloyd iterations vmap; DBSCAN needs a spatial index on the host. |
| [10 · Irregular time: sampling, windows, joins and calendars](#course-algorithms-ch10) | sorted timestamp arrays, interval trees, deques, calendar keys. | rewrite | Cumulative sums and searchsorted jit; ragged joins stay in pandas or xarray. |
| [11 · Sequences: alignment, change points and compression](#course-algorithms-ch11) | 1-D arrays, DP tables, ring buffers, compressed chunks. | rewrite | DTW as a scan over anti-diagonals; codecs live in the Zarr store. |
| [12 · Recursions over time](#course-algorithms-ch12) | DP tables (2-D arrays), chains and trees, lookup tables. | jit | A recursion is `lax.scan`; linear-Gaussian ones parallelise as associative scans. |
| [13 · Spectral algorithms: matching, unmixing and continuum removal](#course-algorithms-ch13) | spectra as pixel-by-band matrices, endmember libraries, spectral-response matrices. | rewrite | Spectral angles and fixed-step projected gradient vmap; active-set NNLS stays on the host. |
| [14 · Collocation and resampling across geometries](#course-algorithms-ch14) | k-d trees over swath pixels, sparse resampling-weight matrices built once and reused, curvilinear coordinate arrays. | rewrite | Weights built once on the host, applied as a sparse product that jits. |
| [15 · Tracking features through space and time](#course-algorithms-ch15) | track tables (id, time, state), cost matrices, label volumes. | host | Track bookkeeping is ragged; the host keeps it. |
| [16 · Choosing what to observe: scheduling and placement](#course-algorithms-ch16) | priority queues, sets, sorted intervals. | host | Heaps and data-dependent loops. |
| [17 · Hard problems: linear and integer programs, search and intractability](#course-algorithms-ch17) | constraint matrices, search trees, incumbent solutions and bounds. | host | Branch and bound and simplex are host solvers. |
| [18 · Multiscale II: hierarchical, fast and learned methods](#course-algorithms-ch18) | butterflies over arrays, quadtrees and octrees, level hierarchies of grids, cloud-optimised overviews. | jit | FFT is native; structured multigrid and U-Nets jit; tree codes need fixed depth. |
| [19 · Iterative solvers](#course-algorithms-ch19) | sparse matrices (CSR, stencils), matrix-free operators, Krylov bases. | jit | Matrix-free solves in `while_loop`, with implicit gradients. |
| [20 · Optimisation algorithms](#course-algorithms-ch20) | parameter vectors and pytrees, low-rank Hessian approximations, optimiser state. | jit | Optimiser state is a pytree; inherited libraries already jit. |
| [21 · Interpolation and approximation](#course-algorithms-ch21) | coefficient arrays, Vandermonde and kernel matrices, neighbour lists from chapter 5. | jit | Dense and local solves jit; the neighbour lookup is chapter 5. |
| [22 · Monte Carlo and Markov chain Monte Carlo](#course-algorithms-ch22) | chains of samples, particle arrays with weights, PRNG keys. | jit | vmap over chains and particles. |
| [23 · Sketching and randomised structures](#course-algorithms-ch23) | random matrices, hash tables, bit arrays, fixed-size reservoirs. | jit | Matrix sketches jit; hash structures stay on the host. |
| [24 · Parallel and streaming algorithms](#course-algorithms-ch24) | chunked arrays (Zarr), tiles with halos, summary pytrees, sharded arrays. | jit | Scans and reductions are native; running them on many machines is orchestration. |
:::

(course-algorithms-capstone)=
## Capstone: Mediterranean marine heatwaves, found and followed

Your {term}`capstone` is this course's row in the [ocean-surface campaign](#campaign-ocean-surface): six pieces, one per phase, from what each sensor sees to a reanalysis, region by region, each built on the phase before. The project below is where the row ends up. The course also has a row in the methane {term}`campaign`(#campaign-methane) and the [land-extremes campaign](#campaign-land-extremes).

::::{exercise} Mediterranean marine heatwaves, found and followed
:label: course-algorithms-capstone-project
:nonumber:
Build the algorithms that turn forty-two years of cloudy satellite SST into a catalogue of marine heatwaves with their tracks, eddies and trends, each step costed and each answer with an error bar. It is this course's cell in the [capstone bank](#course-capstone-bank) (card ocn.sst.derive).

- **Archive.** Files parsed and deduplicated (3), the cost of a pass counted (0, 1).
- **Daily maps.** Swaths binned (14), clouds filled by OI and SVD (19, 21), scored on withheld pixels.
- **Climatology.** Harmonics, $p_{90}$ by selection and by streaming sketch (4, 12, 13, 23).
- **Events.** Runs per cell (11), patches and events by labelling and graphs (6, 7), tracked and matched (15, 17), clustered (9).
- **Trends.** Fitted (20) and bootstrapped (22), computed by map-reduce and streamed (24).

Deliverable: an event catalogue with tracks and eddies, trends with intervals, and the time and memory of each step. Data: CMEMS L3 and L4 SST, Argo, drifters, CMEMS SSH.
::::

(course-algorithms-further-reading)=
## Out of scope here

Covered in the companion lenses instead:

- **The operators themselves** (adjoints, Green's operators, covariance operators, the argmin map): the [operator curriculum](#course-operators). Chapters 19 to 22 here are the algorithms that apply or invert them.
- **Running algorithms many times** (the machine, runtimes, pipelines, caching, reliability, serving): the companion [orchestration curriculum](#course-orchestration), which took over the runtime half of chapters 0 and 24.
- **Keeping and finding data**: the companion [databases curriculum](#course-databases). All five courses together: the [course overview](#course-hub).
- **Testing, packaging and shipping the code** (numerical and stochastic tests, environments, CI, releases, images): the companion [engineering curriculum](#course-engineering). Its chapter 5 turns this course's floating-point pitfalls into tests.
- **Discretisation and time stepping** (finite volumes, IMEX, symplectic schemes, adaptive refinement): the [numerical-methods lens](#course-numerical-methods).
- **The maths prerequisites** (linear algebra, calculus, probability): [Maths for Earth Scientists](#course-maths).
- **Data structures** (arrays and amortised growth, stacks and queues, hash tables, balanced trees, B-trees, heaps, tries, union-find, interval and Fenwick trees): the companion [data-structures curriculum](#course-data-structures). Each card here names the structures it needs, as a link to that course.
- **Automatic differentiation**: an algorithm, but the operator lens owns it as Jacobian–vector and vector–Jacobian products (its chapter 6).
- **The whole set:** [Maths for Earth Scientists](#course-maths), [geospatial foundations](#course-geospatial), [operators](#course-operators), [numerical methods](#course-numerical-methods), [mathematical modelling](#course-modelling), [scientific ML](#course-scientific-ml), [data structures](#course-data-structures), **algorithms**, [databases](#course-databases), [orchestration](#course-orchestration), [engineering](#course-engineering), [visualisation & communication](#course-visualisation) and [geo-apps & serving](#course-geo-apps); all of them on the [course overview](#course-hub).

:::{admonition} Sources and status
:class: dropdown
From the artifact "Algorithms for scientific computing: what a geophysical pipeline actually does between reading the data and writing the answer", draft of 5 December 2026, converted on 8 December 2026.
Every section, chapter, table and sketch of the artifact is here, in the artifact's order; the chapter cards' fields keep their wording.
Changed in conversion: the stage track and chapter chips became text and cross-references; the running-example scene became an SVG file with its own light and dark colours, its maths labels set as SVG text; "How to read a chapter card" describes this page's layout; the build steps became exercises and their sketches folded solutions.
Left out: the artifact's notes on how it changed from its draft (its changes section and each chapter's line on the draft), which record its editing, not the course.
Not linked, because their pages are not on this site yet: nothing.
The sketches' library calls are unchecked against any version and nothing in them was run, as the artifact says.
:::
