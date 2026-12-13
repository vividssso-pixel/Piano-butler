#!/bin/bash
# Studio F17: the month's invoices as one compact table by lesson day (her 13 Dec 2026 23:58; Director's note 14 Dec 00:42).
# Prepared and checked by a rooms run on 14 Dec (just after midnight), NOT applied.
# ONE script for F14 + F15 + F16 + F17: it brings teacher-dashboard.html from F13's, F14's, F15's or F16's tested file to
# F17's, in order (F14 -> F15 -> F16 -> F17), checks the md5 after every step and commits teacher-dashboard.html alone, once.
# F13 (with lesson.html and migration H) stays apply_f13.sh's job, because it also changes lesson.html:
#   1. bash _workspace/studio/apply_f13.sh   (if not done yet; migration H as README-f13.md says)
#   2. bash _workspace/studio/apply_f17.sh   (does F14, F15, F16 and F17; apply_f14/15/16.sh are then not needed)
#   3. git push
# No database change. Stops unless teacher-dashboard.html is one of the tested files and has no uncommitted change.
set -e
cd "$(dirname "$0")/../.."
S=_workspace/studio
md() { (md5 -q "$1" 2>/dev/null) || md5sum "$1" | cut -d' ' -f1; }
F12=64fc80e515098f15daa30499e72b4536; F13=1f0d960a28f5fd27c5734da650680b22; F14=0ac363babd5fcbc1bad38fc18ef3098f
F15=fa2cbc4ef50fc08035925e5ad546eea7; F16=fa432692ea4a030b589a0830b70d8fd2; F17=67b629b4929b457672b912f8c347c7da
M="$(md teacher-dashboard.html)"
if [ "$M" = "$F17" ]; then echo "F17 is already applied."; exit 0; fi
if [ "$M" = "$F12" ]; then echo "F13 is not applied yet: run bash _workspace/studio/apply_f13.sh first (see README-f13.md), then this"; exit 1; fi
case "$M" in $F13|$F14|$F15|$F16) ;; *) echo "teacher-dashboard.html is not a tested file (F13, F14, F15 or F16): not applied (ask a rooms run to redo the patch)"; exit 1;; esac
if [ -n "$(git status --porcelain teacher-dashboard.html)" ]; then echo "teacher-dashboard.html has uncommitted changes: not applied"; exit 1; fi
T=teacher-dashboard.html.f17; cp teacher-dashboard.html $T.a; DONE=""
step() { python3 $S/$1 $T.a $T.b; mv -f $T.b $T.a
  [ "$(md $T.a)" = "$2" ] || { echo "$3 step: not the tested file: not applied"; mv $T.a $S/teacher-dashboard.html.f17-untested; exit 1; }; }
if [ "$M" = "$F13" ]; then step patch_f14.py $F14 F14; DONE="F14 home visits, "; M=$F14; fi
if [ "$M" = "$F14" ]; then step patch_f15.py $F15 F15; DONE="${DONE}F15 family invoices, "; M=$F15; fi
if [ "$M" = "$F15" ]; then step patch_f16.py $F16 F16; DONE="${DONE}F16 items and dates left off, "; M=$F16; fi
step patch_f17.py $F17 F17
mv -f $T.a teacher-dashboard.html
git add teacher-dashboard.html
git commit -q -m "Studio ${DONE}F17: the month's invoices in Fees & notices as one compact table, by lesson day (Monday first; two weekly lessons under both days, counted once; a family under its first child's day; no lesson day last) or A-Z, with a subtotal per day, filters (All, Not sent, Sent not paid, Paid) and a tap to open the student's or family's own card in place; Cards shows the old list. By term unchanged. No database change." -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01LX8H5BqoC6Adkr2SEtF1TJ"
for f in .git/*.lock; do [ -f "$f" ] && mv "$f" ".git/stale-$(basename $f)-$(date +%s%N)"; done
echo "Applied: $(git log -1 --format=%h). Push when ready: git push"
