# exponential_smoothing

Taught in: algorithms (chapter 12).

Lives: in memory.

Verb: `smooth`, a kind of `estimation`.
Rung: primitive.
Layer: general.

Follow a series with an average that gives each older value a fixed fraction less weight.

## What the name hides

The fraction, which sets a memory of about one over it in steps.
That it lags any trend by that length.
And the start value, which is remembered for as long.

## In maths

```text
s_t = α x_t + (1 − α) s_{t−1}
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `series` | (time) | `{value}` |
| output | `smoothed` | (time) | `{value}` |

Settings: `alpha` = `0.1`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `recency_weighted_mean` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*T` | illustrative |
| memory | `T` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `despeckle_a_basin_mosaic`, clause `despeckle_each_patch`: wrong answer (asked for robust_local_value; it gives recency_weighted_mean).
- `follow_a_buoy_as_days_arrive`, clause `follow_buoy_sst`: admitted. It is in the plan selection chose.

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: exponential smoothing, exponential moving, ewm, ema.

## Other notations

```tex
s_t = \alpha x_t + (1 - \alpha) s_{t-1}
```

```pandas
series.ewm(alpha=alpha, adjust=False).mean()
```
