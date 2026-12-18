#!/bin/bash
# The OPEN pages: one copyright line, "Free. No sign-up." out (her 18 Dec 2026 22:08, 22:52).
#   bash _workspace/copyright-line-1218/apply.sh
# 1) 41 open pages (out/), one commit; 2) the open sheets' PDFs and pictures, _workspace/sheet-frame-1215/apply.sh;
# 3) the two activity books the app links, _workspace/copyright-books-1216b/apply.sh.
# Every step stops if a file is not the one it was made from; a second run changes nothing. It never pushes.
set -e
cd "$(dirname "$0")/../.."; K=_workspace/copyright-line-1218
m(){ md5sum "$1" 2>/dev/null | cut -d' ' -f1 || true; }; command -v md5sum >/dev/null || m(){ md5 -q "$1"; }
same(){ while read -r s f; do [ "$(m "$f")" = "$s" ] || { [ "$2" = quiet ] || echo "  differs: $f"; return 1; }; done < "$1"; }
F=$(awk '{print $2}' $K/md5-before.txt)
if same $K/md5-after.txt quiet; then echo "Pages: already applied."
else
  [ -z "$(git status --porcelain -- $F)" ] || { echo "STOP: some pages have uncommitted changes. Nothing changed."; exit 1; }
  same $K/md5-before.txt || { echo "STOP: a page changed since this kit was made (18 Dec). Nothing changed."; exit 1; }
  for f in $F; do cp "$K/out/$f" "$f"; done
  same $K/md5-after.txt || { echo "STOP: a copied page is not the tested one; restore with: git checkout -- $F"; exit 1; }
  git add -- $F
  git commit -q -m "Library: one copyright line on the 41 open pages, and 'Free. No sign-up.' out (her 18 Dec 22:08, 22:52; kit _workspace/copyright-line-1218)" -- $F
  for l in .git/*.lock; do [ -f "$l" ] && mv "$l" ".git/stale-$(basename $l)-$(date +%s)-$RANDOM"; done
  echo "Pages: applied and committed, $(git log -1 --format=%h)."
fi
echo "Sheets:"; bash _workspace/sheet-frame-1215/apply.sh
echo "Activity books:"; bash _workspace/copyright-books-1216b/apply.sh
echo "Next: git push"
