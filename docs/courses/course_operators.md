---
title: "Operators: the parts every forward model, learned model and inversion is built from"
subtitle: "GeoStack · course 3 of 13 · 5 December 2026"
short_title: "3 · Operators"
description: "Scientific-computing and machine-learning workflows are compositions of a few kinds of operator. Part I sorts the core operators by what they do to a function, with linearity, randomness, equivariance and causality as properties every chapter discusses. Part II builds composite operators from them, Part III approximates and learns those composites, and Part IV runs them backwards. The running example is the Permian plume from Maths for Earth Scientists: one retrieval from one shortwave-infrared scene, written as a chain of operators with an adjoint running back up it, then the source's persistence across many overpasses. This is the course form of the operator lens; its coverage of GeoStack and its list of gaps are kept below."
label: "course-operators"
date: "2026-12-05"
keywords: ["operators", "adjoints", "composition", "inverse problems", "methane"]
numbering:
  figure: true
  table: true
  equation: true
---

+++ {"part": "abstract"}

Scientific-computing and machine-learning workflows are compositions of a few kinds of operator. Part I sorts the core operators by what they do to a function, with linearity, randomness, equivariance and causality as properties every chapter discusses. Part II builds composite operators from them, Part III approximates and learns those composites, and Part IV runs them backwards. The running example is the Permian plume from Maths for Earth Scientists: one retrieval from one shortwave-infrared scene, written as a chain of operators with an adjoint running back up it, then the source's persistence across many overpasses. This is the course form of the operator lens; its coverage of GeoStack and its list of gaps are kept below.

+++

(course-operators-running-example)=
## The running example: follow the methane

The same story as [Maths for Earth Scientists](#course-maths). Somewhere under West Texas, gas that has sat in rock for millions of years finds a crack, a loose valve, a tank hatch left open. It slips into the wind, invisible. Hundreds of kilometres up, a satellite catches the faint shadow it casts in sunlight. Between the leak and the pixel sit six operators: a plume, Beer–Lambert, a spectral response, a blur, a sampling and a restriction. This course names each one, says what it does to a function, and runs the chain backwards to the rate.

The scene and its six {term}`stages <stage>` are those of [Maths for Earth Scientists](#course-maths):

```{embed} #fig-course-maths-scene
```


:::{table} The six stages of the running example, and the chapters that serve each.
:label: tbl-course-operators-stages
| Stage | What has to be right | Chapters |
| --- | --- | --- |
| 1 · Rock | Gas packed into reservoir pores at hundreds of atmospheres |  |
| 2 · Leak | Which facility, how often, and does it flicker on and off? | [8](#course-operators-ch8) |
| 3 · Air | The wind stretches the gas into a plume | [0](#course-operators-ch0), [2](#course-operators-ch2), [3](#course-operators-ch3), [7](#course-operators-ch7), [9](#course-operators-ch9), [10](#course-operators-ch10), [11](#course-operators-ch11), [12](#course-operators-ch12), [13](#course-operators-ch13) |
| 4 · Satellite | Sunlight crosses the plume twice; a faint shadow at 2.3 µm | [1](#course-operators-ch1), [3](#course-operators-ch3), [4](#course-operators-ch4), [5](#course-operators-ch5), [6](#course-operators-ch6), [9](#course-operators-ch9) |
| 5 · Rate | Kilograms per hour, with an honest error bar | [0](#course-operators-ch0), [1](#course-operators-ch1), [14](#course-operators-ch14), [15](#course-operators-ch15) |
| 6 · Inventory | Seen on some passes, missed on others: the annual total | [3](#course-operators-ch3), [5](#course-operators-ch5), [8](#course-operators-ch8), [15](#course-operators-ch15) |
:::

Running-example data: [UNEP Eye on Methane (MARS)](https://methanedata.unep.org) plumes, sources and persistence; the [Carbon Mapper data portal](https://data.carbonmapper.org/); [NASA EMIT](https://earth.jpl.nasa.gov/emit/); Sentinel-2 and TROPOMI on [Copernicus](https://sentinels.copernicus.eu/).

(course-operators-contents)=
## Sixteen chapters and a capstone

Read top to bottom: each chapter builds on the ones above it; choose a row to go to its chapter.

(fig-course-operators-contents)=
::::{div}
:class: gs-figure

<div class="gs-co-strata" aria-label="Chapters in order">
<a class="gs-co-layer gs-co-lin" href="#course-operators-ch0"><span class="gs-co-n">0</span><span class="gs-co-lt"><span class="gs-co-lname">Operator properties</span><span class="gs-co-lshort">linear, bounded, compact, equivariant, causal, random</span></span><span class="gs-co-lneeds">start here</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-operators-ch1"><span class="gs-co-n">1</span><span class="gs-co-lt"><span class="gs-co-lname">Linear structure</span><span class="gs-co-lshort">matrices, decompositions, projections, constraints</span></span><span class="gs-co-lneeds">builds on 0</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-operators-ch2"><span class="gs-co-n">2</span><span class="gs-co-lt"><span class="gs-co-lname">Local: differential operators</span><span class="gs-co-lshort">on grids, meshes and graphs</span></span><span class="gs-co-lneeds">builds on 0</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-operators-ch3"><span class="gs-co-n">3</span><span class="gs-co-lt"><span class="gs-co-lname">Non-local: integral operators</span><span class="gs-co-lshort">quadrature, convolution, Monte Carlo, memory</span></span><span class="gs-co-lneeds">builds on 0</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-operators-ch4"><span class="gs-co-n">4</span><span class="gs-co-lt"><span class="gs-co-lname">Change of basis: transforms</span><span class="gs-co-lshort">Fourier, Laplace and Z, wavelets, Radon</span></span><span class="gs-co-lneeds">builds on 1, 3</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-operators-ch5"><span class="gs-co-n">5</span><span class="gs-co-lt"><span class="gs-co-lname">Change of domain</span><span class="gs-co-lshort">sampling and interpolation, restriction and prolongation, coordinates</span></span><span class="gs-co-lneeds">builds on 1, 3</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-operators-ch6"><span class="gs-co-n">6</span><span class="gs-co-lt"><span class="gs-co-lname">Nonlinear operators and linearisation</span><span class="gs-co-lshort">pointwise maps, composition, Jacobians, fixed points</span></span><span class="gs-co-lneeds">builds on 1, 2</span></a>
<a class="gs-co-layer gs-co-sol" href="#course-operators-ch7"><span class="gs-co-n">7</span><span class="gs-co-lt"><span class="gs-co-lname">Solution operators and propagators</span><span class="gs-co-lshort">Green's operators, flow maps, resolvents, Koopman</span></span><span class="gs-co-lneeds">builds on 2, 3, 6</span></a>
<a class="gs-co-layer gs-co-sol" href="#course-operators-ch8"><span class="gs-co-n">8</span><span class="gs-co-lt"><span class="gs-co-lname">Covariance, probability and point-process operators</span><span class="gs-co-lshort">kernels, SPDEs, ensembles, expectations, point processes</span></span><span class="gs-co-lneeds">builds on 1, 3</span></a>
<a class="gs-co-layer gs-co-sol" href="#course-operators-ch9"><span class="gs-co-n">9</span><span class="gs-co-lt"><span class="gs-co-lname">Composition, splitting and coupling</span><span class="gs-co-lshort">Lie–Trotter, Strang, projection methods, coupled systems</span></span><span class="gs-co-lneeds">builds on 7</span></a>
<a class="gs-co-layer gs-co-sol" href="#course-operators-ch10"><span class="gs-co-n">10</span><span class="gs-co-lt"><span class="gs-co-lname">Coarse-graining and closures</span><span class="gs-co-lshort">filters, subgrid terms, homogenisation, memory</span></span><span class="gs-co-lneeds">builds on 7, 9</span></a>
<a class="gs-co-layer gs-co-lrn" href="#course-operators-ch11"><span class="gs-co-n">11</span><span class="gs-co-lt"><span class="gs-co-lname">Reduced-order operators</span><span class="gs-co-lshort">POD, reduced bases, DMD, tensor decompositions</span></span><span class="gs-co-lneeds">builds on 1, 7</span></a>
<a class="gs-co-layer gs-co-lrn" href="#course-operators-ch12"><span class="gs-co-n">12</span><span class="gs-co-lt"><span class="gs-co-lname">Neural operators</span><span class="gs-co-lshort">FNO, DeepONet, graph message passing, equivariant networks</span></span><span class="gs-co-lneeds">builds on 3, 4, 7</span></a>
<a class="gs-co-layer gs-co-lrn" href="#course-operators-ch13"><span class="gs-co-n">13</span><span class="gs-co-lt"><span class="gs-co-lname">Emulators and hybrid models</span><span class="gs-co-lshort">learned closures, physics in the loop</span></span><span class="gs-co-lneeds">builds on 10, 12</span></a>
<a class="gs-co-layer gs-co-inv" href="#course-operators-ch14"><span class="gs-co-n">14</span><span class="gs-co-lt"><span class="gs-co-lname">Inverse operators and regularisation</span><span class="gs-co-lshort">pseudo-inverses, priors, assimilation, tomography</span></span><span class="gs-co-lneeds">builds on 6, 8</span></a>
<a class="gs-co-layer gs-co-inv" href="#course-operators-ch15"><span class="gs-co-n">15</span><span class="gs-co-lt"><span class="gs-co-lname">Optimisation as an operator</span><span class="gs-co-lshort">argmin maps, implicit derivatives, bilevel problems</span></span><span class="gs-co-lneeds">builds on 6, 14</span></a>
<a class="gs-co-layer gs-co-cap" href="#course-operators-capstone"><span class="gs-co-n">C</span><span class="gs-co-lt"><span class="gs-co-lname">the plume as one composition</span><span class="gs-co-lshort">The capstone</span></span><span class="gs-co-lneeds">builds on every chapter</span></a>
</div>

<div class="gs-legend" aria-label="Parts">
<div><span class="gs-chip gs-co-lin"></span><span class="gs-who">Part I · Core operators</span></div>
<div><span class="gs-chip gs-co-sol"></span><span class="gs-who">Part II · Composite operators</span></div>
<div><span class="gs-chip gs-co-lrn"></span><span class="gs-who">Part III · Approximating and learning operators</span></div>
<div><span class="gs-chip gs-co-inv"></span><span class="gs-who">Part IV · Inverting operators</span></div>
<div><span class="gs-chip gs-co-cap"></span><span class="gs-who">Capstone</span></div>
</div>

:::{div}
:class: gs-figcap
The chapters and the capstone in reading order, coloured by part; the right-hand column names the chapters each one builds on.
:::
::::

(course-operators-chain)=
## The chain

(fig-course-operators-chain)=
:::::{div}
:class: gs-figure

::::{div}
:class: gs-flow gs-co-chain

:::{div}
:class: gs-step gs-co-step gs-co-pro
{span .gs-name}`Emission rate $Q$` {span .gs-q}`$Q$ in $\text{kg s}^{-1}$, the unknown`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-sol
{span .gs-name}`Plume Green's operator $\mathcal{G}$` {span .gs-lvl}`ch. 7, 10` {span .gs-q}`$\Delta\Omega(x) = \int G(x, x')  q(x')  \mathrm{d}A'$`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-lin
{span .gs-name}`Beer–Lambert $\mathcal{N}_{\mathrm{BL}}$` {span .gs-lvl}`ch. 6` {span .gs-q}`$L = L_0 \exp(-A\sigma\Delta\Omega/M)$`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-lin
{span .gs-name}`Spectral response $\mathcal{C}_{\mathrm{SRF}}$` {span .gs-lvl}`ch. 3` {span .gs-q}`$L_b = \int r_b L \mathrm{d}\nu / \int r_b \mathrm{d}\nu$`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-lin
{span .gs-name}`Point-spread blur $\mathcal{B}$` {span .gs-lvl}`ch. 3` {span .gs-q}`$\mathcal{B}f = k \star f$`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-lin
{span .gs-name}`Sampling and restriction $\mathcal{S}$` {span .gs-lvl}`ch. 5` {span .gs-q}`$\mathbf{R} = c\mathbf{P}^\top$, 20 m → 60 m`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-lin
{span .gs-name}`Matched filter` {span .gs-lvl}`ch. 1, 8` {span .gs-q}`$\hat{\alpha} = t^\top \Sigma^{-1} (y - \mu)  /  t^\top \Sigma^{-1} t$`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-inv
{span .gs-name}`Inversion` {span .gs-lvl}`ch. 14, 15` {span .gs-q}`$\hat{Q} = \arg\min_Q \mathcal{J}(Q)$`
:::

<div class="gs-arrow"></div>
<div class="gs-co-handover">repeated over every overpass of the same source</div>
<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-comp gs-step-dashed
{span .gs-name}`Persistence across overpasses` {span .gs-lvl}`ch. 3, 5, 8` {span .gs-q}`$\lambda_{\mathrm{obs}}(t, q) = P_d(q, t) \lambda(t) f(q)$`
:::
::::

:::{div}
:class: gs-figcap
The first six boxes are the forward model of one scene; the last two run it backwards, with the adjoints of the chain giving the gradient in Q. The box below gathers many overpasses into the source's persistence. Each box carries the chapter that explains it; a learned emulator (Part III) can replace any one box.
The dashed box is where this course hands over.
:::
:::::

(course-operators-how-to-read)=
## How to read a chapter

The chain above is the Permian retrieval as operators, from the emission rate to the inversion. Each box names the chapter that teaches it; every card names its operators\' properties and adjoints.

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

**core** chapters form the course; reduced-order operators and optimisation as an operator are electives.

Every card says where its topic stands in GeoStack today (detail in the coverage table), and links the maths modules, scientific-ML, algorithms and modelling chapters it touches.

(course-operators-composition)=
## Composition is the skill

Knowing each operator matters less than knowing which to apply, in what order and with what parameters. The plume forward model of one scene, written as one composition, is

$$
\mathbf{y} = \mathcal{S} \circ \mathcal{B} \circ \mathcal{C}_\text{SRF} \circ \mathcal{N}_\text{BL} \circ \mathcal{G}(Q) + \boldsymbol{\varepsilon}
$$

Q is the emission rate ($\text{kg s}^{-1}$), $\mathcal{G}$ the plume's Green's operator (chapter 7) giving the column enhancement $\Delta\Omega$, $\mathcal{N}_{\mathrm{BL}}$ Beer–Lambert (6), $\mathcal{C}_{\mathrm{SRF}}$ the spectral response and $\mathcal{B}$ the point-spread blur (3), $\mathcal{S}$ the sampling and restriction (5), and $\varepsilon$ the noise with covariance $R$ (8). The retrieval is chapter 14: the chain's adjoints, applied in reverse, give the gradient in Q.

- **Order matters (chapter 9).** Sampling before or after the spectral convolution gives different radiances, and the matched filter is valid only where $\mathcal{N}_{\mathrm{BL}}$ is close to linear.
- **Linear structure buys speed (chapter 1).** Every map in the chain but $\mathcal{N}_{\mathrm{BL}}$ is linear; kept as operators with adjoints, the inversion is affordable.
- **Properties decide what can be inverted (chapter 0).** $\mathcal{G}$ is compact, so a field of sources is ill-posed; one point source at a known position is one number.
- **Observation thins what is seen (chapters 5 and 8).** Overpasses, clouds and $P_d(q)$ remove small events, so detections overstate a source's mean rate and understate its total mass.
- **Scale decides what must be modelled (chapter 10).** $\sigma_y(x)$ is a closure for eddies the model never resolves.
- **The hybrid future swaps one box at a time (Part III).** An emulator or neural operator for $\mathcal{G}$, a learned closure for $\sigma_y$, a network for the whole inverse; physics stays where it is cheap and trusted.

(course-operators-toolbox)=
## The reference toolbox

The libraries the sketches use; the stack\'s own operator libraries first.

:::{table} The reference toolbox.
:label: tbl-course-operators-toolbox
| Tool | Role | Use |
| --- | --- | --- |
| **JAX** | Autodiff, jvp and vjp, vmap | Every adjoint in the course. |
| **lineax** | Linear operators and solves | Matrix-free operators with transposes. |
| **functax and integrix** | Bases, transforms, interpolation, quadrature, time marching | The stack's operator libraries. |
| **gaussx and kernellib** | Covariance operators, SPDE precisions, Kalman filters | Chapter 8. |
| **geonnax** | Neural operators | Chapter 12. |
| **argminax and vardax** | Argmin maps, implicit adjoints, assimilation | Chapters 14 and 15. |
:::

(course-operators-steps)=
## Where GeoStack meets this course

The stack\'s shelves and the chapters that use them; the coverage table below goes topic by topic.

:::{table} Where GeoStack meets this course.
:label: tbl-course-operators-steps
| Part of the stack | Where | Chapters | What this course adds |
| --- | --- | --- | --- |
| describe | **functax, kernellib** | [1](#course-operators-ch1), [4](#course-operators-ch4), [5](#course-operators-ch5), [8](#course-operators-ch8) | Bases, transforms, interpolation, kernels. |
| integrate and march | **integrix, diffrax, gridax** | [2](#course-operators-ch2), [3](#course-operators-ch3), [7](#course-operators-ch7), [9](#course-operators-ch9) | Quadrature, expectations, flow maps. |
| uncertainty | **gaussx, pyrox, `plumax.population`** | [8](#course-operators-ch8) | Covariances and point processes. |
| learn | **geonnax, `sesmax_param`** | [10](#course-operators-ch10), [13](#course-operators-ch13) | Neural operators and closures. |
| invert | **vardax, filterax, argminax** | [14](#course-operators-ch14), [15](#course-operators-ch15) | Assimilation and argmin maps. |
| No home yet | **F1–F4, I1–I4 in the missing-operators design; ROM, DeepONet, splitting composer, Koopman** | [3](#course-operators-ch3), [5](#course-operators-ch5), [7](#course-operators-ch7), [9](#course-operators-ch9), [11](#course-operators-ch11), [12](#course-operators-ch12) | See "What's missing". |
:::

(course-operators-trad)=
## From a traditional course to our chapters

Where each topic of a standard functional-analysis, numerical-PDE, inverse-problems or operator-learning course lands here, with a free resource to read alongside.

:::{table} From a traditional course to our chapters.
:label: tbl-course-operators-trad
| Traditional topic | Here | Free resource |
| --- | --- | --- |
| Linear algebra and operator properties | [0](#course-operators-ch0), [1](#course-operators-ch1) | [Strang, Linear Algebra (MIT OpenCourseWare 18.06)](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/) |
| Spectral methods and transforms | [2](#course-operators-ch2), [4](#course-operators-ch4) | [Boyd, Chebyshev and Fourier Spectral Methods](https://depts.washington.edu/ph506/Boyd.pdf) |
| Integral equations and inverse problems | [3](#course-operators-ch3), [14](#course-operators-ch14) | [Tarantola, Inverse Problem Theory](https://www.ipgp.fr/~tarantola/Files/Professional/Books/InverseProblemTheory.pdf) |
| SDEs, propagators and filters | [7](#course-operators-ch7), [8](#course-operators-ch8) | [Särkkä and Solin, Applied Stochastic Differential Equations](https://users.aalto.fi/~asolin/sde-book/sde-book.pdf) |
| Gaussian processes as covariance operators | [8](#course-operators-ch8) | [Rasmussen and Williams, Gaussian Processes for Machine Learning](https://gaussianprocess.org/gpml/) |
| Point processes | [8](#course-operators-ch8) | [Rasmussen, Temporal point processes and the conditional intensity function (2018)](https://arxiv.org/abs/1806.00221) |
| Reduced-order models and DMD | [11](#course-operators-ch11) | [Brunton and Kutz, Data-Driven Science and Engineering](http://databookuw.com/) |
| Neural operators | [12](#course-operators-ch12) | [Kovachki et al., Neural Operator: learning maps between function spaces (2021)](https://arxiv.org/abs/2108.08481) |
| DeepONet | [12](#course-operators-ch12) | [Lu et al., DeepONet (2019)](https://arxiv.org/abs/1910.03193) |
| Implicit differentiation and bilevel problems | [15](#course-operators-ch15) | [Blondel et al., Efficient and modular implicit differentiation (2021)](https://arxiv.org/abs/2105.15183) |
| Change of domain, splitting, closures, hybrids | [5](#course-operators-ch5), [6](#course-operators-ch6), [9](#course-operators-ch9), [10](#course-operators-ch10), [13](#course-operators-ch13) |  |
:::

(course-operators-code-conventions)=
## Code conventions

Each card's sketch is its build step on the Permian plume: a paragraph defining every symbol, a shapes header, then above each line the equation it computes in Unicode with its units in brackets, as in `# ΔΩ = Σ_z Δn(z) Δz [mol m⁻²]`, and the shape it produces. `gaussian_plume(rate, spread, wind_dir, wind_speed, pixel_xy)` is the steady plume written in the modelling course (chapter 4); other helpers the sketches name are left for the student. Every operator is checked against its adjoint by a dot-product test. Library calls use public APIs unchecked against any version; nothing has been run. `[–]` marks a dimensionless quantity.

```{code-block} python
:caption: The imports every sketch assumes.
import einx
import equinox as eqx
import jax
import jax.numpy as jnp
import lineax as lx
import numpyro.distributions as dist
from jaxtyping import Array, Complex

import argminax
```

(course-operators-part-1)=
## Part I · Core operators

Chapter 0 gives the vocabulary for judging any operator. Chapters 1 to 5 sort operators by what they do to a function: give it linear structure, act locally, act non-locally, change its basis, or change its domain. Chapter 6 covers what breaks linearity and how to linearise it again.

(course-operators-ch0)=
### 0 · Operator properties

**Core** · linear, bounded, compact, equivariant, causal, random · stages 3 · Air, 5 · Rate

Before using a tool, read its label: does it bend, does it stretch, does it lose things you cannot get back? Operator properties are that label for every map a model is made of.

:::{seealso}
This chapter is built: [reading the label of the plume operator](#course-operators-ch0-built) has the six properties checked on one operator, a notebook that runs, and exercises.
:::

Builds on
: nothing: start here

Concepts
: linearity and superposition; boundedness, the norm $\lVert \mathcal{A} \rVert$ and continuity; compactness and decaying singular values; spectrum, eigenpairs and normal modes; self-adjoint and positive operators; equivariance under a group and Noether's link to conservation; causality; random operators; condition numbers $\kappa = \sigma_\text{max} / \sigma_\text{min}$; Hadamard well- and ill-posedness.

Trade-offs
: Exploiting a property (linearity, symmetry, compactness) buys speed and stability; assuming one the operator does not have gives fast wrong answers.

Geoscience
: The plume Green's operator is compact, so recovering a field of sources is ill-posed; it is equivariant under shifts along a uniform wind; with one point source at a known position the problem is one well-conditioned number.

ML
: Equivariant networks build a symmetry in; conditioning decides whether a learned inverse can be stable.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: JAX, lineax, `numpy.linalg`.

In GeoStack
: gaussx operator tags; kernellib and functax spectra; geonnax SFNO for equivariance. Gap: conditioning estimates beyond a dense SVD.

Maths for Earth Scientists
: [11 · Systems and Vibrations](#course-maths-m11); [15 · Randomness, Hazard and Space](#course-maths-m15)

Scientific ML
: [5 · One Gaussian, four forms](#course-scientific-ml-ch5); [11 · Inference](#course-scientific-ml-ch11)

Algorithms
: [19 · Iterative solvers](#course-algorithms-ch19)

Mathematical modelling
: [10 · Identifiability](#course-modelling-ch10)

Across scales
: Conditioning worsens as resolution increases: finer grids resolve more directions the data cannot see.
:::

:::{caution} Pitfall
Inverting a compact operator without regularisation; assuming equivariance under a wind that is not uniform.
:::

::::{exercise} Build
:label: course-operators-build-0
:nonumber:
Compute the singular values of a discretised plume Green's operator, show their decay, and compare the condition number for a source field and for one point source.
::::

::::{solution} course-operators-build-0
:class: dropdown
See why a source field is ill-posed and one point source is not. $\mathcal{G}$ is the plume Green's operator discretised as a matrix whose column $j$ is the plume of a unit source in cell $j$; $\sigma$ are its singular values and $\kappa$ the condition number.

```python
# Shapes: N_x = 400 source cells; N_y = 2,500 pixels

# 𝒢 as a matrix: column j is the plume of a unit source in cell j   [ppb (kg s⁻¹)⁻¹]
# (N_x,) → (N_y,) per column; stacked (N_y, N_x)
unit_plume = lambda xy: gaussian_plume(1.0, 0.2, 0.0, 4.0, pixel_xy - xy)
green = jax.vmap(unit_plume)(cell_xy).T

# singular values σ₁ ≥ σ₂ ≥ …   [ppb (kg s⁻¹)⁻¹]
# (N_y, N_x) → (N_x,)
singular_values = jnp.linalg.svd(green, compute_uv=False)

# κ = σ_max / σ_min for a source field   [–]
# → ()
kappa_field = singular_values[0] / singular_values[-1]

# one point source at a known cell: a single column, κ = 1   [–]
# → ()
column = green[:, source_cell]
kappa_point = 1.0
```
::::

(course-operators-ch1)=
### 1 · Linear structure

**Core** · matrices, decompositions, projections, constraints · stages 4 · Satellite, 5 · Rate

A linear machine treats two pushes the same as one push of their sum. That one rule lets you store it cleverly, run it backwards with its transpose, and solve it fast.

:::{seealso}
This chapter is built: [the matched filter as a whitened projection](#course-operators-ch1-built) has the derivation, a notebook that runs, and exercises.
:::

Builds on
: [0 · Operator properties](#course-operators-ch0)

Concepts
: matrices and matrix-free operators; the adjoint $\langle \mathcal{A}u, v \rangle = \langle u, \mathcal{A}^{*}v \rangle$; LU, Cholesky, QR, eigen and SVD decompositions; orthogonal and oblique projections $\mathcal{P}^2 = \mathcal{P}$; constraint projections (Leray–Hodge, positivity, mass fixers); Krylov solves; log-determinants.

Trade-offs
: A dense matrix is simple and $\mathcal{O}(N^2)$ to store; a structured or matrix-free operator is fast and needs its structure kept through every step.

Geoscience
: The matched filter projects each pixel spectrum onto the methane target signature $\mathbf{t}$, whitened by the background covariance $\boldsymbol{\Sigma}$: a linear projection, and the reason detection runs in seconds.

ML
: Every layer's weights are a linear operator; low-rank and structured layers are this chapter applied to networks.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: lineax, JAX, `scipy.sparse`.

In GeoStack
: gaussx operators, solves, log-determinants and decompositions on lineax; `functax.project`. Gap: positivity and mass fixers.

Maths for Earth Scientists
: [11 · Systems and Vibrations](#course-maths-m11); [12 · Networks, Grids and Meshes](#course-maths-m12)

Scientific ML
: [5 · One Gaussian, four forms](#course-scientific-ml-ch5); [11 · Inference](#course-scientific-ml-ch11)

Algorithms
: [19 · Iterative solvers](#course-algorithms-ch19); [23 · Sketching](#course-algorithms-ch23)

Mathematical modelling
: [5 · The sensor in the model](#course-modelling-ch5)

Across scales
: Structure (sparse, Kronecker, low-rank) is what lets linear algebra scale.
:::

:::{caution} Pitfall
Forming dense matrices for structured operators; an inverse where a solve belongs.
:::

::::{exercise} Build
:label: course-operators-build-1
:nonumber:
Write the matched filter as a whitened projection with lineax, check $\langle \mathcal{A}u, v \rangle = \langle u, \mathcal{A}^*v \rangle$, and time it against the dense version.
::::

::::{solution} course-operators-build-1
:class: dropdown
The matched filter as linear structure. $\Sigma$ is the background covariance held as an operator, $t$ the methane target signature, $w = \Sigma^{-1} t$ the whitened target, $y$ a pixel spectrum, $\mu$ the background mean and $\hat{\alpha}$ the enhancement.

```python
# Shapes: N_b = 85 bands; N_y pixels

# Σ as an operator with a solve, never an explicit inverse
# (N_b, N_b) operator
background_op = lx.MatrixLinearOperator(background_cov, lx.positive_semidefinite_tag)

# whitened target w = Σ⁻¹ t   [(µW cm⁻² sr⁻¹ nm⁻¹)⁻¹ ppb⁻¹]
# (N_b,) → (N_b,)
whitened = lx.linear_solve(background_op, target, solver=lx.Cholesky()).value

# α̂ = wᵀ (y − μ) / wᵀ t   [ppb]
# (N_y, N_b) → (N_y,)
anomaly = spectra - background_mean
enhancement = einx.dot("y b, b -> y", anomaly, whitened) / jnp.dot(whitened, target)

# adjoint check: ⟨A u, v⟩ = ⟨u, Aᵀ v⟩   [–]
# → ()
u, v = jax.random.normal(key_u, (85,)), jax.random.normal(key_v, (85,))
mismatch = jnp.dot(background_op.mv(u), v) - jnp.dot(u, background_op.transpose().mv(v))
```
::::

(course-operators-ch2)=
### 2 · Local: differential operators

**Core** · on grids, meshes and graphs · stages 3 · Air

What happens here depends only on what is next door. Differential operators are the language of that rule, and physics is written in them.

:::{seealso}
This chapter is built: [a plume from five neighbours](#course-operators-ch2-built) has the stencils checked against autodiff, a notebook that runs on gridax, and exercises.
:::

Builds on
: [0 · Operator properties](#course-operators-ch0)

Concepts
: $\nabla$, $\nabla\cdot$, $\nabla\times$, $\nabla^2$ and Laplace–Beltrami on the sphere; the material derivative; identities and which a scheme keeps; finite differences, volumes, spectral and elements; boundary conditions; curvilinear metrics; graph Laplacians, adjacency and incidence operators.

Trade-offs
: Higher-order stencils are more accurate and wider, so boundaries and parallel halos cost more.

Geoscience
: Plume transport is advection–diffusion, $\partial_t c + \mathbf{u}\cdot\nabla c = \nabla\cdot(K\nabla c) + s$. Discretised on a grid it drives a plume simulator; solved once for a point source it gives the Green's function of chapter 7.

ML
: Physics-informed losses apply these operators by autodiff; graph networks apply the graph Laplacian with learned weights.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: JAX autodiff, finite-difference stencils.

In GeoStack
: `functax.diffops` by autodiff; gridax finite differences and volumes; spectraldiffx. Gap: finite elements; metric terms on curvilinear grids.

Maths for Earth Scientists
: [6 · Rates of Change](#course-maths-m6); [10 · Forces and Fields](#course-maths-m10); [14 · Heat and Diffusion](#course-maths-m14)

Scientific ML
: [14 · Differentiable physics](#course-scientific-ml-ch14)

Algorithms
: [7 · Graphs](#course-algorithms-ch7); [14 · Collocation](#course-algorithms-ch14)

Mathematical modelling
: [3 · Budgets and conservation](#course-modelling-ch3)

Across scales
: Stencils are local, so they parallelise by domain with halos.
:::

:::{caution} Pitfall
A stencil that breaks the identity a scheme should keep; boundary conditions an afterthought.
:::

::::{exercise} Build
:label: course-operators-build-2
:nonumber:
Discretise advection–diffusion for a Permian plume, check the stencil against autodiff, and step it to steady state.
::::

::::{solution} course-operators-build-2
:class: dropdown
Plume transport as local operators on a grid. $c$ is the concentration, $u$ the wind speed, $K$ the eddy diffusivity, $s$ the source term, $\Delta x$ the cell size and $\Delta t$ the step.

```python
# Shapes: N_x × N_y grid cells; Δx = 30 m

# advection: −u ∂c/∂x by first-order upwind (u > 0)   [kg m⁻³ s⁻¹]
# (N_x, N_y) → (N_x, N_y)
def advection(conc, wind_speed, dx):
    # clean air enters through the upwind edge
    upwind = jnp.pad(conc, ((1, 0), (0, 0)))[:-1]
    return -wind_speed * (conc - upwind) / dx


# diffusion: ∇·(K ∇c) by the five-point Laplacian   [kg m⁻³ s⁻¹]
# (N_x, N_y) → (N_x, N_y)
def diffusion(conc, diffusivity, dx):
    # zero gradient at every edge: nothing diffuses through it
    padded = jnp.pad(conc, 1, mode="edge")
    across = padded[1:-1, 2:] + padded[1:-1, :-2]
    along = padded[2:, 1:-1] + padded[:-2, 1:-1]
    return diffusivity * (along + across - 4 * conc) / dx**2


# step: cⁿ⁺¹ = cⁿ + Δt (advection + diffusion + s)   [kg m⁻³]
# → (N_x, N_y)
def step(conc, _):
    tendency = advection(conc, 4.0, 30.0) + diffusion(conc, 20.0, 30.0) + source
    return conc + 2.0 * tendency, None


steady, _ = jax.lax.scan(step, jnp.zeros_like(source), None, length=2_000)
```
::::

(course-operators-ch3)=
### 3 · Non-local: integral operators

**Core** · quadrature, convolution, Monte Carlo, memory · stages 3 · Air, 4 · Satellite, 6 · Inventory

Some answers need everything at once: the total rainfall over a catchment, the blur of a camera, the average over every possible wind. Integral operators gather from everywhere.

Builds on
: [0 · Operator properties](#course-operators-ch0)

Concepts
: quadrature; Monte Carlo and importance sampling; convolution and smoothing filters with their boundaries; kernel integral operators $(\mathcal{K}f)(x) = \int k(x, s) f(s)  \mathrm{d}\mu(s)$; path and column integrals; Fredholm equations; Volterra operators, memory kernels and fractional derivatives; the compensator $\int \lambda$ and Campbell's formula for point processes; why a kernel with finite energy makes $\mathcal{K}$ compact.

Trade-offs
: Quadrature is exact for smooth integrands and cursed by dimension; Monte Carlo is dimension-free and slow to converge.

Geoscience
: The column $\Delta\Omega = \int \Delta n(z) \mathrm{d}z$ is a path integral, each band's spectral response a normalised convolution on the wavenumber axis, and the point-spread function blurs the image. Campbell's formula turns a source's intensity into its expected total mass.

ML
: Attention and kernel layers are learned integral operators; a Fourier neural operator layer is one applied in Fourier space.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: JAX, integrix-style rules.

In GeoStack
: `functax.quad` and integrix (rule, scan, adapt, expect). Pieces: filters without adjoints (F1), general kernel operators (I1), many-band spectral responses (I2). Gap: second-kind equations, Volterra and fractional operators.

Maths for Earth Scientists
: [7 · Accumulation and Subsurface](#course-maths-m7); [15 · Randomness, Hazard and Space](#course-maths-m15)

Scientific ML
: [3 · Kernels and GPs](#course-scientific-ml-ch3); [13 · Probabilistic numerics](#course-scientific-ml-ch13)

Algorithms
: [22 · Monte Carlo](#course-algorithms-ch22); [13 · Spectral algorithms](#course-algorithms-ch13)

Mathematical modelling
: [5 · The sensor in the model](#course-modelling-ch5)

Across scales
: Integral operators couple everything; fast methods (FFT, multipole, low rank) make them scale.
:::

:::{caution} Pitfall
Quadrature that misses a sharp kernel; a convolution whose edge handling has no adjoint.
:::

::::{exercise} Build
:label: course-operators-build-3
:nonumber:
Write the column integral, the spectral response and the point-spread blur as integral operators with their adjoints.
::::

::::{solution} course-operators-build-3
:class: dropdown
Three integral operators of the chain, each with its adjoint. $\Delta n(z)$ is the excess number density in layer $z$ with depth $\Delta z$, $\Delta\Omega$ the column, $r_b$ the spectral response of band $b$ on the fine wavenumber grid $\nu$, $L$ the radiance and $k$ the point-spread kernel.

```python
# Shapes: N_z levels; N_ν fine wavenumbers; N_b bands; H × W pixels

# column: ΔΩ = Σ_z Δn(z) Δz   [mol m⁻²] = [mol m⁻³] [m]
# (N_z,) → ()
column = jnp.sum(number_density * layer_depth)

# spectral response: L_b = Σ_ν r_b(ν) L(ν) / Σ_ν r_b(ν)   [µW cm⁻² sr⁻¹ (cm⁻¹)⁻¹]
# (N_b, N_ν) × (N_ν,) → (N_b,)
srf_weights = srf / srf.sum(axis=1, keepdims=True)
band_radiance = einx.dot("b n, n -> b", srf_weights, fine_radiance)

# its adjoint: the same weights, transposed   (N_b,) → (N_ν,)
fine_gradient = einx.dot("b n, b -> n", srf_weights, band_gradient)

# point-spread blur: ℬf = k ⋆ f   [same units as f]
# (H, W) → (H, W)
blurred = jax.scipy.signal.convolve2d(image, psf_kernel, mode="same")
```
::::

(course-operators-ch4)=
### 4 · Change of basis: transforms

**Core** · Fourier, Laplace and Z, wavelets, Radon · stages 4 · Satellite

Some problems are hard in one language and easy in another. A transform translates without losing anything, so the hard step becomes easy and you translate back.

Builds on
: [1 · Linear structure](#course-operators-ch1); [3 · Non-local: integral operators](#course-operators-ch3)

Concepts
: Fourier, the FFT and the non-uniform FFT; Parseval $\lVert \hat{u} \rVert = \lVert u \rVert$; derivatives as products $\widehat{\partial_x u} = 2\pi i k_x \hat{u}$; Laplace and Z transforms, transfer functions and frequency responses; Kramers–Kronig; Chebyshev and spherical harmonics; wavelets, needlets and multiresolution; the Radon transform and the Fourier slice theorem.

Trade-offs
: Global bases converge fast for smooth fields and ring at edges; local bases (wavelets) handle edges and cost more bookkeeping.

Geoscience
: On a uniform wavenumber grid the spectral-response convolution of chapter 3 becomes a product in Fourier space; a global methane field is analysed in spherical harmonics.

ML
: Fourier and spherical neural operators work in these bases; positional encodings are truncated Fourier bases.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: `jnp.fft`, jax-finufft-style NUFFT.

In GeoStack
: `functax.transform` (Fourier, NUFFT, spherical harmonics, needlets, Chebyshev, wavelets); spectraldiffx. Gaps: Laplace and Radon; frequency responses (F4).

Maths for Earth Scientists
: [5 · Waves and Oscillations](#course-maths-m5); [9 · Cyclicity and Climate](#course-maths-m9)

Scientific ML
: [2 · Bases](#course-scientific-ml-ch2); [3 · Kernels and GPs](#course-scientific-ml-ch3)

Algorithms
: [13 · Spectral algorithms](#course-algorithms-ch13)

Mathematical modelling
: none

Across scales
: The FFT is O(N log N); spherical harmonics cost more as the degree grows.
:::

:::{caution} Pitfall
Gibbs ringing at edges read as signal; aliasing from a non-uniform grid ignored.
:::

::::{exercise} Build
:label: course-operators-build-4
:nonumber:
Apply the spectral-response convolution as a product in Fourier space and check it against direct quadrature.
::::

::::{solution} course-operators-build-4
:class: dropdown
The spectral-response convolution done in Fourier space. $\mathcal{F}$ is the discrete Fourier transform, $r$ the response kernel and $L$ the fine radiance.

```python
# Shapes: N_ν = 4,096 uniform wavenumbers; one band

# convolution theorem: r ⋆ L = 𝓕⁻¹(𝓕r · 𝓕L)   [µW cm⁻² sr⁻¹ (cm⁻¹)⁻¹]
# (N_ν,) → (N_ν,) complex → (N_ν,)
spectrum_hat = jnp.fft.rfft(fine_radiance)
kernel_hat = jnp.fft.rfft(jnp.fft.ifftshift(srf_kernel))
smoothed = jnp.fft.irfft(spectrum_hat * kernel_hat, n=fine_radiance.shape[0])

# direct quadrature for comparison: (r ⋆ L)(ν) = Σ r(ν − ν′) L(ν′) Δν
# (N_ν,) → (N_ν,)
direct = jnp.convolve(fine_radiance, srf_kernel, mode="same")

# Parseval: ‖L̂‖² = N ‖L‖² for the unnormalised DFT   [–]
# → ()
parseval_gap = jnp.sum(jnp.abs(jnp.fft.fft(fine_radiance)) ** 2) / fine_radiance.size
parseval_gap = parseval_gap - jnp.sum(fine_radiance**2)
```
::::

(course-operators-ch5)=
### 5 · Change of domain

**Core** · sampling and interpolation, restriction and prolongation, coordinates · stages 4 · Satellite, 6 · Inventory

An instrument turns a smooth world into a grid of numbers, and a model moves numbers between grids. Each move has a partner that goes back, and the pair must agree.

Builds on
: [1 · Linear structure](#course-operators-ch1); [3 · Non-local: integral operators](#course-operators-ch3)

Concepts
: point and cell sampling, observation operators $\mathcal{S}$; interpolation; restriction and prolongation $\mathbf{R} = c\mathbf{P}^\top$, Galerkin coarse operators, multigrid; conservative regridding; aliasing; the trace onto a boundary; coordinate maps, pull-backs and Jacobians; thinning of a point process, $\lambda_\text{obs} = P_d(q, t) \lambda(t, q)$, by revisits, clouds and detection probability.

Trade-offs
: Interpolation that preserves smoothness may not conserve mass; conservative regridding conserves and smears.

Geoscience
: The sensor samples radiance through the point-spread function into pixels; a 20 m band is restricted to 60 m; spectra move between wavelength $\lambda$ and wavenumber $\nu = 10^7/\lambda$ with the Jacobian $\lvert \mathrm{d}\nu/\mathrm{d}\lambda \rvert$.

ML
: Resolution-invariant networks need consistent sampling operators; up- and downsampling layers are restriction and prolongation.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: `functax.interp`, pyproj.

In GeoStack
: `functax.interp` (17 schemes with adjoints, Conservative), `functax.geometry`, geopatcher. Pieces: restriction and prolongation private to gridax (F2); the trace (F3).

Maths for Earth Scientists
: [4 · Navigation and Crustal Geometry](#course-maths-m4); [8 · Measurement and Error](#course-maths-m8); [12 · Networks, Grids and Meshes](#course-maths-m12)

Scientific ML
: [7 · Model families](#course-scientific-ml-ch7); [8 · Estimation](#course-scientific-ml-ch8)

Algorithms
: [21 · Interpolation](#course-algorithms-ch21); [6 · Rasters](#course-algorithms-ch6); [8 · Geometry](#course-algorithms-ch8)

Mathematical modelling
: [5 · The sensor in the model](#course-modelling-ch5)

Across scales
: Every change of grid is a change of scale, and each loses or invents information.
:::

:::{caution} Pitfall
Interpolation used where conservation was needed; a restriction and prolongation that are not adjoint.
:::

::::{exercise} Build
:label: course-operators-build-5
:nonumber:
Sample a fine column onto EMIT pixels, restrict a 20 m band to 60 m with $\mathbf{R} = c\mathbf{P}^\top$, and check the adjoint pair.
::::

::::{solution} course-operators-build-5
:class: dropdown
Changes of domain and their adjoints. $\mathbf{P}$ prolongs a 60 m field to 20 m, $\mathbf{R} = c\mathbf{P}^\top$ restricts with $c = 1/9$, $\lambda$ is wavelength in nm and $\nu = 10^7/\lambda$ wavenumber in $\text{cm}^{-1}$.

```python
# Shapes: 2H × 2W fine (20 m) → H × W coarse (60 m) needs a factor 3; here 3H × 3W

# prolongation P: copy each coarse cell into its 3 × 3 fine cells
# (H, W) → (3H, 3W)
def prolong(coarse):
    return jnp.repeat(jnp.repeat(coarse, 3, axis=0), 3, axis=1)


# restriction R = c Pᵀ with c = 1/9: the mean over each 3 × 3 block   [same units]
# (3H, 3W) → (H, W)
def restrict(fine):
    blocks = einx.rearrange("(h a) (w b) -> h w (a b)", fine, a=3, b=3)
    return blocks.mean(axis=-1)


# adjoint pair: ⟨R f, g⟩ = c ⟨f, P g⟩   [–]
# → ()
lhs = jnp.vdot(restrict(fine_band), coarse_probe)
rhs = jnp.vdot(fine_band, prolong(coarse_probe)) / 9.0

# wavelength to wavenumber: ν = 10⁷ / λ, density × |dν/dλ| = 10⁷ / λ²   [cm⁻¹], [nm]
# (N_λ,) → (N_λ,)
wavenumber = 1e7 / wavelength_nm
radiance_per_nu = radiance_per_nm * wavelength_nm**2 / 1e7
```
::::

(course-operators-ch6)=
### 6 · Nonlinear operators and linearisation

**Core** · pointwise maps, composition, Jacobians, fixed points · stages 4 · Satellite

A curved road looks straight if you look at a short enough piece. Linearisation is that trick: near any point, a nonlinear map acts like a linear one you can transpose and solve.

Builds on
: [1 · Linear structure](#course-operators-ch1); [2 · Local: differential operators](#course-operators-ch2)

Concepts
: pointwise maps (activations, exponentials, thresholds, masks); products and advection; composition and the chain rule; the Jacobian $\mathbf{J}_\mathcal{N}$; Jacobian–vector and vector–Jacobian products; tangent-linear and adjoint models; checkpointing; fixed points $u^\star = \mathcal{T}(u^\star)$, Picard and Newton–Krylov; implicit differentiation.

Trade-offs
: Forward-mode derivatives are cheap for few inputs, reverse-mode for few outputs; reverse mode stores the forward pass or recomputes it.

Geoscience
: Beer–Lambert, $L = L_0 \exp(-A\sigma\Delta\Omega/M)$, is the nonlinearity of the retrieval. Its Jacobian at $\Delta\Omega = 0$ is the linear model behind the matched filter; its vector–Jacobian product carries the gradient back to $Q$.

ML
: Backpropagation is the adjoint of the network's composition; deep equilibrium models are fixed points.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: JAX (jvp, vjp, checkpoint), optimistix.

In GeoStack
: jax; `integrix.adjoint` (Checkpointed, Truncated); `argminax.adjoint`; geonnax layers.

Maths for Earth Scientists
: [6 · Rates of Change](#course-maths-m6); [13 · Dynamic Processes](#course-maths-m13)

Scientific ML
: [11 · Inference](#course-scientific-ml-ch11); [14 · Differentiable physics](#course-scientific-ml-ch14)

Algorithms
: [20 · Optimisation](#course-algorithms-ch20)

Mathematical modelling
: [5 · The sensor in the model](#course-modelling-ch5)

Across scales
: Reverse-mode memory grows with the chain; checkpointing trades it for compute.
:::

:::{caution} Pitfall
Linearising far from the point; a VJP through a non-differentiable threshold.
:::

::::{exercise} Build
:label: course-operators-build-6
:nonumber:
Linearise Beer–Lambert at zero enhancement, show where the matched filter breaks for strong plumes, and get the VJP back to $Q$.
::::

::::{solution} course-operators-build-6
:class: dropdown
Beer–Lambert and its linearisation. $L_0$ is the background radiance, $k$ the absorption per ppb, $\Delta\Omega$ the column enhancement, $t = \partial L/\partial\Delta\Omega$ at zero, and $J$ a misfit whose gradient comes back through the VJP.

```python
# Shapes: N_b bands; scalar column ΔΩ

# Beer–Lambert: L(ΔΩ) = L₀ exp(−k ΔΩ)   [µW cm⁻² sr⁻¹ nm⁻¹]; k [ppb⁻¹]
# () → (N_b,)
def beer_lambert(column):
    return background_radiance * jnp.exp(-absorption * column)


# Jacobian at ΔΩ = 0: ∂L/∂ΔΩ = −k L₀, the matched filter's target t
# () → (N_b,)
target = jax.jacfwd(beer_lambert)(0.0)

# linearisation error at ΔΩ: ‖L(ΔΩ) − (L₀ + t ΔΩ)‖ / ‖L(ΔΩ) − L₀‖   [–]
# (K,) → (K,)
columns = jnp.array([100.0, 500.0, 2_000.0])
nonlinear = jax.vmap(beer_lambert)(columns) - background_radiance
linear = einx.multiply("k, b -> k b", columns, target)
gap = jnp.linalg.norm(nonlinear - linear, axis=1)
rel_error = gap / jnp.linalg.norm(nonlinear, axis=1)

# VJP: ∂J/∂ΔΩ = (∂L/∂ΔΩ)ᵀ ∂J/∂L   [per ppb]
# (N_b,) → ()
_, pullback = jax.vjp(beer_lambert, 500.0)
(dJ_dcolumn,) = pullback(radiance_residual)
```
::::

(course-operators-part-2)=
## Part II · Composite operators

Built from Part I, and what applications use: solution operators (what operator learning learns), covariance and point-process operators (what assimilation and persistence turn on), composition, and what is lost when a model cannot resolve every scale.

(course-operators-ch7)=
### 7 · Solution operators and propagators

**Core** · Green's operators, flow maps, resolvents, Koopman · stages 3 · Air

Instead of solving the equation again for every new input, imagine the machine that solves it: put in a forcing or a starting state, get out the answer. That machine is the solution operator.

Builds on
: [2 · Local: differential operators](#course-operators-ch2); [3 · Non-local: integral operators](#course-operators-ch3); [6 · Nonlinear operators and linearisation](#course-operators-ch6)

Concepts
: Green's operators $\mathcal{G}: a \mapsto u$; propagators, semigroups and flow maps $\Phi_t$; resolvents $(z - \mathcal{L})^{-1}$ as the Laplace transform of $e^{t\mathcal{L}}$; normal modes; flow maps of ODEs, PDEs and SDEs and what a stepper should keep; Koopman $\mathcal{K}_t g = g \circ \Phi_t$ and Perron–Frobenius operators.

Trade-offs
: An exact solution operator is trusted and expensive to apply; its approximations (Part III) are fast and must be checked against it.

Geoscience
: The steady Gaussian plume is a Green's operator from sources to column enhancement. A time-dependent puff model is a flow map; with a stochastic wind it is a random one.

ML
: Operator learning learns this object; Koopman methods make nonlinear dynamics linear in a lifted space.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: diffrax, JAX.

In GeoStack
: `integrix.march` (including ODE filters); diffrax; gaussx matrix-exponential propagators. Pieces: plumax writes its plume as a function (I3). Gaps: resolvents; Koopman and Perron–Frobenius.

Maths for Earth Scientists
: [13 · Dynamic Processes](#course-maths-m13); [14 · Heat and Diffusion](#course-maths-m14)

Scientific ML
: [7 · Model families](#course-scientific-ml-ch7); [14 · Differentiable physics](#course-scientific-ml-ch14)

Algorithms
: [12 · Recursions over time](#course-algorithms-ch12)

Mathematical modelling
: [4 · Start simple](#course-modelling-ch4)

Across scales
: A flow map composes: one hour is sixty one-minute maps.
:::

:::{caution} Pitfall
A flow map stepped by a scheme that breaks the conservation the physics has.
:::

::::{exercise} Build
:label: course-operators-build-7
:nonumber:
Write the steady plume as a Green's operator from sources to columns, and a puff model as a flow map over an hour.
::::

::::{solution} course-operators-build-7
:class: dropdown
A Green's operator and a flow map. $q$ are source rates on cells, $\mathcal{G}$ sums their plumes into a column map; a puff's state is its centre and spread, and $\Phi_{\Delta t}$ advances it by one minute.

```python
# Shapes: N_x source cells; N_y pixels; T = 60 puff steps

# Green's operator 𝒢: q ↦ ΔΩ, linear in the sources   [ppb] per [kg s⁻¹]
# (N_x,) → (N_y,)
def green_operator(sources):
    plumes = jax.vmap(lambda q, xy: gaussian_plume(q, 0.2, 0.0, 4.0, pixel_xy - xy))
    return plumes(sources, cell_xy).sum(axis=0)


# linearity check: 𝒢(a q₁ + q₂) = a 𝒢q₁ + 𝒢q₂   [ppb]
# → ()
gap = green_operator(2 * q1 + q2) - (2 * green_operator(q1) + green_operator(q2))


# flow map Φ_Δt for a puff: centre moves with the wind, spread grows   [m]
# (2,), () → (2,), ()
def puff_step(state, wind):
    centre, spread = state
    return (centre + 60.0 * wind, jnp.sqrt(spread**2 + 2 * 20.0 * 60.0)), None


# Φ_1h = Φ_Δt ∘ … ∘ Φ_Δt, sixty times
(centre_1h, spread_1h), _ = jax.lax.scan(puff_step, (jnp.zeros(2), 5.0), winds)
```
::::

(course-operators-ch8)=
### 8 · Covariance, probability and point-process operators

**Core** · kernels, SPDEs, ensembles, expectations, point processes · stages 2 · Leak, 6 · Inventory

Uncertainty has a shape: errors that move together, events that cluster in time. These operators hold that shape so it can be multiplied, inverted and sampled.

Builds on
: [1 · Linear structure](#course-operators-ch1); [3 · Non-local: integral operators](#course-operators-ch3)

Concepts
: covariance operators $(\mathcal{C}f)(x) = \int c(x, s) f(s) \mathrm{d}s$; random fields and features; the SPDE view, precision $\mathcal{Q} \propto (\kappa^2 - \nabla^2)^\alpha$; ensembles and low rank; localisation and tapering; expectations, Markov kernels and Fokker–Planck; background and observation-error covariances; point processes as random measures: Poisson, renewal, Hawkes, marks, superposition, and the likelihood $\sum \log \lambda(t_i, q_i) - \int\int \lambda$.

Trade-offs
: Dense covariances are exact and $\mathcal{O}(N^3)$; sparse precisions, low-rank ensembles and features trade exactness for scale.

Geoscience
: The matched filter needs the background covariance $\boldsymbol{\Sigma}$; 4D-Var needs a prior covariance $\mathbf{B}$ on sources. Across overpasses, a source's events are a marked point process whose fitted intensity gives its persistence.

ML
: Gaussian processes are covariance operators; diffusion models learn the score of a probability.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: kernellib-style kernels, NumPyro.

In GeoStack
: kernellib; gaussx (SPDE precisions, ensembles); `integrix.expect`; pyrox-xtreme point processes and thinning; `plumax.population` (detection probability, intensities, persistency, totals). Gaps: duty-cycle models; persistency for Hawkes and renewal sources.

Maths for Earth Scientists
: [15 · Randomness, Hazard and Space](#course-maths-m15); [8 · Measurement and Error](#course-maths-m8)

Scientific ML
: [3 · Kernels and GPs](#course-scientific-ml-ch3); [5 · One Gaussian, four forms](#course-scientific-ml-ch5); [7 · Model families](#course-scientific-ml-ch7)

Algorithms
: [22 · Monte Carlo](#course-algorithms-ch22); [12 · Recursions over time](#course-algorithms-ch12)

Mathematical modelling
: [20 · Cycle: persistency](#course-modelling-ch20)

Across scales
: Ensembles and sparse precisions are how covariances reach millions of unknowns.
:::

:::{caution} Pitfall
A covariance that is not positive definite after localisation; a Poisson model for a bursty source.
:::

::::{exercise} Build
:label: course-operators-build-8
:nonumber:
Build the scene's background covariance and a Matérn prior on sources; fit one source's marked, thinned point process over a year.
::::

::::{solution} course-operators-build-8
:class: dropdown
Two operators that hold uncertainty. $S$ is the sample covariance and $\lambda$ its shrinkage; for one source, $\lambda$ is the event rate, $f(q)$ the lognormal mark density, $P_d(q)$ the detection probability and $T$ the number of overpass days.

```python
# Shapes: N_y background pixels; N_b bands; N_e events of one source in a year

# sample covariance with shrinkage: Σ̂ = (1 − λ) S + λ (tr S / N_b) I
# [(µW cm⁻² sr⁻¹ nm⁻¹)²]; (N_y, N_b) → (N_b, N_b)
sample_cov = jnp.cov(background_spectra, rowvar=False)
scale = jnp.trace(sample_cov) / sample_cov.shape[0]
background_cov = 0.9 * sample_cov + 0.1 * scale * jnp.eye(sample_cov.shape[0])


# marked, thinned Poisson process: log ℒ = Σᵢ log(P_d(qᵢ) λ f(qᵢ)) − λ T 𝔼_f[P_d]
# λ [events day⁻¹], qᵢ [kg h⁻¹], T [days]
def log_likelihood(rate, log_mu, log_sd, event_q, n_overpass_days):
    marks = dist.LogNormal(log_mu, log_sd)
    seen = jnp.log(rate * detection_prob(event_q)) + marks.log_prob(event_q)
    q_grid = jnp.geomspace(10.0, 1e4, 400)
    weighted = detection_prob(q_grid) * jnp.exp(marks.log_prob(q_grid))
    mean_pd = jnp.trapezoid(weighted, q_grid)
    return seen.sum() - rate * n_overpass_days * mean_pd
```
::::

(course-operators-ch9)=
### 9 · Composition, splitting and coupling

**Core** · Lie–Trotter, Strang, projection methods, coupled systems · stages 3 · Air, 4 · Satellite

A recipe's steps in a different order make a different dish. Composition is choosing the order; splitting is cooking two parts separately and combining them, with an error you can bound.

Builds on
: [7 · Solution operators and propagators](#course-operators-ch7)

Concepts
: composition and its order; the commutator $[\mathcal{A}, \mathcal{B}]$ as the splitting error; Lie–Trotter $e^{t\mathcal{A}}e^{t\mathcal{B}}$ (first order) and Strang $e^{t\mathcal{A}/2}e^{t\mathcal{B}}e^{t\mathcal{A}/2}$ (second order); physics-process splitting; IMEX and split-explicit stepping; projection methods; domain decomposition; weak and strong coupling and interface conditions.

Trade-offs
: Splitting lets each part use its best solver; the price is an error proportional to how much the parts fail to commute.

Geoscience
: The retrieval chain is a composition whose order matters: sampling before the spectral convolution gives different radiances. A plume model that steps advection and diffusion separately is a splitting.

ML
: A network is a composition of layers; a hybrid model is a splitting of physics and learned parts.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: JAX, diffrax.

In GeoStack
: `integrix.march` IMEX steppers; lineax and functax composition; sesmax components. Gap: a general Lie–Trotter and Strang composer.

Maths for Earth Scientists
: [13 · Dynamic Processes](#course-maths-m13); [14 · Heat and Diffusion](#course-maths-m14)

Scientific ML
: [14 · Differentiable physics](#course-scientific-ml-ch14)

Algorithms
: [12 · Recursions over time](#course-algorithms-ch12); [24 · Parallel and streaming algorithms](#course-algorithms-ch24)

Mathematical modelling
: [4 · Start simple](#course-modelling-ch4)

Across scales
: Splitting lets each process use its own scale and step.
:::

:::{caution} Pitfall
Composing operators in an order that changes the result without noticing; a splitting error larger than the physics.
:::

::::{exercise} Build
:label: course-operators-build-9
:nonumber:
Compose the forward chain in two orders and measure the difference; step advection and diffusion by Lie–Trotter and Strang and check their orders.
::::

::::{solution} course-operators-build-9
:class: dropdown
Order and splitting. $\mathcal{S}$ samples, $\mathcal{C}$ applies the spectral response; $\mathcal{A}$ and $\mathcal{B}$ are advection and diffusion, stepped by Lie–Trotter or Strang.

```python
# Shapes: N_x × N_y grid; step Δt

# order matters: 𝒮 ∘ 𝒞 versus 𝒞 ∘ 𝒮 on the radiance cube   [µW cm⁻² sr⁻¹ nm⁻¹]
# (H, W, N_ν) → (h, w, N_b)
convolve_then_sample = sample(spectral_response(fine_cube))
sample_then_convolve = spectral_response(sample(fine_cube))
order_gap = jnp.abs(convolve_then_sample - sample_then_convolve).max()


# Lie–Trotter: Φ ≈ e^{Δt 𝒜} e^{Δt ℬ}, error 𝒪(Δt) over a fixed time
def lie_trotter(conc, dt):
    return advect(diffuse(conc, dt), dt)


# Strang: Φ ≈ e^{Δt 𝒜/2} e^{Δt ℬ} e^{Δt 𝒜/2}, error 𝒪(Δt²)
def strang(conc, dt):
    return advect(diffuse(advect(conc, dt / 2), dt), dt / 2)


# order check: error against a fine reference at Δt and Δt/2   [–]
# → () each
slope_lt = jnp.log2(error(lie_trotter, 4.0) / error(lie_trotter, 2.0))
slope_strang = jnp.log2(error(strang, 4.0) / error(strang, 2.0))
```
::::

(course-operators-ch10)=
### 10 · Coarse-graining and closures

**Core** · filters, subgrid terms, homogenisation, memory · stages 3 · Air

A blurry photo cannot show every leaf, but the wind still moves them. A closure is the rule that says what the leaves you cannot see are doing to the picture you can.

Builds on
: [7 · Solution operators and propagators](#course-operators-ch7); [9 · Composition, splitting and coupling](#course-operators-ch9)

Concepts
: filtering and coarse-graining $\mathcal{R}$; the subgrid term as a commutator $\boldsymbol{\tau} = \mathcal{R}\mathcal{N}(u) - \mathcal{N}(\mathcal{R}u)$; eddy viscosity and diffusivity closures (Smagorinsky, Gent–McWilliams); stochastic parameterisations; homogenisation; Mori–Zwanzig and memory; renormalisation; learned closures.

Trade-offs
: Simple closures are stable and biased; learned ones fit better and can drift or blow up over long runs.

Geoscience
: The plume's crosswind spread $\sigma_y(x)$ is a closure: it stands in for turbulent eddies the steady model never resolves, chosen by a stability class or learned.

ML
: Learned closures are where hybrid geoscience models live.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: JAX.

In GeoStack
: `sesmax_param` (multiscale residual, Smagorinsky, learned eddy viscosity). Gap: homogenisation and Mori–Zwanzig memory.

Maths for Earth Scientists
: [2 · Fluid Dynamics](#course-maths-m2); [14 · Heat and Diffusion](#course-maths-m14)

Scientific ML
: [15 · Hybrid models](#course-scientific-ml-ch15)

Algorithms
: [18 · Multiscale II](#course-algorithms-ch18)

Mathematical modelling
: [2 · Dimensional analysis](#course-modelling-ch2)

Across scales
: Coarse-graining is the operator that moves between scales.
:::

:::{caution} Pitfall
A closure tuned at one resolution used at another; a learned closure unstable over long runs.
:::

::::{exercise} Build
:label: course-operators-build-10
:nonumber:
Coarse-grain an LES plume, compute the subgrid term, and fit $\sigma_y(x)$ as a closure.
::::

::::{solution} course-operators-build-10
:class: dropdown
Coarse-graining an LES plume. $\mathcal{R}$ is an $8 \times 8$ block mean, $u$ the crosswind velocity, $c$ the concentration, $\tau$ the subgrid flux, and $\sigma_y(x) = a x$ the closure for the plume width.

```python
# Shapes: T snapshots of an LES plume, N_f × N_f fine; coarse by factor 8

# coarse-graining ℛ: block mean over 8 × 8   [kg m⁻³]
# (T, N_f, N_f) → (T, N_f/8, N_f/8)
def coarse(field):
    return einx.mean("t (h a) (w b) -> t h w", field, a=8, b=8)


# subgrid flux: τ = ℛ(u c) − ℛu ℛc   [kg m⁻² s⁻¹]
# → (T, N_f/8, N_f/8)
subgrid_flux = coarse(cross_wind * conc) - coarse(cross_wind) * coarse(conc)

# closure: σ_y(x) = a x, fitted to the coarse plume width   [m]
# (N_x,) → ()
width = jnp.sqrt(jnp.sum(coarse_conc * y_coord**2, 1) / jnp.sum(coarse_conc, 1))
spread_coeff = jnp.sum(width * x_coord) / jnp.sum(x_coord**2)
```
::::

(course-operators-part-3)=
## Part III · Approximating and learning operators

Cheaper stand-ins for the composites of Part II: compressed by projection, learned from data, or built as hybrids that keep the physics where it is trusted.

(course-operators-ch11)=
### 11 · Reduced-order operators

*Elective* · POD, reduced bases, DMD, tensor decompositions · stages 3 · Air

Most of a symphony is a few themes repeated. A reduced-order model finds the few patterns a system keeps using, and runs the physics on those alone.

Builds on
: [1 · Linear structure](#course-operators-ch1); [7 · Solution operators and propagators](#course-operators-ch7)

Concepts
: proper orthogonal decomposition from the SVD $\mathbf{X} = \mathbf{U}\boldsymbol{\Sigma}\mathbf{V}^\top$ (EOFs, PCA); Galerkin and Petrov–Galerkin reduced models $\dot{a} = \mathbf{U}_r^\top \mathcal{N}(\mathbf{U}_r a)$; reduced bases and the offline–online split; dynamic mode decomposition $\mathbf{A} \approx \mathbf{X}'\mathbf{X}^+$ as a finite Koopman approximation; tensor decompositions; which properties a reduced model keeps.

Trade-offs
: Few modes are fast and miss what the snapshots never showed; more modes are accurate and slower.

Geoscience
: An ensemble of plume simulations over wind speeds and stability classes compresses to a few POD modes, and a reduced model over them runs fast enough to sit inside a retrieval. (POD here is not the probability of detection $P_d$.)

ML
: Autoencoders are nonlinear POD; DMD is the linear ancestor of Koopman networks.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: `numpy.linalg.svd`, JAX.

In GeoStack
: functax EOF bases. Gaps: Galerkin reduced models, DMD, tensor decompositions.

Maths for Earth Scientists
: [11 · Systems and Vibrations](#course-maths-m11); [9 · Cyclicity and Climate](#course-maths-m9)

Scientific ML
: [2 · Bases](#course-scientific-ml-ch2); [12 · Amortized inference](#course-scientific-ml-ch12)

Algorithms
: [23 · Sketching](#course-algorithms-ch23)

Mathematical modelling
: [14 · Emulators](#course-modelling-ch14)

Across scales
: Reduced models trade spatial resolution for speed.
:::

:::{caution} Pitfall
Reduced models that drift outside the snapshots; POD (modes) confused with POD (detection).
:::

::::{exercise} Build
:label: course-operators-build-11
:nonumber:
Compress an ensemble of plume simulations to POD modes and build a Galerkin reduced model; fit DMD to a puff sequence.
::::

::::{solution} course-operators-build-11
:class: dropdown
Reduced-order operators. $X$ holds simulated plumes as columns, $U_r$ the first $r$ POD modes, $\sigma_k$ the singular values; $A$ is the DMD operator on POD coordinates of a puff sequence.

```python
# Shapes: N_s = 300 simulated plumes, N_y pixels; r = 12 modes

# snapshots X = U Σ Vᵀ; POD modes U_r   [ppb]
# (N_y, N_s) → (N_y, r)
snapshots = jax.vmap(lambda th: gaussian_plume(*th, pixel_xy))(theta_ensemble).T
left, singular, _ = jnp.linalg.svd(snapshots - snapshots.mean(1, keepdims=True), False)
modes = left[:, :12]

# energy kept: Σ_{k≤r} σ_k² / Σ σ_k²   [–]
# → ()
energy = jnp.sum(singular[:12] ** 2) / jnp.sum(singular**2)

# DMD on a puff sequence: A ≈ X′ X⁺ in the POD coordinates   [–]
# (r, T−1) → (r, r)
coords = modes.T @ puff_frames
dmd = coords[:, 1:] @ jnp.linalg.pinv(coords[:, :-1])
eigenvalues = jnp.linalg.eigvals(dmd)
```
::::

(course-operators-ch12)=
### 12 · Neural operators

**Core** · FNO, DeepONet, graph message passing, equivariant networks · stages 3 · Air

Show a student thousands of worked problems and they learn the method, not just the answers. A neural operator learns the map from an input function to its solution.

Builds on
: [3 · Non-local: integral operators](#course-operators-ch3); [4 · Change of basis: transforms](#course-operators-ch4); [7 · Solution operators and propagators](#course-operators-ch7)

Concepts
: Fourier, spherical, wavelet and convolutional neural operators (a learned integral operator applied in a basis); DeepONet $\mathcal{G}_\theta(a)(y) = \sum_k b_k(a) t_k(y)$; kernel and graph neural operators, message passing; equivariant architectures; resolution invariance and discretisation error; physics-informed losses.

Trade-offs
: Neural operators are fast after training and only as good as the solutions they saw; built-in symmetries buy data efficiency.

Geoscience
: A Fourier neural operator trained on pairs of source maps and plume columns learns $\mathcal{G}$ from a simulator; a spherical one keeps rotation equivariance for a global methane field.

ML
: This is operator learning proper; the scientific-ML course says how to validate and calibrate it.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: Equinox, optax.

In GeoStack
: geonnax (FNO, SFNO, WNO, CNO, LNO, GeoFNO, ManifoldNO). Gaps: DeepONet, kernel and graph neural operators.

Maths for Earth Scientists
: [5 · Waves and Oscillations](#course-maths-m5)

Scientific ML
: [4 · Networks](#course-scientific-ml-ch4)

Algorithms
: [13 · Spectral algorithms](#course-algorithms-ch13)

Mathematical modelling
: [14 · Emulators](#course-modelling-ch14); [16 · Amortized inference](#course-modelling-ch16)

Across scales
: Neural operators aim at resolution invariance: train coarse, apply fine.
:::

:::{caution} Pitfall
A neural operator trusted outside its training distribution; resolution invariance assumed, not tested.
:::

::::{exercise} Build
:label: course-operators-build-12
:nonumber:
Train a small FNO from source maps to columns and test it at a resolution it was not trained on.
::::

::::{solution} course-operators-build-12
:class: dropdown
One Fourier neural operator layer and a resolution test. $v$ is the hidden field with $C$ channels, $W$ a pointwise convolution, $R$ learned weights on the $k$ lowest modes and $\sigma$ the GELU activation.

```python
# Shapes: N = 2,000 pairs; source maps and columns on 64 × 64; k = 12 modes

# one FNO layer: v′ = σ(W v + 𝓕⁻¹(R · 𝓕v))
# (C, 64, 64) → (C, 64, 64)
class SpectralLayer(eqx.Module):
    weights: Complex[Array, "c_out c_in k k"]
    pointwise: eqx.nn.Conv2d

    def __call__(self, hidden):
        spectrum = jnp.fft.rfft2(hidden)[:, :12, :12]
        mixed = einx.dot("o i k l, i k l -> o k l", self.weights, spectrum)
        full = jnp.zeros((mixed.shape[0], 64, 33), complex).at[:, :12, :12].set(mixed)
        return jax.nn.gelu(self.pointwise(hidden) + jnp.fft.irfft2(full, s=(64, 64)))


# test at a resolution not seen in training: 128 × 128   [–]
# → ()
fine_pred = fno(upsample(test_sources, 2))
rel_error = jnp.linalg.norm(fine_pred - fine_truth) / jnp.linalg.norm(fine_truth)
```
::::

(course-operators-ch13)=
### 13 · Emulators and hybrid models

**Core** · learned closures, physics in the loop · stages 3 · Air

Swap one part of a machine for a faster copy, but keep the parts you trust. A hybrid model learns only what the physics misses.

Builds on
: [10 · Coarse-graining and closures](#course-operators-ch10); [12 · Neural operators](#course-operators-ch12)

Concepts
: emulators $\hat{\mathcal{G}}_\theta$ trained on simulator pairs; learned closures $c_\theta(\bar{u})$ for the subgrid term, offline and online; differentiable physics in the loop; stability over long rollouts; which box of a chain to learn.

Trade-offs
: Learning a whole model is easy to set up and hard to trust; learning one box keeps the physics and needs a differentiable solver.

Geoscience
: A footprint emulator replaces the Lagrangian transport behind $\mathcal{G}$; a learned eddy viscosity replaces the stability-class $\sigma_y$.

ML
: Hybrid modelling; the modelling course's six-step cycle says how to referee an emulator.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: Equinox, optax, diffrax.

In GeoStack
: plumax FootprintEmulator; `sesmax_param` learned eddy viscosity; pipekit-train; differentiable sesmax, plumax, radtrax.

Maths for Earth Scientists
: [13 · Dynamic Processes](#course-maths-m13)

Scientific ML
: [14 · Differentiable physics](#course-scientific-ml-ch14); [15 · Hybrid models](#course-scientific-ml-ch15)

Algorithms
: none

Mathematical modelling
: [14 · Emulators](#course-modelling-ch14); [15 · Emulator-based inference](#course-modelling-ch15)

Across scales
: A hybrid runs at the coarse model's cost with the fine model's skill, if it stays stable.
:::

:::{caution} Pitfall
A hybrid stable for 10 steps and unstable for 1,000; a learned box with no gradient check.
:::

::::{exercise} Build
:label: course-operators-build-13
:nonumber:
Swap the Green's operator for the FNO in the chain, keep Beer–Lambert and the sensor, and check the gradient in $Q$.
::::

::::{solution} course-operators-build-13
:class: dropdown
A hybrid chain: the Green's operator replaced by a trained FNO $\hat{\mathcal{G}}_\theta$, the rest kept as physics. $y$ is the observed radiance, $R$ the noise covariance (diagonal) and $\mathcal{J}$ the misfit.

```python
# Shapes: one scene; N_b bands; N_y pixels

# hybrid chain: 𝒮 ∘ ℬ ∘ 𝒞 ∘ 𝒩_BL ∘ 𝒢̂_θ, with only 𝒢 learned   [µW cm⁻² sr⁻¹ nm⁻¹]
# () → (N_y, N_b)
def forward_hybrid(rate):
    column = rate * fno(unit_source_map)
    radiance = beer_lambert_cube(column)
    return sample(blur(spectral_response(radiance)))


# misfit 𝒥(Q) = ½ ‖y − F(Q)‖²_{R⁻¹}   [–]
# → ()
def misfit(rate):
    residual = observed - forward_hybrid(rate)
    return 0.5 * jnp.sum(residual**2 / noise_var)


# gradient check: autodiff against a central difference   [kg⁻¹ s]
# → ()
grad_ad = jax.grad(misfit)(500.0)
grad_fd = (misfit(500.5) - misfit(499.5)) / 1.0
```
::::

(course-operators-part-4)=
## Part IV · Inverting operators

The forward model run backwards, from observations to states and parameters, and the argmin map that every estimate is.

(course-operators-ch14)=
### 14 · Inverse operators and regularisation

**Core** · pseudo-inverses, priors, assimilation, tomography · stages 5 · Rate

Seeing a shadow and working out the shape that cast it: there are many shapes, so you also need a guess of what is likely. Inversion runs the forward model backwards with that guess.

Builds on
: [6 · Nonlinear operators and linearisation](#course-operators-ch6); [8 · Covariance, probability and point-process operators](#course-operators-ch8)

Concepts
: exact and pseudo-inverses; Tikhonov $\mathbf{A}^+_\alpha = (\mathbf{A}^\top\mathbf{A} + \alpha\mathbf{I})^{-1}\mathbf{A}^\top$ and other regularisers; the variational cost $\frac{1}{2}\lVert y - \mathcal{H}(x) \rVert^2_{\mathbf{R}^{-1}} + \frac{1}{2}\lVert x - x_b \rVert^2_{\mathbf{B}^{-1}}$; first-kind integral equations and tomography; variational and sequential assimilation; ensemble and particle filters; sampling and amortized posteriors.

Trade-offs
: Strong regularisation gives stable, biased answers; weak regularisation gives unbiased, noisy ones.

Geoscience
: The emission rate is inverted from the plume's integrated mass enhancement and an effective wind, or by sampling $Q$ through the forward chain with NUTS, using the chain's adjoint for gradients.

ML
: Amortized inference trains a network to be the inverse operator; it inherits the ill-posedness.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: lineax, optimistix, NumPyro.

In GeoStack
: vardax (OI, 3D- and 4D-Var); filterax; gaussx Kalman filters; argminax; plumax NUTS; vardax AmortizedPosterior. Gaps: SMC, particle filters, ABC.

Maths for Earth Scientists
: [15 · Randomness, Hazard and Space](#course-maths-m15); [8 · Measurement and Error](#course-maths-m8)

Scientific ML
: [8 · Estimation](#course-scientific-ml-ch8); [11 · Inference](#course-scientific-ml-ch11); [12 · Amortized inference](#course-scientific-ml-ch12)

Algorithms
: [19 · Iterative solvers](#course-algorithms-ch19); [20 · Optimisation](#course-algorithms-ch20)

Mathematical modelling
: [8 · The inner loop](#course-modelling-ch8); [12 · The oracle](#course-modelling-ch12)

Across scales
: From one plume to a basin's source field, the inverse problem grows and worsens.
:::

:::{caution} Pitfall
Regularisation chosen to make the answer look right; the adjoint not checked by a dot-product test.
:::

::::{exercise} Build
:label: course-operators-build-14
:nonumber:
Invert $Q$ with a Tikhonov-regularised Gauss–Newton through the chain, using the adjoints; compare with the mass-balance estimate.
::::

::::{solution} course-operators-build-14
:class: dropdown
Inverting $Q$ through the chain. $F$ is the forward chain, $J = \partial F/\partial Q$, $r = y - F(Q)$ the residual, $\alpha$ the Tikhonov strength and $Q_b$ the prior rate.

```python
# Shapes: one plume; N_y pixels; Q scalar

# Gauss–Newton with Tikhonov: Q ← Q + (JᵀR⁻¹J + α)⁻¹ (JᵀR⁻¹ r − α (Q − Q_b))
# J = ∂F/∂Q by a JVP; Jᵀr by the VJP (the chain's adjoint)   [kg s⁻¹]
def gauss_newton_step(rate, _):
    residual = observed - forward(rate)
    _, jacobian = jax.jvp(forward, (rate,), (1.0,))
    hessian = jnp.sum(jacobian**2 / noise_var) + reg_strength
    data_term = jnp.sum(jacobian * residual / noise_var)
    gradient = data_term - reg_strength * (rate - prior_rate)
    return rate + gradient / hessian, None


rate_gn, _ = jax.lax.scan(gauss_newton_step, prior_rate, None, length=10)

# dot-product test of the adjoint: ⟨J δQ, r⟩ = ⟨δQ, Jᵀ r⟩   [–]
_, jvp_out = jax.jvp(forward, (rate_gn,), (1.0,))
_, pullback = jax.vjp(forward, rate_gn)
adjoint_gap = jnp.vdot(jvp_out, probe) - pullback(probe)[0]
```
::::

(course-operators-ch15)=
### 15 · Optimisation as an operator

*Elective* · argmin maps, implicit derivatives, bilevel problems · stages 5 · Rate, 6 · Inventory

Every best guess comes from a search, and the search itself is a machine: change the inputs a little and the best guess moves a little. That movement has a derivative.

Builds on
: [6 · Nonlinear operators and linearisation](#course-operators-ch6); [14 · Inverse operators and regularisation](#course-operators-ch14)

Concepts
: the argmin map $x^\star(\theta)$ and its implicit derivative $\partial x^\star/\partial\theta = -(\nabla^2_{xx}\mathcal{J})^{-1}\nabla^2_{x\theta}\mathcal{J}$; KKT conditions; PDE-constrained optimisation and optimal control; bilevel problems, hyperparameter and covariance tuning; optimal experimental design.

Trade-offs
: Implicit derivatives are exact at convergence and cheap in memory; unrolling is simple and wrong when the inner solve has not converged.

Geoscience
: Learning dispersion parameters shared across plumes is bilevel: each plume's $Q$ is an argmin, and the outer loss tunes $\sigma_y$ through all of them. Choosing when to revisit a source is optimal design over its point process.

ML
: Meta-learning, hyperparameter tuning and deep equilibrium models are argmin maps.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: optimistix, JAX.

In GeoStack
: `argminax.solve` and `argminax.adjoint`; vardax FourDVarNet. Gap: optimal experimental design.

Maths for Earth Scientists
: [6 · Rates of Change](#course-maths-m6); [15 · Randomness, Hazard and Space](#course-maths-m15)

Scientific ML
: [10 · Bilevel](#course-scientific-ml-ch10); [20 · Decisions](#course-scientific-ml-ch20)

Algorithms
: [20 · Optimisation](#course-algorithms-ch20); [16 · Choosing what to observe](#course-algorithms-ch16)

Mathematical modelling
: [10 · Identifiability](#course-modelling-ch10)

Across scales
: The outer problem is solved once over many inner ones.
:::

:::{caution} Pitfall
Implicit gradients through an unconverged inner solve; a bilevel loss that leaks the test data.
:::

::::{exercise} Build
:label: course-operators-build-15
:nonumber:
Learn a dispersion parameter shared by many plumes by implicit differentiation through each plume's argmin.
::::

::::{solution} course-operators-build-15
:class: dropdown
A bilevel problem. $a$ is the spread coefficient shared by all plumes, $\hat{Q}_i(a)$ each plume's argmin and $Q_{i,\mathrm{release}}$ the controlled-release rates.

```python
# Shapes: N_p = 40 plumes; shared spread coefficient a

# inner: Q̂ᵢ(a) = argmin_Q 𝒥ᵢ(Q, a), one per plume   [kg s⁻¹]
# (), (N_y,) → ()
def inner_solve(spread, scene):
    def misfit(rate):
        return jnp.sum((scene - gaussian_plume(rate, spread, 0.0, 4.0, xy)) ** 2)

    return argminax.solve(misfit, init=500.0, adjoint=argminax.adjoint.Implicit())


# outer: ℒ(a) = Σᵢ (log Q̂ᵢ(a) − log Qᵢ,release)²   [–]
# () → ()
def outer_loss(spread):
    rates = jax.vmap(inner_solve, (None, 0))(spread, scenes)
    return jnp.sum((jnp.log(rates) - jnp.log(release_rates)) ** 2)


# ∂ℒ/∂a through every argmin by the implicit-function theorem   [–]
spread_grad = jax.grad(outer_loss)(0.2)
```
::::

(course-operators-coverage)=
## How GeoStack helps, topic by topic

Kept from the operator lens: each topic against the libraries that hold it, as checked in the functax, integrix, gaussx, geonnax, sesmax, argminax, pyrox and plumax repositories on 4 December 2026. **today** means a library does it; **pieces** means the parts exist but nothing names or joins them; **gap** means no home. Codes such as F2 and I1 point to the design [GeoStack — missing operators](../design/missing_operators.md); "inh." marks a library the stack uses but does not contribute to.

**47** topics covered today, **13** in pieces, **19** with no home.

:::{table} How GeoStack helps, topic by topic.
:label: tbl-course-operators-coverage
| Chapter | Topic | In GeoStack | Status |
| --- | --- | --- | --- |
| 0 · Operator properties | Structure tags (symmetric, positive definite, diagonal) | gaussx operator tags; lineax (inh.) | **today** |
|  | Spectra and eigenpairs | kernellib Funk–Hecke spectra; functax EOF and Laplacian eigenpair bases | **today** |
|  | Equivariant layers | geonnax spherical spectral convolution, SFNO | **today** |
|  | Conditioning and singular-value estimates | no tool beyond a dense SVD | **gap** |
| 1 · Linear structure | Operators, solves, log-determinants, decompositions | gaussx; lineax (inh.) | **today** |
|  | Projections onto a basis | `functax.project` (`least_squares`, galerkin, Variational) | **today** |
|  | Divergence-free fields | functax divergence- and curl-free bases; no Leray projection of a given field | **pieces** |
|  | Positivity and mass fixers | no home | **gap** |
| 2 · Local: differential operators | Derivatives by autodiff, on the plane and the sphere | `functax.diffops` (gradient, divergence, curl2d, laplacian, `laplace_beltrami`) | **today** |
|  | Finite differences and volumes | gridax | **today** |
|  | Spectral derivatives | spectraldiffx | **today** |
|  | Graph Laplacians | functax graph-Laplacian bases; kernellib graph weights | **today** |
|  | Finite elements | no home | **gap** |
|  | Curvilinear metrics, meshes, vertical coordinates | functax CurvilinearGrid for geometry; no metric terms; meshax a placeholder | **pieces** |
| 3 · Non-local: integral operators | Quadrature rules and sums | `functax.quad` (rules as data); `integrix.rule`, scan, adapt | **today** |
|  | Monte Carlo, quasi-Monte Carlo, importance sampling | `integrix.expect` | **today** |
|  | Convolution and smoothing filters | `functax.filter`, as functions with no adjoint | **pieces** (F1) |
|  | Kernel integral operators | integrix kernel means are $\mathcal{K}1$; no general operator | **pieces** (I1) |
|  | Spectral response onto many bands | `integrix.rule.weighted_mean`, one band at a time | **pieces** (I2) |
|  | Second-kind integral equations | no home | **gap** (I4) |
|  | Volterra, memory and fractional operators | no home | **gap** |
| 4 · Change of basis: transforms | Fourier and non-uniform FFT | `functax.transform` (`nonuniform_rfft`); spectraldiffx | **today** |
|  | Spherical harmonics, needlets, Chebyshev, wavelets | `functax.transform` | **today** |
|  | Z transforms and filter design | `functax.filter` `butterworth_sos`, `fir_taps`; no frequency response | **pieces** (F4) |
|  | Laplace transform | no home | **gap** (F4) |
|  | Radon transform | no home | **gap** (F4) |
| 5 · Change of domain | Interpolation with adjoints, 17 schemes | `functax.interp` plans; compose | **today** |
|  | Conservative regridding | `functax.interp` Conservative | **today** |
|  | Restriction and prolongation | private to gridax's multigrid | **pieces** (F2) |
|  | The trace onto a boundary or a transect | functax polyline and a plan, unnamed | **pieces** (F3) |
|  | Coordinates and local frames | `functax.geometry` (`lonlat_to_unit`, `lonlat_to_ecef`, `enu_basis`) | **today** |
|  | Time sampling and windows | geopatcher TemporalPatcher; pyrox-ssm | **today** |
| 6 · Nonlinear operators and linearisation | Activations and layers | geonnax | **today** |
|  | JVPs, VJPs, tangent-linear and adjoint models | jax; `integrix.adjoint` (Checkpointed, Truncated) | **today** |
|  | Fixed points and Newton–Krylov | optimistix (inh.); integrix IMEX stages; `argminax.adjoint` | **today** |
| 7 · Solution operators and propagators | Flow maps by time stepping | `integrix.march`; diffrax (inh.) | **today** |
|  | Probabilistic flow maps | `integrix.march` ODEFilter | **today** |
|  | Linear propagators $e^{t\mathcal{L}}$ | gaussx SDE discretisation (matrix exponential) | **today** |
|  | Green's operators | plumax writes its plume as a function | **pieces** (I3) |
|  | Resolvents | no home | **gap** |
|  | Koopman and Perron–Frobenius operators | no home | **gap** |
| 8 · Covariance, probability and point-process operators | Kernels as covariance operators | kernellib; gaussx | **today** |
|  | Sparse precisions from SPDEs | gaussx `spde_precision`; pyrox-gauss GMRF | **today** |
|  | Ensembles and low rank | gaussx `ensemble_covariance`; kernellib features | **today** |
|  | Expectations with error estimates | `integrix.expect`; Bayesian quadrature | **today** |
|  | Poisson, renewal, Hawkes and marked processes, temporal and spatio-temporal | pyrox-xtreme `point_processes` | **today** |
|  | Thinning by a retention probability, $\lambda \mapsto p \lambda$ | pyrox-xtreme ThinningProcess | **today** |
|  | Probability-of-detection models $P_d$ | `plumax.population.pod` (ten models) | **today** |
|  | Intensities and size distributions of sources | `plumax.population` intensity and marks registries | **today** |
|  | Persistency: wait time, occurrence probability, expected count | `plumax.population.persistency`, for Poisson-family intensities | **today** |
|  | Total emissions and the missing-mass correction | `plumax.population.totals` and paradox | **today** |
|  | Persistency for history-dependent sources (Hawkes, renewal) | refused in plumax; the thinned likelihood is a pseudo-likelihood there | **pieces** |
|  | An overpass schedule as a thinning operator | a retention callable can encode it; not found as its own operator | **pieces** |
|  | On–off duty-cycle models of a source | not found | **gap** |
| 9 · Composition, splitting and coupling | IMEX and split-explicit steppers | `integrix.march` | **today** |
|  | Composition of linear operators | lineax (inh.) operator composition; functax plan composition | **today** |
|  | Lie–Trotter and Strang splitting as a composer | no home: each splitting is written by hand | **gap** |
|  | Coupled components and interface exchange | sesmax components; no general coupler | **pieces** |
| 10 · Coarse-graining and closures | Subgrid residual of a coarse model | `sesmax_param.multiscale` residual | **today** |
|  | Eddy viscosity closures, Smagorinsky | `sesmax_param.parameterizations` | **today** |
|  | Homogenisation and Mori–Zwanzig memory | no home | **gap** |
| 11 · Reduced-order operators | POD and EOF modes | functax EOF bases | **today** |
|  | Galerkin reduced models over modes | no home | **gap** |
|  | Dynamic mode decomposition | no home | **gap** |
|  | Tensor decompositions | no home | **gap** |
| 12 · Neural operators | Fourier, spherical, wavelet, convolutional and local neural operators | geonnax FNO, SFNO, WNO, CNO, LNO, GeoFNO, ManifoldNO | **today** |
|  | DeepONet | no home | **gap** |
|  | Kernel and graph neural operators, message passing | no home; a kernel layer would build on I1 | **gap** (I1) |
| 13 · Emulators and hybrid models | Emulators of a simulator | plumax lagrangian FootprintEmulator | **today** |
|  | Learned closures | `sesmax_param` learned eddy viscosity | **today** |
|  | Training physics in the loop | pipekit-train; differentiable models in sesmax, plumax, radtrax | **today** |
| 14 · Inverse operators and regularisation | Variational | vardax (OI, 3D-Var, 4D-Var); argminax | **today** |
|  | Sequential and ensemble filters | filterax; gaussx Kalman filters; pyrox-ssm | **today** |
|  | Sampling and amortized posteriors | plumax NUTS; pipekit-train; vardax AmortizedPosterior | **today** |
|  | SMC, particle filters, ABC | no home | **gap** |
|  | Tomography, first-kind equations | the operator from I1, the regularised solve from argminax; nothing joins them | **pieces** |
| 15 · Optimisation as an operator | Argmin maps with implicit derivatives | `argminax.solve` and `argminax.adjoint` (safe implicit) | **today** |
|  | Bilevel problems | `argminax.adjoint`; vardax FourDVarNet | **today** |
|  | Optimal experimental design, including revisit planning | no home | **gap** |
:::

(course-operators-missing)=
## What's missing

The gaps that land in functax and integrix, with their maths, API and phases, are in the design [*GeoStack — missing operators*](../design/missing_operators.md); a longer list ranked by priority is in [*Operator curriculum: what GeoStack is missing*](#design-operator-gaps). In short:

- **In the design:** filters with adjoints (F1), grid transfer (F2), the trace (F3), integral operators and spectral responses (I1, I2), Green's operators (I3), second-kind integral equations (I4); Laplace, Z and Radon reserved (F4).
- **Persistence (chapters 5 and 8):** persistency for history-dependent sources (Hawkes, renewal), on–off duty-cycle models, an overpass schedule as a thinning operator, superposition across sources as one operator.
- **Learning (chapters 9, 11, 12):** reduced-order models from POD and DMD; DeepONet and graph message passing; a general Lie–Trotter and Strang composer; Volterra and fractional operators (chapter 3).
- **Carried over:** Koopman and Perron–Frobenius operators (7), constraint projections (1), finite elements and curvilinear metrics (2), conditioning estimates (0), SMC, ABC and tomography (14).

Not here by design: time-stepping schemes, adaptive refinement and optimisation algorithms are ways of applying operators, and live in [numerical methods](#course-numerical-methods).

(course-operators-paths)=
## Connections and paths

What each chapter builds on; nothing depends on a later chapter. The first route is the core course; the others serve particular readers.

Core course
: The core chapters in order. [0](#course-operators-ch0) → [1](#course-operators-ch1) → [2](#course-operators-ch2) → [3](#course-operators-ch3) → [4](#course-operators-ch4) → [5](#course-operators-ch5) → [6](#course-operators-ch6) → [7](#course-operators-ch7) → [8](#course-operators-ch8) → [9](#course-operators-ch9) → [10](#course-operators-ch10) → [12](#course-operators-ch12) → [13](#course-operators-ch13) → [14](#course-operators-ch14)

Data assimilation
: From linear structure to the inverse and its derivative. [0](#course-operators-ch0) → [1](#course-operators-ch1) → [6](#course-operators-ch6) → [7](#course-operators-ch7) → [8](#course-operators-ch8) → [14](#course-operators-ch14) → [15](#course-operators-ch15)

Operator learning
: What is learned, and what it should keep. [0](#course-operators-ch0) → [3](#course-operators-ch3) → [4](#course-operators-ch4) → [7](#course-operators-ch7) → [10](#course-operators-ch10) → [11](#course-operators-ch11) → [12](#course-operators-ch12) → [13](#course-operators-ch13)

Remote-sensing forward models
: The retrieval chain, box by box. [1](#course-operators-ch1) → [3](#course-operators-ch3) → [4](#course-operators-ch4) → [5](#course-operators-ch5) → [6](#course-operators-ch6) → [9](#course-operators-ch9) → [14](#course-operators-ch14)

:::{table} What each chapter builds on and what builds on it.
:label: tbl-course-operators-dependencies
| Chapter | Builds on | Feeds |
| --- | --- | --- |
| [0 · Operator properties](#course-operators-ch0) | — | 1, 2, 3 |
| [1 · Linear structure](#course-operators-ch1) | 0 | 4, 5, 6, 8, 11 |
| [2 · Local: differential operators](#course-operators-ch2) | 0 | 6, 7 |
| [3 · Non-local: integral operators](#course-operators-ch3) | 0 | 4, 5, 7, 8, 12 |
| [4 · Change of basis: transforms](#course-operators-ch4) | 1, 3 | 12 |
| [5 · Change of domain](#course-operators-ch5) | 1, 3 | — |
| [6 · Nonlinear operators and linearisation](#course-operators-ch6) | 1, 2 | 7, 14, 15 |
| [7 · Solution operators and propagators](#course-operators-ch7) | 2, 3, 6 | 9, 10, 11, 12 |
| [8 · Covariance, probability and point-process operators](#course-operators-ch8) | 1, 3 | 14 |
| [9 · Composition, splitting and coupling](#course-operators-ch9) | 7 | 10 |
| [10 · Coarse-graining and closures](#course-operators-ch10) | 7, 9 | 13 |
| [11 · Reduced-order operators](#course-operators-ch11) | 1, 7 | — |
| [12 · Neural operators](#course-operators-ch12) | 3, 4, 7 | 13 |
| [13 · Emulators and hybrid models](#course-operators-ch13) | 10, 12 | — |
| [14 · Inverse operators and regularisation](#course-operators-ch14) | 6, 8 | 15 |
| [15 · Optimisation as an operator](#course-operators-ch15) | 6, 14 | — |
:::

(course-operators-boundary)=
## Where this course stops and the others start

This course owns the objects: what each operator is, its properties and its adjoint. Others own how they are discretised, fitted and chosen.

:::{table} Where this course stops and the others start.
:label: tbl-course-operators-boundary
| Course | It covers | This course covers |
| --- | --- | --- |
| **Maths for Earth Scientists** | derivatives, integrals, linear algebra, ODEs, PDEs, probability as mathematics (Modules 6–15) | the same objects as operators: properties, adjoints, composition |
| **Numerical methods** | time-stepping schemes, adaptive refinement, optimisation algorithms | which properties of the operator a scheme should keep |
| **Mathematical modelling** | which model, which loop, which referee | what the model is made of |
| **Scientific ML** | fitting, validating and calibrating learned models | what is learned: solution operators, closures, emulators |
| **Algorithms** | the cost of applying and inverting operators (chapters 18–22) | what is applied and inverted |
:::

(course-operators-capstone)=
## Capstone: the plume as one composition

Your {term}`capstone` is this course's row in the methane {term}`campaign`(#campaign-methane): six pieces, one per phase, from a first look at the archive to persistence, each built on the phase before. The project below is where the row ends up. The course also has a row in the [land-extremes campaign](#campaign-land-extremes) and the [ocean-surface campaign](#campaign-ocean-surface).

::::{exercise} the plume as one composition
:label: course-operators-capstone-project
:nonumber:
Write one Permian retrieval as a chain of operators you can run forwards and backwards, swap one box for a learned one, and carry the result across a year of overpasses. It is the operator part of the maths course's capstone, [The Permian Methane Budget](#course-maths-capstone); the [capstone bank](#course-capstone-bank) has four more, one per GeoStack application.

- **Forward.** The chain $\mathcal{S} \circ \mathcal{B} \circ \mathcal{C}_{\mathrm{SRF}} \circ \mathcal{N}_{\mathrm{BL}} \circ \mathcal{G}$ as composed operators in JAX (chapters 2–7, 9), each with its adjoint passing a dot-product test.
- **Properties.** The singular values of $\mathcal{G}$ for a source field and for one point source, and where the matched filter's linearisation breaks (0, 1, 6).
- **Backward.** Q inverted through the chain by regularised Gauss–Newton with the adjoints, against mass balance and controlled releases (14).
- **Learned.** $\mathcal{G}$ replaced by a neural operator in the chain, its gradient checked, and the inversion repeated (12, 13).
- **Many overpasses.** One source's events as a marked, thinned point process, giving persistence and an expected annual mass by Campbell's formula (3, 5, 8).

Deliverable: the chain as a small package of operators with adjoint tests, a one-page table of each operator's properties, the rate with its interval, and the persistence of one source. Data: NASA EMIT scenes over the Permian, ERA5 winds, published controlled releases, and UNEP Eye on Methane (MARS) detections.
::::

(course-operators-further-reading)=
## Further reading in GeoStack

- **The docs:** the [data-engineering lens](#lens-data-engineering), the [five lenses](#lens-five-lenses) and the [application stack](#app-application-stack).
- **The whole set:** [Maths for Earth Scientists](#course-maths), [geospatial foundations](#course-geospatial), **operators**, [numerical methods](#course-numerical-methods), [mathematical modelling](#course-modelling), [scientific ML](#course-scientific-ml), [data structures](#course-data-structures), [algorithms](#course-algorithms), [databases](#course-databases), [orchestration](#course-orchestration), [engineering](#course-engineering), [visualisation & communication](#course-visualisation) and [geo-apps & serving](#course-geo-apps); all of them on the [course overview](#course-hub).

:::{admonition} Sources and status
:class: dropdown
From the artifact "Operators: the parts every forward model, learned model and inversion is built from", draft of 5 December 2026, converted on 8 December 2026.
Every section, chapter, table and sketch of the artifact is here, in the artifact's order; the chapter cards' fields keep their wording.
Changed in conversion: the stage track and chapter chips became text and cross-references; the running-example scene, the same as Maths for Earth Scientists', is embedded from that page; "How to read a chapter card" describes this page's layout; the build steps became exercises and their sketches folded solutions.
Not linked, because their pages are not on this site yet: nothing.
The sketches' library calls are unchecked against any version and nothing in them was run, as the artifact says.
:::
