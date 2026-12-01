# Project Forge Boilerplate

A context-driven, multi-agent software delivery template for VS Code, Google Antigravity, and GitHub Copilot.

Describe your product once in `PROJECT_CONTEXT.md`, validate it, choose a stack profile, then let specialist agents work through discovery → architecture → UX → implementation → QA → Playwright browser verification → security → release.

> This is an engineering accelerator, not an unattended production deployer. Human approval is required for architecture, scope changes, external integrations, production deployment, and release.

## Default technology stack

The default profile is `fullstack-react-django`:

| Layer | Default |
|---|---|
| Frontend | React + TypeScript + Vite |
| Frontend package manager | npm (commit `package-lock.json`) |
| Backend | Python + Django + Django REST Framework |
| Python/package manager | **uv** (`pyproject.toml` + committed `uv.lock`) |
| Database | PostgreSQL |
| ORM and migrations | Django ORM |
| API | REST, versioned under `/api/v1/` |
| Background jobs | Redis + Celery when required |
| Local services | Docker Compose |
| Backend tests | pytest + pytest-django |
| Frontend tests | Vitest + React Testing Library |
| Browser verification | Playwright MCP + Playwright Test |

Use `uv add` / `uv add --dev` to manage Python dependencies, `uv lock` to resolve and commit the lockfile, `uv sync --frozen` in reproducible CI, and `uv run` to execute Python commands. Do not introduce pip requirements files for the default Django profile.

Use Django REST Framework serializers, permissions, pagination, throttling and versioned API contracts. Keep frontend and backend as separate deployable services unless the architecture review approves another approach.

## Quick start

```bash
git clone https://github.com/Balarithik/boilerplate.git
cd boilerplate

# 1. Edit PROJECT_CONTEXT.md with your product idea and requirements.
# 2. Validate the context (the starter template intentionally contains TODOs).
python scripts/forge.py validate

# 3. Inspect available presets.
python scripts/forge.py profiles

# 4. Generate a starter project.
python scripts/forge.py scaffold --output ./generated

# 5. Resolve and commit Python dependencies.
cd generated/backend
uv lock
uv sync
cd ../..

# 6. Install frontend dependencies and create its lockfile.
cd generated/frontend
npm install
cd ../..

# 7. Open the generated project.
code ./generated
```

The default scaffold profile is React + Vite + Django + DRF + PostgreSQL + uv. You can override it explicitly with `--profile`.

## Built-in profiles

| Profile | Frontend | Backend | Data |
|---|---|---|---|
| `fullstack-react-django` | React, TypeScript, Vite | Django REST Framework (uv) | PostgreSQL, optional Redis/Celery |
| `fullstack-next-django` | Next.js, TypeScript | Django REST Framework (uv) | PostgreSQL, optional Redis/Celery |
| `frontend-next` | Next.js, TypeScript | None | API client configurable |
| `backend-django` | Optional API only | Django REST Framework (uv) | PostgreSQL |
| `fullstack-react-fastapi` | React, TypeScript, Vite | FastAPI (uv) | PostgreSQL |
| `fullstack-next-nest` | Next.js, TypeScript | NestJS | PostgreSQL |

The Django and FastAPI Python profiles use `pyproject.toml` and `uv.lock`. Other profiles retain their own ecosystem package managers. Profiles are starting points; the project context is authoritative.

## Agent lifecycle

1. **Intake** — Product analyst extracts goals, users, requirements and risks.
2. **Plan** — Architect defines boundaries, stack, data model and API contracts.
3. **Design** — UX agent creates flows, information architecture and design tokens.
4. **Build** — Frontend/backend/data/integration agents implement bounded tasks.
5. **Integrate** — Integration lead resolves contracts and cross-module issues.
6. **Verify** — QA runs unit/integration tests; Playwright MCP agent explores the live app; Playwright Test runs deterministic E2E tests.
7. **Assure** — Security, accessibility and performance reviews.
8. **Ship** — Release manager checks gates, produces release notes and deployment plan.

See `docs/AGENT_WORKFLOW.md`.

## Playwright MCP vs Playwright Test

- **Playwright MCP** exposes browser controls to an AI agent for exploratory interaction, screenshots, accessibility snapshots and debugging. It is not itself your CI regression suite.
- **Playwright Test** is the deterministic test runner. Its tests run in CI and must be repeatable, isolated and assertion-driven.

Use both. Convert useful MCP findings into durable Playwright Test cases.

## AI environment compatibility

- `AGENTS.md` is the canonical cross-agent instruction document.
- `GEMINI.md` points Antigravity/Gemini agents to the canonical instructions.
- `.agents/rules/` and `.agents/skills/` provide reusable agent rules and skills.
- `.github/copilot-instructions.md` provides GitHub Copilot instructions.
- `.vscode/` contains editor settings, extension recommendations and tasks.

Check the current Antigravity UI/docs for how to enable workspace rules, skills and MCP servers; UI labels and configuration support can change between releases.

## Docker

Run Compose from the generated project directory after creating both lockfiles:

```bash
cd generated
cp .env.example .env
docker compose up --build
```

The repository-level Compose and Docker files are reference templates; they expect generated `backend/` and `frontend/` directories. The generated Compose file starts PostgreSQL, Django API and the React static frontend. Production should use pinned base-image versions, a secret manager, managed database where appropriate, TLS, backups, monitoring and explicit deployment approvals.

## GitHub Actions

Workflows included:
- `ci.yml`: validates the boilerplate and conditionally runs backend/frontend checks when those project directories are present.
- `codeql.yml`: GitHub CodeQL scanning.
- `docker.yml`: build and optionally publish a container image on main/tag events.

Pin third-party actions to full commit SHAs before production use. Configure repository environments and required reviewers for production. Never store secrets in source files.

## Bootstrap context

`PROJECT_CONTEXT.md` is the primary product brief. `schemas/project-context.schema.json` documents its structured equivalent. The CLI checks required sections and scaffolds a minimal starting skeleton without overwriting existing files. It does not generate a complete production application.

## Definition of ready to ship

A release is not "ready" merely because the app starts. Required gates:
- Requirements and acceptance criteria approved.
- Architecture and data migrations reviewed.
- Unit, integration and E2E tests pass.
- Playwright Test passes against a production-like environment.
- Browser exploratory findings resolved or accepted.
- Security, dependency and secret scans reviewed.
- Accessibility and responsive checks completed.
- Observability, backups, rollback and support ownership documented.
- Staging smoke test passes.
- Production deployment explicitly approved by a human.

See `docs/REPOSITORY_MAP.md` and `docs/SETUP.md` for more detail.
