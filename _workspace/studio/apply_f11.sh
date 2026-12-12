#!/bin/bash
# Studio F11: ease of use (her 12 Dec 21:18-21:54; Director's note 23:43). Prepared and checked by the rooms run, NOT applied.
#   bash _workspace/studio/apply_f11.sh
# Stops unless teacher-dashboard.html is 6dbd7b6's (F10 + F9 applied). Patches, checks the tested md5, commits that file alone.
set -e
cd "$(dirname "$0")/../.."
S=_workspace/studio
md() { (md5 -q "$1" 2>/dev/null) || md5sum "$1" | cut -d' ' -f1; }
if [ "$(md teacher-dashboard.html)" != "0350b8b7477f8eeeb92e2c25375168d6" ]; then echo "teacher-dashboard.html changed since 6dbd7b6: not applied (ask a rooms run to redo the patch)"; exit 1; fi
if [ -n "$(git status --porcelain teacher-dashboard.html)" ]; then echo "teacher-dashboard.html has uncommitted changes: not applied"; exit 1; fi
python3 $S/patch_f11.py teacher-dashboard.html teacher-dashboard.html.f11
if [ "$(md teacher-dashboard.html.f11)" != "ad8f2452c0468c4948f50d8c13dce3b2" ]; then echo "the patched file is not the tested one: not applied"; mv teacher-dashboard.html.f11 _workspace/studio/teacher-dashboard.f11-untested.html; exit 1; fi
mv -f teacher-dashboard.html.f11 teacher-dashboard.html
git add teacher-dashboard.html
git commit -q -m "Studio F11: ease of use (her 12 Dec 21:18-21:54): lesson day, time and length at the top of a student's page with Edit; name chips that tell students apart; length in the reschedule popover (this week or from now on); one lesson menu on Schedule and Today (move, can't come, make-up, lesson anyway on a closed day, one-off from an empty time), status as tint, border and a word (Moved yellow, No lesson red, Make-up green, One-off, Holiday grey); Not confirmed (dashed, own subtotal in By month); Waiting for students with no lesson time; closed days not counted unless Lesson anyway. No database change (students.extra)." -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01LX8H5Dk6CLqqMXZ2xG4FAV"
for f in .git/*.lock; do [ -f "$f" ] && mv "$f" ".git/stale-$(basename $f)-$(date +%s%N)"; done
echo "Applied: $(git log -1 --format=%h). Push when ready: git push"
