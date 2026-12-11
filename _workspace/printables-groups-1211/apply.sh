#!/bin/bash
# Puts the grouped Single pages shelf on printables.html (her word needed; preview: printables-groups-preview.html) and gives the
# staff and keyboard paper's page "manuscript paper" and "staff paper" in its title and description. Run from anywhere:
#   bash _workspace/printables-groups-1211/apply.sh
# Works whether or not the fingering chart's apply.sh has run first (every card line is kept as it is; open cards stay open).
# Opens no new sheet: the four manuscript papers stay held (hidden cards) until each gets her yes.
set -e; cd "$(dirname "$0")/../.."
python3 _workspace/printables-groups-1211/make-groups.py . apply
python3 _workspace/printables-groups-1211/patch-staff-keyboard-title.py .
F="printables.html printables/staff-and-keyboard-paper.html"
git add $F && git commit -m "Books & Sheets: the Single pages in groups with a row of jump buttons (her 11 Dec); staff and keyboard paper named manuscript paper and staff paper" -- $F
for f in .git/*.lock; do [ -f "$f" ] && mv "$f" ".git/stale-$(basename $f)-$(date +%s%N)"; done; true
echo "Done. Now: git push"
