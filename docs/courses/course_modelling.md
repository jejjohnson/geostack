---
title: "Mathematical modelling: from a question to a model you can defend"
subtitle: "GeoStack · course 5 of 13 · 5 December 2026"
short_title: "5 · Mathematical modelling"
description: "The course form of the GeoStack modelling-cycle lens. Two cycles run through it. The modelling cycle says how a model gets better: compare it with data, decide whether the misfit is noise or structure, then estimate with the model fixed (the inner loop) or change the model (the outer loop), one rung of a hypothesis ladder at a time. The six-step cycle says how a trusted method gets fast without getting wrong: a simple model, an oracle, an emulator, inference with the emulator, amortized inference, and an improve step that scores every change against the step it replaces. The other theory courses say what a model is made of (operators), how it is solved (numerical methods) and how it is fitted (scientific ML); this one says which model to build, how to tell when it is wrong, and what referees the answer. The running example is the Permian plume from Maths for Earth Scientists, with a forecast wind 12° off the truth."
label: "course-modelling"
date: "2026-12-05"
keywords: ["mathematical modelling", "modelling cycle", "emulators", "inference", "methane"]
numbering:
  figure: true
  table: true
  equation: true
---

+++ {"part": "abstract"}

The course form of the GeoStack [modelling-cycle lens](#bg-modeling-cycle). Two cycles run through it. The modelling cycle says how a model gets better: compare it with data, decide whether the misfit is noise or structure, then estimate with the model fixed (the inner loop) or change the model (the outer loop), one rung of a hypothesis ladder at a time. The six-step cycle says how a trusted method gets fast without getting wrong: a simple model, an oracle, an emulator, inference with the emulator, amortized inference, and an improve step that scores every change against the step it replaces. The other theory courses say what a model is made of ([operators](#course-operators)), how it is solved ([numerical methods](#course-numerical-methods)) and how it is fitted ([scientific ML](#course-scientific-ml)); this one says which model to build, how to tell when it is wrong, and what referees the answer. The running example is the Permian plume from Maths for Earth Scientists, with a forecast wind 12° off the truth.

+++

(course-modelling-running-example)=
## The running example: follow the methane

The same story as [Maths for Earth Scientists](#course-maths). Somewhere under West Texas, gas that has sat in rock for millions of years finds a crack, a loose valve, a tank hatch left open. It slips into the wind, invisible. Hundreds of kilometres up, a satellite catches the faint shadow it casts in sunlight. The maths course writes down the equations; this course asks which equations, how to tell when they are wrong, and how fast they can be made before they stop being trusted. The first model blows the plume along the forecast wind; the misfit says the wind is 12° off, and the outer loop finds it.

The scene and its six {term}`stages <stage>` are those of [Maths for Earth Scientists](#course-maths):

```{embed} #fig-course-maths-scene
```


:::{table} The six stages of the running example, and the chapters that serve each.
:label: tbl-course-modelling-stages
| Stage | What has to be right | Chapters |
| --- | --- | --- |
| 1 · Rock | Gas packed into reservoir pores at hundreds of atmospheres |  |
| 2 · Leak | Which facility, how often, and does it flicker on and off? | [0](#course-modelling-ch0), [3](#course-modelling-ch3), [20](#course-modelling-ch20) |
| 3 · Air | The wind stretches the gas into a plume | [1](#course-modelling-ch1), [2](#course-modelling-ch2), [3](#course-modelling-ch3), [4](#course-modelling-ch4), [9](#course-modelling-ch9), [11](#course-modelling-ch11), [14](#course-modelling-ch14) |
| 4 · Satellite | Sunlight crosses the plume twice; a faint shadow at 2.3 µm | [1](#course-modelling-ch1), [5](#course-modelling-ch5), [6](#course-modelling-ch6), [7](#course-modelling-ch7), [11](#course-modelling-ch11), [18](#course-modelling-ch18) |
| 5 · Rate | Kilograms per hour, with an honest error bar | [0](#course-modelling-ch0), [1](#course-modelling-ch1), [7](#course-modelling-ch7), [8](#course-modelling-ch8), [9](#course-modelling-ch9), [10](#course-modelling-ch10), [11](#course-modelling-ch11), [12](#course-modelling-ch12), [13](#course-modelling-ch13), [14](#course-modelling-ch14), [15](#course-modelling-ch15), [16](#course-modelling-ch16), [17](#course-modelling-ch17), [19](#course-modelling-ch19) |
| 6 · Inventory | Seen on some passes, missed on others: the annual total | [0](#course-modelling-ch0), [3](#course-modelling-ch3), [17](#course-modelling-ch17), [20](#course-modelling-ch20) |
:::

Running-example data: [UNEP Eye on Methane (MARS)](https://methanedata.unep.org) plumes, sources and persistence; the [Carbon Mapper data portal](https://data.carbonmapper.org/); [NASA EMIT](https://earth.jpl.nasa.gov/emit/); Sentinel-2 and TROPOMI on [Copernicus](https://sentinels.copernicus.eu/).

(course-modelling-contents)=
## Twenty-one chapters and a capstone

Read top to bottom: each chapter builds on the ones above it; choose a row to go to its chapter.

(fig-course-modelling-contents)=
::::{div}
:class: gs-figure

<div class="gs-co-strata" aria-label="Chapters in order">
<a class="gs-co-layer gs-co-pro" href="#course-modelling-ch0"><span class="gs-co-n">0</span><span class="gs-co-lt"><span class="gs-co-lname">Question first</span><span class="gs-co-lshort">what the model is for, at what scale, how good</span></span><span class="gs-co-lneeds">start here</span></a>
<a class="gs-co-layer gs-co-pro" href="#course-modelling-ch1"><span class="gs-co-n">1</span><span class="gs-co-lt"><span class="gs-co-lname">The modelling cycle</span><span class="gs-co-lshort">system → concept → equations → sensor → compare → estimate</span></span><span class="gs-co-lneeds">builds on 0</span></a>
<a class="gs-co-layer gs-co-pro" href="#course-modelling-ch2"><span class="gs-co-n">2</span><span class="gs-co-lt"><span class="gs-co-lname">Dimensional analysis and scaling</span><span class="gs-co-lshort">units, dimensionless groups, what to drop</span></span><span class="gs-co-lneeds">builds on 0</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-modelling-ch3"><span class="gs-co-n">3</span><span class="gs-co-lt"><span class="gs-co-lname">Budgets and conservation</span><span class="gs-co-lshort">boxes, fluxes, steady states</span></span><span class="gs-co-lneeds">builds on 1, 2</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-modelling-ch4"><span class="gs-co-n">4</span><span class="gs-co-lt"><span class="gs-co-lname">Start simple</span><span class="gs-co-lshort">the first model: a steady Gaussian plume</span></span><span class="gs-co-lneeds">builds on 1, 2</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-modelling-ch5"><span class="gs-co-n">5</span><span class="gs-co-lt"><span class="gs-co-lname">The sensor is part of the model</span><span class="gs-co-lshort">state → column → radiance → retrieval</span></span><span class="gs-co-lneeds">builds on 4</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-modelling-ch6"><span class="gs-co-n">6</span><span class="gs-co-lt"><span class="gs-co-lname">Error models</span><span class="gs-co-lshort">what the likelihood assumes</span></span><span class="gs-co-lneeds">builds on 5</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-modelling-ch7"><span class="gs-co-n">7</span><span class="gs-co-lt"><span class="gs-co-lname">Compare: random or systematic?</span><span class="gs-co-lshort">\chi^2, residual correlation, structure in the misfit</span></span><span class="gs-co-lneeds">builds on 6</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-modelling-ch8"><span class="gs-co-n">8</span><span class="gs-co-lt"><span class="gs-co-lname">The inner loop</span><span class="gs-co-lshort">estimate, with the structure fixed</span></span><span class="gs-co-lneeds">builds on 7</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-modelling-ch9"><span class="gs-co-n">9</span><span class="gs-co-lt"><span class="gs-co-lname">The outer loop and the hypothesis ladder</span><span class="gs-co-lshort">change the structure, one rung at a time</span></span><span class="gs-co-lneeds">builds on 7, 8</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-modelling-ch10"><span class="gs-co-n">10</span><span class="gs-co-lt"><span class="gs-co-lname">Identifiability and sensitivity</span><span class="gs-co-lshort">what the data can tell you</span></span><span class="gs-co-lneeds">builds on 8</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-modelling-ch11"><span class="gs-co-n">11</span><span class="gs-co-lt"><span class="gs-co-lname">Twins</span><span class="gs-co-lshort">identical, fraternal, hybrid, real, independent</span></span><span class="gs-co-lneeds">builds on 8</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-modelling-ch12"><span class="gs-co-n">12</span><span class="gs-co-lt"><span class="gs-co-lname">The oracle</span><span class="gs-co-lshort">a slow method you trust, used as referee</span></span><span class="gs-co-lneeds">builds on 8, 11</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-modelling-ch13"><span class="gs-co-n">13</span><span class="gs-co-lt"><span class="gs-co-lname">Validation designs</span><span class="gs-co-lshort">held out, blocked, controlled</span></span><span class="gs-co-lneeds">builds on 11</span></a>
<a class="gs-co-layer gs-co-int" href="#course-modelling-ch14"><span class="gs-co-n">14</span><span class="gs-co-lt"><span class="gs-co-lname">Simple model to emulator</span><span class="gs-co-lshort">steps 1 and 3: pairs, then a fast stand-in</span></span><span class="gs-co-lneeds">builds on 4, 12</span></a>
<a class="gs-co-layer gs-co-int" href="#course-modelling-ch15"><span class="gs-co-n">15</span><span class="gs-co-lt"><span class="gs-co-lname">Emulator-based inference</span><span class="gs-co-lshort">step 4: the oracle again, with the emulator inside</span></span><span class="gs-co-lneeds">builds on 12, 14</span></a>
<a class="gs-co-layer gs-co-int" href="#course-modelling-ch16"><span class="gs-co-n">16</span><span class="gs-co-lt"><span class="gs-co-lname">Amortized inference</span><span class="gs-co-lshort">step 5: one network, every scene</span></span><span class="gs-co-lneeds">builds on 14, 15</span></a>
<a class="gs-co-layer gs-co-int" href="#course-modelling-ch17"><span class="gs-co-n">17</span><span class="gs-co-lt"><span class="gs-co-lname">Improve</span><span class="gs-co-lshort">step 6: score every change, and when the cycle resets</span></span><span class="gs-co-lneeds">builds on 9, 16</span></a>
<a class="gs-co-layer gs-co-par" href="#course-modelling-ch18"><span class="gs-co-n">18</span><span class="gs-co-lt"><span class="gs-co-lname">Worked cycle 1: retrieval</span><span class="gs-co-lshort">radiance → enhancement</span></span><span class="gs-co-lneeds">builds on 5, 9, 12</span></a>
<a class="gs-co-layer gs-co-par" href="#course-modelling-ch19"><span class="gs-co-n">19</span><span class="gs-co-lt"><span class="gs-co-lname">Worked cycle 2: quantification</span><span class="gs-co-lshort">enhancement → rate</span></span><span class="gs-co-lneeds">builds on 9, 12, 17</span></a>
<a class="gs-co-layer gs-co-par" href="#course-modelling-ch20"><span class="gs-co-n">20</span><span class="gs-co-lt"><span class="gs-co-lname">Worked cycle 3: persistency (capstone)</span><span class="gs-co-lshort">rates → a year</span></span><span class="gs-co-lneeds">builds on 13, 17, 19</span></a>
<a class="gs-co-layer gs-co-cap" href="#course-modelling-capstone"><span class="gs-co-n">C</span><span class="gs-co-lt"><span class="gs-co-lname">a Permian year, round both cycles</span><span class="gs-co-lshort">The capstone</span></span><span class="gs-co-lneeds">builds on every chapter</span></a>
</div>

<div class="gs-legend" aria-label="Parts">
<div><span class="gs-chip gs-co-pro"></span><span class="gs-who">Part I · What a model is for</span></div>
<div><span class="gs-chip gs-co-dif"></span><span class="gs-who">Part II · The first model</span></div>
<div><span class="gs-chip gs-co-cov"></span><span class="gs-who">Part III · Comparing with data</span></div>
<div><span class="gs-chip gs-co-lin"></span><span class="gs-who">Part IV · Trust</span></div>
<div><span class="gs-chip gs-co-int"></span><span class="gs-who">Part V · Fast without wrong</span></div>
<div><span class="gs-chip gs-co-par"></span><span class="gs-who">Part VI · Three worked cycles</span></div>
<div><span class="gs-chip gs-co-cap"></span><span class="gs-who">Capstone</span></div>
</div>

:::{div}
:class: gs-figcap
The chapters and the capstone in reading order, coloured by part; the right-hand column names the chapters each one builds on.
:::
::::

(course-modelling-chain)=
## The chain

(fig-course-modelling-chain)=
:::::{div}
:class: gs-figure

::::{div}
:class: gs-flow gs-co-chain

:::{div}
:class: gs-step gs-co-step gs-co-pro
{span .gs-name}`A question` {span .gs-lvl}`ch. 0` {span .gs-q}`is it leaking, how fast, how much this year?`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-pro
{span .gs-name}`The cycle` {span .gs-lvl}`ch. 1, 2` {span .gs-q}`system → concept → equations → sensor`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`A first model` {span .gs-lvl}`ch. 3, 4` {span .gs-q}`a budget, a steady plume`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`The sensor and its errors` {span .gs-lvl}`ch. 5, 6` {span .gs-q}`radiance, retrieval, noise`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-cov
{span .gs-name}`Compare` {span .gs-lvl}`ch. 7` {span .gs-q}`random or systematic?`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-cov
{span .gs-name}`Inner or outer loop` {span .gs-lvl}`ch. 8–10` {span .gs-q}`estimate, or climb the ladder`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-lin
{span .gs-name}`A referee` {span .gs-lvl}`ch. 11–13` {span .gs-q}`twins, oracle, held-out tests`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-int
{span .gs-name}`Fast` {span .gs-lvl}`ch. 14–16` {span .gs-q}`emulator, emulator inference, amortized`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-int
{span .gs-name}`Improve` {span .gs-lvl}`ch. 17` {span .gs-q}`every change scored`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-par
{span .gs-name}`Three cycles` {span .gs-lvl}`ch. 18–20` {span .gs-q}`retrieval, quantification, persistency`
:::

<div class="gs-arrow"></div>
<div class="gs-co-handover">and then it is learned and run at scale</div>
<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-comp gs-step-dashed
{span .gs-name}`Then learned and run at scale` {span .gs-lvl}`scientific ML · orchestration` {span .gs-q}`scientific ML chapters 11–19; orchestration chapters 18–20`
:::
::::

:::{div}
:class: gs-figcap
Each box is one stop between a question and a model you can defend, coloured by its part and labelled with the chapters that teach it.
The dashed box is where this course hands over.
:::
:::::

(course-modelling-how-to-read)=
## How to read a chapter

The chain above goes from a question, through a first model and the sensor that sees it, to compare, the two loops, a referee, the fast steps and three worked cycles. Each box names the chapters that teach it.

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

**core**: every chapter is core; Part V is the six-step cycle and can be skipped for the modelling cycle alone.

Every card says where its topic stands in GeoStack today, and links the maths modules, operator, scientific-ML and algorithms chapters it touches.

(course-modelling-cycles)=
## The two cycles

From the modelling-cycle lens. The modelling cycle improves the model; the six-step cycle makes a trusted method fast. They nest: step 2 is the inner loop, step 6 is the outer loop. Times are the lens's, for its synthetic plume.

| Stop | Produces | Chapters |
| --- | --- | --- |
| Real-world system | a leaking facility | 0 |
| Conceptual model | a steady plume blown downwind | 2, 3 |
| Equations and code | the Gaussian plume simulator | 4 |
| Sensor and measurements | radiance per pixel, and its retrieval | 5, 6 |
| Compare | a verdict: random or systematic | 7 |
| Estimate | inner loop (parameters) or outer loop (structure) | 8–10 |

| Step | Produces | Cost in the lens | Chapters |
| --- | --- | --- | --- |
| 1 · Simple model | simulated $(\theta, y)$ pairs with noise | 11 ms per call; 4,000 pairs in 45 s | 4, 14 |
| 2 · Model-based inference | posterior samples: the oracle | 6,001 simulator calls, 67 s | 12 |
| 3 · Emulator | a fast stand-in $\hat{f}$ | 0.35 ms per call | 14 |
| 4 · Emulator-based inference | posterior samples with $\hat{f}$ | 3.2 s | 15 |
| 5 · Amortized inference | a posterior mean and spread per scene | 0.46 ms per scene | 16 |
| 6 · Improve | scored changes to steps 2–5 and the model | the outer loop | 17 |

| Rung | Hypothesis added | Climb when |
| --- | --- | --- |
| H0 | background only: no plume | residuals show a plume-shaped excess |
| H1 | a steady point-source plume in the forecast wind | residual lobes either side of the axis |
| H2 | the wind direction is a parameter | residuals clump along the plume |
| H3 | intermittent release: puffs, not a steady plume | residuals follow terrain or a second axis |
| H4 | several sources, terrain, a richer transport tier | the question needs it and the data can identify it |

The hypothesis ladder is this course's, built from the lens's outer loop; the lens's own example stops at H2.

(course-modelling-toolbox)=
## The reference toolbox

The libraries the sketches use; the stack\'s own libraries are named on each card.

:::{table} The reference toolbox.
:label: tbl-course-modelling-toolbox
| Tool | Role | Use |
| --- | --- | --- |
| **JAX and Equinox** | Simulators, gradients, emulators | Everything differentiable. |
| **NumPyro and BlackJAX** | The inner loop and the oracle | Metropolis, NUTS, posterior checks. |
| **ArviZ** | Diagnostics and model comparison | $\hat{R}$, ESS, LOO, posterior predictive checks. |
| **optax** | Fitting emulators and amortized networks | Steps 3 and 5. |
| **pint and SALib** | Units and sensitivity | Dimensional checks and Sobol indices. |
| **GeoStack** | The stack's own libraries | plumax, radtrax, geonnax, argminax, diagnostix, pipekit-evaluate: named in each card. |
:::

(course-modelling-steps)=
## Where GeoStack meets this course

Where the stack carries each stop of the two cycles, and what it lacks.

:::{table} Where GeoStack meets this course.
:label: tbl-course-modelling-steps
| Part of the stack | Where | Chapters | What this course adds |
| --- | --- | --- | --- |
| simulate | **plumax, radtrax** | [4](#course-modelling-ch4), [5](#course-modelling-ch5), [14](#course-modelling-ch14) | The simple model and the sensor. |
| estimate | **argminax, vardax, plumax inversions** | [8](#course-modelling-ch8), [12](#course-modelling-ch12), [15](#course-modelling-ch15) | The inner loop and the oracle. |
| emulate and amortize | **geonnax** | [14](#course-modelling-ch14), [16](#course-modelling-ch16) | Steps 3 and 5. |
| compare and score | **diagnostix, pipekit-evaluate, GeoBench** | [7](#course-modelling-ch7), [13](#course-modelling-ch13), [17](#course-modelling-ch17) | Misfit tests and scored changes. |
| No home yet | **sensitivity analysis, model comparison, the hypothesis ladder as code** | [9](#course-modelling-ch9), [10](#course-modelling-ch10) | Tools the cycle needs and the stack does not carry. |
:::

(course-modelling-trad)=
## From a traditional course to our chapters

Where each topic of a standard mathematical-modelling or Bayesian-workflow course lands here, with a free or standard resource to read alongside.

:::{table} From a traditional course to our chapters.
:label: tbl-course-modelling-trad
| Traditional topic | Here | Free resource |
| --- | --- | --- |
| The modelling process | [0](#course-modelling-ch0), [1](#course-modelling-ch1), [4](#course-modelling-ch4) | [Bender, An Introduction to Mathematical Modeling](https://store.doverpublications.com/products/9780486411804) |
| Dimensional analysis and scaling | [2](#course-modelling-ch2) | [Barenblatt, Scaling](https://www.cambridge.org/core/books/scaling/) |
| Conservation and compartment models | [3](#course-modelling-ch3) | [Bender, An Introduction to Mathematical Modeling](https://store.doverpublications.com/products/9780486411804) |
| Observation and error models | [5](#course-modelling-ch5), [6](#course-modelling-ch6) | [Gelman et al., Bayesian Data Analysis (3rd ed.)](https://sites.stat.columbia.edu/gelman/book/) |
| Model checking and comparison | [7](#course-modelling-ch7), [9](#course-modelling-ch9) | [Gelman et al., Bayesian Workflow (2020)](https://arxiv.org/abs/2011.01808) |
| Estimation and MCMC | [8](#course-modelling-ch8), [12](#course-modelling-ch12) | [McElreath, Statistical Rethinking](https://xcelab.net/rm/) |
| Identifiability and sensitivity | [10](#course-modelling-ch10) | [Saltelli et al., Global Sensitivity Analysis: The Primer](https://onlinelibrary.wiley.com/doi/book/10.1002/9780470725184) |
| Validation design | [13](#course-modelling-ch13) | [Roberts et al., Cross-validation strategies for structured data (Ecography, 2017)](https://doi.org/10.1111/ecog.02881) |
| Emulators and simulation-based inference | [14](#course-modelling-ch14), [15](#course-modelling-ch15), [16](#course-modelling-ch16) | [Cranmer, Brehmer and Louppe, The frontier of simulation-based inference (PNAS, 2020)](https://arxiv.org/abs/1911.01429) |
| Checking an inference method | [15](#course-modelling-ch15), [16](#course-modelling-ch16), [17](#course-modelling-ch17) | [Talts et al., Validating Bayesian inference algorithms with simulation-based calibration (2018)](https://arxiv.org/abs/1804.06788) |
| Twins and worked cycles | [11](#course-modelling-ch11), [18](#course-modelling-ch18), [19](#course-modelling-ch19), [20](#course-modelling-ch20) | [GeoStack, the modelling-cycle lens](https://jejjohnson.github.io/geostack/modeling-cycle) |
:::

(course-modelling-code-conventions)=
## Code conventions

Each card's sketch is its build step on the Permian plume: a paragraph defining every symbol, a shapes header, then above each line the equation it computes in Unicode with its units in brackets, as in `# σ_y = a x [m]`, and the shape it produces. Chapter 4 defines `gaussian_plume`, which later sketches call; other helpers they name (`simulate_scene`, `metropolis`, `run_nuts`, `fit`) are left for the student to write. Timings quoted from the modelling-cycle lens are for its example, not a benchmark. Nothing has been run. `[–]` marks a dimensionless quantity.

```{code-block} python
:caption: The imports every sketch assumes.
import arviz as az
import einx
import equinox as eqx
import jax
import jax.numpy as jnp
import numpy as np
import numpyro
import numpyro.distributions as dist
import optax
import pandas as pd
from numpyro.infer import MCMC, NUTS
from sklearn.model_selection import GroupKFold, KFold
```

(course-modelling-part-1)=
## Part I · What a model is for

A model answers a question; the question decides how big it must be, and dimensional analysis decides what it can leave out.

(course-modelling-ch0)=
### 0 · Question first

**Core** · what the model is for, at what scale, how good · stages 2 · Leak, 5 · Rate, 6 · Inventory

A map for walking and a map for flying show the same land differently. Before building a model, say what it is for: the question decides what it must get right and what it may ignore.

Builds on
: nothing: start here

Concepts
: the question as the specification; quantity of interest, scale and decision; "good enough" as a tolerance set by the decision, not the data; the stakeholder and the reviewer; a model's scope written down before the model.

Trade-offs
: A broad question needs a coarse model and wide error bars; a narrow one allows a sharp model that answers nothing else.

Geoscience
: Three Permian questions need three models: is a facility leaking (detection, a yes or no per scene), how fast (a rate in $\text{kg h}^{-1}$ with an interval), how much this year (a total in tonnes, with persistence).

ML
: An ML model's question is its loss and its test set; writing the question first stops the loss from choosing it.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: Pen and paper; a one-page model specification.

In GeoStack
: The modelling-cycle lens opens the same way: one question per worked example (retrieval, quantification, persistency).

Maths for Earth Scientists
: [0 · Your Computational Lab](#course-maths-m0); [8 · Measurement and Error](#course-maths-m8)

Operators
: [0 · Operator properties](#course-operators-ch0)

Scientific ML
: [0 · Why scientific ML](#course-scientific-ml-ch0)

Algorithms
: [0 · Cost models](#course-algorithms-ch0)

Across scales
: Pixel, plume, source, basin, year: each question sits at one of them.
:::

:::{caution} Pitfall
A model built before the question was written down; "accurate" with no tolerance attached.
:::

::::{exercise} Build
:label: course-modelling-build-0
:nonumber:
Write a one-page specification for each of the three Permian questions: quantity of interest, scale, tolerance, decision it feeds, and who reviews it.
::::

::::{solution} course-modelling-build-0
:class: dropdown
Write the three Permian questions as a specification before any model exists. d is a detection, Q an emission rate and M an annual total; FAR is the false-alarm rate per area.

```python
# Shapes: three questions; one specification each

# a question is fixed by its quantity of interest, scale, tolerance and decision
specs = pd.DataFrame(
    {
        "question": ["is it leaking?", "how fast?", "how much this year?"],
        "quantity": [
            "detection d ∈ {0, 1}",
            "rate Q [kg h⁻¹]",
            "total M [t yr⁻¹]",
        ],
        "scale": ["one scene", "one plume", "one source, one year"],
        "tolerance": ["FAR ≤ 1 per 10⁴ km²", "90 % interval ≤ ±50 %", "±30 %"],
        "decision": ["notify the operator", "rank sites", "report the inventory"],
    }
)
# → (3, 5) table

# the reviewer reads the spec before the model exists
specs.to_markdown("model_spec.md", index=False)
```
::::

(course-modelling-ch1)=
### 1 · The modelling cycle

**Core** · system → concept → equations → sensor → compare → estimate · stages 3 · Air, 4 · Satellite, 5 · Rate

Look, guess, write it down, test, fix, repeat. Science has always worked in a loop; the modelling cycle names each stop so you know where you are and where a failure came from.

Builds on
: [0 · Question first](#course-modelling-ch0)

Concepts
: the real system; the conceptual model; equations and code; the sensor and its measurements; predictions against observations; compare; estimate. The inner loop (estimate with the structure fixed) and the outer loop (change the structure); start simple.

Trade-offs
: Each lap of the outer loop costs a rebuild of everything after it; skipping laps leaves a model that fits and is wrong.

Geoscience
: A leaking facility; a steady plume blown downwind; a Gaussian plume simulator; EMIT radiance per pixel; a predicted against a retrieved column map; a wind 12° off the forecast found in the misfit.

ML
: Train, evaluate, change the architecture, retrain: the same loop with its stops unnamed.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: A diagram and a notebook per lap.

In GeoStack
: The modelling-cycle lens, Part 1, with its Gaussian-plume running example.

Maths for Earth Scientists
: [0 · Your Computational Lab](#course-maths-m0); [8 · Measurement and Error](#course-maths-m8)

Operators
: [9 · Composition and splitting](#course-operators-ch9)

Scientific ML
: [0 · Why scientific ML](#course-scientific-ml-ch0); [8 · Estimation](#course-scientific-ml-ch8)

Algorithms
: none

Across scales
: The same cycle runs for one plume and for a whole inventory, at very different costs.
:::

:::{caution} Pitfall
Laps of the outer loop skipped because the inner loop fitted well.
:::

::::{exercise} Build
:label: course-modelling-build-1
:nonumber:
Draw the cycle for one Permian plume and label each stop with the object it produces, then run one lap by hand.
::::

::::{solution} course-modelling-build-1
:class: dropdown
Run one lap of the modelling cycle on a synthetic Permian scene. $\theta = (Q, a)$ holds the rate and the spread coefficient, $f(\theta)$ the plume model's predicted enhancement $\hat{y}$ at each pixel, $y$ the observed enhancement, $\varepsilon$ the noise with standard deviation $\sigma$, and $r = y - \hat{y}$ the residual.

```python
# Shapes: N_y pixels; one lap of the cycle

# concept → equations: ŷ = f(θ) with θ = (Q, a)   [ppb]
# → (N_y,)
predicted = gaussian_plume(
    rate=500.0, spread=0.2, wind_dir=0.0, wind_speed=4.0, pixel_xy=pixel_xy
)

# sensor: y = ŷ_true + ε,  ε ~ 𝒩(0, σ²)   [ppb]
# → (N_y,)
observed = simulate_scene(true_params, pixel_xy, noise_sd=30.0, seed=0)

# compare: r = y − ŷ   [ppb]
# → (N_y,)
residual = observed - predicted

# the verdict decides the next stop: inner loop or outer loop
verdict = "systematic" if lag_one_correlation(residual, neighbours) > 0.2 else "random"
```
::::

(course-modelling-ch2)=
### 2 · Dimensional analysis and scaling

**Core** · units, dimensionless groups, what to drop · stages 3 · Air

If a recipe works for four people, does it work for four hundred? Not by multiplying everything: some things scale differently. Dimensionless numbers say which effects matter at your size.

Builds on
: [0 · Question first](#course-modelling-ch0)

Concepts
: dimensions and units as a check; the Buckingham $\pi$ theorem; nondimensionalisation; Péclet, Reynolds, Richardson and Damköhler numbers; scale separation; what an order-of-magnitude estimate can and cannot rule out.

Trade-offs
: Dropping a small term simplifies the model and must be revisited when the scale changes.

Geoscience
: A plume's Péclet number U L / K says advection beats diffusion downwind of a Permian pad; a Richardson number says whether the night air is stable enough to trap it.

ML
: Normalising inputs is nondimensionalisation without the physics; dimensionless inputs make an emulator transfer across scales.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: pint for units; numpy.

In GeoStack
: GeoStack carries units in metadata (CF) but not through arithmetic; this chapter keeps them by hand.

Maths for Earth Scientists
: [1 · Planetary Conditions](#course-maths-m1); [3 · Earth's Scales](#course-maths-m3); [14 · Heat and Diffusion](#course-maths-m14)

Operators
: [2 · Differential operators](#course-operators-ch2)

Scientific ML
: [0 · Why scientific ML](#course-scientific-ml-ch0)

Algorithms
: [1 · Quantities](#course-algorithms-ch1); [2 · Scale and resolution](#course-algorithms-ch2)

Across scales
: Dimensionless numbers say which effects matter at which scale.
:::

:::{caution} Pitfall
Units dropped in code; a term dropped at one scale and kept dropped at another.
:::

::::{exercise} Build
:label: course-modelling-build-2
:nonumber:
Compute the Péclet and Richardson numbers for a Permian plume at 1 km downwind, day and night, and say which terms the first model may drop.
::::

::::{solution} course-modelling-build-2
:class: dropdown
Decide what the first plume model may drop. $U$ is the wind speed, $L$ the downwind distance, $K$ the eddy diffusivity, $\mathrm{Pe} = UL/K$ the Péclet number; $g$ is gravity, $\bar{\theta}$ a mean potential temperature, $\Delta\theta$ the jump across a layer of depth $\Delta z$, and $\mathrm{Ri}$ the bulk Richardson number.

```python
# Shapes: two regimes (day, night); scalars

# Péclet number Pe = U L / K   [–] = [m s⁻¹] [m] / [m² s⁻¹]
# → (2,)
wind_speed = np.array([4.0, 1.5])
eddy_diffusivity = np.array([50.0, 2.0])
downwind_distance = 1_000.0
peclet = wind_speed * downwind_distance / eddy_diffusivity

# bulk Richardson number Ri = (g / θ̄) Δθ Δz / (ΔU)²   [–]
# → (2,)
potential_temp_jump = np.array([-0.5, 3.0])
richardson = 9.81 / 300.0 * potential_temp_jump * 50.0 / wind_speed**2

# Pe ≫ 1: along-wind diffusion may be dropped; Ri > 0.25: stable, plume trapped
drop_along_wind_diffusion = peclet > 10.0
stable = richardson > 0.25
```
::::

(course-modelling-part-2)=
## Part II · The first model

Write the simplest model that could answer the question: a budget, a plume, the sensor that sees it, and the errors on what it sees.

(course-modelling-ch3)=
### 3 · Budgets and conservation

**Core** · boxes, fluxes, steady states · stages 2 · Leak, 3 · Air, 6 · Inventory

A bathtub with the tap on and the plug out fills until what comes in equals what goes out. A box model is a bathtub for anything conserved: water, heat, methane.

Builds on
: [1 · The modelling cycle](#course-modelling-ch1); [2 · Dimensional analysis and scaling](#course-modelling-ch2)

Concepts
: control volumes; conservation of mass; sources, sinks and fluxes; steady state and residence time; one-box and two-box models; closing a budget and what an unclosed one says.

Trade-offs
: A box model is honest about totals and blind to where things are inside the box.

Geoscience
: The Permian basin as one box: emissions in, wind ventilation and oxidation out. Its steady enhancement and residence time follow from the fluxes; a mass-balance flux through a downwind curtain gives Q.

ML
: Conservation laws are constraints an emulator should keep; a learned flux that breaks the budget is wrong however well it fits.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: numpy, `scipy.integrate`.

In GeoStack
: plumax has a mass-balance (integrated mass enhancement) estimator beside its plume models.

Maths for Earth Scientists
: [6 · Rates of Change](#course-maths-m6); [7 · Accumulation and Subsurface](#course-maths-m7); [13 · Dynamic Processes](#course-maths-m13)

Operators
: [7 · Solution operators](#course-operators-ch7)

Scientific ML
: [14 · Differentiable physics](#course-scientific-ml-ch14)

Algorithms
: none

Across scales
: Boxes nest: a pad, a field, a basin, the globe.
:::

:::{caution} Pitfall
A budget closed by a fudge term; a residence time computed from a box that is not well mixed.
:::

::::{exercise} Build
:label: course-modelling-build-3
:nonumber:
Close a one-box methane budget for the Permian basin and estimate one plume's rate by mass balance through a downwind curtain.
::::

::::{solution} course-modelling-build-3
:class: dropdown
Close a basin budget, then estimate a rate by mass balance. $\tau$ is the residence time, $L$ the basin length, $U$ the mean wind, $E$ the basin emission, $M$ the excess mass; on a downwind curtain of cells $c$, $\Delta\Omega_c$ is the column enhancement, $U_{\perp,c}$ the wind normal to the curtain and $\Delta s_c$ the cell width.

```python
# Shapes: N_c curtain cells; one box

# residence time τ = L / U   [s] = [m] / [m s⁻¹]
# → ()
residence_time = basin_length / mean_wind

# steady box: E = M / τ  ⇒  M = E τ   [kg] = [kg s⁻¹] [s]
# → ()
basin_excess_mass = basin_emission * residence_time

# mass balance through a curtain: Q = Σ_c ΔΩ_c U_⊥,c Δs_c   [kg s⁻¹]
# ΔΩ_c [kg m⁻²], U_⊥,c [m s⁻¹], Δs_c [m]
# → (N_c,) then ()
cell_flux = curtain_column * curtain_normal_wind * curtain_cell_width
rate_mass_balance = cell_flux.sum() * 3_600.0
```
::::

(course-modelling-ch4)=
### 4 · Start simple

**Core** · the first model: a steady Gaussian plume · stages 3 · Air

Before building a ship, float a paper boat. The simplest model that could answer the question is the one to test first, because its failures are easy to read.

Builds on
: [1 · The modelling cycle](#course-modelling-ch1); [2 · Dimensional analysis and scaling](#course-modelling-ch2)

Concepts
: Occam and the first model; the Gaussian plume as the steady solution of advection–diffusion; its assumptions (steady wind, flat ground, point source, constant spread); parameters versus structure; a model card for the first model.

Trade-offs
: Simple models fail in ways you can see; complex ones fail in ways you cannot, and cost more to fit.

Geoscience
: The first Permian model: a point source of rate Q in a steady wind U from a forecast direction, spreading with a coefficient a. One simulator call is about 11 ms in the lens's example.

ML
: A linear baseline before the network: if the network cannot beat it, the network is not the answer.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: JAX.

In GeoStack
: plumax: Gaussian plume and puff models (transport tier I).

Maths for Earth Scientists
: [2 · Fluid Dynamics](#course-maths-m2); [14 · Heat and Diffusion](#course-maths-m14)

Operators
: [7 · Solution operators](#course-operators-ch7)

Scientific ML
: [1 · Probability as a language](#course-scientific-ml-ch1)

Algorithms
: none

Across scales
: The simple model's validity range is a range of scales.
:::

:::{caution} Pitfall
Starting with the most complex model because it is available.
:::

::::{exercise} Build
:label: course-modelling-build-4
:nonumber:
Write the steady Gaussian plume as a simulator of the enhancement map, and generate one synthetic scene with noise.
::::

::::{solution} course-modelling-build-4
:class: dropdown
The first model: a steady Gaussian plume from a point source at the origin. $Q$ is the rate, $U$ the wind speed, $\varphi$ the wind direction, $a$ the spread coefficient, $x$ and $y$ the along- and across-wind distances, $\sigma_y = a x$ the crosswind spread and $\Delta\Omega$ the column enhancement, converted to ppb.

```python
# Shapes: N_y pixels; θ = (Q, a, φ)


def gaussian_plume(rate, spread, wind_dir, wind_speed, pixel_xy):
    # rotate into the wind frame: (x, y) along and across the wind   [m]
    # (N_y, 2) → (N_y,) twice
    angle = jnp.deg2rad(wind_dir)
    along = pixel_xy[:, 0] * jnp.cos(angle) + pixel_xy[:, 1] * jnp.sin(angle)
    across = -pixel_xy[:, 0] * jnp.sin(angle) + pixel_xy[:, 1] * jnp.cos(angle)

    # crosswind spread σ_y = a x   [m]
    # → (N_y,)
    sigma_y = spread * jnp.clip(along, 1.0)

    # downwind only: ΔΩ = Q / (√(2π) σ_y U) exp(−y² / 2σ_y²)
    # [kg m⁻²] = [kg s⁻¹] / ([m] [m s⁻¹])
    # → (N_y,)
    column = rate / 3_600.0 / (jnp.sqrt(2 * jnp.pi) * sigma_y * wind_speed)
    column = column * jnp.exp(-0.5 * (across / sigma_y) ** 2)
    return jnp.where(along > 0, column, 0.0) * KG_M2_TO_PPB
```
::::

(course-modelling-ch5)=
### 5 · The sensor is part of the model

**Core** · state → column → radiance → retrieval · stages 4 · Satellite

You never see the gas; you see what the gas did to sunlight, through a camera with its own blur and noise. The model must include the camera, or it explains the wrong thing.

Builds on
: [4 · Start simple](#course-modelling-ch4)

Concepts
: observation operators; the chain from concentration to column to radiance; point spread and spectral response; the retrieval as part of the measurement; modelling observations versus modelling retrieved products.

Trade-offs
: Comparing in retrieval space is cheap and inherits the retrieval's errors; comparing in radiance space is honest and needs the radiative transfer.

Geoscience
: The plume's column enhancement, through Beer–Lambert, darkens EMIT's 2.3 µm band; the matched-filter retrieval returns an enhancement map with its own bias and noise.

ML
: Learning from retrieved products learns the retrieval's artefacts too; the forward chain is what a physics-informed loss uses.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: JAX.

In GeoStack
: radtrax for radiative transfer; geotoolz for sensor operators; plumax for the plume in the chain.

Maths for Earth Scientists
: [5 · Waves and Oscillations](#course-maths-m5); [8 · Measurement and Error](#course-maths-m8)

Operators
: [9 · Composition and splitting](#course-operators-ch9); [0 · Operator properties](#course-operators-ch0)

Scientific ML
: [14 · Differentiable physics](#course-scientific-ml-ch14)

Algorithms
: none

Across scales
: The sensor sets the smallest scale the model can see.
:::

:::{caution} Pitfall
Comparing to retrieved products as if they were measurements without error.
:::

::::{exercise} Build
:label: course-modelling-build-5
:nonumber:
Add the sensor: column to transmittance by Beer–Lambert, a point spread, and the matched-filter retrieval, and compare the two map types.
::::

::::{solution} course-modelling-build-5
:class: dropdown
Put the sensor in the model. $k_\lambda$ is the absorption per ppb at channel $\lambda$, $T_\lambda$ the transmittance, $L_0$ the background radiance and $L$ the observed radiance; the matched filter uses the background mean $\mu$, covariance $\Sigma$ and the target signature $t$ to give the retrieved enhancement $\hat{\alpha}$.

```python
# Shapes: N_y pixels; N_λ = 85 SWIR channels near 2.3 µm

# Beer–Lambert: T_λ = exp(−k_λ ΔΩ)   [–]; k_λ [ppb⁻¹], ΔΩ [ppb]
# (N_y,) × (N_λ,) → (N_y, N_λ)
column = gaussian_plume(**true_params, pixel_xy=pixel_xy)
transmittance = jnp.exp(-einx.multiply("y, l -> y l", column, absorption))

# radiance: L = L₀ T, blurred by the point spread   [µW cm⁻² sr⁻¹ nm⁻¹]
# → (N_y, N_λ)
radiance = blur(background_radiance * transmittance, psf)

# matched filter: α̂ = (t ᵀ Σ⁻¹ (L − μ)) / (t ᵀ Σ⁻¹ t)   [ppb]
# → (N_y,)
whitened_target = jnp.linalg.solve(background_cov, target_signature)
numerator = (radiance - background_mean) @ whitened_target
retrieved = numerator / (target_signature @ whitened_target)
```
::::

(course-modelling-ch6)=
### 6 · Error models

**Core** · what the likelihood assumes · stages 4 · Satellite

A ruler with a bent end makes every measurement wrong the same way; a shaky hand makes each one wrong differently. An error model says which kind of wrong to expect, and how much.

Builds on
: [5 · The sensor is part of the model](#course-modelling-ch5)

Concepts
: measurement error, retrieval error, model error and representativeness error; random versus systematic; independent versus correlated noise; heavy tails; the likelihood as the error model written down.

Trade-offs
: A richer error model is more honest and has more parameters to get wrong; an independent Gaussian is convenient and usually too confident.

Geoscience
: Retrieval noise in Permian scenes is spatially correlated by surface albedo; a forecast wind adds a model error that grows downwind.

ML
: The loss function is an error model: mean squared error assumes independent Gaussian noise of fixed size.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: NumPyro.

In GeoStack
: pyrox likelihoods; gaussx for correlated noise as an operator.

Maths for Earth Scientists
: [8 · Measurement and Error](#course-maths-m8); [15 · Randomness, Hazard and Space](#course-maths-m15)

Operators
: [8 · Covariance and point processes](#course-operators-ch8)

Scientific ML
: [1 · Probability as a language](#course-scientific-ml-ch1)

Algorithms
: none

Across scales
: Errors that average out at one scale add up at another when correlated.
:::

:::{caution} Pitfall
Independent Gaussian noise assumed for spatially correlated retrieval errors.
:::

::::{exercise} Build
:label: course-modelling-build-6
:nonumber:
Fit correlated and independent noise models to plume-free retrieval residuals, and compare the rate intervals each gives.
::::

::::{solution} course-modelling-build-6
:class: dropdown
Write two error models for plume-free residuals $r$. $\sigma$ is the noise standard deviation, $d_{ij}$ the distance between pixels $i$ and $j$, $\ell$ a correlation length and $\Sigma$ the correlated covariance.

```python
# Shapes: N_y plume-free pixels; residuals r

# independent: r ~ 𝒩(0, σ² I)   [ppb]
# → ()
noise_sd = residual_free.std()

# correlated: r ~ 𝒩(0, Σ), Σᵢⱼ = σ² exp(−dᵢⱼ / ℓ)   [ppb²]
# (N_y, 2) → (N_y, N_y)
distance = jnp.linalg.norm(pixel_xy[:, None] - pixel_xy[None], axis=-1)
corr_cov = noise_sd**2 * jnp.exp(-distance / length_scale) + 1e-6 * jnp.eye(len(y))

# the likelihood is the error model written down
# → ()
log_lik_indep = dist.Normal(0.0, noise_sd).log_prob(residual_free).sum()
log_lik_corr = dist.MultivariateNormal(0.0, corr_cov).log_prob(residual_free)
```
::::

(course-modelling-part-3)=
## Part III · Comparing with data

Is the misfit noise or structure? Estimate with the model fixed, or change the model; and know what the data can tell you at all.

(course-modelling-ch7)=
### 7 · Compare: random or systematic?

**Core** · $\chi^2$, residual correlation, structure in the misfit · stages 4 · Satellite, 5 · Rate

If your darts land all around the bullseye, your hand is shaky; if they all land to the left, your sight is off. Comparing a model with data starts by asking which.

Builds on
: [6 · Error models](#course-modelling-ch6)

Concepts
: residuals; reduced $\chi^2$ against the noise level; correlation between neighbouring residuals; residual maps and their structure; posterior predictive checks; the verdict: noise, or a missing piece of the model.

Trade-offs
: A misfit test with power finds every flaw, including ones the question does not care about; a weak one passes a wrong model.

Geoscience
: Model 1 leaves a $\chi^2$ well above 1 and residuals that correlate with their neighbours: a positive and a negative lobe either side of the plume axis, the signature of a wind direction 12° off.

ML
: Look at residuals, not only the loss; structured residuals say the architecture is missing something.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: numpy, ArviZ for posterior predictive checks.

In GeoStack
: diagnostix for residual statistics; plumax diagnostics.

Maths for Earth Scientists
: [8 · Measurement and Error](#course-maths-m8); [15 · Randomness, Hazard and Space](#course-maths-m15)

Operators
: [0 · Operator properties](#course-operators-ch0)

Scientific ML
: [18 · Calibration](#course-scientific-ml-ch18); [19 · Scores and benchmarks](#course-scientific-ml-ch19)

Algorithms
: none

Across scales
: Misfit tests have more power on larger scenes and more noise on smaller ones.
:::

:::{caution} Pitfall
A $\chi^2$ near 1 read as success while the residuals are structured; or a test so strict every model fails.
:::

::::{exercise} Build
:label: course-modelling-build-7
:nonumber:
Compute reduced $\chi^2$ and the lag-one residual correlation for Model 1 on the synthetic scene, and give the verdict.
::::

::::{solution} course-modelling-build-7
:class: dropdown
Decide whether Model 1's misfit is noise or structure. $r$ is the residual, $\sigma$ the noise level, $k = 3$ the number of fitted parameters, $N(i)$ the four neighbours of pixel $i$ and $\rho$ the neighbour correlation.

```python
# Shapes: N_y pixels; neighbours as (N_y, 4) indices

# r = y − ŷ(θ̂)   [ppb]
# → (N_y,)
residual = observed - gaussian_plume(**model1_fit, pixel_xy=pixel_xy)

# reduced χ² = Σ rᵢ² / (σ² (N_y − k))   [–]; ≈ 1 if only noise
# → ()
chi2_reduced = jnp.sum(residual**2) / (noise_sd**2 * (len(residual) - 3))

# neighbour correlation ρ = ⟨rᵢ rⱼ⟩_j∈N(i) / ⟨rᵢ²⟩   [–]; ≈ 0 if only noise
# (N_y,) → (N_y, 4) → ()
neighbour_product = residual[:, None] * residual[neighbours]
rho = neighbour_product.mean() / jnp.mean(residual**2)

verdict = "systematic" if (chi2_reduced > 1.2) | (rho > 0.2) else "random"
```
::::

(course-modelling-ch8)=
### 8 · The inner loop

**Core** · estimate, with the structure fixed · stages 5 · Rate

Tuning a guitar string changes the note but not the guitar. The inner loop tunes the model's numbers to the data and leaves its structure alone.

Builds on
: [7 · Compare: random or systematic?](#course-modelling-ch7)

Concepts
: parameters versus structure; estimation as the inner loop; least squares, MAP and posterior sampling; a Metropolis sampler as the simplest honest method; what the inner loop can fix and what it cannot.

Trade-offs
: The inner loop is fast and will happily fit a wrong structure by biasing its parameters.

Geoscience
: Model 1 fitted by Metropolis returns a rate and spread biased to absorb the wrong wind direction; its intervals are narrow and wrong.

ML
: Training is the inner loop; hyperparameter search is a slow inner loop; neither changes the question.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: NumPyro, BlackJAX.

In GeoStack
: plumax per-plume inversions; argminax; vardax for state estimation.

Maths for Earth Scientists
: [8 · Measurement and Error](#course-maths-m8); [15 · Randomness, Hazard and Space](#course-maths-m15)

Operators
: [14 · Inverse operators](#course-operators-ch14); [15 · Optimisation as an operator](#course-operators-ch15)

Scientific ML
: [8 · Estimation](#course-scientific-ml-ch8); [11 · Inference](#course-scientific-ml-ch11)

Algorithms
: [20 · Optimisation](#course-algorithms-ch20); [22 · Monte Carlo](#course-algorithms-ch22)

Across scales
: One instance at a time; its cost scales with simulator calls.
:::

:::{caution} Pitfall
A narrow posterior from a wrong model reported as precision.
:::

::::{exercise} Build
:label: course-modelling-build-8
:nonumber:
Sample Model 1's rate, spread and wind direction with a Metropolis sampler, and show the bias the wrong wind causes.
::::

::::{solution} course-modelling-build-8
:class: dropdown
The inner loop: sample Model 1 with its wind direction fixed at the forecast. $\theta = (\log Q, a)$; the Metropolis sampler proposes $\theta' = \theta + \delta$ and accepts it with the ratio of posteriors.

```python
# Shapes: N_y pixels; θ = (log Q, a); S = 20,000 samples

# log posterior log p(θ | y) = −‖y − f(θ)‖² / 2σ² + log p(θ)   [–]
def log_post(theta):
    log_rate, spread = theta
    pred = gaussian_plume(jnp.exp(log_rate), spread, 0.0, 4.0, pixel_xy)
    misfit = -0.5 * jnp.sum((observed - pred) ** 2) / noise_sd**2
    return misfit + dist.Normal(jnp.log(500.0), 1.0).log_prob(log_rate)


# Metropolis: θ' = θ + δ, accept with prob min(1, p(θ' | y) / p(θ | y))
# → (S, 2)
samples = metropolis(log_post, init=jnp.array([6.0, 0.2]), step=0.05, n=20_000)

# the wind is wrong and fixed: the sampler biases Q and a to absorb it   [kg h⁻¹]
# → ()
rate_bias = jnp.exp(samples[5_000:, 0]).mean() - true_params["rate"]
```
::::

(course-modelling-ch9)=
### 9 · The outer loop and the hypothesis ladder

**Core** · change the structure, one rung at a time · stages 3 · Air, 5 · Rate

If tuning cannot fix the note, the string is the wrong one. The outer loop changes the model itself, one idea at a time, so you know which idea fixed it.

Builds on
: [7 · Compare: random or systematic?](#course-modelling-ch7); [8 · The inner loop](#course-modelling-ch8)

Concepts
: the hypothesis ladder: nested models, each rung adding one hypothesis; deciding to climb from the compare step; model comparison by evidence, cross-validated log predictive density and information criteria; stopping when the misfit is noise and the question is answered.

Trade-offs
: Each rung adds a parameter and a chance to overfit; climbing only on systematic misfit keeps the ladder short.

Geoscience
: A Permian ladder: H0 background only; H1 a steady plume in the forecast wind; H2 the wind direction free; H3 intermittent puffs; H4 several sources and terrain. The lens's example stops at H2: the systematic misfit disappears.

ML
: Ablation studies and architecture search are ladders without the discipline of one change per rung.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: NumPyro, ArviZ (LOO, WAIC).

In GeoStack
: plumax transport tiers I–V are a ladder on the physics side; this chapter adds the rule for climbing it.

Maths for Earth Scientists
: [8 · Measurement and Error](#course-maths-m8); [15 · Randomness, Hazard and Space](#course-maths-m15)

Operators
: [13 · Emulators and hybrids](#course-operators-ch13)

Scientific ML
: [9 · Learning](#course-scientific-ml-ch9); [19 · Scores and benchmarks](#course-scientific-ml-ch19)

Algorithms
: none

Across scales
: Higher rungs resolve smaller scales or more processes.
:::

:::{caution} Pitfall
Climbing several rungs at once, so nobody knows which hypothesis mattered.
:::

::::{exercise} Build
:label: course-modelling-build-9
:nonumber:
Climb the hypothesis ladder from H0 to H2, compare rungs by leave-one-out log density, and stop where the misfit is noise.
::::

::::{solution} course-modelling-build-9
:class: dropdown
Climb the hypothesis ladder. H0 has no plume, H1 a plume in the forecast wind, H2 a plume with the wind direction free; `elpd_loo` is the expected log predictive density under leave-one-out, estimated by Pareto-smoothed importance sampling.

```python
# Shapes: three rungs; N_y pixels; S posterior samples each

# the ladder: each rung adds one hypothesis to the one below
ladder = {
    "H0 background": model_background,
    "H1 plume, forecast wind": model_plume_fixed_wind,
    "H2 plume, wind direction free": model_plume_free_wind,
}

# fit each rung by NUTS; pointwise log likelihood (S, N_y)
fits = {name: fit_nuts(model, observed) for name, model in ladder.items()}

# elpd_loo = Σᵢ log p(yᵢ | y₋ᵢ)   [–], by Pareto-smoothed importance sampling
comparison = az.compare({name: az.from_numpyro(f) for name, f in fits.items()})

# climb only while the misfit is systematic, then stop
next_rung = [n for n, f in fits.items() if misfit_verdict(f) == "random"][0]
```
::::

(course-modelling-ch10)=
### 10 · Identifiability and sensitivity

**Core** · what the data can tell you · stages 5 · Rate

If you can only see a cake's total weight, you cannot tell how much was flour and how much sugar. Some parameters cannot be separated by the data you have, however clever the fit.

Builds on
: [8 · The inner loop](#course-modelling-ch8)

Concepts
: structural and practical identifiability; profile likelihoods; the Fisher information and its eigenvectors; local derivatives versus global sensitivity (Sobol indices); confounded parameters; what new data would separate them.

Trade-offs
: Fixing an unidentified parameter by fiat gives a sharp answer that is only as good as the guess.

Geoscience
: From one image, the rate Q and the wind speed U appear only as Q / U: the data identify the ratio, not each. An independent wind (ERA5, a mast) breaks the tie.

ML
: Unidentified directions in a network are flat directions of the loss; they show up as instability across seeds.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: JAX for derivatives; SALib for Sobol indices.

In GeoStack
: Fisher information through autodiff on plumax; no sensitivity library in the stack yet.

Maths for Earth Scientists
: [6 · Rates of Change](#course-maths-m6); [8 · Measurement and Error](#course-maths-m8)

Operators
: [0 · Operator properties](#course-operators-ch0); [14 · Inverse operators](#course-operators-ch14)

Scientific ML
: [5 · One Gaussian, four forms](#course-scientific-ml-ch5); [11 · Inference](#course-scientific-ml-ch11)

Algorithms
: [20 · Optimisation](#course-algorithms-ch20)

Across scales
: More scenes and an independent wind identify what one scene cannot.
:::

:::{caution} Pitfall
Reporting Q and U separately from one image; a sharp posterior that is just the prior.
:::

::::{exercise} Build
:label: course-modelling-build-10
:nonumber:
Profile the likelihood in Q and U from one scene, show the ridge along Q / U, and show an independent wind removing it.
::::

::::{solution} course-modelling-build-10
:class: dropdown
Find what one scene cannot tell apart. ℓ(Q, U) is the log likelihood on a grid of rates and wind speeds, J the Jacobian of the plume model in (Q, U), F the Fisher information.

```python
# Shapes: N_q × N_u grid of (Q, U); N_y pixels

# profile: ℓ(Q, U) = −‖y − f(Q, U)‖² / 2σ²   [–]
# (N_q, N_u)
rates = jnp.linspace(200.0, 1_000.0, 81)
speeds = jnp.linspace(1.0, 8.0, 71)
over_speeds = jax.vmap(lambda q, u: log_lik_qu(q, u, observed), (None, 0))
log_lik = jax.vmap(over_speeds, (0, None))(rates, speeds)

# Fisher information F = Jᵀ J / σ², J = ∂f / ∂(Q, U)   [–]
# (N_y, 2) → (2, 2)
forward = lambda p: gaussian_plume(p[0], 0.2, 0.0, p[1], pixel_xy)
jacobian = jax.jacfwd(forward)(theta_hat)
fisher = jacobian.T @ jacobian / noise_sd**2

# smallest eigenvalue ≈ 0 along (Q, U) ∝ (Q, U): only Q / U is identified
eigenvalues, eigenvectors = jnp.linalg.eigh(fisher)
```
::::

(course-modelling-part-4)=
## Part IV · Trust

A result is trusted only against a reference: a twin whose truth is known, a slow method that referees, a test designed not to leak.

(course-modelling-ch11)=
### 11 · Twins

**Core** · identical, fraternal, hybrid, real, independent · stages 3 · Air, 4 · Satellite, 5 · Rate

To test a lie detector, you first try it on people who you know are lying. A twin experiment tests a method where the truth is known, then makes the test harder one step at a time.

Builds on
: [8 · The inner loop](#course-modelling-ch8)

Concepts
: the identical twin (same model makes and inverts the data); the fraternal twin (truth from a richer model); hybrid (simulated signal in real noise and scenes); real data with a reference; independent references; what each rung can and cannot reveal.

Trade-offs
: Identical twins flatter every method; real data with no reference cannot score any. The ladder is the compromise.

Geoscience
: Rung I: Gaussian plumes inverted by a Gaussian plume. Rung II: LES plumes inverted by it. Rung III: simulated plumes inserted into real EMIT scenes. Rung IV: controlled releases. Rung V: inventories.

ML
: Synthetic benchmarks are identical twins; sim-to-real transfer is the climb from rung I to III.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: JAX, plume simulators.

In GeoStack
: GeoBench builds its cards on this ladder; plumax tiers I–III supply the fraternal truths.

Maths for Earth Scientists
: [8 · Measurement and Error](#course-maths-m8)

Operators
: [13 · Emulators and hybrids](#course-operators-ch13)

Scientific ML
: [16 · Validation without leakage](#course-scientific-ml-ch16); [17 · Shift](#course-scientific-ml-ch17)

Algorithms
: [22 · Monte Carlo](#course-algorithms-ch22)

Across scales
: Each rung adds realism at a scale the one below ignored.
:::

:::{caution} Pitfall
Stopping at the identical twin; hybrid twins built from scenes in the test set.
:::

::::{exercise} Build
:label: course-modelling-build-11
:nonumber:
Run the rate inversion on rungs I, II and III of the twin ladder and tabulate how the error grows.
::::

::::{solution} course-modelling-build-11
:class: dropdown
Score one inversion on three rungs of the twin ladder. $e$ is the relative error of the estimated rate $\hat{Q}$ against the true $Q$; rung I uses the Gaussian plume for truth, II an LES plume, III an LES plume inserted into a real EMIT scene.

```python
# Shapes: three rungs; N_s = 200 synthetic plumes per rung

# rung I: the same Gaussian plume makes and inverts the data
# rung II: an LES plume makes the data; rung III: inserted into real EMIT scenes
rungs = {
    "I identical": lambda th: simulate_scene(th, pixel_xy, noise_sd=30.0),
    "II fraternal": lambda th: les_plume_scene(th, pixel_xy, noise_sd=30.0),
    "III hybrid": lambda th: insert_into_scene(les_plume(th), emit_background()),
}

# relative error e = (Q̂ − Q) / Q   [–], per plume
# → (N_s,) per rung
errors = {
    name: np.array([invert_rate(make(th)) / th["rate"] - 1.0 for th in truth_draws])
    for name, make in rungs.items()
}

# the error grows as realism is added; each rung names its new source
table = pd.DataFrame({k: [np.median(np.abs(v))] for k, v in errors.items()})
```
::::

(course-modelling-ch12)=
### 12 · The oracle

**Core** · a slow method you trust, used as referee · stages 5 · Rate

When the quick test and the slow lab test disagree, you believe the lab. The oracle is the slow, trusted method every faster method is checked against.

Builds on
: [8 · The inner loop](#course-modelling-ch8); [11 · Twins](#course-modelling-ch11)

Concepts
: what makes a method trustworthy (exact or asymptotically exact, diagnosable); model-based inference as the oracle; its cost; diagnostics ($\hat{R}$, effective sample size); keeping the oracle as a permanent referee.

Trade-offs
: An oracle costs real time and must be rerun whenever the model changes; without it, nothing faster can be checked.

Geoscience
: The lens's oracle: posterior samples of $Q$, $a$ and $\varphi$ from about 6,000 simulator calls, about a minute per plume. Every later step is scored against it.

ML
: Exact inference on a small problem is the test for a big amortized network.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: NumPyro (NUTS), BlackJAX.

In GeoStack
: plumax NUTS per plume; the GeoBench calibration suite as oracles with exact answers.

Maths for Earth Scientists
: [8 · Measurement and Error](#course-maths-m8); [15 · Randomness, Hazard and Space](#course-maths-m15)

Operators
: [14 · Inverse operators](#course-operators-ch14)

Scientific ML
: [11 · Inference](#course-scientific-ml-ch11)

Algorithms
: [22 · Monte Carlo](#course-algorithms-ch22)

Across scales
: The oracle's cost scales with dimension; it stays the referee on a subset.
:::

:::{caution} Pitfall
An oracle with unchecked diagnostics; an oracle not rerun after the model changed.
:::

::::{exercise} Build
:label: course-modelling-build-12
:nonumber:
Run NUTS on one plume as the oracle, check $\hat{R}$ and effective sample size, and store its samples as the reference.
::::

::::{solution} course-modelling-build-12
:class: dropdown
Build the oracle. $\theta = (\log Q, a, \varphi)$; $\hat{R}$ is the split-chain potential scale reduction and ESS the effective sample size.

```python
# Shapes: θ = (log Q, a, φ); 4 chains × 1,500 draws

# the oracle: NUTS on the full model, with the wind direction free
kernel = NUTS(model_plume_free_wind)
mcmc = MCMC(kernel, num_warmup=500, num_samples=1_500, num_chains=4)
mcmc.run(jax.random.PRNGKey(0), observed=observed, pixel_xy=pixel_xy)

# diagnostics: R̂ ≤ 1.01 and ESS ≥ 400 per parameter   [–]
summary = az.summary(az.from_numpyro(mcmc))
assert (summary["r_hat"] <= 1.01).all() and (summary["ess_bulk"] >= 400).all()

# the reference every faster step is scored against
# → (6,000,) per parameter
oracle = mcmc.get_samples()
np.savez("oracle_plume_017.npz", **oracle)
```
::::

(course-modelling-ch13)=
### 13 · Validation designs

**Core** · held out, blocked, controlled · stages 5 · Rate

A student who has seen the exam cannot be graded on it. Validation keeps some data hidden in a way that the model cannot have learned from, even by accident.

Builds on
: [11 · Twins](#course-modelling-ch11)

Concepts
: held-out observations; blocking by space, time and source; leave-one-out and its leakage; controlled releases as ground truth; validation designed before the model; scoring rules that match the question.

Trade-offs
: Blocks large enough to stop leakage leave few tests and wide error bars; small blocks give tight, optimistic scores.

Geoscience
: Hold out whole Permian facilities and whole months; score rates against controlled releases with known Q.

ML
: The same as cross-validation for structured data; the modelling view adds that the test must match the question.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: scikit-learn (GroupKFold).

In GeoStack
: GeoBench cards fix their references and splits; pipekit-evaluate runs them.

Maths for Earth Scientists
: [8 · Measurement and Error](#course-maths-m8)

Operators
: none

Scientific ML
: [16 · Validation without leakage](#course-scientific-ml-ch16); [18 · Calibration](#course-scientific-ml-ch18)

Algorithms
: none

Across scales
: Blocks must be bigger than the correlation length.
:::

:::{caution} Pitfall
Random splits on autocorrelated data; the same facility in train and test.
:::

::::{exercise} Build
:label: course-modelling-build-13
:nonumber:
Design a facility- and month-blocked validation of rates against controlled releases, and compare its score with a random split.
::::

::::{solution} course-modelling-build-13
:class: dropdown
Design a validation that cannot leak. Releases are grouped by facility and month; $e$ is the relative error against the released rate $Q_{\mathrm{true}}$.

```python
# Shapes: N_r controlled releases; groups by facility and month

# blocked split: no facility or month in both train and test
groups = releases["facility"].astype(str) + "_" + releases["month"].astype(str)
splitter = GroupKFold(n_splits=5)

# score: relative error e = (Q̂ − Q_true) / Q_true   [–]
# → (5,) per design
blocked = [
    np.median(np.abs(fit_predict(train, test) / releases.rate.iloc[test] - 1.0))
    for train, test in splitter.split(releases, groups=groups)
]
random = [
    np.median(np.abs(fit_predict(train, test) / releases.rate.iloc[test] - 1.0))
    for train, test in KFold(5, shuffle=True, random_state=0).split(releases)
]
```
::::

(course-modelling-part-5)=
## Part V · Fast without wrong

The six-step cycle: from a trusted slow method to an emulator and an amortized network, each step scored against the one before.

(course-modelling-ch14)=
### 14 · Simple model to emulator

**Core** · steps 1 and 3: pairs, then a fast stand-in · stages 3 · Air, 5 · Rate

If you ask the same slow expert the same kind of question a thousand times, eventually you hire an apprentice who has watched them. An emulator is that apprentice for a simulator.

Builds on
: [4 · Start simple](#course-modelling-ch4); [12 · The oracle](#course-modelling-ch12)

Concepts
: step 1, the simple model as a generator of $(\theta, y)$ pairs; step 3, an emulator $\hat{f}$ trained on them; what to emulate (the whole simulator, a slow component, a summary); error against the simulator; how many training pairs.

Trade-offs
: An emulator is fast inside its training range and silently wrong outside it.

Geoscience
: Four thousand simulated plumes in under a minute; an emulator at about 0.35 ms per call, 30 times faster than the simulator, scored against it on held-out pairs.

ML
: Surrogate modelling; the emulator is a regression network, judged as a model of the simulator, not of the world.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: Equinox, optax.

In GeoStack
: geonnax for the network; the operator curriculum's emulators as operators.

Maths for Earth Scientists
: [8 · Measurement and Error](#course-maths-m8)

Operators
: [11 · Reduced-order operators](#course-operators-ch11); [12 · Neural operators](#course-operators-ch12); [13 · Emulators and hybrids](#course-operators-ch13)

Scientific ML
: [4 · Networks](#course-scientific-ml-ch4); [14 · Differentiable physics](#course-scientific-ml-ch14); [15 · Hybrid models](#course-scientific-ml-ch15)

Algorithms
: none

Across scales
: An emulator's training cost is paid once; its error depends on how much of the space it saw.
:::

:::{caution} Pitfall
An emulator used outside its training range; emulator error not reported.
:::

::::{exercise} Build
:label: course-modelling-build-14
:nonumber:
Simulate 4,000 $(\theta, y)$ pairs and fit an emulator, reporting its error against the simulator at 250, 1,000 and 4,000 pairs.
::::

::::{solution} course-modelling-build-14
:class: dropdown
Steps 1 and 3 of the six-step cycle. $\theta$ are prior draws of $(Q, a, \varphi)$, $y$ the simulated enhancement maps, $f$ the simulator and $\hat{f}$ the emulator.

```python
# Shapes: N = 4,000 pairs; θ ∈ ℝ³; y ∈ ℝ^N_y

# step 1: (θ, y) pairs from the prior and the simulator
# → (N, 3), (N, N_y)
theta = prior_sample(jax.random.PRNGKey(1), n=4_000)
scenes = jax.vmap(lambda th: gaussian_plume(*th, 4.0, pixel_xy))(theta)

# step 3: emulator f̂(θ) ≈ f(θ), an MLP fitted by least squares   [ppb]
emulator = eqx.nn.MLP(3, scenes.shape[1], width_size=256, depth=3, key=key)
emulator = fit(emulator, theta[:3_500], scenes[:3_500], optax.adam(1e-3), steps=5_000)

# error against the simulator: ‖f̂ − f‖ / ‖f‖ on held-out pairs   [–]
# → ()
emulated = jax.vmap(emulator)(theta[3_500:])
rel_error = jnp.linalg.norm(emulated - scenes[3_500:]) / jnp.linalg.norm(scenes[3_500:])
```
::::

(course-modelling-ch15)=
### 15 · Emulator-based inference

**Core** · step 4: the oracle again, with the emulator inside · stages 5 · Rate

Ask the apprentice the same questions the expert answered, and compare the answers. Emulator-based inference repeats the oracle's inference with the fast stand-in, and checks the posteriors agree.

Builds on
: [12 · The oracle](#course-modelling-ch12); [14 · Simple model to emulator](#course-modelling-ch14)

Concepts
: step 4: the same sampler with $\hat{f}$ in place of $f$; shift of the posterior mean and ratio of widths against step 2; emulator error as extra noise; when to refit the emulator.

Trade-offs
: Faster sampling, with a bias exactly where the emulator is worst; adding its error to the likelihood widens the posterior honestly.

Geoscience
: The lens's example: posterior samples in about 3 s instead of a minute, with the mean shift and width ratio per parameter reported against the oracle.

ML
: Using a learned surrogate inside MCMC is common; checking it against the exact posterior is not.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: NumPyro.

In GeoStack
: plumax with an emulated transport; inferax.

Maths for Earth Scientists
: [8 · Measurement and Error](#course-maths-m8); [15 · Randomness, Hazard and Space](#course-maths-m15)

Operators
: [13 · Emulators and hybrids](#course-operators-ch13)

Scientific ML
: [11 · Inference](#course-scientific-ml-ch11); [12 · Amortized inference](#course-scientific-ml-ch12)

Algorithms
: [22 · Monte Carlo](#course-algorithms-ch22)

Across scales
: Speed-up scales with how slow the simulator is.
:::

:::{caution} Pitfall
Emulator inference trusted without comparing to the oracle.
:::

::::{exercise} Build
:label: course-modelling-build-15
:nonumber:
Rerun the oracle with the emulator inside, and report the mean shift and width ratio for each parameter.
::::

::::{solution} course-modelling-build-15
:class: dropdown
Step 4: rerun the inference with the emulator inside. $\sigma_{\mathrm{emu}}$ is the emulator's error standard deviation, added to the noise $\sigma$.

```python
# Shapes: θ = (log Q, a, φ); S = 6,000 samples

# step 4: the same model with f̂ in place of f, and its error as extra noise
# y ~ 𝒩(f̂(θ), (σ² + σ_emu²) I)   [ppb]
def model_emulated(observed):
    theta = numpyro.sample("theta", prior)
    mean = emulator(theta)
    scale = jnp.sqrt(noise_sd**2 + emulator_sd**2)
    numpyro.sample("y", dist.Normal(mean, scale), obs=observed)


fast = run_nuts(model_emulated, observed)

# against the oracle: shift of the mean in oracle sd, and ratio of widths   [–]
# → (3,) each
mean_shift = (fast["theta"].mean(0) - oracle["theta"].mean(0)) / oracle["theta"].std(0)
width_ratio = fast["theta"].std(0) / oracle["theta"].std(0)
```
::::

(course-modelling-ch16)=
### 16 · Amortized inference

**Core** · step 5: one network, every scene · stages 5 · Rate

Instead of asking the expert about each case, train someone who has seen thousands of cases to answer at a glance. Amortized inference pays for training once and answers each new scene instantly.

Builds on
: [14 · Simple model to emulator](#course-modelling-ch14); [15 · Emulator-based inference](#course-modelling-ch15)

Concepts
: step 5: a network from data to posterior summaries (mean and spread, or a full density); training on simulated $(\theta, y)$ pairs; coverage of its intervals against the oracle; where amortization fails.

Trade-offs
: Instant answers, paid for in training and in trust: the network is only as good as the simulations it saw.

Geoscience
: About 0.46 ms per scene in the lens's example; a first try with poor 90 % coverage, fixed by the improve step.

ML
: Neural posterior estimation; the same networks as any regression, judged by calibration instead of accuracy.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: Equinox, optax, NumPyro for the simulations.

In GeoStack
: geonnax networks; the gap in the stack for neural posterior estimation noted in the scientific-ML lens.

Maths for Earth Scientists
: [8 · Measurement and Error](#course-maths-m8); [15 · Randomness, Hazard and Space](#course-maths-m15)

Operators
: [12 · Neural operators](#course-operators-ch12)

Scientific ML
: [12 · Amortized inference](#course-scientific-ml-ch12); [18 · Calibration](#course-scientific-ml-ch18)

Algorithms
: [22 · Monte Carlo](#course-algorithms-ch22)

Across scales
: Amortized cost per scene is constant: it scales to an archive.
:::

:::{caution} Pitfall
An amortized network scored on accuracy, not coverage.
:::

::::{exercise} Build
:label: course-modelling-build-16
:nonumber:
Train an amortized network from scene to posterior mean and spread, and check its 90 % coverage against the oracle.
::::

::::{solution} course-modelling-build-16
:class: dropdown
Step 5: an amortized posterior. $q_\psi(\theta \mid y)$ is a Gaussian with mean $\mu_\psi(y)$ and standard deviation $\sigma_\psi(y)$ from a network with weights $\psi$; coverage is the fraction of true $\theta$ inside the 90 % interval.

```python
# Shapes: N = 20,000 training scenes; N_t = 200 test plumes with oracles

# step 5: q_ψ(θ | y) = 𝒩(μ_ψ(y), diag σ_ψ(y)²), trained on simulated (θ, y)
# loss −𝔼 log q_ψ(θ | y)   [–]
def nll(net, y_batch, theta_batch):
    mean, log_sd = jnp.split(jax.vmap(net)(y_batch), 2, axis=-1)
    return -dist.Normal(mean, jnp.exp(log_sd)).log_prob(theta_batch).sum(-1).mean()


net = fit(posterior_net, scenes, theta, nll, optax.adam(3e-4), steps=20_000)

# 90 % coverage on held-out plumes, against the oracle's truth   [–]
# → (N_t, 3) → (3,)
mean, log_sd = jnp.split(jax.vmap(net)(test_scenes), 2, axis=-1)
inside = jnp.abs(test_theta - mean) <= 1.645 * jnp.exp(log_sd)
coverage = inside.mean(0)
```
::::

(course-modelling-ch17)=
### 17 · Improve

**Core** · step 6: score every change, and when the cycle resets · stages 5 · Rate, 6 · Inventory

A team that improves only by watching the scoreboard knows which changes helped. The improve step changes one thing at a time and scores it against the step it replaces.

Builds on
: [9 · The outer loop and the hypothesis ladder](#course-modelling-ch9); [16 · Amortized inference](#course-modelling-ch16)

Concepts
: step 6: what to improve (oracle, emulator, emulator inference, amortized network, the model itself); what to score each against; how the two cycles nest (step 2 is the inner loop, step 6 the outer loop); structural change resets the fast steps.

Trade-offs
: Improving a fast step is cheap; changing the model is expensive, because every step after it must be redone and rescored.

Geoscience
: More training scenes fix the amortized coverage; freeing the wind direction (the outer loop) resets steps 3–5.

ML
: MLOps without the referee is retraining; with it, every change has a score against a trusted method.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: The course's notebooks; a results table per change.

In GeoStack
: GeoBench's results store and pipekit-evaluate hold the scores.

Maths for Earth Scientists
: [8 · Measurement and Error](#course-maths-m8)

Operators
: none

Scientific ML
: [19 · Scores and benchmarks](#course-scientific-ml-ch19)

Algorithms
: none

Across scales
: Every structural change costs the whole fast pipeline again.
:::

:::{caution} Pitfall
Several changes scored together; a structural change made without resetting the fast steps.
:::

::::{exercise} Build
:label: course-modelling-build-17
:nonumber:
Pick one change per step (more pairs, a wider prior, the wind freed) and score each against the step it replaces.
::::

::::{solution} course-modelling-build-17
:class: dropdown
Step 6: score each change against its own referee, and reset the fast steps when the model changes.

```python
# Shapes: one row per change; scored against the step it replaces

# step 6: one change at a time, each with its referee
changes = [
    ("emulator", "4,000 → 16,000 pairs", "simulator", score_emulator),
    ("amortized", "20,000 → 80,000 scenes", "oracle coverage", score_coverage),
    ("model", "wind direction freed", "compare: χ², ρ", score_misfit),
]

rows = []
for step, change, referee, score in changes:
    before, after = score(baseline[step]), score(apply_change(step, change))
    rows.append(
        dict(step=step, change=change, referee=referee, before=before, after=after)
    )
results = pd.DataFrame(rows)

# a structural change resets steps 3–5: refit emulator and amortized net, rescore
if "model" in results.step.values:
    rerun_fast_steps(new_model)
```
::::

(course-modelling-part-6)=
## Part VI · Three worked cycles

Retrieval, quantification and persistency, each taken round both cycles; the last is the capstone.

(course-modelling-ch18)=
### 18 · Worked cycle 1: retrieval

**Core** · radiance → enhancement · stages 4 · Satellite

Find the shadow before measuring the gas. The first worked cycle takes the step from what the sensor saw to how much extra methane is in each pixel.

Builds on
: [5 · The sensor is part of the model](#course-modelling-ch5); [9 · The outer loop and the hypothesis ladder](#course-modelling-ch9); [12 · The oracle](#course-modelling-ch12)

Concepts
: the question of retrieval; the first model (a matched filter with a linear absorption); what compare finds (surface-correlated bias); the structural changes (nonlinear Beer–Lambert, a background model); the referee (a full radiative-transfer retrieval).

Trade-offs
: A matched filter is fast and biased over bright and dark surfaces; a full retrieval is slow and is the referee.

Geoscience
: EMIT scenes over Permian pads: matched filter, then the cycle until enhancement maps agree with the radiative-transfer retrieval in a twin.

ML
: Learned retrievals are emulators of the referee; this cycle says what to check them against.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: JAX.

In GeoStack
: The modelling-cycle lens's retrieval example; radtrax as the referee.

Maths for Earth Scientists
: [5 · Waves and Oscillations](#course-maths-m5); [8 · Measurement and Error](#course-maths-m8)

Operators
: [4 · Transforms](#course-operators-ch4); [14 · Inverse operators](#course-operators-ch14)

Scientific ML
: [14 · Differentiable physics](#course-scientific-ml-ch14); [15 · Hybrid models](#course-scientific-ml-ch15)

Algorithms
: [13 · Spectral algorithms](#course-algorithms-ch13)

Across scales
: From one scene to the archive of a sensor.
:::

:::{caution} Pitfall
A retrieval tuned on the scenes it is evaluated on.
:::

::::{exercise} Build
:label: course-modelling-build-18
:nonumber:
Take a Permian EMIT scene round both cycles, from matched filter to a retrieval that agrees with the referee in a twin.
::::

::::{solution} course-modelling-build-18
:class: dropdown
Worked cycle 1, retrieval. $\hat{\alpha}_{\mathrm{MF}}$ is the matched-filter enhancement, $\hat{\alpha}_{\mathrm{RT}}$ the radiative-transfer retrieval used as referee, $\rho_s$ the surface albedo and $k$ the absorption coefficient.

```python
# Shapes: N_y pixels; N_λ channels

# first model: linear matched filter α̂_MF   [ppb]
# → (N_y,)
first = matched_filter(radiance, background_mean, background_cov, target_signature)

# compare against the referee in a twin: the full RT retrieval α̂_RT   [ppb]
# → (N_y,)
referee = rt_retrieval(radiance, surface_reflectance)
residual = first - referee

# systematic? bias correlated with surface albedo ρ_s   [–]
# → ()
bias_albedo_corr = jnp.corrcoef(residual, albedo)[0, 1]

# outer loop: nonlinear Beer–Lambert, T = exp(−k α), then compare again
second = iterative_matched_filter(radiance, background_mean, background_cov, absorption)
```
::::

(course-modelling-ch19)=
### 19 · Worked cycle 2: quantification

**Core** · enhancement → rate · stages 5 · Rate

Knowing how dark the shadow is, how big is the leak? The second worked cycle turns a plume's enhancement map into a rate with an honest interval.

Builds on
: [9 · The outer loop and the hypothesis ladder](#course-modelling-ch9); [12 · The oracle](#course-modelling-ch12); [17 · Improve](#course-modelling-ch17)

Concepts
: the question of quantification; the first model (a steady plume in the forecast wind); compare (the lobes of a wrong wind); the outer loop (wind direction free, then puffs); the referee (controlled releases and an oracle per plume).

Trade-offs
: Integrated-mass methods are robust and coarse; plume inversions are sharp and depend on the wind model.

Geoscience
: One Permian plume taken round both cycles: the misfit found, the wind freed, the oracle, emulator and amortized network checked against it.

ML
: Amortized rate networks are fast; this cycle is how they earn trust.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: JAX, NumPyro.

In GeoStack
: The modelling-cycle lens's quantification example; plumax.

Maths for Earth Scientists
: [8 · Measurement and Error](#course-maths-m8); [14 · Heat and Diffusion](#course-maths-m14); [15 · Randomness, Hazard and Space](#course-maths-m15)

Operators
: [7 · Solution operators](#course-operators-ch7); [14 · Inverse operators](#course-operators-ch14)

Scientific ML
: [8 · Estimation](#course-scientific-ml-ch8); [11 · Inference](#course-scientific-ml-ch11); [12 · Amortized inference](#course-scientific-ml-ch12)

Algorithms
: [22 · Monte Carlo](#course-algorithms-ch22)

Across scales
: From one plume to every detection of a year.
:::

:::{caution} Pitfall
A rate defended without the wind's uncertainty in it.
:::

::::{exercise} Build
:label: course-modelling-build-19
:nonumber:
Take one Permian plume round both cycles, from Model 1 to a defended rate with oracle, emulator and amortized network.
::::

::::{solution} course-modelling-build-19
:class: dropdown
Worked cycle 2, quantification, taken round both cycles in a few calls to helpers from earlier chapters. $\hat{Q}$ is the defended rate.

```python
# Shapes: one plume; θ = (log Q, a, φ); the whole cycle in six lines

# modelling cycle: Model 1 fails compare; Model 2 (φ free) passes
verdict_1 = compare(observed, fit_map(model_plume_fixed_wind, observed))
verdict_2 = compare(observed, fit_map(model_plume_free_wind, observed))

# six-step cycle on Model 2: oracle, emulator, emulator inference, amortized
oracle = run_nuts(model_plume_free_wind, observed)
emulator = fit_emulator(simulate_pairs(n=4_000))
fast = run_nuts(emulated(model_plume_free_wind, emulator), observed)
amortized = posterior_net(observed)

# the defended rate: Q̂ with its 90 % interval from the oracle   [kg h⁻¹]
# → (3,)
rate_interval = jnp.percentile(jnp.exp(oracle["theta"][:, 0]), jnp.array([5, 50, 95]))
```
::::

(course-modelling-ch20)=
### 20 · Worked cycle 3: persistency (capstone)

**Core** · rates → a year · stages 2 · Leak, 6 · Inventory

A leak seen on Tuesday may be gone by Friday. The third worked cycle asks how often a source leaks and how much in a year, from detections and the overpasses that saw nothing.

Builds on
: [13 · Validation designs](#course-modelling-ch13); [17 · Improve](#course-modelling-ch17); [19 · Worked cycle 2: quantification](#course-modelling-ch19)

Concepts
: the question of persistence; the first model (a Poisson process of leaks); compare (bursts the Poisson model cannot make); the outer loop (a thinned, marked renewal or self-exciting process); the referee (a twin with known persistence, then inventories).

Trade-offs
: Counting only detections overstates persistence; ignoring missed overpasses understates it.

Geoscience
: A year of Permian overpasses per source, with detection probability as a function of rate, gives persistence, wait time and an annual total with an interval.

ML
: Event models of the same shape appear in recommender and reliability work; here detection probability thins them.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: NumPyro.

In GeoStack
: `plumax.population` for detection probability and persistency; the modelling-cycle lens's persistency example.

Maths for Earth Scientists
: [9 · Cyclicity and Climate](#course-maths-m9); [15 · Randomness, Hazard and Space](#course-maths-m15)

Operators
: [8 · Covariance and point processes](#course-operators-ch8)

Scientific ML
: [7 · Model families](#course-scientific-ml-ch7); [20 · Decisions](#course-scientific-ml-ch20)

Algorithms
: [10 · Irregular time](#course-algorithms-ch10); [22 · Monte Carlo](#course-algorithms-ch22)

Across scales
: From one source to the basin's inventory.
:::

:::{caution} Pitfall
Persistence from detections alone; missed overpasses treated as absences of a leak.
:::

::::{exercise} Build
:label: course-modelling-build-20
:nonumber:
Take a year of one source's overpasses round both cycles and report persistence, wait time and an annual total with intervals.
::::

::::{solution} course-modelling-build-20
:class: dropdown
Worked cycle 3, persistency, the capstone. $\lambda$ is a Poisson leak rate, $\Delta t$ the gap between overpasses, $p_{\mathrm{on}}$ the fraction of overpasses at which the source is emitting, $Q \sim \mathrm{LogNormal}(\mu_Q, s_Q)$ the rate when on, $P_d(Q)$ the detection probability of a leak of rate $Q$, and $M$ the annual total.

```python
# Shapes: N_o overpasses of one source in a year; detections a subset

# first model: leaks as a Poisson process with rate λ, every leak detected
# P(detect) = 1 − exp(−λ Δt)   [–]
# second model: P(detect | on, Q) = P_d(Q), Q ~ LogNormal: thinned and marked
def model_persistency(detected, rate_hat, gap_days):
    on_fraction = numpyro.sample("p_on", dist.Beta(1.0, 1.0))
    log_q_mean = numpyro.sample("mu_q", dist.Normal(jnp.log(300.0), 1.0))
    log_q_sd = numpyro.sample("sd_q", dist.HalfNormal(1.0))
    # P(detected) = p_on 𝔼_Q[P_d(Q)]   [–]
    p_seen = on_fraction * expected_detection(log_q_mean, log_q_sd, detection_curve)
    numpyro.sample("d", dist.Bernoulli(p_seen), obs=detected)


# annual total M = p_on 𝔼[Q] × 8,760 h   [t yr⁻¹] = [–] [kg h⁻¹] [h] / 1,000
posterior = run_nuts(model_persistency, detected, rate_hat, gap_days)
```
::::

(course-modelling-paths)=
## Connections and paths

What each chapter builds on; nothing depends on a later chapter. The first route is the core course; the others serve particular readers.

Core course
: All chapters in order. [0](#course-modelling-ch0) → [1](#course-modelling-ch1) → [2](#course-modelling-ch2) → [3](#course-modelling-ch3) → [4](#course-modelling-ch4) → [5](#course-modelling-ch5) → [6](#course-modelling-ch6) → [7](#course-modelling-ch7) → [8](#course-modelling-ch8) → [9](#course-modelling-ch9) → [10](#course-modelling-ch10) → [11](#course-modelling-ch11) → [12](#course-modelling-ch12) → [13](#course-modelling-ch13) → [14](#course-modelling-ch14) → [15](#course-modelling-ch15) → [16](#course-modelling-ch16) → [17](#course-modelling-ch17) → [18](#course-modelling-ch18) → [19](#course-modelling-ch19) → [20](#course-modelling-ch20)

The modelling cycle only
: The outer and inner loops, without the fast steps. [0](#course-modelling-ch0) → [1](#course-modelling-ch1) → [2](#course-modelling-ch2) → [3](#course-modelling-ch3) → [4](#course-modelling-ch4) → [5](#course-modelling-ch5) → [6](#course-modelling-ch6) → [7](#course-modelling-ch7) → [8](#course-modelling-ch8) → [9](#course-modelling-ch9) → [10](#course-modelling-ch10)

The six-step cycle only
: From a trusted method to a fast one. [4](#course-modelling-ch4) → [8](#course-modelling-ch8) → [11](#course-modelling-ch11) → [12](#course-modelling-ch12) → [14](#course-modelling-ch14) → [15](#course-modelling-ch15) → [16](#course-modelling-ch16) → [17](#course-modelling-ch17)

For a GeoBench card
: What a card needs from its method. [0](#course-modelling-ch0) → [7](#course-modelling-ch7) → [11](#course-modelling-ch11) → [12](#course-modelling-ch12) → [13](#course-modelling-ch13) → [17](#course-modelling-ch17)

:::{table} What each chapter builds on and what builds on it.
:label: tbl-course-modelling-dependencies
| Chapter | Builds on | Feeds |
| --- | --- | --- |
| [0 · Question first](#course-modelling-ch0) | — | 1, 2 |
| [1 · The modelling cycle](#course-modelling-ch1) | 0 | 3, 4 |
| [2 · Dimensional analysis and scaling](#course-modelling-ch2) | 0 | 3, 4 |
| [3 · Budgets and conservation](#course-modelling-ch3) | 1, 2 | — |
| [4 · Start simple](#course-modelling-ch4) | 1, 2 | 5, 14 |
| [5 · The sensor is part of the model](#course-modelling-ch5) | 4 | 6, 18 |
| [6 · Error models](#course-modelling-ch6) | 5 | 7 |
| [7 · Compare: random or systematic?](#course-modelling-ch7) | 6 | 8, 9 |
| [8 · The inner loop](#course-modelling-ch8) | 7 | 9, 10, 11, 12 |
| [9 · The outer loop and the hypothesis ladder](#course-modelling-ch9) | 7, 8 | 17, 18, 19 |
| [10 · Identifiability and sensitivity](#course-modelling-ch10) | 8 | — |
| [11 · Twins](#course-modelling-ch11) | 8 | 12, 13 |
| [12 · The oracle](#course-modelling-ch12) | 8, 11 | 14, 15, 18, 19 |
| [13 · Validation designs](#course-modelling-ch13) | 11 | 20 |
| [14 · Simple model to emulator](#course-modelling-ch14) | 4, 12 | 15, 16 |
| [15 · Emulator-based inference](#course-modelling-ch15) | 12, 14 | 16 |
| [16 · Amortized inference](#course-modelling-ch16) | 14, 15 | 17 |
| [17 · Improve](#course-modelling-ch17) | 9, 16 | 19, 20 |
| [18 · Worked cycle 1: retrieval](#course-modelling-ch18) | 5, 9, 12 | — |
| [19 · Worked cycle 2: quantification](#course-modelling-ch19) | 9, 12, 17 | 20 |
| [20 · Worked cycle 3: persistency (capstone)](#course-modelling-ch20) | 13, 17, 19 | — |
:::

(course-modelling-boundary)=
## Where this course stops and the others start

This course owns the decisions: which model, which loop, which referee. The other theory courses own the objects and the methods.

:::{table} Where this course stops and the others start.
:label: tbl-course-modelling-boundary
| Course | It covers | This course covers |
| --- | --- | --- |
| **Maths for Earth Scientists** | the mathematics of models: ODEs, PDEs, probability, inverse problems | choosing, testing and revising a model |
| **Operators** | what a model is made of: forward, solution and learned operators | when each is good enough for the question |
| **Numerical methods** | how a model is discretised and solved | whether the solve's error matters for the question |
| **Scientific ML** | how inference, emulators and amortized networks work (chapters 11, 12, 14, 15) | when to use them, and what referees them |
| **GeoBench** | the cards, references and scores | the cycle a card's method goes through |
:::

(course-modelling-capstone)=
## Capstone: a Permian year, round both cycles

Your {term}`capstone` is this course's row in the methane {term}`campaign`(#campaign-methane): six pieces, one per phase, from a first look at the archive to persistence, each built on the phase before. The project below is where the row ends up. The course also has a row in the [land-extremes campaign](#campaign-land-extremes) and the [ocean-surface campaign](#campaign-ocean-surface).

::::{exercise} a Permian year, round both cycles
:label: course-modelling-capstone-project
:nonumber:
Take one Permian source from a question to an annual total you can defend: every model choice written down, every structural change justified by a systematic misfit, every fast method scored against a slow one you trust. It is the modelling part of the maths course's capstone, [The Permian Methane Budget](#course-maths-capstone), and the cycle every GeoBench card's method goes through. The [capstone bank](#course-capstone-bank) has four more, one per GeoStack application.

- **Question.** The three Permian questions written as specifications (0), with the scales and dimensionless numbers that bound the first model (2).
- **First model.** A budget and a steady plume with the sensor and an error model (3–6), taken round the modelling cycle until the misfit is noise (7–10).
- **Referee.** The rate inversion scored on three rungs of the twin ladder, with an oracle per plume and a blocked validation against controlled releases (11–13).
- **Fast.** Emulator, emulator inference and an amortized network, each scored against the oracle, with one improve step (14–17).
- **A year.** One source's persistence and annual total from its overpasses, detections and misses (20).

Deliverable: a model log (one row per lap: what compare found, what changed, the score before and after), the oracle and fast posteriors side by side, and the annual total with its interval. Data: synthetic twins first; then UNEP Eye on Methane (MARS), Carbon Mapper and NASA EMIT, with ERA5 winds and published controlled releases.
::::

(course-modelling-further-reading)=
## Further reading in GeoStack

- **The docs:** the [data-engineering lens](#lens-data-engineering), the [five lenses](#lens-five-lenses) and the [application stack](#app-application-stack).
- **The whole set:** [Maths for Earth Scientists](#course-maths), [geospatial foundations](#course-geospatial), [operators](#course-operators), [numerical methods](#course-numerical-methods), **mathematical modelling**, [scientific ML](#course-scientific-ml), [data structures](#course-data-structures), [algorithms](#course-algorithms), [databases](#course-databases), [orchestration](#course-orchestration), [engineering](#course-engineering), [visualisation & communication](#course-visualisation) and [geo-apps & serving](#course-geo-apps); all of them on the [course overview](#course-hub).

:::{admonition} Sources and status
:class: dropdown
From the artifact "Mathematical modelling: from a question to a model you can defend", draft of 5 December 2026, converted on 8 December 2026.
Every section, chapter, table and sketch of the artifact is here, in the artifact's order; the chapter cards' fields keep their wording.
Changed in conversion: the stage track and chapter chips became text and cross-references; the running-example scene, the same as Maths for Earth Scientists', is embedded from that page; "How to read a chapter card" describes this page's layout; the build steps became exercises and their sketches folded solutions.
Not linked, because their pages are not on this site yet: nothing.
The sketches' library calls are unchecked against any version and nothing in them was run, as the artifact says.
:::
