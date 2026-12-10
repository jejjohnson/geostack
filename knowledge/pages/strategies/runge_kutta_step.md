# runge_kutta_step

Also called: RK4.

Taught in: numerical methods (chapter 20).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `forecast`, a kind of `simulation`.
Rung: algorithm.
Layer: general.

Advance a state by one step using four evaluations of its rate of change, combined so that the error falls with the fourth power of the step.

## What the name hides

That it is still explicit, with a step limit only a little larger than the simplest scheme's, at four times the cost per step.
And that it conserves nothing by itself: energy or mass drift unless the scheme in space keeps them.

## In maths

```text
x_{t+1} = x_t + (Δt / 6)(k₁ + 2k₂ + 2k₃ + k₄)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `state` | (cell) | `{value}` |
| output | `next_state` | (cell) | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `fourth_order_in_the_step` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `4*F*N` | illustrative |
| memory | `5*N` | illustrative |
| accuracy | `data_dependent` | data dependent |

## In GeoStack

**jejjohnson/integrix** (Core), read.
- [`rk4_step`](https://github.com/jejjohnson/integrix/blob/8fe9a486f93dd6e439ed2d5d6af72b279b5304bc/src/integrix/_src/march/_erk.py#L384) in `src/integrix/_src/march/_erk.py`
- [`RK4Classic`](https://github.com/jejjohnson/integrix/blob/8fe9a486f93dd6e439ed2d5d6af72b279b5304bc/src/integrix/_src/march/_erk.py#L176) in `src/integrix/_src/march/_erk.py`

## Other notations

```tex
\vect{x}_{t+1} = \vect{x}_t + \frac{\Delta t}{6} (\vect{k}_1 + 2 \vect{k}_2 + 2 \vect{k}_3 + \vect{k}_4)
```

```numpy
next_state = state + step / 6.0 * (k1 + 2.0 * k2 + 2.0 * k3 + k4)
```
