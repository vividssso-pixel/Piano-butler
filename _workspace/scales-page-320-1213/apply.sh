#!/bin/bash
# printables/scales.html (open): no sideways scroll at 320 px (found 13 Dec nightly run). Stops unless the page is
# 7e73d74's (md5 6bbef9d8...) and clean; patches; checks the tested md5 (eb85b74f...); commits that file alone.
#   bash _workspace/scales-page-320-1213/apply.sh      then push; live at her push.
set -e
cd "$(dirname "$0")/../.."
m() { md5 -q "$1" 2>/dev/null || md5sum "$1" | cut -d' ' -f1; }
F=printables/scales.html
[ -z "$(git status --porcelain $F)" ] || { echo "STOP: $F has uncommitted changes"; exit 1; }
[ "$(m $F)" = "6bbef9d8f79daf841a395df29b335996" ] || { echo "STOP: $F is not the tested one (already applied, or changed since)"; exit 1; }
python3 _workspace/scales-page-320-1213/patch.py $F --write
[ "$(m $F)" = "eb85b74f04500f4c2ecaf51a15c5885a" ] || { echo "STOP: patched page differs from the tested one; restoring"; git show HEAD:$F > $F; exit 1; }
git add $F
git commit -q -m "Library: the Scales page no longer scrolls sideways at 320 px (the two Open the PDF buttons a little smaller under 360 px)" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01LX8H5E2omsKEnsCUU4CVrm"
for f in .git/*.lock; do [ -f "$f" ] && mv "$f" ".git/stale-$(basename $f)-$(date +%s%N)"; done
git log -1 --format='Applied: %h %s'
