---
name: skid-release
description: "Deliver a reproducible port. Use when a port or authorized archive is ready for clean build, setup verification, and handoff."
---

# Deliver a reproducible port

Start with the final changes and the user's requested release surfaces. Honor read-only and plan-only scope.

## Workflow

1. Confirm the requested entry points, reference files, manifests, settings and assets are present in the package.
2. Run a cold start with documented commands and sane defaults. Check package paths, dependencies, case sensitivity, and platform notes.
3. Review diffs for unrelated changes, temporary artifacts, diagnostic code, and dropped notices. Preserve requested compatibility or rollback paths.
4. Summarize affected behavior and exact verification. Publish only to authorized destinations and confirm the delivered state.

## Acceptance

Return tested build or launch commands, deployment prerequisites, meaningful differences, and unverified targets.

Example task

Ship our migrated gallery with a verified launcher and asset manifest.
