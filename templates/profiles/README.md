# Stack profiles

The default profile is `fullstack-react-django`:
- React + TypeScript + Vite frontend, managed with npm
- Django + Django REST Framework backend, managed with uv
- Python metadata in `backend/pyproject.toml`
- Reproducible Python dependencies in committed `backend/uv.lock`
- PostgreSQL database through Django ORM
- Redis is optional and should be added only when background jobs or caching are needed
- Docker Compose for local services

## Python dependency workflow

Run these commands from the generated `backend/` directory:

```bash
uv lock                 # resolve dependencies and create/update uv.lock
uv sync                 # install runtime and development dependencies
uv add django-filter    # add a runtime dependency
uv add --dev ruff       # add a development dependency
uv run python manage.py migrate
uv run pytest
uv sync --frozen        # reproduce the committed lock in CI
```

Commit both `pyproject.toml` and `uv.lock`. Do not use pip or requirements.txt for the default Python profiles. Docker and CI must install from the lockfile using uv.

Other profiles remain available:
- `fullstack-next-django`
- `frontend-next`
- `backend-django`
- `fullstack-react-fastapi` (also uses uv)
- `fullstack-next-nest`

The bootstrap CLI emits a starter application structure and manifests, not a finished product. Agents must inspect `PROJECT_CONTEXT.md`, review dependencies, create application modules and tests, run the full test suite, and verify deployments before shipping. Never treat a scaffold as production-ready.
