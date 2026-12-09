# extent_along_direction

Verb: `integrate`, a kind of `accumulation`.
Rung: primitive.
Layer: general.

Length of a mask measured along one direction.

## What the name hides

That the direction has to be known, the wind as a rule, and that a mask with a gap or a stray cell far downwind gets a length set by the gap or the stray cell.

## In maths

```text
L = h · (number of rows along the direction that the mask touches)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `mask` | (cell) | `1` |
| output | `length` | scalar | `{length}` |

## What it can answer

Nothing on its own: it is a step inside other methods.

## Where it is used

A step of [`ime_flux`](ime_flux.md).

## In GeoStack

**jejjohnson/plumax** (GeoModels), read.
- [`plume_length`](https://github.com/jejjohnson/plumax/blob/2a337fc68a48c6e2b15ed0570c6f9c4aafc48276/src/plumax/geo/_src/plume_array.py#L371) in `src/plumax/geo/_src/plume_array.py`

How the code differs from this entry:
It measures the largest distance between plume pixels, or the skeleton's length, with no direction given.
Nothing measures the extent along the wind.

## Other notations

```tex
L = h N_\text{rows}
```

```numpy
cell_size * mask.any(axis=1).sum()
```
