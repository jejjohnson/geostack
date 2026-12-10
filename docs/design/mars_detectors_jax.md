---
title: "MARS detectors in JAX: a faithful port, then native models"
subtitle: "Design · plumax, geonnax, radtrax · the PyTorch models of marss2l and marshsi in Equinox, with the Hugging Face assets and the MARS portal as data"
short_title: MARS detectors in JAX
description: "Two tiers for bringing UNEP IMEO's operational methane detectors into the stack. Tier 1 ports the released MARS-S2L U-Net and its weights to Equinox and proves parity with PyTorch; a prototype matches its logits to 2 × 10⁻¹⁶ in float64 and finds the two silent mismatches that would break it. Tier 2 trains native geonnax models with plumax and radtrax simulating plumes inside the training step, calibrated uncertainty, and data from Hugging Face and the MARS portal."
date: 2026-12-10
keywords:
  - methane
  - plume detection
  - MARS-S2L
  - marss2l
  - marshsi
  - mag1c
  - U-Net
  - Equinox
  - PyTorch
  - Hugging Face
  - geonnax
  - plumax
  - radtrax
numbering:
  heading_1: false
  heading_2: false
  figure: true
  table: true
  code: true
---

10 Dec 2026 · proposal

- **Status:** proposal. Nothing here changes code yet. Tier 1 (§4) is small and self-contained; Tier 2 (§5) starts when Tier 1's parity gates (§4.5) pass. Decisions MJ-D1 to MJ-D10 are in §7 and open questions MJ-O1 to MJ-O8 in §9.
- **Repositories:** plumax (`plumax.detect`, new), geonnax (the classic U-Net pieces), radtrax (mag1c), and geostack (the data stages and the evaluation). marss2l and marshsi are UNEP-IMEO-MARS's and are only read.
- **Prototype:** every number on this page comes from [`prototypes/mars_detectors_jax.py`](./prototypes/mars_detectors_jax.py), with settings in `configs/mars_detectors_jax.yaml`. It needs PyTorch and marss2l, which no geostack environment carries, so it runs by hand (§8) and not in CI. It uses PyTorch's random initialisation, not the released weights.
- **Code checked against:** marss2l 0.2.14 at `10ad005`, marshsi 0.1.8 at `c3e2bf5`, geonnax 0.2.0 at `f736eeb`, functax 0.0.18 at `7b6e0f6`, plumax 0.7.1 at `2a337fc`; radtrax 0.2.3, geotoolz-ops 0.20.1 and pipekit-train 0.5.0 from the capability indexes; torch 2.15.0, jax 0.12.1, equinox 0.13.8. Hugging Face and the Eye on Methane portal were read on 10 Dec 2026.
- **Related:** [package boundaries](../geomodels/package_boundaries.md), [radtrax · 2](../geomodels/radtrax/02_mbmp.md) (the MBMP retrieval the detector reads), [plumax · 1](../geomodels/plumax/01_emission_rate.md) (the emission rate downstream of the mask), [the methane campaign](../applications/campaign_methane.md) (phase 2, "learn a detector"), and the [geoapps schema](./geoapps_methane_schema.md) (where model versions and detections are recorded).

## TL;DR

- **The PyTorch surface is small.** marss2l's models are 471 lines, and all three released weight sets (MARS-S2L, MARS-S2L-offshore and CH4Net) are one architecture, `UnetOriginal`: a classic U-Net with BatchNorm, GELU, max-pooling and align-corners bilinear upsampling, 13.6 M parameters. marshsi's only PyTorch is mag1c, a matched filter with no network in it.
- **Tier 1 is a faithful port, and it works.** The prototype converts `UnetOriginal`'s state dict into Equinox with BatchNorm folded into the convolutions, and matches PyTorch's logits to 2.2 × 10⁻¹⁶ in float64 and 1.1 × 10⁻⁷ in float32, on 200-pixel tiles.
- **Two mismatches are silent.** JAX's `image.resize` is half-pixel bilinear, so it is off by 1.06 % of the logit range and moves 160 of 80,000 pixel decisions at a threshold through the bulk. `jax.nn.gelu` defaults to the tanh form, which is off by 0.007 % and moves 10. Neither raises an error. The faithful port uses align-corners interpolation and exact GELU (MJ-D3).
- **A 200-pixel tile is not a multiple of 16**, so the first decoder stage pads 24 rows to 25. The port reproduces PyTorch's pad, and a test pins it.
- **marss2l loads weights with `strict=False`.** A renamed or missing key would run on random weights without an error. The converter is strict, so Tier 1 also checks the released checkpoints themselves (MJ-D5).
- **Tier 2 is where JAX pays.** Native geonnax models (GroupNorm, so no batch state), conditioning on scene metadata instead of a per-site table, calibrated probabilities (SNGP, heteroscedastic heads, ensembles by `vmap`), and plume injection by plumax and radtrax inside the jitted training step, which also gives detection-limit curves for free.
- **Data:** Hugging Face holds MARS-S2L (about 96 GB, the three weight sets, splits `*_2023`) and four hyperspectral repositories, among them a five-member EMIT ensemble. The Eye on Methane portal adds validated plumes after the Hugging Face cut, as CSV and GeoJSON, for an out-of-time test set. It does not publish negatives or imagery, so both have to be rebuilt (§6).
- **Licences shape the layout.** The data and weights are CC BY-NC-SA 4.0 and marss2l's code is LGPL-3.0, whereas geonnax and plumax are MIT. So the converter ships, the converted weights do not, and the architecture is written from its description rather than copied (MJ-D6).

## 1 Motivation

UNEP IMEO's Methane Alert and Response System (MARS) finds methane plumes in Sentinel-2 and Landsat scenes with the MARS-S2L model [@mateogarcia2026marss2l], and in EMIT, PRISMA and EnMAP scenes with matched filters and a hyperspectral ensemble [@ruzicka2025operational; @roger2024exploiting]. Both run in PyTorch, in marss2l and marshsi.

The stack is JAX. Today, a detection made by MARS-S2L reaches the stack as a mask and a probability map, after the fact. The pieces around the detector are already in JAX: radtrax computes the MBMP retrieval it reads and the band transmittance of a plume, plumax simulates plumes and turns masks into emission rates, and geonnax has the network blocks and the uncertainty heads. Having the detector in the same graph is what makes three things possible:

1. **Gradients through the whole chain**, from an emission rate $Q$ to the detector's probability, so that the probability of detection as a function of $Q$ (the detection-limit curve the [methane campaign](../applications/campaign_methane.md) asks for per sensor) can be computed, differentiated and fitted.
2. **Simulation in the training step.** marss2l injects real plume shapes into negative scenes on the CPU, in NumPy and scikit-image. In JAX, a plumax plume, radtrax's band transmittance and the injection are one jitted function of the batch.
3. **Ensembles and uncertainty as transforms.** Five ensemble members are one `vmap` over stacked weights, and geonnax's SNGP and heteroscedastic heads replace a fixed 0.5 threshold with calibrated probabilities.

The cost is a second implementation of a model that its owners maintain in PyTorch. That cost is why Tier 1 exists: it proves the port reproduces the operational model exactly, so that every Tier 2 model is compared against the real baseline, not against a JAX approximation of it.

## 2 What exists today

:::{table} The PyTorch code, the released assets and the stack pieces this design uses.
:label: tbl-mj-today

| Piece | Where | Today |
|---|---|---|
| `UnetOriginal` | marss2l `models.py` | 4 down and 4 up stages, `64 → 512` channels; each stage is conv 3×3, BatchNorm, GELU, twice; max-pool 2; bilinear upsample with `align_corners=True`; an optional pool-and-linear classification head |
| `UnetFiLMRefactor` | marss2l `models.py` | `UnetOriginal` with a learned scale and shift per site and stage, picked by `site_ids`; `load_model` raises `NotImplementedError` for FiLM weights |
| `MyUnetPlusPlus` | marss2l `models.py` | segmentation-models-pytorch's U-Net++ with a ResNeXt50 encoder and scSE attention; no released weights use it |
| `LinearModel` | marss2l `models.py` | a 1×1 convolution, the smoke-test baseline |
| `DeltaXCH4Loss` | marss2l `loss.py` | BCE with positive weight 10, weighted by ΔXCH₄ on plume pixels, optional classification term and noise curriculum |
| `to_mbmp` | marss2l `mbmp_torch.py` | the multi-band multi-pass ratio [@irakulisloitxate2022satellites], each ratio scaled by its median |
| `PlumeSimulator` | marss2l `plumesimulation.py` | injects a real plume's transmittance, rotated to the scene's wind, into a negative scene (NumPy, scikit-image) |
| `acrwl1mf`, `rmf` | marshsi `emit/mag1c.py` | mag1c [@foote2020mag1c]: Cholesky and `cholesky_solve`, a sparse ℓ₁ reweighting, `@torch.no_grad()` |
| MARS-S2L dataset and weights | Hugging Face `datasets/UNEP-IMEO/MARS-S2L` | 96 GB; `trained_models/` holds `MARSS2L_20250326`, `MARSS2L_off_20250523` and `CH4Net_20250329` |
| MARS-Hyperspectral | Hugging Face `UNEP-IMEO/MARS-Hyperspectral*` | three dataset repositories (EMIT v2025, EnMAP and PRISMA v2025, and the first release) and one model repository, whose `EMIT/UNET_RGB_WMF` holds five 27 MB `.pt` files, the recommended ensemble |
| Validated plumes and sources | Eye on Methane portal | CSV and GeoJSON downloads; API access on request |
| `UNet`, `Block`, `ResnetBlock`, `SqueezeExcitation` | geonnax | a modern U-Net (GroupNorm, weight standardisation, space-to-depth down, pixel-shuffle up): the right backbone for Tier 2, and not the released architecture |
| `RandomFeatureGaussianProcess`, `MCSigmoidDenseFA`, `GeoContextEncoder` | geonnax | SNGP, heteroscedastic sigmoid head, metadata encoder |
| `AffineModulation` | gauss-flows-maps `conditioning` | FiLM, `y = γ(c) ⊙ h + β(c)` |
| `Linear` | functax `interp` | linear interpolation as a plan, 2ᴰ taps per target |
| `MBMP`, `MatchedFilter` | radtrax `geo` | the MBMP signal and a per-pixel matched filter |
| `inject_plume`, `lookup_nb` | radtrax `slab` | multiplicative plume injection `scene · nB(ΔX)` from a per-band table |
| `ColumnPlume`, `ColumnPlumeKernel` | plumax `gauss_plume` | a steady Gaussian plume's column per unit emission rate |
| `LabelConnectedComponents`, `RemoveSmallObjects` | geotoolz-ops `geoops` | the connected-component post-processing MARS-S2L applies |
| `TrainingLoop`, `SimulationDataset` | pipekit-train | the training loop and the simulator-as-dataset |
:::

The released MARS-S2L model takes $C_\text{in} = 16$ channels, assembled by marss2l's `tensor_to_predict` in this order: the MBMP map, the six bands of the scene (B02, B03, B04, B08, B11, B12, top-of-atmosphere reflectance × 10⁴, divided by 5,000), the same six bands of the background scene, the wind $(u, v)$ in m s⁻¹ divided by 8 and broadcast over the tile, and the cloud mask. CH4Net takes the six scene bands alone.

## 3 Where it sits

**Levels.** The detector reads level-1 reflectance and the level-2 MBMP retrieval, and writes a level-2 product: a probability map and a plume mask on the scene's grid ([data levels](../lenses/data_levels.md)).

**The six-step cycle.** The detector is step 5, an amortised map from observations to a posterior over the mask. The MBMP and matched-filter retrievals are step 2, the classical oracle that scores it. plumax with radtrax is step 1, the simulator that makes Tier 2's training data. Tier 1 changes none of these roles; it moves step 5 into the same graph as steps 1 and 2.

**Ownership.** AGENTS.md lets GeoModels import GeoML, so plumax may build on geonnax. [Package boundaries](../geomodels/package_boundaries.md#pb-open-questions) still lists this as open question 5.

:::{warning} Differs from the package-boundaries page
Open question 5 of the package-boundaries page asks whether GeoModels and GeoML may import each other. AGENTS.md ("The layers") has since answered it: GeoModels may import GeoML, and not the other way round. This design relies on that edge (plumax → geonnax), and the boundaries page should close the question.
:::

:::{table} Where each piece goes. A reader with new code places it from this table.
:label: tbl-mj-owners

| Question | Answer |
|---|---|
| Is it a network block or a backbone that knows nothing about methane or a sensor? | geonnax |
| Is it a fixed resampling operator (align-corners interpolation)? | functax, used by geonnax |
| Does it assemble a sensor's channels, load released weights, threshold or vet a detection? | plumax `detect` |
| Is it a retrieval, a matched filter or a band transmittance? | radtrax |
| Is it a plume model that makes the column enhancement? | plumax |
| Does it read a file, a Hugging Face path or a portal CSV, or write metrics? | a geostack script and a DVC stage |
| Does it import PyTorch? | the converter only, behind `plumax[convert]`, never imported by `plumax.detect` at run time |
:::

## 4 Tier 1: the faithful port

### 4.1 Scope

Tier 1 ports `UnetOriginal` and the inference path around it: the channel assembly, the MBMP, the network, the sigmoid and marss2l's decision rule (§4.2). That covers all three released weight sets. It also moves mag1c into radtrax (§4.6). `UnetFiLMRefactor` comes along because it is `UnetOriginal` plus one layer type, although no released weights need it. U-Net++ and `LinearModel` stay out (MJ-D7).

### 4.2 The network as operators

Let $\mat{X} \in \mathbb{R}^{C_\text{in} \times H \times W}$ be one assembled tile, with $H = W = 200$. A double convolution at width $C$ is

```math
\mathcal{D}_C(\mat{X}) = \mathrm{GELU}(\mathcal{B}_2 \mathcal{K}_2 \mathrm{GELU}(\mathcal{B}_1 \mathcal{K}_1 \mat{X})),
```

where $\mathcal{K}_i$ is a 3×3 convolution with bias and $\mathcal{B}_i$ is BatchNorm in evaluation mode, an affine map per channel. Writing $\mathcal{P}$ for 2×2 max-pooling, $\mathcal{U}$ for 2× bilinear upsampling, $\Pi$ for the pad that matches the skip's size, and $[\cdot ;\cdot]$ for concatenation over channels, the network is

```math
\begin{aligned}
\mat{E}_0 &= \mathcal{D}_{64}(\mat{X}),\\
\mat{E}_k &= \mathcal{D}_{C_k}(\mathcal{P} \mat{E}_{k-1}) \text{ for } k = 1, \ldots, 4,\\
\mat{F}_4 &= \mat{E}_4,\\
\mat{F}_k &= \mathcal{D}_{C'_k}([\mat{E}_k ; \Pi \mathcal{U} \mat{F}_{k+1}]) \text{ for } k = 3, \ldots, 0,\\
\mat{Z} &= \mathcal{K}_\text{out} \mat{F}_0 \in \mathbb{R}^{H \times W},\\
\mat{P} &= \sigma(\mat{Z}),
\end{aligned}
```

with encoder widths $C_{1:4} = (128, 256, 512, 512)$, decoder widths $C'_{3:0} = (256, 128, 64, 128)$, $\mathcal{K}_\text{out}$ a 1×1 convolution to one channel, $\mat{Z}$ the logits and $\mat{P}$ the per-pixel probability.

marss2l's decision rule follows. The mask $\mat{M}$ keeps the 8-connected components of $\{\mat{P} > 0.5\}$ that have at least 100 pixels; the scene is flagged when $\mat{M}$ has more than 100 pixels; and the scene score is the largest threshold $t$ at which the components of $\{\mat{P} \ge t\}$ with at least 100 pixels still hold 100 pixels in all, found by bisection to $10^{-3}$.

### 4.3 What has to match, and what silently does not

Each operator above has an obvious JAX counterpart, and four of them differ from PyTorch's in a way that raises no error.

**BatchNorm.** In evaluation mode $\mathcal{B} \mathcal{K}$ is one affine map. For a convolution with weight $\mat{W} \in \mathbb{R}^{C_\text{out} \times C_\text{in} \times 3 \times 3}$ and bias $\vect{b} \in \mathbb{R}^{C_\text{out}}$, and BatchNorm with running mean $\gvect{\mu}$, running variance $\gvect{\sigma}^2$, scale $\gvect{\gamma}$ and shift $\gvect{\beta}$ (all in $\mathbb{R}^{C_\text{out}}$, with $\epsilon = 10^{-5}$), the folded convolution has, per output channel $o$,

```math
\begin{aligned}
s_o &= \frac{\gamma_o}{\sqrt{\sigma_o^2 + \epsilon}},\\
\mat{W}'_o &= s_o \mat{W}_o,\\
b'_o &= s_o (b_o - \mu_o) + \beta_o.
\end{aligned}
```

The port therefore has no BatchNorm and no `eqx.nn.State` (MJ-D2).

**Upsampling.** PyTorch's `Upsample(mode="bilinear", align_corners=True)` reads output index $i \in \{0, \ldots, 2N-1\}$ from source position $x(i) = i (N-1)/(2N-1)$, so that the end samples land on the end samples. `jax.image.resize(..., "bilinear")` uses the half-pixel convention, $x(i) = (i + \frac{1}{2})/2 - \frac{1}{2}$. They agree nowhere but in the middle. The faithful port builds the align-corners map as a fixed $(2N \times N)$ matrix per axis (MJ-D3).

**GELU.** `torch.nn.GELU()` is exact, $x \Phi(x)$ with $\Phi$ the standard normal CDF. `jax.nn.gelu` defaults to `approximate=True`, the tanh form. The port passes `approximate=False`.

**Odd sizes.** Max-pooling floors, so a 200-pixel tile goes through sizes 200, 100, 50, 25 and 12. Upsampling 12 gives 24, and $\Pi$ pads it to 25 with no row on top and one at the bottom (`diff // 2` and `diff - diff // 2`). The port reproduces the split; a tile size with a different remainder would move the pad, and a test pins it for 200 and for the sizes inference uses.

**Around the network**, two more things have to match exactly. The channel order of §2, since a shuffled channel is not an error. And the MBMP: marss2l's `to_mbmp` scales each ratio by its median over non-zero pixels, clamps it to $[0, 10]$, and replaces NaN and infinity with a fill value. radtrax's `MBMP` has to reproduce that, or the port keeps marss2l's definition as its own function (MJ-O3).

### 4.4 The converter

The converter maps the keys of marss2l's state dict onto the Equinox tree, folding each BatchNorm as it goes, and fails on any key it does not map. The prototype's `from_state_dict` is the first version of it, and it is the source of the numbers in §8.

Prose for the block: $\mat{X}$ is one assembled tile (§2), $\mat{Z}$ its logits and $\mat{P}$ its probabilities (§4.2), and `state` is the PyTorch state dict read into NumPy arrays.

```python
import equinox as eqx
import jax
import plumax.detect as pd

# Shapes: B tiles; C_in = 16 channels; H = W = 200 pixels

# proposed (T1-A)
# θ ← convert(state dict), with W′ = s W, b′ = s (b − μ) + β per BatchNorm
# 13,579,393 parameters
detector = pd.ClassicUNet.from_torch_state_dict(
    state, in_channels=16, upsample="align_corners", gelu="exact", strict=True
)

# proposed (T1-B)
# X = [MBMP ; y_t / 5000 ; y_bg / 5000 ; (u, v) / 8 ; cloud]
# (6, H, W), (6, H, W), (2,), (H, W) → (C_in, H, W)
tile = pd.assemble_mars_s2l(scene, background, wind_uv, cloud_mask)

# today* (equinox)
# Z = f_θ(X), batched over tiles
# (B, C_in, H, W) → (B, H, W)
logits = jax.vmap(detector)(tiles)

# today (jax)
# P = σ(Z)
# (B, H, W) → (B, H, W)
probability = jax.nn.sigmoid(logits)

# proposed (T1-B)
# M = 8-connected components of {P > 0.5} with ≥ 100 pixels; flag = |M| > 100
# (B, H, W) → (B, H, W) bool, (B,) bool, (B,) scene score
mask, flagged, score = pd.mars_s2l_decision(probability, threshold=0.5, min_pixels=100)
```

`mars_s2l_decision` wraps geotoolz-ops' `Threshold`, `LabelConnectedComponents` and `RemoveSmallObjects` on the probability map, with 8-connectivity as marss2l's `measure.label(connectivity=2)`, and the bisection for the scene score. It runs outside `jit`, as marss2l's own post-processing runs outside PyTorch.

The released checkpoints are loaded once, with PyTorch, by `plumax.detect.convert` (behind `plumax[convert]`), and written as an Equinox file in the user's cache with the source file's SHA-256 and the converter's version in its name. `plumax.detect` itself never imports PyTorch (MJ-D4).

### 4.5 Acceptance

Tier 1 is done when four gates pass, in this order:

| Gate | Passes when |
|---|---|
| T1-G1 Strict load | every key of each released checkpoint maps, none is left over, and none is missing; the gate reports the keys that marss2l's `strict=False` load ignores, if any |
| T1-G2 Logits | on 256 tiles of `test_2023`, the Equinox logits match PyTorch's to $10^{-5}$ in float32 and $10^{-12}$ in float64 (the prototype reaches $1.1 \times 10^{-7}$ and $2.2 \times 10^{-16}$ on random weights) |
| T1-G3 Decisions | on the whole `test_2023` split, every scene flag and every mask pixel agrees with PyTorch's |
| T1-G4 Published scores | the scene scores reproduce the `preds_test_2023.csv` that marss2l writes next to its weights, if Hugging Face carries it (MJ-O2) |

G3 is the gate that matters operationally. G2 is the gate that tells you why G3 failed.

### 4.6 mag1c into radtrax

marshsi's mag1c is linear algebra with no network: per group of image columns, the mean $\gvect{\mu} \in \mathbb{R}^{N_\lambda}$ and covariance $\mat{C} \in \mathbb{R}^{N_\lambda \times N_\lambda}$ of the background spectra ($N_\lambda$ the number of bands used), a Cholesky solve against the target $\vect{t} \in \mathbb{R}^{N_\lambda}$, and a few rounds of reweighting with an ℓ₁ penalty and a ReLU on the enhancement. It ports line for line to `jnp.linalg.cholesky` and `jax.scipy.linalg.cho_solve`, with the column groups `vmap`ped instead of looped. radtrax owns it, beside its matched filters ([package boundaries](../geomodels/package_boundaries.md#pb-open-questions), question 2). Its gate is the same as G2 and G3: on the EMIT example of marshsi, the enhancement and the albedo match marshsi's to $10^{-5}$ relative.

### 4.7 The hyperspectral ensemble

The five EMIT models on Hugging Face are PyTorch `.pt` files whose architecture the model card does not describe. If they are state dicts of a U-Net close to `UnetOriginal`, the same converter covers them with a different input width; if they are pickled whole modules, loading them needs the class that made them (MJ-O4). Either way, the ensemble in JAX is one model with stacked parameters, and the mean probability is

```math
\bar{\mat{P}} = \frac{1}{5}\sum_{m=1}^{5} \sigma(f_{\theta_m}(\mat{X})),
```

computed with `eqx.filter_vmap` over the leading axis of the stacked $\theta_{1:5}$, in one compiled call.

## 5 Tier 2: native models

### 5.1 What changes

Tier 2 keeps the task, the inputs and the evaluation of Tier 1, so that every number is comparable with MARS-S2L's, and changes the model and the training:

| Part | Tier 1 (MARS-S2L) | Tier 2 |
|---|---|---|
| Backbone | `UnetOriginal`, BatchNorm | geonnax `UNet`, GroupNorm and weight standardisation, so no batch statistics and no state |
| Conditioning | none (FiLM per site in research code, not released) | the scene's metadata (wind, sun and view angles, sector, offshore) through `GeoContextEncoder` and FiLM at every stage; a site embedding only as an option, since a table of sites cannot score a new site |
| Output | logits, threshold 0.5 | a calibrated probability: SNGP or a heteroscedastic sigmoid head, and deep ensembles by `vmap` |
| Training data | real plumes injected into negatives, on the CPU | the same, plus plumax plumes through radtrax's band transmittance, injected on the GPU inside the training step |
| Loss | `DeltaXCH4Loss` | the same loss, ported, as the default; a quantification head ($\Delta\mathrm{XCH_4}$ per pixel) as an option |
| Optimiser and loop | PyTorch AdamW, marss2l's trainer | optax AdamW, pipekit-train's `TrainingLoop` |

### 5.2 The loss

marss2l's loss, ported as it is, is the default. For a batch of $B$ tiles with logits $\mat{Z}_b$, target masks $\mat{M}_b \in \{0,1\}^{H \times W}$ and enhancement maps $\gvect{\Delta}_b \in \mathbb{R}^{H \times W}$ in ppb,

```math
\begin{aligned}
\mathcal{L} &= \frac{1}{B}\sum_{b=1}^{B}\sum_{i,j} w_{bij} [-p_+ m_{bij} \log\sigma(z_{bij}) - (1 - m_{bij}) \log(1 - \sigma(z_{bij}))],\\
w_{bij} &= m_{bij} \frac{\mathrm{clip}(\Delta_{bij}, 100, 2000)}{1000} + (1 - m_{bij}),
\end{aligned}
```

with positive weight $p_+ = 10$. marss2l's classification term and noise curriculum are options of the port, off by default; whether the released model used the classification term is MJ-O2.

:::{warning} Differs from the docstring
`get_ch4_weight`'s docstring gives the lower clip as 0 by default; the constant `CH4_MIN_FOR_WEIGHTING` it uses is 100 ppb. The port follows the code.
:::

### 5.3 Simulation inside the training step

A negative tile becomes a positive in three differentiable steps. plumax gives the column enhancement $\Delta\Omega(\vect{s}; Q, \vect{u})$ of a plume with emission rate $Q$ under wind $\vect{u}$ at the pixel centres $\vect{s}$; radtrax's per-band table gives the normalised brightness $n_k(\Delta\Omega)$ of band $k$; and the injected reflectance is $\tilde{y}_k = y_k n_k(\Delta\Omega)$. The target mask is where $\Delta\Omega$ exceeds a threshold $\tau_\Omega$, MBMP is recomputed from the injected bands, and the loss weight of §5.2 reads $\Delta\Omega$ converted to ΔXCH₄ in ppb, with the dry-air column of the scene.

Prose for the block: `scene` and `background` are a negative tile's two passes, `wind_uv` its wind, `site_xy` the source position in the tile, `rate` a draw of $Q$, and `nb_table` radtrax's table for Sentinel-2's bands.

```python
import jax
import plumax.detect as pd
import plumax.gauss_plume as pgp
import radtrax.slab as rs

# Shapes: N_b = 6 bands; H = W = 200 pixels; C_in = 16 channels

# today* (plumax)
# ΔΩ(s) = Q · G(s, s_src; u), column per unit rate times the rate
# (2,), () → (H, W)
column = rate * pgp.ColumnPlumeKernel(wind_uv)(pixel_xy, site_xy)

# today* (radtrax)
# ỹ_k = y_k · n_k(ΔΩ)
# (N_b, H, W), (H, W) → (N_b, H, W)
injected = rs.inject_plume(scene, rs.lookup_nb(nb_table, column))

# user
# M = 1[ΔΩ > τ_Ω]
# (H, W) → (H, W)
target = column > column_threshold

# proposed (T1-B)
# X = [MBMP ; ỹ / 5000 ; y_bg / 5000 ; u / 8 ; cloud]
# → (C_in, H, W)
tile = pd.assemble_mars_s2l(injected, background, wind_uv, cloud_mask)
```

The block is one function of `(rate, wind_uv, site_xy, key)`, so `jax.vmap` makes a batch of simulated positives, and `jax.grad` of the detector's probability with respect to `rate` exists. The same function, swept over $Q$ at fixed scenes, gives the probability of detection $\mathrm{POD}(Q) = \mathbb{E}[\text{flag} \mid Q]$ per site and per sensor, the detection-limit curve of the [methane campaign](../applications/campaign_methane.md).

:::{note} A Gaussian plume is not a real plume
marss2l's simulator injects real plume shapes for a reason: a steady Gaussian plume is smoother and more regular than the plumes analysts label. Tier 2 mixes both sources, and the ablation that matters is the share of plumax plumes against the scores on real positives (MJ-O6). plumax's puff and Lagrangian models are the next step if the Gaussian plume teaches the wrong shapes.
:::

### 5.4 Evaluation

Every Tier 2 model is scored on the same splits and with the same metrics as MARS-S2L: average precision and the false-positive rate at the operating threshold, per scene and per pixel, on `test_2023` and on the portal's out-of-time set (§6.2). Tier 2 adds three things MARS-S2L does not report: the expected calibration error of the scene probability, the POD curve against $Q$ by sector, and the false-positive rate on clear-sky revisits of sources with no plume. A Tier 2 model replaces MARS-S2L in a comparison only when it beats it on the real positives of both test sets, not on simulated ones.

## 6 Data

### 6.1 Hugging Face

All Hugging Face assets are read through a pinned revision (a commit hash), never `main`, so that a re-upload cannot change a result:

| Repository | Holds | Used for |
|---|---|---|
| `datasets/UNEP-IMEO/MARS-S2L` | 200 × 200 tiles of Sentinel-2 and Landsat with background and cloud mask, ΔXCH₄ for positives, plume polygons; `validated_images_all` and `validated_images_plumes` tables; splits `train_2023`, `val_2023`, `test_2023`; `trained_models/` | Tier 1 parity, Tier 2 training and testing |
| `UNEP-IMEO/MARS-Hyperspectral-models` | `EMIT/UNET_RGB_WMF`, five `.pt` members | §4.7 |
| `datasets/UNEP-IMEO/MARS-Hyperspectral-EMIT-v2025`, `-EnMAP-PRISMA-v2025`, `MARS-Hyperspectral` | the hyperspectral datasets of [@ruzicka2025operational] (EMIT 23.2 GB) | mag1c parity (§4.6), a hyperspectral Tier 2 later |

marss2l's `HfCachedFileSystem` already caches the tables; the geostack stage uses `huggingface_hub.snapshot_download` with `revision=` and `allow_patterns=` to fetch only the split it needs, into `data/external/`, tracked by DVC as an import.

### 6.2 The MARS portal

The Eye on Methane portal publishes MARS-validated plumes and sources as CSV and GeoJSON, with data dictionaries, and gives API access on request. Two things make it worth adding:

1. **An out-of-time test set.** MARS-S2L's splits end with the `*_2023` campaign, and the table was last updated in May 2025. Plumes validated after that date, at sites in the Hugging Face tables and at new ones, score a model on scenes nobody trained on, and on new sites separately.
2. **More positives** for Tier 2 training, from dates before the test window.

It also lacks two things, and both have to be rebuilt:

- **Imagery.** The portal gives where, when and which satellite, not the tile. The stage fetches the scene and a background scene with marss2l's own selection (`BackgroundImageSelector`) and computes the cloud mask and the MBMP as marss2l does, so that the new tiles match the Hugging Face ones.
- **Negatives.** A validated-plume list has no negatives. Clear-sky passes over the same sources on dates with no published plume are the candidates, and they are noisy: a plume nobody validated is not the same as no plume. Within MARS, the reviewed-negative records of the internal database (the `obs` and `attr` schemas of the [geoapps schema](./geoapps_methane_schema.md)) are the clean source, if the team can share them (MJ-O5).

Whether the GeoJSON carries the plume polygon or only the source point decides whether the out-of-time set can score masks or only scenes (MJ-O1).

### 6.3 The pipeline

Four DVC stages, each a thin script over the libraries:

| Stage | Reads | Writes |
|---|---|---|
| `mars_hf_import` | Hugging Face at a pinned revision | the tables, the test tiles and the weights, in `data/external/` |
| `mars_convert` | the weights | the Equinox files and the T1-G1 report, `results/metrics/mars_tier1_load.json` |
| `mars_parity` | test tiles, both models | T1-G2 to T1-G4, `results/metrics/mars_tier1_parity.json` |
| `mars_portal_testset` | the portal export at a recorded date, imagery | the out-of-time tiles and their split manifest |

The parity stage needs PyTorch, so it runs in a `geomodels-torch` pixi environment of its own, and only that stage uses it.

### 6.4 Licences

The MARS-S2L and MARS-Hyperspectral data and weights are CC BY-NC-SA 4.0. marss2l and marshsi are LGPL-3.0, and geonnax, plumax, radtrax and geostack are MIT. This is not legal advice, but three rules keep the layout clean, and the owners of the MARS code should confirm them (MJ-O7):

- **Converted weights are adapted material** of CC BY-NC-SA weights, so they keep that licence and its attribution, are never committed to an MIT repository, and are made on the user's machine by the converter.
- **The architecture is written from its description** (§4.2), not by copying marss2l's classes. The converter reads key names from a state dict, which is data.
- **The prototype imports marss2l** rather than copying it, and so will the parity stage.

## 7 Decisions

### MJ-D1: The MARS-specific detector lives in plumax, the generic blocks in geonnax

**Status:** Proposed

**Context:** The port has generic parts (a classic U-Net, align-corners upsampling, BatchNorm folding) and MARS-specific ones (channel assembly, weight loading, thresholds). Putting everything in one library either teaches geonnax about Sentinel-2 or puts network blocks in a plume library.

**Options:**
- (A) Everything in geonnax: geonnax would know band names, MBMP and Hugging Face paths.
- (B) Everything in plumax: the classic U-Net and the upsampling would be unavailable to any other user of geonnax.
- (C) A new package for MARS: a twenty-third library for one model family.
- (D) Generic blocks in geonnax (`ClassicUNet`, an align-corners `Upsample` mode), and `plumax.detect` for the rest.

**Decision:** (D). plumax owns plume segmentation already, and AGENTS.md allows plumax to import geonnax.

**Consequences:**
- `plumax.detect` adds a dependency of plumax on geonnax, behind a `plumax[detect]` extra.
- The boundaries page closes its open question 5 (§3).

### MJ-D2: Fold BatchNorm into the convolutions for inference

**Status:** Proposed

**Context:** Equinox's `BatchNorm` carries running statistics in an `eqx.nn.State` that every call has to thread, and inference never updates them.

**Options:**
- (A) `eqx.nn.BatchNorm` with `State`, in inference mode.
- (B) Fold each BatchNorm into the convolution before it, at conversion.

**Decision:** (B) for Tier 1. Fine-tuning a converted model with batch statistics would need (A), and Tier 2 avoids the question by using GroupNorm.

**Consequences:**
- The Equinox model has 13,579,393 parameters to PyTorch's 13,587,585, and no state.
- A converted model cannot be fine-tuned with BatchNorm in training mode; it can be fine-tuned with the folded affine maps frozen or free.

### MJ-D3: Align-corners upsampling as a fixed interpolation matrix

**Status:** Proposed

**Context:** `jax.image.resize` has no align-corners mode, and the half-pixel result is 1.06 % of the logit range away from PyTorch's (§8).

**Options:**
- (A) `jax.image.scale_and_translate` with a scale and offset chosen to land the ends on the ends.
- (B) A $(2N \times N)$ matrix per axis, applied with one `einsum`, built in geonnax.
- (C) functax's `interp.Linear` planned from the $N$ source nodes to the $2N$ align-corners targets.

**Decision:** (C) if functax's plan reproduces (B) to rounding on a grid, otherwise (B), which the prototype uses and which is exact. Both keep the operator and its adjoint explicit.

**Consequences:**
- geonnax gains `Upsample(mode="align_corners")` beside its pixel-shuffle default, with the 200-pixel test.

### MJ-D4: PyTorch only in the converter

**Status:** Proposed

**Context:** The released weights are PyTorch pickles, and PyTorch is a large dependency nobody needs at inference.

**Options:**
- (A) `plumax.detect` imports PyTorch to read the weights at load time.
- (B) A converter behind `plumax[convert]` that writes an Equinox file once, cached by the source file's hash.

**Decision:** (B).

**Consequences:**
- The first use of a released model needs PyTorch once; every later use does not.
- The converter reads with `torch.load(weights_only=True)`, as marss2l's `load_weights` does.

### MJ-D5: The converter is strict

**Status:** Proposed

**Context:** marss2l loads weights with `load_state_dict(strict=False)`. A key renamed between training and inference would leave a layer at its random initialisation, silently.

**Options:**
- (A) Mirror marss2l and ignore unmatched keys.
- (B) Fail on any key left over or missing, and report the difference.

**Decision:** (B). Gate T1-G1 runs it on every released checkpoint, which also checks marss2l's own loading.

**Consequences:**
- If a released checkpoint carries keys marss2l ignores (a classification head, say), the converter needs an explicit list of keys to drop, and that list is the finding to report upstream.

### MJ-D6: Converted weights keep the CC BY-NC-SA licence and are never committed

**Status:** Proposed

**Context:** The weights and data are CC BY-NC-SA 4.0; geonnax, plumax and geostack are MIT.

**Options:**
- (A) Publish converted Equinox weights in an MIT repository.
- (B) Publish them on Hugging Face under CC BY-NC-SA, beside the originals, with the owners' agreement.
- (C) Convert on the user's machine and cache.

**Decision:** (C) now, (B) if the owners want it.

**Consequences:**
- Nothing licensed CC BY-NC-SA enters an MIT repository.
- Tests that need released weights run in the DVC stage, not in a library's CI.

### MJ-D7: U-Net++ is not ported in Tier 1

**Status:** Proposed

**Context:** `MyUnetPlusPlus` needs a ResNeXt50 encoder with grouped convolutions, a nested decoder and spatial-and-channel squeeze-excitation, and no released weights use it.

**Options:**
- (A) Port it with Tier 1.
- (B) Port it only if a Tier 2 comparison needs it.

**Decision:** (B).

**Consequences:**
- geonnax's `SqueezeExcitation` stays channel-only until a model needs the spatial half.

### MJ-D8: Pin every Hugging Face read to a revision

**Status:** Proposed

**Context:** The MARS-S2L repository is updated in place (the tables carry a `last_update` column), and a result read from `main` cannot be regenerated.

**Options:**
- (A) Read from `main`.
- (B) Read at a commit hash recorded in `configs/` and in `dvc.lock`.

**Decision:** (B).

**Consequences:**
- Moving to a newer release is a config change and a rerun, visible in the diff.

### MJ-D9: Tier 2 is scored against Tier 1 on real positives only

**Status:** Proposed

**Context:** A model trained on simulated plumes can win on simulated plumes and lose on real ones.

**Options:**
- (A) Report one score on a mixture of real and simulated test plumes.
- (B) Gate on real positives (`test_2023` and the portal's out-of-time set) and report simulated scores apart.

**Decision:** (B).

**Consequences:**
- Simulated plumes are for training and for POD curves, never for the comparison that decides which model runs.

### MJ-D10: Tier 2 conditions on metadata, not on a site table

**Status:** Proposed

**Context:** marss2l's FiLM model learns a scale and shift per site, which helps at known sites, cannot score a new one, and is not supported by its loader.

**Options:**
- (A) A per-site FiLM table, as marss2l's research model.
- (B) FiLM from an encoding of the scene's metadata, with an optional site embedding whose unknown-site entry is trained.

**Decision:** (B).

**Consequences:**
- The out-of-time set's new sites are a direct test of (B).

## 8 What the prototype measured

The prototype builds `UnetOriginal` from the installed marss2l (16 input channels, as MARS-S2L), randomises its BatchNorm statistics and affines so that folding is tested on non-trivial values, converts it, and runs two 200 × 200 tiles of uniform random input. It runs in about a minute on a CPU. marss2l's package `__init__` imports georeader and Earth Engine, so the script loads `models.py` by path, and marss2l is installed without its dependencies:

```bash
python -m venv .venv-mars
.venv-mars/bin/pip install torch jax equinox numpy pyyaml segmentation-models-pytorch
.venv-mars/bin/pip install --no-deps marss2l==0.2.14
.venv-mars/bin/python docs/design/prototypes/mars_detectors_jax.py /tmp/mars_detectors_jax.json
```

:::{table} Logit error of the Equinox port against PyTorch, on 80,000 pixels. Random weights put every logit on one side of 0, so the decisions are counted at the median logit, a threshold through the bulk of the values.
:label: tbl-mj-prototype

| Variant | max abs Δlogit, float64 | as % of the logit range | decisions moved at the median, float64 | max abs Δlogit, float32 | decisions moved, float32 |
|---|---|---|---|---|---|
| Faithful (align corners, exact GELU) | 2.2 × 10⁻¹⁶ | 0.000 | 0 | 1.1 × 10⁻⁷ | 0 |
| Half-pixel upsampling | 1.4 × 10⁻⁴ | 1.059 | 160 | 1.4 × 10⁻⁴ | 161 |
| Tanh GELU | 8.8 × 10⁻⁷ | 0.007 | 10 | 9.4 × 10⁻⁷ | 10 |
| Both | 1.4 × 10⁻⁴ | 1.057 | 159 | 1.4 × 10⁻⁴ | 159 |
:::

The encoder sizes for a 200-pixel tile are 200, 100, 50, 25 and 12, and the decoder pads one row and one column at its first stage and none after. The network has 13,587,585 parameters in PyTorch and 13,579,393 after folding, 54.3 MB in float32.

The logit range on random weights is 1.3 × 10⁻², far narrower than a trained network's, so the percentages say how large each mismatch is relative to the signal and not how many released decisions it would move. Gates T1-G2 and T1-G3 measure that on the released weights.

## 9 Open questions

1. **MJ-O1.** Does the portal's plume GeoJSON carry the plume polygon, or only the source point and the rate? The data dictionary decides whether the out-of-time set scores masks or only scenes.
2. **MJ-O2.** Does `trained_models/` on Hugging Face carry `preds_test_2023.csv` and `config_experiment.json` for each model, as marss2l's training writes them? The first gives T1-G4, the second whether the released MARS-S2L was trained with a classification head.
3. **MJ-O3.** Does radtrax's `MBMP` reproduce `to_mbmp` (median scaling over non-zero pixels, the clamp to $[0, 10]$, the fill value)? If not, is the difference a radtrax option or a separate function in `plumax.detect`?
4. **MJ-O4.** Are the five EMIT `.pt` files state dicts or pickled modules, and which code defined their U-Net?
5. **MJ-O5.** Can the reviewed negatives of the MARS database be shared for training and testing, under what licence, and is there an API for the portal export rather than a manual download?
6. **MJ-O6.** What share of simulated plumax plumes helps before it hurts on real positives, and does the answer differ between onshore and offshore?
7. **MJ-O7.** Do the owners of marss2l and marshsi agree with the licence layout of §6.4, and would they host converted weights (MJ-D6 B)?
8. **MJ-O8.** Should the JAX port eventually run in the MARS pipeline, or stay a research twin checked by the parity stage? The answer decides whether `plumax.detect` needs the georeader-based I/O that marss2l's `predict` has.

## 10 Workstreams

| Workstream | Repository | Delivers | Gate |
|---|---|---|---|
| T1-A | geonnax | `ClassicUNet` with folded or stateful BatchNorm, `Upsample(mode="align_corners")`, exact GELU | the 200-pixel pad test; the prototype's table from unit tests |
| T1-B | plumax | `plumax.detect`: `assemble_mars_s2l`, `mars_s2l_decision`, the converter behind `plumax[convert]` | T1-G1 |
| T1-C | geostack | the `mars_hf_import`, `mars_convert` and `mars_parity` stages and the `geomodels-torch` environment | T1-G2 to T1-G4 |
| T1-D | radtrax | mag1c in JAX, and MBMP parity with `to_mbmp` | §4.6; MJ-O3 |
| T1-E | plumax | the EMIT ensemble, if MJ-O4 allows | G2 and G3 on the hyperspectral test tiles |
| T2-A | plumax, geonnax | the Tier 2 model: geonnax `UNet`, metadata FiLM, SNGP or heteroscedastic head | §5.4 |
| T2-B | plumax, radtrax | simulation inside the training step (§5.3) and POD curves | gradients of POD with respect to $Q$ checked by finite differences |
| T2-C | geostack | `mars_portal_testset` and the out-of-time evaluation | MJ-O1, MJ-O5 |

Tier 1 is T1-A to T1-C, with T1-D alongside; T1-E and all of Tier 2 wait for G3.
