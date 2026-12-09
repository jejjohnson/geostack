# empirical_quantile

Also called: percentile, sample quantile.

Taught in: maths (chapter 15), visualisation (chapter 6).

Verb: `estimate_statistics`, a kind of `estimation`.
Rung: primitive.
Layer: general.

The value that a fraction q of a sample lies below.

## What the name hides

How the value is read between two sample members (linear interpolation here), and that the tail of a small sample is poorly known: the 90 % quantile of 40 values rests on four.

## In maths

```text
q̂ = x_(k) + (h − k)(x_(k+1) − x_(k)),  h = (n − 1) q,  k = ⌊h⌋,  x_(1) ≤ … ≤ x_(n)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `values` | ({sample}) | `{value}` |
| output | `quantile` | scalar | `{value}` |

Settings: `q` = `0.9`.

## What it can answer

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `quantile_of_a_sample` | none |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `20*n` | illustrative |
| memory | `2*n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `estimate_heat_return_period`, clause `set_high_threshold`: admitted. A feasible plan uses it, but a faster one was chosen.
- `estimate_sea_level_trend`, clause `fit_sea_level_trend`: wrong answer (asked for least_squared_misfit; it gives quantile_of_a_sample).
- `find_dominant_tides`, clause `fill_gauge_gaps`: wrong answer (asked for between_neighbours; it gives quantile_of_a_sample).
- `find_dominant_tides`, clause `estimate_sea_level_spectrum`: wrong answer (asked for variance_per_frequency; it gives quantile_of_a_sample).
- `find_dominant_tides`, clause `fit_tidal_harmonics`: wrong answer (asked for least_squared_misfit; it gives quantile_of_a_sample).
- `find_heatwave_events`, clause `estimate_heat_threshold`: admitted. It is in the plan selection chose.

## In GeoStack

**jejjohnson/pyrox** (GeoML), read.
- [`quantile_threshold`](https://github.com/jejjohnson/pyrox/blob/ef0ce2bf19f53bf4556421b607f30fcc9c36859a/packages/pyrox-xtreme/src/pyrox_xtreme/extraction/threshold.py#L43) in `packages/pyrox-xtreme/src/pyrox_xtreme/extraction/threshold.py`

How the code differs from this entry:
It takes the quantile over named dims of the whole array, so over all of time in each cell.
It has no grouping: a threshold for each day of the year needs a group-by first.

## Other notations

```numpy
np.quantile(values, q)
```

```sql
SELECT percentile_cont(0.9) WITHIN GROUP (ORDER BY value) FROM sample
```

## Concepts it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
