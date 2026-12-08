---
title: 'Beer–Lambert, from the transfer equation to a plume'
subtitle: "radtrax · 0 · Beer–Lambert, from the radiative transfer equation to the methane forward model"
short_title: "radtrax · 0 · Beer–Lambert"
description: "In this note, we will go through the derivation of the famous Beer–Lambert law and how it is used for methane retrieval in remote sensing. We start from the radiative transfer equation along a single ray, and then we carry it one step further than usual, all the way to the forward model that the matched filter actually inverts."
label: radtrax-beer-lambert
date: "2026-12-08"
keywords: [Beer–Lambert, radiative transfer, optical depth, cross-section, methane, derivation]
numbering:
  equation: false
---

+++ {"part": "abstract"}

In this note, we will go through the derivation of the famous Beer–Lambert law and how it is used for methane retrieval in remote sensing. We start from the radiative transfer equation along a single ray, and then we carry it one step further than usual, all the way to the forward model that the matched filter actually inverts. The pages that follow, [the column retrieval](./01_column_retrieval.md) and [the MBMP family](./02_mbmp.md), start from the result.

+++

:::{important} TL;DR

Light travelling through a gas loses a fixed fraction of itself per metre, which means that whatever survives decays exponentially with the amount of absorber along the path. So if we ignore any light that gets added along the way, the radiance at the sensor is simply the incoming radiance times a transmittance:

$$
L(\lambda) = L_0(\lambda) \exp(-\tau(\lambda))
$$

The optical depth $\tau$ is a weighted count of the absorbing molecules along the path, where the weight is how strongly each gas absorbs at that wavelength. A methane plume adds some extra molecules on top of the background, which multiplies the background radiance by one more exponential factor:

$$
L(\lambda) = L_\text{bg}(\lambda) \exp(-\alpha a(\lambda))
$$

We need four assumptions to get there: 1) no light is added along the ray, 2) all the extinction comes from molecular absorption, 3) the plume sits on top of an unchanged background and 4) the air density inside the plume is uniform. For a typical plume the dip is only a couple of percent, which is why most retrievals can get away with linearising it.
:::

:::{tip} ELI5 · what does a gas do to sunlight?

Imagine shining a flashlight through a long glass tube filled with slightly tinted water. Every centimetre of water eats a **small fraction** of whatever light reaches it. The first centimetre takes a bit, the next centimetre takes the same fraction of what is left, and so on. So the light does not drop in a straight line; it **fades away exponentially**. Methane is the tint: it only absorbs certain colours (around 2.3 µm), so a satellite looking at those colours sees the ground a little darker where there is more methane.
:::

## The problem

An imaging spectrometer looks down at the ground and measures radiance in a lot of narrow channels around 2.3 µm, which is exactly where methane absorbs. The sunlight comes down through the atmosphere, reflects off the surface and then goes back up through any plume before it reaches the sensor. So what we want is a formula that tells us how much radiance the plume removes in each channel as a function of how much methane it holds. This formula is the forward model, and it is exactly what a retrieval has to invert.

:::{note} Running example · One EMIT pixel over a landfill plume

| Quantity | Symbol | Value | Unit |
|---|---|---|---|
| Methane enhancement along the light path | $\alpha$ | 1 500 | ppm·m |
| Surface pressure, temperature | $p_s, T_s$ | 101 325, 288 | Pa, K |
| Band-averaged CH₄ cross-section, 2.3 µm | $\bar{\sigma}_{\mathrm{CH_4}}$ | 5 × 10⁻²⁵ | m² molecule⁻¹ |
:::

## Symbols

Let's fix some notation first. $\lambda$ is the wavelength and $s \in [0, \ell]$ is the distance along the ray, from where it enters the absorbing atmosphere ($s = 0$) to the sensor ($s = \ell$). $g \in \mathcal{G}$ indexes the gases. Once we sample at the instrument's channels $\mathcal{S}_y$, every function of $\lambda$ becomes a vector in $\mathbb{R}^{N_{\mathcal{S}_y}}$.

| Symbol | Meaning | Shape | Unit |
|---|---|---|---|
| $L(\lambda, s)$ | radiance along the ray | $\mathbb{R}_{\ge 0}$ | W m⁻² sr⁻¹ nm⁻¹ |
| $\kappa(\lambda, s)$ | extinction coefficient | $\mathbb{R}_{\ge 0}$ | m⁻¹ |
| $J(\lambda, s)$ | source: emission and scattering into the ray | $\mathbb{R}_{\ge 0}$ | W m⁻³ sr⁻¹ nm⁻¹ |
| $\tau(\lambda)$, $T(\lambda)$ | optical depth, transmittance | $\mathbb{R}_{\ge 0}$, $[0, 1]$ | — |
| $\sigma_g(\lambda)$ | absorption cross-section of gas $g$ | $\mathbb{R}_{\ge 0}$ | m² molecule⁻¹ |
| $n_g(s)$, $n_\text{air}$ | number density of gas $g$, of air | $\mathbb{R}_{\ge 0}$ | molecule m⁻³ |
| $\mathrm{SCD}_g$ | slant column density of gas $g$ | $\mathbb{R}_{\ge 0}$ | molecule m⁻² |
| $\alpha$ | methane enhancement, mole fraction times path length | $\mathbb{R}$ | ppm·m |
| $a(\lambda)$ | unit absorption | $\mathbb{R}_{\ge 0}$ | (ppm·m)⁻¹ |

(radtrax-beer-lambert-part-1)=
## Part 1 · From the transfer equation to Beer–Lambert

We start from the most general statement we need, which is the radiative transfer equation along one ray. It describes how the radiance changes as the light moves forward, and it has two parts: a loss term (absorption and scattering out of the beam) and a gain term (light emitted or scattered into the beam). The plan for this part is fairly simple. We argue that the gain term can be dropped at our wavelengths, which leaves us with a linear ODE, and then we integrate it along the path. What comes out is Beer–Lambert, and along the way two new quantities show up naturally, the optical depth and the transmittance.

(radtrax-beer-lambert-start)=
### Start · The transfer equation along one ray

$$
\frac{\mathrm{d}L(\lambda, s)}{\mathrm{d}s} = -\kappa(\lambda, s) L(\lambda, s) + J(\lambda, s)
$$

where $\kappa$ is the extinction coefficient and $J$ is the source term. The key detail here is that the first term is proportional to the radiance itself, so the beam loses a *fraction* of what it carries rather than a fixed amount. The second term does not depend on $L$ at all, so it behaves more like an external forcing. As a quick sanity check, every term is a radiance per metre (W m⁻³ sr⁻¹ nm⁻¹).

:::{prf:assumption} A1 · No source along the ray
:label: radtrax-beer-lambert-a1

Let's assume that no light gets added along the ray. At 2.3 µm the thermal emission of the atmosphere is negligible, and under a clear sky the light that gets scattered into the ray varies slowly with $\lambda$, so we can fold it into the background later on.

$$
J(\lambda, s) = 0
$$

*Breaks with aerosol, haze or near cloud edges; then a full radiative transfer model is needed.*
:::

(radtrax-beer-lambert-step-1)=
### Step 1 · Drop the source *(uses [A1](#radtrax-beer-lambert-a1))*

With A1, the gain term disappears and we are left with the loss term only:

$$
\frac{\mathrm{d}L(\lambda, s)}{\mathrm{d}s} = -\kappa(\lambda, s) L(\lambda, s)
$$

This is a first-order linear ODE in $s$, one for every wavelength ($\lambda$ is just a label here, since the wavelengths do not talk to each other). It is also separable, which is really the whole reason why the solution comes out in closed form. If we had kept $J$, the equation would still be linear, but we would need an integrating factor and the answer would carry an extra integral over the source.

(radtrax-beer-lambert-step-2)=
### Step 2 · Separate and integrate along the path

So we put everything with $L$ on the left, everything with $s$ on the right, and integrate both sides from where the ray enters ($s = 0$) to the sensor ($s = \ell$):

$$
\frac{\mathrm{d}L(\lambda, s)}{L(\lambda, s)} = -\kappa(\lambda, s) \mathrm{d}s
$$

$$
\int_0^\ell \frac{\mathrm{d}L(\lambda, s)}{L(\lambda, s)} = -\int_0^\ell \kappa(\lambda, s) \mathrm{d}s
$$

$$
\log L(\lambda, \ell) - \log L(\lambda, 0) = -\int_0^\ell \kappa(\lambda, s) \mathrm{d}s
$$

Dividing by $L$ is fine because the radiance is strictly positive along a lit path. As seen above, the left-hand side only depends on the two end points whereas the right-hand side depends on the whole path, so all of the detail about where the absorbers sit along the ray gets collapsed into a single integral.

(radtrax-beer-lambert-step-3)=
### Step 3 · Name the integral: optical depth and transmittance

This integral shows up so often that it gets its own name, the optical depth. If we exponentiate both sides, we get the law itself. To keep the notation light, we write $L(\lambda) = L(\lambda, \ell)$ for what the sensor sees and $L_0(\lambda) = L(\lambda, 0)$ for what enters the absorbing layer.

$$
\tau(\lambda) = \int_0^\ell \kappa(\lambda, s) \mathrm{d}s
$$

$$
T(\lambda) = \exp(-\tau(\lambda))
$$

:::{important} Result · Beer–Lambert law

$$
L(\lambda) = L_0(\lambda) T(\lambda)
$$

So the atmosphere multiplies the radiance by a factor between 0 and 1, and this factor only depends on the path integral of the extinction.
:::

There are a few subtleties hiding in this result. First, because only the integral matters, the *order* of the absorbers along the path does not matter either; a thin dense layer and a thick tenuous layer with the same integral look identical to the sensor. Second, for a satellite the path is the full trip of the photon (from the top of the atmosphere down to the surface and back up to the sensor), so $\ell$ is longer than the height of the atmosphere, by roughly $1/\cos\mathrm{SZA} + 1/\cos\mathrm{VZA}$ in a plane-parallel atmosphere. Lastly, $L_0$ is not the sunlight at the top of the atmosphere because it already includes the surface reflectance, which is why later on we lump everything we do not care about into a background.

(radtrax-beer-lambert-part-2)=
## Part 2 · From extinction to molecules

However, Beer–Lambert is written in terms of $\kappa$, which is not something we can measure directly. So in this part we open up the extinction coefficient and write it as a sum over gases, where each gas contributes a cross-section (how strongly one molecule absorbs at this wavelength) times a number density (how many molecules there are per cubic metre). Once the cross-section can come out of the path integral, the optical depth becomes a weighted count of molecules along the ray.

:::{tip} ELI5 · what is a cross-section?

Think of every methane molecule as a tiny **dark disc** floating in the air. Light that hits a disc is absorbed; light that misses goes through. The cross-section $\sigma$ is the **area of one disc** at a given colour, and it is huge at some colours and almost zero at others. The optical depth is then just the total area of all the discs you would hit looking down the path, per square metre of view.
:::

:::{prf:assumption} A2 · Extinction is molecular absorption
:label: radtrax-beer-lambert-a2

Let's also assume that all of the extinction comes from molecular absorption, so each gas contributes its cross-section times its number density, and that the cross-section of each gas does not change along the path.

$$
\kappa(\lambda, s) = \sum_{g \in \mathcal{G}} \sigma_g(\lambda) n_g(s)
$$

*Breaks for long slant paths through the whole atmosphere, where pressure broadening changes $\sigma_g$ with height; then sum over layers.*
:::

(radtrax-beer-lambert-step-4)=
### Step 4 · Optical depth counts molecules *(uses [A2](#radtrax-beer-lambert-a2))*

Plugging A2 into the definition of $\tau$, both the sum and the cross-sections come out of the integral (the latter because, by A2, they do not depend on $s$), so we will have:

$$
\tau(\lambda) = \sum_{g \in \mathcal{G}} \sigma_g(\lambda) \mathrm{SCD}_g
$$

$$
\mathrm{SCD}_g = \int_0^\ell n_g(s) \mathrm{d}s
$$

where $\mathrm{SCD}_g$ is the slant column density, i.e. the number of molecules of gas $g$ per square metre along the actual light path. Dividing it by the air mass factor gives the vertical column, which is what most products report, and this is where the viewing geometry enters a retrieval. In addition, notice that all of the spectral information now sits in the cross-sections whereas all of the "how much gas" information sits in the columns. This separation is what makes it possible to retrieve a column from a spectrum in the first place.

(radtrax-beer-lambert-part-3)=
## Part 3 · From molecules to a plume

For detection, we do not really care about the total methane column, which is mostly the global background of about 1.9 ppm. What we care about is the extra methane in a plume. So in this last part we split the methane column into a background and an enhancement, we push everything that is the same with and without the plume into a background radiance, and we convert the enhancement from molecules into the units that retrievals use (ppm·m). What comes out is the forward model that the matched filter inverts.

:::{tip} ELI5 · what does a plume look like to the satellite?

Picture the whole sky as one big pane of tinted glass between the sun and the ground. A plume is a **small extra sticker** of the same tint, stuck on one part of the pane. The satellite already sees everything through the big pane; the sticker just makes that patch **a tiny bit darker**, and only in methane's colours. Finding plumes means finding those slightly darker patches.
:::

:::{prf:assumption} A3 · The plume adds to a background
:label: radtrax-beer-lambert-a3

We assume that only the methane column changes between plume and background pixels, i.e. every other gas, the surface and the illumination are the same.

$$
\mathrm{SCD}_{\mathrm{CH_4}} = \mathrm{SCD}_{\mathrm{CH_4},\text{bg}} + \Delta \mathrm{SCD}
$$

*Breaks over surfaces that change across the scene; the matched filter deals with this through a background covariance.*
:::

:::{prf:assumption} A4 · The plume sits in air of uniform density
:label: radtrax-beer-lambert-a4

Lastly, we assume the air density inside the plume is uniform. For a plume near the surface, $n_\text{air} = p_s / (k_B T_s)$ where $k_B$ is Boltzmann's constant, so a mole-fraction enhancement converts directly into molecules.

$$
\Delta \mathrm{SCD} = 10^{-6} n_\text{air} \alpha
$$

*Breaks for elevated plumes or high terrain; use the local pressure and temperature.*
:::

(radtrax-beer-lambert-step-5)=
### Step 5 · Split off the plume *(uses [A3](#radtrax-beer-lambert-a3), [A4](#radtrax-beer-lambert-a4))*

Since the exponential of a sum is the product of the exponentials, the background and the enhancement factor apart cleanly. Everything that does not depend on the plume goes into $L_\text{bg}$, and the enhancement gets its own factor with a new spectrum $a(\lambda)$, which we call the unit absorption.

$$
L_\text{bg}(\lambda) = L_0(\lambda) \exp(-\sum_{g \in \mathcal{G}} \sigma_g(\lambda) \mathrm{SCD}_{g,\text{bg}})
$$

$$
a(\lambda) = 10^{-6} n_\text{air} \sigma_{\mathrm{CH_4}}(\lambda)
$$

:::{important} Result · the methane forward model

$$
L(\lambda) = L_\text{bg}(\lambda) \exp(-\alpha a(\lambda))
$$

Sampled at the channels, this is $\vect{y}_n = \gvect{\mu}_y \odot \exp(-\alpha_n \vect{a})$, which is exactly the forward model the matched filter starts from, with $\vect{y}_n, \gvect{\mu}_y, \vect{a} \in \mathbb{R}^{N_{\mathcal{S}_y}}$.
:::

The multiplicative form is really the important part here. A darker or brighter surface changes $L_\text{bg}$ but not the shape of the methane factor, so in log space the plume becomes an additive term, $\log L = \log L_\text{bg} - \alpha a$, which is why a lot of retrievals work with log radiance or with ratios to a background. In addition, $\alpha$ here is the enhancement along the full light path. Since a plume near the ground is crossed twice (once on the way down and once on the way up), converting it to a vertical enhancement means dividing by the air mass factor, exactly like the columns in Part 2. Furthermore, for small $\alpha a$ the exponential is almost a straight line, $\exp(-\alpha a) \approx 1 - \alpha a$, and that linearisation is precisely what turns this model into the matched filter.

## Check

:::{admonition} Units · Every exponent is dimensionless
:class: note

| Expression | Check |
|---|---|
| $\tau = \int_0^\ell \kappa \mathrm{d}s$ | $\mathrm{m^{-1}} \cdot \mathrm{m}$ = — |
| $\kappa = \sigma_g n_g$ | $\mathrm{m^2} \cdot \mathrm{m^{-3}} = \mathrm{m^{-1}}$ |
| $\mathrm{SCD}_g = \int_0^\ell n_g \mathrm{d}s$ | $\mathrm{m^{-3}} \cdot \mathrm{m} = \mathrm{m^{-2}}$ |
| $a = 10^{-6} n_\text{air} \sigma_{\mathrm{CH_4}}$ | $\mathrm{ppm^{-1}} \cdot \mathrm{m^{-3}} \cdot \mathrm{m^2} = (\mathrm{ppm\ m})^{-1}$ |
| $\alpha a$ | ✓ $\mathrm{ppm\ m} \cdot (\mathrm{ppm\ m})^{-1}$ = — |
:::

:::{admonition} Numbers · The running example
:class: note

| Expression | Check |
|---|---|
| $n_\text{air} = p_s / (k_B T_s)$ | 2.55 × 10²⁵ molecule m⁻³ |
| $\Delta \mathrm{SCD} = 10^{-6} n_\text{air} \alpha$ | 3.82 × 10²² molecule m⁻² |
| $\Delta \tau = \bar{\sigma}_{\mathrm{CH_4}} \Delta \mathrm{SCD}$ | 0.019 |
| $\exp(-\Delta \tau)$ | ✓ 0.981: the plume removes 1.9 % of the radiance |
:::

So for our landfill plume, the signal is a dip of about 2 % in the strongest channels. This is small compared with the variation we see from one surface to the next, which is the real difficulty of plume detection and also why the background statistics matter so much. Two limits are also worth checking. With no absorber, $\tau = 0$ and $T = 1$, and if we double the path we double $\tau$ and square $T$. Practically speaking, the linear approximation $\exp(-\Delta\tau) \approx 1 - \Delta\tau$ is off by $1.8 \times 10^{-4}$ here, so the optically thin assumption is very safe for this plume.

## Code

```{code-block} python
# Shapes: N_𝒮 channels (band); N_𝒢 gases (gas)
# Units:  [L] = W m⁻² sr⁻¹ nm⁻¹;  σ in m² molecule⁻¹;  SCD in molecule m⁻²

def beer_lambert(
    radiance_in: Float[Array, "band"],             # [L]
    cross_section: Float[Array, "gas band"],       # m² molecule⁻¹
    slant_column: Float[Array, "gas"],             # molecule m⁻²
) -> Float[Array, "band"]:                         # [L]
    # τ(λ) = ∑_g σ_g(λ) SCD_g
    optical_depth = einx.dot(                      # (N_𝒢, N_𝒮), (N_𝒢,) → (N_𝒮,)  —
        "gas band, gas -> band", cross_section, slant_column
    )
    # T(λ) = exp(−τ(λ))
    transmittance = jnp.exp(-optical_depth)        # → (N_𝒮,)  —
    # L(λ) = L₀(λ) T(λ)
    return radiance_in * transmittance             # → (N_𝒮,)  [L]
```

The function is a direct transcription of Steps 3 and 4. Since it is vectorised over channels and gases, the same code gives either the background transmittance (all gases at their background columns) or the plume factor (only methane, with $\Delta\mathrm{SCD}$).

## When the assumptions break

| Assumption | Fails when | Then use |
|---|---|---|
| A1 no source | aerosol, haze, cloud edges | full RTE with scattering |
| A2 constant cross-section | long paths through many pressure levels | layered $\tau = \sum_l \sigma_{g,l} \mathrm{SCD}_{g,l}$ |
| A3 background unchanged | mixed surfaces, water vapour gradients | fit H₂O jointly; clustered backgrounds |
| A4 uniform air density | elevated plumes, high terrain | local $p, T$ profile |

---

Derivation draft 3 · numbers are illustrative (band-averaged cross-section).

:::{admonition} Sources and status
:class: dropdown

From the artifact "Beer–Lambert Derivation", a derivation of the methane research notebook, draft 3, converted on 8 December 2026.

Every section of the page is here, in its order. Changed in conversion: the steps became headings, the assumptions labelled assumption blocks that the steps link to, and the results important blocks; the maths, rendered in the browser by MathJax, is MyST maths, without the sizing macros that break on a phone; the series bar's link to the matched-filter page is left out, because that page is not on this site.

Not linked, because their pages are not on this site: nothing.
:::
