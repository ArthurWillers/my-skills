#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TARGET_DIR="${SKILLS_DIR:-$HOME/.agents/skills}"

mkdir -p "$TARGET_DIR"

# Remove symlinks de nomes antigos das skills renomeadas
for old in design-craft webscraping-expert humanizer-pt-br; do
  [[ -L "$TARGET_DIR/$old" ]] && rm "$TARGET_DIR/$old"
done

# O launcher da design precisa ser executável
[[ -f "$REPO_DIR/design/scripts/design" ]] && chmod +x "$REPO_DIR/design/scripts/design"

for dir in "$REPO_DIR"/*/; do
  name="$(basename "$dir")"
  [[ -f "$dir/SKILL.md" ]] || continue
  ln -sfn "${dir%/}" "$TARGET_DIR/$name"
  echo "linked: $TARGET_DIR/$name -> ${dir%/}"
done
