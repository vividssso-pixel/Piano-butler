#!/bin/bash
# ONE kit (her 19 Dec 16:43, 17:03-17:07): (A) no page number on one-page sheets, (B) three reference sheets open, (C) the Scales cards on two lines.
# Run once, then push. Commits only the files it changes; does not push. Stops before changing anything if a file is not as expected.
cd "$(dirname "$0")/../.." || exit 1
K=_workspace/one-kit-1219; FILES=$(awk '{print $2}' $K/md5-after.txt)
[ -z "$(git status --porcelain --untracked-files=no -- printables.html printables-groups-preview.html sitemap.xml 'printables/*.html' $FILES)" ] || { echo "STOP: one of the files has changes that are not committed yet. Nothing done."; exit 1; }
# the Mac has md5, not md5sum: both are read through python
sums() { python3 - "$1" <<'P'
import hashlib,sys
bad=[f for h,f in (l.split() for l in open(sys.argv[1])) if hashlib.md5(open(f,'rb').read()).hexdigest()!=h]
if bad: print(len(bad),'files differ, e.g.',bad[0]); sys.exit(1)
P
}
if sums $K/md5-after.txt >/dev/null; then A=done
elif sums $K/md5-before.txt; then A=todo
else echo "STOP: a sheet has changed since this kit was made. Nothing done."; exit 1; fi
# B and C are tried on a copy first
T=$(mktemp -d); mkdir "$T/printables"; cp printables.html printables-groups-preview.html sitemap.xml "$T/"; cp printables/*.html "$T/printables/"
for R in "$T" .; do
  python3 _workspace/scales-cards-1219/patch.py "$R" && python3 _workspace/open-sheets-1219/open.py "$R" staff-and-clefs notes-rests-and-rhythm time-signatures-chart || { echo "Nothing committed."; exit 1; }
done > "$T/log" || { cat "$T/log"; exit 1; }
[ $A = todo ] && cp -R $K/out/printables/. printables/
sums $K/md5-after.txt || { echo "STOP: the copied sheets are not right. Nothing committed."; exit 1; }
F=$(git diff --name-only -- printables.html printables-groups-preview.html sitemap.xml 'printables/*.html' $FILES)
[ -n "$F" ] || { echo "Already applied."; exit 0; }
git add -- $F && git commit -q -m "Open three reference sheets; no page number on one-page sheets; the Scales cards on two lines (her 19 Dec 16:43, 17:03-17:07; kit _workspace/one-kit-1219)" -- $F
for l in .git/*.lock; do [ -f "$l" ] && mv "$l" ".git/stale-$(basename "$l")-$(date +%s)"; done
git log -1 --oneline; git show --stat --format= HEAD | tail -1; echo "Done. Next: git push"
