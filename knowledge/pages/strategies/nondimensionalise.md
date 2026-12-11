# nondimensionalise

Also called: Buckingham pi, scaling analysis.

Taught in: modelling (chapter 2).

Lives: in memory.

Verb: `convert_units`, a kind of `transformation`.
Rung: primitive.
Layer: general.

Rewrite a problem in ratios that carry no units, so that fewer numbers describe it and their sizes say which terms matter.

## What the name hides

The scales chosen for length, time and so on: a poor choice gives ratios that say nothing.
That the ratios count how many numbers matter, not how they combine; that still needs physics or data.

## In maths

```text
n quantities in k independent units give n − k dimensionless groups
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `quantities` | ({element}) | `{value}` |
| output | `groups` | ({group}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `dimensionless_groups` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n**3` | illustrative |
| memory | `n**2` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `altimeter_times_on_tai`, clause `utc_to_tai`: wrong answer (asked for same_instant_on_a_uniform_scale; it gives dimensionless_groups).
- `dimensionless_numbers_of_the_gulf_stream`, clause `dimensionless_numbers_of_the_stream`: admitted. It is in the plan selection chose.
- `estimate_methane_flux`, clause `convert_column_units`: wrong answer (asked for physical_units_per_cell; it gives dimensionless_groups).
- `heights_above_the_geoid`, clause `subtract_geoid`: wrong answer (asked for height_above_the_geoid; it gives dimensionless_groups).
- `rank_facilities_by_unreported_methane`, clause `convert_rate_to_annual`: wrong answer (asked for physical_units_per_cell; it gives dimensionless_groups).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: nondimensional, dimensionless, buckingham, pi_theorem.

## Other notations

```tex
\Pi_j = \prod_{i=1}^{n} q_i^{a_{ji}}, \text{ for } j = 1, \ldots, n - k
```

```pint
groups = pint.pi_theorem({'U': '[length]/[time]', 'L': '[length]', 'K': '[length]**2/[time]'})
```

## Principles it rests on

- `units_bookkeeping`: Two fields can only be combined when their units agree, and a conversion carries its own assumptions.
