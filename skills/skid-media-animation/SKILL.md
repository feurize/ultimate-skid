---
name: skid-media-animation
description: "Transfer animated media. Use when an animated image, sprite sequence, or portable motion asset must preserve frame, loop, alpha, or disposal behavior."
---

# Transfer animated media

Start with the authorized animation and intended playback target. Honor read-only and plan-only scope.

## Workflow

1. Record frame durations, count, compositing or disposal, alpha, playback rate, repeat count, and last frame behavior.
2. Use host asset conventions. Preserve frame ordering and time units, and account for target format timing precision.
3. Verify rendered frames after partial redraws and across a loop boundary. Compare against representative backgrounds.
4. Exercise real playback through the destination, including pause, restart, or reverse only where specified.

## Acceptance

Report frame and loop evidence, measurable timing differences, and composite frame checks.

Example task

Convert a transparent animation while preserving its loop seam.
