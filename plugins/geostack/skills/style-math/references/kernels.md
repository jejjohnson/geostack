# Kernels, sparse and variational GPs

## Kernels

The symbols themselves (letter, shape, units, code name, what papers write, what never to write) are symbol entries in jejjohnson/geoknowledge, listed on the [Notation page](https://jejjohnson.github.io/geoknowledge/notation) under Kernels and Gaussian processes; this file keeps only the rules for writing them. Where the two disagree, the entries win.

**Vocabulary.**

→ The symbols: [Notation page](https://jejjohnson.github.io/geoknowledge/notation), or `python -m geokb symbol <letter or words>`.

- $`\ell`$ is only ever a lengthscale. Separable space–time kernels give $`\mathbf{K} = \mathbf{K}_{SS} \otimes \mathbf{K}_{tt}`$ when the stacked vector runs over space in the outer loop; state the order.
- Because the prior covariance is $`\mathbf{K}_{\mathcal{I}\mathcal{I}}`$, $`\boldsymbol{\mu}_{\mathcal{I}}`$ and $`\boldsymbol{\Sigma}_{\mathcal{I}}`$ always belong to $`q`$. Natural parameters are written in precision form, $`(\boldsymbol{\Lambda}_{\mathcal{I}} \boldsymbol{\mu}_{\mathcal{I}}, -\frac{1}{2} \boldsymbol{\Lambda}_{\mathcal{I}})`$.
- Titsias' $`\mathbf{Z}`$, $`\mathbf{u}`$ and Hensman's $`\mathbf{m}`$, $`\mathbf{S}`$ are quoted only when citing.
- The spectral density is the Fourier transform of the kernel (`functions-and-calculus.md`).

```math
\mathcal{L}_\text{ELBO}(\boldsymbol{\theta}, \boldsymbol{\nu}) = -\frac{N}{N_\text{batch}} \sum_{n \in \mathcal{D}^{(i)}} \mathbb{E}_{q(f_n)}[\log p(y_n \mid f_n; \boldsymbol{\theta})] + \mathrm{KL}[q(\mathbf{f}_{\mathcal{I}}; \boldsymbol{\nu}) \Vert p(\mathbf{f}_{\mathcal{I}}; \boldsymbol{\theta})]
```

```math
\mu_n = \mathbf{k}_{\mathcal{I}n}^\top \mathbf{K}_{\mathcal{I}\mathcal{I}}^{-1} \boldsymbol{\mu}_{\mathcal{I}}
```

```math
\sigma_n^2 = k(\mathbf{x}_n, \mathbf{x}_n) - \mathbf{k}_{\mathcal{I}n}^\top \mathbf{K}_{\mathcal{I}\mathcal{I}}^{-1} (\mathbf{K}_{\mathcal{I}\mathcal{I}} - \boldsymbol{\Sigma}_{\mathcal{I}}) \mathbf{K}_{\mathcal{I}\mathcal{I}}^{-1} \mathbf{k}_{\mathcal{I}n}
```

## State-space (SDE) kernels

- A stationary kernel with a rational spectral density has a linear SDE form; its symbols are in `probability.md` ("Linear SDEs and state-space GPs") and its measurement row is $`\mathbf{H}`$, so $`k(\tau) = \mathbf{H} \exp(\mathbf{F}_\text{c} \tau) \boldsymbol{\Sigma}_{x,\infty} \mathbf{H}^\top`$ for $`\tau \ge 0`$.
- The Matérn rate is $`\lambda = \sqrt{2\nu} / \ell`$, the Särkkä–Solin letter. This is the one allowed use of $`\lambda`$ outside wavelength, on pages with no wavelength.
- A periodic kernel's period is $`T_\text{period}`$, because $`T`$ is the number of steps.
