---
name: skid-canvas
description: "Port canvas and graphics rendering. Use when a canvas, WebGL, shader, custom drawing, or real-time visualization needs fidelity."
---

# Port canvas and graphics rendering

Start with authorized graphics sources, assets, and representative render inputs. Honor read-only and plan-only scope.

## Workflow

1. Inventory render passes, coordinate spaces, dimensions, device pixel ratio, color, alpha, and resource ownership.
2. Reuse host render lifecycle and loaders. Preserve viewport changes, frame scheduling, device loss or disposal paths where supported.
3. Create deterministic inputs or seeded state for comparisons. Account for numeric and GPU differences with agreed tolerances.
4. Compare frame sequences and visible behavior at key coordinates and resolutions. Check input handling and lifecycle cleanup.

## Acceptance

Show representative frame evidence, rendering configuration, acceptable variance, and lifecycle results.

Example task

Port an original interactive waveform canvas to the new app.
