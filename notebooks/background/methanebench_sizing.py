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
# # Background · MethaneBench sizing sketch
#
# Regenerates the two sizing numbers on `docs/applications/methanebench.md`:
#
# 1. the asymptotic bias of a persistence estimator that ignores false alarms,
#    $\hat{\psi} \to \psi + (1 - \psi) \alpha / \bar{p}_d$;
# 2. the relative error of an annual total estimated from snapshots, with a perfect
#    emission-rate oracle and a known detection curve, as the number of facilities grows.
#
# Pure NumPy, seeded once. Not a stage of the DVC pipeline; run it by hand:
#
#     pixi run -e background python notebooks/background/methanebench_sizing.py
#
# It writes `docs/images/background_methanebench_sizing/results.json`.

# %%
from __future__ import annotations

import json
from pathlib import Path

import numpy as np

SEED = 0
OUT = Path("docs/images/background_methanebench_sizing/results.json")
rng = np.random.default_rng(SEED)

# %% [markdown]
# ## 1. False-alarm bias
#
# Per usable overpass, a site that is on with probability $\psi$ is recorded with
# probability $\psi \bar{p}_d + (1 - \psi) \alpha$. An estimator that divides the
# detection rate by $\bar{p}_d$ alone converges to $\psi + (1 - \psi) \alpha / \bar{p}_d$.

# %%
PD_BAR = 0.75
bias = {
    f"psi={psi}": {
        f"alpha={a}": round(100 * (1 - psi) * a / PD_BAR / psi, 1)
        for a in (0.01, 0.05, 0.08)
    }
    for psi in (0.01, 0.05, 0.10, 0.25)
}
bias

# %% [markdown]
# ## 2. Annual totals from snapshots
#
# Episodes start as a Poisson process (0.05 per day), last an exponential time (mean
# 1.5 days) and carry a lognormal rate (median 300 kg/h, log-sd 1). Usable overpasses
# fall uniformly over the year. Detection follows a logistic curve in $\log Q$ with a
# sensor-specific $Q_{50}$. The annual total is a Horvitz-Thompson estimate from the
# detected rates, each weighted by $1 / p_d(Q)$, with $Q$ known exactly (an oracle).


# %%
def pod(q: float, q50: float, k: float = 3.0) -> float:
    return 1.0 / (1.0 + (q50 / q) ** k)


def facility_year(n_looks: int, q50: float) -> tuple[float, float]:
    t, episodes = 0.0, []
    while True:
        t += rng.exponential(1 / 0.05)
        if t > 365:
            break
        episodes.append((t, t + rng.exponential(1.5), 300.0 * np.exp(rng.normal())))
    truth = sum(q * 24 * (min(b, 365) - a) for a, b, q in episodes) / 1000
    est = 0.0
    for s in rng.uniform(0, 365, n_looks):
        q = sum(q for a, b, q in episodes if a <= s < b)
        if q > 0 and rng.uniform() < pod(q, q50):
            est += q / pod(q, q50)
    return truth, est / n_looks * 24 * 365 / 1000


power = {}
for name, n_looks, q50 in (("emit_like", 15, 250.0), ("s2_like", 50, 1800.0)):
    years = np.array([facility_year(n_looks, q50) for _ in range(2000)])
    truth, est = years[:, 0], years[:, 1]
    rows = {}
    for n in (1, 10, 50, 200):
        errs = []
        for _ in range(1000):
            idx = rng.integers(0, len(truth), n)
            errs.append((est[idx].sum() - truth[idx].sum()) / truth[idx].sum())
        rows[f"n={n}"] = round(100 * float(np.sqrt(np.mean(np.square(errs)))), 1)
    power[name] = {
        "zero_detection_years_pct": round(100 * float(np.mean(est == 0)), 1),
        "relative_rmse_pct": rows,
    }
power

# %%
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(json.dumps({"seed": SEED, "bias_pct": bias, "power": power}, indent=2))
