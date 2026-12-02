---
name: skid-hydration
description: "Restore hydration and runtime startup. Use when a page renders but client interactions, islands, custom elements, or lazy runtime initialization fail."
---

# Restore hydration and runtime startup

Start with raw HTML, browser observations, and authorized runtime sources. Honor read-only and plan-only scope.

## Workflow

1. Identify the framework roots, server state, boot scripts, dynamic entry points, and initialization order.
2. Compare server markup with the first client render. Check locale, serialized types, asset bases, unresolved imports, and component registration.
3. Correct the host data or startup contract and preserve script scheduling. Keep fixtures repeatable from the raw baseline.
4. Verify each expected ready state and interaction after a cache-bypassed load. Check failed and slow dependency paths.

## Acceptance

Show cold startup, component readiness, click or input results, and any hydration errors left.

Example task

Restore client interactions to an owned SSR archive.
