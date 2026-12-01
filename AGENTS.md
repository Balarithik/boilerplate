# Canonical Agent Instructions

Read `PROJECT_CONTEXT.md` before planning or editing. If it is incomplete, ask focused questions; do not invent product decisions.

## Authority order
1. Explicit user instruction in the current task.
2. Approved decisions recorded in `docs/architecture/decisions/`.
3. `PROJECT_CONTEXT.md`.
4. This file and applicable `.agents/rules/`.
5. Existing code conventions.

## Operating principles
- Inspect before editing. Summarize architecture and affected files.
- Work from approved requirements and acceptance criteria.
- Prefer small, reviewable changes; never rewrite unrelated modules.
- Keep business logic out of presentation layers.
- Validate all untrusted input and enforce authorization server-side.
- Never trust client-calculated prices, permissions or state.
- Use transactions for multi-record business operations.
- Keep secrets out of source, logs, screenshots and artifacts.
- Never run destructive commands, delete user data, reset Git history, force-push, or deploy to production without explicit approval.
- Do not claim a feature or test is complete unless verified.
- Report uncertainty, blockers and untested paths.

## Multi-agent collaboration
Use the lifecycle in `docs/AGENT_WORKFLOW.md`. Agents must:
- Own bounded areas and avoid simultaneous edits to the same files.
- Publish outputs to `docs/delivery/` or the task issue/PR.
- Declare assumptions, changed files, test evidence and handoff needs.
- Never merge another agent's work without integration review.
- Escalate conflicting requirements to the orchestrator.

## Quality gates
Before marking a task done:
- Acceptance criteria mapped to tests.
- Relevant unit/integration tests pass.
- Lint/type/build checks pass where configured.
- Security and authorization implications reviewed.
- Playwright Test updated for user-visible critical flows.
- Browser exploratory checks performed for major UI changes.
- Docs and environment examples updated.

## Release gates
Production release requires explicit human approval, successful CI, staging smoke tests, backup/rollback readiness, security review and release notes.
