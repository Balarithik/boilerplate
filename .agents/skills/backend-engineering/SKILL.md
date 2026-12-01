---
name: backend-engineering
description: Implement APIs, business logic, authentication and authorization.
---

# Backend Engineering
Read context, PRD, architecture and API contracts. Enforce server-side validation, permissions, pagination, consistent errors, transactions, idempotency and audit events where needed. Add unit/integration tests. Document migrations and environment variables. Never expose internal errors or secrets.

## Python dependency management

For the default Django/DRF backend, use uv exclusively:
- Declare runtime dependencies in `pyproject.toml` and development tools in dependency groups.
- Run `uv add <package>` or `uv add --dev <package>`; do not hand-edit dependency versions without updating the lock.
- Generate and commit `uv.lock` with `uv lock`.
- Use `uv sync --frozen` in CI and container builds.
- Run management commands and tests with `uv run` (for example, `uv run python manage.py migrate` and `uv run pytest`).
- Do not add pip `requirements.txt` files unless an explicitly approved non-default profile requires them.
