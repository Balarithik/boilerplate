# Setup guide

## Prerequisites
- Git
- Python 3.11+ for the bootstrap CLI
- Docker Desktop / Docker Engine with Compose v2
- Node.js LTS for Playwright Test and selected JS profiles
- VS Code or Google Antigravity
- GitHub repository with Actions enabled

## Configure
1. Edit `PROJECT_CONTEXT.md`.
2. Set `forge.config.json` to the desired profile.
3. Run `python scripts/forge.py validate`.
4. Scaffold into a new output directory.
5. Review generated files before copying/committing.
6. Configure environment secrets in your local secret manager and GitHub Environments.

## VS Code
Open the repository folder. Install recommended extensions from `.vscode/extensions.json`. Use Terminal → Run Task for available tasks. `AGENTS.md` is the canonical instruction file; Copilot-specific instructions are in `.github/copilot-instructions.md`.

## Antigravity
Open the workspace and enable the rules/skills under `.agents/` using the current Antigravity workspace customization interface. Add Playwright MCP using Antigravity's supported MCP server configuration UI/file for your installed version. Do not assume a config schema from an older release; validate against current official docs.

## Playwright MCP
Install/configure the official Playwright MCP server in the agent environment. Point it at a local or staging app using synthetic data. The MCP server gives the agent browser tools; it does not replace Playwright Test.

## Playwright Test
```bash
npm install
npx playwright install --with-deps
npx playwright test
```
The root Playwright config is a generic example. Adapt `webServer`, `baseURL` and test paths to the generated frontend profile.

## Docker
```bash
cp .env.example .env
docker compose --profile dev up --build
```
For cleanup, prefer `docker compose down`; `down -v` deletes named volumes and must be used only when data loss is acceptable.

## GitHub Actions
Configure repository variables/secrets and protected environments. Use `staging` and `production` GitHub Environments with required reviewers. Configure deployment-specific secrets only in the target environment. Prefer OIDC federation for cloud deployment.
