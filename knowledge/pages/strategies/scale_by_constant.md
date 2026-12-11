# scale_by_constant

Taught in: geospatial (chapter 14).

Verb: `convert_units`, a kind of `transformation`.
Rung: primitive.
Layer: general.

Multiply every value by one conversion factor.

## What the name hides

That the factor is exact only for a change of units.
A factor that turns one quantity into another, a column into a mass, carries an error and assumptions of its own.

## In maths

```text
b = c a
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `field` | ({element}) | `{from}` |
| output | `field` | ({element}) | `{to}` |

Settings: `factor` = `None`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `physical_units_per_cell` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `P` | illustrative |
| memory | `P` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `altimeter_times_on_tai`, clause `utc_to_tai`: wrong answer (asked for same_instant_on_a_uniform_scale; it gives physical_units_per_cell).
- `dimensionless_numbers_of_the_gulf_stream`, clause `dimensionless_numbers_of_the_stream`: wrong answer (asked for dimensionless_groups; it gives physical_units_per_cell).
- `estimate_methane_flux`, clause `convert_column_units`: admitted. It is in the plan selection chose.
- `heights_above_the_geoid`, clause `subtract_geoid`: wrong answer (asked for height_above_the_geoid; it gives physical_units_per_cell).
- `rank_facilities_by_unreported_methane`, clause `convert_rate_to_annual`: admitted. It is in the plan selection chose.

## In GeoStack

**jejjohnson/plumax** (GeoModels), run.
- [`ppm_m_to_column_mass`](https://github.com/jejjohnson/plumax/blob/f7fdc8cefdc8d6a7903275a0136e3199d4e47e35/src/plumax/_src/units.py#L59) in `src/plumax/_src/units.py`
- [`convert_column_units`](https://github.com/jejjohnson/plumax/blob/f7fdc8cefdc8d6a7903275a0136e3199d4e47e35/src/plumax/geo/_src/plume_array.py#L221) in `src/plumax/geo/_src/plume_array.py`
- [`ColumnToMass`](https://github.com/jejjohnson/plumax/blob/f7fdc8cefdc8d6a7903275a0136e3199d4e47e35/src/plumax/geo/_src/plume.py#L1105) in `src/plumax/geo/_src/plume.py`

Run by the bench on `permian_point_source_v1` (referee rung), calling convert_column_units; what it found is in `evidence/geobench/geostack/permian_point_source_v1.json`.

How the code differs from this entry:
The code computes the factor from a pressure and a temperature, and defaults to 101 325 Pa and 288.15 K, which gives 6.785e-7 kg m-2 per ppm m.
The convert_column_units clause now uses the same air.
Air 15 K colder changes the factor by 5.5 %, more than the 3 % the strategy declares as its error.

## Other notations

```tex
b = c a
```

```numpy
factor * a
```

## Principles it rests on

- `units_bookkeeping`: Two fields can only be combined when their units agree, and a conversion carries its own assumptions.
