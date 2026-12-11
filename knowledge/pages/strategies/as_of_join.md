# as_of_join

Taught in: databases (chapter 4).

Lives: in memory, at rest.

Verb: `matching`.
Rung: algorithm.
Layer: general.

Pair each row with the latest row of another table at or before its time.

## What the name hides

The tolerance: without one, a reading is paired with a value from any time before, however stale.
And that it looks backwards only, so pairing a to b is not pairing b to a.

## In maths

```text
j(i) = argmax_j { t_j : t_j ≤ t_i }
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `left_time` | ({left}) | `{time}` |
| input | `right_time` | ({right}) | `{time}` |
| output | `partner` | ({left}) | `1` |

Settings: `tolerance` = `30min`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `assignment` | `latest_at_or_before` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `13.3*(nl + nr)` | measured, `numpy` notation, in `geobench/costs/first_batch.json` |
| memory | `5.25*(nl + nr)` | measured, `numpy` notation, in `geobench/costs/first_batch.json` |
| accuracy | `0.0` | derived: for each left row it picks the last right row at or before its time, and copies values without computing any |

## Where it is used

- `align_2022_with_2003`, clause `align_two_heatwaves`: wrong answer (asked for least_total_difference; it gives latest_at_or_before).
- `argo_floats_near_crossovers`, clause `floats_within_radius_of_crossovers`: wrong answer (asked for within_radius; it gives latest_at_or_before).
- `attach_wind_to_detections`, clause `attach_wind_steps`: admitted. It is in the plan selection chose.
- `drought_at_each_heatwave_onset`, clause `drought_in_force_at_onset`: admitted. It is in the plan selection chose.
- `find_facilities_near_soundings`, clause `find_facilities_within_radius`: wrong answer (asked for within_radius; it gives latest_at_or_before).
- `find_maintenance_at_detection`, clause `find_maintenance_covering_detections`: wrong answer (asked for overlaps_the_query; it gives latest_at_or_before).
- `find_scenes_over_site`, clause `keep_scenes_over_site`: wrong answer (asked for boxes_overlap; it gives latest_at_or_before).
- `follow_flooded_areas`, clause `link_flooded_areas`: wrong answer (asked for same_label_for_the_same_feature; it gives latest_at_or_before).
- `gauge_hours_for_altimeter_passes`, clause `gauge_hour_at_each_pass`: admitted. A feasible plan uses it, but a faster one was chosen.
- `rank_facilities_by_unreported_methane`, clause `attribute_plumes`: wrong answer (asked for one_partner_or_none; it gives latest_at_or_before).
- `reuse_pipeline_results`, clause `reuse_stored_results`: wrong answer (asked for same_inputs_same_result; it gives latest_at_or_before).
- `track_ocean_eddies`, clause `link_eddies_in_time`: wrong answer (asked for same_label_for_the_same_feature; it gives latest_at_or_before).

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`matchup`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-catalog/src/geocatalog/_src/matchup/engine.py#L126) in `packages/geotoolz-catalog/src/geocatalog/_src/matchup/engine.py`

How the code differs from this entry:
It pairs the items of catalogues by a spatial rule and a temporal one, such as nearest in time within a tolerance, in either direction; it is not restricted to the latest one before.

## Other notations

```numpy
times = np.r_[right_time, left_time]
from_left = np.r_[np.zeros(right_time.size, bool), np.ones(left_time.size, bool)]
order = np.argsort(times, kind='stable')
seen = np.cumsum(~from_left[order]) - 1
partner = np.empty(left_time.size, int)
partner[order[from_left[order]] - right_time.size] = seen[from_left[order]]
```

```tex
j(i) = \mathrm{argmax}_j \{ t_j : t_j \le t_i \}
```

```pandas
pd.merge_asof(left, right, on='time', tolerance=pd.Timedelta('30min'))
```

```sql
SELECT * FROM a ASOF JOIN b ON a.site = b.site AND a.t >= b.t
```
