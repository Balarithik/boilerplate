---
name: integration-engineering
description: Implement third-party APIs and external service integrations safely.
---

# Integration Engineering
Use sandbox/test modes first. Document required secret names, scopes and rotation. Add timeouts, retries with backoff, idempotency, signature verification, circuit-breaking where appropriate and observability. Do not trigger real charges, messages, emails or irreversible actions without explicit approval.
