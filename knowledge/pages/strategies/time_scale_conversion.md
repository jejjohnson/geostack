# time_scale_conversion

Taught in: geospatial (chapter 12).

Lives: in memory.

Verb: `convert_units`, a kind of `transformation`.
Rung: primitive.
Layer: general.

Convert an instant between civil time (UTC) and a uniform time scale (TAI, GPS time) by adding the leap seconds in force at that date.

## What the name hides

That UTC is not uniform: a minute can hold 61 seconds, so differences of UTC stamps are off by the leap seconds between them.
That the table of leap seconds is data, published and changing, not a formula.

## In maths

```text
TAI = UTC + ΔAT(date);  GPS = TAI − 19 s
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `utc` | ({element}) | `s` |
| output | `tai` | ({element}) | `s` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `same_instant_on_a_uniform_scale` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `altimeter_times_on_tai`, clause `utc_to_tai`: admitted. It is in the plan selection chose.
- `dimensionless_numbers_of_the_gulf_stream`, clause `dimensionless_numbers_of_the_stream`: wrong answer (asked for dimensionless_groups; it gives same_instant_on_a_uniform_scale).
- `estimate_methane_flux`, clause `convert_column_units`: wrong answer (asked for physical_units_per_cell; it gives same_instant_on_a_uniform_scale).
- `heights_above_the_geoid`, clause `subtract_geoid`: wrong answer (asked for height_above_the_geoid; it gives same_instant_on_a_uniform_scale).
- `rank_facilities_by_unreported_methane`, clause `convert_rate_to_annual`: wrong answer (asked for physical_units_per_cell; it gives same_instant_on_a_uniform_scale).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: leap second, tai, gps time.
Plumax's TimeAxis counts UTC seconds from a start.

## Other notations

```tex
t_\text{TAI} = t_\text{UTC} + \Delta_\text{AT}(\text{date})
t_\text{GPS} = t_\text{TAI} - 19
```

```astropy
tai = Time(utc, scale='utc').tai
```

## Principles it rests on

- `units_bookkeeping`: Two fields can only be combined when their units agree, and a conversion carries its own assumptions.
