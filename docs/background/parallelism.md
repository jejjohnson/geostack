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
| Cores on the test machine | $n$ | 2 | — | CPython 3.13, GIL on |
| Scenes in the large case | $S$ | 500 | — | 60 500 tiles |

The 50 ms wait is injected (`time.sleep` / `asyncio.sleep`) so the runs are repeatable; the decode is real. Your numbers will differ with your network and tile size; the ordering will not.
:::

(bg-parallelism-problem)=
## The problem: one thing at a time

:::{figure} ../images/background/parallelism/fig01.svg
:label: fig-bg-parallelism-1
:alt: One worker fetches and decodes tiles one after another; four tiles take 209 ms.

Drawn to scale. Four tiles take 209 ms; all 121 take **6.38 s** (measured). The worker spends almost all of it idle, waiting.
:::

waiting on the network (fetch, 50 ms)computing (decode, 2.2 ms)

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

:::{figure} ../images/background/parallelism/fig02.svg
:label: fig-bg-parallelism-2
:alt: One tile's 52.2 ms is 50 ms of waiting and 2.2 ms of computing.

The two kinds of work in one tile. Everything on this page follows from which of the two you are trying to shorten.
:::

A program is **I/O-bound** when its time goes on waiting for something outside it: a network reply, a disk. It is **CPU-bound** when its time goes on computing. Our read is 96 % waiting, so the first thing to do is stop waiting for one tile before asking for the next.

How much can overlapping the waits buy? (Amdahl's law)

Let $p$ be the fraction of the serial time that can be overlapped, and $k$ how many of those pieces run at once. The speed-up is

$$
S(k) = \frac{1}{(1 - p) + p / k}
$$

Here the waits are the part we overlap, so $p = t_f / (t_f + t_d) = 50 / 52.17 = 0.958$. With every wait overlapped, $k \to \infty$ and

$$
S_{\max} = \frac{1}{1 - p} = 24.0
$$

The floor is the computing that is left, $N t_d = 121 \times 2.17\ \mathrm{ms} = 0.26\ \mathrm{s}$. To go below it, the decodes themselves have to run in parallel.

(bg-parallelism-conc)=
## Concurrency is not parallelism

:::{figure} ../images/background/parallelism/fig03.svg
:label: fig-bg-parallelism-3
:alt: Concurrency overlaps waits on one worker; parallelism splits computation across cores.

Concurrency shortens waiting. Parallelism shortens computing. Async gives you only the first; processes give you the second; threads give you the first always and the second sometimes.
:::

**Concurrency** is dealing with several things in the same period. **Parallelism** is doing several things at the same instant. A single core can be concurrent; only several cores can be parallel.

(bg-parallelism-part1)=
## Part 1 · The three mechanisms

(bg-parallelism-async)=
## Async: one thread that never waits idle

:::{figure} ../images/background/parallelism/fig04.svg
:label: fig-bg-parallelism-4
:alt: Eight requests wait at the same time on one thread; the event loop decodes each tile in turn when its bytes arrive.

Eight waits overlap, but the eight decodes queue on the single thread: while the loop decodes, nothing else runs. That queue is async's floor.
:::

waiting on the network (fetch, 50 ms)computing (decode, 2.2 ms)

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

:::{figure} ../images/background/parallelism/fig05.svg
:label: fig-bg-parallelism-5
:alt: Four threads each fetch and decode tiles; sixteen tiles finish in 209 ms.

Sixteen tiles in the time serial code reads four. The decodes overlap here because zlib and NumPy release the GIL; see the next figure for when they cannot.
:::

waiting on the network (fetch, 50 ms)computing (decode, 2.2 ms)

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

:::{figure} ../images/background/parallelism/fig06.svg
:label: fig-bg-parallelism-6
:alt: With pure-Python code two threads alternate holding the interpreter lock; with native code both run at once after releasing it.

Purple: holding the GIL (the interpreter lock). Top: pure Python, so two threads are slower than one. Bottom: decode-only work in zlib and NumPy, which drop the lock while they compute, so two threads give 2×. Measured on this page's 2-core machine, 121 tiles.
:::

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

:::{figure} ../images/background/parallelism/fig07.svg
:label: fig-bg-parallelism-7
:alt: A parent process sends pickled tasks to two worker processes, each with its own interpreter, lock and memory, and gets pickled results back.

Nothing is shared, so nothing needs a lock, and every argument and result is copied. Measured here: 24 ms to start two workers, 0.08 ms to pickle one 512 × 512 tile each way.
:::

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

:::{figure} ../images/background/parallelism/fig08.svg
:label: fig-bg-parallelism-8
:alt: A Python loop over one tile takes 15 ms; the same arithmetic as one NumPy expression takes 0.32 ms.

46× on one core, with no threads, processes or event loop. Do this first.
:::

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

:::{figure} ../images/background/parallelism/fig09.svg
:label: fig-bg-parallelism-9
:alt: A scheduler holding a task graph sends work to four machines, each running 64 threads.

500 scenes is 60 500 tiles. Extrapolated from the one-scene measurements (not measured): serial about 53 min, one machine with 64 threads about 1.8 min, four such machines about 27 s.
:::

A **distributed** system is processes on several machines with a scheduler that hands out tasks and tracks results. dask does this with a task graph; a batch service does it with one job per scene. The costs of processes return, larger: data crosses a network, so workers should read from object storage themselves and send back small results.

:::{tip} When to go below or above
- **Vectorise** whenever a loop body is arithmetic on array elements.
- **Distribute** when one machine's cores, memory or network link is the limit, and the work splits into independent pieces (per scene, per tile, per chunk).

*Distribution adds failure modes a single machine does not have (lost workers, partial results), so each task should be safe to run twice.*
:::

(bg-parallelism-choose)=
## Choosing

:::{figure} ../images/background/parallelism/fig10.svg
:label: fig-bg-parallelism-10
:alt: Decision guide: vectorise if it is one array operation; threads or async for waiting; threads for native computing; processes for pure-Python computing; distributed when one machine is not enough.

Ask in this order. The answers stack: a dask cluster runs threads on each machine, and each thread calls vectorised code.
:::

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

:::{figure} ../images/background/parallelism/fig11.svg
:label: fig-bg-parallelism-11
:alt: Measured wall-clock time to read 121 tiles under each mechanism, from 6.38 s serial to 0.21 s with 64 threads.

Measured: 121 tiles, 50 ms simulated latency per fetch, real deflate decode, CPython 3.13 with the GIL, 2 cores, best of three runs.
:::

The wall-clock model behind each bar

With $N$ tiles, fetch time $t_f$, decode time $t_d$, $W$ workers and $n$ cores:

| Mechanism | Model | Predicted | Measured |
|---|---|---|---|
| Serial | $N (t_f + t_d)$ | 6.31 s | 6.38 s |
| 16 threads | $\lceil N / W \rceil (t_f + t_d)$ | 0.42 s | 0.44 s |
| 64 threads | $\max\bigl(\lceil N / W \rceil (t_f + t_d),\ N t_d / n\bigr)$ | 0.13 s | 0.21 s |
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
