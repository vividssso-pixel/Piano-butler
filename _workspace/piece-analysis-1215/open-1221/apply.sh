#!/bin/bash
# THE ONE KIT that opens three piece pages, each with its practice page: Für Elise, Minuet in F (K. 2), Gymnopédie No. 1 (the Director's note 21 Dec 11:52). Run once, then push.
# Robots index, follow on the six pages; six lines in sitemap.xml; one line with the three links on Learn & Practise; open.json so a rebuild keeps them open.
# Everything is made and checked in a temporary folder first. If one file is not exactly as expected, nothing is changed. One commit; it does not push.
# NOT TO BE RUN until she has chosen how the piece pages open (her 21 Dec 13:11). Set OPEN_PIECES_OK=1 to run it after her yes.
[ "$OPEN_PIECES_OK" = 1 ] || { echo "Not run: she has not yet chosen how the piece pages open (21 Dec 13:11). Nothing done."; exit 1; }
cd "$(dirname "$0")/../../.." || exit 1
K=_workspace/piece-analysis-1215/open-1221; T=$(mktemp -d) || exit 1; trap 'rm -rf "$T"' EXIT
stop() { echo "STOP: $1 Nothing done."; exit 1; }
python3 $K/kit.py state . ; S=$?
[ $S = 10 ] && { echo "Already applied."; exit 0; }
[ $S = 0 ] || stop "a file has changed since this kit was made (named above)."
F=$(awk '{print $2}' $K/md5-after.txt)
[ -z "$(git status --porcelain --untracked-files=no -- $(awk '{print $2}' $K/md5-before.txt))" ] || stop "one of the files has changes that are not committed yet."
git diff --cached --quiet || stop "something else is waiting in git to be committed."
python3 $K/kit.py make . "$T" || stop "the new pages could not be made."
python3 $K/kit.py put . "$T" || stop "the new pages are not as tested."
git add -- $F && git commit -q -m "Open three piece pages with their practice pages: Für Elise, Minuet in F K. 2, Gymnopédie No. 1 (kit _workspace/piece-analysis-1215/open-1221)" -- $F || { echo "The files are in place but git did not commit. Please tell Claude."; exit 1; }
for l in .git/*.lock; do [ -f "$l" ] && mv "$l" ".git/stale-$(basename "$l")-$(date +%s)"; done
git log -1 --oneline; echo "Done: the three pieces are open. Next: git push"
