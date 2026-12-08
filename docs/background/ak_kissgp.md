---
title: 'Is the averaging kernel a KISS-GP interpolation?'
subtitle: "GeoStack · background · scientific ML · Gaussian processes and observation operators"
short_title: "Averaging kernel vs KISS-GP"
description: "Half yes. Both are a linear map from a GP on a regular grid to the things you observe, so both give an observation covariance . But they act on different axes, they play different roles, and the averaging kernel has a second identity that KISS-GP's weights do not: it is the smoother matrix of the retrieval."
label: bg-ak-kissgp
date: "2026-12-08"
keywords: [averaging kernel, KISS-GP, Gaussian process, observation operator, TROPOMI, methane, inversion]
numbering:
  equation: false
---

+++ {"part": "abstract"}

Half yes. Both are a linear map $\mat{H}$ from a GP on a regular grid to the things you observe, so both give an observation covariance $\mat{H} \mat{K} \mat{H}^\top$. But they act on different axes, they play different roles, and the averaging kernel has a second identity that KISS-GP's weights do not: it is the smoother matrix of the retrieval. The page expands a corner of the [scientific ML lens](#lens-scientific-ml): structured kernel interpolation, and the observation operators of a methane inversion.

+++

:::{important} TL;DR · Same algebra, different job

- **The shared core is real.** Any linear map of a Gaussian field is Gaussian, with covariance $\mat{H} \mat{K} \mat{H}^\top$. KISS-GP's $\mat{W} \mat{K}_{UU} \mat{W}^\top$ and a column operator's $\tilde{\mat{A}} \mat{K}_z \tilde{\mat{A}}^\top$ are both instances.
- **KISS-GP's $\mat{W}$ is horizontal and approximate.** It interpolates a grid to a point: 16 nonzeros per row in 2-D, rows sum to 1, and the error vanishes as the grid gets finer. It is a computational trick.
- **The column averaging kernel $\tilde{\vect{a}}_n$ is vertical and exact.** It collapses the layer dimension to one XCH₄ number: dense over all layers, not summing to 1, and set by the instrument's physics. You cannot refine it away.
- **In a methane inversion they compose.** One observation row is $\tilde{\vect{a}}_n^\top \otimes \vect{w}_n^\top$. With a separable prior $\mat{K}_z \otimes \mat{K}_s$, the column covariance is $(\tilde{\mat{A}} \mat{K}_z \tilde{\mat{A}}^\top) \circ (\mat{W} \mat{K}_s \mat{W}^\top)$.
- **What you were missing:** the averaging kernel comes from the retrieval's *posterior*. With an identity Jacobian it is exactly the GP smoother matrix $\mat{K}(\mat{K} + \sigma^2 \mat{I})^{-1}$, and its trace, the DOFS, is the GP's effective degrees of freedom. $\mat{W}$ lives in the prior and has no such meaning.
- **Notation trap:** in Rodgers' notation $\mat{K}$ is the Jacobian, so "$\mat{A} \mat{K} \mat{A}^\top$" reads two ways. On this page $\mat{J}$ is a Jacobian and every $\mat{K}$ is a covariance.
:::

## Four operators from the model grid to XCH₄ covariance

Read top to bottom: a 3-D methane prior on the model grid, KISS-GP-style interpolation to each TROPOMI pixel, the column averaging kernel collapsing height, and the covariance of the resulting columns.

**[K · Separable prior on the model grid](#bg-ak-kissgp-s1)**

$$
[\mat{K}_z]_{lk} = \sigma_z^2 \exp(-(p_l - p_k)^2 / 2 \ell_z^2) \tag{1}
$$

$$
[\mat{K}_s]_{gg'} = \exp(-\Vert \vect{g}_g - \vect{g}_{g'} \Vert^2 / 2 \ell_s^2) \tag{2}
$$

$$
\vect{x} \sim \mathcal{N}(\gvect{\mu}_x, \mat{K}_z \otimes \mat{K}_s) \tag{3}
$$

| Role | Symbol | Shape | Unit | Note |
|---|---|---|---|---|
| <span class="gs-role gs-role-ext">External input</span> | $\rExt{\gvect{\mu}_x}$ | `(layer, cell)` | ppb | model background |
| <span class="gs-role gs-role-par">Parameter</span> | $\rPar{\sigma_z, \ell_z, \ell_s}$ | `(), (), ()` | ppb, hPa, km |  |
| <span class="gs-role gs-role-con">Constant</span> | $\rCon{p_l}$, $\rCon{\vect{g}_g}$ | `(layer,), (cell, 2)` | hPa, km |  |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{\mat{K}_z}$ | `(layer, layer)` | ppb² | eq. 1 |
|  | $\rEst{\mat{K}_s}$ | `(cell, cell)` | — | eq. 2 |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\vect{x}}$ | `(layer, cell)` | ppb | eq. 3 |

*↓ interpolate each layer to the pixel centre*

**[W · Horizontal: KISS-GP interpolation](#bg-ak-kissgp-s2)**

$$
[\mat{W}]_{ng} = c((s_{n,1} - g_{g,1}) / \Delta s) c((s_{n,2} - g_{g,2}) / \Delta s) \tag{1}
$$

$$
\vect{x}_n = (\mat{I}_L \otimes \vect{w}_n^\top) \vect{x} \tag{2}
$$

| Role | Symbol | Shape | Unit | Note |
|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\vect{x}}$ | `(layer, cell)` | ppb |  |
| <span class="gs-role gs-role-ext">External input</span> | $\rExt{\vect{s}_n}$ | `(pixel, 2)` | km | pixel centres |
| <span class="gs-role gs-role-par">Parameter</span> | none |  |  | nothing fitted |
| <span class="gs-role gs-role-con">Constant</span> | $\rCon{\Delta s}$, $\rCon{c}$, $\rCon{\vect{g}_g}$ | `(), fn, (cell, 2)` | km, —, km |  |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{\mat{W}}$ | `(pixel, cell)` | — | eq. 1 · 16 nnz/row |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\vect{x}_n}$ | `(pixel, layer)` | ppb | eq. 2 |

*↓ collapse height with the column averaging kernel*

**[Ã · Vertical: column averaging kernel](#bg-ak-kissgp-s3)**

$$
\tilde{\vect{a}}_n = \vect{h} \odot \vect{a}_n \tag{1}
$$

$$
y_n = \vect{h}^\top \vect{x}_{a,n} + \tilde{\vect{a}}_n^\top (\vect{x}_n - \vect{x}_{a,n}) \tag{2}
$$

| Role | Symbol | Shape | Unit | Note |
|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\vect{x}_n}$ | `(pixel, layer)` | ppb |  |
| <span class="gs-role gs-role-ext">External input</span> | $\rExt{\vect{a}_n}$ | `(pixel, layer)` | — | from the L2 file |
|  | $\rExt{\vect{x}_{a,n}}$ | `(pixel, layer)` | ppb | retrieval prior |
| <span class="gs-role gs-role-par">Parameter</span> | none |  |  | nothing fitted |
| <span class="gs-role gs-role-con">Constant</span> | $\rCon{\vect{h}}$ | `(layer,)` | — | pressure weights, sum 1 |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{\tilde{\vect{a}}_n}$ | `(pixel, layer)` | — | eq. 1 |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{y_n}$ | `(pixel,)` | ppb | eq. 2 |

*↓ push the prior through both maps*

**[Cov · Covariance of the observed columns](#bg-ak-kissgp-s4)**

$$
\mat{C}_z = \tilde{\mat{A}} \mat{K}_z \tilde{\mat{A}}^\top \tag{1}
$$

$$
\mat{C}_s = \mat{W} \mat{K}_s \mat{W}^\top \tag{2}
$$

$$
\op{Cov}(\vect{y}) = \mat{C}_z \circ \mat{C}_s + \mat{R} \tag{3}
$$

| Role | Symbol | Shape | Unit | Note |
|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\tilde{\mat{A}}}$, $\rIn{\mat{W}}$ | `(pixel, layer), (pixel, cell)` | — |  |
|  | $\rIn{\mat{K}_z}$, $\rIn{\mat{K}_s}$ | `(layer, layer), (cell, cell)` | ppb², — |  |
| <span class="gs-role gs-role-ext">External input</span> | $\rExt{\mat{R}}$ | `(pixel, pixel)` | ppb² | retrieval error |
| <span class="gs-role gs-role-par">Parameter</span> | none |  |  | inherits θ of box K |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{\mat{C}_z}$ | `(pixel, pixel)` | ppb² | eq. 1 |
|  | $\rEst{\mat{C}_s}$ | `(pixel, pixel)` | — | eq. 2 |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\op{Cov}(\vect{y})}$ | `(pixel, pixel)` | ppb² | eq. 3 |

:::{note} Running example · Three TROPOMI pixels over a 25 km model grid

A regional methane inversion: a model on a 25 km grid with 12 retrieval layers, observed by TROPOMI XCH₄. Two pixels are along-track neighbours, the third is 60 km away. The averaging-kernel shape and prior values are illustrative but consistent; every number on this page was computed from them.

| Quantity | Symbol | Role | Value | Unit |
|---|---|---|---|---|
| Pixel footprint | — | size | 7 × 5.5 | km |
| Retrieval layers, equal Δp | $L$ | size | 12 | — |
| Layer thickness | $\Delta p$ | size | 84.4 | hPa |
| Pressure weight per layer | $h_l$ | const | 1/12 | — |
| Column AK, surface → top | $a_{n,l}$ | u | 0.85 … 1.03 … 0.75 | — |
| Sum of weighted AK | $\sum_l \tilde{a}_{n,l}$ | est | 0.949 | — |
| Vertical prior std, length | $\sigma_z, \ell_z$ | θ | 20, 250 | ppb, hPa |
| Model grid spacing | $\Delta s$ | const | 25 | km |
| Horizontal length scale | $\ell_s$ | θ | 50 | km |
| Pixel separations | $\Vert \vect{s}_1 - \vect{s}_2 \Vert$, $\Vert \vect{s}_1 - \vect{s}_3 \Vert$ | u | 7, 60 | km |
:::

$n = 1, \ldots, N$ indexes pixels; $l, k = 1, \ldots, L$ index layers, surface first; $g, g' = 1, \ldots, G$ index horizontal grid cells. The state $\vect{x}$ stacks layers outermost, so $\mat{K}_z \otimes \mat{K}_s$ is its covariance.

| Symbol | Role | Shape | Unit |
|---|---|---|---|
| $\vect{x}$ | state · CH₄ mole fraction on the model grid | $\mathbb{R}^{L G}$ `(layer, cell)` | ppb |
| $\vect{x}_n$ | est · profile at pixel $n$ | $\mathbb{R}^{L}$ `(layer,)` | ppb |
| $y_n$ | out · modelled XCH₄ at pixel $n$ | $\mathbb{R}$ | ppb |
| $\mat{K}_z$, $\mat{K}_s$ | θ-derived · vertical covariance, horizontal correlation | $\mathbb{R}^{L \times L}$, $\mathbb{R}^{G \times G}$ | ppb² — |
| $\mat{W}$, $\vect{w}_n$ | est · interpolation matrix, its row $n$ | $\mathbb{R}^{N \times G}$, $\mathbb{R}^{G}$ | — |
| $\vect{h}$ | const · pressure weighting function | $\mathbb{R}^{L}$ | — |
| $\vect{a}_n$, $\tilde{\vect{a}}_n$ | u · column AK, and pressure-weighted AK | $\mathbb{R}^{L}$ | — |
| $\tilde{\mat{A}}$ | est · rows $\tilde{\vect{a}}_n^\top$ stacked | $\mathbb{R}^{N \times L}$ | — |
| $\vect{x}_{a,n}$ | u · the retrieval's own prior profile | $\mathbb{R}^{L}$ | ppb |
| $\mat{A}$ | profile averaging kernel $\partial \hat{\vect{x}} / \partial \vect{x}$ (§5) | $\mathbb{R}^{L \times L}$ | — |
| $\mat{J}$ | Jacobian of the radiance forward model (Rodgers' $\mat{K}$) | $\mathbb{R}^{M \times L}$ | [L] ppb⁻¹ |
| $\mat{R}$ | u · XCH₄ retrieval error covariance | $\mathbb{R}^{N \times N}$ | ppb² |

(bg-ak-kissgp-s1)=
## 1 · The shared core: looking at a GP through a linear map

The real problem: the model carries a 3-D field $\vect{x}$ with $L G$ numbers, and TROPOMI reports one XCH₄ number per footprint. Anything that connects them is an observation operator $\mat{H}$. The question you are asking is about the shape of $\mat{H}$, and the one fact that makes both KISS-GP and the averaging kernel tick is this.

:::{prf:definition} Linear maps of a Gaussian stay Gaussian

$$
\vect{x} \sim \mathcal{N}(\gvect{\mu}_x, \mat{K})
$$

$$
\vect{y} = \mat{H} \vect{x}
$$

$$
\vect{y} \sim \mathcal{N}(\mat{H} \gvect{\mu}_x, \mat{H} \mat{K} \mat{H}^\top)
$$

Every row of $\mat{H}$ is a linear functional: point evaluation, interpolation, a footprint average, a weighted vertical integral. The covariance between two observations is the kernel "integrated twice", once against each row.

**Where**

| Symbol | Meaning | Space | Unit |
|---|---|---|---|
| $\mat{H}$ | observation operator | $\mathbb{R}^{N \times L G}$ | — |
| $\mat{K}$ | prior covariance of the state | $\mathbb{R}^{L G \times L G}$ | ppb² |
:::

So your instinct is right at this level: $\mat{W} \mat{K}_{UU} \mat{W}^\top$ and $\tilde{\mat{A}} \mat{K}_z \tilde{\mat{A}}^\top$ are the same sandwich. What differs is which rows $\mat{H}$ has and why.

:::{note} Running example

$L G$ is 12 layers times every grid cell in the domain; $N = 3$ pixels. $\mat{H}$ is $3 \times 12 G$, and almost every entry is zero.
:::

(bg-ak-kissgp-s2)=
## 2 · KISS-GP: $\mat{W}$ stands in for point evaluation

In ordinary GP regression the observation is $f(\vect{s}_n)$, a point evaluation, and the Gram matrix $\mat{K}_{XX}$ is dense, costing $\mathcal{O}(N^3)$. KISS-GP (structured kernel interpolation) replaces each point evaluation by interpolation from a regular grid of inducing points $U$.

:::{prf:definition} Structured kernel interpolation

$$
k(\vect{s}_n, \vect{s}_m) \approx \vect{w}_n^\top \mat{K}_{UU} \vect{w}_m
$$

$$
\mat{K}_{XX} \approx \mat{W} \mat{K}_{UU} \mat{W}^\top
$$

$\vect{w}_n$ holds local cubic convolution weights $c(\cdot)$: 4 per axis, so 16 nonzeros in 2-D, summing to 1. $\mat{K}_{UU}$ on a regular grid with a stationary separable kernel is Kronecker of Toeplitz, so a matrix–vector product costs $\mathcal{O}(N + G \log G)$.

**Where**

| Symbol | Meaning | Space | Unit |
|---|---|---|---|
| $\mat{K}_{UU}$ | kernel on the grid; here $\mat{K}_s$ | $\mathbb{R}^{G \times G}$ | — |
| $c$ | Keys cubic convolution kernel, support $[-2, 2]$ | $\mathbb{R} \to \mathbb{R}$ | — |
:::

The point to hold on to: the "true" row of $\mat{H}$ is a delta at $\vect{s}_n$. $\vect{w}_n$ is an approximation to that delta, chosen because it makes $\mat{K}$ cheap. Refine the grid and $\vect{w}_n^\top \mat{K}_{UU} \vect{w}_m \to k(\vect{s}_n, \vect{s}_m)$.

:::{note} Running example

With $\Delta s = 25$ km and $\ell_s = 50$ km: exact correlation between the 7 km neighbours is 0.990; KISS-GP gives 0.984. For the 60 km pair, 0.487 against 0.487. The diagonal comes out at 0.997, not 1.
:::

:::{caution} Watch out

Cubic weights can be negative and the interpolated diagonal sits slightly below the true variance. That small variance deflation is harmless for regression but matters if you read $\op{diag}(\mat{W} \mat{K}_{UU} \mat{W}^\top)$ as a prior uncertainty; add the diagonal correction if you do.
:::

(bg-ak-kissgp-s3)=
## 3 · The column averaging kernel collapses height

Yes: the column averaging kernel collapses the layer dimension. The retrieved XCH₄ is not the true pressure-weighted column $\vect{h}^\top \vect{x}_n$. It responds to each layer with sensitivity $a_{n,l}$ and falls back to the retrieval's prior $\vect{x}_{a,n}$ where it is blind. To compare a model with TROPOMI you apply the same filter to the model profile.

:::{prf:definition} Column observation operator

$$
\tilde{\vect{a}}_n = \vect{h} \odot \vect{a}_n
$$

$$
y_n = \vect{h}^\top \vect{x}_{a,n} + \tilde{\vect{a}}_n^\top (\vect{x}_n - \vect{x}_{a,n})
$$

$$
\op{Var}(y_n) = \tilde{\vect{a}}_n^\top \mat{K}_z \tilde{\vect{a}}_n
$$

If $\vect{a}_n = \vect{1}$, the retrieval sees every layer perfectly and $y_n = \vect{h}^\top \vect{x}_n$. Deviations from 1 are the instrument: SWIR sensitivity drops near the surface over dark scenes and in the stratosphere.

**Where**

| Symbol | Meaning | Space | Unit |
|---|---|---|---|
| $\vect{h}$ | dry-air pressure weights, $\sum_l h_l = 1$ | $\mathbb{R}^{L}$ | — |
| $\vect{a}_n$ | column averaging kernel, reported per pixel | $\mathbb{R}^{L}$ | — |
| $\vect{x}_{a,n}$ | prior profile used by the retrieval | $\mathbb{R}^{L}$ | ppb |
:::

Compare it with $\vect{w}_n$. $\tilde{\vect{a}}_n$ is dense over all 12 layers, its entries sum to 0.949 rather than 1, and it varies from pixel to pixel with albedo, geometry and aerosol. Above all, it is not an approximation to anything: in the linear regime it is the exact response of the retrieval. A finer vertical grid does not make it go away.

:::{admonition} Units check · One column variance
:class: note

| Expression | Check |
|---|---|
| $\tilde{\vect{a}}_n = \vect{h} \odot \vect{a}_n$ | — ⊙ — = — → sum 0.949 |
| $\tilde{\vect{a}}_n^\top \mat{K}_z \tilde{\vect{a}}_n$ | — · ppb² · — = ppb² → 184.9 ppb² |
| $\vect{h}^\top \mat{K}_z \vect{h}$ | — · ppb² · — = ppb² → 199.2 ppb² |
| $\op{sd}(y_n)$ | ✓ 13.6 ppb with the AK, 14.1 ppb without |
:::

:::{note} Running example

A 20 ppb per-layer prior becomes a 13.6 ppb column prior. The vertical correlation does most of the collapse (20 → 14.1 ppb); the averaging kernel removes another 0.5 ppb by down-weighting the surface and top layers.
:::

(bg-ak-kissgp-s4)=
## 4 · Where they meet: one row, two factors

A real observation operator for XCH₄ does both jobs. Interpolate each layer to the pixel, then collapse the layers. Row $n$ of $\mat{H}$ is therefore a Kronecker product of a vertical and a horizontal row vector, and stacking such rows is the face-splitting (row-wise Kronecker) product.

:::{prf:definition} Separable prior, row-Kronecker operator

$$
\vect{H}_n = \tilde{\vect{a}}_n^\top \otimes \vect{w}_n^\top
$$

$$
\vect{H}_n (\mat{K}_z \otimes \mat{K}_s) \vect{H}_m^\top = (\tilde{\vect{a}}_n^\top \mat{K}_z \tilde{\vect{a}}_m)(\vect{w}_n^\top \mat{K}_s \vect{w}_m)
$$

$$
\op{Cov}(\vect{y}) = (\tilde{\mat{A}} \mat{K}_z \tilde{\mat{A}}^\top) \circ (\mat{W} \mat{K}_s \mat{W}^\top) + \mat{R}
$$

The second line is the mixed-product rule $(\mat{P} \otimes \mat{Q})(\mat{S} \otimes \mat{T}) = \mat{P} \mat{S} \otimes \mat{Q} \mat{T}$ applied to a 1-row and 1-column factor. The column covariance is a Hadamard product: a vertical AK sandwich times a KISS-GP sandwich.

**Where**

| Symbol | Meaning | Space | Unit |
|---|---|---|---|
| $\vect{H}_n$ | row $n$ of the observation operator | $\mathbb{R}^{1 \times L G}$ | — |
| $\circ$ | elementwise (Hadamard) product | $(N, N) \times (N, N)$ |  |
:::

This is the clean statement of your hunch: the averaging kernel is to height what KISS-GP's interpolation weights are to the horizontal. Both sit in $\mat{H}$, on orthogonal axes, and with a separable prior they factor apart exactly.

::::{tab-set}

:::{tab-item} Simple · one AK for all pixels

$\tilde{\vect{a}}_n = \tilde{\vect{a}}$ for every $n$. The vertical factor is one scalar:

$$
\op{Cov}(\vect{y}) = (\tilde{\vect{a}}^\top \mat{K}_z \tilde{\vect{a}}) \mat{W} \mat{K}_s \mat{W}^\top + \mat{R}
$$

The column field is just a scaled 2-D KISS-GP. All the fast structure survives.
:::

:::{tab-item} General · AK varies per pixel

$\mat{C}_z$ is a dense $N \times N$ matrix, generally rank $\le L$:

$$
\op{Cov}(\vect{y}) = \mat{C}_z \circ \mat{C}_s + \mat{R}
$$

MVMs still work: $(\mat{C}_z \circ \mat{C}_s) \vect{v} = \sum_r \op{diag}(\vect{u}_r) \mat{C}_s \op{diag}(\vect{u}_r) \vect{v}$ for a rank-$r$ factor $\mat{C}_z = \sum_r \vect{u}_r \vect{u}_r^\top$, i.e. at most $L$ KISS-GP MVMs.
:::
::::

```{code-block} text
  x : model field
      (layer, cell)          ppb
          │
          │  W  (KISS-GP, horizontal)
          │  16 nnz per row
          ▼
  x_n : profiles at pixels
      (pixel, layer)         ppb
          │
          │  ã_n = h ⊙ a_n  (vertical)
          │  dense over layers
          ▼
  y_n : XCH₄ columns
      (pixel,)               ppb
          │
          ▼
  Cov(y) = (Ã K_z Ãᵀ) ∘ (W K_s Wᵀ) + R
      (pixel, pixel)         ppb²
```

Prose before the sketch: $\tilde{\mat{A}}$ stacks the weighted kernels, $\mat{W}$ the cubic weights, $\mat{K}_z$ the vertical covariance, $\mat{K}_s$ the horizontal correlation on the grid, $\mat{R}$ the retrieval error covariance. Helper names are defined on this page; nothing is claimed for a stack package.

```{code-block} python
# Shapes: N pixels; L = 12 layers; G grid cells
# Units: [c] = ppb

# user
# [W]_ng = c((s_n,1 − g_g,1)/Δs) · c((s_n,2 − g_g,2)/Δs)
interp_w = cubic_interp_weights(pixel_xy, grid_axes)      # (N, 2) → (N, G) sparse [—]

# user
# K_s = k_s(g, g′), Kronecker of 1-D Toeplitz
grid_corr = rbf_kronecker(grid_axes, length_scale_s)      # → (G, G) PSD op [—]

# not pinned (einx)
# ã_n = h ⊙ a_n
weighted_ak = einx.multiply("n l, l", col_ak, press_w)    # (N, L) → (N, L) [—]

# not pinned (einx)
# C_z = Ã K_z Ãᵀ
vert_term = einx.dot(                                     # → (N, N) [c]²
    "n l, l k, m k -> n m", weighted_ak, vert_cov, weighted_ak
)

# user
# C_s = W K_s Wᵀ
horiz_term = sandwich(interp_w, grid_corr)                # → (N, N) [—]

# Cov(y) = C_z ∘ C_s + R
obs_cov = vert_term * horiz_term + noise_cov              # → (N, N) [c]²
```

:::{note} Running example

With per-pixel kernels set equal, the three columns have $\op{Cov}(\vect{y}) - \mat{R}$ of 184.2 ppb² on the diagonal, 181.9 ppb² between the 7 km neighbours (correlation 0.98) and 90.0 ppb² to the pixel 60 km away (0.49). That is the 184.9 ppb² vertical factor times the KISS-GP correlations from §2.
:::

(bg-ak-kissgp-s5)=
## 5 · What you were missing: the AK is a posterior smoother

So far the averaging kernel looks like just another row in $\mat{H}$. Its name says more. Go one level down, to the L1B → L2 retrieval that produced it. There the observation is a radiance spectrum $\vect{r}$ with $M$ channels and the unknown is the profile $\vect{x}$.

::::{admonition} Model · The averaging kernel is the Jacobian of a MAP estimate
:class: tip

**1 · Joint**

$$
p(\vect{r}, \vect{x}) = p(\vect{x}) p(\vect{r} \mid \vect{x})
$$

**2 · Factorisation**

One pixel, one profile, so the joint is already the product of a prior and a likelihood; nothing further to factor.

**3 · Objective**

$$
\mathcal{J}(\vect{x}) = -\log p(\vect{r} \mid \vect{x}) - \log p(\vect{x})
$$

$$
\hat{\vect{x}} = \op{argmin}_{\vect{x}} \mathcal{J}(\vect{x})
$$

**4 · Assumptions**

:::{prf:assumption} A1 · Gaussian prior
:label: bg-ak-kissgp-a1

$$
p(\vect{x}) = \mathcal{N}(\vect{x}; \vect{x}_a, \mat{S}_a)
$$

*The retrieval's own prior; it differs from the inversion's $\mat{K}_z$. Double counting them is a classic error.*
:::

:::{prf:assumption} A2 · Linear forward model
:label: bg-ak-kissgp-a2

$$
F(\vect{x}) \approx F(\vect{x}_a) + \mat{J} (\vect{x} - \vect{x}_a)
$$

*Breaks for strong absorption or scattering; iterating Gauss–Newton gives the AK at the solution.*
:::

:::{prf:assumption} A3 · Gaussian noise
:label: bg-ak-kissgp-a3

$$
p(\vect{r} \mid \vect{x}) = \mathcal{N}(\vect{r}; F(\vect{x}), \mat{S}_\epsilon)
$$

*Spectroscopic and model errors are not white; they enter $\mat{S}_\epsilon$ only approximately.*
:::

**5 · Result** *(uses [A1](#bg-ak-kissgp-a1), [A2](#bg-ak-kissgp-a2), [A3](#bg-ak-kissgp-a3))*

$$
\hat{\mat{S}} = (\mat{J}^\top \mat{S}_\epsilon^{-1} \mat{J} + \mat{S}_a^{-1})^{-1}
$$

$$
\mat{G} = \hat{\mat{S}} \mat{J}^\top \mat{S}_\epsilon^{-1}
$$

$$
\hat{\vect{x}} = \vect{x}_a + \mat{A} (\vect{x} - \vect{x}_a) + \mat{G} \gvect{\epsilon}
$$

$$
\mat{A} = \mat{G} \mat{J} = \mat{I} - \hat{\mat{S}} \mat{S}_a^{-1}
$$

The column AK of §3 is the pressure-weighted collapse of this matrix, $\tilde{\vect{a}} = \mat{A}^\top \vect{h}$, so $\vect{h}^\top \hat{\vect{x}} = \vect{h}^\top \vect{x}_a + \tilde{\vect{a}}^\top (\vect{x} - \vect{x}_a)$ plus noise. TROPOMI fits a scaled profile with other state elements, but its reported AK has this meaning.

**Where**

| Symbol | Meaning | Space | Unit |
|---|---|---|---|
| $\vect{r}$ | radiance spectrum | $\mathbb{R}^{M}$ | [L] |
| $\mat{S}_a$, $\mat{S}_\epsilon$ | retrieval prior and noise covariances | $\mathbb{R}^{L \times L}$, $\mathbb{R}^{M \times M}$ | ppb², [L]² |
| $\mat{J}$ | Jacobian $\partial F / \partial \vect{x}$ (Rodgers writes $\mat{K}$) | $\mathbb{R}^{M \times L}$ | [L] ppb⁻¹ |
| $\hat{\mat{S}}$ | posterior covariance | $\mathbb{R}^{L \times L}$ | ppb² |
| $\mat{G}$ | gain | $\mathbb{R}^{L \times M}$ | ppb [L]⁻¹ |
| $\mat{A}$ | profile averaging kernel $\partial \hat{\vect{x}} / \partial \vect{x}$ | $\mathbb{R}^{L \times L}$ | — |
::::

Now take the case GP people know. Observe the state directly with white noise: $\mat{J} = \mat{I}$, $\mat{S}_a = \mat{K}$, $\mat{S}_\epsilon = \sigma^2 \mat{I}$.

::::{tab-set}

:::{tab-item} Simple · direct observation

$$
\mat{A} = (\sigma^{-2} \mat{I} + \mat{K}^{-1})^{-1} \sigma^{-2}
$$

$$
\mat{A} = \mat{K} (\mat{K} + \sigma^2 \mat{I})^{-1}
$$

This is the GP smoother (hat) matrix: the posterior mean at the data is $\mat{A} \vect{y}$. Its rows are the "equivalent kernel" of spline and GP regression, and $\op{tr}(\mat{A})$ is the effective degrees of freedom. Rodgers' DOFS is the same trace.
:::

:::{tab-item} General · any Jacobian

$$
\mat{A} = \mat{I} - \hat{\mat{S}} \mat{S}_a^{-1}
$$

Read it as "how much of the prior variance the data removed". Where the instrument is blind, $\hat{\mat{S}} \approx \mat{S}_a$ and the row of $\mat{A}$ goes to zero: the estimate stays at $\vect{x}_a$.
:::
::::

:::{note} Running example

Take the 12-layer prior $\mat{K}_z$ (20 ppb, 250 hPa) and observe each layer directly with $\sigma = 15$ ppb. Then $\op{tr}(\mat{A}) = 3.18$: twelve noisy numbers carry about three independent pieces of information. The surface row of $\mat{A}$ is 0.40, 0.28, 0.14, 0.04, then near zero; it sums to 0.79. A local, smooth bump that sums to less than 1, with the remainder taken from the prior. Swap "layer" for "location" and you have a GP equivalent kernel.
:::

:::{caution} Watch out

So "averaging kernel" and "kernel" in "kernel method" share a word for a reason, but not the one KISS-GP uses. The AK is a *posterior* smoother that already contains a prior and a noise model; $\mat{W}$ is a *prior-side* approximation with no noise in it. If your inversion also puts a GP prior on $\vect{x}$, the column you assimilate has been smoothed once by the retrieval and will be smoothed again by your GP.
:::

## Side by side

|  | KISS-GP $\vect{w}_n$ | Column AK $\tilde{\vect{a}}_n$ | Profile AK $\mat{A}$ |
|---|---|---|---|
| Axis | horizontal (cells) | vertical (layers) | vertical (layers) |
| Map | grid → point | profile → column | profile → profile |
| Collapses a dim? | no, re-indexes it | yes, layer → scalar | no, smooths it |
| Nonzeros per row | 16 | 12 of 12 | 12 of 12 |
| Row sum (example) | 1.000 | 0.949 | 0.79 (surface) |
| Origin | numerical choice | instrument + retrieval | posterior of retrieval |
| Exact? | no; error → 0 with $\Delta s$ | yes, in the linear regime | yes, in the linear regime |
| Sits in | the prior | the observation operator | the retrieval posterior |
| GP analogue | inducing-point interpolation | a linear functional of $f$ | smoother matrix, equivalent kernel |

---

Numbers come from a 12-layer toy with equal pressure layers, a Gaussian vertical kernel and Keys cubic interpolation on a 25 km grid; the AK shape is illustrative, not a real TROPOMI pixel. Sources Wilson & Nickisch (2015), Kernel interpolation for scalable structured Gaussian processes (KISS-GP), ICML. Rodgers (2000), *Inverse Methods for Atmospheric Sounding*, ch. 2–3: averaging kernel, DOFS. Rasmussen & Williams (2006), *Gaussian Processes for Machine Learning*, §2.6: smoothing, equivalent kernel, effective degrees of freedom. Silverman (1984), Spline smoothing: the equivalent variable kernel method, *Annals of Statistics*. Hasekamp et al., TROPOMI CH₄ ATBD: column averaging kernel and observation operator.

:::{admonition} Sources and status
:class: dropdown

From the artifact "Averaging Kernel vs KISS-GP", an explainer of the Kernels and Gaussian Processes series, converted on 8 December 2026.

Every section of the page is here, in its order. Changed in conversion: the operator boxes became signature tables with the site's role colours, and the numbers inside each box are the box's own; the maths, rendered in the browser by MathJax, is MyST maths, without the sizing macros that break on a phone.

Not linked, because their pages are not on this site: nothing.
:::
