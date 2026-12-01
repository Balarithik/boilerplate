# Stack profiles

The bootstrap CLI currently emits minimal starting manifests for five profiles. These are intentionally skeletal: agents must inspect `PROJECT_CONTEXT.md`, resolve versions, generate lockfiles, and add application code/tests before shipping. Never treat a scaffold as production-ready.
