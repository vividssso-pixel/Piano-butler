#!/bin/bash
# Studio F13: fitting times, part B (her 12 Dec 22:00: families mark THEIR available times on their own lesson page).
# Prepared and checked by the nightly rooms run of 13 Dec (evening), NOT applied.
#   1. Supabase > SQL Editor > New query "H family times" > paste migrations/2026-12-13_phaseH_family-times.sql > Run
#   2. bash _workspace/studio/apply_f13.sh
#   3. git push
# (Either order works: before the migration both pages behave exactly as now.)
# Stops unless lesson.html is fc33d7c's and teacher-dashboard.html is 73005e3's, both clean. Patches both, checks the tested
# md5s, commits those two files alone.
set -e
cd "$(dirname "$0")/../.."
S=_workspace/studio
md() { (md5 -q "$1" 2>/dev/null) || md5sum "$1" | cut -d' ' -f1; }
if [ "$(md lesson.html)" != "0480ec2b864665fbe01351598b0156e6" ]; then echo "lesson.html changed since fc33d7c: not applied (ask a rooms run to redo the patch)"; exit 1; fi
if [ "$(md teacher-dashboard.html)" != "64fc80e515098f15daa30499e72b4536" ]; then echo "teacher-dashboard.html changed since 73005e3: not applied (ask a rooms run to redo the patch)"; exit 1; fi
if [ -n "$(git status --porcelain lesson.html teacher-dashboard.html)" ]; then echo "lesson.html or teacher-dashboard.html has uncommitted changes: not applied"; exit 1; fi
python3 $S/patch_f13_lesson.py lesson.html lesson.html.f13
python3 $S/patch_f13_dash.py teacher-dashboard.html teacher-dashboard.html.f13
if [ "$(md lesson.html.f13)" != "821890c45e7bebf2506231c59c75f70e" ] || [ "$(md teacher-dashboard.html.f13)" != "1f0d960a28f5fd27c5734da650680b22" ]; then
  echo "the patched files are not the tested ones: not applied"; rm -f lesson.html.f13 teacher-dashboard.html.f13 2>/dev/null || mv lesson.html.f13 teacher-dashboard.html.f13 $S/ ; exit 1; fi
mv -f lesson.html.f13 lesson.html
mv -f teacher-dashboard.html.f13 teacher-dashboard.html
git add lesson.html teacher-dashboard.html
git commit -q -m "Studio F13: fitting times, part B (her 12 Dec 22:00): families mark the times their child can come, with a 1st, 2nd and 3rd best time, on their own lesson page (lesson.html, \"Times that suit you\"; nothing of her timetable shown); the dashboard uses a family's newer save as the student's available times, marked \"from the family's page\". Needs migrations/2026-12-13_phaseH_family-times.sql (student_avail, pb_avail_get, pb_save_avail); before it, both pages behave as before." -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01LX8H5BnZiRxNEwoy34dw3r"
for f in .git/*.lock; do [ -f "$f" ] && mv "$f" ".git/stale-$(basename $f)-$(date +%s%N)"; done
echo "Applied: $(git log -1 --format=%h). Push when ready: git push"
