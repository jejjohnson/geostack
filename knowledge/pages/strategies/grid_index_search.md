# grid_index_search

Taught in: algorithms (chapter 5).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `matching`.
Rung: algorithm.
Layer: general.

Find the stored points near each query by looking only in the query's grid cell and the cells around it.

## What the name hides

The cell size: too small and most cells are empty, too large and each cell is a full scan.
Points crowded into a few cells bring the full scan back there.

## In maths

```text
candidates(q) = the points in the cells within r of cell(q)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `points` | ({stored}, coord) | `{length}` |
| input | `queries` | ({query}, coord) | `{length}` |
| output | `neighbours` | ({query}, {candidate}) | `1` |

Settings: `cell_size` = `1000.0`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `element_set` | `within_radius` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*n + 30*m` | illustrative |
| memory | `2*n` | illustrative |
| accuracy | `0.0` | illustrative |

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: grid index, cell list, bucket, spatial hash.

## Other notations

```tex
\op{candidates}(\vect{q}) = \bigcup_{c : d(c, \op{cell}(\vect{q})) \le r} \op{points}(c)
```

```numpy
cell = np.floor(points / cell_size).astype(np.int64)
```
