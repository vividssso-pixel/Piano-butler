#!/bin/bash
# Studio F8 (her 12 Dec 14:23-14:30): rates for each weekly lesson, how a family pays, "no lesson time yet", and the
# By month card on Fees & notices. Puts patch_f8.py into teacher-dashboard.html and commits that one file (no push).
# Prepared and checked by the 12 Dec nightly run on a copy; not applied by the run because the Studio window changed
# teacher-dashboard.html within 24 hours (0eb1a0d, 11 Dec 21:40 Sydney).  Run: bash _workspace/studio/apply_f8.sh
set -e
cd "$(git rev-parse --show-toplevel)"
want=b50e5aebdc49980edc74c915202b9973
have=$( (md5 -q teacher-dashboard.html 2>/dev/null) || md5sum teacher-dashboard.html | cut -d' ' -f1)
if [ "$have" != "$want" ]; then echo "teacher-dashboard.html changed since this was prepared (0eb1a0d): stopped, nothing changed"; exit 1; fi
python3 _workspace/studio/patch_f8.py teacher-dashboard.html
git add teacher-dashboard.html
git commit -q -F - <<'MSG'
Studio F8 (her 12 Dec 14:23-14:30): rates for each weekly lesson, how a family pays, and fees by month

- Student form: rate per lesson for the 1st and 2nd weekly lesson (fee, fee2), Pays by (bank transfer / cash / not set), and "No lesson time yet" (extra.noSlot; the schedule shows no slot)
- Fees & notices: a By month card first (Late January 2027, February 2027, any month): each student's lessons in the month from their weekday(s) inside her terms, holidays and fortnightly off-weeks out, Schedule skips out and moves counted on their new day, x the slot's rate; Bank transfer, Cash and all totals; paused and no-time students listed with 0. Read only
- No database change (student.extra). Made-up data only in the checks

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01LX8H5B1QMgt9e6XyvEhqwn
MSG
for f in .git/*.lock; do [ -f "$f" ] && mv "$f" ".git/stale-$(basename $f)-$(date +%s)"; done
git log -1 --format='%h %s' | cut -c1-100
