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
| Bytes per pixel (uint16) | $\ell_\text{px}$ | size | 2 | B |
| Band, uncompressed | $N_r N_c \ell_\text{px}$ | size | 60 280 200 | B |
| Tile (chunk) side | $P$ | const | 512 | px |
| Tiles per side, total | $N_\text{side}$, $N_\text{side}^2$ | const | 11, 121 | — |
| Site window | $\vect{w} = (r_0, r_1, c_0, c_1)$ | in | 2 000–2 099, 3 050–3 149 | px |
| Scenes over the site in June 2026 | $N_\text{scene}$ | size | 6 | — |
:::

The four read paths as operators, the kinds of object and the symbols

Each read path below is written as an operator: what you pass in, what the format already stores (the <span class="gs-role gs-role-con">constants</span>), what the reader works out on the way (the <span class="gs-role gs-role-est">estimated</span> quantities), and what comes back (the <span class="gs-role gs-role-out">output</span>). Each symbol in the equations takes the colour of its role. None of them has parameters to fit.

**1 · COG window read**

Read a window from a COG. The tile size gives the tiles the window touches, the offsets in the TIFF header give their byte ranges, and the reader fetches exactly those, decodes and crops.

$$
\rEst{\mathcal{I}} = \{ \lfloor r_0 / \rCon{P} \rfloor, \ldots, \lfloor r_1 / \rCon{P} \rfloor \}
$$

$$
\rEst{\mathcal{J}} = \{ \lfloor c_0 / \rCon{P} \rfloor, \ldots, \lfloor c_1 / \rCon{P} \rfloor \}
$$

$$
\rEst{k} = i \rCon{N_\text{side}} + j, \ (i, j) \in \rEst{\mathcal{I}} \times \rEst{\mathcal{J}}
$$

$$
\rOut{\vect{x}_{\vect{w}}} = \mathrm{crop}_{\vect{w}}(\mathrm{decode}(\mathrm{GET}(\mathrm{url}, [\rCon{o_k}, \rCon{o_k} + \rCon{\ell_k}))))
$$

| Role | Symbol | Name | Shape | Unit | Note |
|---|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | url | file address | `()` | — |  |
| | $\rIn{\vect{w}}$ | pixel window | `(4,)` | px |  |
| <span class="gs-role gs-role-par">Parameter</span> | none | |  |  | nothing to fit |
| <span class="gs-role gs-role-con">Constant</span> | $\rCon{P}$ | tile size | `()` | px | from the TIFF header |
| | $\rCon{N_\text{side}}$ | tiles per row | `()` | — | from the TIFF header |
|  | $\rCon{\vect{o}}$ | tile byte offsets | `(tile,)` | B | the TileOffsets tag; entry $k$ is $o_k$ |
| | $\rCon{\vect{\ell}}$ | tile byte lengths | `(tile,)` | B | the TileByteCounts tag; entry $k$ is $\ell_k$ |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{\mathcal{I}}$ | tile rows | `(tile,)` | — | eq. 1 |
| | $\rEst{\mathcal{J}}$ | tile columns | `(tile,)` | — | eq. 2 |
| | $\rEst{k}$ | tile index | `(tile,)` | — | eq. 3 |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\vect{x}_{\vect{w}}}$ | window pixels | `(row, col)` | DN | eq. 4 |

**2 · GeoParquet query**

The same scenes, found by a table query instead of a file name. Row-group statistics rule out whole groups first, and the bbox and time columns then filter the rows that remain.

$$
\rEst{\mathrm{keep}_g} \iff \rCon{\vect{b}_g} \cap \rIn{\vect{b}_\text{query}} \neq \varnothing \wedge \rCon{\mathcal{T}_g} \cap \rIn{\mathcal{T}_\text{query}} \neq \varnothing
$$

$$
\rOut{\mathrm{keep}_n} \iff \rEst{\mathrm{keep}_{g(n)}} \wedge \rCon{\vect{b}_n} \cap \rIn{\vect{b}_\text{query}} \neq \varnothing \wedge \rCon{\mathcal{T}_n} \cap \rIn{\mathcal{T}_\text{query}} \neq \varnothing
$$

| Role | Symbol | Name | Shape | Unit | Note |
|---|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\vect{b}_\text{query}}$ | bounding box | `(4,)` | m |  |
| | $\rIn{\mathcal{T}_\text{query}}$ | time range | `(2,)` | time |  |
| <span class="gs-role gs-role-par">Parameter</span> | none | |  |  | nothing to fit |
| <span class="gs-role gs-role-con">Constant</span> | $\rCon{\vect{b}_g}$ | row-group bounding box | `(group, 4)` | m | from the row-group statistics |
| | $\rCon{\mathcal{T}_g}$ | row-group time range | `(group, 2)` | time | from the row-group statistics |
|  | $\rCon{\vect{b}_n}$ | row bounding box | `(row, 4)` | m | the bbox column |
| | $\rCon{\mathcal{T}_n}$ | row time range | `(row, 2)` | time | the time column |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{\mathrm{keep}_g}$ | row-group filter | `(group,)` | bool | eq. 1 |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\mathrm{keep}_n}$ | row filter | `(row,)` | bool | eq. 2 |

**3 · Zarr chunk read**

The same tiles, addressed by a key instead of an offset. The chunk indices $\mathcal{I} \times \mathcal{J}$ are those of step 1, with chunk shape $(P, P)$, and each pair becomes a key in the store.

$$
\rEst{\kappa_{ij}} = \texttt{B12/c/}i\texttt{/}j
$$

$$
\rOut{\vect{x}_{\vect{w}}} = \mathrm{crop}_{\vect{w}}(\mathrm{decode}(\mathrm{GET}(\rEst{\kappa_{ij}})))
$$

| Role | Symbol | Name | Shape | Unit | Note |
|---|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | store | Zarr store | `()` | — |  |
| | $\rIn{\vect{w}}$ | pixel window | `(4,)` | px |  |
| <span class="gs-role gs-role-par">Parameter</span> | none | |  |  | nothing to fit |
| <span class="gs-role gs-role-con">Constant</span> | $\rCon{P}$ | chunk size | `()` | px | from `zarr.json` |
| | codecs | compression codecs | `—` |  | from `zarr.json` |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{\kappa_{ij}}$ | chunk keys | `(chunk,)` | key | eq. 2 |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\vect{x}_{\vect{w}}}$ | window pixels | `(row, col)` | DN | eq. 3 |

**4 · Icechunk virtual read**

The same keys, resolved to the original COG's bytes. The keys $\kappa_{ij}$ are those of step 3; the snapshot's manifest maps each one to a URL, an offset and a length, so the read fetches from the COG itself.

$$
(\rEst{\mathrm{url}_k}, \rEst{o_k}, \rEst{\ell_k}) = \rCon{\mathrm{ref}_\sigma}(\rEst{\kappa_{ij}})
$$

$$
\rOut{\vect{x}_{\vect{w}}} = \mathrm{crop}_{\vect{w}}(\mathrm{decode}(\mathrm{GET}(\rEst{\mathrm{url}_k}, [\rEst{o_k}, \rEst{o_k} + \rEst{\ell_k}))))
$$

| Role | Symbol | Name | Shape | Unit | Note |
|---|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | repo@$\rIn{\sigma}$ | repository snapshot | `()` | — |  |
| | $\rIn{\vect{w}}$ | pixel window | `(4,)` | px |  |
| <span class="gs-role gs-role-par">Parameter</span> | none | |  |  | nothing to fit |
| <span class="gs-role gs-role-con">Constant</span> | $\rCon{\mathrm{ref}_\sigma}$ | snapshot manifest | `(chunk,)` | refs | |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{\kappa_{ij}}$ | chunk keys | `(chunk,)` | key | eq. 1 |
| | $\rEst{(\mathrm{url}_k, o_k, \ell_k)}$ | chunk references | `(chunk,)` | B | eq. 2 |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\vect{x}_{\vect{w}}}$ | window pixels | `(row, col)` | DN | eq. 3 |

(bg-storage-formats-the-kinds-of-object-on-this-page)=
### The kinds of object on this page

|  | Kind | Dimensions | Example here |
|---|---|---|---|
|  | field | `(row, col)` | the band B12, the window $\vect{x}_{\vect{w}}$ |
|  | vector | `(tile,)` | tile offsets $\vect{o}$, lengths $\vect{\ell}$ |
|  | mask | `(tile,)`, `(row,)` | which tiles, row groups, rows to read |
|  | dataset | `(row, column)`, `(chunk,)` | a catalog table, a chunk manifest |

$r$ indexes pixel rows and $c$ pixel columns, from 0; $i$ and $j$ index tile rows and tile columns; $k$ numbers tiles in file order; $g$ indexes Parquet row groups and $n$ table rows.

| Symbol | Role | Shape | Unit |
|---|---|---|---|
| $\vect{w} = (r_0, r_1, c_0, c_1)$ | in · the window, inclusive bounds | $\mathbb{Z}^4$ `(4,)` | px |
| $P$ | const · tile or chunk side | $\mathbb{Z}_{>0}$ | px |
| $N_\text{side} = \lceil N_c / P \rceil$ | const · tiles per row of tiles | $\mathbb{Z}_{>0}$ | — |
| $\vect{o}, \vect{\ell}$ | const · byte offsets and byte lengths of the tiles; entry $k$ is $o_k$, $\ell_k$ | $\mathbb{Z}^{N_\text{side}^2}$ `(tile,)` | B |
| $\mathcal{I}, \mathcal{J}$ | est · tile rows and columns the window touches | index sets | — |
| $\kappa_{ij}$ | est · the Zarr key of chunk $(i, j)$ | string | key |
| $\mathrm{ref}_\sigma$ | const · manifest of snapshot $\sigma$: key to reference | map `(chunk,)` | refs |
| $\vect{b}_\text{query}$, $\mathcal{T}_\text{query}$ | in · query box and time interval | $\mathbb{R}^4$, interval | m time |
| $\vect{b}_g, \mathcal{T}_g$ | const · bounding box and time range of row group $g$ | `(group, 4)`, `(group, 2)` | m time |
| $\vect{x}_{\vect{w}}$ | out · the pixels of the window | $\mathbb{Z}^{100 \times 100}$ `(row, col)` | DN |

(bg-storage-formats-part1)=
## Part 1 · Three formats, three indexes

(bg-storage-formats-cog)=
## COG: a GeoTIFF you can read in pieces

Our band is one file of 60.3 MB. A plain GeoTIFF stored in strips, or with its header at the end, forces a reader to fetch most of it to find anything. A Cloud-Optimized GeoTIFF puts the header first, stores the image in square tiles, and adds downsampled overviews, so the header alone says exactly which bytes hold which pixels.

(fig-bg-storage-formats-1)=
::::::::{div}
:class: gs-figure

:::::{div}
:class: gs-sf-two

::::{div}
:class: gs-sf-col

{span .gs-sf-title}`The band B12: $11 \times 11$ tiles of $512\ \mathrm{px}$`

:::{div}
:class: gs-sf-g11
<span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="gs-sf-hit"></span><span class="gs-sf-hit"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="gs-sf-hit"></span><span class="gs-sf-hit"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span>
:::
::::

::::{div}
:class: gs-sf-col

{span .gs-sf-title}`Zoom: the 4 tiles the site touches`

:::{div}
:class: gs-sf-zoom
<span class="gs-sf-z">tile 38</span><span class="gs-sf-z">tile 39</span><span class="gs-sf-z">tile 49</span><span class="gs-sf-z">tile 50</span><span class="gs-sf-site"></span>
:::

{span .gs-sf-sitelab}`the site: $100 \times 100\ \mathrm{px}$`
::::
:::::

:::{div}
:class: gs-sf-strip
<span class="gs-sf-hdr">header</span><span class="gs-sf-ov">overviews</span>{span .gs-sf-tiles}`full-res tiles $0 \ldots 120$`<span class="gs-sf-mark" style="left: 49.2%"></span><span class="gs-sf-mark" style="left: 56%"></span>
:::

<span class="gs-sf-note">The file, in byte order (60 MB). The header lists where each tile starts and how long it is.</span>
{span .gs-sf-fetch}`The reader fetches: the header, then 4 byte ranges $\approx$ 2 MB.`

:::{div}
:class: gs-figcap
A COG answers "which bytes hold these pixels?" from its header alone. Our 100 × 100 site straddles a corner shared by four tiles, so four ranges are fetched.
:::
::::::::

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
# k = i N_side + j for (i, j) ∈ 𝓘 × 𝓙; x_w = crop(decode(GET(url, [o_k, o_k + ℓ_k))))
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
k_{ij} = i N_\text{side} + j
$$

  

$$
\mathrm{bytes}(k) = [o_k, o_k + \ell_k)
$$

Overviews repeat the same layout at half, quarter, … resolution, so a zoomed-out view reads small tiles from a small image.

**Where**

| Symbol | Meaning | Shape | Unit |
|---|---|---|---|
| $i, j$ | tile row and tile column | $\mathbb{Z}_{\ge 0}$ | — |
| $N_\text{side}$ | tiles per row of tiles, $\lceil N_c / P \rceil$ | $\mathbb{Z}_{>0}$ | — |
| $o_k, \ell_k$ | TileOffsets and TileByteCounts of tile $k$ | $\mathbb{Z}_{\ge 0}$ | B |

**Use · `CogSource.read_window`**

Works at any level, one call per window. It works out the tiles the window touches from the header, fetches their byte ranges, and returns the pixels as a `GeoArray` with the window's transform.

$$
\rEst{\mathcal{I}} = \{ \lfloor r_0 / \rCon{P} \rfloor, \ldots, \lfloor r_1 / \rCon{P} \rfloor \}
$$

$$
\rEst{\mathcal{J}} = \{ \lfloor c_0 / \rCon{P} \rfloor, \ldots, \lfloor c_1 / \rCon{P} \rfloor \}
$$

$$
\rEst{k} = i \rCon{N_\text{side}} + j
$$

$$
\rOut{\vect{x}_{\vect{w}}} = \mathrm{crop}_{\vect{w}}(\mathrm{decode}(\mathrm{GET}(\mathrm{url}, [\rCon{o_k}, \rCon{o_k} + \rCon{\ell_k}))))
$$

*Nothing is trained. The tile size is the file's choice, and it sets how many bytes a small window costs.*

| Group | Name | Note | Shape | Unit |
|---|---|---|---|---|
| <span class="gs-role gs-role-in">In</span> | url | the COG, on object storage or over HTTP | `()` | — |
|  | $\rIn{\vect{w}}$ window | a `PixelWindow`: row and column offset, height, width | `(4,)` | px |
| <span class="gs-role gs-role-par">Parameters $\gvect{\theta}$</span> | none | a read has nothing to fit | `—` |  |
| <span class="gs-role gs-role-con">Constants · in the file header</span> | $\rCon{P}$, $\rCon{N_\text{side}}$ | TileWidth, and the tile grid it implies | `(), ()` | px |
|  | $\rCon{\vect{o}, \vect{\ell}}$ | TileOffsets, TileByteCounts | `(tile,)` | B |
| <span class="gs-role gs-role-est">Estimated in each call</span> | $\rEst{\mathcal{I}, \mathcal{J}, k}$ tiles touched | eq. 1–3 | `(tile,)` | — |
| <span class="gs-role gs-role-out">Out</span> | $\rOut{\vect{x}_{\vect{w}}}$ window | eq. 4; a `GeoArray` with the window's transform | `(band, row, col)` | DN |

:::{admonition} Units check: **How many bytes does the window cost?**
:class: tip
| Equation | Units and value |
|---|---|
| $N_\text{side} = \lceil 5490 / 512 \rceil$ | px / px → 11 tiles per side, 121 in all |
| $\mathcal{I} = \{ \lfloor 2000 / 512 \rfloor, \lfloor 2099 / 512 \rfloor \}$ | px / px → {3, 4} |
| $\mathcal{J} = \{ \lfloor 3050 / 512 \rfloor, \lfloor 3149 / 512 \rfloor \}$ | px / px → {5, 6} |
| $k = i N_\text{side} + j$ | → tiles 38, 39, 49, 50 |
| $4 P^2 \ell_\text{px}$ | $\mathrm{px^2} \cdot \mathrm{B\ px^{-2}} = \mathrm{B}$ → 2 097 152 B before compression |
| $4 P^2 \ell_\text{px} / (N_r N_c \ell_\text{px})$ | ✓ 3.5 % of the band, for 20 000 B of wanted pixels |
:::

(bg-storage-formats-geoparquet)=
## GeoParquet: a table you can read by column and by place

Before reading any pixel you need the six June scenes that cover the site. That is a table question: which rows have a footprint over $\vect{b}_\text{query}$ and a time inside $\mathcal{T}_\text{query}$? GeoParquet is Parquet with a standard geometry column, and it answers that question without reading the whole table.

(fig-bg-storage-formats-2)=
::::::::{div}
:class: gs-figure

<div class="gs-sf-pq">
<span class="gs-sf-title">A catalog table, stored by column and by row group</span>
<div class="gs-sf-tab"><span class="gs-sf-colh">id</span><span class="gs-sf-colh">filepath</span><span class="gs-sf-colh">start_time</span><span class="gs-sf-colh">geometry</span><span class="gs-sf-colh">bbox</span><span class="gs-sf-colh">cloud</span><span></span><span class="gs-sf-cell"></span><span class="gs-sf-cell"></span><span class="gs-sf-cell"></span><span class="gs-sf-cell"></span><span class="gs-sf-cell"></span><span class="gs-sf-cell"></span><span class="gs-sf-rg"><span class="gs-sf-rgn">row group 0</span><span class="gs-sf-rgs">2025 · skipped</span></span><span class="gs-sf-cell"></span><span class="gs-sf-cell"></span><span class="gs-sf-cell"></span><span class="gs-sf-cell"></span><span class="gs-sf-cell"></span><span class="gs-sf-cell"></span><span class="gs-sf-rg"><span class="gs-sf-rgn">row group 1</span><span class="gs-sf-rgs">Jan–May 2026 · skipped</span></span><span class="gs-sf-cell gs-sf-row"></span><span class="gs-sf-cell gs-sf-read"></span><span class="gs-sf-cell gs-sf-read"></span><span class="gs-sf-cell gs-sf-row"></span><span class="gs-sf-cell gs-sf-read"></span><span class="gs-sf-cell gs-sf-row"></span><span class="gs-sf-rg gs-sf-rg-on"><span class="gs-sf-rgn">row group 2</span><span class="gs-sf-rgs">Jun 2026 · read</span></span><span class="gs-sf-cell"></span><span class="gs-sf-cell"></span><span class="gs-sf-cell"></span><span class="gs-sf-cell"></span><span class="gs-sf-cell"></span><span class="gs-sf-cell"></span><span class="gs-sf-rg"><span class="gs-sf-rgn">row group 3</span><span class="gs-sf-rgs">Jul–Dec 2026 · skipped</span></span></div>
<div class="gs-sf-foot"><span class="gs-sf-fbox">footer: min / max of every column, per row group</span></div>
<span class="gs-sf-fetch">A June query over the site reads 1 row group and 3 columns, and returns 6 rows.</span>
</div>

:::{div}
:class: gs-figcap
The reader starts at the footer, keeps only row groups whose time range and bounding box can match, and fetches only the columns it asks for. Row-group sizes and dates are illustrative.
:::
::::::::

Sorting decides how much a query skips. geocatalog's `build_raster_catalog` sorts rows by `start_time`, then by a Hilbert key of the geometry, by default, so rows close in time and space land in the same row groups.

```python
# Shapes: R rows in the catalog; G row groups; S rows kept
# Units:  bounds in the catalog CRS [m]; times naive UTC
import geocatalog

# today (geocatalog)
catalog = geocatalog.open_catalog("s3://bkt/s2_l2a.parquet")    # footer only → R rows
# keep_g ⇔ b_g ∩ b_query ≠ ∅ ∧ 𝒯_g ∩ 𝒯_query ≠ ∅, then the same test per row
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
\mathrm{keep}_g \iff \vect{b}_g \cap \vect{b}_\text{query} \neq \varnothing \wedge \mathcal{T}_g \cap \mathcal{T}_\text{query} \neq \varnothing
$$

**Where**

| Symbol | Meaning | Shape | Unit |
|---|---|---|---|
| $g$ | a row group, a few thousand to a million rows | $\mathbb{Z}_{\ge 0}$ | — |
| $\vect{b}_g$ | smallest box holding every footprint in group $g$ | $\mathbb{R}^4$ | m |
| $\mathcal{T}_g$ | earliest start and latest end time in group $g$ | interval | time |

(bg-storage-formats-zarr)=
## Zarr: an array split into keyed chunks

A COG is one file with an internal index. Zarr turns the index inside out: each chunk is its own object, its name is computed from its position, and a small JSON file describes the array. Nothing has to be read to find a chunk; the key says where it is.

(fig-bg-storage-formats-3)=
::::::::{div}
:class: gs-figure

<div class="gs-sf-two gs-sf-z3">
<div class="gs-sf-col"><span class="gs-sf-title">The same band as Zarr: one object per chunk</span><div class="gs-sf-g11"><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="gs-sf-hit"></span><span class="gs-sf-hit"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="gs-sf-hit"></span><span class="gs-sf-hit"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span><span class="c"></span></div><span class="gs-sf-meta">zarr.json: shape, chunk shape, data type, codecs</span><span class="gs-sf-fetch">The key is computed from the position: nothing to look up.</span></div>
<div class="gs-sf-keys"><span class="gs-sf-ks">s3://bkt/b12.zarr/</span><span class="gs-sf-km">zarr.json</span><span class="gs-sf-km">B12/zarr.json</span><span class="gs-sf-ks">B12/c/0/0</span><span class="gs-sf-ks">B12/c/0/1</span><span class="gs-sf-ks">…</span><span class="gs-sf-kh">B12/c/3/5</span><span class="gs-sf-kh">B12/c/3/6</span><span class="gs-sf-ks">…</span><span class="gs-sf-kh">B12/c/4/5</span><span class="gs-sf-kh">B12/c/4/6</span><span class="gs-sf-ks">…</span><span class="gs-sf-ks">B12/c/10/10</span></div>
</div>

:::{div}
:class: gs-figcap
Where a COG keeps an index of offsets, Zarr names each chunk by its position. The site window still needs the same four chunks.
:::
::::::::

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

(fig-bg-storage-formats-4)=
::::::::{div}
:class: gs-figure

:::::{div}
:class: gs-sf-map

:::{div}
:class: gs-sf-mrow gs-sf-mhead
<span>COG</span><span></span><span>Zarr</span>
:::

:::{div}
:class: gs-sf-mrow
<span class="gs-sf-box gs-sf-cog">header (IFD)</span><span class="gs-sf-link gs-sf-link-y">metadata</span><span class="gs-sf-box gs-sf-zar">zarr.json</span>
:::

:::{div}
:class: gs-sf-mrow
<span class="gs-sf-box gs-sf-cog">tiles, in byte order</span><span class="gs-sf-link gs-sf-link-y">same bytes</span><span class="gs-sf-box gs-sf-zar">chunks, one object per key</span>
:::

:::{div}
:class: gs-sf-mrow
<span class="gs-sf-box gs-sf-cog">TileOffsets, TileByteCounts</span><span class="gs-sf-link gs-sf-link-y">the index</span><span class="gs-sf-box gs-sf-zar">the key (or a shard index)</span>
:::

:::{div}
:class: gs-sf-mrow
<span class="gs-sf-box gs-sf-cog">DEFLATE / ZSTD (+ predictor)</span><span class="gs-sf-link gs-sf-link-y">same, if the codec exists</span><span class="gs-sf-box gs-sf-zar">codec chain</span>
:::

:::{div}
:class: gs-sf-mrow
<span class="gs-sf-box gs-sf-cog">nodata tag</span><span class="gs-sf-link gs-sf-link-y">direct</span><span class="gs-sf-box gs-sf-zar">fill_value</span>
:::

:::{div}
:class: gs-sf-mrow
<span class="gs-sf-box gs-sf-cog">GeoKeys, geotransform</span><span class="gs-sf-link gs-sf-link-n">needs a convention</span><span class="gs-sf-box gs-sf-zar">attributes: CF spatial_ref, GeoZarr</span>
:::

:::{div}
:class: gs-sf-mrow
<span class="gs-sf-box gs-sf-cog">overviews</span><span class="gs-sf-link gs-sf-link-n">needs a convention</span><span class="gs-sf-box gs-sf-zar">multiscales: one array per level</span>
:::

:::{div}
:class: gs-sf-mrow
{span .gs-sf-box .gs-sf-cog}`$2$-D image (+ bands)`<span class="gs-sf-link gs-sf-link-n">Zarr is more general</span><span class="gs-sf-box gs-sf-zar">any dims: time, band, y, x</span>
:::

:::{div}
:class: gs-sf-legend
<span><span class="gs-sf-lg gs-sf-lg-y"></span>maps directly</span><span><span class="gs-sf-lg gs-sf-lg-n"></span>maps only through an agreed convention</span>
:::

:::::

:::{div}
:class: gs-figcap
The pixels and their compressed tiles map one-to-one. What a GIS needs to place them on the Earth does not, unless both sides agree on a convention.
:::
::::::::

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

(fig-bg-storage-formats-5)=
::::::::{div}
:class: gs-figure

::::{div}
:class: gs-sf-ref

:::{div}
:class: gs-sf-askbox
<span class="gs-sf-muted">Zarr asks for key</span><span class="gs-sf-code gs-sf-hl">B12/c/3/5</span>
:::

<span class="gs-sf-ar"></span>

:::{div}
:class: gs-sf-refbox
<span class="gs-sf-rt">reference</span><span class="gs-sf-code">url: …/B12.tif</span>{span .gs-sf-code}`offset: $o_{38}$`{span .gs-sf-code}`length: $\ell_{38}$`
:::

<span class="gs-sf-note gs-sf-note-l">A Zarr reader only needs the bytes. Where they live is the reference's job.</span>

:::{div}
:class: gs-sf-cogbar
<span class="gs-sf-cog-h"></span><span class="gs-sf-cog-m"></span>
:::

{span .gs-sf-cogcap}`the original COG, untouched: bytes $[o_{38}, o_{38} + \ell_{38})$`
::::

:::{div}
:class: gs-figcap
One reference per chunk turns existing files into a Zarr store without copying a byte.
:::
::::::::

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
# Shapes: N_scene scenes; per scene one (y, x) band in N_side² chunks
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

(fig-bg-storage-formats-6)=
::::::::{div}
:class: gs-figure

::::::{div}
:class: gs-scroll gs-sf-scroll

:::::{div}
:class: gs-sf-three

<span class="gs-sf-title gs-sf-t3">Three ways to hold references to the same six files</span>

::::{div}
:class: gs-sf-card
<span class="gs-sf-cn">kerchunk</span>
<span class="gs-sf-mini"><span class="gs-sf-muted">refs.json</span><span class="gs-sf-code">B12/3.5 → […]</span><span class="gs-sf-code">B12/3.6 → […]</span><span class="gs-sf-muted">…</span></span>
<span class="gs-sf-desc">a file of references<br>no versions, no commits</span>
::::

::::{div}
:class: gs-sf-card
<span class="gs-sf-w gs-sf-wl">write</span><span class="gs-sf-w gs-sf-wr">write</span><span class="gs-sf-cn">VirtualiZarr</span>
<span class="gs-sf-mini gs-sf-mini-ex"><span class="gs-sf-code">Dataset</span><span class="gs-sf-code">time: 6</span><span class="gs-sf-code">y, x: 5490</span><span class="gs-sf-muted">ManifestArray</span></span>
<span class="gs-sf-desc">references in memory,<br>combined with xarray</span>
::::

::::{div}
:class: gs-sf-card gs-sf-card-ice
<span class="gs-sf-cn">Icechunk repo</span>

:::{div}
:class: gs-sf-tl
<span></span><span></span><span class="gs-sf-tagl">tag: jun-2026</span><span class="gs-sf-node gs-sf-node-first"></span><span class="gs-sf-node"></span><span class="gs-sf-node gs-sf-node-on"></span>{span .gs-sf-sl}`$\sigma_1$`{span .gs-sf-sl}`$\sigma_2$`{span .gs-sf-sl}`$\sigma_3$`<span></span><span></span><span class="gs-sf-mainl">main</span>
:::

<span class="gs-sf-chunks"><span class="gs-sf-chunk"></span><span class="gs-sf-chunk"></span><span class="gs-sf-desc">real chunks</span></span>
<span class="gs-sf-desc">+ references to files<br>each commit a snapshot</span>
::::

:::::

:::{div}
:class: gs-sf-files
<span class="gs-sf-file">Jun 1 .tif</span><span class="gs-sf-file">Jun 6 .tif</span><span class="gs-sf-file">Jun 11 .tif</span><span class="gs-sf-file">Jun 16 .tif</span><span class="gs-sf-file">Jun 21 .tif</span><span class="gs-sf-file">Jun 26 .tif</span>
:::

<span class="gs-sf-note">the original COGs stay where they are; all three point into them</span>
::::::

:::{div}
:class: gs-figcap
kerchunk is a format for references, VirtualiZarr builds references as xarray objects, and Icechunk stores them (and real chunks) in versioned commits.
:::
::::::::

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
\mathrm{ref}_\sigma(\kappa) \in \{ \text{chunk in the repo}, (\mathrm{url}, o, \ell) \}
$$

**Where**

| Symbol | Meaning | Shape | Unit |
|---|---|---|---|
| $\sigma$ | a snapshot id, immutable; branches and tags point at one | string | — |
| $\mathrm{ref}_\sigma$ | the snapshot's chunk manifest | map `(chunk,)` | refs |

(bg-storage-formats-icechunk-read)=
## How a raster is read in chunks through Icechunk

This is the step the Level 2 collections design takes for granted. Write the six June B12 COGs into a repo as virtual references, then read the site window through Zarr. Five steps, and only one of them is new.

(fig-bg-storage-formats-7)=
::::::::{div}
:class: gs-figure

:::::{div}
:class: gs-sf-steps

:::{div}
:class: gs-sf-st
<span class="gs-sf-badge">1</span><span class="gs-sf-sn">You slice the cube</span><span class="gs-sf-sc">isel(time=0, y=2000:2100, x=3050:3150)</span><span class="gs-sf-pill">you</span>
:::

:::{div}
:class: gs-sf-st
<span class="gs-sf-badge">2</span><span class="gs-sf-sn">Zarr turns the window into keys</span><span class="gs-sf-sc">B12/c/3/5 · c/3/6 · c/4/5 · c/4/6</span><span class="gs-sf-pill">zarr</span>
:::

:::{div}
:class: gs-sf-st
<span class="gs-sf-badge">3</span>{span .gs-sf-sn}`Icechunk looks each key up in snapshot $\sigma$'s manifest`<span class="gs-sf-sc">key → (url, offset, length)</span><span class="gs-sf-pill">icechunk</span>
:::

:::{div}
:class: gs-sf-st
<span class="gs-sf-badge">4</span><span class="gs-sf-sn">The object store makes 4 ranged GETs on the original COG</span>{span .gs-sf-sc}`$\approx$ 2 MB of compressed tiles`<span class="gs-sf-pill">obstore</span>
:::

:::{div}
:class: gs-sf-st
<span class="gs-sf-badge">5</span><span class="gs-sf-sn">The codec decodes, the window is cropped</span><span class="gs-sf-sc">array (100, 100) of DN</span><span class="gs-sf-pill">codec</span>
:::

:::::

:::{div}
:class: gs-figcap
Every step except the third is what any Zarr read does. Icechunk's only job on a read is to say, for snapshot σ, where each key's bytes are.
:::
::::::::

```python
# Shapes: N_scene = 6 scenes; per scene (y, x) = (5490, 5490) in 121 chunks; window 100 × 100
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
# κ_ij → ref_σ(κ_ij) = (url_k, o_k, ℓ_k) → GET → decode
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

**Use · `xr.open_zarr(session.store)`**

Works at any level, one call per window. Zarr turns the window into chunk keys, Icechunk resolves each key to a byte range in the original COG, and the read returns the same pixels as the COG read.

$$
\rEst{\kappa_{ij}} = \texttt{B12/c/}i\texttt{/}j, \ (i, j) \in \mathcal{I} \times \mathcal{J}
$$

$$
(\rEst{\mathrm{url}_k}, \rEst{o_k}, \rEst{\ell_k}) = \rCon{\mathrm{ref}_\sigma}(\rEst{\kappa_{ij}})
$$

$$
\rOut{\vect{x}_{\vect{w}}} = \mathrm{crop}_{\vect{w}}(\mathrm{decode}(\mathrm{GET}(\rEst{\mathrm{url}_k}, [\rEst{o_k}, \rEst{o_k} + \rEst{\ell_k}))))
$$

*Zarr does eq. 1, Icechunk eq. 2, the object store and the codec eq. 3. Swappable: the snapshot $\sigma$, which pins exactly which files and bytes a read means.*

| Group | Name | Note | Shape | Unit |
|---|---|---|---|---|
| <span class="gs-role gs-role-in">In</span> | repo@$\rIn{\sigma}$ | a read-only session on a branch, tag or snapshot id | `()` | — |
|  | $\rIn{\vect{w}}$ window | an `isel` on the opened array | `(4,)` | px |
| <span class="gs-role gs-role-par">Parameters $\gvect{\theta}$</span> | none | a read has nothing to fit | `—` |  |
| <span class="gs-role gs-role-con">Constants · in the snapshot</span> | $\rCon{\mathrm{ref}_\sigma}$ manifest | key → reference for every chunk; read once per session | `(chunk,)` | refs |
|  | array metadata | shape, chunk shape $P$, the COG's codecs, written by VirtualiZarr | `—` | — |
| <span class="gs-role gs-role-est">Estimated in each call</span> | $\rEst{\kappa_{ij}}$ keys | eq. 1, by Zarr | `(chunk,)` | key |
|  | $\rEst{(\mathrm{url}_k, o_k, \ell_k)}$ references | eq. 2, by Icechunk | `(chunk,)` | B |
| <span class="gs-role gs-role-out">Out</span> | $\rOut{\vect{x}_{\vect{w}}}$ window | eq. 3; the same pixels as the COG read | `(row, col)` | DN |

:::{admonition} Units check: **Does the Icechunk read cost what the COG read costs?**
:class: tip
| Equation | Units and value |
|---|---|
| chunks touched, $\vert \mathcal{I} \times \mathcal{J} \vert$ | → 4, the same tiles 38, 39, 49, 50 |
| bytes per chunk, $\ell_k$ | the COG's own tile lengths, unchanged |
| references in the repo, $N_\text{scene} N_\text{side}^2$ | 6 · 121 → 726 |
| $\sum_k \ell_k$ | ✓ identical to box 1, plus one manifest read per session |
:::

(bg-storage-formats-compatibility)=
## Compatibility: who can read what

The formats in Part 1 are open standards with many readers. The tools in Part 2 are newer, and each needs its own client, so the choice is also a choice of who can open your data.

(fig-bg-storage-formats-8)=
::::::::{div}
:class: gs-figure

<div class="gs-sf-dec"><div class="gs-sf-drow"><span class="gs-sf-q">Is it a table: a catalog, points, polygons?</span><span class="gs-sf-yes">yes</span><span class="gs-sf-ans"><span class="gs-sf-an">GeoParquet</span><span class="gs-sf-as">one row per thing</span></span></div><div class="gs-sf-drow gs-sf-dno"><span class="gs-sf-nolab">no</span></div><div class="gs-sf-drow"><span class="gs-sf-q">One image on one grid, for GIS and web tools?</span><span class="gs-sf-yes">yes</span><span class="gs-sf-ans"><span class="gs-sf-an">COG</span><span class="gs-sf-as">per-scene products</span></span></div><div class="gs-sf-drow gs-sf-dno"><span class="gs-sf-nolab">no</span></div><div class="gs-sf-drow"><span class="gs-sf-q">Many images on one grid, N-D, or appended over time?</span><span class="gs-sf-yes">yes</span><span class="gs-sf-ans"><span class="gs-sf-an">Zarr</span><span class="gs-sf-as">real chunks, can append</span></span></div><div class="gs-sf-drow gs-sf-dno"><span class="gs-sf-nolab">no</span></div><div class="gs-sf-drow"><span class="gs-sf-q">Files you don't own, too big to copy?</span><span class="gs-sf-yes">yes</span><span class="gs-sf-ans"><span class="gs-sf-an">virtual references</span><span class="gs-sf-as">versioned in Icechunk</span></span></div></div>

:::{div}
:class: gs-figcap
Ask the questions top to bottom and stop at the first yes. The answers are not exclusive: the Level 2 collections design keeps COGs where they are, catalogs them in GeoParquet, and reads them as Zarr through Icechunk.
:::
::::::::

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

(fig-bg-storage-formats-9)=
::::::::{div}
:class: gs-figure

<div class="gs-sf-bars"><div class="gs-sf-brow"><span class="gs-sf-bl">Download the band</span><span class="gs-sf-track"><span class="gs-sf-bar gs-sf-b1" style="width: 80.000%"></span><span class="gs-sf-bv">60.28 MB</span></span></div><div class="gs-sf-brow"><span class="gs-sf-bl">COG / Zarr / Icechunk window</span><span class="gs-sf-track"><span class="gs-sf-bar gs-sf-b2" style="width: 2.784%"></span><span class="gs-sf-bv">2.10 MB</span></span></div><div class="gs-sf-brow"><span class="gs-sf-bl">Pixels you wanted</span><span class="gs-sf-track"><span class="gs-sf-bar gs-sf-b3" style="width: 0.026%"></span><span class="gs-sf-bv">0.02 MB</span></span></div><span class="gs-sf-note">bytes fetched before compression, linear scale</span></div>

:::{div}
:class: gs-figcap
All three chunked paths fetch the same four tiles. The gap between the middle and bottom bars is the price of a tile size much larger than the window.
:::
::::::::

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
