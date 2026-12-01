---
trigger: always_on
---

Map acceptance criteria to tests. Use unit tests for logic, integration tests for boundaries, and Playwright Test for deterministic browser E2E. Use Playwright MCP for agent-led exploratory browser checks, not as a substitute for CI assertions. Keep tests isolated, seed deterministic data, avoid production accounts/data, capture traces/screenshots on failure, and report exact test commands and outcomes.
