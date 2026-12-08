---
title: 'Retrieval SNR Budget'
subtitle: "radtrax · 5 · Retrieval SNR budget, from photons to plume detection"
short_title: "radtrax · 5 · SNR budget"
description: "A methane map is the last output of a chain of operators that starts with photons leaving the ground. This page follows the plume's signature through that chain, together with three separate error tracks: random noise, structured noise and bias. One running example throughout: a point source over semi-arid ground, seen by an imaging spectrometer and by Sentinel-2."
label: radtrax-snr-budget
date: "2026-12-08"
keywords: [SNR, noise, error propagation, matched filter, methane, imaging spectroscopy, radtrax]
numbering:
  equation: false
math:
  '\y': '\mathbf{y}'
  '\tv': '\mathbf{t}'
  '\g': '\mathbf{g}'
  '\bv': '\mathbf{b}'
  '\w': '\mathbf{w}'
  '\z': '\mathbf{z}'
  '\E': '\mathbb{E}'
  '\J': '\mathcal{J}'
  '\R': '\mathbb{R}'
  '\bmu': '\boldsymbol{\mu}'
  '\beps': '\boldsymbol{\varepsilon}'
  '\SR': '\Sigma_{R}'
  '\SS': '\Sigma_{S}'
---

+++ {"part": "abstract"}

A methane map is the last output of a chain of operators that starts with photons leaving the ground. This page follows the plume's signature through that chain, together with three separate error tracks: random noise, structured noise and bias. One running example throughout: a point source over semi-arid ground, seen by an imaging spectrometer and by Sentinel-2.

+++

::::{tab-set}

:::{tab-item} Family A · hyperspectral

**Matched filter on resolved lines**

Channels of 5–10 nm sample the CH₄ lines across 2100–2450 nm. A matched filter weights them with the inverse scene covariance, so smooth surface spectra can be cancelled.
:::

:::{tab-item} Family B · multispectral

**Band and pass ratios (MBSP, SBMP, MBMP)**

One broad SWIR band (Sentinel-2 B12) carries the signal. Structured noise is removed by ratioing against a reference band, a reference date, or both.
:::
::::

Both families are linear estimators on a vector of measurements. They differ in which vector they see and which weights they are allowed to use. The rest of the page puts numbers on that difference.

(radtrax-snr-budget-s01)=
## 1 · What we measure, what we want, what hides it

Write the forward model first, then linearize it around the plume-free background. Every symbol is defined before it appears in an equation.

$\lambda$
: wavelength (nm).

$L_0(\lambda)$
: top-of-atmosphere radiance of the plume-free background.

$k(\lambda)$
: CH₄ absorption cross-section (m² mol⁻¹).

$A$
: air-mass factor, $A = 1/\cos\theta_s + 1/\cos\theta_v$, with $\theta_s,\theta_v$ the solar and viewing zenith angles.

$\alpha$
: the target: CH₄ column enhancement $\Delta\Omega$ (mol m⁻²) in one pixel.

$\y\in\R^n$
: the measurement vector: radiances or log-reflectances stacked over channels, pixels and dates.

Beer–Lambert for the plume layer:

$$
L(\lambda) = L_0(\lambda) \exp(-\alpha A k(\lambda)).
$$

For a small plume, expand the mean to first order in $\alpha$. The background is $\bmu = \E[\y\mid\alpha=0]$ and the target signature is the derivative of the mean:

$$
\E[\y\mid\alpha] = \bmu + \alpha \tv,   \tv \equiv \frac{\partial \E[\y]}{\partial\alpha}|_{\alpha=0} = -A k\odot L_0 ,
$$

where $\odot$ is the elementwise product. Everything else in $\y$ is error, and it is split into three tracks that are kept apart all the way to the retrieval:

$$
\y = \bmu + \alpha \tv + \underbrace{\beps_R}_{\text{random}} + \underbrace{\beps_S}_{\text{structured}} + \underbrace{\bv}_{\text{bias}},   \operatorname{Cov}(\beps_R) = \SR(\alpha),  \operatorname{Cov}(\beps_S) = \SS .
$$

$\beps_R$ and $\beps_S$ are zero-mean and independent of each other. $\SR$ depends on $\alpha$ because shot noise is Poisson ([§02](#radtrax-snr-budget-s02)). $\bv$ is deterministic. Any linear retrieval applies a weight vector $\g$:

$$
\hat\alpha = \g^\top(\y-\bmu),   \E[\hat\alpha] = \alpha \g^\top\tv + \g^\top\bv,   \operatorname{Var}(\hat\alpha) = \g^\top\SR(\alpha) \g + \g^\top\SS \g .
$$

With the unbiasedness constraint $\g^\top\tv = 1$ and $\Sigma = \SR(0) + \SS$, the variance-minimizing weights are the matched filter, and its variance defines the quantity this page tracks:

$$
\g^\star = \frac{\Sigma^{-1}\tv}{\tv^\top\Sigma^{-1}\tv},   \operatorname{Var}(\hat\alpha^\star) = \J^{-1},   \J \equiv \tv^\top\Sigma^{-1}\tv .
$$

$\J$ is the Fisher information about $\alpha$, and the detection SNR is $\alpha\sqrt{\J}$. The bias never enters $\J$: it moves $\hat\alpha$ without widening it, so it is reported separately as $\g^\top\bv$.

(radtrax-snr-budget-s02)=
## 2 · Three tracks: random, structured, bias

The measurement lives on three axes: space (GSD $\Delta x$, PSF, swath), wavelength (channel spacing $\Delta\lambda$, ISRF or band SRF, range) and time (revisit $\Delta t$, integration time $\tau$, archive). A noise term is classified by **which of these axes it is independent along**. That decides what can remove it.

Random · $\SR$
: Independent along space, wavelength and time. A new realization in every sample. Removed by averaging and smoothing.

Structured · $\SS$
: Random across scenes or detectors, but fixed or correlated along at least one axis. Survives averaging. Removed only by projection or differencing.

Bias · $\bv$
: Deterministic for a given instrument and scene state. No ensemble to average over. Shifts the estimate. Only its time-constant part cancels in differences.

| Term | Track | Space | Wavelength | Time | Covariance or value |
|---|---|---|---|---|---|
| Photon shot (Poisson) | R | indep. | indep. | indep. | $\operatorname{diag}(\gamma (\bmu+\alpha\tv))$ |
| Read noise, dark-current shot | R | indep. | indep. | indep. | $\sigma_r^2 I$ |
| Quantization | R | indep. | indep. | indep. | $(\Delta^2/12) I$ |
| Surface clutter | S | corr. $\ell_s$ | corr. $\ell_\lambda$ | fixed, $\rho_t$ | $\sigma_c^2 D_{L_0}(K_s\otimes K_\lambda)D_{L_0}$ |
| H₂O and aerosol variability | S | corr. | known shapes | varies | low rank, spanned by their Jacobians |
| Fixed-pattern noise, striping | S | indep. across columns, fixed along track | corr. | fixed | per-column offsets and gains, $\sigma_g^2 \bmu\bmu^\top$ blocks |
| Smile and keystone residual | S | per column | shift $\delta\lambda$ | fixed | $\sigma_{\delta\lambda}^2 (\partial_\lambda\bmu)(\partial_\lambda\bmu)^\top$ |
| Co-registration error | S | shift $\delta$ | common | per date | $\sigma_\delta^2 (\nabla\bmu)(\nabla\bmu)^\top$ |
| Absolute calibration gain error | b | common | smooth | drifts | $(\hat G^{-1}G - I) \bmu$ |
| Stray light | b | scene-dependent | smooth | per scene | $H_{\text{stray}} \bmu$ |
| Forward-model error | b | common | line-shaped | fixed | $-A \delta k\odot L_0$, ISRF knowledge, saturation |

Symbols in the table: $\gamma$ is the conversion gain (variance per unit signal), $\sigma_r$ the read noise, $\Delta$ the ADC step, $\sigma_c$ the relative clutter amplitude, $K_s$ and $K_\lambda$ the spatial and spectral correlation kernels with lengths $\ell_s$ and $\ell_\lambda$, $D_{L_0}=\operatorname{diag}(L_0)$, $\sigma_g$ the per-detector gain spread, and $\hat G, G$ the estimated and true gains.

### Shot noise is signal-dependent

In photon counts $N$, Poisson statistics give $\operatorname{Var}(N) = \E[N]$. After the gain $\gamma$, the random covariance follows the mean, plume included:

$$
\SR(\alpha) = \operatorname{diag}(\gamma (\bmu+\alpha\tv)) + (\sigma_r^2 + \Delta^2/12) I,   \operatorname{Var}_R(\hat\alpha) = \g^\top\SR(0) \g + \alpha \g^\top\operatorname{diag}(\gamma \tv) \g .
$$

Since $\tv \lt 0$, absorption lowers the random variance slightly: a plume pixel is darker, so it has fewer photons and less shot noise. For weak plumes the correction is first order in $\alpha$ and small. It matters over dark surfaces and for strong plumes. Two further points:

For a pure Poisson channel the Fisher information is exactly $\sum_i t_i^2/(\gamma\mu_i)$, which equals $\tv^\top\SR(0)^{-1}\tv$, so the Gaussian bookkeeping gives the right $\J$ at $\alpha = 0$. A linear operator does not keep the noise Poisson (a weighted sum of Poisson variables is not Poisson), but its second moments still propagate exactly through $H\SR H^\top$, and that is all this page uses.

### What removes each track

| Operation | R | S | b |
|---|---|---|---|
| Average $N$ samples | $\div N$ | $\times \bar\rho_S$ (mean correlation) | unchanged |
| Smooth (low-pass) | reduced at high frequency | almost unchanged if $\ell \gg$ kernel | smoothed |
| Project with $\Sigma^{-1}$, band ratio | weighted | removed if $\tv$ is outside its subspace | unchanged |
| Difference two dates | $\times 2$ | $\times 2(1-\rho_t)$ | time-constant part cancels |

For methane the structured track usually dominates. To see what happens when it becomes large, write $\SS = U\Lambda U^\top$ with rank $r$, and whiten with the random part: $\tilde\tv = \SR^{-1/2}\tv$, $\tilde U = \SR^{-1/2}U$. Then

$$
\lim_{\Lambda\to\infty} \J  =  \tilde\tv^\top(I - P_{\tilde U}) \tilde\tv ,
$$

where $P_{\tilde U}$ is the orthogonal projector onto the span of $\tilde U$. **Under strong structured noise, only the part of the signature outside its subspace counts.** Sharp CH₄ lines are nearly orthogonal to smooth surface spectra, which is why resolving them pays, and why a single broad band needs extra bands or dates.

(radtrax-snr-budget-s03)=
## 3 · Every stage acts on four objects

A linear stage $H$ maps the signature and each error track. It may also inject new random noise, new structured noise and new bias. The tracks never mix, so they are updated separately:

$$
\tv \leftarrow H\tv,   \SR \leftarrow H\SR H^\top + \Sigma_{R,\text{new}},   \SS \leftarrow H\SS H^\top + \Sigma_{S,\text{new}},   \bv \leftarrow H\bv + \bv_{\text{new}} .
$$

For a convolution (PSF, ISRF, resampling kernel, band SRF), the same update in the Fourier domain is easier to read. With frequency $f$, transfer function $\hat h(f)$, signature spectrum $\hat t(f)$ and noise power spectra $P_R(f), P_S(f)$:

$$
\hat t(f) \leftarrow \hat h(f) \hat t(f),   P_R(f) \leftarrow |\hat h(f)|^2 P_R(f),   P_S(f) \leftarrow |\hat h(f)|^2 P_S(f).
$$

Nonlinear stages (Beer–Lambert saturation, quantization) use their Jacobian in place of $H$. Stages outlined in magenta are rank-reducing and can lose information outright (R1 in [§05](#radtrax-snr-budget-s05)). The detector stage is worked out in full in [§04](#radtrax-snr-budget-s04).

**TRUTH · Radiance field**.

Signal
: $\tv_0 = -A k\odot L_0$: sharp in $\lambda$, plume-shaped in space

Random
: none yet

Structured
: $\SS = \Sigma_c$: surface spectra, H₂O, aerosol

Bias
: none

**OPTICS · Point-spread function**. $H_{\text{psf}}$: spatial convolution, $\hat h(f) = \mathrm{MTF}(f)$

Signal
: plume peak $\times \sigma_f/\sqrt{\sigma_f^2+\sigma_{\text{psf}}^2}$, edges blurred

Random
: none yet: noise is added after the optics

Structured
: clutter blurred slightly; texture above Nyquist aliases back if MTF at Nyquist is high

Bias
: $+ H_{\text{stray}}\bmu$: stray light

**SPEC · Instrument spectral response**. $H_{\text{isrf}}$: spectral convolution

Signal
: line depth $\times \sigma_{\text{line}}/\sqrt{\sigma_{\text{line}}^2+\sigma_{\text{isrf}}^2}$

Random
: none yet

Structured
: smooth clutter nearly unchanged; $+$ smile and keystone residual

Bias
: ISRF knowledge error enters the forward model

**L0 · Detector integration**. box over $\Delta x^2,\Delta\lambda,\tau$: $N \propto L \Delta x^2 \Delta\lambda \tau \mathrm{QE}$, $\hat h(f) = \operatorname{sinc}$

Signal
: integrated with the box; slight extra blur

Random
: $+\operatorname{diag}(\gamma(\bmu+\alpha\tv))$: Poisson. Per-pixel SNR $\propto\sqrt{\Delta x^2\Delta\lambda\tau}$ when shot-limited ([§04](#radtrax-snr-budget-s04))

Structured
: $+$ dark-current and QE non-uniformity (fixed per detector)

Bias
: detector nonlinearity

**L0 · Electronics**. identity plus additive terms

Signal
: unchanged

Random
: $+(\sigma_r^2+\Delta^2/12) I$

Structured
: $+$ per-column offsets

Bias
: offset drift

**L1B · Radiometric calibration**. $\y \leftarrow \hat G^{-1}(\y-\mathbf o)$, a diagonal rescaling

Signal
: rescaled with the data; $\J$ unchanged (invertible)

Random
: $\hat G^{-1}\SR\hat G^{-\top}$: rescaled, still diagonal

Structured
: flat-field residual $\sigma_g$ leaves per-column stripes

Bias
: $+(\hat G^{-1}G - I)\bmu$: absolute gain error

**L1C · Geometric resampling**. $H = W$, interpolation weights; $\hat h(f)$ of the kernel

Signal
: $W\tv$: extra blur; lost outright when downsampling

Random
: $W\SR W^\top$: variance down by $\sum_k w_k^2$, neighbours correlated ([§07](#radtrax-snr-budget-s07))

Structured
: $W\SS W^\top$: nearly unchanged; $+$ co-registration error between dates

Bias
: geolocation error $\approx \delta\cdot\nabla\bmu$ at edges; kernel ringing

*Rank-reducing: this stage can lose information outright (R1).*

**BAND · Spectral aggregation**. $H = S$, rows are band SRFs; rank $n \to$ number of bands

Signal
: $S\tv$: lines averaged over the band, R3 cosine loss

Random
: $S\SR S^\top$: variance $\propto 1/$bandwidth, many photons

Structured
: $S\SS S^\top$: smooth clutter passes almost in full

Bias
: SRF knowledge error

*Rank-reducing: this stage can lose information outright (R1).*

**TIME · Composite or difference**. $H = D$: means and differences over dates

Signal
: mean: diluted if the source is intermittent; difference: kept if the reference is plume-free

Random
: mean of $T$: $\div T$; difference: $\times 2$

Structured
: mean: unchanged; difference: $\times 2(1-\rho_t)$

Bias
: difference: constant part cancels, drift and BRDF change remain

*Rank-reducing: this stage can lose information outright (R1).*

**L2 · Retrieval**. $\hat\alpha = \g^\top(\y-\hat\bmu)$

Signal
: $\alpha \g^\top\tv$

Random
: $\g^\top\SR(\alpha)\g$

Structured
: $\g^\top\SS\g$, plus error in $\hat\bmu$ and $\hat\Sigma$

Bias
: $\g^\top\bv$

(radtrax-snr-budget-s04)=
## 4 · Where the random track comes from

Everything so far treated $\SR$ as given. It is set by how many photons reach each detector element and by the detector's own noise. This section uses a generic instrument with adjustable parameters; [§11](#radtrax-snr-budget-s11) places real instruments on the same picture.

### Radiance to electrons

For one pixel and one spectral channel, define:

$L$
: at-sensor spectral radiance (W m⁻² sr⁻¹ nm⁻¹).

$p,\ F_\#$
: detector pixel pitch (m) and f-number $F_\# = f/D$, with $f$ the focal length and $D$ the aperture diameter.

$\Delta\lambda,\ \tau$
: channel width (nm) and integration time (s).

$\eta,\ \mathrm{QE}$
: optical transmission and detector quantum efficiency.

$h,\ c$
: Planck's constant and the speed of light, so $hc/\lambda$ is the energy of one photon.

The étendue of one pixel is aperture area times pixel solid angle, $\frac{\pi}{4}D^2 (p/f)^2 = \frac{\pi}{4}(p/F_\#)^2$. The signal in photo-electrons is then

$$
S_e = L \frac{\pi}{4}(\frac{p}{F_\#})^2 \Delta\lambda \tau \eta \mathrm{QE} \frac{\lambda}{hc}.
$$

For a pushbroom imager the integration time is capped by the dwell time, $\tau \le \mathrm{GSD}/v_g$, with $v_g$ the ground speed of the footprint. In low Earth orbit $v_g$ is about 7 km s⁻¹, so a 30 m pixel allows roughly 4 ms.

### Noise in electrons

Let $i_d$ be the dark current (e⁻ s⁻¹), $\sigma_{\text{read}}$ the read noise (e⁻ rms), $\mathrm{FW}$ the full-well capacity (e⁻) and $n_b$ the ADC bit depth, so one ADC step is $q = \mathrm{FW}/2^{n_b}$. All four terms are independent between pixels, channels and frames, so they all belong to the random track:

$$
\sigma_e^2 = \underbrace{S_e}_{\text{photon shot}} + \underbrace{i_d \tau}_{\text{dark shot}} + \underbrace{\sigma_{\text{read}}^2}_{\text{read}} + \underbrace{q^2/12}_{\text{quantization}},   \mathrm{SNR} = \frac{S_e}{\sigma_e},   S_e \le \mathrm{FW}.
$$

Converted back to radiance, each channel contributes $(L/S_e)^2\sigma_e^2$ to the diagonal of $\SR$. Because $S_e$ contains $L$, this is exactly the signal-dependent $\SR(\alpha)$ of [§02](#radtrax-snr-budget-s02).

### Three regimes

| Regime | Condition | SNR scales as | Typical case |
|---|---|---|---|
| Read / dark-limited | $S_e \lt i_d\tau + \sigma_{\text{read}}^2$ | $S_e/\sqrt{i_d\tau+\sigma_{\text{read}}^2}$, linear in signal | dark surfaces, narrow channels, warm detector |
| Shot-limited | $S_e$ dominates | $\sqrt{S_e} \propto \sqrt{L \Delta\lambda \tau} p/F_\#$ | bright surfaces, broad bands |
| Full-well cap | $S_e \to \mathrm{FW}$ | at most $\sqrt{\mathrm{FW}}$ per read | only co-adding frames helps |

The reference scene below is the 2300 nm window under a 30° solar zenith angle, with an approximate top-of-atmosphere solar irradiance of 0.07 W m⁻² nm⁻¹ and a two-way transmittance of 0.85 between absorption lines: $L \approx 0.07\cdot\cos 30^\circ\cdot 0.85\cdot\rho/\pi$, with $\rho$ the surface albedo. These are round numbers for illustration, not a radiative-transfer calculation.

:::{figure} ../../images/radtrax-snr-budget/fig-1.svg
:label: radtrax-snr-budget-fig-1
:alt: Per-channel SNR against surface albedo showing read-limited, shot-limited and full-well regimes

**Per-channel SNR at 2300 nm against surface albedo.** The total SNR follows whichever regime is lower. The crossover between read-limited and shot-limited sits where $S_e = i_d\tau + \sigma_{\text{read}}^2$. Narrowing Δλ moves the curve right and down: the same albedo now delivers fewer electrons, and dark surfaces fall into the read-limited regime first. The total curve stops where the detector saturates. Bit depth is fixed at 14.

*At the default settings:* At ρ = 0.25: L ≈ 4.1 W m⁻² sr⁻¹ µm⁻¹, Sₑ ≈ 88.0 ke⁻, SNR ≈ 264 (mixed). Read/dark crossover at ρ ≈ 0.065.
:::

### The detector also adds structured noise and bias

Several detector effects are fixed in time and random across pixels, so they belong to the structured track. Calibration removes most of each; the residual is what enters $\SS$.

| Effect | Track | Form | Shows up as |
|---|---|---|---|
| Photo-response non-uniformity (PRNU) | S | per-pixel gain $1+\epsilon_j$, multiplicative | stripes that scale with brightness |
| Dark-signal non-uniformity (DSNU) | S | per-pixel offset, additive | stripes strongest on dark scenes |
| 1/f noise | S | correlated in time, power $\propto 1/f$ | along-track banding |
| Spectral and spatial crosstalk | S | neighbour leakage, a fixed kernel | smearing of sharp lines and edges |
| Bad and hot pixels | S | outliers at fixed positions | isolated spikes, false positives |
| Nonlinearity | b | $S_e \to S_e + \kappa S_e^2$ | signal-dependent bias, worst near full well |

### Diminishing returns

A better detector only shrinks the random track. With $\sigma_{\alpha,R}\propto 1/\mathrm{SNR}$ and the structured part fixed:

$$
\sigma_\alpha^2(\mathrm{SNR}) = \sigma_{\alpha,R}^2(\mathrm{SNR}_0)(\frac{\mathrm{SNR}_0}{\mathrm{SNR}})^2 + \sigma_{\alpha,S}^2 .
$$

Once $\sigma_{\alpha,S}$ dominates, doubling aperture area or integration time barely moves $\sigma_\alpha$.

:::{figure} ../../images/radtrax-snr-budget/fig-2.svg
:label: radtrax-snr-budget-fig-2
:alt: Retrieval precision against SNR with structured floors

**Retrieval precision against SNR, with a structured floor.** $\sigma_\alpha$ in units of the random-only value at SNR = 100. The dotted line marks the SNR of the [Fig. 1](#radtrax-snr-budget-fig-1) instrument at 25% albedo. Left of where a curve flattens, the instrument is the limit; right of it, the scene is.
:::

(radtrax-snr-budget-s05)=
## 5 · What an operator can and cannot do to $\J$

The rules apply to the total $\Sigma = \SR + \SS$. The bias is outside them: no operator changes how much bias is attributable to the plume except one that cancels $\bv$ itself.

### R1 · Information only drops at rank reduction or added noise

For any $H$ and any $\Sigma_{\text{new}}\succeq 0$:

$$
(H\tv)^\top(H\Sigma H^\top + \Sigma_{\text{new}})^{-1}(H\tv)  \le  \tv^\top\Sigma^{-1}\tv .
$$

Sketch: with $\mathbf u = \Sigma^{-1/2}\tv$ and $\Sigma_{\text{new}}=0$, the left side is $\mathbf u^\top P \mathbf u$ with $P$ the orthogonal projector onto the range of $\Sigma^{1/2}H^\top$, and $P\preceq I$. Adding $\Sigma_{\text{new}}$ only increases the matrix being inverted. Equality holds when $H$ is injective and $\Sigma_{\text{new}}=0$. So an invertible resampling or a calibration rescaling does not change the attainable SNR. Band integration, downsampling and every noise injection do.

### R2 · Correlation hurts through a wrong $\Sigma$

If the filter assumes $\Sigma_a$ but the truth is $\Sigma$, it reaches only a fraction $\eta$ of the attainable $\J$:

$$
\eta = \frac{(\tv^\top\Sigma_a^{-1}\tv)^2}{(\tv^\top\Sigma_a^{-1}\Sigma \Sigma_a^{-1}\tv)(\tv^\top\Sigma^{-1}\tv)} \in (0,1] .
$$

Interpolation makes $\SR$ non-diagonal. A filter that still assumes diagonal random noise loses SNR by this factor.

### R3 · A fixed linear combination loses a Cauchy–Schwarz cosine

A band with SRF weights $\mathbf s$ is one fixed projection:

$$
\mathrm{SNR}^2_{\text{band}} = \frac{(\mathbf s^\top\tv)^2}{\mathbf s^\top\Sigma \mathbf s} = \cos^2\theta_\Sigma \cdot \tv^\top\Sigma^{-1}\tv,
$$

where $\theta_\Sigma$ is the angle between $\Sigma\mathbf s$ and $\tv$ in the $\Sigma^{-1}$ inner product. There is no loss only if $\mathbf s \propto \Sigma^{-1}\tv$. A rectangular 175 nm band is far from that, especially when $\SS$ contains smooth clutter.

(radtrax-snr-budget-s06)=
## 6 · When you smooth, signal and both noise tracks change

Smoothing covers the PSF, the ISRF, resampling kernels, spatial filters on retrieval maps and spectral binning. Take one axis, sampled at unit spacing, and a Gaussian kernel of width $\sigma_k$ (in samples). Three inputs:

signal
: a Gaussian feature of width $\sigma_f$ and peak $a$: an absorption line along $\lambda$, or a plume cross-section along space.

random
: white noise of variance $\sigma_R^2$, independent between samples.

structured
: noise of variance $\sigma_S^2$ with Gaussian correlation $\operatorname{corr}(d) = e^{-d^2/2\ell^2}$ at separation $d$, correlation length $\ell$.

Convolving two Gaussians adds their variances, which gives all three results in closed form:

$$
a  \to  a \frac{\sigma_f}{\sqrt{\sigma_f^2+\sigma_k^2}},   \sigma_R^2  \to  \sigma_R^2\sum_k w_k^2  \approx  \frac{\sigma_R^2}{2\sqrt\pi \sigma_k},   \sigma_S^2  \to  \sigma_S^2 \frac{\ell}{\sqrt{\ell^2+2\sigma_k^2}} .
$$

The approximation for the random term holds once $\sigma_k \gtrsim 1$ sample; the figure uses the exact discrete sum. Read the three factors side by side:

**The signal** loses peak height once the kernel is comparable to the feature. Its area is conserved, but the height is what a detector sees.

**Random noise** falls as $1/\sigma_k$ because each output averages about $2\sqrt\pi \sigma_k$ independent samples. With only random noise, the peak SNR is $\propto \sigma_f\sqrt{\sigma_k}/\sqrt{\sigma_f^2+\sigma_k^2}$, which is maximal at $\sigma_k = \sigma_f$. That is the matched-filter result: smooth at the scale of the feature, and no further.

**Structured noise** falls only once $\sigma_k$ is comparable to $\ell$. If $\ell \gg \sigma_f$, the signal is gone long before the structured noise starts to drop, so smoothing strictly hurts. This is the spectral situation for CH₄ (narrow lines, smooth clutter) and the reason broad ISRFs and bands are so costly.

The same statement in the Fourier domain makes the reason plain. With $f$ in cycles per sample, the three inputs have spectra

$$
|\hat t(f)|^2 = 2\pi\sigma_f^2 a^2 e^{-4\pi^2\sigma_f^2 f^2},   P_R(f) = \sigma_R^2,   P_S(f) = \sqrt{2\pi} \ell \sigma_S^2 e^{-2\pi^2\ell^2 f^2},
$$

and smoothing multiplies all three by $|\hat h(f)|^2 = e^{-4\pi^2\sigma_k^2 f^2}$. Random noise is flat, so a low-pass kernel removes its high-frequency part. Structured noise is concentrated at low frequency, where the kernel passes everything. The best any linear filter can do is the whitened matched filter, $\J = \int |\hat t(f)|^2 / (P_R(f)+P_S(f)) df$: it weights each frequency by how much signal it carries relative to noise there.

**Smoothing can beat random noise. It cannot beat structured noise whose correlation length exceeds the signal width.** For that you need a projection or a difference.

:::{figure} ../../images/radtrax-snr-budget/fig-3.svg
:label: radtrax-snr-budget-fig-3
:alt: Peak SNR after smoothing against kernel width for random, structured and combined noise

**Peak SNR after smoothing, by noise track.** Each curve is the peak SNR after smoothing divided by its value without smoothing, so 1 means no change. All widths are in samples (channels along λ, pixels along space). With random noise alone, SNR rises until the kernel matches the feature, then falls. With structured noise alone, SNR only falls until the kernel reaches ℓ. The total sits between them, and its optimum moves toward no smoothing as σS/σR grows.

*At the default settings:* Combined optimum: σk ≈ 1.0 samples, SNR × 1.19.
:::

:::{figure} ../../images/radtrax-snr-budget/fig-4.svg
:label: radtrax-snr-budget-fig-4
:alt: Power spectra of signal, random and structured noise with the smoothing kernel response

**The same smoothing in the Fourier domain.** Spectra before smoothing, using σf, ℓ and σS/σR from [Fig. 3](#radtrax-snr-budget-fig-3), with σR = 1 and a = 1. The kernel multiplies all three curves by the dashed line. Its cut-off removes random power where the signal is already weak, but structured power sits at the lowest frequencies together with most of the signal, and the kernel cannot separate them.
:::

### Averaging law

Averaging $N$ samples is the box-kernel case. With $\bar\rho_S$ the mean pairwise correlation of the structured term over those samples:

$$
\operatorname{Var}(\frac1N\sum_{i=1}^N \varepsilon_i) = \frac{\sigma_R^2}{N} + \bar\rho_S \sigma_S^2 .
$$

The random part decays without limit. The structured part stays at $\bar\rho_S \sigma_S^2$, and the bias is untouched. This is the noise floor that aggregation cannot get below; how it turns into a minimum detectable plume is left for a separate section.

(radtrax-snr-budget-s07)=
## 7 · Interpolation trades variance for correlation

Resampling to a grid shifted by a sub-pixel fraction $s\in[0,1]$ produces each output as $y'_i=\sum_k w_k(s) y_{i+k}$. This acts differently on each track:

**Random:** for white input of variance $\sigma_R^2$, the output variance and the lag-1 correlation between neighbouring outputs are

$$
\frac{\operatorname{Var}(y'_i)}{\sigma_R^2} = \sum_k w_k^2,   \rho_1 = \frac{\sum_k w_k w_{k+1}}{\sum_k w_k^2}.
$$

**Structured:** the kernel spans one or two pixels, far shorter than the clutter length, so $\SS$ is almost unchanged ([§06](#radtrax-snr-budget-s06)). What matters is the shift between dates: it decorrelates the clutter field ([§09](#radtrax-snr-budget-s09)).

**Bias:** a geolocation error $\delta$ adds $\delta\cdot\nabla\bmu$, which is large only at albedo edges.

In 2-D with a separable kernel the random-variance factor is squared. The variance drop looks like a gain, but by R1 the information is unchanged, and by R2 a filter that ignores $\rho_1$ loses part of it.

:::{figure} ../../images/radtrax-snr-budget/fig-5.svg
:label: radtrax-snr-budget-fig-5
:alt: Variance factor after resampling

**Random noise after 1-D resampling, by kernel and sub-pixel shift.** Left: output variance relative to input. Right: correlation between adjacent output pixels. Nearest neighbour keeps noise white but adds up to half a pixel of geolocation error. Cubic keeps more variance than linear because its negative lobes add weight. The same lobes produce ringing at albedo edges, which looks like a plume edge.
:::

(radtrax-snr-budget-s08)=
## 8 · Hyperspectral matched filter

The operational form (Thompson et al., 2015) estimates the background mean $\hat\bmu$ and covariance $\hat\Sigma$ from the scene itself, usually per detector column for a pushbroom instrument, and builds the signature from the mean:

$$
\hat\alpha = \frac{(\y-\hat\bmu)^\top\hat\Sigma^{-1}\tv}{\tv^\top\hat\Sigma^{-1}\tv},   \tv = -A k\odot\hat\bmu .
$$

Because $\hat\Sigma$ is a scene statistic, it estimates $\SR + \SS$ together, including every correlation introduced upstream. That handles R2 automatically, at the price of estimating an $n\times n$ matrix. It does nothing about $\bv$.

The figures use a stylized CH₄ spectrum: P, Q and R branches of two combination bands near 2320 and 2370 nm, built from a rotational line model rather than HITRAN, so treat the shapes as qualitative. The random track uses the detector model of [§04](#radtrax-snr-budget-s04): each channel collects $S_e$ electrons in proportion to $L_0(\lambda)$ and its width, plus a fixed read-and-dark noise. The structured track is relative reflectance variability with amplitude $\sigma_c$ and spectral correlation length $\ell_\lambda$.

:::{figure} ../../images/radtrax-snr-budget/fig-6.svg
:label: radtrax-snr-budget-fig-6
:alt: Stylized methane transmission spectrum with channel sampling and the Sentinel-2 B12 passband

**What a channel sees of the CH₄ lines.** Relative radiance $L/L_0 = 1 - \alpha A k(\lambda)$ for a plume with 8% peak line depth. This is [§06](#radtrax-snr-budget-s06) applied along wavelength: the ISRF is the kernel, the lines are the feature. Narrow channels keep the line contrast that separates CH₄ from smooth surface spectra. B12 covers only the short-wavelength R-branch wing and averages it over about 175 nm.
:::

:::{figure} ../../images/radtrax-snr-budget/fig-7.svg
:label: radtrax-snr-budget-fig-7
:alt: Matched filter SNR versus channel width for three structured-noise levels

**Matched-filter SNR against channel width.** $\sqrt{\J}$ over 2100–2450 nm with channel spacing equal to FWHM, normalized to the best random-only value. With random noise only, very narrow channels are read-noise limited, so the curve first rises as channels widen and collect more electrons, then falls once the lines blur. Set read noise to zero to recover the pure shot-limited case. With structured noise, the loss is steep, because narrow lines are what the filter uses to project it out. The single broad band carries the full structured variance. Vertical guides mark approximate sampling of current imagers.
:::

### Two losses that [Fig. 7](#radtrax-snr-budget-fig-7) does not show

**Covariance estimation.** With $N$ background pixels and $n$ channels, a filter built from the sample covariance reaches on average (Reed, Mallett and Brennan, 1974):

$$
\E[\eta] = \frac{N-n+2}{N+1}.
$$

A loss of half the SNR² needs only $N\approx 2n$. Per-column covariances for a 100–250 channel window with a few hundred rows sit close to this regime, so shrinkage or subspace regularization is not optional.

**Contamination and linearity.** Plume pixels inside $\hat\bmu$ and $\hat\Sigma$ partly absorb the signature into the background and bias $\hat\alpha$ low. Strong plumes saturate Beer–Lambert, so $\tv$ taken at $\alpha=0$ underestimates large enhancements. Masked re-estimation and iterative or log-space filters (for example the sparse iterative scheme of Foote et al., 2020) address both.

(radtrax-snr-budget-s09)=
## 9 · Band and pass methods are fixed weight vectors

For Sentinel-2, let $R_{11}, R_{12}$ be top-of-atmosphere reflectances in B11 (≈1610 nm) and B12 (≈2190 nm) on the target date, and primes mark a plume-free reference date. Varon et al. (2021) define three fractional-change retrievals, each with a scaling $c$ fitted by least squares over the scene:

$$
\Delta R_{\text{MBSP}} = \frac{c R_{12} - R_{11}}{R_{11}},   \Delta R_{\text{SBMP}} = \frac{c R_{12} - R'_{12}}{R'_{12}},   \Delta R_{\text{MBMP}} = \Delta R_{\text{MBSP}} - \Delta R'_{\text{MBSP}} .
$$

For small changes $\Delta R \approx \ln(cR_{12}/R_{\text{ref}})$, so all three are linear in the log-reflectance vector

$$
\z = [\ln R_{11},\ \ln R_{12},\ \ln R'_{11},\ \ln R'_{12}]^\top \in \R^4 .
$$

Let $\bar k_{b}$ be the SRF-weighted cross-section in band $b$, $\sigma_n^2$ the per-band random variance, $\sigma_c^2$ the structured (clutter) variance of log-reflectance across the scene, $\rho_\lambda$ the B11–B12 clutter correlation and $\rho_t$ the date-to-date clutter correlation. Assuming separable clutter, the two tracks are:

$$
\tv_z = -\alpha A [\bar k_{11},\ \bar k_{12},\ 0,\ 0]^\top,   \Sigma_{R,z} = \sigma_n^2 I_4,   \Sigma_{S,z} = \sigma_c^2 (K_t\otimes K_\lambda),   K_\bullet = \begin{pmatrix}1&\rho_\bullet\\ \rho_\bullet&1\end{pmatrix}.
$$

Each method is a weight vector $\w$ on $\z$, with regression coefficients taken from $\Sigma_z = \Sigma_{R,z}+\Sigma_{S,z}$, the way $c$ is fitted from the scene:

| Method | Weights $\w$ | Uses |
|---|---|---|
| SBSP | $[0,1,0,0]$ | one band, one date |
| MBSP | $[-\beta,1,0,0]$, $\beta=\Sigma_{21}/\Sigma_{11}$ | $\rho_\lambda$ |
| SBMP | $[0,1,0,-\gamma]$, $\gamma=\Sigma_{24}/\Sigma_{44}$ | $\rho_t$ |
| MBMP | $\mathbf a - \delta \mathbf c$ with $\mathbf a=[-\beta,1,0,0]$, $\mathbf c=[0,0,-\beta,1]$, $\delta=\frac{\mathbf a^\top\Sigma\mathbf c}{\mathbf c^\top\Sigma\mathbf c}$ | $\rho_\lambda$ and $\rho_t$ |
| Optimal | $\w\propto\Sigma_z^{-1}\tv_z$ | upper bound $\tv_z^\top\Sigma_z^{-1}\tv_z$ |

$$
\mathrm{SNR}^2_{\w} = \frac{(\w^\top\tv_z)^2}{\w^\top\Sigma_{R,z}\w + \w^\top\Sigma_{S,z}\w},   \w^\top\Sigma_{R,z}\w = \sigma_n^2 \|\w\|^2,   \w^\top\Sigma_{S,z}\w = \sigma_c^2 \w^\top(K_t\otimes K_\lambda)\w .
$$

Differencing pays with random noise ($\|\w\|^2$ grows from 1 to about 4 for MBMP) to cancel structured noise. That trade only wins when structured noise dominates and the correlations are high. The bias in log-reflectance (absolute calibration, BRDF change between dates, surface absorbers in B12) enters as $\w^\top\bv_z$ and is not plotted.

:::{figure} ../../images/radtrax-snr-budget/fig-8.svg
:label: radtrax-snr-budget-fig-8
:alt: SNR of SBSP, MBSP, SBMP, MBMP and the optimal filter against temporal clutter correlation

**SNR of each multispectral method against temporal clutter correlation.** SNR relative to a single B12 image with random noise only ($\alpha A\bar k_{12}/\sigma_n$). The x-axis is stretched near 1 because that is where differencing acts. MBSP does not depend on $\rho_t$. SBMP and MBMP overtake it only once $1-\rho_t$ is small. The gap to the dashed bound is SNR left on the table by fixed regressions.
:::

:::{figure} ../../images/radtrax-snr-budget/fig-9.svg
:label: radtrax-snr-budget-fig-9
:alt: Structured and random variance shares by method

**Random and structured shares of each method's error, at the selected ρt.** Bar length is the noise-equivalent $\alpha$, $\sqrt{\w^\top\Sigma_z\w}/|\w^\top\tv_z|$, scaled to the worst method. The split shows which track dominates. A mostly teal bar means the method has removed the structured noise and is now random-limited, so more differencing cannot help it.
:::

### Resampling feeds straight into $\rho_t$

A co-registration error $\delta$ between the two dates samples the clutter field at shifted positions. With a clutter field of spatial correlation length $L_s$ and Gaussian autocorrelation, the effective temporal correlation is

$$
\rho_t^{\text{eff}} = \rho_t^{\text{surf}} \exp(-\frac{\delta^2}{2L_s^2}).
$$

For $\delta = 5$ m (a quarter of a 20 m pixel) and $L_s = 40$ m, the factor is 0.992, so $1-\rho_t \ge 0.008$ even for an unchanged surface. In [Fig. 8](#radtrax-snr-budget-fig-8) that is the region where MBMP and SBMP gains flatten. Sub-pixel co-registration is therefore an SNR term, not just a geometry term. The same holds for $\rho_\lambda$: clays, carbonates and hydrocarbons absorb near 2.2–2.3 µm, lower $\rho_\lambda$ locally, and appear as methane-like signal in B12.

(radtrax-snr-budget-s10)=
## 10 · Pixel size helps only when structured noise is the limit

A mass-balance argument (Jacob et al., 2016) gives a detection threshold for a point source that scales with wind speed $U$, pixel size $W$ and per-pixel column precision $\sigma_\Omega$: $Q_{\min}\propto U W \sigma_\Omega(W)$. The random track falls with pixel area, while the structured track does not, so with $W_0$ a reference pixel size:

$$
\sigma_\Omega^2(W) = \sigma_{R}^2(\frac{W_0}{W})^2 + \sigma_S^2  \Longrightarrow  Q_{\min}(W) \propto W\sqrt{\sigma_{R}^2 (W_0/W)^2 + \sigma_S^2}.
$$

:::{figure} ../../images/radtrax-snr-budget/fig-10.svg
:label: radtrax-snr-budget-fig-10
:alt: Detection threshold against pixel size

**Detection threshold against pixel size.** $Q_{\min}$ relative to the random-only value, with $\sigma_R$ defined at $W_0 = 30$ m. When random noise dominates, coarser pixels gain photons as fast as they dilute the plume and the threshold is flat. When structured noise dominates, it grows linearly with $W$. The scaling ignores how many plume pixels a detector needs, which favours finer pixels further.
:::

(radtrax-snr-budget-s11)=
## 11 · EMIT, EnMAP, Tanager-1, Sentinel-2, Landsat 8/9

The table collects the published characteristics that matter for the random track, each with its source [S1–S10]. A dash means the cited sources did not state the value. I did not fill gaps from memory.

| Instrument | GSD | Swath | SWIR sampling or band | Quoted SWIR SNR | Optics | Detector | Bits |
|---|---|---|---|---|---|---|---|
| Imaging spectrometers (Family A) |  |  |  |  |  |  |  |
| **EMIT** (ISS) | 60 m [S2] | 75 km [S2] | ~7.4 nm sampling, ~7.5 nm resolution, 381–2493 nm [S1, S2] | — (listed as pending peer review [S2]) | F/1.8, 110 mm pupil, 193.5 mm focal length [S1] | HgCdTe, 1280 × 480, 30 µm pixels [S1] | — |
| **EnMAP** | 30 m [S3] | 30 km [S3] | 10 nm (900–2450 nm) [S3] | > 150 at 2200 nm, for 30% albedo, 30° SZA, sea level, 40 km visibility [S3] | F/3.0, 174 mm aperture, 522.4 mm focal length [S3] | — | ≥ 14 [S3] |
| **Tanager-1** | 30 m [S4, S5] | 18.6–24.2 km [S5] | 5 nm sampling, 5.5 nm FWHM, 400–2500 nm [S5] | 310–655 at 2200 nm, depending on imaging mode [S5] | three-mirror anastigmat, 400 mm focal length [S4] | MCT, 640 × 480 [S4] | — |
| Multispectral imagers (Family B) |  |  |  |  |  |  |  |
| **Sentinel-2 MSI** | 20 m (B11, B12) [S6] | — | B11 1613.7 nm / 90 nm, B12 2202.4 nm / 174 nm (S2A); B12 2185.7 nm / 184 nm (S2B) [S6] | requirement 100 at L{sub}`ref` = 4 (B11) and 1.5 (B12) [S7]; all bands compliant with > 27% margin [S8] | three-mirror anastigmat, 150 mm pupil [S6] | MCT on CMOS readout, passively cooled below 195 K [S6] | — |
| **Landsat 8 OLI / 9 OLI-2** | 30 m [S9, S10] | — | B6 1.57–1.65 µm, B7 2.11–2.29 µm [S10] | requirement 100 at L{sub}`typical` = 1.7 (B7); pre-flight engineering unit measured 360 (B7) and 280 (B6) [S9] | — | pushbroom, ~6000 detectors per band [S9] | 12 (L8) [S9], 14 (L9) [S10] |

**The quoted SNRs are not directly comparable.** Each is stated at a different reference radiance (an albedo for EnMAP, a radiance level for Sentinel-2 and Landsat, unstated conditions for Tanager-1), and for a different channel width. Two scalings from [§04](#radtrax-snr-budget-s04) put them on one footing:

$$
\mathrm{SNR}(L) \approx \mathrm{SNR}_{\text{ref}}\sqrt{L/L_{\text{ref}}}\ \ \text{(shot-limited)},   \mathcal{F} \equiv \mathrm{SNR}\sqrt{\frac{350\ \text{nm}}{\Delta\lambda}} .
$$

$\mathcal F$ is the random-track figure of merit across the 2100–2450 nm window: a matched filter that combines $350/\Delta\lambda$ independent channels gains the square root of that count. Lines of constant $\mathcal F$ in [Fig. 11](#radtrax-snr-budget-fig-11) mark equal random-track information for a spectrally flat signal. For a broad band, R3 applies on top: the band collects the photons but averages away the line structure, so equal $\mathcal F$ does not mean equal methane sensitivity, and none of this touches the structured track.

The radiances also differ by scene. With the round numbers of [§04](#radtrax-snr-budget-s04), Sentinel-2's B12 reference of 1.5 W m⁻² sr⁻¹ µm⁻¹ corresponds to an albedo of roughly 0.1, while EnMAP's reference is 30% albedo. Rescaled to that darker scene, EnMAP's 150 would drop by about √3.3 ≈ 1.8 in the shot-limited regime, and more if read noise matters. That is the size of correction needed before ranking instruments on quoted SNR.

:::{figure} ../../images/radtrax-snr-budget/fig-11.svg
:label: radtrax-snr-budget-fig-11
:alt: Quoted SWIR SNR of five instruments against channel width

**Quoted SWIR SNR against channel width.** Values exactly as quoted in the table, each at its own reference radiance. Tanager-1 is drawn as a range across imaging modes; EnMAP is a lower bound. EMIT has no published SNR in the sources checked, so it appears only as its sampling interval. Sentinel-2 values are requirements; ESA reports margins above them [S8] but the per-band measured values were not in the extracted report text.
:::

Two points follow. First, among the spectrometers the random-track figure of merit spans roughly a factor of six, from EnMAP's lower bound to Tanager-1's best mode. Second, Tanager's own published detection limit (90% probability of detection at 90–180 kg h⁻¹ for 3 m s⁻¹ wind, 35° solar zenith and 25% albedo [S5]) is stated with exactly the scene conditions this page says it must depend on. That is the hand-off to a later section on detection floors.

(radtrax-snr-budget-s12)=
## 12 · Where each family loses SNR

| Track or stage | Family A: HSI matched filter | Family B: S2 MBSP / SBMP / MBMP |
|---|---|---|
| S structured | Projected out by $\hat\Sigma^{-1}$ when lines are resolved ([§02](#radtrax-snr-budget-s02)). | Removed only through $\rho_\lambda$ and $\rho_t$. Residual usually dominates. |
| R random | Narrow channels have few photons. The filter recombines them, so it is rarely the limit once structured noise is present. | Broad bands collect many photons. Becomes the limit only after differencing. |
| b bias | $k(\lambda)$, H₂O, ISRF knowledge, saturation. | Surface absorbers in B12, BRDF and moisture changes between dates. |
| Spectral aggregation | Only the ISRF. Loss grows with FWHM ([Fig. 7](#radtrax-snr-budget-fig-7)). | One 175 nm projection on the band wing. R3 cosine loss. |
| Resampling | Correlated random noise is absorbed by the scene covariance. | Misregistration directly lowers $\rho_t$. |
| Statistics estimation | $n\times n$ covariance: RMB loss, plume contamination. | Scalar regressions: cheap, but contaminated by plume pixels. |

(radtrax-snr-budget-s13)=
## 13 · The three-track propagator in JAX

If each axis's operator acts on its own axis, $H = H_{\mathbf r}\otimes H_\lambda\otimes H_t$ and both covariances keep a Kronecker structure, which keeps image-scale budgets tractable. The dense version below is the reference.

```{code-block} python
import jax.numpy as jnp
from jax.scipy.linalg import solve_triangular

def propagate(t, ΣR, ΣS, b, H, ΣR_new, ΣS_new, b_new):
    # t ← H t                          (m,) ← (m,n)·(n,)
    t = H @ t
    # Σ_R ← H Σ_R Hᵀ + Σ_R,new          (m,m)
    ΣR = H @ ΣR @ H.T + ΣR_new
    # Σ_S ← H Σ_S Hᵀ + Σ_S,new          (m,m)
    ΣS = H @ ΣS @ H.T + ΣS_new
    # b ← H b + b_new                  (m,)
    b = H @ b + b_new
    return t, ΣR, ΣS, b

def shot_cov(μ, t, α, γ, σr2):
    # Σ_R(α) = diag(γ (μ + α t)) + σ_r² I   (n,n)
    return jnp.diag(γ * (μ + α * t)) + σr2 * jnp.eye(μ.shape[0])

def info(t, ΣR, ΣS):
    # Σ = Σ_R + Σ_S = L Lᵀ              (n,n)
    L = jnp.linalg.cholesky(ΣR + ΣS)
    # u = L⁻¹ t                        (n,)
    u = solve_triangular(L, t, lower=True)
    # 𝒥 = tᵀ Σ⁻¹ t = uᵀu              scalar
    return u @ u

def budget(g, t, ΣR, ΣS, b):
    # gain    = gᵀt                     scalar
    gain = g @ t
    # var_R   = gᵀΣ_R g / (gᵀt)²         scalar
    # var_S   = gᵀΣ_S g / (gᵀt)²         scalar
    # bias_α  = gᵀb / gᵀt                scalar
    return dict(var_R=(g @ ΣR @ g) / gain**2,
                var_S=(g @ ΣS @ g) / gain**2,
                bias=(g @ b) / gain)

def mbmp_weights(Σz):
    # z = [ln R₁₁, ln R₁₂, ln R′₁₁, ln R′₁₂]   (4,)
    # β = Cov(ℓ₁₂, ℓ₁₁) / Var(ℓ₁₁)      scalar
    β = Σz[1, 0] / Σz[0, 0]
    a = jnp.array([-β, 1.0, 0.0, 0.0])   # MBSP, target date  (4,)
    c = jnp.array([0.0, 0.0, -β, 1.0])   # MBSP, reference    (4,)
    # δ = aᵀΣc / cᵀΣc                   scalar
    δ = (a @ Σz @ c) / (c @ Σz @ c)
    # w = a − δ c                       (4,)
    return a - δ * c
```

Running a synthetic scene through every stage and recording `budget` after each one gives an SNR waterfall with the random, structured and bias contributions kept apart, for any instrument configuration.

## References

1. Thompson, D. R. et al. (2015). Real-time remote detection and measurement for airborne imaging spectroscopy: a case study with methane. *Atmos. Meas. Tech.*
2. Varon, D. J. et al. (2021). High-frequency monitoring of anomalous methane point sources with multispectral Sentinel-2 satellite observations. *Atmos. Meas. Tech.*
3. Reed, I. S., Mallett, J. D. and Brennan, L. E. (1974). Rapid convergence rate in adaptive arrays. *IEEE Trans. Aerosp. Electron. Syst.*
4. Jacob, D. J. et al. (2016). Satellite observations of atmospheric methane and their value for quantifying methane emissions. *Atmos. Chem. Phys.*
5. Foote, M. D. et al. (2020). Fast and accurate retrieval of methane concentration from imaging spectrometer data using sparsity prior. *IEEE Trans. Geosci. Remote Sens.*
6. Keys, R. (1981). Cubic convolution interpolation for digital image processing. *IEEE Trans. Acoust. Speech Signal Process.*

### Instrument sources ([§11](#radtrax-snr-budget-s11))

1. [S1] NASA JPL, [EMIT instrument specifications](https://earth.jpl.nasa.gov/emit/instrument/specifications).
2. [S2] LP DAAC, [EMIT L1B Radiance User Guide v1](https://lpdaac.usgs.gov/documents/1568/EMITL1BRAD_User_Guide_v1.pdf).
3. [S3] DLR/GFZ, [EnMAP specifications](https://www.enmap.org/data/doc/EnMAP_Specs.pdf).
4. [S4] Planet, [Tanager imagery documentation](https://docs.planet.com/data/imagery/tanager/).
5. [S5] Carbon Mapper, [Tanager methane performance specifications](https://carbonmapper.org/articles/tanager-methane-performance-specifications).
6. [S6] ESA, [Sentinel-2 MSI instrument](https://sentinel.esa.int/web/sentinel/technical-guides/sentinel-2-msi/msi-instrument).
7. [S7] ESA, [Sentinel-2 MSI mission performance](https://sentinel.esa.int/web/sentinel/technical-guides/sentinel-2-msi/mission-performance).
8. [S8] ESA, [S2 MSI annual performance report 2023](https://sentinel.esa.int/documents/d/sentinel/ompc-cs-apr-003-i1r0-s2-msi-annual-performance-report-2023).
9. [S9] NASA NTRS, [LDCM Operational Land Imager radiometric performance](https://ntrs.nasa.gov/api/citations/20120002315/downloads/20120002315.pdf).
10. [S10] USGS, [Landsat 9 mission page](https://www.usgs.gov/landsat-missions/landsat-9).

:::{admonition} Sources and status
:class: dropdown

From the artifact "Retrieval SNR Budget", an explainer of the methane retrieval series, converted on 8 December 2026.

Every section of the page is here, in its order. Changed in conversion: the maths, rendered in the browser by MathJax, is MyST maths, without the sizing macros that break on a phone; the eleven figures, drawn by the page's scripts with sliders, are SVG files at the default slider settings, each with its readout in the caption and its legend drawn into the figure; the bar chart of [Fig. 9](#radtrax-snr-budget-fig-9) is an SVG drawn from the same numbers; the methane absorption strip under the title is left out.

Not linked, because their pages are not on this site: nothing.
:::
