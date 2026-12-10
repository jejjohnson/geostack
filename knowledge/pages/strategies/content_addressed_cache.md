# content_addressed_cache

Also called: memoisation.

Taught in: orchestration (chapter 13).

A seed: a course teaches it, and no sentence uses it yet.

Lives: at rest.

Verb: `matching`.
Rung: primitive.
Layer: general.

Skip a computation when its result for the same inputs is already stored, by looking it up under a hash of those inputs.

## What the name hides

What goes into the hash.
Leave out the code version, a setting or a random seed, and a stale result comes back as if fresh, with no error.
Put a timestamp in, and nothing is ever reused.

## In maths

```text
result = store[h(inputs, code, settings)] when present; otherwise compute it and store it
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `request` | ({query}) | `1` |
| output | `stored_result` | ({query}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `assignment` | `same_inputs_same_result` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `100*m` | illustrative |
| memory | `m` | illustrative |
| accuracy | `0.0` | illustrative |

## In GeoStack

**jejjohnson/pipekit** (Core), read.
- [`Cache`](https://github.com/jejjohnson/pipekit/blob/b2f3043b25388484aac58bde956f8eb982ccdf2d/packages/pipekit-ops/src/pipekit_ops/operators/_cache.py#L47) in `packages/pipekit-ops/src/pipekit_ops/operators/_cache.py`
- [`pipeline_hash`](https://github.com/jejjohnson/pipekit/blob/b2f3043b25388484aac58bde956f8eb982ccdf2d/packages/pipekit-ops/src/pipekit_ops/saving/_hashing.py#L95) in `packages/pipekit-ops/src/pipekit_ops/saving/_hashing.py`

## Other notations

```tex
k = H(\text{inputs}, \text{code}, \text{settings})
r = \op{store}[k] \text{ if } k \in \op{store}, \text{ else } \op{compute}()
```

```python
key = hashlib.sha256(repr((inputs, code_version, settings)).encode()).hexdigest()
```
