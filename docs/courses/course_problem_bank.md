---
title: "Problem Bank: Maths for Earth Scientists"
subtitle: "GeoStack · courses · companion to Maths for Earth scientists · 4 December 2026"
short_title: "Problem bank"
description: "Practice problems for every module of the curriculum, all from Earth science and deliberately varied across its corners: methane and remote sensing, atmosphere and climate, oceans, ice, hydrology, the solid Earth, volcanoes and hazards, resources and storage. The bank holds 96 problems today and is built to grow."
label: "course-problem-bank"
date: "2026-12-04"
keywords: ["problem bank", "practice problems", "mathematics", "Earth science", "methane"]
numbering:
  figure: true
  table: true
  equation: false
---

+++ {"part": "abstract"}

Practice problems for every module of the curriculum, all from Earth science and deliberately varied across its corners: methane and remote sensing, atmosphere and climate, oceans, ice, hydrology, the solid Earth, volcanoes and hazards, resources and storage. The bank holds 96 problems today and is built to grow.

+++

Companion to [Introductory Mathematics for Earth Scientists](#course-maths).

(course-problem-bank-how)=
## How the bank works

Practice should feel like more of the same field, not a detour into textbook drills. Every problem here is a real Earth question that needs the maths of one module, and many reach back to earlier ones. A problem stays in the field but moves around it, so someone who loves glaciers and someone who loves earthquakes both meet their subject.

### Anatomy of a full problem

Story
: The real situation, in plain words, with the stakes.

Given
: The data and constants, with units, and where real data can be downloaded.

Asks
: Numbered questions that climb from a warm-up to the real goal.

Hints
: Hidden until wanted, one per question.

Solution by hand
: The reasoning and the numbers, with units at every step.

Solution by computer
: Short, commented code that reproduces the hand solution and then goes further.

Check
: A way to know the answer is right: a known truth, a limit, a second method, or units.

Extensions
: Where the problem leads next, often into a later module.

### Tags

Module
: The module whose maths the problem needs most.

Subfield
: One of nine corners of Earth science, used to keep practice varied. Each has its own colour: {span .gs-pb-sf .gs-pb-sf0}`Methane & Remote Sensing`, {span .gs-pb-sf .gs-pb-sf1}`Atmosphere & Climate`, {span .gs-pb-sf .gs-pb-sf2}`Oceans`, {span .gs-pb-sf .gs-pb-sf3}`Ice`, {span .gs-pb-sf .gs-pb-sf4}`Hydrology`, {span .gs-pb-sf .gs-pb-sf5}`Solid Earth`, {span .gs-pb-sf .gs-pb-sf6}`Volcanoes & Hazards`, {span .gs-pb-sf .gs-pb-sf7}`Resources & Storage`, {span .gs-pb-sf .gs-pb-sf8}`Planetary`.

Kind
: Running example (a step of the Permian methane budget), Classic (a famous puzzle), or Problem (practice from the wider field).

Level
: Starter worked in the module, Practice do it yourself, Core the module's own challenges, Project several modules, real or synthetic data, and a write-up.

Iceland
: Problems from the Iceland collection, which spans almost every module.

### Writing a new problem

Start from something that happened or something measured. Keep it in Earth science, but pick the subfield the coverage matrix below shows is thinnest for that module. Prefer open data; when real data cannot give a known answer, make synthetic data from a known truth so students can check they recovered it, as the demo below does.

(course-problem-bank-coverage)=
## Coverage: where the practice is, and where it is thin

Each cell counts the problems for one module in one subfield, in that subfield's colour. Stronger colour means more. Empty cells are where new problems are most useful. Click a cell to filter the bank below.

(fig-course-problem-bank-coverage)=
::::{div}
:class: gs-figure

<div class="gs-pb-matrix" aria-label="Problems per module and subfield"><div class="gs-pb-corner"></div><div class="gs-pb-col gs-pb-sf0"><span>Methane &amp; Remote Sensing</span></div><div class="gs-pb-col gs-pb-sf1"><span>Atmosphere &amp; Climate</span></div><div class="gs-pb-col gs-pb-sf2"><span>Oceans</span></div><div class="gs-pb-col gs-pb-sf3"><span>Ice</span></div><div class="gs-pb-col gs-pb-sf4"><span>Hydrology</span></div><div class="gs-pb-col gs-pb-sf5"><span>Solid Earth</span></div><div class="gs-pb-col gs-pb-sf6"><span>Volcanoes &amp; Hazards</span></div><div class="gs-pb-col gs-pb-sf7"><span>Resources &amp; Storage</span></div><div class="gs-pb-col gs-pb-sf8"><span>Planetary</span></div><a class="gs-pb-row" href="#course-problem-bank-m0">0 · Your Computational Lab</a><div class="gs-pb-cell gs-pb-sf0 gs-pb-v2">2</div><div class="gs-pb-cell gs-pb-sf1 gs-pb-v1">1</div><div class="gs-pb-cell gs-pb-sf2 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf3 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf4 gs-pb-v1">1</div><div class="gs-pb-cell gs-pb-sf5 gs-pb-v2">2</div><div class="gs-pb-cell gs-pb-sf6 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf7 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf8 gs-pb-v0">·</div><a class="gs-pb-row" href="#course-problem-bank-m1">1 · The Physics of Planetary Conditions</a><div class="gs-pb-cell gs-pb-sf0 gs-pb-v1">1</div><div class="gs-pb-cell gs-pb-sf1 gs-pb-v1">1</div><div class="gs-pb-cell gs-pb-sf2 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf3 gs-pb-v1">1</div><div class="gs-pb-cell gs-pb-sf4 gs-pb-v1">1</div><div class="gs-pb-cell gs-pb-sf5 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf6 gs-pb-v1">1</div><div class="gs-pb-cell gs-pb-sf7 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf8 gs-pb-v1">1</div><a class="gs-pb-row" href="#course-problem-bank-m2">2 · Fluid Dynamics and Particle Settling</a><div class="gs-pb-cell gs-pb-sf0 gs-pb-v2">2</div><div class="gs-pb-cell gs-pb-sf1 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf2 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf3 gs-pb-v1">1</div><div class="gs-pb-cell gs-pb-sf4 gs-pb-v1">1</div><div class="gs-pb-cell gs-pb-sf5 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf6 gs-pb-v1">1</div><div class="gs-pb-cell gs-pb-sf7 gs-pb-v1">1</div><div class="gs-pb-cell gs-pb-sf8 gs-pb-v0">·</div><a class="gs-pb-row" href="#course-problem-bank-m3">3 · Modeling Earth's Scales</a><div class="gs-pb-cell gs-pb-sf0 gs-pb-v2">2</div><div class="gs-pb-cell gs-pb-sf1 gs-pb-v1">1</div><div class="gs-pb-cell gs-pb-sf2 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf3 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf4 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf5 gs-pb-v3">3</div><div class="gs-pb-cell gs-pb-sf6 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf7 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf8 gs-pb-v0">·</div><a class="gs-pb-row" href="#course-problem-bank-m4">4 · Navigation and Crustal Geometry</a><div class="gs-pb-cell gs-pb-sf0 gs-pb-v2">2</div><div class="gs-pb-cell gs-pb-sf1 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf2 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf3 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf4 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf5 gs-pb-v4">4</div><div class="gs-pb-cell gs-pb-sf6 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf7 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf8 gs-pb-v0">·</div><a class="gs-pb-row" href="#course-problem-bank-m5">5 · Waves and Oscillations</a><div class="gs-pb-cell gs-pb-sf0 gs-pb-v1">1</div><div class="gs-pb-cell gs-pb-sf1 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf2 gs-pb-v3">3</div><div class="gs-pb-cell gs-pb-sf3 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf4 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf5 gs-pb-v2">2</div><div class="gs-pb-cell gs-pb-sf6 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf7 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf8 gs-pb-v0">·</div><a class="gs-pb-row" href="#course-problem-bank-m6">6 · Rates of Change</a><div class="gs-pb-cell gs-pb-sf0 gs-pb-v1">1</div><div class="gs-pb-cell gs-pb-sf1 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf2 gs-pb-v1">1</div><div class="gs-pb-cell gs-pb-sf3 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf4 gs-pb-v1">1</div><div class="gs-pb-cell gs-pb-sf5 gs-pb-v2">2</div><div class="gs-pb-cell gs-pb-sf6 gs-pb-v1">1</div><div class="gs-pb-cell gs-pb-sf7 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf8 gs-pb-v0">·</div><a class="gs-pb-row" href="#course-problem-bank-m7">7 · Accumulation and Subsurface</a><div class="gs-pb-cell gs-pb-sf0 gs-pb-v1">1</div><div class="gs-pb-cell gs-pb-sf1 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf2 gs-pb-v1">1</div><div class="gs-pb-cell gs-pb-sf3 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf4 gs-pb-v2">2</div><div class="gs-pb-cell gs-pb-sf5 gs-pb-v2">2</div><div class="gs-pb-cell gs-pb-sf6 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf7 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf8 gs-pb-v0">·</div><a class="gs-pb-row" href="#course-problem-bank-m8">8 · Measurement and Error</a><div class="gs-pb-cell gs-pb-sf0 gs-pb-v1">1</div><div class="gs-pb-cell gs-pb-sf1 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf2 gs-pb-v1">1</div><div class="gs-pb-cell gs-pb-sf3 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf4 gs-pb-v1">1</div><div class="gs-pb-cell gs-pb-sf5 gs-pb-v3">3</div><div class="gs-pb-cell gs-pb-sf6 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf7 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf8 gs-pb-v0">·</div><a class="gs-pb-row" href="#course-problem-bank-m9">9 · Cyclicity and Climate</a><div class="gs-pb-cell gs-pb-sf0 gs-pb-v1">1</div><div class="gs-pb-cell gs-pb-sf1 gs-pb-v3">3</div><div class="gs-pb-cell gs-pb-sf2 gs-pb-v1">1</div><div class="gs-pb-cell gs-pb-sf3 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf4 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf5 gs-pb-v1">1</div><div class="gs-pb-cell gs-pb-sf6 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf7 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf8 gs-pb-v0">·</div><a class="gs-pb-row" href="#course-problem-bank-m10">10 · Forces and Fields</a><div class="gs-pb-cell gs-pb-sf0 gs-pb-v1">1</div><div class="gs-pb-cell gs-pb-sf1 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf2 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf3 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf4 gs-pb-v1">1</div><div class="gs-pb-cell gs-pb-sf5 gs-pb-v3">3</div><div class="gs-pb-cell gs-pb-sf6 gs-pb-v1">1</div><div class="gs-pb-cell gs-pb-sf7 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf8 gs-pb-v0">·</div><a class="gs-pb-row" href="#course-problem-bank-m11">11 · Systems and Vibrations</a><div class="gs-pb-cell gs-pb-sf0 gs-pb-v2">2</div><div class="gs-pb-cell gs-pb-sf1 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf2 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf3 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf4 gs-pb-v1">1</div><div class="gs-pb-cell gs-pb-sf5 gs-pb-v2">2</div><div class="gs-pb-cell gs-pb-sf6 gs-pb-v1">1</div><div class="gs-pb-cell gs-pb-sf7 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf8 gs-pb-v0">·</div><a class="gs-pb-row" href="#course-problem-bank-m12">12 · Networks, Grids and Meshes</a><div class="gs-pb-cell gs-pb-sf0 gs-pb-v1">1</div><div class="gs-pb-cell gs-pb-sf1 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf2 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf3 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf4 gs-pb-v4">4</div><div class="gs-pb-cell gs-pb-sf5 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf6 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf7 gs-pb-v1">1</div><div class="gs-pb-cell gs-pb-sf8 gs-pb-v0">·</div><a class="gs-pb-row" href="#course-problem-bank-m13">13 · Dynamic Processes</a><div class="gs-pb-cell gs-pb-sf0 gs-pb-v1">1</div><div class="gs-pb-cell gs-pb-sf1 gs-pb-v2">2</div><div class="gs-pb-cell gs-pb-sf2 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf3 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf4 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf5 gs-pb-v2">2</div><div class="gs-pb-cell gs-pb-sf6 gs-pb-v1">1</div><div class="gs-pb-cell gs-pb-sf7 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf8 gs-pb-v0">·</div><a class="gs-pb-row" href="#course-problem-bank-m14">14 · Heat and Diffusion</a><div class="gs-pb-cell gs-pb-sf0 gs-pb-v1">1</div><div class="gs-pb-cell gs-pb-sf1 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf2 gs-pb-v1">1</div><div class="gs-pb-cell gs-pb-sf3 gs-pb-v1">1</div><div class="gs-pb-cell gs-pb-sf4 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf5 gs-pb-v2">2</div><div class="gs-pb-cell gs-pb-sf6 gs-pb-v1">1</div><div class="gs-pb-cell gs-pb-sf7 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf8 gs-pb-v0">·</div><a class="gs-pb-row" href="#course-problem-bank-m15">15 · Randomness, Hazard and Space</a><div class="gs-pb-cell gs-pb-sf0 gs-pb-v1">1</div><div class="gs-pb-cell gs-pb-sf1 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf2 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf3 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf4 gs-pb-v1">1</div><div class="gs-pb-cell gs-pb-sf5 gs-pb-v0">·</div><div class="gs-pb-cell gs-pb-sf6 gs-pb-v3">3</div><div class="gs-pb-cell gs-pb-sf7 gs-pb-v1">1</div><div class="gs-pb-cell gs-pb-sf8 gs-pb-v0">·</div><div class="gs-pb-row gs-pb-total">Total</div><div class="gs-pb-cell gs-pb-total">21</div><div class="gs-pb-cell gs-pb-total">8</div><div class="gs-pb-cell gs-pb-total">8</div><div class="gs-pb-cell gs-pb-total">3</div><div class="gs-pb-cell gs-pb-total">14</div><div class="gs-pb-cell gs-pb-total">28</div><div class="gs-pb-cell gs-pb-total">10</div><div class="gs-pb-cell gs-pb-total">3</div><div class="gs-pb-cell gs-pb-total">1</div></div>

:::{div}
:class: gs-figcap
Problems per module (rows) and subfield (columns); the deeper the colour, the more problems. Choose a module to go to its problems.
:::
::::

(course-problem-bank-demo)=
## Demo problem: how much is this well pad leaking?

*Project · Methane & Remote Sensing · Running example · Modules 1, 7, 8 (data from 14)*

::::{exercise} How much is this well pad leaking?
:label: course-problem-bank-demo-problem
:nonumber:
**Story.**

A satellite image over a Permian well pad shows a methane plume drifting east. An operator wants to know how big the leak is before sending a crew, and a regulator wants to know how sure the number is. You have the methane map and a wind estimate from a weather model. That is all real monitoring teams have too.

**Given.**

Methane map
: A grid of $100 \times 100$ pixels, each $\Delta x = 30$ m on a side, holding the extra methane column $\Delta\Omega$ in mol/m². The source sits 300 m from the western edge, at mid-height. Each pixel has random retrieval noise with standard deviation 0.002 mol/m².

Wind
: $u = 4.0 \pm 1.5$ m/s from the west, from a weather model. The ± is one standard deviation.

Constants
: Molar mass of methane $M = 0.01604$ kg/mol.

Data
: Synthetic, so the true answer is known; the code to make it is at the end. Real plumes to try next: [UNEP Eye on Methane (MARS)](https://methanedata.unep.org) and the [Carbon Mapper portal](https://data.carbonmapper.org/).

**Asks.**

- **(a)** The brightest pixel reads 0.0356 mol/m². What is that in kg/m²?
- **(b)** Add up the methane in the plume: the integrated mass enhancement, $\mathrm{IME} = \sum \Delta\Omega  M  \Delta x^2$ over pixels above three times the noise.
- **(c)** Draw a line across the plume 600 m downwind. Within 300 m either side of the plume's axis, the methane along that line adds up to $\sum_j \Delta\Omega_j \Delta x = 1.985$ mol/m. What emission rate does that imply, in kg/h?
- **(d)** Repeat (c) for every column from 300 m to 1,500 m downwind, using the full 3 km width instead of the 600 m window. The answers swing from about 180 to 840 kg/h. Why, and how do you fix it?
- **(e)** With the fix, give the emission rate with an honest uncertainty, including the wind. Which error matters most?
- **(f)** The true rate used to make the data was 500 kg/h. Did you recover it?
::::

::::{dropdown} Hints
(a)
: Multiply by the molar mass.

(b)
: Each pixel holds mass per area; multiply by its area and add.

(c)
: Everything that crosses the line each second is the wind speed times the mass per metre along the line: $Q = u \int \Omega  dy$.

(d)
: How much noise do you add up when you sum 100 pixels instead of 20?

(e)
: Relative errors of a product add in quadrature.

(f)
: Compare the difference with your uncertainty.
::::

::::{solution} course-problem-bank-demo-problem
:class: dropdown
**Solution by hand.**

(a) Units
: $0.0356 \times 0.01604 = 5.7 \times 10^{-4}$ kg/m², about half a gram of extra methane over each square metre.

(b) Mass in the plume
: 483 pixels pass the threshold, and their sum gives $\mathrm{IME} \approx 74$ kg. That is the methane in the air at the moment of the image, not yet a rate.

(c) One transect
: Mass per metre along the line: $1.985 \times 0.01604 = 0.0318$ kg/m. Rate through the line: $$Q = u \int \Omega dy = 4.0 \times 0.0318 = 0.127 \text{ kg/s} \approx 458 \text{ kg/h}.$$

(d) Why single full-width transects disagree
: The signal along any line is about $Q/(uM) \approx 2.2$ mol/m. Summing 100 noisy pixels adds noise of $0.002 \times \sqrt{100} \times 30 = 0.6$ mol/m, over a quarter of the signal. Restricting the sum to $\pm 300$ m (20 pixels) cuts the noise to 0.27 mol/m and still holds the plume, which is only about 50–80 m wide in this range; single windowed transects then range from about 300 to 630 kg/h. Averaging 40 of them cuts the noise by a further $\sqrt{40} \approx 6$.

(e) Rate with uncertainty
: The 40 windowed transects average 484 kg/h, with a standard error of 10 kg/h from noise. The wind adds $\sigma_u/u = 1.5/4 = 37.5\%$. Combined, $$\frac{\sigma_Q}{Q} = \sqrt{0.375^2 + (10/484)^2} \approx 0.376,   Q \approx 484 \pm 182 \text{ kg/h}.$$ The wind is almost the whole error; better retrievals barely help until the wind is better known.

(f) Check
: 484 against a truth of 500 is a 3% difference: 1.6 noise standard errors, so within what noise alone explains, and far inside the full ±182. The method works; the wind limits it.

:::{table} The demo's answers, with the truth it was made from.
:label: tbl-course-problem-bank-demo
| Quantity | Value |
| --- | --- |
| Peak enhancement | 5.7 × 10⁻⁴ kg/m² |
| IME (483 pixels) | 74 kg |
| One windowed transect at 600 m | 458 kg/h |
| Mean of 40 windowed transects | 484 ± 10 kg/h (noise) |
| With wind uncertainty | 484 ± 182 kg/h |
| Monte Carlo 16th–84th percentile | 312–667 kg/h |
| Truth | 500 kg/h |
:::

**Solution by computer.**

Each step carries the equation it computes and the shape of the array it makes.

```{code-block} python
:caption: The solution by computer.
import numpy as np

# ── Given ──────────────────────────────────────────────────────────────
# ΔΩ(y, x): extra methane column                  [mol m⁻²]  (ny, nx) = (100, 100)
obs = np.load("plume_demo.npy")                   # (100, 100)
dx, u, sig_u, M, noise = 30.0, 4.0, 1.5, 0.01604, 0.002
# x: distance downwind of the source [m]; y: across the plume [m]
x = (np.arange(100) + 0.5) * dx - 300.0           # (100,)
y = (np.arange(100) - 49.5) * dx                  # (100,)

# (a) Ω = M · ΔΩ                                   [kg m⁻²]
om = M * obs                                      # (100, 100)

# (b) IME = Σᵢⱼ Ωᵢⱼ · Δx²  over pixels with ΔΩ > 3σ   [kg]
mask = obs > 3 * noise                            # (100, 100) bool
ime = (om * mask).sum() * dx**2                   # ()

# (c, d) Q(x) = u · ∫ Ω dy ≈ u · Σⱼ Ωⱼ Δx, inside |y| ≤ 300 m
win = np.abs(y) <= 300                            # (100,) bool, 20 true
cols = (x >= 300) & (x <= 1500)                   # (100,) bool, 40 true
line = om[win][:, cols].sum(axis=0) * dx          # (40,)  [kg m⁻¹]
q = u * line * 3600                               # (40,)  [kg h⁻¹]

# (e) Q̄ = mean(q);  σ_noise = s / √n
q_bar = q.mean()                                  # ()
se = q.std(ddof=1) / np.sqrt(q.size)              # ()

# (e) (σ_Q / Q)² = (σ_u / u)² + (σ_noise / Q̄)²
rel = np.hypot(sig_u / u, se / q_bar)             # ()

# (e) Monte Carlo: draw winds, keep the measured line-mass fixed
rng = np.random.default_rng(0)
us = rng.normal(u, sig_u, 20_000)                 # (20000,)
us = us[us > 0.5]                                 # (≈19800,) drop unphysical winds
qs = us * line.mean() * 3600                      # (≈19800,)

print(f"IME = {ime:.0f} kg")
print(f"Q = {q_bar:.0f} ± {rel*q_bar:.0f} kg/h  (noise only ± {se:.0f})")
print("MC 16–84%:", np.percentile(qs, [16, 84]).round())
```
::::

### Extensions

The other method (Module 8)
: Estimate the rate from the IME instead, $Q = U_{\text{eff}} \mathrm{IME}/L$ with $L = \sqrt{\text{plume area}}$. Why does using $U_{\text{eff}} = u$ get it wrong, and what would you calibrate?

The plume's shape (Module 14)
: Fit the Gaussian plume to the map and recover $Q$ and the mixing coefficient $D$ together.

Persistence (Modules 3 and 15)
: This source was seen in 3 of 10 overpasses. Turn one snapshot at 484 kg/h into an annual estimate with uncertainty.

Real data
: Download a MARS plume from Eye on Methane and repeat (b)–(e). You no longer know the truth: what checks can you still make?

::::{dropdown} Instructor: how the data was made
A steady Gaussian plume, the solution of Module 14, with $Q = 500$ kg/h, $u = 4$ m/s and cross-wind mixing $D = 8$ m²/s, plus Gaussian noise. Running this exactly reproduces the numbers above.

```python
import numpy as np

rng = np.random.default_rng(42)
Q, u, D, M, dx, noise = 500 / 3600, 4.0, 8.0, 0.01604, 30.0, 0.002
x = (np.arange(100) + 0.5) * dx - 300.0  # (100,)
y = (np.arange(100) - 50 + 0.5) * dx  # (100,)
X, Y = np.meshgrid(x, y)  # (100, 100) each

# σ(x) = √(2 D x / u)                             plume half-width [m]
sig = np.sqrt(2 * D * np.clip(X, 1e-6, None) / u)  # (100, 100)

# Ω(x, y) = Q / (u √(2π) σ) · exp(−y² / 2σ²)     [kg m⁻²], zero upwind
om = np.where(
    X > 0, Q / (u * np.sqrt(2 * np.pi) * sig) * np.exp(-(Y**2) / (2 * sig**2)), 0.0
)

# ΔΩ = Ω / M + ε,  ε ~ N(0, 0.002²)                [mol m⁻²]
obs = om / M + rng.normal(0, noise, om.shape)  # (100, 100)
np.save("plume_demo.npy", obs)
```
::::

(course-problem-bank-bank)=
## The bank

Every module's running-example challenge, classic challenge and practice problems, with their tags. The full write-ups live in the curriculum; this is the place to find a problem by subfield, level or keyword.

Each module's problems are listed below with their level, subfield and kind; problems from the Iceland collection say so.

(course-problem-bank-m0)=
### Module 0 · Your Computational Lab

[The module](#course-maths-m0) · 6 problems

Your first plume
: **Core** · {span .gs-pb-sf .gs-pb-sf0}`Methane & Remote Sensing` · Running example. Open a real satellite image of a methane plume over the Permian Basin in West Texas. Where is the methane, how strong is it at its peak, and which way is it blowing?

What did the Earth do today?
: **Core** · {span .gs-pb-sf .gs-pb-sf5}`Solid Earth` · Classic. Download the last day of earthquakes worldwide and put them on a map. Where are they, and why do they fall along lines?

Remote Sensing (An Image Is an Array)
: **Starter** · {span .gs-pb-sf .gs-pb-sf0}`Methane & Remote Sensing` · Problem. A satellite photo of a delta looks like a picture, but the computer sees a grid of brightness values. Open one as an array, find the brightest and darkest pixels, and stretch the contrast with one line of arithmetic until the river channels jump out.

Climate (The Keeling Curve)
: **Practice** · {span .gs-pb-sf .gs-pb-sf1}`Atmosphere & Climate` · Problem. In 1958 Charles David Keeling began measuring CO₂ on a Hawaiian volcano. His record is now the most famous line in climate science: a steady climb with a yearly sawtooth on top. Load it, plot it, and work out from the data alone what makes the sawtooth.

Hydrology (River Gauges)
: **Practice** · {span .gs-pb-sf .gs-pb-sf4}`Hydrology` · Problem. A town council asks how bad the worst flood on its river has been. A gauge has logged discharge every day for decades. Load the record, find the biggest day, and plot the years around it: was it a single storm or a wet season building up?

Iceland (A Week of Earthquakes)
: **Practice** · {span .gs-pb-sf .gs-pb-sf5}`Solid Earth` · Problem · Iceland. Iceland's Met Office publishes every earthquake it records. Map one week of them. The quakes are not spread evenly: they fall in bands, and those bands trace where the island is splitting apart and where magma is moving.

(course-problem-bank-m1)=
### Module 1 · The Physics of Planetary Conditions

[The module](#course-maths-m1) · 6 problems

How big is this leak?
: **Core** · {span .gs-pb-sf .gs-pb-sf0}`Methane & Remote Sensing` · Running example. The plume image says the air above one Permian well pad holds a few hundred kilograms of extra methane. Is that a lot? How do you turn a picture into kilograms per hour, tonnes per year, and something a regulator understands?

The missing 33 degrees
: **Core** · {span .gs-pb-sf .gs-pb-sf1}`Atmosphere & Climate` · Classic. Balance the sunlight Earth absorbs against the heat it radiates and you get a frozen planet at about −18 °C. The real average is about +15 °C. Where do the extra 33 degrees come from, and why is Venus hotter than Mercury even though it's farther from the Sun?

Hydrology (Manning's Equation)
: **Starter** · {span .gs-pb-sf .gs-pb-sf4}`Hydrology` · Problem. Hikers in a slot canyon see the water rising. How fast will the flood arrive? Manning's equation, $v = \frac{1}{n} R^{2/3} S^{1/2}$, turns channel shape and slope into a speed with fractional powers. Work it out, and check which units the roughness $n$ must have for the equation to make sense.

Planetary Science (Craters)
: **Practice** · {span .gs-pb-sf .gs-pb-sf8}`Planetary` · Problem. Meteor Crater in Arizona is about 1.2 km across; Chicxulub, the dinosaur-killer, is about 180 km. Dimensional analysis says $d_c \propto (E_k/\rho g)^{1/4}$. How many times more energy did Chicxulub need, and how big an impactor would make a crater the size of your city?

Glaciology (Glacier Flow)
: **Practice** · {span .gs-pb-sf .gs-pb-sf3}`Ice` · Problem. Double a glacier's thickness and it does not flow twice as fast: it flows many times faster. Glen's flow law, $\dot{\varepsilon} = A\tau^n$ with $n \approx 3$, explains why. How much faster does ice deform when the stress on it doubles, and what does that mean for a glacier thinning in a warming climate?

Iceland (Eruption Plumes)
: **Practice** · {span .gs-pb-sf .gs-pb-sf6}`Volcanoes & Hazards` · Problem · Iceland. Eyjafjallajökull's 2010 plume grounded Europe's flights; Grímsvötn's in 2011 rose higher. Plume height scales as $H \propto Q^{1/4}$ with the heat the eruption pours out. If one plume was twice as tall, how much more heat did that volcano release?

(course-problem-bank-m2)=
### Module 2 · Fluid Dynamics and Particle Settling

[The module](#course-maths-m2) · 6 problems

Gas in the rock
: **Core** · {span .gs-pb-sf .gs-pb-sf0}`Methane & Remote Sensing` · Running example. Three kilometres under the Permian, methane sits in rock pores at hundreds of times atmospheric pressure. How much gas is packed into each cubic metre down there, and how much does it expand on its way up to a leaking wellhead?

The ash cloud that grounded Europe
: **Core** · {span .gs-pb-sf .gs-pb-sf6}`Volcanoes & Hazards` · Classic. In April 2010 a fairly small Icelandic eruption, Eyjafjallajökull, shut European airspace for days. How long does a grain of volcanic ash stay in the sky before it falls out, and why do coarse grains drop out near the volcano while fine dust travels across a continent? Drag has a viscous part ($\propto v$) and a turbulent part ($\propto v^2$).

Hydraulics (Critical Depth)
: **Starter** · {span .gs-pb-sf .gs-pb-sf4}`Hydrology` · Problem. Below a weir the river suddenly jumps from fast and shallow to slow and deep, making a churning stopper that can trap a kayak. The specific-energy cubic $y^3 - Ey^2 + \frac{q^2}{2g} = 0$ has two positive roots, one fast and one slow: the two depths either side of the jump. Find both and see why the river must switch.

Carbon Storage (Sleipner)
: **Practice** · {span .gs-pb-sf .gs-pb-sf7}`Resources & Storage` · Problem. Since 1996, Norway has pumped CO₂ about 1 km under the North Sea. If it stayed a buoyant gas it could leak back; as a dense fluid it stays put. Solve the Van der Waals cubic at Sleipner's pressure and temperature, and use Descartes' rule to show it has crossed into the supercritical state.

Glaciology (Ice-Sheet Profile)
: **Practice** · {span .gs-pb-sf .gs-pb-sf3}`Ice` · Problem. Long before radar, glaciologists guessed ice-sheet thickness from physics alone. Nye's model gives a parabola, $h^2 = \frac{2\tau_0}{\rho g}(L - x)$. Using Greenland's width, predict the ice thickness at its centre and compare with the roughly 3 km that radar later measured.

Remote Sensing (Spectral Baselines)
: **Practice** · {span .gs-pb-sf .gs-pb-sf0}`Methane & Remote Sensing` · Problem. Before any gas can be measured, a retrieval must fit the smooth background of the spectrum. Ordinary powers $x, x^2, x^3$ wobble wildly at the ends of the range and fake gas signals there. Fit the same spectrum with Chebyshev polynomials instead and see the wobble disappear.

(course-problem-bank-m3)=
### Module 3 · Modeling Earth's Scales

[The module](#course-maths-m3) · 6 problems

Leaky, but how often?
: **Core** · {span .gs-pb-sf .gs-pb-sf0}`Methane & Remote Sensing` · Running example. A satellite has passed over one Permian compressor station ten times and seen a plume three times. Is it leaking 30% of the time? How many passes until we're 95% sure of catching it? And across the whole basin, do a few huge leaks matter more than thousands of small ones?

Is the big one coming?
: **Core** · {span .gs-pb-sf .gs-pb-sf5}`Solid Earth` · Classic. A region records about ten magnitude-4 quakes a decade. Nobody alive has felt a magnitude 7 there. How often should you expect one? The Gutenberg-Richter law, $\log N = a - bM$, says small quakes are exponentially more common than large ones.

Seismology (Moment Magnitude)
: **Starter** · {span .gs-pb-sf .gs-pb-sf5}`Solid Earth` · Problem. The 2011 Tōhoku earthquake was magnitude 9.0; a damaging local quake might be magnitude 6. That sounds like 50% bigger, but each magnitude step releases about 32 times more energy. Use $M_w = \frac{2}{3}(\log_{10} M_0 - 9.1)$ to find how many magnitude-6 quakes it would take to match Tōhoku.

Remote Sensing (Atmospheric Absorption)
: **Practice** · {span .gs-pb-sf .gs-pb-sf0}`Methane & Remote Sensing` · Problem. Satellites now measure CO₂ over every country by how much sunlight it absorbs. The Beer-Lambert law, $I = I_0 e^{-\tau}$, links the dimming to the amount of gas. How much must the light dim for a 1% rise in CO₂ to show up, and why does the logarithm make the problem linear?

Climate (When Does the Excess CO₂ Double?)
: **Practice** · {span .gs-pb-sf .gs-pb-sf1}`Atmosphere & Climate` · Problem. The air held about 280 ppm of CO₂ before industry and passed 420 ppm in the 2020s. If the excess keeps growing at its recent rate, the recurrence $C_{n+1} = (1 + r)C_n$ predicts when it doubles. Find that year, then ask how sensitive the answer is to the growth rate.

Iceland (Swarm b-values)
: **Practice** · {span .gs-pb-sf .gs-pb-sf5}`Solid Earth` · Problem · Iceland. Before the Reykjanes eruptions began in 2021, thousands of small earthquakes shook the peninsula. Volcanic swarms often have more small quakes per big one than tectonic sequences. Measure the swarm's b-value from the catalogue and compare it with ordinary Icelandic earthquakes.

(course-problem-bank-m4)=
### Module 4 · Navigation and Crustal Geometry

[The module](#course-maths-m4) · 6 problems

The light's long way round
: **Core** · {span .gs-pb-sf .gs-pb-sf0}`Methane & Remote Sensing` · Running example. Sunlight crosses the atmosphere twice before the satellite sees it: down to the ground and back up. In a Permian winter the Sun is low; in summer it's high. Why does the same leak look stronger in winter, and how big is each image pixel on the ground?

Mohorovičić's early arrivals
: **Core** · {span .gs-pb-sf .gs-pb-sf5}`Solid Earth` · Classic. After a 1909 earthquake in Croatia, Andrija Mohorovičić noticed that distant stations picked up some waves earlier than they should have. They had dived into a faster layer and come back up. How deep is that layer, the top of the mantle, which now carries his name (the Moho)?

Structural Geology (Apparent Dip)
: **Starter** · {span .gs-pb-sf .gs-pb-sf5}`Solid Earth` · Problem. A geologist measures rock layers dipping at 20° in a road cut, but the road crosses the layers at an angle, so the true dip is steeper. Use the tangent relation between apparent and true dip to find it, then decide whether the layers would hit a tunnel planned 500 m away.

Navigation (Why London–Los Angeles Flies over Greenland)
: **Practice** · {span .gs-pb-sf .gs-pb-sf5}`Solid Earth` · Problem. Flights from London to Los Angeles pass over Greenland, far north of both cities. Use the spherical cosine rule to find the great-circle distance and route, then draw it on a Mercator map, where it looks absurdly bent, and on an equal-area map.

Remote Sensing (Satellite Swaths)
: **Practice** · {span .gs-pb-sf .gs-pb-sf0}`Methane & Remote Sensing` · Problem. TROPOMI sees a strip about 2,600 km wide as it orbits. Using spherical geometry for Earth's curvature, how many orbits does it take to cover the whole planet, and why do pixels stretch at the edges of the strip?

Iceland (Thick Crust)
: **Practice** · {span .gs-pb-sf .gs-pb-sf5}`Solid Earth` · Problem · Iceland. Ordinary ocean crust is about 7 km thick; under Iceland it is several times thicker. Refraction surveys reveal this from when the head wave overtakes the direct wave. Use crossover distances to estimate the crust's thickness, and explain why a hotspot would pile up so much crust.

(course-problem-bank-m5)=
### Module 5 · Waves and Oscillations

[The module](#course-maths-m5) · 6 problems

The leak the satellite never sees
: **Core** · {span .gs-pb-sf .gs-pb-sf0}`Methane & Remote Sensing` · Running example. TROPOMI passes over the Permian in the early afternoon, every day, at nearly the same local time. Suppose a tank vents for an hour every few hours. Could the satellite see it every day, or never, purely by timing?

A wave as fast as a jet
: **Core** · {span .gs-pb-sf .gs-pb-sf2}`Oceans` · Classic. The 2004 Indian Ocean tsunami crossed the open ocean at about 700 km/h, roughly airliner speed. Ships barely noticed it. Then it slowed and reared up at the coast. Why does water depth set the speed?

Oceanography (Wave Shoaling)
: **Starter** · {span .gs-pb-sf .gs-pb-sf2}`Oceans` · Problem. Off Nazaré in Portugal, surfers ride some of the biggest waves on Earth, driven by a deep submarine canyon. As waves move from deep water to shallow, $\cosh$ and $\sinh$ describe how their orbits flatten and their height grows. Compute how much a swell grows as it shoals onto the beach.

Geophysics (Seismic Damping)
: **Practice** · {span .gs-pb-sf .gs-pb-sf5}`Solid Earth` · Problem. Close to an earthquake you hear a sharp crack; far away you feel a low rumble. Rock absorbs high frequencies faster than low ones. Add an imaginary part to the wavenumber $k$ to make waves decay, and show which frequencies survive 100 km of travel.

Geophysics (Electrical Impedance)
: **Practice** · {span .gs-pb-sf .gs-pb-sf5}`Solid Earth` · Problem. Some ore bodies hold an electrical charge for a moment after the current stops, like a weak battery. Induced polarization surveys hunt for that delay. Represent the ground's response as a complex impedance, $Z = R + iX$, and see how the phase shift reveals the ore.

Iceland (Sneaker Waves at Reynisfjara)
: **Practice** · {span .gs-pb-sf .gs-pb-sf2}`Oceans` · Problem · Iceland. At Reynisfjara, a black-sand beach in south Iceland, visitors are swept away by surprise waves after minutes of calm. Add two swell trains as phasors and watch a slow envelope build: sets of big waves arrive long after the last small one.

(course-problem-bank-m6)=
### Module 6 · Rates of Change

[The module](#course-maths-m6) · 6 problems

Seeing an invisible gas
: **Core** · {span .gs-pb-sf .gs-pb-sf0}`Methane & Remote Sensing` · Running example. A plume dims sunlight at methane's wavelengths near 2.3 µm by only about 1%. How do you turn such a tiny dimming into an amount of methane, and what if the plume is strong enough that "tiny" stops being true?

Weighing the ground from a plane
: **Core** · {span .gs-pb-sf .gs-pb-sf5}`Solid Earth` · Classic. A gravimeter on a survey aircraft hunts for buried ore bodies that change gravity by about 1 mGal. But gravity also weakens the higher you fly. How much per metre, and how badly can an altitude error of a few metres swamp the signal?

Volcanology (Bomb Range at Reykjanes)
: **Starter** · {span .gs-pb-sf .gs-pb-sf6}`Volcanoes & Hazards` · Problem. During the Reykjanes eruptions, authorities closed areas around the vents to hikers. Volcanic bombs fly farthest at the launch angle where $dR/d\theta = 0$ for $R = v^2 \sin 2\theta / g$. Find that angle, compute the range for plausible launch speeds, and decide where the closed zone should end.

Oceanography (Reading the Swell Forecast)
: **Practice** · {span .gs-pb-sf .gs-pb-sf2}`Oceans` · Problem. Organisers of a big-wave surf contest need two days' notice. A buoy far offshore reports 12-second swell. The dispersion relation $\omega^2 = gk\tanh(kh)$ cannot be solved for wavelength by algebra, so use Newton-Raphson, then compute when the swell reaches the beach.

Inverse Problems (Gradient Descent)
: **Practice** · {span .gs-pb-sf .gs-pb-sf5}`Solid Earth` · Problem. A town sits over limestone that can hide caves, and a gravity survey shows a small low. How deep is the cavity, and how big? Model it as a buried sphere and walk downhill on the misfit between predicted and measured gravity (gradient descent) until the model fits.

Hydrology (Peak Discharge)
: **Practice** · {span .gs-pb-sf .gs-pb-sf4}`Hydrology` · Problem. A storm is forecast, and the road along the river must close before the flood peaks. The storm hydrograph $Q(t) = Q_p \frac{t}{t_p} e^{1 - t/t_p}$ rises and falls. Set $dQ/dt = 0$ to find the peak time, and decide how early the road must shut.

(course-problem-bank-m7)=
### Module 7 · Accumulation and Subsurface

[The module](#course-maths-m7) · 6 problems

How much methane is in the plume?
: **Core** · {span .gs-pb-sf .gs-pb-sf0}`Methane & Remote Sensing` · Running example. The retrieval gives extra methane per square metre in every pixel. How much methane is in the whole plume, and how much crosses a line drawn downwind of the source each second?

The mountains with light roots
: **Core** · {span .gs-pb-sf .gs-pb-sf5}`Solid Earth` · Classic. You'd expect gravity to be strongest over the Himalaya, with all that rock underfoot. Once you subtract the pull of the mountains themselves, gravity there turns out weaker than normal. To see that you first need the pull of a slab of rock. How big is it?

Oceanography (Hydrostatic Pressure)
: **Starter** · {span .gs-pb-sf .gs-pb-sf2}`Oceans` · Problem. At the deepest point of the ocean, almost 11 km down, the pressure is over a thousand times what you feel at the surface. Integrate the density of seawater, which rises slightly with depth, to find the pressure at the bottom, and see how much the small density change matters.

Geophysics (Earth's Interior)
: **Practice** · {span .gs-pb-sf .gs-pb-sf5}`Solid Earth` · Problem. Nobody has been below a few kilometres, yet we know Earth has a dense iron core. A uniform sphere would have a moment of inertia of $0.4 MR^2$; Earth's is about $0.33 MR^2$. Integrate density over spherical shells to show what that number demands of the interior.

Hydrology (Will the Reservoir Hold?)
: **Practice** · {span .gs-pb-sf .gs-pb-sf4}`Hydrology` · Problem. 100 mm of rain falls on a catchment above a reservoir that is already nearly full. Integrate the storm hydrograph by parts to find the total volume heading downstream, $e Q_p t_p$, and decide whether the dam's spillway needs to open.

Iceland (Jökulhlaup Volume)
: **Practice** · {span .gs-pb-sf .gs-pb-sf4}`Hydrology` · Problem · Iceland. In 1996 an eruption under Vatnajökull melted ice into a subglacial lake that burst out and swept away bridges on Iceland's Ring Road. Integrate a jökulhlaup hydrograph to find how much water escaped, and compare it with a large lake.

(course-problem-bank-m8)=
### Module 8 · Measurement and Error

[The module](#course-maths-m8) · 6 problems

How sure is the leak rate?
: **Core** · {span .gs-pb-sf .gs-pb-sf0}`Methane & Remote Sensing` · Running example. The plume's emission rate comes out at, say, 500 kg/h. But the wind speed comes from a weather model, the methane map is noisy, and the effective wind $U_{\text{eff}}$ was calibrated on controlled releases. Is it 500 ± 50 or 500 ± 400?

Is the sea really rising?
: **Core** · {span .gs-pb-sf .gs-pb-sf2}`Oceans` · Classic. A tide gauge suggests sea level is climbing about 3 mm a year. But tides, storms and waves make each reading jump by tens of centimetres. How can a 3 mm signal be real, and how sure can we be of it?

Geochronology (How Old Is This Rock?)
: **Starter** · {span .gs-pb-sf .gs-pb-sf5}`Solid Earth` · Problem. Two lava flows at the foot of a volcano, one of which buried a village, are dated a few thousand years apart. The age is $t = \frac{1}{\lambda}\ln(1 + R)$, and the lab gives the isotope ratio to 1%. Propagate that error to the ages and decide whether the two flows could be one eruption.

Seismology (Revisiting the b-value)
: **Practice** · {span .gs-pb-sf .gs-pb-sf5}`Solid Earth` · Problem. Some studies read a falling b-value as a sign that stress is building before a large quake. Fit the Gutenberg-Richter line of Module 3 by least squares, with an uncertainty on $b$, for two halves of a catalogue, and decide whether the change is real or noise.

Hydrology (Rating Curves)
: **Practice** · {span .gs-pb-sf .gs-pb-sf4}`Hydrology` · Problem. During a flood nobody can wade in to measure discharge, so gauges record only water height. A rating curve, $Q = a h^c$, converts height to flow. Fit it as a straight line in log-log space from calm-day measurements, then ask how far you can trust it at flood heights you never measured.

Iceland (Inflation at Svartsengi)
: **Practice** · {span .gs-pb-sf .gs-pb-sf5}`Solid Earth` · Problem · Iceland. Between the Reykjanes eruptions, the ground near Svartsengi, home to a power plant and the Blue Lagoon, rose as magma collected below. Fit a line to the GNSS uplift and give the inflation rate with its uncertainty. When the rate changes, something is about to happen.

(course-problem-bank-m9)=
### Module 9 · Cyclicity and Climate

[The module](#course-maths-m9) · 6 problems

Stripes that look like plumes
: **Core** · {span .gs-pb-sf .gs-pb-sf0}`Methane & Remote Sensing` · Running example. Imaging spectrometers build a scene line by line, and small differences between detector elements leave faint stripes along the flight direction. Some stripes look just like plumes. How do you remove them without removing the methane?

The pacemaker of the ice ages
: **Core** · {span .gs-pb-sf .gs-pb-sf1}`Atmosphere & Climate` · Classic. For the last 800,000 years, ice ages have come and gone about every 100,000 years. Earth's orbit wobbles on cycles of about 23, 41 and 100 thousand years. In 1976, Hays, Imbrie and Shackleton made the case from a mud core off the ocean floor that the orbit sets the rhythm. How do you pull those cycles out of a noisy record?

Oceanography (Tidal Constituents)
: **Starter** · {span .gs-pb-sf .gs-pb-sf2}`Oceans` · Problem. The Bay of Fundy has the biggest tides on Earth, and boats can be stranded if the tide tables are wrong. Decompose a tide-gauge record into lunar ($M_2$) and solar ($S_2$) harmonics and predict next week's high and low waters.

Geodesy (Earth's Gravity Field)
: **Practice** · {span .gs-pb-sf .gs-pb-sf5}`Solid Earth` · Problem. The GRACE satellites measured tiny changes in Earth's gravity, enough to see aquifers being pumped dry. Global gravity fields are written in spherical harmonics, Fourier for a sphere. Expand a field and see how low degrees give Earth's flattening while high degrees show mountains, trenches and shrinking aquifers.

Iceland (A Year in Three Numbers)
: **Practice** · {span .gs-pb-sf .gs-pb-sf1}`Atmosphere & Climate` · Problem · Iceland. Reykjavík, on the coast, has mild winters and cool summers; inland Iceland swings much harder. Fit annual and semi-annual harmonics to both stations' temperatures and measure how much the ocean shrinks the seasonal swing.

Climate (El Niño with Wavelets)
: **Practice** · {span .gs-pb-sf .gs-pb-sf1}`Atmosphere & Climate` · Problem. El Niño warms the Pacific every few years, but some decades it is fierce, as in 1997–98, and some quiet. A single Fourier spectrum cannot say when. Use wavelets, short waves localised in time, to map the El Niño rhythm through the last century.

(course-problem-bank-m10)=
### Module 10 · Forces and Fields

[The module](#course-maths-m10) · 6 problems

Emissions from a box
: **Core** · {span .gs-pb-sf .gs-pb-sf0}`Methane & Remote Sensing` · Running example. Over the whole Permian, individual plumes blur into a broad methane haze. Can you still tell where it is coming from, and how much, from a daily methane map and the wind?

Earthquakes made by pumping water
: **Core** · {span .gs-pb-sf .gs-pb-sf6}`Volcanoes & Hazards` · Classic. In the 2010s Oklahoma went from a few felt quakes a year to hundreds, including a magnitude 5.8 in 2016. The cause was waste water injected deep underground, which added no tectonic force at all. How can water make a locked fault slip?

Tectonics (Triple Junctions)
: **Starter** · {span .gs-pb-sf .gs-pb-sf5}`Solid Earth` · Problem. In the Afar region of Ethiopia three plates meet and Africa is slowly tearing apart. At a triple junction the plate velocities must add to zero, $\mathbf{v}_A + \mathbf{v}_B + \mathbf{v}_C = \mathbf{0}$. Use vector addition to find the missing velocity and whether the junction is stable or migrating.

Geophysics (Finding Copper You Can't See)
: **Practice** · {span .gs-pb-sf .gs-pb-sf5}`Solid Earth` · Problem. An ore body sits 200 m under farmland with no trace at the surface. Push current into the ground: it flows along $\mathbf{E} = -\nabla V$, with $V = \rho I/(2\pi r)$ around the electrode, and bends toward conductive ore. Map the current and the apparent resistivity, and find where to drill.

Hydrology (Catchment Water Budget)
: **Practice** · {span .gs-pb-sf .gs-pb-sf4}`Hydrology` · Problem. A lake is falling year after year. Is it less rain, more evaporation, or farms pumping groundwater? The divergence theorem turns everything happening inside the catchment into the flow out through its boundary. Close the water budget and find the culprit.

Iceland (A Rift Pulling Apart)
: **Practice** · {span .gs-pb-sf .gs-pb-sf5}`Solid Earth` · Problem · Iceland. At Þingvellir you can walk in a valley between the North American and Eurasian plates. GNSS stations on both sides show it widening. Subtract their velocity vectors to measure how fast Iceland is pulling apart, in centimetres a year.

(course-problem-bank-m11)=
### Module 11 · Systems and Vibrations

[The module](#course-maths-m11) · 6 problems

Finding faint plumes in a busy scene
: **Core** · {span .gs-pb-sf .gs-pb-sf0}`Methane & Remote Sensing` · Running example. Desert soil, roads and well pads all reflect sunlight differently, and that variety can hide a weak plume. How do you pull a faint methane signal out of every pixel when the background keeps changing?

Why the earthquake picked its buildings
: **Core** · {span .gs-pb-sf .gs-pb-sf6}`Volcanoes & Hazards` · Classic. In the 1985 Mexico City earthquake, many mid-rise buildings collapsed while low and tall ones nearby survived. The soft old lake bed shook at one particular rhythm. Why did that doom buildings of one height?

Structural Geology (Stress Tensor)
: **Starter** · {span .gs-pb-sf .gs-pb-sf5}`Solid Earth` · Problem. Deep boreholes are drilled round but come out oval, because rock breaks where the squeeze is greatest. Diagonalise the $3 \times 3$ stress matrix: its eigenvalues are the principal stresses $\sigma_1, \sigma_2, \sigma_3$, and its eigenvectors predict which way the hole will break.

Seismology (Travel-Time Tomography)
: **Practice** · {span .gs-pb-sf .gs-pb-sf5}`Solid Earth` · Problem. Seismic waves slow down in hot rock, so travel times from thousands of earthquakes can map the hot plume under Yellowstone. Each ray's time is a sum of path length × slowness over grid cells, $G\mathbf{s} = \mathbf{t}$. Most cells are crossed by few rays, so regularise the system and see what the image can and cannot show.

Iceland (Unmixing a Glacial River)
: **Practice** · {span .gs-pb-sf .gs-pb-sf4}`Hydrology` · Problem · Iceland. A glacial river carries meltwater, geothermal spring water and rain, each with its own chemistry. Solve $A\mathbf{x} = \mathbf{b}$ with three tracers for each source's share, then compare summer and winter: how much of the river is volcano?

Satellite Attitude (Quaternions)
: **Practice** · {span .gs-pb-sf .gs-pb-sf0}`Methane & Remote Sensing` · Problem. To image a methane plume, a satellite must turn precisely toward it. Describing that turn with three angles can lock up, the problem Apollo engineers worried about. Quaternions, four-number cousins of complex numbers, rotate smoothly with no lock. Rotate a pointing vector both ways and compare.

(course-problem-bank-m12)=
### Module 12 · Networks, Grids and Meshes

[The module](#course-maths-m12) · 6 problems

Which facility is leaking?
: **Core** · {span .gs-pb-sf .gs-pb-sf0}`Methane & Remote Sensing` · Running example. A plume appears over a patch of the Permian crowded with well pads, compressor stations and pipelines. Which one is the source, and is the plume one connected blob or several?

Where does the rain go?
: **Core** · {span .gs-pb-sf .gs-pb-sf4}`Hydrology` · Classic. A storm hits a mountain range. Which valley does each raindrop end up in, and which river will carry the flood?

Hydrology (Thiessen Polygons)
: **Starter** · {span .gs-pb-sf .gs-pb-sf4}`Hydrology` · Problem. A catchment has five rain gauges scattered unevenly, and the flood model needs one rainfall total. Draw Voronoi (Thiessen) polygons around the gauges so each gauge speaks for the area nearest it, and see how much the total changes from a simple average.

Geomorphology (Horton's Laws)
: **Practice** · {span .gs-pb-sf .gs-pb-sf4}`Hydrology` · Problem. Count the streams in a river network by Strahler order and a pattern appears: each order has about the same ratio fewer streams than the one below. Measure Horton's ratio for a real basin; it is a geometric sequence from Module 3 hiding in a landscape.

Carbon Storage (Can the CO₂ Leak Out?)
: **Practice** · {span .gs-pb-sf .gs-pb-sf7}`Resources & Storage` · Problem. Stored CO₂ sits under cap rock crossed by fractures. Treat fractures as edges and intersections as nodes, then search for a connected path to the surface. In random networks the chance of a path jumps from almost zero to almost certain at a critical fracture density: find it.

Iceland (Where a Jökulhlaup Goes)
: **Practice** · {span .gs-pb-sf .gs-pb-sf4}`Hydrology` · Problem · Iceland. If an eruption under Vatnajökull melts the ice, which river carries the flood to the sea, and which bridges are in its way? Route flow over the glacier's elevation model with D8 and trace every possible path from the eruption site.

(course-problem-bank-m13)=
### Module 13 · Dynamic Processes

[The module](#course-maths-m13) · 6 problems

On, off, on: a leak's rhythm
: **Core** · {span .gs-pb-sf .gs-pb-sf0}`Methane & Remote Sensing` · Running example. Some Permian sources leak steadily; others switch on and off as valves stick, tanks fill and crews fix things. How do you describe a source that flickers, and what fraction of the time is it actually leaking?

Scandinavia is still rising
: **Core** · {span .gs-pb-sf .gs-pb-sf5}`Solid Earth` · Classic. The ice sheet melted more than 10,000 years ago, but parts of Sweden and Finland are still rising by up to about a centimetre a year. Harbours become fields. How much uplift is left, and when will it stop?

Volcanology (When Can You Walk on Lava?)
: **Starter** · {span .gs-pb-sf .gs-pb-sf6}`Volcanoes & Hazards` · Problem. In 1973 lava threatened to close the harbour at Heimaey, Iceland's main fishing port, and residents sprayed seawater on it for months. A fresh flow is about 1,100 °C and radiates heat ($\propto T^4$), so step its cooling with Runge-Kutta: when is the crust safe to walk on, and did the water plausibly help?

Seismology (Ray Tracing)
: **Practice** · {span .gs-pb-sf .gs-pb-sf5}`Solid Earth` · Problem. An earthquake shakes a city, and stations record when the waves arrive. To find where it started, trace rays back through a model of the crust by stepping the ray equations as ODEs, then adjust the source until predicted and recorded times agree.

Weather (Chaos and the Forecast Limit)
: **Practice** · {span .gs-pb-sf .gs-pb-sf1}`Atmosphere & Climate` · Problem. In 1961 Edward Lorenz restarted a weather simulation from rounded numbers and got a completely different forecast. Run the Lorenz equations from two starts that differ in the sixth decimal and watch them part ways. Estimate how long a forecast can stay useful.

Climate (Warming in the Pipeline)
: **Practice** · {span .gs-pb-sf .gs-pb-sf1}`Atmosphere & Climate` · Problem. If CO₂ stopped rising tomorrow, temperatures would keep climbing for a while as the oceans catch up. Solve $C\frac{dT}{dt} = F(t) - \lambda T$ for steadily rising forcing with an integrating factor and find how far warming lags behind equilibrium.

(course-problem-bank-m14)=
### Module 14 · Heat and Diffusion

[The module](#course-maths-m14) · 6 problems

The shape of a plume
: **Core** · {span .gs-pb-sf .gs-pb-sf0}`Methane & Remote Sensing` · Running example. Why is a methane plume long and thin on a windy day and a fat puff on a calm one? And can its shape tell you the emission rate, even when you can't see the source?

How thick is a tectonic plate?
: **Core** · {span .gs-pb-sf .gs-pb-sf5}`Solid Earth` · Classic. Plates are born hot and thin at mid-ocean ridges. 100 million years later they're about 100 km thick, cold and heavy enough to sink back into the mantle. How does the cold front creep down into the plate?

Permafrost (Ground Temperature)
: **Starter** · {span .gs-pb-sf .gs-pb-sf3}`Ice` · Problem. Buildings in permafrost towns stand on piles because the ground thaws on top each summer. Solve the heat equation with a yearly temperature cycle at the surface: the swing shrinks as $e^{-z/d}$ and arrives later with depth. How deep must the piles go to reach ground that never thaws?

Marine Geophysics (The Sinking Seafloor)
: **Practice** · {span .gs-pb-sf .gs-pb-sf2}`Oceans` · Problem. Ridge crests sit about 2.5 km deep, and 100-million-year-old ocean floor about 5.5 km. Integrate the contraction of the cooling plate over depth to show depth grows as $\sqrt{\text{age}}$, then test it against a real bathymetry map.

Iceland (The Grindavík Dike)
: **Practice** · {span .gs-pb-sf .gs-pb-sf6}`Volcanoes & Hazards` · Problem · Iceland. In November 2023 magma forced its way into a crack under Grindavík, and the town was evacuated. The rock beside a dike heats as the error-function solution predicts. How far into the rock does the heat reach in a week, a month, a year?

Geodynamics (Mantle Convection)
: **Practice** · {span .gs-pb-sf .gs-pb-sf5}`Solid Earth` · Problem. Heat a pot from below and nothing happens until, suddenly, it starts to churn. The Rayleigh number decides when a heated layer begins to convect. Compute it for Earth's mantle, then simulate rising plumes on a grid.

(course-problem-bank-m15)=
### Module 15 · Randomness, Hazard and Space

[The module](#course-maths-m15) · 6 problems

How much does the Permian leak in a year?
: **Core** · {span .gs-pb-sf .gs-pb-sf0}`Methane & Remote Sensing` · Running example. Satellites catch some leaks and miss others: small ones, short ones, ones that were off at overpass time. From an incomplete record of detections, how much methane does the basin really emit in a year, and how sure can we be?

Is the fault "overdue"?
: **Core** · {span .gs-pb-sf .gs-pb-sf6}`Volcanoes & Hazards` · Classic. A fault has produced a large earthquake about every 150 years on average. The last one was 120 years ago. What are the odds of one in the next 30 years, and does "overdue" mean anything?

Hydrology (Flood Frequency)
: **Starter** · {span .gs-pb-sf .gs-pb-sf4}`Hydrology` · Problem. A town has two '100-year floods' in ten years and residents ask whether the label was a lie. Fit Gumbel or Log-Pearson distributions to the river's annual peaks, find the 100-year flow, and work out how likely two such floods in a decade really are.

Iceland (Forecasting Reykjanes Eruptions)
: **Practice** · {span .gs-pb-sf .gs-pb-sf6}`Volcanoes & Hazards` · Problem · Iceland. Reykjanes has erupted again and again since 2021 after about 800 quiet years. Treat eruptions as a Poisson process for a first forecast, then use Bayes' theorem to update it when a new earthquake swarm starts. Why might the Poisson assumption be wrong here?

Geostatistics (Kriging and Radial Basis Functions)
: **Practice** · {span .gs-pb-sf .gs-pb-sf7}`Resources & Storage` · Problem. Kriging is named after Danie Krige, who estimated gold grades between drill holes in South African mines. Use a variogram to krige grades between holes, compare with smooth radial basis functions, and see which method admits how uncertain it is.

Self-Organised Criticality (Sandpiles)
: **Practice** · {span .gs-pb-sf .gs-pb-sf6}`Volcanoes & Hazards` · Problem. In 1987 Bak, Tang and Wiesenfeld dropped grains one by one onto a model sandpile, toppling any cell that grew too tall. The avalanches came in all sizes, following a power law like Gutenberg-Richter's. Run the sandpile and ask whether earthquakes might work the same way.

:::{admonition} Sources and status
:class: dropdown
From the artifact "Problem Bank: Maths for Earth Scientists", 4 December 2026, converted on 8 December 2026.
Every section of the artifact and all 96 problems are here.
Changed in conversion: the bank's filters by module, subfield, kind, level and the Iceland collection became the list grouped by module, with the other filters as labels on each problem; the coverage matrix became a live figure whose rows link to the modules; the demo problem became an exercise with its solution folded.
Not linked, because their pages are not on this site yet: nothing.
:::
