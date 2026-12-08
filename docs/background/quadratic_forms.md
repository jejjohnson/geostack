---
title: 'One sandwich, fourteen jobs: reading $\vect{x}^\top \mat{A} \vect{x}$'
subtitle: "GeoStack · background · numerical methods · linear algebra you meet every day"
short_title: "Quadratic forms"
description: "A row vector, a square matrix, a column vector, one number out. That number is an energy, a variance, a misfit, a curvature or a surprise, depending only on what and stand for. This page reads it three ways and then follows one pair of Gulf Stream sea-surface heights through every application."
label: bg-quadratic-forms
date: "2026-12-08"
keywords: [quadratic form, Mahalanobis distance, positive definite, eigenvalues, precision matrix, SSH]
numbering:
  equation: false
---

+++ {"part": "abstract"}

A row vector, a square matrix, a column vector, one number out. That number is an energy, a variance, a misfit, a curvature or a surprise, depending only on what $\vect{x}$ and $\mat{A}$ stand for. This page reads it three ways and then follows one pair of Gulf Stream sea-surface heights through every application. It is a primer for the [numerical-methods lens](#lens-numerical-methods), beside [the Jacobian products](#bg-jacobian-products).

+++

:::{important} TL;DR · What to take away

- **Read it as algebra**: $\vect{x}^\top \mat{A} \vect{x} = \sum_i \sum_j a_{ij} x_i x_j$. Diagonal entries weigh each direction alone; off-diagonal entries couple pairs. Only the symmetric part of $\mat{A}$ ever contributes.
- **See it as a shape**: diagonalise $\mat{A} = \mat{U} \gmat{\Lambda} \mat{U}^\top$ and the couplings vanish. The level set $\vect{x}^\top \mat{A} \vect{x} = 1$ is an ellipse with semi-axes $1 / \sqrt{\lambda_i}$ when every $\lambda_i > 0$, a saddle when the signs mix, a trough when one is zero.
- **Spot it by its job**: with a mass or stiffness matrix it is energy; with a covariance $\gmat{\Sigma}$ it is a variance; with $\gmat{\Sigma}^{-1}$ it is a squared distance and a Gaussian exponent; with a Hessian it is curvature; with a Laplacian it is roughness.
- **One pair of SSH values carries the page**: two altimeter points 8 km apart, prior covariance $\gmat{\Sigma}_x$ with correlation 0.80. The same $\gmat{\Sigma}_x$ gives the velocity error, the anomaly test, the EOFs, the 3D-Var analysis and the detection limit below.
- **The test**: in every application, name the units of $\vect{x}$ and $\mat{A}$ and check they multiply to the units of the answer. If they do not, the matrix is the wrong one (often $\gmat{\Sigma}$ where $\gmat{\Sigma}^{-1}$ belongs).
:::

## The running example

Gulf Stream state estimation on an 8 km grid (the E4 box). Take two neighbouring grid points across the current. The unknown state is the pair of sea-surface-height anomalies $\vect{x} = (\eta_1, \eta_2)$. Our prior belief comes from a squared-exponential kernel, and an altimeter pass has just reported a pair of values $\vect{y}$ that look odd: one point up, its neighbour down.

:::{note} Running example · Two SSH points across the Gulf Stream

| Quantity | Symbol | Role | Value | Unit |
|---|---|---|---|---|
| Grid spacing | $\Delta s$ | const | 8 | km |
| Prior SSH standard deviation | $\sigma_x$ | θ | 0.10 | m |
| Kernel length scale | $\ell$ | θ | 12 | km |
| Correlation $\exp(-\Delta s^2 / 2 \ell^2)$ | $\rho$ | est | 0.80 | — |
| Prior mean | $\gvect{\mu}_x$ | θ | (0, 0) | m |
| Observed pair | $\vect{y}$ | in | (0.15, −0.05) | m |
| Altimeter error (one point) | $\sigma_o$ | θ | 0.03 | m |
| Gravity, Coriolis at 37°N | $g, f_0$ | const | 9.81, 9.4 × 10⁻⁵ | m s⁻², s⁻¹ |
| Deformation radius | $L_d$ | const | 30 | km |

The prior covariance and its inverse (the precision) follow from $\sigma_x$ and $\rho$:

$$
\gmat{\Sigma}_x = \sigma_x^2 \begin{bmatrix} 1 & \rho \\ \rho & 1 \end{bmatrix} = \begin{bmatrix} 0.0100 & 0.0080 \\ 0.0080 & 0.0100 \end{bmatrix} \mathrm{m^{2}}
$$

$$
\gmat{\Sigma}_x^{-1} = \begin{bmatrix} 277.8 & -222.2 \\ -222.2 & 277.8 \end{bmatrix} \mathrm{m^{-2}}
$$

Its eigenvectors are the **mean mode** $\vect{u}_1 = (1, 1) / \sqrt{2}$, variance $0.018 \ \mathrm{m^2}$, and the **gradient mode** $\vect{u}_2 = (1, -1) / \sqrt{2}$, variance $0.002 \ \mathrm{m^2}$. Neighbours move together nine times more than they move apart. Keep that ratio in mind: almost every result below is a consequence of it.
:::

## Symbols

$i, j$ index components of a vector of length $D$ (here $D = 2$); $k$ indexes eigenpairs, $k = 1, \ldots, D$. $[x]$ is the unit of $\vect{x}$ and $[q]$ the unit of the answer.

| Symbol | Role | Shape | Unit |
|---|---|---|---|
| $\vect{x}$ | in · the vector being weighed | $\mathbb{R}^{D}$ `(dim,)` | [x] |
| $\mat{A}$ | θ · the weighting matrix | $\mathbb{R}^{D \times D}$ `(dim, dim)` | [q] [x]⁻² |
| $\mat{A}_s$ | est · symmetric part $(\mat{A} + \mat{A}^\top)/2$ | $\mathbb{R}^{D \times D}$ | [q] [x]⁻² |
| $\lambda_k$, $\gmat{\Lambda}$ | est · eigenvalues, and their diagonal matrix | $\mathbb{R}$, $\mathbb{R}^{D \times D}$ | [q] [x]⁻² |
| $\vect{u}_k$, $\mat{U}$ | est · unit eigenvectors, as columns of $\mat{U}$ | $\mathbb{R}^{D}$, $\mathbb{R}^{D \times D}$ | — |
| $z_k = \vect{u}_k^\top \vect{x}$ | est · coordinate of $\vect{x}$ along axis $k$ | $\mathbb{R}$ | [x] |
| $q$ | out · the quadratic form $\vect{x}^\top \mat{A} \vect{x}$ | $\mathbb{R}$ `()` | [q] |
| $\gmat{\Sigma}_x$ | θ · prior covariance of the SSH pair | $\mathbb{R}^{2 \times 2}$ | m² |
| $\vect{y}$ | in · observed SSH pair | $\mathbb{R}^{2}$ | m |

## Three operators turn a sandwich into a picture

Evaluating $\vect{x}^\top \mat{A} \vect{x}$ needs nothing but the first box. Understanding it needs all three: drop the antisymmetric part, rotate into the eigenbasis, then add up weighted squares.

**[1 · Symmetrise](#bg-quadratic-forms-read)**

$$
\mat{A}_s = \frac{1}{2} (\mat{A} + \mat{A}^\top) \tag{1}
$$

| Role | Symbol | Shape | Unit | Note |
|---|---|---|---|---|
| <span class="gs-role gs-role-par">Parameter</span> | $\rPar{\mat{A}}$ | `(dim, dim)` | [q] [x]⁻² |  |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\mat{A}_s}$ | `(dim, dim)` | [q] [x]⁻² | eq. 1 |

*↓ find the axes where the couplings vanish*

**[2 · Diagonalise](#bg-quadratic-forms-see)**

$$
\mat{A}_s = \mat{U} \gmat{\Lambda} \mat{U}^\top \tag{1}
$$

| Role | Symbol | Shape | Unit | Note |
|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\mat{A}_s}$ | `(dim, dim)` | [q] [x]⁻² |  |
| <span class="gs-role gs-role-par">Parameter</span> | none |  |  | a fixed decomposition |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\mat{U}}$ | `(dim, dim)` | — | eq. 1 |
|  | $\rOut{\gmat{\Lambda}}$ | `(dim,)` | [q] [x]⁻² | eq. 1 |

*↓ rotate x, square, weigh, add*

**[3 · Evaluate in the eigenbasis](#bg-quadratic-forms-see)**

$$
\vect{z} = \mat{U}^\top \vect{x} \tag{1}
$$

$$
q = \sum_{k=1}^{D} \lambda_k z_k^2 \tag{2}
$$

| Role | Symbol | Shape | Unit | Note |
|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\vect{x}}$ | `(dim,)` | [x] |  |
|  | $\rIn{\mat{U}, \gmat{\Lambda}}$ | `(dim, dim), (dim,)` | —, [q] [x]⁻² |  |
| <span class="gs-role gs-role-par">Parameter</span> | none |  |  | nothing is fitted |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{\vect{z}}$ | `(dim,)` | [x] | eq. 1 |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{q}$ | `()` | [q] | eq. 2 |

(bg-quadratic-forms-read)=
## Part 1 · read it · Row × matrix × column

Multiply $\mat{A} \vect{x}$ first: each row of $\mat{A}$ mixes the components of $\vect{x}$ into a new vector. Then $\vect{x}^\top$ projects that vector back onto $\vect{x}$. The result is one number built from every pairwise product $x_i x_j$, each with its own weight.

:::{prf:definition} A weighted sum of every pairwise product

$$
q = \vect{x}^\top \mat{A} \vect{x}
$$

$$
q = \sum_{i=1}^{D} \sum_{j=1}^{D} a_{ij} x_i x_j
$$

For $D = 2$, written out:

$$
q = a_{11} x_1^2 + (a_{12} + a_{21}) x_1 x_2 + a_{22} x_2^2
$$

The diagonal terms $a_{11} x_1^2$ and $a_{22} x_2^2$ score each direction on its own. The cross term is the coupling: it rewards or penalises $x_1$ and $x_2$ having the same sign. Only the sum $a_{12} + a_{21}$ appears, so only the symmetric part $\mat{A}_s$ matters.

**Where**

| Symbol | Meaning | Space | Unit |
|---|---|---|---|
| $a_{ij}$ | entry $(i, j)$ of $\mat{A}$ | $\mathbb{R}$ | [q] [x]⁻² |
| $x_i$ | component $i$ of $\vect{x}$ | $\mathbb{R}$ | [x] |
| $q$ | the quadratic form, one number | $\mathbb{R}$ | [q] |
:::

:::{note} Running example · read it

Weigh the observed pair with the precision, $q = \vect{y}^\top \gmat{\Sigma}_x^{-1} \vect{y}$, term by term:

$$
277.8 \times 0.15^2 = 6.25
$$

$$
277.8 \times (-0.05)^2 = 0.69
$$

$$
2 \times (-222.2) \times 0.15 \times (-0.05) = 3.33
$$

Total $q = 10.28$. A third of it comes from the coupling term: the prior says neighbours agree, and these two disagree in sign.
:::

:::{caution} Watch out

A non-symmetric $\mat{A}$ gives the same $q$ as $\mat{A}_s$, but its eigenvalues are not the ones that describe the shape. Symmetrise before calling `eigh`; otherwise the eigenvalues can be complex and meaningless for $q$.
:::

(bg-quadratic-forms-see)=
## Part 2 · see it · Rotate until the couplings vanish

A symmetric matrix always has an orthonormal set of eigenvectors. In those coordinates the cross terms are zero and $q$ is a plain weighted sum of squares. The eigenvectors are the principal axes of the level set; the eigenvalues set how fast $q$ grows along each one.

:::{prf:definition} Spectral form: couplings gone

$$
\mat{A}_s = \sum_{k=1}^{D} \lambda_k \vect{u}_k \vect{u}_k^\top
$$

$$
q = \sum_{k=1}^{D} \lambda_k (\vect{u}_k^\top \vect{x})^2
$$

On the level set $q = 1$, moving along $\vect{u}_k$ alone gives $\lambda_k z_k^2 = 1$, so the semi-axis has length

$$
r_k = \lambda_k^{-1/2}
$$

Large eigenvalue, short axis: the form rises steeply in that direction. The signs of the eigenvalues decide the shape.

| Eigenvalues | Name | Level set $q = 1$ | Surface $q(\vect{x})$ |
|---|---|---|---|
| all $\lambda_k > 0$ | positive definite | ellipse | bowl, one minimum |
| all $\lambda_k \ge 0$, one zero | positive semi-definite | two parallel lines | trough, a line of minima |
| mixed signs | indefinite | hyperbola | saddle |
| all $\lambda_k \lt 0$ | negative definite | none (ellipse at $q = -1$) | dome, one maximum |

**Where**

| Symbol | Meaning | Space | Unit |
|---|---|---|---|
| $\lambda_k$ | eigenvalue $k$: weight along axis $k$ | $\mathbb{R}$ | [q] [x]⁻² |
| $\vect{u}_k$ | unit eigenvector $k$: principal axis | $\mathbb{R}^{D}$ | — |
| $r_k$ | semi-axis length of the $q = 1$ ellipse | $\mathbb{R}$ | [x] |
:::

:::{figure} ../images/bg-quadratic-forms/fig-1.svg
:label: bg-quadratic-forms-fig-1
:alt: Level sets of the quadratic form, eigenvector axes and a draggable point

**Level sets, eigenvectors and a test point of a 2 × 2 form.** The source's live lab, fixed at its first preset (a₁₁ = 1.31, a₁₂ = 0, a₂₂ = 1). Solid blue: $q = 1$. Dashed amber: $q = -1$. Green and purple: eigenvectors $\vect{u}_1$ (larger $\lambda$) and $\vect{u}_2$, drawn to length $\vert\lambda\vert^{-1/2}$ where that is finite. The amber point is $\vect{x}$; the readout splits its $q$ both ways.
:::

The lab's readout at that preset splits q both ways:

```{code-block} text
positive definite · ellipse · bowl
λ₁ = 1.31   λ₂ = 1.00
u₁ = ( 1.00, 0.00)
x  = ( 0.70, 0.60)
algebra  a₁₁x₁² + 2a₁₂x₁x₂ + a₂₂x₂²
       = 0.64 + 0.00 + 0.36
shape    λ₁z₁² + λ₂z₂²
       = 0.64 + 0.36
q      = 1.002
```

:::{note} Running example · see it

Project $\vect{y} = (0.15, -0.05)$ on the two modes: $z_1 = 0.071 \ \mathrm{m}$ along the mean mode, $z_2 = 0.141 \ \mathrm{m}$ along the gradient mode. With the precision's eigenvalues $55.6$ and $500 \ \mathrm{m^{-2}}$:

$$
q = 55.6 \times 0.071^2 + 500 \times 0.141^2 = 0.28 + 10.00 = 10.28
$$

The same 10.28 as Part 1, with no cross term. Almost all of it sits on the gradient mode, the direction the prior thinks is rare.
:::

:::{figure} ../images/bg-quadratic-forms/fig-2.svg
:label: bg-quadratic-forms-fig-2
:alt: Prior ellipses of the SSH pair at Mahalanobis distance 1, 2 and 3, with the observed point outside the third and a dashed Euclidean circle through it

Prior of the SSH pair: Mahalanobis distance 1, 2, 3 (blue ellipses, long along the mean mode). The dashed circle is Euclidean distance through $\vect{y}$: 1.58 $\sigma_x$, unremarkable. Measured by the prior's own shape $\vect{y}$ sits at 3.21, outside the third ellipse.
:::

(bg-quadratic-forms-spot)=
## Part 3 · spot it · Same sandwich, different matrix

Fourteen places the form turns up, in four families. Each card names what $\vect{x}$ and $\mat{A}$ are, what the answer means, and what the eigenvalues tell you, then runs the SSH pair through it.

(bg-quadratic-forms-energy)=
## Family A · physics · Energy: half a sandwich with a mass or a stiffness

The factor $\frac{1}{2}$ is there because energy is the integral of a linear force or momentum: $\int_0^{\vect{u}} \mat{K} \vect{s} \cdot \mathrm{d}\vect{s} = \frac{1}{2} \vect{u}^\top \mat{K} \vect{u}$.

### A1 · Kinetic energy (mechanics)

A double pendulum: two 1 kg bobs on 1 m rods, angles $\vect{q} = (\theta_1, \theta_2)$ from the vertical. The lower bob rides on the upper one, so its velocity depends on both angular rates. That shared motion is exactly an off-diagonal mass entry.

:::{prf:definition}

$$
T = \frac{1}{2} \dot{\vect{q}}^\top \mat{M} \dot{\vect{q}}
$$

$$
\mat{M} = m L^2 \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}
$$

**x**
: generalised velocities $\dot{\vect{q}}$, rad s⁻¹

**A**
: mass matrix $\mat{M}$ (small angles), kg m²; positive definite because any motion costs energy

**q**
: kinetic energy $T$, J

**Eigen.** $\mat{M}$ has eigenvalues $2.62$ and $0.38 \ \mathrm{kg \ m^2}$: swinging the rods in step carries seven times the effective inertia of swinging them against each other.
:::

Same speeds, different energies: $\dot{\vect{q}} = (1, 1) \ \mathrm{rad \ s^{-1}}$ gives $T = 2.5 \ \mathrm{J}$; $\dot{\vect{q}} = (1, -1)$ gives $T = 0.5 \ \mathrm{J}$. The cross term $2 \times 1 \times \dot{\theta}_1 \dot{\theta}_2$ is the whole difference.

:::{note} Running example

Read $\frac{1}{2} \vect{x}^\top \gmat{\Sigma}_x^{-1} \vect{x}$ as an "energy" of the SSH pair. The mean mode is cheap to excite ($55.6 \ \mathrm{m^{-2}}$); the gradient mode costs nine times as much ($500 \ \mathrm{m^{-2}}$). Family B makes this literal.
:::

### A2 · Strain energy and normal modes (structures · vibration)

Two 1 kg masses between two walls, joined by three springs of $k = 100 \ \mathrm{N \ m^{-1}}$. Displacements $\vect{u} = (u_1, u_2)$. The middle spring stretches by $u_2 - u_1$, which is where the coupling comes from.

:::{prf:definition}

$$
V = \frac{1}{2} \vect{u}^\top \mat{K} \vect{u}
$$

$$
\mat{K} = k \begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix}
$$

$$
\vect{u}^\top \mat{K} \vect{u} = k (u_1^2 + (u_2 - u_1)^2 + u_2^2)
$$

**x**
: displacements $\vect{u}$, m

**A**
: stiffness $\mat{K}$, N m⁻¹; one squared stretch per spring

**q**
: strain energy $V$, J

With kinetic energy $\frac{1}{2} \dot{\vect{u}}^\top \mat{M} \dot{\vect{u}}$, the equations of motion $\mat{M} \ddot{\vect{u}} = -\mat{K} \vect{u}$ have solutions $\vect{v} \cos \omega t$ where

$$
\mat{K} \vect{v} = \omega^2 \mat{M} \vect{v}
$$

**Eigen.** Normal modes are the axes that diagonalise both forms at once. Here $\mat{M} = \mat{I}$: in-phase $(1, 1)$ at $\omega = 10 \ \mathrm{rad \ s^{-1}}$ (middle spring idle), out-of-phase $(1, -1)$ at $17.3 \ \mathrm{rad \ s^{-1}}$. For the pendulum of A1 with $\mat{K} = m g L \operatorname{diag}(2, 1)$, the same generalised problem gives $2.40$ and $5.79 \ \mathrm{rad \ s^{-1}}$, shapes $(1, \sqrt{2})$ and $(1, -\sqrt{2})$.
:::

Pull the masses apart by 1 cm each, $\vect{u} = (0.01, -0.01) \ \mathrm{m}$: $V = \frac{1}{2} \times 100 \times (10^{-4} + 4 \times 10^{-4} + 10^{-4}) = 0.03 \ \mathrm{J}$. It lies on the stiff mode, $\lambda = 300 \ \mathrm{N \ m^{-1}}$.

:::{note} Running example

$\gmat{\Sigma}_x^{-1} \propto \begin{bmatrix} 1 & -0.8 \\ -0.8 & 1 \end{bmatrix}$ has the spring chain's pattern and the same eigenvectors. A prior precision is a stiffness: it resists differences between neighbours, which is why the gradient mode is "stiff".
:::

### A3 · Quasi-geostrophic energy (ocean · atmosphere)

In a one-layer QG ocean the streamfunction is $\psi = g \eta / f_0$. Its total energy is kinetic (from horizontal gradients of $\psi$) plus available potential (from $\psi$ itself, scaled by the deformation radius). On a grid both are quadratic forms in $\gvect{\psi}$.

:::{prf:definition}

$$
E = \frac{1}{2} \int (\vert \nabla \psi \vert^2 + L_d^{-2} \psi^2) \mathrm{d}A
$$

$$
E \approx \frac{1}{2} \gvect{\psi}^\top (-\mat{\Delta}_h + L_d^{-2} \mat{I}) \gvect{\psi}
$$

**x**
: gridded streamfunction $\gvect{\psi}$, m² s⁻¹

**A**
: $-\mat{\Delta}_h + L_d^{-2} \mat{I}$: discrete negative Laplacian plus a mass term, m⁻²

**q**
: energy per unit mass, m² s⁻² (area-weighted sum)

**Eigen.** On a periodic grid the eigenvectors are Fourier modes and the eigenvalues are $\vert \vect{k} \vert^2 + L_d^{-2}$. Scales much larger than $L_d$ store energy as potential energy; smaller scales store it as kinetic energy. The QG inversion $q_{pv} = (\mat{\Delta}_h - L_d^{-2}) \psi$ uses the same operator.
:::

:::{note} Running example

Two points, per unit mass: $\psi = (g / f_0) \vect{y} = (15654, -5218) \ \mathrm{m^2 \ s^{-1}}$. The operator has eigenvalues $1.1 \times 10^{-9}$ (mean mode) and $3.2 \times 10^{-8} \ \mathrm{m^{-2}}$ (gradient mode).

$$
e = \frac{1}{2} (\frac{(\psi_2 - \psi_1)^2}{\Delta s^2} + \frac{\psi_1^2 + \psi_2^2}{L_d^2}) = \frac{1}{2} (6.81 + 0.30) = 3.55 \ \mathrm{m^2 \ s^{-2}}
$$

96 % of it is kinetic: the observed pair implies a geostrophic jet of $2.6 \ \mathrm{m \ s^{-1}}$, fast even for the Gulf Stream. B2 asks how likely that is.
:::

:::{admonition} Units check · QG energy of the pair
:class: note

| Expression | Check |
|---|---|
| $\psi = g \eta / f_0$ | m s⁻² · m / s⁻¹ = m² s⁻¹ → 15 654 |
| $(\psi_2 - \psi_1)^2 / \Delta s^2$ | (m² s⁻¹)² / m² = m² s⁻² → 6.81 |
| $(\psi_1^2 + \psi_2^2) / L_d^2$ | (m² s⁻¹)² / m² = m² s⁻² → 0.30 |
| $e = \frac{1}{2} (6.81 + 0.30)$ | ✓ 3.55 m² s⁻² |
:::

### A4 · Rotational kinetic energy (rigid bodies · satellites)

A spinning body (a satellite, a planet) stores energy in its angular velocity $\gvect{\omega}$. The inertia tensor couples rotation about different axes whenever the mass is not symmetric about them.

:::{prf:definition}

$$
T_{\text{rot}} = \frac{1}{2} \gvect{\omega}^\top \mat{I}_\text{in} \gvect{\omega}
$$

**x**
: angular velocity $\gvect{\omega}$, rad s⁻¹, shape `(3,)`

**A**
: inertia tensor $\mat{I}_\text{in}$, kg m², shape `(3, 3)`

**q**
: rotational energy, J

**Eigen.** Eigenvectors are the principal axes of inertia; eigenvalues the principal moments. Spin about the largest or smallest axis is stable; spin about the middle one tumbles (the tennis-racket effect). Earth's equatorial bulge makes its polar moment the largest, which is why it spins about its pole.
:::

:::{note} Running example

The level set $\vect{x}^\top \gmat{\Sigma}_x^{-1} \vect{x} = 1$ plays the role of the inertia ellipsoid: long along the "light" mean mode, short along the "heavy" gradient mode.
:::

(bg-quadratic-forms-prob)=
## Family B · probability and statistics · Covariance in the middle: variance, distance, density

The bridge from Family A is one line: a Gaussian is $p(\vect{x}) \propto \exp(-E(\vect{x}))$ with the energy $E = \frac{1}{2} (\vect{x} - \gvect{\mu})^\top \gmat{\Sigma}^{-1} (\vect{x} - \gvect{\mu})$. Precision is stiffness; covariance is compliance.

### B1 · Variance of a linear combination (statistics · error propagation)

Any derived quantity that is a weighted sum of uncertain inputs (an area mean, a finance portfolio, a finite difference) has a variance given by sandwiching the covariance with the weights. Here the weights are fixed and the matrix is $\gmat{\Sigma}$, not its inverse.

:::{prf:definition}

$$
\operatorname{Var}(\vect{w}^\top \vect{x}) = \vect{w}^\top \gmat{\Sigma}_x \vect{w}
$$

**x**
: the weights $\vect{w}$ of the derived quantity, [out] [x]⁻¹

**A**
: covariance $\gmat{\Sigma}_x$, [x]²

**q**
: variance of the derived quantity, [out]²

**Eigen.** $\gmat{\Sigma}_x$ must be positive semi-definite, or some combination would have negative variance (B5). Weights that line up with small-eigenvalue directions are measured precisely; weights along large-eigenvalue directions are not.
:::

:::{note} Running example

The cross-stream geostrophic velocity from the pair is $v = \frac{g}{f_0 \Delta s} (\eta_2 - \eta_1)$, so $\vect{w} = 13.05 \times (-1, 1) \ \mathrm{s^{-1}}$.

$$
\vect{w}^\top \gmat{\Sigma}_x \vect{w} = 13.05^2 \times (0.01 + 0.01 - 2 \times 0.008) = 0.681 \ \mathrm{m^2 \ s^{-2}}
$$

Prior spread $\sigma_v = 0.83 \ \mathrm{m \ s^{-1}}$. If the points were independent ($\rho = 0$) it would be $1.84 \ \mathrm{m \ s^{-1}}$: correlation removes most of the gradient's uncertainty. The area mean $\vect{w} = (\frac{1}{2}, \frac{1}{2})$ gains almost nothing: $0.095 \ \mathrm{m}$ against $0.10 \ \mathrm{m}$.
:::

:::{admonition} Units check · Velocity error from SSH error
:class: note

| Expression | Check |
|---|---|
| $g / (f_0 \Delta s)$ | m s⁻² / (s⁻¹ · m) = s⁻¹ → 13.05 |
| $\vect{w}^\top \gmat{\Sigma}_x \vect{w}$ | s⁻² · m² = m² s⁻² → 0.681 |
| $\sigma_v = (\vect{w}^\top \gmat{\Sigma}_x \vect{w})^{1/2}$ | ✓ 0.83 m s⁻¹ |
:::

### B2 · Mahalanobis distance and the χ² test (anomaly detection · QC)

Before assimilating an observation, an operational system asks whether it is plausible under the prior. The right yardstick is distance measured in the prior's own shape, not in metres. Hyperspectral anomaly detectors (RX) and Hotelling's $T^2$ use the same number.

:::{prf:definition}

$$
\delta^2 = (\vect{y} - \gvect{\mu}_x)^\top \gmat{\Sigma}_x^{-1} (\vect{y} - \gvect{\mu}_x)
$$

$$
\delta^2 \sim \chi^2_D \text{ if } \vect{y} \sim \mathcal{N}(\gvect{\mu}_x, \gmat{\Sigma}_x)
$$

**x**
: departure $\vect{y} - \gvect{\mu}_x$, m

**A**
: precision $\gmat{\Sigma}_x^{-1}$, m⁻²

**q**
: squared distance in standard deviations, —

**Eigen.** $\delta^2 = \sum_k z_k^2 / \sigma_k^2$: whiten each principal direction by its own standard deviation, then use Pythagoras. Its expectation is $D$, one unit per dimension.
:::

:::{note} Running example

$\delta^2 = 10.28$ (Parts 1 and 2), so $\delta = 3.21$. The 99 % point of $\chi^2_2$ is 9.21, and $P(\chi^2_2 > 10.28) = 0.006$. Euclidean distance in units of $\sigma_x$ is only 1.58. The pair passes a naive check and fails the correct one: flag it before it reaches A3's 2.6 m s⁻¹ jet.
:::

:::{admonition} Units check · Mahalanobis is dimensionless
:class: note

| Expression | Check |
|---|---|
| $(\vect{y} - \gvect{\mu}_x)^\top \gmat{\Sigma}_x^{-1} (\vect{y} - \gvect{\mu}_x)$ | m · m⁻² · m = — |
| $\delta^2$ | ✓ 10.28, compare with χ²₂ |
:::

### B3 · Gaussian log density and the GP likelihood (Bayesian ML · kernels)

Fitting a Gaussian-process kernel means maximising the log marginal likelihood of the data. Two terms compete: a quadratic form that rewards fitting the data and a log-determinant that penalises an over-flexible prior.

:::{prf:definition}

$$
\log \mathcal{N}(\vect{y}; \gvect{\mu}, \mat{K}) = -\frac{1}{2} (\vect{y} - \gvect{\mu})^\top \mat{K}^{-1} (\vect{y} - \gvect{\mu}) - \frac{1}{2} \log \vert \mat{K} \vert - \frac{D}{2} \log 2 \pi
$$

**x**
: residual $\vect{y} - \gvect{\mu}$, [y]

**A**
: inverse kernel matrix $\mat{K}^{-1}$ (plus noise on the diagonal), [y]⁻²

**q**
: data-fit term, —

**Eigen.** $\log \vert \mat{K} \vert = \sum_k \log \lambda_k$ is the log-volume of the prior ellipsoid. Shrinking $\ell$ raises the gradient-mode eigenvalue, which makes odd pairs cheaper in the data fit but costs volume.
:::

:::{note} Running example

With $\mat{K} = \gmat{\Sigma}_x$: fit term $-\frac{1}{2} \times 10.28 = -5.14$; volume term $-\frac{1}{2} \log (0.018 \times 0.002) = +5.12$; constant $-\log 2\pi = -1.84$. Total $\log p(\vect{y}) = -1.86$ (density in m⁻²). The data fit alone is paying for the gradient mode: a shorter $\ell$ would raise this likelihood.
:::

### B4 · EOFs and PCA: maximise the sandwich (climate modes · dimensionality reduction)

Empirical orthogonal functions ask which spatial pattern $\vect{w}$ carries the most variance. That is B1's sandwich, maximised over unit-length patterns. The answer is the leading eigenvector, and the variance is its eigenvalue.

:::{prf:definition}

$$
R(\vect{w}) = \frac{\vect{w}^\top \gmat{\Sigma}_x \vect{w}}{\vect{w}^\top \vect{w}}
$$

$$
\max_{\vect{w}} R(\vect{w}) = \lambda_1
$$

**x**
: a spatial pattern $\vect{w}$, —

**A**
: sample or prior covariance, [x]²

**q**
: variance carried by the pattern (Rayleigh quotient), [x]²

**Eigen.** EOF $k$ is $\vect{u}_k$; its explained-variance fraction is $\lambda_k / \sum_j \lambda_j$. Swapping $\vect{w}^\top \vect{w}$ for $\vect{w}^\top \mat{N} \vect{w}$ (a noise covariance) gives signal-to-noise EOFs, a generalised eigenproblem like A2.
:::

:::{note} Running example

EOF 1 is the mean mode, $0.018 / 0.020 = 90 \%$ of the variance; EOF 2 is the gradient mode, 10 %. Truncating to EOF 1 would throw away exactly the dynamics A3 cares about: the geostrophic velocity.
:::

### B5 · Valid covariances and kernels (kernel design · data assimilation)

A matrix can be a covariance only if every linear combination has non-negative variance. That is a statement about a quadratic form, for every possible $\vect{c}$. Positive-definite kernels are exactly the functions that make every Gram matrix pass this test.

:::{prf:definition}

$$
\vect{c}^\top \mat{K} \vect{c} \ge 0 \text{ for all } \vect{c} \in \mathbb{R}^D
$$

$$
\Leftrightarrow \lambda_k(\mat{K}) \ge 0 \text{ for all } k
$$

**x**
: any coefficient vector $\vect{c}$

**A**
: Gram matrix $K_{ij} = k(\vect{s}_i, \vect{s}_j)$

**q**
: variance of $\vect{c}^\top f$; also $\Vert f \Vert^2_{\mathcal{H}}$ for $f = \sum_i c_i k(\cdot, \vect{s}_i)$

**Eigen.** A negative eigenvalue names the direction where the "variance" goes negative. Hand-built correlation functions, localisation tapers and Schur products in ensemble DA must all be checked this way.
:::

:::{note} Running example

Claim $\rho = 1.2$ by mistake. The eigenvalues become $0.022$ and $-0.002 \ \mathrm{m^2}$, and $\operatorname{Var}(\eta_2 - \eta_1) = 0.01 + 0.01 - 2 \times 0.012 = -0.004 \ \mathrm{m^2}$. A Cholesky factorisation fails, which is the cheap test.
:::

(bg-quadratic-forms-opt)=
## Family C · optimisation and inference · Hessian in the middle: curvature, cost, information

Near any smooth minimum a cost looks like a bowl, so every second-order method is a quadratic form in disguise.

### C1 · Second-order Taylor expansion (optimisation · critical points)

Expand any smooth cost $\mathcal{J}$ around a point $\vect{x}_0$. The first-order term is a slope; the second-order term is a quadratic form in the step, with the Hessian in the middle.

:::{prf:definition}

$$
\mathcal{J}(\vect{x}_0 + \Delta \vect{x}) \approx \mathcal{J}(\vect{x}_0) + \nabla \mathcal{J}^\top \Delta \vect{x} + \frac{1}{2} \Delta \vect{x}^\top \mat{H} \Delta \vect{x}
$$

$$
H_{ij} = \frac{\partial^2 \mathcal{J}}{\partial x_i \partial x_j}
$$

$$
\Delta \vect{x}_\text{Newton} = -\mat{H}^{-1} \nabla \mathcal{J}
$$

**x**
: step $\Delta \vect{x}$, [x]

**A**
: Hessian $\mat{H}$, [J] [x]⁻²

**q**
: curvature contribution to the cost, [J]

**Eigen.** At a critical point ($\nabla \mathcal{J} = 0$) the table of Part 2 classifies it: all $\lambda_k > 0$ minimum, mixed saddle, all negative maximum. The condition number $\lambda_\text{max} / \lambda_\text{min}$ sets how slowly gradient descent zig-zags down a long valley.
:::

:::{note} Running example

The 3D-Var cost of C2 is exactly quadratic, so its Taylor series stops at this term and one Newton step from $\vect{x} = 0$ lands on the minimum. Its Hessian eigenvalues are $235$ and $1432 \ \mathrm{m^{-2}}$, condition number 6.1: an easy valley.
:::

### C2 · Least squares and 3D-Var (data assimilation · regression)

Variational assimilation balances two misfits: distance to the background, in the background's covariance, and distance to the observations, in theirs. Each is a Mahalanobis distance (B2), so the cost is a sum of two sandwiches.

::::{admonition} Model · 3D-Var as a MAP estimate
:class: tip

**1 · Joint**

$$
p(\vect{y}, \vect{x}; \gvect{\mu}_x, \gmat{\Sigma}_x, \mat{R}) = p(\vect{x}; \gvect{\mu}_x, \gmat{\Sigma}_x) p(\vect{y} \mid \vect{x}; \mat{R})
$$

**2 · Factorisation**

One state, one batch of observations; the joint above is already the factorisation.

**3 · Objective**

$$
\mathcal{J}(\vect{x}) = -\log p(\vect{x}; \gvect{\mu}_x, \gmat{\Sigma}_x) - \log p(\vect{y} \mid \vect{x}; \mat{R})
$$

$$
\hat{\vect{x}} = \mathrm{argmin}_{\vect{x}} \mathcal{J}(\vect{x})
$$

**4 · Assumptions**

:::{prf:assumption} A1 · Gaussian prior
:label: bg-quadratic-forms-a1

$$
p(\vect{x}) = \mathcal{N}(\vect{x}; \gvect{\mu}_x, \gmat{\Sigma}_x)
$$

*Breaks for skewed or bounded states; transform the variable first.*
:::

:::{prf:assumption} A2 · Linear observation, Gaussian error
:label: bg-quadratic-forms-a2

$$
p(\vect{y} \mid \vect{x}) = \mathcal{N}(\vect{y}; \mat{H} \vect{x}, \mat{R})
$$

*Breaks for nonlinear operators; 4D-Var or incremental Gauss–Newton re-linearises.*
:::

**5 · Result** *(uses [A1](#bg-quadratic-forms-a1), [A2](#bg-quadratic-forms-a2))*

$$
\mathcal{J}(\vect{x}) = \frac{1}{2} (\vect{x} - \gvect{\mu}_x)^\top \gmat{\Sigma}_x^{-1} (\vect{x} - \gvect{\mu}_x) + \frac{1}{2} (\vect{y} - \mat{H} \vect{x})^\top \mat{R}^{-1} (\vect{y} - \mat{H} \vect{x})
$$

$$
\mat{H}_\mathcal{J} = \gmat{\Sigma}_x^{-1} + \mat{H}^\top \mat{R}^{-1} \mat{H}
$$

$$
\hat{\vect{x}} = \gvect{\mu}_x + \gmat{\Sigma}_x \mat{H}^\top (\mat{H} \gmat{\Sigma}_x \mat{H}^\top + \mat{R})^{-1} (\vect{y} - \mat{H} \gvect{\mu}_x)
$$

$$
\hat{\gmat{\Sigma}}_x = \mat{H}_\mathcal{J}^{-1}
$$

The posterior precision is the Hessian of the cost: prior stiffness plus observation stiffness. Ordinary least squares is the case with no prior term, $\mat{H}_\mathcal{J} = \mat{H}^\top \mat{R}^{-1} \mat{H}$ (the normal equations).

**Where**

| Symbol | Meaning | Space | Unit |
|---|---|---|---|
| $\mat{H}$ | observation operator | $\mathbb{R}^{N_y \times D}$ | — |
| $\mat{R}$ | observation-error covariance | $\mathbb{R}^{N_y \times N_y}$ | m² |
| $\mat{H}_\mathcal{J}$ | Hessian of the cost = posterior precision | $\mathbb{R}^{D \times D}$ | m⁻² |
| $\hat{\vect{x}}, \hat{\gmat{\Sigma}}_x$ | analysis and its covariance | $\mathbb{R}^{D}$, $\mathbb{R}^{D \times D}$ | m, m² |
::::

:::{note} Running example

Keep only the first altimeter value: $y_1 = 0.15 \ \mathrm{m}$, $\mat{H} = [1, 0]$, $\mat{R} = 0.03^2 \ \mathrm{m^2}$. The Hessian adds $1111 \ \mathrm{m^{-2}}$ to the top-left entry only:

$$
\mat{H}_\mathcal{J} = \begin{bmatrix} 1388.9 & -222.2 \\ -222.2 & 277.8 \end{bmatrix} \mathrm{m^{-2}}
$$

Analysis $\hat{\vect{x}} = (0.138, 0.110) \ \mathrm{m}$: the unobserved point rises too, carried by the prior's off-diagonal. Posterior standard deviations $0.029$ and $0.064 \ \mathrm{m}$, down from 0.10. The cost falls from 12.5 at $\vect{x} = 0$ to 1.03.
:::

:::{admonition} Units check · Both terms of the cost
:class: note

| Expression | Check |
|---|---|
| $(\vect{x} - \gvect{\mu}_x)^\top \gmat{\Sigma}_x^{-1} (\vect{x} - \gvect{\mu}_x)$ | m · m⁻² · m = — |
| $(\vect{y} - \mat{H} \vect{x})^\top \mat{R}^{-1} (\vect{y} - \mat{H} \vect{x})$ | m · m⁻² · m = — |
| $\mathcal{J}(\hat{\vect{x}})$ | ✓ 1.03, dimensionless |
:::

### C3 · Fisher information and detection limits (retrievals · matched filters)

How well can a known signal shape be detected in correlated noise? The answer is a quadratic form of the signal with the noise precision: the squared signal-to-noise ratio of the best linear detector. Its inverse is the Cramér–Rao bound.

:::{prf:definition}

$$
\mathrm{SNR}^2 = \vect{s}^\top \gmat{\Sigma}^{-1} \vect{s}
$$

$$
\mathcal{I}(\theta) = \vect{J}^\top \gmat{\Sigma}^{-1} \vect{J}
$$

$$
\sigma_{\hat{\theta}} \ge \mathcal{I}(\theta)^{-1/2}
$$

**x**
: signal template $\vect{s}$, or Jacobian $\vect{J} = \partial \vect{y} / \partial \theta$

**A**
: noise or background precision $\gmat{\Sigma}^{-1}$

**q**
: Fisher information about $\theta$, [θ]⁻²

**Eigen.** Signals pointing along low-variance noise directions are easy to see. The methane matched filter's noise level $\sigma_{\hat{\alpha}} = (\vect{J}_h^\top \gmat{\Sigma}_y^{-1} \vect{J}_h)^{-1/2}$ is exactly this bound with 285 channels.
:::

:::{note} Running example

Two 5 cm signals of equal length, treating $\gmat{\Sigma}_x$ as the background noise. A uniform rise $\vect{s} = (0.05, 0.05) \ \mathrm{m}$ lies on the mean mode: $\mathrm{SNR} = 0.53$. A dipole $\vect{s} = (0.05, -0.05) \ \mathrm{m}$ lies on the gradient mode: $\mathrm{SNR} = 1.58$. Same size, three times as detectable.
:::

(bg-quadratic-forms-graph)=
## Family D · graphs, smoothness, dynamics · Laplacians and Lyapunov functions

### D1 · Dirichlet energy and the graph Laplacian (regularisation · spectral clustering · meshes)

To say a field should be smooth, penalise squared differences between neighbours. Collect the neighbours in a graph with edge weights $w_{ij}$ and the penalty becomes a quadratic form with the graph Laplacian. It is A2's stiffness matrix with the walls removed.

:::{prf:definition}

$$
\vect{x}^\top \mat{L} \vect{x} = \sum_{(i, j) \in \mathcal{E}} w_{ij} (x_i - x_j)^2
$$

$$
\mat{L} = \mat{D}_w - \mat{W}
$$

**x**
: a field on the nodes (pixels, mesh vertices, stations)

**A**
: graph Laplacian $\mat{L}$: degree matrix minus weight matrix

**q**
: roughness; on a regular grid the discrete $\int \vert \nabla x \vert^2 \mathrm{d}A$

**Eigen.** $\lambda_1 = 0$ with the constant vector: $\mat{L}$ is only semi-definite, a trough, so a smoothness penalty alone never pins the mean. The second eigenvector (Fiedler vector) splits the graph into two clusters; small eigenvectors are the smooth "Fourier modes" of a mesh.
:::

:::{note} Running example

Two nodes, one edge of weight $1 / \Delta s^2$: $\mat{L} = \frac{1}{\Delta s^2} \begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix}$. For $\vect{y}$ the penalty is $0.2^2 / 8000^2 = 6.25 \times 10^{-10}$, a slope of 2.5 cm per km. Its eigenvectors are again the mean mode (eigenvalue 0) and the gradient mode: the prior precision is exactly $222.2 \ \mathrm{m^{-2}}$ times this pattern plus $55.6 \ \mathrm{m^{-2}}$ on the diagonal: a smoothness penalty plus a term that pins the mean.
:::

### D2 · Lyapunov functions and stationary covariance (dynamical systems · control · OU processes)

To prove that a linear system $\dot{\vect{x}} = \mat{F} \vect{x}$ decays to zero, find a bowl $V(\vect{x}) = \vect{x}^\top \mat{P} \vect{x}$ that every trajectory rolls down. The same matrix equation, turned around, gives the stationary covariance of a noisy linear system.

:::{prf:definition}

$$
V(\vect{x}) = \vect{x}^\top \mat{P} \vect{x}
$$

$$
\dot{V} = \vect{x}^\top (\mat{F}^\top \mat{P} + \mat{P} \mat{F}) \vect{x}
$$

$$
\mat{F} \gmat{\Sigma}_\infty + \gmat{\Sigma}_\infty \mat{F}^\top + \mat{Q}_w = 0
$$

**x**
: state $\vect{x}$

**A**
: $\mat{P}$, positive definite

**q**
: a "distance to rest" that must decrease

**Eigen.** Stable if $\mat{F}^\top \mat{P} + \mat{P} \mat{F}$ is negative definite. LQR control chooses inputs to minimise the integral of $\vect{x}^\top \mat{Q} \vect{x} + \vect{u}^\top \mat{R}_u \vect{u}$: two more sandwiches.
:::

:::{note} Running example

Let anomalies relax as $\dot{\vect{x}} = -\vect{x} / \tau$ with $\tau = 10$ days, and take $\mat{P} = \gmat{\Sigma}_x^{-1}$. Then $\dot{V} = -2 V / \tau$: the odd pair's $V = 10.28$ falls to $1.39$ after 10 days. Driven by white noise $\mat{Q}_w = 2 \gmat{\Sigma}_x / \tau$, this Ornstein–Uhlenbeck process has $\gmat{\Sigma}_x$ as its stationary covariance.
:::

(bg-quadratic-forms-more)=
## Field guide · More sandwiches to spot

| Form | Field | $\vect{x}$ · $\mat{A}$ · answer |
|---|---|---|
| $\mathrm{d}s^2 = \mathrm{d}\vect{x}^\top \mat{G} \mathrm{d}\vect{x}$ | geometry, geodesy | coordinate step · metric tensor · squared arc length (on the sphere $\mat{G} = \operatorname{diag}(R^2 \cos^2 \phi, R^2)$) |
| $\vect{d}^\top \mat{S}^{-1} \vect{d}$ | Kalman filtering | innovation · innovation precision · normalised innovation squared, a filter-consistency test |
| $\vect{w}^\top \gmat{\Sigma} \vect{w}$ | finance | portfolio weights · return covariance · portfolio variance |
| $-\vect{s}^\top \mat{J}_c \vect{s}$ | statistical physics | spins ±1 · couplings · Ising energy; maximum cut on graphs |
| $\vect{c}^\top \mat{K} \vect{c}$ | kernel methods | weights · Gram matrix · squared RKHS norm, the kernel-ridge penalty |
| $\vect{\epsilon}^\top \mat{C}_\epsilon \vect{\epsilon}$ | continuum mechanics | strain (Voigt) · elasticity tensor · twice the strain-energy density |
| $\vect{x}^\top \mat{A} \vect{x} + \vect{b}^\top \vect{x} + c = 0$ | geometry | point · conic matrix · ellipses, parabolas, hyperbolas |
| $\vect{q}^\top \mat{W} \vect{k}$ | attention, cross-covariance | a bilinear form: two different vectors, so $\mat{W}$ need not be symmetric and has no level-set shape |

## Code sketch

Three ways to compute the same number, and the one to use. $\gmat{\Sigma}_x$ is the prior covariance, $\vect{y}$ the observed pair, $\mat{L}_c$ the lower Cholesky factor with $\gmat{\Sigma}_x = \mat{L}_c \mat{L}_c^\top$. Run as written: it prints 10.28 three times and 0.83.

```{code-block} text
  y          (D,)      m
  Σₓ         (D, D)    m²
   │
   ▼  Cholesky  Σₓ = L Lᵀ
  L          (D, D)    m
   │
   ▼  triangular solve  z = L⁻¹ y
  z          (D,)      —
   │
   ▼  zᵀ z
  δ²         ()        —
```

```{code-block} python
# Shapes: D = 2 state components (η₁, η₂)
# Units: [m] metres
import einx
import jax.numpy as jnp
import jax.scipy.linalg as jsl

sigma, rho = 0.10, 0.80
prior_cov = sigma**2 * jnp.array([[1.0, rho], [rho, 1.0]])  # (D, D) [m]²
obs = jnp.array([0.15, -0.05])                             # (D,) [m]

# today (einx)
# q = xᵀ A x = ∑ᵢ ∑ⱼ aᵢⱼ xᵢ xⱼ
def quad_form(x, a):
    return einx.dot("i, i j, j ->", x, a, x)               # (D,), (D, D) → ()

# today (jax)
# Σₓ = L Lᵀ
chol = jsl.cholesky(prior_cov, lower=True)                 # (D, D) [m]
# today (jax)
# z = L⁻¹ y
z = jsl.solve_triangular(chol, obs, lower=True)            # (D,) —
# today (einx)
# δ² = zᵀ z
maha2 = einx.dot("i, i ->", z, z)                          # () —  → 10.28

# today (jax)
# Σₓ = U Λ Uᵀ
lam, u = jnp.linalg.eigh(prior_cov)                        # (D,) [m]², (D, D) —
# today (einx)
# zₖ = uₖᵀ y
proj = einx.dot("i k, i -> k", u, obs)                     # (D,) [m]
# today (einx)
# δ² = ∑ₖ zₖ² / λₖ
maha2_eig = einx.sum("k ->", proj**2 / lam)                # () —  → 10.28

# naive: explicit inverse, fine for D = 2, never for a grid
# δ² = yᵀ Σₓ⁻¹ y
maha2_inv = quad_form(obs, jnp.linalg.inv(prior_cov))      # () —  → 10.28

# w = g / (f₀ Δs) · (−1, 1)
w = 9.81 / (9.4e-5 * 8e3) * jnp.array([-1.0, 1.0])        # (D,) [s⁻¹]
# σᵥ = (wᵀ Σₓ w)^½
sigma_v = jnp.sqrt(quad_form(w, prior_cov))               # () [m s⁻¹]  → 0.83
```

:::{caution} Watch out

Never form $\gmat{\Sigma}^{-1}$ to evaluate $\vect{y}^\top \gmat{\Sigma}^{-1} \vect{y}$ on a real grid. Factor once with Cholesky, solve the triangle, take $\vect{z}^\top \vect{z}$. It is cheaper, stays accurate when $\gmat{\Sigma}$ is ill-conditioned, and the factor also gives $\log \vert \gmat{\Sigma} \vert = 2 \sum_i \log L_{ii}$ for B3.
:::

## Every number on this page

One SSH pair, $\vect{y} = (0.15, -0.05) \ \mathrm{m}$, prior $\sigma_x = 0.10 \ \mathrm{m}$, $\rho = 0.80$, through each application.

| Card | Sandwich | Value | Unit |
|---|---|---|---|
| Part 1–2 | $\vect{y}^\top \gmat{\Sigma}_x^{-1} \vect{y}$ (0.28 mean + 10.00 gradient) | 10.28 | — |
| A3 | QG energy per unit mass, 96 % kinetic | 3.55 | m² s⁻² |
| A3 | implied geostrophic speed | 2.61 | m s⁻¹ |
| B1 | prior $\sigma_v$, correlated vs independent | 0.83 / 1.84 | m s⁻¹ |
| B2 | $\delta$, and Euclidean $\Vert \vect{y} \Vert / \sigma_x$ | 3.21 / 1.58 | — |
| B2 | $P(\chi^2_2 > \delta^2)$ | 0.006 | — |
| B3 | $\log \mathcal{N}(\vect{y}; 0, \gmat{\Sigma}_x)$ | −1.86 | log m⁻² |
| B4 | EOF 1 / EOF 2 variance share | 90 / 10 | % |
| B5 | $\operatorname{Var}(\eta_2 - \eta_1)$ with $\rho = 1.2$ | −0.004 | m² |
| C2 | analysis $\hat{\vect{x}}$ from $y_1$ alone | (0.138, 0.110) | m |
| C2 | posterior standard deviations | (0.029, 0.064) | m |
| C1 | Hessian eigenvalues | 235, 1432 | m⁻² |
| C3 | SNR, uniform vs dipole 5 cm signal | 0.53 / 1.58 | — |
| D1 | squared slope $(\eta_2 - \eta_1)^2 / \Delta s^2$ | 6.25 × 10⁻¹⁰ | — |
| D2 | $V$ after 10 days of relaxation | 1.39 | — |

---

Extends the one-page card "How to read xᵀAx like a champ" (linkedin.com/in/rajjoub) with fourteen worked applications. Mechanics numbers use 1 kg, 1 m, $k = 100 \ \mathrm{N \ m^{-1}}$; SSH numbers are illustrative but internally consistent and were computed, not estimated. Background: Strang, *Introduction to Linear Algebra* (symmetric matrices, positive definiteness); Rasmussen & Williams, *Gaussian Processes for Machine Learning* (B3, B5); Kalnay, *Atmospheric Modeling, Data Assimilation and Predictability* (C2); Vallis, *Atmospheric and Oceanic Fluid Dynamics* (A3); Goldstein, *Classical Mechanics* (A1, A2, A4). Code markers: `today (jax)`, `today (einx)` were run with the installed releases; the sketch prints the values shown.

:::{admonition} Sources and status
:class: dropdown

From the artifact "Quadratic Forms Field Guide", a GaussX primer, converted on 8 December 2026.

Every section of the page is here, in its order. Changed in conversion: the operator boxes became signature tables with the site's role colours, and the numbers inside each box are the box's own; the maths, rendered in the browser by MathJax, is MyST maths, without the sizing macros that break on a phone; the static figures are SVG files with the source's colours, light and dark; the interactive 2 × 2 lab is a figure fixed at its first preset, with its readout below it.

Not linked, because their pages are not on this site: nothing.
:::
