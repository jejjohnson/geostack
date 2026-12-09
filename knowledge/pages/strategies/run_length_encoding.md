# run_length_encoding

Taught in: data structures (chapter 1).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `transformation`.
Rung: primitive.
Layer: general.

Store a sequence as its values and how many times each repeats in a row.

## What the name hides

That it pays only when values come in runs, as masks and flags do; on noisy data it doubles the size.
And that reaching the n-th element now means adding up runs.

## In maths

```text
x = (v_1 repeated n_1 times, v_2 repeated n_2 times, …)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `values` | ({element}) | `1` |
| output | `run_value` | ({run}) | `1` |
| output | `run_length` | ({run}) | `1` |

## What it can answer

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `lossless_recoding` | none |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `3*n` | illustrative |
| memory | `2*n` | illustrative |
| accuracy | `0.0` | illustrative |

## Other notations

```numpy
starts = np.flatnonzero(np.r_[True, values[1:] != values[:-1]]); lengths = np.diff(np.r_[starts, values.size])
```
