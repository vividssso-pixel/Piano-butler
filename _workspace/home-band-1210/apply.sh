#!/bin/bash
# Home: darker band (#1c1e4f), the line naming the three rooms, footer wording and room links, "New: the free Scales book".
# Her 10 Dec 17:11-17:12 and 20:43 (relayed by the Director room). Prepared and checked by the rooms run; she applies it:
#   bash ~/Desktop/Piano\ Butler/_workspace/home-band-1210/apply.sh
set -e
cd "$(dirname "$0")/../.."
m(){ md5 -q "$1" 2>/dev/null || md5sum "$1" | cut -d' ' -f1; }
[ "$(m _workspace/home-band-1210/index.html)" = "18a2e29caa8a6b7701192effad561ad8" ] && [ "$(m _workspace/home-band-1210/home-preview.html)" = "39cf995fda32ed4c489da648ee6782f5" ] || { echo "prepared files changed; stop"; exit 1; }
[ "$(git log -1 --format=%h -- index.html home-preview.html)" = "3cce56d" ] && git diff --quiet -- index.html home-preview.html || { echo "index.html or home-preview.html changed since the files were prepared; stop"; exit 1; }
ls .git/*.lock >/dev/null 2>&1 && { echo "a git lock exists (another window running git?); try again in a minute"; exit 1; }
cp _workspace/home-band-1210/index.html index.html
cp _workspace/home-band-1210/home-preview.html home-preview.html
git add index.html home-preview.html
git commit -m "Home: band in the Handbook navy (#1c1e4f), the line under Piano Butler names the three rooms, footer wording and room links, a quiet 'New: the free Scales book' line (her 10 Dec)" -- index.html home-preview.html
echo "Done. Push when ready: git push"
