---
title: "How does a model get better, and how does it get fast without getting wrong?"
subtitle: "GeoStack · background · predict → compare → improve"
short_title: "The modeling cycle"
description: "Two cycles organise the modelling in the stack. The modeling cycle says how a model improves: compare its predictions with observations, and let the kind of misfit decide whether to tune the model or to change it. The six-step cycle says how a trusted but slow method becomes a fast one, with each step checked against the one before."
label: "bg-modeling-cycle"
date: "2026-11-14"
---

+++ {"part": "abstract"}

Two cycles organise the modelling in the stack. The **modeling cycle** says how a model improves: compare its predictions with observations, and let the kind of misfit decide whether to tune the model or to change it. The **six-step cycle** says how a trusted but slow method becomes a fast one, with each step checked against the one before. Three worked examples follow it, one per page: [retrieval](#bg-cycle-retrieval), [quantification](#bg-cycle-quantification) and [persistency](#bg-cycle-persistency), on the stack's own libraries. This page explains the two cycles first, on one small methane plume, where the first model is wrong in a way that tuning cannot fix.

+++

:::{important} TL;DR: Two loops, and a ladder of references
- **Compare decides.** A misfit the noise explains is *random*: run the fast inner loop and estimate the state and parameters. A misfit with a pattern is *systematic*: run the slow outer loop and change the model or the data.
- **The inner loop cannot repair a wrong model.** Here it fits model 1 as well as it can, and returns a spread coefficient of 0.58 with a confident error bar; the true value is 0.30. The misfit map still shows a pattern (χ² 2.41, where 1 means noise).
- **One structural change fixes it.** Letting the wind direction be estimated gives χ² 0.95 and recovers all three parameters.
- **Then make it fast, in steps.** The careful inference takes 67 s per scene; with an emulator, 3.2 s; with an amortized map, 0.46 ms.
- **Every fast step has a slower one as its referee.** The emulator is scored against the simulator, emulator-based inference against the careful inference, the amortized map against emulator-based inference.
- **Fast is not free.** The first amortized map was off by up to 9.1 posterior widths and said so with wide error bars; the improve step brought that to at most 3.4.
- **Three examples show it on real code.** One facility, three questions: how much gas in each pixel (matched filter, 37 % of the true enhancement over dark ground until its sensitivity is modelled), how much is coming out (1.2 kg s⁻¹ from the mass enhancement against a true 2.0), and how often (a detection fraction of 20 % that is 9 % or 37 % depending on who looked). In each, a slow method or a held-out comparison exposes a systematic misfit, and a structural change removes it.
:::

(bg-modeling-cycle-the-running-example)=
## The running example

:::{admonition} Running example: **One methane plume, and a forecast wind that is 12° off**
:class: seealso
The explanation needs something small enough to run every step on, including the ones that train networks. This is a stripped-down relative of [example 2](#bg-cycle-quantification), written in plain NumPy so that nothing is hidden. A facility leaks methane at a steady rate. A satellite scene shows the plume as a map of column mass, 32 × 32 pixels of 50 m, with noise. We want the emission rate $Q$. The model is a Gaussian plume: gas blown downwind at speed $U$, spreading sideways as it goes. The “real world” here is the same physics with one twist the first model does not know about: the wind blows 12° away from the forecast direction. Everything is synthetic, so the truth is known.

| Quantity | Symbol | Value | Unit |
|---|---|---|---|
| Emission rate (true) | $Q$ | 2.0 | kg s⁻¹ |
| Spread coefficient (true) | $a$ | 0.30 | — |
| Wind direction (true; forecast says 0) | $\varphi$ | 12 | degrees |
| Wind speed (given) | $U$ | 4 | m s⁻¹ |
| Noise per pixel | $\sigma_\varepsilon$ | 0.25 | g m⁻² |
| Model 1 infers | $\gvect{\theta} = (Q, a)$ | direction fixed at the forecast | — |
| Model 2 infers | $\gvect{\theta} = (Q, a, \varphi)$ | direction estimated | — |
| One simulator call | — | 11 | ms |
:::

(bg-modeling-cycle-part1)=
## Part 1 · The modeling cycle: how a model improves

(fig-bg-modeling-cycle-1)=
::::::{div}
:class: gs-figure gs-mc-fig

:::::{div}
:class: gs-scroll

::::{div}
:class: gs-mc-cyc

:::{div}
:class: gs-mc-top gs-mc-cw gs-mc-r1

<span class="gs-mc-rl " style="left:0;top:0;bottom:0"></span><span class="gs-mc-rl " style="right:0;top:0;bottom:0"></span>
:::

:::{div}
:class: gs-mc-fk gs-mc-fk-l gs-mc-c1 gs-mc-r2

<span class="gs-mc-rl " style="left:-22px;top:0;bottom:0"></span>
:::

:::{div}
:class: gs-mc-box gs-mc-plain gs-mc-c2 gs-mc-r2

<span class="gs-mc-b">Real-world system</span><span class="gs-mc-s">a leaking facility</span>
:::

:::{div}
:class: gs-mc-fk gs-mc-fk-r gs-mc-c3 gs-mc-r2

<span class="gs-mc-rl " style="right:-22px;top:0;bottom:0"></span>
:::

:::{div}
:class: gs-mc-hdg gs-mc-hdg-sea gs-mc-c1 gs-mc-r3

<span class="gs-mc-hdg-t">MODELING</span><span class="gs-mc-rl " style="left:-22px;top:0;bottom:0"></span>
:::

:::{div}
:class: gs-mc-hdg gs-mc-hdg-ex gs-mc-c3 gs-mc-r3

<span class="gs-mc-hdg-t">OBSERVING</span><span class="gs-mc-cm">more or better data</span><span class="gs-mc-rl " style="right:-22px;top:0;bottom:0"></span>
:::

:::{div}
:class: gs-mc-box gs-mc-sea gs-mc-c1 gs-mc-r4

<span class="gs-mc-b">Conceptual model</span><span class="gs-mc-s">a steady plume, blown downwind</span><span class="gs-mc-rl " style="left:-22px;top:0;height:50%"></span><span class="gs-mc-st gs-mc-hr" style="left:-22px;width:22px;top:50%"></span>
:::

:::{div}
:class: gs-mc-box gs-mc-ex gs-mc-c3 gs-mc-r4

<span class="gs-mc-b">Sensor</span><span class="gs-mc-s">an imaging spectrometer</span><span class="gs-mc-rl " style="right:-22px;top:0;bottom:0"></span><span class="gs-mc-st gs-mc-dash gs-mc-hl" style="left:100%;right:-22px;top:50%"></span>
:::

:::{div}
:class: gs-mc-dn gs-mc-cs gs-mc-c1 gs-mc-r5

:::

:::{div}
:class: gs-mc-dn gs-mc-cx gs-mc-c3 gs-mc-r5

<span class="gs-mc-rl " style="right:-22px;top:0;bottom:0"></span>
:::

:::{div}
:class: gs-mc-box gs-mc-sea gs-mc-c1 gs-mc-r6

<span class="gs-mc-b">Equations and code</span><span class="gs-mc-s">the Gaussian plume simulator</span>
:::

:::{div}
:class: gs-mc-box gs-mc-ex gs-mc-c3 gs-mc-r6

<span class="gs-mc-b">Measurements</span><span class="gs-mc-s">radiance per pixel</span><span class="gs-mc-rl " style="right:-22px;top:0;bottom:0"></span>
:::

:::{div}
:class: gs-mc-dn gs-mc-cs gs-mc-c1 gs-mc-r7

:::

:::{div}
:class: gs-mc-dn gs-mc-cx gs-mc-c3 gs-mc-r7

<span class="gs-mc-rl " style="right:-22px;top:0;bottom:0"></span>
:::

:::{div}
:class: gs-mc-box gs-mc-sea gs-mc-c1 gs-mc-r8

<span class="gs-mc-b">Predictions</span><span class="gs-mc-s">the expected column map</span><span class="gs-mc-rl gs-mc-cs" style="left:-22px;top:50%;bottom:0"></span><span class="gs-mc-st gs-mc-cs gs-mc-hr" style="left:-22px;width:22px;top:50%"></span>
:::

:::{div}
:class: gs-mc-box gs-mc-ex gs-mc-c3 gs-mc-r8

<span class="gs-mc-b">Observations</span><span class="gs-mc-s">the retrieved column map</span><span class="gs-mc-rl " style="right:-22px;top:0;bottom:0"></span>
:::

:::{div}
:class: gs-mc-vl gs-mc-cs gs-mc-c1 gs-mc-r9

<span class="gs-mc-rl gs-mc-cs" style="left:-22px;top:0;bottom:0"></span>
:::

:::{div}
:class: gs-mc-vl gs-mc-cx gs-mc-c3 gs-mc-r9

<span class="gs-mc-rl " style="right:-22px;top:0;bottom:0"></span>
:::

:::{div}
:class: gs-mc-elb gs-mc-elb-l gs-mc-cs gs-mc-c1 gs-mc-r10

<span class="gs-mc-rl gs-mc-cs" style="left:-22px;top:0;bottom:0"></span>
:::

:::{div}
:class: gs-mc-box gs-mc-or gs-mc-c2 gs-mc-r10

<span class="gs-mc-b">Compare</span><span class="gs-mc-s">predictions vs observations</span>
:::

:::{div}
:class: gs-mc-elb gs-mc-elb-r gs-mc-cx gs-mc-c3 gs-mc-r10

<span class="gs-mc-rl " style="right:-22px;top:0;bottom:0"></span>
:::

:::{div}
:class: gs-mc-mis gs-mc-mis-l gs-mc-c1 gs-mc-r11

<span class="gs-mc-rl gs-mc-cs" style="left:-22px;top:0;bottom:0"></span><span class="gs-mc-mlab">random misfit</span>
:::

:::{div}
:class: gs-mc-mis gs-mc-mis-m gs-mc-c2 gs-mc-r11

:::

:::{div}
:class: gs-mc-mis gs-mc-mis-r gs-mc-c3 gs-mc-r11

<span class="gs-mc-rl " style="right:-22px;top:0;bottom:0"></span><span class="gs-mc-mlab">systematic misfit</span>
:::

:::{div}
:class: gs-mc-box gs-mc-sea gs-mc-c1 gs-mc-r12

<span class="gs-mc-b">Estimate</span>{span .gs-mc-s}`state $\vect{x}$: data assimilation`{span .gs-mc-s}`parameters $\gvect{\theta}$: calibration`<span class="gs-mc-rl gs-mc-cs" style="left:-22px;top:0;height:50%"></span><span class="gs-mc-st gs-mc-cs" style="left:-22px;width:22px;top:50%"></span>
:::

:::{div}
:class: gs-mc-box gs-mc-plain gs-mc-c3 gs-mc-r12

<span class="gs-mc-b">Refine the model</span><span class="gs-mc-s">equations, code,</span><span class="gs-mc-s">sensors, processing</span><span class="gs-mc-rl " style="right:-22px;top:0;height:50%"></span><span class="gs-mc-st " style="left:100%;right:-22px;top:50%"></span>
:::

:::{div}
:class: gs-mc-cw gs-mc-r13

{span .gs-mc-foot-l .gs-mc-cs}`inner loop · fast: update $\vect{x}$ and $\gvect{\theta}$, run the same model again`<span class="gs-mc-foot-l gs-mc-cm">outer loop · slow: change the structure only when validation demands it</span>
:::
::::
:::::

:::{div}
:class: gs-figcap

The modeling cycle of the overview, with this page's example in the small print. Two tracks start from the same real system and meet at **compare**. What the misfit looks like decides which loop runs next.
:::
::::::

The **modeling track** turns an idea of how the system works into equations, then code, then predictions. The **observing track** turns the same system into measurements, then observations. Neither is the truth; each is a simplification, and **compare** is where they are confronted.

```python
def plume(rate, spread, direction):
    """f(θ): column mass of a time-averaged Gaussian plume, in g m⁻².

    Ω(s) = Q / (U √(2π) σ_cw(s₁)) · exp(−s₂² / 2σ_cw(s₁)²),  σ_cw(s₁) = a s₁^0.9
    with s = (s₁, s₂) the downwind and crosswind distance from the source.
    """
    col, row = np.meshgrid(np.arange(SIDE), np.arange(SIDE))
    east = (col[..., None, None] + SUB[:, None] - SOURCE[0]) * PIXEL_M      # (H, W, 3, 1) m
    north = (row[..., None, None] + SUB[None, :] - SOURCE[1]) * PIXEL_M     # (H, W, 1, 3) m
    angle = direction + MEANDER[:, None, None, None, None]                  # (K, 1, 1, 1, 1)
    downwind = east * np.cos(angle) + north * np.sin(angle)                 # (K, H, W, 3, 3) m
    crosswind = -east * np.sin(angle) + north * np.cos(angle)
    sigma = spread * np.maximum(downwind, 1.0) ** 0.9                       # σ_cw, m
    column = rate / (WIND_M_S * np.sqrt(2 * np.pi) * sigma) * np.exp(-(crosswind**2) / (2 * sigma**2))
    column = np.where(downwind > 0, column, 0.0)
    return 1e3 * column.mean(axis=(0, 3, 4))                                # (H, W) g m⁻²
```

(bg-modeling-cycle-compare)=
### Compare: is the misfit random or systematic?

Subtract the prediction from the observation and divide by the noise level. If the model is right, what is left is noise: it averages one when squared ($\chi^2 \approx 1$) and a pixel tells you nothing about its neighbour. If the model is wrong, what is left has a shape.

```python
def compare(scene, prediction):
    """Is the misfit random (the error model explains it) or systematic?"""
    residual = (scene - prediction) / NOISE
    # χ²: mean squared residual in units of the noise; 1 if the model is right
    chi2 = float(np.mean(residual**2))
    # ρ₁: correlation of each residual with its right-hand neighbour; 0 if random
    neighbour = float(np.mean(residual[:, :-1] * residual[:, 1:]) / np.mean(residual**2))
    count = residual.size
    random = chi2 < 1 + 3 * np.sqrt(2 / count) and abs(neighbour) < 3 / np.sqrt(count)
    return {"chi2": round(chi2, 3), "neighbour": round(neighbour, 3), "verdict": "random" if random else "systematic",
            "chi2_limit": round(1 + 3 * np.sqrt(2 / count), 3), "neighbour_limit": round(3 / np.sqrt(count), 3)}
```

(fig-bg-modeling-cycle-2)=
::::::{div}
:class: gs-figure

:::::{div}
:class: gs-panels

::::{div}
:class: gs-panel

```{image} ../images/background/modeling_cycle/fig02.png
:alt: Observation: the scene: plume plus noise
```

**Observation** · the scene: plume plus noise
::::

::::{div}
:class: gs-panel

```{image} ../images/background/modeling_cycle/fig03.png
:alt: Model 1, fitted: wind along the forecast
```

**Model 1, fitted** · wind along the forecast
::::

::::{div}
:class: gs-panel

```{image} ../images/background/modeling_cycle/fig04.png
:alt: Misfit 1: chi-squared 2.41: a pattern
```

**Misfit 1** · $\chi^2 = 2.41$: a pattern
::::

::::{div}
:class: gs-panel gs-panel-col2

```{image} ../images/background/modeling_cycle/fig05.png
:alt: Model 2, fitted: wind direction estimated
```

**Model 2, fitted** · wind direction estimated
::::

::::{div}
:class: gs-panel

```{image} ../images/background/modeling_cycle/fig06.png
:alt: Misfit 2: chi-squared 0.95: noise
```

**Misfit 2** · $\chi^2 = 0.95$: noise
::::

:::::

:::{div}
:class: gs-figcap
Column maps in $\mathrm{g\ m^{-2}}$ (dark is zero); misfits in units of the noise, blue $-4$ to red $+4$. The scene is $1.6\ \mathrm{km}$ across; the source is at the left.
:::
::::::

|  | χ² (1 if only noise) | Neighbour correlation (0 if only noise) | Verdict |
|---|---|---|---|
| Limits for this scene | below 1.13 | within ±0.09 | — |
| Model 1 before estimating | 3.30 | 0.72 | systematic |
| Model 1 after the inner loop | 2.41 | 0.62 | **systematic** |
| Model 2 after the inner loop | 0.95 | 0.01 | **random** |

(bg-modeling-cycle-inner)=
### The inner loop: estimate, with the model held fixed

The inner loop keeps the model's structure and adjusts its numbers: the **state** $\vect{x}$ (data assimilation) or the **parameters** $\gvect{\theta}$ (calibration). Here it is a sampler that proposes parameter values, runs the simulator, and keeps values in proportion to how well they explain the scene.

```python
def log_posterior(theta, scene, forward, low, high):
    """log p(θ | y) up to a constant: flat prior in a box, Gaussian noise."""
    if np.any(theta < low) or np.any(theta > high):
        return -np.inf
    residual = scene - forward(theta)
    return -0.5 * np.sum(residual**2) / NOISE**2

def metropolis(scene, forward, start, low, high, steps, rng):
    """Random-walk Metropolis; the proposal adapts to the chain during burn-in."""
    dims = len(start)
    theta, value = np.array(start, float), log_posterior(start, scene, forward, low, high)
    step = np.diag(((high - low) * 0.02) ** 2)
    chain, calls = [], 1
    for index in range(steps):
        if index in (300, 700, 1200):
            step = 2.38**2 / dims * np.cov(np.array(chain[index // 2:]).T) + 1e-12 * np.eye(dims)
        proposal = rng.multivariate_normal(theta, step)
        proposed = log_posterior(proposal, scene, forward, low, high)
        calls += 1
        if np.log(rng.uniform()) < proposed - value:
            theta, value = proposal, proposed
        chain.append(theta.copy())
    return np.array(chain[1500:]), calls
```

| Inner loop with | Emission rate (kg s⁻¹) | Spread coefficient | Wind direction (degrees) | Simulator calls | Time |
|---|---|---|---|---|---|
| Truth | 2.00 | 0.300 | 12.0 | — | — |
| Model 1 | 2.09 ± 0.04 | 0.580 ± 0.013 | fixed at 0 | 4 001 | 36 s |
| Model 2 | 2.00 ± 0.03 | 0.310 ± 0.010 | 11.96 ± 0.24 | 6 001 | 67 s |

:::{warning} Watch out
With model 1 the inner loop did its job: χ² fell from 3.30 to 2.41. It did so by widening the plume to cover the direction error, so the spread coefficient came out at 0.58 ± 0.01, about twice the truth, with a small error bar. An estimate is only as good as the model it is conditioned on, and its error bar does not include the model being wrong.
:::

(bg-modeling-cycle-outer)=
### The outer loop: change the structure

A systematic misfit means something is missing. The misfit map says what: positive on one side of the plume, negative on the other, the mark of a plume pointing the wrong way. The refinement is one new parameter, the wind direction. The same inner loop then finds 12.0° and the misfit becomes noise. The other branch of the outer loop, dashed in the figure, changes the observing side instead: a better wind product, a second overpass, a finer sensor.

:::{tip} Which loop to take
- **Inner loop** when the misfit passes the tests for noise, or fails them only because the numbers are not yet tuned. Cheap, automatic, repeated on every new scene.
- **Outer loop** when the inner loop has converged and a pattern remains. Expensive, done by people, and it invalidates what was built on the old model.
- **Start simple.** Add structure only when compare demands it; a model with more freedom than the data can constrain will pass the tests for the wrong reason.

*The two tests here are the simplest that work. Real ones look at misfit by region, season, regime and lead time, and they are worth writing down as a benchmark before the model exists.*
:::

(bg-modeling-cycle-part2)=
## Part 2 · The six-step cycle: how a trusted method becomes a fast one

Model 2 passes compare. The inference that established it takes about a minute per scene, which is fine for one plume and hopeless for a satellite archive. The six-step cycle makes it fast without losing track of whether it is still right.

(fig-bg-modeling-cycle-7)=
:::::::{div}
:class: gs-figure gs-mc-fig

::::::{div}
:class: gs-scroll

:::::{div}
:class: gs-mc-six

:::{div}
:class: gs-mc-sixlab gs-mc-co

oracle: step 2 is the trusted reference for steps 3 to 5
:::

:::{div}
:class: gs-mc-gap

<span class="gs-mc-gap"></span>
:::

:::{div}
:class: gs-mc-or-t gs-mc-t-s gs-mc-co

<span class="gs-mc-gap"></span>
:::

:::{div}
:class: gs-mc-or-t gs-mc-co

<span class="gs-mc-hd"></span>
:::

:::{div}
:class: gs-mc-or-t gs-mc-co

<span class="gs-mc-hd"></span>
:::

:::{div}
:class: gs-mc-or-t gs-mc-t-e gs-mc-co

<span class="gs-mc-hd"></span>
:::

:::{div}
:class: gs-mc-box gs-mc-sea gs-mc-nx

<span class="gs-mc-b">1 simple model</span>
:::

:::{div}
:class: gs-mc-box gs-mc-or gs-mc-nx

<span class="gs-mc-b">2 model-based</span>
:::

:::{div}
:class: gs-mc-box gs-mc-ex gs-mc-nx

<span class="gs-mc-b">3 emulator</span>
:::

:::{div}
:class: gs-mc-box gs-mc-ex gs-mc-nx

<span class="gs-mc-b">4 emulator-based</span>
:::

:::{div}
:class: gs-mc-box gs-mc-ex

<span class="gs-mc-b">5 amortized</span>
:::

:::{div}
:class: gs-mc-tr-t gs-mc-t-s gs-mc-cs

<span class="gs-mc-gap"></span>
:::

:::{div}
:class: gs-mc-tr-t gs-mc-t-nv gs-mc-cs

<span class="gs-mc-gap"></span>
:::

:::{div}
:class: gs-mc-tr-t gs-mc-cs

<span class="gs-mc-hu"></span>
:::

:::{div}
:class: gs-mc-tr-t gs-mc-t-nv gs-mc-cs

<span class="gs-mc-gap"></span>
:::

:::{div}
:class: gs-mc-tr-t gs-mc-t-e gs-mc-cs

<span class="gs-mc-hu"></span>
:::

:::{div}
:class: gs-mc-sixlab2 gs-mc-cs

{span .gs-mc-cs}`simulated $(\gvect{\theta}, \vect{y})$ pairs: the training data for steps 3 and 5`
:::

::::{div}
:class: gs-mc-foot

:::{div}
:class: gs-mc-fc

<span class="gs-mc-b">6 improve</span><span class="gs-mc-s">the outer loop</span>
:::

:::{div}
:class: gs-mc-fc

<span class="gs-mc-b gs-mc-fw">step 2</span><span class="gs-mc-s">against step 1</span>
:::

:::{div}
:class: gs-mc-fc

<span class="gs-mc-b gs-mc-fw">step 3</span><span class="gs-mc-s">against step 2</span>
:::

:::{div}
:class: gs-mc-fc

<span class="gs-mc-b gs-mc-fw">step 4</span><span class="gs-mc-s">against step 3</span>
:::

:::{div}
:class: gs-mc-fc

<span class="gs-mc-b gs-mc-fw">step 5</span><span class="gs-mc-s">against step 4</span>
:::
::::
:::::
::::::

:::{div}
:class: gs-figcap

The six-step cycle of the overview. Arrows along the row are the order of work. Dashed arrows are the feedback: who trains whom (green) and who checks whom (orange).
:::
:::::::

**1 · Simple model**

A generative story you can simulate: the parameters $\gvect{\theta}$ go through the model and the observation operator to a column map, plus Gaussian noise. One call takes 11 ms.

$$
\rOut{\vect{y}} = h(f(\rIn{\gvect{\theta}})) + \gvect{\varepsilon}
$$

$$
\gvect{\varepsilon} \sim \mathcal{N}(\vect{0}, \rCon{\sigma_\varepsilon}^2 \mat{I})
$$

| Role | Symbol | Name | Shape | Unit | Note |
|---|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{Q}$ | emission rate | `()` | kg s⁻¹ | with $a$ and $\varphi$, the entries of $\rIn{\gvect{\theta}}$: what we want to infer |
| | $\rIn{a}$ | spread coefficient | `()` | — | |
| | $\rIn{\varphi}$ | wind direction | `()` | degrees | |
| | $\rIn{\gvect{\theta}}$ | the entries $(Q, a, \varphi)$ together | `(3,)` | kg s⁻¹, —, degrees | |
| <span class="gs-role gs-role-ext">External input</span> | $\rExt{U}$ | wind speed | `()` | m s⁻¹ | from a forecast |
| <span class="gs-role gs-role-con">Constant</span> | $\rCon{\sigma_\varepsilon}$ | noise level | `()` | g m⁻² | of the retrieval |
| | $\gvect{\varepsilon}$ | noise draw | `(row, col)` | g m⁻² | |
| | $\rCon{f}$, $\rCon{h}$ | simulator and observation operator | $\mathbb{R}^3 \to \mathbb{R}^{D_y}$, $\mathbb{R}^{D_y} \to \mathbb{R}^{D_y}$ | | |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\vect{y}}$ | column map | `(row, col)` | g m⁻² | 11 ms per call; $\vect{y}$ is the flattened `(row, col)` map, $D_y = N_{\Omega_y} = 32 \times 32$ |

**2 · Model-based inference**

Invert the simple model slowly and carefully, by sampling its posterior. This is the trusted reference and the inner loop of the cycle; it takes 6 001 simulator calls and 67 s.

$$
p(\rOut{\gvect{\theta}} \mid \rIn{\vect{y}}) \propto p(\rIn{\vect{y}} \mid \rOut{\gvect{\theta}}) \rCon{p(\gvect{\theta})}
$$

| Role | Symbol | Name | Shape | Unit | Note |
|---|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\vect{y}}$ | observed column map | `(row, col)` | g m⁻² | one scene |
| <span class="gs-role gs-role-con">Constant</span> | $\rCon{f}$ | simulator | $\mathbb{R}^3 \to \mathbb{R}^{D_y}$ | |  |
| | $\rCon{h}$ | observation operator | $\mathbb{R}^{D_y} \to \mathbb{R}^{D_y}$ | |  |
| | $\rCon{p(\gvect{\theta})}$ | prior density | `()` | |  |
| <span class="gs-role gs-role-out">Output</span> | samples of $\rOut{\gvect{\theta}}$ | posterior samples | `(sample, 3)` | kg s⁻¹, —, degrees | 6 001 simulator calls, 67 s |

**3 · Emulator**

Learn the simulator from its own output: fit a fast stand-in $\hat{f}$ to pairs made with step 1. Afterwards one call takes 0.35 ms.

$$
\rOut{\gvect{\theta}_\text{emu}^\star} = \mathrm{argmin}_{\rOut{\gvect{\theta}_\text{emu}}} \mathbb{E}_{p(\gvect{\theta})} \left[ \Vert \rIn{f(\gvect{\theta})} - \hat{f}(\rIn{\gvect{\theta}}; \rOut{\gvect{\theta}_\text{emu}}) \Vert_2^2 \right]
$$

| Role | Symbol | Name | Shape | Unit | Note |
|---|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | pairs $\rIn{(\gvect{\theta}, f(\gvect{\theta}))}$ | training pairs: parameters and simulated maps | `(pair, 3), (pair, row, col)` | kg s⁻¹, —, degrees; g m⁻² | from step 1 |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\gvect{\theta}_\text{emu}^\star}$ | emulator weights | $\mathbb{R}^{D_\text{emu}}$ |  | 0.35 ms per call afterwards |

**4 · Emulator-based inference**

Rerun step 2 with the stand-in in place of the simulator. The same posterior now takes 3.2 s instead of 67 s.

$$
p(\rOut{\gvect{\theta}} \mid \rIn{\vect{y}}) \propto p(\rIn{\vect{y}} \mid \rOut{\gvect{\theta}}; \rPar{\gvect{\theta}_\text{emu}^\star}) p(\rOut{\gvect{\theta}})
$$

| Role | Symbol | Name | Shape | Unit | Note |
|---|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\vect{y}}$ | observed column map | `(row, col)` | g m⁻² | one scene |
| <span class="gs-role gs-role-par">Parameter</span> | $\rPar{\gvect{\theta}_\text{emu}^\star}$ | emulator weights | $\mathbb{R}^{D_\text{emu}}$ |  | frozen |
| <span class="gs-role gs-role-out">Output</span> | samples of $\rOut{\gvect{\theta}}$ | posterior samples | `(sample, 3)` | kg s⁻¹, —, degrees | 6 001 emulator calls, 3.2 s |

**5 · Amortized inference**

Skip the inversion altogether: train a network once on simulated pairs, so that it maps observations straight to a posterior. Each new scene then takes 0.46 ms.

$$
\rPar{\gvect{\nu}^\star} = \mathrm{argmin}_{\rPar{\gvect{\nu}}} \mathbb{E}_{p(\gvect{\theta}, \vect{y})} [-\log q(\rIn{\gvect{\theta}} \mid \rIn{\vect{y}}; \rPar{\gvect{\nu}})]
$$

$$
q(\rIn{\gvect{\theta}} \mid \rIn{\vect{y}}; \rPar{\gvect{\nu}^\star}) \approx p(\rIn{\gvect{\theta}} \mid \rIn{\vect{y}})
$$

| Role | Symbol | Name | Shape | Unit | Note |
|---|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | pairs $\rIn{(\gvect{\theta}, \vect{y})}$ | training pairs: parameters and noisy maps | `(pair, 3), (pair, row, col)` | kg s⁻¹, —, degrees; g m⁻² | from step 1, with noise added |
| <span class="gs-role gs-role-par">Parameter</span> | $\rPar{\gvect{\nu}^\star}$ | network weights | $\mathbb{R}^{D_\nu}$ |  | trained once |
| <span class="gs-role gs-role-out">Output</span> | mean and spread of $\rOut{\gvect{\theta}}$ | posterior mean and spread | `(3,), (3,)` | kg s⁻¹, —, degrees | 0.46 ms per scene |

(bg-modeling-cycle-s1)=
### Step 1 · Simple model

The generative story: parameters go through the physics $f$ and the instrument $h$, and noise is added. It serves twice: as the thing step 2 inverts, and as a source of as many labelled examples as you care to simulate. Here, 4 000 pairs took 45 s.

(bg-modeling-cycle-s2)=
### Step 2 · Model-based inference: the oracle

The classical method, already run above as the inner loop: 6 001 simulator calls, 67 s. It is called the oracle because it is the most trusted reference available, and not because it is exact. Everything faster is judged against it.

(bg-modeling-cycle-s3)=
### Step 3 · Emulator

A cheap function trained to imitate the simulator. This one compresses the simulated maps to 40 numbers and learns how those numbers depend on the parameters. Its referee is step 1: on 300 simulations it never saw, how far is it from the simulator, in units of the observation noise?

```python
class Emulator:
    """f̂(θ; θ_emu): θ → principal components of the field → field."""

    def __init__(self, components=40, seed=0):
        self.scale_in = sklearn.preprocessing.StandardScaler()
        self.basis = sklearn.decomposition.PCA(components, random_state=seed)
        self.scale_out = sklearn.preprocessing.StandardScaler()
        self.network = sklearn.neural_network.MLPRegressor(
            hidden_layer_sizes=(128, 128), max_iter=3000, tol=1e-6, random_state=seed
        )

    def fit(self, thetas, fields):
        # the field is linear in Q, so emulate the field per unit rate
        unit = fields.reshape(len(fields), -1) / thetas[:, :1]
        codes = self.scale_out.fit_transform(self.basis.fit_transform(unit))
        self.network.fit(self.scale_in.fit_transform(thetas[:, 1:]), codes)
        return self

    def __call__(self, theta):
        code = self.network.predict(self.scale_in.transform(np.atleast_2d(theta)[:, 1:]))
        unit = self.basis.inverse_transform(self.scale_out.inverse_transform(code))
        return (theta[0] * unit).reshape(SIDE, SIDE)
```

| Training pairs | Error against the simulator | Time to fit |
|---|---|---|
| 250 | 0.23 × the noise | 2 s |
| 1 000 | 0.12 × the noise | 7 s |
| 4 000 | 0.07 × the noise | 25 s |

This table is step 6 at work on step 3: measure against the ground truth, change something (here, the amount of training data), measure again. At 0.07 × the noise the emulator's error is small beside the noise in the scene, and each call costs 0.35 ms where the simulator costs 11 ms.

(bg-modeling-cycle-s4)=
### Step 4 · Emulator-based inference

Step 2 again, with the emulator in place of the simulator. Nothing else changes, which is what makes the comparison clean: any difference from step 2 is the emulator's doing.

(fig-bg-modeling-cycle-8)=
::::::{div}
:class: gs-figure gs-mc-fig

:::::{div}
:class: gs-scroll

::::{div}
:class: gs-mc-est

{span .gs-mc-gh}`$Q$ · emission rate`{span .gs-mc-un}`$\mathrm{kg\ s^{-1}}$`

<span class="gs-mc-lbl">step 2 · simulator</span>

:::{div}
:class: gs-mc-trk

<span class="gs-mc-tr" style="left:42.0%"></span><span class="gs-mc-iv gs-mc-iv-o" style="left:21.8%;width:39.3%"></span><span class="gs-mc-pt" style="left:41.4%"></span>
:::

{span .gs-mc-val}`$2.00 \pm 0.03$`

<span class="gs-mc-lbl">step 4 · emulator</span>

:::{div}
:class: gs-mc-trk

<span class="gs-mc-tr" style="left:42.0%"></span><span class="gs-mc-iv gs-mc-iv-s" style="left:25.7%;width:39.5%"></span><span class="gs-mc-pt" style="left:45.5%"></span>
:::

{span .gs-mc-val}`$2.01 \pm 0.03$`

<span class="gs-mc-lbl">step 5 · amortized</span>

:::{div}
:class: gs-mc-trk

<span class="gs-mc-tr" style="left:42.0%"></span><span class="gs-mc-iv gs-mc-iv-e" style="left:0.0%;width:100.0%"></span><span class="gs-mc-pt" style="left:50.0%"></span>
:::

{span .gs-mc-val}`$2.02 \pm 0.08$`

:::{div}
:class: gs-mc-tlab

{span .gs-mc-tq}`truth $2.00$`
:::

{span .gs-mc-gh}`$a$ · spread coefficient`<span class="gs-mc-un">—</span>

<span class="gs-mc-lbl">step 2 · simulator</span>

:::{div}
:class: gs-mc-trk

<span class="gs-mc-tr" style="left:21.6%"></span><span class="gs-mc-iv gs-mc-iv-o" style="left:13.1%;width:42.7%"></span><span class="gs-mc-pt" style="left:34.5%"></span>
:::

{span .gs-mc-val}`$0.310 \pm 0.010$`

<span class="gs-mc-lbl">step 4 · emulator</span>

:::{div}
:class: gs-mc-trk

<span class="gs-mc-tr" style="left:21.6%"></span><span class="gs-mc-iv gs-mc-iv-s" style="left:19.6%;width:53.3%"></span><span class="gs-mc-pt" style="left:46.3%"></span>
:::

{span .gs-mc-val}`$0.318 \pm 0.012$`

<span class="gs-mc-lbl">step 5 · amortized</span>

:::{div}
:class: gs-mc-trk

<span class="gs-mc-tr" style="left:21.6%"></span><span class="gs-mc-iv gs-mc-iv-e" style="left:0.0%;width:100.0%"></span><span class="gs-mc-pt" style="left:50.0%"></span>
:::

{span .gs-mc-val}`$0.321 \pm 0.023$`

:::{div}
:class: gs-mc-tlab

{span .gs-mc-ta}`truth $0.300$`
:::

{span .gs-mc-gh}`$\varphi$ · wind direction`<span class="gs-mc-un">degrees</span>

<span class="gs-mc-lbl">step 2 · simulator</span>

:::{div}
:class: gs-mc-trk

<span class="gs-mc-tr" style="left:40.2%"></span><span class="gs-mc-iv gs-mc-iv-o" style="left:28.2%;width:21.7%"></span><span class="gs-mc-pt" style="left:39.0%"></span>
:::

{span .gs-mc-val}`$11.96 \pm 0.24$`

<span class="gs-mc-lbl">step 4 · emulator</span>

:::{div}
:class: gs-mc-trk

<span class="gs-mc-tr" style="left:40.2%"></span><span class="gs-mc-iv gs-mc-iv-s" style="left:28.9%;width:22.2%"></span><span class="gs-mc-pt" style="left:40.0%"></span>
:::

{span .gs-mc-val}`$11.99 \pm 0.25$`

<span class="gs-mc-lbl">step 5 · amortized</span>

:::{div}
:class: gs-mc-trk

<span class="gs-mc-tr" style="left:40.2%"></span><span class="gs-mc-iv gs-mc-iv-e" style="left:0.0%;width:100.0%"></span><span class="gs-mc-pt" style="left:50.0%"></span>
:::

{span .gs-mc-val}`$12.36 \pm 1.11$`

:::{div}
:class: gs-mc-tlab

{span .gs-mc-tp}`truth $12.00$`
:::
::::
:::::

:::{div}
:class: gs-figcap

The same scene, three ways to infer from it. Bars are 90 % intervals. Step 4 lands on step 2; step 5 is close and says, with its wider bars, that it is less sure.
:::
::::::

| Step 4 against step 2 | Emission rate | Spread coefficient | Wind direction |
|---|---|---|---|
| Shift of the mean, in step-2 widths | 0.34 | 0.91 | 0.15 |
| Ratio of the widths | 1.01 | 1.24 | 1.02 |

The means agree to within one posterior width and the widths to within 20 %, for 3.2 s where step 2 took 67 s.

(bg-modeling-cycle-s5)=
### Step 5 · Amortized inference

The last step removes the sampler. A network is trained on simulated scenes to output the answer directly: a mean and a spread for each parameter. All the cost is paid in training; a new scene takes one forward pass.

```python
class Amortized:
    """q(θ | y; ν): scene → a Gaussian over θ, in one forward pass."""

    def __init__(self, hidden=(128, 128), seed=0):
        self.basis = sklearn.decomposition.PCA(60, random_state=seed)
        self.scale = sklearn.preprocessing.StandardScaler()
        self.scale_theta = sklearn.preprocessing.StandardScaler()
        options = dict(max_iter=600, tol=1e-6, early_stopping=True, random_state=seed)
        self.mean = sklearn.neural_network.MLPRegressor(hidden_layer_sizes=hidden, **options)
        self.spread = sklearn.neural_network.MLPRegressor(hidden_layer_sizes=(64, 64), **options)

    def features(self, scenes):
        return self.basis.transform(scenes.reshape(len(scenes), -1))

    def fit(self, thetas, scenes):
        half = len(thetas) // 2
        self.basis.fit(scenes.reshape(len(scenes), -1))
        features = self.scale.fit_transform(self.features(scenes))
        targets = self.scale_theta.fit_transform(thetas)
        # ν for the mean, on the first half
        self.mean.fit(features[:half], targets[:half])
        # ν for the spread, on the second half's squared errors: log e² ≈ log σ² − 1.27
        error = targets[half:] - self.mean.predict(features[half:])
        self.spread.fit(features[half:], np.log(error**2 + 1e-9) + 1.27)
        return self

    def __call__(self, scene):
        features = self.scale.transform(self.features(scene[None]))
        mean = self.scale_theta.inverse_transform(self.mean.predict(features))[0]
        std = np.sqrt(np.exp(self.spread.predict(features)[0])) * self.scale_theta.scale_
        return mean, std
```

| Amortized map | Training scenes | Mean off by (step-4 widths): Q, a, φ | Its width ÷ step 4's: Q, a, φ | 90 % intervals contain the truth | Time to fit |
|---|---|---|---|---|---|
| First try | 16 000 | 2.0, 3.1, 9.1 | 5.8, 7.0, 14.1 | 96%, 92%, 93% | 7 s |
| After the improve step | 48 000 | 1.6, 1.6, 3.4 | 2.6, 2.6, 4.6 | 93%, 94%, 88% | 50 s |

Step 5's referee is step 4, on twenty fresh scenes. The first map is blunt: its best guess sits 2.0 to 9.1 posterior widths from where the sampler puts it, depending on the parameter. It is honest about that, though: its own error bars are several times wider, and they contain the truth as often as they claim. A larger network on three times the data closes most of the gap. It is still less sharp than the sampler, at 0.46 ms a scene.

(fig-bg-modeling-cycle-9)=
::::::{div}
:class: gs-figure gs-mc-fig

:::::{div}
:class: gs-scroll

::::{div}
:class: gs-mc-cost

<span class="gs-mc-title">Cost of one query (one scene in, one posterior out), log scale</span>

<span class="gs-mc-lbl">step 2 · simulator in the loop</span>

:::{div}
:class: gs-mc-ctk

<span class="gs-mc-bar gs-mc-bar-o" style="width:97.1%"></span>{span .gs-mc-bv}`$66.6\ \mathrm{s}$`
:::

<span class="gs-mc-lbl">step 4 · emulator in the loop</span>

:::{div}
:class: gs-mc-ctk

<span class="gs-mc-bar" style="width:75.0%"></span>{span .gs-mc-bv}`$3.2\ \mathrm{s}$`
:::

<span class="gs-mc-lbl">step 5 · one forward pass</span>

:::{div}
:class: gs-mc-ctk

<span class="gs-mc-bar" style="width:11.0%"></span>{span .gs-mc-bv}`$0.46\ \mathrm{ms}$`
:::

:::{div}
:class: gs-mc-axis

{span .gs-mc-k0}`$0.1\ \mathrm{ms}$`{span .gs-mc-k1}`$10\ \mathrm{ms}$`{span .gs-mc-k2}`$1\ \mathrm{s}$`{span .gs-mc-k3}`$100\ \mathrm{s}$`
:::

{span .gs-mc-cfoot}`Paid once, up front: $45\ \mathrm{s}$ of simulations, $25\ \mathrm{s}$ to fit the emulator, $50\ \mathrm{s}$ to fit the amortized map.`
::::
:::::

:::{div}
:class: gs-figcap

Moving right along the six steps, each query gets cheaper by orders of magnitude, because work is moved to a one-off training stage. Here step 4 pays for itself by the second scene.
:::
::::::

(bg-modeling-cycle-s6)=
### Step 6 · Improve

| To improve | Score it against | On this page |
|---|---|---|
| Step 2, the inference | step 1: simulate with known parameters, check they are recovered | the truth lies inside the posterior of model 2: Q 2.00 ± 0.03 for a true 2.00 |
| Step 3, the emulator | step 1: the simulator it replaces | error 0.23 → 0.07 × the noise as training grew |
| Step 4, emulator-based inference | step 2: the oracle's posterior | means within 0.9 widths, widths within 24 % |
| Step 5, the amortized map | step 4, and the truth on simulated scenes | up to 9.1 widths off → at most 3.4; error bars checked |
| The model itself | observations, through compare | the outer loop: model 1 → model 2 |

Step 6 is shared by all the others, and its last row is the outer loop of the modeling cycle. That is where the two cycles join.

(bg-modeling-cycle-join)=
## How the two cycles fit together

(fig-bg-modeling-cycle-10)=
::::::{div}
:class: gs-figure gs-mc-fig

:::::{div}
:class: gs-scroll

::::{div}
:class: gs-mc-nest

<span class="gs-mc-title">How the two cycles nest</span>

:::{div}
:class: gs-mc-box gs-mc-plain gs-mc-c2 gs-mc-r2

<span class="gs-mc-b">The model</span><span class="gs-mc-s">conceptual model, equations, code</span><span class="gs-mc-rl gs-mc-cs" style="left:-22px;top:50%;bottom:0"></span><span class="gs-mc-st gs-mc-cs gs-mc-hr" style="left:-22px;width:22px;top:50%"></span><span class="gs-mc-rl gs-mc-co" style="right:-22px;top:68%;bottom:0"></span><span class="gs-mc-st gs-mc-co gs-mc-hl" style="left:100%;right:-22px;top:68%"></span><span class="gs-mc-rl gs-mc-co gs-mc-dash" style="right:-44px;top:28%;bottom:0"></span><span class="gs-mc-st gs-mc-co gs-mc-dash gs-mc-hl" style="left:100%;right:-44px;top:28%"></span>
:::

:::{div}
:class: gs-mc-nl gs-mc-c1 gs-mc-r3 gs-mc-rs2

{span}`update $\gvect{\theta}$, run again`
:::

:::{div}
:class: gs-mc-dn gs-mc-c2 gs-mc-r3

<span class="gs-mc-rl gs-mc-cs" style="left:-22px;top:0;bottom:0"></span><span class="gs-mc-rl gs-mc-co" style="right:-22px;top:0;bottom:0"></span><span class="gs-mc-rl gs-mc-co gs-mc-dash" style="right:-44px;top:0;bottom:0"></span>
:::

:::{div}
:class: gs-mc-box gs-mc-or gs-mc-c2 gs-mc-r4

{span .gs-mc-b}`Step 2: estimate $\gvect{\theta}$`<span class="gs-mc-s">the inner loop of the modeling cycle</span><span class="gs-mc-rl gs-mc-cs" style="left:-22px;top:0;height:50%"></span><span class="gs-mc-st gs-mc-cs" style="left:-22px;width:22px;top:50%"></span><span class="gs-mc-rl gs-mc-co" style="right:-22px;top:0;bottom:0"></span><span class="gs-mc-rl gs-mc-co gs-mc-dash" style="right:-44px;top:0;bottom:0"></span>
:::

:::{div}
:class: gs-mc-nr gs-mc-c3 gs-mc-r4

systematic misfit: change the model
:::

:::{div}
:class: gs-mc-dn gs-mc-c2 gs-mc-r5

<span class="gs-mc-rl gs-mc-co" style="right:-22px;top:0;bottom:0"></span><span class="gs-mc-rl gs-mc-co gs-mc-dash" style="right:-44px;top:0;bottom:0"></span>
:::

:::{div}
:class: gs-mc-box gs-mc-plain gs-mc-c2 gs-mc-r6

<span class="gs-mc-b">Compare</span><span class="gs-mc-s">random or systematic?</span><span class="gs-mc-rl gs-mc-co" style="right:-22px;top:0;height:50%"></span><span class="gs-mc-st gs-mc-co" style="left:100%;right:-22px;top:50%"></span><span class="gs-mc-rl gs-mc-co gs-mc-dash" style="right:-44px;top:0;bottom:0"></span>
:::

:::{div}
:class: gs-mc-nr gs-mc-c3 gs-mc-r6 gs-mc-rs2

step 6, when it changes the structure
:::

:::{div}
:class: gs-mc-dn gs-mc-c2 gs-mc-r7

<span class="gs-mc-nrand">random</span><span class="gs-mc-rl gs-mc-co gs-mc-dash" style="right:-44px;top:0;bottom:0"></span>
:::

:::{div}
:class: gs-mc-box gs-mc-ex gs-mc-c2 gs-mc-r8

<span class="gs-mc-b">Steps 3 to 5</span><span class="gs-mc-s">emulator, emulator-based, amortized</span><span class="gs-mc-rl gs-mc-co gs-mc-dash" style="right:-44px;top:0;height:50%"></span><span class="gs-mc-st gs-mc-co gs-mc-dash" style="left:100%;right:-44px;top:50%"></span>
:::

:::{div}
:class: gs-mc-nfoot gs-mc-r9

A change of model sends everything trained on the old one (steps 3 to 5) back to be retrained.
:::
::::
:::::

:::{div}
:class: gs-figcap

The six-step cycle sits inside the modeling cycle. Step 2 *is* the inner loop; the outer loop is step 6 when it changes the model. The fast steps inherit whatever the model gets wrong, so they are built only after compare says “random”.
:::
::::::

:::{tip} What the feedback buys, and what it costs
- **The classical method is never retired.** It becomes the referee. Without step 2 there is nothing to say whether steps 3 to 5 are right.
- **Each fast step is trusted only as far as it was tested.** The emulator was trained inside a box of parameter values; outside it, nothing is promised.
- **Error bars need their own check.** A network's stated spread is a prediction like any other; count how often its intervals contain the truth.
- **A structural change resets the fast steps.** The emulator and the amortized map were trained on model 2's simulations. Change the model and they are confidently describing the old one.
- **Every arrow is a benchmark.** Each comparison in the table above has a fixed input, a reference and a score, so it can be rerun whenever anything changes.

*The costs are real: a simulation budget up front, a training pipeline to maintain, and the discipline to rerun the referees.*
:::

(bg-modeling-cycle-examples)=
## Three worked examples

The toy above is plain NumPy. The three pages that follow do the same on the stack's own libraries, at three levels of one problem.

(fig-bg-modeling-cycle-11)=
:::::{div}
:class: gs-figure gs-mc-fig

::::{div}
:class: gs-mc-chain

<span class="gs-mc-title">One facility, three questions, each answer the next one's input</span>

:::{div}
:class: gs-mc-box gs-mc-ex

<span class="gs-mc-b">Radiance cube</span><span class="gs-mc-s">what the sensor recorded</span>
:::

:::{div}
:class: gs-mc-dn

<span class="gs-mc-dl">radiance per pixel and band</span>
:::

:::{div}
:class: gs-mc-box gs-mc-sea

<span class="gs-mc-b">Example 1 · Retrieval</span><span class="gs-mc-s">radtrax · how much gas in each pixel?</span>
:::

:::{div}
:class: gs-mc-dn

{span .gs-mc-dl}`column map $\pm \sigma$`
:::

:::{div}
:class: gs-mc-box gs-mc-sea

<span class="gs-mc-b">Example 2 · Quantification</span><span class="gs-mc-s">plumax · how much is coming out?</span>
:::

:::{div}
:class: gs-mc-dn

{span .gs-mc-dl}`one emission rate $\pm \sigma$ per overpass`
:::

:::{div}
:class: gs-mc-box gs-mc-sea

<span class="gs-mc-b">Example 3 · Persistency</span><span class="gs-mc-s">plumax · how often, and how much in a year?</span>
:::

:::{div}
:class: gs-mc-dn

<span class="gs-mc-dl">rate, wait time, annual total</span>
:::
::::

:::{div}
:class: gs-figcap

The three examples are one chain. Each page runs the modeling cycle on its own link and hands its output, with its uncertainty, to the next.
:::
:::::

|  | 1 · Retrieval | 2 · Quantification | 3 · Persistency |
|---|---|---|---|
| Question | How much extra methane in each pixel? | How much is the facility emitting? | How often does it emit? |
| First model | Matched filter | Integrated mass enhancement | Detection fraction |
| What compare found | ×0.37 over dark ground, ×1.08 over bright, an offset off-plume | Nothing to compare at first; then a residual with reduced χ² 2.09 | 9 %, 20 % or 37 % by instrument and hour |
| Structural changes | Plume-free background, per-pixel sensitivity, saturation | A model that predicts the image, then its direction | A rate thinned by detection and coverage, then a daily cycle |
| After them | ×0.99 and ×0.98; mass ×1.00 | χ² 0.99; line density 0.500 for a true 0.50 kg m⁻¹ | χ² 4.0 → 0.3; 2 007 events a year for a true 2 216 |
| The referee | Nonlinear retrieval, 75 s a scene | NUTS on the same posterior, 12 s | Counts in groups of overpasses the fit did not single out |
| Six steps used | 1, 2, 3, 4 and 6 | 1, 2 and 6; the model is cheap, so 3 and 4 are skipped | 1 and 2; the careful fit is already fast |
| What no model could supply | Real spectroscopy | The wind speed | The hours nobody looks |

:::{tip} What the three have in common
- **The first job is a model that predicts the observation.** Two of the three first methods return a number and no prediction, so compare has nothing to hold. Replacing them comes before improving them.
- **A slow reference, kept.** Each fast method is judged against a slower one that makes fewer assumptions, and the reference is checked first.
- **One misfit, one change.** Every structural change is tied to a pattern in the misfit and to the assumption it breaks. Nothing is tuned to make numbers agree.
- **Errors travel down the chain.** A retrieval bias becomes a rate bias; a level cannot repair the one below it.
- **Some limits are on the observing side.** The wind and the unobserved hours are not fixed by any model. They are the dashed arrow of the first figure.

*[Example 1](#bg-cycle-retrieval) · [Example 2](#bg-cycle-quantification) · [Example 3](#bg-cycle-persistency)*
:::

(bg-modeling-cycle-stack)=
## Where each piece lives

The same structure exists outside the stack: variational and ensemble data assimilation are step 2 in weather and ocean centres; learned weather models and learned radiative-transfer codes are step 3; simulation-based inference, in particular neural posterior estimation, is step 5. In the stack, from the overview:

| Step | Lives in |
|---|---|
| 1 · Simple model | the GeoModels layer: somax, plumax, radtrax |
| 2 · Model-based inference | pipekit's cycle with classical analysis steps (filterax, vardax, pyrox) |
| 3 · Emulator | pipekit-train's simulation dataset; the model registry of pipekit-experiment |
| 4 · Emulator-based inference | pipekit's cycle with a neural forward model |
| 5 · Amortized inference | pipekit-train with gauss_flows or pyrox |
| 6 · Improve | pipekit-evaluate benchmarks, rerun and compared row by row, with lineage in pipekit-experiment |
| Compare | pipekit-evaluate; xrtoolz for verification of fields |

(bg-modeling-cycle-where-this-goes-next)=
## Where this goes next

| Idea here | Shows up as |
|---|---|
| The two loops and the six steps | axes 1 and 3 of the [overview](../overview.md), with the equations in full |
| One model, one transition | [processing levels](#bg-processing-levels): every transition between levels can go through its own six steps |
| A model, an algorithm, a step, a recipe | [the role ladder](#bg-role-ladder): where the simulator, the sampler and the cycle sit in a library |
| Rerunning the referees | [versions and identity](#bg-versions-identity) and [recipe registries](../design/recipe_registries.md): which model, which weights, which data made a score |

:::{admonition} Sources and status
:class: dropdown
Sources: the modeling cycle and the six-step cycle are those of the GeoStack overview (axes 1 and 3), whose figures this page redraws and whose equations it uses. The example is `notebooks/background/modeling_cycle.py` (314 lines of NumPy, SciPy and scikit-learn), run as shown on a synthetic scene, with its recorded output in `docs/images/background_modeling_cycle/`; every random draw is seeded, and two runs on one machine gave the same numbers apart from the timings; no GeoStack package is used. The sampler is a plain random-walk Metropolis; the emulator and the amortized map are small multilayer networks on principal components, and the amortized map assumes a Gaussian posterior per parameter. Timings are from one 2-core machine. The examples from outside the stack are named from what I know and were not re-checked online.
:::
