# reproject_resample

Also called: regrid, warp.

Taught in: geospatial (chapter 11), operators (chapter 5).

Lives: in memory, distributed.

Verb: `regrid`, a kind of `transformation`.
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

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `value_on_the_new_grid` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `60*P` | illustrative |
| memory | `3*P` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `coarsen_a_plume_to_a_model_grid`, clause `coarsen_to_model_grid`: wrong answer (asked for conserves_the_total; it gives value_on_the_new_grid).
- `next_zoom_level_of_a_mosaic`, clause `next_zoom_level`: wrong answer (asked for block_mean; it gives value_on_the_new_grid).
- `swir_on_the_visible_grid`, clause `put_swir_on_the_visible_grid`: admitted. It is in the plan selection chose.

## In GeoStack

**spaceml-org/georeader** (GeoStack), read.
- [`read_reproject`](https://github.com/spaceml-org/georeader/blob/6065dd4311f63cefce7a7a712cca0b3f0f65e89b/georeader/read.py#L1348) in `georeader/read.py`

How the code differs from this entry:
georeader is spaceml-org's library, which GeoStack pins and does not own.

**jejjohnson/geotoolz** (GeoStack), read.
- [`Reproject`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-ops/src/geoops/geom/_src/operators.py#L294) in `packages/geotoolz-ops/src/geoops/geom/_src/operators.py`

## Other notations

```tex
y_i = \sum_j w_{ij} x_j
```

```rioxarray
regridded = field.rio.reproject('EPSG:32630', resampling=Resampling.bilinear)
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
