#!/bin/bash
# The site's metronome as a dial (her 12 Dec 18:58-19:06; Director's notes 18:59, 19:25). Prepared and checked by the rooms run,
# not applied: drills.src.html is inside the January plan task's 24 hours (bf199e4, until 12 Dec 20:52 Sydney).
# It includes everything of 9c53172 (metro-site-1212): run THIS one, not that one.   bash _workspace/dollhouse/metro-dial-1212/apply.sh
set -e
cd "$(dirname "$0")/../../.."
W=_workspace/dollhouse/metro-dial-1212
want=b66b1d333bdde9773d1dc7c716b63ebf   # drills.src.html at a877574, the file the dial was tested on
have=$( (md5 -q drills.src.html 2>/dev/null) || md5sum drills.src.html | cut -d' ' -f1)
if [ "$have" != "$want" ]; then echo "drills.src.html changed since a877574: not applied (ask a rooms run to redo the patch)"; exit 1; fi
if [ -n "$(git status --porcelain drills.src.html drills.html drills.app.js)" ]; then echo "drills files have uncommitted changes: not applied"; exit 1; fi
python3 $W/make_all.py
python3 $W/patch.py drills.src.html $W/metro-dial-all.jsx --write
node --stack-size=8000 --max-old-space-size=4000 tools/precompile.js
git add drills.src.html drills.html drills.app.js
git commit -q -m "Dollhouse: the site's metronome as a dial (her 12 Dec 18:58-19:06): a still navy ring on cream, BPM in coral, the tempo large, the Italian word in italics; a faint pendulum needle that swings in time and never touches the ring, its weight high when slow and low when fast; beat dots (only the sounding one red); -1, Tap, +1 (hold to repeat); three pills with menus (time signature; the split of each beat: even, dotted and swing, groups, custom with loud / normal / silent pulses; click or voice, My voice opens the recorder); one navy Start/Stop. Includes 9c53172's site-view fixes. The app's own metronome is unchanged."
for f in .git/*.lock; do [ -f "$f" ] && mv "$f" ".git/stale-$(basename $f)-$(date +%s%N)"; done
echo "Applied: $(git log -1 --format=%h). Push when ready: git push"
