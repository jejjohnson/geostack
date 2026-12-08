---
name: repo-testing
description: The GeoStack standard for a library's tests beyond the four that style-python §14 asks of every public forward (oracle, property, gradient, transform invariance) — test tiers by directory and marker, tolerances derived and stated, the float64 suite with a float32 lane, randomness seeded or bounded by its sampling distribution, hypothesis strategies for shaped arrays, contract tests pinned against another library's outputs, and which tests to run while working. Use when writing, placing, speeding up or reviewing tests in any stack library, when a test is flaky or slow, or when deciding what to run before a pull request.
---

# Library test standard

Draft 1 · 6 Dec 2026 · gathered from functax's and gaussx's `AGENTS.md` ("Test tiers", "The float32 lane", "Tests that assert on random draws") and gaussx's `triage-ci-failure` skill.
A repository's own `AGENTS.md` wins where it is stricter or more specific.

`style-python` §14 says *what* every public forward is tested against: a closed-form oracle, property-based invariants, a gradient check and transform invariance.
This skill says where those tests live, how tight they are, how they stay fast and reproducible, and what to run when.

## 1. Tiers

A test's tier is the directory it lives in, and each tier mirrors the package layout.

| Tier | Directory and marker | Holds | Budget |
| --- | --- | --- | --- |
| fast | `tests/fast/`, `fast` | behaviour, validation, small closed-form checks, public API and capability-index checks, fast doctests | under about 0.3 s each on CI; the tier in well under a minute |
| slow | `tests/slow/`, `slow` | oracle sweeps across orders and options, gradient and dot-product sweeps, `jit`+`grad`+`vmap` sweeps, long scans | over about 0.3 s |
| integration | `tests/integration/`, `integration` | what crosses a process or package boundary: install checks, contract tests, end-to-end workflows, the built docs | none, but each is marked `slow` too when it is |

- `conftest.py` gives each test its marker from its directory; a marker written by hand is a collection error.
- A new test goes to the fast tier unless `--durations` measures it over the budget with a warm compilation cache.
- For a parametrised test, mark only the expensive cases slow: `pytest.param(64, marks=pytest.mark.slow)`.
- Shared helpers live in `tests/` itself (`_harness.py`), never in a tier.
- A repository still on a flat `tests/` with `slow` and `integration` markers keeps those markers and the same budgets; moving to directories is its own pull request.

Most of a JAX test's time is XLA compiling each eagerly run operation, so its cost is the number of distinct programs it compiles.
Turn on the persistent compilation cache in `conftest.py` and judge a test's tier with a warm cache.
To speed one up, reuse shapes across cases and wrap the body in one `jax.jit` before you shrink the problem.

## 2. Tolerances

Every comparison states its tolerance, and the tolerance comes from somewhere.

| Comparison | Tolerance | Where it comes from |
| --- | --- | --- |
| a closed form in float64 | `rtol=1e-12` | round-off of a short computation |
| an iterative solver | its own stopping tolerance, times the condition number when known | the solver's guarantee |
| a quadrature or series | the method's error bound at that order | the analysis, in the docstring |
| a gradient against central differences | `rtol` about `1e-6` in float64 | step `h ≈ 1e-5` gives truncation O(h²) plus round-off O(ε/h) |
| a float32 lane | the float64 tolerance scaled by `√(ε₃₂ / ε₆₄)` or derived again | never the float64 number |

Write the source in a comment beside the assertion.
Never widen an `atol` to make a test pass; find out why the result moved.

## 3. Precision lanes

The suite runs in float64: `conftest.py` sets `jax.config.update("jax_enable_x64", True)`, and a test does not rely on its neighbour having done it.
A library whose users run float32 adds a float32 lane, as gaussx does with `GAUSSX_TEST_X64=0`:

- build inputs in the active default float, not a hard-coded `float64`;
- parametrise dtypes as `[jnp.float32, pytest.param(jnp.float64, marks=pytest.mark.x64_only(reason=...))]`;
- a test that needs float64 says why in the marker's `reason`.

## 4. Randomness

- **Incidental** (any draw would do): a fixed seed or key, so a failure reproduces; a key fixture seeded from the test's id is better, and the failure prints its rerun line.
- **Under test** (a sampler, a Monte Carlo estimate): bound the statistic by its own sampling distribution, a number of standard errors (gaussx uses 7σ), never a tolerance tuned on one draw.
- Either way, say in a comment where the bound comes from, and check a tuned tolerance survives a short sweep of seeds.

## 5. Property tests with hypothesis

- Draw shapes and values separately: `hypothesis.extra.numpy.arrays(np.float64, shape, elements=st.floats(-1e3, 1e3, allow_nan=False))` with the shape from `array_shapes(min_dims=..., max_dims=...)`.
- Bound the elements to the function's valid domain and say so; a property that holds only away from an edge rejects with `hypothesis.assume`, never with a bare `return`.
- Keep `max_examples` small in the fast tier (10 to 25) and larger in the slow tier.
- Convert to `jnp` inside the test; a new shape compiles a new program, so cap the number of distinct shapes.

Good properties: symmetry, positivity, a known fixed point, an identity case, linearity in one argument, agreement of the adjoint with the forward (`⟨A x, y⟩ = ⟨x, Aᵀ y⟩`), conservation of a sum or an integral.

## 6. Gradients

- `jax.test_util.check_grads(f, (x,), order=1, modes=("rev",))` in float64, or `jax.jacrev` against central differences with the tolerance of §2.
- Check at an interior point and at every edge the code special-cases (a zero, a kink, nadir); a 0/0 branch must give a finite gradient (`numerical-stability` §3).
- A custom VJP or a hand-written adjoint gets a dot-product test besides.

## 7. Contract tests

When another library pins one of yours, or yours pins another's, store the pinned outputs (`tests/integration/contracts/data/*.npz`, small) and compare against them.
A contract test fails on a behaviour change, which is the point: change it only in the same pull request as the change it records, and say so in the PR.

## 8. What to run, and when

| When | Run |
| --- | --- |
| while editing a module | its fast and slow test files and its doctests, by path, with `--no-cov` |
| after a public API change | add the public-API and capability-index tests |
| before a pull request | the repository's `pre-pr-check` skill; leave the full slow and integration tiers and the coverage gate to CI |
| a red scheduled run | `repo-release-ci` §4 |

Never skip, disable or loosen a contract or oracle test to get a run green.
An `xfail(strict=True)` names the upstream issue it waits on.

## Review checklist

- [ ] Each public forward has the four tests of `style-python` §14.
- [ ] Each test sits in the tier its measured time puts it in.
- [ ] Every tolerance is stated and its source is in a comment.
- [ ] float64 is enabled by the suite; a float32 case uses a derived tolerance.
- [ ] Randomness is seeded, or bounded by its sampling distribution.
- [ ] hypothesis strategies bound shapes and elements; edge rejections use `assume`.
- [ ] Gradients are checked at the edges the code special-cases.
