---
name: skid-parity
description: "Verify behavior across source and target. Use when the user needs verified parity, a regression comparison, or a report of remaining fidelity gaps."
---

# Verify behavior across source and target

Start with a pinned source baseline, target, and requirement inventory. Honor read-only and plan-only scope.

## Workflow

1. Choose an oracle for each requirement, such as exact bytes, structured equivalence, measured timing, or visual checkpoints.
2. Set expected normalization and tolerances before comparing. Keep meaningful ordering, errors, boundaries, and side effects in the comparison.
3. Exercise existing and new paths with representative, boundary, failure, and lifecycle cases. Keep raw evidence where meaningful.
4. Classify each result as matched, intentionally adapted, failing, or untested. Fix gaps and rerun affected checks.

## Acceptance

Return requirement IDs, actual observations, commands, and acceptance status. Do not infer parity from a passing build.

Example task

Compare outputs of an old CLI against its new host implementation.
