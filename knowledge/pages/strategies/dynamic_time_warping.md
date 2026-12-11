# dynamic_time_warping

Taught in: algorithms (chapter 11).

Lives: in memory.

Verb: `matching`.
Rung: algorithm.
Layer: general.

Align two series that show the same shape at different speeds, by stretching each in time until they differ least.

## What the name hides

That it aligns anything with anything: there is always a best alignment, even between unrelated series.
The window that limits the stretching is what keeps it honest.
Its distance is not a metric, so it cannot go into an index that needs one.

## In maths

```text
D(i, j) = |a_i − b_j| + min(D(i−1, j), D(i, j−1), D(i−1, j−1))
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `first` | ({first}) | `{value}` |
| input | `second` | ({second}) | `{value}` |
| output | `partner` | ({first}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `assignment` | `least_total_difference` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `3*n*m` | illustrative |
| memory | `n*m` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `align_2022_with_2003`, clause `align_two_heatwaves`: admitted. It is in the plan selection chose.
- `argo_floats_near_crossovers`, clause `floats_within_radius_of_crossovers`: wrong answer (asked for within_radius; it gives least_total_difference).
- `attach_wind_to_detections`, clause `attach_wind_steps`: wrong answer (asked for latest_at_or_before; it gives least_total_difference).
- `drought_at_each_heatwave_onset`, clause `drought_in_force_at_onset`: wrong answer (asked for latest_at_or_before; it gives least_total_difference).
- `find_facilities_near_soundings`, clause `find_facilities_within_radius`: wrong answer (asked for within_radius; it gives least_total_difference).
- `find_maintenance_at_detection`, clause `find_maintenance_covering_detections`: wrong answer (asked for overlaps_the_query; it gives least_total_difference).
- `find_scenes_over_site`, clause `keep_scenes_over_site`: wrong answer (asked for boxes_overlap; it gives least_total_difference).
- `follow_flooded_areas`, clause `link_flooded_areas`: wrong answer (asked for same_label_for_the_same_feature; it gives least_total_difference).
- `gauge_hours_for_altimeter_passes`, clause `gauge_hour_at_each_pass`: wrong answer (asked for latest_at_or_before; it gives least_total_difference).
- `rank_facilities_by_unreported_methane`, clause `attribute_plumes`: wrong answer (asked for one_partner_or_none; it gives least_total_difference).
- `reuse_pipeline_results`, clause `reuse_stored_results`: wrong answer (asked for same_inputs_same_result; it gives least_total_difference).
- `track_ocean_eddies`, clause `link_eddies_in_time`: wrong answer (asked for same_label_for_the_same_feature; it gives least_total_difference).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: dtw, time warping.

## Other notations

```tex
D_{i,j} = \vert a_i - b_j \vert + \min(D_{i-1,j}, D_{i,j-1}, D_{i-1,j-1})
```

```numpy
D[i, j] = abs(a[i] - b[j]) + min(D[i - 1, j], D[i, j - 1], D[i - 1, j - 1])
```

## Principles it rests on

- `non_uniqueness`: Different causes can produce the same observation, so an inversion needs prior information to choose.
