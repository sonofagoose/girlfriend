#!/bin/sh
# Makes everything from spec/instrument.toml, then checks that the whole repository agrees with it.
#
# Needs Python 3.13 with shapely, and Node with Playwright. If a size, a shape or a colour of the 3D model has changed, the model is built,
# weighed, tested and photographed again first, which takes two minutes and three more things (model/README.md says where they come from):
#   CAD=the 3D tool's command   MODEL=a folder for the 3D page   PYTHON=a Python that has fontTools, if python3 has not
set -e
cd "$(dirname "$0")/.."
page=$(mktemp --suffix=.html)
trap 'rm -f "$page"' EXIT
if ! python3 tools/model.py; then
  if [ -n "$CAD" ] && [ -n "$MODEL" ]; then "${PYTHON:-python3}" tools/model.py "$CAD" "$MODEL"; else echo "Built without it, since CAD and MODEL are not given: the check will say so."; fi
fi
python3 tools/render.py "$page"
printf '%s\n' drawings/*.js | xargs -P 3 -n 1 node
node tools/pdf.js "$page"
python3 tools/rendered.py drawings
python3 tools/check.py
