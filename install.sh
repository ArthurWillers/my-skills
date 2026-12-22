#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TARGET_DIR="${SKILLS_DIR:-$HOME/.agents/skills}"

mkdir -p "$TARGET_DIR"

for dir in "$REPO_DIR"/*/; do
  name="$(basename "$dir")"
  [[ -f "$dir/SKILL.md" ]] || continue
  ln -sfn "${dir%/}" "$TARGET_DIR/$name"
  echo "linked: $TARGET_DIR/$name -> ${dir%/}"
done
