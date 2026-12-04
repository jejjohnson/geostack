---
title: "GeoBench"
subtitle: "GeoStack · GeoBench · design map · 1 December 2026"
short_title: "GeoBench"
description: "A benchmark is an experiment on methods, and geoscience can test four things: interpolation, state estimation, forecasting, and learning a map (emulation, identification, representation), in the factual world or an intervened one, for four activities: discovery, monitoring, attribution and analysis."
label: "lens-geobench"
date: "2026-12-01"
---

+++ {"part": "abstract"}

A benchmark is an experiment on methods, and geoscience can test four things: interpolation, state estimation, forecasting, and learning a map (emulation, identification, representation), in the factual world or an intervened one, for four activities: discovery, monitoring, attribution and analysis. This page builds GeoBench from that theory, with how to keep a reference honest and what a score can see, then designs its cells and cards, then plans the build. On the [hub](#lens-five-lenses)'s map it is the stack's rhetoric, where the lenses' logic becomes evidence anyone can rerun. It is the basis for the repository, then its docs and a paper; the detail lives in the October design doc and catalogue.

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

<div class="gs-gb-part"><span class="gs-gb-pn">Part I</span><span class="gs-gb-pt">Theory</span><span class="gs-gb-ps">what can be tested, and how we know</span></div>

(lens-geobench-experiment)=
## A benchmark is an experiment on methods

A benchmark makes a claim of one shape: method A answers question Q better than method B, under conditions C, and we can say why. That is an experiment whose subjects are methods. It has the parts of any experiment: a world that generates data, a question, the answers being compared, a reference that stands in for the truth, and a measurement. Two more parts make it repeatable: the cell, a comparison that changes one thing at a time, and the card, the protocol frozen before anything runs. The first five are theory and come first on this page; the last two are design.

(fig-lens-geobench-3)=
:::::{div}
:class: gs-figure

::::{div}
:class: gs-flow gs-flow-levels gs-gb-flow

:::{div}
:class: gs-flow-title
Theory
:::

:::{div}
:class: gs-step gs-step-physics
<span class="gs-name">World</span>{span .gs-q}`state $\vect{x}$, parameters $\gvect{\theta}$, inputs $\vect{u}$`{span .gs-libs}`$\vect{y} \sim p(\vect{y} \mid \vect{x}, \gvect{\theta}; \vect{u})$`
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-step gs-step-data
<span class="gs-name">Question</span>{span .gs-q}`an estimand $\gvect{\psi} = g_\psi(\vect{x}, \gvect{\theta})$, from $\vect{y}$`<span class="gs-libs">under stated conditions, for a decision</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-step gs-step-fit
<span class="gs-name">Answer</span><span class="gs-q">a method m maps the data to a belief</span>{span .gs-libs}`$\vect{y} \mapsto q_m(\gvect{\psi} \mid \vect{y})$`
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-step gs-step-orch
<span class="gs-name">Reference</span><span class="gs-q">what the answer is held against</span>{span .gs-libs}`$\gvect{\psi}^\star$ · $p_\tau(\gvect{\psi} \mid \vect{y})$ · $\vect{y}_\text{ref}$`
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-step gs-step-orch
<span class="gs-name">Score</span><span class="gs-q">one number per comparison, tagged</span>{span .gs-libs}`$S(q_m, \text{ref})$ · unit · lens · stage`
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-flow-title
Design
:::

:::{div}
:class: gs-step gs-step-none
<span class="gs-name">Cell</span><span class="gs-q">a controlled contrast: two answers, one factor apart</span><span class="gs-libs">(level, tier, rung, variant)</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-step gs-step-none
<span class="gs-name">Card</span><span class="gs-q">the frozen protocol, written before it runs</span><span class="gs-libs">question · cases · split · scores · hash</span>
:::
::::

:::{div}
:class: gs-figcap
Each layer is defined only once the one above it is. A score without a reference is a number; a reference without a question is a dataset.
:::
:::::

Symbols: $\vect{x} \in \mathbb{R}^{D_x}$ the state of the world, $\gvect{\theta} \in \mathbb{R}^{D_\theta}$ its parameters, $\vect{u} \in \mathbb{R}^{D_u}$ the inputs (forcing, geometry), given rather than inferred, $\vect{y} \in \mathbb{R}^{D_y}$ the data; $\gvect{\psi} \in \mathbb{R}^{D_\psi}$ the estimand, the quantity a question asks for, and $g_\psi$ the map that computes it; $m$ a method and $q_m$ its answer, a value, an interval or a distribution over $\gvect{\psi}$; $\gvect{\psi}^\star$ the truth, $p_\tau(\gvect{\psi} \mid \vect{y})$ the exact posterior of the model at tier $\tau$, $\vect{y}_\text{ref}$ independent data; $S \in \mathbb{R}$ a score.

$$
\vect{y} \sim p(\vect{y} \mid \vect{x}, \gvect{\theta}; \vect{u}), \ \ \ \  \gvect{\psi} = g_\psi(\vect{x}, \gvect{\theta}), \ \ \ \  m: \vect{y} \mapsto q_m(\gvect{\psi} \mid \vect{y}), \ \ \ \  S(q_m, \text{ref}) \in \mathbb{R}
$$

The reference is one of three things, in falling order of strength: the truth $\gvect{\psi}^\star$, which exists only in a simulation or a controlled experiment; the exact answer of a model, $p_\tau(\gvect{\psi} \mid \vect{y})$, which says what the method should have computed; or independent data $\vect{y}_\text{ref}$ that the method never saw.

| Part | What it is | In the running example |
|---|---|---|
| World | how the data arise | a source emits at rate Q; wind and turbulence carry the plume; a SWIR sensor sees the column |
| Question | what is asked, from what, for what | how much methane is this source emitting, from an L3 enhancement map, to decide whether to flag it |
| Answer | a method's belief about the estimand | IME gives a number; the conjugate model a Gaussian; NUTS a posterior |
| Reference | what the answer is held against | the simulated Q, the NUTS posterior, the metered rate of a controlled release |
| Score | one number per comparison | SBC rank, interval coverage, $W_1$ to the oracle, gap to IME |

(lens-geobench-primitives)=
## Four things a benchmark can test

Every geoscience question asks for one of four things, and what separates them is where the unknown sits relative to the data. Interpolation asks for an observable where it was not observed. State estimation asks for something hidden behind the data: a state, a parameter, a source. Forecasting asks for what comes after the data ends. The fourth asks for a map rather than a value, and it splits by what the map is learned from: a simulator (emulation), observations (identification, such as a closure learned from data), or no target at all (representation). Detection, classification, retrieval, attribution and derived products are not further kinds: each is one of these four. Neither is a counterfactual: it is one of the four, asked of a world that did not happen.

(fig-lens-geobench-4)=
::::::{div}
:class: gs-figure

:::::{div}
:class: gs-flow gs-flow-levels gs-gb-flow

<div class="gs-gb-pr-panel" aria-label="Interpolation">
<span class="gs-gb-pr-title">Interpolation</span>
<span class="gs-gb-pr-sub">an observable, where it was not observed</span>
<div class="gs-gb-pr-track">
<span class="gs-gb-pr-clip"><span class="gs-gb-pr-hump" style="left:0%;width:28%;top:27%;height:22%"></span><span class="gs-gb-pr-trough" style="left:28%;width:20%;top:49%;height:21%"></span><span class="gs-gb-pr-hump" style="left:48%;width:37%;top:15%;height:34%"></span><span class="gs-gb-pr-trough" style="left:85%;width:30%;top:49%;height:21%"></span></span>
<span class="gs-gb-pr-axis" style="top:100%"></span>
<span class="gs-gb-pr-dot" style="left:3.9%;top:54%"></span><span class="gs-gb-pr-dot" style="left:13.1%;top:21%"></span><span class="gs-gb-pr-dot" style="left:27.2%;top:56%"></span><span class="gs-gb-pr-dot" style="left:36.2%;top:70%"></span><span class="gs-gb-pr-dot" style="left:52.2%;top:39%"></span><span class="gs-gb-pr-dot" style="left:61.1%;top:28%"></span><span class="gs-gb-pr-dot" style="left:70%;top:28%"></span>
<span class="gs-gb-pr-ring" style="left:19.8%;top:28%">?</span><span class="gs-gb-pr-ring" style="left:43.9%;top:66%">?</span><span class="gs-gb-pr-ring" style="left:85.9%;top:54%">?</span>
</div>
</div>

::::{div}
:class: gs-gb-pr-panel

<span class="gs-gb-pr-title">State estimation</span><span class="gs-gb-pr-sub">a hidden state or parameter behind the data</span>{span .gs-gb-pr-lab}`$\vect{y}$, observed`

:::{div}
:class: gs-gb-pr-track gs-gb-pr-tall
<span class="gs-gb-pr-axis" style="top:31%"></span><span class="gs-gb-pr-drop" style="left:3.9%;top:31%;height:62%"></span><span class="gs-gb-pr-drop" style="left:13.1%;top:31%;height:59%"></span><span class="gs-gb-pr-drop" style="left:27.2%;top:31%;height:58%"></span><span class="gs-gb-pr-drop" style="left:36.2%;top:31%;height:58%"></span><span class="gs-gb-pr-drop" style="left:52.2%;top:31%;height:62%"></span><span class="gs-gb-pr-drop" style="left:61.1%;top:31%;height:54%"></span><span class="gs-gb-pr-drop" style="left:70%;top:31%;height:49%"></span><span class="gs-gb-pr-hump gs-gb-pr-hidden" style="left:0%;width:55%;top:89%;height:8%"></span><span class="gs-gb-pr-hump gs-gb-pr-hidden" style="left:55%;width:45%;top:79%;height:18%"></span><span class="gs-gb-pr-dot" style="left:3.9%;top:11%"></span><span class="gs-gb-pr-dot" style="left:13.1%;top:11%"></span><span class="gs-gb-pr-dot" style="left:27.2%;top:11%"></span><span class="gs-gb-pr-dot" style="left:36.2%;top:11%"></span><span class="gs-gb-pr-dot" style="left:52.2%;top:11%"></span><span class="gs-gb-pr-dot" style="left:61.1%;top:11%"></span><span class="gs-gb-pr-dot" style="left:70%;top:11%"></span>
:::

{span .gs-gb-pr-lab}`$\vect{x}, \gvect{\theta}$: hidden`
::::

<div class="gs-gb-pr-panel" aria-label="Forecasting">
<span class="gs-gb-pr-title">Forecasting</span>
<span class="gs-gb-pr-sub">the state after the data ends</span>
<div class="gs-gb-pr-track gs-gb-pr-tall gs-gb-pr-gap">
<span class="gs-gb-pr-cone" style="left:60%;width:40%;top:8.5%;height:80.5%"><span></span></span>
<span class="gs-gb-pr-axis" style="top:100%"></span>
<span class="gs-gb-pr-now" style="left:60%"></span><span class="gs-gb-pr-nowlab" style="left:60%">now</span>
<span class="gs-gb-pr-dot" style="left:5%;top:70%"></span><span class="gs-gb-pr-dot" style="left:15%;top:50%"></span><span class="gs-gb-pr-dot" style="left:25%;top:61%"></span><span class="gs-gb-pr-dot" style="left:35%;top:40%"></span><span class="gs-gb-pr-dot" style="left:45%;top:53%"></span><span class="gs-gb-pr-dot" style="left:55%;top:46%"></span>
</div>
</div>

::::{div}
:class: gs-gb-pr-panel

<span class="gs-gb-pr-title">Learning a map</span><span class="gs-gb-pr-sub">the map itself, split by what it learns from</span>

:::{div}
:class: gs-flow-title gs-gb-pr-kind
From a simulator · emulation
:::

:::{div}
:class: gs-gb-pr-row
{span .gs-gb-pr-box}`$\vect{x}$`<span class="gs-gb-pr-arr"></span>{span .gs-gb-pr-box .gs-gb-pr-learn}`$\hat{f} \approx f$`<span class="gs-gb-pr-arr"></span>{span .gs-gb-pr-box}`$\vect{y}$`
:::

<span class="gs-gb-pr-lab gs-gb-pr-ref">ref: the simulator</span>

:::{div}
:class: gs-flow-title gs-gb-pr-kind
From observations · identification
:::

:::{div}
:class: gs-gb-pr-row
{span .gs-gb-pr-box}`$\vect{y}$`<span class="gs-gb-pr-arr"></span>{span .gs-gb-pr-box .gs-gb-pr-learn}`$g_\text{clo}$`<span class="gs-gb-pr-arr"></span>{span .gs-gb-pr-box}`$f(\cdot ; g_\text{clo})$`
:::

<span class="gs-gb-pr-lab gs-gb-pr-ref">ref: none, scored online</span>

:::{div}
:class: gs-flow-title gs-gb-pr-kind
No target · representation
:::

:::{div}
:class: gs-gb-pr-row
{span .gs-gb-pr-box}`$\vect{x}$`<span class="gs-gb-pr-arr"></span>{span .gs-gb-pr-box .gs-gb-pr-learn}`$\vect{z} = g_\text{enc}(\vect{x})$`<span class="gs-gb-pr-arr"></span><span class="gs-gb-pr-box">a task</span>
:::

<span class="gs-gb-pr-lab gs-gb-pr-ref">ref: none, scored by probes</span>
::::

:::{div}
:class: gs-gb-pr-world
<span class="gs-gb-pr-wt">Any of the four, in another world</span>{span .gs-gb-pr-sub}`set an input by intervention: $\mathrm{do}(\vect{u} = \vect{u}_1)$`
:::
:::::

:::{div}
:class: gs-figcap
Filled dots are observations, rings are what is asked for. The primitive fixes which truth a benchmark can have: interpolation can be scored on real data by holding observations back, state estimation cannot. The fourth has a reference only when it learns from a simulator.
:::
::::::

Here $\vect{s} \in \Omega$ is a location, $t$ a time, $\vect{y}_{1:N}$ the $N$ observations and $(\vect{s}_*, t_*)$ a test point; $T$ is the last observed step and $\ell$ the lead time in steps; $f$ is the forward map (one model step, or the observation operator), $\hat{f}(\cdot ; \gvect{\theta}_\text{emu})$ its learned stand-in with weights $\gvect{\theta}_\text{emu}$ ($\gvect{\theta}_\text{emu} \in \mathbb{R}^{D_{\theta_\text{emu}}}$), $g_\text{clo}(\cdot ; \gvect{\theta}_\text{clo})$ a learned piece of the model (a closure, a parameterisation, a term of the dynamics) with weights $\gvect{\theta}_\text{clo}$ ($\gvect{\theta}_\text{clo} \in \mathbb{R}^{D_{\theta_\text{clo}}}$), and $g_\text{enc}$ an encoder with parameters $\gvect{\nu}$ ($\gvect{\nu} \in \mathbb{R}^{D_\nu}$), whose code is $\vect{z} \in \mathbb{R}^{D_z}$.

$$
\text{interpolation:}\ \  p(y(\vect{s}_*, t_*) \mid \vect{y}_{1:N}), \ \  (\vect{s}_*, t_*) \notin \text{the observed set}
$$

$$
\text{state estimation:}\ \  p(\vect{x}_{0:T}, \gvect{\theta} \mid \vect{y}_{1:T})
$$

$$
\text{forecasting:}\ \  p(\vect{x}_{T+\ell} \mid \vect{y}_{1:T}), \ \  \ell > 0
$$

$$
\text{emulation:}\ \  \hat{f}(\cdot ; \gvect{\theta}_\text{emu}) \approx f \ \text{from pairs} \ (\vect{x}, f(\vect{x}))
$$

$$
\text{identification:}\ \  f(\cdot ; g_\text{clo}(\cdot ; \gvect{\theta}_\text{clo})) \ \text{fitted to} \ \vect{y}_{1:T}
$$

$$
\text{representation:}\ \  \vect{z} = g_\text{enc}(\vect{x}; \gvect{\nu}), \ \text{judged by a downstream task}
$$

| Primitive | The unknown | Its natural reference | How it fails | Levels | Examples |
|---|---|---|---|---|---|
| **Interpolation** | an observable, where it was not observed | withheld observations: real data works | smooth where it should be sharp: low RMSE, wrong spectrum | L2 → L3, L3 → L4 | methane: `atm.ch4.grid`, $\mathrm{XCH_4}$ between swaths · ocean: `ocn.ssh.map`, SSH between tracks |
| **State estimation** | a hidden state or parameter behind the data | a simulated truth, an oracle, or rare ground truth | right fit, wrong cause: a confident answer from a wrong model | L1 → L2, L3 → L4, L4 → L5 | methane: `atm.ch4.retrieve`, `atm.ch4.emission`, the column and Q · ocean: currents and the subsurface behind SSH |
| **Forecasting** | the state after the data ends | the future, when it arrives | skill that collapses after a predictability time | L4 → L4, L4 → L5 | methane: `atm.ch4.persistency`, the wait to the next event · ocean: `ocn.ssh.forecast` |
| **Map, from a simulator** emulation | a cheap stand-in for a map we can already run | the simulator, on outputs and Jacobians | good outputs, wrong Jacobians; drift when rolled out | parameters → state, state → L1 | methane: `atm.rtm.emulate`, `atm.disp.emulate` · ocean: `ocn.qg.emulate` |
| **Map, from observations** identification | a missing piece of the model: a closure, a parameterisation, a term of the dynamics | none of its own: the model it completes, run online and scored on the other three, and the laws it must keep | fits offline, drifts or blows up online | L4 → the model | ocean: an eddy closure learned from altimetry · methane: a learned plume-rise or background model |
| **Map, with no target** representation | a code for the data | none of its own: the other three, as probes | a code that helps no task | L1 → a code | methane: a learned background · land: a pretrained code for floods |

(lens-geobench-where-the-lines-fall)=
### Where the lines fall

- **The line between interpolation and state estimation is observable against hidden, not the method.** Mapping SSH with 4D-Var is still interpolation when it is scored on SSH at withheld tracks; inferring currents or the subsurface from the same run is state estimation. The question fixes the primitive; the method's model is its tier.
- **Parameters are states that do not change.** Calibration and an emission rate are state estimation with the parameters added to the state.
- **Detection, attribution and derived products are state estimation of a discrete or derived state.** A plume mask, a source-to-facility link and an emission total $\gvect{\psi} = g_\psi(\vect{x})$ are all hidden quantities behind the data.
- **Inside the fourth, the line is the source, not the object.** An eddy closure fitted to the coarse-grained forcing of a high-resolution run is emulation: the forcing is its reference. The same closure fitted to altimetry is identification: nothing observes the forcing, so it can only be judged by what the model does with it.
- **Identification and representation have no reference of their own.** A closure is scored online: plug it into the model, run it, and score the model on the other three primitives and on the laws it must keep. Offline skill on the forcing does not predict online stability. A code is scored by probes, as GEO-Bench does. Emulation does have a reference: the simulator, on outputs and Jacobians.
- **Each primitive decides which truth exists.** Interpolation can be scored on real data by withholding; forecasting by waiting; emulation against the simulator; state estimation needs a simulated truth or a rare ground truth such as a controlled release.

(lens-geobench-which-world-the-one-that-happened-or-an-interven)=
### Which world: the one that happened, or an intervened one

Some questions ask about a world that did not happen: how much more likely warming made a heatwave, what a facility would emit without a repair, where sea level goes under a scenario. These are not a fifth kind. Each is one of the four, asked of a world where an input $\vect{u}$ has been set by intervention to $\vect{u}_1$. A projection is a forecast under a scenario. Attributing an event is a contrast between two worlds: with $E$ the event, the probability ratio compares its chance in the factual world with its chance in a world without the cause, $\vect{u}_0$:

$$
p(\gvect{\psi} \mid \vect{y}, \mathrm{do}(\vect{u} = \vect{u}_1)), \ \ \ \  \mathrm{PR} = \frac{\mathbb{P}(E \mid \text{factual})}{\mathbb{P}(E \mid \mathrm{do}(\vect{u} = \vect{u}_0))}
$$

The intervened world is never observed, so its only reference is a model, and a card states its world: factual, or $\mathrm{do}(\vect{u} = \vect{u}_1)$. Three things make a counterfactual answer testable anyway:

- **Interventions that were observed.** A controlled release is an intervention, $\mathrm{do}(Q = Q_0)$, whose answer is metered. A facility repair, the 2020 lockdowns and the cooling after Pinatubo are natural experiments. A method's counterfactual claims are scored where one exists.
- **Spread across the ladder.** The same counterfactual is asked of every tier, and their spread is the structural uncertainty, reported next to the answer, as multi-model ensembles do in climate attribution.
- **Laws hold in every world.** Process scores need no reference (see below), so they apply to an intervened world as they do to a forecast.

(lens-geobench-activities)=
## Four activities: what people do with them

The extreme-events framework names what anyone working with a geophysical event does: discover it, monitor it, attribute it and analyse it, then feed confirmed results back as labels and rerun the archive as methods improve. The primitives are what is computed; the activities are why. An activity composes primitives, and it decides what a good answer is for, so it decides what the scores have to see.

(fig-lens-geobench-5)=
::::{div}
:class: gs-figure

<div class="gs-flow gs-flow-levels gs-gb-flow" aria-label="The four activities and the loop that feeds back">
<div class="gs-flow-title">Activities · from the extreme-events framework</div>
<div class="gs-gb-loop">
<div class="gs-step gs-step-data"><span class="gs-name">Discovery</span><span class="gs-q">where is something we were not watching?</span><span class="gs-libs">state estimation: detection</span><span class="gs-libs">representation: search</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-data"><span class="gs-name">Monitoring</span><span class="gs-q">what is happening where we already look?</span><span class="gs-libs">state estimation · interpolation</span><span class="gs-libs">forecasting: persistence</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-data"><span class="gs-name">Attribution</span><span class="gs-q">what caused it, and who is responsible?</span><span class="gs-libs">state estimation of a link</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-data"><span class="gs-name">Analysis</span><span class="gs-q">how much, how often, how is it changing?</span><span class="gs-libs">state estimation: quantification</span><span class="gs-libs">interpolation, forecasting: trends</span></div>
<div class="gs-flow-title">The loop · where references come from</div>
<div class="gs-pair">
<div class="gs-step gs-step-none gs-step-dashed"><span class="gs-name">Labeling</span><span class="gs-q">a person's verdict</span><span class="gs-libs">makes references</span></div>
<div class="gs-step gs-step-none gs-step-dashed"><span class="gs-name">Reanalysis</span><span class="gs-q">rerun under a version</span><span class="gs-libs">makes contracts</span></div>
</div>
<span class="gs-gb-loop-line gs-gb-loop-up"><span class="gs-gb-loop-label">confirmed results feed back</span></span>
</div>
</div>

:::{div}
:class: gs-figcap
The activities, each with the primitives it composes. Labeling and reanalysis are dashed: a benchmark does not score them, it is built from them.
:::
::::

| Activity | It asks | Composes | It produces | Its scores see | Its reference comes from |
|---|---|---|---|---|---|
| **Discovery** | where is something happening that we were not watching? | state estimation (detection); representation (search) | detections, candidate entities | detection: probability of detection, false alarms per area | labels on scenes |
| **Monitoring** | what is happening at the places we already watch? | state estimation per look; interpolation across revisits; forecasting (persistence) | time series, persistence, alerts | event and temporal: persistence, wait-time coverage | records with their non-detections |
| **Attribution** | what caused it, and who is responsible? | state estimation of a link | links from sources to facilities, assets, operators, with a confidence | classification of links, calibration of the confidence | reviewed links |
| **Analysis** | how much, how often, and how is it changing? | state estimation (quantification); interpolation and forecasting (trends, totals) | rates, totals, trends, reanalyses | probabilistic and budget: coverage, SBC, totals | controlled releases, inventories |

- **Labeling and reanalysis are where a benchmark comes from.** A person's verdict on a detection is a real-data reference; rerunning the archive under a fixed version is a contract. GeoBench's reference tracks and contract hashes are these two, formalised.
- **The activities are a cascade.** Discovery, monitoring, attribution and analysis chain: each stage's output is the next stage's data, so a cascade of cards scores each stage and the chain, and attributes the chain's error to its stages.
- **The activity chooses the lens.** Discovery fails by missing or inventing events, so its scores are detection scores; analysis fails by bias and overconfidence, so its scores are probabilistic. A benchmark that scores discovery with RMSE measures the wrong thing.
- **Every problem class fits.** Trace gases, field anomalies, surface water and land change, fire, water-surface anomalies and ground deformation, the framework's six classes, all run the same four activities.

(lens-geobench-questions)=
## A question: a primitive, for an activity, in a domain

A question pins four things: the estimand $\gvect{\psi}$, the evidence $\vect{y}$ (its level and its sensors), the conditions $c$ under which it is asked, and the decision $d$ the answer serves. Its primitive follows from where $\gvect{\psi}$ sits relative to $\vect{y}$, and its activity from $d$. The same estimand can make several questions: an emission rate asked for an inventory and asked for an alert are scored differently.

(lens-geobench-when-a-question-can-be-benchmarked)=
### When a question can be benchmarked

- **$\gvect{\psi}$ is defined without a method.** "The ocean state" is not; "daily-mean SSH on a 1/20° grid" is.
- **$\gvect{\psi}$ is resolvable at the data's scale.** A question asked below the pixel, the revisit or the channel width has no answer in the data (the multiscale page).
- **A reference exists.** For at least one of the four kinds of truth below; otherwise the question waits as a card without a score.
- **The decision is named.** Without it there is nothing for the scores to aim at, and any metric looks as good as any other.

(lens-geobench-questions-across-the-domains)=
### Questions across the domains

| Question | Primitive | Activity | Level | Card |
|---|---|---|---|---|
| How much methane is this source emitting? | state estimation | analysis | L3 → L4 | `atm.ch4.emission` |
| Is there a plume in this scene? | state estimation (detection) | discovery | L2 → L3 | `atm.ch4.grid` |
| When will this source emit again? | forecasting | monitoring | L4 → L5 | `atm.ch4.persistency` |
| Which facility does this plume come from? | state estimation (a link) | attribution | L4 → L5 | no card yet |
| Can a network replace the radiative transfer? | emulation | all four, as a cheaper forward model | state → L1 | `atm.rtm.emulate` |
| What is SSH between the altimeter tracks? | interpolation | analysis | L3 → L4 | `ocn.ssh.map` |
| What will SSH be in ten days? | forecasting | monitoring | L4 → L4 | `ocn.ssh.forecast` |
| What is the 50-year return level of the hottest day here? | state estimation, then interpolation | analysis | L2 → L4 | `lnd.tx.extremes` |
| Is a fused SST as sharp as its sharpest input? | interpolation | monitoring | L2 → L3 | `obs.fusion.temporal` |
| Does a pretrained code help find floods? | representation | discovery | L1 → L3 | no card yet |
| Can a closure learned from altimetry keep a coarse QG model on track? | identification | analysis, forecasting | L4 → the model | no card yet |
| How much did the repair cut this facility's emissions? | state estimation, in two worlds | analysis | L4 → L5 | no card yet |
| Did warming make this heatwave more likely? | state estimation, in two worlds | attribution | L4 → L5 | no card yet |

Five rows have no card: attribution, representation, identification and the two counterfactuals. All are gaps in the catalogue, not in the theory.

(lens-geobench-truths)=
## What a score can know

There are four kinds of truth, so a score answers one of four questions. Every score on a card says which. A low RMSE that does not say whether it measured computation, model or world is the usual way a leaderboard misleads.

| Kind | It asks | Its reference | Available for | Error terms it sees |
|---|---|---|---|---|
| **Computation** | is the answer what the model implies? | the exact posterior $p_\tau(\gvect{\psi} \mid \vect{y})$ | every primitive, on synthetic or real data | inference, emulation, amortization |
| **Model** | is the model right? | the next tier $p_{\tau + 1}$, or the truth $\gvect{\psi}^\star$ | synthetic data, where tier $\tau + 1$ is valid | model |
| **World** | is the answer right? | $\gvect{\psi}^\star$, or independent data $\vect{y}_\text{ref}$ | interpolation and forecasting on real data; state estimation only with ground truth | all of them, unsplit |
| **Decision** | does the answer change the action? | the value of the information | no card yet (scientific-ML note 5) | none: a separate axis |

(lens-geobench-the-error-budget)=
### The error budget

The first three kinds add up. With $q_\text{amort} = q(\gvect{\psi} \mid \vect{y}; \gvect{\nu})$ an amortized answer with network parameters $\gvect{\nu}$ ($\gvect{\nu} \in \mathbb{R}^{D_\nu}$), $p_{\text{emu},\tau}$ the exact answer with an emulator inside, $p_\tau$ the exact answer of the tier-$\tau$ model and $\delta_{\psi^\star}$ the truth as a point mass, the triangle inequality splits the distance to the truth into one term per source of error:

$$
W_1(q_\text{amort}, \delta_{\psi^\star}) \le \underbrace{W_1(q_\text{amort}, p_{\text{emu},\tau})}_{\text{amortization}} + \underbrace{W_1(p_{\text{emu},\tau}, p_\tau)}_{\text{emulation}} + \underbrace{W_1(p_\tau, p_{\tau+1})}_{\text{model}} + \underbrace{W_1(p_{\tau+1}, \delta_{\psi^\star})}_{\text{inference}}
$$

The first two terms are computation, the third is the model, the last is the inference left at the best tier. The model term is Gupta's [hypothesis ladder](#lens-mathematical-modelling) made quantitative: what one rung of hypotheses costs.

(lens-geobench-twins)=
## Keeping the reference honest

A reference can mislead in two ways. It can be made by the method's own assumptions, so the score sees only part of the error: the inverse crime. Or it can carry its own error, which the score then charges to the method. Each has a fix that turns the problem into a measurement.

(fig-lens-geobench-6)=
::::{div}
:class: gs-figure

<div class="gs-flow gs-flow-levels gs-gb-flow" aria-label="The twin ladder">
<div class="gs-flow-title">Synthetic · the truth is known</div>
<div class="gs-step gs-step-assemble"><span class="gs-name">Identical twin</span><span class="gs-q">truth from the method's own model</span><span class="gs-libs">Tier I scenes · Tier I inversion</span></div>
<div class="gs-arrow"><span class="gs-arrow-label">adds: model error</span></div>
<div class="gs-step gs-step-assemble"><span class="gs-name">Fraternal twin</span><span class="gs-q">truth from another model, real noise</span><span class="gs-libs">Tier III plumes · Tier I inversion</span></div>
<div class="gs-arrow"><span class="gs-arrow-label">adds: the real background</span></div>
<div class="gs-step gs-step-data"><span class="gs-name">Hybrid</span><span class="gs-q">a simulated signal in a real scene</span><span class="gs-libs">Tier III plume in a plume-free scene</span></div>
<div class="gs-switch"><span class="gs-switch-above">the world enters</span><span class="gs-switch-line"></span><span class="gs-switch-below">REAL · THE TRUTH IS MEASURED OR ABSENT</span></div>
<div class="gs-step gs-step-physics"><span class="gs-name">Observed intervention</span><span class="gs-q">the world, with a known answer</span><span class="gs-libs">controlled releases · metered Q</span></div>
<div class="gs-arrow"><span class="gs-arrow-label">adds: everything, unsplit</span></div>
<div class="gs-step gs-step-data"><span class="gs-name">Independent data</span><span class="gs-q">the world, judged by other data</span><span class="gs-libs">inventories · a second sensor</span></div>
</div>

:::{div}
:class: gs-figcap
The twin ladder for the running example. Each rung keeps the method fixed and makes the truth more like the world; the change in score between two rungs is the error the lower rung could not see.
:::
::::

(lens-geobench-the-inverse-crime-and-the-twin-ladder)=
### The inverse crime, and the twin ladder

A synthetic truth made by the same model, grid, prior and noise model that the method assumes is the inverse crime, Colton and Kress's name for it. The method is graded on a world built to its assumptions, so the score sees only the inference term and calls it the whole error. It is not banned: it is the bottom rung of a ladder of truths, each adding one source of error.

| Rung | Truth made by | Adds | In the running example |
|---|---|---|---|
| **Identical twin** | the method's own model, grid, prior and noise | inference; amortization and emulation | Tier I scenes, inverted with Tier I |
| **Fraternal twin** | another model: a higher tier, a finer grid, other numerics; $\gvect{\theta}$ from a wider distribution than the prior; noise from a bank of real residuals | model error | Tier III plumes and real noise, inverted with Tier I |
| **Hybrid** | a simulated signal inserted into real data | the real background and its clutter | Tier III plumes added to real scenes that have none |
| **Observed intervention** | the world, under a known intervention | the world, with a known answer | controlled releases, metered Q |
| **Independent data** | the world | everything, unsplit | an inventory, a second sensor |

$$
\Delta_\text{model} = S_\text{fraternal} - S_\text{identical}, \ \ \ \  \Delta_\text{background} = S_\text{hybrid} - S_\text{fraternal}
$$

With $S$ a score where lower is better, measured on one rung, each difference is the error that the rung below could not see. The first is the budget's model term, measured on the truth rather than against the next tier's oracle.

- **A card names both models.** Its truth generator and the method's model, which must differ in at least one of tier, grid, numerics, prior or noise. The identical twin runs too, but only as the computation check.
- **A learned method's training simulator is part of its model.** Train on one simulator and test on another: the perfect-model, leave-one-model-out test of climate science.
- **A reference must not be made by a method under test.** A reanalysis built with the model being benchmarked scores that model twice. The card records each reference's provenance, and a method that shares a model or data with it is flagged.

(lens-geobench-references-have-errors)=
### References have errors

Write $\gvect{\psi}_\text{ref}$ for the value a reference reports, and model it by its error model $p(\gvect{\psi}_\text{ref} \mid \gvect{\psi}^\star)$: the distribution of what the reference reports when the truth is $\gvect{\psi}^\star$. It can take any form: additive or multiplicative, skewed, bounded, heavy-tailed, or a confusion matrix for labels.

| Reference | Error model | Form |
|---|---|---|
| In situ data, an altimeter track | additive, an instrument's specification | often near-Gaussian |
| A metered release rate | multiplicative: a percentage of the rate | log-normal; never negative |
| A reanalysis | its ensemble spread, plus a bias the spread does not show | an ensemble, not a formula |
| Counts: detections, pixels flagged | counting noise | Poisson or negative binomial |
| A label from an annotator | a confusion matrix: P(label \| true class) | categorical |

Two moves need only the error model. The first scores what the method predicts about the reference instead of the reference as if it were the truth: push the method's answer $q_m(\gvect{\psi})$ through the error model, then score the result with a proper score $S$ (Ferro 2017). When the error model is right, this ranks methods by how well they know $\gvect{\psi}^\star$.

$$
q_{\text{ref},m}(\gvect{\psi}_\text{ref}) = \int p(\gvect{\psi}_\text{ref} \mid \gvect{\psi}) q_m(\gvect{\psi}) \mathrm{d}\gvect{\psi}, \ \ \ \  \text{score} = S(q_{\text{ref},m}, \gvect{\psi}_\text{ref})
$$

The second is the noise floor: the expected score of a perfect method, one that knows $\gvect{\psi}^\star$ exactly, so its prediction of the reference is the error model itself. No method can do better, and two methods closer than the floor's uncertainty cannot be told apart.

$$
S_\text{floor} = \mathbb{E}_{p(\gvect{\psi}^\star)} \mathbb{E}_{p(\gvect{\psi}_\text{ref} \mid \gvect{\psi}^\star)}[S(p(\cdot \mid \gvect{\psi}^\star), \gvect{\psi}_\text{ref})]
$$

For the log score the floor is the conditional entropy $\mathbb{H}[\gvect{\psi}_\text{ref} \mid \gvect{\psi}^\star]$. The familiar cases are special cases. If the error is additive, zero mean, variance $\sigma_\text{ref}^2$ and independent of the method's error, whatever its distribution, the squared error of a point answer $\hat{\gvect{\psi}}_m$ splits as $\mathbb{E}[(\hat{\gvect{\psi}}_m - \gvect{\psi}_\text{ref})^2] = \mathbb{E}[(\hat{\gvect{\psi}}_m - \gvect{\psi}^\star)^2] + \sigma_\text{ref}^2$, so its floor is $\sigma_\text{ref}^2$. If the error is also Gaussian and the answer is $\mathcal{N}(\mu_m, \sigma_m^2)$ for a scalar $\gvect{\psi}$, the push-forward is $\mathcal{N}(\mu_m, \sigma_m^2 + \sigma_\text{ref}^2)$, in closed form.

- **Every reference carries an error model, with its source.** Its family and parameters, and where they came from: a metering campaign, repeated annotation, a reanalysis ensemble, an instrument's specification. A card with no error model scores against a perfect reference and says so.
- **Draw the floor under every score.** Computed from the error model, by Monte Carlo when there is no closed form.
- **Without truth, estimate the error model.** Triple collocation gives each of three independent estimates its error variance with no truth (Stoffelen 1998), but it assumes linear, additive errors; multiplicative errors become additive in log space. Beyond that, treat the truth as a latent variable and fit the error models of all the references jointly.
- **Labels are references too.** Each annotator gets a confusion matrix, estimated from repeated labels with no truth (Dawid and Skene 1979); Cohen's $\kappa$ summarises it. A detector is scored against the label distribution, and none is ranked above another by less than the annotators disagree.

(lens-geobench-scores)=
## What a score can see

A score can only see the failures it is built to see, and one point-wise number misses most of the ways a geophysical answer fails. The validation-and-metrics draft sorts the rest into five families. Four of them are already axes of the engine's taxonomy (`Unit` × `Lens` × `Stage`). The fifth, scale, is not, and it is the one that stops a global mean from hiding a regional failure.

| Family | It catches | Tag in the taxonomy (scorers may not exist yet) | Methane | Ocean |
|---|---|---|---|---|
| **Scale**: space, time, frequency | errors a global mean dilutes; skill that collapses at some lead time or scale | no axis: proposed `scale` proposed | by wind speed, by plume size, by distance from the source | by region (boundary currents, coasts), lead time, wavenumber band |
| **Representation**: point-wise, probabilistic, spectral, structural | the double penalty, overconfidence, blurring | `Lens`: pointwise, probabilistic, spectral, structural today | error in Q; CRPS and coverage; plume IoU | RMSE; CRPS; the spectral slope; eddy matching |
| **Frame**: Eulerian, Lagrangian | right fields, wrong transport | `Unit`: field, trajectory today | the enhancement map against particle paths (plumax Tier II) | drifter dispersion, residence times, coherent structures |
| **Process**: gradients, density, budgets, invariants | skill from correlation, not physics; drift in long rollouts | `Lens`: physical; `Unit`: budget today | mass: the plume's mass consistent with Q and the wind | geostrophic balance, static stability, heat, salt and energy budgets, PV |
| **Phenomena**: events, contingency, properties | events smoothed, displaced or weakened | `Unit`: event; `Lens`: detection today | plume detection: POD, FAR, CSI; per matched plume, the rate error | eddies and marine heatwaves: CSI, IoU, lifetime and intensity errors |

- **Process scores need no reference.** The laws are the reference, so they score where data is missing: an intervened world, a closure run online, a data-sparse region. They belong on every card that cannot have world truth.
- **The double penalty is why the structural and spectral lenses exist.** A plume displaced by one pixel is penalised twice by RMSE, once where it is missing and once where it appears, so the RMSE-optimal answer is a blur. Spatial verification scores the displacement once: the fractions skill score (Roberts and Lean 2008) and object-based scores (Davis et al. 2006).
- **An event needs a definition before it gets a score.** The card fixes the threshold, duration and extent that make an event, such as SST above its 90th percentile for five days for a marine heatwave (Hobday et al. 2016), and applies the same definition to answers and references.
- **Tails get their own scores.** Threshold-weighted CRPS (Gneiting and Ranjan 2011) weights the score above a level. For methane, the largest emitters dominate the total, so a card scores the largest decile of Q on its own.
- **Cost is a score.** Training cost (paid once), cost per query, and memory, reported for every cell. The draft asks for it, and the six-step cycle exists to lower it, so a result is an accuracy–cost frontier, not a single winner.

(lens-geobench-validity)=
## Why anyone should believe a score

Cook and Campbell name four ways a comparison can be wrong: statistical conclusion, construct, internal and external validity. A benchmark adds a fifth, the reference's. Each part of GeoBench's design exists to defend one of them, which is the test for whether a part belongs.

| Validity | It holds when | It breaks when | Defended by |
|---|---|---|---|
| **Statistical conclusion** | a difference is larger than chance | a win inside the noise; pixels counted as independent cases; the best of fifty comparisons reported | paired block-bootstrap intervals on every contrast; control of false discoveries |
| **Construct** | the score measures what the question asks | RMSE on a detection task; a mean scored where the spread matters; a global mean over a regional question | the activity's lens; the scale partition; the kind of truth on every score |
| **Internal** | differences come from the method | leakage between splits; tuning on the test set; one lucky seed; a forecast whose inputs saw the future | space-time block splits, an as-of time for every input, seeds, replications, the contract hash |
| **External** | results carry beyond the benchmark | a synthetic world that is too kind; one region, one season; the bulk scored, the tails asked about | the twin ladder; temporal and regime holdouts; tail scores; scenario strata |
| **Reference** | the reference is better than what it judges | the inverse crime; a reference made by a method under test; the reference's error charged to the method | the twin ladder; provenance on the card; the reference's error model and its noise floor |

<div class="gs-gb-part"><span class="gs-gb-pn">Part II</span><span class="gs-gb-pt">Design</span><span class="gs-gb-ps">the cell and the card</span></div>

(lens-geobench-cube)=
## The cell: a controlled contrast

A cell fixes every factor of the experiment but the ones it names, so a comparison between two cells that differ in one coordinate attributes the score difference to that coordinate. That is why the cell has these four axes: three of them isolate one term each of the error budget, and the fourth, the level, is the question being asked. Scenario and regime are not factors you choose between: they are strata you condition on, because they decide which truths exist.

(fig-lens-geobench-8)=
::::{div}
:class: gs-figure

<div class="gs-flow gs-flow-levels gs-gb-flow" aria-label="Two faces of the methane cube">
<div class="gs-gb-cube" aria-label="Tiers against rungs">
<span class="gs-gb-cube-head gs-gb-corner">Tier · rung</span>
<span class="gs-gb-cube-head gs-gb-rung">1</span>
<span class="gs-gb-cube-head gs-gb-rung">2</span>
<span class="gs-gb-cube-head gs-gb-rung">3</span>
<span class="gs-gb-cube-head gs-gb-rung">4</span>
<span class="gs-gb-cube-head gs-gb-rung">5</span>
<span class="gs-gb-cube-head gs-gb-rung">6</span>
<span class="gs-gb-tier">I</span><span class="gs-gb-tname">plume</span><span class="gs-gb-tile gs-gb-done"></span><span class="gs-gb-tile gs-gb-done"></span><span class="gs-gb-tile gs-gb-skip">—</span><span class="gs-gb-tile gs-gb-skip">—</span><span class="gs-gb-tile gs-gb-open"></span><span class="gs-gb-tile gs-gb-open"></span>
<span class="gs-gb-tier">II</span><span class="gs-gb-tname">particles</span><span class="gs-gb-tile gs-gb-done"></span><span class="gs-gb-tile gs-gb-done"></span><span class="gs-gb-tile gs-gb-done"></span><span class="gs-gb-tile gs-gb-done"></span><span class="gs-gb-tile gs-gb-open"></span><span class="gs-gb-tile gs-gb-open"></span>
<span class="gs-gb-tier">III</span><span class="gs-gb-tname">Eulerian</span><span class="gs-gb-tile gs-gb-done"></span><span class="gs-gb-tile gs-gb-done"></span><span class="gs-gb-tile gs-gb-open"></span><span class="gs-gb-tile gs-gb-open"></span><span class="gs-gb-tile gs-gb-open"></span><span class="gs-gb-tile gs-gb-open"></span>
<span class="gs-gb-tier">IV</span><span class="gs-gb-tname">coupled</span><span class="gs-gb-tile gs-gb-done"></span><span class="gs-gb-tile gs-gb-done"></span><span class="gs-gb-tile gs-gb-open"></span><span class="gs-gb-tile gs-gb-open"></span><span class="gs-gb-tile gs-gb-open"></span><span class="gs-gb-tile gs-gb-open"></span>
<span class="gs-gb-tier">V</span><span class="gs-gb-tname">population</span><span class="gs-gb-tile gs-gb-done"></span><span class="gs-gb-tile gs-gb-done"></span><span class="gs-gb-tile gs-gb-open"></span><span class="gs-gb-tile gs-gb-open"></span><span class="gs-gb-tile gs-gb-open"></span><span class="gs-gb-tile gs-gb-open"></span>
</div>
<div class="gs-gb-cube-key"><span><span class="gs-gb-tile gs-gb-done"></span>landed</span><span><span class="gs-gb-tile gs-gb-open"></span>open</span><span><span class="gs-gb-tile gs-gb-skip"></span>skipped: the model is cheap</span></div>
<div class="gs-gb-cube-steps">1 model · 2 inference · 3 emulator · 4 emulator inference<br>5 amortized · 6 improve</div>
<div class="gs-flow-title">The level face · one cascade</div>
<div class="gs-step gs-step-none"><span class="gs-gb-id">atm.ch4.retrieve</span><span class="gs-tags"><span class="gs-lvl">L1 → L2</span></span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-gb-id">atm.ch4.grid</span><span class="gs-tags"><span class="gs-lvl">L2 → L3</span></span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-orch"><span class="gs-gb-id">atm.ch4.emission</span><span class="gs-tags"><span class="gs-lvl">L3 → L4</span></span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-gb-id">atm.ch4.persistency</span><span class="gs-tags"><span class="gs-lvl">L4 → L5</span></span></div>
</div>

:::{div}
:class: gs-figcap
Two faces of the methane cube: tiers against rungs, as plumax's README reports them today, and the level face, a cascade of four cards from retrieval to persistency.
:::
::::

| Axis | Isolates | Values | Engine today | Proposed |
|---|---|---|---|---|
| **Level** | the question's transition: a stratum | L0 to L5, as the data-levels skill names them | L0 to L4, with L2 called gap-filled part | B3: the data-levels names, and L5 |
| **Tier** | model error | the application's model ladder | shares `complexity` with variants proposed | G1: `Cell.tier` |
| **Rung** | emulation, amortization | the six steps | `RUNG_NAMES` today | unchanged |
| **Variant** | inference error | methods within a step, simplest first | `complexity` part | G1: `Cell.variant` |

- **A result is a set of contrasts, not a leaderboard.** A leaderboard averages over the cube and throws away the attribution; a contrast keeps it.
- **Move one axis at a time.** Two variants at one rung; one rung against the one below; one tier against the next. A comparison that moves two is refused.
- **The cube is sparse.** A cheap model skips the emulator rungs; a tier is a reference only on the cases where it is the better physics.

(lens-geobench-what-each-cell-is-scored-against)=
### What each cell is scored against

| Rung | Reference | In ReferenceRule |
|---|---|---|
| 1 model | nothing: it is the generator | `NONE` today |
| 2 inference | known $\gvect{\theta}$ in the synthetic regime; the tracks in the real one | `KNOWN_THETA` today; tracks proposed |
| 3 emulator | the tier's simulator, on outputs and Jacobians | `SIMULATOR_OUTPUT` today; Jacobians proposed |
| 4 emulator inference | the same tier's rung-2 oracle | `ORACLE_POSTERIOR` today; per tier proposed |
| 5 amortized | the same tier's rung-2 oracle, and known $\gvect{\theta}$ | `ORACLE_POSTERIOR` today |
| 6 improve | what it replaces: one component swapped | `BEST_VALIDATED_BELOW` today |
| tier $\tau + 1$ | tier $\tau$, only where $\tau + 1$ is the better physics | proposed |

(lens-geobench-a-contrast-with-its-interval)=
### A contrast with its interval

Score methods A and B on the same $N_\text{case}$ cases. With $S_n(\cdot)$ the score on case $n$, the contrast is the mean of the paired differences $d_n$:

$$
d_n = S_n(A) - S_n(B), \ \ \ \  \hat{\Delta} = \frac{1}{N_\text{case}} \sum_{n=1}^{N_\text{case}} d_n
$$

Its interval comes from a block bootstrap: resample whole space-time blocks of cases with replacement, recompute $\hat{\Delta}$, and take the 2.5 and 97.5 percentiles. Errors are correlated in space and time, so pixels and days are not independent cases, and an interval that treats them as independent is far too narrow.

- **Paired.** Both methods on the same cases, so the variation between cases cancels.
- **Blocked.** Blocks at least as long as the errors' decorrelation length and time. For a series of forecast errors, the Diebold–Mariano test does the same job.
- **Counted.** A cube makes hundreds of contrasts, so the false discovery rate is controlled (Benjamini–Hochberg) and the number of contrasts made is reported.
- **A win is an interval that excludes zero and clears the noise floor.** Anything less is a tie.

(lens-geobench-baselines-a-floor-and-a-bar)=
### Baselines: a floor and a bar

A score means something only next to what the question gets for free and what it gets today. Each card names two baselines: a floor, the cheapest method with no skill, and a bar, the best method in use. For a score where lower is better, skill against a baseline is

$$
\mathrm{skill}_m = 1 - \frac{S_m}{S_\text{base}}
$$

which is 1 for a perfect answer and 0 for no better than the baseline. Beating the floor shows the method learned something; only beating the bar is a result, which is the draft's point that a model should improve on the best existing approach, not on a weak baseline.

| Primitive | Floor | Bar |
|---|---|---|
| **Interpolation** | nearest neighbour; climatology | optimal interpolation, the operational map (DUACS for SSH) |
| **State estimation** | the prior alone | the method in use (IME for Q); the closed form where one exists |
| **Forecasting** | persistence; climatology | damped persistence; the operational forecast |
| **Emulation** | a linear response; a lookup table | the simulator itself, run at the same cost |
| **Identification** | no closure; a constant coefficient | the standard closure (GM, Leith) |
| **Representation** | the raw inputs; PCA | a supervised model of the same size trained on the probe's labels |

(lens-geobench-card)=
## The card: a pre-registered protocol

A card is the experiment written down before it runs: the question, the cases and how they are drawn, the split, the references and the scores, and what counts as success. Fixing these first is what stops a benchmark from drifting toward whatever the newest method is good at. Each field defends one kind of validity, and the card's coordinates place it in the cube.

(fig-lens-geobench-9)=
::::::{div}
:class: gs-figure

:::::{div}
:class: gs-flow gs-flow-levels gs-gb-flow

:::{div}
:class: gs-step gs-step-none
<span class="gs-name">atm.ch4.emission</span><span class="gs-q">state estimation, for analysis: how much methane?</span><span class="gs-libs">one question · one reference · scores</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-flow-title
The cell · four coordinates
:::

::::{div}
:class: gs-gb-grid

:::{div}
:class: gs-step gs-step-data
<span class="gs-name">Level</span><span class="gs-q">L3 → L4: plume → Q</span><span class="gs-libs">data levels</span>
:::

:::{div}
:class: gs-step gs-step-assemble
<span class="gs-name">Tier</span><span class="gs-q">plumax I → IV</span><span class="gs-libs">model ladder</span>
:::

:::{div}
:class: gs-step gs-step-orch
<span class="gs-name">Rung</span><span class="gs-q">the six steps</span><span class="gs-libs">modelling cycle</span>
:::

:::{div}
:class: gs-step gs-step-fit
<span class="gs-name">Variant</span><span class="gs-q">IME · conjugate · NUTS</span><span class="gs-libs">SciML · numerics</span>
:::
::::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-flow-title
The card · metadata
:::

::::{div}
:class: gs-gb-grid

:::{div}
:class: gs-step gs-step-describe
<span class="gs-name">Regime</span><span class="gs-q">OSSE and OSE</span><span class="gs-libs">synthetic · real</span>
:::

:::{div}
:class: gs-step gs-step-physics
<span class="gs-name">Scenario</span><span class="gs-q">60 m SWIR, 64 × 64</span><span class="gs-libs">multiscale RS</span>
:::

:::{div}
:class: gs-step gs-step-data
<span class="gs-name">Data recipe</span><span class="gs-q">catalog, match, split</span><span class="gs-libs">data engineering</span>
:::

:::{div}
:class: gs-step gs-step-orch
<span class="gs-name">Reference</span>{span .gs-q}`$\gvect{\theta}$, oracle, release, errors`<span class="gs-libs">six-step rule</span>
:::

:::{div}
:class: gs-step gs-step-assemble
<span class="gs-name">Truth</span><span class="gs-q">Tier III ≠ Tier I</span><span class="gs-libs">twin ladder</span>
:::

:::{div}
:class: gs-step gs-step-fit
<span class="gs-name">Baselines</span><span class="gs-q">floor · bar</span><span class="gs-libs">prior · IME</span>
:::

:::{div}
:class: gs-step gs-step-orch gs-gb-full
<span class="gs-name">Scores</span>{span .gs-q}`SBC · coverage · $W_1$ to oracle · skill`<span class="gs-libs">Unit × Lens × Stage + scale</span><span class="gs-libs">+ tails · cost · KL prior → posterior</span>
:::

:::{div}
:class: gs-step gs-step-none gs-gb-full
<span class="gs-name">Contract</span><span class="gs-q">card, recipes, split, scorers, lockfile</span><span class="gs-libs">pipekit hashing · pipekit-experiment</span>
:::
::::
:::::

:::{div}
:class: gs-figcap
The four coordinates are the cell; the metadata says how the cell is run and scored. Colours are the shelves of the code that fills each field.
:::
::::::

| Field | What it pins | Defends | atm.ch4.emission | Engine today |
|---|---|---|---|---|
| **Primitive, activity** | what is asked, and why | construct | state estimation, for analysis | proposed |
| World | the factual world, or an intervention | construct | factual; a controlled release is $\mathrm{do}(Q = Q_0)$ | proposed |
| **Level** | the transition it scores | construct | L3 → L4 | `Cell.level` part |
| **Tier** | which physics | reference | plumax Tier I, then II to IV | proposed |
| **Rung** | which step of the six | reference | 2 the oracle, 5 amortized | `Cell.rung` today |
| **Variant** | which method within a step | internal | IME, conjugate, NUTS; a regressor, a flow | `complexity` part |
| Regime | synthetic truth or real data | external | simulated scenes; controlled releases | proposed |
| Scenario | the scales, the sensor, the conditions | external | EMIT-like SWIR, 60 m, 64 × 64; wind speed U, stability class | proposed |
| Data recipe | how cases are found, matched and split; when inputs were available | internal, external | a catalogue query; releases held out by campaign; the latest year held out; inputs as of the scene time | proposed |
| Truth generator | which model makes the synthetic truth, and how it differs from the method's | reference | Tier III plumes and real noise; the method assumes Tier I and white noise | proposed |
| Reference | what each cell is held against, with its error model and provenance | reference | known $\gvect{\theta}$, the tier's oracle, the metered rate and its uncertainty | `ReferenceRule` today; error models proposed |
| Baselines | a floor and a bar | construct | floor: the prior; bar: IME | proposed |
| Scores | what failure can be seen, at which scale, and which truth | construct | SBC, coverage, $W_1$ to the oracle, skill against both baselines; the largest decile of Q; cost per scene; KL from prior to posterior | tags today; scale, cost and posterior scorers proposed |
| Contract | the hash that freezes it all | internal | card, recipes, split, scorers, lockfile | proposed |

(lens-geobench-a-cards-life)=
### A card's life

**Draft**, a card with no code, which still pins the data, split and scores · **coded**, a Task and its estimators · **validated**, its gates pass · **frozen**, its contract hashed · **versioned**, a change is a new hash, never an edit.

(lens-geobench-the-running-example)=
### The running example

The running example's model, with $Q \in \mathbb{R}_{\ge 0}$ the emission rate ($\mathrm{kg\ s^{-1}}$); $\vect{u} = (U, c_\text{stab})$ the inputs, $U$ the wind speed ($\mathrm{m\ s^{-1}}$) and $c_\text{stab}$ the Pasquill stability class; $\mat{J}_h(\vect{u}) \in \mathbb{R}^{N_\Omega \times 1}$ the footprint, the column enhancement per unit rate in each of $N_\Omega = 4096$ pixels; $\vect{y} \in \mathbb{R}^{N_\Omega}$ the retrieved enhancement and $\gmat{\Sigma}_\varepsilon \in \mathbb{R}^{N_\Omega \times N_\Omega}$ its error covariance:

$$
\vect{y} = \mat{J}_h(\vect{u}) Q + \gvect{\varepsilon}, \ \ \ \  \gvect{\varepsilon} \sim \mathcal{N}(\vect{0}, \gmat{\Sigma}_\varepsilon)
$$

Linear in Q once u is fixed, so its posterior is exact: the engine can be tested on it before any science is, and a learned estimator has to beat both the physics (the IME mass balance) and the exact answer.

<div class="gs-gb-part"><span class="gs-gb-pn">Part III</span><span class="gs-gb-pt">Build</span><span class="gs-gb-ps">suites, workspace, reports, order</span></div>

(lens-geobench-suites)=
## Suites: what is benchmarked

Forty-one cards in five suites, from the catalogue doc. A suite is a family of cards that share a model ladder, and each now lives on its application's page, with its cards, tiers, twin ladder, first card and gaps; what the five share is the [Application stack](#app-application-stack). A card gets code only when a library in the stack already owns its forward model or its oracle; the rest stay drafts.

| Suite | Cards | Primitives | First to build |
|---|---|---|---|
| [**Sources**](#app-sources) | 11 | all four | `atm.ch4.emission` |
| [**Ocean surface**](#app-ocean-surface) | 19 | interpolation, state estimation, forecasting, emulation | `ocn.ssh.map` |
| [**Sensor fusion**](#app-sensor-fusion) | 5 | interpolation | `obs.fusion.temporal` |
| [**Land extremes**](#app-land-extremes) | 3 | state estimation, interpolation | `lnd.tx.extremes` |
| [**Calibration**](#app-calibration) | 3 | state estimation, forecasting | `cal.lgss` |

- **Calibration goes first.** Its oracles are exact, so any failure is the engine's, not the science's.
- **Four gaps the theory exposes.** No card tests attribution, a representation, an identification or a counterfactual. All four are in the theory; the catalogue has not caught up.
- **Fusion is the multiscale page made into benchmarks.** Its five cards are the spatial, temporal and spectral axes, their combination, and the geometry of support, which waits on a footprint-aware observation operator (Sensor fusion, note 1).
- **Names have moved since October.** somax is now sesmax, the extremes are pyrox-xtreme, xrtoolz's metrics are geotoolz's `xrops`, and rtmx is radtrax. plumax has moved too: Tier II's footprint emulator and emulator-based inversion, and Tier IV's nonlinear inversion, have landed.

(lens-geobench-packages)=
## The workspace: four packages

GeoBench is its own repository beside GeoApps: a uv workspace of four packages on pipekit-evaluate. The engine stays domain-free, the science stays in its libraries, and GeoBench holds only what is specific to comparing them: the cards, the wiring, the data recipes and the record of every run.

(fig-lens-geobench-11)=
::::{div}
:class: gs-figure

<div class="gs-flow gs-flow-levels gs-gb-flow" aria-label="The GeoBench workspace">
<div class="gs-gb-loop">
<div class="gs-step gs-step-none"><span class="gs-name">Suites</span><span class="gs-q">geobench-suites: cards and Tasks, per domain</span><span class="gs-libs">extras: sources, ocean, land, fusion, cal</span></div>
<div class="gs-split"><span class="gs-split-l"></span><span class="gs-split-r"></span></div>
<div class="gs-pair">
<div class="gs-step gs-step-none"><span class="gs-name">Data</span><span class="gs-q">geobench-data</span><span class="gs-libs">recipes · tracks</span><span class="gs-libs">geocatalog · DVC</span></div>
<div class="gs-step gs-step-none"><span class="gs-name">Experiment</span><span class="gs-q">geobench-experiment</span><span class="gs-libs">runs · reports</span><span class="gs-libs">pipekit-experiment</span></div>
</div>
<div class="gs-join"><span class="gs-gb-head"></span></div>
<div class="gs-step gs-step-none"><span class="gs-name">Core</span><span class="gs-q">geobench-core: card schema, contract, adapters, CLI</span><span class="gs-libs">pipekit hashing</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-orch"><span class="gs-name">The engine</span><span class="gs-q">Benchmark, cube, reference rules, scorers</span><span class="gs-libs">pipekit-evaluate · -train · -experiment</span></div>
<div class="gs-gb-gap"></div>
<div class="gs-step gs-step-assemble"><span class="gs-name">The science</span><span class="gs-q">forward models, oracles, baselines</span><span class="gs-libs">plumax · sesmax · radtrax · vardax</span><span class="gs-libs">pyrox · geotoolz · gaussx</span></div>
<span class="gs-gb-loop-line gs-gb-loop-down"><span class="gs-gb-loop-label">through extras only</span></span>
</div>
</div>

:::{div}
:class: gs-figcap
Edges point down, as in the stack. The suites are the only package that touches the science, and only through optional extras, so a library never needs GeoBench installed.
:::
::::

| Package | Owns | Imports | Never imports |
|---|---|---|---|
| **geobench-core** | the card schema and loader, the contract hash, the adapter from an `xrops` metric to a `Scorer`, the CLI | pipekit-evaluate, pipekit hashing | any domain library |
| **geobench-data** | data recipes (catalogue queries, matchups), reference tracks, split specifications, licences | core, geocatalog, geocloud, pipekit-train splitters | the suites |
| **geobench-experiment** | one run per scored cell, reports, the error budget, leaderboards | core, pipekit-experiment | the suites |
| **geobench-suites** | the cards and their Tasks, one module per suite, each behind an extra | all three, and the domain libraries through extras | nothing in the stack imports it |

(lens-geobench-the-name)=
### The name

`geobench` on PyPI is GEO-Bench, a foundation-model benchmark with that import name. A workspace avoids the clash: the distributions are `geobench-core`, `-data`, `-experiment` and `-suites`, imported as `geobench_core` and so on, as pipekit's are. The one thing it rules out is an umbrella distribution called `geobench`.

(lens-geobench-running-one-card)=
### Running one card

```python
# Shapes: N_Ω = 4,096 pixels (64 × 64, 60 m); N_ℰ = 2,000 draws; L = 1,000 replications
import pipekit_evaluate as pe
import geobench_core as gbc
import geobench_suites as gbs

# proposed (geobench-core)
card = gbc.load_card("atm.ch4.emission")

# proposed (geobench-suites)
# y = J_h(u) Q + ε
task = gbs.sources.EmissionTask(card, tier="I")          # → scenes (L, N_Ω)

# today* (pipekit-evaluate): the cell gains tier and variant (G1)
bench = pe.Benchmark(task=task, estimators=card.ladder(), scorers=card.scorers())

# today (pipekit-evaluate)
report = bench.run()                                       # one CellResult per estimator

# proposed (G5)
# W₁(q_amort, δ_ψ⋆) ≤ amortization + emulation + model + inference
budget = report.budget()                                   # → four terms per tier
```

Every call but two is proposed: the engine's `Benchmark` and its `run` exist today, with a three-coordinate cell.

(lens-geobench-reports)=
## Reports: the rhetoric

On the hub's map the stack's rhetoric is its weakest third: evaluation is split, decisions have no home, publishing is a proposal. GeoBench is where that third gets built, so a report says more than a score per method.

- **A score per cell, tagged.** Its unit, lens, stage and scale, and the kind of truth it answers.
- **Skill against the floor and the bar.** Never a raw score alone.
- **Contrasts with intervals.** Each with its block-bootstrap interval, the noise floor drawn under it, and the number of contrasts made.
- **The accuracy–cost frontier.** Each method a point at its cost per query and its skill, labelled with its training cost. The frontier is the result: an amortized method 5% worse and ten thousand times faster is on it.
- **The twin ladder.** The same method scored on every rung of truth; the steps between rungs are the model term, the background term and the gap between synthetic and real.
- **The error budget per tier.** Amortization, emulation, model and inference, each from cells already scored.
- **The performance–uncertainty plane per suite.** Each tier or architecture a point with its bootstrap box, ranked by a proper score ([Gupta’s plane](#lens-mathematical-modelling)).
- **What was learned.** The KL divergence from prior to posterior, and whether the posterior moved outside the prior ([kinds of learning](#lens-mathematical-modelling)).
- **Attribution along a cascade.** Swap one stage for its oracle, rerun, and report the change: that stage's share of the end-to-end error.
- **Public, hidden, versioned.** Each card has a public split to develop on and a hidden one scored only on submission, renewed with each version; a leaderboard belongs to one contract hash, so versions never mix. A submission comes with a method card: what it was trained on, what it assumes, what it cost.

(lens-geobench-roadmap)=
## Build order

The engine first, proved on exact problems; then the workspace; then one card end to end; then real data, more tiers and a second domain. The gates are the design doc's, most of them closed-form.

| Phase | Where | What | Gates |
|---|---|---|---|
| **0 · Engine** | pipekit-evaluate | tier and variant; levels named as the data-levels skill, plus L5; a static Simulator; regimes and tracks; the posterior scorers; emulators scored as simulators; rung 4 by substitution; one oracle per tier; the budget; cascades; then paired block-bootstrap contrasts, a scale axis on the taxonomy, cost captured per call, and skill against baselines | B1, B4, D1, D2, G1 to G5; the last four are new |
| **1 · Workspace** | geobench | the four packages; the card schema with primitive, activity, world, truth generator, reference error model and baselines; the contract; the calibration suite | A1, A2, A3, C1, E2 |
| **2 · First science** | geobench-suites | `atm.ch4.emission` at Tier I on the identical and fraternal twins (Tier III truth): IME, conjugate, NUTS, then an amortized predictor | B2, D3, E1 |
| **3 · Real data, more tiers** | geobench-data, -suites | hybrid scenes; the controlled-release track with its metering error; campaign and temporal holdouts; detection scores; Tiers II to IV with the footprint emulator; the cascade to persistency | C2, C3, F1, F2 |
| **4 · Second domain** | geobench-suites | `ocn.ssh.map` on the sesmax ladder with scale-partitioned and Lagrangian scores, `lnd.tx.extremes`, the fusion cards; information scores and the plane; a first attribution card, a first identification card and a first counterfactual card | new gates per card |
| **Then** | docs, paper | a docs site with one page per card; a paper on the theory, the protocol, the suites and phases 2 to 4 | — |

(lens-geobench-what-geobench-needs-from-the-other-lenses)=
### What GeoBench needs from the other lenses

| Note | Where | GeoBench needs it for | Phase |
|---|---|---|---|
| L2 has two names | [Data levels](#lens-data-levels) | the level axis | 0 |
| Evaluation is split between pipekit-evaluate and diagnostix | [Scientific ML](#lens-scientific-ml) note 3 | where scorers live | 0 |
| Information measures are not scorers | [Modelling cycle](#lens-mathematical-modelling) note 2 | kinds of learning in reports | 0 to 4 |
| Commit and publish are proposals | [Data engineering](#lens-data-engineering), steps 9 and 10 | frozen data under a contract; published results | 1, 3 |
| Detection scores (POD, FAR, CSI) are not in the indexes | the October audit | discovery's lens | 3 |
| Structured noise is not modelled | [Sources](#app-sources) note 5 | realistic synthetic retrievals | 3 |
| Nothing compares structures | [Modelling cycle](#lens-mathematical-modelling) note 4 | tier comparisons and the plane | 3, 4 |
| No footprint-aware observation operator | [Sensor fusion](#app-sensor-fusion) note 1 | `obs.fusion.support` | 4 |
| No sub-grid eddy closures | [Ocean surface](#app-ocean-surface) note 1 | the ocean ladder's process rung; the identification card | 4 |
| The taxonomy has no scale axis | this page, what a score can see | scale-partitioned scores | 0 |
| Decisions have no home | [Scientific ML](#lens-scientific-ml) note 5 | the fourth kind of truth | after 4 |

:::{admonition} Sources and status
:class: dropdown
Shelves as on the [Layer Map](../design/stack_layer_map.md) (geostack PR #331). "Inherited" marks libraries the stack uses but does not contribute to. Engine names are checked at geostack's pipekit pin (94c766d, 25 Nov 2026); plumax's tier status is from its README. The methane controlled releases are Sherwin et al. (2024), *Single-blind test of nine methane-sensing satellite systems from three continents*, AMT 17, 765. Related benchmarks: OceanBench (NeurIPS 2023) and GEO-Bench. The five families of scores follow a draft section on validation and metrics for ocean deep-learning models (in preparation). Also cited: Colton and Kress, *Inverse Acoustic and Electromagnetic Scattering Theory* (the inverse crime); Cook and Campbell (1979), *Quasi-Experimentation*; Ferro (2017), QJRMS 143, 2665; Stoffelen (1998), JGR 103, 7755; Roberts and Lean (2008), MWR 136, 78; Davis et al. (2006), MWR 134, 1772; Hobday et al. (2016), Prog. Oceanogr. 141, 227; Gneiting and Ranjan (2011), JBES 29, 411; Diebold and Mariano (1995), JBES 13, 253; Benjamini and Hochberg (1995), JRSS B 57, 289; Dawid and Skene (1979), JRSS C 28, 20.
:::
