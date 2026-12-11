#!/bin/bash
# Opens the Practice Diary's four single sheets (her 11 Dec 20:07-20:09). Run from anywhere: bash _workspace/diary-sheets-1211/apply.sh
# Changes and commits only: the four sheet pages (robots), printables.html (Single pages shelf with these four cards), sitemap.xml.
set -e; cd "$(dirname "$0")/../.."
python3 _workspace/diary-sheets-1211/open-diary-sheets.py . --go
F="printables/weekly-practice-sheet.html printables/staff-and-keyboard-paper.html printables/one-key-a-day.html printables/circle-of-fifths-to-colour.html printables.html sitemap.xml"
git add $F && git commit -m "Open: the Practice Diary as four single sheets (her 11 Dec 20:07-20:09): this week, staff and keyboard paper, one key a day, my circle of fifths; index, follow; Single pages shelf shows these four only; sitemap" -- $F
for f in .git/*.lock; do [ -f "$f" ] && mv "$f" ".git/stale-$(basename $f)-$(date +%s%N)"; done; true
echo "Done. Now: git push"
