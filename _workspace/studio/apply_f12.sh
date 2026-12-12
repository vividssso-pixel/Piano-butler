#!/bin/bash
# Studio F12: fitting times, part A (her 12 Dec 22:00-22:06; Director's queue "fitting times"). Prepared and checked by the
# nightly rooms run of 13 Dec, NOT applied.
#   bash _workspace/studio/apply_f12.sh
# Stops unless teacher-dashboard.html is dd3c086's (F11 applied). Patches, checks the tested md5, commits that file alone.
set -e
cd "$(dirname "$0")/../.."
S=_workspace/studio
md() { (md5 -q "$1" 2>/dev/null) || md5sum "$1" | cut -d' ' -f1; }
if [ "$(md teacher-dashboard.html)" != "ad8f2452c0468c4948f50d8c13dce3b2" ]; then echo "teacher-dashboard.html changed since dd3c086: not applied (ask a rooms run to redo the patch)"; exit 1; fi
if [ -n "$(git status --porcelain teacher-dashboard.html)" ]; then echo "teacher-dashboard.html has uncommitted changes: not applied"; exit 1; fi
python3 $S/patch_f12.py teacher-dashboard.html teacher-dashboard.html.f12
if [ "$(md teacher-dashboard.html.f12)" != "64fc80e515098f15daa30499e72b4536" ]; then echo "the patched file is not the tested one: not applied"; mv teacher-dashboard.html.f12 _workspace/studio/teacher-dashboard.f12-untested.html; exit 1; fi
mv -f teacher-dashboard.html.f12 teacher-dashboard.html
git add teacher-dashboard.html
git commit -q -m "Studio F12: fitting times, part A (her 12 Dec 22:00-22:06): a student's available times painted on a week grid with 1st, 2nd and 3rd preferred times (on the student's page and from the Schedule); Fitting times on the Schedule shows the chosen people's times over the week, solid where she is free, pale where she has a lesson; tap an empty time to list who could take it, then Add a lesson here. No database change (students.extra.avail)." -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01LX8H5EvurB6qNr5ofSB1qn"
for f in .git/*.lock; do [ -f "$f" ] && mv "$f" ".git/stale-$(basename $f)-$(date +%s%N)"; done
echo "Applied: $(git log -1 --format=%h). Push when ready: git push"
