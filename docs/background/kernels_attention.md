---
title: 'Attention is a kernel smoother that never solves'
subtitle: "GeoStack · background · scientific ML · from kriging to attention"
short_title: "Kernels to attention"
description: "A cloud mask has punched holes in a day of TROPOMI methane. Kriging, Nadaraya–Watson and one attention head each fill a hole with a weighted sum of the cells they can see. Written as operators with fixed signatures, they show exactly what attention keeps from kriging and what it drops."
label: bg-kernels-attention
date: "2026-12-08"
keywords: [kriging, Gaussian process, Nadaraya–Watson, attention, kernel smoother, XCH₄, gap filling]
numbering:
  equation: false
---

+++ {"part": "abstract"}

A cloud mask has punched holes in a day of TROPOMI methane. Kriging, Nadaraya–Watson and one attention head each fill a hole with a weighted sum of the cells they can see. Written as operators with fixed signatures, they show exactly what attention keeps from kriging and what it drops. It is one of the [scientific ML lens](#lens-scientific-ml)'s worked pages, beside [the averaging kernel and KISS-GP](#bg-ak-kissgp).

+++

:::{important} TL;DR · Four operators, one gap

- **Kriging** gets its weights from a solve, $\vect{w}_* = (\mat{K}_{SS} + \sigma_\varepsilon^2 \mat{I})^{-1} \mat{K}_{*S}^\top$. The solve declusters redundant cells, so weights can be negative and need not sum to one.
- **Nadaraya–Watson** drops the solve and normalises the kernel row instead: weights are non-negative and sum to one. With an RBF kernel on equal-norm inputs it is exactly a softmax of dot products.
- **An attention head** is Nadaraya–Watson on learned features, $P_{mn} = \op{softmax}_n(\vect{q}_m^\top \vect{k}_n / \sqrt{D_q})$. Its kernel is asymmetric and indefinite, a smoothing kernel rather than a Mercer kernel.
- **Tile tokens**, a ViT's "patches", make the kernel act between regions, which is learned non-local means. **Multi-scale** behaviour comes from heads with different lengthscales $\ell_h$, from depth and from hierarchy, not from the softmax.
- **The test**: under the plume cloud the truth is 1,930.0 ppb. Kriging gives 1,924.0 ± 7.8 ppb, Nadaraya–Watson 1,915.9 ppb, and the 20 km head 1,922.3 ppb. Only kriging says how far to trust its number.
:::

## Every gap-filler is an operator

**[GP · Kriging: the GP posterior mean](#bg-kernels-attention-s-krig)**

$$
\bar{y} = \frac{1}{N_{\Omega_y}} \sum_{n=1}^{N_{\Omega_y}} y_n \tag{1}
$$

$$
[\mat{K}_{SS}]_{nn'} = \sigma_k^2 \exp(-\Vert \vect{s}_n - \vect{s}_{n'} \Vert^2 / 2 \ell^2) \tag{2}
$$

$$
[\mat{K}_{*S}]_{n} = \sigma_k^2 \exp(-\Vert \vect{s}_* - \vect{s}_n \Vert^2 / 2 \ell^2) \tag{3}
$$

$$
\vect{w}_* = (\mat{K}_{SS} + \sigma_\varepsilon^2 \mat{I})^{-1} \mat{K}_{*S}^\top \tag{4}
$$

$$
\hat{f}_* = \bar{y} + \vect{w}_*^\top (\vect{y} - \bar{y} \vect{1}) \tag{5}
$$

| Role | Symbol | Shape | Unit | Note |
|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\vect{y}}$ | `(obs,)` | ppb |  |
|  | $\rIn{\mat{S}_y}$ | `(obs, 2)` | km | rows $\vect{s}_n$ |
|  | $\rIn{\vect{s}_*}$ | `(2,)` | km |  |
| <span class="gs-role gs-role-ext">External input</span> | none |  |  | no per-scene inputs |
| <span class="gs-role gs-role-par">Parameter</span> | $\rPar{\ell}$ | `()` | km |  |
|  | $\rPar{\sigma_k, \sigma_\varepsilon}$ | `(), ()` | ppb, ppb |  |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{\bar{y}}$ | `()` | ppb | eq. 1 |
|  | $\rEst{\mat{K}_{SS}}$ | `(obs, obs)` | ppb² | eq. 2 |
|  | $\rEst{\mat{K}_{*S}}$ | `(1, obs)` | ppb² | eq. 3 |
|  | $\rEst{\vect{w}_*}$ | `(obs,)` | — | eq. 4 |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\hat{f}_*}$ | `()` | ppb | eq. 5 |

*↓ drop the solve, normalise each row of the kernel*

**[NW · Nadaraya–Watson smoother](#bg-kernels-attention-s-nw)**

$$
a_{*n} = -\Vert \vect{s}_* - \vect{s}_n \Vert^2 / 2 \ell^2 \tag{1}
$$

$$
w_{*n} = \exp(a_{*n}) / \sum_{n'} \exp(a_{*n'}) \tag{2}
$$

$$
\hat{f}_* = \sum_{n} w_{*n} y_n \tag{3}
$$

| Role | Symbol | Shape | Unit | Note |
|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\vect{y}}$ | `(obs,)` | ppb |  |
|  | $\rIn{\mat{S}_y, \vect{s}_*}$ | `(obs, 2), (2,)` | km |  |
| <span class="gs-role gs-role-ext">External input</span> | none |  |  | no per-scene inputs |
| <span class="gs-role gs-role-par">Parameter</span> | $\rPar{\ell}$ | `()` | km | the bandwidth |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{\vect{a}_*}$ | `(obs,)` | — | eq. 1, logits |
|  | $\rEst{\vect{w}_*}$ | `(obs,)` | — | eq. 2 |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\hat{f}_*}$ | `()` | ppb | eq. 3 |

*↓ learn the features the kernel compares*

**[A · One attention head](#bg-kernels-attention-s-att)**

$$
\vect{q}_m = \mat{W}_Q^\top \vect{z}_m \tag{1}
$$

$$
\vect{k}_n = \mat{W}_K^\top \vect{z}_n \tag{2}
$$

$$
\vect{v}_n = \mat{W}_V^\top \vect{z}_n \tag{3}
$$

$$
a_{mn} = \vect{q}_m^\top \vect{k}_n / \sqrt{D_q} \tag{4}
$$

$$
P_{mn} = o_n \exp(a_{mn}) / \sum_{n'} o_{n'} \exp(a_{mn'}) \tag{5}
$$

$$
\bar{\vect{v}}_m = \sum_{n} P_{mn} \vect{v}_n \tag{6}
$$

| Role | Symbol | Shape | Unit | Note |
|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\mat{Z}}$ | `(token, feat)` | — | rows $\vect{z}_n$ |
|  | $\rIn{\vect{o}}$ | `(token,)` | bool | observed |
| <span class="gs-role gs-role-ext">External input</span> | none |  |  | no per-scene inputs |
| <span class="gs-role gs-role-par">Parameter</span> | $\rPar{\mat{W}_Q, \mat{W}_K, \mat{W}_V}$ | `(feat, head_feat)` | — |  |
| <span class="gs-role gs-role-con">Constant</span> | $\rCon{D_q}$ | `()` | — | head width |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{\vect{q}_m, \vect{k}_n, \vect{v}_n}$ | `(token, head_feat)` | — | eqs. 1–3 |
|  | $\rEst{a_{mn}}$ | `(token, token)` | — | eq. 4 |
|  | $\rEst{\mat{P}}$ | `(token, token)` | — | eq. 5, rows sum to 1 |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\bar{\vect{v}}_m}$ | `(token, head_feat)` | [v] | eq. 6 |

*↓ tile the scene into tokens, stack heads with different lengthscales*

**[MH · Tiled, multi-head attention](#bg-kernels-attention-s-patch)**

$$
\vect{z}_r = \mat{W}_E^\top \op{vec}(\vect{y}^{(r)}, \vect{o}^{(r)}) + \gvect{\psi}_r \tag{1}
$$

$$
a^{(h)}_{rr'} = \vect{z}_r^\top \mat{W}_Q^{(h)} \mat{W}_K^{(h)\top} \vect{z}_{r'} / \sqrt{D_q} - \Vert \vect{s}_r - \vect{s}_{r'} \Vert / \ell_h \tag{2}
$$

$$
P^{(h)}_{rr'} = \exp(a^{(h)}_{rr'}) / \sum_{r''} \exp(a^{(h)}_{rr''}) \tag{3}
$$

$$
\bar{\vect{v}}^{(h)}_r = \sum_{r'} P^{(h)}_{rr'} \mat{W}_V^{(h)\top} \vect{z}_{r'} \tag{4}
$$

$$
\vect{z}^\text{out}_r = \sum_{h=1}^{N_{\mathcal{H}}} \mat{W}_O^{(h)\top} \bar{\vect{v}}^{(h)}_r \tag{5}
$$

| Role | Symbol | Shape | Unit | Note |
|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\vect{y}^{(r)}, \vect{o}^{(r)}}$ | `(tile, row, col)` | ppb, bool |  |
|  | $\rIn{\vect{s}_r}$ | `(tile, 2)` | km | tile centres |
| <span class="gs-role gs-role-ext">External input</span> | none |  |  | no per-scene inputs |
| <span class="gs-role gs-role-par">Parameter</span> | $\rPar{\mat{W}_E, \gvect{\psi}}$ | `(pix, feat), (tile, feat)` | ppb⁻¹, — |  |
|  | $\rPar{\mat{W}_{Q,K,V,O}^{(h)}}$ | `(head, feat, head_feat)` | — |  |
| <span class="gs-role gs-role-con">Constant</span> | $\rCon{\ell_h}$ | `(head,)` | km | fixed ladder |
|  | $\rCon{D_q, N_{\mathcal{H}}}$ | `(), ()` | — |  |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{\vect{z}_r}$ | `(tile, feat)` | — | eq. 1 |
|  | $\rEst{a^{(h)}, \mat{P}^{(h)}}$ | `(head, tile, tile)` | — | eqs. 2–3 |
|  | $\rEst{\bar{\vect{v}}^{(h)}_r}$ | `(head, tile, head_feat)` | — | eq. 4 |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\vect{z}^\text{out}_r}$ | `(tile, feat)` | — | eq. 5 |

### Kinds used on this page

|  | Kind | Dimensions | Example here |
|---|---|---|---|
|  | scalar | `()` | $\hat{f}_*$, $\ell$, $\sigma_\varepsilon$ |
|  | vector | `(obs,)` | observations $\vect{y}$, a query location $\vect{s}_*$ |
|  | matrix / operator | `(obs, obs)` | Gram matrix $\mat{K}_{SS}$, token features $\mat{Z}$ |
|  | weights | `(obs,)`, `(token, token)` | smoother weights $\vect{w}_*$, attention matrix $\mat{P}$, learned $\mat{W}_Q$ |
|  | field | `(row, col)` | the XCH₄ map, one tile $\vect{y}^{(r)}$ |
|  | mask | `(row, col)` | cloud mask $\vect{o}$ |
|  | dataset | `(scene, …)` | many scenes, to fit $\gvect{\theta}$ |

:::{note} Running example · A cloud over a Permian methane plume

One day of TROPOMI XCH₄ regridded to 5 km over a 160 × 160 km box. A point source emits a plume carried east-north-east; one cloud sits on the plume and seven more are scattered across the scene. The scene is synthetic, so the true value under every cloud is known. It is used in every section to the end.

| Quantity | Symbol | Role | Value | Unit |
|---|---|---|---|---|
| Grid cells (32 × 32) | $N_{\Omega_x}$ | size | 1,024 | — |
| Grid spacing | $\Delta s$ | size | 5 | km |
| Observed cells | $N_{\Omega_y}$ | in | 763 | — |
| Cloud-flagged cells | $N_{\Omega_x} - N_{\Omega_y}$ | in | 261 | — |
| Background XCH₄ | — | truth | 1,901–1,919 | ppb |
| Peak plume enhancement | — | truth | 38 | ppb |
| Source location | — | truth | (35, 60) | km |
| Wind direction, north of east | $\vect{u}$ | u | 25 | ° |
| Scene mean of observed cells | $\bar{y}$ | est | 1,910.9 | ppb |
| Retrieval noise | $\sigma_\varepsilon$ | θ | 2.5 | ppb |
| Kernel amplitude | $\sigma_k$ | θ | 12 | ppb |
| Lengthscale | $\ell$ | θ | 15 | km |
| Head lengthscales | $\ell_h$ | const | 10, 20, 40, 80 | km |
| Query cell, under the plume cloud | $\vect{s}_*$ | in | (77.5, 77.5) | km |
| True XCH₄ at the query | $f(\vect{s}_*)$ | truth | 1,930.0 | ppb |
:::

## Symbols

$n, n' = 1, \ldots, N_{\Omega_y}$ index observed cells; $*$ marks the query cell under a cloud. In attention, $m$ indexes the query token and $n$ the key token, over all cells; $r, r'$ index tiles and $h = 1, \ldots, N_{\mathcal{H}}$ heads. [v] is the unit of the values, ppb when $\vect{v}_n = y_n$. Bold $\vect{k}_n$ is always a key; the kernel function is $k(\cdot, \cdot)$ with two arguments, and $\mat{K}$ with two subscripts is a kernel matrix.

| Symbol | Role | Shape | Unit |
|---|---|---|---|
| $\vect{s}_n$, $\mat{S}_y$ | in · centre of observed cell $n$; all of them stacked | $\mathbb{R}^2$; $\mathbb{R}^{N_{\Omega_y} \times 2}$ `(obs, 2)` | km |
| $\vect{s}_*$ | in · centre of the query cell | $\mathbb{R}^2$ `(2,)` | km |
| $\vect{y}$, $y_n$ | in · observed XCH₄ | $\mathbb{R}^{N_{\Omega_y}}$ `(obs,)` | ppb |
| $f$, $\vect{f}$, $f_*$ | latent field; at observed cells; at the query | $\Omega \to \mathbb{R}$; $\mathbb{R}^{N_{\Omega_y}}$; $\mathbb{R}$ | ppb |
| $\vect{u}$ | u · wind vector, used by the lab head only | $\mathbb{R}^2$ `(2,)` | m s⁻¹ |
| $\ell, \sigma_k, \sigma_\varepsilon$ | θ · lengthscale, kernel amplitude, noise standard deviation | $\mathbb{R}_{>0}$ each | km ppb ppb |
| $\mat{K}_{SS}$, $\mat{K}_{*S}$ | est · kernel matrices: observed × observed, query × observed | $\mathbb{R}^{N_{\Omega_y} \times N_{\Omega_y}}$, $\mathbb{R}^{1 \times N_{\Omega_y}}$ | ppb² |
| $\vect{w}_*$ | est · weights on the observed cells | $\mathbb{R}^{N_{\Omega_y}}$ `(obs,)` | — |
| $\hat{f}_*$, $\sigma_*$ | out · predicted XCH₄ at the query; its posterior standard deviation | $\mathbb{R}$ | ppb |
| $\vect{z}_n$, $\mat{Z}$ | in · token features (latent) | $\mathbb{R}^{D_z}$; $\mathbb{R}^{N_{\Omega_x} \times D_z}$ `(token, feat)` | — |
| $\vect{o}$ | in · observed mask, 1 for clear cells | $\{0, 1\}^{N_{\Omega_x}}$ `(token,)` | bool |
| $\mat{W}_Q, \mat{W}_K, \mat{W}_V$ | θ · query, key and value maps | $\mathbb{R}^{D_z \times D_q}$ `(feat, head_feat)` | — |
| $\vect{q}_m, \vect{k}_n, \vect{v}_n$ | est · query, key, value | $\mathbb{R}^{D_q}$ `(head_feat,)` | — |
| $a_{mn}$, $\mat{P}$ | est · logits; attention matrix, row-stochastic | $\mathbb{R}^{N_{\Omega_x} \times N_{\Omega_x}}$ `(token, token)` | — |
| $\bar{\vect{v}}_m$ | out · attention output, a weighted average of values | $\mathbb{R}^{D_q}$ | [v] |
| $\gamma, \beta, \ell_h$ | θ · lab head: content gain, upwind gain, lengthscale of head $h$ | $\mathbb{R}_{\ge 0}$, $\mathbb{R}_{\ge 0}$, $\mathbb{R}_{>0}$ | — — km |
| $c_n$ | est · lab content score: standardised XCH₄ of the patch around $n$ | $\mathbb{R}$ | — |

(bg-kernels-attention-lab)=
## The lab: tap a cell

The four maps show the same scene. The first is the observed field with clouds hatched. The other three show the weight each method puts on every observed cell to predict the ringed query cell. Each weight map is scaled to its own largest $\vert w \vert$. Every section below refers back to this panel.

:::{figure} ../images/bg-kernels-attention/lab.png
:label: bg-kernels-attention-fig-lab
:alt: Observed XCH4 field with clouds, and the kriging, Nadaraya-Watson and attention weight maps for the query cell under the plume cloud, with the four attention heads

**The four weight maps for the query cell under the plume cloud.** In the source this is a live lab; here it is fixed at its first preset: query (77.5, 77.5) km, cloud-flagged, truth 1,930.0 ppb; lengthscale ℓ = 15 km, kriging noise σ{sub}`ε` = 2.5 ppb, content gain γ = 1.5, upwind gain β = 0, and the ℓ{sub}`h` = 20 km head selected. Below the maps, the weight maps of the four heads of the ℓ{sub}`h` ladder.
:::

| Operator | $\hat{f}_*$ ppb | error ppb | $\sigma_*$ ppb | $\sum w$ | min $w$ | $N_\text{eff}$ |
|---|---|---|---|---|---|---|
| GP (kriging) | 1,924.0 | −6.0 | 7.8 | 0.78 | −0.233 | 0.3 |
| NW | 1,915.9 | −14.1 | — | 1.00 | +0.000 | 60 |
| A, ℓ_h = 10 km | 1,924.4 | −5.6 | — | 1.00 | +0.000 | 23 |
| A, ℓ_h = 20 km | 1,922.3 | −7.7 | — | 1.00 | +0.000 | 42 |
| A, ℓ_h = 40 km | 1,920.2 | −9.8 | — | 1.00 | +0.000 | 79 |
| A, ℓ_h = 80 km | 1,919.1 | −10.9 | — | 1.00 | +0.000 | 122 |
| MH, 4 heads averaged | 1,921.5 | −8.5 | — | — | — | — |

$N_\text{eff} = (\sum_n w_{*n})^2 / \sum_n w_{*n}^2$ counts how many cells effectively vote. When kriging's weights cancel each other it can fall below one.

(bg-kernels-attention-s-krig)=
## 1 · Kriging solves for its weights

Under the plume cloud there is no measurement, only 763 clear cells around it. Kriging treats the XCH₄ field as a draw from a Gaussian process, conditions on those cells, and reports the posterior mean and variance at the query. The weights it puts on each cell come out of a linear solve against the Gram matrix of the observed cells. That solve is the step every later operator on this page drops.

::::{admonition} Model · Kriging is the GP posterior mean under four assumptions
:class: tip

**1 · Joint**

Everything in the scene: the observations $\vect{y}$, the latent field at the observed cells $\vect{f}$, and the value we want under the cloud $f_*$, with the hyperparameters fixed after the semicolon.

$$
p(\vect{y}, \vect{f}, f_*; \gvect{\theta}) = p(\vect{f}, f_*; \gvect{\theta}) p(\vect{y} \mid \vect{f}, f_*; \gvect{\theta})
$$

**2 · Factorisation** *(uses [A1](#bg-kernels-attention-a1))*

Each retrieval depends only on the field at its own cell, so the likelihood splits per cell and does not involve $f_*$:

$$
p(\vect{y}, \vect{f}, f_*; \gvect{\theta}) = p(\vect{f}, f_*; \gvect{\theta}) \prod_{n=1}^{N_{\Omega_y}} p(y_n \mid f_n; \gvect{\theta})
$$

**3 · Objective**

The prediction is the mode of the posterior of $f_*$. Integrate out $\vect{f}$ and write it as a cost to minimise:

$$
\mathcal{J}(f_*) = -\log \int p(\vect{y}, \vect{f}, f_*; \gvect{\theta}) \mathrm{d}\vect{f}
$$

$$
\hat{f}_* = \mathrm{argmin}_{f_*} \mathcal{J}(f_*)
$$

Nothing so far is Gaussian. The assumptions say what makes the integral closed-form.

**4 · Assumptions**

:::{prf:assumption} A1 · Independent Gaussian noise
:label: bg-kernels-attention-a1

$$
p(y_n \mid f_n; \gvect{\theta}) = \mathcal{N}(y_n; f_n, \sigma_\varepsilon^2)
$$

*Breaks when retrieval errors are correlated along track (albedo, aerosol); a full $\gmat{\Sigma}_\varepsilon$ fixes it.*
:::

:::{prf:assumption} A2 · Gaussian-process prior
:label: bg-kernels-attention-a2

$$
f \sim \mathcal{GP}(\mu_f, k)
$$

*Breaks for plumes: XCH₄ has a heavy right tail and the plume is a non-stationary feature. Warped or non-stationary GPs fix it.*
:::

:::{prf:assumption} A3 · Stationary RBF kernel
:label: bg-kernels-attention-a3

$$
k(\vect{s}, \vect{s}') = \sigma_k^2 \exp(-\frac{\Vert \vect{s} - \vect{s}' \Vert^2}{2 \ell^2})
$$

*Breaks at plume edges, which are sharper than any single $\ell$ allows; a Matérn or non-stationary kernel helps.*
:::

:::{prf:assumption} A4 · Plug-in mean
:label: bg-kernels-attention-a4

Replace $\mu_f$ by the scene mean $\bar{y}$ of the observed cells. (This is simple kriging. Ordinary kriging estimates the mean jointly by forcing $\sum_n w_{*n} = 1$.)
:::

**5 · Result** *(uses [A1](#bg-kernels-attention-a1), [A2](#bg-kernels-attention-a2), [A3](#bg-kernels-attention-a3), [A4](#bg-kernels-attention-a4))*

The posterior of $f_*$ is Gaussian, so its mode is its mean:

$$
\hat{f}_* = \bar{y} + \mat{K}_{*S} (\mat{K}_{SS} + \sigma_\varepsilon^2 \mat{I})^{-1} (\vect{y} - \bar{y} \vect{1})
$$

$$
\sigma_*^2 = \sigma_k^2 - \mat{K}_{*S} (\mat{K}_{SS} + \sigma_\varepsilon^2 \mat{I})^{-1} \mat{K}_{*S}^\top
$$

Naming $\vect{w}_* = (\mat{K}_{SS} + \sigma_\varepsilon^2 \mat{I})^{-1} \mat{K}_{*S}^\top$ gives lines 4 and 5 of the GP box.

**Where**

| Symbol | Meaning | Space | Unit |
|---|---|---|---|
| $\vect{f}$ | latent field at the observed cells | $\mathbb{R}^{N_{\Omega_y}}$ | ppb |
| $\mu_f$ | prior mean of the field | $\mathbb{R}$ | ppb |
| $k$ | kernel: prior covariance between two cells | $\mathbb{R}^2 \times \mathbb{R}^2 \to \mathbb{R}$ | ppb² |
| $\mat{K}_{SS}$ | $k$ on all pairs of observed cells | $\mathbb{R}^{N_{\Omega_y} \times N_{\Omega_y}}$ | ppb² |
| $\mat{K}_{*S}$ | $k$ between the query and each observed cell | $\mathbb{R}^{1 \times N_{\Omega_y}}$ | ppb² |
| $\sigma_*^2$ | posterior variance at the query | $\mathbb{R}_{\ge 0}$ | ppb² |
| $\mathcal{J}$ | cost: negative log posterior of $f_*$, up to a constant | $\mathbb{R}$ | — |
::::

**Use · `gp_posterior_mean`** · L3 → L4 · one Cholesky per scene, one solve per gap cell

$$
\bar{y} = \frac{1}{N_{\Omega_y}} \sum_{n=1}^{N_{\Omega_y}} y_n \tag{1}
$$

$$
[\mat{K}_{SS}]_{nn'} = \sigma_k^2 \exp(-\Vert \vect{s}_n - \vect{s}_{n'} \Vert^2 / 2 \ell^2) \tag{2}
$$

$$
[\mat{K}_{*S}]_{n} = \sigma_k^2 \exp(-\Vert \vect{s}_* - \vect{s}_n \Vert^2 / 2 \ell^2) \tag{3}
$$

$$
\vect{w}_* = (\mat{K}_{SS} + \sigma_\varepsilon^2 \mat{I})^{-1} \mat{K}_{*S}^\top \tag{4}
$$

$$
\hat{f}_* = \bar{y} + \vect{w}_*^\top (\vect{y} - \bar{y} \vect{1}) \tag{5}
$$

$$
\sigma_*^2 = \sigma_k^2 - \mat{K}_{*S} \vect{w}_* \tag{6}
$$

| Role | Symbol | Name | Shape | Unit | Note |
|---|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\vect{y}}$ | observed XCH₄ | `(obs,)` | ppb | clear cells only |
|  | $\rIn{\mat{S}_y}$ | observed cell centres | `(obs, 2)` | km |  |
|  | $\rIn{\vect{s}_*}$ | query cell centre | `(2,)` | km |  |
| <span class="gs-role gs-role-ext">External input</span> | none |  | — |  | wind and geometry play no part |
| <span class="gs-role gs-role-par">Parameter</span> | $\rPar{\ell}$ | lengthscale | `()` | km | from the Train card |
|  | $\rPar{\sigma_k}$, $\rPar{\sigma_\varepsilon}$ | amplitude and noise | `(), ()` | ppb |  |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{\bar{y}}$ | scene mean | `()` | ppb | eq. 1 |
|  | $\rEst{\mat{K}_{SS}}$, $\rEst{\mat{K}_{*S}}$ | kernel matrices | `(obs, obs), (1, obs)` | ppb² | eqs. 2–3 |
|  | $\rEst{\vect{w}_*}$ | weights | `(obs,)` | — | eq. 4, a Cholesky solve |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\hat{f}_*}$ | predicted XCH₄ | `()` | ppb | eq. 5 |
|  | $\rOut{\sigma_*}$ | posterior standard deviation | `()` | ppb | eq. 6 |

The Cholesky of $\mat{K}_{SS} + \sigma_\varepsilon^2 \mat{I}$ costs about $N_{\Omega_y}^3 / 3 = 1.5 \times 10^8$ flops here and is shared by every gap cell. The kernel is swappable; the solve is not.

**Train · `fit_gp_hyperparameters`** · offline · once per region or season, on clear-sky scenes

$$
\mathcal{L}_\text{NLL}(\gvect{\theta}) = \frac{1}{2} \Vert \vect{y} - \bar{y} \vect{1} \Vert^2_{(\mat{K}_{SS} + \sigma_\varepsilon^2 \mat{I})^{-1}} + \frac{1}{2} \log \vert \mat{K}_{SS} + \sigma_\varepsilon^2 \mat{I} \vert + \frac{N_{\Omega_y}}{2} \log 2 \pi \tag{1}
$$

$$
\gvect{\theta}^\star = \mathrm{argmin}_{\gvect{\theta}} \mathcal{L}_\text{NLL}(\gvect{\theta}) \tag{2}
$$

| Role | Symbol | Name | Shape | Unit | Note |
|---|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{(\vect{y}, \mat{S}_y)}$ | clear cells of past scenes | `(scene, obs), (scene, obs, 2)` | ppb, km |  |
| <span class="gs-role gs-role-par">Parameter</span> | $\rPar{\gvect{\theta}^\star = (\ell, \sigma_k, \sigma_\varepsilon)}$ |  | `(3,)` | km, ppb, ppb | eq. 2; summed over scenes in practice |

:::{admonition} Units check · The kriging weights are dimensionless
:class: note

| Expression | Check |
|---|---|
| $\mat{K}_{SS} + \sigma_\varepsilon^2 \mat{I}$, $\mat{K}_{*S}$ | $\mathrm{ppb^2}$ |
| $\vect{w}_* = (\mat{K}_{SS} + \sigma_\varepsilon^2 \mat{I})^{-1} \mat{K}_{*S}^\top$ | $\mathrm{ppb^{-2}} \cdot \mathrm{ppb^2} = 1$ → $\sum_n w_{*n} = 0.78$ |
| $\hat{f}_* = \bar{y} + \vect{w}_*^\top (\vect{y} - \bar{y} \vect{1})$ | $\mathrm{ppb} + 1 \cdot \mathrm{ppb} = \mathrm{ppb}$ → 1,924.0 ppb |
| $\sigma_*^2 = \sigma_k^2 - \mat{K}_{*S} \vect{w}_*$ | $\mathrm{ppb^2} - \mathrm{ppb^2} \cdot 1$ → $\sigma_* = 7.8$ ppb |
| $\hat{f}_* - f(\vect{s}_*)$ | ✓ −6.0 ppb, inside $\pm \sigma_*$ |
:::

:::{caution} Watch out

Simple kriging weights need not sum to one: under the plume cloud $\sum_n w_{*n} = 0.78$, so 22% of the local anomaly is pulled back towards $\bar{y} = 1{,}910.9$ ppb. Far from any clear cell the prediction reverts to the scene mean, not to the nearest observation.
:::

:::{note} Running example · kriging

At $\vect{s}_* = (77.5, 77.5)$ km the solve concentrates weight on the ring of clear cells at the cloud edge, with the smallest weight −0.23. The prediction is 1,924.0 ± 7.8 ppb against a truth of 1,930.0 ppb.
:::

(bg-kernels-attention-s-nw)=
## 2 · Nadaraya–Watson normalises instead

Drop the Gram matrix and keep only the kernel row between the query and each clear cell. Divide by its sum and you have weights that are non-negative and sum to one: a local weighted average. That is the Nadaraya–Watson smoother. It has its own probabilistic reading, as a conditional mean under a kernel density estimate, and that reading shows exactly which assumption replaced the solve.

::::{admonition} Model · Nadaraya–Watson is a conditional mean under a kernel density estimate
:class: tip

**1 · Joint**

The joint density of a cell's location and its XCH₄, which we never write down directly; we only have the clear-cell pairs $(\vect{s}_n, y_n)$.

$$
p(\vect{s}, y)
$$

**2 · Factorisation**

Condition on the query location:

$$
p(y \mid \vect{s}_*) = \frac{p(\vect{s}_*, y)}{\int p(\vect{s}_*, y') \mathrm{d}y'}
$$

**3 · Objective**

Under squared loss the best single number is the conditional mean:

$$
\mathcal{J}(c) = \int (y - c)^2 p(y \mid \vect{s}_*) \mathrm{d}y
$$

$$
\hat{f}_* = \mathrm{argmin}_c \mathcal{J}(c) = \mathbb{E}[y \mid \vect{s}_*]
$$

**4 · Assumptions**

:::{prf:assumption} A1 · Independent pairs
:label: bg-kernels-attention-a1-2

The $(\vect{s}_n, y_n)$ are i.i.d. draws from $p(\vect{s}, y)$. (Breaks for any spatial field: neighbouring cells are correlated, which is exactly what kriging's solve accounts for. NW therefore double-counts clustered cells.)
:::

:::{prf:assumption} A2 · Product kernel density estimate
:label: bg-kernels-attention-a2-2

$$
\hat{p}(\vect{s}, y) = \frac{1}{N_{\Omega_y}} \sum_{n=1}^{N_{\Omega_y}} \kappa_\ell(\vect{s} - \vect{s}_n) \kappa_b(y - y_n)
$$

*Breaks when $N_{\Omega_y}$ is small relative to the dimension of $\vect{s}$, the curse of dimensionality.*
:::

:::{prf:assumption} A3 · Symmetric $y$-kernel
:label: bg-kernels-attention-a3-2

$$
\int y \kappa_b(y - y_n) \mathrm{d}y = y_n
$$

*Holds for any symmetric $\kappa_b$ that integrates to one; its bandwidth $b$ then drops out.*
:::

:::{prf:assumption} A4 · RBF space kernel
:label: bg-kernels-attention-a4-2

$$
\kappa_\ell(\Delta \vect{s}) \propto \exp(-\frac{\Vert \Delta \vect{s} \Vert^2}{2 \ell^2})
$$

*The normalising constant cancels in the ratio, so only the shape matters.*
:::

**5 · Result** *(uses [A1](#bg-kernels-attention-a1), [A2](#bg-kernels-attention-a2), [A3](#bg-kernels-attention-a3), [A4](#bg-kernels-attention-a4))*

$$
\hat{f}_* = \frac{\sum_{n} \kappa_\ell(\vect{s}_* - \vect{s}_n) y_n}{\sum_{n'} \kappa_\ell(\vect{s}_* - \vect{s}_{n'})}
$$

Writing the kernel as $\exp(a_{*n})$ gives lines 1–3 of the NW box.

**Where**

| Symbol | Meaning | Space | Unit |
|---|---|---|---|
| $\hat{p}$ | kernel density estimate of the joint | $\mathbb{R}^2 \times \mathbb{R} \to \mathbb{R}_{\ge 0}$ | km⁻² ppb⁻¹ |
| $\kappa_\ell$ | smoothing kernel in space, bandwidth $\ell$ | $\mathbb{R}^2 \to \mathbb{R}_{\ge 0}$ | km⁻² |
| $\kappa_b$ | smoothing kernel in XCH₄, bandwidth $b$ | $\mathbb{R} \to \mathbb{R}_{\ge 0}$ | ppb⁻¹ |
| $c$ | a candidate prediction | $\mathbb{R}$ | ppb |
| $\mathcal{J}$ | expected squared error | $\mathbb{R}_{\ge 0}$ | ppb² |
::::

:::{prf:definition} An RBF kernel is already a softmax

Expand the exponent of the RBF:

$$
-\frac{\Vert \vect{s}_* - \vect{s}_n \Vert^2}{2 \ell^2} = \frac{\vect{s}_*^\top \vect{s}_n}{\ell^2} - \frac{\Vert \vect{s}_* \Vert^2}{2 \ell^2} - \frac{\Vert \vect{s}_n \Vert^2}{2 \ell^2}
$$

The $\Vert \vect{s}_* \Vert^2$ term is the same for every $n$ and cancels in the normalisation. If every $\Vert \vect{s}_n \Vert$ is equal too, the NW weights are exactly a softmax of dot products:

$$
w_{*n} = \op{softmax}_n(\frac{\vect{s}_*^\top \vect{s}_n}{\ell^2})
$$

On Earth this holds exactly. Take the coordinates as unit vectors $\vect{s}_n \in S^2$. Then $\Vert \vect{s}_n - \vect{s}_{n'} \Vert^2 = 2 - 2 \vect{s}_n^\top \vect{s}_{n'}$, and an RBF on chord distance is the von Mises–Fisher kernel $\exp(\vect{s}_n^\top \vect{s}_{n'} / \ell^2)$. In a transformer, LayerNorm holds token norms nearly constant, so the dot-product logit behaves like a negative squared distance, and $\sqrt{D_q}$ plays the part of $\ell^2$.

**Where**

| Symbol | Meaning | Space | Unit |
|---|---|---|---|
| $S^2$ | the unit sphere; $\ell$ is then measured in Earth radii | $\subset \mathbb{R}^3$ | — |
| $\op{softmax}_n$ | $\exp(a_n) / \sum_{n'} \exp(a_{n'})$, taken over $n$ | $\mathbb{R}^{N} \to [0, 1]^{N}$ | — |
:::

**Use · `nadaraya_watson`** · L3 → L4 · one call per gap cell, no solve

$$
a_{*n} = -\Vert \vect{s}_* - \vect{s}_n \Vert^2 / 2 \ell^2 \tag{1}
$$

$$
w_{*n} = \exp(a_{*n}) / \sum_{n'} \exp(a_{*n'}) \tag{2}
$$

$$
\hat{f}_* = \sum_{n} w_{*n} y_n \tag{3}
$$

| Role | Symbol | Name | Shape | Unit | Note |
|---|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\vect{y}}$ | observed XCH₄ | `(obs,)` | ppb |  |
|  | $\rIn{\mat{S}_y}$, $\rIn{\vect{s}_*}$ | cell centres | `(obs, 2), (2,)` | km |  |
| <span class="gs-role gs-role-ext">External input</span> | none |  | — |  |  |
| <span class="gs-role gs-role-par">Parameter</span> | $\rPar{\ell}$ | bandwidth | `()` | km | tuned by leave-one-out cross-validation |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{\vect{a}_*}$ | logits | `(obs,)` | — | eq. 1 |
|  | $\rEst{\vect{w}_*}$ | weights | `(obs,)` | — | eq. 2; non-negative, sum to one |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\hat{f}_*}$ | predicted XCH₄ | `()` | ppb | eq. 3; always inside $[\min_n y_n, \max_n y_n]$ |

No uncertainty comes out. Replacing the RBF in line 1 with any other kernel keeps the operator a Nadaraya–Watson smoother.

:::{admonition} Units check · The softmax sees only ratios of lengths
:class: note

| Expression | Check |
|---|---|
| $a_{*n} = -\Vert \vect{s}_* - \vect{s}_n \Vert^2 / 2 \ell^2$ | $\mathrm{km^2} / \mathrm{km^2} = 1$ |
| $w_{*n} = \exp(a_{*n}) / \sum_{n'} \exp(a_{*n'})$ | $1$ → $\sum_n w_{*n} = 1.00$, $N_\text{eff} = 60$ cells |
| $\hat{f}_* = \sum_n w_{*n} y_n$ | $1 \cdot \mathrm{ppb}$ → 1,915.9 ppb |
| sphere: $\ell / R_\oplus$ | $50 \ \mathrm{km} / 6371 \ \mathrm{km}$ → 0.0078 |
| $\hat{f}_* - f(\vect{s}_*)$ | ✓ −14.1 ppb, and no σ to flag it |
:::

:::{caution} Watch out

Every clear cell votes on its own (A1). Most clear cells within reach of the plume cloud are background, so most of the 60 effective voters are too, and Nadaraya–Watson lands 14.1 ppb low. Shrinking $\ell$ narrows the disc but leaves fewer voters, so the estimate gets noisier.
:::

:::{note} Running example · Nadaraya–Watson

Same query, same $\ell = 15$ km: a smooth, round footprint in the lab with no negative weights, and 1,915.9 ppb against a truth of 1,930.0 ppb.
:::

(bg-kernels-attention-s-att)=
## 3 · An attention head is Nadaraya–Watson on learned features

Give every cell a token: a feature vector $\vect{z}_n$ that could hold the retrieved XCH₄, SWIR albedo, aerosol optical depth, surface pressure and a position encoding. Cloud-flagged cells get tokens too, built from what surrounds them, so they can ask questions even though they cannot answer them. An attention head maps each token to a query, a key and a value, scores every query against every key, and returns a softmax-weighted average of values. That is the NW box with $\vect{s}$ replaced by learned features and a dot product in place of the distance.

:::{prf:definition} The attention weight is a bilinear-exponential kernel

Substitute lines 1–2 of the A box into line 4. The logit is a bilinear form in the raw features:

$$
a_{mn} = \frac{\vect{z}_m^\top \mat{A} \vect{z}_n}{\sqrt{D_q}}
$$

$$
\mat{A} = \mat{W}_Q \mat{W}_K^\top
$$

$$
P_{mn} = \frac{o_n \exp(a_{mn})}{\sum_{n'} o_{n'} \exp(a_{mn'})}
$$

- $\mat{A}$ has rank at most $D_q$ and is in general neither symmetric nor positive semi-definite. So $\exp(a_{mn})$ is a smoothing kernel in the NW sense, a non-negative weight, but not a Mercer kernel with an RKHS.
- Tying $\mat{W}_Q = \mat{W}_K$ makes $\mat{A}$ positive semi-definite; the exponential of a positive-definite kernel is positive definite, so the tied head is a Mercer kernel.
- The asymmetry is useful. Whom a downwind plume cell should listen to (its source) is not who should listen to it.
- $\mat{P}$ is row-stochastic: it is the NW hat matrix, the counterpart of the GP's $\mat{K}_{SS} (\mat{K}_{SS} + \sigma_\varepsilon^2 \mat{I})^{-1}$.
- When $\vect{z}$ mixes position and content, the weight factors roughly into a spatial term times a content term. That is a bilateral filter: near and similar.

**Where**

| Symbol | Meaning | Space | Unit |
|---|---|---|---|
| $\mat{A}$ | the head's metric on feature space, rank $\le D_q$ | $\mathbb{R}^{D_z \times D_z}$ | — |
| $D_z, D_q$ | token width and head width | $\mathbb{N}$ | — |
| $o_n$ | 1 if cell $n$ is clear, so only clear cells serve as keys | $\{0, 1\}$ | bool |
| $\mat{P}$ | attention matrix, each row a weight vector like $\vect{w}_*$ | $\mathbb{R}^{N_{\Omega_x} \times N_{\Omega_x}}$ | — |
:::

The general statement is that a head scores each pair of tokens with some function of their features and positions, exponentiates and normalises. The lab cannot train a network, so it uses a head built by hand from three interpretable parts, which is the simple instance below. The general instance learns $\mat{A}$.

::::{tab-set}

:::{tab-item} Simple instance · the lab head

$$
a_{mn} = \gamma c_m c_n - \frac{\Vert \vect{s}_m - \vect{s}_n \Vert}{\ell_h} + \beta \frac{(\vect{s}_m - \vect{s}_n)^\top \vect{u}}{\Vert \vect{u} \Vert L_\beta}
$$

$$
c_n = \frac{\bar{y}^{(p_n)} - \bar{y}}{\hat{\sigma}_y}
$$

The content term is a rank-one $\mat{A}$: plume tokens pull towards plume tokens. Exponentiated, $-\Vert \Delta \vect{s} \Vert / \ell_h$ is a Matérn-½ kernel. The β term rewards keys upwind of the query; it is antisymmetric in $m, n$, so $P_{mn} \ne P_{nm}$. Values are $v_n = y_n$, in ppb.
:::

:::{tab-item} General instance · a trained head

$$
a_{mn} = \frac{\vect{z}_m^\top \mat{W}_Q \mat{W}_K^\top \vect{z}_n}{\sqrt{D_q}}
$$

$\mat{W}_Q$, $\mat{W}_K$ and $\mat{W}_V$ are learned from many scenes (Train card below). Position enters through $\vect{z}$ or through a bias added to $a_{mn}$; the lab's three terms are one point in this family.
:::
::::

Here $\bar{y}^{(p_n)}$ is the mean of the clear cells in patch $\Omega_x^{(p_n)}$, the smallest square window around cell $n$ that holds at least three of them. Patches overlap, so a token under a cloud still carries what its cloud edge saw. $\hat{\sigma}_y = 6.3$ ppb is the sample standard deviation of the clear cells, and $L_\beta = 20$ km is a fixed length.

**Use · `attention_head`** · L3 → L4 · one call per scene, all gap cells at once

$$
\vect{q}_m = \mat{W}_Q^\top \vect{z}_m \tag{1}
$$

$$
\vect{k}_n = \mat{W}_K^\top \vect{z}_n \tag{2}
$$

$$
\vect{v}_n = \mat{W}_V^\top \vect{z}_n \tag{3}
$$

$$
a_{mn} = \vect{q}_m^\top \vect{k}_n / \sqrt{D_q} \tag{4}
$$

$$
P_{mn} = o_n \exp(a_{mn}) / \sum_{n'} o_{n'} \exp(a_{mn'}) \tag{5}
$$

$$
\bar{\vect{v}}_m = \sum_{n} P_{mn} \vect{v}_n \tag{6}
$$

| Role | Symbol | Name | Shape | Unit | Note |
|---|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\mat{Z}}$ | token features | `(token, feat)` | — | one row per cell, clear or cloudy |
|  | $\rIn{\vect{o}}$ | observed mask | `(token,)` | bool | only clear cells may serve as keys |
| <span class="gs-role gs-role-ext">External input</span> | none |  | — |  | the lab head adds the wind $\vect{u}$ here |
| <span class="gs-role gs-role-par">Parameter</span> | $\rPar{\mat{W}_Q, \mat{W}_K, \mat{W}_V}$ |  | `(feat, head_feat)` | — | from the Train card; the lab head uses $(\gamma, \beta, \ell_h)$ instead |
| <span class="gs-role gs-role-con">Constant</span> | $\rCon{D_q}$ | head width | `()` | — | sets the temperature $\sqrt{D_q}$ |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{\vect{q}_m, \vect{k}_n, \vect{v}_n}$ |  | `(token, head_feat)` | — | eqs. 1–3 |
|  | $\rEst{a_{mn}}$ | logits | `(token, token)` | — | eq. 4 |
|  | $\rEst{\mat{P}}$ | attention matrix | `(token, token)` | — | eq. 5 |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\bar{\vect{v}}_m}$ | output per token | `(token, head_feat)` | [v] | eq. 6; a convex combination of the clear cells' values |

Trained: the three maps. Swappable: the logit in line 4 (add a position bias, tie $\mat{W}_Q = \mat{W}_K$, use the lab's three terms). Fixed: the softmax and the average, which make it a Nadaraya–Watson smoother.

**Train · `fit_attention_masked`** · offline · many scenes, artificial clouds

$$
\mathcal{L}_\text{MSE}(\gvect{\theta}) = \frac{1}{N_\text{hold}} \sum_{m \in \mathcal{D}_\text{hold}} (y_m - \bar{v}_m)^2 \tag{1}
$$

$$
\gvect{\theta}^\star = \mathrm{argmin}_{\gvect{\theta}} \mathcal{L}_\text{MSE}(\gvect{\theta}) \tag{2}
$$

| Role | Symbol | Name | Shape | Unit | Note |
|---|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{(\mat{Z}, \vect{y}, \vect{o})}$ | past scenes | `(scene, token, …)` | —, ppb, bool | clear cells $\mathcal{D}_\text{hold}$ are hidden at random and treated as cloud |
| <span class="gs-role gs-role-par">Parameter</span> | $\rPar{\gvect{\theta}^\star = (\mat{W}_Q, \mat{W}_K, \mat{W}_V)}$ |  | `(3, feat, head_feat)` | — | eq. 2; here $\mat{W}_V$ has one column, so $\bar{v}_m$ is a scalar in ppb |

:::{admonition} Units check · Every logit is a pure number
:class: note

| Expression | Check |
|---|---|
| $a_{mn} = \vect{q}_m^\top \vect{k}_n / \sqrt{D_q}$ | $1 \cdot 1 / 1$: features are standardised |
| lab: $\gamma c_m c_n$ | $1 \cdot 1 \cdot 1$ |
| lab: $\Vert \vect{s}_m - \vect{s}_n \Vert / \ell_h$ | $\mathrm{km} / \mathrm{km} = 1$ |
| lab: $\beta (\vect{s}_m - \vect{s}_n)^\top \vect{u} / (\Vert \vect{u} \Vert L_\beta)$ | $\mathrm{km} \cdot \mathrm{m\ s^{-1}} / (\mathrm{m\ s^{-1}} \cdot \mathrm{km}) = 1$ |
| $\bar{v}_m = \sum_n P_{mn} y_n$ | $1 \cdot \mathrm{ppb}$ → 1,922.3 ppb at $\ell_h = 20$ km, $\gamma = 1.5$ |
| $\bar{v}_m - f(\vect{s}_*)$ | ✓ −7.7 ppb |
:::

### Code sketch: three smoothers side by side

Every function here is defined on this page, so each is marked `# user`. Read `nadaraya_watson` and `attention_head` line by line: only the logit and the values change. `kriging_mean` has the one line attention never has, the solve.

```{code-block} python
# Shapes: N_Ωy observed cells (obs); N_Ωx = 1,024 cells = tokens (token);
#         D_z token width (feat); D_q head width (head_feat)
# Units:  [y] = ppb;  [s] = km;  [1] = dimensionless
import einx
import jax.numpy as jnp
import lineax as lx
from jaxtyping import Array, Bool, Float

# user
def sq_dist(
    a: Float[Array, "A 2"], b: Float[Array, "B 2"]
) -> Float[Array, "A B"]:
    # Δs_ij = a_i − b_j
    delta = einx.subtract("a c, b c -> a b c", a, b)          # → (A, B, 2)      [s]
    # ‖Δs_ij‖²
    return einx.sum("a b [c]", delta**2)                        # → (A, B)         [s]²

# user
def kriging_mean(s_query, s_obs, y_obs, ell, sigma_k, sigma_eps):
    # ȳ = (1/N_Ωy) ∑ₙ yₙ
    y_bar = einx.mean("[obs]", y_obs)                           # (obs,) → ()     [y]
    # [K_SS]ₙₙ' = σₖ² exp(−‖sₙ − sₙ'‖² / 2ℓ²)
    gram = sigma_k**2 * jnp.exp(-sq_dist(s_obs, s_obs) / (2 * ell**2))   # (obs, obs)  [y]²
    # K_SS + σ_ε² I
    gram = gram + sigma_eps**2 * jnp.eye(gram.shape[0])         # (obs, obs) PSD   [y]²
    # [K_*S]ₙ = σₖ² exp(−‖s_* − sₙ‖² / 2ℓ²)
    cross = sigma_k**2 * jnp.exp(-sq_dist(s_query, s_obs) / (2 * ell**2))  # (Q, obs)  [y]²
    # not pinned (lineax)
    # α = (K_SS + σ_ε² I)⁻¹ (y − ȳ 1)
    op = lx.MatrixLinearOperator(gram, lx.positive_semidefinite_tag)
    alpha = lx.linear_solve(op, y_obs - y_bar, solver=lx.Cholesky()).value  # (obs,)  [y]⁻¹
    # f̂_* = ȳ + K_*S α  (= ȳ + w_*ᵀ(y − ȳ 1))
    return y_bar + einx.dot("q obs, obs -> q", cross, alpha)   # → (Q,)           [y]

# user
def nadaraya_watson(s_query, s_obs, y_obs, ell):
    # a_*ₙ = −‖s_* − sₙ‖² / 2ℓ²
    logits = -sq_dist(s_query, s_obs) / (2 * ell**2)            # → (Q, obs)       [1]
    # w_*ₙ = softmaxₙ(a_*ₙ)
    weights = einx.softmax("q [obs]", logits)                   # (Q, obs) rows → 1 [1]
    # f̂_* = ∑ₙ w_*ₙ yₙ
    return einx.dot("q obs, obs -> q", weights, y_obs)         # → (Q,)           [y]

# user
def attention_head(
    z: Float[Array, "token feat"],
    observed: Bool[Array, "token"],
    w_q: Float[Array, "feat head_feat"],
    w_k: Float[Array, "feat head_feat"],
    w_v: Float[Array, "feat head_feat"],
) -> Float[Array, "token head_feat"]:
    # q_m = W_Qᵀ z_m
    q = einx.dot("t f, f d -> t d", z, w_q)                    # → (token, head_feat) [1]
    # k_n = W_Kᵀ z_n
    k = einx.dot("t f, f d -> t d", z, w_k)                    # → (token, head_feat) [1]
    # v_n = W_Vᵀ z_n
    v = einx.dot("t f, f d -> t d", z, w_v)                    # → (token, head_feat) [v]
    # a_mn = q_mᵀ k_n / √D_q
    logits = einx.dot("m d, n d -> m n", q, k) / jnp.sqrt(q.shape[-1])  # (token, token) [1]
    # a_mn = −∞ where o_n = 0 (cloudy keys)
    logits = einx.where("n, m n, ", observed, logits, -jnp.inf) # (token, token)   [1]
    # P_mn = softmaxₙ(a_mn)
    weights = einx.softmax("m [n]", logits)                     # (token, token) rows → 1 [1]
    # v̄_m = ∑ₙ P_mn v_n
    return einx.dot("m n, n d -> m d", weights, v)             # → (token, head_feat) [v]
```

```{code-block} text
  L3   y, o       (obs,), (token,)     ppb, bool
        │
        ├── GP   K_SS + σ_ε² I  ──solve──▶  w_*     (obs,)   —   may be < 0
        │
        ├── NW   exp(−‖Δs‖²/2ℓ²) ──row-normalise──▶  w_*  (obs,)  —   ≥ 0, ∑ = 1
        │
        └── A    exp(qᵀk/√D_q)  ──row-normalise──▶  P    (token, token)  —
        │
        ▼
  L4   f̂_*  = weighted sum of y    ()      ppb
       σ_*  only from the GP       ()      ppb
```

:::{caution} Watch out

$\mat{P}$ is not a posterior. One head has no notion of redundancy, so two duplicate keys get twice the weight, and it returns no $\sigma_*$. A single layer cannot produce kriging's negative weights; stacks of layers can approximate the solve (von Oswald et al., 2023), but the uncertainty does not come back.
:::

:::{note} Running example · attention

The 20 km head at the plume query gives 1,912.3 ppb with γ = 0, 1,922.3 ppb at γ = 1.5 and 1,933.1 ppb at γ = 3. Raising γ stretches the footprint along the plume, because plume tokens now prefer plume keys. The same data-adaptive kernel that helps here would invent structure where the content score is noise.
:::

(bg-kernels-attention-s-patch)=
## 4 · Tiles make it a kernel between regions; heads make it multi-scale

A vision transformer does not make one token per cell. It cuts the scene into square tiles of $P \times P$ cells, flattens each tile and embeds it, so a token stands for a region. In the notation here those are tiles $\Omega_x^{(r)}$, not patches, because they cover the scene without overlap; the lab's content windows overlap, so they are patches. With tile tokens the logit is a bilinear form on tile vectors, which makes tile attention a learned version of non-local means (Buades, Coll and Morel, 2005): weights from region similarity, values from the regions.

| Your hypothesis | Verdict |
|---|---|
| Tokens are groups of points | Yes: tiles of $P \times P$ cells |
| The kernel acts between groups | Yes: bilinear-exponential on embedded tile vectors |
| Groups are treated as sets | No: $\op{vec}$ keeps the position of each cell inside the tile. The set version would be a mean-embedding kernel, $\frac{1}{\vert A \vert \vert B \vert} \sum_{a \in A} \sum_{b \in B} k(a, b)$ |
| Attention itself is multi-scale | Partly: one head in one layer has one bandwidth. Scale comes from heads, position biases, depth and hierarchy |

**Use · `tiled_multihead_attention`** · L3 → L4 · one call per scene per layer

$$
\vect{z}_r = \mat{W}_E^\top \op{vec}(\vect{y}^{(r)}, \vect{o}^{(r)}) + \gvect{\psi}_r \tag{1}
$$

$$
a^{(h)}_{rr'} = \vect{z}_r^\top \mat{W}_Q^{(h)} \mat{W}_K^{(h)\top} \vect{z}_{r'} / \sqrt{D_q} - \Vert \vect{s}_r - \vect{s}_{r'} \Vert / \ell_h \tag{2}
$$

$$
P^{(h)}_{rr'} = \exp(a^{(h)}_{rr'}) / \sum_{r''} \exp(a^{(h)}_{rr''}) \tag{3}
$$

$$
\bar{\vect{v}}^{(h)}_r = \sum_{r'} P^{(h)}_{rr'} \mat{W}_V^{(h)\top} \vect{z}_{r'} \tag{4}
$$

$$
\vect{z}^\text{out}_r = \sum_{h=1}^{N_{\mathcal{H}}} \mat{W}_O^{(h)\top} \bar{\vect{v}}^{(h)}_r \tag{5}
$$

| Role | Symbol | Name | Shape | Unit | Note |
|---|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\vect{y}^{(r)}, \vect{o}^{(r)}}$ | XCH₄ and mask on tile $r$ | `(tile, row, col)` | ppb, bool | cloudy cells set to 0, with the mask as a second channel |
|  | $\rIn{\vect{s}_r}$ | tile centres | `(tile, 2)` | km |  |
| <span class="gs-role gs-role-ext">External input</span> | none |  | — |  |  |
| <span class="gs-role gs-role-par">Parameter</span> | $\rPar{\mat{W}_E}$, $\rPar{\gvect{\psi}}$ | tile embedding and position encoding | `(pix, feat), (tile, feat)` | ppb⁻¹, — |  |
|  | $\rPar{\mat{W}_Q^{(h)}, \mat{W}_K^{(h)}, \mat{W}_V^{(h)}, \mat{W}_O^{(h)}}$ | per head | `(head, feat, head_feat)` | — |  |
| <span class="gs-role gs-role-con">Constant</span> | $\rCon{\ell_h}$ | head lengthscales | `(head,)` | km | a geometric ladder, as in ALiBi; here 10, 20, 40, 80 km |
|  | $\rCon{D_q}$, $\rCon{N_{\mathcal{H}}}$ | head width and number of heads | `(), ()` | — |  |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{\vect{z}_r}$ | tile tokens | `(tile, feat)` | — | eq. 1 |
|  | $\rEst{a^{(h)}}$, $\rEst{\mat{P}^{(h)}}$ | logits and attention per head | `(head, tile, tile)` | — | eqs. 2–3 |
|  | $\rEst{\bar{\vect{v}}^{(h)}_r}$ | head outputs | `(head, tile, head_feat)` | — | eq. 4 |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\vect{z}^\text{out}_r}$ | updated tile tokens | `(tile, feat)` | — | eq. 5; the next layer's input |

Each head is its own Nadaraya–Watson smoother with its own bandwidth $\ell_h$. Line 5 sums smoothers, which is not a smoother with a summed kernel, because each head normalises separately.

Multi-scale behaviour enters in four places, each a familiar kernel construction:

- **Heads.** The bias $-\Vert \Delta \vect{s} \Vert / \ell_h$ makes each head's spatial factor a Matérn-½ kernel. A geometric ladder of $\ell_h$ is a bank of exponential kernels, the 2-D analogue of ALiBi's slopes $2^{-h}$ (Press et al., 2022).
- **Position bias times content.** $\exp(\text{content} + \text{bias})$ is a product kernel, so each head is local in space and selective in content at the same time.
- **Depth.** Layer $l + 1$ smooths features already smoothed by layer $l$. That is kernel composition, as in deep kernel learning and deep GPs, and the receptive field grows with depth.
- **Hierarchy.** Window attention plus 2 × 2 tile merging (Swin) builds an explicit resolution pyramid, like multigrid.

:::{admonition} Units check · What full attention costs on a Sentinel-2 tile
:class: note

| Expression | Check |
|---|---|
| tokens: $(2000 / 16)^2$ | $(\mathrm{px} / \mathrm{px})^2$ → 15,625 tokens |
| entries of $\mat{P}$: $15625^2$ | → $2.44 \times 10^8$ per head per layer |
| memory in fp32 | $2.44 \times 10^8 \cdot 4 \ \mathrm{B}$ → 0.98 GB |
| lab kriging Cholesky: $N_{\Omega_y}^3 / 3$ | $763^3 / 3$ → $1.5 \times 10^8$ flops |
| both quadratic in memory | ✓ attention avoids the cubic solve, not the quadratic matrix |
:::

:::{caution} Watch out

Averaging heads with equal weights is not free accuracy. At the plume query the four-head average is 1,921.5 ppb, worse than the 10 km head alone at 1,924.4 ppb, because the 80 km head pulls towards the regional mean. A trained $\mat{W}_O^{(h)}$ learns which scale to trust where.
:::

:::{note} Running example · heads

At the plume query with γ = 1.5, the heads give 1,924.4, 1,922.3, 1,920.2 and 1,919.1 ppb for $\ell_h$ = 10, 20, 40 and 80 km, with 23, 42, 79 and 122 effective voters. Wider heads see more cells and more background.
:::

## Worked numbers at the plume query

All rows use the default lab settings unless the setting column says otherwise: $\ell = 15$ km, $\sigma_\varepsilon = 2.5$ ppb, $\gamma = 1.5$, $\beta = 0$. The query is $\vect{s}_* = (77.5, 77.5)$ km, where the truth is 1,930.0 ppb.

| Operator | Setting | $\hat{f}_*$ | Error | $\sum w$ | $N_\text{eff}$ | Unit |
|---|---|---|---|---|---|---|
| GP (kriging) | $\sigma_* = 7.8$ ppb | 1,924.0 | −6.0 | 0.78 | 0.3 | ppb |
| NW | RBF | 1,915.9 | −14.1 | 1.00 | 60 | ppb |
| A, lab head | $\ell_h = 10$ km | 1,924.4 | −5.6 | 1.00 | 23 | ppb |
| A, lab head | $\ell_h = 20$ km | 1,922.3 | −7.7 | 1.00 | 42 | ppb |
| A, lab head | $\ell_h = 40$ km | 1,920.2 | −9.8 | 1.00 | 79 | ppb |
| A, lab head | $\ell_h = 80$ km | 1,919.1 | −10.9 | 1.00 | 122 | ppb |
| MH, equal weights | 4 heads | 1,921.5 | −8.5 | — | — | ppb |
| A, lab head | $\ell_h = 20$ km, γ = 0 | 1,912.3 | −17.7 | 1.00 | 343 | ppb |
| A, lab head | $\ell_h = 20$ km, γ = 3 | 1,933.1 | +3.1 | 1.00 | 6 | ppb |
| A, lab head | $\ell_h = 20$ km, β = 2 | 1,922.4 | −7.6 | 1.00 | 22 | ppb |

(bg-kernels-attention-bridge)=
## Next: random features

Every GP approximation has an attention twin, and the next page takes the first row: the Performer as random Fourier features for the softmax kernel, $\exp(\vect{q}^\top \vect{k}) = \mathbb{E}_{\gvect{\omega}}[\phi_{\gvect{\omega}}(\vect{q}) \phi_{\gvect{\omega}}(\vect{k})]$ with $\phi_{\gvect{\omega}}(\vect{x}) = \exp(\gvect{\omega}^\top \vect{x} - \Vert \vect{x} \Vert^2 / 2)$ and $\gvect{\omega} \sim \mathcal{N}(\vect{0}, \mat{I})$.

| GP side | Attention side | Cost |
|---|---|---|
| Random Fourier features (Rahimi and Recht) | Performer positive features | $\mathcal{O}(N D_\omega)$ |
| Inducing points, $\mat{K}_{S\mathcal{I}} \mat{K}_{\mathcal{I}\mathcal{I}}^{-1} \mat{K}_{\mathcal{I}S}$ | Nyströmformer landmarks | $\mathcal{O}(N N_{\mathcal{I}})$ |
| Covariance tapering, Gaspari–Cohn localisation | Window attention | $\mathcal{O}(N N_\text{window})$ |
| Infinite-width NNGP kernel | Infinite-width attention network (Hron et al., 2020) | exact GP |
| One solve, $(\mat{K}_{SS} + \sigma_\varepsilon^2 \mat{I})^{-1}$ | Many layers approximating gradient steps on it (von Oswald et al., 2023) | $\mathcal{O}(N^2)$ per layer |

---

The scene is synthetic, with a seeded generator: plume, clouds and noise are illustrative, not a TROPOMI retrieval. Lab heads are hand-built, not trained. Every function in the code sketch is page-defined (`# user`); the lineax call is not pinned. Rasmussen and Williams (2006), [Gaussian Processes for Machine Learning](https://gaussianprocess.org/gpml/), ch. 2. Tsai et al. (2019), [Transformer Dissection: a unified understanding of Transformer's attention via the lens of kernel](https://arxiv.org/abs/1908.11775). Buades, Coll and Morel (2005), A non-local algorithm for image denoising, CVPR. Press et al. (2022), [Train short, test long: attention with linear biases](https://arxiv.org/abs/2108.12409) (ALiBi). Choromanski et al. (2021), [Rethinking attention with Performers](https://arxiv.org/abs/2009.14794). Xiong et al. (2021), [Nyströmformer](https://arxiv.org/abs/2102.03902). Hron et al. (2020), [Infinite attention: NNGP and NTK for deep attention networks](https://arxiv.org/abs/2006.10540). von Oswald et al. (2023), [Transformers learn in-context by gradient descent](https://arxiv.org/abs/2212.07677).

:::{admonition} Sources and status
:class: dropdown

From the artifact "Kernels to Attention", an explainer of the Kernels and Gaussian processes series, 1 of 2, converted on 8 December 2026.

Every section of the page is here, in its order. Changed in conversion: the operator boxes became signature tables with the site's role colours, and the numbers inside each box are the box's own; the maths, rendered in the browser by MathJax, is MyST maths, without the sizing macros that break on a phone; the interactive lab is a figure fixed at its first preset, and the table under it holds the lab's numbers at that preset; the series bar's link to the second explainer, on random features, is left out, because that page is not on this site.

Not linked, because their pages are not on this site: nothing.
:::
