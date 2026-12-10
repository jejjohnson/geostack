---
label: design-knowledge-base-planning
---

# Knowledge base: from a selected plan to one that runs well

J. Emmanuel Johnson · draft, 9 Dec 2026 · nothing on this page is built

The knowledge base ends at a chain of methods, one per clause.
This page designs the step after it: rewriting that chain into one that reads less, holds less and makes fewer passes, the way a query engine plans a query.
It is a companion to [knowledge_base.md](knowledge_base.md), and it changes nothing there until its proposals are accepted.

## In short

- A selected plan says **which method** answers each clause. It does not say what is read, in what order, or what is held in memory.
- Three rewrites cover most of the gain: **push a selection down** to the read, **fuse** clauses that can share one pass, and run a reduction as a **fold** over chunks.
- The entries already hold half of what the rewrites need. A binding that is `lifted_over` a dim treats every element along it alone, so a selection along that dim can move across it.
- Four things are missing: what a method **reads** along each dim, whether a reduction is a **fold**, how a stored noun is **chunked**, and a cost in **bytes read**.
- The knowledge base would plan and not run. It would hand a plan to pipekit, to xarray or to an engine such as Zax.

## The problem, on real data

The heatwave sentence asks for every heatwave in 40 years of daily maximum temperature on a regional grid (section 5 of [knowledge_base_sentences.md](knowledge_base_sentences.md)).
It is given the regional field as a noun, already cut out.
In practice the field sits in a global archive, and cutting it out is the first thing that happens.

We keep one example to the end of the page.

| | Size |
| --- | --- |
| Archive | 14,610 days on a 1,440 by 721 grid, 15.2 billion values, 60.7 GB as 4-byte floats |
| Chunks | 31 days by 120 by 120 cells, 1.79 MB each, 39,648 of them |
| Region asked for | 100 by 100 cells, 146.1 million values, 0.58 GB |

The sentence needs 0.58 GB of the 60.7 GB.
A chain that runs each clause on the whole archive and cuts the region out of the answer reads 104 times too much.
A chain that cuts first reads only the chunks the region touches: between one and four columns of chunks, depending on where the region falls on the chunk grid.

| Where the region falls | Chunks read | Read | Read over needed |
| --- | --- | --- | --- |
| inside one column of chunks | 472 | 0.84 GB | 1.44 |
| across four columns | 1,888 | 3.37 GB | 5.76 |
| no cut before the read | 39,648 | 60.7 GB | 104 |

Nothing in the knowledge base can tell these three apart.
Every cost is a count of arithmetic operations, and the selection of the region is not a clause at all.

## What Zax does

Zax is the array compute engine of Earthmover, the company behind Icechunk [@earthmover2026zaxsql; @earthmover2026zaxpreview].
What follows is from its two announcements, read on 9 Dec 2026.
No source code is public yet (an open-source embedded version is announced for early 2027), so this is what the engine is said to do and not how.

| What it does | As described | What we take from it |
| --- | --- | --- |
| Records a query as a graph before anything is read | the expression chain is lazy | a selected plan is already such a graph |
| Rewrites the graph | rules that "reorder, rewrite, and fuse operations"; the rules are not listed | the three rewrites of this page |
| Pushes filters down | a `WHERE` becomes a selection in the space of the dims, so only the chunks it covers are read | selection as a clause, and what commutes with it |
| Chooses the chunks | backwards from the chunks of the output, with a preference from each node, such as the chunks on disk | each method states what it reads |
| Chooses the order the chunks are walked in | to keep memory bounded, read little more than needed and run in parallel | read amplification as a cost |
| Has one primitive for reductions | a mean per county is a case of a generic fold over a monoid | a fold as a guarantee of a method |
| Streams | the plan runs as a stream on one node | out of scope: the knowledge base does not run |

Zax plans queries whose steps are selections, element-wise maths, reductions and windows.
Our chains also hold fits and inversions with a solver inside.
A planner can push a read below those, and it cannot fuse through them.

## Three plans, not one

```mermaid
flowchart TD
  S["Sentence<br/>what is asked"] -->|parse| L["Clauses<br/>the logical plan"]
  L -->|select| M["Strategies<br/>the method plan"]
  M -->|rewrite, proposed here| P["Passes<br/>the physical plan"]
  P -->|run, not ours| R["pipekit, xarray or Zax"]
```

The first three exist.
The physical plan is a list of **passes**: each pass reads some chunks once, runs one or more clauses on them, and writes or holds a result.

For the example, the method plan is five strategies, and a good physical plan is four passes:

| Pass | Clauses | Reads | Why it cannot join the next pass |
| --- | --- | --- | --- |
| 0 | select the region (new) | 472 to 1,888 chunks of the archive | it is the read |
| 1 | threshold, mark hot days, keep runs | the whole time axis of one cell at a time | the join needs every cell at once |
| 2 | join into heatwaves | the whole mask of the region, 146 MB | the summary is grouped by what the join writes |
| 3 | summarise each heatwave | the temperatures and the labels, once | it is the answer |

## What the entries already say

**A lifted binding commutes with a selection.**
A binding that is `lifted_over: [cell]` applies its method to each cell alone.
Write $\op{S}_d$ for keeping some elements along a dim $d$, and $f$ for a method lifted over $d$.
Then keeping and computing can swap places:

$$
f(\op{S}_d[x]) = \op{S}_d[f(x)]
$$

In the heatwave sentence the threshold, the comparison and the run length are all lifted over `cell`.
So a selection of cells may move across all three, down to the read.

The join is not lifted: its element is a cell on a day.
A selection of cells does not commute with it, and that is true of the science too, since a heatwave that crosses the edge of the region is cut.
The planner needs no new field to know this.

**The same rule refuses a wrong pushdown.**
Ask for the heatwaves of 2022 only.
The threshold is a quantile over the 40 years of each calendar day, so its binding is grouped along `time` and not lifted over it.
A selection in time may not cross it: the 40 years are read whatever year is asked about, and only the last clauses see less.

**Some methods say where they can be split.**
`guarantees.splittability` lists dims along which a method may be run on pieces (`[tile]`, `[tile, cell]`, `[obs]` in today's entries).
It is stated on twelve strategies and empty on the rest, including every seed.

**A named method lists its steps.**
Integrated mass enhancement is a phrase of four steps with one name.
Fusion is that link read the other way: find the phrase in a plan and substitute the name.

**A strategy says at which scales it lives.**
`in_memory`, `at_rest`, `distributed`.
A pass can hold only clauses whose methods live at the same scale.

## The three rewrites

### 1. Push a selection down

**Rule.** A selection along $d$ moves across a clause whose binding is lifted over $d$, or whose method reads its input point by point along $d$.

**On the example.** The region moves below the three per-cell clauses and becomes the read: 0.84 to 3.37 GB, not 60.7 GB.
This is the whole gain on this example, a factor of 18 to 72.

**What it needs.** Selection as a clause that a sentence over an archive starts with, a noun that says how it is stored, and a cost in bytes read.
`range_pruning`, a seed, is the method: keep the chunks whose stored bounds may hold a match.

### 2. Fuse clauses into one pass

**Rule.** Two clauses in a row share a pass when both are lifted over the same dims, both live at the same scale, and the second reads no more of the first's output than the pass holds.

**On the example.** Threshold, comparison and run length are one pass per cell.
The threshold table and the mask of hot days are never stored for the whole region.

**How much it saves here.** Little: the two intermediates are 15 MB and 146 MB.
On the whole archive the mask alone would be 15 GB, and the saving is the difference between fitting in memory and not.
Fusion is worth its rule only when the intermediate is large next to the memory of the platform.

**What it needs.** What each method reads along each dim (below), so that "no more than the pass holds" can be checked.

### 3. Run a reduction as a fold

A **fold** reduces a collection through a small state: each element is turned into a state, two states are merged, and the merged state is turned into the answer.

$$
\op{fold}(x) = \op{finish}(\oplus_{i=1}^{n} s_i)
$$

where $s_i$ is the state made from element $x_i$, and $\oplus$ merges two states, gives the same result in any grouping, and has a state that changes nothing.
A fold can run chunk by chunk in any order, and its memory is one state and not the data.

| Method | A fold? | State |
| --- | --- | --- |
| mean, sum, largest value | yes | one or two numbers |
| running mean and variance | yes | three numbers; two accumulators merge |
| start, duration and peak of a heatwave | yes | first day, last day, largest value |
| how many cells a heatwave reached | yes, with a state that grows | the set of cells seen |
| exact quantile | no | every value is needed |
| connected components | no, but pieces can be joined | labels at the edges of the pieces, merged with `union_find` |

**On the example.** The summary of each heatwave is a fold, so pass 3 holds one state per heatwave (about 500) and reads the temperatures once.
The threshold is an exact quantile and is not a fold, which is why pass 1 must hold the whole time axis of a cell.
That fixes the order in which the chunks are walked: all the days of one column of chunks, then the next column.

**What it needs.** A guarantee on the method saying it is a fold, with the size of its state.
pipekit already has the operator (`Fold`, an associative fold over chunks).

## What has to be added

| Addition | Where | Example | Which rewrite reads it |
| --- | --- | --- | --- |
| What a method reads along each dim | `strategy.contract.inputs.<name>.reads` | `{time: whole}`, `{cell: point}`, `{time: {window: 3}}` | 1 and 2 |
| Whether a reduction is a fold | `strategy.guarantees.fold` | `{state: "3"}`, as a cost expression | 3 |
| How a noun is stored | `sentence.given.<noun>.stored` | `{chunks: {time: 31, cell: 14400}, bytes_per_value: 4}` | 1 |
| Bytes read | a fourth cost criterion, `read`, chained by adding | `{expr: "C*B", basis: illustrative}` | 1 |
| Selection as a clause | an ordinary clause, verb `select` | "keep the cells of the region" | 1 |
| A rewrite | a new part, `rewrite` | below | all |
| The physical plan | `python -m geokb plan <sentence>` | the table of passes above | none: it is the output |

In the four books: `reads`, `fold` and `stored` are fields of dictionary entries; `select` is a verb, and `rewrite` would be grammar (open question 2); how much faster a fused pass runs would be a claim in the encyclopedia, with the bench as its source.

`reads` has three values per dim, and a method that says nothing is taken to read the whole of every dim.

| Value | Meaning | Pushdown along the dim | Fusion |
| --- | --- | --- | --- |
| `point` | the output at one place needs the input at that place only | yes | always |
| `{window: k}` | it needs k neighbours | yes, with a margin of k | if the pass holds the margin |
| `whole` | it needs everything along the dim | no | only in a pass that holds the dim whole |

A rewrite is an entry like any other, so that it can be read, rendered and tested:

```yaml
- id: join_in_pieces
  layer: general
  part: rewrite
  summary: Label the connected regions of each piece alone, then merge the labels that meet at an edge.
  pattern: [connected_components]
  replacement: [connected_components, union_find]
  # A piece is a set of chunks; the first step is lifted over it.
  lifted_over: [piece]
  condition: {memory: over_the_platform}
  preserves: exact
  hides: >-
    That the merge has to see both sides of every edge, so each piece is read with a margin
    of one element.
```

`preserves` says what the rewrite does to the answer: `exact`, `to_rounding` (a sum taken in another order), or `approximate` with a bound.
A rewrite that changes what a clause asks (its question or its requirement) is not a rewrite.
It is a second reading, and it belongs in the sentence as a parse (the two readings of the tides sentence are that case).

## What the planner would print

For the example, with the region across four columns of chunks:

```text
find_heatwave_events, plan threshold_persist_join_summarise
pass 0  select_region            reads 1,888 of 39,648 chunks, 3.37 GB   (range_pruning)
pass 1  estimate_heat_threshold  per cell, whole time axis                (fused: 3 clauses)
        mark_hot_days
        keep_persistent_heat     holds 146 MB
pass 2  join_into_heatwaves      whole region, 0.73 GB                    (not split: fits)
pass 3  summarise_heatwave       fold, 500 states                         (one read of pass 0)
read 3.37 GB, 5.8 times what is needed; peak memory 0.73 GB
not pushed down: nothing
```

The last line matters as much as the passes.
For "the heatwaves of 2022" it would say that the selection in time stopped at the threshold, and why.

As a sketch in the operators that exist, pass 1 is one operator applied per column of chunks.
Here $x$ is the temperature of the region, $q$ the threshold of each calendar day and cell, $m$ the mask of hot days and $r$ the mask of runs of at least three.

```python
import pipekit_ops as po

# Shapes: T = 14,610 days; G = 366 calendar days; N_Ωx = 10,000 cells of the region

# today* (pipekit)
# q[g, i] = the 0.9 quantile of x[t, i] over the days t of calendar day g
# m[t, i] = x[t, i] > q[g(t), i]
# r[t, i] = m[t, i] and t is in a run of at least 3
# (T, N_Ωx) → (T, N_Ωx)
per_cell = po.Sequential([estimate_threshold, mark_hot_days, keep_runs])

# proposed (planning)
# the same three clauses, applied to one column of chunks at a time
# (T, N_Ωx) → (T, N_Ωx), holding (T, 14,400) at most
heat_spells = plan.run_per_piece(per_cell, region_temperature, along="cell")
```

`estimate_threshold`, `mark_hot_days` and `keep_runs` stand for operators that wrap the three methods; none exists in the stack today.

## Who does what

| Concern | Owner |
| --- | --- |
| Which method answers a clause | the knowledge base, by selection (exists) |
| Which clauses share a pass, what is pushed down, what is a fold | the knowledge base, by rewrite (this page) |
| Chunk sizes, the order chunks are walked in, memory limits, retries | the engine that runs the plan |
| The operators a pass is made of | pipekit and the libraries that own each method |
| Reading and writing the store | xarray, Icechunk, or the engine |

The knowledge base plans from what the entries declare, so it can say **why** a pass is shaped as it is.
An engine plans from the data it sees, so it can say **how large** each piece should be.
The first without the second is a table; the second without the first cannot tell a quantile from a mean.

| A question | Who answers |
| --- | --- |
| May this selection move below that clause? | the knowledge base |
| Is this reduction safe to run chunk by chunk? | the knowledge base |
| How many chunks fit in memory at once? | the engine |
| Which of two feasible plans reads less? | the knowledge base, once `read` is a cost |
| Does the fused pass give the same numbers? | a bench, on a scenario with known truth |

## Limits

- **No cost here is measured.** The sizes of the example are arithmetic on a grid and a chunk shape we chose. Whether fusing three clauses is faster on a real store is a question for a bench.
- **Fusion stops at a solver.** A retrieval, a variational fit or an interpolation with a linear solve inside is one pass by itself.
- **A filtered table keeps its dim's name.** The catalogue sentence already shows it: nothing in the entries says the rows after a clause are fewer. Bytes read cannot be costed down a chain until a selection states what share it keeps.
- **The order of two selections is not covered.** "Month, then site" against "site, then month" needs how selective each is, which depends on the data.
- **`reads` is per method, and some methods depend on a setting.** A run length of three needs a window of three; a quantile over a 31-day window of calendar days needs 15 days on either side.
- **Zax was read from two announcements.** Its rules are not published. When the open-source version is out, this page should be checked against it.

## Open questions

1. Is selection always the first clause of a sentence over an archive, or a property of the given noun ("the region of interest") that the planner turns into a read?
2. Is `rewrite` a seventh part of speech, or a kind of connective? A rewrite relates phrases, as "then" and "for each" do.
3. Does `reads` replace `splittability`? A method that reads `point` along a dim can be split along it, so one may be derived from the other.
4. Should a pass be an entry that can be stored and measured, as a named method is, or only something the planner prints?
5. Which engine is the first target: pipekit's own `Sequential`, `Map` and `Fold`, or an outside one?

## Proposed decisions

| | Decision | Why |
| --- | --- | --- |
| P1 | The knowledge base plans and does not run | it knows why, an engine knows how large; mixing them repeats what Zax, dask and pipekit already do |
| P2 | Commutation with a selection is derived from `lifted_over` and `reads`, and never stored on its own | a stored list of pairs that commute grows as the square of the methods |
| P3 | A rewrite must keep what each clause asks; anything else is a parse | it keeps "fused" from meaning "a different method" |
| P4 | `read`, in bytes, is a fourth cost criterion | at rest it is the cost that decides, and operations do not see it |
| P5 | A fold is a guarantee of a method, with the size of its state | it is what lets a reduction run over chunks, and Zax and pipekit both have the primitive |

## Next steps

1. Add `reads` to the five methods of the heatwave sentence and to the three of the catalogue sentence, and derive what commutes. No tool change is needed to check that the entries can carry it.
2. Add the `read` criterion and `stored` on a given noun; write the region selection as a clause of a new reading of the heatwave sentence, bound to `range_pruning`.
3. Write `python -m geokb plan` for pushdown only, and test it on the three rows of the table at the top of this page.
4. Add `guarantees.fold` and the fusion rule, and extend the plan to passes.
5. Write `join_in_pieces` as the first rewrite entry.
6. Put one fused pass on the bench in geobench against the unfused chain, on a store with the chunks of the example.
