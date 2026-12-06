"""Fetch the inputs of the Sentinel-1 terrain-correction notebook.

Every setting comes from ``configs/sar_terrain_correction.yaml``. The script
writes, under ``out_dir`` (the DVC stage ``sar_terrain_correction_data``
declares it as its output):

- ``<scene>.SAFE/``: a minimal SAFE folder holding only a window of the GRD
  scene. The product, calibration and noise annotations of one polarisation
  come from Microsoft Planetary Computer's ``sentinel-1-grd`` collection, and
  the measurement is a windowed read of its cloud-optimised GeoTIFF.
  ``geoproducts.sentinel1.read_grd`` reads a whole SAFE product and needs the
  annotation to describe the measurement it reads, so the annotation fields
  it reads are rewritten for the window (see ``_window_annotation``).
- ``dem.tif``: Copernicus GLO-30 heights above EGM2008 around the window,
  from Planetary Computer's ``cop-dem-glo-30`` collection, in its own
  geographic grid.
- ``opera/<granule>_<layer>.tif``: the OPERA RTC-S1 γ⁰ and layover and
  shadow mask layers of each burst, read from ASF over the window on OPERA's
  own UTM grid (Earthdata credentials from a netrc file, through GDAL).
- ``provenance.json``: the source URLs (without tokens), the windows and the
  annotation fields that were rewritten.
"""

from __future__ import annotations

import json
import os
import tempfile
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

import numpy as np
import rasterio
import rasterio.windows
import yaml
from cyclopts import App
from loguru import logger
from pyproj import Transformer
from rasterio.merge import merge
from scipy.interpolate import LinearNDInterpolator


ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "configs" / "sar_terrain_correction.yaml"

app = App(help=__doc__)


def _get_json(url: str, data: dict[str, Any] | None = None) -> dict[str, Any]:
    body = None if data is None else json.dumps(data).encode()
    headers = {"Content-Type": "application/json"} if body else {}
    request = urllib.request.Request(url, data=body, headers=headers)
    with urllib.request.urlopen(request, timeout=120) as response:
        return json.loads(response.read())


def _get_bytes(url: str) -> bytes:
    with urllib.request.urlopen(url, timeout=300) as response:
        return response.read()


def _sas_token(sas_api: str, href: str) -> str:
    """Planetary Computer's anonymous SAS token for the container of ``href``."""
    parts = urllib.parse.urlparse(href)
    account = parts.netloc.split(".")[0]
    container = parts.path.lstrip("/").split("/")[0]
    return _get_json(f"{sas_api}/{account}/{container}")["token"]


def _stac_item(stac_api: str, collection: str, item: str) -> dict[str, Any]:
    return _get_json(f"{stac_api}/collections/{collection}/items/{item}")


def _window_bounds(cfg: dict[str, Any]) -> tuple[float, float, float, float]:
    """The window's UTM bounds, snapped outwards to multiples of the pixel size."""
    window = cfg["window"]
    to_utm = Transformer.from_crs("EPSG:4326", window["crs"], always_xy=True)
    x, y = to_utm.transform(window["centre_lon"], window["centre_lat"])
    half, step = window["half_size_m"], window["pixel_m"]
    left, bottom = (
        np.floor((x - half) / step) * step,
        np.floor((y - half) / step) * step,
    )
    right, top = np.ceil((x + half) / step) * step, np.ceil((y + half) / step) * step
    return float(left), float(bottom), float(right), float(top)


def _lonlat_box(bounds: tuple[float, ...], crs: str, margin: float) -> np.ndarray:
    """Points along the edge of ``bounds`` grown by ``margin``, in lon and lat."""
    left, bottom, right, top = bounds
    left, bottom, right, top = (
        left - margin,
        bottom - margin,
        right + margin,
        top + margin,
    )
    t = np.linspace(0.0, 1.0, 41)
    x = np.concatenate(
        [
            left + (right - left) * t,
            np.full_like(t, right),
            right - (right - left) * t,
            np.full_like(t, left),
        ]
    )
    y = np.concatenate(
        [
            np.full_like(t, bottom),
            bottom + (top - bottom) * t,
            np.full_like(t, top),
            top - (top - bottom) * t,
        ]
    )
    lon, lat = Transformer.from_crs(crs, "EPSG:4326", always_xy=True).transform(x, y)
    return np.stack([lon, lat], axis=-1)


def _set(element: ET.Element, path: str, value: str) -> None:
    found = element.find(path)
    if found is None:
        raise ValueError(f"no {path} in the annotation")
    found.text = value


def _shift_ints(text: str | None, offset: int) -> str:
    return " ".join(str(int(v) - offset) for v in (text or "").split())


def _iso(time: np.datetime64) -> str:
    return str(time.astype("datetime64[us]"))


def _window_annotation(
    xml: bytes, line0: int, col0: int, shape: tuple[int, int]
) -> bytes:
    """The product annotation rewritten for the window that starts at (line0, col0).

    Rewritten: ``numberOfLines``, ``numberOfSamples``, ``productFirstLineUtcTime``
    and ``productLastLineUtcTime`` (t₀ + line0 Δt), ``slantRangeTime`` (the
    two-way delay of the window's first column, interpolated along the
    geolocation grid's nearest line), the constant term of every
    ``srgrCoefficients`` set (g - col0 Δg, so a column is still g/Δg) and
    every ``gr0`` (the same shift), and the line and pixel of every
    geolocation grid point. Fields ``read_grd`` does not read (bursts,
    antenna patterns, swath merging) are left as they are.
    """
    root = ET.fromstring(xml)
    image = root.find("imageAnnotation/imageInformation")
    if image is None:
        raise ValueError("no imageAnnotation/imageInformation in the annotation")
    dt = float(image.findtext("azimuthTimeInterval") or "nan")
    dg = float(image.findtext("rangePixelSpacing") or "nan")
    first = np.datetime64(image.findtext("productFirstLineUtcTime"), "ns")
    first = first + np.timedelta64(round(line0 * dt * 1e9), "ns")
    last = first + np.timedelta64(round((shape[0] - 1) * dt * 1e9), "ns")
    _set(image, "productFirstLineUtcTime", _iso(first))
    _set(image, "productLastLineUtcTime", _iso(last))
    _set(image, "numberOfLines", str(shape[0]))
    _set(image, "numberOfSamples", str(shape[1]))

    points = root.findall(
        "geolocationGrid/geolocationGridPointList/geolocationGridPoint"
    )
    lines = np.array([float(p.findtext("line") or "nan") for p in points])
    pixels = np.array([float(p.findtext("pixel") or "nan") for p in points])
    delays = np.array([float(p.findtext("slantRangeTime") or "nan") for p in points])
    nearest = lines == lines[np.argmin(np.abs(lines - line0))]
    order = np.argsort(pixels[nearest])
    tau0 = np.interp(col0, pixels[nearest][order], delays[nearest][order])
    _set(image, "slantRangeTime", repr(float(tau0)))
    for point in points:
        _set(point, "line", str(int(point.findtext("line") or 0) - line0))
        _set(point, "pixel", str(int(point.findtext("pixel") or 0) - col0))

    shift = col0 * dg
    for conversion in root.findall(
        "coordinateConversion/coordinateConversionList/coordinateConversion"
    ):
        coefficients = (conversion.findtext("srgrCoefficients") or "").split()
        coefficients[0] = repr(float(coefficients[0]) - shift)
        _set(conversion, "srgrCoefficients", " ".join(coefficients))
        _set(conversion, "gr0", repr(float(conversion.findtext("gr0") or 0.0) - shift))
    return ET.tostring(root, encoding="utf-8", xml_declaration=True)


def _window_vectors(xml: bytes, line0: int, col0: int, shape: tuple[int, int]) -> bytes:
    """A calibration or noise annotation with its lines and pixels in the window.

    Range vectors keep every vector, so interpolation between the two around
    the window is unchanged; azimuth noise blocks are clipped to the window
    and dropped when they miss it.
    """
    root = ET.fromstring(xml)
    for path in (
        "calibrationVectorList/calibrationVector",
        "noiseRangeVectorList/noiseRangeVector",
        "noiseVectorList/noiseVector",
    ):
        for vector in root.findall(path):
            _set(vector, "line", str(int(vector.findtext("line") or 0) - line0))
            _set(vector, "pixel", _shift_ints(vector.findtext("pixel"), col0))
    blocks = root.find("noiseAzimuthVectorList")
    if blocks is not None:
        for block in list(blocks):
            l0 = int(block.findtext("firstAzimuthLine") or 0) - line0
            l1 = int(block.findtext("lastAzimuthLine") or 0) - line0
            s0 = int(block.findtext("firstRangeSample") or 0) - col0
            s1 = int(block.findtext("lastRangeSample") or 0) - col0
            if l1 < 0 or s1 < 0 or l0 >= shape[0] or s0 >= shape[1]:
                blocks.remove(block)
                continue
            _set(block, "firstAzimuthLine", str(max(l0, 0)))
            _set(block, "lastAzimuthLine", str(min(l1, shape[0] - 1)))
            _set(block, "firstRangeSample", str(max(s0, 0)))
            _set(block, "lastRangeSample", str(min(s1, shape[1] - 1)))
            _set(block, "line", _shift_ints(block.findtext("line"), line0))
        blocks.set("count", str(len(blocks)))
    return ET.tostring(root, encoding="utf-8", xml_declaration=True)


def _radar_window(
    annotation: bytes, lonlat: np.ndarray, margin: tuple[int, int]
) -> tuple[int, int, int, int]:
    """The GRD (line0, col0, lines, columns) that sees ``lonlat``, with a margin.

    The box's points go to (line, pixel) by linear interpolation in the
    geolocation grid, which is on the ellipsoid; the margin covers the
    terrain's displacement towards the sensor.
    """
    root = ET.fromstring(annotation)
    points = root.findall(
        "geolocationGrid/geolocationGridPointList/geolocationGridPoint"
    )
    grid = np.array(
        [
            [
                float(p.findtext(k) or "nan")
                for k in ("longitude", "latitude", "line", "pixel")
            ]
            for p in points
        ]
    )
    image = root.find("imageAnnotation/imageInformation")
    assert image is not None
    n_lines = int(image.findtext("numberOfLines") or 0)
    n_cols = int(image.findtext("numberOfSamples") or 0)
    line_pixel = LinearNDInterpolator(grid[:, :2], grid[:, 2:])(lonlat)
    if not np.isfinite(line_pixel).all():
        raise ValueError("the window is not inside the GRD scene's geolocation grid")
    line0 = max(int(np.floor(line_pixel[:, 0].min())) - margin[0], 0)
    line1 = min(int(np.ceil(line_pixel[:, 0].max())) + margin[0], n_lines)
    col0 = max(int(np.floor(line_pixel[:, 1].min())) - margin[1], 0)
    col1 = min(int(np.ceil(line_pixel[:, 1].max())) + margin[1], n_cols)
    return line0, col0, line1 - line0, col1 - col0


def _fetch_grd(
    cfg: dict[str, Any], out_dir: Path, lonlat: np.ndarray
) -> dict[str, Any]:
    scene = cfg["scene"]
    pol = scene["pol"].lower()
    item = _stac_item(scene["stac_api"], "sentinel-1-grd", scene["item"])
    measurement = item["assets"][pol]["href"]
    # the item's schema-product asset is the RFI annotation (annotation/rfi/), so
    # the product annotation's href is built from the measurement's folder
    folder, name = measurement.rsplit("/measurement/", 1)
    hrefs = {
        "annotation": f"{folder}/annotation/{Path(name).stem}.xml",
        "calibration": item["assets"][f"schema-calibration-{pol}"]["href"],
        "noise": item["assets"][f"schema-noise-{pol}"]["href"],
        "measurement": measurement,
    }
    token = _sas_token(scene["sas_api"], hrefs["measurement"])
    signed = {k: f"{v}?{token}" for k, v in hrefs.items()}
    logger.info("reading the {} annotations of {}", pol.upper(), scene["item"])
    xml = {k: _get_bytes(signed[k]) for k in ("annotation", "calibration", "noise")}
    line0, col0, n_lines, n_cols = _radar_window(
        xml["annotation"], lonlat, (scene["margin_lines"], scene["margin_columns"])
    )
    shape = (n_lines, n_cols)
    logger.info("GRD window: lines {}+{}, columns {}+{}", line0, n_lines, col0, n_cols)

    safe = out_dir / f"{scene['item']}.SAFE"
    (safe / "annotation" / "calibration").mkdir(parents=True, exist_ok=True)
    (safe / "measurement").mkdir(parents=True, exist_ok=True)
    name = {k: Path(urllib.parse.urlparse(v).path).name for k, v in hrefs.items()}
    (safe / "annotation" / name["annotation"]).write_bytes(
        _window_annotation(xml["annotation"], line0, col0, shape)
    )
    for kind in ("calibration", "noise"):
        (safe / "annotation" / "calibration" / name[kind]).write_bytes(
            _window_vectors(xml[kind], line0, col0, shape)
        )
    window = rasterio.windows.Window.from_slices(
        (line0, line0 + n_lines), (col0, col0 + n_cols)
    )
    with rasterio.open(signed["measurement"]) as src:
        full_shape = (src.height, src.width)
        dn = src.read(1, window=window)
        dtype = src.dtypes[0]
    profile = {
        "driver": "GTiff",
        "height": n_lines,
        "width": n_cols,
        "count": 1,
        "dtype": dtype,
        "compress": "deflate",
        "tiled": True,
    }
    with rasterio.open(
        safe / "measurement" / name["measurement"], "w", **profile
    ) as dst:
        dst.write(dn, 1)
    return {
        "item": scene["item"],
        "hrefs": hrefs,
        "full_shape": list(full_shape),
        "window": {"line0": line0, "col0": col0, "lines": n_lines, "columns": n_cols},
    }


def _fetch_dem(
    cfg: dict[str, Any], out_dir: Path, lonlat: np.ndarray
) -> dict[str, Any]:
    scene, dem = cfg["scene"], cfg["dem"]
    west, south = lonlat.min(axis=0)
    east, north = lonlat.max(axis=0)
    bbox = [float(west), float(south), float(east), float(north)]
    found = _get_json(
        f"{scene['stac_api']}/search",
        {"collections": [dem["collection"]], "bbox": bbox, "limit": 10},
    )["features"]
    hrefs = [f["assets"]["data"]["href"] for f in found]
    if not hrefs:
        raise ValueError(f"no {dem['collection']} tile covers {bbox}")
    token = _sas_token(scene["sas_api"], hrefs[0])
    logger.info("reading {} DEM tile(s) over {}", len(hrefs), bbox)
    sources = [rasterio.open(f"{h}?{token}") for h in hrefs]
    try:
        # the box snapped outwards to the tiles' own cell edges, so no cell moves
        t = sources[0].transform
        snapped = (
            t.c + np.floor((west - t.c) / t.a) * t.a,
            t.f + np.ceil((south - t.f) / t.e) * t.e,
            t.c + np.ceil((east - t.c) / t.a) * t.a,
            t.f + np.floor((north - t.f) / t.e) * t.e,
        )
        heights, transform = merge(sources, bounds=snapped)
        profile = sources[0].profile
    finally:
        for src in sources:
            src.close()
    profile.update(
        driver="GTiff",
        height=heights.shape[1],
        width=heights.shape[2],
        transform=transform,
        compress="deflate",
        tiled=True,
        blockxsize=256,
        blockysize=256,
    )
    with rasterio.open(out_dir / "dem.tif", "w", **profile) as dst:
        dst.write(heights)
        dst.update_tags(vertical_datum=dem["datum"], units="m")
    return {"hrefs": hrefs, "bounds": list(snapped), "shape": list(heights.shape[1:])}


def _opera_env(netrc: Path, cookies: Path) -> dict[str, str]:
    """GDAL's settings for ASF: Earthdata credentials from ``netrc``, a new jar."""
    return {
        "GDAL_HTTP_NETRC": "YES",
        "GDAL_HTTP_NETRC_FILE": str(netrc),
        "GDAL_HTTP_COOKIEFILE": str(cookies),
        "GDAL_HTTP_COOKIEJAR": str(cookies),
        "GDAL_DISABLE_READDIR_ON_OPEN": "EMPTY_DIR",
        # ASF's signed download URLs refuse HEAD requests (403); read with GET only
        "CPL_VSIL_CURL_USE_HEAD": "NO",
        "GDAL_HTTP_MAX_RETRY": "3",
    }


def _fetch_opera(
    cfg: dict[str, Any],
    out_dir: Path,
    bounds: tuple[float, float, float, float],
    netrc: Path,
) -> dict[str, Any]:
    opera = cfg["opera"]
    (out_dir / "opera").mkdir(parents=True, exist_ok=True)
    files = []
    cookies = Path(tempfile.mkdtemp(prefix="opera-")) / "cookies.txt"
    with rasterio.Env(**_opera_env(netrc, cookies)):
        for granule in opera["granules"]:
            for layer in opera["layers"]:
                url = f"/vsicurl/{opera['url']}/{granule}_{layer}.tif"
                with rasterio.open(url) as src:
                    if str(src.crs) != cfg["window"]["crs"]:
                        raise ValueError(
                            f"{granule} is in {src.crs}, not the window's CRS"
                        )
                    step = cfg["window"]["pixel_m"]
                    if (src.transform.c % step, src.transform.f % step) != (0.0, 0.0):
                        raise ValueError(
                            f"{granule}'s grid is not on {step} m multiples"
                        )
                    window = rasterio.windows.from_bounds(
                        *bounds, transform=src.transform
                    )
                    window = window.round_offsets().round_lengths()
                    data = src.read(
                        1,
                        window=window,
                        boundless=True,
                        fill_value=src.nodata if src.nodata is not None else 0,
                    )
                    profile = src.profile
                    profile.update(
                        height=data.shape[0],
                        width=data.shape[1],
                        transform=src.window_transform(window),
                        compress="deflate",
                        tiled=True,
                        blockxsize=256,
                        blockysize=256,
                    )
                path = out_dir / "opera" / f"{granule}_{layer}.tif"
                with rasterio.open(path, "w", **profile) as dst:
                    dst.write(data, 1)
                logger.info("OPERA {} {}: {} pixels", granule[16:31], layer, data.shape)
                files.append(f"{opera['url']}/{granule}_{layer}.tif")
    return {"files": files, "bounds": list(bounds)}


@app.default
def main(
    out_dir: Path = ROOT / "data" / "raw" / "sar_terrain_correction",
    netrc: Path | None = None,
) -> None:
    """Fetch the GRD window, the DEM and the OPERA layers into ``out_dir``.

    Args:
        out_dir: Where the inputs are written; the DVC stage's output.
        netrc: The netrc file with the Earthdata login for ASF; the
            ``EARTHDATA_NETRC`` environment variable if not given, else
            ``~/.netrc``.
    """
    if netrc is None:
        netrc = Path(os.environ.get("EARTHDATA_NETRC", Path.home() / ".netrc"))
    cfg = yaml.safe_load(CONFIG.read_text())
    out_dir.mkdir(parents=True, exist_ok=True)
    bounds = _window_bounds(cfg)
    around = _lonlat_box(bounds, cfg["window"]["crs"], cfg["dem"]["margin_m"])
    grd = _fetch_grd(cfg, out_dir, around)
    dem = _fetch_dem(cfg, out_dir, around)
    opera = _fetch_opera(cfg, out_dir, bounds, netrc.expanduser())
    provenance = {
        "grd": grd,
        "dem": dem,
        "opera": opera,
        "rewritten": _window_annotation.__doc__,
    }
    (out_dir / "provenance.json").write_text(json.dumps(provenance, indent=2) + "\n")
    logger.info("inputs written to {}", out_dir)


if __name__ == "__main__":
    app()
