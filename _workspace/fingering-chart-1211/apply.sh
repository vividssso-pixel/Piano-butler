#!/bin/bash
# Opens the scale fingering chart (her 11 Dec, "이건 지금 공개할거니까"). Run from anywhere: bash _workspace/fingering-chart-1211/apply.sh
# Changes and commits only: printables/scale-fingering-chart.html (robots), printables.html (its card shown), sitemap.xml.
# Not done here (a separate step, her call): the list bands. The chart is in inventory.json, so once its page is open
#   python3 _workspace/list-bands-1210/make-bands.py . --write   (then commit lib/pb-measure.js)
# would add it as a small link under the Scales band on the AMEB Prelim-Grade 8 lists (tested on a copy, 11 Dec: "open now: 1").
set -e; cd "$(dirname "$0")/../.."
python3 _workspace/fingering-chart-1211/open-fingering-chart.py . --go
F="printables/scale-fingering-chart.html printables.html sitemap.xml"
git add $F && git commit -m "Open: the scale fingering chart, All 24 scales: the fingers (her 11 Dec); index, follow; its card on the Single pages shelf; sitemap" -- $F
for f in .git/*.lock; do [ -f "$f" ] && mv "$f" ".git/stale-$(basename $f)-$(date +%s%N)"; done; true
echo "Done. Now: git push"
