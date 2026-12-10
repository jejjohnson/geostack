# euler_maruyama_step

Taught in: numerical methods (chapter 22).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `forecast`, a kind of `simulation`.
Rung: primitive.
Layer: general.

Advance a state that is pushed by noise: one deterministic step, plus a random kick that grows with the square root of the step.

## What the name hides

The square root: a kick proportional to the step is a different, noiseless model.
That single paths converge only with the square root of the step.
And which reading of the noise, Itô or Stratonovich, the model was written in.

## In maths

```text
x_{t+1} = x_t + Δt f(x_t) + √Δt g(x_t) ξ_t, with ξ_t standard normal
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `state` | (cell) | `{value}` |
| output | `next_state` | (cell) | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `one_draw_of_the_path` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*F*N` | illustrative |
| memory | `3*N` | illustrative |
| accuracy | `data_dependent` | data dependent |

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: maruyama, sde, stochastic step.
Plumax steps its Ornstein–Uhlenbeck offsets with the exact transition instead, and filterax and gaussx name the scheme only in comments.

## Other notations

```tex
\vect{x}_{t+1} = \vect{x}_t + \Delta t f(\vect{x}_t) + \sqrt{\Delta t} g(\vect{x}_t) \gvect{\xi}_t
```

```numpy
next_state = state + step * drift(state) + np.sqrt(step) * diffusion(state) * rng.standard_normal(state.shape)
```
