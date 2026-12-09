# containment_join

Also called: point in polygon, spatial join.

Taught in: databases (chapter 12), algorithms (chapter 8).

Verb: `matching`.
Rung: primitive.
Layer: general.

Pair each point with the outline it falls inside, or with none.

## In maths

```text
j(i) = the j with a_i ∈ B_j, or none
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `left` | ({left}, coord) | `{length}` |
| input | `right` | ({right}) | `{length}` |
| output | `partner` | ({left}) | `1` |

## What it can answer

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `assignment` | `one_partner_or_none` | `footprints_available` = True |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `50*nl` | illustrative |
| memory | `2*nr` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `find_scenes_over_site`, clause `keep_scenes_over_site`: wrong answer (asked for boxes_overlap; it gives one_partner_or_none).
- `rank_facilities_by_unreported_methane`, clause `attribute_plumes`: wrong answer (needs footprints_available = True; declared False).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes of the stack (docs/api/capabilities*.md) for "attribut", "match", "join", "contains" and "within". georeader reads the raster inside a polygon (read_from_polygon); nothing pairs points with the outlines that hold them.

## Other notations

```sql
SELECT a.id, b.id FROM a LEFT JOIN b ON ST_Contains(b.geom, a.geom)
```
