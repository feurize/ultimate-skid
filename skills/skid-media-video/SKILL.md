---
name: skid-media-video
description: "Transfer and compare video. Use when video conversion, alternate sources, captions, seek behavior, or synchronization must be preserved."
---

# Transfer and compare video

Start with authorized video input and target container, codec, or player. Honor read-only and plan-only scope.

## Workflow

1. Record streams, resolution, display aspect, timestamps, frame rate mode, color, orientation, captions, and audio alignment.
2. Remux compatible streams when the destination only needs a container change. Preserve timestamps and track metadata during conversion.
3. Check playback startup, selected alternate version, forward and reverse seeking, caption timing, and behavior near the final frame.
4. Compare stream metadata, decoded frames, duration, and sync at representative time points and across the target player.

## Acceptance

Report measured properties, seek behavior, track coverage, and differences caused by conversion.

Example task

Migrate owned product videos with chapters, subtitles, and reliable seeking.
