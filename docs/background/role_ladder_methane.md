---
title: "One methane scene, rung by rung"
subtitle: "GeoStack · background · the role ladder · worked example: methane"
short_title: "Methane: radiance to rate"
description: "The role ladder climbed on one methane job: a hyperspectral scene in, an emission rate out, through retrieval, segmentation and quantification. Every rung is filled from one runnable notebook: the radiance cube and its covariance, the target signature, the covariance estimator as an adverb, the background fitted once and used twice, the matched filter as a sentence, three steps, and a recipe saved as JSON and loaded back."
label: bg-role-ladder-methane
date: "2026-12-03"
keywords: [role ladder, methane, matched filter, plume segmentation, emission rate, recipe]
---

+++ {"part": "abstract"}

The [role ladder](#bg-role-ladder) climbed on one job: a hyperspectral scene in, an emission rate out. The job has all three stages of a methane source (retrieval, segmentation, quantification), so every rung is filled, and every piece comes from one notebook that runs in a second on a synthetic scene whose answer is known. The [ocean example](#bg-role-ladder-ocean) climbs the same ladder on a different science, with the same sections in the same order.

+++

:::{important} TL;DR: one scene, every rung
- **The nouns are the radiance cube, the covariance and the carrier.** The cube is (band, y, x) in µW cm⁻² sr⁻¹ nm⁻¹; Σ is (band, band); the `Scene` remembers its pixel size and attributes.
- **The covariance estimator is an adverb.** `LedoitWolf` and `SampleCovariance` plug into the same slot; swapping them moves the rate from 5.683 to 5.678 kg s⁻¹ and changes no other line.
- **The background is the noun phrase, fitted once and used twice.** The matched filter uses its solve, and the segmentation uses its noise level $\sigma_y$ as the threshold. That reuse is what the single notebook cell could not do.
- **Three sentences, three steps, one recipe.** `matched_filter`, `segment` and `emission_rate` are ④ algorithms; `MethaneRetrieval`, `PlumeSegmentation` and `EmissionRate` wrap them as ⑤ steps; `plume_recipe` wires them into a graph.
- **The recipe is data.** Saved as JSON and loaded back, it returns the same 5.68 kg s⁻¹, against a true 5.80.
:::

(bg-role-ladder-methane-example)=
## The running example

:::{admonition} Running example: **A methane plume: radiance in, emission rate out**
:class: seealso
The job from the [kinds and roles](../design/kinds_and_roles.md) design page, at a size that runs in a second. A hyperspectral scene holds a methane plume. A matched filter turns radiance into a methane enhancement, a threshold masks the plume, and the plume's mass and the wind give an emission rate. The scene is synthetic, so the true answer is known. Its numbers differ from the plume in the [modeling-cycle examples](#bg-cycle-retrieval), which is a different scene.

| Quantity | Symbol | Value | Unit |
|---|---|---|---|
| Scene | $\vect{x}$ | 40 × 96 × 96 | band × row × col |
| Pixel size | $\Delta s$ | 60 | m |
| True plume | — | 197 pixels at 3 000 | ppm m |
| Filter noise | $\sigma_y$ | 435 | ppm m |
| Wind speed | $U$ | 3.5 | m s⁻¹ |
| True emission rate | $Q$ | 5.80 | kg s⁻¹ |
| Recovered emission rate | $\hat{Q}$ | 5.68 | kg s⁻¹ |
:::

(bg-role-ladder-methane-problem)=
## The problem: a cell with no address

:::{figure} ../images/background/role_ladder_methane/fig01.svg
:label: fig-bg-role-ladder-methane-problem
:alt: A single notebook cell does the whole job; reusing a piece, swapping a method and saving the settings all require copying or editing the cell
:width: 90%

The job is right and the code works. What is missing is any answer to “where does each piece belong?”, so every piece belongs to this one cell.
:::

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

Every line is fine. The trouble is structural: the covariance estimator, the filter, the threshold rule and the settings are fused, so none can be used, replaced or recorded alone. The rest of the page gives every piece a rung.

(bg-role-ladder-methane-ladder)=
## The ladder at a glance

Each rung with its grammar, one piece from the scene, and how it scales. The dashed line is the `jit` boundary.

:::{figure} ../images/background/role_ladder_methane/fig02.svg
:label: fig-bg-role-ladder-methane-ladder
:alt: The role ladder for the methane job from the radiance cube to plume_recipe, with the jit boundary between algorithm and step, setup beside the model and orchestration above
:width: 90%

Colour is the execution context: blue outside the trace, teal inside, amber built once. The dashed arrow is setup building the model's state.
:::

The code below is NumPy, SciPy and scikit-learn, so that the notebook runs without JAX; its strategies and model are plain dataclasses where the stack uses equinox Modules, and `Scene` stands in for `GeoArray`. The `jit` boundary is where it would fall: everything below it takes arrays and numbers only.

(bg-role-ladder-methane-r0)=
## ⓪ Structure: the noun

What the verbs act on. It does nothing on its own; it records *what* something is. Here the nouns are the radiance cube, the covariance, and the scene that carries the cube with its pixel size and attributes.

:::{figure} ../images/background/role_ladder_methane/fig03.svg
:label: fig-bg-role-ladder-methane-r0
:alt: Three nouns of the methane job: the radiance cube, the background covariance and the Scene carrier
:width: 90%

Three nouns of the scene, each with the one fact it remembers.
:::

| | |
|---|---|
| Kind | a Module, or a third-party array |
| How to tell | it is passed to things and does nothing on its own |
| In the scene | the radiance cube (band, y, x); Σ (band, band); the `Scene` with its pixel size and attributes |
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

(bg-role-ladder-methane-r1)=
## ① Primitive: the verb

One call on a noun, a plain function of arrays and numbers. It knows nothing of methane plumes or satellites: the radiance change per unit of methane, the area of a pixel, the connected pieces of a mask.

:::{figure} ../images/background/role_ladder_methane/fig04.svg
:label: fig-bg-role-ladder-methane-r1
:alt: A noun goes through one verb to a noun: the mean spectrum and the absorption give the target signature
:width: 90%

`target_signature` turns the mean spectrum and the absorption into the radiance change per ppm m of methane.
:::

| | |
|---|---|
| Kind | a function: pure, arrays in and out, parameters on every call |
| How to tell | it acts on a noun and takes no model |
| In the scene | `target_signature`, `pixel_area`, `large_components` (with `scipy.ndimage.label` inside) |
| Goes wrong when | a flag switches between two ways of computing it: that flag is an adverb waiting to be named |

```python
# user
def target_signature(
    mean: Float[np.ndarray, " band"],
    absorption: Float[np.ndarray, " band"],
    air_mass: float,
) -> Float[np.ndarray, " band"]:
    """Radiance change per ppm m of methane: t = −M (k ⊙ μ)."""
    # t = −M (k ⊙ μ)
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

(bg-role-ladder-methane-r2)=
## ② Strategy: the adverb

How something is done: settings only, never data. Two strategies that answer the same question are interchangeable, which is the point. Here the families are the covariance estimator and the threshold rule.

:::{figure} ../images/background/role_ladder_methane/fig05.svg
:label: fig-bg-role-ladder-methane-r2
:alt: Two covariance estimators, LedoitWolf and SampleCovariance, plug into the same slot of the background fit, with the emission rate each gives
:width: 90%

Same algorithm, same statement of the filter; the estimator changes how Σ is estimated, and the rate moves in the third decimal.
:::

| | |
|---|---|
| Kind | a Module whose fields are settings |
| How to tell | it holds no data from the scene, and a sibling can replace it |
| In the scene | `LedoitWolf` and `SampleCovariance` for Σ; `SigmaThreshold(k=3)` for candidate pixels |
| Goes wrong when | it keeps the fitted Σ (now it is a model), or the estimator is a string switch inside the filter, so nobody knows it is swappable |

```python
# user
@dataclasses.dataclass(frozen=True)
class LedoitWolf:
    """How to estimate Σ: shrink the sample covariance towards a scaled identity."""

    def __call__(
        self, spectra: Float[np.ndarray, "pixel band"]
    ) -> Float[np.ndarray, "band band"]:
        estimator = sklearn.covariance.LedoitWolf()
        fitted = estimator.fit(spectra)
        return fitted.covariance_                             # (P, B) → (B, B)

# user
@dataclasses.dataclass(frozen=True)
class SampleCovariance:
    """How to estimate Σ: the plain sample covariance."""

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
        # c_n = 1[y_n > k σ_y]
        return values > self.k * noise                        # (R, C) → (R, C)
```

:::{admonition} Running example
:class: seealso
With 40 bands and 9 216 pixels the sample covariance is well conditioned, so shrinkage changes little: 5.683 against 5.678 kg s⁻¹. With hundreds of bands and a small window the two part ways, and the choice becomes a real trade.
:::

(bg-role-ladder-methane-r3)=
## ③ Model: the noun phrase

A noun with meaning and fitted state: not "a matrix" but "this scene's background", with its mean and covariance and the things only it can answer (solve with Σ, the noise of a filter built on it). It exists so that two algorithms can share the state.

:::{figure} ../images/background/role_ladder_methane/fig06.svg
:label: fig-bg-role-ladder-methane-r3
:alt: Setup fits the background once; the matched filter reads its solve and the segmentation reads its noise level
:width: 90%

Fitted once per scene, read by the filter and by the threshold.
:::

| | |
|---|---|
| Kind | a Module: the fit may do untraceable work; the calls afterwards are pure |
| How to tell | it means something ("this scene's background") and remembers something between calls |
| In the scene | `Background` with μ (band,) and Σ (band, band) |
| Goes wrong when | the filter refits its own background on every call: then the segmentation cannot read the same $\sigma_y$, and the two stages drift apart |

```python
# user
@dataclasses.dataclass(frozen=True)
class Background:
    """What was fitted: the scene's mean spectrum μ and covariance Σ."""

    mean: np.ndarray
    covariance: np.ndarray

    @classmethod
    def fit(
        cls,
        spectra: Float[np.ndarray, "pixel band"],
        estimator: LedoitWolf | SampleCovariance = LedoitWolf(),
    ) -> Background:
        # μ_b = (1 / P) ∑_n x_nb
        mean = einx.mean("[pixel] band", spectra)             # (P, B) → (B,)
        # Σ, by the chosen strategy
        covariance = estimator(spectra)                       # (P, B) → (B, B)
        return cls(mean, covariance)

    def solve(self, vector: Float[np.ndarray, " band"]) -> Float[np.ndarray, " band"]:
        # s = Σ⁻¹ t
        return np.linalg.solve(self.covariance, vector)       # (B,) → (B,)

    def noise(self, target: Float[np.ndarray, " band"]) -> float:
        # σ_y = (tᵀ Σ⁻¹ t)^(−1/2)
        direction = self.solve(target)                        # (B,) → (B,)
        precision = einx.dot("band, band ->", target, direction)  # → ()
        return float(precision) ** -0.5
```

(bg-role-ladder-methane-r4)=
## ④ Algorithm: the sentence

A method over models, written as a function: do this, to that, in this way. It takes the model as an argument, so it never refits anything. The matched filter, with background mean $\gvect{\mu}$, covariance $\gmat{\Sigma}$, target signature $\vect{t}$ and the radiance $\vect{x}_n$ of pixel $n$:

$$
\vect{s} = \gmat{\Sigma}^{-1} \vect{t}
$$ (eq-bg-role-ladder-methane-s)

$$
y_n = \frac{\vect{s}^\top (\vect{x}_n - \gvect{\mu})}{\vect{t}^\top \vect{s}}
$$ (eq-bg-role-ladder-methane-y)

$$
\sigma_y = (\vect{t}^\top \vect{s})^{-1/2}
$$ (eq-bg-role-ladder-methane-sigma)

**Where**

| Symbol | Meaning | Shape | Unit |
|---|---|---|---|
| $\vect{x}_n, \gvect{\mu}$ | radiance of pixel $n$; background mean | (band,) | µW cm⁻² sr⁻¹ nm⁻¹ |
| $\gmat{\Sigma}$ | background covariance | (band, band) | (µW cm⁻² sr⁻¹ nm⁻¹)² |
| $\vect{t}, \vect{s}$ | target signature; filter direction | (band,) | radiance per ppm m; its inverse-weighted form |
| $y_n, \sigma_y$ | methane enhancement of pixel $n$; its noise level | () | ppm m |

:::{figure} ../images/background/role_ladder_methane/fig07.svg
:label: fig-bg-role-ladder-methane-r4
:alt: The matched filter is made of the pieces on the rungs below it: the radiance, the target signature and the background feed matched_filter, which returns the enhancement
:width: 90%

Every input of `matched_filter` sits on a lower rung; the algorithm itself holds nothing.
:::

| | |
|---|---|
| Kind | a function |
| How to tell | it takes a model and holds nothing; a primitive acts on a noun, an algorithm takes a model (`pixel_area` is ①, `matched_filter` is ④) |
| In the scene | `matched_filter`, `segment`, `emission_rate` |
| Goes wrong when | it fits its own background inside, or grows a keyword flag for the estimator |

```python
# user
def matched_filter(
    radiance: Float[np.ndarray, "band y x"],
    background: Background,
    target: Float[np.ndarray, " band"],
) -> Float[np.ndarray, "y x"]:
    """Methane enhancement per pixel: y_n = sᵀ (x_n − μ) / (tᵀ s), s = Σ⁻¹ t."""
    # s = Σ⁻¹ t
    direction = background.solve(target)                      # (B,) → (B,)
    # tᵀ s
    normalisation = einx.dot("band, band ->", target, direction)  # → ()
    # r_n = x_n − μ
    residual = einx.subtract(                                 # (B, R, C) → (B, R, C)
        "band y x, band -> band y x", radiance, background.mean
    )
    # sᵀ r_n
    projection = einx.dot("band, band y x -> y x", direction, residual)  # → (R, C)
    # y_n = sᵀ r_n / (tᵀ s)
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
    # c_n = 1[y_n > k σ_y]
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
    """Emission rate from the plume's mass and the wind: Q = U κ a ∑ b y / L."""
    # L = (a ∑_n b_n)^(1/2)
    length = (area * np.count_nonzero(plume)) ** 0.5          # → ()
    # ∑_n b_n y_n
    total = float(np.sum(values, where=plume))                # (R, C) → ()
    # Q = U κ a ∑_n b_n y_n / L
    rate = wind * kappa * area * total / length               # → ()
    return rate
```

(bg-role-ladder-methane-r5)=
## ⑤ Step: a sentence with its own settings

One transformation of real data, ready to chain. It has three parts: unwrap the carrier into arrays, call down the ladder, wrap the result as a carrier again. Its constructor arguments are its settings, and they are plain values, so they can be written to JSON.

:::{figure} ../images/background/role_ladder_methane/fig08.svg
:label: fig-bg-role-ladder-methane-r5
:alt: The MethaneRetrieval step unwraps the scene, fits the background and runs the matched filter on arrays, and rewraps the enhancement with its noise level
:width: 90%

The config never reaches the algorithm: $\alpha \to \gvect{\theta}$ happens in the step, as in {eq}`eq-bg-role-ladder-step`.
:::

| | |
|---|---|
| Kind | an Operator; its config round-trips through JSON |
| How to tell | it carries its own settings and runs alone in a notebook or inside a recipe |
| In the scene | `MethaneRetrieval`, `PlumeSegmentation`, `EmissionRate` |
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
        # --- rewrap: a carrier again, σ_y carried for the next step ---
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

(bg-role-ladder-methane-r6)=
## ⑥ Recipe: the paragraph

Steps in order, making one job from source to product. It contains no computation of its own. Because it holds only steps and their settings, it exists in two forms: code, and data.

:::{figure} ../images/background/role_ladder_methane/fig09.svg
:label: fig-bg-role-ladder-methane-r6
:alt: plume_recipe as a graph: the scene goes to MethaneRetrieval, whose enhancement feeds both PlumeSegmentation and EmissionRate, which also takes the mask and returns the emission rate
:width: 90%

A `Graph`, not a chain: the enhancement feeds two steps.
:::

| | |
|---|---|
| Kind | an Operator; as data, `pipekit_ops.dumps` / `loads` |
| How to tell | it holds steps and settings only, and can be saved without any data |
| In the scene | `plume_recipe`: retrieval, segmentation and quantification in one graph |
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

(bg-role-ladder-methane-setup)=
## Setup: beside the ladder

Setup builds state before the filter runs, outside `jit`. For one scene that is the background fit, plus the two attributes the target signature needs.

:::{figure} ../images/background/role_ladder_methane/fig10.svg
:label: fig-bg-role-ladder-methane-setup
:alt: Setup fits the background and gathers the absorption per band and the air mass from the viewing geometry before anything is filtered
:width: 90%

Built before the filter runs, shared by two stages, never refit under a trace.
:::

In the notebook the fit runs inside `MethaneRetrieval._apply`, to keep the file short, and the step hands $\sigma_y$ to the next step through the scene's attributes. In the stack the fit is setup: `Background.fit` runs once per scene, outside the trace, and the fitted `Background` is passed in, as the ocean example does with its observation plan. The roles do not change; only where the call sits does.

(bg-role-ladder-methane-orch)=
## Orchestration: above the ladder

The unit of work is one scene. The same recipe with the same config runs on every new EMIT scene; a failed scene is retried, and each rate goes to the plume catalogue with the config that produced it.

:::{figure} ../images/background/role_ladder_methane/fig11.svg
:label: fig-bg-role-ladder-methane-orch
:alt: Five scenes in a row run by the same recipe; the third is a retry
:width: 90%

One recipe, one config, one scene per unit of work.
:::

Persistency, the [third modeling-cycle example](#bg-cycle-persistency), starts here: it reads the catalogue of detections and non-detections that orchestration writes, scene after scene, and is itself a recipe one level up.

(bg-role-ladder-methane-pieces)=
## Every piece of the scene on its rung

:::{figure} ../images/background/role_ladder_methane/fig12.svg
:label: fig-bg-role-ladder-methane-grid
:alt: The pieces of the methane job placed on their rungs in three columns, retrieval, segmentation and quantification; the background feeds both the matched filter and the segmentation
:width: 100%

The same notebook, with each piece on its rung. Columns are the three stages; rows are the rungs. The amber arrow is what the cell could not do: the background is fitted once and its noise level sets the segmentation threshold.
:::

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

What the ladder bought, against the three requests of [the problem](#bg-role-ladder-methane-problem):

| Request | How | Measured |
|---|---|---|
| Reuse | `Background` is fitted once; the filter uses its solve and segmentation uses its noise | mask: 197 of 197 true pixels |
| Swap | `estimator="sample"` picks another ② strategy; no other line changes | $\hat{Q}$ 5.683 → 5.678 kg s⁻¹ |
| Save | `dumps` writes the recipe as JSON; `loads` rebuilds it | $\hat{Q}$ 5.683 kg s⁻¹, identical |
| Check | the truth is known for the synthetic scene | $\hat{Q}$ 5.68 against 5.80 kg s⁻¹ |

The recipe as data is short, because everything below ⑤ is code and only settings are saved. These are the three operators of the saved graph; the graph also records which output feeds which input:

```text
[
  {"class": "MethaneRetrieval", "config": {"estimator": "ledoit_wolf"}},
  {"class": "PlumeSegmentation", "config": {"k": 3.0, "min_pixels": 20}},
  {"class": "EmissionRate", "config": {"kappa": 6.56e-07, "wind_m_s": 3.5}}
]
```

(bg-role-ladder-methane-explain)=
## The matched filter in seven moves

The [explaining recipe](#bg-role-ladder-explain) applied to the scene.

1. **Start from the sentence.** Score each pixel by how much its radiance looks like the methane signature, measured against the scene's own background.
2. **Name the nouns.** The radiance cube (band, y, x) in µW cm⁻² sr⁻¹ nm⁻¹; the covariance Σ (band, band); the scene with its 60 m pixels.
3. **Name the verbs.** `target_signature` gives $\vect{t} = -M (\vect{k} \odot \gvect{\mu})$; `np.linalg.solve` gives $\gmat{\Sigma}^{-1}\vect{t}$.
4. **Name the adverbs.** The covariance estimator (Ledoit–Wolf or the sample covariance); swapping it changes how Σ is estimated, not the statement of the filter.
5. **Name the noun phrases.** The `Background`, whose state μ and Σ is fitted once per scene and read by the filter and the threshold.
6. **Return to the sentence.** Write the three equations of [the algorithm](#bg-role-ladder-methane-r4) using only the pieces above. Nothing new appears, so nothing is missing.
7. **Go up only if the reader works there.** For a geoscientist: `MethaneRetrieval` is the step that unwraps the scene, and `plume_recipe` the graph that retrieves, segments and quantifies. For an ML reader, stop at move 6.

:::{admonition} Sources and status
:class: dropdown
From "Where does a piece of code belong?" (13 November 2026); its general sections (the ladder, the rules, placing a new name, who works where, the same ladder in libraries you know) are now on the [role ladder](#bg-role-ladder). The code on this page is one file of 360 lines, run as shown on a synthetic scene with NumPy, SciPy, scikit-learn, einx and pipekit-ops at `9e86a56`. Every number and listing comes from `notebooks/background/role_ladder.py`; its recorded output is `docs/images/background_role_ladder/` (results.json). Lines marked `today (pipekit)` call pipekit-ops names that exist at that commit; lines marked `user` are defined in the notebook.
:::
