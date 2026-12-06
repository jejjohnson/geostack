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
# # Sentinel-1 terrain correction against OPERA RTC-S1, run
#
# This notebook runs the stack's whole SAR chain on one real scene over steep relief and compares its terrain-flattened γ⁰ with an independent product. It is step S7 of the [SAR geocoding design](../docs/design/sar_geocoding.md) and closes jejjohnson/geostack#380. The design's prototype could not test the area projection, because its synthetic β⁰ came from the same area model it inverts; a real scene and a product made by another processor can.
#
# - **Scene.** Sentinel-1A IW GRDH `S1A_IW_GRDH_1SDV_20240806T015404_20240806T015429_055086_06B638`, an ascending pass (relative orbit 64, datatake 439864) over Mount Rainier, Washington, read from Microsoft Planetary Computer. Mount Rainier rises from about 600 m to 4,400 m inside a 20 km window, and OPERA RTC-S1 covers North America, not the Alps.
# - **Reference.** The OPERA RTC-S1 bursts `T064-135596-IW1` and `T064-135597-IW1` of the same datatake, from ASF: their γ⁰ VV and their layover and shadow mask, on OPERA's 30 m UTM grid (EPSG:32610).
# - **DEM.** Copernicus GLO-30, heights above EGM2008, from Planetary Computer.
#
# The inputs are fetched outside this notebook by `scripts/fetch_sar_terrain_correction.py` (the DVC stage `sar_terrain_correction_data`), and every setting is in `configs/sar_terrain_correction.yaml`. The DVC stage `sar_terrain_correction` runs this notebook as a script: it writes the metrics to `results/metrics/sar_terrain_correction.json` and the figures to `docs/images/sar_terrain_correction/`, and every number quoted in the text below is one of those metrics.
#
# 1. the GRD window as a minimal SAFE folder, and a check of its geometry against the product's own geolocation grid (stage 1);
# 2. the DEM on OPERA's grid (stage 2);
# 3. `geoops.geom.TerrainCorrect`, at its default facet size and with one facet per DEM cell (stage 3);
# 4. the γ⁰ difference against OPERA in dB (stage 4);
# 5. the layover and shadow masks against OPERA's (stage 5);
# 6. the offset between the two maps (stage 6).
#
# **What is not compared.** The issue also asked for SNAP's terrain-corrected output. SNAP is a Java toolbox, and installing it on the shared VM this ran on was not allowed, so SNAP is out of scope here.
#
# **Why some difference is expected.** OPERA starts from the SLC bursts, not from the GRD, and multilooks them itself, so its speckle and its resolution differ from the GRD's. It removes thermal noise, which `TerrainCorrect` leaves out. It uses ISCE3's area projection, which rasterises each DEM cell's projected polygon, where `TerrainCorrect` spreads point-sampled facets bilinearly, and it handles the DEM in its own way (its own interpolation onto a geogrid and its own geoid conversion). Neither product applies the sub-pixel corrections of the geocoding guide in the same way.

# %%
from __future__ import annotations

import json
import warnings
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import geoops as gz  # noqa: E402
import geoproducts  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import radiomax.sar as rsar  # noqa: E402
import rasterio  # noqa: E402
import yaml  # noqa: E402
from geoarray import Grid  # noqa: E402
from geoarray.coords import Vertical  # noqa: E402
from geophysix.earth import geodetic_to_ecef  # noqa: E402
from pyproj import Transformer  # noqa: E402

# the measurement GeoTIFF of the SAFE window carries no georeferencing, by design
warnings.filterwarnings("ignore", category=rasterio.errors.NotGeoreferencedWarning)

root = Path.cwd()
while not (root / "myst.yml").exists() and root != root.parent:
    root = root.parent
CFG = yaml.safe_load((root / "configs" / "sar_terrain_correction.yaml").read_text())
RAW = root / "data" / "raw" / "sar_terrain_correction"
FIG = root / "docs" / "images" / "sar_terrain_correction"
FIG.mkdir(parents=True, exist_ok=True)
METRICS = root / "results" / "metrics" / "sar_terrain_correction.json"
metrics: dict[str, float] = {}


def save(fig: plt.Figure, name: str) -> None:
    fig.savefig(FIG / name, dpi=110, bbox_inches="tight", metadata={"Software": None})


# %% [markdown]
# ## 1 The GRD window
#
# `geoproducts.sentinel1.read_grd` reads a whole SAFE product and builds its calibration tables at every pixel, about 20 GB for a full IW scene, and it needs the annotation to describe the measurement it reads. So the fetch script writes a minimal SAFE folder that holds only a window of the scene: a windowed read of the measurement COG, and the product, calibration and noise annotations with the fields `read_grd` reads rewritten for the window (the image size, the first and last line times, the first column's slant-range time, the constant term of the slant-to-ground polynomials, and the line and pixel of every geolocation tie point and calibration vector). The rewritten fields are listed in `provenance.json` beside the data.
#
# The check of that rewrite is the product's own geolocation grid: radiomax's `radar_coordinates` should put each tie point, from its latitude, longitude and height, at the line and column the annotation gives it.

# %%
safe = next(RAW.glob("*.SAFE"))
annotation, swath, calibration = geoproducts.sentinel1.read_grd(
    safe, pol=CFG["scene"]["pol"]
)
provenance = json.loads((RAW / "provenance.json").read_text())
print("GRD window (lines, columns):", swath.data.shape, "from", provenance["grd"]["window"])

tie = annotation.tie_points
lines, columns = annotation.shape
inside = (tie["line"] >= 0) & (tie["line"] < lines) & (tie["column"] >= 0) & (
    tie["column"] < columns
)
target = np.stack(
    geodetic_to_ecef(tie["lon"][inside], tie["lat"][inside], tie["height"][inside]),
    axis=-1,
)
line, column = rsar.radar_coordinates(target, annotation)
metrics["tie_points_in_window"] = int(inside.sum())
metrics["tie_point_line_error_max_px"] = float(np.abs(line - tie["line"][inside]).max())
metrics["tie_point_column_error_max_px"] = float(
    np.abs(column - tie["column"][inside]).max()
)
print(
    f"{inside.sum()} tie points: |Δline| ≤ {metrics['tie_point_line_error_max_px']:.3f}, "
    f"|Δcolumn| ≤ {metrics['tie_point_column_error_max_px']:.4f} pixels"
)

# %% [markdown]
# ## 2 The DEM on OPERA's grid
#
# Both products are compared on OPERA's grid: 30 m UTM zone 10N cells, whose edges sit on multiples of 30 m. `TerrainCorrect` returns its products on the DEM's grid, so the DEM is resampled onto OPERA's grid first, grown by a margin on every side so that terrain nearer the sensor can cast shadow into the window; the products are then cropped back to the window, where they line up with OPERA's cells one for one. The resampling is bilinear, through `geoops.geom.Reproject` onto a `geoarray.Grid`. The heights stay above EGM2008, labelled as such, and `TerrainCorrect` converts them to ellipsoidal heights itself (`ToEllipsoidal`).

# %%
dem_path = RAW / "dem.tif"
with rasterio.open(dem_path) as src:
    dem_bounds = tuple(src.bounds)
dem = gz.io.ReadBounds(src=dem_path, bounds=dem_bounds)()
dem = dem.with_attrs(
    vertical=Vertical(kind="height", units="m", positive="up", datum=CFG["dem"]["datum"])
)

opera_files = {
    layer: [RAW / "opera" / f"{g}_{layer}.tif" for g in CFG["opera"]["granules"]]
    for layer in CFG["opera"]["layers"]
}
with rasterio.open(opera_files["VV"][0]) as src:
    opera_transform, opera_shape = src.transform, src.shape
step = CFG["window"]["pixel_m"]
margin = int(round(CFG["dem"]["margin_m"] / step))
grid = Grid(
    (step, 0.0, opera_transform.c - margin * step, 0.0, -step, opera_transform.f + margin * step),
    CFG["window"]["crs"],
    (opera_shape[0] + 2 * margin, opera_shape[1] + 2 * margin),
)
dem_utm = gz.geom.Reproject(target=grid, resampling="bilinear")(dem)
heights = np.asarray(dem_utm.data)[0, margin:-margin, margin:-margin]
metrics["dem_height_min_m"] = float(np.nanmin(heights))
metrics["dem_height_max_m"] = float(np.nanmax(heights))
print("DEM on OPERA's grid with the margin:", dem_utm.shape, "window heights",
      f"{metrics['dem_height_min_m']:.0f} to {metrics['dem_height_max_m']:.0f} m")

# %% [markdown]
# ## 3 Terrain correction
#
# `TerrainCorrect` geocodes the GRD onto the DEM's grid and flattens it by Small's area projection: each DEM cell is split into facets, the adjoint of the geocoding read-out spreads each facet's projected area $a \cos\theta_\mathrm{loc}$ over the radar pixels that see it, and $\gamma^0_T = H(\beta^0 A_\beta / A_\gamma)$ reads the ratio back onto the grid. By default (`upsample=None`) the facets are made no larger than the radar grid, which for a 30 m DEM against 10 m GRD pixels splits each cell 3 × 3; `upsample=1` keeps one facet per DEM cell, nine times fewer.

# %%
products = {}
for name, upsample in (
    ("default", CFG["correct"]["upsample_default"]),
    ("coarse", CFG["correct"]["upsample_coarse"]),
):
    correct = gz.geom.TerrainCorrect(
        dem=dem_utm,
        annotation=annotation,
        calibration=calibration,
        scheme=CFG["correct"]["scheme"],
        upsample=upsample,
    )
    out = np.asarray(correct(swath).data)[:, margin:-margin, margin:-margin]
    products[name] = {"gamma0": out[0], "incidence": out[1], "mask": out[2]}
    print(name, "upsample =", upsample, "→", out.shape)

# %% [markdown]
# ## 4 γ⁰ against OPERA
#
# OPERA's two bursts share its grid, so the mosaic takes the first burst's value where it has one and the second's elsewhere. A pixel enters the comparison where both products have a positive γ⁰ and neither masks it (OPERA's mask is 0 and ours is 0); the difference is $\Delta = 10 \log_{10}(\gamma^0_\mathrm{stack} / \gamma^0_\mathrm{OPERA})$ in dB. The spread is given as the standard deviation and as a robust σ, 1.4826 times the median absolute deviation, since speckle makes the tails heavy.

# %%
def read(path: Path) -> np.ndarray:
    with rasterio.open(path) as src:
        return src.read(1)


vv = [read(p) for p in opera_files["VV"]]
masks = [read(p) for p in opera_files["mask"]]
opera_gamma0 = np.where(np.isfinite(vv[0]), vv[0], vv[1])
opera_mask = np.where(masks[0] != 255, masks[0], masks[1])
floor = CFG["compare"]["gamma0_floor"]


def compare(ours: dict[str, np.ndarray]) -> tuple[np.ndarray, np.ndarray]:
    """The comparison's pixels and their dB differences."""
    valid = (
        np.isfinite(ours["gamma0"]) & (ours["gamma0"] > floor)
        & np.isfinite(opera_gamma0) & (opera_gamma0 > floor)
        & (ours["mask"] == 0) & (opera_mask == 0)
    )
    return valid, 10 * np.log10(ours["gamma0"][valid] / opera_gamma0[valid])


for name, ours in products.items():
    valid, diff = compare(ours)
    mad = np.median(np.abs(diff - np.median(diff)))
    p5, p25, p75, p95 = np.percentile(diff, [5, 25, 75, 95])
    db_ours = 10 * np.log10(ours["gamma0"][valid])
    db_opera = 10 * np.log10(opera_gamma0[valid])
    metrics.update({
        f"{name}_pixels": int(valid.sum()),
        f"{name}_pixel_fraction": float(valid.mean()),
        f"{name}_median_db": float(np.median(diff)),
        f"{name}_mean_db": float(diff.mean()),
        f"{name}_std_db": float(diff.std()),
        f"{name}_robust_sigma_db": float(1.4826 * mad),
        f"{name}_p5_db": float(p5),
        f"{name}_p25_db": float(p25),
        f"{name}_p75_db": float(p75),
        f"{name}_p95_db": float(p95),
        f"{name}_correlation_db": float(np.corrcoef(db_ours, db_opera)[0, 1]),
    })
    print(
        f"{name:8s} n = {valid.sum():6d}  median {np.median(diff):+.3f} dB  "
        f"σ {diff.std():.3f} dB  robust σ {1.4826 * mad:.3f} dB  "
        f"5–95 % [{p5:+.2f}, {p95:+.2f}] dB  r(dB) {metrics[f'{name}_correlation_db']:.3f}"
    )

# %%
lo, hi = CFG["compare"]["histogram_range_db"]
bins = np.linspace(lo, hi, CFG["compare"]["histogram_bins"] + 1)
fig, ax = plt.subplots(figsize=(7, 3.6))
for name, colour in (("default", "#1d6bb5"), ("coarse", "#a85d00")):
    _, diff = compare(products[name])
    upsample = "default facets" if name == "default" else "one facet per cell"
    ax.hist(diff, bins=bins, histtype="step", lw=1.6, color=colour, density=True,
            label=f"{upsample}: median {np.median(diff):+.2f} dB")
ax.axvline(0.0, color="0.4", lw=0.8)
ax.set_xlabel("10 log₁₀(γ⁰ stack / γ⁰ OPERA)  [dB]")
ax.set_ylabel("density")
ax.set_title("γ⁰ VV difference against OPERA RTC-S1, pixels neither product masks")
ax.legend(frameon=False, loc="upper left")
save(fig, "difference_histogram.png")
plt.show()

# %%
vmin, vmax = CFG["compare"]["map_range_db"]
ours = products["default"]
both = np.isfinite(ours["gamma0"]) & np.isfinite(opera_gamma0)
diff_map = np.where(both & (ours["gamma0"] > floor) & (opera_gamma0 > floor),
                    10 * np.log10(np.where(both, ours["gamma0"] / opera_gamma0, 1.0)), np.nan)
extent = (
    opera_transform.c, opera_transform.c + opera_shape[1] * step,
    opera_transform.f - opera_shape[0] * step, opera_transform.f,
)
fig, axes = plt.subplots(1, 3, figsize=(15, 5), sharex=True, sharey=True)
for ax, image, title in (
    (axes[0], 10 * np.log10(ours["gamma0"]), "stack: TerrainCorrect γ⁰ VV"),
    (axes[1], 10 * np.log10(opera_gamma0), "OPERA RTC-S1 γ⁰ VV"),
):
    shown = ax.imshow(image, vmin=vmin, vmax=vmax, cmap="gray", extent=extent)
    ax.set_title(title)
fig.colorbar(shown, ax=axes[:2], shrink=0.8, label="γ⁰ [dB]")
shown = axes[2].imshow(diff_map, vmin=lo, vmax=hi, cmap="RdBu_r", extent=extent)
axes[2].set_title("difference, stack − OPERA")
fig.colorbar(shown, ax=axes[2], shrink=0.8, label="[dB]")
for ax in axes:
    ax.set_xlabel("easting, UTM 10N [m]")
    ax.ticklabel_format(style="plain")
    ax.tick_params(axis="x", labelrotation=30)
axes[0].set_ylabel("northing [m]")
save(fig, "gamma0_maps.png")
plt.show()

# %% [markdown]
# ## 5 Layover and shadow
#
# Both masks follow ISCE3's convention: 1 shadow, 2 layover, 3 both. The comparison runs over pixels both masks cover (OPERA's mask is not 255 and ours is finite). For each of layover and shadow it gives each product's share of flagged pixels, the share of OPERA's flagged pixels that the stack also flags, and the share of the stack's that OPERA also flags; the overall agreement is the share of pixels whose class is the same in both.

# %%
for name, ours in products.items():
    covered = np.isfinite(ours["mask"]) & (opera_mask != 255)
    stack_bits = np.where(covered, ours["mask"], 0).astype(np.uint8)
    opera_bits = np.where(covered, opera_mask, 0).astype(np.uint8)
    metrics[f"{name}_mask_agreement"] = float(
        (stack_bits[covered] == opera_bits[covered]).mean()
    )
    for bit, label in ((2, "layover"), (1, "shadow")):
        s = (stack_bits & bit).astype(bool) & covered
        o = (opera_bits & bit).astype(bool) & covered
        metrics[f"{name}_{label}_fraction_stack"] = float(s.sum() / covered.sum())
        metrics[f"{name}_{label}_fraction_opera"] = float(o.sum() / covered.sum())
        metrics[f"{name}_{label}_opera_flagged_by_stack"] = float((s & o).sum() / max(o.sum(), 1))
        metrics[f"{name}_{label}_stack_flagged_by_opera"] = float((s & o).sum() / max(s.sum(), 1))
    print(
        f"{name:8s} agreement {metrics[f'{name}_mask_agreement']:.3f}; layover "
        f"{metrics[f'{name}_layover_fraction_stack']:.3f} (stack) vs "
        f"{metrics[f'{name}_layover_fraction_opera']:.3f} (OPERA), "
        f"{metrics[f'{name}_layover_opera_flagged_by_stack']:.3f} of OPERA's found, "
        f"{metrics[f'{name}_layover_stack_flagged_by_opera']:.3f} of ours confirmed; shadow "
        f"{metrics[f'{name}_shadow_fraction_stack']:.4f} vs {metrics[f'{name}_shadow_fraction_opera']:.4f}, "
        f"{metrics[f'{name}_shadow_opera_flagged_by_stack']:.3f} found, "
        f"{metrics[f'{name}_shadow_stack_flagged_by_opera']:.3f} confirmed"
    )

# %%
ours = products["default"]
covered = np.isfinite(ours["mask"]) & (opera_mask != 255)
stack_lay = (np.where(covered, ours["mask"], 0).astype(np.uint8) & 2).astype(bool)
opera_lay = (np.where(covered, opera_mask, 0).astype(np.uint8) & 2).astype(bool)
stack_sha = (np.where(covered, ours["mask"], 0).astype(np.uint8) & 1).astype(bool)
opera_sha = (np.where(covered, opera_mask, 0).astype(np.uint8) & 1).astype(bool)
category = np.full(opera_shape, np.nan)
category[covered] = 0
category[stack_lay & ~opera_lay] = 1
category[~stack_lay & opera_lay] = 2
category[stack_lay & opera_lay] = 3
category[(stack_sha | opera_sha) & covered] = 4
colours = matplotlib.colors.ListedColormap(["#f2f2f2", "#1d6bb5", "#b02e74", "#2b7a30", "#222222"])
fig, ax = plt.subplots(figsize=(6.5, 6))
ax.imshow(category, cmap=colours, vmin=-0.5, vmax=4.5, extent=extent, interpolation="nearest")
handles = [
    matplotlib.patches.Patch(color=c, label=t)
    for c, t in zip(
        colours.colors,
        ["neither", "layover: stack only", "layover: OPERA only", "layover: both",
         "shadow: either"], strict=True,
    )
]
ax.legend(handles=handles, loc="lower left", fontsize=8, framealpha=0.9)
ax.set_title("Layover and shadow: stack (default facets) against OPERA")
ax.set_xlabel("easting, UTM 10N [m]")
ax.set_ylabel("northing [m]")
ax.ticklabel_format(style="plain")
ax.tick_params(axis="x", labelrotation=30)
save(fig, "layover_shadow_masks.png")
plt.show()

# %% [markdown]
# ## 6 Offset between the two maps
#
# A systematic range offset would bring in the static troposphere correction (open question SG-O5 of the design). `geoops.geom.PhaseAlign` estimates the sub-pixel shift that moves the stack's γ⁰ map in dB onto OPERA's, by phase cross-correlation with masked and missing pixels set to the mean. The shift is split into its ground-range and azimuth components with the direction in which the GRD's column grows, fitted to the geolocation tie points on the window's map grid.

# %%
def db_where(gamma0: np.ndarray, keep: np.ndarray) -> np.ndarray:
    return np.where(keep & (gamma0 > floor), 10 * np.log10(np.where(gamma0 > floor, gamma0, 1.0)), np.nan)


ours = products["default"]
keep = (ours["mask"] == 0) & (opera_mask == 0)
shift_y, shift_x, _ = gz.geom.PhaseAlign(
    upsample_factor=CFG["compare"]["shift_upsample"], apply=False
)(db_where(ours["gamma0"], keep), db_where(opera_gamma0, keep))
east, north = shift_x * step, -shift_y * step

to_map = Transformer.from_crs("EPSG:4326", CFG["window"]["crs"], always_xy=True)
x, y = to_map.transform(tie["lon"], tie["lat"])
near = np.hypot(x - x.mean(), y - y.mean()) < 60_000.0
design = np.stack([x[near], y[near], np.ones(near.sum())], axis=-1)
gradient = np.linalg.lstsq(design, tie["column"][near], rcond=None)[0][:2]
range_dir = gradient / np.linalg.norm(gradient)
azimuth_dir = np.array([-range_dir[1], range_dir[0]])
metrics["shift_east_m"] = float(east)
metrics["shift_north_m"] = float(north)
metrics["shift_ground_range_m"] = float(np.dot([east, north], range_dir))
metrics["shift_azimuth_m"] = float(np.dot([east, north], azimuth_dir))
print(
    f"shift moving the stack onto OPERA: east {east:+.1f} m, north {north:+.1f} m; "
    f"ground range {metrics['shift_ground_range_m']:+.1f} m, azimuth "
    f"{metrics['shift_azimuth_m']:+.1f} m (range direction "
    f"({range_dir[0]:+.3f}, {range_dir[1]:+.3f}) east, north)"
)

# %%
METRICS.parent.mkdir(parents=True, exist_ok=True)
METRICS.write_text(json.dumps({k: round(v, 6) for k, v in metrics.items()}, indent=2) + "\n")
print(json.dumps({k: round(v, 4) for k, v in metrics.items()}, indent=2))

# %% [markdown]
# ## What the run shows
#
# Every number here is a key of `results/metrics/sar_terrain_correction.json`, printed above.
#
# - **The SAFE window is sound.** The 8 geolocation tie points inside the window land within 0.163 lines and 0.0031 columns of where the annotation puts them, so the rewritten annotation describes the window it holds.
# - **γ⁰ agrees with OPERA to +0.38 dB in the median** (the issue's acceptance number), over 366,027 pixels that neither product masks, 82 % of the window. The spread is a standard deviation of 1.36 dB and a robust σ of 1.13 dB; 90 % of the differences lie between −1.57 and +2.73 dB, and the two maps in dB correlate at 0.936.
# - **Facets as small as the radar grid matter.** With one facet per DEM cell (`upsample=1`) the median is +0.24 dB but the spread grows to a standard deviation of 1.79 dB and a robust σ of 1.61 dB, and the correlation falls to 0.885. The default facets, nine per DEM cell here, give the closer product.
# - **The bias is not uniform.** The difference map is redder where γ⁰ is low, on the dark slopes facing away from the sensor. OPERA removes thermal noise and `TerrainCorrect` does not, which would raise the stack's γ⁰ most where the signal is weakest; this run does not test that explanation.
# - **The masks agree on 96.8 % of the pixels.** The stack flags layover on 16.9 % of the window and OPERA on 15.0 %; the stack finds 95.8 % of OPERA's layover pixels, and OPERA confirms 85.2 % of the stack's, so the stack's layover is slightly wider, mostly at the edges of OPERA's patches. Shadow is rare on this pass (0.11 % in each), and the two agree on 74.0 % of OPERA's shadow pixels. With one facet per cell the layover shrinks to 14.6 % and the agreement is 97.7 %.
# - **No range offset is measurable.** The shift that moves the stack's map onto OPERA's is −1.5 m in ground range and +0.3 m in azimuth, at or below `PhaseAlign`'s step of 1.5 m (30 m cells, 20 times upsampled). The static troposphere delay, 3 to 4 m of one-way range (SG-O5), is below what this comparison at 30 m posting resolves.
