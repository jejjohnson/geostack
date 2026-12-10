# persistence_forecast

Also called: persistence.

Verb: `forecast`, a kind of `simulation`.
Rung: primitive.
Layer: general.

Forecast that the field at the lead is the field today.

## What the name hides

Nothing, which is its use: it costs nothing and is hard to beat at short leads for a field that changes slowly, so any forecast is judged against it.

## In maths

```text
x̂_{t+τ} = x_t
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `history` | (time, cell) | `{value}` |
| output | `forecast` | (cell) | `{value}` |

## What it can answer

Nothing on its own: it is a step inside other methods.

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `N` | illustrative |
| memory | `N` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

A step of [`mse_skill_score`](mse_skill_score.md).

## In GeoStack

Searched for and not found.
Searched: The same search as for the linear inverse model, plus "persistence"; geotoolz's hits are about Carbon Mapper's source persistence, not a forecast.

## Other notations

```tex
\hat{\vect{x}}_{t+\tau} = \vect{x}_t
```

```numpy
forecast = history[-1]
```

## Principles it rests on

- `reference_forecast`: A forecast is skilful only by comparison with a forecast that costs nothing, such as persistence or climatology, scored on the same cases.
