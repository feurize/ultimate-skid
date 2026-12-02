---
name: skid-cli
description: "Port a command-line interface. Use when an existing command, flag, subcommand, or scripting contract is being moved into a different CLI."
---

# Port a command-line interface

Start with source and host CLI entry points and named input cases. Honor read-only and plan-only scope.

## Workflow

1. Capture argument order, flags, defaults, configuration precedence, stdin behavior, working directory, and supported platforms.
2. Record stdout, stderr, exit status, output formatting, and effects on files for accepted and malformed invocations.
3. Extend the existing command where it owns the behavior. Preserve legacy invocations and add new options at the host's normal parser boundary.
4. Verify both interactive and piped use when relevant, including empty input, Unicode, and invocation outside the project root.

## Acceptance

Compare exact exit status and output bytes for cases with stable outputs. Explain any declared normalization.

Example task

Add the external JSON output mode to our existing list command.
