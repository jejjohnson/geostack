# r_tree_search

Taught in: databases (chapter 12).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory, at rest.

Verb: `matching`.
Rung: algorithm.
Layer: general.

Find the stored shapes whose bounding boxes meet a query box, by descending a tree of nested boxes.

## What the name hides

That it returns candidates by box, and the exact test on the shapes comes after; a long diagonal shape has a box that matches nearly everything.
Boxes in longitude and latitude break at the antimeridian and at the poles.

## In maths

```text
{ i : box_i ∩ box_q ≠ ∅ }
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `boxes` | ({stored}, bound) | `{length}` |
| output | `candidates` | ({hit}) | `1` |

## What it can answer

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `element_set` | `boxes_overlap` | none |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `20*n + 40*m` | illustrative |
| memory | `3*n` | illustrative |
| accuracy | `0.0` | illustrative |

## Other notations

```tex
['\\{ i : \\text{box}_i \\cap \\text{box}_q \\ne \\emptyset \\}']
```

```shapely
candidates = shapely.STRtree(geometries).query(box)
```

```sql
SELECT id FROM shapes WHERE geom && ST_MakeEnvelope(:xmin, :ymin, :xmax, :ymax, 4326)
```
