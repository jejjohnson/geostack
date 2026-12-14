---
title: "Monitoring: watching known places over time"
subtitle: "Design · extreme events framework · page 4 of 6 · working title, October 2026"
short_title: "Monitoring"
description: "How known locations are revisited, how detections become events with a start and an end, how repeated looks become persistence, and when an alert is raised."
label: "design-extremes-monitoring"
date: 2026-10-01
keywords: ["extreme events", "framework", "discovery", "monitoring", "attribution", "analysis", "design"]
numbering:
  figure: true
  equation: true
---

+++ {"part": "abstract"}

How known locations are revisited, how detections become events with a start and an end, how repeated looks become persistence, and when an alert is raised.

+++

:::{note} Running example
Location 231, a monitored well pad in the Permian Basin, through September and October 2026.
:::

(design-extremes-monitoring-what-monitoring-has-to-answer)=
## What monitoring has to answer

Discovery asks where something is happening. Monitoring asks, for places we already know about:

1. **Is it active now?** Was there a plume at the last clear look?
1. **When did it start and stop?** Over which period was it emitting?
1. **How often?** Out of all clear looks, how many showed a plume?
1. **Did it stop after a repair?** Do later clear looks show nothing?

Questions 2 to 4 cannot be answered from detections alone. They need every clear look that found nothing, which is why observations are recorded as carefully as detections.

(design-extremes-monitoring-six-objects)=
## Six objects

(fig-design-extremes-monitoring-six-objects)=
:::::{div}
:class: gs-figure

::::{div}
:class: gs-flow
:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`Location` {span .gs-q}`Where we look: an area of interest around a known site`
:::

<div class="gs-arrow"><span class="gs-arrow-label">revisited by</span></div>

:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`Location image` {span .gs-q}`One crop of one scene over the location (multispectral), or a hyperspectral scene covering it`
:::

<div class="gs-arrow"><span class="gs-arrow-label">summarized as</span></div>

:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`Observation` {span .gs-q}`One look: how much of the location was valid, and the smallest plume it could see`
:::

<div class="gs-arrow"><span class="gs-arrow-label">merged into</span></div>

:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`Observation group` {span .gs-q}`Looks close in time, such as the same pass seen by two sensors`
:::

<div class="gs-arrow"><span class="gs-arrow-label">contains zero or more</span></div>

:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`Plume group` {span .gs-q}`The detections from one observation group, merged across sensors: one moment`
:::

<div class="gs-arrow"><span class="gs-arrow-label">chained across looks into</span></div>

:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`Event` {span .gs-q}`One episode with a start and an end, known within bounds`
:::
::::

:::{div}
:class: gs-figcap
Six objects, in order, each with what it is or asks, and what passes to the next on the arrows.
:::
:::::

**A location is where we look; a facility is what is there.** A location is usually created around a facility, or promoted from a discovery candidate, but it is a monitoring decision: its area, its sensors and its revisit schedule. One location can contain several sources and even several facilities.

**An observation group counts once.** Tanager at 17:32 and Sentinel-2 at 17:52 over the same well pad are one look at one moment, not two. Observations of the same location within a short window (e.g. one hour) are merged into a group, and persistence is counted per group. This prevents a well-observed site from looking more persistent than a poorly observed one.

**A plume group is one moment; an event is one episode.** The plume seen by Tanager and the plume seen by Sentinel-2 twenty minutes later are two detections, each with its own emission rate and uncertainty, and one plume group. Plume groups on successive looks are chained into an event, which has a beginning and an end.

**Events and sources answer different questions.** An event is one episode in time at one location. A source ([page 4](#design-extremes-attribution)) is one point in space, which can have many events over the years.

(design-extremes-monitoring-events-start-end-and-duration)=
## Events: start, end and duration

We never see an emission start or stop. We only see the looks around it, so the start and end of an event are known only within bounds.

For one event, let

- $t_a$ be the last valid look *without* a plume before the event,
- $t_b$ be the first look *with* a plume,
- $t_c$ be the last look *with* a plume,
- $t_d$ be the first valid look *without* a plume after it.

The start $t_0$ and end $t_1$ then satisfy

and the duration $D = t_1 - t_0$ is bounded by

These are interval-censored times, the standard object of survival analysis. "Sometimes" in practice means a missing bound: with no clear look before the first detection, $t_a$ is unknown and the start has no lower bound; while the event is still going, $t_d$ does not exist yet and the event is open.

**Closing an event.** An event closes after two consecutive valid looks without a plume. A single non-detection inside an event does not close it; it marks the emission as intermittent. Only looks whose detection limit is below the event's emission rate count: a Sentinel-2 non-detection cannot close an event that only Tanager could see.

**Duty cycle.** Let $n_e$ be the number of valid looks between $t_b$ and $t_c$, and $k_e$ how many showed a plume. The within-event duty cycle $f_e = k_e / n_e$ is the fraction of the episode during which the source appeared to be emitting. Page 6 uses it to turn rates into totals.

**Duration conditions.** Problem classes with a duration rule, such as the five-day minimum for a marine heatwave ([page 2](#design-extremes-classes)), apply it here: an episode shorter than the rule is kept as plume groups but never becomes an event.

(design-extremes-monitoring-location-lifecycle)=
## Location lifecycle

(fig-design-extremes-monitoring-location-lifecycle)=
:::::{div}
:class: gs-figure

::::{div}
:class: gs-flow
:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`Candidate` {span .gs-q}`Proposed by discovery`
:::

<div class="gs-arrow"><span class="gs-arrow-label">promoted by an analyst or a rule</span></div>

:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`Monitored` {span .gs-q}`Revisited on schedule`
:::

<div class="gs-arrow"><span class="gs-arrow-label">paused or resumed</span></div>

:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`Paused` {span .gs-q}`Kept, not revisited`
:::

<div class="gs-arrow"><span class="gs-arrow-label">retired</span></div>

:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`Retired` {span .gs-q}`Closed, with history kept`
:::
::::

:::{div}
:class: gs-figcap
Location lifecycle, in order, each with what it is or asks, and what passes to the next on the arrows.
:::
:::::

A candidate is promoted by an analyst, or automatically by a rule such as two plume groups within 90 days. Every transition is a row with who, when and why, never an overwrite.

(design-extremes-monitoring-the-monitoring-etl)=
## The monitoring ETL

For each monitored location:

1. **Select.** Query the local inventory ([page 3](#design-extremes-discovery)) for new scenes intersecting the location's area, for each sensor on its schedule.
1. **Crop.** For multispectral sensors, crop the scene to the location, plus the reference dates the retrieval method needs, and register a location image item in `msi-location-images`.
1. **Retrieve.** Run the retrieval and segmentation operators on the crop.
1. **Observe.** Write one observation row: valid fraction and estimated detection limit.
1. **Detect.** Write any detections, linked to the location.
1. **Group.** Merge the new observation and detections into observation groups and plume groups.
1. **Chain.** Extend an open event, open a new one, or close one under the closure rule.

Hyperspectral scenes are not cropped. The discovery run ([page 3](#design-extremes-discovery)) already wrote an observation for every monitored location the scene covered, so monitoring only has to group and chain them.

(design-extremes-monitoring-persistence)=
## Persistence

### 6.1The simple rate

Let $W$ be a time window, such as a calendar month. Let $n$ be the number of valid observation groups of the location in $W$, where valid means the valid fraction exceeds a minimum such as 0.8. Let $k$ be how many of those contain at least one plume group.

The persistence is

### 6.2Uncertainty

With few looks, $P$ is noisy: 1 out of 2 and 10 out of 20 are both 0.5, but mean very different things. Treat each valid look as a trial with an unknown probability $p$ of showing a plume. Starting from a uniform prior, the posterior on $p$ is a Beta distribution,

and the report gives its mean and a 90% interval instead of a bare ratio.

### 6.3Detection limits

A look that finds nothing only says there was no plume *large enough to see*. Sentinel-2 cannot see an emission that Tanager can, so a Sentinel-2 non-detection is weak evidence against a small emitter.

Let $q$ be an emission-rate threshold, and let $\mathrm{DL}_j$ be the estimated detection limit of observation group $j$. The persistence above $q$ counts only the looks that could have seen an emission of that size. With $\#$ meaning "the number of",

Persistence is then always reported with the threshold it applies to, e.g. "46% of looks able to see 1 t/h".

(design-extremes-monitoring-alerts)=
## Alerts

Alerts fire on events and attributed sources, never on raw detections, so one episode seen by two sensors raises one alert.

Five triggers cover most needs:

- **Event opened** at a monitored location.
- **Event still open** after a set time, e.g. 14 days.
- **Persistence crossing a threshold**, e.g. above 30% over 60 days.
- **Reappearance**: a new event at a source after a reported repair ([page 4](#design-extremes-attribution)).
- **Large emission**, e.g. a plume group with an emission rate above 5 t/h.

Thresholds live in data, per location or per country, not in code.

(design-extremes-monitoring-the-data-model)=
## The data model

### 8.1Entities and observations

- **`entities.location`:** id, area, status, created from (facility or candidate detection), sensors, revisit schedule.
- **`entities.location_status`:** location, status, from, by, reason; one row per transition.
- **`core.observation`:** location, STAC item, sensor, datetime, valid fraction, detection limit, observation group.
- **`core.observation_group`:** id, location, start and end time.

### 8.2Detections and events

- **`events.detection`:** as on page 3, plus plume group.
- **`events.plume_group`:** id, location, observation group, event.
- **`events.event`:** id, location, source, $t_a$, $t_b$, $t_c$, $t_d$, status (open or closed), looks and detections inside it.

### 8.3Monitoring

- **`mon.persistence`:** a materialized view per location, window and threshold: $n$, $k$, posterior mean and interval.
- **`mon.alert_rule`:** trigger kind, threshold, scope (location or country).
- **`mon.alert`:** rule, location, event or source, raised at, status.

(design-extremes-monitoring-worked-example)=
## Worked example

**The location.** Location 231 was created around Well Pad 17-B after the first plume in July:

```text
entities.location
  id:        231
  area:      POLYGON(…2×2 km around facility 1042…)
  status:    monitored
  from:      facility 1042
  sensors:   sentinel-2, landsat-8/9,
             plus any hyperspectral scene
```

**One pass, two sensors.** On 14 September, Tanager (17:32) and Sentinel-2 (17:52) both see the pad:

```text
core.observation
  item                           sensor   valid  DL
  hsi_TAN_20260914T173200_v2.3   tanager  0.97   120 kg/h
  msi_loc0231_S2B_20260914_v1.4  s2b      0.94   900 kg/h
  → both in observation group OG-7710

events.detection
  48213  tanager  980 kg/h ± 310
  48220  s2b     1400 kg/h ± 600
  → both in plume group PG-3102
```

One look, two measurements.

**September, look by look.** Location 231 has 17 observation groups in September; 3 are cloudy, leaving 14 valid:

```text
date    plume?
 1 Sep  no
 3 Sep  no
 4 Sep  yes   ← t_b, event opens
 6 Sep  yes
 9 Sep  yes
11 Sep  no    (single gap: intermittent)
14 Sep  yes   (PG-3102, two sensors)
16 Sep  no    (single gap: intermittent)
19 Sep  yes   ← t_c
21 Sep  no    ← t_d
24 Sep  no    second clear look: event closes
26 Sep  no
28 Sep  no
30 Sep  no
```

**The event.**

```text
events.event
  id:      E-0450
  source:  S-0931
  t_a:     3 Sep    t_b: 4 Sep
  t_c:    19 Sep    t_d: 21 Sep
  start:   in (3 Sep, 4 Sep]
  end:     in [19 Sep, 21 Sep)
  duration between 15 and 18 days
  looks inside: 7, with plume: 5
  duty cycle: 5/7 ≈ 0.71
  status:  closed
```

The July and August detections at the same source belong to earlier events, E-0391 and E-0420.

**September persistence.** Across all 14 valid looks, 5 contain a plume group:

```text
n = 14, k = 5
P = 5/14 ≈ 0.36
posterior Beta(6, 10): mean 0.38, 90% interval [0.19, 0.58]
```

Restricted to looks able to see 1 t/h, 11 groups qualify, and all 5 plume groups are above 1 t/h:

```text
n_q = 11, k_q = 5
posterior Beta(6, 7): mean 0.46, 90% interval [0.25, 0.68]
reported as: "46% of looks able to see 1 t/h"
```

**Alerts.** Event E-0450 raised one "event opened" alert on 4 September. It was still open on 18 September, raising an "event still open" alert. The 60-day persistence crossed 30% along the way, raising a third alert for the location.

**After the repair.** The operator reported a repair on 20 September ([page 4](#design-extremes-attribution)), and the event closed on 24 September with $t_d$ on 21 September, consistent with the repair. In October, location 231 has four valid observation groups, all with detection limits below 1 t/h, and no plume groups:

```text
n_q = 4, k_q = 0
posterior Beta(1, 5): mean 0.17
```

Source S-0931 is marked `mitigated`, with those four observations as evidence. Four clear looks lower the estimate but do not prove zero, which is why the posterior, not the bare 0/4, is what gets reported.

(design-extremes-monitoring-rules)=
## Rules

Every clear look is recorded, whether or not it found anything. Persistence is counted per observation group, never per sensor. Event start and end are stored as bounds, never as single dates. Only looks able to see an event's emission rate can close it. Persistence is always reported with its window, its threshold and its uncertainty. Alerts fire on events and sources, never on raw detections. Location status changes are rows, never overwrites.

(design-extremes-monitoring-open-questions)=
## Open questions

**Detection-limit estimates.** The detection limit per observation is itself a model output, from retrieval noise and surface brightness. How is it estimated per sensor, and is it validated against controlled releases?

**Grouping window.** Is one hour right for merging observations, or should it depend on how fast emissions at that kind of facility change?

**Closure rule.** Two consecutive valid non-detections close an event here. Should the number depend on the sensor's revisit rate, or on the kind of facility?

**Intermittent emitters.** A tank that vents every few hours will look intermittent at any revisit rate. The within-event duty cycle (section 3) captures this crudely; should it be an explicit on/off process instead of independent trials?

The framework's pages: [The point](#design-extremes) · [Problem classes](#design-extremes-classes) · [Discovery](#design-extremes-discovery) · **Monitoring** · [Attribution](#design-extremes-attribution) · [Analysis](#design-extremes-analysis).

:::{admonition} Sources and status
:class: dropdown
From the artifact "Extreme events framework: monitoring", page 4 of the design doc, October 2026, converted on 8 December 2026. Draft. Companion Markdown: 05-monitoring.md
Every section of the page is here, in its order. Changed in conversion: the stage lists became live flow figures, with their examples listed after them; the maths, rendered in the browser by the source, is MyST maths; the decorative field of isolines at the top of the page is left out.
Not linked, because their pages are not on this site yet: nothing.
:::
