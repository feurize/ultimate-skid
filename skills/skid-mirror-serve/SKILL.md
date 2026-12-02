---
name: skid-mirror-serve
description: "Serve an authorized archive. Use when an owned or permitted web archive needs repeatable local hosting, paths, fixtures, or media range support."
---

# Serve an authorized archive

Start with authorized source files, permitted routes, and expected offline behavior. Honor read-only and plan-only scope.

## Workflow

1. Preserve the raw baseline and URL-to-file manifest. Make regeneration repeatable and keep output separate from source assets.
2. Prefer the host's framework server or existing static server. Preserve MIME, encoded paths, range handling, and route precedence.
3. Use fixtures for dynamic dependencies by default. Keep any authorized live integration explicitly scoped to needed routes and operations.
4. Check cold launch, direct routes, asset responses, 206 and 416 when applicable, and offline handling for documented flows.

## Acceptance

Return the launch command, route and asset evidence, and any flow that still depends on a live service.

Example task

Serve our archived product microsite from a local folder.
