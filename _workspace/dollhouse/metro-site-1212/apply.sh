#!/bin/bash
# The site's metronome redesigned (her 12 Dec 18:58; Director's note 18:59). Prepared and checked by the nightly run,
# not applied: drills.src.html had a877574 within 24 hours. Run from anywhere:  bash _workspace/dollhouse/metro-site-1212/apply.sh
set -e
cd "$(dirname "$0")/../../.."
W=_workspace/dollhouse/metro-site-1212
want=b66b1d333bdde9773d1dc7c716b63ebf   # drills.src.html at a877574, the file the change was tested on
have=$( (md5 -q drills.src.html 2>/dev/null) || md5sum drills.src.html | cut -d' ' -f1)
if [ "$have" != "$want" ]; then echo "drills.src.html changed since a877574: not applied (ask a rooms run to redo the patch)"; exit 1; fi
python3 $W/patch.py drills.src.html $W/metro-site.jsx --write
node --stack-size=8000 --max-old-space-size=4000 tools/precompile.js
git add drills.src.html drills.html drills.app.js
git commit -q -m "Dollhouse: the site's metronome redesigned (her 12 Dec 18:58): tempo as the hero with - and + (hold to repeat) and a thin slider; Time, Beat and Sound as three pills that open a small menu (a sheet on phones); one Start/Stop and a quiet Tap tempo; My voice opens the recorder below, its last circle reads \"and\"; English first unless the visitor chose Korean on this page; the address keeps site=1. The app's own metronome is unchanged."
echo "Applied: $(git log -1 --format=%h). Push when ready: git push"
