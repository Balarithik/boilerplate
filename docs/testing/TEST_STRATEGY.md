# Test strategy

- Unit: pure domain logic, validators, formatting, permissions.
- Integration: database, queues, storage adapters, API boundaries.
- Contract: API schema and frontend/backend contract compatibility.
- E2E: Playwright Test on isolated seeded data.
- Exploratory: Playwright MCP agent on local/staging synthetic data.
- Non-functional: accessibility, responsive, performance and security checks.

For each critical requirement maintain a traceability row:
`Requirement → acceptance criterion → test → evidence → status`.

Do not let E2E tests hit live third-party systems. Use fakes/sandboxes. Use unique test data and clean up safely. Save trace/screenshot/video on failure. Production smoke tests must be read-only unless explicitly approved.
