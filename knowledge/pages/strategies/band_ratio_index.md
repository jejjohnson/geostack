# band_ratio_index

Verb: `retrieve`, a kind of `inversion`.
Rung: primitive.
Layer: general.

Ratio of an absorbing channel to a reference channel, as a unitless indicator of the absorber.

## What the name hides

That every other difference between the two channels is read as the absorber: a surface brighter in one channel than the other, aerosol, and the instrument's own calibration.
A dark or bright surface moves the ratio as much as a plume does.

## In maths

```text
r = y_absorbing / y_reference
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `samples` | (cell, channel) | `{signal}` |
| output | `index` | (cell) | `1` |

Settings: `absorbing_channel` = `None`, `reference_channel` = `None`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `relative_index_per_cell` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `P` | illustrative |
| memory | `P` | illustrative |
| accuracy | `0.50` | illustrative |

## Where it is used

- `detect_methane_plume`, clause `retrieve_column`: wrong answer (asked for physical_units_per_cell; it gives relative_index_per_cell).
- `estimate_methane_flux`, clause `retrieve_column`: wrong answer (asked for physical_units_per_cell; it gives relative_index_per_cell).

## In GeoStack

**jejjohnson/radtrax** (GeoModels), read.
- [`swir_contrast`](https://github.com/jejjohnson/radtrax/blob/2b0a2ddfc1499987d383d0c215745d9b9c243268/src/radtrax/retrieval/mbmp.py#L99) in `src/radtrax/retrieval/mbmp.py`
- [`mbsp_signal`](https://github.com/jejjohnson/radtrax/blob/2b0a2ddfc1499987d383d0c215745d9b9c243268/src/radtrax/retrieval/mbmp.py#L172) in `src/radtrax/retrieval/mbmp.py`
- [`mbmp_signal`](https://github.com/jejjohnson/radtrax/blob/2b0a2ddfc1499987d383d0c215745d9b9c243268/src/radtrax/retrieval/mbmp.py#L196) in `src/radtrax/retrieval/mbmp.py`

How the code differs from this entry:
The code works on two named short-wave infrared bands and fits a scale factor between them on a background mask before taking the log ratio.
It also has a multi-pass form that compares with a reference scene of the same place.

## Other notations

```tex
r = \frac{y_\text{abs}}{y_\text{ref}}
```

```numpy
y[:, absorbing] / y[:, reference]
```
