---
name: skid-api
description: "Port an API contract. Use when an existing service endpoint, library interface, request schema, or client API needs compatible behavior."
---

# Port an API contract

Start with source contract, intended clients, and safe local fixtures. Honor read-only and plan-only scope.

## Workflow

1. Record methods, parameters, variants, defaults, representations, success and error status, headers, and pagination where applicable.
2. Use sanitized examples for valid, partial, invalid, and unauthorized requests. Preserve access checks and side-effect boundaries.
3. Implement through existing route, validation, and persistence services. Keep retries, idempotency, and preexisting callers compatible.
4. Check wire or public API outputs and stored side effects for both versions. Declare expected variable fields such as timestamps.

## Acceptance

Return a request-response comparison and evidence for important error, authorization, and replay cases.

Example task

Reproduce invoice export API behavior inside our service.
