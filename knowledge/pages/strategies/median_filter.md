# median_filter

Taught in: algorithms (chapter 6).

Lives: in memory.

Verb: `smooth`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Replace each cell by the middle value of its neighbourhood.

## What the name hides

The window size.
That it is not linear: the median of a sum is not the sum of the medians, so it cannot be swapped with an average or undone.
It keeps edges, and it removes anything narrower than half the window, signal included.

## In maths

```text
y_i = median{ x_j : j ∈ N(i) }
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `field` | (cell) | `{value}` |
| output | `smoothed` | (cell) | `{value}` |

Settings: `size` = `5`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `robust_local_value` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `60*P` | illustrative |
| memory | `2*P` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `despeckle_a_basin_mosaic`, clause `despeckle_each_patch`: admitted. It is in the plan selection chose.
- `follow_a_buoy_as_days_arrive`, clause `follow_buoy_sst`: wrong answer (asked for recency_weighted_mean; it gives robust_local_value).

## In GeoStack

**jejjohnson/functax** (Core), read.
- [`median_filter`](https://github.com/jejjohnson/functax/blob/10b76c9164f2381fd867fcf5c58bec3c5ae089b3/src/functax/_src/filter/_window.py#L304) in `src/functax/_src/filter/_window.py`

How the code differs from this entry:
It ignores the missing values in each window.

**jejjohnson/geotoolz** (GeoStack), read.
- [`MedianDenoise`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-ops/src/geoops/restore/_src/operators.py#L560) in `packages/geotoolz-ops/src/geoops/restore/_src/operators.py`

How the code differs from this entry:
An operator on a GeoArray, over its two trailing axes.

## Other notations

```tex
y_i = \op{median} \{ x_j : j \in \mathcal{N}(i) \}
```

```scipy
ndimage.median_filter(field, size=5)
```
