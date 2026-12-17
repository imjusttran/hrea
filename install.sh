#!/usr/bin/env bash
set -euo pipefail

TARGET="${1:-antigravity}"
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

install_to() {
  local dest="$1"
  mkdir -p "$dest"
  cp "$ROOT/SKILL.md" "$ROOT/bundle.md" "$dest/"
  rm -rf "$dest/references" "$dest/adapters"
  cp -R "$ROOT/references" "$ROOT/adapters" "$dest/"
  echo "Installed /hrea -> $dest"
}

case "$TARGET" in
  antigravity) install_to "$HOME/.gemini/config/skills/hrea" ;;
  claude)      install_to "$HOME/.claude/skills/hrea" ;;
  codex)       install_to "$HOME/.codex/skills/hrea" ;;
  all)
    install_to "$HOME/.gemini/config/skills/hrea"
    install_to "$HOME/.claude/skills/hrea"
    install_to "$HOME/.codex/skills/hrea"
    ;;
  *)
    echo "Usage: $0 [antigravity|claude|codex|all]" >&2
    exit 1
    ;;
esac
