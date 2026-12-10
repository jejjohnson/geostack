# implicit_euler_step

Also called: backward Euler.

Taught in: numerical methods (chapter 23).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `forecast`, a kind of `simulation`.
Rung: algorithm.
Layer: general.

Advance a state by one step using its rate of change at the end of the step, which means solving a system at every step.

## What the name hides

That it is stable at any step, and that stable is not accurate: a step far past the explicit limit damps fast motions that were really there.
The solve, linear or not, is the cost and usually the method.

## In maths

```text
x_{t+1} = x_t + Δt f(x_{t+1});  for a linear f = L:  (I − Δt L) x_{t+1} = x_t
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `state` | (cell) | `{value}` |
| output | `next_state` | (cell) | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `stable_at_any_step` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `30*K*N` | illustrative |
| memory | `5*N` | illustrative |
| accuracy | `data_dependent` | data dependent |

## In GeoStack

**jejjohnson/integrix** (Core), read.
- [`IMEX_SSP2`](https://github.com/jejjohnson/integrix/blob/8fe9a486f93dd6e439ed2d5d6af72b279b5304bc/src/integrix/_src/march/_imex.py#L36) in `src/integrix/_src/march/_imex.py`

How the code differs from this entry:
It is an implicit–explicit pair of second order, which treats only the stiff term implicitly; there is no plain backward Euler step.

## Other notations

```tex
(\mat{I} - \Delta t \mat{L}) \vect{x}_{t+1} = \vect{x}_t
```

```lineax
next_state = lx.linear_solve(identity - step * operator, state).value
```
