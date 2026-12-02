---
name: skid-media-audio
description: "Transfer and compare audio. Use when an audio asset or loop must keep playback behavior after conversion or integration."
---

# Transfer and compare audio

Start with an authorized source file and target playback requirements. Honor read-only and plan-only scope.

## Workflow

1. Inventory decoded duration, sample rate, channels, codec, loudness, clipping peaks, cue points, and loop boundaries.
2. Use lossless copying or remuxing when compatible. Convert only the properties required by the destination or request.
3. Preserve track and cue identities. Check any intentional channel mapping, normalization, and encoder delay in the host player.
4. Listen at representative time points and the loop seam. Compare waveform or sample data when exact fidelity matters.

## Acceptance

Report verified track properties, playback checks, and intentional conversion differences.

Example task

Bring a sound loop into an app without adding a seam.
