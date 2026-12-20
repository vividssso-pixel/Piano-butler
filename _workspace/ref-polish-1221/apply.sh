#!/bin/bash
# Reference shelf polish (Library, 21 Dec 2026; the Director's note 10:20, her 10:16). Run from anywhere:
#   bash _workspace/ref-polish-1221/apply.sh
# Replaces 23 open sheet PDFs, their 46 pictures, the Time signatures page's "On the page" line and the two inventories
# (72 files, list.txt) with the tested files in out/, and commits those 72 files alone. No robots line, sitemap or link changes.
# Stops unless every file is the one this kit was built from (md5-before.txt) and clean in git; a second run says so.
set -e
cd "$(dirname "$0")/../.."
K=_workspace/ref-polish-1221
md5of(){ if command -v md5sum >/dev/null; then md5sum "$1" | cut -d' ' -f1; else md5 -q "$1"; fi; }
check(){ local bad=0; while read -r sum f; do [ "$(md5of "$f")" = "$sum" ] || { [ "$2" = quiet ] || echo "  differs: $f"; bad=1; }; done < "$1"; return $bad; }
if check "$K/md5-after.txt" quiet; then echo "Already applied: all 72 files are the new ones."; exit 0; fi
FILES=$(cat "$K/list.txt")
if [ -n "$(git status --porcelain -- $FILES)" ]; then echo "STOP: some of the 72 files have uncommitted changes:"; git status --short -- $FILES; exit 1; fi
if [ -n "$(git diff --cached --name-only)" ]; then echo "STOP: something is staged in git already; commit or unstage it first."; exit 1; fi
if ! check "$K/md5-before.txt"; then echo "STOP: the files above changed since this kit was made (21 Dec). Nothing copied."; exit 1; fi
while read -r f; do cp "$K/out/$f" "$f"; done < "$K/list.txt"
check "$K/md5-after.txt" || { echo "STOP: a copied file is not the tested one; restore with: git checkout -- $FILES"; exit 1; }
git add $FILES
git commit -q -m "Library: reference shelf polish (applied from _workspace/ref-polish-1221; the Director's note 21 Dec 10:20)

Time signatures: title and the bottom numbers 2, 4, 8, 16 in Playfair Display (were a fallback serif); the line under
the table now true for 6/8 too, in the Handbook's words (pp. 49, 51): 'The top number: how many counts in a bar.
6, 9 or 12 on top means compound: divide it by 3 to find the beats.' (the page's 'On the page' line follows).
The staff and the clefs: neighbouring ledger lines no longer join (top right, bottom left).
21 single sheets (manuscript papers, planners, technical work, ...): the title in Playfair Display ExtraBold (was a
fallback serif); nothing else on those pages changed. 23 PDFs, their 46 pictures, 1 page, 2 inventories."
for f in .git/*.lock; do [ -f "$f" ] && mv "$f" ".git/stale-$(basename $f)-$(date +%s%N)"; done
echo "Applied and committed: $(git log -1 --format=%h). Push when ready: git push"
