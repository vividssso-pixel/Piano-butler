#!/bin/bash
# The measuring kit onto the 35 repertoire lists (her yes; prepared by the nightly run 10 Dec, checked in Chromium).
# Adds ONE line to each list page (the lib/pb-measure.js?v=1210b script tag) and commits only those 35 pages. No push.
#   bash ~/Desktop/Piano\ Butler/_workspace/measure-kit-go-1210/apply.sh
set -euo pipefail
cd "$(dirname "$0")/../.."
git diff --quiet -- '*piano-repertoire*.html' || { echo "Stopped: a list page has uncommitted changes."; exit 1; }
python3 _workspace/measure-kit-1205.py --go
PAGES=$(git diff --name-only -- '*piano-repertoire*.html' | grep -v -- '-preview')
N=$(echo "$PAGES" | grep -c . || true)
[ "$N" = 35 ] || { echo "Stopped: expected 35 changed pages, got $N"; git checkout -- $PAGES; exit 1; }
for p in $PAGES; do
  s=$(git diff --numstat -- "$p" | awk '{print $1" "$2}')
  [ "$s" = "1 0" ] || { echo "Stopped: $p changed by '$s' lines (expected 1 added)"; git checkout -- $PAGES; exit 1; }
done
git add $PAGES
git commit -q -m "Library: the measuring kit on the 35 repertoire lists (her yes, 10 Dec 21:51): who_am_i once per visitor, the Scales band and the Scale finder line; one script line per page

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01LX8H5Ez4rHNJ8wgsNUubML"
for f in .git/*.lock; do [ -f "$f" ] && mv "$f" ".git/stale-$(basename "$f")-$(date +%s%N)"; done
git log -1 --format='%h %s' | cut -c1-100
