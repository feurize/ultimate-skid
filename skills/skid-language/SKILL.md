---
name: skid-language
description: "Translate across languages. Use when a port crosses languages, runtimes, compilers, or numeric and serialization models."
---

# Translate across languages

Start with source contracts, destination runtime, and observable sample cases. Honor read-only and plan-only scope.

## Workflow

1. Map types, nullability, numbers, string indexing, errors, and ownership across both runtimes. Identify differences that reach callers.
2. Check overflow, integer division, rounding, encoding, timezone, iteration order, and native library defaults with target-language fixtures.
3. Reuse destination-native containers and error handling. Convert formats only where an externally visible contract requires the conversion.
4. Check synchronous versus asynchronous boundaries and cancellation, including cleanup after errors or early returns.

## Acceptance

Compare outputs for representative input, type boundaries, and malformed input. Record deliberate numeric or encoding differences.

Example task

Port a Java parser to Rust and keep its serialized output compatible.
