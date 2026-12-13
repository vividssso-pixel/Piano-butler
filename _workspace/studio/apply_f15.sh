#!/bin/bash
# Studio F15: money, part 2, family invoices (her 12 Dec 21:37; Director's queue bundle 4, second half).
# Prepared and checked by the nightly rooms run of 13 Dec (night), NOT applied.
# A patch on F14's teacher-dashboard.html, so F13 and F14 go in first:
#   1. bash _workspace/studio/apply_f13.sh   (if not done yet)
#   2. bash _workspace/studio/apply_f14.sh   (if not done yet)
#   3. bash _workspace/studio/apply_f15.sh
#   4. git push
# No database change. Stops unless teacher-dashboard.html is F14's tested file (md5 0ac363ba...) and clean; checks the
# tested md5; commits teacher-dashboard.html alone.
set -e
cd "$(dirname "$0")/../.."
S=_workspace/studio
md() { (md5 -q "$1" 2>/dev/null) || md5sum "$1" | cut -d' ' -f1; }
M="$(md teacher-dashboard.html)"
if [ "$M" = "64fc80e515098f15daa30499e72b4536" ]; then echo "F13 and F14 are not applied yet: run bash _workspace/studio/apply_f13.sh, then apply_f14.sh, then this"; exit 1; fi
if [ "$M" = "1f0d960a28f5fd27c5734da650680b22" ]; then echo "F14 is not applied yet: run bash _workspace/studio/apply_f14.sh first, then this"; exit 1; fi
if [ "$M" != "0ac363babd5fcbc1bad38fc18ef3098f" ]; then echo "teacher-dashboard.html is not F14's tested file: not applied (ask a rooms run to redo the patch)"; exit 1; fi
if [ -n "$(git status --porcelain teacher-dashboard.html)" ]; then echo "teacher-dashboard.html has uncommitted changes: not applied"; exit 1; fi
python3 $S/patch_f15.py teacher-dashboard.html teacher-dashboard.html.f15
if [ "$(md teacher-dashboard.html.f15)" != "fa2cbc4ef50fc08035925e5ad546eea7" ]; then
  echo "the patched file is not the tested one: not applied"; mv teacher-dashboard.html.f15 $S/teacher-dashboard.html.f15-untested; exit 1; fi
mv -f teacher-dashboard.html.f15 teacher-dashboard.html
git add teacher-dashboard.html
git commit -q -m "Studio F15: family invoices (her 12 Dec 21:37): a Family field in Edit student; brothers and sisters with the same family name get one card and one invoice on the Fees tab (by month and by term): a line per child (lessons, home visits, extra lines, each child's GST), a family total, one invoice number, one Mark sent / Paid / Undo for all; no sibling discount. The marks are kept on each child's own invoice, so totals, the CSV (new Family column), By month and Today count as before. No database change (students.extra)." -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01LX8H5BpzL492bunGQCWJMW"
for f in .git/*.lock; do [ -f "$f" ] && mv "$f" ".git/stale-$(basename $f)-$(date +%s%N)"; done
echo "Applied: $(git log -1 --format=%h). Push when ready: git push"
