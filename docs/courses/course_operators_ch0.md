---
title: "Operator properties: reading the label of the plume operator"
subtitle: "GeoStack · Operators · chapter 0, built · 8 December 2026"
short_title: "0 · Operator properties, built"
description: "The second built chapter of the Operators course. It takes the chapter card for operator properties and reads six of them off one operator, the map from a field of methane sources to the column a satellite sees: linear, bounded, compact, equivariant, causal, random. Then it asks what they say about going backwards, from the column to the sources, with a notebook that runs on plumax and integrix."
label: "course-operators-ch0-built"
date: "2026-12-08"
keywords: ["operators", "ill-posed", "condition number", "singular values", "plume", "methane"]
numbering:
  figure: true
  table: true
  equation: true
  code: true
---

+++ {"part": "abstract"}

The second built chapter of the [Operators](#course-operators) course.
It takes the chapter card for [operator properties](#course-operators-ch0) and reads six of them off one operator, the map from a field of methane sources to the column a satellite sees: linear, bounded, compact, equivariant, causal, random.
Then it asks what they say about going backwards, from the column to the sources, with a notebook that runs on plumax and integrix.

+++

:::{important} TL;DR
- **An operator has a label,** and each line of it is a property you can check with a few lines of code.
- **The plume operator is linear in the sources and not in the wind.** Superposition holds to rounding; doubling the wind halves the column.
- **It is compact.** Its singular values decay, and below the size of a pixel they fall 14 orders of magnitude.
- **So the grid decides whether the way back is ill-posed.** With source cells as large as a pixel the condition number was 52. With cells of 40 m it was beyond what 64-bit floats can hold.
- **A field of sources and one source are different questions.** The field came back with 98 kg/h of noise in every cell. One source at a known place came back to 2.5 %.
- **Everything here was run**, on a steady Gaussian plume, with plumax 0.7.1 and integrix 0.0.17.
:::

(course-operators-ch0-built-where)=
## Where the chapter sits

The course's running example is the Permian plume: a hyperspectral scene comes in, an emission rate comes out.
In the [knowledge base](#design-knowledge-base) that problem is one sentence, *estimate the methane flux of a point source from one hyperspectral scene, given the wind*, and it parses into four clauses.

```text
hyperspectral scene
   │  retrieve the column
   ▼
column enhancement
   │  convert its units
   ▼
column mass
   │  mask the plume
   ▼
plume
   │  quantify the source      ← this chapter
   ▼
emission rate
```

[Chapter 1](#course-operators-ch1-built) built the first clause.
This chapter is about the last one, and it comes first in the course because it gives the words for judging every operator after it.
It serves stages 3 (air) and 5 (rate) of the running example: the air carries the methane from the source to the column, and the rate is what we want back.

The chapter card lists more than this page builds.
Spectra and normal modes, self-adjoint and positive operators, and Noether's link from symmetry to conservation are on the card and are not built here.

(course-operators-ch0-built-problem)=
## The problem: 400 rates, 2,500 columns

The last clause starts from a map of column mass: for each pixel, the kilograms of methane above each square metre of ground, over what would be there with no source.
It wants the rate of the source that made it.

Two versions of that question look alike and are not.
In the first, methane may leak from anywhere in a square of 1,200 m, cut into $N_x = 400$ cells of 60 m, and we want the rate of every cell.
In the second, there is one source, we know which cell it is in, and we want one number.

Both go through the same operator, the one that turns rates into columns.
This chapter reads that operator's label first, and then goes backwards.

The symbols of this chapter, each with its shape and units:

$\vect{x} \in \mathbb{R}^{N_x}$
: The rates of the source cells, $x_j = Q_j$ in kg/s.

$\vect{y} \in \mathbb{R}^{N_y}$
: The column mass at the $N_y = 2{,}500$ pixels, in kg/m².

$\mathcal{G}$ and $\mat{G} \in \mathbb{R}^{N_y \times N_x}$
: The plume operator and its matrix, in s/m². Column $j$ of $\mat{G}$ is the plume of a source of 1 kg/s in cell $j$.

$\vect{g} \in \mathbb{R}^{N_y}$
: One column of $\mat{G}$: the plume of the one source whose cell is known.

$\gvect{\varepsilon} \in \mathbb{R}^{N_y}$
: The noise of the column, white, with standard deviation $\sigma_\varepsilon$ in kg/m².

$U$, a scalar
: The wind speed, in m/s.

$\sigma_k$, $\vect{u}_k \in \mathbb{R}^{N_y}$, $\vect{v}_k \in \mathbb{R}^{N_x}$
: The singular values of $\mat{G}$, largest first, in s/m², with the pattern of columns and the pattern of sources that belong to each.

$\kappa$, a scalar
: The condition number, $\sigma_1$ over the smallest singular value.

(course-operators-ch0-built-operator)=
## The operator

A source that emits steadily into a steady wind leaves a plume that no longer changes.
Seen from above, each metre of that plume holds the same mass, $Q / U$: what the source emits in the time the wind takes to cross a metre.
Across the wind the mass is spread as a Gaussian whose width $w$ grows with the distance $d$ downwind:

$$
G_{ij} = \frac{1}{U} \frac{1}{\sqrt{2\pi} w(d_{ij})} \exp\left(-\frac{c_{ij}^2}{2 w(d_{ij})^2}\right)
$$ (eq-course-operators-ch0-built-kernel)

for a pixel downwind of the source, $d_{ij} > 0$, and $G_{ij} = 0$ otherwise.
Here $d_{ij}$ and $c_{ij}$ are the distances from source cell $j$ to pixel $i$ along and across the wind, in metres.
The width follows a power law, $w(d)^2 = w_0^2 + w_\text{ref}^2 (d / d_\text{ref})^{2b}$, with $w_0$ the width at the source, $w_\text{ref} = 150$ m the width at $d_\text{ref} = 1{,}000$ m, and $b = 0.9$.

The scene is then a sum over the source cells, plus noise:

$$
\vect{y} = \mat{G} \vect{x} + \gvect{\varepsilon}
$$ (eq-course-operators-ch0-built-model)

Three assumptions are inside [](#eq-course-operators-ch0-built-kernel), and each one is a line of the label further down.

:::{prf:assumption} A passive tracer
:label: asm-course-operators-ch0-built-passive
The methane does not change the air that carries it, so the plumes of two sources add.
:::

:::{prf:assumption} A steady plume
:label: asm-course-operators-ch0-built-steady
The source and the wind have been constant for longer than the air takes to cross the scene.
:::

:::{prf:assumption} A uniform wind
:label: asm-course-operators-ch0-built-uniform
The wind has one speed and one direction over the whole scene.
:::

(course-operators-ch0-built-label)=
## Reading the label

Six properties, each with its definition, what it buys, and what the run measured for $\mathcal{G}$.

### Linear

:::{prf:definition} Linear operator
:label: def-course-operators-ch0-built-linear
$\mathcal{A}$ is linear when $\mathcal{A}(a \vect{x}_1 + b \vect{x}_2) = a \mathcal{A}\vect{x}_1 + b \mathcal{A}\vect{x}_2$ for all inputs $\vect{x}_1$, $\vect{x}_2$ and all numbers $a$, $b$.
:::

Linearity is what lets a matrix stand for the operator, and with it every tool of [chapter 1](#course-operators-ch1-built).
It holds here because of [](#asm-course-operators-ch0-built-passive).
The run checked it on two random fields of sources: the two sides differ by $6 \times 10^{-16}$ of their size, which is rounding.

Linear in what, though, is part of the label.
$\mathcal{G}$ is linear in the rates and not in the wind: with twice the wind the column was half as large, where a linear map would have doubled it.
An operator can be linear in one argument and not in another, and the argument we want back decides how hard the way back is.

### Bounded

:::{prf:definition} Bounded operator
:label: def-course-operators-ch0-built-bounded
$\mathcal{A}$ is bounded when there is a number $\Vert \mathcal{A} \Vert$, its norm, with $\Vert \mathcal{A}\vect{x} \Vert \le \Vert \mathcal{A} \Vert \Vert \vect{x} \Vert$ for every input.
For a matrix the smallest such number is the largest singular value, $\sigma_1$.
:::

A bounded operator cannot turn a small change of its input into a large change of its output, so the forward problem is safe.
Here $\sigma_1 = 0.090$ s/m².
Of 2,000 random changes to the sources, none was stretched by more than 0.20 of that, and the median was 0.10; the pattern $\vect{v}_1$ was stretched by exactly $\sigma_1$.
The bound is reached by one pattern, and most patterns are far from it.

### Compact

A matrix is always bounded, so for a matrix the interesting question is the opposite one: how small can $\Vert \mat{G}\vect{x} \Vert$ be for an input of size one?
An operator between functions is compact when it can be approached as closely as we like by operators of finite rank, and then its singular values go to zero [@hansen2010].
A compact operator loses things: there are inputs it shrinks almost to nothing.

For a matrix the sign of this is how the singular values behave as the grid is refined.
[](#fig-course-operators-ch0-built-spectrum) and [](#tbl-course-operators-ch0-built-resolution) show it for five grids of source cells over the same square.

### Equivariant

:::{prf:definition} Equivariant under shifts
:label: def-course-operators-ch0-built-equivariant
Write $\mathcal{S}_a$ for the shift of a field by the vector $a$.
$\mathcal{A}$ is equivariant under shifts when $\mathcal{A}\mathcal{S}_a = \mathcal{S}_a\mathcal{A}$: shifting the input and then applying the operator gives the same as applying it and then shifting the output.
:::

An equivariant operator is known everywhere once it is known for one source: every column of $\mat{G}$ is the same plume, moved.
That is 2,500 numbers in place of a million, and it makes the operator a convolution.
It holds here because of [](#asm-course-operators-ch0-built-uniform), and the run found no difference at all between the plume of a moved source and the moved plume.

Then the run let the wind turn across the scene, by 10° for every 600 m of crosswind distance.
Two sources five cells apart along the wind and three across then see winds 3° apart, and the moved plume differed from the true one by 20 % of its size.
A symmetry is a property of the operator and of the conditions together.

### Causal

A causal operator lets nothing act on what came before it.
In a steady plume the order is the order along the wind: a source changes nothing upwind of itself.
In [](#eq-course-operators-ch0-built-kernel) that is the condition $d_{ij} > 0$.
The run found 41 % of the entries of $\mat{G}$ to be pairs with the pixel upwind of the source, and every one of them is exactly zero.

Ordered along the wind, such a matrix is triangular in blocks, and that is what lets a transport model march downwind and never look back.

### Random

Nobody knows the wind exactly, so nobody knows $\mathcal{G}$ exactly: each possible wind is one operator, and what we hold is a distribution over operators.
The run drew 512 winds, 20 % apart in speed and 10° apart in direction (one standard deviation each), and applied each to the same source.

**The spread goes straight into the answer.** The total mass over the scene varied by 19 % from draw to draw, as the speed did, because the column goes as $1 / U$.

**The mean operator is not the operator at the mean wind.** The mean of the 512 columns differed from the column at the mean wind by 28 % of its size.
On the axis, 1,020 m downwind, it was 0.66 of it: averaging over directions widens the plume.
The mean mass was 1.07 times the mass at the mean wind, of which 1.05 is the mean of $1 / U$ being larger than one over the mean of $U$.

(course-operators-ch0-built-inverse)=
## Going backwards

The label was read on the forward operator.
What we want is the way back, and three questions decide whether it exists in any useful sense.

:::{prf:definition} Well-posed problem (Hadamard)
:label: def-course-operators-ch0-built-hadamard
The problem of finding $\vect{x}$ from $\vect{y}$ is well-posed when a solution exists, there is only one, and it changes little when $\vect{y}$ changes little.
It is ill-posed when any of the three fails.
:::

With more pixels than source cells and a matrix of full rank, least squares gives one answer for every scene, so the first two hold.
The third is where a compact operator fails.
Least squares is

$$
\hat{\vect{x}} = \sum_{k=1}^{N_x} \frac{\vect{u}_k^\top \vect{y}}{\sigma_k} \vect{v}_k
$$ (eq-course-operators-ch0-built-lsq)

and every term divides by a singular value.

:::{prf:theorem} What least squares does to noise
:label: thm-course-operators-ch0-built-noise
Under [](#eq-course-operators-ch0-built-model) with white noise of standard deviation $\sigma_\varepsilon$, the estimate [](#eq-course-operators-ch0-built-lsq) is unbiased and its expected squared error is

$$
\mathbb{E} \Vert \hat{\vect{x}} - \vect{x} \Vert^2 = \sigma_\varepsilon^2 \sum_{k=1}^{N_x} \frac{1}{\sigma_k^2}
$$ (eq-course-operators-ch0-built-noise)
:::

:::{prf:proof}
Put [](#eq-course-operators-ch0-built-model) into [](#eq-course-operators-ch0-built-lsq).
Since $\vect{u}_k^\top \mat{G} = \sigma_k \vect{v}_k^\top$, the signal gives back $\vect{x}$, and the noise leaves $\hat{\vect{x}} - \vect{x} = \sum_k (\vect{u}_k^\top \gvect{\varepsilon} / \sigma_k) \vect{v}_k$.
The $\vect{u}_k$ are orthonormal and the noise is white, so the numbers $\vect{u}_k^\top \gvect{\varepsilon}$ are uncorrelated, each with variance $\sigma_\varepsilon^2$.
The $\vect{v}_k$ are orthonormal too, so the squared error is the sum of the squared coefficients.
:::

The sum is dominated by the smallest singular values, which is why the condition number $\kappa = \sigma_1 / \sigma_{N_x}$ is the number to look at first.

**One source at a known place** is the same formula with one column.
The matrix is $\vect{g}$, its only singular value is $\Vert \vect{g} \Vert$, and its condition number is 1:

$$
\hat{Q} = \frac{\vect{g}^\top \vect{y}}{\vect{g}^\top \vect{g}}
$$ (eq-course-operators-ch0-built-one)

with standard deviation $\sigma_\varepsilon / \Vert \vect{g} \Vert$.
It is the matched filter of [chapter 1](#course-operators-ch1-built) again, with white noise in place of a covariance.

(course-operators-ch0-built-names)=
## The names, and what they hide

The knowledge base's method for this clause asks the one-number question.
It is the integrated mass enhancement [@varon2018], and it gets its number with no plume model at all: the mass in a mask, the length of the mask, and the wind.
The block below is generated from its entries, so it cannot drift from them.

```{include} shared/kb/ime_flux.md
```

(course-operators-ch0-built-build)=
## Build

::::{exercise} Build
:label: course-operators-ch0-built-build-step
:nonumber:
Build the plume operator as a matrix with plumax and integrix, take its singular values, and compare the condition number for a field of sources and for one source at a known cell.
::::

::::{solution} course-operators-ch0-built-build-step
:class: dropdown
The symbols are those of [the problem](#course-operators-ch0-built-problem).
The notebook runs these lines, with array conversions added, at the pins in the Sources box.

```{code-block} python
:caption: The plume operator, its singular values and two condition numbers.
:label: code-course-operators-ch0-built-build

# Shapes: N_x = 400 source cells; N_y = 2,500 pixels

# today (plumax)
# r(d, c) = exp(−c² / 2w²) / (√(2π) w) for d > 0, averaged across a pixel   [m⁻¹]
plume = ColumnPlume(initial_width=pixel_size / np.sqrt(12.0), pixel_size=pixel_size)

# today (plumax)
# G(x, x_s) = r(x; geometry moved to x_s) / U   [s m⁻²]
kernel = ColumnPlumeKernel(plume, geometry, wind_speed=wind_speed)

# today (functax)
# source cells with weights of one, so the values at the cells are rates x_j
# (N_x, 2), (N_x,)
rule = Rule(cell_xy, jnp.ones(num_cells))

# today (integrix)
# (𝒢x)_i = ∑_j G_ij x_j   [kg m⁻²]
# (N_x,) → (N_y,)
plume_operator = green_operator(kernel, rule, pixel_xy)

# today (lineax)
# 𝒢 as a matrix: column j is the plume of 1 kg s⁻¹ in cell j   [s m⁻²]
# → (N_y, N_x)
green = plume_operator.operator().as_matrix()

# σ₁ ≥ σ₂ ≥ …   [s m⁻²]
# (N_y, N_x) → (N_x,)
singular_values = jnp.linalg.svd(green, compute_uv=False)

# κ = σ₁ / σ_min for the field of sources   [–]
# → ()
condition_field = singular_values[0] / singular_values[-1]

# g = 𝒢 e_j: one source at a known cell is a single column, and κ = 1
# (N_y, N_x) → (N_y,)
known = green[:, source_cell]

# Q̂ = gᵀ y / gᵀ g   [kg s⁻¹]
# (N_y,), (N_y,) → ()
rate = (known @ scene) / (known @ known)
```
::::

(course-operators-ch0-built-results)=
## What the run shows

The scene is 50 by 50 pixels of 60 m, with a wind of 4 m/s along the first axis.
The one source emits 0.3 kg/s (1,080 kg/h).
Its plume peaks at 1,559 ppm m, 14 times the noise of a pixel, which is the 110 ppm m that the chapter 1 run measured for its matched filter.

### The singular values

:::{figure} ../images/operators_ch00_operator_properties/spectrum.svg
:label: fig-course-operators-ch0-built-spectrum
:alt: Three panels. The first plots singular values against their index on logarithmic axes for five grids; all are flat near 0.01 to 0.1 for the first few hundred, and the two finest grids then fall almost vertically by 14 orders of magnitude. The second is a map of a source pattern that is positive on one side of the wind axis and negative on the other. The third is a map of a checkerboard pattern that changes sign from each cell to the next.

The singular values of the plume operator for five grids of source cells, and two source patterns of the 20 by 20 grid.
The scene sees a smooth pattern well; it sees a checkerboard worst.
:::

:::{list-table} The same square of sources at five resolutions. "Seen" counts the source patterns that move the column by more than the noise of one pixel when their size is the source's rate.
:label: tbl-course-operators-ch0-built-resolution
:header-rows: 1

* - Cell (m)
  - Unknowns
  - $\kappa$
  - Seen
* - 240
  - 25
  - 6.9
  - 25
* - 120
  - 100
  - 22
  - 100
* - 60
  - 400
  - 52
  - 400
* - 40
  - 900
  - over $10^{16}$
  - 450
* - 30
  - 1,600
  - over $10^{16}$
  - 479
:::

Down to the size of a pixel the condition number grows slowly and stays small.
Below it the singular values fall to the rounding level of 64-bit floats: of the 900 patterns of the 40 m grid, 776 are told apart numerically, and 450 by a scene with this noise.
Going from 900 unknowns to 1,600 adds 700 unknowns and 29 patterns the scene can see.

This is what compact means in practice.
The operator smooths, a pixel averages, and what is finer than both is gone.
The grid of unknowns decides whether the way back is ill-posed, and a grid as coarse as the pixels is itself a way of making it well-posed.

### Three ways back

:::{figure} ../images/operators_ch00_operator_properties/inversion.svg
:label: fig-course-operators-ch0-built-inversion
:alt: Three panels. The first is a map of the least-squares estimate of the source field: one cell near the true source is dark red at 0.3 and the rest is speckled noise. The second is a map of the truncated estimate: a red streak along the wind through the source, four times weaker. The third plots error against the number of patterns kept; the curve stays near one, dips slightly near 114 and rises to 1.8, far above a horizontal line at 0.025 for one source at a known cell.

One scene, inverted for a field of sources with all 400 patterns and with the best number of them, and the error of both against the number of patterns kept.
The cross marks the true source.
:::

**The field, by least squares.** The source cell came back at 1.01 of its true rate on average, with noise in all 400 cells: 0.027 kg/s in each, which is 98 kg/h.
Added over the cells, that noise is 1.81 times the size of the true field, and [](#eq-course-operators-ch0-built-noise) predicts 1.82.
Nothing went wrong numerically, with $\kappa = 52$.
The field is the wrong thing to ask for when only one cell emits: 399 of the 400 answers are noise.

**The field, truncated.** Keeping only the first $k$ patterns removes the noisiest terms of [](#eq-course-operators-ch0-built-lsq).
The best was $k = 114$, with an error of 0.92, where answering zero everywhere scores 1.00.
Truncation keeps the smooth patterns, and a point source is not smooth: [](#fig-course-operators-ch0-built-inversion) shows it smeared along the wind, with its largest cell at 0.26 of the true rate.

**One source at a known cell.** [](#eq-course-operators-ch0-built-one) returned 0.999 of the true rate on average over 64 scenes, with a spread of 2.5 %, as $\sigma_\varepsilon / \Vert \vect{g} \Vert$ predicts.

**The total, from the field.** The sum of the 400 least-squares rates was 0.992 of the true rate, with a spread of 5.7 %.
The field is poor and its sum is good: the sum is one number, and it lies mostly along patterns the scene sees well.
[](#ex-course-operators-ch0-built-total) derives the spread.

### Two one-number estimates

The mass-enhancement method of the knowledge base was run on the same 64 scenes, with a mask of the 227 pixels where the noise-free plume is above the noise of a pixel, 2,100 m long.

**Its spread was 2.4 %,** the same as the fitted amplitude's 2.5 %.
Adding up the mask is as precise here as fitting the plume.

**Its mean was 0.806 of the true rate.** The mask holds 0.807 of the plume's mass over its length, and the estimate is the true rate times that fraction.
This is the bias the knowledge base already records for the method, 13 to 21 % low on its own scenario, and it is why the original method calibrates an effective wind speed.

The two estimates read different labels.
The fit trusts the whole of [](#eq-course-operators-ch0-built-kernel): the widths, the direction, the place of the source.
The mass enhancement trusts one line of it, that a steady plume holds $Q / U$ per metre, and pays with a bias it has to calibrate away.

(course-operators-ch0-built-exercises)=
## Exercises

::::{exercise} The total is well-posed
:label: ex-course-operators-ch0-built-total
Show that the sum of the least-squares rates, $\hat{T} = \vect{1}^\top \hat{\vect{x}}$ with $\vect{1} \in \mathbb{R}^{N_x}$ the vector of ones, has variance $\sigma_\varepsilon^2 \sum_k (\vect{1}^\top \vect{v}_k)^2 / \sigma_k^2$.
Why can it be small when [](#eq-course-operators-ch0-built-noise) is large?
::::

::::{solution} ex-course-operators-ch0-built-total
:class: dropdown
From the proof of [](#thm-course-operators-ch0-built-noise), $\hat{\vect{x}} - \vect{x} = \sum_k (\vect{u}_k^\top \gvect{\varepsilon} / \sigma_k) \vect{v}_k$.
Multiply by $\vect{1}^\top$:

$$
\hat{T} - T = \sum_k \frac{\vect{1}^\top \vect{v}_k}{\sigma_k} \vect{u}_k^\top \gvect{\varepsilon}
$$

The numbers $\vect{u}_k^\top \gvect{\varepsilon}$ are uncorrelated with variance $\sigma_\varepsilon^2$, so the variance of the sum is the sum of the squared weights times $\sigma_\varepsilon^2$.

The weight of pattern $k$ is how much of the vector of ones lies along it.
The vector of ones is as smooth as a field can be, and the patterns with small $\sigma_k$ change sign from cell to cell, so their weights are small where $1 / \sigma_k$ is large.
In the run the formula gives a spread of 6.6 % of the rate, and 64 scenes gave 5.7 %.
::::

::::{exercise} A penalty in place of a cut
:label: ex-course-operators-ch0-built-ridge
Truncation multiplies term $k$ of [](#eq-course-operators-ch0-built-lsq) by one or zero.
Multiply it by $\sigma_k^2 / (\sigma_k^2 + \lambda^2)$ instead, find the best $\lambda$ on the notebook's 64 scenes, and compare with the 0.92 of the best cut.
Which prior on the sources does this factor come from?
::::

::::{exercise} A field that is smooth
:label: ex-course-operators-ch0-built-smooth
Replace the one source by a field that varies slowly over the square, with the same total rate.
Plot the error against the number of patterns kept again.
Where is the best $k$ now, and what does that say about when truncation is the right tool?
::::

::::{exercise} Use the symmetry
:label: ex-course-operators-ch0-built-convolution
Under a uniform wind every column of $\mat{G}$ is one plume, moved.
Apply $\mathcal{G}$ to a field of sources as a convolution with that one plume, check it against the matrix, and time both.
Then repeat with the turning wind of the notebook and measure the error.
::::

::::{exercise} The wrong wind
:label: ex-course-operators-ch0-built-wind
Fit the one source with [](#eq-course-operators-ch0-built-one), using a plume $\vect{g}$ computed for a wind 10° off the true direction, and then for a speed 20 % too high.
Which error biases the rate more, and which of the two does the mass-enhancement method share?
::::

::::{exercise} March downwind
:label: ex-course-operators-ch0-built-causal
Order the source cells and the pixels by their position along the wind and plot which entries of $\mat{G}$ are not zero.
Use the block-triangular shape to solve for the sources one row of cells at a time, starting upwind.
How does the error grow from row to row?
::::

(course-operators-ch0-built-gave-back)=
## What the chapter gave back

Building the chapter changed the knowledge base it was built from.

**`steady_mass_balance`: what it hides, added.** The step said nothing of the mass and the length having to cover the same stretch of plume. The run shows the estimate is the true rate times the fraction of the plume's mass in the mask.

**Three steps: a TeX notation.** `masked_sum`, `extent_along_direction` and `steady_mass_balance` had their equations only in Unicode.

It also corrects the chapter card.

**"Recovering a field of sources is ill-posed" depends on the grid.** The card says it without a condition. With source cells as large as a pixel the condition number was 52 and the field came back, noisy. It is below the pixel that the singular values collapse.

Three things the chapter needed and the knowledge base does not have.

**The properties.** Linear, bounded, compact, equivariant, causal and random are what this chapter teaches, and none is an entry. A strategy cannot say that it needs a linear operator, or that it uses a symmetry.

**The other answer to this clause.** A field of sources by regularised least squares is a method for *quantify the source*, and the base has only the two that return one number.

**A plume model as a noun.** The fitted amplitude needs $\vect{g}$, the plume of a unit source. Nothing in the base stands for a forward model that a method takes as input.

:::{admonition} Sources and status
:class: dropdown
Built on 8 December 2026 from the chapter card [0 · Operator properties](#course-operators-ch0) and from the knowledge base's entries `ime_flux`, `masked_sum`, `extent_along_direction` and `steady_mass_balance`.
The block under "The names, and what they hide" is generated by `python -m geokb fragment ime_flux`; a test in `knowledge/tests` fails if it is out of date.

Every number, table and figure comes from `notebooks/courses/operators_ch00_operator_properties.py`, which writes `docs/images/operators_ch00_operator_properties/results.json`.
It was run with plumax 0.7.1 (commit `2a337fc`), integrix 0.0.17 (commit `c035e9d`), functax 0.0.18 (commit `ea7f2bf`) and JAX 0.11.0 in 64-bit floats.
Every number is fixed by the seeds.

The plume is a steady Gaussian column plume in a uniform wind, with no turbulence and no meander, and the noise is white.
The numbers say how this operator behaves; they do not say how well it describes a real plume.
The condition numbers and the count of patterns seen depend on the pixel size, the widths of the plume and the noise, and the 60 m at which the collapse starts is this scene's pixel size.
The mass-enhancement estimate uses the knowledge base's notation, with the downwind extent of the mask as its length, and a mask drawn from the noise-free plume; plumax's `IMEEstimate` was not run here.

Not built from the card: spectra and normal modes, self-adjoint and positive operators, Noether's link from symmetry to conservation, and the machine-learning reading of the chapter.
Of the exercises, only the answer to the first was run.
:::
