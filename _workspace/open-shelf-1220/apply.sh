#!/bin/bash
# THE ONE KIT that opens the whole reference shelf (her 19 Dec 17:38; the Director's note 20 Dec 20:03). Run once, then push.
# It puts the numbers on the three open sheets and the six groups on Books & Sheets (ref-shelf-1219), then opens the other 21 sheets (open-sheets-1219).
# Everything is made and checked in a temporary folder first. If one file is not exactly as expected, nothing is changed. One commit; it does not push.
cd "$(dirname "$0")/../.." || exit 1
K=_workspace/open-shelf-1220; T=$(mktemp -d) || exit 1; trap 'rm -rf "$T"' EXIT
stop() { echo "STOP: $1 Nothing done."; exit 1; }
python3 $K/kit.py state . ; S=$?
[ $S = 10 ] && { echo "Already applied."; exit 0; }
[ $S = 0 ] || stop "a file has changed since this kit was made (named above)."
F=$(awk '{print $2}' $K/md5-after.txt)
[ -z "$(git status --porcelain --untracked-files=no -- $(awk '{print $2}' $K/md5-before.txt))" ] || stop "one of the files has changes that are not committed yet."
git diff --cached --quiet || stop "something else is waiting in git to be committed."
python3 $K/kit.py make . "$T" || stop "the new pages could not be made."
python3 $K/kit.py put . "$T" || stop "the new pages are not as tested."
git add -- $F && git commit -q -m "Open the whole reference shelf: all 24 sheets free, numbered, in six groups on Books & Sheets (her 19 Dec 17:38; kit _workspace/open-shelf-1220)" -- $F || { echo "The files are in place but git did not commit. Please tell Claude."; exit 1; }
for l in .git/*.lock; do [ -f "$l" ] && mv "$l" ".git/stale-$(basename "$l")-$(date +%s)"; done
git log -1 --oneline; echo "Done: all 24 reference sheets are open. Next: git push"
