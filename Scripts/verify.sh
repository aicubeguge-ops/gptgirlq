#!/bin/bash
set -e
ROOT=$(mktemp -d ../move-XXXXXXXX)
cp -R Blender Models Textures "$ROOT"
blender -b -t 4 --factory-startup --python-exit-code 1 -P Scripts/check.py -- "$ROOT"
python Scripts/evidence.py
