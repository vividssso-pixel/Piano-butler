#!/bin/bash
# House rooms (feedback-inbox 14 Dec, for the Dollhouse): the Read & listen frame stops growing; the 15 Rhythm / Bars and time
# rooms show the Handbook's part and number, and the house floors follow the Handbook (RHYTHM 7 rooms, BARS AND TIME 8);
# hbr-n-T8 moved to its grade's place in the list. One commit of the three drills files.
#   bash _workspace/dollhouse/hb-rooms-1215/apply.sh      then push.
# Works on 277f242's drills.src.html (fae95812...) or on it with the Scale finder count applied (sf-from-1214, dbe37a0f...).
# If you want the Scale finder count too, run   bash _workspace/dollhouse/sf-from-1214/apply.sh   FIRST (it stops after this one).
set -e
cd "$(dirname "$0")/../../.."
K=_workspace/dollhouse/hb-rooms-1215
TRAILER="Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01LX8H5B1BiP8MhAVt8vbP2v"
m() { md5 -q "$1" 2>/dev/null || md5sum "$1" | cut -d' ' -f1; }
locks() { for f in .git/*.lock; do [ -f "$f" ] && mv "$f" ".git/stale-$(basename $f)-$(date +%s%N)"; done; true; }
[ -z "$(git status --porcelain drills.src.html drills.html drills.app.js)" ] || { echo "STOP: drills files have uncommitted changes"; exit 1; }
case "$(m drills.src.html)" in
  fae95812603949e79d43476aaf2d9b6f) SRC1=9f997bdf211913786f84c6daed12f844; APP1=616395ccb515d5503d7bd74069fb343c; HTML1=7a4371ac9caf9d93bb1e744caea5cfa1 ;;
  dbe37a0f6b8026ecbc8700cee168fd92) SRC1=72fe396ccb35b7cdcd36283dd152ce2d; APP1=75853c9f46141dd7c03c2c688f936238; HTML1=a893da5a772ecaa3df91edb7fe408152 ;;
  *) echo "STOP: drills.src.html is neither 277f242's nor 277f242's + the Scale finder count (already applied, or changed since): re-guard"; exit 1 ;;
esac
python3 $K/patch.py drills.src.html --write
[ "$(m drills.src.html)" = "$SRC1" ] || { echo "STOP: patched source differs from the tested one; restoring"; git show HEAD:drills.src.html > drills.src.html; exit 1; }
node --stack-size=8000 --max-old-space-size=4000 tools/precompile.js
[ "$(m drills.app.js)" = "$APP1" ] && [ "$(m drills.html)" = "$HTML1" ] || echo "NOTE: the build differs from the tested build; check the page before pushing"
git add drills.src.html drills.html drills.app.js
git commit -q -m "Dollhouse: house rooms follow the Handbook (feedback-inbox 14 Dec): the Read & listen frame in a room no longer grows by itself; the Rhythm and Bars and time rooms show the Handbook's part and number (Part II · Rhythm 1-7, Part III · Bars and time 1-8; were Part II · Time 1-12, Part III · Bars and repeats 1-3), and the house floors follow (RHYTHM 7 rooms, BARS AND TIME 8); Irregular time listed with its grade. Room ids and progress unchanged." -m "$TRAILER"
locks; git log -1 --format='Applied: %h %s' | cut -c1-120
