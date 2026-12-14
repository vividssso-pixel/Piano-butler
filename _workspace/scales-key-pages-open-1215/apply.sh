#!/bin/bash
# OPENS the 28 Scales key pages (Experiment 1). Run from anywhere:  bash _workspace/scales-key-pages-open-1215/apply.sh
# Puts the prepared open pages, printables/scales.html ("One page per key") and sitemap.xml (+28) in place and commits those
# 30 files alone. Stops, changing nothing, unless all 30 are exactly the files this kit was made and tested on, and clean.
set -euo pipefail
cd "$(git -C "$(dirname "$0")" rev-parse --show-toplevel)"
K=_workspace/scales-key-pages-open-1215
FILES=$(cd $K/out && ls printables/scale-*.html printables/scales.html sitemap.xml)
[ "$(echo "$FILES" | wc -l | tr -d ' ')" = 30 ] || { echo "stop: the kit does not hold 30 files"; exit 1; }
if [ -n "$(git status --porcelain -- $FILES)" ]; then echo "stop: one of the 30 files has uncommitted changes:"; git status --short -- $FILES; exit 1; fi
if grep -q 'printables/scale-c-major.html' sitemap.xml; then echo "stop: already applied (the key pages are in sitemap.xml)"; exit 1; fi
md5of(){ if command -v md5sum >/dev/null; then md5sum "$1" | cut -d' ' -f1; else md5 -q "$1"; fi; }
while read -r sum f; do [ "$(md5of "$f")" = "$sum" ] || { echo "stop: $f changed since the kit was made (expected $sum)"; exit 1; }; done < $K/md5-before.txt
for f in $FILES; do cp "$K/out/$f" "$f"; done
while read -r sum f; do [ "$(md5of "$f")" = "$sum" ] || { echo "stop: $f is not the tested file after copying (git checkout -- $f to undo)"; exit 1; }; done < $K/md5-open.txt
git add -- $FILES
git commit -q -m "Library: OPEN the 28 Scales key pages (Experiment 1; her 15 Dec 10:03-10:07 \"2. 좋아 공개\"): robots index, follow; a title and description per key; in sitemap.xml; \"One page per key\" on printables/scales.html. The three reference sheets, Learn and Chords stay held

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01LX8H5EeYbkvkKXhBjx2QUx" -- $FILES
for f in .git/*.lock; do [ -f "$f" ] && mv "$f" ".git/stale-$(basename $f)-$(date +%s)"; done
echo "Opened: $(git log -1 --format=%h). Live after: git push"
