---
paths:
  - "tests/**"
---

# Tests

- **Three tiers, by what a test reads.** Unmarked tests check the scripts on small inputs written in the test, need no submodule and run in seconds. `pins` tests check this repository against the libraries at their submodule pins; `tests/conftest.py` skips them when the submodules are not checked out. `prototype` tests rerun a design page's prototype and compare what it prints with the page; they run only with `pixi run test-prototypes`, never in CI.
- **A test that reads a new path adds it to its area in `tests/areas.py`.** A pull request runs only the test files whose area it changes, so a path missing there is a test that does not run.
- A check over the whole stack reads each source file once per run (`skill_shelf.file_facts`, `dependency_graph._file_imports`); reuse them rather than parsing the submodules again.
- Any warning but a `DeprecationWarning` is a failure (`filterwarnings`), and an xfail that passes is one too.
- Keep tests offline and fast. One that needs data, a network or minutes of compute gets a marker: register it in `pyproject.toml`, deselect it in the `test` task, and run it in a separate workflow. The pipeline itself is checked by `reproducibility.yml`, not by pytest.
- **Random draws.** Where any draw would do, use a fixed seed. Where the sampling is what you test, bound the statistic by its own sampling distribution (a number of standard errors), not by a tolerance tuned on one draw, and say in a comment where the bound comes from.
