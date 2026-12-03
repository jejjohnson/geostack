---
title: "Calibration: exact oracles for the engine"
subtitle: "GeoStack · application · 3 December 2026"
short_title: "Calibration"
description: "Three state-space problems whose answers are known: a linear-Gaussian state space, Lorenz-63 and Lorenz-96. They test the benchmark engine itself, so they are built first."
label: "app-calibration"
date: "2026-12-03"
---

+++ {"part": "abstract"}

Three state-space problems whose answers are known: a linear-Gaussian state space, Lorenz-63 and Lorenz-96. They test the benchmark engine itself, so they are built first.

+++

<div class="gs-legend" aria-label="Shelves">
<div><span class="gs-chip gs-describe"></span><span class="gs-k gs-describe">describe</span><span class="gs-who">mathax</span></div>
<div><span class="gs-chip gs-fit"></span><span class="gs-k gs-fit">fit</span><span class="gs-who">inferax, pyrox</span></div>
<div><span class="gs-chip gs-physics"></span><span class="gs-k gs-physics">physics</span><span class="gs-who">GeoNumerics</span></div>
<div><span class="gs-chip gs-data"></span><span class="gs-k gs-data">data</span><span class="gs-who">GeoStack (geotoolz)</span></div>
<div><span class="gs-chip gs-assemble"></span><span class="gs-k gs-assemble">assemble</span><span class="gs-who">GeoModels</span></div>
<div><span class="gs-chip gs-orch"></span><span class="gs-k gs-orch">orchestrate</span><span class="gs-who">pipekit</span></div>
<div><span class="gs-chip gs-chip-dash"></span><span class="gs-who">dashed, numbered: off the shelf the lens expects, or no library yet</span></div>
<div><span class="gs-badge gs-badge-d">D</span><span class="gs-who">handed to the <a href="#lens-data-engineering">data-engineering lens</a></span></div>
<div><span class="gs-badge gs-badge-p">P</span><span class="gs-who">has a probabilistic-numerics counterpart</span></div>
</div>

(app-calibration-question)=
## Problems with known answers

Calibration has no domain. Its three problems have posteriors known exactly, or by a long 4D-Var, so any failure is the engine's, not the science's. It is the proving ground the other four applications stand on.

**A linear-Gaussian state space.** With transition 𝐀, observation operator 𝐇 and both noises Gaussian, the Kalman smoother gives the exact posterior p(𝐱_{1:T} | 𝐲_{1:T}):

$$
\mathbf{x}_t = \mathbf{A} \mathbf{x}_{t-1} + \boldsymbol{\eta}_t, \text{ } \mathbf{y}_t = \mathbf{H} \mathbf{x}_t + \boldsymbol{\varepsilon}_t, \text{ } \boldsymbol{\eta}_t \sim \mathcal{N}(\mathbf{0}, \boldsymbol{\Sigma}_\eta), \text{ } \boldsymbol{\varepsilon}_t \sim \mathcal{N}(\mathbf{0}, \boldsymbol{\Sigma}_\varepsilon)
$$

**Lorenz-63.** Three variables and chaos, with the classic constants (a, r, b) = (10, 28, 8/3):

$$
\dot{x}_1 = a (x_2 - x_1), \text{ } \dot{x}_2 = x_1 (r - x_3) - x_2, \text{ } \dot{x}_3 = x_1 x_2 - b x_3
$$

**Lorenz-96.** D variables on a ring, with forcing F = 8 and indices taken modulo D, at D = 40 and D = 72:

$$
\dot{x}_i = (x_{i+1} - x_{i-2}) x_{i-1} - x_i + F, \text{ } i = 1, \dots, D
$$

(app-calibration-levels)=
## Outside the levels

Calibration's problems run state to state: there is no radiance, grid or product, so no level transition. Each card is a cell with the level fixed and the rung free.

| Card | Truth → oracle | Headline scores | Status |
|---|---|---|---|
| **`cal.lgss`** | a linear-Gaussian state space → the Kalman smoother, exact | SBC, coverage, distance to the posterior | 2a |
| `cal.l63` | Lorenz-63 → 4D-Var | RMSE(t) over about 9 Lyapunov times | 2a |
| `cal.l96` | Lorenz-96, 40-D and 72-D → 4D-Var | RMSE per block; forecast RMSE | 2a |

All three are in GeoBench's first build phase, 2a, before any science card.

(app-calibration-stack)=
## The stack

| Step | Libraries | Shelf |
|---|---|---|
| Simulators | `vardax` `Lorenz63`, `Lorenz96`, `L63Prior`, `L96Prior`; a linear-Gaussian simulator is a few lines | fit |
| Exact oracle | `gaussx` `kalman_filter`, `rts_smoother` | fit |
| 4D-Var oracle | `vardax` `IncrementalFourDVar`, `GaussNewtonHessian`, `LaplaceCovariance` | fit |
| Ensemble variants | `filterax` ensemble filters; `pipekit_cycle` `EnsembleDACycle` | fit |
| Fast rungs | `geonnax` emulators; `pipekit_cycle` `DACycle`, `NeuralForward`; `vardax` `AmortizedPosterior` | fit |
| Scores | `vardax` `simulation_based_calibration`; `pipekit_evaluate` `Task`, `Oracle`, `Benchmark`, `evaluate` | orch |

(app-calibration-ladder)=
## A ladder of difficulty

Calibration's model is always right, so climbing its ladder tests only the inference.

| Problem | Relaxes | Kind |
|---|---|---|
| Linear-Gaussian | the reference: an exact posterior | — |
| Lorenz-63 | linearity: chaos in three dimensions; the posterior is no longer Gaussian | difficulty |
| Lorenz-96, 40-D | dimension: ensembles too small for the state | difficulty |
| Lorenz-96, 72-D | more dimension at the same ensemble size | difficulty |

(app-calibration-the-cycle)=
### The cycle

| Step | What it is here |
|---|---|
| 1 · Model | the three simulators |
| 2 · Inference | the Kalman smoother (exact); 4D-Var (the Lorenz oracle) |
| 3 · Emulator | a `geonnax` emulator of the Lorenz step |
| 4 · Emulator inference | `DACycle` with `NeuralForward` |
| 5 · Amortized | `AmortizedPosterior`, tested on Lorenz |
| 6 · Improve | one engine component swapped, scored against the one it replaces |

(app-calibration-suite)=
## The suite: three cards

(app-calibration-simulation-based-calibration)=
### Simulation-based calibration

A posterior is calibrated when the truth looks like one more draw from it. Draw θ̃ from the prior, simulate data, run the method for S posterior draws, and record the rank of θ̃ among them. Over many replicates, the rank is uniform on {0, …, S} if and only if the method is calibrated (Talts et al., 2018):

$$
\tilde{\theta} \sim p(\theta), \text{ } \tilde{\mathbf{y}} \sim p(\mathbf{y} \mid \tilde{\theta}), \text{ } \{\theta^{(s)}\}_{s=1}^{S} \sim q(\theta \mid \tilde{\mathbf{y}}), \text{ } \mathrm{rank} = \sum_{s=1}^{S} \mathbb{1}\left[\theta^{(s)} < \tilde{\theta}\right]
$$

A rank histogram that is U-shaped means overconfidence, one that is humped means underconfidence, and a slope means bias. On `cal.lgss` the exact oracle must pass its own test first: that checks the test before it checks any method.

- **Calibration goes first.** Its oracles are exact, so any failure is the engine's. Contracts, determinism, the scorers and the reference rules are all exercised before a science card runs.
- **The Lorenz cards measure predictability, not only fit.** RMSE as a function of time over about nine Lyapunov times shows where an analysis stops constraining the forecast.
- **Every other suite reuses these oracles.** [Sensor fusion](#app-sensor-fusion)'s temporal card is a linear-Gaussian state space, and the ocean map cards' 4D-Var is the Lorenz cards' oracle at a larger size.

(app-calibration-sketch)=
## Sketch

A code sketch of the first card, `cal.lgss`: the names marked today exist; the arguments are sketched. Nothing here runs yet.

```python
import gaussx
from vardax import simulation_based_calibration

# Shapes: T steps; D state dimensions; S posterior draws

# user
# x_t = A x_{t−1} + η_t,  y_t = H x_t + ε_t, with (A, H, Σ_η, Σ_ε) known
truth, observations = simulate_lgss(params, key=key)              # → (T, D), (T, D_y)

# today* (gaussx)
# p(x_t | y_{1:t}), then p(x_t | y_{1:T}): exact
filtered = gaussx.kalman_filter(params, observations)
oracle = gaussx.rts_smoother(params, filtered)                    # → (T, D) means, (T, D, D) covariances

# user
# the method under test: any engine variant, S draws
draws = method(observations, key=key)                             # → (S, T, D)

# today* (vardax)
# the rank of the truth among the draws, per component: uniform if calibrated
ranks = simulation_based_calibration(draws, truth)                # (S, T, D) → (T, D)
```

(app-calibration-gaps)=
## Gaps

(app-calibration-where-it-doesnt-fit)=
### Where it doesn't fit

- **[1]** **The oracle's name moved.** The catalogue names `StrongFourDVar` as the Lorenz oracle; today's vardax has `IncrementalFourDVar`, `ReducedBasisFourDVar` instead. **Proposed:** Name `IncrementalFourDVar` in the cards, with enough outer loops to count as strong-constraint
- **[2]** **Every oracle is near Gaussian.** All three posteriors are Gaussian or close to it, so a method that only ever returns a Gaussian passes them; the flow and amortized posteriors are not stressed. **Proposed:** A fourth card with a known non-Gaussian posterior, such as a one-dimensional nonlinear state space with a long particle smoother as its oracle

:::{admonition} Sources and status
:class: dropdown
Cards, transitions, tiers and the worked chains from the GeoBench catalogue (7 October 2026), with library names moved to today's and checked against geostack's capability indexes on 2 December 2026. How a card is run and scored is [GeoBench](#lens-geobench); what the applications share is the [Application stack](#app-application-stack). Simulation-based calibration follows S. Talts et al., *Validating Bayesian inference algorithms with simulation-based calibration* (arXiv:1804.06788, 2018).
:::
