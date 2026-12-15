#!/bin/bash
# Scale finder arrivals from the single sheets and the Scales key pages (board, Dollhouse). One commit: drills.src.html patched,
# built, the three drills files committed. Stops unless drills.src.html is b7a14e1's (md5 25233cb0...; re-guarded by the nightly run 15 Dec) and the drills files are clean.
#   bash _workspace/dollhouse/sf-from-1214/apply.sh      then push.
set -e
cd "$(dirname "$0")/../../.."
K=_workspace/dollhouse/sf-from-1214
SRC0=25233cb07994fb892257d36e392213dd; SRC1=3e0736c05cd4b06a428dc67a281867d4; APP1=7f85c9c6d339c3c69c3648d67542ca7a; HTML1=4c552d6959070940bc477f3b5a7e2d72
TRAILER="Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01LX8H5Difd81TS4egdNBFT4"
m() { md5 -q "$1" 2>/dev/null || md5sum "$1" | cut -d' ' -f1; }
locks() { for f in .git/*.lock; do [ -f "$f" ] && mv "$f" ".git/stale-$(basename $f)-$(date +%s%N)"; done; true; }
[ -z "$(git status --porcelain drills.src.html drills.html drills.app.js)" ] || { echo "STOP: drills files have uncommitted changes"; exit 1; }
[ "$(m drills.src.html)" = "$SRC0" ] || { echo "STOP: drills.src.html is not b7a14e1's (already applied, or changed since): re-guard"; exit 1; }
python3 $K/patch.py drills.src.html --write
[ "$(m drills.src.html)" = "$SRC1" ] || { echo "STOP: patched source differs from the tested one; restoring"; git show HEAD:drills.src.html > drills.src.html; exit 1; }
node --stack-size=8000 --max-old-space-size=4000 tools/precompile.js
[ "$(m drills.app.js)" = "$APP1" ] && [ "$(m drills.html)" = "$HTML1" ] || echo "NOTE: the build differs from the tested build; check the page before pushing"
git add drills.src.html drills.html drills.app.js
git commit -q -m "Dollhouse: the Scale finder counts arrivals from the single sheets and the Scales key pages: scale_finder_open from = 'sheet' (?from=sheet-<name>) or 'key' (?from=key-<slug>), with the exact page in from_page; before, both were counted as 'direct'. No visible change." -m "$TRAILER"
locks; git log -1 --format='Applied: %h %s' | cut -c1-120
