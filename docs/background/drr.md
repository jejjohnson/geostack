---
title: 'Keep only what the leading components cannot predict'
subtitle: "GeoStack · background · scientific ML · dimensionality reduction"
short_title: "Dimensionality reduction via regression"
description: "Dimensionality reduction via regression (DRR; Laparra, Malo and Camps-Valls, 2015) starts from PCA and then predicts each later score from the earlier ones with kernel ridge regression. Only the prediction error is kept as a feature. The map stays invertible and volume-preserving, and cutting it short loses less than cutting PCA short when the data lie on a curved manifold."
label: bg-drr
date: "2026-12-08"
keywords: [PCA, dimensionality reduction via regression, DRR, nonlinear PCA, hyperspectral, feature extraction]
numbering:
  equation: false
---

+++ {"part": "abstract"}

Dimensionality reduction via regression (DRR; Laparra, Malo and Camps-Valls, 2015) starts from PCA and then predicts each later score from the earlier ones with kernel ridge regression. Only the prediction error is kept as a feature. The map stays invertible and volume-preserving, and cutting it short loses less than cutting PCA short when the data lie on a curved manifold. It is one of the [scientific ML lens](#lens-scientific-ml)'s worked pages; [manifold learning](#bg-manifold-learning) takes the nonlinear step further.

+++

:::{important} TL;DR · One regression per score, one unit-triangular Jacobian

- **PCA scores are uncorrelated, not independent.** A later score $z_i$ can still be a smooth function of the earlier ones $\vect{z}_{<i}$, and on curved data it often is.
- **DRR swaps each later score for its prediction error** $r_i = z_i - g_i(\vect{z}_{<i})$, where $g_i$ is a kernel ridge regression. The first score stays as it is.
- **The map is invertible with $\det \vect{J}_r = 1$.** The Jacobian is lower triangular with ones on the diagonal, whatever $g_i$ is. The forward pass is parallel over $i$; the inverse is sequential.
- **On the running example** (285-channel spectra from a three-factor simulator), three DRR features reach the noise floor of 0.0039 [L]. PCA needs six.
- **The limit:** DRR only helps when the dropped scores are functions of the kept ones. Two of the eight scores here had nothing to predict, and the cost at test time is $N$ kernel evaluations per score per pixel.
:::

## Four operators from spectrum to code and back

The page follows one pixel spectrum through the four boxes below. Box 2 is the contribution of the method; the other three are PCA, a truncation and the inverse. Every box is a `Use` operator whose parameters $\gvect{\theta}$ were fitted beforehand (the `Train` cards come in sections 1 and 2).

**[1 · Linear stage: PCA scores](#bg-drr-s1)**

$$
\vect{z} = \gmat{\Phi}^\top (\vect{y} - \hat{\gvect{\mu}}_y) \tag{1}
$$

| Role | Symbol | Shape | Unit | Note |
|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\vect{y}}$ | `(band,)` | [L] |  |
| <span class="gs-role gs-role-par">Parameter</span> | $\rPar{\hat{\gvect{\mu}}_y}$ | `(band,)` | [L] |  |
|  | $\rPar{\gmat{\Phi}}$ | `(band, score)` | — |  |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\vect{z}}$ | `(score,)` | [L] | eq. 1 |

*↓ score $i$ is predicted from the scores before it*

**[2 · Forward: predict and subtract](#bg-drr-s3)**

$$
\hat{\mu}_i = k(\vect{z}_{<i}, \mat{Z}_{<i}; \ell_i) \gvect{\theta}_i \tag{1}
$$

$$
r_1 = z_1 \tag{2}
$$

$$
r_i = z_i - \hat{\mu}_i \tag{3}
$$

| Role | Symbol | Shape | Unit | Note |
|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\vect{z}}$ | `(score,)` | [L] |  |
| <span class="gs-role gs-role-par">Parameter</span> | $\rPar{\gvect{\theta}_i}$ | `(sample,)` | [L] | one per $i \ge 2$ |
|  | $\rPar{\mat{Z}}$ | `(sample, score)` | [L] | training scores kept |
|  | $\rPar{\ell_i}$ | `(score,)` | [L] | tuned, not solved for |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{\hat{\mu}_i}$ | `(score,)` | [L] | eq. 1 |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\vect{r}}$ | `(score,)` | [L] | eq. 2, 3 |

*↓ keep the first $D_r$ features, drop the rest*

**[3 · Truncate](#bg-drr-s4)**

$$
\vect{r}_{1:D_r} = (r_1, \ldots, r_{D_r})^\top \tag{1}
$$

| Role | Symbol | Shape | Unit | Note |
|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\vect{r}}$ | `(score,)` | [L] |  |
| <span class="gs-role gs-role-ext">External input</span> | $\rExt{D_r}$ | `()` | — | chosen per call |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\vect{r}_{1:D_r}}$ | `(Dr,)` | [L] | eq. 1 |

*↓ rebuild the dropped scores from the kept ones*

**[4 · Inverse: predict and add back](#bg-drr-s4)**

$$
\hat{z}_1 = r_1 \tag{1}
$$

$$
\hat{\mu}_i = k(\hat{\vect{z}}_{<i}, \mat{Z}_{<i}; \ell_i) \gvect{\theta}_i \tag{2}
$$

$$
\hat{z}_i = \hat{\mu}_i + \mathbf{1}[i \le D_r] r_i \tag{3}
$$

$$
\hat{\vect{y}} = \hat{\gvect{\mu}}_y + \gmat{\Phi} \hat{\vect{z}} \tag{4}
$$

| Role | Symbol | Shape | Unit | Note |
|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\vect{r}_{1:D_r}}$ | `(Dr,)` | [L] |  |
| <span class="gs-role gs-role-ext">External input</span> | $\rExt{D_r}$ | `()` | — |  |
| <span class="gs-role gs-role-par">Parameter</span> | $\rPar{\gvect{\theta}_i, \mat{Z}, \ell_i, \hat{\gvect{\mu}}_y, \gmat{\Phi}}$ |  |  | as in boxes 1 and 2 |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{\hat{\vect{z}}}$ | `(score,)` | [L] | eq. 1, 3 |
|  | $\rEst{\hat{\mu}_i}$ | `(score,)` | [L] | eq. 2 |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\hat{\vect{y}}}$ | `(band,)` | [L] | eq. 4 |

|  | Kind | Dimensions | Example here |
|---|---|---|---|
|  | scalar | `()` | $r_i$, $\ell_i$, $D_r$ |
|  | vector | `(score,)` | scores $\vect{z}$, features $\vect{r}$ |
|  | spectrum | `(band,)` | radiance $\vect{y}$, mean $\hat{\gvect{\mu}}_y$ |
|  | matrix / operator | `(band, score)` | basis $\gmat{\Phi}$, kernel matrix $\mat{K}_{<i}$ |
|  | dataset | `(sample, score)` | training scores $\mat{Z}$ |
|  | weights | `(sample,)` | dual weights $\gvect{\theta}_i$ |

## The running example: background spectra from a three-factor simulator

:::{note} Running example · 285-channel radiance spectra, 3 hidden factors

No EMIT scene is used on this page. The spectra come from a simulator with EMIT's channel count and radiance unit, so the number of free factors is known in advance: three. The matched filter on the methane pages estimates its background mean and covariance from spectra like these; the question here is how few numbers describe one of them.

| Quantity | Symbol | Role | Value | Unit |
|---|---|---|---|---|
| Spectral channels, 380 to 2 500 nm | $N_{\mathcal{S}_y}$ | size | 285 | — |
| Training pixels | $N$ | size | 2 000 | — |
| Test pixels | $M$ | size | 1 000 | — |
| Scores DRR acts on | $D_z$ | size | 8 | — |
| Albedo scale, uniform | $a$ | hidden factor | 0.15 to 0.6 | — |
| Water-vapour column, uniform | $w$ | hidden factor | 0.3 to 3.0 | — |
| Spectral slope, uniform | $s$ | hidden factor | −0.4 to 0.4 | — |
| Multiplicative noise | — | level | 0.3 % | — |
| Noise RMS, all channels | — | level | 0.0039 | [L] |
| Signal RMS, test pixels | — | level | 1.30 | [L] |

With $\xi_c = (\lambda_c - \bar{\lambda}) / (\lambda_{\max} - \lambda_{\min})$, $L_0$ a smooth solar-like spectrum and $\tau$ five Gaussian water bands (940, 1 130, 1 380, 1 880, 2 450 nm), pixel $n$ and channel $c$ are

$$
y_{n,c} = a_n (1 + s_n \xi_c) L_0(\lambda_c) \exp(-w_n \tau(\lambda_c)) (1 + 0.003 \varepsilon_{n,c})
$$

with $\varepsilon_{n,c} \sim \mathcal{N}(0, 1)$. The factors $a_n, w_n, s_n$ are never shown to the algorithm. Water enters through an exponential, so the spectra lie on a curved three-dimensional surface inside $\mathbb{R}^{285}$.
:::

$n$ indexes pixels, $c$ channels in $\mathcal{S}_y$, and $i$ the scores, $i = 1, \ldots, D_z$. $[L]$ is µW cm⁻² sr⁻¹ nm⁻¹. The shorthand $g_i \equiv g_{\text{reg},i}$ is declared once. $\vect{z}_{<i} = (z_1, \ldots, z_{i-1})^\top$ is the vector of scores before $i$, and $\mat{Z}_{<i}$ holds the same columns for all $N$ training pixels.

| Symbol | Role | Shape | Unit |
|---|---|---|---|
| $\vect{y}_n$ | observation · radiance spectrum of pixel $n$ | $\mathbb{R}^{N_{\mathcal{S}_y}}$ `(band,)` | [L] |
| $\hat{\gvect{\mu}}_y$ | parameter · mean spectrum of the training pixels | $\mathbb{R}^{N_{\mathcal{S}_y}}$ | [L] |
| $\gmat{\Phi}$ | parameter · orthonormal PCA basis, first $D_z$ eigenvectors | $\mathbb{R}^{N_{\mathcal{S}_y} \times D_z}$ | — |
| $\vect{z}$, $\mat{Z}$ | latent · PCA scores of one pixel, of all $N$ training pixels | $\mathbb{R}^{D_z}$, $\mathbb{R}^{N \times D_z}$ | [L] |
| $g_i$ | learned map · regression of $z_i$ on $\vect{z}_{<i}$, $i \ge 2$ | $\mathbb{R}^{i-1} \to \mathbb{R}$ | [L] |
| $k$, $\ell_i$ | RBF kernel with unit variance, and its lengthscale | $\mathbb{R}$, $\mathbb{R}_{>0}$ | — [L] |
| $\sigma_{\varepsilon,i}^2$ | ridge, the noise variance of the regression | $\mathbb{R}_{\ge 0}$ | — |
| $\mat{K}_{<i}$ | kernel matrix on the training inputs $\mat{Z}_{<i}$ | $\mathbb{R}^{N \times N}$ | — |
| $\gvect{\theta}_i$ | parameter · dual weights of $g_i$ | $\mathbb{R}^{N}$ | [L] |
| $\hat{\mu}_i$ | estimate · conditional mean of $z_i$ given $\vect{z}_{<i}$ | $\mathbb{R}$ | [L] |
| $r_i$, $\vect{r}$ | out · DRR feature $i$ (the prediction error), all features; $r_1 = z_1$ | $\mathbb{R}$, $\mathbb{R}^{D_z}$ | [L] |
| $D_r$ | number of features kept | $\mathbb{N}$, $D_r \le D_z$ | — |
| $\hat{\vect{z}}$, $\hat{\vect{y}}$ | estimate · reconstructed scores and spectrum | $\mathbb{R}^{D_z}$, $\mathbb{R}^{N_{\mathcal{S}_y}}$ | [L] |
| $\vect{J}_r$ | Jacobian of $\vect{r}$ with respect to $\vect{z}$ | $\mathbb{R}^{D_z \times D_z}$ | — |

(bg-drr-s1)=
## 1 · PCA decorrelates the scores and nothing more

Principal components analysis (PCA) centres the spectra and rotates them onto the eigenvectors of their covariance. The scores come out uncorrelated and sorted by variance. For the running example the first three scores hold 99.94 % of the variance, so one might hope that three numbers suffice.

:::{note} Running example · PCA

Cumulative variance of the first six scores: 94.84 %, 99.50 %, 99.94 %, 99.989 %, 99.991 %, 99.993 %. Yet cutting PCA at $D_r = 3$ leaves an RMS error of 0.0111 [L] on the test pixels, 2.8 times the noise floor of 0.0039 [L]. The remaining 0.065 % of variance is mostly the curvature of the manifold, and a flat basis needs three more directions to carry it.
:::

**Train · `pca_fit`** · training pixels → $\hat{\gvect{\mu}}_y$, $\gmat{\Phi}$ · once

$$
\hat{\gvect{\mu}}_y = \frac{1}{N} \sum_{n=1}^{N} \vect{y}_n \tag{1}
$$

$$
\hat{\gmat{\Sigma}}_y = \frac{1}{N - 1} \sum_{n=1}^{N} (\vect{y}_n - \hat{\gvect{\mu}}_y)(\vect{y}_n - \hat{\gvect{\mu}}_y)^\top \tag{2}
$$

$$
\hat{\gmat{\Sigma}}_y = \gmat{\Phi}_\text{full} \op{diag}(\gvect{\sigma}^2) \gmat{\Phi}_\text{full}^\top \tag{3}
$$

$$
\gmat{\Phi} = \tag{4}
$$

| Role | Symbol | Name | Shape | Unit | Note |
|---|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\mat{Y}}$ | training spectra | `(sample, band)` | [L] | one row per pixel |
| <span class="gs-role gs-role-par">Parameter</span> | none |  | — |  | $D_z = 8$ is a size, not a fitted quantity |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{\hat{\gmat{\Sigma}}_y}$ | covariance | `(band, band)` | [L]² | eq. 2 |
|  | $\rEst{\gvect{\sigma}^2}$ | variance along each eigenvector | `(band,)` | [L]² | eq. 3, sorted high to low |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\hat{\gvect{\mu}}_y}$ |  | `(band,)` | [L] | eq. 1 |
|  | $\rOut{\gmat{\Phi}}$ | orthonormal, $\gmat{\Phi}^\top \gmat{\Phi} = \mat{I}_{D_z}$ | `(band, score)` | — | eq. 4 |

Fitted once on the training pixels. In practice the SVD of the centred data gives $\gmat{\Phi}$ without forming the 285 × 285 covariance. The first 8 columns reach orthonormality to 2e-15.

**Use · `to_scores`** · box 1 · once per pixel

$$
\vect{z} = \gmat{\Phi}^\top (\vect{y} - \hat{\gvect{\mu}}_y) \tag{1}
$$

| Role | Symbol | Name | Shape | Unit | Note |
|---|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\vect{y}}$ | radiance | `(band,)` | [L] | background pixel |
| <span class="gs-role gs-role-par">Parameter</span> | $\rPar{\hat{\gvect{\mu}}_y}$ |  | `(band,)` | [L] | mean spectrum |
|  | $\rPar{\gmat{\Phi}}$ |  | `(band, score)` | — | basis |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\vect{z}}$ | scores | `(score,)` | [L] | eq. 1; uncorrelated over the training pixels |

Linear, so it has a closed-form inverse $\hat{\vect{y}} = \hat{\gvect{\mu}}_y + \gmat{\Phi} \vect{z}$ on the 8-dimensional subspace.

:::{admonition} Units check · Scores keep the radiance unit
:class: note

| Expression | Check |
|---|---|
| $\vect{z} = \gmat{\Phi}^\top (\vect{y} - \hat{\gvect{\mu}}_y)$ | $1 \cdot [L] = [L]$; $\gmat{\Phi}$ has unit-norm columns and no unit |
| variance of $z_1$ over the test pixels | $[L]^2$ → 52.50 [L]² |
| standard deviation of $z_1$ | ✓ $\sqrt{[L]^2} = [L]$ → 7.25 [L] |
:::

:::{caution} Watch out

Uncorrelated is a statement about second moments. A parabola $z_2 = z_1^2$ has no linear correlation with $z_1$ at all, and $z_1$ predicts $z_2$ perfectly. PCA cannot see that dependence, and neither can a linear regression on the scores, which is why section 2 needs a nonlinear $g_i$.
:::

(bg-drr-s2)=
## 2 · Predict each score from the ones before it

The idea in one sentence: whatever $z_{<i}$ can say about $z_i$ is redundant, so subtract it. Each score $z_i$ is regressed on all higher-variance scores $\vect{z}_{<i}$, and the residual $r_i$ replaces it. The regressions are fitted on the training scores and then frozen. Laparra et al. use kernel ridge regression (KRR) with a squared-exponential kernel, and so does everything below. Principal polynomial analysis (PPA) is the closest relative; it predicts the orthogonal subspace from a single score with a univariate polynomial, whereas DRR uses all earlier scores at once.

::::{admonition} Model · DRR keeps the part of each score that the earlier scores cannot predict
:class: tip

**1 · Joint**

The only random object is the score vector of a pixel. The PCA parameters $\hat{\gvect{\mu}}_y$ and $\gmat{\Phi}$ are fixed and left out of the notation from here on.

$$
p(\vect{z}; \hat{\gvect{\mu}}_y, \gmat{\Phi}) = p(z_1, \ldots, z_{D_z}; \hat{\gvect{\mu}}_y, \gmat{\Phi})
$$

**2 · Factorisation**

The chain rule of probability, in the order of decreasing variance. It is exact and needs no assumption:

$$
p(\vect{z}) = p(z_1) \prod_{i=2}^{D_z} p(z_i \mid \vect{z}_{<i})
$$

**3 · Objective**

Each factor has a mean. The best predictor of $z_i$ from $\vect{z}_{<i}$ in squared error is that conditional mean, and the feature is what is left over:

$$
g_i^\star = \mathrm{argmin}_{g} \ \mathbb{E}_{p(\vect{z})}\left[ \left( z_i - g(\vect{z}_{<i}) \right)^2 \right]
$$

$$
g_i^\star(\vect{z}_{<i}) = \mathbb{E}_{p(z_i \mid \vect{z}_{<i})}[z_i]
$$

$$
r_i = z_i - g_i^\star(\vect{z}_{<i})
$$

The scores are centred, so $g = 0$ is one of the candidates and $\mathbb{E}[r_i^2] \le \mathbb{V}[z_i]$ holds for every $i$. Nothing here is Gaussian or kernelised yet.

**4 · Assumptions**

:::{prf:assumption} A1 · Ordered scores
:label: bg-drr-a1

The scores are sorted by decreasing variance, so each $z_i$ is predicted from the dominant ones. (If $z_i$ carries a factor the earlier scores do not determine, $g_i$ is close to zero and $r_i \approx z_i$. That costs nothing, but it gains nothing either.)
:::

:::{prf:assumption} A2 · Smooth conditional mean
:label: bg-drr-a2

$g_i$ lies in the function space of an RBF kernel with unit variance:

$$
k(\vect{a}, \vect{b}; \ell_i) = \exp\left( -\frac{\Vert \vect{a} - \vect{b} \Vert_2^2}{2 \ell_i^2} \right)
$$

*Breaks at folds or jumps of the manifold; a smaller $\ell_i$ and more training pixels follow them at the price of overfitting.*
:::

:::{prf:assumption} A3 · Gaussian prediction error, constant variance
:label: bg-drr-a3

$$
z_i = g_i(\vect{z}_{<i}) + \varepsilon_i
$$

$$
\varepsilon_i \sim \mathcal{N}(0, \sigma_{\varepsilon,i}^2)
$$

*Breaks when the scatter of $z_i$ depends on $\vect{z}_{<i}$; a weighted loss fixes it.*
:::

:::{prf:assumption} A4 · Dropped features are zero
:label: bg-drr-a4

For $i > D_r$ the feature $r_i$ is replaced by its conditional mean, which is zero.

$$
\mathbb{E}[r_i \mid \vect{z}_{<i}] = 0
$$

*The first dropped score is then off by exactly its $r_i$. Later ones also inherit the error of their inputs through $g_i$, see section 4.*
:::

**5 · Result** *(uses [A2](#bg-drr-a2), [A3](#bg-drr-a3))*

Under A2 and A3 the mean of the conditional is the kernel ridge solution. The dual weights come from one linear solve per score, with the kernel matrix on the training inputs:

$$
\mat{K}_{<i} = k(\mat{Z}_{<i}, \mat{Z}_{<i}; \ell_i)
$$

$$
\gvect{\theta}_i = (\mat{K}_{<i} + \sigma_{\varepsilon,i}^2 \mat{I}_N)^{-1} [\mat{Z}]_{:,i}
$$

Prediction is a weighted sum of kernel evaluations against the $N$ stored training scores, and the feature follows:

$$
g_i(\vect{z}_{<i}) = k(\vect{z}_{<i}, \mat{Z}_{<i}; \ell_i) \gvect{\theta}_i
$$

$$
r_i = z_i - g_i(\vect{z}_{<i})
$$

**Where**

| Symbol | Meaning | Space | Unit |
|---|---|---|---|
| $\mat{Z}_{<i}$ | training scores before $i$, the regression inputs | $\mathbb{R}^{N \times (i-1)}$ | [L] |
| $[\mat{Z}]_{:,i}$ | training scores of component $i$, the regression targets | $\mathbb{R}^{N}$ | [L] |
| $k(\cdot, \cdot; \ell_i)$ | RBF kernel between rows; with a matrix argument it returns the kernel matrix | $\mathbb{R}$ | — |
| $\ell_i$ | lengthscale, tuned on held-out pixels | $\mathbb{R}_{>0}$ | [L] |
| $\sigma_{\varepsilon,i}^2$ | ridge; the kernel variance is 1, so it is a pure number | $\mathbb{R}_{\ge 0}$ | — |
| $\gvect{\theta}_i$ | dual weights, one per training pixel | $\mathbb{R}^{N}$ | [L] |
| $\mat{I}_N$ | identity | $\mathbb{R}^{N \times N}$ | — |
::::

**Train · `drr_fit`** · training scores → $\gvect{\theta}_i$ for $i = 2, \ldots, D_z$ · once

$$
\mat{K}_{<i} = k(\mat{Z}_{<i}, \mat{Z}_{<i}; \ell_i) \tag{1}
$$

$$
\gvect{\theta}_i = (\mat{K}_{<i} + \sigma_{\varepsilon,i}^2 \mat{I}_N)^{-1} [\mat{Z}]_{:,i} \tag{2}
$$

| Role | Symbol | Name | Shape | Unit | Note |
|---|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\mat{Z}}$ | training scores | `(sample, score)` | [L] | from `to_scores` on the training pixels |
| <span class="gs-role gs-role-par">Parameter</span> | $\rPar{\ell_i}$ | lengthscale | `(score,)` | [L] | grid of 0.25, 0.5, 1, 2, 4 times the median pairwise distance of the inputs |
|  | $\rPar{\sigma_{\varepsilon,i}^2}$ | ridge | `(score,)` | — | grid of 1e−6, 1e−4, 1e−2, 1e−1, 1; held-out error on 20 % of the training pixels |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{\mat{K}_{<i}}$ | kernel matrix | `(sample, sample)` | — | eq. 1 |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\gvect{\theta}_i}$ | dual weights | `(sample,)` | [L] | eq. 2, for $i = 2, \ldots, D_z$; $z_1$ has no regression |
|  | $\rOut{\mat{Z}_{<i}}$, $\rOut{\ell_i}$ | kept with them | `(sample, i−1)` | [L] | the model is the training data plus the weights |

Seven solves of an $N \times N$ system ($N = 2000$). A Cholesky factorisation per score is enough; the matrix is symmetric positive definite for any ridge above zero.

### Two cases: a linear regression gives PCA back

In the general statement, $r_i = z_i - \mathbb{E}[z_i \mid \vect{z}_{<i}]$. What the conditional mean looks like decides what DRR does.

::::{tab-set}

:::{tab-item} Linear instance

$$
g_i(\vect{z}_{<i}) = \vect{b}_i^\top \vect{z}_{<i}
$$

The PCA scores are uncorrelated, so least squares returns $\vect{b}_i = \vect{0}$ and $r = z$. Checked on the running example: the largest linear prediction over the training pixels is below 2e-14 [L] for every $i$. Linear DRR is PCA.
:::

:::{tab-item} Kernel instance

$$
g_i(\vect{z}_{<i}) = k(\vect{z}_{<i}, \mat{Z}_{<i}; \ell_i) \gvect{\theta}_i
$$

Any smooth dependence of $z_i$ on the earlier scores is removed, including the second-order ones PCA cannot see. With a flexible enough $g_i$, DRR does at least as well as PCA on the training set.
:::
::::

### What the regressions bought on the running example

Each score of the 1 000 test pixels has a variance before regression ($z_i$) and after it ($r_i$). The table also lists the tuned hyperparameters.

| $i$ | $\mathbb{V}[z_i]$ [L]² | $\mathbb{V}[r_i]$ [L]² | reduction % | $\ell_i$ [L] | ridge |
|---|---|---|---|---|---|
| 1 | 52.5 | 52.5 | 0.00 | — | — |
| 2 | 2.53 | 2.53 | 0.12 | 29.5 | 1 |
| 3 | 0.259 | 0.224 | 13.79 | 7.54 | 1e-06 |
| 4 | 0.0285 | 7.13×10⁻⁶ | 99.98 | 7.6 | 1e-06 |
| 5 | 1.23×10⁻³ | 3.93×10⁻⁶ | 99.68 | 7.04 | 1e-06 |
| 6 | 7.80×10⁻⁴ | 1.75×10⁻⁶ | 99.78 | 7.75 | 1e-06 |
| 7 | 5.92×10⁻⁵ | 5.93×10⁻⁵ | -0.10 | 29.7 | 1 |
| 8 | 5.99×10⁻⁵ | 6.07×10⁻⁵ | -1.40 | 3.7 | 1 |

:::{figure} ../images/bg-drr/fig-1.svg
:label: bg-drr-fig-1
:alt: Variance of PCA scores and DRR features per component

Variance of the PCA score $z_i$ (grey) and of the DRR feature $r_i$ (teal) on the test pixels, log axis. The label is the change from $z_i$ to $r_i$; a minus sign means the regression removed variance.
:::

Scores 4, 5 and 6 are almost entirely predicted by the first three, with variance cut by more than 99.6 %. Scores 2 and 3 are the free coordinates of the manifold: knowing $z_1$ says nothing about $z_2$ (0.1 % reduction) and $z_1, z_2$ say little about $z_3$ (13.8 %). That matches the simulator, which has three hidden factors, and it is the reason the first three DRR features will turn out to be enough. Scores 7 and 8 sit at the noise level, where the regressions find nothing and the test variance even rises by 0.1 % and 1.4 %. The validation picked the stiffest setting of the grid for $i = 2, 7, 8$ (ridge 1), so $g_i$ is almost a constant there.

:::{figure} ../images/bg-drr/fig-2.svg
:label: bg-drr-fig-2
:alt: Predicted against actual score for components 2 and 4

Predicted against actual score for 250 test pixels, with the identity line dashed. Left: $z_1$ says little about $z_2$. Right: $z_1, z_2, z_3$ pin down $z_4$.
:::

:::{note} Running example · regression

Predicted against actual score on 250 test pixels. For $i = 2$ the prediction error is 1.595 [L], about the same as the standard deviation of $z_2$ itself (1.591 [L]). For $i = 4$ it is 0.0027 [L] against a standard deviation of 0.169 [L], a factor of 63.
:::

:::{caution} Watch out

The inputs of $g_i$ are the PCA scores $\vect{z}_{<i}$, not the earlier features $\vect{r}_{<i}$. That is what lets all seven regressions run at once in the forward direction. The ridge grid also has an edge: for $i = 3, \ldots, 6$ the validation chose 1e−6, the lowest value offered, so a still lower ridge might fit slightly better.
:::

(bg-drr-s3)=
## 3 · The forward transform and its unit Jacobian

With the $\gvect{\theta}_i$ in hand, the forward pass for a new pixel is one PCA projection and then one residual per score. Every $g_i$ reads the same score vector $\vect{z}$, so the seven residuals do not depend on each other.

**Use · `drr_forward`** · box 2 · once per pixel, parallel over $i$

$$
\hat{\mu}_i = k(\vect{z}_{<i}, \mat{Z}_{<i}; \ell_i) \gvect{\theta}_i \tag{1}
$$

$$
r_1 = z_1 \tag{2}
$$

$$
r_i = z_i - \hat{\mu}_i \tag{3}
$$

| Role | Symbol | Name | Shape | Unit | Note |
|---|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\vect{z}}$ | scores | `(score,)` | [L] | from `to_scores` |
| <span class="gs-role gs-role-par">Parameter</span> | $\rPar{\gvect{\theta}_i}$ | dual weights | `(sample,)` | [L] | $i = 2, \ldots, D_z$ |
|  | $\rPar{\mat{Z}}$ | training scores | `(sample, score)` | [L] | every prediction compares $\vect{z}_{<i}$ with all $N$ rows |
|  | $\rPar{\ell_i}$ | lengthscale | `(score,)` | [L] |  |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{\hat{\mu}_i}$ | predicted mean of $z_i$ | `(score,)` | [L] | eq. 1 |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\vect{r}}$ | DRR features | `(score,)` | [L] | eq. 2 and 3 |

Cost per pixel: for each $i$, $N$ kernel evaluations on $i - 1$ inputs, so $\mathcal{O}(N D_z^2)$ in total. PCA costs a matrix–vector product.

### Why the volume is preserved

Row $i$ of the map is $z_i$ minus a function of $\vect{z}_{<i}$ only. The Jacobian is therefore the identity plus a strictly lower triangle of regression derivatives:

$$
\vect{J}_r = \frac{\partial \vect{r}}{\partial \vect{z}} = \begin{bmatrix} 1 & 0 & 0 & \ldots \\ -\partial_{z_1} g_2 & 1 & 0 & \ldots \\ -\partial_{z_1} g_3 & -\partial_{z_2} g_3 & 1 & \ldots \\ \vdots & \vdots & \vdots & \ddots \end{bmatrix}
$$

The determinant of a triangular matrix is the product of its diagonal, which is 1 for every choice of $g_i$. The step from pixels to scores is a rotation onto the orthonormal basis $\gmat{\Phi}$, which preserves volume within the retained subspace, so the whole map does. Two consequences: the representation neither squeezes nor stretches the data density on average, and the map is invertible by solving one triangular system, one score at a time.

:::{note} Running example · forward

The first test pixel has scores $z_3 = -0.4435$ [L] and $z_4 = -0.0188$ [L]. The regression predicts $\hat{\mu}_3 = -0.0259$ [L] from $(z_1, z_2)$, so $r_3 = -0.4175$ [L]: little is removed. For $i = 4$ it predicts $\hat{\mu}_4 = -0.0147$ [L] from $(z_1, z_2, z_3)$, so $r_4 = -0.0041$ [L], about a fifth of $\vert z_4 \vert$. The Jacobian determinant is 1.0000000000 at five test pixels (finite differences in NumPy) and exactly 1.0 by automatic differentiation in JAX; the Jacobian is lower triangular.
:::

:::{admonition} Units check · Features keep the radiance unit
:class: note

| Expression | Check |
|---|---|
| $k(\vect{z}_{<i}, \mat{Z}_{<i}; \ell_i)$ | $\exp(-[L]^2 / (2 [L]^2)) = 1$, a pure number because $\ell_i$ is in [L] |
| $\gvect{\theta}_i = (\mat{K}_{<i} + \sigma_{\varepsilon,i}^2 \mat{I}_N)^{-1} [\mat{Z}]_{:,i}$ | $1^{-1} \cdot [L] = [L]$ |
| $\hat{\mu}_i = k(\cdot) \gvect{\theta}_i$ | $1 \cdot [L] = [L]$ → $-0.0147$ [L] for $i = 4$ |
| $r_i = z_i - \hat{\mu}_i$ | $[L] - [L] = [L]$ → $-0.0188 - (-0.0147) = -0.0041$ [L] |
| $\det \vect{J}_r$ | ✓ $[L] / [L]$ on the diagonal, no unit → 1 |
:::

```{code-block} python
# Shapes: N training pixels; D = 8 scores; pix = pixels to transform
# Units:  [L] = µW cm⁻² sr⁻¹ nm⁻¹;  z, θ_i, r carry [L];  ℓ_i carries [L];  ridge is 1

# user
def fit_kernel_ridge(
    inputs: Float[Array, "sample inp"],             # [L]
    target: Float[Array, "sample"],                 # [L]
    *, lengthscale: float, ridge: float,
) -> KernelRidge:
    # K = k(Z_<i, Z_<i; ℓ_i)
    kernel_matrix = rbf_kernel(inputs, inputs, lengthscale)   # (N, i−1) → (N, N)       —
    identity = jnp.eye(inputs.shape[0], dtype=inputs.dtype)
    # K + σ_ε² I
    loaded = kernel_matrix + ridge * identity                 # → (N, N)              —
    operator = lx.MatrixLinearOperator(loaded, lx.positive_semidefinite_tag)
    # θ_i = (K + σ_ε² I)⁻¹ z_i
    solution = lx.linear_solve(operator, target, solver=lx.Cholesky())  # → (N,)   [L]
    return KernelRidge(inputs, solution.value, lengthscale)

# user
def forward(self, scores: Float[Array, "pix score"]) -> Float[Array, "pix score"]:
    features = scores
    for position, regressor in enumerate(self.regressors):
        index = position + 1
        # μ̂_i = k(z_<i, Z_<i; ℓ_i) θ_i
        prediction = regressor(scores[:, :index])             # (pix, i−1) → (pix,)   [L]
        # r_i = z_i − μ̂_i
        residual = scores[:, index] - prediction              # → (pix,)             [L]
        features = features.at[:, index].set(residual)        # → (pix, D)          [L]
    return features
```

The sketch is the tested module with shape and unit comments added. It runs under JAX in float64 and reproduces the NumPy numbers of this page to 1e−9.

(bg-drr-s4)=
## 4 · Truncate, then invert one score at a time

Compression keeps the first $D_r$ features and discards the rest. PCA reconstructs from the kept scores and sets the others to zero. DRR sets the dropped *features* to zero instead, which is a different statement: a dropped score is not zero, it is whatever the regressions predict from the scores rebuilt so far. Let $\vect{m}$ be the mask with $m_i = 1$ for $i \le D_r$ and $m_i = 0$ otherwise. The inverse then runs down the chain.

**Use · `drr_inverse`** · box 3 · once per pixel, sequential over $i$

$$
\tilde{\vect{r}} = \vect{m} \odot \vect{r} \tag{1}
$$

$$
\hat{z}_1 = \tilde{r}_1 \tag{2}
$$

$$
\hat{\mu}_i = k(\hat{\vect{z}}_{<i}, \mat{Z}_{<i}; \ell_i) \gvect{\theta}_i \tag{3}
$$

$$
\hat{z}_i = \hat{\mu}_i + \tilde{r}_i \tag{4}
$$

| Role | Symbol | Name | Shape | Unit | Note |
|---|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\vect{r}}$ | DRR features | `(score,)` | [L] | from `drr_forward`; only the first $D_r$ are used |
|  | $\rIn{\vect{m}}$ | keep mask | `(score,)` | — | $m_i = 1$ for $i \le D_r$, else 0; the one choice the user makes |
| <span class="gs-role gs-role-par">Parameter</span> | $\rPar{\gvect{\theta}_i}$, $\rPar{\mat{Z}_{<i}}$, $\rPar{\ell_i}$ |  | `(sample,)` | [L] | the same stored regressors as the forward pass |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{\hat{\mu}_i}$ | predicted mean of $\hat{z}_i$ | `(score,)` | [L] | eq. 2, computed from the scores rebuilt so far |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\hat{\vect{z}}}$ | reconstructed scores | `(score,)` | [L] | eq. 2 to 4 for $i = 2, \ldots, D_z$; then $\hat{\vect{y}} = \hat{\gvect{\mu}}_y + \gmat{\Phi} \hat{\vect{z}}$ |

Eq. 3 needs $\hat{\vect{z}}_{<i}$, which needs the previous pass of eq. 4, so the loop cannot be parallelised over $i$. With $\tilde{r}_i = 0$ the step reduces to $\hat{z}_i = \hat{\mu}_i$.

```{code-block} text
  y    (pix, band)    [L]   radiance
        │  z = Φᵀ (y − μ̂_y)
        ▼
  z    (pix, score)   [L]   PCA scores
        │  r_i = z_i − g_i(z_<i)                 parallel over i
        ▼
  r    (pix, score)   [L]   DRR features
        │  r̃ = m ⊙ r                            keep D_r, zero the rest
        ▼
  r̃    (pix, score)   [L]
        │  ẑ_i = g_i(ẑ_<i) + r̃_i                sequential over i
        ▼
  ẑ    (pix, score)   [L]   reconstructed scores
        │  ŷ = μ̂_y + Φ ẑ
        ▼
  ŷ    (pix, band)    [L]   reconstructed radiance
```

```{code-block} python
# Shapes: pix pixels; D = 8 scores; keep = D_r features kept
# Units:  [L] = µW cm⁻² sr⁻¹ nm⁻¹;  features, scores and radiance carry [L]

# user
def inverse(
    self,
    features: Float[Array, "pix score"],            # [L]
    *, keep: int,
) -> Float[Array, "pix score"]:                     # [L]
    scores = jnp.zeros_like(features)
    # ẑ_1 = r_1
    scores = scores.at[:, 0].set(features[:, 0])              # → (pix, D)          [L]
    for position, regressor in enumerate(self.regressors):
        index = position + 1
        # μ̂_i = k(ẑ_<i, Z_<i; ℓ_i) θ_i, needs the scores rebuilt so far
        prediction = regressor(scores[:, :index])             # (pix, i−1) → (pix,)   [L]
        # r̃_i = r_i for i ≤ D_r, else 0
        residual = features[:, index] if index < keep else 0.0   # → (pix,)      [L]
        # ẑ_i = μ̂_i + r̃_i
        scores = scores.at[:, index].set(prediction + residual)   # → (pix, D)       [L]
    return scores

# user
def decode(self, scores: Float[Array, "pix score"]) -> Float[Array, "pix band"]:
    # ŷ = μ̂_y + Φ ẑ
    projected = einx.dot("pix score, band score -> pix band", scores, self.basis)  # → (pix, C)  [L]
    return einx.add("pix band, band -> pix band", projected, self.mean)             # → (pix, C)  [L]
```

:::{note} Running example · inverse

Take the first test pixel, scores $\vect{z} = (3.538,\ 1.5295,\ -0.4435,\ -0.0188,\ \ldots)$ [L], and keep $D_r = 2$. Features 1 and 2 are kept: $\hat{z}_1 = 3.538$ [L] and $\hat{z}_2 = \hat{\mu}_2 + r_2 = -0.0298 + 1.5593 = 1.5295$ [L], which is $z_2$ exactly. For $i = 3$ the feature $r_3 = -0.4175$ [L] is dropped, so $\hat{z}_3 = \hat{\mu}_3 = -0.0259$ [L] where PCA would put 0 and the truth is $-0.4435$ [L]. For $i = 4$ the regression reads the wrong input $\hat{z}_3$ and returns $\hat{z}_4 = -0.0366$ [L], against $-0.0188$ [L] true. Across the 285 channels the pixel RMSE is 0.0250 [L] for DRR and 0.0265 [L] for PCA.
:::

:::{admonition} Units check · The reconstruction returns to radiance
:class: note

| Expression | Check |
|---|---|
| $\tilde{\vect{r}} = \vect{m} \odot \vect{r}$ | $1 \cdot [L] = [L]$, the mask is a pure number |
| $\hat{z}_i = \hat{\mu}_i + \tilde{r}_i$ | $[L] + [L] = [L]$ → $-0.0259 + 0 = -0.0259$ [L] for $i = 3$ |
| $\hat{\vect{y}} = \hat{\gvect{\mu}}_y + \gmat{\Phi} \hat{\vect{z}}$ | $[L] + 1 \cdot [L] = [L]$; $\gmat{\Phi}$ is orthonormal and has no unit |
| noise floor against signal RMS | $0.0039\ [L] / 1.30\ [L] = 0.0030$ → 0.30 % |
| error budget | ✓ every row in [L], so the table in section 5 is read directly |
:::

:::{caution} Watch out

Dropping $r_i$ does not make the error in $\hat{z}_i$ equal to $r_i$, except for the first dropped score. Every later $g_i$ is evaluated at the reconstructed inputs, so a wrong $\hat{z}_3$ feeds a wrong $\hat{z}_4$ through $g_4$. In the example, $r_4$ is only $-0.0041$ [L], yet the error in $\hat{z}_4$ is $-0.0178$ [L]. The chain is safe only when the kept features already contain the free coordinates of the manifold, which is the situation at $D_r = 3$ in section 5.
:::

(bg-drr-s5)=
## 5 · Results and where DRR stops helping

The test is the one compression is for: keep $D_r$ numbers per pixel, rebuild 285 channels, and measure the RMS radiance error over all test pixels and channels. The simulator adds 0.3 % multiplicative noise, so the error cannot fall below the noise floor of 0.0039 [L], and the table reads against that.

| $D_r$ | PCA RMSE [L] | DRR RMSE [L] | change % | PCA / noise | DRR / noise |
|---|---|---|---|---|---|
| 1 | 0.09988 | 0.10012 | +0.2 | 25.60 | 25.66 |
| 2 | 0.03213 | 0.02846 | −11.4 | 8.23 | 7.29 |
| 3 | 0.01105 | 0.00389 | −64.8 | 2.83 | 1.00 |
| 4 | 0.00470 | 0.00389 | −17.4 | 1.21 | 1.00 |
| 5 | 0.00422 | 0.00388 | −8.0 | 1.08 | 1.00 |
| 6 | 0.00388 | 0.00388 | 0.0 | 0.99 | 0.99 |

Noise floor 0.00390 [L]; signal RMS 1.301 [L]; 1 000 test pixels, 285 channels.

:::{figure} ../images/bg-drr/fig-3.svg
:label: bg-drr-fig-3
:alt: Reconstruction RMSE against number of features kept, PCA and DRR

RMS radiance error on the 1 000 test pixels against the number of features kept. DRR reaches the noise floor at $D_r = 3$; PCA at $D_r = 6$.
:::

At $D_r = 1$ the two methods are the same, DRR being 0.2 % worse: $g_2$ finds nothing in $z_1$. At $D_r = 2$ DRR is 11 % better. At $D_r = 3$ it is 65 % better, 0.00389 [L] against 0.01105 [L], and it is at the noise floor from there on. PCA needs six components to reach the same place. The jump at three is the story of section 2: the first three features are the free coordinates of a manifold generated by three factors, and the chain predicts the rest from them. In the running example, three DRR numbers per pixel are worth six PCA numbers.

:::{note} Running example · round trip

PCA and DRR share $\hat{\gvect{\mu}}_y$ and $\gmat{\Phi}$ with $D_z = 8$, trained on $N = 2000$ pixels and scored on $M = 1000$. With all eight features kept, the inverse returns the scores to within 3.7e−9 [L].
:::

### What it costs

The price of the chain is paid at test time. Every score needs the kernel against all $N$ stored training pixels, in the forward direction and again in the inverse. Laparra et al. report the following on two hyperspectral sets, in Matlab on one 3.3 GHz core without parallelisation:

| Data set | Method | Train | Test |
|---|---|---|---|
| Landsat | PCA | 0.05 s | 0.007 s |
|  | PPA | 0.6 s | 0.16 s |
|  | NLPCA | 7 944 s | 0.05 s |
|  | DRR | 1 920 s | 35 s |
| IASI | PCA | 0.13 s | 0.01 s |
|  | PPA | 16 s | 0.3 s |
|  | NLPCA | 65 389 s | 1.3 s |
|  | DRR | 14 424 s | 1 112 s |

Landsat has $N = 3200$ pixels with 36 bands, IASI $N = 10000$ with 110. DRR trains four to five times faster than the autoencoder, but its test time is 200 to 100 000 times that of PCA and PPA, and it is the slowest test of the four methods on both sets. On my 1000 test pixels the NumPy forward pass takes 0.07 s, with $N = 2000$ and eight scores; the paper's numbers are the guide for larger $N$.

### Where it sits among the alternatives

PCA is the cheap linear baseline. Principal polynomial analysis fits one univariate polynomial per component, so it bends the axes but sees one score at a time. A nonlinear PCA autoencoder is the most flexible, it is slow to train, and its decoder is not the exact inverse of its encoder. DRR keeps PCA's first step, adds the multivariate conditional mean in the chain, and gets an exact inverse and a unit Jacobian for free. The paper reports a gain over PCA of up to 25 % in mean absolute error on Landsat for few features, and on IASI retrievals that 20 % of the DRR features match the accuracy of PCA with all components. Those are the cases the authors show; the warning below is why the 65 % here is a best case too.

:::{caution} Watch out

The running example is built for DRR. It has exactly three hidden factors, and the leading three PCA scores determine the manifold as a graph, so $z_{4:6}$ are functions of $z_{1:3}$. If a factor is not a smooth function of the leading scores, or the manifold folds over the first axes, $g_i$ returns roughly the mean and DRR gives PCA back. The same happens to scores 7 and 8 here, where the variance reduction is slightly negative (−0.1 % and −1.4 %). The data are simulated, not EMIT scenes. Test cost grows linearly with $N$, so a million-pixel scene needs sparse or low-rank kernels, or a smaller set of stored training pixels. And all seven regressions picked a ridge on the edge of the grid (1 for $i = 2, 7, 8$; 1e−6 for $i = 3, \ldots, 6$), so the grid should be widened before trusting the fine detail.
:::

---

**Sources.** Laparra, Malo, Camps-Valls (2015), "Dimensionality reduction via regression in hyperspectral imagery", *IEEE J. Sel. Topics Signal Process.* 9(6), [doi:10.1109/JSTSP.2015.2417833](https://doi.org/10.1109/JSTSP.2015.2417833); [author copy](https://www.uv.es/lapeva/papers/2015_JSTSP.pdf); [DRR project page](http://isp.uv.es/drr.html) (code and data). Timings and the 25 % / 20 % claims are quoted from the paper; every other number is from the simulation in `drr_check.py` and the JAX sketch above. Page layout follows the GeoStack explainer kit; maths per `eman-style-math`, code per `code-sketch` and `python-style`.

:::{admonition} Sources and status
:class: dropdown

From the artifact "Dimensionality Reduction via Regression", an explainer of the Manifold Learning series, converted on 8 December 2026.

Every section of the page is here, in its order. Changed in conversion: the operator boxes became signature tables with the site's role colours, and the numbers inside each box are the box's own; the maths, rendered in the browser by MathJax, is MyST maths, without the sizing macros that break on a phone; the static figures are SVG files with the source's colours, light and dark.

Not linked, because their pages are not on this site: nothing.
:::
