---
name: skid-plugin
description: "Port an extension or mod. Use when a supported plugin, extension, integration hook, or original mod feature needs a host-native implementation."
---

# Port an extension or mod

Start with the supplied code and the destination extension API or loader. Honor read-only and plan-only scope.

## Workflow

1. Verify supported versions, mappings, manifest, entry points, lifecycle, and registration against the actual host version.
2. Find the module that already handles the behavior. Reuse existing settings, UI, event and update patterns.
3. Trace inputs, saved data, modes, activation, teardown, and compatibility with neighboring extensions.
4. Measure high-frequency handlers and verify load, disable, reload, and normal user invocation in the intended runtime.

## Acceptance

Identify version tested, activation and teardown evidence, settings round-trip, and impact on existing handlers.

Example task

Bring an original inventory sorting feature into our mod.
