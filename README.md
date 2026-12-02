# Ultimate Skid

30 [Agent Skills](https://agentskills.io/specification) for porting existing behavior into your own code. Start with [`skid`](skills/skid/SKILL.md) or load the specialist that owns the task. The suite covers code, websites, media, and evidence-based verification.

## Install globally

Install all 30 via the [skills.sh pack](https://www.skills.sh/p/8OtDQYE4EAwqBRyw) with Node.js 22.20 or later:

```sh
npx skills add https://skills.sh/p/8OtDQYE4EAwqBRyw --global --all
```

From a local checkout or extracted copy:

```sh
npx skills add ./skills --global --all
```

From the private GitHub repository, using your existing GitHub access:

```sh
npx skills add feurize/ultimate-skid --global --all
```

Use `--skill skid-cli --agent codex --global` in place of `--global --all` for a focused install. Global installs apply to your user account on that machine. See [skills CLI options](https://github.com/vercel-labs/skills/blob/main/docs/commands.md).

## Manual installation

| Platform | Command |
| --- | --- |
| macOS and Linux | `bash ./install.sh` |
| Windows PowerShell | `.\install.ps1` |

Both scripts copy the complete suite. They default to your shared `~/.agents/skills`, Claude Code personal skills, and the shared skills directory under `~/.config/agents/skills`. They respect `CLAUDE_CONFIG_DIR` and `XDG_CONFIG_HOME`.

For custom roots, use `bash ./install.sh "$HOME/.cursor/skills"` or `.\install.ps1 -SkillRoot "$HOME/.cursor/skills"`. The scripts preserve existing skill folders. To upgrade a manual install, move the old folders outside the client's skills directory before rerunning. You can also copy individual `skills/<name>` folders into a compatible client's directory.

## Pick a skill

| Area | Skill | Purpose |
| --- | --- | --- |
| Entry | [`skid`](skills/skid/SKILL.md) | Route scope, integrate with the host, and verify |
| Evidence | [`skid-inventory`](skills/skid-inventory/SKILL.md) | Inventory source behavior |
| Code | [`skid-module`](skills/skid-module/SKILL.md) | Port an existing module |
| Code | [`skid-language`](skills/skid-language/SKILL.md) | Translate across languages |
| Code | [`skid-framework`](skills/skid-framework/SKILL.md) | Adapt framework integration |
| Code | [`skid-api`](skills/skid-api/SKILL.md) | Port an API contract |
| Code | [`skid-cli`](skills/skid-cli/SKILL.md) | Port a command-line interface |
| Code | [`skid-config`](skills/skid-config/SKILL.md) | Migrate configuration and settings |
| Code | [`skid-state`](skills/skid-state/SKILL.md) | Migrate state and storage |
| Code | [`skid-events`](skills/skid-events/SKILL.md) | Preserve event order |
| Code | [`skid-timing`](skills/skid-timing/SKILL.md) | Preserve timing and numeric behavior |
| Code | [`skid-protocol`](skills/skid-protocol/SKILL.md) | Port an owned protocol |
| Code | [`skid-concurrency`](skills/skid-concurrency/SKILL.md) | Preserve concurrency guarantees |
| Code | [`skid-plugin`](skills/skid-plugin/SKILL.md) | Port an extension or mod |
| Code | [`skid-component`](skills/skid-component/SKILL.md) | Port a UI component |
| Code | [`skid-compat`](skills/skid-compat/SKILL.md) | Check platform and version compatibility |
| Web | [`skid-web`](skills/skid-web/SKILL.md) | Reproduce a website workflow |
| Web | [`skid-hydration`](skills/skid-hydration/SKILL.md) | Restore hydration and runtime startup |
| Web | [`skid-web-assets`](skills/skid-web-assets/SKILL.md) | Inventory and migrate web assets |
| Web | [`skid-navigation`](skills/skid-navigation/SKILL.md) | Port navigation and URL state |
| Web | [`skid-motion`](skills/skid-motion/SKILL.md) | Port UI motion and gestures |
| Web | [`skid-canvas`](skills/skid-canvas/SKILL.md) | Port canvas and graphics rendering |
| Web | [`skid-mirror-serve`](skills/skid-mirror-serve/SKILL.md) | Serve an authorized archive |
| Media | [`skid-media-images`](skills/skid-media-images/SKILL.md) | Transfer and compare raster images |
| Media | [`skid-media-vector`](skills/skid-media-vector/SKILL.md) | Port vector graphics |
| Media | [`skid-media-audio`](skills/skid-media-audio/SKILL.md) | Transfer and compare audio |
| Media | [`skid-media-video`](skills/skid-media-video/SKILL.md) | Transfer and compare video |
| Media | [`skid-media-animation`](skills/skid-media-animation/SKILL.md) | Transfer animated media |
| Evidence | [`skid-parity`](skills/skid-parity/SKILL.md) | Verify behavior across source and target |
| Evidence | [`skid-release`](skills/skid-release/SKILL.md) | Deliver a reproducible port |

For example, “Use skid to port the existing importer into our CLI. Preserve error codes, saved configuration, and empty-input behavior.”

## Companion skills

Skid can find additional skills for uncovered requirements and load `using-superpowers` and `brainstorming`. For missing companions, it can install the official skills or import their instructions for this session. See the [companion workflow](skills/skid/references/companion-skills.md).

## Verify

Python 3.10 or later runs the optional tools:

```sh
python3 tools/skid.py check
python3 tools/skid.py compare-files source.png destination.png
python3 tools/skid.py compare-cli --source '["python3", "old.py"]' \
  --target '["python3", "new.py"]' --cases cases.json
```

A CLI case file contains named cases with optional string `args` and `stdin` fields:

```json
[
  {"name": "normal", "args": ["--format", "json"], "stdin": "example\n"},
  {"name": "empty", "stdin": ""}
]
```

The comparison checks exit code and raw stdout and stderr bytes. It reports output size and digests for mismatched streams. Use trusted commands and disposable fixture data. To run the repository tests, use `python3 -m unittest discover -s tests`.

[Ponytail](https://github.com/DietrichGebert/ponytail/blob/main/skills/ponytail/SKILL.md) informed the reuse-first implementation order. [Caveman](https://github.com/JuliusBrussee/caveman/blob/main/skills/caveman/SKILL.md) informed concise reports that retain exact technical evidence.
