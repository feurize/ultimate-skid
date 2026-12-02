---
name: skid-compat
description: "Check platform and version compatibility. Use when a feature needs to work across host versions, operating systems, devices, or capability differences."
---

# Check platform and version compatibility

Start with supported matrix, source assumptions, and known target constraints. Honor read-only and plan-only scope.

## Workflow

1. Identify supported versions, feature flags, platform restrictions, path and encoding conventions, and dependency contracts.
2. Prefer feature detection or existing compatibility layers where the host uses them. Preserve default behavior on prior versions.
3. Exercise representative oldest and newest supported versions and known edge platforms when available.
4. Record untested combinations separately. Trace fallback selection and behavior through the real entry point.

## Acceptance

Return a platform matrix with tested commands, expected fallbacks, observed results, and unverified cells.

Example task

Keep a port compatible with the host's two supported runtime versions.
