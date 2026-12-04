---
title: "How is the code packaged, and what does its data know?"
subtitle: "GeoStack · background · code organisation · the two axes"
short_title: "Kinds and roles"
description: "Code in the stack is packaged as one of three kinds (a function, a Module or an Operator), and each kind can work on one of three kinds of data (a plain array, a named array or a carrier). This page gives the problem the two axes solve, the objects in symbols, each axis with a worked example on one EMIT methane plume, one vocabulary per axis, and the four rules and three invariants that follow."
label: bg-kinds-and-roles
date: "2026-12-04"
keywords: [kinds, function, Module, Operator, plain array, named array, carrier, GeoArray, DimArray, layers, tiers, vocabulary]
---

+++ {"part": "abstract"}

How code in the stack is packaged (function, Module, Operator) and what data it sees (array, named array, carrier) are two separate axes. This page holds the problem they solve, the objects in symbols, each axis with a worked example on one methane plume in an EMIT scene, one vocabulary per axis, and the rules that follow from them. The role each name plays in its library's API, from structures up to recipes, is on the [role ladder](#bg-role-ladder), and the [trace-gas example](#bg-role-ladder-trace-gas) climbs that ladder on the same plume.

+++

:::{important} TL;DR: two axes, four rules, three invariants
- **Two ideas carry the stack.** A function of arrays, $\vect{y} = f(\vect{x}, \vect{u}; \gvect{\theta})$, and an Operator that lifts it onto geographic data, $\mathcal{S}[f; \gvect{\theta}](\vect{x}_\text{geo}; \mathrm{cfg})$. Everything else is bookkeeping about what the data knows and where the settings live.
- **The data axis says what $\vect{x}$ knows.** A plain array knows its shape; a named array also knows which axis is which; a carrier also knows where each pixel is and which pixels are missing.
- **The kind axis says how $f$ is packaged.** A function takes its parameters on every call; a Module builds its state once, outside `jit`, and then calls purely; an Operator unwraps a carrier, calls $f$ on plain arrays and rewraps.
- **The fixes split cleanly.** Axes by position, lost georeference, mismatched grids and nodata are problems of the data; maths locked in a container, setup that cannot be traced and pipelines held together by scripts are problems of how the code is packaged.
- **Three invariants hold everywhere.** Arrays go everywhere; carriers stop at GeoStack; configs stop at Operators.
:::

(bg-kinds-and-roles-example)=
## The running example

::::{admonition} Running example: **A methane plume in one EMIT scene**
:class: seealso
An orthorectified EMIT scene over an oil and gas field in the Permian Basin: $N_\text{band} = 285$ bands from 381 to 2493 nm, and $N_\text{row} \times N_\text{col}$ pixels of 60 m on a UTM grid. A matched filter turns its radiance into a methane enhancement in ppm m; a threshold and connected components mask the plume; the integrated mass enhancement and an ERA5 wind give the emission rate. Its dimension names follow geoarray, `("band", "y", "x")`; the sizes are written $N_\text{row}$ and $N_\text{col}$ so that $\vect{y}$ stays the output of a function.

:::{table} The scene and the settings the sketches on this page use.
:label: tbl-kinds-and-roles-example
| Quantity | Symbol | Value | Unit |
|---|---|---|---|
| Bands, from 381 to 2493 nm | $N_\text{band}$ | 285 | — |
| Pixels in the sketches | $N_\text{row} \times N_\text{col}$ | 256 × 256 | pixels of 60 m |
| Grid | $\op{crs}$ | UTM zone 13N (EPSG:32613) | — |
| Fill value | $x_\text{fill}$ | −9999 | the field's |
| Spectral window of the filter | — | 2122 to 2488 | nm |
| Wind | $\vect{v}_\text{geo}$ | ERA5 10 m wind speed, 0.25° grid | m s⁻¹ |
:::
::::

(bg-kinds-and-roles-problem)=
## The problem: why geo code is hard to write well

Take one running example: a methane plume in an EMIT hyperspectral scene over an oil and gas field. A matched filter turns the radiance into a methane enhancement, the plume is masked, and its emission rate comes from the mass of methane in the plume and the wind. Every step of it can go wrong in a way that raises no error.

:::{table} Seven ways the running example goes wrong without an error, and what fixes each.
:label: tbl-kinds-and-roles-problem
| Problem | What goes wrong, silently | What fixes it |
|---|---|---|
| Axes by position | EMIT's radiance file stores `(downtrack, crosstrack, band)`, which is `(y, x, band)`; geoarray and most operators expect `(band, y, x)`. `mean(axis=0)`, meant as the scene's mean spectrum, averages down the rows instead and returns an array of a plausible size. | **named array**: dims by name, `mean(("y", "x"))` |
| Lost georeference | The radiance comes in sensor geometry, with its geolocation in a separate lookup table. Orthorectify it by hand, or crop the bare array, `np.asarray(scene)[..., 100:164, 100:164]`, and the transform no longer matches the pixels: the crop claims to start at the scene's corner, and the plume is attributed to a facility kilometres away. | **carrier**: slicing and cropping move the transform with the data |
| Mismatched grids | The wind for the emission rate comes from ERA5 on a 0.25° grid, the enhancement on a 60 m UTM grid. Index the wind array with the plume's pixel indices and you read the wind somewhere else on Earth, with no error as long as the indices fit. | **carrier**: `require_grid_match` refuses; values on another grid are read at coordinates (`interp_at`) |
| Nodata | A radiance fill of `-9999` enters the background mean and covariance as if it were data, and biases the filter over the whole scene, not only where it sits. | **carrier**: `fill_value` and `valid_mask` |
| Maths locked in a container | The matched filter written against xarray can't run on a GeoArray, and neither can be jitted: a CRS is not something JAX can trace. Each container gets its own copy of the algorithm. | **function** and **Module** on plain arrays; the container is unwrapped outside them |
| Setup that can't be traced | The background statistics (a mean, a shrunk covariance from scikit-learn, a solve with it) are refitted on every call, or forced under `jit` where they fail. | **Module**: fit once at `fit`, call jittably after |
| Pipelines held together by scripts | The chain from radiance to emission rate lives in one notebook; its settings (spectral window, threshold, wind source) can't be saved, swept or rerun exactly. | **Operator**: config round-trip, `\|`, `Graph` |
:::

The fixes split cleanly. The first four problems are about the **data**; the last three are about how the **code** is packaged. That is why the stack has two axes.

(bg-kinds-and-roles-objects)=
## The objects, in symbols

The whole stack rests on two ideas: **a function of arrays**, $\vect{y} = f(\vect{x}, \vect{u}; \gvect{\theta})$, and **an Operator that lifts that function onto geographic data**, $\mathcal{S}[f; \gvect{\theta}](\vect{x}_\text{geo}; \mathrm{cfg})$. Everything else is bookkeeping about what the data knows and where the settings live. The symbols, each defined in full with its shape in the sections below:

- $\vect{x}$: the data as a plain array of numbers; $\vect{y}$: the array the function returns.
- $\vect{u}$: what the function needs to know about where the data sits, as plain arrays or numbers: pixel areas, a transform, the air-mass factor of the sun and view angles, the methane absorption at each band's wavelength. It is read off the data, never fitted.
- $\gvect{\theta} \in \mathbb{R}^{D_\theta}$: the function's parameters, set when the Operator is built and constant over a call (a matched filter's background statistics when they are given, the wind speed of an emission estimate).
- $f$: the function itself, which sees only $\vect{x}$, $\vect{u}$ and $\gvect{\theta}$.
- $\vect{x}_\text{geo}$: the same data as a carrier, the array together with its axis names, coordinates and georeference.
- $\mathrm{cfg}$: the Operator's config, names and settings only (which bands, which spectral window, the units, the fill policy), so it round-trips through JSON.
- $\mathcal{S}[f; \gvect{\theta}]$: the Operator built from $f$ and $\gvect{\theta}$; called on a carrier with config $\mathrm{cfg}$, it unwraps, calls $f$, and rewraps. Written $\mathcal{S}[f]$ when $\gvect{\theta}$ is empty.

Two axes follow from those ideas: what the data knows ($\vect{x}$ or $\vect{x}_\text{geo}$), and how the code is packaged ($f$, a Module, or $\mathcal{S}[f; \gvect{\theta}]$).

(bg-kinds-and-roles-data)=
## The data axis: what $\vect{x}$ knows

(bg-kinds-and-roles-plain)=
### ▦ Plain array

A block of numbers with a shape and nothing else:

$$ \vect{x} \in \mathbb{R}^{N_1 \times \ldots \times N_{N_\text{ax}}} $$ (eq-kinds-and-roles-plain)

where:

- $N_\text{ax}$: the number of axes; $q = 1, \ldots, N_\text{ax}$ indexes them.
- $N_q$: the length of axis $q$.

**Example.** The scene is $\vect{x} \in \mathbb{R}^{N_\text{band} \times N_\text{row} \times N_\text{col}}$, so $N_\text{ax} = 3$. Which axis is the band is a convention the code has to remember. EMIT's radiance file stores `(y, x, band)` and geoarray `(band, y, x)`; a mean over axis 0 meant as the mean spectrum averages down the rows instead, and runs without an error.

**In code**, a NumPy or JAX array. Its axis order lives in a jaxtyping annotation and in each einx pattern, so the convention is written down at every call, but nothing checks it against the data: a scene read as `(y, x, band)` passes the same call and averages over the wrong axes.

:::{note} Reading the sketches
Each block opens with a `# Shapes:` line naming its dimensions; the column on the right tracks shapes, `(B, R, C) → (B,)`, in those letters. A call into the stack has a marker above it: `# today (pkg)` ships now, `# proposed (pkg)` does not yet, and `# user` is a function or class this page defines. The equation it computes sits above each line.
:::

```{code-block} python
:caption: The mean spectrum of a plain array: the axis names live only in the einx pattern, and nothing checks them against the data.
:label: code-kinds-and-roles-plain
import einx
import jax.numpy as jnp
import numpy as np
from jaxtyping import Array, Float

# Shapes: B = N_band = 285 bands; R × C = N_row × N_col = 256 × 256 pixels


def mean_spectrum(radiance: Float[Array, "band y x"]) -> Float[Array, " band"]:
    """Mean radiance spectrum of a scene, averaged over its pixels.

        x̄_c = (1 / R C) ∑_ij x_cij

    Algorithm:
        1. Average over the axes the pattern names y and x.

    Args:
        radiance: x, the scene, with the band axis first.

    Returns:
        x̄, one value per band. Nothing checks that the band axis really is
        first: a (y, x, band) array gives a wrong answer and no error.
    """
    # x̄_c = (1 / R C) ∑_ij x_cij; the axis names live in this pattern only
    spectrum = einx.mean("band [y x]", radiance)        # (B, R, C) → (B,)
    return spectrum


# x ∈ ℝ^(B × R × C): a crop of an EMIT scene, on the host
radiance = np.zeros((285, 256, 256), dtype=np.float32)  # → (B, R, C)
# the same numbers on the device
scene = jnp.asarray(radiance)                           # (B, R, C) → (B, R, C)
# user
# x̄
spectrum = mean_spectrum(scene)                         # (B, R, C) → (B,)
```

(bg-kinds-and-roles-named)=
### ▤ Named array

The same numbers with a name $d_q$ and a coordinate vector $\vect{s}_q$ for each axis:

$$ \vect{x}_\text{named} = (\vect{x}, \vect{d}, \mathcal{C}) $$ (eq-kinds-and-roles-named)

$$ \vect{d} = (d_1, \ldots, d_{N_\text{ax}}) $$ (eq-kinds-and-roles-names)

$$ \mathcal{C} = (\vect{s}_1, \ldots, \vect{s}_{N_\text{ax}}) $$ (eq-kinds-and-roles-coords)

where:

- $\vect{d}$: one name per axis, all distinct.
- $\vect{s}_q \in \mathbb{R}^{N_q}$: the coordinates along axis $q$ (wavelengths, positions, dates).

An operation addresses an axis by name, and the array finds its position. Take a reduction $r_q$ (a mean, a sum, a maximum) over axis $q$ of a plain array: it maps $\mathbb{R}^{N_1 \times \ldots \times N_{N_\text{ax}}}$ to the same space with the factor $N_q$ left out. On a named array the same reduction is asked for by a name $d$. The array looks up its position, $q = \op{pos}_{\vect{d}}(d)$, reduces there, and removes that axis's name and coordinates, since the output no longer has that axis:

$$ r_d(\vect{x}_\text{named}) = (r_q(\vect{x}), \vect{d}_{-q}, \mathcal{C}_{-q}) $$ (eq-kinds-and-roles-reduce)

$$ \vect{d}_{-q} = (d_1, \ldots, d_{q-1}, d_{q+1}, \ldots, d_{N_\text{ax}}) $$ (eq-kinds-and-roles-names-drop)

$$ \mathcal{C}_{-q} = (\vect{s}_1, \ldots, \vect{s}_{q-1}, \vect{s}_{q+1}, \ldots, \vect{s}_{N_\text{ax}}) $$ (eq-kinds-and-roles-coords-drop)

where:

- $\op{pos}_{\vect{d}}(d)$: the position of the name $d$ in $\vect{d}$; an error if $d$ is not there.
- $\vect{d}_{-q}$, $\mathcal{C}_{-q}$: the names and coordinates with entry $q$ taken out.

**Example.** $\vect{d} = (\texttt{band}, \texttt{y}, \texttt{x})$, with $\vect{s}_1$ the band wavelengths. The mean spectrum reduces by name twice, over $\texttt{y}$ at $\op{pos}_{\vect{d}}(\texttt{y}) = 2$ and then over $\texttt{x}$, and returns names $(\texttt{band})$ with the wavelengths still attached, whatever order the reader used.

**In code**, pipekit-array's `DimArray`: the data, one name per axis, and static labels on the dims that have them (here the wavelengths), with no other coordinates. It is a JAX pytree whose only leaf is the data, so new values never recompile. An xarray `DataArray` is the same object with full coordinates, and pipekit's dim functions (`reduce`, `sel`, `isel`, `transpose`) run on both through their adapters.

```{code-block} python
:caption: The mean spectrum of a named array: the same call gives the same answer whichever order the file stored the axes in.
:label: code-kinds-and-roles-named
import einx
import numpy as np
import pipekit_array as pa

# Shapes: B = N_band = 285 bands; R × C = N_row × N_col = 256 × 256 pixels

radiance = np.zeros((285, 256, 256), dtype=np.float32)  # → (B, R, C)
# c_1: the centre wavelength of each band, nm
wavelengths = np.linspace(381.0, 2493.0, 285)           # → (B,)
rounded = np.round(wavelengths, 1)                      # (B,) → (B,)
WAVELENGTHS_NM = tuple(rounded.tolist())                # (B,) → B labels

# today (pipekit-array)
# x_named = (x, d, 𝒞): one name per axis, the band dim labelled by wavelength
scene = pa.DimArray(radiance, ("band", "y", "x"), {"band": WAVELENGTHS_NM})
# today (pipekit-array)
# r_y, then r_x: the mean spectrum, found by name
spectrum = pa.reduce(scene, "mean", ("y", "x"))         # (B, R, C) → (B,)
# the file's own order, (y, x, band)
as_stored = einx.id("band y x -> y x band", radiance)   # (B, R, C) → (R, C, B)
# today (pipekit-array)
# the same numbers, named in that order
stored = pa.DimArray(as_stored, ("y", "x", "band"), {"band": WAVELENGTHS_NM})
# today (pipekit-array)
# r_y, then r_x: the same call gives the same answer
same_spectrum = pa.reduce(stored, "mean", ("y", "x"))   # (R, C, B) → (B,)
```

(bg-kinds-and-roles-carrier)=
### ◆ Carrier

A named array plus its georeference $\Gamma$:

$$ \vect{x}_\text{geo} = (\vect{x}_\text{named}, \Gamma) $$ (eq-kinds-and-roles-geo)

$$ \Gamma = (\op{crs}, \mat{A}, x_\text{fill}, \mathcal{M}) $$ (eq-kinds-and-roles-georef)

where:

- $\op{crs}$: the coordinate reference system (an EPSG code or WKT).
- $\mat{A} \in \mathbb{R}^{2 \times 3}$: the affine transform from pixel to map coordinates.
- $x_\text{fill} \in \mathbb{R}$: the fill value, NaN allowed.
- $\mathcal{M}$: the attributes (units, sensor, the sun and view zenith angles, processing level). Band names and wavelengths are coordinates of the band axis, in $\mathcal{C}$.

The transform says *where* each pixel is. The top-left corner of the pixel in row $i$ and column $j$ sits at map coordinates $\vect{s}_{ij} \in \mathbb{R}^2$, and its centre at $(j + 1/2, i + 1/2)$ in pixel units:

$$ \vect{s}_{ij} = \mat{A} \begin{pmatrix} j \\ i \\ 1 \end{pmatrix} $$ (eq-kinds-and-roles-transform)

where $\vect{s}_{ij}$ is in map units (m on a projected grid).

The fill value says *which* pixels are missing. A pixel is valid when every band there is finite and differs from the fill, which gives the valid mask $\vect{m} \in \{0, 1\}^{N_\text{row} \times N_\text{col}}$, with $c$ indexing bands:

$$ [\vect{m}]_{ij} = \prod_{c=1}^{N_\text{band}} \mathbf{1}[x_{c,i,j} \neq x_\text{fill}] \mathbf{1}[x_{c,i,j} \text{ is finite}] $$ (eq-kinds-and-roles-valid)

where $x_{c,i,j}$ is the value of band $c$ at pixel $(i, j)$ and $\mathbf{1}[\cdot]$ is one when its condition holds and zero otherwise.

For a swath or a curvilinear grid, as EMIT's radiance is before orthorectification, $\mat{A}$ is replaced by per-pixel coordinates $\mat{S}_\text{lon}, \mat{S}_\text{lat} \in \mathbb{R}^{N_\text{row} \times N_\text{col}}$; the rest is the same.

**Example.** The scene is a carrier on a 60 m grid in UTM zone 13N with $x_\text{fill} = -9999$, the band names and centre wavelengths in $\mathcal{C}$, and the sun and view zenith angles in $\mathcal{M}$. The well pad at map coordinates $\vect{s}$ is found at pixel $(i, j)$ by solving $\vect{s} = \mat{A} (j, i, 1)^\top$ for $(i, j)$, which is `to_pixel`. Slice the bare array instead, `np.asarray(scene)[..., 100:164, 100:164]`, and $\mat{A}$ still describes the full scene: the window claims to start at the scene's corner, and the plume is attributed to a facility several kilometres away.

**In code**, geotoolz-array's `GeoArray`: the data (NumPy or JAX), its dims ending in `("y", "x")`, coordinates for the other dims (`SpectralAxis`, `TimeAxis`), the transform, CRS, fill value and frozen attrs. Slicing, `crop` and `read_window` move the transform with the pixels; a reduction over `y` and `x` leaves no grid, so it returns a named array. `GeoSwath` carries per-pixel latitude and longitude instead of a transform, and `GeoPoints` a set of points; xrops plays the same role for a `DataArray` whose coordinates and CRS mean geography. The [carrier-arrays page](#bg-carrier-arrays) gives each of these carriers in full.

```{code-block} python
:caption: The scene as a carrier: its valid mask, a well pad found by its map coordinates, a crop that moves the transform, and a reduction that leaves a named array.
:label: code-kinds-and-roles-carrier
import numpy as np
import pipekit_array as pa
from geoarray import GeoArray, crop, to_pixel
from geoarray.coords import SpectralAxis

# Shapes: B = N_band = 285 bands; R × C = N_row × N_col = 256 × 256 pixels

radiance = np.zeros((285, 256, 256), dtype=np.float32)  # → (B, R, C)
# the centre wavelength of each band, nm, and a name for each
wavelengths = np.linspace(381.0, 2493.0, 285)           # → (B,)
rounded = np.round(wavelengths, 1)                      # (B,) → (B,)
WAVELENGTHS_NM = tuple(rounded.tolist())                # (B,) → B labels
BAND_NAMES = tuple(f"{wavelength:.1f}nm" for wavelength in WAVELENGTHS_NM)

# today (geoarray)
# 𝒞: the band names with their centre wavelengths
bands = SpectralAxis(names=BAND_NAMES, wavelength_nm=WAVELENGTHS_NM)
# today (geoarray)
# x_geo = (x_named, Γ), Γ = (crs, A, x_fill, 𝓜): 60 m in UTM zone 13N
scene: GeoArray["band y x"] = GeoArray(                 # (B, R, C) → (B, R, C)
    radiance,
    (60.0, 0.0, 630000.0, 0.0, -60.0, 3550000.0),
    "EPSG:32613",
    fill_value=-9999.0,
    dims="band y x",
    coords=(bands,),
    attrs={"solar_zenith_deg": 28.4, "view_zenith_deg": 6.1},
)
# today (geoarray)
# m_ij = ∏_c 1[x_cij ≠ x_fill] 1[x_cij is finite]
valid = scene.valid_mask()                              # (B, R, C) → (R, C)
# s: the well pad in map coordinates, m
well_pad_xy = np.array([[637530.0, 3542210.0]])         # → (1, 2)
# today (geoarray)
# s = A (j + ½, i + ½, 1)ᵀ, solved for the fractional (i, j)
well_pad_pixel = to_pixel(scene.transform, well_pad_xy)  # (1, 2) → (1, 2)
# today (geoarray)
# a 64 × 64 window from row 100, column 100; A moves with the pixels
window = crop(scene, (100, 100), (64, 64))              # (B, R, C) → (B, 64, 64)
# today (pipekit-array)
# r_y, then r_x: no grid is left, so a named array comes back
spectrum = pa.reduce(scene, "mean", ("y", "x"))         # (B, R, C) → (B,)
```

(bg-kinds-and-roles-kind)=
## The kind axis: how $f$ is packaged

(bg-kinds-and-roles-function)=
### ƒ Function

A pure function of arrays, with its parameters passed in on every call:

$$ \vect{y} = f(\vect{x}, \vect{u}; \gvect{\theta}) $$ (eq-kinds-and-roles-function)

where:

- $\vect{x}$: the input array; $\vect{y}$: the output array.
- $\vect{u}$: what $f$ needs to know about where the data sits, as plain arrays or numbers (pixel areas, a transform, an air-mass factor, absorption at the band wavelengths).
- $\gvect{\theta} \in \mathbb{R}^{D_\theta}$: parameters, constant over the call.

$f$ never sees a name, a CRS or a fill value. That is what lets it run under `jit`, on any carrier, in any library below GeoStack.

**Example.** The matched filter, the first step of the running example. With $n = 1, \ldots, N_\text{row} N_\text{col}$ indexing pixels and $\vect{x}_n \in \mathbb{R}^{N_\text{band}}$ the spectrum at pixel $n$, it estimates the methane enhancement $y_n$, in ppm m, that best explains how $\vect{x}_n$ departs from the background. Here the background is given, as the parameters $\gvect{\theta} = (\gvect{\mu}_x, \gmat{\Sigma}_x)$:

$$ y_n = \frac{\vect{t}^\top \gmat{\Sigma}_x^{-1} (\vect{x}_n - \gvect{\mu}_x)}{\vect{t}^\top \gmat{\Sigma}_x^{-1} \vect{t}} $$ (eq-kinds-and-roles-mf)

The target signature $\vect{t}$ is the radiance change for one ppm m of methane. Linearising the Beer–Lambert law, $x_{n,c} \approx \mu_{x,c} (1 - \mathrm{AMF} k_c y_n)$ for band $c$, gives

$$ \vect{t} = -\mathrm{AMF} (\vect{k} \odot \gvect{\mu}_x) $$ (eq-kinds-and-roles-target)

where:

- $\gvect{\mu}_x \in \mathbb{R}^{N_\text{band}}$, $\gmat{\Sigma}_x \in \mathbb{R}^{N_\text{band} \times N_\text{band}}$: the background mean and covariance.
- $\vect{k} \in \mathbb{R}^{N_\text{band}}$: the methane absorption at each band's wavelength, per ppm m along a vertical path.
- $\mathrm{AMF} \in \mathbb{R}$: the geometric air-mass factor, one over the cosine of the solar zenith angle plus one over the cosine of the view zenith angle.
- $\vect{u} = (\mathrm{AMF}, \vect{k})$: both read off the data, the angles from the attributes and the absorption at the band coordinate's wavelengths.
- $\vect{t} \in \mathbb{R}^{N_\text{band}}$: the target signature; $\odot$ multiplies element by element.

With the background given, the estimate is the generalised least-squares fit of a simple model, a pixel's spectrum as the background plus $y_n$ ppm m of methane along $\vect{t}$, with Gaussian clutter $\gvect{\varepsilon}_n$; it is also the maximum-likelihood estimate:

$$ \vect{x}_n = \gvect{\mu}_x + y_n \vect{t} + \gvect{\varepsilon}_n $$ (eq-kinds-and-roles-model)

$$ \gvect{\varepsilon}_n \sim \mathcal{N}(\vect{0}, \gmat{\Sigma}_x) $$ (eq-kinds-and-roles-clutter)

$$ y_n = \op{argmin}_{y} (\vect{x}_n - \gvect{\mu}_x - y \vect{t})^\top \gmat{\Sigma}_x^{-1} (\vect{x}_n - \gvect{\mu}_x - y \vect{t}) $$ (eq-kinds-and-roles-gls)

where $\gvect{\varepsilon}_n \in \mathbb{R}^{N_\text{band}}$ is the clutter at pixel $n$, in radiance units.

Setting the derivative in $y$ to zero gives the closed form [](#eq-kinds-and-roles-mf); its standard error is $\sigma_y = (\vect{t}^\top \gmat{\Sigma}_x^{-1} \vect{t})^{-1/2}$, the same at every pixel.

The output keeps a singleton band axis, $\vect{y} \in \mathbb{R}^{1 \times N_\text{row} \times N_\text{col}}$.

```{code-block} python
:caption: The matched filter as a function: the background comes in as parameters on every call, and the solve is repeated each time.
:label: code-kinds-and-roles-function
import einx
import lineax as lx
from jaxtyping import Array, Float

# Shapes: B = N_band bands; R × C = N_row × N_col pixels


def matched_filter(
    radiance: Float[Array, "band y x"],
    unit_absorption: Float[Array, " band"],
    air_mass: float,
    *,
    mean: Float[Array, " band"],
    covariance: lx.AbstractLinearOperator,
) -> Float[Array, "1 y x"]:
    """Methane enhancement of every pixel by a matched filter, background given.

    Model: x_n = μ_x + y_n t + ε_n, ε_n ~ 𝒩(0, Σ_x), with θ = (μ_x, Σ_x) known. The
    estimate is the generalised least-squares fit of y_n, which is also its
    maximum-likelihood estimate:

        y_n = argmin_y (x_n − μ_x − y t)ᵀ Σ_x⁻¹ (x_n − μ_x − y t)
            = tᵀ Σ_x⁻¹ (x_n − μ_x) / (tᵀ Σ_x⁻¹ t),  t = −AMF (k ⊙ μ_x)

    Algorithm:
        1. t = −AMF (k ⊙ μ_x): the linearised Beer–Lambert response to 1 ppm m.
        2. w = Σ_x⁻¹ t, by a solve; a function repeats it on every call.
        3. y_n = wᵀ (x_n − μ_x) / (tᵀ w) at every pixel.

    Args:
        radiance: x, the scene's spectra.
        unit_absorption: k, methane absorption per ppm m at each band; part of u.
        air_mass: AMF, the geometric air-mass factor; part of u.
        mean: μ_x, the background mean; part of θ.
        covariance: Σ_x, the background covariance as a PSD operator; part of θ.

    Returns:
        y in ppm m, with a singleton band axis; its standard error is
        (tᵀ Σ_x⁻¹ t)^(−1/2) at every pixel.
    """
    # k ⊙ μ_x
    absorbed = unit_absorption * mean                   # (B,), (B,) → (B,)
    # t = −AMF (k ⊙ μ_x): the radiance change for 1 ppm m of methane
    target = -air_mass * absorbed                       # (B,) → (B,)
    # w = Σ_x⁻¹ t
    solution = lx.linear_solve(covariance, target)      # (B, B) PSD op, (B,)
    filter_direction = solution.value                   # → (B,)
    # tᵀ w
    normalisation = einx.dot("band, band ->", target, filter_direction)  # → ()
    # r_n = x_n − μ_x
    residual = einx.subtract(                           # (B, R, C), (B,) → (B, R, C)
        "band y x, band -> band y x", radiance, mean
    )
    # wᵀ r_n
    projection = einx.dot(                              # (B, R, C), (B,) → (R, C)
        "band y x, band -> y x", residual, filter_direction
    )
    # y_n = wᵀ r_n / (tᵀ w)
    enhancement = projection / normalisation            # (R, C) → (R, C)
    # a singleton band axis
    return einx.id("y x -> 1 y x", enhancement)         # (R, C) → (1, R, C)
```

(bg-kinds-and-roles-module)=
### ▣ Module

A function with state. A setup step builds the state $\gvect{\psi}$ once, from data $\mat{X}$ and what it needs to know about them, $\vect{u}$, and may do work that cannot be traced (a scikit-learn estimator, a k-NN graph, a factorisation). The call is then pure and jittable:

$$ \gvect{\psi} = \op{setup}(\mat{X}, \vect{u}; \gvect{\theta}) $$ (eq-kinds-and-roles-setup)

$$ \vect{y} = f(\vect{x}, \vect{u}; \gvect{\theta}, \gvect{\psi}) $$ (eq-kinds-and-roles-module)

where:

- $\mat{X}$: the data setup sees, one row per sample; for the matched filter, the spectra of the valid pixels, $\mat{X} \in \mathbb{R}^{N_\text{valid} \times N_\text{band}}$.
- $\gvect{\psi}$: the state, a pytree of arrays held as the Module's fields next to $\gvect{\theta}$.

**Example.** The matched filter as it is used: the plume covers a small fraction of the pixels, so the scene is its own background. Setup estimates $\gvect{\mu}_x$ and a shrunk $\gmat{\Sigma}_x$ from $\mat{X}$ (Ledoit–Wolf, in scikit-learn), forms $\vect{t}$, and solves once for the filter direction $\vect{w} = \gmat{\Sigma}_x^{-1} \vect{t}$; the state is $\gvect{\psi} = (\gvect{\mu}_x, \vect{w}, \vect{t}^\top \vect{w})$. Each call is then two contractions:

$$ y_n = \frac{\vect{w}^\top (\vect{x}_n - \gvect{\mu}_x)}{\vect{t}^\top \vect{w}} $$ (eq-kinds-and-roles-mf-state)

where $\vect{w} \in \mathbb{R}^{N_\text{band}}$ is the filter direction, in inverse radiance units.

**What each method solves.** Both rest on one model of a pixel's spectrum, the background plus $y_n$ ppm m of methane along $\vect{t}$:

$$ \vect{x}_n = \gvect{\mu}_x + y_n \vect{t} + \gvect{\varepsilon}_n $$ (eq-kinds-and-roles-model-module)

$$ \gvect{\varepsilon}_n \sim \mathcal{N}(\vect{0}, \gmat{\Sigma}_x) $$ (eq-kinds-and-roles-clutter-module)

`fit` solves for the background and the filter, once per scene and off the trace: a covariance shrunk towards a scaled identity by the amount that minimises its expected error, and the direction that maximises the signal-to-clutter ratio,

$$ \hat{\gmat{\Sigma}}_x = (1 - \rho) \bar{\gmat{\Sigma}}_x + \rho \nu \mat{I} $$ (eq-kinds-and-roles-shrink)

$$ \vect{w} = \op{argmax}_{\vect{w}} \frac{(\vect{w}^\top \vect{t})^2}{\vect{w}^\top \hat{\gmat{\Sigma}}_x \vect{w}} \propto \hat{\gmat{\Sigma}}_x^{-1} \vect{t} $$ (eq-kinds-and-roles-scr)

The call solves for each pixel's enhancement with that state fixed. It is the generalised least-squares fit of the model, which is also the maximum-likelihood estimate under the Gaussian background:

$$ y_n = \op{argmin}_{y} (\vect{x}_n - \gvect{\mu}_x - y \vect{t})^\top \gmat{\Sigma}_x^{-1} (\vect{x}_n - \gvect{\mu}_x - y \vect{t}) $$ (eq-kinds-and-roles-gls-module)

where:

- $\gvect{\varepsilon}_n \in \mathbb{R}^{N_\text{band}}$: the background's departure at pixel $n$, the clutter the filter suppresses.
- $\bar{\gmat{\Sigma}}_x \in \mathbb{R}^{N_\text{band} \times N_\text{band}}$: the sample covariance of $\mat{X}$; $\nu = \op{tr}(\bar{\gmat{\Sigma}}_x) / N_\text{band}$; $\rho \in [0, 1]$: the Ledoit–Wolf shrinkage, the value that minimises $\mathbb{E} \Vert \hat{\gmat{\Sigma}}_x - \gmat{\Sigma}_x \Vert_F^2$.
- The argmin has the closed form [](#eq-kinds-and-roles-mf-state), $\vect{w}^\top (\vect{x}_n - \gvect{\mu}_x) / (\vect{t}^\top \vect{w})$, with standard error $\sigma_y = (\vect{t}^\top \vect{w})^{-1/2}$ at every pixel.

The docstrings below carry the same split: each method states its objective, its steps and its arguments.

```{code-block} python
:caption: The matched filter as a Module: `fit` estimates the background and solves once, off the trace; the call is two contractions, pure and jittable.
:label: code-kinds-and-roles-module
import einx
import equinox as eqx
import jax.numpy as jnp
import numpy as np
import scipy.linalg
import sklearn.covariance
from jaxtyping import Array, Float

# Shapes: B = N_band bands; R × C = N_row × N_col pixels; P = N_valid valid pixels


class MatchedFilter(eqx.Module):
    """Matched filter whose background is fitted once, from the scene's own pixels.

    Model: a pixel's spectrum is the background plus y ppm m of methane along t,

        x_n = μ_x + y_n t + ε_n,  ε_n ~ 𝒩(0, Σ_x)

    `fit` estimates the background and the filter that model implies; the call
    estimates y_n at every pixel with them. The state is ψ = (μ_x, w, tᵀ w).
    """

    mean: Float[Array, " band"]
    filter_direction: Float[Array, " band"]
    normalisation: Float[Array, ""]

    @classmethod
    def fit(
        cls,
        spectra: Float[np.ndarray, "pixel band"],
        unit_absorption: Float[np.ndarray, " band"],
        air_mass: float,
    ) -> "MatchedFilter":
        """Fit the background and the filter direction, once per scene.

        Two objectives, solved in turn. The background covariance is shrunk
        towards a scaled identity by the amount that minimises its expected
        squared error,

            Σ̂_x = (1 − ρ) Σ̄_x + ρ ν I,  ρ = argmin_ρ 𝔼 ‖Σ̂_x − Σ_x‖²_F

        and the filter direction maximises the signal-to-clutter ratio,

            w = argmax_w (wᵀ t)² / (wᵀ Σ̂_x w) ∝ Σ̂_x⁻¹ t,  t = −AMF (k ⊙ μ̂_x)

        Algorithm:
            1. μ̂_x, Σ̂_x: the sample mean and the Ledoit–Wolf shrunk covariance of X.
            2. t = −AMF (k ⊙ μ̂_x): the radiance change for 1 ppm m of methane.
            3. w = Σ̂_x⁻¹ t, one solve, and the normalisation tᵀ w.

        Args:
            spectra: X, the spectra of the valid pixels, one row each; the plume
                is a small fraction of them, so the scene is its own background.
            unit_absorption: k, methane absorption per ppm m at each band.
            air_mass: AMF, the geometric air-mass factor.

        Returns:
            The filter with its state ψ = (μ̂_x, w, tᵀ w); Σ̄_x is the sample
            covariance, ν = tr(Σ̄_x) / B and ρ ∈ [0, 1] the shrinkage.
        """
        # --- setup: host-side NumPy, SciPy and scikit-learn, runs once ---
        # μ̂_x, Σ̂_x = (1 − ρ) Σ̄_x + ρ ν I
        background = sklearn.covariance.LedoitWolf().fit(spectra)  # (P, B) → fitted
        mean = background.location_                     # → (B,)
        covariance = background.covariance_             # → (B, B)
        # k ⊙ μ̂_x
        absorbed = unit_absorption * mean               # (B,), (B,) → (B,)
        # t = −AMF (k ⊙ μ̂_x)
        target = -air_mass * absorbed                   # (B,) → (B,)
        # w = Σ̂_x⁻¹ t, solved once
        filter_direction = scipy.linalg.solve(          # (B, B), (B,) → (B,)
            covariance, target, assume_a="pos"
        )
        # tᵀ w
        normalisation = einx.dot("band, band ->", target, filter_direction)  # → ()
        # ψ = (μ̂_x, w, tᵀ w), as device arrays
        return cls(
            mean=jnp.asarray(mean),
            filter_direction=jnp.asarray(filter_direction),
            normalisation=jnp.asarray(normalisation),
        )

    def __call__(self, radiance: Float[Array, "band y x"]) -> Float[Array, "1 y x"]:
        """Estimate the methane enhancement at every pixel, with ψ fixed.

        The generalised least-squares fit of the model to each pixel, which is
        the maximum-likelihood estimate under the Gaussian background:

            y_n = argmin_y (x_n − μ_x − y t)ᵀ Σ_x⁻¹ (x_n − μ_x − y t)
                = wᵀ (x_n − μ_x) / (tᵀ w)

        with standard error σ_y = (tᵀ w)^(−1/2), the same at every pixel.

        Algorithm:
            1. r_n = x_n − μ_x: the departure from the background.
            2. wᵀ r_n: its projection on the filter direction.
            3. y_n = wᵀ r_n / (tᵀ w): scaled to ppm m.

        Args:
            radiance: x, the scene's spectra, any number of pixels.

        Returns:
            y in ppm m, with a singleton band axis. Pure and jittable: no fit.
        """
        # --- every call: two contractions, pure and jittable ---
        # r_n = x_n − μ_x
        residual = einx.subtract(                       # (B, R, C), (B,) → (B, R, C)
            "band y x, band -> band y x", radiance, self.mean
        )
        # wᵀ r_n
        projection = einx.dot(                          # (B, R, C), (B,) → (R, C)
            "band y x, band -> y x", residual, self.filter_direction
        )
        # y_n = wᵀ r_n / (tᵀ w)
        enhancement = projection / self.normalisation   # (R, C) → (R, C)
        # a singleton band axis
        return einx.id("y x -> 1 y x", enhancement)     # (R, C) → (1, R, C)
```

(bg-kinds-and-roles-operator)=
### → Operator

A pipeline step that lifts $f$ onto carriers. The Operator $\mathcal{S}[f; \gvect{\theta}]$ is built from the function and its parameters; it is called on a carrier with its config $\mathrm{cfg}$, a JSON record (which bands, which dimension, the fill policy). It unwraps the carrier with $\pi_\mathrm{cfg}$, calls $f$ on plain arrays, and rewraps with $\iota_\mathrm{cfg}$:

$$ \mathcal{S}[f; \gvect{\theta}](\vect{x}_\text{geo}; \mathrm{cfg}) = \iota_\mathrm{cfg}(f(\pi_\mathrm{cfg}(\vect{x}_\text{geo}); \gvect{\theta}), \vect{x}_\text{geo}) $$ (eq-kinds-and-roles-step)

$$ \pi_\mathrm{cfg}(\vect{x}_\text{geo}) = (\vect{x}, \vect{u}) $$ (eq-kinds-and-roles-unwrap)

where $\pi_\mathrm{cfg}$ is the unwrap and $\iota_\mathrm{cfg}$ the rewrap, both defined below.

Read [](#eq-kinds-and-roles-step) from the inside out: $\pi_\mathrm{cfg}$ unwraps, $f$ computes, $\iota_\mathrm{cfg}$ rewraps. The unwrap hands down the array and what $f$ needs to know about it, $\vect{u}$, with every name in $\mathrm{cfg}$ already resolved against the carrier's names and coordinates. $\gvect{\theta}$ passes through untouched; $\mathrm{cfg}$ never reaches $f$. The rewrap builds the output carrier:

$$ \iota_\mathrm{cfg}(\vect{y}, \vect{x}_\text{geo}) = \vect{y}_\text{geo} = ((\vect{y}, \vect{d}_y, \mathcal{C}_y), \Gamma_y) $$ (eq-kinds-and-roles-rewrap)

$$ \Gamma_y = \begin{cases} \Gamma & \text{same grid} \\ \op{regrid}_\mathrm{cfg}(\Gamma) & \text{new grid} \end{cases} $$ (eq-kinds-and-roles-regrid)

where:

- $\mathrm{cfg}$: the config, names and settings only, so it round-trips through JSON.
- $\pi_\mathrm{cfg}$, $\iota_\mathrm{cfg}$: the unwrap and the rewrap, both read $\mathrm{cfg}$; $\iota_\mathrm{cfg}$ also takes the input carrier, whose georeference the output inherits or regrids.
- $\vect{d}_y$, $\mathcal{C}_y$, $\Gamma_y$: the output's names, coordinates and georeference.
- $\op{regrid}_\mathrm{cfg}$: the input grid to the output grid, for a reprojection or a resampling.

Operators compose: $\mathcal{S}[f_2; \gvect{\theta}_2](\mathcal{S}[f_1; \gvect{\theta}_1](\vect{x}_\text{geo}; \mathrm{cfg}_1); \mathrm{cfg}_2)$ is what pipekit writes `step1 | step2`, each step holding its own $\gvect{\theta}$ and $\mathrm{cfg}$.

**Example.** The settings are the band dim and a spectral window, $\mathrm{cfg} = \{\text{dim}: \texttt{band}, \text{window}: [2122, 2488] \ \mathrm{nm}\}$. $\pi_\mathrm{cfg}$ resolves them against the carrier: it keeps the bands whose wavelengths in $\mathcal{C}$ fall in the window, computes $\vect{u} = (\mathrm{AMF}, \vect{k})$ from the angles in $\mathcal{M}$ and those wavelengths, and stacks $\mat{X}$ from the pixels where $[\vect{m}]_{ij} = 1$. The Module's setup runs on $\mat{X}$, its call on the window. $\iota_\mathrm{cfg}$ returns a carrier on the same grid, $\Gamma_y = \Gamma$, with one band named `ch4` and NaN where $[\vect{m}]_{ij} = 0$. geoops ships this step as `geoops.matched_filter.MatchedFilter`, which fits its background on the first call.

```{code-block} python
:caption: The Module lifted onto carriers: the unwrap resolves the config against the coordinates and attributes, the Module fits and filters on plain arrays, and the rewrap returns a carrier on the same grid.
:label: code-kinds-and-roles-operator
import einx
import numpy as np
import pipekit
from geoarray import GeoArray
from geoops.carrier import wrap_like
from radtrax.atmosphere import air_mass_factor

# Shapes: B = N_band bands; W window bands; R × C = N_row × N_col pixels; P valid

# MatchedFilter is the Module above; ch4_unit_absorption is proposed for radtrax


class MethaneEnhancement(pipekit.Operator):
    """CH₄ enhancement on a carrier: the MatchedFilter Module lifted onto GeoArrays.

        𝒮[f; ψ](x_geo; cfg) = ι_cfg(f(π_cfg(x_geo); ψ), x_geo)

    cfg = (dim, window_nm) says what to read; π_cfg resolves it against the
    carrier's coordinates 𝒞 and attrs 𝓜, f is the Module, ι_cfg rewraps.
    """

    def __init__(
        self, *, dim: str = "band", window_nm: tuple[float, float] = (2122.0, 2488.0)
    ) -> None:
        """Hold cfg: names and settings only, so the config round-trips through JSON.

        Args:
            dim: the name of the band dimension.
            window_nm: the spectral window, nm, where methane absorbs strongly.
        """
        self.dim = dim
        self.window_nm = window_nm

    def _apply(self, scene: GeoArray["band y x"]) -> GeoArray["1 y x"]:
        """Unwrap, fit the filter, filter, rewrap.

            π_cfg(x_geo) = (x_W, u, X),  u = (AMF, k)
            ψ = setup(X, u),  y = f(x_W; ψ)
            y_geo = ι_cfg(y, x_geo),  Γ_y = Γ

        Algorithm:
            1. x_W: the bands whose centre wavelengths fall inside the window.
            2. u = (AMF, k): AMF from the sun and view angles in 𝓜, k at the
               window's wavelengths.
            3. X: the spectra of the pixels where the valid mask m is 1.
            4. Fit the Module on X and u, then call it on x_W.
            5. Rewrap on the same grid: one band named ch4, NaN where m = 0.

        Args:
            scene: x_geo, the radiance, with band wavelengths in 𝒞 and
                solar_zenith_deg, view_zenith_deg in 𝓜.

        Returns:
            y_geo, the enhancement in ppm m on the scene's grid.
        """
        # --- π_cfg: the names in cfg, resolved against 𝒞 and 𝓜 ---
        # today (geoarray)
        # the band coordinate: names and centre wavelengths
        bands = scene.coord(self.dim)
        lower, upper = self.window_nm
        # the bands whose wavelengths fall inside the window
        window = [
            name
            for name, wavelength in zip(bands.names, bands.wavelength_nm)
            if lower <= wavelength <= upper
        ]
        # today (geoarray)
        swir = scene.sel({self.dim: window})            # (B, R, C) → (W, R, C)
        # today (radtrax)
        # AMF = 1 / cos ϑ_sun + 1 / cos ϑ_view, from the angles in the attrs 𝓜
        air_mass = air_mass_factor(                     # → ()
            swir.attrs["solar_zenith_deg"], swir.attrs["view_zenith_deg"]
        )
        # today (geoarray)
        wavelengths = swir.coord(self.dim).wavelength_nm  # → W labels
        # proposed (radtrax)
        # k: methane absorption per ppm m at each band's wavelength
        unit_absorption = ch4_unit_absorption(wavelengths)  # → (W,)
        # today (geoarray)
        # m: valid where every band is finite and differs from the fill
        valid = swir.valid_mask()                       # (W, R, C) → (R, C)
        # X: the spectra of the valid pixels, one row each
        swir_values = np.asarray(swir)                  # (W, R, C) → (W, R, C)
        pixels = einx.id("band y x -> (y x) band", swir_values)  # → (R C, W)
        is_valid = einx.id("y x -> (y x)", valid)       # (R, C) → (R C,)
        spectra = pixels[is_valid]                      # (R C, W) → (P, W)
        # --- the Module: setup once, then a pure call on plain arrays ---
        # user
        # ψ = setup(X, u)
        matched_filter = MatchedFilter.fit(spectra, unit_absorption, air_mass)
        # user
        # y = f(x; ψ)
        enhancement = matched_filter(swir.data)         # (W, R, C) → (1, R, C)
        # --- ι_cfg: same grid, one band in ppm m, NaN where m = 0 ---
        # y_n = NaN where m_n = 0
        masked = np.where(valid, enhancement, np.nan)   # (1, R, C) → (1, R, C)
        # today (geoops)
        return wrap_like(swir, masked, band_names=("ch4",), fill_value=np.nan)
```

The sketches follow the house style: shapes as jaxtyping types, the equation above each line, einx for reshapes and contractions. All six run as written (checked on 6 Nov 2026): the data-axis examples against geotoolz-array and pipekit-array, and the function, the Module and the Operator on a synthetic scene with lineax and scikit-learn. In the Operator, `air_mass_factor` is radtrax's (`radtrax.atmosphere`) and `ch4_unit_absorption` stands for a lookup table of methane absorption (radtrax, or plumax's `hapi_lut`); geoops ships the matching Operators, `matched_filter.MatchedFilter`, `plume.PlumeMask`, `plume.ColumnToMass` and `plume.IMEEstimate`.

(bg-kinds-and-roles-parallels)=
:::{admonition} Parallels: operator learning, Lift & Learn and Koopman
:class: dropdown
The shape of an Operator, down, compute, up, is not new: neural operators and lifted reduced models use it too. Here is how they line up, and where they differ.

**Operator learning.** A neural operator learns a map $\mathcal{G}$ between function spaces, from an input field $x(\vect{s})$ to an output field $y(\vect{s})$, with $\vect{s} \in \Omega$ the coordinates of the domain. Every architecture in the family factors into an encoder, an approximator and a reconstructor ([Lanthaler, Mishra and Karniadakis, 2022](https://arxiv.org/abs/2102.09618); [Kovachki, Lanthaler and Stuart, 2024](https://arxiv.org/abs/2402.15715)):

$$ \mathcal{G} \approx \mathcal{R} \circ \mathcal{A} \circ \mathcal{E} $$ (eq-kinds-and-roles-encoder)

where:

- $\mathcal{E}$: the encoder, from a field to a vector, its values at sensors or on a grid.
- $\mathcal{A}$: the approximator, from vector to vector: the network.
- $\mathcal{R}$: the reconstructor, from the output vector back to a field.

DeepONet's sensor values are $\mathcal{E}$, its branch net $\mathcal{A}$ and its trunk net the basis of $\mathcal{R}$ ([Lu et al., 2021](https://arxiv.org/abs/1910.03193)). The Fourier neural operator raises the channels with a map $\mathcal{P}$, applies its kernel layers, and lowers them with $\mathcal{Q}$ ([Li et al., 2021](https://arxiv.org/abs/2010.08895); [Kovachki et al., 2023](https://arxiv.org/abs/2108.08481)). A carrier is a discretised field, and its georeference $\Gamma$ says which discretisation, so $\pi_\mathrm{cfg}$ plays $\mathcal{E}$, $f$ plays $\mathcal{A}$ and $\iota_\mathrm{cfg}$ plays $\mathcal{R}$. Discretisation invariance, one operator for any grid, is the counterpart of an Operator that runs on any carrier whose names resolve.

**Lift & Learn and Koopman.** These change the state's variables to ones in which the dynamics are simpler, learn the simple model there, and map back. Take the state as a vector $\vect{x} \in \mathbb{R}^{D_x}$. Lift & Learn ([Qian, Kramer, Peherstorfer and Willcox, 2020](https://arxiv.org/abs/1912.08177)) picks a lifting $\vect{z} = \mathcal{T}(\vect{x})$ in which the dynamics are quadratic, and fits the two operators by least squares from snapshots, which is operator inference ([Peherstorfer and Willcox, 2016](https://doi.org/10.1016/j.cma.2016.03.025)):

$$ \frac{\mathrm{d} \vect{z}}{\mathrm{d} t} = \mat{F}_1 \vect{z} + \mat{F}_2 (\vect{z} \otimes \vect{z}) $$ (eq-kinds-and-roles-lift)

where $t$ is time and $\otimes$ the Kronecker product, so $\vect{z} \otimes \vect{z} \in \mathbb{R}^{D_z^2}$.

Koopman's view ([Koopman, 1931](https://doi.org/10.1073/pnas.17.5.315)) lifts into a dictionary of observables $\gvect{\phi}(\vect{x})$ in which the dynamics are linear; extended dynamic mode decomposition fits the finite Koopman matrix $\mat{F}$ from snapshot pairs ([Williams, Kevrekidis and Rowley, 2015](https://arxiv.org/abs/1408.4408)):

$$ \gvect{\phi}(\vect{x}_{t+1}) \approx \mat{F} \gvect{\phi}(\vect{x}_t) $$ (eq-kinds-and-roles-koopman)

where:

- $\mathcal{T}: \mathbb{R}^{D_x} \to \mathbb{R}^{D_z}$: the lifting; $\vect{z} \in \mathbb{R}^{D_z}$, the lifted state.
- $\mat{F}_1 \in \mathbb{R}^{D_z \times D_z}$, $\mat{F}_2 \in \mathbb{R}^{D_z \times D_z^2}$: the linear and quadratic operators.
- $\gvect{\phi}: \mathbb{R}^{D_x} \to \mathbb{R}^{D_\phi}$: the observables; $\mat{F} \in \mathbb{R}^{D_\phi \times D_\phi}$, the Koopman matrix.

**What carries over, and what does not.**

- **The same shape.** A map down, a computation on plain vectors, a map up. In both literatures, and here, the point is that the middle is written once and reused under any encoder.
- **The opposite direction.** There, lifting goes up: into more channels, or into coordinates where the model is linear or quadratic. Here $\pi_\mathrm{cfg}$ goes down: it strips the names and the georeference and keeps the values as they are. That clash is one reason this page writes $\mathcal{S}[f; \gvect{\theta}]$ rather than "lift".
- **A different job.** Their lift changes the variables, so it is part of the model, designed or learned with it. Ours changes only the container: it is bookkeeping, and $f$ sees the same numbers either way.
- **They nest.** A Lift & Learn or Koopman model is a Module: its setup fits $\mat{F}_1, \mat{F}_2$ or $\mat{F}$ from snapshots $\mat{X}$, and its call applies the lifting, the learned map and the map back. A trained neural operator is a Module too. Wrapping either in $\mathcal{S}$ puts it on carriers, with the unwrap and the rewrap of the carrier handled by $\pi_\mathrm{cfg}$ and $\iota_\mathrm{cfg}$.
:::

(bg-kinds-and-roles-end-to-end)=
## The running example, end to end

Four steps in one recipe, each a lifted function, in three stages: retrieval (the first line), segmentation (the second) and quantification (the last two).

$$ \vect{y}_\text{geo} = \mathcal{S}[f_\text{mf}; \gvect{\psi}](\vect{x}_\text{geo}; \mathrm{cfg}_1) $$ (eq-kinds-and-roles-retrieval)

$$ \vect{b}_\text{geo} = \mathcal{S}[f_\text{mask}](\vect{y}_\text{geo}; \mathrm{cfg}_2) $$ (eq-kinds-and-roles-segmentation)

$$ U = \mathcal{S}[f_\text{wind}](\vect{v}_\text{geo}; \mathrm{cfg}_3) $$ (eq-kinds-and-roles-wind)

$$ Q = \mathcal{S}[f_\text{ime}; U](\vect{y}_\text{geo}, \vect{b}_\text{geo}; \mathrm{cfg}_4) $$ (eq-kinds-and-roles-quantification)

Here $\vect{y}_\text{geo}$ is the methane enhancement in ppm m and $\vect{b}_\text{geo}$ the plume mask, both on the scene's grid; $\vect{v}_\text{geo}$ is ERA5's 10 m wind speed on its own 0.25° grid, read at the source's coordinates to give the wind $U$ in m s⁻¹; and $Q$ is the emission rate in kg s⁻¹. $f_\text{mf}$ is the Module above, with $\gvect{\psi}$ fitted on the scene; $f_\text{mask}$ thresholds and keeps connected components; $f_\text{ime}$ is the integrated mass enhancement method:

$$ Q = \frac{U}{L} \sum_{n=1}^{N_\text{row} N_\text{col}} b_n \kappa y_n a_n $$ (eq-kinds-and-roles-ime)

with $b_n$ the mask at pixel $n$, $a_n$ its area and $L$ the plume length, both from $\mat{A}$, and $\kappa$ the mass of methane per square metre in one ppm m. The last step takes $U$ as its parameter $\gvect{\theta}$, and it is terminal: $\iota_\mathrm{cfg}$ returns a table ($Q$ with its uncertainty), not a carrier. Only the four configs $\mathrm{cfg}_1, \ldots, \mathrm{cfg}_4$ mention band names, windows, units, thresholds or the source's coordinates. In geoops the steps are `MatchedFilter`, `PlumeMask`, `interp_at` on the wind, and `ColumnToMass` followed by `IMEEstimate`.

Each line here owns everything it needs. The same job, refactored into pieces that are written once and reused, is worked through on the [trace-gas example](#bg-role-ladder-trace-gas), which climbs the role ladder on this plume.

:::{table} Each symbol, what it is, and the lowest layer it lives in.
:label: tbl-kinds-and-roles-symbols
| Symbol | Is | Lives in |
|---|---|---|
| $\vect{x}$, $f(\vect{x}, \vect{u}; \gvect{\theta})$ | plain array; function | Core, GeoNumerics and up |
| $\op{setup}$, $\gvect{\psi}$ | Module: setup runs once; $\gvect{\theta}$ and $\gvect{\psi}$ are its fields | Core, GeoNumerics and up |
| $\vect{x}_\text{named} = (\vect{x}, \vect{d}, \mathcal{C})$, $r_d$ | named array; operations by name | Core (pipekit-array) and up |
| $\vect{x}_\text{geo} = (\vect{x}_\text{named}, \Gamma)$, $\vect{m}$, $\mat{A}$ | carrier: CRS, transform, fill and attributes; valid mask | GeoStack (geoarray; xarray on the states side) |
| $\pi_\mathrm{cfg}$, $\iota_\mathrm{cfg}$, $\mathcal{S}[f; \gvect{\theta}]$ | unwrap, rewrap, Operator on carriers; $\mathrm{cfg}$ is its config | GeoStack; GeoModels in a `geo` extra |
| $\vect{u}$ | geometry as plain arrays, handed down | computed by the GeoStack; consumed by functax, gridax, geophysix |
:::

**The three invariants, as equations.** Arrays go everywhere: every rung takes $\vect{x}$. Carriers stop at the GeoStack: nothing below sees $\vect{x}_\text{geo}$, only $\pi_\mathrm{cfg}(\vect{x}_\text{geo}) = (\vect{x}, \vect{u})$. Configs stop at Operators: $\mathrm{cfg}$ is consumed by $\pi_\mathrm{cfg}$ and $\iota_\mathrm{cfg}$ and never reaches $f$, which takes only $\vect{x}$, $\vect{u}$ and $\gvect{\theta}$.

(bg-kinds-and-roles-axes)=
## Two axes, side by side

Code in the stack is packaged as one of three **kinds**: a function, a Module or an Operator. Each kind can work on one of three kinds of **data**: plain arrays, named arrays, or carriers. These are two separate axes. geoarray is not a fourth kind; it sits on the data axis. Names in *italics* are proposed.

(fig-bg-kinds-and-roles-axes)=
::::{div}
:class: gs-figure

<div class="gs-knd-axes">
<div class="gs-knd-col">
<div class="gs-knd-ttl">Axis 1 · kind: how the code is packaged</div>
<div class="gs-knd-card"><div class="gs-knd-kn"><span class="gs-knd-gl">ƒ</span>function</div><div class="gs-knd-test">A function. No state, no setup: inputs in, outputs out.</div><div class="gs-knd-dt">Named</div><div class="gs-knd-dd">for what it computes: <span class="gs-mono">to_pixel</span>, <span class="gs-mono">cell_area</span></div></div>
<div class="gs-knd-card"><div class="gs-knd-kn"><span class="gs-knd-gl">▣</span>Module</div><div class="gs-knd-test">An <span class="gs-mono">eqx.Module</span> with state. The expensive, untraceable setup runs once at construction or <span class="gs-mono">fit</span> (a k-NN graph, a Delaunay triangulation, a factorisation); the call is then pure and jittable.</div><div class="gs-knd-dt">Named</div><div class="gs-knd-dd">for the object: <em><span class="gs-mono">AffineGrid</span></em>, <em><span class="gs-mono">BilinearPlan</span></em>, <span class="gs-mono">Matern52</span>. <span class="gs-mono">*Operator</span> only for a linear map or an observation operator H</div></div>
<div class="gs-knd-card"><div class="gs-knd-kn"><span class="gs-knd-gl">→</span>Operator</div><div class="gs-knd-test">A <span class="gs-mono">pipekit.Operator</span>: composes with <span class="gs-mono">|</span>, runs in a <span class="gs-mono">Graph</span>, round-trips its config through JSON. Any Module can become one by wrapping.</div><div class="gs-knd-dt">Named</div><div class="gs-knd-dd">for the action, no suffix: <span class="gs-mono">Reproject</span>, <span class="gs-mono">PlumeMask</span>. <span class="gs-mono">*Op</span> only for an Operator that wraps a Module: <span class="gs-mono">JaxModelOp</span>, <span class="gs-mono">SomaxModelOp</span></div></div>
</div>
<div class="gs-knd-col">
<div class="gs-knd-ttl">Axis 2 · data: what flows through it</div>
<div class="gs-knd-card"><div class="gs-knd-kn"><span class="gs-knd-gl">▦</span>plain array</div><div class="gs-knd-test">A NumPy or JAX array. Shapes live in jaxtyping annotations; geometry arrives as separate arguments.</div><div class="gs-knd-dt">Examples</div><div class="gs-knd-dd"><span class="gs-mono">Float[Array, "y x"]</span>, a transform passed alongside it</div></div>
<div class="gs-knd-card"><div class="gs-knd-kn"><span class="gs-knd-gl">▤</span>named array</div><div class="gs-knd-test">An array whose dims have names and coordinates, but no georeference: no CRS, no fill semantics.</div><div class="gs-knd-dt">Examples</div><div class="gs-knd-dd">pipekit-array's <span class="gs-mono">DimArray</span>; an <span class="gs-mono">xarray.DataArray</span> used as a labelled array</div></div>
<div class="gs-knd-card"><div class="gs-knd-kn"><span class="gs-knd-gl">◆</span>carrier</div><div class="gs-knd-test">A named array plus its georeference: a grid with a CRS, a fill value, attrs; or a lazy reader of one.</div><div class="gs-knd-dt">Examples</div><div class="gs-knd-dd"><span class="gs-mono">GeoArray</span>, <span class="gs-mono">GeoSwath</span>, <span class="gs-mono">GeoPoints</span>, <span class="gs-mono">RasterSource</span>; a <span class="gs-mono">DataArray</span> in xrops, where its coords and CRS mean geography</div></div>
</div>
</div>

:::{div}
:class: gs-figcap
The two axes. The kind says how a name is packaged and how it is named; the data says what flows through it. Any kind can sit with any data, within the cells that [rule 1](#bg-kinds-and-roles-rule1) allows. Names in italics are proposed.
:::
::::

:::{admonition} The data axis in three lines
:class: tip
**▦ A plain array** $\vect{x}$ knows its shape.

**▤ A named array** $\vect{x}_\text{named} = (\vect{x}, \vect{d}, \mathcal{C})$ knows which axis is which.

**◆ A carrier** $\vect{x}_\text{geo} = (\vect{x}_\text{named}, \Gamma)$ also knows where each pixel is ($\mat{A}$), and which pixels are missing ($x_\text{fill}$, $\vect{m}$).

So a carrier is a named array plus its georeference. The named array still earns its place: it is the protocol that lets one Operator (`Reduce(dim="time")`) run on `DimArray`, `DataArray` and `GeoArray` through their adapters, and it is the end product for data with dims but no geography: a DA ensemble `(member, time, state)`, a sweep, a posterior summary.
:::

"Kicking a Module up a notch" is two separate steps. **Wrapping it in an Operator** adds composition: a config, `|`, graph mode. **Moving it to carriers** adds georeference: the CRS, the fill, the attrs. The steps are independent. `JaxModelOp` and a DA cycle take the first step without the second; geoarray's `crop` and `read_window` take the second without the first. geoops Operators take both.

(bg-kinds-and-roles-ladder)=
## The role ladder, across the kinds

The third axis is the role each name plays in its library's API, from ⓪ structures up to ⑥ recipes, with orchestration above. It sits *across* the three kinds rather than beside them: ① primitives and ④ algorithms are functions, ⓪ structures, ② strategies and ③ models are Modules, and ⑤ steps and ⑥ recipes are Operators. The [role ladder](#bg-role-ladder) gives the ladder read as grammar, its rules and [who works where](#bg-role-ladder-who), and the [trace-gas example](#bg-role-ladder-trace-gas) climbs it on this page's plume, piece by piece, up to the recipe and its orchestration. One point of the ladder belongs on this page: the data are nouns too. ▦ arrays, ▤ named arrays and ◆ carriers are the ⓪ structures of the data axis: `DimArray` is pipekit-array's noun, `GeoArray`, `GeoSwath` and `GeoPoints` are geoarray's, and geoarray's own verbs (`crop`, `to_pixel`, `read_window`) are the ① primitives that act on them. The kind and data axes say how a noun is packaged and what it knows; the ladder says it is a noun.

(bg-kinds-and-roles-vocabulary)=
## One vocabulary per axis

Each axis gets its own words and its own mark, so no two axes share one. The letter L goes back to the axis that owns it in remote sensing: the processing levels of the data.

:::{table} The six axes, each with its question, its words and its mark.
:label: tbl-kinds-and-roles-vocabulary
| Axis | Asks | Vocabulary | Mark |
|---|---|---|---|
| role | what job does it do in its library's API? | ⓪ structure (noun) · ① primitive (verb) · ② strategy (adverb) · ③ model (noun phrase) · ④ algorithm (sentence) · ⑤ step (sentence with its settings) · ⑥ recipe (paragraph); orchestration above, not a rung | circled digit |
| kind | how is it packaged? | ƒ function · ▣ Module · → Operator | glyph |
| data | what does it see? | ▦ array · ▤ named array · ◆ carrier | glyph |
| layer | where does it live? | Core · GeoNumerics · GeoStack (geotoolz + xrtoolz) · GeoModels · GeoBench · GeoApps | name |
| tier | what may it import? | T0 to T4, within a layer | T |
| level | how processed is the data? (data products, not code) | L0 raw · L1 calibrated · L2 geophysical · L3 gridded · L4 model output | L |
:::

**Two names on every axis.** `gaussx.CGSolver`: ② strategy · ▣ Module · ▦ array · Core T0. `geoops.matched_filter.MatchedFilter`: ⑤ step · → Operator · ◆ carrier · GeoStack T3; it turns an L1B radiance scene into an L2 enhancement product.

**How the axes constrain each other.** The role fixes the kind: ① and ④ are functions, ⓪, ② and ③ are Modules (or, at ⓪, a third-party array), ⑤ and ⑥ are Operators (a recipe in code is a `Sequential` or `Graph`, itself an Operator; in data, the YAML that loads into one), so a library's chips only need the digit. The kind and the data fix the lowest layer. Inside one library, imports follow the roles upward, nouns first; the one entanglement left is between verbs and adverbs (a primitive takes a strategy; some strategies call primitives), which gaussx documents as its dispatch core.

**What this retires.** The kind once called "primitive" is now "function", so "primitive" names one role (①) only. geostack's `docs/design/stack_levels.md` L1 to L3 (primitives and machinery, operators on carriers, pipelines) were a mix of kind and data; the glyph pairs say the same without a number (ƒ ▣ on ▦; → on ◆; ⑤ steps composed into ⑥ recipes). Two words stay where the field uses them on purpose: "linear operator" (lineax's `AbstractLinearOperator`, a ⓪ structure) and "observation operator" ($\mat{H}$). Capital-O **Operator** means pipekit's kind only.

(bg-kinds-and-roles-rule1)=
## Rule 1: the cell decides the layer

Every public name sits in one cell of this grid, and each cell has a lowest layer it may live in.

:::{table} The nine cells of kind by data, each with its names and the lowest layer it may live in.
:label: tbl-kinds-and-roles-cells
| | ▦ plain array | ▤ named array | ◆ carrier |
|---|---|---|---|
| **ƒ function** | `einx.dot`, *a functax stencil's `apply`*, `geoarray.to_pixel(transform, xy)`, *`geophysix.coriolis(lat)`*. Lowest: Core, GeoNumerics and up | `pipekit_array.run_kernel`. Lowest: Core (pipekit-array) and up | geoarray's own verbs: `crop`, `pad`, `read_window`, `stack`. They move data and georeference together and never compute a new field. Lowest: GeoStack and up |
| **▣ Module** | *functax plans*, *gridax grids*, gaussx and kernellib operators, finitevolX operators, the models. Lowest: Core, GeoNumerics and up | empty by design: a Module works on plain arrays, and an Operator puts the names on | never: a Module never holds or takes a carrier |
| **→ Operator** | `JaxModelOp`, `DACycle`, `TrainingLoop`, rollouts. Lowest: Core, GeoModels; never GeoNumerics | `ISel`, `Reduce`, `ArgReduce`, `MapOver`, `KernelOp` (pipekit-array). Lowest: Core (pipekit-array) and up | geoops, xrops; each model's `geo` extra. Lowest: GeoStack; GeoModels in the `geo` extra |
:::

**GeoNumerics fills only the plain-array column, and only its first two rows.** Core adds Operators on plain arrays and, through pipekit-array, the named-array column. The carrier column starts at GeoStack. This also settles the xarray adapter in pipekit-array without an exception: there a `DataArray` is a named array, which Core may hold. As a carrier, with a CRS, it belongs to xrops.

(bg-kinds-and-roles-which)=
## Which cell is it?

1. **Kind.** Does it subclass `pipekit.Operator`? Then it is an Operator, whatever else it inherits; `JaxOperator` is also an `eqx.Module` and is still an Operator. Else, is it a class whose setup does work before a pure call? A Module. Else it is a function.
2. **Data.** Does it take or return a CRS, a fill or attrs? Carrier. Dims with names and coordinates, but no CRS? Named array. Neither? Plain array.

(bg-kinds-and-roles-names)=
## Do we need a name change?

**Not in code; in prose, yes.** In code the namespaces already separate the two kinds of operator (lineax calls its own `AbstractLinearOperator`), and renaming `pipekit.Operator` would touch pipekit, every geoops and xrops class, vardax, plumax and sesmax, all for a prose problem. "Observation operator" is the field's own word for $\mat{H}$ and stays. In prose: **function** for the kind (not "kernel", which kernellib uses for covariance functions, nor "primitive", which now names the ① role), **Module**, **Operator** with a capital O for pipekit's, and **carrier** for the data. The full vocabulary, one per axis, is in [the table above](#tbl-kinds-and-roles-vocabulary). The suffix rules on the library cards of the [layer map](../design/stack_layer_map.md) keep the class names apart as well.

(bg-kinds-and-roles-rule2)=
## Rule 2: the tier decides what a library may import

Unchanged: a library imports any lower layer, and lower tiers of its own layer. **A tier never changes which kinds a library may define.** pipekit and gaussx are both Core tier 0, yet one defines Operators and the other Modules; the cells come from the layer.

(bg-kinds-and-roles-rule3)=
## Rule 3: the kind and the data decide what a name may take and call

(fig-bg-kinds-and-roles-flow)=
::::{div}
:class: gs-figure

<div class="gs-flow gs-knd-flow">
<div class="gs-step gs-knd-app"><span class="gs-name">app</span><span class="gs-q">a <span class="gs-mono">Sequential</span> or <span class="gs-mono">Graph</span> from a Hydra config</span></div>
<div class="gs-arrow"><span class="gs-arrow-label">carrier down</span></div>
<div class="gs-step gs-knd-ex"><span class="gs-name">→ Operator on carriers</span><span class="gs-q"><em><span class="gs-mono">geoops.SampleAt</span></em>: <span class="gs-mono">_apply</span> reads <span class="gs-mono">np.asarray(g)</span> and <span class="gs-mono">g.grid</span></span></div>
<div class="gs-arrow"><span class="gs-arrow-label">arrays and a CRS-free grid down</span></div>
<div class="gs-step gs-knd-setup"><span class="gs-name">▣ Module</span><span class="gs-q"><em><span class="gs-mono">functax.BilinearPlan</span></em>, fitted on the grid and the points</span></div>
<div class="gs-arrow"><span class="gs-arrow-label">arrays down</span></div>
<div class="gs-step gs-knd-sea"><span class="gs-name">ƒ function</span><span class="gs-q">gather and <span class="gs-mono">einx.dot</span> with the stencil weights</span></div>
<div class="gs-arrow gs-knd-up"><span class="gs-arrow-label">arrays up</span></div>
<div class="gs-step gs-knd-ex"><span class="gs-name">→ Operator on carriers</span><span class="gs-q"><span class="gs-mono">wrap_like(result, g)</span>: a carrier again</span></div>
</div>

:::{div}
:class: gs-figcap
What flows down and back up through the four kinds, for one Operator that samples a carrier at points. Blue is outside the trace, amber is built once by setup, teal runs inside `jit`. Names in italics are proposed.
:::
::::

:::{admonition} Three invariants
:class: tip
**Arrays go everywhere.** Every kind takes them.

**Carriers stop at GeoStack.** An Operator on carriers unwraps before it calls down and rewraps on the way back; nothing below GeoStack takes a carrier as input, and that includes `xarray.DataArray`. One narrow exception, listed by name with its reason:

**An export at the edge.** A method that only *returns* results as a labelled container (`to_xarray`), imports it lazily behind an extra, attaches no CRS, and is called by nothing else in the library. Carriers flowing out at the end couple nothing; carriers flowing in are what the rule stops.

**Configs stop at Operators.** Hydra and JSON configs build Operators and apps; Modules and functions take plain values (numbers, arrays, other Modules), never a `DictConfig`.
:::

(bg-kinds-and-roles-rule4)=
## Rule 4: each library declares its cells

Every row of the boundaries table on the [layer map](../design/stack_layer_map.md) carries the kinds and data that library exports. Each must be allowed in the library's layer (rule 1), and a public name sits in exactly one cell. "geo" marks Operators on carriers that live in a model's `geo` extra.

(bg-kinds-and-roles-enforce)=
## What enforces it, and where it breaks today

`tests/test_dependency_graph.py` gets a list of forbidden imports per layer, counted in `src/` only (scripts and notebooks are exempt), with a `KNOWN` list that only shrinks:

:::{table} What each lower layer never imports, where that breaks today, and the fix.
:label: tbl-kinds-and-roles-enforce
| Layer | Never imports | Breaks today | Fix |
|---|---|---|---|
| GeoNumerics | pipekit*, pyproj, rasterio, xarray, geoarray, geoops, xrops, every GeoStack package | nothing in `src/`; xarray only in the scripts and notebooks of finitevolX and spectraldiffx | none needed |
| Core | pyproj, rasterio, xarray, geoarray, geoops, xrops, every GeoStack package | `xtremax.extraction` and `xtremax.simulations` (7 modules); vardax `_src/utils/patches.py` and `masks.py`; pyrox-lgm's lazy `to_xarray` in `_result.py`; `pipekit_array.xarray` | one per package, below |
:::

The fixes for Core, one per package:

- **xtremax**: extraction and simulations on xarray move to xrtoolz; the extremes modelling stays.
- **vardax**: `extract_patches` and the three masks take Datasets, so their xarray halves move to xrtoolz; the array halves (masks from a shape and a key, window starts) stay in vardax as primitives; `trajectory_to_xr_dataset` stays as an export at the edge.
- **pyrox-lgm**: `to_xarray` stays as an export at the edge.
- **pipekit_array.xarray**: not a break. It adapts `DataArray` as a named array, which Core may hold; Dataset and DataTree dispatch is already in xrops (PK-P5).

The Operator contract itself is already enforced: `test_operator_contract.py` in geotoolz walks every geoops Operator, and `geoops.testing.check_operator` runs the same checks on Operators outside geotoolz, such as the models' `geo` extras.

(bg-kinds-and-roles-geometry)=
## geoarray, gridax and functax: geometry has no CRS below GeoStack

geoarray stays a package of the geotoolz workspace and keeps every carrier. What moves out is the geometry maths it does today. **Each geoarray grid becomes a CRS-free grid from below, with a `pyproj.CRS` attached.** Affine raster grids are the CRS-free geometry functax already owns for interpolation; the grids that physics needs (curvilinear, swath, staggered, vertical) are gridax's; anything that knows the Earth's shape comes from geophysix.

:::{table} Each piece of geometry, and what functax, gridax and geoarray each hold of it.
:label: tbl-kinds-and-roles-geometry
| Concept | functax (Core) | gridax (GeoNumerics) | geoarray (GeoStack) |
|---|---|---|---|
| Affine raster grid | *`AffineGrid(transform, shape)`*: `res`, `bounds`, `shift`, `crop(window)`, `window(bounds)`, pixel centres | none | `Grid` = an `AffineGrid` + a CRS; stays hashable, keeps `isclose` and `get_config` / `from_config` |
| World to pixel | *`to_pixel(grid, xy)`*: fractional indices, the "find" step of a plan | none | reprojects the points with pyproj, then calls functax |
| Pixel coordinates | pixel centres and corners of an `AffineGrid` | none | `pixel_coords(g)` reads the grid and calls functax |
| Pixel windows | none | none | `PixelWindow` stays: it is the read contract of `RasterSource`. `read_window`, `write_window`, `crop`, `pad` move the data and call `AffineGrid.shift` |
| Curvilinear and swath grids | none | *`CurvilinearGrid(lat, lon)`*, swath geometry: cell corners and areas, neighbours, nearest cell | `CurvilinearGrid` and `SwathGrid` add the CRS of lat/lon; `GeoSwath` keeps per-scene lat/lon as leaves |
| Physical grid structure | none | Arakawa staggering, metric arrays (`dx`, `dy`, areas), masks, vertical coordinates and remapping | `Vertical`, `VerticalAxis`: labels only |
| Areas on the Earth | none | cell areas of any grid, on the ellipsoid from geophysix | *`pixel_area`* (designed): reads the CRS, picks planar or ellipsoidal, calls gridax |
| Footprint in another CRS | `bounds` in grid coordinates | none | `footprint`: a Shapely polygon, densified and reprojected with pyproj |
| CRS, fill, attrs, dims, readers, georeader interop | never | never | only here |
:::

**A condition for the move:** geoarray installs and runs on NumPy alone, so the kernels it calls must too. functax and gridax take the array namespace (`xp`) in those kernels and import JAX only when a JAX array arrives. If that costs more than it saves, geoarray keeps its four affine helpers, and a test pins them equal to functax's.

:::{admonition} Sources and status
:class: dropdown
From the artifact "Three kinds of function, three kinds of data" (GeoStack kinds and roles, a working page of 6 November 2026, split from the GeoStack layer map), which is also linked in full from the [kinds and roles](../design/kinds_and_roles.md) design page. Its role ladder, who works where and the running example climbed up the ladder are not repeated here: they are on the [role ladder](#bg-role-ladder) and the [trace-gas example](#bg-role-ladder-trace-gas). The six sketches were run by the artifact as written on 6 November 2026, the data-axis ones against geotoolz-array and pipekit-array and the function, Module and Operator on a synthetic scene with lineax and scikit-learn; they were not run again for this page, and no name was checked again against the pins. `today` and `proposed` follow the artifact's markers; names in italics are proposed. The page cites one internal marker, PK-P5, and no issue or PR numbers. The page has no notebook behind it.
:::
