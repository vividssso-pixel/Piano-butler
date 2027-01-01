#!/bin/bash
# ATCL list page: search snippet + first screen. Run from the repo's top folder:
#   bash _workspace/atcl-snippet-0101/apply.sh && git push
set -e
cd "$(git rev-parse --show-toplevel)"
F=Trinity/Diploma/piano-repertoire_trinity_atcl.html
if [ -n "$(git status --porcelain -- "$F")" ]; then echo "STOP: $F has uncommitted changes. Nothing done."; exit 1; fi
python3 _workspace/atcl-snippet-0101/patch.py --go
WANT=908e8b1ea1123fec0a93228c8bd194dd
GOT=$( (md5 -q "$F" 2>/dev/null || md5sum "$F" | cut -d' ' -f1) )
if [ "$GOT" != "$WANT" ]; then echo "STOP: result md5 $GOT, tested $WANT. Put back with: git checkout -- $F"; exit 1; fi
git add -- "$F"
git commit -q -m "Library (Trinity ATCL list, open page; her 1 Jan 2027 \"웅\"): search snippet and first screen

Title and description say what searchers ask for (recital length, marks); the old
description called the 241 listed works \"own-choice\" (Trinity: own choice = unlisted).
At a glance box and a Level line (ATCL 4 / LTCL 6 / FTCL 7 with timings and links);
the About section gains an ATCL, LTCL and FTCL comparison. Facts: Trinity Classical Music
Performance Diplomas Syllabus, online edition March 2026. Kit: _workspace/atcl-snippet-0101/.
Baseline (Search Console, 3-30 Dec 2026): 29 clicks, 3,009 impressions, 1.0%, position 6.4.

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01LX8H5BQQiDedZFbADwmgKU" -- "$F"
for f in .git/*.lock; do [ -f "$f" ] && mv "$f" ".git/stale-$(basename $f)-$(date +%s)"; done
echo "Done: $(git log -1 --format='%h %s' | cut -c1-80)"
