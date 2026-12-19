#!/bin/bash
# Scales cards on two lines (her 19 Dec 16:43). Commits the three pages alone; does not push.
cd "$(dirname "$0")/../.." || exit 1
F="printables.html printables/scales.html printables-groups-preview.html"
[ -z "$(git status --porcelain -- $F)" ] || { echo "STOP: one of the three pages has changes that are not committed yet. Nothing done."; exit 1; }
python3 _workspace/scales-cards-1219/patch.py . || exit 1
git diff --quiet -- $F && exit 0
git add $F && git commit -q -m "Library: the two Scales cards say 'all 12 majors / minors' on their own second line (her 19 Dec 16:43; kit _workspace/scales-cards-1219)" -- $F
for l in .git/*.lock; do [ -f "$l" ] && mv "$l" ".git/stale-$(basename "$l")-$(date +%s)"; done
git log -1 --oneline; echo "Done. Next: git push"
