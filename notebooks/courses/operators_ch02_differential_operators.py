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
# # Operators · 2 · Local: differential operators, run
#
# Regenerates every number and figure in
# `docs/courses/course_operators_ch2.md`: plume transport,
# ∂c/∂t + ∇·(u c) = ∇·(K ∇c) + q, written with local operators on a grid.
#
# 1. the operators: gridax's finite-volume advection and diffusion, and the
#    stencil they amount to;
# 2. the stencils against autodiff: the order of four schemes;
# 3. local forward, non-local backward: the matrix of the tendency, its
#    inverse, and the steady plume by a solve and by stepping;
# 4. against the formula: the plume's width with the wind along the grid and
#    at 45° to it;
# 5. identities: the divergence of the gradient, a wide Laplacian that cannot
#    see a checkerboard, the grid as a graph, and the mass budget;
# 6. the step: the largest stable one;
# 7. the boundary: outflow against the wrap-around of the chapter card.
#
# **The model is two-dimensional**: c is the column mass in kg m⁻², the wind
# and the diffusivity are uniform, and there is no turbulence. The numbers
# say what the stencils do, and say nothing about a real plume.
#
# Pinned revisions: gridax 0.3.4, functax 0.0.18 at `ea7f2bf`, lineax 0.1.1,
# JAX 0.11.0. It needs NumPy, JAX, lineax, gridax, functax and matplotlib, and runs in
# about three minutes on a laptop CPU (six dense solves of 6,400 unknowns).

# %%
from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
matplotlib.rcParams["svg.hashsalt"] = "operators_ch02"  # stable SVG ids across reruns
import gridax  # noqa: E402
import jax  # noqa: E402

jax.config.update("jax_enable_x64", True)
import jax.numpy as jnp  # noqa: E402
import lineax as lx  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from functax.diffops import laplacian as exact_laplacian  # noqa: E402
from gridax.schemes import Centred, Scheme, Upwind  # noqa: E402

root = Path.cwd()
while not (root / "myst.yml").exists() and root != root.parent:
    root = root.parent

FIG = root / "docs/images/operators_ch02_differential_operators"
FIG.mkdir(parents=True, exist_ok=True)
results: dict[str, float] = {}

# %% [markdown]
# ## 1 · The operators
#
# Shapes: N × N = 50 × 50 cells of h = 60 m, N_c = 2,500, with one ghost ring
# (52 × 52 arrays).
#
# The tendency of the column mass c is
# ∂c/∂t = −∇·(u c) + ∇·(K ∇c) + q, with u the wind in m s⁻¹, K the
# diffusivity in m² s⁻¹ and q the source in kg m⁻² s⁻¹.

# %%
CELLS = 50
CELL_SIZE = 60.0  # m
WIND_SPEED = 4.0  # m s⁻¹
# K = w² U / 2d with w = 150 m at d = 1,000 m: the width chapter 0 used at 1 km
DIFFUSIVITY = 45.0  # m² s⁻¹
RATE = 0.3  # kg s⁻¹, 1,080 kg/h



def open_boundary(direction: float) -> gridax.BC:
    """Clean air in through the upwind faces, zero gradient on the others."""
    inflow = (gridax.Dirichlet(0.0), gridax.Outflow())
    across = inflow if np.sin(direction) > 1e-12 else gridax.Outflow()
    return gridax.BC(x=inflow, y=across)


OPEN = open_boundary(0.0)
# zero gradient on every face, the upwind one too: kept to show what it does
OUTFLOW_EVERYWHERE = gridax.BC(x=gridax.Outflow(), y=gridax.Outflow())


def make_grid(cells: int, cell_size: float) -> gridax.CartesianCGrid2D:
    """A square C-grid of cells × cells interior cells."""
    side = cells * cell_size
    return gridax.CartesianCGrid2D.from_interior(cells, cells, side, side)


def wind(grid: gridax.CartesianCGrid2D, direction: float) -> tuple[jnp.ndarray, ...]:
    """A uniform wind towards ``direction`` [rad], at the U and V faces."""
    u = jnp.full(grid.shape, WIND_SPEED * np.cos(direction))
    v = jnp.full(grid.shape, WIND_SPEED * np.sin(direction))
    return u, v


def make_tendency(
    grid: gridax.CartesianCGrid2D,
    direction: float = 0.0,
    scheme: Scheme | None = None,
    bc: gridax.BC | None = None,
):
    """∂c/∂t without the source, as a function of the field with its ghost ring."""
    scheme = Upwind(1) if scheme is None else scheme
    bc = open_boundary(direction) if bc is None else bc
    u, v = wind(grid, direction)

    def tendency(column: jnp.ndarray) -> jnp.ndarray:
        # the ghost ring holds the boundary condition
        column = gridax.fill_ghosts(column, grid, bc)
        # −∇·(u c), face values by the scheme
        advection = gridax.advect(column, u, v, grid, scheme=scheme, bc=bc)
        # ∇·(K ∇c)
        diffusion = gridax.diffuse(column, grid, kappa=DIFFUSIVITY, wall="open")
        return advection + diffusion

    return tendency


grid = make_grid(CELLS, CELL_SIZE)
tendency = make_tendency(grid)

# the stencil: the tendency of a field that is one in a single cell, times h
unit = jnp.zeros(grid.shape).at[25, 10].set(1.0)
stencil = np.asarray(tendency(unit))[24:27, 9:12] * CELL_SIZE
results["stencil_centre_times_h"] = float(stencil[1, 1])
results["stencil_downwind_times_h"] = float(stencil[1, 2])
results["stencil_upwind_times_h"] = float(stencil[1, 0])
results["stencil_crosswind_times_h"] = float(stencil[0, 1])
results["stencil_sum_times_h"] = float(stencil.sum())
print(np.round(stencil, 4))

# with zero gradient on the upwind face too, a uniform field has no tendency:
# the matrix has a null vector and no steady state
closed_loop = make_tendency(grid, bc=OUTFLOW_EVERYWHERE)
results["tendency_of_uniform_field_outflow_everywhere"] = float(
    np.abs(np.asarray(closed_loop(jnp.ones(grid.shape)))).max()
)
results["tendency_of_uniform_field_clean_inflow"] = float(
    np.abs(np.asarray(tendency(jnp.ones(grid.shape)))).max()
)

# %% [markdown]
# ## 2 · The stencils against autodiff
#
# A smooth test field, c(x, y) = exp(−((x − x₀)² + (y − y₀)²) / 2ℓ²) with
# ℓ = 300 m. Its exact tendency comes from autodiff (functax); the stencils
# are evaluated on cell averages approximated by the centre value, on four
# grids over the same 3 km square.

# %%
BUMP_CENTRE = jnp.array([1500.0, 1500.0])
BUMP_WIDTH = 300.0


def bump(point: jnp.ndarray) -> jnp.ndarray:
    """The test field at one point (x, y).  (2,) → ()"""
    return jnp.exp(-jnp.sum((point - BUMP_CENTRE) ** 2) / (2.0 * BUMP_WIDTH**2))


# −u ∂c/∂x and K ∇²c at one point, exactly
exact_advection = jax.vmap(lambda point: -WIND_SPEED * jax.grad(bump)(point)[0])
exact_diffusion = jax.vmap(lambda point: DIFFUSIVITY * exact_laplacian(bump)(point))

SCHEMES = {
    "upwind_1": Upwind(1),
    "centred_2": Centred(2),
    "upwind_3": Upwind(3),
}
sizes = [120.0, 60.0, 30.0, 15.0]
errors: dict[str, list[float]] = {name: [] for name in (*SCHEMES, "diffusion")}
for size in sizes:
    cells = int(3000.0 / size)
    fine = make_grid(cells, size)
    # cell centres, ghost ring included: (i h, j h)                 (N+2, N+2, 2)
    x = np.asarray(fine.coords("x"))
    y = np.asarray(fine.coords("y"))
    points = jnp.asarray(np.stack(np.meshgrid(x, y, indexing="xy"), axis=-1))
    field = jax.vmap(jax.vmap(bump))(points)
    u, v = wind(fine, 0.0)
    inner = (slice(3, -3), slice(3, -3))
    truth_advection = np.asarray(exact_advection(points.reshape(-1, 2))).reshape(field.shape)
    truth_diffusion = np.asarray(exact_diffusion(points.reshape(-1, 2))).reshape(field.shape)
    for name, scheme in SCHEMES.items():
        approximate = np.asarray(gridax.advect(field, u, v, fine, scheme=scheme, bc=OPEN))
        errors[name].append(float(np.abs(approximate - truth_advection)[inner].max()))
    approximate = np.asarray(gridax.diffuse(field, fine, kappa=DIFFUSIVITY))
    errors["diffusion"].append(float(np.abs(approximate - truth_diffusion)[inner].max()))

for name, values in errors.items():
    # observed order between the two finest grids: log₂(e(30) / e(15))
    results[f"order_{name}"] = float(np.log2(values[-2] / values[-1]))
    results[f"error_{name}_60m_relative"] = float(
        values[1] / (np.abs(truth_diffusion if name == "diffusion" else truth_advection).max())
    )
print({k: round(v, 3) for k, v in results.items() if k.startswith(("order", "error"))})

# %% [markdown]
# ## 3 · Local forward, non-local backward
#
# The tendency is linear in c, so it is a matrix L of N_c × N_c numbers with
# five non-zero entries in a row. The steady plume solves L c = −q: the
# inverse of a local operator, which is not local.

# %%
interior = (slice(1, -1), slice(1, -1))


def embed(values: jnp.ndarray, shape: tuple[int, int]) -> jnp.ndarray:
    """Interior values (N_c,) as a field with a zero ghost ring."""
    cells_y, cells_x = shape[0] - 2, shape[1] - 2
    return jnp.zeros(shape).at[interior].set(values.reshape(cells_y, cells_x))


def tendency_matrix(function, shape: tuple[int, int]) -> jnp.ndarray:
    """The matrix of a linear tendency on the interior cells.  → (N_c, N_c)"""
    size = (shape[0] - 2) * (shape[1] - 2)
    flat = lambda values: function(embed(values, shape))[interior].reshape(-1)  # noqa: E731
    return jax.jacfwd(flat)(jnp.zeros(size))


def source_field(shape: tuple[int, int], row: int, col: int, size: float) -> jnp.ndarray:
    """q: RATE spread over one cell.  [kg m⁻² s⁻¹]"""
    return jnp.zeros(shape).at[row, col].set(RATE / size**2)


matrix = tendency_matrix(tendency, grid.shape)
nonzero = np.asarray(matrix) != 0.0
results["matrix_rows"] = float(matrix.shape[0])
results["nonzeros_per_row_largest"] = float(nonzero.sum(axis=1).max())
results["matrix_fill"] = float(nonzero.mean())

# the source cell: 4 cells from the upwind edge, on the axis  (x = 300 m, y = 1,500 m)
SOURCE_ROW, SOURCE_COL = 25, 5
source = source_field(grid.shape, SOURCE_ROW, SOURCE_COL, CELL_SIZE)
# L c = −q
steady_flat = lx.linear_solve(
    lx.MatrixLinearOperator(matrix), -source[interior].reshape(-1)
).value
steady = np.asarray(embed(steady_flat, grid.shape))
# the inverse: how much of it is not negligible
inverse = np.asarray(jnp.linalg.inv(matrix))
results["inverse_fill_above_1e-6_of_largest"] = float(
    (np.abs(inverse) > 1e-6 * np.abs(inverse).max()).mean()
)


def run(column: jnp.ndarray, forcing: jnp.ndarray, step: float, steps: int):
    """Forward Euler: cⁿ⁺¹ = cⁿ + Δt (L cⁿ + q), keeping the largest value."""

    def body(state, _):
        new = state + step * (tendency(state) + forcing)
        return new, jnp.abs(new).max()

    return jax.lax.scan(body, column, None, length=steps)


STEP = 8.0  # s
stepped, _ = run(jnp.zeros(grid.shape), source, STEP, 600)
results["stepped_time_s"] = 600 * STEP
results["stepped_against_solve"] = float(
    np.abs(np.asarray(stepped)[interior] - steady[interior]).max() / steady.max()
)
results["steady_peak_kg_m2"] = float(steady.max())
print({k: results[k] for k in list(results)[-7:]})

# %% [markdown]
# ## 4 · Against the formula
#
# With no diffusion along the wind, the steady plume of this equation is
# c = Q / (U √(2π) w) · exp(−y_c² / 2w²) with w² = 2 K d / U, where d and y_c
# are the distances along and across the wind. The run measures the width of
# the stencil's plume, 900 to 1,100 m downwind, as the second moment across
# the wind, with the wind along the grid and at 45° to it.

# %%
BIG = 80  # an 80 × 80 grid, 4.8 km, so that the plume at 45° stays inside
big = make_grid(BIG, CELL_SIZE)
big_x = np.asarray(big.coords("x"))
big_y = np.asarray(big.coords("y"))
mesh_x, mesh_y = np.meshgrid(big_x, big_y, indexing="xy")
ORIGIN = (20, 20)  # source cell (row, col): x = y = 1,200 m


def steady_plume(direction: float, scheme: Scheme) -> np.ndarray:
    """The steady column of the source on the big grid, by a solve."""
    function = make_tendency(big, direction, scheme)
    big_matrix = tendency_matrix(function, big.shape)
    forcing = source_field(big.shape, *ORIGIN, CELL_SIZE)
    flat = lx.linear_solve(
        lx.MatrixLinearOperator(big_matrix), -forcing[interior].reshape(-1)
    ).value
    return np.asarray(embed(flat, big.shape))


def plume_frame(direction: float) -> tuple[np.ndarray, np.ndarray]:
    """Distances along and across the wind from the source, per cell."""
    offset_x = mesh_x - big_x[ORIGIN[1]]
    offset_y = mesh_y - big_y[ORIGIN[0]]
    along = offset_x * np.cos(direction) + offset_y * np.sin(direction)
    across = -offset_x * np.sin(direction) + offset_y * np.cos(direction)
    return along, across


def width_at_1km(column: np.ndarray, direction: float) -> float:
    """√(∑ c y_c² / ∑ c) over the cells 900 to 1,100 m downwind."""
    along, across = plume_frame(direction)
    band = (along > 900.0) & (along < 1100.0)
    return float(np.sqrt((column[band] * across[band] ** 2).sum() / column[band].sum()))


expected_width = float(np.sqrt(2.0 * DIFFUSIVITY * 1000.0 / WIND_SPEED))
results["width_formula_m"] = expected_width
plumes: dict[str, np.ndarray] = {}
for angle in (0, 45):
    direction = np.deg2rad(angle)
    for name, scheme in SCHEMES.items():
        column = steady_plume(direction, scheme)
        plumes[f"{name}_{angle}"] = column
        results[f"width_{name}_{angle}deg_m"] = width_at_1km(column, direction)
        results[f"most_negative_{name}_{angle}deg"] = float(column.min() / column.max())
        along, _ = plume_frame(direction)
        results[f"upwind_mass_{name}_{angle}deg"] = float(
            column[interior][along[interior] < -CELL_SIZE / 2.0].sum() / column[interior].sum()
        )
# what first-order upwind adds: K_num = |u| h / 2 along each axis
results["numerical_diffusivity_aligned"] = WIND_SPEED * CELL_SIZE / 2.0
results["numerical_diffusivity_45deg_per_axis"] = float(
    WIND_SPEED * np.cos(np.pi / 4.0) * CELL_SIZE / 2.0
)
results["width_predicted_upwind_45deg_m"] = float(
    np.sqrt(
        2.0
        * (DIFFUSIVITY + results["numerical_diffusivity_45deg_per_axis"])
        * 1000.0
        / WIND_SPEED
    )
)
# mass per metre of plume is Q / U: the transect 1,020 m downwind, wind along the grid
transect = plumes["upwind_1_0"][:, ORIGIN[1] + 17]
results["line_density_ratio"] = float(transect.sum() * CELL_SIZE / (RATE / WIND_SPEED))
print({k: round(v, 4) for k, v in results.items() if k.startswith(("width", "upwind_m", "most"))})

# %% [markdown]
# ## 5 · Identities
#
# - ∇·∇ = ∇²: gridax's divergence of its gradient against its Laplacian.
# - A wide Laplacian, the centred difference of a centred difference, gives
#   zero on a checkerboard; the compact one does not.
# - The grid as a graph: with B the incidence matrix (one row per pair of
#   neighbours, −1 and +1), the Laplacian with closed walls is −BᵀB / h².
# - Mass: before the plume reaches the edge, the mass on the grid is Q t.

# %%
rng = np.random.default_rng(0)
random_field = jnp.asarray(rng.standard_normal(grid.shape))
grad_x, grad_y = gridax.gradient(random_field, grid)
div_grad = np.asarray(gridax.divergence(grad_x, grad_y, grid))
compact = np.asarray(gridax.laplacian(random_field, grid))
away = (slice(2, -2), slice(2, -2))
results["div_grad_minus_laplacian"] = float(
    np.abs(div_grad - compact)[away].max() / np.abs(compact)[away].max()
)


def wide_laplacian(field: np.ndarray, size: float) -> np.ndarray:
    """Centred difference of the centred difference: reads cells two away."""
    out = np.zeros_like(field)
    out[2:-2, 2:-2] = (
        field[2:-2, 4:] + field[2:-2, :-4] + field[4:, 2:-2] + field[:-4, 2:-2]
        - 4.0 * field[2:-2, 2:-2]
    ) / (2.0 * size) ** 2
    return out


rows, cols = np.indices(grid.shape)
checkerboard = np.where((rows + cols) % 2 == 0, 1.0, -1.0)
results["wide_laplacian_of_checkerboard"] = float(
    np.abs(wide_laplacian(checkerboard, CELL_SIZE)).max()
)
results["compact_laplacian_of_checkerboard_times_h2"] = float(
    np.abs(np.asarray(gridax.laplacian(jnp.asarray(checkerboard), grid)))[away].max()
    * CELL_SIZE**2
)

# incidence matrix of the grid graph: nodes are cells, edges join neighbours
node = np.arange(CELLS * CELLS).reshape(CELLS, CELLS)
pairs = np.concatenate(
    [
        np.stack([node[:, :-1].ravel(), node[:, 1:].ravel()], axis=1),
        np.stack([node[:-1, :].ravel(), node[1:, :].ravel()], axis=1),
    ]
)
incidence = np.zeros((pairs.shape[0], CELLS * CELLS))
incidence[np.arange(pairs.shape[0]), pairs[:, 0]] = -1.0
incidence[np.arange(pairs.shape[0]), pairs[:, 1]] = 1.0
graph_laplacian = -incidence.T @ incidence / CELL_SIZE**2
closed = tendency_matrix(lambda field: gridax.diffuse(field, grid, kappa=1.0), grid.shape)
results["graph_edges"] = float(pairs.shape[0])
results["graph_laplacian_minus_gridax"] = float(
    np.abs(graph_laplacian - np.asarray(closed)).max() * CELL_SIZE**2
)

# mass on the grid after 400 s (the plume has gone 1,600 m of the 2,700 m to the edge)
early, _ = run(jnp.zeros(grid.shape), source, STEP, 50)
mass = float(np.asarray(early)[interior].sum() * CELL_SIZE**2)
results["mass_over_rate_times_time"] = mass / (RATE * 50 * STEP)
results["mass_budget_defect"] = abs(mass / (RATE * 50 * STEP) - 1.0)
# the same budget with the source mid-grid, far from the upwind face, after 200 s
middle = source_field(grid.shape, 25, 25, CELL_SIZE)
central, _ = run(jnp.zeros(grid.shape), middle, STEP, 25)
central_mass = float(np.asarray(central)[interior].sum() * CELL_SIZE**2)
results["mass_budget_defect_source_mid_grid"] = abs(central_mass / (RATE * 25 * STEP) - 1.0)
print({k: results[k] for k in list(results)[-8:]})

# %% [markdown]
# ## 6 · The step
#
# Forward Euler with this stencil is stable when
# Δt ≤ 1 / (U / h + 4 K / h²): past it, the checkerboard grows.

# %%
limit = 1.0 / (WIND_SPEED / CELL_SIZE + 4.0 * DIFFUSIVITY / CELL_SIZE**2)
results["step_limit_s"] = float(limit)
histories: dict[float, np.ndarray] = {}
for step in (8.0, 9.0):
    final, history = run(jnp.zeros(grid.shape), source, step, 400)
    histories[step] = np.asarray(history)
    results[f"largest_value_over_steady_step_{int(step)}s"] = float(
        histories[step][-1] / steady.max()
    )
# growth per step of the unstable run, over its last 100 steps
results["growth_per_step_9s"] = float((histories[9.0][-1] / histories[9.0][-101]) ** 0.01)
# the worst mode's factor: 1 − 2 Δt (U / h + 4 K / h²)
results["growth_per_step_9s_predicted"] = float(abs(1.0 - 2.0 * 9.0 / limit))
print({k: results[k] for k in list(results)[-5:]})

# %% [markdown]
# ## 7 · The boundary
#
# The chapter card's solution takes its neighbours with `jnp.roll`, which
# wraps the grid: what leaves downwind comes back upwind. Here it is as the
# card has it (30 m cells, K = 20 m² s⁻¹, Δt = 2 s, 2,000 steps) on a 3 km
# square, next to the same stencil with an outflow boundary.

# %%
CARD_CELLS, CARD_SIZE, CARD_K, CARD_STEP, CARD_STEPS = 100, 30.0, 20.0, 2.0, 2000
card_source = jnp.zeros((CARD_CELLS, CARD_CELLS)).at[10, 50].set(RATE / CARD_SIZE**2)


def card_advection(conc, wind_speed, dx):
    return -wind_speed * (conc - jnp.roll(conc, 1, axis=0)) / dx


def card_diffusion(conc, diffusivity, dx):
    neighbours = sum(jnp.roll(conc, s, a) for s in (1, -1) for a in (0, 1))
    return diffusivity * (neighbours - 4 * conc) / dx**2


def card_step(conc, _):
    tendency_ = (
        card_advection(conc, WIND_SPEED, CARD_SIZE)
        + card_diffusion(conc, CARD_K, CARD_SIZE)
        + card_source
    )
    new = conc + CARD_STEP * tendency_
    return new, new.sum() * CARD_SIZE**2


_, wrapped_mass = jax.lax.scan(
    card_step, jnp.zeros_like(card_source), None, length=CARD_STEPS
)

card_grid = gridax.CartesianCGrid2D.from_interior(
    CARD_CELLS, CARD_CELLS, CARD_CELLS * CARD_SIZE, CARD_CELLS * CARD_SIZE
)
card_u, card_v = wind(card_grid, 0.0)
card_forcing = jnp.zeros(card_grid.shape).at[51, 11].set(RATE / CARD_SIZE**2)


def open_step(conc, _):
    conc = gridax.fill_ghosts(conc, card_grid, OPEN)
    tendency_ = (
        gridax.advect(conc, card_u, card_v, card_grid, scheme=Upwind(1), bc=OPEN)
        + gridax.diffuse(conc, card_grid, kappa=CARD_K, wall="open")
        + card_forcing
    )
    new = conc + CARD_STEP * tendency_
    return new, new[interior].sum() * CARD_SIZE**2


_, open_mass = jax.lax.scan(open_step, jnp.zeros(card_grid.shape), None, length=CARD_STEPS)
wrapped_mass, open_mass = np.asarray(wrapped_mass), np.asarray(open_mass)
card_time = CARD_STEP * CARD_STEPS
results["card_time_s"] = card_time
results["card_crossings"] = card_time * WIND_SPEED / (CARD_CELLS * CARD_SIZE)
results["wrapped_mass_kg"] = float(wrapped_mass[-1])
results["wrapped_mass_over_rate_times_time"] = float(wrapped_mass[-1] / (RATE * card_time))
results["open_mass_kg"] = float(open_mass[-1])
results["open_mass_change_last_100_steps"] = float(abs(open_mass[-1] / open_mass[-101] - 1.0))
results["wrapped_over_open_mass"] = float(wrapped_mass[-1] / open_mass[-1])
print({k: round(results[k], 4) for k in list(results)[-7:]})

# %% [markdown]
# ## Figures

# %%
fig, axes = plt.subplots(1, 3, figsize=(11, 3.4), constrained_layout=True)
labels = {
    "upwind_1": "advection, upwind 1",
    "centred_2": "advection, centred 2",
    "upwind_3": "advection, upwind 3",
    "diffusion": "diffusion",
}
for (name, label), marker in zip(labels.items(), "osd^", strict=True):
    axes[0].loglog(sizes, np.asarray(errors[name]) / errors[name][0], marker + "-", label=label)
axes[0].set_xticks(sizes, [f"{size:.0f}" for size in sizes])
axes[0].minorticks_off()
axes[0].set_xlabel("cell size h (m)")
axes[0].set_ylabel("error / error at 120 m")
axes[0].legend(frameon=False, fontsize=8)
axes[0].set_title("stencils against autodiff", fontsize=10)

extent = (big_x[1] - 30.0, big_x[-2] + 30.0, big_y[1] - 30.0, big_y[-2] + 30.0)
shown = plumes["upwind_1_45"][interior]
axes[1].imshow(shown, origin="lower", extent=extent, cmap="magma", vmax=shown.max() / 4.0)
axes[1].plot(big_x[ORIGIN[1]], big_y[ORIGIN[0]], "w+", ms=9)
axes[1].set_xlabel("x (m)")
axes[1].set_ylabel("y (m)")
axes[1].set_title("steady plume, wind at 45° (upwind 1)", fontsize=10)

across_axis = np.linspace(-700.0, 700.0, 281)
formula = (
    RATE
    / (WIND_SPEED * np.sqrt(2.0 * np.pi) * expected_width)
    * np.exp(-(across_axis**2) / (2.0 * expected_width**2))
)
axes[2].plot(across_axis, formula * 1e3, "k-", lw=1.0, label="formula")
for key, style, label in (
    ("upwind_1_0", "o", "upwind 1, wind along the grid"),
    ("upwind_1_45", "s", "upwind 1, wind at 45°"),
    ("upwind_3_45", "^", "upwind 3, wind at 45°"),
):
    angle = np.deg2rad(int(key.rsplit("_", 1)[1]))
    along, across = plume_frame(angle)
    band = (np.abs(along - 1000.0) < 45.0)[interior]
    axes[2].plot(
        across[interior][band], plumes[key][interior][band] * 1e3, style, ms=3, label=label
    )
axes[2].set_xlim(-700.0, 700.0)
axes[2].set_xlabel("distance across the wind (m)")
axes[2].set_ylabel("column mass (g m⁻²)")
axes[2].legend(
    frameon=False, fontsize=7, loc="upper center", bbox_to_anchor=(0.5, -0.22), ncol=2
)
axes[2].set_title("1 km downwind", fontsize=10)
fig.savefig(FIG / "stencils.svg", metadata={"Date": None})
plt.close(fig)

fig, axes = plt.subplots(1, 2, figsize=(8.4, 3.4), constrained_layout=True)
for step, history in histories.items():
    axes[0].semilogy(np.arange(1, history.size + 1), history / steady.max(), label=f"Δt = {step:.0f} s")
axes[0].axhline(1.0, color="0.6", lw=0.8)
axes[0].set_xlabel("step")
axes[0].set_ylabel("largest value / steady peak")
axes[0].legend(frameon=False, fontsize=8)
axes[0].set_title(f"the step limit is {limit:.1f} s", fontsize=10)
times = CARD_STEP * np.arange(1, CARD_STEPS + 1)
axes[1].plot(times, wrapped_mass, label="wrap-around (the card)")
axes[1].plot(times, open_mass, label="outflow")
axes[1].plot(times, RATE * times, "k:", lw=0.8, label="rate × time")
axes[1].set_xlabel("time (s)")
axes[1].set_ylabel("methane on the grid (kg)")
axes[1].legend(frameon=False, fontsize=8)
axes[1].set_title("the boundary decides the budget", fontsize=10)
fig.savefig(FIG / "stepping.svg", metadata={"Date": None})
plt.close(fig)

# %%
with (FIG / "results.json.tmp").open("w") as handle:
    json.dump({k: results[k] for k in sorted(results)}, handle, indent=2)
    handle.write("\n")
(FIG / "results.json.tmp").replace(FIG / "results.json")
