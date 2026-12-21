#!/bin/bash
# G5 series fix, both copies (Director's note 21 Dec 14:30; her 14:27 "고쳐줘"). Run from anywhere:
#   bash _workspace/g5-series-1221/apply.sh
set -e
cd "$(dirname "$0")/../.."
K=_workspace/g5-series-1221
D=G5/data_g5_1.js; P=G5/piano-repertoire_g5.html
D0=a2d413df7749d82083d6debf7d8abf82; D1=f342b53b35b2aebaa069257902423d2d   # whole data file, before / after
P0=d595e9a85e3ce10d0b73f70e59e30cd4; P1=b8d5d982db260e43121ac91720fd8f5e   # the page's DATA_G5 block + <noscript> list, before / after
md() { md5 -q "$1" 2>/dev/null || md5sum "$1" | cut -d' ' -f1; }
dm=$(md $D); pm=$(python3 $K/block-md5.py $P)
if [ "$dm" = "$D1" ] && [ "$pm" = "$P1" ]; then echo "Already applied."; exit 0; fi
[ -z "$(git status --porcelain -- $D $P)" ] || { echo "STOP: $D or $P has uncommitted changes."; exit 1; }
[ "$dm" = "$D0" ] || { echo "STOP: $D is not the file this kit was made for (md5 $dm)."; exit 1; }
[ "$pm" = "$P0" ] || { echo "STOP: the piece data in $P changed since this kit was made (md5 $pm)."; exit 1; }
python3 $K/patch.py .
[ "$(md $D)" = "$D1" ] && [ "$(python3 $K/block-md5.py $P)" = "$P1" ] || { echo "STOP: result is not the tested one; nothing committed. Undo with: git checkout -- $D $P"; exit 1; }
git add -- $D $P
git commit -q -m "Library (kit g5-series-1221, the Director's note 21 Dec 14:30; her 14:27): G5 series from the 2026 Piano Syllabus: BENJAMIN March and EAGLES Pastorale AustAnth (p. 67, Australian anthology); the eight duets Manual (p. 68, 'must be selected from the following Manual Lists'), Moszkowski [Primo or Secondo], Cornick Ringing the changes [Secondo]; data_g5_1.js and the page's inline copy in step (168 pieces, lists A41 B33 C38 D48 Collab 8 unchanged)" -- $D $P
for f in .git/*.lock; do [ -f "$f" ] && mv "$f" ".git/stale-$(basename $f)-$(date +%s%N)"; done
echo "Done: $(git log -1 --format='%h') . Now: git push"
