---
name: skid-framework
description: "Adapt framework integration. Use when the same feature must run under a different framework, architecture, runtime version, or extension mechanism."
---

# Adapt framework integration

Start with source entry points and the destination framework's native extension points. Honor read-only and plan-only scope.

## Workflow

1. Trace how both frameworks initialize, register, update, dispose, and recover components. Check exact versions and signatures.
2. Map responsibilities to host APIs and choose the smallest integration point that preserves timing, cancellation, and error behavior.
3. Keep dependency injection, registration, ownership, and lifetimes native to the host. Translate incompatible extension points through focused adapters.
4. Exercise application startup, reload, shutdown, and configuration changes through their normal handlers.

## Acceptance

Show which real host lifecycle paths invoke the feature and what happens when initialization fails.

Example task

Move a background task between two application frameworks.
