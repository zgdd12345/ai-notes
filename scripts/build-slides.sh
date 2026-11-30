#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
OUT_PUBLIC="${OUT_PUBLIC:-$ROOT_DIR/.web-engine/quartz/public}"
SLIDES_OUT="$OUT_PUBLIC/slides"
MARP_BIN="${MARP_BIN:-$ROOT_DIR/.web-engine/slides-cli/node_modules/.bin/marp}"

if [[ ! -x "$MARP_BIN" ]]; then
  echo "marp CLI not found at $MARP_BIN" >&2
  exit 1
fi

mkdir -p "$SLIDES_OUT"

shopt -s nullglob
DECKS=("$ROOT_DIR"/slides/machine-learning/*.md "$ROOT_DIR"/slides/deep-learning/*.md "$ROOT_DIR"/slides/llm/*.md "$ROOT_DIR"/slides/agent-harness/*.md)

if [[ ${#DECKS[@]} -eq 0 ]]; then
  echo "No Marp slide decks found."
  exit 0
fi

for deck in "${DECKS[@]}"; do
  if [[ ! -s "$deck" || "$deck" == *.html.md ]]; then
    continue
  fi
  rel="${deck#"$ROOT_DIR/slides/"}"
  out_html="$SLIDES_OUT/${rel%.md}.html"
  mkdir -p "$(dirname "$out_html")"
  "$MARP_BIN" "$deck" \
    --theme-set "$ROOT_DIR/slides/themes/alba-tech.css" \
    --html \
    --allow-local-files \
    -o "$out_html"
done

# Mirror local assets referenced by slide decks into OUT_PUBLIC at their exact relative paths
# so unslugified asset URLs in Marp HTML resolve alongside Quartz's slugified assets.
ROOT_DIR="$ROOT_DIR" OUT_PUBLIC="$OUT_PUBLIC" node - <<'NODE'
const fs = require("fs");
const path = require("path");

const rootDir = process.env.ROOT_DIR;
const outPublic = process.env.OUT_PUBLIC;
const slidesRoot = path.join(rootDir, "slides");

function walk(dir) {
  const results = [];
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) {
      if (entry.name !== "themes" && entry.name !== "dist") results.push(...walk(full));
    } else if (entry.name.endsWith(".md") && entry.name !== "index.md") {
      results.push(full);
    }
  }
  return results;
}

const imgRe = /!\[[^\]]*\]\(([^)]+)\)/g;
for (const mdFile of walk(slidesRoot)) {
  const content = fs.readFileSync(mdFile, "utf8");
  let match;
  while ((match = imgRe.exec(content)) !== null) {
    const rawTarget = match[1].trim().split(/\s+/)[0];
    if (/^https?:\/\//.test(rawTarget)) continue;
    const decoded = decodeURIComponent(rawTarget);
    const absSrc = path.resolve(path.dirname(mdFile), decoded);
    if (!fs.existsSync(absSrc) || !absSrc.startsWith(rootDir + path.sep)) continue;
    const relFromRoot = path.relative(rootDir, absSrc);
    const absDest = path.join(outPublic, relFromRoot);
    fs.mkdirSync(path.dirname(absDest), { recursive: true });
    fs.copyFileSync(absSrc, absDest);
  }
}
NODE

echo "Built ${#DECKS[@]} slide deck(s) into $SLIDES_OUT"
