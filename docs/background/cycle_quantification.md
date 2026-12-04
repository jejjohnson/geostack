---
title: "From a column map to an emission rate: models, identifiability and the wind"
subtitle: "GeoStack · background · the modeling cycle · example 2 of 3 · L2 → L4"
short_title: "2 · Quantification"
description: "The second worked example of the modeling cycle. Plume quantification as a ladder of models: the integrated mass enhancement and the cross-sectional flux, a column plume derived from advection–diffusion, and a Bayesian image fit, with the error budget that shows why the wind dominates."
label: bg-cycle-quantification
date: "2026-12-03"
keywords:
  - integrated mass enhancement
  - Gaussian plume
  - emission rate
  - Laplace approximation
  - modeling cycle
  - plumax
---

+++ {"part": "abstract"}

The second worked example of [the modeling cycle](#bg-modeling-cycle). It starts from the column map that [example 1](#bg-cycle-retrieval) retrieved and asks how much the facility emits. The usual first answer, the integrated mass enhancement, follows from a mass balance in three lines and returns a number with no prediction of the image, so the compare step has nothing to hold. A column plume derived from advection–diffusion does predict the image. Fitting it makes the misfit visible, one structural change removes it, and the derivation shows what no image can supply: the image determines $Q / U$, never $Q$.

+++

:::{important} TL;DR: you can only improve a model that predicts what you observe
- **The mass enhancement is a mass balance.** In steady state the plume holds $M = Q t_\text{res}$, and the residence time is $t_\text{res} = L / U_\text{eff}$, so $Q = U_\text{eff} \mathrm{IME} / L$. It is fast and robust, and it says nothing about what the image should look like.
- **A column plume predicts the image.** Integrating steady advection–diffusion over height gives a Gaussian ridge whose area across the plume is $q = Q / U$ at every distance. Fitted to the map, it leaves a residual that can be read.
- **A patterned residual names the missing control.** A plume pointed along the reported wind leaves one flank positive and the other negative; letting the image set the direction removes the pattern.
- **The image fixes $q$, not $Q$.** $\mathbb{V}[\log Q] = \mathbb{V}[\log q] + \mathbb{V}[\log U]$. With a 5 % fit and a ±1 m s⁻¹ wind on 3 m s⁻¹, 98 % of the rate's variance is the wind's.
- **The fast posterior has a referee.** NUTS on the same posterior checks the Laplace approximation; when they agree, the fast one is used.
:::

(bg-cycle-quantification-operators)=
## The operators

**1 · Mass enhancement**

Add up the gas in the plume and divide by the time it takes to leave. The integrated mass enhancement over the plume mask, times an effective wind and divided by the plume's length scale, gives the rate.

$$
\rEst{\mathrm{IME}} = \sum_{n \in \rEst{\mathcal{M}}} \rCon{\kappa} \rIn{\hat{\alpha}_n} \rCon{a}
$$

$$
\rOut{Q} = \rEst{U_\text{eff}} \rEst{\mathrm{IME}} / \rEst{L}
$$

| Role | Symbol | Name | Shape | Unit | Note |
|---|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\hat{\alpha}}$ | enhancement map | `(row, col)` | ppm·m | from example 1 |
| <span class="gs-role gs-role-ext">External input</span> | $\rExt{U_{10}}$ | 10 m wind speed | `()` | m s⁻¹ | from a reanalysis |
| <span class="gs-role gs-role-par">Parameter</span> | $\rPar{\theta_{U,1}}$ | effective-wind slope | `()` | — | fitted to simulations |
| | $\rPar{\theta_{U,0}}$ | effective-wind offset | `()` | m s⁻¹ | fitted to simulations |
| <span class="gs-role gs-role-con">Constant</span> | $\rCon{\kappa}$ | column per enhancement | `()` | kg m⁻² (ppm·m)⁻¹ | |
| | $\rCon{a}$ | pixel area | `()` | m² | |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{\mathcal{M}}$ | plume mask | `(row, col)` | bool | |
| | $\rEst{L}$ | plume length | `()` | m | |
| | $\rEst{\mathrm{IME}}$ | integrated mass enhancement | `()` | kg | eq. 1 |
| | $\rEst{U_\text{eff}}$ | effective wind | `()` | m s⁻¹ | |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{Q}$ | emission rate | `()` | kg s⁻¹ | eq. 2 |

**2 · Column plume**

To have something to compare with the image, plumax predicts it: what a steady plume looks like from above. A Gaussian cross-section that widens with distance from the source carries the line density $q$ over a background.

$$
w(\rEst{d})^2 = \rCon{w_0}^2 + \rPar{w_\text{ref}}^2 (\rEst{d} / \rCon{d_\text{ref}})^{2\rPar{b}}
$$

$$
\phi_\text{plume}(\rIn{\vect{s}}) = \frac{1}{\sqrt{2\pi} w(\rEst{d})} \exp\left(-\frac{\rEst{c}^2}{2 w(\rEst{d})^2}\right)
$$

$$
\rOut{\Delta\Omega}(\rIn{\vect{s}}) = \rPar{q} \phi_\text{plume}(\rIn{\vect{s}}) + \rPar{\Omega_\text{bg}}
$$

| Role | Symbol | Name | Shape | Unit | Note |
|---|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\vect{s}}$ | pixel centres | `(pixel, 2)` | m | |
| <span class="gs-role gs-role-par">Parameter</span> | $\rPar{q}$ | line density | `()` | kg m⁻¹ | the controls, 7 numbers in all |
| | $\rPar{\varphi}$ | plume direction | `()` | rad |  |
| | $\rPar{\vect{s}_0}$ | source position | `(2,)` | m | |
| | $\rPar{w_\text{ref}}$ | reference width | `()` | m | |
| | $\rPar{b}$ | widening exponent | `()` | — | |
| | $\rPar{\Omega_\text{bg}}$ | background | `()` | kg m⁻² | |
| <span class="gs-role gs-role-con">Constant</span> | $\rCon{w_0}$ | pixel blur width | `()` | m | |
| | $\rCon{d_\text{ref}}$ | reference distance | `()` | m | |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{d}$ | along-plume distance | `(pixel,)` | m | eq. 1 |
| | $\rEst{c}$ | cross-plume distance | `(pixel,)` | m | eq. 1 |
| | $\rEst{w(d)}$ | cross-plume width | `(pixel,)` | m | eq. 1 |
| | $\rEst{\phi_\text{plume}}$ | unit cross-section shape | `(pixel,)` | m⁻¹ | eq. 2 |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\Delta\Omega}$ | column enhancement | `(row, col)` | kg m⁻² | eq. 3 |

**3 · Image fit**

Fit the plume's controls to the map. The minimiser is the MAP estimate, and the Laplace approximation at it gives the posterior covariance, from which the line density and its uncertainty follow.

$$
\rOut{\gvect{\theta}^\star} = \mathrm{argmin}_{\gvect{\theta}} \ \frac{1}{2} \Vert \rIn{\vect{y}} - h(\gvect{\theta}) \Vert^2_{\rIn{\gmat{\Sigma}_\varepsilon}^{-1}} + \frac{1}{2} \Vert \gvect{\theta} - \rPar{\gvect{\mu}_\theta} \Vert^2_{\rPar{\gmat{\Sigma}_\theta}^{-1}}
$$

$$
\rOut{\gmat{\Sigma}_{\theta \mid y}} = \left(\rPar{\gmat{\Sigma}_\theta}^{-1} + \mat{J}_h^\top \rIn{\gmat{\Sigma}_\varepsilon}^{-1} \mat{J}_h\right)^{-1}
$$

| Role | Symbol | Name | Shape | Unit | Note |
|---|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\vect{y}}$ | enhancement map | `(pixel,)` | kg m⁻² | from example 1 |
| | $\rIn{\gmat{\Sigma}_\varepsilon}$ | its error covariance | diagonal | (kg m⁻²)² | from example 1 |
| <span class="gs-role gs-role-par">Parameter</span> | $\rPar{\gvect{\mu}_\theta}$ | prior mean | `(7,)` | | wind product, catalogue position |
| | $\rPar{\gmat{\Sigma}_\theta}$ | prior covariance | `(7, 7)` | |  |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{h}$ | observation operator | `(pixel,)` | kg m⁻² | |
| | $\rEst{\mat{J}_h}$ | Jacobian of $h$ | `(pixel, 7)` | kg m⁻² per control | |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{q}$ | line density | `()` | kg m⁻¹ | |
| | $\rOut{\sigma_q}$ | its uncertainty | `()` | kg m⁻¹ | |

**4 · Wind**

The one input the image cannot supply is the wind, applied after the fit and independent of it. The rate is the line density times the transport wind, and their log-variances add.

$$
\rOut{Q} = \rIn{q} \rExt{U}
$$

$$
\mathbb{V}[\log \rOut{Q}] = \mathbb{V}[\log \rIn{q}] + \mathbb{V}[\log \rExt{U}]
$$

| Role | Symbol | Name | Shape | Unit | Note |
|---|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{q}$ | line density | `()` | kg m⁻¹ | from the fit |
| | $\rIn{\sigma_q}$ | its uncertainty | `()` | kg m⁻¹ | from the fit |
| <span class="gs-role gs-role-ext">External input</span> | $\rExt{U}$ | transport wind speed | `()` | m s⁻¹ | |
| | $\rExt{\sigma_U}$ | its uncertainty | `()` | m s⁻¹ | |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{Q}$ | emission rate | `()` | kg s⁻¹ | |
| | $\rOut{\sigma_Q}$ | its uncertainty | `()` | kg s⁻¹ | |

(bg-cycle-quantification-example)=
## The running example

:::{admonition} Running example: the same overpass, one level up
:class: seealso
Example 1 left a map of the plume's column enhancement, 120 pixels above the 750 ppm·m threshold with a mean of 1 500 ppm·m. A reanalysis gives the wind at 10 m, and a catalogue gives the facility's position.

| Quantity | Symbol | Value | Unit |
|---|---|---|---|
| Plume pixels, mean enhancement | $N_\text{plume}$, $\bar{\alpha}_\text{plume}$ | 120, 1 500 | —, ppm·m |
| Column per ppm·m | $\kappa$ | 6.77 × 10⁻⁷ | kg m⁻² (ppm·m)⁻¹ |
| Pixel area | $a$ | 3 600 | m² |
| 10 m wind speed | $U_{10}$ | 7.5 | m s⁻¹ |
| Effective-wind calibration | $(\theta_{U,1}, \theta_{U,0})$ | (0.34, 0.44) | (—, m s⁻¹) |
| Transport wind for the plume model (illustrative) | $U \pm \sigma_U$ | 3.0 ± 1.0 | m s⁻¹ |
| Relative error of the fitted line density (illustrative) | $\sigma_{\log q}$ | 0.05 | — |
:::

(bg-cycle-quantification-notation)=
## Notation

$n$ indexes the pixels at positions $\vect{s}_n$; $d$ and $c$ are a pixel's distance along and across the plume from the source $\vect{s}_0$, for a plume heading $\varphi$; $a$ is the pixel area; $N = N_{\Omega_y}$ is the number of pixels and $D_\theta = 7$ the number of controls.

| Symbol | Role | Shape | Unit |
|---|---|---|---|
| $\vect{y}$ | observation · column enhancement map, $\kappa \hat{\alpha}$ | $\mathbb{R}^{N}$ `(row, col)` | kg m⁻² |
| $\gmat{\Sigma}_\varepsilon$ | const · error of the map, diagonal | $\mathbb{R}^{N \times N}$ | kg² m⁻⁴ |
| $Q$ | out · emission rate | $\mathbb{R}$ | kg s⁻¹ |
| $q$ | state · line density, $Q / U$ | $\mathbb{R}$ | kg m⁻¹ |
| $\varphi, \vect{s}_0$ | state · plume direction and source position | $\mathbb{R}$, $\mathbb{R}^2$ | rad, m |
| $w_\text{ref}, b$ | state · width at $d_\text{ref}$, growth exponent | $\mathbb{R}$, $\mathbb{R}$ | m, — |
| $\Omega_\text{bg}$ | state · residual background column | $\mathbb{R}$ | kg m⁻² |
| $h$ | observation operator, controls to map | $\mathbb{R}^{D_\theta} \to \mathbb{R}^{N}$ | kg m⁻² |
| $U, \sigma_U$ | exogenous · transport wind and its standard deviation | $\mathbb{R}$, $\mathbb{R}$ | m s⁻¹ |

(bg-cycle-quantification-ime)=
## Model 1 · Add up the gas

The integrated mass enhancement (IME) is the workhorse of plume quantification. It is a mass balance on the plume as one box.

:::{prf:definition} The mass balance of a plume
:label: def-cq-mass-balance

Let $M(t)$ (kg) be the methane in the plume above background. The source adds it at rate $Q$, and the wind carries it out of the region with a residence time $t_\text{res}$ (s):

$$
\frac{\mathrm{d}M}{\mathrm{d}t} = Q - \frac{M}{t_\text{res}}
$$

In steady state, $M = Q t_\text{res}$.
:::

:::{prf:assumption} B1 · Residence time from a length and a wind
:label: asm-cq-residence

The plume leaves the masked region in the time the wind takes to cross it, $t_\text{res} = L / U_\text{eff}$, where $L$ is a length scale of the mask (here $\sqrt{N_\text{plume} a}$, as in Varon et al. (2018); plumax's `IMEEstimate` offers the mask's longest axis, its convex hull or its skeleton instead) and $U_\text{eff}$ an effective wind, calibrated against large-eddy simulations as a function of the 10 m wind: $U_\text{eff} = \theta_{U,1} U_{10} + \theta_{U,0}$. It breaks when the mask misses the faint edges, when the plume is not in steady state, or when the calibration's simulations do not resemble the scene.
:::

Measuring $M$ from the map as the IME and inserting B1:

$$
Q = \frac{U_\text{eff}}{L} \mathrm{IME} \text{ and } \mathrm{IME} = \sum_{n \in \mathcal{M}} \kappa \hat{\alpha}_n a
$$ (eq-cq-ime)

A second view of the same balance is the **cross-sectional flux**: in steady state the mass crossing any line across the plume per second is the emission rate, $Q = U \int \Delta\Omega(d, c) \mathrm{d}c$ at any distance $d$ downwind. It needs a centreline, and it gives one estimate per transect, whose scatter is a useful check.

```python
import plumax.geo

# Shapes: R × C pixels
# Units: [Ω] = kg m⁻²; [Q] = kg s⁻¹

# today (plumax)
# 𝓜 = [α̂_n > α_thr], small components dropped
mask = plumax.geo.PlumeMask(threshold=750.0, min_area_px=20)(enhancement)   # (R, C) bool
# today* (plumax)
# IME = Σ_𝓜 κ α̂ a,  Q = U_eff · IME / L
estimate = plumax.geo.IMEEstimate(
    wind_speed=effective_wind, length_method="max_axis", return_uncertainty=True
)(enhancement, mask)                                                        # → dict
```

:::{admonition} Running example: the mass enhancement
:class: seealso
$\mathrm{IME} = 120 \times 1\ 500 \times 6.77 \times 10^{-7} \times 3\ 600 = 439$ kg; $L = \sqrt{120 \times 3\ 600} = 657$ m; $U_\text{eff} = 0.34 \times 7.5 + 0.44 = 2.99$ m s⁻¹; so $Q = 2.99 \times 439 / 657 = 2.0$ kg s⁻¹, or 7.2 t h⁻¹.
:::

:::{warning} Watch out
The trouble is not that the IME is biased; it is that it gives you nothing to find a bias with. It never says what the image should look like, so the compare step of the modeling cycle has nothing to compare, and its uncertainty (often quoted as ±50 %) is a statement about the method across many scenes, not about this one.
:::

(bg-cycle-quantification-plume)=
## Model 2 · A plume that predicts the image

To have something to compare, write down what a steady plume looks like from above. Start from the transport equation and simplify it in numbered steps.

:::{prf:definition} Steady advection–diffusion
:label: def-cq-advection-diffusion

With the wind along $s_1$ at speed $U$, eddy diffusivities $K_1, K_2, K_3$ (m² s⁻¹) and a point source $Q$ at height $s_{3,\text{src}}$, the steady concentration $\rho_{\mathrm{CH_4}}(s_1, s_2, s_3)$ (kg m⁻³) satisfies

$$
U \frac{\partial \rho_{\mathrm{CH_4}}}{\partial s_1} = \frac{\partial}{\partial s_1}\left(K_1 \frac{\partial \rho_{\mathrm{CH_4}}}{\partial s_1}\right) + K_2 \frac{\partial^2 \rho_{\mathrm{CH_4}}}{\partial s_2^2} + \frac{\partial}{\partial s_3}\left(K_3 \frac{\partial \rho_{\mathrm{CH_4}}}{\partial s_3}\right) + Q \delta(s_1) \delta(s_2) \delta(s_3 - s_{3,\text{src}})
$$
:::

:::{prf:assumption} B2 · Slender plume
:label: asm-cq-slender

Transport along the wind dominates diffusion along it, $U L \gg K_1$, so the $K_1$ term is dropped. It breaks in light winds, near the source.
:::

:::{prf:assumption} B3 · No flux through the ground or the top
:label: asm-cq-noflux

$K_3 \partial \rho_{\mathrm{CH_4}} / \partial s_3 = 0$ at the ground and at the top of the boundary layer, so integrating over height removes the vertical term exactly. It breaks if methane is lost or entrained, which over a few kilometres it is not.
:::

Integrating over height under B2 and B3, the column $\Delta\Omega(s_1, s_2) = \int \rho_{\mathrm{CH_4}} \mathrm{d}s_3$ obeys a one-dimensional diffusion equation in which $s_1 / U$ plays the role of time:

$$
U \frac{\partial \Delta\Omega}{\partial s_1} = K_2 \frac{\partial^2 \Delta\Omega}{\partial s_2^2} \text{ and } \Delta\Omega(0, s_2) = \frac{Q}{U} \delta(s_2)
$$

whose solution is a Gaussian across the plume whose width grows downwind:

$$
\Delta\Omega(s_1, s_2) = \frac{Q}{U} \frac{1}{\sqrt{2\pi} w(s_1)} \exp\left(-\frac{s_2^2}{2 w(s_1)^2}\right) \text{ and } w(s_1)^2 = \frac{2 K_2 s_1}{U}
$$ (eq-cq-column-plume)

Card 2 generalises $w$ to a power law with a pixel-sized floor $w_0$, and rotates the coordinates to a heading $\varphi$ from a source $\vect{s}_0$, so that $d$ and $c$ are distances along and across the plume. Two consequences follow from eq. {eq}`eq-cq-column-plume` before any data are seen:

- **The cross-sectional flux is constant downwind.** $\int \Delta\Omega \mathrm{d}s_2 = Q / U$ at every $s_1$: the line density $q$.
- **Only $q = Q / U$ is identifiable.** A plume twice as strong in a wind twice as fast looks exactly the same from above. plumax's column plume therefore has a line-density control and no wind control.

(bg-cycle-quantification-fit)=
## Model 3 · Fit the plume to the image

:::{prf:definition} The image fit
:label: def-cq-image-fit

**1 · Joint.** Controls $\gvect{\theta} = (\log q, \varphi, \vect{s}_0, \log w_\text{ref}, b, \Omega_\text{bg})$ and the map $\vect{y}$:
$p(\vect{y}, \gvect{\theta}) = p(\vect{y} \mid \gvect{\theta}) p(\gvect{\theta})$.

**2 · Factorisation.** Given the controls, pixel errors are independent: $p(\vect{y} \mid \gvect{\theta}) = \prod_n p(y_n \mid \gvect{\theta})$.

**3 · Objective.** $\mathcal{L}_\text{MAP}(\gvect{\theta}) = -\log p(\vect{y} \mid \gvect{\theta}) - \log p(\gvect{\theta})$, minimised at $\gvect{\theta}^\star$.
:::

:::{prf:assumption} B4 · Gaussian pixel errors and prior
:label: asm-cq-gauss

$y_n = h_n(\gvect{\theta}) + \varepsilon_n$ with $\varepsilon_n \sim \mathcal{N}(0, \sigma_n^2)$ from example 1's map, and a Gaussian prior centred on the wind product's direction and the catalogue's position. It breaks where neighbouring pixels share an error (a residual surface feature), which a spatially correlated $\gmat{\Sigma}_\varepsilon$ or a learned background fixes.
:::

Under B4 the objective is card 3's weighted least squares. The controls enter through logarithms where they must stay positive, so the posterior is closer to Gaussian in those coordinates. At the minimum, the Laplace approximation takes the curvature as the posterior covariance; the share of each control set by the data is $1 - \sigma^2_\text{post} / \sigma^2_\text{prior}$.

```python
import jax.numpy as jnp
import plumax.coupled as cpl
import plumax.gauss_plume as gp

# Shapes: N pixels; D = 7 controls
# Units: [Ω] = kg m⁻²; [q] = kg m⁻¹

# today* (plumax)
# φ_plume(s; θ) = exp(−c² / 2w²) / (√(2π) w),  w² = w₀² + w_ref² (d / d_ref)^(2b)
plume = gp.ColumnPlume(reference_distance=1_000.0, initial_width=17.3, pixel_size=60.0)
# today (plumax)
source = gp.ColumnPlumeSource(plume=plume, geometry=reported_geometry)
# today (plumax)
# Σ_ε = diag(σ_n²)
instrument = cpl.Instrument("EMIT", receptors, retrieval_variance=column_std**2)  # (N, 2)
# today (plumax)
# θ ~ 𝒩(μ_θ, diag(σ_θ²)): direction from the wind product, s₀ from the catalogue
prior = cpl.CoupledPrior.from_std(prior_mean, prior_std)
# today (plumax)
# h(θ) = q φ_plume(s; θ) + Ω_bg
problem = cpl.CoupledProblem(
    forward=cpl.build_coupled_forward(source, [instrument]),
    prior=prior,
    observations={"EMIT": column_map},                                         # (N,)
)
# today (plumax)
# θ⋆ = argmin ℒ_MAP(θ),  Σ_θ∣y = (Σ_θ⁻¹ + J_hᵀ Σ_ε⁻¹ J_h)⁻¹
result = cpl.solve_coupled(problem)
```

:::{tip} Numerics
- **Whiten the controls.** The solver works in $\vect{z} = \gmat{\Sigma}_\theta^{-1/2} (\gvect{\theta} - \gvect{\mu}_\theta)$, so a metre of position and a degree of direction are on the same footing.
- **Quasi-Newton, then curvature.** L-BFGS finds the minimum; one Hessian at the end gives the Laplace covariance.
- **Cost.** One evaluation of $h$ is a Gaussian per pixel: milliseconds for a 256 × 256 tile. The whole fit takes seconds, which is why this example needs no emulator.
:::

(bg-cycle-quantification-compare)=
## Compare: read the residual

(fig-cq-plume)=
:::::{div}
:class: gs-figure gs-mc-fig

<span class="gs-mc-title">Read the residual: a plume pointed the wrong way</span>

::::{div}
:class: gs-mc-pans

:::{div}
:class: gs-mc-pn

<span class="gs-mc-ptt">Truth and the reported wind</span><span class="gs-mc-fill gs-mc-fill-o" style="clip-path:polygon(30.9px 108.9px,190.2px 81.3px,174.1px 31.8px,29.1px 103.1px)"></span><span class="gs-mc-e gs-mc-e-o" style="left:30.9px;top:108.9px;width:161.7px;transform:rotate(-9.83deg)"></span><span class="gs-mc-e gs-mc-e-o" style="left:190.2px;top:81.3px;width:52.1px;transform:rotate(-108.02deg)"></span><span class="gs-mc-e gs-mc-e-o" style="left:174.1px;top:31.8px;width:161.6px;transform:rotate(153.82deg)"></span><span class="gs-mc-e gs-mc-e-o" style="left:29.1px;top:103.1px;width:6.1px;transform:rotate(72.76deg)"></span><span class="gs-mc-src" style="left:26px;top:102px"></span><span class="gs-mc-wind"></span><span class="gs-mc-pcap">wind product</span>{span .gs-mc-ang}`$18^\circ$`
:::

:::{div}
:class: gs-mc-pn

<span class="gs-mc-ptt">Fit along the reported wind</span><span class="gs-mc-e gs-mc-e-m" style="left:30.9px;top:108.9px;width:161.7px;transform:rotate(-9.83deg)"></span><span class="gs-mc-e gs-mc-e-m" style="left:190.2px;top:81.3px;width:52.1px;transform:rotate(-108.02deg)"></span><span class="gs-mc-e gs-mc-e-m" style="left:174.1px;top:31.8px;width:161.6px;transform:rotate(153.82deg)"></span><span class="gs-mc-e gs-mc-e-m" style="left:29.1px;top:103.1px;width:6.1px;transform:rotate(72.76deg)"></span><span class="gs-mc-fill gs-mc-fill-s" style="clip-path:polygon(30.0px 109.0px,190.0px 146.0px,190.0px 66.0px,30.0px 103.0px)"></span><span class="gs-mc-e gs-mc-e-s" style="left:30.0px;top:109.0px;width:164.2px;transform:rotate(13.02deg)"></span><span class="gs-mc-e gs-mc-e-s" style="left:190.0px;top:146.0px;width:80.0px;transform:rotate(-90.00deg)"></span><span class="gs-mc-e gs-mc-e-s" style="left:190.0px;top:66.0px;width:164.2px;transform:rotate(166.98deg)"></span><span class="gs-mc-e gs-mc-e-s" style="left:30.0px;top:103.0px;width:6.0px;transform:rotate(90.00deg)"></span><span class="gs-mc-src" style="left:26px;top:102px"></span>{span .gs-mc-pos}`$+$`{span .gs-mc-neg}`$-$`{span .gs-mc-pcap}`residual: $+$ above, $-$ below`
:::

:::{div}
:class: gs-mc-pn

<span class="gs-mc-ptt">Fit with the direction free</span><span class="gs-mc-e gs-mc-e-m" style="left:30.9px;top:108.9px;width:161.7px;transform:rotate(-9.83deg)"></span><span class="gs-mc-e gs-mc-e-m" style="left:190.2px;top:81.3px;width:52.1px;transform:rotate(-108.02deg)"></span><span class="gs-mc-e gs-mc-e-m" style="left:174.1px;top:31.8px;width:161.6px;transform:rotate(153.82deg)"></span><span class="gs-mc-e gs-mc-e-m" style="left:29.1px;top:103.1px;width:6.1px;transform:rotate(72.76deg)"></span><span class="gs-mc-fill gs-mc-fill-s" style="clip-path:polygon(30.9px 108.9px,190.2px 81.3px,174.1px 31.8px,29.1px 103.1px)"></span><span class="gs-mc-e gs-mc-e-s" style="left:30.9px;top:108.9px;width:161.7px;transform:rotate(-9.83deg)"></span><span class="gs-mc-e gs-mc-e-s" style="left:190.2px;top:81.3px;width:52.1px;transform:rotate(-108.02deg)"></span><span class="gs-mc-e gs-mc-e-s" style="left:174.1px;top:31.8px;width:161.6px;transform:rotate(153.82deg)"></span><span class="gs-mc-e gs-mc-e-s" style="left:29.1px;top:103.1px;width:6.1px;transform:rotate(72.76deg)"></span><span class="gs-mc-src" style="left:26px;top:102px"></span><span class="gs-mc-pcap">residual: noise</span>
:::
::::

:::{div}
:class: gs-figcap

What the plume model predicts and what goes wrong when its direction is fixed. The truth (left) heads off the reported wind; a plume forced along the reported wind (middle) compensates by widening, and its residual has one positive and one negative flank; with the direction fitted (right) the residual is noise.
:::
:::::

The first fit takes the plume's direction from the wind product and fits the rest. Two diagnostics come out of the residual $\vect{r} = \vect{y} - h(\gvect{\theta}^\star)$:

- **Its size:** the reduced $\chi^2 = \frac{1}{N} \sum_n r_n^2 / \sigma_n^2$ should be near 1.
- **Its shape:** a residual that is negative along one flank and positive along the other is a plume pointing the wrong way. No value of $q$ or $w_\text{ref}$ can rotate the prediction, so the fit widens the plume and raises $q$ to cover gas it cannot reach: a systematic misfit.

**Repair.** Add the direction $\varphi$ and the source position $\vect{s}_0$ to the controls, with the wind product and the catalogue as their priors. The prior keeps them sensible when the plume is faint; when it is bright, the data share of both is close to 100 %.

(fig-cq-ladder)=
:::::{div}
:class: gs-figure gs-mc-fig

::::{div}
:class: gs-mc-lad

<span class="gs-mc-title">The outer loop on quantification</span>

:::{div}
:class: gs-mc-box gs-mc-sea

<span class="gs-mc-b">Model 1 · Mass enhancement</span><span class="gs-mc-s">a mask, a wind speed, a length</span>
:::

:::{div}
:class: gs-mc-eg

{span .gs-mc-e1}`$Q = U_\text{eff} \mathrm{IME} / L$`<span class="gs-mc-e2">predicts no image</span>
:::

:::{div}
:class: gs-mc-tr2

<span class="gs-mc-dn gs-mc-co"></span><span class="gs-mc-cmp">compare: nothing to compare the image with</span><span class="gs-mc-why">the model returns a number, not a prediction</span>
:::

:::{div}
:class: gs-mc-box gs-mc-sea

<span class="gs-mc-b">Model 2 · Plume along the reported wind</span>{span .gs-mc-s}`$q$, width and background fitted`
:::

:::{div}
:class: gs-mc-eg

{span .gs-mc-e1}`reduced $\chi^2$ well above $1$`{span .gs-mc-e2}`$q$ and the width too large`
:::

:::{div}
:class: gs-mc-tr2

<span class="gs-mc-dn gs-mc-co"></span><span class="gs-mc-cmp">compare: the residual is one-sided along the plume</span><span class="gs-mc-why">the plume does not point where the wind says</span>
:::

:::{div}
:class: gs-mc-box gs-mc-or

<span class="gs-mc-b">Model 3 · Direction and source fitted</span>{span .gs-mc-s}`$\varphi$ and $\vect{s}_0$ become controls`
:::

:::{div}
:class: gs-mc-eg

{span .gs-mc-e1}`reduced $\chi^2 \approx 1$`{span .gs-mc-e2}`$q$ to about $5\ \%$`
:::
::::

:::{div}
:class: gs-figcap

The outer loop on quantification. The first change is to a model that predicts the observation at all; the second adds the control the residual asked for.
:::
:::::

(bg-cycle-quantification-referee)=
## The referee: is the quick posterior right?

The Laplace posterior is a Gaussian fitted to the curvature at the optimum. It is cheap, and it is wrong when the posterior is skewed or curved: near a faint plume, or when the direction is poorly constrained. The referee samples the same posterior without that assumption.

```python
import numpyro
import numpyro.distributions as dist
from numpyro.infer import MCMC, NUTS

# Shapes: D controls; S draws

# user
# the same posterior, sampled in coordinates scaled by the Laplace covariance:
# θ = θ⋆ + C z with C Cᵀ = Σ_θ∣y, so the sampler sees unit scale in every direction
def model():
    whitened = numpyro.sample("chi", dist.ImproperUniform(dist.constraints.real_vector, (), (D,)))
    theta = unflatten(result.mean + cholesky @ whitened)                       # (D,)
    # log p(θ)
    numpyro.factor("prior", prior_log_density(theta))
    # y ~ 𝒩(h(θ), Σ_ε)
    numpyro.sample("y", dist.Normal(problem.predict_stacked(theta), noise_std).to_event(1),
                   obs=column_map)

# today (numpyro)
draws = MCMC(NUTS(model), num_warmup=400, num_samples=800).run(key)            # (S, D)
```

The density is exact; only the coordinates come from the approximation. Compare the two posteriors control by control: the shift of the means in units of the sampler's standard deviation, and the ratio of the widths. When both are close to 0 and 1, the Laplace posterior is used for every scene, and NUTS is rerun when the model changes.

(bg-cycle-quantification-wind)=
## What the image cannot see

Card 4 applies the wind after the fit. Because $Q = q U$ and the two are independent, the variances of their logarithms add:

$$
\sigma^2_{\log Q} = \sigma^2_{\log q} + \sigma^2_{\log U} \text{ and } \sigma^2_{\log U} = \log\left(1 + \frac{\sigma_U^2}{U^2}\right)
$$ (eq-cq-error-budget)

:::{admonition} Units check: from a map to a rate
:class: tip
| Equation | Units and value |
|---|---|
| $q = \int \Delta\Omega \mathrm{d}c$ | $\mathrm{kg\ m^{-2}} \cdot \mathrm{m} = \mathrm{kg\ m^{-1}}$ → 2.0 / 3.0 = 0.67 kg m⁻¹ |
| $\sigma_{\log q}$ | — → 0.05 (illustrative) |
| $\sigma^2_{\log U} = \log(1 + 1.0^2 / 3.0^2)$ | — → $\sigma_{\log U}$ = 0.325 |
| $\sigma_{\log Q} = \sqrt{0.05^2 + 0.325^2}$ | — → 0.328; the wind's share of the variance is 97.7 % |
| $Q = q U$ | $\mathrm{kg\ m^{-1}} \cdot \mathrm{m\ s^{-1}} = \mathrm{kg\ s^{-1}}$ → ✓ 2.0 kg s⁻¹, 68 % interval 1.44 to 2.78 |
:::

The image fixes the plume to about 5 %; the rate inherits the wind's 33 %. A better plume model would not change that. A better wind would, and so would a catalogue that stores $q$ and applies winds later, which plumax#111 proposes.

:::{warning} Watch out
A misfitting model can land closer to the true rate than a correct one, when its error in $q$ cancels an error in the wind. Judge a model on what the data constrain (the image and $q$), not on a final number that also contains an input the model never saw.
:::

(bg-cycle-quantification-chain)=
## What example 1's errors do here

The plume fit inherits whatever example 1 got wrong. An uncorrected matched-filter map under-reads dark ground near the source and over-reads bright ground downwind; the fit faithfully reproduces that as a wrong width exponent and a biased $q$. A level cannot repair the one below it; it can only report, through its residual, that something does not fit.

(bg-cycle-quantification-numbers)=
## Worked numbers

| Model | Predicts the image? | What it needs | Uncertainty |
|---|---|---|---|
| 1 · Mass enhancement | no | mask, $U_{10}$, calibration | a fixed fraction, about ±50 % |
| 1′ · Cross-sectional flux | no | centreline, transport wind | scatter across transects |
| 2 · Column plume along the reported wind | yes | wind direction as given | Laplace; residual patterned |
| 3 · Column plume, direction fitted | yes | priors on $\varphi$, $\vect{s}_0$ | Laplace, checked by NUTS |
| with the wind | — | $U \pm \sigma_U$ | eq. {eq}`eq-cq-error-budget` |

(bg-cycle-quantification-six-steps)=
## The six steps, for this problem

| Step | In this example | Status |
|---|---|---|
| **1 · Simple model** | `plumax.gauss_plume.ColumnPlume`: a Gaussian ridge with a power-law width, per unit line density | `today` |
| **2 · Model-based inference** | `plumax.coupled.solve_coupled` (L-BFGS, Laplace); NUTS on the same posterior as the referee | `today` |
| **3 · Emulator** | Skipped: one evaluation of the model takes milliseconds | — |
| **4 · Emulator-based inference** | Skipped with it | — |
| **5 · Amortized inference** | A network from the image and its context straight to the posterior of $q$, for screening thousands of scenes | plumax#87 |
| **6 · Improve** | A meandering centreline (plumax#270), cross-plume transects (#269), per-pixel noise from the retrieval (#272), the gate against metered releases (#273) | plumax#265 |

:::{tip} What the two cycles did here
- **Modeling cycle:** the first change was not a better parameter but a different kind of model, one that predicts the observation. After that, one residual named one missing control.
- **Six steps:** the model is cheap, so steps 3 and 4 are skipped and the referee of step 2 is simply a sampler.
- **What stays open:** the wind. No turn of either cycle on this image reduces it.

*Real plumes bend. A straight plume on a bent one leaves a residual of the same kind as the misdirected one, and the next control is a centreline (plumax#270).*
:::

(bg-cycle-quantification-next)=
## What example 3 receives

| Handed on | Value | Used in example 3 as |
|---|---|---|
| One catalogue event | $Q$ = 2.0 kg s⁻¹ = 7 200 kg h⁻¹, $\sigma_{\log Q}$ = 0.33 | what a detection looks like |
| Draws of $Q$ | from the posterior of $\log q$ and the wind | the measurement error of each detection's rate |
| How it is built | `plumax.population.catalog.event_from_posterior` | the per-event payload of the population tier |

:::{admonition} Sources and status
:class: dropdown
The mass enhancement is Varon et al. (2018), as implemented by `plumax.geo.IMEEstimate`. The column plume, the line density and the treatment of the wind follow plumax's `docs/design/01_tier1_image_fit.md`. Lines marked `today` call names that exist in plumax at `290f31f`, newer than the submodule pin; `user` marks what the sketch defines. The running example's IME numbers are the explainer kit's; the transport wind and the fit's relative error are illustrative, and the error budget is computed from them.
:::
