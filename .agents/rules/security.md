---
trigger: always_on
---

Apply secure-by-default engineering. Enforce server-side authentication and authorization; validate untrusted input; prevent IDOR, injection, XSS, CSRF and SSRF as relevant; rate-limit sensitive endpoints; protect uploads; store secrets only in secret managers/environment; redact logs; verify payment webhooks cryptographically and idempotently; use least-privilege CI permissions. Never paste secret values into reports or artifacts.
