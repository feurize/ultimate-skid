# Ultimate Skid

Skid is an [Agent Skills](https://agentskills.io/specification) package for porting features into existing codebases and reproducing software behavior. It focuses on code and websites and includes workflows for images, audio, video, and animation.

## Install globally with npx

Install from the [skills.sh pack](https://www.skills.sh/p/8OtDQYE4EAwqBRyw) with Node.js 22.20 or later:

```sh
npx skills add https://skills.sh/p/8OtDQYE4EAwqBRyw --global --all
```

To install from a local checkout or extracted copy, run this from the package directory:

```sh
npx skills add ./skills/skid --global --all
```

To install directly from GitHub:

```sh
npx skills add feurize/ultimate-skid --global --all
```

If the repository is private, use a machine that already has access through Git, GitHub CLI, or SSH. The global option installs for your user account across projects. The [CLI reference](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) documents supported agents, private repositories, and installation options.

## Install manually

Extract or clone this repository, then run the script for your platform from the repository directory. The scripts copy the complete skill and its references to user-level skill directories.

**macOS and Linux**

```sh
bash ./install.sh
```

**Windows PowerShell**

```powershell
.\install.ps1
```

The defaults target the shared `~/.agents/skills` directory, Claude Code's personal skills directory, and the shared skills directory under `~/.config/agents/skills`. The scripts respect `CLAUDE_CONFIG_DIR` and `XDG_CONFIG_HOME` when set. Recent Codex, Gemini CLI, and OpenCode versions read the first shared directory. For a client that uses another location, pass its documented skill root:

```sh
bash ./install.sh "$HOME/.cursor/skills"
```

```powershell
.\install.ps1 -SkillRoot "$HOME/.cursor/skills"
```

The scripts preserve any existing `skid` installation. To switch versions manually, move the old `skid` folder to a backup outside the client's skills directory, then run the installer again.

## Use

Ask your agent to use **skid**. Give it a source repository, snippet, description, website, or media file and tell it what the result should preserve. You can also copy the complete `skills/skid` folder to a client that accepts Agent Skills folders. Cloud clients may require adding the skill to that account separately.

- [Codex skills](https://developers.openai.com/codex/skills)
- [Claude Code skills](https://code.claude.com/docs/en/skills)
- [Gemini CLI skills](https://geminicli.com/docs/cli/skills/)
- [OpenCode skills](https://opencode.ai/docs/skills/)
