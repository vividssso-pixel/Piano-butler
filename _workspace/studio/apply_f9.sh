#!/bin/bash
# Studio F9 (board: "Term invoice with two rates", after F8 eda614d): a student whose two weekly lessons have different
# rates gets one term-invoice line per lesson slot. Puts patch_f9.py into teacher-dashboard.html and commits that one
# file (no push). Prepared and checked by the 12 Dec 21:00 nightly run on a copy; not applied by the run because
# teacher-dashboard.html had eda614d within 24 hours (free after 13 Dec 18:43 Sydney).
# Run: bash _workspace/studio/apply_f9.sh
set -e
cd "$(git rev-parse --show-toplevel)"
want=611771a9d12af28e2f214ab7156d258a
have=$( (md5 -q teacher-dashboard.html 2>/dev/null) || md5sum teacher-dashboard.html | cut -d' ' -f1)
if [ "$have" != "$want" ]; then echo "teacher-dashboard.html changed since this was prepared (eda614d): stopped, nothing changed"; exit 1; fi
python3 _workspace/studio/patch_f9.py teacher-dashboard.html
git add teacher-dashboard.html
git commit -q -F - <<'MSG'
Studio F9: the term invoice with two rates (one line per weekly lesson when a student's two lessons have different rates)

- feeCalc counts each weekly slot's lessons in the term (same days, holidays, start date and fortnightly rule as before) x that slot's rate, as the By month card does; lessons the teacher cancelled last term come off the slot whose weekday they fell on
- Invoice (print / PDF), the text / email message, the Fees row (a count per slot, set by hand as lessonsSet1 / lessonsSet2) and the CSV ("9 + 11", "75.00 / 50.00")
- Everyone else's invoice unchanged. No database change. Made-up data only in the checks

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01LX8H5F7qBCxeNUXx4r9c88
MSG
for f in .git/*.lock; do [ -f "$f" ] && mv "$f" ".git/stale-$(basename $f)-$(date +%s)"; done
git log -1 --format='%h %s' | cut -c1-100
