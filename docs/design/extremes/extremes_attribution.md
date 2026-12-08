---
title: "Attribution: from detections to responsible companies"
subtitle: "Design · extreme events framework · page 5 of 6 · working title, October 2026"
short_title: "Attribution"
description: "How detections are linked to sources, facilities, reporting assets, companies and governments, how ownership is tracked over time, and how feedback flows back in."
label: "design-extremes-attribution"
date: 2026-10-01
keywords: ["extreme events", "framework", "discovery", "monitoring", "attribution", "analysis", "design"]
numbering:
  figure: true
  equation: true
---

+++ {"part": "abstract"}

How detections are linked to sources, facilities, reporting assets, companies and governments, how ownership is tracked over time, and how feedback flows back in.

+++

:::{note} Running example
Methane plumes over the Permian Basin, ending with the Tanager plume of 14 September 2026 (detection 48213).
:::

(design-extremes-attribution-what-attribution-has-to-answer)=
## What attribution has to answer

Attribution answers one question at five levels:

1. **Where does it come from?** The physical emission point, found from the data.
1. **Which site is it?** The facility that point belongs to.
1. **Which reporting unit?** The asset under which that facility is licensed and reports to government.
1. **Who is responsible?** The companies that owned and operated that asset *at the time of the detection*.
1. **Who has authority?** The governments and regulators with jurisdiction over the facility, who can act on the emission.

The last level is the one most systems get wrong. Facilities change hands. A plume from July and a plume from September at the same well pad can belong to two different operators, and a notification must go to the right one.

This page covers entity attribution: linking detections to physical things and legal entities. Driver attribution (e.g. the physical causes of a heatwave) is a different kind of claim and is left for a later page.

(design-extremes-attribution-six-kinds-of-entity)=
## Six kinds of entity

(fig-design-extremes-attribution-six-kinds-of-entity)=
:::::{div}
:class: gs-figure

::::{div}
:class: gs-flow
:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`Detection` {span .gs-q}`One sensor, one observation`
:::

<div class="gs-arrow"><span class="gs-arrow-label">clustered into a source</span></div>

:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`Source` {span .gs-q}`A persistent emission point, inferred from repeated detections`
:::

<div class="gs-arrow"><span class="gs-arrow-label">attributed to a facility</span></div>

:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`Facility` {span .gs-q}`A site grouping sources: a well pad, compressor station, landfill or mine`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`Asset` {span .gs-q}`A government reporting unit: a lease, licence, concession, permit or reported facility, issued by a government`
:::

<div class="gs-arrow"><span class="gs-arrow-label">owned and operated by companies, over time</span></div>

:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`Company` {span .gs-q}`A legal entity, with parents and subsidiaries over time`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`Government` {span .gs-q}`A national or sub-national government, or a regulator. Linked directly to facilities, and issues assets`
:::
::::

:::{div}
:class: gs-figcap
Six kinds of entity, in order, each with what it is or asks, and what passes to the next on the arrows.
:::
:::::

Facility
: → located in and regulated by governments, over time

**Sources come from data; facilities and assets come from registries.** A source exists because we saw emissions there repeatedly. A facility exists because a registry or an analyst says there is a site there, and it groups every source on that site. An asset exists because a government issued a licence or requires a report for it. Attribution is the act of linking data to registries, which is why sources and facilities are separate entities.

**A facility's emissions are the sum of its sources.** One well pad can have a tank vent and a flare as two separate sources, each with its own history, adding up to the facility total.

**Governments attach to facilities directly.** A facility sits in a jurisdiction whether or not its reporting unit is known, so the link does not depend on the asset. It is usually derived from administrative boundaries, but it must also be assertable by hand: offshore platforms, border areas and facilities regulated by an agency other than the one the map suggests. One facility typically has several links, such as a national government and a state regulator, each with a role (jurisdiction or regulator) and a validity period.

**Assets are how the outside world counts.** Regulators, inventories and company reports use reporting units, not satellite-derived sites. Linking facilities to assets is what lets satellite estimates be compared against what was reported.

**Attribution is decided per source, not per detection.** Linking detections to a source is spatial clustering and runs automatically. Linking a source to a facility is the judgement that needs review. Doing that review once per source, instead of once per plume, means an analyst confirms a well pad once and every later plume inherits it.

**Companies attach to assets through roles.** A role is owner or operator, with an ownership share, and a validity period. Licences and concessions are what companies hold, so that is where ownership lives; facilities inherit it through their asset. The owner and the operator are often different companies, and both can change.

(design-extremes-attribution-scoring-candidates)=
## Scoring candidates

For each source, candidate facilities within a search radius are scored using the wind at each detection.

Let $d$ be the distance from a candidate facility to the source, in metres. Let $\theta_s$ be the bearing from the facility to the source. Let $\theta_w$ be the direction the wind blows toward at the detection time, from reanalysis (e.g. ERA5). Let $\Delta\theta = |\theta_s - \theta_w|$, wrapped to $[0^\circ, 180^\circ]$. Let $L$ be a distance scale and $\sigma_\theta$ an angular tolerance.

For one detection, the candidate's score is

A facility close to the source and directly upwind scores near 1.

For a source with $N$ detections indexed by $n$, each with its own wind, the source-level score is the mean

Repeated detections under different winds sharpen attribution: a facility that is upwind for every detection keeps a high score, while one that was upwind only by coincidence drops.

The score ranks candidates; it is not a probability. It becomes one only after calibration against reviewed attributions, which is one reason feedback matters (section 6).

(design-extremes-attribution-tracking-ownership-over-time)=
## Tracking ownership over time

Every relationship carries a validity period, `valid_from` and `valid_to`. A change never overwrites a row: the old row is closed by setting `valid_to`, and a new row is opened.

Every fact also carries an **assertion**: who said it, when, and from which record. Registries disagree, so the system stores what each provider asserts and records which assertion was accepted as canonical. Provider records map to canonical entities through a crosswalk table, so a facility known by three IDs in three registries is still one facility.

"Who was the operator on 14 September?" is then an ordinary query: find the operator role whose validity period contains that date.

(design-extremes-attribution-the-data-model)=
## The data model

### 5.1Entities (schema `entities`)

- **`government`:** id, name, level (national, sub-national, regulator), country, parent (e.g. a regulator under a state).
- **`company`:** id, name, country.
- **`company_relation`:** parent, child, kind (subsidiary, joint venture), validity period.
- **`source`:** id, location, kind if known (vent, flare, tank), first and last detection, status.
- **`facility`:** id, name, kind, geometry, status, validity period.
- **`asset`:** id, name, kind (lease, licence, concession, permit), issuing government, government reporting id, validity period.
- **`facility_government`:** facility, government, role (jurisdiction or regulator), validity period, assertion.
- **`facility_asset`:** facility, asset, validity period, assertion.
- **`asset_role`:** asset, company, role (owner or operator), share, validity period, assertion.
- **`xref`:** entity, provider, provider record id, match score.

### 5.2Provenance (schema `core`)

- **`assertion`:** id, provider (registry, regulator, company, analyst, operator feedback), provider record id, asserted at, accepted or not.

### 5.3Attribution (schema `attr`)

- **`detection_source`:** detection, source, clustering run.
- **`attribution`:** source, facility, score, method (automatic or analyst), status (proposed, confirmed, rejected, superseded), decided by, decided at, supersedes.
- **`notification`:** attribution, recipient (a company or a government), detections and events covered, sent at. This stores who was told, as a historical fact, rather than recomputing it.
- **`feedback`:** from whom (analyst, operator, government, field team), about what (attribution, facility or notification), kind, received at, resulting action.

(design-extremes-attribution-feedback)=
## Feedback

Feedback arrives from four directions, and each one changes something specific:

- **Analyst review** confirms, rejects or reassigns an attribution, which creates a new `attribution` row that supersedes the old one.
- **Operator response** reports a repair, disputes the attribution, or states the facility belongs to someone else. A dispute about ownership becomes a new assertion, not an edit.
- **Government or regulator input** corrects registry data, again as new assertions.
- **Field verification** confirms or refutes an emission on the ground.

A reported repair is a claim to check, not a result. It opens a monitoring question: do later clear observations of the source show no plume? That link to monitoring is what turns feedback into evidence.

Feedback also improves the system itself. Confirmed and rejected attributions are the labels that calibrate the score in section 3.

(design-extremes-attribution-worked-example)=
## Worked example

**Clustering.** Three plumes within 150 m of each other are clustered into one source:

```text
detections     date         cluster
  47001        2026-07-02   → source S-0931
  47655        2026-08-03   → source S-0931
  48213        2026-09-14   → source S-0931

entities.source
  id:             S-0931
  location:       POINT(-103.4095 31.8758)
  first_detected: 2026-07-02
  last_detected:  2026-09-14
```

**Scoring.** Two facilities lie within the 2 km search radius:

```text
candidate                  d       mean Δθ   S
Well Pad 17-B (1042)       300 m   12°       0.86
Compressor Stn 9 (1077)    1.4 km  40°       0.21
```

**Proposal and review.** The automatic step proposes Well Pad 17-B, and an analyst confirms it, looking at the plume rasters and satellite basemap:

```text
attr.attribution
  id:          A-2210
  source:      S-0931
  facility:    1042   (Well Pad 17-B)
  score:       0.86
  method:      analyst
  status:      confirmed
  decided_by:  analyst_04
  supersedes:  A-2209   (the automatic proposal)
```

**The facility groups sources.** A second source on the same pad, a flare seen twice in September, is attributed to the same facility:

```text
facility 1042  Well Pad 17-B
  source S-0931   tank vent   3 detections
  source S-0947   flare       2 detections
```

**The facility belongs to an asset.** The state regulator's lease registry places Well Pad 17-B under one reporting unit:

```text
entities.asset
  id:            880
  name:          Lease 45-1123
  kind:          lease
  issued_by:     government 21 (state regulator)
  reporting_id:  45-1123   (regulator's id)

entities.facility_asset
  facility 1042 → asset 880   valid_from 2019-03-01
```

**The facility is linked to its governments.** Two links come from administrative boundaries and one from the regulator's registry:

```text
entities.government
  id   name                     level        parent
  1    United States            national     —
  20   Texas                    sub-national 1
  21   Texas state regulator    regulator    20

entities.facility_government   (facility 1042)
  government               role          assertion
  1   United States        jurisdiction  admin boundaries
  20  Texas                jurisdiction  admin boundaries
  21  Texas regulator      regulator     regulator registry
```

**Ownership over time.** The lease was sold on 1 August 2026:

```text
entities.asset_role   (asset 880)
  company                   role      valid_from   valid_to
  Permian Example Energy    operator  2019-03-01   2026-07-31
  Permian Example Energy    owner     2019-03-01   2026-07-31
  Mesa Ridge Operating      operator  2026-08-01   (open)
  Mesa Ridge Operating      owner     2026-08-01   (open)
```

So the July plume belongs to Permian Example Energy, and the August and September plumes belong to Mesa Ridge Operating:

```sql
SELECT e.id, e.datetime, c.name AS operator
FROM attr.detection_source ds
JOIN events.detection e    ON e.id = ds.detection_id
JOIN attr.attribution a    ON a.source_id = ds.source_id
                          AND a.status = 'confirmed'
JOIN entities.facility_asset fa
                           ON fa.facility_id = a.facility_id
                          AND e.datetime >= fa.valid_from
                          AND (fa.valid_to IS NULL OR e.datetime <= fa.valid_to)
JOIN entities.asset_role r ON r.asset_id = fa.asset_id
                          AND r.role = 'operator'
                          AND e.datetime >= r.valid_from
                          AND (r.valid_to IS NULL OR e.datetime <= r.valid_to)
JOIN entities.company c    ON c.id = r.company_id
WHERE ds.source_id = 'S-0931';
```

```text
47001 | 2026-07-02 | Permian Example Energy
47655 | 2026-08-03 | Mesa Ridge Operating
48213 | 2026-09-14 | Mesa Ridge Operating
```

**Notification and feedback.** Two notifications go out for detections 47655 and 48213: one to the Texas state regulator (government 21), and one to Mesa Ridge Operating. Ten days later, the operator replies:

```text
attr.feedback
  from:     operator (Mesa Ridge Operating)
  about:    notification N-0388
  kind:     repair_reported
  payload:  "replaced tank hatch seal, 2026-09-20"
  action:   verify via monitoring from 2026-09-21
```

Monitoring then shows four clear Sentinel-2 observations of S-0931 in October with no plume. The source's status becomes `mitigated`, with the observations as evidence. Had a plume reappeared, the source would stay active, and the new detection would be linked to the same notification thread.

(design-extremes-attribution-rules)=
## Rules

Every relationship has a validity period; changes close old rows and open new ones. Every fact has an assertion; nothing enters the canonical tables without saying where it came from. Attribution is reviewed per source; detections inherit it. Company responsibility is resolved at the detection time, never from the current owner. Jurisdiction is linked to the facility itself, so it is known even when the asset or owner is not. What was sent to whom is stored, not recomputed. Feedback is recorded as new rows; it never edits history.

(design-extremes-attribution-open-questions)=
## Open questions

**Unattributed sources.** A source with no candidate within the search radius may be missing from every registry. Should it create a candidate facility for an analyst to identify from imagery?

**Who is notified first.** Some programmes notify governments first and let them contact operators; others notify both at once. The model supports either, but the routing rule has to be chosen per country, and it should live in data, not in code.

**Shared ownership.** When a facility has several owners with shares, which one is notified: the operator only, or all owners?

**Where roles live.** Ownership is placed on assets here, but some registries record the operator per facility or per well. Should `facility_role` exist as an optional override for those cases?

**Facilities with no asset.** In many countries the reporting unit is unknown or not public. A facility then has no asset, and ownership must be asserted directly, for example from company disclosures.

**Calibration.** How many reviewed attributions are needed before the score in section 3 can be reported as a probability?

The framework's pages: [The point](#design-extremes) · [Problem classes](#design-extremes-classes) · [Discovery](#design-extremes-discovery) · [Monitoring](#design-extremes-monitoring) · **Attribution** · [Analysis](#design-extremes-analysis).

:::{admonition} Sources and status
:class: dropdown
From the artifact "Extreme events framework: attribution", page 5 of the design doc, October 2026, converted on 8 December 2026. Draft. Companion Markdown: 04-attribution.md
Every section of the page is here, in its order. Changed in conversion: the stage lists became live flow figures, with their examples listed after them; the maths, rendered in the browser by the source, is MyST maths; the decorative field of isolines at the top of the page is left out.
Not linked, because their pages are not on this site yet: nothing.
:::
