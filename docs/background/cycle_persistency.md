---
title: "Seen on one overpass in five: how often does a facility emit?"
subtitle: "GeoStack · background · the modeling cycle · example 3 of 3 · L4 → L5"
short_title: "3 · Persistency"
description: "The third worked example of the modeling cycle. Persistency as a ladder of models: the detection fraction, a Poisson process thinned by detection and coverage, and a rate with a daily cycle, with the likelihood derived, the conjugate posterior for a constant rate, and the operational metrics as integrals of the fitted rate."
label: bg-cycle-persistency
date: "2026-12-03"
keywords:
  - persistency
  - thinned point process
  - probability of detection
  - emission inventory
  - modeling cycle
  - plumax
---

+++ {"part": "abstract"}

The third worked example of [the modeling cycle](#bg-modeling-cycle). Examples [1](#bg-cycle-retrieval) and [2](#bg-cycle-quantification) turned one overpass into one emission rate. A year of overpasses gives a catalogue, and the question becomes how persistent the source is. The usual first answer is the share of overpasses with a detection. Deriving what that share actually measures shows it mixes the source with the sensor, so the next model describes the source in its own time: events at a rate, sizes from a distribution, thinned by what each instrument can see while it is looking. Its likelihood is derived here, it has a closed-form posterior when the rate is constant, and the questions operations ask become integrals of the fitted rate.

+++

:::{important} TL;DR: a detection fraction describes the looking; a rate describes the source
- **The fraction is a property of the sensor.** For a Poisson source, $\mathbb{P}(\text{detection at an overpass}) = 1 - \exp(-\Lambda_w P_\text{eff})$, where $P_\text{eff}$ is the share of events the instrument can see. The same facility is "persistent" 18 % of the time to one sensor and 5 % to another.
- **A thinned marked point process separates the two.** Events at rate $\rho(t)$, sizes $Q \sim p(Q)$, kept with probability $P_d(Q)$ inside coverage windows. The likelihood has one term per detection and one per window, including the windows that saw nothing.
- **A constant rate has a closed-form posterior.** Gamma prior, Gamma posterior: $\rho \mid \text{data} \sim \mathrm{Gamma}(a_0 + N_\text{det}, b_0 + \sum_w \vert w \vert P_{\text{eff},w})$.
- **The next misfit is the hour of the day.** If detections cluster by overpass time beyond what the windows explain, the rate needs a daily cycle.
- **Detections overstate the typical event and understate the total.** The sensitive sensor's detections average 3 300 kg h⁻¹ against a true 2 750; the coarse one's 7 300. The fitted model corrects both, because it knows the coverage and the detection curves.
:::

(bg-cycle-persistency-operators)=
## The operators

**1 · The facility**

A generative story of when the facility emits, how big each event is, and who saw it. Events arrive as a Poisson process with a daily cycle, sizes are lognormal, and an event is detected with the instrument's detection probability if an overpass window covers it.

$$
\{\rOut{t_i}\} \sim \mathrm{PoissonProcess}(\rho(t))
$$

$$
\rOut{Q_i} \sim \mathrm{LogNormal}(\rPar{\mu_Q}, \rPar{\sigma_Q}^2)
$$

$$
\rOut{\delta_i} \sim \mathrm{Bernoulli}\left(\rCon{P_d}(\rOut{Q_i})\right) \text{ if } \rOut{t_i} \in \rExt{w} \text{ for some window } \rExt{w}
$$

| Role | Symbol | Name | Shape | Unit | Note |
|---|---|---|---|---|---|
| <span class="gs-role gs-role-par">Parameter</span> | $\rPar{\rho_0}$ | mean rate | `()` | day⁻¹ | |
| | $\rPar{A}$ | cycle amplitude | `()` | day⁻¹ | |
| | $\rPar{t_\text{peak}}$ | peak hour | `()` | h | |
| <span class="gs-role gs-role-par">Parameter</span> | $\rPar{\mu_Q}$ | log-size mean | `()` | log kg h⁻¹ | of the event sizes |
| | $\rPar{\sigma_Q}$ | log-size spread | `()` | — | |
| <span class="gs-role gs-role-ext">External input</span> | $\rExt{\{w\}}$ | overpass windows | `(window,)` | days | who was looking when |
| <span class="gs-role gs-role-con">Constant</span> | $\rCon{P_d^{(j)}(Q)}$ | detection probability | — | — | published curve of instrument $j$ |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\{(t_i, Q_i) : \delta_i = 1\}}$ | detected events | `(event,)` | days, kg h⁻¹ | the catalogue, eq. 3 |

**2 · Thinned point-process fit**

Fit the story to the catalogue with NUTS over the rate, the sizes and the detection curves. The likelihood counts the detections and also the windows that saw nothing, through the number of events each window should have caught.

$$
P_{\text{eff},w}(\rOut{\gvect{\theta}}) = \int p(Q; \rOut{\gvect{\theta}}) P_{d,w}(Q) \mathrm{d}Q
$$

$$
\mathcal{L}_\text{NLL}(\rOut{\gvect{\theta}}) = -\sum_i \left[\log \rho(\rIn{t_i}) + \log p(\rIn{Q_i}) + \log P_{d,w_i}(\rIn{Q_i})\right] + \sum_w \rEst{\Lambda_w} P_{\text{eff},w}(\rOut{\gvect{\theta}})
$$

| Role | Symbol | Name | Shape | Unit | Note |
|---|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{t_i}$ | detection times | `(event,)` | days | |
| | draws of $\rIn{Q_i}$ | emission rates | `(event, draw)` | kg h⁻¹ | each with example 2's uncertainty |
| <span class="gs-role gs-role-ext">External input</span> | $\rExt{\{w\}}$ | overpass windows | `(window,)` | days | also the windows that saw nothing |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{\Lambda_w = \int_w \rho(t) \mathrm{d}t}$ | expected events per window | `(window,)` | events | |
| <span class="gs-role gs-role-out">Output</span> | draws of $\rOut{\gvect{\theta}}$ | posterior draws | `(draw, …)` | | |

**3 · Persistency metrics**

Read off what operations ask for, as functions of the fitted rate: the chance of at least one event in the next $h$ hours, the expected wait for the next one, and the mass emitted over a period.

$$
\mathbb{P}(N(t, t + h) \ge 1) = 1 - \exp(-\Lambda(t, t + h))
$$

$$
\mathbb{E}[\Delta t \mid t_0] = \int_0^\infty \exp(-\Lambda(t_0, t_0 + \tau)) \mathrm{d}\tau
$$

$$
\rOut{M} = \Lambda(0, T) \mathbb{E}_{p(Q)}[Q] \rCon{t_\text{dur}}
$$

| Role | Symbol | Name | Shape | Unit | Note |
|---|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | draws of $\rIn{\gvect{\theta}}$ | posterior draws | `(draw, …)` | | |
| <span class="gs-role gs-role-con">Constant</span> | $\rCon{t_\text{dur}}$ | event duration | `()` | h | |
| <span class="gs-role gs-role-out">Output</span> | occurrence | chance of an event | `(draw,)` | — | eq. 1 |
| | wait | expected wait | `(draw,)` | h | eq. 2 |
| | count | expected event count | `(draw,)` | events | eq. 3 |
| | mass | emitted mass | `(draw,)` | kg | eq. 3 |

(bg-cycle-persistency-example)=
## The running example

:::{admonition} Running example: the same facility, for a year
:class: seealso
The facility does not leak steadily. It emits in events of about three hours, and the events vary in size: the 7 200 kg h⁻¹ of examples 1 and 2 was one of the larger ones. Two instruments pass over on clear days. An overpass sees the events that began in the three hours before it. Each detection arrives as example 2 delivered it: a rate with a spread of 0.33 in its logarithm. The facility and its instruments are illustrative; the numbers below are computed from them.

| Quantity | Symbol | Value | Unit |
|---|---|---|---|
| Mean event rate | $\rho_0$ | 2 | events day⁻¹ |
| Event duration, visibility window | $t_\text{dur}$, $\vert w \vert$ | 3 | h |
| Size distribution | $p(Q)$ | lognormal, median 1 500, $\sigma_Q$ = 1.1 | kg h⁻¹ |
| Mean event size | $\mathbb{E}_{p(Q)}[Q] = e^{\mu_Q + \sigma_Q^2 / 2}$ | 2 747 | kg h⁻¹ |
| Hyperspectral sensor: half-detection size, slope | $Q_{50}$, $\gamma_\text{det}$ | 500, 3 | kg h⁻¹, — |
| Multispectral sensor: half-detection size, slope | $Q_{50}$, $\gamma_\text{det}$ | 4 000, 3 | kg h⁻¹, — |
| Clear hyperspectral overpasses in the year | $N_\text{window}$ | 120 | — |
| Events and methane in the year (truth) | $\Lambda(0, T)$, $M$ | 730, 6 016 | events, t |
:::

(bg-cycle-persistency-notation)=
## Notation

$i$ indexes detected events, $w$ coverage windows and $j$ instruments. $N_\text{det}$, $N_\text{window}$ and $N_\text{hit}$ count detections, overpass windows and windows with a detection. Time $t$ is in days; the hour of the day is its fractional part.

| Symbol | Role | Shape | Unit |
|---|---|---|---|
| $t_i, Q_i$ | observation · time and emission rate of detection $i$ | $\mathbb{R}$, $\mathbb{R}$ | days, kg h⁻¹ |
| $\rho(t)$ | state · event rate (intensity) | function of $t$ | events day⁻¹ |
| $\Lambda(t_1, t_2)$ | est · expected events between two times, $\int_{t_1}^{t_2} \rho$ | $\mathbb{R}$ | events |
| $p(Q; \mu_Q, \sigma_Q)$ | state · size distribution of events | density | (kg h⁻¹)⁻¹ |
| $P_d^{(j)}(Q)$ | const · probability that instrument $j$ detects an event of size $Q$ | $[0, 1]$ | — |
| $P_{\text{eff},w}$ | est · share of events detectable in window $w$ | $[0, 1]$ | — |
| $t_\text{dur}$ | const · event duration | $\mathbb{R}$ | h |
| $M$ | out · methane emitted in the window $[0, T]$ | $\mathbb{R}$ | kg |
| $T$ | const · horizon of the metrics | $\mathbb{R}$ | days |
| $h$ | const · length of a visit | $\mathbb{R}$ | h |
| $t_0, \Delta t$ | const · start of the wait, and the wait for the next event | $\mathbb{R}$, $\mathbb{R}$ | days, days |
| $a_0, b_0$ | const · shape and rate of the Gamma prior on $\rho$ | $\mathbb{R}_{>0}$, $\mathbb{R}_{>0}$ | —, day |
| $\theta_\text{frac}$ | state · detection fraction of model 1 | $[0, 1]$ | — |

(bg-cycle-persistency-fraction)=
## Model 1 · Count the overpasses with a plume

The simplest persistency is a fraction: overpasses with a detection over overpasses. As a model, it says every overpass is a coin flip with the same probability $\theta_\text{frac}$:

$$
N_\text{hit} \mid \theta_\text{frac} \sim \mathrm{Binomial}(N_\text{window}, \theta_\text{frac}) \text{ and } \theta_\text{frac} \mid N_\text{hit} \sim \mathrm{Beta}(1 + N_\text{hit}, 1 + N_\text{window} - N_\text{hit})
$$ (eq-cp-fraction)

That is testable: split the overpasses by instrument or by hour and see whether one $\theta_\text{frac}$ fits them all. It does not, and the reason can be derived. Suppose the facility is a Poisson source with rate $\rho$ and an overpass sees the events of the window $w$ before it. The number of *detectable* events in the window is Poisson with mean $\Lambda_w P_{\text{eff},w}$ (thinning a Poisson process keeps it Poisson), so

$$
\theta_{\text{frac},w} = \mathbb{P}(\text{at least one detection at } w) = 1 - \exp\left(-\Lambda_w P_{\text{eff},w}\right) \text{ and } P_{\text{eff},w} = \int p(Q) P_d^{(j_w)}(Q) \mathrm{d}Q
$$ (eq-cp-fraction-derived)

The fraction depends on the instrument through $P_{\text{eff},w}$ and on the hour through $\Lambda_w$. It is a property of the looking as much as of the source.

:::{admonition} Running example: one facility, two fractions
:class: seealso
| Instrument | $P_\text{eff}$ | $\theta_\text{frac} = 1 - \exp(-\Lambda_w P_\text{eff})$, $\Lambda_w = 2 \times 3 / 24 = 0.25$ |
|---|---|---|
| Hyperspectral, $Q_{50}$ = 500 kg h⁻¹ | 0.811 | 0.183: one overpass in five |
| Multispectral, $Q_{50}$ = 4 000 kg h⁻¹ | 0.216 | 0.053: one overpass in nineteen |
:::

:::{warning} Why a fraction cannot be repaired
- **It has no time in it.** An overpass is an instant; the source emits continuously. Asked "how many events this year?", a fraction can only answer by assuming how long an event lasts.
- **It mixes the source with the sensor.** Fractions from different instruments cannot be compared or pooled.
- **It counts only what was seen.** A missed small event and a quiet source look the same.
:::

(bg-cycle-persistency-process)=
## Model 2 · Give the source its own clock

Describe the facility, not the looking. Card 1 is the generative story; its likelihood follows in three steps.

:::{prf:definition} A thinned marked Poisson process
:label: def-cp-tmtpp

**1 · Joint.** Events $\{(t_j, Q_j)\}$ form a Poisson process on time × size with intensity $\rho(t) p(Q)$. Detections are the events with $t_j$ in some window $w$ that pass a Bernoulli trial with probability $P_{d,w}(Q_j)$.

**2 · Factorisation.** Thinning a Poisson process gives a Poisson process. The detections are therefore a Poisson process on time × size with intensity $\rho(t) p(Q) P_{d,w(t)}(Q) \mathbf{1}[t \in \cup w]$.

**3 · Objective.** The negative log likelihood of a Poisson process is the integral of the intensity minus the sum of the log intensity at the points:

$$
\mathcal{L}_\text{NLL}(\gvect{\theta}) = -\sum_i \left[\log \rho(t_i) + \log p(Q_i) + \log P_{d,w_i}(Q_i)\right] + \sum_w \Lambda_w P_{\text{eff},w}(\gvect{\theta})
$$ (eq-cp-likelihood)
:::

The second sum is what the fraction threw away. An overpass with no detection is evidence, and how much it is worth depends on who was looking: an empty pass by the sensitive instrument says the source was probably quiet; an empty pass by the coarse one says little.

:::{prf:assumption} C1 · Independent events
:label: asm-cp-independent

Events do not trigger events. It breaks for super-emitters whose failures cluster; a self-exciting (Hawkes) rate fixes that.
:::

:::{prf:assumption} C2 · Known detection curves
:label: asm-cp-pod

Each instrument's $P_d(Q)$ is known up to a calibrated uncertainty, here a log-logistic curve $P_d(Q) = 1 / (1 + (Q_{50} / Q)^{\gamma_\text{det}})$ with a prior on $Q_{50}$. It breaks if detection depends strongly on wind or surface, which a covariate-dependent curve fixes.
:::

:::{prf:assumption} C3 · Measured sizes with known error
:label: asm-cp-sizes

$Q_i$ is not known exactly; example 2 hands over draws $Q_i^{(e)}$ from its posterior. The term $\log p(Q_i) + \log P_d(Q_i)$ is replaced by its average over those draws, reweighted by the prior they were drawn under (an importance-weighted mark). It breaks if example 2's posterior is miscalibrated, which is what its referee checks.
:::

**The closed form.** With a constant rate, known $P_{\text{eff},w}$ and a Gamma prior $\rho \sim \mathrm{Gamma}(a_0, b_0)$ (shape $a_0$, rate $b_0$ in day), the time part of eq. {eq}`eq-cp-likelihood` is $\rho \sum_w \vert w \vert P_{\text{eff},w} - N_\text{det} \log \rho$, so the posterior is again Gamma:

$$
\rho \mid \text{data} \sim \mathrm{Gamma}\left(a_0 + N_\text{det}, b_0 + \sum_w \vert w \vert P_{\text{eff},w}\right)
$$ (eq-cp-conjugate)

This is the referee for the sampler when the rate is constant: NUTS on eq. {eq}`eq-cp-likelihood` must reproduce it.

:::{admonition} Running example: a year of the sensitive instrument
:class: seealso
Expected detections: $N_\text{window} \vert w \vert P_\text{eff} \rho = 120 \times 0.125 \times 0.811 \times 2 = 24.3$. With 24 detections and a weak prior $\mathrm{Gamma}(1, 0.1)$, eq. {eq}`eq-cp-conjugate` gives $\mathrm{Gamma}(25, 12.26)$: $\rho$ = 2.04 ± 0.41 events per day, 90 % interval 1.42 to 2.75, around a true 2.
:::

```python
import plumax.population as pop
from numpyro.infer import MCMC, NUTS

# Shapes: N_det detections; N_draw draws per detection; N_window windows; N_instr instruments
# Units: [t] = days; [ρ] = events day⁻¹; [Q] = kg h⁻¹

# today (plumax)
# P_d^j(Q) = 1 / (1 + (Q₅₀ / Q)^γ_det), with a prior on Q₅₀
pods = [pop.InstrumentPOD(name="hyperspectral", model="log_logistic", q50=500.0, q50_std=0.2, slope=3.0),
        pop.InstrumentPOD(name="multispectral", model="log_logistic", q50=4_000.0, q50_std=0.2, slope=3.0)]
# today* (plumax)
# Qᵢ⁽ᵉ⁾ ~ p(Q | Δyᵢ) from example 2, with the log prior they were drawn under
evidence = pop.EventEvidence(log_weights=log_prior_of_draws, q_samples=rate_draws)       # (I, S)
# today* (plumax)
# ℒ_NLL = −Σᵢ[log ρ(tᵢ) + mᵢ(θ)] + Σ_w Λ_w P_eff,w(θ)
sampler = MCMC(NUTS(pop.tmtpp_iw_model), num_warmup=400, num_samples=400)
sampler.run(key, event_times, mask, evidence, mark=pop.LognormalMark(), intensity="constant",
            window=(0.0, 365.0), pods=pods, coverage=coverage, coverage_intervals=windows)
```

:::{tip} Numerics
- **Quadrature, not sampling, for $P_{\text{eff},w}$.** The integral over sizes is one-dimensional and smooth; a fixed grid of a few hundred log-spaced nodes is exact enough and differentiable.
- **Integrate $\rho$ over windows, not over the year,** when the rate is constant within a window: $\Lambda_w = \rho \vert w \vert$. A daily cycle needs a few nodes per window.
- **Cost.** One facility-year fits in seconds to a minute with NUTS, which is why the fast steps of the six are not needed here.
:::

(bg-cycle-persistency-compare)=
## Compare: counts by group

A point-process model predicts counts. Split the overpasses into groups the fit did not single out (by instrument, and by morning and afternoon) and compare observed with expected detections:

$$
\chi^2 = \sum_g \frac{(N_g - \mathbb{E}[N_g])^2}{\mathbb{E}[N_g]} \text{ and } \mathbb{E}[N_g] = \sum_{w \in g} \Lambda_w P_{\text{eff},w}
$$ (eq-cp-check)

With a handful of groups, values up to about the number of groups are what chance gives. Model 1 fails this test between instruments, as eq. {eq}`eq-cp-fraction-derived` says it must. Model 2 passes between instruments, because $P_{\text{eff},w}$ is in the prediction. If it still fails between morning and afternoon, the misfit has a pattern in time of day, which a constant rate cannot produce: the rate itself varies.

(fig-cp-timeline)=
::::{div}
:class: gs-figure gs-mc-fig

:::{div}
:class: gs-scroll

<div class="gs-mc-wk">
<span class="gs-mc-title">A week at the facility: events, windows, detections</span>
<div class="gs-mc-wk-p"><span class="gs-mc-wk-ln" style="left:0.00%"></span><span class="gs-mc-wk-ln" style="left:14.29%"></span><span class="gs-mc-wk-ln" style="left:28.57%"></span><span class="gs-mc-wk-ln" style="left:42.86%"></span><span class="gs-mc-wk-ln" style="left:57.14%"></span><span class="gs-mc-wk-ln" style="left:71.43%"></span><span class="gs-mc-wk-ln" style="left:85.71%"></span><span class="gs-mc-wk-ln" style="left:100.00%"></span><span class="gs-mc-wk-w gs-mc-wk-wh" style="left:18.75%"></span><span class="gs-mc-wk-w gs-mc-wk-wh" style="left:61.55%"></span><span class="gs-mc-wk-w gs-mc-wk-wm" style="left:33.10%"></span><span class="gs-mc-wk-w gs-mc-wk-wm" style="left:90.07%"></span><span class="gs-mc-wk-ev" style="left:8.63%;height:48.6px"></span><span class="gs-mc-wk-ev" style="left:27.05%;height:21.3px"></span><span class="gs-mc-wk-ev" style="left:30.83%;height:51.7px"></span><span class="gs-mc-wk-ev" style="left:40.63%;height:45.5px"></span><span class="gs-mc-wk-ev" style="left:43.32%;height:44.5px"></span><span class="gs-mc-wk-ev" style="left:53.53%;height:50.4px"></span><span class="gs-mc-wk-ev" style="left:53.60%;height:58.4px"></span><span class="gs-mc-wk-ev" style="left:71.03%;height:48.7px"></span><span class="gs-mc-wk-ev" style="left:71.48%;height:41.0px"></span><span class="gs-mc-wk-ev" style="left:77.38%;height:37.7px"></span><span class="gs-mc-wk-ev" style="left:91.30%;height:49.8px"></span><span class="gs-mc-wk-ev gs-mc-wk-ev-d" style="left:91.45%;height:57.4px"></span></div>
<div class="gs-mc-wk-d"><span>day 1</span><span>day 2</span><span>day 3</span><span>day 4</span><span>day 5</span><span>day 6</span><span>day 7</span></div>
<div class="gs-mc-wk-k"><span><span class="gs-mc-sw gs-mc-sw-h"></span>hyperspectral window</span><span><span class="gs-mc-sw gs-mc-sw-m"></span>multispectral window</span><span><span class="gs-mc-sw gs-mc-sw-d"></span>detected</span><span><span class="gs-mc-sw gs-mc-sw-n"></span>not detected</span></div>
</div>
:::

:::{div}
:class: gs-figcap

A week of the facility. Events (bars, height = size) arrive at a rate that peaks in the evening; overpass windows (shaded) fall in daylight; detections (filled) are the events inside a window and above the instrument's curve. Most events are never looked at, and the evening, where the facility is busiest, is never looked at at all.
:::
::::

(bg-cycle-persistency-cycle)=
## Model 3 · The rate has a daily cycle

The structural change is a rate that depends on the hour:

$$
\rho(t) = \max\left(0, \rho_0 + A \cos\left(2 \pi (t - t_\text{peak})\right)\right)
$$ (eq-cp-diurnal)

with $t$ in days. Equation {eq}`eq-cp-likelihood` is unchanged; only $\Lambda_w$ now depends on when each window falls. The model is plumax's `DiurnalSinusoidalIntensity`, so the change to the fit is one word, `intensity="diurnal"`.

:::{warning} Watch out: what the data can identify
Every overpass of a sun-synchronous sensor falls in daylight. The windows sample one part of the cycle, so the data constrain the rate's level and slope in those hours, and the amplitude and the evening peak only through the shape assumed in eq. {eq}`eq-cp-diurnal`. The evening numbers are an extrapolation by a sinusoid. More overpasses at the same hours would not help; an instrument that looks at another time of day would, and so would knowing how the facility operates.
:::

(fig-cp-ladder)=
:::::{div}
:class: gs-figure gs-mc-fig

::::{div}
:class: gs-mc-lad

<span class="gs-mc-title">The outer loop on persistency</span>

:::{div}
:class: gs-mc-box gs-mc-sea

<span class="gs-mc-b">Model 1 · Detection fraction</span><span class="gs-mc-s">one coin per overpass</span>
:::

:::{div}
:class: gs-mc-eg

{span .gs-mc-e1}`$18\ \%$ or $5\ \%$`<span class="gs-mc-e2">depending on the instrument</span>
:::

:::{div}
:class: gs-mc-tr2

<span class="gs-mc-dn gs-mc-co"></span><span class="gs-mc-cmp">compare: the fraction depends on who looked</span><span class="gs-mc-why">a property of the sensor, not the source</span>
:::

:::{div}
:class: gs-mc-box gs-mc-sea

<span class="gs-mc-b">Model 2 · Thinned process, constant rate</span>{span .gs-mc-s}`$\rho$, $p(Q)$ and a detection curve per instrument`
:::

:::{div}
:class: gs-mc-eg

{span .gs-mc-e1}`$\rho = 2.04 \pm 0.41$ per day`<span class="gs-mc-e2">fits between instruments</span>
:::

:::{div}
:class: gs-mc-tr2

<span class="gs-mc-dn gs-mc-co"></span><span class="gs-mc-cmp">compare: afternoon windows see more than predicted</span><span class="gs-mc-why">the rate changes through the day</span>
:::

:::{div}
:class: gs-mc-box gs-mc-or

<span class="gs-mc-b">Model 3 · With a daily cycle</span>{span .gs-mc-s}`$\rho(t) = \max\left(0, \rho_0 + A \cos\left(2 \pi (t - t_\text{peak})\right)\right)$`
:::

:::{div}
:class: gs-mc-eg

<span class="gs-mc-e1">fits by hour of day</span><span class="gs-mc-e2">evening only by extrapolation</span>
:::
::::

:::{div}
:class: gs-figcap

The outer loop on persistency. The first change replaces a property of the sensor by a model of the source; the second gives the source's rate the time dependence the residual counts asked for.
:::
:::::

(bg-cycle-persistency-metrics)=
## What operations ask for

With a fitted rate, the questions that matter are integrals of it, evaluated for every posterior draw so that each answer carries its uncertainty.

:::{prf:definition} Four persistency metrics
:label: def-cp-metrics

For a Poisson process with cumulative rate $\Lambda(t_1, t_2) = \int_{t_1}^{t_2} \rho(t) \mathrm{d}t$:

1. **Occurrence in a window** (a maintenance visit of $h$ hours from $t$): $\mathbb{P}(N(t, t + h) \ge 1) = 1 - \exp(-\Lambda(t, t + h))$.
2. **Expected wait** for the next event from $t_0$: $\mathbb{E}[\Delta t \mid t_0] = \int_0^\infty \mathbb{P}(\Delta t > \tau) \mathrm{d}\tau = \int_0^\infty \exp(-\Lambda(t_0, t_0 + \tau)) \mathrm{d}\tau$, which is $1 / \rho$ for a constant rate.
3. **Expected count** in $[0, T]$: $\mathbb{E}[N(0, T)] = \Lambda(0, T)$.
4. **Total mass**: $M = \Lambda(0, T) \mathbb{E}_{p(Q)}[Q] t_\text{dur}$, of which $M_\text{missed} = \Lambda(0, T) \mathbb{E}_{p(Q)}[Q (1 - P_d(Q))] t_\text{dur}$ is invisible to the instrument even when it looks.
:::

```python
# today (plumax)
# ℙ(N(t, t + h) ≥ 1) = 1 − exp(−Λ(t, t + h)), member by member
occurrence = pop.posterior_metric(pop.occurrence_probability, posterior, 20 / 24, 4 / 24)
# today (plumax)
# 𝔼[Δt | t₀] = ∫₀^∞ exp(−Λ(t₀, t₀ + τ)) dτ
wait = pop.posterior_metric(pop.expected_wait_time, posterior, 18 / 24)
# today* (plumax)
# M = Λ 𝔼_p(Q)[Q] t_dur,  M_missed = Λ 𝔼_p(Q)[Q (1 − P_d)] t_dur
total = pop.total_emission(posterior, horizon=(0.0, 365.0), event_duration=3.0, pods=pods)
```

:::{admonition} Running example: the metrics at the posterior mean of model 2
:class: seealso
With $\hat{\rho}$ = 2.04 events per day: the chance of an event during a four-hour visit is $1 - \exp(-2.04 \times 4 / 24) = 0.29$ at any hour, and the expected wait is $24 / 2.04 = 11.8$ h. A constant rate gives the same answer in the morning and in the evening; model 3 separates them, in the direction and to the extent that eq. {eq}`eq-cp-diurnal` and the daylight windows allow.
:::

(bg-cycle-persistency-mass)=
## The detections are not the emissions

Because large events are detected more easily, the detected events are a size-biased sample:

$$
\mathbb{E}[Q \mid \text{detected}] = \frac{\mathbb{E}_{p(Q)}[Q P_d(Q)]}{\mathbb{E}_{p(Q)}[P_d(Q)]} \ge \mathbb{E}_{p(Q)}[Q]
$$ (eq-cp-size-bias)

with equality only when $P_d$ is flat. Summing the detected events misses both the events nobody looked at (all but a few percent of them) and the small events that were looked at and missed. A catalogue therefore overstates the typical event and understates the total, both at once.

:::{admonition} Units check: from a rate to a year's methane
:class: tip
| Equation | Units and value |
|---|---|
| $\Lambda(0, T) = \rho_0 T$ | $\mathrm{events\ day^{-1}} \cdot \mathrm{day}$ → 2 × 365 = 730 events |
| $\mathbb{E}_{p(Q)}[Q] = \exp(\mu_Q + \sigma_Q^2 / 2)$ | $\mathrm{kg\ h^{-1}}$ → 1 500 × $e^{0.605}$ = 2 747 kg h⁻¹ |
| $M = \Lambda \mathbb{E}_{p(Q)}[Q] t_\text{dur}$ | $\mathrm{events} \cdot \mathrm{kg\ h^{-1}} \cdot \mathrm{h} = \mathrm{kg}$ → 730 × 2 747 × 3 = 6.02 × 10⁶ kg |
| $M_\text{missed} / M$, hyperspectral | — → 3.3 % of the mass is in events this instrument cannot see |
| $M_\text{missed} / M$, multispectral | — → 42.7 % |
| $\mathbb{E}[Q \mid \text{detected}]$, eq. {eq}`eq-cp-size-bias` | kg h⁻¹ → ✓ 3 277 (hyperspectral) and 7 287 (multispectral), against 2 747 |
:::

(bg-cycle-persistency-numbers)=
## Worked numbers

| Model | What it estimates | Uses the empty overpasses? | Comparable across sensors? | Answers "how many events, how much mass?" |
|---|---|---|---|---|
| 1 · Detection fraction | $\theta_\text{frac}$ per look | only as a denominator | no | only with an assumed duration |
| 2 · Thinned process, constant rate | $\rho$, $p(Q)$, the $Q_{50}$ | yes, via $\Lambda_w P_{\text{eff},w}$ | yes | yes, with uncertainty |
| 3 · With a daily cycle | $\rho(t)$, $p(Q)$, the $Q_{50}$ | yes | yes | yes; the unobserved hours by extrapolation |

(bg-cycle-persistency-six-steps)=
## The six steps, for this problem

| Step | In this example | Status |
|---|---|---|
| **1 · Simple model** | A generative story for events: an intensity, a mark and a detection curve per instrument, all in `plumax.population` | `today` |
| **2 · Model-based inference** | `tmtpp_iw_model` under NUTS, with coverage windows and each detection's own uncertainty; the conjugate posterior of eq. {eq}`eq-cp-conjugate` as its referee for a constant rate | `today` |
| **3 · Emulator** | Skipped: the fit of one facility-year is seconds to a minute | — |
| **4 · Emulator-based inference** | A variational fit takes this place at the scale of a national catalogue | — |
| **5 · Amortized inference** | From a region and a window of history straight to the posterior of rate, sizes and totals | — |
| **6 · Improve** | Simulation-based calibration of the whole fit (`run_sbc`); self-exciting and covariate-driven rates (plumax#115); real catalogues with their coverage (plumax#111) | `today` · plumax#115 |

:::{tip} What the two cycles did here
- **Modeling cycle:** as in example 2, the first change was to a model that predicts the observations, here counts of detections per group of overpasses. Then one misfit, one new parameter.
- **Six steps:** steps 1 and 2 only. The referee is calibration: on simulated catalogues, do the 90 % intervals contain the truth 90 % of the time?
- **What stays open:** the hours nobody observes. That is a gap on the observing track of the cycle, and only a change on that side closes it.
:::

(bg-cycle-persistency-chain)=
## Where the chain ends

| Example | Question | First model | What the misfit asked for | What no model could supply |
|---|---|---|---|---|
| [1 · Retrieval](#bg-cycle-retrieval) | How much gas in each pixel? | Matched filter | Clean background, per-pixel sensitivity, saturation | Real spectroscopy and surfaces outside the background |
| [2 · Quantification](#bg-cycle-quantification) | How much is coming out? | Mass enhancement | A model of the image, then its direction | The wind speed |
| 3 · Persistency | How often, and how much in a year? | Detection fraction | The source's own clock, then its daily cycle | The hours nobody looks |

:::{admonition} Sources and status
:class: dropdown
The framing of fraction against intensity follows plumax's `docs/theory/population/03_persistency.md`; the metrics `docs/design/06_tier5c_persistency.md`; the six-step mapping `docs/design/06_tier5_population.md`. Lines marked `today` call names that exist in plumax at `290f31f`, newer than the submodule pin; `today*` marks a name whose arguments are sketched. Eq. {eq}`eq-cp-diurnal` is written with the peak hour as its parameter; check the phase convention of `DiurnalSinusoidalIntensity` before reading its `phase_hours` as a peak. The facility, its instruments and every number in the running example are illustrative and computed from the stated settings.
:::
