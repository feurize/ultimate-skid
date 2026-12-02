---
name: skid-config
description: "Migrate configuration and settings. Use when a port changes setting keys, values, defaults, precedence, validation, or stored preferences."
---

# Migrate configuration and settings

Start with old saved examples and the host settings model. Honor read-only and plan-only scope.

## Workflow

1. Inventory names, types, defaults, ranges, visibility rules, units, precedence, and persisted keys on both sides.
2. Read how the host loads missing, invalid, and future fields. Keep stable keys and types when they already represent the behavior.
3. Use existing migration or compatibility hooks for necessary changes. Make repeated reads and writes safe for older settings.
4. Check how default and customized values reach the real implementation and how each setting is displayed or documented.

## Acceptance

Round-trip old, absent, invalid, and new values. Check persistence and transitions between configured modes.

Example task

Port a filter threshold while preserving old preference files.
