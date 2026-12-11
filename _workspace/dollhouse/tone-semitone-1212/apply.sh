#!/bin/bash
# Tone / semitone in the drills app's English (her 12 Dec 00:34). Built and checked by the nightly run on a copy; this applies it
# to drills.src.html, compiles drills.html and drills.app.js, and commits the three. Run from anywhere:
#   bash _workspace/dollhouse/tone-semitone-1212/apply.sh
# It stops without changing anything if drills.src.html is no longer the file the run tested (then a run re-checks it).
set -e; cd "$(dirname "$0")/../../.."
D=_workspace/dollhouse/tone-semitone-1212
md5f() { if command -v md5sum >/dev/null; then md5sum "$1" | cut -d' ' -f1; else md5 -q "$1"; fi; }
[ "$(md5f drills.src.html)" = "911bdf0505811dc051477cdf8de22012" ] || { echo "drills.src.html changed since the test (bf199e4): nothing done. Ask a run to re-check."; exit 1; }
[ -z "$(git status --porcelain drills.src.html drills.html drills.app.js)" ] || { echo "drills files have uncommitted changes: nothing done."; exit 1; }
python3 $D/transform.py drills.src.html
[ "$(md5f drills.src.html)" = "6a370ecd3fba817856b7d25a2b9d57db" ] || { git checkout -- drills.src.html; echo "result differs from the tested file: restored, nothing done."; exit 1; }
node --stack-size=8000 --max-old-space-size=3400 tools/precompile.js
F="drills.src.html drills.html drills.app.js"
git add $F && git commit -m "Dollhouse: tone and semitone in the app's English (her 12 Dec 00:34: \"훌 하프 말고 톤 세미톤으로 통일해줘\"), as the Handbook (p. 75) and Learn S1 say: step labels, drill and level names, instructions, feedback, book pages; W/H letters shown as T/S. Ids, data keys, storage keys, comments, search aliases, the Korean text and the whole-tone scale unchanged. List: _workspace/dollhouse/tone-semitone-1212.md" -- $F
for f in .git/*.lock; do [ -f "$f" ] && mv "$f" ".git/stale-$(basename $f)-$(date +%s%N)"; done; true
echo "Done. Now: git push"
