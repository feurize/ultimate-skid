---
name: skid-inventory
description: "Inventory source behavior. Use when the source is large, incomplete, described in prose, or spread across repositories."
---

# Inventory source behavior

Start with a source feature set and a destination or scope. Honor read-only and plan-only scope.

## Workflow

1. Pin available revisions, runtime versions, configuration, and representative inputs. Locate the actual source entry point and call chain.
2. Assign each requested observable behavior an ID. Record inputs, outputs, gates, order, units, defaults, side effects, and cleanup where relevant.
3. Mark evidence as observed, inferred from code, or assumed. Attach a path, symbol, trace, or fixture to each important claim.
4. Map each requirement to the destination owner or a missing capability. Group large inventories into independently testable passes.

## Acceptance

Return a coverage matrix with requirement ID, source evidence, destination owner, acceptance check, and status.

Example task

Inventory import features from an old service before moving them.
