---
title: "Linear structure: the matched filter as a whitened projection"
subtitle: "GeoStack · Operators · chapter 1, built · 8 December 2026"
short_title: "1 · Linear structure, built"
description: "The first built chapter of the Operators course. It takes the chapter card for linear structure and adds what a card cannot hold: the derivation of the matched filter as a weighted least-squares fit, the three properties that make it linear structure (an adjoint, a projection, one solve), a notebook that runs it on radtrax, and exercises drawn from what the method's name hides."
label: "course-operators-ch1-built"
date: "2026-12-08"
keywords: ["operators", "matched filter", "projection", "adjoint", "methane"]
numbering:
  figure: true
  table: true
  equation: true
  code: true
---

+++ {"part": "abstract"}

The first built chapter of the [Operators](#course-operators) course.
It takes the chapter card for [linear structure](#course-operators-ch1) and adds what a card cannot hold: the derivation of the matched filter as a weighted least-squares fit, the three properties that make it linear structure (an adjoint, a projection, one solve), a notebook that runs it on radtrax, and exercises drawn from what the method's name hides.

+++

:::{important} TL;DR
- **The matched filter is one linear map per pixel:** subtract the background mean, take a dot product with one precomputed vector, divide by one number.
- **It is a least-squares fit**, weighted by the background covariance, of the amount of a known signature. Nothing else is assumed to derive it.
- **It is an oblique projection** onto the signature. The background decides the direction it projects along.
- **Solve once, never invert:** one factorisation gives the vector every pixel needs. On 14,400 pixels and 85 bands that is 73 times fewer multiplications than carrying each pixel through the inverse.
- **The name hides two choices.** Taking the background from the pixels that hold the plume cost 25 to 30 % of the plume's mass here, at every source rate. Assuming every pixel is as bright as the mean cost another 22 % the other way.
- **Everything here was run**, on a synthetic scene, with radtrax 0.2.1.
:::

(course-operators-ch1-built-where)=
## Where the chapter sits

The course's running example is the Permian plume: a hyperspectral scene comes in, an emission rate comes out.
In the [knowledge base](#design-knowledge-base) that problem is one sentence, *estimate the methane flux of a point source from one hyperspectral scene, given the wind*, and it parses into four clauses.

```text
hyperspectral scene
   │  retrieve the column      ← this chapter
   ▼
column enhancement
   │  convert its units
   ▼
column mass
   │  mask the plume
   ▼
plume
   │  quantify the source
   ▼
emission rate
```

This chapter builds the first clause, with the method the stack selects for it: the matched filter [@thompson2015].
It serves stages 4 (satellite) and 5 (rate) of the course's running example.

The chapter card lists more than this page builds.
Decompositions (LU, QR, eigen, SVD), constraint projections, Krylov solves and log-determinants are on the card and are not built here; this page builds the matched filter and the three ideas it needs.

(course-operators-ch1-built-problem)=
## The problem: one pixel, 85 numbers

An imaging spectrometer gives every pixel a spectrum: here $N_b = 85$ radiances between 2,100 and 2,450 nm, where methane absorbs.
A scene is $N_y = 14{,}400$ such pixels.

Most of what makes one pixel's spectrum differ from the next is the ground: soil, vegetation, a road.
Methane changes a spectrum by a fraction of a percent, in a pattern that is known beforehand.
The question for each pixel is how much of that known pattern its spectrum holds.

:::{list-table} The symbols of this chapter, with their shapes.
:label: tbl-course-operators-ch1-built-symbols
:header-rows: 1

* - Symbol
  - Shape
  - Meaning
  - Units
* - $\vect{y}$
  - $\mathbb{R}^{N_b}$
  - the spectrum of one pixel
  - radiance
* - $\gvect{\mu}_y$
  - $\mathbb{R}^{N_b}$
  - the mean spectrum of the background
  - radiance
* - $\gmat{\Sigma}_y$
  - $N_b \times N_b$
  - the covariance of the background's spectra
  - radiance squared
* - $\vect{s}$
  - $\mathbb{R}^{N_b}$
  - the unit absorption: the fraction of light each band loses per unit of methane
  - $(\text{ppm m})^{-1}$
* - $\vect{t}$
  - $\mathbb{R}^{N_b}$
  - the target: the change in radiance per unit of methane
  - radiance per ppm m
* - $\vect{w}$
  - $\mathbb{R}^{N_b}$
  - the whitened target
  - $(\text{radiance} \cdot \text{ppm m})^{-1}$
* - $\alpha$, $\hat{\alpha}$
  - scalar
  - the column enhancement of methane in the pixel, and its estimate
  - ppm m
:::

(course-operators-ch1-built-derive)=
## Deriving the filter

### The model

Light that crosses a layer holding a column $\alpha$ of methane is dimmed band by band, following Beer and Lambert:

$$
\vect{y} = \vect{y}_0 \odot \exp(-\vect{s} \alpha) + \gvect{\varepsilon}
$$ (eq-course-operators-ch1-built-beer)

where $\vect{y}_0 \in \mathbb{R}^{N_b}$ is what the pixel would have shown with no plume, $\odot$ multiplies band by band, and $\gvect{\varepsilon} \in \mathbb{R}^{N_b}$ is the instrument's noise.

Three assumptions turn this into something linear.

:::{prf:assumption} A thin plume
:label: asm-course-operators-ch1-built-thin
The plume absorbs little in every band, $s_b \alpha \ll 1$, so the exponential is replaced by its first two terms.
:::

:::{prf:assumption} A Gaussian background
:label: asm-course-operators-ch1-built-gauss
With no plume, a pixel's spectrum is a draw from one Gaussian, $\vect{y}_0 + \gvect{\varepsilon} \sim \mathcal{N}(\gvect{\mu}_y, \gmat{\Sigma}_y)$: the ground's variety and the noise are folded into one covariance.
:::

:::{prf:assumption} One target for every pixel
:label: asm-course-operators-ch1-built-target
The signal is computed at the mean spectrum, as if every pixel were as bright as the average one.
:::

With [](#asm-course-operators-ch1-built-thin) the plume subtracts $\vect{y}_0 \odot \vect{s} \alpha$, and with [](#asm-course-operators-ch1-built-target) that is $\gvect{\mu}_y \odot \vect{s} \alpha$.
So the target is

$$
\vect{t} = -\gvect{\mu}_y \odot \vect{s}
$$ (eq-course-operators-ch1-built-target)

and the model of one pixel is a straight line in $\alpha$:

$$
\vect{y} = \gvect{\mu}_y + \alpha \vect{t} + \gvect{\eta}
$$ (eq-course-operators-ch1-built-model)

with $\gvect{\eta} \sim \mathcal{N}(\vect{0}, \gmat{\Sigma}_y)$ the background's departure from its mean.

### The fit

The most likely $\alpha$ under [](#eq-course-operators-ch1-built-model) minimises the misfit, weighted by how much the background varies in each direction:

$$
\mathcal{J}(\alpha) = (\vect{r} - \alpha \vect{t})^\top \gmat{\Sigma}_y^{-1} (\vect{r} - \alpha \vect{t})
$$ (eq-course-operators-ch1-built-cost)

Here $\vect{r} = \vect{y} - \gvect{\mu}_y \in \mathbb{R}^{N_b}$ is the pixel's departure from the mean.
The cost is a parabola in $\alpha$, so its minimum is where its slope is zero:

$$
\frac{\mathrm{d}\mathcal{J}}{\mathrm{d}\alpha} = -2 \vect{t}^\top \gmat{\Sigma}_y^{-1} (\vect{r} - \alpha \vect{t}) = 0
$$

Solving for $\alpha$ gives the matched filter.

:::{prf:theorem} The matched filter
:label: thm-course-operators-ch1-built-mf
Under [](#eq-course-operators-ch1-built-model), the estimate of the enhancement and its error variance are

$$
\hat{\alpha} = \frac{\vect{t}^\top \gmat{\Sigma}_y^{-1} (\vect{y} - \gvect{\mu}_y)}{\vect{t}^\top \gmat{\Sigma}_y^{-1} \vect{t}}
$$ (eq-course-operators-ch1-built-mf)

$$
\sigma_\alpha^2 = \frac{1}{\vect{t}^\top \gmat{\Sigma}_y^{-1} \vect{t}}
$$ (eq-course-operators-ch1-built-noise)
:::

The variance follows from $\hat{\alpha}$ being linear in $\vect{r}$, whose covariance is $\gmat{\Sigma}_y$.

**Units check.**
The numerator is radiance per ppm m, over radiance squared, times radiance: $(\text{ppm m})^{-1}$.
The denominator is radiance per ppm m, squared, over radiance squared: $(\text{ppm m})^{-2}$.
Their ratio is in ppm m, as an enhancement should be.

**Numbers check.**
On the scene of this chapter, $1 / \sqrt{\vect{t}^\top \gmat{\Sigma}_y^{-1} \vect{t}}$ is 110.7 ppm m.
The spread of the filter's output over a second scene with no plume and fresh noise is 111.5 ppm m.

(course-operators-ch1-built-structure)=
## Why this is linear structure

The estimate looks like a formula.
The chapter's point is that it is an operator with three properties, and each one is something you can check and use.

### It has an adjoint

Write $\vect{w}$ for the solution of $\gmat{\Sigma}_y \vect{w} = \vect{t}$.
The filter is then the linear map

$$
\mathcal{A}\vect{r} = \frac{\vect{w}^\top \vect{r}}{\vect{w}^\top \vect{t}}
$$

from a spectrum in $\mathbb{R}^{N_b}$ to a number.
Its adjoint goes the other way, from a number $\beta$ to a spectrum:

$$
\mathcal{A}^{*}\beta = \frac{\beta \vect{w}}{\vect{w}^\top \vect{t}}
$$

:::{prf:definition} Adjoint
:label: def-course-operators-ch1-built-adjoint
The adjoint $\mathcal{A}^{*}$ of a linear map $\mathcal{A}$ is the map for which $\langle \mathcal{A}\vect{r}, \beta \rangle = \langle \vect{r}, \mathcal{A}^{*}\beta \rangle$ for every $\vect{r}$ and $\beta$.
For a matrix it is the transpose.
:::

The adjoint says which parts of a spectrum the estimate listens to: $\vect{w}$, and nothing else.
It is also what a gradient needs: the sensitivity of anything computed from $\hat{\alpha}$ to the spectrum comes back through $\mathcal{A}^{*}$.

### It is a projection

Put the estimate back into the model and you get the part of the spectrum the filter explains:

$$
\mat{P} = \frac{\vect{t} \vect{w}^\top}{\vect{w}^\top \vect{t}}
$$ (eq-course-operators-ch1-built-proj)

so that $\mat{P} \vect{r} = \vect{t} \hat{\alpha}$.
$\mat{P} \in \mathbb{R}^{N_b \times N_b}$ is a projection: applying it twice changes nothing, $\mat{P}^2 = \mat{P}$, and it leaves the target alone, $\mat{P}\vect{t} = \vect{t}$.

It is not an orthogonal projection.
An orthogonal projection onto $\vect{t}$ would use $\vect{t}$ itself in place of $\vect{w}$ and would drop a perpendicular onto the target.
This one projects *along* the directions the background makes likely: what it throws away, $(\mat{I} - \mat{P})\vect{r}$, satisfies $\vect{w}^\top (\mat{I} - \mat{P}) \vect{r} = 0$.
That is why it is called oblique, and it is the whole trick: a bright road changes many bands at once in a way $\gmat{\Sigma}_y$ has seen, so the filter projects along it and the road does not look like methane.

### It needs one solve

Everything above uses $\gmat{\Sigma}_y^{-1}$ only through $\vect{w}$.
So the inverse is never formed: the covariance is factorised once, as $\gmat{\Sigma}_y = \mat{L}\mat{L}^\top$ with $\mat{L}$ lower triangular (Cholesky), and two triangular solves give $\vect{w}$.
After that each pixel costs one dot product.

:::{list-table} What each way of applying the filter costs, for $N_y$ pixels and $N_b$ bands.
:label: tbl-course-operators-ch1-built-cost
:header-rows: 1

* - Way
  - Multiplications
  - On this scene
* - form $\gmat{\Sigma}_y^{-1}$ and carry every pixel through it
  - $N_y N_b^2$
  - $1.04 \times 10^{8}$
* - solve once for $\vect{w}$, then one dot product per pixel
  - $N_b^3 / 3 + N_y N_b$
  - $1.43 \times 10^{6}$
:::

(course-operators-ch1-built-names)=
## The names, and what they hide

"Matched filter" is a name for two steps, and the knowledge base keeps what the name does not say.
The block below is generated from its entries, so it cannot drift from them.

```{include} shared/kb/matched_filter.md
```

(course-operators-ch1-built-build)=
## Build

::::{exercise} Build
:label: course-operators-ch1-built-build-step
:nonumber:
Write the matched filter as a whitened projection with lineax, check it against radtrax, check $\langle \mathcal{A}\vect{r}, \beta \rangle = \langle \vect{r}, \mathcal{A}^{*}\beta \rangle$, and time it against the dense version.
::::

::::{solution} course-operators-ch1-built-build-step
:class: dropdown
The symbols are those of [](#tbl-course-operators-ch1-built-symbols).
The notebook runs these lines, with array conversions added, at the pins in the Sources box.

```{code-block} python
:caption: The matched filter as linear structure.
:label: code-course-operators-ch1-built-mf
# Shapes: H × W = 120 × 120 pixels; N_b = 85 bands; N_clear plume-free pixels

# today (radtrax)
# μ_y = (1/N) Σ_i y_i   [radiance]
# (1, N_clear, N_b) → (N_b,)
background_mean = background.estimate_mean(cube[clear][None, :, :])

# today (radtrax)
# Σ_y = (1/(N−1)) Σ_i (y_i − μ_y)(y_i − μ_y)ᵀ   [radiance²]
# (1, N_clear, N_b) → (N_b, N_b) operator
covariance_op = background.estimate_cov_empirical(
    cube[clear][None, :, :], background_mean
)

# user
# t = −μ_y ⊙ s   [radiance (ppm m)⁻¹]
# (N_b,) → (N_b,)
target = -background_mean * unit_absorption

# today (lineax)
# Σ_y as an operator with a solve, never an explicit inverse
# (N_b, N_b) operator
background_op = lx.MatrixLinearOperator(covariance, lx.positive_semidefinite_tag)

# today (lineax)
# w = Σ_y⁻¹ t   [(radiance ppm m)⁻¹]
# (N_b,) → (N_b,)
solution = lx.linear_solve(background_op, target, solver=lx.Cholesky())
whitened = solution.value

# r = y − μ_y   [radiance]
# (H, W, N_b) → (H, W, N_b)
anomaly = cube - background_mean

# α̂ = wᵀ r / wᵀ t   [ppm m]
# (H, W, N_b) → (H, W)
normalisation = jnp.dot(whitened, target)
enhancement = einx.dot("h w b, b -> h w", anomaly, whitened) / normalisation

# today (radtrax)
# the same filter by the linked code   [ppm m]
# (H, W, N_b) → (H, W)
enhancement_radtrax = core.apply_image(cube, background_mean, covariance_op, target)

# ⟨A r, β⟩ = ⟨r, A* β⟩   [–]
# → ()
forward = jnp.dot(whitened, spectrum) / normalisation
backward = number * whitened / normalisation
mismatch = forward * number - jnp.dot(spectrum, backward)
```
::::

(course-operators-ch1-built-run)=
## What the run shows

The scene is synthetic: three kinds of ground mixed across 120 by 120 pixels of 30 m, a Gaussian plume from a source of 500 kg/h in a wind of 3 m/s, Beer–Lambert absorption as in [](#eq-course-operators-ch1-built-beer), and white noise at a signal-to-noise ratio of 300.
The plume peaks at 2,836 ppm m.

:::{figure} ../images/operators_ch01_linear_structure/scene.svg
:label: fig-course-operators-ch1-built-scene
:alt: Three panels. The true enhancement is a narrow plume widening to the right from a source on the left. The matched filter's map shows the same plume on a noisy background. The third panel plots the target and the whitened target against wavelength; the target is smooth and negative where methane absorbs, the whitened target oscillates.

The true enhancement, the filter's estimate of it, and the two vectors of the filter.
The whitened target is not the target: it gives weight to the bands that separate methane from the ground.
:::

### The filter, and its three properties

:::{list-table} The build step, in numbers.
:label: tbl-course-operators-ch1-built-checks
:header-rows: 1

* - Check
  - Result
* - largest difference from radtrax's `apply_image`
  - 0 ppm m
* - noise predicted by [](#eq-course-operators-ch1-built-noise), and measured on a second scene
  - 110.7 and 111.5 ppm m
* - adjoint: $\langle \mathcal{A}\vect{r}, \beta \rangle - \langle \vect{r}, \mathcal{A}^{*}\beta \rangle$
  - $2.9 \times 10^{-11}$
* - projection: $\mat{P}^2 - \mat{P}$, relative to $\mat{P}$
  - $1.1 \times 10^{-15}$
* - projection keeps the target: $\mat{P}\vect{t} - \vect{t}$, relative to $\vect{t}$
  - $6.3 \times 10^{-16}$
* - projection is oblique: $\mat{P} - \mat{P}^\top$, relative to $\mat{P}$
  - 1.0
* - dense way against one solve, median of 30 runs
  - 3.2 ms against 0.7 ms
:::

Two of these are less tidy than the theory.

**The timing gap is smaller than the count.**
[](#tbl-course-operators-ch1-built-cost) predicts 73 times fewer multiplications; the measured gap was between five and eight times over the runs that built this page.
The count is right and the clock disagrees with it at this size, which is itself the lesson: an operation count orders methods, and only a measurement prices them.

**An inverse was as accurate as a solve here.**
The card's pitfall is "an inverse where a solve belongs".
On this covariance, with a condition number of $1.9 \times 10^{5}$, the vector from an explicit inverse satisfies $\gmat{\Sigma}_y \vect{w} = \vect{t}$ to $3.5 \times 10^{-12}$ and the one from the Cholesky solve to $2.2 \times 10^{-12}$.
So at 85 bands the reason to solve is cost and structure, not accuracy; that changes as the covariance gets larger or worse conditioned, which this page did not test.

### What the names hide, measured

**One target for every pixel.**
With the background taken from plume-free pixels, the filter returned 1.22 times the plume's true mass.
The cause is [](#asm-course-operators-ch1-built-target): the plume lies over ground brighter than average, so its signal $-\vect{y}_0 \odot \vect{s} \alpha$ is larger than the target assumes.
The gain this predicts, $\vect{w}^\top (\vect{y}_0 \odot \vect{s}) / \vect{w}^\top (\gvect{\mu}_y \odot \vect{s})$ averaged over the plume, is 1.23.
Dividing each estimate by the pixel's brightness relative to the mean, $\vect{y}^\top \gvect{\mu}_y / \gvect{\mu}_y^\top \gvect{\mu}_y$, brings the ratio to 0.99.
The rest of this section uses that correction.

**Where the background comes from.**
Nobody knows beforehand which pixels are free of plume.
[](#tbl-course-operators-ch1-built-hidden) takes the mean, the covariance, or both from every pixel instead, plume included.

:::{list-table} Retrieved mass over true mass in the plume's footprint, a tenth of the scene, averaged over eight draws of the noise.
:label: tbl-course-operators-ch1-built-hidden
:header-rows: 1

* - Source rate
  - Neither contaminated
  - Mean
  - Covariance
  - Both
* - 100 kg/h
  - 1.01
  - 0.89
  - 0.84
  - 0.75
* - 500 kg/h
  - 1.02
  - 0.89
  - 0.83
  - 0.74
* - 2,000 kg/h
  - 1.00
  - 0.87
  - 0.81
  - 0.73
* - 8,000 kg/h
  - 1.00
  - 0.87
  - 0.74
  - 0.70
* - 500 kg/h, one kind of ground everywhere
  - 1.01
  - 0.88
  - 1.00
  - 0.88
:::

The spread over the eight draws is 0.10 at 100 kg/h and 0.02 or less above it, so the first row is known to about 0.03.

:::{figure} ../images/operators_ch01_linear_structure/hidden_background.svg
:label: fig-course-operators-ch1-built-hidden
:alt: Four lines against source rate on a log axis from 100 to 8,000 kg/h. The line for mean and covariance from plume-free pixels stays at 1. The line for a contaminated mean stays near 0.88. The line for a contaminated covariance falls from 0.84 to 0.74. The line for both falls from 0.75 to 0.70.

The loss barely depends on how strong the source is.
:::

Three things in this table are worth a second look.

1. **The loss is a fraction, not a threshold.** A plume of 100 kg/h loses as much of itself as one of 8,000 kg/h. "A strong plume contaminates the background" is the usual warning, and it is not what happens here.
2. **A contaminated mean subtracts the scene's average plume.** The mean of the enhancement over the scene is 0.125 of its mean over the footprint, and the loss is 0.11 to 0.13.
3. **A contaminated covariance costs nothing by itself.** With one kind of ground everywhere, the covariance from every pixel gives 1.00. The loss in the other rows comes from the plume lying over one kind of ground more than another: the filter then cannot tell part of the plume from the ground under it.

The third point has an exact reason, which is [](#ex-course-operators-ch1-built-rank-one).

(course-operators-ch1-built-exercises)=
## Exercises

Each exercise changes one of the choices the names hide.
None of their answers is given as a number, because none was run for this page.

::::{exercise} A signal in the covariance that changes nothing
:label: ex-course-operators-ch1-built-rank-one
Suppose the plume adds exactly $v \vect{t}\vect{t}^\top$ to the covariance, with $v > 0$ the variance of the enhancement over the scene.
Show that the estimate [](#eq-course-operators-ch1-built-mf) does not change.
::::

::::{solution} ex-course-operators-ch1-built-rank-one
:class: dropdown
Write $\gmat{\Sigma}' = \gmat{\Sigma}_y + v \vect{t}\vect{t}^\top$ and $q = \vect{t}^\top \gmat{\Sigma}_y^{-1} \vect{t}$.
The Sherman–Morrison formula gives

$$
\gmat{\Sigma}'^{-1} \vect{t} = \gmat{\Sigma}_y^{-1}\vect{t} - \frac{v \gmat{\Sigma}_y^{-1}\vect{t} q}{1 + v q} = \frac{\vect{w}}{1 + v q}
$$

The new whitened target is the old one times a number.
That number appears in the numerator and the denominator of the estimate and cancels.
So a plume that is unrelated to the ground cannot bias the filter through the covariance; only a plume that varies together with the ground can, which is the last row of [](#tbl-course-operators-ch1-built-hidden).
::::

::::{exercise} Take the background in passes
:label: ex-course-operators-ch1-built-passes
The entry sets `background_passes: 3`: estimate the background, mask the pixels more than two noise widths above zero, and estimate again.
Add the passes to `retrieve` in the notebook and fill a fifth column of [](#tbl-course-operators-ch1-built-hidden).
How much of the lost mass comes back, and at which source rates?
::::

::::{exercise} A covariance from few pixels
:label: ex-course-operators-ch1-built-shrink
Estimate the covariance from 200 plume-free pixels in place of all of them, once with `estimate_cov_empirical` and once with `estimate_cov_shrunk`.
Compare the noise of the filter with [](#eq-course-operators-ch1-built-noise) in both cases.
What does the condition number do, and does the inverse still match the solve?
::::

::::{exercise} The adjoint from autodiff
:label: ex-course-operators-ch1-built-vjp
Get $\mathcal{A}^{*}\beta$ from `jax.vjp` of the filter and compare it with $\beta \vect{w} / \vect{w}^\top \vect{t}$.
Then take the gradient of the plume's total mass with respect to the scene, and say in one sentence what the map of that gradient shows.
::::

::::{exercise} A brighter pixel
:label: ex-course-operators-ch1-built-bright
Replace [](#asm-course-operators-ch1-built-target) by a target for each pixel, $\vect{t}_i = -\vect{y}_i \odot \vect{s}$.
What does that do to the cost of [](#tbl-course-operators-ch1-built-cost), and why is the brightness correction of the previous section so much cheaper?
::::

(course-operators-ch1-built-kb)=
## What the chapter gave back

Building the chapter changed the knowledge base it was built from.

:::{list-table} Changes to the entries that came out of this chapter.
:label: tbl-course-operators-ch1-built-kb
:header-rows: 1

* - Entry
  - Change
  - Why
* - `matched_filter`
  - what it hides, rewritten
  - it said a strong signal in the statistics shrinks every estimate; the run shows a fixed fraction at every strength, and none from the covariance when the plume is unrelated to the ground
* - `linear_amplitude_fit`
  - what it hides, added
  - one target for every pixel returned 1.22 times the true mass over bright ground
* - the two above and `sample_mean_covariance`
  - a TeX notation
  - a course page shows equations, and the entries had them only in Unicode
:::

Three things the chapter needed and the knowledge base does not have.

- **The ideas.** The adjoint, the projection and the factorisation are what this chapter teaches, and none is an entry. The base has methods and no entry for a property of an operator.
- **The setting it names and nothing checks.** `background_passes: 3` is a setting of `matched_filter`; no clause, test or run uses it.
- **A correction as a step.** The brightness correction is one more step of the method, and the entry has two.

:::{admonition} Sources and status
:class: dropdown
Built on 8 December 2026 from the chapter card [1 · Linear structure](#course-operators-ch1) and from the knowledge base's entries `matched_filter`, `sample_mean_covariance` and `linear_amplitude_fit`.
The block under "The names, and what they hide" is generated by `python -m geokb fragment matched_filter`; a test in `knowledge/tests` fails if it is out of date.

Every number, table and figure comes from `notebooks/courses/operators_ch01_linear_structure.py`, which writes `docs/images/operators_ch01_linear_structure/results.json`.
It was run with radtrax 0.2.1 (tag `v0.2.1`, commit `f460144`), lineax 0.1.1 and JAX 0.11.0 in 64-bit floats.
The knowledge base's links to radtrax are pinned to another commit, `2b0a2dd`, so the line numbers in the generated block are that commit's.
The two timings change from run to run and from machine to machine; every other number is fixed by the seed.

The scene is synthetic, and so is its methane spectrum: the 2.3 μm band of the spectrum the radtrax notebooks share, scaled to a band-averaged cross-section of 5 m²/kg so that the filter's noise is near 100 ppm m.
Shapes, ratios and the direction of each bias carry over to a real scene; the magnitudes are this scene's.
In particular the 22 % from brightness and the 25 to 30 % from the background depend on where this plume lies on this ground.

Not built from the card: the decompositions other than Cholesky, constraint projections, Krylov solves, log-determinants, and the machine-learning reading of the chapter.
The exercises' answers were not run.
:::
