#!/bin/bash
# G4 Australian anthology rows on the page (nightly rooms run 22 Dec 2026). Run from anywhere:
#   bash _workspace/g4-anthology-1222/apply.sh
set -e
cd "$(dirname "$0")/../.."
K=_workspace/g4-anthology-1222
P=G4/piano-repertoire_g4.html; D=G4/data_g4.js
P0=bee0d37a45e1c3bf09f3f8507e7214fd; P1=f54b30d52766787dc4eee765715da64b   # the page's DATA_G4 block, before / after
D0=3b4e937656b438dbb922a227305c1683                                         # G4/data_g4.js (read, not changed)
md() { md5 -q "$1" 2>/dev/null || md5sum "$1" | cut -d' ' -f1; }
pm=$(python3 $K/block-md5.py $P)
if [ "$pm" = "$P1" ]; then echo "Already applied."; exit 0; fi
[ -z "$(git status --porcelain -- $P)" ] || { echo "STOP: $P has uncommitted changes."; exit 1; }
[ "$pm" = "$P0" ] || { echo "STOP: the piece data in $P changed since this kit was made (md5 $pm)."; exit 1; }
[ "$(md $D)" = "$D0" ] || { echo "STOP: $D is not the file this kit was made for."; exit 1; }
python3 $K/patch.py .
[ "$(python3 $K/block-md5.py $P)" = "$P1" ] || { echo "STOP: result is not the tested one; nothing committed. Undo with: git checkout -- $P"; exit 1; }
git add -- $P
git commit -q -m "Library (kit g4-anthology-1222, nightly rooms run 22 Dec): G4 page lists the three Australian anthology pieces in List C (2026 Piano Syllabus p. 64: EDWARDS Emily's song, JUN YU The puppet, LEEK As you like it), as G4/data_g4.js and the page's own noscript list already do; List C 53 -> 56, 156 pieces; data lines only" -- $P
for f in .git/*.lock; do [ -f "$f" ] && mv "$f" ".git/stale-$(basename $f)-$(date +%s%N)"; done
echo "Done: $(git log -1 --format='%h') . Now: git push"
