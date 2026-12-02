---
name: skid-media-images
description: "Transfer and compare raster images. Use when a raster image must be copied, converted, or matched in the host asset pipeline."
---

# Transfer and compare raster images

Start with an available source file or visual reference and target size or format. Honor read-only and plan-only scope.

## Workflow

1. Record dimensions, orientation, aspect, crop, alpha, palette or color profile, and intended display background.
2. Use byte transfer for identical files. For conversion, select a target format and keep or intentionally transform the required properties.
3. Maintain responsive variants separately. Check transparent edges and interpolation at actual display sizes.
4. Compare hashes for exact transfers, decoded pixels for lossless conversion, or visual checkpoints for reconstruction.

## Acceptance

Return source and output properties, comparison method, and any color or crop differences.

Example task

Move transparent icons into our image pipeline without changing their edges.
