#!/bin/bash
# Studio F16: extra items and dates left off a MONTH invoice (her 13 Dec 2026 23:55; Director's note 23:57).
# Prepared and checked by the nightly rooms run of 14 Dec (just after midnight), NOT applied.
# F16 is a patch on F15's file, which is a patch on F14's, which is a patch on F13's. This one script brings
# teacher-dashboard.html from F13's, F14's or F15's tested file to F16's in order (F14 -> F15 -> F16) and commits
# teacher-dashboard.html alone, once. F13 itself (with lesson.html and migration H) stays apply_f13.sh's job:
#   1. bash _workspace/studio/apply_f13.sh   (if not done yet; migration H as README-f13.md says)
#   2. bash _workspace/studio/apply_f16.sh   (does F14, F15 and F16)
#   3. git push
# No database change. Stops unless teacher-dashboard.html is one of the tested files and clean.
set -e
cd "$(dirname "$0")/../.."
S=_workspace/studio
md() { (md5 -q "$1" 2>/dev/null) || md5sum "$1" | cut -d' ' -f1; }
F12=64fc80e515098f15daa30499e72b4536; F13=1f0d960a28f5fd27c5734da650680b22; F14=0ac363babd5fcbc1bad38fc18ef3098f
F15=fa2cbc4ef50fc08035925e5ad546eea7; F16=fa432692ea4a030b589a0830b70d8fd2
M="$(md teacher-dashboard.html)"
if [ "$M" = "$F16" ]; then echo "F16 is already applied."; exit 0; fi
if [ "$M" = "$F12" ]; then echo "F13 is not applied yet: run bash _workspace/studio/apply_f13.sh first (see README-f13.md), then this"; exit 1; fi
case "$M" in $F13|$F14|$F15) ;; *) echo "teacher-dashboard.html is not a tested file (F13, F14 or F15): not applied (ask a rooms run to redo the patch)"; exit 1;; esac
if [ -n "$(git status --porcelain teacher-dashboard.html)" ]; then echo "teacher-dashboard.html has uncommitted changes: not applied"; exit 1; fi
T=teacher-dashboard.html.f16; cp teacher-dashboard.html $T.a; DONE=""
if [ "$M" = "$F13" ]; then python3 $S/patch_f14.py $T.a $T.b; mv -f $T.b $T.a
  [ "$(md $T.a)" = "$F14" ] || { echo "F14 step: not the tested file: not applied"; mv $T.a $S/teacher-dashboard.html.f16-untested; exit 1; }; DONE="F14 home visits, "; M=$F14; fi
if [ "$M" = "$F14" ]; then python3 $S/patch_f15.py $T.a $T.b; mv -f $T.b $T.a
  [ "$(md $T.a)" = "$F15" ] || { echo "F15 step: not the tested file: not applied"; mv $T.a $S/teacher-dashboard.html.f16-untested; exit 1; }; DONE="${DONE}F15 family invoices, "; fi
python3 $S/patch_f16.py $T.a $T.b; rm -f $T.a
if [ "$(md $T.b)" != "$F16" ]; then echo "F16 step: the patched file is not the tested one: not applied"; mv $T.b $S/teacher-dashboard.html.f16-untested; exit 1; fi
mv -f $T.b teacher-dashboard.html
git add teacher-dashboard.html
git commit -q -m "Studio ${DONE}F16: on a month invoice, her own items (Travel fee, Books, Exam fee or any label; amount each, quantity, a minus for a discount, a GST tick per item) and date chips: a tap leaves a date off this month's invoice (not charged; the Schedule does not change), a tap again charges it. On the card, the family card, the invoice, the message, By month and the CSV (new Not charged column). By term unchanged. No database change (students.extra.invoices)." -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01LX8H5AowYA349NX5NZjqa3"
for f in .git/*.lock; do [ -f "$f" ] && mv "$f" ".git/stale-$(basename $f)-$(date +%s%N)"; done
echo "Applied: $(git log -1 --format=%h). Push when ready: git push"
