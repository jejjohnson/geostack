# run_length_encoding

Taught in: data structures (chapter 1).

Lives: in memory.

Verb: `encode`, a kind of `transformation`.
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

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `lossless_recoding` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `1.12*n` | measured, `numpy` notation, in `geobench/costs/first_batch.json` |
| memory | `0.425*n` | measured, `numpy` notation, in `geobench/costs/first_batch.json` |
| accuracy | `0.0` | derived: lossless: the run values and lengths give back every element |
| storage | `16*r` | derived: each run keeps its value and its length, 8 bytes each as the notation computes them (a float64 value, an int64 length) |

## Where it is used

- `keep_a_speckled_flood_mask`, clause `encode_scene_flood_mask`: infeasible (declared storage 8e+07 bytes over 2e+07 bytes on its own).
- `order_an_archive_along_a_curve`, clause `key_scenes_along_a_curve`: wrong answer (asked for mostly_order_keeping; it gives lossless_recoding).
- `store_a_label_mask_as_runs`, clause `encode_mask_as_runs`: admitted. It is in the plan selection chose.

## In GeoStack

**jejjohnson/gridax** (GeoNumerics), read.
- [`_run_lengths`](https://github.com/jejjohnson/gridax/blob/2cf8a41614a919467a82dcadf4097eed6cdce7ea/packages/gridax/src/gridax/_src/mask/base.py#L49) in `packages/gridax/src/gridax/_src/mask/base.py`

How the code differs from this entry:
A private helper that measures runs along a mask; it is not exported.

## Other notations

```tex
x_t = v_r \text{ for } N_{r-1} < t \le N_r
N_r = \sum_{s=1}^{r} n_s
```

```numpy
starts = np.flatnonzero(np.r_[True, values[1:] != values[:-1]])
lengths = np.diff(np.r_[starts, values.size])
```
