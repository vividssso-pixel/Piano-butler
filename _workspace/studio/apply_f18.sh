#!/bin/bash
# Studio F18: extra charges per student, families linked on the student's page, GST at the top of the student's page
# (her 15 Dec 2026 11:01; Director's note 12:58). Prepared and checked by a rooms run on 15 Dec, NOT applied.
#   bash _workspace/studio/apply_f18.sh     then     git push
# Stops unless teacher-dashboard.html is F17's tested file (67b629b4..., the file applied 14 Dec) with no uncommitted
# change; checks the result against the tested md5 and commits teacher-dashboard.html alone. No database change.
set -e
cd "$(dirname "$0")/../.."
md() { (md5 -q "$1" 2>/dev/null) || md5sum "$1" | cut -d' ' -f1; }
F17=67b629b4929b457672b912f8c347c7da; F18=86e54476920559c69f1c057bf7df3b25
M="$(md teacher-dashboard.html)"
if [ "$M" = "$F18" ]; then echo "F18 is already applied."; exit 0; fi
if [ "$M" != "$F17" ]; then echo "teacher-dashboard.html is not F17's tested file: not applied (ask a rooms run to redo the patch)"; exit 1; fi
if [ -n "$(git status --porcelain teacher-dashboard.html)" ]; then echo "teacher-dashboard.html has uncommitted changes: not applied"; exit 1; fi
T=teacher-dashboard.html.f18
python3 _workspace/studio/patch_f18.py teacher-dashboard.html $T
if [ "$(md $T)" != "$F18" ]; then echo "the result is not the tested file: not applied"; mv $T _workspace/studio/teacher-dashboard.html.f18-untested; exit 1; fi
mv -f $T teacher-dashboard.html
git add teacher-dashboard.html
git commit -q -m "Studio F18: extra charges per student (a name, an amount, a GST tick; every lesson, every month or one-off; a minus is a discount; the old home-visit fee reads as an every-lesson 'Home visit' line), families linked on the student's page (Link family / Unlink; an old typed Family name still groups), GST at the top of the student's page. No database change." -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01LX8H5DX7bT5yY6nzdkssxm"
for f in .git/*.lock; do [ -f "$f" ] && mv "$f" ".git/stale-$(basename $f)-$(date +%s%N)"; done
echo "Applied: $(git log -1 --format=%h). Push when ready: git push"
