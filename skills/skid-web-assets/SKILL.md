---
name: skid-web-assets
description: "Inventory and migrate web assets. Use when images, CSS, fonts, worker modules, responsive candidates, or lazy chunks are missing in a site port."
---

# Inventory and migrate web assets

Start with authorized HTML, manifest, application sources, and browser traces. Honor read-only and plan-only scope.

## Workflow

1. Collect referenced assets from parsed HTML and CSS, component state, import maps, and build manifests. Inspect runtime-only traffic.
2. Preserve meaningful URL queries, encoded paths, fragment references, and asset variants. Keep a manifest of source, local path, and hash.
3. Use the destination bundler and asset pipeline. Check base paths, dynamic imports, workers, MIME types, and collisions.
4. Test cold and warm views, lazy loads, image candidate selection, and the source and destination font metrics where important.

## Acceptance

Report unresolved assets, original paths, local paths, and successful loads by tested viewport.

Example task

Recover responsive cover images and a lazy gallery module.
