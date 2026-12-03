---
title: "One trace-gas source, from a scene to how often it leaks, rung by rung"
subtitle: "GeoStack · background · the role ladder · worked example: trace gas"
short_title: "Trace gas: scene to persistency"
description: "The role ladder climbed on one trace-gas source in four stages: retrieval, segmentation and quantification of one scene, then persistency over many scenes as a thinned marked point process. Methane is the instance; for another gas only the absorption, the conversion and the detection curves change. Every rung holds a piece of each stage, and persistency brings a second recipe whose unit of work is a facility, not a scene."
label: bg-role-ladder-trace-gas
date: "2026-12-03"
keywords: [role ladder, trace gas, methane, matched filter, plume segmentation, emission rate, persistency, point process, recipe]
---

+++ {"part": "abstract"}

The [role ladder](#bg-role-ladder) climbed on one trace-gas source, in the four stages of the [sources application](#app-sources): retrieve the gas in one scene, segment the plume, quantify the emission rate, and then, from many scenes, estimate how often the facility emits. Methane is the instance; for NO₂ or CO₂ only the absorption spectrum, the conversion to mass and the detection curves change, and every rung keeps its piece. The first three stages come from one notebook that runs in a second on a synthetic scene whose answer is known; persistency comes from `plumax.population`. The [ocean example](#bg-role-ladder-ocean) climbs the same ladder on a different science, with the same sections in the same order.

+++

:::{important} TL;DR: four stages, every rung
- **The nouns are the radiance cube, the covariance and the carrier.** The cube is (band, y, x) in µW cm⁻² sr⁻¹ nm⁻¹; Σ_y is (band, band); the `Scene` remembers its pixel size and attributes.
- **The covariance estimator is an adverb.** `LedoitWolf` and `SampleCovariance` plug into the same slot; swapping them moves the rate from 5.683 to 5.678 kg s⁻¹ and changes no other line.
- **The background is the noun phrase, fitted once and used twice.** The matched filter uses its solve, and the segmentation uses its noise level $\sigma_{\hat\alpha}$ as the threshold. That reuse is what the single notebook cell could not do.
- **Four sentences, four steps, two recipes.** `matched_filter`, `segment`, `emission_rate` and `fit_poisson_rate` are ④ algorithms; `MethaneRetrieval`, `PlumeSegmentation`, `EmissionRate` and `Persistency` wrap them as ⑤ steps; `plume_recipe` wires the first three into a graph per scene, and `persistency_recipe` runs the fourth per facility.
- **Persistency changes the unit of work.** It reads the catalogue that every scene adds to, including the overpasses that saw nothing, and fits how often the facility emits as a thinned marked Poisson process. Its pieces sit on the same rungs: the catalogue is a noun, the size distribution an adverb, each instrument's detection curve a noun phrase, the rate fit a sentence.
- **The recipe is data.** Saved as JSON and loaded back, it returns the same 5.68 kg s⁻¹, against a true 5.80.
:::

(bg-role-ladder-trace-gas-example)=
## The running example

:::{admonition} Running example: **A trace-gas source: radiance in, persistency out**
:class: seealso
The job from the [kinds and roles](../design/kinds_and_roles.md) design page, at a size that runs in a second. A hyperspectral scene holds a methane plume. A matched filter turns radiance into a methane enhancement, a threshold masks the plume, and the plume's mass and the wind give an emission rate. The scene is synthetic, so the true answer is known. Methane is the gas; for another, $\vect{k}$, $\kappa$ and the detection curves change and nothing else does. The scene's numbers differ from the plume in the [modeling-cycle examples](#bg-cycle-retrieval), which is a different scene. The persistency rows are the facility of the [third modeling-cycle example](#bg-cycle-persistency): illustrative, computed from the stated settings, and not from the notebook.

| Quantity | Symbol | Value | Unit |
|---|---|---|---|
| Scene | $\mat{Y}$ | 40 × 96 × 96 | band × row × col |
| Pixel size | $\Delta s$ | 60 | m |
| True plume | — | 197 pixels at 3 000 | ppm m |
| Filter noise | $\sigma_{\hat\alpha}$ | 435 | ppm m |
| Wind speed | $U$ | 3.5 | m s⁻¹ |
| True emission rate | $Q$ | 5.80 | kg s⁻¹ |
| Recovered emission rate | $\hat{Q}$ | 5.68 | kg s⁻¹ |
| Events per day (true); event duration | $\rho$; $t_\text{dur}$ | 2; 3 | day⁻¹; h |
| Event sizes: lognormal median; spread | — ; $\sigma_Q$ | 1 500; 1.1 | kg h⁻¹; — |
| Overpasses in a year; window each | $N_\text{window}$; $\vert w \vert$ | 120; 0.125 | —; day |
| Detection curve: midpoint; slope | $Q_{50}$; $\gamma_\text{det}$ | 500; 3 | kg h⁻¹; — |
| Mean detection probability | $P_\text{eff}$ | 0.811 | — |
| Detections in the year | $N_\text{det}$ | 24 | — |
| Rate posterior | $\rho$ | 2.04 ± 0.41 | day⁻¹ |
:::

(bg-role-ladder-trace-gas-problem)=
## The problem: a cell with no address

(fig-bg-role-ladder-trace-gas-problem)=
:::::::{div}
:class: gs-figure

::::::{div}
:class: gs-rltg-fig gs-rltg-f01

<span class="gs-rltg-title">One notebook cell, radiance in, emission rate out</span>

:::::{div}
:class: gs-rltg-cols

:::{div}
:class: gs-rltg-box gs-rltg-left gs-rltg-cell

<span class="gs-rltg-l">read the scene</span><span class="gs-rltg-l">fit mean and covariance</span><span class="gs-rltg-l">build the methane signature</span><span class="gs-rltg-l">filter every pixel</span>{span .gs-rltg-l}`threshold at $3\sigma_{\hat\alpha}$`<span class="gs-rltg-l">drop small blobs</span>{span .gs-rltg-l}`pixel area $\times$ mass $\times$ wind`
:::

::::{div}
:class: gs-rltg-side

:::{div}
:class: gs-rltg-box gs-rltg-dash gs-rltg-q3

<span class="gs-rltg-b">Reuse</span>{span .gs-rltg-l}`another script needs $\sigma_{\hat\alpha}$, the noise`<span class="gs-rltg-fx">Copy the cell.</span>
:::

:::{div}
:class: gs-rltg-box gs-rltg-dash gs-rltg-q3

<span class="gs-rltg-b">Swap</span><span class="gs-rltg-l">try a different covariance estimator</span><span class="gs-rltg-fx">Edit the middle of the cell.</span>
:::

:::{div}
:class: gs-rltg-box gs-rltg-dash gs-rltg-q3

<span class="gs-rltg-b">Save</span><span class="gs-rltg-l">rerun last month's settings exactly</span><span class="gs-rltg-fx">Which version of the cell?</span>
:::
::::
:::::
::::::

:::{div}
:class: gs-figcap

The job is right and the code works. What is missing is any answer to “where does each piece belong?”, so every piece belongs to this one cell.
:::
:::::::

```python
# Shapes: B = 40 bands; R × C = 96 × 96 pixels; P = R C pixels
spectra = radiance.reshape(40, -1).T
mean = spectra.mean(axis=0)
covariance = sklearn.covariance.LedoitWolf().fit(spectra).covariance_
target = -air_mass * absorption * mean
direction = np.linalg.solve(covariance, target)
enhancement = np.tensordot(direction, radiance - mean[:, None, None], axes=1)
enhancement /= target @ direction
noise = (target @ direction) ** -0.5
labels, count = scipy.ndimage.label(enhancement > 3 * noise)
...
emission = 3.5 * 6.56e-7 * 3600 * enhancement[plume].sum() / length
```

Every line is fine. The trouble is structural: the covariance estimator, the filter, the threshold rule and the settings are fused, so none can be used, replaced or recorded alone.

And the cell stops at one scene. The next question, how often does this facility emit and how much does the satellite miss, needs every scene, including the overpasses where nothing was seen. It cannot live in the cell at all. The rest of the page gives every piece of all four stages a rung.

(bg-role-ladder-trace-gas-ladder)=
## The ladder at a glance

Each rung with its grammar, one piece from the scene, and how it scales. The dashed line is the `jit` boundary.

(fig-bg-role-ladder-trace-gas-ladder)=
::::::::{div}
:class: gs-figure

:::::::{div}
:class: gs-scroll

::::::{div}
:class: gs-rltg-ladder

::::{div}
:class: gs-rltg-lrow gs-rltg-lhead

:::{div}
:class: gs-rltg-ln

<span class="gs-rltg-b">rung · grammar · running example</span>
:::

:::{div}
:class: gs-rltg-ln

<span class="gs-rltg-b">how it scales</span>
:::
::::

::::{div}
:class: gs-rltg-lrow

:::{div}
:class: gs-rltg-box gs-rltg-left gs-rltg-dash

<span class="gs-rltg-b">orchestration · not a rung</span><span class="gs-rltg-s">every new scene; every facility when its catalogue grows</span>
:::

:::{div}
:class: gs-rltg-ln

<span class="gs-rltg-l">Airflow, dask</span><span class="gs-rltg-l">scenes, facilities</span>
:::
::::

::::{div}
:class: gs-rltg-lrow

:::{div}
:class: gs-rltg-box gs-rltg-left gs-rltg-ex

<span class="gs-rltg-b">⑥ recipe · paragraph</span><span class="gs-rltg-cs">plume_recipe (per scene), persistency_recipe</span>
:::

:::{div}
:class: gs-rltg-ln

<span class="gs-rltg-l">two units of work</span>
:::
::::

::::{div}
:class: gs-rltg-lrow

:::{div}
:class: gs-rltg-box gs-rltg-left gs-rltg-ex

<span class="gs-rltg-b">⑤ step · sentence + settings</span><span class="gs-rltg-cs">MethaneRetrieval(…), …, Persistency(…)</span>
:::

:::{div}
:class: gs-rltg-ln

<span class="gs-rltg-l">one carrier per call</span>
:::
::::

:::{div}
:class: gs-rltg-sw

<span class="gs-rltg-l">carriers above · arrays below</span><span class="gs-rltg-swl"></span>{span .gs-rltg-b}`jit boundary: unwrap $\pi_\mathrm{cfg}$, compute, rewrap $\iota_\mathrm{cfg}$`
:::

::::{div}
:class: gs-rltg-lrow

:::{div}
:class: gs-rltg-box gs-rltg-left gs-rltg-in gs-rltg-hl

<span class="gs-rltg-b">④ algorithm · sentence</span><span class="gs-rltg-cs">matched_filter, …, fit_poisson_rate</span>
:::

:::{div}
:class: gs-rltg-ln gs-rltg-bar

<span class="gs-rltg-l">vectorised over pixels</span>
:::
::::

:::::{div}
:class: gs-rltg-lw

::::{div}
:class: gs-rltg-lrow

:::{div}
:class: gs-rltg-box gs-rltg-left gs-rltg-in gs-rltg-tgt

<span class="gs-rltg-b">③ model · noun phrase</span>{span .gs-rltg-s}`<span class="gs-rltg-c">Background</span> $(\gvect{\mu}_y, \gmat{\Sigma}_y)$, <span class="gs-rltg-c">InstrumentPOD</span>`
:::

:::{div}
:class: gs-rltg-ln gs-rltg-bar

<span class="gs-rltg-l">state built once</span>
:::
::::

::::{div}
:class: gs-rltg-lrow

:::{div}
:class: gs-rltg-box gs-rltg-left gs-rltg-in

<span class="gs-rltg-b">② strategy · adverb</span><span class="gs-rltg-cs">LedoitWolf, SigmaThreshold, LognormalMark</span>
:::

:::{div}
:class: gs-rltg-ln gs-rltg-bar

<span class="gs-rltg-l">settings only: swappable</span>
:::
::::

::::{div}
:class: gs-rltg-lrow

:::{div}
:class: gs-rltg-box gs-rltg-left gs-rltg-in

<span class="gs-rltg-b">① primitive · verb</span><span class="gs-rltg-cs">target_signature, pixel_area, compute_E_Pd</span>
:::

:::{div}
:class: gs-rltg-ln gs-rltg-bar

<span class="gs-rltg-l">NumPy, SciPy</span>
:::
::::

::::{div}
:class: gs-rltg-lrow

:::{div}
:class: gs-rltg-box gs-rltg-left gs-rltg-in

<span class="gs-rltg-b">⓪ structure · noun</span>{span .gs-rltg-s}`<span class="gs-rltg-c">radiance</span> <span class="gs-rltg-c">(band, y, x)</span>, $\gmat{\Sigma}_y$, <span class="gs-rltg-c">EmissionCatalog</span>`
:::

:::{div}
:class: gs-rltg-ln gs-rltg-bar

<span class="gs-rltg-l">the band axis</span>
:::
::::

::::{div}
:class: gs-rltg-lrow gs-rltg-lapply

:::{div}
:class: gs-rltg-ln

<span class="gs-rltg-sp"></span>
:::

:::{div}
:class: gs-rltg-ln

<span class="gs-rltg-fs">apply context</span>
:::
::::

::::{div}
:class: gs-rltg-lrow

:::{div}
:class: gs-rltg-box gs-rltg-left gs-rltg-set

<span class="gs-rltg-bo">setup · beside the ladder</span><span class="gs-rltg-cs">Background.fit(spectra), load_pod_calibrations(…)</span><span class="gs-rltg-s">builds ③’s state once: per scene, per campaign</span>
:::

:::{div}
:class: gs-rltg-ln

<span class="gs-rltg-l">outside the trace</span>
:::
::::
:::::
::::::
:::::::

:::{div}
:class: gs-figcap

Colour is the execution context: blue outside the trace, teal inside, amber built once. The dashed arrow is setup building the model's state.
:::
::::::::

The code below is NumPy, SciPy and scikit-learn, so that the notebook runs without JAX; its strategies and model are plain dataclasses where the stack uses equinox Modules, and `Scene` stands in for `GeoArray`. The `jit` boundary is where it would fall: everything below it takes arrays and numbers only.

The persistency pieces are from `plumax.population` at `290f31f`, the commit the [persistency explainer](#bg-cycle-persistency) uses, which is newer than the submodule pin. They are sketched with the same markers: `today` for a name that ships, `today*` where its arguments are sketched, `proposed` for a name that does not exist yet.

(bg-role-ladder-trace-gas-r0)=
## ⓪ Structure: the noun

What the verbs act on. It does nothing on its own; it records *what* something is. Here the nouns are the radiance cube, the covariance, and the scene that carries the cube with its pixel size and attributes.

(fig-bg-role-ladder-trace-gas-r0)=
:::::::{div}
:class: gs-figure

::::::{div}
:class: gs-rltg-fig gs-rltg-f03

:::::{div}
:class: gs-rltg-items

::::{div}
:class: gs-rltg-item

:::{div}
:class: gs-rltg-cube

<span class="gs-rltg-empty"></span>
:::

:::{div}
:class: gs-rltg-cap

<span class="gs-rltg-b">radiance</span><span class="gs-rltg-cs">(band, y, x)</span>{span .gs-rltg-s}`$\mathrm{\mu W\ cm^{-2}\ sr^{-1}\ nm^{-1}}$`
:::
::::

::::{div}
:class: gs-rltg-item

:::{div}
:class: gs-rltg-mat

<span class="gs-rltg-empty"></span>
:::

:::{div}
:class: gs-rltg-cap

{span .gs-rltg-b}`$\gmat{\Sigma}_y$`<span class="gs-rltg-s">remembers: symmetric, positive definite</span>
:::
::::

::::{div}
:class: gs-rltg-item

:::{div}
:class: gs-rltg-box gs-rltg-ex gs-rltg-scene

<span class="gs-rltg-ghost"></span>{span .gs-rltg-s}`$60\ \mathrm{m}$`<span class="gs-rltg-s">attrs</span>
:::

:::{div}
:class: gs-rltg-cap

<span class="gs-rltg-b">Scene</span><span class="gs-rltg-s">remembers: pixel size and what was measured</span>
:::
::::
:::::
::::::

:::{div}
:class: gs-figcap

Three nouns of the scene, each with the one fact it remembers.
:::
:::::::

| | |
|---|---|
| Kind | a Module, or a third-party array |
| How to tell | it is passed to things and does nothing on its own |
| In the job | the radiance cube (band, y, x); Σ_y (band, band); the `Scene` with its pixel size and attributes; for persistency, the event catalogue and the overpass windows |
| Goes wrong when | the scene computes its own enhancement on construction (a model in disguise) |

```python
# Shapes: B = 40 bands; R × C = 96 × 96 pixels; P = R C pixels

# user
@dataclasses.dataclass(frozen=True)
class Scene:
    """A small carrier: the numbers, the pixel size and the attributes."""

    data: np.ndarray
    pixel_m: float
    attrs: dict
```

**Persistency.** Its nouns are the catalogue of detected events, each with a time, a place and a posterior on its rate, and the list of overpass windows, which records the times the instrument looked and saw nothing.

```python
import plumax.population as pop

# Shapes: N_det detections; N_window overpass windows

# today (plumax)
# one event per detection: time, place, rate and its spread
catalog = pop.EmissionCatalog.from_events(events)              # → N_det events
# user
# the start of every overpass window, detection or not
window_starts = np.asarray(overpass_times)                      # (N_window,)
```

(bg-role-ladder-trace-gas-r1)=
## ① Primitive: the verb

One call on a noun, a plain function of arrays and numbers. It knows nothing of methane plumes or satellites: the radiance change per unit of methane, the area of a pixel, the connected pieces of a mask.

(fig-bg-role-ladder-trace-gas-r1)=
::::::{div}
:class: gs-figure

:::::{div}
:class: gs-rltg-fig gs-rltg-f04

::::{div}
:class: gs-rltg-row

:::{div}
:class: gs-rltg-box gs-rltg-in

{span .gs-rltg-b}`$\gvect{\mu}_y, \vect{k}$`<span class="gs-rltg-cs">(band,) each</span>
:::

<span class="gs-rltg-ar"></span>

:::{div}
:class: gs-rltg-box gs-rltg-in2 gs-rltg-hl gs-rltg-pill

{span .gs-rltg-l}`<span class="gs-rltg-c">target_signature</span>$(\gvect{\mu}_y, \vect{k}, \mathrm{AMF})$`{span .gs-rltg-s}`$\vect{t} = -\mathrm{AMF} (\vect{k} \odot \gvect{\mu}_y)$`
:::

<span class="gs-rltg-ar"></span>

:::{div}
:class: gs-rltg-box gs-rltg-in

{span .gs-rltg-b}`$\vect{t}$`<span class="gs-rltg-cs">(band,)</span>
:::
::::

{span .gs-rltg-note}`no state · $\mathcal{O}(\text{band})$ · knows radiance and absorption, nothing about plumes`
:::::

:::{div}
:class: gs-figcap

`target_signature` turns the mean spectrum and the absorption into the radiance change per ppm m of methane.
:::
::::::

| | |
|---|---|
| Kind | a function: pure, arrays in and out, parameters on every call |
| How to tell | it acts on a noun and takes no model |
| In the job | `target_signature`, `pixel_area`, `large_components` (with `scipy.ndimage.label` inside); for persistency, `compute_E_Pd` |
| Goes wrong when | a flag switches between two ways of computing it: that flag is an adverb waiting to be named |

```python
# user
def target_signature(
    mean: Float[np.ndarray, " band"],
    absorption: Float[np.ndarray, " band"],
    air_mass: float,
) -> Float[np.ndarray, " band"]:
    """Radiance change per ppm m of methane: t = −AMF (k ⊙ μ_y)."""
    # t = −AMF (k ⊙ μ_y)
    target = -air_mass * absorption * mean                    # (B,), (B,) → (B,)
    return target

# user
def pixel_area(pixel_m: float) -> float:
    """Area of one square pixel in m²: a = Δs²."""
    # a = Δs²
    area = pixel_m * pixel_m                                  # → ()
    return area

# user
def large_components(
    mask: Bool[np.ndarray, "y x"], min_pixels: int
) -> Bool[np.ndarray, "y x"]:
    """Keep connected pieces of at least N_min pixels: b_n = c_n 1[|K(n)| ≥ N_min]."""
    # K(n): the connected piece that holds pixel n
    labels, count = scipy.ndimage.label(mask)                 # (R, C) → (R, C)
    sizes = np.bincount(labels.ravel(), minlength=count + 1)  # (R, C) → (K + 1,)
    keep = sizes >= min_pixels                                # (K + 1,) → (K + 1,)
    # label 0 is the background, never a plume
    keep[0] = False
    # b_n = c_n 1[|K(n)| ≥ N_min]
    plume = keep[labels]                                      # (R, C) → (R, C)
    return plume
```

**Persistency.** Its verb is the mean probability of detection: how likely the instrument is to see an event, averaged over the event sizes $Q \in \mathbb{R}_{\ge 0}$ with density $p(Q)$, where $P_d(Q) \in [0, 1]$,

$$
P_\text{eff} = \mathbb{E}_{p(Q)}[P_d(Q)] = \int_0^\infty P_d(Q) p(Q) \mathrm{d}Q
$$ (eq-bg-role-ladder-trace-gas-pbar)

```python
# today* (plumax)
# P_eff = 𝔼_p(Q)[P_d(Q)] = ∫₀^∞ P_d(Q) p(Q) dQ, by quadrature in log Q
mean_detection = pop.compute_E_Pd(                               # → ()
    mu=np.log(1500.0), sigma=1.1, Q_50=500.0, k=3.0
)
```

`compute_E_Pd` uses a logistic curve in $Q$; with the log-logistic curve of the running example, $P_d(Q) = 1 / (1 + (Q_{50} / Q)^{\gamma_\text{det}})$, the same integral gives $P_\text{eff}$ = 0.811.

(bg-role-ladder-trace-gas-r2)=
## ② Strategy: the adverb

How something is done: settings only, never data. Two strategies that answer the same question are interchangeable, which is the point. Here the families are the covariance estimator and the threshold rule.

(fig-bg-role-ladder-trace-gas-r2)=
:::::::{div}
:class: gs-figure

::::::{div}
:class: gs-rltg-fig gs-rltg-f05

:::::{div}
:class: gs-rltg-tree

::::{div}
:class: gs-rltg-top

:::{div}
:class: gs-rltg-box gs-rltg-in gs-rltg-hl

<span class="gs-rltg-c">Background.fit(…, estimator=?)</span>{span .gs-rltg-s}`$\hat{\gmat{\Sigma}}_y =$ <span class="gs-rltg-c">estimator(spectra)</span>`
:::
::::

:::{div}
:class: gs-rltg-fork

<span class="gs-rltg-fk"></span>
:::

::::{div}
:class: gs-rltg-kids

:::{div}
:class: gs-rltg-box gs-rltg-in2

<span class="gs-rltg-c">LedoitWolf</span>{span .gs-rltg-s}`shrink towards $\bar{\sigma}^2 \mat{I}$`{span .gs-rltg-l}`$\hat{Q} = 5.683\ \mathrm{kg\ s^{-1}}$`
:::

:::{div}
:class: gs-rltg-box gs-rltg-in2

<span class="gs-rltg-c">SampleCovariance</span>{span .gs-rltg-s}`the plain sample $\gmat{\Sigma}_y$`{span .gs-rltg-l}`$\hat{Q} = 5.678\ \mathrm{kg\ s^{-1}}$`
:::
::::
:::::
::::::

:::{div}
:class: gs-figcap

Same algorithm, same statement of the filter; the estimator changes how Σ_y is estimated, and the rate moves in the third decimal.
:::
:::::::

| | |
|---|---|
| Kind | a Module whose fields are settings |
| How to tell | it holds no data from the scene, and a sibling can replace it |
| In the job | `LedoitWolf` and `SampleCovariance` for Σ_y; `SigmaThreshold(k=3)` for candidate pixels; for persistency, the size distribution (`LognormalMark` or a sibling) and the intensity family (`"constant"`, diurnal, …) |
| Goes wrong when | it keeps the fitted Σ_y (now it is a model), or the estimator is a string switch inside the filter, so nobody knows it is swappable |

```python
# user
@dataclasses.dataclass(frozen=True)
class LedoitWolf:
    """How to estimate Σ_y: shrink the sample covariance towards a scaled identity."""

    def __call__(
        self, spectra: Float[np.ndarray, "pixel band"]
    ) -> Float[np.ndarray, "band band"]:
        estimator = sklearn.covariance.LedoitWolf()
        fitted = estimator.fit(spectra)
        return fitted.covariance_                             # (P, B) → (B, B)

# user
@dataclasses.dataclass(frozen=True)
class SampleCovariance:
    """How to estimate Σ_y: the plain sample covariance."""

    def __call__(
        self, spectra: Float[np.ndarray, "pixel band"]
    ) -> Float[np.ndarray, "band band"]:
        return np.cov(spectra, rowvar=False)                  # (P, B) → (B, B)

# user
@dataclasses.dataclass(frozen=True)
class SigmaThreshold:
    """How to pick candidate pixels: above k noise levels."""

    k: float = 3.0

    def __call__(
        self, values: Float[np.ndarray, "y x"], noise: float
    ) -> Bool[np.ndarray, "y x"]:
        # c_n = 1[α̂_n > k σ_α̂]
        return values > self.k * noise                        # (R, C) → (R, C)
```

**Persistency.** Its adverbs say which family the event sizes follow and how the event rate varies in time. A mark holds only the scales of its priors; its parameters θ are passed at each call, so `LognormalMark` and `LognormalParetoMark` are siblings in the same slot.

```python
# today (plumax)
# p(Q; θ): lognormal event sizes; θ = {μ_Q, σ_Q} is passed at the call
mark = pop.LognormalMark()
# today (plumax)
# a sibling with a Pareto tail, for a few very large events
heavy_tail = pop.LognormalParetoMark()
```

:::{admonition} Running example
:class: seealso
With 40 bands and 9 216 pixels the sample covariance is well conditioned, so shrinkage changes little: 5.683 against 5.678 kg s⁻¹. With hundreds of bands and a small window the two part ways, and the choice becomes a real trade.
:::

(bg-role-ladder-trace-gas-r3)=
## ③ Model: the noun phrase

A noun with meaning and fitted state: not "a matrix" but "this scene's background", with its mean and covariance and the things only it can answer (solve with Σ_y, the noise of a filter built on it). It exists so that two algorithms can share the state.

(fig-bg-role-ladder-trace-gas-r3)=
::::::::{div}
:class: gs-figure

:::::::{div}
:class: gs-rltg-fig gs-rltg-f06

::::::{div}
:class: gs-rltg-row

:::{div}
:class: gs-rltg-box gs-rltg-set

<span class="gs-rltg-bo">setup</span><span class="gs-rltg-cs">Background.fit</span>
:::

<span class="gs-rltg-ar"></span>

:::{div}
:class: gs-rltg-box gs-rltg-in gs-rltg-hl gs-rltg-left gs-rltg-bgbox

<span class="gs-rltg-cb">Background</span>{span .gs-rltg-l}`$\gvect{\theta}$: estimator = LW`{span .gs-rltg-l}`$\gvect{\psi}$: $\gvect{\mu}_y$ <span class="gs-rltg-c">(band,)</span>`{span .gs-rltg-l}`$\gvect{\psi}$: $\gmat{\Sigma}_y$ <span class="gs-rltg-c">(band, band)</span>`
:::

:::::{div}
:class: gs-rltg-col

::::{div}
:class: gs-rltg-row gs-rltg-rowl

<span class="gs-rltg-ar"></span>

:::{div}
:class: gs-rltg-box gs-rltg-in2

{span .gs-rltg-l}`solve: $\gmat{\Sigma}_y^{-1}\vect{t}$`<span class="gs-rltg-cs">matched_filter</span>
:::
::::

::::{div}
:class: gs-rltg-row gs-rltg-rowl

<span class="gs-rltg-ar"></span>

:::{div}
:class: gs-rltg-box gs-rltg-in2

{span .gs-rltg-l}`noise: $\sigma_{\hat\alpha}$`<span class="gs-rltg-cs">segment</span>
:::
::::
:::::
::::::

<span class="gs-rltg-note">fitted once per scene, read by the filter and by the threshold</span>
:::::::

:::{div}
:class: gs-figcap

Fitted once per scene, read by the filter and by the threshold.
:::
::::::::

| | |
|---|---|
| Kind | a Module: the fit may do untraceable work; the calls afterwards are pure |
| How to tell | it means something ("this scene's background") and remembers something between calls |
| In the job | `Background` with μ_y (band,) and Σ_y (band, band); for persistency, one `InstrumentPOD` per instrument |
| Goes wrong when | the filter refits its own background on every call: then the segmentation cannot read the same $\sigma_{\hat\alpha}$, and the two stages drift apart |

```python
# user
@dataclasses.dataclass(frozen=True)
class Background:
    """What was fitted: the scene's mean spectrum μ_y and covariance Σ_y."""

    mean: np.ndarray
    covariance: np.ndarray

    @classmethod
    def fit(
        cls,
        spectra: Float[np.ndarray, "pixel band"],
        estimator: LedoitWolf | SampleCovariance = LedoitWolf(),
    ) -> Background:
        # μ_y,b = (1 / P) ∑_n y_nb
        mean = einx.mean("[pixel] band", spectra)             # (P, B) → (B,)
        # Σ_y, by the chosen strategy
        covariance = estimator(spectra)                       # (P, B) → (B, B)
        return cls(mean, covariance)

    def solve(self, vector: Float[np.ndarray, " band"]) -> Float[np.ndarray, " band"]:
        # s = Σ_y⁻¹ t
        return np.linalg.solve(self.covariance, vector)       # (B,) → (B,)

    def noise(self, target: Float[np.ndarray, " band"]) -> float:
        # σ_α̂ = (tᵀ Σ_y⁻¹ t)^(−1/2)
        direction = self.solve(target)                        # (B,) → (B,)
        precision = einx.dot("band, band ->", target, direction)  # → ()
        return float(precision) ** -0.5
```

**Persistency.** Its noun phrase is each instrument's detection curve: not "a sigmoid" but "this instrument's probability of seeing an event of size $Q$", with the midpoint and slope from its published calibration and how far to trust them. Setup reads it from a table once; the rate fit and the missed-mass estimate both use it.

```python
# today (plumax)
# P_d(Q) = 1 / (1 + (Q₅₀ / Q)^γ_det), with a prior on Q₅₀ of 0.2 on the log scale
pod = pop.InstrumentPOD(
    name="hyperspectral", model="log_logistic", q50=500.0, q50_std=0.2, slope=3.0
)
```

(bg-role-ladder-trace-gas-r4)=
## ④ Algorithm: the sentence

A method over models, written as a function: do this, to that, in this way. It takes the model as an argument, so it never refits anything. The matched filter, with background mean $\gvect{\mu}_y$, covariance $\gmat{\Sigma}_y$, target signature $\vect{t}$ and the radiance $\vect{y}_n$ of pixel $n$:

$$
\vect{s} = \gmat{\Sigma}_y^{-1} \vect{t}
$$ (eq-bg-role-ladder-trace-gas-s)

$$
\hat{\alpha}_n = \frac{\vect{s}^\top (\vect{y}_n - \gvect{\mu}_y)}{\vect{t}^\top \vect{s}}
$$ (eq-bg-role-ladder-trace-gas-y)

$$
\sigma_{\hat\alpha} = (\vect{t}^\top \vect{s})^{-1/2}
$$ (eq-bg-role-ladder-trace-gas-sigma)

**Where**

| Symbol | Meaning | Shape | Unit |
|---|---|---|---|
| $\vect{y}_n, \gvect{\mu}_y$ | radiance of pixel $n$; background mean | (band,) | µW cm⁻² sr⁻¹ nm⁻¹ |
| $\gmat{\Sigma}_y$ | background covariance | (band, band) | (µW cm⁻² sr⁻¹ nm⁻¹)² |
| $\vect{t}, \vect{s}$ | target signature; filter direction | (band,) | radiance per ppm m; its inverse-weighted form |
| $\hat{\alpha}_n, \sigma_{\hat\alpha}$ | methane enhancement of pixel $n$; its noise level | () | ppm m |

(fig-bg-role-ladder-trace-gas-r4)=
::::::::{div}
:class: gs-figure

:::::::{div}
:class: gs-rltg-fig gs-rltg-f07

::::::{div}
:class: gs-rltg-row gs-rltg-join3

:::::{div}
:class: gs-rltg-col

::::{div}
:class: gs-rltg-row gs-rltg-rowl

:::{div}
:class: gs-rltg-box gs-rltg-in

{span .gs-rltg-l}`⓪ radiance $\mat{Y}$`
:::

<span class="gs-rltg-ar gs-rltg-onlywide"></span>
::::

::::{div}
:class: gs-rltg-row gs-rltg-rowl

:::{div}
:class: gs-rltg-box gs-rltg-in

{span .gs-rltg-l}`① target $\vect{t}$`
:::

<span class="gs-rltg-ar gs-rltg-onlywide"></span>
::::

::::{div}
:class: gs-rltg-row gs-rltg-rowl

:::{div}
:class: gs-rltg-box gs-rltg-in

{span .gs-rltg-l}`③ <span class="gs-rltg-c">Background</span> $\gvect{\mu}_y, \gmat{\Sigma}_y$`
:::

<span class="gs-rltg-ar gs-rltg-onlywide"></span>
::::
:::::

<span class="gs-rltg-ar gs-rltg-onlynarrow"></span>

:::{div}
:class: gs-rltg-box gs-rltg-in gs-rltg-hl

<span class="gs-rltg-c">matched_filter</span><span class="gs-rltg-s">④ holds nothing</span>
:::

<span class="gs-rltg-ar"></span>

:::{div}
:class: gs-rltg-box gs-rltg-in

{span .gs-rltg-b}`$\hat{\gvect{\alpha}}$`{span .gs-rltg-s}`<span class="gs-rltg-c">(y, x)</span> $\mathrm{ppm\ m}$`
:::
::::::

{span .gs-rltg-note}`② enters through ③: the estimator chose $\gmat{\Sigma}_y$, the filter only uses it`
:::::::

:::{div}
:class: gs-figcap

Every input of `matched_filter` sits on a lower rung; the algorithm itself holds nothing.
:::
::::::::

| | |
|---|---|
| Kind | a function |
| How to tell | it takes a model and holds nothing; a primitive acts on a noun, an algorithm takes a model (`pixel_area` is ①, `matched_filter` is ④) |
| In the job | `matched_filter`, `segment`, `emission_rate`; for persistency, `fit_poisson_rate`, or the full thinned marked Poisson process (`tmtpp_iw_model`) |
| Goes wrong when | it fits its own background inside, or grows a keyword flag for the estimator |

```python
# user
def matched_filter(
    radiance: Float[np.ndarray, "band y x"],
    background: Background,
    target: Float[np.ndarray, " band"],
) -> Float[np.ndarray, "y x"]:
    """Methane enhancement per pixel: α̂_n = sᵀ (y_n − μ_y) / (tᵀ s), s = Σ_y⁻¹ t."""
    # s = Σ_y⁻¹ t
    direction = background.solve(target)                      # (B,) → (B,)
    # tᵀ s
    normalisation = einx.dot("band, band ->", target, direction)  # → ()
    # r_n = y_n − μ_y
    residual = einx.subtract(                                 # (B, R, C) → (B, R, C)
        "band y x, band -> band y x", radiance, background.mean
    )
    # sᵀ r_n
    projection = einx.dot("band, band y x -> y x", direction, residual)  # → (R, C)
    # α̂_n = sᵀ r_n / (tᵀ s)
    enhancement = projection / normalisation                  # (R, C) → (R, C)
    return enhancement

# user
def segment(
    values: Float[np.ndarray, "y x"],
    noise: float,
    rule: SigmaThreshold,
    min_pixels: int,
) -> Bool[np.ndarray, "y x"]:
    """Plume mask: candidates by the rule, then only the large pieces."""
    # c_n = 1[α̂_n > k σ_α̂]
    candidates = rule(values, noise)                          # (R, C) → (R, C)
    # b_n = c_n 1[|K(n)| ≥ N_min]
    plume = large_components(candidates, min_pixels)          # (R, C) → (R, C)
    return plume

# user
def emission_rate(
    values: Float[np.ndarray, "y x"],
    plume: Bool[np.ndarray, "y x"],
    area: float,
    wind: float,
    kappa: float,
) -> float:
    """Emission rate from the plume's mass and the wind: Q = U κ a ∑ b α̂ / L."""
    # L = (a ∑_n b_n)^(1/2)
    length = (area * np.count_nonzero(plume)) ** 0.5          # → ()
    # ∑_n b_n α̂_n
    total = float(np.sum(values, where=plume))                # (R, C) → ()
    # Q = U κ a ∑_n b_n α̂_n / L
    rate = wind * kappa * area * total / length               # → ()
    return rate
```

**Persistency.** Its sentence counts the detections against the time the instrument looked, discounted by how likely it was to see an event. With a constant rate, sizes from the mark and a $\mathrm{Gamma}(a_0, b_0)$ with $a_0, b_0 \in \mathbb{R}_{>0}$ prior, the posterior on the rate is conjugate ([persistency explainer](#bg-cycle-persistency)):

$$
\rho \mid N_\text{det} \sim \mathrm{Gamma}(a_0 + N_\text{det}, b_0 + N_\text{window} \vert w \vert P_\text{eff})
$$ (eq-bg-role-ladder-trace-gas-rate)

```python
# today* (plumax)
# ρ | N_det ~ Gamma(a₀ + N_det, b₀ + N_window |w| P_eff): the effective exposure is the time looked × P_eff
rate = pop.fit_poisson_rate(                                     # Gamma(25, 12.26)
    catalog,
    area=1.0,
    # N_window |w| P_eff, with the log-logistic P_eff = 0.811 of the running example
    duration=120 * 0.125 * 0.811,
    prior_shape=1.0,
    prior_rate=0.1,
)
```

With 24 detections this gives ρ = 2.04 ± 0.41 events per day, around a true 2. When the rate varies through the day, or the sizes have to be learned with it, the same sentence is the full thinned marked Poisson process, sampled with NUTS (`tmtpp_iw_model`); the [persistency explainer](#bg-cycle-persistency) derives both.

(bg-role-ladder-trace-gas-r5)=
## ⑤ Step: a sentence with its own settings

One transformation of real data, ready to chain. It has three parts: unwrap the carrier into arrays, call down the ladder, wrap the result as a carrier again. Its constructor arguments are its settings, and they are plain values, so they can be written to JSON.

(fig-bg-role-ladder-trace-gas-r5)=
:::::::{div}
:class: gs-figure

::::::{div}
:class: gs-rltg-fig gs-rltg-f08

:::::{div}
:class: gs-rltg-outer

::::{div}
:class: gs-rltg-ohead

<span class="gs-rltg-ct">⑤ MethaneRetrieval</span>

:::{div}
:class: gs-rltg-chip

{span .gs-rltg-l}`$\mathrm{cfg}$ =`<span class="gs-rltg-c">{"estimator": "ledoit_wolf"}</span>
:::
::::

::::{div}
:class: gs-rltg-row

:::{div}
:class: gs-rltg-box gs-rltg-ex2

<span class="gs-rltg-l">Scene</span><span class="gs-rltg-cs">radiance</span>
:::

:::{div}
:class: gs-rltg-arw

{span .gs-rltg-s}`$\pi_\mathrm{cfg}$`<span class="gs-rltg-ar"></span>
:::

:::{div}
:class: gs-rltg-box gs-rltg-in gs-rltg-hl

<span class="gs-rltg-s">arrays only</span><span class="gs-rltg-l">fit · signature · filter</span><span class="gs-rltg-s">rungs ⓪ to ④</span>
:::

:::{div}
:class: gs-rltg-arw

{span .gs-rltg-s}`$\iota_\mathrm{cfg}$`<span class="gs-rltg-ar"></span>
:::

:::{div}
:class: gs-rltg-box gs-rltg-ex2

<span class="gs-rltg-l">Scene</span>{span .gs-rltg-s}`$\hat{\gvect{\alpha}}$, with $\sigma_{\hat\alpha}$`
:::
::::

{span .gs-rltg-note}`absorption and air mass come from the scene’s attrs, not from $\mathrm{cfg}$`
:::::
::::::

:::{div}
:class: gs-figcap

The config never reaches the algorithm: $\mathrm{cfg} \to \gvect{\theta}$ happens in the step, as in {eq}`eq-bg-role-ladder-step`.
:::
:::::::

| | |
|---|---|
| Kind | an Operator; its config round-trips through JSON |
| How to tell | it carries its own settings and runs alone in a notebook or inside a recipe |
| In the job | `MethaneRetrieval`, `PlumeSegmentation`, `EmissionRate`; for persistency, `Persistency` (proposed) |
| Goes wrong when | the second input of `EmissionRate` (the mask) is a constructor field: then a graph cannot wire it |

```python
ESTIMATORS = {"ledoit_wolf": LedoitWolf, "sample": SampleCovariance}

# user
class MethaneRetrieval(pipekit_ops.Operator):
    """Step: radiance scene → enhancement scene, with its noise in the attrs."""

    def __init__(self, *, estimator: str = "ledoit_wolf") -> None:
        self.estimator = estimator

    def _apply(self, scene: Scene) -> Scene:
        # --- unwrap: arrays and numbers out of the carrier ---
        spectra = einx.id("band y x -> (y x) band", scene.data)   # (B, R, C) → (P, B)
        absorption = scene.attrs["absorption"]
        air_mass = scene.attrs["air_mass"]
        # --- compute: ② strategy, ③ model, ① primitive, ④ algorithm ---
        strategy = ESTIMATORS[self.estimator]()
        background = Background.fit(spectra, strategy)
        target = target_signature(background.mean, absorption, air_mass)
        values = matched_filter(scene.data, background, target)   # → (R, C)
        # --- rewrap: a carrier again, σ_α̂ carried for the next step ---
        attrs = {"noise_ppm_m": background.noise(target)}
        return Scene(values, scene.pixel_m, attrs)

# user
class PlumeSegmentation(pipekit_ops.Operator):
    """Step: enhancement scene → plume mask."""

    def __init__(self, *, k: float = 3.0, min_pixels: int = 20) -> None:
        self.k = k
        self.min_pixels = min_pixels

    def _apply(self, enhancement: Scene) -> Scene:
        noise = enhancement.attrs["noise_ppm_m"]
        rule = SigmaThreshold(self.k)
        plume = segment(enhancement.data, noise, rule, self.min_pixels)
        return Scene(plume, enhancement.pixel_m, {})

# user
class EmissionRate(pipekit_ops.Operator):
    """Step: enhancement and mask → emission rate in kg s⁻¹."""

    def __init__(self, *, wind_m_s: float = 3.5, kappa: float = 6.56e-7) -> None:
        self.wind_m_s = wind_m_s
        self.kappa = kappa

    def _apply(self, enhancement: Scene, plume: Scene) -> float:
        area = pixel_area(enhancement.pixel_m)
        return emission_rate(
            enhancement.data, plume.data, area, self.wind_m_s, self.kappa
        )
```

**Persistency.** No step exists for it yet. Sketched, it unwraps the catalogue and the windows, calls the rate fit, and returns a record of the rate and the metrics built on it. The windows are a call argument, not a field, so a graph can wire them.

```python
# proposed (plumax population step)
class Persistency(pipekit_ops.Operator):
    """Step: event catalogue and overpass windows → rate posterior and metrics."""

    def __init__(self, *, mark: str = "lognormal", window_days: float = 0.125) -> None:
        self.mark = mark
        self.window_days = window_days

    def _apply(self, catalog, window_starts, pods) -> dict:
        # --- unwrap: counts and exposure out of the carriers ---
        # --- compute: ① P_eff from ③ the pods and ② the mark, then ④ the rate fit ---
        # --- rewrap: ρ, its interval, the wait time and the missed mass ---
        ...
```

(bg-role-ladder-trace-gas-r6)=
## ⑥ Recipe: the paragraph

Steps in order, making one job from source to product. It contains no computation of its own. Because it holds only steps and their settings, it exists in two forms: code, and data.

(fig-bg-role-ladder-trace-gas-r6)=
:::::::::{div}
:class: gs-figure

::::::::{div}
:class: gs-rltg-fig gs-rltg-f09

:::::::{div}
:class: gs-rltg-dagbox

<span class="gs-rltg-ct">plume_recipe · per scene</span>

::::::{div}
:class: gs-rltg-dag

::::{div}
:class: gs-rltg-ctr

:::{div}
:class: gs-rltg-box gs-rltg-ex2

<span class="gs-rltg-l">scene (input)</span>
:::
::::

:::{div}
:class: gs-rltg-ctr

<span class="gs-rltg-dn"></span>
:::

::::{div}
:class: gs-rltg-ctr

:::{div}
:class: gs-rltg-box gs-rltg-ex gs-rltg-hl

<span class="gs-rltg-c">MethaneRetrieval</span>
:::
::::

:::{div}
:class: gs-rltg-fork gs-rltg-fork2

<span class="gs-rltg-fk"></span>{span .gs-rltg-fl}`$\hat{\gvect{\alpha}}$`{span .gs-rltg-fr}`$\hat{\gvect{\alpha}}, \sigma_{\hat\alpha}$`
:::

:::::{div}
:class: gs-rltg-trio

:::{div}
:class: gs-rltg-box gs-rltg-ex

<span class="gs-rltg-c">PlumeSegmentation</span>
:::

:::{div}
:class: gs-rltg-maskar

<span class="gs-rltg-s">mask</span><span class="gs-rltg-hr"></span>
:::

::::{div}
:class: gs-rltg-erc

:::{div}
:class: gs-rltg-box gs-rltg-ex

<span class="gs-rltg-c">EmissionRate</span>
:::

<span class="gs-rltg-dn"></span>

:::{div}
:class: gs-rltg-box gs-rltg-ex2

{span .gs-rltg-l}`$Q$ and its posterior`
:::
::::
:::::
::::::
:::::::

:::::{div}
:class: gs-rltg-tail

:::{div}
:class: gs-rltg-ln gs-rltg-tl

<span class="gs-rltg-s">one event per detection; an empty overpass otherwise</span>
:::

:::{div}
:class: gs-rltg-tmid

<span class="gs-rltg-sp"></span>
:::

::::{div}
:class: gs-rltg-erc

<span class="gs-rltg-dn"></span>

:::{div}
:class: gs-rltg-box gs-rltg-ex2 gs-rltg-hl

<span class="gs-rltg-l">EmissionCatalog of the facility</span>
:::
::::
:::::

:::::{div}
:class: gs-rltg-dagbox gs-rltg-dagbox2

<span class="gs-rltg-ct">persistency_recipe · per facility</span>

::::{div}
:class: gs-rltg-ins3

:::{div}
:class: gs-rltg-box gs-rltg-ex2

<span class="gs-rltg-l">catalogue</span>
:::

:::{div}
:class: gs-rltg-box gs-rltg-ex2

<span class="gs-rltg-l">overpass windows</span>
:::

:::{div}
:class: gs-rltg-box gs-rltg-ex2 gs-rltg-faint

<span class="gs-rltg-l">pods (setup)</span>
:::
::::

:::{div}
:class: gs-rltg-join

<span class="gs-rltg-hd"></span>
:::

::::{div}
:class: gs-rltg-ctr

:::{div}
:class: gs-rltg-box gs-rltg-ex gs-rltg-hl

<span class="gs-rltg-c">Persistency</span>
:::
::::

{span .gs-rltg-note}`$\rho$, its interval, the wait time, the missed mass`
:::::

<span class="gs-rltg-note">two graphs: the first runs once per scene, the second once per facility</span>
::::::::

:::{div}
:class: gs-figcap

Two graphs. `plume_recipe` is a graph, not a chain, because the enhancement feeds two steps; `persistency_recipe` runs once per facility on what many scenes wrote.
:::
:::::::::

| | |
|---|---|
| Kind | an Operator; as data, `pipekit_ops.dumps` / `loads` |
| How to tell | it holds steps and settings only, and can be saved without any data |
| In the job | `plume_recipe`: retrieval, segmentation and quantification in one graph, per scene; `persistency_recipe`, per facility |
| Goes wrong when | a threshold is computed between two steps in the notebook instead of inside a step, so the saved recipe cannot reproduce it |

```python
# user
def plume_recipe(
    *, k: float = 3.0, estimator: str = "ledoit_wolf"
) -> pipekit_ops.Graph:
    """Recipe: retrieval, segmentation and quantification, wired into one job."""
    # today (pipekit)
    scene_in = pipekit_ops.Input("scene")
    enhancement = MethaneRetrieval(estimator=estimator)(scene_in)
    plume = PlumeSegmentation(k=k)(enhancement)
    emission = EmissionRate()(enhancement, plume)
    # today (pipekit)
    return pipekit_ops.Graph(
        inputs={"scene": scene_in}, outputs={"emission": emission}
    )
```

**Persistency.** It is a second recipe, not a fourth step in the first, because its input is not a scene: it is the catalogue that many runs of `plume_recipe` have filled, and the list of every overpass.

```python
# proposed (plumax population step)
def persistency_recipe(*, mark: str = "lognormal") -> pipekit_ops.Graph:
    """Recipe: how often one facility emits, from its catalogue and overpasses."""
    # today (pipekit)
    catalog_in = pipekit_ops.Input("catalog")
    windows_in = pipekit_ops.Input("windows")
    pods_in = pipekit_ops.Input("pods")
    summary = Persistency(mark=mark)(catalog_in, windows_in, pods_in)
    # today (pipekit)
    return pipekit_ops.Graph(
        inputs={"catalog": catalog_in, "windows": windows_in, "pods": pods_in},
        outputs={"persistency": summary},
    )
```

(bg-role-ladder-trace-gas-setup)=
## Setup: beside the ladder

Setup builds state before anything is computed, outside `jit`. For one scene that is the background fit, plus the two attributes the target signature needs. For persistency it is each instrument's detection curve, read once from the campaign's calibration table.

(fig-bg-role-ladder-trace-gas-setup)=
::::::::{div}
:class: gs-figure

:::::::{div}
:class: gs-rltg-fig gs-rltg-f10

::::::{div}
:class: gs-rltg-row gs-rltg-top2

:::{div}
:class: gs-rltg-box gs-rltg-set

<span class="gs-rltg-bo">setup · per scene</span><span class="gs-rltg-s">NumPy, scikit-learn</span><span class="gs-rltg-s">float64, concrete</span>
:::

:::::{div}
:class: gs-rltg-col

::::{div}
:class: gs-rltg-row gs-rltg-rowl

<span class="gs-rltg-ar"></span>

:::{div}
:class: gs-rltg-box gs-rltg-in gs-rltg-left

{span .gs-rltg-l}`③ <span class="gs-rltg-c">Background</span> $\gvect{\mu}_y, \gmat{\Sigma}_y$ (LedoitWolf)`
:::
::::

::::{div}
:class: gs-rltg-row gs-rltg-rowl

<span class="gs-rltg-ar"></span>

:::{div}
:class: gs-rltg-box gs-rltg-in2 gs-rltg-left

{span .gs-rltg-l}`attrs: absorption $\vect{k}$, per band`
:::
::::

::::{div}
:class: gs-rltg-row gs-rltg-rowl

<span class="gs-rltg-ar"></span>

:::{div}
:class: gs-rltg-box gs-rltg-in2 gs-rltg-left

{span .gs-rltg-l}`attrs: air mass $\mathrm{AMF}$, from geometry`
:::
::::
:::::
::::::

::::::{div}
:class: gs-rltg-row gs-rltg-top2

:::{div}
:class: gs-rltg-box gs-rltg-set

<span class="gs-rltg-bo">setup · per campaign</span><span class="gs-rltg-s">a calibration table</span>
:::

:::::{div}
:class: gs-rltg-col

::::{div}
:class: gs-rltg-row gs-rltg-rowl

<span class="gs-rltg-ar"></span>

:::{div}
:class: gs-rltg-box gs-rltg-in gs-rltg-left

{span .gs-rltg-l}`③ <span class="gs-rltg-c">InstrumentPOD</span> per instrument $(Q_{50}, \gamma_\text{det})$`
:::
::::
:::::
::::::

<span class="gs-rltg-note">built before anything runs · shared by two stages · never refit under a trace</span>
:::::::

:::{div}
:class: gs-figcap

Built before anything runs, shared by two stages, never refit under a trace.
:::
::::::::

In the notebook the fit runs inside `MethaneRetrieval._apply`, to keep the file short, and the step hands $\sigma_{\hat\alpha}$ to the next step through the scene's attributes. In the stack the fit is setup: `Background.fit` runs once per scene, outside the trace, and the fitted `Background` is passed in, as the ocean example does with its observation plan. The roles do not change; only where the call sits does.

```python
# today (plumax)
# each instrument's published (Q₅₀, γ_det), read once; the table is the campaign's record
pods = pop.load_pod_calibrations("pod_calibrations.yaml")       # → K instruments
```

(bg-role-ladder-trace-gas-orch)=
## Orchestration: above the ladder

Orchestration runs two units of work. Per scene, `plume_recipe` runs on every new EMIT scene; a failed scene is retried; each detection is written to the facility's catalogue as an event, and every overpass, empty or not, to its list of windows. Per facility, `persistency_recipe` reruns whenever its catalogue changes.

(fig-bg-role-ladder-trace-gas-orch)=
::::::{div}
:class: gs-figure

:::::{div}
:class: gs-rltg-fig gs-rltg-f11

<span class="gs-rltg-title">per scene · plume_recipe</span>

::::{div}
:class: gs-rltg-line

:::{div}
:class: gs-rltg-box gs-rltg-ex2

<span class="gs-rltg-l">scene 1</span>
:::

:::{div}
:class: gs-rltg-box gs-rltg-ex2

<span class="gs-rltg-l">scene 2</span>
:::

:::{div}
:class: gs-rltg-box gs-rltg-ex2 gs-rltg-dash2

<span class="gs-rltg-l">retry</span>
:::

:::{div}
:class: gs-rltg-box gs-rltg-ex2

<span class="gs-rltg-l">scene 4</span>
:::

:::{div}
:class: gs-rltg-box gs-rltg-ex2

<span class="gs-rltg-l">scene 5</span>
:::
::::

:::{div}
:class: gs-rltg-dna

<span class="gs-rltg-dn"></span><span class="gs-rltg-dnl">each adds an event, or an empty overpass</span>
:::

::::{div}
:class: gs-rltg-ctr

:::{div}
:class: gs-rltg-box gs-rltg-pl gs-rltg-hl

<span class="gs-rltg-l">the facility’s catalogue</span>
:::
::::

:::{div}
:class: gs-rltg-dna

<span class="gs-rltg-dn"></span><span class="gs-rltg-dnl">when it changes</span>
:::

<span class="gs-rltg-title">per facility · persistency_recipe</span>

::::{div}
:class: gs-rltg-ctr

:::{div}
:class: gs-rltg-box gs-rltg-ex gs-rltg-hl

<span class="gs-rltg-l">fit how often it emits</span>
:::
::::

<span class="gs-rltg-note">a failed scene is retried; every result is stored with the config that made it</span>
:::::

:::{div}
:class: gs-figcap

Two recipes, two units of work: a scene, then a facility.
:::
::::::

The catalogue is the hand-off between the two. Each quantified plume becomes one event:

```python
# today* (plumax)
# one event per detection, from the quantification posterior
event = pop.event_from_posterior(
    posterior, x=source_x, y=source_y, time=overpass_time, tier="II", instrument="EMIT"
)
```

In the notebook `EmissionRate` returns a number, not a posterior; the [quantification explainer](#bg-cycle-quantification) builds the posterior this call takes.

(bg-role-ladder-trace-gas-pieces)=
## Every piece of the scene on its rung

(fig-bg-role-ladder-trace-gas-grid)=
:::::::{div}
:class: gs-figure

::::::{div}
:class: gs-scroll

:::::{div}
:class: gs-rltg-grid

::::{div}
:class: gs-rltg-gr gs-rltg-ghead

:::{div}
:class: gs-rltg-hc gs-rltg-c2

<span class="gs-rltg-s">retrieval</span>
:::

:::{div}
:class: gs-rltg-hc gs-rltg-c3

<span class="gs-rltg-s">segmentation</span>
:::

:::{div}
:class: gs-rltg-hc gs-rltg-c4

<span class="gs-rltg-s">quantification</span>
:::

:::{div}
:class: gs-rltg-hc gs-rltg-c5

<span class="gs-rltg-s">persistency</span>
:::
::::

::::{div}
:class: gs-rltg-gr 

<span class="gs-rltg-rl">⑥ recipe</span>

:::{div}
:class: gs-rltg-box gs-rltg-c2w3 gs-rltg-ex

<span class="gs-rltg-c">plume_recipe (per scene)</span>
:::

:::{div}
:class: gs-rltg-box gs-rltg-c5 gs-rltg-ex

<span class="gs-rltg-c">persistency_recipe</span>
:::
::::

::::{div}
:class: gs-rltg-gr 

<span class="gs-rltg-rl">⑤ step</span>

:::{div}
:class: gs-rltg-box gs-rltg-c2 gs-rltg-ex

<span class="gs-rltg-c">MethaneRetrieval</span>
:::

:::{div}
:class: gs-rltg-box gs-rltg-c3 gs-rltg-ex

<span class="gs-rltg-c">PlumeSegmentation</span>
:::

:::{div}
:class: gs-rltg-box gs-rltg-c4 gs-rltg-ex

<span class="gs-rltg-c">EmissionRate</span>
:::

:::{div}
:class: gs-rltg-box gs-rltg-c5 gs-rltg-ex

<span class="gs-rltg-c">Persistency</span>
:::
::::

:::{div}
:class: gs-rltg-jit

<span class="gs-rltg-swl"></span>
:::

::::{div}
:class: gs-rltg-gr 

<span class="gs-rltg-rl">④ algorithm</span>

:::{div}
:class: gs-rltg-box gs-rltg-c2 gs-rltg-in

<span class="gs-rltg-c">matched_filter</span>
:::

:::{div}
:class: gs-rltg-box gs-rltg-c3 gs-rltg-in

<span class="gs-rltg-c">segment</span>
:::

:::{div}
:class: gs-rltg-box gs-rltg-c4 gs-rltg-in

<span class="gs-rltg-c">emission_rate</span>
:::

:::{div}
:class: gs-rltg-box gs-rltg-c5 gs-rltg-in

<span class="gs-rltg-c">fit_poisson_rate</span>
:::
::::

::::{div}
:class: gs-rltg-gr 

<span class="gs-rltg-rl">③ model</span>

:::{div}
:class: gs-rltg-box gs-rltg-c2 gs-rltg-in

<span class="gs-rltg-c">Background</span>
:::

:::{div}
:class: gs-rltg-elb gs-rltg-c3

<span class="gs-rltg-elh"></span>{span .gs-rltg-elbl}`$\sigma_{\hat\alpha}$: fitted once, used twice`
:::

:::{div}
:class: gs-rltg-box gs-rltg-c5 gs-rltg-in gs-rltg-upar

<span class="gs-rltg-c">InstrumentPOD</span>
:::
::::

::::{div}
:class: gs-rltg-gr 

<span class="gs-rltg-rl">② strategy</span>

:::{div}
:class: gs-rltg-box gs-rltg-c2 gs-rltg-in

<span class="gs-rltg-c">LedoitWolf</span>
:::

:::{div}
:class: gs-rltg-box gs-rltg-c3 gs-rltg-in

<span class="gs-rltg-c">SigmaThreshold</span>
:::

:::{div}
:class: gs-rltg-box gs-rltg-c5 gs-rltg-in

<span class="gs-rltg-c">LognormalMark</span>
:::
::::

::::{div}
:class: gs-rltg-gr 

<span class="gs-rltg-rl">① primitive</span>

:::{div}
:class: gs-rltg-box gs-rltg-c2 gs-rltg-in

<span class="gs-rltg-c">target_signature</span>
:::

:::{div}
:class: gs-rltg-box gs-rltg-c3 gs-rltg-in

<span class="gs-rltg-c">large_components</span>
:::

:::{div}
:class: gs-rltg-box gs-rltg-c4 gs-rltg-in

<span class="gs-rltg-c">pixel_area</span>
:::

:::{div}
:class: gs-rltg-box gs-rltg-c5 gs-rltg-in

<span class="gs-rltg-c">compute_E_Pd</span>
:::
::::

::::{div}
:class: gs-rltg-gr 

<span class="gs-rltg-rl">⓪ structure</span>

:::{div}
:class: gs-rltg-box gs-rltg-c2w3 gs-rltg-in

<span class="gs-rltg-c">Scene</span><span class="gs-rltg-l"> (the carrier) · arrays</span>
:::

:::{div}
:class: gs-rltg-box gs-rltg-c5 gs-rltg-in

<span class="gs-rltg-c">EmissionCatalog</span>
:::
::::

::::{div}
:class: gs-rltg-gr 

<span class="gs-rltg-rl gs-rltg-rlo">setup</span>

:::{div}
:class: gs-rltg-box gs-rltg-c2 gs-rltg-set

<span class="gs-rltg-c">Background.fit</span>
:::

:::{div}
:class: gs-rltg-box gs-rltg-c5 gs-rltg-set

<span class="gs-rltg-c">load_pod_calibrations</span>
:::
::::

<span class="gs-rltg-note">Blue outside the trace, teal inside, amber built once; the dashed line is the jit boundary.</span>
:::::
::::::

:::{div}
:class: gs-figcap

Every piece of the four stages on its rung. Columns are the stages; rows are the rungs. The amber arrows are what the cell could not do: the background is fitted once and its noise level sets the segmentation threshold, and each instrument's detection curve is loaded once and read by the rate fit.
:::
:::::::

```python
# user
recipe = plume_recipe()
result = recipe(scene=scene)                    # → {"emission": Q}
# swap one strategy; nothing else changes
swapped = plume_recipe(estimator="sample")(scene=scene)
# today (pipekit)
# the recipe as data: class names and settings, never arrays
recipe_json = pipekit_ops.dumps(recipe)
# today (pipekit)
loaded = pipekit_ops.loads(recipe_json)
again = loaded(scene=scene)                     # the same Q
```

What the ladder bought, against the three requests of [the problem](#bg-role-ladder-trace-gas-problem) and the question the cell could not hold:

| Request | How | Measured |
|---|---|---|
| Reuse | `Background` is fitted once; the filter uses its solve and segmentation uses its noise | mask: 197 of 197 true pixels |
| Swap | `estimator="sample"` picks another ② strategy; no other line changes | $\hat{Q}$ 5.683 → 5.678 kg s⁻¹ |
| Save | `dumps` writes the recipe as JSON; `loads` rebuilds it | $\hat{Q}$ 5.683 kg s⁻¹, identical |
| Check | the truth is known for the synthetic scene | $\hat{Q}$ 5.68 against 5.80 kg s⁻¹ |
| Ask how often | `persistency_recipe` reads the catalogue every scene adds to | ρ 2.04 ± 0.41 day⁻¹ against a true 2 (illustrative) |

The recipe as data is short, because everything below ⑤ is code and only settings are saved. These are the three operators of the saved graph; the graph also records which output feeds which input:

```text
[
  {"class": "MethaneRetrieval", "config": {"estimator": "ledoit_wolf"}},
  {"class": "PlumeSegmentation", "config": {"k": 3.0, "min_pixels": 20}},
  {"class": "EmissionRate", "config": {"kappa": 6.56e-07, "wind_m_s": 3.5}}
]
```

(bg-role-ladder-trace-gas-explain)=
## The matched filter in seven moves

The [explaining recipe](#bg-role-ladder-explain) applied to the scene.

1. **Start from the sentence.** Score each pixel by how much its radiance looks like the methane signature, measured against the scene's own background.
2. **Name the nouns.** The radiance cube (band, y, x) in µW cm⁻² sr⁻¹ nm⁻¹; the covariance Σ_y (band, band); the scene with its 60 m pixels.
3. **Name the verbs.** `target_signature` gives $\vect{t} = -\mathrm{AMF} (\vect{k} \odot \gvect{\mu}_y)$; `np.linalg.solve` gives $\gmat{\Sigma}_y^{-1}\vect{t}$.
4. **Name the adverbs.** The covariance estimator (Ledoit–Wolf or the sample covariance); swapping it changes how Σ_y is estimated, not the statement of the filter.
5. **Name the noun phrases.** The `Background`, whose state μ_y and Σ_y is fitted once per scene and read by the filter and the threshold.
6. **Return to the sentence.** Write the three equations of [the algorithm](#bg-role-ladder-trace-gas-r4) using only the pieces above. Nothing new appears, so nothing is missing.
7. **Go up only if the reader works there.** For a geoscientist: `MethaneRetrieval` is the step that unwraps the scene, and `plume_recipe` the graph that retrieves, segments and quantifies. For an ML reader, stop at move 6.

The same seven moves explain the persistency fit. The sentence: count the detections against the time the instrument looked, discounted by how likely it was to see an event. The nouns: the catalogue and the overpass windows. The verb: $P_\text{eff}$. The adverbs: the size distribution and the intensity family. The noun phrase: each instrument's detection curve. Back to the sentence: eq. {eq}`eq-bg-role-ladder-trace-gas-rate`. Up: the `Persistency` step and its recipe.

:::{admonition} Sources and status
:class: dropdown
The first three stages are from "Where does a piece of code belong?" (13 November 2026); its general sections (the ladder, the rules, placing a new name, who works where, the same ladder in libraries you know) are now on the [role ladder](#bg-role-ladder). The code on this page is one file of 360 lines, run as shown on a synthetic scene with NumPy, SciPy, scikit-learn, einx and pipekit-ops at `9e86a56`. Every number and listing comes from `notebooks/background/role_ladder.py`; its recorded output is `docs/images/background_role_ladder/` (results.json). Lines marked `today (pipekit)` call pipekit-ops names that exist at that commit; lines marked `user` are defined in the notebook. The persistency stage is not in the notebook: its names are `plumax.population` at `290f31f`, checked in the source; `Persistency` and `persistency_recipe` are proposed. Its numbers are the illustrative facility of the [persistency explainer](#bg-cycle-persistency), which follows plumax's `docs/theory/population/03_persistency.md`.
:::
