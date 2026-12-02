---
name: skid-state
description: "Migrate state and storage. Use when data created by the source or earlier destination versions must remain usable after a port."
---

# Migrate state and storage

Start with representative sanitized snapshots and the destination persistence contract. Honor read-only and plan-only scope.

## Workflow

1. Identify invariants, field meaning, ordering, deletion semantics, version markers, indexes, and conflict rules.
2. Map each persisted state to the host schema. Plan an idempotent migration, transaction boundary, or safe resumable checkpoint.
3. Use copies or generated fixtures to model interrupted conversion, stale inputs, and duplicate identifiers. Keep recovery paths available.
4. Verify readers and writers after migration through updates, retry, rollback where supported, and restart.

## Acceptance

Compare record counts, identities, and required invariants before and after. Show recovery from an interrupted run.

Example task

Move saved playlists into the host database without duplicating entries.
