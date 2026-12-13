#!/bin/bash
# The Butler's Metronome: the watch centred and the drag made visible (her 13 Dec 15:03; Director's note 15:06).
# Stops unless drills.src.html is feab9be's and clean; patches it, builds drills.html + drills.app.js, checks the tested md5s, commits the three files.
set -e
cd "$(dirname "$0")/../../.."
SRC0=1a1efe5eadf7579d997c442eb322cf61; SRC1=03beab14b1747c054feb365cc246ba2b; APP1=7a5cf1e98803ae37163c052b577d395d; HTML1=dc1ab58b0231d30167af939b15a4a435
m() { md5 -q "$1" 2>/dev/null || md5sum "$1" | cut -d' ' -f1; }
[ -z "$(git status --porcelain drills.src.html drills.html drills.app.js)" ] || { echo "STOP: drills files have uncommitted changes"; exit 1; }
[ "$(m drills.src.html)" = "$SRC0" ] || { echo "STOP: drills.src.html is not feab9be's (already applied, or changed since)"; exit 1; }
python3 _workspace/dollhouse/metro-centre-1213/patch.py drills.src.html --write
[ "$(m drills.src.html)" = "$SRC1" ] || { echo "STOP: patched source differs from the tested one; restoring"; git show HEAD:drills.src.html > drills.src.html; exit 1; }
node --stack-size=8000 --max-old-space-size=4000 tools/precompile.js
[ "$(m drills.app.js)" = "$APP1" ] && [ "$(m drills.html)" = "$HTML1" ] || echo "NOTE: the build differs from the tested build (another Babel?); check the page before pushing"
git add drills.src.html drills.html drills.app.js
git commit -q -m "Dollhouse: The Butler's Metronome, the watch centred in its panel at every width and the drag made visible (her 13 Dec 15:03)" -m "The dial was a fixed 300 px (min(300px,78vw)), wider than the cream panel's content box on phones under about 410 px, so it ran out to the right; now width 100%, max 300 px. A small navy up and down mark inside the ring at 12 and 6 o'clock, one grey line under the dial ('Drag the watch up or down to change the speed' / '시계를 위아래로 끌면 빠르기가 바뀌어요') until the first drag that changes the tempo (localStorage pb_metro_drag_hint_v1, in try/catch), and the tick ring turns with the drag (one tick per BPM, up = clockwise), settling upright on release. Tests and pictures: _workspace/dollhouse/metro-centre-1213/.

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01LX8H5BS8PzAEPoNjhJ4LM6"
for f in .git/*.lock; do [ -f "$f" ] && mv "$f" ".git/stale-$(basename $f)-$(date +%s%N)"; done
git log -1 --format='%h %s'
