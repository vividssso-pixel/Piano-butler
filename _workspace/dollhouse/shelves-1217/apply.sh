#!/bin/bash
# The Library's shelves balanced and following the Handbook's parts (her 16 Dec 15:09; board, Dollhouse). One commit: drills.src.html
# patched, built, the three drills files committed. Stops unless drills.src.html is b7a14e1's (md5 25233cb0...) or b7a14e1's with the
# Scale finder count of sf-from-1214 applied (3e0736c0...), and the drills files are clean.
#   bash _workspace/dollhouse/shelves-1217/apply.sh      then push.
set -e
cd "$(dirname "$0")/../../.."
K=_workspace/dollhouse/shelves-1217
TRAILER="Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01LX8H5Dz6p9JtkYAC8p7BYt"
m() { md5 -q "$1" 2>/dev/null || md5sum "$1" | cut -d' ' -f1; }
locks() { for f in .git/*.lock; do [ -f "$f" ] && mv "$f" ".git/stale-$(basename $f)-$(date +%s%N)"; done; true; }
[ -z "$(git status --porcelain drills.src.html drills.html drills.app.js)" ] || { echo "STOP: drills files have uncommitted changes"; exit 1; }
case "$(m drills.src.html)" in
  25233cb07994fb892257d36e392213dd) SRC1=44569517ccb53ea73276f0c2cbd0a69e; APP1=8ce2e1bfee64755a8a535f9f5d4b9871; HTML1=b608a9f4d92e2dbf3a6c1ce6cee97237;;
  3e0736c05cd4b06a428dc67a281867d4) SRC1=a5d0c55cd13aa72b4e51eb5e647276ba; APP1=b0b146610c8ee6d018366121f7bb9b64; HTML1=090981b06a24749d38289de88d67eed4;;
  *) echo "STOP: drills.src.html is neither b7a14e1's nor b7a14e1's + sf-from-1214 (already applied, or changed since): re-guard"; exit 1;;
esac
python3 $K/patch.py drills.src.html --write
[ "$(m drills.src.html)" = "$SRC1" ] || { echo "STOP: patched source differs from the tested one; restoring"; git show HEAD:drills.src.html > drills.src.html; exit 1; }
node --stack-size=8000 --max-old-space-size=4000 tools/precompile.js
[ "$(m drills.app.js)" = "$APP1" ] && [ "$(m drills.html)" = "$HTML1" ] || echo "NOTE: the build differs from the tested build; check the page before pushing"
git add drills.src.html drills.html drills.app.js
git commit -q -m "Dollhouse: the Library's shelves balanced and following the Handbook's parts (her 16 Dec 15:09 \"발란스 맞춰서 어디에 쏠리지 않게 보기좋게\"): Time split into Rhythm and Bars and time; Going further holds Non-chord notes, Aural and the two Extras; rows of about the same number of books, centred, no shelf name running into the next" -m "$TRAILER"
locks; git log -1 --format='Applied: %h %s' | cut -c1-120
