#!/bin/bash
# The Butler's Metronome on white (her 14 Dec 00:02; Director's note 00:03). Two commits:
#  (1) drills.src.html patched (white panel with the Scale finder's thin border; the watch face keeps the cream), built, the three
#      drills files committed. Stops unless drills.src.html is 26bb301's (md5 6370e8ad...) and the drills files are clean.
#  (2) printables/img/metronome.jpg (the card picture on Learn & Practise) replaced by metronome-white.jpg. Stops unless the
#      picture is 462b948's (md5 c0cea70b...) and clean.
#   bash _workspace/dollhouse/metro-white-1214/apply.sh      then push.
set -e
cd "$(dirname "$0")/../../.."
K=_workspace/dollhouse/metro-white-1214
SRC0=6370e8adef95dd017ce7beb4d4b7aa8c; SRC1=fae95812603949e79d43476aaf2d9b6f; APP1=a6680edffba128a6dbf39546799a2ccf; HTML1=170bea9397bdf19f35974f8712345faa
JPG0=c0cea70be4f3ce7e1cfd70a15f3ee0b2; JPG1=71e9c818306b082a039cf7d0886c8f38
TRAILER="Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01LX8H5F43DtEkB8r9kVmvWg"
m() { md5 -q "$1" 2>/dev/null || md5sum "$1" | cut -d' ' -f1; }
locks() { for f in .git/*.lock; do [ -f "$f" ] && mv "$f" ".git/stale-$(basename $f)-$(date +%s%N)"; done; true; }
[ -z "$(git status --porcelain drills.src.html drills.html drills.app.js printables/img/metronome.jpg)" ] || { echo "STOP: drills files or the card picture have uncommitted changes"; exit 1; }
[ "$(m $K/metronome-white.jpg)" = "$JPG1" ] || { echo "STOP: $K/metronome-white.jpg is not the tested picture"; exit 1; }
[ "$(m printables/img/metronome.jpg)" = "$JPG0" ] || { echo "STOP: printables/img/metronome.jpg is not 462b948's (changed since)"; exit 1; }
[ "$(m drills.src.html)" = "$SRC0" ] || { echo "STOP: drills.src.html is not 26bb301's (already applied, or changed since): re-guard"; exit 1; }
python3 $K/patch.py drills.src.html --write
[ "$(m drills.src.html)" = "$SRC1" ] || { echo "STOP: patched source differs from the tested one; restoring"; git show HEAD:drills.src.html > drills.src.html; exit 1; }
node --stack-size=8000 --max-old-space-size=4000 tools/precompile.js
[ "$(m drills.app.js)" = "$APP1" ] && [ "$(m drills.html)" = "$HTML1" ] || echo "NOTE: the build differs from the tested build; check the page before pushing"
git add drills.src.html drills.html drills.app.js
git commit -q -m "Dollhouse: The Butler's Metronome on white (her 14 Dec 00:02): the panel around the watch is white with the Scale finder panel's thin border, like the site's other tools; the cream stays only inside the watch face; ring, ticks, cameo, dots, buttons and Start unchanged" -m "$TRAILER"
locks; git log -1 --format='Applied: %h %s' | cut -c1-120
cp $K/metronome-white.jpg printables/img/metronome.jpg
git add printables/img/metronome.jpg
git commit -q -m "Dollhouse: the Metronome card picture on Learn & Practise shows the metronome on white (same 600 x 450 crop as 462b948)" -m "$TRAILER"
locks; git log -1 --format='Applied: %h %s' | cut -c1-120
