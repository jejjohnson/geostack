---
title: 'Persistency as a marked, thinned point process'
subtitle: "plumax · 2 · Persistency as a marked, thinned point process"
short_title: "plumax · 2 · Persistency"
description: "In this note, we derive what the persistency of a methane source actually measures. We start from a marked Poisson process of emission episodes, thin it twice (once by the satellite only looking at a few instants, once by the detector only catching some plumes), and end at a likelihood for the source parameters, a de-biased duty cycle and the time-averaged emission rate, which is the number an inventory really wants. In the last part we use the same model to compare sources, to forecast whether a source will be on in the future and to compute its total emission with honest error bars."
label: plumax-persistency
date: "2026-12-08"
keywords: [persistency, point process, thinning, Poisson, probability of detection, methane, derivation]
numbering:
  equation: false
---

+++ {"part": "abstract"}

In this note, we derive what the persistency of a methane source actually measures. We start from a marked Poisson process of emission episodes, thin it twice (once by the satellite only looking at a few instants, once by the detector only catching some plumes), and end at a likelihood for the source parameters, a de-biased duty cycle and the time-averaged emission rate, which is the number an inventory really wants. In the last part we use the same model to compare sources, to forecast whether a source will be on in the future and to compute its total emission with honest error bars. The [modeling cycle's persistency example](xref:geoknowledge#bg-cycle-persistency) climbs the same ladder of models in fewer steps; this page derives every rung.

+++

:::{important} TL;DR

If emission episodes start at random with rate $\rho$, last on average $\mu_\ell$ and are each detected with probability $p_d(Q, \vect{u}_k)$ given their emission rate $Q$ and the scene $\vect{u}_k$, then the probability that a valid overpass sees the source is:

$$
\pi_{\text{det},k} = 1 - \exp(-\rho \mu_\ell \mu_{p_d}(\vect{u}_k))
$$

So raw persistency mixes three things into one number: how often episodes start, how long they last and how detectable they are. With a known average detectability $\mu_{p_d}$, the maximum-likelihood duty cycle and the time-averaged emission rate are:

$$
\hat{\pi}_\text{on} = 1 - (1 - \hat{\pi}_\text{det})^{1 / \mu_{p_d}}
$$

$$
\mathbb{E}[E(t)] = \rho \mu_\ell \mu_Q
$$

We need six assumptions: 1) episodes start as a stationary Poisson process, 2) their marks (rate and duration) are independent of each other and of the start times, 3) each active episode is detected independently, 4) cloud and quality masking is independent of emission, 5) overpasses are far enough apart to be independent and 6) a detected overpass carries one plume with a measured rate. Practically speaking, snapshots can only ever identify the product $\rho \mu_\ell$, never $\rho$ and $\mu_\ell$ separately, and multiplying raw persistency by the mean detected rate underestimates the time-averaged emission because it drops every episode the detector misses.

In addition, the same model answers the questions we actually get asked. When detections are sparse the posterior is a Gamma, $\Lambda_\text{on} \mid \vect{d} \sim \mathrm{Gamma}(a_0 + N_{\mathcal{K}_\text{det}}, b_0 + \sum_k \mu_{p_d,k})$, so sources are compared through $\Lambda_\text{on}$ rather than raw persistency, and forecasts and totals come in closed form:

$$
\mathbb{P}(\text{on at } t_* \mid \vect{d}) = 1 - \left(\frac{b_\text{post}}{b_\text{post} + 1}\right)^{a_\text{post}}
$$

$$
\mathbb{E}[E_\text{tot}(\mathcal{T}^{(b)}) \mid \vect{d}] = \vert \mathcal{T}^{(b)} \vert \mu_Q \frac{a_\text{post}}{b_\text{post}}
$$

Two more assumptions are needed for this part: 7) detections are sparse and the prior is Gamma, and 8) the accounting window is long compared with the episodes. The total's uncertainty splits into the source's own year-to-year variability and our uncertainty about $\Lambda_\text{on}$, and with a handful of detections per year the second is the larger by far.
:::

:::{tip} ELI5 · what does persistency really count?

Imagine a lamp in a far-away window that switches on and off at random. You glance at it once every couple of days, sometimes there is **fog** and you cannot see the window at all, and even when it is clear you only **notice** the lamp if it is bright enough. Persistency is the fraction of clear glances where you saw it on. It is not the fraction of time the lamp is on, because a dim lamp that is always on would look like it **flickers**. To get back to the truth you need to know how good your eyes are.
:::

## The problem

A satellite like Sentinel-2 or EMIT looks at a facility on a handful of overpasses per month. Some of those overpasses are cloudy or fail quality checks, and on the rest a plume detector either flags the site or not, with a rate estimate when it does. Persistency is usually reported as the number of detections divided by the number of valid overpasses. However, the source itself is a process in continuous time (episodes that start, last a while and stop, each with its own rate), and the satellite only samples it at a few instants with an imperfect detector. So what we want is a model that connects the two: given the emission process, what is the distribution of the detection series, and given a detection series, what can we say about the source?

```{code-block} text
  emission episodes
  Poisson starts, rate ρ
  marks m = (Q, \ell)
          │
          ▼
  sample at overpass tₖ
  "is any episode active?"
          │
          ▼
  validity thinning
  cloud / QA, p_obs(uₖ)
          │
          ▼
  detection thinning
  POD, p_d(Q, uₖ)
          │
          ▼
  observed per overpass
  vₖ, dₖ, and Q̂ₖ if dₖ = 1
```

:::{note} Running example · An intermittent oil-and-gas site over one year

| Quantity | Symbol | Value | Unit |
|---|---|---|---|
| Episode start rate | $\rho$ | 0.5 | day⁻¹ |
| Mean episode duration (exponential) | $\mu_\ell$ | 0.25 | day |
| Emission rate, lognormal (median, log-sd) | $Q$ | 1 000, 1.0 | kg h⁻¹, — |
| POD: logistic in $\log Q$, 50 % point, width | $Q_{50}, w$ | 1 500, 0.4 | kg h⁻¹, — |
| Revisit, record length | $\Delta t_\text{rev}, \vert\mathcal{T}^{(b)}\vert$ | 2.5, 365 | day |
| Probability an overpass is valid | $p_\text{obs}$ | 0.6 | — |
| Observed record: valid overpasses, detections | $N_{\mathcal{K}_\text{valid}}, N_{\mathcal{K}_\text{det}}$ | 88, 4 | — |
| Second site B (Part 4): windier scenes, record | $\mu_{p_d}, N_{\mathcal{K}_\text{valid}}, N_{\mathcal{K}_\text{det}}$ | 0.18, 88, 3 | — |
:::

## Symbols

Let's fix some notation first. $t \in \mathbb{R}$ is time and $i$ indexes emission episodes. The overpasses happen at times $t_k \in \mathcal{T}_y$, with $k = 1, \ldots, N_{\mathcal{T}_y}$, and $\mathcal{K}_\text{valid} \subseteq \mathcal{T}_y$ are the ones that pass the cloud and quality checks, split further into the detected ones $\mathcal{K}_\text{det}$ and the non-detected ones $\mathcal{K}_\text{nd}$. We use $\rho$ for the intensity (as is standard for point processes, since $\lambda$ is wavelength). Each episode carries a mark, its emission rate $Q$ (the classic plume symbol) and its duration $\ell$, and as usual a random variable and its value share one symbol, so $Q$ and $\ell$ are also the integration variables. The marks live in $\mathcal{M} = \mathbb{R}_{>0} \times \mathbb{R}_{>0}$ and episodes are points of $\mathcal{C} = \mathbb{R} \times \mathcal{M}$. Scene conditions (wind speed, albedo, solar zenith angle) are exogenous inputs, so they get $\vect{u}_k \in \mathbb{R}^{D_u}$.

| Symbol | Meaning | Shape | Unit |
|---|---|---|---|
| $\tau_i$ | start time of episode $i$ | $\mathbb{R}$ | day |
| $Q_i$, $\ell_i$ | emission rate and duration of episode $i$ (its mark) | $\mathbb{R}_{>0}$, $\mathbb{R}_{>0}$ | kg h⁻¹, day |
| $\rho$ | rate at which episodes start | $\mathbb{R}_{>0}$ | day⁻¹ |
| $f_Q(Q; \gvect{\theta}_Q)$, $f_\ell(\ell)$ | densities of rate and duration | $\mathbb{R}_{\ge 0}$ | (kg h⁻¹)⁻¹, day⁻¹ |
| $\mu_Q$, $\mu_\ell$ | mean rate, mean duration | $\mathbb{R}_{>0}$ | kg h⁻¹, day |
| $\Lambda(A)$, $N(A)$ | intensity measure and count of episodes in a set $A$ | $\mathbb{R}_{\ge 0}$, $\mathbb{N}$ | — |
| $A_k$ | set of (start, mark) values that make an episode active at $t_k$ | $\subset \mathcal{C}$ | — |
| $\Lambda_\text{on}$ | mean number of active episodes, $\rho \mu_\ell$ | $\mathbb{R}_{\ge 0}$ | — |
| $\pi_\text{on}$ | duty cycle: probability the source is on at a given time | $[0, 1]$ | — |
| $\vect{u}_k$ | scene conditions at overpass $k$ | $\mathbb{R}^{D_u}$ | mixed |
| $p_d(Q, \vect{u})$, $\mu_{p_d}(\vect{u})$ | probability of detection (POD) of one episode; its average over $f_Q$ | $[0, 1]$ | — |
| $p_\text{obs}(\vect{u})$ | probability an overpass is valid | $[0, 1]$ | — |
| $v_k$, $d_k$; $\vect{v}$, $\vect{d}$ | valid flag, detection flag; stacked over overpasses | $\{0, 1\}$; $\{0, 1\}^{N_{\mathcal{T}_y}}$ | — |
| $\mat{U}$ | scene conditions stacked over overpasses | $\mathbb{R}^{N_{\mathcal{T}_y} \times D_u}$ | mixed |
| $N_{\mathcal{K}_\text{valid}}$, $N_{\mathcal{K}_\text{det}}$ | number of valid, detected overpasses | $\mathbb{N}$ | — |
| $N_\text{det}(A_k)$ | number of detected episodes among those active at $t_k$ | $\mathbb{N}$ | — |
| $\hat{Q}_k$ | reported emission rate when $d_k = 1$ | $\mathbb{R}_{>0}$ | kg h⁻¹ |
| $\pi_{\text{det},k}$, $\hat{\pi}_\text{det}$ | detection probability at a valid overpass; raw persistency | $[0, 1]$ | — |
| $E(t)$ | instantaneous emission rate of the source | $\mathbb{R}_{\ge 0}$ | kg h⁻¹ |
| $a_0, b_0$; $a_\text{post}, b_\text{post}$ | shape and rate of the Gamma prior; of the posterior | $\mathbb{R}_{>0}$ | — |
| $b_\text{data}$ | summed detectability of the valid overpasses | $\mathbb{R}_{\ge 0}$ | — |
| $\pi_\text{thr}$, $\Lambda_\text{thr}$ | duty-cycle threshold for "persistent"; matching $\Lambda_\text{on}$ | $[0, 1)$, $\mathbb{R}_{\ge 0}$ | — |
| $\Delta t_\text{rev}$, $\Delta t_\text{lag}$, $t_*$ | revisit; forecast lag; future time | $\mathbb{R}_{>0}$, $\mathbb{R}_{\ge 0}$, $\mathbb{R}$ | day |
| $F_\ell(\ell)$ | distribution function of the duration | $[0, 1]$ | — |
| $\mathcal{T}^{(b)}$, $E_\text{tot}(\mathcal{T}^{(b)})$ | accounting block (e.g. one year); total emission over it | $\subset \mathbb{R}$, $\mathbb{R}_{\ge 0}$ | day, kg |

(plumax-persistency-part-1)=
## Part 1 · From emission episodes to "the source is on"

We start from the most general object we need, a Poisson process, and we put the episodes on it as points in a space of (start time, rate, duration). The plan is fairly simple. We write down the intensity measure that our assumptions give, then we work out which region of that space corresponds to "active at the overpass time", and we compute how many episodes we expect in it. Since the count in any region of a Poisson process is a Poisson random variable, the probability that the source is off at an overpass is just the probability of zero points in that region, and the duty cycle falls out of it.

(plumax-persistency-start)=
### Start · The Poisson process on a mark space

A Poisson process on a space $\mathcal{C}$ with intensity measure $\Lambda$ is a random collection of points such that, for any region $A \subseteq \mathcal{C}$, the count of points in $A$ is Poisson distributed with mean $\Lambda(A)$:

$$
\mathbb{P}(N(A) = n) = \frac{\Lambda(A)^n}{n!} \exp(-\Lambda(A))
$$

and counts in disjoint regions are independent. In addition, it has a property we will lean on several times, which is conditional uniformity: given $N(A) = n$, the $n$ points in $A$ are independent and identically distributed with distribution $\Lambda(\cdot) / \Lambda(A)$ restricted to $A$. So a Poisson process is really "a Poisson number of independent points", and every result below comes from conditioning on the count and then summing it back out.

:::{prf:assumption} A1 · Stationary Poisson starts
:label: plumax-persistency-a1

Let's assume that the episodes start at times $\tau_i$ that form a homogeneous Poisson process on $\mathbb{R}$ with rate $\rho$, so starts do not cluster, do not follow a schedule and have no trend over the record.

$$
\Lambda_\tau(\mathrm{d}\tau) = \rho \mathrm{d}\tau
$$

*Breaks for scheduled venting (periodic starts) or upset cascades (clustered starts); then use a renewal or Cox/Hawkes process.*
:::

:::{prf:assumption} A2 · Independent marks
:label: plumax-persistency-a2

Let's also assume that every episode carries a mark $(Q_i, \ell_i)$ drawn independently of everything else, and that rate and duration are independent of each other.

$$
(Q_i, \ell_i) \sim f_Q(Q) f_\ell(\ell)
$$

*Breaks when large leaks also last longer (repairs take time); then $\mathbb{E}[\ell p_d(Q)] \neq \mu_\ell \mu_{p_d}$ and the length bias of Step 5 acts on $Q$ too.*
:::

(plumax-persistency-step-1)=
### Step 1 · Write the intensity on (start, rate, duration) *(uses [A1](#plumax-persistency-a1), [A2](#plumax-persistency-a2))*

Independent marks on a Poisson process give another Poisson process on the product space (the marking theorem, whose proof is exactly the conditioning argument we do by hand in Step 8), so we will have:

$$
\mathcal{M} = \mathbb{R}_{>0} \times \mathbb{R}_{>0}
$$

$$
\mathcal{C} = \mathbb{R} \times \mathcal{M}
$$

$$
\Lambda(\mathrm{d}\tau, \mathrm{d}Q, \mathrm{d}\ell) = \rho f_Q(Q) f_\ell(\ell) \mathrm{d}\tau \mathrm{d}Q \mathrm{d}\ell
$$

where a point $(\tau, Q, \ell)$ is one episode. This is the whole emission model in one line. Notice that $\rho$ has units of day⁻¹ and both densities integrate to one, so $\Lambda$ of a region is just "expected number of episodes in it", which is dimensionless.

(plumax-persistency-step-2)=
### Step 2 · Find the region of episodes active at an overpass

An episode is active at $t_k$ if it started before $t_k$ and has not finished yet, so the set of points that make the source "on" at $t_k$ is:

$$
A_k = \{(\tau, Q, \ell) \in \mathcal{C} : t_k - \ell \lt \tau \le t_k\}
$$

This turns a question about time ("is the source on now?") into a question about counting points in a region ("is $A_k$ empty?"). The region is a wedge in the $(\tau, \ell)$ plane: long episodes can have started a long time ago and still be on, whereas short ones must have started just before the overpass. The rate $Q$ does not enter at all, since being on does not depend on how much is emitted.

(plumax-persistency-step-3)=
### Step 3 · Compute the expected number of active episodes

So we integrate the intensity over the wedge, one variable at a time, starting with the start time:

$$
\Lambda(A_k) = \int_0^\infty \int_0^\infty \int_{\mathbb{R}} \mathbf{1}[t_k - \ell \lt \tau \le t_k] \rho f_Q(Q) f_\ell(\ell) \mathrm{d}\tau \mathrm{d}Q \mathrm{d}\ell
$$

$$
\int_{\mathbb{R}} \mathbf{1}[t_k - \ell \lt \tau \le t_k] \mathrm{d}\tau = \ell
$$

$$
\Lambda(A_k) = \rho \int_0^\infty \ell f_\ell(\ell) \mathrm{d}\ell \int_0^\infty f_Q(Q) \mathrm{d}Q
$$

$$
\Lambda(A_k) = \rho \mu_\ell
$$

We define $\Lambda_\text{on} = \rho \mu_\ell$. It does not depend on $t_k$, which is the stationarity of A1 showing up, and it only depends on the mean duration, not on its distribution (this is the same result as Little's law, or the mean occupancy of an M/G/∞ queue). So a source with frequent short episodes and one with rare long episodes look identical to a single snapshot when their $\rho \mu_\ell$ agree.

(plumax-persistency-step-4)=
### Step 4 · Use the void probability

The source is off at $t_k$ exactly when $A_k$ holds no points, and from the Start with $n = 0$ we will have:

$$
\mathbb{P}(N(A_k) = 0) = \exp(-\Lambda_\text{on})
$$

$$
\pi_\text{on} = \mathbb{P}(N(A_k) \ge 1) = 1 - \exp(-\rho \mu_\ell)
$$

:::{important} Result · duty cycle

$$
\pi_\text{on} = 1 - \exp(-\rho \mu_\ell)
$$

So the fraction of time the source is on is set by the mean number of active episodes, and it saturates at one when episodes overlap a lot.
:::

For small $\Lambda_\text{on}$, $\pi_\text{on} \approx \rho \mu_\ell$, which is the intuitive "episodes per day times days per episode". However, once episodes start to overlap the duty cycle grows slower than $\rho \mu_\ell$, since a second episode during the first does not make the source "more on". Furthermore, the number of active episodes itself is $N(A_k) \sim \mathrm{Poisson}(\Lambda_\text{on})$, which we need in the next part, because each of them is a separate chance for the detector.

(plumax-persistency-part-2)=
## Part 2 · From "on" to "detected": thinning by the detector

However, a satellite does not see "on", it sees "detected". So in this part we keep each active episode with a probability that depends on its rate and on the scene, which is a thinning of the Poisson process. We first work out the mark distribution of one active episode (using conditional uniformity), then the probability that one active episode is detected, then the count of detected episodes given the count of active ones (a binomial), and finally we sum the active count back out. The punchline is that the detected episodes are again Poisson with a smaller mean, so the persistency formula has the same shape as the duty cycle with $\rho \mu_\ell$ replaced by $\rho \mu_\ell \mu_{p_d}$.

:::{tip} ELI5 · what is thinning?

Imagine raindrops falling on a pavement at random, and you only count the ones that land on a **white tile**. Each drop is kept or ignored by a **coin flip** that does not care about the other drops. The kept drops still fall "at random", just less often. Thinning a Poisson process works the same way: the survivors are **still Poisson**, with the rate multiplied by the chance of being kept.
:::

:::{prf:assumption} A3 · Independent detection
:label: plumax-persistency-a3

Let's assume that each episode active at $t_k$ is detected with probability $p_d(Q_i, \vect{u}_k)$, independently of the other episodes, and that an overpass reports a detection when at least one active episode is detected.

$$
d_k = \mathbf{1}[N_\text{det}(A_k) \ge 1]
$$

*Breaks when two active episodes overlap in the same plume, since the detector sees their summed rate; then detection depends on $\sum_i Q_i$, not on each $Q_i$.*
:::

(plumax-persistency-step-5)=
### Step 5 · Find the mark distribution of one active episode *(uses [A2](#plumax-persistency-a2))*

By conditional uniformity, given $N(A_k) = n$, each active episode is an independent draw from the intensity restricted to $A_k$ and normalised. Calling its density $p_k$, and the marginal density of its mark $p_\text{act}$, we will have:

$$
p_k(\tau, Q, \ell) = \frac{\rho f_Q(Q) f_\ell(\ell) \mathbf{1}[t_k - \ell \lt \tau \le t_k]}{\Lambda_\text{on}}
$$

$$
p_\text{act}(Q, \ell) = \int_{\mathbb{R}} p_k(\tau, Q, \ell) \mathrm{d}\tau = \frac{\rho f_Q(Q) \ell f_\ell(\ell)}{\rho \mu_\ell}
$$

$$
p_\text{act}(Q, \ell) = f_Q(Q) \frac{\ell f_\ell(\ell)}{\mu_\ell}
$$

This is an important nuance. The duration of an active episode is *length-biased*, $\ell f_\ell(\ell) / \mu_\ell$, since a long episode spans more possible overpass times and is therefore more likely to be the one caught. However, because A2 makes $Q$ independent of $\ell$, the rate of an active episode still has the plain density $f_Q$. If big leaks last longer, this factorisation breaks, and the snapshot over-samples big leaks even before the detector does anything.

(plumax-persistency-step-6)=
### Step 6 · Probability that one active episode is detected *(uses [A3](#plumax-persistency-a3))*

So we average the POD over the mark density of an active episode from Step 5:

$$
\mathbb{P}(\text{detected} \mid \text{active}, \vect{u}_k) = \int_0^\infty \int_0^\infty p_d(Q, \vect{u}_k) f_Q(Q) \frac{\ell f_\ell(\ell)}{\mu_\ell} \mathrm{d}Q \mathrm{d}\ell
$$

$$
\int_0^\infty \frac{\ell f_\ell(\ell)}{\mu_\ell} \mathrm{d}\ell = 1
$$

$$
\mu_{p_d}(\vect{u}_k) = \int_0^\infty p_d(Q, \vect{u}_k) f_Q(Q) \mathrm{d}Q = \mathbb{E}_{f_Q}[p_d(Q, \vect{u}_k)]
$$

where $\mu_{p_d}(\vect{u}_k)$ is the detectability of this source in this scene. It depends on the scene through the POD (a calm, bright scene gives a higher $\mu_{p_d}$ than a windy, dark one) and on the source through $f_Q$, which is why a weak source and a strong source in the same scene have different persistencies even with the same duty cycle.

(plumax-persistency-step-7)=
### Step 7 · Count detected episodes given the active count *(uses [A3](#plumax-persistency-a3))*

Given $n$ active episodes, each is detected independently with the same probability $\mu_{p_d}(\vect{u}_k)$ (independent by A3, the same because the marks are iid by Step 5), so the detected count is binomial. Writing $\mu_{p_d,k} = \mu_{p_d}(\vect{u}_k)$, we will have:

$$
\mathbb{P}(N_\text{det}(A_k) = j \mid N(A_k) = n) = \frac{n!}{j! (n - j)!} \mu_{p_d,k}^j (1 - \mu_{p_d,k})^{n - j}
$$

for $0 \le j \le n$, and zero otherwise. Note that the coin flips are averaged over the marks, which is allowed here because each flip only depends on its own episode's mark and the marks are independent.

(plumax-persistency-step-8)=
### Step 8 · Sum out the active count

Now we multiply by the Poisson probability of $n$ active episodes from Step 4 and sum over every $n \ge j$:

$$
\mathbb{P}(N_\text{det}(A_k) = j) = \sum_{n=j}^\infty \frac{\Lambda_\text{on}^n}{n!} \exp(-\Lambda_\text{on}) \frac{n!}{j! (n - j)!} \mu_{p_d,k}^j (1 - \mu_{p_d,k})^{n - j}
$$

$$
\mathbb{P}(N_\text{det}(A_k) = j) = \frac{(\mu_{p_d,k} \Lambda_\text{on})^j}{j!} \exp(-\Lambda_\text{on}) \sum_{n=j}^\infty \frac{((1 - \mu_{p_d,k}) \Lambda_\text{on})^{n - j}}{(n - j)!}
$$

$$
\mathbb{P}(N_\text{det}(A_k) = j) = \frac{(\mu_{p_d,k} \Lambda_\text{on})^j}{j!} \exp(-\Lambda_\text{on}) \sum_{r=0}^\infty \frac{((1 - \mu_{p_d,k}) \Lambda_\text{on})^r}{r!}
$$

$$
\mathbb{P}(N_\text{det}(A_k) = j) = \frac{(\mu_{p_d,k} \Lambda_\text{on})^j}{j!} \exp(-\Lambda_\text{on}) \exp((1 - \mu_{p_d,k}) \Lambda_\text{on})
$$

$$
\mathbb{P}(N_\text{det}(A_k) = j) = \frac{(\mu_{p_d,k} \Lambda_\text{on})^j}{j!} \exp(-\mu_{p_d,k} \Lambda_\text{on})
$$

In the second line we split $\Lambda_\text{on}^n = \Lambda_\text{on}^j \Lambda_\text{on}^{n-j}$ and pulled everything that does not depend on $n$ out of the sum, in the third we relabelled $r = n - j$, and in the fourth we recognised the series of the exponential. As seen above, the result is the Poisson pmf with mean $\mu_{p_d,k} \Lambda_\text{on}$. This is the thinning theorem, and it is also the argument behind the marking theorem we used in Step 1.

(plumax-persistency-step-9)=
### Step 9 · The probability of a detection at a valid overpass *(uses [A3](#plumax-persistency-a3))*

By A3, the overpass reports a detection when at least one episode is detected, so we take one minus the $j = 0$ term:

$$
\pi_{\text{det},k} = \mathbb{P}(d_k = 1 \mid \vect{u}_k) = 1 - \mathbb{P}(N_\text{det}(A_k) = 0)
$$

:::{important} Result · persistency at one overpass

$$
\pi_{\text{det},k} = 1 - \exp(-\rho \mu_\ell \mu_{p_d}(\vect{u}_k))
$$

So persistency is the duty cycle formula with the mean number of active episodes replaced by the mean number of *detectable* active episodes.
:::

This is where the "always on but looks intermittent" effect comes from. Take a source that is basically always on, $\Lambda_\text{on} = 3$ so $\pi_\text{on} = 0.95$, with the detectability of our running example, $\mu_{p_d} = 0.37$. Then $\pi_\text{det} = 1 - \exp(-1.11) = 0.67$, so a third of the clear overpasses miss a source that is on 95 % of the time. In addition, the formula is not symmetric in its inputs: $\pi_\text{det} \le \pi_\text{on}$ always, with equality only when $\mu_{p_d} = 1$, so raw persistency is a lower bound on the duty cycle.

(plumax-persistency-part-3)=
## Part 3 · From persistency back to the source

So far we went forward, from the source to one overpass. In this last part we go backwards. First we add the cloud and quality thinning and show that it does not bias persistency, it only costs samples. Then we check when overpasses are independent, which lets us write the likelihood of the whole detection series. From that likelihood we get a closed-form de-biased duty cycle, and once we also use the rates of the detected plumes, we can de-bias the rate distribution and get the time-averaged emission rate. That last number is one step further than persistency, and it is really the one that matters for an inventory.

:::{prf:assumption} A4 · Validity is independent of emission
:label: plumax-persistency-a4

Let's assume that whether an overpass is valid (clouds, sun glint, QA flags) depends only on the scene, and not on whether the source is emitting.

$$
v_k \sim \mathrm{Bernoulli}(p_\text{obs}(\vect{u}_k)) \text{ independently of } N(A_k)
$$

*Breaks when the detector's QA rejects scenes because of the plume itself, or when operations depend on weather (e.g. venting on windy days); then model $v_k$ and $d_k$ jointly.*
:::

(plumax-persistency-step-10)=
### Step 10 · Raw persistency and its expectation *(uses [A4](#plumax-persistency-a4))*

Raw persistency is the fraction of valid overpasses with a detection. Conditioning on the valid flags and scenes, and using A4 to say that $v_k = 1$ does not change the detection probability, we will have:

$$
\hat{\pi}_\text{det} = \frac{\sum_{k} v_k d_k}{\sum_{k} v_k} = \frac{N_{\mathcal{K}_\text{det}}}{N_{\mathcal{K}_\text{valid}}}
$$

$$
\mathbb{E}[d_k \mid v_k = 1, \vect{u}_k] = \mathbb{E}[d_k \mid \vect{u}_k] = \pi_{\text{det},k}
$$

$$
\mathbb{E}[\hat{\pi}_\text{det} \mid \vect{v}, \mat{U}] = \frac{1}{N_{\mathcal{K}_\text{valid}}} \sum_{k \in \mathcal{K}_\text{valid}} \left(1 - \exp(-\rho \mu_\ell \mu_{p_d}(\vect{u}_k))\right)
$$

where $\vect{v} \in \{0, 1\}^{N_{\mathcal{T}_y}}$ stacks the valid flags and $\mat{U} \in \mathbb{R}^{N_{\mathcal{T}_y} \times D_u}$ stacks the scenes as rows. So under A4 clouds do not bias persistency, they just throw away overpasses. However, persistency is an average over the valid scenes, so a site that is mostly seen in calm summer conditions gets a higher persistency than the same site seen in windy winter conditions, even with identical emissions. This is why we should compare $\rho \mu_\ell$ across sites, not $\hat{\pi}_\text{det}$.

:::{prf:assumption} A5 · Independent overpasses
:label: plumax-persistency-a5

Let's assume that the revisit $\Delta t_\text{rev}$ is long compared with the episode durations, so that hardly any episode is active at two overpasses, and that the scene of one overpass does not affect the detection at another.

$$
\Lambda(A_k \cap A_{k+1}) \ll \Lambda_\text{on}
$$

*Breaks for multi-day episodes or sub-daily revisits (e.g. geostationary sensors); then the detection series is a correlated binary process and the likelihood needs pairwise terms.*
:::

(plumax-persistency-step-11)=
### Step 11 · Check how much two overpasses overlap *(uses [A5](#plumax-persistency-a5))*

An episode is active at both $t_k$ and $t_{k+1} = t_k + \Delta t_\text{rev}$ when it started before $t_k$ and ends after $t_{k+1}$. So we repeat Step 3 on the intersection:

$$
A_k \cap A_{k+1} = \{(\tau, Q, \ell) : t_k + \Delta t_\text{rev} - \ell \lt \tau \le t_k\}
$$

$$
\int_{\mathbb{R}} \mathbf{1}[t_k + \Delta t_\text{rev} - \ell \lt \tau \le t_k] \mathrm{d}\tau = \max(\ell - \Delta t_\text{rev}, 0)
$$

$$
\Lambda(A_k \cap A_{k+1}) = \rho \mathbb{E}[\max(\ell - \Delta t_\text{rev}, 0)]
$$

$$
\Lambda(A_k \cap A_{k+1}) = \rho \mu_\ell \exp(-\Delta t_\text{rev} / \mu_\ell)
$$

where the last line holds for exponential durations, using $\mathbb{E}[\max(\ell - \Delta t_\text{rev}, 0)] = \mu_\ell \exp(-\Delta t_\text{rev} / \mu_\ell)$ (memorylessness). For our example $\Delta t_\text{rev} / \mu_\ell = 10$, so the shared part is $5.7 \times 10^{-6}$ against $\Lambda_\text{on} = 0.125$, and since Poisson counts on disjoint sets are independent, the overpasses are independent to a very good approximation. Practically speaking, this is a one-line check worth running for every site, because durations with heavy tails (a leak that stays open for weeks) make it fail fast.

(plumax-persistency-step-12)=
### Step 12 · Write the likelihood of the detection series *(uses [A4](#plumax-persistency-a4), [A5](#plumax-persistency-a5))*

With independent overpasses, the likelihood of the detection flags is a product of Bernoullis over the valid overpasses, each with the probability from Step 9. Writing $\mu_{p_d,k} = \mu_{p_d}(\vect{u}_k; \gvect{\theta}_Q)$, we will have:

$$
p(\vect{d} \mid \vect{v}, \mat{U}; \Lambda_\text{on}, \gvect{\theta}_Q) = \prod_{k \in \mathcal{K}_\text{valid}} \pi_{\text{det},k}^{d_k} (1 - \pi_{\text{det},k})^{1 - d_k}
$$

$$
\log p(\vect{d} \mid \vect{v}, \mat{U}; \Lambda_\text{on}, \gvect{\theta}_Q) = \sum_{k \in \mathcal{K}_\text{det}} \log(1 - \exp(-\Lambda_\text{on} \mu_{p_d,k})) - \sum_{k \in \mathcal{K}_\text{nd}} \Lambda_\text{on} \mu_{p_d,k}
$$

:::{important} Result · likelihood of a persistency record

$$
\log p(\vect{d} \mid \vect{v}, \mat{U}; \Lambda_\text{on}, \gvect{\theta}_Q) = \sum_{k \in \mathcal{K}_\text{det}} \log(1 - \exp(-\Lambda_\text{on} \mu_{p_d,k})) - \sum_{k \in \mathcal{K}_\text{nd}} \Lambda_\text{on} \mu_{p_d,k}
$$

So a non-detection under good conditions (large $\mu_{p_d,k}$) is strong evidence that the source was off, whereas a non-detection under bad conditions is barely evidence at all.
:::

There are two identifiability results hiding in this expression. First, $\rho$ and $\mu_\ell$ only enter through $\Lambda_\text{on} = \rho \mu_\ell$, so snapshot data can never tell frequent short episodes from rare long ones. To separate them we need revisits shorter than the episodes (geostationary or aircraft time series) or prior knowledge of the durations. Second, $\Lambda_\text{on}$ and $\gvect{\theta}_Q$ trade off through the product $\Lambda_\text{on} \mu_{p_d,k}$: "often on and weak" fits the flags as well as "rarely on and strong". The flags alone cannot break this, which is why the rates of the detected plumes are needed (Step 14).

(plumax-persistency-step-13)=
### Step 13 · Solve for the duty cycle with constant detectability

When every valid overpass has the same detectability, $\mu_{p_d,k} = \mu_{p_d}$, the likelihood only depends on the counts. So we differentiate with respect to $\Lambda_\text{on}$, set it to zero and solve, which gives us:

$$
\frac{\partial \log p}{\partial \Lambda_\text{on}} = N_{\mathcal{K}_\text{det}} \frac{\mu_{p_d} \exp(-\Lambda_\text{on} \mu_{p_d})}{1 - \exp(-\Lambda_\text{on} \mu_{p_d})} - (N_{\mathcal{K}_\text{valid}} - N_{\mathcal{K}_\text{det}}) \mu_{p_d} = 0
$$

$$
\frac{\exp(-\Lambda_\text{on} \mu_{p_d})}{1 - \exp(-\Lambda_\text{on} \mu_{p_d})} = \frac{N_{\mathcal{K}_\text{valid}} - N_{\mathcal{K}_\text{det}}}{N_{\mathcal{K}_\text{det}}}
$$

$$
\exp(-\hat{\Lambda}_\text{on} \mu_{p_d}) = \frac{N_{\mathcal{K}_\text{valid}} - N_{\mathcal{K}_\text{det}}}{N_{\mathcal{K}_\text{valid}}} = 1 - \hat{\pi}_\text{det}
$$

$$
\hat{\Lambda}_\text{on} = -\frac{\log(1 - \hat{\pi}_\text{det})}{\mu_{p_d}}
$$

In the third line we used that if a ratio $e / (1 - e)$ equals $c_\text{nd} / c_\text{det}$, then $e = c_\text{nd} / (c_\text{nd} + c_\text{det})$, here with $e = \exp(-\Lambda_\text{on} \mu_{p_d})$ and the two counts. Plugging $\hat{\Lambda}_\text{on}$ into the duty cycle of Step 4 (maximum likelihood is invariant to reparameterisation), we will have:

:::{important} Result · de-biased duty cycle

$$
\hat{\pi}_\text{on} = 1 - \exp(-\hat{\Lambda}_\text{on}) = 1 - (1 - \hat{\pi}_\text{det})^{1 / \mu_{p_d}}
$$

So the duty cycle is the raw persistency "inflated" by the inverse detectability, in the exponent rather than as a plain division.
:::

A few sanity checks. With a perfect detector, $\mu_{p_d} = 1$ and $\hat{\pi}_\text{on} = \hat{\pi}_\text{det}$. For small persistency, $(1 - \hat{\pi}_\text{det})^{1 / \mu_{p_d}} \approx 1 - \hat{\pi}_\text{det} / \mu_{p_d}$, so the correction reduces to the simple $\hat{\pi}_\text{det} / \mu_{p_d}$, which is only the sparse limit. If every valid overpass is a detection, $\hat{\pi}_\text{det} = 1$ and $\hat{\Lambda}_\text{on} = \infty$: the data say "always on" and cannot say how many episodes overlap. When $\mu_{p_d,k}$ varies across overpasses there is no closed form, but the log-likelihood of Step 12 is concave in $\Lambda_\text{on}$, so a few Newton steps are enough.

:::{prf:assumption} A6 · One quantified plume per detection
:label: plumax-persistency-a6

Lastly, we assume that a detected overpass carries exactly one detected episode, and that its rate is measured without error.

$$
N_\text{det}(A_k) = 1 \text{ when } d_k = 1
$$

$$
\hat{Q}_k = Q_i
$$

*Breaks for strongly persistent sources ($\Lambda_\text{on} \mu_{p_d}$ near one) or noisy quantification; then use the max or sum of the detected rates, and convolve $f_Q$ with the quantification error.*
:::

(plumax-persistency-step-14)=
### Step 14 · Find the distribution of detected rates *(uses [A3](#plumax-persistency-a3), [A6](#plumax-persistency-a6))*

By Bayes, the rate of a detected episode is the rate of an active episode (which is $f_Q$ by Step 5) reweighted by its chance of being detected, so we will have:

$$
f_\text{det}(Q \mid \vect{u}_k) = \frac{\mathbb{P}(\text{detected} \mid Q, \vect{u}_k) f_Q(Q)}{\mathbb{P}(\text{detected} \mid \vect{u}_k)}
$$

$$
f_\text{det}(Q \mid \vect{u}_k) = \frac{p_d(Q, \vect{u}_k) f_Q(Q; \gvect{\theta}_Q)}{\mu_{p_d}(\vect{u}_k; \gvect{\theta}_Q)}
$$

Multiplying the Bernoulli likelihood of Step 12 by this density at every detected overpass gives the joint likelihood of flags and rates:

$$
\log p(\vect{d}, \hat{\vect{Q}} \mid \vect{v}, \mat{U}; \Lambda_\text{on}, \gvect{\theta}_Q) = \log p(\vect{d} \mid \vect{v}, \mat{U}; \Lambda_\text{on}, \gvect{\theta}_Q) + \sum_{k \in \mathcal{K}_\text{det}} \log \frac{p_d(\hat{Q}_k, \vect{u}_k) f_Q(\hat{Q}_k; \gvect{\theta}_Q)}{\mu_{p_d,k}}
$$

:::{important} Result · joint likelihood of flags and rates

$$
\log p(\vect{d}, \hat{\vect{Q}} \mid \cdot) = \sum_{k \in \mathcal{K}_\text{det}} \left[ \log(1 - \exp(-\Lambda_\text{on} \mu_{p_d,k})) + \log p_d(\hat{Q}_k, \vect{u}_k) + \log f_Q(\hat{Q}_k; \gvect{\theta}_Q) - \log \mu_{p_d,k} \right] - \sum_{k \in \mathcal{K}_\text{nd}} \Lambda_\text{on} \mu_{p_d,k}
$$

This is the generative model for a persistency module: the rates pin down $\gvect{\theta}_Q$ (and therefore $\mu_{p_d,k}$), and the flags then pin down $\Lambda_\text{on}$.
:::

The detected rates are biased high, since the POD favours big plumes. In our example the mean detected rate is 3 065 kg h⁻¹ against a true mean of 1 649 kg h⁻¹, almost a factor of two. In addition, the $-\log \mu_{p_d,k}$ term is what stops the fit from explaining the big detected rates by simply making $f_Q$ heavy: a heavier $f_Q$ raises $\mu_{p_d,k}$, which then has to be paid for by the non-detections. However, the rates below the detection floor (where $p_d \approx 0$) never show up, so that part of $f_Q$ is pure extrapolation from the parametric family.

(plumax-persistency-step-15)=
### Step 15 · De-bias the rates without a parametric family *(uses [A6](#plumax-persistency-a6))*

If we do not want to commit to a family for $f_Q$, we can reweight the detected rates by their inverse POD (a Horvitz–Thompson estimator). For any function $g$ of the rate, and a fixed scene with $p_d \gt 0$ wherever $f_Q \gt 0$, we will have:

$$
\mathbb{E}_{f_\text{det}}\left[\frac{\psi(Q)}{p_d(Q)}\right] = \int_0^\infty \frac{\psi(Q)}{p_d(Q)} \frac{p_d(Q) f_Q(Q)}{\mu_{p_d}} \mathrm{d}Q = \frac{\mathbb{E}_{f_Q}[\psi(Q)]}{\mu_{p_d}}
$$

$$
\mathbb{E}_{f_\text{det}}\left[\frac{1}{p_d(Q)}\right] = \frac{1}{\mu_{p_d}}
$$

$$
\mathbb{E}_{f_Q}[\psi(Q)] = \frac{\mathbb{E}_{f_\text{det}}[\psi(Q) / p_d(Q)]}{\mathbb{E}_{f_\text{det}}[1 / p_d(Q)]}
$$

The second line is the first with $g = 1$, and the third is their ratio. Replacing the expectations under $f_\text{det}$ by averages over the detected plumes gives the estimators:

$$
\hat{\mu}_Q = \frac{\sum_{k \in \mathcal{K}_\text{det}} \hat{Q}_k / p_d(\hat{Q}_k)}{\sum_{k \in \mathcal{K}_\text{det}} 1 / p_d(\hat{Q}_k)}
$$

$$
\hat{\mu}_{p_d} = \frac{N_{\mathcal{K}_\text{det}}}{\sum_{k \in \mathcal{K}_\text{det}} 1 / p_d(\hat{Q}_k)}
$$

So the POD curve is enough to estimate both the true mean rate and the detectability from the detected plumes alone, and $\hat{\mu}_{p_d}$ can then go straight into Step 13. The catch is the condition $p_d \gt 0$: a plume with $p_d = 0.01$ gets a weight of 100, so the estimator is unbiased but has a large variance whenever detections near the floor are common, and it says nothing at all about rates where $p_d = 0$.

(plumax-persistency-step-16)=
### Step 16 · Compute the time-averaged emission rate *(uses [A1](#plumax-persistency-a1), [A2](#plumax-persistency-a2))*

The instantaneous emission rate of the source is the sum of the rates of the active episodes. We use the same trick as in Step 8: condition on the number of active episodes, use that they are iid with the rate density $f_Q$ of Step 5, then sum the count out:

$$
E(t_k) = \sum_{i : (\tau_i, Q_i, \ell_i) \in A_k} Q_i
$$

$$
\mathbb{E}[E(t_k) \mid N(A_k) = n] = n \mathbb{E}_{f_Q}[Q] = n \mu_Q
$$

$$
\mathbb{E}[E(t_k)] = \sum_{n=0}^\infty \mathbb{P}(N(A_k) = n) n \mu_Q = \mathbb{E}[N(A_k)] \mu_Q
$$

:::{important} Result · time-averaged emission rate

$$
\mathbb{E}[E(t)] = \rho \mu_\ell \mu_Q = \Lambda_\text{on} \mu_Q
$$

So the annual-mean emission is the mean number of active episodes times the mean rate per episode (Campbell's theorem), and both factors come out of Steps 13 and 15.
:::

Now compare with the naive estimate people often use, raw persistency times the mean detected rate. In the sparse limit, $\hat{\pi}_\text{det} \approx \Lambda_\text{on} \mu_{p_d}$ and the mean detected rate is $\mathbb{E}[Q p_d(Q)] / \mu_{p_d}$ from Step 14, so we will have:

$$
\hat{\pi}_\text{det} \mathbb{E}_{f_\text{det}}[Q] \approx \Lambda_\text{on} \mu_{p_d} \frac{\mathbb{E}_{f_Q}[Q p_d(Q)]}{\mu_{p_d}} = \Lambda_\text{on} \mathbb{E}_{f_Q}[Q p_d(Q)]
$$

$$
\Lambda_\text{on} \mu_Q - \Lambda_\text{on} \mathbb{E}_{f_Q}[Q p_d(Q)] = \Lambda_\text{on} \mathbb{E}_{f_Q}[Q (1 - p_d(Q))] \ge 0
$$

As seen above, the two biases (persistency too low, detected rates too high) do not cancel. The naive product misses exactly the emission of the episodes the detector does not see, $\Lambda_\text{on} \mathbb{E}[Q (1 - p_d(Q))]$, which for a source with a lot of small episodes is most of it.

(plumax-persistency-part-4)=
## Part 4 · From one record to decisions: comparing, forecasting and totals

So far we have a likelihood and point estimates. However, the questions we really get asked are comparative and forward-looking: is site B more persistent than site A, will this source still be emitting next week (or in a few hours, when the operator checks), and how much did it emit over the year? All three are functionals of the same posterior over $\Lambda_\text{on}$ (and $\mu_Q$), so the plan for this part is to first get that posterior in closed form, using a sparse approximation that makes the likelihood Poisson and a Gamma prior that is conjugate to it. Then we compare two posteriors, we push the posterior through the void probability to forecast, and we use Campbell's theorem once more, this time for the integral of the emission rate over a window, with the law of total variance to separate the source's own variability from our uncertainty about it.

:::{tip} ELI5 · why compare $\Lambda_\text{on}$ and not persistency?

Two students take the same exam, one in a **quiet room** and one next to a **building site**. Comparing their raw scores tells you about the rooms as much as the students. Persistency is the raw score: it depends on the scenes the satellite happened to get. $\Lambda_\text{on}$ is the **ability** once the room has been accounted for, and that is what we should rank sources by.
:::

:::{prf:assumption} A7 · Sparse detections and a Gamma prior
:label: plumax-persistency-a7

Let's assume that the expected number of detected episodes per overpass is small, so a detection is rarely caused by more than one episode, and let's put a Gamma prior on $\Lambda_\text{on}$ with shape $a_0$ and rate $b_0$.

$$
\Lambda_\text{on} \mu_{p_d,k} \ll 1
$$

$$
\Lambda_\text{on} \sim \mathrm{Gamma}(a_0, b_0)
$$

*Breaks for strongly persistent sources ($\hat{\pi}_\text{det}$ above about 0.3); then keep the exact Bernoulli likelihood of Step 12 and sample the posterior numerically.*
:::

(plumax-persistency-step-17)=
### Step 17 · Approximate the likelihood as Poisson *(uses [A7](#plumax-persistency-a7))*

For a small expected count $\Lambda_\text{on} \mu_{p_d,k}$, the series $1 - \exp(-\Lambda_\text{on} \mu_{p_d,k}) = \Lambda_\text{on} \mu_{p_d,k} - (\Lambda_\text{on} \mu_{p_d,k})^2 / 2 + \ldots$ gives $\log(1 - \exp(-\Lambda_\text{on} \mu_{p_d,k})) = \log \Lambda_\text{on} + \log \mu_{p_d,k} + O(\Lambda_\text{on} \mu_{p_d,k})$. We use this on the detected terms of Step 12, and then extend the second sum to all valid overpasses, which only adds $N_{\mathcal{K}_\text{det}}$ terms of size $\Lambda_\text{on} \mu_{p_d,k}$:

$$
\log p(\vect{d} \mid \cdot) \approx \sum_{k \in \mathcal{K}_\text{det}} \left[\log \Lambda_\text{on} + \log \mu_{p_d,k}\right] - \sum_{k \in \mathcal{K}_\text{nd}} \Lambda_\text{on} \mu_{p_d,k}
$$

$$
\log p(\vect{d} \mid \cdot) \approx N_{\mathcal{K}_\text{det}} \log \Lambda_\text{on} - \Lambda_\text{on} \sum_{k \in \mathcal{K}_\text{valid}} \mu_{p_d,k} + \text{const}
$$

where the constant collects $\sum_{k \in \mathcal{K}_\text{det}} \log \mu_{p_d,k}$, which does not depend on $\Lambda_\text{on}$. As seen above, this is the kernel of a Poisson likelihood for $N_{\mathcal{K}_\text{det}}$ with mean $\Lambda_\text{on} \sum_k \mu_{p_d,k}$. So in the sparse regime the whole record compresses into two sufficient statistics: the number of detections and the summed detectability $b_\text{data} = \sum_{k \in \mathcal{K}_\text{valid}} \mu_{p_d,k}$, which plays the role of an "effective number of perfect overpasses".

(plumax-persistency-step-18)=
### Step 18 · Get the posterior in closed form *(uses [A7](#plumax-persistency-a7))*

So we multiply the Gamma prior density by the Poisson kernel and collect the powers of $\Lambda_\text{on}$ and the exponentials:

$$
p(\Lambda_\text{on}) \propto \Lambda_\text{on}^{a_0 - 1} \exp(-b_0 \Lambda_\text{on})
$$

$$
p(\Lambda_\text{on} \mid \vect{d}) \propto \Lambda_\text{on}^{a_0 - 1} \exp(-b_0 \Lambda_\text{on}) \Lambda_\text{on}^{N_{\mathcal{K}_\text{det}}} \exp(-b_\text{data} \Lambda_\text{on})
$$

$$
p(\Lambda_\text{on} \mid \vect{d}) \propto \Lambda_\text{on}^{a_0 + N_{\mathcal{K}_\text{det}} - 1} \exp(-(b_0 + b_\text{data}) \Lambda_\text{on})
$$

:::{important} Result · posterior of the mean number of active episodes

$$
\Lambda_\text{on} \mid \vect{d} \sim \mathrm{Gamma}(a_\text{post}, b_\text{post})
$$

$$
a_\text{post} = a_0 + N_{\mathcal{K}_\text{det}}
$$

$$
b_\text{post} = b_0 + b_\text{data}
$$

So each detection adds one to the shape and each valid overpass adds its detectability to the rate: a clear, calm non-detection counts almost as a full overpass, whereas a dark, windy one barely counts.
:::

With a vague prior ($a_0, b_0 \to 0$, fine as long as $N_{\mathcal{K}_\text{det}} \ge 1$) the posterior mean is $N_{\mathcal{K}_\text{det}} / b_\text{data}$, which is the sparse version of the estimator in Step 13. For our site, $N_{\mathcal{K}_\text{det}} = 4$ and $b_\text{data} = 88 \times 0.370 = 32.5$, so $\Lambda_\text{on} \mid \vect{d} \sim \mathrm{Gamma}(4, 32.5)$ with mean 0.123 and a 90 % interval of [0.042, 0.238]. That is a factor of almost six between the ends, which is what four detections buy. In addition, a fleet-level prior ($a_0, b_0$ fitted across many sites of the same type) is the natural way to borrow strength, and it turns this into a hierarchical model with exactly the same update.

(plumax-persistency-step-19)=
### Step 19 · Compare two sources *(uses [A7](#plumax-persistency-a7))*

For two sources A and B with independent records, their posteriors are independent Gammas, so the probability that B has more active episodes on average than A is an integral of one posterior against the distribution function of the other:

$$
\mathbb{P}(\Lambda_{\text{on,B}} \gt \Lambda_{\text{on,A}} \mid \vect{d}_\text{A}, \vect{d}_\text{B}) = \int_0^\infty p(\Lambda_{\text{on,A}} \mid \vect{d}_\text{A}) \mathbb{P}(\Lambda_{\text{on,B}} \gt \Lambda_{\text{on,A}} \mid \vect{d}_\text{B}) \mathrm{d}\Lambda_{\text{on,A}}
$$

$$
\mathbb{P}(\Lambda_{\text{on,B}} \gt \Lambda_{\text{on,A}} \mid \vect{d}_\text{A}, \vect{d}_\text{B}) = \mathbb{E}_{\mathrm{Gamma}(a_{\text{post,A}}, b_{\text{post,A}})}\left[1 - F_{\mathrm{Gamma}(a_{\text{post,B}}, b_{\text{post,B}})}(\Lambda_{\text{on,A}})\right]
$$

where $F_{\mathrm{Gamma}(a_\text{post}, b_\text{post})}$ is the distribution function of the Gamma posterior and the expectation is over $\Lambda_{\text{on,A}}$. This has no simple closed form, but it is a one-dimensional integral (or a Monte Carlo average over posterior draws), so it costs nothing. Take a second site B that is seen in windier, darker scenes, so $\mu_{p_d} = 0.18$, with the same 88 valid overpasses and 3 detections. Its raw persistency is 0.034, lower than A's 0.045, so a ranking by persistency puts it below A. However, its posterior is $\mathrm{Gamma}(3, 15.8)$ with mean 0.189, and $\mathbb{P}(\Lambda_{\text{on,B}} \gt \Lambda_{\text{on,A}}) = 0.69$. So once the scenes are accounted for, B is more likely the more active source, which is the classroom effect of the ELI5 above.

(plumax-persistency-step-20)=
### Step 20 · Probability that a source is persistent

If we call a source persistent when its duty cycle is above a threshold $\pi_\text{thr}$ (for example 0.5, on more often than not), we can invert the duty-cycle formula of Step 4 and read the probability off the posterior:

$$
\pi_\text{on} \ge \pi_\text{thr} \iff 1 - \exp(-\Lambda_\text{on}) \ge \pi_\text{thr} \iff \Lambda_\text{on} \ge -\log(1 - \pi_\text{thr})
$$

$$
\Lambda_\text{thr} = -\log(1 - \pi_\text{thr})
$$

:::{important} Result · probability of persistence

$$
\mathbb{P}(\pi_\text{on} \ge \pi_\text{thr} \mid \vect{d}) = 1 - F_{\mathrm{Gamma}(a_\text{post}, b_\text{post})}(\Lambda_\text{thr})
$$

So "is this source persistent?" becomes a calibrated probability rather than a threshold on raw persistency, and it already accounts for the scenes and the number of overpasses.
:::

For $\pi_\text{thr} = 0.5$, $\Lambda_\text{thr} = \log 2 = 0.693$, and both of our sites are clearly intermittent: $3.5 \times 10^{-7}$ for A and $1.2 \times 10^{-3}$ for B. Notice that B's probability is three orders of magnitude larger even though its raw persistency is lower, since fewer effective overpasses leave more room for a large $\Lambda_\text{on}$. The threshold is a policy choice, not a physical one, so it is worth reporting the whole curve $\pi_\text{thr} \mapsto \mathbb{P}(\pi_\text{on} \ge \pi_\text{thr} \mid \vect{d})$ rather than one number.

(plumax-persistency-step-21)=
### Step 21 · The Laplace transform of the Gamma posterior

Every forecast below is an expectation of $\exp(-\gamma \Lambda_\text{on})$ under the posterior for some $\gamma \ge 0$, so we compute it once. Writing out the Gamma density and completing the integrand into another Gamma density, we will have:

$$
\mathbb{E}_{\mathrm{Gamma}(a_\text{post}, b_\text{post})}[\exp(-\gamma \Lambda_\text{on})] = \int_0^\infty \frac{b_\text{post}^{a_\text{post}}}{\Gamma(a_\text{post})} \Lambda_\text{on}^{a_\text{post} - 1} \exp(-b_\text{post} \Lambda_\text{on}) \exp(-\gamma \Lambda_\text{on}) \mathrm{d}\Lambda_\text{on}
$$

$$
\mathbb{E}_{\mathrm{Gamma}(a_\text{post}, b_\text{post})}[\exp(-\gamma \Lambda_\text{on})] = \frac{b_\text{post}^{a_\text{post}}}{(b_\text{post} + \gamma)^{a_\text{post}}} \int_0^\infty \frac{(b_\text{post} + \gamma)^{a_\text{post}}}{\Gamma(a_\text{post})} \Lambda_\text{on}^{a_\text{post} - 1} \exp(-(b_\text{post} + \gamma) \Lambda_\text{on}) \mathrm{d}\Lambda_\text{on}
$$

$$
\mathbb{E}_{\mathrm{Gamma}(a_\text{post}, b_\text{post})}[\exp(-\gamma \Lambda_\text{on})] = \left(\frac{b_\text{post}}{b_\text{post} + s}\right)^{a_\text{post}}
$$

where $\Gamma(\cdot)$ here is the Gamma function, and the integral in the second line is one because it is the density of $\mathrm{Gamma}(a_\text{post}, b_\text{post} + \gamma)$. This is what makes the conjugate model useful: every void probability, averaged over our uncertainty, is a power of a ratio.

(plumax-persistency-step-22)=
### Step 22 · Forecast whether the source will be on or seen *(uses [A1](#plumax-persistency-a1), [A5](#plumax-persistency-a5))*

Under A1 the process is stationary, so at any future time $t_*$ far from the record (A5, so the record says nothing about which episodes are active then), the source is on with probability $1 - \exp(-\Lambda_\text{on})$. Averaging over the posterior with Step 21 at $\gamma = 1$ and at $\gamma = \sum_m \mu_{p_d,*m}$ for a set of $M$ future valid overpasses with detectabilities $\mu_{p_d,*m}$, we will have:

$$
\mathbb{P}(\text{on at } t_* \mid \vect{d}) = 1 - \mathbb{E}[\exp(-\Lambda_\text{on}) \mid \vect{d}] = 1 - \left(\frac{b_\text{post}}{b_\text{post} + 1}\right)^{a_\text{post}}
$$

$$
\mathbb{P}(\text{no detection in } M \text{ overpasses} \mid \Lambda_\text{on}) = \prod_{m=1}^{M} \exp(-\Lambda_\text{on} \mu_{p_d,*m}) = \exp\left(-\Lambda_\text{on} \sum_{m=1}^{M} \mu_{p_d,*m}\right)
$$

:::{important} Result · predictive probabilities

$$
\mathbb{P}(\text{on at } t_* \mid \vect{d}) = 1 - \left(\frac{b_\text{post}}{b_\text{post} + 1}\right)^{a_\text{post}}
$$

$$
\mathbb{P}(\ge 1 \text{ detection in } M \text{ overpasses} \mid \vect{d}) = 1 - \left(\frac{b_\text{post}}{b_\text{post} + \sum_{m=1}^{M} \mu_{p_d,*m}}\right)^{a_\text{post}}
$$

So the forecast is the plug-in formula with our uncertainty about $\Lambda_\text{on}$ integrated out, and the planned overpasses enter only through their summed detectability.
:::

For site A, the predictive probability of being on is 0.114, slightly below the plug-in $1 - \exp(-0.123) = 0.116$ (Jensen's inequality, since $1 - \exp(-\Lambda_\text{on})$ is concave). The probability of at least one detection in the next ten valid overpasses with the same scenes is 0.35, which is a useful number for deciding whether to task a targeted acquisition. However, under A1 this forecast is flat in time: the model cannot predict a change unless we let the start rate change, which is Step 24.

(plumax-persistency-step-23)=
### Step 23 · Forecast whether an emission seen now is still going *(uses [A1](#plumax-persistency-a1), [A2](#plumax-persistency-a2))*

The short-range question is different: given that the source is on at $t$, is it still on at $t + \Delta t_\text{lag}$? So we use inclusion–exclusion on the two "off" events and the void probability of the union $A_t \cup A_{t + \Delta t_\text{lag}}$, whose measure is $2 \Lambda_\text{on} - \Lambda(A_t \cap A_{t + \Delta t_\text{lag}})$, with the overlap from Step 11:

$$
\mathbb{P}(\text{on at } t \text{ and } t + \Delta t_\text{lag}) = 1 - 2 \exp(-\Lambda_\text{on}) + \exp(-2 \Lambda_\text{on} + \Lambda(A_t \cap A_{t + \Delta t_\text{lag}}))
$$

$$
\Lambda(A_t \cap A_{t + \Delta t_\text{lag}}) = \Lambda_\text{on} \exp(-\Delta t_\text{lag} / \mu_\ell)
$$

:::{important} Result · still emitting after a lag $\Delta t_\text{lag}$

$$
\mathbb{P}(\text{on at } t + \Delta t_\text{lag} \mid \text{on at } t) = \frac{1 - 2 \exp(-\Lambda_\text{on}) + \exp(-\Lambda_\text{on} (2 - \exp(-\Delta t_\text{lag} / \mu_\ell)))}{1 - \exp(-\Lambda_\text{on})}
$$

So the probability starts at one for $\Delta t_\text{lag} = 0$ and relaxes to the duty cycle $\pi_\text{on}$ on the time scale $\mu_\ell$, which is the memory of the source.
:::

Both limits check out: at $\Delta t_\text{lag} = 0$ the numerator becomes $1 - 2\exp(-\Lambda_\text{on}) + \exp(-\Lambda_\text{on}) = 1 - \exp(-\Lambda_\text{on})$, and for $\Delta t_\text{lag} \to \infty$ it becomes $(1 - \exp(-\Lambda_\text{on}))^2$, so the ratio goes to $\pi_\text{on}$. For our site, the probability is 0.86 one hour later, 0.43 after six hours, 0.13 after a day and 0.118 after one revisit, which is already back to the duty cycle. Practically speaking, this is the number for a notification: an operator who checks a day later will usually find nothing, and that is consistent with the plume having been real. However, this result needs $\mu_\ell$ on its own, which Step 12 showed snapshots cannot identify, so it has to come from short-revisit data (geostationary, aircraft, ground sensors) or from a prior.

(plumax-persistency-step-24)=
### Step 24 · Let the start rate change in time *(uses [A2](#plumax-persistency-a2))*

To forecast a change (a repair, a new well, a seasonal pattern), we relax A1 to an inhomogeneous Poisson process with rate $\rho(\tau)$, and we redo Step 3 with $\rho$ inside the integral. Swapping the order of integration, the inner integral over $\ell$ becomes the probability that an episode started at $\tau$ is still running at $t$:

$$
\Lambda_\text{on}(t) = \int_0^\infty \int_{\mathbb{R}} \mathbf{1}[t - \ell \lt \tau \le t] \rho(\tau) f_\ell(\ell) \mathrm{d}\tau \mathrm{d}\ell
$$

$$
\Lambda_\text{on}(t) = \int_{-\infty}^{t} \rho(\tau) \int_{t - \tau}^\infty f_\ell(\ell) \mathrm{d}\ell \mathrm{d}\tau
$$

$$
\Lambda_\text{on}(t) = \int_{-\infty}^{t} \rho(\tau) \left(1 - F_\ell(t - \tau)\right) \mathrm{d}\tau
$$

where $F_\ell$ is the distribution function of the duration. With a constant $\rho$, the last integral is $\rho \int_0^\infty (1 - F_\ell(\ell)) \mathrm{d}\ell = \rho \mu_\ell$, which is Step 3 again. Now take a repair at $t_\text{rep}$ that stops new episodes, $\rho(\tau) = \rho \mathbf{1}[\tau \le t_\text{rep}]$, with exponential durations, so $1 - F_\ell(\ell) = \exp(-\ell / \mu_\ell)$:

$$
\Lambda_\text{on}(t) = \rho \int_{-\infty}^{t_\text{rep}} \exp(-(t - \tau) / \mu_\ell) \mathrm{d}\tau = \rho \mu_\ell \exp(-(t - t_\text{rep}) / \mu_\ell)
$$

:::{important} Result · forecast with a changing start rate

$$
\Lambda_\text{on}(t) = \int_{-\infty}^{t} \rho(\tau) \left(1 - F_\ell(t - \tau)\right) \mathrm{d}\tau
$$

$$
\pi_\text{on}(t) = 1 - \exp(-\Lambda_\text{on}(t))
$$

So the duty cycle is a convolution of the start rate with the survival function of the durations, and every formula above holds with $\Lambda_\text{on}$ replaced by $\Lambda_\text{on}(t_k)$.
:::

In the repair example the activity decays exponentially with the time scale $\mu_\ell$, so for our site it is gone in about a day, and any detection a week after the repair is strong evidence that the repair did not work. In addition, a parametric $\rho(\tau)$ (a log-linear trend, a seasonal harmonic, a change point at $t_\text{rep}$) slots straight into the likelihood of Step 12, with $\Lambda_\text{on} \mu_{p_d,k}$ replaced by $\Lambda_\text{on}(t_k) \mu_{p_d,k}$. This is the bridge to a state-space version, where $\log \rho$ evolves as a latent process and is filtered over the record.

:::{prf:assumption} A8 · Long accounting block
:label: plumax-persistency-a8

Lastly, for totals we assume the accounting block $\mathcal{T}^{(b)}$ (a year, say) is much longer than the episodes, so the emission of an episode that straddles its edges is negligible, and every episode that starts in $\mathcal{T}^{(b)}$ is counted whole.

$$
\vert \mathcal{T}^{(b)} \vert \gg \mu_\ell
$$

*Breaks for short blocks or multi-week leaks; then clip each episode to $\mathcal{T}^{(b)}$, which changes the variance but not the mean.*
:::

(plumax-persistency-step-25)=
### Step 25 · The expected total emission *(uses [A1](#plumax-persistency-a1), [A2](#plumax-persistency-a2))*

The total emission over a block is the integral of the instantaneous rate. Since the integrand is non-negative, we can swap the expectation and the integral (Fubini), and then use the stationary mean from Step 16:

$$
E_\text{tot}(\mathcal{T}^{(b)}) = \int_{\mathcal{T}^{(b)}} E(t) \mathrm{d}t
$$

$$
\mathbb{E}[E_\text{tot}(\mathcal{T}^{(b)})] = \int_{\mathcal{T}^{(b)}} \mathbb{E}[E(t)] \mathrm{d}t = \int_{\mathcal{T}^{(b)}} \Lambda_\text{on} \mu_Q \mathrm{d}t
$$

$$
\mathbb{E}[E_\text{tot}(\mathcal{T}^{(b)})] = \vert \mathcal{T}^{(b)} \vert \rho \mu_\ell \mu_Q
$$

This mean is exact and does not need A8. With $\rho$ in day⁻¹, $\mu_\ell$ in days and $\mu_Q$ in kg h⁻¹, we multiply by 24 h day⁻¹ to get kilograms. For our site this is $365 \times 0.125 \times 1649 \times 24 = 1.81 \times 10^6$ kg, so about 1 800 t over the year. The same number also comes from counting episodes: $\rho \vert \mathcal{T}^{(b)} \vert = 182.5$ episodes per year, each emitting $\mathbb{E}[Q \ell] = \mu_Q \mu_\ell$ on average (by A2).

(plumax-persistency-step-26)=
### Step 26 · The intrinsic variance of the total *(uses [A2](#plumax-persistency-a2), [A8](#plumax-persistency-a8))*

By A8, the total is a compound Poisson sum, one term per episode that starts in $\mathcal{T}^{(b)}$, so per point of $A^{(b)} = \mathcal{T}^{(b)} \times \mathcal{M}$. Its count is $N(A^{(b)}) \sim \mathrm{Poisson}(\rho \vert \mathcal{T}^{(b)} \vert)$ by Step 1, and we condition on it and use the law of total variance:

$$
E_\text{tot}(\mathcal{T}^{(b)}) \approx \sum_{i=1}^{N(A^{(b)})} Q_i \ell_i
$$

$$
\mathbb{E}[E_\text{tot} \mid N(A^{(b)})] = N(A^{(b)}) \mathbb{E}[Q \ell]
$$

$$
\mathbb{V}[E_\text{tot} \mid N(A^{(b)})] = N(A^{(b)}) \mathbb{V}[Q \ell]
$$

$$
\mathbb{V}[E_\text{tot}] = \mathbb{E}[N(A^{(b)})] \mathbb{V}[Q \ell] + \mathbb{V}[N(A^{(b)})] \mathbb{E}[Q \ell]^2
$$

$$
\mathbb{V}[E_\text{tot}] = \rho \vert \mathcal{T}^{(b)} \vert \left(\mathbb{V}[Q \ell] + \mathbb{E}[Q \ell]^2\right) = \rho \vert \mathcal{T}^{(b)} \vert \mathbb{E}[Q^2] \mathbb{E}[\ell^2]
$$

In the fourth line we used $\mathbb{E}[N(A^{(b)})] = \mathbb{V}[N(A^{(b)})] = \rho \vert \mathcal{T}^{(b)} \vert$ for a Poisson count, and $\mathbb{E}[(Q \ell)^2] = \mathbb{E}[Q^2] \mathbb{E}[\ell^2]$ by A2. So the spread of the total is driven by the second moments, which means heavy-tailed rates or durations (a few super-emitter episodes) dominate it. For our site, $\mathbb{E}[Q^2] = 7.39 \times 10^6$ (kg h⁻¹)² and $\mathbb{E}[\ell^2] = 2 \mu_\ell^2 = 0.125$ day², so the standard deviation is 312 t, about 17 % of the mean, and a direct simulation of 4 000 years gives 308 t. This is the year-to-year variability of a source whose parameters we know exactly.

(plumax-persistency-step-27)=
### Step 27 · Add our uncertainty about the parameters *(uses [A7](#plumax-persistency-a7))*

However, we do not know $\Lambda_\text{on}$. So we apply the law of total variance once more, this time over the posterior of Step 18, treating $\mu_Q$ as known (its Horvitz–Thompson estimate from Step 15) to keep the algebra short:

$$
\mathbb{E}[E_\text{tot} \mid \vect{d}] = \vert \mathcal{T}^{(b)} \vert \mu_Q \mathbb{E}[\Lambda_\text{on} \mid \vect{d}] = \vert \mathcal{T}^{(b)} \vert \mu_Q \frac{a_\text{post}}{b_\text{post}}
$$

$$
\mathbb{V}[E_\text{tot} \mid \vect{d}] = \mathbb{E}\left[\mathbb{V}[E_\text{tot} \mid \Lambda_\text{on}] \mid \vect{d}\right] + \mathbb{V}\left[\mathbb{E}[E_\text{tot} \mid \Lambda_\text{on}] \mid \vect{d}\right]
$$

$$
\mathbb{V}[E_\text{tot} \mid \vect{d}] = \frac{\vert \mathcal{T}^{(b)} \vert}{\mu_\ell} \frac{a_\text{post}}{b_\text{post}} \mathbb{E}[Q^2] \mathbb{E}[\ell^2] + \left(\vert \mathcal{T}^{(b)} \vert \mu_Q\right)^2 \frac{a_\text{post}}{b_\text{post}^2}
$$

:::{important} Result · total emission with error bars

$$
\mathbb{E}[E_\text{tot} \mid \vect{d}] = \vert \mathcal{T}^{(b)} \vert \mu_Q \frac{a_\text{post}}{b_\text{post}}
$$

$$
\mathbb{V}[E_\text{tot} \mid \vect{d}] = \underbrace{\frac{\vert \mathcal{T}^{(b)} \vert}{\mu_\ell} \frac{a_\text{post}}{b_\text{post}} \mathbb{E}[Q^2] \mathbb{E}[\ell^2]}_{\text{source variability}} + \underbrace{\left(\vert \mathcal{T}^{(b)} \vert \mu_Q\right)^2 \frac{a_\text{post}}{b_\text{post}^2}}_{\text{parameter uncertainty}}
$$

So the uncertainty of a satellite-based total splits into what the source itself does from year to year and what we do not know about it, and with sparse sampling the second term dominates.
:::

In the first term we wrote $\rho = \Lambda_\text{on} / \mu_\ell$ and used the Gamma mean $a_\text{post} / b_\text{post}$; in the second, the Gamma variance $a_\text{post} / b_\text{post}^2$. For our site, the posterior mean total is 1 810 t, with a source-variability standard deviation of 309 t and a parameter-uncertainty standard deviation of 906 t, so 957 t in total, about 53 % of the mean. In other words, with four detections a year, our ignorance is three times larger than the source's own variability, and the most direct way to shrink it is more effective overpasses (a larger $b_\text{post}$), not a better model. Furthermore, the first term again needs $\mu_\ell$ separately, and the uncertainty in $\mu_Q$ (which we held fixed here) adds a third term that can be large when few detections sit near the POD floor.

## Check

:::{admonition} Units · Exponents are counts, emissions are rates
:class: note

| Expression | Check |
|---|---|
| $\Lambda(\mathrm{d}\tau, \mathrm{d}Q, \mathrm{d}\ell) = \rho f_Q f_\ell \mathrm{d}\tau \mathrm{d}Q \mathrm{d}\ell$ | $\mathrm{day^{-1}} \cdot (\mathrm{kg\ h^{-1}})^{-1} \cdot \mathrm{day^{-1}} \cdot \mathrm{day} \cdot \mathrm{kg\ h^{-1}} \cdot \mathrm{day}$ = — |
| $\Lambda_\text{on} = \rho \mu_\ell$ | $\mathrm{day^{-1}} \cdot \mathrm{day}$ = — |
| $\mu_{p_d} = \int p_d f_Q \mathrm{d}Q$ | $\text{—} \cdot (\mathrm{kg\ h^{-1}})^{-1} \cdot \mathrm{kg\ h^{-1}}$ = — |
| $\Delta t_\text{rev} / \mu_\ell$ | $\mathrm{day} \cdot \mathrm{day^{-1}}$ = — |
| $f_\text{det} = p_d f_Q / \mu_{p_d}$ | $(\mathrm{kg\ h^{-1}})^{-1}$, a density in $Q$ |
| $\mathbb{E}[E(t)] = \rho \mu_\ell \mu_Q$ | $\mathrm{day^{-1}} \cdot \mathrm{day} \cdot \mathrm{kg\ h^{-1}} = \mathrm{kg\ h^{-1}}$ |
| $b_\text{post} = b_0 + \sum_k \mu_{p_d,k}$, $\Delta t_\text{lag} / \mu_\ell$ | — , $\mathrm{day} \cdot \mathrm{day^{-1}}$ = — |
| $\rho \vert \mathcal{T}^{(b)} \vert \mathbb{E}[Q^2] \mathbb{E}[\ell^2] \cdot 24^2$ | $\mathrm{day^{-1}} \cdot \mathrm{day} \cdot (\mathrm{kg\ h^{-1}})^2 \cdot \mathrm{day^2} \cdot \mathrm{h^2\ day^{-2}} = \mathrm{kg^2}$ |
| $\mathbb{E}[E_\text{tot}] = \vert \mathcal{T}^{(b)} \vert \rho \mu_\ell \mu_Q \cdot 24$ | ✓ $\mathrm{day} \cdot \mathrm{day^{-1}} \cdot \mathrm{day} \cdot \mathrm{kg\ h^{-1}} \cdot \mathrm{h\ day^{-1}} = \mathrm{kg}$ |
:::

:::{admonition} Numbers · The running example, one year
:class: note

| Expression | Check |
|---|---|
| $\Lambda_\text{on} = \rho \mu_\ell$ | 0.125 |
| $\pi_\text{on} = 1 - \exp(-\Lambda_\text{on})$ | 0.1175 |
| $\mu_{p_d} = \mathbb{E}_{f_Q}[p_d(Q)]$ | 0.370 |
| $\pi_\text{det} = 1 - \exp(-\Lambda_\text{on} \mu_{p_d})$ | 0.0451 |
| $N_{\mathcal{T}_y}$, $N_{\mathcal{K}_\text{valid}}$, $N_{\mathcal{K}_\text{det}}$ (expected) | 146, 87.6, 3.96 |
| $\hat{\pi}_\text{on}$ from Step 13 at $\hat{\pi}_\text{det} = \pi_\text{det}$ | 0.1175 (linear $\hat{\pi}_\text{det} / \mu_{p_d}$: 0.122) |
| $\mu_Q$ vs $\mathbb{E}_{f_\text{det}}[Q]$ | 1 649 vs 3 065 kg h⁻¹ |
| $\Lambda(A_k \cap A_{k+1}) = \rho \mu_\ell \exp(-\Delta t_\text{rev} / \mu_\ell)$ | 5.7 × 10⁻⁶ |
| $\mathbb{P}(N_{\mathcal{K}_\text{det}} \ge 2 \mid N_{\mathcal{K}_\text{det}} \ge 1)$, the A6 error | 2.3 % |
| $\mathbb{E}[E(t)]$ vs naive $\pi_\text{det} \mathbb{E}_{f_\text{det}}[Q]$ | ✓ 206 vs 138 kg h⁻¹: the naive product is 33 % low |
:::

:::{admonition} Simulation · Monte Carlo, 4 000 simulated years
:class: note

| Expression | Check |
|---|---|
| $\hat{\pi}_\text{det}$ pooled | 0.0450 (formula 0.0451) |
| $\hat{\mu}_Q$, Step 15 | 1 682 kg h⁻¹ (true 1 649) |
| $\hat{\mu}_{p_d}$, Step 15 | 0.375 (true 0.370) |
| s.d. of the annual total, Step 26 | ✓ 308 t (formula 312 t) |
:::

:::{admonition} Numbers · Part 4: comparing, forecasting and totals
:class: note

| Expression | Check |
|---|---|
| Site A posterior $\mathrm{Gamma}(4, 32.5)$ | mean 0.123, 90 % [0.042, 0.238] |
| Site B posterior $\mathrm{Gamma}(3, 15.8)$ | mean 0.189, 90 % [0.052, 0.397] |
| Raw persistency A vs B | 0.045 vs 0.034 (B looks quieter) |
| $\mathbb{P}(\Lambda_{\text{on,B}} \gt \Lambda_{\text{on,A}} \mid \vect{d})$ | 0.69 (B is likely more active) |
| $\mathbb{P}(\pi_\text{on} \ge 0.5 \mid \vect{d})$, A and B | 3.5 × 10⁻⁷, 1.2 × 10⁻³ |
| $\mathbb{P}(\text{on at } t_* \mid \vect{d})$, site A | 0.114 (plug-in 0.116) |
| $\mathbb{P}(\ge 1 \text{ detection in } M = 10 \mid \vect{d})$ | 0.35 |
| $\mathbb{P}(\text{on at } t + \Delta t_\text{lag} \mid \text{on at } t)$, $\Delta t_\text{lag}$ = 1 h, 6 h, 1 day, 2.5 days | 0.86, 0.43, 0.13, 0.118 |
| Annual total, known parameters | 1 805 t ± 312 t |
| Annual total, posterior (Step 27) | ✓ 1 810 t ± 957 t (309 t source, 906 t parameters) |
:::

So for this intermittent site the satellite sees the source on about 4.5 % of clear overpasses, while it is actually on 11.75 % of the time, and the detected plumes are almost twice as large as the typical episode. Two limits are worth checking. With $\mu_{p_d} = 1$ every formula collapses to the duty cycle, and with $\Lambda_\text{on} \to \infty$ both $\pi_\text{on}$ and $\pi_\text{det}$ go to one, so persistency stops carrying any information about how much is emitted. Practically speaking, the expected four detections per year are the real limit here: the Poisson relative error on $N_{\mathcal{K}_\text{det}}$ is about 50 %, so one year of Sentinel-2-like sampling gives a duty cycle with very wide error bars even with a perfect POD model.

## Code

```{code-block} python
# Shapes: K = N_{𝒦_valid} valid overpasses (overpass); J = N_{𝒦_det} detected (det); N_ℰ posterior draws
# Units:  Λ_on, μ_{p_d}, p_d dimensionless;  Q̂ in kg h⁻¹

def persistency_loglik(
    lambda_on: Float[Array, ""],                   # —
    mu_pd: Float[Array, "overpass"],                # —, μ_{p_d}(uₖ; θ_Q)
    detected: Bool[Array, "overpass"],             # dₖ
) -> Float[Array, ""]:
    # Λ_det,k = Λ_on μ_{p_d,k}
    lam_det = lambda_on * mu_pd                     # → (K,)  —
    # log π_det,k = log(1 − exp(−Λ_det,k))
    log_hit = jnp.log(-jnp.expm1(-lam_det))        # → (K,)  —
    # ∑_det log π_det,k − ∑_nd Λ_det,k
    return jnp.sum(jnp.where(detected, log_hit, -lam_det))   # → ()

def debiased_duty_cycle(pi_det, mu_pd):
    # π̂_on = 1 − (1 − π̂_det)^(1/μ_{p_d})
    return -jnp.expm1(jnp.log1p(-pi_det) / mu_pd)   # → ()  —

def horvitz_thompson(q_hat: Float[Array, "det"], pod: Callable):
    # wⱼ = 1 / p_d(Q̂ⱼ)
    w = 1.0 / pod(q_hat)                           # → (J,)  —
    # μ̂_Q = ∑ wⱼ Q̂ⱼ / ∑ wⱼ ;  μ̂_{p_d} = J / ∑ wⱼ
    return jnp.sum(w * q_hat) / jnp.sum(w), q_hat.shape[0] / jnp.sum(w)

def gamma_posterior(detected, mu_pd, a0=0.0, b0=0.0):
    # a_post = a₀ + N_{𝒦_det} ;  b_post = b₀ + ∑_valid μ_{p_d,k}
    return a0 + jnp.sum(detected), b0 + jnp.sum(mu_pd)   # → (), ()

def prob_more_active(key, post_a, post_b, n=100_000):
    # ℙ(Λ_on,B > Λ_on,A | d) ≈ (1/N_ℰ) ∑_e 𝟏[Λ_on,B⁽ᵉ⁾ > Λ_on,A⁽ᵉ⁾]
    ka, kb = jax.random.split(key)
    lam_a = jax.random.gamma(ka, post_a[0], (n,)) / post_a[1]   # → (N_ℰ,)
    lam_b = jax.random.gamma(kb, post_b[0], (n,)) / post_b[1]   # → (N_ℰ,)
    return jnp.mean(lam_b > lam_a)                 # → ()

def prob_persistent(a_post, b_post, pi_thr=0.5):
    # ℙ(π_on ≥ π_thr | d) = 1 − F_Gamma(Λ_thr; a_post, b_post),  Λ_thr = −log(1 − π_thr)
    lam_thr = -jnp.log1p(-pi_thr)                  # → ()
    return 1.0 - jax.scipy.special.gammainc(a_post, b_post * lam_thr)   # → ()

def prob_on_future(a_post, b_post, gamma=1.0):
    # 1 − 𝔼[exp(−γΛ_on) | d] = 1 − (b_post / (b_post + γ))^a_post ;  γ = ∑ μ_{p_d,*m} for "≥ 1 detection"
    return -jnp.expm1(a_post * jnp.log(b_post / (b_post + gamma)))   # → ()

def prob_still_on(lambda_on, dt_lag, mu_ell):
    # [1 − 2e^{−Λ_on} + e^{−Λ_on(2 − e^{−Δt_lag/μ_ℓ})}] / (1 − e^{−Λ_on})
    num = 1 - 2 * jnp.exp(-lambda_on) + jnp.exp(-lambda_on * (2 - jnp.exp(-dt_lag / mu_ell)))
    return num / -jnp.expm1(-lambda_on)            # → shape of dt_lag

def total_emission(a_post, b_post, mu_q, e_q2, mu_ell, e_ell2, t_len):
    # 𝔼[E_tot | d] = |𝒯⁽ᵇ⁾| μ_Q a_post / b_post   (× 24 h day⁻¹ → kg)
    mean = 24 * t_len * mu_q * a_post / b_post                                  # kg
    # 𝕍 = (|𝒯⁽ᵇ⁾| / μ_ℓ)(a_post / b_post) 𝔼[Q²] 𝔼[ℓ²] + (|𝒯⁽ᵇ⁾| μ_Q)² a_post / b_post²
    var_src = 24**2 * (t_len / mu_ell) * (a_post / b_post) * e_q2 * e_ell2          # kg²
    var_par = (24 * t_len * mu_q) ** 2 * a_post / b_post**2                     # kg²
    return mean, var_src, var_par
```

The first function is the Bernoulli likelihood of Step 12 (written with `expm1` so it stays accurate for small $\Lambda_\text{det}$), the second is the closed form of Step 13 and the third is Step 15. Adding the rate terms of Step 14 to the first function gives the joint likelihood, which is the natural thing to hand to an optimiser or a sampler. The rest are Part 4: the Gamma update of Step 18, the comparison of Step 19 by Monte Carlo, the persistence probability of Step 20 through the regularised incomplete Gamma function, the forecasts of Steps 22 and 23 and the total with its two variance terms from Step 27.

## When the assumptions break

| Assumption | Fails when | Then use |
|---|---|---|
| A1 stationary Poisson starts | scheduled venting, upset cascades, trends | renewal process, Cox or Hawkes process, time-varying $\rho(t)$ |
| A2 independent marks | large leaks last longer | joint $f(Q, \ell)$; length bias acts on $Q$ |
| A3 independent detection | overlapping episodes merge into one plume | detection on $\sum_i Q_i$, compound Poisson |
| A4 validity independent of emission | QA rejects plume scenes, weather-driven operations | joint model of $v_k$ and $d_k$ |
| A5 independent overpasses | multi-day episodes, sub-daily revisit | pairwise terms from $\Lambda(A_k \cap A_{k'})$, hidden Markov on/off |
| A6 one quantified plume | strongly persistent sources, noisy $\hat{Q}_k$ | max or sum of rates, convolve $f_Q$ with the error model |
| A7 sparse detections, Gamma prior | $\hat{\pi}_\text{det}$ above about 0.3 | exact Bernoulli likelihood, MCMC or Laplace approximation |
| A8 long accounting window | short windows, multi-week leaks | clip episodes to $\mathcal{T}^{(b)}$ |

---

Derivation draft 3 · Part 4 (comparing, forecasting, totals); notation passed through eman-style-math · numbers are illustrative (invented POD curve, source parameters and site B), Monte Carlo with seeds 0 and 1. Next: a persistency module in plumax built on the joint likelihood of Step 14, with $\rho(t)$ as a latent state.

:::{admonition} Sources and status
:class: dropdown

From the artifact "Persistency as a Marked, Thinned Point Process", a plumax derivation of the methane research notebook, draft 3, converted on 8 December 2026.

Every section of the page is here, in its order. Changed in conversion: the steps became headings, the assumptions labelled assumption blocks that the steps link to, and the results important blocks; the maths, rendered in the browser by MathJax, is MyST maths, without the sizing macros that break on a phone.

Not linked, because their pages are not on this site: nothing.
:::
