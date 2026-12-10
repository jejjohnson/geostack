# analytical_bayesian_inversion

Also called: analytical inversion, optimal estimation.

Verb: `quantify_source`, a kind of `inversion`.
Rung: model.
Layer: general.

Combine a prior estimate of the unknowns with observations through a linear forward model, in closed form: the posterior mean, its error variance, and the averaging kernel that says how much of each unknown the observations set.

## What the name hides

That the forward model is linear and every error Gaussian, so the posterior is too.
The prior and observation error covariances, which set how far the answer leaves the prior; a common fix scales the observation term by a factor chosen by eye.
The trace of the averaging kernel counts the independent pieces of information, and every unknown not among them is the prior again.

## In maths

```text
x̂ = x_A + G (y − K x_A),  G = S_A Kᵀ (K S_A Kᵀ + S_O)⁻¹;  Ŝ = (Kᵀ S_O⁻¹ K + S_A⁻¹)⁻¹;  A = I − Ŝ S_A⁻¹;  DOFS = tr A
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `jacobian` | (obs, {unknown}) | `{signal} / ({rate})` |
| input | `observations` | (obs) | `{signal}` |
| input | `prior_mean` | ({unknown}) | `{rate}` |
| input | `prior_variance` | ({unknown}) | `{rate}2` |
| output | `posterior_mean` | ({unknown}) | `{rate}` |
| output | `posterior_variance` | ({unknown}) | `{rate}2` |
| output | `averaging_kernel` | ({unknown}, {unknown}) | `1` |

Settings: `observation_error_ppb` = `15.0`, `regularisation_factor` = `1.0`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `calibrated_interval_per_cell` | `linear_regime` = True, `prior_covariance_declared` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `M*E**2 + E**3` | illustrative |
| memory | `M*E + E**2` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `estimate_methane_flux`, clause `quantify_flux`: wrong answer (asked for calibrated_interval; it gives calibrated_interval_per_cell).
- `invert_basin_emissions`, clause `invert_emissions_analytically`: admitted. It is in the plan selection chose.

## In GeoStack

**jejjohnson/radtrax** (GeoModels), read.
- [`gauss_newton_posterior`](https://github.com/jejjohnson/radtrax/blob/8c49ff1da9b6603a3075e43f51f83ff84dd49b62/src/radtrax/retrieval/var3d/diagnostics.py#L89) in `src/radtrax/retrieval/var3d/diagnostics.py`
- [`averaging_kernel`](https://github.com/jejjohnson/radtrax/blob/8c49ff1da9b6603a3075e43f51f83ff84dd49b62/src/radtrax/retrieval/var3d/diagnostics.py#L170) in `src/radtrax/retrieval/var3d/diagnostics.py`
- [`degrees_of_freedom_for_signal`](https://github.com/jejjohnson/radtrax/blob/8c49ff1da9b6603a3075e43f51f83ff84dd49b62/src/radtrax/retrieval/var3d/diagnostics.py#L250) in `src/radtrax/retrieval/var3d/diagnostics.py`

How the code differs from this entry:
A per-scene 3D-Var retrieval: the posterior is a Laplace approximation at the minimum and the averaging kernel a lazy operator from the Hessian, not a closed-form inversion of a grid of emissions with an explicit Jacobian.
The averaging kernel and its trace are the same quantities.

## Other notations

```tex
\hat{\vect{x}} = \vect{x}_A + \mat{G} (\vect{y} - \mat{K} \vect{x}_A)
\hat{\mat{S}} = (\mat{K}^\top \mat{S}_O^{-1} \mat{K} + \mat{S}_A^{-1})^{-1}
\mat{A} = \mat{I} - \hat{\mat{S}} \mat{S}_A^{-1}
```

```numpy
posterior_cov = np.linalg.inv(jac.T @ (jac / obs_var[:, None]) + np.diag(1 / prior_var))
kernel = np.eye(n) - posterior_cov / prior_var
```

## Principles it rests on

- `information_content`: Observations constrain only some combinations of the unknowns; the rest of the answer is the prior, and the averaging kernel says which is which.
- `non_uniqueness`: Different causes can produce the same observation, so an inversion needs prior information to choose.
- `error_propagation`: The error of a product is dominated by its least certain factor.

## Sources

- Jacob et al. (2016), Atmos. Chem. Phys. 16, 14371–14396
- Varon et al. (2022), Geosci. Model Dev. 15, 5787–5805
