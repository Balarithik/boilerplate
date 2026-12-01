# Project Context — edit this file before generating a product

> Replace every `TODO`. Keep this file vendor-neutral. It is the primary product brief consumed by agents and the bootstrap CLI.

## 1. Identity
- Project name: TODO
- Slug (lowercase-kebab-case): TODO
- One-line summary: TODO
- Product type: web-app | mobile-app | API | SaaS | internal-tool | other
- Project stage: idea | prototype | MVP | production
- Owner / decision maker: TODO

## 2. Problem and outcome
- Problem being solved: TODO
- Why now: TODO
- Desired business/user outcome: TODO
- Success metrics (measurable): TODO

## 3. Users and roles
List each persona, their goals, permissions and key workflows.
- Persona 1: TODO
- Persona 2: TODO

## 4. Scope
### Must-have (MVP)
- [ ] TODO
### Should-have
- [ ] TODO
### Could-have / later
- [ ] TODO
### Explicitly out of scope
- TODO

## 5. Workflows and acceptance criteria
For each critical workflow, describe start state, user action, expected result and failure cases.
- Workflow: TODO
  - Acceptance criteria: TODO
  - Failure/edge cases: TODO

## 6. Data and domain
- Core entities: TODO
- Sensitive/personal data handled: TODO
- Data retention/deletion requirements: TODO
- Import/export requirements: TODO

## 7. Integrations
For each integration specify purpose, provider preference, sandbox availability and secrets needed.
- Integration: TODO
  - Required?: yes/no
  - Provider preference: TODO
  - Sandbox/test mode: TODO
  - Secrets (names only; never paste values): TODO

## 8. Technology profile
Choose one:
- `fullstack-react-django` (default: React + TypeScript + Vite, Django + DRF, PostgreSQL, uv)
- `fullstack-next-django` (Next.js + Django REST Framework + PostgreSQL, uv)
- `frontend-next`
- `backend-django` (Django REST Framework + PostgreSQL, uv)
- `fullstack-react-fastapi` (React + Vite + FastAPI, uv)
- `fullstack-next-nest`

Default stack components:
- Frontend: React + TypeScript + Vite
- Frontend package manager: npm (commit package-lock.json)
- Backend: Python + Django + Django REST Framework
- Python version: 3.12+
- Python dependency manager: uv
- Python project metadata: backend/pyproject.toml
- Python lockfile: backend/uv.lock (generate with `uv lock` and commit)
- Reproducible install: `uv sync --frozen`
- Add runtime dependency: `uv add <package>`
- Add development dependency: `uv add --dev <package>`
- Run Python tools: `uv run <command>`
- Database: PostgreSQL
- ORM/data layer: Django ORM + migrations
- API style: REST, versioned under /api/v1/
- Cache/queue: Redis + Celery when background jobs are required; otherwise none
- Local development: Docker Compose
- Browser automation: Playwright MCP for agent exploration + Playwright Test for repeatable E2E tests

Overrides (optional):
- Frontend: TODO or `profile-default`
- Backend: TODO or `profile-default`
- Database: TODO or `profile-default`
- Cache/queue: TODO or `none`
- ORM/data layer: TODO or `profile-default`
- Package manager: uv for Python; npm for frontend unless approved otherwise
- Runtime versions: TODO
- Hosting/deployment target: TODO
- Object storage: TODO
- Authentication approach: TODO

## 9. Non-functional requirements
- Availability target: TODO
- Performance target: TODO
- Accessibility target (default WCAG 2.2 AA): TODO
- Supported browsers/devices: TODO
- Expected scale: TODO
- Localization/timezone/currency: TODO

## 10. Security and compliance
- Authentication and authorization model: TODO
- Threats/abuse cases: TODO
- Compliance/privacy obligations: TODO
- Audit logging requirements: TODO
- Payment/security requirements (if applicable): TODO

## 11. UX and brand
- Brand personality: TODO
- Visual references: TODO
- Required pages/screens: TODO
- Design constraints: TODO

## 12. Delivery and operations
- Environments: local | CI | staging | production
- Deployment target: TODO
- Domain/DNS owner: TODO
- Monitoring/logging: TODO
- Backup and recovery expectations: TODO
- Rollback strategy: TODO
- Release approver: TODO

## 13. Constraints and decisions
- Budget constraints: TODO
- Timeline/milestones: TODO
- Team size/skills: TODO
- Must-use technologies: React, TypeScript, Vite, Django, Django REST Framework, PostgreSQL, uv, Docker
- Must-avoid technologies: TODO
- Open questions: TODO

## 14. Approval gates
- Product scope approved by: TODO
- Architecture approved by: TODO
- Security review required: yes
- Production deployment approval required: yes
