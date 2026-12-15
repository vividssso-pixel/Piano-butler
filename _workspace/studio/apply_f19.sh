#!/bin/bash
# Studio F19: Fees & notices in three parts (This month / Lessons by student / Settings); holidays at once (Close days on
# the Schedule, weeks outside every term shown as Holidays, Add a term in Settings). Her 15 Dec 2026 13:56; Director's note
# 14:00. Prepared and checked by a rooms run on 15 Dec, NOT applied.
#   bash _workspace/studio/apply_f19.sh     then     git push
# Stops unless teacher-dashboard.html is F18's tested file (86e54476..., applied 15 Dec, 50cc9bc) with no uncommitted
# change; checks the result against the tested md5 and commits teacher-dashboard.html alone. No database change.
set -e
cd "$(dirname "$0")/../.."
md() { (md5 -q "$1" 2>/dev/null) || md5sum "$1" | cut -d' ' -f1; }
F18=86e54476920559c69f1c057bf7df3b25; F19=99672c436d1abccd67695414fbb7fa7a
M="$(md teacher-dashboard.html)"
if [ "$M" = "$F19" ]; then echo "F19 is already applied."; exit 0; fi
if [ "$M" != "$F18" ]; then echo "teacher-dashboard.html is not F18's tested file: not applied (ask a rooms run to redo the patch)"; exit 1; fi
if [ -n "$(git status --porcelain teacher-dashboard.html)" ]; then echo "teacher-dashboard.html has uncommitted changes: not applied"; exit 1; fi
T=teacher-dashboard.html.f19
python3 _workspace/studio/patch_f19.py teacher-dashboard.html $T
if [ "$(md $T)" != "$F19" ]; then echo "the result is not the tested file: not applied"; mv $T _workspace/studio/teacher-dashboard.html.f19-untested; exit 1; fi
mv -f $T teacher-dashboard.html
git add teacher-dashboard.html
git commit -q -m "Studio F19: Fees & notices in three parts (This month, Lessons by student, Settings; the last one kept); holidays at once: Close days on the Schedule (a first and last day and a label, Undo takes the range out), a week outside every term shows as Holidays with its lessons off ('Lesson anyway' keeps one), Add a term in Settings. No database change." -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01LX8H5CSYEBtDmBFaWB4FbT"
for f in .git/*.lock; do [ -f "$f" ] && mv "$f" ".git/stale-$(basename $f)-$(date +%s%N)"; done
echo "Applied: $(git log -1 --format=%h). Push when ready: git push"
