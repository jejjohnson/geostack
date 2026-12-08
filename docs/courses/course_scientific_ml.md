---
title: "Scientific ML: learning from geoscience data, with physics and honest uncertainty"
subtitle: "GeoStack · course 6 of 13 · 5 December 2026"
short_title: "6 · Scientific ML"
description: "The course form of the scientific-ML lens, on the arc of J.-A. Goulet's Probabilistic Machine Learning for Civil Engineers: representation, the model, the problem, physics in the loop, evaluation and decisions, with a new part on methodology (labels, validation without leakage, shift, calibration), which is where geoscience ML most often goes wrong. Part III is what you believe before any data; Part IV is what you compute once data arrive, after Osvaldo Simeone's split between estimation and learning, plus bilevel problems and the computation itself. The running example is mapping sea-surface height over the Gulf Stream from altimetry: OI, 4D-Var with QG and learned maps, validated, calibrated and scored."
label: "course-scientific-ml"
date: "2026-12-05"
keywords: ["scientific machine learning", "inference", "validation", "calibration", "SSH mapping"]
numbering:
  figure: true
  table: true
  equation: true
---

+++ {"part": "abstract"}

The course form of the scientific-ML lens, on the arc of J.-A. Goulet's *Probabilistic Machine Learning for Civil Engineers*: representation, the model, the problem, physics in the loop, evaluation and decisions, with a new part on methodology (labels, validation without leakage, shift, calibration), which is where geoscience ML most often goes wrong. Part III is what you believe before any data; Part IV is what you compute once data arrive, after Osvaldo Simeone's split between estimation and learning, plus bilevel problems and the computation itself. The running example is mapping sea-surface height over the Gulf Stream from altimetry: OI, 4D-Var with QG and learned maps, validated, calibrated and scored.

+++

(course-scientific-ml-running-example)=
## The running example: mapping sea-surface height

Altimeters see the ocean along narrow tracks, days apart; the Gulf Stream's eddies live between them. Turning a week of tracks into a daily map of sea-surface height is the problem this course follows: write what you believe about SSH, compute the map and its uncertainty by OI, by 4D-Var with a QG model, or with a network trained on a simulated ocean, and then check it honestly, against a satellite held out of the map, at the scales that matter, with intervals that cover. The 2020a data challenge (a NATL60 simulation over the Gulf Stream) gives a truth to train and score against; the 2021a challenge gives real tracks.

:::{figure} ../images/course_scientific_ml/scene.svg
:label: fig-course-scientific-ml-scene
:alt: SSH mapping in panels: sparse altimeter tracks over the Gulf Stream; three mapping methods; the mapped SSH with eddies; its uncertainty, largest between tracks; scores against a withheld satellite; interval coverage; where to sample next
:width: 100%

SSH mapping in panels: sparse altimeter tracks over the Gulf Stream; three mapping methods; the mapped SSH with eddies; its uncertainty, largest between tracks; scores against a withheld satellite; interval coverage; where to sample next.
The numbered markers are the six {term}`stages <stage>` of the running example, listed below.
:::

:::{table} The six stages of the running example, and the chapters that serve each.
:label: tbl-course-scientific-ml-stages
| Stage | What has to be right | Chapters |
| --- | --- | --- |
| 1 · Tracks | Sparse along-track SSH and SWOT swaths | [0](#course-scientific-ml-ch0) |
| 2 · Prior | What SSH looks like: covariances, dynamics, networks | [0](#course-scientific-ml-ch0), [1](#course-scientific-ml-ch1), [2](#course-scientific-ml-ch2), [3](#course-scientific-ml-ch3), [5](#course-scientific-ml-ch5), [6](#course-scientific-ml-ch6), [7](#course-scientific-ml-ch7), [9](#course-scientific-ml-ch9), [15](#course-scientific-ml-ch15) |
| 3 · Map | OI, 4D-Var with QG, learned maps | [0](#course-scientific-ml-ch0), [3](#course-scientific-ml-ch3), [4](#course-scientific-ml-ch4), [7](#course-scientific-ml-ch7), [8](#course-scientific-ml-ch8), [10](#course-scientific-ml-ch10), [11](#course-scientific-ml-ch11), [12](#course-scientific-ml-ch12), [14](#course-scientific-ml-ch14), [15](#course-scientific-ml-ch15) |
| 4 · Uncertainty | A spread that grows between tracks | [6](#course-scientific-ml-ch6), [11](#course-scientific-ml-ch11), [12](#course-scientific-ml-ch12), [13](#course-scientific-ml-ch13), [18](#course-scientific-ml-ch18) |
| 5 · Score | Withheld satellites, resolution, coverage | [16](#course-scientific-ml-ch16), [17](#course-scientific-ml-ch17), [18](#course-scientific-ml-ch18), [19](#course-scientific-ml-ch19) |
| 6 · Decide | Where to sample next | [20](#course-scientific-ml-ch20) |
:::

Running-example data: the [2020a](https://github.com/ocean-data-challenges/2020a_SSH_mapping_NATL60) and [2021a](https://github.com/ocean-data-challenges/2021a_SSH_mapping_OSE) SSH mapping data challenges; CMEMS along-track L3 and DUACS L4; SWOT L2. GeoBench card: ocn.ssh.map. The methane story that began the set is told at the top of the methane campaign; methane appears here as a second example in the bank's Sources column.

(course-scientific-ml-contents)=
## Twenty-one chapters and a capstone

Read top to bottom: each chapter builds on the ones above it; choose a row to go to its chapter.

(fig-course-scientific-ml-contents)=
::::{div}
:class: gs-figure

<div class="gs-co-strata" aria-label="Chapters in order">
<a class="gs-co-layer gs-co-pro" href="#course-scientific-ml-ch0"><span class="gs-co-n">0</span><span class="gs-co-lt"><span class="gs-co-lname">Why scientific ML: data, physics and uncertainty together</span><span class="gs-co-lshort">the three ingredients and the ways they fail</span></span><span class="gs-co-lneeds">start here</span></a>
<a class="gs-co-layer gs-co-pro" href="#course-scientific-ml-ch1"><span class="gs-co-n">1</span><span class="gs-co-lt"><span class="gs-co-lname">Probability as a modelling language</span><span class="gs-co-lshort">generative stories, likelihood, prior, posterior</span></span><span class="gs-co-lneeds">builds on 0</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-scientific-ml-ch2"><span class="gs-co-n">2</span><span class="gs-co-lt"><span class="gs-co-lname">Bases: fixed expansions</span><span class="gs-co-lshort">f = \sum_d z_d \phi_d with fixed \phi</span></span><span class="gs-co-lneeds">builds on 1</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-scientific-ml-ch3"><span class="gs-co-n">3</span><span class="gs-co-lt"><span class="gs-co-lname">Kernels and Gaussian processes</span><span class="gs-co-lshort">kernels, features, RKHS, GP regression</span></span><span class="gs-co-lneeds">builds on 2</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-scientific-ml-ch4"><span class="gs-co-n">4</span><span class="gs-co-lt"><span class="gs-co-lname">Networks</span><span class="gs-co-lshort">MLPs, CNNs, encodings, neural fields</span></span><span class="gs-co-lneeds">builds on 2</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-scientific-ml-ch5"><span class="gs-co-n">5</span><span class="gs-co-lt"><span class="gs-co-lname">One Gaussian, four forms</span><span class="gs-co-lshort">moment, precision, spectral, state space</span></span><span class="gs-co-lneeds">builds on 3</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-scientific-ml-ch6"><span class="gs-co-n">6</span><span class="gs-co-lt"><span class="gs-co-lname">Beyond the Gaussian</span><span class="gs-co-lshort">ensembles, transport maps and flows, implicit simulators</span></span><span class="gs-co-lneeds">builds on 5</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-scientific-ml-ch7"><span class="gs-co-n">7</span><span class="gs-co-lt"><span class="gs-co-lname">Model families</span><span class="gs-co-lshort">GPs, latent Gaussian models, state space, Bayesian networks, extremes, point processes</span></span><span class="gs-co-lneeds">builds on 5, 6</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-scientific-ml-ch8"><span class="gs-co-n">8</span><span class="gs-co-lt"><span class="gs-co-lname">Estimation: one state per instance</span><span class="gs-co-lshort">x per instance, the model fixed</span></span><span class="gs-co-lneeds">builds on 1, 5</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-scientific-ml-ch9"><span class="gs-co-n">9</span><span class="gs-co-lt"><span class="gs-co-lname">Learning: parameters over a dataset</span><span class="gs-co-lshort">\theta once, over many instances</span></span><span class="gs-co-lneeds">builds on 1, 4</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-scientific-ml-ch10"><span class="gs-co-n">10</span><span class="gs-co-lt"><span class="gs-co-lname">Bilevel: learning through estimation</span><span class="gs-co-lshort">\theta through x^\star(\theta)</span></span><span class="gs-co-lneeds">builds on 8, 9</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-scientific-ml-ch11"><span class="gs-co-n">11</span><span class="gs-co-lt"><span class="gs-co-lname">Inference: exact and approximate</span><span class="gs-co-lshort">conditioning, Kalman, MAP and Laplace, moment matching, variational, sampling</span></span><span class="gs-co-lneeds">builds on 5, 8</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-scientific-ml-ch12"><span class="gs-co-n">12</span><span class="gs-co-lt"><span class="gs-co-lname">Amortized inference</span><span class="gs-co-lshort">learned posteriors and simulation-based inference</span></span><span class="gs-co-lneeds">builds on 9, 11</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-scientific-ml-ch13"><span class="gs-co-n">13</span><span class="gs-co-lt"><span class="gs-co-lname">Probabilistic numerics</span><span class="gs-co-lshort">uncertainty on the computation</span></span><span class="gs-co-lneeds">builds on 11</span></a>
<a class="gs-co-layer gs-co-int" href="#course-scientific-ml-ch14"><span class="gs-co-n">14</span><span class="gs-co-lt"><span class="gs-co-lname">Differentiable physics</span><span class="gs-co-lshort">models as layers</span></span><span class="gs-co-lneeds">builds on 4, 8</span></a>
<a class="gs-co-layer gs-co-int" href="#course-scientific-ml-ch15"><span class="gs-co-n">15</span><span class="gs-co-lt"><span class="gs-co-lname">Hybrid models</span><span class="gs-co-lshort">emulators, learned closures, residual models</span></span><span class="gs-co-lneeds">builds on 9, 14</span></a>
<a class="gs-co-layer gs-co-par" href="#course-scientific-ml-ch16"><span class="gs-co-n">16</span><span class="gs-co-lt"><span class="gs-co-lname">Data, labels and validation without leakage</span><span class="gs-co-lshort">sampling, labels, blocking, and the twin ladder of references</span></span><span class="gs-co-lneeds">builds on 9</span></a>
<a class="gs-co-layer gs-co-par" href="#course-scientific-ml-ch17"><span class="gs-co-n">17</span><span class="gs-co-lt"><span class="gs-co-lname">Shift and generalisation</span><span class="gs-co-lshort">across sensors, regions and seasons</span></span><span class="gs-co-lneeds">builds on 16</span></a>
<a class="gs-co-layer gs-co-par" href="#course-scientific-ml-ch18"><span class="gs-co-n">18</span><span class="gs-co-lt"><span class="gs-co-lname">Calibration</span><span class="gs-co-lshort">reliability, coverage, proper scores</span></span><span class="gs-co-lneeds">builds on 11, 16</span></a>
<a class="gs-co-layer gs-co-tra" href="#course-scientific-ml-ch19"><span class="gs-co-n">19</span><span class="gs-co-lt"><span class="gs-co-lname">Scores and benchmarks</span><span class="gs-co-lshort">skill against baselines; GeoBench primitives, activities and cards</span></span><span class="gs-co-lneeds">builds on 16, 18</span></a>
<a class="gs-co-layer gs-co-tra" href="#course-scientific-ml-ch20"><span class="gs-co-n">20</span><span class="gs-co-lt"><span class="gs-co-lname">Decisions</span><span class="gs-co-lshort">expected utility, value of information, where to look next</span></span><span class="gs-co-lneeds">builds on 11, 18</span></a>
<a class="gs-co-layer gs-co-cap" href="#course-scientific-ml-capstone"><span class="gs-co-n">C</span><span class="gs-co-lt"><span class="gs-co-lname">an SSH map you can defend</span><span class="gs-co-lshort">The capstone</span></span><span class="gs-co-lneeds">builds on every chapter</span></a>
</div>

<div class="gs-legend" aria-label="Parts">
<div><span class="gs-chip gs-co-pro"></span><span class="gs-who">Part I · Foundations</span></div>
<div><span class="gs-chip gs-co-dif"></span><span class="gs-who">Part II · Representation</span></div>
<div><span class="gs-chip gs-co-cov"></span><span class="gs-who">Part III · The model</span></div>
<div><span class="gs-chip gs-co-lin"></span><span class="gs-who">Part IV · The problem</span></div>
<div><span class="gs-chip gs-co-int"></span><span class="gs-who">Part V · Physics in the loop</span></div>
<div><span class="gs-chip gs-co-par"></span><span class="gs-who">Part VI · Methodology</span></div>
<div><span class="gs-chip gs-co-tra"></span><span class="gs-who">Part VII · Evaluate and decide</span></div>
<div><span class="gs-chip gs-co-cap"></span><span class="gs-who">Capstone</span></div>
</div>

:::{div}
:class: gs-figcap
The chapters and the capstone in reading order, coloured by part; the right-hand column names the chapters each one builds on.
:::
::::

(course-scientific-ml-chain)=
## The chain

(fig-course-scientific-ml-chain)=
:::::{div}
:class: gs-figure

::::{div}
:class: gs-flow gs-co-chain

:::{div}
:class: gs-step gs-co-step gs-co-pro
{span .gs-name}`Tracks as a story` {span .gs-lvl}`ch. 0, 1` {span .gs-q}`$y = H\eta + \varepsilon$`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`A representation` {span .gs-lvl}`ch. 2–4` {span .gs-q}`basis, kernel or network`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-cov
{span .gs-name}`The prior` {span .gs-lvl}`ch. 5–7` {span .gs-q}`one Gaussian in four forms, or an ensemble`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-lin
{span .gs-name}`One day's map` {span .gs-lvl}`ch. 8` {span .gs-q}`OI, 4D-Var`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-lin
{span .gs-name}`Learned over many days` {span .gs-lvl}`ch. 9, 10` {span .gs-q}`hyperparameters; 4DVarNet`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-lin
{span .gs-name}`Inference` {span .gs-lvl}`ch. 11–13` {span .gs-q}`exact → approximate → amortized`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-int
{span .gs-name}`QG in the loop` {span .gs-lvl}`ch. 14, 15` {span .gs-q}`differentiable, then hybrid`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-par
{span .gs-name}`Honest validation` {span .gs-lvl}`ch. 16, 17` {span .gs-q}`leave one satellite out`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-par
{span .gs-name}`Calibrated spread` {span .gs-lvl}`ch. 18` {span .gs-q}`90 % intervals cover 90 %`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-tra
{span .gs-name}`Scored against DUACS` {span .gs-lvl}`ch. 19` {span .gs-q}`$\mu$ and $\lambda_x$`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-tra
{span .gs-name}`A decision` {span .gs-lvl}`ch. 20` {span .gs-q}`where to sample next`
:::

<div class="gs-arrow"></div>
<div class="gs-co-handover">and then it runs at scale</div>
<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-comp gs-step-dashed
{span .gs-name}`Then trained and served at scale` {span .gs-lvl}`orchestration chapters 18–20` {span .gs-q}`training runs, evaluation, serving`
:::
::::

:::{div}
:class: gs-figcap
Each box is one step from sparse tracks to a defended map, coloured by its part and labelled with the chapters that teach it.
The dashed box is where this course hands over.
:::
:::::

(course-scientific-ml-how-to-read)=
## How to read a chapter

The chain above goes from sparse altimeter tracks written as a probabilistic story, through representation, model and inference, to honest validation, calibration, scores and a decision. Each box names the chapters that teach it.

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

**core** chapters form the course; bilevel learning and probabilistic numerics are electives.

Every card says where its topic stands in GeoStack today (with the gaps the scientific-ML lens records), and links the maths, operator, algorithm and orchestration chapters it touches.

(course-scientific-ml-seam)=
## Forms against methods, targets against rungs

Two tables from the scientific-ML lens. The first says which form of a belief (chapters 5 and 6) makes which method (chapter 11) cheap. The second says what exists in the stack for each target (chapters 8–10, 13) on each rung (exact, approximate, amortized).

| Form | Method | Gives | In the stack |
| --- | --- | --- | --- |
| State space | exact | Kalman filter and smoother, O(T) | gaussx kalman_filter, rts_smoother |
| State space | moment matching | EKF, UKF, EP; with samples, the EnKF | gaussx nonlinear_kalman_filter; pyrox-ssm EP; pipekit-cycle EnKF |
| Precision | Laplace | INLA | pyrox-lgm inla |
| Moment | variational | SVGP | pyrox-gp svgp_elbo |
| Spectral | exact | Bayesian linear regression on features, $O(N D^2)$ | kernellib features + gaussx conditional |
| Transport | variational | flow guides | gauss_flows FlowGuide |
| Implicit | sampling; amortized | ABC; neural posterior estimation | gap; pieces |

| Target | Exact | Approximate | Amortized |
| --- | --- | --- | --- |
| Estimation (8) | today: gaussx conditional and Kalman; vardax OI | today: Laplace, 3D- and 4D-Var, moment matching, NUTS per plume; gap: SMC, particle filters, ABC | today: vardax AmortizedPosterior, FourDVarNet; pieces: neural posterior estimation |
| Learning (9) | today: exact evidence, kernel ridge regression | today: MAP, INLA, SVGP, flows, NumPyro and BlackJAX samplers | gap: neural processes, neural likelihood estimation |
| Bilevel (10) | today: hyperparameters through the Kalman evidence | today: implicit adjoints, collapsed ELBO | today: FourDVarNet |
| The computation (13) | gap: BayesCG, Bayesian quadrature, ODE filters | classical solvers give the point only | pieces: neural operators, as points |

"Today" and "gap" are as recorded in the scientific-ML lens on 1 December 2026, not re-checked against the repositories here.

(course-scientific-ml-bench)=
## What is scored, and against what

From [GeoBench](#lens-geobench), taught in chapters 16 and 19. A primitive is the kind of question, set by where the unknown sits relative to the data; an activity is why it is asked. Together they fix the reference and the score. The twin ladder says how far from the truth the reference is.

| Primitive | The unknown | Reference | Chapters |
| --- | --- | --- | --- |
| **Interpolation** | an observable where it was not observed | withheld observations | 3, 5, 16 |
| **State estimation** | a hidden state or parameter | a simulated truth, an oracle, rare ground truth | 8, 11, 12 |
| **Forecasting** | the state after the data end | the future, once it arrives | 5, 14, 15 |
| **Learning a map** | an emulator, a missing law, a code | the simulator; online scores; downstream probes | 4, 9, 15 |

| Activity | Question | Scored by | Chapters |
| --- | --- | --- | --- |
| **Discovery** | is something there nobody is watching? | POD, false alarms per area | 16, 19 |
| **Monitoring** | what is happening at known places? | event timing, wait-time coverage | 7, 18 |
| **Attribution** | who or what caused it? | link classification, confidence calibration | 18, 20 |
| **Analysis** | how much, how often, how is it changing? | coverage, SBC, budget totals | 11, 18 |

| Rung | The truth comes from | What appears |
| --- | --- | --- |
| **I · Identical twin** | the model used to invert it | the method's error alone |
| **II · Fraternal twin** | a richer model | model error |
| **III · Hybrid** | simulated signal in real noise and scenes | the quirks of real data |
| **IV · Real, with a reference** | controlled releases, withheld data, held-out years | the world |
| **V · Independent** | inventories, another network, a third sensor | someone else's measurement |

The [mathematical modelling](#course-modelling) course teaches the twin ladder and the oracle as part of the modelling cycle (chapters 11–13); this course uses them to score.

(course-scientific-ml-toolbox)=
## The reference toolbox

The libraries the sketches use; the stack's own libraries are named on each card.

:::{table} The reference toolbox.
:label: tbl-course-scientific-ml-toolbox
| Tool | Role | Use |
| --- | --- | --- |
| **JAX and Equinox** | Arrays, gradients, networks | Everything differentiable. |
| **NumPyro** | Probabilistic models and inference | NUTS, SVI, model families. |
| **optax** | Optimisation | Learning and MAP estimation. |
| **scikit-learn** | Validation, calibration and metrics | Group and blocked splits, calibration curves. |
| **flow libraries** | Transport maps | Normalizing flows for non-Gaussian beliefs. |
| **GeoStack** | The stack's own libraries | gaussx, kernellib, functax, geonnax, pyrox, vardax, argminax, plumax, pipekit: named in each card. |
:::

(course-scientific-ml-steps)=
## Where GeoStack meets this course

The shelves of the scientific-ML lens and the chapters that use them.

:::{table} Where GeoStack meets this course.
:label: tbl-course-scientific-ml-steps
| Shelf | Libraries | Chapters | What this course adds |
| --- | --- | --- | --- |
| describe | **mathax: functax, kernellib, geonnax** | [2](#course-scientific-ml-ch2), [4](#course-scientific-ml-ch4) | Representations. |
| fit | **inferax and pyrox: gaussx, vardax, filterax, argminax, pyrox-\*** | [5](#course-scientific-ml-ch5), [12](#course-scientific-ml-ch12) | Models and inference. |
| physics and assemble | **GeoNumerics and GeoModels: gridax, radtrax, plumax, sesmax** | [14](#course-scientific-ml-ch14), [15](#course-scientific-ml-ch15) | Physics in the loop. |
| orchestrate | **pipekit-train, pipekit-evaluate, diagnostix** | [9](#course-scientific-ml-ch9), [19](#course-scientific-ml-ch19) | Training and scoring. |
| No home yet | **probabilistic numerics, SMC and ABC, methodology, decisions** | [11](#course-scientific-ml-ch11), [13](#course-scientific-ml-ch13), [16](#course-scientific-ml-ch16), [18](#course-scientific-ml-ch18), [20](#course-scientific-ml-ch20) | The gaps noted in the scientific-ML lens, plus methodology. |
:::

(course-scientific-ml-trad)=
## From a traditional course to our chapters

Where each topic of a standard probabilistic-ML or deep-learning course lands here, with a free resource to read alongside. The last row lists chapters a general course rarely covers.

:::{table} From a traditional course to our chapters.
:label: tbl-course-scientific-ml-trad
| Traditional topic | Here | Free resource |
| --- | --- | --- |
| Probability and Bayesian inference | [1](#course-scientific-ml-ch1), [11](#course-scientific-ml-ch11) | [MacKay, Information Theory, Inference, and Learning Algorithms](https://www.inference.org.uk/mackay/itila/) |
| Linear models and bases | [2](#course-scientific-ml-ch2) | [Murphy, Probabilistic Machine Learning (books 1 and 2)](https://probml.github.io/pml-book/) |
| Gaussian processes | [3](#course-scientific-ml-ch3), [5](#course-scientific-ml-ch5) | [Rasmussen and Williams, Gaussian Processes for Machine Learning](https://gaussianprocess.org/gpml/) |
| Deep learning | [4](#course-scientific-ml-ch4) | [Dive into Deep Learning](https://d2l.ai/) |
| Probabilistic graphical models and families | [7](#course-scientific-ml-ch7) | [Murphy, Probabilistic Machine Learning (books 1 and 2)](https://probml.github.io/pml-book/) |
| Bayesian filtering and smoothing | [5](#course-scientific-ml-ch5), [8](#course-scientific-ml-ch8) | [Särkkä and Svensson, Bayesian Filtering and Smoothing (2nd ed.)](https://users.aalto.fi/~ssarkka/) |
| Variational inference and MCMC | [11](#course-scientific-ml-ch11) | [Murphy, Probabilistic Machine Learning (books 1 and 2)](https://probml.github.io/pml-book/) |
| Simulation-based inference | [12](#course-scientific-ml-ch12) | [Cranmer, Brehmer and Louppe, The frontier of simulation-based inference (PNAS, 2020)](https://arxiv.org/abs/1911.01429) |
| Probabilistic numerics | [13](#course-scientific-ml-ch13) | [Hennig, Osborne and Kersting, Probabilistic Numerics](https://www.probabilistic-numerics.org/textbooks/) |
| Physics-informed and hybrid ML | [14](#course-scientific-ml-ch14), [15](#course-scientific-ml-ch15) | [Machine Learning and the Physical Sciences (Rev. Mod. Phys., 2019)](https://arxiv.org/abs/1903.10563) |
| Cross-validation for structured data | [16](#course-scientific-ml-ch16) | [Roberts et al., Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure (Ecography, 2017)](https://doi.org/10.1111/ecog.02881) |
| Proper scores and calibration | [18](#course-scientific-ml-ch18) | [Gneiting and Raftery, Strictly proper scoring rules (JASA, 2007)](https://doi.org/10.1198/016214506000001437) |
| Probabilistic ML for engineering decisions | [20](#course-scientific-ml-ch20) | [Goulet, Probabilistic Machine Learning for Civil Engineers](https://profs.polymtl.ca/jagoulet/Site/Goulet_web_page_BOOK.html) |
| Estimation versus learning, bilevel, shift, benchmarks | [8](#course-scientific-ml-ch8), [9](#course-scientific-ml-ch9), [10](#course-scientific-ml-ch10), [17](#course-scientific-ml-ch17), [19](#course-scientific-ml-ch19) |  |
:::

(course-scientific-ml-code-conventions)=
## Code conventions

Each card's sketch is its build step on Gulf Stream altimetry: a paragraph defining every symbol, a shapes header, then above each line the equation it computes in Unicode with its units in brackets, as in `# η̂ = B Hᵀ (H B Hᵀ + R)⁻¹ y [m]`, and the shape it produces. Models are written in NumPyro and networks in Equinox; scikit-learn supplies splits, calibration and metrics. Library calls use the public APIs of the packages imported below, unchecked against any version; helpers the sketches name but do not define are left for the student to write, and GeoStack libraries are named on the cards, not called in the sketches. Nothing has been run. `[–]` marks a dimensionless quantity.

```{code-block} python
:caption: The imports every sketch assumes.
import equinox as eqx
import jax
import jax.numpy as jnp
import numpy as np
import numpyro
import numpyro.distributions as dist
import optax
import pandas as pd
import scipy
from numpyro.infer import MCMC, NUTS, SVI, Predictive, Trace_ELBO
from numpyro.infer.autoguide import AutoNormal
from properscoring import crps_ensemble
from scipy import stats
from scipy.spatial import cKDTree
from sklearn.calibration import calibration_curve
from sklearn.gaussian_process import GaussianProcessRegressor
from sklearn.gaussian_process.kernels import RBF, Matern, WhiteKernel
from sklearn.isotonic import IsotonicRegression
from sklearn.linear_model import Ridge
from sklearn.model_selection import GroupKFold, KFold, cross_val_score
```

(course-scientific-ml-part-1)=
## Part I · Foundations

Why learning from geoscience data needs physics and uncertainty, and probability as the language for both.

(course-scientific-ml-ch0)=
### 0 · Why scientific ML: data, physics and uncertainty together

**Core** · the three ingredients and the ways they fail · stages 1 · Tracks, 2 · Prior, 3 · Map

A weather forecaster combines what physics says should happen, what the instruments saw, and how sure each is. Scientific machine learning is that habit made precise, so a computer can do it at scale.

Builds on
: nothing: start here

Concepts
: what makes geoscience data different (sparse labels, strong autocorrelation, physics constraints, rare extremes, many sensors); the three questions of every model (what do I believe, what do I compute, how do I know); estimation versus learning; where physics enters; what counts as success.

Trade-offs
: A pure network learns fast and extrapolates badly; pure physics is trusted and slow and misses what it does not model; a hybrid needs both skill sets.

Geoscience
: Mapping SSH needs all three ingredients: sparse tracks (data), geostrophy and QG dynamics (physics), and an error bar that grows between tracks (uncertainty).

ML
: This is the course's subject; the other courses meet ML in passing.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: JAX, NumPyro, optax, scikit-learn.

In GeoStack
: The scientific-ML lens maps the whole arc onto mathax, inferax, pyrox and pipekit; this course is that lens in course form.

Maths for Earth Scientists
: [15 · Randomness, Hazard and Space](#course-maths-m15)

Operators
: [13 · Emulators and hybrids](#course-operators-ch13)

Algorithms
: [20 · Optimisation](#course-algorithms-ch20); [22 · Monte Carlo](#course-algorithms-ch22)

Orchestration
: [18 · Evaluation runs](#course-orchestration-ch18)

Across scales
: Track, eddy, basin, globe: each scale changes which ingredient dominates.
:::

:::{caution} Pitfall
A network with no uncertainty used for an inventory; physics left out because the data seemed enough.
:::

::::{exercise} Build
:label: course-scientific-ml-build-0
:nonumber:
Write the SSH mapping problem as three questions (believe, compute, check) for one 10-day window.
::::

::::{solution} course-scientific-ml-build-0
:class: dropdown
The three questions for an SSH map. $\eta$ is the sea-surface height field, $y$ the along-track SLA, $H$ the observation operator, $R$ the noise covariance.

```python
# Shapes: N_o along-track points in a 10-day window; N_y × N_x map

# three questions for one map: believe, compute, check
# believe: p(η) a space–time prior; p(y | η) = 𝒩(Hη, R)
# compute: p(η | y), its mean and spread on the grid   [m]
# check:   RMSE and resolution on a withheld satellite   [m], [km]
plan = {
    "believe": "Matérn prior, 100 km and 10 days; 3 cm noise",
    "compute": "OI, 4D-Var with QG, or a trained network",
    "check": "leave one satellite out; score against DUACS",
}
```
::::

(course-scientific-ml-ch1)=
### 1 · Probability as a modelling language

**Core** · generative stories, likelihood, prior, posterior · stages 2 · Prior

Before guessing how much gas leaked, write down how the picture you see could have been made: some gas, some wind, some noise. Probability lets you run that story backwards.

Builds on
: [0 · Why scientific ML: data, physics and uncertainty together](#course-scientific-ml-ch0)

Concepts
: random variables and densities; the generative story of the data; likelihood p(y | x) and prior p(x); Bayes' rule and the posterior; conjugacy; the evidence; point estimates as summaries of a posterior; plates and graphical models.

Trade-offs
: A full posterior answers every question and costs the most; a point estimate answers one and hides its uncertainty.

Geoscience
: The day's tracks as a generative story: a space–time Gaussian field observed along tracks with 3 cm noise; running it backwards is the map.

ML
: Every loss is a negative log-likelihood under some story; writing the story makes the assumption visible.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: NumPyro, JAX.

In GeoStack
: pyrox builds models on NumPyro; plumax writes the plume story as one.

Maths for Earth Scientists
: [8 · Measurement and Error](#course-maths-m8); [15 · Randomness, Hazard and Space](#course-maths-m15)

Operators
: [8 · Covariance and point processes](#course-operators-ch8); [14 · Inverse operators](#course-operators-ch14)

Algorithms
: [22 · Monte Carlo](#course-algorithms-ch22)

Orchestration
: none

Across scales
: One day's tracks, a year of maps, a basin: the same story nested in a hierarchy.
:::

:::{caution} Pitfall
A likelihood that ignores correlated noise; a prior chosen for convenience and never checked.
:::

::::{exercise} Build
:label: course-scientific-ml-build-1
:nonumber:
Write the day's tracks as a NumPyro model and sample prior tracks.
::::

::::{solution} course-scientific-ml-build-1
:class: dropdown
A generative story for one day's tracks: a Matérn field with variance $\sigma^2$ and length $\ell$, observed with 3 cm noise.

```python
# Shapes: N_o observations; N grid cells

# the generative story of a day's tracks
def ssh_model(obs_xy=None, sla=None):
    variance = numpyro.sample("sigma2", dist.HalfNormal(0.1))
    length = numpyro.sample("ell", dist.LogNormal(jnp.log(100e3), 0.3))
    cov = matern32(obs_xy, obs_xy, variance, length) + 0.03**2 * jnp.eye(len(obs_xy))
    # y ~ 𝒩(0, K + R): the field integrated out   [m]
    numpyro.sample("y", dist.MultivariateNormal(jnp.zeros(len(obs_xy)), cov), obs=sla)


prior_draws = Predictive(ssh_model, num_samples=20)(key, obs_xy=obs_xy)["y"]
```
::::

(course-scientific-ml-part-2)=
## Part II · Representation

How a function is written down before anything is learned: fixed bases, kernels, networks.

(course-scientific-ml-ch2)=
### 2 · Bases: fixed expansions

**Core** · $f = \sum_d z_d \phi_d$ with fixed $\phi$ · stages 2 · Prior

Lego bricks of fixed shapes can build many things; you only choose how many of each. A fixed basis is a set of bricks for functions, and learning means choosing the counts.

Builds on
: [1 · Probability as a modelling language](#course-scientific-ml-ch1)

Concepts
: basis expansions; polynomials, splines, Fourier series, spherical harmonics, wavelets; least-squares and Galerkin projection; regularisation; how many basis functions; linear in the coefficients so exact inference stays cheap.

Trade-offs
: Fixed bases are interpretable and cheap, and need the right basis chosen in advance.

Geoscience
: SSH in a fixed Fourier or wavelet basis on the Gulf Stream box; MIOST maps in wavelets.

ML
: Random Fourier features turn a kernel into a fixed basis; the first layers of a network are a learned one.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: numpy, JAX.

In GeoStack
: functax: Chebyshev, B-spline, Fourier, spherical-harmonic and wavelet bases; project by least squares, Galerkin or a variational fit.

Maths for Earth Scientists
: [2 · Fluid Dynamics](#course-maths-m2); [9 · Cyclicity and Climate](#course-maths-m9)

Operators
: [4 · Transforms](#course-operators-ch4)

Algorithms
: [21 · Interpolation](#course-algorithms-ch21)

Orchestration
: none

Across scales
: The number of basis functions sets the resolution of what can be learned.
:::

:::{caution} Pitfall
Too many basis functions fitted to noise; a basis that cannot represent the signal.
:::

::::{exercise} Build
:label: course-scientific-ml-build-2
:nonumber:
Fit SSH on a Fourier basis by ridge, choosing $\lambda$ by blocked CV.
::::

::::{solution} course-scientific-ml-build-2
:class: dropdown
A fixed Fourier basis on the box, fitted by ridge regression. $\phi_d$ are the basis functions and $z$ their coefficients.

```python
# Shapes: N_o observations; D = 2 · 32² Fourier features

# η(x) = Σ_d z_d φ_d(x), φ a fixed Fourier basis on the box   [m]
# (N_o, 2) → (N_o, D)
kx, ky = jnp.meshgrid(jnp.arange(32), jnp.arange(32))
phase_x = obs_x[:, None] * kx.ravel() / Lx
phase = 2 * jnp.pi * (phase_x + obs_y[:, None] * ky.ravel() / Ly)
design = jnp.concatenate([jnp.cos(phase), jnp.sin(phase)], axis=1)

# ridge solution: z = (ΦᵀΦ + λI)⁻¹ Φᵀ y, λ chosen by blocked CV   [m]
coef = Ridge(alpha=1e-2, fit_intercept=False).fit(design, sla).coef_
```
::::

(course-scientific-ml-ch3)=
### 3 · Kernels and Gaussian processes

**Core** · kernels, features, RKHS, GP regression · stages 2 · Prior, 3 · Map

Things close together tend to be alike. A kernel says how alike, as a function of distance, and a Gaussian process turns that sentence into a full prediction with error bars.

Builds on
: [2 · Bases: fixed expansions](#course-scientific-ml-ch2)

Concepts
: kernels and their hyperparameters (Matérn, RBF, periodic, on the sphere); Gaussian processes as distributions over functions; GP regression and its $\mathcal{O}(N^3)$ cost; random Fourier and Nyström features; kernel ridge regression; kernel two-sample tests (MMD).

Trade-offs
: GPs give calibrated uncertainty on small data and scale badly without features, sparsity or structure.

Geoscience
: Optimal interpolation (DUACS) is GP regression with a space–time covariance of about 100 km and 10 days.

ML
: Kernels underlie attention, and MMD compares an emulator's outputs with the simulator's.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: kernellib-style code; GPJax, GPyTorch.

In GeoStack
: kernellib: kernels, random Fourier and Nyström features, KRR, MMD and HSIC.

Maths for Earth Scientists
: [15 · Randomness, Hazard and Space](#course-maths-m15)

Operators
: [3 · Integral operators](#course-operators-ch3); [8 · Covariance and point processes](#course-operators-ch8)

Algorithms
: [21 · Interpolation](#course-algorithms-ch21)

Orchestration
: none

Across scales
: Exact GPs to thousands of points, features and structure to millions.
:::

:::{caution} Pitfall
Hyperparameters fitted to one scene and reused everywhere; an $\mathcal{O}(N^3)$ GP on a full image.
:::

::::{exercise} Build
:label: course-scientific-ml-build-3
:nonumber:
Map one day by OI as GP regression, with its standard deviation.
::::

::::{solution} course-scientific-ml-build-3
:class: dropdown
Optimal interpolation as GP regression in space and time. K is the covariance among observations, K\* between observations and grid.

```python
# Shapes: N_o observations; N grid cells

# OI as GP regression   [m], [m²]
# E[η*] = K*ᵀ (K + R)⁻¹ y,  Var = k** − K*ᵀ (K + R)⁻¹ K*
kernel = 0.1**2 * Matern(length_scale=[100e3, 100e3, 10 * 86400.0], nu=1.5)
gp = GaussianProcessRegressor(kernel + WhiteKernel(0.03**2), optimizer=None)
gp.fit(obs_xyt, sla)

# (N, 3) → (N,), (N,)
mean, sd = gp.predict(grid_xyt, return_std=True)
```
::::

(course-scientific-ml-ch4)=
### 4 · Networks

**Core** · MLPs, CNNs, encodings, neural fields · stages 3 · Map

A network is a set of bricks that reshapes itself to fit the data. It can build almost anything, which is both why it works and why it needs watching.

Builds on
: [2 · Bases: fixed expansions](#course-scientific-ml-ch2)

Concepts
: multilayer perceptrons, activations and initialisation; convolutional networks and translation equivariance; U-Nets; positional encodings and neural fields; training by gradient descent; overfitting and regularisation.

Trade-offs
: Networks fit anything given enough data and fail quietly outside it; inductive biases (convolution, equivariance) buy data efficiency.

Geoscience
: A U-Net from gridded sparse tracks to the full map; a neural field $\eta(x, y, t)$.

ML
: This is the ML most people mean; here it is one representation among three.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: Equinox, Flax, optax.

In GeoStack
: geonnax: layers, positional encoders, neural operators.

Maths for Earth Scientists
: [6 · Rates of Change](#course-maths-m6)

Operators
: [12 · Neural operators](#course-operators-ch12)

Algorithms
: [20 · Optimisation](#course-algorithms-ch20)

Orchestration
: [19 · Training at scale](#course-orchestration-ch19)

Across scales
: Convolutions share weights across positions: the same filter at every scale of a pyramid.
:::

:::{caution} Pitfall
Training on few scenes without augmentation; trusting a network outside its training range.
:::

::::{exercise} Build
:label: course-scientific-ml-build-4
:nonumber:
Train a small U-Net from gridded tracks to OSSE truth.
::::

::::{solution} course-scientific-ml-build-4
:class: dropdown
A U-Net from sparse gridded tracks to a full map.

```python
# Shapes: input (T, 2, H, W): gridded tracks and a mask; output (H, W)

# U-Net from sparse gridded tracks to the full map   [m]
class SSHUNet(eqx.Module):
    down: list
    up: list

    def __call__(self, x):
        skips = []
        for block in self.down:
            x = block(x)
            skips.append(x)
            x = avg_pool(x)
        for block, skip in zip(self.up, reversed(skips)):
            x = block(jnp.concatenate([upsample(x), skip]))
        return x[0]
```
::::

(course-scientific-ml-part-3)=
## Part III · The model

What you believe before the data arrive: how the uncertainty is held, and which family holds it.

(course-scientific-ml-ch5)=
### 5 · One Gaussian, four forms

**Core** · moment, precision, spectral, state space · stages 2 · Prior

The same smooth random field can be written as a big table of correlations, a sparse list of neighbour links, a sum of waves, or a recipe stepped through time. Each makes a different computation cheap.

Builds on
: [3 · Kernels and Gaussian processes](#course-scientific-ml-ch3)

Concepts
: the moment form (dense covariance, $\mathcal{O}(N^3)$); the precision form from an SPDE (sparse, GMRF); the spectral form (features, $\mathcal{O}(N D^2)$); the state-space form from a linear SDE (Kalman, $\mathcal{O}(T)$); one Matérn field in all four; which form makes which method cheap.

Trade-offs
: Choose the form by the data's shape: long time series to state space, big grids to precision, global fields to spectral.

Geoscience
: The same SSH prior as a dense covariance (OI), a sparse precision (SPDE), random features, or a state-space model in time.

ML
: Sparse GPs, structured kernels and linear-time sequence models are these forms under other names.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: JAX, `scipy.sparse`.

In GeoStack
: gaussx: dense operators and conditional, `spde_precision`, MaternSDE and `kalman_filter`; kernellib spectral features; pyrox-gauss GMRF distributions.

Maths for Earth Scientists
: [11 · Systems and Vibrations](#course-maths-m11); [13 · Dynamic Processes](#course-maths-m13)

Operators
: [5 · Change of domain](#course-operators-ch5); [8 · Covariance and point processes](#course-operators-ch8)

Algorithms
: [19 · Iterative solvers](#course-algorithms-ch19)

Orchestration
: none

Across scales
: Each form scales along a different axis: time, grid size, or number of features.
:::

:::{caution} Pitfall
A dense covariance where a sparse precision or a state-space form would do.
:::

::::{exercise} Build
:label: course-scientific-ml-build-5
:nonumber:
Write one Matérn process in moment and state-space form and check both agree.
::::

::::{solution} course-scientific-ml-build-5
:class: dropdown
One Matérn process in time in moment and state-space forms, giving the same posterior.

```python
# Shapes: T days at one cell

# one Matérn-3/2 process in time, two forms
# moment: K_ij = σ² (1 + √3|tᵢ−tⱼ|/ℓ) e^{−√3|tᵢ−tⱼ|/ℓ}  → dense solve, O(T³)
# state space: dx = F x dt + L dW,  x = (η, dη/dt)  → Kalman, O(T)
cov = matern32_time(t, t, 0.1**2, 10.0) + 0.03**2 * jnp.eye(len(t))
mean_dense = cov_star @ jnp.linalg.solve(cov, y)

sde = MaternSDE(order=1, variance=0.1**2, length_scale=10.0)
mean_kalman = rts_smoother(kalman_filter(sde, t, y, noise_var=0.03**2))
assert jnp.allclose(mean_dense, mean_kalman, atol=1e-4)
```
::::

(course-scientific-ml-ch6)=
### 6 · Beyond the Gaussian

**Core** · ensembles, transport maps and flows, implicit simulators · stages 2 · Prior, 4 · Uncertainty

Not every belief is a bell curve. Sometimes you hold it as a crowd of examples, sometimes as a stretched and bent bell curve, and sometimes only as a machine that makes examples.

Builds on
: [5 · One Gaussian, four forms](#course-scientific-ml-ch5)

Concepts
: ensembles as samples, and their rank limit; transport maps and normalizing flows; implicit models known only through a simulator; when Gaussian is good enough.

Trade-offs
: Ensembles handle any nonlinearity at the cost of rank; flows are flexible and need training; implicit models are the most realistic and the hardest to infer with.

Geoscience
: An ensemble of QG forecasts as the belief; NATL60 as an implicit simulator for training.

ML
: Normalizing flows and diffusion models are transport maps; simulators train amortized posteriors.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: NumPyro, distrax or flowjax.

In GeoStack
: gaussx ensemble covariance; pipekit-cycle EnKF; `gauss_flows`; plumax, sesmax and radtrax as simulators.

Maths for Earth Scientists
: [3 · Earth's Scales](#course-maths-m3); [15 · Randomness, Hazard and Space](#course-maths-m15)

Operators
: [8 · Covariance and point processes](#course-operators-ch8); [13 · Emulators and hybrids](#course-operators-ch13)

Algorithms
: [22 · Monte Carlo](#course-algorithms-ch22)

Orchestration
: none

Across scales
: Ensemble size must grow with the number of directions that matter.
:::

:::{caution} Pitfall
An ensemble too small for its dimension; a flow trusted in its tails.
:::

::::{exercise} Build
:label: course-scientific-ml-build-6
:nonumber:
Run a 30-member QG ensemble and localise its covariance.
::::

::::{solution} course-scientific-ml-build-6
:class: dropdown
An ensemble of QG forecasts as a belief, and why it needs localisation.

```python
# Shapes: M = 30 QG members; N cells

# an ensemble as the belief: mean and low-rank covariance   [m], [m²]
members = jax.vmap(lambda k: qg_run(perturb(psi0, k), days=10))(keys)
ens_mean = members.mean(0)
anomalies = (members - ens_mean) / jnp.sqrt(30 - 1)

# rank ≤ 29: localisation needed before it is a usable covariance
cov_lowrank = anomalies.T @ anomalies
cov_localised = cov_lowrank * gaspari_cohn(distances, 200e3)
```
::::

(course-scientific-ml-ch7)=
### 7 · Model families

**Core** · GPs, latent Gaussian models, state space, Bayesian networks, extremes, point processes · stages 2 · Prior, 3 · Map

Families are model shapes that keep turning up: a smooth curve, a hidden state that evolves, a rare extreme, a stream of events. Recognising the family tells you which tools already exist.

Builds on
: [5 · One Gaussian, four forms](#course-scientific-ml-ch5); [6 · Beyond the Gaussian](#course-scientific-ml-ch6)

Concepts
: Gaussian processes; latent Gaussian models with non-Gaussian likelihoods; state-space models; Bayesian neural networks; extreme-value models (GEV, GPD); point processes (Poisson, renewal, Hawkes) with marks and thinning.

Trade-offs
: A known family brings tested inference; a bespoke model fits better and must be validated from scratch.

Geoscience
: A state-space family with QG dynamics, whose exact inference is the Kalman filter.

ML
: Bayesian networks and deep state-space models are families with learned parts.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: NumPyro.

In GeoStack
: pyrox-gp, pyrox-lgm, pyrox-ssm, pyrox-nn, pyrox-xtreme on NumPyro; `plumax.population` for detection probability and persistency.

Maths for Earth Scientists
: [3 · Earth's Scales](#course-maths-m3); [15 · Randomness, Hazard and Space](#course-maths-m15)

Operators
: [8 · Covariance and point processes](#course-operators-ch8)

Algorithms
: [22 · Monte Carlo](#course-algorithms-ch22)

Orchestration
: none

Across scales
: Point processes aggregate events into rates at any time scale.
:::

:::{caution} Pitfall
A Poisson model for bursty, self-exciting sources; thinning by overpasses ignored.
:::

::::{exercise} Build
:label: course-scientific-ml-build-7
:nonumber:
Filter a month of tracks with a Kalman filter on linearised QG.
::::

::::{solution} course-scientific-ml-build-7
:class: dropdown
A linear-Gaussian state-space model with linearised QG dynamics M and observation operator H.

```python
# Shapes: T daily states; observations on tracks

# a state-space family: η_{t+1} = M(η_t) + q,  y_t = H_t η_t + r
# with M linearised QG, the Kalman filter is its exact inference
def lgssm_step(carry, inputs):
    mean, cov = carry
    obs, obs_op = inputs
    mean_p, cov_p = qg_tangent @ mean, qg_tangent @ cov @ qg_tangent.T + q_cov
    gain = cov_p @ obs_op.T @ jnp.linalg.inv(obs_op @ cov_p @ obs_op.T + r_cov)
    mean_u = mean_p + gain @ (obs - obs_op @ mean_p)
    return (mean_u, cov_p - gain @ obs_op @ cov_p), None
```
::::

(course-scientific-ml-part-4)=
## Part IV · The problem

What you compute once the data arrive: the target (a state, a parameter, both, or the computation itself) and the method, exact, approximate or amortized.

(course-scientific-ml-ch8)=
### 8 · Estimation: one state per instance

**Core** · x per instance, the model fixed · stages 3 · Map

A detective solving one case uses what is known about criminals in general and the clues of this case. Estimation is solving one case: this plume, this ocean state, with the model held fixed.

Builds on
: [1 · Probability as a modelling language](#course-scientific-ml-ch1); [5 · One Gaussian, four forms](#course-scientific-ml-ch5)

Concepts
: the target $p(x \mid y; \theta)$ and its mode; optimal interpolation, 3D-Var and 4D-Var; filters and smoothers; per-instance inversions; the role of the prior; how estimation differs from learning.

Trade-offs
: Per-instance estimation is accurate and costs a solve per instance; amortizing it (chapter 12) trades accuracy for speed.

Geoscience
: One day's map estimated with the model fixed: OI, or 4D-Var with QG.

ML
: Inference at test time in a probabilistic model is estimation.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: JAX, optax, NumPyro.

In GeoStack
: vardax (OI, 3D- and 4D-Var), filterax, argminax, plumax per-plume inversions.

Maths for Earth Scientists
: [8 · Measurement and Error](#course-maths-m8)

Operators
: [14 · Inverse operators](#course-operators-ch14)

Algorithms
: [20 · Optimisation](#course-algorithms-ch20)

Orchestration
: none

Across scales
: One instance at a time; amortization scales it to an archive.
:::

:::{caution} Pitfall
A posterior mode reported as if it were the answer; the prior dominating without saying so.
:::

::::{exercise} Build
:label: course-scientific-ml-build-8
:nonumber:
Map one day by OI and by 4D-Var with QG, and compare.
::::

::::{solution} course-scientific-ml-build-8
:class: dropdown
Estimating one day's state with the model fixed: OI, and 4D-Var with QG. B is the background covariance.

```python
# Shapes: one day's map; N_o points in a ±5-day window

# estimate one state η with the model fixed: OI
# η̂ = B Hᵀ (H B Hᵀ + R)⁻¹ y   [m]
innovation_cov = obs_op @ background_cov @ obs_op.T + 0.03**2 * jnp.eye(n_obs)
weights = jax.scipy.linalg.solve(innovation_cov, sla, assume_a="pos")
analysis = background_cov @ obs_op.T @ weights

# the same day by 4D-Var with QG as the model: vardax   [m]
analysis_4dvar = vdx.fourdvar(qg_model, background, tracks, b_cov, r_cov)
```
::::

(course-scientific-ml-ch9)=
### 9 · Learning: parameters over a dataset

**Core** · $\theta$ once, over many instances · stages 2 · Prior

A detective school studies thousands of cases to learn what clues mean. Learning fits the shared parameters once, from many instances, so each new case is easier.

Builds on
: [1 · Probability as a modelling language](#course-scientific-ml-ch1); [4 · Networks](#course-scientific-ml-ch4)

Concepts
: the target $p(\theta \mid \mathcal{D})$ or its mode; empirical risk and maximum likelihood; regularisation as a prior; stochastic optimisation; hyperparameters; the evidence for model comparison.

Trade-offs
: More data reduces variance; more parameters reduce bias and need more data; a prior trades one for the other.

Geoscience
: Covariance hyperparameters, or network weights, learned once over many days.

ML
: Training is learning; this chapter places it beside estimation instead of replacing it.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: optax, Equinox, NumPyro.

In GeoStack
: pipekit-train with geonnax and pyrox models; `gauss_flows`.

Maths for Earth Scientists
: [8 · Measurement and Error](#course-maths-m8)

Operators
: [15 · Optimisation as an operator](#course-operators-ch15)

Algorithms
: [20 · Optimisation](#course-algorithms-ch20)

Orchestration
: [19 · Training at scale](#course-orchestration-ch19)

Across scales
: Learning improves with the number of independent instances, not of pixels.
:::

:::{caution} Pitfall
Hyperparameters tuned on the test set; reporting training loss as skill.
:::

::::{exercise} Build
:label: course-scientific-ml-build-9
:nonumber:
Learn the covariance hyperparameters over a year of days by maximum evidence.
::::

::::{solution} course-scientific-ml-build-9
:class: dropdown
Learning covariance hyperparameters $\theta$ over many days by maximising the evidence.

```python
# Shapes: N_days training days; θ = (σ², ℓ_x, ℓ_t)

# learn θ once over many days by maximising Σ_days log p(y_day | θ)   [–]
def neg_evidence(log_theta):
    variance, length_x, length_t = jnp.exp(log_theta)
    return -sum(
        gp_log_evidence(d.xyt, d.sla, variance, length_x, length_t, 0.03**2)
        for d in training_days
    )


log_theta = optax_minimise(neg_evidence, jnp.log(jnp.array([0.01, 100e3, 10.0])))
```
::::

(course-scientific-ml-ch10)=
### 10 · Bilevel: learning through estimation

*Elective* · $\theta$ through $x^\star(\theta)$ · stages 3 · Map

Sometimes the thing you want to learn only shows up through the cases you solve: how a detective's habits change the verdicts. Bilevel learning tunes the habits by looking at the verdicts.

Builds on
: [8 · Estimation: one state per instance](#course-scientific-ml-ch8); [9 · Learning: parameters over a dataset](#course-scientific-ml-ch9)

Concepts
: inner estimation and outer learning; implicit differentiation of the argmin; unrolled solvers; learning background covariances and model error through assimilation; learned optimisers.

Trade-offs
: Implicit gradients are exact at convergence and need a well-posed inner problem; unrolling is simple and costs memory.

Geoscience
: 4DVarNet: an inner variational map with a learned prior and solver, trained through it on OSSE days.

ML
: Hyperparameter tuning and meta-learning are bilevel problems.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: JAX, optimistix-style implicit differentiation.

In GeoStack
: `argminax.adjoint`, pipekit-cycle ImplicitAdjoint, vardax FourDVarNet.

Maths for Earth Scientists
: [6 · Rates of Change](#course-maths-m6)

Operators
: [15 · Optimisation as an operator](#course-operators-ch15)

Algorithms
: [20 · Optimisation](#course-algorithms-ch20)

Orchestration
: [14 · Cycling](#course-orchestration-ch14)

Across scales
: The inner problem is solved per instance; the outer one once.
:::

:::{caution} Pitfall
An inner problem that is not converged when implicit gradients assume it is.
:::

::::{exercise} Build
:label: course-scientific-ml-build-10
:nonumber:
Train a minimal 4DVarNet on OSSE days.
::::

::::{solution} course-scientific-ml-build-10
:class: dropdown
4DVarNet as a bilevel problem: an inner variational solve with a learned prior $\Phi_\theta$ and solver, an outer loss on OSSE truth.

```python
# Shapes: batch of B days; inner iterations K

# 4DVarNet: inner η*(θ) = argmin ‖y − Hη‖² + ‖η − Φ_θ(η)‖², solved by a learned
# gradient solver; outer loss ‖η*(θ) − η_true‖² on OSSE days   [m²]
def inner(theta, obs, mask):
    eta = jnp.zeros_like(obs)
    for _ in range(10):
        grad = jax.grad(
            lambda e: (
                jnp.sum(mask * (obs - e) ** 2) + jnp.sum((e - prior_net(theta, e)) ** 2)
            )
        )(eta)
        eta = eta - solver_net(theta, grad)
    return eta


def outer(theta):
    mapped = jax.vmap(inner, (None, 0, 0))(theta, ys, ms)
    return jnp.mean((mapped - truths) ** 2)
```
::::

(course-scientific-ml-ch11)=
### 11 · Inference: exact and approximate

**Core** · conditioning, Kalman, MAP and Laplace, moment matching, variational, sampling · stages 3 · Map, 4 · Uncertainty

When the sum can be done exactly, do it. When it cannot, replace the belief with something you can compute: its peak and curvature, a matched bell curve, the closest simple shape, or a crowd of samples.

Builds on
: [5 · One Gaussian, four forms](#course-scientific-ml-ch5); [8 · Estimation: one state per instance](#course-scientific-ml-ch8)

Concepts
: exact Gaussian conditioning and the Kalman filter as the first rung; MAP and Laplace, INLA; moment matching (EKF, UKF, EP, EnKF); variational inference and the ELBO; MCMC (HMC, NUTS), SMC and ABC; which form makes which method cheap (the seam).

Trade-offs
: Exact is cheapest when it applies; Laplace is fast and local; VI is scalable and biased; sampling is asymptotically exact and slow.

Geoscience
: Exact conditioning on a window, SVGP at basin scale, NUTS on the hyperparameters.

ML
: Variational autoencoders, Laplace approximations of networks and SG-MCMC are these methods applied to networks.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: NumPyro (NUTS, SVI), BlackJAX.

In GeoStack
: gaussx conditional and Kalman filters; argminax `laplace_mode`; pyrox-lgm INLA; pyrox-gp SVGP; plumax NUTS. Gap: SMC, particle filters and ABC.

Maths for Earth Scientists
: [8 · Measurement and Error](#course-maths-m8); [15 · Randomness, Hazard and Space](#course-maths-m15)

Operators
: [14 · Inverse operators](#course-operators-ch14)

Algorithms
: [22 · Monte Carlo](#course-algorithms-ch22)

Orchestration
: none

Across scales
: Exact for linear-Gaussian blocks, approximate elsewhere: hybrid inference at scale.
:::

:::{caution} Pitfall
NUTS without checking $\hat{R}$ and divergences; VI intervals read as calibrated.
:::

::::{exercise} Build
:label: course-scientific-ml-build-11
:nonumber:
Map the same window exactly, by SVGP and with NUTS on hyperparameters.
::::

::::{solution} course-scientific-ml-build-11
:class: dropdown
Exact conditioning, SVGP and NUTS on the same problem.

```python
# Shapes: N_o observations; N_i inducing points

# exact: Gaussian conditioning on a small window
mean_exact = gx.conditional(prior, obs_op, sla, noise_var=0.03**2).mean

# approximate at scale: SVGP with 500 inducing points, ELBO by SVI   [–]
svi = SVI(svgp_model, svgp_guide, optax.adam(1e-2), Trace_ELBO())
svi_result = svi.run(key, 5_000, obs_xyt, sla)

# sampling: NUTS on the hyperparameters, field integrated out
mcmc = MCMC(NUTS(ssh_model), num_warmup=500, num_samples=500)
```
::::

(course-scientific-ml-ch12)=
### 12 · Amortized inference

**Core** · learned posteriors and simulation-based inference · stages 3 · Map, 4 · Uncertainty

Solving each case from scratch is slow. Train an assistant on thousands of solved cases, and it answers a new one at a glance, usually nearly as well.

Builds on
: [9 · Learning: parameters over a dataset](#course-scientific-ml-ch9); [11 · Inference: exact and approximate](#course-scientific-ml-ch11)

Concepts
: amortization as learning an approximate family once; amortized variational posteriors; neural posterior estimation; simulation-based inference from implicit models; the amortization gap; checking an amortized posterior against full inference.

Trade-offs
: Amortized posteriors are fast at test time and can be confidently wrong outside their training distribution.

Geoscience
: An amortized network from tracks to a map with its spread, checked against OI.

ML
: Encoders in variational autoencoders and in-context learning are amortized inference.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: NumPyro, flowjax, sbi-style code.

In GeoStack
: vardax AmortizedPosterior and FourDVarNet; `gauss_flows` conditioners. Gap: neural posterior estimation (a stub today).

Maths for Earth Scientists
: [15 · Randomness, Hazard and Space](#course-maths-m15)

Operators
: [13 · Emulators and hybrids](#course-operators-ch13)

Algorithms
: [22 · Monte Carlo](#course-algorithms-ch22)

Orchestration
: [20 · Serving](#course-orchestration-ch20)

Across scales
: Training cost is paid once; inference is one pass per instance.
:::

:::{caution} Pitfall
An amortized posterior trusted outside its training simulations.
:::

::::{exercise} Build
:label: course-scientific-ml-build-12
:nonumber:
Train an amortized map network and compare it with OI on held-out days.
::::

::::{solution} course-scientific-ml-build-12
:class: dropdown
An amortized posterior network checked against OI.

```python
# Shapes: B training days; output mean and log-sd maps (2, H, W)

# amortized posterior: q_ψ(η | y) = 𝒩(μ_ψ(y), diag σ_ψ(y)²)   [m]
def nll(net, tracks, truth):
    mean, log_sd = net(tracks)
    return -dist.Normal(mean, jnp.exp(log_sd)).log_prob(truth).mean()


net = fit(SSHUNet2(...), osse_tracks, osse_truth, nll, optax.adam(3e-4), steps=20_000)

# check against OI's exact posterior on held-out days   [–]
mean_gap = jnp.sqrt(jnp.mean((net(test_tracks)[0] - oi_mean) ** 2))
```
::::

(course-scientific-ml-ch13)=
### 13 · Probabilistic numerics

*Elective* · uncertainty on the computation · stages 4 · Uncertainty

A calculator that says "about 7, give or take 0.1" when it has not finished is more honest than one that says "7". Probabilistic numerics puts error bars on the computation itself.

Builds on
: [11 · Inference: exact and approximate](#course-scientific-ml-ch11)

Concepts
: numerical methods as inference from evaluations; Bayesian quadrature; probabilistic linear solvers (BayesCG); ODE filters; probabilistic finite differences; when numerical error matters next to data error.

Trade-offs
: It costs more than the classical method and pays off when the computation, not the data, is the bottleneck.

Geoscience
: The solver's own uncertainty when CG stops early, against the data uncertainty.

ML
: Uncertainty in emulators and solvers inside a learning loop.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: JAX; probnum-style code.

In GeoStack
: No home yet: gaussx's IntegratedWienerSDE and Kalman filters are most of an ODE filter; geostack#353 proposes the rest.

Maths for Earth Scientists
: [7 · Accumulation and Subsurface](#course-maths-m7); [13 · Dynamic Processes](#course-maths-m13)

Operators
: [3 · Integral operators](#course-operators-ch3); [7 · Solution operators](#course-operators-ch7)

Algorithms
: [22 · Monte Carlo](#course-algorithms-ch22)

Orchestration
: none

Across scales
: Worth it when each evaluation is expensive.
:::

:::{caution} Pitfall
Probabilistic numerics where the data error dwarfs the numerical error.
:::

::::{exercise} Build
:label: course-scientific-ml-build-13
:nonumber:
Measure the solver's uncertainty against the data's.
::::

::::{solution} course-scientific-ml-build-13
:class: dropdown
Probabilistic numerics: the uncertainty of an early-stopped CG solve, against the data uncertainty.

```python
# Shapes: N_o observations; CG truncated at k iterations

# the solve itself is uncertain when stopped early: BayesCG gives a spread
# over the weights w = (HBHᵀ + R)⁻¹ y, not only a point   [–]
weights_k, weights_cov = bayes_cg(innovation_op, sla, iterations=20)

# compare with the data error: is the solver's spread negligible?   [m]
solver_sd = jnp.sqrt(jnp.diag(cross_cov @ weights_cov @ cross_cov.T))
ratio = solver_sd.mean() / analysis_sd.mean()
```
::::

(course-scientific-ml-part-5)=
## Part V · Physics in the loop

Differentiable physics as layers, and hybrids that learn only what the physics misses.

(course-scientific-ml-ch14)=
### 14 · Differentiable physics

**Core** · models as layers · stages 3 · Map

If a physics model can tell you which way to nudge its inputs to fit the data better, it can sit inside a learning loop like any other layer.

Builds on
: [4 · Networks](#course-scientific-ml-ch4); [8 · Estimation: one state per instance](#course-scientific-ml-ch8)

Concepts
: automatic differentiation through simulators; adjoints and checkpointing; differentiable radiative transfer and transport; stability and gradient quality; when to differentiate the discretised model.

Trade-offs
: Differentiable physics keeps the trusted model in the loop and costs memory and engineering.

Geoscience
: QG in JAX inside the loss: the gradient of the track misfit with respect to the initial state.

ML
: Physics-informed losses and solver-in-the-loop training rest on this.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: JAX, diffrax.

In GeoStack
: gridax, spectraldiffx, radtrax, plumax, sesmax.

Maths for Earth Scientists
: [6 · Rates of Change](#course-maths-m6)

Operators
: [6 · Nonlinear operators](#course-operators-ch6); [7 · Solution operators](#course-operators-ch7)

Algorithms
: [19 · Iterative solvers](#course-algorithms-ch19); [20 · Optimisation](#course-algorithms-ch20)

Orchestration
: none

Across scales
: Gradient memory grows with the number of steps; checkpointing trades it for compute.
:::

:::{caution} Pitfall
Gradients through unstable or non-smooth solvers; memory blown by unchecked unrolling.
:::

::::{exercise} Build
:label: course-scientific-ml-build-14
:nonumber:
Get the gradient of the track misfit through differentiable QG.
::::

::::{solution} course-scientific-ml-build-14
:class: dropdown
Differentiable QG in the loop: the gradient of the track misfit with respect to the initial streamfunction.

```python
# Shapes: N_y × N_x; 10-day window

# differentiable QG in the loop: back-and-forth nudging (BFN-QG) or 4D-Var
# gradient of the track misfit with respect to the initial ψ by one VJP   [m⁻² s]
def misfit(psi0):
    traj = qg_trajectory(psi0, days=10)
    return 0.5 * jnp.sum((sla_tracks - observe_tracks(traj)) ** 2) / 0.03**2


grad_psi0 = jax.grad(misfit)(psi_background)
```
::::

(course-scientific-ml-ch15)=
### 15 · Hybrid models

**Core** · emulators, learned closures, residual models · stages 2 · Prior, 3 · Map

Keep the parts of the physics you trust, and let a network learn only the parts you do not. A hybrid is a model that knows what it does not know.

Builds on
: [9 · Learning: parameters over a dataset](#course-scientific-ml-ch9); [14 · Differentiable physics](#course-scientific-ml-ch14)

Concepts
: emulators of a simulator; learned closures and parameterisations; residual (grey-box) models; offline versus online training; stability over long rollouts; which box to learn.

Trade-offs
: Hybrids extrapolate better than pure networks and are harder to train and validate.

Geoscience
: QG plus a learned correction for what its two layers miss, trained online and tested over long rollouts.

ML
: Neural parameterisations in climate models are hybrids.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: JAX, Equinox.

In GeoStack
: plumax FootprintEmulator; `sesmax_param` learned closures; pipekit-train.

Maths for Earth Scientists
: [13 · Dynamic Processes](#course-maths-m13); [14 · Heat and Diffusion](#course-maths-m14)

Operators
: [10 · Coarse-graining and closures](#course-operators-ch10); [13 · Emulators and hybrids](#course-operators-ch13)

Algorithms
: none

Orchestration
: [19 · Training at scale](#course-orchestration-ch19)

Across scales
: Learned closures stand in for what the grid cannot resolve.
:::

:::{caution} Pitfall
A hybrid that is stable for 10 steps and unstable for 1,000.
:::

::::{exercise} Build
:label: course-scientific-ml-build-15
:nonumber:
Train a QG-plus-correction hybrid and test it over 1,000 steps.
::::

::::{solution} course-scientific-ml-build-15
:class: dropdown
A hybrid model: QG plus a learned correction $c_\theta$, trained and tested for long-run stability.

```python
# Shapes: N_y × N_x; learned correction c_θ

# hybrid: ∂q/∂t = QG(q) + c_θ(q), the network learning what QG misses   [s⁻²]
def hybrid_rhs(q, theta):
    return qg_rhs(q) + correction_net(theta, q)


# trained online through the solver against NATL60 trajectories; tested for
# stability over 1,000 steps, not 10
loss = lambda th: jnp.mean((rollout(hybrid_rhs, th, q0, 30) - natl60_q) ** 2)
```
::::

(course-scientific-ml-part-6)=
## Part VI · Methodology

How to know it worked on geoscience data: labels, validation without leakage, shift, calibration.

(course-scientific-ml-ch16)=
### 16 · Data, labels and validation without leakage

**Core** · sampling, labels, blocking, and the twin ladder of references · stages 5 · Score

If a quiz reuses questions from the homework, high marks prove little. Geoscience data repeats itself in space and time, so a random split leaks the answers.

Builds on
: [9 · Learning: parameters over a dataset](#course-scientific-ml-ch9)

Concepts
: how the data were sampled and what that biases; rare events and class imbalance; noisy, weak and inconsistent labels; autocorrelation and effective sample size; spatial, temporal and spatiotemporal block cross-validation; buffers; leakage through preprocessing and duplicates; the twin ladder of references: I identical twin, II fraternal twin, III hybrid (simulated signal in real scenes), IV real data with a reference, V an independent reference.

Trade-offs
: Blocked validation gives lower and more honest scores; random splits overstate skill, often by a lot.

Geoscience
: Leave-one-satellite-out validation: map from five missions, score on the sixth; random point splits leak through shared eddies.

ML
: This is where most published geoscience ML overstates its skill.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: scikit-learn GroupKFold, custom spatial blocks.

In GeoStack
: Not yet in GeoStack as a library; GeoBench builds every card on the twin ladder, and its Sources cards are the natural home for blocked splits.

Maths for Earth Scientists
: [8 · Measurement and Error](#course-maths-m8); [15 · Randomness, Hazard and Space](#course-maths-m15)

Operators
: none

Algorithms
: [9 · Clustering](#course-algorithms-ch9)

Orchestration
: [18 · Evaluation runs](#course-orchestration-ch18)

Across scales
: The effective sample size is the number of independent blocks, not of pixels.
:::

:::{caution} Pitfall
Random splits on autocorrelated data; the same source in train and test.
:::

::::{exercise} Build
:label: course-scientific-ml-build-16
:nonumber:
Score maps by leave-one-satellite-out and by random splits, and explain the gap.
::::

::::{solution} course-scientific-ml-build-16
:class: dropdown
Leave-one-satellite-out validation, and why random point splits leak.

```python
# Shapes: 6 satellites; withheld one at a time

# leave-one-satellite-out: map from five, score on the sixth   [m]
scores = {}
for held_out in missions:
    train = tracks[tracks.mission != held_out]
    test = tracks[tracks.mission == held_out]
    mapped = map_ssh(train)
    scores[held_out] = rmse(sample_at(mapped, test), test.sla)

# random point splits leak: nearby points share an eddy   [m]
leaky = rmse_random_split(tracks, frac=0.2)
```
::::

(course-scientific-ml-ch17)=
### 17 · Shift and generalisation

**Core** · across sensors, regions and seasons · stages 5 · Score

A student who learned in one classroom may struggle in another. Models trained on one sensor, basin or season meet a different world when deployed.

Builds on
: [16 · Data, labels and validation without leakage](#course-scientific-ml-ch16)

Concepts
: covariate, label and concept shift; out-of-distribution detection; domain adaptation and transfer; testing by held-out region, sensor and season; physics as a source of invariance.

Trade-offs
: Training on more domains helps more than any adaptation trick; physics features shift less than raw ones.

Geoscience
: Trained on the NATL60 OSSE, tested on real tracks (2021a); trained on nadir, tested with SWOT.

ML
: Distribution shift is the usual reason a model that scored well fails in production.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: scikit-learn, JAX.

In GeoStack
: Not yet in GeoStack; GeoBench cards can hold held-out domains.

Maths for Earth Scientists
: [15 · Randomness, Hazard and Space](#course-maths-m15)

Operators
: none

Algorithms
: none

Orchestration
: [18 · Evaluation runs](#course-orchestration-ch18)

Across scales
: Generalisation is tested one held-out domain at a time.
:::

:::{caution} Pitfall
Testing only in the training domain; assuming a new sensor is the same sensor.
:::

::::{exercise} Build
:label: course-scientific-ml-build-17
:nonumber:
Score an OSSE-trained network on real tracks, and with SWOT added.
::::

::::{solution} course-scientific-ml-build-17
:class: dropdown
Shift: OSSE to real data, and nadir-only to nadir plus SWOT.

```python
# Shapes: OSSE (NATL60) and real (2021a) test periods

# trained on simulated tracks, tested on real ones: the shift in score   [–]
score_osse = mu_score(map_with(net, osse_test), osse_truth)
score_real = mu_score(map_with(net, real_tracks_train), real_tracks_withheld)

# and a new sensor: train on nadir only, test with SWOT swaths added
score_swot = mu_score(map_with(net, nadir + swot), withheld)
```
::::

(course-scientific-ml-ch18)=
### 18 · Calibration

**Core** · reliability, coverage, proper scores · stages 4 · Uncertainty, 5 · Score

A forecaster who says 70 % should be right 70 % of the time. Calibration checks whether a model's confidence means what it says.

Builds on
: [11 · Inference: exact and approximate](#course-scientific-ml-ch11); [16 · Data, labels and validation without leakage](#course-scientific-ml-ch16)

Concepts
: reliability diagrams; coverage of credible intervals; the probability integral transform; proper scoring rules (log score, CRPS, Brier); recalibration (temperature scaling, conformal prediction); sharpness subject to calibration.

Trade-offs
: Recalibration fixes stated uncertainty without improving the model; conformal prediction gives coverage guarantees under exchangeability, which autocorrelation breaks.

Geoscience
: Coverage of 90 % intervals at withheld tracks, and a recalibration.

ML
: Deep networks are typically overconfident; calibration is part of evaluation, not an extra.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: scikit-learn calibration, properscoring, MAPIE.

In GeoStack
: Not yet in GeoStack; scorers would live in pipekit-evaluate and diagnostix.

Maths for Earth Scientists
: [8 · Measurement and Error](#course-maths-m8)

Operators
: none

Algorithms
: [22 · Monte Carlo](#course-algorithms-ch22)

Orchestration
: [18 · Evaluation runs](#course-orchestration-ch18)

Across scales
: Calibration is checked per stratum: per sensor, per size class, per season.
:::

:::{caution} Pitfall
Reporting accuracy without calibration; conformal guarantees assumed under autocorrelation.
:::

::::{exercise} Build
:label: course-scientific-ml-build-18
:nonumber:
Check interval coverage at withheld tracks and recalibrate.
::::

::::{solution} course-scientific-ml-build-18
:class: dropdown
Coverage of 90 % intervals at withheld tracks, and a one-parameter recalibration.

```python
# Shapes: N_w withheld points with predicted mean and sd

# coverage of 90 % intervals at withheld tracks   [–]
z = (withheld_sla - pred_mean) / pred_sd
coverage = jnp.mean(jnp.abs(z) <= 1.645)

# recalibrate the spread with one scale s on a validation set   [–]
scale = jnp.quantile(jnp.abs(z_val), 0.9) / 1.645
calibrated_sd = scale * pred_sd
```
::::

(course-scientific-ml-part-7)=
## Part VII · Evaluate and decide

Scores against baselines, and turning a posterior into an action.

(course-scientific-ml-ch19)=
### 19 · Scores and benchmarks

**Core** · skill against baselines; GeoBench primitives, activities and cards · stages 5 · Score

A score means nothing without a yardstick. Skill is how much better a model does than a simple baseline, on a test that others can repeat.

Builds on
: [16 · Data, labels and validation without leakage](#course-scientific-ml-ch16); [18 · Calibration](#course-scientific-ml-ch18)

Concepts
: metrics for detection, segmentation and regression; skill scores against a floor and a bar; baselines (climatology, persistence, matched filter); GeoBench's two axes: the primitive (interpolation, state estimation, forecasting, learning a map) sets the reference, the activity (discovery, monitoring, attribution, analysis) sets what a good score measures; benchmark cards; comparing distributions (MMD); significance and uncertainty of scores.

Trade-offs
: One benchmark makes comparison easy and invites overfitting to it; several cards make it honest.

Geoscience
: The data-challenge scores, $\mu$ and effective resolution $\lambda_x$, as skill between DUACS (the floor) and the best published map (the bar).

ML
: Leaderboards without baselines and blocked splits mislead.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: scikit-learn metrics, kernel two-sample tests.

In GeoStack
: pipekit-evaluate (framework), diagnostix (scores), kernellib MMD; \<a href="https://jejjohnson.github.io/geostack/geobench" target="_blank" rel="noopener">GeoBench\</a> cards, 41 across five applications; the \<a href="https://claude.ai/artifact/KQ1oZ1ZKCgSDbh3tLroZ8B" target="_blank" rel="noopener">capstone bank\</a> ties a project to each.

Maths for Earth Scientists
: [8 · Measurement and Error](#course-maths-m8)

Operators
: none

Algorithms
: none

Orchestration
: [18 · Evaluation runs](#course-orchestration-ch18)

Across scales
: Scores aggregate across cards; report each card too.
:::

:::{caution} Pitfall
Scores with no baseline and no error bar; one benchmark tuned to death.
:::

::::{exercise} Build
:label: course-scientific-ml-build-19
:nonumber:
Compute $\mu$ and $\lambda_x$ for three methods against DUACS.
::::

::::{solution} course-scientific-ml-build-19
:class: dropdown
Data-challenge scores: $\mu$ and the effective resolution $\lambda_x$, as skill between a floor and a bar.

```python
# Shapes: map and truth (T, H, W); along-track withheld

# μ = 1 − RMSE(η̂ − η) / RMS(η)   [–]
mu = 1 - jnp.sqrt(jnp.mean((mapped - truth) ** 2)) / jnp.sqrt(jnp.mean(truth**2))

# effective resolution λ_x: wavelength where 1 − PSD(err)/PSD(truth) = 0.5   [km]
k, psd_err = wavenumber_psd(mapped - truth)
_, psd_true = wavenumber_psd(truth)
lambda_x = 1 / k[jnp.argmin(jnp.abs(1 - psd_err / psd_true - 0.5))]

# skill against the floor (DUACS OI) and the bar (best published)   [–]
skill = (mu - mu_duacs) / (mu_best - mu_duacs)
```
::::

(course-scientific-ml-ch20)=
### 20 · Decisions

**Core** · expected utility, value of information, where to look next · stages 6 · Decide

A posterior is only useful if it changes what you do. Decision theory asks which action has the best expected outcome, and whether one more look is worth its cost.

Builds on
: [11 · Inference: exact and approximate](#course-scientific-ml-ch11); [18 · Calibration](#course-scientific-ml-ch18)

Concepts
: actions, utilities and expected utility; the value of information and why it is never negative; sequential decisions and Markov decision processes; tasking and sampling design; costs of false alarms and misses.

Trade-offs
: Exact value of information is expensive; greedy one-step look-ahead is a good approximation (algorithms chapter 16).

Geoscience
: Which glider section, or which SWOT calibration-phase site, most reduces the map's uncertainty.

ML
: Active learning and Bayesian optimisation are value of information applied to labels and experiments.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: NumPyro, JAX.

In GeoStack
: No home yet: the scientific-ML lens proposes the maths beside inferax and the tasking in the app layer.

Maths for Earth Scientists
: [15 · Randomness, Hazard and Space](#course-maths-m15)

Operators
: [15 · Optimisation as an operator](#course-operators-ch15)

Algorithms
: [16 · Choosing what to observe](#course-algorithms-ch16); [17 · Hard problems](#course-algorithms-ch17)

Orchestration
: none

Across scales
: Value of information decides where the next observation goes, at every scale.
:::

:::{caution} Pitfall
Thresholds chosen without costs; value of information ignored in tasking.
:::

::::{exercise} Build
:label: course-scientific-ml-build-20
:nonumber:
Pick the glider section with the largest expected variance reduction.
::::

::::{solution} course-scientific-ml-build-20
:class: dropdown
Value of information: which glider section most reduces the map's variance.

```python
# Shapes: N_c candidate glider sections; posterior sd map

# value of information: expected reduction in map variance from each section
# ΔV(c) = Σ_x Var(η_x) − Σ_x Var(η_x | y_c)   [m²]
def variance_reduction(section):
    h = observe_section(section)
    gain = posterior_cov @ h.T @ jnp.linalg.inv(h @ posterior_cov @ h.T + 0.03**2 * eye)
    return jnp.trace(gain @ h @ posterior_cov)


best = max(candidate_sections, key=variance_reduction)
```
::::

(course-scientific-ml-paths)=
## Connections and paths

What each chapter builds on; nothing depends on a later chapter. The first route is the core course; the others serve particular readers.

Core course
: The core chapters in order. [0](#course-scientific-ml-ch0) → [1](#course-scientific-ml-ch1) → [2](#course-scientific-ml-ch2) → [3](#course-scientific-ml-ch3) → [4](#course-scientific-ml-ch4) → [5](#course-scientific-ml-ch5) → [6](#course-scientific-ml-ch6) → [7](#course-scientific-ml-ch7) → [8](#course-scientific-ml-ch8) → [9](#course-scientific-ml-ch9) → [11](#course-scientific-ml-ch11) → [12](#course-scientific-ml-ch12) → [14](#course-scientific-ml-ch14) → [15](#course-scientific-ml-ch15) → [16](#course-scientific-ml-ch16) → [17](#course-scientific-ml-ch17) → [18](#course-scientific-ml-ch18) → [19](#course-scientific-ml-ch19) → [20](#course-scientific-ml-ch20)

Remote-sensing ML
: From labels to a validated, calibrated detector. [0](#course-scientific-ml-ch0) → [1](#course-scientific-ml-ch1) → [4](#course-scientific-ml-ch4) → [9](#course-scientific-ml-ch9) → [16](#course-scientific-ml-ch16) → [17](#course-scientific-ml-ch17) → [18](#course-scientific-ml-ch18) → [19](#course-scientific-ml-ch19)

Data assimilation
: Estimation, filters and learned DA. [1](#course-scientific-ml-ch1) → [5](#course-scientific-ml-ch5) → [8](#course-scientific-ml-ch8) → [10](#course-scientific-ml-ch10) → [11](#course-scientific-ml-ch11) → [12](#course-scientific-ml-ch12) → [14](#course-scientific-ml-ch14)

Emission inventories
: Rates, persistence and decisions. [1](#course-scientific-ml-ch1) → [7](#course-scientific-ml-ch7) → [8](#course-scientific-ml-ch8) → [11](#course-scientific-ml-ch11) → [12](#course-scientific-ml-ch12) → [13](#course-scientific-ml-ch13) → [18](#course-scientific-ml-ch18) → [20](#course-scientific-ml-ch20)

:::{table} What each chapter builds on and what builds on it.
:label: tbl-course-scientific-ml-dependencies
| Chapter | Builds on | Feeds |
| --- | --- | --- |
| [0 · Why scientific ML: data, physics and uncertainty together](#course-scientific-ml-ch0) | — | 1 |
| [1 · Probability as a modelling language](#course-scientific-ml-ch1) | 0 | 2, 8, 9 |
| [2 · Bases: fixed expansions](#course-scientific-ml-ch2) | 1 | 3, 4 |
| [3 · Kernels and Gaussian processes](#course-scientific-ml-ch3) | 2 | 5 |
| [4 · Networks](#course-scientific-ml-ch4) | 2 | 9, 14 |
| [5 · One Gaussian, four forms](#course-scientific-ml-ch5) | 3 | 6, 7, 8, 11 |
| [6 · Beyond the Gaussian](#course-scientific-ml-ch6) | 5 | 7 |
| [7 · Model families](#course-scientific-ml-ch7) | 5, 6 | — |
| [8 · Estimation: one state per instance](#course-scientific-ml-ch8) | 1, 5 | 10, 11, 14 |
| [9 · Learning: parameters over a dataset](#course-scientific-ml-ch9) | 1, 4 | 10, 12, 15, 16 |
| [10 · Bilevel: learning through estimation](#course-scientific-ml-ch10) | 8, 9 | — |
| [11 · Inference: exact and approximate](#course-scientific-ml-ch11) | 5, 8 | 12, 13, 18, 20 |
| [12 · Amortized inference](#course-scientific-ml-ch12) | 9, 11 | — |
| [13 · Probabilistic numerics](#course-scientific-ml-ch13) | 11 | — |
| [14 · Differentiable physics](#course-scientific-ml-ch14) | 4, 8 | 15 |
| [15 · Hybrid models](#course-scientific-ml-ch15) | 9, 14 | — |
| [16 · Data, labels and validation without leakage](#course-scientific-ml-ch16) | 9 | 17, 18, 19 |
| [17 · Shift and generalisation](#course-scientific-ml-ch17) | 16 | — |
| [18 · Calibration](#course-scientific-ml-ch18) | 11, 16 | 19, 20 |
| [19 · Scores and benchmarks](#course-scientific-ml-ch19) | 16, 18 | — |
| [20 · Decisions](#course-scientific-ml-ch20) | 11, 18 | — |
:::

(course-scientific-ml-boundary)=
## Where this course stops and the others start

This course owns models, inference, validation and decisions; the maths course owns the probability, the operator curriculum what is learned, algorithms the optimisers and samplers, and orchestration the runs.

:::{table} Where this course stops and the others start.
:label: tbl-course-scientific-ml-boundary
| Course | It covers | This course covers |
| --- | --- | --- |
| **Maths for Earth Scientists** | probability, statistics and least squares as mathematics (Modules 8, 15) | the same as models of data, and the inference to fit them |
| **Operators** | what is learned: reduced-order models, neural operators, emulators as operators (chapters 11–13) | how they are fitted, validated, calibrated and trusted |
| **Algorithms** | optimisation and Monte Carlo as algorithms and their cost (chapters 20, 22) | the inference problems they solve, and which to use |
| **Numerical methods** | solvers and discretisations | their probabilistic counterparts (chapter 13) |
| **Orchestration** | training at scale, serving, evaluation runs (chapters 18–20) | what to train, what to evaluate, and why |
:::

(course-scientific-ml-capstone)=
## Capstone: an SSH map you can defend

Your {term}`capstone` is this course's row in the ocean-surface campaign: six pieces, one per phase, from what each sensor sees to a reanalysis, region by region, each built on the phase before. The project below is where the row ends up. The course also has a row in the methane campaign and the land-extremes campaign.

::::{exercise} an SSH map you can defend
:label: course-scientific-ml-capstone-project
:nonumber:
Map the Gulf Stream's sea-surface height from along-track altimetry with three methods, validated against a held-out satellite, calibrated, and scored against DUACS, with a decision about where to sample next. It is this course's cell in the [capstone bank](#course-capstone-bank) (card ocn.ssh.map).

- **Prior.** A space–time covariance learned over many days (3, 5, 9), and a QG ensemble (6).
- **Maps.** OI and 4D-Var with QG (8, 14), a 4DVarNet trained on the OSSE (10), an amortized network (12).
- **Honest.** Leave-one-satellite-out validation (16), OSSE to real shift (17).
- **Calibrated.** Interval coverage at withheld tracks, recalibrated (18).
- **Scored and decided.** $\mu$ and $\lambda_x$ against DUACS (19); the next glider section by value of information (20).

Deliverable: three maps of one year with their spreads, a score table on the data-challenge metrics, a coverage report, and a sampling recommendation. Data: the 2020a and 2021a challenges, CMEMS L3 and L4, SWOT L2.
::::

(course-scientific-ml-further-reading)=
## Further reading in GeoStack

- **The docs:** the [data-engineering lens](#lens-data-engineering), the [five lenses](#lens-five-lenses) and the [application stack](#app-application-stack).
- **The whole set:** [Maths for Earth Scientists](#course-maths), [geospatial foundations](#course-geospatial), [operators](#course-operators), [numerical methods](#course-numerical-methods), [mathematical modelling](#course-modelling), **scientific ML**, [data structures](#course-data-structures), [algorithms](#course-algorithms), [databases](#course-databases), [orchestration](#course-orchestration), [engineering](#course-engineering), [visualisation & communication](#course-visualisation) and [geo-apps & serving](#course-geo-apps); all of them on the [course overview](#course-hub).

:::{admonition} Sources and status
:class: dropdown
From the artifact "Scientific ML: learning from geoscience data, with physics and honest uncertainty", draft of 5 December 2026, converted on 8 December 2026.
Every section, chapter, table and sketch of the artifact is here, in the artifact's order; the chapter cards' fields keep their wording.
Changed in conversion: the stage track and chapter chips became text and cross-references; the running-example scene became an SVG file with its own light and dark colours, its maths labels set as SVG text; "How to read a chapter card" describes this page's layout; the build steps became exercises and their sketches folded solutions.
Not linked, because their pages are not on this site yet: land-extremes campaign, methane campaign, ocean-surface campaign, scientific-ML lens.
The sketches' library calls are unchecked against any version and nothing in them was run, as the artifact says.
:::
