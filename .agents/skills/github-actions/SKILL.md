---
name: github-actions
description: Create secure GitHub Actions CI/CD workflows with test, build, scan and gated deployment.
---

# GitHub Actions CI/CD
Use least-privilege `permissions`, pin third-party actions to full commit SHAs, set workflow/job timeouts, concurrency groups and explicit triggers. Avoid `pull_request_target` for untrusted code checkout. Use OIDC instead of long-lived cloud keys when supported. Separate CI from deploy; use protected GitHub Environments and required reviewers for production. Never echo secrets. Upload test reports/traces on failure with retention limits. Validate workflow syntax and run the actual pipeline before claiming success.
