# green_function_superposition

Taught in: operators (chapter 7).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `observe`, a kind of `transformation`.
Rung: algorithm.
Layer: general.

Get the response to many sources by adding up the response to each, when the response to one unit source is known.

## What the name hides

That the system is linear in the sources, and the unit response the same wherever the source sits only if the medium is uniform.
The matrix of responses is dense: every source reaches every receptor.

## In maths

```text
y(x_i) = Σ_j G(x_i, s_j) q_j
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `sources` | ({source}) | `{rate}` |
| output | `response` | (obs) | `{signal}` |

## What it can answer

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `sum_of_unit_responses` | none |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `N*M` | illustrative |
| memory | `N*M` | illustrative |
| accuracy | `0.0` | illustrative |

## Other notations

```tex
['y(\\vect{x}_i) = \\sum_j G(\\vect{x}_i, \\vect{s}_j) q_j']
```

```integrix
response = green_operator(kernel, rule, receptors)(rates)
```

## Concepts it rests on

- `linearisation`: A linear model of a nonlinear measurement holds only while the signal is small.
