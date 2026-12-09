---
title: 'Energy-based models for geoscience inverse problems'
subtitle: "GeoStack · background · scientific ML · from regression to learned priors"
short_title: "Energy-based models"
description: "Energy-based models (EBMs) are often presented as a separate family of machine-learning models. This note argues they are better understood as the end point of a sequence of relaxations that every geoscientist already walks through. Starting from a plain neural-network regressor, we show that mean-squared-error training is Gaussian maximum likelihood, that variational data assimilation is a Gaussian posterior written as an energy, and that every probabilistic model can be written as an energy divided by a partition function. An EBM is what remains when the constraint that makes the partition function tractable is removed. We then show what inference and learning look like without that partition function, and close with a physics-informed hybrid in which a radiative transfer model supplies the likelihood and a learned energy supplies the prior. A single pixel with an ambiguous methane signal is carried through every step."
label: bg-ebm
date: "2026-12-08"
keywords: [energy-based models, score matching, Langevin dynamics, 3D-Var, partition function, methane]
numbering:
  heading_2: true
  heading_3: true
  equation: true
math:
  '\R': '\mathbb{R}'
  '\Ex': '\mathbb{E}'
  '\N': '\mathcal{N}'
  '\D': '\mathcal{D}'
  '\Hop': '\mathcal{H}'
  '\bx': '\mathbf{x}'
  '\by': '\mathbf{y}'
  '\bxb': '\mathbf{x}_{b}'
  '\bR': '\mathbf{R}'
  '\bB': '\mathbf{B}'
  '\bH': '\mathbf{H}'
  '\bI': '\mathbf{I}'
  '\beps': '\boldsymbol{\varepsilon}'
  '\bxi': '\boldsymbol{\xi}'
  '\norm': '\left\lVert #1 \right\rVert'
  '\argmin': '\operatorname*{arg min}'
---

+++ {"part": "abstract"}

Energy-based models (EBMs) are often presented as a separate family of machine-learning models. This note argues they are better understood as the end point of a sequence of relaxations that every geoscientist already walks through. Starting from a plain neural-network regressor, we show that mean-squared-error training is Gaussian maximum likelihood, that variational data assimilation is a Gaussian posterior written as an energy, and that every probabilistic model can be written as an energy divided by a partition function. An EBM is what remains when the constraint that makes the partition function tractable is removed. We then show what inference and learning look like without that partition function, and close with a physics-informed hybrid in which a radiative transfer model supplies the likelihood and a learned energy supplies the prior. A single pixel with an ambiguous methane signal is carried through every step. It is a worked page of the [scientific ML lens](#lens-scientific-ml), with one ambiguous methane pixel carried through every step.

+++

:::{note} Acronyms and notation
:class: dropdown

| Acronym | Meaning |
|---|---|
| 3D-Var | Three-dimensional variational data assimilation |
| CD | Contrastive divergence |
| DPS | Diffusion posterior sampling |
| DSM | Denoising score matching |
| EBM | Energy-based model |
| EMIT | Earth Surface Mineral Dust Source Investigation (imaging spectrometer on the International Space Station) |
| LES | Large-eddy simulation |
| MALA | Metropolis-adjusted Langevin algorithm |
| MAP | Maximum a posteriori |
| MCMC | Markov chain Monte Carlo |
| MDN | Mixture density network |
| MLE | Maximum likelihood estimation |
| MSE | Mean squared error |
| NCE | Noise-contrastive estimation |
| ppb | Parts per billion (mole fraction) |
| RTM | Radiative transfer model |
| SM | Score matching |
| SWIR | Shortwave infrared (roughly 1–2.5 µm) |
| ULA | Unadjusted Langevin algorithm |
| XCH₄ | Column-averaged dry-air mole fraction of methane; ΔXCH₄ is its enhancement over background |

| Symbol | Meaning |
|---|---|
| $\by \in \R^m$ | Observation: SWIR radiance over $m$ channels and pixels |
| $\bx \in \R^n$ | State: methane enhancement field ΔXCH₄ in ppb |
| $\Hop$ | Forward operator (the RTM), mapping state to radiance; $\bH$ is its Jacobian |
| $\beps,\ \bR$ | Observation noise and its covariance |
| $\D = \{(\bx_i,\by_i)\}_{i=1}^{N}$ | Training set of $N$ state–observation pairs |
| $\theta$ | Learnable parameters |
| $f_\theta$ | Regression network, $\R^m \to \R^n$ |
| $\sigma$ | Predictive standard deviation |
| $\bxb,\ \bB$ | Prior (background) mean and covariance |
| $J(\bx)$ | Variational cost function |
| $E_\theta(\bx,\by)$ | Energy: a scalar compatibility score, low means plausible |
| $Z_\theta(\by)$ | Partition function (normaliser) |
| $s_\theta(\bx)$ | Score: gradient of the log density with respect to $\bx$ |
| $\eta,\ \bxi_k$ | Langevin step size and standard Gaussian noise at step $k$ |
| $\by^\star$ | Spectrum of the single toy pixel |
| $\pi_S,\ \pi_P$ | Fractions of look-alike pixels (same spectrum $\by^\star$) that are surface artefacts or real plumes |
| $\mu_S,\ \sigma_S,\ \mu_P,\ \sigma_P$ | Mean and standard deviation of the true enhancement within each story |
| $c$ | The single output a regressor gives every pixel with input $\by^\star$ |
| $\bar{x}$ | Group average $\Ex[x\mid\by]$ |
| $K,\ w_k,\ \mu_k,\ \sigma_k$ | Number of mixture components and each component's weight, mean and width |
| $\mathbf{z},\ T_\theta$ | Flow base variable and invertible map |

For a symmetric positive-definite matrix $\mathbf{A}$, we write $\norm{\mathbf{v}}_{\mathbf{A}}^2 = \mathbf{v}^\top \mathbf{A} \mathbf{v}$.
:::

(bg-ebm-sec-intro)=
## The problem

Imaging spectrometers such as EMIT record reflected sunlight in hundreds of SWIR channels, and methane plumes appear as extra absorption near 2.3 µm [@thorpe2023]. Retrieving the methane field from radiance is an inverse problem. It has a well-known trap: some surfaces, carbonate rock for instance, also absorb near 2.3 µm. A single spectrum can therefore be explained either by methane over a neutral surface or by no methane over an absorbing surface.

This note asks how different modelling families represent that ambiguity. Each step below relaxes one assumption from the step before.

:::{card} Roadmap. Each rung relaxes one assumption of the rung above it.

1. **Discriminative regression.** Map radiance to one methane field. Hidden assumption: a single Gaussian of fixed width.
2. **Explicit posterior.** Write the density down, using Bayes and the physics. This recovers 3D-Var. Assumption: a normaliser we can compute.
3. **The common structure.** Every model so far has the form exp(−energy) divided by a normaliser.
4. **Energy-based model.** Drop the requirement that the normaliser be computable, and let the energy be any network.
5. **Inference and learning without the normaliser.** What still works, what does not, and how score matching avoids the problem.
6. **Physics-informed hybrid.** Keep the RTM as the likelihood and learn only the prior energy.
:::

(bg-ebm-sec-setup)=
### Setup

We observe radiance $\by \in \R^m$ and want the methane enhancement field $\bx \in \R^n$. The physics links the two through the forward operator $\Hop$, a radiative transfer model, plus noise $\beps$:

```{math}
:label: bg-ebm-eq-setup
\by = \Hop(\bx) + \beps,   \beps \sim \N(\mathbf{0}, \bR).
```

For learned models we also have a training set $\D = \{(\bx_i, \by_i)\}_{i=1}^{N}$, typically simulated plumes injected into real scenes.

(bg-ebm-sec-toy)=
### One pixel

To keep every step checkable by hand, reduce the problem to a single pixel, so the state is one number: the true methane enhancement $x$ in ppb (that is, $n = 1$). The pixel's spectrum, which we call $\by^\star$, has a strong absorption dip at 2.3 µm. Run through a matched filter, it would be flagged as an apparent enhancement of about 400 ppb.

Two physical situations produce a spectrum like this:

- **Surface artefact (S):** there is no real methane, so $x$ is close to 0. The dip comes from carbonate rock, which absorbs at 2.3 µm by itself.
- **Real plume (P):** there is methane over a neutral surface, so $x$ is a few hundred ppb.

The surface type is not part of the state $x$, so the forward operator in [](#bg-ebm-eq-setup) cannot separate the two. Looking at this pixel alone, there is no way to decide. The physics says both situations are possible; it says nothing about which is more likely, or how large $x$ would be.

(bg-ebm-sec-population)=
### Many pixels that look like this one

Probabilities only appear once we look beyond the one pixel. Imagine collecting every pixel in a large archive, such as the training set $\D$, whose spectrum matches $\by^\star$ to within the noise, and checking each against ground truth (a controlled release, an aircraft overpass, or a site visit). Call this the **look-alike group**. Two things are measured over the group.

**How often each story is true.** Strong dips like this one are flagged far more often by bright absorbing surfaces than by real plumes. Say 70% of the group are surface artefacts and 30% are real plumes, and write these fractions as $\pi_S = 0.7$ and $\pi_P = 0.3$.

**How large $x$ is within each story.** The true enhancement is not the same for every pixel:

- Surface cases scatter around $\mu_S = 0$ ppb with standard deviation $\sigma_S = 40$ ppb, from background variability and retrieval noise.
- Plume cases centre on $\mu_P = 400$ ppb with a wider standard deviation $\sigma_P = 120$ ppb, because plumes differ in source rate, wind speed and distance from the source.

Modelling each story as a Gaussian gives a two-component mixture. Writing $\N(x;\ \mu, \sigma^2)$ for a Gaussian density in $x$ with mean $\mu$ and variance $\sigma^2$:

```{math}
:label: bg-ebm-eq-toy
p(x \mid \by^\star) = \pi_S \N\left(x;\ \mu_S,\ \sigma_S^2\right) + \pi_P \N\left(x;\ \mu_P,\ \sigma_P^2\right) = 0.7 \N\left(x;\ 0,\ 40^2\right) + 0.3 \N\left(x;\ 400,\ 120^2\right).
```

This density is what the posterior of our single pixel means. Having seen $\by^\star$, our pixel is effectively one draw from the look-alike group. It is plotted in [](#bg-ebm-fig-1) (Section 5). It has a tall, narrow peak at 0 ppb and a lower, wider hump around 400 ppb, with a valley in between. Real plume enhancements are right-skewed rather than Gaussian, so [](#bg-ebm-eq-toy) is itself a simplification, but it is enough to show every effect in this note.

From here on the two levels stay separate:

- **The pixel** is the one we are trying to retrieve. A model's answer for it is judged against [](#bg-ebm-eq-toy).
- **The look-alike group** is the set of training pixels with spectrum $\by^\star$. It is what a learned model actually sees during training, and it is where every number in [](#bg-ebm-eq-toy) comes from.

(bg-ebm-sec-regression)=
## Discriminative regression

The most direct approach trains a network $f_\theta : \R^m \to \R^n$ to output the field, using the MSE loss:

```{math}
:label: bg-ebm-eq-mse
L(\theta) = \frac{1}{N}\sum_{i=1}^{N} \norm{\bx_i - f_\theta(\by_i)}^2 .
```

### What MSE converges to

**Start with the look-alike group.** Every pixel in it has the same input $\by^\star$, so the network must give all of them the same output. Call that single output $c = f_\theta(\by^\star)$. Restricted to the group, the MSE [](#bg-ebm-eq-mse) is the average squared miss over all its pixels, which is a function of one number:

```{math}
:label: bg-ebm-eq-lc
L(c) = \Ex\left[(x - c)^2 \mid \by^\star\right] = \pi_S \Ex\left[(x - c)^2 \mid S\right] + \pi_P \Ex\left[(x - c)^2 \mid P\right].
```

For one story, the average squared miss of a guess $c$ is that story's own scatter plus the squared distance from its centre, $\sigma_k^2 + (\mu_k - c)^2$. (This is the same split as Proposition 1 below, applied to one story.) Table 1 evaluates three candidate answers.

| Output $c$ | Mean squared miss on surface pixels (70%) | Mean squared miss on plume pixels (30%) | Loss $L(c)$ |
|---|---|---|---|
| 0 ppb (commit to S) | 1 600 | 174 400 | 53 440 |
| 400 ppb (commit to P) | 161 600 | 14 400 | 117 440 |
| 120 ppb (hedge) | 16 000 | 92 800 | 39 040 |

Committing to either story is heavily punished on the pixels where it is wrong, because the error is squared: missing a real plume by 400 ppb costs 160 000. Hedging makes a moderate error on every pixel, and moderate errors squared cost less in total than a few huge ones. Setting $dL/dc = 0$ finds the best hedge exactly. Differentiating inside the average gives

```{math}
:label: bg-ebm-eq-toymean
\frac{dL}{dc} = -2 \Ex\left[x - c \mid \by^\star\right] = 0   \Longrightarrow   c = \Ex[x \mid \by^\star] = \pi_S \mu_S + \pi_P \mu_P = 0.7\cdot 0 + 0.3\cdot 400 = 120 \ \text{ppb}.
```

The best output is the average of the group.

:::{prf:proposition} MSE learns the conditional mean

The same argument works for any spectrum $\by$, not only $\by^\star$. Group the training pixels by their input; within a group the network can only output one value $c$. Write $\bar{x} = \Ex[x \mid \by]$ for the average $x$ in that group. Then the group's expected squared error splits into two parts:

```{math}
:label: bg-ebm-eq-decomp
\Ex\left[(x - c)^2 \mid \by\right] = \underbrace{\Ex\left[(x - \bar{x})^2 \mid \by\right]}_{\text{spread of the group}} + \underbrace{(\bar{x} - c)^2}_{\text{distance of the guess from the average}} .
```

**Where the split comes from.** Add and subtract $\bar{x}$ inside the square and expand:

```{math}
:label: bg-ebm-eq-expand
(x - c)^2 = ((x - \bar{x}) + (\bar{x} - c))^2 = (x-\bar{x})^2 + 2 (x-\bar{x})(\bar{x} - c) + (\bar{x} - c)^2 .
```

Now average over the group. The first and last terms give the two parts of [](#bg-ebm-eq-decomp). The middle term vanishes: $\bar{x} - c$ is the same for every pixel in the group, and the deviations $x - \bar{x}$ average to zero because $\bar{x}$ is by definition the group average.

**What the two parts mean.** The spread measures how much the group disagrees with itself. It does not contain $c$, so no network can reduce it; it is the irreducible error. The second part is the only thing the network controls, and it is zero exactly when $c = \bar{x}$. The best possible network therefore outputs the group average for every input [@bishop2006]:

```{math}
:label: bg-ebm-eq-condmean
f^\star(\by) = \Ex[x \mid \by].
```

**Check with Table 1.** For the look-alike group $\bar{x} = 120$. The spread itself has two sources: scatter within each story, $0.7\cdot 40^2 + 0.3\cdot 120^2 = 5 440$, and disagreement between the stories, $\pi_S\pi_P(\mu_P - \mu_S)^2 = 0.21\cdot 400^2 = 33 600$. They add to $39 040$. The split then gives $L(120) = 39 040 + 0$, $L(0) = 39 040 + 120^2 = 53 440$ and $L(400) = 39 040 + 280^2 = 117 440$, matching the table. For a field $\bx \in \R^n$ the same argument applies to each component, which gives $f^\star(\by) = \Ex[\bx \mid \by]$.
:::

So for our one pixel the trained network answers 120 ppb. That is three standard deviations above the surface cases and more than two below the typical plume: a weak phantom plume that almost no pixel in the group actually has. It is also the worst kind of answer for detection, because it can land either side of a detection threshold. The check above also shows where the irreducible error comes from: 33 600 of the 39 040 is disagreement between the two stories, not noise within them. This is the smeared half-plume that regressors produce on ambiguous scenes. It does not come from a weak network: [](#bg-ebm-eq-condmean) is the best any network can do under this loss.

### MSE is a hidden probabilistic model

Suppose we declare that the network defines a Gaussian with mean $f_\theta(\by)$ and a fixed width $\sigma$:

```{math}
:label: bg-ebm-eq-gausslik
p_\theta(\bx \mid \by) = \N\left(\bx;\ f_\theta(\by),\ \sigma^2 \bI\right).
```

Its negative log-likelihood is

```{math}
:label: bg-ebm-eq-nll
-\log p_\theta(\bx \mid \by) = \frac{1}{2\sigma^2}\norm{\bx - f_\theta(\by)}^2 + \frac{n}{2}\log\left(2\pi\sigma^2\right).
```

The second term does not depend on $\theta$. Minimising the MSE [](#bg-ebm-eq-mse) is therefore exactly MLE under [](#bg-ebm-eq-gausslik).

:::{important} Takeaway

The regressor was a probabilistic model all along: a single Gaussian of fixed width. Its failure on the toy pixel comes from that assumed shape, not from the network.
:::

(bg-ebm-sec-explicit)=
## Explicit probabilistic models

If the shape is the problem, the next move is to make the density explicit and richer. There are three standard routes.

### Predict the width as well

Let the network output both a mean and a standard deviation [@nix1994]:

```{math}
:label: bg-ebm-eq-hetero
p_\theta(\bx \mid \by) = \N\left(\bx;\ f_\theta(\by),\ \sigma_\theta(\by)^2 \bI\right),
```

```{math}
:label: bg-ebm-eq-hetero-nll
-\log p_\theta(\bx \mid \by) = \frac{\norm{\bx - f_\theta(\by)}^2}{2\sigma_\theta(\by)^2} + n\log\sigma_\theta(\by) + \text{const}.
```

Fitted to the look-alike group, the best single Gaussian matches the group's mean and spread. The mean is still 120 ppb, and the standard deviation is the square root of the spread found in Proposition 1:

```{math}
:label: bg-ebm-eq-toystd
\sigma^\star = \sqrt{\pi_S\sigma_S^2 + \pi_P\sigma_P^2 + \pi_S\pi_P(\mu_P - \mu_S)^2} = \sqrt{39 040} \approx 198 \ \text{ppb}.
```

For our pixel the model is now honest that it is uncertain, but it still reports 120 ppb as the most likely value, which sits in the valley of [](#bg-ebm-eq-toy). It also puts real probability on negative enhancements, which no pixel in the group has. The width improved; the shape did not.

### Bayes with physics: 3D-Var

Instead of learning $p(\bx\mid\by)$ directly, we can build it from the physics using Bayes' rule:

```{math}
:label: bg-ebm-eq-bayes
p(\bx \mid \by) = \frac{p(\by \mid \bx)  p(\bx)}{p(\by)} .
```

The three pieces are:

```{math}
:label: bg-ebm-eq-lik
p(\by \mid \bx) = \N\left(\by;\ \Hop(\bx),\ \bR\right)   \text{likelihood}
```

```{math}
:label: bg-ebm-eq-prior
p(\bx) = \N\left(\bx;\ \bxb,\ \bB\right)   \text{prior}
```

```{math}
:label: bg-ebm-eq-evidence
p(\by) = \int p(\by \mid \bx)  p(\bx)  d\bx   \text{evidence}
```

Taking the negative log of [](#bg-ebm-eq-bayes) and collecting terms:

```{math}
:label: bg-ebm-eq-neglogpost
-\log p(\bx \mid \by) = \underbrace{\frac{1}{2}\norm{\by - \Hop(\bx)}_{\bR^{-1}}^2 + \frac{1}{2}\norm{\bx - \bxb}_{\bB^{-1}}^2}_{J(\bx)}  +  \log p(\by) + \text{const}.
```

The bracketed term is the familiar variational cost $J(\bx)$ [@lorenc1986; @rodgers2000]. Because $\log p(\by)$ does not depend on $\bx$, the MAP estimate ignores it:

```{math}
:label: bg-ebm-eq-map3dvar
\hat{\bx}_{\text{MAP}} = \argmin_{\bx} J(\bx).
```

This is 3D-Var, or optimal estimation in the retrieval literature. When $\Hop$ is linear, $\Hop(\bx) = \bH\bx$, the evidence integral [](#bg-ebm-eq-evidence) has a closed form:

```{math}
:label: bg-ebm-eq-evidence-linear
p(\by) = \N\left(\by;\ \bH\bxb,\ \bH\bB\bH^\top + \bR\right).
```

On the toy pixel, a Gaussian prior and a linear operator give a Gaussian posterior: one bump. To say that surfaces come in discrete types, or that plumes are sparse and compact, the prior must be non-Gaussian. Once it is, [](#bg-ebm-eq-evidence) loses its closed form.

### Explicit but flexible

Sections 2.2 and 3.1 both used a single Gaussian. There are two standard ways to get more than one bump while keeping an exactly normalised density.

**Mixture density network.** Let the network output $K$ Gaussian components instead of one [@bishop1994]. For each input it returns weights $w_{\theta,k}(\by)$, means $\mu_{\theta,k}(\by)$ and widths $\sigma_{\theta,k}(\by)$, with the weights non-negative and summing to one (a softmax output):

```{math}
:label: bg-ebm-eq-mdn
p_\theta(\bx \mid \by) = \sum_{k=1}^{K} w_{\theta,k}(\by)  \N\left(\bx;\ \mu_{\theta,k}(\by),\ \sigma_{\theta,k}(\by)^2 \bI\right),   \sum_{k=1}^{K} w_{\theta,k}(\by) = 1 .
```

This extends the earlier models directly. With $K = 1$ and a learned width it is [](#bg-ebm-eq-hetero); with $K = 1$ and a fixed width it is [](#bg-ebm-eq-gausslik), which is MSE. Training minimises the negative log-likelihood:

```{math}
:label: bg-ebm-eq-mdn-nll
-\log p_\theta(\bx \mid \by) = -\log \sum_{k=1}^{K} w_{\theta,k}(\by)  \N\left(\bx;\ \mu_{\theta,k}(\by),\ \sigma_{\theta,k}(\by)^2 \bI\right).
```

On the look-alike group, $K = 2$ fits exactly: weights $(0.7,\ 0.3)$, means $(0,\ 400)$ and widths $(40,\ 120)$ reproduce [](#bg-ebm-eq-toy). The two components are the two stories. Unlike [](#bg-ebm-eq-lc), this loss does not reward hedging. A component centred at 120 ppb would put density in the valley where few training pixels lie, so its likelihood would be low.

**Normalizing flow.** Draw a base variable $\mathbf{z} \sim \N(\mathbf{0}, \bI)$ and push it through a map $\bx = T_\theta(\mathbf{z};\ \by)$ that is invertible in $\mathbf{z}$ [@rezende2015; @papamakarios2021]. The change-of-variables formula gives the density of $\bx$:

```{math}
:label: bg-ebm-eq-flow
p_\theta(\bx \mid \by) = \N\left(T_\theta^{-1}(\bx;\by);\ \mathbf{0},\ \bI\right) \left|\det \frac{\partial T_\theta^{-1}(\bx;\by)}{\partial \bx}\right| ,
```

so the negative log-likelihood is

```{math}
:label: bg-ebm-eq-flow-nll
-\log p_\theta(\bx \mid \by) = \frac{1}{2}\norm{T_\theta^{-1}(\bx;\by)}^2 - \log\left|\det \frac{\partial T_\theta^{-1}(\bx;\by)}{\partial \bx}\right| + \frac{n}{2}\log 2\pi .
```

For our one-dimensional pixel, $T_\theta$ is an increasing curve. To reproduce [](#bg-ebm-eq-toy) it squeezes the lowest 70% of $z$ values into a narrow band around 0 ppb, spreads the highest 30% over a wide band around 400 ppb, and is very steep in between. Where the map is steep, the determinant term in [](#bg-ebm-eq-flow) is small, so little density lands in the valley. Because $T_\theta$ is continuous, some density always remains on that bridge, and sharp, well-separated modes require extremely steep maps that are hard to train.

**Why both are normalised.** In [](#bg-ebm-eq-mdn) each Gaussian integrates to one and the weights sum to one, so the mixture integrates to one. In [](#bg-ebm-eq-flow) the change-of-variables formula conserves probability mass, so the density again integrates to one. Neither model ever has to compute an integral during training.

**What it costs.** The mixture needs $K$ chosen in advance. With too few components it is back to averaging, as in Table 1, within each component. The flow must be invertible with a determinant that is cheap to compute, which restricts the layers it can use. These constraints are the price of a known normaliser, and Section 4 makes that price explicit.

(bg-ebm-sec-pattern)=
## The common structure

Look again at the negative log densities [](#bg-ebm-eq-nll), [](#bg-ebm-eq-hetero-nll), [](#bg-ebm-eq-neglogpost), [](#bg-ebm-eq-mdn-nll) and [](#bg-ebm-eq-flow-nll). All five have the same form:

*negative log density* = *a function of $\bx$ we can write down* + *a term with no $\bx$ in it*.

Give the two pieces names. The first is the **energy** $E(\bx, \by)$. The exponential of the second is the **partition function** $Z(\by)$. Then any conditional density can be written as

```{math}
:label: bg-ebm-eq-boltzmann
p(\bx \mid \by) = \frac{\exp\left(-E(\bx, \by)\right)}{Z(\by)},
```

```{math}
:label: bg-ebm-eq-z
Z(\by) = \int \exp\left(-E(\bx, \by)\right) d\bx .
```

The name comes from statistical physics, where [](#bg-ebm-eq-boltzmann) is the Boltzmann distribution [@jaynes1957]. Low energy means high probability.

| Model | Energy $E(\bx,\by)$ | Partition function $Z(\by)$ | Proof |
|---|---|---|---|
| Regression | $\norm{\bx - f_\theta(\by)}^2 / 2\sigma^2$, from [](#bg-ebm-eq-nll) | $(2\pi\sigma^2)^{n/2}$ | [P1](#bg-ebm-proof-reg) |
| Learned width | $\norm{\bx - f_\theta(\by)}^2 / 2\sigma_\theta(\by)^2$, from [](#bg-ebm-eq-hetero-nll) | $(2\pi\sigma_\theta(\by)^2)^{n/2}$ | [P2](#bg-ebm-proof-het) |
| 3D-Var | $J(\bx)$, from [](#bg-ebm-eq-neglogpost) | $p(\by)/c_0$, the evidence up to a constant | [P3](#bg-ebm-proof-3dvar) |
| Mixture (MDN) | Right-hand side of [](#bg-ebm-eq-mdn-nll) | 1 | [P4](#bg-ebm-proof-mdn) |
| Flow | $\frac{1}{2}\norm{T_\theta^{-1}}^2 - \log\left\|\det \partial T_\theta^{-1}/\partial\bx\right\|$, from [](#bg-ebm-eq-flow-nll) | $(2\pi)^{n/2}$ | [P5](#bg-ebm-proof-flow) |

### Checking each row

Every row of Table 2 is verified the same way. The pattern is stated once, then applied to each model. Open a proof to see the steps.

:::{prf:proof} Proof pattern (used by every row)
:label: bg-ebm-proof-pattern
:class: dropdown
:nonumber: true

We need two facts for each model:

1. **Match:** the model's density can be rearranged into the form [](#bg-ebm-eq-boltzmann), with an energy $E$ that contains every term depending on $\bx$, and a factor $1/Z$ that does not depend on $\bx$.
2. **Consistency:** that $Z$ equals the integral [](#bg-ebm-eq-z).

Step 2 follows from step 1 whenever the model's density integrates to one, because

$$
1 = \int p(\bx\mid\by) d\bx = \frac{1}{Z(\by)}\int \exp\left(-E(\bx,\by)\right) d\bx  \Longrightarrow  Z(\by) = \int \exp\left(-E(\bx,\by)\right) d\bx .
$$

Pulling $1/Z$ out of the integral is allowed precisely because $Z$ has no $\bx$ in it. Below, step 2 is also checked by computing the integral directly, as an independent confirmation.

One convention matters: a constant can be moved between $E$ and $\log Z$ without changing $p$. Here every $\bx$-free constant goes into $Z$.
:::

:::{prf:proof} P1. Regression (Section 2.2)
:label: bg-ebm-proof-reg
:class: dropdown
:nonumber: true

**Match.** Write out the Gaussian [](#bg-ebm-eq-gausslik):

$$
p_\theta(\bx\mid\by) = \left(2\pi\sigma^2\right)^{-n/2}\exp\left(-\frac{\norm{\bx - f_\theta(\by)}^2}{2\sigma^2}\right) = \frac{\exp\left(-E\right)}{Z},
$$

$$
E(\bx,\by) = \frac{\norm{\bx - f_\theta(\by)}^2}{2\sigma^2},   Z = \left(2\pi\sigma^2\right)^{n/2}.
$$

Then $-\log p = E + \log Z$ is exactly [](#bg-ebm-eq-nll): the first term is $E$ and $\frac{n}{2}\log(2\pi\sigma^2)$ is $\log Z$.

**Consistency.** Substitute $\mathbf{u} = \bx - f_\theta(\by)$, which only shifts the integration variable. The squared norm splits into a sum over components, so the integral splits into a product of $n$ one-dimensional Gaussian integrals, each equal to $\sqrt{2\pi\sigma^2}$:

$$
\int \exp\left(-\frac{\norm{\mathbf{u}}^2}{2\sigma^2}\right) d\mathbf{u} = \prod_{j=1}^{n}\int_{-\infty}^{\infty} \exp\left(-\frac{u_j^2}{2\sigma^2}\right) du_j = \left(2\pi\sigma^2\right)^{n/2} = Z.   \blacksquare
$$

**Note.** $Z$ contains neither $\bx$ nor $\theta$. That is why the $\log Z$ term drops out of MSE training.
:::

:::{prf:proof} P2. Learned width (Section 3.1)
:label: bg-ebm-proof-het
:class: dropdown
:nonumber: true

**Match.** The algebra of P1 goes through with $\sigma$ replaced by $\sigma_\theta(\by)$:

$$
E(\bx,\by) = \frac{\norm{\bx - f_\theta(\by)}^2}{2\sigma_\theta(\by)^2},   Z(\by) = \left(2\pi\sigma_\theta(\by)^2\right)^{n/2}.
$$

Expanding the log of $Z$:

$$
\log Z(\by) = \frac{n}{2}\log 2\pi + n\log\sigma_\theta(\by).
$$

So $-\log p = E + \log Z$ is [](#bg-ebm-eq-hetero-nll): the $n\log\sigma_\theta(\by)$ term there is $\log Z$, and the constant is $\frac{n}{2}\log 2\pi$.

**Consistency.** Identical to P1 with $\sigma \to \sigma_\theta(\by)$. The width is fixed while integrating over $\bx$, because it depends only on $\by$. $\blacksquare$

**Note.** Unlike P1, $Z$ now depends on $\theta$, so $\log Z$ stays in the training loss. It is the term that stops the network from shrinking the error term by inflating $\sigma_\theta$ without limit. This is a first, harmless appearance of the partition function in training; Section 7 deals with the case where it cannot be computed.
:::

:::{prf:proof} P3. 3D-Var (Section 3.2)
:label: bg-ebm-proof-3dvar
:class: dropdown
:nonumber: true

**Match.** Write out the likelihood [](#bg-ebm-eq-lik) and prior [](#bg-ebm-eq-prior), with $|\cdot|$ the determinant:

$$
\begin{aligned} p(\by\mid\bx) &= (2\pi)^{-m/2}|\bR|^{-1/2}\exp\left(-\frac{1}{2}\norm{\by - \Hop(\bx)}^2_{\bR^{-1}}\right),\\ p(\bx) &= (2\pi)^{-n/2}|\bB|^{-1/2}\exp\left(-\frac{1}{2}\norm{\bx - \bxb}^2_{\bB^{-1}}\right). \end{aligned}
$$

Multiplying them, the exponents add to $-J(\bx)$ and the prefactors collect into one constant:

$$
p(\by\mid\bx) p(\bx) = c_0 \exp\left(-J(\bx)\right),   c_0 = (2\pi)^{-(m+n)/2} |\bR|^{-1/2} |\bB|^{-1/2}.
$$

Insert this into Bayes' rule [](#bg-ebm-eq-bayes):

$$
p(\bx\mid\by) = \frac{c_0 \exp\left(-J(\bx)\right)}{p(\by)} = \frac{\exp\left(-J(\bx)\right)}{p(\by)/c_0},   E = J(\bx),   Z(\by) = \frac{p(\by)}{c_0}.
$$

Taking $-\log$ gives [](#bg-ebm-eq-neglogpost), with the "const" there equal to $-\log c_0$.

**Consistency.** Integrate $\exp(-J)$ using the product identity above, then the definition of the evidence [](#bg-ebm-eq-evidence):

$$
\int \exp\left(-J(\bx)\right) d\bx = \frac{1}{c_0}\int p(\by\mid\bx) p(\bx) d\bx = \frac{p(\by)}{c_0} = Z(\by).   \blacksquare
$$

**Note.** The partition function of the posterior is the Bayesian evidence, up to the constant $c_0$. When $\Hop$ is linear it is known in closed form, [](#bg-ebm-eq-evidence-linear). For a non-Gaussian prior it is not, and this is the same intractable $Z$ that EBMs face.
:::

:::{prf:proof} P4. Mixture density network (Section 3.3)
:label: bg-ebm-proof-mdn
:class: dropdown
:nonumber: true

**Match.** Define the energy as the right-hand side of [](#bg-ebm-eq-mdn-nll):

$$
E(\bx,\by) = -\log \sum_{k=1}^{K} w_{\theta,k}(\by)  \N\left(\bx;\ \mu_{\theta,k}(\by),\ \sigma_{\theta,k}(\by)^2\bI\right).
$$

Then $\exp(-E)$ is the mixture [](#bg-ebm-eq-mdn) itself, so [](#bg-ebm-eq-boltzmann) holds with $Z = 1$.

**Consistency.** Swap the finite sum and the integral, use that each Gaussian integrates to one (P1), and use that the weights sum to one:

$$
\int \exp\left(-E\right) d\bx = \sum_{k=1}^{K} w_{\theta,k}(\by)\underbrace{\int \N\left(\bx;\ \mu_{\theta,k},\ \sigma_{\theta,k}^2\bI\right) d\bx}_{= 1} = \sum_{k=1}^{K} w_{\theta,k}(\by) = 1 = Z.   \blacksquare
$$

**Note.** The normaliser is enforced by the architecture: the softmax on the weights and the normalised components. Remove either and $Z$ stops being 1.
:::

:::{prf:proof} P5. Normalizing flow (Section 3.3)
:label: bg-ebm-proof-flow
:class: dropdown
:nonumber: true

**Match.** Write $\mathbf{u} = T_\theta^{-1}(\bx;\by)$ for the point in base space that maps to $\bx$. Write out the standard Gaussian in [](#bg-ebm-eq-flow), and express the absolute determinant as an exponential of its log:

$$
\begin{aligned} p_\theta(\bx\mid\by) &= (2\pi)^{-n/2}\exp\left(-\frac{1}{2}\norm{\mathbf{u}}^2\right)\cdot \exp\left(\log\left|\det \frac{\partial \mathbf{u}}{\partial \bx}\right|\right)\\ &= \frac{1}{(2\pi)^{n/2}}\exp\left(-\left[\frac{1}{2}\norm{\mathbf{u}}^2 - \log\left|\det \frac{\partial \mathbf{u}}{\partial \bx}\right|\right]\right). \end{aligned}
$$

So the energy is the bracket and $Z = (2\pi)^{n/2}$. Then $-\log p = E + \frac{n}{2}\log 2\pi$, which is [](#bg-ebm-eq-flow-nll).

**Consistency.** Change the integration variable from $\bx$ to $\mathbf{u}$. Since $T_\theta$ is invertible, $d\mathbf{u} = \left|\det \partial\mathbf{u}/\partial\bx\right| d\bx$, and that factor is exactly the $\exp(\log|\det|)$ inside $\exp(-E)$:

$$
\int \exp\left(-E\right) d\bx = \int \exp\left(-\frac{1}{2}\norm{\mathbf{u}}^2\right)\left|\det \frac{\partial \mathbf{u}}{\partial \bx}\right| d\bx = \int \exp\left(-\frac{1}{2}\norm{\mathbf{u}}^2\right) d\mathbf{u} = (2\pi)^{n/2} = Z.   \blacksquare
$$

The last integral is P1 with $\sigma = 1$.

**Note.** The normaliser is enforced by invertibility and the determinant term. Drop the determinant from the loss and the density no longer integrates to one.
:::

:::{important} Key point

Every probabilistic model has an energy. What we call an explicit model is an energy chosen, or an architecture constrained, so that $Z$ is known. For quadratic energies that choice is also what forces a single bump.
:::

(bg-ebm-sec-ebm)=
## Energy-based models

:::{prf:definition}

An energy-based model is [](#bg-ebm-eq-boltzmann) with $E = E_\theta$, any network $E_\theta : \R^n \times \R^m \to \R$, subject only to $Z_\theta(\by)$ in [](#bg-ebm-eq-z) being finite. The integral in [](#bg-ebm-eq-z) is not computed; it is usually intractable [@lecun2006].
:::

Because no normaliser has to be computed, the energy can have any shape. On the toy pixel it can have two wells, one for each story: a narrow, deep well at 0 ppb and a wide, shallower well around 400 ppb. [](#bg-ebm-fig-1) shows that landscape and compares it with the single-Gaussian answer of Section 3.1.

:::{figure} ../images/bg-ebm/fig-1.svg
:label: bg-ebm-fig-1

The toy pixel [](#bg-ebm-eq-toy) as an energy landscape (top) and a density (bottom). The energy is $E(x) = -\log p(x \mid \by^\star)$, shifted so its minimum is zero; the surface width $\sigma_S = 40$ and plume width $\sigma_P = 120$ are fixed. The dashed grey curve is the best single Gaussian of Section 3.1, which peaks at the conditional mean in the valley. The deep, narrow surface well wins the MAP estimate even when the wide plume well holds a similar share of probability. Lower the typical plume enhancement until the wells merge to see the regime where Gaussian models are adequate. The source page has sliders for the plume fraction and the typical plume; the figure shows their defaults, 0.30 and 400 ppb.

*At the default settings:* Conditional mean **120 ppb**, MAP (lowest energy) **0 ppb**, Energy gap between well bottoms **1.95**, Probability of the plume story **0.30**.
:::

This situation is not new to anyone who has done Bayesian inference. An unnormalised posterior with an intractable evidence is the everyday case, and it is why MCMC exists. What is new in an EBM is only that $E_\theta$ is *learned from data* rather than written down.

One subtlety: the energy is only defined up to an additive term that depends on $\by$ alone, since such a term cancels between [](#bg-ebm-eq-boltzmann) and [](#bg-ebm-eq-z). Energy values are therefore meaningful only in comparison with other energies for the same observation.

(bg-ebm-sec-inference)=
## Inference without the partition function

The partition function $Z(\by)$ contains no $\bx$. Anything that differentiates with respect to $\bx$, or divides two densities at the same $\by$, removes it.

### Point estimate

```{math}
:label: bg-ebm-eq-map
\hat{\bx}_{\text{MAP}} = \argmin_{\bx} E_\theta(\bx, \by),
```

found by gradient descent on $\nabla_{\bx} E_\theta$. This is the same solver used for [](#bg-ebm-eq-map3dvar).

MAP picks the *deepest* well, not the one holding the most probability. On the toy pixel the bottom of each well has density $\pi_k / (\sigma_k\sqrt{2\pi})$, so the plume well only becomes the deeper one when $\pi_P/\sigma_P \gt \pi_S/\sigma_S$, that is when $\pi_P \gt 0.75$. A wide plume well can hold a large share of probability and still lose the MAP estimate.

### Relative probability

```{math}
:label: bg-ebm-eq-odds
\frac{p(\bx_1 \mid \by)}{p(\bx_2 \mid \by)} = \exp\left(E_\theta(\bx_2,\by) - E_\theta(\bx_1,\by)\right).
```

On the toy pixel, comparing the bottoms of the two wells gives a density ratio of $(0.3/120)/(0.7/40) \approx 0.14$, an energy gap of about 1.9. That compares two single values of $x$. It is not the probability that the plume story is true, which is $\pi_P = 0.3$ and is larger because the plume well is wider. Comparing whole stories means integrating over each well, which, without $Z$, needs samples (Section 6.5).

### The score

```{math}
:label: bg-ebm-eq-score
s(\bx) := \nabla_{\bx} \log p(\bx \mid \by) = -\nabla_{\bx} E_\theta(\bx, \by).
```

### Sampling with Langevin dynamics

The score is enough to draw samples. The ULA iterates, with step size $\eta$ and $\bxi_k \sim \N(\mathbf{0}, \bI)$,

```{math}
:label: bg-ebm-eq-langevin
\bx_{k+1} = \bx_k - \eta \nabla_{\bx} E_\theta(\bx_k, \by) + \sqrt{2\eta} \bxi_k .
```

Without the noise term this is gradient descent toward [](#bg-ebm-eq-map). With it, the chain approximately samples $p(\bx\mid\by)$ as $\eta \to 0$ and $k \to \infty$ [@roberts1996; @welling2011]. A finite step introduces bias, which MALA removes with an accept–reject step. The practical weakness is mixing: a chain started in the surface well of [](#bg-ebm-fig-1) may take a very long time to cross the barrier into the plume well.

### What is lost

Absolute probabilities have no formula. A question such as “how likely is an enhancement above 100 ppb?” must be answered by Monte Carlo with samples $\bx^{(k)}$ from [](#bg-ebm-eq-langevin):

```{math}
:label: bg-ebm-eq-mc
P(x \gt 100 \mid \by) \approx \frac{1}{K}\sum_{k=1}^{K} \mathbb{1}\left[x^{(k)} \gt 100\right],
```

where $\mathbb{1}[\cdot]$ is 1 if its argument is true and 0 otherwise, and $K$ is the number of samples. For the toy pixel the exact value is about 0.30: almost every plume case exceeds 100 ppb and almost no surface case does.

(bg-ebm-sec-learning)=
## Learning an energy

Inference survives without $Z$. Learning is where it causes trouble.

### Maximum likelihood and contrastive divergence

For one training pair, the log-likelihood from [](#bg-ebm-eq-boltzmann) is

```{math}
:label: bg-ebm-eq-mle
\log p_\theta(\bx_i \mid \by_i) = -E_\theta(\bx_i, \by_i) - \log Z_\theta(\by_i).
```

The gradient of the first term is easy. For the second, differentiate [](#bg-ebm-eq-z) under the integral sign:

```{math}
:label: bg-ebm-eq-gradlogz
\begin{aligned} \nabla_\theta \log Z_\theta(\by) &= \frac{1}{Z_\theta(\by)} \int \nabla_\theta \exp\left(-E_\theta(\bx,\by)\right) d\bx \\ &= \int \frac{\exp\left(-E_\theta(\bx,\by)\right)}{Z_\theta(\by)} \left(-\nabla_\theta E_\theta(\bx,\by)\right) d\bx \\ &= - \Ex_{\bx \sim p_\theta(\cdot\mid\by)}\left[\nabla_\theta E_\theta(\bx,\by)\right]. \end{aligned}
```

Substituting [](#bg-ebm-eq-gradlogz) into the gradient of [](#bg-ebm-eq-mle):

```{math}
:label: bg-ebm-eq-cd
\nabla_\theta \log p_\theta(\bx_i \mid \by_i) = \underbrace{-\nabla_\theta E_\theta(\bx_i, \by_i)}_{\text{lower energy on data}}  +  \underbrace{\Ex_{\bx \sim p_\theta(\cdot\mid\by_i)}\left[\nabla_\theta E_\theta(\bx, \by_i)\right]}_{\text{raise energy on model samples}} .
```

Training reaches equilibrium when samples from the model look like the data. The expectation needs samples from the current model, so an MCMC chain such as [](#bg-ebm-eq-langevin) runs inside every training step. Truncating that chain to a few steps gives CD [@hinton2002]. Persistent chains and replay buffers make it workable for images [@du2019], but it remains slow and prone to instability.

### Score matching

Equation [](#bg-ebm-eq-score) suggests another route: fit the score, which never involves $Z$. SM [@hyvarinen2005] minimises the expected squared difference between the model score and the data score. Integration by parts turns this into an objective that needs only data samples:

```{math}
:label: bg-ebm-eq-sm
J_{\text{SM}}(\theta) = \Ex_{p_{\text{data}}}\left[\operatorname{tr}\left(\nabla_{\bx} s_\theta(\bx)\right) + \frac{1}{2}\norm{s_\theta(\bx)}^2\right].
```

The trace of the Jacobian is expensive in high dimensions. DSM [@vincent2011] avoids it by perturbing the data, $\tilde{\bx} = \bx + \sigma\beps$ with $\beps \sim \N(\mathbf{0},\bI)$, and regressing onto the known score of the perturbation:

```{math}
:label: bg-ebm-eq-dsm
J_{\text{DSM}}(\theta) = \Ex_{\bx, \beps}\left[\norm{s_\theta(\bx + \sigma\beps) + \beps/\sigma}^2\right].
```

Training [](#bg-ebm-eq-dsm) across many noise levels $\sigma$ and sampling by annealed Langevin dynamics gives score-based generative models [@song2019]. The same idea underlies diffusion models [@ho2020; @song2021sde]. If $s_\theta$ is parameterised as $-\nabla_{\bx} E_\theta$, the result is an EBM. If it is an unconstrained network, it is a score model: it need not be the gradient of any energy, which is usually harmless in practice.

### Other routes

NCE [@gutmann2010] trains the energy as a classifier between data and samples from a known noise distribution, and learns $\log Z$ as an extra parameter. Song and Kingma [@song2021train] review all three families.

(bg-ebm-sec-hybrid)=
## Physics-informed hybrid

There is no need to learn the whole energy when a trusted RTM exists. Keep the likelihood from [](#bg-ebm-eq-lik) and learn only the prior:

```{math}
:label: bg-ebm-eq-hybrid
E_\theta(\bx, \by) = \frac{1}{2}\norm{\by - \Hop(\bx)}_{\bR^{-1}}^2 + R_\theta(\bx),
```

where $R_\theta(\bx) = -\log p_\theta(\bx) + \text{const}$ is a learned prior energy. Comparing with [](#bg-ebm-eq-neglogpost), this is 3D-Var with a learned background term. The posterior score splits the same way:

```{math}
:label: bg-ebm-eq-postscore
\nabla_{\bx} \log p(\bx\mid\by) = \bH(\bx)^\top \bR^{-1}\left(\by - \Hop(\bx)\right) + s_\theta(\bx),
```

with $\bH(\bx)$ the Jacobian of $\Hop$ at $\bx$ and $s_\theta = -\nabla_{\bx} R_\theta$. The prior is trained on plume fields alone, for example from LES runs or confirmed detections, with [](#bg-ebm-eq-dsm). No paired radiance is needed.

On the toy pixel, the ambiguity is a degeneracy of $\Hop$: methane absorption and surface absorption trade off against each other. A Gaussian prior turns the degeneracy into a single elongated ellipse centred on the 120 ppb compromise. A learned prior that knows surfaces come in discrete types and plumes are sparse splits it into the two wells of [](#bg-ebm-fig-1). The same structure appears in plug-and-play priors [@venkatakrishnan2013] and diffusion posterior sampling [@chung2023].

```{code-block} python
:caption: Hybrid energy and Langevin sampler in JAX. Setting the noise term to zero turns the sampler into a 3D-Var descent.
:label: bg-ebm-listing-2
import jax
import jax.numpy as jnp

def make_energy(H, R_inv, prior_energy):
    """Hybrid energy (Section 8): physics misfit plus learned prior."""
    def energy(x, y):
        r = y - H(x)
        return 0.5 * r @ R_inv @ r + prior_energy(x)
    return energy

def langevin(energy, x0, y, key, eta=1e-3, n_steps=500):
    """Unadjusted Langevin algorithm (Section 6.4). Returns one posterior sample."""
    grad_E = jax.grad(energy)                 # gradient with respect to x
    def step(x, k):
        xi = jax.random.normal(k, x.shape)
        x = x - eta * grad_E(x, y) + jnp.sqrt(2.0 * eta) * xi
        return x, None
    x, _ = jax.lax.scan(step, x0, jax.random.split(key, n_steps))
    return x
```

```{code-block} python
:caption: Training loss for the prior score $s_\theta$ on a batch of plume fields $\bx$.
:label: bg-ebm-listing-3
def dsm_loss(score_fn, params, x, key, sigma):
    """Denoising score matching (Section 7.2), one noise level."""
    eps = jax.random.normal(key, x.shape)
    x_noisy = x + sigma * eps
    residual = score_fn(params, x_noisy) + eps / sigma
    return jnp.mean(jnp.sum(residual ** 2, axis=-1))
```

(bg-ebm-sec-discussion)=
## When to use which

| Model | Output | Multimodal | Inference cost | Training |
|---|---|---|---|---|
| Regression | $\hat{\bx}$ | No, averages modes | One forward pass | Easy |
| 3D-Var | $\hat{\bx}$ and covariance | No | One optimisation | None; $\bB$, $\bR$ tuned |
| MDN or flow | Exact density | Yes, within architecture limits | One pass or inversion | Moderate |
| EBM | Unnormalised density | Yes | Optimisation or MCMC | Hard, because of $Z$ |
| Hybrid, Eq. [](#bg-ebm-eq-hybrid) | Unnormalised posterior | Yes | Optimisation or MCMC | Prior only, by DSM |

**Use an energy-based approach** when the posterior is genuinely multimodal or the prior is strongly non-Gaussian: plume versus surface artefact, sparse point sources, or regime changes in ocean fields.

**Avoid it** when the posterior is close to unimodal. In that case 3D-Var, or a regressor with an ensemble, is cheaper and far easier to validate. The wide-well setting of [](#bg-ebm-fig-1) is this regime.

**Expect these failure modes:**

- Langevin chains mix poorly between separated wells. Annealing over noise levels, as in score-based samplers, mitigates this.
- Contrastive-divergence training is unstable and sensitive to the sampler budget.
- Energy values are not calibrated probabilities. Calibration has to be checked through samples, for example with coverage tests on held-out simulated plumes.

For a stack that already has a differentiable RTM, the hybrid of Section 8 with a score-trained prior is the most stable choice. The physics stays interpretable, and learning is used only where the Gaussian assumption fails.

(bg-ebm-sec-summary)=
## Summary

A regressor trained with MSE is a single Gaussian of fixed width, so on an ambiguous pixel it returns the average of the explanations. Writing the posterior with Bayes and physics gives 3D-Var, which is also an energy with a known normaliser. Every probabilistic model can be written as an energy over a partition function; explicit models are those whose energy was restricted so the partition function can be computed. An energy-based model removes that restriction. Point estimates, odds and samples remain available because they do not need the partition function. Maximum-likelihood training does need it, which is why score matching and diffusion models, which learn only the gradient of the energy, are the practical way to train one. In geoscience, the natural use is as a learned prior next to a physical forward model.

:::{admonition} Sources and status
:class: dropdown

From the artifact "Energy-based models for geoscience inverse problems", a tutorial note of September 2026, converted on 8 December 2026.

Every section of the page is here, in its order. Changed in conversion: the numbered equations are labelled MyST maths and every reference to one is a link; the proofs are folded proofs and the propositions and definitions are proof blocks; the 23 references joined `references.bib` and are cited from it; the interactive energy landscape is a static SVG at its default settings, with its colours light and dark; the listings are code blocks with captions.

Not linked, because their pages are not on this site: nothing.
:::
