# reproject_resample

Also called: regrid, warp.

Taught in: geospatial (chapter 11), operators (chapter 5).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory, distributed.

Verb: `map`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Put a field on another grid: for each cell of the new grid, find where it falls on the old one and estimate a value there.

## What the name hides

The estimate: nearest keeps categories and shifts features by up to half a cell, bilinear smooths and invents values between classes, and only an area-weighted average keeps totals.
And that a field resampled twice is not the field resampled once.

## In maths

```text
y_i = Σ_j w_ij x_j, with weights from the place of new cell i among the old cells j
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `field` | (cell) | `{value}` |
| output | `regridded` | ({new_cell}) | `{value}` |

Settings: `method` = `bilinear`.

## What it can answer

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `value_on_the_new_grid` | none |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `60*P` | illustrative |
| memory | `3*P` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Other notations

```tex
['y_i = \\sum_j w_{ij} x_j']
```

```rioxarray
regridded = field.rio.reproject('EPSG:32630', resampling=Resampling.bilinear)
```

## Concepts it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
