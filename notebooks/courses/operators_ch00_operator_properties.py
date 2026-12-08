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
# # Operators · 0 · Operator properties, run
#
# Regenerates every number and figure in
# `docs/courses/course_operators_ch0.md`: the label of the plume operator 𝒢,
# which maps a field of source rates to the methane column a satellite sees.
#
# 1. the operator: plumax's column plume as a kernel, summed over source cells
#    by integrix;
# 2. linear and bounded: superposition, and the largest stretch σ₁;
# 3. compact: the singular values at four source resolutions;
# 4. equivariant and causal: shifts under a uniform and a turning wind, and
#    what lies upwind;
# 5. random: the operator under an uncertain wind;
# 6. ill-posed or not: a field of sources against one source at a known place;
# 7. two one-number estimates: the fitted amplitude and the mass-enhancement
#    method of the knowledge base.
#
# **The plume is a steady Gaussian column plume** in a uniform wind, with a
# power-law width. It has no turbulence and no meander, so the numbers say how
# the operator behaves, and say nothing about how well it describes a real
# plume. The noise is white, at the level the chapter 1 run measured for its
# matched filter (110 ppm m).
#
# Pinned revisions: plumax 0.7.1 at `2a337fc`, integrix 0.0.17 at `c035e9d`,
# functax 0.0.18 at `ea7f2bf`, JAX 0.11.0. It needs NumPy, JAX, einx, plumax,
# integrix, functax and matplotlib, and runs in about a minute on a laptop CPU.

# %%
from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
matplotlib.rcParams["svg.hashsalt"] = "operators_ch00"  # stable SVG ids across reruns
import einx  # noqa: E402
import jax  # noqa: E402

jax.config.update("jax_enable_x64", True)
import jax.numpy as jnp  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from functax.quad import Rule  # noqa: E402
from integrix.green import green_operator  # noqa: E402
from plumax.gauss_plume import (  # noqa: E402
    ColumnPlume,
    ColumnPlumeKernel,
    PlumeGeometry,
)

root = Path.cwd()
while not (root / "myst.yml").exists() and root != root.parent:
    root = root.parent

SEED = 0
FIG = root / "docs/images/operators_ch00_operator_properties"
FIG.mkdir(parents=True, exist_ok=True)
results: dict[str, float] = {}

# %% [markdown]
# ## 1 · The operator
#
# Shapes: N_y = 50 × 50 = 2,500 pixels of 60 m; N_x = n × n source cells in a
# square of 1,200 m, with n = 20 (N_x = 400) unless a resolution is named.
#
# The column mass at pixel i is Ω_i = ∑_j G_ij Q_j, with Q_j the rate of
# source cell j in kg s⁻¹ and G_ij the column at pixel i of a unit source in
# cell j, in s m⁻². The wind blows along +x.

# %%
PIXELS = 50
PIXEL_SIZE = 60.0  # m
REGION = 1200.0  # m, side of the square that holds the sources
WIND_SPEED = 4.0  # m s⁻¹
REFERENCE_WIDTH = 150.0  # m, crosswind width 1 km downwind
WIDTH_EXPONENT = 0.9
RATE = 0.3  # kg s⁻¹, 1,080 kg/h
# kg m⁻² of methane per ppm m: the knowledge base's factor for convert_column_units
MASS_PER_PPM_M = 6.785e-7
# the noise the chapter 1 run measured for its matched filter, as a column mass
NOISE = 110.0 * MASS_PER_PPM_M  # kg m⁻²

# pixel centres: x from −570 to 2,370 m, y from −1,470 to 1,470 m      (N_y, 2)
pixel_x = -570.0 + PIXEL_SIZE * np.arange(PIXELS)
pixel_y = -1470.0 + PIXEL_SIZE * np.arange(PIXELS)
pixel_xy = np.stack(np.meshgrid(pixel_x, pixel_y, indexing="ij"), axis=-1)
pixel_xy = jnp.asarray(pixel_xy.reshape(-1, 2))

# the plume model: a pixel-averaged ridge that starts one pixel wide
plume = ColumnPlume(initial_width=PIXEL_SIZE / np.sqrt(12.0), pixel_size=PIXEL_SIZE)


def geometry_at(direction: float) -> PlumeGeometry:
    """The plume's shape for a wind towards ``direction`` [rad]; location unused."""
    return PlumeGeometry(
        location=jnp.zeros(2),
        direction=direction,
        reference_width=REFERENCE_WIDTH,
        width_exponent=WIDTH_EXPONENT,
    )


def source_cells(cells: int) -> np.ndarray:
    """Centres of a cells × cells grid over the source square.  → (cells², 2)"""
    size = REGION / cells
    along = size / 2.0 + size * np.arange(cells)
    across = -REGION / 2.0 + size / 2.0 + size * np.arange(cells)
    return np.stack(np.meshgrid(along, across, indexing="ij"), axis=-1).reshape(-1, 2)


def plume_matrix(cells: int, wind_speed: float = WIND_SPEED) -> jnp.ndarray:
    """𝒢 as a matrix for a uniform wind along +x.  → (N_y, cells²)  [s m⁻²]"""
    # G(x, x_s) = r(x; geometry moved to x_s) / U
    kernel = ColumnPlumeKernel(plume, geometry_at(0.0), wind_speed=wind_speed)
    # weights of one: the values at the nodes are rates Q_j, not flux densities
    nodes = jnp.asarray(source_cells(cells))
    rule = Rule(nodes, jnp.ones(nodes.shape[0]))
    # (𝒢Q)(x_i) = ∑_j G(x_i, s_j) Q_j
    operator = green_operator(kernel, rule, pixel_xy)
    return operator.operator().as_matrix()


CELLS = 20
green = plume_matrix(CELLS)
sources_xy = source_cells(CELLS)
results["pixels"] = float(green.shape[0])
results["source_cells"] = float(green.shape[1])
results["noise_kg_m2"] = NOISE

# the column of one source of RATE, at the cell centred on (270, 30) m
SOURCE_CELL = 4 * CELLS + 10
truth = jnp.zeros(CELLS * CELLS).at[SOURCE_CELL].set(RATE)
column = green @ truth
results["source_x_m"] = float(sources_xy[SOURCE_CELL, 0])
results["source_y_m"] = float(sources_xy[SOURCE_CELL, 1])
results["peak_column_ppm_m"] = float(column.max() / MASS_PER_PPM_M)
results["peak_signal_to_noise"] = float(column.max() / NOISE)
# mass per metre of plume is Q / U: check it on the transect 1,020 m downwind
DOWNWIND_ROW = 31  # pixels at x = 1,290 m
transect = np.asarray(column).reshape(PIXELS, PIXELS)[DOWNWIND_ROW]
results["line_density_ratio"] = float(transect.sum() * PIXEL_SIZE / (RATE / WIND_SPEED))
print({k: round(v, 4) for k, v in results.items()})

# %% [markdown]
# ## 2 · Linear and bounded
#
# Linear: 𝒢(a Q₁ + b Q₂) = a 𝒢Q₁ + b 𝒢Q₂. Bounded: ‖𝒢 δQ‖ ≤ σ₁ ‖δQ‖, with σ₁
# the largest singular value. The operator is not linear in the wind: the
# column goes as 1 / U.

# %%
rng = np.random.default_rng(SEED)
first = jnp.asarray(rng.uniform(0.0, 1.0, CELLS * CELLS))
second = jnp.asarray(rng.uniform(0.0, 1.0, CELLS * CELLS))
# 𝒢(2 Q₁ − 3 Q₂) − (2 𝒢Q₁ − 3 𝒢Q₂)
together = green @ (2.0 * first - 3.0 * second)
apart = 2.0 * (green @ first) - 3.0 * (green @ second)
results["superposition_defect"] = float(
    jnp.linalg.norm(together - apart) / jnp.linalg.norm(apart)
)
# in the wind: ‖𝒢(2U) Q‖ / ‖𝒢(U) Q‖ is 1/2, where a linear map would give 2
doubled_wind = plume_matrix(CELLS, wind_speed=2.0 * WIND_SPEED)
results["column_ratio_wind_doubled"] = float(
    jnp.linalg.norm(doubled_wind @ first) / jnp.linalg.norm(green @ first)
)

# 𝒢 = U S Vᵀ; the columns of V are source patterns, those of U column patterns
left, singular_values, right_transposed = jnp.linalg.svd(green, full_matrices=False)
results["norm_s_per_m2"] = float(singular_values[0])
# the largest stretch over 2,000 random source perturbations, against σ₁
perturbations = jnp.asarray(rng.standard_normal((2000, CELLS * CELLS)))
images = einx.dot("draw cell, pixel cell -> draw pixel", perturbations, green)
stretch = jnp.linalg.norm(images, axis=1) / jnp.linalg.norm(perturbations, axis=1)
results["largest_random_stretch_over_norm"] = float(stretch.max() / singular_values[0])
results["median_random_stretch_over_norm"] = float(
    jnp.median(stretch) / singular_values[0]
)
# the first right singular vector attains it
attained = jnp.linalg.norm(green @ right_transposed[0]) / singular_values[0]
results["first_pattern_stretch_over_norm"] = float(attained)
print({k: results[k] for k in list(results)[-6:]})

# %% [markdown]
# ## 3 · Compact: the singular values decay
#
# The same square of sources at five resolutions. A source pattern v_k is
# *seen* when a field of that pattern with norm RATE moves the columns by more
# than the noise of one pixel: σ_k · RATE ≥ σ_noise.

# %%
spectra: dict[int, np.ndarray] = {}
for cells in (5, 10, 20, 30, 40):
    values = np.asarray(jnp.linalg.svd(plume_matrix(cells), compute_uv=False))
    spectra[cells] = values
    results[f"condition_number_{cells}"] = float(values[0] / values[-1])
    # numerical rank: singular values above machine precision times the largest
    floor = values[0] * max(PIXELS * PIXELS, cells * cells) * np.finfo(float).eps
    results[f"numerical_rank_{cells}"] = float((values > floor).sum())
    results[f"cell_size_m_{cells}"] = REGION / cells
    results[f"smallest_singular_value_{cells}"] = float(values[-1])
    results[f"patterns_seen_{cells}"] = float((values * RATE >= NOISE).sum())
    results[f"unknowns_{cells}"] = float(cells * cells)
print({k: f"{v:.3g}" for k, v in results.items() if k.startswith(("cond", "patterns"))})

# %% [markdown]
# ## 4 · Equivariant and causal
#
# Equivariant under shifts: moving a source by (a, b) cells moves its plume by
# (a, b) pixels. It holds for a uniform wind, and fails for a wind whose
# direction turns across the scene, here by 10° per 600 m of crosswind
# distance. Causal: a source changes nothing upwind of itself.

# %%
SHIFT = (5, 3)  # cells along and across the wind; a cell is one pixel here


def shifted_defect(matrix: jnp.ndarray) -> float:
    """‖plume of the moved source − moved plume‖ / ‖moved plume‖ on shared pixels."""
    moved_cell = SOURCE_CELL + SHIFT[0] * CELLS + SHIFT[1]
    here = np.asarray(matrix[:, SOURCE_CELL]).reshape(PIXELS, PIXELS)
    there = np.asarray(matrix[:, moved_cell]).reshape(PIXELS, PIXELS)
    # the plume at `here`, moved by the shift, compared where both are on the grid
    moved = here[: PIXELS - SHIFT[0], : PIXELS - SHIFT[1]]
    direct = there[SHIFT[0] :, SHIFT[1] :]
    return float(np.linalg.norm(direct - moved) / np.linalg.norm(moved))


results["shift_defect_uniform_wind"] = shifted_defect(green)

TURN = np.deg2rad(10.0) / 600.0  # rad per metre of crosswind distance


def one_plume(source: jnp.ndarray, direction: jnp.ndarray) -> jnp.ndarray:
    """Column per unit rate of one source with its own wind direction.  → (N_y,)"""
    geometry = PlumeGeometry(
        location=source,
        direction=direction,
        reference_width=REFERENCE_WIDTH,
        width_exponent=WIDTH_EXPONENT,
    )
    # r(x; θ) / U
    return plume(pixel_xy, geometry) / WIND_SPEED


# each source's plume heads where the wind at the source points      (N_y, N_x)
directions = jnp.asarray(TURN * sources_xy[:, 1])
turning = jax.vmap(one_plume)(jnp.asarray(sources_xy), directions).T
results["shift_defect_turning_wind"] = shifted_defect(turning)
results["turn_between_shifted_sources_deg"] = float(
    np.rad2deg(TURN * SHIFT[1] * REGION / CELLS)
)

# upwind pairs: the pixel's centre is not downwind of the source's
downwind_distance = np.asarray(pixel_xy)[:, None, 0] - sources_xy[None, :, 0]
upwind = downwind_distance <= 0.0
results["largest_upwind_entry"] = float(np.abs(np.asarray(green))[upwind].max())
results["upwind_fraction_of_entries"] = float(upwind.mean())
print({k: results[k] for k in list(results)[-5:]})

# %% [markdown]
# ## 5 · Random: an uncertain wind
#
# The wind is known to 20 % in speed and 10° in direction (one standard
# deviation each). Each draw of the wind is one operator; the column of the
# same source is then a random field.

# %%
MEMBERS = 512
SPEED_SPREAD = 0.2
DIRECTION_SPREAD = np.deg2rad(10.0)
wind_rng = np.random.default_rng(SEED + 1)
# U^(e) = Ū exp(0.2 ξ − 0.02), so that 𝔼[U] = Ū;  φ^(e) = 10° ζ
speeds = WIND_SPEED * np.exp(
    SPEED_SPREAD * wind_rng.standard_normal(MEMBERS) - SPEED_SPREAD**2 / 2.0
)
headings = DIRECTION_SPREAD * wind_rng.standard_normal(MEMBERS)
source_xy = jnp.asarray(sources_xy[SOURCE_CELL])


def member_column(speed: jnp.ndarray, heading: jnp.ndarray) -> jnp.ndarray:
    """Column of the source of RATE under one draw of the wind.  → (N_y,)"""
    return RATE * one_plume(source_xy, heading) * WIND_SPEED / speed


members = np.asarray(jax.vmap(member_column)(jnp.asarray(speeds), jnp.asarray(headings)))
mean_column = members.mean(axis=0)
reference = np.asarray(column)
# total mass over the scene goes as 1 / U
masses = members.sum(axis=1)
results["mass_spread_relative"] = float(masses.std(ddof=1) / masses.mean())
results["mean_mass_over_mass_at_mean_wind"] = float(masses.mean() / reference.sum())
# the mean column is not the column at the mean wind
results["mean_column_defect"] = float(
    np.linalg.norm(mean_column - reference) / np.linalg.norm(reference)
)
results["mean_peak_over_peak_at_mean_wind"] = float(mean_column.max() / reference.max())
# 𝔼[Ū / U] > 1: the part of the extra mass that is Jensen's inequality
results["mean_inverse_speed_ratio"] = float((WIND_SPEED / speeds).mean())
# the pixel on the axis, 1,020 m downwind of the source
axis_pixel = DOWNWIND_ROW * PIXELS + 25
results["axis_pixel_relative_spread"] = float(
    members[:, axis_pixel].std(ddof=1) / reference[axis_pixel]
)
results["axis_pixel_mean_ratio"] = float(mean_column[axis_pixel] / reference[axis_pixel])
print({k: round(results[k], 3) for k in list(results)[-5:]})

# %% [markdown]
# ## 6 · Ill-posed or not
#
# One scene, y = 𝒢Q + ε, with white noise ε. Three ways to go back.
#
# - the field, by least squares: Q̂ = V S⁻¹ Uᵀ y, all 400 patterns;
# - the field, truncated: only the first k patterns;
# - one source at a known cell: Q̂ = gᵀ y / gᵀ g, with g that cell's column.

# %%
DRAWS = 64
noise_rng = np.random.default_rng(SEED + 2)
noise = jnp.asarray(NOISE * noise_rng.standard_normal((DRAWS, PIXELS * PIXELS)))
scenes = column[None, :] + noise

# coefficients of each scene on the column patterns: Uᵀ y           (draw, N_x)
coefficients = einx.dot("pixel k, draw pixel -> draw k", left, scenes)
# Q̂_k = ∑_{i ≤ k} v_i (u_iᵀ y) / σ_i, for every k at once
terms = coefficients / singular_values
truth_norm = float(jnp.linalg.norm(truth))
ranks = np.arange(1, CELLS * CELLS + 1)
errors = np.zeros((DRAWS, ranks.size))
total_rates = np.zeros((DRAWS, ranks.size))
ones_on_patterns = np.asarray(right_transposed.sum(axis=1))
truth_on_patterns = np.asarray(right_transposed @ truth)
terms_numpy = np.asarray(terms)
# ‖Q̂_k − Q‖² = ∑_{i ≤ k} (Q̂ − Q)_i² + ∑_{i > k} Q_i², in the basis of the patterns
kept = np.cumsum((terms_numpy - truth_on_patterns) ** 2, axis=1)
dropped = (truth_on_patterns**2).sum() - np.cumsum(truth_on_patterns**2)
errors = np.sqrt(kept + np.maximum(dropped, 0.0)) / truth_norm
# the total rate of the estimate: 1ᵀ Q̂_k
total_rates = np.cumsum(terms_numpy * ones_on_patterns, axis=1)

mean_error = errors.mean(axis=0)
best = int(mean_error.argmin())
results["field_error_least_squares"] = float(mean_error[-1])
results["field_error_truncated_best"] = float(mean_error[best])
results["truncation_best_rank"] = float(ranks[best])
results["cell_error_least_squares_kg_s"] = float(
    mean_error[-1] * truth_norm / np.sqrt(CELLS * CELLS)
)
results["noise_gain_least_squares"] = float(1.0 / singular_values[-1])
results["field_error_predicted_least_squares"] = float(
    NOISE * np.sqrt((1.0 / np.asarray(singular_values) ** 2).sum()) / truth_norm
)
results["total_rate_ratio_least_squares_mean"] = float(total_rates[:, -1].mean() / RATE)
results["total_rate_spread_least_squares"] = float(total_rates[:, -1].std(ddof=1) / RATE)
# var(1ᵀ Q̂) = σ_ε² ∑_k (1ᵀ v_k)² / σ_k²
results["total_rate_spread_predicted_least_squares"] = float(
    NOISE * np.sqrt(((ones_on_patterns / np.asarray(singular_values)) ** 2).sum()) / RATE
)
results["total_rate_ratio_truncated_mean"] = float(total_rates[:, best].mean() / RATE)
results["total_rate_spread_truncated"] = float(total_rates[:, best].std(ddof=1) / RATE)

# the source's own cell in the two field estimates, over the true rate
patterns_at_source = np.asarray(right_transposed[:, SOURCE_CELL])
source_cell_rates = np.cumsum(terms_numpy * patterns_at_source, axis=1)
results["source_cell_ratio_least_squares_mean"] = float(
    source_cell_rates[:, -1].mean() / RATE
)
results["source_cell_spread_least_squares"] = float(
    source_cell_rates[:, -1].std(ddof=1) / RATE
)
# the largest cell of the truncated estimate of the first scene
first_truncated = terms_numpy[0, : best + 1] @ np.asarray(right_transposed[: best + 1])
results["truncated_peak_over_rate_first_scene"] = float(first_truncated.max() / RATE)

# one source at a known cell: a single column, κ = 1
known = green[:, SOURCE_CELL]
# Q̂ = gᵀ y / gᵀ g
fitted = einx.dot("draw pixel, pixel -> draw", scenes, known) / (known @ known)
results["one_source_ratio_mean"] = float(fitted.mean() / RATE)
results["one_source_spread"] = float(fitted.std(ddof=1) / RATE)
results["one_source_spread_predicted"] = float(NOISE / jnp.linalg.norm(known) / RATE)
results["one_source_condition_number"] = 1.0
print({k: f"{results[k]:.4g}" for k in list(results)[-13:]})

# %% [markdown]
# ## 7 · Two one-number estimates
#
# The knowledge base's method for this clause is the integrated mass
# enhancement: Q̂ = U · m / L, with m the mass inside a mask and L the mask's
# downwind extent. It is also one number from the scene, and it needs no plume
# model. The mask here is drawn from the noise-free column (above the noise of
# one pixel), so the comparison is of the two estimators and not of a masking
# method.

# %%
mask = np.asarray(column) > NOISE
mask_image = mask.reshape(PIXELS, PIXELS)
cell_area = PIXEL_SIZE**2
# L = h · (number of rows along the wind that the mask touches)
plume_length = PIXEL_SIZE * mask_image.any(axis=1).sum()
scenes_numpy = np.asarray(scenes)
# m = A ∑_{i ∈ mask} Ω_i ;  Q̂ = U m / L
masses_in_mask = cell_area * scenes_numpy[:, mask].sum(axis=1)
mass_enhancement = WIND_SPEED * masses_in_mask / plume_length
results["mask_pixels"] = float(mask.sum())
results["mask_length_m"] = float(plume_length)
results["mass_in_mask_fraction"] = float(
    np.asarray(column)[mask].sum() / np.asarray(column).sum()
)
results["mass_enhancement_ratio_mean"] = float(mass_enhancement.mean() / RATE)
results["mass_enhancement_spread"] = float(mass_enhancement.std(ddof=1) / RATE)
results["mass_enhancement_spread_predicted"] = float(
    WIND_SPEED * cell_area * NOISE * np.sqrt(mask.sum()) / plume_length / RATE
)
# the same estimator with no noise: what the mask and the length alone do
results["mass_enhancement_ratio_noise_free"] = float(
    WIND_SPEED * cell_area * np.asarray(column)[mask].sum() / plume_length / RATE
)
print({k: round(results[k], 4) for k in list(results)[-7:]})

# %% [markdown]
# ## Figures

# %%
fig, axes = plt.subplots(1, 3, figsize=(11, 3.4), constrained_layout=True)
for cells, marker in zip(spectra, "osd^v", strict=True):
    values = spectra[cells]
    axes[0].semilogy(
        np.arange(1, values.size + 1), values, marker, ms=2.5, label=f"{cells} × {cells}"
    )
axes[0].axhline(NOISE / RATE, color="0.4", lw=0.8, ls="--")
axes[0].text(1.5, NOISE / RATE * 1.6, "noise / rate", fontsize=8, color="0.3")
axes[0].set_xscale("log")
axes[0].set_xlabel("index k")
axes[0].set_ylabel("singular value σ_k (s m⁻²)")
axes[0].legend(title="source cells", frameon=False, fontsize=8, title_fontsize=8)
axes[0].set_title("the singular values decay", fontsize=10)
patterns = np.asarray(right_transposed)
extent = (0.0, REGION, -REGION / 2.0, REGION / 2.0)
for axis, index, title in (
    (axes[1], 1, "a source pattern the scene sees (k = 2)"),
    (axes[2], CELLS * CELLS - 1, f"one it cannot see (k = {CELLS * CELLS})"),
):
    pattern = patterns[index].reshape(CELLS, CELLS).T
    limit = np.abs(pattern).max()
    axis.imshow(
        pattern, vmin=-limit, vmax=limit, cmap="RdBu_r", origin="lower", extent=extent
    )
    axis.set_title(title, fontsize=10)
    axis.set_xlabel("downwind (m)")
axes[1].set_ylabel("crosswind (m)")
fig.savefig(FIG / "spectrum.svg", metadata={"Date": None})
plt.close(fig)

fig, axes = plt.subplots(1, 3, figsize=(11, 3.4), constrained_layout=True)
first_scene_terms = terms_numpy[0]
least_squares_field = first_scene_terms @ patterns
truncated_field = first_scene_terms[: best + 1] @ patterns[: best + 1]
for axis, field, title in (
    (axes[0], least_squares_field, "least squares, all 400 patterns"),
    (axes[1], truncated_field, f"truncated, {best + 1} patterns"),
):
    image = field.reshape(CELLS, CELLS).T
    limit = np.abs(image).max()
    shown = axis.imshow(
        image, vmin=-limit, vmax=limit, cmap="RdBu_r", origin="lower", extent=extent
    )
    axis.plot(*sources_xy[SOURCE_CELL], "k+", ms=10)
    axis.set_title(title, fontsize=10)
    axis.set_xlabel("downwind (m)")
    fig.colorbar(shown, ax=axis, shrink=0.8, label="rate (kg s⁻¹)")
axes[0].set_ylabel("crosswind (m)")
axes[2].loglog(ranks, mean_error, "-", label="field, first k patterns")
axes[2].axhline(
    results["one_source_spread"], color="C3", lw=1.0, label="one source, known cell"
)
axes[2].set_xlabel("patterns kept, k")
axes[2].set_ylabel("error / true rate")
axes[2].legend(frameon=False, fontsize=8)
axes[2].set_title("error against patterns kept", fontsize=10)
fig.savefig(FIG / "inversion.svg", metadata={"Date": None})
plt.close(fig)

# %%
with (FIG / "results.json.tmp").open("w") as handle:
    json.dump({k: results[k] for k in sorted(results)}, handle, indent=2)
    handle.write("\n")
(FIG / "results.json.tmp").replace(FIG / "results.json")
