# /// script
# dependencies = ["pystac-client", "numpy", "pandas"]
# ///
# ruff: noqa: E501, RUF002, RUF003
"""Gap audit: which episode durations can real overpass calendars identify?

For each site, pull real acquisition times and scene cloud cover from public
STAC catalogues (Sentinel-2, Landsat 8/9, EMIT), build the calendar of valid
overpasses, and report

1. the histogram of gaps between consecutive valid overpasses, and
2. how well a single on-off source's mean episode duration μ_ℓ is identified
   from that calendar (width of the 95 % profile-likelihood interval).

Run:
    uv run gap_audit.py                       # real calendars (needs network)
    uv run gap_audit.py --demo                # synthetic calendar, no network
    uv run gap_audit.py --sites sites.csv --start 2025-01-01 --end 2025-12-31
    uv run gap_audit.py --extra tasked.csv    # add EnMAP / PRISMA / Tanager / GHGSat

sites.csv:  name,lat,lon
tasked.csv: site,sensor,datetime_utc,cloud_cover   (overpasses not in public STAC)

Limits. Cloud is scene-level `eo:cloud_cover`, not the cloud over the site: swap
in a pixel-level mask (SCL, QA_PIXEL, EMIT L2A mask) for the paper. The STAC
part was written without network access and is untested against live endpoints;
the --demo path and the identifiability step are tested. POD values and the
false-positive rate below are placeholders.
"""

from __future__ import annotations

import argparse

import numpy as np
import pandas as pd


# Approximate region centres, placeholders: replace with real MARS source coordinates.
DEFAULT_SITES = [
    ("permian_nm", 32.0, -103.7),
    ("turkmenistan_west", 39.4, 53.8),
    ("hassi_messaoud", 31.7, 6.05),
]

# (catalogue URL, candidate collection ids, sensor label)
CATALOGUES = [
    ("https://earth-search.aws.element84.com/v1", ["sentinel-2-l2a"], "sentinel-2"),
    ("https://earth-search.aws.element84.com/v1", ["landsat-c2-l2"], "landsat"),
    (
        "https://cmr.earthdata.nasa.gov/stac/LPCLOUD",
        ["EMITL2ARFL_001", "EMITL2ARFL.v001"],
        "emit",
    ),
]

# Placeholder mean detectability μ_pd per sensor class and false-positive rate α.
POD = {"sentinel-2": 0.4, "landsat": 0.4, "emit": 0.8}
POD_DEFAULT = 0.8
ALPHA = 0.01

GAP_EDGES_H = [0, 1, 6, 18, 30, 72, 168, np.inf]
GAP_LABELS = ["<1 h", "1-6 h", "6-18 h", "18-30 h", "30 h-3 d", "3-7 d", ">7 d"]


# --------------------------------------------------------------------------- calendars


def fetch_calendar(lat: float, lon: float, start: str, end: str) -> pd.DataFrame:
    """All acquisitions over a point: columns sensor, platform, time (UTC), cloud_cover."""
    from pystac_client import Client

    rows = []
    point = {"type": "Point", "coordinates": [lon, lat]}
    for url, collections, sensor in CATALOGUES:
        client = Client.open(url)
        items = []
        for (
            collection
        ) in collections:  # CMR has renamed collection ids before: try each
            try:
                search = client.search(
                    collections=[collection],
                    intersects=point,
                    datetime=f"{start}/{end}",
                )
                items = list(search.items())
            except Exception as err:
                print(f"  [{sensor}] {collection}: {err}")
                continue
            if items:
                break
        for item in items:
            props = item.properties
            rows.append(
                {
                    "sensor": sensor,
                    "platform": props.get("platform", sensor),
                    "time": pd.to_datetime(
                        props.get("datetime") or props.get("start_datetime"), utc=True
                    ),
                    "cloud_cover": props.get("eo:cloud_cover", np.nan),
                }
            )
        print(f"  [{sensor}] {len(items)} items")
    cal = pd.DataFrame(rows, columns=["sensor", "platform", "time", "cloud_cover"])
    if cal.empty:
        return cal
    # Overlapping tiles give several items for one overpass: keep one per platform per 10 min.
    cal["slot"] = cal["time"].dt.floor("10min")
    cal = (
        cal.sort_values("cloud_cover")
        .drop_duplicates(["platform", "slot"])
        .drop(columns="slot")
    )
    return cal.sort_values("time").reset_index(drop=True)


def demo_calendar(
    rng: np.random.Generator, lon: float = 0.0, days: float = 365.0
) -> pd.DataFrame:
    """Synthetic calendar on nominal orbits, for testing without network."""
    t0 = pd.Timestamp("2025-01-01", tz="UTC")
    rows = []

    def add(day_list, local_hour, jitter_h, sensor):
        for day in day_list:
            hour = (
                local_hour + rng.normal(0, jitter_h) - lon / 15.0
            )  # local solar → UTC
            rows.append(
                {
                    "sensor": sensor,
                    "platform": sensor,
                    "cloud_cover": rng.uniform(0, 100),
                    "time": t0
                    + pd.Timedelta(days=float(np.floor(day)), hours=float(hour)),
                }
            )

    for phase in (0, 5, 2.5):
        add(np.arange(phase, days, 10), 10.6, 0.1, "sentinel-2")
    for phase in (0, 8):
        add(np.arange(phase, days, 16), 10.2, 0.1, "landsat")
    for day in rng.uniform(0, days, rng.poisson(36)):
        add([day], rng.uniform(8, 16), 0.0, "emit")
    return pd.DataFrame(rows).sort_values("time").reset_index(drop=True)


# --------------------------------------------------------------------------- gap histogram


def gap_table(
    cal: pd.DataFrame, lon: float, max_cloud: float
) -> tuple[pd.Series, pd.DataFrame]:
    """Share of gaps between consecutive valid overpasses in each bin, and the valid calendar."""
    valid = cal[cal["cloud_cover"].isna() | (cal["cloud_cover"] <= max_cloud)].copy()
    # Local solar time [h] = UTC hour + lon / 15.
    utc_h = valid["time"].dt.hour + valid["time"].dt.minute / 60
    valid["local_solar_h"] = (utc_h + lon / 15.0) % 24
    gaps_h = valid["time"].diff().dt.total_seconds().dropna() / 3600
    counts = np.histogram(gaps_h, GAP_EDGES_H)[0]
    share = pd.Series(100 * counts / max(counts.sum(), 1), index=GAP_LABELS).round(1)
    return share, valid


# --------------------------------------------------------------------------- identifiability
# Single on-off source: Z(t) ∈ {off, on}, duty cycle π_on, mean episode duration μ_ℓ.
# Relaxation rate r = 1 / (μ_ℓ (1 − π_on));  P(on at t+Δ | on at t) = π_on + (1 − π_on) e^{−rΔ}.


def _transition(pi_on: float, mu_l: float, dt: float) -> np.ndarray:
    # e = exp(−Δt / (μ_ℓ (1 − π_on)))
    e = np.exp(-dt / (mu_l * (1 - pi_on)))
    # rows: from off, from on; columns: to off, to on                      (2, 2)
    return np.array(
        [
            [1 - pi_on * (1 - e), pi_on * (1 - e)],
            [(1 - pi_on) * (1 - e), pi_on + (1 - pi_on) * e],
        ]
    )


def simulate(
    t: np.ndarray, pod: np.ndarray, pi_on: float, mu_l: float, rng
) -> np.ndarray:
    """Detection flags d_k at overpass times t [day]."""
    z = int(rng.random() < pi_on)
    d = np.zeros(len(t), bool)
    for k in range(len(t)):
        dt = t[k] - t[k - 1] if k else 0.0
        z = int(rng.random() < _transition(pi_on, mu_l, dt)[z, 1])
        # P(d_k = 1 | Z) = α + (1 − α) μ_pd,k Z
        d[k] = rng.random() < ALPHA + (1 - ALPHA) * pod[k] * z
    return d


def loglik(
    t: np.ndarray, pod: np.ndarray, d: np.ndarray, pi_on: float, mu_l: float
) -> float:
    """Exact forward-filter log-likelihood: φ_k ∝ φ_{k−1} P(Δt_k) diag(e_k)."""
    phi = np.array([1 - pi_on, pi_on])  # (2,)
    total = 0.0
    for k in range(len(t)):
        dt = t[k] - t[k - 1] if k else 0.0
        phi = phi @ _transition(pi_on, mu_l, dt)  # (2,)
        p_det = np.array([ALPHA, ALPHA + (1 - ALPHA) * pod[k]])  # (2,)
        phi = phi * (p_det if d[k] else 1 - p_det)
        c = phi.sum()
        total += np.log(c)
        phi = phi / c
    return total


def identifiability(valid: pd.DataFrame, pi_on: float, n_rep: int, rng) -> pd.DataFrame:
    """For each true μ_ℓ: share of bounded 95 % intervals and median upper/lower ratio.

    Duty cycle and POD are treated as known, so this is an optimistic bound.
    """
    t = (valid["time"] - valid["time"].iloc[0]).dt.total_seconds().to_numpy() / 86400
    pod = valid["sensor"].map(POD).fillna(POD_DEFAULT).to_numpy()
    grid = np.logspace(np.log10(0.25 / 24), np.log10(300), 50)  # μ_ℓ grid [day]
    rows = []
    for mu_true_h in (3, 12, 24, 72, 240, 720):
        ratios, bounded = [], 0
        for _ in range(n_rep):
            d = simulate(t, pod, pi_on, mu_true_h / 24, rng)
            ll = np.array([loglik(t, pod, d, pi_on, mu) for mu in grid])
            inside = grid[ll >= ll.max() - 1.92]  # 95 % profile interval
            lo, hi = inside.min(), inside.max()
            bounded += lo > grid[0] and hi < grid[-1]
            ratios.append(hi / lo)
        rows.append(
            {
                "true_mu_l_h": mu_true_h,
                "bounded_share": bounded / n_rep,
                "median_ratio": float(np.median(ratios)),
            }
        )
    return pd.DataFrame(rows)


# --------------------------------------------------------------------------- main


def main() -> None:
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    ap.add_argument("--sites", help="CSV with name,lat,lon")
    ap.add_argument("--extra", help="CSV with site,sensor,datetime_utc,cloud_cover")
    ap.add_argument("--start", default="2025-01-01")
    ap.add_argument("--end", default="2025-12-31")
    ap.add_argument(
        "--max-cloud",
        type=float,
        default=30.0,
        help="scene cloud cover [%%] counted as valid",
    )
    ap.add_argument(
        "--pi-on",
        type=float,
        default=0.3,
        help="duty cycle for the identifiability test",
    )
    ap.add_argument("--reps", type=int, default=40)
    ap.add_argument(
        "--demo", action="store_true", help="synthetic calendar, no network"
    )
    ap.add_argument("--out", default="gap_audit")
    args = ap.parse_args()

    rng = np.random.default_rng(0)
    sites = (
        pd.read_csv(args.sites).itertuples(index=False, name=None)
        if args.sites
        else DEFAULT_SITES
    )
    extra = (
        pd.read_csv(args.extra, parse_dates=["datetime_utc"]) if args.extra else None
    )

    shares, idents = {}, []
    for name, lat, lon in sites:
        print(f"\n== {name} ({lat:.2f}, {lon:.2f})")
        cal = (
            demo_calendar(rng, lon)
            if args.demo
            else fetch_calendar(lat, lon, args.start, args.end)
        )
        if extra is not None:
            add = extra[extra["site"] == name]
            cal = (
                pd.concat(
                    [
                        cal,
                        pd.DataFrame(
                            {
                                "sensor": add["sensor"],
                                "platform": add["sensor"],
                                "time": pd.to_datetime(add["datetime_utc"], utc=True),
                                "cloud_cover": add["cloud_cover"],
                            }
                        ),
                    ]
                )
                .sort_values("time")
                .reset_index(drop=True)
            )
        if cal.empty:
            print("  no acquisitions found")
            continue
        share, valid = gap_table(cal, lon, args.max_cloud)
        shares[name] = share
        print(
            f"  {len(cal)} overpasses, {len(valid)} valid; local solar time by sensor [h]:"
        )
        print(
            valid.groupby("sensor")["local_solar_h"]
            .describe()[["count", "min", "50%", "max"]]
            .round(2)
            .to_string()
        )
        print("  gap shares [%]:", share.to_dict())
        valid.to_csv(f"{args.out}_{name}_calendar.csv", index=False)
        if len(valid) >= 10:
            ident = identifiability(valid, args.pi_on, args.reps, rng)
            ident.insert(0, "site", name)
            idents.append(ident)
            print(ident.drop(columns="site").round(2).to_string(index=False))

    if shares:
        pd.DataFrame(shares).to_csv(f"{args.out}_gap_shares.csv")
    if idents:
        pd.concat(idents).to_csv(f"{args.out}_identifiability.csv", index=False)
    print(f"\nwrote {args.out}_*.csv")


if __name__ == "__main__":
    main()
