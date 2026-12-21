#!/bin/bash
# G6 duets into the Collaboration tab, as G5 (nightly rooms run 22 Dec 2026). Run from anywhere:
#   bash _workspace/g6-duets-1222/apply.sh
set -e
cd "$(dirname "$0")/../.."
K=_workspace/g6-duets-1222
P=G6/piano-repertoire_g6.html; D=G6/data_g6_comp.js
P0=622c7300211ea366152eb83484c67246; P1=a17b56679b12d128fed1a8e02e8b1ca3   # the page's DATA_G6 block + <noscript> list, before / after
D0=4e1edc7cedef0dde7b6400a18b3cd94d; D1=3bfbdae2e5676ac7a5114c7c7801e038   # whole data file, before / after
md() { md5 -q "$1" 2>/dev/null || md5sum "$1" | cut -d' ' -f1; }
pm=$(python3 $K/block-md5.py $P); dm=$(md $D)
if [ "$pm" = "$P1" ] && [ "$dm" = "$D1" ]; then echo "Already applied."; exit 0; fi
[ -z "$(git status --porcelain -- $P $D)" ] || { echo "STOP: $P or $D has uncommitted changes."; exit 1; }
[ "$pm" = "$P0" ] || { echo "STOP: the piece data in $P changed since this kit was made (md5 $pm)."; exit 1; }
[ "$dm" = "$D0" ] || { echo "STOP: $D is not the file this kit was made for (md5 $dm)."; exit 1; }
python3 $K/patch.py .
[ "$(python3 $K/block-md5.py $P)" = "$P1" ] && [ "$(md $D)" = "$D1" ] || { echo "STOP: result is not the tested one; nothing committed. Undo with: git checkout -- $P $D"; exit 1; }
git add -- $P $D
git commit -q -m "Library (kit g6-duets-1222, nightly rooms run 22 Dec): G6 duets in the Collaboration tab, as G5: the nine collaborative duets 'l' Collab, series Manual (2026 Piano Syllabus p. 70, 'must be selected from the following Manual Lists'); were List C / List D with series Collab, so the tab counted 0 and the solo List C / D showed duets. Page DATA_G6 + noscript (C 37 -> 33, D 47 -> 42, Collab 9) and data_g6_comp.js in step; 160 pieces; titles and parts unchanged" -- $P $D
for f in .git/*.lock; do [ -f "$f" ] && mv "$f" ".git/stale-$(basename $f)-$(date +%s%N)"; done
echo "Done: $(git log -1 --format='%h') . Now: git push"
