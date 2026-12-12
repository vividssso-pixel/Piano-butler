#!/bin/bash
# The Butler's Metronome (her 12 Dec 20:53-21:02; Director's note 21:48), built on the dial (5c08df4, 1d6623e) and 9c53172.
# Prepared and checked by the rooms run, NOT applied (drills.src.html had a877574 on 12 Dec 07:57 UTC).
# Run THIS one only, not metro-dial-1212's or metro-site-1212's.   bash _workspace/dollhouse/butler-metro-1212/apply.sh
# The Metronome card in practise.html stays hidden (data-held) until her look.
set -e
cd "$(dirname "$0")/../../.."
W=_workspace/dollhouse/butler-metro-1212
want=b66b1d333bdde9773d1dc7c716b63ebf   # drills.src.html at a877574, the file the dial was tested on
have=$( (md5 -q drills.src.html 2>/dev/null) || md5sum drills.src.html | cut -d' ' -f1)
if [ "$have" != "$want" ]; then echo "drills.src.html changed since a877574: not applied (ask a rooms run to redo the patch)"; exit 1; fi
if [ -n "$(git status --porcelain drills.src.html drills.html drills.app.js)" ]; then echo "drills files have uncommitted changes: not applied"; exit 1; fi
python3 $W/make_all.py
python3 $W/patch.py drills.src.html $W/butler-metro-all.jsx --write
node --stack-size=8000 --max-old-space-size=4000 tools/precompile.js
git add drills.src.html drills.html drills.app.js
git commit -q -m "Dollhouse: The Butler's Metronome on the site (her 12 Dec 20:53-21:02): drills.html?tool=metronome&site=1 as a pocket watch on cream (thick navy ring, thin inner ring, 60 ticks, a watch bow, no needle), the original butler cameo above BPM, the number in Playfair Display at the dial's centre, the tempo word in italics; navy buttons and menus on cream, coral only for BPM and the beat dots; Start / Stop filled navy in spaced capitals; heading The Butler's Metronome / 버틀러의 메트로놈 (page title and card name stay Metronome). Includes the dial's menus, custom split and My voice and 9c53172's site-view fixes. The app's own metronome is unchanged." -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01LX8H5E1gZVFXwBzroH4eUz"
for f in .git/*.lock; do [ -f "$f" ] && mv "$f" ".git/stale-$(basename $f)-$(date +%s%N)"; done
echo "Applied: $(git log -1 --format=%h). Push when ready: git push"
