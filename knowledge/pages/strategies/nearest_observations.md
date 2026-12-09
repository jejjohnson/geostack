# nearest_observations

Taught in: algorithms (chapter 5).

Verb: `select`, a kind of `filtering`.
Rung: primitive.
Layer: general.

The m points of a set that lie closest to a given location.

## What the name hides

Which distance is used.
On longitude and latitude a distance in degrees is not a distance on the Earth, and away from the equator the nearest points in degrees are not the nearest in kilometres.

## In maths

```text
X' = the m points x_j of X with the smallest ‖x_j − g‖
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `locations` | (obs, coord) | `{length}` |
| input | `target` | (coord) | `{length}` |
| output | `indices` | (neighbour) | `1` |

## What it can answer

Nothing on its own: it is a step inside other methods.

## Where it is used

A step of [`local_optimal_interpolation`](local_optimal_interpolation.md), [`nearest_neighbour_match`](nearest_neighbour_match.md), [`upwind_weighted_match`](upwind_weighted_match.md).

## In GeoStack

**jejjohnson/kernellib** (GeoML), read.
- [`nearest_neighbors`](https://github.com/jejjohnson/kernellib/blob/738e6f34b60c9aeff260b1b9c195c10cf1507193/src/kernellib/_graph/_neighbors.py#L62) in `src/kernellib/_graph/_neighbors.py`

How the code differs from this entry:
The code finds the neighbours of every point of a set among the same set, to build a graph.
The entry asks for the neighbours of another location, a grid cell, among the observations. geoops also builds a KDTree over pixel centres for co-registration.

## Other notations

```tex
X^{\prime} = \op{argmin}_{S \subset X, \vert S \vert = m} \sum_{\vect{x}_j \in S} \Vert \vect{x}_j - \vect{g} \Vert
```

```scipy
KDTree(locations).query(target, k=m)[1]
```
