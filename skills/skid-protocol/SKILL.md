---
name: skid-protocol
description: "Port an owned protocol. Use when an authorized client or service needs to preserve a documented wire format or message exchange."
---

# Port an owned protocol

Start with protocol docs, sanitized local captures, and controlled test peers. Honor read-only and plan-only scope.

## Workflow

1. Inventory framing, message identifiers, field types, endianness, version negotiation, and normal sequence rules.
2. Trace ordinary receive, decode, queue, delivery, and close paths. Verify where malformed input gets rejected.
3. Integrate with the host's serializer, transport and bounds checks. Use synthetic or sanitized fixtures for routine compatibility work.
4. Exercise partial reads, reconnection, graceful closure, and supported version differences against a local fixture or test peer.

## Acceptance

Compare representative byte frames and observable message ordering. Record intentionally unsupported variants.

Example task

Port our binary telemetry format to an existing desktop client.
