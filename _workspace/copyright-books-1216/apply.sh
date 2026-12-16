#!/bin/bash
# Her 16 Dec 00:10 copyright line (claude/decision-copyright-line-2026-12-16.md) in the two activity books the app links:
# books/pitch-games.pdf and books/rhythm-activities-games.pdf. Only the foot line changes:
#   "Free for personal and classroom use. Share the link, not the file. © Piano Butler"  ->  "© 2026 Piano Butler. All rights reserved."
# Run from the repo root: bash _workspace/copyright-books-1216/apply.sh   (then push)
set -e
echo "SUPERSEDED by _workspace/copyright-books-1216b (177b3f8: a plain zero in 2026, as 88fec4c). Run that kit's apply.sh instead."; exit 1
cd "$(git rev-parse --show-toplevel)"
K=_workspace/copyright-books-1216
m() { md5 -q "$1" 2>/dev/null || md5sum "$1" | cut -d' ' -f1; }
A=books/pitch-games.pdf; B=books/rhythm-activities-games.pdf
if [ "$(m $A)" = 013e7cad547171856f0545c1d628b79c ] && [ "$(m $B)" = 242e9af0de1d83289d29e0880a377f70 ]; then echo "Already applied"; exit 0; fi
[ "$(m $A)" = 8dd578bd0cd0f4d3885aef49048b6aba ] || { echo "STOP: $A is not the file the kit was made from (md5 $(m $A))"; exit 1; }
[ "$(m $B)" = b324ae4c7d0dc2e805d616d3a51eed73 ] || { echo "STOP: $B is not the file the kit was made from (md5 $(m $B))"; exit 1; }
[ -z "$(git status --porcelain -- $A $B)" ] || { echo "STOP: uncommitted changes in $A or $B"; exit 1; }
[ "$(m $K/out/pitch-games.pdf)" = 013e7cad547171856f0545c1d628b79c ] && [ "$(m $K/out/rhythm-activities-games.pdf)" = 242e9af0de1d83289d29e0880a377f70 ] || { echo "STOP: the kit's out/ files changed"; exit 1; }
cp $K/out/pitch-games.pdf $A; cp $K/out/rhythm-activities-games.pdf $B
git add $A $B
git commit -q -m "Library: the copyright line of her 16 Dec 00:10 call in the two activity books (pitch games, rhythm activities and games); only the foot line changes" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01LX8H5EqURw9DS3kpRjtUD1"
for f in .git/*.lock; do [ -f "$f" ] && mv "$f" ".git/stale-$(basename $f)-$(date +%s%N)"; done
echo "applied: $(git log -1 --format=%h)"
