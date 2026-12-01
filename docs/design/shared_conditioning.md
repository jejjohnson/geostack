---
title: "Shared conditioning: positive maps and conditioners in geonnax, used by gauss_flows"
subtitle: "Design · geonnax, gauss_flows, pyrox-nn and the dependency graph"
short_title: Shared conditioning
description: "gauss_flows and geonnax each implement conditioning (FiLM, hypernetworks, location and scale heads) and initialise it differently, and positive maps such as softplus are written inline across the stack. This page puts positive maps and conditioners in geonnax, fixes how they start training, and moves gauss_flows to GeoML tier 1 so that its conditional layers become thin flowjax adapters over them. Surveyed on origin/main on 1 December 2026."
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

- **Status:** proposed
- **Repositories:** geonnax (positive maps and conditioners), gauss_flows (flowjax adapters), geostack (dependency tiers), pyrox-nn (consumer)
- **Companion page:** [Gaussian maths in gauss_flows](./gauss_flows_gaussians.md), which moves gauss_flows's Gaussian densities onto gaussx and does not depend on this page. See also [Monotone maps](./monotone_maps.md), which puts the inverses and splines of gauss_flows's elementwise bijections in functax.
- **Related:** [geostack#252](https://github.com/jejjohnson/geostack/issues/252) (geocore workspace), [geostack#253](https://github.com/jejjohnson/geostack/issues/253) (geo-inference workspace), [geonnax#191](https://github.com/jejjohnson/geonnax/issues/191) (house style for `conditioning`), [gauss_flows#31](https://github.com/jejjohnson/gauss_flows/issues/31) (hypernetwork flow regressor), [gauss_flows#125](https://github.com/jejjohnson/gauss_flows/issues/125) (transforms and initialisation epic)

## Decision

Recommended: geonnax owns the positive maps, as activations in `geonnax.layers`, and the conditioning primitives built on them; gauss_flows moves from GeoML tier 0 to tier 1 so that it can import them.
The conditioning primitives are the conditioner contract, one identity-at-init rule, and a variance-matched initialisation for hypernetworks.
gauss_flows keeps only the adapters that turn a conditioner into a flowjax bijection or distribution, plus the pieces specific to flows: time gates, GIN's centring and `pack_time_control`.

What does not change: the public class names of geonnax and gauss_flows, the `proj` and `generator` fields that pyrox-nn swaps, and gauss_flows's flowjax-facing API (`cond_shape`, `transform_and_log_det`, `inverse_and_log_det`, `log_prob`, `sample`).

Alternative: keep the two repositories apart, and share a written convention plus copied tests.
It avoids the tier change, but copies drift, which is how gauss_flows came to hold five conditioning heads with five initialisations.

The page has two parts:

| Part | Owner | What it settles |
| --- | --- | --- |
| A. Positive maps | geonnax.layers | one object per map, four closed forms |
| B. Conditioning | geonnax.conditioning | identity at init, hypernetwork scale |

## Motivation

**The tier rule is the only thing in the way.** gauss_flows and geonnax share GeoML tier 0, so `tests/test_dependency_rules.py` in gauss_flows lists geonnax as forbidden. The tier was a grouping ("layers and flows"), not a judgement: the only repository that depends on gauss_flows is pyrox-gp in tier 2, and geonnax imports nothing from flows. The layer-map designs agree with the direction: [geostack#252](https://github.com/jejjohnson/geostack/issues/252) puts geonnax in geocore and [geostack#253](https://github.com/jejjohnson/geostack/issues/253) puts gauss_flows in geo-inference above it.

**Positive maps are written inline across the stack.** `softplus` appears 52 times in gauss_flows's source on main (`actnorm`, `gdn`, `mixture_cdf`, `deepsigmoid`, `planar`, `circular_spline`, `init/rbig`), 17 times in geonnax, 17 in pyrox and 2 in kernellib. Each call site re-derives the inverse it needs for an initial value (`_inv_softplus` in gauss_flows's `gdn.py`) or the log it needs for a Jacobian.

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

> As anyone writing a positive parameter (a scale, a lengthscale, a derivative of a monotone spline), I want one object that gives the map, its inverse and its logarithms, so that I do not re-derive a stable `log softplus` or an inverse softplus for the initial value.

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

A positive map is a smooth, strictly increasing, elementwise function σ: ℝ → (γ_min, γ_max) with γ_min ≥ 0.
Four closed forms make it useful everywhere it appears:

1. the value γ = σ(r);
2. the inverse r = σ⁻¹(γ), for initialising a parameter at a chosen value;
3. the log-value log σ(r), the log-Jacobian when γ scales something else;
4. the log-derivative log σ′(r), the log-Jacobian when σ is applied to the data itself as an elementwise bijection.

| Map | σ(r) | σ⁻¹(γ) | log σ(r) | log σ′(r) |
| --- | --- | --- | --- | --- |
| `Exp` | eʳ | log γ | r | r |
| `Softplus` | log(1 + eʳ) | log(e^γ − 1) | log softplus(r) | −softplus(−r) |
| `OnePlusTanh` | 1 + tanh r | atanh(γ − 1) | log 2 − softplus(−2r) | log 4 − 2r − 2 softplus(−2r) |
| `BoundedExp(B)` | exp(B tanh(r/B)) | B atanh(log γ / B) | B tanh(r/B) | B tanh(r/B) + log(1 − tanh²(r/B)) |

**Stable forms.** `OnePlusTanh` uses 1 + tanh r = 2/(1 + e⁻²ʳ), so its log-value is log 2 − softplus(−2r), which is finite for every r. `Softplus` evaluates its log-value as r when r < −15, where softplus(r) underflows in float32 and the two agree to about 2 × 10⁻⁷ relative (estimate: the gap is eʳ/2). Its inverse is evaluated as γ + log(−expm1(−γ)), which stays finite for large γ.

**`BoundedExp`.** This is the soft clamp of many affine coupling flows: |log γ| ≤ B, so one layer never scales by more than eᴮ. The bound is a static field with a default of 3 (a choice, checked by gate A-G1).

**The identity value.** Each map has a raw value r₀ = σ⁻¹(1) at which the scale is exactly one: 0 for `Exp`, `OnePlusTanh` and `BoundedExp`, and log(e − 1) ≈ 0.5413 for `Softplus`.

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

**Precision.** All map and modulation code runs in the dtype of its input. The stable forms in part A keep log-values and log-derivatives finite in float32 for |r| ≤ 100 (gate A-G1).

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
| Bayesian conditioners | `pyrox_nn` `BayesianAffineModulation` and friends | today (pyrox-nn) |

Nothing is missing upstream.
The little that stays in gauss_flows is the flowjax adapters, the time gates `TimeFourier`, `TimeTanh` and `TimeIdentity` (whose g(0) = 0 rule belongs to continuous-time flows), GIN's centring of the log-scales and `pack_time_control`.

**Why the positive maps are not in functax.** functax is built around one object, an expansion f̂(x) = Σⱼ cⱼ φⱼ(x), and five operations on it (interpolate, differentiate, integrate, project, transform). A scalar positive map is neither a basis nor an operation on one. The only reason to go lower than geonnax would be gaussx, which sits in Numerics below GeoML and has 3 inline `softplus` uses; that does not justify a home in pipekit-array, which takes helpers only.

## Ownership

1. **geonnax** owns the positive maps in `geonnax.layers`, the conditioner contract `(h, c) → y`, the identity-at-init rule and its helper, the hypernetwork calibration, and the context encoders. It never imports gauss_flows, flowjax or NumPyro.
2. **gauss_flows** owns the flowjax adapters: conditional bijections and distributions that wrap geonnax's modulation, and the elementwise bijections built on geonnax's maps. It also owns the time gates, GIN's centring and `pack_time_control`. It imports `geonnax.layers`, `geonnax.conditioning` and `geonnax.encoders`, and re-exports none of their names.
3. **pyrox-nn** keeps its Bayesian conditioners, with priors on the readout (`proj`, `generator`) only. A new trunk adds parameters without priors, which matches its stated rule. It pins geonnax v0.0.11 and imports the private `_GAMMA_ACTIVATIONS` and `GammaActivation` from `geonnax.conditioning`; geonnax main stopped re-exporting both when its code moved under `_src` ([geonnax#176](https://github.com/jejjohnson/geonnax/issues/176)), so its next bump breaks whatever this page decides. Part A gives it a public name to import instead.
4. **geostack** records gauss_flows in GeoML tier 1, beside kernellib, optax_bayes and xtremax.

## API proposal

### A. geonnax.layers: positive maps

```python
class AbstractPositiveMap(eqx.Module):
    """σ: ℝ → (γ_min, γ_max), strictly increasing, with four closed forms."""

    def __call__(self, raw: Float[Array, "*shape"]) -> Float[Array, "*shape"]: ...
    def inverse(self, value: Float[Array, "*shape"]) -> Float[Array, "*shape"]: ...
    def log_value(self, raw: Float[Array, "*shape"]) -> Float[Array, "*shape"]: ...
    def log_derivative(self, raw: Float[Array, "*shape"]) -> Float[Array, "*shape"]: ...
    def identity_raw(self) -> float:
        """r₀ = σ⁻¹(1)."""


class Exp(AbstractPositiveMap): ...
class Softplus(AbstractPositiveMap): ...
class OnePlusTanh(AbstractPositiveMap): ...


class BoundedExp(AbstractPositiveMap):
    bound: float = eqx.field(static=True, default=3.0)
```

They are modules with no array leaves, so they sit wherever an activation callable does (`eqx.nn.MLP(activation=Softplus())` works) and compare by value as static configuration.

### B. geonnax.conditioning

`AffineModulation` keeps its `generator: eqx.nn.Linear` field and its `gamma_activation` argument, which now takes a positive map as well as the existing strings. It gains an optional trunk, a public `modulation` method for flow adapters, and a `log_det` for every positive map.

```python
class AffineModulation(AbstractConditioner):
    generator: eqx.nn.Linear
    trunk: eqx.nn.MLP | None = None
    gamma_activation: AbstractPositiveMap | Literal["identity"] = eqx.field(
        static=True, default=OnePlusTanh()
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

The strings `"exp"`, `"softplus"` and `"one_plus_tanh"` stay as shorthands for the three maps, and `"identity"` stays for modulation without a log-Jacobian.
`ConcatConditioner.init` gains `init: Literal["identity", "default"] = "identity"`, which sets `proj.weight = [I | 0]` and `proj.bias = 0`.
`HyperLinear.init` gains `target_std`, defaulting to `eqx.nn.Linear`'s own initial standard deviation 1/√(3 C_in), and `cond_second_moment = 1.0`; its `init_scale` becomes the s of the calibration, and `HyperSIREN` passes `target_std = a/√3` per layer.

### gauss_flows adapters

`Conditioner`, `ConditionalDiagGaussian`, `ContinuousAffineCoupling` and `GINCoupling` each hold a `modulation: geonnax.conditioning.AffineModulation` in place of their own network. The couplings built on flowjax's `Coupling` call `zero_readout` on its `conditioner` field after construction. Their constructors take `cond_dim`, `nn_width`, `nn_depth`, `activation`, `readout_scale` and `scale_map`, or a pre-built `modulation`; the pre-built `context_net` and `param_net` arguments go, with no deprecation window.

The positive parameters in `actnorm`, `gdn`, `mixture_cdf`, `deepsigmoid`, `planar`, `circular_spline` and `init/rbig` take their map and its inverse from part A.

## API usage examples

The running example is a conditional density p(y | c) for an 8-dimensional vector y, conditioned on where and when it was observed and on the wind there.
The context c is the 7-vector from `GeoContextEncoder`: three spherical coordinates, two cyclic day-of-year features and a 2-vector of wind.
The markers name the issues under Follow-up issues: `proposed (A1)` is issue A1.

```python
import jax.numpy as jnp
import jax.random as jr
import gauss_flows as gf
from geonnax.conditioning import AffineModulation
from geonnax.encoders import GeoContextEncoder
from geonnax.layers import BoundedExp, Softplus

# Shapes: D = 8 event dims; K = 7 context features; C = 16 features

# today (geonnax)
# c = [s(λ, φ), cos(2π d/P), sin(2π d/P), wind]
# → (K,)
context = GeoContextEncoder()(lat=45.0, lon=10.0, day_of_year=200.0,
                              extra={"wind": jnp.array([3.0, -1.0])})

# proposed (A1)
# r = σ⁻¹(0.1) = log(e^0.1 − 1), a raw value whose softplus is 0.1
# → ()
raw_init = Softplus().inverse(jnp.asarray(0.1))

# proposed (B2)
# [r_β; r_γ] = W φ(c) + b, with W = 0 and b = (0, r₀) at init
film = AffineModulation.init(16, 7, key=jr.key(3), gamma_activation=BoundedExp(),
                             trunk_width=64, trunk_depth=2)

# proposed (B2)
# γ = exp(B tanh(r_γ/B)), log γ = B tanh(r_γ/B)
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
| A-G1 maps | four closed forms match autodiff and float64 to 1e-5 |
| B-G1 identity | max abs(F(h, c) − h) = 0 at init |
| B-G2 hypernetwork | generated std / target std = s ± 5% |
| B-G3 round trip | inverse ∘ forward = id to 1e-5 |
| E-G1 environment | gauss_flows suite passes on the new lock |
| E-G2 consumers | pyrox-nn conditioning tests pass |
| E-G3 notebook | notebook 08 NLL within 2% of main |

**A-G1 maps.** For each map, on a grid of raw values over [−30, 30] in float32: `inverse(σ(r))` returns r to 1e-5 relative where σ′(r) > 10⁻³, `log_value` matches the log of the float64 value to 1e-5, and `log_derivative` matches the log of `jax.grad` of the float64 map to 1e-5. All four are finite at r = ±100.

**B-G1 identity.** For 64 random pairs (h, c) with c ~ 𝒩(0, 4I), in float32, every conditioner with `readout_scale=0` returns h exactly, for every positive map. In gauss_flows, every conditional bijection's output and log-Jacobian at init equal those of its unconditional inner bijection to 1e-6, and `ConditionalDiagGaussian.log_prob` equals the standard normal's to 1e-6.

**B-G2 hypernetwork.** Averaged over 256 codes c ~ 𝒩(0, I), the ratio of the generated weights' standard deviation to the target's is within 5% of `init_scale`, for K ∈ {4, 16, 64} and every layer of a depth-4, width-64 `HyperSIREN`. Today the ratio is 0.1/√K.

**B-G3 round trip.** For each gauss_flows conditional bijection, after 10 random gradient steps, the inverse of the forward map returns x to 1e-5, and the two log-Jacobians sum to zero to 1e-5.

**E-G1 environment.** gauss_flows's full test suite passes after adding geonnax and moving to its floors. A scratch resolution on 1 Dec 2026 moved jax from 0.9.2 to 0.12.1, numpyro from 0.20.0 to 0.22.0, flowjax from 19.1.0 to 19.2.1 and functax from v0.0.6 to v0.0.10; the tests were not run. If the companion page's dependency issue lands first, this one only adds geonnax.

**E-G2 consumers.** pyrox-nn's conditioning tests pass against the geonnax release that carries parts A and B.

**E-G3 notebook.** `docs/notebooks/08_conditional_flow_three_ways.ipynb` reruns end to end, and each of its three models reaches a test negative log-likelihood within 2% of main's, or better (2% is an estimate of run-to-run noise, to be replaced by the measured spread).

## Risks

- **A zero readout slows the trunk's first step.** The trunk has no gradient at step 0. Fallback: `readout_scale=1e-2` for flows, which is what `ContinuousAffineCoupling` uses today.
- **The dependency bump breaks gauss_flows.** jax 0.12 may break its numpyro, flowjax or diffrax use. Fallback: pin jax to geonnax's floor, 0.10.
- **The functax pins must move together.** geonnax and gauss_flows pin functax by git tag, and two tags cannot resolve together. Fallback: both move to the newest functax tag in the same week, with geostack's pin.
- **pyrox-nn breaks on its next bump.** It imports two private names that geonnax main no longer re-exports. Fallback: issue B4 opens the pyrox-nn change and runs its conditioning tests before the release is announced.
- **The conditioning files follow a guarded style.** [geonnax#191](https://github.com/jejjohnson/geonnax/issues/191) restyled `_conditioners.py` and `_inr.py` (merged 1 Dec 2026), and geonnax's `tests/test_code_style.py` now checks them. Mitigation: each geonnax issue runs that test.
- **Trained results change.** New initialisations change what notebooks and users get. There is no deprecation window; the changelogs say what moved, and E-G3 checks the notebook that exercises it.

## Follow-up issues

Each issue is written to be self-contained when filed. The epic lives in geostack, because the work spans four repositories.

| ID | Repo | Title |
| --- | --- | --- |
| E | geostack | `[EPIC] shared conditioning: positive maps and conditioners in geonnax, used by gauss_flows` |
| S1 | geostack | `chore(stack): put gauss_flows in GeoML tier 1 so that it may import geonnax` |
| A1 | geonnax | `feat(layers): positive maps with their inverse, log-value and log-derivative` |
| B1 | geonnax | `fix(conditioning): conditioners start as the identity for every condition` |
| B2 | geonnax | `feat(conditioning): AffineModulation takes a positive map, a trunk and a public modulation` |
| B3 | geonnax | `fix(conditioning): HyperLinear and HyperSIREN start at the target layer's initial variance` |
| B4 | geonnax | `chore(release): release geonnax with positive maps and conditioning, and move pyrox-nn onto it` |
| F1 | gauss_flows | `deps: depend on geonnax and move to its jax, equinox and functax floors` |
| F2 | gauss_flows | `transforms: conditional layers wrap geonnax's modulation and start as the identity` |
| F3 | gauss_flows | `transforms: positive parameters and elementwise bijections use geonnax's maps` |
| F4 | gauss_flows | `docs: conditioning in gauss_flows builds on geonnax; rerun notebook 08` |

**Order.** S1 goes first. A1, B1 and B3 start in parallel ([geonnax#191](https://github.com/jejjohnson/geonnax/issues/191), the restyle of the same files, merged on 1 Dec 2026); B2 needs A1 and B1. B4 releases A1 to B3. F1 needs only S1, so the environment risk shows early; it pins geonnax's current tag. F2 and F3 need F1 and B4. F4 comes last.

```mermaid
flowchart TD
  S1["S1 tiers"] --> F1["F1 deps"]
  A1["A1 positive maps"]
  B1["B1 identity"]
  B3["B3 hypernetwork"]
  A1 --> B2["B2 modulation"]
  B1 --> B2
  B2 --> B4["B4 release"]
  B3 --> B4
  F1 --> F2["F2 conditional layers"]
  B4 --> F2
  F1 --> F3["F3 positive parameters"]
  B4 --> F3
  F2 --> F4["F4 docs, notebook"]
  F3 --> F4
```

**Existing issues.** [gauss_flows#31](https://github.com/jejjohnson/gauss_flows/issues/31) (a hypernetwork that outputs flow parameters) can use the calibrated `HyperLinear` once B3 lands. [geonnax#138](https://github.com/jejjohnson/geonnax/issues/138) (latent tables and shift modulation) should follow the identity rule of B1.

## Open questions

1. **SC-O1. Should `HyperSIREN`'s default `init_scale` become 1?** Recommended: yes, so the generated SIREN starts at Sitzmann's initialisation as its docstring says. Alternative: keep 0.1 and state that the field starts at a tenth of Sitzmann's amplitude.
2. **SC-O2. Should flows default to an exact zero readout or to 1e-2?** Recommended: exact zero, because B-G1 then holds exactly. Alternative: 1e-2, if the trunk's slow start shows up in E-G3.
3. **SC-O3. Should geonnax rename the condition argument from `z` to `c`?** Recommended: yes, as positional-only parameters, so no caller breaks and the docs stop colliding with the flows' latent z.
4. **SC-O4. Should gauss_flows's elementwise bijections (exp, softplus, tanh) come from geonnax's maps or from flowjax's?** Recommended: geonnax's maps through one gauss_flows adapter, because the log-derivative is then defined once for activations and bijections. Alternative: keep flowjax's `Exp`, `SoftPlus` and `Tanh` and use geonnax's maps only for positive parameters.

## References

1. Peebles, W. and Xie, S. (2023). Scalable diffusion models with transformers. *ICCV*. arXiv:2212.09748.
2. Chang, O., Flokas, L. and Lipson, H. (2020). Principled weight initialization for hypernetworks. *ICLR*.
3. Perez, E., Strub, F., de Vries, H., Dumoulin, V. and Courville, A. (2018). FiLM: visual reasoning with a general conditioning layer. *AAAI*. arXiv:1709.07871.
4. Sitzmann, V., Martel, J. N. P., Bergman, A. W., Lindell, D. B. and Wetzstein, G. (2020). Implicit neural representations with periodic activation functions. *NeurIPS*. arXiv:2006.09661.
