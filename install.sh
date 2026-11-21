#!/usr/bin/env bash
# Symlink every skill dir into ~/.claude/skills. Reversible: ./install.sh --uninstall
set -euo pipefail
root="$(cd "$(dirname "$0")" && pwd)"
dest="${CLAUDE_SKILLS_DIR:-$HOME/.claude/skills}"
mkdir -p "$dest"
for d in "$root"/skills/*/*/; do
  name="$(basename "$d")"
  if [[ "${1:-}" == "--uninstall" ]]; then
    [[ -L "$dest/$name" ]] && rm "$dest/$name" && echo "removed $name"
  else
    ln -sfn "${d%/}" "$dest/$name" && echo "linked $name"
  fi
done
