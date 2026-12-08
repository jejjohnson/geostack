---
title: "Introductory Mathematics for Earth Scientists"
subtitle: "GeoStack · course 1 of 13 · 5 December 2026"
short_title: "1 · Maths"
description: "Each module begins with a real Earth Science challenge, introduces the maths to meet it, solves it by hand and by computer, and then carries the same tools into other corners of the field, from classical geophysics to satellite remote sensing."
label: "course-maths"
date: "2026-12-05"
keywords: ["mathematics", "Earth science", "problem-first", "inverse problems", "methane"]
numbering:
  figure: true
  table: true
  equation: true
---

+++ {"part": "abstract"}

Each module begins with a real Earth Science challenge, introduces the maths to meet it, solves it by hand and by computer, and then carries the same tools into other corners of the field, from classical geophysics to satellite remote sensing.

+++

(course-maths-why)=
## Why problem-first

The aim is to teach essentially all of undergraduate mathematics, and some graduate mathematics, starting from real problems. Maths is usually chunked in a way that is convenient to teach but hard to learn: it opens with abstractions and asks you to trust that a use will appear later. This course turns that around. Every idea arrives because a real Earth problem needs it.

There is one big problem to work towards from the first week to the last: how much methane does the Permian Basin leak in a year, and how sure can we be? Each module chips away at it, so by the end you can solve it yourself, and every skill along the way has a reason to exist. Practice comes from a problem bank in each module, drawn from the same field but deliberately varied (solid Earth, oceans, atmosphere, ice, hazards, remote sensing) to keep it interesting. The full, filterable bank, with a worked demo problem, is in the Problem Bank.

**Where this course leads.** Twelve more courses build on these modules, each with a running example and a capstone of its own; the [capstone bank](#course-capstone-bank) sets every one of them against the Permian methane too: [geospatial foundations](#course-geospatial) (beside this course, building on Module 4); the theory courses, [operators](#course-operators), [numerical methods](#course-numerical-methods) and [scientific ML](#course-scientific-ml) (building on Modules 6–15); the computing courses, [data structures](#course-data-structures), [algorithms](#course-algorithms), [databases](#course-databases), [orchestration](#course-orchestration) and [engineering](#course-engineering); and the delivery courses, [visualisation & communication](#course-visualisation) and [geo-apps & serving](#course-geo-apps). All thirteen are on the [course overview](#course-hub).

The recipe is not specific to geoscience: one real running problem, a classic puzzle per module, a problem bank from the same field, and a map back to the traditional course labels. In principle it works for any field. What it does not replace is a proof-based course: rigour and formal proof are left to the resources linked below.

(course-maths-how)=
## How the course works

Every module has the same shape
: Learning outcomes; two challenges, the running example and one classic, each solved by hand and by computer; a toolkit of two maths items plus one numerical method; a problem bank of four (one worked example, three exercises); an open dataset; an assessment. A module uses only maths from itself and earlier modules.

Computation from day one
: There is no numerical-methods course at the end. Every analytic tool is taught next to its numerical twin, starting with a short computational lab in Module 0.

Strands that run through
: **Inverse problems** ([6](#course-maths-m6), [8](#course-maths-m8), [11](#course-maths-m11), [15](#course-maths-m15), [capstone](#course-maths-capstone)): inferring the hidden Earth from what we measure. **Conservation** ([1](#course-maths-m1), [2](#course-maths-m2), [7](#course-maths-m7), [10](#course-maths-m10), [12](#course-maths-m12), [13](#course-maths-m13), [14](#course-maths-m14)): mass, energy and momentum balances. Iceland returns as a field application in every module, from eruption plumes to the Grindavík dike.

How it is assessed
: Each module ends with one task on real data, solved by hand and in a notebook, and written up as a one-page memo for a non-specialist. The capstone is a full report.

(course-maths-running-example)=
## The running example: follow the methane

Somewhere under West Texas, gas that has sat in rock for millions of years finds a crack, a loose valve, a tank hatch left open. It slips into the wind, invisible. Hundreds of kilometres up, a satellite catches the faint shadow it casts in sunlight. By the end of this course you can turn that shadow into a number: how much the Permian Basin leaks in a year, and how sure we can be.

:::{figure} ../images/course_maths/scene.svg
:label: fig-course-maths-scene
:alt: Cross-section of the running example: reservoir, well, plume, sunlight path, satellite and overpass record
:width: 100%

Cross-section of the running example: reservoir, well, plume, sunlight path, satellite and overpass record.
The numbered markers are the six {term}`stages <stage>` of the running example, listed below.
:::

:::{table} The six stages of the running example, and the modules that serve each.
:label: tbl-course-maths-stages
| Stage | What has to be right | Modules |
| --- | --- | --- |
| 1 · Rock | Gas packed into reservoir pores at hundreds of atmospheres | [2](#course-maths-m2) |
| 2 · Leak | Which facility, how often, and does it flicker on and off? | [3](#course-maths-m3), [12](#course-maths-m12), [13](#course-maths-m13) |
| 3 · Air | The wind stretches the gas into a plume | [10](#course-maths-m10), [14](#course-maths-m14) |
| 4 · Satellite | Sunlight crosses the plume twice; a faint shadow at 2.3 µm | [0](#course-maths-m0), [4](#course-maths-m4), [5](#course-maths-m5), [6](#course-maths-m6), [9](#course-maths-m9), [11](#course-maths-m11) |
| 5 · Rate | Kilograms per hour, with an honest error bar | [1](#course-maths-m1), [7](#course-maths-m7), [8](#course-maths-m8) |
| 6 · Inventory | Seen on some passes, missed on others: the annual total | [15](#course-maths-m15), [capstone](#course-maths-capstone) |
:::

Running-example data: [UNEP Eye on Methane (MARS)](https://methanedata.unep.org) plumes, sources and persistence, free to download as CSV or GeoJSON; the [Carbon Mapper data portal](https://data.carbonmapper.org/) (airborne and satellite plumes), [NASA EMIT](https://earth.jpl.nasa.gov/emit/), and TROPOMI on [Copernicus Sentinel-5P](https://sentinels.copernicus.eu/).

(course-maths-contents)=
## Modules and capstone

Read top to bottom: each module builds on the ones above it. Choose a row to go to its module.

(fig-course-maths-contents)=
::::{div}
:class: gs-figure

<div class="gs-co-strata" aria-label="Modules in order, Module 0 first">
<a class="gs-co-layer gs-co-pro" href="#course-maths-m0"><span class="gs-co-n">0</span><span class="gs-co-lt"><span class="gs-co-lname">Your Computational Lab</span><span class="gs-co-lshort">Scientific Computing · Sets &amp; Boolean Logic</span></span><span class="gs-co-lneeds">builds on nothing (start here)</span></a>
<a class="gs-co-layer gs-co-int" href="#course-maths-m1"><span class="gs-co-n">1</span><span class="gs-co-lt"><span class="gs-co-lname">The Physics of Planetary Conditions</span><span class="gs-co-lshort">Algebra &amp; Polynomials · Functions, Exponentials &amp; Logarithms · Number Systems &amp; Floating Point</span></span><span class="gs-co-lneeds">builds on 0</span></a>
<a class="gs-co-layer gs-co-int" href="#course-maths-m2"><span class="gs-co-n">2</span><span class="gs-co-lt"><span class="gs-co-lname">Fluid Dynamics and Particle Settling</span><span class="gs-co-lshort">Algebra &amp; Polynomials</span></span><span class="gs-co-lneeds">builds on 1</span></a>
<a class="gs-co-layer gs-co-int" href="#course-maths-m3"><span class="gs-co-n">3</span><span class="gs-co-lt"><span class="gs-co-lname">Modeling Earth's Scales</span><span class="gs-co-lshort">Functions, Exponentials &amp; Logarithms · Series &amp; Approximation · Probability · Counting &amp; Combinatorics · Recurrences &amp; Discrete Dynamics</span></span><span class="gs-co-lneeds">builds on 1</span></a>
<a class="gs-co-layer gs-co-inv" href="#course-maths-m4"><span class="gs-co-n">4</span><span class="gs-co-lt"><span class="gs-co-lname">Navigation and Crustal Geometry</span><span class="gs-co-lshort">Trigonometry, Geometry &amp; Map Projections</span></span><span class="gs-co-lneeds">builds on 1</span></a>
<a class="gs-co-layer gs-co-inv" href="#course-maths-m5"><span class="gs-co-n">5</span><span class="gs-co-lt"><span class="gs-co-lname">Waves and Oscillations</span><span class="gs-co-lshort">Complex Numbers · Trigonometry, Geometry &amp; Map Projections · Modular Arithmetic &amp; Periodicity</span></span><span class="gs-co-lneeds">builds on 1, 3, 4</span></a>
<a class="gs-co-layer gs-co-comp" href="#course-maths-m6"><span class="gs-co-n">6</span><span class="gs-co-lt"><span class="gs-co-lname">Rates of Change</span><span class="gs-co-lshort">Derivatives · Series &amp; Approximation · Optimisation &amp; Inverse Problems</span></span><span class="gs-co-lneeds">builds on 1, 3, 4</span></a>
<a class="gs-co-layer gs-co-comp" href="#course-maths-m7"><span class="gs-co-n">7</span><span class="gs-co-lt"><span class="gs-co-lname">Accumulation and Subsurface</span><span class="gs-co-lshort">Integration · Multivariable &amp; Vector Calculus</span></span><span class="gs-co-lneeds">builds on 1, 3, 4, 6</span></a>
<a class="gs-co-layer gs-co-pro" href="#course-maths-m8"><span class="gs-co-n">8</span><span class="gs-co-lt"><span class="gs-co-lname">Measurement and Error</span><span class="gs-co-lshort">Statistics &amp; Data Analysis · Optimisation &amp; Inverse Problems</span></span><span class="gs-co-lneeds">builds on 3, 6, 7</span></a>
<a class="gs-co-layer gs-co-comp" href="#course-maths-m9"><span class="gs-co-n">9</span><span class="gs-co-lt"><span class="gs-co-lname">Cyclicity and Climate</span><span class="gs-co-lshort">Fourier Analysis &amp; Signals · Modular Arithmetic &amp; Periodicity · Algorithms &amp; Complexity</span></span><span class="gs-co-lneeds">builds on 4, 5, 7</span></a>
<a class="gs-co-layer gs-co-non" href="#course-maths-m10"><span class="gs-co-n">10</span><span class="gs-co-lt"><span class="gs-co-lname">Forces and Fields</span><span class="gs-co-lshort">Multivariable &amp; Vector Calculus</span></span><span class="gs-co-lneeds">builds on 4, 6, 7</span></a>
<a class="gs-co-layer gs-co-non" href="#course-maths-m11"><span class="gs-co-n">11</span><span class="gs-co-lt"><span class="gs-co-lname">Systems and Vibrations</span><span class="gs-co-lshort">Matrices &amp; Linear Algebra · Optimisation &amp; Inverse Problems</span></span><span class="gs-co-lneeds">builds on 2, 3, 4, 5, 6, 8, 10</span></a>
<a class="gs-co-layer gs-co-non" href="#course-maths-m12"><span class="gs-co-n">12</span><span class="gs-co-lt"><span class="gs-co-lname">Networks, Grids and Meshes</span><span class="gs-co-lshort">Networks &amp; Graphs · Matrices &amp; Linear Algebra · Sets &amp; Boolean Logic · Algorithms &amp; Complexity</span></span><span class="gs-co-lneeds">builds on 3, 10, 11</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-maths-m13"><span class="gs-co-n">13</span><span class="gs-co-lt"><span class="gs-co-lname">Dynamic Processes</span><span class="gs-co-lshort">Ordinary Differential Equations · Recurrences &amp; Discrete Dynamics</span></span><span class="gs-co-lneeds">builds on 3, 5, 6, 7, 11</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-maths-m14"><span class="gs-co-n">14</span><span class="gs-co-lt"><span class="gs-co-lname">Heat and Diffusion</span><span class="gs-co-lshort">Partial Differential Equations</span></span><span class="gs-co-lneeds">builds on 5, 6, 7, 10, 12, 13</span></a>
<a class="gs-co-layer gs-co-pro" href="#course-maths-m15"><span class="gs-co-n">15</span><span class="gs-co-lt"><span class="gs-co-lname">Randomness, Hazard and Space</span><span class="gs-co-lshort">Probability · Statistics &amp; Data Analysis · Recurrences &amp; Discrete Dynamics</span></span><span class="gs-co-lneeds">builds on 3, 7, 8, 11, 12, 14</span></a>
<a class="gs-co-layer gs-co-cap" href="#course-maths-capstone"><span class="gs-co-n">C</span><span class="gs-co-lt"><span class="gs-co-lname">Capstone: The Permian Methane Budget</span><span class="gs-co-lshort">Everything, applied to one basin</span></span><span class="gs-co-lneeds">builds on all modules</span></a>
</div>

<div class="gs-legend" aria-label="Subjects">
<div><span class="gs-chip gs-co-int"></span><span class="gs-who">Algebra and functions</span></div>
<div><span class="gs-chip gs-co-inv"></span><span class="gs-who">Geometry and waves</span></div>
<div><span class="gs-chip gs-co-comp"></span><span class="gs-who">Calculus</span></div>
<div><span class="gs-chip gs-co-non"></span><span class="gs-who">Vectors, matrices and networks</span></div>
<div><span class="gs-chip gs-co-dif"></span><span class="gs-who">Differential equations</span></div>
<div><span class="gs-chip gs-co-pro"></span><span class="gs-who">Data and computation</span></div>
<div><span class="gs-chip gs-co-cap"></span><span class="gs-who">Capstone</span></div>
</div>

:::{div}
:class: gs-figcap
The modules and the capstone in reading order, coloured by subject; the second line names each module's subjects, and the right-hand column the modules it builds on.
:::
::::

(course-maths-traditional)=
## From traditional courses to our labels

The modules follow Earth problems, not the usual maths sequence, so each module carries labels that name the maths it teaches. This table maps each traditional course to those labels, the modules that use them, and a free place to learn more.

:::{table} Traditional courses, this course's labels, and the modules that teach them.
:label: tbl-course-maths-traditional
| Traditional course | Our label | Modules | Learn more (free) |
| --- | --- | --- | --- |
| Intro to Programming | Scientific Computing | [0](#course-maths-m0) | [Software Carpentry: Programming with Python](https://swcarpentry.github.io/python-novice-inflammation/) |
| Algebra | Algebra & Polynomials | [1](#course-maths-m1), [2](#course-maths-m2) | [College Algebra 2e (OpenStax)](https://openstax.org/details/books/college-algebra-2e) |
| Precalculus | Functions, Exponentials & Logarithms | [1](#course-maths-m1), [3](#course-maths-m3) | [Precalculus 2e (OpenStax)](https://openstax.org/details/books/precalculus-2e) |
|  | Complex Numbers | [5](#course-maths-m5) | [Precalculus 2e (OpenStax)](https://openstax.org/details/books/precalculus-2e) |
| Trigonometry | Trigonometry, Geometry & Map Projections | [4](#course-maths-m4), [5](#course-maths-m5) | [Algebra and Trigonometry 2e (OpenStax)](https://openstax.org/details/books/algebra-and-trigonometry-2e) |
| Discrete Mathematics | Sets & Boolean Logic | [0](#course-maths-m0), [12](#course-maths-m12) | [MIT 6.042J: sets and propositional logic](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/) |
|  | Number Systems & Floating Point | [1](#course-maths-m1) | [Goldberg: What Every Computer Scientist Should Know About Floating-Point Arithmetic](https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html) |
|  | Counting & Combinatorics | [3](#course-maths-m3) | [MIT 6.042J: counting](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/) |
|  | Recurrences & Discrete Dynamics | [3](#course-maths-m3), [13](#course-maths-m13), [15](#course-maths-m15) | [MIT 6.042J: recurrences and state machines](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/) |
|  | Modular Arithmetic & Periodicity | [5](#course-maths-m5), [9](#course-maths-m9) | [MIT 6.042J: number theory and modular arithmetic](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/) |
|  | Algorithms & Complexity | [9](#course-maths-m9), [12](#course-maths-m12) | [Algorithms for Scientific Computing (companion course)](#course-algorithms) |
| Graph Theory | Networks & Graphs | [12](#course-maths-m12) | [Network Science (Barabási, free online)](https://networksciencebook.com/) |
| Calculus I | Derivatives | [6](#course-maths-m6) | [Calculus Vol. 1, ch. 3–4 (OpenStax)](https://openstax.org/details/books/calculus-volume-1) |
| Calculus II | Integration | [7](#course-maths-m7) | [Calculus Vol. 2, ch. 1–3 (OpenStax)](https://openstax.org/details/books/calculus-volume-2) |
|  | Series & Approximation | [3](#course-maths-m3), [6](#course-maths-m6) | [Calculus Vol. 2, ch. 5–6 (OpenStax)](https://openstax.org/details/books/calculus-volume-2) |
| Calculus III | Multivariable & Vector Calculus | [7](#course-maths-m7), [10](#course-maths-m10) | [Calculus Vol. 3, ch. 2, 4–6 (OpenStax)](https://openstax.org/details/books/calculus-volume-3) |
| Probability & Statistics | Probability | [3](#course-maths-m3), [15](#course-maths-m15) | [Introductory Statistics 2e (OpenStax)](https://openstax.org/details/books/introductory-statistics-2e) |
|  | Statistics & Data Analysis | [8](#course-maths-m8), [15](#course-maths-m15) | [Introductory Statistics 2e (OpenStax)](https://openstax.org/details/books/introductory-statistics-2e) |
| Optimisation / Inverse Theory | Optimisation & Inverse Problems | [6](#course-maths-m6), [8](#course-maths-m8), [11](#course-maths-m11), [C](#course-maths-capstone) | [MIT 18.065 Matrix Methods (Strang)](https://ocw.mit.edu/courses/18-065-matrix-methods-in-data-analysis-signal-processing-and-machine-learning-spring-2018/) |
| Linear Algebra | Matrices & Linear Algebra | [11](#course-maths-m11), [12](#course-maths-m12) | [MIT 18.06 Linear Algebra (Strang)](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/) |
| Ordinary Differential Equations | Ordinary Differential Equations | [13](#course-maths-m13) | [MIT 18.03 Differential Equations](https://ocw.mit.edu/courses/18-03-differential-equations-spring-2010/) |
| Fourier Analysis | Fourier Analysis & Signals | [9](#course-maths-m9) | [Stanford EE261 The Fourier Transform](https://see.stanford.edu/Course/EE261) |
| Partial Differential Equations | Partial Differential Equations | [14](#course-maths-m14) | [MIT 18.303 Linear PDEs](https://ocw.mit.edu/courses/18-303-linear-partial-differential-equations-fall-2006/) |
| Numerical Analysis | A numerical twin in every module | 0–15 | [MIT 18.330 Numerical Analysis](https://ocw.mit.edu/courses/18-330-introduction-to-numerical-analysis-spring-2012/) |
:::

Not covered on purpose: formal logic and proof, and number theory beyond modular arithmetic. For those, see [MIT 6.042J](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/). The Algorithms & Complexity link goes to the companion Algorithms for Scientific Computing course.

Chapter numbers point to the OpenStax editions linked. Spherical trigonometry (Module 4) and hyperbolic functions (Module 5) sit outside most standard courses.

(course-maths-subjects)=
## Each subject in one line

A plain-words definition of every label, in the same order as the table.

Scientific Computing
: Getting a computer to load, crunch and plot data for you, and checking it got the right answer.

Algebra & Polynomials
: Rearranging equations to find an unknown, and finding where expressions with powers equal zero (their roots).

Functions, Exponentials & Logarithms
: Rules that turn one number into another; exponentials grow by multiplying, logarithms undo them by turning multiplication into addition.

Complex Numbers
: Numbers that are arrows in a plane; perfect for anything that goes round and round, like waves.

Trigonometry, Geometry & Map Projections
: Using angles and triangles to measure distances you can't reach, on flat cross-sections and on the round Earth, and the compromises of flat maps.

Sets & Boolean Logic
: Collections of things and true/false rules for picking from them: and, or, not, filters and masks.

Number Systems & Floating Point
: How a computer stores numbers in binary, and why it can't store most of them exactly.

Counting & Combinatorics
: Counting the ways something can happen without listing them all, which is the basis of probability.

Recurrences & Discrete Dynamics
: Step-by-step rules where the next state depends on the current one: sequences, state machines, simple simulations.

Modular Arithmetic & Periodicity
: Clock arithmetic: counting that wraps around, like hours in a day or the phase of a repeating cycle.

Algorithms & Complexity
: Recipes for solving problems on a computer, and how much work they take as the problem gets bigger.

Networks & Graphs
: Dots joined by lines: rivers, pipelines, fractures, and the questions of what connects to what.

Derivatives
: The rate of change: how fast something is changing right now, and where it stops changing (peaks and dips).

Integration
: Accumulation: adding up infinitely many thin slices to turn a rate or a density into a total.

Series & Approximation
: Building complicated functions out of simple pieces, and zooming in until any smooth curve looks like a straight line.

Multivariable & Vector Calculus
: Calculus for quantities that vary in space and point in directions: slopes of maps, flows in and out, and the conservation laws they obey.

Probability
: The mathematics of chance: how likely things are, and how to update those odds when evidence arrives.

Statistics & Data Analysis
: Learning from imperfect data: finding the trend under the noise and saying honestly how sure you are.

Optimisation & Inverse Problems
: Working backwards from what you measured to what caused it, and finding the best answer when data are noisy or incomplete.

Matrices & Linear Algebra
: Solving many linked equations at once with matrices, and finding a system's natural modes (eigenvalues).

Ordinary Differential Equations
: Rules for how something changes over time, given how it is now; solving one predicts its whole future.

Fourier Analysis & Signals
: Breaking any signal into simple waves to find its hidden rhythms, or remove the ones you don't want.

Partial Differential Equations
: Rules for things that change in space and time together, like heat spreading or plumes drifting.

Numerical methods
: Approximate, step-by-step computer methods for problems no formula can solve, and how to trust their answers.

(course-maths-modules)=
## The modules

Every module has the same parts: the meta line (its theme, the modules it builds on and its subject labels, each linked to a free course); the plain-words explanation; the learning outcomes; the two challenges, each an exercise with its solution folded; the toolkit; the problem bank; and the numerical method, the data and the assessment.

(course-maths-m0)=
### 0 · Your Computational Lab

**Theme:** Scientific Computing Basics · **Builds on:** none (starting point)

Labels: [Scientific Computing](https://swcarpentry.github.io/python-novice-inflammation/), [Sets & Boolean Logic](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/), [Numerical: Testing](https://ocw.mit.edu/courses/18-330-introduction-to-numerical-analysis-spring-2012/).

:::{tip} In plain words
**Geoscience.** Earth scientists live on data: earthquake lists, river gauges, weather stations, satellite images. A satellite picture of a methane plume is really a grid of numbers, one per patch of ground. Before any science can happen you need to open that data, look at it, and find the interesting part: where the earthquakes cluster, which day was hottest, where the methane peaks.

**Mathematical abstraction.** Every dataset in this module becomes an array: the earthquake list is a column of magnitudes beside columns of latitude and longitude, the station record is 365 temperatures in a row, and the satellite plume is a 2-D grid with one methane value per patch of ground. Treating the whole array as one object is what lets a single line ask 'which day was hottest?' or 'where does methane peak?' without a loop. A Boolean mask is the same grid filled with true or false, so 'magnitude above 5' or 'methane above background' becomes a filter you can apply to every value at once. A function packages a recipe, such as converting °C to kelvin, so you write it once and trust it everywhere. A test checks that recipe on a case you know (0 °C must give 273.15 K) before you let it loose on the plume map.
:::

**By the end you can:**

- Load a real dataset, turn it into arrays, and plot it.
- Write a small function and test it on a case you can check by hand.
- Keep units straight in code.

::::{exercise} Your first plume
:label: course-maths-m0-c1
:nonumber:
*Running example · Permian Basin, stage 4 · Satellite.* Open a real satellite image of a methane plume over the Permian Basin in West Texas. Where is the methane, how strong is it at its peak, and which way is it blowing?
::::

::::{solution} course-maths-m0-c1
:class: dropdown
**Solution.** Reading the enhancement map as a 2-D NumPy array, plotting it with a colour bar, and finding the peak pixel and its coordinates. The plume's long axis points downwind.

**By computer.** This module is all computer: from a portal download to a labelled map in a dozen lines.
::::

::::{exercise} What did the Earth do today?
:label: course-maths-m0-c2
:nonumber:
*Classic challenge.* Download the last day of earthquakes worldwide and put them on a map. Where are they, and why do they fall along lines?
::::

::::{solution} course-maths-m0-c2
:class: dropdown
**Solution.** Loading the USGS feed with pandas, plotting longitude against latitude coloured by magnitude. The plate boundaries draw themselves.

**By computer.** This module is all computer: the point is to get from a web feed to a picture in a dozen lines.
::::

**Toolkit.**

Arrays and Functions
: Variables, functions, NumPy arrays and vectorised arithmetic: one line acting on a whole dataset. Boolean masks pick out data with true/false conditions.

Data and Plots
: Reading CSV files and web feeds with pandas, and plotting with Matplotlib.

Numerical: Testing
: Checking code against a case you can do by hand before trusting it on real data.

**Problem bank.**

- *Worked example.* **Remote Sensing (An Image Is an Array).** Opening a satellite image as a grid of numbers and changing its contrast with arithmetic.
- *Exercise.* **Climate (The Keeling Curve).** Plotting the Mauna Loa CO₂ record and spotting the seasonal wiggle on top of the rise.
- *Exercise.* **Hydrology (River Gauges).** Plotting a river's daily discharge and finding the biggest flood in the record.
- *Exercise.* **Iceland (A Week of Earthquakes).** Mapping one week of the Icelandic Met Office's earthquake list. Which parts of the island are busiest?

Numerical method: Testing and sanity checks
: **Lesson:** Code is a lab instrument: calibrate it on a known case before you trust it. **In code:** Write a °C, °F and K converter with three tests, then use it on the station record.

Data
: [USGS earthquake feed](https://earthquake.usgs.gov/earthquakes/search/); [NOAA Mauna Loa CO₂](https://gml.noaa.gov/ccgg/trends/).

Assessed by
: A notebook that loads, cleans and plots one dataset of your choice, with at least three tests.

(course-maths-m1)=
### 1 · The Physics of Planetary Conditions

**Theme:** Functions, Indices, Units and Scaling · **Builds on:** [0](#course-maths-m0) · Conservation

Labels: [Algebra & Polynomials](https://openstax.org/details/books/college-algebra-2e), [Functions, Exponentials & Logarithms](https://openstax.org/details/books/precalculus-2e), [Number Systems & Floating Point](https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html), [Numerical: Floating Point](https://ocw.mit.edu/courses/18-330-introduction-to-numerical-analysis-spring-2012/).

:::{tip} In plain words
**Geoscience.** Everything warm glows, and hotter things glow much more: double a planet's temperature and it sheds sixteen times the heat. Balancing the sunlight Earth absorbs against the heat it glows away predicts its temperature, and an atmosphere that traps some of that glow explains why we're warmer than the bare prediction. The same kind of rule links a crater's size to the energy of the impact, a river's speed to its slope, and a methane plume's size to how fast it is leaking.

**Mathematical abstraction.** The planet's glow follows a power law, $E = \sigma T^4$: the energy is a function of temperature, and because the exponent is 4, doubling $T$ multiplies $E$ by $2^4 = 16$. Index laws let you run it backwards, $T = (E/\sigma)^{1/4}$, which is how a measured energy balance turns into a planetary temperature. The crater law $d_c \propto E_k^{1/4}$, Manning's river law and Glen's ice law are the same mathematical object with different exponents, which is why one toolkit covers them all. Dimensional analysis treats units as algebra: for the leaking well, the only way to build kilograms per second from the plume's mass (kg), the wind (m/s) and the plume's length (m) is $U \cdot \mathrm{IME}/L$, so the units alone hand you the emission formula. Floating point is index notation inside the computer, mantissa $\times 2^{\text{exponent}}$; $T^4$ for a hot surface, or a 1% methane signal on a huge radiance, is exactly where its limits show.
:::

**By the end you can:**

- Rearrange and invert power laws, including fractional powers.
- Check any equation by its units, and build a scaling law from units alone.
- Explain how a computer stores a number, and why $\sigma T^4$ can overflow.

::::{exercise} How big is this leak?
:label: course-maths-m1-c1
:nonumber:
*Running example · Permian Basin, stage 5 · Rate.* The plume image says the air above one Permian well pad holds a few hundred kilograms of extra methane. Is that a lot? How do you turn a picture into kilograms per hour, tonnes per year, and something a regulator understands?
::::

::::{solution} course-maths-m1-c1
:class: dropdown
**Solution.** Converting units carefully (ppb, mol/m², kg) and using dimensional analysis to build the emission rate: the only way to make kg/s from the plume's mass (kg), the wind speed (m/s) and the plume length (m) is $Q \propto U \mathrm{IME}/L$. The signal is about 1% of the methane already in the column, so floating-point precision matters.

**By computer.** Write a tested unit-conversion function and push a whole catalogue of plumes through it.
::::

::::{exercise} The missing 33 degrees
:label: course-maths-m1-c2
:nonumber:
*Classic challenge.* Balance the sunlight Earth absorbs against the heat it radiates and you get a frozen planet at about −18 °C. The real average is about +15 °C. Where do the extra 33 degrees come from, and why is Venus hotter than Mercury even though it's farther from the Sun?
::::

::::{solution} course-maths-m1-c2
:class: dropdown
**Solution.** Using index laws to invert the Stefan-Boltzmann equation $E_{\text{out}} = \sigma T^4$ for the bare-planet temperature $T_e = (E_{\text{out}}/\sigma)^{1/4} \approx 255$ K. Then adding one atmospheric layer that absorbs all outgoing heat and re-emits half of it downward gives $T_s = 2^{1/4} T_e \approx 303$ K. The real 288 K sits between the two: a partly absorbing atmosphere, and a much thicker one on Venus.

**By computer.** Evaluate both temperatures for every planet's sunlight in one vectorised line.
::::

**Toolkit.**

Functions and Units
: Real numbers, domain and range, mapping inputs to outputs, and dimensional analysis: checking and building equations from units.

Index Notation
: Handling massive scales ($10^{24}$ kg), fractional powers, and power laws.

Numerical: Floating Point
: Numbers stored as mantissa $\times 2^{\text{exponent}}$ in binary (index notation, literally); overflow, underflow and round-off.

**Problem bank.**

- *Worked example.* **Hydrology (Manning's Equation).** Estimating river flow velocity with fractional powers, $v = \tfrac{1}{n} R^{2/3} S^{1/2}$, and checking what units $n$ must carry.
- *Exercise.* **Planetary Science (Craters).** Meteor Crater is about 1.2 km across and Chicxulub about 180 km. Dimensional analysis gives $d_c \propto (E_k/\rho g)^{1/4}$, so the larger one needed about $150^4 \approx 5 \times 10^8$ times the energy.
- *Exercise.* **Glaciology (Glacier Flow).** Modeling the deformation of ice using Glen's Flow Law, $\dot{\varepsilon} = A\tau^n$, where strain rate is a power function of stress.
- *Exercise.* **Iceland (Eruption Plumes).** Using $H \propto Q^{1/4}$ to compare the plumes of Eyjafjallajökull (2010) and Grímsvötn (2011): how much more heat did the taller one need?

Numerical method: Floating point
: **Lesson:** Overflow, underflow and round-off: every number in a computer is an approximation. **In code:** Compute $\sigma T^4$ in 16-, 32- and 64-bit floats and find where each breaks; fit the crater slope on log-log axes.

Data
: [NASA CERES](https://ceres.larc.nasa.gov/data/) energy budget; [Earth Impact Database](http://www.passc.net/EarthImpactDatabase/) crater sizes.

Assessed by
: Estimate the surface temperature of Mars and of one exoplanet from published fluxes, by hand and in code, checking units at every step.

(course-maths-m2)=
### 2 · Fluid Dynamics and Particle Settling

**Theme:** Polynomials and Roots · **Builds on:** [1](#course-maths-m1) · Conservation

Labels: [Algebra & Polynomials](https://openstax.org/details/books/college-algebra-2e), [Numerical: Root Finding](https://ocw.mit.edu/courses/18-330-introduction-to-numerical-analysis-spring-2012/).

:::{tip} In plain words
**Geoscience.** A grain of volcanic ash falls until the air's drag balances its weight, and from then on it drifts down at a steady speed. Fine grains fall so slowly they can cross a continent; coarse ones drop near the volcano. Deep underground, gas squeezed to hundreds of atmospheres stops behaving like an ideal gas, and how much fits in the rock depends on that.

**Mathematical abstraction.** The falling ash grain turns into a polynomial when you write its force balance: viscous drag $av$, turbulent drag $bv^2$ and buoyant weight $W$ give $bv^2 + av - W = 0$. The terminal speed is a root of that polynomial, a value of $v$ that makes it zero, and the quadratic formula gives two roots, of which only the positive one is a real speed. For gas in the reservoir, the Van der Waals equation becomes a cubic in volume, $PV^3 - (Pb + RT)V^2 + aV - ab = 0$. Descartes' rule counts sign changes in those coefficients (three of them) to tell you there are three or one positive roots, which is the mathematical signature of liquid-plus-vapour versus a single dense fluid. Which term to keep is also a mathematical choice: the Reynolds number compares the $av$ and $bv^2$ terms, and for fine ash the quadratic term is small enough to drop. When no formula is convenient, bisection traps the root in an interval and halves it until the ash speed or gas volume is pinned down.
:::

**By the end you can:**

- Set up a force balance as a polynomial and pick out the physical root.
- Count possible positive roots with Descartes' rule before solving.
- Use the Reynolds number to decide when a term is small enough to drop.

::::{exercise} Gas in the rock
:label: course-maths-m2-c1
:nonumber:
*Running example · Permian Basin, stage 1 · Rock.* Three kilometres under the Permian, methane sits in rock pores at hundreds of times atmospheric pressure. How much gas is packed into each cubic metre down there, and how much does it expand on its way up to a leaking wellhead?
::::

::::{solution} course-maths-m2-c1
:class: dropdown
**Solution.** Writing the Van der Waals equation for methane as a cubic in volume, $PV^3 - (Pb + RT)V^2 + aV - ab = 0$, using Descartes' rule to count the possible positive roots, and solving for the one physical volume. The ideal-gas law gets it noticeably wrong at reservoir pressure.

**By computer.** Bracket the root and bisect; compare with the ideal-gas answer.
::::

::::{exercise} The ash cloud that grounded Europe
:label: course-maths-m2-c2
:nonumber:
*Classic challenge.* In April 2010 a fairly small Icelandic eruption, Eyjafjallajökull, shut European airspace for days. How long does a grain of volcanic ash stay in the sky before it falls out, and why do coarse grains drop out near the volcano while fine dust travels across a continent? Drag has a viscous part ($\propto v$) and a turbulent part ($\propto v^2$).
::::

::::{solution} course-maths-m2-c2
:class: dropdown
**Solution.** Setting drag $F_{\text{up}} = av + bv^2$ equal to buoyant weight $F_{\text{down}}$ and solving the quadratic for the one physical (positive) root, then dividing plume height by that fall speed to get how long each grain size stays aloft. The Reynolds number $Re = \rho v d/\mu$ says which term wins: fine ash is purely viscous.

**By computer.** Find the same root by bisection and compare.
::::

**Toolkit.**

Polynomials
: Expressions with multiple powers to model opposing forces; the quadratic formula.

Descartes' Rule of Signs
: Counting the possible positive real roots of a physical equation before solving it.

Numerical: Root Finding
: Bisection: halve a bracket until the root is pinned down. Slow, but it never fails.

**Problem bank.**

- *Worked example.* **Hydraulics (Critical Depth).** Solving the specific-energy cubic $y^3 - Ey^2 + \tfrac{q^2}{2g} = 0$ for river depth; Descartes' rule gives two positive roots, the slow (subcritical) and fast (supercritical) flow states.
- *Exercise.* **Carbon Storage (Sleipner).** Since 1996, Norway's Sleipner project has pumped CO₂ about 1 km under the North Sea; the Van der Waals cubic shows it is a dense supercritical fluid there, not a buoyant gas.
- *Exercise.* **Glaciology (Ice-Sheet Profile).** Using Nye's parabolic profile $h^2 = \tfrac{2\tau_0}{\rho g}(L - x)$ to predict ice thickness from distance to the margin.
- *Exercise.* **Remote Sensing (Spectral Baselines).** Fitting the smooth background of a measured spectrum with a low-order Chebyshev polynomial, a basis that stays well-behaved at the ends of the range where plain powers $x, x^2, x^3$ wobble.

Numerical method: Bisection
: **Lesson:** A bracketed root always converges: each step halves the error. **In code:** Write bisection from scratch; count the steps needed for 6 correct digits.

Data
: [NIST Chemistry WebBook](https://webbook.nist.gov/chemistry/fluid/) CO₂ properties, to check your Van der Waals volumes.

Assessed by
: For three ash grain sizes, compute settling speed by formula and by bisection, and say which drag regime each is in.

(course-maths-m3)=
### 3 · Modeling Earth's Scales

**Theme:** Logarithms, Series, Recurrences, Counting and Probability · **Builds on:** [1](#course-maths-m1)

Labels: [Functions, Exponentials & Logarithms](https://openstax.org/details/books/precalculus-2e), [Series & Approximation](https://openstax.org/details/books/calculus-volume-2), [Probability](https://openstax.org/details/books/introductory-statistics-2e), [Counting & Combinatorics](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/), [Recurrences & Discrete Dynamics](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/), [Numerical: Truncation & Simulation](https://ocw.mit.edu/courses/18-330-introduction-to-numerical-analysis-spring-2012/).

:::{tip} In plain words
**Geoscience.** Big earthquakes are rare and small ones are common, in a remarkably regular way: each step up in magnitude is about ten times rarer. Leaks behave similarly: a few super-emitters release a large share of the methane. Sunlight passing through gas fades by the same fraction for every extra bit of gas, which is how a satellite can measure methane at all. And when a satellite sees a leak on only some of its visits, probability tells you what that means.

**Mathematical abstraction.** The Gutenberg-Richter law, $\log N = a - bM$, says earthquake counts fall exponentially with magnitude; taking logarithms turns that curve into a straight line whose slope $b$ you can read off, and the same trick reveals the heavy tail of methane leak sizes. Beer-Lambert, $I = I_0 e^{-\tau}$, is the exponential again: each extra slice of methane removes the same fraction of light, and the logarithm $\tau = -\ln(I/I_0)$ turns dimming back into an amount of gas. Excess CO₂ growing by a fixed percentage each year is a recurrence, $C_{n+1} = (1 + r)C_n$, whose solution is a geometric sequence, and logarithms solve it for the doubling time. The number $e$ and its series give $e^x \approx 1 + x$ for small $x$, which is why a faint plume's dimming is proportional to its methane. Each satellite pass over a leaking site is a trial that succeeds with probability $p$; counting with $\tbinom{n}{k}$ gives the binomial chance of seeing it 3 times in 10, and $1 - (1 - p)^N$ gives the chance of catching it at least once.
:::

**By the end you can:**

- Turn power laws and exponentials into straight lines with logarithms.
- Sum a geometric series, step a recurrence forward, and find its fixed point.
- Count outcomes, use the binomial distribution, and turn a rate into a probability.

::::{exercise} Leaky, but how often?
:label: course-maths-m3-c1
:nonumber:
*Running example · Permian Basin, stage 2 · Leak.* A satellite has passed over one Permian compressor station ten times and seen a plume three times. Is it leaking 30% of the time? How many passes until we're 95% sure of catching it? And across the whole basin, do a few huge leaks matter more than thousands of small ones?
::::

::::{solution} course-maths-m3-c1
:class: dropdown
**Solution.** Treating each pass as an independent trial: the chance of at least one detection in $N$ passes is $1 - (1 - p)^N$, and the binomial distribution gives how surprising 3 out of 10 is. Plotting leak sizes on log-log axes shows a heavy tail: a small share of super-emitters carries a large share of the methane, like Gutenberg-Richter for leaks.

**By computer.** Simulate 10,000 sites with known persistence and check how often 10 passes get it right.
::::

::::{exercise} Is the big one coming?
:label: course-maths-m3-c2
:nonumber:
*Classic challenge.* A region records about ten magnitude-4 quakes a decade. Nobody alive has felt a magnitude 7 there. How often should you expect one? The Gutenberg-Richter law, $\log N = a - bM$, says small quakes are exponentially more common than large ones.
::::

::::{solution} course-maths-m3-c2
:class: dropdown
**Solution.** Converting the curved earthquake distribution into a straight line in $\log N$ against $M$, and reading off the b-value as its slope (drawn through the points for now; Module 8 fits it by least squares). With $b \approx 1$, each extra magnitude unit is ten times rarer, so a magnitude 7 is about 1,000 times rarer than a magnitude 4.

**By computer.** Simulate 10,000 years of quakes at that rate and count the magnitude 7s.
::::

**Toolkit.**

Logarithms and Exponentials
: Linearizing power-law data, handling orders of magnitude, and the number $e$ as the limit of compounding, $(1 + 1/n)^n$.

Sequences, Recurrences, Counting and Probability
: Geometric terms and sums; the series $e^x = 1 + x + \tfrac{x^2}{2!} + \cdots$; recurrences $x_{n+1} = f(x_n)$; counting with $\tbinom{n}{k}$; probability and the binomial distribution.

Numerical: Truncation and Simulation
: Cutting a series off after $N$ terms, and estimating a probability by simulating many random trials (Monte Carlo).

**Problem bank.**

- *Worked example.* **Seismology (Moment Magnitude).** Converting seismic moment to magnitude, $M_w = \tfrac{2}{3}(\log_{10} M_0 - 9.1)$, to handle energy release ranging from $10^{12}$ to $10^{22}$ J.
- *Exercise.* **Remote Sensing (Atmospheric Absorption).** Using the Beer-Lambert law, $I = I_0 e^{-\tau}$, and logarithms to turn the dimming of sunlight through the air into the amount of gas along its path.
- *Exercise.* **Climate (When Does the Excess CO₂ Double?).** Stepping the recurrence $C_{n+1} = (1 + r) C_n$ for excess CO₂ above the pre-industrial 280 ppm, and solving $n = \log 2 / \log(1 + r)$.
- *Exercise.* **Iceland (Swarm b-values).** Measuring the b-value of the Reykjanes Peninsula earthquake swarms before the 2021–2024 eruptions. Is it higher than for ordinary tectonic quakes?

Numerical method: Series truncation and Monte Carlo
: **Lesson:** Error falls as you add terms or trials, and you can measure how fast. **In code:** Sum the series for $e^x$ until the error is below $10^{-6}$; check the binomial well odds by simulation.

Data
: [UNEP Eye on Methane (MARS)](https://methanedata.unep.org) detection records; [USGS earthquake catalogue](https://earthquake.usgs.gov/earthquakes/search/); [Icelandic Met Office](https://en.vedur.is/); [NOAA Mauna Loa CO₂](https://gml.noaa.gov/ccgg/trends/).

Assessed by
: Estimate one Permian site's persistence from its detection record with a binomial confidence range, and check it by simulation.

(course-maths-m4)=
### 4 · Navigation and Crustal Geometry

**Theme:** Plane and Spherical Trigonometry, and Map Projections · **Builds on:** [1](#course-maths-m1)

Labels: [Trigonometry, Geometry & Map Projections](https://openstax.org/details/books/algebra-and-trigonometry-2e), [Numerical: Shooting & Iteration](https://ocw.mit.edu/courses/18-330-introduction-to-numerical-analysis-spring-2012/).

:::{tip} In plain words
**Geoscience.** You can measure what you cannot reach. Geologists find the true tilt of rock layers from an angled cliff, seismologists found the boundary of the mantle from the timing of bent seismic waves, and satellites see the ground through a slanted column of air whose length depends on the Sun's angle. On a round Earth the shortest route between two places curves on a flat map, and every flat map distorts something.

**Mathematical abstraction.** Sunlight reaching the satellite crosses the air twice, and trigonometry turns the Sun's and the sensor's angles into the path length: the slant path is $1/\cos\theta_s + 1/\cos\theta_v$ times the vertical one, so a low winter Sun makes the same Permian leak look stronger. The same right-triangle relations give the true dip of rock layers from an angled cliff and the size of a pixel on the ground. Mohorovičić's early arrivals come from Snell's law, $\sin\theta_1/v_1 = \sin\theta_2/v_2$: when a wave enters faster rock it bends, and past the critical angle $\theta_c = \arcsin(v_1/v_2)$ it runs along the boundary and overtakes the direct wave, which is how a travel-time plot reveals the depth of the Moho. Spherical trigonometry extends triangles to the curved Earth, so the spherical cosine rule gives the great-circle route over Greenland. A map projection is a function from the sphere to the flat page, and no such function keeps angles, areas and distances true together, which is why Greenland looks the size of Africa.
:::

**By the end you can:**

- Compute great-circle distances from latitude and longitude.
- Trace a ray through layers with Snell's law and find the critical angle.
- Choose a map projection and say what it distorts.

::::{exercise} The light's long way round
:label: course-maths-m4-c1
:nonumber:
*Running example · Permian Basin, stage 4 · Satellite.* Sunlight crosses the atmosphere twice before the satellite sees it: down to the ground and back up. In a Permian winter the Sun is low; in summer it's high. Why does the same leak look stronger in winter, and how big is each image pixel on the ground?
::::

::::{solution} course-maths-m4-c1
:class: dropdown
**Solution.** Using trigonometry for the slant path: the light's path through the gas is $1/\cos\theta_s + 1/\cos\theta_v$ times the vertical thickness ($\theta_s$ solar and $\theta_v$ viewing zenith angle), so a low winter Sun lengthens it. The pixel footprint grows as $1/\cos\theta_v$ toward the swath edge.

**By computer.** Compute the path factor for every pixel of a real scene from its angle metadata.
::::

::::{exercise} Mohorovičić's early arrivals
:label: course-maths-m4-c2
:nonumber:
*Classic challenge.* After a 1909 earthquake in Croatia, Andrija Mohorovičić noticed that distant stations picked up some waves earlier than they should have. They had dived into a faster layer and come back up. How deep is that layer, the top of the mantle, which now carries his name (the Moho)?
::::

::::{solution} course-maths-m4-c2
:class: dropdown
**Solution.** Applying Snell's law, $\sin\theta_1/v_1 = \sin\theta_2/v_2$, to find the critical angle $\theta_c = \arcsin(v_1/v_2)$ and the distance at which the refracted head wave overtakes the direct wave.

**By computer.** Shoot rays at many angles and iterate until one lands on a given station.
::::

**Toolkit.**

Spherical Trigonometry and Map Projections
: Sine and cosine rules on a sphere; Mercator, equal-area and UTM projections, and what each keeps true.

Plane Trigonometry
: Tangent, sine, and cosine rules for cross-sections.

Numerical: Shooting and Iteration
: Guess an angle, see where the ray lands, adjust, repeat.

**Problem bank.**

- *Worked example.* **Structural Geology (Apparent Dip).** Using tangent functions to correct the observed angle of rock layers when viewed from a non-perpendicular cliff face.
- *Exercise.* **Navigation (Why London–Los Angeles Flies over Greenland).** Applying the spherical cosine rule for the great-circle route, then drawing it on Mercator, which keeps angles true but makes Greenland look as big as Africa.
- *Exercise.* **Remote Sensing (Satellite Swaths).** Calculating the ground coverage of a satellite sensor using spherical geometry to account for Earth's curvature.
- *Exercise.* **Iceland (Thick Crust).** Refraction surveys show Iceland's crust is far thicker than normal ocean crust. Use crossover distances to estimate it, then explain why a hotspot would thicken it.

Numerical method: Shooting
: **Lesson:** Many problems are solved by guessing and correcting, not by a formula. **In code:** Shoot rays through a two-layer Earth and find the one that reaches a station 100 km away.

Data
: [OpenFlights](https://openflights.org/data.html) airport coordinates; [EarthScope Wilber 3](https://ds.iris.edu/wilber3/) seismograms.

Assessed by
: Compute the great-circle route from Reykjavík to Tokyo, draw it on Mercator and on an equal-area map, and explain the difference.

(course-maths-m5)=
### 5 · Waves and Oscillations

**Theme:** Complex Numbers and Hyperbolic Functions · **Builds on:** [1](#course-maths-m1), [3](#course-maths-m3), [4](#course-maths-m4)

Labels: [Complex Numbers](https://openstax.org/details/books/precalculus-2e), [Trigonometry, Geometry & Map Projections](https://openstax.org/details/books/algebra-and-trigonometry-2e), [Modular Arithmetic & Periodicity](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/), [Numerical: Sampling](https://ocw.mit.edu/courses/18-330-introduction-to-numerical-analysis-spring-2012/).

:::{tip} In plain words
**Geoscience.** Ocean waves, tides and seismic shaking all repeat. Swell from two storms adds up into sets of big and small waves; a tsunami races across deep ocean and slows at the coast because water depth controls its speed. A satellite that always passes at the same time of day can be fooled by things that repeat during the day, seeing them always on, always off, or slowly drifting.

**Mathematical abstraction.** A water wave, a tide or a venting cycle is a periodic signal, and a complex number stores one as an arrow: $A e^{i(kx - \omega t)}$ has length $A$ (the wave height) and an angle that turns steadily (the phase). Two swell trains from different storms are two arrows turning at slightly different speeds; adding them gives an arrow whose length swells and shrinks, which is the set-and-lull pattern surfers see. Hyperbolic functions describe how waves feel the sea floor: the phase speed involves $\tanh(2\pi h/\lambda)$, and its limits ($\tanh x \approx x$ when water is shallow, $\tanh x \approx 1$ when deep) turn one formula into $\sqrt{gh}$ for a tsunami and $\sqrt{g\lambda/2\pi}$ for open-ocean swell. Sampling is the mathematics of the satellite's daily visit: a signal of period $T$ observed once every 24 hours is seen at phases that advance by $(24 \text{h} \bmod T)$, so a tank venting on a regular cycle can alias into a leak that looks permanent, absent or slowly drifting.
:::

**By the end you can:**

- Represent a wave as a complex exponential and add waves as phasors.
- Use the limits of $\tanh$ to simplify an equation in two regimes.
- Explain aliasing: why a wave sampled too slowly looks like a different wave.

::::{exercise} The leak the satellite never sees
:label: course-maths-m5-c1
:nonumber:
*Running example · Permian Basin, stage 4 · Satellite.* TROPOMI passes over the Permian in the early afternoon, every day, at nearly the same local time. Suppose a tank vents for an hour every few hours. Could the satellite see it every day, or never, purely by timing?
::::

::::{solution} course-maths-m5-c1
:class: dropdown
**Solution.** Writing the venting cycle as a periodic signal, $e^{i\omega t}$, and sampling it once a day: a fixed sampling time aliases the cycle onto a false, slow pattern or onto a constant. Whether the leak looks always on, always off or slowly drifting depends only on the ratio of its period to one day. In modular terms: each day the satellite lands $(24\text{ h} \bmod T)$ further into a cycle of period $T$, so if a day is a whole number of cycles it sees the same phase every time.

**By computer.** Simulate venting cycles of different periods, sample them at one fixed time each day, and plot what the satellite sees.
::::

::::{exercise} A wave as fast as a jet
:label: course-maths-m5-c2
:nonumber:
*Classic challenge.* The 2004 Indian Ocean tsunami crossed the open ocean at about 700 km/h, roughly airliner speed. Ships barely noticed it. Then it slowed and reared up at the coast. Why does water depth set the speed?
::::

::::{solution} course-maths-m5-c2
:class: dropdown
**Solution.** Using the phase speed equation $$v = \sqrt{\frac{g\lambda}{2\pi}\tanh\left(\frac{2\pi h}{\lambda}\right)}$$ and the limits $\tanh x \approx x$ (small $x$, from $e^x \approx 1 + x$ in Module 3) and $\tanh x \approx 1$ (large $x$) to show it becomes $\sqrt{gh}$ in shallow water (tsunamis) and $\sqrt{g\lambda/2\pi}$ in deep water.

**By computer.** Plot the full formula against depth with both limits on top.
::::

**Toolkit.**

Complex Numbers
: $z = a + bi$, polar form, and Euler's formula $e^{i\theta} = \cos\theta + i\sin\theta$ to handle phase and rotation.

Hyperbolic Functions
: $\sinh$, $\cosh$, and $\tanh$ (built from $e^x$) to describe wave profiles.

Numerical: Sampling
: A computer only sees a wave at discrete times; sampling too slowly creates false waves (aliasing).

**Problem bank.**

- *Worked example.* **Oceanography (Wave Shoaling).** Using $\cosh$ and $\sinh$ to show how particle orbits flatten and wave height grows as waves move into shallow water.
- *Exercise.* **Geophysics (Seismic Damping).** Modeling wave attenuation (energy loss) in rock by adding an imaginary component to the wavenumber $k$, creating a complex exponential decay.
- *Exercise.* **Geophysics (Electrical Impedance).** Representing ground resistance and reactance as complex numbers, $Z = R + iX$, to interpret Induced Polarization (IP) surveys.
- *Exercise.* **Iceland (Sneaker Waves at Reynisfjara).** Adding two swell trains as phasors gives a slow envelope of sets; explain why a calm few minutes at Reynisfjara is no promise of safety.

Numerical method: Sampling and aliasing
: **Lesson:** Sample at least twice per period, or the data lies to you. **In code:** Sample a 12-second swell every 1, 5 and 10 seconds and plot what each sees.

Data
: [NOAA NDBC](https://www.ndbc.noaa.gov/) wave buoys; [NOAA DART](https://nctr.pmel.noaa.gov/Dart/) tsunami records.

Assessed by
: Predict tsunami arrival times across an ocean basin from its depth profile, and compare with a real DART record.

(course-maths-m6)=
### 6 · Rates of Change

**Theme:** Derivatives, Taylor Series and Optimisation · **Builds on:** [1](#course-maths-m1), [3](#course-maths-m3), [4](#course-maths-m4) · Inverse problems

Labels: [Derivatives](https://openstax.org/details/books/calculus-volume-1), [Series & Approximation](https://openstax.org/details/books/calculus-volume-2), [Optimisation & Inverse Problems](https://ocw.mit.edu/courses/18-065-matrix-methods-in-data-analysis-signal-processing-and-machine-learning-spring-2018/), [Numerical: Finite Differences & Newton](https://ocw.mit.edu/courses/18-330-introduction-to-numerical-analysis-spring-2012/).

:::{tip} In plain words
**Geoscience.** Gravity weakens a little for every metre you climb, which matters when you hunt for ore from an aircraft. A volcano's flying rocks reach farthest at one particular launch angle. A methane plume dims sunlight by only a tiny fraction, small enough that the dimming is proportional to the amount of methane, until the plume gets strong and that stops being true.

**Mathematical abstraction.** Gravity as a function of radius, $g = GM/r^2$, has a derivative $dg/dr = -2g/r$, the rate at which it weakens as the survey aircraft climbs, about 0.3086 mGal per metre. The Taylor series $g(R + h) \approx g(R) + h g'(R)$ replaces that curve by a straight line over the few hundred metres a plane flies, which is exactly the free-air correction. The same idea runs the methane retrieval: Beer-Lambert $e^{-\Delta\tau}$ is replaced by its tangent line $1 - \Delta\tau$, so dimming becomes proportional to methane, and the slope of that line (the derivative of radiance with respect to methane, the Jacobian) is what every retrieval needs. When a strong plume bends the curve away from its tangent, Newton-Raphson repeats the linearisation until it converges. Setting a derivative to zero finds extremes: $dR/d\theta = 0$ gives the 45° launch angle that sends volcanic bombs farthest, and gradient descent walks downhill on a misfit to find the buried body that best explains a gravity profile.
:::

**By the end you can:**

- Differentiate powers, exponentials and trig functions, and find maxima and minima.
- Linearise any function with a Taylor series and judge the error.
- Find a root with Newton-Raphson and a best fit by gradient descent.
- Get exact derivatives by arithmetic with dual numbers (automatic differentiation).

::::{exercise} Seeing an invisible gas
:label: course-maths-m6-c1
:nonumber:
*Running example · Permian Basin, stage 4 · Satellite.* A plume dims sunlight at methane's wavelengths near 2.3 µm by only about 1%. How do you turn such a tiny dimming into an amount of methane, and what if the plume is strong enough that "tiny" stops being true?
::::

::::{solution} course-maths-m6-c1
:class: dropdown
**Solution.** Linearising Beer-Lambert with a Taylor series, $e^{-\Delta\tau} \approx 1 - \Delta\tau$, so the fractional dimming is proportional to the extra methane. That slope, the derivative of radiance with respect to methane (the Jacobian), drives every retrieval. For strong plumes the linear guess fails, and Newton-Raphson iterates to the exact answer.

**By computer.** Compare the linear and Newton retrievals on synthetic plumes of growing strength, and get the Jacobian exactly with dual numbers instead of finite differences.
::::

::::{exercise} Weighing the ground from a plane
:label: course-maths-m6-c2
:nonumber:
*Classic challenge.* A gravimeter on a survey aircraft hunts for buried ore bodies that change gravity by about 1 mGal. But gravity also weakens the higher you fly. How much per metre, and how badly can an altitude error of a few metres swamp the signal?
::::

::::{solution} course-maths-m6-c2
:class: dropdown
**Solution.** Differentiating $g = GM/r^2$ gives $\tfrac{dg}{dr} = -\tfrac{2g}{r} \approx -0.3086$ mGal/m. The Taylor approximation $g(R + h) \approx g(R) - 0.3086 h$ then shows that a 3 m altitude error is about 1 mGal, the whole ore signal.

**By computer.** Estimate the gradient by finite differences and watch the error as the step shrinks.
::::

**Toolkit.**

Derivatives
: The rate of change $dy/dx$, the rules for powers, exponentials and trig functions, and stationary points where the derivative is zero.

Taylor Series and Optimisation
: $f(x + h) \approx f(x) + h f'(x) + \tfrac{h^2}{2} f''(x)$; when to keep a term; and walking downhill on a misfit to find the best model (gradient descent).

Numerical: Finite Differences, Dual Numbers and Newton-Raphson
: Approximating a derivative from nearby values; dual numbers $a + b\varepsilon$ with $\varepsilon^2 = 0$, which carry a value and its exact derivative through any calculation (forward-mode automatic differentiation); and finding roots by repeated linearisation.

**Problem bank.**

- *Worked example.* **Volcanology (Bomb Range at Reykjanes).** Setting $dR/d\theta = 0$ for $R = v^2 \sin 2\theta / g$ gives the farthest-reaching angle, $45^\circ$; compare the resulting range with the zones closed to hikers around the Reykjanes eruptions.
- *Exercise.* **Oceanography (Reading the Swell Forecast).** Solving the dispersion relation $\omega^2 = gk\tanh(kh)$ for the wavelength of 12-second swell with Newton-Raphson, because no algebra can.
- *Exercise.* **Inverse Problems (Gradient Descent).** Finding the depth of a buried dense body that best fits a gravity profile by walking downhill on the misfit between data and model.
- *Exercise.* **Hydrology (Peak Discharge).** Finding when a storm hydrograph $Q(t) = Q_p \tfrac{t}{t_p} e^{1 - t/t_p}$ peaks by setting $dQ/dt = 0$.

Numerical method: Finite differences and Newton-Raphson
: **Lesson:** Truncation error falls as the step shrinks, until round-off error takes over: there is a best step size. **In code:** Plot finite-difference error against step size on log-log axes and find the minimum.

Data
: [ICGEM](https://icgem.gfz-potsdam.de/) global gravity models; [NOAA NDBC](https://www.ndbc.noaa.gov/) buoy periods.

Assessed by
: Find the wavelength of 8, 12 and 16-second swell in 20 m of water with Newton-Raphson, and check your derivative with finite differences.

(course-maths-m7)=
### 7 · Accumulation and Subsurface

**Theme:** Integration, Multiple Integrals and Coordinate Changes · **Builds on:** [1](#course-maths-m1), [3](#course-maths-m3), [4](#course-maths-m4), [6](#course-maths-m6) · Conservation

Labels: [Integration](https://openstax.org/details/books/calculus-volume-2), [Multivariable & Vector Calculus](https://openstax.org/details/books/calculus-volume-3), [Numerical: Quadrature](https://ocw.mit.edu/courses/18-330-introduction-to-numerical-analysis-spring-2012/).

:::{tip} In plain words
**Geoscience.** Totals come from adding up: the volume of water in a flood, the mass of rock pulling on a gravimeter, the total methane in a plume, the pressure at the bottom of an ocean trench. Each is built from many small contributions that vary from place to place or moment to moment, and getting the total right is what turns a map into a number.

**Mathematical abstraction.** The plume's total methane is an integral: the retrieval gives an enhancement $\Delta\Omega$ in every pixel, and $\mathrm{IME} = \iint \Delta\Omega dA$ adds those small pieces over the plume's area. The flux through a line drawn across the plume, $Q = \int \Delta\Omega u dy$, integrates enhancement times wind along that line, which is a different route to the same leak rate. Each pixel's value is itself an integral of methane over height. A storm's runoff volume is the integral of the hydrograph over time, and because $Q(t)$ is a product of $t$ and an exponential, integration by parts gives the total, $e Q_p t_p$. The Bouguer slab and the mass of the Earth need integrals over areas and volumes; switching to cylindrical or spherical coordinates makes round shapes easy, at the cost of the Jacobian ($r$, or $r^2\sin\theta$) that measures how big each slice is. On a computer, the trapezoid and Simpson rules turn each of these integrals into a weighted sum of pixel or sample values.
:::

**By the end you can:**

- Build a total by summing thin slices, and integrate by parts.
- Set up double and triple integrals in cylindrical and spherical coordinates, with the Jacobian.
- Compute volumes, masses and pressures from varying rates and densities.

::::{exercise} How much methane is in the plume?
:label: course-maths-m7-c1
:nonumber:
*Running example · Permian Basin, stage 5 · Rate.* The retrieval gives extra methane per square metre in every pixel. How much methane is in the whole plume, and how much crosses a line drawn downwind of the source each second?
::::

::::{solution} course-maths-m7-c1
:class: dropdown
**Solution.** Integrating the enhancement over the plume area gives the integrated mass enhancement, $\mathrm{IME} = \iint \Delta\Omega dA$. Integrating enhancement times wind along a transect across the plume gives the flux, $Q = \int \Delta\Omega u dy$. Each pixel's column is itself an integral over height.

**By computer.** Sum pixel values times pixel area, and compare trapezoid and Simpson along the transect.
::::

::::{exercise} The mountains with light roots
:label: course-maths-m7-c2
:nonumber:
*Classic challenge.* You'd expect gravity to be strongest over the Himalaya, with all that rock underfoot. Once you subtract the pull of the mountains themselves, gravity there turns out weaker than normal. To see that you first need the pull of a slab of rock. How big is it?
::::

::::{solution} course-maths-m7-c2
:class: dropdown
**Solution.** Integrating the pull of every bit of rock over the slab in cylindrical coordinates, a double integral with Jacobian $r$, to derive the Bouguer correction $2\pi G\rho t$.

**By computer.** Integrate a finite slab numerically and watch it approach $2\pi G\rho t$.
::::

**Toolkit.**

Integration and Integration by Parts
: The reverse of differentiation; area under a curve; integrating products of functions.

Multiple Integrals and Coordinate Changes
: Double and triple integrals; cylindrical and spherical coordinates; the Jacobian, $dV = r^2 \sin\theta dr d\theta d\phi$ on a sphere.

Numerical: Quadrature
: Trapezoid and Simpson rules: integrals as weighted sums of samples.

**Problem bank.**

- *Worked example.* **Oceanography (Hydrostatic Pressure).** Integrating the density function $\rho(z)$ from the surface to the bottom of a trench to find total pressure where density changes with depth.
- *Exercise.* **Geophysics (Earth's Interior).** A triple integral of density in spherical coordinates gives Earth's mass and moment of inertia, whose value ($\approx 0.33 MR^2$, below $0.4 MR^2$ for a uniform sphere) shows a dense core.
- *Exercise.* **Hydrology (Will the Reservoir Hold?).** Integrating a storm hydrograph $Q(t) = Q_p \tfrac{t}{t_p} e^{1 - t/t_p}$ by parts to get the total runoff volume, $e Q_p t_p$.
- *Exercise.* **Iceland (Jökulhlaup Volume).** Eruptions under Vatnajökull melt ice into a subglacial lake that bursts out as a glacial outburst flood; integrate its hydrograph to get the volume released.

Numerical method: Quadrature
: **Lesson:** Convergence rates: halving the step cuts trapezoid error by 4 and Simpson error by 16. **In code:** Integrate the hydrograph by both rules and plot error against number of points.

Data
: [USGS water data](https://waterdata.usgs.gov/) stream gauges, for storm hydrographs.

Assessed by
: Compute the IME and the cross-sectional flux of one real Permian plume, and compare the two emission estimates.

(course-maths-m8)=
### 8 · Measurement and Error

**Theme:** Statistics I: Uncertainty, Regression and the First Inverse Problem · **Builds on:** [3](#course-maths-m3), [6](#course-maths-m6), [7](#course-maths-m7) · Inverse problems

Labels: [Statistics & Data Analysis](https://openstax.org/details/books/introductory-statistics-2e), [Optimisation & Inverse Problems](https://ocw.mit.edu/courses/18-065-matrix-methods-in-data-analysis-signal-processing-and-machine-learning-spring-2018/), [Numerical: Monte Carlo & Bootstrap](https://ocw.mit.edu/courses/18-330-introduction-to-numerical-analysis-spring-2012/).

:::{tip} In plain words
**Geoscience.** No measurement is perfect: tide gauges jump with every wave, lab instruments drift, wind speeds come from imperfect weather models. Science needs both an answer and an honest error bar, whether the question is how fast the sea is rising, how old a lava flow is, or how fast a well is leaking. Many noisy measurements together can reveal a small trend that no single one shows.

**Mathematical abstraction.** The tide gauge's readings scatter around a slow trend, and least squares finds the line $y = a + bt$ that makes the sum of squared residuals $\sum (y_i - a - b t_i)^2$ as small as possible; setting its derivatives to zero gives the slope $b$, the rate of sea-level rise, and the residual scatter gives its standard error. Each noisy reading is modelled as a draw from a Normal distribution with standard deviation $\sigma$, and averaging $N$ of them shrinks the error to $\sigma/\sqrt{N}$, which is why decades of jumpy readings reveal millimetres per year. For the leak rate, $Q = U_{\text{eff}} \mathrm{IME}/L$, error propagation (the Taylor series again) says relative errors add in quadrature, so the wind's uncertainty usually dominates. The same rule turns a 1% isotope-ratio error into the ± on a lava's age. Fitting $U_{\text{eff}}$ to controlled releases is the first inverse problem of the course: data = model × parameters + noise, solved for the parameters. Monte Carlo and the bootstrap check every formula by simulating or resampling the data thousands of times.
:::

**By the end you can:**

- Give any measurement an error bar and carry it through a formula.
- Fit a straight line by least squares and state the uncertainty on its slope.
- Frame a fit as an inverse problem: data = model × parameters + noise.

::::{exercise} How sure is the leak rate?
:label: course-maths-m8-c1
:nonumber:
*Running example · Permian Basin, stage 5 · Rate.* The plume's emission rate comes out at, say, 500 kg/h. But the wind speed comes from a weather model, the methane map is noisy, and the effective wind $U_{\text{eff}}$ was calibrated on controlled releases. Is it 500 ± 50 or 500 ± 400?
::::

::::{solution} course-maths-m8-c1
:class: dropdown
**Solution.** Calibrating $U_{\text{eff}}$ against measured wind by least squares on controlled-release experiments, then propagating each error through $Q = U_{\text{eff}} \mathrm{IME}/L$: relative errors add in quadrature, $(\sigma_Q/Q)^2 \approx (\sigma_U/U)^2 + (\sigma_{\mathrm{IME}}/\mathrm{IME})^2$. Wind is usually the biggest term.

**By computer.** Monte Carlo the rate with random wind and noise draws, and compare the spread with the formula.
::::

::::{exercise} Is the sea really rising?
:label: course-maths-m8-c2
:nonumber:
*Classic challenge.* A tide gauge suggests sea level is climbing about 3 mm a year. But tides, storms and waves make each reading jump by tens of centimetres. How can a 3 mm signal be real, and how sure can we be of it?
::::

::::{solution} course-maths-m8-c2
:class: dropdown
**Solution.** Minimising the sum of squared residuals $\sum_i (y_i - a - b t_i)^2$ by setting its derivatives to zero, which gives the slope $b = \tfrac{\sum (t_i - \bar t)(y_i - \bar y)}{\sum (t_i - \bar t)^2}$, then its standard error from the scatter of the residuals. Decades of data shrink the error on the rate well below the noise on any one reading.

**By computer.** Resample the record thousands of times (the bootstrap) and compare the spread of slopes with the formula.
::::

**Toolkit.**

Normal Distribution and Error Propagation
: Mean, standard deviation, areas under the bell curve, and $\sigma_f \approx |f'(x)| \sigma_x$ for a measurement passed through a formula.

Least Squares as an Inverse Problem
: Fitting a model to data by minimising squared residuals: the simplest case of inferring causes from effects.

Numerical: Monte Carlo and Bootstrap
: Checking error formulas by simulation, and estimating uncertainty by resampling the data.

**Problem bank.**

- *Worked example.* **Geochronology (How Old Is This Rock?).** Propagating a 1% isotope-ratio error into a radiometric age, $\sigma_t \approx \tfrac{\sigma_R}{\lambda(1 + R)}$ from $t = \tfrac{1}{\lambda}\ln(1 + R)$, and asking whether two lavas could be one eruption.
- *Exercise.* **Seismology (Revisiting the b-value).** Fitting the Gutenberg-Richter line of Module 3 properly, with an uncertainty on $b$.
- *Exercise.* **Hydrology (Rating Curves).** Fitting the power law $Q = a h^{c}$ between river stage and discharge as a straight line in log-log space.
- *Exercise.* **Iceland (Inflation at Svartsengi).** GNSS stations recorded the ground inflating between the Reykjanes eruptions; fit a line to one inflation phase and give the uplift rate with its uncertainty.

Numerical method: Monte Carlo and the bootstrap
: **Lesson:** When a formula is in doubt, simulate: thousands of random trials check any error estimate. **In code:** Write least squares by hand, check it with `np.polyfit(..., cov=True)`, then bootstrap the slope.

Data
: [PSMSL](https://psmsl.org/) tide-gauge records; [Nevada Geodetic Laboratory](http://geodesy.unr.edu/) GNSS time series.

Assessed by
: Give one real Permian plume's emission rate with an uncertainty, by error propagation and by Monte Carlo.

(course-maths-m9)=
### 9 · Cyclicity and Climate

**Theme:** Fourier Transforms · **Builds on:** [4](#course-maths-m4), [5](#course-maths-m5), [7](#course-maths-m7)

Labels: [Fourier Analysis & Signals](https://see.stanford.edu/Course/EE261), [Modular Arithmetic & Periodicity](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/), [Algorithms & Complexity](https://claude.ai/artifact/EXGawGw882oJEVJFxX2qC1), [Numerical: FFT](https://ocw.mit.edu/courses/18-330-introduction-to-numerical-analysis-spring-2012/).

:::{tip} In plain words
**Geoscience.** The Earth is full of rhythms: ice ages paced by Earth's orbit, tides driven by the Moon and Sun, seasons, eleven-year sunspot cycles in tree rings. Instruments add rhythms of their own, such as electrical hum in seismometers or stripes in satellite images. Separating the real cycles from each other and from the noise is a basic skill.

**Mathematical abstraction.** A climate record from an ocean core, a tide-gauge record or a row of satellite pixels is a signal, and the Fourier transform rewrites it as a sum of sine waves of different frequencies, each with its own strength. In that form the orbital cycles of 100, 41 and 23 thousand years become separate peaks, the lunar and solar tides become separate constituents, and a station's year becomes a mean plus an annual and a semi-annual wave. Each Fourier coefficient is an integral of the signal against a sine or cosine. For sampled data the discrete Fourier transform has indices that wrap around modulo $N$, and anything faster than the Nyquist frequency folds back into a false slow wave, the same aliasing as the satellite's daily visit. Detector stripes in a push-broom image are a few sharp peaks at fixed spatial frequencies, while a methane plume spreads across many; zeroing those peaks and transforming back removes the stripes and keeps the gas. The FFT does all this in about $N\log N$ steps, which is what makes it practical for whole images.
:::

**By the end you can:**

- Compute Fourier coefficients by integration.
- Turn a time series into a spectrum and read its peaks.
- Explain why the FFT is fast, and what sampling does to a spectrum.
- Expand a global field, such as gravity, in spherical harmonics.

::::{exercise} Stripes that look like plumes
:label: course-maths-m9-c1
:nonumber:
*Running example · Permian Basin, stage 4 · Satellite.* Imaging spectrometers build a scene line by line, and small differences between detector elements leave faint stripes along the flight direction. Some stripes look just like plumes. How do you remove them without removing the methane?
::::

::::{solution} course-maths-m9-c1
:class: dropdown
**Solution.** Taking the Fourier transform of the image across the track: stripes are a few narrow peaks at fixed spatial frequencies, while a plume spreads across many. Filtering out those peaks and transforming back removes the stripes and keeps the plume.

**By computer.** Destripe a scene with `np.fft.fft2` and a notch filter, and check the plume's IME before and after.
::::

::::{exercise} The pacemaker of the ice ages
:label: course-maths-m9-c2
:nonumber:
*Classic challenge.* For the last 800,000 years, ice ages have come and gone about every 100,000 years. Earth's orbit wobbles on cycles of about 23, 41 and 100 thousand years. In 1976, Hays, Imbrie and Shackleton made the case from a mud core off the ocean floor that the orbit sets the rhythm. How do you pull those cycles out of a noisy record?
::::

::::{solution} course-maths-m9-c2
:class: dropdown
**Solution.** Using the FFT to turn a long climate record into a spectrum and isolate the 100 kyr, 41 kyr, and 23 kyr orbital cycles. One honest twist: the 100 kyr cycle is the weakest in the orbital forcing yet the strongest in the climate, which is still debated.

**By computer.** Interpolate the unevenly sampled core onto a regular grid first, and see what that does to the peaks.
::::

**Toolkit.**

Fourier Series and Spherical Harmonics
: Decomposing periodic functions into sums of sines and cosines, with coefficients found by integration; on a sphere, spherical harmonics $Y_\ell^m$ play the same role for global fields.

Discrete Fourier Transform
: The same idea for sampled data, the Nyquist frequency, and leakage. Indices wrap around modulo $N$, so frequencies past Nyquist fold back.

Numerical: FFT and Windowing
: The Fast Fourier Transform costs $N \log N$ operations instead of $N^2$; windowing tames leakage.

**Problem bank.**

- *Worked example.* **Oceanography (Tidal Constituents).** Decomposing tide gauge records into their primary lunar ($M_2$) and solar ($S_2$) harmonics to predict future tides.
- *Exercise.* **Geodesy (Earth's Gravity Field).** Expanding the geoid in spherical harmonics, Fourier on a round Earth: low degrees give the planet's flattening, high degrees show mountain ranges and trenches.
- *Exercise.* **Iceland (A Year in Three Numbers).** Fitting annual and semi-annual harmonics to coastal Reykjavík and an inland station: how much does the ocean shrink the seasonal swing?
- *Exercise.* **Climate (El Niño with Wavelets).** Using wavelets, short waves localised in time, to see when the El Niño rhythm was strong or weak over the last century, which a single Fourier spectrum cannot show.

Numerical method: FFT
: **Lesson:** Algorithm cost matters: for a million samples, $N \log N$ is about 50,000 times less work than $N^2$. **In code:** Time a naive DFT against `np.fft` as $N$ doubles.

Data
: [LR04 benthic δ¹⁸O stack](https://lorraine-lisiecki.com/stack.html); [GHCN-Daily](https://www.ncei.noaa.gov/products/land-based-station/global-historical-climatology-network-daily) station temperatures.

Assessed by
: Recover the M2 and S2 tidal amplitudes from a month of tide-gauge data and predict the next week's tides.

(course-maths-m10)=
### 10 · Forces and Fields

**Theme:** Vectors, Gradient, Divergence and the Divergence Theorem · **Builds on:** [4](#course-maths-m4), [6](#course-maths-m6), [7](#course-maths-m7) · Conservation

Labels: [Multivariable & Vector Calculus](https://openstax.org/details/books/calculus-volume-3), [Numerical: Grid Operators](https://ocw.mit.edu/courses/18-330-introduction-to-numerical-analysis-spring-2012/).

:::{tip} In plain words
**Geoscience.** Winds blow, plates move and faults are pushed and squeezed: these all have a direction as well as a size. Whether a fault slips depends on how the push splits into a part that clamps it shut and a part that shears it. Over a whole oil field, the methane emitted inside a region must eventually flow out through its edges, so the wind and a methane map together reveal where the gas is coming from.

**Mathematical abstraction.** Wind, plate motion and the push on a fault are vectors. The dot product projects the traction on a fault onto its normal (the clamping stress $\sigma$) and the cross product gives plate velocities from an Euler pole, $\mathbf{v} = \boldsymbol{\omega}\times\mathbf{r}$. Whether a fault slips compares those components in $\tau > C + (\sigma - p)\tan\phi$, and raising the pore pressure $p$ lowers the clamping term, which is how injected water unlocks Oklahoma's faults. Partial derivatives give the gradient $\nabla V$ of the electrical potential around an electrode, the direction current flows. The divergence of the methane flux, $\nabla\cdot(\Omega\mathbf{u})$, measures how much more gas leaves each point than arrives, and the divergence theorem, $\oint (\Omega\mathbf{u})\cdot d\mathbf{A} = \int \nabla\cdot(\Omega\mathbf{u}) dV$, turns that into bookkeeping: the total flowing out of any box over the Permian equals the total emitted inside it. That is the divergence method for mapping emissions, and the same theorem underlies every conservation law in the course.
:::

**By the end you can:**

- Resolve a force into components with dot products, and use cross products for rotation.
- Take partial derivatives, the gradient of a potential, and the divergence of a flux.
- Use the divergence theorem: what flows out through a surface equals the total of the sources inside.

::::{exercise} Emissions from a box
:label: course-maths-m10-c1
:nonumber:
*Running example · Permian Basin, stage 3 · Air.* Over the whole Permian, individual plumes blur into a broad methane haze. Can you still tell where it is coming from, and how much, from a daily methane map and the wind?
::::

::::{solution} course-maths-m10-c1
:class: dropdown
**Solution.** Using the divergence theorem: whatever methane is emitted inside a region must flow out through its boundary, so the emission map is the divergence of the methane flux, $E \approx \nabla\cdot(\Omega \mathbf{u})$ (plus a small loss term). This is the divergence method used on TROPOMI data.

**By computer.** Compute $\nabla\cdot(\Omega\mathbf{u})$ on the grid by finite differences and sum it over sub-basins.
::::

::::{exercise} Earthquakes made by pumping water
:label: course-maths-m10-c2
:nonumber:
*Classic challenge.* In the 2010s Oklahoma went from a few felt quakes a year to hundreds, including a magnitude 5.8 in 2016. The cause was waste water injected deep underground, which added no tectonic force at all. How can water make a locked fault slip?
::::

::::{solution} course-maths-m10-c2
:class: dropdown
**Solution.** Projecting the traction vector onto the fault normal and the fault plane, then testing whether shear stress $\tau$ exceeds the frictional resistance $C + (\sigma - p)\tan\phi$. Raising the pore-water pressure $p$ cuts the clamping stress, and the fault slips.

**By computer.** Sweep fault orientations with `np.dot` and map which ones fail as $p$ rises.
::::

**Toolkit.**

Vector Algebra
: Dot products (projections) and cross products (orthogonal vectors).

Gradient, Divergence and the Divergence Theorem
: Partial derivatives; $\nabla$ for steepest change; $\nabla\cdot$ for net outflow; and $\oint \mathbf{F}\cdot d\mathbf{A} = \int \nabla\cdot\mathbf{F} dV$, the basis of every conservation law.

Numerical: Grid Operators
: Gradient and divergence as finite differences on a grid.

**Problem bank.**

- *Worked example.* **Tectonics (Triple Junctions).** Using vector addition, $\mathbf{v}_A + \mathbf{v}_B + \mathbf{v}_C = \mathbf{0}$, to determine the stability and migration of points where three tectonic plates meet.
- *Exercise.* **Geophysics (Finding Copper You Can't See).** Taking $\mathbf{E} = -\nabla V$ of the potential $V = \rho I/(2\pi r)$ around a current electrode to map current flow and find a buried conductive ore body.
- *Exercise.* **Hydrology (Catchment Water Budget).** Using the divergence theorem to turn rain, evaporation and storage inside a catchment into the flow out through its boundary.
- *Exercise.* **Iceland (A Rift Pulling Apart).** Using GNSS velocities from both sides of the ridge between the North American and Eurasian plates to measure how fast Iceland is widening.

Numerical method: Grid operators
: **Lesson:** Grid spacing sets what you can resolve: features smaller than two cells are invisible. **In code:** Check the divergence theorem numerically on a box: sum $\nabla\cdot\mathbf{F}$ inside and the flux through the faces.

Data
: [Nevada Geodetic Laboratory](http://geodesy.unr.edu/) GNSS velocities; [USGS catalogue](https://earthquake.usgs.gov/earthquakes/search/) for Oklahoma.

Assessed by
: Compute the strain rate across Iceland's rift from gridded GNSS velocities, and verify the divergence theorem on your grid.

(course-maths-m11)=
### 11 · Systems and Vibrations

**Theme:** Matrix Algebra, Conditioning and Regularisation · **Builds on:** [2](#course-maths-m2), [3](#course-maths-m3), [4](#course-maths-m4), [5](#course-maths-m5), [6](#course-maths-m6), [8](#course-maths-m8), [10](#course-maths-m10) · Inverse problems

Labels: [Matrices & Linear Algebra](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/), [Optimisation & Inverse Problems](https://ocw.mit.edu/courses/18-065-matrix-methods-in-data-analysis-signal-processing-and-machine-learning-spring-2018/), [Numerical: Elimination & Conditioning](https://ocw.mit.edu/courses/18-330-introduction-to-numerical-analysis-spring-2012/).

:::{tip} In plain words
**Geoscience.** Buildings sway at their own natural rhythms, and an earthquake that shakes at the same rhythm is the most dangerous. A river's chemistry is a blend of its tributaries, and unmixing it tells you who is polluting. A satellite image's background of soil, roads and plants must be described statistically before a faint methane plume can be picked out of it, and some of these problems are so sensitive that small errors swing the answer wildly.

**Mathematical abstraction.** A coupled building, or a stack of lithospheric blocks, obeys Newton's law for every floor at once, which packs into the matrix equation $M\ddot{\mathbf{x}} = -K\mathbf{x}$. Trying a motion $\mathbf{a}e^{i\omega t}$ turns it into $|K - \omega^2 M| = 0$, an eigenvalue problem: the eigenvalues are the natural frequencies and the eigenvectors are the shapes of the sway, which is why the lake-bed shaking in Mexico City picked out buildings of one height. Unmixing a river is a linear system $A\mathbf{x} = \mathbf{b}$: one row per chemical tracer, one unknown per tributary, solved by Gaussian elimination. In the matched filter, the covariance matrix $\Sigma$ describes how the desert background's wavelengths vary together, and $\Sigma^{-1}$ whitens that background so a faint methane signature stands out. When two tributaries have similar chemistry, or neighbouring wavelengths are nearly identical, the matrix is ill-conditioned: its condition number is huge and tiny errors swing the answer. Regularisation adds a small penalty that keeps the solution sensible, and the eigenvectors of $\Sigma$ show the main kinds of background.
:::

**By the end you can:**

- Write a physical problem as $A\mathbf{x} = \mathbf{b}$ and solve it.
- Find eigenvalues and eigenvectors and say what they mean physically.
- Spot an ill-conditioned problem and stabilise it with regularisation.
- Find the main patterns in a dataset with EOFs (principal components).

::::{exercise} Finding faint plumes in a busy scene
:label: course-maths-m11-c1
:nonumber:
*Running example · Permian Basin, stage 4 · Satellite.* Desert soil, roads and well pads all reflect sunlight differently, and that variety can hide a weak plume. How do you pull a faint methane signal out of every pixel when the background keeps changing?
::::

::::{solution} course-maths-m11-c1
:class: dropdown
**Solution.** Using a matched filter: estimate the mean $\boldsymbol{\mu}$ and covariance $\Sigma$ of background spectra, then score each pixel by $\alpha = \tfrac{(\mathbf{x} - \boldsymbol{\mu})^\top \Sigma^{-1}\mathbf{t}}{\mathbf{t}^\top \Sigma^{-1}\mathbf{t}}$, where $\mathbf{t}$ is methane's spectral signature. Neighbouring wavelengths are strongly correlated, so $\Sigma$ is ill-conditioned; shrinking it toward a diagonal matrix (regularisation) steadies the inverse. The eigenvectors of $\Sigma$ are the background's EOFs, its main patterns.

**By computer.** Build $\Sigma$ from a real scene, report its condition number, and compare filter maps with and without regularisation.
::::

::::{exercise} Why the earthquake picked its buildings
:label: course-maths-m11-c2
:nonumber:
*Classic challenge.* In the 1985 Mexico City earthquake, many mid-rise buildings collapsed while low and tall ones nearby survived. The soft old lake bed shook at one particular rhythm. Why did that doom buildings of one height?
::::

::::{solution} course-maths-m11-c2
:class: dropdown
**Solution.** Substituting a trial motion $\mathbf{x} = \mathbf{a} e^{i\omega t}$ into Newton's law for the coupled floors, which turns it into the determinant equation $|K - \omega^2 M| = 0$ for the natural frequencies $\omega$. A building whose natural frequency matches the shaking resonates and takes the worst of it.

**By computer.** Find the modes of a 10-storey building with power iteration and with `np.linalg.eigh`.
::::

**Toolkit.**

Matrices and Linear Systems
: Writing and solving $A\mathbf{x} = \mathbf{b}$; rotation matrices for changing coordinate frames.

Eigenvalues, EOFs and Regularisation
: Characteristic roots (resonant frequencies); EOFs, the eigenvectors of a covariance matrix, as a basis learned from the data itself; the condition number; and Tikhonov regularisation for problems with too little information.

Numerical: Elimination and Conditioning
: Gaussian elimination, power iteration for the largest eigenvalue, and why some systems amplify errors.

**Problem bank.**

- *Worked example.* **Structural Geology (Stress Tensor).** Diagonalizing the $3 \times 3$ stress matrix to find the eigenvalues, which correspond to the principal stresses $\sigma_1, \sigma_2, \sigma_3$.
- *Exercise.* **Seismology (Travel-Time Tomography).** Writing each ray's travel time as path length × slowness summed over grid cells, $G\mathbf{s} = \mathbf{t}$, and regularising it because most cells are crossed by few rays.
- *Exercise.* **Iceland (Unmixing a Glacial River).** A glacial river is fed by meltwater, geothermal springs and rain: solve $A\mathbf{x} = \mathbf{b}$ with three tracers for each source's share, and see how it changes between summer and winter.
- *Exercise.* **Satellite Attitude (Quaternions).** Representing a satellite's orientation with quaternions, four-number cousins of complex numbers that rotate 3-D vectors smoothly and never lock up, unlike three successive angle rotations.

Numerical method: Elimination and conditioning
: **Lesson:** The condition number tells you how many digits of your answer you can trust. **In code:** Compute the condition number of a mixing matrix as two end-members become more alike.

Data
: [CESMD](https://www.strongmotioncenter.org/) strong-motion records of earthquake shaking.

Assessed by
: Run a regularised matched filter on a real scene, report the condition number of $\Sigma$, and show how regularisation changes the detections.

(course-maths-m12)=
### 12 · Networks, Grids and Meshes

**Theme:** Discrete Mathematics: Graphs, Grids and Meshes · **Builds on:** [3](#course-maths-m3), [10](#course-maths-m10), [11](#course-maths-m11) · Conservation

Labels: [Networks & Graphs](https://networksciencebook.com/), [Matrices & Linear Algebra](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/), [Sets & Boolean Logic](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/), [Algorithms & Complexity](https://claude.ai/artifact/EXGawGw882oJEVJFxX2qC1), [Numerical: Graph Search & Meshing](https://ocw.mit.edu/courses/18-330-introduction-to-numerical-analysis-spring-2012/).

:::{tip} In plain words
**Geoscience.** Rain runs downhill into streams that join into rivers; pipelines connect wells to compressors; fractures cross to form paths through rock. Deciding where a raindrop ends up, whether stored CO₂ has an escape route, or which facility a plume came from are all questions about connections. Scattered rain gauges or facilities also need a fair way to split a map into the areas each one represents.

**Mathematical abstraction.** A landscape becomes a graph when each cell of the elevation model is a node with an arrow to its steepest downhill neighbour; those arrows form a directed tree, every raindrop follows its branch to the outlet, and counting the nodes upstream of each cell gives the flow that collects there. Strahler order numbers the branches, and Horton's law says stream counts fall as a geometric sequence with order. Pipelines and facilities form another graph, and the plume mask is a third: neighbouring above-background pixels are joined by edges, and the connected components of that graph are the separate plumes. Breadth-first search finds everything reachable from a node, which answers whether stored CO₂ has a fracture path to the surface; percolation theory explains why that answer flips sharply as fracture density rises. Voronoi cells assign every point of the map to its nearest facility (or rain gauge), which is how a plume's origin is attributed, and Delaunay triangles turn scattered points into a mesh for later calculations.
:::

**By the end you can:**

- Represent a network as a graph and as its adjacency matrix.
- Route flow across a gridded landscape and measure a river network's structure.
- Build a Delaunay mesh and Voronoi cells from scattered points, and test whether a network connects.

::::{exercise} Which facility is leaking?
:label: course-maths-m12-c1
:nonumber:
*Running example · Permian Basin, stage 2 · Leak.* A plume appears over a patch of the Permian crowded with well pads, compressor stations and pipelines. Which one is the source, and is the plume one connected blob or several?
::::

::::{solution} course-maths-m12-c1
:class: dropdown
**Solution.** Treating the plume mask as a graph of neighbouring pixels and finding its connected components; tracing the plume's axis upwind to its origin; and assigning that origin to the nearest facility using Voronoi cells around all facilities. Facilities and pipelines form a network, so a leak can also be traced along the pipes.

**By computer.** Label plume pixels with a connected-components search, and build facility Voronoi cells with `scipy.spatial`.
::::

::::{exercise} Where does the rain go?
:label: course-maths-m12-c2
:nonumber:
*Classic challenge.* A storm hits a mountain range. Which valley does each raindrop end up in, and which river will carry the flood?
::::

::::{solution} course-maths-m12-c2
:class: dropdown
**Solution.** Treating each cell of a digital elevation model as a node that points to its steepest downhill neighbour (the D8 rule). The arrows form a directed tree; counting the cells upstream of each node gives flow accumulation, and the tree's branching gives each stream its Strahler order.

**By computer.** Run D8 on a real elevation tile with NumPy and draw the river network that falls out.
::::

**Toolkit.**

Graphs and Networks
: Nodes, edges, directed trees, adjacency matrices, connectivity, shortest paths, and Euler's formula $V - E + F = 2$. Set operations match plumes to facilities and find what two lists share.

Grids and Meshes
: Regular grids and neighbour stencils; Delaunay triangulation and Voronoi cells for scattered data.

Numerical: Graph Search and Meshing
: Breadth-first search, Dijkstra's shortest-path algorithm, and Delaunay triangulation, with their costs.

**Problem bank.**

- *Worked example.* **Hydrology (Thiessen Polygons).** Using Voronoi cells around scattered rain gauges to share their readings across a catchment.
- *Exercise.* **Geomorphology (Horton's Laws).** Showing that the number of streams falls geometrically with Strahler order, a geometric sequence from Module 3 hiding in a river network.
- *Exercise.* **Carbon Storage (Can the CO₂ Leak Out?).** Treating fractures as edges and intersections as nodes, and searching for a connected path from reservoir to surface; random networks show a sharp percolation threshold.
- *Exercise.* **Iceland (Where a Jökulhlaup Goes).** Routing flow over a DEM of Vatnajökull's outlet glaciers to find which river a glacial outburst flood would follow to the sea.

Numerical method: Graph search and meshing
: **Lesson:** Algorithm cost: a breadth-first search visits each node once, so it scales with the size of the network. **In code:** Build a Delaunay mesh and Voronoi cells with `scipy.spatial`; write breadth-first search yourself.

Data
: [HydroSHEDS](https://www.hydrosheds.org/) river networks; [OpenTopography](https://opentopography.org/) elevation models.

Assessed by
: Attribute three real Permian plumes to facilities, and say how confident each attribution is.

(course-maths-m13)=
### 13 · Dynamic Processes

**Theme:** Ordinary Differential Equations (ODEs) · **Builds on:** [3](#course-maths-m3), [5](#course-maths-m5), [6](#course-maths-m6), [7](#course-maths-m7), [11](#course-maths-m11) · Conservation

Labels: [Ordinary Differential Equations](https://ocw.mit.edu/courses/18-03-differential-equations-spring-2010/), [Recurrences & Discrete Dynamics](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/), [Numerical: Time-Stepping](https://ocw.mit.edu/courses/18-330-introduction-to-numerical-analysis-spring-2012/).

:::{tip} In plain words
**Geoscience.** Land slowly rebounds after an ice sheet melts; temperature lags behind rising greenhouse forcing; lava cools; a leaky valve switches on and off. In each case the rate of change right now depends on the current state. Some systems, like the weather, are so sensitive to their starting point that tiny differences grow until prediction becomes impossible after a couple of weeks.

**Mathematical abstraction.** Isostatic rebound is an ordinary differential equation: the land's rate of rise is proportional to how far it still is from balance, $dh/dt = (h_0 - h)/\tau$, and separating variables gives the exponential approach $h(t) = h_0(1 - e^{-t/\tau})$. The flickering leak is the same mathematics in probability form: if a source switches on at rate $k_{\text{on}}$ and off at rate $k_{\text{off}}$, the chance $p$ that it is on obeys $dp/dt = k_{\text{on}}(1 - p) - k_{\text{off}} p$, and its steady state $\pi = k_{\text{on}}/(k_{\text{on}} + k_{\text{off}})$ is the persistence, the fraction of time the leak is actually emitting. Climate response adds a forcing term, $C dT/dt = F(t) - \lambda T$, which an integrating factor solves to show warming lagging by $C/\lambda$. When the equations have no formula, as for radiating lava or a ray through layered rock, Euler's method (a recurrence) and Runge-Kutta step the solution forward, with a step size small enough to stay stable. The Lorenz equations show chaos: two nearly identical starts separate exponentially, which is the mathematics behind the two-week weather limit.
:::

**By the end you can:**

- Write a rate-of-change law as an ODE and solve first-order ODEs by separation and integrating factors.
- Step any ODE forward with Euler and Runge-Kutta, and recognise instability and stiffness.
- Explain chaos: why tiny differences in a starting state grow until a forecast fails.

::::{exercise} On, off, on: a leak's rhythm
:label: course-maths-m13-c1
:nonumber:
*Running example · Permian Basin, stage 2 · Leak.* Some Permian sources leak steadily; others switch on and off as valves stick, tanks fill and crews fix things. How do you describe a source that flickers, and what fraction of the time is it actually leaking?
::::

::::{solution} course-maths-m13-c1
:class: dropdown
**Solution.** Modelling the source as a two-state process that switches on at rate $k_{\text{on}}$ and off at rate $k_{\text{off}}$. The chance it is on obeys $\tfrac{dp}{dt} = k_{\text{on}}(1 - p) - k_{\text{off}} p$, solved with an integrating factor: $p$ relaxes exponentially to the persistence $\pi = \tfrac{k_{\text{on}}}{k_{\text{on}} + k_{\text{off}}}$ with timescale $1/(k_{\text{on}} + k_{\text{off}})$.

**By computer.** Simulate many flickering sources, step the ODE with Euler and RK4, and compare both with the exact solution.
::::

::::{exercise} Scandinavia is still rising
:label: course-maths-m13-c2
:nonumber:
*Classic challenge.* The ice sheet melted more than 10,000 years ago, but parts of Sweden and Finland are still rising by up to about a centimetre a year. Harbours become fields. How much uplift is left, and when will it stop?
::::

::::{solution} course-maths-m13-c2
:class: dropdown
**Solution.** Separating variables in the relaxation equation $\tfrac{dh}{dt} = \tfrac{h_0 - h}{\tau}$ to find the exponential uplift path $h(t) = h_0\left(1 - e^{-t/\tau}\right)$. One time constant is a first model; the real curve needs more than one.

**By computer.** Step the same ODE with Euler and with RK4 and compare with the exact curve.
::::

**Toolkit.**

ODEs and Separation of Variables
: Equations relating functions to their derivatives, solved by separating and integrating.

Integrating Factors
: Techniques for solving first-order linear equations with a forcing term.

Numerical: Time-Stepping
: Euler's method (which is just a recurrence, as in Module 3), fourth-order Runge-Kutta, stability and stiffness.

**Problem bank.**

- *Worked example.* **Volcanology (When Can You Walk on Lava?).** A new lava flow is about 1,100 °C and radiates heat ($\propto T^4$), so step the cooling ODE with Runge-Kutta; then add water cooling, as Heimaey's residents did in 1973 to save their harbour.
- *Exercise.* **Seismology (Ray Tracing).** Stepping a seismic ray through a velocity model by solving the ray equations as ODEs.
- *Exercise.* **Weather (Chaos and the Forecast Limit).** Running the Lorenz equations from two almost identical starts to see why weather forecasts lose skill after about two weeks.
- *Exercise.* **Climate (Warming in the Pipeline).** Solving $C\tfrac{dT}{dt} = F(t) - \lambda T$ for a ramp in forcing with an integrating factor, showing warming lags equilibrium by $C/\lambda$.

Numerical method: Euler and Runge-Kutta
: **Lesson:** Stability: too big a step makes a correct method blow up, and stiff problems force tiny steps. **In code:** Plot error against step size for Euler and RK4 on log-log axes, and find where Euler goes unstable.

Data
: [Nevada Geodetic Laboratory](http://geodesy.unr.edu/) GNSS uplift; [NOAA methane record](https://gml.noaa.gov/ccgg/trends_ch4/).

Assessed by
: Fit switching rates to a simulated flickering source and recover its persistence, by formula and by RK4.

(course-maths-m14)=
### 14 · Heat and Diffusion

**Theme:** Partial Differential Equations (PDEs) · **Builds on:** [5](#course-maths-m5), [6](#course-maths-m6), [7](#course-maths-m7), [10](#course-maths-m10), [12](#course-maths-m12), [13](#course-maths-m13) · Conservation

Labels: [Partial Differential Equations](https://ocw.mit.edu/courses/18-303-linear-partial-differential-equations-fall-2006/), [Numerical: Finite-Difference Solvers](https://ocw.mit.edu/courses/18-330-introduction-to-numerical-analysis-spring-2012/).

:::{tip} In plain words
**Geoscience.** Heat creeps down into cooling ocean plates, which is why the seafloor deepens with age. Pollutants spread through groundwater while the flow carries them along. A methane plume drifts downwind and widens as turbulence mixes it sideways. All of these involve change in both space and time, and all come from the simple fact that heat or mass is conserved.

**Mathematical abstraction.** The methane plume obeys a partial differential equation because its concentration changes in both space and time. Conservation of mass, written with the divergence theorem, gives the advection-diffusion equation $\partial\Omega/\partial t + \mathbf{u}\cdot\nabla\Omega = D\nabla^2\Omega$ plus a source: the wind term carries the gas downwind and the diffusion term spreads it sideways. For steady wind its solution is a Gaussian across the plume whose width grows as $\sqrt{x}$, so the plume's shape encodes its emission rate. Heat in a cooling ocean plate obeys the diffusion part alone, $\partial T/\partial t = \kappa \partial^2 T/\partial z^2$; the similarity variable $z/2\sqrt{\kappa t}$ collapses it to an ODE whose solution is the error function, and integrating that profile shows seafloor depth growing as $\sqrt{t}$. The Péclet number $uL/D$ compares the advection and diffusion terms and the Rayleigh number decides when mantle convection begins. On a computer, finite differences turn the PDE into updates on a grid, and the CFL limit, $\Delta t \le \Delta z^2/2\kappa$, is the condition for the solution not to explode.
:::

**By the end you can:**

- Derive the heat equation from conservation of energy, using the divergence theorem of Module 10.
- Use a similarity variable to reach the error-function solution.
- Use dimensionless numbers (Péclet, Rayleigh) to decide which process wins.

::::{exercise} The shape of a plume
:label: course-maths-m14-c1
:nonumber:
*Running example · Permian Basin, stage 3 · Air.* Why is a methane plume long and thin on a windy day and a fat puff on a calm one? And can its shape tell you the emission rate, even when you can't see the source?
::::

::::{solution} course-maths-m14-c1
:class: dropdown
**Solution.** Writing methane conservation with the divergence theorem gives the advection-diffusion equation. For steady wind $u$ and cross-wind mixing $D$, the column downwind of a source is $$\Omega(x,y) = \frac{Q}{u\sqrt{4\pi D x/u}}\exp\!\left(-\frac{u y^2}{4Dx}\right),$$ a Gaussian that widens as $\sqrt{x}$. The Péclet number $uL/D$ says whether wind or mixing wins.

**By computer.** Solve the 2-D advection-diffusion equation on a grid, check it against the Gaussian, and fit $Q$ to a real plume.
::::

::::{exercise} How thick is a tectonic plate?
:label: course-maths-m14-c2
:nonumber:
*Classic challenge.* Plates are born hot and thin at mid-ocean ridges. 100 million years later they're about 100 km thick, cold and heavy enough to sink back into the mantle. How does the cold front creep down into the plate?
::::

::::{solution} course-maths-m14-c2
:class: dropdown
**Solution.** Deriving the error-function solution $$T(z,t) = T_s + (T_m - T_s) \operatorname{erf}\!\left(\frac{z}{2\sqrt{\kappa t}}\right)$$ to predict the temperature at any depth and time; the plate thickens as $\sqrt{\kappa t}$.

**By computer.** Solve the same problem with an explicit finite-difference scheme and check it against erf.
::::

**Toolkit.**

PDEs and Dimensionless Numbers
: Equations in time and space; the similarity variable that reduces some to ODEs; Péclet and Rayleigh numbers that compare competing processes.

Heat Equation
: The parabolic PDE $$\frac{\partial T}{\partial t} = \kappa \frac{\partial^2 T}{\partial z^2}$$ derived from energy conservation.

Numerical: Finite-Difference Solvers
: Explicit and implicit schemes on a grid or mesh, and the CFL limit on the time step.

**Problem bank.**

- *Worked example.* **Permafrost (Ground Temperature).** Solving the heat equation with a periodic surface temperature to show the annual cycle shrinks as $e^{-z/d}$ and lags with depth.
- *Exercise.* **Marine Geophysics (The Sinking Seafloor).** Integrating the thermal contraction of the cooling plate over depth to show seafloor depth grows as $\sqrt{\text{age}}$.
- *Exercise.* **Iceland (The Grindavík Dike).** In November 2023 a magma-filled dike cut beneath Grindavík, which was evacuated; use the erf solution to estimate how fast the rock around it heats, and for how long.
- *Exercise.* **Geodynamics (Mantle Convection).** Using the Rayleigh number to decide when a heated layer starts to convect, then simulating rising plumes on a grid.

Numerical method: Finite-difference solvers
: **Lesson:** The CFL limit: an explicit scheme blows up if the time step exceeds $\Delta z^2 / 2\kappa$. **In code:** Write an explicit heat solver; push the time step past the limit and watch it explode; then try an implicit scheme.

Data
: [EarthByte](https://www.earthbyte.org/) seafloor age grids with [GEBCO](https://www.gebco.net/) bathymetry.

Assessed by
: Write a finite-difference solver for lithosphere cooling, check it against erf, find the largest stable time step, and predict seafloor depth against age.

(course-maths-m15)=
### 15 · Randomness, Hazard and Space

**Theme:** Statistics II: Random Processes, Bayes and Spatial Statistics · **Builds on:** [3](#course-maths-m3), [7](#course-maths-m7), [8](#course-maths-m8), [11](#course-maths-m11), [12](#course-maths-m12), [14](#course-maths-m14) · Inverse problems

Labels: [Probability](https://openstax.org/details/books/introductory-statistics-2e), [Statistics & Data Analysis](https://openstax.org/details/books/introductory-statistics-2e), [Recurrences & Discrete Dynamics](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/), [Numerical: Simulation](https://ocw.mit.edu/courses/18-330-introduction-to-numerical-analysis-spring-2012/).

:::{tip} In plain words
**Geoscience.** Earthquakes, eruptions, floods and leaks arrive at irregular times, and the useful questions are about odds: how likely in the next 30 years, how big is the 100-year flood, how much does a basin really leak when satellites only catch some events. Nearby places tend to be alike, so you can fill gaps between drill holes or stations, and new evidence, such as a seismic swarm, should change your forecast.

**Mathematical abstraction.** Leak events in the Permian are modelled as a Poisson process: they arrive at random times with an average rate $\lambda$, the waiting time between them is exponential, and the process has no memory, which is also why a fault is never mathematically 'overdue'. Each event carries a mark, its emission rate and duration, making a marked point process. The satellite keeps each event with a detection probability that depends on its rate, so what we observe is a thinned process; dividing by that probability corrects for the leaks we missed, and the annual total becomes $\lambda \mathbb{E}[\text{rate} \times \text{duration}]$. Bayes' theorem, $P(A \mid B) = P(B \mid A)P(A)/P(B)$, updates the chance that a source is still leaking after a pass with no detection, just as it updates eruption odds when a swarm starts. Many independent random steps add up to diffusion, $\langle x^2\rangle = 2Dt$, linking chance to Module 14's plumes. Extreme-value distributions describe the largest flood in a period, and the variogram measures how similarity fades with distance, which is what kriging uses to fill gaps between drill holes.
:::

**By the end you can:**

- Model random events in time with the Poisson process and know when it fails.
- Update a probability with new evidence using Bayes' theorem.
- Connect random motion to diffusion, and describe spatial correlation with a variogram.

::::{exercise} How much does the Permian leak in a year?
:label: course-maths-m15-c1
:nonumber:
*Running example · Permian Basin, stage 6 · Inventory.* Satellites catch some leaks and miss others: small ones, short ones, ones that were off at overpass time. From an incomplete record of detections, how much methane does the basin really emit in a year, and how sure can we be?
::::

::::{solution} course-maths-m15-c1
:class: dropdown
**Solution.** Modelling emissions as a marked point process: leak events arrive as a Poisson process with rate $\lambda$, each carrying a mark (its rate and duration). The satellite keeps each event with a detection probability that rises with its rate, so the record is a thinned version of the truth. Dividing by that probability corrects for missed leaks; the annual total is $\lambda \mathbb{E}[\text{rate} \times \text{duration}]$. Bayes answers "is it still leaking even though we didn't see it?"

**By computer.** Simulate a basin of flickering sources, thin it with a detection model, and recover the true total from the thinned record.
::::

::::{exercise} Is the fault "overdue"?
:label: course-maths-m15-c2
:nonumber:
*Classic challenge.* A fault has produced a large earthquake about every 150 years on average. The last one was 120 years ago. What are the odds of one in the next 30 years, and does "overdue" mean anything?
::::

::::{solution} course-maths-m15-c2
:class: dropdown
**Solution.** Treating quakes as a Poisson process with rate $\lambda = 1/150$ per year, so $P = 1 - e^{-\lambda t} \approx 18\%$ for $t = 30$. The Poisson process has no memory, so under this model "overdue" means nothing. Models that build up stress over time give a higher number, and comparing the two is the point.

**By computer.** Simulate 100,000 fault histories under each model and compare the odds.
::::

**Toolkit.**

Probability Distributions and Bayes' Theorem
: Poisson and exponential waiting times, memorylessness, extreme values, and $P(A \mid B) = \tfrac{P(B \mid A) P(A)}{P(B)}$ for updating beliefs.

Random Processes and Spatial Statistics
: Random walks, cellular automata, correlation, covariance, and the variogram that measures how similarity fades with distance.

Numerical: Simulation
: Monte Carlo, random-walk particles, and cellular automata on a grid.

**Problem bank.**

- *Worked example.* **Hydrology (Flood Frequency).** Fitting Gumbel or Log-Pearson distributions to historical river discharge data to predict the magnitude of the "100-year flood."
- *Exercise.* **Iceland (Forecasting Reykjanes Eruptions).** Reykjanes has erupted repeatedly since 2021 after about 800 quiet years. Treat eruptions as a Poisson process, update the odds with Bayes when a new swarm starts, and ask why the Poisson assumption might fail.
- *Exercise.* **Geostatistics (Kriging and Radial Basis Functions).** Interpolating gold grades or porosity between distant drill holes with kriging, which uses a variogram, and comparing it with radial basis functions, smooth bumps centred on each hole.
- *Exercise.* **Self-Organised Criticality (Sandpiles).** A few toppling rules on a grid produce avalanches whose sizes follow a power law, just like Gutenberg-Richter in Module 3.

Numerical method: Simulation
: **Lesson:** Simulation checks theory: when you can't trust a formula, run the experiment ten thousand times. **In code:** Run a sandpile on a 100 × 100 grid and plot avalanche sizes on log-log axes.

Data
: [UNEP Eye on Methane (MARS)](https://methanedata.unep.org) detection records; [USGS water data](https://waterdata.usgs.gov/) annual peak flows; [USGS earthquake catalogue](https://earthquake.usgs.gov/earthquakes/search/).

Assessed by
: Estimate one sub-basin's annual methane emissions from a thinned detection record, with uncertainty, and compare with a published top-down estimate.

(course-maths-capstone)=
## Capstone: The Permian's methane budget, from one plume to one number

Builds on: every module · Strands: inverse problems, conservation

The running example ends where real monitoring ends: from raw satellite light over one Permian sub-basin to an annual methane total with an error bar, checked against an independent estimate. Every step is one students have already taken.

This course's row in the methane {term}`campaign` gives the same capstone phase by phase: the maths each of the six phases stands on, from Beer–Lambert in the first look to Poisson processes in the persistence analysis.

::::{exercise} The Permian's methane budget, from one plume to one number
:label: course-maths-capstone-project
:nonumber:
1. **Retrieve.** Turn the dimming of sunlight into extra methane per pixel with a linearised, regularised retrieval. (Modules [3](#course-maths-m3), [4](#course-maths-m4), [6](#course-maths-m6), [11](#course-maths-m11))
2. **Detect.** Destripe the scene, run the matched filter, and keep connected plume pixels. (Modules [9](#course-maths-m9), [11](#course-maths-m11), [12](#course-maths-m12))
3. **Attribute.** Trace each plume upwind to a facility. (Module [12](#course-maths-m12))
4. **Quantify.** Integrate each plume's mass and convert it to an emission rate with an uncertainty. (Modules [1](#course-maths-m1), [7](#course-maths-m7), [8](#course-maths-m8))
5. **Check the physics.** Compare plume shapes with advection-diffusion, and the basin-wide flux with the divergence method. (Modules [10](#course-maths-m10), [14](#course-maths-m14))
6. **Correct for what was missed.** Estimate each source's persistence and thin the record with a detection model. (Modules [3](#course-maths-m3), [13](#course-maths-m13), [15](#course-maths-m15))
7. **Add it up.** Combine everything into an annual sub-basin total with uncertainty, and compare with a published satellite inversion. (Modules [8](#course-maths-m8), [15](#course-maths-m15))

**Assessed by** a full report, plus a one-page memo for the operator who must fix the biggest leaks (all modules).
::::

Data: [UNEP Eye on Methane (MARS)](https://methanedata.unep.org), [Carbon Mapper](https://data.carbonmapper.org/), [NASA EMIT](https://earth.jpl.nasa.gov/emit/) and [Copernicus Sentinel-5P (TROPOMI)](https://sentinels.copernicus.eu/).

:::{admonition} Sources and status
:class: dropdown
From the artifact "Maths for Earth Scientists" ("Introductory Mathematics for Earth Scientists"), draft of 5 December 2026, converted on 8 December 2026.
Every section, module, challenge and problem of the artifact is here, in the artifact's order, with its wording.
Changed in conversion: the module chips became the "Labels" line and links; the stage track of each running-example challenge became its subtitle; the challenges became exercises with their solutions folded; the running-example scene became an SVG file with its own light and dark colours.
Not linked, because their pages are not on this site yet: Problem Bank, methane campaign.
:::
