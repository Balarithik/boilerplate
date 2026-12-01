# Gemini / Antigravity project entry point

Before acting:
1. Read `PROJECT_CONTEXT.md`.
2. Read `AGENTS.md`.
3. Read applicable `.agents/rules/`.
4. For a specialist task, load the relevant `.agents/skills/*/SKILL.md`.

Use `docs/AGENT_WORKFLOW.md` for the multi-agent lifecycle. Do not assume all agents can be spawned concurrently: respect dependencies and file ownership. Ask for human approval at scope, architecture, external side-effect, and production-release gates.
