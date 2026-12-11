# histogram

Taught in: visualisation (chapter 7), maths (chapter 8).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory, at rest, distributed.

Verb: `aggregate`, a kind of `accumulation`.
Rung: primitive.
Layer: general.

Count how many values fall in each of a set of bins.

## What the name hides

The bins: their width and where they start change the shape, and can make or hide a second peak.
A tail of rare values disappears on a linear count axis.
And counts in bins of unequal width must be divided by the width to be compared.

## In maths

```text
c_b = |{ i : e_b ≤ x_i < e_{b+1} }|
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `values` | ({element}) | `{value}` |
| output | `counts` | ({bin}) | `1` |

Settings: `bins` = `50`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `cardinality` | `count_per_bin` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`StreamingHistogram`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-patcher/src/geopatcher/_src/spatial/aggregation.py#L1631) in `packages/geotoolz-patcher/src/geopatcher/_src/spatial/aggregation.py`
- [`rank_histogram`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/xrtoolz-ops/src/xrops/metrics/_src/probabilistic.py#L114) in `packages/xrtoolz-ops/src/xrops/metrics/_src/probabilistic.py`

How the code differs from this entry:
Two special histograms: one built while aggregating patches, and the rank histogram of an ensemble.

**jejjohnson/pipekit** (Core), read.
- [`Histogram`](https://github.com/jejjohnson/pipekit/blob/b2f3043b25388484aac58bde956f8eb982ccdf2d/packages/pipekit-ops/src/pipekit_ops/observe/_observers.py#L445) in `packages/pipekit-ops/src/pipekit_ops/observe/_observers.py`

How the code differs from this entry:
An observer that captures histograms of what flows through a pipeline.

## Other notations

```tex
c_b = \vert \{ i : e_b \le x_i < e_{b+1} \} \vert
```

```numpy
counts, edges = np.histogram(values, bins=50)
```

```sql
SELECT width_bucket(value, 0, 100, 50) AS bin, count(*) FROM t GROUP BY bin
```
