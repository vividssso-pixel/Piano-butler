#!/bin/bash
# Test build on a copy (out/); drills.src.html itself untouched:  bash _workspace/dollhouse/ear-site-1213/build.sh
set -e
cd "$(dirname "$0")"
mkdir -p out && cp ../../../drills.src.html out/drills.src.html
python3 patch.py out/drills.src.html --write
cd ../../.. && node --stack-size=8000 --max-old-space-size=4000 tools/precompile.js _workspace/dollhouse/ear-site-1213/out/drills.src.html _workspace/dollhouse/ear-site-1213/out/drills.html
