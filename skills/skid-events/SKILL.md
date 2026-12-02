---
name: skid-events
description: "Preserve event order. Use when callbacks, signals, observers, lifecycle handlers, or message dispatch must retain ordering and ownership."
---

# Preserve event order

Start with source and host event emitters, subscribers, and lifetimes. Honor read-only and plan-only scope.

## Workflow

1. Trace the order from input to final side effect. Distinguish queued, synchronous, cancelable, replayed, and consumed events.
2. Map each listener to a native host event and establish registration, disposal, thread, ownership, and reentrancy.
3. Handle any triggering item explicitly when a state change takes effect after a queue has already examined it.
4. Compare ordered traces on success, cancellation, replay, and teardown. Check that existing subscribers still see the expected sequence.

## Acceptance

Show event order and counts, including no duplicate delivery and cleanup after teardown.

Example task

Port an editor's selection-change and undo behavior.
