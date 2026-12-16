# AGENTS.md

krigax is not on PyPI yet; install from GitHub (`pip install "krigax @ git+https://github.com/jejjohnson/krigax"`).

```bash
uv run poe install     # uv sync --all-groups
uv run poe test        # uv run pytest -v
uv run poe lint        # uv run ruff check .
uv run poe format      # uv run ruff format .
```

Tests run in float64 (`jax.config.update("jax_enable_x64", True)` in `tests/conftest.py`).
