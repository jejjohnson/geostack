# k_means

Taught in: algorithms (chapter 9).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `classification`.
Rung: algorithm.
Layer: general.

Split points into k groups by moving k centres until each point belongs to its nearest centre.

## What the name hides

The number k, which is given and not found.
The start, which changes the answer.
And the shape it assumes: round groups of similar size in the units of the coordinates, so a variable left unscaled decides the result.

## In maths

```text
min over labels z and centres μ of Σ_i ‖x_i − μ_{z_i}‖²
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `points` | ({element}, feature) | `{value}` |
| output | `label` | ({element}) | `1` |

Settings: `k` = `3`.

## What it can answer

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `assignment` | `nearest_centre` | none |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `20*n*k` | illustrative |
| memory | `2*n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Other notations

```tex
['\\min_{z, \\gvect{\\mu}} \\sum_i \\Vert \\vect{x}_i - \\gvect{\\mu}_{z_i} \\Vert_2^2']
```

```scipy
centres, label = cluster.vq.kmeans2(points, k, minit='++', seed=0)
```

## Concepts it rests on

- `non_uniqueness`: Different causes can produce the same observation, so an inversion needs prior information to choose.
