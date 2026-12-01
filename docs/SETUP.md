# Setup guide

## Prerequisites
- Git
- Python 3.12+ and uv (the bootstrap CLI itself uses only the standard library)
- Node.js 22+ and npm
- Docker Desktop / Docker Engine with Compose v2
- VS Code or Google Antigravity
- GitHub repository with Actions enabled

## Configure
1. Edit `PROJECT_CONTEXT.md`.
2. Set `forge.config.json` to the desired profile.
3. Run `python scripts/forge.py validate`.
4. Scaffold into a new output directory.
5. For Django/FastAPI profiles, run `cd generated/backend && uv lock && uv sync`.
6. For frontend profiles, run `cd generated/frontend && npm install` to create `package-lock.json`.
7. Review generated files before copying/committing.
8. Configure environment secrets in your local secret manager and GitHub Environments.

## uv workflow (Python profiles)
Run commands from the generated `backend/` directory:

```bash
uv lock
uv sync
uv add <runtime-package>
uv add --dev <development-package>
uv run python manage.py migrate
uv run pytest
uv sync --frozen
```

Commit both `pyproject.toml` and `uv.lock`. Use `uv sync --frozen` in CI and Docker after the lockfile has been created. Do not manually edit a generated lockfile or introduce pip requirements files for the default Django profile.

## VS Code
Open the repository folder. Install recommended extensions from `.vscode/extensions.json`. Use Terminal → Run Task for available tasks. `AGENTS.md` is the canonical instruction file; Copilot-specific instructions are in `.github/copilot-instructions.md`.

## Antigravity
Open the workspace and enable the rules/skills under `.agents/` using the current Antigravity workspace customization interface. Add Playwright MCP using Antigravity's supported MCP server configuration UI/file for your installed version. Do not assume a config schema from an older release; validate against current official docs.

## Playwright MCP
Install/configure the official Playwright MCP server in the agent environment. Point it at a local or staging app using synthetic data. The MCP server gives the agent browser tools; it does not replace Playwright Test.

## Playwright Test
```bash
cd generated/frontend
npm install
npx playwright install --with-deps
npx playwright test
```
Adapt the Playwright config, base URL and test paths to the generated frontend and API.

## Docker
```bash
cd generated
cp .env.example .env
docker compose up --build
```
Run this from the generated project directory, after `uv lock` and `npm install` have created and committed `backend/uv.lock` and `frontend/package-lock.json`. The repository-level Docker files are templates and are not expected to run before a project is generated. Review generated service commands and environment settings before using Compose. For cleanup, prefer `docker compose down`; `down -v` deletes named volumes and must be used only when data loss is acceptable.

## GitHub Actions
Configure repository variables/secrets and protected environments. Use `uv` and committed lockfiles for Python jobs. Configure `staging` and `production` GitHub Environments with required reviewers. Configure deployment-specific secrets only in the target environment. Prefer OIDC federation for cloud deployment.
