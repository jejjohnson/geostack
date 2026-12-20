# Geophysical variables and methane remote sensing

Physical quantities keep their classic symbols; methane retrieval is the geophysics rule applied to one domain.

The symbols themselves (letter, shape, units, code name, what papers write, what never to write) are symbol entries in jejjohnson/geoknowledge, listed on the [Notation page](https://jejjohnson.github.io/geoknowledge/notation) under Geoscience and Methane; this file keeps only the rules for writing them. Where the two disagree, the entries win.

## Geophysical variables

Physical quantities keep their classic textbook symbols, even where the letter has another role in this standard.
The collision is handled per page:

- A physical field is written as a scalar function with its arguments, in the ordinary italic: $`T(\mathbf{s}, t)`$, $`u(\mathbf{s}, t)`$. The arguments mark it as a field rather than a count or an input.
- Every page that uses physics symbols opens with a symbol table giving each symbol, its meaning, shape and units.
- Within one page a letter has one meaning. If a page needs both the physics and the standard meaning (pressure $`p`$ and a density $`p`$), the standard meaning gets a word label or is written out.

→ The symbols: [Notation page](https://jejjohnson.github.io/geoknowledge/notation), or `python -m geokb symbol <letter or words>`.

- Inference objects never take physics letters: the state stays $`\mathbf{x}`$, covariances $`\boldsymbol{\Sigma}`$, parameters $`\boldsymbol{\theta}`$. A physics page that also does inference declares which letters are physics, and prefers $`\mathbf{s} = (s_1, s_2)`$ over $`(x, y)`$ for coordinates whenever $`\mathbf{x}`$ is the state.
- A spherical-harmonic page that needs the physics angles says so and writes the colatitude as $`\pi/2 - \phi`$; code may name the coordinates `lon` and `lat`.
- Units are upright and joined with `\ `, never `\,`: $`\mathrm{m\ s^{-1}}`$, $`\mathrm{kg\ m^{-2}\ s^{-1}}`$. In prose, plain text: m s⁻¹.

## Methane remote sensing

Physical quantities keep their classic symbols, under the per-page rules of `geoscience.md`. Retrieval inference objects use this standard only; Rodgers' letters appear only as what papers write, in each entry's crosswalk, for reading papers.

→ The symbols: [Notation page](https://jejjohnson.github.io/geoknowledge/notation), or `python -m geokb symbol <letter or words>`.

- Each letter keeps one meaning across the retrieval: a bare $`L`$ is radiance (the plume length is $`L_\text{plume}`$), a bare $`\kappa`$ is the wavenumber (extinction is $`\beta_\text{ext}`$, the conversion factor $`c_\text{col}`$, a condition number $`\kappa(\mathbf{A})`$ with its argument), $`\ell`$ is a lengthscale (the path is $`s_\text{end}`$) and $`T`$ is temperature (transmittance is $`\exp(-\tau)`$). A detection page that tests at a level writes it $`P_\text{FA}`$, since $`\alpha`$ is the enhancement.
- Acronyms and chemical formulas that name a quantity are upright: $`\mathrm{AMF}`$, $`\mathrm{CH_4}`$. Word subscripts stay `\text{}`: $`\mathrm{VMR}_\text{bg}`$.
- Retrieval objects: prior $`\boldsymbol{\mu}_x`$, $`\boldsymbol{\Sigma}_x`$; measurement error $`\boldsymbol{\Sigma}_\varepsilon`$; forward model $`h(\mathbf{x}; \mathbf{u})`$ with Jacobian $`\mathbf{H} = \mathbf{J}_h \in \mathbb{R}^{D_y \times D_x}`$; gain $`\mathbf{G} \in \mathbb{R}^{D_x \times D_y}`$; posterior $`\boldsymbol{\Sigma}_{x \mid y}`$.
- The averaging kernel is a Jacobian, of the estimate with respect to the truth: $`\mathbf{J}_{\hat{x}} = \partial \hat{\mathbf{x}} / \partial \mathbf{x} = \mathbf{G} \mathbf{H} \in \mathbb{R}^{D_x \times D_x}`$.

The matched filter is generalised least squares with a one-column Jacobian, per pixel $`\mathbf{s}_n \in \Omega_y`$:

```math
\hat{\alpha}_n = \frac{\mathbf{J}_h^\top \boldsymbol{\Sigma}_y^{-1} (\mathbf{y}_n - \boldsymbol{\mu}_y)}{\mathbf{J}_h^\top \boldsymbol{\Sigma}_y^{-1} \mathbf{J}_h}
```

Here $`\mathbf{y}_n, \boldsymbol{\mu}_y, \mathbf{J}_h \in \mathbb{R}^{N_{\mathcal{S}_y}}`$ (spectrum, background mean, Jacobian), $`\boldsymbol{\Sigma}_y \in \mathbb{R}^{N_{\mathcal{S}_y} \times N_{\mathcal{S}_y}}`$ and $`\hat{\alpha}_n \in \mathbb{R}`$.
The Jacobian is built from the unit absorption spectrum $`\mathbf{a}`$, and depends on what $`\mathbf{y}`$ is: $`\mathbf{J}_h = \mathbf{a}`$ on a log-radiance cube, $`\mathbf{J}_h = \boldsymbol{\mu}_y \odot \mathbf{a}`$ on a radiance cube; the page says which.
A page that derives $`\mathbf{a}`$ builds it as $`a(\lambda) = -10^{-6} n_\text{air} \sigma_{\mathrm{CH_4}}(\lambda)`$, times the air-mass factor for a slant or two-way path, with $`n_\text{air}`$ in molecule m⁻³ and $`\sigma_{\mathrm{CH_4}}`$ in m² molecule⁻¹ (the tabulated cm² value times 10⁻⁴), so that $`a`$ comes out in (ppm·m)⁻¹.
