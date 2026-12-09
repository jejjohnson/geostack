# kd_tree_search

Taught in: algorithms (chapter 5).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `matching`.
Rung: algorithm.
Layer: general.

Find the stored points nearest to each query by descending a tree that halves space along one coordinate at a time.

## What the name hides

That it is fast only in a few dimensions; past about ten, nearly every branch has to be opened.
That distance is straight-line in the coordinates given, so longitude and latitude need projecting first.
And the build, which is paid once and again whenever the points change.

## In maths

```text
j(q) = argmin_j ‖q − p_j‖
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `points` | ({stored}, coord) | `{length}` |
| input | `queries` | ({query}, coord) | `{length}` |
| output | `nearest` | ({query}) | `1` |

## What it can answer

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `assignment` | `nearest_stored_point` | none |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `20*n + 40*m` | illustrative |
| memory | `3*n` | illustrative |
| accuracy | `0.0` | illustrative |

## Other notations

```tex
['j(\\vect{q}) = \\mathrm{argmin}_j \\Vert \\vect{q} - \\vect{p}_j \\Vert_2']
```

```scipy
distance, nearest = spatial.cKDTree(points).query(queries, k=1)
```
