---
title: 'Porting manifold_learning'
subtitle: "GeoStack · design · GeoML · manipy and kernellib"
short_title: "Porting manifold_learning"
description: "The 2016–2017 repo has less unported code of its own than it looks. Its core methods (eigenmaps, LPP, Schrödinger eigenmaps, manifold alignment) are already rebuilt in kernellib and manipy. The real candidates sit at the edges. They are Cahill's superpixel and partial-label work on hyperspectral imagery, and the linear graph embedding family that the bundled toolboxes only reference."
label: design-manifold-port
date: "2026-12-08"
keywords: [manifold learning, manipy, kernellib, Schrödinger eigenmaps, hyperspectral, Indian Pines, linear graph embedding]
numbering:
  equation: false
---

+++ {"part": "abstract"}

The 2016–2017 repo has less unported code of its own than it looks. Its core methods (eigenmaps, LPP, Schrödinger eigenmaps, manifold alignment) are already rebuilt in kernellib and manipy. The real candidates sit at the edges. They are Cahill's superpixel and partial-label work on hyperspectral imagery, and the linear graph embedding family that the bundled toolboxes only reference. The survey compares jejjohnson/manifold_learning at `a5dc761` with kernellib v0.0.22 and manipy v0.1.0. On 8 December 2026 none of the candidates had landed: kernellib's `label_potential` and `spatial_spectral_graph` still take the arguments the survey describes, and manipy has no superpixel, linear graph embedding or two-domain toy code. Bare issue numbers (#24 to #30) are manipy's.

+++

(design-manifold-port-s-verdict)=
## Verdict

| Verdict | Candidates | What |
|---|---|---|
| **Port now** | 5 | Hyperspectral pipeline gaps and the linear graph embedding family. Small to medium, high value for the Indian Pines work. |
| **Port later** | 5 | Spectral clustering, k-means landmarks, intrinsic dimension, classifier comparison tests, fused-feature graphs. |
| **Leave behind** | 9 | Groups of methods that are superseded, out of scope, or need tooling JAX does not have (SDP solvers). |

Everything here is a reimplementation from the papers. DRToolBox is non-commercial, `sammon.m` is GPL and the DengCai files carry no licence, so none of their code can be copied. Cahill's toolboxes are BSD and serve as numerical references.

(design-manifold-port-s-map)=
## What is in the repo

Last commit 30 Dec 2017. About two thirds of the code (33k of 49k lines) is vendored third-party toolboxes under `src/matlab/external_toolboxes/`. The author's own code is the MATLAB `main_functions/` and a partial Python port that does not import cleanly today.

```{code-block} text
manifold_learning/
│
├─ src/matlab/main_functions/        ← the author's reference implementations
│   ├─ manifold_learning/            LE · LPP · SE · SEP (5 potential types)
│   ├─ helper_functions/             Adjacency · GraphEmbedding · LinearGraphEmbedding
│   │                                SpatialSpectralPotential · PartialLabelsPotential
│   ├─ manifold_alignment/           Wang · SSMA · SEMA
│   └─ utility_functions/            splits · metrics · SVM · image ↔ array
│
├─ src/matlab/experiments/           Indian Pines · Pavia · VCU multi-altitude sweeps
│
├─ src/python/                       partial port: le · lpp · se · ssma · kNN · eigensolvers
│                                      (broken imports; never ran end to end)
│
└─ src/matlab/external_toolboxes/    third-party, read as a menu
    ├─ SSSE · SSSEPL · SLICSSSE      Cahill, BSD-3   ← main candidates
    ├─ DengCai                      LGE + LPP only, no licence
    ├─ DRToolBox                    van der Maaten, 34 methods, non-commercial
    ├─ SpectralClustering           Bürk, BSD
    ├─ improved_Nystrom             K. Zhang, BSD, k-means landmarks
    ├─ EigenValueSolvers            JDQR · rsvd · AMG
    ├─ KEMA                         only ppc.m + assessment.m: no KEMA solver
    └─ knn_functions · knnJIT · …   kNN backends
```

(design-manifold-port-s-cover)=
## Already covered by the new stack

These need nothing more. They are listed so the candidate list below can be read as the remainder.

| Old repo | Now | Where |
|---|---|---|
| Laplacian eigenmaps, LPP (MATLAB, Python, DengCai, DRToolBox) | `LaplacianEigenmaps`, `LocalityPreservingProjections` | kernellib |
| Schrödinger eigenmaps and projections, the `'ss'` / `'pl'` / `'sspl'` potentials, trace-ratio scaling | `SchrodingerEigenmaps`, `SchrodingerEigenmapProjections`, `spatial_spectral_graph`, `label_potential`, `combine_potentials` | kernellib |
| Kernel PCA (DRToolBox, improved Nyström) | `KernelPCA`, `NystromFeatures` | kernellib |
| Wang, SSMA, SEMA manifold alignment | `ManifoldAlignment` | manipy |
| Isomap, landmark Isomap, LLE, HLLE, LTSA, diffusion maps (DRToolBox) | `Isomap`, `LocallyLinearEmbedding`, `DiffusionMaps`, `NystromExtension` | manipy |
| Stratified splits, OA / AA / κ / Var(κ), Indian Pines · Pavia · Salinas loaders, swiss roll · severed sphere | `manipy.hsi`, `manipy.metrics`, `manipy.datasets` | manipy |
| Heat / cosine weights, max / min (mutual) symmetrisation, ε-ball graphs, normalised Laplacian, degree vs identity constraint | `knn_graph`, `radius_graph`, `graph_laplacian` | kernellib |
| t-SNE · KEMA | Specced, on demand | manipy #29 · #28 |

(design-manifold-port-s-now)=
## Port now

Ordered by value to the Indian Pines workflow. The running example is the 145 × 145 × 200 Indian Pines cube, with N = 21 025 pixels and 16 classes.

(design-manifold-port-a1)=
### A1 · Superpixel spatial-spectral embeddings

**Target** manipy.hsi · **Effort** M · **Source** `SLICSSSE/`, Zhang, Chew, Xu & Cahill (SPIE 2015)

The pixel-level Schrödinger eigenmap solves an N × N problem. SLIC first groups pixels into M compact superpixels Ω₁ … Ω_M, each spectrally homogeneous. The graph problem then runs on M nodes, and the embedding is lifted back to pixels. On Indian Pines with an 8-pixel region size, M ≈ 330, so the eigenproblem shrinks by a factor of about 64.

$$
\bar{x}_s = \frac{1}{|\Omega_s|}\sum_{p \in \Omega_s} x_p,   \bar{p}_s = \frac{1}{|\Omega_s|}\sum_{p \in \Omega_s} \mathrm{pos}(p),   (L + \alpha \frac{\operatorname{tr} L}{\operatorname{tr} V} V)  y = \lambda D  y
$$

Here $x_p \in \mathbb{R}^{200}$ is the spectrum of pixel $p$ and $\mathrm{pos}(p)$ its (row, col). $\bar{x}_s$ and $\bar{p}_s$ are the superpixel's mean spectrum and centroid. $L = D - W$ is the Laplacian of the spectral k-NN graph on the $\bar{x}_s$. $V$ is the spatial-spectral potential over the 4 nearest centroids. $\alpha$ is the trade-off; Cahill used 0.1 at superpixel level, against 17.78 at pixel level.

- Segment means are one `jax.ops.segment_sum` each. Graph, potential and solver are existing kernellib calls, run dense at M ≈ 330.
- **Lift-back:** Cahill uses MATLAB's natural-neighbour `scatteredInterpolant` through adjacent centroids. Replace it with Gaussian weights over neighbouring centroids, $y_p = \sum_s w_{ps} y_s / \sum_s w_{ps}$. That is vectorised and differentiable.
- **SLIC itself** is not in the folder; it came from VLFeat. Start with `skimage.segmentation.slic` behind a new `manipy[hsi]` extra. A JAX SLIC, which is localised k-means on $[x, \frac{m}{S} \mathrm{pos}]$, can follow.

**Why.** This is the biggest gain in the repo. It makes full-scene Pavia (207 400 pixels) practical without ARPACK, and it is a natural section for the Indian Pines notebook (#25).

(design-manifold-port-a2)=
### A2 · Partial-label potential: constraint conditioning and class subsets

**Target** kernellib `label_potential` (or manipy.hsi wrapper) · **Effort** S · **Source** `PartialLabelsPotential.m`, `SSSEPL/`, Chew & Cahill (ICCV 2015)

kernellib's `label_potential` already builds the must-link Laplacian $V = U^\top U$. Each row of $U$ is $e_i - e_j$ for a pair of labelled pixels in the same class, so $y^\top V y = \sum_{(i,j)} (y_i - y_j)^2$. Two options from the old code are missing:

$$
\tilde U = U  D^{-1} W,   V_{\text{cond}} = \tilde U^\top \tilde U
$$

Here $D^{-1}W$ is the random-walk matrix of the data graph. Conditioning spreads each constraint over the pixel's graph neighbours instead of pinning only the labelled pixel. Cahill pairs it with a much smaller weight ($\gamma = 10^{-4}\alpha$). The second option is `active_classes=`, the old `mlactive`, which applies constraints for a chosen subset of classes only.

**Why.** This is a small API addition, and the reproduction notebook (#27) needs it to rerun the SSSEPL variants faithfully.

(design-manifold-port-a3)=
### A3 · Spatial-spectral graph variants

**Target** kernellib `spatial_spectral_graph` · **Effort** S · **Source** `SSSE/schroedingerPotential.m`, `SchroedingerEigenmaps.m` types

Today `spatial_spectral_graph(X, spatial_graph, *, bandwidth)` covers a single variant: spectral heat weights on a spatial topology. Cahill's paper defines four, from two independent choices:

$$
V_{ij} = - w_E(e_i, e_j)  \exp(-\frac{\lVert c_i - c_j\rVert^2}{2\sigma_c^2}),  j \in \mathcal{N}(i),   V_{ii} = -\sum_{j\neq i} V_{ij}
$$

- **Support $\mathcal{N}(i)$:** either the spatial 4-neighbours with $e$ = spectra and $c$ = positions, which is SSSE{sup}`(f,p)`, or the spectral 20-NN with the roles swapped, which is SSSE{sup}`(p,f)`.
- **Weight $w_E$:** Shi–Malik heat, $\exp(-\lVert e_i - e_j\rVert^2/2\sigma_e^2)$, or Gillis–Bowles angle, $\exp(-\angle(e_i, e_j))$.
- Separate bandwidths $\sigma_e$ and $\sigma_c$. The old code's angle kernel divided by $\lVert x_1\rVert^2$; use $\lVert x_i\rVert\lVert x_j\rVert$.

**Why.** This adds three keyword arguments to an existing primitive, and gives the reproduction notebook all four SSSE variants from the paper.

(design-manifold-port-a4)=
### A4 · Linear graph embedding family

**Target** manipy (new `_projections/`) · **Effort** M · **Source** `DengCai/LGE.m` (framework), papers for the rest

Deng Cai's framework writes every linear method as a choice of two graphs on the centred data $X \in \mathbb{R}^{N\times d}$:

$$
a^\star = \arg\max_a \frac{a^\top X^\top W X  a}{a^\top X^\top B X  a}  \Longleftrightarrow  X^\top W X  a = \lambda  X^\top B X  a
$$

| Method | Choice of $W$, $B$ | Status |
|---|---|---|
| LPP | k-NN heat graph, $B = D$ | kernellib |
| LDA | $W_{ij} = 1/n_c$ if $y_i = y_j = c$, $B = I$, giving $S_b$ over $S_t$ | port |
| NPE | minimise with $M = (I - R)^\top (I - R)$, $R$ the LLE weights, $B = I$ | port |
| LLTSA | minimise with the LTSA alignment matrix, $B = I$ | port |
| LSDA | within- and between-class k-NN graphs, trade-off $\alpha$ | port |
| Spectral regression | graph eigenvectors first, then ridge: $a = \arg\min \lVert Xa - y\rVert^2 + \alpha\lVert a\rVert^2$ | port |

- The bundled `DengCai/` folder holds only `LGE.m` and `LPP.m`. The NPE, SR, LSDA and IsoProjection files its headers point to are missing, so these come from the papers.
- manipy already computes LLE weights and LTSA alignment blocks (`_embeddings/_lle.py`, `_spectral.py`). NPE and LLTSA reuse them, so each is about 50 lines plus tests.
- Placement is a scope call. Per the manipy roadmap ("if only DR users import it, it goes in manipy") these belong in manipy, built on gaussx's `eigh_generalized`. kernellib keeps LPP and SEP because spatial models use them.

**Why.** This closes the loop with this project's LGE tutorials. The pitfalls already verified there become the test suite: SR → LDA as $\alpha \to 0$, the LSDA $\alpha$ no-op when $W_b = 0$, and subspace comparison by principal angles for degenerate eigenvalues.

(design-manifold-port-a5)=
### A5 · Two-domain toy data for alignment

**Target** manipy.datasets · **Effort** S · **Source** `python/data/data_generation.py`, `ssma_demo.py`

This is the Wang–Mahadevan style toy the author used to debug SSMA. There are two domains with two correlated Gaussian classes each (covariance $\left(\begin{smallmatrix}1 & .9\\ .9 & 1\end{smallmatrix}\right)$), and the second domain is deformed by a mirror or a square map. Proposed signature: `gaussian_domains(n_labelled, n_unlabelled, *, deformation, key)`, returning per-domain `(X, y)` with `-1` for unlabelled points.

The old generator applied the deformation to row 0 (a sample) instead of column 0 (a feature), and the two copies disagree about which deformation is which.

**Why.** This is exactly the data the alignment notebook (#24) needs, and it gives the alignment tests a shared fixture.

(design-manifold-port-s-later)=
## Port later

Each one is useful, but none is needed by the current issues. B1 and B2 share a JAX k-means, so they are best done together.

(design-manifold-port-b1)=
### B1 · Spectral clustering

**Target** manipy (scope call) · **Effort** M · **Source** `SpectralClustering/` (Bürk, BSD), von Luxburg 2007

There are three variants: unnormalised $L$, Shi–Malik $L u = \lambda D u$, and Ng–Jordan–Weiss $L_{\text{sym}}$ with rows normalised, each followed by k-means. Bürk's Shi–Malik solves the non-symmetric $D^{-1}L$ with `eigs`. Use the symmetric generalised form instead.

(design-manifold-port-b2)=
### B2 · Clustered Nyström landmarks

**Target** kernellib `select_landmarks(method="kmeans")` · **Effort** S after B1 · **Source** `improved_Nystrom/`, Zhang & Kwok (IEEE TNN 2010)

Landmarks are k-means centres, which bound the Nyström error by the quantisation error $\sum_i \lVert x_i - c(x_i)\rVert^2$. kernellib already has uniform, leverage, RP-Cholesky and greedy selection, so this adds one more option. The old `INys_KPCA` took $W^{-1/2}$ without thresholding small eigenvalues, so the port needs a pseudo-inverse guard.

(design-manifold-port-b3)=
### B3 · Intrinsic dimension estimation

**Target** manipy.metrics · **Effort** S · **Source** DRToolBox `intrinsic_dim.m` (menu only), Levina & Bickel (NIPS 2004)

$$
\hat m_k(x) = [\frac{1}{k-1}\textstyle\sum_{j=1}^{k-1} \log \frac{T_k(x)}{T_j(x)}]^{-1}
$$

Here $T_j(x)$ is the distance from $x$ to its $j$-th neighbour, and $\hat m_k$ is averaged over points. The old experiments fixed 150 components on Indian Pines without checking. An estimate gives the dimension sweeps in #27 a principled range.

(design-manifold-port-b4)=
### B4 · Classifier comparison statistics

**Target** manipy.metrics · **Effort** S · **Source** `KEMA/assessment.m`, `binaryClassificationResults.m`

Two additions: McNemar's test for two classifiers on the same test pixels, $\chi^2 = (|n_{01} - n_{10}| - 1)^2 / (n_{01} + n_{10})$, and correctly oriented per-class precision, recall and F1. This is what the old-vs-new tables in #27 need to say whether a difference is real.

(design-manifold-port-b5)=
### B5 · Fused-feature and product-distance graphs

**Target** manipy.hsi (baselines) · **Effort** S · **Source** `SSSEPL/adjacencyMatrix{Benedetto,HZYZ}.m`

Benedetto–Czaja: one k-NN graph on $z = [x\sqrt{\beta}/\sigma_F,  p\sqrt{1-\beta}/\sigma_P]$, or the concatenated eigenvectors of separate spatial and spectral Laplacians. Hou et al.: binary k-NN under $d_{ij} = (1 - e^{-\lVert\Delta x\rVert^2/\sigma_F^2})(1 - e^{-\lVert\Delta p\rVert^2/\sigma_P^2})$. These are the comparison baselines in Cahill's papers. Port them only if those comparisons are reproduced.

(design-manifold-port-s-leave)=
## Leave behind

| What | Why |
|---|---|
| kNN backends: annoy, LSHForest, FLANN, knnJIT, parfor KD-tree, the disk cache | Superseded by `kernellib.nearest_neighbors` (exact, pynndescent, sklearn). LSHForest no longer exists in scikit-learn. |
| Eigensolvers: JDQR/JDQZ, pyamg + LOBPCG, rsvd, ksvdFaster, ARPACK padding, `eigh_robust` | Superseded by `laplacian_eigpairs` and gaussx (`eigh_generalized`, `randomized_eigh`). Algebraic multigrid could matter later as a gaussx preconditioner, not here. |
| MVU, landmark MVU, FastMVU, conformal eigenmaps | Need an SDP solver (shipped CSDP binaries). JAX has none, and the methods see little use now. |
| PPCA, factor analysis, GPLVM, MFA / LLC / charting / CFA | Probabilistic models belong in pyrox if anywhere. DRToolBox's GPLVM objective may also have its sign flipped. |
| SNE, symmetric SNE, SPE, Sammon | t-SNE (#29) covers the useful part. |
| NCA, MCML, LMNN | Metric learning is outside manipy's scope. |
| GDA / kernel LDA | Revisit as a kernelised A4 if LDA lands. The DRToolBox version also skips the final $K\alpha$. |
| Deep autoencoder, RBMs | Neural models are out of scope. |
| KEMA | The folder has no KEMA code, only `ppc.m` and `assessment.m`. #28 is specified from Tuia & Camps-Valls (2016). |

(design-manifold-port-s-find)=
## Old-code findings to carry forward

kernellib's known-bugs table already lists the partial-label index bug, the swapped α/β, the ignored σ options, the always-dropped first eigenvector, the angle kernel and the non-cumulative alignment offsets. These are new. I confirmed the first three in the source. They change how the old results in the reproduction notebook (#27) should be read, and belong in the history page (#30).

:::{warning} Every training split was 10 % · changes results

`traintestsplit.m` reads `trainPrnt`, but every caller sets `trainPrct`. The missing field silently defaults to 0.1. All the "% samples" sweeps (`samples_*_kappa.eps`) therefore ran at 10 % for every point on the x-axis.
:::

:::{warning} AA was not average accuracy · changes results

`classmetrics.m` sets AA to the mean of per-class one-vs-rest accuracy, $(TP+TN)/N$. That inflates it towards OA instead of averaging per-class recall. Every old AA number is affected.
:::

:::{warning} Precision and sensitivity swapped · changes results

`binaryClassificationResults.m` labels the row residual of `confusionmat(y_true, y_pred)` as FP, but rows are the true labels, so it is FN. Cahill's copy has the same bug.
:::

:::{note} Alignment cases collapsed · reported

In `muparameter.m`, the four labelled-fraction cases ({.1,.1} … {.5,.5}) are overwritten inside the μ loop. The four "case" figures are the same experiment.
:::

:::{note} Python spatial potential misaligned · reported

`se.py` builds pixel coordinates in Fortran order while the image is flattened in C order. It also takes the potential's support from spectral, not spatial, neighbours.
:::

:::{note} SSMA μ reversed in Python · reported

MATLAB weights geometry by $1-\mu$; `ssma.py` weights it by $\mu$. manipy follows MATLAB.
:::

(design-manifold-port-s-next)=
## Suggested next step

File A1–A5 as manipy issues under a new epic, "Ports from manifold_learning". A2 and A3 would be cross-linked kernellib issues, since they change kernellib primitives. The three confirmed findings should be added to #27 and #30.

A4 has a design question to settle first: a single generic `LinearGraphEmbedding(W, B)` with named presets, or one class per method. The kernellib convention (one estimator per method on a shared private base) argues for the second.

---

Sources: `jejjohnson/manifold_learning@a5dc761` (MATLAB `src/matlab/main_functions`, `experiments`, `external_toolboxes`; Python `src/python`), compared with the public APIs of kernellib v0.0.22 and manipy v0.1.0. Papers: Cahill, Czaja & Messinger (SPIE 2014); Cahill, Chew & Wenger (SPIE 2015); Zhang, Chew, Xu & Cahill (SPIE 2015); Chew & Cahill (ICCV 2015); Cai, He & Han (ICCV 2007); Zhang & Kwok (IEEE TNN 2010); Levina & Bickel (NIPS 2004); von Luxburg (2007); Johnson, Bachmann & Cahill (SPIE 2016).

:::{admonition} Sources and status
:class: dropdown

From the artifact "Porting manifold_learning", a survey of 23 October 2026, converted on 8 December 2026.

Every section of the page is here, in its order. Changed in conversion: the verdict strip is a table; each candidate is a heading of its own, with its target, effort and source on one line; the old-code findings are warnings (they change published results) or notes; the repository map is a text block; the maths, rendered in the browser by MathJax, is MyST maths.

Not linked, because their pages are not on this site: nothing.
:::
