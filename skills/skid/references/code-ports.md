# Code ports

## Inspect the destination and source

- Confirm language, dependency versions, build targets, runtime, and platform conventions. For game mods, check loader, game version, mappings, and the mapped signature at the actual call site.
- Read two or three neighboring implementations for a medium or large port. Identify naming, imports, setting types, registration, defaults, persistence, enable/disable behavior, null handling, and how public entry points reach internal logic.
- Compare existing and incoming behavior by responsibility. Follow the call chain when order matters. Record settings with type, units, default, bounds, activation, visibility, and stored name.
- Record predicates and early returns in execution order. Capture strict versus inclusive comparisons, clamps, rounding, interpolation, angle or time normalization, squared distances, overflow, and integer division when applicable.
- Trace clock choice, ticks versus milliseconds, per-call versus per-frame randomness, state transitions, reset paths, and what users observe on retries, concurrent operations, or partial failures. Use source traces, fixtures, or focused worked examples.
- Label a source discrepancy as an intentional quirk, confirmed defect, or destination-specific difference. Preserve observable behavior by default. Explain each material correction or constraint and check that the intended effect remains.

## Integrate through the existing owner

- Preserve stable setting keys, types, and defaults unless the user requests a change. If a schema change is necessary, handle prior persisted values and test a round trip.
- Reuse host libraries for domain math, timing, parsing, networking, and rendering where they match semantics. Verify all callers before broadening a shared helper.
- Finish each mode end to end. Include activation, execution, visibility, persistence, lifecycle, and cleanup. Respect host event cancellation and thread ownership.
- Use small methods and straightforward control flow. Comment unusual formulas, timing dependencies, or compatibility choices. Match host formatting and comment density.
- For library ports, check public types, errors, null handling, and compatibility with existing callers. For CLIs, check arguments, configuration precedence, stdout and stderr, exit codes, and repeated invocation. For services, check contract, state consistency, concurrency, and restart behavior.

## Hooks, queues, and event order

Before adding or editing a hook, verify:

1. The exact behavior that requires the hook and why existing extension points cannot satisfy it.
2. The real call site, version-correct signature, and ordering relative to events, buffers, rendering, and cancellation.
3. The thread, owner, lifetime, reentrancy, and effect on other consumers.
4. Cleanup and failure paths and the smallest patch that preserves the contract.

For event, message, or packet workflows in the user's code, trace capture, eligibility, dispatch, buffering, and release in actual order. Identify which component owns each item. If a queue sees an item before a handler changes state, verify the fate of that triggering item explicitly. Confirm whether replay re-enters handlers and test for duplicates, reordering, and re-buffering. Verify cleanup on disable, disconnect, environment change, and error wherever those lifecycle events exist.

## Check coverage

For medium and large ports, summarize the source behavior and destination evidence. Use statuses such as Already present, Improved, Added, Adapted, or Blocked. Include the affected file or the evidence for the blocker.

Exercise inclusive and exclusive boundaries, defaults and customized settings, retry or cleanup paths, and ordinary call sites when relevant. Check performance where code runs per frame, per tick, per packet, or in a hot loop. Use the host's build and appropriate existing tests, and only report checks that ran.
