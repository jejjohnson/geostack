# transect_integrals

Verb: `integrate`, a kind of `accumulation`.
Rung: primitive.
Layer: general.

Integral of a field along each of several lines drawn across a direction.

## What the name hides

Where the lines are drawn: across the wind, whose direction has to be known, and far enough from the source for the plume to have mixed across them.

## In maths

```text
λ_k = ∫ Ω(x_k, y) dy
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `field` | (cell) | `{density}` |
| output | `line_density` | (transect) | `{total} / {length}` |

## What it can answer

Nothing on its own: it is a step inside other methods.

## Where it is used

A step of [`cross_sectional_flux`](cross_sectional_flux.md).

## In GeoStack

**jejjohnson/plumax** (GeoModels), read.
- [`cross_plume_transects`](https://github.com/jejjohnson/plumax/blob/2a337fc68a48c6e2b15ed0570c6f9c4aafc48276/src/plumax/geo/_src/transects.py#L90) in `src/plumax/geo/_src/transects.py`
- [`transect_moments`](https://github.com/jejjohnson/plumax/blob/2a337fc68a48c6e2b15ed0570c6f9c4aafc48276/src/plumax/geo/_src/transects.py#L224) in `src/plumax/geo/_src/transects.py`

## Other notations

```tex
\lambda_k = \int \Omega(x_k, y) \mathrm{d}y
```

```numpy
line_density = field.sum(axis=1) * cell_size
```
