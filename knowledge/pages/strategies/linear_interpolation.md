# linear_interpolation

Taught in: algorithms (chapter 21), numerical methods (chapter 3).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `estimation`.
Rung: primitive.
Layer: general.

Estimate a value between two known ones by drawing a straight line between them.

## What the name hides

That nothing happens between two samples that a straight line misses: a peak between them is cut off.
And what is done outside the range, where it either refuses or holds the end value.

## In maths

```text
f(x) ≈ f_i + (f_{i+1} − f_i)(x − x_i) / (x_{i+1} − x_i),  for x_i ≤ x ≤ x_{i+1}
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
| `point_value` | `between_neighbours` | none |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `20*m` | illustrative |
| memory | `m` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Other notations

```tex
['f(x) \\approx f_i + (f_{i+1} - f_i) \\frac{x - x_i}{x_{i+1} - x_i}']
```

```numpy
np.interp(queries, positions, values)
```

## Concepts it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
