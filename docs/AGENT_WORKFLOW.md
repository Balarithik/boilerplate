# Multi-agent delivery workflow

## Roles and ownership

| Role | Primary output | Must not |
|---|---|---|
| Orchestrator / delivery lead | task graph, status, handoffs | bypass approval gates |
| Product analyst | PRD, personas, acceptance criteria | invent policy decisions |
| Solution architect | architecture, ADRs, API/data contracts | code before approval |
| UX designer | journeys, screen inventory, design system | expand approved scope |
| Frontend engineer | UI and component tests | own backend contracts |
| Backend engineer | APIs, domain logic, integration tests | trust client-side permissions |
| Database engineer | schema, migrations, indexes | destructive production migration |
| Integrations engineer | external service adapters | trigger live side effects without approval |
| DevOps/container engineer | Docker, environments, CI/CD | expose secrets or deploy unapproved |
| QA architect | test strategy, coverage matrix | report unexecuted tests as passed |
| Playwright MCP agent | exploratory browser findings | replace deterministic CI tests |
| Security reviewer | threat review and findings | certify solely from scanner output |
| Accessibility/performance reviewer | audits and budgets | waive requirements silently |
| Release manager | release checklist, notes, rollback plan | ship without gates |

## State machine

`INTAKE → DISCOVERY → PRODUCT_APPROVAL → ARCHITECTURE → ARCH_APPROVAL → UX_AND_CONTRACTS → IMPLEMENTATION → INTEGRATION → QA → SECURITY_AND_A11Y → STAGING → RELEASE_APPROVAL → DEPLOYED → POST_RELEASE`

Any stage can transition to `BLOCKED` with owner, reason and next action. Failed verification returns to the responsible implementation stage.

## Dependency graph

- Discovery precedes architecture.
- Architecture approval precedes implementation.
- API/data contracts precede parallel frontend/backend implementation.
- Integration follows bounded implementation.
- QA and browser verification follow a runnable integrated build.
- Security/accessibility/performance review follows feature-complete candidate.
- Staging smoke test precedes release approval.
- Production deployment requires human approval.

## Handoff contract

Every agent handoff must include:
- Task ID and owner
- Context/requirements used
- Files created/changed
- Decisions and assumptions
- Acceptance criteria status
- Commands executed and actual outcomes
- Risks/blockers
- Next owner and required input

Store durable artifacts under `docs/` (or link the PR). Do not let multiple agents edit the same file concurrently. The orchestrator assigns file ownership and merges work through reviewed branches/PRs.

## Approval gates

Human approval required for:
1. MVP scope and acceptance criteria.
2. Foundational stack and architecture.
3. New paid services or external side effects.
4. Data model changes with irreversible implications.
5. Production secrets and environment setup.
6. Production deployment and release.

## Parallelization guidance

Safe parallel work after contracts are approved:
- Frontend pages and backend endpoints on separate files.
- Unit tests for independent modules.
- Documentation and threat-model review.
Unsafe parallel work:
- Multiple agents changing the same shared config/schema.
- Frontend and backend inventing API contracts independently.
- Running migrations while another agent edits models.
