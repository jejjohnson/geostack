# threshold_mask

Taught in: algorithms (chapter 6).

Verb: `mask`, a kind of `classification`.
Rung: algorithm.
Layer: general.

A name for three steps: mark the cells above a threshold, group the marked cells that touch and keep one group, then grow that group by n cells.

## What the name hides

Three choices: how the threshold is set (k background standard deviations here; Otsu's method or a percentile elsewhere), which groups are kept (the largest here; every group above a minimum area elsewhere), and whether the mask is grown.
The middle step is a traversal of a graph, not a classification.

## Steps

The name stands for these steps, joined by `then`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`threshold_above_background`](threshold_above_background.md) | `mask` | Mark the cells that stand more than k background standard deviations above the median. |
| 2 | [`connected_components`](connected_components.md) | `traversal` | Group the marked elements that touch each other, by visiting neighbours from each unvisited element. |
| 3 | [`binary_dilation`](binary_dilation.md) | `transformation` | Grow a mask by n cells in every direction. |

## In maths

```text
m = dilate_n(largest_component(a > median(a) + k σ))
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `field` | (cell) | `{amount}` |
| output | `mask` | (cell) | `1` |

Settings: `k` = `2.0`, `dilate` = `3`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `assignment` | `one_label_per_cell` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*P` | illustrative |
| memory | `2*P` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `estimate_heat_return_period`, clause `mark_exceedances`: unbound (no binding from the clause's nouns to its contract).
- `estimate_methane_flux`, clause `mask_plume`: admitted. It is in the plan selection chose.
- `find_heatwave_events`, clause `mark_hot_days`: unbound (no binding from the clause's nouns to its contract).
- `map_flood_extent`, clause `classify_flooded_cells`: wrong answer (asked for probability_per_cell; it gives one_label_per_cell).
- `mask_a_flood_with_a_threshold`, clause `mask_flooded_cells`: admitted. It is in the plan selection chose.
- `track_ocean_eddies`, clause `mark_eddy_cells`: unbound (no binding from the clause's nouns to its contract).

## In GeoStack

**jejjohnson/plumax** (GeoModels), run.
- [`plume_mask`](https://github.com/jejjohnson/plumax/blob/f7fdc8cefdc8d6a7903275a0136e3199d4e47e35/src/plumax/geo/_src/plume_array.py#L89) in `src/plumax/geo/_src/plume_array.py`
- [`PlumeMask`](https://github.com/jejjohnson/plumax/blob/f7fdc8cefdc8d6a7903275a0136e3199d4e47e35/src/plumax/geo/_src/plume.py#L376) in `src/plumax/geo/_src/plume.py`
- [`dilate`](https://github.com/jejjohnson/plumax/blob/f7fdc8cefdc8d6a7903275a0136e3199d4e47e35/src/plumax/vetting/_src/morphology.py#L51) in `src/plumax/vetting/_src/morphology.py`

Run by the bench on `permian_point_source_v1` (referee rung), calling plume_mask, dilate; what it found is in `evidence/geobench/geostack/permian_point_source_v1.json`.

How the code differs from this entry:
The threshold is an absolute number, Otsu's, or a percentile, not k background standard deviations.
The code keeps every connected group above a minimum area (50 pixels by default), not only the largest.
Dilation is a separate function, used for vetting.

## Other notations

```tex
m = \op{dilate}_n(\op{largest}(\{ i : a_i > \op{median}(\vect{a}) + k \sigma \}))
```

```scipy
labels, n = ndimage.label(a > k * sigma)
```

## Principles it rests on

- `background_statistics`: A mean and covariance estimated from the data are only valid if most of the data carries no signal.
- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
