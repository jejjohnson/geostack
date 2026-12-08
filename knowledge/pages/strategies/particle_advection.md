# particle_advection

Also called: Lagrangian tracking.

Taught in: numerical methods (chapter 16).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `forecast`, a kind of `simulation`.
Rung: algorithm.
Layer: general.

Follow parcels through a velocity field by moving each one with the velocity where it is.

## What the name hides

The velocity between grid points and between stored times, which has to be interpolated and decides the paths.
That errors grow along a path and are never corrected.
And what happens to a parcel that reaches land or the edge.

## In maths

```text
dx_p/dt = u(x_p, t)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `position` | (particle, coord) | `m` |
| input | `velocity` | (cell, coord) | `m s-1` |
| output | `path` | (time, particle, coord) | `m` |

## What it can answer

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `path_of_each_parcel` | none |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `40*T*N` | illustrative |
| memory | `T*N` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Other notations

```tex
['\\frac{\\mathrm{d}\\vect{x}_p}{\\mathrm{d}t} = \\vect{u}(\\vect{x}_p, t)']
```

```numpy
position = position + step * interpolate(velocity, position)
```
