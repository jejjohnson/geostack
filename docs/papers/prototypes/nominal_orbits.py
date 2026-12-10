"""Nominal-orbit gap audit for the persistency paper proposal (NumPy).

Prints the two tables of the "Feasibility audit" section of
`docs/papers/persistency.md`: the share of gaps between consecutive valid
overpasses, and how well the mean episode duration of a single on-off source
is identified from one year of overpasses. The schedules are assumed nominal
orbits, not real acquisitions; `gap_audit.py` repeats the audit on real
calendars from STAC.

Run: uv run --with numpy python docs/papers/prototypes/nominal_orbits.py
"""

from __future__ import annotations

import numpy as np


rng = np.random.default_rng(42)
T = 365.0


def calendar(mode):
    t = []
    pod = []

    def add(times, lt, jit, p):
        for d in times:
            t.append(np.floor(d) + (lt + rng.normal(0, jit)) / 24)
            pod.append(p)

    for ph in (0, 5, 2.5):
        add(np.arange(ph, T, 10), 10.6, 0.1, 0.4)  # Sentinel-2A/B/C
    for ph in (0, 8):
        add(np.arange(ph, T, 16), 10.2, 0.1, 0.4)  # Landsat 8/9
    if mode == "all":
        add(rng.uniform(0, T, rng.poisson(12)), 11.0, 0.1, 0.8)  # EnMAP (tasked)
        add(rng.uniform(0, T, rng.poisson(12)), 10.5, 0.1, 0.8)  # PRISMA (tasked)
        add(rng.uniform(0, T, rng.poisson(24)), 12.0, 0.3, 0.8)  # Tanager (assumed)
        d = rng.uniform(0, T, rng.poisson(36))  # EMIT, ISS
        for x in d:
            t.append(np.floor(x) + rng.uniform(8, 16) / 24)
            pod.append(0.8)
    t = np.array(t)
    pod = np.array(pod)
    keep = rng.random(len(t)) < 0.6  # clear sky
    o = np.argsort(t[keep])
    return t[keep][o], pod[keep][o]


bins = [0, 1 / 24, 6 / 24, 18 / 24, 30 / 24, 3, 7, 1e9]
lab = ["<1 h", "1-6 h", "6-18 h", "18-30 h", "30 h-3 d", "3-7 d", ">7 d"]
for mode in ("s2l", "all"):
    H = np.zeros(7)
    n = 0
    N = []
    for _r in range(300):
        t, _ = calendar(mode)
        g = np.diff(t)
        H += np.histogram(g, bins)[0]
        n += len(g)
        N.append(len(t))
    print(mode, "valid/yr", np.mean(N).round(1))
    print(
        "  ",
        dict(zip(lab, (100 * H / n).round(1), strict=True)),
        " pairs/yr <18h:",
        (H[:3].sum() / 300).round(1),
    )
# identifiability of mean duration, two-state chain
pi = 0.3
alpha = 0.01


def sim(t, pod, mu):
    b = 1 / mu
    lam = b / (1 - pi)
    z = rng.random() < pi
    d = np.zeros(len(t), bool)
    tp = t[0]
    for k in range(len(t)):
        e = np.exp(-lam * (t[k] - tp))
        pon = pi + (1 - pi) * e if z else pi * (1 - e)
        z = rng.random() < pon
        tp = t[k]
        d[k] = rng.random() < (alpha + (1 - alpha) * pod[k] if z else alpha)
    return d


def ll(t, pod, d, mu):
    lam = 1 / mu / (1 - pi)
    phi = np.array([1 - pi, pi])
    L = 0
    tp = t[0]
    for k in range(len(t)):
        e = np.exp(-lam * (t[k] - tp))
        tp = t[k]
        P = np.array(
            [[1 - pi * (1 - e), pi * (1 - e)], [(1 - pi) * (1 - e), pi + (1 - pi) * e]]
        )
        phi = phi @ P
        pd = np.array([alpha, alpha + (1 - alpha) * pod[k]])
        phi = phi * (pd if d[k] else 1 - pd)
        c = phi.sum()
        L += np.log(c)
        phi /= c
    return L


grid = np.logspace(np.log10(0.25 / 24), np.log10(300), 50)
print("true mu | mode | bounded CI frac | median CI factor (upper/lower)")
for mode in ("s2l", "all"):
    for mu in [3 / 24, 12 / 24, 1, 3, 10, 30]:
        fac = []
        bd = 0
        R = 60
        for _r in range(R):
            t, pod = calendar(mode)
            d = sim(t, pod, mu)
            L = np.array([ll(t, pod, d, m) for m in grid])
            ok = L.max() - 1.92 <= L
            lo, hi = grid[ok].min(), grid[ok].max()
            if lo > grid[0] and hi < grid[-1]:
                bd += 1
            fac.append(hi / lo)
        print(f"{mu * 24:6.0f} h | {mode} | {bd / R:.2f} | {np.median(fac):.0f}")
