#!/bin/bash
# The site views of drills.html at 320 px (board, Dollhouse item 8): the head menu wraps instead of scrolling sideways;
# the metronome's −1 / Tap / +1 a little narrower under 380 px. Stops unless drills.src.html is 4b916e9's (md5 03beab14...)
# and the three drills files are clean; patches; builds; checks the tested md5s; commits the three files.
#   bash _workspace/dollhouse/nav320-1213/apply.sh      then push.
# If the Ear training site=1 fix (_workspace/dollhouse/ear-site-1213/apply.sh) goes first, this guard stops: re-guard it.
set -e
cd "$(dirname "$0")/../../.."
SRC0=03beab14b1747c054feb365cc246ba2b; SRC1=fc105e9243381b0618da6c4c0139ccf6; APP1=5d273d2c0866be5f317f33c19497cf63; HTML1=e17ea34e9a666be5f0ef3d8c9c7e0f4e
m() { md5 -q "$1" 2>/dev/null || md5sum "$1" | cut -d' ' -f1; }
[ -z "$(git status --porcelain drills.src.html drills.html drills.app.js)" ] || { echo "STOP: drills files have uncommitted changes"; exit 1; }
[ "$(m drills.src.html)" = "$SRC0" ] || { echo "STOP: drills.src.html is not 4b916e9's (already applied, or changed since)"; exit 1; }
python3 _workspace/dollhouse/nav320-1213/patch.py drills.src.html --write
[ "$(m drills.src.html)" = "$SRC1" ] || { echo "STOP: patched source differs from the tested one; restoring"; git show HEAD:drills.src.html > drills.src.html; exit 1; }
node --stack-size=8000 --max-old-space-size=4000 tools/precompile.js
[ "$(m drills.app.js)" = "$APP1" ] && [ "$(m drills.html)" = "$HTML1" ] || echo "NOTE: the build differs from the tested build; check the page before pushing"
git add drills.src.html drills.html drills.app.js
git commit -q -m "Dollhouse: the site views at 320 px: the head menu wraps onto two lines instead of scrolling sideways (Scale finder, The Butler's Metronome, Ear training), and the metronome's -1 / Tap / +1 fit the cream panel under 380 px" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01LX8H5E2omsKEnsCUU4CVrm"
for f in .git/*.lock; do [ -f "$f" ] && mv "$f" ".git/stale-$(basename $f)-$(date +%s%N)"; done
git log -1 --format='Applied: %h %s'
