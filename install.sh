#!/usr/bin/env bash
set -u

script_dir=$(cd "$(dirname "$0")" && pwd) || exit 1
sources=("$script_dir"/skills/skid "$script_dir"/skills/skid-*)
for source in "${sources[@]}"; do
  if [[ ! -f "$source/SKILL.md" ]]; then
    printf 'Missing skill at %s\n' "$source" >&2
    exit 1
  fi
done

if [[ ${1:-} == "--help" || ${1:-} == "-h" ]]; then
  printf 'Usage: bash install.sh [skill-root ...]\n'
  exit 0
fi

if [[ $# -eq 0 ]]; then
  set -- "$HOME/.agents/skills" \
    "${CLAUDE_CONFIG_DIR:-$HOME/.claude}/skills" \
    "${XDG_CONFIG_HOME:-$HOME/.config}/agents/skills"
fi

status=0
for skill_root in "$@"; do
  if [[ -z "$skill_root" ]]; then
    printf 'Supply a nonempty skill root.\n' >&2
    status=1
    continue
  fi
  if [[ "$skill_root" != /* ]]; then
    skill_root="$PWD/$skill_root"
  fi
  if ! mkdir -p "$skill_root"; then
    status=1
    continue
  fi
  for source in "${sources[@]}"; do
    destination="$skill_root/${source##*/}"
    if [[ -e "$destination" || -L "$destination" ]]; then
      printf 'Kept existing %s\n' "$destination"
      continue
    fi
    if ! mkdir "$destination"; then
      status=1
      continue
    fi
    if cp -R "$source/." "$destination"; then
      printf 'Installed %s\n' "$destination"
    else
      rm -rf "$destination"
      status=1
    fi
  done
done
exit "$status"
