# heap_select

Also called: priority queue.

Taught in: data structures (chapter 14).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `ordering`.
Rung: primitive.
Layer: general.

Keep a collection so that its smallest element can always be taken next, while new elements keep arriving.

## What the name hides

That only the smallest is cheap to reach: the rest are in no order.
And that elements of equal priority come out in no promised order unless a counter is added to the key.

## In maths

```text
pop returns min_i k_i; push and pop each move one element along one path of the tree
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `priority` | ({element}) | `{value}` |
| output | `next` | scalar | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `ordered_list` | `smallest_next` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: heap, priority queue.
Heapq is called inline in geoops' labels.

## Other notations

```tex
\op{pop}() = \min_i k_i
\text{cost of a push or a pop} = O(\log n)
```

```python
priority, item = heapq.heappop(heap)  # after heapq.heappush(heap, (priority, item))
```
