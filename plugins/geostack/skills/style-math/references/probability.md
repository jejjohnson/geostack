# Probability, distributions and stochastic processes

Densities, conditioning, expectations, distribution functions and extremes, and continuous-time processes.

The symbols themselves (letter, shape, units, code name, what papers write, what never to write) are symbol entries in jejjohnson/geoknowledge, listed on the [Notation page](https://jejjohnson.github.io/geoknowledge/notation) under Probability, Extremes and Stochastic processes; this file keeps only the rules for writing them. Where the two disagree, the entries win.

## Probability

→ The symbols: [Notation page](https://jejjohnson.github.io/geoknowledge/notation), or `python -m geokb symbol <letter or words>`.

- The semicolon means the same thing in densities as in functions, $`f(\mathbf{x}; \boldsymbol{\theta})`$ and $`\mathcal{J}(\mathbf{x}; \boldsymbol{\theta})`$: a fixed argument, not a random one.
- Conditioning uses `\mid`, never a bare `|`, which also splits GitHub table cells. KL uses `\Vert`, never `\|`.
- A density value is not a probability and can exceed 1: for $`y \sim \mathcal{N}(0, 0.1^2)`$, $`p(0) \approx 3.99`$ while $`\mathbb{P}(y > 0) = 0.5`$.
- The second argument of $`\mathcal{N}`$ is a variance or covariance, never a standard deviation.
- A random variable and its value share one symbol; capitals stay reserved for stacked samples.
- Operators on random variables are blackboard bold: $`\mathbb{E}`$, $`\mathbb{V}`$, $`\mathbb{P}`$, $`\mathbb{H}`$, $`\mathbb{I}`$. The only other blackboard letters are the number sets $`\mathbb{R}`$, $`\mathbb{N}`$, $`\mathbb{Z}`$, $`\mathbb{C}`$, so $`\mathbb{C}`$ is never covariance; a cross-covariance is the named $`\boldsymbol{\Sigma}_{xy}`$.
- Name the distribution of every expectation in its subscript. Prefer a named covariance ($`\boldsymbol{\Sigma}_x`$) over $`\mathbb{V}[\mathbf{x}]`$ once it exists.

```math
\mathcal{L}_\text{ELBO}(\boldsymbol{\theta}, \boldsymbol{\nu}) = -\mathbb{E}_{q(\mathbf{z} \mid \mathbf{x}; \boldsymbol{\nu})}\left[\log p(\mathbf{x} \mid \mathbf{z}; \boldsymbol{\theta})\right] + \mathrm{KL}[q(\mathbf{z} \mid \mathbf{x}; \boldsymbol{\nu}) \Vert p(\mathbf{z})]
```

## Distributions and statistics

These rules hold for any distribution; extremes are one variant. Classic parameter letters are allowed under the per-page rules of `geoscience.md`, as named components of $`\boldsymbol{\theta}`$.

→ The symbols: [Notation page](https://jejjohnson.github.io/geoknowledge/notation), or `python -m geokb symbol <letter or words>`.

- $`y'`$ is a dummy draw from the same distribution. The CDF is italic with arguments, so it is never read as the matrix $`\mathbf{F}`$.
- Survival is never `\bar{F}`, which reads as a sample average; the standard normal density is never $`\phi`$, which is a basis function.
- Families: $`\mathcal{N}`$ and $`\mathcal{GP}`$ are calligraphic; every other family is upright, $`\mathrm{Gamma}(a, b)`$, $`\mathrm{Poisson}(\rho)`$, $`\mathrm{GEV}(\mu, \sigma, \xi)`$.

**Extremes.**

→ The symbols: [Notation page](https://jejjohnson.github.io/geoknowledge/notation), or `python -m geokb symbol <letter or words>`.

```math
\hat{y}_R = F^{-1}(1 - 1/R; \hat{\boldsymbol{\theta}}) = \hat{\mu} + \frac{\hat{\sigma}}{\hat{\xi}} \left[ \left( -\log(1 - 1/R) \right)^{-\hat{\xi}} - 1 \right]
```

Here $`\hat{\boldsymbol{\theta}} = (\hat{\mu}, \hat{\sigma}, \hat{\xi})`$ are fitted GEV parameters, $`R`$ is in years and $`\hat{y}_R \in \mathbb{R}`$ has the units of $`y`$; the form holds for $`\hat{\xi} \neq 0`$.

## Stochastic processes

→ The symbols: [Notation page](https://jejjohnson.github.io/geoknowledge/notation), or `python -m geokb symbol <letter or words>`.

- The drift keeps the dynamics letter $`f`$. Stratonovich integrals are marked $`\circ \mathrm{d}\mathbf{b}(t)`$; Itô is the default.
- The kernel always has two arguments and the index $`k`$ never has any.
- $`p_t`$ is declared as the density at time $`t`$. A learned score is a map with a word label, never $`\mathbf{s}_\theta`$, which reads as a coordinate.
- The intensity is $`\rho`$ (Møller and Waagepetersen) because $`\lambda`$ is wavelength. On physics pages $`\rho`$ may also be air density (`geoscience.md`); a page uses one meaning.

### Linear SDEs and state-space GPs

A linear time-invariant SDE carries a $`\text{c}`$ subscript (continuous time), so the discretised transition keeps $`\mathbf{F}_t`$ ($`\mathbf{F}_\text{c}`$, $`\mathbf{L}_\text{c}`$, $`\boldsymbol{\Sigma}_b`$ and $`\boldsymbol{\Sigma}_{\eta,\text{c}}`$ are entries).

→ The symbols: [Notation page](https://jejjohnson.github.io/geoknowledge/notation), or `python -m geokb symbol <letter or words>`.

- A steady state takes $`\infty`$ in the time slot: $`\boldsymbol{\Sigma}_{x,\infty}`$, $`\mathbf{G}_\infty`$; its other intermediates take word labels ($`\boldsymbol{\Sigma}_{\text{pred},\infty}`$).
- The lag-one cross-covariance of a chain is the off-diagonal block $`[\boldsymbol{\Sigma}_x]_{t+1,t}`$, mirroring the precision blocks $`[\boldsymbol{\Lambda}_x]_{t,t}`$ and $`[\boldsymbol{\Lambda}_x]_{t+1,t}`$.
- Intermediates of a recursion with no role of their own take word labels in the subscript: $`\boldsymbol{\Sigma}_{\text{back},t}`$, $`\boldsymbol{\Sigma}_{\text{lin},t}`$; $`\boldsymbol{\Sigma}_{h,t} = \mathrm{Cov}[h(\mathbf{x}_t)]`$ names the function it belongs to.

### Information form, sites and natural gradients

→ The symbols: [Notation page](https://jejjohnson.github.io/geoknowledge/notation), or `python -m geokb symbol <letter or words>`.
