---
title: "Inside the trace or on disk, one grid or many: which container holds the window?"
subtitle: "GeoStack · background · carriers · 2 of 2: many arrays"
short_title: "Carrier trees"
description: "One array has one carrier, but a data-assimilation window has five ingredients in four geometries. Inside the trace they travel as a pytree of CFields; on disk, one grid is an xarray Dataset and the whole window is a DataTree. The same North Atlantic window as the carrier-arrays page carries every section."
label: bg-carrier-trees
date: "2026-12-04"
keywords: [carriers, pytree, CField, State, Params, xarray, Dataset, DataTree, xgcm, 4D-Var, data assimilation]
---

+++ {"part": "abstract"}

One array has one carrier. A data-assimilation window has five ingredients in four geometries: an initial condition, a state, parameters, observations and the model read at the observations. Inside the trace they travel as a pytree of `CField`s; on disk, one grid is an `xr.Dataset` and the whole window is an `xr.DataTree`. The same North Atlantic window as the [carrier arrays](#bg-carrier-arrays) page carries every section.

+++

:::{important} TL;DR: pytree inside, Dataset per grid, DataTree per window
- **A pytree of `CField`s** (a sesmax `State`, plus a `Params` module; on main since sesmax#138 and gridax#522) is the only container that enters `jit`, `grad` and `vmap`. The Python class is its schema.
- **An `xr.Dataset`** holds the variables of one geometry on shared coordinates. C-grid positions become separate dims (`x_c`, `x_g`) in xgcm's convention, as `CField.to_xarray` writes them.
- **An `xr.DataTree`** holds the whole window: one node per ingredient, each in the geometry it arrived in. The tree never regrids; conversions happen in memory at two named steps, regrid and stagger on the way in, $\mat{H}\vect{x}$ on the way out.
- **The DA vector is a view, not a fourth container**: the state flattened. Today it includes the ghost ring, 1 692 of 59 292 entries (2.9 %) that the next boundary fill overwrites.
- **Three gaps on main**: sesmax-core writes every field on (y, x) and keeps the point only in an attr (`cfield_loc`), so sesmax reads $u$ back at U but xgcm and every other reader put it at T; the vector carries ghosts; and `interp_at` reads a regular `GeoArray` only, so $\mat{H}\vect{x}$ on a model `CField` still needs a step by hand.
:::

(bg-carrier-trees-glance)=
## At a glance

Two questions place every container: does it enter the trace, and how many grids does it hold?

(fig-bg-carrier-trees-glance)=
:::::::{div}
:class: gs-figure

::::::{div}
:class: gs-ctr-glance

<div class="gs-ctr-head">how many grids?</div>
<div class="gs-ctr-cols"><span>one</span><span>several</span></div>

:::::{div}
:class: gs-ctr-band gs-ctr-band-in

<span class="gs-ctr-band-lab">in the trace</span>

::::{div}
:class: gs-ctr-band-row

:::{div}
:class: gs-car-tb
{span .gs-name}`vector $\vect{x}_\text{vec}$`<span class="gs-car-line gs-car-sm">flat, for filterax and vardax</span><span class="gs-car-line gs-car-sm">57 600 entries without ghosts</span><span class="gs-ctr-gap"></span><span class="gs-car-line gs-car-sm">a view of one State, not a container</span>
:::

:::{div}
:class: gs-car-tb gs-car-em
<span class="gs-name">pytree</span><span class="gs-car-line gs-car-sm">State, Params of CFields</span><span class="gs-car-line gs-car-sm">grids not stored: the model holds any number</span><span class="gs-ctr-gap"></span><span class="gs-car-line gs-car-sm">jit, grad, vmap, scan</span>
:::
::::
:::::

<div class="gs-switch"><span class="gs-switch-line"></span><span class="gs-switch-below">jit boundary: dataset_to_state ↑ · state_to_dataset ↓</span></div>

<div class="gs-ctr-band gs-ctr-band-ex">
<span class="gs-ctr-band-lab">outside it</span>
<div class="gs-ctr-band-row"><div class="gs-car-tb"><span class="gs-name">xr.Dataset</span><span class="gs-car-line gs-car-sm">variables on shared coords</span><span class="gs-car-line gs-car-sm">one grid, one swath, one set of points</span><span class="gs-ctr-gap"></span><span class="gs-car-line gs-car-sm">lazy, Zarr</span></div><div class="gs-car-tb gs-car-em"><span class="gs-name">xr.DataTree</span><span class="gs-car-line gs-car-sm">a Dataset per node</span><span class="gs-car-line gs-car-sm">one node per ingredient</span><span class="gs-car-line gs-car-sm">children inherit coords</span><span class="gs-ctr-gap"></span><span class="gs-car-line gs-car-sm">the window on disk</span></div></div>
</div>
::::::

:::{div}
:class: gs-figcap
Teal: device arrays with static layout. Blue: xarray, lazy, labelled, any size. Only one hop crosses the dashed line.
:::
:::::::

(bg-carrier-trees-example)=
## The running example

::::{admonition} Running example: **Five ingredients, one on the model grid**
:class: seealso
We estimate sea-surface height and currents in 25–55°N, 70–30°W over 10 days (2026-01-01 to 2026-01-11) by fitting a linear shallow-water model to altimetry.

:::{table} The window's ingredients, their source and geometry, and where each lives in the trace and on disk.
:label: tbl-carrier-trees-window
| Ingredient | Symbol | Source and geometry | Size | In the trace | On disk |
|---|---|---|---:|---|---|
| model state | $\vect{x} = (\eta, u, v)$ | spherical C-grid, 1/4° | 120 × 160 (122 × 162 stored) | `State` of `CField`s | `/model/…` |
| initial condition | $\gvect{\mu}_x$ | GLORYS12 `zos`, `uo`, `vo`; lat–lon A-grid, 1/12° | 360 × 480 | a `State` after regrid and stagger | `/background` |
| parameters | $\gvect{\theta} = (g, \gamma, H)$ | $g$ from geophysix; $\gamma$ chosen; $H$ from GEBCO, 15″ | 7 200 × 9 600 → 122 × 162 | `Params`, $H$ a `CField` | `/model/params`, `/bathymetry` |
| nadir obs | $\vect{y}_\text{n}$ | L3 along-track SLA (Sentinel-6, Jason-3); points | $N_\text{n}$ | `GeoPoints` | `/obs/nadir` |
| SWOT obs | $\vect{y}_\text{s}$ | L3 KaRIn SSH; swath, a time per line | lines × pixels | `GeoSwath` → `GeoPoints` | `/obs/swot` |
:::

Time step $\Delta t = 45$ s, 19 200 steps, a frame every 80 steps: 240 hourly frames. $g = 9.80665$ m s⁻², $\gamma = 10^{-6}$ s⁻¹, wet where $H > 10$ m.
::::

(bg-carrier-trees-notation)=
## Notation

Indices: $t$ is the hour (frame), $j, i$ the grid row and column, $o$ an observation.

:::{table} The symbols used on this page.
:label: tbl-carrier-trees-notation
| Symbol | Meaning | Shape | Unit |
|---|---|---|---|
| $\vect{x}_0, \vect{x}_t$ | state at the window start and at hour $t$ | 3 fields (y, x) | m, m s⁻¹ |
| $\gvect{\mu}_x, \gmat{\Sigma}_x$ | background (GLORYS on the model grid) and its error covariance | (state,), (state, state) | m, m s⁻¹; squared |
| $\vect{y}_t, \gmat{\Sigma}_{\varepsilon,t}$ | observations of hour $t$, their error covariance (diagonal) | (obs,), (obs, obs) | m; m² |
| $\mat{H}_t$ | observation operator: $\eta$ read at hour $t$'s positions | (state,) → (obs,) | m → m |
| $f$ | the model run over one hour, from $\vect{x}_{t-1}$ to $\vect{x}_t$ | (state,) → (state,) | — |
| $\gvect{\theta} = (g, \gamma, H)$ | gravity, linear drag, depth | (), (), (y, x) | m s⁻², s⁻¹, m |
| $\vect{x}_\text{vec}$ | the state as one flat vector | (state,) | mixed |
| $\vect{r}$ | innovation, $\vect{y} - \mat{H}\vect{x}$ | (obs,) | m |
:::

(bg-carrier-trees-problem)=
## 1 · The window as a model

The containers follow from what the window computes. Strong-constraint 4D-Var finds the initial state that, run forward, best fits the background and every observation in the window.

::::{admonition} Model: 4D-Var is a MAP estimate of the initial state under four assumptions
:class: tip
**1 · Joint.** Everything the window contains: the initial state we want and the observations of every hour, with the parameters fixed after the semicolon.

$$ p(\vect{x}_0, \vect{y}_1, \ldots, \vect{y}_T; \gvect{\theta}) = p(\vect{x}_0) p(\vect{y}_1, \ldots, \vect{y}_T \mid \vect{x}_0; \gvect{\theta}) $$ (eq-carrier-trees-joint)

where $T = 240$ is the number of hours in the window, $\vect{x}_0$ the initial state (three fields of shape (y, x), in m and m s⁻¹) and $\vect{y}_t$ the observations of hour $t$, shape (obs,) in m.

**2 · Factorisation** (uses A1, A4). Given the initial state, the model fixes every later state, and observation errors of different hours are independent:

$$ p(\vect{x}_0, \vect{y}_{1:T}; \gvect{\theta}) = p(\vect{x}_0) \prod_{t} p(\vect{y}_t \mid \vect{x}_t) $$ (eq-carrier-trees-factor)

$$ \vect{x}_t = f(\vect{x}_{t-1}; \gvect{\theta}) $$ (eq-carrier-trees-model)

where the product runs over the hours $t = 1, \ldots, T$ and $f$ runs the model over one hour, 80 steps of 45 s, so every $\vect{x}_t$ follows from $\vect{x}_0$ and $\gvect{\theta}$.

**3 · Objective.** The estimate is the posterior mode. As a cost:

$$ \mathcal{J}(\vect{x}_0) = -\log p(\vect{x}_0) - \sum_{t} \log p(\vect{y}_t \mid \vect{x}_t) $$ (eq-carrier-trees-objective)

$$ \hat{\vect{x}}_0 = \mathrm{argmin}_{\vect{x}_0} \mathcal{J}(\vect{x}_0) $$ (eq-carrier-trees-argmin)

where the sum runs over the same $T$ hours and $\mathcal{J}$ is a scalar.

**4 · Assumptions.**

:::{prf:assumption} A1 · Independent hours
:label: asm-carrier-trees-hours

Observation errors of different hours share nothing. It breaks for errors correlated along a track (orbit error); a correlated $\gmat{\Sigma}_\varepsilon$ fixes it.
:::

:::{prf:assumption} A2 · Gaussian background
:label: asm-carrier-trees-background

$$ p(\vect{x}_0) = \mathcal{N}(\vect{x}_0; \gvect{\mu}_x, \gmat{\Sigma}_x) $$ (eq-carrier-trees-prior)

where $\gvect{\mu}_x$ is GLORYS on the model grid, shape (state,), and $\gmat{\Sigma}_x$ its error covariance, shape (state, state). It breaks where GLORYS is biased (near coasts); a bias term fixes it.
:::

:::{prf:assumption} A3 · Gaussian observation errors, diagonal
:label: asm-carrier-trees-obs

$$ p(\vect{y}_t \mid \vect{x}_t) = \mathcal{N}(\vect{y}_t; \mat{H}_t \vect{x}_t, \gmat{\Sigma}_{\varepsilon,t}) $$ (eq-carrier-trees-likelihood)

$$ \gmat{\Sigma}_{\varepsilon,t} = \op{diag}(\gvect{\sigma}_{\varepsilon,t}^2) $$ (eq-carrier-trees-diag)

where $\mat{H}_t$ reads $\eta$ at hour $t$'s observation positions, (state,) → (obs,), and $\gvect{\sigma}_{\varepsilon,t}$ holds the observation-error standard deviation of each observation, shape (obs,) in m. It breaks for SWOT's correlated cross-track errors.
:::

:::{prf:assumption} A4 · Perfect model
:label: asm-carrier-trees-perfect

No model error over 10 days, so $\vect{x}_t$ follows from $\vect{x}_0$. It breaks for longer windows; weak-constraint 4D-Var fixes it.
:::

**5 · Result** (uses A1–A4). The cost is a background term plus one observation term per hour:

$$ \mathcal{J}_\text{b}(\vect{x}_0) = \frac{1}{2} \Vert \vect{x}_0 - \gvect{\mu}_x \Vert^2_{\gmat{\Sigma}_x^{-1}} $$ (eq-carrier-trees-jb)

$$ \mathcal{J}_\text{o}(\vect{x}_0) = \frac{1}{2} \sum_{t} \Vert \vect{y}_t - \mat{H}_t \vect{x}_t \Vert^2_{\gmat{\Sigma}_{\varepsilon,t}^{-1}} $$ (eq-carrier-trees-jo)

$$ \mathcal{J}(\vect{x}_0) = \mathcal{J}_\text{b}(\vect{x}_0) + \mathcal{J}_\text{o}(\vect{x}_0) \text{ with } \vect{x}_t = f(\vect{x}_{t-1}; \gvect{\theta}) $$ (eq-carrier-trees-cost)

where $\mathcal{J}_\text{b}$ and $\mathcal{J}_\text{o}$ are the background and observation terms of the cost, both scalars, and the sum again runs over the $T = 240$ hours.

Its gradient runs the model forward and its adjoint back, through `jax.grad` of one `scan`. That is why the state must be a pytree: $\vect{x}_0$, $\vect{x}_t$ and $\gvect{\theta}$ all have to cross `jit` and `grad`.
::::

Each symbol in the cost [](#eq-carrier-trees-cost) lives somewhere else. $\gvect{\mu}_x$ arrives on GLORYS's grid, $H$ on GEBCO's, $\vect{y}_t$ on points and a swath. Only $\vect{x}$ is on the model grid. Two conversions carry everything across:

(fig-bg-carrier-trees-ingredients)=
:::::::{div}
:class: gs-figure

::::::{div}
:class: gs-ctr-ing

:::::{div}
:class: gs-ctr-two

:::{div}
:class: gs-car-tb gs-car-ex
{span .gs-name}`background $\gvect{\mu}_x$`GLORYS 1/12°, 360 × 480
:::

:::{div}
:class: gs-car-tb gs-car-ex
{span .gs-name}`depth $H$`GEBCO 15″, 7 200 × 9 600
:::

:::{div}
:class: gs-car-va gs-car-lossy
{span .gs-ctr-val}`average 3 × 3, stagger $u$, $v$`
:::

:::{div}
:class: gs-car-va gs-car-lossy
<span class="gs-ctr-val">average 60 × 60 → depth, mask</span>
:::
:::::

<div class="gs-car-ttl">conversion 1 · in: regrid and stagger</div>

:::{div}
:class: gs-car-tb gs-car-in gs-car-em
<span class="gs-name">the model grid: spherical C-grid, 1/4°</span>{span .gs-car-line}`$\vect{x}_0 \to f \to \vect{x}_1 \ldots \vect{x}_{240}$ (one scan)`{span .gs-car-line}`State: $\eta$ at T, $u$ at U, $v$ at V · Params: $g$, $\gamma$, $H$ at T`<span class="gs-car-line">the only place grad flows</span>
:::

:::{div}
:class: gs-car-va gs-car-lossy
{span .gs-ctr-val}`$\eta$ frames read at each obs position and hour`
:::

:::{div}
:class: gs-car-ttl
conversion 2 · out: $\mat{H}\vect{x}$
:::

<div class="gs-split gs-ctr-split"><span class="gs-split-l"></span><span class="gs-split-r"></span></div>

:::::{div}
:class: gs-ctr-two

:::{div}
:class: gs-car-tb gs-car-ex
{span .gs-name}`nadir $\vect{y}_\text{n}$`<span class="gs-car-line">points (obs,)</span><span class="gs-car-line">+ hx, innovation</span>
:::

:::{div}
:class: gs-car-tb gs-car-ex
{span .gs-name}`SWOT $\vect{y}_\text{s}$`<span class="gs-car-line">swath (line, pixel)</span><span class="gs-car-line">+ hx, innovation</span>
:::
:::::
::::::

:::{div}
:class: gs-figcap
Everything else stays in the geometry it arrived in. $\mat{H}\vect{x}$ and the innovation are written next to their observation.
:::
:::::::

(bg-carrier-trees-pytree)=
## 2 · Inside the trace: a pytree of `CField`s

Inside `jit`, a state is an `eqx.Module` whose fields are `CField`s (sesmax#138, 23 Nov 2026). The class is the schema: its attribute names are the field names, its annotations say which are fields and which are parameters, and `jax.tree` sees only the arrays.

(fig-bg-carrier-trees-pytree)=
::::::{div}
:class: gs-figure

:::::{div}
:class: gs-scroll

::::{div}
:class: gs-ctr-pt

<div class="gs-car-tb gs-car-in gs-car-em gs-ctr-pt-l"><span class="gs-name">SWState (eqx.Module)</span></div>
<div class="gs-car-tb gs-car-in gs-car-em gs-ctr-pt-r"><span class="gs-name">SWParams (eqx.Module)</span></div>

:::{div}
:class: gs-ctr-kid gs-ctr-c1
<span class="gs-name gs-mono">eta</span><span>CField T</span>{span .gs-car-sm}`$\mathrm{m}$`
:::

:::{div}
:class: gs-ctr-kid gs-ctr-c2
<span class="gs-name gs-mono">u</span><span>CField U</span>{span .gs-car-sm}`$\mathrm{m\ s^{-1}}$`
:::

:::{div}
:class: gs-ctr-kid gs-ctr-c3
<span class="gs-name gs-mono">v</span><span>CField V</span>{span .gs-car-sm}`$\mathrm{m\ s^{-1}}$`
:::

:::{div}
:class: gs-ctr-kid gs-ctr-c5
<span class="gs-name gs-mono">gravity</span><span>float</span>{span .gs-car-sm}`$\mathrm{m\ s^{-2}}$`
:::

:::{div}
:class: gs-ctr-kid gs-ctr-c6
<span class="gs-name gs-mono">drag</span><span>float</span>{span .gs-car-sm}`$\mathrm{s^{-1}}$`
:::

:::{div}
:class: gs-ctr-kid gs-ctr-c7
<span class="gs-name gs-mono">depth</span><span>CField T</span>{span .gs-car-sm}`$\mathrm{m}$`
:::

<div class="gs-ctr-lflab gs-mono">jax.tree.leaves</div>
<div class="gs-ctr-lf gs-ctr-c1">(122, 162)</div><div class="gs-ctr-lf gs-ctr-c2">(122, 162)</div><div class="gs-ctr-lf gs-ctr-c3">(122, 162)</div><div class="gs-ctr-lf gs-ctr-c5">()</div><div class="gs-ctr-lf gs-ctr-c6">()</div><div class="gs-ctr-lf gs-ctr-c7">(122, 162)</div>
::::
:::::

:::{div}
:class: gs-ctr-says
<span class="gs-name">What the trace sees</span>six leaves; dims and staggers are static, so a run recompiles only when a field's layout changes.<span class="gs-name">What grad sees</span>$\partial \mathcal{J} / \partial \vect{x}_0$ has SWState's shape; $\partial \mathcal{J} / \partial \gvect{\theta}$ has SWParams' shape, depth included.
:::
::::::

```{code-block} python
:caption: The shallow-water state and parameters as Equinox modules of CFields: the class is the schema, and the depth is a parameter that is a field.
:label: code-carrier-trees-state
# Shapes: N_row × N_col = 120 × 160 interior cells, stored (122, 162)
# Units:  η m; u, v m s⁻¹; g m s⁻²; γ s⁻¹; H m

# today (sesmax-core, sesmax#138)
class SWState(sesmax_core.State):
    # η, stagger {y: center, x: center}
    eta: gridax.CField
    # u, stagger {y: center, x: right}
    u: gridax.CField
    # v, stagger {y: right, x: center}
    v: gridax.CField

# today (sesmax-core, sesmax#138)
class SWParams(sesmax_core.Params):
    # g
    gravity: float
    # γ
    drag: float
    # H(φ, λ) at T points: a parameter that is a field
    depth: gridax.CField
```

The depth is why `Params` holds `CField`s too. It sits on the model grid like the state, `grad` reaches it as a leaf so it can be estimated, and on disk it goes in a node, not in attrs.

(bg-carrier-trees-vector)=
### 2.1 The DA vector, and the ghost ring inside it

Ensemble filters and variational solvers work on one flat vector. `ravel_pytree` (and sesmax-core's `state_to_vector`) concatenate the leaves:

(fig-bg-carrier-trees-vector)=
::::::{div}
:class: gs-figure

:::::{div}
:class: gs-ctr-vec

::::{div}
:class: gs-ctr-flds

:::{div}
:class: gs-ctr-fld
{span .gs-ctr-fld-in}`$\eta$`
:::

:::{div}
:class: gs-ctr-fld
{span .gs-ctr-fld-in}`$u$`
:::

:::{div}
:class: gs-ctr-fld
{span .gs-ctr-fld-in}`$v$`
:::

<span class="gs-ctr-key"><span>grey:</span><span>ghost ring</span></span>
::::

<div class="gs-arrow"><span class="gs-arrow-label">ravel_pytree (today)</span></div>
<div class="gs-ctr-bar"><span></span><span></span><span></span></div>
<div class="gs-ctr-barl">59 292 entries, 1 692 of them ghosts (2.9 %)</div>
<div class="gs-ctr-bar2"></div>
<div class="gs-ctr-barl">57 600 interior entries: gridax.interior per field, embed back</div>
:::::
::::::

The proposed vector concatenates each field's interior, written $\eta_\text{int}$ and so on, with $\op{vec}$ stacking a 2-D array into a column:

$$ \vect{x}_\text{vec} = [\op{vec}(\eta_\text{int}); \op{vec}(u_\text{int}); \op{vec}(v_\text{int})] $$ (eq-carrier-trees-vec)

$$ \vect{x}_\text{vec} \in \mathbb{R}^{3 N_\text{row} N_\text{col}} $$ (eq-carrier-trees-vec-size)

where $\eta_\text{int}$, $u_\text{int}$ and $v_\text{int}$ each have shape $N_\text{row} \times N_\text{col}$ = 120 × 160, in m and m s⁻¹.

:::{admonition} Units check: how much of today's vector is ghost?
:class: note
| Expression | Reading |
|---|---|
| $3 (N_\text{row} + 2)(N_\text{col} + 2)$ | fields · cells = entries → 3 × 122 × 162 = 59 292 |
| $3 N_\text{row} N_\text{col}$ | entries → 3 × 120 × 160 = 57 600 |
| difference | entries → 1 692 |
| $1692 / 59292$ | ✓ 2.9 % of the vector is overwritten by the next boundary fill |
:::

:::{warning}
**Watch out: ghosts in the vector.** An analysis increment on a ghost cell is overwritten by the next boundary fill, so in an ensemble filter it is wasted rank, and in a variational cost it is a direction the cost does not constrain. The U field's east ghost column even lies outside the domain. Flatten the interior only.
:::

(bg-carrier-trees-ensemble)=
### 2.2 Ensembles: name the member axis

`jax.vmap` over 32 members returns `CField`s whose data gained a leading axis. gridax names it for you: pipekit's vmap rule (gridax#569) drops the mapped dim inside the trace and brings it back as `"batch"`, so the dims always match the data. What it cannot know is that the axis means members; sesmax-core's writer skips `batch` dims when it records a field's dims. Rename it at rest.

A candidate carrier keeps the name inside the trace: in a pytree of coordax `Field`s the member axis stays named `member`, and `cx.cmap` maps over it by name, so it never becomes `batch` ([carrier arrays](#bg-carrier-arrays-coordax); not pinned). `jax.vmap` itself maps only the unnamed axes of a `Field`.

(fig-bg-carrier-trees-ensemble)=
::::{div}
:class: gs-figure

<div class="gs-ctr-pans gs-ctr-pans-3" aria-label="After vmap the new axis is named batch; at rest, rename it member; with coordax Fields it stays member throughout">
<div class="gs-ctr-pan"><div class="gs-ctr-pan-t">after vmap (today)</div><span class="gs-car-stk"><span></span><span></span></span><span class="gs-mono">data (32, 122, 162)</span><span class="gs-mono">dims ("batch","y","x")</span></div>
<div class="gs-ctr-pan gs-ctr-pan-sea"><div class="gs-ctr-pan-t">at rest (recommended)</div><span class="gs-car-stk"><span></span><span></span></span><span class="gs-mono">data (32, 122, 162)</span><span class="gs-mono">dims ("member","y","x")</span></div>
<div class="gs-ctr-pan gs-ctr-pan-cand"><div class="gs-ctr-pan-t">coordax Field (candidate)</div><span class="gs-car-stk"><span></span><span></span></span><span class="gs-mono">data (32, 122, 162)</span><span class="gs-mono">dims ("member","y","x")</span><span>kept through cmap</span></div>
</div>

:::{div}
:class: gs-figcap
gridax operators take leading batch axes, so either name costs nothing inside the trace; `member` is for whoever reads the file. Dashed: coordax, a candidate that is not pinned, where `cmap` maps over `member` by name and the name never changes.
:::
::::

| | |
|---|---|
| Carries well | transforms (`jit`, `grad` in $\vect{x}_0$ or $\gvect{\theta}$, `scan` over time); mixed content (fields, scalars, nested states); one flat vector for DA |
| Stops at | coordinates (time, member and layer are positions only); alignment by value; describing itself on disk, since its meaning is a Python class (the `cfield_loc` attr carries the point, nothing else) |

(bg-carrier-trees-dataset)=
## 3 · One grid on disk: an `xr.Dataset`

A `Dataset` holds several variables on shared coordinates, so it is the file form of one state or one trajectory on one grid. Its rule is the one geoarray already enforces in `to_dataset`: every variable on the same grid, shared coordinates aligned with `join="exact"`, so xarray never unions two layouts and fills the gap with NaN.

(bg-carrier-trees-xgcm)=
### 3.1 Staggering as dimensions

xgcm's convention gives each position on an axis its own dimension, with an `axis` attribute and, for a shifted position, `c_grid_axis_shift`. The model grid then has four 1-D coordinates: `y_c` and `x_c` at centres, `y_g` and `x_g` half a cell north and east. `CField.to_xarray(grid, name)` writes exactly these, from the grid's coordinates, ghost ring included.

(fig-bg-carrier-trees-xgcm)=
:::::{div}
:class: gs-figure

::::{div}
:class: gs-car-dim

:::{div}
:class: gs-ctr-xc
<span class="gs-ctr-xc-sq"></span><span class="gs-ctr-xc-dot"></span>{span .gs-ctr-xc-l .gs-ctr-xc-eta}`$\eta$`<span class="gs-ctr-xc-u"></span>{span .gs-ctr-xc-l .gs-ctr-xc-ul}`$u$`<span class="gs-ctr-xc-v"></span>{span .gs-ctr-xc-l .gs-ctr-xc-vl}`$v$`<span class="gs-ctr-xc-xax"></span><span class="gs-ctr-xc-xt"></span><span class="gs-ctr-xc-l gs-ctr-xc-xcl"><span class="gs-mono">x_c</span> at the centre</span><span class="gs-ctr-xc-l gs-ctr-xc-xgl"><span class="gs-mono">x_g</span> at the east face</span><span class="gs-ctr-xc-yax"></span><span class="gs-ctr-xc-l gs-ctr-xc-ycl gs-mono">y_c</span><span class="gs-ctr-xc-l gs-ctr-xc-ygl gs-mono">y_g</span>
:::

:::{div}
:class: gs-car-spec
<span class="gs-name">variable → dims</span><span class="gs-mono gs-car-sm gs-car-pre">eta (time, y_c, x_c)</span><span class="gs-mono gs-car-sm gs-car-pre">u   (time, y_c, x_g)</span><span class="gs-mono gs-car-sm gs-car-pre">v   (time, y_g, x_c)</span><span class="gs-name">attrs on x_g</span><span class="gs-mono gs-car-sm">axis: "X"</span><span class="gs-mono gs-car-sm">c_grid_axis_shift: 0.5</span><span class="gs-car-sub">xgcm.Grid(ds) reads them; CField.to_xarray writes them, one field at a time (today)</span>
:::
::::
:::::

(bg-carrier-trees-today)=
### 3.2 What sesmax-core writes today

`state_to_dataset` and `snapshots_to_dataset` (at `9a2fc25`) take dims from the array's rank alone: (y, x) for every 2-D field, no spatial coordinates, ghost ring included. Since sesmax#138 each `CField` variable also carries two attrs, `cfield_dims` and `cfield_loc`, so `dataset_to_state` rebuilds $u$ at U. Any other reader (xgcm, xrops, a plot) still sees $u$ on the T dims.

(fig-bg-carrier-trees-today)=
::::{div}
:class: gs-figure

<div class="gs-ctr-pans" aria-label="Before: all three fields on y, x. After: each on its own position dims">
<div class="gs-ctr-pan gs-ctr-pan-ink gs-ctr-pan-list"><div class="gs-ctr-pan-t">today</div><span class="gs-mono gs-car-pre">eta (time, y, x)</span><span class="gs-mono gs-car-pre">u   (time, y, x)</span><span class="gs-mono gs-car-pre">v   (time, y, x)</span><span class="gs-ctr-small">attrs cfield_loc: "U", …</span><span class="gs-ctr-small">no coordinates; ghosts on disk</span><span class="gs-car-b">only sesmax reads u at U</span></div>
<div class="gs-ctr-pan gs-ctr-pan-sea gs-ctr-pan-list"><div class="gs-ctr-pan-t">proposed</div><span class="gs-mono gs-car-pre">eta (time, y_c, x_c)</span><span class="gs-mono gs-car-pre">u   (time, y_c, x_g)</span><span class="gs-mono gs-car-pre">v   (time, y_g, x_c)</span><span class="gs-ctr-small">four 1-D coordinates</span><span class="gs-ctr-small">each field via CField.to_xarray</span><span class="gs-car-b">xgcm reads the positions</span></div>
</div>
::::

| | |
|---|---|
| Carries well | files (Zarr, netCDF), lazy dask chunks, labelled analysis, a `member` dim for 32 members that share every coordinate |
| Stops at | one geometry (GLORYS's 360 × 480 next to the 120 × 160 state needs renamed dims or a tree); no trace; no pipekit adapter (PK-P5: xrops's `Operator._apply` takes a `Dataset` directly) |

(bg-carrier-trees-datatree)=
## 4 · A whole window on disk: an `xr.DataTree`

A `DataTree` is a tree of `Dataset`s. Each node keeps its own dims and coordinates, and a child inherits its parent's. So the carriers rule goes up one level: one grid is one node, and anything on another grid, or another geometry, is another node.

(fig-bg-carrier-trees-datatree)=
::::{div}
:class: gs-figure

<div class="gs-ctr-dt" aria-label="The window as a tree: background, bathymetry, model with params, initial, forecast and analysis, and obs with nadir and swot">
<div class="gs-ctr-dt-root"><span class="gs-name">/</span> <span class="gs-ctr-dt-d">attrs: window 2026-01-01 to 2026-01-11, model, config</span></div>
<div class="gs-ctr-dt-kids">
<div class="gs-ctr-dt-n gs-car-ex"><span class="gs-name">background/</span><span class="gs-ctr-dt-d">GLORYS as read: zos, uo, vo on (latitude, longitude), 360 × 480</span></div>
<div class="gs-ctr-dt-n gs-car-ex"><span class="gs-name">bathymetry/</span><span class="gs-ctr-dt-d">GEBCO as read: elevation on (lat, lon), 7 200 × 9 600</span></div>
<div class="gs-ctr-dt-n gs-ctr-dt-model"><span class="gs-name">model/</span><span class="gs-ctr-dt-d">coords y_c, y_g, x_c, x_g; hourly time</span><div class="gs-ctr-dt-inh">↓ children inherit the grid</div><div class="gs-ctr-dt-sub"><div class="gs-ctr-dt-c"><span class="gs-name">params/</span><span class="gs-ctr-dt-d">depth(y_c, x_c); attrs gravity, drag</span></div><div class="gs-ctr-dt-c"><span class="gs-name">initial/</span><span class="gs-ctr-dt-d">eta, u, v at their positions</span></div><div class="gs-ctr-dt-c"><span class="gs-name">forecast/</span><span class="gs-ctr-dt-d">the same, with time: 240 frames</span></div><div class="gs-ctr-dt-c"><span class="gs-name">analysis/</span><span class="gs-ctr-dt-d">the same, with time</span></div></div></div>
<div class="gs-ctr-dt-n"><span class="gs-name">obs/</span><span class="gs-ctr-dt-d">no shared geometry: each child has its own</span><div class="gs-ctr-dt-sub gs-ctr-dt-plain"><div class="gs-ctr-dt-c gs-car-ex"><span class="gs-name">nadir/</span><span class="gs-ctr-dt-d">sla, sigma, hx, innovation on (obs); lon, lat, time on (obs)</span></div><div class="gs-ctr-dt-c gs-car-ex"><span class="gs-name">swot/</span><span class="gs-ctr-dt-d">ssh, sigma, hx, innovation on (line, pixel); time on (line)</span></div></div></div>
</div>
</div>

:::{div}
:class: gs-figcap
Teal: the model grid, held once and inherited. Blue: ingredients in the geometry they arrived in.
:::
::::

$\mat{H}\vect{x}$ and the innovation sit next to the observation they belong to, on its dims, so a reader can map an innovation without knowing the model grid at all.

:::{table} What already builds or reads a `DataTree` on main.
:label: tbl-carrier-trees-main
| Exists on main | What it does |
|---|---|
| geoarray `to_datatree`, `from_datatree` | one node per grid: `to_datatree({"r10m": g10, "r20m": g20})` |
| xrops operators | accept a `DataTree` wherever they accept a `Dataset`: `_apply` mapped over every data-bearing node; mixing a tree and a `Dataset` in one call raises |
| geocatalog `load_states` | returns a `DataTree` with one leaf per grid when the matched files hold more than one |
:::

:::{warning}
**Watch out: members are not nodes.** 32 members on one grid share every coordinate. A node per member repeats the coordinates 32 times and loses vectorised reductions over the ensemble; a `member` dim inside the node keeps both. The same goes for layers and time.
:::

| | |
|---|---|
| Stops at | node-wise maps only: anything that couples nodes (an analysis from background and observations, fluxes between ocean and atmosphere) is explicit code, not a tree map; no trace |

(bg-carrier-trees-side)=
## 5 · Side by side

:::{table} The three containers, property by property.
:label: tbl-carrier-trees-side
| | Pytree of `CField`s | `xr.Dataset` | `xr.DataTree` |
|---|---|---|---|
| Structure | a Python class; attributes are fields | flat: named variables | nested: a path per node, a `Dataset` in each |
| Schema lives in | the class | the file | the file, one level deeper |
| Grids | any number, not stored; the model holds them | one | one per node |
| Shared coordinates | none | across all variables | within a node, plus what parents pass down |
| Field positions | static `stagger` per `CField` | xgcm dims and attrs | the same, per node |
| Parameters | leaves of a `Params` module | attrs, or 0-d variables | a `params` node |
| `jit`, `grad`, `vmap` | yes | no | no |
| DA vector | `ravel_pytree` / `state_to_vector` | via a state | via a state |
| Ensemble | a leading `member` axis | a `member` dim | a `member` dim inside each node |
| Lazy, bigger than memory | no: device arrays | yes | yes, per node |
| Operators | gridax, `GridOps`, sesmax `Term`s | xrops `Operator._apply` | xrops, node by node |
| Built today by | sesmax states of `CField`s (sesmax#138) | sesmax-core `io`, geoarray `to_dataset` | geoarray `to_datatree`, geocatalog `load_states` |
:::

(bg-carrier-trees-conversions)=
## 6 · Conversions: one hop crosses the trace

Every hop is a named call. Only one crosses into the trace, `Dataset` to `State` and back; the vector is a view of the state for the DA libraries.

With coordax's `Field` as the carrier of each variable ([carrier arrays](#bg-carrier-arrays-coordax); a candidate, not pinned), this hop would keep each coordinate as a static axis object, since `cx.from_xarray` and `to_xarray` round-trip the index coordinates exactly (attrs and non-index coordinates such as `spatial_ref` are dropped on coordax 0.2.9). It would not keep the stagger, which coordax has no notion of; that stays `CField`'s job.

(fig-bg-carrier-trees-conversions)=
::::::{div}
:class: gs-figure

:::::{div}
:class: gs-scroll

::::{div}
:class: gs-ctr-cv
<span class="gs-car-tb">Zarr store</span><span class="gs-car-va gs-ctr-both"><span class="gs-ctr-up"></span><span class="gs-car-va-l"><span class="gs-mono">open_datatree · to_zarr</span></span></span><span class="gs-car-tb gs-car-ex">DataTree (the window)</span><span class="gs-car-va"><span class="gs-car-va-l"><span class="gs-mono">tree["/background"].to_dataset()</span></span></span><span class="gs-car-tb gs-car-ex">Dataset (one grid)</span><span class="gs-car-va"><span class="gs-car-va-l"><span class="gs-mono">geoarray.from_dataset</span></span></span><span class="gs-car-tb gs-ctr-bsea">GeoArray (regrid here)</span><span class="gs-car-va gs-car-lossy gs-ctr-cv-ink"><span class="gs-car-va-l"><span>ResampleLike(average), flip, embed</span></span></span><span class="gs-switch gs-ctr-tb"><span class="gs-switch-line"></span><span class="gs-switch-below">trace boundary</span></span><span class="gs-car-tb gs-car-in">CField per field</span>

:::{div}
:class: gs-car-va gs-car-lossy gs-ctr-cv-ink
{span .gs-ctr-val}`stagger $u$, $v$ (lossy, warns)`
:::

<span class="gs-car-tb gs-car-in gs-car-em">State (pytree)</span><span class="gs-car-va gs-ctr-both"><span class="gs-ctr-up"></span><span class="gs-car-va-l"><span>select interior · embed + fill ghosts</span></span></span>{span .gs-car-tb .gs-car-in .gs-ctr-dash}`vector $\vect{x}_\text{vec}$ (a view)`<span class="gs-ctr-ret"><span class="gs-ctr-ret-l gs-mono">state_to_dataset</span></span>
::::
:::::

:::{div}
:class: gs-figcap
Above the line: xarray, lazy, labelled, any size. Below it: device arrays with static layout. Dotted hops change values (lossy); solid hops only change the container.
:::
::::::

:::{table} Every conversion between the containers, and whether it ships.
:label: tbl-carrier-trees-conversions
| From → to | Call | Status |
|---|---|---|
| Zarr ↔ `DataTree` | `xr.open_datatree(store, engine="zarr")`, `tree.to_zarr(store)` | today |
| `DataTree` → `Dataset` | `tree["/model/forecast"].to_dataset()` | today |
| `GeoArray`s ↔ `Dataset` / `DataTree` | `geoarray.to_dataset`, `from_dataset`, `to_datatree`, `from_datatree` | today |
| background `Dataset` → `State` | `from_dataset` → `ResampleLike(…, "average")` → `CField` + `gridax.embed`; $u$, $v$ through `gridax.stagger` | today |
| bathymetry → depth and mask | the same resample; `gridax.Mask2D.from_bathymetry(depth, min_depth)` | today |
| obs file → `GeoPoints` / `GeoSwath` | the constructors; `from_xarray` when geoarray wrote the file | today |
| `GeoSwath` → `GeoPoints` | the finite pixels, each with its line's time | user code |
| `State` trajectory → $\mat{H}\vect{x}$ | $\eta$ frames as a `GeoArray` (trim, flip), then `geoops.geom.interp_at(frames, points, frame=hour)` | `interp_at` today; the frames step has no helper |
| `Dataset` → `State` | `sesmax_core.io.dataset_to_state(ds, SWState)` | today: dims by rank, the point from `cfield_loc` |
| `State` → `Dataset` | `state_to_dataset`, `snapshots_to_dataset` | today with the point as an attr; xgcm dims proposed |
| `State` ↔ vector | `ravel_pytree`, `sesmax_core.da.state_to_vector` | today with ghosts; interior proposed |
| `Dataset` variable ↔ `coordax.Field` | `cx.from_xarray(ds[name])`, `field.to_xarray()`; coordinates kept, no stagger | candidate, not pinned |
:::

(bg-carrier-trees-steps)=
## 7 · The window, end to end

Five steps take the window from files to one tree on disk. Each card names the container it starts and ends in. Code is a sketch: `proposed` names don't exist yet, and `user` marks code the experiment writes itself.

(bg-carrier-trees-s1)=
### 7.1 Initial condition: GLORYS `Dataset` → model `State`

(fig-bg-carrier-trees-op-background)=
:::::{div}
:class: gs-figure gs-ctr-op

<div class="gs-ctr-op-h"><span class="gs-ctr-ph gs-ctr-ph-setup">Setup</span><span class="gs-mono gs-ctr-op-n">background_to_state</span><span class="gs-ctr-op-w">once per window · NumPy, then wrap</span></div>

::::{div}
:class: gs-ctr-grp
<span class="gs-ctr-gl">In</span>

:::{div}
:class: gs-ctr-io
{span .gs-ctr-io-nm}`$\gvect{\mu}_x$ GLORYS zos, uo, vo`<span class="gs-ctr-io-sm">lat–lon A-grid, 1/12°, all at cell centres</span><span class="gs-ctr-io-sh gs-mono">(latitude, longitude)</span>{span .gs-ctr-u}`$\mathrm{m}$, $\mathrm{m\ s^{-1}}$`
:::
::::

:::{div}
:class: gs-ctr-arr
<span class="gs-ctr-arr-a">↓</span>$\bar{\eta}_{ji} = \frac{1}{9} \sum_{(j', i') \in \mathcal{S}_{ji}} \eta_{j'i'}$
:::

:::{div}
:class: gs-ctr-arr
<span class="gs-ctr-arr-a">↓</span>$u_{j, i + \frac{1}{2}} = \frac{1}{2} (u_{j,i} + u_{j,i+1})$
:::

::::{div}
:class: gs-ctr-grp
<span class="gs-ctr-gl">Out</span>

:::{div}
:class: gs-ctr-io
{span .gs-ctr-io-nm}`$\vect{x}_0$ <span class="gs-mono">SWState</span>`{span .gs-ctr-io-sm}`$\eta$ at T exact; $u$ at U and $v$ at V lossy (warns)`<span class="gs-ctr-io-sh gs-mono">3 × (122, 162)</span>{span .gs-ctr-u}`$\mathrm{m}$, $\mathrm{m\ s^{-1}}$`
:::
::::

:::{div}
:class: gs-ctr-foot
$\mathcal{S}_{ji}$ is the 3 × 3 block of GLORYS cells inside T cell $(j, i)$. Regrid while it is still a `GeoArray`; a `CField` never holds a foreign grid.
:::
:::::

```{code-block} python
:caption: The initial condition: GLORYS read as a Dataset, regridded as GeoArrays, wrapped as CFields at T and staggered to U.
:label: code-carrier-trees-background
# Shapes: GLORYS 360 × 480 at 1/12°; model N_row × N_col = 120 × 160 at 1/4°
# Units:  η m; u, v m s⁻¹

# today (xarray)
# → Dataset: zos, uo, vo on (latitude, longitude), 360 × 480
glorys = xr.open_zarr(glorys_store).sel(time=window_start)

# today (geoarray)
# → dict of GeoArray (360, 480)
background = geoarray.from_dataset(glorys)

# today* (geoops)
# η̄ⱼᵢ = (1/9) ∑ η over the 3 × 3 cells in T cell (j, i)
# (360, 480) → GeoArray (120, 160), m
to_model = geoops.geom.ResampleLike(like=model_t, resampling="average")
eta_t = to_model(background["zos"])

# user
# rows run south in the GeoArray, north in the model: flip, wrap, add ghosts
# (120, 160) → CField (122, 162), T
def to_t_field(g: GeoArray["y x"]) -> gridax.CField:
    # today (gridax)
    return gridax.embed(gridax.CField(g.data[::-1], ("y", "x")), grid)

# → CField (122, 162), T, m
eta_initial = to_t_field(eta_t)

# today (gridax.stagger)
# u at U = ½ (u at T west + u at T east); warns LossyConversionWarning
# → CField (122, 162), U, m s⁻¹
u_initial = gridax.stagger(to_t_field(to_model(background["uo"])), agrid, dst="U", bc=walls)
```

:::{warning}
**Watch out: coastal NaN.** GLORYS land is NaN, so a coastal T cell averages to NaN. The mask from step 2 decides which cells are wet, and dry inputs are zeroed with `jnp.where` before any stencil reads them (gridax contract 3); multiplying by a 0/1 mask keeps NaN × 0 = NaN.
:::

(bg-carrier-trees-s2)=
### 7.2 Parameters: GEBCO `GeoArray` → `Params` and the mask

(fig-bg-carrier-trees-op-depth)=
:::::{div}
:class: gs-figure gs-ctr-op

<div class="gs-ctr-op-h"><span class="gs-ctr-ph gs-ctr-ph-setup">Setup</span><span class="gs-mono gs-ctr-op-n">depth_and_mask</span><span class="gs-ctr-op-w">once per grid · NumPy</span></div>

::::{div}
:class: gs-ctr-grp
<span class="gs-ctr-gl">In</span>

:::{div}
:class: gs-ctr-io
<span class="gs-ctr-io-nm">GEBCO elevation</span><span class="gs-ctr-io-sm">15″ grid; negative below sea level</span><span class="gs-ctr-io-sh gs-mono">(7200, 9600)</span>{span .gs-ctr-u}`$\mathrm{m}$`
:::
::::

:::{div}
:class: gs-ctr-arr
<span class="gs-ctr-arr-a">↓</span>$H_{ji} = -\frac{1}{3600} \sum_{(j', i') \in \mathcal{G}_{ji}} z_{j'i'}$
:::

:::{div}
:class: gs-ctr-arr
<span class="gs-ctr-arr-a">↓</span>$m_{ji} = [H_{ji} > 10]$
:::

::::{div}
:class: gs-ctr-grp gs-ctr-grp-par
<span class="gs-ctr-gl gs-ctr-gl-par">Out · for every call of the model</span>

:::{div}
:class: gs-ctr-io
{span .gs-ctr-io-nm}`$H$ depth in <span class="gs-mono">SWParams</span>`<span class="gs-ctr-io-sm">a <span class="gs-mono">CField</span> at T, positive down</span><span class="gs-ctr-io-sh gs-mono">(122, 162)</span>{span .gs-ctr-u}`$\mathrm{m}$`
:::

:::{div}
:class: gs-ctr-io
{span .gs-ctr-io-nm}`$m$ wet mask, <span class="gs-mono">Mask2D</span>`<span class="gs-ctr-io-sm">T; U, V and X follow from it</span><span class="gs-ctr-io-sh gs-mono">(122, 162)</span><span class="gs-ctr-u">bool</span>
:::
::::

:::{div}
:class: gs-ctr-foot
$z$ is GEBCO elevation and $\mathcal{G}_{ji}$ the 60 × 60 GEBCO cells inside T cell $(j, i)$. Depth and coastline come from one field, so they agree by construction. GEBCO nests exactly, so a reshape and a mean does this without a 3 600-tap plan.
:::
:::::

(bg-carrier-trees-s3)=
### 7.3 Observations: two files → `GeoPoints`

(fig-bg-carrier-trees-op-obs)=
:::::{div}
:class: gs-figure gs-ctr-op

<div class="gs-ctr-op-h"><span class="gs-ctr-ph gs-ctr-ph-io">Host I/O</span><span class="gs-mono gs-ctr-op-n">read_observations</span><span class="gs-ctr-op-w">once per window</span></div>

::::{div}
:class: gs-ctr-grp
<span class="gs-ctr-gl">In</span>

:::{div}
:class: gs-ctr-io
{span .gs-ctr-io-nm}`$\vect{y}_\text{n}$ nadir SLA; $\vect{y}_\text{s}$ SWOT SSH`<span class="gs-ctr-io-sm">points with lon, lat, time; a swath with lat, lon per pixel, time per line</span><span class="gs-ctr-io-sh gs-mono">(obs,), (line, pixel)</span>{span .gs-ctr-u}`$\mathrm{m}$`
:::
::::

:::{div}
:class: gs-ctr-arr
<span class="gs-ctr-arr-a">↓</span>$\lambda \leftarrow ((\lambda + 180) \bmod 360) - 180$
:::

::::{div}
:class: gs-ctr-grp
<span class="gs-ctr-gl">Out</span>

:::{div}
:class: gs-ctr-io
<span class="gs-ctr-io-nm"><span class="gs-mono">GeoPoints</span> ×2</span><span class="gs-ctr-io-sm">SWOT's finite pixels, each with its line's time</span><span class="gs-ctr-io-sh gs-mono">(obs,)</span>{span .gs-ctr-u}`$\mathrm{m}$`
:::
::::

:::{div}
:class: gs-ctr-foot
SWOT longitudes run 0–360°; the box is −70 to −30°. Neither file touches the model grid.
:::
:::::

(bg-carrier-trees-s4)=
### 7.4 Run and $\mat{H}\vect{x}$: `State` → `GeoArray` frames → `GeoPoints`

Gravity waves set the time step. The fastest wave has speed $c = \sqrt{g H}$, and the 2-D C-grid limit uses the narrowest cell.

:::{admonition} Units check: is $\Delta t = 45$ s stable, and does the run cover the window?
:class: note
| Expression | Reading |
|---|---|
| $c = \sqrt{g H}$ | $\sqrt{\mathrm{m\ s^{-2}} \cdot \mathrm{m}} = \mathrm{m\ s^{-1}}$ → $\sqrt{9.81 \times 4000} = 198$ m s⁻¹ |
| $\Delta x_\text{min}$ | km → 1/4° of longitude at 55°N = 15.9 km |
| $\Delta x_\text{min} / (c \sqrt{2})$ | m / (m s⁻¹) = s → 15 945 / 280 = 57 s $\ge$ 45 s |
| $N_\text{step} \Delta t$ | steps · s = s → 19 200 × 45 = 864 000 s = 10 d |
| $N_\text{step} / 80$ | ✓ 240 hourly frames, stable by a margin of 1.27 |
:::

Here $N_\text{step} = 19\ 200$ is the number of model steps in the window and $\Delta x_\text{min}$ the narrowest cell width.

(fig-bg-carrier-trees-op-run)=
:::::{div}
:class: gs-figure gs-ctr-op

<div class="gs-ctr-op-h"><span class="gs-ctr-ph">Apply</span><span class="gs-mono gs-ctr-op-n">run_and_observe</span><span class="gs-ctr-op-w">every cost evaluation · jit, one scan</span></div>

::::{div}
:class: gs-ctr-grp
<span class="gs-ctr-gl">In</span>

:::{div}
:class: gs-ctr-io
{span .gs-ctr-io-nm}`$\vect{x}_0$, $\gvect{\theta}$`<span class="gs-ctr-io-sm"><span class="gs-mono">SWState</span>, <span class="gs-mono">SWParams</span></span><span class="gs-ctr-io-sh gs-mono">3 × (122, 162)</span>{span .gs-ctr-u}`$\mathrm{m}$, $\mathrm{m\ s^{-1}}$`
:::

:::{div}
:class: gs-ctr-io
{span .gs-ctr-io-nm}`$\vect{y}$ <span class="gs-mono">GeoPoints</span>`<span class="gs-ctr-io-sm">positions and hours</span><span class="gs-ctr-io-sh gs-mono">(obs,)</span>{span .gs-ctr-u}`$\mathrm{m}$`
:::
::::

:::{div}
:class: gs-ctr-arr
<span class="gs-ctr-arr-a">↓</span>$\vect{x}_t = f(\vect{x}_{t-1}; \gvect{\theta})$
:::

:::{div}
:class: gs-ctr-arr
<span class="gs-ctr-arr-a">↓</span>$\vect{r} = \vect{y} - \mat{H}\vect{x}_{t_o}$
:::

::::{div}
:class: gs-ctr-grp
<span class="gs-ctr-gl">Out</span>

:::{div}
:class: gs-ctr-io
<span class="gs-ctr-io-nm">forecast <span class="gs-mono">SWState</span></span><span class="gs-ctr-io-sm">leaves gain a time axis</span><span class="gs-ctr-io-sh gs-mono">(240, 122, 162)</span>{span .gs-ctr-u}`$\mathrm{m}$, $\mathrm{m\ s^{-1}}$`
:::

:::{div}
:class: gs-ctr-io
{span .gs-ctr-io-nm}`$\mat{H}\vect{x}$, $\vect{r}$`<span class="gs-ctr-io-sm">on the observations' dims; invalid outside the box and next to land</span><span class="gs-ctr-io-sh gs-mono">(obs,)</span>{span .gs-ctr-u}`$\mathrm{m}$`
:::
::::

:::{div}
:class: gs-ctr-foot
$t_o$ is observation $o$'s hour. The frames step (trim ghosts, flip rows, attach the transform) is user code today; `geoarray.from_cfield` is the recommended helper.
:::
:::::

(bg-carrier-trees-s5)=
### 7.5 The window on disk: one `DataTree`

```{code-block} python
:caption: The whole window written as one DataTree, one node per ingredient, each in its own geometry.
:label: code-carrier-trees-datatree
# today (xarray)
# one node per ingredient, each in its own geometry
# → DataTree, the layout of section 4
tree = xr.DataTree.from_dict({
    "/background": glorys,
    "/bathymetry": gebco.to_xarray().to_dataset(name="elevation"),
    "/model/params": params_dataset,
    "/model/initial": sesmax_core.io.state_to_dataset(x_initial),
    "/model/forecast": sesmax_core.io.snapshots_to_dataset(forecast, frame_times),
    "/model/analysis": sesmax_core.io.snapshots_to_dataset(analysis, frame_times),
    "/obs/nadir": nadir_dataset,
    "/obs/swot": swot_dataset,
})

# today (xarray)
tree.to_zarr(window_store)
```

Three pieces are missing today. The model nodes come out on (y, x) with no coordinates, so their children inherit no grid and a reader cannot place $u$ (writing each field through `CField.to_xarray` would fix it). `params_dataset` and the obs datasets with `hx` and `innovation` are written by hand; a `states_to_datatree` would build the model half.

The same split holds beyond one window. A coupled run keeps one module per component inside the trace (ocean 120 × 160, atmosphere 60 × 80) and a node per component on disk. An evaluation across resolutions opens the window tree beside an L4 product; xrops runs node by node, and the comparison itself is an explicit regrid that writes a new node.

(bg-carrier-trees-numbers)=
## 8 · Numbers for the window

:::{table} Sizes in the window, container by container.
:label: tbl-carrier-trees-numbers
| Container | Quantity | Value | Unit |
|---|---|---:|---|
| pytree | leaves of `SWState` + `SWParams` | 6 | — |
| vector | today, with ghosts | 59 292 | entries |
| vector | interior only | 57 600 | entries |
| vector | 32-member ensemble, float32, interior | 7.37 | MB |
| `Dataset` | forecast, 3 × 240 × 122 × 162 float32 | 56.9 | MB |
| `DataTree` | bathymetry node, int16, as read | 138 | MB |
| `DataTree` | model grid coordinates held once | 4 | 1-D arrays |
| run | stability margin, 57 s / 45 s | 1.27 | — |
:::

(bg-carrier-trees-rules)=
## 9 · Rules and open questions

**Proposed rules** (none decided yet):

1. Only pytrees enter a trace. A `Dataset` or `DataTree` is converted at the boundary.
2. One geometry is one `Dataset`; a window of several is a `DataTree` with one node per ingredient.
3. Each ingredient keeps the geometry it arrived in, on disk. The tree never regrids.
4. Regrid while it is still a `GeoArray`, then wrap as a `CField` on the model grid.
5. $\mat{H}\vect{x}$ and the innovation live in the observation's node, on its dims.
6. Members, layers and time are dims, never nodes or separate variables.
7. A state on disk records its positions as xgcm dims, through `CField.to_xarray`, not only as a `cfield_loc` attr.
8. A DA vector holds the interior only (`gridax.interior` per field); the way back is `gridax.embed` and a ghost fill from the BCs.

**Open questions**, each with a recommendation:

:::{table} The open questions and the recommended answer to each.
:label: tbl-carrier-trees-open
| Question | Recommended |
|---|---|
| Who turns a T-point `CField` into a `GeoArray` for $\mat{H}\vect{x}$? | `geoarray.from_cfield(f, grid)` for regular grids, duck-typed like `to_geoswath`; the `to_geoswath` path also needs `interp_at` to read a `GeoSwath` |
| Where does `states_to_datatree` live? | sesmax-core `io`, beside the `State` ↔ `Dataset` pair |
| Parameters on disk? | a `params` node: fields as variables, scalars as attrs |
| How does an ensemble name its axis? | an explicit `member` dim at rest |
| `Dataset` and `DataTree` adapters in pipekit? | no: leave PK-P5, xrops owns them |
:::

:::{admonition} Sources and status
:class: dropdown
From the artifact "Carrier trees: pytree, Dataset and DataTree" (updated 1 December 2026), which explains the design doc "Advanced carriers: pytree, Dataset and DataTree" (2026-11-21). Its facts cite sesmax#138 (23 Nov 2026), gridax#522 and gridax#569. The artifact read its names in sesmax-core `io` at `9a2fc25` and gridax at `92415e7` (`_src/fields/`, contracts 1 and 3 of `AGENTS.md`); they were not checked again against the pins for this page. `today` and `proposed` follow the design doc's markers. The [carrier arrays](#bg-carrier-arrays) page covers each single carrier. The window's numbers are illustrative but consistent with the [roles](#bg-execution-roles) and carrier-arrays pages; $H = 4000$ m in the stability check is a representative open-ocean depth. The page has no notebook behind it.
:::
