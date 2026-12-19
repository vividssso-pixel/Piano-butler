#!/bin/bash
# Opens reference sheets to the public (her OK per sheet). Commits only the files it changes; does not push.
#   bash _workspace/open-sheets-1219/apply.sh                      the first three (her 19 Dec 17:04-17:06)
#   bash _workspace/open-sheets-1219/apply.sh ornaments-chart      another sheet, after her OK
cd "$(dirname "$0")/../.." || exit 1
[ $# -gt 0 ] || set -- staff-and-clefs notes-rests-and-rhythm time-signatures-chart
[ -z "$(git status --porcelain --untracked-files=no -- printables.html sitemap.xml 'printables/*.html')" ] || { echo "STOP: one of the pages has changes that are not committed yet. Nothing done."; exit 1; }
python3 _workspace/open-sheets-1219/open.py . "$@" || exit 1
F=$(git diff --name-only -- printables.html sitemap.xml 'printables/*.html')
[ -n "$F" ] || exit 0
git add -- $F && git commit -q -m "Open reference sheets: $* (her OK per sheet; kit _workspace/open-sheets-1219)" -- $F
for l in .git/*.lock; do [ -f "$l" ] && mv "$l" ".git/stale-$(basename "$l")-$(date +%s)"; done
git log -1 --oneline; echo "Done. Next: git push"
