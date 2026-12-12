#!/bin/bash
# Test build of The Butler's Metronome on a copy (out/), drills.src.html itself untouched:  bash _workspace/dollhouse/butler-metro-1212/build.sh
set -e
cd "$(dirname "$0")"
python3 make_all.py
mkdir -p out && cp ../../../drills.src.html out/drills.src.html
python3 patch.py out/drills.src.html butler-metro-all.jsx --write
cd ../../.. && node --stack-size=8000 --max-old-space-size=4000 tools/precompile.js _workspace/dollhouse/butler-metro-1212/out/drills.src.html _workspace/dollhouse/butler-metro-1212/out/drills.html
