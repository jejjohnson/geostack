---
title: "Why do 121 tiles take 6.4 s, and what gets them to 0.21 s?"
subtitle: "GeoStack · background · one worker → many"
short_title: "Threads, processes, async"
description: "Pictures first, maths folded away. Threads, processes and async are three ways to do more than one thing at a time in Python. Which one helps depends on a single question: is your program waiting, or is it computing? This page answers it for one read, with measured numbers."
label: "bg-parallelism"
date: "2026-11-12"
---

+++ {"part": "abstract"}

Pictures first, maths folded away. Threads, processes and async are three ways to do more than one thing at a time in Python. Which one helps depends on a single question: is your program waiting, or is it computing? This page answers it for one read, with measured numbers.

+++

:::{important} TL;DR: Waiting and computing need different tools
- **Two kinds of work.** Waiting on a network or disk (I/O-bound) leaves the CPU free. Computing (CPU-bound) keeps it busy. A cloud read is mostly waiting.
- **Async** overlaps waits on one thread. It never computes two things at once.
- **Threads** overlap waits too, and also overlap computing when the code runs inside NumPy, zlib or Rust, which release Python's interpreter lock (the GIL).
- **Processes** overlap any computing, including pure Python, and pay for it in start-up time and copying data between them.
- **Two more levels.** Vectorising (NumPy, JAX) speeds up one worker, often by more than any of the above. Distributing (dask, batch jobs) adds machines.
- **The test:** reading 121 tiles drops from 6.38 s to 0.21 s with 64 threads, and stays at 6.40 s if one blocking call hides inside async code.
:::

(bg-parallelism-the-running-example)=
## The running example

:::{admonition} Running example: **Reading all 121 tiles of one Sentinel-2 band**
:class: seealso
The same band as the [storage formats](#bg-storage-formats) page: B12 of one Sentinel-2 L2A tile, a COG cut into 11 × 11 tiles of 512 pixels. There we read four tiles for one site. Here we read the whole band, then 500 scenes. Each tile costs one wait and one computation.

| Quantity | Symbol | Value | Unit | Source |
|---|---|---|---|---|
| Tiles in the band | $N$ | 121 | — | 11 × 11 |
| Fetch one tile (waiting) | $t_f$ | 50 | ms | simulated latency |
| Decode one tile (computing) | $t_d$ | 2.17 | ms | measured: deflate + predictor |
| Compressed tile | — | 262 | kB | measured |
| Cores on the test machine | $N_\text{core}$ | 2 | — | CPython 3.13, GIL on |
| Scenes in the large case | $N_\text{scene}$ | 500 | — | 60 500 tiles |

The 50 ms wait is injected (`time.sleep` / `asyncio.sleep`) so the runs are repeatable; the decode is real. Your numbers will differ with your network and tile size; the ordering will not.
:::

(bg-parallelism-problem)=
## The problem: one thing at a time

(fig-bg-parallelism-1)=
:::::{div}
:class: gs-figure

::::{div}
:class: gs-par-chart gs-par-c3

<span class="gs-par-title">Serial: fetch a tile, decode it, then the next</span>

<span class="gs-par-lab">one worker</span><span class="gs-par-track"><span class="gs-par-w" style="left:0%;width:21.74%"></span><span class="gs-par-c" style="left:21.74%;width:0.95%"></span><span class="gs-par-w" style="left:22.69%;width:21.74%"></span><span class="gs-par-c" style="left:44.43%;width:0.95%"></span><span class="gs-par-w" style="left:45.36%;width:21.74%"></span><span class="gs-par-c" style="left:67.09%;width:0.95%"></span><span class="gs-par-w" style="left:68.04%;width:21.74%"></span><span class="gs-par-c" style="left:89.78%;width:0.95%"></span></span><span class="gs-par-note1">… 117 more</span>

:::{div}
:class: gs-par-axis

{span .gs-par-t0}`$0\ \mathrm{ms}$`{span .gs-par-t1}`$50\ \mathrm{ms}$`{span .gs-par-t2}`$100\ \mathrm{ms}$`{span .gs-par-t3}`$150\ \mathrm{ms}$`{span .gs-par-t4}`$200\ \mathrm{ms}$`
:::
::::

:::{div}
:class: gs-par-legend
<span class="gs-par-key"></span>{span}`waiting on the network (fetch, $50\ \mathrm{ms}$)`<span class="gs-par-key gs-par-key-c"></span>{span}`computing (decode, $2.2\ \mathrm{ms}$)`
:::

:::{div}
:class: gs-figcap
Drawn to scale. Four tiles take 209 ms; all 121 take **6.38 s** (measured). The worker spends almost all of it idle, waiting.
:::
:::::

```python
# Shapes: N = 121 tiles; P = 512 px tile side

# user
def fetch(index: int) -> bytes: ...          # one range request, ~50 ms of waiting
# user
def decode(blob: bytes) -> np.ndarray: ...   # inflate + undo predictor  → (P, P)

# T = N (t_fetch + t_decode)
tiles = [decode(fetch(index)) for index in range(121)]      # → 121 × (P, P)
```

(bg-parallelism-kinds)=
## Two kinds of work

(fig-bg-parallelism-2)=
::::::{div}
:class: gs-figure

:::{div}
:class: gs-par-f2

:::{div}
:class: gs-par-title

One tile, {span .gs-par-m}`$52.2\ \mathrm{ms}$`
:::

::::{div}
:class: gs-par-bar2

:::{div}
:class: gs-par-wait2

waiting: request sent, bytes on their way · {span .gs-par-m}`$50\ \mathrm{ms}$` · {span .gs-par-m}`$96\ \%$`
:::

<span class="gs-par-cpu2"></span>
::::

:::{div}
:class: gs-par-cl

computing: inflate + undo predictor · {span .gs-par-m}`$2.2\ \mathrm{ms}$` · {span .gs-par-m}`$4\ \%$` →
:::

:::{div}
:class: gs-par-note gs-par-note2

I/O-bound: the CPU is free during the wait.

CPU-bound: the CPU is busy the whole time.
:::
:::

:::{div}
:class: gs-figcap
The two kinds of work in one tile. Everything on this page follows from which of the two you are trying to shorten.
:::
::::::

A program is **I/O-bound** when its time goes on waiting for something outside it: a network reply, a disk. It is **CPU-bound** when its time goes on computing. Our read is 96 % waiting, so the first thing to do is stop waiting for one tile before asking for the next.

How much can overlapping the waits buy? (Amdahl's law)

Let $p$ be the fraction of the serial time that can be overlapped, and $W$ how many of those pieces run at once. The speed-up is

$$
S(W) = \frac{1}{(1 - p) + p / W}
$$

Here the waits are the part we overlap, so $p = t_f / (t_f + t_d) = 50 / 52.17 = 0.958$. With every wait overlapped, $W \to \infty$ and

$$
S_{\max} = \frac{1}{1 - p} = 24.0
$$

The floor is the computing that is left, $N t_d = 121 \times 2.17\ \mathrm{ms} = 0.26\ \mathrm{s}$. To go below it, the decodes themselves have to run in parallel.

(bg-parallelism-conc)=
## Concurrency is not parallelism

(fig-bg-parallelism-3)=
:::::{div}
:class: gs-figure

<div class="gs-par-chart gs-par-sec"><span class="gs-par-title">Concurrency: one worker, overlapping waits</span><span class="gs-par-lab gs-par-lm">request 1</span><span class="gs-par-track gs-par-ts"><span class="gs-par-w" style="left:0%;width:50%"></span></span><span class="gs-par-lab gs-par-lm">request 2</span><span class="gs-par-track gs-par-ts"><span class="gs-par-w" style="left:4%;width:50%"></span></span><span class="gs-par-lab gs-par-lm">request 3</span><span class="gs-par-track gs-par-ts"><span class="gs-par-w" style="left:8%;width:50%"></span></span><span class="gs-par-lab gs-par-loop">one worker</span><span class="gs-par-track"><span class="gs-par-lane"></span><span class="gs-par-s" style="left:0%;width:2.18%"></span><span class="gs-par-s" style="left:4%;width:2.18%"></span><span class="gs-par-s" style="left:8%;width:2.18%"></span><span class="gs-par-c" style="left:50%;width:2.18%"></span><span class="gs-par-c" style="left:54%;width:2.18%"></span><span class="gs-par-c" style="left:58%;width:2.18%"></span></span><span class="gs-par-lab"></span><span class="gs-par-track gs-par-tl"><span class="gs-par-sl" style="left:0%">send</span><span class="gs-par-sl" style="left:50%">handle replies</span></span><div class="gs-par-note"><span>One cook, three pots on the stove.</span><span>The waits overlap; the work does not.</span></div></div>
<div class="gs-par-chart gs-par-sec"><span class="gs-par-title">Parallelism: several workers computing at once</span><span class="gs-par-lab">core 1</span><span class="gs-par-track"><span class="gs-par-c" style="left:0%;width:45%"></span></span><span class="gs-par-lab">core 2</span><span class="gs-par-track"><span class="gs-par-c" style="left:0%;width:45%"></span></span><span class="gs-par-gap"></span><span class="gs-par-lab gs-par-loop">one core<span class="gs-par-sub">same work</span></span><span class="gs-par-track"><span class="gs-par-c" style="left:0%;width:90%"></span></span><div class="gs-par-note"><span>Two cooks, two chopping boards.</span><span>The work itself is split.</span></div></div>

:::{div}
:class: gs-figcap
Concurrency shortens waiting. Parallelism shortens computing. Async gives you only the first; processes give you the second; threads give you the first always and the second sometimes.
:::
:::::

**Concurrency** is dealing with several things in the same period. **Parallelism** is doing several things at the same instant. A single core can be concurrent; only several cores can be parallel.

(bg-parallelism-part1)=
## Part 1 · The three mechanisms

(bg-parallelism-async)=
## Async: one thread that never waits idle

(fig-bg-parallelism-4)=
:::::{div}
:class: gs-figure

::::{div}
:class: gs-par-chart gs-par-c2

<span class="gs-par-title">Async: one thread, eight requests in flight</span>

<span class="gs-par-lab gs-par-lm">request 1</span><span class="gs-par-track gs-par-ts"><span class="gs-par-w" style="left:0%;width:21.74%"></span><span class="gs-par-w" style="left:22.69%;width:21.74%"></span><span class="gs-par-w" style="left:45.36%;width:21.74%"></span></span>

<span class="gs-par-lab gs-par-lm"></span><span class="gs-par-track gs-par-ts"><span class="gs-par-w" style="left:0%;width:21.74%"></span><span class="gs-par-w" style="left:23.62%;width:21.74%"></span><span class="gs-par-w" style="left:47.25%;width:21.74%"></span></span>

<span class="gs-par-lab gs-par-lm"></span><span class="gs-par-track gs-par-ts"><span class="gs-par-w" style="left:0%;width:21.74%"></span><span class="gs-par-w" style="left:24.57%;width:21.74%"></span><span class="gs-par-w" style="left:49.13%;width:21.74%"></span></span>

<span class="gs-par-lab gs-par-lm"></span><span class="gs-par-track gs-par-ts"><span class="gs-par-w" style="left:0%;width:21.74%"></span><span class="gs-par-w" style="left:25.51%;width:21.74%"></span><span class="gs-par-w" style="left:51.03%;width:21.74%"></span></span>

<span class="gs-par-lab gs-par-lm"></span><span class="gs-par-track gs-par-ts"><span class="gs-par-w" style="left:0%;width:21.74%"></span><span class="gs-par-w" style="left:26.46%;width:21.74%"></span><span class="gs-par-w" style="left:52.91%;width:21.74%"></span></span>

<span class="gs-par-lab gs-par-lm"></span><span class="gs-par-track gs-par-ts"><span class="gs-par-w" style="left:0%;width:21.74%"></span><span class="gs-par-w" style="left:27.39%;width:21.74%"></span><span class="gs-par-w" style="left:54.8%;width:21.74%"></span></span>

<span class="gs-par-lab gs-par-lm"></span><span class="gs-par-track gs-par-ts"><span class="gs-par-w" style="left:0%;width:21.74%"></span><span class="gs-par-w" style="left:28.34%;width:21.74%"></span><span class="gs-par-w" style="left:56.68%;width:21.74%"></span></span>

<span class="gs-par-lab gs-par-lm">request 8</span><span class="gs-par-track gs-par-ts"><span class="gs-par-w" style="left:0%;width:21.74%"></span><span class="gs-par-w" style="left:29.29%;width:21.74%"></span><span class="gs-par-w" style="left:58.58%;width:21.74%"></span></span>

<span class="gs-par-lab gs-par-loop">event loop<span class="gs-par-sub">one thread</span></span><span class="gs-par-track"><span class="gs-par-lane"></span><span class="gs-par-c" style="left:21.74%;width:0.95%"></span><span class="gs-par-c" style="left:22.69%;width:0.95%"></span><span class="gs-par-c" style="left:23.62%;width:0.95%"></span><span class="gs-par-c" style="left:24.57%;width:0.95%"></span><span class="gs-par-c" style="left:25.51%;width:0.95%"></span><span class="gs-par-c" style="left:26.46%;width:0.95%"></span><span class="gs-par-c" style="left:27.39%;width:0.95%"></span><span class="gs-par-c" style="left:28.34%;width:0.95%"></span><span class="gs-par-c" style="left:51.03%;width:0.95%"></span><span class="gs-par-c" style="left:51.98%;width:0.95%"></span><span class="gs-par-c" style="left:52.91%;width:0.95%"></span><span class="gs-par-c" style="left:53.85%;width:0.95%"></span><span class="gs-par-c" style="left:54.8%;width:0.95%"></span><span class="gs-par-c" style="left:55.75%;width:0.95%"></span><span class="gs-par-c" style="left:56.68%;width:0.95%"></span><span class="gs-par-c" style="left:57.63%;width:0.95%"></span><span class="gs-par-c" style="left:80.32%;width:0.95%"></span><span class="gs-par-c" style="left:81.26%;width:0.95%"></span><span class="gs-par-c" style="left:82.19%;width:0.95%"></span><span class="gs-par-c" style="left:83.14%;width:0.95%"></span><span class="gs-par-c" style="left:84.09%;width:0.95%"></span><span class="gs-par-c" style="left:85.04%;width:0.95%"></span><span class="gs-par-c" style="left:85.97%;width:0.95%"></span><span class="gs-par-c" style="left:86.92%;width:0.95%"></span></span>

:::{div}
:class: gs-par-axis

{span .gs-par-t0}`$0\ \mathrm{ms}$`{span .gs-par-t1}`$50\ \mathrm{ms}$`{span .gs-par-t2}`$100\ \mathrm{ms}$`{span .gs-par-t3}`$150\ \mathrm{ms}$`{span .gs-par-t4}`$200\ \mathrm{ms}$`
:::
::::

:::{div}
:class: gs-par-legend
<span class="gs-par-key"></span>{span}`waiting on the network (fetch, $50\ \mathrm{ms}$)`<span class="gs-par-key gs-par-key-c"></span>{span}`computing (decode, $2.2\ \mathrm{ms}$)`
:::

:::{div}
:class: gs-figcap
Eight waits overlap, but the eight decodes queue on the single thread: while the loop decodes, nothing else runs. That queue is async's floor.
:::
:::::

An **event loop** runs on one thread. Each `await` is a point where a task says "I am waiting; run someone else". The loop keeps a list of what is waiting on what, and resumes each task when its reply arrives. No locks are needed, since only one task runs at a time.

```python
import asyncio

async def read_tile(index: int, limit: asyncio.Semaphore) -> np.ndarray:
    async with limit:                        # at most 16 requests in flight
        blob = await afetch(index)           # the loop runs other tiles meanwhile
    return decode(blob)                      # blocks the loop for ~2 ms

async def read_all() -> list[np.ndarray]:
    limit = asyncio.Semaphore(16)
    return await asyncio.gather(*(read_tile(i, limit) for i in range(121)))

tiles = asyncio.run(read_all())                             # → 121 × (P, P)
```

Measured: **0.67 s** with 16 in flight, **0.38 s** with 64. The remaining time is mostly the 0.26 s of decoding, queued on the one thread. Moving the decode to a thread removes that queue (0.44 s with 16 in flight):

```python
    # hand the computing to a thread so the loop keeps serving requests
    return await asyncio.to_thread(decode, blob)
```

:::{warning} Watch out
One blocking call inside a coroutine stops every task. Replacing `await asyncio.sleep` with `time.sleep` in the example (the same as calling `requests.get` or a slow NumPy routine in a coroutine) gives **6.40 s**: serial speed, with async syntax.
:::

:::{tip} When to use async
Use async when the work is many waits and the library you call is already async.

- **Thousands of small requests**: tile and chunk fetches, STAC searches. A waiting task costs kilobytes; a waiting thread costs a stack.
- **Servers**: a tile server or API handling many clients at once.
- **Async-native readers**: obstore, async-geotiff and Zarr v3 stores expose `async` methods.

*Less suited to computing (it gives none in parallel), and to code that mixes with blocking libraries: every function on the path has to be `async`.*
:::

(bg-parallelism-threads)=
## Threads: several workers, one shared memory

(fig-bg-parallelism-5)=
:::::{div}
:class: gs-figure

::::{div}
:class: gs-par-chart gs-par-c2

<span class="gs-par-title">Threads: four workers, each fetching and decoding</span>

<span class="gs-par-lab">thread 1</span><span class="gs-par-track"><span class="gs-par-w" style="left:0%;width:21.74%"></span><span class="gs-par-c" style="left:21.74%;width:0.95%"></span><span class="gs-par-w" style="left:22.69%;width:21.74%"></span><span class="gs-par-c" style="left:44.43%;width:0.95%"></span><span class="gs-par-w" style="left:45.36%;width:21.74%"></span><span class="gs-par-c" style="left:67.09%;width:0.95%"></span><span class="gs-par-w" style="left:68.04%;width:21.74%"></span><span class="gs-par-c" style="left:89.78%;width:0.95%"></span></span>

<span class="gs-par-lab">thread 2</span><span class="gs-par-track"><span class="gs-par-w" style="left:0%;width:21.74%"></span><span class="gs-par-c" style="left:21.74%;width:0.95%"></span><span class="gs-par-w" style="left:22.69%;width:21.74%"></span><span class="gs-par-c" style="left:44.43%;width:0.95%"></span><span class="gs-par-w" style="left:45.36%;width:21.74%"></span><span class="gs-par-c" style="left:67.09%;width:0.95%"></span><span class="gs-par-w" style="left:68.04%;width:21.74%"></span><span class="gs-par-c" style="left:89.78%;width:0.95%"></span></span>

<span class="gs-par-lab">thread 3</span><span class="gs-par-track"><span class="gs-par-w" style="left:0%;width:21.74%"></span><span class="gs-par-c" style="left:21.74%;width:0.95%"></span><span class="gs-par-w" style="left:22.69%;width:21.74%"></span><span class="gs-par-c" style="left:44.43%;width:0.95%"></span><span class="gs-par-w" style="left:45.36%;width:21.74%"></span><span class="gs-par-c" style="left:67.09%;width:0.95%"></span><span class="gs-par-w" style="left:68.04%;width:21.74%"></span><span class="gs-par-c" style="left:89.78%;width:0.95%"></span></span>

<span class="gs-par-lab">thread 4</span><span class="gs-par-track"><span class="gs-par-w" style="left:0%;width:21.74%"></span><span class="gs-par-c" style="left:21.74%;width:0.95%"></span><span class="gs-par-w" style="left:22.69%;width:21.74%"></span><span class="gs-par-c" style="left:44.43%;width:0.95%"></span><span class="gs-par-w" style="left:45.36%;width:21.74%"></span><span class="gs-par-c" style="left:67.09%;width:0.95%"></span><span class="gs-par-w" style="left:68.04%;width:21.74%"></span><span class="gs-par-c" style="left:89.78%;width:0.95%"></span></span>

:::{div}
:class: gs-par-axis

{span .gs-par-t0}`$0\ \mathrm{ms}$`{span .gs-par-t1}`$50\ \mathrm{ms}$`{span .gs-par-t2}`$100\ \mathrm{ms}$`{span .gs-par-t3}`$150\ \mathrm{ms}$`{span .gs-par-t4}`$200\ \mathrm{ms}$`
:::
::::

:::{div}
:class: gs-par-legend
<span class="gs-par-key"></span>{span}`waiting on the network (fetch, $50\ \mathrm{ms}$)`<span class="gs-par-key gs-par-key-c"></span>{span}`computing (decode, $2.2\ \mathrm{ms}$)`
:::

:::{div}
:class: gs-figcap
Sixteen tiles in the time serial code reads four. The decodes overlap here because zlib and NumPy release the GIL; see the next figure for when they cannot.
:::
:::::

A **thread** is a worker inside your process. Threads share all memory, so passing an array between them costs nothing, and the operating system switches between them whenever one waits. Ordinary blocking code works unchanged.

```python
import concurrent.futures

def read_tile(index: int) -> np.ndarray:
    return decode(fetch(index))              # ordinary blocking code

with concurrent.futures.ThreadPoolExecutor(max_workers=16) as pool:
    tiles = list(pool.map(read_tile, range(121)))           # → 121 × (P, P)
```

Measured: **1.64 s** with 4 threads, **0.44 s** with 16 (14×), **0.21 s** with 64 (30×).

(bg-parallelism-gil)=
### The GIL: why threads sometimes do not compute in parallel

(fig-bg-parallelism-6)=
::::::{div}
:class: gs-figure

::::{div}
:class: gs-par-chart gs-par-sec

<span class="gs-par-title">Pure-Python work: threads take turns holding the GIL</span>

<span class="gs-par-lab">thread 1</span><span class="gs-par-track"><span class="gs-par-lane"></span><span class="gs-par-g" style="left:0%;width:10%"></span><span class="gs-par-g" style="left:20%;width:10%"></span><span class="gs-par-g" style="left:40%;width:10%"></span><span class="gs-par-g" style="left:60%;width:10%"></span><span class="gs-par-g" style="left:80%;width:10%"></span></span>

<span class="gs-par-lab">thread 2</span><span class="gs-par-track"><span class="gs-par-lane"></span><span class="gs-par-g" style="left:10%;width:10%"></span><span class="gs-par-g" style="left:30%;width:10%"></span><span class="gs-par-g" style="left:50%;width:10%"></span><span class="gs-par-g" style="left:70%;width:10%"></span><span class="gs-par-g" style="left:90%;width:10%"></span></span>

:::{div}
:class: gs-par-note

One runs, one waits for the lock.

2 threads: {span .gs-par-m}`$0.35\ \mathrm{s}$` vs {span .gs-par-m}`$0.33\ \mathrm{s}$` serial.
:::
::::

::::{div}
:class: gs-par-chart gs-par-sec

<span class="gs-par-title">Native work: the library releases the GIL</span>

<span class="gs-par-lab">thread 1</span><span class="gs-par-track"><span class="gs-par-g" style="left:0%;width:4%"></span><span class="gs-par-c" style="left:4%;width:42%"></span><span class="gs-par-g" style="left:46%;width:4%"></span></span>

<span class="gs-par-lab">thread 2</span><span class="gs-par-track"><span class="gs-par-g" style="left:0%;width:4%"></span><span class="gs-par-c" style="left:4%;width:42%"></span><span class="gs-par-g" style="left:46%;width:4%"></span></span>

:::{div}
:class: gs-par-note

Both compute at once inside zlib / NumPy.

2 threads: {span .gs-par-m}`$0.14\ \mathrm{s}$` vs {span .gs-par-m}`$0.25\ \mathrm{s}$` serial.
:::
::::

:::{div}
:class: gs-figcap
Purple: holding the GIL (the interpreter lock). Top: pure Python, so two threads are slower than one. Bottom: decode-only work in zlib and NumPy, which drop the lock while they compute, so two threads give 2×. Measured on this page's 2-core machine, 121 tiles.
:::
::::::

CPython has a **global interpreter lock** (GIL): only one thread at a time may run Python bytecode. A thread gives it up when it waits on I/O, which is why threads work for fetching. Native libraries also give it up while they compute, which is why NumPy, zlib, zarr codecs and Rust extensions do run in parallel on threads. Pure-Python loops do not.

| Decode-only, 121 tiles (measured) | Serial | 2 threads | 2 processes |
|---|---|---|---|
| Pure-Python loop (holds the GIL) | 0.33 s | 0.35 s | 0.19 s |
| zlib + NumPy (release the GIL) | 0.25 s | 0.14 s | 0.17 s |

Python 3.13 added an optional **free-threaded** build without the GIL, and 3.14 made it officially supported. On it, pure-Python threads do run in parallel, provided every compiled dependency supports it. The numbers on this page are from the standard build.

:::{tip} When to use threads
Use threads when the work is waiting, or computing inside native code, and the code is ordinary blocking Python.

- **Fetching files or tiles** with a blocking client (rasterio, requests, fsspec).
- **Array work in NumPy, SciPy or numcodecs**: dask's default scheduler for arrays is a thread pool for this reason.
- **Anything where the data is large**: threads share it without copying.

*Less suited to pure-Python computing (the GIL), and to code that changes shared state: two threads writing the same object need a lock. Also watch for oversubscription: 8 dask threads each calling a BLAS routine that starts 8 threads of its own is 64 threads on 8 cores.*
:::

(bg-parallelism-processes)=
## Processes: separate interpreters

(fig-bg-parallelism-7)=
:::::{div}
:class: gs-figure

<div class="gs-par-proc">
<span class="gs-par-title">Processes: separate interpreters, separate memory</span>
<div class="gs-par-pbox gs-par-parent"><span class="gs-par-b">parent process</span><span class="gs-par-sub">task list</span><span class="gs-par-sub">results</span></div>
<div class="gs-par-link"><span class="gs-par-ll gs-par-lr">task, pickled</span><span class="gs-par-ar gs-par-ar-r"></span><span class="gs-par-ar gs-par-ar-l"></span><span class="gs-par-ll gs-par-lo">result, pickled</span></div>
<div class="gs-par-pbox gs-par-worker"><span class="gs-par-b">worker process 1</span><span class="gs-par-sub">own interpreter, own GIL</span><span class="gs-par-sub">own copy of the data</span></div>
<div class="gs-par-link"><span class="gs-par-ll gs-par-lr">task, pickled</span><span class="gs-par-ar gs-par-ar-r"></span><span class="gs-par-ar gs-par-ar-l"></span><span class="gs-par-ll gs-par-lo">result, pickled</span></div>
<div class="gs-par-pbox gs-par-worker"><span class="gs-par-b">worker process 2</span><span class="gs-par-sub">own interpreter, own GIL</span><span class="gs-par-sub">own copy of the data</span></div>
</div>

:::{div}
:class: gs-figcap
Nothing is shared, so nothing needs a lock, and every argument and result is copied. Measured here: 24 ms to start two workers, 0.08 ms to pickle one 512 × 512 tile each way.
:::
:::::

A **process** is a separate running Python with its own memory and its own GIL. Several processes compute in parallel whatever the code is. The price is that they share nothing: every task and result is serialised (pickled), sent, and rebuilt.

```python
import concurrent.futures

# read_tile must be importable (top level of a module), and its
# arguments and results must pickle
if __name__ == "__main__":
    with concurrent.futures.ProcessPoolExecutor(max_workers=2) as pool:
        tiles = list(pool.map(read_tile, range(121), chunksize=8))
```

Measured on the full read: **3.24 s** with 2 processes, **0.56 s** with 16. For a job that is 96 % waiting, processes are just expensive threads. They pay off in the pure-Python row of the table above, where threads made things slower.

:::{tip} When to use processes
Use processes when the slow part is computing in Python itself, or in a library that is not thread-safe.

- **Pure-Python per-item work**: parsing, custom loops, per-file logic.
- **Libraries with global state** that cannot be shared between threads: some HDF5 and GDAL builds.
- **Isolation**: a crash or memory leak in one worker does not take down the rest.

*Less suited to large arrays passed back and forth (each crossing is a copy), to short tasks (start-up is tens of milliseconds, and far more once the worker imports NumPy or JAX), and to notebooks, where functions defined in a cell may not pickle. Prefer the `spawn` start method with threads or JAX in the parent.*
:::

(bg-parallelism-part2)=
## Part 2 · Below and above

(bg-parallelism-vectorise)=
## Below: make one worker faster

(fig-bg-parallelism-8)=
:::::{div}
:class: gs-figure

::::{div}
:class: gs-par-bars gs-par-above

:::{div}
:class: gs-par-title

Scale one tile to reflectance: {span .gs-par-m}`$(\mathrm{DN} - 1000) / 10\ 000$`
:::

::::{div}
:class: gs-par-brow

<span class="gs-par-lab">Python loop, 262 144 steps</span>

:::{div}
:class: gs-par-bt

<span class="gs-par-bar gs-par-slow" style="width:100%"></span>{span .gs-par-val}`$12.0\ \mathrm{ms}$`
:::
::::

::::{div}
:class: gs-par-brow

<span class="gs-par-lab">One NumPy expression</span>

:::{div}
:class: gs-par-bt

<span class="gs-par-bar gs-par-fast" style="width:2.17%"></span>{span .gs-par-val}`$0.26\ \mathrm{ms}$`
:::
::::
::::

:::{div}
:class: gs-figcap
46× on one core, with no threads, processes or event loop. Do this first.
:::
:::::

```python
# ρ = (DN − 1000) / 10 000

# Today: one Python step per pixel
reflectance = [[(dn - 1000) / 10000 for dn in row] for row in tile.tolist()]
# After: one array expression
reflectance = (tile.astype(np.float32) - 1000) / 10000      # (P, P) → (P, P)
```

**Vectorising** replaces a Python loop with one call that loops in compiled code, often using the CPU's SIMD instructions (several numbers per instruction). `jax.vmap` and `jax.jit` do the same for whole functions, and a GPU does it across thousands of cores. None of this is a thread, a process or an event loop in your code, and it usually comes first.

(bg-parallelism-distributed)=
## Above: more machines

(fig-bg-parallelism-9)=
:::::{div}
:class: gs-figure

<div class="gs-par-dist">
<span class="gs-par-title">Distributed: a scheduler hands tasks to machines</span>
<div class="gs-par-sched"><span class="gs-par-b">scheduler · task graph</span></div>
<div class="gs-par-fan"><div class="gs-par-mach"><span class="gs-par-b">machine 1</span><span class="gs-par-sub">64 threads</span></div><div class="gs-par-mach"><span class="gs-par-b">machine 2</span><span class="gs-par-sub">64 threads</span></div><div class="gs-par-mach"><span class="gs-par-b">machine 3</span><span class="gs-par-sub">64 threads</span></div><div class="gs-par-mach"><span class="gs-par-b">machine 4</span><span class="gs-par-sub">64 threads</span></div></div>
<span class="gs-par-foot">Same ideas as processes, plus a network between them and a scheduler above them.</span>
</div>

:::{div}
:class: gs-figcap
500 scenes is 60 500 tiles. Extrapolated from the one-scene measurements (not measured): serial about 53 min, one machine with 64 threads about 1.8 min, four such machines about 27 s.
:::
:::::

A **distributed** system is processes on several machines with a scheduler that hands out tasks and tracks results. dask does this with a task graph; a batch service does it with one job per scene. The costs of processes return, larger: data crosses a network, so workers should read from object storage themselves and send back small results.

:::{tip} When to go below or above
- **Vectorise** whenever a loop body is arithmetic on array elements.
- **Distribute** when one machine's cores, memory or network link is the limit, and the work splits into independent pieces (per scene, per tile, per chunk).

*Distribution adds failure modes a single machine does not have (lost workers, partial results), so each task should be safe to run twice.*
:::

(bg-parallelism-choose)=
## Choosing

(fig-bg-parallelism-10)=
:::::{div}
:class: gs-figure

<div class="gs-par-dec">
<div class="gs-par-q">Can it be one array operation?</div><div class="gs-par-yes">yes</div><div class="gs-par-a"><span class="gs-par-b">Vectorise: NumPy, JAX</span><span class="gs-par-sub">before anything else</span></div>
<div class="gs-par-no">no</div>
<div class="gs-par-q">Is the slow part waiting (network, disk)?</div><div class="gs-par-yes">yes</div><div class="gs-par-a"><span class="gs-par-b">Threads</span><span class="gs-par-sub">or async, if the library is async</span></div>
<div class="gs-par-no">no</div>
<div class="gs-par-q">Does the computing run in native code?</div><div class="gs-par-yes">yes</div><div class="gs-par-a"><span class="gs-par-b">Threads</span><span class="gs-par-sub">NumPy, zlib, Rust release the GIL</span></div>
<div class="gs-par-no">no</div>
<div class="gs-par-q">Is it pure-Python computing?</div><div class="gs-par-yes">yes</div><div class="gs-par-a"><span class="gs-par-b">Processes</span><span class="gs-par-sub">or free-threaded Python</span></div>
<div class="gs-par-no">no</div>
<div class="gs-par-q">Too big for one machine?</div><div class="gs-par-yes">yes</div><div class="gs-par-a"><span class="gs-par-b">Distributed: dask, batch jobs</span><span class="gs-par-sub">the same choices, per machine</span></div>
</div>

:::{div}
:class: gs-figcap
Ask in this order. The answers stack: a dask cluster runs threads on each machine, and each thread calls vectorised code.
:::
:::::

|  | Async | Threads | Processes |
|---|---|---|---|
| Overlaps waiting | yes | yes | yes, at a high cost |
| Overlaps native computing | no | yes | yes |
| Overlaps pure-Python computing | no | no (GIL build) | yes |
| Memory | shared | shared | separate; data is copied |
| Cost per worker | kilobytes | a stack (about a megabyte reserved) | an interpreter; 24 ms to start two here |
| Your code must be | `async` all the way down | thread-safe where state is shared | picklable and importable |
| How it goes wrong | one blocking call stalls everything | races on shared state; oversubscription | pickling errors; memory multiplied by workers |
| Limit it with | `asyncio.Semaphore` | `max_workers` | `max_workers`, `chunksize` |

Whichever you pick, bound it. 60 500 unbounded requests will be throttled by the object store, and 60 500 queued results can exhaust memory. A limit on work in flight (a semaphore, a worker count, a submission window) is part of the design.

(bg-parallelism-numbers)=
## The numbers, mechanism by mechanism

(fig-bg-parallelism-11)=
:::::{div}
:class: gs-figure

::::{div}
:class: gs-par-bars

::::{div}
:class: gs-par-brow

<span class="gs-par-lab">Serial</span>

:::{div}
:class: gs-par-bt

<span class="gs-par-bar gs-par-slow" style="width:99.69%"></span>{span .gs-par-val}`$6.38\ \mathrm{s}$`
:::
::::

::::{div}
:class: gs-par-brow

<span class="gs-par-lab">Async, blocking call inside (the trap)</span>

:::{div}
:class: gs-par-bt

<span class="gs-par-bar gs-par-slow" style="width:100%"></span>{span .gs-par-val}`$6.40\ \mathrm{s}$`
:::
::::

::::{div}
:class: gs-par-brow

<span class="gs-par-lab">2 processes</span>

:::{div}
:class: gs-par-bt

<span class="gs-par-bar gs-par-fast" style="width:50.62%"></span>{span .gs-par-val}`$3.24\ \mathrm{s}$`
:::
::::

::::{div}
:class: gs-par-brow

<span class="gs-par-lab">4 threads</span>

:::{div}
:class: gs-par-bt

<span class="gs-par-bar gs-par-fast" style="width:25.62%"></span>{span .gs-par-val}`$1.64\ \mathrm{s}$`
:::
::::

::::{div}
:class: gs-par-brow

<span class="gs-par-lab">Async, 16 in flight</span>

:::{div}
:class: gs-par-bt

<span class="gs-par-bar gs-par-fast" style="width:10.47%"></span>{span .gs-par-val}`$0.67\ \mathrm{s}$`
:::
::::

::::{div}
:class: gs-par-brow

<span class="gs-par-lab">16 processes</span>

:::{div}
:class: gs-par-bt

<span class="gs-par-bar gs-par-fast" style="width:8.75%"></span>{span .gs-par-val}`$0.56\ \mathrm{s}$`
:::
::::

::::{div}
:class: gs-par-brow

<span class="gs-par-lab">16 threads</span>

:::{div}
:class: gs-par-bt

<span class="gs-par-bar gs-par-fast" style="width:6.87%"></span>{span .gs-par-val}`$0.44\ \mathrm{s}$`
:::
::::

::::{div}
:class: gs-par-brow

<span class="gs-par-lab">Async, 16 in flight, decode in threads</span>

:::{div}
:class: gs-par-bt

<span class="gs-par-bar gs-par-fast" style="width:6.87%"></span>{span .gs-par-val}`$0.44\ \mathrm{s}$`
:::
::::

::::{div}
:class: gs-par-brow

<span class="gs-par-lab">Async, 64 in flight</span>

:::{div}
:class: gs-par-bt

<span class="gs-par-bar gs-par-fast" style="width:5.94%"></span>{span .gs-par-val}`$0.38\ \mathrm{s}$`
:::
::::

::::{div}
:class: gs-par-brow

<span class="gs-par-lab">64 threads</span>

:::{div}
:class: gs-par-bt

<span class="gs-par-bar gs-par-fast" style="width:3.28%"></span>{span .gs-par-val}`$0.21\ \mathrm{s}$`
:::
::::
::::

:::{div}
:class: gs-figcap
Measured: 121 tiles, 50 ms simulated latency per fetch, real deflate decode, CPython 3.13 with the GIL, 2 cores, best of three runs.
:::
:::::

The wall-clock model behind each bar

With $N$ tiles, fetch time $t_f$, decode time $t_d$, $W$ workers and $N_\text{core}$ cores:

| Mechanism | Model | Predicted | Measured |
|---|---|---|---|
| Serial | $N (t_f + t_d)$ | 6.31 s | 6.38 s |
| 16 threads | $\lceil N / W \rceil (t_f + t_d)$ | 0.42 s | 0.44 s |
| 64 threads | $\max(\lceil N / W \rceil (t_f + t_d),\ N t_d / N_\text{core})$ | 0.13 s | 0.21 s |
| Async, 64 in flight | $\lceil N / W \rceil t_f + N t_d$ | 0.36 s | 0.38 s |
| 2 processes | $N (t_f + t_d) / W$ + start-up | 3.18 s | 3.24 s |

The 64-thread row shows the switch from I/O-bound to CPU-bound: once the waits overlap enough, the decodes on two cores set the pace, and pool overhead accounts for the rest of the gap to the measurement. The async model is an upper bound, since waits continue while the loop decodes.

(bg-parallelism-stack)=
## In your stack

Checked at geotoolz `640670c`, pipekit `9e86a56` and zarr 3.4.2. The stack already uses all three mechanisms; the table says where.

| Where | Mechanism | What it does |
|---|---|---|
| geocloud `CogSource`, `cog_reader` | async | COG reads through async-geotiff on a pooled obstore client (both Rust); the read functions are `async def` |
| geocloud `aio._run_coroutine_safely` | async → sync bridge | runs a coroutine from blocking code; if a loop is already running (Jupyter), it runs it on a worker thread with its own loop |
| geocloud `files` (copy) | threads | `ThreadPoolExecutor`, `max_concurrency=8` |
| geocatalog `formats/raster.py` | threads | `ThreadPoolExecutor(n_workers)` for building catalogs and loading rasters |
| geocatalog `storage/streaming.py` | processes | `ProcessPoolExecutor` with `spawn` and a bounded submission window |
| geopatcher `runners` | threads or processes | `backend="thread" \| "process"`, with `max_in_flight`; also exports to dask delayed and bag |
| pipekit `Map` | threads or processes | `Map(op, executor="thread", n_workers=…)`, bounded by `max_in_flight` |
| zarr v3 | async + threads | the blocking API drives an event loop on a background thread (`zarr_io`); `async.concurrency` defaults to 10; codecs decode via `asyncio.to_thread` |
| dask (from its docs) | threads, processes or distributed | threads by default for arrays, processes for bags, a cluster with `distributed` |
| JAX | vectorising | `vmap` and `jit` compile the loop away; on a GPU the parallelism is in the device |

(bg-parallelism-trap)=
### Calling async code from blocking code

The place the mechanisms meet is also where notebooks break. `asyncio.run` starts a loop, and a thread can run only one:

```python
# In a script: fine
tiles = asyncio.run(read_all())

# In a notebook cell, a FastAPI handler or a pytest-asyncio test:
#   RuntimeError: asyncio.run() cannot be called from a running event loop
# In a notebook, await directly instead:
tiles = await read_all()
```

Libraries that offer a blocking API over async internals solve this once, with a loop on a background thread. zarr does it with its `zarr_io` thread, and geocloud with `_run_coroutine_safely`. That pattern is why `xr.open_zarr` works in a notebook without an `await` in sight.

(bg-parallelism-where-this-goes-next)=
## Where this goes next

| Idea here | Shows up in the design docs as |
|---|---|
| Overlapping range requests | how a window read fetches its tiles ([storage formats](#bg-storage-formats)) and how virtual chunks are read through Icechunk |
| A bound on work in flight | ingest of many scenes into one repository ([Level 2 collections](../design/l2_collections.md), B and E) |
| Processes share nothing | why concurrent writers need transactions rather than a shared file (Level 2 collections, B) |
| Tasks safe to run twice | upserts in the [product catalog](../design/product_catalog.md) (F, L) |

:::{admonition} Sources and status
:class: dropdown
Sources: the Python documentation for [asyncio](https://docs.python.org/3/library/asyncio.html), [concurrent.futures](https://docs.python.org/3/library/concurrent.futures.html) and [free threading](https://docs.python.org/3/howto/free-threading-python.html); [PEP 703](https://peps.python.org/pep-0703/); the [dask scheduling](https://docs.dask.org/en/stable/scheduling.html) guide; the [zarr-python](https://zarr.readthedocs.io/) 3.4.2 source; geotoolz at `640670c` and pipekit at `9e86a56`. Timings: 121 tiles, 50 ms injected latency, real deflate decode, CPython 3.13 (GIL), 2 cores, best of three, from `notebooks/background/parallelism.py` with the settings in `configs/background/parallelism.yaml` (recorded output: `docs/images/background_parallelism/results.json`); the 500-scene figures are extrapolated, not measured.
:::
