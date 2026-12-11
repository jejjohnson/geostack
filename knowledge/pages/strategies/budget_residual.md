# budget_residual

Also called: closure check.

Taught in: modelling (chapter 3).

Lives: in memory.

Verb: `integrate`, a kind of `accumulation`.
Rung: primitive.
Layer: general.

Add up everything that enters, leaves and is stored in a region, and see what is left over.

## What the name hides

That the leftover holds every error of every term as well as whatever was not counted, so it is small only if all of them are.
Terms measured over different times or areas do not add.
A budget that closes can still be wrong in two terms that cancel.

## In maths

```text
r = dM/dt − (Σ sources − Σ sinks − net outflow)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `storage_change` | scalar | `{rate}` |
| input | `terms` | ({term}) | `{rate}` |
| output | `residual` | scalar | `{rate}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `what_the_terms_do_not_explain` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `close_a_gulf_stream_heat_budget`, clause `close_the_box_budget`: admitted. It is in the plan selection chose.
- `column_from_a_profile`, clause `integrate_profile_to_column`: wrong answer (asked for integral_of_a_profile; it gives what_the_terms_do_not_explain).
- `heat_content_of_a_profile`, clause `integrate_temperature_over_depth`: wrong answer (asked for integral_of_a_profile; it gives what_the_terms_do_not_explain).

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`budget_residual`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/xrtoolz-ops/src/xrops/budgets/_src/residual.py#L8) in `packages/xrtoolz-ops/src/xrops/budgets/_src/residual.py`
- [`heat_budget_residual`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/xrtoolz-ops/src/xrops/budgets/_src/heat.py#L10) in `packages/xrtoolz-ops/src/xrops/budgets/_src/heat.py`

## Other notations

```tex
r = \frac{\mathrm{d}M}{\mathrm{d}t} - \left( \sum \text{sources} - \sum \text{sinks} - \oint \vect{F} \cdot \mathrm{d}\vect{n} \right)
```

```numpy
residual = storage_change - terms.sum()
```

## Principles it rests on

- `error_propagation`: The error of a product is dominated by its least certain factor.
- `units_bookkeeping`: Two fields can only be combined when their units agree, and a conversion carries its own assumptions.
