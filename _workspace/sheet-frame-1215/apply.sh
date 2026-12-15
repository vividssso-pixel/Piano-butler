#!/bin/bash
# The 22 old-style one-page sheets on the shared sheet template (Library, nightly run 15 Dec 2026; Director's note 20:06;
# the copyright line of her 16 Dec 00:10 call added by the nightly run of 16 Dec).
# Run from anywhere:  bash _workspace/sheet-frame-1215/apply.sh
# Replaces 22 PDFs (printables/pdf/sheets/) and their 44 pictures (printables/img/sheets/<name>-page-1.jpg and <name>.jpg)
# with the files in out/, and commits those 66 files alone. No page, title, robots line or sitemap changes.
# Stops unless every file is the one this kit was built from (md5-before.txt) and clean in git; a second run says so.
set -e
cd "$(dirname "$0")/../.."
K=_workspace/sheet-frame-1215
md5of(){ if command -v md5sum >/dev/null; then md5sum "$1" | cut -d' ' -f1; else md5 -q "$1"; fi; }
check(){ local bad=0; while read -r sum f; do [ "$(md5of "$f")" = "$sum" ] || { [ "$2" = quiet ] || echo "  differs: $f"; bad=1; }; done < "$1"; return $bad; }
if check "$K/md5-after.txt" quiet; then echo "Already applied: all 66 files are the new ones."; exit 0; fi
FILES=$(awk '{print $2}' "$K/md5-before.txt")
if [ -n "$(git status --porcelain -- $FILES)" ]; then echo "STOP: some of the 66 files have uncommitted changes:"; git status --short -- $FILES; exit 1; fi
if ! check "$K/md5-before.txt"; then echo "STOP: the files above changed since this kit was made (15 Dec). Nothing copied."; exit 1; fi
for s in $(cat "$K/list.txt"); do
  cp "$K/out/pdf/$s.pdf" "printables/pdf/sheets/$s.pdf"
  cp "$K/out/img/$s-page-1.jpg" "printables/img/sheets/$s-page-1.jpg"
  cp "$K/out/img/$s.jpg" "printables/img/sheets/$s.jpg"
done
check "$K/md5-after.txt" || { echo "STOP: a copied file is not the tested one; restore with: git checkout -- printables/pdf/sheets printables/img/sheets"; exit 1; }
git add $FILES
git commit -q -m "Library: the 22 old-style one-page sheets on the shared sheet template (applied from _workspace/sheet-frame-1215; her 15 Dec 17:27, Director's note 20:06)

Running head, double rule with dotted band, the title inside staff lines, the chequered foot with the page plaque.
Content, foot words and QR unchanged (textcheck.json), except the copyright line on 10 sheets, now
‘© 2026 Piano Butler. All rights reserved.’ (her call 16 Dec 00:10, claude/decision-copyright-line-2026-12-16.md).
22 PDFs and their 44 pictures; no page, robots line or sitemap changed."
for f in .git/*.lock; do [ -f "$f" ] && mv "$f" ".git/stale-$(basename $f)-$(date +%s%N)"; done
echo "Applied and committed: $(git log -1 --format=%h). Push when ready: git push"
