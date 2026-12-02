# Companion skills

Use the host's discovery and activation capabilities for companion skills. The built-in Skid workflows are ready when optional companions cannot run.

## Use Superpowers

1. Search activated skills, the harness catalog, and any authorized project and user skill directories for `using-superpowers` and `brainstorming`. Check the source when identically named skills conflict.
2. Invoke `using-superpowers` when available. Use `brainstorming` for material design choices, ambiguous acceptance, or requests to brainstorm. For a clear, bounded change use the upstream workflow's quick path where it applies.
3. If a requested companion is missing, install only missing items from `obra/superpowers` in the authorized project or user scope. Select the actual harness and match its documented installation path. Preserve any existing copies.
4. When the harness lacks a skill installer or the task is read-only, import the relevant instructions from the official source for this session. Read linked resources only as needed. Continue with Skid if the upstream source cannot be reached, and identify any material gap.

For a writable project using Codex, the official source can be installed with:

```sh
npx skills add https://github.com/obra/superpowers --skill using-superpowers --skill brainstorming --agent codex --yes
```

Drop the flag for an installed companion. Substitute the actual harness for Codex and use the user scope only when authorized. If the installation is invisible to the current session, read the new local `SKILL.md` files directly.

Use `npx skills use obra/superpowers@using-superpowers` or `npx skills use obra/superpowers@brainstorming` to import without installing when the CLI supports `use`. Read the printed prompt and the referenced files in its temporary location. The [using-superpowers](https://github.com/obra/superpowers/blob/main/skills/using-superpowers/SKILL.md) and [brainstorming](https://github.com/obra/superpowers/blob/main/skills/brainstorming/SKILL.md) sources are also available directly.

## Find a missing capability

- Define the gap in the form of a task and target stack, such as “verify SSR hydration in SvelteKit” or “compare decoded gif frame disposal.” Check the built-in specialist catalog and the harness's installed skills first.
- Invoke `find-skills` when available. Otherwise use the [upstream search workflow](https://github.com/vercel-labs/skills/blob/main/skills/find-skills/SKILL.md) or a targeted `npx skills find <query>`. Use a keyword query for noninteractive runs.
- Inspect the best candidate's original `SKILL.md`, publisher, compatibility, and relevant scripts. Load or install it only where the user has authorized using it. Keep project sources, credentials, private URLs, and proprietary logs out of discovery queries.
- Check whether the candidate addresses the identified gap with less work than the built-in path. Keep the current scope and acceptance criteria across handoffs.
