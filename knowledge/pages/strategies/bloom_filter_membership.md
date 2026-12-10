# bloom_filter_membership

Taught in: data structures (chapter 12).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `filtering`.
Rung: algorithm.
Layer: general.

Test whether a value may be in a set, using a few bits per stored value: it can say yes wrongly, and never no wrongly.

## What the name hides

The rate of wrong yeses, fixed by the bits per value and worse once the set grows past the size it was planned for.
That nothing can be removed.
And that it answers membership only: the value is not stored.

## In maths

```text
p ≈ (1 − e^(−k n / m))^k, for n values, m bits and k hashes
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `queries` | ({query}) | `1` |
| output | `maybe_present` | ({query}) | `1` |

Settings: `bits_per_value` = `10`, `hashes` = `7`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `boolean` | `no_false_negatives` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `7*m` | illustrative |
| memory | `2*n` | illustrative |
| accuracy | `0.01` | illustrative |

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: bloom.

## Other notations

```tex
p \approx (1 - e^{-k n / m})^k
```

```python
maybe_present = all(bits[h(value) % size] for h in hashes)
```

## Sources

- Bloom (1970), Commun. ACM 13, 422–426
