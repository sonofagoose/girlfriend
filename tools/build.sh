#!/bin/sh
# Makes every page and picture from spec/instrument.toml, then checks that everything in the repository agrees with it.
# Needs Python 3.13 with shapely, and Node with Playwright. The 3D model's own pictures are made as model/README.md says.
set -e
cd "$(dirname "$0")/.."
page=$(mktemp --suffix=.html)
trap 'rm -f "$page"' EXIT
python3 tools/render.py "$page"
for drawing in drawings/*.js; do node "$drawing"; done
node tools/pdf.js "$page"
python3 tools/rendered.py drawings
python3 tools/check.py
