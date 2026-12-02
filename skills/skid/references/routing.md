# Specialist routing

Pick the most specific workflow that covers a material requirement. For example, use `skid-cli` for command behavior and `skid-parity` for a full side-by-side assessment. A small CLI change needs the focused command checks and the existing host tests.

## Evidence

- `skid-inventory` — Inventory source behavior. Use when the source is large, incomplete, described in prose, or spread across repositories.
- `skid-parity` — Verify behavior across source and target. Use when the user needs verified parity, a regression comparison, or a report of remaining fidelity gaps.
- `skid-release` — Deliver a reproducible port. Use when a port or authorized archive is ready for clean build, setup verification, and handoff.

## Code

- `skid-module` — Port an existing module. Use when a source subroutine, feature, library module, or setting must fit an existing destination owner.
- `skid-language` — Translate across languages. Use when a port crosses languages, runtimes, compilers, or numeric and serialization models.
- `skid-framework` — Adapt framework integration. Use when the same feature must run under a different framework, architecture, runtime version, or extension mechanism.
- `skid-api` — Port an API contract. Use when an existing service endpoint, library interface, request schema, or client API needs compatible behavior.
- `skid-cli` — Port a command-line interface. Use when an existing command, flag, subcommand, or scripting contract is being moved into a different CLI.
- `skid-config` — Migrate configuration and settings. Use when a port changes setting keys, values, defaults, precedence, validation, or stored preferences.
- `skid-state` — Migrate state and storage. Use when data created by the source or earlier destination versions must remain usable after a port.
- `skid-events` — Preserve event order. Use when callbacks, signals, observers, lifecycle handlers, or message dispatch must retain ordering and ownership.
- `skid-timing` — Preserve timing and numeric behavior. Use when the feature depends on clock selection, tick units, interpolation, randomness, or thresholds.
- `skid-protocol` — Port an owned protocol. Use when an authorized client or service needs to preserve a documented wire format or message exchange.
- `skid-concurrency` — Preserve concurrency guarantees. Use when jobs, queues, worker threads, cancellation, or retries must keep the same user-visible guarantees.
- `skid-plugin` — Port an extension or mod. Use when a supported plugin, extension, integration hook, or original mod feature needs a host-native implementation.
- `skid-component` — Port a UI component. Use when an owned component or requested interaction must fit a destination design system and state model.
- `skid-compat` — Check platform and version compatibility. Use when a feature needs to work across host versions, operating systems, devices, or capability differences.

## Web

- `skid-web` — Reproduce a website workflow. Use when an authorized site archive or web application needs its real browsing flows restored in a destination stack.
- `skid-hydration` — Restore hydration and runtime startup. Use when a page renders but client interactions, islands, custom elements, or lazy runtime initialization fail.
- `skid-web-assets` — Inventory and migrate web assets. Use when images, CSS, fonts, worker modules, responsive candidates, or lazy chunks are missing in a site port.
- `skid-navigation` — Port navigation and URL state. Use when routes, deep links, router transitions, filters in URLs, or browser history need matching behavior.
- `skid-motion` — Port UI motion and gestures. Use when a scroll animation, gesture, interaction transition, or timeline needs source-matched motion.
- `skid-canvas` — Port canvas and graphics rendering. Use when a canvas, WebGL, shader, custom drawing, or real-time visualization needs fidelity.
- `skid-mirror-serve` — Serve an authorized archive. Use when an owned or permitted web archive needs repeatable local hosting, paths, fixtures, or media range support.

## Media

- `skid-media-images` — Transfer and compare raster images. Use when a raster image must be copied, converted, or matched in the host asset pipeline.
- `skid-media-vector` — Port vector graphics. Use when an authorized SVG, diagram, vector icon, or graphic needs editable geometry or consistent rendering.
- `skid-media-audio` — Transfer and compare audio. Use when an audio asset or loop must keep playback behavior after conversion or integration.
- `skid-media-video` — Transfer and compare video. Use when video conversion, alternate sources, captions, seek behavior, or synchronization must be preserved.
- `skid-media-animation` — Transfer animated media. Use when an animated image, sprite sequence, or portable motion asset must preserve frame, loop, alpha, or disposal behavior.

## Standalone references

- [Code ports](code-ports.md) covers destination ownership, lifecycle, queues, and settings.
- [Web reproduction](web-reproduction.md) covers authorized source discovery, serving, and runtime checks.
- [Media fidelity](media-fidelity.md) covers byte, decoded, and perceptual comparisons.
- [Evidence](evidence.md) covers acceptance levels, cases, and how to report gaps.
