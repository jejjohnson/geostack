# overlap_tracking

Also called: label overlap linking.

Verb: `track`, a kind of `matching`.
Rung: algorithm.
Layer: general.

Give a feature on one frame the label of the feature it overlaps most on the frame before, and a new label when it overlaps none.

## What the name hides

That a feature moves less than its own size between two frames, so it overlaps itself.
What happens when two features merge or one splits: the larger keeps the label and the other ends or starts.
A feature missed on one frame is cut into two tracks.

## In maths

```text
label_t(k) = argmax_j |R_t(k) ∩ R_{t−1}(j)|, or a new label when every overlap is empty
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `labels` | (time, {element}) | `1` |
| output | `tracks` | (time, {element}) | `1` |

Settings: `max_gap_steps` = `0`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `assignment` | `same_label_for_the_same_feature` | `well_sampled` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `3*T*N` | illustrative |
| memory | `2*N` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `align_2022_with_2003`, clause `align_two_heatwaves`: wrong answer (asked for least_total_difference; it gives same_label_for_the_same_feature).
- `argo_floats_near_crossovers`, clause `floats_within_radius_of_crossovers`: wrong answer (asked for within_radius; it gives same_label_for_the_same_feature).
- `attach_wind_to_detections`, clause `attach_wind_steps`: wrong answer (asked for latest_at_or_before; it gives same_label_for_the_same_feature).
- `drought_at_each_heatwave_onset`, clause `drought_in_force_at_onset`: wrong answer (asked for latest_at_or_before; it gives same_label_for_the_same_feature).
- `find_facilities_near_soundings`, clause `find_facilities_within_radius`: wrong answer (asked for within_radius; it gives same_label_for_the_same_feature).
- `find_maintenance_at_detection`, clause `find_maintenance_covering_detections`: wrong answer (asked for overlaps_the_query; it gives same_label_for_the_same_feature).
- `find_scenes_over_site`, clause `keep_scenes_over_site`: wrong answer (asked for boxes_overlap; it gives same_label_for_the_same_feature).
- `follow_flooded_areas`, clause `link_flooded_areas`: wrong answer (needs well_sampled = True; declared False).
- `gauge_hours_for_altimeter_passes`, clause `gauge_hour_at_each_pass`: wrong answer (asked for latest_at_or_before; it gives same_label_for_the_same_feature).
- `rank_facilities_by_unreported_methane`, clause `attribute_plumes`: wrong answer (asked for one_partner_or_none; it gives same_label_for_the_same_feature).
- `reuse_pipeline_results`, clause `reuse_stored_results`: wrong answer (asked for same_inputs_same_result; it gives same_label_for_the_same_feature).
- `track_ocean_eddies`, clause `link_eddies_in_time`: admitted. It is in the plan selection chose.

## In GeoStack

Searched for and not found.
Searched: The source of the libraries under references/, for "track", "eddy", "link" and "overlap". xrops has eddy kinetic energy and geoops a feature-detection operator; nothing links features from one frame to the next.

## Other notations

```tex
\ell_t(k) = \op{argmax}_j \vert R_t(k) \cap R_{t-1}(j) \vert
```

```numpy
overlap = np.bincount(previous.ravel() * kmax + current.ravel(), minlength=kmax * kmax).reshape(kmax, kmax)
```

## Principles it rests on

- `identity_through_time`: A feature seen at two times is the same feature only if it moved less than the distance to its neighbours, so the time between frames sets what can be tracked.

## Sources

- Chelton, Schlax and Samelson (2011), Prog. Oceanogr. 91, 167–216
