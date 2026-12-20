---
name: style-math
description: Eman's maths notation standard for GitHub Markdown, MyST, mkdocs and Unicode in code — symbols with shapes, bold vs italic, kind-named macros, variable roles (x, y, z, u, θ), role-and-subscript names (Σ_x, K_XX, 𝒥, ℒ), vocabularies, and per-topic rules from probability to neural operators. Use whenever writing or reviewing maths in his notes, docs, issues or docstrings.
---

# Maths notation standard

Draft 2 · 19 Nov 2026 · built round by round with Eman; GitHub inline maths is in the backtick form throughout.

Maths reads the same in every output format: the letter says what kind of object a symbol is, the subscript says which variable it belongs to, and every symbol comes with its shape.
This file holds the principles, the macros and the roles in short; the symbols themselves are entries in jejjohnson/geoknowledge (step 0 below), and each topic's rules for writing them are in `references/`.
How a symbol becomes a variable name or a dim name in code is in `style-python` (§3 and §6), and pseudocode is in `style-code-sketch`; neither is repeated here.

## How to use it

0. Before picking a letter, look it up. The house notation is one `symbol` entry per symbol in jejjohnson/geoknowledge, and every letter is in one tab-separated line per symbol at <https://raw.githubusercontent.com/jejjohnson/geoknowledge/main/docs/design/notation.tsv> (columns `id, unicode, latex, name, topic, object, shape, units, code, meaning, papers, never, decided`). Fetch it and search the `unicode`, `latex` and `papers` columns for a letter, `name` and `meaning` for words. In a geoknowledge checkout, `python -m geokb symbol <letter or words>` does the same search, ranked: `a`, `Σ_x`, `kappa`, `B` (the letter papers use for Σ_x), `condition number`. The same entries are on the [Notation page](https://jejjohnson.github.io/geoknowledge/notation). Where this skill and the entries disagree, the entries win.
1. Write with the macros, giving every symbol its shape.
2. Check the file against the standard and the target renderer. The scripts are in this skill's `scripts/` folder; `<skill folder>` below is the base directory given when the skill loads. Each script declares its dependencies (cyclopts, loguru, pyyaml) inline, so `uv run` installs them; plain `python` works only where they are already installed:

```bash
uv run <skill folder>/scripts/check_math.py notes.md --target myst
```

3. For GitHub, run the expander, then check again. It expands the macros and rewrites every inline `$…$` in the backtick form, without which Markdown pairs the underscores of two expressions as emphasis and both are lost. Run it on a file written without macros too:

```bash
uv run <skill folder>/scripts/expand_macros.py body.md
```

```bash
uv run <skill folder>/scripts/check_math.py body.md --target github
```

4. For a MyST or mkdocs project, install the macros once with `scripts/emit_macros.py` (`references/targets.md`).

The checker cannot see shapes, roles or one-meaning-per-page; review those by hand with the checklist.

## 1. Principles

1. **Every symbol has a shape.** Give it next to every equation, as `\mathbf{x} \in \mathbb{R}^{D_x}` or in a shape list below the block. Name each dimension once per page.
2. **Bold follows the shape.** Scalars are plain italic, vectors and matrices are bold, sets are never bold. A single-test-point GP mean $`\mu_*`$ is a scalar, so it is not bold.
3. **One letter per role.** The letter names the kind of object (covariance, kernel, cost); the subscript names the variable it belongs to. A letter is never reused for a second role on the same page.
4. **Position, not knowledge, decides the letter.** In $`\mathbf{y} = f(\mathbf{x})`$, $`\mathbf{x}`$ is the input and $`\mathbf{y}`$ the output whether $`\mathbf{x}`$ is known (regression) or inferred (inversion). The prose says which.
5. **Write macros, not styles.** Use the kind-named macros in MyST and mkdocs; GitHub gets the expanded form.

## 2. Bold style and macros

Latin vectors and matrices are upright bold (`\mathbf`); Greek ones are bold italic (`\boldsymbol`).
This is the Rasmussen & Williams and Bishop convention.

| Kind | Latin | Greek | Renders |
| --- | --- | --- | --- |
| vector | `\vect{x}` | `\gvect{\mu}` | $`\mathbf{x}`$, $`\boldsymbol{\mu}`$ |
| matrix | `\mat{K}` | `\gmat{\Sigma}` | $`\mathbf{K}`$, $`\boldsymbol{\Sigma}`$ |
| operator name | `\op{diag}` | — | $`\mathrm{diag}`$ |
| scalar | `x` | `\sigma` | $`x`$, $`\sigma`$ |

Each kind needs two macros because KaTeX, which MyST's book theme uses, cannot bold both alphabets with one definition.
`\vect{\mu}` and `\mathbf{\theta}` render unbolded; the checker flags both.
Never use `\bm` (MathJax rejects it) or `\operatorname` (GitHub rejects it).

## 3. Variable roles

Every role, with its letter, shape and where it is known, is a symbol entry, listed on the [Notation page](https://jejjohnson.github.io/geoknowledge/notation) under Roles (coordinates, geometries, fields, vectors, stacks, other roles). In short: $`\mathbf{x}`$ input or state, $`\mathbf{y}`$ output or observations, $`\mathbf{z}`$ latent, $`\mathbf{u}`$ exogenous input (covariate, forcing or control; never inferred), $`\boldsymbol{\theta}`$ parameters (constant; hyperparameters are named components), $`\boldsymbol{\nu}`$ variational or encoder parameters, $`\boldsymbol{\varepsilon}`$ observation noise, $`\boldsymbol{\eta}`$ model noise, $`\hat{\mathbf{y}}_*`$ a prediction; a hand-set value is a word-labelled constant ($`c_\text{infl}`$).

**Coordinates** (N21). Position $`\mathbf{s}`$ with components $`s_\text{lon}`$, $`s_\text{lat}`$ and $`s_\text{alt}`$ (atmosphere) or $`s_\text{depth}`$ (ocean), never $`z`$; time $`t`$; wavelength $`\lambda`$; spectroscopic wavenumber $`\tilde{\nu}`$ (cm⁻¹); microwave frequency $`\nu_\text{freq}`$ (GHz); Fourier wavenumber $`\kappa`$ and angular frequency $`\omega`$. A page with a spectrum writes positions $`s_\text{lon}`$, $`s_\text{lat}`$ in the maths too, so $`\lambda`$ stays wavelength; only a page with no spectrum (geophysical fluid dynamics, spherical harmonics) keeps $`\lambda`$, $`\phi`$ for longitude and latitude (N1).

**Geometries and fields** (N20). The general domains are $`\Omega`$ (space), $`\mathcal{T}`$ (time), $`\mathcal{S}`$ (spectrum) and $`\mathcal{P}`$ (vertical levels). Any role can be a field, written with its arguments only, $`x(\mathbf{s}, t)`$, and declared with where it is known ($`\mathbf{s} \in \Omega_x`$, $`t \in \mathcal{T}_x`$); each entry's "known on" says which. A vector is its field sampled on its geometry, $`\mathbf{x}_t = x(\mathbf{S}_x, t)`$; a gridded state stacks its variables, $`\mathbf{x} = [\mathbf{x}_v]_{v \in \mathcal{V}_x}`$. Because the geometries differ, a map between roles changes the physics ($`f`$, $`h_\text{phys}`$) and the geometry ($`\Pi_{y \leftarrow x}`$), see `references/functions-and-calculus.md`.

**Stacks** (N20). Every role stacks $`N`$ samples as rows under its capital: $`\mathbf{X} \in \mathbb{R}^{N \times D_x}`$, $`\mathbf{Y} \in \mathbb{R}^{N \times D_y}`$, $`\mathbf{U}`$, $`\mathbf{Z}`$, and draws of the parameters $`\boldsymbol{\Theta} \in \mathbb{R}^{N_\text{draw} \times D_\theta}`$. An ensemble of model runs is $`\mathbf{X}_{\mathcal{E}} \in \mathbb{R}^{N_{\mathcal{E}} \times D_x}`$, members as rows, with anomalies $`\tilde{\mathbf{X}}_{\mathcal{E}}`$ and sample covariance $`\tilde{\mathbf{X}}_{\mathcal{E}}^\top \tilde{\mathbf{X}}_{\mathcal{E}} / (N_{\mathcal{E}} - 1)`$; draws are not members. A state with its parameters appended is $`\mathbf{x}_\text{aug} = [\mathbf{x}; \boldsymbol{\theta}]`$.
A range subscript is a run of time steps, $`\mathbf{x}_{1:T} \in \mathbb{R}^{T \times D_x}`$.

The standard state-space model:

```math
\mathbf{x}_t = f(\mathbf{x}_{t-1}, \mathbf{u}_t; \boldsymbol{\theta}) + \boldsymbol{\eta}_t
```

```math
\mathbf{y}_t = h(\mathbf{x}_t, \mathbf{u}_t; \boldsymbol{\theta}) + \boldsymbol{\varepsilon}_t
```

## 4. Role families

Means, covariances, precisions, kernel matrices, gains, residuals, Jacobians, costs and losses are listed with their shapes on the [Notation page](https://jejjohnson.github.io/geoknowledge/notation) under Role families. The rules:

The subscript names the random variable: $`\boldsymbol{\Sigma}_y = \mathbf{H} \boldsymbol{\Sigma}_x \mathbf{H}^\top + \boldsymbol{\Sigma}_\varepsilon`$ is the covariance of $`\mathbf{y}`$, not the observation error.
$`\mathbf{K}`$ is only ever a kernel matrix; its subscripts name the stacked inputs ($`\mathbf{K}_{SS}`$ when they are coordinates).
A named loss puts its name in the subscript and is always the quantity minimised: $`\mathcal{L}_\text{ELBO} = -\mathrm{ELBO}`$, $`\mathcal{L}_\text{NLL}`$, $`\mathcal{L}_\text{MSE}`$. Many papers use $`\mathcal{L}_\text{ELBO}`$ for the ELBO itself, so state the sign once on any page that uses it.
Cost and loss are calligraphic, which keeps bold $`\mathbf{J}`$ free for Jacobians and matches bilevel problems:

```math
\boldsymbol{\theta}^\star = \mathrm{argmin}_{\boldsymbol{\theta}} \ \mathcal{L}(\boldsymbol{\theta}; \mathbf{x}^\star(\boldsymbol{\theta}))
```

```math
\mathbf{x}^\star(\boldsymbol{\theta}) = \mathrm{argmin}_{\mathbf{x}} \ \mathcal{J}(\mathbf{x}; \boldsymbol{\theta})
```

## 5. Where each topic is

Each topic's symbols are on the [Notation page](https://jejjohnson.github.io/geoknowledge/notation) (or `python -m geokb symbol <letter or words>`, or the raw `notation.tsv`); the file beside it keeps the rules for writing them.

| Topic | Notation page section | Rules |
| --- | --- | --- |
| subscripts, superscripts, sizes, time, samples, members, batches, patches, tiles, blocks, windows | Indices, sets and sizes | `indices.md` |
| norms, sets, one parameterisation per page | Linear algebra | `linear-algebra.md` |
| densities, conditioning, expectations, distribution functions, extremes, SDEs | Probability, Extremes, Stochastic processes | `probability.md` |
| functions, linear maps, operators, decorations, learned maps, derivatives, integrals, neural operators | Functions and linear maps, Calculus, Neural operators | `functions-and-calculus.md` |
| losses, step sizes, constraints, implicit differentiation | Optimisation | `optimisation.md` |
| kernels, inducing points, sparse and variational GPs | Kernels and Gaussian processes | `kernels.md` |
| physics letters, units, methane retrieval | Geoscience, Methane | `geoscience.md` |
| a paper's letter | every section's "Papers write" column | `crosswalks.md` |

## 6. References

The notation itself is also kept as data, one `symbol` entry per symbol, in jejjohnson/geoknowledge (`kb/general/symbols/`, `kb/domain/geoscience/`), with the decisions that settled the conflicts between the skills in its `docs/design/knowledge_base_notation.md`. Where this skill and those entries disagree, the entries win and this skill is out of date.

| File | Covers |
| --- | --- |
| `references/probability.md` | densities and conditioning, expectations, distribution functions, extremes, stochastic processes |
| `references/indices.md` | sizes, axes (space, time, spectral, vertical, Fourier), index defaults, samples, batches, patches, tiles, blocks, windows |
| `references/functions-and-calculus.md` | functions, linear maps, bases, derivatives, integration, operators, neural operators |
| `references/linear-algebra.md` | norms, determinants, matrix products, sets, function spaces, one parameterisation per page |
| `references/optimisation.md` | step sizes, regularisation, constraints, Lagrangians, proximal operators, implicit differentiation |
| `references/kernels.md` | kernels, hyperparameters, sparse and variational GPs |
| `references/geoscience.md` | classic physics symbols, units, methane retrieval |
| `references/crosswalks.md` | how to find and quote a paper's letter |
| `references/targets.md` | GitHub, MyST, mkdocs and Unicode syntax, with what was verified |
| `references/macros.yml` | the macro definitions |

## 7. Old notes

The standard applies to new pages and to pages you edit.
Do not rewrite old notes wholesale; they use both bold styles and older letters ($`\mathbf{B}`$, $`\mathbf{R}`$, $`\mathbf{K}_t`$ for the gain).

## Checklist

- [ ] Every symbol has a shape, and bold matches the shape.
- [ ] Every index is declared where it first appears; counts are set sizes.
- [ ] Each letter has one role on the page; physics symbols are declared in a symbol table.
- [ ] Kind-named macros in MyST and mkdocs, expanded for GitHub; Latin and Greek macros not swapped.
- [ ] One parameterisation (covariance or precision) per page.
- [ ] On GitHub, every inline expression is in the backtick form.
- [ ] `check_math.py` passes for the target.
