#!/bin/bash
# Studio F14: money, part 1, home visits (her 12 Dec 21:37; Director's queue bundle 4, first half).
# Prepared and checked by the nightly rooms run of 13 Dec (evening), NOT applied.
# Needs F13 applied first (bash _workspace/studio/apply_f13.sh), because it is a patch on F13's teacher-dashboard.html.
#   1. bash _workspace/studio/apply_f13.sh   (if not done yet)
#   2. bash _workspace/studio/apply_f14.sh
#   3. git push
# No database change. Stops unless teacher-dashboard.html is F13's (md5 1f0d960a...) and clean; checks the tested md5;
# commits teacher-dashboard.html alone.
set -e
cd "$(dirname "$0")/../.."
S=_workspace/studio
md() { (md5 -q "$1" 2>/dev/null) || md5sum "$1" | cut -d' ' -f1; }
if [ "$(md teacher-dashboard.html)" = "64fc80e515098f15daa30499e72b4536" ]; then echo "F13 is not applied yet: run bash _workspace/studio/apply_f13.sh first, then this"; exit 1; fi
if [ "$(md teacher-dashboard.html)" != "1f0d960a28f5fd27c5734da650680b22" ]; then echo "teacher-dashboard.html is not F13's tested file: not applied (ask a rooms run to redo the patch)"; exit 1; fi
if [ -n "$(git status --porcelain teacher-dashboard.html)" ]; then echo "teacher-dashboard.html has uncommitted changes: not applied"; exit 1; fi
python3 $S/patch_f14.py teacher-dashboard.html teacher-dashboard.html.f14
if [ "$(md teacher-dashboard.html.f14)" != "0ac363babd5fcbc1bad38fc18ef3098f" ]; then
  echo "the patched file is not the tested one: not applied"; mv teacher-dashboard.html.f14 $S/teacher-dashboard.html.f14-untested; exit 1; fi
mv -f teacher-dashboard.html.f14 teacher-dashboard.html
git add teacher-dashboard.html
git commit -q -m "Studio F14: home visits (her 12 Dec 21:37): a Home visits box and a visit fee per student, a house on the Schedule and a Home visit tag on Today and the student page; per lesson: at the studio this week, a home visit this week, its own visit fee; the visit fee is its own line on the month and term invoices (inside the subtotal, so the student's GST applies), never on a can't-come week (her 13 Dec), a make-up or a closed day. No database change (students.extra)." -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01LX8H5Ac7tZSUZ6QCeHrVp8"
for f in .git/*.lock; do [ -f "$f" ] && mv "$f" ".git/stale-$(basename $f)-$(date +%s%N)"; done
echo "Applied: $(git log -1 --format=%h). Push when ready: git push"
