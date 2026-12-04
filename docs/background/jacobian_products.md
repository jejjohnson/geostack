---
title: "Which side of the Jacobian do you multiply on: JVP, VJP or the adjoint?"
subtitle: "GeoStack · background · numerical methods · derivative products"
short_title: "Jacobian products"
description: "Every derivative tool in JAX, from jvp to grad to the adjoint, is a product with one matrix, the Jacobian of the forward model. One EMIT overpass of a 2.0 kg s⁻¹ methane source, inverted from an L2 enhancement map to an L4 source map, carries every section: the forward model, the Jacobian, the JVP, the VJP, the gradient by the adjoint method, and the Hessian-vector product."
label: bg-jacobian-products
date: "2026-12-04"
keywords: [Jacobian, JVP, VJP, adjoint, tangent linear model, adjoint model, Hessian-vector product, automatic differentiation, methane, source inversion, JAX]
---

+++ {"part": "abstract"}

An EMIT overpass shows a methane enhancement map; we want the emission field that made it. Every derivative tool in JAX, from `jvp` to `grad` to the adjoint, is a product with one matrix, the Jacobian of the transport model. They differ only in which side you multiply on, and what that costs. The page expands two chapters of the [numerical-methods lens](#lens-numerical-methods): [1 · Calculus, autodiff, changes of variables](#lens-numerical-methods-ch-01), where JVP and VJP apply the Jacobian without forming it, and [26 · Adjoints, calculus of variations](#lens-numerical-methods-ch-26), where the gradient costs one backward run.

+++

:::{important} TL;DR: which side of the Jacobian you multiply on
- **The Jacobian $\mat{J}_h$** is the object, $D_y \times D_x$. Here it is 3 900 × 4 096 and takes 3.7 s to build. One product with it takes 0.6 ms. You almost never build it.
- **A JVP** pushes an input direction forward, $\delta\vect{y} = \mat{J}_h \delta\vect{x}$: one forward run, whatever $D_y$ is. In data assimilation this is the *tangent linear model*.
- **A VJP** pulls an output weighting back, $\vect{x}^\dagger = \mat{J}_h^\top \vect{y}^\dagger$: one backward run, whatever $D_x$ is, but the forward trajectory must be stored. In data assimilation this is the *adjoint model*.
- **The gradient** of a scalar cost is one VJP with a specific seed. The **adjoint method** is that VJP run backward through the time steps of the model; `jax.grad` through `lax.scan` is exactly the discrete adjoint.
- **An HVP** is a JVP of the gradient: curvature along one direction for about two gradients' cost. Conjugate gradients on HVPs give the posterior mean and its uncertainty: $\hat{Q} = 2.09 \pm 0.26\ \mathrm{kg\ s^{-1}}$ against a true 2.0.
- **The tests**: tangents carry the input's unit, cotangents its inverse, so $\langle \mat{J}_h \delta\vect{x}, \vect{y}^\dagger \rangle = \langle \delta\vect{x}, \mat{J}_h^\top \vect{y}^\dagger \rangle$ is dimensionless and must hold to rounding (here 4 × 10⁻¹⁶).
:::

(bg-jacobian-products-operators)=
## Every derivative is an operator

Each box is one computation with a fixed signature. Read down: each box comes from the one above by a single move, named in the line between them. The shape and unit of every row are the lesson; watch where units flip to their inverse.

**$h$ · Forward model: emissions to enhancement map**

$$ \rEst{\mat{F}}(\rExt{U}) = \mat{I} - \frac{\rExt{U} \rCon{\Delta t}}{\rCon{\Delta s}} \rCon{\mat{D}_1} + \frac{\rCon{K_h} \rCon{\Delta t}}{\rCon{\Delta s}^2} \rCon{\mat{L}} $$

$$ \rEst{\vect{c}_0} = \vect{0} $$

$$ \rEst{\vect{c}_t} = \rEst{\mat{F}}(\rExt{U}) \rEst{\vect{c}_{t-1}} + \frac{\rCon{\Delta t}}{\rCon{w}} \rIn{\vect{x}} $$

$$ \rOut{\hat{\vect{y}}} = \rCon{\mat{P}} \rEst{\vect{c}_T} $$

| Role | Symbol | Name | Shape | Unit | Note |
|---|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\vect{x}}$ | emission rate per cell | `(cell,)` | kg s⁻¹ | |
| <span class="gs-role gs-role-ext">External input</span> | $\rExt{U}$ | 10 m wind | `()` | m s⁻¹ | |
| <span class="gs-role gs-role-par">Parameter</span> | none | | — | | nothing is fitted |
| <span class="gs-role gs-role-con">Constant</span> | $\rCon{\mat{D}_1}$, $\rCon{\mat{L}}$ | upwind difference, Laplacian | `(cell, cell)` | — | stencils |
| | $\rCon{\Delta t}$, $\rCon{\Delta s}$, $\rCon{w}$ | time step, cell size, cell area | `()` | s, m, m² | |
| | $\rCon{K_h}$ | eddy diffusivity | `()` | m² s⁻¹ | |
| | $\rCon{\mat{P}}$ | observation step | `(pixel, cell)` | ppm·m (kg m⁻²)⁻¹ | |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{\mat{F}(U)}$ | one transport step | `(cell, cell)` | — | eq. 1 |
| | $\rEst{\vect{c}_{0:T}}$ | column trajectory | `(step, cell)` | kg m⁻² | eq. 2–3 |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\hat{\vect{y}}}$ | predicted enhancement | `(pixel,)` | ppm·m | eq. 4 |

*To the next box: differentiate with respect to $\vect{x}$, wind held fixed.*

**$\mat{J}$ · Jacobian: the object**

$$ \rOut{\mat{J}_h} = \frac{\partial h}{\partial \rIn{\vect{x}}} = \frac{\rCon{\Delta t}}{\rCon{w}} \rCon{\mat{P}} \sum_{t} \rEst{\mat{F}}(\rExt{U})^{T-t} $$

The sum runs over the steps $t = 1, \ldots, T$.

| Role | Symbol | Name | Shape | Unit | Note |
|---|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\vect{x}}$ | emission rate per cell | `(cell,)` | kg s⁻¹ | linearisation point |
| <span class="gs-role gs-role-ext">External input</span> | $\rExt{U}$ | 10 m wind | `()` | m s⁻¹ | |
| <span class="gs-role gs-role-con">Constant</span> | $\rCon{\mat{P}}$, $\rCon{\Delta t}$, $\rCon{w}$ | | … | | as in box $h$ |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{\mat{F}(U)}$ | one transport step | `(cell, cell)` | — | box $h$, eq. 1 |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\mat{J}_h}$ | Jacobian of $h$ | `(pixel, cell)` | ppm·m (kg s⁻¹)⁻¹ | eq. 1 |

*To the next box: multiply on the right by a tangent $\delta\vect{x}$.*

**JVP · Push a tangent forward (tangent linear model)**

$$ \rEst{\delta\vect{c}_0} = \vect{0} $$

$$ \rEst{\delta\vect{c}_t} = \rCon{\mat{F}(U)} \rEst{\delta\vect{c}_{t-1}} + \frac{\rCon{\Delta t}}{\rCon{w}} \rIn{\delta\vect{x}} $$

$$ \rOut{\delta\vect{y}} = \rCon{\mat{P}} \rEst{\delta\vect{c}_T} = \mat{J}_h \rIn{\delta\vect{x}} $$

| Role | Symbol | Name | Shape | Unit | Note |
|---|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\vect{x}}$ | emission rate per cell | `(cell,)` | kg s⁻¹ | linearisation point |
| | $\rIn{\delta\vect{x}}$ | tangent | `(cell,)` | kg s⁻¹ | |
| <span class="gs-role gs-role-ext">External input</span> | $\rExt{U}$ | 10 m wind | `()` | m s⁻¹ | |
| <span class="gs-role gs-role-con">Constant</span> | $\rCon{\mat{F}(U)}$, $\rCon{\mat{P}}$, $\rCon{\Delta t}$, $\rCon{w}$ | | … | | as in box $h$ |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{\delta\vect{c}_t}$ | tangent columns | `(cell,)` | kg m⁻² | eq. 1–2, not stored |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\delta\vect{y}}$ | tangent of the map | `(pixel,)` | ppm·m | eq. 3 |

*To the next box: transpose, and multiply on the left by a cotangent $\vect{y}^\dagger$.*

**VJP · Pull a cotangent back (adjoint model)**

$$ \rEst{\vect{c}^\dagger_T} = \rCon{\mat{P}}^\top \rIn{\vect{y}^\dagger} $$

$$ \rEst{\vect{c}^\dagger_{t-1}} = \rCon{\mat{F}(U)}^\top \rEst{\vect{c}^\dagger_t} $$

$$ \rOut{\vect{x}^\dagger} = \frac{\rCon{\Delta t}}{\rCon{w}} \sum_{t} \rEst{\vect{c}^\dagger_t} = \mat{J}_h^\top \rIn{\vect{y}^\dagger} $$

The sum runs over $t = 1, \ldots, T$.

| Role | Symbol | Name | Shape | Unit | Note |
|---|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\vect{x}}$ | emission rate per cell | `(cell,)` | kg s⁻¹ | forward sweep stores $\vect{c}_{0:T-1}$ |
| | $\rIn{\vect{y}^\dagger}$ | cotangent | `(pixel,)` | (ppm·m)⁻¹ | |
| <span class="gs-role gs-role-ext">External input</span> | $\rExt{U}$ | 10 m wind | `()` | m s⁻¹ | |
| <span class="gs-role gs-role-con">Constant</span> | $\rCon{\mat{F}(U)}$, $\rCon{\mat{P}}$, $\rCon{\Delta t}$, $\rCon{w}$ | | … | | as in box $h$ |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{\vect{c}^\dagger_t}$ | adjoint columns | `(cell,)` | (kg m⁻²)⁻¹ | eq. 1–2, backward in $t$ |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\vect{x}^\dagger}$ | pull-back onto emissions | `(cell,)` | (kg s⁻¹)⁻¹ | eq. 3 |

*To the next box: seed $\vect{y}^\dagger$ with $\partial \mathcal{J} / \partial \hat{\vect{y}}$.*

**$\nabla$ · Gradient of the cost (the adjoint method)**

$$ \rEst{\hat{\vect{y}}} = h(\rIn{\vect{x}}; \rExt{U}) $$

$$ \rEst{\vect{y}^\dagger} = -\rCon{\gmat{\Sigma}_\varepsilon}^{-1} (\rIn{\vect{y}} - \rEst{\hat{\vect{y}}}) $$

$$ \rEst{\vect{x}^\dagger} = \mat{J}_h^\top \rEst{\vect{y}^\dagger} $$

$$ \rOut{\nabla_{\vect{x}} \mathcal{J}} = \rEst{\vect{x}^\dagger} + \rCon{\gmat{\Sigma}_x}^{-1} (\rIn{\vect{x}} - \rCon{\gvect{\mu}_x}) $$

| Role | Symbol | Name | Shape | Unit | Note |
|---|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\vect{x}}$ | emission rate per cell | `(cell,)` | kg s⁻¹ | |
| | $\rIn{\vect{y}}$ | observed enhancement | `(pixel,)` | ppm·m | |
| <span class="gs-role gs-role-ext">External input</span> | $\rExt{U}$ | 10 m wind | `()` | m s⁻¹ | |
| <span class="gs-role gs-role-par">Parameter</span> | none | | — | | prior and noise are fixed |
| <span class="gs-role gs-role-con">Constant</span> | $\rCon{\gmat{\Sigma}_\varepsilon}$ | observation-error covariance | `(pixel, pixel)` | (ppm·m)² | |
| | $\rCon{\gmat{\Sigma}_x}$ | prior covariance | `(cell, cell)` | (kg s⁻¹)² | |
| | $\rCon{\gvect{\mu}_x}$ | prior mean | `(cell,)` | kg s⁻¹ | |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{\hat{\vect{y}}}$ | predicted enhancement | `(pixel,)` | ppm·m | eq. 1, box $h$ |
| | $\rEst{\vect{y}^\dagger}$ | cotangent | `(pixel,)` | (ppm·m)⁻¹ | eq. 2, the seed |
| | $\rEst{\vect{x}^\dagger}$ | pull-back onto emissions | `(cell,)` | (kg s⁻¹)⁻¹ | eq. 3, box VJP; $\mat{J}_h$ applied, never formed |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\nabla_{\vect{x}} \mathcal{J}}$ | gradient of the cost | `(cell,)` | (kg s⁻¹)⁻¹ | eq. 4 |

*To the next box: differentiate the gradient along a direction $\delta\vect{x}$.*

**HVP · Curvature along a direction**

$$ \rEst{\delta\vect{y}} = \mat{J}_h \rIn{\delta\vect{x}} $$

$$ \rEst{\vect{y}^\dagger} = \rCon{\gmat{\Sigma}_\varepsilon}^{-1} \rEst{\delta\vect{y}} $$

$$ \rEst{\vect{x}^\dagger} = \mat{J}_h^\top \rEst{\vect{y}^\dagger} $$

$$ \rOut{\nabla^2_{\vect{x}} \mathcal{J} \delta\vect{x}} = \rEst{\vect{x}^\dagger} + \rCon{\gmat{\Sigma}_x}^{-1} \rIn{\delta\vect{x}} $$

| Role | Symbol | Name | Shape | Unit | Note |
|---|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\vect{x}}$, $\rIn{\delta\vect{x}}$ | linearisation point, direction | `(cell,)`, `(cell,)` | kg s⁻¹ | |
| <span class="gs-role gs-role-ext">External input</span> | $\rExt{U}$ | 10 m wind | `()` | m s⁻¹ | |
| <span class="gs-role gs-role-con">Constant</span> | $\rCon{\gmat{\Sigma}_\varepsilon}$, $\rCon{\gmat{\Sigma}_x}$ | | … | | as in box $\nabla$ |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{\delta\vect{y}}$ | tangent of the map | `(pixel,)` | ppm·m | eq. 1, one JVP |
| | $\rEst{\vect{y}^\dagger}$ | cotangent | `(pixel,)` | (ppm·m)⁻¹ | eq. 2 |
| | $\rEst{\vect{x}^\dagger}$ | pull-back onto emissions | `(cell,)` | (kg s⁻¹)⁻¹ | eq. 3, one VJP |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\nabla^2_{\vect{x}} \mathcal{J} \delta\vect{x}}$ | Hessian-vector product | `(cell,)` | (kg s⁻¹)⁻¹ | eq. 4 |

(bg-jacobian-products-kinds)=
## The kinds on this page

:::{table} The kinds of object on this page, with their dimensions.
:label: tbl-jacobian-products-kinds
| Kind | Dimensions | Here |
|---|---|---|
| scalar | `()` | wind $U$, cost $\mathcal{J}$, total rate $Q$ |
| field | `(cell,)` = `(row, col)` | emissions $\vect{x}$, columns $\vect{c}_t$, their tangents and cotangents |
| trajectory | `(step, cell)` | $\vect{c}_{0:T}$, what a VJP stores |
| vector | `(pixel,)` | clear-sky observations $\vect{y}$, $\hat{\vect{y}}$, $\delta\vect{y}$, $\vect{y}^\dagger$ |
| matrix / operator | `(pixel, cell)`, `(cell, cell)` | $\mat{J}_h$, $\mat{F}(U)$, $\mat{P}$, covariances |
:::

(bg-jacobian-products-problem)=
## The problem: where did this methane come from?

The [retrieval example](#bg-cycle-retrieval) ended with an L2 product: an enhancement map $\hat{\gvect{\alpha}}$ in ppm·m from the matched filter, one value per 60 m EMIT pixel. A mass-balance estimate, as in the [quantification example](#bg-cycle-quantification), gives one number for the whole plume. A source map asks for more: an emission rate in every grid cell, chosen so that wind and diffusion carry it into the map we see. That is an inverse problem, and every way of solving it runs on derivatives of a transport model.

The data are one enhancement map at the overpass time, with a block of cloud masked out. The unknown is an emission field $\vect{x}$ on the same grid. The model releases $\vect{x}$ every time step for 15 minutes, advects it with the 10 m wind and diffuses it. The truth used to make the synthetic map is one facility emitting 2.0 kg s⁻¹, the rate the [quantification example](#bg-cycle-quantification) found. The grid, noise and wind are real-scale; the scene is synthetic so that every number can be checked. It is a different synthetic scene from the one on the two plume pages, which share only the 60 m pixel, the 750 ppm·m threshold, $\kappa$ and the 2.0 kg s⁻¹ rate with it, so its plume, noise and mass numbers differ from theirs.

::::{admonition} Running example: a 2.0 kg s⁻¹ facility under one EMIT overpass
:class: seealso
One scene, one source, used in every section to the end. The numbers are illustrative values from the source explainer's own run; the code on this page is pseudocode for how each one is computed.

:::{table} The running example's quantities.
:label: tbl-jacobian-products-running-example
| Quantity | Symbol | Role | Value | Unit |
|---|---|---|---|---|
| Grid, cell size | $64 \times 64$, $\Delta s$ | size | 60 | m |
| Cell area (quadrature weight) | $w = w_n = \Delta s^2$ | const | 3 600 | m² |
| Unknowns: emission cells | $D_x = N_{\Omega_x}$ | size | 4 096 | — |
| Observations: clear pixels | $D_y = N_{\Omega_y}$ | size | 3 900 | — |
| Time step, number of steps | $\Delta t$, $T$ | size | 10, 90 | s, — |
| 10 m wind, along $s_1$ | $U$ | u | 3.0 | m s⁻¹ |
| Eddy diffusivity | $K_h$ | const | 5 | m² s⁻¹ |
| Mass per unit enhancement | $\kappa$ | const | 6.77 × 10⁻⁷ | kg m⁻² (ppm·m)⁻¹ |
| Observation noise | $\sigma_\varepsilon$ | const | 250 | ppm·m |
| Prior: mean, standard deviation per cell | $\mu_{x,n}$, $\sigma_x$ | const | 0, 0.5 | kg s⁻¹ |
| True source, cell (32, 8) | $Q = \vect{1}^\top \vect{x}$ | truth | 2.0 | kg s⁻¹ |
| Peak enhancement at overpass | $\max \gvect{\alpha}$ | out | 15 530 | ppm·m |
:::

Courant number $U \Delta t / \Delta s = 0.5$ and diffusion number $K_h \Delta t / \Delta s^2 = 0.014$, so the explicit scheme is stable. In 15 minutes the plume front travels 2.7 km, inside the 3.84 km domain.
::::

$n$ indexes grid cells $\vect{s}_n \in \Omega_x$, $n = 1, \ldots, D_x$; $m$ indexes clear pixels in $\Omega_y$, $m = 1, \ldots, D_y$; $t = 1, \ldots, T$ indexes model steps. Coordinates are $\vect{s} = (s_1, s_2)$, with the wind along $s_1$. A tangent (a small change of an input) is marked $\delta$; a cotangent (a weighting on an output, also called an adjoint variable) is marked $\dagger$.

:::{table} Notation.
:label: tbl-jacobian-products-notation
| Symbol | Role | Shape | Unit |
|---|---|---|---|
| $\vect{x}$ | in · emission rate per cell, the unknown | $\mathbb{R}^{D_x}$ `(cell,)` | kg s⁻¹ |
| $\vect{y}$, $\hat{\vect{y}}$ | observation · enhancement $\hat{\gvect{\alpha}}$ at clear pixels; model prediction | $\mathbb{R}^{D_y}$ `(pixel,)` | ppm·m |
| $U$ | u · 10 m wind speed, given | $\mathbb{R}$ | m s⁻¹ |
| $\vect{c}_t$ | est · $\mathrm{CH_4}$ column mass enhancement at step $t$ | $\mathbb{R}^{D_x}$ `(cell,)` | kg m⁻² |
| $\mat{D}_1$, $\mat{L}$ | const · upwind difference along $s_1$; five-point Laplacian stencil; zero inflow | $\mathbb{R}^{D_x \times D_x}$ | — |
| $\mat{F}(U)$ | est · one transport step, linear in $\vect{c}$, depends on $U$ | $\mathbb{R}^{D_x \times D_x}$ | — |
| $\mat{P}$ | const · keep clear pixels and divide by $\kappa$ | $\mathbb{R}^{D_y \times D_x}$ | ppm·m (kg m⁻²)⁻¹ |
| $h$ | forward model $\vect{x} \mapsto \hat{\vect{y}}$, box $h$ | $\mathbb{R}^{D_x} \to \mathbb{R}^{D_y}$ | kg s⁻¹ → ppm·m |
| $\mat{J}_h$ | Jacobian of $h$ with respect to $\vect{x}$ | $\mathbb{R}^{D_y \times D_x}$ | ppm·m (kg s⁻¹)⁻¹ |
| $\delta\vect{x}$, $\delta\vect{y}$, $\delta\vect{c}_t$ | tangents: input direction and its images | shapes of $\vect{x}$, $\vect{y}$, $\vect{c}_t$ | units of $\vect{x}$, $\vect{y}$, $\vect{c}$ |
| $\vect{y}^\dagger$, $\vect{c}^\dagger_t$, $\vect{x}^\dagger$ | cotangents: output weighting and its pull-backs | shapes of $\vect{y}$, $\vect{c}_t$, $\vect{x}$ | inverse units |
| $\gmat{\Sigma}_\varepsilon = \sigma_\varepsilon^2 \mat{I}$ | const · observation-error covariance | $\mathbb{R}^{D_y \times D_y}$ | (ppm·m)² |
| $\gvect{\mu}_x$, $\gmat{\Sigma}_x = \sigma_x^2 \mat{I}$ | const · prior mean and covariance of $\vect{x}$ | $\mathbb{R}^{D_x}$, $\mathbb{R}^{D_x \times D_x}$ | kg s⁻¹, (kg s⁻¹)² |
| $\mathcal{J}$ | cost: negative log posterior of $\vect{x}$ | $\mathbb{R}$ | — |
| $\kappa$ | const · kg m⁻² per ppm·m, from $p_s = 101\ 325$ Pa, $T_s = 288$ K | $\mathbb{R}_{>0}$ | kg m⁻² (ppm·m)⁻¹ |
:::

(bg-jacobian-products-forward)=
## Step 0 · The forward model is a loop of one linear step

Each step moves the column field $\vect{c}_{t-1}$ half a cell downwind, smooths it slightly, and adds this step's emissions $\frac{\Delta t}{w} \vect{x}$. After $T = 90$ steps the observation operator keeps the clear pixels and converts kg m⁻² to ppm·m. The model is linear in $\vect{x}$ for a fixed wind, and nonlinear in the wind, because $U$ enters every one of the 90 steps.

:::{admonition} Concept: a forward model is a composition, so its derivative is a product
:class: tip
Write the model as $T + 1$ maps applied in turn:

$$ h = h_\text{obs} \circ f_T \circ \ldots \circ f_1 $$ (eq-jacobian-products-composition)

where each $f_t: \mathbb{R}^{D_x} \to \mathbb{R}^{D_x}$ is one transport step, $\vect{c}_t = f_t(\vect{c}_{t-1}, \vect{x}; U)$, from kg m⁻² to kg m⁻²; $h_\text{obs}: \mathbb{R}^{D_x} \to \mathbb{R}^{D_y}$ is the observation step, $\hat{\vect{y}} = \mat{P} \vect{c}_T$, from kg m⁻² to ppm·m; and $\mat{F} \in \mathbb{R}^{D_x \times D_x}$, dimensionless, is the Jacobian of $f_t$ with respect to $\vect{c}_{t-1}$, the same every step here. The chain rule turns the derivative of the composition into a product of the step Jacobians, $\mat{P} \mat{F} \mat{F} \ldots$. Every derivative tool below decides only one thing: which end of that product to start multiplying from.
:::

:::{admonition} Units check: emissions in, ppm·m out, mass conserved
:class: note
| Expression | Reading |
|---|---|
| $\frac{\Delta t}{w} \vect{x}$ | $\mathrm{s} \cdot \mathrm{m^{-2}} \cdot \mathrm{kg\ s^{-1}} = \mathrm{kg\ m^{-2}}$, added each step |
| $\mat{F}(U) \vect{c}_{t-1}$ | $\frac{U \Delta t}{\Delta s}$ and $\frac{K_h \Delta t}{\Delta s^2}$ are dimensionless → kg m⁻² |
| $\hat{\vect{y}} = \mat{P} \vect{c}_T$ | $\mathrm{kg\ m^{-2}} / (\mathrm{kg\ m^{-2}\ (ppm\ m)^{-1}}) = \mathrm{ppm\ m}$ → peak 15 530 ppm·m |
| $w \sum_n c_{T,n}$ | $\mathrm{m^2} \cdot \mathrm{kg\ m^{-2}} = \mathrm{kg}$ → 1 799 kg |
| $Q T \Delta t = 2.0 \cdot 90 \cdot 10$ | ✓ 1 800 kg; 0.9 kg left through the open boundary |
:::

```{code-block} python
:caption: The forward model: one linear transport step, scanned over the T = 90 steps, then the observation step.
:label: code-jacobian-products-forward
# Shapes: D_x = 4,096 cells (row, col = 64 × 64); D_y = 3,900 clear pixels; T = 90 steps
# Units:  [x] = kg s⁻¹ per cell;  [c] = kg m⁻²;  [α] = ppm·m
# Setup:  the upper-case constants are the running-example table's; clear holds the
#         D_y flat indices of the pixels outside the cloud block; y_obs is the observed
#         map (D_y,) and mu_x the prior mean (D_x,)

# user
# shift by k cells along an axis; the k cells that enter are zero (clean-air inflow)
def shift(c, k, axis):
    rolled = jnp.roll(c, k, axis)                    # (row, col) → (row, col)  [c]
    index = jnp.arange(c.shape[axis])
    inflow = index < k if k > 0 else index >= c.shape[axis] + k
    return jnp.where(jnp.expand_dims(inflow, 1 - axis), 0.0, rolled)

# user
# F(U) c + (Δt/w) x,  with F(U) = I − (UΔt/Δs) D₁ + (K_h Δt/Δs²) L
def step(c, x, wind):
    # D₁ c: upwind difference along s₁, zero (clean-air) inflow
    upwind = c - shift(c, 1, 1)                     # (row, col) → (row, col)  [c]
    # L c: five-point Laplacian stencil
    laplacian = (shift(c, 1, 0) + shift(c, -1, 0)   # (row, col) → (row, col)  [c]
                 + shift(c, 1, 1) + shift(c, -1, 1) - 4 * c)
    # c_t = c_{t−1} − (UΔt/Δs) D₁c + (K_hΔt/Δs²) Lc + (Δt/w) x
    return (c - (wind * DT / DS) * upwind            # → (row, col)            [c]
            + (DIFFUSIVITY * DT / DS**2) * laplacian
            + (DT / PIXEL_AREA) * x)

# user
def forward(x, wind=WIND):
    x_grid = x.reshape(N_ROW, N_COL)                 # (D_x,) → (row, col)      [x]
    # today (jax 0.12)
    # c_t = F(U) c_{t−1} + (Δt/w) x,  t = 1 … T,  c_0 = 0
    c_final, _ = jax.lax.scan(                       # → (row, col)            [c]
        lambda c, _: (step(c, x_grid, wind), None),
        jnp.zeros((N_ROW, N_COL)), None, length=N_STEP,
    )
    # ŷ = P c_T: clear pixels, divided by κ
    return (c_final / KAPPA).reshape(-1)[clear]      # → (D_y,)               [α]
```

:::{admonition} Running example: forward model
:class: seealso
One run takes 0.58 ms on a laptop-class CPU. At the overpass the facility cell shows 15 530 ppm·m, 204 pixels exceed the 750 ppm·m detection threshold, and the domain holds 1 799 kg of the 1 800 kg released.
:::

(bg-jacobian-products-jacobian)=
## Step 1 · The Jacobian is the object, not the computation

Entry $[\mat{J}_h]_{mn}$ answers one question: if cell $n$ emitted 1 kg s⁻¹ more, how many ppm·m more would pixel $m$ show at the overpass? Column $n$ is the footprint of cell $n$ on the map. Row $m$ is the set of cells that could have reached pixel $m$. For this model the Jacobian has a closed form, and it does not depend on $\vect{x}$, because $h$ is linear in $\vect{x}$. It depends on the wind.

:::{admonition} Concept: columns cost one JVP each, rows one VJP each
:class: tip
Multiplying $\mat{J}_h$ by the unit vector $\vect{e}_n$ on the right reads column $n$; multiplying by $\vect{e}_m^\top$ on the left reads row $m$. So the full matrix costs $D_x$ JVPs (`jacfwd`) or $D_y$ VJPs (`jacrev`), whichever is smaller. The question you actually want answered almost never needs every entry. It needs one product.

$$ \mat{J}_h \vect{e}_n = [\mat{J}_h]_{:,n} $$ (eq-jacobian-products-column)

$$ \vect{e}_m^\top \mat{J}_h = [\mat{J}_h]_{m,:} $$ (eq-jacobian-products-row)

where $\vect{e}_n \in \mathbb{R}^{D_x}$ is the unit vector selecting cell $n$ and $\vect{e}_m \in \mathbb{R}^{D_y}$ the unit vector selecting pixel $m$, both dimensionless.
:::

:::{table} The cheapest route to each derivative quantity, in passes of the model.
:label: tbl-jacobian-products-routes
| What you need | Shape | Cheapest route | Passes |
|---|---|---|--:|
| Footprint of one facility | `(pixel,)` | one JVP with $\vect{e}_n$ | 1 |
| Sensitivity of the map to the wind | `(pixel,)` | one JVP in $U$ | 1 |
| Cells that could reach one pixel | `(cell,)` | one VJP with $\vect{e}_m$ | 1 |
| Gradient of the scalar cost | `(cell,)` | one VJP | 1 |
| Curvature along one direction | `(cell,)` | one JVP and one VJP | 2 |
| The whole Jacobian | `(pixel, cell)` | $\min(D_x, D_y)$ products | 3 900 |
:::

:::{admonition} Units check: a column of the Jacobian is seconds of emission
:class: note
| Expression | Reading |
|---|---|
| $[\mat{J}_h]_{mn}$ | ppm·m per kg s⁻¹ → footprint peak 7 765 |
| $\kappa w \sum_n [\mat{J}_h \vect{e}_n]$ over all cells | $\mathrm{kg\ m^{-2}\ (ppm\ m)^{-1}} \cdot \mathrm{m^2} \cdot \mathrm{ppm\ m\ (kg\ s^{-1})^{-1}} = \mathrm{s}$ → 899.6 s |
| $T \Delta t$ | ✓ 900 s: the map holds 15 minutes of the facility's output |
:::

:::{warning} Watch out
Here $\mat{J}_h$ is 16 million entries and 128 MB in float64, 16 % of them nonzero, and `jax.jacfwd` took 3.7 s against 0.6 ms for one product. A TROPOMI flux inversion over a basin has millions of observations and tens of thousands of unknowns, so the matrix does not fit in memory at all. Build it only when $D_x$ or $D_y$ is small: the matched filter's one-column $\mat{J}_h$, or a retrieval's averaging kernel.
:::

(bg-jacobian-products-jvp)=
## Step 2 · JVP: push an input direction forward

A JVP answers "if I nudge the inputs along $\delta\vect{x}$, how does the output move?" It runs alongside the forward model: every intermediate value $\vect{c}_t$ carries its own tangent $\delta\vect{c}_t$, and both march forward together. Nothing is stored, so memory is about twice a forward run, and the cost is about one forward run no matter how many outputs there are. Data assimilation calls this recursion the tangent linear model.

:::{admonition} Concept: the JVP is the directional derivative
:class: tip
It is the derivative of the whole output along one input direction, computed without forming $\mat{J}_h$:

$$ \delta\vect{y} = \mat{J}_h \delta\vect{x} = \lim_{\epsilon \to 0} \frac{h(\vect{x} + \epsilon \delta\vect{x}) - h(\vect{x})}{\epsilon} $$ (eq-jacobian-products-jvp)

where $\delta\vect{x} \in \mathbb{R}^{D_x}$ is the tangent, a direction in emission space in kg s⁻¹; $\delta\vect{y} \in \mathbb{R}^{D_y}$ its image, how the map changes, in ppm·m; and $\epsilon \in \mathbb{R}$ the dimensionless step length of the limit.

Through the time loop it becomes the tangent linear recursion of box JVP. Because our step is linear in $\vect{c}$, the tangent model is the forward model itself with $\delta\vect{x}$ in place of $\vect{x}$. The JVP with respect to the wind is not: it differentiates the stencil weights, which change every step.
:::

**Use · `jax.jvp(forward, (x,), (dx,))`**, one call per input direction.

$$ \rEst{\delta\vect{c}_0} = \vect{0} $$

$$ \rEst{\delta\vect{c}_t} = \rCon{\mat{F}(U)} \rEst{\delta\vect{c}_{t-1}} + \frac{\rCon{\Delta t}}{\rCon{w}} \rIn{\delta\vect{x}} $$

$$ \rOut{\delta\vect{y}} = \rCon{\mat{P}} \rEst{\delta\vect{c}_T} $$

| Role | Symbol | Name | Shape | Unit | Note |
|---|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\vect{x}}$ | primal | `(cell,)` | kg s⁻¹ | where to linearise |
| | $\rIn{\delta\vect{x}}$ | tangent | `(cell,)` | kg s⁻¹ | same shape and unit as the primal |
| <span class="gs-role gs-role-ext">External input</span> | $\rExt{U}$ | wind | `()` | m s⁻¹ | closed over: a default argument of `forward` |
| <span class="gs-role gs-role-par">Parameter</span> | none | | — | | nothing is trained |
| <span class="gs-role gs-role-con">Constant</span> | $\rCon{\mat{F}(U)}$, $\rCon{\mat{P}}$, $\rCon{\Delta t}$, $\rCon{w}$ | | … | | baked into the traced function |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{\delta\vect{c}_t}$ | tangent columns | `(cell,)` | kg m⁻² | eq. 1–2, carried with $\vect{c}_t$, then dropped |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\hat{\vect{y}}}$, $\rOut{\delta\vect{y}}$ | primal output, tangent of the map | `(pixel,)`, `(pixel,)` | ppm·m | the primal output and eq. 3, together |

Swap `jax.jvp` for `jax.linearize` to pay for the forward pass once and reuse the linear map for many tangents.

:::{admonition} Units check: a tangent keeps its variable's unit
:class: note
| Expression | Reading |
|---|---|
| $\delta\vect{x} = \vect{e}_n$ | kg s⁻¹: one extra kg s⁻¹ at the facility |
| $\mat{J}_h \delta\vect{x}$ | $\mathrm{ppm\ m\ (kg\ s^{-1})^{-1}} \cdot \mathrm{kg\ s^{-1}} = \mathrm{ppm\ m}$ → peak 7 765 |
| $\partial \hat{\vect{y}} / \partial U \cdot 1$ | $\mathrm{ppm\ m\ (m\ s^{-1})^{-1}} \cdot \mathrm{m\ s^{-1}} = \mathrm{ppm\ m}$ |
| both tangents | ✓ output tangents are in ppm·m, like $\hat{\vect{y}}$ |
:::

```{code-block} python
:caption: Three JVPs: the facility's footprint, a linearised map reused for many tangents, and the map's sensitivity to the wind.
:label: code-jacobian-products-jvp
# Shapes: D_x = 4,096; D_y = 3,900
# Units:  [x] = kg s⁻¹;  [α] = ppm·m;  [U] = m s⁻¹

# δx = e_n: one extra kg s⁻¹ at the facility cell (32, 8)
dx = jnp.zeros_like(x).at[32 * N_COL + 8].set(1.0)   # → (D_x,)           [x]
# today (jax 0.12)
# ŷ = h(x),  δy = J_h δx: one forward pass carrying the tangent
y_hat, dy = jax.jvp(forward, (x,), (dx,))           # → (D_y,), (D_y,)    [α]
# today (jax 0.12)
# δx ↦ J_h δx, linearised once, reused for many tangents
y_hat, jvp_fn = jax.linearize(forward, x)           # → (D_y,), fn (D_x,) → (D_y,)
# today (jax 0.12)
# ∂ŷ/∂U: one scalar input, so one JVP gives the whole column
y_hat, dy_wind = jax.jvp(                           # () → (D_y,)         [α] [U]⁻¹
    lambda u: forward(x, u), (WIND,), (1.0,)
)
```

:::{admonition} Running example: JVP
:class: seealso
The facility's footprint $\mat{J}_h \vect{e}_n$ peaks at 7 765 ppm·m per kg s⁻¹ and holds 899.6 s of emission. The wind JVP runs from −4 894 to +5 005 ppm·m per m s⁻¹: a faster wind thins the plume near the source and pushes mass to the front. One pass each, 0.62 ms.
:::

(bg-jacobian-products-vjp)=
## Step 3 · VJP: pull an output weighting back

A VJP answers the reverse question: "given a weighting $\vect{y}^\dagger$ on the outputs, which inputs matter, and how much?" It runs the chain of step Jacobians from the observation end, transposed, back to the emissions. For that it needs every step's linearisation point, so the forward pass runs first and stores the trajectory. The cost is about one forward run no matter how many inputs there are. Data assimilation calls the backward recursion the adjoint model; machine learning calls it backpropagation.

:::{admonition} Concept: the VJP is the transpose, defined by the pairing
:class: tip
The VJP is the unique map that makes the output pairing and the input pairing agree for every tangent:

$$ (\mat{J}_h \delta\vect{x})^\top \vect{y}^\dagger = \delta\vect{x}^\top (\mat{J}_h^\top \vect{y}^\dagger) $$ (eq-jacobian-products-pairing)

where $\vect{y}^\dagger \in \mathbb{R}^{D_y}$ is the cotangent, a weighting on the map in (ppm·m)⁻¹, and $\vect{x}^\dagger = \mat{J}_h^\top \vect{y}^\dagger \in \mathbb{R}^{D_x}$ its pull-back onto emissions in (kg s⁻¹)⁻¹.

Expanding $\mat{J}_h^\top = \frac{\Delta t}{w} \sum_t (\mat{F}^\top)^{T-t} \mat{P}^\top$ and evaluating right to left gives the backward recursion in box VJP. The cotangent $\vect{c}^\dagger_t \in \mathbb{R}^{D_x}$, the adjoint column at step $t$ in (kg m⁻²)⁻¹, is how much the weighted output would change per kg m⁻² added to the column at step $t$.
:::

**Use · `jax.vjp(forward, x)`**, one forward sweep, then one backward sweep per cotangent.

$$ \rEst{\vect{c}^\dagger_T} = \rCon{\mat{P}}^\top \rIn{\vect{y}^\dagger} $$

$$ \rEst{\vect{c}^\dagger_{t-1}} = \rCon{\mat{F}(U)}^\top \rEst{\vect{c}^\dagger_t} $$

$$ \rOut{\vect{x}^\dagger} = \frac{\rCon{\Delta t}}{\rCon{w}} \sum_{t} \rEst{\vect{c}^\dagger_t} $$

| Role | Symbol | Name | Shape | Unit | Note |
|---|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\vect{x}}$ | primal | `(cell,)` | kg s⁻¹ | forward sweep runs once and keeps the residuals |
| | $\rIn{\vect{y}^\dagger}$ | cotangent | `(pixel,)` | (ppm·m)⁻¹ | passed to the returned `vjp_fn`; same shape as the output |
| <span class="gs-role gs-role-ext">External input</span> | $\rExt{U}$ | wind | `()` | m s⁻¹ | closed over; not differentiated: it is not a primal argument |
| <span class="gs-role gs-role-par">Parameter</span> | none | | — | | nothing is trained |
| <span class="gs-role gs-role-con">Constant</span> | $\rCon{\mat{F}(U)}^\top$, $\rCon{\mat{P}}^\top$, $\rCon{\Delta t}$, $\rCon{w}$ | | … | | transposes are derived by JAX, never written by hand |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{\vect{c}_{0:T-1}}$ | stored trajectory | `(step, cell)` | kg m⁻² | forward sweep; 90 × 4 096 floats here |
| | $\rEst{\vect{c}^\dagger_t}$ | adjoint columns | `(cell,)` | (kg m⁻²)⁻¹ | eq. 1–2, backward in $t$ |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\vect{x}^\dagger} = \mat{J}_h^\top \vect{y}^\dagger$ | pull-back onto emissions | `(cell,)` | (kg s⁻¹)⁻¹ | eq. 3; same shape as the input |

The returned `vjp_fn` can be called many times with different $\vect{y}^\dagger$; the forward sweep is paid once.

:::{admonition} Units check: a cotangent carries the inverse unit
:class: note
| Expression | Reading |
|---|---|
| $\vect{c}^\dagger_T = \mat{P}^\top \vect{y}^\dagger$ | $\mathrm{ppm\ m\ (kg\ m^{-2})^{-1}} \cdot (\mathrm{ppm\ m})^{-1} = (\mathrm{kg\ m^{-2}})^{-1}$ |
| $\mat{F}(U)^\top \vect{c}^\dagger_t$ | dimensionless $\mat{F}$ → (kg m⁻²)⁻¹, every step |
| $\frac{\Delta t}{w} \sum_t \vect{c}^\dagger_t$ | $\mathrm{s\ m^{-2}} \cdot \mathrm{kg^{-1}\ m^2} = \mathrm{s\ kg^{-1}}$ |
| $\vect{x}^\dagger$ | ✓ (kg s⁻¹)⁻¹, the inverse of $\vect{x}$'s unit |
:::

```{code-block} python
:caption: One VJP: the forward sweep runs once, and one backward sweep returns the influence map of one pixel.
:label: code-jacobian-products-vjp
# Shapes: D_x = 4,096; D_y = 3,900; T = 90
# Units:  [x] = kg s⁻¹;  [α] = ppm·m

# today (jax 0.12)
# ŷ = h(x); store c_{0:T−1}; return y† ↦ J_hᵀ y†
y_hat, vjp_fn = jax.vjp(forward, x)                  # → (D_y,), fn (D_y,) → (D_x,)
# m: the clear-pixel index of pixel (32, 40)
pixel = jnp.searchsorted(clear, 32 * N_COL + 40)    # → ()
# y† = e_m: unit weight on one pixel
y_adj = jnp.zeros_like(y_hat).at[pixel].set(1.0)     # → (D_y,)          [α]⁻¹
# x† = J_hᵀ y†: one backward pass
(x_adj,) = vjp_fn(y_adj)                             # (D_y,) → (D_x,)   [x]⁻¹
```

(fig-jacobian-products-vjp)=
:::::{div}
:class: gs-figure

::::{div}
:class: gs-jac-chain

:::{div}
:class: gs-jac-node

{span .gs-jac-sym}`$\vect{x}$`<span class="gs-jac-sh">(cell,)</span>{span .gs-jac-un}`$\mathrm{kg\ s^{-1}}$`
:::

:::{div}
:class: gs-jac-arr

{span .gs-jac-lab}`add $\frac{\Delta t}{w} \vect{x}$ every step`
:::

:::{div}
:class: gs-jac-node

{span .gs-jac-sym}`$\vect{c}_0 \to \vect{c}_1 \to \ldots \to \vect{c}_T$`<span class="gs-jac-sh">(step, cell)</span>{span .gs-jac-un}`$\mathrm{kg\ m^{-2}}$`<span class="gs-jac-note">stored</span>
:::

:::{div}
:class: gs-jac-arr

{span .gs-jac-lab}`$\mat{P}$: keep clear pixels, divide by $\kappa$`
:::

:::{div}
:class: gs-jac-node

{span .gs-jac-sym}`$\hat{\vect{y}}$`<span class="gs-jac-sh">(pixel,)</span>{span .gs-jac-un}`$\mathrm{ppm\ m}$`
:::

:::{div}
:class: gs-jac-arr gs-jac-arr-dash

<span class="gs-jac-lab">seed with a cotangent</span>
:::

:::{div}
:class: gs-jac-node gs-jac-adj

{span .gs-jac-sym}`$\vect{y}^\dagger$`<span class="gs-jac-sh">(pixel,)</span>{span .gs-jac-un}`$(\mathrm{ppm\ m})^{-1}$`
:::

:::{div}
:class: gs-jac-arr

{span .gs-jac-lab}`$\mat{P}^\top$`
:::

:::{div}
:class: gs-jac-node gs-jac-adj

{span .gs-jac-sym}`$\vect{c}^\dagger_T \to \ldots \to \vect{c}^\dagger_1$`<span class="gs-jac-sh">(cell,)</span>{span .gs-jac-un}`$(\mathrm{kg\ m^{-2}})^{-1}$`
:::

:::{div}
:class: gs-jac-arr

{span .gs-jac-lab}`$\vect{c}^\dagger_{t-1} = \mat{F}^\top \vect{c}^\dagger_t$, backward in $t$; sum over $t$, times $\Delta t / w$`
:::

:::{div}
:class: gs-jac-node gs-jac-adj

{span .gs-jac-sym}`$\vect{x}^\dagger = \mat{J}_h^\top \vect{y}^\dagger$`<span class="gs-jac-sh">(cell,)</span>{span .gs-jac-un}`$(\mathrm{kg\ s^{-1}})^{-1}$`
:::
::::

:::{div}
:class: gs-figcap
The VJP of the forward model, with the shape and unit of every value. The forward sweep (plain boxes) adds the emissions every step and stores the column trajectory; the cotangent seeded on the map (shaded boxes) runs back through the transposed steps and comes out in the inverse unit of the emissions.
:::
:::::

:::{admonition} Running example: VJP
:class: seealso
Seeding one downwind pixel, (32, 40), returns its influence map: nonzero only in columns 0–41 and rows 27–37, the upwind cone that 15 minutes of 3 m s⁻¹ wind can reach. Its value at the facility cell is 2 696.4 ppm·m per kg s⁻¹, the same entry the JVP footprint gives at that pixel, to all printed digits.
:::

:::{warning} Watch out
A VJP stores the forward trajectory: 90 × 4 096 float64 values, 2.9 MB here, but terabytes for a 3-D chemistry transport model over a week. `jax.checkpoint` keeps only some steps and recomputes the rest during the backward sweep, trading compute for memory.
:::

(bg-jacobian-products-gradient)=
## Step 4 · The gradient is one VJP, and the adjoint method is how it runs in time

To estimate $\vect{x}$ we minimise a cost, a single number. Its gradient has $D_x = 4\ 096$ entries but comes from one VJP, because the output is a scalar: seed the cotangent with the cost's sensitivity to the predicted map and pull it back. The model below writes the cost before anything is assumed linear or Gaussian.

:::{prf:definition} The source map is a MAP estimate, and its gradient is an adjoint run
:label: def-jacobian-products-map

**1 · Joint.** The observed map $\vect{y}$ and the emissions $\vect{x}$, with the wind fixed after the semicolon:

$$ p_\text{joint}(\vect{y}, \vect{x}; U) = p_\text{prior}(\vect{x}) p_\text{lik}(\vect{y} \mid \vect{x}; U) $$ (eq-jacobian-products-joint)

where $p_\text{prior}$ is the prior density of the emissions and $p_\text{lik}$ the likelihood of the map.

**2 · Factorisation** (uses A1). Given the emissions, pixel errors are independent:

$$ p_\text{joint}(\vect{y}, \vect{x}; U) = p_\text{prior}(\vect{x}) \prod_{m=1}^{D_y} p_\text{lik}(y_m \mid \vect{x}; U) $$ (eq-jacobian-products-factorisation)

where $y_m \in \mathbb{R}$ is the enhancement at clear pixel $m$, in ppm·m.

**3 · Objective.**

$$ \mathcal{J}(\vect{x}) = -\log p_\text{lik}(\vect{y} \mid \vect{x}; U) - \log p_\text{prior}(\vect{x}) $$ (eq-jacobian-products-objective)

$$ \hat{\vect{x}} = \mathrm{argmin}_{\vect{x}} \ \mathcal{J}(\vect{x}) $$ (eq-jacobian-products-map)

where $\mathcal{J} \in \mathbb{R}$ is the cost, the negative log posterior up to a constant, and $\hat{\vect{x}} \in \mathbb{R}^{D_x}$ the MAP emission field in kg s⁻¹.
:::

**4 · Assumptions.**

:::{prf:assumption} A1 · Independent pixel errors
:label: asm-jacobian-products-a1

Breaks where retrieval errors share a surface type across pixels; a full $\gmat{\Sigma}_\varepsilon$ fixes it.
:::

:::{prf:assumption} A2 · Gaussian observation error
:label: asm-jacobian-products-a2

$$ p_\text{lik}(\vect{y} \mid \vect{x}; U) = \mathcal{N}(\vect{y}; h(\vect{x}; U), \gmat{\Sigma}_\varepsilon) $$ (eq-jacobian-products-likelihood)

Breaks for the heavy tails of matched-filter false positives; a Student-t likelihood fixes it.
:::

:::{prf:assumption} A3 · Gaussian prior
:label: asm-jacobian-products-a3

$$ p_\text{prior}(\vect{x}) = \mathcal{N}(\vect{x}; \gvect{\mu}_x, \gmat{\Sigma}_x) $$ (eq-jacobian-products-prior)

Allows negative emissions and spreads mass over all cells; a sparse or log-normal prior fixes it (see the last watch-out).
:::

:::{prf:assumption} A4 · Perfect model (strong constraint)
:label: asm-jacobian-products-a4

$$ \vect{c}_t = \mat{F}(U) \vect{c}_{t-1} + \frac{\Delta t}{w} \vect{x} $$ (eq-jacobian-products-strong-constraint)

Holds exactly, so $\vect{c}_t$ are functions of $\vect{x}$, not unknowns. Breaks with wind error or unresolved turbulence; weak-constraint 4D-Var adds model noise.
:::

:::{prf:assumption} A5 · Known wind
:label: asm-jacobian-products-a5

$U$ is an exogenous input, not estimated. Breaks because wind error is the largest error in plume inversion; adding $U$ to the control makes $h$ nonlinear (the nonlinear case of eq. [](#eq-jacobian-products-hessian-nonlinear) below).
:::

**5 · Result** (uses A1–A4).

$$ \mathcal{J}(\vect{x}) = \frac{1}{2} \Vert \vect{y} - h(\vect{x}; U) \Vert^2_{\gmat{\Sigma}_\varepsilon^{-1}} + \frac{1}{2} \Vert \vect{x} - \gvect{\mu}_x \Vert^2_{\gmat{\Sigma}_x^{-1}} + \mathrm{const} $$ (eq-jacobian-products-cost)

$$ \nabla_{\vect{x}} \mathcal{J} = -\mat{J}_h^\top \gmat{\Sigma}_\varepsilon^{-1} (\vect{y} - h(\vect{x}; U)) + \gmat{\Sigma}_x^{-1} (\vect{x} - \gvect{\mu}_x) $$ (eq-jacobian-products-gradient)

where $\nabla_{\vect{x}} \mathcal{J} \in \mathbb{R}^{D_x}$ is the gradient, a column in emission space, in (kg s⁻¹)⁻¹. With A4 the product $\mat{J}_h^\top (\ldots)$ is the backward recursion of box VJP, seeded with $\vect{y}^\dagger = -\gmat{\Sigma}_\varepsilon^{-1} (\vect{y} - \hat{\vect{y}})$. One forward run and one backward run give all 4 096 partial derivatives. That is the adjoint method. In Lagrangian form, $\vect{c}^\dagger_t$ is the multiplier that enforces A4 at step $t$.

"Adjoint" names four related things, and papers switch between them without saying so.

:::{table} The four meanings of "adjoint".
:label: tbl-jacobian-products-adjoint
| Meaning | What it is | Here | In JAX |
|---|---|---|---|
| **adjoint operator** | the map $\mat{A}^\top$ with $(\mat{A}\vect{a})^\top \vect{b} = \vect{a}^\top \mat{A}^\top \vect{b}$; for a field operator, $\mathcal{A}^\dagger$ under an inner product | $\mat{P}^\top$, $\mat{F}(U)^\top$, $\mat{J}_h^\top$ | `jax.linear_transpose` |
| **adjoint model** | the transposed tangent linear model, run backward in time | box VJP, eq. 1–2 | `jax.vjp` through `lax.scan` |
| **adjoint variable** | the cotangent of a state, a Lagrange multiplier of the model constraint | $\vect{c}^\dagger_t$ | the carry of the backward scan |
| **adjoint method** | a gradient from one forward and one backward run | box $\nabla$ | `jax.grad` |
:::

There is one more split. The *discrete adjoint* differentiates the code you ran, step by step; that is what `jax.grad` through `lax.scan` gives, and why it matches finite differences to rounding. The *continuous adjoint* derives an adjoint PDE or ODE first and then discretises it on its own, so its gradient is only consistent with the forward scheme as the step shrinks. In diffrax these are `RecursiveCheckpointAdjoint` and `BacksolveAdjoint`.

**Use · `jax.value_and_grad(cost)(x)`**, once per optimiser iteration.

$$ \rEst{\hat{\vect{y}}} = h(\rIn{\vect{x}}; \rExt{U}) $$

$$ \rEst{\vect{y}^\dagger} = -\rCon{\gmat{\Sigma}_\varepsilon}^{-1} (\rIn{\vect{y}} - \rEst{\hat{\vect{y}}}) $$

$$ \rEst{\vect{x}^\dagger} = \mat{J}_h^\top \rEst{\vect{y}^\dagger} $$

$$ \rOut{\nabla_{\vect{x}} \mathcal{J}} = \rEst{\vect{x}^\dagger} + \rCon{\gmat{\Sigma}_x}^{-1} (\rIn{\vect{x}} - \rCon{\gvect{\mu}_x}) $$

| Role | Symbol | Name | Shape | Unit | Note |
|---|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\vect{x}}$ | current emissions | `(cell,)` | kg s⁻¹ | the iterate |
| | $\rIn{\vect{y}}$ | observed map | `(pixel,)` | ppm·m | closed over by `cost` |
| <span class="gs-role gs-role-ext">External input</span> | $\rExt{U}$ | wind | `()` | m s⁻¹ | A5: given |
| <span class="gs-role gs-role-par">Parameter</span> | none | | — | | $\sigma_\varepsilon$, $\sigma_x$ fixed; tuning them would be a loss $\mathcal{L}(\gvect{\theta})$ one level up |
| <span class="gs-role gs-role-con">Constant</span> | $\rCon{\gmat{\Sigma}_\varepsilon}$, $\rCon{\gmat{\Sigma}_x}$, $\rCon{\gvect{\mu}_x}$ | | … | (ppm·m)², (kg s⁻¹)² | diagonal: $\sigma_\varepsilon = 250$ ppm·m, $\sigma_x = 0.5$ kg s⁻¹, $\gvect{\mu}_x = \vect{0}$ |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{\hat{\vect{y}}}$, $\rEst{\vect{y}^\dagger}$ | prediction and seed | `(pixel,)` | ppm·m, (ppm·m)⁻¹ | eq. 1–2 |
| | $\rEst{\vect{x}^\dagger}$ | pull-back onto emissions | `(cell,)` | (kg s⁻¹)⁻¹ | eq. 3, the adjoint run |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\mathcal{J}(\vect{x})}$ | the cost value | `()` | — | for line searches |
| | $\rOut{\nabla_{\vect{x}} \mathcal{J}}$ | gradient of the cost | `(cell,)` | (kg s⁻¹)⁻¹ | eq. 4 |

`jax.grad` requires a scalar output; for a vector output it is `jax.vjp` you want.

:::{admonition} Units check: the gradient has the inverse unit of the control
:class: note
| Expression | Reading |
|---|---|
| $\vect{y}^\dagger = -\gmat{\Sigma}_\varepsilon^{-1} (\vect{y} - \hat{\vect{y}})$ | $(\mathrm{ppm\ m})^{-2} \cdot \mathrm{ppm\ m} = (\mathrm{ppm\ m})^{-1}$ |
| $\mat{J}_h^\top \vect{y}^\dagger$ | $\mathrm{ppm\ m\ (kg\ s^{-1})^{-1}} \cdot (\mathrm{ppm\ m})^{-1} = (\mathrm{kg\ s^{-1}})^{-1}$ |
| $\gmat{\Sigma}_x^{-1} (\vect{x} - \gvect{\mu}_x)$ | $(\mathrm{kg\ s^{-1}})^{-2} \cdot \mathrm{kg\ s^{-1}} = (\mathrm{kg\ s^{-1}})^{-1}$ |
| $\nabla_{\vect{x}} \mathcal{J}$ | ✓ (kg s⁻¹)⁻¹; peak 31 978 at the facility cell |
:::

```{code-block} python
:caption: The adjoint method written by hand, two scans and one VJP per step, checked against jax.value_and_grad.
:label: code-jacobian-products-adjoint
# Shapes: D_x = 4,096 (row, col = 64 × 64); D_y = 3,900; T = 90
# Units:  [x] = kg s⁻¹;  [c] = kg m⁻²;  [α] = ppm·m

# user
# 𝒥(x) = ½ ‖y − h(x)‖²_{Σ_ε⁻¹} + ½ ‖x − μ_x‖²_{Σ_x⁻¹}
def cost(x, wind=WIND):
    misfit = (y_obs - forward(x, wind)) / SIGMA_EPS   # → (D_y,)                —
    departure = (x - mu_x) / SIGMA_X                   # → (D_x,)                —
    return 0.5 * misfit @ misfit + 0.5 * departure @ departure   # → ()

# user
def gradient_by_adjoint(x, wind=WIND):
    x_grid = x.reshape(N_ROW, N_COL)                 # (D_x,) → (row, col)      [x]

    def forward_body(c_prev, _):
        # c_t = F(U) c_{t−1} + (Δt/w) x; emit c_{t−1} to store it
        return step(c_prev, x_grid, wind), c_prev

    # today (jax 0.12)
    c_final, trajectory = jax.lax.scan(              # → (row, col), (T, row, col)
        forward_body, jnp.zeros((N_ROW, N_COL)), None, length=N_STEP
    )
    # ŷ = P c_T
    y_hat = (c_final / KAPPA).reshape(-1)[clear]     # → (D_y,)                [α]
    # y† = −Σ_ε⁻¹ (y − ŷ)
    y_adj = -(y_obs - y_hat) / SIGMA_EPS**2          # → (D_y,)                [α]⁻¹
    # c†_T = Pᵀ y†
    c_adj = (jnp.zeros(N_ROW * N_COL).at[clear].set(y_adj) / KAPPA
             ).reshape(N_ROW, N_COL)                 # → (row, col)            [c]⁻¹

    def backward_body(c_adj, c_prev):
        # today (jax 0.12)
        # c†_{t−1} = Fᵀ c†_t;  (Δt/w) c†_t is this step's share of x†
        _, step_vjp = jax.vjp(lambda c, q: step(c, q, wind), c_prev, x_grid)
        c_adj_prev, x_adj_t = step_vjp(c_adj)        # → (row, col), (row, col)
        return c_adj_prev, x_adj_t

    # today (jax 0.12)
    # run t = T … 1
    _, x_adj_steps = jax.lax.scan(                   # → (T, row, col)         [x]⁻¹
        backward_body, c_adj, trajectory, reverse=True
    )
    # x† = ∑_t (Δt/w) c†_t
    x_adj = x_adj_steps.sum(0).reshape(-1)           # → (D_x,)                [x]⁻¹
    # ∇𝒥 = x† + Σ_x⁻¹ (x − μ_x)
    return x_adj + (x - mu_x) / SIGMA_X**2           # → (D_x,)                [x]⁻¹

# today (jax 0.12)
# 𝒥(μ_x), ∇𝒥(μ_x): the same two sweeps, derived automatically
value, grad = jax.value_and_grad(cost)(mu_x)         # → (), (D_x,)
grad_hand = gradient_by_adjoint(mu_x)                # → (D_x,)    # max rel. diff 7e-16
```

:::{admonition} Running example: gradient
:class: seealso
At the prior $\gvect{\mu}_x = \vect{0}$, $\mathcal{J} = 33\ 796$ and $-\nabla_{\vect{x}} \mathcal{J}$ peaks at the facility cell (32, 8) with 31 978 (kg s⁻¹)⁻¹. The hand-written adjoint and `jax.grad` agree to 7 × 10⁻¹⁶: through a scan, JAX's reverse mode is the discrete adjoint.
:::

:::{warning} Watch out
The derivative is fixed, but the gradient depends on the inner product you pick to turn it into a vector. In kg s⁻¹ per cell, the steepest-descent step weights all cells equally; in the prior's metric $\gmat{\Sigma}_x$, it becomes $\gmat{\Sigma}_x \nabla_{\vect{x}} \mathcal{J}$. This is the control-variable transform of 4D-Var, and it decides how fast every gradient method below converges.
:::

(bg-jacobian-products-hvp)=
## Step 5 · HVP: curvature without a Hessian

The gradient says which way is downhill; the Hessian says how far. With 4 096 unknowns the Hessian has 16.8 million entries, but Newton-type solvers and posterior uncertainty need only its products with vectors. An HVP is a derivative of the gradient along a direction, so it is a JVP of a VJP: about two gradients' cost.

:::{admonition} Concept: forward-over-reverse, and the Gauss–Newton shortcut
:class: tip
The exact HVP differentiates `jax.grad(cost)` with a JVP:

$$ \nabla^2_{\vect{x}} \mathcal{J} \delta\vect{x} = \lim_{\epsilon \to 0} \frac{\nabla_{\vect{x}} \mathcal{J}(\vect{x} + \epsilon \delta\vect{x}) - \nabla_{\vect{x}} \mathcal{J}(\vect{x})}{\epsilon} $$ (eq-jacobian-products-hvp)

where $\nabla^2_{\vect{x}} \mathcal{J} \in \mathbb{R}^{D_x \times D_x}$ is the Hessian of the cost, never formed, in (kg s⁻¹)⁻².

The Gauss–Newton HVP of box HVP drops the second derivative of $h$ and needs only one JVP and one VJP of the model. For a model linear in $\vect{x}$, as here, the two are equal; they agreed to 1.1 × 10⁻¹⁶. At the optimum the Hessian is the posterior precision, so its inverse gives the posterior covariance:

$$ \gmat{\Sigma}_{x \mid y} = (\nabla^2_{\vect{x}} \mathcal{J})^{-1} $$ (eq-jacobian-products-posterior)

$$ \mathbb{V}[Q \mid \vect{y}] = \vect{1}^\top \gmat{\Sigma}_{x \mid y} \vect{1} $$ (eq-jacobian-products-total-variance)

where $\gmat{\Sigma}_{x \mid y} \in \mathbb{R}^{D_x \times D_x}$ is the posterior covariance of the emissions in (kg s⁻¹)², $Q = \vect{1}^\top \vect{x} \in \mathbb{R}$ the total emission rate in the domain in kg s⁻¹, and $\vect{1} \in \mathbb{R}^{D_x}$ the vector of ones.

Both $\hat{\vect{x}}$ and $\gmat{\Sigma}_{x \mid y} \vect{1}$ come from conjugate-gradient solves that touch the Hessian only through HVPs.
:::

**Use · `jax.jvp(jax.grad(cost), (x,), (dx,))`**, once per conjugate-gradient iteration.

$$ \rEst{\delta\vect{y}} = \mat{J}_h \rIn{\delta\vect{x}} $$

$$ \rEst{\vect{y}^\dagger} = \rCon{\gmat{\Sigma}_\varepsilon}^{-1} \rEst{\delta\vect{y}} $$

$$ \rEst{\vect{x}^\dagger} = \mat{J}_h^\top \rEst{\vect{y}^\dagger} $$

$$ \rOut{\nabla^2_{\vect{x}} \mathcal{J} \delta\vect{x}} = \rEst{\vect{x}^\dagger} + \rCon{\gmat{\Sigma}_x}^{-1} \rIn{\delta\vect{x}} $$

| Role | Symbol | Name | Shape | Unit | Note |
|---|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\vect{x}}$ | linearisation point | `(cell,)` | kg s⁻¹ | where the curvature is taken |
| | $\rIn{\delta\vect{x}}$ | direction | `(cell,)` | kg s⁻¹ | the CG search direction |
| <span class="gs-role gs-role-ext">External input</span> | $\rExt{U}$ | wind | `()` | m s⁻¹ | given |
| <span class="gs-role gs-role-par">Parameter</span> | none | | — | | nothing is trained |
| <span class="gs-role gs-role-con">Constant</span> | $\rCon{\gmat{\Sigma}_\varepsilon}$, $\rCon{\gmat{\Sigma}_x}$ | | … | | as in Step 4 |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{\delta\vect{y}}$, $\rEst{\vect{y}^\dagger}$ | tangent of the map, cotangent | `(pixel,)` | ppm·m, (ppm·m)⁻¹ | eq. 1–2 |
| | $\rEst{\vect{x}^\dagger}$ | pull-back onto emissions | `(cell,)` | (kg s⁻¹)⁻¹ | eq. 3 |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\nabla^2_{\vect{x}} \mathcal{J} \delta\vect{x}}$ | Hessian-vector product | `(cell,)` | (kg s⁻¹)⁻¹ | eq. 4; Hessian (kg s⁻¹)⁻² times direction kg s⁻¹ |

The eq. 1–4 stack is the Gauss–Newton form; the call named above is the exact form. They coincide here because $h$ is linear in $\vect{x}$.

The general Hessian of the cost has one more term, the curvature of $h$ weighted by the residual. Which instance applies depends on what you put in the control vector.

::::{div}
:class: gs-jac-case

:::{div}
:class: gs-jac-card gs-jac-lin

<span class="gs-jac-tag">Linear in the control (this page)</span>

$$ \nabla^2_{\vect{x}} \mathcal{J} = \mat{J}_h^\top \gmat{\Sigma}_\varepsilon^{-1} \mat{J}_h + \gmat{\Sigma}_x^{-1} $$ (eq-jacobian-products-hessian-linear)

Gauss–Newton is exact and the cost is quadratic, so one CG solve gives the posterior mean and the Laplace posterior is the true posterior.
:::

:::{div}
:class: gs-jac-card gs-jac-non

<span class="gs-jac-tag">Nonlinear control</span>

$$ \nabla^2_{\vect{x}} \mathcal{J} = \mat{J}_h^\top \gmat{\Sigma}_\varepsilon^{-1} \mat{J}_h + \gmat{\Sigma}_x^{-1} - \sum_{m=1}^{D_y} r_m \nabla^2_{\vect{x}} h_m $$ (eq-jacobian-products-hessian-nonlinear)

Put $U$ in the control, or observe radiance through Beer–Lambert, and the last term appears, with $\vect{r} = \gmat{\Sigma}_\varepsilon^{-1} (\vect{y} - h(\vect{x})) \in \mathbb{R}^{D_y}$, in (ppm·m)⁻¹, and $h_m$ the $m$-th output of $h$. Gauss–Newton drops it and stays positive definite; the exact HVP keeps it and can be indefinite far from the optimum.
:::
::::

:::{admonition} Units check: inverse curvature is variance
:class: note
| Expression | Reading |
|---|---|
| $\mat{J}_h^\top \gmat{\Sigma}_\varepsilon^{-1} \mat{J}_h$ | $(\mathrm{ppm\ m\ (kg\ s^{-1})^{-1}})^2 (\mathrm{ppm\ m})^{-2} = (\mathrm{kg\ s^{-1}})^{-2}$, the same as $\gmat{\Sigma}_x^{-1}$ |
| $\vect{1}^\top (\nabla^2_{\vect{x}} \mathcal{J})^{-1} \vect{1}$ | $(\mathrm{kg\ s^{-1}})^2$ → 0.0665 |
| $\hat{Q} \pm \mathbb{V}[Q \mid \vect{y}]^{1/2}$ | ✓ 2.09 ± 0.26 kg s⁻¹ (truth 2.0; prior ± 32) |
:::

```{code-block} python
:caption: The exact and the Gauss–Newton HVP, and the two conjugate-gradient solves for the posterior mean and the variance of the total.
:label: code-jacobian-products-hvp
# Shapes: D_x = 4,096; D_y = 3,900
# Units:  [x] = kg s⁻¹;  [α] = ppm·m

# user
def hvp(x, v):
    # today (jax 0.12)
    # ∇²𝒥 v = d/dε ∇𝒥(x + ε v): forward-over-reverse
    return jax.jvp(jax.grad(cost), (x,), (v,))[1]    # (D_x,), (D_x,) → (D_x,)  [x]⁻¹

# user
def gauss_newton(x, v):
    # today (jax 0.12)
    # δy = J_h v
    y_hat, dy = jax.jvp(forward, (x,), (v,))         # → (D_y,), (D_y,)         [α]
    # today (jax 0.12)
    _, vjp_fn = jax.vjp(forward, x)
    # x† = J_hᵀ Σ_ε⁻¹ δy
    (x_adj,) = vjp_fn(dy / SIGMA_EPS**2)             # (D_y,) → (D_x,)          [x]⁻¹
    # J_hᵀ Σ_ε⁻¹ J_h v + Σ_x⁻¹ v
    return x_adj + v / SIGMA_X**2                    # → (D_x,)                 [x]⁻¹

matvec = jax.jit(lambda v: hvp(mu_x, v))
# today (jax 0.12)
# ∇²𝒥 Δx = −∇𝒥(μ_x),  x̂ = μ_x + Δx   (one Newton step is exact: 𝒥 is quadratic)
increment, _ = jax.scipy.sparse.linalg.cg(matvec, -jax.grad(cost)(mu_x), tol=1e-6, maxiter=500)   # → (D_x,)
x_hat = mu_x + increment                             # → (D_x,)                 [x]
# today (jax 0.12)
# z = Σ_x|y 1,  𝕍[Q | y] = 1ᵀ z
z, _ = jax.scipy.sparse.linalg.cg(matvec, jnp.ones_like(x_hat), tol=1e-6, maxiter=500)            # → (D_x,)
```

:::{admonition} Running example: HVP
:class: seealso
CG needed 127 HVPs to reach a relative residual of 10⁻³ and 322 to reach 10⁻⁶. The posterior gives $\hat{x}_{(32,8)} = 1.99 \pm 0.05$ kg s⁻¹ at the facility and $\hat{Q} = 2.09 \pm 0.26$ kg s⁻¹ in total. The facility is pinned down well; the total is not, because cells under the cloud and near the downwind edge are barely seen.
:::

:::{warning} Watch out
At $\hat{\vect{x}}$ the cost is 24, while a well-specified Gaussian model expects about $D_y / 2 = 1\ 950$. With more unknowns than pixels and a prior of ± 0.5 kg s⁻¹ in every cell, the solution fits the noise by spreading small emissions everywhere. The $\chi^2$ test says the prior is too wide; a sparse prior, or a tighter $\sigma_x$, fixes it.
:::

(bg-jacobian-products-tests)=
## Two tests every derivative must pass

A wrong adjoint still returns a vector of the right shape, so check it before trusting it. Both tests use the pairing that defines the transpose and cost a few model runs.

::::{div}
:class: gs-jac-case

:::{div}
:class: gs-jac-card gs-jac-lin

<span class="gs-jac-tag">Dot-product test (is the VJP the transpose of the JVP?)</span>

$$ \frac{\vert \delta\vect{y}^\top \vect{y}^\dagger - \delta\vect{x}^\top \vect{x}^\dagger \vert}{\vert \delta\vect{y}^\top \vect{y}^\dagger \vert} \approx 0 $$ (eq-jacobian-products-dot-test)

Random $\delta\vect{x}$ and $\vect{y}^\dagger$. Both sides are ppm·m × (ppm·m)⁻¹ and kg s⁻¹ × (kg s⁻¹)⁻¹: dimensionless. Here 3.9 × 10⁻¹⁶.
:::

:::{div}
:class: gs-jac-card gs-jac-non

<span class="gs-jac-tag">Taylor test (is the gradient the derivative of the cost?)</span>

$$ \mathcal{J}(\vect{x} + \epsilon \delta\vect{x}) - \mathcal{J}(\vect{x}) - \epsilon \delta\vect{x}^\top \nabla_{\vect{x}} \mathcal{J} = O(\epsilon^2) $$ (eq-jacobian-products-taylor-test)

Divided by $\epsilon^2$, the remainder must settle to a constant, $\frac{1}{2} \delta\vect{x}^\top \nabla^2_{\vect{x}} \mathcal{J} \delta\vect{x}$. Here 2.3073 × 10⁷ at $\epsilon = 10^{-1}, 10^{-2}, 10^{-3}$.
:::
::::

```{code-block} python
:caption: The dot-product test and the Taylor test, run in float64.
:label: code-jacobian-products-tests
# Shapes: D_x = 4,096; D_y = 3,900
# Units:  [x] = kg s⁻¹;  [α] = ppm·m

# δx, y†: random directions, one in each space
key_x, key_y = jax.random.split(jax.random.PRNGKey(1))
dx = jax.random.normal(key_x, x.shape)               # → (D_x,)                 [x]
y_adj = jax.random.normal(key_y, y_obs.shape)        # → (D_y,)                 [α]⁻¹
# today (jax 0.12)
# δy = J_h δx
_, dy = jax.jvp(forward, (x,), (dx,))                # (D_x,) → (D_y,)          [α]
# today (jax 0.12)
_, vjp_fn = jax.vjp(forward, x)
# x† = J_hᵀ y†
(x_adj,) = vjp_fn(y_adj)                             # (D_y,) → (D_x,)          [x]⁻¹
# |δyᵀ y† − δxᵀ x†| / |δyᵀ y†|
dot_gap = jnp.abs(dy @ y_adj - dx @ x_adj) / jnp.abs(dy @ y_adj)   # → ()   3.9e-16

# today (jax 0.12)
g = jax.grad(cost)(x)                                # → (D_x,)                 [x]⁻¹
for eps in (1e-1, 1e-2, 1e-3):
    # [𝒥(x + εδx) − 𝒥(x) − ε δxᵀ∇𝒥] / ε² → ½ δxᵀ ∇²𝒥 δx
    taylor = (cost(x + eps * dx) - cost(x) - eps * g @ dx) / eps**2  # → ()   2.3073e7
```

:::{warning} Watch out
Run the tests in float64. In float32 the dot-product gap of a correct adjoint can sit near 10⁻⁷, and a sign error in one stencil term can hide in the same range on a short window.
:::

(bg-jacobian-products-more)=
## Everything else in the grad space

The same objects go by different names in each community. This table is the crosswalk.

:::{table} One derivative object, four vocabularies, and its cost in model runs.
:label: tbl-jacobian-products-crosswalk
| Maths | JAX | Data assimilation | Machine learning | Cost |
|---|---|---|---|---|
| $\mat{J}_h$ | `jacfwd`, `jacrev` | weighting function, sensitivity matrix | Jacobian | $\min(D_x, D_y)$ runs |
| $\mat{J}_h \delta\vect{x}$ | `jvp`, `linearize` | tangent linear model | forward mode, pushforward | ≈ 1 run |
| $\mat{J}_h^\top \vect{y}^\dagger$ | `vjp` | adjoint model | reverse mode, backprop, pullback | ≈ 1 run + storage |
| $\nabla_{\vect{x}} \mathcal{J}$ | `grad`, `value_and_grad` | adjoint method, 4D-Var gradient | gradient | ≈ 2 runs |
| $\nabla^2_{\vect{x}} \mathcal{J} \delta\vect{x}$ | `jvp` of `grad` | second-order adjoint | HVP | ≈ 4 runs |
| $\nabla^2_{\vect{x}} \mathcal{J}$ | `hessian` | posterior precision at the optimum | Hessian | $D_x$ HVPs |
:::

And the tools that change how a derivative is computed, not what it is:

:::{table} The tools that change how a derivative is computed.
:label: tbl-jacobian-products-tools
| Tool | What it does | Use it for | Status |
|---|---|---|---|
| `jax.linearize` | runs $h$ once and returns $\delta\vect{x} \mapsto \mat{J}_h \delta\vect{x}$ | many tangents at one point: ensemble perturbations, TLM validity checks | today (jax 0.12) |
| `jax.linear_transpose` | transposes a function that is already linear, with no linearisation stored | observation operators, regridding, $\mat{P}^\top$; here it matched the VJP exactly | today (jax 0.12) |
| `jax.vmap` of `jvp` or `vjp` | batches products; `jacfwd` and `jacrev` are exactly this | a handful of directions or pixels at once | today (jax 0.12) |
| `jax.custom_vjp`, `jax.custom_jvp` | replaces JAX's rule with yours | the implicit function theorem through an iterative solver, a hand-tuned legacy adjoint, a numerically stable gradient | today (jax 0.12) |
| `jax.checkpoint` | recomputes forward values in the backward sweep instead of storing them | long assimilation windows and 3-D models | today (jax 0.12) |
| `jax.lax.stop_gradient` | treats a value as a constant | plug-in estimates such as the matched filter's background $\hat{\gvect{\mu}}_y$, $\hat{\gmat{\Sigma}}_y$ | today (jax 0.12) |
| lineax `linear_solve` | differentiates a solve by solving with the transpose | implicit diffusion steps, posterior covariance products | not pinned (lineax) |
| diffrax `RecursiveCheckpointAdjoint`, `BacksolveAdjoint` | discrete adjoint with checkpointing; continuous adjoint ODE solved backward | continuous-time models in vardax | not pinned (diffrax) |
| finite differences, complex step | approximate a JVP from model runs | checking derivatives, never computing gradients in $D_x$ dimensions | — |
:::

(bg-jacobian-products-numbers)=
## Worked numbers

:::{table} Every number on this page, by box: illustrative values from the source explainer's run.
:label: tbl-jacobian-products-numbers
| Box | Quantity | Value | Unit |
|---|---|--:|---|
| $h$ | one forward run (CPU) | 0.58 | ms |
| $h$ | mass at overpass $w \sum_n c_{T,n}$, released 1 800 | 1 799 | kg |
| $h$ | peak enhancement, facility cell | 15 530 | ppm·m |
| $\mat{J}$ | size $D_y \times D_x$ | 3 900 × 4 096 | — |
| $\mat{J}$ | storage in float64; nonzero fraction | 128; 16 % | MB; — |
| $\mat{J}$ | build time, `jacfwd` / `jacrev` | 3.7 / 6.4 | s |
| JVP | one call | 0.62 | ms |
| JVP | facility footprint, peak | 7 765 | ppm·m (kg s⁻¹)⁻¹ |
| JVP | footprint mass $\kappa w \sum$, expected 900 | 899.6 | s |
| JVP | wind sensitivity, min / max | −4 894 / 5 005 | ppm·m (m s⁻¹)⁻¹ |
| VJP | one call | 0.58 | ms |
| VJP | $[\mat{J}_h]$ pixel (32, 40), cell (32, 8), by JVP and VJP | 2 696.4 | ppm·m (kg s⁻¹)⁻¹ |
| $\nabla$ | $\mathcal{J}(\gvect{\mu}_x)$ | 33 796 | — |
| $\nabla$ | peak $-\nabla_{\vect{x}} \mathcal{J}$, facility cell | 31 978 | (kg s⁻¹)⁻¹ |
| $\nabla$ | hand adjoint vs `jax.grad`, max relative difference | 7 × 10⁻¹⁶ | — |
| HVP | exact vs Gauss–Newton, relative difference | 1.1 × 10⁻¹⁶ | — |
| HVP | CG iterations to 10⁻³ / 10⁻⁶ | 127 / 322 | — |
| HVP | facility cell $\hat{x}_{(32,8)}$ | 1.99 ± 0.05 | kg s⁻¹ |
| HVP | total $\hat{Q}$, truth 2.0 | 2.09 ± 0.26 | kg s⁻¹ |
| HVP | $\mathcal{J}(\hat{\vect{x}})$, expected ≈ 1 950 | 24 | — |
| tests | dot-product gap | 3.9 × 10⁻¹⁶ | — |
| tests | Taylor remainder / $\epsilon^2$ | 2.3073 × 10⁷ | — |
:::

:::{admonition} Sources and status
:class: dropdown
From the artifact "JVP, VJP and the Adjoint", headed "One Jacobian, five ways to use it" (updated 9 November 2026). It cites no GitHub issue or pull request. Its numbers are illustrative: they come from the explainer's own run with JAX 0.12.0.1 on CPU in float64, nothing in this repository regenerates them, and the timings depend on the machine. The code blocks are pseudocode in the style-code-sketch form: each uses the names defined in the blocks above it and the constants of the running-example table. The blocks use plain `jnp` indexing so they run without einx. `shift` pads with zeros (clean-air inflow); the setup lines, not shown, define the constants in the running-example table, a cloud mask of 14 × 14 pixels, and noise from `PRNGKey(0)`. The names marked `not pinned` were not checked against the lineax or diffrax repositories, and nothing on this page was re-run or checked against the submodule pins for it. The scene is synthetic and is not the scene of the [retrieval](#bg-cycle-retrieval) and [quantification](#bg-cycle-quantification) examples. Sources: R. M. Errico (1997), What is an adjoint model?, *Bulletin of the American Meteorological Society* 78, 2577–2591; A. Griewank and A. Walther (2008), *Evaluating Derivatives*, 2nd ed., SIAM; P. Kidger's DPhil thesis [@kidger2021neural], on discrete and continuous adjoints; the [JAX autodiff cookbook](https://docs.jax.dev/en/latest/notebooks/autodiff_cookbook.html).
:::
