#!/bin/bash
# The weekly practice sheet becomes the Practice Diary's "This week" page (her 19 Dec 2026 01:00).
#   bash _workspace/weekly-sheet-1219/apply.sh
# Run AFTER _workspace/copyright-line-1218/apply.sh: this kit is built on its result. Replaces five files (the page, its card on
# printables.html, the PDF, two pictures), one commit. Stops if a file is not the one it was made from; a second run changes nothing. It never pushes.
set -e
cd "$(dirname "$0")/../.."; K=_workspace/weekly-sheet-1219
m(){ md5sum "$1" 2>/dev/null | cut -d' ' -f1 || true; }; command -v md5sum >/dev/null || m(){ md5 -q "$1"; }
same(){ while read -r s f; do [ "$(m "$f")" = "$s" ] || { [ "$2" = quiet ] || echo "  differs: $f"; return 1; }; done < "$1"; }
F=$(awk '{print $2}' $K/md5-before.txt)
if same $K/md5-after.txt quiet; then echo "Already applied."; exit 0; fi
if same $K/md5-live-19dec.txt quiet; then echo "First run: bash _workspace/copyright-line-1218/apply.sh   then this one again. Nothing changed."; exit 1; fi
[ -z "$(git status --porcelain -- $F)" ] || { echo "STOP: some of the five files have uncommitted changes. Nothing changed."; exit 1; }
same $K/md5-before.txt || { echo "STOP: a file changed since this kit was made (19 Dec). Nothing changed."; exit 1; }
for f in $F; do cp "$K/out/$f" "$f"; done
same $K/md5-after.txt || { echo "STOP: a copied file is not the tested one; restore with: git checkout -- $F"; exit 1; }
git add -- $F
git commit -q -m "Library: the weekly practice sheet is the Practice Diary's own 'This week' page (her 19 Dec 01:00; kit _workspace/weekly-sheet-1219)" -- $F
for l in .git/*.lock; do [ -f "$l" ] && mv "$l" ".git/stale-$(basename $l)-$(date +%s)-$RANDOM"; done
echo "Applied and committed, $(git log -1 --format=%h). Next: git push"
