#!/bin/bash
# Her 15 Dec 13:25: the diary page's top picture becomes the cover, "Inside the diary" moves under the top block,
# the breadcrumb points to Books & Sheets. The page stays HELD (noindex, nofollow; not in the sitemap).
# Run from the repo root: bash _workspace/practice-diary-1215/apply.sh   (then push)
set -e
cd "$(git rev-parse --show-toplevel)"
P=printables/practice-diary.html; OUT=_workspace/practice-diary-1215/out/practice-diary.html
now=$(md5 -q "$P" 2>/dev/null || md5sum "$P" | cut -d' ' -f1)
if [ "$now" = 23f8af25dd6c6646a4227f1c674383c7 ]; then echo "already applied"; exit 0; fi
[ "$now" = 0f8347f9813e0410daad46a5aea2e358 ] || { echo "STOP: $P is not c1bb801's file (md5 $now)"; exit 1; }
[ -z "$(git status --porcelain -- "$P")" ] || { echo "STOP: $P has uncommitted changes"; exit 1; }
[ -f printables/img/practice-diary-cover-1240.jpg ] || { echo "STOP: printables/img/practice-diary-cover-1240.jpg missing"; exit 1; }
cp "$OUT" "$P"
new=$(md5 -q "$P" 2>/dev/null || md5sum "$P" | cut -d' ' -f1)
[ "$new" = 23f8af25dd6c6646a4227f1c674383c7 ] || { echo "STOP: result md5 $new"; git checkout -- "$P"; exit 1; }
git add "$P"
git commit -q -m "Library: practice-diary.html, the cover on top, Inside the diary under the top block, breadcrumb to Books & Sheets (her 15 Dec 13:25); still held" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01LX8H5CqQucCTshimibg8sq"
for f in .git/*.lock; do [ -f "$f" ] && mv "$f" ".git/stale-$(basename $f)-$(date +%s%N)"; done
echo "applied: $(git log -1 --format=%h)"
