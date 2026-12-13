#!/bin/bash
# The site's Ear training keeps site=1 in the address (board, Dollhouse; found 12 Dec 21:00): one line in drills.src.html.
# Prepared and checked by the nightly rooms run (12 Dec 23:45 Sydney), NOT applied: drills.src.html had feab9be (The Butler's
# Metronome, applied 12 Dec) within 24 hours.   bash _workspace/dollhouse/ear-site-1213/apply.sh
# The Ear training card in practise.html stays hidden until her look.
set -e
cd "$(dirname "$0")/../../.."
W=_workspace/dollhouse/ear-site-1213
want=03beab14b1747c054feb365cc246ba2b   # drills.src.html at 4b916e9 (feab9be + the metronome fix d226292, applied 13 Dec 18:18 Sydney); re-tested 13 Dec nightly run
have=$( (md5 -q drills.src.html 2>/dev/null) || md5sum drills.src.html | cut -d' ' -f1)
if [ "$have" != "$want" ]; then echo "drills.src.html changed since 4b916e9: not applied (ask a rooms run to redo the patch)"; exit 1; fi
if [ -n "$(git status --porcelain drills.src.html drills.html drills.app.js)" ]; then echo "drills files have uncommitted changes: not applied"; exit 1; fi
python3 $W/patch.py drills.src.html --write
node --stack-size=8000 --max-old-space-size=4000 tools/precompile.js
js=$( (md5 -q drills.app.js 2>/dev/null) || md5sum drills.app.js | cut -d' ' -f1)
if [ "$js" != "1a8cfb7b5ef8dc2a7df5ab5c256f9198" ]; then echo "warning: drills.app.js differs from the tested build ($js); check before pushing"; fi
git add drills.src.html drills.html drills.app.js
git commit -q -m "Dollhouse: the site's Ear training keeps site=1 in the address (drills.html?drill=listen-sing&site=1 and the other levels): after a level pick, 한국어 or a reload it stays the site view, not the whole app. One line: the metronome's address line also covers SITE_EAR." -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01LX8H5E2omsKEnsCUU4CVrm"
for f in .git/*.lock; do [ -f "$f" ] && mv "$f" ".git/stale-$(basename $f)-$(date +%s%N)"; done
echo "Applied: $(git log -1 --format=%h). Push when ready: git push"
