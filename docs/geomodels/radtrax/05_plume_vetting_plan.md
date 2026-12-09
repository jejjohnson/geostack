---
title: "Plume vetting: where it lives and how it lands"
subtitle: "radtrax · 5 · Placement and plan across radtrax, geotoolz, plumax and geostack"
short_title: "radtrax · 5 · Vetting plan"
description: "Where plume vetting lives in the stack and how it lands: the ownership rules, the decisions, one candidate end to end across geotoolz and radtrax, an audit of the code today, four workstreams, testing gates and sequencing."
keywords:
  - radtrax
  - geotoolz
  - plume vetting
  - workstreams
  - plan
numbering:
  heading_1: true
  heading_2: true
  figure: true
  table: true
  code: true
---

+++ {"part": "abstract"}

**Plume vetting goes into radtrax, as a new `radtrax.retrieval.vetting` subpackage beside the matched filter, with a GeoTensor operator in `radtrax.geo`.**
None of the stack's packages merges into another and nothing moves: vetting is new code that calls radtrax's forward model, geotoolz's masks through the `[geo]` extra, and nothing in plumax.
The source report proposed `plumax.vet`; the ownership rules forbid it, because plumax would have to import radtrax's transmittance and vetting knows nothing about plume physics ([radtrax · 4](04_plume_vetting.md) has the method).

- **A. The vetting kernel.** Seeds, one-to-one pairing, the ratio spectrum, the profile fit, $D_{\text{norm}}$ and the scene null exist only in the reference code, in NumPy scripts. They become array functions in `radtrax.retrieval.vetting`, JAX where they are differentiable.
- **B. The transmittance and the windows.** The reference code reads its transmittance from MODTRAN tables, or in its newer package from a fixed file. radtrax's `ForwardModel` gives the scene's own $E(\Delta X)$ in one `vmap`, and a `VettingWindow` records each gas's fitting and pairing bands.
- **C. The GeoTensor operator.** A matched-filter map and candidate masks on EMIT scenes are GeoTensors. `radtrax.geo.PlumeVetting` runs the kernel per candidate and returns one `xarray.Dataset`, behind `radtrax[geo]` like the matched-filter operators.
- **D. Validation and operations.** The thresholds are set on real scenes, not in the library. The EMIT validation scenes of radtrax's v1 fix them, and the digest, the analyst queue and the archive runs are geostack experiments and geoapps watchlists.

End state: georeader reads the scene; geotoolz grows masks; radtrax computes the matched filter, the transmittance and the vetting scores; plumax turns vetted masks into emission rates; geostack calibrates the thresholds; geoapps alerts.
Out of scope: the candidate detector (a GeoML model), a Bayesian posterior on the column, and joint multi-gas fits.

+++

:::{note} About this page
:class: dropdown

| | |
|---|---|
| **Status** | Proposal. No vetting code exists in the stack (radtrax at `8c49ff1`, 5 December 2026). The plan is filed as radtrax's wave 5: epic [radtrax#146](https://github.com/jejjohnson/radtrax/issues/146), workstreams A to D as [#147](https://github.com/jejjohnson/radtrax/issues/147), [#153](https://github.com/jejjohnson/radtrax/issues/153), [#156](https://github.com/jejjohnson/radtrax/issues/156) and [#158](https://github.com/jejjohnson/radtrax/issues/158), and the target notebook as draft PR [radtrax#162](https://github.com/jejjohnson/radtrax/pull/162) |
| **Reading time** | about 20 minutes |
| **Audience** | whoever builds the vetting module, and anyone reviewing where detection code goes |
| **Companions** | [radtrax · 4](04_plume_vetting.md) (the method, the running example, the corrections to the source report); [package boundaries](../package_boundaries.md) (the five ownership rules); [radtrax · 3](03_design.md) (the forward model); [plumax · 1](../plumax/01_emission_rate.md) (what vetted plumes feed) |
| **Code checked against** | `main` of radtrax `9989007`, geotoolz `9c41acd`, plumax `f90cf48` and vardax `6295c80` (15 October 2026); emit-sds/plume-vetting `47fc6ad`. Read on 16 October 2026 |
| **Running example** | the scene of [radtrax · 4](04_plume_vetting.md#rx4-running), from its notebook (see that page for where it lives today); names marked `proposed (X)` are what workstream X adds |
:::

(rx5-rules)=
## Ownership rules

Vetting is a retrieval on radiances, so it lives with the matched filter in radtrax, and everything above it consumes its results without importing it.

```{code-block} text
  georeader                  EMIT L1B cubes, geometry, SRFs (read-only)
      │
      ▼
  geotoolz                   masks, morphology, GeoTensor carriers
      ┊  [geo] extra only
      ▼
  radtrax                    forward model · matched filter
  ╔══════════════════════╗   retrieval.vetting   (arrays)
  ║ vetting (new)        ║   geo.PlumeVetting    (GeoTensors)
  ╚══════════════════════╝
      │
      ▼
  plumax                     IME and flux on vetted masks
      ┊  results only (Datasets, masks), no import
      ▼
  geostack · geoapps         thresholds, archive runs, alerts
```

1. **radtrax** owns the vetting kernel, its transmittance and its windows. It never imports plumax (gate P3), and its base install stays free of geotoolz and georeader (gate P5): morphology inside the kernel is a JAX max-pool, and geotoolz's `dilate_mask` is used only in `radtrax.geo`.
2. **geotoolz** owns generic mask morphology (`dilate_mask`, `DilateMask`) and never imports radtrax (gate P2). It gets no vetting code: pairing by spectral similarity is generic, but its only consumer is vetting, and the [package boundaries](../package_boundaries.md) answer to "is the matched filter radiative transfer?" applies to its second test too.
3. **plumax** owns what happens to a plume after it is vetted (the integrated mass enhancement, the cross-sectional flux) and takes candidate masks as boolean arrays. It never vets.
4. **georeader** stays read-only. Vetting reads EMIT's radiance, geometry and band centres through radtrax's EMIT instrument (radtrax#114), never by patching georeader.
5. **vardax** is not involved. The vetting fit has at most a dozen parameters and a closed form per column; the variational machinery stays for radtrax's optimal estimation (radtrax#110).
6. **GeoML** owns any learned candidate detector. Its output reaches vetting as masks, so vetting does not depend on which detector made them.
7. **geostack and geoapps** own thresholds, the digest, the analyst queue and archive runs. Library code returns scores; it never decides to alert.

(rx5-decisions)=
## Decisions this plan takes

Each is recommended with its alternative; flip any before issues open.

:::{table} The plan's decisions.
:label: tbl-rx5-decisions
| ID | Question | Recommended | Alternative |
|---|---|---|---|
| D1 | Home of the kernel | `radtrax.retrieval.vetting`, beside the matched filter | `plumax.vet`, as the source report proposes: breaks rule 3 and would import radtrax's transmittance |
| D2 | Transmittance | per scene from `ForwardModel`, $E(\Delta X)$ on a grid of 801 columns | a precomputed table over (air mass, water vapour, elevation, $\Delta X$), as the reference code's MODTRAN tables; worth it only for archive throughput, on `BandTable`'s pattern |
| D3 | Fit | profile over $\Delta X$, closed-form least squares for a Legendre continuum, JAX | Levenberg–Marquardt with optimistix: no grid, but a starting point and wandering at saturation |
| D4 | Decision rule | report $D_{\text{norm}}$ and the scene-null p-value $\hat p$; the threshold is a config | $D_{\text{norm}} < 0.3$ inside the library, as the digest does |
| D5 | Operational modes | geostack DVC experiments and geoapps watchlists | `daily_digest` and alert sinks in the library, as the source report's sugar layer |
:::

(rx5-running)=
## How the packages compose: one candidate, end to end

The running example is [radtrax · 4](04_plume_vetting.md#rx4-running)'s scene: 64 × 64 pixels, 39 channels of which 9 absorb, a methane plume (A) and a carbonate patch (B) that the matched filter scores twice as high.
The stages below follow candidate A through the proposed API; the numbers are radtrax · 4's.

(rx5-stage-1)=
### Stage 1: the scene's transmittance (radtrax)

**TL;DR.** Build the band transmittance of a methane enhancement for this scene's geometry and atmosphere, once per scene.

**Problem.** With $y_b(\Delta X)$ the band radiance for unit albedo and a column enhancement $\Delta X$ in the bottom layer, the fit needs $E_b(\Delta X) = y_b(\Delta X) / y_b(0)$ for $b = 1, \dots, B$ on a grid of $D$ columns ([radtrax · 4](04_plume_vetting.md#rx4-stage-1)).

```{code-block} python
# Shapes: B = 9 bands; D = 801 columns, 0 to 0.4 mol/m²
# Today: two ForwardModel calls per column, written out in the notebook
y = jax.vmap(lambda d: model(atm.add_column("CH4", d), Lambertian(1.0), geometry))(grid)
E = y / y[0]                                                  # (D,) → (D, B)   today
# After: one function, the same arrays
# E_b(ΔX) = y_b(state + ΔX) / y_b(state)
E = vetting.transmittance_table(model, atm, geometry, grid, gas="CH4")  # (D, B)  proposed (B)
```

The forward model is the one radtrax's matched-filter targets already use, so the vetting fit and the matched filter see the same methane.

(rx5-stage-2)=
### Stage 2: candidates (georeader → radtrax → GeoML or geotoolz)

**TL;DR.** Score the scene with the matched filter and take candidate masks from whatever detector the pipeline uses.

**Problem.** The matched filter $\widehat{\Delta X}_{\text{MF}} = t^\top \Sigma^{-1} (z - \mu) / t^\top \Sigma^{-1} t$ on log-radiance $z$ gives a map $(H, W)$; a detector returns $N_c$ boolean masks $M_j \in \{0, 1\}^{H \times W}$.

```{code-block} python
# Shapes: H = W = 64; B = 39 channels; N_c = 2 candidates
mf = apply_image(np.log(L), mu, estimate_cov_shrunk(np.log(L), mu), target)  # (H, W)  today
masks = np.stack([mask_A, mask_B])                            # (N_c, H, W) bool   user
# a GeoML detector or geotoolz thresholding returns the same (N_c, H, W) stack
```

Masks as arrays are the interface, so the detector, plumax's `PlumeMask` after its move (plumax#134) or a hand-drawn polygon all feed vetting the same way.

(rx5-stage-3)=
### Stage 3: vet one candidate (radtrax)

**TL;DR.** Seeds, pairs, ratio, fit and score for one mask, in one call.

**Problem.** For mask $M$: seeds $I$ (top 40 by matched filter, grown by one pixel), a one-to-one pairing $\pi^\star$ to a background pool $O$ on out-of-band spectra, the ratio $R(\lambda)$, the fit $(\widehat{\Delta X}, \hat c)$ of $P(\lambda; c) E(\lambda; \Delta X)$, and $D_{\text{norm}}$ ([radtrax · 4](04_plume_vetting.md#rx4-score)).

```{code-block} python
# Shapes: H = W = 64; B = 39 channels, 9 in band; K = 3 Legendre terms
window = vetting.VettingWindow.ch4(in_band_nm=(2290, 2360))     #              proposed (B)
# I = grow(top_k(MF | M))
seeds = vetting.select_seeds(mf, mask_A, k=40, cap_percentile=99)   # (H, W) → (H, W)   proposed (A)
# O = {|MF| < 2σ} ∖ ∪ M_j near I;  π⋆ = argmin Σ ‖s(i) − s(π(i))‖₂, best half kept
pairs = vetting.pair_pixels(cube, mf, seeds, window, exclude=masks, keep=0.5)  # → (n,), (n,)  proposed (A)
# R(λ) = mean L_in / mean L_out
R = vetting.ratio_spectrum(cube, pairs, window)                     # (n, B) → (9,)     proposed (A)
# (ΔX̂, ĉ) = argmin ‖R − P(c) ⊙ E(ΔX)‖²
fit = vetting.fit_transmittance(R, E, grid, degree=2)               # (9,) → TransmittanceFit  proposed (A)
# D_norm = mean|q − E(ΔX̂)| / mean|q − q̄|,  q = R / P(ĉ)
score = vetting.d_norm(R, fit)                                      # () → 0.14          proposed (A)
```

The kernel returns scores and the spectra behind them, so an analyst's view plots `R / fit.continuum` against `fit.transmittance`, as [radtrax · 4](04_plume_vetting.md#fig-rx4-fits) does.

(rx5-stage-4)=
### Stage 4: the scene's null and the result (radtrax, behind `[geo]`)

**TL;DR.** Vet 100 moved copies of each mask and return every candidate's scores in one Dataset.

**Problem.** For $N = 100$ copies $M_k$ of $M$, rotated and translated off every candidate, $\hat p = \frac{1}{N} \sum_k \mathbb{1}[D_{\text{norm}}(M_k) \le D_{\text{norm}}(M)]$.

```{code-block} python
# Shapes: N = 100 copies; N_c candidates; B = 9 in-band bands
copies = vetting.null_masks(mask_A, n=100, exclude=masks, key=key)    # (N, H, W)      proposed (A)
# p̂ = mean 1[D_norm(M_k) ≤ D_norm(M)]
# Dataset over candidate: delta_x, d_norm, p_null, n_pairs; ratio, continuum, fit over band
ds = radtrax.geo.PlumeVetting(window=window, n_null=100)(cube_gt, mf_gt, masks)  # proposed (C)
# A: ΔX̂ = 1,737 ppm·m, D_norm = 0.14, p̂ = 0.00;  B: 0 ppm·m, 1.00, 0.42
```

The operator is a pipekit `Operator` like `radtrax.geo.MatchedFilter`, so a pipeline chains the matched filter, a detector and vetting without leaving GeoTensors.

(rx5-stage-5)=
### Stage 5: after the decision (plumax, geostack, geoapps)

**TL;DR.** A threshold from configuration turns scores into alerts; vetted masks go on to the emission rate.

**Problem.** The decision rule $D_{\text{norm}} < \tau_D$ and $\hat p < \tau_p$ has thresholds that depend on the window, the continuum's degree and the sensor ([radtrax · 4](04_plume_vetting.md#rx4-open-questions)), so they are settings, calibrated per sensor in geostack.

```{code-block} python
# Shapes: N_c candidates
# accept = D_norm < τ_D ∧ p̂ < τ_p, thresholds from configs/vetting/emit.yaml
accepted = ds.where((ds.d_norm < cfg.tau_d) & (ds.p_null < cfg.tau_p), drop=True)   # user
# Q from the vetted mask
rate = plumax.geo.IMEEstimate(...)(column_gt, accepted_masks)   # arguments sketched   proposed (plumax#134)
```

The digest is a geoapps watchlist over this Dataset, and the archive survey is a DVC stage over a scene catalogue; neither is library code.

(rx5-audit)=
## Current-state audit

No overlap needs a move: vetting is new, and every physical piece it needs exists in radtrax.
Two moves in transit constrain its interfaces.
Read on 16 October 2026 from `main`: radtrax `9989007`, geotoolz `9c41acd`, plumax `f90cf48`, vardax `6295c80`, emit-sds/plume-vetting `47fc6ad`.

:::{table} What vetting needs, where it is today, and whether it is fit to use.
:label: tbl-rx5-audit
| Symbols | Defined in | Used by | Verdict |
|---|---|---|---|
| `ForwardModel`, `unit_absorption_target` | radtrax `forward_model.py`, `retrieval/matched_filter/target.py` | matched-filter targets, `band_table_from_model` | **Healthy.** $E(\Delta X)$ is two calls; $\varepsilon$ is the target |
| `plume_ratio_spectrum`, `beers_law_from_lut` | radtrax `spectroscopy/tables.py` | exported only | **Healthy.** The single-layer, per-wavenumber transmittances and their ratio; the oracle for gate B2 |
| `BandTable`, `band_table_from_model` | radtrax `retrieval/band_table.py` | SBMP, MBSP inversion | **Healthy.** A curve of growth for one observable; the pattern for a cached $E$ table (D2) |
| `PolynomialAlbedo`, `legendre_polynomials` | radtrax `surface/polynomial.py`, geonnax `basis` | optimal estimation's albedo | **Healthy.** The continuum's basis |
| `apply_image`, `estimate_cov_shrunk`, `geo.MatchedFilter` | radtrax `retrieval/matched_filter`, `geo/matched_filter.py` | scenes, notebooks | **Healthy.** Vetting's input |
| `dilate_mask`, `DilateMask` | geotoolz `mask` | geotoolz | **Healthy.** NumPy and GeoTensor; used only in `radtrax.geo` (rule 1) |
| `PlumeMask`, `IMEEstimate`, `CrossSectionalFlux` | geotoolz `plume` | moving to `plumax.geo` (plumax#134, not started) | **Split ownership**, in transit. Vetting takes boolean masks, so it does not care which side of the move they come from |
| `radtran`, `matched_filter` | plumax `f90cf48` | plumax `coupled`; switch-over plumax#132, #133 open | **Split ownership**, in transit. Duplicates of radtrax's; no vetting code may land in plumax |
| seeds, pairing, ratio, fit, $D_{\text{norm}}$, null copies | emit-sds `pv/` (`pv.py`, `utils/fit.py`, `emit_plume.py`), outside the stack | EMIT's digest | **New.** Workstream A's work |
| `ThreeDVar`, `GaussNewtonHessian` | vardax | radtrax's var3d (radtrax#125) | **Healthy**, not needed: the fit is closed form per column |
:::

Smaller findings:

- **The reference package's transmittance is a placeholder.** `pv/` reads one AVIRIS-3 target file from `./data`, marked a kludge in its comments; the scene-dependent table lives only in the older scripts.
- **scipy is not declared in radtrax.** It arrives through scikit-learn; workstream A uses `linear_sum_assignment` and declares it.
- **`radtrax.retrieval` exports nothing at its root.** Vetting follows: `radtrax.retrieval.vetting` is imported as a module.
- **Open issues were not checked.** This session's GitHub access reads code but not issues; search radtrax, plumax and geostack for "vetting" before opening.

(rx5-ws-a)=
## Workstream A: one vetting kernel on arrays

The kernel is a set of array functions in `radtrax.retrieval.vetting`, JAX for everything a gradient could pass through and NumPy for the assignment.

:::{table} What workstream A adds.
:label: tbl-rx5-ws-a
| Object | Lives in | Name | Kind | Event shape |
|---|---|---|---|---|
| seed selection | `radtrax.retrieval.vetting` | `select_seeds` | function, JAX | (H, W) bool |
| pairing | `radtrax.retrieval.vetting` | `pair_pixels` | function, NumPy + scipy | (n,), (n,) indices |
| ratio spectrum | `radtrax.retrieval.vetting` | `ratio_spectrum` | function, JAX | (B,) |
| fit result | `radtrax.retrieval.vetting` | `TransmittanceFit` | Equinox module | delta (), coefficients (K,), continuum (B,), transmittance (B,) |
| profile fit | `radtrax.retrieval.vetting` | `fit_transmittance` | function, JAX | `TransmittanceFit` |
| score | `radtrax.retrieval.vetting` | `d_norm` | function, JAX | () |
| null copies | `radtrax.retrieval.vetting` | `null_masks` | function, JAX key | (N, H, W) bool |
| one candidate | `radtrax.retrieval.vetting` | `vet_candidate` | function | `VettingResult` |
:::

1. **Port the reference choices, then improve them.** Seeds below the 99th percentile, one-to-one Euclidean pairing, best half kept, as `pv/config/config.yaml` sets them; then the Legendre continuum and the profile fit.
2. **Grow seeds in JAX.** A 3 × 3 max-pool (`jax.lax.reduce_window`) inside the candidate, so the base install needs no geotoolz.
3. **Pair off the gradient path.** `scipy.optimize.linear_sum_assignment` on a pool bounded by a box around the seeds, as the background estimators are off it today.
4. **Fit by profile.** `jax.vmap` over the column grid of a closed-form least squares; return the fit, not only the scores.
5. **Draw the null with an explicit key**, keeping copies off every candidate.
6. **Test against the running example** (gates A1 to A3).

```{code-block} python
# Shapes: B in-band bands; K continuum terms; D columns
# Today (emit-sds pv/, NumPy): monomials of λ in nm, degree 10, Levenberg–Marquardt
popt, _ = curve_fit(partial(transmittance_model, epsilon=eps), wl, ratio,
                    p0=[1.0] + [0.0] * 11)                       # (B,) → (12,)
# After: Legendre on the window, closed form per column, one argmin
# (ΔX̂, ĉ) = argmin_ΔX min_c ‖R − diag(E(ΔX)) V c‖²
fit = vetting.fit_transmittance(R, E, grid, degree=2)            # (B,) → TransmittanceFit   proposed (A)
```

(rx5-ws-b)=
## Workstream B: the transmittance from the forward model, and the windows

The fit's transmittance is computed for each scene from radtrax's `ForwardModel`, and each gas's bands are a `VettingWindow`.

:::{table} What workstream B adds.
:label: tbl-rx5-ws-b
| Object | Lives in | Name | Kind | Event shape |
|---|---|---|---|---|
| transmittance table | `radtrax.retrieval.vetting` | `transmittance_table` | function, JAX | (D, B) |
| constant-coefficient option | `radtrax.retrieval.vetting` | `transmittance_table(..., linear=True)` | flag | (D, B) |
| a gas's bands | `radtrax.retrieval.vetting` | `VettingWindow` | frozen dataclass | fitting, pairing ranges [nm], background threshold |
| presets | `radtrax.retrieval.vetting` | `VettingWindow.ch4`, `.co` | classmethods |  |
:::

1. **Wrap the two forward calls.** `transmittance_table(model, state, geometry, grid, gas, profile)` returns $E$ on the grid; `linear=True` returns $\exp(-\varepsilon \Delta X)$ from `unit_absorption_target`, for comparison with the reference code.
2. **Ship CH₄ first.** EMIT's window, 2100–2440 nm fitted and 1640–1690 and 2100–2440 nm left out of pairing, needs radtrax's CH₄, H₂O and CO₂ tables over the window (built with `[hitran]`).
3. **CO next, NH₃ after, NO₂ last.** CO's window (2278–2441 nm in the source report's table) uses the same tables; NH₃ needs its own; NO₂ absorbs in the visible, where the stack has no cross-sections.
4. **Cache only if archive runs need it.** A table over air mass and water vapour on `BandTable`'s pattern (D2).

(rx5-ws-c)=
## Workstream C: the GeoTensor operator

`radtrax.geo.PlumeVetting` runs workstream A's kernel over every candidate of a scene and returns one Dataset.

:::{table} What workstream C adds.
:label: tbl-rx5-ws-c
| Object | Lives in | Name | Kind | Event shape |
|---|---|---|---|---|
| scene operator | `radtrax.geo` | `PlumeVetting` | pipekit `Operator`, `[geo]` | `xarray.Dataset` over (candidate, band) |
:::

1. **Take GeoTensors in, Dataset out.** Radiance cube, matched-filter map and a stack of masks; `delta_x`, `d_norm`, `p_null`, `n_pairs` per candidate and `ratio`, `continuum`, `fit` per band.
2. **Grow seeds with geotoolz** (`DilateMask`) here, where the extra is installed, and check it equals the kernel's max-pool.
3. **Read geometry and band centres from the EMIT instrument** of radtrax#114.

(rx5-ws-d)=
## Workstream D: thresholds on real scenes, and the operational modes

Thresholds are calibrated on EMIT scenes in geostack, and the digest, queue and archive runs are built outside the libraries.

1. **Make radtrax · 4's notebook a check.** It asserts every number on the page; run it in CI on the pinned revisions.
2. **Vet the EMIT validation scenes.** The scene catalogue of radtrax's v1 (radtrax#122) and its L2B plume list (radtrax#117): every listed plume and 100 null copies each.
3. **Choose $\tau_D$ and $\tau_p$ there**, as Hydra settings in `configs/vetting/`, and record the comparison of the fixed and per-scene rules.
4. **Hand the Dataset to geoapps** for the digest and the queue; the archive survey is a DVC stage.

(rx5-gates)=
## Testing gates

Each workstream merges only when its gates pass.

:::{table} Each gate and when it passes.
:label: tbl-rx5-gates
| Gate | Workstream | Passes when |
|---|---|---|
| A1 Exact recovery | A | for a uniform enhancement with $R = P(\lambda; c) E(\lambda; \Delta X)$ exactly, $\widehat{\Delta X}$ is within one grid step (0.0005 mol/m²) and $D_{\text{norm}} < 10^{-6}$ |
| A2 Separation | A | on radtrax · 4's scene, $D_{\text{norm}}(A) = 0.14 \pm 0.01$, $D_{\text{norm}}(B) > 0.9$, $\hat p_A = 0$ and $\hat p_B \ge 0.05$ |
| A3 Reference parity | A | on a fixed synthetic cube, `pair_pixels` returns `pv/`'s pairs exactly, and `d_norm` equals `pv/`'s formula to $10^{-12}$ relative for the same $(R, P, E)$ |
| B1 Table consistency | B | $E(0) = 1$ exactly, and $-\ln E_b(h) / h$ equals $\varepsilon_b$ from `unit_absorption_target` to $10^{-4}$ relative at $h = 10^{-6}$ mol/m² |
| B2 Slab oracle | B | for a one-layer state, $E_b$ equals the ratio of band-averaged one-layer transmittances from `beers_law_from_lut` (with and without the plume) to $10^{-10}$ relative, float64 |
| B3 Curve-of-growth sign | B | the constant-coefficient fit of an exact $E$ is low by 1.4, 2.8 and 7.7 % (±0.1) at 0.05, 0.1 and 0.3 mol/m² on the synthetic table |
| C1 Operator equals kernel | C | `PlumeVetting` returns the kernel's scores bit for bit on radtrax · 4's scene |
| C2 Rules hold | C | P3 (no plumax import) and P5 (no geotoolz or georeader in a base install) still pass |
| D1 Notebook | D | `radtrax_04_plume_vetting.py` runs and asserts on the pinned revisions in CI |
| D2 EMIT scenes | D | on the v1 scene catalogue, at least 90 % of L2B-listed plumes and at most 5 % of their null copies have $D_{\text{norm}} < \tau_D$; provisional until the catalogue exists |
:::

(rx5-sequencing)=
## Sequencing and risks

The kernel and the transmittance first, because both run on the synthetic tables in CI; the operator when the EMIT instrument lands; thresholds last, on real scenes.

```{code-block} text
  1a A kernel        ┃  1b B transmittance, CH₄ window
         │                   │
         ◆ A1 A2 A3          ◆ B1 B2 B3
         └─────────┬─────────┘
                   │
  2  C radtrax.geo.PlumeVetting      (needs radtrax#114 EMIT instrument)
                   │
                   ◆ C1 C2
                   │
  3  D EMIT scenes, thresholds        (needs radtrax#122 scenes, #89 HITRAN tables)
                   │
                   ◆ D1 D2
                   │
  4  geoapps digest and queue; CO window; NH₃ window
```

- **The assignment does not scale.** A one-to-one assignment is cubic in the pool, and `pv/` searches ±200 pixels. Fallback: keep the 20 nearest pool pixels per seed on out-of-band principal components, and solve the sparse assignment (`scipy.sparse.csgraph.min_weight_full_bipartite_matching`).
- **Thresholds do not transfer.** The digest's 0.3 belongs to 46 bands and a degree-10 continuum; radtrax · 4's scene has 9 bands and degree 2. Fallback: report $\hat p$ with every score (D4), and set $\tau_D$ only from D2.
- **HITRAN tables are not reachable from CI** (radtrax#89). Fallback: A and B gate on the synthetic tables; D waits for tables built offline and cached.
- **The EMIT instrument is late** (radtrax#114). Fallback: a `GaussianInstrument` from the L1B header's centres and widths, read through georeader.
- **The matched filter moves to a detection library.** The package boundaries leave that open if a second gas or sensor family needs it. Fallback: vetting moves with the matched filter as one unit, and the old path raises an `ImportError` naming the new one.
- **NO₂ has no cross-sections in the stack.** Fallback: leave NO₂ out of the presets until a visible cross-section table exists; CH₄, CO and NH₃ do not need it.

:::{admonition} Sources and status
:class: dropdown

From the artifact "Plume vetting: where it lives and how it lands", a rendered preview of radtrax · 5 (16 October 2026), converted on 8 December 2026. The MyST source was on a local branch that was never pushed; this page is rebuilt from the preview.

Every section is here, in its order. Changed in conversion: the status names the wave 5 issues the plan became (radtrax#146 to #161) and the draft PR with the target notebook (radtrax#162); the decisions, workstreams and gates are as written on 16 October 2026, and the issues may since have moved on from them.
:::
