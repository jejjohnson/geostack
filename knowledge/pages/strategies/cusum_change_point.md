# cusum_change_point

Also called: CUSUM.

Taught in: algorithms (chapter 11).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `detect`, a kind of `classification`.
Rung: algorithm.
Layer: general.

Find when the level of a series shifted, by adding up its departures from a reference until the sum crosses a limit.

## What the name hides

The reference level and the limit, which trade late alarms against false ones.
That it assumes one level before and one after: a slow drift or a seasonal cycle raises alarms with no change behind them.

## In maths

```text
S_t = max(0, S_{t−1} + x_t − μ₀ − k); alarm at the first t with S_t > h
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `series` | (time) | `{value}` |
| output | `alarm` | (time) | `1` |

Settings: `slack` = `0.5`, `limit` = `5.0`.

## What it can answer

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `element_set` | `first_crossing` | none |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `3*T` | illustrative |
| memory | `T` | illustrative |
| accuracy | `data_dependent` | data dependent |

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: cusum, change point.

## Other notations

```tex
S_t = \max(0, S_{t-1} + x_t - \mu_0 - k)
```

```numpy
s = max(0.0, s + x[t] - reference - slack)
```

## Concepts it rests on

- `multiple_comparisons`: A value that is rare in one cell is common somewhere among many cells, so a threshold must be set for the whole field.

## Sources

- Page (1954), Biometrika 41, 100–115
