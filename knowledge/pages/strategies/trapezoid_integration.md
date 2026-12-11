# trapezoid_integration

Taught in: numerical methods (chapter 4), maths (chapter 7).

Lives: in memory.

Verb: `integrate`, a kind of `accumulation`.
Rung: primitive.
Layer: general.

Integrate sampled values by joining neighbours with straight lines and adding the areas under them.

## What the name hides

That the samples are close enough for straight lines: the error falls with the square of the spacing, and a peak between samples is missed whole.
On unevenly spaced samples the spacings must be given, or a spacing of one is assumed.

## In maths

```text
∫ f dx ≈ Σ_i ½ (f_i + f_{i+1}) (x_{i+1} − x_i)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `positions` | ({element}) | `{length}` |
| input | `values` | ({element}) | `{density}` |
| output | `integral` | scalar | `{total}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `area_under_straight_segments` | none |
| `point_value` | `integral_of_a_profile` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `3*n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `close_a_gulf_stream_heat_budget`, clause `close_the_box_budget`: wrong answer (asked for what_the_terms_do_not_explain; it gives area_under_straight_segments, integral_of_a_profile).
- `column_from_a_profile`, clause `integrate_profile_to_column`: admitted. It is in the plan selection chose.
- `heat_content_of_a_profile`, clause `integrate_temperature_over_depth`: admitted. It is in the plan selection chose.

## In GeoStack

**jejjohnson/functax** (Core), read.
- [`trapezoid`](https://github.com/jejjohnson/functax/blob/10b76c9164f2381fd867fcf5c58bec3c5ae089b3/src/functax/_src/quad/_rules.py#L220) in `src/functax/_src/quad/_rules.py`

**jejjohnson/integrix** (Core), read.
- [`cumulative`](https://github.com/jejjohnson/integrix/blob/8fe9a486f93dd6e439ed2d5d6af72b279b5304bc/src/integrix/_src/scan/_cumulative.py#L27) in `src/integrix/_src/scan/_cumulative.py`

## Other notations

```tex
\int f \mathrm{d}x \approx \sum_i \frac{1}{2} (f_i + f_{i+1}) (x_{i+1} - x_i)
```

```numpy
integral = np.trapezoid(values, positions)
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
- `units_bookkeeping`: Two fields can only be combined when their units agree, and a conversion carries its own assumptions.
