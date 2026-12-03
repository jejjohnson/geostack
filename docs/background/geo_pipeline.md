---
title: "What does every geoscience pipeline do, in order?"
subtitle: "GeoStack · background · question → product → question"
short_title: "The geo pipeline"
description: "Pictures first. Whatever the science, the job has the same outline: find the scenes, read only what you need, cut it into pieces, compute, stitch, and keep the result so that someone can find it again. This page names ten stages for that outline, says what each hands to the next, and runs all ten on one small example. It starts from the eight-stage diagram in geotoolz and adds the two stages that "
label: "bg-geo-pipeline"
date: "2026-11-13"
---

+++ {"part": "abstract"}

Pictures first. Whatever the science, the job has the same outline: find the scenes, read only what you need, cut it into pieces, compute, stitch, and keep the result so that someone can find it again. This page names ten stages for that outline, says what each hands to the next, and runs all ten on one small example. It starts from the eight-stage diagram in geotoolz and adds the two stages that versioned storage and a product catalog bring.

+++

:::{important} TL;DR: Find, compute, keep, and around again
- **Find:** search an archive, catalog what it holds, save only the hits. No pixel is decoded in these three.
- **Compute:** stream the hits as one lazy field, then split → apply → combine, which is xarray's pattern applied to space.
- **Keep:** write the result, *commit* it as a version, *publish* a record of it. The last two are new.
- **Typed seams.** Neighbouring stages hand over an object (a catalog, a field, a patch, a snapshot id), never a bare file path.
- **It is a loop.** A published product is an archive: the next pipeline searches it. Each lap raises the processing level.
- **The test:** all ten stages run on a 24-file archive; the patched NDVI matches the unpatched one to 2e-16, and the product reopened through its record's snapshot id is identical.
:::

(bg-geo-pipeline-the-running-example)=
## The running example

:::{admonition} Running example: **NDVI over one site for June, from a small archive**
:class: seealso
An archive of synthetic two-band scenes (red and near-infrared) on a 10 m UTM grid: four tiles, six dates each. The request is a 5 × 4 km site for June 2026. The answer is one NDVI map, the vegetation index $(\rho_\text{nir} - \rho_\text{red}) / (\rho_\text{nir} + \rho_\text{red})$. Stages 1 to 8 are geotoolz as it ships; stages 9 and 10 use Icechunk and a Parquet table directly.

| Quantity | Value | Source |
|---|---|---|
| Archive | 24 COGs, 25.8 MB | synthetic |
| Scene | 2 × 600 × 600 uint16, 10 m | synthetic |
| Request | 5 × 4 km, 1 to 30 June 2026 | chosen |
| Hits | 6 scenes (2 tiles × 3 dates), 6.4 MB | measured |
| Field | 2 × 400 × 500 | measured |
| Patches | 20 of 128 × 128, stride 96 | measured |
| Product | 400 × 500 float, mean NDVI 0.41 | measured |
| Snapshot id | `VA8A4RKN3DPMS833N72G` | measured |
:::

(bg-geo-pipeline-stages)=
## Ten stages, three acts

(fig-bg-geo-pipeline-1)=
::::::{div}
:class: gs-figure

:::::{div}
:class: gs-gp-stages

::::{div}
:class: gs-gp-acth

<span class="gs-gp-act">Find</span> <span class="gs-gp-actd">no pixel is decoded</span>
::::

::::{div}
:class: gs-gp-row gs-gp-ex

<span class="gs-gp-n">1</span> <span class="gs-gp-nm">Search</span> {span .gs-gp-a}`a question $\to$ file names` <span class="gs-gp-b">an archive's index</span> <span class="gs-gp-v1">STAC · CMR · a folder</span> <span class="gs-gp-v2">24 files</span>
::::

::::{div}
:class: gs-gp-row gs-gp-ex

<span class="gs-gp-n">2</span> <span class="gs-gp-nm">Catalog</span> {span .gs-gp-a}`file names $\to$ rows; a request $\to$ hits` <span class="gs-gp-b">headers only</span> <span class="gs-gp-v1 gs-libs">geocatalog</span> {span .gs-gp-v2}`24 rows $\to$ 6`
::::

::::{div}
:class: gs-gp-row gs-gp-ex

<span class="gs-gp-n">3</span> <span class="gs-gp-nm">Save</span> {span .gs-gp-a}`hits $\to$ hits near the compute` <span class="gs-gp-b">bytes, undecoded</span> <span class="gs-gp-v1 gs-libs">geocatalog · geocloud</span> {span .gs-gp-v2}`6 files, $6.4\ \mathrm{MB}$`
::::

::::{div}
:class: gs-gp-acth

<span class="gs-gp-act">Compute</span> {span .gs-gp-actd}`split $\to$ apply $\to$ combine, on a lazy field`
::::

::::{div}
:class: gs-gp-row gs-gp-in

<span class="gs-gp-n">4</span> <span class="gs-gp-nm">Stream</span> {span .gs-gp-a}`hits $\to$ one lazy field` <span class="gs-gp-b">pixels, on demand</span> <span class="gs-gp-v1 gs-libs">geocatalog · geopatcher</span> {span .gs-gp-v2}`$(2, 400, 500)$`
::::

::::{div}
:class: gs-gp-row gs-gp-in

<span class="gs-gp-n">5</span> <span class="gs-gp-nm">Split</span> {span .gs-gp-a}`field $\to$ patches` <span class="gs-gp-b">pixels</span> <span class="gs-gp-v1 gs-libs">geopatcher</span> {span .gs-gp-v2}`$20 \times (2, 128, 128)$`
::::

::::{div}
:class: gs-gp-row gs-gp-in

<span class="gs-gp-n">6</span> <span class="gs-gp-nm">Apply</span> {span .gs-gp-a}`patch $\to$ patch` <span class="gs-gp-b">pixels</span> <span class="gs-gp-v1 gs-libs">geoops</span> {span .gs-gp-v2}`$20 \times (128, 128)$`
::::

::::{div}
:class: gs-gp-row gs-gp-in

<span class="gs-gp-n">7</span> <span class="gs-gp-nm">Combine</span> {span .gs-gp-a}`patches $\to$ one array` <span class="gs-gp-b">pixels</span> <span class="gs-gp-v1 gs-libs">geopatcher</span> {span .gs-gp-v2}`$(400, 500)$`
::::

::::{div}
:class: gs-gp-acth

<span class="gs-gp-act">Keep</span> <span class="gs-gp-actd">a file, a version, a record</span>
::::

::::{div}
:class: gs-gp-row gs-gp-set

<span class="gs-gp-n">8</span> <span class="gs-gp-nm">Write</span> {span .gs-gp-a}`array $\to$ file or store` <span class="gs-gp-b">a product</span> <span class="gs-gp-v1 gs-libs">geoops.io · geocloud</span> {span .gs-gp-v2}`1 COG, $1.3\ \mathrm{MB}$`
::::

::::{div}
:class: gs-gp-row gs-gp-set

<span class="gs-gp-n">9</span> <span class="gs-gp-nm">Commit</span> {span .gs-gp-a}`store $\to$ snapshot id` <span class="gs-gp-b">a version</span> <span class="gs-gp-new">new</span> <span class="gs-gp-v1 gs-libs">Icechunk</span> <span class="gs-gp-v2">1 snapshot</span>
::::

::::{div}
:class: gs-gp-row gs-gp-set

<span class="gs-gp-n">10</span> <span class="gs-gp-nm">Publish</span> {span .gs-gp-a}`snapshot + recipe $\to$ record` <span class="gs-gp-b">a row</span> <span class="gs-gp-new">new</span> <span class="gs-gp-v1 gs-libs">product catalog</span> <span class="gs-gp-v2">1 row</span>
::::
:::::

:::{div}
:class: gs-figcap
The eight stages of the geotoolz diagram, with two added at the end. Each row says what goes in and what comes out, what the stage actually touches, which package owns it, and the running example's numbers.
:::
::::::

(fig-bg-geo-pipeline-2)=
::::{div}
:class: gs-figure

<div class="gs-gp-counts">
<div class="gs-gp-crow"><span class="gs-gp-cl">Search</span><span class="gs-gp-cells"><span class="gs-gp-cell gs-gp-ex"></span><span class="gs-gp-cell gs-gp-ex"></span><span class="gs-gp-cell gs-gp-ex"></span><span class="gs-gp-cell gs-gp-ex"></span><span class="gs-gp-cell gs-gp-ex"></span><span class="gs-gp-cell gs-gp-ex"></span><span class="gs-gp-cell gs-gp-ex"></span><span class="gs-gp-cell gs-gp-ex"></span><span class="gs-gp-cell gs-gp-ex"></span><span class="gs-gp-cell gs-gp-ex"></span><span class="gs-gp-cell gs-gp-ex"></span><span class="gs-gp-cell gs-gp-ex"></span><span class="gs-gp-cell gs-gp-ex"></span><span class="gs-gp-cell gs-gp-ex"></span><span class="gs-gp-cell gs-gp-ex"></span><span class="gs-gp-cell gs-gp-ex"></span><span class="gs-gp-cell gs-gp-ex"></span><span class="gs-gp-cell gs-gp-ex"></span><span class="gs-gp-cell gs-gp-ex"></span><span class="gs-gp-cell gs-gp-ex"></span><span class="gs-gp-cell gs-gp-ex"></span><span class="gs-gp-cell gs-gp-ex"></span><span class="gs-gp-cell gs-gp-ex"></span><span class="gs-gp-cell gs-gp-ex"></span><span class="gs-gp-ct">24 files</span></span></div>
<div class="gs-gp-crow"><span class="gs-gp-cl">Catalog</span><span class="gs-gp-cells"><span class="gs-gp-cell gs-gp-ex"></span><span class="gs-gp-cell gs-gp-ex"></span><span class="gs-gp-cell gs-gp-ex"></span><span class="gs-gp-cell gs-gp-ex"></span><span class="gs-gp-cell gs-gp-ex"></span><span class="gs-gp-cell gs-gp-ex"></span><span class="gs-gp-ct">6 rows that match</span></span></div>
<div class="gs-gp-crow"><span class="gs-gp-cl">Save</span><span class="gs-gp-cells"><span class="gs-gp-cell gs-gp-ex"></span><span class="gs-gp-cell gs-gp-ex"></span><span class="gs-gp-cell gs-gp-ex"></span><span class="gs-gp-cell gs-gp-ex"></span><span class="gs-gp-cell gs-gp-ex"></span><span class="gs-gp-cell gs-gp-ex"></span><span class="gs-gp-ct">6 files</span></span></div>
<div class="gs-gp-crow"><span class="gs-gp-cl">Stream</span><span class="gs-gp-cells"><span class="gs-gp-cell gs-gp-in"></span><span class="gs-gp-ct">1 field</span></span></div>
<div class="gs-gp-crow"><span class="gs-gp-cl">Split</span><span class="gs-gp-cells"><span class="gs-gp-cell gs-gp-in"></span><span class="gs-gp-cell gs-gp-in"></span><span class="gs-gp-cell gs-gp-in"></span><span class="gs-gp-cell gs-gp-in"></span><span class="gs-gp-cell gs-gp-in"></span><span class="gs-gp-cell gs-gp-in"></span><span class="gs-gp-cell gs-gp-in"></span><span class="gs-gp-cell gs-gp-in"></span><span class="gs-gp-cell gs-gp-in"></span><span class="gs-gp-cell gs-gp-in"></span><span class="gs-gp-cell gs-gp-in"></span><span class="gs-gp-cell gs-gp-in"></span><span class="gs-gp-cell gs-gp-in"></span><span class="gs-gp-cell gs-gp-in"></span><span class="gs-gp-cell gs-gp-in"></span><span class="gs-gp-cell gs-gp-in"></span><span class="gs-gp-cell gs-gp-in"></span><span class="gs-gp-cell gs-gp-in"></span><span class="gs-gp-cell gs-gp-in"></span><span class="gs-gp-cell gs-gp-in"></span><span class="gs-gp-ct">20 patches</span></span></div>
<div class="gs-gp-crow"><span class="gs-gp-cl">Apply</span><span class="gs-gp-cells"><span class="gs-gp-cell gs-gp-in"></span><span class="gs-gp-cell gs-gp-in"></span><span class="gs-gp-cell gs-gp-in"></span><span class="gs-gp-cell gs-gp-in"></span><span class="gs-gp-cell gs-gp-in"></span><span class="gs-gp-cell gs-gp-in"></span><span class="gs-gp-cell gs-gp-in"></span><span class="gs-gp-cell gs-gp-in"></span><span class="gs-gp-cell gs-gp-in"></span><span class="gs-gp-cell gs-gp-in"></span><span class="gs-gp-cell gs-gp-in"></span><span class="gs-gp-cell gs-gp-in"></span><span class="gs-gp-cell gs-gp-in"></span><span class="gs-gp-cell gs-gp-in"></span><span class="gs-gp-cell gs-gp-in"></span><span class="gs-gp-cell gs-gp-in"></span><span class="gs-gp-cell gs-gp-in"></span><span class="gs-gp-cell gs-gp-in"></span><span class="gs-gp-cell gs-gp-in"></span><span class="gs-gp-cell gs-gp-in"></span><span class="gs-gp-ct">20 patches</span></span></div>
<div class="gs-gp-crow"><span class="gs-gp-cl">Combine</span><span class="gs-gp-cells"><span class="gs-gp-cell gs-gp-in"></span><span class="gs-gp-ct">1 array</span></span></div>
<div class="gs-gp-crow"><span class="gs-gp-cl">Write</span><span class="gs-gp-cells"><span class="gs-gp-cell gs-gp-set"></span><span class="gs-gp-ct">1 file</span></span></div>
<div class="gs-gp-crow"><span class="gs-gp-cl">Commit</span><span class="gs-gp-cells"><span class="gs-gp-cell gs-gp-set"></span><span class="gs-gp-ct">1 snapshot</span></span></div>
<div class="gs-gp-crow"><span class="gs-gp-cl">Publish</span><span class="gs-gp-cells"><span class="gs-gp-cell gs-gp-set"></span><span class="gs-gp-ct">1 row</span></span></div>
</div>

:::{div}
:class: gs-figcap
The shape every pipeline has: many candidates narrow to a few, the few become one field, the field fans out into patches and folds back into one result, and the result is kept three ways.
:::
::::

(bg-geo-pipeline-find)=
## Act 1 · Find: from a question to a few files

**Search** asks an archive what it has. **Catalog** turns the answer into a table of footprints, times and paths, so the next question is a query on that table and not another crawl. **Save** brings only the matching files close to where the computing runs. The request itself is an object, a `GeoSlice`: bounds × time × resolution × CRS.

```python
# Shapes: T = 2 bands; H × W = 400 × 500 px (the site); h × w = 128 × 128 px

# --- search ---
    # the archive: here a folder; in production a STAC, CMR or GEE search
    files = sorted(glob.glob(str(ARCHIVE / "*.tif")))             # → 24 paths

    # --- catalog ---
    # today (geocatalog)
    # index once: footprint, CRS, resolution and time per file; no pixels read
    catalog = build_raster_catalog(                               # 24 paths → 24 rows
        files, filename_regex=r"_(?P<date>\d{8})", date_format="%Y%m%d"
    )
    # today (geocatalog)
    # the request: bounds × time × resolution × CRS
    site = gc.GeoSlice(
        bounds=(723000.0, 4375000.0, 728000.0, 4379000.0),
        interval=pd.Interval(
            pd.Timestamp("2026-06-01"), pd.Timestamp("2026-06-30"), closed="both"
        ),
        resolution=(PIXEL_M, PIXEL_M),
        crs=CRS,
    )
    # today (geocatalog)
    hits = catalog.query(site)                                    # 24 rows → 6 rows

    # --- save ---
    # today (geocatalog)
    # fetch only the hits next to the compute; local files stay where they are
    staged = gc.staging.stage(hits, dest=str(WORK / "cache"))     # 6 rows → 6 rows
```

:::{tip} When a Find stage changes shape
- **Search** is a STAC or CMR call in production; here it is a folder listing. Either way it returns names, not data.
- **Catalog** can be skipped only for a one-off. A second question about the same archive is where it pays.
- **Save** has nothing to do when the files are already next to the compute, as here. From a bucket it downloads the hits; with virtual references it records where the bytes are and copies nothing.

*Background: [databases and catalogs](#bg-databases-catalogs) for the table and its indexes; [object storage](#bg-object-storage) for why listing is slow and why only the hits are fetched.*
:::

(bg-geo-pipeline-compute)=
## Act 2 · Compute: split, apply, combine

(fig-bg-geo-pipeline-3)=
:::::::{div}
:class: gs-figure

::::::{div}
:class: gs-scroll

:::::{div}
:class: gs-gp-sc

<span class="gs-gp-hd gs-gp-c1 gs-gp-r1">The field</span> <span class="gs-gp-hd gs-gp-c3 gs-gp-r1 gs-gp-mid">Split</span> <span class="gs-gp-hd gs-gp-c5 gs-gp-r1 gs-gp-mid">Apply</span> <span class="gs-gp-hd gs-gp-c7 gs-gp-r1">Combine</span>

::::{div}
:class: gs-gp-fbox gs-gp-c1 gs-gp-r2s3

<span class="gs-gp-w gs-gp-w0" style="left:4.8%;top:6.4%;width:39%;height:40%"></span> <span class="gs-gp-w gs-gp-w1" style="left:32.7%;top:28.4%;width:39%;height:40%"></span> <span class="gs-gp-w gs-gp-w2" style="left:46%;top:47.5%;width:39%;height:40%"></span>
::::

::::{div}
:class: gs-gp-fbox gs-gp-fsea gs-gp-c7 gs-gp-r2s3

<span class="gs-gp-w gs-gp-w0" style="left:6.4%;top:6.3%;width:49%;height:44%"></span> <span class="gs-gp-w gs-gp-w1" style="left:30.2%;top:28.6%;width:49%;height:44%"></span> <span class="gs-gp-w gs-gp-w2" style="left:41.3%;top:48.6%;width:49%;height:44%"></span>
::::

<span class="gs-gp-ar gs-gp-c2 gs-gp-r2"></span> <span class="gs-gp-ar gs-gp-c4 gs-gp-r2"></span>

::::{div}
:class: gs-gp-pa gs-gp-p0 gs-gp-c3 gs-gp-r2

patch
::::

::::{div}
:class: gs-gp-pa gs-gp-f gs-gp-c5 gs-gp-r2

$f(\cdot)$
::::

<span class="gs-gp-ar gs-gp-c2 gs-gp-r3"></span> <span class="gs-gp-ar gs-gp-c4 gs-gp-r3"></span>

::::{div}
:class: gs-gp-pa gs-gp-p1 gs-gp-c3 gs-gp-r3

patch
::::

::::{div}
:class: gs-gp-pa gs-gp-f gs-gp-c5 gs-gp-r3

$f(\cdot)$
::::

<span class="gs-gp-ar gs-gp-c2 gs-gp-r4"></span> <span class="gs-gp-ar gs-gp-c4 gs-gp-r4"></span>

::::{div}
:class: gs-gp-pa gs-gp-p2 gs-gp-c3 gs-gp-r4

patch
::::

::::{div}
:class: gs-gp-pa gs-gp-f gs-gp-c5 gs-gp-r4

$f(\cdot)$
::::

<span class="gs-gp-join gs-gp-c6 gs-gp-r2s3"></span>

<span class="gs-gp-note gs-gp-n1">overlapping windows, read on demand</span> <span class="gs-gp-note gs-gp-n2">weights fade each patch out towards its edges</span>
:::::
::::::

:::{div}
:class: gs-figcap
xarray's split → apply → combine, on space. Measured on the running example: 20 patches of 128 px with 32 px of overlap give the same NDVI as computing the whole site at once, to 2e-16.
:::
:::::::

**Stream** presents the saved files as one **field**: an array on the request's grid that reads pixels only when a window is asked for. **Split** cuts the field into overlapping patches. **Apply** runs one operator on each patch. **Combine** merges the results, weighting each patch so that the seams disappear.

```python
# --- stream ---
    # today (geocatalog)
    # a Field: the six files as one lazy mosaic on the site's grid
    field = gc.patch.field_for(staged, site)                      # 6 rows → (T, H, W)

    # --- split ---
    # today (geopatcher)
    patcher = gp.SpatialPatcher(
        geometry=gp.spatial.geometry.Rectangular(size=(128, 128), boundary="pad"),
        sampler=gp.spatial.sampler.RegularStride(step=(96, 96)),
        window=gp.spatial.window.Hann(),
        aggregation=gp.spatial.aggregation.OverlapAdd(),
    )
    # today (geoops)
    patches = GridSampler(patcher=patcher)(field)                 # (T, H, W) → 20 × (T, h, w)

    # --- apply ---
    # today (geoops)
    # NDVI = (ρ_nir − ρ_red) / (ρ_nir + ρ_red)
    ndvi = gz.DNToReflectance(scale=1e-4) | gz.NDVI(red=0, nir=1)
    # today (geoops)
    results = ApplyToChips(operator=ndvi)(patches)                # 20 × (T, h, w) → 20 × (h, w)

    # --- combine ---
    # today (geoops)
    # window-weighted merge of the overlaps, back on the site's grid
    merge = MergePatches(
        aggregation=gp.spatial.aggregation.OverlapAdd(), domain=field.domain
    )
    product = merge(results)                                      # 20 × (h, w) → (H, W)
```

Why the merge has no seams (overlap-add)

Let patch $p$ give a result $y_p(n)$ at pixel $n$, with a window weight $w_p(n) \ge 0$ that is largest at the patch's centre and falls towards its edge (zero where the patch does not cover $n$). The merged value is the weighted mean over the patches that cover the pixel:

$$
\hat{y}(n) = \frac{\sum_p w_p(n) y_p(n)}{\sum_p w_p(n)}
$$

For an operator that acts pixel by pixel, such as NDVI, every patch gives the same value at a shared pixel, so $\hat{y}(n) = y(n)$ exactly; the measured difference is 2.2e-16. For an operator that looks at a neighbourhood (a convolution, a neural network), values near a patch edge are less reliable, and the weights are what keep them from showing.

:::{tip} When to split, and how much to overlap
- **Split** when the field does not fit in memory, when patches should run at the same time, or when a model expects a fixed input size.
- **Overlap** at least as far as the operator looks sideways: none for a per-pixel index, the receptive field for a network.
- **Do not split** an operator that needs the whole scene at once (a scene-wide covariance): fit it first, then apply per patch.

*Background: [storage formats](#bg-storage-formats) for how a window read fetches only its tiles; [parallelism](#bg-parallelism) for running the patches at the same time.*
:::

(bg-geo-pipeline-keep)=
## Act 3 · Keep: a file, a version, a record

**Write** puts the result somewhere with its georeference intact. That is where the original eight stages end, and where two problems begin: a half-written result looks like a result, and nobody else knows it exists. **Commit** makes the write a version that appears all at once and can be named for ever. **Publish** adds one row to a product catalog saying what the product is, where it is, which version, and what made it.

```python
# --- write ---
    # today (geoops)
    gz.WriteCOG(path=str(WORK / "ndvi_june.tif"))(product)        # (H, W) → 1 file

    # --- commit ---
    # today (icechunk)
    # the same product into a versioned store: visible all at once, or not at all
    repo = icechunk.Repository.create(
        icechunk.local_filesystem_storage(str(WORK / "products.icechunk"))
    )
    session = repo.writable_session("main")
    values = np.asarray(product)                                  # (H, W)
    array = zarr.create_array(
        session.store, name="ndvi", shape=values.shape, chunks=(256, 256), dtype="f4"
    )
    array[:] = values
    array.attrs["transform"] = [float(v) for v in product.transform]
    array.attrs["crs"] = "EPSG:32630"
    snapshot_id = session.commit("NDVI, site, June 2026")         # → snapshot id

    # --- publish ---
    # today (pipekit)
    # h = SHA-256(stable_json(state) ‖ 0x00 ‖ weights): the recipe's id
    recipe_hash = pipekit_ops.pipeline_hash(ndvi, b"")
    # one row in the product table: what, where, when, from what, by what
    record = {
        "id": "ndvi_site_2026-06",
        "start_time": "2026-06-01",
        "end_time": "2026-06-30",
        "bbox": list(site.bounds),
        "crs": "EPSG:32630",
        "href": "products.icechunk",
        "snapshot_id": snapshot_id,
        "recipe_hash": recipe_hash,
        "sources": [pathlib.Path(path).name for path in hits.gdf["filepath"]],
    }
    pq.write_table(pa.Table.from_pylist([record]), WORK / "products.parquet")

    # --- loop ---
    # the next pipeline's search is a query on the product table
    found = pq.read_table(WORK / "products.parquet").to_pylist()[0]
    reopened = repo.readonly_session(snapshot_id=found["snapshot_id"])
    again = zarr.open_array(reopened.store, path="ndvi")[:]       # → (H, W)
```

The record is the whole of what the next user needs:

```text
{
  "id": "ndvi_site_2026-06",
  "start_time": "2026-06-01",
  "end_time": "2026-06-30",
  "bbox": [
    723000.0,
    4375000.0,
    728000.0,
    4379000.0
  ],
  "crs": "EPSG:32630",
  "href": "products.icechunk",
  "snapshot_id": "VA8A4RKN3DPMS833N72G",
  "recipe_hash": "4b8c154a8762594f\u2026",
  "sources": [
    "S2_A_20260605.tif",
    "S2_A_20260612.tif",
    "S2_A_20260621.tif",
    "S2_B_20260605.tif",
    "S2_B_20260612.tif",
    "S2_B_20260621.tif"
  ]
}
```

:::{tip} When to commit and publish
- **Write only** for a scratch result you will look at once.
- **Commit** when a result may be rewritten or appended to, or when a reader could arrive mid-write.
- **Publish** when anyone else, or any later pipeline, should find the result by place and time.

*Background: [versions and identity](#bg-versions-identity) for snapshots and commits; [databases and catalogs](#bg-databases-catalogs) for the product table.*
:::

(bg-geo-pipeline-loop)=
## The loop

(fig-bg-geo-pipeline-4)=
::::::::{div}
:class: gs-figure

:::::::{div}
:class: gs-scroll

::::::{div}
:class: gs-gp-laps

<span class="gs-gp-title">Publish feeds the next search</span>

:::::{div}
:class: gs-gp-lap

::::{div}
:class: gs-gp-bx gs-gp-ex

<span class="gs-gp-t">L2 reflectance scenes</span>
::::

<span class="gs-gp-ar gs-gp-c2"></span>

::::{div}
:class: gs-gp-bx gs-gp-in

{span .gs-gp-s1}`<span class="gs-libs">search</span> $\to$ $\ldots$ $\to$ <span class="gs-libs">publish</span>`

<span class="gs-gp-s2">the same ten stages</span>
::::

<span class="gs-gp-ar gs-gp-c4"></span>

::::{div}
:class: gs-gp-bx gs-gp-set

<span class="gs-gp-t">NDVI, June, per site</span>

<span class="gs-gp-s2">L3</span>
::::
:::::

::::{div}
:class: gs-gp-elbow

<span class="gs-gp-eL"></span> <span class="gs-gp-eM"></span> <span class="gs-gp-eR"></span>
::::

:::::{div}
:class: gs-gp-lap

::::{div}
:class: gs-gp-bx gs-gp-ex

<span class="gs-gp-t">NDVI, per month</span>
::::

<span class="gs-gp-ar gs-gp-c2"></span>

::::{div}
:class: gs-gp-bx gs-gp-in

{span .gs-gp-s1}`<span class="gs-libs">search</span> $\to$ $\ldots$ $\to$ <span class="gs-libs">publish</span>`

<span class="gs-gp-s2">the same ten stages</span>
::::

<span class="gs-gp-ar gs-gp-c4"></span>

::::{div}
:class: gs-gp-bx gs-gp-set

<span class="gs-gp-t">anomaly vs 5-year mean</span>

<span class="gs-gp-s2">L4</span>
::::
:::::

::::{div}
:class: gs-gp-elbow

<span class="gs-gp-eL"></span> <span class="gs-gp-eM"></span> <span class="gs-gp-eR"></span>
::::

:::::{div}
:class: gs-gp-lap

::::{div}
:class: gs-gp-bx gs-gp-ex

<span class="gs-gp-t">anomalies, per site</span>
::::

<span class="gs-gp-ar gs-gp-c2"></span>

::::{div}
:class: gs-gp-bx gs-gp-in

{span .gs-gp-s1}`<span class="gs-libs">search</span> $\to$ $\ldots$ $\to$ <span class="gs-libs">publish</span>`

<span class="gs-gp-s2">the same ten stages</span>
::::

<span class="gs-gp-ar gs-gp-c4"></span>

::::{div}
:class: gs-gp-bx gs-gp-set

<span class="gs-gp-t">drought alerts</span>

<span class="gs-gp-s2">indicator</span>
::::
:::::

<span class="gs-gp-foot">Each lap searches what the lap before published, and raises the processing level.</span>
::::::
:::::::

:::{div}
:class: gs-figcap
Without publish, the chain ends in a file somebody has to know about. With it, the product catalog is an archive like any other, and a pipeline's output is the next pipeline's input.
:::
::::::::

(bg-geo-pipeline-seams)=
## What crosses each seam

| Between | What is handed over | In the running example |
|---|---|---|
| search → catalog | file names or URIs | 24 paths |
| catalog → save | a `GeoCatalog`: rows of footprint, time, path | 6 rows |
| save → stream | the same catalog, pointing at nearby copies | 6 rows |
| stream → split | a `RasterField`: a lazy array with a grid | (2, 400, 500) uint16 |
| split → apply → combine | a list of `Patch`, each a small `GeoArray` with its place | 20 patches |
| combine → write | one `GeoArray` on the request's grid | (400, 500) float64 |
| write → commit | a store with uncommitted changes | 1 array, 4 chunks |
| commit → publish | a snapshot id | `VA8A4RKN3DPMS833N72G` |
| publish → the next search | a record: id, footprint, time, where, snapshot, recipe | 1 row |

Because each seam is an object with a known shape, a stage can be replaced without touching its neighbours: a different archive behind search, a different operator in apply, a different store behind write.

(bg-geo-pipeline-ladder)=
## The pipeline and the role ladder

(fig-bg-geo-pipeline-5)=
::::{div}
:class: gs-figure

<div class="gs-gp-ladder">
<span class="gs-gp-title">The pipeline is a recipe; each stage is a step</span>
<div class="gs-gp-rec"><span class="gs-gp-reclab">⑥ recipe</span><div class="gs-gp-steps">
<span class="gs-gp-stp"><span class="gs-gp-sn">Search</span><span class="gs-gp-sr">⑤ step</span></span>
<span class="gs-gp-stp"><span class="gs-gp-sn">Catalog</span><span class="gs-gp-sr">⑤ step</span></span>
<span class="gs-gp-stp"><span class="gs-gp-sn">Save</span><span class="gs-gp-sr">⑤ step</span></span>
<span class="gs-gp-stp"><span class="gs-gp-sn">Stream</span><span class="gs-gp-sr">⑤ step</span></span>
<span class="gs-gp-stp"><span class="gs-gp-sn">Split</span><span class="gs-gp-sr">⑤ step</span></span>
<span class="gs-gp-stp gs-gp-stp-apply"><span class="gs-gp-sn">Apply</span><span class="gs-gp-sr">⑤ step</span></span>
<span class="gs-gp-stp"><span class="gs-gp-sn">Combine</span><span class="gs-gp-sr">⑤ step</span></span>
<span class="gs-gp-stp"><span class="gs-gp-sn">Write</span><span class="gs-gp-sr">⑤ step</span></span>
<span class="gs-gp-stp"><span class="gs-gp-sn">Commit</span><span class="gs-gp-sr">⑤ step</span></span>
<span class="gs-gp-stp"><span class="gs-gp-sn">Publish</span><span class="gs-gp-sr">⑤ step</span></span>
</div></div>
<span class="gs-gp-inside">inside Apply</span>
<div class="gs-gp-low"><div class="gs-gp-rungs">
<span class="gs-gp-rung gs-gp-rung-hl">④ algorithm</span>
<span class="gs-gp-rung">③ model</span>
<span class="gs-gp-rung">② strategy</span>
<span class="gs-gp-rung gs-gp-rung-hl">① primitive</span>
<span class="gs-gp-rung">⓪ structure</span>
</div><div class="gs-gp-side"><span class="gs-gp-sp">The lower rungs live inside one stage. They take arrays and know nothing of files, catalogs or snapshots.</span><span class="gs-gp-sp">Orchestration runs the recipe: per site, per month, on a schedule.</span></div></div>
</div>

:::{div}
:class: gs-figcap
How this page meets the role ladder. The ladder describes what is inside a library; the pipeline describes what a job does from start to finish. They meet at rung ⑤: every stage is a step, and the science sits under one of them.
:::
::::

(bg-geo-pipeline-update)=
## What Icechunk and the product catalog change

The two new stages are the visible part. The same two ideas also change four of the original eight. Rows marked proposed are the workstreams of the storage design pages.

| Stage | Today | With Icechunk and a product catalog | Status |
|---|---|---|---|
| Catalog | rows in a GeoParquet file beside the data | rows stored in the repository with the chunks; a snapshot id pins both | proposed · [geotoolz#664](https://github.com/jejjohnson/geotoolz/issues/664) |
| Save | download the hits | record references to the original COGs; copy nothing | proposed · [geotoolz#668](https://github.com/jejjohnson/geotoolz/issues/668) |
| Stream | one mosaic on the request's grid | also: one tree node per scene, each on its own grid | proposed · [geotoolz#666](https://github.com/jejjohnson/geotoolz/issues/666) |
| Write | a COG or a Zarr store | the same, with standard CRS metadata in Zarr | proposed · [geotoolz#667](https://github.com/jejjohnson/geotoolz/issues/667) |
| Commit | — | append in one transaction; the snapshot id is the version | runs here with Icechunk directly; API proposed · [geotoolz#665](https://github.com/jejjohnson/geotoolz/issues/665) |
| Publish | — | one record to a product catalog (GeoParquet, PostGIS, pgstac or a STAC API) | runs here as a Parquet row; API proposed · [geotoolz#671](https://github.com/jejjohnson/geotoolz/issues/671) |
| Stamp (rides along) | the recipe's hash can be computed | written onto every product with the snapshot it read | proposed · [pipekit#235](https://github.com/jejjohnson/pipekit/issues/235) |

(bg-geo-pipeline-times)=
## Where the time went

| Stage | Time | What it did here |
|---|---|---|
| search | 0.3 ms | listed a folder |
| catalog | 55.6 ms | read 24 headers, answered one request |
| save | 7.5 ms | nothing to copy: the files are local |
| stream | 91.7 ms | opened six files as one mosaic |
| split | 3.7 ms | cut 20 windows |
| apply | 10.9 ms | NDVI on 20 patches |
| combine | 3.9 ms | weighted merge |
| write | 41.1 ms | one COG with overviews |
| commit | 21.4 ms | one Icechunk commit |
| publish | 14.7 ms | one Parquet row |

These are local-disk timings on a tiny archive and say little about a real run, where search, save and stream wait on the network and dominate. They are here to show that every stage ran, and that the two new ones are cheap.

(bg-geo-pipeline-where-this-goes-next)=
## Where this goes next

| Stage | Background page | Design page |
|---|---|---|
| Search, catalog | [Databases and catalogs](#bg-databases-catalogs) | [Level 2 collections](../design/l2_collections.md) |
| Save, stream | [Object storage](#bg-object-storage), [storage formats](#bg-storage-formats) | Level 2 collections |
| Split, apply, combine | [Parallelism](#bg-parallelism), [the role ladder](#bg-role-ladder) | [Kinds and roles](../design/kinds_and_roles.md) |
| Write, commit | [Versions and identity](#bg-versions-identity) | Level 2 collections |
| Publish, stamp | Databases and catalogs, versions and identity | [Product catalog](../design/product_catalog.md), [recipe registries](../design/recipe_registries.md) |

:::{admonition} Sources and status
:class: dropdown
Source: the “search · catalog · save · stream · split · apply · combine · write” diagram and README of geotoolz at `640670c`, extended here with commit and publish. The code is one file of 253 lines, run as shown with geotoolz at `640670c`, pipekit at `9e86a56`, icechunk 2.3.1 and zarr 3.4.2 on a synthetic archive. Search is a folder listing and save copies nothing because the archive is local; commit and publish use Icechunk and pyarrow directly and are stand-ins for APIs that are proposed, not shipped. The processing-level labels in the loop figure are illustrative. Every number and listing on the page comes from `notebooks/background/geo_pipeline.py`; its recorded output is `docs/images/background_geo_pipeline/` (results.json).
:::
