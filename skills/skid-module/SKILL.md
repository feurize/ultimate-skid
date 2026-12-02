---
name: skid-module
description: "Port an existing module. Use when a source subroutine, feature, library module, or setting must fit an existing destination owner."
---

# Port an existing module

Start with source code or observed behavior plus the host call sites. Honor read-only and plan-only scope.

## Workflow

1. Find the host symbol that already owns this responsibility and trace its callers, settings, errors, and return conventions.
2. Read neighboring code. Reuse host types, utilities, and extension points where the semantics match. Preserve old callers and stored settings.
3. Translate the ordered gates, calculations, and side effects. Implement any existing mode through registration, activation, visibility, and cleanup.
4. Trace the real entry point into the changed code. Confirm any deliberate source bug fix with a fixture or concrete example.

## Acceptance

Check same-scope output, boundary values, disabled behavior, and the existing host path.

Example task

Add an external filter mode to the current import module.
