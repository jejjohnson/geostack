# cubic_spline_interpolation

Taught in: numerical methods (chapter 3), algorithms (chapter 21).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `estimation`.
Rung: algorithm.
Layer: general.

Draw a smooth curve through known values with a cubic piece between each pair, joined so that slope and curvature have no jumps.

## What the name hides

That it overshoots near a jump, and can go negative between positive values.
The conditions at the two ends, which change the curve near them.
And that it passes through every value, noise included.

## In maths

```text
s(x) = a cubic on each [x_i, x_{i+1}], with s, s′ and s″ continuous and s(x_i) = f_i
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `positions` | ({element}) | `{length}` |
| input | `values` | ({element}) | `{value}` |
| input | `queries` | ({query}) | `{length}` |
| output | `estimate` | ({query}) | `{value}` |

## What it can answer

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `smooth_through_every_value` | none |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `20*n + 20*m` | illustrative |
| memory | `4*n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Other notations

```scipy
estimate = interpolate.CubicSpline(positions, values)(queries)
```

## Concepts it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
