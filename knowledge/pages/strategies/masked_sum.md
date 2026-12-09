# masked_sum

Verb: `integrate`, a kind of `accumulation`.
Rung: primitive.
Layer: general.

Total of a field over the cells of a mask, times the cell area.

## What the name hides

That every cell of the mask counts in full and every cell outside it not at all: a mask that is too tight drops the edges of the field, and one that is too wide adds noise and background.

## In maths

```text
m = A Σ_{i ∈ mask} Ω_i
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `field` | (cell) | `{density}` |
| input | `mask` | (cell) | `1` |
| output | `total` | scalar | `{total}` |

## What it can answer

Nothing on its own: it is a step inside other methods.

## Where it is used

A step of [`ime_flux`](ime_flux.md).

## In GeoStack

**jejjohnson/plumax** (GeoModels), read.
- [`IMEEstimate`](https://github.com/jejjohnson/plumax/blob/2a337fc68a48c6e2b15ed0570c6f9c4aafc48276/src/plumax/geo/_src/plume.py#L802) in `src/plumax/geo/_src/plume.py`

How the code differs from this entry:
The sum is inside IMEEstimate and is returned as ime_kg; it is not a function of its own.

## Other notations

```tex
m = A \sum_{i \in \text{mask}} \Omega_i
```

```numpy
field[mask].sum() * cell_area
```

```sql
SELECT SUM(value) * :cell_area FROM field WHERE in_mask
```
