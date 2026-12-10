# semi_lagrangian_advection

Taught in: numerical methods (chapter 21).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `forecast`, a kind of `simulation`.
Rung: algorithm.
Layer: general.

Advect a field by asking, for each grid point, where the air there came from, and interpolating the old field at that place.

## What the name hides

That it has no step limit from the wind, which is why it is used.
That it does not conserve the total: each interpolation loses or adds a little.
And the interpolation, which smooths at each step, so many small steps blur more than a few large ones.

## In maths

```text
c(x_i, t + Δt) = c(x_i − Δt u, t)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `field` | (cell) | `{value}` |
| input | `velocity` | (cell, coord) | `m s-1` |
| output | `next_field` | (cell) | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `stable_at_any_step` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `40*P` | illustrative |
| memory | `3*P` | illustrative |
| accuracy | `data_dependent` | data dependent |

## In GeoStack

**jejjohnson/integrix** (Core), read.
- [`semi_lagrangian_step`](https://github.com/jejjohnson/integrix/blob/8fe9a486f93dd6e439ed2d5d6af72b279b5304bc/src/integrix/_src/march/_semi_lagrangian.py#L132) in `src/integrix/_src/march/_semi_lagrangian.py`
- [`SemiLagrangianSolver`](https://github.com/jejjohnson/integrix/blob/8fe9a486f93dd6e439ed2d5d6af72b279b5304bc/src/integrix/_src/march/_semi_lagrangian.py#L234) in `src/integrix/_src/march/_semi_lagrangian.py`

## Other notations

```tex
c(\vect{x}_i, t + \Delta t) = c(\vect{x}_i - \Delta t \vect{u}, t)
```

```scipy
next_field = ndimage.map_coordinates(field, departure_points, order=3, mode='nearest')
```
