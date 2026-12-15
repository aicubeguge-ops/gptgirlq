#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
export PYTHONDONTWRITEBYTECODE=1
g++ -O3 -ffast-math -fopenmp Scripts/render.cpp -o ../render
for i in 1 2 3 4; do
 python Scripts/form.py "$i"
 cp ../rt.pkl "../s$i.pkl"
 case $i in
  1|4) python Scripts/photos.py "$i" 2;;
  2) python Scripts/photos.py 2 0; python Scripts/portraits.py 2;;
  3) python Scripts/photos.py 3 0; python Scripts/anatomy.py 3;;
 esac
done
python Scripts/form.py 5 high
python Scripts/photos.py 5 0 ../high
python Scripts/atlas.py
for i in s1 s2 s3 s4 s5 rt high; do
 blender -b -t 4 --factory-startup --python-exit-code 1 -P Scripts/blend.py -- "$i"
done
python Scripts/stills.py
python Scripts/inspection.py 5
bash Scripts/video.sh
bash Scripts/verify.sh
blender -b -t 4 --factory-startup --python-exit-code 1 -P Scripts/cycles.py
python Scripts/gltf.py
python Scripts/craft.py 5
blender -b -t 3 --factory-startup --python-exit-code 1 -P Scripts/audit.py
blender -b -t 3 --factory-startup --python-exit-code 1 -P Scripts/motion_check.py
python Scripts/surface_report.py
python Scripts/feature.py 5
blender -b -t 3 --factory-startup --python-exit-code 1 -P Scripts/clearance.py
