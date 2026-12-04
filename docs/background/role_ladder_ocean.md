---
title: "One data-assimilation window, rung by rung"
subtitle: "GeoStack · background · the role ladder · worked example: ocean"
short_title: "Ocean: a DA window"
description: "The role ladder climbed on one 10-day local ETKF analysis of sea-surface height and currents over the North Atlantic: the nouns, verbs and adverbs of the window, the observation plan built once by setup, the analysis as a sentence, the step that unwraps the ensemble, and the assimilation cycle as a recipe that is a graph."
label: bg-role-ladder-ocean
date: "2026-12-03"
keywords: [role ladder, data assimilation, local ETKF, localisation, observation operator, ocean]
---

+++ {"part": "abstract"}

The [role ladder](#bg-role-ladder) climbed on one job: a 10-day local ETKF analysis of sea-surface height and currents over the North Atlantic. Each rung gets one diagram and the window's pieces on it, from the ensemble at the bottom to the assimilation cycle at the top, with the observation plan built once beside the ladder and a nightly run over every window above it. The [trace-gas example](#bg-role-ladder-trace-gas) climbs the same ladder on a different science, with the same sections in the same order.

+++

:::{important} TL;DR: one window, seven rungs
- **The nouns are the ensemble, a structured covariance and the carrier.** The ensemble $\mat{X}_{t \mid t-1}$ is (member, field, y, x); the localised covariance is an operator that is never dense; the analysis is a `GeoArray` that remembers where it is on Earth.
- **The taper is an adverb.** Gaspari–Cohn, Gaussian or box-car plug into the same slot; the statement of the analysis does not change, only how smoothly far observations fade.
- **The observation plan is the noun phrase.** Setup builds its weights $\mat{W}_H$ and indices $\mat{V}_H$ once, in float64; the forward map $\mat{H}$ and its adjoint $\mat{H}^\top$ both read it.
- **`local_etkf` is the sentence, and it is cheap.** Every patch solves one 32 × 32 eigenproblem, whatever its size, so 300 patches go through in one `vmap`.
- **The cycle is a graph, not a chain.** The background and the observations arrive on different geometries and meet at the analysis, so `DACycle` is a ⑥ recipe written as a `Graph`.
:::

(bg-role-ladder-ocean-example)=
## The running example

:::{admonition} Running example: **One 10-day data-assimilation window over the North Atlantic**
:class: seealso
Sea-surface height and currents in a box from 25 to 55°N and 70 to 30°W, estimated by a local ETKF with a linear shallow-water model and observations from nadir altimetry and SWOT. Five ingredients arrive in five geometries; only the state lives on the model grid. The [roles page](#bg-execution-roles) (where code runs, and how the window is parallelised) uses the same window, as do the [carrier arrays](#bg-carrier-arrays) and [carrier trees](#bg-carrier-trees) pages.

| Quantity | Symbol | Value | Unit |
|---|---|---|---|
| Model grid, interior | $N_\text{row} \times N_\text{col}$ | 120 × 160 (122 × 162 with ghosts) | cells, 1/4° |
| State fields (η at T, u at U, v at V) | $N_{\mathcal{V}_x}$ | 3 | — |
| State size | $D_x = N_{\Omega_x} N_{\mathcal{V}_x}$ | 57 600 | — |
| Ensemble members | $N_{\mathcal{E}}$ | 32 | — |
| Localisation length; taper cutoff | $c$ | 150; 300 | km |
| Patch interior; patches | — | 8 × 8; 300 | cells; — |
| Background grid (GLORYS12) | — | 360 × 480 | cells, 1/12° |
| Bathymetry grid (GEBCO) | — | 7 200 × 9 600 | cells, 15″ |
| Model step; steps in the window | $\Delta t$ | 45; 19 200 | s; — |
:::

(bg-role-ladder-ocean-problem)=
## The problem: a script with no address

The first version of the window is one script: read the GLORYS background and regrid it, read the altimetry and SWOT passes, build the interpolation weights, split the domain into patches, loop over patches doing the analysis with a hard-coded Gaspari–Cohn taper, stitch the patches back, write the result. It runs. Then the three ordinary requests arrive:

1. **Reuse.** The forecast step needs the same interpolation weights to compare the model with the observations. The weights live inside the loop.
2. **Swap.** Someone wants a Gaussian taper, or a different patch decomposition. The taper is a formula in the middle of the loop.
3. **Save.** Last month's run used a 300 km cutoff and 32 members, or was it 24? The settings are variables in the script, and the script has changed since.

The rest of the page gives every piece of that script a rung.

(bg-role-ladder-ocean-ladder)=
## The ladder at a glance

Each rung with its grammar, one piece from the window, and the parallel tool that attaches there. The dashed line is the `jit` boundary.

(fig-bg-role-ladder-ocean-ladder)=
:::::{div}
:class: gs-figure

::::{div}
:class: gs-rlo-lad

:::{div}
:class: gs-flow-title gs-rlo-hd
rung · grammar · running example
:::

:::{div}
:class: gs-flow-title gs-rlo-hd gs-rlo-hr
parallel tool
:::

:::{div}
:class: gs-rlo-box gs-rlo-dash
<span class="gs-name">orchestration · not a rung</span><span class="gs-rlo-sub">run the DA cycle over every window, nightly</span>
:::

:::{div}
:class: gs-rlo-tool
<span class="gs-rlo-t1">Airflow, dask</span><span class="gs-rlo-t2">over windows</span>
:::

:::{div}
:class: gs-rlo-box gs-rlo-ex
<span class="gs-name">⑥ recipe · paragraph</span><span class="gs-rlo-sub gs-mono">DACycle: read | split | analyse | combine | write</span>
:::

:::{div}
:class: gs-rlo-tool
<span class="gs-rlo-t2">the stage chain</span>
:::

:::{div}
:class: gs-rlo-box gs-rlo-ex
<span class="gs-name">⑤ step · sentence + settings</span><span class="gs-rlo-sub gs-mono">LocalETKF(cutoff_km=300), Reproject(…)</span>
:::

:::{div}
:class: gs-rlo-tool
<span class="gs-rlo-t1 gs-mono">map_blocks</span><span class="gs-rlo-t2">one step per chunk</span>
:::

:::{div}
:class: gs-switch gs-rlo-jit
<span class="gs-switch-above">carriers above · arrays below</span><span class="gs-switch-line"></span>{span .gs-switch-below}`jit boundary: unwrap $\pi$, compute, rewrap $\iota$`
:::

:::{div}
:class: gs-rlo-box gs-rlo-in gs-rlo-em
<span class="gs-name">④ algorithm · sentence</span><span class="gs-rlo-sub gs-mono">local_etkf(patch, obs_plan, y)</span>
:::

:::{div}
:class: gs-rlo-tool gs-rlo-tool-in
<span class="gs-rlo-t1"><span class="gs-mono">vmap</span>, sharding</span><span class="gs-rlo-t2">over patches</span>
:::

:::{div}
:class: gs-rlo-box gs-rlo-in
<span class="gs-name">③ model · noun phrase</span>{span .gs-rlo-sub}`obs plan $(\mat{W}_H, \mat{V}_H)$, <span class="gs-mono">Background</span>`
:::

:::{div}
:class: gs-rlo-tool gs-rlo-tool-in
<span class="gs-rlo-t2">state built once, shipped</span>
:::

:::{div}
:class: gs-rlo-box gs-rlo-in
<span class="gs-name">② strategy · adverb</span>{span .gs-rlo-sub}`<span class="gs-mono">GaspariCohn</span>$(c)$, <span class="gs-mono">CGSolver</span>, <span class="gs-mono">OverlapAdd</span>`
:::

:::{div}
:class: gs-rlo-tool gs-rlo-tool-in
<span class="gs-rlo-t2">settings only: swappable</span>
:::

:::{div}
:class: gs-rlo-box gs-rlo-in
<span class="gs-name">① primitive · verb</span><span class="gs-rlo-sub gs-mono">gather, eigh, solve, segment_sum</span>
:::

:::{div}
:class: gs-rlo-tool gs-rlo-tool-in
<span class="gs-rlo-t2">fused by XLA</span>
:::

:::{div}
:class: gs-rlo-box gs-rlo-in
<span class="gs-name">⓪ structure · noun</span><span class="gs-rlo-sub">ensemble (member, field, y, x), a PSD operator</span>
:::

:::{div}
:class: gs-rlo-tool gs-rlo-tool-in
<span class="gs-rlo-t2">the batched axis</span>
:::

:::{div}
:class: gs-rlo-apply
apply context
:::

:::{div}
:class: gs-rlo-box gs-rlo-setup
<span class="gs-name">setup · beside the ladder</span><span class="gs-rlo-sub gs-mono">interp_plan(grid, obs), Background.fit(…)</span><span class="gs-rlo-sub">builds ③’s state once, NumPy, float64</span>
:::

:::{div}
:class: gs-rlo-tool
<span class="gs-rlo-t1 gs-mono">ProcessMap</span><span class="gs-rlo-t2">(spawn)<span class="gs-rlo-up"></span></span>
:::
::::

:::{div}
:class: gs-figcap
Colour is the execution context: blue outside the trace, teal inside, amber built once. The dashed arrow is setup building the model's state.
:::
:::::

(bg-role-ladder-ocean-r0)=
## ⓪ Structure: the noun

What the verbs act on: the data (a plain array, a named array, a carrier) and the library's own objects. It does nothing on its own; it records *what* something is. Explain it by its shape, its unit, and the one fact it remembers that a plain array would lose.

(fig-bg-role-ladder-ocean-r0)=
:::::{div}
:class: gs-figure

::::{div}
:class: gs-rlo-nouns

:::{div}
:class: gs-rlo-noun
<span class="gs-rlo-ico gs-rlo-stack"><span></span><span></span><span></span></span><span class="gs-name">ensemble</span><span class="gs-rlo-sub">(member, field, y, x)</span>{span .gs-rlo-sub}`$\mathrm{m},\ {}^{\circ}\mathrm{C},\ \mathrm{psu}$`
:::

:::{div}
:class: gs-rlo-noun
<span class="gs-rlo-ico gs-rlo-band"></span>{span .gs-name}`$\gmat{\rho} \odot \gmat{\Sigma}_x$`<span class="gs-rlo-sub">remembers: banded, PSD, never dense</span>
:::

:::{div}
:class: gs-rlo-noun
<span class="gs-rlo-ico gs-rlo-geo"><span class="gs-rlo-geo-in"></span><span class="gs-rlo-geo-lab"><span>crs</span><span>transform</span><span>fill</span></span></span><span class="gs-name gs-mono">GeoArray</span><span class="gs-rlo-sub">remembers: where on Earth, what is nodata</span>
:::
::::

:::{div}
:class: gs-figcap
Three nouns of the window, each with the one fact it remembers.
:::
:::::

| | |
|---|---|
| Kind | a Module, or a third-party array |
| How to tell | it is passed to things and does nothing on its own |
| In the window | $\mat{X}_{t \mid t-1}$ (57 600 × 32), the localised covariance as a structured operator, the analysis `GeoArray`, the observation table |
| Goes wrong when | it computes a result on construction (a model in disguise), or is built from data by expensive work with no setup step |

(bg-role-ladder-ocean-r1)=
## ① Primitive: the verb

One call on a noun, dispatched on its structure, with no state and no knowledge of the method that calls it. Explain it with one equation and one line: what goes in, what comes out, what it costs, and which structures give it a fast path.

(fig-bg-role-ladder-ocean-r1)=
:::::{div}
:class: gs-figure

::::{div}
:class: gs-rlo-row

:::{div}
:class: gs-rlo-box gs-rlo-c gs-rlo-in gs-rlo-side
{span .gs-name}`$\vect{x}$`<span class="gs-rlo-sub">(field, y, x)</span>
:::

<span class="gs-rlo-h"></span>

:::{div}
:class: gs-rlo-box gs-rlo-c gs-rlo-pill gs-rlo-mid
<span class="gs-mono">gather</span>{span .gs-rlo-sub}`$(\vect{x}, \mat{W}_H, \mat{V}_H)$`{span .gs-rlo-sub}`$\sum_{j=1}^{8} w_{ij} x_{V_{ij}}$`
:::

<span class="gs-rlo-h"></span>

:::{div}
:class: gs-rlo-box gs-rlo-c gs-rlo-in gs-rlo-side
{span .gs-name}`$\mat{H}\vect{x}$`<span class="gs-rlo-sub">(obs,)</span>
:::
::::

:::{div}
:class: gs-rlo-note
no state · $\mathcal{O}(\text{obs} \cdot 8)$ · same call for every member under <span class="gs-mono">vmap</span>
:::

:::{div}
:class: gs-figcap
`gather` is the observation operator as a verb: $\mat{H}\vect{x} = \sum_{j=1}^{8} w_{ij} x_{V_{ij}}$, where $j$ indexes the eight taps of an observation.
:::
:::::

| | |
|---|---|
| Kind | a function: pure, arrays in and out, parameters on every call |
| How to tell | it knows its noun and nothing about the method; `gather` knows weights and indices, not ensembles |
| In the window | `gather` ($\mat{H}$), `segment_sum` ($\mat{H}^\top$), `eigh`, `solve`, great-circle distance; on the host, `geocatalog.query` and `write_cog` |
| Goes wrong when | a flag changes its numerics: it has swallowed an adverb, so pass a strategy instead |

(bg-role-ladder-ocean-r2)=
## ② Strategy: the adverb

How a verb is done: settings only, no data, chosen by the caller. Swap it for another of its family and the mathematical statement of the result is unchanged; only cost, accuracy or stability moves. Explain it as a family and a trade.

(fig-bg-role-ladder-ocean-r2)=
::::::{div}
:class: gs-figure

:::::{div}
:class: gs-rlo-taper

:::{div}
:class: gs-rlo-box gs-rlo-c gs-rlo-in gs-rlo-em gs-rlo-top
<span class="gs-mono">local_etkf(…, taper=?)</span>{span .gs-rlo-sub}`$\gmat{\Sigma}_{\varepsilon,\text{loc}}^{-1} = \op{diag}(\gvect{\rho}_y) \gmat{\Sigma}_\varepsilon^{-1}$`
:::

:::{div}
:class: gs-rlo-fork
<span></span><span></span><span></span>
:::

::::{div}
:class: gs-rlo-3

:::{div}
:class: gs-rlo-box gs-rlo-c gs-rlo-tap
<span class="gs-rlo-plot"><span class="gs-rlo-bell"></span></span><span class="gs-rlo-tl">Gaspari–Cohn</span>
:::

:::{div}
:class: gs-rlo-box gs-rlo-c gs-rlo-tap
<span class="gs-rlo-plot"><span class="gs-rlo-bell"></span></span><span class="gs-rlo-tl">Gaussian</span>
:::

:::{div}
:class: gs-rlo-box gs-rlo-c gs-rlo-tap
<span class="gs-rlo-plot"><span class="gs-rlo-boxcar"></span></span><span class="gs-rlo-tl">box-car</span>
:::
::::
:::::

:::{div}
:class: gs-figcap
Same algorithm, same statement of the analysis; the taper changes how smoothly far observations fade, not what is computed.
:::
::::::

| | |
|---|---|
| Kind | a Module whose fields are settings |
| How to tell | it holds no data from the problem, and a sibling can replace it |
| In the window | the taper $\rho$ with cutoff 300 km; the eigen-solve (`eigh` or a Cholesky); `SphericalCap` for split; `OverlapAdd` for combine; `LocalCache` for stage |
| Goes wrong when | it stores fitted values (now a model), or is filed with the algorithms so nobody knows it is swappable |

:::{admonition} Running example
:class: seealso
Box-car has compact support but a discontinuous edge, which puts noise into the analysis at 300 km. Gaspari–Cohn is the usual trade: compact support at the cutoff and smooth. A Gaussian is smoothest but never reaches zero, so it needs a hard cut anyway.
:::

(bg-role-ladder-ocean-r3)=
## ③ Model: the noun phrase

A noun with meaning and state: it holds fields $\gvect{\theta}$ and a state $\gvect{\psi}$ that a setup step built once. It exists so that two algorithms can share the state. Explain it by what it represents, what its state is, and what builds it.

(fig-bg-role-ladder-ocean-r3)=
::::::{div}
:class: gs-figure

:::::{div}
:class: gs-rlo-row

:::{div}
:class: gs-rlo-box gs-rlo-c gs-rlo-setup
<span class="gs-name">setup</span><span class="gs-rlo-sub gs-mono">interp_plan(grid, obs)</span>
:::

<span class="gs-rlo-h"></span>

:::{div}
:class: gs-rlo-box gs-rlo-in gs-rlo-em gs-rlo-plan
<span class="gs-name">obs plan</span>{span .gs-rlo-pl}`$\gvect{\theta}$: method = <span class="gs-mono">bilinear</span>`{span .gs-rlo-pl}`$\gvect{\psi}$: $\mat{W}_H$ (obs, 8)`{span .gs-rlo-pl}`$\gvect{\psi}$: $\mat{V}_H$ (obs, 8)`
:::

::::{div}
:class: gs-rlo-outs
<span class="gs-rlo-h"></span>

:::{div}
:class: gs-rlo-box gs-rlo-c gs-rlo-ln
$\mat{H}\vect{x}$ (<span class="gs-mono">gather</span>)
:::

<span class="gs-rlo-h"></span>

:::{div}
:class: gs-rlo-box gs-rlo-c gs-rlo-ln
$\mat{H}^\top \vect{r}$ (<span class="gs-mono">scatter</span>)
:::
::::
:::::

:::{div}
:class: gs-rlo-note
built once in float64, read by the forward map and its adjoint
:::

:::{div}
:class: gs-figcap
The plan is built once in float64 and read by the forward map and its adjoint.
:::
::::::

| | |
|---|---|
| Kind | a Module: setup may do untraceable work; the call afterwards is pure and jittable |
| How to tell | it means something ("this observation network on this grid") and it remembers something between calls |
| In the window | the obs plan $\mat{W}_H, \mat{V}_H$; the GLORYS → model plan; a `Background` with $\bar{\vect{x}}_{t \mid t-1}$ and anomalies; the land mask |
| Goes wrong when | it also runs the method (split it, and the second user of the state appears), or it holds a carrier |

(bg-role-ladder-ocean-r4)=
## ④ Algorithm: the sentence

A method over models, as a function: do this, to that, this way. It takes models, data and strategies and holds nothing itself; it is where general machinery becomes someone's method. Write it last, using only the pieces already named. The local ETKF analysis in one patch [@hunt2007], with ensemble mean $\bar{\vect{x}}_{t \mid t-1}$, anomalies $\tilde{\mat{X}}_{t \mid t-1}$, observation anomalies $\tilde{\mat{Y}} = \mat{H}\tilde{\mat{X}}_{t \mid t-1}$, observations $\vect{y}$, observation error $\gmat{\Sigma}_\varepsilon$, taper weights $\gvect{\rho}_y$ and $N_{\mathcal{E}}$ members, at assimilation step $t$:

$$
\gmat{\Sigma}_{\varepsilon,\text{loc}}^{-1} = \op{diag}(\gvect{\rho}_y) \gmat{\Sigma}_\varepsilon^{-1}
$$ (eq-bg-role-ladder-ocean-taper)

$$
\gmat{\Sigma}_a = ((N_{\mathcal{E}} - 1) \mat{I} + \tilde{\mat{Y}}^\top \gmat{\Sigma}_{\varepsilon,\text{loc}}^{-1} \tilde{\mat{Y}})^{-1}
$$ (eq-bg-role-ladder-ocean-pa)

$$
\bar{\vect{a}} = \gmat{\Sigma}_a \tilde{\mat{Y}}^\top \gmat{\Sigma}_{\varepsilon,\text{loc}}^{-1} (\vect{y} - \mat{H}\bar{\vect{x}}_{t \mid t-1})
$$ (eq-bg-role-ladder-ocean-wbar)

$$
\mat{A} = ((N_{\mathcal{E}} - 1) \gmat{\Sigma}_a)^{1/2}
$$ (eq-bg-role-ladder-ocean-wa)

$$
\mat{X}_{t \mid t} = \bar{\vect{x}}_{t \mid t-1} \vect{1}_{N_{\mathcal{E}}}^\top + \tilde{\mat{X}}_{t \mid t-1} (\bar{\vect{a}} \vect{1}_{N_{\mathcal{E}}}^\top + \mat{A})
$$ (eq-bg-role-ladder-ocean-xa)

**Where**

| Symbol | Meaning | Shape | Unit |
|---|---|---|---|
| $\bar{\vect{x}}_{t \mid t-1}, \tilde{\mat{X}}_{t \mid t-1}$ | background mean and anomalies in the patch | (state,), (state, member) | m, m s⁻¹ |
| $\tilde{\mat{Y}}, \vect{y}$ | observation anomalies and observations in the halo | (obs, member), (obs,) | m |
| $\mat{H}$ | observation operator (gather) | (obs, state) | — |
| $\gmat{\Sigma}_\varepsilon, \gvect{\rho}_y$ | observation-error covariance (diagonal) and taper weight per observation | (obs, obs), (obs,) | m², — |
| $\gmat{\Sigma}_a, \bar{\vect{a}}, \mat{A}$ | analysis covariance and weights in ensemble space | (member, member), (member,), (member, member) | — |
| $\mat{X}_{t \mid t}, \vect{1}_{N_{\mathcal{E}}}$ | analysis ensemble; a vector of ones | (state, member), (member,) | m, m s⁻¹; — |

This page stores the members as columns, shape (state, member), which is the transpose of the standard's rows, so the products above act on the right of the anomalies.

(fig-bg-role-ladder-ocean-r4)=
::::::{div}
:class: gs-figure

:::::{div}
:class: gs-rlo-row gs-rlo-fan

::::{div}
:class: gs-rlo-ins

:::{div}
:class: gs-rlo-box gs-rlo-c gs-rlo-in
⓪ $\mat{X}_{t \mid t-1}, \vect{y}, \gmat{\Sigma}_\varepsilon$
:::

:::{div}
:class: gs-rlo-box gs-rlo-c gs-rlo-in
① <span class="gs-mono">gather</span>, <span class="gs-mono">eigh</span>
:::

:::{div}
:class: gs-rlo-box gs-rlo-c gs-rlo-in
② taper $\rho$
:::

:::{div}
:class: gs-rlo-box gs-rlo-c gs-rlo-in
③ obs plan
:::
::::

<span class="gs-rlo-h"></span>

:::{div}
:class: gs-rlo-box gs-rlo-c gs-rlo-in gs-rlo-em gs-rlo-etkf
<span class="gs-mono">local_etkf</span><span class="gs-rlo-sub">④ holds nothing</span>
:::

<span class="gs-rlo-h"></span>

:::{div}
:class: gs-rlo-box gs-rlo-c gs-rlo-in gs-rlo-xa
$\mat{X}_{t \mid t}$
:::
:::::

:::{div}
:class: gs-figcap
Every input of `local_etkf` sits on a lower rung; the algorithm itself holds nothing.
:::
::::::

| | |
|---|---|
| Kind | a function |
| How to tell | it takes models and strategies and holds nothing; if a line needs a piece not yet named, the explanation is missing one |
| In the window | `local_etkf` per patch; `average_apply` ($\mat{D}_\downarrow$ over the GLORYS plan); the model step over $\Delta t$ |
| Goes wrong when | it builds its own model inside (nothing can share it), or grows keyword flags (strategies waiting to be named) |

:::{admonition} Running example
:class: seealso
Every patch solves one 32 × 32 eigenproblem for $\gmat{\Sigma}_a$ and $\mat{A}$, whatever its number of cells, which is why the algorithm is cheap enough to `vmap` over 300 patches in one call.
:::

(bg-role-ladder-ocean-r5)=
## ⑤ Step: a sentence with its own settings

One transformation, ready to chain: an Operator that lifts an algorithm onto a carrier with a JSON config. Geo territory begins here; nothing below a step computes on a carrier. Explain it in three lines: what it unwraps, which algorithm it calls, what it rewraps.

(fig-bg-role-ladder-ocean-r5)=
::::::{div}
:class: gs-figure

:::::{div}
:class: gs-rlo-frame

:::{div}
:class: gs-rlo-frame-head
<span class="gs-name">⑤ <span class="gs-mono">LocalETKF</span></span>{span .gs-rlo-chip}`$\mathrm{cfg} = \{\text{cutoff\_km}: 300, \dots\}$`
:::

::::{div}
:class: gs-rlo-row

:::{div}
:class: gs-rlo-box gs-rlo-c gs-rlo-ln gs-rlo-ga
<span class="gs-mono">GeoArray</span><span class="gs-rlo-sub">ensemble</span>
:::

:::{div}
:class: gs-rlo-hl
{span .gs-rlo-alab}`$\pi_\mathrm{cfg}$`<span class="gs-rlo-h"></span>
:::

:::{div}
:class: gs-rlo-box gs-rlo-c gs-rlo-in gs-rlo-em gs-rlo-jitbox
<span class="gs-rlo-sub">arrays only · jit</span><span class="gs-mono">vmap(local_etkf)</span><span class="gs-rlo-sub">rungs ⓪ to ④</span>
:::

:::{div}
:class: gs-rlo-hl
{span .gs-rlo-alab}`$\iota_\mathrm{cfg}$`<span class="gs-rlo-h"></span>
:::

:::{div}
:class: gs-rlo-box gs-rlo-c gs-rlo-ln gs-rlo-ga
<span class="gs-mono">GeoArray</span><span class="gs-rlo-sub">same grid</span>
:::
::::

:::{div}
:class: gs-rlo-note
obs enter as a call argument, not a field, so a graph can wire them
:::
:::::

:::{div}
:class: gs-figcap
The config never reaches the algorithm: $\mathrm{cfg} \to \gvect{\theta}$ happens in the step, as in {eq}`eq-bg-role-ladder-step`.
:::
::::::

| | |
|---|---|
| Kind | an Operator; its config round-trips through JSON |
| How to tell | it carries its own settings and runs alone in a notebook or inside a recipe |
| In the window | `LocalETKF`; `Reproject(engine="interp")`; `WriteCOG`; a `JaxModelOp` wrapping the model step |
| Goes wrong when | a second input is a constructor field (a graph cannot wire it), or it computes on the carrier without unwrapping |

(bg-role-ladder-ocean-r6)=
## ⑥ Recipe: the paragraph

Steps in order, with their settings, making one job from source to product: a `Sequential` or a `Graph` in code, a YAML file as data. It holds configs only and computes nothing of its own. Explain it as boxes and what flows between them, and say why the shape is what it is.

(fig-bg-role-ladder-ocean-r6)=
:::::::{div}
:class: gs-figure

::::::{div}
:class: gs-flow gs-rlo-graph

:::::{div}
:class: gs-pair

::::{div}
:class: gs-rlo-col

:::{div}
:class: gs-rlo-box gs-rlo-c gs-rlo-ex
read background
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-rlo-box gs-rlo-c gs-rlo-unit
split (<span class="gs-mono">SphericalCap</span>)
:::
::::

::::{div}
:class: gs-rlo-col

:::{div}
:class: gs-rlo-box gs-rlo-c gs-rlo-ex
read obs (own geometry)
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-rlo-box gs-rlo-c gs-rlo-setup
plan $\mat{H}$ (setup)
:::
::::
:::::

:::{div}
:class: gs-join
<span class="gs-rlo-head"></span>
:::

:::{div}
:class: gs-rlo-box gs-rlo-c gs-rlo-in gs-rlo-em
<span class="gs-name gs-mono">LocalETKF</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-rlo-box gs-rlo-c gs-rlo-unit
combine (<span class="gs-mono">OverlapAdd</span>)
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-rlo-box gs-rlo-c gs-rlo-ex
write · commit
:::
::::::

:::{div}
:class: gs-figcap
A `Graph`, not a chain: two inputs on two geometries meet at one step.
:::
:::::::

| | |
|---|---|
| Kind | an Operator; as data, `pipekit_ops.dumps` / `loads` |
| How to tell | it holds configs only, and can be summarised and saved without any data |
| In the window | `DACycle` for one 10-day window, read to commit |
| Goes wrong when | logic lives between the steps (it belongs in a step), or a setting is hidden in code so the recipe cannot be written as data |

(bg-role-ladder-ocean-setup)=
## Setup: beside the ladder

Setup builds state from data or geometry, once, outside `jit`. In the window it builds three models' state before any analysis runs, caches it per grid pair and ships it to the workers.

(fig-bg-role-ladder-ocean-setup)=
::::::{div}
:class: gs-figure

:::::{div}
:class: gs-rlo-row

:::{div}
:class: gs-rlo-box gs-rlo-c gs-rlo-setup
<span class="gs-name">setup · once</span><span class="gs-rlo-sub">NumPy, SciPy, pyproj</span><span class="gs-rlo-sub">float64, concrete</span>
:::

::::{div}
:class: gs-rlo-outs
<span class="gs-rlo-h"></span>

:::{div}
:class: gs-rlo-box gs-rlo-in gs-rlo-o
③ obs plan $\mat{W}_H, \mat{V}_H$
:::

<span class="gs-rlo-h"></span>

:::{div}
:class: gs-rlo-box gs-rlo-in gs-rlo-o
③ GLORYS $\to$ model plan (9 taps)
:::

<span class="gs-rlo-h"></span>

:::{div}
:class: gs-rlo-box gs-rlo-in gs-rlo-o
③ land mask, depth (GEBCO reshape-mean)
:::
::::
:::::

:::{div}
:class: gs-rlo-note
cache per grid pair · ship to workers · never rebuild under a trace
:::

:::{div}
:class: gs-figcap
Cache per grid pair, ship to workers, never rebuild under a trace.
:::
::::::

(bg-role-ladder-ocean-orch)=
## Orchestration: above the ladder

The unit of work is one 10-day window. The same recipe with the same config runs once per window; a failed window resumes from its journal, and results go to the catalog.

(fig-bg-role-ladder-ocean-orch)=
::::{div}
:class: gs-figure

<div class="gs-rlo-orch">
<div class="gs-rlo-note">one recipe, one config · unit of work = one 10-day window</div>
<div class="gs-rlo-wins"><div class="gs-rlo-box gs-rlo-c gs-rlo-ex">window 1</div><div class="gs-rlo-box gs-rlo-c gs-rlo-ex">window 2</div><div class="gs-rlo-box gs-rlo-c gs-rlo-ex gs-rlo-retry">retry</div><div class="gs-rlo-box gs-rlo-c gs-rlo-ex">window 4</div><div class="gs-rlo-box gs-rlo-c gs-rlo-ex">window 5</div></div>
<div class="gs-rlo-note">a failed window resumes from <span class="gs-mono">PatchJournal</span>; results go to the catalog</div>
</div>

:::{div}
:class: gs-figcap
One recipe, one config; a failed window is retried and resumes from `PatchJournal`.
:::
::::

(bg-role-ladder-ocean-pieces)=
## Every piece of the window on its rung

| Piece | Rung | Kind | Context · stage | Map properties |
|---|---|---|---|---|
| ensemble $\mat{X}_{t \mid t-1}$ `(member, field, y, x)` | ⓪ structure | array | apply · compute | — |
| `GeoArray` of the analysis | ⓪ structure | carrier | host I/O · read, write | — |
| `geocatalog.query` | ① primitive | function | host I/O · query | — |
| gather with the plan, $\mat{H}\vect{x}$ | ① primitive | function | apply · compute | surjection, gather, linear |
| `eigh` of the $N_{\mathcal{E}} \times N_{\mathcal{E}}$ matrix | ① primitive | function | apply · compute | global over members, nonlinear |
| `LocalCache`, `parallel=8` | ② strategy | Module | host I/O · stage | — |
| `SphericalCap(cutoff_km=300)` | ② strategy | Module | parallelism · split | — |
| Gaspari–Cohn taper $\rho$, cutoff 300 km | ② strategy | Module | apply · compute | — |
| `OverlapAdd(taper="cosine")` | ② strategy | Module | parallelism · combine | — |
| obs plan $\mat{W}_H, \mat{V}_H$ | ③ model | Module | state from setup · plan; read in apply | — |
| `interp_plan`, `average_plan` | setup, beside | function | setup · plan | — |
| `local_etkf` | ④ algorithm | function | apply · compute | lossy, local within the cutoff, nonlinear |
| `average_apply`, $\mat{D}_\downarrow$ | ④ algorithm | function | apply · compute | surjection, regrid, linear |
| `Reproject(engine="interp")` | ⑤ step | Operator | setup then apply · plan, compute | from its algorithm |
| `WriteCOG` | ⑤ step | Operator | host I/O · write | — |
| `DACycle` for the window | ⑥ recipe | Operator | all · index to publish | — |
| a nightly run over every window | orchestration, above | scheduler | orchestrate | — |

Map properties are filled in only where a name computes on arrays: ① primitives and ④ algorithms, inherited by the ⑤ step that wraps them. Strategies hold settings, not data, so they have none; the taper's locality shows up in the algorithm that uses it.

:::{warning}
**Watch out: one name on two rungs.** A `Reproject` that builds its plan on its first call is three pieces packaged together: setup (build the plan), a ③ model (the plan) and a ⑤ step (apply it to carriers). Split them, with `fit_once` or an explicit plan argument, or the plan is rebuilt in every dask worker and every trace.
:::

What the ladder bought, against the three requests of [the problem](#bg-role-ladder-ocean-problem):

| Request | How |
|---|---|
| Reuse | the obs plan is a ③ model built once by setup; the analysis and the forecast comparison both read it |
| Swap | the taper is a ② strategy: `GaspariCohn` to `Gaussian` is one argument, and the statement of the analysis is unchanged |
| Save | `DACycle` is a ⑥ recipe: its config (cutoff, members, patch size) is written as data with every window's result |

(bg-role-ladder-ocean-explain)=
## The local ETKF in seven moves

The [explaining recipe](#bg-role-ladder-explain) applied to the window.

1. **Start from the sentence.** Update each patch's ensemble with the observations in its halo, weighting each observation by its distance.
2. **Name the nouns.** The background ensemble $\mat{X}_{t \mid t-1}$ (state, member), in m and m s⁻¹; the observations $\vect{y}$ (obs,) in m; the observation error $\gmat{\Sigma}_\varepsilon$ (obs, obs) in m².
3. **Name the verbs.** `gather` gives $\mat{H}\vect{x} = \sum_{j=1}^{8} w_{ij} x_{V_{ij}}$; `eigh` gives the symmetric inverse and square root of a 32 × 32 matrix.
4. **Name the adverbs.** The taper $\rho$ (Gaspari–Cohn, cutoff 300 km) and the eigen-solve; swapping either changes cost or smoothness, not the statement of the analysis.
5. **Name the noun phrases.** The obs plan, whose state $\mat{W}_H, \mat{V}_H$ is built once by `interp_plan` and read by $\mat{H}$ and $\mat{H}^\top$.
6. **Return to the sentence.** Write the five equations of [the algorithm](#bg-role-ladder-ocean-r4) using only the pieces above. Nothing new appears, so nothing is missing.
7. **Go up only if the reader works there.** For a geoscientist: `LocalETKF` is the step that unwraps the ensemble `GeoArray`, and `DACycle` the recipe that splits, analyses and combines. For an ML reader, stop at move 6.

:::{admonition} Sources and status
:class: dropdown
From "Seven rungs, read as grammar" (24 November 2026), which shared its running example with the [roles page](#bg-execution-roles); the general sections of that page (which rung, the role fixes the kind, the tiers, who works where) are now on the [role ladder](#bg-role-ladder). The window, its sizes and the names on each rung follow GeoStack's `docs/design/kinds_and_roles.md` and the `role-ladder` skill. Names are sketched: `local_etkf`, `LocalETKF`, `DACycle`, `interp_plan`, `SphericalCap` and `OverlapAdd` describe the design and were not checked against a pinned library for this page, and the page has no notebook behind it. The local ETKF follows Hunt et al. (2007).
:::
