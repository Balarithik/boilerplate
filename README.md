# Project Forge Boilerplate

A context-driven, multi-agent software delivery template for VS Code, Google Antigravity, and GitHub Copilot.

Describe your product once in `PROJECT_CONTEXT.md`, validate it, choose a stack profile, then let specialist agents work through discovery → architecture → UX → implementation → QA → Playwright browser verification → security → release.

> This is an engineering accelerator, not an unattended production deployer. Human approval is required for architecture, scope changes, external integrations, production deployment, and release.

## Quick start

```bash
# 1. Clone or use this template
git clone https://github.com/YOUR_ACCOUNT/boilerplate.git
cd boilerplate

# 2. Edit PROJECT_CONTEXT.md
# Fill in the project idea, users, features, constraints and deployment target.

# 3. Validate the context
python scripts/forge.py validate

# 4. Inspect available presets
python scripts/forge.py profiles

# 5. Generate a project skeleton (safe: refuses overwrites unless --force)
python scripts/forge.py scaffold --profile fullstack-next-django --output ./generated

# 6. Open generated project in VS Code / Antigravity
code ./generated
```

For a new product, start with `PROJECT_CONTEXT.md`. Do not start by asking an agent to code the whole product in one prompt.

## Built-in profiles

| Profile | Frontend | Backend | Data |
|---|---|---|---|
| `fullstack-next-django` | Next.js, TypeScript | Django REST Framework | PostgreSQL, optional Redis/Celery |
| `frontend-next` | Next.js, TypeScript | None | API client configurable |
| `backend-django` | Optional API only | Django REST Framework | PostgreSQL |
| `fullstack-react-fastapi` | React, TypeScript, Vite | FastAPI | PostgreSQL |
| `fullstack-next-nest` | Next.js, TypeScript | NestJS | PostgreSQL |

Profiles are starting points. The project context is authoritative; change presets deliberately and record deviations in `docs/architecture/decisions/`.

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

Use both. MCP findings should be converted into durable Playwright Test cases where appropriate.

## AI environment compatibility

- `AGENTS.md` is the canonical cross-agent instruction document.
- `GEMINI.md` points Antigravity/Gemini agents to the canonical instructions.
- `.agents/rules/` and `.agents/skills/` provide Antigravity-compatible project rules and reusable skills.
- `.github/copilot-instructions.md` provides GitHub Copilot instructions.
- `.vscode/` contains editor settings, extension recommendations and tasks.

Check the current Antigravity UI/docs for how to enable workspace rules, skills and MCP servers; UI labels and configuration support can change between releases.

## Docker

```bash
cp .env.example .env
docker compose --profile dev up --build
```

The Compose file is a development baseline. Production deployment should use your hosting platform's secret manager, managed database where appropriate, TLS termination, backups, monitoring and explicit deployment approvals.

## GitHub Actions

Workflows included:
- `ci.yml`: lint/typecheck/unit tests and Playwright Test E2E when project scripts exist.
- `codeql.yml`: GitHub CodeQL scanning.
- `docker.yml`: build and optionally publish a container image on main/tag events.

Pin third-party actions to full commit SHAs before production use. Configure repository environments and required reviewers for production. Do not store secrets in source files.

## Bootstrap context

`PROJECT_CONTEXT.md` is the single source of truth. `schemas/project-context.schema.json` documents its structured YAML equivalent. The CLI validates required sections and scaffolds a selected preset without overwriting existing files.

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

## Repository layout

See `docs/REPOSITORY_MAP.md` for the full map and `docs/SETUP.md` for detailed setup.
