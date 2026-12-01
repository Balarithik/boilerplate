---
name: docker
description: Build secure, reproducible Docker images and Compose environments.
---

# Docker and Containers
Inspect selected stack and project layout. Create multi-stage builds where useful, minimal pinned base images, non-root runtime users, `.dockerignore`, healthchecks and deterministic dependency installs. Keep build-time and runtime secrets separate; never bake secrets into images. Compose should provide local dev/test profiles, named volumes, health-based dependencies and explicit ports. Document build, run, migration and cleanup commands. Do not run destructive volume deletion without approval.

For Python services, build from `pyproject.toml` and the committed `uv.lock`. Install with `uv sync --frozen`; do not use pip requirements files for the default Django profile. The generated backend Dockerfile must copy both lock inputs before syncing and run the application through `uv run --no-sync`.
