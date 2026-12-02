---
name: skid-timing
description: "Preserve timing and numeric behavior. Use when the feature depends on clock selection, tick units, interpolation, randomness, or thresholds."
---

# Preserve timing and numeric behavior

Start with source formulas and host clocks or schedulers. Honor read-only and plan-only scope.

## Workflow

1. Record exact units, clock type, sampling points, branch order, strict boundaries, and rounding.
2. Translate math using host conventions. Preserve when randomness is sampled and how values reset across lifecycle changes.
3. Use an injected or controlled clock if the host already supports one. Exercise irregular intervals and steady-state timing.
4. Check edge values, backward clock assumptions, pauses, reset, and long-running drift where they affect behavior.

## Acceptance

Compare timed traces, state at thresholds, and boundary outputs. State clock and tolerance used.

Example task

Port a debounce mode from frame counts to elapsed time.
