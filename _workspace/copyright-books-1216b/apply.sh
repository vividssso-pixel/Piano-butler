#!/bin/bash
# Her 16 Dec 00:10 copyright line (claude/decision-copyright-line-2026-12-16.md) in the two
# activity books the live app links (drills PB_BOOKS rg / pg), with a PLAIN zero in "2026".
# Use this kit, not _workspace/copyright-books-1216 (16003f6), whose PDFs print "2Ø26"
# (Atkinson Hyperlegible's slashed zero; see 88fec4c). Works from either starting point:
# the old books, or the books after 16003f6's apply.sh. Run from the repo root:
#   bash _workspace/copyright-books-1216b/apply.sh
set -e
cd "$(git rev-parse --show-toplevel)"
K=_workspace/copyright-books-1216b
A=books/pitch-games.pdf; B=books/rhythm-activities-games.pdf
m() { md5 -q "$1" 2>/dev/null || md5sum "$1" | cut -d' ' -f1; }
if [ "$(m $A)" = 9ceca0b0bbfc5866fdec578eeb443ddd ] && [ "$(m $B)" = b6de110e1af7d12db0be924bd7231453 ]; then echo "Already applied."; exit 0; fi
OLD="$(m $A) $(m $B)"
case "$OLD" in
  "8dd578bd0cd0f4d3885aef49048b6aba b324ae4c7d0dc2e805d616d3a51eed73") FROM="the old books";;
  "013e7cad547171856f0545c1d628b79c 242e9af0de1d83289d29e0880a377f70") FROM="16003f6's books (slashed zero)";;
  *) echo "STOP: the books are neither the old files nor 16003f6's ($OLD). Nothing changed."; exit 1;;
esac
[ -z "$(git status --porcelain -- $A $B)" ] || { echo "STOP: uncommitted changes in the books. Nothing changed."; exit 1; }
[ "$(m $K/out/pitch-games.pdf)" = 9ceca0b0bbfc5866fdec578eeb443ddd ] && [ "$(m $K/out/rhythm-activities-games.pdf)" = b6de110e1af7d12db0be924bd7231453 ] || { echo "STOP: the kit's out/ files changed. Nothing changed."; exit 1; }
cp $K/out/pitch-games.pdf $A; cp $K/out/rhythm-activities-games.pdf $B
# The local shelf copy of the rhythm book (not committed) is the same old file: replace it, keep the old one.
S="Claude outputs/Books - latest/3 Activities and games/rhythm-activities-games.pdf"
if [ -f "$S" ] && [ "$(m "$S")" = b324ae4c7d0dc2e805d616d3a51eed73 ]; then
  mv -n "$S" "${S%.pdf}.bak-1216-before-copyright.pdf"; cp $K/out/rhythm-activities-games.pdf "$S"; echo "Shelf copy of the rhythm book replaced (old kept as .bak-1216-before-copyright.pdf)."
fi
git add -- $A $B
git commit -q -m "Library: her 16 Dec copyright line in the two activity books, plain zero (kit _workspace/copyright-books-1216b, from $FROM)" -- $A $B
for f in .git/*.lock; do [ -f "$f" ] && mv "$f" ".git/stale-$(basename $f)-$(date +%s%N)"; done
echo "Done: $(git log -1 --format='%h %s')"; echo "Next: git push"
