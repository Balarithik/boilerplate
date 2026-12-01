---
trigger: always_on
---

The selected stack is defined in `PROJECT_CONTEXT.md` and `forge.config.json`. The default profile is React + TypeScript + Vite, Django + Django REST Framework, PostgreSQL, and uv for Python dependency management.

For Python projects using the default profile:
- Use `pyproject.toml` as the dependency and project configuration source.
- Use `uv.lock` as the committed reproducibility lockfile.
- Use `uv add` / `uv add --dev` to manage dependencies.
- Use `uv sync --frozen` in CI and reproducible container builds.
- Use `uv run` to execute Python tools and application commands.
- Do not create or maintain pip `requirements.txt` files unless the user explicitly approves a profile-specific exception.

Do not silently substitute frameworks, runtimes, package managers or database engines. If a requested choice conflicts with the preset, explain the trade-off and request approval before changing foundational configuration.
