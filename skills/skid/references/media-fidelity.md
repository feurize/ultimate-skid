# Media fidelity

## Choose what to preserve

Establish the requested output first. For an exact transfer of an available source, copy the bytes and compare checksums. For conversion, editing, or recreation, identify what has to match and what is meant to change. If only a reference is available, report perceptual fidelity and any assumptions about unseen or missing parts.

| Medium | Properties to check |
| --- | --- |
| Still images | Dimensions, framing, aspect ratio, orientation, crop, transparency, color space, and visible detail |
| Vector graphics | View box, geometry, paint, fonts, preserved editability, and rendered appearance at relevant sizes |
| Animated images | Frame count, delays, loop count, disposal, transparency, and first and last frames |
| Audio | Tracks, duration, channels, sample rate, loop points, loudness, clipping, and audible artifacts |
| Video | Tracks, duration, frame rate and timing, display aspect, orientation, color, audio sync, captions, and seeking |
| App and web media | Responsive variants, poster images, format support, fallback assets, load behavior, and playback in the host |

## Produce the asset

- Start from the highest-quality authorized source. Prefer lossless handling when the target supports it and the request calls for fidelity. For images or media that the user wants generated or edited, use the available media tools suited to the requested change.
- Inspect input properties with file-aware tools. Choose formats from compatibility and quality requirements. Remux when only the container needs to change and streams are compatible. Transcode to meet the requested target when needed.
- Keep variants distinct if their sizes, crops, encodings, or timing differ. Use the target's naming and asset pipeline. Preserve synchronization, cues, captions, and alpha when applicable.
- Preserve requested metadata and applicable rights notices. Check what metadata the conversion retains or drops and avoid including private metadata the user does not intend to share.
- Keep sources intact and use a repeatable conversion for multiple variants or repeated work. Record the source-to-output mapping when it matters to delivery.

## Verify the result

- Check the produced file directly. Use hashes for byte identity and metadata inspection for structural properties. Compare rendered pixels, representative frames, or audio playback for perceived fidelity.
- Inspect boundaries and transitions. Check the start, end, loop seam, seek behavior, and audio/video synchronization when relevant. For transparent images, view against representative backgrounds.
- Load the file through the destination app or website when that is part of the task. Exercise scale or viewport variants, fallback behavior, and the controls users actually use.
- Report material changes from conversion or reconstruction. State which properties were measured and which were judged visually or by listening.
