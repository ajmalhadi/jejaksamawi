#!/bin/bash
# One-time setup for the Jejak Samawi content kit (posters + videos).
# Installs Python deps and registers the bundled fonts so cairosvg can find
# "Plus Jakarta Sans" by family name.
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"
ASSETS="${JS_ASSETS:-$HERE/../assets}"
pip install -q --break-system-packages pycairo cairosvg pillow numpy fonttools brotli 2>/dev/null \
  || pip install -q pycairo cairosvg pillow numpy fonttools brotli
mkdir -p "$HOME/.fonts"
cp "$ASSETS"/fonts/*.ttf "$HOME/.fonts/"
fc-cache -f >/dev/null 2>&1 || true
command -v ffmpeg >/dev/null || echo "WARNING: ffmpeg not found (needed for video)"
echo "Jejak Samawi kit ready. Assets: $ASSETS"
