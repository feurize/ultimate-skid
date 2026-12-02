---
name: skid-concurrency
description: "Preserve concurrency guarantees. Use when jobs, queues, worker threads, cancellation, or retries must keep the same user-visible guarantees."
---

# Preserve concurrency guarantees

Start with source operations, ownership model, and known ordering requirements. Honor read-only and plan-only scope.

## Workflow

1. List ownership, atomic transitions, permitted interleavings, and failure or retry semantics. Inspect adapter thread boundaries.
2. Use host synchronization and queues. Preserve backpressure, ordering, and cancellation across shared or background work.
3. Force relevant interleavings with controlled barriers or fixtures. Exercise races around duplicate work and partial success.
4. Verify shutdown and restart behavior. Check retry safety and whether previously queued work is resumed, discarded, or reconciled as specified.

## Acceptance

Show invariants after conflicting operations, cancellation, retry, and shutdown.

Example task

Bring asynchronous file imports into the host scheduler.
