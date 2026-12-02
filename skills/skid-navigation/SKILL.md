---
name: skid-navigation
description: "Port navigation and URL state. Use when routes, deep links, router transitions, filters in URLs, or browser history need matching behavior."
---

# Port navigation and URL state

Start with source route behavior and the destination router. Honor read-only and plan-only scope.

## Workflow

1. Record direct URLs, encoded parameters, query defaults, redirects, scroll behavior, and permission gates.
2. Map routes to host-native routing. Preserve URL serialization for externally visible contracts and existing bookmarks.
3. Exercise client transitions, back and forward, reload, invalid links, and direct entry. Check cancellation during slow routing.
4. Verify expected history entries, restored filters, and UI state after reload and navigation.

## Acceptance

Return a route matrix with URL, action, history result, and rendered state.

Example task

Port catalog filters with shareable URLs and history support.
