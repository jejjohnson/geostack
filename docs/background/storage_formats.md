---
title: "How does a 100 × 100 window come out of a 60 MB band?"
subtitle: "GeoStack · storage background · bytes → array"
short_title: "Storage formats"
description: "Pictures first, maths folded away. Every cloud-native format answers the same question: given the pixels you want, which bytes do you fetch? COG, GeoParquet and Zarr each answer it with an index. kerchunk, VirtualiZarr and Icechunk separate that index from the files, so one set of bytes can be read as Zarr, combined with others and versioned."
label: "bg-storage-formats"
date: "2026-11-12"
---

+++ {"part": "abstract"}

Pictures first, maths folded away. Every cloud-native format answers the same question: given the pixels you want, which bytes do you fetch? COG, GeoParquet and Zarr each answer it with an index. kerchunk, VirtualiZarr and Icechunk separate that index from the files, so one set of bytes can be read as Zarr, combined with others and versioned.

+++

:::{important} TL;DR: Four indexes over the same bytes
- **A COG** is a GeoTIFF whose header lists where every tile starts and how long it is, so a window read is a few HTTP range requests, not a download.
- **GeoParquet** is a table stored by column and by row group, with per-group bounding boxes and times, so a query skips most of the file.
- **Zarr** splits an N-dimensional array into chunks, one object per chunk key, described by small JSON metadata files.
- **A chunk reference** (URL, offset, length) is all a Zarr reader needs. kerchunk writes references to a file, VirtualiZarr builds them from archives as xarray objects, and Icechunk stores them, with real chunks, in versioned commits.
- **Reading a raster through Icechunk** is a Zarr key lookup, then a manifest lookup, then the same range request a COG read makes. The test: the bytes fetched for our window are identical in both paths.
:::

(bg-storage-formats-the-running-example)=
## The running example

:::{admonition} Running example: **One Sentinel-2 SWIR band, read for a 2 km site**
:class: seealso
Band B12 (2 190 nm, the band methane matched filters lean on) of one Sentinel-2 L2A tile, stored as a COG, read for a 2 km × 2 km window over a site. The 512-pixel tile size is illustrative: a real file states its own in its header. The same numbers run to the end.

| Quantity | Symbol | Role | Value | Unit |
|---|---|---|---|---|
| MGRS tile side | — | size | 109.8 | km |
| Ground sampling of B12 | $\Delta s$ | size | 20 | m |
| Band size | $N_r = N_c$ | size | 5 490 | px |
| Bytes per pixel (uint16) | $\beta$ | size | 2 | B |
| Band, uncompressed | $N_r N_c \beta$ | size | 60 280 200 | B |
| Tile (chunk) side | $P$ | const | 512 | px |
| Tiles per side, total | $n_t$, $n_t^2$ | const | 11, 121 | — |
| Site window | $W = (r_0, r_1, c_0, c_1)$ | in | 2 000–2 099, 3 050–3 149 | px |
| Scenes over the site in June 2026 | $S$ | size | 6 | — |
:::

The four read paths as operators, the kinds of object and the symbols

Each box is one read path, written as an operator: what you pass in, what the format already stores (const), what the reader works out on the way (est), and what comes back. None of them has parameters to fit.

::::{card} 1 · COG window read
$$
\mathcal{I} = \{ \lfloor r_0 / P \rfloor, \ldots, \lfloor r_1 / P \rfloor \}
$$

$$
\mathcal{J} = \{ \lfloor c_0 / P \rfloor, \ldots, \lfloor c_1 / P \rfloor \}
$$

$$
k = i n_t + j, \ (i, j) \in \mathcal{I} \times \mathcal{J}
$$

$$
\vect{x}_W = \mathrm{crop}_W(\mathrm{decode}(\mathrm{GET}(\mathrm{url}, [o_k, o_k + \ell_k))))
$$

| Role | Symbol | Shape | Unit | Note |
|---|---|---|---|---|
| in | url, $W$ | `(), (4,)` | —, px |  |
| θ | none |  |  | nothing to fit |
| const | $P, n_t$ | `(), ()` | px, — | TIFF header |
|  | $o_k, \ell_k$ | `(tile,)` | B | TileOffsets, TileByteCounts |
| est | $\mathcal{I}, \mathcal{J}, k$ | `(tile,)` | — | eq. 1–3 |
| out | $\vect{x}_W$ | `(row, col)` | DN | eq. 4 |
::::

↓ *the same scenes, found by a table query instead of a file name*

::::{card} 2 · GeoParquet query
$$
\mathrm{keep}_g \iff \vect{b}_g \cap B \neq \varnothing \wedge \tau_g \cap \mathcal{T} \neq \varnothing
$$

$$
\mathrm{keep}_n \iff \mathrm{keep}_{g(n)} \wedge \vect{b}_n \cap B \neq \varnothing \wedge \tau_n \cap \mathcal{T} \neq \varnothing
$$

| Role | Symbol | Shape | Unit | Note |
|---|---|---|---|---|
| in | $B, \mathcal{T}$ | `(4,), (2,)` | m, time |  |
| θ | none |  |  | nothing to fit |
| const | $\vect{b}_g, \tau_g$ | `(group, 4), (group, 2)` | m, time | row-group statistics |
|  | $\vect{b}_n, \tau_n$ | `(row, 4), (row, 2)` | m, time | bbox and time columns |
| est | $\mathrm{keep}_g$ | `(group,)` | bool | eq. 1 |
| out | $\mathrm{keep}_n$ | `(row,)` | bool | eq. 2 |
::::

↓ *the same tiles, addressed by a key instead of an offset*

::::{card} 3 · Zarr chunk read
$\mathcal{I} \times \mathcal{J}$ as in box 1, with chunk shape $(P, P)$

$$
\kappa_{ij} = \texttt{B12/c/}i\texttt{/}j
$$

$$
\vect{x}_W = \mathrm{crop}_W(\mathrm{decode}(\mathrm{GET}(\kappa_{ij})))
$$

| Role | Symbol | Shape | Unit | Note |
|---|---|---|---|---|
| in | store, $W$ | `(), (4,)` | —, px |  |
| θ | none |  |  | nothing to fit |
| const | $P$, codecs | `(), —` | px | zarr.json |
| est | $\kappa_{ij}$ | `(chunk,)` | key | eq. 2 |
| out | $\vect{x}_W$ | `(row, col)` | DN | eq. 3 |
::::

↓ *the same keys, resolved to the original COG's bytes*

::::{card} 4 · Icechunk virtual read
$\kappa_{ij}$ as in box 3

$$
(\mathrm{url}_k, o_k, \ell_k) = M_\sigma(\kappa_{ij})
$$

$$
\vect{x}_W = \mathrm{crop}_W(\mathrm{decode}(\mathrm{GET}(\mathrm{url}_k, [o_k, o_k + \ell_k))))
$$

| Role | Symbol | Shape | Unit | Note |
|---|---|---|---|---|
| in | repo@$\sigma$, $W$ | `(), (4,)` | —, px |  |
| θ | none |  |  | nothing to fit |
| const | $M_\sigma$ | `(chunk,)` | refs | the snapshot's manifest |
| est | $\kappa_{ij}$, $(\mathrm{url}_k, o_k, \ell_k)$ | `(chunk,)` | key, B | eq. 1–2 |
| out | $\vect{x}_W$ | `(row, col)` | DN | eq. 3 |
::::

(bg-storage-formats-the-kinds-of-object-on-this-page)=
### The kinds of object on this page

|  | Kind | Dimensions | Example here |
|---|---|---|---|
|  | field | `(row, col)` | the band B12, the window $\vect{x}_W$ |
|  | vector | `(tile,)` | tile offsets $o_k$, lengths $\ell_k$ |
|  | mask | `(tile,)`, `(row,)` | which tiles, row groups, rows to read |
|  | dataset | `(row, column)`, `(chunk,)` | a catalog table, a chunk manifest |

$r$ indexes pixel rows and $c$ pixel columns, from 0; $i$ and $j$ index tile rows and tile columns; $k$ numbers tiles in file order; $g$ indexes Parquet row groups and $n$ table rows.

| Symbol | Role | Shape | Unit |
|---|---|---|---|
| $W = (r_0, r_1, c_0, c_1)$ | in · the window, inclusive bounds | $\mathbb{Z}^4$ `(4,)` | px |
| $P$ | const · tile or chunk side | $\mathbb{Z}_{>0}$ | px |
| $n_t = \lceil N_c / P \rceil$ | const · tiles per row of tiles | $\mathbb{Z}_{>0}$ | — |
| $o_k, \ell_k$ | const · byte offset and byte length of tile $k$ | $\mathbb{Z}^{n_t^2}$ `(tile,)` | B |
| $\mathcal{I}, \mathcal{J}$ | est · tile rows and columns the window touches | index sets | — |
| $\kappa_{ij}$ | est · the Zarr key of chunk $(i, j)$ | string | key |
| $M_\sigma$ | const · manifest of snapshot $\sigma$: key to reference | map `(chunk,)` | refs |
| $B$, $\mathcal{T}$ | in · query box and time interval | $\mathbb{R}^4$, interval | m time |
| $\vect{b}_g, \tau_g$ | const · bounding box and time range of row group $g$ | `(group, 4)`, `(group, 2)` | m time |
| $\vect{x}_W$ | out · the pixels of the window | $\mathbb{Z}^{100 \times 100}$ `(row, col)` | DN |

(bg-storage-formats-part1)=
## Part 1 · Three formats, three indexes

(bg-storage-formats-cog)=
## COG: a GeoTIFF you can read in pieces

Our band is one file of 60.3 MB. A plain GeoTIFF stored in strips, or with its header at the end, forces a reader to fetch most of it to find anything. A Cloud-Optimized GeoTIFF puts the header first, stores the image in square tiles, and adds downsampled overviews, so the header alone says exactly which bytes hold which pixels.

:::{figure} ../images/background/storage_formats/fig01.svg
:label: fig-bg-storage-formats-1
:alt: A COG: the band is cut into 11 by 11 tiles; the site window touches four of them; the file is a header followed by the tiles in order, and the reader fetches the header and four byte ranges.

A COG answers "which bytes hold these pixels?" from its header alone. Our 100 × 100 site straddles a corner shared by four tiles, so four ranges are fetched.
:::

1. **Read the header**, a few kilobytes at the start of the file.
2. **Work out which tiles** the window touches, by dividing pixel positions by the tile size.
3. **Fetch only those tiles**, one byte range each, and decode them.

```python
# Shapes: C bands; window of H × W pixels; T tiles touched
# Units:  [DN] = Sentinel-2 L2A digital number; [B] = bytes
import geoarray
import geocloud.cog

# today (geocloud)
source = geocloud.cog.CogSource.open(b12_url)                   # header only  ≈ kB
# today (geoarray)
window = geoarray.PixelWindow(                                  # → (4,)  px
    col_off=3050, row_off=2000, width=100, height=100
)
# k = i n_t + j for (i, j) ∈ 𝓘 × 𝓙; x_W = crop(decode(GET(url, [o_k, o_k + ℓ_k))))
# today (geocloud)
site = source.read_window(window)                       # → (1, 100, 100)  [DN]
```

:::{warning} Watch out
The tile size, not the window, sets the cost: our 100 × 100 window straddles four tiles and fetches about a hundred times the bytes it uses. A COG made for small windows uses smaller tiles, and the original Sentinel-2 archive (JPEG 2000 in SAFE folders) is not a COG at all, which is why catalogs such as Earth Search republish it as COGs.
:::

:::{admonition} Running example
:class: seealso
Our site window touches tiles 38, 39, 49 and 50 of B12: one header read and four range requests, at most 2.1 MB before compression, instead of 60.3 MB.
:::

:::{tip} When to use a COG
Use a COG when the unit of work is one image on one grid, and other people or tools need to open it. Every GIS, GDAL, rasterio and the web tilers read COGs directly, with no extra library.

- **Per-scene L1 and L2 products**: Sentinel-2 L2A and Landsat Collection 2 are published as COGs on AWS and Planetary Computer.
- **Your own per-scene outputs**: a matched-filter enhancement map written with `geocloud.cog.write_cog`, handed to a colleague or a dashboard.
- **Map tiles on the fly**: overviews let a tiler serve a zoomed-out view without reading full-resolution tiles.

*Less suited to a time series on one grid (one file per date means one open per date), to more than three dimensions, or to data that grows by appending.*
:::

The tile index in symbols, as an operator, with the byte count

Concept

(bg-storage-formats-a-cog-is-a-tile-index-in-front-of-compressed-til)=
### A COG is a tile index in front of compressed tiles

The header (the TIFF IFD) records the tile side and, for every tile in file order, where it starts and how many bytes it takes. A window maps to tile indices by integer division, and each tile to one byte range:

$$
k(i, j) = i n_t + j
$$

  

$$
\mathrm{bytes}(k) = [o_k, o_k + \ell_k)
$$

Overviews repeat the same layout at half, quarter, … resolution, so a zoomed-out view reads small tiles from a small image.

**Where**

| Symbol | Meaning | Shape | Unit |
|---|---|---|---|
| $i, j$ | tile row and tile column | $\mathbb{Z}_{\ge 0}$ | — |
| $n_t$ | tiles per row of tiles, $\lceil N_c / P \rceil$ | $\mathbb{Z}_{>0}$ | — |
| $o_k, \ell_k$ | TileOffsets and TileByteCounts of tile $k$ | $\mathbb{Z}_{\ge 0}$ | B |

::::{card} Use · `CogSource.read_window`
*any level · one call per window*

| Group | Name | Note | Shape | Unit |
|---|---|---|---|---|
| In | url | the COG, on object storage or over HTTP | `()` | — |
|  | $W$ window | a `PixelWindow`: row and column offset, height, width | `(4,)` | px |
| Parameters $\gvect{\theta}$ | none | a read has nothing to fit | `—` |  |
| Constants · in the file header | $P$, $n_t$ | TileWidth, and the tile grid it implies | `(), ()` | px |
|  | $o_k, \ell_k$ | TileOffsets, TileByteCounts | `(tile,)` | B |
| Estimated in each call | $\mathcal{I}, \mathcal{J}, k$ tiles touched | eq. 1–3 | `(tile,)` | — |
| Out | $\vect{x}_W$ window | eq. 4; a `GeoArray` with the window's transform | `(band, row, col)` | DN |

$$
\mathcal{I} = \{ \lfloor r_0 / P \rfloor, \ldots, \lfloor r_1 / P \rfloor \}
$$

$$
\mathcal{J} = \{ \lfloor c_0 / P \rfloor, \ldots, \lfloor c_1 / P \rfloor \}
$$

$$
k = i n_t + j
$$

$$
\vect{x}_W = \mathrm{crop}_W(\mathrm{decode}(\mathrm{GET}(\mathrm{url}, [o_k, o_k + \ell_k))))
$$

*Nothing is trained. The tile size is the file's choice, and it sets how many bytes a small window costs.*
::::

:::{admonition} Units check: **How many bytes does the window cost?**
:class: tip
| Equation | Units and value |
|---|---|
| $n_t = \lceil 5490 / 512 \rceil$ | px / px → 11 tiles per side, 121 in all |
| $\mathcal{I} = \{ \lfloor 2000 / 512 \rfloor, \lfloor 2099 / 512 \rfloor \}$ | px / px → {3, 4} |
| $\mathcal{J} = \{ \lfloor 3050 / 512 \rfloor, \lfloor 3149 / 512 \rfloor \}$ | px / px → {5, 6} |
| $k = i n_t + j$ | → tiles 38, 39, 49, 50 |
| $4 P^2 \beta$ | $\mathrm{px^2} \cdot \mathrm{B\ px^{-2}} = \mathrm{B}$ → 2 097 152 B before compression |
| $4 P^2 \beta / (N_r N_c \beta)$ | ✓ 3.5 % of the band, for 20 000 B of wanted pixels |
:::

(bg-storage-formats-geoparquet)=
## GeoParquet: a table you can read by column and by place

Before reading any pixel you need the six June scenes that cover the site. That is a table question: which rows have a footprint over $B$ and a time inside $\mathcal{T}$? GeoParquet is Parquet with a standard geometry column, and it answers that question without reading the whole table.

:::{figure} ../images/background/storage_formats/fig02.svg
:label: fig-bg-storage-formats-2
:alt: A GeoParquet table split into four row groups by time and stored by column. The footer's per-group statistics let the June query read only row group 2, and only three of its columns.

The reader starts at the footer, keeps only row groups whose time range and bounding box can match, and fetches only the columns it asks for. Row-group sizes and dates are illustrative.
:::

Sorting decides how much a query skips. geocatalog's `build_raster_catalog` sorts rows by `start_time`, then by a Hilbert key of the geometry, by default, so rows close in time and space land in the same row groups.

```python
# Shapes: R rows in the catalog; G row groups; S rows kept
# Units:  bounds in the catalog CRS [m]; times naive UTC
import geocatalog

# today (geocatalog)
catalog = geocatalog.open_catalog("s3://bkt/s2_l2a.parquet")    # footer only → R rows
# keep_g ⇔ b_g ∩ B ≠ ∅ ∧ τ_g ∩ 𝒯 ≠ ∅, then the same test per row
# today (geocatalog)
june = catalog.query(site_june)                                 # R → S = 6 rows
```

:::{warning} Watch out
Without the bounding-box column (GeoParquet 1.0 files, or files written without it), the footer has no spatial statistics, so a spatial filter must decode every geometry. Write files with the covering column, and sort them, or the format's main advantage is lost.
:::

:::{admonition} Running example
:class: seealso
The query reads the footer, the row groups whose time range overlaps June 2026, and only the geometry, time and `filepath` columns, and returns six rows: six COG paths for B12.
:::

:::{tip} When to use GeoParquet
Use GeoParquet for anything that is a table with a geometry: one row per thing, a few columns per row. It is compact, typed, and queried in place by DuckDB, pandas, geopandas and browsers.

- **Catalogs of files or scenes**: geocatalog saves every catalog as GeoParquet and queries it with DuckDB.
- **Vector products**: plume outlines, areas of interest, field boundaries.
- **Point observations and matchups**: Argo profiles, along-track sea-surface height, station series, scene-to-in-situ matchup tables.

*Not for dense rasters: a grid stored as one row per pixel is large and slow; keep pixels in COG or Zarr and their footprints in GeoParquet.*
:::

Row-group skipping in symbols

Concept

(bg-storage-formats-parquet-stores-a-table-by-column-and-by-row-grou)=
### Parquet stores a table by column and by row group

Rows are cut into row groups; inside a group each column is stored on its own, and the file footer keeps each column's minimum and maximum per group. A reader fetches only the columns it needs, and skips any group whose statistics cannot match. GeoParquet adds the geometry column (WKB) and, in version 1.1, a bounding-box column whose statistics make spatial skipping work:

$$
\mathrm{keep}_g \iff \vect{b}_g \cap B \neq \varnothing \wedge \tau_g \cap \mathcal{T} \neq \varnothing
$$

**Where**

| Symbol | Meaning | Shape | Unit |
|---|---|---|---|
| $g$ | a row group, a few thousand to a million rows | $\mathbb{Z}_{\ge 0}$ | — |
| $\vect{b}_g$ | smallest box holding every footprint in group $g$ | $\mathbb{R}^4$ | m |
| $\tau_g$ | earliest start and latest end time in group $g$ | interval | time |

(bg-storage-formats-zarr)=
## Zarr: an array split into keyed chunks

A COG is one file with an internal index. Zarr turns the index inside out: each chunk is its own object, its name is computed from its position, and a small JSON file describes the array. Nothing has to be read to find a chunk; the key says where it is.

:::{figure} ../images/background/storage_formats/fig03.svg
:label: fig-bg-storage-formats-3
:alt: A Zarr array cut into 11 by 11 chunks, each stored as its own object whose key is its position; the four chunks under the site map straight to four keys.

Where a COG keeps an index of offsets, Zarr names each chunk by its position. The site window still needs the same four chunks.
:::

Version 3 adds sharding: many chunks packed into one object with a small index at its end, so a store need not hold millions of tiny objects.

| Format | Unit of access | Where the index lives | Best for |
|---|---|---|---|
| COG | a tile, by byte range | the TIFF header, at the start of the file | one scene, one grid; any GIS reads it |
| GeoParquet | a column of a row group | the footer's per-group statistics | tables: catalogs, points, polygons |
| Zarr | a chunk, by key | the key itself; shapes in `zarr.json` | N-dimensional cubes, many variables, appends |

```python
# Shapes: H × W window; chunks of P × P
# Units:  [DN]
import xarray as xr

# not pinned (xarray)
band = xr.open_zarr("s3://bkt/b12.zarr")["B12"]                # zarr.json only
# κ_ij = B12/c/i/j for (i, j) ∈ 𝓘 × 𝓙
# not pinned (xarray)
site = band.isel(y=slice(2000, 2100), x=slice(3050, 3150))  # → (100, 100)  [DN]
# not pinned (xarray)
pixels = site.values                                            # reads 4 chunks  [DN]
```

:::{warning} Watch out
Chunk shape is fixed when the array is written and sets every read's cost, as tile size does for a COG. Chunks that are too small make millions of objects and requests; too large, and every small window fetches megabytes. Sharding exists to separate the two choices.
:::

:::{admonition} Running example
:class: seealso
Stored as Zarr with $512 \times 512$ chunks, B12 is 121 objects, `B12/c/0/0` to `B12/c/10/10`, and the site window reads `B12/c/3/5`, `c/3/6`, `c/4/5` and `c/4/6`: the same four tiles as the COG.
:::

:::{tip} When to use Zarr
Use Zarr when the data is a cube: many dates, levels, bands or ensemble members on one grid, or anything that grows by appending. Chunks can be shaped for the reads you do most, along time for a pixel's series or along space for a map.

- **L3 and L4 grids**: ERA5, GLORYS, gap-filled sea-surface height, your analysis cubes.
- **Model output and training data**: a run appended step by step; pipekit's `CachedDataset` writes Zarr.
- **Many variables together**: a `Dataset` or `DataTree` with shared coordinates, opened lazily by xarray.

*Less suited to handing one scene to a GIS user, and to very small chunks: a million 1 kB objects cost a million requests unless you shard.*
:::

Chunk keys in symbols

Concept

(bg-storage-formats-a-zarr-array-is-metadata-plus-one-object-per-chu)=
### A Zarr array is metadata plus one object per chunk

`zarr.json` stores the array's shape, chunk shape, data type and codec chain. Chunk $(i, j)$ of array `B12` lives under a key built from its indices (Zarr v3's default encoding), and groups nest arrays like folders:

$$
\kappa_{ij} = \texttt{B12/c/}i\texttt{/}j
$$

Version 3 adds sharding: many chunks packed into one object, with an index at its end, so a store need not hold millions of tiny objects.

**Where**

| Symbol | Meaning | Shape | Unit |
|---|---|---|---|
| $\kappa_{ij}$ | the object key of chunk $(i, j)$ | string | key |
| $P$ | chunk side, as for COG tiles | $\mathbb{Z}_{>0}$ | px |

(bg-storage-formats-equivalence)=
## COG and Zarr: what maps to what

A COG and a Zarr array store the same thing in the same way: a grid cut into compressed blocks, plus a small description. They differ in where the index lives (inside one file, or in the keys), in how many dimensions they allow, and in how georeferencing is written down.

:::{figure} ../images/background/storage_formats/fig04.svg
:label: fig-bg-storage-formats-4
:alt: COG parts matched to Zarr parts: header to zarr.json, tiles to chunks with the same bytes, tile offsets to keys, compression to codecs, nodata to fill_value directly; georeferencing, overviews and extra dimensions need a convention.

The pixels and their compressed tiles map one-to-one. What a GIS needs to place them on the Earth does not, unless both sides agree on a convention.
:::

(bg-storage-formats-is-it-a-one-to-one-translation)=
### Is it a one-to-one translation?

- **Pixels: yes, both ways.** The values, data type, tile or chunk grid and nodata value carry over without loss.
- **Bytes: often, even without copying.** A COG tile can be served as a Zarr chunk as-is, which is exactly what a virtual reference does, as long as a Zarr codec exists for the COG's compression. virtual-tiff lists Deflate, Zlib, LZW, LZMA, LERC, PNG, WebP, JPEG XL and PackBits; old-style JPEG TIFFs are not supported yet, so check a file's compression before relying on it.
- **Georeferencing: only through a convention.** A COG stores its CRS and transform in GeoTIFF tags that every GIS reads. Zarr has no built-in georeferencing, so it lives in attributes: CF `grid_mapping` with a `spatial_ref` variable (what `geoarray.to_xarray` writes), the GeoZarr conventions, or your own. A reader that does not know the convention sees an array with no place on Earth.
- **Overviews and extra dimensions: not one-to-one.** COG overviews become a multiscales group, one array per level, by convention. A Zarr cube with time or ensemble dimensions has no single-COG equivalent: it becomes one COG per time step and member.

(bg-storage-formats-can-zarr-read-a-cog-directly)=
### Can Zarr read a COG directly?

Not by itself. zarr-python reads stores laid out as Zarr keys, and a COG is one file with its own index. Three bridges give a COG a Zarr face without converting it:

- **tifffile** opens a TIFF or COG as a Zarr store (`imread(path, return_as="zarr")`, zarr-python 3), mapping its tiles to chunks on the fly. It can also write that mapping out as fsspec reference JSON.
- **virtual-tiff**, a VirtualiZarr parser, turns the COG's tiles into virtual Zarr v3 references you can commit to Icechunk: the route Part 2 follows.
- **kerchunk** scans a TIFF into a reference file that fsspec serves as Zarr.

In the other direction, GDAL's Zarr driver reads Zarr, so `gdal_translate` can write a Zarr array out as a COG.

(bg-storage-formats-converting-with-the-stack)=
### Converting, with the stack

```python
# Shapes: C bands; (y, x) = (5490, 5490); chunks and tiles of 512 × 512
# Units:  [DN]
import geoarray
import geocloud.cog
import geoops.io
import xarray as xr

# --- COG → Zarr, as a copy ---
# today (geocloud)
scene = geocloud.cog.CogSource.open(b12_url).load()            # → (1, 5490, 5490)  [DN]
# today* (geoops)
write = geoops.io.WriteZarr(store="s3://bkt/b12.zarr", chunks={"y": 512, "x": 512})
write(scene)

# --- Zarr → COG ---
# not pinned (xarray)
band = xr.open_zarr("s3://bkt/b12.zarr")["B12"]
# today (geoarray)
grid = geoarray.from_xarray(band)                              # → (1, 5490, 5490)  [DN]
# today (geocloud)
geocloud.cog.write_cog(grid, "s3://bkt/b12_copy.tif")
```

:::{warning} Watch out
The two writers in the stack disagree on georeferencing today: `geoops.io.WriteZarr` stores `crs` and `transform` as plain attributes, while `geoarray.from_xarray` reads a CF `spatial_ref`. Until they share one convention (workstream D of the Level 2 collections doc), the Zarr → COG round trip above needs the CRS restored by hand.
:::

The third route needs no copy at all: open the COG with VirtualiZarr's TIFF parser, and its tiles become Zarr chunks by reference. That is Part 2.

(bg-storage-formats-part2)=
## Part 2 · Pointers instead of copies

Look at boxes 1 and 3 again. A COG tile and a Zarr chunk are the same thing: a compressed block of pixels at a known place. A Zarr reader does not care whether the bytes of `B12/c/3/5` sit in their own object or inside a COG, as long as it can find them. That observation is all three tools below are built on.

:::{figure} ../images/background/storage_formats/fig05.svg
:label: fig-bg-storage-formats-5
:alt: A Zarr key B12/c/3/5 points to a reference holding a URL, an offset and a length, which picks out tile 38's bytes inside the original COG.

One reference per chunk turns existing files into a Zarr store without copying a byte.
:::

The reference in symbols

Concept

(bg-storage-formats-a-chunk-reference-is-where-the-bytes-are-not-the)=
### A chunk reference is where the bytes are, not the bytes

For every Zarr key, store a reference to bytes that already exist, and give the reader the codec chain to decode them:

$$
\mathrm{ref}(\kappa_{ij}) = (\mathrm{url}_k, o_k, \ell_k)
$$

A set of references plus the array metadata is a virtual Zarr store: Zarr's interface over the original files, with nothing copied.

**Where**

| Symbol | Meaning | Shape | Unit |
|---|---|---|---|
| $\mathrm{url}_k$ | the original file holding tile $k$ | string | — |
| $o_k, \ell_k$ | the tile's offset and length in that file, from its header | $\mathbb{Z}_{\ge 0}$ | B |

(bg-storage-formats-kerchunk)=
## kerchunk: references written to a file

kerchunk scans an archival file (HDF5, NetCDF, GRIB, TIFF) and writes its references to a JSON or Parquet file. fsspec's reference filesystem then serves the keys, so xarray opens the archive as if it were Zarr. kerchunk predates Zarr v3, so its keys use v2's dotted form.

```python
# a kerchunk reference file, abbreviated: Zarr v2 keys → [url, offset, length]
{
  "version": 1,
  "refs": {
    "B12/.zarray": "{\"shape\": [5490, 5490], \"chunks\": [512, 512], ...}",
    "B12/3.5": ["s3://bkt/T30SYJ_20260601_B12.tif", o_38, ℓ_38],
    "B12/3.6": ["s3://bkt/T30SYJ_20260601_B12.tif", o_39, ℓ_39]
  }
}
```

:::{warning} Watch out
A reference file is just a file: nothing versions it, nothing updates it atomically, and one JSON file for millions of chunks grows large (hence the Parquet form). Two writers, or a crash mid-write, leave it inconsistent.
:::

(bg-storage-formats-virtualizarr)=
## VirtualiZarr: references as xarray objects

VirtualiZarr opens an archival file with a parser for its format and returns an `xarray.Dataset` whose variables are `ManifestArray`s: arrays of chunk references, not of values. You can concatenate, merge and rename them with ordinary xarray calls, then write the result to kerchunk JSON or Parquet, or into an Icechunk repo. It has parsers for HDF5/NetCDF4, NetCDF3, TIFF, GRIB, FITS, DMR++ and existing kerchunk and Zarr stores.

```python
# Shapes: S scenes; per scene one (y, x) band in n_t² chunks
# Units:  references only; no pixel values are read
import virtualizarr
import xarray as xr

# not pinned (virtualizarr)
scene = virtualizarr.open_virtual_dataset(                      # → 121 refs
    url=b12_url, parser=tiff_parser, registry=registry
)
# the six June scenes along a new time axis: only manifests are joined
# not pinned (virtualizarr)
june = xr.concat(scenes, dim="time")                            # → 726 refs
```

:::{warning} Watch out
Concatenation needs every input to share chunk shape, codecs and grid. Six revisits of one MGRS tile do; scenes from neighbouring tiles in different UTM zones do not, which is why Level 2 collections keep one group per scene instead of one cube.
:::

(bg-storage-formats-icechunk)=
## Icechunk: a versioned store for real and virtual chunks

Icechunk is a storage engine for Zarr v3. A repository holds array metadata, chunks written into it, and references to chunks elsewhere, and every change goes through a transaction that ends in a commit. Each commit is a snapshot with an id; branches and tags name snapshots. Readers open a snapshot and see a consistent store, whatever writers are doing.

:::{figure} ../images/background/storage_formats/fig06.svg
:label: fig-bg-storage-formats-6
:alt: Six June COG files at the bottom. kerchunk writes their references to a JSON file; VirtualiZarr holds them in memory as an xarray dataset and writes them out; Icechunk stores them in a repository whose commits form a timeline of snapshots with a branch and a tag.

kerchunk is a format for references, VirtualiZarr builds references as xarray objects, and Icechunk stores them (and real chunks) in versioned commits.
:::

|  | kerchunk | VirtualiZarr | Icechunk |
|---|---|---|---|
| What it is | a reference file format and scanners | a library that builds references with xarray | a transactional Zarr v3 store |
| Holds real chunks | no | no (in-memory references) | yes, beside virtual ones |
| Versions | no | no | snapshots, branches, tags |
| Atomic updates | no | — | yes, one commit |
| Writes to | JSON, Parquet | kerchunk or Icechunk | object storage |
| Read with | fsspec reference filesystem | (writes for others to read) | any Zarr v3 reader on the session's store |

A snapshot's manifest in symbols

Concept

(bg-storage-formats-a-snapshot-is-a-manifest-from-keys-to-chunks)=
### A snapshot is a manifest from keys to chunks

For snapshot $\sigma$, the manifest maps every chunk key either to a chunk the repo stores itself or to a reference into another file. A commit writes new manifests and metadata and then moves the branch to the new snapshot in one step, so readers see all of a change or none of it.

$$
M_\sigma(\kappa) \in \{ \text{chunk in the repo}, (\mathrm{url}, o, \ell) \}
$$

**Where**

| Symbol | Meaning | Shape | Unit |
|---|---|---|---|
| $\sigma$ | a snapshot id, immutable; branches and tags point at one | string | — |
| $M_\sigma$ | the snapshot's chunk manifest | map `(chunk,)` | refs |

(bg-storage-formats-icechunk-read)=
## How a raster is read in chunks through Icechunk

This is the step the Level 2 collections design takes for granted. Write the six June B12 COGs into a repo as virtual references, then read the site window through Zarr. Five steps, and only one of them is new.

:::{figure} ../images/background/storage_formats/fig07.svg
:label: fig-bg-storage-formats-7
:alt: Five steps: slice the cube, Zarr computes four chunk keys, Icechunk resolves them in the snapshot manifest to byte ranges, the object store fetches four ranges from the original COG, the codec decodes and crops to a 100 by 100 array.

Every step except the third is what any Zarr read does. Icechunk's only job on a read is to say, for snapshot σ, where each key's bytes are.
:::

```python
# Shapes: S = 6 scenes; per scene (y, x) = (5490, 5490) in 121 chunks; window 100 × 100
# Units:  [DN]; references in bytes
import icechunk
import xarray as xr

# --- write once: references, not pixels ---
# config names s3://bkt/ as a virtual chunk container
# not pinned (icechunk)
repo = icechunk.Repository.create(storage, config)
# not pinned (icechunk)
session = repo.writable_session("main")
# not pinned (virtualizarr)
june.vz.to_icechunk(session.store)                              # → 726 refs  refs
# not pinned (icechunk)
snapshot_id = session.commit("B12, June 2026, six scenes")     # → σ

# --- read any time later: Zarr keys → manifest → ranged GETs ---
# not pinned (icechunk)
reader = repo.readonly_session(snapshot_id=snapshot_id)
# not pinned (xarray)
cube = xr.open_zarr(reader.store, consolidated=False)["B12"]   # (time, y, x) lazy
# κ_ij → M_σ(κ_ij) = (url_k, o_k, ℓ_k) → GET → decode
# not pinned (xarray)
site = cube.isel(time=0, y=slice(2000, 2100), x=slice(3050, 3150))  # lazy
# not pinned (xarray)
pixels = site.values                                            # → (100, 100)  [DN]
```

:::{warning} Watch out
Virtual references only work while the original files stay where they are and stay byte-identical. Readers must also be allowed to fetch from the referenced URL prefix (Icechunk calls it a virtual chunk container), and how that is authorised depends on the Icechunk version; check the release you pin.
:::

:::{admonition} Running example
:class: seealso
The repo holds 726 references and a few kilobytes of metadata, not 362 MB of pixels (six bands of 60.3 MB). Reading the site in one June scene fetches the same four tiles as the COG read; reading it in all six scenes fetches 24.
:::

The read path as an operator, with the byte count

::::{card} Use · `xr.open_zarr(session.store)`
*any level · one call per window*

| Group | Name | Note | Shape | Unit |
|---|---|---|---|---|
| In | repo@$\sigma$ | a read-only session on a branch, tag or snapshot id | `()` | — |
|  | $W$ window | an `isel` on the opened array | `(4,)` | px |
| Parameters $\gvect{\theta}$ | none | a read has nothing to fit | `—` |  |
| Constants · in the snapshot | $M_\sigma$ manifest | key → reference for every chunk; read once per session | `(chunk,)` | refs |
|  | array metadata | shape, chunk shape $P$, the COG's codecs, written by VirtualiZarr | `—` | — |
| Estimated in each call | $\kappa_{ij}$ keys | eq. 1, by Zarr | `(chunk,)` | key |
|  | $(\mathrm{url}_k, o_k, \ell_k)$ references | eq. 2, by Icechunk | `(chunk,)` | B |
| Out | $\vect{x}_W$ window | eq. 3; the same pixels as the COG read | `(row, col)` | DN |

$$
\kappa_{ij} = \texttt{B12/c/}i\texttt{/}j, \ (i, j) \in \mathcal{I} \times \mathcal{J}
$$

$$
(\mathrm{url}_k, o_k, \ell_k) = M_\sigma(\kappa_{ij})
$$

$$
\vect{x}_W = \mathrm{crop}_W(\mathrm{decode}(\mathrm{GET}(\mathrm{url}_k, [o_k, o_k + \ell_k))))
$$

*Zarr does eq. 1, Icechunk eq. 2, the object store and the codec eq. 3. Swappable: the snapshot $\sigma$, which pins exactly which files and bytes a read means.*
::::

:::{admonition} Units check: **Does the Icechunk read cost what the COG read costs?**
:class: tip
| Equation | Units and value |
|---|---|
| chunks touched, $\vert \mathcal{I} \times \mathcal{J} \vert$ | → 4, the same tiles 38, 39, 49, 50 |
| bytes per chunk, $\ell_k$ | the COG's own tile lengths, unchanged |
| references in the repo, $S n_t^2$ | 6 · 121 → 726 |
| $\sum_k \ell_k$ | ✓ identical to box 1, plus one manifest read per session |
:::

(bg-storage-formats-compatibility)=
## Compatibility: who can read what

The formats in Part 1 are open standards with many readers. The tools in Part 2 are newer, and each needs its own client, so the choice is also a choice of who can open your data.

:::{figure} ../images/background/storage_formats/fig08.svg
:label: fig-bg-storage-formats-8
:alt: Decision guide: a table goes to GeoParquet; one image on one grid for other tools goes to COG; many images on one grid, N-D or appended goes to Zarr; files you do not own and cannot copy go to virtual references, kept and versioned in Icechunk.

Ask the questions top to bottom and stop at the first yes. The answers are not exclusive: the Level 2 collections design keeps COGs where they are, catalogs them in GeoParquet, and reads them as Zarr through Icechunk.
:::

Readers grouped by what they open. Two of them are already in your stack: `geocloud.cog` reads COGs with Development Seed's async-geotiff (the `[cog]` extra), and geocatalog reads GeoParquet with DuckDB.

| Reader | From | Opens | Gives you | GDAL |
|---|---|---|---|---|
| GDAL, QGIS | OSGeo | COG, GeoParquet, Zarr (v3 in recent releases) | rasters and layers in any GIS | is GDAL |
| rasterio, rioxarray | community | COG, and anything GDAL reads | NumPy; xarray through `engine="rasterio"` | yes |
| odc-stac, stackstac | community | COGs listed in STAC items | a lazy xarray cube `(time, band, y, x)` | yes, through rasterio |
| async-geotiff | Development Seed | COG and GeoTIFF windows and overviews, async, over obstore | NumPy arrays with transform and CRS; no reprojection | no (Rust async-tiff) |
| lazycogs | Development Seed | many COGs found through STAC, cached as stac-geoparquet | a lazy `(band, time, y, x)` xarray DataArray on a target grid | no (async-geotiff, obstore) |
| tifffile | Christoph Gohlke | TIFF and COG as a Zarr store (`return_as="zarr"`); writes fsspec reference JSON | a Zarr array over the TIFF's tiles | no |
| virtual-tiff | VirtualiZarr ecosystem | TIFF and COG, as a VirtualiZarr parser (`VirtualTIFF`) | virtual Zarr v3 references, committed to Icechunk | no |
| xarray + zarr-python | community | Zarr v2 and v3 stores | lazy `Dataset` / `DataTree` | no |
| kerchunk + fsspec | community | reference JSON or Parquet | a Zarr store over the original files | no |
| icechunk | Earthmover | Icechunk repositories (Python and Rust clients) | a Zarr v3 store for xarray at a snapshot | no |
| DuckDB, geopandas | community | GeoParquet | tables, SQL, GeoDataFrames | no |
| Browsers | various | COG (geotiff.js, tilers), Zarr (zarrita), GeoParquet (DuckDB-Wasm) | maps and tables in a web page | no |

Reader support moves fast; this table reflects the projects' docs as of November 2026. Check the versions you pin.

:::{tip} lazycogs and geocatalog
lazycogs does in one call what `geocatalog` does in two: search STAC, cache the hits as GeoParquet, then load a lazy cube on a target grid without GDAL. That overlaps `load_raster_timeseries` (which reads through rasterio) closely enough to be worth a look as an engine behind it, the way async-geotiff already sits behind `geocloud.cog`.
:::

(bg-storage-formats-so-should-you-write-zarr-or-keep-tiffs-and-cogs)=
### So should you write Zarr, or keep TIFFs and COGs?

- **Keep COGs** for anything delivered per scene or opened in a GIS, and for archives others publish. Do not convert a mission's archive to Zarr just to read it: reference it.
- **Write Zarr** when you produce a cube (many dates on one grid, model output, training data) or append over time. That is where Zarr's N-D chunks pay off.
- **Reference, don't copy,** when you need Zarr's interface over files you do not own. VirtualiZarr builds the references; Icechunk keeps them, versioned, next to any real chunks you add.
- **Plain TIFFs that are not COGs** (striped, header at the end) should be converted to COGs before cloud use; a virtual reference to a striped TIFF reads whole strips.
- **Remember the audience of Part 2.** An Icechunk repo is not a plain Zarr folder: a reader needs the Icechunk client. For data you hand to people outside your stack, publish COGs or plain Zarr as well.

(bg-storage-formats-the-numbers-path-by-path)=
## The numbers, path by path

:::{figure} ../images/background/storage_formats/fig09.svg
:label: fig-bg-storage-formats-9
:alt: Bytes fetched before compression: 60.28 MB to download the band, 2.10 MB for a window read by COG, Zarr or Icechunk, 0.02 MB of pixels actually wanted.

All three chunked paths fetch the same four tiles. The gap between the middle and bottom bars is the price of a tile size much larger than the window.
:::

| Path | What is read | Requests | Bytes, before compression |
|---|---|---|---|
| Download the band | the whole file | 1 | 60 280 200 |
| COG window (box 1) | header, tiles 38, 39, 49, 50 | 1 + 4 | 2 097 152 |
| GeoParquet query (box 2) | footer, June row groups, three columns | a few | small, table-dependent |
| Zarr window (box 3) | `zarr.json`, four chunks | 1 + 4 | 2 097 152 |
| Icechunk virtual window (box 4) | manifest, four ranges of the COG | 1 + 4 | 2 097 152 |
| Pixels actually wanted | $100 \times 100$ of uint16 | — | 20 000 |

(bg-storage-formats-where-this-goes-next)=
## Where this goes next

| Idea here | Becomes, in the design docs |
|---|---|
| GeoParquet row-group skipping | geocatalog's working catalog today; the GeoParquet product-catalog adapter ([product catalog](../design/product_catalog.md), F) |
| A Zarr group per scene | `scenes/<id>/` in the repo, read by `load_scenes` ([Level 2 collections](../design/l2_collections.md), C) |
| VirtualiZarr references | virtual ingest of archives, no copy (Level 2 collections, E) |
| Snapshots and commits | `meta/` rows committed with their data, `IcechunkGeoCatalog` (Level 2 collections, A, B) |
| A table stored as columns | the `meta/` group: catalog columns as aligned 1-D Zarr arrays (Level 2 collections, A) |

:::{admonition} Sources and status
:class: dropdown
Sources: [cogeo.org](https://cogeo.org/) (COG); the [GeoParquet](https://geoparquet.org/) 1.1 specification; the [Zarr v3 specification](https://zarr-specs.readthedocs.io/en/latest/v3/core/index.html); the [kerchunk](https://fsspec.github.io/kerchunk/), [async-geotiff](https://developmentseed.org/async-geotiff/latest/), [lazycogs](https://developmentseed.org/lazycogs), [virtual-tiff](https://virtual-tiff.readthedocs.io/en/latest/), [tifffile](https://pypi.org/project/tifffile), [VirtualiZarr](https://virtualizarr.readthedocs.io/en/stable/how_to/usage.html) and [Icechunk](https://icechunk.io/) docs; geotoolz at `640670c` for `CogSource`, `PixelWindow`, `open_catalog` and `build_raster_catalog`'s default sort. Markers: `today (pkg)` ships at that commit; `not pinned (pkg)` is a third-party API not checked against an installed version. The 512-pixel tile size and the six-scene month are illustrative.
:::
