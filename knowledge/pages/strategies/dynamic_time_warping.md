# dynamic_time_warping

Taught in: algorithms (chapter 11).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `matching`.
Rung: algorithm.
Layer: general.

Align two series that show the same shape at different speeds, by stretching each in time until they differ least.

## What the name hides

That it aligns anything with anything: there is always a best alignment, even between unrelated series.
The window that limits the stretching is what keeps it honest.
Its distance is not a metric, so it cannot go into an index that needs one.

## In maths

```text
D(i, j) = |a_i − b_j| + min(D(i−1, j), D(i, j−1), D(i−1, j−1))
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `first` | ({first}) | `{value}` |
| input | `second` | ({second}) | `{value}` |
| output | `partner` | ({first}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `assignment` | `least_total_difference` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `3*n*m` | illustrative |
| memory | `n*m` | illustrative |
| accuracy | `data_dependent` | data dependent |

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: dtw, time warping.

## Other notations

```tex
D_{i,j} = \vert a_i - b_j \vert + \min(D_{i-1,j}, D_{i,j-1}, D_{i-1,j-1})
```

```numpy
D[i, j] = abs(a[i] - b[j]) + min(D[i - 1, j], D[i, j - 1], D[i - 1, j - 1])
```

## Principles it rests on

- `non_uniqueness`: Different causes can produce the same observation, so an inversion needs prior information to choose.
