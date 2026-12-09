# model_trajectory

Verb: `forecast`, a kind of `simulation`.
Rung: model.
Layer: general.

The states a dynamical model passes through when started from a given initial state.

## In maths

```text
x_t = f(x_{t−1}),  t = 1, …, T
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `initial_state` | (cell) | `{value}` |
| output | `trajectory` | (time, cell) | `{value}` |

## What it can answer

Nothing on its own: it is a step inside other methods.

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `T*F*N` | illustrative |
| memory | `T*N` | illustrative |

## Where it is used

A step of [`variational_assimilation`](variational_assimilation.md).

## In GeoStack

**jejjohnson/sesmax** (GeoModels), read.
- [`BarotropicQG`](https://github.com/jejjohnson/sesmax/blob/5eb38fdfed023e23216b7b7e1d4254c8ded9eb8e/packages/sesmax-ocean/src/sesmax_ocean/_src/qg/barotropic.py#L183) in `packages/sesmax-ocean/src/sesmax_ocean/_src/qg/barotropic.py`

How the code differs from this entry:
This is one model the trajectory can be run with, the quasi-geostrophic one, not the rollout.

**jejjohnson/vardax** (Core), read.
- [`rollout`](https://github.com/jejjohnson/vardax/blob/1b3e9be72a32fc7aa85dbe2fe88d3546abe651dd/src/vardax/_src/models/_rollout.py#L101) in `src/vardax/_src/models/_rollout.py`

How the code differs from this entry:
It steps any model that offers step(state, dt), with optional checkpointing to bound memory.
