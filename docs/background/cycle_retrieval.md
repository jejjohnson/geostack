---
title: "A matched filter in milliseconds: how the modeling cycle finds where it is wrong"
subtitle: "GeoStack · background · the modeling cycle · example 1 of 3 · L1B → L2"
short_title: "1 · Retrieval"
description: "The first worked example of the modeling cycle. Methane retrieval from an imaging spectrometer, written as a ladder of models: the forward model, optimal estimation as the referee, the matched filter as its linear emulator, and three structural repairs that each follow from a derived misfit."
label: bg-cycle-retrieval
date: "2026-12-03"
keywords:
  - matched filter
  - optimal estimation
  - methane retrieval
  - modeling cycle
  - radtrax
---

+++ {"part": "abstract"}

The first of three worked examples of [the modeling cycle](#bg-modeling-cycle). The job is the one every methane pipeline starts with: turn a cube of radiances into a map of how much extra gas each pixel holds. This page writes the job as a ladder of models. The forward model says what the sensor sees. Optimal estimation inverts it pixel by pixel, slowly, and serves as the referee. The matched filter replaces the forward model by its tangent and solves in closed form. Comparing the two exposes three systematic misfits, and each is derived here from the assumption that causes it, together with the change to the model that removes it.

+++

:::{important} TL;DR: every fast method is a slow one with assumptions; the misfit tells you which assumption broke
- **The forward model** maps a column enhancement $\alpha$ and a surface albedo to band radiances through Beer–Lambert absorption. Its derivative, the unit absorption spectrum $\vect{k}$, is one call of automatic differentiation.
- **Optimal estimation is the referee.** It inverts the full model for each pixel and reports a posterior. It makes no approximation the forward model does not make, and it is too slow for every scene.
- **The matched filter is step 4 of the six steps.** It is the closed-form answer when the forward model is replaced by its tangent (A1), every pixel shares one background (A2) and the clutter is Gaussian (A3).
- **Three misfits, three derivations.** A plume inside its own background shifts the mean (A2). One target for every surface makes the score scale with brightness (A2 again). The second-order term of $\exp(\alpha k)$ makes strong plumes read low (A1).
- **Each repair is structural.** Mask the plume out of the background, divide by a per-pixel sensitivity, solve a fixed point for saturation. Nothing is tuned to make numbers agree.
:::

(bg-cycle-retrieval-operators)=
## The operators

**1 · Forward model**

radtrax computes what the sensor would see: the optical depth of each layer, the radiance that reaches the sensor through all of them, and the value in each band. Nothing is fitted.

$$
\tau_l(\lambda) = \rCon{\sigma_\text{abs}}(\lambda; \rExt{p_l}, \rExt{T_l}) \rExt{\mathrm{VMR}_l} \rExt{\mathrm{AC}_l}
$$

$$
L(\lambda) = \frac{\cos \mathrm{SZA}}{\pi} \rIn{\rho} \exp\left(-\rCon{m} \sum_l \tau_l(\lambda)\right)
$$

$$
\rOut{y_b} = \sum_g \rCon{\mathrm{SRF}_{bg}} L(\lambda_g)
$$

| Role | Symbol | Name | Shape | Unit | Note |
|---|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\alpha}$ | methane enhancement | `()` | ppm·m | added below the plume height |
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\rho}$ | surface albedo | `()` | — | |
| <span class="gs-role gs-role-ext">External input</span> | $\rExt{p_l}$ | layer pressure | `(layer,)` | Pa | the background atmosphere |
| | $\rExt{T_l}$ | layer temperature | `(layer,)` | K | |
| | $\rExt{\mathrm{VMR}_l}$ | mixing ratio | `(layer,)` | mol mol⁻¹ | |
| | $\rExt{\mathrm{AC}_l}$ | air column of layer $l$ | `(layer,)` | mol m⁻² | |
| <span class="gs-role gs-role-con">Constant</span> | $\rCon{\sigma_\text{abs}}$ | absorption cross-section | `(wavelength,)` | cm² molecule⁻¹ | |
| | $\rCon{\mathrm{SRF}_{bg}}$ | band response | `(band, wavelength)` | — | |
| | $\rCon{m}$ | air mass | `()` | — | |
| | $\rCon{\cos \mathrm{SZA}}$, $\rCon{\cos \mathrm{VZA}}$ | cosines of the solar and viewing zenith angles | `()` | — | |
| | $\rCon{E_0}$ | solar irradiance | `(wavelength,)` | µW cm⁻² nm⁻¹ | |
| | $L$ | radiance at the top of the atmosphere, an intermediate | `(wavelength,)` | [L] | eq. 2 |
| <span class="gs-role gs-role-par">Parameter</span> | none | | — | | nothing is fitted |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\vect{y}}$ | band radiances | `(band,)` | [L] | eq. 3 |

**2 · Optimal estimation**

Invert the forward model pixel by pixel, with Gauss–Newton on the full model. It is slow, and it is the referee that the fast method is checked against; the second equation is its posterior covariance.

$$
\rOut{\hat{\vect{x}}_n} = \mathrm{argmin}_{\vect{x}} \frac{1}{2} \Vert \rIn{\vect{y}_n} - \rCon{h}(\vect{x}) \Vert^2_{\rCon{\gmat{\Sigma}_\varepsilon}^{-1}} + \frac{1}{2} \Vert \vect{x} - \rPar{\gvect{\mu}_x} \Vert^2_{\rPar{\gmat{\Sigma}_x}^{-1}}
$$

$$
\rOut{\gmat{\Sigma}_{x \mid y}} = \left(\mat{J}_h^\top \rCon{\gmat{\Sigma}_\varepsilon}^{-1} \mat{J}_h + \rPar{\gmat{\Sigma}_x}^{-1}\right)^{-1}
$$

| Role | Symbol | Name | Shape | Unit | Note |
|---|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\vect{y}_n}$ | pixel spectrum | `(band,)` | [L] | one pixel |
| <span class="gs-role gs-role-con">Constant</span> | $\rCon{h}$ | forward model | — | |  |
| | $\mat{J}_h$ | Jacobian of $h$ | `(band, 2)` | [L] per state unit | |
| | $\rCon{\gmat{\Sigma}_\varepsilon}$ | noise covariance | — | |  |
| <span class="gs-role gs-role-par">Parameter</span> | $\rPar{\gvect{\mu}_x}$ | prior mean | `(2,)` | | prior on $(\alpha, \rho)$ |
| | $\rPar{\gmat{\Sigma}_x}$ | prior covariance | `(2, 2)` | | |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\hat{\vect{x}}_n}$ | estimate | `(2,)` | ppm·m, — | eq. 1 |
| | $\rOut{\gmat{\Sigma}_{x \mid y}}$ | posterior covariance | `(2, 2)` | | eq. 2 |

**3 · Matched filter**

Replace the model by its tangent, which is fast; this is the method under test. The target signature is the background spectrum times the unit absorption, and each pixel's enhancement is its whitened projection onto that target.

$$
\rEst{\vect{t}} = \rEst{\gvect{\mu}_y} \odot \rCon{\vect{k}}
$$

$$
\rOut{\hat{\alpha}_n} = \frac{\rEst{\vect{t}}^\top \rEst{\gmat{\Sigma}_y}^{-1} (\rIn{\vect{y}_n} - \rEst{\gvect{\mu}_y})}{\rEst{\vect{t}}^\top \rEst{\gmat{\Sigma}_y}^{-1} \rEst{\vect{t}}}
$$

| Role | Symbol | Name | Shape | Unit | Note |
|---|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\mat{Y}}$ | pixel spectra | `(row, col, band)` | [L] | the whole scene, rows are the $\vect{y}_n$ |
| <span class="gs-role gs-role-con">Constant</span> | $\rCon{\vect{k}}$ | unit absorption spectrum | `(band,)` | (ppm·m)⁻¹ | from the forward model |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{\gvect{\mu}_y}$ | background mean spectrum | `(band,)` | [L] | from the scene itself |
| | $\rEst{\gmat{\Sigma}_y}$ | background covariance | `(band, band)` | [L]² | from the scene itself |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\hat{\gvect{\alpha}}}$ | enhancement map | `(row, col)` | ppm·m | eq. 2 |

(bg-cycle-retrieval-example)=
## The running example

:::{admonition} Running example: one EMIT overpass of one facility
:class: seealso
A facility leaks methane. An imaging spectrometer with 60 m pixels passes over, and the plume covers about 120 pixels. All three examples follow this facility: this page retrieves the gas, [example 2](#bg-cycle-quantification) turns the map into an emission rate, and [example 3](#bg-cycle-persistency) asks how often it happens. The numbers are the explainer kit's methane example; where a value here is illustrative, the text says so.

| Quantity | Symbol | Value | Unit |
|---|---|---|---|
| Channels in the 2.1–2.5 µm window | $B$ | 285 | — |
| Pixel size, area | $\Delta s$, $a$ | 60, 3 600 | m, m² |
| Radiance unit | [L] | µW cm⁻² sr⁻¹ nm⁻¹ | — |
| Plume pixels above threshold | $N_\text{plume}$ | 120 | — |
| Mean enhancement in the plume | $\bar{\alpha}_\text{plume}$ | 1 500 | ppm·m |
| Detection threshold | $\alpha_\text{thr}$ | 750 | ppm·m |
| Noise of the score (illustrative) | $\sigma_{\hat\alpha}$ | 150 | ppm·m |
| Band-weighted unit absorption (illustrative) | $\bar{k}$ | −2 × 10⁻⁵ | (ppm·m)⁻¹ |
| Column per ppm·m at $p_s$ = 101 325 Pa, $T_s$ = 288 K | — | 4.23 × 10⁻⁵ | mol m⁻² |
:::

(bg-cycle-retrieval-notation)=
## Notation

$n$ indexes the $N$ pixels of a scene, $b$ the $B$ bands, $l$ the atmospheric layers and $g$ the wavelengths of the fine spectral grid. [L] is the radiance unit. The counts are the sizes of the index sets, $N \equiv N_{\Omega_y}$ and $B \equiv N_{\mathcal{S}_y}$.

| Symbol | Role | Shape | Unit |
|---|---|---|---|
| $\vect{y}_n$ | observation · radiance of pixel $n$ | $\mathbb{R}^{B}$ `(band,)` | [L] |
| $\alpha_n$ | state · column enhancement of pixel $n$ | $\mathbb{R}$ `()` | ppm·m |
| $\rho_n$ | state · surface albedo, a nuisance | $\mathbb{R}$ `()` | — |
| $\vect{x}_n$ | state · $(\alpha_n, \rho_n)$ | $\mathbb{R}^{2}$ `(2,)` | ppm·m, — |
| $h$ | forward model, state to bands | $\mathbb{R}^2 \to \mathbb{R}^B$ | [L] |
| $\vect{k}$ | const · unit absorption, $\partial \ln \vect{y} / \partial \alpha$ at $\alpha = 0$ | $\mathbb{R}^{B}$ `(band,)` | (ppm·m)⁻¹ |
| $\gvect{\mu}_y, \gmat{\Sigma}_y$ | est · background mean and covariance | $\mathbb{R}^B$, $\mathbb{R}^{B \times B}$ | [L], [L]² |
| $\vect{t}$ | est · target signature, $\gvect{\mu}_y \odot \vect{k}$ | $\mathbb{R}^{B}$ `(band,)` | [L] (ppm·m)⁻¹ |
| $\hat{\alpha}_n$ | out · the filter's score | $\mathbb{R}$ `()` | ppm·m |
| $A_n(\alpha)$ | est · sensitivity, score per unit of true enhancement | $\mathbb{R}$ `()` | — |
| $\gmat{\Sigma}_\varepsilon$ | const · noise covariance of one spectrum | $\mathbb{R}^{B \times B}$, diagonal | [L]² |
| $\mathcal{J}$ | out · the objective of optimal estimation | $\mathbb{R}$ `()` | — |
| $\vect{y}_{n,\text{free}}$ | const · radiance of pixel $n$ without the plume | $\mathbb{R}^{B}$ `(band,)` | [L] |

(bg-cycle-retrieval-forward)=
## Model 1 · A model you can run forwards

Sunlight goes down through the atmosphere, reflects off the ground and comes back up to the sensor. On the way, each layer absorbs a little at the wavelengths where methane has lines; more methane means deeper lines. With no scattering, the radiance at the top of the atmosphere is Beer–Lambert along the two-way path:

$$
L(\lambda) = \frac{\cos \mathrm{SZA} E_0(\lambda)}{\pi} \rho \exp\left(-m \sum_l \sigma_\text{abs}(\lambda; p_l, T_l) \mathrm{VMR}_l \mathrm{AC}_l\right)
$$ (eq-cr-beer-lambert)

where $\mathrm{SZA}$ and $\mathrm{VZA}$ are the solar and viewing zenith angles, $m = 1 / \cos \mathrm{SZA} + 1 / \cos \mathrm{VZA}$ the two-way air mass, $E_0$ the solar irradiance, $\sigma_\text{abs}$ the absorption cross-section, $\mathrm{VMR}_l$ the mixing ratio and $\mathrm{AC}_l$ the air column of layer $l$. The instrument averages the fine spectrum into bands, $y_b = \sum_g \mathrm{SRF}_{bg} L(\lambda_g)$, with the band response $\mathrm{SRF}$.

A plume adds a column $\alpha$ near the surface. Because the exponent is linear in the column, the radiance responds multiplicatively:

$$
\vect{y}(\alpha) = \vect{y}(0) \odot \exp(\alpha \vect{k}) \text{ and } k_b = \left. \frac{\partial \ln y_b}{\partial \alpha} \right|_{\alpha = 0}
$$ (eq-cr-multiplicative)

The second equality is exact for monochromatic bands and a good approximation for real ones; $\vect{k}$ is negative where methane absorbs. In radtrax, $\vect{k}$ is one automatic-differentiation call through the forward model, so it carries the instrument's band responses and the scene's geometry.

```python
import radtrax
import radtrax.retrieval.matched_filter as mf

# Shapes: B = 285 bands; G fine wavelengths; N_layer layers
# Units: [L] = µW cm⁻² sr⁻¹ nm⁻¹; [α] = ppm·m

# today (radtrax)
# y = I(S(O(x))): opacity, Beer–Lambert solver, band instrument
model = radtrax.ForwardModel(opacity, radtrax.solvers.BeerLambert(), instrument)

# today (radtrax)
# k = ∂ ln y / ∂α at α = 0
unit_absorption = radtrax.unit_absorption_target(              # → (B,) [α]⁻¹
    model, atmosphere, surface, geometry
)
```

:::{admonition} Running example: the unit absorption
:class: seealso
With the illustrative band-weighted value $\bar{k} = -2 \times 10^{-5}$ per ppm·m, the plume's mean enhancement of 1 500 ppm·m dims the methane bands by $1 - \exp(-0.03) \approx 3 \%$, and a 6 000 ppm·m pixel near the source by about 6 %.
:::

(bg-cycle-retrieval-oe)=
## Model 2 · The referee: optimal estimation

The slow method inverts eq. {eq}`eq-cr-beer-lambert` for each pixel. It is written once, probabilistically, before any approximation.

:::{prf:definition} Optimal estimation of one pixel
:label: def-cr-oe

**1 · Joint.** The state of pixel $n$ is $\vect{x}_n = (\alpha_n, \rho_n)$; the observation is $\vect{y}_n$:

$$
p_\text{joint}(\vect{y}_n, \vect{x}_n) = p_\text{lik}(\vect{y}_n \mid \vect{x}_n) p_\text{prior}(\vect{x}_n)
$$

**2 · Factorisation.** Pixels are independent given their states, so the scene's posterior is a product over $n$ and each pixel is solved on its own.

**3 · Objective.** The negative log posterior, up to a constant:

$$
\mathcal{J}(\vect{x}_n) = -\log p_\text{lik}(\vect{y}_n \mid \vect{x}_n) - \log p_\text{prior}(\vect{x}_n) \text{ and } \hat{\vect{x}}_n = \mathrm{argmin}_{\vect{x}} \mathcal{J}(\vect{x})
$$
:::

:::{prf:assumption} Gaussian noise and prior
:label: asm-cr-gauss

$\vect{y}_n = h(\vect{x}_n) + \gvect{\varepsilon}_n$ with $\gvect{\varepsilon}_n \sim \mathcal{N}(\vect{0}, \gmat{\Sigma}_\varepsilon)$, and $\vect{x}_n \sim \mathcal{N}(\gvect{\mu}_x, \gmat{\Sigma}_x)$. It breaks for a dark or saturated pixel, whose noise is not Gaussian; a Poisson or Student-t likelihood fixes that.
:::

Under {prf:ref}`asm-cr-gauss` the objective is a weighted least-squares problem. Gauss–Newton linearises $h$ at the current iterate $\vect{x}^{(j)}$, where $j$ counts the inner solver iterations, with Jacobian $\mat{J}_h^{(j)} = \partial h / \partial \vect{x}$, and solves the quadratic exactly:

$$
\vect{x}^{(j+1)} = \vect{x}^{(j)} + \left(\mat{J}_h^{(j)\top} \gmat{\Sigma}_\varepsilon^{-1} \mat{J}_h^{(j)} + \gmat{\Sigma}_x^{-1}\right)^{-1} \left[\mat{J}_h^{(j)\top} \gmat{\Sigma}_\varepsilon^{-1} (\vect{y}_n - h(\vect{x}^{(j)})) - \gmat{\Sigma}_x^{-1} (\vect{x}^{(j)} - \gvect{\mu}_x)\right]
$$ (eq-cr-gauss-newton)

At convergence the curvature gives the Laplace posterior covariance $\gmat{\Sigma}_{x \mid y}$ of card 2, and the averaging kernel $\mat{J}_{\hat{x}} = \gmat{\Sigma}_{x \mid y} \mat{J}_h^\top \gmat{\Sigma}_\varepsilon^{-1} \mat{J}_h \in \mathbb{R}^{2 \times 2}$ says how much of each retrieved number came from the data rather than the prior: its trace is the degrees of freedom for signal.

```python
import einx
import jax
import jax.numpy as jnp
import lineax as lx
import optimistix as optx

# Shapes: B bands; D = 2 states (α, ρ)

# user
# r(x) = Σ_ε^(-1/2) (y − h(x))
def whitened_residual(theta, spectrum):
    predicted = band_radiance(model, atmosphere, geometry, theta[0], theta[1])   # (B,)
    return (spectrum - predicted) / noise_std                                    # (B,)

# today (optimistix)
# x̂ = argmin ½ ‖r(x)‖²
solution = optx.least_squares(
    whitened_residual, optx.GaussNewton(rtol=1e-8, atol=1e-10), first_guess, args=spectrum
)
# J_r = ∂r/∂x at x̂
jacobian = jax.jacfwd(whitened_residual)(solution.value, spectrum)               # (B, D)
# Σ_x|y = (J_rᵀ J_r)⁻¹
precision = einx.dot("b i, b j -> i j", jacobian, jacobian)                      # (D, D)
posterior_cov = lx.linear_solve(lx.MatrixLinearOperator(precision), jnp.eye(2)).value
```

The packaged version, with priors, quality flags and the slab-model variant, is radtrax's `retrieval.var3d`; the per-pixel optimal estimation with flags is radtrax#110.

:::{tip} Why start with the slow method
- It makes no approximation that the forward model does not make, so its errors are the model's and the noise's.
- It reports its own uncertainty, which every comparison below needs.
- It costs a few Gauss–Newton iterations of the full model per pixel. A scene has about 1.6 million pixels, so it runs on samples and on scenes that matter, never on the whole archive.
:::

(bg-cycle-retrieval-filter)=
## Model 3 · The fast method: the matched filter

The matched filter makes three assumptions and gets a formula.

:::{prf:assumption} A1 · Linear
:label: asm-cr-linear

A little methane changes the spectrum in proportion: $\vect{y}_n \approx \vect{y}_{n,\text{free}} + \alpha_n (\vect{y}_{n,\text{free}} \odot \vect{k})$, the first-order term of eq. {eq}`eq-cr-multiplicative`. This is the forward model replaced by its tangent: an emulator that costs nothing to evaluate. It breaks when $\vert \alpha \bar{k} \vert$ is no longer small.
:::

:::{prf:assumption} A2 · One background
:label: asm-cr-background

Without the plume, every pixel is a draw from one distribution with mean $\gvect{\mu}_y$ and covariance $\gmat{\Sigma}_y$, both estimated from the scene, and the target is the same for every pixel: $\vect{y}_{n,\text{free}} \odot \vect{k} \approx \gvect{\mu}_y \odot \vect{k} = \vect{t}$. It breaks when the surface varies (bright and dark ground) or when the plume is part of the sample the background is estimated from.
:::

:::{prf:assumption} A3 · Gaussian clutter
:label: asm-cr-clutter

Surface variability and noise together are Gaussian: $\vect{y}_n - \gvect{\mu}_y - \alpha_n \vect{t} \sim \mathcal{N}(\vect{0}, \gmat{\Sigma}_y)$. It breaks on heavy-tailed scenes (roads, roofs, water edges), where a robust or learned background helps.
:::

Under A1 to A3 the likelihood of pixel $n$ is Gaussian in $\alpha_n$, and maximising it is a weighted projection:

$$
\hat{\alpha}_n = \mathrm{argmin}_{\alpha} (\vect{y}_n - \gvect{\mu}_y - \alpha \vect{t})^\top \gmat{\Sigma}_y^{-1} (\vect{y}_n - \gvect{\mu}_y - \alpha \vect{t}) = \frac{\vect{t}^\top \gmat{\Sigma}_y^{-1} (\vect{y}_n - \gvect{\mu}_y)}{\vect{t}^\top \gmat{\Sigma}_y^{-1} \vect{t}}
$$ (eq-cr-mf)

with variance $\sigma^2_{\hat\alpha} = 1 / (\vect{t}^\top \gmat{\Sigma}_y^{-1} \vect{t})$. The direction $\vect{w} \in \mathbb{R}^{B}$, $\vect{w} = \gmat{\Sigma}_y^{-1} \vect{t}$ is computed once per scene and applied to every pixel, which is why the filter is fast: it is already amortized. It is also the flat-prior limit of the dual form of 3D-Var with the linear observation operator $\vect{t}$, which is how the radtrax theory notes connect it to model 2.

:::{admonition} Running example: what the threshold means
:class: seealso
With $\sigma_{\hat\alpha}$ = 150 ppm·m, the threshold of 750 ppm·m sits at $5 \sigma_{\hat\alpha}$. Under A3 that passes $2.9 \times 10^{-7}$ of plume-free pixels, about 0.3 per million: under one false pixel per 1.6-million-pixel scene. Heavy tails make the real rate higher, which is A3 breaking.
:::

```python
import radtrax.retrieval.matched_filter as mf

# Shapes: row × col pixels; B bands
# Units: [L] = µW cm⁻² sr⁻¹ nm⁻¹; [α] = ppm·m

# today (radtrax)
# μ_y = mean_n y_n
mean = mf.estimate_mean(cube)                                    # (row, col, band) → (band,)
# today (radtrax)
# Σ_y: Ledoit–Wolf shrinkage of the sample covariance
covariance = mf.estimate_cov_shrunk(cube, mean)                  # (B, B) PSD operator
# t = μ_y ⊙ k
target = mean * unit_absorption                                  # (B,) [L][α]⁻¹
# today (radtrax)
# α̂_n = tᵀ Σ_y⁻¹ (y_n − μ_y) / (tᵀ Σ_y⁻¹ t)
score = mf.apply_image(cube, mean, covariance, target)           # (row, col) [α]
# today (radtrax)
# σ_α̂ = (tᵀ Σ_y⁻¹ t)^(−1/2)
score_std = mf.score_std(covariance, target)                     # () [α]
```

:::{tip} Numerics
- **Shrink the covariance.** With $B$ = 285 bands and a few thousand background pixels per column, the sample covariance is poorly conditioned. Ledoit–Wolf shrinkage towards a scaled identity keeps the solve stable and the score's noise honest.
- **Solve, never invert.** $\vect{w} = \gmat{\Sigma}_y^{-1} \vect{t}$ is one Cholesky solve; the per-pixel cost is then one dot product of length $B$.
- **Per column for pushbroom sensors.** Each detector column has its own response, so the background is estimated column by column.
- **Cost.** About $O(B^3)$ once per background plus $O(NB)$ for the scene, against $O(N \cdot \text{iterations} \cdot \text{cost}(h))$ for model 2.
:::

(bg-cycle-retrieval-compare)=
## Compare: the filter against the referee

Run both on the same pixels and regress the filter's enhancement on the referee's. Agreement is a slope of 1 everywhere and an intercept of 0. Noise scatters the points about that line. A misfit with a *pattern*, a slope that depends on where you look, is **systematic**, and the modeling cycle says what to do with it: do not tune the filter, find the assumption that broke and change the model.

(fig-cr-ladder)=
:::::{div}
:class: gs-figure gs-mc-fig

::::{div}
:class: gs-mc-lad

<span class="gs-mc-title">The outer loop on retrieval: each misfit names an assumption</span>

:::{div}
:class: gs-mc-box gs-mc-sea

<span class="gs-mc-b">Model 3 · Matched filter</span><span class="gs-mc-s">A1 linear · A2 one background · A3 Gaussian</span>
:::

:::{div}
:class: gs-mc-eg

{span .gs-mc-e1}`offset $-f \bar{\alpha}_\text{plume}$ off the plume`{span .gs-mc-e2}`gain $\rho_n / \bar{\rho}$ on it`
:::

:::{div}
:class: gs-mc-tr2

<span class="gs-mc-dn gs-mc-co"></span><span class="gs-mc-cmp">compare: an offset where there is no plume</span><span class="gs-mc-why">the plume is inside its own background (A2)</span>
:::

:::{div}
:class: gs-mc-box gs-mc-sea

<span class="gs-mc-b">Model 3a · Plume masked out</span><span class="gs-mc-s">background from plume-free pixels</span>
:::

:::{div}
:class: gs-mc-eg

{span .gs-mc-e1}`offset $0$`{span .gs-mc-e2}`gain $\rho_n / \bar{\rho}$`
:::

:::{div}
:class: gs-mc-tr2

<span class="gs-mc-dn gs-mc-co"></span><span class="gs-mc-cmp">compare: the slope follows the surface brightness</span><span class="gs-mc-why">one target cannot fit every surface (A2)</span>
:::

:::{div}
:class: gs-mc-box gs-mc-sea

<span class="gs-mc-b">Model 3b · Divided by the sensitivity</span>{span .gs-mc-s}`each pixel's own response $A_n$`
:::

:::{div}
:class: gs-mc-eg

{span .gs-mc-e1}`gain $1$ on every surface`<span class="gs-mc-e2">strong pixels read low</span>
:::

:::{div}
:class: gs-mc-tr2

<span class="gs-mc-dn gs-mc-co"></span><span class="gs-mc-cmp">compare: strong pixels read low</span><span class="gs-mc-why">absorption is not linear in the gas (A1)</span>
:::

:::{div}
:class: gs-mc-box gs-mc-or

<span class="gs-mc-b">Model 3c · With saturation</span>{span .gs-mc-s}`solve $\hat{\alpha}_n = \alpha_n A_n(\alpha_n)$ by fixed point`
:::

:::{div}
:class: gs-mc-eg

{span .gs-mc-e1}`slope $1$ against the referee`<span class="gs-mc-e2">noise unchanged</span>
:::
::::

:::{div}
:class: gs-figcap

The outer loop on retrieval. Each rung is a model; each arrow is the systematic misfit that comparison with the referee exposed, and the assumption it traces to.
:::
:::::

Three patterns appear, and each can be derived before it is seen.

(bg-cycle-retrieval-mask)=
### Misfit 1 · The plume is inside its own background (A2)

The background is estimated from every pixel, plume included. If a fraction $f = N_\text{plume} / N \in (0, 1)$ of the pixels hold the plume with mean enhancement $\bar{\alpha}_\text{plume}$, the estimated mean is pulled towards the plume:

$$
\hat{\gvect{\mu}}_y \approx \gvect{\mu}_y + f \bar{\alpha}_\text{plume} \vect{t}
$$

Inserting this into eq. {eq}`eq-cr-mf` subtracts the same amount from every score:

$$
\mathbb{E}[\hat{\alpha}_n] \approx \alpha_n - f \bar{\alpha}_\text{plume}
$$ (eq-cr-offset)

The covariance is contaminated too, by a rank-one term along the target: $\hat{\gmat{\Sigma}}_y \approx \gmat{\Sigma}_y + c \vect{t} \vect{t}^\top$ with $c = f (1 - f) \mathbb{V}_\text{plume}[\alpha] \in \mathbb{R}_{\ge 0}$. By the Sherman–Morrison identity, $\vect{t}^\top \hat{\gmat{\Sigma}}_y^{-1} = \vect{t}^\top \gmat{\Sigma}_y^{-1} / (1 + c \sigma_{\hat\alpha}^{-2})$ since $\sigma_{\hat\alpha}^{-2} = \vect{t}^\top \gmat{\Sigma}_y^{-1} \vect{t}$, so the factor cancels between numerator and denominator of eq. {eq}`eq-cr-mf`. The score keeps its mean; its *reported* noise $\sigma_{\hat\alpha}$ grows by $\sqrt{1 + c \sigma_{\hat\alpha}^{-2}}$, and every detection looks less significant than it is.

**Repair.** Estimate the background from plume-free pixels. That needs the plume's location, which needs the filter, so iterate: filter, mask what stands out (smoothed, at a robust threshold, dilated), re-estimate, repeat.

```python
# user
# mask⁽ⁱ⁺¹⁾ = dilate(smooth(α̂⁽ⁱ⁾) > median + thr · 1.4826 MAD)
plume_mask = jnp.zeros((rows, cols), bool)                       # (row, col)
for _ in range(iterations):
    # today (radtrax)
    mean = mf.estimate_mean(cube[~plume_mask][:, None, :])       # (B,)
    # today (radtrax)
    covariance = mf.estimate_cov_shrunk(cube[~plume_mask][:, None, :], mean)
    # today (radtrax)
    score = mf.apply_image(cube, mean, covariance, mean * unit_absorption)   # (row, col)
    plume_mask = robust_mask(score)                              # user
```

:::{admonition} Running example: how big the offset is
:class: seealso
In a 256 × 256 tile holding the whole plume, $f = 120 / 65\ 536 = 0.0018$ and the offset of eq. {eq}`eq-cr-offset` is $-0.0018 \times 1\ 500 \approx -3$ ppm·m: invisible. In a single detector column the same plume is a tenth of the pixels and the offset is tens of ppm·m. The size of this misfit depends on how the background is sampled, which is why it is found by comparison, not by inspection.
:::

(bg-cycle-retrieval-sensitivity)=
### Misfit 2 · One target cannot fit every surface (A2 again)

Methane removes a fixed *fraction* of the light, so it removes more radiance from a bright pixel than from a dark one. Write the plume-free radiance of pixel $n$ as $\vect{y}_{n,\text{free}}$ and keep A1. Then $\vect{y}_n - \gvect{\mu}_y = (\vect{y}_{n,\text{free}} - \gvect{\mu}_y) + \alpha_n (\vect{y}_{n,\text{free}} \odot \vect{k})$, and eq. {eq}`eq-cr-mf` gives

$$
\mathbb{E}[\hat{\alpha}_n] = A_n \alpha_n \text{ and } A_n = \frac{\vect{t}^\top \gmat{\Sigma}_y^{-1} (\vect{y}_{n,\text{free}} \odot \vect{k})}{\vect{t}^\top \gmat{\Sigma}_y^{-1} \vect{t}}
$$ (eq-cr-sensitivity)

For a grey surface, $\vect{y}_{n,\text{free}} = (\rho_n / \bar{\rho}) \gvect{\mu}_y$ and the sensitivity is simply $A_n = \rho_n / \bar{\rho}$: the filter over-reads bright ground and under-reads dark ground in proportion to the albedo. The comparison shows this as a slope that changes with the surface.

**Repair.** Divide by the sensitivity. radtrax computes $A_n$ from the observed spectrum, which needs no albedo map.

```python
# today (radtrax)
# A_n = tᵀ Σ_y⁻¹ (y_n ⊙ k) / (tᵀ Σ_y⁻¹ t)
gain = mf.score_sensitivity(cube, covariance, target, unit_absorption)      # (row, col)
# α̂_{n,corr} = α̂_n / A_n
enhancement = score / gain                                                  # (row, col) [α]
```

Dividing by $A_n$ does not cost precision when the noise is proportional to the signal: a dark pixel's score is smaller *and* quieter by the same factor, so its signal-to-noise ratio is unchanged.

(bg-cycle-retrieval-saturation)=
### Misfit 3 · Absorption saturates (A1)

The second unit of methane absorbs slightly less than the first, because the first already removed some of the light at the line centres. Keep the exact response of eq. {eq}`eq-cr-multiplicative` instead of its tangent. The sensitivity then depends on the enhancement itself:

$$
A_n(\alpha) = \frac{\vect{t}^\top \gmat{\Sigma}_y^{-1} \left(\vect{y}_{n,\text{free}} \odot (\exp(\alpha \vect{k}) - \vect{1})\right)}{\alpha \vect{t}^\top \gmat{\Sigma}_y^{-1} \vect{t}} \approx A_n(0) \left(1 + \frac{1}{2} \alpha \bar{k}\right)
$$ (eq-cr-saturation)

where the second form keeps the second-order term of $\exp(\alpha k) - 1 = \alpha k + \frac{1}{2} \alpha^2 k^2 + \dots$ with $\bar{k}$ a band-weighted mean. Since $\bar{k} < 0$, the gain falls as the plume strengthens: strong pixels read low, and the plume's core and its mass are underestimated.

| Enhancement $\alpha$ (ppm·m) | $\alpha \bar{k}$ | $A(\alpha) / A(0)$, exact | first order, $1 + \frac{1}{2} \alpha \bar{k}$ |
|---|---|---|---|
| 750 | −0.015 | 0.9925 | 0.9925 |
| 1 500 | −0.030 | 0.9851 | 0.9850 |
| 3 000 | −0.060 | 0.9706 | 0.9700 |
| 6 000 | −0.120 | 0.9423 | 0.9400 |

**Repair.** Since $A_n$ now depends on the answer, solve $\hat{\alpha}_n = \alpha_n A_n(\alpha_n)$ for $\alpha_n$ by fixed-point iteration. It converges in a few steps because $A_n$ changes slowly with $\alpha$.

:::{prf:algorithm} Saturation-corrected enhancement
:label: alg-cr-saturation

1. Start from $\alpha_n^{(0)} = \hat{\alpha}_n / A_n(0)$.
2. Repeat: $\alpha_n^{(j+1)} = \hat{\alpha}_n / A_n\left(\max(\alpha_n^{(j)}, 0)\right)$, eq. {eq}`eq-cr-saturation`.
3. Stop when the change is below a fraction of $\sigma_{\hat\alpha}$; three or four iterations suffice.
:::

```python
# user
# α⁰ = α̂ / A(0)
enhancement = score / mf.score_sensitivity(cube, covariance, target, unit_absorption)
for _ in range(4):
    # today (radtrax)
    # α^{j+1} = α̂ / A(α^j)
    gain = mf.score_sensitivity(
        cube, covariance, target, unit_absorption, enhancement=jnp.clip(enhancement, 0)
    )                                                                         # (row, col)
    enhancement = score / gain                                                # (row, col) [α]
```

(bg-cycle-retrieval-numbers)=
## Worked numbers

| Model | What it assumes | Bias it leaves | Cost per scene |
|---|---|---|---|
| 1 · Forward model | Beer–Lambert, no scattering | — | one evaluation per state |
| 2 · Optimal estimation | Gaussian noise and prior | none beyond the model's | a few full-model iterations per pixel |
| 3 · Matched filter | A1, A2, A3 | offset $-f \bar{\alpha}_\text{plume}$; gain $\rho_n / \bar{\rho}$; saturation $\frac{1}{2} \alpha \bar{k}$ | one solve, one dot product per pixel |
| 3a · plume masked | A1, A3, plume-free background | gain and saturation | a few filter passes |
| 3b · with sensitivity | A1, A3 | saturation | one more dot product per pixel |
| 3c · with saturation | A3 | none of the three | three or four more passes |

:::{admonition} Units check: from ppm·m to kilograms
:class: tip
| Equation | Units and value |
|---|---|
| $1\ \mathrm{ppm\ m} = 10^{-6} p_s / (R T_s)$ | $\mathrm{Pa} / (\mathrm{J\ mol^{-1}\ K^{-1}}\ \mathrm{K})\ \mathrm{m} = \mathrm{mol\ m^{-2}}$ → 4.23 × 10⁻⁵ mol m⁻² |
| $\kappa = M_{\mathrm{CH_4}} \cdot 4.23 \times 10^{-5}$, the column-to-mass factor | $\mathrm{kg\ mol^{-1}}\ \mathrm{mol\ m^{-2}}$ → 6.77 × 10⁻⁷ kg m⁻² per ppm·m |
| $\Delta\Omega = \kappa \bar{\alpha}_\text{plume}$ | 6.77 × 10⁻⁷ × 1 500 → 1.02 × 10⁻³ kg m⁻² |
| $\sum_n \Delta\Omega_n a = N_\text{plume} \kappa \bar{\alpha}_\text{plume} a$ | 120 × 1.02 × 10⁻³ × 3 600 → ✓ 439 kg of methane in the plume |
:::

The 439 kg is what [example 2](#bg-cycle-quantification) starts from. If the saturation correction were skipped, the core pixels would read 1 to 6 % low and the mass about 1.5 % low; if the gain were skipped, the mass would be off by the plume-weighted mean of $\rho_n / \bar{\rho}$, which can be tens of percent over mixed ground.

(bg-cycle-retrieval-six-steps)=
## The six steps, for this problem

The modeling cycle found and fixed the errors. The [six steps](#bg-modeling-cycle) explain why there was a fast method to fix in the first place.

| Step | In this example | Status |
|---|---|---|
| **1 · Simple model** | `radtrax.ForwardModel`: table opacity, Beer–Lambert, band instrument | `today` |
| **2 · Model-based inference** | Optimal estimation per pixel; `retrieval.var3d` for fields | `today*` · radtrax#110 |
| **3 · Emulator** | The tangent-linear model $\vect{y} \approx \gvect{\mu}_y + \alpha \vect{t}$, with $\vect{k}$ by autodiff; a learned emulator is radtrax#259 | `today` · radtrax#259 |
| **4 · Emulator-based inference** | The matched filter: the closed-form inversion of the tangent model | `today` |
| **5 · Amortized inference** | Already amortized for the linear model: one direction $\gmat{\Sigma}_y^{-1} \vect{t}$ per scene | — |
| **6 · Improve** | This page's three repairs (`score_sensitivity`); the EMIT gate against the operational product, radtrax#117 | `today` · radtrax#117 |

:::{tip} What the two cycles did here
- **Six steps:** the forward model made the referee possible, the referee made it safe to use a linear emulator, and the emulator made inference a single projection.
- **Modeling cycle:** comparing step 4 with step 2 exposed three structural errors; each was traced to an assumption and removed.
- **What did not happen:** no parameter of the filter was tuned to make the numbers agree. Tuning would have fitted one scene and failed on the next.

*A learned emulator would replace A1 by something better than a tangent. It would be checked the same way, against the same referee.*
:::

(bg-cycle-retrieval-next)=
## What example 2 receives

| Handed on | Value | Used in example 2 as |
|---|---|---|
| Enhancement map, saturation-corrected | `(row, col)` in ppm·m | the observation of the plume fit |
| Its standard deviation | $\sigma_{\hat\alpha}$, per pixel | the observation error $\gmat{\Sigma}_\varepsilon$ |
| The plume's mass | 439 kg | the integrated mass enhancement |

:::{admonition} Sources and status
:class: dropdown
The matched filter and its sensitivity follow radtrax's `docs/theory/matched_filter.md`, after Thompson et al. (2015); optimal estimation follows Rodgers (2000). The six-step mapping follows plumax's `docs/design/04_rtm_stack.md`. Lines marked `today` call names that exist in radtrax at `f1cdea1`, newer than the submodule pin; `today*` marks a name that exists with the arguments sketched; `user` marks what the sketch defines itself. The running example's numbers are the explainer kit's; the unit absorption $\bar{k}$ and the score's noise are illustrative, and the saturation table is computed from them.
:::
