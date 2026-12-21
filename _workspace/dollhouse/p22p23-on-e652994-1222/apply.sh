#!/bin/bash
# The Dollhouse's parked p22 + p23 (Listen / My turn / TAP! on every clap-back pad; ear check 9 questions), on e652994.
# Prepared by the nightly rooms run 22 Dec 2026, NOT applied (drills.src.html had Library 2's e652994 within 24 h).
#   bash _workspace/dollhouse/p22p23-on-e652994-1222/apply.sh
set -e
cd "$(dirname "$0")/../../.."
E=_workspace/dollhouse/ear-ladder-1221
S0=06d94dce0f6d97aff65c25144d1d6f49   # drills.src.html at e652994
S1=fcf1ce4efe268e861ea83837214daa2e   # after p22 + p23 (= 3-way merge of the tested park/ source with e652994)
H1=137e5f30f586e2362319098b20df28e9; A1=69984af0509ba89693d776e9bc6737ce   # drills.html, drills.app.js (v=da57d6df30)
I1=4d8b8112f95126cad7a1973bc6aaad5e; G1=1135f69823c2fbc38e7c948070d7f5dd   # ear-training/index.html, ear-training/grade-4/index.html
md() { md5 -q "$1" 2>/dev/null || md5sum "$1" | cut -d' ' -f1; }
if [ "$(md drills.src.html)" = "$S1" ]; then echo "Already applied (drills.src.html is the p22 + p23 one)."; exit 0; fi
[ -z "$(git status --porcelain -- drills.src.html drills.html drills.app.js)" ] || { echo "STOP: drills.src.html / drills.html / drills.app.js have uncommitted changes."; exit 1; }
[ "$(md drills.src.html)" = "$S0" ] || { echo "STOP: drills.src.html is not e652994's (someone changed it since). Re-run p22/p23 by hand and re-test."; exit 1; }
python3 $E/p22.py && python3 $E/p23.py
[ "$(md drills.src.html)" = "$S1" ] || { echo "STOP: patched source is not the tested one. Undo: git checkout -- drills.src.html"; exit 1; }
node --max-old-space-size=4096 tools/precompile.js
for p in "drills.html $H1" "drills.app.js $A1" "ear-training/index.html $I1" "ear-training/grade-4/index.html $G1"; do set -- $p
  [ "$(md $1)" = "$2" ] || { echo "STOP: $1 is not the tested build. Undo: git checkout -- drills.src.html drills.html drills.app.js"; exit 1; }; done
F="drills.src.html drills.html drills.app.js ear-training/index.html ear-training/grade-4/index.html"
git add -- $F
git commit -q -m "Dollhouse (kit p22p23-on-e652994-1222; her 21 Dec 23:30-23:42): one Listen / My turn / TAP! flow on every clap-back pad (Clap it back Grades 1-5, the Grade 4 ladder's clap and beat steps), a mark under every circle after; ear check down to 9 questions, one per skill. p22 + p23 from _workspace/dollhouse/ear-ladder-1221 on top of e652994 (Library 2's metronome); app v=da57d6df30; ear-training pages' new stamp" -- $F
for f in .git/*.lock; do [ -f "$f" ] && mv "$f" ".git/stale-$(basename $f)-$(date +%s%N)"; done
echo "Done: $(git log -1 --format='%h') . Now: git push"
