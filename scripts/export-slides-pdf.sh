#!/usr/bin/env bash
set -euo pipefail

if [[ $# -lt 1 ]]; then
  echo "Usage: $0 <path/to/slide-deck.md>" >&2
  exit 1
fi

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
INPUT_PATH="$1"
if [[ "$INPUT_PATH" != /* ]]; then
  INPUT_PATH="$ROOT_DIR/$INPUT_PATH"
fi

if [[ ! -f "$INPUT_PATH" ]]; then
  echo "Slide file not found: $INPUT_PATH" >&2
  exit 1
fi

MARP_BIN="${MARP_BIN:-$ROOT_DIR/.web-engine/slides-cli/node_modules/.bin/marp}"
DIST_DIR="$ROOT_DIR/slides/dist"
mkdir -p "$DIST_DIR"

BASE_NAME="$(basename "${INPUT_PATH%.md}")"
OUT_PDF="$DIST_DIR/${BASE_NAME}.pdf"

"$MARP_BIN" "$INPUT_PATH" \
  --theme-set "$ROOT_DIR/slides/themes/alba-tech.css" \
  --pdf \
  --allow-local-files \
  -o "$OUT_PDF"

echo "Exported PDF to $OUT_PDF"
