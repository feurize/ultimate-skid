---
name: skid-motion
description: "Port UI motion and gestures. Use when a scroll animation, gesture, interaction transition, or timeline needs source-matched motion."
---

# Port UI motion and gestures

Start with source movement traces and target platform interaction model. Honor read-only and plan-only scope.

## Workflow

1. Measure duration, easing, input mapping, coordinate space, trigger thresholds, interruptions, and rest states.
2. Use the host's transition or animation runtime. Translate units and sampling semantics and preserve reduced-motion behavior.
3. Check real wheel, touch, or keyboard interactions and layout effects. Verify cleanup and cancellation on navigation or disable.
4. Compare motion at start, intermediate checkpoints, end, and reverse when supported. Measure missed frames only where relevant.

## Acceptance

Report representative measurements and visible differences under named devices or viewport settings.

Example task

Bring a scroll-linked header transition into our app.
