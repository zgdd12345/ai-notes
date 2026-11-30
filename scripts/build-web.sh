#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
QUARTZ_DIR="${QUARTZ_DIR:-$ROOT_DIR/.web-engine/quartz}"

"$ROOT_DIR/scripts/sync-content.sh"
(cd "$QUARTZ_DIR" && npx quartz build)
OUT_PUBLIC="$QUARTZ_DIR/public" "$ROOT_DIR/scripts/build-slides.sh"

echo "Full static site ready at $QUARTZ_DIR/public"
