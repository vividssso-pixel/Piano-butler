#!/bin/bash
# The site's Ear training keeps site=1 in the address (board, Dollhouse; found 12 Dec 21:00): one line in drills.src.html.
# Prepared and checked by the nightly rooms run (12 Dec 23:45 Sydney), NOT applied: drills.src.html had feab9be (The Butler's
# Metronome, applied 12 Dec) within 24 hours.   bash _workspace/dollhouse/ear-site-1213/apply.sh
# The Ear training card in practise.html stays hidden until her look.
set -e
cd "$(dirname "$0")/../../.."
W=_workspace/dollhouse/ear-site-1213
want=1a1efe5eadf7579d997c442eb322cf61   # drills.src.html at feab9be, the file this was tested on
have=$( (md5 -q drills.src.html 2>/dev/null) || md5sum drills.src.html | cut -d' ' -f1)
if [ "$have" != "$want" ]; then echo "drills.src.html changed since feab9be: not applied (ask a rooms run to redo the patch)"; exit 1; fi
if [ -n "$(git status --porcelain drills.src.html drills.html drills.app.js)" ]; then echo "drills files have uncommitted changes: not applied"; exit 1; fi
python3 $W/patch.py drills.src.html --write
node --stack-size=8000 --max-old-space-size=4000 tools/precompile.js
js=$( (md5 -q drills.app.js 2>/dev/null) || md5sum drills.app.js | cut -d' ' -f1)
if [ "$js" != "4e333a03096d273475f9da7c3368478b" ]; then echo "warning: drills.app.js differs from the tested build ($js); check before pushing"; fi
git add drills.src.html drills.html drills.app.js
git commit -q -m "Dollhouse: the site's Ear training keeps site=1 in the address (drills.html?drill=listen-sing&site=1 and the other levels): after a level pick, 한국어 or a reload it stays the site view, not the whole app. One line: the metronome's address line also covers SITE_EAR." -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01LX8H5Dk6CLqqMXZ2xG4FAV"
for f in .git/*.lock; do [ -f "$f" ] && mv "$f" ".git/stale-$(basename $f)-$(date +%s%N)"; done
echo "Applied: $(git log -1 --format=%h). Push when ready: git push"
