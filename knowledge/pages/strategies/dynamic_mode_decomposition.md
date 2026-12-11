# dynamic_mode_decomposition

Also called: DMD.

Taught in: operators (chapter 11).

Lives: in memory.

Verb: `decompose`, a kind of `transformation`.
Rung: algorithm.
Layer: general.

Find the patterns of a record that each oscillate at one frequency and grow or decay at one rate, from the best linear map that carries each snapshot to the next.

## What the name hides

That the record is close to linear dynamics, so a front that moves or a regime that switches is smeared over many modes.
That snapshots are evenly spaced in time.
And the rank of the truncation before the fit, which decides which modes appear and how noisy their frequencies are.

## Steps

The name stands for these steps, joined by `then`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`singular_value_decomposition`](singular_value_decomposition.md) | `decompose` | Write a matrix as a rotation, a stretch along perpendicular directions, and another rotation. |

## In maths

```text
X₂ ≈ A X₁,  A = U_r Ã U_rᵀ,  Ã W = W Λ,  modes Φ = X₂ V_r S_r⁻¹ W
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `snapshots` | (time, {feature}) | `{value}` |
| output | `modes` | ({mode}, {feature}) | `1` |
| output | `frequencies` | ({mode}) | `{frequency}` |
| output | `growth_rates` | ({mode}) | `{frequency}` |

Settings: `rank` = `20`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `modes_with_one_frequency_each` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `10*N*T**2` | illustrative |
| memory | `3*N*T` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `how_ill_conditioned_is_the_background`, clause `spectrum_of_background_covariance`: wrong answer (asked for condition_number; it gives modes_with_one_frequency_each).
- `how_ill_posed_are_the_unit_plumes`, clause `spectrum_of_unit_plumes`: wrong answer (asked for condition_number; it gives modes_with_one_frequency_each).
- `oscillating_sst_modes`, clause `find_oscillating_sst_modes`: admitted. It is in the plan selection chose.
- `patterns_of_european_summers`, clause `find_summer_patterns`: wrong answer (asked for most_variance_in_fewest_patterns; it gives modes_with_one_frequency_each).
- `patterns_of_simulated_plumes`, clause `find_plume_patterns`: wrong answer (asked for most_variance_in_fewest_patterns; it gives modes_with_one_frequency_each).

## In GeoStack

Searched for and not found.
Searched: The source of the libraries under references/, for "dmd", "dynamic_mode" and "koopman"; the reduced-order code is principal components (geotoolz's eof, vardax's eof_basis), and nothing fits a linear map between snapshots.

## Other notations

```tex
\mat{X}_2 \approx \mat{A} \mat{X}_1
\tilde{\mat{A}} = \mat{U}_r^\top \mat{X}_2 \mat{V}_r \mat{S}_r^{-1}
```

```numpy
u, s, vt = np.linalg.svd(x1, full_matrices=False)
a_tilde = u[:, :r].T @ x2 @ vt[:r].T / s[:r]
rates, w = np.linalg.eig(a_tilde)
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Schmid (2010), J. Fluid Mech. 656, 5–28
