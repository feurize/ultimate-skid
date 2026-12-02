# Web reproduction

## Identify the source and runtime

- Start from the user's repository, build output, or authorized site. Identify the framework, rendering mode, router, asset base paths, deployment assumptions, and runtime dependencies. Distinguish static assets, navigation, API routes, and data required for hydration.
- For an authorized archive or mirror, save the raw server HTML as the rebuild baseline. Keep script order, framework state, and server-rendered markup intact where hydration depends on them. Generate any necessary adjustments from that baseline.
- Inventory reachable assets from HTML, inline and external CSS, manifests, import maps, framework state, and runtime observations. Include responsive image attributes, preloads, fonts defined at runtime, sprites, posters, alternate media, lazy chunks, custom elements, worker scripts, and custom binary resources.
- Check real build manifests and bundler resolvers for dynamic imports and worker chunks. Check bootstrap globals, element prefixes, and registration order when custom elements remain undefined. Inspect the app's own configuration for viewport or quality-dependent media URLs. Prefer build tooling and structured parsing over matching minified code by name alone.

## Serve and rebuild

- Reuse the app's build and serving setup when available. For an authorized mirror, maintain a URL-to-path manifest and a rebuild command. Preserve meaningful query variants, fragments for references, and expected base paths. Parse `srcset` with a standards-aware parser so commas inside URLs survive.
- Generate portable local filenames while preserving the original fetch URL. Distinguish assets that differ by transformation or resolution. Strip fragments for fetch deduplication and avoid path collisions. Identify ambiguous file types from headers and signatures. Keep file changes within the output directory.
- Serve correct MIME types and request framing. Support byte ranges if media seeking needs them, then verify partial and unsatisfiable responses. Match framework data, asset optimizer, and route behavior before generic static-file or directory fallback.
- For live data the user controls, make required routes and origins explicit. Use local fixtures or an authorized origin for those routes. Keep credentials out of mirrored files and avoid forwarding browser credentials or state-changing requests from the reproduction to a source service by default.
- Make downloads and rebuilds repeatable. Avoid patching generated files by hand. If a compatibility patch is necessary, implement it in a reproducible build or serve step and record the reason. Provide a launch command or launcher that works from a cold start.

## Verify runtime behavior

| Check | Evidence |
| --- | --- |
| Startup and hydration | Cold load, expected rendered content and interactions, framework or component readiness, and preloader dismissal if applicable |
| Assets | Missing resources, console messages, image `naturalWidth`, responsive variants, and loaded fonts |
| Layout | Representative viewports, section bounds, overflow, and major geometry differences against an authorized reference |
| Scroll and animation | Real wheel or touch interaction, measured scroll position, animation or canvas frame changes, and expected media loads |
| Navigation | In-app navigation, direct open, refresh, and back or forward behavior where applicable |
| Media | Playback, seekable and buffered ranges, frame or time progression, and the intended source selected per viewport |
| Local operation | Successful launch, repeatable rebuild, and an explicit accounting of which requested flows depend on a live service |

Cross-check browser network logs with the resource timeline, server logs, or observable changes. Bound the checks to the requested pages and critical flows. Network logs may omit older entries, and workers may have separate timelines. Hard-reload with cache bypass after asset changes. Mark checks as verified, failing, or untested with supporting observations. For an authorized reproduction, target zero unexplained resource failures and console errors in tested flows.

## Diagnose gaps

- When responsive images fail, inspect all parsed candidates, query variants, generated paths, and the browser's chosen URL.
- When a lazy bundle fails, verify manifest coverage, quoted keys, base paths, worker loads, and cache state.
- When content appears without interactions, inspect hydration errors, script order, state data, custom-element registration, and unresolved API calls. Identify any dialog or overlay that intercepts input.
- When video plays but cannot seek, inspect range responses and the file's container. If a container remux is appropriate, preserve the streams and verify the resulting seek range.
- When a request hangs after headers, verify Content-Length, chunked framing, or connection close. Check whether a pending API request is holding up the application.
- When fixes appear to revert, check cache, which process owns the port, and whether a concurrent build overwrote generated outputs.
