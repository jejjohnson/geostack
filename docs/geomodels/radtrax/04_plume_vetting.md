---
title: "Plume vetting"
subtitle: "radtrax · 4 · A spectral test that tells a methane plume from a plume-shaped false positive, from the radiances the matched filter threw away"
short_title: "radtrax · 4 · Plume vetting"
description: "Plume vetting for methane: pair the strong pixels of a matched-filter candidate with same-surface pixels outside it, divide, and fit methane's transmittance to the ratio. On a synthetic EMIT-like scene the fit keeps a real plume and rejects a carbonate patch the matched filter scored higher."
keywords:
  - radtrax
  - plume vetting
  - matched filter
  - false positives
  - EMIT
  - methane
numbering:
  heading_1: true
  heading_2: true
  figure: true
  table: true
  code: true
---

+++ {"part": "abstract"}

A matched filter scores each pixel by one number: how much its spectrum looks like methane's absorption, after whitening by the scene's clutter.
Anything that removes light under methane's 2.3 μm band scores, so carbonate soils, salt pans, shadows and instrument stripes reach the analyst as plumes.
**Plume vetting** goes back to the radiances.
It pairs each strong pixel inside a candidate with a pixel outside it that has the same surface, divides the two, and asks whether the ratio has the shape of methane's transmittance.
A misfit score, $D_{\text{norm}}$, then accepts or rejects the candidate; the EMIT daily methane digest auto-alerts below 0.3 [@ruzicka2026].
On a synthetic EMIT-like scene the matched filter gives a carbonate patch twice the mean score of a real plume.
The fit recovers the plume at $D_{\text{norm}} = 0.14$ with 93 % of its column, and finds no methane in the patch ($D_{\text{norm}} = 1.00$), which sits inside its own scene's null distribution.
**radtrax** already has every physical piece: the layered forward model supplies the transmittance the reference code reads from MODTRAN tables, and its Legendre continuum replaces a degree-10 monomial.
[radtrax · 5](05_plume_vetting_plan.md) places the code in the stack and plans its build.

+++

:::{note} About this page
:class: dropdown

| | |
|---|---|
| **Status** | Proposal. Nothing in the stack vets plumes yet: radtrax at `8c49ff1` (5 December 2026) has no vetting module. This page fixes the method, and [radtrax · 5](05_plume_vetting_plan.md) where it goes; the build is radtrax's wave 5, epic [radtrax#146](https://github.com/jejjohnson/radtrax/issues/146) |
| **Reading time** | about 25 minutes |
| **Audience** | anyone triaging matched-filter detections, and anyone deciding what radtrax's retrieval subpackage holds |
| **Companions** | [radtrax · 5](05_plume_vetting_plan.md) (where vetting lives, and the plan); [radtrax · 1](01_column_retrieval.md) (the column retrieval and the matched filter); [radtrax · 3](03_design.md) (the forward model this page differentiates through); [plumax · 1](../plumax/01_emission_rate.md) (the emission rate a vetted plume feeds); [package boundaries](../package_boundaries.md) (the ownership rules) |
| **Code checked against** | radtrax at `9989007` and geotoolz at `9c41acd` (`main`, 15 October 2026); the reference implementation, emit-sds/plume-vetting at `47fc6ad` (10 December 2025), both its scripts and its `pv/` package. Read on 16 October 2026 |
| **Running example** | every number and figure is from one run of the page's notebook, which builds the scene from a fixed seed and asserts each number the page shows. That notebook did not reach this repository; the executed target notebook of draft PR [radtrax#162](https://github.com/jejjohnson/radtrax/pull/162) (`docs/notebooks/plume_vetting.ipynb`) reproduces the same numbers; code comments carry the [status markers](../../overview_examples.md#ex-markers) |
| **Sources** | the source report "Plume Vetting: A Report" supplied by the author [@geostack_plume_vetting_note]; Xiang et al. [@xiang2024]; Růžička et al. [@ruzicka2026]; the reference implementation [@emit_plume_vetting] |
:::

:::{important} The spectrum is synthetic
The methane lines are radtrax's synthetic Voigt table, 150 lines between 4252 and 4348 cm⁻¹ (2300 to 2351 nm), as in [radtrax · 3](03_design.md).
The scene therefore has 9 absorbing EMIT-like bands where EMIT has 46 between 2100 and 2440 nm, and its absorption is shallower: a 2,480 ppm·m enhancement takes at most 1.8 % of a band.
Every effect below has the sign and the cause it would have on EMIT; its size is the size it has on this scene.
In particular $D_{\text{norm}}$ thresholds do not transfer between band sets, which is one reason the page calibrates its own null ([stage 5](#rx4-stage-5)).
:::

:::{important} What changed from the source report
The source report's **method stands**: pair, divide, fit methane's transmittance times a continuum, score the misfit.
Reading the reference code changes six of its details, each argued in a [Differs box](../../overview.md#sec-conventions):

- **$D_{\text{norm}}$ is normalised** by the ratio's own spread; as the report writes it, 0.3 could never be a threshold ([the score](#rx4-score)).
- **A constant absorption coefficient biases the column low**, not high ([stage 1](#rx4-stage-1)).
- **Pairing is one-to-one** by Euclidean distance, with the best half kept ([stage 3](#rx4-stage-3)).
- **The continuum is a degree-10 polynomial** in raw wavelength in the reference code ([stage 4](#rx4-stage-4)).
- **The reference code already builds a per-scene null** from 100 rotated and translated copies ([stage 5](#rx4-stage-5)).
- **The code belongs in radtrax, not plumax** ([radtrax · 5](05_plume_vetting_plan.md)).
:::

(rx4-problem)=
## What vetting is for

**TL;DR.** The matched filter finds everything that looks like methane in one number; vetting checks the spectrum behind the number.

The orbital methane workflow shared by EMIT, Tanager-1, EnMAP and CHIME ends in a list of candidate polygons, each a blob on the matched-filter map.
The matched filter of [radtrax · 1](01_column_retrieval.md) projects each pixel's spectrum onto one target, so it keeps one number of the 285 EMIT bands.
Surfaces with their own absorption near 2.3 μm (calcite, dolomite, kaolinite, gypsum), dark water, shadows and striping all project onto that target.
A segmentation network on the matched-filter map learns plume shapes, which a plume-shaped confounder also has.

Vetting is a second test on the same data.
It is not independent of the first: its pixels are chosen by the matched filter and come from the same cube.
It is more selective because it tests the shape of the absorption across a wide window, where the matched filter tests a single projection.
[](#tbl-rx4-uses) lists the operational modes the source report describes; the numbers are the report's, from Růžička et al., and were not checked against the paper's body.

:::{table} Four ways one vetting kernel is used, as the source report describes them from Růžička et al.
:label: tbl-rx4-uses
| Mode | What runs | Threshold | Reported outcome |
|---|---|---|---|
| Daily digest | every new EMIT scene, alerts without review | $D_{\text{norm}} < 0.3$ | 43 alerts in three months, about 0.51 a day, same-day latency |
| Analyst queue | candidates ranked by $(D_{\text{norm}}, \alpha, \text{ML confidence})$ | 0.3 to 0.5 for review | 63 % fewer false positives in the first 100 than ranking by ML confidence |
| Archive completion | two years of EMIT, about 46,000 scenes | as the digest | 157 missed plumes, about a quarter of confirmable events |
| Other gases | NH₃, NO₂ and CO windows | per gas | 78, 219 and 51 new sources; not yet automatic |
:::

The paper's abstract confirms the headline: at least a quarter of large plumes may have been missed by visual review [@ruzicka2026].

(rx4-model)=
## The model

**Problem.** Let $L_{\text{in}}(\lambda)$ be the radiance of a pixel under the plume and $L_{\text{out}}(\lambda)$ that of a pixel outside it, at wavelength $\lambda$.
Write $\rho(\lambda)$ and $\rho'(\lambda)$ for their surface reflectances, $F_0(\lambda)$ for the solar irradiance at the top of the atmosphere, $\theta_s$ and $\theta_v$ for the solar and view zenith angles, $T_{\text{atm}}(\lambda)$ for the one-way transmittance of everything but the plume, and $\Delta X$ for the plume's column enhancement in mol/m².
With the two-way air mass $m = \sec\theta_s + \sec\theta_v$, a Lambertian surface gives

```{math}
:label: rx4-eq-forward
L_{\text{in}}(\lambda) = \frac{F_0 \cos\theta_s}{\pi} \rho(\lambda) T_{\text{atm}}(\lambda)^{m} E(\lambda; \Delta X) + \epsilon(\lambda),
\qquad
L_{\text{out}}(\lambda) = \frac{F_0 \cos\theta_s}{\pi} \rho'(\lambda) T_{\text{atm}}(\lambda)^{m} + \epsilon'(\lambda),
```

where $\epsilon$ and $\epsilon'$ are sensor noise and $E(\lambda; \Delta X)$ is the band transmittance of the enhancement along the two-way path, averaged over the band's response.
The ratio cancels the sun, the geometry and the ambient atmosphere, and leaves the plume and whatever of the two surfaces does not cancel:

```{math}
:label: rx4-eq-ratio
R(\lambda) = \frac{\overline{L_{\text{in}}}(\lambda)}{\overline{L_{\text{out}}}(\lambda)} \approx \eta(\lambda) E(\lambda; \Delta X),
\qquad
\eta(\lambda) = \frac{\overline{\rho}(\lambda)}{\overline{\rho'}(\lambda)},
```

with the bars averages over the pairs.
The pairing exists to make $\eta$ smooth: if each in-plume pixel is matched to an out-of-plume pixel of the same material, $\eta$ is close to one and varies slowly in $\lambda$.
The fit models $\eta$ as a low-order series $P(\lambda; c) = \sum_{k=0}^{K-1} c_k P_k(x)$, with $P_k$ the Legendre polynomials and $x \in [-1, 1]$ the wavelength mapped across the fitting window $\Lambda$:

```{math}
:label: rx4-eq-fit
\hat R(\lambda; \Delta X, c) = P(\lambda; c) E(\lambda; \Delta X),
\qquad
(\widehat{\Delta X}, \hat c) = \arg\min_{\Delta X \ge 0, c} \sum_{\lambda \in \Lambda} \left( R(\lambda) - \hat R(\lambda; \Delta X, c) \right)^2 .
```

The source report writes the concentration-pathlength $\alpha$ in ppm·m; this page keeps radtrax's $\Delta X$ in mol/m² and converts at the surface layer, where 1 ppm·m is $4.03 \times 10^{-5}$ mol/m² (AFGL US Standard, 1013 hPa and 288 K).

:::{warning} Differs from the source
The source report fits $\exp(-\alpha \kappa_{\text{eff}}(\lambda; \alpha))$ with $\kappa_{\text{eff}}$ read from a MODTRAN table over solar and view zenith, elevation, water vapour and $\alpha$.
In the stack that table is not needed: $E(\lambda; \Delta X) = y_b(\text{state} + \Delta X) / y_b(\text{state})$ is two calls of radtrax's `ForwardModel` for the scene's own geometry and water vapour, on any grid of $\Delta X$.
Its curve of growth is exact to the model, so the "old" and "new" tables of the reference code become one function.
:::

(rx4-score)=
### The score

**Problem.** Given the fit, measure how much of the ratio's shape it leaves unexplained, in a way that does not depend on the plume's strength.
Divide out the continuum, $q(\lambda) = R(\lambda) / P(\lambda; \hat c)$, and compare $q$ with the fitted transmittance, relative to $q$'s own spread about its mean $\bar q$ over the window:

```{math}
:label: rx4-eq-dnorm
D_{\text{norm}} = \frac{\frac{1}{|\Lambda|} \sum_{\lambda \in \Lambda} \left| q(\lambda) - E(\lambda; \widehat{\Delta X}) \right|}{\frac{1}{|\Lambda|} \sum_{\lambda \in \Lambda} \left| q(\lambda) - \bar q \right|} .
```

A perfect fit gives 0.
With no methane, $\widehat{\Delta X} = 0$, $E = 1$ and $\bar q \approx 1$, so the numerator and the denominator are the same and $D_{\text{norm}} \approx 1$.
A real plume lowers it because its absorption is most of $q$'s spread; a confounder leaves it near 1 because the fit cannot put its absorption into $E$.
The digest's thresholds for CH₄ are below 0.3 to alert, 0.3 to 0.5 to review, and above 0.5 to reject.

:::{warning} Differs from the source
The source report defines $D_{\text{norm}}$ as the mean absolute residual $\frac{1}{|\Lambda|} \sum |R - \hat R|$, in transmittance units.
A plume that takes a few percent of the light leaves residuals of a fraction of a percent, so a threshold of 0.3 on that quantity would accept everything.
The reference code (`pv/src/pv/pv.py`, "Xiang, et al. eq. 11") divides by the mean absolute deviation of $q$, as in [](#rx4-eq-dnorm), which makes the score dimensionless and the thresholds meaningful.
Its own comment calls the choice "as implemented" and invites questioning its rationale; [the open questions](#rx4-open-questions) take that up.
:::

(rx4-running)=
## The running example: a plume and a carbonate patch

One 64 × 64 scene, EMIT-like: 39 channels, 30 outside methane's band (1000 to 2050 nm) and 9 inside it (2296 to 2356 nm, 8.5 nm wide, every 7.5 nm), Gaussian noise at a signal-to-noise ratio of 300 per channel.
Three surface classes, each a smooth reflectance spectrum, cover the scene in patches, with a brightness texture of a few percent on top.
**Candidate A** is a Gaussian plume from a point source, peaking at 7,441 ppm·m; its mask, 748 pixels, is where the truth exceeds 500 ppm·m.
**Candidate B** is a 111-pixel ellipse, as elongated as a plume, of a surface whose reflectance dips by 6 % around 2335 nm (15 nm wide), as a carbonate's does.
The geometry is a 35° sun and a 10° view; the atmosphere is AFGL US Standard to 20 km with CH₄ and a stand-in H₂O.

:::{figure} ../../images/radtrax-plume-vetting/rx4-scene.svg
:label: fig-rx4-scene
:alt: Two maps of the 64 by 64 scene on one colour scale in ppm·m. Left, the true enhancement: a plume from a source on the left, spreading to the right, outlined in green as candidate A; candidate B, outlined in brown at the top right, has no methane. Right, the matched filter: noisy everywhere, with the plume's core strong and its tail weak, and candidate B uniformly positive.

The truth and the matched filter, with the two candidates' masks. The matched filter scores the carbonate patch B higher, on average, than the plume A.
:::

(rx4-stage-1)=
### Stage 1 · The transmittance the fit needs (radtrax)

**TL;DR.** Compute the methane transmittance of each band for this scene, at every column the fit might try, and see what a constant absorption coefficient gets wrong.

**Problem.** For the scene's state $x_{\text{atm}}$, surface-free unit albedo and geometry $g$, the band radiance $y_b(\Delta X)$ of a column enhancement $\Delta X$ placed in the bottom layer defines $E_b(\Delta X) = y_b(\Delta X) / y_b(0)$, for $b = 1, \dots, B$ bands.
The reference code's "old" model assumes a constant coefficient, $E_b \approx \exp(-\varepsilon_b \Delta X)$, with $\varepsilon_b = -\partial \ln y_b / \partial \Delta X$ at $\Delta X = 0$: the matched filter's unit absorption target.

```{code-block} python
:caption: The transmittance table and the constant-coefficient bias, from a real run.
# Shapes: B = 9 absorbing bands; D = 801 columns, 0 to 0.4 mol/m²
model = ForwardModel(opacity, BeerLambert(),
                     GaussianInstrument(NU_CM, CENTERS_NM, FWHM_NM))  #   today
# y_b(ΔX) for unit albedo, the plume in the bottom layer
y = jax.vmap(lambda d: model(atm.add_column("CH4", d),
                             Lambertian(1.0), geometry))(DX_GRID)   # (D,) → (D, B)  today
# E_b(ΔX) = y_b(ΔX) / y_b(0)
E_TABLE = y / y[0]                                                  # (D, B)  user
# ε_b = −∂ ln y_b / ∂ΔX at 0
eps = -unit_absorption_target(model, atm, Lambertian(1.0), geometry)  # (B,)  today
# ΔX_lin = −(εᵀ ln E) / (εᵀ ε): the constant-ε fit of an exact E
bias = {dx: fit_linear_eps(E_TABLE[dx]) / dx - 1 for dx in (0.05, 0.1, 0.3)}  # user
# → −1.4 %, −2.8 %, −7.7 %
```

The constant coefficient underestimates the column by 1.4 % at 0.05 mol/m² (1,240 ppm·m), 2.8 % at 0.1 mol/m² and 7.7 % at 0.3 mol/m² (7,440 ppm·m).
Lines saturate, so a strong plume absorbs less per molecule than the weak-absorption slope predicts, and a fit that assumes the slope needs fewer molecules to explain the absorption.
This is the curve-of-growth bias of [radtrax · 1](01_column_retrieval.md), with the same sign.

:::{warning} Differs from the source
The source report says the constant-slope table "systematically overestimates α" for strong plumes.
The sign is the other way: a slope taken at small $\alpha$ is the steepest the curve of growth has, so the fit's $\alpha$ is too small.
The report's conclusion stands (strong plumes need the table over $\alpha$), and the stack's forward model provides it without a table.
:::

(rx4-stage-2)=
### Stage 2 · The matched filter flags both (radtrax)

**TL;DR.** Run the stack's matched filter on the scene; both candidates score, and the false one scores higher.

**Problem.** With $z = \ln L$ per pixel, background mean $\mu$, shrunk covariance $\Sigma$ and target $t$ (zero outside the band), the matched filter is $\widehat{\Delta X}_{\text{MF}} = t^\top \Sigma^{-1} (z - \mu) / t^\top \Sigma^{-1} t$, the column a methane plume would need to explain the pixel's projection.

```{code-block} python
:caption: The matched filter on the scene, from a real run.
# Shapes: H = W = 64; B = 39 channels, 9 in band
lnL = np.log(L)                                               # (H, W, B)       user
target = np.concatenate([np.zeros(30), t])                    # (B,)            user
cov = estimate_cov_shrunk(lnL, mu)                            # (B, B) operator today
# ΔX_MF = tᵀ Σ⁻¹ (z − μ) / tᵀ Σ⁻¹ t
mf = apply_image(lnL, mu, cov, target)                        # (H, W, B) → (H, W)  today
# off-candidate σ: 484 ppm·m; mean on A: 593, on B: 1,162
```

The filter's noise away from both candidates is 484 ppm·m, large because the window has 9 bands.
Both candidates have pixels above three standard deviations (peaks of 7,135 and 2,555 ppm·m), and B's mean score, 1,162 ppm·m, is twice A's, 593 ppm·m ([](#fig-rx4-scene)).
A's mean is low because its mask includes the plume's faint tail; the carbonate's dip covers the whole of B.
On the matched filter alone, B is the stronger plume.

(rx4-stage-3)=
### Stage 3 · Seeds, pairs and the ratio spectrum (geotoolz → radtrax)

**TL;DR.** Pick the candidate's strongest pixels, match each to a pixel outside with the same surface, and divide.

**Problem.** Inside a candidate's mask $M$, take the $k = 40$ pixels of largest matched-filter score below the mask's 99th percentile (the cap drops extreme values, as the original scripts' `extreme_pts_flag` did), and grow them by one pixel inside $M$: the in-plume set $I$.
The background pool $O$ is every pixel within 16 pixels of $I$'s bounding box, outside every candidate, with $|\widehat{\Delta X}_{\text{MF}}|$ under two standard deviations.
Pair $I$ to $O$ one to one by minimising the total Euclidean distance between out-of-band spectra $s(\cdot)$, a linear assignment, and keep the best half of the pairs by distance:

```{math}
:label: rx4-eq-pairing
\pi^\star = \arg\min_{\pi: I \to O \text{ injective}} \sum_{i \in I} \left\| s(i) - s(\pi(i)) \right\|_2 .
```

```{code-block} python
:caption: Seeds, pairs and the ratio, from a real run.
# Shapes: B_out = 30, B_in = 9; n_I in-plume pixels, n_O pool pixels
seeds = seeds_in(mask)                                        # (H, W) bool     user
grown = dilate_mask(seeds, structure=np.ones((3, 3), bool)) & mask   # (H, W)  today (geotoolz)
# ‖s(i) − s(o)‖₂ on out-of-band radiance
d = np.linalg.norm(s_in[:, None] - s_out[None], axis=-1)       # (n_I, n_O)      user
rows, cols = linear_sum_assignment(d)                          # π⋆, one to one  scipy
# R(λ) = mean L_in / mean L_out over the best half of the pairs
R = L_in[best].mean(0) / L_out[best].mean(0)                   # (n, B_in) → (B_in,)  user
# kept pairs: 64 for A, 54 for B
```

:::{warning} Differs from the source
The source report pairs by cosine similarity, taking each in-plume pixel's best match independently, so one background pixel can serve many.
The reference code's original scripts offer three distances (L1-normalised Euclidean, spectral angle, cosine); its `pv/` package uses plain Euclidean distance, a one-to-one assignment (`scipy.optimize.linear_sum_assignment`) and keeps the best half (`SPECTRAL_SIMILARITY_FRACTION_RETAINED: 0.5`).
It grows the seeds with a Gaussian filter ($\sigma = 1$ pixel, threshold 0.05), which equals a 3 × 3 dilation, and caps the seeds at the 99th percentile; this page follows `pv/`.
:::

(rx4-stage-4)=
### Stage 4 · The fit and the score (radtrax)

**TL;DR.** Fit methane's transmittance times a quadratic continuum to each ratio, and score the misfit.

**Problem.** Solve [](#rx4-eq-fit) with $K = 3$ Legendre coefficients.
For a fixed $\Delta X$ the model is linear in $c$, so $\hat c(\Delta X)$ is a least-squares solve with the design matrix $A_{bk} = E_b(\Delta X) P_k(x_b)$.
Profiling over the 801 grid columns and keeping the one of least squared residual gives $\widehat{\Delta X}$ without an iterative solver; then [](#rx4-eq-dnorm) gives the score.

```{code-block} python
:caption: The profile fit and D_norm, from a real run.
# Shapes: B = 9 bands; K = 3 Legendre coefficients; D = 801 columns
V = legendre.legvander(x_b, 2)                              # (B, K)            user
# A(ΔX) = diag(E(ΔX)) V;  ĉ(ΔX) = argmin ‖A ĉ − R‖²
A = E_TABLE[:, :, None] * V[None]                           # (D, B, K)         user
c = np.stack([np.linalg.lstsq(A[d], R)[0] for d in range(D)])   # (D, K)        user
# ΔX̂ = argmin_ΔX ‖A(ΔX) ĉ(ΔX) − R‖²
d = np.argmin(((np.einsum("dbk,dk->db", A, c) - R) ** 2).sum(1))  # (D,) → ()  user
# D_norm = mean|q − E| / mean|q − q̄|,  q = R / P
D = d_norm(R, V @ c[d], E_TABLE[d])                         # (B,) → ()         user
# A: ΔX̂ = 1,737 ppm·m, D_norm = 0.14;  B: ΔX̂ = 0, D_norm = 1.00
```

:::{figure} ../../images/radtrax-plume-vetting/rx4-fits.svg
:label: fig-rx4-fits
:alt: Four panels. Top left, candidate A's continuum-divided ratio against the fitted methane transmittance across nine bands from 2296 to 2356 nm, dipping to 0.987 at 2326 nm and following the fit closely. Top right, a histogram of D_norm for 100 null copies of A, from about 0.25 to 1.05, with A's 0.14 to the left of all of them and the 0.3 threshold dashed. Bottom left, candidate B's ratio scattered by about one percent around a flat fit at 1. Bottom right, B's null copies, mostly near 1, with B's value of 1.00 among them.

Left: each candidate's ratio with the continuum divided out (dots) and the fitted transmittance (line). Right: the score of 100 null copies of each candidate (grey), the candidate's score (colour) and the digest's threshold (dashed).
:::

Candidate A fits at $\widehat{\Delta X} = 1{,}737$ ppm·m with $D_{\text{norm}} = 0.14$, below the digest's threshold ([](#fig-rx4-fits)).
Candidate B fits at $\widehat{\Delta X} = 0$: the continuum takes the carbonate's smooth dip, nothing methane-shaped is left, and $D_{\text{norm}} = 1.00$.
The vetting score reverses the matched filter's order.

A's column is 6.8 % below the truth over its kept pixels, 1,865 ppm·m, for two reasons the notebook separates.
Averaging: with each in-plume pixel divided by itself without the plume, so that only the averaging is left, the fit returns 1,811 ppm·m (−2.9 %), because the transmittance is convex in $\Delta X$ and the fit returns the column of the mean transmittance, not the mean column.
Pairing: the same pairs on noise-free radiance return 1,700 ppm·m, so the residual mismatch between paired surfaces costs about six points more, which the quadratic continuum does not absorb.
With the constant coefficient of stage 1, the same ratio gives 1,687 ppm·m.
Vetting's $\widehat{\Delta X}$ is a score, not a retrieval; the column for the emission rate comes from a per-pixel retrieval of the vetted plume.

:::{warning} Differs from the source
The source report's continuum is a polynomial of degree 1 or 2 in $\lambda$.
The reference code fits degree 10 (`TRANSMITTANCE_MODEL_POLYNOMIAL_DEGREE: 10`) in raw monomials of wavelength in nanometres with `scipy.optimize.curve_fit`, and its original scripts search degrees 1 to 25.
Monomials of $\lambda \approx 2300$ to the tenth power make the least-squares problem badly conditioned; a Legendre series on the window, as radtrax's `PolynomialAlbedo` uses, spans the same functions with orthogonal columns.
Eleven continuum coefficients on 46 bands also leave little room for methane's shape to show in the misfit, so the degree is a parameter that sets the threshold.
:::

(rx4-stage-5)=
### Stage 5 · A null from the same scene (radtrax)

**TL;DR.** Vet 100 rotated and moved copies of each candidate's mask where there is no plume, and compare.

**Problem.** The honest null hypothesis is not white noise but "this scene's clutter, with no plume".
Draw $N = 100$ copies $M_j$ of the mask $M$, each rotated by an angle uniform on $[0°, 360°)$ and translated uniformly, kept inside the scene and away from every candidate.
Vet each copy exactly as the candidate, and report where the candidate's score falls in the copies' distribution, $\hat p = \frac{1}{N} \sum_j \mathbb{1}[D_{\text{norm}}(M_j) \le D_{\text{norm}}(M)]$.

```{code-block} python
:caption: The per-scene null for each candidate, from a real run.
# Shapes: N = 100 copies; each (H, W) bool
copies = null_masks(mask, 100)                     # rotate, translate, no overlap   user
scores = np.array([[vet(m)[k] for k in ("dx_ppmm", "d_norm")]
                   for m in copies])                # (N, 2)                          user
# p̂ = mean 1[D_norm(M_j) ≤ D_norm(M)]
p_hat = (scores[:, 1] <= vet(mask)["d_norm"]).mean()   # A: 0.00;  B: 0.42           user
```

None of A's copies scores as low as A; their 5th percentile is 0.47 and their median 0.82, and one of 100 falls below 0.3.
42 of B's 100 copies score at or below B: the carbonate patch is indistinguishable from the scene's clutter, which is what a false positive is.
The copies' columns stay small (95th percentile 212 ppm·m for A's shape), so a column threshold alone would also have rejected B here; on a scene whose confounder projects onto the methane shape, it would not.

:::{warning} Differs from the source
The source report says the reference implementation "uses fixed thresholds" and leaves per-scene testing as a proposal.
Its `pv/` package already vets `NUM_PLUME_VARIATIONS: 100` rotated and translated copies of each plume (`EMITPlume.new_random_variation`), the null of Xiang et al.; it records the scores but does not yet turn them into a decision.
Its copies avoid only their own plume; the example also keeps them off every other candidate, so one plume cannot inflate another's null.
:::

(rx4-reference)=
## What the reference code fixes

[](#tbl-rx4-reference) lists the settings of the reference package, `pv/config/config.yaml`, that the running example follows or changes.

:::{table} The reference implementation's vetting settings, and this page's.
:label: tbl-rx4-reference
| Setting | `pv/` (EMIT) | This page | Why it matters |
|---|---|---|---|
| Fitting window | 2100–2440 nm (46 bands) | 2296–2356 nm (9 bands) | thresholds depend on it |
| Seeds | 40 below the 99th percentile | the same | the paper used 30 |
| Seed growth | Gaussian filter, $\sigma = 1$, $> 0.05$ | 3 × 3 dilation | equal |
| Background pool | ±200 pixels, $\lvert \text{MF} \rvert < 30$ ppm·m | ±16 pixels, under 2σ | scene size, filter noise |
| Pairing | Euclidean, one to one, best half | the same |  |
| Pairing bands | outside 1640–1690 and 2100–2440 nm | outside the 9 bands |  |
| Continuum | degree 10, monomials in λ | degree 2, Legendre | conditioning |
| Transmittance | a target file read from disk (`TODO` in the code) | radtrax's forward model | the "new" table in one call |
| Fit | `curve_fit`, Levenberg–Marquardt | profile over 801 columns | no starting point |
| Null | 100 copies, avoid own plume | 100 copies, avoid every candidate |  |
:::

The `pv/` package is a cleaner rewrite of the original scripts, with one top-level application and a configuration file.
Its transmittance is still a placeholder: it reads a fixed AVIRIS-3 target from `./data` with a comment marking it a test kludge, so the scene-dependent table of the original scripts (`target_generation_new.py`) has not been ported into it.

(rx4-open-questions)=
## Open questions

1. **Is $D_{\text{norm}}$ the right score?** It mixes the fit's quality with the plume's strength through its denominator, and its threshold depends on the band set and the continuum's degree. A likelihood ratio between the fits with and without methane, calibrated on the scene's null, would be dimensionless for the right reason.
2. **Fixed or per-scene thresholds?** The digest uses 0.3 everywhere; the null of [stage 5](#rx4-stage-5) gives each candidate a p-value. The EMIT validation scenes of radtrax's v1 are the place to compare the two.
3. **Uncertainty on the score.** Resampling the pairs with replacement gives a spread on $(\widehat{\Delta X}, D_{\text{norm}})$ for the cost of a few more fits.
4. **Several gases at once.** NH₃ has three windows that the source report combines by product; co-emitted CH₄ and NH₃, or NO₂ and CO, could share one fit with a transmittance per gas.
5. **What sets the detection limit?** The smallest column whose $D_{\text{norm}}$ separates from the null is the vetting's own detection limit, and it should join the matched filter's in the probability-of-detection curves.

(rx4-todos)=
## Upcoming work

:::{table} Follow-ups from this page.
:label: tbl-rx4-todos
| Follow-up | Where | Why |
|---|---|---|
| Build the vetting kernel and its GeoTensor operator | radtrax | [radtrax · 5](05_plume_vetting_plan.md), workstreams A to C |
| Port the notebook to `notebooks/geomodels/radtrax_04_plume_vetting.py`, importing radtrax's vetting once it lands | geostack | the page's numbers regenerate from this repository |
| Rerun that notebook on HITRAN lines across 2100–2440 nm | geostack | the 9-band window understates the fit's power |
| Vet the V1-E scene catalogue against the L2B plume list | geostack, radtrax | thresholds on real EMIT scenes ([radtrax · 5](05_plume_vetting_plan.md#rx5-ws-d)) |
:::

(rx4-references)=
## References

- The source report on plume vetting [@geostack_plume_vetting_note].
- Xiang et al. on the plume transmittance score [@xiang2024].
- Růžička et al. on fully automatic trace-gas plume detection with EMIT [@ruzicka2026].
- The reference implementation, emit-sds/plume-vetting, at the revision in the header [@emit_plume_vetting].
- radtrax and geotoolz at the revisions in the header.

:::{admonition} Sources and status
:class: dropdown

From the artifact "Plume vetting", a rendered preview of radtrax · 4 (16 October 2026), converted on 8 December 2026. The MyST source and its notebook were on a local branch that was never pushed; this page is rebuilt from the preview.

Every section is here, in its order. Changed in conversion: the links to the companion preview point to [radtrax · 5](05_plume_vetting_plan.md), the status names radtrax's wave 5 issues, the four citations joined `references.bib`, and the two figures are the preview's SVG files.
:::
