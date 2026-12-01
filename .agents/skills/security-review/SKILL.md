---
name: security-review
description: Perform application and supply-chain security review before release.
---

# Security Review
Review authn/authz, tenant isolation, IDOR, input handling, injection, XSS, CSRF, SSRF, file uploads, secrets, logging, dependency risk, payment/webhook flows and CI permissions. Produce findings with severity, exploitability, evidence, remediation and retest status. Do not claim a clean audit from automated scanners alone. Escalate critical/high findings; release requires explicit risk acceptance for unresolved issues.
