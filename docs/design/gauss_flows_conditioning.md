---
title: "Shared conditioning: positive maps and conditioners in geonnax, used by gauss_flows"
subtitle: "Design · geonnax, gauss_flows, pyrox-nn and the dependency graph"
short_title: gauss_flows conditioning
description: "gauss_flows and geonnax each implement conditioning (FiLM, hypernetworks, location and scale heads) and initialise it differently, and positive maps such as softplus are written inline across the stack. This page settles the conditioners' maths and initialisation; the gauss_flows layout page puts them in gauss-flows-maps, a Core package that geonnax and gauss-flows-models both import. Surveyed on origin/main on 1 December 2026."
date: 2026-12-01
keywords:
  - conditioning
  - FiLM
  - hypernetworks
  - initialisation
  - positive maps
  - normalizing flows
  - geonnax
  - gauss_flows
numbering:
  heading_1: true
  heading_2: true
  figure: true
  table: true
  code: true
---

1 Dec 2026 · draft for review

- **Status:** open questions decided 1 Dec 2026; package ownership updated by [gauss_flows layout](./gauss_flows_layout.md) (decided 1 Dec 2026)

> **Updated 1 Dec 2026.** The [gauss_flows layout](./gauss_flows_layout.md) page moves the conditioners, their initialisation rules and the positive maps into `gauss-flows-maps`, a Core package of gauss_flows. geonnax keeps `ConditionedINR` and `HyperSIREN` and imports the conditioners from it; gauss_flows no longer imports geonnax, so the tier move S1 is dropped. The maths, gates and APIs below stand; where the page says geonnax or argminax owns a conditioner or a map, read `gauss-flows-maps`.
- **Repositories:** geonnax (positive maps and conditioners), gauss_flows (flowjax adapters), geostack (dependency tiers), pyrox-nn (consumer)
- **Companion page:** [gauss_flows Gaussians](./gauss_flows_gaussians.md), which moves gauss_flows's Gaussian densities onto gaussx and does not depend on this page. See also [gauss_flows monotone maps](./gauss_flows_monotone_maps.md), which puts the inverses and splines of gauss_flows's elementwise bijections in functax, and [gauss_flows reparametrisation](./gauss_flows_reparametrisation.md), which owns the positive maps this page's scales use.
- **Related:** [geostack#252](https://github.com/jejjohnson/geostack/issues/252) (geocore workspace), [geostack#253](https://github.com/jejjohnson/geostack/issues/253) (geo-inference workspace), [geonnax#191](https://github.com/jejjohnson/geonnax/issues/191) (house style for `conditioning`), [gauss_flows#31](https://github.com/jejjohnson/gauss_flows/issues/31) (hypernetwork flow regressor), [gauss_flows#125](https://github.com/jejjohnson/gauss_flows/issues/125) (transforms and initialisation epic)

## Decision

Decided (1 Dec 2026, [gauss_flows layout](./gauss_flows_layout.md)): `gauss-flows-maps` owns the conditioning primitives and the positive maps their scales use; geonnax and `gauss-flows-models` both import them, and neither imports the other.
The conditioning primitives are the conditioner contract, one identity-at-init rule, and a variance-matched initialisation for hypernetworks.
gauss_flows keeps only the adapters that turn a conditioner into a flowjax bijection or distribution, plus the pieces specific to flows: time gates, GIN's centring and `pack_time_control`.

What does not change: the public class names of geonnax and gauss_flows, the `proj` and `generator` fields that pyrox-nn swaps, and gauss_flows's flowjax-facing API (`cond_shape`, `transform_and_log_det`, `inverse_and_log_det`, `log_prob`, `sample`).

Alternative: keep the two repositories apart, and share a written convention plus copied tests.
It avoids the tier change, but copies drift, which is how gauss_flows came to hold five conditioning heads with five initialisations.

The page has two parts:

| Part | Owner | What it settles |
| --- | --- | --- |
| A. Positive maps | `gauss-flows-maps` ([gauss_flows reparametrisation](./gauss_flows_reparametrisation.md)) | one family of maps for every consumer |
| B. Conditioning | `gauss-flows-maps` | identity at init, hypernetwork scale |

## Motivation

**The first draft hit the tier rule.** gauss_flows and geonnax share GeoML tier 0, so neither may import the other, and the first draft moved gauss_flows up a tier to import geonnax's conditioners. The [gauss_flows layout](./gauss_flows_layout.md) page removes the need: the conditioners move into `gauss-flows-maps` in Core, which both import, and both stay at tier 0.

**Positive maps are written inline across the stack.** `softplus` appears 52 times in gauss_flows's source on main (`actnorm`, `gdn`, `mixture_cdf`, `deepsigmoid`, `planar`, `circular_spline`, `init/rbig`), 17 times in geonnax, 17 in pyrox and 2 in kernellib. Each call site re-derives the inverse it needs for an initial value (`_inv_softplus` in gauss_flows's `gdn.py`) or the log it needs for a Jacobian. The [gauss_flows reparametrisation page](./gauss_flows_reparametrisation.md) collects these, with argminax's `Reparametrised` and sesmax's `positive` and `interval`, into one argminax contract.

**The same conditioning head is written six times, and each starts in a different place.**

| Module | Repo | At initialisation |
| --- | --- | --- |
| `AffineModulation` | geonnax | identity only when c = 0 |
| `AffineModulation`, softplus | geonnax | γ = log 2, not 1 |
| `ConcatConditioner` | geonnax | random projection |
| `HyperSIREN` | geonnax | weights at init_scale/√K of Sitzmann's |
| `Conditioner` | gauss_flows | default MLP, not identity |
| `ConditionalDiagGaussian` | gauss_flows | base is not 𝒩(0, I) |
| flowjax couplings | gauss_flows | default MLP, not identity |
| `ContinuousAffineCoupling` | gauss_flows | readout × 0.01 |
| `GINCoupling` | gauss_flows | default MLP, not identity |

**`AffineModulation` is the identity only at a zero condition.** Its `init` zeroes the generator's bias but not its weight. For one random condition c ~ 𝒩(0, I) with K = 4 and C = 8, I measured max |y − h| = 0.62 at initialisation. With `gamma_activation="softplus"` and a zero bias, γ = softplus(0) = log 2 ≈ 0.693 even at c = 0.

**`ConcatConditioner` scrambles the network it is inserted into.** `ConditionedINR` in feature mode places it after every layer of a SIREN, and its default `eqx.nn.Linear` initialisation replaces each activation with a random projection.

**`HyperSIREN` starts its generated SIREN far below Sitzmann's initialisation.** Its docstring says the generated weights match the half-width of `siren_W_limit`. Averaged over 256 codes c ~ 𝒩(0, I), the ratio of the generated weights' standard deviation to the SIREN's own is 0.050, 0.025 and 0.0124 for K = 4, 16 and 64, which is init_scale/√K with init_scale = 0.1. The per-layer scale divides by √K on top of the 1/√K already in `eqx.nn.Linear`'s initialisation.

**gauss_flows's conditional layers do not start at their unconditional selves.** `Conditioner`, `ConditionalDiagGaussian` and `GINCoupling` build a default `eqx.nn.MLP`, and so does flowjax's `Coupling`. flowjax already encodes a coupling's transformer as an offset from its initial transformer ("calling the constructor at the zero vector will return the initial pytree", `flowjax.utils.get_ravelled_pytree_constructor`, flowjax 19.1.1), so a zero readout would give the initial transformer, but nothing zeroes it.

## User stories

> As a flow author in gauss_flows, I want a conditional layer that equals its unconditional layer at initialisation, so that training starts from the unconditional flow and the step-0 likelihood is the base model's.

> As anyone writing a positive scale in a conditioner, I want the map, its inverse and its logarithms from the same argminax object every other repository uses, so that I do not re-derive a stable `log softplus` or an inverse softplus.

> As a neural-field author in geonnax, I want a hypernetwork whose generated SIREN starts at Sitzmann's initialisation for any code dimension, so that the field trains as a plain SIREN does.

> As the maintainer of pyrox-nn, I want the `proj` and `generator` fields unchanged, so that the Bayesian conditioners keep sampling their weights.

## Background maths

### Symbols

The condition is c ∈ ℝᴷ, a context vector such as the output of `GeoContextEncoder`.
This page writes the condition as c, because z is the latent variable in gauss_flows; geonnax's code calls it `z` today.
The activation being conditioned is h ∈ ℝᶜ: a hidden layer of a field, or the transformed half of a flow's state.
An optional trunk φ maps the condition to an embedding e = φ(c) ∈ ℝᴱ; without a trunk, e = c and E = K.
The readout, which geonnax calls the generator, is the affine map g(e) = W e + b, with W ∈ ℝ^(2C×E) and b ∈ ℝ^(2C).
A raw (unconstrained) value is r ∈ ℝ, and a positive map σ sends it to γ = σ(r) > 0.

### A. Positive maps

The scales use argminax's elementwise reparametrisations; the [gauss_flows reparametrisation page](./gauss_flows_reparametrisation.md) gives their maths, stable forms and gates.
This page needs two things from a map σ: the log-value log σ(r), which is the log-Jacobian of a scale, and the identity value r₀ = σ⁻¹(1), at which the scale is exactly one.
FiLM's shorthands map onto argminax's objects:

| Shorthand | argminax map | r₀ |
| --- | --- | --- |
| `"exp"` | `Reparametrised("exp")` | 0 |
| `"softplus"` | `Reparametrised("softplus")` | log(e − 1) ≈ 0.5413 |
| `"one_plus_tanh"` | `Reparametrised("sigmoid", lower=0, upper=2)` | 0 |
| bounded log-scale | `Composed(exp, sigmoid on (−B, B))` | 0 |

1 + tanh r equals 2σ(2r), so `"one_plus_tanh"` becomes the sigmoid map on (0, 2) with r unscaled; the two agree at r = 0 and differ by a factor of 2 inside σ elsewhere, which changes trained FiLM layers (no deprecation window). The bounded log-scale keeps |log γ| ≤ B, the soft clamp of many affine coupling flows.

### B. Affine modulation

The readout's output is split into a raw location r_β ∈ ℝᶜ and a raw scale r_γ ∈ ℝᶜ, and a positive map σ from part A turns r_γ into the scale:

```math
\begin{bmatrix} r_\beta \\ r_\gamma \end{bmatrix} = W \varphi(c) + b \text{ and } \beta = r_\beta \text{ and } \gamma = \sigma(r_\gamma) \text{ and } y = \gamma \odot h + \beta.
```

Because the map is elementwise in h, its log-Jacobian is the sum of the log-values from part A:

```math
\log \left| \det \frac{\partial y}{\partial h} \right| = \sum_{i=1}^{C} \log \sigma\left(r_{\gamma,i}\right).
```

The same map is a conditional diagonal Gaussian when h is standard normal noise ε ~ 𝒩(0, I): the sample is x = β(c) + γ(c) ⊙ ε, and by change of variables

```math
\log p(x \mid c) = \sum_{i=1}^{C} \left[ \log \mathcal{N}\left(\frac{x_i - \beta_i(c)}{\gamma_i(c)}; 0, 1\right) - \log \sigma\left(r_{\gamma,i}\right) \right].
```

So `ConditionalDiagGaussian` and `Conditioner` in gauss_flows are both affine modulation; they differ only in what h is.
The companion page explains why diagonal Gaussians with a known log-scale keep this form rather than going through gaussx.

### B. Identity at initialisation

Setting the readout's weight to zero and its bias to (0, r₀) makes the modulation the identity for every condition.
With W = 0 the readout no longer depends on e, so r_β = 0 and r_γ = r₀; then β = 0 and γ = σ(r₀) = 1, and y = h for every pair (h, c).
This is the adaLN-Zero rule of DiT [1].

The readout still learns from the first step.
For a loss L, the readout weight's gradient is ∂L/∂W = (∂L/∂g) eᵀ, which is not zero.
The trunk's gradient ∂L/∂e = Wᵀ (∂L/∂g) is zero at step 0 and becomes non-zero once W moves.
A readout scale ε > 0 keeps the default weight multiplied by ε instead of zeroing it; the trunk then has a gradient at step 0, and the modulation is the identity only to O(ε). Today's `ContinuousAffineCoupling` uses ε = 0.01 this way.

For concatenation, y = A h + B c + b with A ∈ ℝ^(C×C) and B ∈ ℝ^(C×K), the identity initialisation is A = I, B = 0 and b = 0.

### B. Hypernetworks

A hypernetwork generates a target layer's parameters from the embedding.
`HyperLinear` generates θ = (vec W_t, b_t) = G e with a generator G ∈ ℝ^((C_out C_in + C_out)×E), and applies y = W_t x + b_t.

If the entries of G are independent with mean zero and variance v_G, and the embedding's entries have second moment m₂ = E[e_k²] independently of G, then each generated weight has variance

```math
\mathrm{Var}\left[(W_t)_{ij}\right] = E v_G m_2 .
```

To start the generated layer at a target initialisation with variance v* (for example a SIREN layer's U(−a, a), with v* = a²/3), the generator's variance is set to

```math
v_G = \frac{s^2 v^\star}{E m_2},
```

where s is an overall `init_scale`; with s = 1 the generated layer starts exactly at the target's variance.
This is the idea of hyperfan initialisation [2]: choose the generator's variance from the variance the generated weights need, not from the generator's own fan-in.
The second moment m₂ is the one quantity a constructor cannot know, so it is an argument with a default of 1, which holds for a standardised condition or an embedding that ends in a layer norm.

Today's `HyperSIREN` draws G from `eqx.nn.Linear`'s U(−1/√E, 1/√E) and multiplies it by 0.1 a/√E, which gives a generated standard deviation of 0.1 a √m₂/(√3 √E), or init_scale/√E of the target. This matches the measurement in the motivation.

## Background numerics

**Precision.** All map and modulation code runs in the dtype of its input. argminax's stable forms keep log-values finite in float32 for |r| ≤ 100 (gate R-G1 on the gauss_flows reparametrisation page).

**`jit`, `grad` and `vmap`.** Every primitive acts on one example, as the rest of geonnax does, and is batched with `jax.vmap`. The map, its bound and the trunk's shape are static fields, so changing them recompiles and nothing branches on traced values.

**Cost.** Affine modulation costs one readout of 2C·E multiply-adds per call, plus the trunk. A hypernetwork's generator has (C_out C_in + C_out)·E entries: for a 256-wide SIREN and E = 64 that is 4.2 million per layer. Low-rank or chunked generators are out of scope.

## What it builds on

| Need | Upstream name | State on main |
| --- | --- | --- |
| Readout and trunk | `eqx.nn.Linear`, `eqx.nn.MLP` | today (equinox) |
| Location and scale split | `einx.id` | today (einx) |
| SIREN target variance | `geonnax.fields.siren_W_limit` | today (geonnax) |
| Zero readout gives the initial transformer | `flowjax.utils.get_ravelled_pytree_constructor` | today (flowjax) |
| Context vectors | `geonnax.encoders.GeoContextEncoder` | today (geonnax) |
| Positive maps with inverse and log-value | `argminax.reparam.Reparametrised` (today `argminax.solve`) | today, log-value proposed ([gauss_flows reparametrisation](./gauss_flows_reparametrisation.md), R1) |
| Bayesian conditioners | `pyrox_nn` `BayesianAffineModulation` and friends | today (pyrox-nn) |

Nothing is missing upstream.
The little that stays in gauss_flows is the flowjax adapters, the time gates `TimeFourier`, `TimeTanh` and `TimeIdentity` (whose g(0) = 0 rule belongs to continuous-time flows), GIN's centring of the log-scales and `pack_time_control`.

**Why the positive maps are in argminax.** argminax's `Reparametrised` already has the forward map, its inverse, its derivative and a Laplace push-forward, and sesmax and gauss_flows need the same objects for unconditional parameters; the [gauss_flows reparametrisation page](./gauss_flows_reparametrisation.md) argues the move. functax is not a home: it is built around expansions f̂(x) = Σⱼ cⱼ φⱼ(x), and a scalar map is neither a basis nor an operation on one.

## Ownership

1. **`gauss-flows-maps`** (Core, tier 1) owns the conditioner contract `(h, c) → y`, `ConcatConditioner`, `AffineModulation`, `HyperLinear`, `zero_readout`, the identity-at-init rule, the hypernetwork calibration, the positive maps, the time gates and `pack_time_control`. It imports nothing from geonnax, argminax or `gauss-flows-models`.
2. **geonnax** keeps the ③ models built from conditioners, `ConditionedINR`, `GeneratedSiren` and `HyperSIREN` (which needs `siren_W_limit`), and the context encoders. It imports the conditioners from `gauss-flows-maps`, and wraps none of its own fields in paramax.
3. **`gauss-flows-models`** (GeoML, tier 0) owns the conditional flows and distributions built from the maps package's conditioners. It imports neither geonnax nor argminax.
4. **pyrox-nn** keeps its Bayesian conditioners, with priors on the readout (`proj`, `generator`) only; the fields keep their names and only its import path changes, to `gauss-flows-maps`. It pins geonnax v0.0.11 and imports the private `_GAMMA_ACTIVATIONS` and `GammaActivation` from `geonnax.conditioning`, which geonnax main no longer re-exports ([geonnax#176](https://github.com/jejjohnson/geonnax/issues/176)), so its next bump moves to the maps package's public names.
5. **geostack** registers `gauss-flows-maps` in Core tier 1 through per-package layers ([gauss_flows layout](./gauss_flows_layout.md), L1); gauss_flows and geonnax stay at GeoML tier 0.

## API proposal

### A. Positive maps

No new names here: the maps are `argminax.reparam.Reparametrised` and `Composed`, with the log-value and log-derivative that the [gauss_flows reparametrisation page](./gauss_flows_reparametrisation.md) adds (R1).

### B. geonnax.conditioning

`AffineModulation` keeps its `generator: eqx.nn.Linear` field and its `gamma_activation` argument, which now takes an argminax map as well as the existing strings. It gains an optional trunk, a public `modulation` method for flow adapters, and a `log_det` for every positive map.

```python
class AffineModulation(AbstractConditioner):
    generator: eqx.nn.Linear
    trunk: eqx.nn.MLP | None = None
    # an argminax.reparam.AbstractReparametrisation, or "identity"
    gamma_activation: AbstractReparametrisation | Literal["identity"] = eqx.field(
        static=True, default=Reparametrised("sigmoid", lower=0.0, upper=2.0)
    )

    @classmethod
    def init(cls, num_features, cond_dim, *, key,
             gamma_activation="one_plus_tanh", trunk_width=None, trunk_depth=0,
             trunk_activation=jax.nn.relu, readout_scale=0.0):
        """The readout starts at W = readout_scale · W_default and b = (0, r₀)."""

    def modulation(self, c):
        """Return (γ, log γ, β) for one condition."""

    def log_det(self, c):
        """Return Σ log γ for every positive map."""


def zero_readout(net: eqx.nn.Linear | eqx.nn.MLP, *, bias: Array | float = 0.0,
                 scale: float = 0.0) -> eqx.nn.Linear | eqx.nn.MLP:
    """Multiply the last layer's weight by `scale` and set its bias to `bias`."""
```

The strings `"exp"`, `"softplus"` and `"one_plus_tanh"` stay as shorthands for the three argminax maps in the table of part A, and `"identity"` stays for modulation without a log-Jacobian.
`ConcatConditioner.init` gains `init: Literal["identity", "default"] = "identity"`, which sets `proj.weight = [I | 0]` and `proj.bias = 0`.
`HyperLinear.init` gains `target_std`, defaulting to `eqx.nn.Linear`'s own initial standard deviation 1/√(3 C_in), and `cond_second_moment = 1.0`; its `init_scale` becomes the s of the calibration, and `HyperSIREN` passes `target_std = a/√3` per layer.

### gauss_flows adapters

`Conditioner`, `ConditionalDiagGaussian`, `ContinuousAffineCoupling` and `GINCoupling` each hold a `modulation: geonnax.conditioning.AffineModulation` in place of their own network. The couplings built on flowjax's `Coupling` call `zero_readout` on its `conditioner` field after construction. Their constructors take `cond_dim`, `nn_width`, `nn_depth`, `activation`, `readout_scale` and `scale_map`, or a pre-built `modulation`; the pre-built `context_net` and `param_net` arguments go, with no deprecation window.

The positive parameters in `actnorm`, `gdn`, `mixture_cdf`, `planar`, `circular_spline` and `init/rbig` are stored with `Reparametrised(...).parameter(value)`; `deepsigmoid` and `GaussianMixture` move in the gauss_flows reparametrisation page's R3.

## API usage examples

The running example is a conditional density p(y | c) for an 8-dimensional vector y, conditioned on where and when it was observed and on the wind there.
The context c is the 7-vector from `GeoContextEncoder`: three spherical coordinates, two cyclic day-of-year features and a 2-vector of wind.
The markers name the issues under Follow-up issues: `proposed (B2)` is issue B2, and `R1` is on the gauss_flows reparametrisation page.

```python
import jax.numpy as jnp
import jax.random as jr
import gauss_flows as gf
from geonnax.conditioning import AffineModulation
from geonnax.encoders import GeoContextEncoder
from argminax.reparam import Composed, Reparametrised

# Shapes: D = 8 event dims; K = 7 context features; C = 16 features

# today (geonnax)
# c = [s(λ, φ), cos(2π d/P), sin(2π d/P), wind]
# → (K,)
context = GeoContextEncoder()(lat=45.0, lon=10.0, day_of_year=200.0,
                              extra={"wind": jnp.array([3.0, -1.0])})

# proposed (R1, the new module path)
# r = σ⁻¹(0.1) = log(e^0.1 − 1), a raw value whose softplus is 0.1
# → ()
raw_init = Reparametrised("softplus").inverse(jnp.asarray(0.1))

# proposed (R1)
# a log-scale bounded by 3: γ = exp(−3 + 6 σ(r)) = exp(3 tanh(r/2))
bounded = Composed(outer=Reparametrised("exp"),
                   inner=Reparametrised("sigmoid", lower=-3.0, upper=3.0))

# proposed (B2)
# [r_β; r_γ] = W φ(c) + b, with W = 0 and b = (0, r₀) at init
film = AffineModulation.init(16, 7, key=jr.key(3), gamma_activation=bounded,
                             trunk_width=64, trunk_depth=2)

# proposed (B2)
# γ = exp(3 tanh(r_γ/2)), log γ = 3 tanh(r_γ/2)
# → (C,), (C,), (C,)
gamma, log_gamma, beta = film.modulation(context)

# proposed (F2)
# x = β(c) + γ(c) ⊙ ε; equals 𝒩(0, I) for every c at init
# event (D,)
base = gf.ConditionalDiagGaussian(jr.key(0), event_shape=(8,), cond_dim=7)

# proposed (F2)
# y = γ(c) ⊙ R x + β(c), log|det| = log|det R| + Σ log γ(c)
# (D,) → (D,)
rotation = gf.Conditioner(jr.key(2), inner=gf.OrthogonalRotation(shape=(8,)),
                          cond_dim=7)
```

## Gates

| Gate | Passes when |
| --- | --- |
| B-G1 identity | max abs(F(h, c) − h) = 0 at init |
| B-G2 hypernetwork | generated std / target std = s ± 5% |
| B-G3 round trip | inverse ∘ forward = id to 1e-5 |
| E-G1 environment | gauss_flows suite passes on the new lock |
| E-G2 consumers | pyrox-nn conditioning tests pass |
| E-G3 notebook | notebook 08 NLL within 2% of main |

The maps' own gate is R-G1 on the [gauss_flows reparametrisation page](./gauss_flows_reparametrisation.md).

**B-G1 identity.** For 64 random pairs (h, c) with c ~ 𝒩(0, 4I), in float32, every conditioner with `readout_scale=0` returns h exactly, for every positive map. In gauss_flows, every conditional bijection's output and log-Jacobian at init equal those of its unconditional inner bijection to 1e-6, and `ConditionalDiagGaussian.log_prob` equals the standard normal's to 1e-6.

**B-G2 hypernetwork.** Averaged over 256 codes c ~ 𝒩(0, I), the ratio of the generated weights' standard deviation to the target's is within 5% of `init_scale`, for K ∈ {4, 16, 64} and every layer of a depth-4, width-64 `HyperSIREN`. Today the ratio is 0.1/√K.

**B-G3 round trip.** For each gauss_flows conditional bijection, after 10 random gradient steps, the inverse of the forward map returns x to 1e-5, and the two log-Jacobians sum to zero to 1e-5.

**E-G1 environment.** gauss_flows's full test suite passes after the workspace split (the gauss_flows layout page's L2) and the move to its dependencies' floors. A scratch resolution on 1 Dec 2026 moved jax from 0.9.2 to 0.12.1, flowjax from 19.1.0 to 19.2.1 and functax from v0.0.6 to v0.0.10; the tests were not run.

**E-G2 consumers.** pyrox-nn's conditioning tests pass against the geonnax release that carries part B.

**E-G3 notebook.** `docs/notebooks/08_conditional_flow_three_ways.ipynb` reruns end to end, and each of its three models reaches a test negative log-likelihood within 2% of main's, or better (2% is an estimate of run-to-run noise, to be replaced by the measured spread).

## Risks

- **A zero readout slows the trunk's first step.** The trunk has no gradient at step 0. Fallback: `readout_scale=1e-2` for flows, which is what `ContinuousAffineCoupling` uses today.
- **The dependency bump breaks gauss_flows.** jax 0.12 may break its flowjax or diffrax use. Fallback: pin jax to 0.10, the floor of geonnax and gaussx.
- **The functax pins must move together.** geonnax and gauss_flows pin functax by git tag, and two tags cannot resolve together. Fallback: both move to the newest functax tag in the same week, with geostack's pin.
- **pyrox-nn breaks on its next bump.** It imports two private names that geonnax main no longer re-exports. Fallback: B5 moves pyrox-nn to the maps package's public names and runs its conditioning tests before the release is announced.
- **The conditioning files follow a guarded style.** [geonnax#191](https://github.com/jejjohnson/geonnax/issues/191) restyled `_conditioners.py` and `_inr.py` (merged 1 Dec 2026), and geonnax's `tests/test_code_style.py` now checks them. Mitigation: each geonnax issue runs that test.
- **geonnax gains a dependency.** geonnax imports `gauss-flows-maps`, which brings flowjax (with optax, lineax, paramax and tqdm) and optimistix. B4 adds it and regenerates geonnax's dependency guard, which was generated before the Core layer and names neither functax nor the new package.
- **Trained results change.** New initialisations change what notebooks and users get. There is no deprecation window; the changelogs say what moved, and E-G3 checks the notebook that exercises it.

## Follow-up issues

Filed on 1 Dec 2026: the draft IDs below map to issue numbers in the [Filed issues](./gauss_flows_layout.md#filed-issues) table of the gauss_flows layout page.

Each issue is written to be self-contained when filed. The issues follow the repositories of the [gauss_flows layout](./gauss_flows_layout.md); the gauss_flows layout page's L2 (the workspace) comes first.

| ID | Repo | Title |
| --- | --- | --- |
| E | geostack | `[EPIC] shared conditioning: conditioners in gauss-flows-maps, used by geonnax and gauss-flows-models` |
| B1 | gauss_flows (maps) | `fix(maps): conditioners start as the identity for every condition` |
| B2 | gauss_flows (maps) | `feat(maps): AffineModulation takes a positive map, a trunk and a public modulation` |
| B3 | gauss_flows (maps) | `fix(maps): HyperLinear starts at the target layer's initial variance` |
| B4 | geonnax | `refactor!: conditioners come from gauss-flows-maps; HyperSIREN passes its SIREN target variance` (the gauss_flows layout page's L7) |
| B5 | pyrox | `refactor(pyrox-nn): Bayesian conditioners wrap gauss-flows-maps's conditioners` |
| F2 | gauss_flows (models) | `transforms: conditional layers wrap the maps package's modulation and start as the identity` |
| F3 | gauss_flows (maps) | `feat(maps): positive parameters and elementwise bijections use the reparametrisation maps` |
| F4 | gauss_flows (models) | `docs: conditioning in gauss_flows; rerun notebook 08` |

The first draft's S1 (gauss_flows above geonnax) and F1 (gauss_flows depends on geonnax) are dropped: neither library imports the other. B1 to B3 move the work of the first draft's geonnax issues into the maps package, where the conditioners now live.

**Order.** The layout page's L2 goes first. B1 and B3 follow L5 (which moves the conditioners in); B2 needs B1 and the gauss_flows layout page's L4 (the maps). B4 and B5 follow B1 to B3. F2 and F3 follow B2; F4 comes last.

```mermaid
flowchart TD
  L2["L2 workspace"] --> L5["L5 conditioners move in"]
  L5 --> B1["B1 identity"]
  L5 --> B3["B3 hypernetwork"]
  L4["L4 reparam maps"] --> B2["B2 modulation"]
  B1 --> B2
  B1 --> B4["B4 geonnax"]
  B2 --> B4
  B3 --> B4
  B2 --> B5["B5 pyrox-nn"]
  B2 --> F2["F2 conditional layers"]
  B2 --> F3["F3 positive parameters"]
  F2 --> F4["F4 docs, notebook"]
  F3 --> F4
```

**Existing issues.** [gauss_flows#31](https://github.com/jejjohnson/gauss_flows/issues/31) (a hypernetwork that outputs flow parameters) can use the calibrated `HyperLinear` once B3 lands. [geonnax#138](https://github.com/jejjohnson/geonnax/issues/138) (latent tables and shift modulation) should follow the identity rule of B1.

## Open questions

All four were decided on 1 Dec 2026, as recommended, and the page follows them.

1. **GC-O1. Should `HyperSIREN`'s default `init_scale` become 1?** Decided: yes, so the generated SIREN starts at Sitzmann's initialisation as its docstring says.
2. **GC-O2. Should flows default to an exact zero readout or to 1e-2?** Decided: an exact zero, so B-G1 holds exactly; 1e-2 stays available as `readout_scale`.
3. **GC-O3. Should geonnax rename the condition argument from `z` to `c`?** Decided: yes. With the conditioners in `gauss-flows-maps`, the rename lands there (B2) and in geonnax's `ConditionedINR` and `HyperSIREN` (B4), as positional-only parameters.
4. **GC-O4. Should gauss_flows's elementwise bijections (exp, softplus, tanh) come from the maps package's reparametrisation maps or from flowjax's?** Decided: the maps package's, so the log-derivative is defined once for scales, parameters and bijections (F3).

## References

1. Peebles, W. and Xie, S. (2023). Scalable diffusion models with transformers. *ICCV*. arXiv:2212.09748.
2. Chang, O., Flokas, L. and Lipson, H. (2020). Principled weight initialization for hypernetworks. *ICLR*.
3. Perez, E., Strub, F., de Vries, H., Dumoulin, V. and Courville, A. (2018). FiLM: visual reasoning with a general conditioning layer. *AAAI*. arXiv:1709.07871.
4. Sitzmann, V., Martel, J. N. P., Bergman, A. W., Lindell, D. B. and Wetzstein, G. (2020). Implicit neural representations with periodic activation functions. *NeurIPS*. arXiv:2006.09661.
