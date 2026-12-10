# observation_operator

Taught in: modelling (chapter 5).

Verb: `observe`, a kind of `transformation`.
Rung: primitive.
Layer: general.

What the instruments would have measured if the state were the model's.

## What the name hides

Everything the instrument does that the operator leaves out: its footprint, its averaging kernel, its bias.
A misfit then counts those as errors of the state.

## In maths

```text
ŷ_t = h(x_t)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `state` | (cell) | `{value}` |
| output | `predicted` | (obs) | `{signal}` |

## What it can answer

Nothing on its own: it is a step inside other methods.

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `M` | illustrative |
| memory | `M` | illustrative |

## Where it is used

A step of [`iterative_least_squares`](iterative_least_squares.md), [`variational_assimilation`](variational_assimilation.md).

## In GeoStack

**jejjohnson/vardax** (GeoML), read.
- [`GridPointObs`](https://github.com/jejjohnson/vardax/blob/1b3e9be72a32fc7aa85dbe2fe88d3546abe651dd/src/vardax/_src/obs_operators/point.py#L171) in `src/vardax/_src/obs_operators/point.py`
- [`InterpObs`](https://github.com/jejjohnson/vardax/blob/1b3e9be72a32fc7aa85dbe2fe88d3546abe651dd/src/vardax/_src/obs_operators/interp_obs.py#L18) in `src/vardax/_src/obs_operators/interp_obs.py`

## Other notations

```tex
\hat{\vect{y}}_t = h(\vect{x}_t)
```

```numpy
predicted = obs_operator @ state
```
