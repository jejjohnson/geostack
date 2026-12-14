---
title: "Analysis: rates and totals, from sources to the world"
subtitle: "Design · extreme events framework · page 6 of 6 · working title, October 2026"
short_title: "Analysis"
description: "How emission rates are estimated, how they become totals, and how totals add up through a hierarchy from a single source to the whole world."
label: "design-extremes-analysis"
date: 2026-10-01
keywords: ["extreme events", "framework", "discovery", "monitoring", "attribution", "analysis", "design"]
numbering:
  figure: true
  equation: true
---

+++ {"part": "abstract"}

How emission rates are estimated, how they become totals, and how totals add up through a hierarchy from a single source to the whole world.

+++

:::{note} Running example
Source S-0931 at Well Pad 17-B in the Permian Basin, and its event E-0450 in September 2026.
:::

(design-extremes-analysis-what-analysis-has-to-answer)=
## What analysis has to answer

Analysis turns detections and events into numbers people act on:

1. **How fast?** The emission rate, in kg/h.
1. **How much?** The total emitted mass over a period, in tonnes.
1. **At what level?** For one source, one facility, a company's portfolio, a reporting asset, a basin, a country, a continent, or the world.
1. **Compared with what?** What the operator reported to its government, or the same numbers under a previous retrieval version.

Every number carries its uncertainty, its time window, its detection threshold and the versions that produced it.

(design-extremes-analysis-two-kinds-of-rate)=
## Two kinds of rate

The word "rate" hides two different numbers, and mixing them is the most common error in emission reporting.

**Rate when emitting.** How fast the source emits during the moments it is emitting. This is what a single plume measures.

**Time-averaged rate.** The total mass over a window divided by the window's length. An intermittent source has a time-averaged rate well below its rate when emitting.

Every reported rate states which one it is.

(design-extremes-analysis-from-detections-to-totals)=
## From detections to totals

### 3.1The rate of a detection

Each detection gets its rate at detection time ([page 3](#design-extremes-discovery)), with its uncertainty. Let $Q_d$ be the rate of detection $d$ in kg/h and $\sigma_d$ its standard deviation. For methane, $Q_d$ comes from the integrated mass enhancement of the plume and the reanalysis wind speed.

### 3.2The rate of a plume group and of an event

Detections in one plume group measure the same moment, and plume groups in one event measure the same episode. Both are combined with an inverse-variance weighted mean. For an event with plume groups indexed by $g$, each with rate $Q_g$ and standard deviation $\sigma_g$, let $w_g = 1 / \sigma_g^2$. The event's rate when emitting is

with standard deviation

The plume group rates $Q_g$ are formed the same way from their detections.

This assumes independent errors. Detections that share a wind product and a retrieval version share part of their error, so $\bar{\sigma}_e$ is optimistic; section 4.2 handles this properly.

### 3.3The total of an event

Let $D_e$ be the event's duration, known only within the bounds from page 5, and $f_e$ its within-event duty cycle. The event's total mass is

### 3.4The total over a window

For a source $s$ and a time window $W$, the total sums the parts of its events that fall inside the window. Let $D_e^W$ be the part of event $e$'s duration inside $W$.

A second, independent estimate uses persistence ([page 5](#design-extremes-monitoring)) instead of event boundaries. Let $\hat{P}$ be the persistence of the source's location in $W$, $\bar{Q}_s$ its rate when emitting, and $|W|$ the window's length:

The two should agree. When they do not, either the closure rule split or merged events badly, or the emission is too intermittent for the revisit rate; both are worth a look.

### 3.5The time-averaged rate

(design-extremes-analysis-aggregation)=
## Aggregation

### 4.1The hierarchy

(fig-design-extremes-analysis-aggregation)=
:::::{div}
:class: gs-figure

::::{div}
:class: gs-flow
:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`Source` {span .gs-q}`One emission point`
:::

<div class="gs-arrow"><span class="gs-arrow-label">attributed to a facility</span></div>

:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`Facility` {span .gs-q}`A site: all its sources`
:::

<div class="gs-arrow"><span class="gs-arrow-label">grouped into</span></div>

:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`Group` {span .gs-q}`Any set of sources or facilities: a cluster, a company's basin portfolio. Groups can overlap`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`Asset` {span .gs-q}`A government reporting unit: the facilities it covers`
:::

<div class="gs-arrow"><span class="gs-arrow-label">located in</span></div>

:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`Region` {span .gs-q}`A basin, a state, a country. Sources count here from their location alone`
:::

<div class="gs-arrow"><span class="gs-arrow-label">part of</span></div>

:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`Continent` {span .gs-q}``
:::

<div class="gs-arrow"><span class="gs-arrow-label">part of</span></div>

:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`World` {span .gs-q}``
:::
::::

:::{div}
:class: gs-figcap
Aggregation, in order, each with what it is or asks, and what passes to the next on the arrows.
:::
:::::

Totals add up the hierarchy: the total of any level is the sum of the totals of what it contains,

where $X$ is any set of sources: a facility, a group, an asset, a region.

Three rules keep the sums honest:

- **Regions are spatial, not attributed.** A source counts toward its basin, country, continent and world from its location alone, whether or not it was ever attributed to a facility. Regional totals must not depend on how complete attribution is.
- **So a region is more than its assets.** A region's total is its attributed sources plus its unattributed ones, and the report shows both parts.
- **Groups can overlap.** One facility can be in a company portfolio and in a cluster at the same time. Groups are summed from sources, never from each other.

### 4.2Uncertainty

Uncertainties do not add like totals. Two sources measured with the same wind product share part of their error, so adding variances understates the uncertainty, and adding percentiles is simply wrong.

The approach is Monte Carlo. For each source and window, draw many joint samples of everything uncertain: each rate, each duration within its bounds, each duty cycle, and a shared wind error per scene. Store the samples. The total of any set of sources is then the sum of their samples, sample by sample, and its percentiles are read off at the end.

This keeps the correlations intact at every level, and any new grouping can be computed later from the stored samples without rerunning anything. It is a natural fit for vectorized JAX code.

### 4.3What a total covers

A satellite total is not a full inventory. It counts emissions above the detection threshold $q$, at places and times that were actually observed. Every total therefore reports two things alongside the number:

- **Threshold:** e.g. "emissions from plumes above 1 t/h".
- **Coverage:** the fraction of the region's area and of the window that had valid looks able to see that threshold.

Below-threshold and unobserved emissions are missing, so satellite totals are lower bounds on what an inventory would count.

### 4.4Comparison with reported emissions

Assets are where satellite totals meet official numbers. For an asset with reported emissions $M^{\mathrm{rep}}$ over the same window, the ratio $M_{\mathrm{asset}}(W) / M^{\mathrm{rep}}$ is the headline comparison. A ratio above 1 is a strong signal, because the satellite total is already a lower bound.

(design-extremes-analysis-reanalysis-and-versions)=
## Reanalysis and versions

Totals depend on the retrieval version, the wind product and the detection threshold. Changing any of them produces new totals alongside the old ones, never in place of them. A version comparison report shows, per level, how much each total moved and which sources moved it.

(design-extremes-analysis-the-data-model)=
## The data model

### 6.1Regions and groups (schema `geo` and `analysis`)

- **`geo.region`:** id, name, kind (basin, state, country, continent, world), geometry, parent. Regions that are also governments link to `entities.government`.
- **`geo.source_region`:** source, region; derived from location, rebuilt when boundaries change.
- **`analysis.group`:** id, name, purpose, owner.
- **`analysis.group_member`:** group, source or facility.

### 6.2Rates, samples and totals

- **`events.detection`:** rate and standard deviation, from page 3.
- **`events.event`:** rate when emitting, duty cycle, duration bounds.
- **`analysis.samples`:** per source, window and version, the Monte Carlo samples of $M_s(W)$; stored as Parquet in blob, not in PostgreSQL.
- **`analysis.total`:** level, entity id, window, threshold, retrieval version, wind product, total (5th, 50th, 95th percentile), time-averaged rate, number of events, coverage.
- **`analysis.reported`:** asset, period, reported emissions, source document.

(design-extremes-analysis-worked-example)=
## Worked example

**Detections to plume groups.** Event E-0450 has five plume groups. The 14 September plume group combines the Tanager and Sentinel-2 detections:

```text
plume group  date    rate (kg/h)
PG-3090       4 Sep  1100 ± 400
PG-3094       6 Sep   900 ± 350
PG-3097       9 Sep  1200 ± 450
PG-3102      14 Sep  1070 ± 275   (980 ± 310 and 1400 ± 600)
PG-3108      19 Sep  1000 ± 380
```

**The event's rate when emitting.** The inverse-variance mean of the five plume groups:

```text
Q̄ = 1040 ± 160 kg/h
```

**The event's total.** With duty cycle 5/7 and duration between 15 and 18 days ([page 5](#design-extremes-monitoring)):

```text
M = 1040 kg/h × 0.71 × (15 to 18 days)
  = 268 to 322 t   (central values only)

Monte Carlo, with all uncertainties:
  median 273 t, 90% interval [152, 405] t
```

**The cross-check.** The persistence estimate for September uses $\hat{P}$ from page 5:

```text
M ≈ (5/14) × 1040 kg/h × 720 h
  median 273 t, 90% interval [135, 458] t
```

The two estimates agree, so the event boundaries look sound.

**Two rates, one source.**

```text
rate when emitting:   1040 kg/h
time-averaged rate:    380 kg/h   (273 t / 720 h)
```

Both are true; they answer different questions.

**Up the hierarchy.** September 2026, emissions from plumes above 1 t/h. Numbers above facility level are illustrative:

```text
level                          total (t)   90% interval
source S-0931                       273    [152, 405]
source S-0947 (flare)                18    [8, 31]
facility 1042, Well Pad 17-B        291    [168, 424]
asset 880, Lease 45-1123            410    [270, 560]
group: Mesa Ridge Permian           640    [450, 850]
region: Permian Basin            48,000    [41,000, 56,000]
  of which attributed            31,000
  of which unattributed          17,000
region: United States            95,000    [84,000, 107,000]
continent: North America        120,000    [106,000, 135,000]
world                           610,000    [560,000, 665,000]
```

Every row is computed by summing stored samples, not by adding the rows above it, so the intervals stay consistent at every level.

**Against the reported number.** Mesa Ridge Operating reported 120 t for Lease 45-1123 in September. The satellite lower bound is 410 t, a ratio of about 3.4, which goes into the next notification to the Texas regulator.

(design-extremes-analysis-rules)=
## Rules

Every rate says whether it is a rate when emitting or a time-averaged rate. Every total carries its window, threshold, coverage and versions. Regional totals come from locations, not from attribution. Groups are summed from sources, never from each other. Uncertainties are aggregated by summing samples, never by adding variances or percentiles. New versions add totals; they never replace them.

(design-extremes-analysis-open-questions)=
## Open questions

**Below-threshold emissions.** Satellite totals miss everything below the detection threshold. Should totals be extended with a model of the emission size distribution, fitted to the detected tail, to estimate what is missing?

**Shared wind errors.** How large is the error shared between detections that use the same reanalysis wind, and should it be estimated from reanalysis ensembles?

**Annual totals.** Months with poor coverage, such as cloudy seasons, make annual sums uneven. Is an annual total the sum of monthly totals, or a separate estimate with its own coverage correction?

**Boundaries.** Reported emissions follow the operator's accounting boundaries, which may not match the facilities linked to an asset. How is that mismatch shown in the comparison?

The framework's pages: [The point](#design-extremes) · [Problem classes](#design-extremes-classes) · [Discovery](#design-extremes-discovery) · [Monitoring](#design-extremes-monitoring) · [Attribution](#design-extremes-attribution) · **Analysis**.

:::{admonition} Sources and status
:class: dropdown
From the artifact "Extreme events framework: analysis", page 6 of the design doc, October 2026, converted on 8 December 2026. Draft. Companion Markdown: 06-analysis.md
Every section of the page is here, in its order. Changed in conversion: the stage lists became live flow figures, with their examples listed after them; the maths, rendered in the browser by the source, is MyST maths; the decorative field of isolines at the top of the page is left out.
Not linked, because their pages are not on this site yet: nothing.
:::
