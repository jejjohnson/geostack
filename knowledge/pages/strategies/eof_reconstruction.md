# eof_reconstruction

Also called: DINEOF, data interpolating empirical orthogonal functions.

Verb: `map`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Fill the gaps of a stack of images with a few patterns in space and time: start the gaps at the mean, take the leading patterns of the whole stack, put back what they give in the gaps, and repeat until the gaps stop changing; the number of patterns is the one that best predicts values held out.

## What the name hides

That a few patterns hold most of the variation, so small features that no pattern carries are smoothed away.
The number of patterns, chosen by cross-validation, which is only as good as the held-out values are like the gaps.
A stack with gaps that last the whole record at some cells has nothing to fill them from.

## Steps

The name stands for these steps, joined by `until`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`singular_value_decomposition`](singular_value_decomposition.md) | `decompose` | Write a matrix as a rotation, a stretch along perpendicular directions, and another rotation. |

## In maths

```text
X⁽ᵏ⁺¹⁾ = M ⊙ X + (1 − M) ⊙ U_r S_r V_rᵀ,  U_r S_r V_rᵀ the rank-r SVD of X⁽ᵏ⁾
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `values` | (time, cell) | `{value}` |
| input | `observed` | (time, cell) | `1` |
| output | `filled` | (time, cell) | `{value}` |

Settings: `max_modes` = `20`, `tolerance` = `0.001`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `best_estimate_per_cell` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `I*r*T*N` | illustrative |
| memory | `2*T*N` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

A step of [`cloud_shaped_holdout`](cloud_shaped_holdout.md), [`random_holdout`](random_holdout.md).

- `argo_profile_at_every_metre`, clause `interpolate_profile_smoothly`: wrong answer (asked for smooth_through_every_value; it gives best_estimate_per_cell).
- `fill_cloud_gaps_sst`, clause `reconstruct_under_clouds`: admitted. It is in the plan selection chose.
- `find_dominant_tides`, clause `fill_gauge_gaps`: wrong answer (asked for between_neighbours; it gives best_estimate_per_cell).
- `heat_content_of_a_profile`, clause `interpolate_profile_smoothly`: wrong answer (asked for smooth_through_every_value; it gives best_estimate_per_cell).
- `map_methane_column`, clause `map_xch4`: wrong answer (asked for calibrated_interval_per_cell; it gives best_estimate_per_cell).
- `map_sea_surface_height`, clause `map_sla`: wrong answer (asked for calibrated_interval_per_cell; it gives best_estimate_per_cell).

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`eof`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/xrtoolz-ops/src/xrops/transforms/_src/eof.py#L10) in `packages/xrtoolz-ops/src/xrops/transforms/_src/eof.py`
- [`eof_reconstruct`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/xrtoolz-ops/src/xrops/transforms/_src/eof.py#L118) in `packages/xrtoolz-ops/src/xrops/transforms/_src/eof.py`

How the code differs from this entry:
A decomposition and a reconstruction of a field, which are the steps of DINEOF, without the loop that fills the gaps and the choice of the number of modes by held-out values.

## Other notations

```tex
\mat{X}^{(k+1)} = \mat{M} \odot \mat{X} + (1 - \mat{M}) \odot \mat{U}_r \mat{S}_r \mat{V}_r^\top
```

```numpy
u, s, vt = np.linalg.svd(filled, full_matrices=False)
filled = np.where(observed, values, (u[:, :r] * s[:r]) @ vt[:r])
```

## Principles it rests on

- `missing_not_at_random`: When whether a value is missing depends on the value itself or on what causes it, the observed values are not a sample of the missing ones, and errors measured where data exist understate those where they do not.
- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Beckers and Rixen (2003), J. Atmos. Oceanic Technol. 20(12), 1839–1856
