#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
QUARTZ_DIR="${QUARTZ_DIR:-$ROOT_DIR/.web-engine/quartz}"

if [[ ! -d "$QUARTZ_DIR" ]]; then
  echo "Quartz directory not found at $QUARTZ_DIR" >&2
  exit 1
fi

mkdir -p "$QUARTZ_DIR/content"

rsync -a --delete \
  --exclude='.git' \
  --exclude='.obsidian' \
  --exclude='.venv' \
  --exclude='.web-engine' \
  --exclude='.github' \
  --exclude='.DS_Store' \
  --exclude='scripts' \
  --exclude='slides' \
  --exclude='templates' \
  --exclude='public' \
  --exclude='README.md' \
  --exclude='AGENTS.md' \
  --exclude='CLAUDE.md' \
  "$ROOT_DIR/" "$QUARTZ_DIR/content/"

cp "$ROOT_DIR/scripts/quartz/quartz.config.ts" "$QUARTZ_DIR/quartz.config.ts"
cp "$ROOT_DIR/scripts/quartz/quartz.layout.ts" "$QUARTZ_DIR/quartz.layout.ts"

echo "Synced vault content and Quartz config into $QUARTZ_DIR"
