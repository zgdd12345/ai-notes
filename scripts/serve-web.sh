#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
QUARTZ_DIR="${QUARTZ_DIR:-$ROOT_DIR/.web-engine/quartz}"

"$ROOT_DIR/scripts/build-web.sh"
echo "Starting Quartz dev server (note: slides are served from built public/slides or rebuild via ./scripts/build-web.sh)..."
cd "$QUARTZ_DIR"
npx quartz build --serve
