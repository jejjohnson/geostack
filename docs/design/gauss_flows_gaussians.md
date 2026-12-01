---
title: "Gaussian maths in gauss_flows comes from gaussx"
subtitle: "Design · gauss_flows, gaussx and the dependency graph"
short_title: gauss_flows Gaussians
description: "gauss_flows re-derives Gaussian densities, entropies and divergences that gaussx already computes on structured operators, and one of its copies has a wrong power of σ. It also imports gaussx only behind a guard, so its gaussx tests are skipped in CI, and its Kalman-flow example points at a class gaussx moved to pyrox-gauss. This page declares gaussx as a base dependency of gauss_flows and keeps only flowjax distribution shells in gauss_flows. Surveyed on origin/main on 1 December 2026."
date: 2026-12-01
keywords:
  - Gaussian
  - normalizing flows
  - probabilistic PCA
  - Kalman filter
  - gaussx
  - gauss_flows
numbering:
  heading_1: true
  heading_2: true
  figure: true
  table: true
  code: true
---

1 Dec 2026 · draft for review

- **Status:** proposed
- **Repositories:** gauss_flows (flowjax distributions), gaussx (Gaussian maths, unchanged), geostack (dependency graph)
- **Companion page:** [Shared conditioning](./shared_conditioning.md), which moves gauss_flows's conditioning onto geonnax. This page does not depend on it.
- **Related:** [gauss_flows#138](https://github.com/jejjohnson/gauss_flows/issues/138) (wrong σ power in `GaussianPCA`), [geostack#253](https://github.com/jejjohnson/geostack/issues/253) (geo-inference workspace), gaussx#846 (the NumPyro distributions leave gaussx for pyrox-gauss)

## Decision

Recommended: gauss_flows declares gaussx as a base dependency and takes every Gaussian density, sample, entropy, divergence and Kalman recursion with a non-diagonal covariance from it.
gauss_flows keeps thin `flowjax.distributions.AbstractDistribution` shells that hold the parameters and call gaussx, plus what is not Gaussian maths: the mixture's log-sum-exp over components, total correlation and mutual information as differences of entropies, and the Kalman flow's composition.
Diagonal Gaussians whose log-scale is known keep their change-of-variables form, because routing them through a covariance operator loses precision (see the background maths).

What does not change: gaussx itself, gauss_flows's public class names, and its flowjax-facing API (`log_prob`, `sample`, `cond_shape`).

Alternative: keep gauss_flows's own Gaussian code and only fix [gauss_flows#138](https://github.com/jejjohnson/gauss_flows/issues/138).
It is the smallest change, but it leaves a second copy of the Woodbury identity and the Kalman recursion to drift, and the gaussx tests stay skipped.

## Motivation

**gauss_flows re-derives Gaussian maths that gaussx owns, and one copy is wrong.** `GaussianPCA` hand-writes the Woodbury identity and the matrix-determinant lemma for Σ = W Wᵀ + σ² I, and its quadratic form divides the correction term by σ⁴ where the identity gives σ² ([gauss_flows#138](https://github.com/jejjohnson/gauss_flows/issues/138)). `GaussianMixture` hand-writes a Cholesky log-density for its full-covariance mode. `info_theory.py` computes `gaussian_entropy` and `gaussian_kl_divergence` with dense `jnp.linalg.slogdet`. gaussx v0.8.4 has `gaussian_log_prob`, `gaussian_entropy`, `gaussian_kl`, `sample_mvn`, `low_rank_plus_diag` and `woodbury_solve` on lineax operators, with structural dispatch.

**gauss_flows uses gaussx only behind a guard, so its gaussx tests are skipped in CI.** `transform_filter.py` and `conjugate_filter.py` import gaussx through `_require_gaussx`, and `tests/test_flows_conjugate_filter.py` skips itself when gaussx is not importable, which it never is in CI because nothing declares it. geostack's dependency check allows this as the one entry in `UNDECLARED_OK` (`scripts/dependency_graph.py`): "gaussx is not on PyPI, and gauss_flows' [interp] extra (interpax) caps lineax below what gaussx needs". gauss_flows replaced interpax with functax on main and has no extras left, so the reason is gone.

**The two now resolve together.** In a scratch copy of gauss_flows's `pyproject.toml` on 1 Dec 2026, adding `gaussx @ git+…@v0.8.4` (with functax moved to v0.0.10) resolved in one pass: jax 0.12.1, lineax 0.1.1, matfree 0.6.3, numpyro 0.22.0, flowjax 19.2.1. gaussx's floors are jax 0.10, equinox 0.13.8 and lineax 0.1.1. The tests were not run.

**The Kalman flow's example points at a class gaussx no longer has.** The `normalizing_kalman_filter` docstring builds its base from `gaussx.LGSSM`, and its error message names `gaussx.LGSSMFactory`. Both moved to pyrox-gauss with the other NumPyro distributions in gaussx#846, and pyrox-gauss is in GeoML tier 2, above gauss_flows, so gauss_flows cannot point at it. gauss_flows does not run doctests in CI (`addopts` has no `--doctest-modules`), so nothing caught it.

## User stories

> As a user of gauss_flows's low-rank base, I want its log-density to come from the same code as gaussx's, so that it is correct and gets gaussx's solver choices.

> As a maintainer of gauss_flows, I want the filter tests that need gaussx to run in CI, so that a change to either library that breaks them is seen.

> As a user of the normalizing Kalman filter, I want its documented example to run with gauss_flows and gaussx alone, so that I do not need a library above gauss_flows to try it.

## Background maths

### Symbols

The event is x ∈ ℝᴰ, with mean μ ∈ ℝᴰ and covariance Σ ∈ ℝ^(D×D).
For the probabilistic-PCA base, the loading is W ∈ ℝ^(D×K) with K ≤ D, and σ² > 0 is the isotropic noise variance.
For a diagonal Gaussian, the scale is γ ∈ ℝᴰ with γ = σ_+(r) for a raw value r and a positive map σ_+ (exp in gauss_flows today).
For the state-space base, y_1:T are observations with y_t ∈ ℝᴹ, and the state follows a linear-Gaussian model with transition A, observation matrix H, and noise covariances Q and R.

### Which form goes where

A diagonal Gaussian whose scale comes from a positive map is an affine flow of a standard normal, x = μ + γ ⊙ ε with ε ~ 𝒩(0, I), and its density is the change-of-variables formula:

```math
\log p(x) = \sum_{i=1}^{D} \left[ \log \mathcal{N}\!\left(\frac{x_i - \mu_i}{\gamma_i};\, 0, 1\right) - \log \sigma_+(r_i) \right].
```

Its log-determinant is Σ log σ_+(r), which is computed from the raw value r and stays finite.
Routing it through a covariance operator diag(γ²) would recompute log det from γ², which underflows to −∞ once γ² falls below float32's smallest normal number (about 1.2 × 10⁻³⁸, so γ below about 10⁻¹⁹).
So `ConditionalDiagGaussian`, `ClassCondDiagGaussian` and the diagonal mode of `GaussianMixture` keep this form; the [shared-conditioning page](./shared_conditioning.md) gives them one implementation through geonnax.

Every other covariance goes to gaussx.
For the probabilistic-PCA base [1],

```math
\Sigma = W W^\top + \sigma^2 I, \qquad \log p(x) = \log \mathcal{N}(x;\, \mu, \Sigma),
```

which gaussx evaluates through `low_rank_plus_diag` and `gaussian_log_prob`.
By the Woodbury identity and the matrix-determinant lemma, with the K × K capacitance M = σ² I + Wᵀ W,

```math
\Sigma^{-1} = \sigma^{-2} \left( I - W M^{-1} W^\top \right), \qquad \log \det \Sigma = (D - K) \log \sigma^2 + \log \det M,
```

so the cost is O(DK² + K³) instead of O(D³).
The correction term carries σ⁻², not σ⁻⁴; the σ⁻⁴ in today's code is the bug in [gauss_flows#138](https://github.com/jejjohnson/gauss_flows/issues/138).

A full-covariance mixture component with mean μ_k and Cholesky factor L_k uses the same function on the operator L_k L_kᵀ, and the mixture is

```math
\log p(x) = \operatorname{logsumexp}_k \left[ \log w_k + \log \mathcal{N}(x;\, \mu_k, L_k L_k^\top) \right],
```

where the weights w_k sum to one; the log-sum-exp stays in gauss_flows.

The entropy and the KL divergence of Gaussians use `gaussian_entropy` and `gaussian_kl`.
Total correlation and mutual information stay in gauss_flows, written as differences of gaussx entropies: for a covariance Σ with diagonal entries Σ_ii, the total correlation is Σᵢ H(𝒩(0, Σ_ii)) − H(𝒩(0, Σ)), and for a split into blocks x and y the mutual information is H_x + H_y − H_xy.

The linear-Gaussian state-space base has the density p(y_1:T) of the model

```math
s_t = A\, s_{t-1} + q_t, \quad q_t \sim \mathcal{N}(0, Q); \qquad y_t = H\, s_t + v_t, \quad v_t \sim \mathcal{N}(0, R),
```

with s_0 ~ 𝒩(m_0, P_0).
`gaussx.kalman_filter` returns a `FilterState` whose `log_likelihood` is log p(y_1:T), and it takes a mask of shape (T,) or (T, M) for missing observations.

## Background numerics

**Precision.** gaussx factors a dense PSD covariance once and reads the quadratic form and the log-determinant from the factor; for a `LowRankUpdate` it uses the Woodbury structure (to be confirmed by gate G-G5). Its tests run in float64; gauss_flows's run in float32, so the gates below use float32 tolerances.

**`jit`, `grad` and `vmap`.** The gaussx functions act on one event and are batched with `jax.vmap`, as flowjax distributions are. Solver strategies are static configuration.

**Cost.** gaussx's structural dispatch should make `GaussianPCA`'s log-density cost what the hand-written Woodbury costs (unverified; gate G-G5). `kalman_filter` is a sequential scan over T steps of O(N³ + M³), the same as a hand-written filter; gaussx also has `parallel_kalman_filter` for long series.

## What it builds on

| Need | Upstream name | State on main |
| --- | --- | --- |
| Gaussian log-density on an operator | `gaussx.gaussian_log_prob` | today (gaussx v0.8.4) |
| Entropy and KL divergence | `gaussx.gaussian_entropy`, `gaussx.gaussian_kl` | today (gaussx v0.8.4) |
| Samples from a structured covariance | `gaussx.sample_mvn` | today (gaussx v0.8.4) |
| Low-rank plus diagonal covariance | `gaussx.low_rank_plus_diag` | today (gaussx v0.8.4) |
| Kalman log-likelihood with a mask | `gaussx.kalman_filter` | today (gaussx v0.8.4) |
| Ensemble analysis, nonlinear filter | `gaussx.enkf_analysis`, `gaussx.nonlinear_kalman_filter` | today, guarded import (gaussx v0.8.4) |
| Distribution shells | `flowjax.distributions.AbstractDistribution` | today (flowjax) |

Nothing is missing upstream, and gaussx does not change.
gaussx has no distribution objects any more: they moved to pyrox-gauss (gaussx#846), which gauss_flows may not import. The shells therefore stay in gauss_flows, and only the maths moves.

## Ownership

1. **gaussx** owns Gaussian densities, entropies, divergences, samples and Kalman recursions on lineax operators. It does not change here.
2. **gauss_flows** owns the flowjax distribution shells that call gaussx, the diagonal change-of-variables densities, the mixture's log-sum-exp, total correlation and mutual information, and the Kalman flow's composition. It imports gaussx at module level and re-exports none of its names.
3. **geostack** removes the `("gauss-flows", "gaussx")` entry from `UNDECLARED_OK`, so gaussx becomes an ordinary declared edge; gaussx is in Numerics, below GeoML, so the edge already points down.

## API proposal

The public names and constructors of `GaussianPCA`, `GaussianMixture`, `ClassCondDiagGaussian`, `ConditionalDiagGaussian` and the `info_theory` functions do not change; only their bodies do.

```python
class GaussianPCA(AbstractDistribution):
    def _covariance(self) -> gx.LowRankUpdate:
        """Σ = W Wᵀ + σ² I as gaussx.low_rank_plus_diag(σ² 1, W)."""

    def _log_prob(self, x, condition=None):
        """gaussx.gaussian_log_prob(self.loc, self._covariance(), x)."""

    def _sample(self, key, condition=None):
        """loc + W z + σ ε, unchanged: O(DK) without forming Σ."""
```

`GaussianMixture`'s full-covariance mode builds each component's covariance as an operator from its Cholesky factor and calls `gaussian_log_prob`; its diagonal mode does not change.
`info_theory.gaussian_entropy` and `gaussian_kl_divergence` wrap their dense array arguments as PSD-tagged lineax operators and call gaussx.

A new distribution gives `normalizing_kalman_filter` a base gauss_flows owns:

```python
class LinearGaussianSSM(AbstractDistribution):
    """p(y_1:T) of a linear-Gaussian state-space model; event shape (T, M)."""

    transition: Float[Array, "N N"]
    obs_model: Float[Array, "M N"]
    process_noise: Float[Array, "N N"]
    obs_noise: Float[Array, "M M"]
    init_mean: Float[Array, " N"]
    init_cov: Float[Array, "N N"]
    shape: tuple[int, int]
    cond_shape: tuple[int, int] | None

    def _log_prob(self, y, condition=None):
        """gaussx.kalman_filter(..., y, ..., mask=condition).log_likelihood."""

    def _sample(self, key, condition=None):
        """Ancestral sampling of s_1:T then y_1:T by jax.lax.scan."""
```

With `masked=True` at construction, `cond_shape` is (T, M) and the condition is the boolean observation mask, which is the contract `normalizing_kalman_filter` already uses to recognise a masked base.

## API usage examples

The running example is a 50-dimensional vector of standardised retrieval residuals whose correlations are close to rank 5, and a 4-channel time series of 8 steps for the Kalman flow.
The markers name the issues under Follow-up issues.

```python
import gaussx as gx
import jax.numpy as jnp
import jax.random as jr
import gauss_flows as gf

# Shapes: D = 50 event dims; K = 5 PCA rank; T = 8 steps; M = 4 channels

# today (gauss_flows)
# x ~ 𝒩(μ, W Wᵀ + σ² I)
# event (D,)
pca_base = gf.GaussianPCA(jr.key(0), event_shape=(50,), latent_dim=5)

# proposed (G2)
# log 𝒩(x; μ, W Wᵀ + σ² I) through gx.low_rank_plus_diag and gx.gaussian_log_prob
# (D,) → ()
log_density = pca_base.log_prob(jnp.zeros(50))

# proposed (G4)
# s_t = A s_{t−1} + q_t,  y_t = H s_t + v_t
# event (T, M)
ssm = gf.LinearGaussianSSM(
    transition=0.9 * jnp.eye(4), obs_model=jnp.eye(4),
    process_noise=0.1 * jnp.eye(4), obs_noise=0.1 * jnp.eye(4),
    init_mean=jnp.zeros(4), init_cov=jnp.eye(4), n_steps=8,
)

# today (gauss_flows)
# the warp lifted over the T steps of the base
# event (T, M)
nkf = gf.normalizing_kalman_filter(ssm, warp)
```

`warp` is any `(M,)` bijection, as in the function's own docstring.

## Gates

| Gate | Passes when |
| --- | --- |
| G-G1 PCA | equals the dense density to 1e-5 |
| G-G2 mixture | equals dense components to 1e-5 |
| G-G3 info theory | equals closed forms to 1e-5 |
| G-G4 Kalman | doctest runs; log-likelihood matches gaussx |
| G-G5 cost | PCA log-density within 1.5× of today |
| G-G6 skips | no gaussx test skips in CI |
| G-G7 environment | gauss_flows suite passes on the new lock |

**G-G1 PCA.** For D = 50, K = 5 and σ² ∈ {0.1, 1, 10}, `GaussianPCA.log_prob` equals `jax.scipy.stats.multivariate_normal.logpdf` with the dense W Wᵀ + σ² I to 1e-5 relative in float32. Today it fails for σ² ≠ 1 ([gauss_flows#138](https://github.com/jejjohnson/gauss_flows/issues/138)).

**G-G2 mixture.** The full-covariance mixture equals a log-sum-exp of dense per-component `multivariate_normal.logpdf` to 1e-5, for 3 components in 6 dimensions.

**G-G3 info theory.** `gaussian_entropy`, `gaussian_kl_divergence`, `gaussian_total_correlation` and `gaussian_mutual_information` equal their closed forms on dense matrices to 1e-5, on random SPD matrices with condition numbers up to 10³.

**G-G4 Kalman.** The `normalizing_kalman_filter` example runs as a doctest with `LinearGaussianSSM`, and with an identity warp its `log_prob` equals `gaussx.kalman_filter(...).log_likelihood` to 1e-5, masked and unmasked.

**G-G5 cost.** At D = 1000 and K = 10, the jitted `GaussianPCA.log_prob` takes at most 1.5 times the time of today's hand-written version, measured after warm-up (the 1.5 is an estimate of what structural dispatch should cost).

**G-G6 skips.** CI reports zero skipped tests in `tests/test_flows_conjugate_filter.py`, and `_require_gaussx` is gone.

**G-G7 environment.** gauss_flows's full test suite passes after declaring gaussx and moving to its floors (jax 0.10 or newer, equinox 0.13.8, lineax 0.1.1).

## Risks

- **The dependency bump breaks gauss_flows.** jax 0.12 may break its numpyro, flowjax or diffrax use. Fallback: pin jax to gaussx's floor, 0.10.
- **gaussx is slower on a structure it does not recognise.** Fallback: pass gaussx an explicit solver for that operator, or keep the hand-written path behind gate G-G5 and file the dispatch gap in gaussx.
- **gaussx changes its API under gauss_flows.** gaussx releases often (v0.8.4 on 28 Nov 2026). Mitigation: gauss_flows pins a gaussx tag, as it pins functax, and moves it deliberately with geostack's pin.
- **The skipped tests fail once they run.** They have not run in CI since the guard went in. Fallback: fix them in the dependency issue, which is where they start running.

## Follow-up issues

Each issue is written to be self-contained when filed. The epic lives in gauss_flows, where all but one issue's code changes.

| ID | Repo | Title |
| --- | --- | --- |
| E | gauss_flows | `[EPIC] gauss_flows takes its Gaussian maths from gaussx` |
| S2 | geostack | `chore(stack): drop gauss_flows's undeclared-gaussx exception` |
| G1 | gauss_flows | `deps: declare gaussx as a base dependency and move to its jax and lineax floors` |
| G2 | gauss_flows | `distributions: GaussianPCA and the full-covariance mixture on gaussx` |
| G3 | gauss_flows | `info_theory: Gaussian entropy and KL divergence from gaussx` |
| G4 | gauss_flows | `flows: a LinearGaussianSSM base on gaussx for the normalizing Kalman filter` |

**Order.** G1 goes first: it declares gaussx, removes `_require_gaussx`, turns the skipped tests on and regenerates the dependency guard. S2 lands with it, since geostack's check and gauss_flows's guard carry the same list. G2, G3 and G4 need only G1 and run in parallel.

```mermaid
flowchart TD
  G1["G1 declare gaussx"] --> G2["G2 PCA, mixture"]
  G1 --> G3["G3 info theory"]
  G1 --> G4["G4 Kalman base"]
  S2["S2 drop exception"] --- G1
```

**Existing issues.** G2 closes [gauss_flows#138](https://github.com/jejjohnson/gauss_flows/issues/138).

**With the companion page.** Both pages bump gauss_flows's environment. Whichever dependency issue lands first (G1 here, F1 there) takes the jax, equinox and functax bump, and the other only adds its library.

## Open questions

1. **GG-O1. Should `info_theory` take lineax operators as well as arrays?** Recommended: yes, as an additional input type, so a structured covariance stays structured. Alternative: arrays only, as today, wrapped inside.
2. **GG-O2. Should `LinearGaussianSSM` take time-varying matrices?** Recommended: yes, since `gaussx.kalman_filter` already accepts a leading T axis on every matrix. Alternative: time-invariant only, as the old `gaussx.LGSSM` example used.

## References

1. Tipping, M. E. and Bishop, C. M. (1999). Probabilistic principal component analysis. *Journal of the Royal Statistical Society B*, 61(3), 611–622.
2. de Bézenac, E., Rangapuram, S. S., Benidis, K., Bohlke-Schneider, M., Kurle, R., Stella, L., Hasson, H., Gallinari, P. and Januschowski, T. (2020). Normalizing Kalman filters for multivariate time series analysis. *NeurIPS*.
