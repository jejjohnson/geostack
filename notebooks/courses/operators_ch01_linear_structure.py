# ---
# jupyter:
#   jupytext:
#     text_representation:
#       extension: .py
#       format_name: percent
#       format_version: '1.3'
#       jupytext_version: 1.16.0
#   kernelspec:
#     display_name: Python 3
#     language: python
#     name: python3
# ---

# %% [markdown]
# # Operators · 1 · Linear structure, run
#
# Regenerates every number and figure in
# `docs/courses/course_operators_ch1.md`: the matched filter written as a
# whitened projection, on a synthetic hyperspectral scene with a methane plume.
#
# 1. the scene: a background of mixed surfaces, a Gaussian plume, Beer–Lambert
#    absorption and noise;
# 2. the filter as linear structure: the covariance as an operator, one solve,
#    one contraction, checked against radtrax;
# 3. the three properties the chapter teaches, checked in numbers: the adjoint,
#    the projection, and a solve against an explicit inverse;
# 4. the cost of the two ways to apply the filter;
# 5. what the name hides: background statistics taken from the pixels that
#    hold the plume.
#
# **The methane spectrum is synthetic.** It is the 2.3 μm band of the spectrum
# the radtrax notebooks share (`notebooks/geomodels/synthetic_ch4.py`): Lorentz
# lines drawn at random, scaled here to a band-averaged cross-section of
# 5 m²/kg, a modelling choice that puts the filter's noise near 100 ppm m.
# Shapes, ratios and the direction of every bias carry over to a real
# spectrum; the magnitudes are those of this one.
#
# Pinned revisions: radtrax 0.2.1 at `f460144` (the matched filter and its
# background estimators), lineax 0.1.1, JAX 0.11.0. It needs NumPy, JAX, einx, lineax,
# radtrax and matplotlib, and runs in under a minute on a laptop CPU.

# %%
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
matplotlib.rcParams["svg.hashsalt"] = "operators_ch01"  # stable SVG ids across reruns
import einx  # noqa: E402
import jax  # noqa: E402

jax.config.update("jax_enable_x64", True)
import jax.numpy as jnp  # noqa: E402
import lineax as lx  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from radtrax.retrieval.matched_filter import background, core  # noqa: E402

root = Path.cwd()
while not (root / "myst.yml").exists() and root != root.parent:
    root = root.parent
sys.path.insert(0, str(root / "notebooks" / "geomodels"))
from synthetic_ch4 import WL, lines, lorentz_sum  # noqa: E402

SEED = 0
FIG = root / "docs/images/operators_ch01_linear_structure"
FIG.mkdir(parents=True, exist_ok=True)
results: dict[str, float] = {}

# %% [markdown]
# ## 1 · The scene
#
# Shapes: H × W = 120 × 120 pixels, N_y = 14,400; N_b = 85 bands from 2,100 to
# 2,450 nm.
#
# A pixel's radiance is L = ρ(λ) E · exp(−s(λ) α) + ε, where ρ is the surface
# reflectance, E a flat illumination, α the methane column enhancement in
# ppm m, s the unit absorption per ppm m, and ε white noise at a
# signal-to-noise ratio of 300.

# %%
HEIGHT, WIDTH, BANDS = 120, 120, 85
PIXEL_SIZE = 30.0  # m
SNR = 300.0
BAND_CROSS_SECTION = 5.0  # m² kg⁻¹
AIR_MASS = 2.0  # two-way path at nadir, 1/cos θ_s + 1/cos θ_v with both angles 0
# kg m⁻² of methane per ppm m at 1013.25 hPa and 288.15 K:
# 1e-6 · p / (R T) · M = 1e-6 · 42.29 mol m⁻³ · 0.01604 kg mol⁻¹
MASS_PER_PPM_M = 1.0e-6 * 101325.0 / (8.314462 * 288.15) * 0.01604

rng = np.random.default_rng(SEED)

# σ(λ): 3,000 Lorentz lines in the 2.3 μm band, scaled so that its mean over
# 2,165 to 2,420 nm is BAND_CROSS_SECTION (a modelling choice)        (G,)
cross_section = lorentz_sum(*lines(rng, 3000, 2165.0, 2420.0, 2310.0, 70.0))
in_band = (WL >= 2165.0) & (WL <= 2420.0)
cross_section *= BAND_CROSS_SECTION / cross_section[in_band].mean()

# band centres and Gaussian responses, full width at half maximum 8 nm (B,), (B, G)
centres = np.linspace(2100.0, 2450.0, BANDS)
sigma_band = 8.0 / 2.3548
grid = (WL >= 2080.0) & (WL <= 2470.0)
response = np.exp(-0.5 * ((WL[grid][None, :] - centres[:, None]) / sigma_band) ** 2)
response /= response.sum(axis=1, keepdims=True)

# s_b = m · k · ⟨σ⟩_b   [(ppm m)⁻¹] = [–] [kg m⁻² (ppm m)⁻¹] [m² kg⁻¹]   (B,)
unit_absorption = AIR_MASS * MASS_PER_PPM_M * response @ cross_section[grid]

# three surfaces with smooth reflectance, mixed by weights that vary slowly
# across the scene                                                  (3, B), (H, W, 3)
u = (centres - centres.mean()) / (centres.max() - centres.min())
endmembers = np.stack([0.30 + 0.10 * u, 0.22 - 0.08 * u + 0.10 * u**2, 0.15 + 0.05 * np.sin(6 * u)])
yy, xx = np.mgrid[0:HEIGHT, 0:WIDTH]
raw = np.stack([
    1.0 + np.sin(xx / 23.0) * np.cos(yy / 31.0),
    1.0 + np.cos(xx / 17.0 + 1.0),
    1.0 + np.sin(yy / 19.0 + 2.0),
], axis=-1)
weights = raw / raw.sum(axis=-1, keepdims=True)
brightness = 1.0 + 0.05 * rng.standard_normal((HEIGHT, WIDTH, 1))
surface = brightness * einx.dot("h w k, k b -> h w b", weights, endmembers)


def gaussian_plume(rate_kg_per_h: float, wind: float = 3.0) -> np.ndarray:
    """Column enhancement of a steady Gaussian plume, in ppm m.        (H, W)

    Ω(x, y) = Q / (√(2π) σ_y(x) U) · exp(−y² / 2 σ_y²), σ_y = 6 + 0.12 x metres,
    for x > 0 downwind of a source at pixel (60, 20); zero upwind.
    """
    downwind = (xx - 20) * PIXEL_SIZE
    crosswind = (yy - 60) * PIXEL_SIZE
    spread = 6.0 + 0.12 * np.clip(downwind, 0.0, None)
    rate = rate_kg_per_h / 3600.0
    column_mass = rate / (np.sqrt(2 * np.pi) * spread * wind) * np.exp(-0.5 * (crosswind / spread) ** 2)
    return np.where(downwind > 0, column_mass, 0.0) / MASS_PER_PPM_M


def observe(
    enhancement: np.ndarray, rng: np.random.Generator, ground: np.ndarray | None = None
) -> np.ndarray:
    """L = ρ E exp(−s α) + ε, with ε white at the scene's signal-to-noise ratio.   (H, W, B)"""
    ground = surface if ground is None else ground
    clean = ground * np.exp(-einx.multiply("h w, b -> h w b", enhancement, unit_absorption))
    return clean + clean.mean() / SNR * rng.standard_normal(clean.shape)


truth = gaussian_plume(500.0)
cube = observe(truth, rng)
results["peak_enhancement_ppm_m"] = float(truth.max())
results["plume_pixels_fraction"] = float((truth > 50.0).mean())
results["unit_absorption_max_per_ppm_m"] = float(unit_absorption.max())
print(f"peak enhancement {truth.max():.0f} ppm m; {100 * (truth > 50).mean():.1f} % of pixels above 50 ppm m")

# %% [markdown]
# ## 2 · The filter as linear structure
#
# μ and Σ are the background mean and covariance of the spectra; t = −μ ⊙ s is
# the target, the change in radiance per ppm m; w = Σ⁻¹ t the whitened target;
# α̂ = wᵀ(y − μ) / wᵀ t the retrieved enhancement.
#
# The background is taken from the pixels with no plume here (an oracle mask);
# section 5 drops that.

# %%
clear = truth < 1.0

# today (radtrax)
# μ = (1/N) Σ_i y_i over the clear pixels
# (N_clear, B) → (B,)
background_mean = background.estimate_mean(cube[clear][None, :, :])
# today (radtrax)
# Σ = (1/(N−1)) Σ_i (y_i − μ)(y_i − μ)ᵀ, as a lineax operator
# (N_clear, B) → (B, B) operator
covariance_op = background.estimate_cov_empirical(cube[clear][None, :, :], background_mean)
covariance = np.asarray(covariance_op.as_matrix())

# t = −μ ⊙ s   [radiance (ppm m)⁻¹]
# (B,) → (B,)
target = -np.asarray(background_mean) * unit_absorption

# today (lineax)
# Σ as an operator with a solve, never an explicit inverse
# (B, B) operator
background_op = lx.MatrixLinearOperator(jnp.asarray(covariance), lx.positive_semidefinite_tag)
# today (lineax)
# w = Σ⁻¹ t
# (B,) → (B,)
whitened = lx.linear_solve(background_op, jnp.asarray(target), solver=lx.Cholesky()).value
# r = y − μ
# (H, W, B) → (H, W, B)
anomaly = jnp.asarray(cube) - background_mean
# α̂ = wᵀ r / wᵀ t   [ppm m]
# (H, W, B) → (H, W)
normalisation = jnp.dot(whitened, jnp.asarray(target))
enhancement = einx.dot("h w b, b -> h w", anomaly, whitened) / normalisation

# today (radtrax)
# the same filter by the linked code
# (H, W, B) → (H, W)
enhancement_radtrax = core.apply_image(cube, background_mean, covariance_op, target)
results["max_abs_difference_from_radtrax_ppm_m"] = float(jnp.abs(enhancement - enhancement_radtrax).max())

# σ_α = 1 / √(tᵀ Σ⁻¹ t): the noise of the score   [ppm m]
# On the pixels Σ was estimated from, the spread of the score equals this exactly
# (it is the same sum), so the check is made on a second scene with no plume
# and fresh noise.
predicted_noise = float(1.0 / jnp.sqrt(normalisation))
empty_scene = observe(np.zeros_like(truth), np.random.default_rng(SEED + 100))
empty_score = einx.dot("h w b, b -> h w", jnp.asarray(empty_scene) - background_mean, whitened) / normalisation
results["score_noise_predicted_ppm_m"] = predicted_noise
results["score_noise_on_a_second_scene_ppm_m"] = float(np.asarray(empty_score).std())

plume = truth > 3.0 * predicted_noise
results["retrieved_over_true_mass"] = float(np.asarray(enhancement)[plume].sum() / truth[plume].sum())

# The target assumes every pixel has the mean radiance: t = −μ ⊙ s. A pixel with
# radiance L_i carries the signal −L_i ⊙ s α, so the filter returns g_i α with
# g_i = wᵀ(L_i ⊙ s) / wᵀ(μ ⊙ s)
# (H, W, B) → (H, W)
gain = einx.dot("h w b, b -> h w", jnp.asarray(surface * unit_absorption), whitened) / jnp.dot(
    whitened, jnp.asarray(np.asarray(background_mean) * unit_absorption)
)
results["mean_gain_over_the_plume"] = float((np.asarray(gain)[plume] * truth[plume]).sum() / truth[plume].sum())
# the usual correction divides by the pixel's brightness relative to the mean,
# b_i = y_iᵀ μ / μᵀ μ
# (H, W, B) → (H, W)
brightness_ratio = einx.dot("h w b, b -> h w", jnp.asarray(cube), background_mean) / jnp.dot(
    background_mean, background_mean
)
corrected = np.asarray(enhancement / brightness_ratio)
results["retrieved_over_true_mass_brightness_corrected"] = float(corrected[plume].sum() / truth[plume].sum())
print({k: round(v, 4) for k, v in results.items()})

# %%
fig, axes = plt.subplots(1, 3, figsize=(11, 3.4), constrained_layout=True)
limit = float(truth.max()) * 0.6
for axis, field, title in zip(
    axes[:2], (truth, corrected), ("true enhancement", "matched filter"), strict=True
):
    image = axis.imshow(field, vmin=-limit / 4, vmax=limit, cmap="magma", origin="lower")
    axis.set_title(title)
    axis.set_xticks([])
    axis.set_yticks([])
fig.colorbar(image, ax=axes[:2], label="ppm m", shrink=0.85)
axes[2].plot(centres, target / np.abs(target).max(), label="target t")
axes[2].plot(centres, np.asarray(whitened) / np.abs(np.asarray(whitened)).max(), label="whitened target w = Σ⁻¹ t")
axes[2].set_xlabel("wavelength (nm)")
axes[2].set_ylabel("scaled to its largest value")
axes[2].legend(frameon=False, fontsize=8)
fig.savefig(FIG / "scene.svg", metadata={"Date": None})
plt.close(fig)

# %% [markdown]
# ## 3 · Three properties, checked
#
# The filter is the linear map A: r ↦ wᵀ r / wᵀ t from a spectrum to a number.
# Its adjoint sends a number back to a spectrum, A*: β ↦ β w / wᵀ t.
# P = t wᵀ / wᵀ t is the projection onto the target along the directions the
# background makes likely.

# %%
key_u, key_v = jax.random.split(jax.random.PRNGKey(SEED))
spectrum = jax.random.normal(key_u, (BANDS,))
number = jax.random.normal(key_v, ())

# ⟨A r, β⟩ = ⟨r, A* β⟩
forward = jnp.dot(whitened, spectrum) / normalisation
backward = number * whitened / normalisation
results["adjoint_mismatch"] = float(jnp.abs(forward * number - jnp.dot(spectrum, backward)))

# P = t wᵀ / wᵀ t:  P² = P,  P t = t                                   (B, B)
projection = einx.multiply("i, j -> i j", jnp.asarray(target), whitened) / normalisation
results["projection_idempotence_error"] = float(
    jnp.abs(projection @ projection - projection).max() / jnp.abs(projection).max()
)
results["projection_keeps_target_error"] = float(
    jnp.abs(projection @ target - target).max() / jnp.abs(target).max()
)
# the part the filter rejects is Σ⁻¹-orthogonal to the target: wᵀ (I − P) r = 0
rejected = spectrum - projection @ spectrum
results["rejected_part_against_target"] = float(jnp.abs(jnp.dot(whitened, rejected)) / jnp.abs(jnp.dot(whitened, spectrum)))
# an orthogonal projection would be symmetric; this one is not
results["projection_asymmetry"] = float(jnp.abs(projection - projection.T).max() / jnp.abs(projection).max())

# a solve against an explicit inverse, on this covariance
results["covariance_condition_number"] = float(jnp.linalg.cond(covariance))
whitened_by_inverse = jnp.linalg.inv(covariance) @ target
norm_target = float(jnp.linalg.norm(target))
results["solve_residual"] = float(jnp.linalg.norm(covariance @ whitened - target)) / norm_target
results["inverse_residual"] = float(jnp.linalg.norm(covariance @ whitened_by_inverse - target)) / norm_target
print({k: f"{v:.3g}" for k, v in results.items() if "error" in k or "residual" in k or "mismatch" in k or "condition" in k or "asym" in k or "rejected" in k})

# %% [markdown]
# ## 4 · What each way costs
#
# The dense way forms Σ⁻¹ and carries every pixel's B numbers through it:
# N_y B² multiplications. The structured way solves once for w and takes one
# dot product per pixel: B³/3 for the factorisation, then N_y B.

# %%
flat = jnp.asarray(cube).reshape(-1, BANDS) - background_mean
inverse = jnp.linalg.inv(covariance)


@jax.jit
def dense_way(residuals, inverse, target):
    # α̂_i = (r_iᵀ Σ⁻¹) t / tᵀ Σ⁻¹ t, with the full matrix applied to every pixel
    whitened_residuals = residuals @ inverse
    return whitened_residuals @ target / (target @ inverse @ target)


@jax.jit
def structured_way(residuals, covariance, target):
    # w = Σ⁻¹ t once, then α̂_i = r_iᵀ w / wᵀ t
    operator = lx.MatrixLinearOperator(covariance, lx.positive_semidefinite_tag)
    whitened = lx.linear_solve(operator, target, solver=lx.Cholesky()).value
    return residuals @ whitened / (whitened @ target)


def median_seconds(function, *arguments, repeats: int = 30) -> float:
    function(*arguments).block_until_ready()
    samples = []
    for _ in range(repeats):
        start = time.perf_counter()
        function(*arguments).block_until_ready()
        samples.append(time.perf_counter() - start)
    return float(np.median(samples))


target_j, covariance_j = jnp.asarray(target), jnp.asarray(covariance)
results["dense_seconds"] = median_seconds(dense_way, flat, inverse, target_j)
results["structured_seconds"] = median_seconds(structured_way, flat, covariance_j, target_j)
results["dense_over_structured"] = results["dense_seconds"] / results["structured_seconds"]
results["ways_agree_to_ppm_m"] = float(
    jnp.abs(dense_way(flat, inverse, target_j) - structured_way(flat, covariance_j, target_j)).max()
)
print(f"dense {1e3 * results['dense_seconds']:.2f} ms, structured {1e3 * results['structured_seconds']:.2f} ms")

# %% [markdown]
# ## 5 · What the name hides
#
# "Matched filter" does not say where μ and Σ come from. Section 2 took them
# from the pixels with no plume, which nobody knows beforehand. Here each is
# taken from every pixel in turn, plume included.


# %%
def retrieve(cube: np.ndarray, mean_pixels: np.ndarray, covariance_pixels: np.ndarray) -> np.ndarray:
    """The brightness-corrected filter, with μ and Σ each taken from chosen pixels.   (H, W)"""
    mean = background.estimate_mean(cube[mean_pixels][None, :, :])
    centre = background.estimate_mean(cube[covariance_pixels][None, :, :])
    operator = background.estimate_cov_empirical(cube[covariance_pixels][None, :, :], centre)
    score = core.apply_image(cube, mean, operator, -np.asarray(mean) * unit_absorption)
    brightness = einx.dot("h w b, b -> h w", jnp.asarray(cube), mean) / jnp.dot(mean, mean)
    return np.asarray(score / brightness)


def mass_ratios(field: np.ndarray, ground: np.ndarray, seed: int, draws: int = 8) -> dict[str, float]:
    """Retrieved over true mass in the plume's footprint, averaged over noise draws."""
    # the same footprint at every rate: where the plume is above 2 % of its peak
    inside = field > 0.02 * field.max()
    free = field < 1.0
    everywhere = np.ones_like(free)
    choices = {
        "neither": (free, free),
        "mean": (everywhere, free),
        "covariance": (free, everywhere),
        "both": (everywhere, everywhere),
    }
    ratios: dict[str, list[float]] = {name: [] for name in choices}
    for draw in range(draws):
        scene = observe(field, np.random.default_rng(seed + draw), ground)
        for name, (mean_pixels, covariance_pixels) in choices.items():
            retrieved = retrieve(scene, mean_pixels, covariance_pixels)
            ratios[name].append(retrieved[inside].sum() / field[inside].sum())
    summary = {name: float(np.mean(values)) for name, values in ratios.items()}
    summary["spread"] = float(np.std(ratios["neither"]))
    return summary


rates = [100.0, 500.0, 2000.0, 8000.0]
by_rate = {}
for index, rate in enumerate(rates):
    field = gaussian_plume(rate)
    by_rate[rate] = mass_ratios(field, surface, SEED + 1000 * (index + 1))
    for name, value in by_rate[rate].items():
        results[f"mass_ratio_{name}_{int(rate)}"] = value
    results[f"peak_absorption_{int(rate)}"] = float(1.0 - np.exp(-unit_absorption.max() * field.max()))

field = gaussian_plume(500.0)
inside = field > 0.02 * field.max()
results["footprint_pixels_fraction"] = float(inside.mean())
# ᾱ over the scene against ᾱ over the footprint: what a contaminated mean subtracts
results["scene_mean_over_footprint_mean"] = float(field.mean() / field[inside].mean())

# the control: one surface everywhere, so the plume is correlated with nothing
uniform = np.broadcast_to(endmembers.mean(axis=0), surface.shape) * brightness
for name, value in mass_ratios(field, uniform, SEED + 9000).items():
    results[f"mass_ratio_{name}_uniform_surface_500"] = value
print({k: round(v, 3) for k, v in results.items() if k.startswith(("mass_ratio", "scene_mean", "footprint"))})

fig, axis = plt.subplots(figsize=(5.4, 3.5), constrained_layout=True)
labels = {
    "neither": "μ and Σ from plume-free pixels",
    "mean": "μ from every pixel",
    "covariance": "Σ from every pixel",
    "both": "μ and Σ from every pixel",
}
for (name, label), marker in zip(labels.items(), "osd^", strict=True):
    axis.plot(rates, [by_rate[rate][name] for rate in rates], marker + "-", label=label)
axis.axhline(1.0, color="0.6", lw=0.8)
axis.set_xscale("log")
axis.set_ylim(0.6, 1.1)
axis.set_xlabel("source rate (kg/h)")
axis.set_ylabel("retrieved mass / true mass")
axis.legend(frameon=False, fontsize=8)
fig.savefig(FIG / "hidden_background.svg", metadata={"Date": None})
plt.close(fig)

# %%
with (FIG / "results.json.tmp").open("w") as handle:
    json.dump({k: results[k] for k in sorted(results)}, handle, indent=2)
    handle.write("\n")
(FIG / "results.json.tmp").replace(FIG / "results.json")
