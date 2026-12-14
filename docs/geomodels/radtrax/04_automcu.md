---
title: 'Can unmixing tell methane from the dirt it sits on?'
subtitle: "radtrax · 4 · AutoMCU for methane"
short_title: "radtrax · 4 · AutoMCU"
description: "Every methane retrieval in the 2.3 µm window carries a model of the surface underneath, stated or not. This page makes that model explicit as linear spectral unmixing, adds methane as one more column, and then walks through AutoMCU: the Monte Carlo unmixing scheme from arid-land ecology that handles surface variability by drawing endmembers at random."
label: radtrax-automcu
date: "2026-12-08"
keywords: [AutoMCU, spectral unmixing, Monte Carlo, methane, imaging spectroscopy, radtrax]
numbering:
  equation: false
---

+++ {"part": "abstract"}

Every methane retrieval in the 2.3 µm window carries a model of the surface underneath, stated or not. This page makes that model explicit as linear spectral unmixing, adds methane as one more column, and then walks through AutoMCU: the Monte Carlo unmixing scheme from arid-land ecology that handles surface variability by drawing endmembers at random.

+++

:::{important} TL;DR · Four claims, one pixel

- **Every retrieval has a surface model**: the matched filter's is a Gaussian $(\gvect{\mu}_y, \gmat{\Sigma}_y)$, subspace detectors' is a span of endmembers, optimal estimation's is a prior. Unmixing is the version where the surface is a sum of named materials.
- **Methane is one more endmember**: under the optically thin assumption the gas adds a column $\vect{J}_h$ to the endmember matrix, and the retrieval is a sum-to-one constrained least-squares solve with a closed form.
- **AutoMCU replaces one endmember matrix by a library**: draw one spectrum per class at random, solve, repeat $N_{\mathcal{E}}$ times, report the mean and spread. It was designed on the SWIR2 window (2.0–2.4 µm), the same channels methane uses.
- **The unweighted average is the weak point**: it averages over the prior on endmembers, not the posterior. On our synthetic pixel it returns 4 100 ± 1 490 ppm·m for a true 1 500; weighting each draw by its fit gives 1 790 ± 310.
- **The test**: on a no-plume pixel the weighted estimate must sit within its spread of zero, and fractions must not move when the gas column is added.
:::

## Four operators per pixel

**[1 · Window, tie and gas signature](#radtrax-automcu-tour)**

$$
\vect{y}_n = [y^\text{full}_{n,c}]_{c \in \mathcal{S}_\text{win}} \tag{1}
$$

$$
\mat{P} = \mat{I} - \vect{1} \vect{e}_{c_0}^\top \tag{2}
$$

$$
\tilde{\vect{y}}_n = \mat{P} \vect{y}_n \tag{3}
$$

$$
\vect{J}_h = -\vect{y}_n \odot \vect{a}(\mathrm{SZA}, \mathrm{VZA}) \tag{4}
$$

| Role | Symbol | Shape | Unit | Note |
|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\vect{y}^\text{full}_n}$ | `(band_full,)` | — | L2A reflectance |
| <span class="gs-role gs-role-ext">External input</span> | SZA, VZA | `(), ()` | degrees |  |
| <span class="gs-role gs-role-par">Parameter</span> | $\rPar{\mathcal{S}_\text{win}}$ | `(band,)` | nm | 2100–2448 nm |
|  | $\rPar{c_0}$ | `()` | — | tie channel |
| <span class="gs-role gs-role-con">Constant</span> | $\rCon{\vect{a}(\cdot)}$ | `(band,)` | (ppm·m)⁻¹ | RT lookup |
|  | $\rCon{\vect{1}, \vect{e}_{c_0}, \mat{I}}$ | `(band,), (band,), (band, band)` | — |  |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{\vect{y}_n}$ | `(band,)` | — | eq. 1 |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\mat{P}}$ | `(band, band)` | — | eq. 2 |
|  | $\rOut{\tilde{\vect{y}}_n}$ | `(band,)` | — | eq. 3 |
|  | $\rOut{\vect{J}_h}$ | `(band,)` | (ppm·m)⁻¹ | eq. 4 |

*↓ draw one spectrum per material from the libraries*

**[2 · Draw endmembers](#radtrax-automcu-automcu)**

$$
\mathcal{E} = \{1, \ldots, N_{\mathcal{E}}\} \tag{1}
$$

$$
i_d^{(e)} \sim \mathrm{Uniform}\{1, \ldots, N_{\mathcal{B}_d}\} \tag{2}
$$

$$
\gvect{\phi}_d^{(e)} = \vect{b}_{d, i_d^{(e)}} \tag{3}
$$

$$
\gmat{\Phi}^{(e)} = [\gvect{\phi}_1^{(e)}, \ldots, \gvect{\phi}_{D_f}^{(e)}] \tag{4}
$$

| Role | Symbol | Shape | Unit | Note |
|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | PRNG key | `()` | — | randomness only |
| <span class="gs-role gs-role-par">Parameter</span> | $\rPar{\mathcal{B}_d = \{\vect{b}_{d,i}\}}$ | `(lib, band) per class` | — | field libraries |
|  | $\rPar{N_{\mathcal{E}}}$ | `()` | — | 50 in the paper |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{i_d^{(e)}}$ | `(draw, end)` | — | eq. 2 |
|  | $\rEst{\gvect{\phi}_d^{(e)}}$ | `(band,)` | — | eq. 3 |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\gmat{\Phi}^{(e)}}$ | `(draw, band, end)` | — | eq. 4 |

*↓ for each draw: augment with the gas column, solve with sum to one*

**[3 · Constrained unmixing, one draw](#radtrax-automcu-algorithm)**

$$
\mat{H}^{(e)} = [\mat{P} \gmat{\Phi}^{(e)}, \mat{P} \vect{J}_h] \tag{1}
$$

$$
\gmat{\Lambda}^{(e)} = \sigma_\varepsilon^{-2} \mat{H}^{(e)\top} \mat{H}^{(e)} \tag{2}
$$

$$
\hat{\vect{x}}_\text{u}^{(e)} = \sigma_\varepsilon^{-2} (\gmat{\Lambda}^{(e)})^{-1} \mat{H}^{(e)\top} \tilde{\vect{y}}_n \tag{3}
$$

$$
\hat{\vect{x}}^{(e)} = \hat{\vect{x}}_\text{u}^{(e)} - (\gmat{\Lambda}^{(e)})^{-1} \vect{g} \frac{\vect{g}^\top \hat{\vect{x}}_\text{u}^{(e)} - 1}{\vect{g}^\top (\gmat{\Lambda}^{(e)})^{-1} \vect{g}} \tag{4}
$$

$$
\mathcal{J}^{(e)} = \frac{1}{2 \sigma_\varepsilon^2} \Vert \tilde{\vect{y}}_n - \mat{H}^{(e)} \hat{\vect{x}}^{(e)} \Vert_2^2 \tag{5}
$$

| Role | Symbol | Shape | Unit | Note |
|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\tilde{\vect{y}}_n}$ | `(band,)` | — |  |
|  | $\rIn{\vect{J}_h}$ | `(band,)` | (ppm·m)⁻¹ |  |
|  | $\rIn{\gmat{\Phi}^{(e)}}$ | `(band, end)` | — |  |
| <span class="gs-role gs-role-par">Parameter</span> | $\rPar{\sigma_\varepsilon}$ | `()` | — | reflectance noise |
| <span class="gs-role gs-role-con">Constant</span> | $\rCon{\mat{P}}$ | `(band, band)` | — | from box 1 |
|  | $\rCon{\vect{g}}$ | `(state,)` | — | (1, 1, 1, 0) |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{\mat{H}^{(e)}}$ | `(band, state)` | —, (ppm·m)⁻¹ | eq. 1 |
|  | $\rEst{\gmat{\Lambda}^{(e)}}$ | `(state, state)` | mixed | eq. 2 |
|  | $\rEst{\hat{\vect{x}}_\text{u}^{(e)}}$ | `(state,)` | —, ppm·m | eq. 3 |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\hat{\vect{x}}^{(e)} = (\hat{\vect{f}}^{(e)}, \hat{\alpha}^{(e)})}$ | `(state,)` | —, ppm·m | eq. 4 |
|  | $\rOut{\mathcal{J}^{(e)}}$ | `()` | — | eq. 5 |

*↓ collapse the draws into a mean and a spread*

**[4 · Aggregate the draws](#radtrax-automcu-automcu)**

$$
w^{(e)} = \exp(-\mathcal{J}^{(e)}) / \sum_{e' \in \mathcal{E}} \exp(-\mathcal{J}^{(e')}) \tag{1}
$$

$$
\bar{\vect{x}}_n = \sum_{e \in \mathcal{E}} w^{(e)} \hat{\vect{x}}^{(e)} \tag{2}
$$

$$
\hat{\gmat{\Sigma}}_{x,n} = \sum_{e \in \mathcal{E}} w^{(e)} (\hat{\vect{x}}^{(e)} - \bar{\vect{x}}_n)(\hat{\vect{x}}^{(e)} - \bar{\vect{x}}_n)^\top \tag{3}
$$

$$
N_\text{eff} = 1 / \sum_{e \in \mathcal{E}} (w^{(e)})^2 \tag{4}
$$

| Role | Symbol | Shape | Unit | Note |
|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\hat{\vect{x}}^{(e)}, \mathcal{J}^{(e)}}$ | `(draw, state), (draw,)` | —, ppm·m |  |
| <span class="gs-role gs-role-par">Parameter</span> | none |  |  | AutoMCU sets $w^{(e)} = 1 / N_{\mathcal{E}}$ instead of eq. 1 |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{w^{(e)}}$ | `(draw,)` | — | eq. 1 |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\bar{\vect{x}}_n = (\bar{\vect{f}}_n, \bar{\alpha}_n)}$ | `(state,)` | —, ppm·m | eq. 2 |
|  | $\rOut{\hat{\gmat{\Sigma}}_{x,n}}$ | `(state, state)` | mixed | eq. 3 |
|  | $\rOut{N_\text{eff}}$ | `()` | — | eq. 4 |

|  | Kind | Dimensions | Example here |
|---|---|---|---|
|  | scalar | `()` | $\hat{\alpha}^{(e)}$, $\sigma_\varepsilon$, $\mathcal{J}^{(e)}$ |
|  | vector | `(state,)` | state $\hat{\vect{x}}^{(e)} = (\hat{\vect{f}}^{(e)}, \hat{\alpha}^{(e)})$ |
|  | spectrum | `(band,)` | $\vect{y}_n$, $\vect{a}$, $\vect{J}_h$, one endmember $\gvect{\phi}_d^{(e)}$ |
|  | matrix / operator | `(band, end)` | endmember matrix $\gmat{\Phi}^{(e)}$, tie operator $\mat{P}$ |
|  | dataset | `(lib, band)` | endmember library (bundle) $\mathcal{B}_d$ |
|  | ensemble | `(draw, …)` | Monte Carlo draws $\hat{\vect{x}}^{(e)}$, $e \in \mathcal{E}$ |
|  | weights | `(draw,)` | importance weights $w^{(e)}$ |

:::{note} Running example · One EMIT pixel over arid rangeland, with a plume on top

A 60 m pixel of shrubland, dry grass and calcareous soil, the kind of surface around Permian Basin well pads. The surface spectra and the methane absorption are synthetic, built to have the right shapes (seed 7, script in the footer); every number below comes from running them.

| Quantity | Symbol | Role | Value | Unit |
|---|---|---|---|---|
| Window channels, 2100–2448 nm at 7.4 nm | $N_{\mathcal{S}_y}$ | size | 48 | — |
| Tie channel | $\lambda_{c_0}$ | θ | 2 100 | nm |
| Library sizes: PV, NPV, soil | $N_{\mathcal{B}_d}$ | θ | 120, 150, 200 | — |
| Draws per pixel (paper, our test) | $N_{\mathcal{E}}$ | θ | 50, 2 000 | — |
| True cover: PV, NPV, soil | $\vect{f}$ | truth | 0.15, 0.30, 0.55 | — |
| True enhancement | $\alpha$ | truth | 1 500 | ppm·m |
| Peak unit absorption | $\max_c a_c$ | const | 2.15 × 10⁻⁵ | (ppm·m)⁻¹ |
| Absorption depth at peak, $1 - e^{-\alpha a}$ | — | derived | 3.2 | % |
| Reflectance noise | $\sigma_\varepsilon$ | θ | 0.002 | — |
| Methane mass in the pixel, $\kappa \alpha w_n$ | — | derived | 3.66 | kg |

The last row ties back to the plumax page: 120 such pixels make its 439 kg plume.
:::

$n$ indexes pixels; $c$ indexes channels in the window $\mathcal{S}_y$, $c = 1, \ldots, N_{\mathcal{S}_y}$, with tie channel $c_0$; $d$ indexes the $D_f = 3$ material classes (PV, NPV, soil); $i$ indexes spectra inside a library; $e \in \mathcal{E}$ indexes Monte Carlo draws. The state is $\vect{x}_n = (\vect{f}_n, \alpha_n)$ with $D_x = D_f + 1 = 4$. Unmixing papers call the endmember matrix $\mat{E}$ or $\mat{M}$; here it is $\gmat{\Phi}$, because it is a linear decoder, and $\mathcal{E}$ is kept for the draws.

| Symbol | Role | Shape | Unit |
|---|---|---|---|
| $\vect{y}_n$ | in · apparent surface reflectance in the window | $\mathbb{R}^{N_{\mathcal{S}_y}}$ `(band,)` | — |
| $\vect{f}_n$ | state · cover fractions of the $D_f$ classes | $\mathbb{R}^{D_f}$ `(end,)` | — |
| $\alpha_n$ | state · methane column enhancement | $\mathbb{R}$ | ppm·m |
| $\gmat{\Phi}$, $\gvect{\phi}_d$ | endmember matrix, its column $d$ | $\mathbb{R}^{N_{\mathcal{S}_y} \times D_f}$, $\mathbb{R}^{N_{\mathcal{S}_y}}$ | — |
| $\mathcal{B}_d$, $\vect{b}_{d,i}$ | θ · library (bundle) of class $d$, spectrum $i$ | $N_{\mathcal{B}_d}$ spectra in $\mathbb{R}^{N_{\mathcal{S}_y}}$ | — |
| $\vect{a}$ | const · methane unit absorption at $\vect{u}$ | $\mathbb{R}^{N_{\mathcal{S}_y}}$ | (ppm·m)⁻¹ |
| $\vect{J}_h$ | Jacobian of reflectance w.r.t. $\alpha_n$ | $\mathbb{R}^{N_{\mathcal{S}_y}}$ | (ppm·m)⁻¹ |
| $\mat{P}$ | tie operator: subtract channel $c_0$ | $\mathbb{R}^{N_{\mathcal{S}_y} \times N_{\mathcal{S}_y}}$ | — |
| $\tilde{\vect{y}}_n$ | tied reflectance | $\mathbb{R}^{N_{\mathcal{S}_y}}$ | — |
| $\mat{H}$ | linear observation map, tied endmembers and gas | $\mathbb{R}^{N_{\mathcal{S}_y} \times D_x}$ | —, (ppm·m)⁻¹ |
| $\vect{g}$ | const · sum selector $(1, 1, 1, 0)$ | $\mathbb{R}^{D_x}$ | — |
| $\sigma_\varepsilon$ | θ · reflectance noise standard deviation | $\mathbb{R}_{>0}$ | — |
| $\gmat{\Lambda}$ | est · precision of $\hat{\vect{x}}$ for one draw | $\mathbb{R}^{D_x \times D_x}$ | mixed |
| $\mathcal{J}$ | cost: negative log likelihood of one draw | $\mathbb{R}$ | — |
| $w^{(e)}$, $N_\text{eff}$ | importance weight of draw $e$, effective sample size | $\mathbb{R}_{\ge 0}$, $\mathbb{R}$ | — |

(radtrax-automcu-tour)=
## 1 · A tour: where unmixing hides in gas retrieval

Start from the data. An imaging spectrometer like EMIT or AVIRIS-NG records radiance; after atmospheric correction for the well-mixed background, each pixel has an apparent reflectance $\vect{y}_n$. Methane's strongest usable absorption for these instruments sits between about 2.2 and 2.4 µm. The trouble is that the ground absorbs there too: dry grass and wood (non-photosynthetic vegetation, NPV) have cellulose and lignin features near 2.1 and 2.3 µm, clays near 2.2 µm, carbonates near 2.33 µm. A retrieval that does not know what the surface looks like will read any of those as gas.

:::{figure} ../../images/radtrax-automcu/fig-1.svg
:label: radtrax-automcu-fig-1
:alt: Endmember bundle means and methane unit absorption over 2100 to 2450 nm

Synthetic libraries used on this page: mean (line) and 10–90 % range (band) of each class, with the methane unit absorption $\vect{a}$ scaled to fit (dashed). The NPV and soil features sit under the methane features. Shapes follow the materials above; values are not field data.
:::

So every retrieval carries a surface model. They differ in what the model is, and four families cover most of the literature:

| Family | Surface model | Gas enters as | Examples |
|---|---|---|---|
| Statistical background | one Gaussian $(\gvect{\mu}_y, \gmat{\Sigma}_y)$ per scene, or per cluster | a target direction $\vect{J}_h$ scored against $\gmat{\Sigma}_y$ | matched filter (Thompson et al. 2015), cluster-tuned MF (Funk et al. 2001), mag1c (Foote et al. 2020) |
| Structured background | a subspace spanned by endmembers $\gmat{\Phi}$ | project out $\gmat{\Phi}$, then fit $\vect{J}_h$ | orthogonal subspace projection (Harsanyi & Chang 1994) |
| Physical joint fit | a smooth baseline or a prior over surface reflectance | a state element in a nonlinear forward model | IMAP-DOAS on AVIRIS (Thorpe et al. 2014), optimal estimation with a surface prior (Thompson et al. 2018) |
| Unmixing with variability | a sum of materials, each drawn from a library | one more column of the mixing matrix | MESMA (Roberts et al. 1998), bundles (Bateson et al. 2000), AutoMCU (Asner & Lobell 2000); with a gas column: this page |

The first family never names a material; it learns the background from the scene. The last names every material and pays for it with a library. The middle two sit between. Read top to bottom, the table is a slide from "the surface is noise" to "the surface is a state".

:::{prf:definition} Linear mixing: a pixel is an area-weighted sum of materials

If the materials sit side by side and light hits only one before returning, the pixel's reflectance is the cover-weighted sum of the materials' reflectances. Methane multiplies that sum by its transmittance:

$$
\vect{y}_n = (\gmat{\Phi} \vect{f}_n) \odot \exp(-\alpha_n \vect{a}) + \gvect{\varepsilon}_n
$$

**Where**

| Symbol | Meaning | Space | Unit |
|---|---|---|---|
| $\gmat{\Phi}$ | one reflectance spectrum per class, as columns | $\mathbb{R}^{N_{\mathcal{S}_y} \times D_f}$ | — |
| $\vect{f}_n$ | cover fractions, non-negative, summing to one | $\mathbb{R}^{D_f}$ | — |
| $\alpha_n$ | methane enhancement above background | $\mathbb{R}$ | ppm·m |
| $\vect{a}$ | unit absorption, two-way path folded in | $\mathbb{R}^{N_{\mathcal{S}_y}}$ | (ppm·m)⁻¹ |
| $\gvect{\varepsilon}_n$ | noise and everything the model leaves out | $\mathbb{R}^{N_{\mathcal{S}_y}}$ | — |
:::

:::{caution} Watch out

The surface features and the gas share channels, so a wrong surface model does not just add noise: it adds a bias with the gas's shape. That is why carbonate-rich and dry-vegetation scenes produce false plumes in matched-filter maps (Ayasse et al. 2018 study this with a synthetic AVIRIS-NG scene).
:::

:::{note} Running example · the scene

Our pixel is 55 % soil with a variable carbonate feature, 30 % NPV and 15 % PV. A 1 500 ppm·m plume takes 3.2 % off the reflectance at the strongest methane channel; the carbonate depth varies by more than that across the soil library.
:::

(radtrax-automcu-algorithm)=
## 2 · The unmixing algorithm, with methane as a column

Fix one endmember matrix for now. The question is then a small inverse problem per pixel: four unknowns (three fractions and $\alpha_n$), 48 channels. Write it the long way so that every shortcut is visible.

::::{admonition} Model · Unmixing with a gas column is sum-to-one least squares under five assumptions
:class: tip

**1 · Joint**

The observed spectrum and the unknown state, with the endmembers and noise level fixed:

$$
p(\vect{y}_n, \vect{x}_n; \gmat{\Phi}, \sigma_\varepsilon) = p(\vect{x}_n) p(\vect{y}_n \mid \vect{x}_n; \gmat{\Phi}, \sigma_\varepsilon)
$$

**2 · Factorisation** *(uses [A1](#radtrax-automcu-a1))*

Channels are independent given the state, so the likelihood is a product over channels:

$$
p(\vect{y}_n \mid \vect{x}_n; \gmat{\Phi}, \sigma_\varepsilon) = \prod_{c=1}^{N_{\mathcal{S}_y}} p(y_{n,c} \mid \vect{x}_n; \gmat{\Phi}, \sigma_\varepsilon)
$$

**3 · Objective**

$$
\mathcal{J}(\vect{x}_n) = -\log p(\vect{y}_n \mid \vect{x}_n; \gmat{\Phi}, \sigma_\varepsilon) - \log p(\vect{x}_n)
$$

$$
\hat{\vect{x}}_n = \mathrm{argmin}_{\vect{x}_n} \mathcal{J}(\vect{x}_n)
$$

**4 · Assumptions**

:::{prf:assumption} A1 · Independent white noise
:label: radtrax-automcu-a1

$$
p(y_{n,c} \mid \vect{x}_n; \gmat{\Phi}, \sigma_\varepsilon) = \mathcal{N}(y_{n,c}; [h(\vect{x}_n)]_c, \sigma_\varepsilon^2)
$$

$$
h(\vect{x}_n) = (\gmat{\Phi} \vect{f}_n) \odot \exp(-\alpha_n \vect{a})
$$

*Breaks when atmospheric-correction residuals and unmodelled materials correlate across channels; a full $\gmat{\Sigma}_\varepsilon$ fixes it, and is what the matched filter uses.*
:::

:::{prf:assumption} A2 · Linear mixing
:label: radtrax-automcu-a2

Materials sit side by side and do not scatter light into each other. (Breaks inside canopies and for intimate soil mixtures; nonlinear (bilinear, Hapke) mixing fixes it at a cost.)
:::

:::{prf:assumption} A3 · Optically thin
:label: radtrax-automcu-a3

Linearise $h$ in $\alpha_n$ at zero:

$$
h(\vect{x}_n) \approx \gmat{\Phi} \vect{f}_n + \alpha_n \vect{J}_h
$$

$$
\vect{J}_h = -\vect{y}_n \odot \vect{a}
$$

*Uses the pixel's own spectrum in place of $\gmat{\Phi} \vect{f}_n$, which is exact to first order. Breaks for strong plumes (C10).*
:::

:::{prf:assumption} A4 · Flat prior on the simplex's plane
:label: radtrax-automcu-a4

$$
p(\vect{x}_n) \propto \mathbf{1}[\vect{g}^\top \vect{x}_n = 1]
$$

*Sum to one, but negative fractions and negative $\alpha_n$ are allowed. Breaks when shade lowers the brightness; tying (§3) is the fix AutoMCU uses.*
:::

:::{prf:assumption} A5 · Known endmembers
:label: radtrax-automcu-a5

$\gmat{\Phi}$ is fixed. (Breaks always, in practice: no two soil patches have the same spectrum. §4 is about this assumption.)
:::

**5 · Result** *(uses [A1](#radtrax-automcu-a1), [A2](#radtrax-automcu-a2), [A3](#radtrax-automcu-a3), [A4](#radtrax-automcu-a4))*

With $\mat{H} = [\gmat{\Phi}, \vect{J}_h]$ the cost is a quadratic on a plane:

$$
\mathcal{J}(\vect{x}_n) = \frac{1}{2 \sigma_\varepsilon^2} \Vert \vect{y}_n - \mat{H} \vect{x}_n \Vert_2^2
$$

subject to $\vect{g}^\top \vect{x}_n = 1$. One Lagrange multiplier gives the closed form: solve without the constraint, then move along $\gmat{\Lambda}^{-1} \vect{g}$ until the fractions sum to one. These are lines 2–4 of box 3, with $\mat{P}$ applied once §3 adds tying.

$$
\gmat{\Lambda} = \sigma_\varepsilon^{-2} \mat{H}^\top \mat{H}
$$

$$
\hat{\vect{x}}_n = \hat{\vect{x}}_\text{u} - \gmat{\Lambda}^{-1} \vect{g} \frac{\vect{g}^\top \hat{\vect{x}}_\text{u} - 1}{\vect{g}^\top \gmat{\Lambda}^{-1} \vect{g}}
$$

Under A1 and a fixed $\gmat{\Phi}$, $\gmat{\Lambda}^{-1}$ projected onto the constraint plane is the posterior covariance of the state; its last diagonal entry is the noise-only variance of $\hat{\alpha}_n$.

**Where**

| Symbol | Meaning | Space | Unit |
|---|---|---|---|
| $\vect{x}_n$ | state: fractions then enhancement | $\mathbb{R}^{D_x}$ | —, ppm·m |
| $h$ | forward model, state to reflectance | $\mathbb{R}^{D_x} \to \mathbb{R}^{N_{\mathcal{S}_y}}$ | — |
| $\mat{H}$ | its linearisation: endmembers plus the gas Jacobian | $\mathbb{R}^{N_{\mathcal{S}_y} \times D_x}$ | —, (ppm·m)⁻¹ |
| $\vect{g}$ | selects the fractions for the sum-to-one constraint | $\mathbb{R}^{D_x}$ | — |
| $\hat{\vect{x}}_\text{u}$ | unconstrained least-squares solution | $\mathbb{R}^{D_x}$ | —, ppm·m |
| $\gmat{\Lambda}$ | precision of the unconstrained estimate | $\mathbb{R}^{D_x \times D_x}$ | mixed |
::::

**Use · `unmix_one_draw`** · L2A → L2 · once per pixel per draw

$$
\mat{H}^{(e)} = [\mat{P} \gmat{\Phi}^{(e)}, \mat{P} \vect{J}_h] \tag{1}
$$

$$
\gmat{\Lambda}^{(e)} = \sigma_\varepsilon^{-2} \mat{H}^{(e)\top} \mat{H}^{(e)} \tag{2}
$$

$$
\hat{\vect{x}}_\text{u}^{(e)} = \sigma_\varepsilon^{-2} (\gmat{\Lambda}^{(e)})^{-1} \mat{H}^{(e)\top} \tilde{\vect{y}}_n \tag{3}
$$

$$
\hat{\vect{x}}^{(e)} = \hat{\vect{x}}_\text{u}^{(e)} - (\gmat{\Lambda}^{(e)})^{-1} \vect{g} \frac{\vect{g}^\top \hat{\vect{x}}_\text{u}^{(e)} - 1}{\vect{g}^\top (\gmat{\Lambda}^{(e)})^{-1} \vect{g}} \tag{4}
$$

$$
\mathcal{J}^{(e)} = \frac{1}{2 \sigma_\varepsilon^2} \Vert \tilde{\vect{y}}_n - \mat{H}^{(e)} \hat{\vect{x}}^{(e)} \Vert_2^2 \tag{5}
$$

| Role | Symbol | Name | Shape | Unit | Note |
|---|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\tilde{\vect{y}}_n}$ | tied reflectance | `(band,)` | — | box 1, eq. 3 |
|  | $\rIn{\vect{J}_h}$ | gas Jacobian | `(band,)` | (ppm·m)⁻¹ | box 1, eq. 4 |
|  | $\rIn{\gmat{\Phi}^{(e)}}$ | endmembers | `(band, end)` | — | box 2; a single fixed $\gmat{\Phi}$ for classic unmixing |
| <span class="gs-role gs-role-par">Parameter</span> | $\rPar{\sigma_\varepsilon}$ | noise level | `()` | — | scales $\mathcal{J}$; matters only once draws are weighted |
| <span class="gs-role gs-role-con">Constant</span> | $\rCon{\mat{P}}$ | tie operator | `(band, band)` | — | box 1, eq. 2 |
|  | $\rCon{\vect{g}}$ | sum selector | `(state,)` | — | $(1, 1, 1, 0)$ |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{\mat{H}^{(e)}}$ | tied observation map | `(band, state)` | —, (ppm·m)⁻¹ | eq. 1 |
|  | $\rEst{\gmat{\Lambda}^{(e)}}$ | precision | `(state, state)` | mixed | eq. 2 |
|  | $\rEst{\hat{\vect{x}}_\text{u}^{(e)}}$ | unconstrained solution | `(state,)` | —, ppm·m | eq. 3 |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\hat{\vect{x}}^{(e)} = (\hat{\vect{f}}^{(e)}, \hat{\alpha}^{(e)})}$ |  | `(state,)` | —, ppm·m | eq. 4; fractions sum to one exactly |
|  | $\rOut{\mathcal{J}^{(e)}}$ | misfit | `()` | — | eq. 5; AutoMCU computes it but does not use it |

Nothing trained inside. Swappable: a full $\gmat{\Sigma}_\varepsilon$ for $\sigma_\varepsilon^2 \mat{I}$ (A1), non-negativity as well as sum-to-one (needs an iterative solver), log-reflectance for A3.

:::{admonition} Units check · Does the gas column return ppm·m?
:class: note

| Expression | Check |
|---|---|
| $\alpha_n \vect{a}$ at the peak | $\mathrm{ppm\ m} \cdot (\mathrm{ppm\ m})^{-1} = 1$ → $1500 \cdot 2.15 \times 10^{-5} = 0.032$ |
| $1 - \exp(-\alpha_n a_c)$ | dimensionless → 3.2 % depth |
| $\vect{J}_h = -\vect{y}_n \odot \vect{a}$ | $1 \cdot (\mathrm{ppm\ m})^{-1} = (\mathrm{ppm\ m})^{-1}$ |
| $\alpha_n \vect{J}_h$, the gas term in $\mat{H} \vect{x}_n$ | $\mathrm{ppm\ m} \cdot (\mathrm{ppm\ m})^{-1} = 1$, same as $\gmat{\Phi} \vect{f}_n$ |
| $[\gmat{\Lambda}^{-1}]_{\alpha\alpha}$ | $\sigma_\varepsilon^2 / (\vect{J}_h^\top \vect{J}_h) \sim 1 / (\mathrm{ppm\ m})^{-2} = (\mathrm{ppm\ m})^2$ |
| $\hat{\alpha}_n$ | ✓ ppm·m; reflectance is dimensionless, so nothing else has to cancel |
:::

The general forward model is Beer–Lambert on a mixed surface, nonlinear in $\alpha_n$: $\vect{y}_n = (\gmat{\Phi} \vect{f}_n) \odot \exp(-\alpha_n \vect{a}) + \gvect{\varepsilon}_n$.

::::{tab-set}

:::{tab-item} Optically thin instance

$$
\vect{y}_n \approx \gmat{\Phi} \vect{f}_n + \alpha_n \vect{J}_h
$$

Linear in the whole state, so one constrained solve per draw. Fine below a few percent absorption depth; our pixel is at 3.2 %.
:::

:::{tab-item} General instance

$$
\log \vect{y}_n = \log(\gmat{\Phi} \vect{f}_n) - \alpha_n \vect{a}
$$

Exact in $\alpha_n$ but now nonlinear in $\vect{f}_n$. Iterate: fix $\alpha_n$, unmix $\vect{y}_n \odot \exp(\alpha_n \vect{a})$, refit $\alpha_n$ in log space. Two or three passes for strong plumes.
:::
::::

:::{note} Running example · leave the gas column out

Unmix our plume pixel with surface endmembers only (AutoMCU as published, $N_{\mathcal{E}} = 50$): the fractions come back as PV 0.28, NPV 0.19, soil 0.52 against a truth of 0.15, 0.30, 0.55. The methane absorption has been spent on moving 0.13 of cover from NPV to PV. Add the gas column and they return to 0.20, 0.33, 0.48, within one spread of the truth.
:::

### 3 · Tying: subtract one channel from all

:::{prf:definition} A tied spectrum keeps the shape and drops the level

Asner and Lobell found that the SWIR2 shapes of green leaves, dry litter and soil stay distinct across sites, while their brightness does not (shade, moisture, grain size). They subtract the value at one channel from every channel. As a linear map:

$$
\mat{P} = \mat{I} - \vect{1} \vect{e}_{c_0}^\top
$$

$$
\tilde{\vect{y}}_n = \mat{P} \vect{y}_n
$$

Because $\mat{P}$ is linear, it passes through the mixing model unchanged: $\mat{P} \vect{y}_n = \mat{P} \gmat{\Phi} \vect{f}_n + \alpha_n \mat{P} \vect{J}_h$. Tied channel $c_0$ becomes zero in every column, so it carries no information; with sum-to-one it removes one degree of freedom that shade would otherwise use. It plays the role that mag1c's albedo correction plays for the matched filter.

**Where**

| Symbol | Meaning | Space | Unit |
|---|---|---|---|
| $\vect{e}_{c_0}$ | unit vector picking channel $c_0$ | $\mathbb{R}^{N_{\mathcal{S}_y}}$ | — |
| $\vect{1}$ | vector of ones | $\mathbb{R}^{N_{\mathcal{S}_y}}$ | — |
:::

:::{caution} Watch out

$\mat{P} \vect{J}_h = \vect{J}_h - J_{h,c_0} \vect{1}$: if the tie channel absorbs methane, part of the gas signal is subtracted from every channel and $\hat{\alpha}$ comes back biased low. Asner tied at 2.03 µm, where methane is negligible; our window ties at 2.10 µm, where our $a_{c_0} = 0$ by construction. Check this against the real absorption cross-section before reusing any tie point.
:::

(radtrax-automcu-automcu)=
## 4 · AutoMCU: Monte Carlo over endmember libraries

Assumption A5 is the one that fails first. AutoMCU's answer, developed by Gregory Asner's group for semi-arid rangelands, is not to choose an endmember matrix at all.

**History.** The method first appeared as AutoSWIR (Asner & Lobell 2000, *Remote Sensing of Environment*), unmixing green vegetation (PV), litter (NPV) and bare soil from AVIRIS in the SWIR2 region. Its library was large: about 98 000 field spectra from 17 sites across the Americas, covering more than 450 species. Comparing spectral regions, only SWIR2 kept all three classes both consistent within a class and distinct between classes; the visible and near infrared separated green canopy well but confused litter with soil. Tied spectra beat first derivatives, which amplified detector noise. Asner and Heidebrecht then generalised the code to any wavelength set as AutoMCU and compared AVIRIS with simulated Landsat, MODIS and ASTER over semi-arid shrubland and grassland. AutoMCU later became the unmixing core of CLASlite, Carnegie's tool for mapping tropical forest disturbance from Landsat.

Their shrubland comparison makes the case for tying, and for SWIR2, in one table (fractions from AVIRIS; spread across draws in parentheses where reported):

| Configuration | PV | NPV | Soil |
|---|---|---|---|
| Field measurement | 0.181 | 0.010 | 0.820 |
| VNIR, 0.4–1.3 µm | 0.006 | 0.147 | 0.953 |
| SWIR2, not tied | −0.531 | 0.162 | 1.081 |
| SWIR2, tied at 2.03 µm | 0.148 (0.062) | 0.013 (0.034) | 0.839 (0.050) |

Untied SWIR2 gives a negative green fraction; tied SWIR2 lands within a spread of the field values.

::::{admonition} Model · AutoMCU averages point estimates over a prior on endmembers
:class: tip

**1 · Joint**

Promote $\gmat{\Phi}$ from fixed to random. Everything now in play:

$$
p(\tilde{\vect{y}}_n, \vect{x}_n, \gmat{\Phi}; \sigma_\varepsilon) = p(\gmat{\Phi}) p(\vect{x}_n) p(\tilde{\vect{y}}_n \mid \vect{x}_n, \gmat{\Phi}; \sigma_\varepsilon)
$$

**2 · Factorisation** *(uses [A6](#radtrax-automcu-a6))*

Classes are drawn independently, each uniformly from its library:

$$
p(\gmat{\Phi}) = \prod_{d=1}^{D_f} \frac{1}{N_{\mathcal{B}_d}} \sum_{i=1}^{N_{\mathcal{B}_d}} \delta(\gvect{\phi}_d - \vect{b}_{d,i})
$$

**3 · Objective**

What we want is the posterior of the state with the endmembers integrated out:

$$
p(\vect{x}_n \mid \tilde{\vect{y}}_n) = \mathbb{E}_{p(\gmat{\Phi} \mid \tilde{\vect{y}}_n)}[p(\vect{x}_n \mid \tilde{\vect{y}}_n, \gmat{\Phi})]
$$

The weights inside that expectation come from Bayes: $p(\gmat{\Phi} \mid \tilde{\vect{y}}_n) \propto p(\gmat{\Phi}) p(\tilde{\vect{y}}_n \mid \gmat{\Phi})$. Endmember sets that explain the pixel badly should count less.

**4 · Assumptions** *(uses [A1](#radtrax-automcu-a1), [A2](#radtrax-automcu-a2), [A3](#radtrax-automcu-a3), [A4](#radtrax-automcu-a4))*

:::{prf:assumption} A6 · Library prior
:label: radtrax-automcu-a6

Each class is one of its library spectra, all equally likely, independent across classes. (Breaks when the library misses a material present in the scene (a white caliche crust, a tank roof); no weighting can recover a spectrum that was never drawn.)
:::

:::{prf:assumption} A7 · Prior averaging
:label: radtrax-automcu-a7

Replace the posterior over endmembers by the prior, and the posterior over the state by its mode:

$$
p(\gmat{\Phi} \mid \tilde{\vect{y}}_n) \approx p(\gmat{\Phi})
$$

$$
p(\vect{x}_n \mid \tilde{\vect{y}}_n, \gmat{\Phi}) \approx \delta(\vect{x}_n - \hat{\vect{x}}_n(\gmat{\Phi}))
$$

*This is AutoMCU's choice. It treats a draw that fits to the noise level and a draw that misses by ten times as equally credible. Weighting by $\exp(-\mathcal{J}^{(e)})$ fixes it (box 4, eq. 1); keeping only the best draw is MESMA's answer.*
:::

**5 · Result** *(uses [A1](#radtrax-automcu-a1), [A2](#radtrax-automcu-a2), [A3](#radtrax-automcu-a3), [A4](#radtrax-automcu-a4))*

Draw $\gmat{\Phi}^{(e)}$ from the prior, solve each with the closed form of §2, then summarise:

$$
\bar{\vect{x}}_n = \frac{1}{N_{\mathcal{E}}} \sum_{e \in \mathcal{E}} \hat{\vect{x}}^{(e)}
$$

$$
\hat{\gmat{\Sigma}}_{x,n} = \frac{1}{N_{\mathcal{E}}} \sum_{e \in \mathcal{E}} (\hat{\vect{x}}^{(e)} - \bar{\vect{x}}_n)(\hat{\vect{x}}^{(e)} - \bar{\vect{x}}_n)^\top
$$

Asner and Lobell found that the per-pixel fractions were roughly normal across draws and stabilised after about 30 draws; they used 50. Dropping A7 gives box 4: the same sums with weights $w^{(e)}$ in place of $1 / N_{\mathcal{E}}$. Either way, the law of total variance says what the spread measures:

$$
\mathbb{V}[\vect{x}_n \mid \tilde{\vect{y}}_n] = \mathbb{E}_{\gmat{\Phi}}[\mathbb{V}[\vect{x}_n \mid \tilde{\vect{y}}_n, \gmat{\Phi}]] + \mathbb{V}_{\gmat{\Phi}}[\mathbb{E}[\vect{x}_n \mid \tilde{\vect{y}}_n, \gmat{\Phi}]]
$$

$\hat{\gmat{\Sigma}}_{x,n}$ estimates only the second term, the endmember-variability part. The first, the noise part $\gmat{\Lambda}^{-1}$ from each solve, is dropped. For land cover with SNR in the hundreds that is fine; for a 3 % gas feature it may not be.

**Where**

| Symbol | Meaning | Space | Unit |
|---|---|---|---|
| $p(\gmat{\Phi})$ | library prior, a product of uniform discrete distributions | over $\mathbb{R}^{N_{\mathcal{S}_y} \times D_f}$ | — |
| $\delta$ | point mass | — | — |
| $\hat{\vect{x}}_n(\gmat{\Phi})$ | the §2 estimate for a given endmember set | $\mathbb{R}^{D_x}$ | —, ppm·m |
| $\bar{\vect{x}}_n$ | average over draws: AutoMCU's reported fractions | $\mathbb{R}^{D_x}$ | —, ppm·m |
| $\hat{\gmat{\Sigma}}_{x,n}$ | spread over draws: AutoMCU's reported uncertainty | $\mathbb{R}^{D_x \times D_x}$ | mixed |
::::

:::{figure} ../../images/radtrax-automcu/fig-2.svg
:label: radtrax-automcu-fig-2
:alt: Distribution of methane enhancement across Monte Carlo draws, unweighted versus likelihood weighted

Our plume pixel, $N_{\mathcal{E}} = 2000$ draws, gas column included. Grey: each draw's $\hat{\alpha}^{(e)}$, counted equally (AutoMCU). Teal: the same draws weighted by $\exp(-\mathcal{J}^{(e)})$. Draws whose soil spectrum has a deep carbonate feature explain the methane dip as soil and push $\hat{\alpha}^{(e)}$ around; they also fit worse, so weighting removes them.
:::

**Train · `build_bundles`** · offline · once per region

$$
\mathcal{B}_d = \{\vect{b}_{d,i} : \text{label}_i = d\} \tag{1}
$$

| Role | Symbol | Name | Shape | Unit | Note |
|---|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> |  | labelled field or image spectra | `(spectrum, band_full)` | — | spectroradiometer canopy, litter and soil measurements, or pure image pixels; resampled to the sensor's channels |
| <span class="gs-role gs-role-par">Parameter</span> | $\rPar{\mathcal{B}_1, \ldots, \mathcal{B}_{D_f}}$ |  | `(lib, band) each` | — | one library per class; their spread is the prior on $\gmat{\Phi}$ |

The only learned object in the method. For gas work, add the scene's own confusers (carbonate soils, roofs, tailings) or the library will not contain the spectra that cause false plumes.

**Use · `automcu`** · L2A → L2 · once per pixel

$$
w^{(e)} = \exp(-\mathcal{J}^{(e)}) / \sum_{e' \in \mathcal{E}} \exp(-\mathcal{J}^{(e')}) \tag{1}
$$

$$
\bar{\vect{x}}_n = \sum_{e \in \mathcal{E}} w^{(e)} \hat{\vect{x}}^{(e)} \tag{2}
$$

$$
\hat{\gmat{\Sigma}}_{x,n} = \sum_{e \in \mathcal{E}} w^{(e)} (\hat{\vect{x}}^{(e)} - \bar{\vect{x}}_n)(\hat{\vect{x}}^{(e)} - \bar{\vect{x}}_n)^\top \tag{3}
$$

$$
N_\text{eff} = 1 / \sum_{e \in \mathcal{E}} (w^{(e)})^2 \tag{4}
$$

| Role | Symbol | Name | Shape | Unit | Note |
|---|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\tilde{\vect{y}}_n}$, $\rIn{\vect{J}_h}$ |  | `(band,), (band,)` | —, (ppm·m)⁻¹ | box 1 |
| <span class="gs-role gs-role-par">Parameter</span> | $\rPar{\mathcal{B}_d}$ | libraries | `(lib, band) each` | — | from `build_bundles` |
|  | $\rPar{N_{\mathcal{E}}}$, $\rPar{\sigma_\varepsilon}$ |  | `(), ()` | —, — | draws per pixel; noise level for the weights |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{\gmat{\Phi}^{(e)}}$, $\rEst{\hat{\vect{x}}^{(e)}}$, $\rEst{\mathcal{J}^{(e)}}$ |  | `(draw, …)` | —, ppm·m | box 2, then `unmix_one_draw` per draw |
|  | $\rEst{w^{(e)}}$ |  | `(draw,)` | — | eq. 1; $1/N_{\mathcal{E}}$ in the published method |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\bar{\vect{x}}_n = (\bar{\vect{f}}_n, \bar{\alpha}_n)}$ |  | `(state,)` | —, ppm·m | eq. 2 |
|  | $\rOut{\hat{\gmat{\Sigma}}_{x,n}}$ |  | `(state, state)` | mixed | eq. 3; the endmember part of the variance only |
|  | $\rOut{N_\text{eff}}$ |  | `()` | — | eq. 4; how many draws the weighted answer really rests on |

Embarrassingly parallel over pixels and draws, which is why it shipped in CLASlite. Swappable: weighting rule (uniform, likelihood, best-only), the library, the solver.

```{code-block} python
# Shapes: N_𝒮 = 48 channels (band); D_f = 3 classes (end); D_x = 4 state (state);
#         N_ℬ_d spectra in library d (lib); N_ℰ draws (draw)
# Units:  [ρ] = reflectance (dimensionless); [α] = ppm·m

# user
def unmix_one_draw(
    tied_obs: Float[Array, "band"],             # [ρ]
    jacobian: Float[Array, "band"],             # [α]⁻¹
    endmembers: Float[Array, "band end"],       # [ρ]
    tie: Float[Array, "band1 band2"],           # —
    noise_std: float,                           # [ρ]
) -> tuple[Float[Array, "state"], Float[Array, ""]]:
    sum_selector = jnp.array([1.0, 1.0, 1.0, 0.0])          # → (D_x,)
    # not pinned (einx)
    # P Φ⁽ᵉ⁾
    tied_end = einx.dot("b1 b2, b2 end -> b1 end", tie, endmembers)   # → (N_𝒮, D_f)  [ρ]
    # P J_h
    tied_jac = einx.dot("b1 b2, b2 -> b1", tie, jacobian)            # → (N_𝒮,)  [α]⁻¹
    # H⁽ᵉ⁾ = [P Φ⁽ᵉ⁾, P J_h]
    design = einx.rearrange(                                          # → (N_𝒮, D_x)
        "band end, band -> band (end + 1)", tied_end, tied_jac
    )
    # Λ⁽ᵉ⁾ = σ_ε⁻² H⁽ᵉ⁾ᵀ H⁽ᵉ⁾
    precision = einx.dot("band s1, band s2 -> s1 s2", design, design)  # → (D_x, D_x)
    precision = precision / noise_std**2
    operator = lx.MatrixLinearOperator(precision, lx.positive_semidefinite_tag)
    # σ_ε⁻² H⁽ᵉ⁾ᵀ ỹ_n
    rhs = einx.dot("band s, band -> s", design, tied_obs) / noise_std**2  # → (D_x,)
    # not pinned (lineax)
    # x̂_u = Λ⁻¹ σ_ε⁻² Hᵀ ỹ_n
    unconstrained = lx.linear_solve(operator, rhs).value              # → (D_x,)  [ρ], [α]
    # Λ⁻¹ g
    direction = lx.linear_solve(operator, sum_selector).value         # → (D_x,)
    # x̂⁽ᵉ⁾ = x̂_u − Λ⁻¹g (gᵀx̂_u − 1) / (gᵀΛ⁻¹g)
    excess = einx.dot("s, s ->", sum_selector, unconstrained) - 1.0   # → ()
    curvature = einx.dot("s, s ->", sum_selector, direction)         # → ()
    state = unconstrained - direction * excess / curvature            # → (D_x,)  [ρ], [α]
    # 𝒥⁽ᵉ⁾ = ‖ỹ_n − H⁽ᵉ⁾ x̂⁽ᵉ⁾‖² / (2σ_ε²)
    residual = tied_obs - einx.dot("band s, s -> band", design, state)  # → (N_𝒮,)  [ρ]
    cost = einx.dot("band, band ->", residual, residual) / (2 * noise_std**2)  # → ()
    return state, cost

# user
def automcu(
    key: PRNGKeyArray,
    tied_obs: Float[Array, "band"],             # [ρ]
    jacobian: Float[Array, "band"],             # [α]⁻¹
    libraries: tuple[Float[Array, "lib band"], ...],   # [ρ], one per class
    tie: Float[Array, "band1 band2"],
    noise_std: float,
    n_draws: int = 50,
    weighted: bool = True,
) -> tuple[Float[Array, "state"], Float[Array, "state state"], Float[Array, ""]]:
    # not pinned (jax)
    keys = jax.random.split(key, len(libraries))
    # i_d⁽ᵉ⁾ ~ Uniform{1, …, N_ℬ_d};  φ_d⁽ᵉ⁾ = b_{d, i_d⁽ᵉ⁾}
    columns = [
        lib[jax.random.randint(k, (n_draws,), 0, lib.shape[0])]       # → (N_ℰ, N_𝒮)
        for k, lib in zip(keys, libraries)
    ]
    # Φ⁽ᵉ⁾ = [φ_1⁽ᵉ⁾, …, φ_D_f⁽ᵉ⁾]
    endmembers = jnp.stack(columns, axis=-1)                           # → (N_ℰ, N_𝒮, D_f)
    # not pinned (jax)
    states, costs = jax.vmap(                                          # → (N_ℰ, D_x), (N_ℰ,)
        unmix_one_draw, in_axes=(None, None, 0, None, None)
    )(tied_obs, jacobian, endmembers, tie, noise_std)
    # w⁽ᵉ⁾ = exp(−𝒥⁽ᵉ⁾) / ∑ exp(−𝒥⁽ᵉ'⁾), or 1/N_ℰ for AutoMCU as published
    weights = jax.nn.softmax(-costs) if weighted else jnp.full(n_draws, 1 / n_draws)  # → (N_ℰ,)
    # x̄_n = ∑ w⁽ᵉ⁾ x̂⁽ᵉ⁾
    mean = einx.dot("draw, draw s -> s", weights, states)              # → (D_x,)  [ρ], [α]
    anomaly = states - mean                                            # → (N_ℰ, D_x)
    # Σ̂_x = ∑ w⁽ᵉ⁾ (x̂⁽ᵉ⁾ − x̄)(x̂⁽ᵉ⁾ − x̄)ᵀ
    cov = einx.dot("draw, draw s1, draw s2 -> s1 s2", weights, anomaly, anomaly)  # → (D_x, D_x)
    # N_eff = 1 / ∑ (w⁽ᵉ⁾)²
    n_eff = 1.0 / einx.dot("draw, draw ->", weights, weights)          # → ()
    return mean, cov, n_eff
```

```{code-block} text
  L2A   y_full     (band_full,)        —
         │  window 𝒮_win, tie at c₀        u: SZA, VZA → a
         ▼
        ỹ_n, J_h   (band,), (band,)     —, (ppm·m)⁻¹
         │  draw i_d⁽ᵉ⁾ from ℬ_d           θ: ℬ_d, N_ℰ
         ▼
        Φ⁽ᵉ⁾       (draw, band, end)    —
         │  H⁽ᵉ⁾ = [PΦ⁽ᵉ⁾, PJ_h], solve with gᵀx = 1
         ▼
        x̂⁽ᵉ⁾, 𝒥⁽ᵉ⁾  (draw, state), (draw,)  —, ppm·m
         │  w⁽ᵉ⁾ ∝ exp(−𝒥⁽ᵉ⁾)                θ: σ_ε
         ▼
  L2    x̄_n, Σ̂_x   (state,), (state, state)   —, ppm·m
```

:::{caution} Watch out

Likelihood weights collapse fast: with 50 draws our plume pixel had $N_\text{eff} = 1.9$, so the weighted spread of 238 ppm·m rests on two draws and is not trustworthy. At 2 000 draws $N_\text{eff}$ reached 60. Report $N_\text{eff}$ next to every weighted estimate, and raise $N_{\mathcal{E}}$ (or temper the weights) until it is in the tens.
:::

:::{note} Running example · one plume pixel, gas column included

Unweighted, as published: $\bar{\alpha} = 4100$ ppm·m, spread 1 490 ppm·m, true 1 500. Weighted: $\bar{\alpha} = 1790$ ppm·m, spread 310 ppm·m, $N_\text{eff} = 60$. The no-plume twin of the same pixel gives 1 830 ± 1 950 unweighted, a false positive, and −460 ± 370 weighted, within 1.3 spreads of zero.
:::

(radtrax-automcu-critique)=
## 5 · What carries over to methane, and what does not

AutoMCU was built to map cover, where an error of a few hundredths in a fraction is acceptable and the signal fills the whole window. Methane is a 3 % dip in a few channels. Five things follow, and the synthetic test bears each out.

1. **The window is shared.** SWIR2 was chosen because the materials differ most there, and methane absorbs there. That is good for joint retrieval, since the surface model is fitted where it matters, and bad for separate retrieval: unmixing without a gas column moved 0.13 of cover on our pixel.
2. **The average should be weighted.** Uniform weights average over the prior, so a library with one deep-carbonate soil per five will push every pixel's $\hat{\alpha}$ around regardless of the pixel. Over 100 synthetic plume pixels the unweighted mean was nearly unbiased (1 546 ppm·m) but the per-pixel error was 1 395 ppm·m RMS; weighting cut it to 483 ppm·m at a small low bias (mean 1 365).
3. **The reported spread is half the variance.** Between-draw spread ignores the noise term $\gmat{\Lambda}^{-1}$. Add the two (law of total variance) before thresholding a plume mask.
4. **White noise is the wrong noise.** A1 throws away what the matched filter keeps: correlated residuals across channels. The spread of the draws, $\gmat{\Phi}^{(e)} \bar{\vect{f}}_n$, is itself a sample of surface variability, so its covariance is a structured $\gmat{\Sigma}_y$ built from named materials. Plugging that into the matched filter is the natural bridge between the first and last families of the tour.
5. **The library is the model.** Every false plume this method can avoid is a spectrum that is in the library. For gas work the library should be built around the confusers, not around ecology.

| Step | Quantity | Value | Unit |
|---|---|---|---|
| truth | $\vect{f}$, $\alpha$ | 0.15, 0.30, 0.55; 1 500 | —; ppm·m |
| 1 | peak absorption depth | 3.2 | % |
| 3, no gas column | $\bar{\vect{f}}$, $N_{\mathcal{E}} = 50$ | 0.28, 0.19, 0.52 | — |
| 3, gas column | $\bar{\vect{f}}$, $N_{\mathcal{E}} = 50$ | 0.20, 0.33, 0.48 | — |
| 4, uniform $w$ | $\bar{\alpha} \pm$ spread, $N_{\mathcal{E}} = 2000$ | 4 100 ± 1 490 | ppm·m |
| 4, likelihood $w$ | $\bar{\alpha} \pm$ spread, $N_\text{eff} = 60$ | 1 790 ± 310 | ppm·m |
| 4, no plume, uniform | $\bar{\alpha} \pm$ spread | 1 830 ± 1 950 | ppm·m |
| 4, no plume, likelihood | $\bar{\alpha} \pm$ spread | −460 ± 370 | ppm·m |
| 100 pixels, uniform | mean, RMSE of $\bar{\alpha}$ | 1 546, 1 395 | ppm·m |
| 100 pixels, likelihood | mean, RMSE of $\bar{\alpha}$ | 1 365, 483 | ppm·m |
| 100 pixels, best draw only | mean, RMSE of $\bar{\alpha}$ | 1 314, 519 | ppm·m |
| mass | $\kappa \bar{\alpha} w_n$, weighted | 4.4 ± 0.8 | kg |

:::{admonition} Units check · From the weighted estimate to kilograms
:class: note

| Expression | Check |
|---|---|
| $\kappa \bar{\alpha}_n w_n$ | $\mathrm{kg\ m^{-2}\ (ppm\ m)^{-1}} \cdot \mathrm{ppm\ m} \cdot \mathrm{m^2} = \mathrm{kg}$ |
| $6.77 \times 10^{-7} \cdot 1790 \cdot 3600$ | → 4.36 kg (truth 3.66 kg) |
| spread $6.77 \times 10^{-7} \cdot 310 \cdot 3600$ | ✓ ± 0.76 kg |
:::

| Next | What it adds |
|---|---|
| Endmember covariance in the matched filter | $\gmat{\Sigma}_y$ from the draws instead of the scene; tests point 4 |
| Log-space iteration | removes A3 for strong plumes (C10, general instance) |
| Real libraries | EMIT image endmembers over known carbonate and caliche surfaces, to replace the synthetic ones here |

---

**Sources.** Asner, G. P. and Lobell, D. B. (2000), A biogeophysical approach for automated SWIR unmixing of soils and vegetation, *Remote Sensing of Environment* 74, 99–112; AVIRIS workshop version: [AutoSWIR](https://aviris.jpl.nasa.gov/proceedings/workshops/00_docs/Asner_3_web.pdf). Asner, G. P. and Heidebrecht, K. B. (2002), Spectral unmixing of vegetation, soil and dry carbon cover in arid regions: comparing multispectral and hyperspectral observations, *International Journal of Remote Sensing* 23(19); workshop version with the table above: [AVIRIS 2001](https://avng.jpl.nasa.gov/pub/docs/workshops/01_docs/2001asner_heide_web.pdf). Foote, M. D. et al. (2020), Fast and accurate retrieval of methane concentration from imaging spectrometer data using sparsity prior, *IEEE TGRS*, [arXiv:2003.02978](https://arxiv.org/abs/2003.02978v1). Thorpe, A. K., Frankenberg, C. and Roberts, D. A. (2014), [AMT 7, 491](https://www.atmos-meas-tech.net/7/491/2014/). Cited from memory, not re-checked for this page: Funk et al. 2001 (cluster-tuned matched filter); Harsanyi & Chang 1994 (OSP); Roberts et al. 1998 (MESMA); Bateson et al. 2000 (endmember bundles); Thompson et al. 2015 (real-time matched filter); Thompson et al. 2018 (optimal estimation surface prior); Ayasse et al. 2018 (surface effects on AVIRIS-NG methane retrievals); Asner et al. 2009 (CLASlite). **Synthetic test.** Libraries, absorption spectrum and pixels are generated (numpy, seed 7), not measured: Gaussian-shaped features at the right wavelengths, with random brightness and depth. The numbers show how the estimators behave, not how large the errors are on real EMIT data. The code sketch uses names marked `user` and `not pinned`; nothing here is in radtrax yet. Equations render with MathJax 3.

:::{admonition} Sources and status
:class: dropdown

From the artifact "AutoMCU for Methane", a radtrax explainer, converted on 8 December 2026.

Every section of the page is here, in its order. Changed in conversion: the operator boxes became signature tables with the site's role colours, and the numbers inside each box are the box's own; the maths, rendered in the browser by MathJax, is MyST maths, without the sizing macros that break on a phone; the static figures are SVG files with the source's colours, light and dark.

Not linked, because their pages are not on this site: nothing.
:::
